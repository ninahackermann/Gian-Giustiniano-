# The archipelago of the aeroplane course: the line that is flown, and around it sea stacks, arches, a fjord, a sea cave, a village and
# the island with the nest. Every island is a distance field (noise, strata, undercut at the waterline), turned into a mesh, thinned, and
# dressed with what costs too much to work out on a phone: soft shade in the hollows, the shadow of the sun, where plants grow.
#   python3 isole.py <out.js> [names of islands to do again...]
import sys, json, base64, numpy as np
from math import sin, cos, pi, radians, hypot
from scipy.ndimage import map_coordinates, distance_transform_edt, gaussian_filter
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
import fast_simplification
RNG = np.random.default_rng(7); LAT = [RNG.random((48, 48, 48)).astype(np.float32) for _ in range(6)]
def vn(x, y, z, k=0): # smooth value noise, 0..1
    f = []
    for a in (x, y, z): i = np.floor(a); t = a - i; f.append((i + t * t * (3 - 2 * t)).ravel())
    return map_coordinates(LAT[k % 6], f, order=1, mode='grid-wrap').reshape(np.shape(x))
def fbm(x, y, z, n=4, k=0):
    s = 0; a = .5
    for i in range(n): s = s + a * vn(x * 2.03**i + 11.3 * i, y * 2.03**i + 5.1 * i, z * 2.03**i + 7.7 * i, k + i); a *= .5
    return s / (1 - .5**n)
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
smin = lambda a, b, k: np.minimum(a, b) - np.maximum(k - np.abs(a - b), 0)**2 / (4 * k)
smax = lambda a, b, k: -smin(-a, -b, k)

# ---- the line: length and turn (degrees, + = to the left) of each piece, the turn eased in and out ----
PEZZI = [(300, 0), (400, 70), (450, -95), (200, 0), (250, 62), (250, -76), (260, 18), (540, 112), (550, 58), (500, -84), (700, 22)]
H0 = radians(-134); K = []
for L, a in PEZZI: n = L; t = (np.arange(n) + .5) / n; w = np.minimum(1, np.minimum(t, 1 - t) / .28); w = w * w * (3 - 2 * w); K += list(radians(a) * w / w.sum())
HD = H0 + np.concatenate([[0], np.cumsum(K)]); PX = np.concatenate([[0], np.cumsum(np.sin(HD[:-1]))]); PZ = np.concatenate([[0], np.cumsum(np.cos(HD[:-1]))]); LT = len(PX) - 1
TREE = cKDTree(np.c_[PX, PZ])
def W(s, u): i = int(round(s)); return PX[i] + cos(HD[i]) * u, PZ[i] - sin(HD[i]) * u
def su(x, z): _, i = TREE.query(np.c_[x.ravel(), z.ravel()]); dx = x.ravel() - PX[i]; dz = z.ravel() - PZ[i]; return (i + dx * np.sin(HD[i]) + dz * np.cos(HD[i])).reshape(x.shape), (dx * np.cos(HD[i]) - dz * np.sin(HD[i])).reshape(x.shape)
_d = cKDTree(np.c_[PX[::20], PZ[::20]]); _near = min(hypot(PX[i] - PX[j], PZ[i] - PZ[j]) for i in range(0, LT, 40) for j in range(i + 420, LT, 40)); print('line', LT, 'm, legs never closer than', round(_near), 'm')

# ---- rock: what every wall gets on top of its shape ----
def pelle(x, y, z, d, A=1.0):
    d = d + A * (6.5 * (fbm(x / 21, y / 30, z / 21, 3, 1) - .5) + 3.4 * (fbm(x / 6.5, y / 19, z / 6.5, 3, 2) - .5)) # bosses, then flutes that run down
    st = y + 5 * (vn(x / 40, y / 90, z / 40, 3) - .5); d = d + A * (1.1 * (vn(x / 60, st / 2.6, z / 60, 4) - .5) + .7 * (vn(x / 60, st / 1.1, z / 60, 5) - .5)) # beds of stone
    return d + 2.3 * np.exp(-((y - 1.1) / 1.5)**2) * A # the notch the sea has cut
