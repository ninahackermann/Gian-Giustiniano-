# What stands along the streets of the city that folds (course 104): the lamp with three globes, the round tree, the little table with its parasol, the flower kiosk, the great golden
# frame of the mirror. Modelled here piece by piece, with their own shade worked out by rays, they wear the same sheet as the houses (art/facciate_pacco.py), so the whole city is
# drawn with two surfaces. Here are also the photographs they need: leaves, tufts, bunches of flowers, the ornament of the frame, the posters.
#   blender --background --python arredi.py -- <folder of the photographs> [samples] [only=foglie,forme]
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'facciate.py'), encoding='utf-8').read())
from mathutils.bvhtree import BVHTree; from mathutils import Vector
V3 = lambda *a: np.array(a, float)
h = visto; ORO, GHISA, CREMA = V3(.93, .60, .20), h('#274a44'), h('#ece2cc'); TELA = [h('#b8372f'), h('#f0e6d0')]

# ================= the photographs =================
def foglie_(w, hh, n, lung, g, dove, scala=1.): # many leaves, each a small folded blade: dove(g) -> place, the way it points, how light it is
    U_, W_ = np.meshgrid(np.linspace(0, 1, 5), [-1, 0, 1]); base = np.stack([U_.ravel(), W_.ravel()], 1); lar = np.sin(np.pi * np.clip(base[:, 0], 0, 1) ** .8) * .30; V, F, C = [], [], []; fq = griglia(4, 2)
    for i in range(n):
        p, d, su, k = dove(g); d = d / np.linalg.norm(d); b = np.cross(su, d); b /= max(1e-6, np.linalg.norm(b)); m = np.cross(d, b); l = lung * (.75 + .5 * g.random()); u = base[:, 0]; s = base[:, 1] * lar
        v = p + d * (u * l)[:, None] + b * (s * l)[:, None] + m * ((np.abs(s) * .55 - .25 * u * u) * l)[:, None]; F.append(fq + len(V) * 15); V.append(v); c = np.repeat(k[None], 15, 0) * (1 - .16 * (base[:, 1] == 0))[:, None]; C.append(c)
    V, C = np.concatenate(V), np.concatenate(C); return Pz([Patch(V, np.concatenate(F), np.zeros((len(V), 2)), 'm', np.clip(C, 0, 1), np.zeros((len(V), 2)))])
VE = [h('#4f7f34'), h('#74a546'), h('#9cc25c'), h('#c2d67a')]
def verde(t): t = np.clip(t, 0, .999) * 3; i = int(t); return VE[i] * (1 - t + i) + VE[i + 1] * (t - i)
def foglie(): # the skin of a round crown: 4 x 4 m of leaves in clumps
    g = np.random.default_rng(3); K = np.stack([g.random(26) * 4.6 - .3, g.random(26) * 4.6 - .3], 1)
    def dove(g): p = np.array([g.random() * 4.5 - .25, g.random() * 4.5 - .25]); q = np.sqrt(((K - p) ** 2).sum(1)); a = np.sort(q); z = .42 * math.sqrt(max(0, 1 - (a[0] / .72) ** 2)) - .2 * g.random() ** 2; c = K[q.argmin()]; d = np.array([*(p - c) * .8, 0]) + np.array([g.normal() * .4, -.25 + g.normal() * .4, .30 + .25 * g.random()]); return V3(p[0], p[1], z), d, V3(g.normal() * .4, g.normal() * .4 + .3, 1), verde(.10 + 1.5 * max(0, z) + .22 * g.random())
    return piano((-.3, -.3, -.25), (4.6, 0, 0), (0, 4.6, 0), 'm', VE[0] * .5) + foglie_(4, 4, 4600, .30, g, dove), 4, 4
def ciuffo(): # a tuft, for the edge of the crowns
    g = np.random.default_rng(9)
    def dove(g): a = g.random() * 2 * PI; r = .52 * g.random() ** .6; z = .25 * (1 - r / .55); return V3(.8 + r * math.cos(a), .8 + r * math.sin(a), z), V3(math.cos(a) + g.normal() * .5, math.sin(a) + g.normal() * .5, .25), V3(g.normal() * .4, g.normal() * .4, 1), verde(.25 + .6 * g.random())
    return foglie_(1.6, 1.6, 120, .34, g, dove), 1.6, 1.6
