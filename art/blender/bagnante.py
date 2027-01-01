# Who sits in the bath-tub on top of the giant car wash (lavaggio.py): our own realistic cockatiel (blend/calopsite/calopsite_vere.blend, opened and never written), with a shower cap from which only the crest comes out, half closed
# eyes and a bubble pipe in the beak; foam that spills over the brim, one foot out of the foam at the other end, and a chick that floats. Colours, shade and light live in the points: no pictures. Two pieces: what stays still, and the
# head, that turns round the neck. Frame: x to the right of who arrives, y up, z towards who arrives; the game's (half a turn) at the end.
#   blender --background --python bagnante.py -- <where to write> <calopsite_vere.blend>
import bpy, sys, os, json, math, time, base64, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
t0 = time.time(); ARG = sys.argv[sys.argv.index('--') + 1:]; OUT = ARG[0]; dice = lambda *a: print('RISULTATO', *a, round(time.time() - t0), 's', flush=True); vN = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9); sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
QUI_B = os.path.dirname(os.path.abspath(__file__)); D_ = open(os.path.join(QUI_B, 'draghetto.py'), encoding='utf-8').read()
bpy.ops.wm.open_mainfile(filepath=ARG[1]); bpy.context.view_layer.update()
for a_, b_ in (('A3 = lambda', 'OC, OR, OD'), ('def rete_(', '# ================= I COLORI'), ('def fr(P, k)', 'def colori(')): exec(D_[D_.index(a_):D_.index(b_)])
srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055); esa = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]); K, GIR, O = 15., math.radians(-24), np.array([-1.20, 12.95, -.10]); PZ = dict(fermo=[], testa=[])
def gira_y(V, a): c, s = math.cos(a), math.sin(a); return np.stack([V[:, 0] * c + V[:, 2] * s, V[:, 1], -V[:, 0] * s + V[:, 2] * c], 1)
def metti(dove, V, F, C, tipo=8, r=.8, taglio=-99): V, F = np.asarray(V, float), [list(f) for f in F]; F = [f for f in F if V[f, 1].max() > taglio]; PZ[dove].append((V, F, np.broadcast_to(np.asarray(C, float), V.shape).copy(), tipo + (20 if dove == 'testa' else 0), r))
def prendi(coll, nome, tri, tieni=None): # an object of ours, in the bird's own axes, made light
    c = bpy.data.collections[coll]; vuoto = bpy.data.objects[coll]; o = next(q for q in c.objects if q.name.split('.')[0] == nome.split('.')[0] and q.name.endswith(nome.split('.')[1] if '.' in nome else '') ); q = o.copy(); q.data = o.data.copy(); q.parent = None; q.matrix_world = vuoto.matrix_world.inverted() @ o.matrix_world; bpy.context.scene.collection.objects.link(q); n = sum(len(p.vertices) - 2 for p in q.data.polygons)
    if n > tri: d = q.modifiers.new('d', 'DECIMATE'); d.ratio = tri / n; bpy.context.view_layer.update(); e = q.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = bpy.data.meshes.new_from_object(e)
    else: me = q.data
    V = np.array([q.matrix_world @ v.co for v in me.vertices]); F = [list(p.vertices) for p in me.polygons]; a = me.color_attributes.get('Col'); C = np.array([d.color[:3] for d in a.data]) if a else np.full((len(V), 3), .02); bpy.data.objects.remove(q); return np.stack([V[:, 0], V[:, 2], -V[:, 1]], 1), F, srgb(C)
A = 'calopsita_alta'; capo = prendi(A, 'head', 1500); c0 = (capo[0].min(0) + capo[0].max(0)) / 2; R = (capo[0].max(0) - capo[0].min(0)) / 2; dice('head', c0.round(4), R.round(4)); COLLO = c0 - np.array([0, R[1] * .80, R[2] * .15])
in_scena = lambda V: gira_y(np.asarray(V) * K, GIR) + O
def guance(V, C): g = np.hypot(np.hypot(np.abs(V[:, 0]) - .040, V[:, 1] - c0[1] + .012), V[:, 2] - c0[2] - .020); return C + (esa('#ec6a24') - C) * sm(.030, .017, g)[:, None] # the orange cheeks, a little further forward: they must be seen from the road
def su_ciuffo(V): # the crest stands up in front of the cap
    o = np.array([0, .196, .052]); W = (V - o) * (1.25, 1.30, 1.25); a = math.radians(38); return o + np.stack([W[:, 0], W[:, 1] * math.cos(a) - W[:, 2] * math.sin(a), W[:, 1] * math.sin(a) + W[:, 2] * math.cos(a)], 1)
