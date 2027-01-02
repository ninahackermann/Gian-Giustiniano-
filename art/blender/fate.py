# Il mondo fatato (gennaio 2027), eseguito dentro costumi.py: Dama delle falene, Principe dei rovi, Fata dell'alba e l'Arciere d'autunno. Disegni originali del progetto.
import numpy as np, random
ss_ = lambda t: (lambda t: t * t * (3 - 2 * t))(np.clip(t, 0, 1))
def lamina(nome, f, m, N=8, M=16, th=0.006, uvf=None, bordo=0.25):
    """un foglio con lo spessore (petali, foglie, ali): f(u, t) -> punto, u da -1 a 1 fra i due bordi, t da 0 (attacco) a 1 (punta). Chiuso da tutte le parti, piu' sottile ai bordi; uvf(u, t) -> coordinate del disegno, uguali sulle due facce"""
    U_, T_ = [2 * j / N - 1 for j in range(N + 1)], [i / M for i in range(M + 1)]; P = [[V(*f(u, t)) for u in U_] for t in T_]; n_ = []
    for i in range(M + 1):
        r = []
        for j in range(N + 1):
            k = (P[i][min(N, j + 1)] - P[i][max(0, j - 1)]).cross(P[min(M, i + 1)][j] - P[max(0, i - 1)][j]); r.append(k.normalized() if k.length > 1e-10 else (n_[-1][j] if n_ else V(0, 0, 1)))
        n_.append(r)
    righe, D_ = [], {}
    for i, z in [(0, 0)] + [(i, 1) for i in range(M + 1)] + [(M, 0)]:
        k = [z * th * 0.5 * (bordo + (1 - bordo) * (1 - abs(u) ** 4)) for u in U_]; a = [P[i][j] + n_[i][j] * k[j] for j in range(N + 1)]; b = [P[i][j] - n_[i][j] * k[j] for j in range(N + 1)]; righe.append(a + b[::-1])
        if uvf:
            for r in (a, b):
                for j, p in enumerate(r): D_[tuple(round(c, 5) for c in G(p))] = tuple(min(0.998, max(0.002, k)) for k in uvf(U_[j], T_[i]))
    o = mesh(nome, *grid(righe), m)
    if uvf:
        me = o.data; uv = me.uv_layers.new(name='UVMap') if not me.uv_layers else me.uv_layers[0]; Q = [D_.get(tuple(round(c, 5) for c in v.co), (0.5, 0.5)) for v in me.vertices]
        for l in me.loops: uv.data[l.index].uv = Q[l.vertex_index]
    o['liscio'] = 1; return o
def curva2(pts, n):
    """una curva nel piano (x, y), a passi uguali"""
    P = catmull([(x, y, 0) for x, y in pts], 12); L = [0.0]
    for a, b in zip(P, P[1:]): L.append(L[-1] + (b - a).length)
    R_ = []
    for k in range(n + 1): s = L[-1] * k / n; i = next((j for j in range(len(L) - 2) if L[j + 1] >= s), len(L) - 2); p = P[i].lerp(P[i + 1], (s - L[i]) / max(1e-9, L[i + 1] - L[i])); R_.append((p.x, p.y))
    return R_
def lontano_da(X, Y, Q):
    """distanza dei punti (X, Y) da una linea spezzata Q"""
    d = np.full(X.shape, 9.0)
    for (ax, ay), (bx, by) in zip(Q, Q[1:]): ux, uy = bx - ax, by - ay; l = ux * ux + uy * uy or 1e-12; t = np.clip(((X - ax) * ux + (Y - ay) * uy) / l, 0, 1); d = np.minimum(d, np.hypot(X - ax - t * ux, Y - ay - t * uy))
    return d
def petalo(a0, y0, r0, L, W, apre=0.17, punta=0.035, gobba=0.014, sopra=0.006, sz=0.86, largo=0.58, cima=0.60):
    """un petalo di gonna: parte dalla vita, si allarga e si apre in punta; W = larghezza in metri; rende f(u, t)"""
    a0 = math.radians(a0); w = lambda t: W * 0.5 * (lerp(largo, 1, smooth(t / cima)) if t < cima else max(0.0, 1 - ((t - cima) / (1 - cima)) ** 1.9))
    def f(u, t): r = r0 + apre * t ** 0.85 + punta * t ** 4 + gobba * (1 - u * u) * math.sin(math.pi * min(1, t * 1.05)) + sopra * u; a = a0 + u * w(t) / max(0.06, r0 + apre * t ** 0.85); return r * math.cos(a), y0 - L * t * (1 - 0.06 * t) + 0.010 * u * u * t, r * math.sin(a) * sz
    return f
def orecchie_fata(L=0.205, W=0.052, su=0.47, dietro=-0.32, arco=0.034):
    """orecchie a punta: una foglia col bordo rialzato e l'incavo piu' rosa"""
    em = mat('pelle_orecchio', '#ffffff', 0.42, 0.25, sss=0.10, vc=True); b_ = hexc(SK); ro = mix(b_, hexc('#d9705c'), lerp(0.30, 0.42, CHI)); R_ = []
    for s in SS:
        B0 = surf(-5, s * 91, -0.014); d = V(s * 0.90, su, dietro).normalized(); nn = V(s * 0.30, 0, 1); nn = (nn - d * nn.dot(d)).normalized(); e = d.cross(nn) * s; e = e if e.y > 0 else -e; c = lambda t: B0 + d * (L * t) + V(0, arco * t * t, -0.014 * t * t); w = lambda t: W * (lerp(0.74, 1, smooth(t / 0.22)) if t < 0.22 else max(0.0, 1 - ((t - 0.22) / 0.78) ** 1.18))
        rows = []; N, M = 14, 22
        for i, z in [(0, 0)] + [(i, 1) for i in range(M + 1)]:
            t = i / M; k = w(t); q = k / W; fr = [c(t) + e * (k * u - 0.010 * (1 - t) ** 2) + nn * (z * (0.0125 * q * math.exp(-((abs(u) - 0.80) / 0.20) ** 2) - 0.0110 * q * (1 - u * u) ** 1.4 * (1 - 0.35 * t) + 0.0025)) for u in (2 * j / N - 1 for j in range(N + 1))]; re = [c(t) + e * (k * u - 0.010 * (1 - t) ** 2) - nn * (z * (0.0150 * q * (1 - u * u) ** 0.6 + 0.0012)) for u in (2 * j / N - 1 for j in range(N + 1))]; rows.append(fr + re[::-1])
        o = mesh('orecchio_fata' + sd(s), *grid(rows), em); o['conta'] = 1.6
        def col(x, y, z): p = V(x, y, z) - B0; t = max(0.0, min(1.0, p.dot(d) / L)); u = abs(p.dot(e) - arco * t * t * e.y) / max(0.004, w(t)); f = p.dot(nn); return mix(b_, ro, max(0.85 * (1 - smooth((u - 0.30) / 0.40)) * smooth((f + 0.006) / 0.006) * (1 - 0.5 * t), 0.55 * smooth((t - 0.62) / 0.36)))
        paint(o, col); R_.append((c, e, nn, d, w))
    return R_
def pelo_(nome, giro, m, file=((0.0, .020, .060, 20), (.55, .022, .066, 24), (1.0, .020, .060, 27)), rr=.036, seme=5, vox=.0042, col=None):
    """un collo di pelo morbido fatto di ciuffi a goccia, in file sovrapposte come le tegole: giro(a) -> centro del collo; file = (quanto in fuori 0..1, raggio, lunghezza, quanti)"""
    z = random.Random(seme); D_ = [sweep('p', [giro(2 * math.pi * k / 30) for k in range(31)], rr * .92, None, 1.0, None, 14, 3, False)]
    for q, r, L, n in file:
        for k in range(n):
            a = 2 * math.pi * (k + q * .9) / n + z.uniform(-.05, .05); c = giro(a); T_ = (giro(a + .02) - giro(a - .02)).normalized(); e = V(math.cos(a), 0, math.sin(a)); e = (e - T_ * e.dot(T_)).normalized(); up = T_.cross(e); up = up if up.y > 0 else -up; f = lerp(1.15, -.55, q); d0 = e * math.cos(f) + up * math.sin(f); g = f - 1.25; d1 = e * math.cos(g) + up * math.sin(g); l = L * z.uniform(.85, 1.15); p = c + d0 * rr * .55; la = T_ * z.uniform(-.25, .25)
            D_.append(sweep('p', [p, p + (d0 * .75 + d1 * .30 + la * .3) * l * .45, p + (d0 * .85 + d1 * .95 + la) * l * .62, p + (d0 * .62 + d1 * 1.75 + la * 1.5) * l * .68], lambda t: r * (.80 + .28 * math.sin(math.pi * min(1, t * 1.3))) * max(.06, 1 - max(0, (t - .30) / .70) ** 1.7), None, 1.15, None, 9, 4))
    o = fuse(nome, D_, vox, 1, m)
    if col: a_, b_ = hexc(col[0]), hexc(col[1]); paint(o, lambda x, y, zz: (lambda c: mix(a_, b_, smooth(((V(x, y, zz) - c).length - rr * .95) / (rr * .85))))(giro(math.atan2(zz, x))))
    o['liscio'] = 1; return o
def goccia_(nome, p, r, m, cap=None, h=1.9):
    """una goccia appesa: tonda sotto, a punta sopra"""
    o = lathe(nome, [(0.0006, -r), (r * 0.62, -r * 0.80), (r, -r * 0.10), (r * 0.80, r * 0.55), (r * 0.34, r * h * 0.72), (0.0008, r * h)], m, c=(0, 0, 0), n=18, soft=3); o.data.transform(Matrix.Translation(G(p)))
    if cap: ell(nome + '_capo', V(*p) + V(0, r * h, 0), (r * 0.42, r * 0.34, r * 0.42), cap, seg=12)
    return o
ORO_ = lambda: M_('oro_fata', '#e6b04c', 0.24, 0.5, metal=1.0)
LUNA_ = lambda: mat('pietra_luna', '#d6e6f4', 0.10, 1.0, emit=0.16)