def mazzo(): # a bunch of flowers
    g = np.random.default_rng(12)
    def dove(g): a = g.random() * 2 * PI; r = .36 * g.random() ** .5; return V3(.6 + 1.2 * r * math.cos(a), .46 + .9 * r * math.sin(a), 0), V3(math.cos(a), math.sin(a), .2), V3(g.normal() * .3, g.normal() * .3, 1), verde(.1 + .5 * g.random())
    R = foglie_(1.2, .9, 70, .26, g, dove); cs = [h(c) for c in ('#e0567a', '#f4f0e6', '#f0c33c', '#d8392f', '#b05ab0', '#f2a0b4')]
    for i in range(46): a = g.random() * 2 * PI; r = .36 * math.sqrt((i + .5) / 46); c = cs[g.integers(6)]; p = (.6 + 1.25 * r * math.cos(a), .50 + .95 * r * math.sin(a), .14 + .18 * (1 - r / .36)); k = .055 + .025 * g.random(); R += Pz(q for j in range(5) for q in sfera(k * .62, 6, 4, 'm', c * (.9 + .1 * g.random()), .5).t(RX(PI / 2)).t(T(p[0] + k * .7 * math.cos(j * 1.2566), p[1] + k * .7 * math.sin(j * 1.2566), p[2]))) + sfera(k * .42, 6, 4, 'm', h('#f0c33c') if (c[0] + c[1]) < 1.5 or c[2] > .5 else h('#7a4a20')).t(T(p[0], p[1], p[2] + .03))
    return R, 1.2, .9
def fregio(): # 4 m of the golden frame: scrolls, leaves and roses, between two strings of beads; 1.7 m high
    R = piano((-.1, -.1, 0), (4.2, 0, 0), (0, 1.9, 0), 'm', ORO * .86); foglia = lambda x, y, a, l, w=.16: Pz([Patch(*(lambda P: (P.reshape(-1, 3), griglia(8, 4), np.zeros((45, 2))))(np.array([[(x + math.cos(a) * u * l - math.sin(a) * v * w * math.sin(PI * min(1, u ** .7)) * (1 + .18 * math.cos(u * 26)), y + math.sin(a) * u * l + math.cos(a) * v * w * math.sin(PI * min(1, u ** .7)) * (1 + .18 * math.cos(u * 26)), .06 + .16 * math.sin(PI * u) * (1 - v * v * .5) - .05 * (abs(v) < .1)) for u in np.linspace(0, 1, 9)] for v in np.linspace(-1, 1, 5)])), 'm', ORO, np.zeros((45, 2)))])
    for j in range(2):
        for s in (1, -1):
            x0 = j * 2 + 1 - s * .5; t = np.linspace(0, 1, 40); al = PI * (.5 if s > 0 else 1.5) + t * 7.4 * s; rr = .46 * (1 - t) ** .8 + .07; R += tubo(np.stack([x0 + rr * np.cos(al), .85 + s * .02 + rr * np.sin(al), .10 + .10 * t], 1), .075 * (1 - .5 * t), 8, 'm', ORO, False)
            for a, l in ((.7, .5), (2.3, .46), (3.9, .5), (5.4, .42)): R += foglia(x0 + .44 * math.cos(a * s), .85 + .44 * math.sin(a * s), a * s + .6 * s, l, .13)
        for x in (j * 2, j * 2 + 2):
            for a in np.arange(10) * PI / 5: R += foglia(x + .05 * math.cos(a), .85 + .05 * math.sin(a), a, .36 if int(round(a * 5 / PI)) % 2 else .46, .12)
            R += sfera(.13, 12, 8, 'm', ORO * 1.05, .8).t(T(x, .85, .18))
    for y in (.13, 1.57):
        for i in range(21): R += sfera(.085, 10, 7, 'm', ORO).t(T(i * .2, y, .05))
    return R, 4, 1.7
def manifesti(): # three posters of our own: the sun and a cockatiel, the moon and a cockatiel, a concert
    R = Pz(); Z = [0.]
    def macchia(P, c): Z[0] += .004; P = np.asarray(P, float); return poligono(np.column_stack([P, np.full(len(P), Z[0])]), 'm', c)
    for i, (fo, sole, uc, cr) in enumerate((('#2c5f78', '#f2b544', '#f4ead2', '#f2b544'), ('#b8452f', '#f6e3b8', '#2a3c4e', '#f2b544'), ('#e9d6a8', '#c8503a', '#3c3a4a', '#d99a2b'))):
        x = i * 1.1; R += piano((x, 0, 0), (1.1, 0, 0), (0, 1.5, 0), 'm', h('#f3ead4')) + piano((x + .05, .05, .002), (1, 0, 0), (0, 1.4, 0), 'm', h(fo)); t = np.linspace(0, 2 * PI, 28, endpoint=False); R += macchia(np.stack([x + .55 + .34 * np.cos(t), .98 + .34 * np.sin(t)], 1), h(sole)); s = 1 if i % 2 else -1; X = lambda a, b: (x + .55 + s * a, .45 + b)
        corpo = [(-.34, -.30), (-.16, -.14), (.02, -.10), (.16, .02), (.22, .20), (.20, .36), (.10, .44), (-.02, .42), (-.10, .30), (-.16, .10), (-.26, -.08)]; R += macchia([X(*p) for p in (corpo if s > 0 else corpo[::-1])], h(uc))
        for a in (0, .25, .5): R += macchia([X(.06 - .1 * a, .42), X(.13 - .1 * a, .42), X(-.06 - .34 * a, .70 - .16 * a)][::s], h(cr))
        R += macchia(np.stack([x + .55 + s * .13 + .045 * np.cos(t), .45 + .31 + .045 * np.sin(t)], 1), h('#e8743a')); R += macchia([X(.20, .34), X(.27, .28), X(.20, .24)][::s], h('#d8d0c0'))
        for y, w in ((.16, .7), (.26, .5)): R += piano((x + .55 - w / 2, y - .02, .09), (w, 0, 0), (0, .045, 0), 'm', h('#f3ead4'))
    return R, 3.3, 1.5
