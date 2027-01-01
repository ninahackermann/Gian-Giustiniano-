# The foam of the giant car wash (game/lavaggio.js): one soft coat for the kart, made of the thirty clumps written there (ADDOSSO) melted into each other, with a whipped top on the two heads; every point remembers the two clumps it
# belongs to, so that each clump can swell, shrink and go away by itself. Then one clump alone (for the rivals), the clear bubbles that sit on the foam, and a small picture of bubbles packed together that repeats on every side.
#   blender --background --python schiuma.py -- <where to write> <game/lavaggio.js>
import os, re
QUI_B = os.path.dirname(os.path.abspath(__file__)); D_ = open(os.path.join(QUI_B, 'draghetto.py'), encoding='utf-8').read()
import bpy, sys, json, math, time, base64, numpy as np
t0 = time.time(); ARG = sys.argv[sys.argv.index('--') + 1:]; OUT = ARG[0]; dice = lambda *a: print('RISULTATO', *a, round(time.time() - t0), 's', flush=True); vN = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9); sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
for a_, b_ in (('A3 = lambda', 'OC, OR, OD'), ('def rete_(', '# ================= I COLORI'), ('def fr(P, k)', 'def colori('), ('def magra(', 'sc = pulito(1.)')): exec(D_[D_.index(a_):D_.index(b_)])
T = open(ARG[1], encoding='utf-8').read(); AD = np.array([[float(v) for v in q.split(',')] for q in re.findall(r'\[([-\d., ]+)\]', re.search(r'const ADDOSSO = \[(.*?)\];', T, re.S).group(1))])
assert AD.shape == (30, 5), AD.shape; caso = np.random.default_rng(12); CAPPELLI = {5: 0, 7: 1, 13: 0, 17: 1}
def ciuffo(c, r, q, cap=None): # the balls of a clump: a big one and the smaller ones that grow out of it
    L = [(np.array(c), np.array([r * 1.02, r * .90, r * 1.02]))]; n = 6 if r > .33 else 4
    for i in range(n):
        d = q.normal(size=3); d[1] = abs(d[1]) * .8 + .1; d = d / np.linalg.norm(d); f = q.uniform(.46, .68); L.append((np.array(c) + d * r * (1.05 - f * .42), np.full(3, r * f) * q.uniform(.92, 1.08, 3)))
    return L
PEZZI = [ciuffo(a[:3] - (0, .10 if a[1] > 1.1 and a[2] < -1. else .02, 0), a[3] * .93, caso) for a in AD]
def cima(c, r, X, Y, Z): # a whipped top: three turns that get smaller, and a tip that falls to one side
    d = ell_(X, Y, Z, (c[0], c[1] - .02, c[2]), (r * 1.18, r * .62, r * 1.18)); a = np.arctan2(Z - c[2], X - c[0]); y = Y - c[1]
    for (y0, R, g) in ((.16, .66, .42), (.36, .42, .34)): d = fus(d, np.sqrt((np.sqrt((X - c[0]) ** 2 + (Z - c[2]) ** 2) - r * R * .55) ** 2 + (y - r * (y0 + .16 * np.sin(a)) * 1.55) ** 2) - r * g, .07)
    P = [(0, .72, 0, .26), (.02, 1.10, .02, .17), (.10, 1.36, .04, .10), (.24, 1.46, .05, .055), (.34, 1.38, .05, .025)]
    for p, q in zip(P, P[1:]): d = fus(d, cap_(X, Y, Z, [c[k] + r * p[k] for k in range(3)], [c[k] + r * q[k] for k in range(3)], r * p[3] * 1.2, r * q[3] * 1.2), .06)
    return d
def uno(k, X, Y, Z):
    if k in CAPPELLI: # the lower clump of a head is the whipped top, the upper one only its tip
        a = AD[k]; r = a[3]
        if CAPPELLI[k] == 0: return cima(a[:3] + (.01, .115, .03), r * .80, X, Y, Z)
        return ell_(X, Y, Z, (a[0], a[1] - .03, a[2] - .01), (r * .46, r * .55, r * .46))
    d = None
    for c, r in PEZZI[k]: e = ell_(X, Y, Z, c, r); d = e if d is None else fus(d, e, .085)
    return d
