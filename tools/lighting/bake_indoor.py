"""Bake a native indoor map's (BLV) lighting with Cycles. Run using Blender's background Python.

    blender --background --factory-startup --python-exit-code 1 --python tools/lighting/bake_indoor.py -- \\
        --profile tools/lighting/baked_indoors/<map>.yml --output <dir> [--assets <runtime root>] [--recompose]

The scene (faces in their load pose, static lights, sector ambient) comes from the game itself
(`openyamm --headless-export-indoor-bake-scene`). Door-moved faces that move rigidly are baked in the BLV's stored pose
(the game moves their lightmap with them). `--extra-lights <json>` adds bake-only point or spot lights (a converter's lights
over the runtime's four-per-point cap, MM9's directional lights); the profile's `emitters` make sky faces and outward window panes area lights
(a separate pair of passes, scaled by `sky_scale`). Translucent faces (the scene's `translucency`,
devdocs/INDOOR_TRANSLUCENT_FACES.md) scatter their alpha of the light and let the rest through. Output in <dir>: `<map>.lighting` (format: devdocs/
INDOOR_BAKED_LIGHTING.md), its recipe `<map>.bake.json`, report.json and the raw passes (*.npy). Nothing is installed:
copy the lighting, recipe and any .lightdir beside the map (or, for a review root, install them with its own tool).

Lighting units are the indoor renderer's (the multiplier on the texture colour): a lit texel facing a light carries
exactly the runtime's static light, `1.35 * alpha * colour * (1 - d^2/r^2)^2`, times the surface's cosine and its
soft-shadow visibility. Cycles adds the bounce of that light off the surfaces' mean texture colours. The sector
ambient is added as a floor. `--recompose` rebuilds the file from the saved passes with new scales (no Cycles).
Continuous charts default to guided OIDN denoising; set `"denoise": false` to keep the original passes.
"""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import time

import bpy
from mathutils import Vector
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bake_geometry import (dilation_sources, fnv, indoor_chart_groups,  # noqa: E402
                           newell_normal, pack_lightmap_charts, plane_chart_basis, rgbm, rle_bgra)
from bake_assets import bake_texture_paths, dependency_name, liquid_face_colours  # noqa: E402
from bake_denoise import ChartDenoiser  # noqa: E402
from baked_direction import encode_moment, write_lightdir  # noqa: E402

MAGIC = b'OYILIT1\0'
VERSION = 1
HEADER = 64
LUMA = np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
NO_PAGE = 0xffff
# The face attribute of an indoor sky face (FaceEnums.h IndoorSky): it shows the sky, so it neither casts nor receives.
INDOOR_SKY = 0x00400000
# Cycles light-only DIFFUSE response of a point light of power P with constant falloff: P * cos / (4 pi^2).
CYCLES_POINT_RESPONSE = 1 / (4 * math.pi ** 2)
# On its axis a Cycles spot responds at 2 / pi of a point light of the same strength (measured: 120 / 189).
CYCLES_SPOT_FACTOR = math.pi / 2
TO_BAKE = 1 / 128
TERMS = ['direct', 'indirect']
SKY_TERMS = ['sky_direct', 'sky_indirect']


def load_profile(path, samples):
    profile = json.loads(path.read_text())
    defaults = {'units_per_texel': 16, 'page_size': 2048, 'padding': 2, 'samples': 128, 'bounces': 3,
                'light_size': 24, 'direct_scale': 1.0, 'bounce_scale': 1.0, 'ambient_scale': 0.5, 'blur_radius': 2,
                'emitters': [], 'sky_scale': 1.0, 'outward_distance': 4096, 'glass': [], 'max_lighting': 4.0,
                'ambient_colour': [1.0, 1.0, 1.0], 'shadowless_faces': [], 'continuous_charts': False,
                'direction_share_scale': 1.0}
    profile = dict(defaults, **profile)
    profile.setdefault('sky_bounce_scale', profile['bounce_scale'])
    profile.setdefault('denoise', profile['continuous_charts'])
    if not isinstance(profile['denoise'], bool):
        raise ValueError('denoise must be true or false')
    share_scale = profile['direction_share_scale']
    if type(share_scale) not in (int, float) or not 0 <= share_scale <= sys.float_info.max:
        raise ValueError('direction_share_scale must be a finite nonnegative number')
    profile['direction_share_scale'] = float(share_scale)
    for emitter in profile['emitters']:
        if not emitter.get('textures') or len(emitter.get('colour', [])) != 3:
            raise ValueError('An emitter needs textures and an RGB colour')
        emitter.setdefault('strength', 1.0)
        emitter.setdefault('display', 1.0)
        emitter.setdefault('outward', False)
    for glass in profile['glass']:
        if not glass.get('textures') or len(glass.get('colour', [])) != 3 or 'display' not in glass:
            raise ValueError('A glass level needs textures, an RGB colour and a display brightness')
    if samples is not None:
        profile['samples'] = samples
    if not 64 <= profile['page_size'] <= 4096 or profile['page_size'] & (profile['page_size'] - 1):
        raise ValueError('page_size must be a power of two between 64 and 4096')
    if not 0 < profile['max_lighting'] <= 4:
        raise ValueError('max_lighting must be within (0, 4]: the file stores RGBM up to 4')
    if profile['samples'] < 1 or not math.isfinite(profile['units_per_texel']) or profile['units_per_texel'] <= 0:
        raise ValueError('Samples and texel spacing must be positive')
    limit = profile.get('rendered_limit')
    if limit is not None and not (0 < limit.get('mean', 255) <= 255 and 0 <= limit.get('clip', 100) <= 100
                                  and 0 < limit.get('ceiling', 1) <= 1):
        raise ValueError('rendered_limit takes a mean luma within (0, 255], a clipped share within [0, 100] and a '
                         'ceiling within (0, 1]')
    return profile


def texture_alpha(path):
    """The mean alpha of a bitmap's texels without its magenta key (MM9 glass blends at its texture's alpha)."""
    image = bpy.data.images.load(str(path), check_existing=True)
    pixels = np.array(image.pixels[:], dtype=np.float32).reshape(-1, 4)
    bpy.data.images.remove(image)
    transparent = (pixels[:, 0] >= 248 / 255) & (pixels[:, 1] <= 8 / 255) & (pixels[:, 2] >= 248 / 255)
    kept = pixels[~transparent, 3]
    return float(kept.mean()) if len(kept) else 0.0


def texture_albedo(path):
    """The mean linear colour of a native bitmap, without its magenta-keyed transparent texels, and its coverage."""
    image = bpy.data.images.load(str(path), check_existing=True)
    pixels = np.array(image.pixels[:], dtype=np.float32).reshape(-1, 4)
    bpy.data.images.remove(image)
    transparent = (pixels[:, 0] >= 248 / 255) & (pixels[:, 1] <= 8 / 255) & (pixels[:, 2] >= 248 / 255)
    opaque = pixels[~transparent, :3]
    if len(opaque) == 0:
        return (0.0, 0.0, 0.0), 0.0
    linear = np.where(opaque <= 0.04045, opaque / 12.92, ((opaque + 0.055) / 1.055) ** 2.4)
    return tuple(float(value) for value in linear.mean(axis=0)), float(len(opaque) / len(pixels))