tinta_ = lambda luce=0.: (lambda: (piano((-.1, -.1, 0), (1.2, 0, 0), (0, 1.2, 0), 'm', (.97, .97, .97)).luce(luce), 1, 1))
TOPPE = dict(bianco=tinta_(), globo=tinta_(1.), foglie=foglie, ciuffo=ciuffo, mazzo=mazzo, fregio=fregio, manifesti=manifesti)

# ================= the shapes =================
DIR = np.array([(lambda z, a: (math.sqrt(1 - z * z) * math.cos(a), math.sqrt(1 - z * z) * math.sin(a), z))(math.sqrt((i + .5) / 64), i * 2.39996) for i in range(64)])
MIS = dict(bianco=(1, 1), globo=(1, 1)); FERRO_ = ('ciuffo', 'mazzo'); CON_N = ('globo', 'foglie', 'fregio')
def forma(pz, suolo=.55, lontano=2.2): # one shape: points, normals, place on the sheet, colour x shade; the pieces with holes come last
    P, N, UV, C, K, I, J, O = [], [], [], [], [], [], [], []; k = 0; tv, tf = [], []
    for q in pz:
        f = q.f; f = np.hstack([f, f[:, -1:]]) if f.shape[1] == 3 else f; A = np.concatenate([f[:, [0, 1, 2]], f[:, [0, 2, 3]]]); ar = np.linalg.norm(np.cross(q.v[A[:, 1]] - q.v[A[:, 0]], q.v[A[:, 2]] - q.v[A[:, 0]]), axis=1); A = A[ar > 1e-7]
        if q.n is None: _, w = np.unique(np.round(q.v, 4), axis=0, return_inverse=True); w = w.ravel(); n = np.zeros((w.max() + 1, 3)); e = np.cross(q.v[A[:, 1]] - q.v[A[:, 0]], q.v[A[:, 2]] - q.v[A[:, 0]]); [np.add.at(n, w[A[:, j]], e) for j in range(3)]; n = n[w]
        else: n = np.asarray(q.n, float)
        n = n / np.maximum(1e-9, np.linalg.norm(n, axis=1, keepdims=True)); m = 'bianco' if q.mat == 'm' else q.mat; uv = np.full((len(q.v), 2), .5) if m in ('bianco', 'globo') else q.uv; P.append(q.v); N.append(n); UV.append(uv); C.append(q.c); K += [m] * len(q.v); (J if m in FERRO_ else O if q.nodo == 'oro' else I).append(A + k)
        if m not in FERRO_: tv.append(q.v); tf.append(A + sum(len(x) for x in tv[:-1]))
        k += len(q.v)
    P, N, UV, C = (np.concatenate(x) for x in (P, N, UV, C)); tv, tf = np.concatenate(tv), np.concatenate(tf); b = BVHTree.FromPolygons(tv.tolist(), tf.tolist()); _, pr, inv = np.unique(np.round(np.hstack([P, N]), 3), axis=0, return_index=True, return_inverse=True); ao = np.ones(len(pr))
    for i, j in enumerate(pr):
        n = N[j]; a = np.array([0, 1, 0.]) if abs(n[1]) < .9 else np.array([1., 0, 0]); x = np.cross(a, n); x /= np.linalg.norm(x); R = DIR @ np.stack([x, np.cross(n, x), n]); o = Vector(P[j] + n * .012); s = 0.
        for d in R:
            t = b.ray_cast(o, Vector(d), lontano)[3]
            if t is not None: s += 1 - t / lontano * .6
            elif suolo and d[1] < -.02 and -P[j][1] / d[1] < lontano: s += suolo * (1 - (-P[j][1] / d[1]) / lontano)
        ao[i] = 1 - s / len(R)
    ao = np.clip(.12 + .88 * ao[inv.ravel()], .2, 1); return dict(P=P, N=N, UV=UV, C=np.clip(C * ao[:, None], 0, 1), K=np.array(K), I=np.concatenate(I) if I else np.zeros((0, 3), int), J=np.concatenate(J) if J else np.zeros((0, 3), int), O=np.concatenate(O) if O else np.zeros((0, 3), int))
