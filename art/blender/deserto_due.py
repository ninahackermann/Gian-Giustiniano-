"""Pista Deserto, seconda mano: la giara gigante in cui si entra col kart, i vasi da rompere e il coccio che ne resta, lo scarabeo che spinge la palla di sabbia
camminando all'indietro, la palla con cio' che ha raccolto per strada, la lampada d'ottone. Disegni originali del gioco.
blender --background --python deserto_due.py -- cartella   (vuole origini.py, scena_jazz.py e pasta.py nella cartella; poi modelli.py).  SOLO="vaso_a scarabeo" ne rifa' qualcuno"""
import sys, os
W = sys.argv[sys.argv.index('--') + 1]; O_ = open(W + '/origini.py', encoding='utf-8').read(); exec(O_[:O_.index("# ================= I MICROBI")]); import bmesh
Q_ = open(W + '/pasta.py', encoding='utf-8').read(); exec(Q_[:Q_.index("# ================= IL RIGATONE")]); SOLO = os.environ.get('SOLO', '').split(); fai = lambda n: not SOLO or n in SOLO
def nuova(n, tri=99999): global CO; CO = bpy.data.collections.new('modello_sab_' + n); CO['triangoli'] = tri; sc.collection.children.link(CO); TUTTE.append(CO)
pi = math.pi; dopo = lambda k: list(CO.objects)[k:]; H = lambda h: np.array(lin(h)); palla_ = palla
def palla(p, r, m, n=16): return palla_(p, r if hasattr(r, '__len__') else (r, r, r), m, n)
def tinta_(o, f): # un colore per ogni punto: f(posizione, normale) o un colore solo
    me = o.data; a = me.color_attributes.get('Col') or me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); [setattr(a.data[i], 'color', (*[float(min(1, max(0, x))) for x in (f(v.co, v.normal) if callable(f) else f)], 1)) for i, v in enumerate(me.vertices)]; return o
cotta, smalto, ottone = pitt('cotta', .60), pitt('smalto', .24, .8), pitt('ottone', .26, .9); ottone.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .85
TERRA, TERRB, NERO, CREMA, TURC, SAB, OCRA_, GUANCIA = H('#bd6a41'), H('#94482a'), H('#35201b'), H('#ead3a4'), H('#2f8b86'), H('#e2b478'), H('#d49a40'), H('#d8742f')
grana = lambda p, f=1.1, s=0: float(rum(np.array([[p[0], p[1], p[2]]]), f, s)[0])

