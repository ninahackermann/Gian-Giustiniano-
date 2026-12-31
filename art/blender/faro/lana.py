# The ball of wool of the lighthouse course (game/lana.js): how the thread is wound, seen from the six sides of a cube, on one picture (768 x 512, three sides by two).
# Light grey = the top of a strand, dark = the bottom between two of them: the same picture gives the shade and the bumps.
#   python art/blender/faro/lana.py            -> game/foto/lana.webp
# And the granny who knits, taken alone from the people of the villa:   python art/blender/faro/lana.py nonna   -> game/modelli/nonna.json
import sys, os, json, struct
import numpy as np
QUI = os.path.dirname(os.path.abspath(__file__)); GIOCO = os.path.join(QUI, '..', '..', '..', 'game')
N, BORDO = 256, 8                                    # a side of the cube, and how much of it goes on beyond the edge (nothing leaks from a side to another)
FACCE = [((1, 0, 0), (0, 0, -1), (0, 1, 0)), ((-1, 0, 0), (0, 0, 1), (0, 1, 0)), ((0, 1, 0), (1, 0, 0), (0, 0, -1)), ((0, -1, 0), (1, 0, 0), (0, 0, 1)), ((0, 0, 1), (1, 0, 0), (0, 1, 0)), ((0, 0, -1), (-1, 0, 0), (0, 1, 0))]

def palla(ss=2, seme=11):
    r = np.random.default_rng(seme); n = N * ss; q = (np.arange(n) + .5) / ss; X = (q - BORDO) / (N - 2 * BORDO) * 2 - 1; t = np.tan(X * np.pi / 4); a, b = np.meshgrid(t, t); fuori = []
    P = np.stack([np.array(f)[None, None] + a[..., None] * np.array(u)[None, None] + b[..., None] * np.array(v)[None, None] for f, u, v in FACCE]); P /= np.linalg.norm(P, axis=-1, keepdims=True)
    S = np.full(P.shape[:3], .30); w = .118                                    # the shade; the thickness of a strand, in radians
    assi = [];
    for i in range(30):                                                        # one skein after the other, each in a direction far from the last ones
        c = r.normal(size=(60, 3)); c /= np.linalg.norm(c, axis=1, keepdims=True); d = np.ones(60) * 9
        for j, e in enumerate(assi[-7:]): d = np.minimum(d, 1 - np.abs(c @ e) + .02 * (len(assi[-7:]) - j))
        assi.append(c[np.argmax(d)])
    for i, A in enumerate(assi):
        k = r.integers(5, 9); cen = r.uniform(-.38, .38); e1 = np.cross(A, [.3, .8, .5]); e1 /= np.linalg.norm(e1); e2 = np.cross(A, e1)
        lat = np.arcsin(np.clip(P @ A, -1, 1)); phi = np.arctan2(P @ e2, P @ e1); onda = .020 * np.sin(phi * 3 + i) + .012 * np.sin(phi * 7 + i * 2.3); z = (lat - cen + onda) / w + k / 2; j = np.floor(z); dentro = (j >= 0) & (j < k)
        gap = np.where(z < 0, -z, z - k); S = np.where(~dentro, S * (1 - .62 * np.exp(-np.maximum(gap, 0) / .42)), S)   # the shadow of the skein on what is under it
        x = (z - j) * 2 - 1; tono = r.uniform(.86, 1.06, k + 2); R = np.cos(lat); gira = phi * R / (w * .92) * 2 * np.pi + x * 1.9 + j * 1.7   # two threads twisted together
        prof = np.sqrt(np.clip(1 - x * x, 0, 1)); g = .5 + .5 * np.cos(gira); pelo = .035 * np.sin(phi * R / w * 23 + x * 9 + j * 5) * np.sin(phi * 61 + j)
        s = (.20 + .80 * prof) * (.80 + .20 * g) * tono[np.clip(j, 0, k).astype(int)] + pelo; lato = np.minimum(z, k - z); s *= .80 + .20 * np.clip(lato / .8, 0, 1); S = np.where(dentro, s, S)
    S = S.reshape(6, N, ss, N, ss).mean((2, 4)); return np.clip(S / 1.04, 0, 1)

def foto():
    from PIL import Image
    S = palla(); A = np.zeros((512, 768))
    for f in range(6): A[(f // 3) * N:(f // 3 + 1) * N, (f % 3) * N:(f % 3 + 1) * N] = S[f][::-1]       # (the picture is read from the top, v grows upwards)
    im = Image.fromarray((A * 255).round().astype(np.uint8)).convert('RGB'); p = os.path.join(GIOCO, 'foto', 'lana.webp'); im.save(p, quality=80, method=6); print(p, os.path.getsize(p) // 1024, 'KB', 'media', round(float(A.mean()), 3))

def nonna():
    sys.path.insert(0, os.path.join(QUI, '..', '..')); src = sys.argv[2]; b = open(src, 'rb').read(); n = struct.unpack('<I', b[:4])[0]; h = json.loads(b[4:4 + n]); o = 4 + n; V = h['nv']
    P = np.frombuffer(b, '<i2', V * 4, o).reshape(V, 4); Q = np.frombuffer(b, '<i1', V * 4, o + V * 8).reshape(V, 4); C = np.frombuffer(b, '<u1', V * 4, o + V * 12).reshape(V, 4); I = np.frombuffer(b, '<u2', h['ni'], o + V * 16)
    v, nv, i, m = h['tipi']['nonna']; P, C = P.copy(), C.copy(); parte = P[v:v + nv, 3]; k = np.nonzero((parte == 0) & (C[v:v + nv, :3].max(1) < 60))[0]   # her black shawl becomes one of wool, white: the game gives it its colour (part 5)
    C[v + k, :3] = 232; P[v + k, 3] = 5; print('scialle', len(k)); altri = {k: x for k, x in h.items() if k not in ('nv', 'ni', 'tipi')}; T = {**altri, 'nv': nv, 'ni': m, 'tipi': {'magliaia': [0, nv, 0, m]}}; t = json.dumps(T, separators=(',', ':')).encode(); t += b' ' * (-(len(t) + 4) % 8)
    f = os.path.join(GIOCO, 'modelli', 'nonna.bin'); open(f, 'wb').write(struct.pack('<I', len(t)) + t + P[v:v + nv].tobytes() + Q[v:v + nv].tobytes() + C[v:v + nv].tobytes() + I[i:i + m].tobytes()); print('nonna', nv, 'punti', m // 3, 'triangoli', os.path.getsize(f) // 1024, 'KB', {k: altri[k] for k in list(altri)[:4]} if len(str(altri)) < 900 else list(altri))

if __name__ == '__main__': nonna() if len(sys.argv) > 1 and sys.argv[1] == 'nonna' else foto()
