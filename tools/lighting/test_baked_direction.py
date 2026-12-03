import json
import struct
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np

from bake_geometry import fnv, rle_bgra
from bake_lamps import Lamps, encode_pages
from baked_direction import HEADER, MAGIC, encode_moment, lightdir_dependencies, write_lightdir
import stale_bakes
from test_bake_lamps import unrle


class BakedDirectionTests(unittest.TestCase):
    def test_indoor_moment_and_outdoor_lamp_encode_the_same_direction_and_share(self):
        toward = np.array([[[1, 0, 0], [0, -1, 0], [0, 0, 1], [.6, 0, -.8], [0, 0, 0]]])
        share = np.array([[.25, .75, 1, .5, 0]])
        light = np.repeat((share > 0)[..., None], 3, axis=-1).astype(float)
        lamps = encode_pages([(light, toward, share)], Lamps([]))
        light_bytes = int.from_bytes(lamps[8:12], 'little')
        lamp_direction = unrle(lamps[16 + light_bytes:], 5)
        indoor = encode_moment(toward * share[..., None])
        self.assertEqual(indoor, b''.join(lamp_direction))
        self.assertEqual(indoor, bytes((128, 128, 255, 64, 128, 0, 128, 191, 255, 128, 128, 255,
                                       25, 128, 204, 128, 128, 128, 128, 0)))
        self.assertEqual(encode_moment(np.array([[[2., 0, 0], [0, 0, 1e-5]]])),
                         bytes((128, 128, 255, 255, 128, 128, 128, 0)))

    def test_share_scale_changes_only_alpha_until_it_reaches_zero(self):
        moments = np.array([[[.25, 0, 0], [0, -2, 0], [0, 0, 0]]], dtype=np.float32)
        for scale, shares in ((1.0, (64, 255)), (1.5, (96, 255)), (.5, (32, 128))):
            self.assertEqual(encode_moment(moments, scale),
                             bytes((128, 128, 255, shares[0], 128, 0, 128, shares[1], 128, 128, 128, 0)))
        self.assertEqual(encode_moment(moments, 0.0), bytes((128, 128, 128, 0)) * 3)

    def test_direction_dependencies_include_the_exact_bake(self):
        with tempfile.TemporaryDirectory() as directory:
            assets = Path(directory)
            maps = assets / 'worlds/test/maps'
            maps.mkdir(parents=True)
            lighting = maps / 'test.lighting'
            native = maps / 'test.blv'
            scene = maps / 'test.scene.yml'
            direction = maps / 'test.lightdir'
            native.write_bytes(b'BLV fixture')
            scene.write_text('lights: []\n')
            def asset_name(file):
                return file.relative_to(assets).as_posix()

            sources = {asset_name(file): fnv(file.read_bytes()) for file in (native, scene)}
            native_name = asset_name(native).encode()
            geometry = sources[asset_name(native)]
            dependency = struct.pack('<IQ', len(native_name), geometry) + native_name
            pixels = rle_bgra(bytes((64, 64, 64, 32)))
            pixel_offset = 80 + len(dependency)
            header = struct.pack('<8sIIQ10I', b'OYILIT1\0', 1, 64, geometry, 0, 0, 1, 1,
                                 64, 80, 80, 80, pixel_offset, pixel_offset + len(pixels))
            data = header + struct.pack('<IIII', 1, 1, pixel_offset, len(pixels)) + dependency + pixels
            lighting.write_bytes(data)
            payload = rle_bgra(bytes((128, 128, 255, 64)))
            write_lightdir(lighting, asset_name(lighting), [(1, 1)], [payload], sources[asset_name(native)], sources)
            self.assertEqual(HEADER.unpack_from(direction.read_bytes()),
                             (MAGIC, 1, HEADER.size, sources[asset_name(native)], len(data), fnv(data), 1))
            self.assertEqual(dict(lightdir_dependencies(direction)), {**sources, asset_name(lighting): fnv(data)})
            cache_path = assets / 'audit/cache.json'
            scan_time = lighting.stat().st_ctime_ns
            with (
                patch.object(stale_bakes, 'CACHE', cache_path),
                patch.object(stale_bakes, 'time_ns', return_value=scan_time),
            ):
                self.assertEqual(stale_bakes.stale_bakes(assets), {})
                self.assertNotIn(str(lighting.resolve()), json.loads(cache_path.read_text()))
                # Change the bake without changing its size or any dependency record.
                changed = bytearray(data)
                changed[-1] ^= 1
                lighting.write_bytes(changed)
                scene.unlink()
                self.assertEqual(stale_bakes.stale_bakes(assets)[asset_name(direction)],
                                 [asset_name(lighting), asset_name(scene)])
