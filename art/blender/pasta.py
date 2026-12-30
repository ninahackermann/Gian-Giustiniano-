"""Visita Roma: la pasta. Rigatoni grandi come gallerie, ravioli su cui rimbalzare, gnocchi che rotolano, birilli di penne, fusilli che girano, farfalle che volano,
il mattarello, il pentolone di Nonna Calopsita, la Carbonara Gigante sul tavolo con la tovaglia a quadri e il nido di tagliatelle dell'arrivo.
Usa gli attrezzi di origini.py e la calopsita di terrazza_jazz.py. blender --background --python pasta.py -- cartella [subito]   (poi modelli.py)"""
import sys, os
W = sys.argv[sys.argv.index('--') + 1]; T0_ = open(W + '/origini.py', encoding='utf-8').read(); exec(T0_[:T0_.index("# ================= I MICROBI")])
T2_ = open(W + '/terrazza_jazz.py', encoding='utf-8').read(); exec(T2_[T2_.index("piuma, chiaro, giallo"):T2_.index("def lei(")])
import bmesh; pi = math.pi; NR = np.random.default_rng(11)
def nuova(n, tri=99999): global CO; CO = bpy.data.collections.new('modello_pasta_' + n if n != 'carbonara' else 'modello_roma_carbonara'); CO['triangoli'] = tri; sc.collection.children.link(CO); TUTTE.append(CO)
lin = lambda h: np.array([((c / 12.92) if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))])
S01 = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def rum(P, f=1.0, seme=0): # rumore morbido fra -1 e 1, per tanti punti insieme
    Q = np.asarray(P, float) * f + 37.1 + seme * 17.3; I = np.floor(Q).astype(np.int64); F = Q - I; F = F * F * (3 - 2 * F); o = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1): h = (I[..., 0] + dx) * 374761393 + (I[..., 1] + dy) * 668265263 + (I[..., 2] + dz) * 2147483647; h = (h ^ (h >> 13)) * 1274126177; h = h ^ (h >> 16); o = o + ((h & 0xffff) / 32767.5 - 1) * (F[..., 0] if dx else 1 - F[..., 0]) * (F[..., 1] if dy else 1 - F[..., 1]) * (F[..., 2] if dz else 1 - F[..., 2])
    return o
mesc = lambda a, b, t: np.asarray(a) * (1 - np.asarray(t)[..., None]) + np.asarray(b) * np.asarray(t)[..., None]
def tinto(n, tinta, r, coat=0, em=0): k = pitt(n, r, coat, em); k['tinta'] = tinta; return k
pasta, sugo, tuorlo, cibo, farina_ = tinto('pasta', 'pasta', .5), tinto('sugo', 'sugo', .18, .8), tinto('tuorlo', 'sugo', .1, 1), tinto('cibo', 'cibo', .4, .5), tinto('farina', 'pasta', .9)
metallo, cera, stoffa, legnoc, brace = tinto('metallo', 'metallo', .22), tinto('ceramica', 'ceramica', .12, 1), tinto('stoffa', 'stoffa', .85), tinto('legnoc', 'legno', .62), pitt('brace', .6, 0, 3)
OCRA, CHIARA, AMBRA, PALLIDA, UOVO = lin('#e2bd78'), lin('#f7e5b8'), lin('#bd8c4c'), lin('#faeccb'), lin('#eccb80')
def maglia(P, F, C, m, chiusa=True):
    me = bpy.data.meshes.new('m'); me.from_pydata([tuple(p) for p in np.asarray(P, float)], [], [tuple(int(i) for i in f) for f in F]); me.update()
    if chiusa: b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free()
    a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); C = np.clip(np.broadcast_to(C, (len(me.vertices), 3)), 0, 1); a.data.foreach_set('color', np.concatenate([C, np.ones((len(C), 1))], 1).ravel()); return ogg(me, m)
def rete(P, cu=False, cv=False): # le facce di una griglia nu x nv
    nu, nv = P.shape[:2]; i, j = np.meshgrid(np.arange(nu if cu else nu - 1), np.arange(nv if cv else nv - 1), indexing='ij'); a = i * nv + j; b = ((i + 1) % nu) * nv + j; c = ((i + 1) % nu) * nv + (j + 1) % nv; d = i * nv + (j + 1) % nv; return np.stack([a, b, c, d], -1).reshape(-1, 4)
def norm(P): a = np.gradient(P, axis=0); b = np.gradient(P, axis=1); n = np.cross(a, b); return n / np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)
def foglio(P, sp, C, m, C2=None): # un foglio di sfoglia con il suo spessore
    N = norm(P); nu, nv = P.shape[:2]; k = nu * nv; T = np.asarray(sp); T = T[..., None] if T.ndim else T; A, B = P + N * T / 2, P - N * T / 2; F = rete(P); G = F[:, ::-1] + k; r = [i * nv for i in range(nu)] + [(nu - 1) * nv + j for j in range(1, nv)] + [i * nv + nv - 1 for i in range(nu - 2, -1, -1)] + [j for j in range(nv - 2, 0, -1)]
    bordo = [(r[i], r[(i + 1) % len(r)], r[(i + 1) % len(r)] + k, r[i] + k) for i in range(len(r))]; return maglia(np.concatenate([A.reshape(-1, 3), B.reshape(-1, 3)]), [*F, *G, *bordo], np.concatenate([C.reshape(-1, 3), (C if C2 is None else C2).reshape(-1, 3)]), m)
def fili(L, C, m, seg=5, largo=1, alto=1): # tanti fili in una maglia sola: L = [(punti, raggio)], C(indice, t, p) -> colore
    VV = []; FF = []; CC = []; o = 0; an = np.arange(seg) / seg * 2 * pi
    for q, (P, r) in enumerate(L):
        P = np.asarray([tuple(p) for p in P], float); n = len(P); T = np.gradient(P, axis=0); T /= np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-9); a = np.cross(T[0], (0, 0, 1.)); a = np.cross(T[0], (1., 0, 0)) if np.linalg.norm(a) < .1 else a; a /= np.linalg.norm(a); R_ = np.broadcast_to(r, n)
        for i in range(n): a = a - T[i] * a.dot(T[i]); a /= max(np.linalg.norm(a), 1e-9); b = np.cross(T[i], a); VV.append(P[i] + R_[i] * (largo * np.cos(an)[:, None] * a + alto * np.sin(an)[:, None] * b)); CC.append(np.broadcast_to(C(q, i / (n - 1), P[i]), (seg, 3)))
        for i in range(n - 1): FF += [(o + i * seg + k, o + i * seg + (k + 1) % seg, o + (i + 1) * seg + (k + 1) % seg, o + (i + 1) * seg + k) for k in range(seg)]
        FF += [tuple(o + k for k in range(seg))[::-1], tuple(o + (n - 1) * seg + k for k in range(seg))]; o += n * seg
    return maglia(np.concatenate(VV), FF, np.concatenate(CC), m, False)