def dentro(X, Y, Z): # everything together; far from a clump nobody asks
    P = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1).astype(np.float32); D = np.full(len(P), .6, np.float32)
    for k in range(30):
        m = np.flatnonzero((np.abs(P - AD[k, :3].astype(np.float32)) < AD[k, 3] * 2.0 + .22).all(1))
        if len(m): D[m] = fus(D[m], uno(k, *P[m].T).astype(np.float32), .13)
    D += (.034 * (fr(P, 3.1) - .5) + .009 * (fr(P + 7.3, 8.3) - .5)).astype(np.float32); return D.reshape(X.shape)
def scrivi(nome, f, lo, hi, h, tri, chi):
    P, F = rete_(f, lo, hi, h); me = bpy.data.meshes.new(nome); me.from_pydata(P.tolist(), [], F.tolist()); o = bpy.data.objects.new(nome, me); bpy.context.collection.objects.link(o); dice(nome, len(P), 'fine points'); b = magra(o, tri).data; b.calc_loop_triangles(); V = np.zeros(len(b.vertices) * 3); b.vertices.foreach_get('co', V); V = V.reshape(-1, 3); I = np.zeros(len(b.loop_triangles) * 3, int); b.loop_triangles.foreach_get('vertices', I); I = I.reshape(-1, 3)
    e = .012; g = np.stack([f(*(V + d).T) - f(*(V - d).T) for d in np.eye(3) * e], 1); N = vN(g); a = np.cross(V[I[:, 1]] - V[I[:, 0]], V[I[:, 2]] - V[I[:, 0]]); I = I if (a * N[I[:, 0]]).sum() > 0 else I[:, ::-1]
    ao = 0. # how open the place is: the distance function itself says it, near and far
    for d, p in ((.05, .22), (.11, .28), (.22, .28), (.42, .22)): ao = ao + p * np.clip(f(*(V + N * d).T) / d, -.2, 1)
    ao = np.clip(ao, 0, 1); lo_, hi_ = V.min(0), V.max(0); M = chi(V, ao); dice(nome, len(V), 'points', len(I), 'triangles, shade', np.percentile(ao, [5, 50, 95]).round(2))
    b6 = lambda a: base64.b64encode(a.tobytes()).decode(); return dict(n=len(V), t=I.size, lo=lo_.round(4).tolist(), hi=hi_.round(4).tolist(), p=b6(np.round((V - lo_) / (hi_ - lo_) * 65535).astype(np.uint16)), N=b6(np.round(N * 127).astype(np.int8)), m=b6(M.astype(np.uint8)), i=b6(I.astype(np.uint16)), luci=[]), V, N
def due(V, ao): # the two clumps that own a point, and how much the first one
    D = np.stack([uno(k, *V.T) for k in range(30)], 1); o = np.argsort(D, 1)[:, :2]; a, b = np.take_along_axis(D, o, 1).T; w = np.exp(-np.maximum(a, -.02) / .05); q = np.exp(-np.maximum(b, -.02) / .05); return np.c_[o, np.round(255 * w / np.maximum(w + q, 1e-9)), np.round(ao * 255)]
R = {}; lo = (AD[:, :3] - AD[:, 3:4] * 1.9).min(0); hi = (AD[:, :3] + AD[:, 3:4] * 2.2).max(0); R['manto'], V, N = scrivi('manto', dentro, lo, hi, .036 if 'prova' in ARG else .026, 6400, due)
# the clear bubbles that sit on the coat: where, how big, whose
q = np.random.default_rng(5); o = q.permutation(len(V)); B = []
for i in o:
    if len(B) >= 34: break
    r = float(q.choice([.045, .06, .08, .115], p=[.35, .30, .22, .13])); p = V[i] + N[i] * r * .55
    if N[i][1] > -.15 and dentro(*[np.array([v]) for v in p])[0] > r * .30 and all(np.linalg.norm(p - b[:3]) > (r + b[3]) * 1.02 for b in B): B.append([*[round(float(v), 3) for v in p], round(r, 3), int(due(V[i:i + 1], np.zeros(1))[0, 0])])
# one clump alone, radius about one
C1 = ciuffo((0, 0, 0), .78, np.random.default_rng(31)) + [(np.array([.50, -.12, .25]), np.full(3, .42)), (np.array([-.48, -.05, -.30]), np.full(3, .46)), (np.array([-.12, .10, .62]), np.full(3, .38))]
def solo(X, Y, Z):
    d = None
    for c, r in C1: e = ell_(X, Y, Z, c, r); d = e if d is None else fus(d, e, .20)
    P = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1); return d + (.05 * (fr(P, 2.3) - .5)).reshape(X.shape)