for n, tri in (('petto', 1500), ('head', 1500), ('beak', 620), ('crest', 704)): V, F, C = capo if n == 'head' else prendi(A, n, tri); V = su_ciuffo(V) if n == 'crest' else V; C = guance(V, C) if n == 'head' else C; metti('fermo' if n == 'petto' else 'testa', in_scena(V), F, C * (1 if n != 'petto' else 1.05), 8, .8 if n != 'beak' else .35, 12.8 if n == 'petto' else -99)
# the eyes: dark, shiny, half closed by a lid
for n in ('occhio', 'occhio.001'):
    V, F, C = prendi(A, n, 200); c = (V.min(0) + V.max(0)) / 2; V = c + (V - c) * 1.55 + (np.sign(c[0]) * -.0015, .001, .0015); c = (V.min(0) + V.max(0)) / 2; r = (V.max(0) - V.min(0)).max() / 2; metti('testa', in_scena(V), F, esa('#140d0b'), 0, .06); u, v = np.meshgrid(np.linspace(0, 2 * math.pi, 17), np.linspace(0, math.radians(97), 7)); asse = vN(np.array([np.sign(c[0]) * .34, .84, .06])); a = vN(np.cross(asse, (0, 0, 1.))); b = np.cross(asse, a); L = c + r * 1.13 * (np.sin(v)[..., None] * (np.cos(u)[..., None] * a + np.sin(u)[..., None] * b) + np.cos(v)[..., None] * asse); metti('testa', in_scena(L.reshape(-1, 3)), [[j * 17 + i, j * 17 + i + 1, (j + 1) * 17 + i + 1, (j + 1) * 17 + i] for j in range(6) for i in range(16)], esa('#cfc08c'))
