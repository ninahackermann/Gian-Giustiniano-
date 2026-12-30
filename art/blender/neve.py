"""Pista Neve: la calopsita che pattina (berretto e sciarpa di lana), il pupazzo di neve gigante a forma di calopsita, la baita, la palla di neve che rotola con
dentro quello che ha travolto, la lanterna fatta di palle di neve, la seggiola della seggiovia, la porta dei giudici del trampolino.
blender --background --python neve.py -- cartella   (vuole origini.py, scena_jazz.py, terrazza_jazz.py, ballo_jazz.py e pasta.py nella cartella; poi modelli.py)"""
import sys, os
W = sys.argv[sys.argv.index('--') + 1]; O_ = open(W + '/origini.py', encoding='utf-8').read(); exec(O_[:O_.index("# ================= I MICROBI")]); import bmesh
Q_ = open(W + '/pasta.py', encoding='utf-8').read(); exec(Q_[:Q_.index("# ================= IL RIGATONE")])
def nuova(n, tri=99999): global CO; CO = bpy.data.collections.new('modello_nev_' + n); CO['triangoli'] = tri; sc.collection.children.link(CO); TUTTE.append(CO)
pi = math.pi; dopo = lambda k: list(CO.objects)[k:]; G = random.Random(12); H = lambda h: np.array(lin(h)); palla_ = palla
def palla(p, r, m, n=16): return palla_(p, r if hasattr(r, '__len__') else (r, r, r), m, n)
def segna(L, n): [o.__setitem__('pezzo', n) for o in L]
NE, NO, BU = H('#f4f8ff'), H('#b9cfec'), H('#8fb0dc')
def neve_c(p, n, c): t = .5 + .5 * noise.noise(V(p) * 2.2); s = S01(-.55, .35, n.z); return (NO * (1 - s) + NE * s) * (.93 + .09 * t)
neve_m = pitt('neve_m', .86); bruno, brunos = mat('ramo', (.16, .085, .045), .95), mat('ramo_s', (.09, .05, .03), .95)
# ================= LA CALOPSITA CHE PATTINA =================
grigio = mat('n_piuma', (.40, .41, .45), .75)
def lana(ciuffo):
    lt = tinto('lana_t', 'tinta', .95); bi = mat('lana_b', (.93, .93, .95), .95); T3 = np.array((1., 1., 1.))
    u, v = np.meshgrid(np.linspace(0, 1, 11), np.arange(30) / 30 * TAU, indexing='ij'); a = u * 1.16; R0 = Matrix.Rotation(-.34, 3, 'X'); d = np.stack([np.sin(a) * np.cos(v), np.sin(a) * np.sin(v), np.cos(a) * 1.10], -1) @ np.array(R0).T
    P = d * .352 * (1 + .022 * np.cos(v * 15))[..., None] + np.array([0, -.005, 1.665]); maglia(P.reshape(-1, 3), rete(P, False, True), np.broadcast_to(T3, P.shape).reshape(-1, 3), lt, False)
    q = lambda b, r, z: tuple(V((0, -.005, 1.665)) + R0 @ V((r * cos(b), r * sin(b), z))); tubo([q(b, .338, .125 + .012 * sin(b * 15)) for b in [i / 30 * TAU for i in range(30)]], .062, bi, 7, True)
    c = V((0, -.005, 1.665)) + R0 @ V((0, 0, .47)); [palla(tuple(c + V(p) * .085), .062, bi, 7) for p in sfera_f(14)]
    tubo([(.285 * cos(b), .270 * sin(b) - .005, 1.29 + .018 * sin(b * 2)) for b in [i / 24 * TAU for i in range(24)]], .078, lt, 8, True)
    for o in ciuffo: piega(o, 'X', -30, (0, .06, 1.88)); o.data.transform(Matrix.Translation((0, .13, .0)))
    k = len(CO.objects); w, t = np.meshgrid(np.linspace(-1, 1, 4), np.linspace(0, 1, 11), indexing='ij'); P = np.stack([.13 + .10 * w * (1 - .1 * t) + .05 * t, .22 + 1.02 * t, 1.30 + .05 * w - .16 * t * t], -1); foglio(P, .045, np.broadcast_to(T3, P.shape), lt)
    [tubo([(.13 + .05 + .09 * x, 1.23, 1.14 + .05 * x), (.13 + .05 + .10 * x, 1.40, 1.10 + .05 * x)], .013, bi, 4) for x in (-1, -.6, -.2, .2, .6, 1)]; [tubo([(.13 - .10 + .05 * f, .22 + 1.02 * f, 1.30 - .05 - .16 * f * f + .036), (.13 + .10 + .05 * f, .22 + 1.02 * f, 1.35 - .16 * f * f + .036)], .020, bi, 5) for f in (.55, .68, .81)]; perno('sciarpa', (.10, .22, 1.30), dopo(k))
    for s, n in ((-1, 'gamba_d'), (1, 'gamba_s')): k = len(CO.objects); box(s * .16 - .013, s * .16 + .013, -.27, .17, -.115, -.055, cromo, .006); [box(s * .16 - .02, s * .16 + .02, y - .03, y + .03, -.07, .02, cromo, .004) for y in (-.16, .06)]; tubo([(s * .16, -.27, -.085), (s * .16, -.30, -.04)], .013, cromo, 5); tubo([(s * .16, 0, .30), (s * .16, 0, .38)], [.085, .08], bi, 9); segna(dopo(k), n)