def pietra_(p, s, giro_, C, m, e=.35, nu=9, nv=14, f=.06): # un dado morbido: cubetti di guanciale, scaglie di pecorino. C(q) -> colore nelle sue misure, da -1 a 1
    u, v = np.meshgrid(np.linspace(-pi / 2, pi / 2, nu), np.arange(nv) / nv * 2 * pi, indexing='ij'); g = lambda x: np.sign(x) * np.abs(x) ** e; Q = np.stack([g(np.cos(u)) * g(np.cos(v)), g(np.cos(u)) * g(np.sin(v)), g(np.sin(u))], -1); P = Q * np.array(s) * (1 + f * rum(Q, 1.7, int(p[0] * 7) % 50)[..., None])
    M = np.array(Matrix.Rotation(giro_[2], 3, 'Z') @ Matrix.Rotation(giro_[1], 3, 'Y') @ Matrix.Rotation(giro_[0], 3, 'X')); return maglia(P.reshape(-1, 3) @ M.T + np.array(p), rete(P, False, True), C(Q.reshape(-1, 3)), m)
def guanc(q): t = np.sin(q[:, 2] * 3.4 + .8 * np.sin(q[:, 0] * 2)) * .5 + .5; c = mesc(lin('#8e2f1c'), lin('#f0b088'), S01(.35, .62, t)); return mesc(c, lin('#5a1c0e'), .55 * S01(.75, 1.0, np.abs(q[:, 0])))
def pecor(q): return mesc(lin('#fff3cf'), lin('#f0dca0'), .5 + .5 * np.sin(q[:, 0] * 5))
def tornio(R_, m, C, x=0, y=0, n=48): # R_ = [(raggio, quota)], C(r, z, angolo)
    a = np.arange(n) / n * 2 * pi; r = np.array([q[0] for q in R_], float); z = np.array([q[1] for q in R_], float); P = np.stack([x + r[:, None] * np.cos(a), y + r[:, None] * np.sin(a), np.broadcast_to(z[:, None], (len(r), n))], -1); c = np.array([[C(r[i], z[i], b) for b in a] for i in range(len(r))]); return maglia(P.reshape(-1, 3), rete(P, False, True), c.reshape(-1, 3), m)
def ombre(dist=2.0, forza=.8, tono=(.62, .36, .16)): # l'ombra fra un pezzo e l'altro, calda perche' la pasta lascia passare un po' di luce
    if 'senza' in sys.argv: return
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 40; sc.render.threads_mode = 'FIXED'; sc.render.threads = 8; w = sc.world or bpy.data.worlds.new('w'); sc.world = w; w.light_settings.distance = dist; sc.render.bake.target = 'VERTEX_COLORS'
    for c in TUTTE: c.hide_render = c is not CO
    for o in [o for o in CO.objects if o.type == 'MESH' and 'Col' in o.data.color_attributes]:
        a = o.data.color_attributes.new('AO', 'FLOAT_COLOR', 'POINT'); o.data.color_attributes.active_color = a; o.data.color_attributes.render_color_index = [x.name for x in o.data.color_attributes].index('AO'); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.bake(type='AO')
        n = len(o.data.vertices); b = np.empty(n * 4); o.data.color_attributes['AO'].data.foreach_get('color', b); s = 1 - (1 - np.clip(b.reshape(-1, 4)[:, 0] * 1.15, 0, 1)) * forza; q = np.empty(n * 4); d = o.data.color_attributes['Col']; d.data.foreach_get('color', q); q = q.reshape(-1, 4); q[:, :3] *= np.stack([s ** (.45 + t) for t in (0, .35, .7)], 1) if tono else s[:, None]; d.data.foreach_set('color', q.ravel()); o.data.color_attributes.remove(o.data.color_attributes['AO'])
    for c in TUTTE: c.hide_render = False
# ================= IL RIGATONE: una galleria di pasta lunga 76 metri, con il sugo che cola sull'ingresso (dal lato +Y, da dove arrivano i kart) =================
nuova('rigatone', 15000); ZC, RE, RI_, NR_, LU = 4.4, 17.1, 15.2, 56, 38.0
ys = np.array([-LU, -LU + .35, -LU + 1.2] + list(np.linspace(-LU + 5, LU - 5, 17)) + [LU - 1.2, LU - .35, LU]); th = np.radians(np.linspace(-22, 202, 211)); fine_ = lambda y: S01(LU - 1.2, LU, np.abs(y))
prof = [(y, 1) for y in ys] + [(LU + .12, .5)] + [(y, 0) for y in ys[::-1]] + [(-LU - .12, .5)]; Y = np.array([p[0] for p in prof]); est = np.array([p[1] for p in prof], float); TH, Y_ = np.meshgrid(th, Y, indexing='ij'); E = np.broadcast_to(est, TH.shape)
rig = (.5 + .5 * np.cos(NR_ * (TH + .0011 * Y_))) ** .75; base_ = np.stack([np.cos(TH) * 9, np.sin(TH) * 9, Y_ * .12], -1); n1 = rum(base_, .55); n2 = rum(base_, 2.3, 3)
RR = np.where(E > .9, RE + .66 * rig * (1 - .5 * fine_(Y_)) + .16 * n1 - .40 * fine_(Y_), np.where(E < .1, RI_ + .10 * rig + .14 * n1 + .30 * fine_(Y_), (RE + RI_) / 2 + .1 * n1)); P = np.stack([RR * np.cos(TH), Y_ + .3 * n1 * fine_(Y_), ZC + RR * np.sin(TH)], -1)
C = np.where((E > .9)[..., None], mesc(AMBRA, CHIARA, np.clip(.18 + .78 * rig + .12 * n2, 0, 1)), np.where((E < .1)[..., None], mesc(OCRA, CHIARA, np.clip(.30 + .25 * rig + .30 * n1, 0, 1)), np.broadcast_to(PALLIDA, P.shape))); C = mesc(C, PALLIDA, .45 * fine_(Y_)); maglia(P.reshape(-1, 3), rete(P, False, True), C.reshape(-1, 3), pasta)
def colata(a0, a1, y0, y1, seme, c0, c1, giu=8): # il sugo sopra, e le gocce che pendono davanti all'ingresso
    A_, B_ = np.meshgrid(np.radians(np.linspace(a0, a1, 100)), np.linspace(y1, y0, 40), indexing='ij'); q = np.stack([np.cos(A_) * 6, np.sin(A_) * 6, B_ * .16], -1); u = (A_ - A_.min()) / (A_.max() - A_.min()); lato = np.minimum(u, 1 - u) * 5; v = (y1 - B_) / (y1 - y0)
    M = S01(.05, .5, np.minimum(1, lato) * (1.15 - v * 1.1) + .55 * rum(q, .8, seme) + .2 * rum(q, 2.2, seme + 1)); r_ = (.5 + .5 * np.cos(NR_ * (A_ + .0011 * B_))) ** .75; R2 = RE + .30 + .40 * r_ + .62 * M ** .5 + .10 * rum(q, 1.6, seme + 2) - .5 * (1 - M); Q = np.stack([R2 * np.cos(A_), B_, ZC + R2 * np.sin(A_)], -1); F = rete(Q); mv = M.ravel(); F = [f for f in F if mv[f].max() > .04]; F = [f if a1 > a0 else f[::-1] for f in F]
    usa = sorted({int(i) for f in F for i in f}); im = {i: k for k, i in enumerate(usa)}; co = mesc(c0, c1, np.clip(.5 + .5 * rum(q, 1.4, seme + 4), 0, 1)).reshape(-1, 3); maglia(Q.reshape(-1, 3)[usa], [[im[int(i)] for i in f][::-1] for f in F], co[usa], sugo, False)
    g = random.Random(seme); L = []
    for k in range(giu):
        a = math.radians(a0 + (a1 - a0) * (k + .5 + g.uniform(-.3, .3)) / giu); l = g.uniform(1.6, 4.6) * (1.25 if .3 < k / giu < .7 else .8); w = g.uniform(.34, .62); x, z = RE * cos(a), ZC + RE * sin(a); L.append((curva([(x * 1.02, y1 - 1.6, z + .75), (x * 1.0, y1 + .1, z + .45), (x * .985, y1 + .42, z - .5), (x * .98, y1 + .38, z - .5 - l * .55), (x * .98, y1 + .34, z - .5 - l)], 4), [w * (.9 + .5 * max(0, t - .6) * 2 - .35 * max(0, .5 - abs(t - .55))) * (1 if t < .97 else .35) for t in [i / 16 for i in range(17)]]))
    fili(L, lambda i, t, p: mesc(c0, c1, .3 + .3 * math.sin(i * 2.1 + t * 3)), sugo, 9)