def torre(cx, cz, r, H, seed, lean=0.0):
    def f(x, y, z, s, u):
        X, Z = x - cx - lean * y, z - cz; q = np.clip(y / H, 0, 1); a = np.arctan2(Z, X); R = r * (1.06 - .16 * q + .13 * np.sin(q * pi * 1.15 + seed)) * (1 + .13 * np.sin(2 * a + seed) + .07 * np.sin(3 * a + 2.1 * seed))
        return smax(pelle(x + 37 * seed, y, z, np.hypot(X, Z) - R), y - H * (1 - .30 * (np.hypot(X, Z) / r)**2) - 5 * (fbm(x / 13 + seed, y * 0, z / 13, 2) - .5), 7)
    return f, (cx - r * 1.7 - abs(lean) * H, cz - r * 1.7, cx + r * 1.7 + abs(lean) * H, cz + r * 1.7, H + 6)
def T(s, u, r, H, seed, lean=0.0): return torre(*W(s, u), r, H, seed, lean)
def box(s0, s1, uu, H): p = np.array([W(s, u) for s in np.linspace(s0, s1, 24) for u in (-uu, 0, uu)]); return (*p.min(0) - 4, *p.max(0) + 4, H)
def arco(s0, a, b, half, th, H, seed): # a wall across the course with a hole in it
    def f(x, y, z, s, u):
        e = ((np.abs(u) / half)**3 + np.clip(y / H, 0, 9)**3)**(1 / 3); t = th * (1 + .35 * np.sin(u / 17 + seed) * .6) * (1.12 - .22 * np.clip(y / H, 0, 1)); q = s - s0 - 6 * np.sin(u / 21 + seed)
        m = smax(np.abs(q) - t, (e - 1) * half * .6, 9); m = pelle(x + 19 * seed, y, z, m); h = ((np.abs(u - 1.5 * np.sin(seed)) / a)**2.4 + (np.maximum(y + 6, 0) / (b + 6))**2.4)**(1 / 2.4)
        return smax(m, -((h - 1) * a + 2.2 * (fbm(x / 8, y / 8, z / 8, 3, 2) - .5)), 4)
    return f, box(s0 - th - 20, s0 + th + 20, half + 12, H + 8)
def fiordo(s0, s1): # two long walls that bend with the course
    def f(x, y, z, s, u):
        g = 17.5 + 4.5 * np.sin(s / 47) * np.sign(u) + 2.5 * np.sin(s / 23 + 1) + .20 * np.maximum(y, 0) + 9 * ss(s0 + 70, s0, s) + 9 * ss(s1 - 60, s1, s); o = 60 + 16 * np.sin(s / 60 + np.sign(u)) + 8 * np.sin(s / 27)
        H = (62 + 12 * np.sin(s / 55 + 1.3 * np.sign(u)) + 7 * np.sin(s / 21 + u / 15)) * ss(s0 - 12, s0 + 55, s) * ss(s1 + 12, s1 - 55, s); d = pelle(x, y, z, smax(g - np.abs(u), np.abs(u) - o, 6))
        d = smax(d, np.maximum(s0 - s, s - s1), 14); return smax(d, y - H + 11 * (fbm(x / 17, y * 0, z / 17, 3) - .5), 7)
    return f, box(s0 - 6, s1 + 6, 92, 88)
def grotta(s0, s1): # a hill with a tunnel through it: a great hall in the middle, open to the sky
    sm = (s0 + s1) / 2 + 4
    def f(x, y, z, s, u):
        L = (s1 - s0) / 2; e = np.sqrt(((s - (s0 + s1) / 2) / L)**2 + (u / 66)**2); H = 63 * np.sqrt(np.clip(1.02 - e**2.6, 0, 1)) + 6 * (fbm(x / 15, y * 0, z / 15, 3) - .5)
        m = smax(pelle(x + 91, y, z, (e - 1) * 60), y - H, 8); c = np.exp(-((s - sm) / 34)**2); a = 20.5 + 10 * c + 1.5 * np.sin(s / 13); b = 27 + 13 * c + 2 * np.sin(s / 17); h = ((np.abs(u) / a)**2.3 + (np.maximum(y + 5, 0) / (b + 5))**2.3)**(1 / 2.3)
        t = (h - 1) * a + 5.5 * (fbm(x / 9, y / 13, z / 9, 4, 3) - .5) + 1.4 * (vn(x / 2.6, y / 9, z / 2.6, 2) - .5) * ss(12, 26, y); k = np.hypot(s - sm, u - 3) - 10.5 - 3 * (fbm(x / 7, y / 7, z / 7, 2) - .5) + 60 * (y < 22)
        return smax(m, -smin(t, k, 7), 3)
    return f, box(s0 - 8, s1 + 8, 72, 72)
