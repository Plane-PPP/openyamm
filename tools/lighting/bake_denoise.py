"""Open Image Denoise on independent UV charts using Blender's OIDN 2 library."""
import ctypes as c
from ctypes.util import find_library
from pathlib import Path
import sys

import numpy as np


def load_oidn(blender):
    directory = Path(blender).resolve().parent
    if sys.platform == 'win32':
        bundled = directory / 'OpenImageDenoise.dll'
    elif sys.platform == 'darwin':
        bundled = directory / '../Resources/lib/libOpenImageDenoise.2.dylib'
    else:
        bundled = directory / 'lib/libOpenImageDenoise.so.2'
    library = str(bundled) if bundled.is_file() else find_library('OpenImageDenoise')
    if not library:
        raise RuntimeError('The denoise profile needs an OIDN 2 shared library (bundled with Blender 5.3)')
    return c.CDLL(library)


class ChartDenoiser:
    def __init__(self, blender, threads):
        self.api = load_oidn(blender)
        self.filters = {}
        pointer, name, integer, size = c.c_void_p, c.c_char_p, c.c_int, c.c_size_t
        signatures = {
            'oidnNewDevice': (pointer, integer),
            'oidnSetDeviceInt': (None, pointer, name, integer),
            'oidnSetDeviceBool': (None, pointer, name, c.c_bool),
            'oidnCommitDevice': (None, pointer),
            'oidnGetDeviceError': (integer, pointer, c.POINTER(name)),
            'oidnNewFilter': (pointer, pointer, name),
            'oidnSetSharedFilterImage': (None, pointer, name, pointer, integer, size, size, size, size, size),
            'oidnSetFilterBool': (None, pointer, name, c.c_bool),
            'oidnCommitFilter': (None, pointer),
            'oidnExecuteFilter': (None, pointer),
            'oidnReleaseFilter': (None, pointer),
            'oidnReleaseDevice': (None, pointer),
        }
        for function, (result, *arguments) in signatures.items():
            call = getattr(self.api, function)
            call.restype, call.argtypes = result, arguments
        self.device = self.api.oidnNewDevice(1)  # OIDN_DEVICE_TYPE_CPU
        try:
            self.check()
            self.api.oidnSetDeviceInt(self.device, b'numThreads', threads)
            self.api.oidnSetDeviceBool(self.device, b'setAffinity', False)
            self.api.oidnCommitDevice(self.device)
            self.check()
        except Exception:
            self.__exit__()
            raise

    def check(self):
        message = c.c_char_p()
        code = self.api.oidnGetDeviceError(self.device, c.byref(message))
        if code:
            detail = (message.value or b'Unknown error').decode(errors='replace')
            raise RuntimeError(f'OIDN error {code}: {detail}')

    def __enter__(self):
        return self

    def __exit__(self, *_):
        for handle, *_ in self.filters.values():
            self.api.oidnReleaseFilter(handle)
        if self.device:
            self.api.oidnReleaseDevice(self.device)

    def buffers(self, height, width):
        # Share committed filters across similarly sized charts. Extend all sides by at least four texels.
        alignment, border = 16, 4
        shape = tuple((length + 2 * border + alignment - 1) // alignment * alignment
                      for length in (height, width)) + (3,)
        if shape not in self.filters:
            # Keep the small size classes and one larger chart to bound retained image memory.
            if max(shape) > 64:
                for old in [key for key in self.filters if max(key) > 64]:
                    self.api.oidnReleaseFilter(self.filters.pop(old)[0])
            images = [np.empty(shape, dtype=np.float32) for _ in range(4)]
            handle = self.api.oidnNewFilter(self.device, b'RT')
            self.check()
            self.filters[shape] = (handle, *images)
            for name, image in zip((b'color', b'albedo', b'normal', b'output'), images):
                self.api.oidnSetSharedFilterImage(handle, name, image.ctypes.data, 3,  # OIDN_FORMAT_FLOAT3
                                                  shape[1], shape[0], 0, 0, 0)
            self.api.oidnSetFilterBool(handle, b'hdr', True)
            self.api.oidnSetFilterBool(handle, b'cleanAux', True)
            self.api.oidnCommitFilter(handle)
            self.check()
        return self.filters[shape]

    def filter_chart(self, passes, albedo, normal, coverage):
        if np.count_nonzero(coverage) < 2:
            return
        # Tiny or unlit charts often have a constant pass. Keep those samples exact.
        varying = []
        for pixels in passes:
            samples = pixels[coverage]
            if np.any(samples != samples[0]):
                varying.append(pixels)
        if not varying:
            return
        h, w = coverage.shape
        handle, color, albedo_input, normal_input, result = self.buffers(h, w)
        y, x = (result.shape[0] - h) // 2, (result.shape[1] - w) // 2
        ys = np.clip(np.arange(result.shape[0]) - y, 0, h - 1)
        xs = np.clip(np.arange(result.shape[1]) - x, 0, w - 1)
        # Extend holes and borders using the nearest covered column of the nearest nonempty row.
        rows = nearest_indices(coverage.any(axis=1))[ys, None]
        columns = nearest_indices(coverage)[rows, xs]
        albedo_input[:] = np.clip(albedo[rows, columns], 0, 1)
        normal_input[:] = np.clip(normal[rows, columns] * 2 - 1, -1, 1)
        for pixels in varying:
            color[:] = np.maximum(pixels[rows, columns], 0)
            self.api.oidnExecuteFilter(handle)
            self.check()
            pixels[coverage] = np.maximum(result[y:y + h, x:x + w][coverage], 0)


def nearest_indices(mask):
    """Nearest occupied index in each row; callers select nonempty rows."""
    indices = np.arange(mask.shape[-1])
    left = np.maximum.accumulate(np.where(mask, indices, -2 * len(indices)), axis=-1)
    right = np.minimum.accumulate(np.where(mask, indices, 3 * len(indices))[..., ::-1], axis=-1)[..., ::-1]
    return np.where(indices - left <= right - indices, left, right)
