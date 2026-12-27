"""Local Python binding for PixelDiff. Run ./build.sh first."""
import ctypes as C
import sys
from pathlib import Path
from ctypes import POINTER, c_int32, c_size_t, c_uint64, c_uint8

_ext = "dylib" if sys.platform == "darwin" else "so"
_lib = C.CDLL(str(Path(__file__).resolve().parent / "build" / f"libpixeldiff.{_ext}"), mode=C.RTLD_LOCAL)
_lib.blood_thread_enter.argtypes = []
_lib.blood_thread_enter.restype = c_int32
_lib.blood_thread_leave.argtypes = []
_lib.blood_thread_leave.restype = None
_run = _lib.bk_pixeldiff
_run.argtypes = [POINTER(c_uint8), c_size_t, POINTER(c_uint8), c_size_t, c_uint64, c_uint8, POINTER(c_uint64), c_size_t]
_run.restype = c_uint64


def _array(kind, seq):
    if kind is C.c_uint8 and isinstance(seq, bytes) and seq:
        return (kind * len(seq)).from_buffer_copy(seq)
    values = list(seq)
    if any(not isinstance(x, int) or kind(x).value != x for x in values):
        raise ValueError("Element outside the native integer range")
    return (kind * max(1, len(values)))(*values)


def _call(out, *args):
    for i, arg in enumerate(args):
        if isinstance(arg, C.Array) and args[i + 1] > len(arg):
            raise ValueError("Input length changed during conversion")
    if _lib.blood_thread_enter():
        raise RuntimeError("Blood runtime unavailable")
    try:
        n = _run(*args, out, len(out))
        if not 1 <= n <= len(out) + 1:
            raise ValueError("Invalid input or native kernel failure")
        return out[:n - 1]
    finally:
        _lib.blood_thread_leave()


def diff(a, b, width, threshold=1):
    if not 0 < width < 2**64 or not 1 <= threshold <= 255:
        raise ValueError("Invalid width or threshold")
    return _call((c_uint64 * 5)(), _array(c_uint8, a), len(a), _array(c_uint8, b), len(b), width, threshold)