# the shower cap: a puffed dome held by an elastic with a frill; the crest comes out in front
nu, nv = 60, 18; n_ = vN(np.array([0, .88, -.50])); a = np.array([1., 0, 0]); b = np.cross(n_, a); c1 = c0 + np.array([0, R[1] * .47, -R[2] * .34]); u, t = np.meshgrid(np.linspace(0, 2 * math.pi, nu + 1), np.linspace(-.16, 1, nv)); q = np.clip(t, 0, 1); rr = np.where(t < 0, 1.03 - t * 1.05 + .06 * np.sin(u * 15) * (-t / .16), np.cos(q * math.pi / 2) ** .62 * (1.02 + .30 * np.sin(np.clip(q * 1.5, 0, 1) * math.pi))) * (1 + .045 * np.sin(u * 15 + 1) * np.exp(-q * 5)); hh = np.where(t < 0, t * .30, 1.18 * np.sin(q * math.pi / 2)); V = c1 + (np.cos(u) * rr * R[0] * 1.12)[..., None] * a + (np.sin(u) * rr * R[2] * 1.02)[..., None] * b + (hh * R[1] * 1.28)[..., None] * n_
P = V.reshape(-1, 3); punti = [(i * 2 * math.pi / m + j, h) for j, (m, h) in enumerate(((7, .22), (6, .60), (1, 1.0))) for i in range(m)]; d = np.full(P.shape[0], 9.); U, TT = u.ravel(), t.ravel()
for uu, h in punti: d = np.minimum(d, np.hypot(((U - uu + math.pi) % (2 * math.pi) - math.pi) * np.cos(np.clip(TT, 0, .95) * math.pi / 2) ** .62, (TT - h) * 1.55))
C = np.where(((d < .25) & (TT > 0))[:, None], esa('#fbf1dc'), esa('#ee8577')); C = np.where((TT < .02)[:, None], esa('#f7ead0'), C); metti('testa', in_scena(P), [[j * (nu + 1) + i, j * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i] for j in range(nv - 1) for i in range(nu)], C, 8, .45); nf = 5; metti('testa', in_scena(P[:nf * (nu + 1)] - .0016 * vN(P[:nf * (nu + 1)] - c1)), [[j * (nu + 1) + i, (j + 1) * (nu + 1) + i, (j + 1) * (nu + 1) + i + 1, j * (nu + 1) + i + 1] for j in range(nf - 1) for i in range(nu)], esa('#f3dfc0'), 8, .6)
# the bubble pipe: from the beak it goes down and up again
def tubo_(P, r, n=9): P = np.asarray(P, float); T = vN(np.gradient(P, axis=0)); r = np.broadcast_to(np.asarray(r, float), (len(P),)); a = vN(np.cross(T[0], (0, 0, 1.) if abs(T[0][2]) < .9 else (0, 1., 0))); V = []; [V.extend([p + q * (a := vN(a - d * (a @ d))) * math.cos(w) + q * np.cross(d, a) * math.sin(w) for w in np.linspace(0, 2 * math.pi, n + 1)]) for p, d, q in zip(P, T, r)]; return np.array(V), [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i] for j in range(len(P) - 1) for i in range(n)]
be = prendi(A, 'beak', 620)[0]; p0 = np.array([.006, be[:, 1].min() + (be[:, 1].max() - be[:, 1].min()) * .24, be[:, 2].max() - .006]); r = R[1]; s = np.linspace(0, 1, 16); PI_ = p0 + np.stack([-1.55 * r * s ** 1.1, -.60 * r * np.sin(s * math.pi * .80) - .18 * r * s, .62 * r * np.sin(s * math.pi * .62)], 1); metti('testa', in_scena(PI_ + 0), [], esa('#000000')) if False else None; V, F = tubo_(in_scena(PI_), .070); metti('testa', V, F, esa('#7a3f22'), 0, .25)
f = in_scena(PI_)[-1]; pr = [(a * .74, b * .74) for a, b in ((.05, -.10), (.24, -.06), (.37, .10), (.42, .36), (.44, .62), (.50, .68), (.47, .74), (.38, .70), (.34, .45), (.05, .30))]; V = np.array([f + (q[0] * math.cos(w), q[1], q[0] * math.sin(w)) for q in pr for w in np.linspace(0, 2 * math.pi, 17)]); metti('testa', V, [[j * 17 + i, (j + 1) * 17 + i, (j + 1) * 17 + i + 1, j * 17 + i + 1] for j in range(9) for i in range(16)], np.array([esa('#e8b04c') if 4 <= k // 17 <= 6 else esa('#8c4a28') for k in range(len(V))]), 0, .22); PIPA = f + (0, .58, 0)
# the wings: arms on the brim
ORLO = 13.36
for e, n in ((-1, 'wingL'), (1, 'wingR')):
    V, F, C = prendi(A, n, 1000); e = np.sign(V[:, 0].mean()); m = V[:, 1:].mean(0); w_, a_ = np.linalg.eigh(np.cov((V[:, 1:] - m).T)); t = np.array([0, *a_[:, 1]]); t *= -np.sign(t[2]); h = np.array([e, 0, 0.]); w = np.cross(h, t); a = V @ t; a -= a.min(); L = a.max(); ww = V @ w; ww -= np.median(ww); hh = (V @ h); hh -= np.percentile(hh, 30); k = .80 * K; sp = in_scena(np.array([[e * .058, .078, .030]]))[0]
    B = np.array([sp, sp + (e * .35, .10, .75), (sp[0] + e * .75, ORLO + .30, 1.55), (sp[0] + e * .85, ORLO + .20, 1.95), (sp[0] + e * .92, ORLO - .25, 2.14), (sp[0] + e * .98, ORLO - 1.2, 2.10), (sp[0] + e * 1.04, ORLO - 2.4, 2.06), (sp[0] + e * 1.10, ORLO - 4., 2.06)]); q = np.linspace(0, len(B) - 1, 120); G = np.stack([np.interp(q, range(len(B)), B[:, j]) for j in range(3)], 1)
    for _ in range(60): G[1:-1] = (G[:-2] + 2 * G[1:-1] + G[2:]) / 4
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=1))]; T_ = vN(np.gradient(G, axis=0)); X_ = np.array([1., 0, 0]) - T_ * T_[:, :1]; X_ = vN(X_); H_ = np.cross(T_, X_); H_ *= np.sign(H_[-1, 2]); mano = np.sign(np.linalg.det(np.stack([t, w, h]))); W_ = mano * np.cross(H_, T_); al = np.clip(a * k, 0, s[-1]); f = lambda M: np.stack([np.interp(al, s, M[:, j]) for j in range(3)], 1); apri = 1.05 + .45 * sm(.25, 1, a / L)
    metti('fermo', f(G) + f(W_) * (ww * k * apri)[:, None] + f(H_) * (hh * k * .8 + .06)[:, None], F, C); continue
    V, F, C = prendi(A, n, 800); e = np.sign(V[:, 0].mean()); sp = np.array([e * .064, .058, .016]); W = V - sp; an = math.radians(68) * e; W = np.stack([W[:, 0] * math.cos(an) - W[:, 1] * math.sin(an), W[:, 0] * math.sin(an) + W[:, 1] * math.cos(an), W[:, 2]], 1); W = gira_y(W, math.radians(-52 * e)); metti('fermo', in_scena(W * .92 + sp + (0, -.035, .02)), F, C)
