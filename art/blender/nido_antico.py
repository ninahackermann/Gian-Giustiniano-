"""Pista "Da Zero a Noi", il nido preistorico dell'arrivo: arco di zanne di mammut, ruote di pietra, clave, ascia di selce, ossa fra i rami, una pelle con la
calopsita dipinta; la collana di zanne e l'osso nel ciuffo per la mamma; il cartello di legno dell'omino (la scritta la fa il gioco).
blender --background --python nido_antico.py -- cartella [senza]   (vuole origini.py, scena_jazz.py, terrazza_jazz.py, pasta.py e petto.npy nella cartella; poi modelli.py)
Misure del nido: bordo a 3,5 dal centro e a 2,46 da terra. Tutto e' disposto rispetto a chi guarda l'ultima scena: lat = a destra nella foto, dep = verso chi guarda."""
import sys, os
W = sys.argv[sys.argv.index('--') + 1]; O_ = open(W + '/origini.py', encoding='utf-8').read(); exec(O_[:O_.index("# ================= I MICROBI")]); import bmesh
Q_ = open(W + '/pasta.py', encoding='utf-8').read(); exec(Q_[:Q_.index("# ================= IL RIGATONE")]); from mathutils.geometry import tessellate_polygon
def nuova(n, tri=99999): global CO; CO = bpy.data.collections.new('modello_ori_' + n); CO['triangoli'] = tri; sc.collection.children.link(CO); TUTTE.append(CO)
H = lambda h: np.array(lin(h)); G = random.Random(27); avorio, sasso, legno_, cuoio, conce, selce = pitt('avorio', .60), pitt('sasso', .92), pitt('legno_a', .86), pitt('cuoio_a', .84), pitt('conce', .95), pitt('selce', .60)
D0, R0 = (-.902, .432), (.432, .902)
def pos(lat, dep, h): return V((lat * R0[0] + dep * D0[0], -(lat * R0[1] + dep * D0[1]), h))
def su(g, r, h): a = math.radians(g); return pos(r * sin(a), r * cos(a), h) # g = gradi dal davanti, verso destra
def liscia(P, n): return [V(p) for p in curva([tuple(p) for p in P], n)]
def raggi_(R_, n): t = np.linspace(0, len(R_) - 1, n); return [float(x) for x in np.interp(t, range(len(R_)), R_)]
def giro_corda(c, a, b, ra, rb, r, col, n=12, sf=0.0): return ([V(c) + a * (ra * cos(t + sf)) + b * (rb * sin(t + sf)) for t in [i / n * TAU for i in range(n + 1)]], [r] * (n + 1))
CORDA = lambda i, t, p: mesc(H('#3d2b1c'), H('#6a5038'), np.array(.5 + .5 * sin(t * 60 + i)))
nuova('nido', 12000)
# ================= DUE ZANNE DI MAMMUT, che dietro la mamma fanno un arco =================
AV = lambda i, t, p: mesc(mesc(mesc(H('#5f452b'), H('#b08f62'), np.array(float(S01(.0, .24, t)))), H('#efe5cd'), np.array(float(S01(.10, .62, t)))), H('#cdb58a'), np.array(.55 * float(np.clip(.5 + .8 * rum(np.array([p[2] * 3.1, i * 5., t * 2]), 1, 3), 0, 1))))
for s, alto in ((-1, 0), (1, .25)):
    P = liscia([pos(s * 2.55, -2.95, .1), pos(s * 2.88, -3.05, 1.6), pos(s * 3.08, -3.0, 3.2), pos(s * 2.92, -2.9, 4.9 + alto * .5), pos(s * 2.32, -2.75, 6.4 + alto), pos(s * 1.40, -2.6, 7.45 + alto), pos(s * .48, -2.45, 7.85 + alto * 1.3)], 4); fili([(P, raggi_([.34, .36, .34, .29, .22, .14, .03], len(P)))], AV, avorio, 11)
    fili([giro_corda(pos(s * 2.97, -3.05, h), pos(1, 0, 0), pos(0, 1, 0), .40, .42, .050, 0, 11, h) for h in (2.02, 2.14, 2.26, 2.38, 2.50)], CORDA, cuoio, 4)
