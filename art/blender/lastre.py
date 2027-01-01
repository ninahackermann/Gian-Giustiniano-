# Slabs of ice, three sizes (14, 20, 28 metres long), each one whole and in six pieces that fit together exactly.
# They lie flat: the top is at y 0, x across, z along, and are as thick as a floe (1.9, 2.3, 2.8 m). Standing on one side they are the six memories at the end of the Gran Tour; lying on the sea they are the floes of a game.
#   blender --background --python-exit-code 7 --python art/blender/lastre.py -- <folder>            -> <folder>/lastre.npz
# The breaks are edges of the mesh of the whole slab too, and every point knows how far the nearest break is (aG.y): the game draws the cracks with that, as sharp as one likes, and when the slab gives way the pieces take
# its place without anything moving. For every point also: how much light goes through there (aG.x, rays inside the ice), what kind of face it is (aG.z: 0 top, 1 side, 2 broken, 3 underneath).
import bpy, sys, math, json, time, numpy as np
from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt
from mathutils.bvhtree import BVHTree
OUT = sys.argv[sys.argv.index('--') + 1]; T0 = time.time()
# corners of the outline (x, z), in order; the middles of the six pieces
MIS = [
    dict(nome='14', T=1.9, h=.72, C=[(-3.4, -7.0), (1.7, -6.9), (4.7, -4.9), (5.4, -.6), (4.2, 3.6), (4.6, 5.6), (1.4, 7.0), (-2.6, 6.3), (-5.0, 3.9), (-5.3, -1.4), (-4.2, -4.6)],
         S=[(.2, .1), (-3.3, -4.9), (2.9, -4.4), (4.6, 1.6), (1.1, 5.0), (-3.8, 2.9)]),
    dict(nome='20', T=2.3, h=.85, C=[(-4.9, -9.6), (.2, -10.0), (4.9, -8.3), (6.9, -4.4), (5.9, .6), (6.9, 4.6), (4.6, 9.0), (.4, 10.0), (-4.2, 8.7), (-6.6, 5.0), (-5.9, .4), (-6.9, -4.8)],
         S=[(-.4, -.4), (-4.2, -6.6), (3.3, -6.3), (5.0, 1.7), (1.6, 7.1), (-4.5, 4.9)]),
    dict(nome='28', T=2.8, h=1.0, C=[(-5.6, -14.0), (1.4, -13.3), (6.7, -11.2), (9.0, -5.6), (8.0, .6), (9.0, 6.4), (6.2, 11.4), (1.6, 14.0), (-4.2, 12.7), (-8.0, 8.9), (-7.7, 2.6), (-9.0, -3.2), (-7.9, -9.4)],
         S=[(.5, -.6), (-4.8, -9.6), (4.4, -8.9), (6.4, 3.0), (1.3, 9.9), (-5.9, 5.2)]),
]
def h1(i, k): x = np.sin(np.asarray(i, float) * 127.1 + k * 311.7) * 43758.5453; return x - np.floor(x)
def rum(x, k=0, per=None): # smooth noise -1..1; per: after how many steps it repeats
    x = np.asarray(x, float); i = np.floor(x); f = x - i; f = f * f * (3 - 2 * f); w = (lambda j: np.mod(j, per)) if per else (lambda j: j); return (h1(w(i), k) * (1 - f) + h1(w(i + 1), k) * f) * 2 - 1
def rum2(x, y, k=0):
    x, y = np.asarray(x, float), np.asarray(y, float); i, j = np.floor(x), np.floor(y); f, g = x - i, y - j; f = f * f * (3 - 2 * f); g = g * g * (3 - 2 * g); H = lambda a, b: h1(a + b * 57.31, k)
    return ((H(i, j) * (1 - f) + H(i + 1, j) * f) * (1 - g) + (H(i, j + 1) * (1 - f) + H(i + 1, j + 1) * f) * g) * 2 - 1