# foam: heaps in the tub and over the brim; the foot out of it; a chick that floats
q_ = np.random.default_rng(8); base = np.array([0, 11.70, -.10]); BA = []
for i in range(58): w = q_.uniform(0, 2 * math.pi); k = q_.uniform(.25, 1.0); x, z = 3.35 * k * np.sign(math.cos(w)) * abs(math.cos(w)) ** .86, 1.38 * k * np.sign(math.sin(w)) * abs(math.sin(w)) ** .86; BA.append((np.array([x, 1.62 + q_.uniform(-.10, .28) * (1.2 - .5 * k), z]) + base, q_.uniform(.34, .62)))
for x, z, y, r in ((-3.05, 1.62, 1.66, .46), (-3.0, 1.82, 1.25, .36), (-3.04, 1.80, .86, .26), (1.55, 1.86, 1.66, .50), (1.78, 2.02, 1.22, .36), (1.70, 1.98, .80, .27), (1.74, 1.94, .46, .17), (.95, 1.80, 1.70, .42), (2.6, 1.62, 1.74, .44), (3.75, .55, 1.76, .46), (3.86, .5, 1.32, .32), (3.80, .52, .96, .20), (-3.75, -.2, 1.72, .46), (-3.86, -.15, 1.30, .30), (0.2, 1.60, 1.78, .46), (-.9, 1.52, 1.76, .42), (-1.75, 1.5, 1.74, .44), (2.2, 1.55, 1.9, .40)): BA.append((np.array([x, y, z]) + base, r))
for i, (w, r) in enumerate(((-.95, .36), (-.35, .30), (.25, .40), (.95, .33), (1.7, .42), (2.6, .36), (3.5, .40), (4.5, .38))): BA.append((in_scena(COLLO[None])[0] + np.array([math.sin(w) * .98, -.42 + .10 * math.sin(i * 2.4), math.cos(w) * 1.05]), r))
def schiuma(X, Y, Z):
    P = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1); D = np.full(len(P), .8)
    for c, r in BA: m = np.flatnonzero((np.abs(P - c) < r + .5).all(1)); D[m] = fus(D[m], np.linalg.norm(P[m] - c, axis=1) - r, .20)
    return (D + .05 * (fr(P, 1.9) - .5)).reshape(X.shape)
def leggera(P, F, tri): me = bpy.data.meshes.new('s'); me.from_pydata(P.tolist(), [], F.tolist()); o = bpy.data.objects.new('s', me); bpy.context.scene.collection.objects.link(o); d = o.modifiers.new('d', 'DECIMATE'); d.ratio = tri / (2 * len(F)); bpy.context.view_layer.update(); m = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); return np.array([v.co for v in m.vertices]), [list(p.vertices) for p in m.polygons]
V, F = leggera(*rete_(schiuma, (-4.6, 11.9, -2.4), (4.6, 15.0, 2.7), .085), 3200); metti('fermo', V, F, esa('#fbf8f4'), 10, .6)
# the foot: a scaly leg and four toes, two in front and two behind, spread with pleasure
PA = np.array([2.55, 13.42, .55]); Lp = [((0, -.5, 0), (.10, .95, .12), .27, .22)]; c = np.array([.10, .98, .12])
for d, l in (((-.55, .75, .55), .95), ((.40, .92, .40), 1.05), ((.78, .28, -.30), .80), ((-.62, .20, -.45), .74)): d = vN(np.array(d)); m = c + d * l * .55 + (0, .05, 0); Lp += [(c, m, .19, .155), (m, c + d * l + (0, -.03, 0), .155, .115)]
UN = [(np.array(b), np.array(b) + vN(np.array(b) - np.array(a)) * .24 + (0, -.05, .04), .085, .012) for a, b, *_ in Lp[2::2]]
def piede(X, Y, Z):
    D = None
    for a, b, r0, r1 in Lp: e = cap_(X, Y, Z, PA + a, PA + b, r0, r1); D = e if D is None else fus(D, e, .09)
    return D
def unghie_(X, Y, Z): return np.minimum.reduce([cap_(X, Y, Z, PA + a, PA + b, r0, r1) for a, b, r0, r1 in UN])
V, F = leggera(*rete_(piede, PA - (1.4, .8, 1.4), PA + (1.6, 2.4, 1.6), .06), 620); metti('fermo', V, F, esa('#e0a294') * (.90 + .16 * np.abs(np.sin(V[:, 1:2] * 17))), 48); V, F = leggera(*rete_(unghie_, PA - (1.6, .8, 1.6), PA + (1.8, 2.5, 1.8), .035), 200); metti('fermo', V, F, esa('#5a4640'), 40, .3)
for n, tri in (('petto.003', 420), ('head.002', 420), ('viso', 200), ('beak.002', 160), ('occhio.004', 90), ('occhio.005', 90), ('wingL.003', 160), ('wingR.003', 160)):
    try: V, F, C = prendi('calopsita_pullo', n, tri)
    except StopIteration: dice('missing', n); continue
    metti('fermo', gira_y(V * 2.25, math.radians(14)) + np.array([1.02, 13.08, .78]), F, C if 'occhio' not in n else esa('#140d0b'), 68 if 'occhio' not in n else 60, .8 if 'occhio' not in n else .08, 12.9)