colata(34, 146, -8, LU + .15, 5, lin('#97260f'), lin('#c4502a'), 9); g_ = random.Random(3)
for i in range(16): a = math.radians(g_.uniform(48, 132)); y = LU - g_.uniform(1, 26); r = RE + 1.35; pietra_((r * cos(a), y, ZC + r * sin(a)), (g_.uniform(.9, 1.5), .55, .62), (g_.uniform(-.4, .4), pi / 2 - a, g_.uniform(-.8, .8)), guanc, cibo)
for i in range(22): a = math.radians(g_.uniform(42, 138)); y = LU - g_.uniform(.5, 30); r = RE + 1.15; pietra_((r * cos(a), y, ZC + r * sin(a)), (.75, .5, .10), (g_.uniform(-.5, .5), pi / 2 - a + g_.uniform(-.3, .3), g_.uniform(0, 3)), pecor, cibo, .5, 5, 8)
ombre(5, .7)
# ================= IL RAVIOLO: un cuscino con il bordo a zig zag, infarinato =================
nuova('raviolo', 2000); n = 57; u, v = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n), indexing='ij'); m_ = np.maximum(np.abs(u), np.abs(v)); den = 1 + .055 * np.where(m_ > .93, np.abs(((np.where(np.abs(u) > np.abs(v), v, u) * 9.5) % 1) * 2 - 1) - .5, 0) * S01(.93, 1, m_) * 2
cu = lambda t: np.clip(1 - np.abs(t / .77) ** 3.2, 0, 1) ** .55; H = 1.25 * cu(u) * cu(v); pq = np.stack([u * 3, v * 3, 0 * u], -1); gr = .09 * np.sin(rum(pq, .8, 2) * 9) * S01(.5, .75, m_) * S01(.80, .72, m_); den2 = .05 * np.cos(np.where(np.abs(u) > np.abs(v), v, u) * 9.5 * 2 * pi) * S01(.78, .84, m_)
Z = .17 + H * (1 + .05 * rum(pq, .9)) + gr + den2; P = np.stack([u * 2.8 * den, v * 2.8 * den, Z], -1); B = P.copy(); B[..., 2] = .02; fa = S01(.05, .55, rum(pq, 1.3, 7) + .35 * rum(pq, 4.1, 8)); C = mesc(UOVO, lin('#e9cf8a'), .35 + .3 * rum(pq, 1.1)); C = mesc(C, lin('#b7b45c'), .34 * S01(.35, 1.1, H) * (.6 + .4 * rum(pq, 1.6, 4))); C = mesc(C, lin('#fff8e6'), .55 * fa * S01(1.5, .5, H)); k = n * n; r = [i * n for i in range(n)] + [(n - 1) * n + j for j in range(1, n)] + [i * n + n - 1 for i in range(n - 2, -1, -1)] + [j for j in range(n - 2, 0, -1)]
F = rete(P); bz = [(r[i], r[(i + 1) % len(r)], r[(i + 1) % len(r)] + k, r[i] + k) for i in range(len(r))]; maglia(np.concatenate([P.reshape(-1, 3), B.reshape(-1, 3)]), [*F, *bz], np.concatenate([C.reshape(-1, 3), C.reshape(-1, 3) * .6]), pasta); ombre(1.5, .7)
# ================= LO GNOCCO: rigato dalla forchetta, con la fossetta del pollice =================
nuova('gnocco', 1100); nu, nv = 40, 60; a, b = np.meshgrid(np.linspace(-pi / 2, pi / 2, nu), np.arange(nv) / nv * 2 * pi, indexing='ij'); Q = np.stack([np.sin(a), np.cos(a) * np.cos(b), np.cos(a) * np.sin(b)], -1); ri = S01(-.25, .3, Q[..., 2]); on = np.cos(Q[..., 0] * 1.95 * 9); fos = np.exp(-((Q[..., 0] / .5) ** 2 + (Q[..., 1] / .42) ** 2) * 1.6) * (Q[..., 2] < 0); rr = 1 + .055 * on * ri - .42 * fos + .05 * rum(Q, 2.2); P = Q * np.array([1.95, 1.42, 1.36]) * rr[..., None]
C = mesc(lin('#cfa868'), lin('#f3dfb0'), np.clip(.5 + .60 * on * ri + .25 * rum(Q, 3), 0, 1)); C = mesc(C, lin('#fbf0da'), .4 * S01(.1, .6, rum(Q, 4.2, 5))); C = mesc(C, lin('#a8763a'), .7 * fos); maglia(P.reshape(-1, 3), rete(P, False, True), C.reshape(-1, 3), pasta); ombre(1, .8)
# ================= LA PENNA: un birillo rigato, tagliato di sbieco, con la punta nel sugo =================
nuova('penna', 1500); nt, H0 = 132, 5.2; t = np.arange(nt) / nt * 2 * pi; zz = [0, .06, .5, 1.3, 2.2, 3.1, 3.9, 4.5, 4.94, 5.0]; pr = [(q / 5, 1) for q in zz] + [(1.005, .5)] + [(q / 5, 0) for q in zz[::-1]]; T_, K = np.meshgrid(t, np.arange(len(pr)), indexing='ij'); f = np.array([p[0] for p in pr])[K]; e = np.array([p[1] for p in pr])[K]
rg = (.5 + .5 * np.cos(22 * T_)) ** .7; r = np.where(e > .9, .98 + .075 * rg, np.where(e < .1, .74, .87)); x, y = r * np.cos(T_), r * np.sin(T_); z = f * (H0 - .95 + .95 * y) * 1.0; z = np.where(f < .02, 0, z); P = np.stack([x, y, z], -1); C = np.where((e > .9)[..., None], mesc(AMBRA, CHIARA, np.clip(.25 + .75 * rg, 0, 1)), np.broadcast_to(PALLIDA, P.shape)); su_ = S01(.62, .80, f + .06 * np.sin(T_ * 3) + .05 * np.sin(T_ * 7 + 1)); C = mesc(C, mesc(lin('#a93218'), lin('#cc5c30'), .5 + .5 * np.sin(T_ * 5 + f * 9)), su_ * .94); maglia(P.reshape(-1, 3), rete(P, True, False), C.reshape(-1, 3), pasta); ombre(1, .75)
# ================= IL FUSILLO: una colonna di pasta alta 13 metri, tre ali che girano attorno all'asse =================
nuova('fusillo'); LF, RF, PASSO_ = 13., 1.62, 5.2; ns = 62; s = np.linspace(0, LF, ns); se_ = [(.0, .24), (.45, .23), (1.0, .15), (1.42, .15), (1.62, .10), (1.64, -.10), (1.42, -.15), (1.0, -.15), (.45, -.23), (.0, -.24)]
for k in range(3):
    pk = np.array(se_); S_, K = np.meshgrid(s, np.arange(len(pk)), indexing='ij'); an = S_ / PASSO_ * 2 * pi + k * 2 * pi / 3; r = pk[K, 0] * (1 - .05 * rum(np.stack([S_, K * 0, K * 0 + k], -1), .5)); d = pk[K, 1]; tag = S01(0, .55, S_) * S01(LF, LF - .55, S_); r = r * (.62 + .38 * tag); on = .10 * np.sin(S_ * 7 + k) * (r / RF) ** 2; P = np.stack([r * np.cos(an) - d * np.sin(an), r * np.sin(an) + d * np.cos(an), S_ + on], -1); C = mesc(AMBRA * .8, CHIARA, np.clip(.05 + (r / RF) ** 1.3 * .95 + .12 * rum(P, 1.4), 0, 1)); F = [*rete(P, False, True)]; m = len(pk); F += [tuple(range(m)), tuple((ns - 1) * m + j for j in range(m))]; maglia(P.reshape(-1, 3), F, C.reshape(-1, 3), pasta)