def contorno(C, h): # the corners slightly rounded, then a point every h metres, a little irregular
    C = np.array(C, float); n = len(C); P = []
    for i in range(n):
        a, b, c = C[i - 1], C[i], C[(i + 1) % n]; r = min(.85, .28 * np.linalg.norm(b - a), .28 * np.linalg.norm(c - b)); p, q = b + (a - b) / np.linalg.norm(a - b) * r, b + (c - b) / np.linalg.norm(c - b) * r
        for t in np.linspace(0, 1, 5): P.append((1 - t) ** 2 * p + 2 * t * (1 - t) * b + t * t * q)
    P = np.array(P); L = np.linalg.norm(np.roll(P, -1, 0) - P, axis=1); s = np.concatenate([[0], np.cumsum(L)]); N = int(round(s[-1] / h)); t = np.arange(N) * s[-1] / N; Q = np.stack([np.interp(t, s, np.append(P[:, k], P[0, k])) for k in (0, 1)], 1)
    d = np.roll(Q, -1, 0) - np.roll(Q, 1, 0); d /= np.linalg.norm(d, axis=1, keepdims=True); no = np.stack([d[:, 1], -d[:, 0]], 1); area = np.sum(Q[:, 0] * np.roll(Q[:, 1], -1) - np.roll(Q[:, 0], -1) * Q[:, 1]); no *= 1 if area > 0 else -1
    k = n * 1.; return Q + no * (.17 * rum(t / 2.6, k, int(s[-1] // 2.6)) + .10 * rum(t / 1.1, k + 1, int(s[-1] // 1.1)))[:, None]
def norma(Q): d = np.roll(Q, -1, 0) - np.roll(Q, 1, 0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); no = np.stack([d[:, 1], -d[:, 0]], 1); area = np.sum(Q[:, 0] * np.roll(Q[:, 1], -1) - np.roll(Q[:, 0], -1) * Q[:, 1]); return no * (1 if area > 0 else -1) # outwards
def dentro(P, Q): # which points P are inside the outline Q
    x, y = P[:, 0][:, None], P[:, 1][:, None]; a, b = Q, np.roll(Q, -1, 0); su = (a[:, 1] > y) != (b[:, 1] > y); xi = a[:, 0] + (y - a[:, 1]) * (b[:, 0] - a[:, 0]) / np.where(np.abs(b[:, 1] - a[:, 1]) < 1e-12, 1e-12, b[:, 1] - a[:, 1]); return (su & (x < xi)).sum(1) % 2 == 1
def lontano(P, A, B): # from every point the distance of the nearest segment
    d = np.full(len(P), 1e9)
    for a, b in zip(A, B): ab = b - a; t = np.clip(((P - a) @ ab) / max(ab @ ab, 1e-12), 0, 1); d = np.minimum(d, np.linalg.norm(P - (a + t[:, None] * ab), axis=1))
    return d
def triangola(V, E): # the triangles of the plane inside the edges E
    v, e, f, ov, oe, of = delaunay_2d_cdt([Vector((float(a), float(b))) for a, b in V], [tuple(map(int, q)) for q in E], [], 1, 1e-6); return np.array([(p.x, p.y) for p in v]), np.array([q for q in f if len(q) == 3], int), ov

def crepe(S, Q0): # the borders between the pieces: [(points of the line, piece, piece)]; the ends are knots (three pieces meet) or points of the outline Q0
    S = np.array(S, float); nodi = []; L = []
    def nodo(p, orlo=None):
        for i, q in enumerate(nodi):
            if np.linalg.norm(q[0] - p) < .25: return i
        nodi.append([p, orlo]); return len(nodi) - 1
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            m = (S[i] + S[j]) / 2; d = S[j] - S[i]; d = np.array([-d[1], d[0]]) / np.linalg.norm(d); t = np.arange(-24, 24, .02); P = m + t[:, None] * d; r = np.linalg.norm(P[:, None] - S[None], axis=2); ok = (r.argmin(1) == i) | (r.argmin(1) == j); ok &= r.min(1) >= r[:, i] - 1e-9; ok &= dentro(P, Q0)
            if ok.sum() < 10: continue
            k = np.flatnonzero(ok); a, b = P[k[0]], P[k[-1]]; ends = []
            for p in (a, b):
                q = np.linalg.norm(Q0 - p, axis=1); o = int(q.argmin()); ends.append(nodo(Q0[o].copy(), o) if lontano(p[None], Q0, np.roll(Q0, -1, 0))[0] < .06 else nodo(p))
            L.append((ends[0], ends[1], i, j))
    R = []
    for a, b, i, j in L:
        A, B = nodi[a][0], nodi[b][0]; d = B - A; l = np.linalg.norm(d); n = max(2, int(round(l / .85))); t = np.linspace(0, 1, n + 1); no = np.array([-d[1], d[0]]) / l; w = np.minimum(1, np.minimum(t, 1 - t) * 4); z = .34 * rum(t * l / 1.9, i * 7 + j) + .20 * rum(t * l / .85 + .4, i * 11 + j + 3) + .22 * math.sin(i + j * 2.) * np.sin(t * math.pi); R.append((A + t[:, None] * d + no * (z * w)[:, None], a, b, i, j))
    return nodi, R

class Solido: # triangles with their own kind of face; then the points are told apart where the surface makes an edge
    def __init__(s): s.P = []; s.F = []; s.Z = []; s.U = []
    def punti(s, P): n = len(s.P); s.P += [tuple(map(float, p)) for p in P]; return n
    def fatto(s, crepa, lam, oltre):
        P = np.array(s.P); F = np.array(s.F); Z = np.array(s.Z); U = np.array(s.U, float) # U: per corner, where one is on the plate (metres)
        N = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); A = np.linalg.norm(N, axis=1); ok = A > 1e-7; F, Z, U, N, A = F[ok], Z[ok], U[ok], N[ok], A[ok]; N /= A[:, None]
        LIM = {0: 52, 1: 23, 2: 17, 3: 60}; per = [[] for _ in P]
        for i, f in enumerate(F):
            for v in f: per[v].append(i)
        NC = np.zeros((len(F), 3, 3))
        for i, f in enumerate(F):
            for c, v in enumerate(f):
                q = [j for j in per[v] if (Z[j] == Z[i] or (Z[i] < 2 and Z[j] < 2)) and N[j] @ N[i] > math.cos(math.radians(max(LIM[Z[i]], LIM[Z[j]]) if Z[i] != Z[j] or Z[i] == 0 else LIM[Z[i]]))]; n = (N[q] * A[q][:, None]).sum(0); NC[i, c] = n / max(np.linalg.norm(n), 1e-9)
        cor = np.concatenate([P[F.ravel()], NC.reshape(-1, 3), U.reshape(-1, 2), Z.repeat(3)[:, None], crepa[F.ravel()][:, None]], 1); q = np.round(cor * [2000] * 3 + [0] if False else cor * np.array([2000] * 3 + [90] * 3 + [500] * 2 + [1, 400])).astype(np.int64); _, uno, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); V = cor[uno]; I = inv.ravel().reshape(-1, 3)
        # how much light goes through: rays inside the ice, from every point
        bvh = BVHTree.FromPolygons([Vector(p) for p in P], [tuple(map(int, f)) for f in F]); rg = np.random.default_rng(4); K = 40; a = (np.arange(K) + .5) / K; fi = np.arange(K) * 2.39996; r = np.sqrt(1 - a); D0 = np.stack([r * np.cos(fi), r * np.sin(fi), np.sqrt(a)], 1); lu = np.zeros(len(V))
        for i, v in enumerate(V):
            n = -v[3:6]; t = np.cross(n, (0, 1, 0) if abs(n[1]) < .9 else (1, 0, 0)); t /= np.linalg.norm(t); b = np.cross(n, t); o = Vector(v[:3] + n * .06 + (oltre - v[:3]) * .02); z = 0
            fuori = 0
            for d in D0:
                w = t * d[0] + b * d[1] + n * d[2]; h = bvh.ray_cast(o, Vector(w), 30.)
                if h[0] is None or h[1] @ Vector(w) < 0: fuori += 1
                else: z += math.exp(-h[3] / lam)
            lu[i] = z / (K - fuori) if fuori < K * .6 else -1 # (-1: the start was outside, in a sharp corner)
        for i in np.flatnonzero(lu < 0): q = np.flatnonzero(lu >= 0); d = np.linalg.norm(V[q, :3] - V[i, :3], axis=1); k = d.argsort()[:3]; lu[i] = lu[q[k]].mean()
        return V, I, lu

def quadri(so, a, b, zona, su, ca, cb): # a strip between two columns of points (indices), one row after the other; su: the side from which it is seen (a point outside)
    for r in range(len(a) - 1):
        q = [a[r], b[r], b[r + 1], a[r + 1]]; P = [np.array(so.P[k]) for k in q]; n = np.cross(P[1] - P[0], P[2] - P[0]) + np.cross(P[2] - P[0], P[3] - P[0]); u = [(ca[r]), (cb[r]), (cb[r + 1]), (ca[r + 1])]
        if n @ su < 0: q, u = q[::-1], u[::-1]
        d1, d2 = np.linalg.norm(np.array(so.P[q[0]]) - so.P[q[2]]), np.linalg.norm(np.array(so.P[q[1]]) - so.P[q[3]])
        for t in (((0, 1, 2), (0, 2, 3)) if d1 <= d2 else ((0, 1, 3), (1, 2, 3))): so.F.append([q[k] for k in t]); so.Z.append(zona); so.U.append([u[k] for k in t])

FILE = {}
for m in MIS:
    T = m['T']; Q = contorno(m['C'], m['h']); N = len(Q); no = norma(Q); arco = np.concatenate([[0], np.cumsum(np.linalg.norm(np.roll(Q, -1, 0) - Q, axis=1))]); k0 = int(m['nome'])
    # the rows of the rim, from the top down: how far inside, how low, how irregular
    RIGHE = [(.62, 0, 0), (.26, -.07, 0), (.04, -.30, .03), (-.05, -T * .42, .16), (.10, -T * .72, .24), (.62, -T, .20)]; M = len(RIGHE); ring = []
    for r, (a, y, k) in enumerate(RIGHE): j = np.arange(N); d = a + k * (.7 * rum(j * .62, k0 + r, None) + .6 * rum(j * 1.0 + .5, k0 * 3 + r)); d[-1] = d[-1]; p = Q - no * d[:, None]; yy = y + (k * .35 * rum(j * .7, k0 * 5 + r) if 0 < r < M - 1 else 0); ring.append(np.stack([p[:, 0], np.broadcast_to(yy, N), p[:, 1]], 1))
    Q0 = ring[0][:, (0, 2)]; nodi, L = crepe(m['S'], Q0); print(m['nome'], 'orlo', N, 'nodi', len(nodi), 'crepe', len(L))
    # the plane of the top: outline, breaks, some points between
    V = [tuple(p) for p in Q0]; E = [(i, (i + 1) % N) for i in range(N)]; dove = {}
    for i, (p, o) in enumerate(nodi):
        if o is None: dove[i] = len(V); V.append(tuple(p))
        else: dove[i] = o
    linee = []
    for P, a, b, i, j in L: k = [dove[a]] + list(range(len(V), len(V) + len(P) - 2)) + [dove[b]]; V += [tuple(p) for p in P[1:-1]]; linee.append(k); E += list(zip(k[:-1], k[1:]))
    VA = np.array(V); SA = np.concatenate([VA[k[:-1]] for k in linee]); SB = np.concatenate([VA[k[1:]] for k in linee]); g = m['h'] * 1.9; rg = np.random.default_rng(k0); cand = []
    for k in linee: # two rows of points along the breaks, so that the distance is right near them
        P = VA[k]; d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); n_ = np.stack([d[:, 1], -d[:, 0]], 1)
        for l in (-1, 1): cand += [tuple(p) for p in (P + l * .5 * n_)[1:-1:1]]
    vicini = len(cand); x0, x1, z0, z1 = Q0[:, 0].min(), Q0[:, 0].max(), Q0[:, 1].min(), Q0[:, 1].max()
    for z in np.arange(z0, z1, g * .87):
        for x in np.arange(x0, x1, g): cand.append((x + (round(z / g) % 2) * g / 2 + rg.uniform(-.2, .2) * g, z + rg.uniform(-.2, .2) * g))
    cand = np.array(cand); ok = dentro(cand, Q0) & (lontano(cand, Q0, np.roll(Q0, -1, 0)) > .42); dc = lontano(cand, SA, SB); ok &= np.where(np.arange(len(cand)) < vicini, dc > .40, dc > .95); tenuti = []
    for p in cand[ok]:
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > (.52 if len(tenuti) < 999 else 1) ** 2 for q in tenuti): tenuti.append(p)
    V2, F2, ov = triangola(V + [tuple(p) for p in tenuti], E); num = {o: i for i, q in enumerate(ov) for o in q}
    # which piece every triangle belongs to: one walks from triangle to triangle without crossing a break
    rotte = {frozenset((num[a], num[b])) for k in linee for a, b in zip(k[:-1], k[1:])}; lati = {}
    for i, f in enumerate(F2):
        for a, b in ((0, 1), (1, 2), (2, 0)): lati.setdefault(frozenset((int(f[a]), int(f[b]))), []).append(i)
    pez = -np.ones(len(F2), int); np_ = 0
    for i in range(len(F2)):
        if pez[i] >= 0: continue
        pila = [i]; pez[i] = np_
        while pila:
            j = pila.pop(); f = F2[j]
            for a, b in ((0, 1), (1, 2), (2, 0)):
                e = frozenset((int(f[a]), int(f[b])))
                if e in rotte: continue
                for k in lati[e]:
                    if pez[k] < 0: pez[k] = np_; pila.append(k)
        np_ += 1
    print('  triangoli sopra', len(F2), 'pezzi', np_); assert np_ == 6, np_
    su = .05 * rum2(V2[:, 0] * .33, V2[:, 1] * .33, k0) + .025 * rum2(V2[:, 0] * .9, V2[:, 1] * .9, k0 + 1); D2 = lontano(V2, SA, SB); orlo = {num[i]: i for i in range(N)}; ends = sorted({n[1] for n in nodi if n[1] is not None}); ae = arco[ends]; per = arco[-1]; da = lambda j: float(np.min(np.minimum(np.abs(arco[j] - ae), per - np.abs(arco[j] - ae)))) # along the rim, how far the nearest break is
    for i, j in orlo.items(): su[i] = 0
    alto = {v: (V2[v][0], su[v], V2[v][1]) for v in range(len(V2))}
    def colonna(j): return [ring[r][j] for r in range(M)]
    def cappello(so, F, idx): # the top
        for f in F:
            f = [int(x) for x in f]; p = [np.array(alto[v]) for v in f]; n = np.cross(p[1] - p[0], p[2] - p[0]); f = f if n[1] > 0 else f[::-1]; so.F.append([idx[v] for v in f]); so.Z.append(0); so.U.append([(V2[v][0], V2[v][1]) for v in f])
    def fondo(so, giro): # underneath: the last row of points, closed
        p = np.array([so.P[i] for i in giro]); v, f, ov_ = triangola([(a[0], a[2]) for a in p], [(i, (i + 1) % len(p)) for i in range(len(p))]); nu = {i: giro[o[0]] for i, o in enumerate(ov_) if o}
        if len(nu) < len(v): print('   fondo: punti nuovi', len(v) - len(nu))
        for t in f:
            if any(int(x) not in nu for x in t): continue
            q = [nu[int(x)] for x in t]; a, b, c = (np.array(so.P[i]) for i in q); n = np.cross(b - a, c - a); q = q if n[1] < 0 else q[::-1]; so.F.append(q); so.Z.append(3); so.U.append([(so.P[i][0], so.P[i][2]) for i in q])
    def finisci(so, crepa, nome, oltre): V_, I_, lu = so.fatto(np.array(crepa), 1.5, oltre); FILE[nome + '_p'], FILE[nome + '_n'], FILE[nome + '_u'] = V_[:, :3], V_[:, 3:6], V_[:, 6:8]; FILE[nome + '_g'] = np.stack([np.minimum(lu, .55), np.clip(V_[:, 9] / 2, 0, 1), V_[:, 8], np.where(V_[:, 8] == 0, np.clip(lontano(V_[:, (0, 2)], Q0, np.roll(Q0, -1, 0)) / 3, 0, 1), 0)], 1); FILE[nome + '_i'] = I_; vol = np.einsum('ij,ij->i', V_[I_[:, 0], :3], np.cross(V_[I_[:, 1], :3], V_[I_[:, 2], :3])).sum() / 6; print('  %-8s %5d punti %5d triangoli, volume %.1f m3, luce %.2f..%.2f' % (nome, len(V_), len(I_), vol, lu.min(), lu.max())); return vol
    # the whole slab
    so = Solido(); idx = {}; cr = []
    for v in range(len(V2)): idx[v] = so.punti([alto[v]]); cr.append(D2[v])
    cappello(so, F2, idx); col = []
    inv = {j: i for i, j in orlo.items()}
    for j in range(N): c = colonna(j); k = so.punti(c[1:]); cr += [da(j)] * (M - 1); col.append([idx[inv[j]]] + list(range(k, k + M - 1)))
    for j in range(N): i2 = (j + 1) % N; a2 = arco[j + 1]; quadri(so, col[j], col[i2], 1, np.array([no[j][0], .15, no[j][1]]), [(arco[j], ring[r][j][1]) for r in range(M)], [(a2, ring[r][i2][1]) for r in range(M)])
    fondo(so, [c[-1] for c in col]); VT = finisci(so, cr, m['nome'], np.array([0, -T / 2, 0.])); VP = 0; meta = []
    # the pieces
    for c in range(6):
        F = F2[pez == c]; cont = {}
        for f in F:
            for a, b in ((0, 1), (1, 2), (2, 0)): cont.setdefault(frozenset((int(f[a]), int(f[b]))), []).append((int(f[a]), int(f[b])))
        vai = {q[0][0]: q[0][1] for q in cont.values() if len(q) == 1}; v0 = next(iter(vai)); giro = [v0]
        while vai[giro[-1]] != v0: giro.append(vai[giro[-1]])
        assert len(giro) == len(vai), 'un pezzo col buco'
        P = np.array([V2[v] for v in giro]); nn = norma(P); cen = P.mean(0); K = len(giro); so = Solido(); idx = {}; cr = []
        for v in sorted({int(x) for f in F for x in f}): idx[v] = so.punti([alto[v]]); cr.append(D2[v])
        cappello(so, F, idx); col = []; ar = np.concatenate([[0], np.cumsum(np.linalg.norm(np.roll(P, -1, 0) - P, axis=1))]); INT = [(0, 0), (.05, .02), (.10, .05), (.17, .16), (.20, .20), (.34, .18)] # a broken wall leans inwards a little
        for i, v in enumerate(giro):
            if v in orlo: cc = colonna(orlo[v])
            else: cc = [np.array([P[i][0] - nn[i][0] * (a + k * (1 + rum2(ar[i] * 1.1, r * .9, c * 5 + k0))), (0 if r == 0 else RIGHE[r][1]) if r else su[v], P[i][1] - nn[i][1] * (a + k * (1 + rum2(ar[i] * 1.1, r * .9, c * 5 + k0)))]) for r, (a, k) in enumerate(INT)]
            k = so.punti(cc[1:]); cr += [2.] * (M - 1); col.append([idx[v]] + list(range(k, k + M - 1)))
        for i in range(K):
            i2 = (i + 1) % K; fuori = giro[i] in orlo and giro[i2] in orlo and (orlo[giro[i2]] - orlo[giro[i]]) % N in (1, N - 1); A = [(ar[i], so.P[k][1]) for k in col[i]]; B = [(ar[i + 1], so.P[k][1]) for k in col[i2]]
            if fuori: j0, j1 = orlo[giro[i]], orlo[giro[i2]]; a0, a1 = arco[j0], arco[j1]; a1 = a1 + per if a1 - a0 < -per / 2 else a1; a0 = a0 + per if a0 - a1 < -per / 2 else a0; A = [(a0, so.P[k][1]) for k in col[i]]; B = [(a1, so.P[k][1]) for k in col[i2]]
            n_ = nn[i] + nn[i2]; quadri(so, col[i], col[i2], 1 if fuori else 2, np.array([n_[0], .15, n_[1]]), A, B)
        fondo(so, [q[-1] for q in col]); VP += finisci(so, cr, f"{m['nome']}_{c}", np.array([cen[0], -T / 2, cen[1]])); meta.append([float(cen[0]), float(cen[1]), float(np.linalg.norm(P - cen, axis=1).max())])
    print('  volume intera %.1f, somma dei pezzi %.1f' % (VT, VP)); FILE[m['nome'] + '_orlo'] = Q; FILE[m['nome'] + '_centri'] = np.array(meta); FILE[m['nome'] + '_spessa'] = np.array([T])
np.savez_compressed(OUT + '/lastre.npz', **FILE); print('fatto in %.1f s' % (time.time() - T0))