def carta(p, nrm, su, w, hh, mat, W, H_, c=(1, 1, 1), nor=None): # a card with a hole-y picture W x H_ metres on it
    nrm = nrm / np.linalg.norm(nrm); x = np.cross(su, nrm); x /= np.linalg.norm(x); y = np.cross(nrm, x); P = np.array([[p - x * w / 2 - y * hh / 2, p + x * w / 2 - y * hh / 2], [p - x * w / 2 + y * hh / 2, p + x * w / 2 + y * hh / 2]]); q = pelle(P, mat, c, uv=[(.02, .02), (W - .02, .02), (.02, H_ - .02), (W - .02, H_ - .02)]); q[0].n = np.repeat((nrm if nor is None else nor)[None], 4, 0); return q
def lampione(l=False):
    if l == 2: R = tornio([(.34, 0), (.11, 1.1), (.08, 5.6)], 3, 'm', GHISA) + tubo([(-1.05, 5.0, 0), (-.45, 4.45, 0), (.45, 4.45, 0), (1.05, 5.0, 0)], .07, 3, 'm', GHISA, False); return R + Pz(q for x, y, r in ((-1.05, 5.54, .36), (0, 6.16, .42), (1.05, 5.54, .36)) for q in sfera(r, 4, 2, 'globo', (1, .97, .90)).t(T(x, y, 0))) # very far away
    n = 5 if l else 9; R = tornio([(.44, 0), (.44, .14), (.36, .22), (.33, .62), (.38, .70), (.26, .80), (.17, 1.02), (.12, 1.15)] if not l else [(.42, 0), (.33, .65), (.12, 1.1)], 8 if not l else 4, 'm', GHISA)
    R += tornio([(.115, 1.1), (.095, 3.7)], n - 1, 'm', GHISA) + tornio([(.095, 3.68), (.20, 3.80), (.21, 3.95), (.10, 4.12), (.075, 5.55)] if not l else [(.095, 3.68), (.07, 5.6)], n - 1, 'm', GHISA)
    if not l: R += tornio([(.13, 2.05), (.17, 2.10), (.17, 2.18), (.12, 2.24)], 8, 'm', ORO) + tornio([(.20, 3.96), (.24, 4.02), (.18, 4.10)], 8, 'm', ORO)
    for s in (-1, 1):
        a = [(0, 4.55), (.34, 4.32), (.78, 4.38), (1.04, 4.72), (1.05, 5.08)]; R += tubo([(s * x, y, 0) for x, y in a], [.055, .05, .05, .045, .04], 5 if not l else 3, 'm', GHISA, False)
        if not l: t = np.linspace(0, 4.6, 8); R += tubo([(s * (.50 - (.22 - .035 * b) * math.cos(b)), 4.72 + (.22 - .035 * b) * math.sin(b), 0) for b in t], .028, 4, 'm', GHISA, False) + tornio([(.05, 5.02), (.16, 5.08), (.19, 5.20), (.13, 5.25)], 8, 'm', ORO).t(T(s * 1.05, 0, 0)) + tornio([(.15, 5.84), (.10, 5.92), (.04, 5.98), (.05, 6.08), (0, 6.16)], 6, 'm', ORO).t(T(s * 1.05, 0, 0))
        R += sfera(.34, 9 if not l else 6, 6 if not l else 4, 'globo', (1, .97, .90)).t(T(s * 1.05, 5.54, 0))
    if not l: R += tornio([(.06, 5.5), (.19, 5.60), (.22, 5.74), (.15, 5.80)], 8, 'm', ORO) + tornio([(.17, 6.50), (.11, 6.60), (.05, 6.68), (.06, 6.80), (0, 6.95)], 6, 'm', ORO)
    return R + sfera(.40, 9 if not l else 6, 6 if not l else 4, 'globo', (1, .97, .90)).t(T(0, 6.16, 0))
def chioma(c, R0, nu, nv, sy, g, lobi=20, amp=.24, tu=4, tv=2): # a round crown in clumps, dressed with leaves
    i = np.arange(lobi) + .5; z = 1 - 2 * i / lobi; a = i * 2.39996; L = np.stack([np.sqrt(1 - z * z) * np.cos(a), z, np.sqrt(1 - z * z) * np.sin(a)], 1) + g.normal(size=(lobi, 3)) * .12; L /= np.linalg.norm(L, axis=1, keepdims=True); lo, la = np.meshgrid(np.linspace(0, 2 * PI, nu + 1), np.linspace(-PI / 2, PI / 2, nv + 1)); D = np.stack([np.cos(la) * np.sin(lo), np.sin(la), np.cos(la) * np.cos(lo)], 2); D[:, -1] = D[:, 0]; d2 = ((D[:, :, None] - L[None, None]) ** 2).sum(3); r = R0 * (1 - amp + amp * np.exp(-d2 / .16).max(2) * 1.25); P = D * r[..., None] * [1, sy, 1]
    du = np.roll(P[:, :-1], -1, 1) - np.roll(P[:, :-1], 1, 1); du = np.concatenate([du, du[:, :1]], 1); dv = np.gradient(P, axis=0); N = np.cross(du, dv); N /= np.maximum(1e-9, np.linalg.norm(N, axis=2, keepdims=True)); N[0], N[-1] = [0, -1, 0], [0, 1, 0]; N = N * .6 + D * .4; R = Pz(); a_, b_ = nu // tu, nv // tv
    for i in range(tu):
        for j in range(tv):
            s = (slice(j * b_, j * b_ + b_ + 1), slice(i * a_, i * a_ + a_ + 1)); u, v = np.meshgrid(np.linspace(.03, 3.97, a_ + 1), np.linspace(.03, 3.97, b_ + 1)); u = 4 - u if i % 2 else u; v = 4 - v if j % 2 else v; q = pelle(P[s] + c, 'foglie', (1, 1, 1), uv=np.stack([u.ravel(), v.ravel()], 1)); q[0].n = N[s].reshape(-1, 3); q[0].c = np.repeat((.62 + .38 * sm(-.9, .6, D[s][..., 1]))[..., None], 3, 2).reshape(-1, 3); R += q
    return R, D, P