ombre(1.3, .8)
# ================= LA FARFALLA: due ali attaccate al pizzico di mezzo =================
nuova('farfalla', 620); nu, nv = 25, 33
for sd, nome in ((1, 'ala_s'), (-1, 'ala_d')):
    q, w = np.meshgrid(np.linspace(0, 1, nu), np.linspace(-1, 1, nv), indexing='ij'); la = .30 + .82 * S01(.0, .75, q) ** .9; zg = .10 * (np.abs(((w * 6.5) % 1) * 2 - 1) - .5) * S01(.9, 1, q); x = sd * (q * 2.15 + zg * 2); y = w * la * 1.35; z = .30 * np.cos(w * 2.5 * pi) * (1 - q) ** 1.6 + .10 * np.sin(w * 3 + sd) * q ** 2 + .16 * q * q; P = np.stack([x, y, z + .02], -1); C = mesc(UOVO, CHIARA, np.clip(.35 + .4 * q + .25 * rum(P, 2), 0, 1)); C = mesc(C, AMBRA, .5 * (1 - q) ** 3); o = foglio(P, .085, C, pasta); o['pezzo'] = nome
e = bpy.data.objects.new('perno_ala_s', None); CO.objects.link(e); e = bpy.data.objects.new('perno_ala_d', None); CO.objects.link(e); ombre(.8, .7)
# ================= IL MATTARELLO: legno infarinato, largo 9,6 metri piu' i manici =================
nuova('mattarello', 1800); L = [(.0, -7.1), (.42, -7.1), (.62, -6.85), (.66, -6.3), (.48, -5.7), (.40, -5.25), (.46, -5.0), (1.45, -4.92), (1.72, -4.75)] + [(1.78, x) for x in np.linspace(-4.4, 4.4, 9)] + [(1.72, 4.75), (1.45, 4.92), (.46, 5.0), (.40, 5.25), (.48, 5.7), (.66, 6.3), (.62, 6.85), (.42, 7.1), (0, 7.1)]
a = np.arange(56) / 56 * 2 * pi; r = np.array([q[0] for q in L]); z = np.array([q[1] for q in L]); P = np.stack([np.broadcast_to(z[:, None], (len(L), 56)), r[:, None] * np.cos(a), r[:, None] * np.sin(a)], -1); ven = rum(P * np.array([.35, 3.2, 3.2]), 1) + .5 * rum(P * np.array([.8, 7, 7]), 1, 3); C = mesc(lin('#bd9468'), lin('#e9d2ae'), np.clip(.5 + .55 * ven, 0, 1)); C = mesc(C, lin('#fff4dc'), .62 * S01(.0, .5, rum(P, .9, 9)) * S01(5, 4.2, np.abs(P[..., 0]))); man = S01(5.0, 5.2, np.abs(P[..., 0])); C = mesc(C, lin('#8f3324'), .85 * man); maglia(P.reshape(-1, 3), rete(P, False, True), C.reshape(-1, 3), legnoc)
# ================= IL PENTOLONE sul fuoco, con gli spaghetti a raggiera =================
nuova('pentola', 4200); mat_ = lambda r, z, b: mesc(lin('#9c4a30'), lin('#c96f48'), np.array(.5 + .5 * math.sin(math.floor(b * 9 / pi + (int(z * 3.4) % 2) * .5) * 2.3 + int(z * 3.4) * 1.7)))
tornio([(0, 0), (4.1, 0), (4.15, .28), (4.1, .30), (4.1, .58), (3.95, .66), (3.2, .66)], cibo, mat_, n=72); tornio([(3.3, .60), (2.4, .80), (0, .86)], brace, lambda r, z, b: mesc(lin('#ff5a12'), lin('#3a1208'), np.array(np.clip(.5 + .6 * math.sin(b * 7 + r * 5) * math.cos(b * 11 - r * 3), 0, 1))), n=48)
ac = lambda r, z, b: lin('#c9ced6') * (.8 + .2 * math.sin(b * 2)); tornio([(0, 1.05), (2.9, 1.05), (3.15, 1.25), (3.2, 1.6), (3.2, 4.25), (3.42, 4.32), (3.42, 4.46), (3.2, 4.5), (3.06, 4.4), (3.04, 3.7)], metallo, ac, n=64); tornio([(3.06, 3.86), (2.2, 3.95), (1.0, 4.02), (0, 4.04)], sugo, lambda r, z, b: mesc(lin('#e8dcae'), lin('#fffdf0'), np.array(np.clip(.4 + .7 * math.sin(b * 5 + r * 4) * math.sin(b * 3 - r * 6), 0, 1))), n=40)
for s_ in (-1, 1): tubo(curva([(s_ * 3.15, -.75, 3.4), (s_ * 3.95, -.6, 3.45), (s_ * 4.1, 0, 3.46), (s_ * 3.95, .6, 3.45), (s_ * 3.15, .75, 3.4)], 5), .16, mat('manico', (.03, .03, .035), .35, 0, .5), 9)
g_ = random.Random(5); fili([((lambda a, q, l: [(q * cos(a), q * sin(a), 3.7), ((q + l * .22) * cos(a), (q + l * .22) * sin(a), 3.7 + l * .5), ((q + l * .52) * cos(a), (q + l * .52) * sin(a), 3.7 + l * .97)])(i * 2.39996, .5 + 1.9 * math.sqrt((i + .5) / 74), g_.uniform(3.2, 4.2)), .055) for i in range(74)], lambda i, t, p: mesc(OCRA, CHIARA, .3 + .5 * t), pasta, 5); ombre(2, .7)
# ================= NONNA CALOPSITA: fazzoletto a pallini, occhialini, grembiule, e il cucchiaio di legno =================
def nonna_(ciuffo):
    ro, bi, sc_, or_ = mat('n_rosso', (.72, .045, .04), .8), mat('n_bianco', (.92, .90, .84), .8), mat('n_scialle', (.30, .16, .42), .9), mat('n_oro', (.80, .55, .20), .25, 1)
    u, v = np.meshgrid(np.linspace(0, 1, 18), np.arange(40) / 40 * 2 * pi, indexing='ij'); a = u * (1.60 + .16 * np.cos(v * 2)); d = np.stack([np.sin(a) * np.cos(v), np.sin(a) * np.sin(v), np.cos(a)], -1); d = d @ np.array(Matrix.Rotation(-.80, 3, 'X')).T; P = d * np.array([.350, .345, .355]) * (1 + .03 * np.cos(v * 9) * u[...])[..., None] + np.array([0, .005, 1.625]); pal = np.zeros(u.shape); C = np.broadcast_to(np.array((.72, .045, .04)), P.shape); maglia(P.reshape(-1, 3), rete(P, False, True), C.reshape(-1, 3), stoffa, False)
    for i in range(34): h = 1 - (i + .5) / 34 * .98; a = math.acos(max(-1, h)); b = i * 2.39996; q = Matrix.Rotation(-.80, 3, 'X') @ V((math.sin(a) * cos(b), math.sin(a) * sin(b), math.cos(a))); palla((q.x * .357, .005 + q.y * .352, 1.625 + q.z * .362), (.022, .022, .022), bi, 7)
    [tubo(curva([(0, -.22, 1.33), (s * .10, -.31, 1.30), (s * .16, -.33, 1.20)], 4), [.035, .045, .05, .055, .06, .055, .05, .035, .01], ro, 8) for s in (-1, 1)]; palla((0, -.245, 1.335), (.05, .05, .045), ro, 10)
    for s in (-1, 1): tubo([(s * .150 + .098 * cos(a), -.330, 1.695 + .098 * sin(a)) for a in [i / 26 * TAU for i in range(26)]], .0115, or_, 6, True)
    tubo([(-.055, -.335, 1.71), (0, -.350, 1.725), (.055, -.335, 1.71)], .010, or_, 5); [tubo([(s * .245, -.32, 1.70), (s * .335, -.05, 1.70)], .009, or_, 5) for s in (-1, 1)]
    tubo([(.36 * cos(a), .33 * sin(a) - .01, 1.27 + .02 * sin(a * 2)) for a in [i / 30 * TAU for i in range(30)]], .062, sc_, 9, True); sagoma([(-.40, 1.24), (.40, 1.24), (.0, .66)][::-1], .30, .37, sc_, .02)
    w, z = np.meshgrid(np.linspace(-1.05, 1.05, 21), np.linspace(.50, 1.16, 23), indexing='ij'); r = .435 + .02 * np.cos(w * 9) * S01(1.0, .5, z); P = np.stack([r * np.sin(w * .92), -r * np.cos(w * .92) * .93, z], -1); qd = ((z > .535) & (z < .60)) | ((z > .64) & (z < .675)); C = mesc(lin('#fdf6e6'), lin('#c8281e'), qd * .9); maglia(P.reshape(-1, 3), rete(P)[:, ::-1], C.reshape(-1, 3), stoffa, False); tubo([(.455 * cos(a), .43 * sin(a), 1.14) for a in [i / 30 * TAU for i in range(30)]], .022, bi, 6, True)
    box(-.16, .16, -.475, -.43, .70, .92, mat('n_tasca', (.86, .20, .16), .8), .01)
    for o in ciuffo: piega(o, 'X', -46, (0, .06, 1.88)); o.data.transform(Matrix.Translation((0, .06, .03)))