# ================= LE RUOTE DI PIETRA =================
def ruota(g, r, h, R_, sp, inclina, seme):
    n = 34; pr = np.array([(.19, -.5), (.19, .42), (.27, .54), (.58, .54), (.63, .44), (.69, .54), (.90, .50), (1.0, .28), (1.0, -.28), (.90, -.5), (.5, -.5)]); a = np.arange(n) / n * 2 * pi; A, K = np.meshgrid(a, np.arange(len(pr)), indexing='ij'); rr, zz = pr[K, 0], pr[K, 1]
    q = np.stack([np.cos(A) * 2, np.sin(A) * 2, zz + rr], -1); du = 1 + .025 * rum(q, 1.4, seme) + .030 * rum(q, 5.1, seme + 2); tacca = np.zeros_like(A)
    for k in range(5): b = .9 + k * 1.27 + seme; tacca += np.exp(-(((A - b + pi) % (2 * pi) - pi) / .10) ** 2) * (rr > .85) * (.13 if k % 2 else .07)
    rr2 = rr * du - tacca; intaglio = (np.abs(((A * 8 / (2 * pi)) % 1) - .5) < .14) * (rr > .26) * (rr < .60) * (zz > .5) * .10; P = np.stack([rr2 * np.cos(A) * R_, rr2 * np.sin(A) * R_, (zz - intaglio) * sp], -1)
    c = mesc(H('#6d665c'), H('#a39a8a'), np.clip(.5 + .75 * rum(q, 1.9, seme + 4), 0, 1)); c = mesc(c, H('#7d8a4c'), .40 * S01(.25, .6, rum(q, 1.7, seme + 7)) * S01(-.2, .5, np.sin(A))); c = mesc(c, H('#4d4438'), np.clip((rr < .25) * .75 + (np.abs(rr - .63) < .02) * .6 + (intaglio > 0) * .55, 0, 1))
    d = su(g, 1, 0).normalized(); up = V((0, 0, 1)); as_ = (d * cos(inclina) + up * sin(inclina)).normalized(); ta = up.cross(as_).normalized(); u_ = as_.cross(ta); M = np.array([ta, u_, as_]); o = su(g, r, h); maglia((P.reshape(-1, 3) @ M) + np.array(o), [f[::-1] for f in rete(P, True, True)], c.reshape(-1, 3), sasso)
ruota(11.5, 4.14, 1.16, .86, .34, .16, 1); ruota(-47, 4.25, .98, .74, .30, .20, 5); ruota(128, 4.2, 1.2, .95, .34, .18, 9)
# ================= LE CLAVE: legno nodoso, sassi incastrati nella testa, il manico fasciato =================
def clava(a, b, R_, seme, n=8):
    a, b = V(a), V(b); d = (b - a); L = d.length; d.normalize(); x = d.orthogonal().normalized(); y = d.cross(x); ts = [0, .03, .15, .34, .52, .66, .78, .88, .95, .99, 1]; rs = [.10, .27, .25, .27, .38, .62, .90, 1, .88, .55, .05]
    P = [a + d * (L * t) + x * (.05 * R_ * sin(t * 9 + seme)) + y * (.09 * R_ * sin(t * 6 + seme * 2)) for t in ts]; fili([(P, [r * R_ * (1 + .06 * sin(i * 2.3 + seme)) for i, r in enumerate(rs)])], lambda i, t, p: mesc(H('#4a3421'), H('#86684a'), np.array(float(np.clip(.35 + .55 * t + .35 * rum(np.array([t * 9, seme, 0]), 1, 2), 0, 1)))), legno_, 10)
    for k in range(n): t = .70 + .24 * (k % 3) / 2; an = k * 2.4 + seme; f = x * cos(an) + y * sin(an); p = a + d * (L * t) + f * (R_ * np.interp(t, ts, rs) * .93); q = icos(p, .24 * R_ * G.uniform(.8, 1.25), mat('scheggia%d' % (k % 2), tuple(H(('#8b8680', '#6d6660')[k % 2])), .8), 1.0); q.data.transform(Matrix.Translation(p) @ Matrix.Scale(.8, 4, d) @ Matrix.Translation(-p))
    fili([giro_corda(a + d * (L * t), x, y, R_ * .31, R_ * .31, R_ * .055, 0, 8, t * 9) for t in (.07, .11, .15, .19, .23)], CORDA, cuoio, 4)