def isolotto(s, u, r, H, seed): # low, sandy, with palms
    cx, cz = W(s, u)
    def f(x, y, z, s, u): X, Z = x - cx, z - cz; a = np.arctan2(Z, X); q = np.hypot(X, Z) / (r * (1 + .16 * np.sin(2 * a + seed) + .09 * np.sin(3 * a + seed * 3))); return (y - (H + 1.2) * np.clip(1 - q**2.2, -1.2, 1) + 1.2 - .7 * (fbm(x / 9, y * 0, z / 9, 3) - .5)) * .9
    return f, (cx - r * 1.5, cz - r * 1.5, cx + r * 1.5, cz + r * 1.5, H + 3)
def borgo(s0, u0): # the hill of the village: gentle towards the course, a cliff behind
    cx, cz = W(s0, u0); bx, bz = W(s0, 0); n = hypot(bx - cx, bz - cz); ax, az = (bx - cx) / n, (bz - cz) / n
    def f(x, y, z, s, u): X, Z = x - cx, z - cz; v = X * ax + Z * az; t = X * az - Z * ax; e = np.hypot(t / 108, np.where(v > 0, v / 84, v / 46)); h = 47 * np.clip(1 - e**1.6, -.3, 1) + 4 * (fbm(x / 24, y * 0, z / 24, 3) - .5) * ss(1, .6, e); q = h / 6; h = np.where((h > 0) & (v > 0), 6 * (np.floor(q) + ss(.55, 1, q - np.floor(q))) * ss(0, 14, v) + h * ss(14, 0, v), h); g = (y - h) * .72; return np.where(v < 8, smax(g, pelle(x, y, z, g, .55), 2), g)
    return f, (cx - 124, cz - 124, cx + 124, cz + 124, 56)
QN, YN = 4075, 6.0 # where the nest lies and how high
def arrivo(): # the island of the nest: a lawn, a beach all round, the rock behind
    def f(x, y, z, s, u):
        a = np.arctan2(u, s - QN - 5); e = np.hypot((s - QN + 22) / 176, u / 78) * (1 + .06 * np.sin(3 * a + 1) + .05 * np.sin(5 * a)); h = YN * ss(1.0, .74, e) - 1.4 * ss(.93, 1.12, e) + .5 * (fbm(x / 13, y * 0, z / 13, 3) - .5) * ss(24, 40, np.abs(u)); g = (y - h) * .95
        k = pelle(x + 55, y, z, smax(np.hypot((s - QN - 118) / 46, (u + 8) / 88) * 46 - 46, y - 52 - 9 * np.sin(u / 19) - 8 * (fbm(x / 14, y * 0, z / 14, 3) - .5) + .012 * (u + 8)**2, 9)); return smin(g, k, 5)
    return f, box(QN - 215, QN + 178, 104, 70)
ISOLE = {'lido1': isolotto(52, 58, 34, 3.4, 1), 'lido2': isolotto(74, -66, 38, 3.8, 2.4), 'lido3': isolotto(205, 60, 26, 3.0, 4), 'lido4': isolotto(262, -52, 22, 2.8, 5.2),
  't1': T(372, 50, 17, 50, 1.0), 't2': T(440, -47, 21, 66, 2.2, .06), 't3': T(520, 44, 15, 44, 3.1, -.05), 't4': T(566, -41, 14, 38, .4), 'arco1': arco(650, 20, 34, 52, 11, 55, 1.2),
  's1': T(775, 7, 5.6, 58, 5.0, .03), 's2': T(868, -8, 6.2, 66, .9, -.03), 's3': T(962, 7, 5.6, 52, 3.9), 't5': T(735, -50, 18, 58, 2.9), 't6': T(842, 50, 20, 70, 4.4), 't7': T(925, -52, 17, 54, 5.5), 't8': T(1020, 46, 16, 48, 1.7), 't9': T(1100, -46, 21, 72, .2, .04), 't10': T(1190, 52, 18, 60, 3.3), 't11': T(1250, -44, 14, 42, 2.0),
  'fiordo': fiordo(1345, 1845), 'grotta': grotta(1895, 2115), 'borgo': borgo(2420, -112), 'scoglio': T(2606, 47, 15, 15, 2.6), 't12': T(2215, 52, 17, 46, 4.9), 't13': T(2760, -70, 24, 58, 1.4), 't14': T(2930, 78, 27, 72, .7), 't15': T(3120, -84, 30, 80, 3.6), 't16': T(3340, 60, 20, 56, 2.5),
  'arco2': arco(3500, 19.5, 32, 46, 9, 49, 2.6), 'arco3': arco(3590, 19, 31, 40, 8, 52, 4.1), 'arco4': arco(3682, 19.5, 32, 48, 10, 47, .3), 't17': T(3440, -52, 17, 60, 5.1), 't18': T(3550, 62, 18, 66, 1.9), 't19': T(3640, -64, 19, 58, 3.0), 't20': T(3770, 56, 16, 42, 4.7), 'arrivo': arrivo()}