calopsita('nonna', mat('n_piuma', (.50, .50, .53), .75), chiaro, nonna_); CO['triangoli'] = 7600
L_ = [tubo([(.98, -.10, 1.72), (1.02, -.13, .90), (1.05, -.16, -.55)], [.040, .036, .040], legno, 9), palla((1.055, -.165, -.72), (.15, .055, .22), legno, 16)]; pezzo('cucchiaio', (.99, -.10, 1.24), L_)
nuova('sgabello', 900); [tubo([(s * .62, q * .62, 0), (s * .42, q * .42, 2.9)], [.085, .075], legno, 8) for s in (-1, 1) for q in (-1, 1)]; disco((0, 0, 2.98), .72, .16, legno, 'z', 28); [tubo([(s * .55, -.55, .8), (s * .55, .55, .8)], .05, legno, 7) for s in (-1, 1)]; [tubo([(-.52, s * .52, 1.4), (.52, s * .52, 1.4)], .05, legno, 7) for s in (-1, 1)]
# ================= LO STENDINO delle fettuccine =================
nuova('stendino', 1400); [tubo([(s * 12.1 + q * .9, 0, 0), (s * 12.1, 0, 7.9)], [.20, .15], legno, 9) for s in (-1, 1) for q in (-1, 1)]; [tubo([(s * 12.1, q * 1.1, 0), (s * 12.1, 0, 7.6)], [.16, .13], legno, 8) for s in (-1, 1) for q in (-1, 1)]; tubo([(-12.7, 0, 7.75), (0, 0, 7.62), (12.7, 0, 7.75)], .17, legno, 10); [palla((s * 12.75, 0, 7.75), (.26,) * 3, rosso, 12) for s in (-1, 1)]
# ================= LA CARBONARA GIGANTE: x = 16 e' il centro, y = 0 il piano; davanti verso -x =================
nuova('carbonara', 46000); X0 = 16.; nq = 72
def tovaglia():
    F = []; VV = []; CC = []; sub = 2; na = nq * sub; righe = np.linspace(0, 1, 11); gi = [(0.0, 6.42)] + [(r, 6.42) for r in (3, 6, 9, 11.4, 12.3)]; b = np.arange(na) / na * 2 * pi; anelli = []
    for r, z in gi: anelli.append((np.full(na, r), np.full(na, z)))
    for t in righe[1:]: pi_ = np.cos(b * 14) * .55 + .3 * np.cos(b * 23 + 1); anelli.append((12.55 + .5 * t + pi_ * t ** 1.2 * .9, np.full(na, 6.25 - 6.2 * t)))
    R_ = np.array([q[0] for q in anelli]); Z_ = np.array([q[1] for q in anelli]); P = np.stack([X0 + R_ * np.cos(b), R_ * np.sin(b), Z_], -1); F = rete(P, False, True); P = P.reshape(-1, 3); me = mesh(P, [tuple(int(i) for i in f) for f in F]); b_ = bmesh.new(); b_.from_mesh(me); bmesh.ops.recalc_face_normals(b_, faces=b_.faces); b_.to_mesh(me); b_.free(); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); rosso_, bi_ = lin('#c8201c'), lin('#fff6ea'); C = np.empty((len(P), 3))
    a_ = np.tile(np.arange(na) // sub, len(anelli)); rg_ = np.repeat(np.arange(len(anelli)), na); C[:] = mesc(bi_, rosso_, ((a_ % 2) * .5 + (rg_ % 2) * .5)); a.data.foreach_set('color', np.concatenate([C, np.ones((len(C), 1))], 1).ravel()); return ogg(me, stoffa)
tovaglia(); blu = lin('#1f5aa8')
tornio([(0, 6.45), (4.6, 6.45), (5.2, 6.7), (9.0, 7.0), (11.3, 7.75), (11.65, 8.05), (11.5, 8.18), (11.1, 8.12), (8.7, 7.40), (5, 7.1), (0, 7.05)], cera, lambda r, z, b: blu if r > 11.0 and z > 7.9 else mesc(lin('#fffdf6'), lin('#2f74c4'), np.array(1. if 9.2 < r < 11 and math.sin(b * 26) > .55 and z > 7.4 else 0.)), X0, 0, 128)
g_ = random.Random(42); HS = 8.6; rad = lambda t: 7.4 * (1 - .52 * max(0, min(1, t)) ** 1.8) * (1 + .03 * sin(t * 12)); cup = lambda a, t, d=0.: np.array([X0 + (rad(t) + d) * cos(a), (rad(t) + d) * sin(a), 7.25 + HS * t + .25 * d]); PP = [] # un nido alto, arrotolato con la forchetta
tornio([(rad(t) - .30, 7.25 + HS * t) for t in [k / 14 for k in range(15)]] + [(0, 7.25 + HS - .1)], pasta, lambda r, z, b: lin('#a87434'), X0, 0, 48)
for i in range(74): # fili lunghi che girano tutti dalla stessa parte, qualcuno di traverso
    a0, t0, ph = g_.uniform(0, TAU), ((i * .618) % 1) * .95, g_.uniform(0, 6); L = g_.uniform(4.2, 8.5) * (1 if g_.random() < .86 else -1); dt = g_.uniform(-.03, .20); n = 34; d0 = g_.uniform(-.05, .40); PP.append(([cup(a0 + L * k / n, max(-.01, min(1.01, t0 + dt * k / n + .014 * sin(k * .5 + ph))), d0 + .14 * sin(k * .8 + ph)) for k in range(n + 1)], .29))
for i in range(11): a0 = g_.uniform(0, TAU); PP.append(([(X0 + r_ * cos(a0 + q), r_ * sin(a0 + q), 7.25 + HS + .18 + .16 * sin(q * 1.3 + i)) for r_, q in ((3.5 - 2.6 * ((i / 11 + k / 26 * .22) % 1), k / 26 * 6.6) for k in range(27))], .28))
for i in range(15): a0 = g_.uniform(0, TAU); l = g_.uniform(1.4, 2.6); PP.append((curva([cup(a0, .22, .3), cup(a0 + .12, .05, .5), (X0 + (7.7 + l * .5) * cos(a0 + .26), (7.7 + l * .5) * sin(a0 + .26), 7.80), (X0 + (7.6 + l) * cos(a0 + .48), (7.6 + l) * sin(a0 + .48), 7.80 + .1 * l), (X0 + (7.4 + l * .7) * cos(a0 + .70), (7.4 + l * .7) * sin(a0 + .70), 7.90)], 5), .28))
CR = [lin('#f9dc8c'), lin('#fdeab4'), lin('#f0cb70'), lin('#fbe3a0')]; fili(PP, lambda i, t, p: CR[i % 4], pasta, 5)
for i in range(30): a, f = pi + g_.gauss(0, 1.25), g_.uniform(.08, .97); pietra_(cup(a, f, .80), (g_.uniform(1.0, 1.55), .55, .60), (g_.uniform(-.7, .7), g_.uniform(-.6, .6), g_.uniform(0, 3.1)), guanc, cibo, .4, 6, 10)
for i in range(26): a, f = pi + g_.gauss(0, 1.4), g_.uniform(.12, 1.0); pietra_(cup(a, f, .75), (.95, .55, .08), (g_.uniform(-.5, .5), pi / 2 - .5 + g_.uniform(-.5, .5), a + g_.uniform(-.6, .6)), pecor, cibo, .5, 4, 7)
for i in range(70): palla(cup(g_.uniform(0, TAU), g_.uniform(.02, 1), .50 + g_.uniform(0, .2)), (g_.uniform(.08, .15),) * 3, mat('pepe', (.035, .025, .02), .7), 5)
nu, nv = 22, 34; a, b = np.meshgrid(np.linspace(0, pi, nu), np.arange(nv) / nv * 2 * pi, indexing='ij'); P = np.stack([X0 - 1.3 + 2.5 * np.sin(a) * np.cos(b), .1 + 2.5 * np.sin(a) * np.sin(b), 16.7 + 1.75 * np.cos(a)], -1); maglia(P.reshape(-1, 3), rete(P, False, True), mesc(lin('#ffa21c'), lin('#f98608'), .5 + .5 * np.cos(a)).reshape(-1, 3), tuorlo)
for da, t1, w in ((.10, .30, .80), (-.42, .58, .62), (.62, .66, .55)): # il tuorlo che cola davanti
    Pc = [(X0 - 1.6 + 1.2 * cos(pi + da), 1.2 * sin(pi + da), 16.9), (X0 + 3.4 * cos(pi + da), 3.4 * sin(pi + da), 16.55)] + [tuple(cup(pi + da + .05 * sin(q * 5), 1 - (1 - t1) * q, .55)) for q in (.04, .2, .4, .6, .8, 1.0)]; Q = curva(Pc, 5); fili([(Q, [w * (1.25 - .55 * q + .75 * max(0, q - .8) * 3) * (1 if q < .985 else .5) for q in [k / (len(Q) - 1) for k in range(len(Q))]])], lambda i, t, p: mesc(lin('#ffa21c'), lin('#f98608'), np.array(t)), tuorlo, 10, 1.25, .8)
acc = mat('posata', (.80, .82, .86), .14, 1, tinta='metallo'); M_ = Matrix.Translation((X0 + 2.4, -1.9, 15.4)) @ Matrix.Rotation(-.30, 4, 'Y') @ Matrix.Rotation(.12, 4, 'X'); U_ = [tubo(curva([(-.84 + t * .56, 0, -1.2), (-.84 + t * .56, .14, 1.4), (-.62 + t * .41, 0, 3.7)], 4), [.10, .13, .16, .18, .18, .18, .18, .18, .18], acc, 7) for t in range(4)] + [palla((0, 0, 3.7), (.98, .26, .85), acc, 16), tubo(curva([(0, 0, 4.2), (0, .1, 7.4), (0, .28, 11.6), (0, .15, 15.8)], 4), [.32 + .26 * (i / 12) for i in range(13)], acc, 10)]
[o.data.transform(M_) for o in U_]; fili([([M_ @ V(((1.6 + .12 * sin(k * 2.1 + i)) * cos(k / 16 * TAU + i) * (1 - .06 * i), (1.5 + .12 * cos(k * 1.7)) * sin(k / 16 * TAU + i) * (1 - .06 * i), -.2 + i * .42 + .18 * sin(k * .9 + i))) for k in range(17)], .29) for i in range(7)], lambda i, t, p: CR[i % 4], pasta, 5); ombre(1.8, .62)
# ================= IL MACINAPEPE e LA GRATTUGIA che lavorano da soli sopra il piatto =================
nuova('macinapepe', 1900); lg = lambda r, z, b: mesc(lin('#4a2413'), lin('#8a4a26'), np.array(np.clip(.5 + .5 * math.sin(b * 3 + z * 1.3) * math.sin(b * 17), 0, 1))); tornio([(0, 0), (1.35, 0), (1.55, .25), (1.5, .8), (1.15, 1.7), (.92, 3.0), (1.0, 4.1), (1.3, 4.9), (1.42, 5.4), (1.38, 5.75), (0, 5.8)], legnoc, lg); tornio([(0, -.12), (1.05, -.12), (1.1, .05), (0, .06)], metallo, lambda r, z, b: lin('#b9bec8')); k0 = len(CO.objects); T1_ = [tornio([(0, 5.86), (1.32, 5.86), (1.4, 6.1), (1.2, 6.5), (.72, 6.9), (.62, 7.3), (.95, 7.9), (1.0, 8.4), (.72, 8.95), (0, 9.15)], legnoc, lg), tornio([(0, 9.1), (.22, 9.12), (.30, 9.35), (.18, 9.6), (0, 9.62)], metallo, lambda r, z, b: lin('#d8b25a')), tubo(curva([(0, 0, 9.4), (1.3, 0, 9.7), (2.5, 0, 9.5)], 4), .12, acc, 8), palla((2.6, 0, 9.75), (.34, .34, .42), legno, 12)]; pezzo('testa', (0, 0, 5.8), T1_); ombre(1.5, .7)
nuova('grattugia', 1700); acg = lin('#c4c9d1'); g4 = [(-1.5, -1.0, 0), (1.5, -1.0, 0), (1.5, 1.0, 0), (-1.5, 1.0, 0), (-.95, -.6, 5.2), (.95, -.6, 5.2), (.95, .6, 5.2), (-.95, .6, 5.2)]; maglia(g4, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], acg, metallo); [palla(((1.25 - .106 * (.5 + j * .5)) * (-1 + 2 * (i + (j % 2) * .5) / 5.5), -1.0 + .077 * (.5 + j * .5) - .02, .5 + j * .5), (.10, .07, .07), acc, 7) for i in range(6) for j in range(9)]; tubo(curva([(-.8, 0, 5.2), (-.7, 0, 6.3), (.7, 0, 6.3), (.8, 0, 5.2)], 5), .16, mat('manico', (.03, .03, .035), .35, 0, .5), 9)
u, v = np.meshgrid(np.linspace(0, 1, 9), np.linspace(-.5, .5, 13), indexing='ij'); PZ = []; q_ = [pietra_((0, -2.6, 2.4), (1.25, 1.35, 1.05), (.2, 0, .3), lambda q: mesc(lin('#fbe9b4'), lin('#2a1a10'), S01(.86, .97, np.abs(q[:, 2]))), cibo, .32, 12, 18, .03)]; pezzo('forma', (0, -2.6, 2.4), q_); ombre(1.5, .6)
# ================= IL NIDO DI TAGLIATELLE dell'arrivo: stesse misure del nido di rametti (il letto a 1,90, l'orlo a 2,5 fino a 3,7) =================
nuova('nido', 13000); g_ = random.Random(9); letto_ = lambda m: 1.88 + .62 * min(1, max(0, (m - 1.9) / 1.5)) ** 1.6
pr = [(0, 1.80), (1.6, 1.82), (2.5, 1.94), (3.1, 2.24), (3.42, 2.46), (3.66, 2.36), (3.74, 1.9), (3.5, 1.2), (3.0, .5), (2.4, .1)]; tornio([(r, z - (.05 if z > 1.7 and r < 3.5 else 0)) for r, z in pr], pasta, lambda r, z, b: lin('#dba94a') * (.80 + .20 * math.sin(b * 9)), n=44)
def nastri(L, C): # fettuccine: (punti, normale) larghe .30 e spesse .035
    VV = []; FF = []; CC = []; o = 0
    for i, (P, N) in enumerate(L):
        P = np.array(P); N = np.array(N); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); B = np.cross(T, N); B /= np.maximum(np.linalg.norm(B, axis=1, keepdims=True), 1e-9); N = np.cross(B, T); w, s = .155, .020; n = len(P)
        for q in range(n): VV += [P[q] + B[q] * w + N[q] * s, P[q] - B[q] * w + N[q] * s, P[q] - B[q] * w - N[q] * s, P[q] + B[q] * w - N[q] * s]; c = C(i, q / (n - 1)); CC += [c, c * .97, c * .80, c * .82]
        for q in range(n - 1): FF += [(o + q * 4 + k, o + q * 4 + (k + 1) % 4, o + q * 4 + 4 + (k + 1) % 4, o + q * 4 + 4 + k) for k in range(4)]
        FF += [(o, o + 1, o + 2, o + 3), (o + n * 4 - 4, o + n * 4 - 3, o + n * 4 - 2, o + n * 4 - 1)]; o += n * 4
    return maglia(VV, FF, CC, pasta)