# ================= LA GIARA: lunga 52 metri, coricata, mezza sepolta; si entra dalla bocca (+Y) e si esce dal fondo rotto (-Y). z = 0 e' la strada =================
ZC = 2.1; GR = [(27.0, 5.42), (26.8, 5.86), (26.2, 6.05), (25.6, 5.86), (25.3, 5.18), (22, 4.98), (18, 4.92), (16, 5.02), (13, 5.45), (10, 6.10), (7, 6.75), (3.5, 7.26), (0, 7.52), (-3.5, 7.60), (-7, 7.46), (-11, 7.06), (-15, 6.46), (-19, 5.80), (-23, 5.18), (-27, 4.70)]
gy, gr = np.array([q[0] for q in GR])[::-1], np.array([q[1] for q in GR])[::-1]; Ro = lambda y: np.interp(y, gy, gr); spes = lambda y: .46 + .30 * S01(25.0, 26.2, y)
FASCE = [(99, 26.62, NERO), (26.62, 25.78, TERRA), (25.78, 25.42, NERO), (25.42, 24.95, CREMA), (24.95, 17.05, TERRA), (17.05, 16.55, NERO), (16.55, 16.10, CREMA), (16.10, 15.65, NERO), (15.65, 8.45, CREMA), (8.45, 7.95, NERO), (7.95, 7.30, TURC), (7.30, 6.85, NERO), (6.85, -1.30, TERRA), (-1.30, -1.75, NERO), (-1.75, -2.35, CREMA), (-2.35, -2.85, NERO), (-2.85, -6.60, CREMA), (-6.60, -7.10, NERO), (-7.10, -11.4, TERRA), (-11.4, -13.6, NERO), (-13.6, -14.0, CREMA), (-14.0, -99, TERRA)]
def fascia(y): return next(c for a, b, c in FASCE if b <= y <= a)
def giara():
    nuova('giara', 26000); NT = 50; th = np.radians(np.linspace(-37, 217, NT + 1)); Y = [27.0, 26.7, 26.2, 25.7]
    for a, b, c in FASCE: Y += [y for q in (a, b) if -26 < q < 26 for y in (q + .015, q - .015)]
    Y = sorted(set(round(y, 3) for y in Y), reverse=True); Z = [Y[0]]
    for y in Y[1:]: n = max(1, math.ceil((Z[-1] - y) / 1.25)); Z += [Z[-1] + (y - Z[-1]) * (i + 1) / n for i in range(n)]
    while Z[-1] > -25: Z.append(Z[-1] - 1.0)
    Y = np.array(Z); nr = len(Y); TT, YY = np.meshgrid(th, Y, indexing='ij'); rr = np.random.default_rng(11)
    denti = np.interp(np.arange(NT + 1), np.arange(0, NT + 3, 2), rr.uniform(-1, 1, len(np.arange(0, NT + 3, 2)))) + .35 * rr.uniform(-1, 1, NT + 1) # il fondo e' rotto a denti
    YY = YY + (denti[:, None] * 2.3 + 1.2 * np.sin(th * 3)[:, None]) * S01(-19.5, -25, YY)
    # tre buchi: dove manca un pezzo, entra il sole
    B = [(math.radians(66), -9.2, 2.3, 1.9), (math.radians(121), 1.6, 1.7, 1.5), (math.radians(82), 12.4, 1.4, 1.7)]; cT, cY = (th[:-1] + th[1:]) / 2, (Y[:-1] + Y[1:]) / 2; via = np.zeros((NT, nr - 1), bool)
    for t0, y0, a, b in B: d = np.hypot((cT[:, None] - t0) * Ro(cY)[None] / a, (cY[None] - y0) / b); via |= d < 1 + .22 * rum(np.stack([np.broadcast_to(cT[:, None], d.shape) * 5, np.broadcast_to(cY[None], d.shape), d * 0], -1), .8, 4)
    toc = np.zeros((NT + 1, nr), bool); toc[:-1, :-1] |= via; toc[1:, :-1] |= via; toc[:-1, 1:] |= via; toc[1:, 1:] |= via; TT = TT + toc * rr.uniform(-.034, .034, TT.shape); YY = YY + toc * rr.uniform(-.26, .26, YY.shape)
    amm = .05 * rum(np.stack([np.cos(TT) * 4, YY * .35, np.sin(TT) * 4], -1), .7, 2) # tornita a mano
    def pelle(R): return np.stack([R * np.cos(TT), YY, ZC + R * np.sin(TT)], -1)
    PO, PI = pelle(Ro(YY) + amm), pelle(Ro(YY) - spes(YY) + amm); n = (NT + 1) * nr; F = [tuple(q) for i, q in enumerate(rete(PO)) if not via.ravel()[i]]
    base = np.stack([fascia(y) for y in Y]); g1 = rum(PO, .45, 1); g2 = rum(PO, 1.9, 2); lava = S01(.10, .62, g1 * .7 + g2 * .5)[..., None]; CO_ = np.broadcast_to(base[None], PO.shape) * (1 + .10 * g2[..., None] + .10 * g1[..., None]); CO_ = CO_ * (1 - .34 * lava) + TERRA * .34 * lava # la pittura si e' consumata
    sab = (S01(1.7, -.3, PO[..., 2] + .7 * g1) * .85)[..., None]; CO_ = CO_ * (1 - sab) + SAB * sab
    gi = rum(PI, .5, 5); CI = np.broadcast_to(TERRA * 1.02, PI.shape) * (1 + .13 * gi[..., None] + .06 * np.sin(PI[..., 1] * 2.1)[..., None]); s2 = (S01(1.3, -.2, PI[..., 2] + .6 * gi))[..., None]; CI = CI * (1 - s2) + SAB * .92 * s2
    maglia(np.concatenate([PO.reshape(-1, 3), PI.reshape(-1, 3)]), F + [tuple(np.array(q)[::-1] + n) for q in F], np.concatenate([CO_.reshape(-1, 3), CI.reshape(-1, 3)]), cotta, False)
    # lo spessore: alla bocca, al fondo e attorno ai buchi (terracotta viva, spigoli netti)
    piene = ~via; V_, F_ = [], []
    def bordo(i0, j0, i1, j1, dentro): # dal lato (i0,j0)-(i1,j1): dentro = +1 se il pieno sta a sinistra
        k = len(V_); V_.extend([PO[i0, j0], PO[i1, j1], PI[i1, j1], PI[i0, j0]]); F_.append((k, k + 1, k + 2, k + 3) if dentro > 0 else (k + 3, k + 2, k + 1, k))
    for i in range(NT):
        if piene[i, 0]: bordo(i, 0, i + 1, 0, -1)
        if piene[i, -1]: bordo(i, nr - 1, i + 1, nr - 1, 1)
        for j in range(1, nr - 1):
            if piene[i, j] != piene[i, j - 1]: bordo(i, j, i + 1, j, 1 if piene[i, j - 1] else -1)
    for j in range(nr - 1):
        for i in range(1, NT):
            if piene[i, j] != piene[i - 1, j]: bordo(i, j, i, j + 1, -1 if piene[i - 1, j] else 1)
    V_ = np.array(V_); giro_ = np.repeat(np.arange(len(V_) // 4), 4); ling = np.where((giro_ % 3 < 2)[:, None], CREMA * .96, NERO * 1.15); o = maglia(V_, F_, np.where((V_[:, 1:2] > 26), ling * (1 + .12 * rum(V_, 1.6, 9)[:, None]), TERRB * 1.25 + .10 * rum(V_, 2.2, 8)[:, None] * TERRB), cotta, False); [setattr(p, 'use_smooth', False) for p in o.data.polygons]
    # ---- la pittura: figure piatte stese sulla pelle ----
    PV, PF, PC = [], [], []
    def dipinto(P, t0, y0, C, su=.05, passo=.8): # P: (a: metri attorno, b: metri verso la bocca)
        b = bmesh.new(); b.faces.new([b.verts.new((float(p[0]), float(p[1]), 0)) for p in P]); q = np.array([[float(x) for x in p] for p in P])
        for ax in (0, 1):
            for x in np.arange(q[:, ax].min() + passo, q[:, ax].max() - .02, passo): bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=(x, 0, 0) if ax == 0 else (0, x, 0), plane_no=(1, 0, 0) if ax == 0 else (0, 1, 0))
        bmesh.ops.triangulate(b, faces=b.faces[:]); b.verts.index_update(); v = np.array([x.co[:] for x in b.verts]); T = np.array([[x.index for x in f.verts] for f in b.faces]); b.free()
        t = t0 + v[:, 0] / float(Ro(y0)); y = y0 + v[:, 1]; ok = np.ones(len(T), bool)
        for h0, y1, a, bb in B: # niente pittura dove il pezzo manca
            m = v[T].mean(1); d = np.hypot((t0 + m[:, 0] / float(Ro(y0)) - h0) * float(Ro(y1)) / a, (y0 + m[:, 1] - y1) / bb); ok &= d > 1.16
        T = T[ok]; r = Ro(y) + su; p = np.stack([r * np.cos(t), y, ZC + r * np.sin(t)], -1); a_, b_, c_ = p[T[:, 0]], p[T[:, 1]], p[T[:, 2]]; w = np.cross(b_ - a_, c_ - a_); m = (a_ + b_ + c_) / 3; fuori = m[:, 0] * w[:, 0] + (m[:, 2] - ZC) * w[:, 2] < 0; T[fuori] = T[fuori][:, ::-1]
        k = sum(map(len, PV)); g = rum(p, .45, 1) * .7 + rum(p, 1.9, 2) * .5; l = (S01(.10, .62, g) * .34)[:, None]; s_ = (S01(1.7, -.3, p[:, 2]) * .85)[:, None]; c = np.asarray(C) * (1 - l) + TERRA * l; PV.append(p); PF.extend(tuple(int(x) + k for x in f) for f in T); PC.append(c * (1 - s_) + SAB * s_)
    def chiusa(P, n=4): # la stessa linea, morbida
        P = [np.array(p, float) for p in P]; N = len(P); return [.5 * (2 * P[i] + (P[(i + 1) % N] - P[i - 1]) * t + (2 * P[i - 1] - 5 * P[i] + 4 * P[(i + 1) % N] - P[(i + 2) % N]) * t * t + (3 * P[i] - P[i - 1] - 3 * P[(i + 1) % N] + P[(i + 2) % N]) * t ** 3) for i in range(N) for t in [k / n for k in range(n)]]
    cer = lambda x, y, r, n=14: [(x + r * cos(k / n * TAU), y + r * sin(k / n * TAU)) for k in range(n)]
    def calopsita_(t0, y0, k, v): # figura nera, di profilo; v = 1 guarda verso +a
        Q = lambda L: [(v * a * k, b * k) for a, b in L]
        dipinto(Q(chiusa([(.47, .655), (.40, .73), (.36, .80), (.27, .865), (.15, .83), (.08, .71), (-.03, .50), (-.17, .27), (-.42, -.06), (-.60, -.30), (-.50, -.33), (-.30, -.13), (-.08, .03), (.10, .01), (.29, .12), (.385, .32), (.37, .52), (.395, .60)])), t0, y0, NERO, .05)
        for a, b, c_, d in ((.27, .84, .04, 1.17), (.21, .845, -.05, 1.07), (.15, .82, -.10, .96)): dipinto(Q(chiusa([(a + .05, b), ((a + c_) / 2 + .07, (b + d) / 2 + .03), (c_, d), ((a + c_) / 2 - .02, (b + d) / 2 - .03), (a - .05, b - .02)], 3)), t0, y0, NERO, .055)
        for x in (.06, .19): dipinto(Q([(x - .018, .05), (x + .018, .05), (x + .02, -.115), (x + .10, -.15), (x - .05, -.15), (x - .018, -.115)]), t0, y0, NERO, .05)
        dipinto(Q(cer(.255, .690, .052)), t0, y0, GUANCIA, .075); dipinto(Q(cer(.315, .765, .026, 10)), t0, y0, CREMA, .075)
        for i in range(3): x = .02 - i * .085; dipinto(Q(chiusa([(x + .19, .56 - i * .10), (x + .10, .36 - i * .11), (x - .10, .13 - i * .10), (x - .12, .15 - i * .10), (x + .06, .38 - i * .11), (x + .165, .57 - i * .10)], 3)), t0, y0, CREMA, .075)
    def spiga_(t0, y0, k): # una spiga di miglio fra una calopsita e l'altra
        dipinto([(-.028 * k, -.15 * k), (.028 * k, -.15 * k), (.018 * k, .95 * k), (-.018 * k, .95 * k)], t0, y0, NERO, .05)
        for i in range(9): b = .20 + i * .088; s_ = .17 * (1 - .055 * i); [dipinto([(v * .015 * k, b * k), (v * s_ * k, (b + .10) * k), (v * s_ * .82 * k, (b + .175) * k), (v * .02 * k, (b + .075) * k)], t0, y0, NERO, .05) for v in (-1, 1)]
        dipinto([(-.05 * k, .93 * k), (.05 * k, .93 * k), (0, 1.12 * k)], t0, y0, NERO, .05)
    R1 = float(Ro(2.5)); N1 = 7; k = 4.9
    for i in range(N1): a = math.radians(-20 + 220 * (i + .5) / N1); calopsita_(a - .3 / R1, 1.55, k, 1); spiga_(a + 2.62 / R1, 1.55, k)
    N2 = 22 # i raggi sulla spalla
    for i in range(N2): a = math.radians(-34 + 248 * (i + .5) / N2); dipinto([(-.60, 0), (.60, 0), (0, 6.6)], a, 8.62, NERO, .05, 1.1)
    N3 = 15 # lo zigzag sul collo
    for i in range(N3): a = math.radians(-34 + 248 * (i + .5) / N3); w_ = 2 * pi * 4.95 * 248 / 360 / N3 / 2; dipinto([(-w_, -2.6), (-w_ + .52, -2.6), (0, 1.9), (w_ - .52, -2.6), (w_, -2.6), (0, 3.1)], a, 21.0, CREMA, .05, 1.0); dipinto(cer(0, -1.9, .42, 12), a, 21.0, TURC, .05)
    N4 = 11 # le onde
    for i in range(N4): a = math.radians(-34 + 248 * (i + .5) / N4); w_ = 2 * pi * 7.5 * 248 / 360 / N4; dipinto(chiusa([(-w_ / 2, -1.45), (w_ / 2, -1.45), (w_ / 2, -.95), (w_ * .30, -.55), (w_ * .20, .35), (w_ * .28, .95), (w_ * .10, 1.30), (-w_ * .10, .85), (-w_ * .20, .0), (-w_ * .34, -.65), (-w_ / 2, -.95)], 3), a, -4.75, TURC, .05, .8)
    maglia(np.concatenate(PV), PF, np.concatenate(PC), smalto, False)
    # i manici: uno intero, dell'altro resta il moncone
    P_ = lambda t, L: [(r * cos(t), y, ZC + r * sin(t)) for r, y in L]; t = math.radians(56); q = curva(P_(t, [(5.62, 23.5), (7.1, 24.3), (9.3, 22.6), (10.1, 18.4), (9.3, 13.6), (7.9, 10.4), (6.95, 9.3)]), 6); n = len(q); tinta_(tubo(q, [.98 - .26 * sin(i / (n - 1) * pi) for i in range(n)], cotta, 14), lambda p, m: NERO * (1 + .25 * grana(p, 1.3)) if abs(((p.y * 1.0) % 2.4) - 1.2) > .16 else CREMA * .92)
    t = math.radians(124); q = curva(P_(t, [(5.62, 23.3), (6.6, 24.1), (7.6, 23.6)]), 5); n = len(q); tinta_(tubo(q, [.98 - .20 * i / (n - 1) for i in range(n)], cotta, 12), lambda p, m: NERO * (1 + .25 * grana(p, 1.3)) if m.y > -.75 or p.y > 23.7 else TERRB * 1.25)
    ombre(3.2, .72, (.62, .36, .16))

# ================= I VASI: in piedi, alti da 1.2 a 2.4 =================
def vaso(n, prof, fasce, manici=(), nt=16, m=cotta):
    nuova(n, 1200); zz = sorted({z for _, z in prof} | {z + d for a, b, _ in fasce for z in (a, b) for d in (-.008, .008) if .02 < z < prof[-1][1] - .02}); pz, pr = [z for _, z in prof], [r for r, _ in prof]; R_ = [(0, .0)] + [(float(np.interp(z, pz, pr)), z) for z in zz]; rt, zt = R_[-1]; R_ += [(rt - .05, zt + .035), (rt - .11, zt), (rt - .14, zt - .16), (0, zt - .22)]
    def col(r, z, a): c = next((c for p, q, c in fasce if p <= z <= q), TERRA); return (c if r > 0 and not (z >= zt - .23 and r < rt - .06) else NERO * .55) * (1 + .13 * grana((r * cos(a) * 1.4, r * sin(a) * 1.4, z), 1.7))
    tornio(R_, m, col, 0, 0, nt)
    for L, r, c in manici: tinta_(tubo(curva(L, 3), r, m, 6), lambda p, k_: c * (1 + .1 * grana(p, 2)))
    ombre(.9, .7, (.62, .36, .16))
if fai('vaso_a'): vaso('vaso_a', [(.20, 0), (.22, .05), (.17, .14), (.34, .42), (.60, .92), (.70, 1.28), (.60, 1.56), (.34, 1.74), (.24, 1.86), (.23, 2.06), (.34, 2.22), (.36, 2.28)], [(0, .14, NERO), (.62, .70, NERO), (.98, 1.04, NERO), (1.04, 1.30, CREMA), (1.30, 1.36, NERO), (1.80, 1.86, NERO), (2.16, 2.4, NERO)], [([(s * .23, 0, 2.02), (s * .50, 0, 2.10), (s * .66, 0, 1.86), (s * .56, 0, 1.56)], .050, NERO) for s in (-1, 1)])
if fai('vaso_b'): vaso('vaso_b', [(.34, 0), (.36, .04), (.62, .26), (.78, .58), (.74, .86), (.56, 1.06), (.46, 1.12), (.50, 1.20), (.52, 1.24)], [(.40, .46, CREMA), (.46, .72, TURC), (.72, .78, CREMA), (1.14, 1.3, CREMA)], [([(s * .70, 0, .92), (s * .92, 0, .90), (s * .92, 0, .72), (s * .76, 0, .66)], .055, TERRB * 1.2) for s in (-1, 1)])
if fai('vaso_c'): vaso('vaso_c', [(.26, 0), (.30, .05), (.42, .30), (.54, .70), (.52, 1.04), (.34, 1.40), (.17, 1.72), (.14, 2.10), (.16, 2.34), (.26, 2.46), (.28, 2.50)], [(0, .10, CREMA), (.10, .34, TURC), (.34, .40, NERO), (.40, 1.02, CREMA), (1.02, 1.08, NERO), (1.08, 1.30, TURC), (1.30, 1.36, NERO), (2.36, 2.6, NERO)])
# un coccio: un pezzo di pancia, col bordo rotto
if fai('coccio'):
    nuova('coccio', 90); u, v = np.meshgrid(np.linspace(-.5, .5, 5), np.linspace(-.5, .5, 5), indexing='ij'); rr = np.random.default_rng(3); b_ = np.maximum(abs(u), abs(v)) > .49; u = u + b_ * rr.uniform(-.13, .10, u.shape); v = v + b_ * rr.uniform(-.13, .10, u.shape); P = np.stack([np.sin(u * 1.25) * .8, np.sin(v * 1.1) * .8, (np.cos(u * 1.25) * np.cos(v * 1.1) - .86) * .8], -1)
    foglio(P, .075, np.broadcast_to(np.array([.86, .86, .86]), P.shape), cotta, np.broadcast_to(np.array([.56, .52, .49]), P.shape))
# una zolla di sabbia: quello che resta della palla
if fai('zolla'):
    nuova('zolla', 90); b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=2, radius=.5); b.verts.index_update(); P = np.array([v.co[:] for v in b.verts]); F = [tuple(v.index for v in f.verts) for f in b.faces]; b.free(); g = rum(P, 2.1, 6)[:, None]; P = P * (1 + .42 * g) * np.array([1, .82, .74]); maglia(P, F, np.broadcast_to(np.array([.88, .86, .84]), P.shape) * (1 + .30 * g), cotta, False)

