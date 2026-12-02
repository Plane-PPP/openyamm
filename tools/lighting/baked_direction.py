"""The BGRA8 direction/share codec for baked lights and the indoor companion file."""
from pathlib import Path
import struct

import numpy as np

from bake_geometry import fnv

MAGIC = b'OYMLDR1\0'
HEADER = struct.Struct('<8sIIQQQI')
PAGE = struct.Struct('<III')
DEPENDENCY = struct.Struct('<IQ')


def encode_direction(toward, share, lit):
    """Store the world-space unit vector in BGR (zyx) and its share of the light in alpha."""
    direction = np.empty((*share.shape, 4), dtype=np.uint8)
    direction[..., :3] = np.rint((toward[..., ::-1] * 0.5 + 0.5) * 255)
    direction[..., 3] = np.rint(share * 255)
    direction[~lit] = (128, 128, 128, 0)
    return direction.tobytes()


def encode_moment(moment, share_scale=1.0):
    """The length of the traced direct-light moment is the share arriving from its direction."""
    length = np.linalg.norm(moment, axis=-1)
    share = np.minimum(length, 1)
    if share_scale != 1.0:
        share = np.minimum(share.astype(np.float64) * share_scale, 1)
    toward = np.divide(moment, length[..., None], out=np.zeros_like(moment), where=length[..., None] > 0)
    return encode_direction(toward, share, np.rint(share * 255) > 0)


def write_lightdir(lighting, lighting_name, dimensions, pages, geometry_hash, dependencies):
    """Write one RLE direction page over every base RGBM page, beside its exact bake."""
    data = lighting.read_bytes()
    digest = fnv(data)
    dependencies = {**dependencies, lighting_name: digest}
    output = bytearray(HEADER.pack(MAGIC, 1, HEADER.size, geometry_hash, len(data), digest, len(pages)))
    for (width, height), payload in zip(dimensions, pages, strict=True):
        output += PAGE.pack(width, height, len(payload)) + payload
    output += struct.pack('<I', len(dependencies))
    for name, digest in sorted(dependencies.items()):
        path = name.encode()
        output += DEPENDENCY.pack(len(path), digest) + path
    target = lighting.with_suffix('.lightdir')
    temporary = target.with_suffix('.lightdir.tmp')
    temporary.write_bytes(output)
    temporary.replace(target)


def lightdir_dependencies(path):
    """(asset path, FNV-1a hash) records of an installed indoor direction sidecar."""
    data = Path(path).read_bytes()
    if len(data) < HEADER.size:
        raise ValueError(f'Truncated indoor light direction header: {path}')
    magic, version, header_size, _, _, _, pages = HEADER.unpack_from(data)
    if (magic, version, header_size) != (MAGIC, 1, HEADER.size) or not 1 <= pages < 65535:
        raise ValueError(f'Invalid indoor light direction header: {path}')
    cursor = header_size
    for _ in range(pages):
        if cursor + PAGE.size > len(data):
            raise ValueError(f'Truncated indoor light direction page: {path}')
        width, height, size = PAGE.unpack_from(data, cursor)
        cursor += PAGE.size
        if not (1 <= width <= 4096 and 1 <= height <= 4096 and 0 < size <= len(data) - cursor):
            raise ValueError(f'Invalid indoor light direction page: {path}')
        cursor += size
    if cursor + 4 > len(data):
        raise ValueError(f'Missing indoor light direction dependencies: {path}')
    count, = struct.unpack_from('<I', data, cursor)
    cursor += 4
    if not 2 <= count <= 100000:
        raise ValueError(f'Invalid indoor light direction dependency count: {path}')
    dependencies = []
    for _ in range(count):
        if cursor + DEPENDENCY.size > len(data):
            raise ValueError(f'Truncated indoor light direction dependency: {path}')
        length, digest = DEPENDENCY.unpack_from(data, cursor)
        cursor += DEPENDENCY.size
        if not 0 < length <= min(1024, len(data) - cursor):
            raise ValueError(f'Invalid indoor light direction dependency: {path}')
        dependencies.append((data[cursor:cursor + length].decode(), digest))
        cursor += length
    if cursor != len(data):
        raise ValueError(f'Invalid indoor light direction length: {path}')
    return dependencies