# ============================================================ Dama delle falene
ALA1 = ([(0, .015), (.060, .190), (.160, .400), (.300, .575), (.425, .668), (.505, .703), (.556, .708), (.588, .692), (.602, .664), (.603, .642)], [(0, -.030), (.170, .000), (.335, .070), (.450, .180), (.498, .315), (.522, .450), (.556, .548), (.584, .600), (.603, .642)])      # davanti e dietro dell'ala alta
ALA2 = ([(0, .020), (.14, .066), (.30, .058), (.440, -.022), (.478, -.150), (.430, -.285), (.398, -.400), (.425, -.510), (.478, -.574), (.516, -.598), (.532, -.617)], [(0, -.030), (.05, -.125), (.150, -.222), (.255, -.300), (.300, -.400), (.325, -.505), (.378, -.592), (.445, -.634), (.500, -.641), (.524, -.633), (.532, -.617)])      # l'ala bassa con la coda
def disegna_ali(u, v):
    """la falena della luna: velluto verde giada, panna vicino al corpo, bordo davanti color prugna, venature, un occhio dorato su ogni ala"""
    pa, g1, g2, ve, pr, ro, cr, or_, lu = tinte_('#f4efdf', '#c6dfcc', '#8fc3ae', '#77a593', '#58284f', '#c98aa6', '#f1dfa4', '#d8a13f', '#fffaf0'); K = np.ones(u.shape + (3,)) * g1; z_ = random.Random(3)
    for m_, (A_, B_), y0, h_, occhi, mete in ((u < .5, ALA1, -.06, .78, ((.345, .395, .054),), ((.215, .47), (.35, .60), (.50, .685), (.545, .60), (.512, .43), (.480, .28), (.38, .10))), (u >= .5, ALA2, -.66, .76, ((.305, -.088, .060),), ((.30, .045), (.43, -.04), (.455, -.16), (.40, -.30), (.345, -.50), (.24, -.28), (.11, -.18)))):
        X, Y = (u % .5) * 2 * .62, v * h_ + y0; a, b = curva2(A_, 40), curva2(B_, 40); da, do = lontano_da(X, Y, a), np.minimum(lontano_da(X, Y, a), lontano_da(X, Y, b)); db = lontano_da(X, Y, b[10:]); rho = np.hypot(X, Y) / .80; S_ = lambda q, w=.0012: np.clip(q / w + .5, 0, 1)
        k = pa + (g1 - pa) * ss_(rho * 2.2)[..., None]; k = k + (g2 - k) * (.95 * np.exp(-do / .050) + .35 * ss_((rho - .40) / .5))[..., None].clip(0, 1); k = k * (1 - .012 * (np.sin(X * 210 + 3 * np.sin(Y * 60)) * np.sin(Y * 190)))[..., None]
        for px, py in mete: L_ = math.hypot(px, py); n_ = (-py / L_, px / L_); Q = [(px * t + n_[0] * .030 * math.sin(math.pi * t) * (1 if py > 0 else -1), py * t + n_[1] * .030 * math.sin(math.pi * t) * (1 if py > 0 else -1)) for t in (j / 14 for j in range(15))]; k = sopra_(k, ve, .70 * S_(.0023 - lontano_da(X, Y, Q)))
        k = sopra_(k, ro, .55 * S_(.0024 - np.abs(db - .046), .002)); k = sopra_(k, cr, S_(.0125 - db)); k = sopra_(k, pr, .85 * S_(.0018 - np.abs(db - .0140)))      # il bordo: filo prugna e orlo panna dorato
        ar = np.hypot(X, Y); gr = .0400 * np.clip(1.15 - ar / .85, .30, 1); k = sopra_(k, ro, S_(gr + .0055 - da)) if y0 > -.1 else k; k = sopra_(k, pr, S_(gr - da)) if y0 > -.1 else sopra_(k, pr, S_(.010 * np.clip(1.2 - ar / .45, 0, 1) - da))
        for cx, cy, r in occhi:
            d = np.hypot((X - cx) * .92, (Y - cy) * 1.06); k = sopra_(k, pr, S_(r - d)); k = sopra_(k, or_, S_(r * .84 - d)); k = sopra_(k, pr, S_(r * .62 - np.hypot(X - cx, Y - cy - r * .05))); k = sopra_(k, ro, S_(r * .50 - np.hypot(X - cx, Y - cy - r * .02))); k = sopra_(k, lu, S_(r * .34 - np.hypot(X - cx + r * .06, Y - cy + r * .08)))
        for _ in range(46):      # polvere di luce verso il margine
            t = z_.random(); i = int(10 + 30 * t); px, py = b[i]; f = z_.uniform(.86, .955); k = sopra_(k, lu, .85 * S_(z_.choice((.0024, .0032, .0042)) - np.hypot(X - px * f, Y - py * f)))
        K = np.where(m_[..., None], k, K)
    return K
def ali_falena(x0=0.045, y0=0.840):
    m = disegno('ali_falena', 1280, 800, disegna_ali, 0.62, 0.10); M = 60
    for s in SS:
        for nome, (A_, B_), h0, h_, d0, gi in (('ala_alta', ALA1, -.06, .78, 0.0, .20), ('ala_bassa', ALA2, -.66, .76, -.030, .05)):      # quella bassa resta piatta: sul kart passa dentro lo schienale e spunta solo di fianco
            a, b = curva2(A_, M), curva2(B_, M)
            def piano_(u, t): i = min(M, int(round(t * M))); return lerp(a[i][0], b[i][0], (u + 1) / 2), lerp(a[i][1], b[i][1], (u + 1) / 2)
            def f(u, t): X, Y = piano_(u, t); return s * (x0 + X * math.cos(gi)), y0 + Y, -0.165 + d0 - X * math.sin(gi) - 0.10 * X * X + 0.010 * math.sin(9 * Y + 4 * X) * min(1, X * 5)
            o = lamina(nome + sd(s), f, m, 12, M, 0.0075, lambda u, t, d0=d0: (lambda X, Y: ((0 if d0 == 0 else .5) + X / .62 * .5, (Y - h0) / h_))(*piano_(u, t)), 0.35); o['conta'] = 2.2
def falena():
    global mv, uvp
    """Dama delle falene: ali grandi di falena lunare con le code, collo di pelliccia color panna, corpetto di velluto prugna, gonna di petali scuri orlati d'oro sopra petali di seta giada, antenne piumate, pietre di luna"""
    vl, vs, gi, orr, lu = M_('velluto_prugna', '#4b2752', 0.62, 0.10), M_('velluto_scuro', '#321a3b', 0.60, 0.10), M_('seta_giada', '#b9d6c4', 0.34, 0.40), ORO_(), LUNA_(); pf = mat('pelliccia_panna', '#ffffff', 0.80, 0.0, vc=True)
    E_ = orecchie_fata(); busto('corpetto', vl, (0.0575, 0.0480), 0.96); ali_falena()
    for s in SS:      # polsi: filo d'oro e una punta di velluto sul dorso della mano
        c_, d_ = end(s, 0.96); d_ = d_.normalized(); cuff('polsino_filo' + sd(s), c_ - d_ * 0.002, 0.0500, 0.0062, orr, d_)['conta'] = 1.8; cuff('polsino_filo' + sd(s), c_ - d_ * 0.040, 0.0515, 0.0048, orr, d_)['conta'] = 1.8; cuff('manica_filo' + sd(s), V(s * .232, .803, -.012), 0.0590, 0.0052, orr, (s * .7, -.72, 0))['conta'] = 1.8
    # davanti: seta giada allacciata d'oro, con tre pietre
    R_ = [(0.895, -0.052, 0.052), (0.830, -0.040, 0.040), (0.760, -0.026, 0.026), (0.700, -0.012, 0.012)]; panel('petto_seta', R_, gi, 0.0050, 0.0050, n=18, k=10)
    for s in SS: sweep('petto_filo', [on(s * r[2], r[0], 0.0080) for r in R_], 0.0048, orr, 1.3, (0, 0, 1), 10, 5)['conta'] = 1.5
    for y, w in ((0.850, 0.040), (0.805, 0.033), (0.760, 0.025)): [sweep('petto_laccio', [on(-s * w, y + 0.014, 0.0105), on(s * w, y - 0.014, 0.0105)], 0.0030, orr, 1.0, None, 7, 4) for s in SS]
    # il collo di pelliccia e la spilla a falena
    an = lambda a: V(0.156 * math.cos(a), 0.958 - 0.040 * max(0, math.sin(a)) ** 2 + 0.008 * max(0, -math.sin(a)), 0.002 + 0.127 * math.sin(a)); pelo_('bavero_pelliccia', an, pf, ((0.0, .0150, .066, 27), (.34, .0155, .070, 30), (.68, .0155, .072, 34), (1.0, .0150, .066, 38)), vox=.0034, col=('#cdbfc4', '#f6efe2'))['conta'] = 1.7
    B_ = V(0, 0.872, 0.196)
    for s in SS:
        for (X, Y, l, w, g) in ((.030, .012, .050, .032, .55), (.022, -.014, .036, .026, -.55)): d = V(s * math.cos(g), math.sin(g), 0); e = V(-d.y, d.x, 0); lamina('spilla_ala' + sd(s), lambda u, t: B_ + d * (.006 + l * t) + e * (u * w * .5 * math.sin(math.pi * min(1, .10 + .84 * t)) ** .7) + V(0, 0, .010 * t), orr, 4, 8, 0.0055)['conta'] = 1.4
    ell('spilla_pietra', B_ + V(0, 0, 0.006), (0.0150, 0.0210, 0.0120), lu, seg=22)['conta'] = 1.6
    # gonna: petali di seta sotto, petali di velluto sopra, un giro corto in vita
    def vell(u, v):      # v = 1 in alto
        a, b, c, or_, ve, gd, lu_ = tinte_('#351a3d', '#5f3468', '#a77fb0', '#d9a445', '#8d659a', '#a9cdb9', '#fdf6e2'); t = 1 - v; x = (u - .5) * 2; K = a + (b - a) * ss_(t * 1.25)[..., None]; K = K + (c - K) * (.85 * ss_((t - .52) / .48))[..., None]; w = np.where(t < .6, .58 + .42 * ss_(t / .6), np.clip(1 - np.clip((t - .6) / .4, 0, 1) ** 1.9, 0, 1)); S_ = lambda q, w_=.012: np.clip(q / w_ + .5, 0, 1); X = x * w * .105; Y = t * .40
        for k in range(1, 8): yy = .03 + .050 * k; K = sopra_(K, ve, .55 * S_(.0016 - np.abs(Y - yy - .55 * np.abs(X) - 1.5 * X * X), .0016) * (np.abs(x) < .93))
        K = sopra_(K, ve, .75 * S_(.0024 - np.abs(X), .0016)); d = np.minimum((1 - np.abs(x)) * w * .105, (1 - t) * .40 * .55); K = sopra_(K, or_, S_(.0062 - d, .0016)); K = sopra_(K, gd, .9 * S_(.0013 - np.abs(d - .0105), .0014))
        q = np.hypot(X * 1.05, (Y - .305) * .80); K = sopra_(K, or_, S_(.0235 - q, .0016)); K = sopra_(K, a, S_(.0180 - q, .0016)); K = sopra_(K, gd, S_(.0135 - q, .0016)); return sopra_(K, lu_, S_(.0072 - np.hypot(X + .002, Y - .303), .0016))
    def seta(u, v): a, b, or_, c = tinte_('#a6c9b6', '#d3e6d8', '#d9a445', '#8fb6a2'); t = 1 - v; x = (u - .5) * 2; K = a + (b - a) * ss_(t * 1.1)[..., None]; w = np.where(t < .6, .58 + .42 * ss_(t / .6), np.clip(1 - np.clip((t - .6) / .4, 0, 1) ** 1.9, 0, 1)); X = x * w * .105; d = np.minimum((1 - np.abs(x)) * w * .105, (1 - t) * .45 * .55); S_ = lambda q, w_=.0016: np.clip(q / w_ + .5, 0, 1); K = sopra_(K, c, .6 * S_(.0016 - np.abs(X))); return sopra_(K, or_, S_(.0045 - d))
    mv, ms = disegno('petalo_velluto', 320, 512, vell, 0.58, 0.12), disegno('petalo_seta', 256, 384, seta, 0.36, 0.35); uvp = lambda u, t: ((u + 1) / 2, 1 - t)
    for k in range(8): lamina('gonna_seta', petalo(22.5 + 45 * k, .698, .112, .455, .215, .155, .030, .010), ms, 8, 14, 0.0060, uvp)['conta'] = 3.0
    for k in range(8): lamina('gonna_velluto', petalo(45 * k, .704, .124, .400, .210, .165, .045, .016), mv, 10, 16, 0.0070, uvp)['conta'] = 4.0
    for k in range(9): lamina('gonna_giro', petalo(20 + 40 * k, .712, .128, .165, .105, .075, .030, .010), mv, 6, 10, 0.0060, uvp)['conta'] = 2.0
    shell('cintura', [(0.1370, 0.724), (0.1440, 0.706), (0.1400, 0.690)], vs, th=0.010, n=72); hem('cintura_filo', 0.1420, 0.725, 0.0044, orr); hem('cintura_filo', 0.1440, 0.690, 0.0044, orr)
    F_ = V(0, 0.707, 0.137); stellina('fibbia', 0.0270, 0.42, orr, F_, (0, 0, 1), 0.34, 4)['conta'] = 1.5; ell('fibbia_pietra', F_ + V(0, 0, 0.0085), (0.0115, 0.0140, 0.0080), lu, seg=18)
    for s in SS:      # catenelle con le gocce di luna
        q = V(s * 0.085, 0.700, 0.112); [sweep('gonna_catena', [F_ + V(s * .016, -.004, 0), F_.lerp(q, .5) + V(0, -g, .016), q], 0.0028, orr, 1.0, None, 7, 6) for g in (.022, .042)]; goccia_('gonna_goccia', F_.lerp(q, .5) + V(0, -.072, .030), 0.0105, lu, orr)
    legs(M_('calze', '#4a2f55', 0.5, 0.2)); shoes('#3a1e44', '#e6b04c', 'boot', 0.205, '#241230')
    for s in SS:      # il gambale si apre in cinque piccoli petali
        for k in range(6):
            a = 2 * math.pi * (k + .5) / 6; e = V(math.cos(a), 0, math.sin(a)); q = V(-math.sin(a), 0, math.cos(a)); b_ = V(s * .099, .196, -.005) + e * .0700; lamina('stivale_petalo' + sd(s), lambda u, t: b_ + V(0, .082 * t, 0) + e * (.006 + .030 * t * t) + q * (u * .036 * (lerp(.80, 1, smooth(t / .45)) if t < .45 else max(0, 1 - ((t - .45) / .55) ** 1.8))) - e * (.012 * u * u), mv, 4, 8, .0060, uvp)
    # il diadema: un filo d'oro sulla fronte con la pietra, le antenne piumate
    sweep('diadema', [surf(30 + 9 * (1 - math.cos(math.radians(lo))) , lo, 0.0045 + 0.030 * smooth((abs(lo) - 16) / 26)) for lo in range(-48, 49, 8)], 0.0044, orr, 1.0, None, 8, 4)['conta'] = 1.6; goccia_('diadema_goccia', surf(24.5, 0, 0.0115), 0.0125, lu, orr)['conta'] = 1.5
    def barbe(u, v): a, b, c = tinte_('#c8a568', '#f7efdc', '#6b3a5c'); x = np.abs(u - .5) * 2; f = np.abs(((v * 24 - x * 1.5) % 1) - .5) * 2; K = a + (b - a) * ss_(f * 1.3)[..., None]; return sopra_(K, c, np.clip((.12 - x) / .04, 0, 1))
    ma = disegno('antenne', 128, 512, barbe, 0.55, 0.15)
    for s in SS:
        b_ = surf(53, s * 17, 0.072); P_ = catmull([b_, b_ + V(s * .018, .110, .034), b_ + V(s * .085, .225, .040), b_ + V(s * .205, .300, .004), b_ + V(s * .300, .300, -.050)], 12); n_ = len(P_) - 1
        def f(u, t, s=s): i = min(n_ - 1, int(t * n_)); p = P_[i].lerp(P_[i + 1], t * n_ - i); T_ = (P_[min(n_, i + 1)] - P_[max(0, i - 1)]).normalized(); z = V(s * -.10, .25, 1); z = (z - T_ * z.dot(T_)).normalized(); e = T_.cross(z); d = 1 - .30 * abs(((t * 24) % 1) - .5) * 2; w = .0440 * math.sin(math.pi * min(1, .07 + .90 * t)) ** .80 * d; return p + e * (u * w) + z * (-.012 * u * u) + T_ * (abs(u) * w * .75)
        lamina('antenna' + sd(s), f, ma, 4, 96, 0.0042, lambda u, t: ((u + 1) / 2, t), 0.5)['conta'] = 3.0; sweep('antenna_stelo' + sd(s), P_[::4], lambda t: 0.0054 * (1 - .6 * t), vl, 1.0, None, 8, 3); ell('antenna_capo' + sd(s), b_, (0.0120,) * 3, orr, seg=16)
    # il fermaglio dietro: una falena d'oro con le pietre
    d = vers(33, 180); p = chioma(d, 0.006)[0]; n_ = V(0, 0.20, -1).normalized()
    for s in SS:
        for (l, w, g, x0) in ((.120, .078, .62, .010), (.084, .060, -.50, .008)):
            dd = V(s * math.cos(g), math.sin(g), 0); dd = (dd - n_ * dd.dot(n_)).normalized(); e = n_.cross(dd); lamina('fermaglio_ala' + sd(s), lambda u, t: p + dd * (x0 + l * t) + e * (u * w * .5 * math.sin(math.pi * min(1, .08 + .80 * t ** .9)) ** .7) + n_ * (.010 + .012 * t), orr, 6, 10, 0.0070)['conta'] = 1.6
            c = p + dd * (x0 + l * .58) + n_ * .0235; place(ell('fermaglio_pietra', (0, 0, 0), (w * .20, w * .20, .0065), lu if g > 0 else M_('giada', '#6fb79d', 0.12, 1.0), seg=16), c, n_)
    fuse('fermaglio_corpo', [ell('c', p + V(0, .030, 0) + n_ * .018, (.0125, .014, .012)), ell('c', p + n_ * .020, (.0145, .027, .0135)), ell('c', p + V(0, -.040, 0) + n_ * .016, (.0115, .026, .011))], 0.0035, 2, orr)
    for (c, e, nn, d, w), s in zip(E_, SS):      # orecchini: un anellino a meta' orecchio e una goccia
        q = c(.10) - e * (w(.10) * .92) + nn * .004; torus('orecchino', q + V(0, -.010, 0), .0110, .0110, .0030, orr, (math.pi / 2, .5 * s, 0), 18, 7); goccia_('orecchino_goccia', q + V(0, -.050, .002), .0105, lu, orr); [cuff('orecchino_fascia', c(t), w(t) * 1.02 + .0015, .0034, orr, d) for t in ()]