def texture_display_colour(path):
    """The mean sRGB colour of a bitmap's opaque texels: what the indoor shader multiplies by the lighting."""
    image = bpy.data.images.load(str(path), check_existing=True)
    pixels = np.array(image.pixels[:], dtype=np.float32).reshape(-1, 4)
    bpy.data.images.remove(image)
    transparent = (pixels[:, 0] >= 248 / 255) & (pixels[:, 1] <= 8 / 255) & (pixels[:, 2] >= 248 / 255)
    opaque = pixels[~transparent, :3]
    return opaque.mean(axis=0) if len(opaque) else np.zeros(3, dtype=np.float32)


# Face textures the game draws as a liquid with no picture of their own (engine/liquids/liquids.yml, e.g. Xeen's
# xjuice*): texture name -> the liquid's linear colour, filled by main() for the scene's world.
LIQUID_ALBEDO = {}


def is_receiver(face):
    """Visible faces that do not show the sky; of the door-moved faces, those the game bakes (mover_receiver: a single
    door moves the whole face a short way, IndoorBakedLighting indoorMoverFaceBakeable)."""
    if not face['visible'] or face['attributes'] & INDOOR_SKY:
        return False
    return not face['mover'] or face.get('mover_receiver', False)


def receiver_points(face):
    """A receiver's vertices: a mover's in the BLV's stored pose, which its lightmap mapping is relative to."""
    return face['stored_points'] if face['mover'] else face['points']


def face_normal(points, plane_normal):
    n = newell_normal(points)
    length = math.sqrt(sum(v * v for v in n))
    if length < 1e-6:
        return None
    n = tuple(v / length for v in n)
    if plane_normal is not None and sum(a * b for a, b in zip(n, plane_normal)) < 0:
        n = tuple(-v for v in n)
    return n


def classify_emitters(scene, profile):
    """Face index -> the profile emitter it is: faces with an emitter's texture; an `outward` emitter (a window pane)
    only where the ray from its back runs `outward_distance` without hitting a face, or hits a non-outward emitter (the
    sky behind a skylight's glass), so a pane against a wall stays an ordinary face."""
    by_texture = {texture.lower(): index for index, emitter in enumerate(profile['emitters'])
                  for texture in emitter['textures']}
    if not by_texture:
        return {}
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    faces = [f for f in scene['faces'] if f['visible'] and not f['attributes'] & INDOOR_SKY]
    verts, polys = [], []
    for face in faces:
        polys.append(list(range(len(verts), len(verts) + len(face['points']))))
        verts.extend(Vector(p) for p in face['points'])
    tree = BVHTree.FromPolygons(verts, polys, all_triangles=False)
    result = {}
    for face in faces:
        index = by_texture.get(face['texture'].lower())
        if index is None or 'translucency' in face:
            continue
        emitter = profile['emitters'][index]
        if not emitter['outward']:
            result[face['index']] = index
    for face in faces:
        index = by_texture.get(face['texture'].lower())
        # A translucent pane is never an emitter: it lets the light of the room behind it through.
        if index is None or not profile['emitters'][index]['outward'] or 'translucency' in face:
            continue
        points = receiver_points(face) if face['mover'] else face['points']
        normal = face_normal(points, face['plane_normal'])
        if normal is None:
            continue
        centre = Vector(np.mean(np.array(points, dtype=float), axis=0))
        back = -Vector(normal)
        _, _, hit, _ = tree.ray_cast(centre + back * 2, back, profile['outward_distance'])
        if hit is None or faces[hit]['index'] in result:
            result[face['index']] = index
    return result


def build_charts(scene, profile, emitters):
    """Receiver faces grouped into coplanar charts (emitter faces apart from the rest), packed into pages. Returns
    (charts, page dimensions)."""
    receivers = []
    # Faces drawn without their lightmap (an open-air map's terrain: blended materials under the daylight,
    # devdocs/INDOOR_OPEN_SKY.md "Terrain") take no chart; the scene's terrain `exclude_faces` (kept_faces) do.
    skipped = {texture.lower() for texture in profile.get('skip_textures', [])}
    kept = set(profile.get('keep_faces', []))
    for face in scene['faces']:
        if not is_receiver(face) or (face['texture'].lower() in skipped and face['index'] not in kept):
            continue
        points = [tuple(float(v) for v in p) for p in receiver_points(face)]
        n = newell_normal(points)
        length = math.sqrt(sum(v * v for v in n))
        if length < 1e-6:
            continue
        n = tuple(v / length for v in n)
        if face['plane_normal'] is not None and sum(a * b for a, b in zip(n, face['plane_normal'])) < 0:
            n = tuple(-v for v in n)
            points.reverse()
        receivers.append({'face': face, 'points': points, 'normal': n, 'emitter': emitters.get(face['index'])})
    upt = profile['units_per_texel']
    continuous = profile['continuous_charts']
    groups = []
    def can_project(face):
        return not (face['mover'] or face.get('liquid', False) or face['texture'].lower() in LIQUID_ALBEDO)

    # Emitter faces and translucent faces chart apart from the rest (their light is set per chart in compose).
    for emitting, translucent in ((False, False), (True, False), (False, True), (True, True)):
        subset = [i for i, r in enumerate(receivers) if (r['emitter'] is not None) == emitting
                  and ('translucency' in r['face']) == translucent]
        project = can_project if continuous and not (emitting or translucent) else None
        groups.extend(indoor_chart_groups(receivers, subset, upt, project))
    charts = []
    for group, axes in groups:
        members = [receivers[i] for i in group]
        axis_u, axis_v = axes or plane_chart_basis(members[0]['normal'])
        coords = [(sum(p[k] * axis_u[k] for k in range(3)), sum(p[k] * axis_v[k] for k in range(3)))
                  for member in members for p in member['points']]
        lo = np.min(coords, axis=0)
        span = np.maximum(np.max(coords, axis=0) - lo, 1)
        # Texel centres on the chart's bounds: the edge texels of neighbouring charts sample the same world points.
        size = tuple(max(3, math.ceil(value / upt) + 1) for value in span)
        sectors = {}
        for member in members:
            sectors[member['face']['sector']] = sectors.get(member['face']['sector'], 0) + 1
        charts.append({'members': members, 'axis_u': axis_u, 'axis_v': axis_v, 'lo': lo, 'span': span,
                       'size': size, 'sector': max(sectors, key=sectors.get), 'emitter': members[0]['emitter'],
                       'translucent': 'translucency' in members[0]['face'], 'projected': axes is not None})
    placements, dimensions = pack_lightmap_charts([c['size'] for c in charts], profile['page_size'],
                                                  profile['padding'], first_fit=True)
    for chart, (page, x, y, w, h) in zip(charts, placements):
        page_width, page_height = dimensions[page]
        su = (w - 1) / chart['span'][0]
        sv = (h - 1) / chart['span'][1]
        # u = dot(p, uAxis.xyz) + uAxis.w in normalized page coordinates.
        chart.update(page=page, rect=(x, y, w, h),
                     u_axis=[a * su / page_width for a in chart['axis_u']]
                     + [(x + .5 - chart['lo'][0] * su) / page_width],
                     v_axis=[a * sv / page_height for a in chart['axis_v']]
                     + [(y + .5 - chart['lo'][1] * sv) / page_height])
    return charts, dimensions


def map_uv(axis, point):
    return sum(axis[k] * point[k] for k in range(3)) + axis[3]