R['ciuffo'], _, _ = scrivi('ciuffo', solo, (-1.3, -1.2, -1.3), (1.3, 1.3, 1.3), .05, 300, lambda V, ao: np.c_[np.zeros((len(V), 2)), np.full(len(V), 255), np.round(ao * 255)])
# the picture of the bubbles: every point belongs to the bubble that rises highest there. Red and green the slope, blue the thin walls between a bubble and the next, dark in the middle
L = 256; n = 900; C = q.uniform(0, L, (n, 2)); r = np.clip(3.2 * (1 - q.uniform(0, 1, n)) ** (-1 / 1.75), 3.2, 26); Y, X = np.mgrid[0:L, 0:L] + .5; A = np.full((L, L), -1e9); A2 = A.copy(); W = np.zeros((L, L), int)
for i in range(n):
    dx = (X - C[i, 0] + L / 2) % L - L / 2; dy = (Y - C[i, 1] + L / 2) % L - L / 2; e = (r[i] ** 2 - dx * dx - dy * dy) / r[i]; m = e > A; A2 = np.where(m, A, np.maximum(A2, e)); W = np.where(m, i, W); A = np.where(m, e, A)
dx = ((X - C[W, 0] + L / 2) % L - L / 2) / r[W]; dy = ((Y - C[W, 1] + L / 2) % L - L / 2) / r[W]; k = np.maximum(1, np.sqrt(dx * dx + dy * dy) / .92); dx, dy = dx / k, dy / k; parete = np.exp(-(A - A2) / 1.3); lum = np.clip(.30 + .70 * parete + .25 * np.exp(-((dx + .42) ** 2 + (dy - .45) ** 2) / .018) * np.clip(r[W] / 9, 0, 1), 0, 1)
import OpenImageIO as oi
def foto(nome, *canali): P3 = np.ascontiguousarray(np.stack(canali, -1)[::-1], np.float32); h, l = P3.shape[:2]; bf = oi.ImageBuf(oi.ImageSpec(l, h, 3, oi.FLOAT)); bf.set_pixels(oi.ROI(0, l, 0, h, 0, 1, 0, 3), P3); u8 = bf.copy('uint8'); u8.specmod().attribute('Compression', 'webp:88'); assert u8.write(os.path.join(OUT, nome), 'uint8'), u8.geterror()
foto('bolle.webp', dx * .5 + .5, dy * .5 + .5, lum)
# the bed on the road: soft heaps, seven metres that repeat; red and green the slope, blue the height
M = 7.; X, Y = [a / L * M for a in (X, Y)]; H = np.zeros((L, L))
for n, a, b, p, k in ((34, .62, 1.25, 1., .10), (120, .26, .52, .62, .05)): # the big heaps, then the small ones on them
    c = q.uniform(0, M, (n, 2)); r = q.uniform(a, b, n); T_ = np.zeros((L, L))
    for i in range(n): dx = (X - c[i, 0] + M / 2) % M - M / 2; dy = (Y - c[i, 1] + M / 2) % M - M / 2; T_ += np.exp(np.minimum((r[i] ** 2 - dx * dx - dy * dy) / r[i], b) / k * p)
    H += k * np.log(1 + T_) * (1 if a > .5 else .45)
H = (H - np.percentile(H, .5)) / (np.percentile(H, 99.8) - np.percentile(H, .5)); H = np.clip(H, 0, 1); gx = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) * L / (2 * M) * .60; gy = (np.roll(H, -1, 0) - np.roll(H, 1, 0)) * L / (2 * M) * .60; k = 1 / np.sqrt(1 + gx * gx + gy * gy); foto('letto.webp', -gx * k * .5 + .5, -gy * k * .5 + .5, H)
json.dump(dict(forme=R, bolle=B, centri=AD[:, :4].tolist()), open(os.path.join(OUT, 'schiuma.json'), 'w'), separators=(',', ':')); dice('scritto', len(B), 'bubbles', os.path.getsize(os.path.join(OUT, 'schiuma.json')) // 1024, 'KB; picture', os.path.getsize(os.path.join(OUT, 'bolle.webp')) // 1024, 'KB')
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'schiuma.blend'), compress=True)