clava(su(-27, 3.60, 2.66), su(1.5, 3.66, 2.78), .23, 1); clava(su(33, 3.95, .75), su(27, 4.10, 3.10), .27, 4); clava(su(-74, 4.05, .35), su(-66, 4.22, 2.42), .27, 8); clava(su(84, 3.6, 2.6), su(108, 3.7, 2.75), .24, 6, 6)
# ================= L'ASCIA DI SELCE, piantata nel bordo =================
a, b = pos(-1.62, -2.75, 2.0), pos(-1.98, -3.05, 3.85); d = (b - a).normalized(); fili([([a, a.lerp(b, .3) + V((.02, 0, 0)), a.lerp(b, .65), b], [.055, .058, .062, .070])], lambda i, t, p: mesc(H('#553c26'), H('#8d6f4e'), np.array(t)), legno_, 8); c = a.lerp(b, .86); lt = pos(1, 0, 0); no = d.cross(lt).normalized(); lt = no.cross(d).normalized()
LA = [(-.52, .30), (-.56, .02), (-.50, -.27), (-.20, -.17), (.16, -.10), (.34, -.04), (.34, .07), (.14, .12), (-.20, .19)]; cs = [c + lt * u + d * v for u, v in LA]; Pm = [c + lt * u + d * v for u, v in ((-.30, .10), (-.30, -.08), (0, .02), (.20, .02))]; me = [np.array(p) for p in cs]; tr = [] # una mandorla scheggiata: il bordo sottile, il mezzo spesso
for z in (1, -1): k = len(me); me += [np.array(p + no * z * s_) for p, s_ in zip(Pm, (.085, .080, .115, .09))]; T_ = [(0, 1, k + 0), (1, 2, k + 1), (0 + 0, k + 0, 8), (1, k + 1, k + 0), (2, 3, k + 1), (3, 4, k + 2), (3, k + 2, k + 1), (k + 1, k + 2, k + 0), (k + 0, k + 2, 8), (8, k + 2, 7), (4, 5, k + 3), (4, k + 3, k + 2), (5, 6, k + 3), (6, 7, k + 3), (7, k + 2, k + 3)]; tr += [t if z > 0 else t[::-1] for t in T_]
vv, ff, cc = [], [], []
for j, t in enumerate(tr): k = len(vv); vv += [me[i] for i in t]; ff.append((k, k + 1, k + 2)); w = mesc(H('#3f444b'), H('#9a9c98'), np.array(((j * .618) % 1) * .9)); cc += [w] * 3
o = maglia(np.array(vv), ff, np.array(cc), selce); fili([giro_corda(c + d * h, lt, no, .11, .13, .022, 0, 9, h * 30) for h in (-.10, -.05, 0, .05, .10)], CORDA, cuoio, 4)
# ================= OSSA INTRECCIATE FRA I RAMI =================
def ossone(a, b, r):
    a, b = V(a), V(b); d = (b - a).normalized(); x = V((0, 0, 1)).cross(d).normalized(); y = d.cross(x); L_ = [([a, a.lerp(b, .12), a.lerp(b, .3), a.lerp(b, .5) + y * .03, a.lerp(b, .7), a.lerp(b, .88), b], [r * 1.25, r * 1.1, r * .8, r * .74, r * .8, r * 1.1, r * 1.25])]; cb = lambda i, t, p: mesc(H('#e9dcc0'), H('#b99e72'), np.array(float(np.clip(.4 + .8 * rum(np.array(p), 2.2, 6), 0, 1)))); fili(L_, cb, avorio, 8)
    for q, s_ in ((a, -1), (b, 1)):
        for z in (-1, 1): palla_o = palla(q + d * (s_ * r * .35) + y * (z * r * .95), (r * 1.25,) * 3, avorio, 9); a_ = palla_o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a_.data.foreach_set('color', np.tile(np.append(H('#e6d8ba'), 1), len(palla_o.data.vertices)))
