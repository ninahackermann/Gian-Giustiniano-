# takes the grain away from a picture of light (Intel Open Image Denoise), in place: python pulisci.py <file.npy> [luce]; 'luce': a sheet of light, not a view
import sys, os, ctypes as C, numpy as np, importlib.util
b = os.path.dirname(importlib.util.find_spec('oidn').origin) + '/lib.linux.x64/'; C.CDLL(b + 'libtbb.so.12.5', C.RTLD_GLOBAL); L = C.CDLL(b + 'libOpenImageDenoise.so.1.4.3'); P, S = C.c_void_p, C.c_size_t
L.oidnNewDevice.restype = P; L.oidnNewDevice.argtypes = [C.c_int]; L.oidnCommitDevice.argtypes = [P]; L.oidnNewFilter.restype = P; L.oidnNewFilter.argtypes = [P, C.c_char_p]; L.oidnSetSharedFilterImage.argtypes = [P, C.c_char_p, P, C.c_int, S, S, S, S, S]; L.oidnCommitFilter.argtypes = [P]; L.oidnExecuteFilter.argtypes = [P]; L.oidnSetFilter1b.argtypes = [P, C.c_char_p, C.c_bool]; L.oidnGetDeviceError.argtypes = [P, C.POINTER(C.c_char_p)]; L.oidnGetDeviceError.restype = C.c_int
a = np.ascontiguousarray(np.load(sys.argv[1]).astype(np.float32)); o = np.zeros_like(a); d = L.oidnNewDevice(0); L.oidnCommitDevice(d); luce = 'luce' in sys.argv; f = L.oidnNewFilter(d, b'RTLightmap' if luce else b'RT'); h, w = a.shape[:2]
L.oidnSetSharedFilterImage(f, b'color', a.ctypes.data, 3, w, h, 0, 0, 0); L.oidnSetSharedFilterImage(f, b'output', o.ctypes.data, 3, w, h, 0, 0, 0)
if not luce: L.oidnSetFilter1b(f, b'hdr', True)
L.oidnCommitFilter(f); L.oidnExecuteFilter(f); e = C.c_char_p(); k = L.oidnGetDeviceError(d, C.byref(e))
if k: print('pulisci:', k, e.value)
np.save(sys.argv[1], a if k else o)