calopsita('pattina', grigio, chiaro, lana); CO['triangoli'] = 4200
# ================= IL PUPAZZO DI NEVE =================
nuova('pupazzo', 9000); fondi([palla((0, 0, 1.36), (1.55, 1.48, 1.42), neve_m, 40), palla((0, -.04, 3.22), (1.06, 1.03, 1.02), neve_m, 34), palla((0, 1.35, .62), (.62, .95, .40), neve_m, 20), palla((0, 2.15, .50), (.46, .70, .24), neve_m, 18), palla((-.62, -1.05, .20), (.46, .60, .26), neve_m, 16), palla((.62, -1.05, .20), (.46, .60, .26), neve_m, 16)], .085, lambda p, n, c: neve_c(p, n, c) * (1 - .16 * math.exp(-((p.z - 2.42) / .20) ** 2)), 4, neve_m, 3)
car = lambda q, n, c: H('#f07a1c') * (.80 + .28 * (.5 + .5 * sin(q.y * 26 + q.z * 9))); cm = mat('carota', tuple(H('#ee7418')), .7); tubo(curva([(0, -.88, 3.34), (0, -1.42, 3.36), (0, -1.86, 3.14), (0, -2.02, 2.74)], 5), [.33, .335, .325, .315, .30, .285, .265, .24, .215, .185, .155, .12, .085, .055, .03, .008], cm, 14); [tubo([(.32 * cos(a) * f, -.90 - g_, 3.35 + .30 * sin(a) * f) for a in [i / 10 * TAU for i in range(4, 12)]], .012, mat('carota_s', tuple(H('#b4500c')), .8), 4) for g_, f in ((.16, 1.03), (.34, 1.03), (.55, .98))]
for s in (-1, 1): palla((s * .84, -.55, 3.02), (.27, .23, .25), mat('mandarino', tuple(H('#ff8a1e')), .45, 0, .3), 18); [palla((s * .84 + .12 * cos(a), -.55 - .21, 3.02 + .12 * sin(a)), .010, mat('mand_s', tuple(H('#d96a0c')), .6), 5) for a in range(6)]; icos((s * .46, -.93, 3.56), .145, mat('carbone', (.018, .018, .022), .35)); palla((s * .43, -1.03, 3.62), .028, bianco, 6)
for i in range(3): icos((0, -1.47 + .05 * abs(i - 1), .92 + i * .46), .115, mat('carbone', (.018, .018, .022), .35))
ago = mat('ago', tuple(H('#2c5a34')), .85); ago2 = mat('ago2', tuple(H('#4a8048')), .85)
def frasca(P, L, m2, d=26): # un rametto d'abete: il legno e i suoi aghi
    C = curva(P, 6); tubo(C, [.040 * (1 - .75 * i / (len(C) - 1)) for i in range(len(C))], bruno, 6)
    for i in range(d): t = (i + 1.5) / (d + 1); j = min(len(C) - 2, int(t * (len(C) - 1))); p = V(C[j]).lerp(V(C[j + 1]), t * (len(C) - 1) - j); v = (V(C[j + 1]) - V(C[j])).normalized(); o = v.orthogonal().normalized(); o.rotate(Matrix.Rotation(i * 2.4, 3, v)); q = p + (o * .82 + v * .62) * L * (1 - .5 * t) * (.8 + .4 * G.random()); tubo([p, p.lerp(q, .5) + V((0, 0, .01)), q], [.017, .021, .004], ago if i % 3 else m2, 4)