def chart_ids(charts, dimensions, padding):
    """Per page, the chart owning each texel of its padded rectangle (-1 outside every chart)."""
    pages = [np.full((h, w), -1, dtype=np.int32) for w, h in dimensions]
    for index, chart in enumerate(charts):
        x, y, w, h = chart['rect']
        pages[chart['page']][max(0, y - padding):y + h + padding, max(0, x - padding):x + w + padding] = index
    return pages


def masked_blur(values, coverage, ids, radius):
    """Box blur of the covered texels of each chart, never across charts (the bounce term's sampling noise)."""
    if radius <= 0:
        return values
    total = np.zeros_like(values)
    weight = np.zeros(values.shape[:2], dtype=np.float32)
    height, width = ids.shape
    for dy in range(-radius, radius + 1):
        for dx in range(-radius, radius + 1):
            ys = slice(max(0, dy), height + min(0, dy))
            yd = slice(max(0, -dy), height + min(0, -dy))
            xs = slice(max(0, dx), width + min(0, dx))
            xd = slice(max(0, -dx), width + min(0, -dx))
            same = (ids[ys, xs] == ids[yd, xd]) & (ids[yd, xd] >= 0)
            w = coverage[ys, xs] * same
            total[yd, xd] += values[ys, xs] * w[:, :, None]
            weight[yd, xd] += w
    result = values.copy()
    filled = weight > 0
    result[filled] = total[filled] / weight[filled][:, None]
    return result


def light_importance(light):
    """The power Cycles' light tree is told a light has. The tree picks lights by their power over the squared
    distance; it cannot see the falloff node, which gives a light its full strength out to `radius` with no
    inverse-square falloff. At power 1 for every light the tree almost never picks a wide light a long way off (Xeen's
    radius-4316 lamps), so its texels get no direct light at most samples and the clamp to `max_lighting` cuts the rare
    ones: a bias to dark patches, not only noise. Power proportional to strength x radius^2 makes the tree's estimate
    follow the window; the node divides it out, so the light itself is unchanged."""
    reach = light['radius'] * TO_BAKE
    return max(light['alpha'] * sum(light['color']) / (3 * 255) * reach * reach, 1e-6)


def light_material(light, profile, light_scale):
    """A point light whose emission follows the runtime's window (1 - d^2/r^2)^2 with no inverse-square falloff. With
    `direction` and `fov` (degrees, the full cone) a spot: a Cycles spot with full blend, a smoothstep of MM9's linear
    cone term (dot - cos(fov/2)) / (1 - cos(fov/2)), equal to it at the axis, half way and the edge."""
    spot = 'direction' in light
    data = bpy.data.lights.new('light', 'SPOT' if spot else 'POINT')
    if spot:
        data.spot_size = math.radians(light['fov'])
        data.spot_blend = 1.0
    importance = light_importance(light)
    data.energy = importance
    data.shadow_soft_size = profile['light_size'] * TO_BAKE
    data.use_nodes = True
    tree = data.node_tree
    output = next(node for node in tree.nodes if node.type == 'OUTPUT_LIGHT')
    for node in list(tree.nodes):
        if node != output:
            tree.nodes.remove(node)
    emission = tree.nodes.new('ShaderNodeEmission')
    falloff = tree.nodes.new('ShaderNodeLightFalloff')
    path = tree.nodes.new('ShaderNodeLightPath')
    falloff.inputs['Strength'].default_value = (light_scale * light['alpha'] / CYCLES_POINT_RESPONSE
                                                * (CYCLES_SPOT_FACTOR if spot else 1.0) / importance)
    falloff.inputs['Smooth'].default_value = 0
    emission.inputs['Color'].default_value = tuple(channel / 255 for channel in light['color']) + (1,)

    def math_node(operation, first=None, second=None, clamp=False):
        node = tree.nodes.new('ShaderNodeMath')
        node.operation = operation
        node.use_clamp = clamp
        for index, value in enumerate((first, second)):
            if isinstance(value, (int, float)):
                node.inputs[index].default_value = value
            elif value is not None:
                tree.links.new(value, node.inputs[index])
        return node

    ratio = math_node('DIVIDE', path.outputs['Ray Length'], light['radius'] * TO_BAKE)
    square = math_node('POWER', ratio.outputs[0], 2)
    window = math_node('SUBTRACT', 1, square.outputs[0], clamp=True)
    weight = math_node('POWER', window.outputs[0], 2)
    strength = math_node('MULTIPLY', weight.outputs[0], falloff.outputs['Constant'])
    tree.links.new(strength.outputs[0], emission.inputs['Strength'])
    tree.links.new(emission.outputs[0], output.inputs['Surface'])
    obj = bpy.data.objects.new('light', data)
    obj.location = tuple(value * TO_BAKE for value in light['position'])
    if spot:
        obj.rotation_mode = 'QUATERNION'
        obj.rotation_quaternion = Vector((0.0, 0.0, -1.0)).rotation_difference(Vector(light['direction']))
    bpy.context.scene.collection.objects.link(obj)
    return obj


