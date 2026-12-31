# Folds the heavy shapes: every game/modelli/<name>.bin written by an exporter becomes game/modelli/<name>.json (a sixth of the weight), and the .bin goes away. game/sacco.js unfolds them.
# A page seen through its public link does not hand out .bin files: run this after every export, before a commit.
#   python -I art/sacchi.py [name …]        (from the folder of the project; without names: all the .bin there are)
import sys, os, glob, json, zlib, base64, struct
import numpy as np
QUI = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'game', 'modelli')
Z = lambda x: zlib.compress(x, 9)
# where the numbers are in the three kinds of file: (where, how many, numbers in each, bytes of a number)
def pezzi(b):
    n = struct.unpack('<I', b[:4])[0]
    if n + 4 > len(b): return []
    try: h = json.loads(b[4:4 + n].decode('utf-8'))
    except ValueError: return []
    o = 4 + n; F = []
    if isinstance(h, list) and h and 'P' in h[0]:                 # the sweets: a list of shapes
        for t in h: F += [(o + t['P'], t['nv'], 3, 2), (o + t['U'], t['nv'], 2, 2), (o + t['N'], t['nv'], 4, 1), (o + t['C'], t['nv'], 4, 1), (o + t['M'], t['nv'], 4, 1), (o + t['I'], t['ni'], 1, 2)]
    elif isinstance(h, dict) and 'tipi' in h and 'nv' in h:       # the guests and the things of the villa
        V = h['nv']; F = [(o, V, 4, 2), (o + V * 8, V, 4, 1), (o + V * 12, V, 4, 1), (o + V * 16, h['ni'], 1, 2)]
    elif isinstance(h, dict) and 'pelli' in h:                    # Hansel and Gretel: a skin with bones each
        for t in h['pelli']:
            q = o + t['da']; V = t['nv']; F += [(q, V, 4, 2)] + [(q + V * (8 + 4 * j), V, 4, 1) for j in range(4)] + [(q + V * 24, t['ni'], 1, 2)]
    elif isinstance(h, dict) and 'gruppi' in h and 'i' in h:      # a room
        for k, by in ((4, 2), (4, 1), (2, 2), (2, 2), (4, 1), (4, 1)): F.append((o, h['n'], k, by)); o += h['n'] * k * by
        F.append((o, h['i'], 1, 4))
    elif isinstance(h, dict) and 'torri' in h and 'aloni' in h:   # the neon town of the battle of the eggs
        for t in h['pezzi'] + h['torri'] + h['aloni']:
            q = o + t['da']; F += [(q, t['n'], 4, 2), (q + t['n'] * 8, t['n'], 4, 1), (q + t['n'] * 12, t['n'], 2, 2), (q + t['n'] * 16, t['n'], 4, 1), (q + t['n'] * 20, t['n'], 4, 1), (q + t['n'] * 24, t['i'], 1, 2)]
    F = sorted(f for f in F if f[1]); q = 0
    for o, c, k, by in F:                                         # nothing on top of anything else, nothing outside
        if o < q or o % by or o + c * k * by > len(b): return []
        q = o + c * k * by
    return F
def piega(b):
    F, fuori, q = [], [], 0
    for o, c, k, by in pezzi(b):
        fuori.append(b[q:o]); q = o + c * k * by; tipo = {1: '<u1', 2: '<u2', 4: '<u4'}[by]
        A = np.frombuffer(b, tipo, c * k, o).astype(np.int64).reshape(c, k); pl = by if by < 4 else 2 if A.max() < 65536 else 4; m = 1 << 8 * pl
        def piani(X): return b''.join(((X[:, j] >> 8 * w) & 255).astype(np.uint8).tobytes() for j in range(k) for w in range(pl))
        D = np.diff(A, axis=0, prepend=0) % m; G = np.where(D >= m // 2, D - m, D); G = np.where(G >= 0, 2 * G, -2 * G - 1) % m
        prove = [b[o:q], piani(A), piani(D), piani(G)]; via = min(range(4), key=lambda i: len(Z(prove[i])))
        F.append([o, c, k, by, pl, via]); fuori.append(prove[via])
    fuori.append(b[q:]); return F, b''.join(fuori)
if __name__ == '__main__':
    nomi = sys.argv[1:] or [os.path.basename(f)[:-4] for f in sorted(glob.glob(QUI + '/*.bin'))]
    for n in nomi:
        f = os.path.join(QUI, n + '.bin'); b = open(f, 'rb').read(); F, s = piega(b); t = json.dumps({'n': len(b), 'f': F, 'b': base64.b64encode(Z(s)).decode('ascii')}, separators=(',', ':'))
        with open(f[:-4] + '.json', 'w', encoding='ascii', newline='\n') as g: g.write(t)
        os.remove(f); print(f'{n:24s} {len(b) // 1024:6d} KB -> {len(t) // 1024:5d} KB   {len(F)} parti')