k = len(CO.objects)
for i in range(6): frasca([(0, -.30 + i * .20, 4.10 - i * .035), (0, -.24 + i * .30, 4.74 - i * .08), (.03 * (i % 2), .10 + i * .40, 5.20 - i * .17)], .34, ago2, 30)
perno('cresta', (0, .1, 4.1), dopo(k))
for s, n in ((-1, 'ala_d'), (1, 'ala_s')):
    k = len(CO.objects); fondi([palla((s * 1.62, 0, 2.06), (.56, .30, .34), neve_m, 18), palla((s * 2.10, -.02, 2.34), (.42, .25, .28), neve_m, 16)], .07, neve_c, 4, neve_m, 2)
    for i in range(5): a = 1.18 - i * .34; tubo(curva([(s * 2.22, -.02, 2.40), (s * (2.22 + .72 * cos(a)), -.03, 2.40 + .72 * sin(a)), (s * (2.22 + 1.42 * cos(a - .06)), .02, 2.40 + 1.42 * sin(a - .06) - .05)], 4), [.055, .052, .048, .044, .040, .034, .028, .020, .010], bruno, 6); tubo([(s * (2.22 + .8 * cos(a)), -.03, 2.40 + .8 * sin(a)), (s * (2.22 + 1.10 * cos(a + .32)), -.03, 2.40 + 1.10 * sin(a + .32))], [.026, .008], brunos, 5)
    perno(n, (s * 1.25, 0, 2.02), dopo(k))
R_ = H('#c8241c'); B_ = H('#f6efe2'); u, v = np.meshgrid(np.arange(14) / 14 * TAU, np.linspace(0, TAU, 61)[:-1], indexing='ij'); rr = 1.02 + .20 * np.cos(u); P = np.stack([rr * np.cos(v), rr * np.sin(v) * .98 - .03, 2.44 + .20 * np.sin(u) + .03 * np.sin(v * 3)], -1); st = (np.floor(v / TAU * 20) % 2)[..., None]; C = (R_ * st + B_ * (1 - st)) * (.88 + .12 * np.cos(v * 60 + np.sin(u) * 2))[..., None]; lm = pitt('lana_p', .95); maglia(P.reshape(-1, 3), rete(P, True, True), C.reshape(-1, 3), lm, True)
k = len(CO.objects); w, t = np.meshgrid(np.linspace(-1, 1, 7), np.linspace(0, 1, 40), indexing='ij'); P = np.stack([.62 + .27 * w + .16 * t, -1.10 - .34 * np.sin(t * 1.9) - .10 * t, 2.40 - 1.55 * t], -1); st = (np.floor(t * 9.99) % 2)[..., None]; foglio(P, .10, (R_ * (1 - st) + B_ * st) * (.90 + .10 * np.cos(w * 14))[..., None], lm); [tubo([(.78 + .27 * x, -1.52, .86), (.80 + .30 * x, -1.54, .60)], .030, mat('lana_b', (.93, .93, .95), .95), 5) for x in np.linspace(-1, 1, 9)]; perno('sciarpa', (.62, -1.08, 2.42), dopo(k))
# ================= LA BAITA =================
nuova('baita', 5200); tro = lambda p, n, c: (H('#8a5a34') * (.62 + .5 * (.5 + .5 * noise.noise(V((p.x * .7, p.y * .7, p.z * 7))))) if abs(p.z) < 99 else H('#8a5a34')); lg = pitt('tronchi', .9); pt = pitt('sasso', .95)
def col(o, f, m): # colora un pezzo punto per punto
    me = o.data; me.materials.clear(); me.materials.append(m); a = me.color_attributes.get('Col') or me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); [setattr(a.data[i], 'color', (*[float(x) for x in f(v.co, v.normal, None)], 1)) for i, v in enumerate(me.vertices)]; return o
