# Puts new shapes in place of the old ones of the same name inside a folded file of the villa (game/modelli/villa_cose.json, villa_festa.json), and leaves the others exactly as they were.
#   python -I art/villa_unisci.py villa_cose <part.bin>      (the part is written by: blender --background --python art/blender/villa_cose.py … part.bin -armatura -alabarda)
import sys, os, json, zlib, base64, struct, importlib.util, numpy as np
QUI = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('sacchi', os.path.join(QUI, 'sacchi.py')); sacchi = importlib.util.module_from_spec(_s); _s.loader.exec_module(sacchi)
def apri(f): # the .bin back from its folded json (as game/sacco.js does)
    d = json.load(open(f, encoding='utf-8')); z = zlib.decompress(base64.b64decode(d['b'])); B = bytearray(d['n']); p = q = 0
    for o, c, k, by, pl, via in d['f']:
        if o > q: B[q:o] = z[p:p + o - q]; p += o - q
        q = o + c * k * by
        if not via: B[o:q] = z[p:p + q - o]; p += q - o; continue
        A = np.zeros((c, k), np.int64); m = 1 << 8 * pl
        for j in range(k):
            v = np.zeros(c, np.int64)
            for w in range(pl): v |= np.frombuffer(z, 'u1', c, p).astype(np.int64) << 8 * w; p += c
            A[:, j] = np.cumsum(np.where(v & 1, -(v >> 1) - 1, v >> 1) if via == 3 else v) % m if via > 1 else v
        B[o:q] = A.astype({1: '<u1', 2: '<u2', 4: '<u4'}[by]).tobytes()
    B[q:] = z[p:p + d['n'] - q]; return bytes(B)
def leggi(b):
    n = struct.unpack('<I', b[:4])[0]; h = json.loads(b[4:4 + n]); o = 4 + n; V = h['nv']; P = np.frombuffer(b, '<i2', V * 4, o).reshape(-1, 4); N = np.frombuffer(b, 'i1', V * 4, o + V * 8).reshape(-1, 4); C = np.frombuffer(b, 'u1', V * 4, o + V * 12).reshape(-1, 4); I = np.frombuffer(b, '<u2', h['ni'], o + V * 16)
    return h, {t: (P[v:v + k], N[v:v + k], C[v:v + k], I[i:i + m]) for t, (v, k, i, m) in h['tipi'].items()}
def scrivi(h, T):
    v = i = 0; h = dict(h); h['tipi'] = {}
    for t, (P, N, C, I) in T.items(): h['tipi'][t] = [v, len(P), i, len(I)]; v += len(P); i += len(I)
    h['nv'], h['ni'] = v, i; j = json.dumps(h, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); return struct.pack('<I', len(j)) + j + b''.join(np.concatenate([q[k] for q in T.values()]).tobytes() for k in range(4))
if __name__ == '__main__':
    nome, parte = sys.argv[1:3]; F = os.path.join(sacchi.QUI, nome + '.json'); h, T = leggi(apri(F)); g, U = leggi(open(parte, 'rb').read()); assert h['k'] == g['k']
    for t, q in U.items(): print(t, 'punti', len(T[t][0]) if t in T else '-', '->', len(q[0]), 'triangoli', len(T[t][3]) // 3 if t in T else '-', '->', len(q[3]) // 3); T[t] = q
    for k, v in g.items():
        if k == 'misure': h[k] = {**h.get(k, {}), **v}
        elif k not in ('tipi', 'nv', 'ni'): h[k] = v
    b = scrivi(h, T); L, s = sacchi.piega(b); t = json.dumps({'n': len(b), 'f': L, 'b': base64.b64encode(sacchi.Z(s)).decode('ascii')}, separators=(',', ':')); print(nome, os.path.getsize(F) // 1024, 'KB ->', len(t) // 1024, 'KB', {k: v for k, v in h.items() if k != 'tipi'}); open(F, 'w', encoding='ascii', newline='\n').write(t); assert apri(F) == b; print('riletto: uguale')