# ============================================================ piante: foglie, fiori, more, tralci
def foglie_mat(nome, cols, nervi=7):
    """un foglio con piu' foglie affiancate: cols = [(scuro, chiaro, nervature, bordo)...]"""
    n = len(cols)
    def fn(u, v):
        K = np.zeros(u.shape + (3,))
        for k, q in enumerate(cols): a, b, c, d = tinte_(*q); m = (u * n).astype(int).clip(0, n - 1) == k; x = ((u * n) % 1 - .5) * 2 / .94; t = v; y = t - .16 * np.abs(x); F = a + (b - a) * np.clip(.25 + .75 * ss_(1 - np.abs(x) * 1.05) - .25 * t, 0, 1)[..., None]; r = np.abs(((y * nervi) % 1) - .5) * 2; F = sopra_(F, c, .55 * np.clip((.17 - r) / .10, 0, 1) * (np.abs(x) < .90)); F = sopra_(F, c, .90 * np.clip((.055 - np.abs(x)) / .025, 0, 1)); F = sopra_(F, d, .85 * np.clip((np.abs(x) - .90) / .05, 0, 1)); K = np.where(m[..., None], F, K)
        return K
    return disegno(nome, 128 * n, 256, fn, 0.46, 0.30), n
def foglia_(nome, p, d, n, L, W, mt, k=0, piega=.24, valle=.20, cima=.42, lobi=0, N=6, M=10, th=.0048, gambo=0.0):
    """una foglia: parte da p, va verso d, la faccia guarda n; valle = quanto i due lati si alzano, piega = quanto la punta ricade; lobi > 0 = foglia di quercia"""
    m, nc = mt; p, d, n = V(*p), V(*d).normalized(), V(*n); n = (n - d * n.dot(d)).normalized(); e = d.cross(n)
    def w(t): q = W * .5 * ((math.sin(math.pi * .5 * min(1, t / cima)) ** .72) if t < cima else max(0.0, 1 - ((t - cima) / (1 - cima)) ** 1.65)); return q * ((.74 + .26 * math.cos(2 * math.pi * (lobi * t + .30))) if lobi else 1)
    return lamina(nome, lambda u, t: p + d * (L * (t + gambo)) + e * (u * max(.0008, w(t))) + n * (valle * abs(u) * w(t) - piega * L * t * t), m, N, M if not lobi else 24, th, lambda u, t: ((k + .5 + .47 * u) / nc, t), .30)
def fiore_rovo(nome, p, d, r, pm, om, giro=0.0, cols=('#f4b9c6', '#fff3f2')):
    """il fiore del rovo: cinque petali tondi bianco rosa, raggiera di stami dorati"""
    p, d = V(*p), V(*d).normalized(); a_ = V(0, 1, 0) if abs(d.y) < .9 else V(1, 0, 0); e1 = (a_ - d * a_.dot(d)).normalized(); e2 = d.cross(e1); c0, c1 = hexc(cols[0]), hexc(cols[1])
    for k in range(5):
        a = giro + 2 * math.pi * k / 5; q, b = e1 * math.cos(a) + e2 * math.sin(a), e2 * math.cos(a) - e1 * math.sin(a); w = lambda t: r * .56 * (math.sin(math.pi * min(1, .10 + .74 * t)) ** .62)
        o = lamina(nome, lambda u, t: p + q * (r * (.12 + .88 * t) - r * .10 * (1 - abs(u)) * max(0, t - .8) * 5) + b * (u * w(t)) + d * (r * (.22 * t * t + .10 * u * u * t) + .0012 * k), pm, 6, 7, r * .075); o['conta'] = 1.9; paint(o, lambda x, y, z: mix(c0, c1, smooth(((V(x, y, z) - p).length / r - .16) / .50)))
    ell(nome + '_cuore', p + d * r * .10, (r * .20, r * .20, r * .20), om, seg=14)
    for k in range(9): a = 2 * math.pi * k / 9; q = e1 * math.cos(a) + e2 * math.sin(a); c = p + q * r * .32 + d * r * .24; ell(nome + '_stame', c, (r * .070,) * 3, om, seg=8)
def mora_(nome, p, r, m, d=(0, -1, 0), cols=('#1d0b28', '#5a2a62')):
    """una mora: tante palline lucide su un ovetto"""
    p, d = V(*p), V(*d).normalized(); a_ = V(1, 0, 0) if abs(d.x) < .9 else V(0, 0, 1); e1 = (a_ - d * a_.dot(d)).normalized(); e2 = d.cross(e1); D_ = [ell('m', p, (r * .80, r * .80, r * .80), seg=16)]
    for i, (z, q, n) in enumerate(((-.86, .42, 5), (-.42, .80, 8), (.08, .88, 9), (.56, .72, 8), (.98, .34, 4))):
        for k in range(n): a = 2 * math.pi * (k + .5 * (i % 2)) / n; D_.append(ell('m', p + d * (z * r * 1.05) + (e1 * math.cos(a) + e2 * math.sin(a)) * (q * r), (r * .33,) * 3, seg=10))
    o = fuse(nome, D_, max(.0020, r * .095), 1, m); a, b = hexc(cols[0]), hexc(cols[1]); paint(o, lambda x, y, z: mix(a, b, smooth((((V(x, y, z) - p) - d * (V(x, y, z) - p).dot(d)).length / r - .92) / .22))); o['conta'] = 1.5; return o