fondi([box(-4.2, 4.2, -3.5, 3.5, -1.2, 1.05, pt, .2)], .30, lambda p, n, c: H('#6f7078') * (.62 + .62 * (.5 + .5 * noise.noise(V(p) * 1.9)) + .25 * noise.noise(V(p) * 5)), 4, pt, 1)
for i in range(8):
    z = 1.20 + i * .36
    for y in (-3.3, 3.3): col(tubo([(x, y, z) for x in np.linspace(-4.35, 4.35, 5)], .20, lg, 8), tro, lg)
    for x in (-3.95, 3.95): col(tubo([(x, y, z + .18) for y in np.linspace(-3.7, 3.7, 4)], .20, lg, 8), tro, lg)
for y in (-3.28, 3.28): sagoma([(-3.95, 4.05), (3.95, 4.05), (0, 6.9)], y - .10, y + .10, mat('assi_b', tuple(H('#6d4326')), .92), .02); [box(x - .02, x + .02, y - .13, y + .13, 4.05, 4.05 + 2.85 * (1 - abs(x) / 3.95) - .1, mat('riga_b', tuple(H('#3c2212')), .95), 0) for x in np.arange(-3.3, 3.4, .55)]
ti = math.atan2(2.95, 4.05); tetto = mat('tetto', tuple(H('#4a2c1a')), .92); L_ = math.hypot(2.95, 4.05) + 1.25; S_ = []
for s in (-1, 1):
    M_ = Matrix.Translation((0, 0, 7.02)) @ Matrix.Rotation(s * ti, 4, 'Y'); o = box(0 if s > 0 else -L_, L_ if s > 0 else 0, -4.7, 4.7, -.16, .0, tetto, .02); o.data.transform(M_); q = box(0 if s > 0 else -L_ - .10, L_ + .10 if s > 0 else 0, -4.85, 4.85, .0, .62, neve_m, .1); q.data.transform(M_); S_.append(q)
fondi(S_, .20, lambda p, n, c: neve_c(p, n, c) * (.97 + .05 * noise.noise(V(p) * .8)), 5, neve_m, 5)
for s in (-1, 1):
    for i in range(19): y = -4.6 + i * .51 + .1 * G.random(); l = .22 + .62 * G.random() ** 2; x = s * L_ * cos(ti) * 1.005; z = 7.02 - L_ * sin(ti); tubo([(x, y, z + .06), (x, y, z - l * .5), (x, y, z - l)], [.055, .035, .004], mat('ghiacciolo', tuple(H('#cfe6fa')), .12, 0, .8), 5)