def albero(l=False): # from near, from half way (still round, with leaves along its edge), from very far
    g = np.random.default_rng(4); LE = h('#7d6449'); R = tubo([(0, 0, 0), (.03, 1.2, .02), (-.04, 2.5, -.03), (.02, 4.2, 0)], [.24, .17, .15, .12], 7 if not l else 4, 'm', LE, False) if l != 2 else tubo([(0, 0, 0), (.02, 4.2, 0)], [.22, .14], 3, 'm', LE, False); c = V3(0, 5.95, 0); Q, D, P = chioma(c, 2.75, *{False: (16, 12), True: (12, 8), 2: (8, 4)}[l], .98, g); R += Q; nc = {False: 34, True: 14, 2: 0}[l]
    if nc:
        if not l: R += tornio([(1.02, 0), (1.02, .07), (.30, .05)], 12, 'm', GHISA * 1.2)
        i = np.arange(nc) + .5; z = 1 - 1.8 * i / nc; a = i * 2.39996 + .4
        for zz, aa in zip(z, a): d = V3(math.sqrt(max(0, 1 - zz * zz)) * math.cos(aa), zz, math.sqrt(max(0, 1 - zz * zz)) * math.sin(aa)); d = d / np.linalg.norm(d); t = d + g.normal(size=3) * .55; R += carta(c + d * 2.66, np.cross(d, V3(g.normal(), g.normal(), g.normal())) + d * .25, d + g.normal(size=3) * .2, 1.9, 1.9, 'ciuffo', 1.6, 1.6, np.full(3, .74 + .26 * (d[1] > -.2)), nor=d)
    return R
def sedia(c): # a chair of bent wood
    R = tornio([(0.005, .45), (.205, .45), (.22, .47), (.205, .50), (.005, .505)], 9, 'm', mx(c, h('#d8b070'), .7)); t = np.linspace(-1.25, 1.25, 7); arc = lambda y, k: [(math.sin(a) * .20 * k, y + .30 * math.cos(a) ** 1.0 * (1 if k == 1 else .6), -.19 - .05 * math.cos(a)) for a in t]; R += tubo([(-.19, .48, -.10), *arc(.60, 1), (.19, .48, -.10)], .018, 4, 'm', c, False) + tubo([(-.10, .48, -.17), (-.09, .72, -.22), (0, .80, -.235), (.09, .72, -.22), (.10, .48, -.17)], .014, 3, 'm', c, False)
    for x, z in ((-1, -1), (1, -1), (-1, 1), (1, 1)): R += tubo([(x * .19, 0, z * .19), (x * .14, .46, z * .14)], .016, 3, 'm', c, False)
    return R
def tavolino(l=False):
    R = Pz(); n = 12; rr, y0, y1 = 1.45, 2.28, 2.92 # the parasol: striped, with its valance
    for i in range(n): a, b = i * 2 * PI / n, (i + 1) * 2 * PI / n; A, B_ = V3(math.sin(a), 0, math.cos(a)), V3(math.sin(b), 0, math.cos(b)); q = [A * rr + V3(0, y0, 0), B_ * rr + V3(0, y0, 0), B_ * .7 + V3(0, y0 + .40, 0), A * .7 + V3(0, y0 + .40, 0)]; c = TELA[i % 2]; R += pelle([[q[0], q[1]], [q[3], q[2]], [V3(0, y1, 0) + A * .01, V3(0, y1, 0) + B_ * .01]], 'm', c) + pelle([[q[0] - V3(0, .20, 0), q[1] - V3(0, .20, 0)], [q[0], q[1]]], 'm', c * .92) + pelle([[q[1] * [.99, 1, .99], q[0] * [.99, 1, .99]], [V3(0, y1 - .05, 0) + B_ * .01, V3(0, y1 - .05, 0) + A * .01]], 'm', c * .62)
    R += tubo([(0, 0, 0), (0, 3.0, 0)], .026, 4, 'm', h('#9a7448'), False) + tornio([(0.005, .71), (.43, .71), (.45, .735), (.43, .76), (.005, .762)], 12 if not l else 6, 'm', CREMA)
    if not l: R += sfera(.05, 6, 4, 'm', ORO).t(T(0, 3.02, 0)) + tornio([(.28, 0), (.26, .05), (.06, .10), (.04, .71)], 8, 'm', GHISA) + tornio([(.03, .765), (.045, .84), (.042, .85), (.005, .80)], 7, 'm', CREMA).t(T(.20, 0, .10)) + tornio([(.03, .765), (.045, .84), (.042, .85), (.005, .80)], 7, 'm', CREMA).t(T(-.17, 0, -.14))
    for a in (.5, 3.5): R += (sedia(h('#8a3a30')).t(RY(PI)).t(T(0, 0, .78)).t(RY(a)) if not l else cubo(.4, .5, .4, 'm', h('#8a5a3a')).t(T(0, 0, .8)).t(RY(a)))
    return R