for g, dg_, h, dh, r in ((-3.5, 15, 1.58, .22, .075), (24, 19, 1.52, -.25, .08), (-34, 17, 2.02, .15, .08), (52, 18, 1.72, .30, .085), (74, 17, 1.05, -.2, .08), (-80, 18, 1.7, .25, .085), (-104, 16, 1.2, -.2, .08), (150, 17, 1.9, .2, .085), (-140, 18, 1.6, .2, .08)):
    ra = lambda h_: 2.35 + 1.40 * sin(min(1, max(0, (h_ - .2) / 2.2)) * 1.45) ** .75 + .16; ossone(su(g, ra(h), h), su(g + dg_, ra(h + dh), h + dh), r)
# ================= LA PELLE APPESA AL BORDO, con la calopsita dipinta come in una grotta =================
SR = [0, .18, .36, .60, 1.0, 1.35, 1.80]; Rr, Rh = [3.34, 3.62, 3.93, 4.02, 4.01, 3.97, 3.90], [2.64, 2.75, 2.64, 2.38, 1.96, 1.60, 1.14]; LP = -.80 # dove sta
def pel(u, v, off=0.0): # u di lato, v dall'alto (.80) al basso (-.90)
    s_ = .80 - v; r = np.interp(s_, SR, Rr) + off + .030 * sin(u * 7 + v * 3) * S01(.4, .9, s_); h = np.interp(s_, SR, Rh) + off * .4 * S01(.5, .2, s_); return np.array(su(math.degrees((LP + u) / 3.95), r, h))
def largo(v): return .53 + .11 * math.exp(-((v - .64) / .13) ** 2) + .15 * math.exp(-((v + .74) / .13) ** 2) - .05 * math.exp(-((v + .05) / .35) ** 2)
nu, nv = 21, 15; PL = np.zeros((nu, nv, 3)); CL = np.zeros((nu, nv, 3)); PI2 = np.zeros_like(PL)
for i in range(nu):
    v = .80 - 1.70 * i / (nu - 1); w = largo(v) * (1 + .05 * sin(i * 2.7))
    for j in range(nv): e = j / (nv - 1) * 2 - 1; vv_ = v - (.07 * (1 - e * e) if i in (0, nu - 1) else 0) * (1 if i else -1); PL[i, j] = pel(e * w, vv_); k = max(float(S01(.72, 1.0, abs(e))), float(S01(.86, 1, abs(v + .05) / .85))); CL[i, j] = mesc(mesc(H('#cbb08a'), H('#ab8a62'), np.array(float(np.clip(.5 + .9 * rum(np.array([e * 2, v * 2.4, 0]), 1.2, 5), 0, 1)))), H('#5a4129'), np.array(k * .85))
foglio(PL, .035, CL, conce)
def dipinto(poly, col, off=.030): # una figura piatta che segue la pelle
    P = []
    for p, q in zip(poly, poly[1:] + poly[:1]): n = max(1, int(math.dist(p, q) / .07)); P += [(p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n) for k in range(n)]
    b = bmesh.new(); vs = [b.verts.new((x, y, 0)) for x, y in P]
    for t in tessellate_polygon([[V((x, y, 0)) for x, y in P]]):
        try: b.faces.new([vs[i] for i in t])
        except ValueError: pass
    for _ in range(3): L_ = [e for e in b.edges if e.calc_length() > .15]; bmesh.ops.subdivide_edges(b, edges=L_, cuts=1); bmesh.ops.triangulate(b, faces=b.faces[:])
    b.normal_update(); b.verts.index_update(); Q2 = np.array([pel(v.co.x, v.co.y, off) for v in b.verts]); F = [tuple(v.index for v in f.verts) for f in b.faces]; b.free(); c0 = pos(0, 1, 0); T_ = []
    for f in F: n = np.cross(Q2[f[1]] - Q2[f[0]], Q2[f[2]] - Q2[f[0]]); T_.append(f if n @ (np.array(c0) + np.array([0, 0, .5])) > 0 else f[::-1])
    k = np.clip(.5 + .8 * rum(Q2, 6, 3), 0, 1); maglia(Q2, T_, mesc(H(col), H(col) * 1.7 + .02, k * .5), conce, False)