LL = []
for i in range(150): # l'orlo e la parete di fuori
    t = g_.random(); a0 = g_.uniform(0, TAU); L = g_.uniform(1.4, 3.2) * g_.choice((-1, 1)); n = 18; P, N = [], []; ph = g_.uniform(0, 6)
    for k in range(n + 1):
        q = k / n; a = a0 + L * (q - .5); h = max(-.02, min(1, t + .10 * sin(q * 7 + ph))); f = -1.05 + h * 3.0; ro_ = .62 + .10 * sin(q * 5 + ph) + .06; R0 = 3.12; cz = 1.62; r = R0 + ro_ * cos(f) * (1.0 if f > 0 else .85); z = cz + (.98 * sin(f) if f > 0 else 1.25 * sin(f)); P.append((r * cos(a), r * sin(a), z)); N.append((cos(f) * cos(a), cos(f) * sin(a), sin(f)))
    LL.append((P, N))
for i in range(58): # il letto: lunghe tagliatelle che girano attorno al centro, una sull'altra
    R0, a0 = 3.15 * math.sqrt(((i * 23) % 58 + .5) / 58), g_.uniform(0, TAU); P = []; L = min(6.0, 4.6 / max(.5, R0) + 1.2); n = 20; ph = g_.uniform(0, 6)
    for k in range(n + 1): b = a0 + L * k / n; r = max(.12, R0 + .22 * sin(b * 1.7 + ph) * min(1, R0)); r = min(r, 3.25); P.append((r * cos(b), r * sin(b), letto_(r) + .012 + .0011 * i + .018 * sin(k * 1.1 + ph)))
    LL.append((P, [(0, 0, 1)] * (n + 1)))