def chiosco(l=False):
    V_, n = h('#3f8f7a'), 8; da = PI / n; R = tornio([(1.66, 0), (1.66, .20), (1.56, .26)], n, 'm', h('#cfc6b4'), da=da) + tornio([(1.50, .24), (1.50, .95)], n, 'm', V_, da=da) + tornio([(1.47, .95), (1.47, 2.40)], n, 'm', h('#c9a878'), da=da); lato = 2 * 1.5 * math.sin(PI / n); ap = 1.5 * math.cos(PI / n)
    R += tornio([(1.50, 2.38), (1.62, 2.44), (1.66, 2.62), (1.86, 2.70), (1.88, 2.80), (1.66, 2.84)], n, 'm', V_ * 1.15, da=da) + tornio([(1.67, 2.60), (1.70, 2.63), (1.67, 2.66)], n, 'm', ORO, da=da); P = [(1.72, 2.82), (1.66, 3.06), (1.42, 3.34), (1.02, 3.60), (.62, 3.86), (.34, 4.16), (.20, 4.48)]
    for i in range(len(P) - 1): # the roof, like an onion, in scales
        k = 16 if not l else 8; t = np.linspace(0, 2 * PI, k + 1)
        for j in range(k): (a, ya), (b, yb) = P[i], P[i + 1]; u = (j % 8) * .9 + .2; q = pelle([[(a * math.sin(t[j]), ya, a * math.cos(t[j])), (a * math.sin(t[j + 1]), ya, a * math.cos(t[j + 1]))], [(b * math.sin(t[j]), yb, b * math.cos(t[j])), (b * math.sin(t[j + 1]), yb, b * math.cos(t[j + 1]))]], 'ardesia', (1, 1, 1), uv=[(u, .3 + .5 * i), (u + .7, .3 + .5 * i), (u, .8 + .5 * i), (u + .7, .8 + .5 * i)]); e = V3(yb - ya, a - b); nn = [V3(math.sin(x) * e[0], e[1], math.cos(x) * e[0]) for x in (t[j], t[j + 1])]; q[0].n = np.array([*nn, *nn]); R += q
    R += tornio([(.20, 4.44), (.30, 4.56), (.30, 4.66), (.10, 4.78), (.06, 5.10), (.12, 5.18), (.10, 5.30), (0, 5.42)], 8, 'm', ORO)
    for i in range(n):
        M = RY(i * 2 * PI / n); R += cubo(.12, 2.16, .12, 'm', V_ * 1.15).t(T(0, .24, 1.47)).t(RY((i + .5) * 2 * PI / n)) + (cubo(.17, .12, .17, 'm', ORO).t(T(0, 2.26, 1.47)).t(RY((i + .5) * 2 * PI / n)) if not l else Pz())
        if i in (2, 3, 4, 5, 6): j = (i * 2) % 3; R += pelle([[(-.50, 1.02, ap + .03), (.50, 1.02, ap + .03)], [(-.50, 2.30, ap + .03), (.50, 2.30, ap + .03)]], 'manifesti', (1, 1, 1), uv=[(j * 1.1 + .06, .06), (j * 1.1 + 1.04, .06), (j * 1.1 + .06, 1.44), (j * 1.1 + 1.04, 1.44)]).t(M)
        else: # the open sides: a shelf with flowers under a striped awning
            R += cubo(1.16, .07, .5, 'm', CREMA).t(T(0, .95, ap + .12)).t(M)
            for s in range(6): x = -.60 + .2 * s; c = TELA[s % 2] if i else [h('#3f8f7a'), TELA[1]][s % 2]; R += pelle([[(x, 2.05, ap + .95), (x + .2, 2.05, ap + .95)], [(x, 2.48, ap + .05), (x + .2, 2.48, ap + .05)]], 'm', c).t(M) + pelle([[(x, 1.90, ap + .95), (x + .2, 1.90, ap + .95)], [(x, 2.05, ap + .95), (x + .2, 2.05, ap + .95)]], 'm', c * .94).t(M) + pelle([[(x + .2, 2.03, ap + .94), (x, 2.03, ap + .94)], [(x + .2, 2.46, ap + .05), (x, 2.46, ap + .05)]], 'm', c * .6).t(M)
            if not l:
                for x, y, z, k in ((-.36, 1.28, .16, .62), (.02, 1.34, .05, .7), (.38, 1.28, .18, .62)): R += Pz(q for q in carta(V3(x, y, ap + z), V3(0, .25, 1), V3(0, 1, 0), k * 1.2, k, 'mazzo', 1.2, .9, nor=V3(0, .5, .86)).t(M)) + tornio([(.10, 1.02), (.14, 1.22)], 6, 'm', h('#8497a3')).t(T(x, 0, ap + z - .02)).t(M)
                for x, z in ((-.52, .62), (0, .74), (.52, .62)): R += tornio([(.13, 0), (.19, .36), (.20, .38), (.15, .36)], 8, 'm', h('#8497a3')).t(T(x, 0, ap + z)).t(M) + Pz(q for b in (0, 1.57) for q in carta(V3(0, .60, 0), V3(math.sin(b), .1, math.cos(b)), V3(0, 1, 0), .86, .64, 'mazzo', 1.2, .9, nor=V3(0, .6, .8)).t(T(x, 0, ap + z)).t(M))
    return R