lu = mat('finestra', tuple(H('#ffb347')), .5, em=2.6); te = mat('telaio', tuple(H('#efe6d6')), .7); im = mat('imposta', tuple(H('#2f6b4a')), .85)
def finestra(x, y, z, a, w=.62, h=.70):
    k = len(CO.objects); box(-w, w, -.06, .06, -h, h, lu, 0); [box(-w - .09, w + .09, -.12, .10, q - .07, q + .07, te, .01) for q in (-h, h)]; [box(q - .07, q + .07, -.12, .10, -h, h, te, .01) for q in (-w, w)]; box(-.035, .035, -.10, .0, -h, h, te, 0); box(-w, w, -.10, .0, -.035, .035, te, 0)
    [box(s * (w + .10) if s > 0 else -w - .10 - .48, w + .10 + .48 if s > 0 else -w - .10, -.12, -.03, -h, h, im, .01) for s in (-1, 1)]; [sagoma([(s * (w + .34) + .11 * dx, dz) for dx, dz in ((0, -.14), (1, .02), (.8, .13), (.35, .14), (0, .05), (-.35, .14), (-.8, .13), (-1, .02))], -.135, -.115, te, 0) for s in (-1, 1)]; palla((0, -.16, -h + .02), (w + .10, .13, .10), neve_m, 10); [o.data.transform(Matrix.Translation((x, y, z)) @ Matrix.Rotation(a, 4, 'Z')) for o in dopo(k)]