def make_mesh(name, faces, materials, with_uv=False):
    """One mesh object of polygon faces (native vertex order, oriented to the face's front)."""
    verts, polys, mats, uvs = [], [], [], []
    slots = {}
    for points, material, uv in faces:
        offset = len(verts)
        verts.extend(tuple(value * TO_BAKE for value in point) for point in points)
        polys.append(list(range(offset, offset + len(points))))
        if material not in slots:
            slots[material] = len(slots)
        mats.append(slots[material])
        uvs.extend(uv if uv is not None else [(0, 0)] * len(points))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], polys)
    mesh.update()
    for material in slots:
        mesh.materials.append(materials[material])
    for poly, slot in zip(mesh.polygons, mats):
        poly.material_index = slot
    if with_uv:
        layer = mesh.uv_layers.new(name='lighting')
        for poly in mesh.polygons:
            for loop in poly.loop_indices:
                layer.data[loop].uv = uvs[mesh.loops[loop].vertex_index]
        layer.active = True
        layer.active_render = True
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def bake_passes(scene, charts, dimensions, profile, texture_paths, out, lights, emitters, directional):
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    blender_scene = bpy.context.scene
    blender_scene.render.engine = 'CYCLES'
    blender_scene.cycles.samples = profile['samples']
    blender_scene.cycles.seed = 17
    blender_scene.cycles.max_bounces = profile['bounces'] + 1
    blender_scene.cycles.diffuse_bounces = profile['bounces']
    blender_scene.cycles.glossy_bounces = 0
    blender_scene.cycles.transmission_bounces = 0
    blender_scene.world.use_nodes = True
    blender_scene.world.node_tree.nodes['Background'].inputs[1].default_value = 0

    materials = {}

    # Emitter materials: (material, strength, colour) to switch their emission on for the sky passes only.
    emissive = []
    # Translucent faces' materials: their alpha in the bake (report).
    translucent_alphas = {}

    shadowless = set(profile['shadowless_faces'])

    def material(texture, emitter=None, translucency=None, no_shadow=False):
        key = texture.lower() + ('' if emitter is None else f'#emit{emitter}')
        if translucency is not None:
            key += '#glass{opacity}#{tint}'.format(**translucency)
        if no_shadow:
            key += '#noshadow'
        if key not in materials:
            if texture.lower() not in texture_paths and texture.lower() not in LIQUID_ALBEDO:
                raise SystemExit(f'bake_indoor: texture {texture!r} has neither a bitmap nor a liquid albedo '
                                 '(LIQUID_ALBEDO)')
            albedo = (LIQUID_ALBEDO[texture.lower()] if texture.lower() not in texture_paths
                      else texture_albedo(texture_paths[texture.lower()])[0])
            mat = bpy.data.materials.new(key)
            mat.use_nodes = True
            bsdf = next(node for node in mat.node_tree.nodes if node.type == 'BSDF_PRINCIPLED')
            bsdf.inputs['Base Color'].default_value = albedo + (1,)
            bsdf.inputs['Roughness'].default_value = 1
            bsdf.inputs['Specular IOR Level'].default_value = 0
            if translucency is not None:
                # A translucent face (devdocs/INDOOR_TRANSLUCENT_FACES.md) as the runtime blends it: its tinted
                # colour scatters alpha of the light (alpha = opacity x the texture's mean alpha) and the rest passes
                # straight through, so a pane between two rooms lets light (and shadow rays) through. The diffuse
                # bake divides by the diffuse weight, so the pane's own lightmap is the light arriving at it.
                # A liquid drawn without a bitmap (its albedo from LIQUID_ALBEDO) is opaque by its texture: alpha 1.
                texture_mean_alpha = (texture_alpha(texture_paths[texture.lower()]) if texture.lower() in texture_paths
                                      else 1.0)
                alpha = min(max(translucency['opacity'] * texture_mean_alpha, 0.0), 1.0)
                bsdf.inputs['Base Color'].default_value = tuple(
                    a * t for a, t in zip(albedo, translucency['tint'])) + (1,)
                nodes, links = mat.node_tree.nodes, mat.node_tree.links
                output = next(node for node in nodes if node.type == 'OUTPUT_MATERIAL')
                clear = nodes.new('ShaderNodeBsdfTransparent')
                mix = nodes.new('ShaderNodeMixShader')
                mix.inputs['Fac'].default_value = alpha
                links.new(clear.outputs['BSDF'], mix.inputs[1])
                links.new(bsdf.outputs['BSDF'], mix.inputs[2])
                links.new(mix.outputs['Shader'], output.inputs['Surface'])
                translucent_alphas[key] = alpha
            if no_shadow and translucency is None:
                # The profile's `shadowless_faces` (opt-in): lit and bouncing light, but transparent to shadow rays,
                # as MM9's world models (DestructableBrush pillars) are in its lightmaps: a face that a script can
                # remove leaves no shadow behind (Dragon Stadium).
                nodes, links = mat.node_tree.nodes, mat.node_tree.links
                output = next(node for node in nodes if node.type == 'OUTPUT_MATERIAL')
                path = nodes.new('ShaderNodeLightPath')
                clear = nodes.new('ShaderNodeBsdfTransparent')
                mix = nodes.new('ShaderNodeMixShader')
                links.new(path.outputs['Is Shadow Ray'], mix.inputs['Fac'])
                links.new(bsdf.outputs['BSDF'], mix.inputs[1])
                links.new(clear.outputs['BSDF'], mix.inputs[2])
                links.new(mix.outputs['Shader'], output.inputs['Surface'])
            if emitter is not None:
                source = profile['emitters'][emitter]
                bsdf.inputs['Emission Color'].default_value = tuple(source['colour']) + (1,)
                bsdf.inputs['Emission Strength'].default_value = 0
                emissive.append((bsdf, source['strength']))
            materials[key] = mat
        return key

    light_objects = [light_material(light, profile, scene['light_scale']) for light in lights]
    # Every visible face casts and bounces: receivers in the pose they are baked in (a baked mover in its stored pose),
    # the other doors in their load pose.
    charted = {member['face']['index'] for chart in charts for member in chart['members']}
    casters = [(f['points'], material(f['texture'], translucency=f.get('translucency'),
                                      no_shadow=f['index'] in shadowless), None)
               for f in scene['faces']
               if f['visible'] and not f['attributes'] & INDOOR_SKY and f['index'] not in charted]
    if casters:
        make_mesh('movers', casters, materials)

    passes = {}
    objects = []
    for page in range(len(dimensions)):
        entries = []
        for chart in charts:
            if chart['page'] != page:
                continue
            for member in chart['members']:
                uv = [(map_uv(chart['u_axis'], p), map_uv(chart['v_axis'], p)) for p in member['points']]
                entries.append((member['points'], material(member['face']['texture'], member['emitter'],
                                                           member['face'].get('translucency'),
                                                           member['face']['index'] in shadowless), uv))
        objects.append(make_mesh(f'page_{page}', entries, materials, with_uv=True))
    # Every page's receivers are in the scene (casting and bouncing) while each page bakes.
    if translucent_alphas:
        print('TRANSLUCENT', {key: round(alpha, 3) for key, alpha in translucent_alphas.items()}, flush=True)
    for page, (width, height) in enumerate(dimensions):
        obj = objects[page]
        target = bpy.data.images.new(f'page_{page}', width=width, height=height, float_buffer=True, alpha=True)
        for mat in obj.data.materials:
            node = mat.node_tree.nodes.get('BakeTarget') or mat.node_tree.nodes.new('ShaderNodeTexImage')
            node.name = 'BakeTarget'
            node.image = target
            mat.node_tree.nodes.active = node
        bpy.ops.object.select_all(action='DESELECT')
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        bake = blender_scene.render.bake
        bake.margin = 0 if profile['continuous_charts'] or profile['denoise'] else profile['padding']
        bake.margin_type = 'EXTEND'

        def bake_pixels(kind):
            target.pixels.foreach_set(np.zeros(width * height * 4, dtype=np.float32))
            bpy.ops.object.bake(type=kind)
            pixels = np.empty(width * height * 4, dtype=np.float32)
            target.pixels.foreach_get(pixels)
            return pixels.reshape(height, width, 4)

        if profile['denoise']:
            # Page objects have identity transforms, so their object normals are in BLV world axes.
            bake.normal_space = 'OBJECT'
            np.save(out / f'page_{page}_normal.npy', bake_pixels('NORMAL'))
            bake.use_pass_direct, bake.use_pass_indirect, bake.use_pass_color = False, False, True
            np.save(out / f'page_{page}_albedo.npy', bake_pixels('DIFFUSE'))
        bake.use_pass_color = False
        terms = [(term, None) for term in TERMS + (SKY_TERMS if emissive else [])]
        terms += [(f'direction_{index}', light_objects[index]) for index in directional]
        for term, source in terms:
            # The lamps' passes, then the emitters' (sky light): each with the other's sources off.
            sky = term in SKY_TERMS
            for lamp in light_objects:
                lamp.hide_render = sky or (source is not None and source != lamp)
            for bsdf, strength in emissive:
                bsdf.inputs['Emission Strength'].default_value = strength if sky else 0
            bake.use_pass_direct = term in ('direct', 'sky_direct') or source is not None
            bake.use_pass_indirect = term in ('indirect', 'sky_indirect')
            start = time.monotonic()
            pixels = bake_pixels('DIFFUSE')
            np.save(out / f'page_{page}_{term}.npy', pixels)
            if source is None:
                passes[(page, term)] = pixels
            print('BAKED', page, term, f'{width}x{height}', round(time.monotonic() - start, 1), 's',
                  float(pixels[:, :, :3].max()), flush=True)
        bpy.data.images.remove(target)
    return passes