def specchio(l=False): # the great frame: inside it is 18.8 m wide and 22 m high; 2.9 m of gold all round, on both faces
    r, alto, w = 9.4, 22., 2.9; y0 = alto - r; ns, na = (5, 16) if not l else (2, 10); via = [(-r, y) for y in np.linspace(0, y0, ns + 1)[:-1]] + [(-r * math.cos(a), y0 + r * math.sin(a)) for a in np.linspace(0, PI, na + 1)] + [(r, y) for y in np.linspace(y0, 0, ns + 1)[1:]]; fuori = [(-1., 0.)] * ns + [(-math.cos(a), math.sin(a)) for a in np.linspace(0, PI, na + 1)] + [(1., 0.)] * ns; via, fuori = np.array(via), np.array(fuori); le = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(via, axis=0), axis=1))]); R = Pz()
    G1 = [(0, 0), (0, .55), (.10, .74), (.28, .78), (.42, .66), (.52, .48), (.58, .44)]; G2 = [(2.28, .44), (2.34, .62), (2.46, .92), (2.64, 1.02), (2.80, .92), (2.90, .66), (2.90, 0)]; G1, G2 = (G1, G2) if not l else ([(0, 0), (0, .6), (.3, .78), (.58, .44)], [(2.28, .44), (2.6, 1.0), (2.9, .6), (2.9, 0)])
    for s in (1, -1):
        for G in (G1, G2): P = np.array([[(*(via[i] + fuori[i] * a), s * b) for i in range(len(via))] for a, b in G]); R += pelle(P if s > 0 else P[:, ::-1], 'm', ORO)
        if not l:
            for i in range(len(via) - 1): # the hollow band with its ornament: one length of the picture for every stretch of the way
                P = np.array([[(*(via[j] + fuori[j] * a), s * b) for j in (i, i + 1)] for a, b in ((.58, .44), (1.0, .34), (1.86, .34), (2.28, .44))]); k = 2 * (i % 2); u0, u1 = k + .02, k + 1.98; uv = [(u, v) for v in (.02, .44, 1.26, 1.68) for u in (u0, u1)]; R += pelle(P if s > 0 else P[:, ::-1], 'fregio', (1, 1, 1), uv=uv if s > 0 else [uv[q + 1 - 2 * (q % 2)] for q in range(8)])
        else: P = np.array([[(*(via[i] + fuori[i] * a), s * b) for i in range(len(via))] for a, b in ((.58, .44), (2.28, .44))]); R += pelle(P if s > 0 else P[:, ::-1], 'm', ORO * .8)
    R += pelle(np.array([[(*(via[i]), b) for i in range(len(via))] for b in (.02, -.02)]), 'm', ORO * .8)[:0]; MA = h('#e9e0cf')
    for s in (-1, 1): # the feet, in marble and gold
        x = s * (r + w / 2); R += cubo(4.1, 1.1, 3.2, 'm', MA, b=.10).t(T(x, 0, 0)) + cubo(3.6, .35, 2.7, 'm', ORO, b=.08).t(T(x, 1.1, 0)) + (cubo(3.3, 1.1, 2.4, 'm', MA, b=.08).t(T(x, 1.45, 0)) + cubo(3.7, .30, 2.7, 'm', ORO, b=.08).t(T(x, 2.55, 0)) if not l else Pz())
        if not l:
            for z in (-1, 1): # a scroll on each side, where the arch begins
                t = np.linspace(0, 5.6, 22); R += tubo([(s * (r + w + .15 + (1.15 - .17 * a) * math.sin(a) * .9), y0 - .6 + (1.15 - .17 * a) * math.cos(a), z * .25) for a in t], [.34 - .035 * a for a in t], 7, 'm', ORO)
    for q in R: q.nodo = None if abs(q.c[0, 2] / max(.01, q.c[0, 0]) - MA[2] / MA[0]) < .03 and q.mat == 'm' else 'oro' # the metal has a surface of its own
    return R + Pz(setattr(q, 'nodo', 'oro') or q for q in calopsita_d_oro(l)).t(RX(-1.05)).t(S(9.6, 9.6, 9.6)).t(T(0, alto + w + 3.4, .2)) + (tornio([(1.9, 0), (1.7, .5), (1.05, .9), (.9, 1.5), (1.2, 1.9), (.4, 2.1)], 14 if not l else 6, 'm', ORO).t(S(1, 1, .7)).t(T(0, alto + w - .25, 0)).nodo('oro'))