TG = [lin('#f8d777'), lin('#fbe39a'), lin('#efc659'), lin('#f6dc8c')]; nastri(LL, lambda i, t: TG[i % 4])
fg = mat('basilico', (.05, .22, .035), .45, 0, .3)
for a, q in ((.55, 0), (.80, .5), (.35, 1.0), (3.6, .2), (3.85, .8)): 
    u, v = np.meshgrid(np.linspace(0, 1, 9), np.linspace(-1, 1, 7), indexing='ij'); w = .30 * np.sin(np.clip(u, .02, 1) * pi) ** .8; P = np.stack([u * .95, v * w, .16 * np.sin(u * 2.6) + .10 * v * v], -1); M = np.array(Matrix.Rotation(a + q - .4, 3, 'Z') @ Matrix.Rotation(-.35, 3, 'Y')); P = P @ M.T + np.array([3.35 * cos(a), 3.35 * sin(a), 2.52 + q * .06]); foglio(P, .03, np.broadcast_to(np.array((.06, .26, .04)), P.shape) * (1 - .35 * (np.abs(v) < .1))[..., None], cibo)
ombre(1.1, .85)
bpy.ops.wm.save_as_mainfile(filepath=W + '/pasta.blend')
for c in TUTTE: print('MODELLO', c.name, sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in c.objects if o.type == 'MESH'))
if 'subito' in sys.argv: sys.exit()
# ================= PROVINO =================
FOTO = {'a': ('rigatone raviolo gnocco penna fusillo farfalla', 3), 'b': ('mattarello pentola nonna sgabello stendino macinapepe grattugia nido carbonara', 3)}
for nome, (ids, per) in FOTO.items():
    for i, id in enumerate(ids.split()):
        c_ = bpy.data.collections['modello_pasta_' + id if id != 'carbonara' else 'modello_roma_carbonara']; bpy.context.view_layer.update(); B = [o.matrix_world @ V(q) for o in c_.objects if o.type == 'MESH' for q in o.bound_box]; mn = V([min(b[j] for b in B) for j in range(3)]); mx = V([max(b[j] for b in B) for j in range(3)]); k = 1.75 / max(mx - mn); ce = (mn + mx) / 2
        M = Matrix.Translation(((i % per) * 2, 0, -(i // per) * 2.1)) @ Matrix.Scale(k, 4) @ Matrix.Rotation(.45, 4, 'X') @ Matrix.Rotation(math.radians({'rigatone': 150, 'carbonara': 90, 'nonna': -20}.get(id, -28)), 4, 'Z') @ Matrix.Translation((-ce.x, -ce.y, -ce.z)) 
        for o in c_.objects: o.matrix_world = M @ o.matrix_world
CO = sc.collection; ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); CO.objects.link(ca); sc.camera = ca; ca.data.type = 'ORTHO'
s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 3.4; s.data.angle = .15; s.rotation_euler = (.85, .35, .2); CO.objects.link(s); wo = sc.world; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (.55, .55, .60, 1)
sc.render.engine = 'CYCLES'; sc.cycles.samples = 20; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'Standard'
for nome, (ids, per) in FOTO.items():
    for c_ in TUTTE: c_.hide_render = c_.name.split('_')[-1] not in ids.split()
    r = (len(ids.split()) - 1) // per + 1; sc.render.resolution_x, sc.render.resolution_y = 1500, int(1500 * (r * 2.1 + .1) / (per * 2 + .1)); ca.data.ortho_scale = max(per * 2 + .1, r * 2.1 + .1); ca.rotation_euler = (math.radians(90), 0, 0); ca.location = (per - 1, -40, -(r - 1) * 1.05)
    sc.render.filepath = W + '/provino_%s.png' % nome; bpy.ops.render.render(write_still=True); print('RISULTATO', nome); sys.stdout.flush()
