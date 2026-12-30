# What is in the house: walls, doors, windows, lamps, furniture, crockery. Everything stands on y = 0 around its own middle, its front towards +z. 20 metres of the game = 1 real metre.
from kit import *
V_ = lambda p: p.luce('v')
NOTTE_ = lambda k=.16: E_((.62, .78, 1.0), k, 'm') + ('notte',) # a pane with the stormy night behind it: the game draws there the garden, the drops, the lightning (kind 'notte' of villa_casa.js)
ORO, OTTONE, ARGENTO, RAME, FERRO = (.90, .62, .28), (.80, .56, .27), (.86, .85, .82), (.86, .42, .24), (.20, .20, .22)
CERA, PORC, AVORIO = (.92, .84, .66), (.86, .85, .81), (.80, .74, .62)
VERDE, BORDO, BLU, NOCE = tuple(srgb(0x3f5a47)), tuple(srgb(0x6d1d2a)), tuple(srgb(0x2c3f5e)), (1.0, .92, .86)
# ---------- walls ----------
# a wall from a to b (x, z), its front on the left of the way from a to b; holes [(x0, x1, y0, y1)] measured along it
def muro(a, b, y0, y1, buchi=(), mat='damasco', c=(1, 1, 1), sp=0, mb=None, cb=(1, 1, 1)):
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); d = (b - a) / L; X = sorted({0, L, *[max(0, min(L, q)) for h in buchi for q in h[:2]]}); Y = sorted({y0, y1, *[max(y0, min(y1, q)) for h in buchi for q in h[2:4]]}); R = Pz(); pt = lambda x, y, z=0: (a[0] + d[0] * x + d[1] * z, y, a[1] + d[1] * x - d[0] * z)
    piena = lambda x, y: not any(h[0] - 1e-6 < x < h[1] + 1e-6 and h[2] - 1e-6 < y < h[3] + 1e-6 for h in buchi)
    for j in range(len(Y) - 1): # each band in the longest pieces
        i = 0
        while i < len(X) - 1:
            if not piena((X[i] + X[i + 1]) / 2, (Y[j] + Y[j + 1]) / 2): i += 1; continue
            k = i
            while k + 1 < len(X) - 1 and piena((X[k + 1] + X[k + 2]) / 2, (Y[j] + Y[j + 1]) / 2): k += 1
            x0, x1 = X[i], X[k + 1]; o = np.array(pt(x1, Y[j])); R += piano(o, np.array(pt(x0, Y[j])) - o, np.array(pt(x1, Y[j + 1])) - o, mat, c, uv0=(-x1, Y[j])); i = k + 1
    if sp: # the thickness of the wall seen inside its holes
        for x0, x1, h0, h1 in buchi:
            for p, q, r, s in ((pt(x0, h0), pt(x0, h0, -sp), pt(x0, h1), 0), (pt(x1, h0, -sp), pt(x1, h0), pt(x1, h1, -sp), 0), (pt(x0, h1), pt(x0, h1, -sp), pt(x1, h1), 1), *([(pt(x1, h0), pt(x1, h0, -sp), pt(x0, h0), 1)] if h0 > y0 + .01 else [])): p, q, r = map(np.array, (p, q, r)); R += piano(q, p - q, r - p, mb or mat, cb)
    return R
def lungo(a, b, x, y, z=0, giro=0): a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); return T(a[0] + d[0] * x + d[1] * z, y, a[1] + d[1] * x - d[0] * z) @ RY(math.atan2(d[1], -d[0]) + giro) # a place on a wall: things put there turn their back to it
def tratti(L, buchi, y0, y1): # the free stretches of a band of the wall
    o = [(0, L)]
    for h in buchi:
        if h[2] < y1 - .01 and h[3] > y0 + .01: o = [q for a, b in o for q in ((a, min(b, h[0])), (max(a, h[1]), b)) if q[1] - q[0] > .5]
    return o
def modanatura(a, b, y, pr, mat='legno', c=(1, 1, 1), buchi=(), alto=1): # a moulding along a wall: profile [(out, up)]
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); d = (b - a) / L; R = Pz()
    for p, q in tratti(L, buchi, y, y + alto): R += cornice([(x, h + y) for x, h in pr], [a + d * p, a + d * q], mat, c)
    return R
ZOCCOLO = [(0, 2.6), (.35, 2.5), (.45, 2.1), (.9, 1.9), (.9, 0)]; ZOCC = ZOCCOLO[::-1]; REGOLO = [(0, 0), (.5, .15), (.95, .7), (1.0, 1.0), (.6, 1.25), (0, 1.35)]
CIMASA = [(0, 0), (.5, .1), (.6, .9), (1.4, 1.5), (2.4, 3.0), (2.8, 3.2), (2.8, 3.9), (4.2, 4.6), (4.6, 5.4), (4.6, 6)]
def boiserie(a, b, y0, h, passo=11, buchi=(), mat='legno', c=(1, 1, 1)): # panelled wood: a board and raised panels with bevelled edges
    a_, b_ = np.array(a, float), np.array(b, float); L = np.linalg.norm(b_ - a_); R = muro(a, b, y0, y0 + h, buchi, mat, c)
    for p, q in tratti(L, buchi, y0, y0 + h):
        n = max(1, round((q - p) / passo)); w = (q - p) / n
        for i in range(n): R += pannello(w - 2.6, h - 5.2, mat, c).t(lungo(a, b, p + (i + .5) * w, y0 + h / 2 + .4, .02))
    return R + modanatura(a, b, y0, ZOCC, mat, c, buchi, 2) + modanatura(a, b, y0 + h, REGOLO, mat, c, buchi)