# ================= LO SCARABEO: lungo 5.4, guarda verso -Y; dietro (+Y) c'e' la palla che spinge con le zampe =================
if fai('scarabeo'):
    nuova('scarabeo', 9000); gusc = pitt('guscio', .20, 1); VER, VES, ORO, VIO = H('#0d5f5c'), H('#2fa37f'), H('#d8a23c'), H('#23306e')
    def elitra(s): # mezza cupola con sette solchi, il bordo d'oro
        nu, nv = 26, 16; t, a = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing='ij'); lar = 1.86 * np.sin(np.clip(.22 + .78 * (1 - t), 0, 1) ** .62 * pi / 2) * (1 - .10 * (1 - t) ** 6); lar = 1.90 * (1 - np.clip((t - .30) / .72, 0, 1) ** 2.5) ** .5 * (.90 + .10 * S01(0, .25, t)); alt = 1.50 * (1 - np.clip((t - .26) / .76, 0, 1) ** 2.4) ** .55 * (.86 + .14 * S01(0, .3, t))
        an = a * pi / 2 * 1.10; solco = .035 * np.abs(np.sin(an * 7)) ** .5; X = s * (.02 + (lar) * np.sin(an) * (1 + solco * .4)); Z = 1.02 + (alt + solco) * np.cos(an) - .0 * t; Yy = -.62 + 3.2 * t; P = np.stack([X, Yy, Z], -1); br = S01(.86, .97, a); luc = .5 + .5 * np.sin(an * 14 + 1.6); c = VER * 1.0 + 0 * P; c = mesc(np.broadcast_to(VER, P.shape), np.broadcast_to(VES, P.shape), np.clip(.20 + .55 * luc * (1 - a) + .20 * np.cos(t * 5), 0, 1)); c = mesc(c, np.broadcast_to(VIO, P.shape), .45 * S01(.55, .95, a) * (1 - br)); c = mesc(c, np.broadcast_to(ORO, P.shape), np.maximum(br, S01(.05, .012, a)))
        o = maglia(P.reshape(-1, 3), [tuple(q) if s > 0 else tuple(q)[::-1] for q in rete(P)], c.reshape(-1, 3), gusc, False); me = o.data; me.update(); w = sum((p.normal.z * p.area for p in me.polygons)); me.flip_normals() if w < 0 else None; return o
    elitra(1), elitra(-1)
    tinta_(palla((0, .86, .98), (1.72, 2.05, .62), gusc, 26), lambda p, m: H('#1a1413') * 1.2) # il ventre
    def torace(p, m): a = math.hypot(p.x, (p.y + 1.02) * 1.3); r = S01(.40, .36, a) * (1 if p.z > 1.5 else 0); ragg = S01(.70, .62, a) * S01(.44, .48, a) * (1 if sin(math.atan2(p.y + 1.02, p.x) * 12) > .1 else 0) * (1 if p.z > 1.5 else 0); c = VER * (1 - .5 * S01(.6, 1.7, abs(p.x))) + VES * (.45 * S01(1.2, 2.2, p.z)); b = S01(1.36, 1.24, p.z); k = max(r, ragg, b * .9); return c * (1 - k) + ORO * k
    tinta_(palla((0, -1.02, 1.26), (1.66, .92, 1.02), gusc, 34), torace) # il torace, con un sole d'oro
    k0 = len(CO.objects) # la testa: una paletta a denti, gli occhi grandi che guardano chi arriva
    def paletta(p, m): return ORO * .95 if p.y < -2.52 or p.z < .80 else VER * .9 + VES * .25
    q = np.linspace(-1, 1, 13); den = np.array([0, .20, .02, .22, .04, .24, .06, .24, .04, .22, .02, .20, 0]); t, s_ = np.meshgrid(np.linspace(0, 1, 7), np.arange(13), indexing='ij'); la = 1.04 - .10 * t; P = np.stack([q[s_] * la * (1 - .16 * t), -1.72 - (.86 * np.sqrt(np.clip(1 - .72 * q[s_] ** 2, 0, 1)) + den[s_] * S01(.75, 1, t)) * t, 1.20 - .46 * t + .26 * np.cos(q[s_] * 1.4) * (1 - .55 * t)], -1); o = foglio(P, .13, np.broadcast_to(VER, P.shape), gusc); tinta_(o, paletta)
    tinta_(palla((0, -1.74, 1.22), (.94, .52, .52), gusc, 22), lambda p, m: VER * .85 + VES * .30 * S01(1.2, 1.7, p.z))
    bia, iri, pup, luc_ = mat('sca_bianco', (.93, .92, .88), .22, 0, 1), mat('sca_iride', (.55, .24, .03), .22, 0, 1), mat('sca_nero', (.010, .008, .010), .1, 0, 1), mat('sca_luce', (1, 1, 1), .2)
    for s in (-1, 1): c = V((s * .56, -1.92, 1.70)); palla(c, (.36, .34, .40), bia, 20); d = V((-s * .10, -.98, .06)).normalized(); palla(c + d * .19, (.235, .19, .27), iri, 16); palla(c + d * .28, (.15, .13, .185), pup, 14); palla(c + d * .385 + V((s * .06, 0, .10)), .046, luc_, 8); q = curva([c + V((-.38, .06, .12)), c + V((-.02, -.14, .37)), c + V((.38, .06, .14))], 5); tinta_(tubo(q, [.05, .075, .085, .09, .09, .09, .09, .085, .075, .06, .05][:len(q)], gusc, 8), VER * .8)
    for s in (-1, 1): # le antenne, con il ventaglio in cima
        q = curva([(s * .34, -2.02, 1.42), (s * .62, -2.36, 1.72), (s * .96, -2.50, 1.80)], 4); tinta_(tubo(q, .036, gusc, 6), H('#4a2a14')); [tinta_(palla((s * (1.00 + .02 * i), -2.52 - .07 * i, 1.86 + .13 * (i - 1)), (.17, .036, .075), gusc, 10), ORO) for i in range(3)]
    perno('testa', (0, -1.55, 1.15), dopo(k0))
    def zampa_(n, s, y, P, spine): # coscia, stinco dentato, piede
        k = len(CO.objects); q = curva([(s * a, y + b, c) for a, b, c in P], 4); m_ = len(q); tinta_(tubo(q, [.24 - .13 * abs(i / (m_ - 1) - .36) - .10 * S01(.72, 1, i / (m_ - 1)) for i in range(m_)], gusc, 8), lambda p, m: VER * .62 + VES * .16 * max(0, m.z))
        for t in spine: i = int(t * (m_ - 1)); p = V(q[i]); d = V((s * .7, -.2, -.35 if n[-1] in '56' else -.1)).normalized(); tinta_(tubo([p, p + d * .30], [.085, .012], gusc, 5), ORO * .8)
        perno(n, (s * P[0][0], y + P[0][1], P[0][2]), dopo(k))
    for s, a, b, c in ((-1, 'zampa_1', 'zampa_3', 'zampa_5'), (1, 'zampa_2', 'zampa_4', 'zampa_6')):
        zampa_(a, s, -1.15, [(1.10, 0, .92), (1.75, -.30, 1.32), (2.15, -.62, .74), (2.22, -.86, .10), (2.30, -1.12, .04)], (.55, .66, .77)); zampa_(b, s, .35, [(1.35, 0, .86), (2.10, .05, 1.36), (2.62, .16, .72), (2.74, .24, .10), (2.86, .06, .04)], (.55, .68)); zampa_(c, s, 1.75, [(1.20, 0, .92), (1.72, .55, 1.62), (1.50, 1.30, 2.10), (1.22, 1.75, 2.46), (1.06, 1.95, 2.66)], (.55, .68))
    ombre(1.4, .62, (.5, .45, .4))