def spl(P, n=5): return [(p[0], p[1]) for p in curva([(x, y, 0) for x, y in P + P[:1]], n)][:-1]
sp_ = lambda P: [(x * .88 + .02, y * .86 - .10) for x, y in P]; ROSSO, SCURO = '#8c2a12', '#3a1a0c'
dipinto(sp_(spl([(-.10, .46), (-.22, .40), (-.275, .315), (-.345, .255), (-.265, .235), (-.225, .17), (-.265, .05), (-.24, -.10), (-.13, -.23), (.02, -.31), (.16, -.47), (.25, -.62), (.30, -.60), (.235, -.40), (.16, -.20), (.12, .0), (.06, .20), (.0, .37)], 4)), ROSSO)
for x, y, x2, y2, x3, y3 in ((-.15, .44, -.17, .60, -.09, .74), (-.10, .45, -.08, .60, .01, .71), (-.05, .43, .0, .54, .10, .61)): dipinto(sp_([(x - .022, y), (x2 - .024, y2), (x3, y3), (x2 + .020, y2 - .01), (x + .022, y)]), ROSSO)
dipinto(sp_([(-.135 + .055 * cos(t), .295 + .055 * sin(t)) for t in [i / 12 * TAU for i in range(12)]]), '#e8903a', .036); dipinto(sp_([(-.205 + .020 * cos(t), .345 + .020 * sin(t)) for t in [i / 8 * TAU for i in range(8)]]), '#f0dcb4', .036); dipinto(sp_(spl([(-.05, .10), (.03, .06), (.09, -.08), (.14, -.24), (.05, -.16), (-.04, -.04)], 3)), SCURO, .036)
for x in (-.10, .0): dipinto(sp_([(x - .012, -.24), (x - .02, -.42), (x - .055, -.46), (x + .045, -.46), (x + .012, -.42), (x + .014, -.25)]), SCURO)
def manina(cx, cy, k, g, col): # l'impronta di una mano
    R2 = lambda x, y: (cx + k * (x * cos(g) - y * sin(g)), cy + k * (x * sin(g) + y * cos(g))); dipinto([R2(.075 * cos(t), .080 * sin(t)) for t in [i / 10 * TAU for i in range(10)]], col)
    for a_, l, q in ((-.62, .15, .021), (-.22, .20, .020), (.02, .215, .020), (.26, .195, .019), (1.05, .135, .022)): x, y = sin(a_), cos(a_); dipinto([R2(x * .055 - y * q, y * .055 + x * q), R2(x * l - y * q * .8, y * l + x * q * .8), R2(x * (l + .022), y * (l + .022)), R2(x * l + y * q * .8, y * l - x * q * .8), R2(x * .055 + y * q, y * .055 - x * q)], col)
manina(.33, .30, 1.0, -.15, '#b4471c'); manina(-.36, -.40, .92, .25, SCURO)
for i in range(5): dipinto([(-.10 + i * .115 + .036 * cos(t), -.66 + .05 * sin(t)) for t in [j / 9 * TAU for j in range(9)]], '#b4471c') # le cinque uova
for u in (-.40, 0, .40): a = V(pel(u, .74)); fili([([a + V((0, 0, -.25)), a + V((0, 0, .02)), a + V((0, 0, .15))], [.028, .034, .040])], lambda i, t, p: H('#e6d8ba'), avorio, 6) # tre spilloni d'osso
# ================= LEGACCI DI CUOIO ATTORNO AL BORDO =================
LG = []
for g in (31, 62, -44, -78, 100, 140, -115, -150, 180):
    for k in (-1.5, -.5, .5, 1.5): g2 = g + k * 1.15; LG.append(giro_corda(su(g2, 3.60, 2.26), su(g2, 1, 0).normalized(), V((0, 0, 1)), .36, .40, .034, 0, 10, .3 * k))