PASSO = {'fiordo': 2.0, 'grotta': 1.7, 'borgo': 2.4, 'arrivo': 2.2, 's1': 1.0, 's2': 1.0, 's3': 1.0}; TRI = {'fiordo': 52000, 'grotta': 40000, 'borgo': 15000, 'arrivo': 17000, 's1': 5200, 's2': 5200, 's3': 5200, 'lido1': 1500, 'lido2': 1500, 'lido3': 1200, 'lido4': 1200, 'scoglio': 3000}
AZ, EL = radians(35), radians(42); SOLE = np.array([sin(AZ) * cos(EL), sin(EL), cos(AZ) * cos(EL)])
b64 = lambda a: base64.b64encode(a.tobytes()).decode(); Y0 = -4.6
def fai(nome):
    f, (x0, z0, x1, z1, H) = ISOLE[nome]; h = PASSO.get(nome, 1.5); X = np.arange(x0, x1 + h, h); Y = np.arange(Y0, H + h, h); Z = np.arange(z0, z1 + h, h); gx, gz = np.meshgrid(X, Z, indexing='ij'); s, u = su(gx, gz); V = np.empty((len(X), len(Y), len(Z)), np.float32); o = np.ones_like(gx)
    for j, y in enumerate(Y): V[:, j, :] = f(gx, o * y, gz, s, u)
    V[0] = V[-1] = np.maximum(V[0], 1); V[:, :, 0] = V[:, :, -1] = 1; V[:, -1, :] = 1
    v, t, _, _ = marching_cubes(V, 0.0, spacing=(h, h, h)); at = lambda p, c=8.0: map_coordinates(V, [p[:, 0] / h, p[:, 1] / h, p[:, 2] / h], order=1, mode='constant', cval=c)
    v = v.astype(np.float32); t = t.astype(np.int32)[:, ::-1]; n = TRI.get(nome, 5600)
    if len(t) > n: v, t = fast_simplification.simplify(v, t, target_count=n, agg=4)
    v = np.asarray(v, float); t = np.asarray(t); e = h * .75; N = np.stack([at(v + d) - at(v - d) for d in np.eye(3) * e], 1); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
    c = np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]]); m = N[t].mean(1)
    if (np.sum(c * m, 1) > 0).mean() < .5: t = t[:, ::-1]
    r = np.random.default_rng(3); D = r.normal(size=(26, 3)); D /= np.linalg.norm(D, axis=1, keepdims=True); ao = np.zeros(len(v)); w0 = 0
    for d in D:
        dd = np.where((N @ d)[:, None] < 0, -d, d); c0 = np.sum(N * dd, 1); occ = np.zeros(len(v))
        for q in (2.5, 5, 9, 15, 24): occ = np.maximum(occ, (at(v + N * .6 + dd * q) < 0) * (1 - q / 44))
        ao += c0 * (1 - occ); w0 = w0 + c0
    ao = ao / w0; sun = np.ones(len(v)); p = v + N * 1.1
    for q in np.arange(1.5, 130, h): sun = np.minimum(sun, np.clip(.5 + 9 * at(p + SOLE * q) / (q + 6), 0, 1))
    P = v + [X[0], Y0, Z[0]]; q = fbm(P[:, 0] / 11, P[:, 1] / 11, P[:, 2] / 11, 3, 4); basso = nome.startswith('lido') or nome in ('arrivo', 'borgo')
    verde = ss(.52, .74, N[:, 1] + .34 * (q - .5)) * ss(2.2, 5.0, P[:, 1] + 5 * (q - .5)); sab = ss(4.2, 2.6, P[:, 1] + 1.2 * (q - .5)) * ss(.55, .8, N[:, 1]) if basso else ss(.0, -1.2, P[:, 1])
    if nome == 'arrivo': S, U = su(P[:, 0], P[:, 2]); verde = np.maximum(verde, ss(YN - 1.9, YN - .7, P[:, 1]) * ss(.8, .95, N[:, 1])); sab *= 1 - verde
    A = np.stack([ao**1.15, sun, verde, sab], 1); lo, hi = P.min(0), P.max(0); Q = np.round((P - lo) / (hi - lo) * 65535).astype(np.uint16)
    G = {'nome': nome, 'nv': len(P), 'min': [round(float(a), 3) for a in lo], 'max': [round(float(a), 3) for a in hi], 'p': b64(Q), 'n': b64(np.round(np.c_[N, np.zeros(len(N))] * 127).astype(np.int8)), 'a': b64(np.round(np.clip(A, 0, 1) * 255).astype(np.uint8)), 'w': int(len(P) > 65535), 'i': b64(t.astype(np.uint32 if len(P) > 65535 else np.uint16))}
    foot = (V[:, int(round((.3 - Y0) / h)), :] < 0); print(nome, len(P), 'v', len(t), 't', 'ao', round(ao.mean(), 2), 'sun', round(sun.mean(), 2), flush=True)
    return G, (P, t, N, verde, sab), (X, Z, foot)