def denoise_passes(charts, dimensions, passes, directional, out):
    """Filter scalar light contributions before forming the signed moment or dilating the atlas."""
    with ChartDenoiser(bpy.app.binary_path, bpy.context.scene.render.threads) as denoiser:
        for page in range(len(dimensions)):
            for index in directional:
                term = f'direction_{index}'
                passes[(page, term)] = np.load(out / f'page_{page}_{term}.npy', mmap_mode='c')
            albedo = np.load(out / f'page_{page}_albedo.npy', mmap_mode='r')
            normal = np.load(out / f'page_{page}_normal.npy', mmap_mode='r')
            direct = passes[(page, 'direct')]
            rgb = [pixels[:, :, :3] for (number, _), pixels in passes.items() if number == page]
            for chart in charts:
                if chart['page'] != page:
                    continue
                x, y, w, h = chart['rect']
                rect = np.s_[y:y + h, x:x + w]
                denoiser.filter_chart([pixels[rect] for pixels in rgb], albedo[rect][:, :, :3],
                                      normal[rect][:, :, :3], direct[rect][:, :, 3] > 0)


def drawn_caps(colours, masks, profile):
    """Per texel and channel, the most light the profile's `rendered_limit` `ceiling` lets the texture's mean colour
    take (colour x light <= ceiling), within `max_lighting`; `max_lighting` alone without a ceiling."""
    ceiling = (profile.get('rendered_limit') or {}).get('ceiling')
    caps = []
    for colour, mask in zip(colours, masks):
        cap = np.full(colour.shape, profile['max_lighting'], dtype=np.float32)
        if ceiling is not None:
            cap[mask] = np.minimum(cap[mask], ceiling / np.maximum(colour[mask], 1e-3))
        caps.append(cap)
    return caps


def rendered_stats(raws, colours, masks, caps, scale, weights):
    """The bake as the indoor shader draws it with no torch (sRGB texture mean x lighting, clamped at 1), over the lit
    texels by the area each stands for: mean Rec. 709 luma (0-255) and the share (%) with a channel at 1."""
    total = luma_sum = clipped = 0.0
    for raw, colour, mask, cap, weight in zip(raws, colours, masks, caps, weights):
        drawn = np.minimum(colour[mask] * np.minimum(scale * raw[mask], cap[mask]), 1.0)
        w = weight[mask]
        total += float(w.sum())
        luma_sum += float(((drawn @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)) * w).sum()) * 255
        clipped += float(w[drawn.max(axis=1) >= 0.995].sum())
    return (luma_sum / total, clipped / total * 100) if total else (0.0, 0.0)


def exposure_scale(raws, colours, masks, caps, weights, profile):
    """The profile's `rendered_limit` ({mean, clip}): the largest factor (at most 1) on all of the bake's light that
    keeps the rendered mean luma and the clipped share within it (devdocs/INDOOR_BAKED_LIGHTING.md, "Rendered limit")."""
    limit = profile.get('rendered_limit')
    if not limit:
        return 1.0

    def within(scale):
        mean, clip = rendered_stats(raws, colours, masks, caps, scale, weights)
        return mean <= limit.get('mean', 255) and clip <= limit.get('clip', 100)

    if within(1.0):
        return 1.0
    low, high = 0.0, 1.0
    for _ in range(14):
        middle = (low + high) / 2
        low, high = (middle, high) if within(middle) else (low, middle)
    return round(low, 4)


def directional_indices(selectors, scene_lights, extra_lights):
    """Resolve exported static source IDs and zero-based bake-only indices."""
    selected = {}
    for selector in selectors:
        kind, _, identifier = selector.partition(':')
        candidates = []
        if identifier.isdecimal():
            value = int(identifier)
            if kind == 'scene':
                candidates = [i for i, light in enumerate(scene_lights) if light['source'] == value]
            elif kind == 'extra' and value < len(extra_lights):
                candidates = [len(scene_lights) + value]
        if len(candidates) != 1 or candidates[0] in selected:
            raise ValueError(f'Unknown, ambiguous or repeated directional source: {selector}')
        index = candidates[0]
        selected[index] = (scene_lights + extra_lights)[index]['position']
    return selected


def chart_world_positions(chart, columns, rows):
    """Receiver positions at texel centres, reconstructed on the projected triangles."""
    x, y, w, h = chart['rect']
    member = chart['members'][0]
    normal = np.asarray(member['normal'], dtype=np.float32)
    u, v = np.asarray([chart['axis_u'], chart['axis_v']], dtype=np.float32)
    du = chart['lo'][0] + (columns - x) * chart['span'][0] / (w - 1)
    dv = chart['lo'][1] + (rows - y) * chart['span'][1] / (h - 1)
    points = du[None, :, None] * u + dv[:, None, None] * v
    if chart['projected']:
        depth = np.cross(u, v)
        # First fill with the reference plane, then reconstruct interior texels on their receiver.
        points += ((np.dot(member['points'][0], normal) - points @ normal)
                   / (normal @ depth))[:, :, None] * depth
        for receiver in chart['members']:
            verts = np.asarray(receiver['points'], dtype=np.float32)
            uv = verts @ np.stack([u, v]).T
            ii = np.flatnonzero((du >= uv[:, 0].min()) & (du <= uv[:, 0].max()))
            jj = np.flatnonzero((dv >= uv[:, 1].min()) & (dv <= uv[:, 1].max()))
            if not (len(ii) and len(jj)):
                continue
            xy = np.stack(np.meshgrid(du[ii], dv[jj]), axis=-1)
            a, b = uv[1:] - uv[0]
            det = a[0] * b[1] - a[1] * b[0]
            dx, dy = (xy - uv[0]).transpose(2, 0, 1)
            t, q = (dx * b[1] - dy * b[0]) / det, (a[0] * dy - a[1] * dx) / det
            r, c = np.where((t >= -1e-5) & (q >= -1e-5) & (t + q <= 1 + 1e-5))
            points[jj[r], ii[c]] = verts[0] + t[r, c, None] * (verts[1] - verts[0]) \
                + q[r, c, None] * (verts[2] - verts[0])
    else:
        points += np.dot(member['points'][0], normal) * normal
    return points


def directional_page(page, charts, ids, coverage, raw, lighting, scale, padding, directional, out, passes):
    """Weighted direct-light moment in BLV world axes at the covered texels."""
    height, width = ids.shape
    positions = np.zeros((height, width, 3), dtype=np.float32)
    valid = np.zeros((height, width), dtype=bool)
    for index, chart in enumerate(charts):
        if (chart['page'] != page or chart['emitter'] is not None or chart['translucent']
                or any(m['face']['mover'] or m['face'].get('liquid', False)
                       or m['face']['texture'].lower() in LIQUID_ALBEDO for m in chart['members'])):
            continue
        x, y, w, h = chart['rect']
        rows = slice(max(0, y - padding), y + h + padding)
        cols = slice(max(0, x - padding), x + w + padding)
        mask = (ids[rows, cols] == index) & (coverage[rows, cols] > 0)
        points = chart_world_positions(chart, np.arange(width)[cols], np.arange(height)[rows])
        positions[rows, cols][mask] = points[mask]
        valid[rows, cols] |= mask

    # Apply the same exposure and channel clipping as RGBM to the isolated direct passes.
    keep = np.clip(lighting[valid] / np.maximum(raw[valid], 1e-8), 0, 1)
    total = np.zeros(np.count_nonzero(valid), dtype=np.float32)
    moment = np.zeros((len(total), 3), dtype=np.float32)
    points = positions[valid]
    for index, position in directional.items():
        term = f'direction_{index}'
        pixels = passes.get((page, term))
        if pixels is None:
            pixels = np.load(out / f'page_{page}_{term}.npy', mmap_mode='r')
        direct = np.maximum(pixels[valid, :3], 0) * keep * scale
        weight = direct @ LUMA
        offset = np.asarray(position, dtype=np.float32) - points
        distance = np.linalg.norm(offset, axis=1)
        moment += offset * (weight / np.maximum(distance, 1e-8))[:, None]
        total += weight
    denominator = np.maximum(np.maximum(lighting[valid] @ LUMA, total), 1e-8)
    vectors = np.zeros_like(positions)
    vectors[valid] = moment / denominator[:, None]
    return vectors