# ================= LA PALLA: raggio 1, sabbia pressata con dentro cio' che ha trovato per strada =================
if fai('palla'):
    nuova('palla', 3400); sabbia_ = pitt('sabbia_', .96); L = np.array(sfera_f(6)); nu, nv = 24, 36; a, b = np.meshgrid(np.linspace(0, pi, nu), np.arange(nv) / nv * TAU, indexing='ij'); D = np.stack([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)], -1); r = 1 + .045 * rum(D, 2.1, 1) + .028 * rum(D, 5.2, 2) + .016 * rum(D, 11, 3); c = mesc(np.broadcast_to(H('#c98f52'), D.shape), np.broadcast_to(H('#f0c98a'), D.shape), np.clip(.5 + .5 * rum(D, 3.4, 5), 0, 1)); maglia((D * r[..., None]).reshape(-1, 3), rete(D, False, True), c.reshape(-1, 3), sabbia_, True)
    for i, d in enumerate(sfera_f(17)): # cocci, una foglia di palma, un sandalo, una campanella da cammello
        d = V(d); u = d.orthogonal().normalized(); w = d.cross(u); M_ = Matrix((u, w, d)).transposed().to_4x4(); M_.translation = d * .97; M_ = M_ @ Matrix.Rotation(i * 1.7, 4, 'Z')
        if i % 3 == 0: q, z = np.meshgrid(np.linspace(-.17, .17, 3), np.linspace(-.13, .13, 3), indexing='ij'); q = q + .04 * np.sin(z * 30 + i); o = foglio(np.stack([q, z, .035 - 1.2 * q ** 2], -1), .03, np.broadcast_to([TERRA, TURC, CREMA][i // 3 % 3], (3, 3, 3)), cotta); o.data.transform(M_ @ Matrix.Rotation(.5, 4, 'X'))
        elif i % 6 == 1: o = tinta_(tubo(curva([(-.24, 0, .02), (0, .05, .075), (.24, 0, .03)], 3), [.012, .02, .03, .034, .03, .02, .008], cotta, 5), H('#6b4a26')); o.data.transform(M_)
        elif i % 6 == 4: o = tinta_(palla((0, 0, .05), (.075, .075, .085), ottone, 10), H('#d8a23c')); o.data.transform(M_)
        elif i % 6 == 2: o = tinta_(palla((0, 0, .03), (.17, .062, .026), cotta, 12), H('#7a4a28')); o2 = tinta_(tubo([(.06, -.06, .04), (.05, 0, .11), (.06, .06, .04)], .014, cotta, 5), H('#2f8b86')); [x.data.transform(M_) for x in (o, o2)]
    ombre(.5, .6, (.62, .36, .16))
# ================= LA LAMPADA: lunga 2.2, il becco verso -Y =================
if fai('lampada'):
    nuova('lampada', 2600); OT, OS = H('#d9a036'), H('#8a5a1c'); lam = lambda p, m: OT * (.80 + .30 * max(0, m.z)) if abs(((math.atan2(p.x, p.y) * 9 / pi) % 1) - .5) < .36 or p.z > .62 or p.z < .30 else OS
    tornio([(0, 0), (.36, 0), (.38, .05), (.20, .12), (.13, .20), (.30, .28), (.55, .40), (.62, .54), (.50, .68), (.30, .76), (.20, .80), (0, .81)], ottone, lambda r, z, a: (OT if (z > .66 or z < .30 or sin(a * 10) * .06 + .50 > z) else OS), 0, 0, 30)
    q = curva([(0, -.42, .50), (0, -.86, .50), (0, -1.16, .66), (0, -1.34, .88)], 5); n = len(q); tinta_(tubo(q, [.24 - .15 * i / (n - 1) for i in range(n)], ottone, 12), OT); tinta_(palla((0, -1.35, .90), (.12, .12, .05), ottone, 10), OS * .4)
    q = curva([(0, .50, .60), (0, .92, .74), (0, 1.02, .46), (0, .76, .26), (0, .46, .38)], 6); tinta_(tubo(q, .062, ottone, 8), OT); tornio([(.21, .80), (.24, .84), (.17, .93), (.06, 1.00), (.05, 1.05), (.085, 1.10), (.05, 1.16), (0, 1.17)], ottone, lambda r, z, a: OT, 0, 0, 18)
    for i in range(8): a = i / 8 * TAU; tinta_(palla((.605 * cos(a), .605 * sin(a), .54), (.045, .045, .045), smalto, 8), TURC)
    ombre(.6, .55, (.6, .4, .2))
if fai('giara'): giara()
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/deserto_due.blend', compress=True); print('RISULTATO modelli', len(TUTTE), [(c.name, sum(len(o.data.loop_triangles) or sum(len(p.vertices) - 2 for p in o.data.polygons) for o in c.objects if o.type == 'MESH')) for c in TUTTE]); sys.stdout.flush()