def campanella(nome, p, d, r, m, cols=('#8a96da', '#b7c2f4', '#fffaf0', '#f6dc8a'), giro=0.0, lungo=.95):
    """la campanella che si apre all'alba: un imbuto con cinque lobi e la stella chiara dentro"""
    P_ = [(.05, -lungo), (.11, -.62 * lungo), (.20, -.30), (.42, -.06), (.74, .05), (.94, .07), (1.0, .045)]; Q = catmull([(a, b, 0) for a, b in P_], 4); N = 50; rows = []
    for k, (c, s_) in enumerate([(c, 1) for c in Q] + [(c, -1) for c in reversed(Q)]):
        row = []
        for j in range(N): a = 2 * math.pi * j / N; lo = max(0, c.x - .5) * 2; rr = c.x * (1 + .055 * lo * math.cos(5 * a + giro)) + (0 if s_ > 0 else .035 * (1 if c.x < .9 else .2)); row.append(V(rr * r * math.cos(a), rr * r * math.sin(a), (c.y + .05 * lo * math.cos(5 * a + giro) - (0 if s_ > 0 else .035)) * r))
        rows.append(row)
    o = mesh(nome, *grid([[V(0, 0, -lungo * r)] * N] + rows + [[V(0, 0, -(lungo + .05) * r)] * N]), m); A_, B_, C_, D_ = (hexc(c) for c in cols)
    def col(x, y, z): q = math.hypot(x, y) / r; a = (5 * math.atan2(y, x) + giro) / (2 * math.pi); s = abs(((a + .5) % 1) - .5); k = mix(D_, C_, smooth((q - .10) / .16)); lim = .30 + .62 * max(0, 1 - s / (.16 * max(.05, 1 - q * .55))) ; return mix(k, mix(A_, B_, smooth((q - .55) / .45)), smooth((q - lim) / .10))
    paint(o, col); return place(o, p, d)
def tralcio(nome, P, r, m, spine=None, passo=.05, seme=2, sl=.020):
    """un ramo sottile con le spine"""
    o = sweep(nome, P, r, m, 1.0, None, 9, 4, True); o['conta'] = 1.5
    if spine:
        z = random.Random(seme); Q = catmull([tuple(p) for p in P], 6); s = 0
        for a, b in zip(Q, Q[1:]):
            s += (b - a).length
            if s > passo: s = 0; T_ = (b - a).normalized(); e = V(z.uniform(-1, 1), z.uniform(-.4, 1), z.uniform(-1, 1)); e = (e - T_ * e.dot(T_)).normalized(); R0 = r if not callable(r) else r(.5); sweep(nome + '_spina', [b, b + e * (R0 + sl * .6) + T_ * sl * .12, b + e * (R0 + sl) + T_ * sl * .38], lambda t: R0 * .78 * (1 - t) + .0006, spine, 1.0, None, 7, 2)
    return o
def ricciolo(nome, p, d, n, r, giri, m, sp=.0036):
    """un viticcio che si arrotola"""
    p, d = V(*p), V(*d).normalized(); n = V(*n); n = (n - d * n.dot(d)).normalized(); e = d.cross(n); c = p + d * r * 1.6; return sweep(nome, [p] + [c + (d * -math.cos(2 * math.pi * giri * t) + e * math.sin(2 * math.pi * giri * t)) * (r * (1 - .72 * t)) + n * (.35 * r * t) for t in (i / 14 for i in range(1, 15))], lambda t: sp * (1 - .6 * t), m, 1.0, None, 7, 3)

