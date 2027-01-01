"""Pista Neve, la palla che si spinge in porta (game/gol.js, game/neve_forme.js): la palla di neve arrotolata a strati, con gli aghi di pino rimasti dentro; il pezzo in cui si rompe; la porta di
tronchi di betulla legati con la corda, con la neve sulla traversa. Il pinguino sta in pinguino.py.
blender --background --python neve_forme.py -- cartella [only=palla,porta]      scrive neve_forme.json, palla.webp, betulla.webp, rete.webp"""
import bpy, sys, os, math, json, time, base64, zlib, numpy as np, OpenImageIO as oiio
from mathutils import Vector
from mathutils.bvhtree import BVHTree
QUI = os.path.dirname(os.path.abspath(__file__)); C_ = open(os.path.join(QUI, 'canne.py'), encoding='utf-8').read()
for a_, b_ in (('ARG = sys.argv', 'def colonne_('), ('def raggi(n)', 'def vista('), ('def chiudi(', '# the road of the course')): exec(C_[C_.index(a_):C_.index(b_)].replace('.24 if pav', '.58 if pav')) # la neve per terra manda su molta luce
D_ = open(os.path.join(QUI, 'draghetto.py'), encoding='utf-8').read(); vN = lambda V, a=-1: V / np.maximum(np.linalg.norm(V, axis=a, keepdims=True), 1e-9)
for a_, b_ in (('A3 = lambda', 'OC, OR, OD'), ('def rete_(', '# ================= I COLORI'), ('def fr(P, k)', 'def colori('), ('def magra(', 'sc = pulito(1.)')): exec(D_[D_.index(a_):D_.index(b_)])
vuoi = lambda n: not SOLO or n in SOLO; FORME = {}; f4 = np.float32
def webp(nome, A, q=88): # righe dall'alto, da 0 a 1
    A = np.ascontiguousarray(np.clip(A, 0, 1), f4); h, w, c = A.shape; s = oiio.ImageSpec(w, h, c, 'uint8'); s.attribute('Compression', f'webp:{q}'); b = oiio.ImageBuf(s); b.set_pixels(oiio.ROI(), A); assert b.write(os.path.join(OUT, nome + '.webp')), b.geterror(); dice(nome, os.path.getsize(os.path.join(OUT, nome + '.webp')) // 1024, 'KB')
def sfoca(A, s, assi=(1, 2)): # morbido, solo dentro la sua faccia
    k = int(3 * s + 1); g = np.exp(-.5 * (np.arange(-k, k + 1) / s) ** 2); g /= g.sum()
    for a in assi: B = np.moveaxis(A, a, -1); B = np.pad(B, [(0, 0)] * (B.ndim - 1) + [(k, k)], mode='edge'); B = np.apply_along_axis(lambda v: np.convolve(v, g, 'valid'), -1, B); A = np.moveaxis(B, -1, a)
    return A
# ================= LA PALLA: un cubo gonfiato a sfera, sei facce su un foglio =================
M_, B_ = 308, 6; L_ = M_ + 2 * B_; FA = [((1, 0, 0), (0, 0, -1), (0, 1, 0)), ((-1, 0, 0), (0, 0, 1), (0, 1, 0)), ((0, 1, 0), (1, 0, 0), (0, 0, -1)), ((0, -1, 0), (1, 0, 0), (0, 0, 1)), ((0, 0, 1), (1, 0, 0), (0, 1, 0)), ((0, 0, -1), (-1, 0, 0), (0, 1, 0))]
def sulla(f, a, b): n, u, v = (A3(*q) for q in FA[f]); return vN(n + np.tan(a * math.pi / 4)[..., None] * u + np.tan(b * math.pi / 4)[..., None] * v)
if vuoi('palla'):
    q = ((np.arange(L_) + .5 - B_) / M_) * 2 - 1; a, b = np.meshgrid(q, -q); D = np.stack([sulla(f, a, b) for f in range(6)]); P = D.reshape(-1, 3); r = np.random.default_rng(31); w1, w2, w3, w4 = [fr(P + q, k) - .5 for q, k in ((11, 5.), (17, 13.), (23, 31.), (29, 72.))]; H = .060 * (fr(P, 1.7) - .5) + .035 * (fr(P + 3, 3.4) - .5); dice('palla', len(P))
    # le strisce di neve che si porta via rotolando: una sull'altra, coi bordi strappati e arricciati
    for k in range(24):
        ax = vN(A3(*((1, 0, 0) if k % 2 == 0 or k > 19 else (.45, .86, .25) if k < 12 else (-.3, .5, .81))) + r.normal(0, .15, 3)); e1 = vN(np.cross(ax, (.3, .2, .93))); e2 = np.cross(ax, e1); t = P @ ax; f = (np.arctan2(P @ e2, P @ e1) - r.uniform(0, TAU)) % TAU; t0, w, l = r.uniform(-.80, .80), r.uniform(.10, .23), r.uniform(1.5, 5.5); c = math.sqrt(1 - t0 * t0)
        e = .045 * w2 + .040 * w3 + .022 * w4; d = np.minimum(np.minimum(w - np.abs(t - t0 + .075 * w1), (f - .12 + .5 * w1 + .20 * w2) * c), (l - f + .5 * w1 + .20 * w2) * c) + e; H = H + r.uniform(.016, .034) * sm(0., .012, d) + .007 * np.exp(-np.maximum(d, 0) / .035) * sm(0, .010, d) - .008 * np.exp(-((d + .008) / .009) ** 2)
    H -= H.mean(); H = .085 * np.tanh(H / .085)
    H += .012 * (fr(P + 5, 22.) - .5) + .013 * w3 * sm(.35, .7, fr(P + 37, 3.1))
    for k in range(1500): # i grumi che si sono attaccati
        c = vN(r.normal(size=3)); rc = .008 + .070 * r.random() ** 3.6; co = P @ c; s = np.flatnonzero(co > math.cos(rc * 1.5)); d = np.sqrt(np.maximum(2 - 2 * co[s], 0)) / rc * (1 + 1.3 * w2[s] + 1.5 * w3[s]); h0 = np.median(H[s]); H[s] = np.maximum(H[s], h0 - .006 + rc * (.58 * np.sqrt(np.maximum(1 - d * d, 0)) * (.6 + .4 * r.random()) + .35 * w4[s] - .5 * (d >= 1)))
    H += .0105 * (fr(P + 5, 44.) - .5) + .0075 * (fr(P + 9, 95.) - .5); T = np.full(len(P), -1.); dice('strati e grumi')
    def legnetto(p, di, l, wd, tono): # un ago o un rametto premuto nella neve
        s = np.flatnonzero(P @ p > math.cos(l + .06)); z = np.clip((P[s] - p) @ di, 0, l); d = np.linalg.norm(P[s] - vN(p + z[:, None] * di), axis=1) / (wd * (1 - .45 * z / l)); m = d < 1.; j = s[m]; H[j] = np.maximum(H[j] * .5 + np.median(H[s]) * .5, np.median(H[s])) + wd * .55 * np.sqrt(1 - d[m] ** 2); T[j] = tono * (.75 + .5 * np.sqrt(1 - d[m] ** 2)); k = s[(d >= 1.) & (d < 1.9)]; H[k] -= .004
    for k in range(20): # aghi di pino, a due a due
        p = vN(r.normal(size=3)); di = vN(np.cross(p, r.normal(size=3)))
        for g in range(r.integers(1, 4)): e = vN(di + np.cross(p, di) * r.normal(0, .35)); legnetto(vN(p + r.normal(0, .02, 3)), vN(e - p * (e @ p)), r.uniform(.055, .10), .0062, r.uniform(.13, .22))
    for k in range(8): p = vN(r.normal(size=3)); di = vN(np.cross(p, r.normal(size=3))); l = r.uniform(.12, .24); wd = r.uniform(.010, .014); legnetto(p, di, l, wd, r.uniform(.05, .11)); z = vN(p + di * l * .5); e = vN(di + np.cross(z, di) * .8); legnetto(z, vN(e - z * (e @ z)), l * .35, wd * .7, .08)
    H, T = H.reshape(6, L_, L_), T.reshape(6, L_, L_); g3, g12, g36 = sfoca(H, 2.5), sfoca(H, 9.), sfoca(H, 30.); bi = np.clip(.845 + 5.5 * np.clip(H - g3, -.02, .008) + 3.6 * np.clip(H - g12, -.05, .018) + .9 * (H - g36) + .05 * (fr(P + 21, 9.).reshape(H.shape) - .5), .34, 1.); dice('ombre nei solchi', np.quantile(bi, (.02, .1, .5, .9)).round(2)); bi = np.where(T >= 0, T, bi)
    H0 = sfoca(H, 11.); gu = lambda Q: np.gradient(Q, axis=2); gv = lambda Q: -np.gradient(Q, axis=1); Q, Q0 = D * (1 + H)[..., None], D * (1 + H0)[..., None]; N1, U0, V0 = np.cross(gu(Q), gv(Q)), vN(gu(Q0)), vN(gv(Q0)); N0 = vN(np.cross(U0, V0)); z = np.maximum((N1 * N0).sum(-1), 1e-9); sl = np.stack([(N1 * U0).sum(-1) / z, (N1 * V0).sum(-1) / z], -1); dice('pendenze', np.quantile(np.abs(sl), (.5, .9, .99)).round(2)); sl = np.tanh(sl * .9)
    F_ = np.concatenate([sl * .5 + .5, bi[..., None]], -1); webp('palla', np.concatenate([np.concatenate(list(F_[:3]), 1), np.concatenate(list(F_[3:]), 1)], 0), 78)
    n = 14; g = np.linspace(-1, 1, n + 1); x = B_ + (g + 1) / 2 * M_ - .5; xi = np.clip(x.astype(int), 0, L_ - 2); xf = x - xi
    def presa(A, righe, col): i, fi = xi[col], xf[col][..., None]; y = L_ - 1 - x[righe]; j = np.clip(y.astype(int), 0, L_ - 2); fj = (y - j)[..., None]; return (A[j, i] * (1 - fi) + A[j, i + 1] * fi) * (1 - fj) + (A[j + 1, i] * (1 - fi) + A[j + 1, i + 1] * fi) * fj
    G = Masso(); PX = lambda f, X, Y: ((f % 3 * L_ + X + .5) / (3 * L_), 1 - (f // 3 * L_ + (L_ - 1 - Y) + .5) / (2 * L_)) # X, Y: punti del foglio dentro la faccia, Y dal basso
    for f in range(6):
        R, K = np.meshgrid(range(n + 1), range(n + 1), indexing='ij'); p, m = presa(Q0[f], R, K), vN(presa(N0[f], R, K)); u, v = PX(f, x[K], x[R]); k = len(G.P); G.P += p.reshape(-1, 3).tolist(); G.N += m.reshape(-1, 3).tolist(); G.U += list(zip(u.ravel().tolist(), v.ravel().tolist())); G.K += [(.5, 0)] * (n + 1) ** 2; o = (np.arange(n)[:, None] * (n + 1) + np.arange(n)[None]).ravel(); G.F.append((k, (n + 1) ** 2, [t for i in o.tolist() for t in ((i, i + 1, i + n + 2), (i, i + n + 2, i + n + 1))])); G.M.append(None)
    G.V = np.ones(len(G.P)); G.G = np.zeros(len(G.P)); FORME['palla'], GP = chiudi(G, .0002)
    # il pezzo: spigoli dove si e' rotta, tondo dov'era la pelle; si veste con lo stesso foglio
    r = np.random.default_rng(8); piani = vN(r.normal(size=(7, 3))); qu = .52 + .30 * r.random(7)
    def fz(X, Y, Z): Pz = np.stack([X, Y, Z], -1).reshape(-1, 3); d = np.sqrt(X * X + Y * Y + Z * Z) - 1.; d = np.maximum.reduce([d] + [X * p[0] + Y * p[1] + Z * p[2] - q for p, q in zip(piani, qu)]); return d + (fr(Pz, 2.2).reshape(X.shape) - .5) * .30 + (fr(Pz + 5, 6.).reshape(X.shape) - .5) * .10
    V, F = rete_(fz, (-1.3,) * 3, (1.3,) * 3, .07); me = bpy.data.meshes.new('p'); me.from_pydata([tuple(q) for q in V], [], [tuple(int(a) for a in q) for q in F]); me.update(); o = bpy.data.objects.new('p', me); bpy.context.scene.collection.objects.link(o); md = o.modifiers.new('d', 'DECIMATE'); md.ratio = 300 / (2 * len(F)); m2 = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); m2.calc_loop_triangles(); P = np.array([q.co[:] for q in m2.vertices]); N = np.array([q.normal[:] for q in m2.vertices]); I = np.array([q.vertices[:] for q in m2.loop_triangles])
    fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); fa = np.argmax(fn @ np.array([q[0] for q in FA], float).T, 1); G = Masso(); nu = {}; T_ri = []
    for t, f in zip(I, fa):
        T = []
        for i in t:
            if (i, f) not in nu: x_, y_ = [np.clip((P[i] @ A3(*FA[f][j]) * .62 + 1) / 2, .02, .98) * M_ + B_ - .5 for j in (1, 2)]; nu[i, f] = len(G.P); G.P.append(P[i].tolist()); G.N.append(N[i].tolist()); G.U.append(tuple(float(q) for q in PX(int(f), x_, y_))); G.K.append((.5, 0))
            T.append(nu[i, f])
        T_ri.append(tuple(T))
    G.F = [(0, len(G.P), T_ri)]; G.M = [None]; G.V = np.clip(.62 + .38 * np.array(G.N)[:, 1], .2, 1); G.G = np.zeros(len(G.P)); FORME['pezzo'], _ = chiudi(G, .0005)
# ================= LA PORTA: x di traverso, y dalla strada, z in avanti (chi arriva viene da z < 0) =================
LARGA, ALTA = 11.1, 8.6
if vuoi('porta'):
    W_, H_ = 512, 1024; LU, LV = 1.9, 3.8; xx, yy = np.meshgrid((np.arange(W_) + .5) / W_ * LU, (H_ - np.arange(H_) - .5) / H_ * LV); r = np.random.default_rng(7)
    def rp(gx, gy, s): # rumore che si ripete
        g = np.random.default_rng(s).random((gy, gx)); X, Y = xx / LU * gx - .5, yy / LV * gy - .5; i, j = np.floor(X).astype(int), np.floor(Y).astype(int); f, e = X - i, Y - j; f, e = f * f * (3 - 2 * f), e * e * (3 - 2 * e); return (g[j % gy, i % gx] * (1 - f) + g[j % gy, (i + 1) % gx] * f) * (1 - e) + (g[(j + 1) % gy, i % gx] * (1 - f) + g[(j + 1) % gy, (i + 1) % gx] * f) * e
    gi = lambda c, l: lambda v: (v - c + l / 2) % l - l / 2; T = .865 + .13 * (rp(3, 12, 1) - .5) + .10 * (rp(5, 64, 2) - .5) + .06 * (rp(46, 230, 3) - .5); H = .0016 * rp(4, 34, 4) + .0008 * rp(24, 210, 5); n9, n7 = rp(38, 90, 6), rp(70, 190, 9)
    for k in range(9): # dove la pelle bianca si e' staccata: sotto e' rosa arancio, il bordo si arriccia
        dx, dy = gi(r.uniform(0, LU), LU)(xx), gi(r.uniform(0, LV), LV)(yy); a, b = r.uniform(.16, .46), r.uniform(.022, .060); d = b * np.sqrt(np.clip(1 - (dx / a) ** 2, 0, 1)) * (1.25 - .9 * rp(14, 8, 20 + k)) - np.abs(dy + .05 * (rp(7, 8, 40 + k) - .5) + .012 * (rp(40, 60, 60 + k) - .5)) ; m = sm(0, .006, d); T = T * (1 - m) + m * (.40 + .12 * n9); H = H - .0016 * m + .0034 * np.exp(-((d + .004) / .005) ** 2) * (dy > 0)
    for k in range(560): # le tacche scure di traverso
        l = .012 * (22 if k < 50 else 7) ** r.random(); hh = r.uniform(.0028, .0052) * (1.25 if k < 50 else 1); dx, dy = gi(r.uniform(0, LU), LU)(xx), gi(r.uniform(0, LV), LV)(yy); s = (np.abs(dx) < l * .6) & (np.abs(dy) < .03); e = np.maximum(1 - (2 * dx[s] / l) ** 2, 0); d = np.abs(dy[s] + .0025 * np.sin(dx[s] * 60 + k)) / (hh * np.sqrt(e) + 1e-4); m = sm(1.25, .7, d); T[s] = T[s] * (1 - m) + m * r.uniform(.13, .30); H[s] += .0012 * np.exp(-((d - 1.5) / .5) ** 2) * (e > 0) - .0014 * m
    for k in range(10): # gli occhi neri dove c'era un ramo
        s = r.uniform(.05, .125); dx, dy = gi(r.uniform(0, LU), LU)(xx), gi((k + r.uniform(.2, .8)) * LV / 10, LV)(yy); q = np.abs(dx + .25 * s * (n7 - .5)); d = np.minimum(np.hypot(dx / (s * .62), (dy + .12 * s) / (s * .50)), np.maximum((q / (s * 2.1)) ** 2 * 1.1, np.abs(dy + .55 * q ** 1.15 * (s ** -.15) - .30 * s) / (s * (.34 - .11 * np.minimum(q / s, 2.4))))) + 1.1 * (n7 - .5) + .5 * (n9 - .5); m = sm(1.08, .80, d); T = T * (1 - m) + m * (.02 + .20 * n7 * n9); H = H + .0060 * m * (n7 - .2); k2 = sm(1.5, 1.1, d) * (1 - m); T = T * (1 - .30 * k2)
    sx, sy = -np.gradient(H, LU / W_, axis=1), np.gradient(H, LV / H_, axis=0); sl = np.tanh(np.stack([sx, sy], -1) * 2.2); dice('betulla', np.quantile(np.abs(sl), (.5, .9, .99)).round(2)); webp('betulla', np.concatenate([sl * .5 + .5, T[..., None]], -1), 86)
    # la rete: un rombo, coi nodi agli incroci (si ripete)
    u, v = np.meshgrid((np.arange(128) + .5) / 128, (np.arange(128) + .5) / 128); da, db = np.abs((u + v) % 1 - .5) / 2 ** .5, np.abs((u - v) % 1 - .5) / 2 ** .5; c = np.maximum(sm(.050, .030, da), sm(.050, .030, db)); c = np.maximum(c, sm(.098, .070, np.hypot(da, db))); webp('rete', np.repeat(c[..., None], 3, -1), 84)
    ms = Masso(); BARK, SEGA, CORDA, NEVE, GHIACCIO = 0, .5, 1., 1.5, 2.
    def griglia_(P, N, U, tono, tipo): # punti (righe, colonne, 3): le facce guardano dalla parte di N
        h, w = P.shape[:2]; k = len(ms.P); ms.P += P.reshape(-1, 3).tolist(); ms.N += vN(N).reshape(-1, 3).tolist(); ms.U += [tuple(q) for q in np.broadcast_to(U, (h, w, 2)).reshape(-1, 2).tolist()]; ms.K += [(float(q), tipo) for q in np.broadcast_to(tono, (h, w)).ravel()]; o = (np.arange(h - 1)[:, None] * w + np.arange(w - 1)[None]).ravel(); I = np.concatenate([np.stack([o, o + 1, o + w + 1], 1), np.stack([o, o + w + 1, o + w], 1)]); p, m = P.reshape(-1, 3), N.reshape(-1, 3); g = (np.cross(p[I[:, 1]] - p[I[:, 0]], p[I[:, 2]] - p[I[:, 0]]) * m[I].mean(1)).sum(1) < 0; I[g] = I[g][:, [0, 2, 1]]; ms.F.append((k, h * w, [tuple(t) for t in I.tolist()])); ms.M.append(np.array(P.reshape(-1, 3)))
    def cornice(P, chiuso=False): # le due direzioni di traverso lungo una linea
        T = vN(np.roll(P, -1, 0) - np.roll(P, 1, 0)) if chiuso else vN(np.gradient(P, axis=0)); s = vN(np.cross(T[0], (.13, .99, .05) if abs(T[0][1]) < .9 else (0, .1, 1.))); S_ = []
        for t in T: s = vN(s - t * (s @ t)); S_.append(s)
        S_ = np.array(S_); return T, S_, np.cross(T, S_)
    def tronco(A, B, ra, rb, seme, anelli, lati=14, storto=.06, sega=(1, 1), scuro=.0, sag=0.): # un tronco: la corteccia gira intorno, le punte segate
        A, B = A3(*A), A3(*B); l = np.linalg.norm(B - A); t = np.linspace(0, 1, anelli); q = np.random.default_rng(seme); w = lambda s: storto * np.sin(t * 5.1 + q.uniform(0, 6)) + storto * .5 * np.sin(t * 11.3 + q.uniform(0, 6)); P = A + (B - A) * t[:, None]; T, S_, N_ = cornice(P); P = P + S_ * w(0)[:, None] + N_ * w(1)[:, None] - A3(0, sag, 0) * (4 * t * (1 - t))[:, None]; T, S_, N_ = cornice(P); a = np.linspace(0, TAU, lati + 1); ro = (ra + (rb - ra) * t)[:, None] * (1 + .045 * np.sin(2 * a[None] + 3 * t[:, None] + seme) + .03 * np.sin(3 * a[None] - 7 * t[:, None])); ro[:, -1] = ro[:, 0]; n = np.cos(a)[None, :, None] * S_[:, None] + np.sin(a)[None, :, None] * N_[:, None]; off = q.uniform(0, 1); U = np.stack(np.broadcast_arrays(a[None] / TAU, t[:, None] * l / LV + off), -1); griglia_(P[:, None] + n * ro[..., None], n, U, .5 + .5 * q.random() * 0 + scuro * sm(1.4, 0, t * l)[:, None] * .5, BARK)
        for e, i in zip(sega, (0, -1)):
            if e: R = P[i] + n[i] * ro[i][:, None]; c = P[i] + T[i] * (.02 if i else -.02); G = np.stack([np.repeat(c[None], lati + 1, 0), R]); Ug = np.stack([np.zeros((lati + 1, 2)), np.stack([np.cos(a), np.sin(a)], 1) * ro[i][:, None]]); griglia_(G, np.broadcast_to(T[i] * (1 if i else -1), G.shape), Ug, .5, SEGA)
        return P, T, S_, N_, ro.mean(1)
    def corda(P, r=.042, lati=4, chiuso=True, tono=.5): # la corda: quattro lati bastano, il resto lo fa la luce
        P = np.asarray(P, float); T, S_, N_ = cornice(P, chiuso); l = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.concatenate([P, P[:1]]) if chiuso else P, axis=0), axis=1))]); a = np.linspace(0, TAU, lati + 1)
        if chiuso: P, S_, N_ = [np.concatenate([q, q[:1]]) for q in (P, S_, N_)]
        n = np.cos(a)[None, :, None] * S_[:, None] + np.sin(a)[None, :, None] * N_[:, None]; griglia_(P[:, None] + n * r, n, np.stack(np.broadcast_arrays(a[None] / TAU, l[:, None] * 1.), -1), tono, CORDA)
    def giro_(c, e1, e2, a, b, n=12, k=3.): t = np.arange(n) / n * TAU; q = np.abs(np.cos(t)) ** k + np.abs(np.sin(t)) ** k; q = q ** (-1 / k); return A3(*c) + (np.cos(t) * q)[:, None] * a * A3(*e1) + (np.sin(t) * q)[:, None] * b * A3(*e2) # un anello un po' quadrato
    r = np.random.default_rng(12); RT = .285; zt = -.56; TR = tronco((-LARGA - 1.15, ALTA - .02, zt), (LARGA + 1.05, ALTA + .06, zt - .03), .285, .245, 3, 26, 14, .035, sag=.10)
    tr = lambda x: [np.interp(x, TR[0][:, 0], q) for q in (TR[0][:, 1], TR[0][:, 2], TR[4])]
    for e in (-1, 1):
        tronco((e * LARGA, -1.2, 0), (e * (LARGA + .03), ALTA + .62 + .12 * e, .0), .345, .270, 5 + e, 14, 14, .03, (0, 1), .9); tronco((e * (LARGA + .05), ALTA - .30, .34), (e * (LARGA + .55), -.55, 4.75), .115, .135, 9 + e, 9, 9, .03, (1, 0), .5); tronco((e * (LARGA + .33), .42, -.45), (e * (LARGA + .72), .36, 4.9), .085, .075, 12 + e, 6, 8, .02, (1, 1))
        y, z, rt = tr(e * LARGA); m = (z + .0) / 2 - .01
        for g in (-1, 1): # la legatura a croce: il palo davanti e la traversa stretti insieme
            d1, d2 = A3(.7071, .7071 * g, 0), A3(-.7071 * g, .7071, 0)
            for i in range(5): corda(giro_((e * LARGA, y, m) + d2 * (i - 2) * .088 + A3(0, 0, -.02 * (g > 0)), d1, (0, 0, 1), .500 - .010 * abs(i - 2), .620 + .012 * (g > 0)), .044)
        for i in range(4): corda(giro_((e * LARGA, ALTA - .62 - i * .088, .09), (1, 0, 0), (0, 0, 1), .335, .440, 12, 2.4), .040) # il puntone dietro
        for i in range(3): corda(giro_((e * (LARGA + .17), .30 + i * .075, -.06), (1, 0, 0), (0, 0, 1), .50, .40, 12, 2.6), .034)
        for i, (x0, l) in enumerate(((.30, .85), (-.16, .58))): # due capi che pendono, col nodo
            t = np.linspace(0, 1, 7)[:, None]; P = A3(e * LARGA + x0, y - .30, z - rt - .05) + t * A3(.05 * (1 - 2 * i), -l, -.05) + np.sin(t * 5 + i) * A3(.035, 0, .02); corda(P, .034, 4, False); c = P[-1]; u, v = np.meshgrid(np.linspace(0, TAU, 8), np.linspace(0, math.pi, 5)); n = np.stack([np.sin(v) * np.cos(u), np.cos(v), np.sin(v) * np.sin(u)], -1); griglia_(c + n * (.062, .075, .062), n, np.stack([u / TAU, v * .3], -1), .45, CORDA)
    # la neve: sulla traversa a cuscini, in cima ai pali, ai piedi
    xs = np.linspace(-LARGA - 1.05, LARGA + .95, 52); al = .11 + .12 * np.array([vn(x * .9 + 40, 3) for x in xs]) + .08 * np.array([vn(x * 2.7 + 9, 5) for x in xs]); al *= sm(.16, .34, np.array([vn(x * .62 + 7.3, 8) for x in xs])) * sm(0, .5, LARGA + 1.05 - np.abs(xs)); al = np.maximum(al, .004); th = np.radians(np.linspace(-82, 82, 9)); y, z, rt = tr(xs); gr = (rt[:, None] - .012) + al[:, None] * np.clip(np.cos(th), 0, 1)[None] ** .55; P = np.stack([np.repeat(xs[:, None], 9, 1), y[:, None] + gr * np.cos(th)[None], z[:, None] + gr * np.sin(th)[None] * 1.04], -1); N = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)); N = N * np.sign(N[..., 1].mean()); griglia_(P, N, (0, 0), .9, NEVE)
    def cumulo(c, R, h, k, buco=0., seme=1): # un mucchietto tondo
        a, t = np.meshgrid(np.linspace(0, TAU, 17), np.linspace(buco, 1, 6)); w = 1 + .22 * np.sin(2 * a + seme) + .14 * np.sin(3 * a + seme * 2.1); w[:, -1] = w[:, 0]; y = h * (np.cos(np.clip(t, 0, 1) * math.pi) * .5 + .5) ** k - .03 * t; P = A3(*c) + np.stack([R * w * t * np.cos(a), y, R * w * t * np.sin(a)], -1); N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)); N = N * np.sign(N[..., 1:2] + 1e-9); N = np.where(np.linalg.norm(N, axis=-1, keepdims=True) < 1e-9, A3(0, 1, 0), N); N[:, -1] = N[:, 0] = N[:, 0] + N[:, -1]; griglia_(P, N, (0, 0), .9, NEVE)
    for e in (-1, 1): cumulo((e * (LARGA + .03), ALTA + .62 + .12 * e, 0), .33, .26, .75, 0, 2 + e); cumulo((e * LARGA, -.02, 0), 1.45, .55, 1.2, .18, 4 + e); cumulo((e * (LARGA + .52), -.02, 4.5), .95, .36, 1.2, .10, 7 + e)
    for x in np.concatenate([r.uniform(3.6, 10.2, 9), -r.uniform(3.6, 10.2, 10), r.uniform(-3, 3, 3)]): # i ghiaccioli sotto la traversa
        y, z, rt = tr(x); l = r.uniform(.16, .58); q = r.uniform(.022, .036); t = np.linspace(0, 1, 4)[:, None, None]; a = np.linspace(0, TAU, 6)[None, :, None]; n = np.concatenate([np.cos(a), 0 * a + .12, np.sin(a)], -1); ra = q * (1 - t) ** .8 * (1 + .25 * np.sin(t * 14)); P = A3(x, y - rt * .96 + .03, z + r.uniform(-.06, .06)) + np.concatenate([np.cos(a) * ra, -l * t * np.ones_like(a), np.sin(a) * ra], -1); griglia_(P, np.broadcast_to(n, P.shape), (0, 0), .9, GHIACCIO)
    luce(ms, 36, [], lambda x, z: 0., 99.); dice('luce'); FORME['porta'], _ = chiudi(ms, .0005)
    # la rete ai lati: un lenzuolo a triangolo che fa un po' di pancia
    for e in (-1, 1):
        ms = Masso(); A, B, C = A3(e * (LARGA + .10), ALTA - .5, .22), A3(e * (LARGA + .30), .34, .0), A3(e * (LARGA + .62), .34, 4.35); m = 8; u, t = np.meshgrid(np.linspace(0, 1, m), np.linspace(0, 1, 11)); P = A + (B - A) * t[..., None] + (C - B) * (u * t)[..., None]; pa = np.sin(math.pi * u) * np.sin(math.pi * np.clip(t, 0, 1) ** 1.4) * t; P = P + A3(e * .55, -.10, 0) * pa[..., None]; U = np.stack([P[..., 2] / .46, P[..., 1] / .46], -1); N = np.broadcast_to(A3(e, .05, -.1), P.shape); U = U - 2.; h, w = P.shape[:2]; griglia_(P, N, U * .2, .8, NEVE); ms.V = np.ones(len(ms.P)); ms.G = np.zeros(len(ms.P)); FORME['rete' + ('D' if e < 0 else 'S')], _ = chiudi(ms, .0005)
json.dump(FORME, open(os.path.join(OUT, 'neve_forme' + ('' if not SOLO else '_' + SOLO[0]) + '.json'), 'w'), separators=(',', ':')); dice('scritto', {k: [q['n'], q['t'] // 3] for k, q in FORME.items()})