finestra(-2.05, -3.52, 2.55, 0); finestra(2.05, -3.52, 2.55, 0); finestra(0, -3.42, 5.12, 0, .5, .55); [finestra(s * 4.18, y, 2.55, s * pi / 2) for s in (-1, 1) for y in (-1.5, 1.5)]; finestra(-1.6, 3.52, 2.55, pi); finestra(1.6, 3.52, 2.55, pi)
box(-.62, .62, -3.60, -3.42, 1.0, 3.12, mat('porta_b', tuple(H('#7c2a20')), .8), .03); tubo([(.34 * cos(a), -3.68, 2.35 + .34 * sin(a)) for a in [i / 20 * TAU for i in range(20)]], .085, ago, 6, True); [palla((.34 * cos(a), -3.77, 2.35 + .34 * sin(a)), .045, mat('bacca', tuple(H('#d42a20')), .4), 6) for a in range(6)]; box(-1.3, 1.3, -4.6, -3.45, .72, .98, mat('assi_b', tuple(H('#6d4326')), .92), .02); fondi([box(-1.4, 1.4, -5.3, -4.4, .1, .62, neve_m, .1)], .16, neve_c, 4, neve_m, 2)
[box(x - .09, x + .09, -4.55, -4.40, 3.95, 4.85, mat('assi_c', tuple(H('#8a5530')), .9), .01) for x in np.arange(-2.6, 2.7, .30)]; box(-2.8, 2.8, -4.62, -4.36, 4.82, 4.94, mat('assi_b', tuple(H('#6d4326')), .92), .02); box(-2.8, 2.8, -4.60, -3.3, 3.84, 3.97, mat('assi_b', tuple(H('#6d4326')), .92), .02); palla((0, -4.50, 4.97), (2.75, .15, .10), neve_m, 14); [tubo([(s * 2.7, -4.48, 3.9), (s * 2.7, -4.48, 5.05)], .09, mat('assi_c', tuple(H('#8a5530')), .9), 7) for s in (-1, 1)]
box(1.5, 2.6, .5, 1.6, 5.2, 8.1, mat('camino', tuple(H('#6b6a70')), .95), .06); palla((2.05, 1.05, 8.16), (.72, .72, .26), neve_m, 14)
# ================= LA PALLA DI NEVE =================
nuova('palla', 2600); fondi([palla((0, 0, 0), (1, .97, .98), neve_m, 34)], .075, lambda p, n, c: neve_c(p, V((0, 0, .2 + .5 * noise.noise(V(p) * 1.3))), c) * (.90 + .16 * noise.noise(V(p) * 3)), 4, neve_m, 1)
def fuori(d): d = V(d).normalized(); return d, d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
def attacca(k, d, r=.9): v, M_ = fuori(d); [o.data.transform(Matrix.Translation(v * r) @ M_) for o in dopo(k)]
rs_ = mat('sci', tuple(H('#d23a2c')), .35, 0, .5); k = len(CO.objects); foglio(np.stack([np.stack([np.full(12, w), np.zeros(12), np.linspace(-.5, 1.25, 12)], -1) + np.stack([np.zeros(12), -.45 * np.clip(np.linspace(-.5, 1.25, 12) - .85, 0, 1) ** 1.4, np.zeros(12)], -1) for w in (-.085, .085)]), .03, np.broadcast_to(H('#d23a2c'), (2, 12, 3)), pitt('sci_c', .35, .5)); attacca(k, (.7, -.5, .55), .75)
k = len(CO.objects); tubo([(0, 0, -.3), (0, 0, .95)], .022, cromo, 6); tubo([(.10 * cos(a), .10 * sin(a), .80) for a in [i / 12 * TAU for i in range(12)]], .013, brunos, 4, True); attacca(k, (-.85, -.2, .5), .8)
k = len(CO.objects)
for s in (-1, 1): tubo(curva([(s * .15, 0, -.1), (s * .16, .03, .30), (s * .17, -.02, .46)], 4), .045, guancia, 8); [tubo([(s * .17, -.02, .46), (s * .17 + .13 * sin(a), -.02 - .15 * cos(a), .52)], [.035, .018], guancia, 6) for a in (-.7, 0, .7, pi)]
attacca(k, (-.15, -.75, -.60), .92); perno('zampe', tuple(V((-.15, -.75, -.60)).normalized() * .9), dopo(k)); k = len(CO.objects); [tubo(curva([(0, .02 * i, 0), (.03, .05 + .05 * i, .26), (.02, .16 + .08 * i, .46 - .05 * i)], 4), [.05, .055, .055, .05, .045, .036, .026, .014, .005], giallo, 6) for i in range(4)]; attacca(k, (.35, .72, -.45), .92)
k = len(CO.objects); disco((0, 0, .04), .30, .05, mat('capp', tuple(H('#2b4a8c')), .9), 'z', 18); palla((0, 0, .14), (.20, .20, .18), mat('capp', tuple(H('#2b4a8c')), .9), 12); attacca(k, (.1, .35, .92), .93); k = len(CO.objects); frasca([(0, 0, -.1), (.03, 0, .3), (.10, .02, .62)], .16, ago2, 14); attacca(k, (-.55, .75, .25), .92)
# ================= LA LANTERNA di palle di neve =================
nuova('lanterna', 1500); lz = [(.62, .13, 10), (.53, .37, 9), (.42, .60, 7), (.28, .82, 5), (0, 1.04, 1)]; pl = pitt('palline', .9)
for j, (r, z, n) in enumerate(lz): # la luce scalda le palline dalla parte di dentro
    for i in range(n): a = (i + (j % 2) * .5) / n * TAU; d = V((-cos(a), -sin(a), -.25)).normalized() if r else V((0, 0, -1)); col(palla((r * cos(a), r * sin(a), z), .163, neve_m, 8), lambda p, nn, c, d=d: mesc(H('#e6eefc'), H('#ff9434'), S01(-.35, .75, V(nn).dot(d))), pl)