def pannello(w, h, mat='legno', c=(1, 1, 1), s=.45): # a raised panel, standing in the plane z = 0 around its middle
    o = [(1, 0), (1, s), (1 - 0, s)]; R = Pz(); a = (w / 2, h / 2); b = (w / 2 - .5, h / 2 - .5); e = (w / 2 - 1.9, h / 2 - 1.9); k = lambda q, z: [np.array((sx * q[0], sy * q[1], z)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; A, B, D = k(a, 0), k(b, s), k(e, s * .3)
    for P, Q in ((A, B), (B, D)):
        for i in range(4): j = (i + 1) % 4; R += pelle([[P[i], P[j]], [Q[i], Q[j]]], mat, c)
    return R + piano(D[0], D[1] - D[0], D[3] - D[0], mat, c)
def cassettoni(x0, x1, z0, z1, y, passo, mat='legno', c=(1, 1, 1), alto=4, largo=3, fondo='legno', cf=(1, 1, 1)): # a ceiling of beams and coffers, seen from below
    R = piano((x0, y, z0), (x1 - x0, 0, 0), (0, 0, z1 - z0), fondo, cf); nx, nz = max(1, round((x1 - x0) / passo)), max(1, round((z1 - z0) / passo)); w, d = (x1 - x0) / nx, (z1 - z0) / nz
    for i in range(nx + 1): R += cubo(largo, alto, z1 - z0, mat, c, 'Xxy').t(T(x0 + i * w, y - alto, (z0 + z1) / 2))
    for j in range(nz + 1): R += cubo(x1 - x0, alto * .82, largo * .86, mat, c, 'Zzy').t(T((x0 + x1) / 2, y - alto * .8, z0 + j * d))
    return R
# ---------- doors, windows, curtains ----------
def anta(w, h, mat='legno', c=(1, 1, 1), righe=(.30, .52, .18), oblo=0): # a leaf of a door, hinge on its left edge (x = 0..w), thin, two faces
    R = Pz(); s = .9
    for sd in (1, -1):
        F = piano((0, 0, s / 2), (w, 0, 0), (0, h, 0), mat, c); y = 2.2; H = h - 4.4 - 1.4 * (len(righe) - 1)
        for i, q in enumerate(righe):
            k = q * H
            if oblo and i == len(righe) - 1: F += cerchio(oblo, .7, 28, 'metallo', OTTONE).t(T(w / 2, y + k / 2, s / 2)) + disco(oblo, 28, 'opaco', (1, 1, 1)).luce(E_(0xffcf8a, .9)).t(T(w / 2, y + k / 2, s / 2 + .15) @ RX(PI / 2))
            else: F += pannello(w - 3.2, k, mat, c).t(T(w / 2, y + k / 2, s / 2))
            y += k + 1.4
        R += F if sd > 0 else F.t(T(w, 0, 0) @ RY(PI))
    R += piano((w, 0, s / 2), (0, 0, -s), (0, h, 0), mat, c) + piano((0, 0, -s / 2), (0, 0, s), (0, h, 0), mat, c) + piano((0, h, s / 2), (w, 0, 0), (0, 0, -s), mat, c); return R
def cerchio(r, s, n, mat, c=(1, 1, 1), m=8): t = np.linspace(0, 2 * PI, n + 1); q = np.linspace(0, 2 * PI, m + 1); P = np.stack([np.stack([(r + s * np.cos(q)) * math.cos(a), (r + s * np.cos(q)) * math.sin(a), s * np.sin(q)], 1) for a in t], 1); return pelle(P, mat, c) # a ring standing in the plane z = 0
def maniglia(): return V_(tornio([(.5, 0), (.62, .1), (.62, .3), (.25, .4), (.22, .9), (.55, 1.1), (.72, 1.5), (.55, 1.95), (.02, 2.1)], 12, 'metallo', OTTONE).t(RX(PI / 2)))
def stipite(w, h, mat='legno', c=(1, 1, 1), l=3.4, fr=True): # the frame round a door w x h and the board above it
    pr = [(0, 0), (0, .9), (.6, 1.3), (l - .9, 1.0), (l, 1.6), (l, 0)]; L = [(w / 2, 0), (w / 2, h), (-w / 2, h), (-w / 2, 0)]; R = Pz()
    R += cornice(pr[::-1], [(p[0], -p[1]) for p in L[::-1]], mat, c).t(RX(PI / 2))
    if fr: R += cubo(w + 2 * l + 1.6, 4.2, 1.8, mat, c, 'XxYyZ', .3).t(T(0, h + l, .9)) + cubo(w + 2 * l + 4.4, 1.3, 3.0, mat, c, 'XxYyZ', .3).t(T(0, h + l + 4.2, 1.5))
    return R
def finestra(w, h, nx=2, ny=4, mat='legno', c=(.95, .9, .84), cielo=.16, arco=False): # a tall window: frame, bars, glass that the lightning lights up
    R = stipite(w, h, mat, c, 2.4, False) + cubo(w + 7, 1.2, 4.4, mat, c, 'XxYyZ', .25).t(T(0, -1.2, 1.4)) + piano((-w / 2, 0, -2.6), (w, 0, 0), (0, h, 0), 'liscio').luce(NOTTE_(cielo))
    for o, a, b in (((-w / 2, 0, .2), (0, 0, -2.8), (0, h, 0)), ((w / 2, 0, -2.6), (0, 0, 2.8), (0, h, 0)), ((-w / 2, h, .2), (0, 0, -2.8), (w, 0, 0)), ((-w / 2, 0, -2.6), (0, 0, 2.8), (w, 0, 0))): R += V_(piano(o, a, b, mat, c))
    for i in range(nx + 1): R += V_(cubo(.55 if 0 < i < nx else 1.0, h, .8, mat, c, 'XxZ')).t(T(-w / 2 + i * w / nx, 0, -2.0))
    for j in range(ny + 1): R += V_(cubo(w, .5 if 0 < j < ny else 1.0, .8, mat, c, 'YyZ')).t(T(0, j * h / ny - (.5 if j else 0), -2.0))
    return R
def tenda(w, h, lato=1, mat='velluto', c=BORDO, n=7, raccolta=.35): # a curtain gathered at one side by a cord
    N = n * (8 if DET[0] > .8 else 5); M = 14 if DET[0] > .8 else 9; P = []
    for j in range(M + 1):
        t = j / M; y = h * t; k = 1 - (1 - raccolta) * math.exp(-((t - .30) / .20) ** 2) if t < .30 else 1 - (1 - raccolta) * math.exp(-((t - .30) / .26) ** 2); r = []
        for i in range(N + 1): f = i / N; x = f * w * k; a = 2 * PI * f * n; r.append((lato * x, y, .9 + .8 * math.sin(a) * (.55 + .45 * k) + .25 * math.sin(a * .5 + 1)))
        P.append(r)
    P = np.array(P); P = P if lato > 0 else P[:, ::-1]; R = pelle(P, mat, c); return R + V_(cerchio(w * raccolta * .5, .28, 14, 'metallo', ORO, 6).t(T(lato * w * raccolta * .5, h * .30, .9) @ RX(PI / 2) @ S(1, .5, 1)))
def mantovana(w, c=BORDO, h=6): # the short curtain above, in swags, with a gold edge
    N = 60; r = []; b = []
    for i in range(N + 1): f = i / N; x = (f - .5) * w; g = abs(math.sin(f * PI * 3)); r.append((x, 0, 2.2)); b.append((x, -h * (.55 + .45 * g), 2.2 + .7 * math.sin(f * 40)))
    return pelle([b, r], 'velluto', c) + V_(tubo(b, .22, 5, 'metallo', ORO, False))
# ---------- light ----------
def fiamma(k=1.0): return tornio([(.01, 0), (.16 * k, .25 * k), (.20 * k, .5 * k), (.10 * k, .95 * k), (.01, 1.35 * k)], 7, 'liscio', ang=180).luce(E_((1.0, .56, .16), 5.0) + ('fiamma',))
def candela(h=5, r=.42, fi=True): return V_(tornio([(r, 0), (r, h - .2), (r * .8, h), (r * .35, h - .12), (.02, h - .1)], 9, 'liscio', CERA) + tubo([(0, h - .1, 0), (.04, h + .35, 0)], .05, 4, 'opaco', (.03, .02, .02), False)) + (fiamma(.9).t(T(0, h + .2, 0)) if fi else Pz())
def candelabro(n=4, h=9, c=ARGENTO, r=3.0): # silver, n arms round one candle
    R = V_(tornio([(1.9, 0), (1.95, .25), (1.5, .6), (.55, 1.0), (.35, 1.7), (.6, 2.2), (.3, 2.8), (.28, h * .45), (.65, h * .5), (.3, h * .56), (.26, h * .78), (.62, h * .82), (.75, h * .86), (.5, h * .87)], 12, 'metallo', c)); R += candela(4).t(T(0, h * .86, 0)); L = [(0, h * .86 + 5.2, 0)]
    for i in range(n):
        a = 2 * PI * i / n + .4; q = np.linspace(0, 1, 9); P = [(r * t, h * .52 - 1.1 * math.sin(t * PI) + (h * .26) * t * t, 0) for t in q]; A = tubo(P, .17, 6, 'metallo', c, False) + tornio([(.12, 0), (.7, .15), (.75, .35), (.4, .4)], 9, 'metallo', c).t(T(r, h * .78, 0)); R += V_(A).t(RY(a)) + candela(3.4, .36).t(RY(a) @ T(r, h * .78 + .35, 0)); L.append((r * math.cos(a), h * .78 + 4.9, -r * math.sin(a)))
    return R, L
def lampadario(r=11, n=10, piani=2, c=ORO, catena=12): # a chandelier: a turned stem, arms with candles on one or two rings, strings of crystals. Its hook is at y = 0, it hangs down
    H = r * 1.25; R = V_(tornio([(.02, -H - 2.2), (.7, -H - 1.6), (.35, -H - 1.0), (1.5, -H), (1.9, -H + 1.0), (.8, -H + 2.0), (.45, -H + 3.4), (1.1, -H * .62), (.4, -H * .52), (.35, -H * .3), (1.0, -H * .22), (.3, -H * .12), (.12, 0)], 12, 'metallo', c)) + V_(tubo([(0, 0, 0), (0, catena, 0)], .16, 5, 'metallo', c, False)); L = []
    for k in range(piani):
        q = r * (1 - .42 * k); y0 = -H + 1.2 + k * H * .44; m = n if k == 0 else max(5, n * 2 // 3)
        for i in range(m):
            a = 2 * PI * (i + .5 * k) / m; t = np.linspace(0, 1, 10); P = [(q * x, y0 - 1.8 * math.sin(x * PI) * (1 - x * .3) + 2.4 * x * x, 0) for x in t]; A = tubo(P, .19, 5, 'metallo', c, False) + tornio([(.15, 0), (1.0, .2), (1.05, .45), (.5, .5)], 9, 'metallo', c).t(T(q, y0 + 2.4, 0)); R += V_(A).t(RY(a)) + candela(3.2, .36).t(RY(a) @ T(q, y0 + 2.8, 0)); L.append((q * math.cos(a), y0 + 7.2, -q * math.sin(a)))
            b = 2 * PI * (i + 1 + .5 * k) / m; A0, B0 = np.array([q * math.cos(a), y0 + 2.4, -q * math.sin(a)]), np.array([q * math.cos(b), y0 + 2.4, -q * math.sin(b)])
            for j in range(1, 8): x = j / 8; p = A0 * (1 - x) + B0 * x; p[1] -= 2.0 * math.sin(x * PI); R += gemma(.30 if j != 4 else .46).t(T(*p))
            top = np.array([0, -H * .22 if k == piani - 1 else y0 + H * .44, 0])
            for j in range(1, 9): x = j / 9; p = top * (1 - x) + A0 * x; p[1] -= 1.6 * math.sin(x * PI); R += gemma(.24).t(T(*p))
    return R, L
def gemma(r): P = tornio([(.001, -1.5 * r), (r, 0), (.001, 1.1 * r)], 5, 'metallo', (1.0, .96, .88), 10); return V_(P)
def applique(c=OTTONE, n=2): # a lamp on the wall
    R = V_(tornio([(1.5, 0), (1.5, .3), (.9, .6), (.02, .8)], 12, 'metallo', c).t(RX(PI / 2) @ S(1, 1, 1.5))); L = []
    for i in range(n): x = (i - (n - 1) / 2) * 3.4; P = [(x * .1, 0, .6), (x * .5, -1.2, 1.8), (x * .95, -.9, 2.7), (x, .4, 2.8)]; R += V_(tubo(P, .16, 5, 'metallo', c, False) + tornio([(.1, 0), (.7, .15), (.72, .35), (.3, .4)], 8, 'metallo', c).t(T(x, .4, 2.8))) + candela(2.8, .32).t(T(x, .7, 2.8)); L.append((x, 4.6, 2.8))
    return R, L
def lume(h=9, c=(.05, .26, .13), base=OTTONE): # a table lamp with a shade
    R = V_(tornio([(1.7, 0), (1.75, .3), (.9, .7), (.35, 1.2), (.3, h * .4), (.55, h * .46), (.25, h * .52), (.22, h * .74)], 12, 'metallo', base)); s = tornio([(2.9, h * .62), (1.5, h)], 18, 'liscio', c, 180).luce(E_(c, 2.6)) + tornio([(1.5, h), (2.8, h * .62)], 18, 'opaco', (1, 1, 1), 180).luce(E_((1.0, .74, .42), 2.4)); return R + s, [(0, h * .70, 0)]
# ---------- pictures ----------
CORN = [(0, .3), (.35, .9), (.9, 1.1), (1.3, .6), (1.9, .9), (2.5, 1.7), (2.9, 1.5), (3.1, 0)]
def quadro(w, h, uv=None, c=ORO, k=1.0): # a painting; uv: its place on the sheet of the portraits (x0, y0, x1, y1), else a dark landscape of the same sheet
    x0, y0, x1, y1 = uv or (0, 0, 1, 1); R = cornicetta(w, h, [(a * k, b * k) for a, b in CORN], 'metallo', c); P = piano((-w / 2, -h / 2, .25 * k), (w, 0, 0), (0, h, 0), 'quadri'); P[0].uv = np.array([(x0, y0), (x1, y0), (x0, y1), (x1, y1)], float); return R + P
# ---------- furniture ----------
def sedia(c=BORDO, legno='legno', alta=1.0): # a dining chair with a padded back, seat 9.2 high
    h = 9.2 * alta; R = Pz()
    for sx in (-1, 1): R += tubo([(sx * 3.4, 0, 3.4), (sx * 3.55, h * .5, 3.55), (sx * 3.4, h - .8, 3.4)], [.32, .5, .62], 7, legno) + tubo([(sx * 3.5, 0, -4.2), (sx * 3.3, h * .55, -3.5), (sx * 3.3, h, -3.4), (sx * 3.5, h + 6, -4.0), (sx * 3.6, h + 12.4, -5.0)], [.36, .5, .55, .5, .42], 7, legno)
    R += cubo(8.0, 1.3, 7.8, legno, b=.25).t(T(0, h - 1.4, 0)) + cuscino(7.4, 1.5, 7.2, c).t(T(0, h - .2, 0)) + cubo(7.2, 1.6, .9, legno, b=.25).t(T(0, h + 11.4, -4.9) @ RX(-.18)) + cuscino(6.0, 1.0, 8.4, c).t(T(0, h + 7.0, -4.05) @ RX(PI / 2 - .13)); return V_(R)
def cuscino(w, h, d, c, mat='velluto', n=7): # a padded shape
    i = np.linspace(-1, 1, n); R = Pz(); f = lambda q: np.sign(q) * np.abs(q) ** .8
    for sd in (1, -1): P = np.array([[(x * w / 2, h / 2 + sd * h / 2 * (max(0, (1 - x ** 4) * (1 - z ** 4)) ** .5), -z * d / 2) for x in i] for z in i]); R += pelle(P if sd > 0 else P[:, ::-1], mat, c)
    return R
def tavolino(r=5, h=12, mat='legno', c=(1, 1, 1)): R = tornio([(r * .55, 0), (r * .5, .5), (.7, 1.6), (.6, h * .3), (1.0, h * .4), (.55, h * .55), (.6, h - 1.4), (r * .5, h - .9), (r, h - .8), (r, h), (.02, h)], 20, mat, c); return R
def credenza(w=40, h=18, d=9, n=4): # a sideboard with doors
    R = cubo(w, h - 3.4, d, 'legno', b=.2).t(T(0, 2, 0)) + cubo(w + 1.6, 1.5, d + 1.4, 'marmo', (.85, .82, .78), b=.25).t(T(0, h - 1.5, 0)); k = w / n
    for i in range(n): x = (i - (n - 1) / 2) * k; R += pannello(k - 1.4, h - 8.6).t(T(x, 2 + (h - 7.2) / 2, d / 2)) + pannello(k - 1.4, 2.6, s=.3).t(T(x, h - 3.3, d / 2)) + V_(sfera(.4, 8, 5, 'metallo', OTTONE)).t(T(x, h - 3.3, d / 2 + .6)) + V_(sfera(.4, 8, 5, 'metallo', OTTONE)).t(T(x + (k * .34 if i % 2 == 0 else -k * .34), 2 + (h - 7) * .5, d / 2 + .6))
    for sx in (-1, 1):
        for sz in (-1, 1): R += V_(tornio([(.5, 0), (.9, .8), (.6, 1.5), (.9, 2.1)], 8, 'legno')).t(T(sx * (w / 2 - 1.4), 0, sz * (d / 2 - 1.2)))
    return R
# ---------- crockery ----------
def piatto(r=2.7, c=PORC, filo=ORO, n=22): return V_(tornio([(r * .55, 0), (r * .60, .10), (r * .98, .34), (r, .42)], n, 'liscio', c) + tornio([(r, .42), (r * .93, .40)], n, 'metallo', filo) + tornio([(r * .93, .40), (r * .66, .20), (r * .60, .14), (.02, .14)], n, 'liscio', c))
def fondina(r=2.0, zuppa=(.78, .24, .06)): return V_(tornio([(r * .5, 0), (r * .6, .1), (r * .8, .5), (r, .85), (r * .96, .9), (r * .78, .6)], 20, 'liscio', PORC)) + (V_(disco(r * .80, 20, 'liscio', zuppa, .62)) if zuppa else Pz())
def calice(h=4.4, r=.85, vino=(.30, .015, .04)): # glass and wine
    b = h * .48; g = V_(tornio([(.7, 0), (.66, .08), (.10, .22), (.09, b * .9), (.3, b), (r * .9, b + h * .13), (r, b + h * .28), (r * .82, h)], 12, 'vetro', (.9, .95, 1)))
    return g + (V_(tornio([(.02, b + .1), (r * .82, b + h * .13), (r * .93, b + h * .25)], 12, 'liscio', vino) + disco(r * .93, 12, 'liscio', vino, b + h * .25)) if vino else Pz())
def posata(tipo='forchetta', l=3.9): # lies along z on y = 0
    m = V_(cubo(.30, .10, l * .6, 'metallo', ARGENTO, 'XxYZz').t(T(0, .05, -l * .2)));
    if tipo == 'coltello': return m + V_(cubo(.42, .08, l * .42, 'metallo', ARGENTO, 'XxYZz').t(T(0, .05, l * .31)))
    if tipo == 'cucchiaio': return m + V_(sfera(.5, 8, 5, 'metallo', ARGENTO).t(T(0, .12, l * .3) @ S(.9, .22, 1.35)))
    return m + V_(cubo(.62, .08, .5, 'metallo', ARGENTO, 'XxYZz').t(T(0, .05, l * .14)) + sum((cubo(.10, .07, 1.0, 'metallo', ARGENTO, 'XxYZ').t(T((i - 1.5) * .17, .05, l * .14 + .7)) for i in range(4)), Pz()))
def tovagliolo(c=(.80, .78, .72)): # a napkin folded like a crest of feathers
    R = Pz()
    for i in range(5): a = (i - 2) * .36; P = []; [P.append([(math.sin(a) * (.1 + 2.3 * t) + math.cos(a) * w * .55 * math.sin(PI * min(1, .15 + t * .85)), math.cos(a) * (.2 + 2.6 * t), .12 * (i % 2) + .25 * t - .1 * abs(w)) for w in np.linspace(-1, 1, 4)]) for t in np.linspace(0, 1, 5)]; R += pelle(P, 'lino', c) + pelle(np.array(P)[:, ::-1] + (0, 0, .05), 'lino', c)
    return V_(R)
def cloche(r=3.6): return V_(tornio([(r * 1.25, 0), (r * 1.28, .18), (r * 1.05, .28), (r, .3), (r * .98, r * .30), (r * .84, r * .62), (r * .5, r * .86), (.35, r * .95), (.25, r * 1.02), (.5, r * 1.1), (.55, r * 1.2), (.02, r * 1.3)], 26, 'metallo', ARGENTO))
def bottiglia(h=6.4, r=.78, c=(.03, .10, .04), et=(.80, .74, .58)): return V_(tornio([(r, 0), (r, h * .58), (r * .8, h * .68), (r * .38, h * .76), (r * .36, h * .94), (r * .46, h * .95), (r * .46, h), (.02, h)], 12, 'liscio', c) + tornio([(r * 1.02, h * .16), (r * 1.02, h * .46)], 12, 'opaco', et) + tornio([(r * .40, h * .80), (r * .40, h * .93)], 10, 'opaco', BORDO))
def frutta(r=2.6, seme=1): # a stand with fruit
    g = np.random.default_rng(seme); R = tornio([(1.5, 0), (1.5, .2), (.4, .7), (.35, 2.0), (.8, 2.4), (r, 2.9), (r * 1.05, 3.2), (r * .9, 3.0), (.02, 2.6)], 18, 'metallo', ARGENTO); CO = [(.62, .06, .05), (.80, .42, .05), (.45, .55, .10), (.75, .20, .06)]
    for i in range(9): a = i * 2.4; q = r * .72 * math.sqrt(i / 9) + .2; R += sfera(.72, 9, 6, 'liscio', CO[g.integers(4)], .94).t(T(q * math.cos(a), 3.7 + .7 * (1 - q / r), q * math.sin(a)))
    for i in range(26): a = g.random() * 2 * PI; q = r * (.75 + .28 * g.random()); R += sfera(.30, 6, 4, 'liscio', (.16, .04, .17)).t(T(q * math.cos(a), 3.5 - .8 * g.random(), q * math.sin(a)))
    return V_(R)
def fiori(r=2.4, c=((.72, .05, .08), (.85, .74, .62), (.60, .10, .22)), h=4.2, seme=1, vaso=ARGENTO): # a round bunch of roses in a bowl
    g = np.random.default_rng(seme); R = tornio([(1.0, 0), (1.1, .2), (.6, .6), (1.3, 1.3), (1.6, 2.2), (1.3, 2.9), (1.4, 3.1)], 16, 'metallo', vaso)
    for i in range(24): p = np.array([math.cos(i * 2.4) * math.sqrt(1 - (i / 26) ** 2), i / 26, math.sin(i * 2.4) * math.sqrt(1 - (i / 26) ** 2)]); k = r * (.92 + .16 * g.random()); R += rosa(.62 + .22 * g.random(), c[g.integers(len(c))]).t(T(p[0] * k, h - 1.2 + p[1] * k * .85, p[2] * k) @ RY(math.atan2(p[0], p[2])) @ RX(math.acos(p[1]) * .9))
    for i in range(16): a = i * 2 * PI / 16 + g.random() * .3; R += foglia(1.7, .7, (.05, .16, .05)).t(T(0, h - 1.5, 0) @ RY(a) @ T(0, 0, r * .75) @ RX(.5 * g.random() - .1))
    return V_(R)
def rosa(r, c): return tornio([(.05, -r * .7), (r * .8, -r * .4), (r, .05 * r), (r * .86, r * .42), (r * .70, r * .22)], 9, 'opaco', c, 60) + tornio([(r * .72, 0), (r * .62, r * .60), (r * .44, r * .30)], 8, 'opaco', tuple(np.array(c) * .82), 60) + tornio([(r * .42, .1), (r * .30, r * .72), (.02, r * .5)], 7, 'opaco', tuple(np.array(c) * .66), 60)
def foglia(l, w, c, mat='opaco'): t = np.linspace(0, 1, 6 if DET[0] > .8 else 4); P = [[(x * w * math.sin(PI * min(1, q * .94 + .03)) ** .8, .35 * l * math.sin(q * 1.9) * .5 - .1 * l * q * q + abs(x) * .12 * w, q * l) for x in (-1, 0, 1)] for q in t]; return pelle(P, mat, c)
# ---------- the great hall ----------
def colonna(h, r=2.6, mat='marmo', c=(.86, .82, .76), n=20): return cubo(r * 3.0, 1.6, r * 3.0, mat, c, 'XxYZz', .15) + tornio([(r * 1.4, 1.6), (r * 1.45, 2.2), (r * 1.2, 2.7), (r * 1.15, 3.1), (r * 1.28, 3.5), (r * 1.05, 4.0), (r, 4.6), (r * .98, h * .4), (r * .84, h - 6.4), (r * .95, h - 6.1), (r * .84, h - 5.7), (r * .9, h - 5), (r * 1.35, h - 3.4), (r * 1.45, h - 2.2)], n, mat, c) + cubo(r * 3.0, 2.2, r * 3.0, mat, c, 'XxyZz', .15).t(T(0, h - 2.2, 0))
def balaustro(h=16, c=(.80, .76, .70)): return V_(cubo(1.7, 1.0, 1.7, 'liscio', c, 'XxYZz') + tornio([(.62, 1.0), (.75, 1.4), (.45, 1.9), (.42, 2.4), (.95, h * .30), (1.0, h * .38), (.62, h * .58), (.36, h * .72), (.55, h * .76), (.36, h * .80), (.62, h - 1.0)], 9, 'liscio', c) + cubo(1.7, 1.0, 1.7, 'liscio', c, 'XxyZz').t(T(0, h - 1.0, 0)))
def corrimano(P, h=16, mat='legno', c=(.72, .60, .52)): return cornice([(1.5, h), (1.7, h + .5), (1.2, h + 1.2), (0, h + 1.5), (-1.2, h + 1.2), (-1.7, h + .5), (-1.5, h), (0, h - .1), (1.5, h)], P, mat, c, ang=60)
def statua(h=14, mat='marmo', c=(.88, .85, .80)): # a cockatiel of stone on a base, wings folded, its crest up
    k = h / 14; R = cubo(6, 2.4, 6, mat, c, 'XxYZz', .3); R += sfera(3.0, 16, 10, mat, c, 1.45).t(T(0, 6.6, 0) @ RX(-.16)); R += sfera(2.0, 14, 9, mat, c, 1.0).t(T(0, 11.0, .7)); R += tornio([(.02, -.2), (.62, .1), (.5, .9), (.02, 1.5)], 8, mat, c).t(T(0, 10.8, 2.3) @ RX(2.2)) # beak
    for i in range(5): R += foglia(3.6 - i * .35, .62, c, mat).t(T(0, 12.5 - i * .1, .5 - i * .5) @ RX(-1.25 - i * .16))
    for sx in (-1, 1): R += sfera(1.0, 12, 8, mat, c).t(T(sx * 2.5, 6.4, -.7) @ RZ(sx * .10) @ RX(-.32) @ S(.75, 3.6, 2.1)); R += tubo([(sx * 1.0, 3.6, .8), (sx * 1.0, 2.5, 1.1)], .42, 6, mat, c)
    R += cubo(2.4, .5, 7.0, mat, c, b=.1).t(T(0, 3.4, -3.6) @ RX(.62)); return R.t(S(k))
def armatura(c=(.62, .63, .66)): # a suit of armour with a crest of feathers on the helmet and a halberd
    R = cubo(9, 2.0, 8, 'legno', (.5, .42, .38), 'XxYZz', .25); m = 'metallo'
    for sx in (-1, 1): R += tornio([(1.0, 2), (1.25, 3.0), (.95, 4.4), (1.15, 8.4), (1.35, 9.8), (1.55, 11.0), (1.2, 12.0), (1.45, 17.0), (1.5, 18.4)], 11, m, c).t(T(sx * 1.9, 0, 0)) + sfera(1.1, 9, 6, m, c, .7).t(T(sx * 1.9, 2.5, 1.1) @ S(1, 1, 1.7)); R += tornio([(1.9, 0), (2.0, 1.2), (1.2, 2.2), (.02, 2.6)], 12, m, c).t(T(sx * 4.3, 26.6, 0)); R += tubo([(sx * 4.6, 27.4, 0), (sx * 5.3, 23.0, .3), (sx * 4.6, 19.0, 2.0)], [1.15, 1.05, .8], 9, m, c) + sfera(1.0, 9, 6, m, c).t(T(sx * 4.6, 18.6, 2.2))
    R += tornio([(3.2, 17.0), (3.7, 18.6), (2.7, 20.0), (3.6, 23.8), (3.9, 26.4), (3.0, 28.4), (1.4, 29.2), (1.3, 30.0)], 16, m, c, 60).t(S(1.05, 1, .78)); R += tornio([(1.7, 29.6), (2.05, 31.2), (2.0, 33.2), (1.3, 34.8), (.02, 35.4)], 14, m, c, 60) + cubo(3.0, .35, .5, 'opaco', (.01, .01, .01), b=.05).t(T(0, 32.3, 1.85)) + tornio([(.02, 0), (.9, .5), (.02, 1.6)], 6, m, c).t(T(0, 31.0, 1.7) @ RX(PI / 2))
    for i in range(5): R += foglia(4.6 - i * .5, .8, ((.62, .08, .10), (.70, .50, .12))[i % 2]).t(T(0, 35.0, .6 - i * .55) @ RX(-1.35 - i * .20))
    R += tubo([(5.4, 1.8, 3.0), (5.4, 42, 3.0)], .32, 7, 'legno', (.6, .5, .4)) + tornio([(.4, 0), (.55, .8), (.02, 6.0)], 6, m, c).t(T(5.4, 41.6, 3.0)) + piano((5.6, 37.4, 3.0), (3.4, -1.2, 0), (0, 5.6, 0), m, c) + piano((9.0, 36.2, 3.0), (-3.4, 1.2, 0), (0, 5.6, 0), m, c); return V_(R)
def orologio(r=14): # a wall clock: rim, dial, twelve marks; its hands move (nodes), five to midnight
    R = cerchio(r, r * .11, 48, 'metallo', ORO, 8) + cerchio(r * .84, r * .02, 48, 'metallo', ORO, 5) + disco(r, 48, 'liscio', (.86, .80, .66)).luce(E_((.92, .80, .56), .55)).t(RX(PI / 2))
    for i in range(12): a = i * PI / 6; w, h = (r * .085, r * .22) if i % 3 == 0 else (r * .05, r * .13); R += piano((-w / 2, r * .80 - h, .12), (w, 0, 0), (0, h, 0), 'opaco', (.05, .035, .03)).luce(E_((.05, .035, .03), 1)).t(RZ(-a))
    return R
def lancetta(l, w): P = [[(-w * k, y, 0), (w * k, y, 0)] for y, k in ((-l * .18, .5), (0, .9), (l * .55, .55), (l * .72, 1.15), (l, .05))]; return V_(pelle(P, 'opaco', (.03, .025, .03)))
def corona(r=26, n=24, c=ORO): # a great ring of candles hung from chains, wide enough to fly through
    R = V_(cerchio(r, .9, 64, 'metallo', c, 8).t(RX(PI / 2)) + cerchio(r, .42, 64, 'metallo', c, 6).t(T(0, 2.6, 0) @ RX(PI / 2)) + cerchio(r, .42, 64, 'metallo', c, 6).t(T(0, -2.6, 0) @ RX(PI / 2))); L = []
    for i in range(n):
        a = 2 * PI * i / n; Q = RY(a); R += V_(tubo([(r, -2.6, 0), (r, 2.6, 0)], .22, 5, 'metallo', c, False) + tubo([(r, 0, 0), (r + 1.6, -1.2, 0), (r + 2.8, .4, 0)], .24, 5, 'metallo', c, False) + tornio([(.15, 0), (1.2, .3), (1.25, .6), (.5, .7)], 9, 'metallo', c).t(T(r + 2.8, .4, 0))).t(Q) + candela(5.0, .55).t(Q @ T(r + 2.8, 1.0, 0)); L.append((math.cos(a) * (r + 2.8), 7.6, -math.sin(a) * (r + 2.8)))
        for j in range(4): R += gemma(.55 - .08 * j).t(Q @ T(r, -3.6 - j * 1.3, 0))
    for i in range(6): a = 2 * PI * (i + .5) / 6; R += V_(tubo([(r * math.cos(a), 2.6, -r * math.sin(a)), (r * .10 * math.cos(a), 46, -r * .10 * math.sin(a))], .3, 5, 'metallo', c, False))
    return R + V_(tornio([(.02, 43), (3.0, 45), (1.4, 47), (.4, 48), (.4, 60)], 12, 'metallo', c)), L