# ============================================================ Principe dei rovi
def rovi():
    """Principe dei rovi: corona di tralci con fiori bianco rosa e more, giacca verde bosco con la coda e i ricami di rame, mantellina di foglie, foulard color mora, colletto a foglia"""
    ve, vs, mo, ca, ra, rs = M_('panno_bosco', '#2c5540', 0.60, 0.12), M_('panno_scuro', '#1b3529', 0.60, 0.10), M_('seta_mora', '#8a2f5c', 0.34, 0.40), M_('camicia', '#fff6ea', 0.50, 0.20), M_('rame', '#c77a46', 0.26, 0.50, metal=1.0), M_('ramo', '#6a4338', 0.55, 0.15); sp = M_('spine', '#8c5a48', 0.45, 0.25); pm = mat('petali_rovo', '#ffffff', 0.42, 0.25, vc=True); om = M_('stami', '#e9b243', 0.40, 0.30); mm = mat('more', '#ffffff', 0.16, 1.0, vc=True); z = random.Random(8)
    FO = foglie_mat('foglie_rovo', (('#2f5f41', '#5f9a5c', '#a9cf8c', '#24492f'), ('#234a35', '#427a4e', '#86b577', '#1a3626'), ('#7c3a2c', '#c0714a', '#f0bd86', '#5c2a22'), ('#4d7a3c', '#9cbf5e', '#dcecaa', '#3a5d2e')))
    orecchie_fata(0.190, 0.050, 0.44, -0.34, 0.030); busto('giacca', ve, (0.0690, 0.0585), 0.95)
    for s in SS:      # polsi: velluto scuro, filo di rame, camicia, una fogliolina
        c_, d_ = end(s, 0.95); d_ = d_.normalized(); sweep('polsino_paramano' + sd(s), [c_ - d_ * 0.050, c_ - d_ * 0.025, c_ - d_ * 0.000], (0.0625, 0.0695), vs, res=3, cap=False); cuff('polsino_orlo' + sd(s), c_ - d_ * 0.001, 0.0655, 0.0070, ra, d_)['conta'] = 1.6; cuff('polsino_filo' + sd(s), c_ - d_ * 0.0520, 0.0625, 0.0055, ra, d_)['conta'] = 1.6; place(ell('polsino_fondo' + sd(s), (0, 0, 0), (0.0655, 0.0655, 0.0060), ca, seg=24), c_, d_); sweep('polsino_camicia' + sd(s), [c_ - d_ * 0.004, c_ + d_ * 0.010, c_ + d_ * 0.021], (0.0510, 0.0490), ca, res=2, cap=False)
    # davanti: camicia, foulard color mora, panciotto, doppia fila di bottoni
    panel('camicia', [(0.958, -0.058, 0.058), (0.90, -0.050, 0.050), (0.850, -0.036, 0.036), (0.815, -0.020, 0.020)], ca, 0.0035, 0.003); panel('panciotto', [(0.852, -0.048, 0.048), (0.800, -0.042, 0.042), (0.730, -0.034, 0.034), (0.690, -0.030, 0.030)], mo, 0.0055, 0.004, n=16, k=10)
    for y in (0.815, 0.775, 0.735): ell('panciotto_bottone', on(0, y, 0.0125), (0.0070, 0.0070, 0.0045), ra, seg=14)
    fuse('foulard', [ell('f', on(0, 0.920, 0.013), (0.0300, 0.0210, 0.0190))] + [sweep('f', [on(x * 0.26, 0.910, 0.016), on(x * 0.75, 0.882, 0.026), on(x, 0.846 + 7.0 * x * x, 0.022)], (0.0080, 0.0135), None, 1.0, None, 10, 5) for x in (-0.034, -0.017, 0, 0.017, 0.034)], 0.0036, 2, mo)
    for s in SS:
        panel('risvolto_giacca' + sd(s), [(0.966, s * 0.052, s * 0.094), (0.925, s * 0.052, s * 0.126), (0.890, s * 0.050, s * 0.104), (0.820, s * 0.042, s * 0.072), (0.740, s * 0.034, s * 0.050)], vs, 0.0115, 0.0045, n=22, k=9); sweep('risvolto_filo' + sd(s), [on(s * x, y, 0.0135) for y, x in ((0.948, 0.114), (0.925, 0.126), (0.890, 0.104), (0.820, 0.072), (0.740, 0.050))], 0.0040, ra, 1.2, (0, 0, 1), 9, 4)['conta'] = 1.4
        for y, x in ((0.805, 0.094), (0.755, 0.088), (0.708, 0.082)): q = on(s * x, y, 0.0060); ell('bottone', q, (0.0120, 0.0120, 0.0075), ra, seg=18)['conta'] = 1.3
    # colletto alto, tagliato come due foglie
    CO = lungo_profilo([(0.186, 1.036), (0.156, 1.002), (0.122, 0.972), (0.098, 0.948)])
    def bav(u, v): r, y = CO(v); a = lerp(128, 412, u); e = max(0.0, 1 - min(u, 1 - u) / 0.20); h = e * (1 - v); r2 = r + 0.022 * h; return r2 * math.cos(math.radians(a)), y + 0.046 * h * h + 0.008 * math.cos(2 * math.pi * (u - .5) * 2) * (1 - v), r2 * math.sin(math.radians(a)) * 0.88
    stoffa('bavero', bav, vs, 80, 12, 0.0085); stoffa('bavero_seta', bav, mo, 80, 12, 0.0040, 0.0105); sweep('bavero_filo', [V(*bav(0, v)) for v in (0.9, 0.6, 0.3)] + [V(*bav(k / 40, 0)) for k in range(41)] + [V(*bav(1, v)) for v in (0.3, 0.6, 0.9)], 0.0052, ra, 1.0, None, 8, 2)['conta'] = 1.5
    # mantellina: foglie sovrapposte come le tegole, in fondo quelle di rame
    MA = lungo_profilo([(0.116, 0.982), (0.166, 0.982), (0.226, 0.952), (0.270, 0.882), (0.292, 0.790), (0.300, 0.690)]); mp = lambda a, t: (lambda q: V(q[0] * math.cos(math.radians(a)), q[1], q[0] * math.sin(math.radians(a)) * lerp(0.86, 0.74, smooth(t * 2))))(MA(t)); stoffa('mantellina_base', lambda u, v: mp(lerp(lerp(118, 142, v), 540 - lerp(118, 142, v), u), v * .70) * .985, vs, 64, 12, 0.0060)
    for t0, n, L, W, a0, dove, kk in ((.58, 13, .150, .104, 150, -.002, (2, 2, 2)), (.40, 12, .165, .112, 142, .004, (1, 0, 1)), (.20, 11, .170, .112, 131, .010, (0, 3, 0))):
        for i in range(n):
            a = lerp(a0, 540 - a0, i / (n - 1)) + z.uniform(-2, 2); p, q = mp(a, t0), mp(a, t0 + .06); n_ = (mp(a + 1, t0) - mp(a - 1, t0)).cross(q - p).normalized(); n_ = n_ if n_.dot(V(p.x, .02, p.z)) > 0 else -n_; d = (q - p).normalized(); foglia_('mantellina_foglia', p + n_ * (.006 + dove), d + n_ * .10, n_, L * z.uniform(.92, 1.06), W, FO, kk[i % 3], .10, .16, .40)['conta'] = 4.4
    sweep('mantellina_bordo', [mp(lerp(118, 422, k / 30), .135) + V(0, .006, 0) for k in range(31)], 0.0072, rs, 1.0, None, 9, 2)['conta'] = 1.4
    # la spilla: un fiore di rovo con due more, e un tralcio da una spalla all'altra
    a_, b_ = mp(122, .17) + V(0, .004, .010), mp(58, .17) + V(0, .004, .010); tralcio('spilla_tralcio', [a_, a_.lerp(b_, .25) + V(0, -.030, .034), a_.lerp(b_, .5) + V(0, -.040, .042), a_.lerp(b_, .75) + V(0, -.030, .034), b_], .0062, rs, sp, .036, 4, .014); B_ = V(.070, .917, .196); fiore_rovo('spilla_fiore', B_, (.35, .1, 1), .0380, pm, om); mora_('spilla_mora', V(.040, .878, .196), .0150, mm); mora_('spilla_mora', V(.014, .892, .196), .0125, mm, cols=('#7a1428', '#d0455a')); foglia_('spilla_foglia', B_ + V(.02, .012, -.006), (.9, .35, 0), (0, 0, 1), .062, .038, FO, 0)
    # la coda della giacca: davanti corta, dietro lunga, con il ricamo di rovo in rame
    FA = lungo_profilo([(0.163, 0.696), (0.182, 0.600), (0.212, 0.470), (0.244, 0.320)])
    def fal(u, v): w = abs(2 * u - 1); fine = lerp(1.0, .50, smooth((w - .30) / .70)); t = v * fine; r, y = FA(t); a0 = lerp(97, 150, v ** 1.25); a = math.radians(lerp(a0, 540 - a0, u)); r += 0.013 * smooth(t * 1.2) * math.sin(7 * a); return r * math.cos(a), y, r * math.sin(a) * 0.86
    def ricamo(u, v, mora=False):
        if mora: a, b, c = tinte_('#8a2f5c', '#5f1f44', '#c77a46'); K = a + (b - a) * np.clip(1 - v, 0, 1)[..., None]; X, Y = u * 1.1, v * .40; q = np.abs(np.sin(X * 46 + np.sin(Y * 40) * 1.2) * np.sin(Y * 52)); return sopra_(K, c, .30 * np.clip((q - .86) / .06, 0, 1))
        a, b, cu, cl, pe, ce, me_ = tinte_('#2c5540', '#1f4030', '#c8834c', '#8fb06a', '#f9dfe0', '#e9b243', '#7a2a5a'); X, Y = (u - .5) * 1.20, v * .400; K = a + (b - a) * np.clip(1.1 - v * 1.3, 0, 1)[..., None]; S_ = lambda q, w=.0014: np.clip(q / w + .5, 0, 1); D = np.minimum(Y, (.600 - np.abs(X)) * .9)
        K = sopra_(K, cu, S_(.0075 - D)); K = sopra_(K, cu, S_(.0014 - np.abs(D - .0150)))      # bordo doppio
        on_ = .052 + .018 * np.sin(X * 34); K = sopra_(K, cu, S_(.0030 - np.abs(Y - on_) / np.sqrt(1 + (.018 * 34 * np.cos(X * 34)) ** 2)) * (np.abs(X) < .545)); zz = random.Random(21)
        for k in range(-11, 12):
            x0 = k * .0475; y0 = .052 + .018 * math.sin(x0 * 34); su = 1 if k % 2 else -1; ax, ay = math.cos(1.0 * su + .2), math.sin(1.0 * su + .2); dx, dy = X - x0, Y - y0; s_, w_ = dx * ax + dy * ay, -dx * ay + dy * ax; f = np.clip(1 - np.abs(s_ - .019) / .019, 0, 1); K = sopra_(K, cl, S_(.0090 * f ** .6 - np.abs(w_)) * (f > 0))
            if k % 3 == 0:
                fx, fy = x0 + .022, y0 + .034 * su + .020; an = np.arctan2(Y - fy, X - fx); q = np.hypot(X - fx, Y - fy); K = sopra_(K, pe, S_(.0155 * (.80 + .20 * np.cos(5 * an)) - q)); K = sopra_(K, ce, S_(.0048 - q))
            elif k % 3 == 1:
                for gx, gy in ((0, 0), (.0095, .004), (.003, .0095)): K = sopra_(K, me_, S_(.0060 - np.hypot(X - x0 - .018 - gx, Y - y0 - .030 * su - .012 - gy)))
        return K
    stoffa('falda', fal, disegno('ricamo_rovo', 1280, 427, ricamo, 0.58, 0.14), 120, 24, 0.0095)['conta'] = 1.9; stoffa('falda_fodera', fal, disegno('seta_mora_d', 512, 192, lambda u, v: ricamo(u, v, True), 0.38, 0.30), 90, 16, 0.0040, 0.0118)
    shell('cintura', [(0.1680, 0.708), (0.1740, 0.690), (0.1690, 0.670)], M_('cuoio_scuro', '#4a3029', 0.46, 0.35), th=0.010, n=80); hem('cintura_filo', 0.1725, 0.709, 0.0040, ra); hem('cintura_filo', 0.1725, 0.670, 0.0040, ra); q = V(0, .690, .156); foglia_('fibbia', q + V(-.030, -.004, 0), (1, .1, 0), (0, 0, 1), .062, .040, (ra, 1), 0, .05, .20)['conta'] = 1.5; mora_('fibbia_mora', q + V(.022, -.014, .006), .0110, mm)
    pants(M_('pantaloni', '#3b3440', 0.60, 0.12), 0.232, (0.081, 0.058), None, -0.006); shoes('#4a2f28', '#c77a46', 'boot', 0.245, '#2a1a18')
    for s in SS: [foglia_('stivale_foglia' + sd(s), V(s * .099 + math.cos(a) * .070, .238, -.006 + math.sin(a) * .070), (math.cos(a) * .55, .85, math.sin(a) * .55), (math.cos(a), -.3, math.sin(a)), .066, .044, FO, k, -.12, .16) for a, k in ((s * .2 + (0 if s > 0 else math.pi), 0), (s * 1.0 + (0 if s > 0 else math.pi), 2))]
    # la corona: tre tralci intrecciati, germogli che salgono, fiori, more e foglie tutto intorno
    an = lambda lo, k=0.0, su=0.0: surf(35 + 3.5 * math.cos(math.radians(lo)) + su, lo, .121 + k)
    for f, r in ((0, .0098), (2.1, .0084), (4.2, .0090)): tralcio('corona_ramo', [an(lo, .010 * math.cos(math.radians(lo * 4) + f), 3.4 * math.sin(math.radians(lo * 4) + f)) for lo in range(-180, 181, 12)], r, rs, sp, .050, int(f * 10) + 3, .022)
    for lo, h, pd in ((0, .105, .02), (34, .080, .03), (-34, .086, -.03), (68, .070, .03), (-70, .074, -.03), (108, .080, .02), (-106, .076, -.02), (146, .088, .01), (-148, .084, -.01), (180, .100, 0)):      # i germogli
        b = an(lo); e = out(b).normalized(); t_ = V(math.cos(math.radians(lo)), 0, -math.sin(math.radians(lo))); u_ = V(0, 1, 0); P = [b, b + u_ * h * .5 + e * .016 + t_ * pd * .6, b + u_ * h + e * .020 + t_ * pd * 1.5]; tralcio('corona_germoglio', P, lambda t: .0072 * (1 - .65 * t) + .0006, rs, sp, .030, int(lo) + 200, .016); foglia_('corona_foglia', P[-1] - u_ * .010, u_ + e * .5 + t_ * (.5 if pd > 0 else -.5), e - u_ * .2, .052, .034, FO, 3, .20, .20)['conta'] = 2.4
    for lo, su, r, g in ((22, 1, .0520, .2), (43, -2, .0420, .9), (4, -3, .0350, .5), (-52, 0, .0440, .4), (100, 0, .0450, .7), (-112, 1, .0420, .1), (160, 1, .0520, .3), (184, -2, .0430, .8), (-150, 0, .0400, .5)): b = an(lo, .020, su); fiore_rovo('corona_fiore', b, out(b).normalized() + V(0, .25, 0), r, pm, om, g)
    for lo, su, r, c in ((-20, -2, .0235, 0), (-31, 1, .0200, 0), (-26, -6, .0160, 1), (70, -2, .0215, 0), (78, 1, .0175, 1), (128, -2, .0220, 0), (206, -3, .0235, 0), (217, 1, .0190, 0), (-78, -3, .0200, 0)): b = an(lo, .024, su); mora_('corona_mora', b, r, mm, (0, -1, .1), (('#1d0b28', '#5a2a62'), ('#7a1428', '#d0455a'))[c])
    for lo in (12, 33, 56, 86, 114, 143, 172, 200, 232, 262, 290, 312, 335, 352):      # le foglie, a gruppi di tre
        b = an(lo, .012, -1); e = out(b).normalized(); t_ = V(math.cos(math.radians(lo)), 0, -math.sin(math.radians(lo))); g = 1 if (lo // 10) % 2 else -1
        for k, (q, L) in enumerate(((0, .066), (.95, .050), (-.95, .050))): d = (t_ * g * math.cos(q) + V(0, -.55 * 1, 0) * (.4 + math.sin(q) * g)).normalized(); foglia_('corona_foglia', b, d + e * .35, e, L, L * .66, FO, (0, 1, 3, 2)[(lo // 7 + k) % 4], .22, .18)['conta'] = 2.4

# ============================================================ Fata dell'alba
def alba():
    """Fata dell'alba: quattro ali di libellula trasparenti e iridescenti, vestito che si apre come un fiore (oro, rosa, pesca), campanelle e viticci fra i capelli, gocce di rugiada"""
    global TB
    orr, ru = ORO_(), mat('rugiada', '#e2f4ff', 0.05, 1.0, emit=0.20); ro, pc, vt, cm = M_('seta_rosa', '#e58f9c', 0.34, 0.40), M_('seta_pesca', '#ffd7bd', 0.38, 0.35), M_('viticcio', '#8fae5a', 0.45, 0.30), mat('campanelle', '#ffffff', 0.40, 0.30, vc=True); FO = foglie_mat('foglie_alba', (('#5f8f4a', '#a3c873', '#e0f0b4', '#4d7a3e'), ('#7fa552', '#c6dc86', '#f0f6c8', '#64903f'))); E_ = orecchie_fata(0.182, 0.050, 0.50, -0.34, 0.036)
    o = lathe('busto_pelle', PF, skin, sz=0.84); TB = bvh(o); pr = catmull([(r, y, 0) for r, y in PF], 6); rad = lambda y: next((lerp(a.x, b.x, (y - a.y) / max(1e-6, b.y - a.y)) for a, b in zip(pr, pr[1:]) if a.y <= y <= b.y and b.y > a.y), 0.1)
    def petali(u, v, chiaro=0.0):      # v = 1 dove il petalo nasce
        a, b, c, d, or_ = tinte_('#f3b95c', '#ee8f8c', '#f7b6b4', '#ffe9dc', '#d9a040'); t = 1 - v; x = (u - .5) * 2; K = a + (b - a) * ss_(t / .42)[..., None]; K = K + (c - K) * ss_((t - .38) / .36)[..., None]; K = K + (d - K) * (.85 * ss_((t - .74) / .26))[..., None]; K = K + (np.array([1., .93, .86]) - K) * chiaro; w = np.where(t < .6, .58 + .42 * ss_(t / .6), np.clip(1 - np.clip((t - .6) / .4, 0, 1) ** 1.9, 0, 1)); S_ = lambda q, w_=.0016: np.clip(q / w_ + .5, 0, 1); X = x * w * .11
        for k in (-.78, -.52, -.26, 0, .26, .52, .78): K = sopra_(K, d, .34 * S_(.0013 + .0012 * (k == 0) - np.abs(X - k * w * .11 * ss_(t * 1.6)), .0022) * np.clip(1.15 - t, 0, 1))
        q = np.minimum((1 - np.abs(x)) * w * .11, (1 - t) * .42 * .55); return sopra_(K, or_, S_(.0042 - q))
    m1, m2, uvp = disegno('petalo_alba', 320, 512, petali, 0.42, 0.28), disegno('petalo_alba_chiaro', 256, 384, lambda u, v: petali(u, v, .42), 0.42, 0.28), lambda u, t: ((u + 1) / 2, 1 - t)
    # corpetto: un bocciolo di petali che si apre sul petto
    def edge(a): f, x = math.sin(a), math.cos(a); return 0.868 + 0.030 * math.exp(-((abs(x) - 0.42) / 0.24) ** 2) * max(0, f) - 0.022 * math.exp(-(x / 0.13) ** 2) * max(0, f) - 0.050 * max(0, -f)
    mesh('corpetto', *grid([[V((rad(y) + d) * math.cos(a), y, (rad(y) + d) * math.sin(a) * 0.84) for a in (2 * math.pi * j / 96 for j in range(96)) for y in (lerp(0.565, edge(a), t),)] for t, d in [(i / 20, 0.008) for i in range(21)] + [(1.004, 0.0), (0.97, -0.004)]]), ro); sweep('corpetto_bordo', [V((rad(edge(a)) + 0.0078) * math.cos(a), edge(a), (rad(edge(a)) + 0.0078) * math.sin(a) * 0.84) for a in (2 * math.pi * j / 72 for j in range(73))], 0.0042, orr, res=2, cap=False)
    for a0, L, W, k in ((90, .150, .088, .016), (48, .168, .096, .011), (132, .168, .096, .011), (8, .150, .096, .006), (172, .150, .096, .006), (-40, .130, .100, .006), (220, .130, .100, .006), (-90, .125, .104, .010)):
        a1 = math.radians(a0); w = lambda t: W * .5 * (lerp(.55, 1, smooth(t / .55)) if t < .55 else max(0, 1 - ((t - .55) / .45) ** 1.9)); lamina('corpetto_petalo', lambda u, t: (lambda y, a: V((rad(y) + k + .004 * u + .030 * t ** 4) * math.cos(a), y, (rad(y) + k + .004 * u + .030 * t ** 4) * math.sin(a) * .84))(.712 + L * t, a1 + u * w(t) / .140), m1, 6, 12, .0058, uvp)['conta'] = 1.3
    for s in SS:      # spalline di petali e un viticcio d'oro con la rugiada intorno al braccio
        for k, (g, L) in enumerate(((-.62, .098), (.62, .098), (0, .112))):
            b = V(s * .128, .922, g * .060); d = V(s * 1.0, -.42, g * .85).normalized(); n = V(s * .42, 1, g * .30); n = (n - d * n.dot(d)).normalized(); e = d.cross(n); w = lambda t: .034 * (lerp(.50, 1, smooth(t / .55)) if t < .55 else max(0, 1 - ((t - .55) / .45) ** 1.8)); lamina('spallina' + sd(s), lambda u, t: b + d * (L * t) + e * (u * w(t)) + n * (.022 * math.sin(math.pi * t * .9) + .004 * k - .010 * u * u), m1, 6, 10, .0056, uvp)['conta'] = 1.2
        P = armpts(); H = []
        for i in range(26): t = i / 25; q = P[int(lerp(13, 31, t))]; T_ = (P[min(len(P) - 1, int(lerp(13, 31, t)) + 1)] - P[int(lerp(13, 31, t)) - 1]).normalized(); e1 = T_.cross(V(0, 0, 1)).normalized(); e2 = T_.cross(e1); a = 2 * math.pi * 1.7 * t; c = q + (e1 * math.cos(a) + e2 * math.sin(a)) * (lerp(.0485, .0435, t) + .0030); H.append(V(s * c.x, c.y, c.z))
        sweep('bracciale_viticcio' + sd(s), H, lambda t: .0042, orr, 1.0, None, 8, 3)['conta'] = 2.0; [ell('bracciale_rugiada' + sd(s), H[i] + (H[i] - V(s * P[int(lerp(13, 31, i / 25))].x, P[int(lerp(13, 31, i / 25))].y, P[int(lerp(13, 31, i / 25))].z)).normalized() * .006, (.0078,) * 3, ru, seg=12) for i in (4, 11, 18, 24)]
    sweep('collana', [V(math.cos(a) * .088, .958 - .030 * max(0, math.sin(a)) ** 3, math.sin(a) * .084) for a in (2 * math.pi * k / 40 for k in range(41))], .0032, orr, 1.0, None, 7, 2, False)['conta'] = 1.6; goccia_('collana_goccia', on(0, .902, .010), .0120, ru, orr)['conta'] = 1.5
    # gonna: una corolla di petali, sotto una piu' chiara, e un velo di tulle
    shell('gonna_tulle', [(0.118, 0.700), (0.170, 0.600), (0.225, 0.450), (0.262, 0.300)], pc, wave=0.016, nw=11, th=.006); hem('gonna_tulle_orlo', 0.2585, 0.301, 0.0052, orr, wave=0.016, nw=11)['conta'] = 1.6
    for k in range(7): lamina('gonna_chiara', petalo(64.3 + 51.43 * k, .702, .118, .365, .245, .172, .046, .018, .012), m2, 8, 14, .0060, uvp)['conta'] = 3.4
    for k in range(7): lamina('gonna_petalo', petalo(90 + 51.43 * k, .708, .126, .318, .232, .158, .070, .026, .016), m1, 10, 16, .0068, uvp)['conta'] = 4.0
    for k in range(7): a = math.radians(90 + 51.43 * k); goccia_('gonna_rugiada', V(math.cos(a) * .354, .390, math.sin(a) * .354 * .86), .0085, ru, orr)
    tralcio('cintura', [V(math.cos(a) * (.1420 + .004 * math.sin(6 * a)), .704 + .006 * math.cos(5 * a), math.sin(a) * (.1420 + .004 * math.sin(6 * a)) * .84) for a in (2 * math.pi * k / 48 for k in range(49))], .0080, orr)['conta'] = 1.8
    q = V(.078, .712, .116); campanella('cintura_fiore', q + V(.012, 0, .022), (.45, .25, 1), .046, cm, giro=.6); campanella('cintura_fiore', q + V(-.040, -.012, .026), (-.1, .0, 1), .034, cm, ('#ee98a6', '#ffc6c8', '#fffaf0', '#f6dc8a'), .2); foglia_('cintura_foglia', q + V(.030, -.006, .006), (.8, -.7, .2), (.3, .2, 1), .070, .052, FO, 0); foglia_('cintura_foglia', q + V(-.010, -.012, .010), (-.1, -1, .25), (.1, .2, 1), .064, .046, FO, 1); [ricciolo('gonna_ricciolo', q + V(x, -.014, .020), (x * 6, -1, .55), (0, .3, 1), .020, 1.6, vt) for x in (.016, -.030)]
    legs(skin); shoes('#e9a7a0', '#e6b04c', 'scarpetta', sole='#d9a040')
    for s in SS:      # i nastri delle scarpette e un petalo sulla caviglia
        sweep('calza_nastro' + sd(s), [V(s * .099 + math.cos(a) * (.0560 + .006 * (t)), .135 + .150 * t, lerp(-.032, .002, t) + math.sin(a) * (.0560 + .006 * t)) for t in (k / 24 for k in range(25)) for a in (math.pi / 2 + s * 2 * math.pi * 1.5 * t,)], .0042, ro, 1.8, None, 8, 3)['conta'] = 1.6; campanella('scarpetta_fiore' + sd(s), V(s * .112, .128, .112), (s * .15, .8, .8), .028, cm, ('#8a96da', '#b7c2f4', '#fffaf0', '#f6dc8a'), .4, .5)
    # le ali: vetro leggero con le cellette come quelle delle libellule, rosa all'attacco, oro in mezzo, acqua e lilla in punta
    M = 60; LE, TR = [(0, .010), (.12, .032), (.27, .066), (.44, .106), (.60, .138), (.70, .149), (.760, .146), (.797, .130), (.812, .104)], [(0, -.010), (.11, -.040), (.24, -.084), (.39, -.116), (.54, -.112), (.67, -.068), (.765, .014), (.812, .104)]; a_, b_ = curva2(LE, M), curva2(TR, M)
    def ali(u, v):
        ro_, or_, ac, li, bi, be = tinte_('#ffb7cb', '#ffe4ae', '#b4ece6', '#cdbcff', '#ffffff', '#fff3cf'); X, Y = u * .84, (v - .5) * .34; S_ = lambda q, w=.0016: np.clip(q / w + .5, 0, 1); up, dn = np.interp(X, [p[0] for p in a_], [p[1] for p in a_]), np.interp(X, [p[0] for p in b_], [p[1] for p in b_]); q = np.clip(X / .80 + .55 * (Y - .03) + .04 * np.sin(X * 22 + Y * 30), 0, 1); K = ro_ + (or_ - ro_) * ss_(q / .36)[..., None]; K = K + (ac - K) * ss_((q - .34) / .30)[..., None]; K = K + (li - K) * ss_((q - .68) / .30)[..., None]
        z_ = random.Random(9); P = [((i + .5 + z_.uniform(-.38, .38)) / 32 * .88 - .02, (j + .5 + .5 * (i % 2) + z_.uniform(-.34, .34)) / 12 * .36 - .18) for i in range(32) for j in range(12)]; F1, F2 = np.full(u.shape, 9.), np.full(u.shape, 9.)
        for x, y in P: d = np.hypot((X - x) * .82, Y - y); F2 = np.minimum(F2, np.maximum(F1, d)); F1 = np.minimum(F1, d)
        K = K + (1 - K) * (.30 * np.clip(1 - F1 / .012, 0, 1))[..., None]; K = sopra_(K, bi, .72 * S_(.0021 - (F2 - F1), .0022))
        for k, w in ((.14, .0026), (.33, .0022), (.52, .0024), (.71, .0020), (.88, .0018)): K = sopra_(K, be, .95 * S_(w * (1.15 - X) - np.abs(Y - dn - (up - dn) * k)))
        return sopra_(K, be, .8 * S_(.0052 - np.minimum(up - Y, Y - dn), .0040))
    wm = disegno('ali_alba', 1280, 520, ali, 0.10, 1.0); p_ = next(n for n in wm.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); p_.inputs['Alpha'].default_value = 0.62; wm.surface_render_method = 'BLENDED'
    for s in SS:
        for nome, g, kk, y0, z0, cu in (('ala_alta', .70, 1.00, .862, -.160, -.06), ('ala_bassa', -.34, .66, .800, -.176, .16)):
            def pos(X, Y): c, q = math.cos(g), math.sin(g); X, Y = X * kk, Y * kk * (1 if g > 0 else -1) + cu * X * X; return V(s * (.036 + X * c - Y * q), y0 + X * q + Y * c, z0 - (.16 if g > 0 else .01) * X + .012 * math.sin(7 * X + 2) - .05 * abs(Y))
            pq = lambda u, t: (lambda i: (lerp(b_[i][0], a_[i][0], (u + 1) / 2), lerp(b_[i][1], a_[i][1], (u + 1) / 2)))(min(M, int(round(t * M)))); lamina(nome + sd(s), lambda u, t: pos(*pq(u, t)), wm, 8, M, .0032, lambda u, t: (lambda X, Y: (X / .84, Y / .34 + .5))(*pq(u, t)), 1.0)['conta'] = 1.7; sweep(nome + '_bordo' + sd(s), [pos(*q) for q in a_[::2]] + [pos(*q) for q in b_[::-2]][1:], .0040, orr, 1.0, None, 7, 2, False)['conta'] = 2.0
    # fra i capelli: una ghirlanda di campanelle, foglie, viticci e rugiada, dalla tempia sinistra fino a dietro
    def sui(la, lo, k=0.0): d = vers(la, lo); p, n = chioma(d, k); return p, n
    for la, lo, r, c, g in ((30, 58, .066, 0, .2), (43, 76, .056, 1, .8), (21, 77, .048, 0, .5), (34, 98, .054, 0, .1), (44, 122, .060, 1, .6), (36, 148, .066, 0, .3), (46, 174, .058, 0, .9), (35, 200, .062, 1, .4), (42, 228, .050, 0, .7), (34, 254, .046, 1, .2)): p, n = sui(la, lo, r * .55); campanella('ghirlanda_fiore', p, n + V(0, .15, 0), r, cm, (('#8a96da', '#b7c2f4', '#fffaf0', '#f6dc8a'), ('#ee98a6', '#ffc6c8', '#fffaf0', '#f6dc8a'))[c], g, .55)['conta'] = 1.3
    P = [sui(la, lo, .008)[0] for la, lo in ((24, 48), (30, 62), (35, 80), (37, 98), (40, 120), (40, 146), (41, 172), (39, 200), (38, 226), (34, 250), (27, 268))]; tralcio('ghirlanda_ramo', P, .0074, vt)
    for la, lo, dx, k in ((20, 62, -1, 0), (38, 66, 1, 1), (28, 88, -1, 1), (46, 98, 1, 0), (30, 112, -1, 0), (50, 142, 1, 1), (28, 166, -1, 0), (52, 196, 1, 0), (28, 188, -1, 1), (48, 214, 1, 1), (28, 224, -1, 0), (44, 246, 1, 0), (24, 246, -1, 1)): p, n = sui(la, lo, .012); t_ = n.cross(V(0, 1, 0)).normalized(); foglia_('ghirlanda_foglia', p, V(0, dx, 0) + t_ * .6 * (1 if k else -1) + n * .45, n, .070, .054, FO, k, .20, .20)
    for la, lo, g in ((18, 54, 1), (24, 130, -1), (26, 210, 1), (48, 60, -1)): p, n = sui(la, lo, .020); ricciolo('ghirlanda_ricciolo', p, V(0, -1, 0) + n * .6, n, .024, 1.7, vt, .0042)
    for la, lo in ((56, 30), (52, 58), (58, 100), (60, 150), (58, 200), (16, 150), (10, 176), (14, 204), (2, 160), (-2, 192), (54, -30), (40, -48)): p, n = sui(la, lo, .004); ell('ghirlanda_rugiada', p, (.0105,) * 3, ru, seg=14)
    for (c, e, nn, d, w), s in zip(E_, SS): q = c(.10) - e * (w(.10) * .92) + nn * .004; torus('orecchino', q + V(0, -.008, 0), .0095, .0095, .0028, orr, (math.pi / 2, .5 * s, 0), 18, 7); goccia_('orecchino_goccia', q + V(0, -.044, .002), .0110, ru, orr)

# ============================================================ l'Arciere d'autunno
def elfo():
    """Arciere d'autunno: casacca color petrolio ricamata di foglie, sciarpa ad anello ruggine, sulla schiena un mantello che e' una grande foglia di quercia, arco di ramo vivo con le foglie, frecce con le penne di foglia, foglie e ghiande nella coda"""
    pe, ps, ru, am, cu, c2, li, ra = M_('panno_petrolio', '#2a5560', 0.60, 0.12), M_('panno_notte', '#193840', 0.60, 0.10), M_('lana_ruggine', '#b25c36', 0.72, 0.06), M_('seta_ambra', '#e0a24a', 0.40, 0.30), M_('cuoio', '#6b4130', 0.46, 0.40), M_('cuoio_scuro', '#43291f', 0.48, 0.35), M_('lino', '#f6e9d3', 0.55, 0.15), M_('rame', '#c77a46', 0.26, 0.50, metal=1.0); rs, z = M_('ramo_vivo', '#7c5238', 0.58, 0.15), random.Random(6)
    FO = foglie_mat('foglie_autunno', (('#c4762c', '#f0b84e', '#ffe7a4', '#8f4f22'), ('#8f3d28', '#cf6a3c', '#f6b27a', '#682a1e'), ('#6a2530', '#a8434a', '#e59a84', '#4a1820'), ('#7d8a34', '#b9c25a', '#eef0ac', '#59642a'))); pm = mat('petali_bianchi', '#ffffff', 0.42, 0.25, vc=True)
    orecchie_fata(0.190, 0.050, 0.42, -0.32, 0.030); busto('casacca', pe, (0.0655, 0.0560), 0.72)
    for s in SS:      # maniche di lino che spuntano, bracciali di cuoio con la foglia di rame e i lacci
        P = [V(s * p.x, p.y, p.z) for p in armpts()]; sweep('manica_lino' + sd(s), [P[20], P[24], P[30], P[32]], (0.0520, 0.0480), li); cuff('manica_bordo' + sd(s), P[22], 0.0575, 0.0070, am, P[24] - P[20])['conta'] = 1.5; sweep('bracciale' + sd(s), [P[24], P[27], P[30], P[32]], (0.0565, 0.0510), cu, cap=False); [cuff('bracciale_orlo' + sd(s), P[i], r, 0.0056, ra, P[min(32, i + 1)] - P[i - 1]) for i, r in ((24, .0565), (32, .0505))]
        b, q = P[25], P[31]; d = (q - b).normalized(); n = V(s * .92, .30, .10); n = (n - d * n.dot(d)).normalized(); foglia_('bracciale_foglia' + sd(s), b + n * .0560, d, n, .072, .046, (ra, 1), 0, .06, .10, .42, 0, 6, 10, .0060)['conta'] = 1.6
    # davanti: scollo di lino allacciato, tracolla di cuoio con la fibbia a foglia
    panel('scollo', [(0.955, -0.046, 0.046), (0.88, -0.024, 0.024), (0.825, -0.002, 0.002)], li, 0.0035, 0.003)
    for s in SS: sweep('scollo_bordo', [on(s * x, y, 0.0070) for y, x in ((0.955, 0.048), (0.88, 0.026), (0.822, 0.002))], 0.0050, am, 1.2, (0, 0, 1), 9, 4)['conta'] = 1.4
    for y, w in ((0.890, 0.024), (0.862, 0.017)): [sweep('scollo_laccio', [on(-s * w, y + 0.010, 0.0090), on(s * w, y - 0.010, 0.0090)], 0.0030, cu, 1.0, None, 7, 4) for s in SS]
    TR = [on(0.118, 0.905, 0.010), on(0.080, 0.850, 0.0115), on(0.030, 0.790, 0.0115), on(-0.028, 0.735, 0.0115), on(-0.092, 0.690, 0.0115)]; sweep('tracolla', TR, 0.0062, cu, 3.2, (0, 0, 1), 12, 6)['conta'] = 1.5; foglia_('tracolla_foglia', on(0.066, 0.842, 0.0190), (-.72, -.68, 0), (0, 0, 1), .070, .048, (ra, 1), 0, .05, .10, .42, 0, 6, 10, .0070)['conta'] = 1.5
    # la sciarpa ad anello: tre giri morbidi di lana, con un filo d'ambra
    for k, (r, y, th, dy) in enumerate(((.128, .944, .0300, .010), (.112, .968, .0270, .014), (.140, .922, .0230, .008))): an = lambda a: V((r + .006 * math.sin(3 * a + k * 2)) * math.cos(a), y + dy * math.sin(2 * a + k * 1.7) - .016 * max(0, math.sin(a)) ** 2, .004 + (r + .006 * math.sin(3 * a + k * 2)) * .86 * math.sin(a)); sweep('bavero_sciarpa', [an(2 * math.pi * i / 32) for i in range(33)], lambda t: th * (1 + .10 * math.sin(2 * math.pi * (5 * t + k * .3))), ru, 1.15, None, 14, 3, False)['conta'] = 1.3
    an = lambda a: V(.151 * math.cos(a), .929 + .008 * math.sin(2 * a + 3.4) - .018 * max(0, math.sin(a)) ** 2, .004 + .131 * math.sin(a)); sweep('bavero_filo', [an(2 * math.pi * i / 32) + V(math.cos(a_), 0, math.sin(a_)) * .0150 for i in range(33) for a_ in (2 * math.pi * i / 32,)], .0050, am, 1.0, None, 8, 2, False)['conta'] = 1.5
    # la falda della casacca: orlo a foglia, ricami d'ambra
    FA = lungo_profilo([(0.163, 0.692), (0.182, 0.600), (0.212, 0.490), (0.238, 0.400)]); NP = 7
    def orlo_(u): d = abs(2 * ((u * NP) % 1) - 1); return .80 + .20 * (1 - d) ** 1.15
    def fal(u, v): t = v / .74 * .80 if v < .74 else lerp(.80, orlo_(u), (v - .74) / .26); r, y = FA(t); a = math.radians(lerp(94, 446, u)); r += .012 * smooth(t) * math.cos(2 * math.pi * NP * u + math.pi); return r * math.cos(a), y, r * math.sin(a) * .86
    def ric(u, v):
        a, b, c1, c2_, or_ = tinte_('#2a5560', '#1c3f49', '#e0a24a', '#c0673a', '#e9b65c'); X, Y = (u - .5) * 1.24, v * .300; K = a + (b - a) * np.clip(1.05 - v * 1.2, 0, 1)[..., None]; S_ = lambda q, w=.0014: np.clip(q / w + .5, 0, 1); d = np.abs(2 * ((u * NP) % 1) - 1); H = (1 - (.80 + .20 * (1 - d) ** 1.15)) * .300; D = (Y - H) * .86; K = sopra_(K, c1, S_(.0085 - D)); K = sopra_(K, c1, S_(.0014 - np.abs(D - .0165)))
        for k in range(NP):      # una foglia ricamata in ogni punta
            x0 = ((k + .5) / NP - .5) * 1.24
            for an_, L, col in ((1.571, .080, c1), (.85, .058, c2_), (2.29, .058, c2_)): dx, dy = X - x0, Y - .034; ax, ay = math.cos(an_), math.sin(an_); s_, w_ = dx * ax + dy * ay - .006, -dx * ay + dy * ax; f = np.clip(s_ / L, 0, 1); w = .0140 * np.sin(np.pi * f ** .8) ** .8 * (.80 + .20 * np.cos(2 * np.pi * (3.0 * f + .5))); K = sopra_(K, col, S_(w - np.abs(w_)) * (s_ > 0) * (s_ < L)); K = sopra_(K, a, .8 * S_(.0009 - np.abs(w_)) * (s_ > 0) * (s_ < L * .9))
        return K
    stoffa('falda', fal, disegno('ricamo_foglie', 1280, 320, ric, 0.58, 0.14), 126, 20, 0.0095, 0.0, lambda u, v: (u, 1 - (v / .74 * .80 if v < .74 else lerp(.80, orlo_(u), (v - .74) / .26))))['conta'] = 1.7; stoffa('falda_fodera', fal, ru, 84, 12, 0.0040, 0.0118)
    shell('cintura', [(0.1680, 0.710), (0.1750, 0.690), (0.1690, 0.668)], cu, th=0.011, n=80); hem('cintura_filo', 0.1728, 0.711, 0.0040, ra); hem('cintura_filo', 0.1728, 0.668, 0.0040, ra); foglia_('fibbia', V(-.040, .688, .160), (1, .05, 0), (0, 0, 1), .082, .056, (ra, 1), 0, .04, .12, .42, 0, 6, 10, .0080)['conta'] = 1.6; o = ell('falda_borsa', (-0.158, 0.612, 0.092), (0.046, 0.050, 0.030), cu, (0, .95, 0)); ell('falda_borsa_patta', (-0.166, 0.634, 0.098), (0.047, 0.030, 0.034), c2, (0, .95, 0)); ell('falda_borsa_bottone', (-0.190, 0.616, 0.122), (0.0085,) * 3, ra, seg=12)
    pants(M_('pantaloni', '#42312e', 0.62, 0.10), 0.236, (0.081, 0.060), None, -0.006); shoes('#6b4130', '#b25c36', 'boot', 0.245, '#33201a')
    for s in SS: [foglia_('stivale_foglia' + sd(s), V(s * .099 + math.cos(a) * .066, .232, -.006 + math.sin(a) * .066), (math.cos(a) * .45, -1, math.sin(a) * .45), (math.cos(a), .35, math.sin(a)), .078, .052, FO, k, .05, .14, .42, 0) for a, k in ((s * .25 + (0 if s > 0 else math.pi), 0), (s * 1.15 + (0 if s > 0 else math.pi), 1), (s * -.75 + (0 if s > 0 else math.pi), 2))]
    # il mantello: una foglia di quercia che parte dalle spalle e finisce a punta
    MA = lungo_profilo([(0.120, 0.976), (0.176, 0.968), (0.222, 0.926), (0.246, 0.840), (0.266, 0.700), (0.292, 0.540), (0.322, 0.385)]); CA = catmull([(0, .62, 0), (.10, .96, 0), (.24, 1.0, 0), (.45, .93, 0), (.66, .74, 0), (.84, .46, 0), (1, .03, 0)], 8)
    def amp(t): j = next((i for i in range(len(CA) - 1) if CA[i + 1].x >= t), len(CA) - 2); q = CA[j].lerp(CA[j + 1], (t - CA[j].x) / max(1e-6, CA[j + 1].x - CA[j].x)).y; return 86 * q * (1 - .15 * smooth((t - .16) / .12) * (1 + math.cos(2 * math.pi * (3.1 * t - .02))) * .5 * 1.6)
    def man(u, t): r, y = MA(t); a = math.radians(270 + u * amp(t)); r += .012 * (1 - u * u) * math.sin(math.pi * t) + .010 * t * math.cos(u * 7); return r * math.cos(a), y - .018 * t * u * u, r * math.sin(a) * lerp(.84, .76, smooth(t * 2)) - .004
    def foglia_grande(u, v):
        a, b, c, ve, bo = tinte_('#eeb04a', '#cf7436', '#9a3c30', '#ffe3a0', '#7a3120'); x = np.abs(u - .5) * 2; t = v; K = a + (b - a) * ss_(x * .75 + t * .55 - .10)[..., None]; K = K + (c - K) * (.80 * ss_((x - .62) / .38) * .9 + .60 * ss_((t - .60) / .40))[..., None].clip(0, 1); S_ = lambda q, w=.0045: np.clip(q / w + .5, 0, 1); n_ = np.sin(u * 90) * np.sin(v * 70 + 3 * np.sin(u * 20)); K = K * (1 + .018 * n_)[..., None]
        for t0, t1 in ((.02, .16), (.18, .38), (.34, .66), (.52, .90), (.70, 1.02)): yy = t0 + (t1 - t0) * x ** 1.25; K = sopra_(K, ve, .78 * S_(.0090 * (1 - .65 * x) - np.abs(t - yy)) * (x < .96)); [None for _ in ()]
        K = sopra_(K, ve, .95 * S_(.022 * (1 - .75 * t) - x, .010)); return sopra_(K, bo, .85 * S_(x - .945, .020))
    lamina('mantello_foglia', man, disegno('foglia_di_quercia', 768, 640, foglia_grande, 0.50, 0.22), 24, 40, 0.0090, lambda u, t: ((u + 1) / 2, t), .45)['conta'] = 2.6
    for s in SS: foglia_('mantellina_foglia' + sd(s), V(s * .108, .984, .030), (s * .93, -.34, .26), (s * .35, 1, .15), .150, .112, FO, 0 if s > 0 else 1, .34, -.12, .42, 2.4)['conta'] = 1.3; foglia_('mantellina_foglia' + sd(s), V(s * .112, .990, -.040), (s * .90, -.36, -.26), (s * .35, 1, -.15), .140, .104, FO, 1 if s > 0 else 0, .34, -.12, .42, 2.4)['conta'] = 1.3
    # l'arco: un ramo vivo, con l'impugnatura di cuoio, foglie e due fiori bianchi
    A_, B_ = V(-.275, .345, -.300), V(.470, 1.470, -.290); d = (B_ - A_).normalized(); p = V(d.y, -d.x, 0); AR = lambda t: A_.lerp(B_, t) + p * (.165 * math.sin(math.pi * t) ** .85 - .030 * math.exp(-((t - .03) / .05) ** 2) - .030 * math.exp(-((t - .97) / .05) ** 2)); N_ = [i / 24 for i in range(25)]
    sweep('arco', [AR(t) for t in N_], lambda t: .0085 + .0105 * math.sin(math.pi * t) + .0022 * math.sin(t * 40) ** 2, rs, 1.0, None, 10, 3)['conta'] = 1.8; sweep('arco_impugnatura', [AR(t) for t in (.44, .48, .52, .56)], .0225, ru, 1.0, None, 12, 4); [cuff('arco_anello', AR(t), .0215, .0046, ra, AR(t + .01) - AR(t - .01)) for t in (.435, .565)]; sweep('corda', [AR(.015), AR(.985)], .0032, li, 1.0, None, 6, 1)['conta'] = 2.0
    for t, L, su, k in ((.66, .070, 1, 0), (.72, .078, -1, 1), (.79, .074, 1, 3), (.85, .070, -1, 0), (.91, .066, 1, 1), (.965, .074, 1, 0), (.30, .066, -1, 1), (.22, .060, 1, 0)): q = AR(t); T_ = (AR(min(1, t + .01)) - AR(t - .01)).normalized(); e = V(T_.y, -T_.x, 0) * su; sweep('arco_rametto', [q, q + (T_ + e * .8) * .020, q + (T_ + e * 1.2) * .034], lambda t: .0052 * (1 - .5 * t), rs, 1.0, None, 7, 3); foglia_('arco_foglia', q + (T_ + e * 1.1) * .028, T_ + e * 1.2, (0, .1, -1) if z.random() < .6 else (0, .1, 1), L, L * .66, FO, k, .16, .16, .42, 0)
    for t, su in ((.76, -1), (.88, 1)): q = AR(t); T_ = (AR(t + .01) - AR(t - .01)).normalized(); e = V(T_.y, -T_.x, 0) * su; fiore_rovo('arco_fiore', q + e * .024 + V(0, 0, -.016), (e.x * .5, e.y * .5, -1), .0270, pm, am, .3, ('#ffe9c2', '#ffffff'))
    # la faretra con le frecce: al posto delle penne, foglie
    q0, q1 = V(.095, .540, -.238), V(-.235, 1.045, -.236); d = (q1 - q0).normalized(); canna('faretra', q0, q1, [(.001, 0), (.030, 0), (.036, .04), (.0400, .5), (.0445, 1.0), (.0380, 1.0), (.0360, .94), (.001, .94)], cu)['conta'] = 1.4; [cuff('faretra_anello', q0.lerp(q1, t), r, .0060, ra, d) for t, r in ((.06, .0365), (.52, .0400), (.985, .0440))]; n_ = V(0, 0, -1); n_ = (n_ - d * n_.dot(d)).normalized(); foglia_('faretra_foglia', q0.lerp(q1, .62) + n_ * .0410, d, n_, .120, .062, (ra, 1), 0, .04, .05, .42, 2.4, 6, 24, .0060); e1, e2 = d.cross(n_), n_
    for i in range(6): a = 2 * math.pi * i / 6; o_ = (e1 * math.cos(a) + e2 * math.sin(a)) * (.0235 if i else 0); l = (.135, .150, .120, .145, .128, .155)[i]; dd = (d + o_ * 2.2).normalized(); b = q1 - d * .02 + o_; sweep('freccia', [b, b + dd * l], .0050, rs, 1.0, None, 7, 1); [foglia_('freccia_foglia', b + dd * (l - .082), dd + e_ * .22, e_.cross(dd), .088, .046, FO, (0, 1, 3, 0, 2, 1)[i], -.05, .06, .46, 0, 4, 8, .0040) for e_ in (e1 * math.cos(a) + e2 * math.sin(a), -(e1 * math.cos(a) + e2 * math.sin(a)))]
    # nella coda: un cordino, foglie di quercia e due ghiande
    NO = surf(55, 180, .085); ax = V(0, .42, -1).normalized(); [cuff('elastico_cuoio', NO + ax * k, .0560, .0090, cu, ax) for k in (.016, .033)]; cuff('elastico_rame', NO + ax * .048, .0555, .0055, ra, ax)['conta'] = 1.6
    for a, L, k, lb in ((.25, .135, 0, 2.4), (1.15, .120, 1, 2.4), (2.05, .130, 0, 2.4), (2.95, .125, 2, 2.4), (3.60, .100, 3, 0), (-.45, .100, 3, 0)): e = V(math.cos(a), math.sin(a) * .9, math.sin(a) * .38); foglia_('fermaglio_foglia', NO + e * .050 + ax * .012, e + ax * .30, ax + V(0, .15, 0), L, L * .74, FO, k, .20, .12, .42, lb)['conta'] = 1.3
    for x, y in ((-.072, -.030), (.074, -.040)): c = NO + V(x, y, -.030); ell('fermaglio_ghianda', c, (.0165, .0225, .0165), M_('ghianda', '#b98243', 0.30, 0.7), seg=16); ell('fermaglio_ghianda_cappello', c + V(0, .0140, 0), (.0195, .0130, .0195), c2, seg=16); sweep('fermaglio_ghianda_gambo', [c + V(0, .022, 0), c + V(-x * .2, .048, .010)], .0036, c2, 1.0, None, 6, 2)
    for s in SS: b = surf(-12, s * 91, .030); torus('orecchino', b + V(0, -.020, .004), .0135, .0135, .0036, ra, (math.pi / 2, .5 * s, 0), 20, 7)['conta'] = 1.5