palla((0, 0, .34), (.36, .36, .36), mat('fiamma_l', tuple(H('#ff9a2e')), .6, em=4.5), 10); palla((0, 0, .74), (.17, .17, .22), mat('fiamma_l', tuple(H('#ff9a2e')), .6, em=4.5), 8)
# ================= LA SEGGIOLA (il perno e' la morsa sul cavo) =================
nuova('seggiola', 900); ac = mat('acciaio_n', (.52, .55, .60), .35, 1); tubo(curva([(0, 0, .1), (.10, 0, -.5), (1.25, .15, -1.3), (1.25, .32, -2.5)], 5), .06, ac, 7); box(-.14, .14, -.22, .22, -.02, .22, mat('morsa', (.10, .11, .13), .5), .03); [tubo(curva([(s * 1.25, .35, -2.5), (s * 1.25, .40, -3.15), (s * 1.25, -.55, -3.22)], 5), .05, ac, 6) for s in (-1, 1)]; tubo([(-1.25, .35, -2.5), (1.25, .35, -2.5)], .05, ac, 6)
[box(-1.22, 1.22, y, y + .20, -3.19, -3.12, mat('assi_c', tuple(H('#8a5530')), .9), .01) for y in (-.52, -.26, .0, .24)]; [box(-1.22, 1.22, .40, .46, z, z + .17, mat('assi_c', tuple(H('#8a5530')), .9), .01) for z in (-2.98, -2.74)]; palla((0, 0, .26), (.16, .24, .07), neve_m, 8); palla((0, .40, -2.46), (1.2, .10, .06), neve_m, 10)
# ================= LA PORTA DEI GIUDICI =================
nuova('porta', 5200); tr = lambda A, B, r: col(tubo([V(A).lerp(V(B), i / 4) for i in range(5)], r, lg, 9), tro, lg)
for s in (-1, 1):
    for x, y in ((15.6, -1.4), (18.4, -1.4), (15.6, 1.4), (18.4, 1.4)): tr((s * x, y, -3), (s * (x - (x - 17) * .25), y * .8, 9.2), .34)
    for z in (1.2, 4.2, 7.2): tr((s * 15.5, -1.4, z), (s * 18.5, -1.4, z), .17); tr((s * 15.5, 1.4, z), (s * 18.5, 1.4, z), .17)
    tr((s * 15.6, -1.5, 1.2), (s * 18.3, -1.5, 4.2), .13); tr((s * 18.3, -1.5, 4.2), (s * 15.7, -1.5, 7.2), .13); fondi([palla((s * 17, 0, -.4), (3.4, 3.0, 1.3), neve_m, 20)], .30, neve_c, 4, neve_m, 1); palla((s * 17, 0, 9.55), (1.9, 1.75, .42), neve_m, 18)
for y in (-1.2, 1.2): tr((-18.2, y, 8.2), (18.2, y, 8.2), .36)
[box(x, x + .92, -1.35, 1.35, 8.5, 8.68, mat('assi_b', tuple(H('#6d4326')), .92), .02) for x in np.arange(-15.4, 15.0, .98)]; box(-9.6, 9.6, -1.72, -1.50, 8.35, 10.0, mat('banco', tuple(H('#1f4f9c')), .7), .04); box(-9.8, 9.8, -1.80, -1.40, 9.98, 10.14, mat('assi_c', tuple(H('#8a5530')), .9), .03)
[tubo([(-9.6 + i * 1.2 + .15, -1.74, 8.42), (-9.6 + i * 1.2 + .6, -1.74, 9.0), (-9.6 + i * 1.2 + 1.05, -1.74, 8.42)], .05, bianco, 5) for i in range(16)]; [tr((x, 1.3, 8.6), (x, 1.3, 12.6), .16) for x in (-9.4, 0, 9.4)]; tr((-9.8, 1.3, 12.6), (9.8, 1.3, 12.6), .16); q = box(-10.3, 10.3, -1.9, 1.9, 12.6, 13.1, neve_m, .1); q.data.transform(Matrix.Translation((0, 0, 12.7)) @ Matrix.Rotation(-.12, 4, 'X') @ Matrix.Translation((0, 0, -12.7))); fondi([q], .22, neve_c, 4, neve_m, 3); q = box(-10.1, 10.1, -1.7, 1.75, 12.42, 12.58, tetto, .02); q.data.transform(Matrix.Translation((0, 0, 12.7)) @ Matrix.Rotation(-.12, 4, 'X') @ Matrix.Translation((0, 0, -12.7)))
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/neve.blend', compress=True); print('RISULTATO modelli', len(TUTTE)); sys.stdout.flush()