def compose(scene, charts, dimensions, profile, passes, colour_of, directional=None, out=None):
    """RGBM pages, per-sector actor ambient, rendered statistics and optional encoded direction pages.
    colour_of(texture) is the texture's mean sRGB colour."""
    ids = chart_ids(charts, dimensions, profile['padding'])
    pages = []
    directions = []
    sector_sum = np.zeros((scene['sector_count'], 3))
    sector_weight = np.zeros(scene['sector_count'])
    floors = np.array([profile['ambient_scale'] * scene['sector_ambient'][chart['sector']] for chart in charts]
                      + [0.0], dtype=np.float32)
    ambient_colour = np.array(profile['ambient_colour'], dtype=np.float32)
    emitter_display = {index: np.array(emitter['colour'], dtype=np.float32) * emitter['display']
                       for index, emitter in enumerate(profile['emitters'])}
    glass_floor = {texture.lower(): np.array(glass['colour'], dtype=np.float32) * glass['display']
                   for glass in profile['glass'] for texture in glass['textures']}
    # A chart may join coplanar faces of several textures: its colour is their mean by area.
    chart_colours, chart_areas = [], []
    for chart in charts:
        areas = [math.sqrt(sum(v * v for v in newell_normal(member['points']))) / 2 for member in chart['members']]
        colours = [colour_of(member['face']['texture']) for member in chart['members']]
        chart_colours.append(np.average(colours, axis=0, weights=areas) if sum(areas) > 0 else colours[0])
        chart_areas.append(sum(areas))
    chart_colours = np.array(chart_colours + [np.zeros(3)], dtype=np.float32)
    lit_chart = np.array([chart['emitter'] is None for chart in charts] + [False])
    raws, fills, coverages, colours, masks = [], [], [], [], []
    for page, (width, height) in enumerate(dimensions):
        direct = passes[(page, 'direct')]
        indirect = passes[(page, 'indirect')]
        coverage = np.minimum(direct[:, :, 3], 1)
        bounce = masked_blur(indirect[:, :, :3], coverage, ids[page], profile['blur_radius'])
        # `ambient_colour` (opt-in, default white) tints the ambient floor: MM9's WorldInfo AmbientLight is coloured
        # (Connecting Tunnels: 15/25/35), and its lightmaps show it wherever no light reaches.
        floor = floors[ids[page]][:, :, None] * ambient_colour
        # The bounce is of the unscaled direct light, so it scales with it too.
        fill = profile['direct_scale'] * profile['bounce_scale'] * bounce + floor
        if (page, 'sky_direct') in passes:
            # Sky light through windows and skylights: soft, so its direct part is blurred with its bounce; it counts
            # as fill for the actors' ambient.
            sky_direct = masked_blur(passes[(page, 'sky_direct')][:, :, :3], coverage, ids[page], 1)
            sky_bounce = masked_blur(passes[(page, 'sky_indirect')][:, :, :3], coverage, ids[page],
                                     profile['blur_radius'])
            fill = fill + profile['sky_scale'] * (sky_direct + profile['sky_bounce_scale'] * sky_bounce)
        raws.append(profile['direct_scale'] * direct[:, :, :3] + fill)
        fills.append(fill)
        coverages.append(coverage)
        colours.append(chart_colours[ids[page]])
        masks.append((coverage > 0) & lit_chart[ids[page]])
    # Each lit texel stands for its chart's area over the chart's lit texels (a small chart has a minimum size and a
    # margin, so plain texel counts would overweight trims and edges).
    counts = np.zeros(len(charts) + 1)
    for page in range(len(dimensions)):
        counts += np.bincount(ids[page][masks[page]], minlength=len(charts) + 1)[:len(charts) + 1]
    texel_area = np.array(chart_areas + [0.0]) / np.maximum(counts, 1)
    weights = [texel_area[ids[page]].astype(np.float32) for page in range(len(dimensions))]
    caps = drawn_caps(colours, masks, profile)
    scale = exposure_scale(raws, colours, masks, caps, weights, profile)
    for page, (width, height) in enumerate(dimensions):
        raw, fill, coverage = raws[page], fills[page] * scale, coverages[page]
        # MM9's lightmaps clip at their full value where its lights overlap; `max_lighting` is that ceiling per channel
        # (and a `rendered_limit` ceiling lower on bright textures).
        lighting = np.minimum(scale * raw, caps[page])
        lighting[ids[page] < 0] = 0
        if directional:
            vectors = directional_page(page, charts, ids[page], coverage, scale * raw, lighting,
                                       scale * profile['direct_scale'], profile['padding'], directional, out, passes)
        if profile['continuous_charts'] or profile['denoise']:
            sources = dilation_sources(coverage, ids[page], profile['padding'])
            lighting = lighting.reshape(-1, 3)[sources]
            if directional:
                vectors = vectors.reshape(-1, 3)[sources]
        if directional:
            directions.append(rle_bgra(encode_moment(vectors, profile['direction_share_scale'])))
        # Translucent glass at least as bright as the profile's `glass` level for its texture (MM9's preprocessor
        # lights a translucent surface from both sides, unshadowed; the bake gives a pane only its front's light).
        for index, chart in enumerate(charts):
            texture = chart['members'][0]['face']['texture'].lower() if chart['translucent'] else None
            if texture in glass_floor and chart['page'] == page:
                x, y, w, h = chart['rect']
                pad = profile['padding']
                region = ids[page][max(0, y - pad):y + h + pad, max(0, x - pad):x + w + pad] == index
                block = lighting[max(0, y - pad):y + h + pad, max(0, x - pad):x + w + pad]
                block[region] = np.maximum(block[region], glass_floor[texture])
        # An emitter's own faces show the light: the sky or the lit pane at its display brightness.
        for index, chart in enumerate(charts):
            if chart['page'] == page and chart['emitter'] is not None:
                x, y, w, h = chart['rect']
                pad = profile['padding']
                region = ids[page][max(0, y - pad):y + h + pad, max(0, x - pad):x + w + pad] == index
                lighting[max(0, y - pad):y + h + pad, max(0, x - pad):x + w + pad][region] = \
                    np.minimum(emitter_display[chart['emitter']], 4)
        pages.append(np.concatenate([lighting, np.ones((height, width, 1), dtype=np.float32)], axis=2))
        for index, chart in enumerate(charts):
            if chart['page'] != page or chart['emitter'] is not None:
                continue
            x, y, w, h = chart['rect']
            region = fill[y:y + h, x:x + w][coverage[y:y + h, x:x + w] > 0]
            if len(region):
                sector_sum[chart['sector']] += region.sum(axis=0)
                sector_weight[chart['sector']] += len(region)
    sector_ambient = []
    for sector in range(scene['sector_count']):
        if sector_weight[sector] > 0:
            sector_ambient.append(tuple(float(v) for v in np.clip(sector_sum[sector] / sector_weight[sector], 0, 4)))
        else:
            value = scale * profile['ambient_scale'] * scene['sector_ambient'][sector]
            sector_ambient.append(tuple(float(value * c) for c in ambient_colour))
    before = rendered_stats(raws, colours, masks, [np.full(c.shape, profile['max_lighting'], dtype=np.float32)
                                                   for c in colours], 1.0, weights)
    after = rendered_stats(raws, colours, masks, caps, scale, weights)
    stats = {'exposure_scale': scale, 'rendered_mean': round(after[0], 1), 'rendered_clip': round(after[1], 2),
             'unlimited_mean': round(before[0], 1), 'unlimited_clip': round(before[1], 2)}
    print('RENDERED', json.dumps(stats), flush=True)
    return pages, sector_ambient, stats, directions