fili(LG, CORDA, cuoio, 4); ombre(1.2, .70)
# ================= IL CARTELLO: tre assi legate a due bastoni; l'origine e' a meta' fra le due mani, chi legge sta verso -Y =================
nuova('cartello', 1500); LE = lambda P: mesc(mesc(H('#8a5e36'), H('#c39a63'), np.clip(.5 + .5 * np.sin(P[..., 2] * 190 + 5 * rum(P * np.array([2.2, 1, 1]), 3, 4)), 0, 1) * .8), H('#5d3d20'), S01(.50, .58, np.abs(P[..., 0])) * .5)
for k in range(3): u, v = np.meshgrid(np.linspace(-1, 1, 12), np.linspace(-1, 1, 3), indexing='ij'); z0 = .95 + (1 - k) * .246; P = np.stack([u * (.575 + .022 * sin(k * 4 + 1) + .016 * np.sin(v * 3 + k)), .008 * np.sin(u * 4 + k * 2), z0 + v * (.117 + .006 * np.sin(u * 9 + k * 3))], -1); foglio(P, .042, LE(P), legno_)
bast = lambda i, t, p: mesc(H('#5b3d22'), H('#94683d'), np.array(float(np.clip(.5 + .9 * rum(np.array(p) * 5, 1, 2), 0, 1)))); fili([([V((s * .345 + .010 * sin(z * 5 + s), .048, z)) for z in np.linspace(-.24, 1.24, 9)], [.031, .029, .028, .029, .028, .029, .028, .027, .022]) for s in (-1, 1)], bast, legno_, 8)
fili([([V((s * .345 + q * .062, .02, z - .062)), V((s * .345 + q * .046, -.030, z - .046)), V((s * .345, -.040, z)), V((s * .345 - q * .046, -.030, z + .046)), V((s * .345 - q * .062, .02, z + .062))], [.014] * 5) for s in (-1, 1) for z in (.715, 1.185) for q in (-1, 1)], CORDA, cuoio, 5); fili([giro_corda(V((s * .345, .048, z)), V((1, 0, 0)), V((0, 1, 0)), .036, .036, .010, 0, 8, z * 9) for s in (-1, 1) for z in (-.09, -.06, -.03, 0, .03, .06, .09)], CORDA, cuoio, 4); ombre(.25, .55)
# ================= LA COLLANA E L'OSSO DELLA MAMMA: misure dieci volte le sue, origine come la sua =================
pt = np.load(W + '/petto.npy'); Z0 = .030; NA = 44; an = np.arange(NA) / NA * 2 * pi; hh = .070 + (.106 - .070) * (.5 - .5 * np.cos(an)) ** .8; az = np.arctan2(pt[:, 0], pt[:, 2] - Z0); rd = np.hypot(pt[:, 0], pt[:, 2] - Z0); RG = []
for a_, h_ in zip(an, hh): m = (np.abs((az - a_ + pi) % (2 * pi) - pi) < .30) & (np.abs(pt[:, 1] - h_) < .011); RG.append(np.percentile(rd[m], 85) if m.sum() > 2 else np.nan)
RG = np.array(RG); ok = ~np.isnan(RG); RG = np.interp(np.arange(NA), np.arange(NA)[ok], RG[ok], period=NA)
for _ in range(3): RG = (np.roll(RG, 1) + 2 * RG + np.roll(RG, -1)) / 4
giro_ = lambda a_, off=0.0: (lambda r, h: V((sin(a_) * (r + off), -(Z0 + cos(a_) * (r + off)), h)) * 10)(np.interp(a_ % TAU, an, RG, period=TAU), np.interp(a_ % TAU, an, hh, period=TAU)); print('GIRO', RG.round(4)[::4])
nuova('collana', 1500); fili([([giro_(i / 40 * TAU, .0075 - .010 * (.5 - .5 * cos(i / 40 * TAU)) ** 2) for i in range(41)], [.026] * 41)], CORDA, cuoio, 5); giu = V((0, -.10, -1)).normalized()
perl = (('#a8401c', .062), ('#e9dcc0', .055), ('#2f8f8a', .064)); zan = lambda i, t, p: mesc(H('#f3e9d0'), H('#a5814f'), np.array(float(S01(.35, 0, t)) * .8))
for k in range(-7, 8): # davanti: zanne e perle, la piu' lunga in mezzo
    a_ = k * .165; p = giro_(a_, .0095)
    if k % 2 == 0: L = .46 - .035 * abs(k); f = V((sin(a_), -cos(a_), 0)); P = [p + V((0, 0, .02)), p + giu * L * .35 + f * .035, p + giu * L * .72 + f * .05, p + giu * L + f * .02 + V((.05 * (1 if k >= 0 else -1), 0, 0))]; fili([(P, [.058, .062, .042, .004])], zan, avorio, 7); fili([giro_corda(p + giu * .03, V((cos(a_), sin(a_), 0)), f, .066, .066, .015, 0, 8)], CORDA, cuoio, 4)
    else: c_, r_ = perl[(abs(k) // 2) % 3]; o = palla(p + giu * .02, (r_,) * 3, avorio, 10); a2 = o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a2.data.foreach_set('color', np.tile(np.append(H(c_), 1), len(o.data.vertices)))
nuova('ossicino', 420); c = V((0, -.615, 2.320)); ossone(c + V((-.32, .02, .03)), c + V((.32, -.02, -.02)), .044); fili([giro_corda(c + V((x, 0, 0)), V((0, 1, 0)), V((0, 0, 1)), .055, .066, .013, 0, 8, x * 50) for x in (-.045, -.015, .015, .045)], CORDA, cuoio, 4)
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/nido_antico.blend', compress=True); print('RISULTATO', [(c.name, sum(len(p.vertices) - 2 for o in c.objects if o.type == 'MESH' for p in o.data.polygons)) for c in TUTTE]); sys.stdout.flush()
if 'subito' in sys.argv: sys.exit()
# ================= PROVINO =================
for o in bpy.context.scene.objects:
    if o.type == 'LIGHT': o.hide_render = True
fin = bpy.data.collections.new('finto'); sc.collection.children.link(fin); CO = fin; tornio([(0, 1.80), (1.6, 1.82), (2.5, 1.92), (3.1, 2.22), (3.45, 2.46), (3.75, 2.40), (3.72, 1.9), (3.45, 1.2), (2.95, .55), (2.3, .2)], legno_, lambda r, z, b: H('#5a3c22') * (.6 + .5 * abs(sin(z * 30))), n=48); uo = mat('uovo_f', (.9, .86, .78), .6); [palla(pos(l, .8, 2.45), (.42, .42, .55), uo, 16) for l in (-1.7, -.85, 0, .85, 1.7)]; gr = mat('grigio_f', (.25, .25, .27), .8); palla(pos(0, -1.4, 3.6), (1.0, 1.0, 1.9), gr, 20); palla(pos(0, -1.3, 5.6), (.6, .6, .7), mat('giallo_f', (.8, .65, .1), .8), 20)
ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(ca); sc.camera = ca; so = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); so.data.energy = 3.4; so.data.angle = .12; so.rotation_euler = (.75, -.35, -.55); sc.collection.objects.link(so); wo = sc.world or bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (.55, .60, .70, 1)
sc.render.engine = 'CYCLES'; sc.cycles.samples = 16; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'Standard'; sc.render.threads_mode = 'FIXED'; sc.render.threads = 10
def foto(nome, da, a, fov, w, h, L): 
    for x in TUTTE + [fin]: x.hide_render = x.name not in L
    ca.location = da; d = V(a) - V(da); ca.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); ca.data.sensor_fit = 'VERTICAL'; ca.data.angle = math.radians(fov); sc.render.resolution_x, sc.render.resolution_y = w, h; sc.render.filepath = W + '/' + nome; bpy.ops.render.render(write_still=True)
gi = lambda x, y, z: V((x, -z, y)); foto('nn_fine.png', gi(-7.3, 4.3, 3.5), gi(-.1, 2.85, .05), 62, 390, 760, ('modello_ori_nido', 'finto')); foto('nn_largo.png', gi(-15, 5.2, 7.2), gi(0, 3.2, 0), 42, 760, 620, ('modello_ori_nido', 'finto')); foto('nn_cartello.png', V((-.5, -3, .8)), V((0, 0, .5)), 34, 460, 460, ('modello_ori_cartello',)); foto('nn_collana.png', V((-1.6, -4.2, 2.4)), V((0, -.4, 1.4)), 32, 460, 460, ('modello_ori_collana', 'modello_ori_ossicino'))