def cima(nome, x, z): # height of the ground of an island at some points
    x = np.atleast_1d(np.asarray(x, float)); z = np.atleast_1d(np.asarray(z, float)); s, u = su(x, z); y = np.arange(-1, ISOLE[nome][1][4], .4); D = np.stack([ISOLE[nome][0](x, np.full_like(x, q), z, s, u) for q in y], 1) < 0
    return np.where(D.any(1), y[D.shape[1] - 1 - np.argmax(D[:, ::-1], 1)], -1.0)
def fondale(R): # the pale bed that slopes away from every shore; under the rock it comes out of the water, so that the foam runs along the edge
    c = 3.0; x0, z0 = PX.min() - 240, PZ.min() - 240; nx, nz = int((PX.max() + 240 - x0) / c), int((PZ.max() + 240 - z0) / c); M = np.zeros((nx, nz), np.float32); N = M.copy()
    for G, _, (X, Z, F) in R.values(): a, b = np.meshgrid(np.round((X - x0) / c).astype(int).clip(0, nx - 1), np.round((Z - z0) / c).astype(int).clip(0, nz - 1), indexing='ij'); np.add.at(M, (a, b), F); np.add.at(N, (a, b), 1)
    M = M / np.maximum(N, 1); d = (distance_transform_edt(M < .5) - distance_transform_edt(M >= .5)) * c + (.5 - M) * c * (N > 0) * (M > 0) * (M < 1); gx, gz = np.meshgrid(np.arange(nx) * c + x0, np.arange(nz) * c + z0, indexing='ij'); d = d - np.sign(d) * c / 2; d = gaussian_filter(d, .7) + 1.5
    y = np.where(d > 0, -.03 - .13 * np.minimum(d, 7) - .078 * np.maximum(d - 7, 0) + 1.5 * (fbm(gx / 34, gx * 0, gz / 34, 3) - .5) * ss(4, 25, d), np.minimum(.7, -.22 * d)); ok = (d < 40) & (d > -5)
    idx = -np.ones((nx, nz), int); C = ok[:-1, :-1] & ok[1:, :-1] & ok[:-1, 1:] & ok[1:, 1:]; use = np.zeros_like(ok); use[:-1, :-1] |= C; use[1:, :-1] |= C; use[:-1, 1:] |= C; use[1:, 1:] |= C; idx[use] = np.arange(use.sum()); P = np.stack([gx[use], y[use], gz[use]], 1)
    a, b = np.nonzero(C); A, B, D, E = idx[a, b], idx[a + 1, b], idx[a, b + 1], idx[a + 1, b + 1]; T = np.concatenate([np.stack([A, D, B], 1), np.stack([B, D, E], 1)]); v, t = fast_simplification.simplify((P * [1, 6, 1]).astype(np.float32), T.astype(np.int32), target_count=60000, agg=5); v = v / [1, 6, 1]; lo, hi = v.min(0), v.max(0); print('bed', len(P), '->', len(v), 'v', len(t), 't')
    return {'nv': len(v), 'min': [float(q) for q in lo], 'max': [float(q) for q in hi], 'p': b64(np.round((v - lo) / (hi - lo) * 65535).astype(np.uint16)), 'w': int(len(v) > 65535), 'i': b64(t.astype(np.uint32 if len(v) > 65535 else np.uint16))}