# ================= shade: how much open sky every point sees, asked to all the shapes together; then the file =================
TV, TF, k = [], [], 0
for L in PZ.values():
    for V, F, *_ in L: TV.append(V); TF += [[i + k for i in f] for f in F]; k += len(V)
bv = BVHTree.FromPolygons([Vector(v) for v in np.concatenate(TV)], TF); q = np.random.default_rng(1).normal(size=(40, 3)); q = vN(q); RIS = {}; b6 = lambda a: base64.b64encode(a.tobytes()).decode(); giro = np.array([-1, 1, -1.])
for nome, L in PZ.items():
    VV, NN, CC, TT, RR, FF, k = [], [], [], [], [], [], 0
    for V, F, C, tipo, r in L:
        T = np.array([[f[0], f[i], f[i + 1]] for f in F for i in range(1, len(f) - 1)]); g = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); N = np.zeros_like(V); [np.add.at(N, T[:, i], g) for i in range(3)]; VV.append(V); NN.append(vN(N)); CC.append(np.clip(C, 0, 1)); TT.append(np.full(len(V), tipo)); RR.append(np.full(len(V), r)); FF.append(T + k); k += len(V)
    V, N, C, T, R_, F = [np.concatenate(x) for x in (VV, NN, CC, TT, RR, FF)]; u = np.unique(F); m = np.full(len(V), -1); m[u] = np.arange(len(u)); V, N, C, T, R_, F = V[u], N[u], C[u], T[u], R_[u], m[F]
    m = (T % 20 == 8) & (C.max(1) - C.min(1) > .12); C[m] = C[m] * .74 + .26 * np.array([1., .97, .88]) # (the game's film makes warm colours darker and stronger)
    ao = np.zeros(len(V))
    for i in range(len(V)):
        o = Vector(V[i] + N[i] * .03); s = w = 0
        for d in q:
            e = float(d @ N[i]); d = d if e > 0 else -d; e = abs(e); h = bv.ray_cast(o, Vector(d), 2.4); w += e; s += e * (1 if h[0] is None else min(1, h[3] / 2.4) ** .8)
        ao[i] = s / w if w > 1e-6 else .5 # (a pole with no direction of its own)
    fondo = COLLO if nome == 'testa' else np.zeros(3); perno = in_scena(COLLO[None])[0]; X = (V - (perno if nome == 'testa' else 0)) * giro; lo, hi = X.min(0), X.max(0); luce = np.clip(.10 + .55 * np.clip(-N[:, 1], 0, 1) + .25 * np.clip(N[:, 2], 0, 1), 0, 1) * np.clip(1.6 - (V[:, 1] - 10.4) / 3.2, .25, 1); RIS[nome] = dict(n=len(V), t=F.size, lo=lo.round(4).tolist(), hi=hi.round(4).tolist(), p=b6(np.round((X - lo) / (hi - lo) * 65535).astype(np.uint16)), N=b6(np.round(N * giro * 127).astype(np.int8)), i=b6(F.astype(np.uint16)), c=b6(np.round(C * 255).astype(np.uint8)), k=T.astype(int).tolist(), r=(R_ * 255).astype(int).tolist(), a=np.round(np.clip(ao, 0, 1) ** .8 * 255).astype(int).tolist(), l=np.round(luce * 255).astype(int).tolist(), luci=[]); dice(nome, len(V), 'points', len(F), 'triangles', 'shade', np.percentile(ao, [5, 50, 95]).round(2))
RIS['perno'] = (in_scena(COLLO[None])[0] * giro).round(3).tolist(); RIS['pipa'] = (PIPA * giro).round(3).tolist(); RIS['piede'] = ((PA + (0, .1, 0)) * giro).round(3).tolist(); RIS['pulcino'] = (np.array([1.02, 13.2, .78]) * giro).round(3).tolist(); json.dump(RIS, open(os.path.join(OUT, 'bagnante.json'), 'w'), separators=(',', ':')); dice('written', RIS['perno'], RIS['pipa'])