def write_lighting(path, scene, charts, dimensions, pages, sector_ambient, deps, geometry_hash):
    faces = [None] * scene['face_count']
    for chart in charts:
        for member in chart['members']:
            faces[member['face']['index']] = (chart['page'], chart['u_axis'], chart['v_axis'])
    face_records = b''.join(
        struct.pack('<HH8f', NO_PAGE, 0, *([0.0] * 8)) if record is None
        else struct.pack('<HH8f', record[0], 1, *record[1], *record[2]) for record in faces)
    sector_records = b''.join(struct.pack('<3f', *value) for value in sector_ambient)
    dependency_records = b''
    for name, digest in sorted(deps.items()):
        encoded = name.encode()
        dependency_records += struct.pack('<IQ', len(encoded), digest) + encoded
    payloads = [rle_bgra(rgbm(page)) for page in pages]
    if len(payloads) >= NO_PAGE:
        raise ValueError('Indoor bake has too many physical pages')
    page_offset = HEADER
    face_offset = page_offset + 16 * len(payloads)
    sector_offset = face_offset + len(face_records)
    dependency_offset = sector_offset + len(sector_records)
    pixel_offset = dependency_offset + len(dependency_records)
    page_records = b''
    cursor = pixel_offset
    for (width, height), payload in zip(dimensions, payloads):
        page_records += struct.pack('<4I', width, height, cursor, len(payload))
        cursor += len(payload)
    header = MAGIC + struct.pack('<IIQ10I', VERSION, HEADER, geometry_hash, scene['face_count'],
                                 scene['sector_count'], len(payloads), len(deps), page_offset, face_offset,
                                 sector_offset, dependency_offset, pixel_offset, cursor)
    assert len(header) == HEADER
    data = header + page_records + face_records + sector_records + dependency_records + b''.join(payloads)
    assert len(data) == cursor
    path.write_bytes(data)
    return sum(len(p) for p in payloads)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--profile', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--samples', type=int)
    parser.add_argument('--assets', type=Path, default=ROOT / 'assets_dev',
                        help='Runtime asset tree holding the map (default assets_dev; a review root: its root)')
    parser.add_argument('--sources', type=Path, action='append', default=[],
                        help='Extra source art root beside the sibling assets_source')
    parser.add_argument('--game-binary', type=Path, default=ROOT / 'build/game/openyamm')
    parser.add_argument('--recompose', action='store_true',
                        help='Reuse the saved Cycles passes in --output; only the scales of the profile change')
    parser.add_argument('--layout-only', action='store_true',
                        help='chart and pack the faces only: flat grey pages, no render (the base of a lightmap '
                             'transfer, which fills nearly every texel; devdocs/mm9_rework/MM9_LIGHTMAP_TRANSFER.md)')
    parser.add_argument('--skip-textures', default='',
                        help='comma-separated textures whose faces take no chart (terrain drawn without lightmaps)')
    parser.add_argument('--keep-faces', default='',
                        help='comma-separated face indices charted despite --skip-textures (terrain exclude_faces)')
    parser.add_argument('--units-per-texel', type=float,
                        help="texel spacing in native units (default: the profile's)")
    parser.add_argument('--extra-lights', type=Path,
                        help='JSON list of bake-only lights ({position, radius, color, alpha}, native units; '
                             'with direction and fov (full cone, degrees): a spot)')
    parser.add_argument('--directional', action='append', metavar='scene:ID|extra:INDEX',
                        help='Isolate this static light in an extra Cycles direct pass per page (repeatable)')
    args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:])
    if args.directional and args.layout_only:
        parser.error('--directional requires rendered passes')
    if args.recompose and args.layout_only:
        parser.error('--recompose requires rendered passes')
    assets = args.assets.resolve()
    extra_sources = [path.resolve() for path in args.sources]
    profile = load_profile(args.profile, args.samples)
    if args.units_per_texel is not None:
        if not math.isfinite(args.units_per_texel) or args.units_per_texel <= 0:
            parser.error('--units-per-texel must be positive and finite')
        profile['units_per_texel'] = args.units_per_texel
    if args.layout_only:
        profile['layout_only'] = True
    if args.skip_textures:
        profile['skip_textures'] = sorted({t.strip().lower() for t in args.skip_textures.split(',') if t.strip()})
    if args.keep_faces:
        profile['keep_faces'] = sorted({int(f) for f in args.keep_faces.split(',') if f.strip()})
    out = args.output
    out.mkdir(parents=True, exist_ok=True)
    scene_path = out / 'scene.json'
    if not args.recompose:
        subprocess.check_call([str(args.game_binary), '--asset-root', str(assets), '--world', profile['world'],
                               '--headless-export-indoor-bake-scene', profile['map'], str(scene_path)], cwd=ROOT,
                              stdout=subprocess.DEVNULL)
    scene = json.loads(scene_path.read_text())
    output = out / Path(scene['geometry_path']).with_suffix('.lighting').name
    if scene['map'].lower() != profile['map'].lower():
        raise ValueError('The exported scene is of another map')
    deps = {}

    def dependency(path):
        deps[dependency_name(assets, path, extra_sources)] = fnv(path.read_bytes())

    geometry = assets / scene['geometry_path']
    geometry_bytes = geometry.read_bytes()
    geometry_hash = fnv(geometry_bytes)
    # The saved passes belong to the geometry they were baked from: recomposing them for a changed map is refused.
    baked_geometry = out / 'baked_geometry.json'
    if args.recompose:
        if json.loads(baked_geometry.read_text())['hash'] != geometry_hash:
            raise ValueError('The map changed since its passes were baked; bake it again (without --recompose)')
    else:
        baked_geometry.write_text(json.dumps({'hash': geometry_hash}) + '\n')
    dependency(geometry)
    if scene['scene_path']:
        dependency(assets / scene['scene_path'])
    recipe_name = Path(scene['geometry_path']).with_suffix('.bake.json')
    # Bake-only lights (the converter's lights over the runtime's cap) are part of the recipe: the saved passes hold them.
    extra_lights_path = out / 'extra_lights.json'
    if not args.recompose:
        extra = json.loads(args.extra_lights.read_text()) if args.extra_lights else []
        extra_lights_path.write_text(json.dumps(extra) + '\n')
    extra_lights = json.loads(extra_lights_path.read_text()) if extra_lights_path.exists() else []
    for light in extra_lights:
        if light['radius'] <= 0 or len(light['position']) != 3 or len(light['color']) != 3:
            raise ValueError('Invalid extra light: ' + json.dumps(light))
    selectors_path = out / 'directional_sources.json'
    receipt = out / 'directional_trace.json'
    if not args.recompose:
        receipt.unlink(missing_ok=True)
    if args.recompose:
        selectors = json.loads(selectors_path.read_text()) if selectors_path.exists() else []
        if args.directional and args.directional != selectors:
            raise ValueError('Directional sources changed since the saved passes')
    else:
        selectors = args.directional or []
        selectors_path.write_text(json.dumps(selectors) + '\n')
    directional = directional_indices(selectors, scene['lights'], extra_lights)
    recipe = {'profile': profile, 'extra_lights': extra_lights, 'backend': bpy.app.version_string,
              'producer_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'geometry_helper_sha256': hashlib.sha256(
                  Path(__file__).with_name('bake_geometry.py').read_bytes()).hexdigest()}
    if profile['denoise']:
        recipe['denoise_helper_sha256'] = hashlib.sha256(Path(__file__).with_name('bake_denoise.py').read_bytes()).hexdigest()

    # Every drawn face's texture (its mean colour is what light bounces off).
    texture_paths, _ = bake_texture_paths(assets, scene['world'], extra_sources)
    liquid_colours, liquids_path = liquid_face_colours(assets, scene['world'])
    LIQUID_ALBEDO.update(liquid_colours)
    emitters = classify_emitters(scene, profile)
    charts, dimensions = build_charts(scene, profile, emitters)
    print('EMITTERS', len(emitters), 'faces;', 'extra lights', len(extra_lights), flush=True)
    texels = sum(w * h for w, h in dimensions)
    print('CHARTS', len(charts), 'pages', dimensions, 'texels', texels, flush=True)
    start = time.monotonic()
    direction_deps = deps.copy()
    for texture in sorted({f['texture'].lower() for f in scene['faces']
                           if f['visible'] and not f['attributes'] & INDOOR_SKY}):
        if texture in liquid_colours:
            if profile['continuous_charts'] or texture not in texture_paths:
                dependency(liquids_path[texture])
            elif directional:
                path = liquids_path[texture]
                direction_deps[dependency_name(assets, path, extra_sources)] = fnv(path.read_bytes())
        if texture not in texture_paths and texture in liquid_colours:
            continue
        if texture not in texture_paths:
            raise ValueError('Missing authoritative bake material: ' + texture)
        dependency(texture_paths[texture])
    # Saved passes with projected UVs or separate direction must match all tracing inputs.
    traced = directional or profile['continuous_charts'] or profile['denoise'] or receipt.exists()
    if traced:
        compose_keys = {'direct_scale', 'bounce_scale', 'ambient_scale', 'ambient_colour',
                        'blur_radius', 'sky_scale', 'sky_bounce_scale', 'max_lighting', 'rendered_limit',
                        'direction_share_scale'}
        trace = {'profile': {key: value for key, value in profile.items() if key not in compose_keys},
                 'scene': hashlib.sha256(scene_path.read_bytes()).hexdigest(),
                 'inputs': {**deps, **direction_deps}, 'sources': selectors, 'extra_lights': extra_lights,
                 'backend': bpy.app.version_string, 'producer': recipe['producer_sha256'],
                 'geometry_helper': recipe['geometry_helper_sha256']}
        if profile['denoise']:
            trace['denoise_helper'] = recipe['denoise_helper_sha256']
        signature = hashlib.sha256(json.dumps(trace, sort_keys=True).encode()).hexdigest()
        if args.recompose and (not receipt.exists() or json.loads(receipt.read_text())['sha256'] != signature):
            raise ValueError('Trace inputs changed; bake again without --recompose')
    (out / recipe_name.name).write_text(json.dumps(recipe, sort_keys=True, indent=2) + '\n')
    deps[str(recipe_name)] = fnv((out / recipe_name.name).read_bytes())
    directions = []
    denoise_seconds = 0.0
    bpy.context.scene.render.threads_mode = 'FIXED'
    bpy.context.scene.render.threads = int(os.environ.get('SAFE_HEAVY_JOBS', '4'))
    if args.layout_only:
        # Flat mid grey on every chart (its padding too): the transfer replaces it with MM9's own lightmap texels and
        # scales what remains to the MM9 light around it; the transfer also recomputes the actor ambient.
        ids = chart_ids(charts, dimensions, profile['padding'])
        pages = []
        for page, (width, height) in enumerate(dimensions):
            lighting = np.where((ids[page] >= 0)[:, :, None], np.float32(0.5), np.float32(0.0))
            lighting = np.repeat(lighting, 3, axis=2)
            pages.append(np.concatenate([lighting, np.ones((height, width, 1), dtype=np.float32)], axis=2))
        rendered = {}
        sector_ambient = [tuple(float(profile['ambient_scale'] * value) for _ in range(3))
                          for value in scene['sector_ambient']]
        bake_seconds = time.monotonic() - start
    else:
        if args.recompose:
            terms = TERMS + (SKY_TERMS if emitters else [])
            passes = {(page, term): np.load(out / f'page_{page}_{term}.npy')
                      for page in range(len(dimensions)) for term in terms}
        else:
            passes = bake_passes(scene, charts, dimensions, profile, texture_paths, out,
                                 scene['lights'] + extra_lights, emitters, directional)
            if traced:
                receipt.write_text(json.dumps({'sha256': signature}) + '\n')
        if profile['denoise']:
            filter_start = time.monotonic()
            denoise_passes(charts, dimensions, passes, directional, out)
            denoise_seconds = time.monotonic() - filter_start
            print('DENOISED', round(denoise_seconds, 1), 's', flush=True)
        bake_seconds = time.monotonic() - start
        display = {}

        def colour_of(texture):
            texture = texture.lower()
            if texture not in display:
                display[texture] = (np.array(LIQUID_ALBEDO[texture], dtype=np.float32) ** (1 / 2.2)
                                    if texture not in texture_paths else
                                    texture_display_colour(texture_paths[texture]))
            return display[texture]

        pages, sector_ambient, rendered, directions = compose(
            scene, charts, dimensions, profile, passes, colour_of, directional, out)
    compressed = write_lighting(output, scene, charts, dimensions, pages, sector_ambient, deps, geometry_hash)
    if directions:
        lighting_name = str(Path(scene['geometry_path']).with_suffix('.lighting'))
        write_lightdir(output, lighting_name, dimensions, directions, geometry_hash, direction_deps)
    else:
        output.with_suffix('.lightdir').unlink(missing_ok=True)
    report = {'profile': profile, 'blender': bpy.app.version_string, 'charts': len(charts),
              'faces_lightmapped': sum(len(c['members']) for c in charts), 'face_count': scene['face_count'],
              'movers_lightmapped': sum(1 for c in charts for m in c['members'] if m['face']['mover']),
              'emitter_faces': len(emitters),
              'translucent_faces': sum(1 for f in scene['faces'] if 'translucency' in f),
              'lights': len(scene['lights']), 'extra_lights': len(extra_lights), 'pages': dimensions, 'texels': texels,
              'directional_sources': selectors, 'directional_bytes': sum(map(len, directions)),
              'compressed_bytes': compressed, 'output_bytes': output.stat().st_size,
              'bake_seconds': round(bake_seconds, 1), 'denoise_seconds': round(denoise_seconds, 1),
              'recomposed': args.recompose,
              'rendered': rendered,
              'sector_ambient': sector_ambient, 'dependencies': deps,
              'output_sha256': hashlib.sha256(output.read_bytes()).hexdigest()}
    (out / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    print('OUTPUT', output, flush=True)


if __name__ == '__main__':
    main()