def piante(R): # where something grows: x, y, z, kind (0 on top, 1 on the edges and the ledges, 2 near the sea)
    out = {}
    for nome, (G, (P, t, N, verde, sab), _) in R.items():
        r = np.random.default_rng(len(nome) * 31 + len(P)); a = P[t[:, 0]]; b = P[t[:, 1]]; c = P[t[:, 2]]; ar = np.linalg.norm(np.cross(b - a, c - a), axis=1) / 2; ny = N[t].mean(1)[:, 1]; ve = verde[t].mean(1); lido = nome.startswith('lido'); y = P[t].mean(1)[:, 1]; L = []
        for k, w, dens in ((0, (ve > .55) & (ny > .62) & (y > 5.5), 1 / 15), (1, (ve > .15) & (ny > .28) & (ny <= .68) & (y > 5), 1 / 11), (2, (y > 1.2) & (y < 5.6) & (ny > .7), 1 / 34 if lido else 1 / 60 if nome in ('arrivo', 'borgo') else 0)):
            if nome == 'borgo' and k == 0: dens = 1 / 38
            q = ar * w; n = int(q.sum() * dens)
            if not n: continue
            i = r.choice(len(t), n, p=q / q.sum()); e, f = r.random((2, n, 1)); m = e + f > 1; e, f = np.where(m, 1 - e, e), np.where(m, 1 - f, f); p = a[i] + (b[i] - a[i]) * e + (c[i] - a[i]) * f
            if nome == 'arrivo': S, U = su(p[:, 0], p[:, 2]); p = p[(np.abs(U) > 27 + 5 * np.sin(S / 9)) | (S > QN + 46)]
            g = np.zeros(len(p), bool); T0 = cKDTree(p); vivo = np.ones(len(p), bool)
            for j in range(len(p)):
                if vivo[j]:
                    for h in T0.query_ball_point(p[j], 2.6 if k else 3.2):
                        if h > j: vivo[h] = False
            L.append(np.c_[p[vivo], np.full(vivo.sum(), k)])
        if L: L = np.concatenate(L); out[nome] = b64(np.round(np.c_[L[:, :3] * 8 - np.array([0, 0, 0]), L[:, 3]]).astype(np.int16)); print(nome, 'plants', len(L), end='  ')
    print(); return out
def case(): # rows of houses along the slope, looking at the course
    cx, cz = W(2420, -112); bx, bz = W(2420, 0); n = hypot(bx - cx, bz - cz); ax, az = (bx - cx) / n, (bz - cz) / n; L = []; r = np.random.default_rng(5)
    for k in range(1, 7):
        for t in np.arange(-92 + 9 * k, 93 - 9 * k, 9.8):
            t = t + (k % 2) * 4.9 + r.uniform(-.7, .7); v = np.arange(86, 6, -.5); h = cima('borgo', cx + ax * v + az * t, cz + az * v - ax * t); j = np.nonzero(h >= 6 * k - .3)[0]
            if not len(j): continue
            v = v[j[0]] - 3.2; q = [(cx + ax * (v + a) + az * (t + b), cz + az * (v + a) - ax * (t + b)) for a in (-2.6, 2.6) for b in (-3, 3)]; H = cima('borgo', [p[0] for p in q], [p[1] for p in q])
            if H.min() < 6 * k - 4.4: continue
            L.append([round(cx + ax * v + az * t, 2), round(float(max(H.min(), 6 * k - 2.2)), 2), round(cz + az * v - ax * t, 2), round(float(np.arctan2(ax, az) + r.uniform(-.16, .16)), 2)])
    print('houses', len(L)); return L