_C = {}
def calopsita_d_oro(l=False): # the realistic cockatiel of the nests, in flight, turned to gold: its front looks at +z
    if l in _C: return _C[l].copy() if 0 else Pz(p.copia() for p in _C[l])
    bpy.ops.wm.open_mainfile(filepath=VERE); bpy.context.view_layer.update(); D_ = bpy.context.evaluated_depsgraph_get(); coll = bpy.data.collections['calopsita_volo']; inv = next(o for o in coll.objects if o.type == 'EMPTY').matrix_world.inverted(); V, F = [], []; k = 0
    for o in coll.objects:
        if o.type != 'MESH': continue
        e = o.evaluated_get(D_); me = e.to_mesh(); me.calc_loop_triangles(); M = inv @ o.matrix_world; v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3) @ np.array(M)[:3, :3].T + np.array(M)[:3, 3]; t = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('vertices', t); V.append(v); F.append(t.reshape(-1, 3) + k); k += len(v); e.to_mesh_clear()
    V, F = np.concatenate(V), np.concatenate(F); me = bpy.data.meshes.new('oro'); me.from_pydata(V.tolist(), [], F.tolist()); o = bpy.data.objects.new('oro', me); bpy.context.scene.collection.objects.link(o)
    w_ = o.modifiers.new('s', 'SOLIDIFY'); w_.thickness = .016; w_.offset = 0; m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = .0050; f_ = o.modifiers.new('f', 'SMOOTH'); f_.factor = .5; f_.iterations = 5; d = o.modifiers.new('d', 'DECIMATE'); d.ratio = 1; bpy.context.view_layer.update(); n = len(o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.polygons); d.ratio = (380 if l else 1900) / (2 * n); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); q = e.to_mesh(); q.calc_loop_triangles(); v = np.empty(len(q.vertices) * 3); q.vertices.foreach_get('co', v); v = v.reshape(-1, 3) @ CB; t = np.empty(len(q.loop_triangles) * 3, int); q.loop_triangles.foreach_get('vertices', t); t = t.reshape(-1, 3); dice('golden cockatiel', len(t), 'triangles, from', n, v.min(0).round(2), v.max(0).round(2))
    _C[l] = Pz([Patch(v, t, np.zeros((len(v), 2)), 'm', ORO, np.zeros((len(v), 2)))]) + Pz(q for a in (-.62, -.31, 0, .31, .62) for q in tubo([(0, .050, .205), (.075 * a, .066, .285), (.19 * a, .058, .400 - .05 * abs(a))], [.012, .013, .003], 4 if l else 6, 'm', ORO)); return Pz(p.copia() for p in _C[l])
VERE = 'C:/Users/luces/Documents/Pulli Island - Blender/blend/calopsite/calopsite_vere.blend'
FORME = dict(lampione=lampione, albero=albero, tavolino=tavolino, chiosco=chiosco, specchio=specchio)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'canale.py'), encoding='utf-8').read()); FORME.update(CANALE)
if 'libreria' not in ARG:
    lavora({}, TOPPE, dict(bianco=16, globo=16, foglie=40, ciuffo=72, mazzo=84, fregio=52, manifesti=64), 'spec_arredi')
    if not SOLO or 'forme' in SOLO:
        X = {}; Q_ = os.environ.get('QUALI', '').split(',') if os.environ.get('QUALI') else None # QUALI=battello,statua: only these, the others stay as they were
        if Q_ and os.path.exists(os.environ.get('PRIMA', '')): X = dict(np.load(os.environ['PRIMA'], allow_pickle=True))
        for n, f in FORME.items():
            if Q_ and n not in Q_: continue
            for l in (False, True, 2) if n in ('albero', 'lampione') else (False, True): # _l: for far, _s: for very far
                q = forma(f(l)); k = n + {False: '', True: '_l', 2: '_s'}[l]; X.update({f'{k}.{a}': b for a, b in q.items()}); dice(k, len(q['I']) + len(q['J']) + len(q['O']), 'triangles', len(q['P']), 'points', q['P'].min(0).round(2), q['P'].max(0).round(2))
        np.savez(os.path.join(OUT, 'forme_arredi.npz'), **X)