def cascate(): # where water comes down the walls of the fjord: along the top, over the lip, then free along the rock and never back into it
    out = []
    for s0, sd in ((1432, 1), (1548, -1), (1652, 1), (1757, -1)):
        U = np.arange(9, 58, .5); q = [W(s0, sd * u) for u in U]; H = cima('fiordo', [a[0] for a in q], [a[1] for a in q]); l = int(np.argmax(H > .84 * H[:70].max())); L = [[U[l] + 9 - i * 1.5, max(H[min(l + 18 - i * 3, len(U) - 1)], H[l]) + .25, .1] for i in range(6)]; u = U[l]; y = H[l] + .1
        yy = np.arange(y - .4, -.6, -1.1); G = np.arange(8, 44, .25); f = ISOLE['fiordo'][0]; g = np.array([W(s0, sd * a) for a in G]); S, V = su(g[:, 0], g[:, 1]); caduta = 0
        for b in yy: d = f(g[:, 0], np.full(len(G), b), g[:, 1], S, V) < 0; w = G[int(np.argmax(d))] if d.any() else 40; caduta += 1.1; u = min(u - .035 - .012 * min(caduta, 12) / 6, w - .35); L.append([u, b, 1])
        out.append([[*[round(float(a), 2) for a in W(s0, sd * a0)], round(float(b0), 2), k] for a0, b0, k in L] + [[round(float(cos(HD[s0])), 3), round(float(-sin(HD[s0])), 3), s0, sd]])
    print('falls', [round(L[6][2] if len(L) > 6 else 0) for L in out]); return out
def muri(): # what stands inside the course: for each metre and each side the first solid thing, from where to where
    ST, U = 4, np.arange(-19.5, 19.6, 1.5); S = np.arange(0, 3868, ST); Y = np.arange(0, 84, 1.0); x = np.array([[W(s, u) for u in U] for s in S]); D = np.zeros((len(S), len(U), len(Y)), bool); lim = []
    for nome, (f, (x0, z0, x1, z1, H)) in ISOLE.items():
        m = (x[..., 0] > x0) & (x[..., 0] < x1) & (x[..., 1] > z0) & (x[..., 1] < z1)
        if m.any(): s, u = su(x[m][:, 0], x[m][:, 1]); D[m] |= np.stack([f(x[m][:, 0], np.full(m.sum(), y), x[m][:, 1], s, u) < 0 for y in Y], 1)
    A = np.zeros(D.shape[:2], np.uint8); B = A.copy()
    for i, j in zip(*np.nonzero(D.any(2))): c = D[i, j]; a = int(np.argmax(c)); b = a + int(np.argmin(np.r_[c[a:], False])); A[i, j], B[i, j] = a, b
    print('narrow:', ' '.join(f'{S[i]}:{-U[~D[i,:,18]].min():.0f}/{U[~D[i,:,18]].max():.0f}' for i in range(0, len(S), 5) if D[i, :, 18].any())); return {'passo': ST, 'u0': float(U[0]), 'du': 1.5, 'nu': len(U), 'n': len(S), 'a': b64(A), 'b': b64(B)}
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    out = sys.argv[1]; nomi = sys.argv[2:] or list(ISOLE)
    with ProcessPoolExecutor(4) as ex: R = dict(zip(nomi, ex.map(fai, nomi)))
    fx, fz = W(2606, 47); O = {'percorso': [[round(float(PX[i]), 1), round(float(PZ[i]), 1)] for i in range(0, LT + 1, 20)], 'isole': [R[n][0] for n in nomi], 'fondo': fondale(R), 'piante': piante(R), 'case': case(), 'muri': muri(), 'cascate': cascate(), 'faro': [round(float(fx), 2), round(float(cima('scoglio', fx, fz)[0]), 2), round(float(fz), 2)], 'nido': [QN, YN]}
    open(out, 'w').write('// made by art/blender/arcipelago/isole.py: do not edit by hand\nexport default ' + json.dumps(O, separators=(',', ':')) + ';\n'); import os; print('total', sum(r[0]['nv'] for r in R.values()), 'v', sum(len(r[1][1]) for r in R.values()), 't', os.path.getsize(out) // 1024, 'kB')
