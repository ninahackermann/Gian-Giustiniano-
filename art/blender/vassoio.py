# «Il vassoio» (course 203): the things of the tray over the cup of hot chocolate. One metre of the game is 0.8 true millimetres: the kart runs on a silver saucer, a lump of sugar is as big as a house.
# Same tools and same method as the lighthouse (giro_faro.py): what has many small parts (the crystals of the sugar, the stamp of the biscuit, the squares of the wafer, the bird in the middle of the tray) is
# modelled in full and photographed straight from the front; what stands out is a true solid with its own shade by rays.
#   blender --background --python vassoio.py -- <folder> [samples] [only=zucchero,biscotto_t,forme]        then art/vassoio_pacco.py
# axes: y up; the tray lies on y = 0, its middle at the origin. The colours are true colours (the light is the one of the game). 4th number of a point: 0 dull, 60 glossy, 120 silver, 180 gold, 230 sugar
import os; IO_ = __name__; __name__ = 'attrezzi'; QUI_ = os.path.dirname(os.path.abspath(__file__)); exec(compile(open(os.path.join(QUI_, 'giro_faro.py'), encoding='utf-8').read(), 'giro_faro.py', 'exec')) # (its tools, without what it builds)
_t = open(os.path.join(QUI_, 'arredi.py'), encoding='utf-8').read(); _C = {}; exec(_t[_t.index('def calopsita_d_oro('):_t.index('FORME = dict(lampione')])
lin = lambda s: np.array([(lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4)(int(s[i:i + 2], 16) / 255) for i in (1, 3, 5)]); sm_ = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
ARGENTO, ORO1, FROLLA, COTTO, CIA, CIA2 = V3(.82, .82, .84), V3(.98, .70, .28), lin('#dba761'), lin('#a8652c'), lin('#e2ad62'), lin('#b57534')
OPACO, LUCIDO, ARG, DOR, ZUC = 0, 60, 120, 180, 230
def rete(f, x0, x1, y0, y1, n, m, mat='m'): # a skin over a rectangle: f(X, Y) -> height, colour (three numbers a point), true where there is something
    X, Y = np.meshgrid(np.linspace(x0, x1, n), np.linspace(y0, y1, m)); Z, C, ok = f(X, Y); i = np.arange(n * m).reshape(m, n); F = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); F = F[ok.ravel()[F].all(1)]; return Pz([Patch(np.stack([X, Y, Z], -1).reshape(-1, 3), F, np.zeros((n * m, 2)), mat, np.clip(C.reshape(-1, 3), 0, 1), np.zeros((n * m, 2)))])
def rumo(X, Y, k, seme, W=None): # soft noise, sum of waves (W: it comes round after W metres, both ways)
    g = np.random.default_rng(seme); Z = np.zeros_like(X); s = 0.
    for o in range(4):
        for _ in range(7): a = g.random() * 6.283; fx, fy = k * 2 ** o * math.cos(a), k * 2 ** o * math.sin(a); fx, fy = (round(fx * W / 6.283) * 6.283 / W, round(fy * W / 6.283) * 6.283 / W) if W else (fx, fy); Z += .55 ** o * np.sin(X * fx + Y * fy + g.random() * 6.283); s += .55 ** o * .5
    return Z / s * 1.4

# ================= the pictures =================
def zucchero(): # one face of a lump: 4.6 x 4.6 m of crystals, pressed together
    g = g0(171); W = 4.6; R = piano((-.2, -.2, -.20), (W + .4, 0, 0), (0, W + .4, 0), 'm', V3(.90, .88, .84)); n = 30
    for j in range(-1, n + 1):
        for i in range(-1, n + 1):
            for strato in (0, 1):
                if strato and g.random() < .45: continue
                x, y = (i + .5 + .42 * (g.random() - .5) + .5 * strato) * W / n, (j + .5 + .42 * (g.random() - .5) + .5 * strato) * W / n; a, b, c = .09 + .11 * g.random() ** 1.5, .09 + .13 * g.random() ** 1.5, .12 + .10 * g.random(); M = T(x, y, -.13 + .08 * strato + .06 * g.random()) @ RX(6.28 * g.random()) @ RY(6.28 * g.random()) @ RZ(6.28 * g.random()) @ T(0, -b / 2, 0); R += cubo(a, b, c, 'm', V3(1., .985, .955) * (.90 + .10 * g.random())).t(M)
    return R, W, W
def penna_(p, gradi, l, w, z, c, curva=0., n=13): # one feather chased in the metal: from p towards `gradi` (0 up, 90 to the right), its shaft raised, its barbs cut one by one
    u = np.linspace(0, 1, n); e = np.array([-1, -.72, -.38, -.07, 0, .07, .38, .72, 1.]); a = math.radians(gradi); R = Pz(); w_ = w * np.clip(u / .30, .10, 1) ** .6 * np.clip(1 - np.clip((u - .62) / .38, 0, 1) ** 2.4, 0, 1) ** .55; P = []
    for k, b in zip(u, w_):
        t = a + math.radians(curva) * k; A = np.array([p[0] + l * k * math.sin(a + math.radians(curva) * k * .5), p[1] + l * k * math.cos(a + math.radians(curva) * k * .5)]); N = np.array([math.cos(t), -math.sin(t)])
        P.append([(*(A + N * (q * b)), z + .07 * (1 - abs(q) ** 2.2) + (.045 if abs(q) < .01 else .012 if abs(q) < .1 else 0) * (1 - .6 * k) + .05 * k + (.018 * math.cos((k * 26 + abs(q) * 3.0) * 1.0 * PI) if .1 < abs(q) < .99 else 0)) for q in e])
    R += pelle(np.array(P)[::-1], 'm', c); return R
def uccello_(k, z, c, c2=None): # the cockatiel of the medals: wings open, seen from above, made of feathers; the head up, k = the span of its wings. c2: a darker shadow all round
    R = Pz(); c = np.asarray(c, float)
    for s in (-1, 1):
        for i in range(8): R += penna_((s * (.64 - .065 * i), -.62 - .02 * i), 180 - s * (3.5 + 4.4 * i), 2.95 - .17 * i, .145, .02 + .012 * (7 - i), c * (1 - .010 * i), 0, 15) if 0 else Pz()
        for i in range(10): t = i / 9; R += penna_((s * (2.72 + .42 * (1 - t) - .62 * t), 1.62 - .30 * t), s * (103 + 66 * t ** .9), 2.45 - .42 * t, .205, .10 + .016 * i, c, s * 9, 15) # the long ones of the hand
        for i in range(8): t = i / 7; R += penna_((s * (2.02 - 1.28 * t), 1.30 - .32 * t), s * (170 + 7 * t), 1.95 - .18 * t, .195, .27 + .010 * i, c, -s * 3, 13) # those of the arm
        for r, (n, l, zz, d) in enumerate(((13, 1.02, .40, .10), (12, .66, .50, .26), (11, .44, .58, .38))): # the three rows of small ones over them
            for i in range(n): t = i / (n - 1); R += penna_((s * (3.02 - 2.34 * t), 1.72 - .66 * t ** 1.3 + d * .25), s * (118 + 54 * t ** .8), l, .17 - .025 * r, zz + .006 * i, c * (1.0 + .03 * r), 0, 9)
        R += tubo([(s * .45, .98, .62), (s * 1.35, 1.52, .66), (s * 2.35, 1.86, .62), (s * 3.10, 1.84, .50)], [.20, .17, .14, .06], 8, 'm', c * 1.03) # the edge of the wing
    for i in range(9): d = i - 4; R += penna_((.085 * d, -.70), 180 - d * 4.6, 3.05 - .16 * abs(d), .155, .16 + .030 * (4 - abs(d)), c, 0, 15) # the tail
    for j in range(8): # the back, in scales
        y = 1.22 - .30 * j; l = .60 * math.sin(PI * (j + 1.6) / 10.5) ** .7
        for i in range(-3, 4): x = l * i / 3.; R += penna_((x + (.5 * l / 3 if j % 2 else 0), y), 180 - x * 14, .62, .16, .44 + .16 * (1 - (x / max(l, .01)) ** 2) + .012 * (8 - j), c, 0, 9)
    R += sfera(.46, 16, 10, 'm', c, 1.0).t(S(1, 1.16, .8)).t(T(0, 1.62, .46)) + pelle([[(x * .16 * (1 - k_ * .96), 2.10 + .34 * k_, .62 - .22 * k_ + .10 * (1 - abs(x))) for x in (-1, -.5, 0, .5, 1)] for k_ in (0, .35, .7, 1)][::-1], 'm', c * .96) # head and beak
    for i in range(6): d = i - 2.5; R += penna_((.045 * d, 1.70), d * 11, 1.18 - .07 * abs(d), .068, .80 + .02 * (3 - abs(d)), c * 1.04, d * 9, 11) # the crest
    for s in (-1, 1): R += sfera(.075, 9, 6, 'm', c * .45).t(T(s * .30, 1.78, .70)) + sfera(.15, 10, 6, 'm', c * .86, .5).t(RX(PI / 2)).t(T(s * .30, 1.56, .70))
    M = S(k / 10.4); return (Pz(Patch(q.v * [1.045, 1.035, .2] - [0, .02, .0], q.f, q.uv, 'm', np.repeat(np.asarray(c2, float)[None], len(q.v), 0), np.zeros((len(q.v), 2))) for q in R) if c2 is not None else Pz()).t(M).t(T(0, 0, z - .02)) + R.t(M).t(T(0, 0, z))
def biscotto_t(): # the face of the biscuit: a scalloped edge, a ring of holes, the bird pressed in the middle
    W = 6.9; R0 = 3.2; g = g0(173)
    def f(X, Y):
        x, y = X - W / 2, Y - W / 2; r = np.hypot(x, y); a = np.arctan2(x, y); orlo = R0 * (1 + .030 * np.abs(np.sin(a * 11)) - .012); q = r / orlo; z = .10 * sm_(1.0, .90, q) - .060 * np.exp(-((q - .80) / .018) ** 2) + .050 * sm_(.80, .76, q) + .020 * rumo(x, y, 1.6, 5) + .010 * rumo(x, y, 9., 6); b = np.zeros_like(r)
        for i in range(22): t = i * 6.2832 / 22; d = np.hypot(x - R0 * .885 * math.sin(t), y - R0 * .885 * math.cos(t)); z -= .11 * np.exp(-(d / .062) ** 2); b = np.maximum(b, np.exp(-(d / .075) ** 2))
        k = np.clip(.30 * sm_(.80, 1.0, q) + .20 * rumo(x, y, 1.1, 8) + .45 * b + .30 * np.exp(-((q - .80) / .022) ** 2), 0, 1)[..., None]; C = (FROLLA * (1 - k) + COTTO * k) * (1 + .05 * rumo(x, y, 14., 9))[..., None]; return z, C, q < 1.0
    R = rete(f, 0, W, 0, W, 230, 230) + uccello_(4.5, .06, FROLLA * 1.06, COTTO * .80).t(T(W / 2, W / 2 - .05, 0))
    for _ in range(90): a, r = 6.283 * g.random(), 2.9 * math.sqrt(g.random()); R += sfera(.018 + .030 * g.random(), 6, 4, 'm', V3(1., .97, .90)).t(T(W / 2 + r * math.cos(a), W / 2 + r * math.sin(a), .10)) # a few grains of sugar
    return R, W, W
def cialda_t(): # the wafer: small squares on the slant, darker where the iron was hotter; it goes on for ever
    W, H_ = 8.48, 4.24
    def f(X, Y): u, v = (X + Y) / 1.06, (X - Y) / 1.06; a, b = np.abs(u - np.round(u)), np.abs(v - np.round(v)); l = np.minimum(a, b); z = .085 * sm_(.16, .06, l) + .012 * rumo(X, Y, 2.963, 3, 4.24); k = np.clip(.42 + .42 * rumo(X, Y, 1.4816, 4, 4.24) - .25 * sm_(.16, .06, l) + .35 * np.exp(-((l - .17) / .05) ** 2), 0, 1)[..., None]; return z, CIA * (1 - k) + CIA2 * k, np.ones_like(X, bool)
    return rete(f, -.1, W + .1, -.1, H_ + .1, 340, 170), W, H_
def medaglia(): # the middle of the tray: the bird with open wings on a round of rays, inside a ring of beads; 12.8 m wide
    W = 12.8; g = g0(177); R = piano((-.1, -.1, -.06), (W + .2, 0, 0), (0, W + .2, 0), 'm', V3(.5, .5, .5))
    def f(X, Y): x, y = X - W / 2, Y - W / 2; r = np.hypot(x, y); a = np.arctan2(x, y); n = 72; k = np.abs((a * n / 6.2832) % 1 - .5) * 2; z = .05 * (1 - (r / 6.4) ** 2) + .045 * k * sm_(.8, 2.0, r) * (r < 5.52) ; z = np.where(r > 5.55, .10 * np.sqrt(np.clip(1 - ((r - 5.95) / .42) ** 2, 0, 1)), z); return z, np.repeat((np.where(r > 5.55, .62, .50 + .16 * k))[..., None], 3, -1), r < 6.4
    R += rete(f, 0, W, 0, W, 300, 300) + uccello_(9.7, .08, V3(.80, .80, .80), V3(.26, .26, .26)).t(T(W / 2, W / 2 + .30, 0))
    R += Pz(q for i in range(76) for q in sfera(.20, 9, 6, 'm', V3(.72, .72, .72)).t(T(W / 2 + 5.95 * math.sin(i * 2 * PI / 76), W / 2 + 5.95 * math.cos(i * 2 * PI / 76), .12))); return R, W, W
def bianco(): return piano((0, 0, 0), (1, 0, 0), (0, 1, 0), 'm'), 1, 1
TOPPE = dict(zucchero=zucchero, biscotto_t=biscotto_t, cialda_t=cialda_t, medaglia=medaglia, bianco=bianco); D_T = dict(zucchero=78, biscotto_t=50, cialda_t=30, medaglia=40, bianco=16)

# ================= the shapes =================
def dado(n, lato, tondo, mat, W, c, consuma=0., seme=3): # a cube with soft edges; consuma: how much its corners have crumbled; every face wears the whole picture
    Q = Pz(); t = np.tan(np.linspace(-1, 1, n + 1) * PI / 4); g = np.random.default_rng(seme); on = [(g.normal(size=3) * 1.5, g.random() * 6.28) for _ in range(6)]
    for ax in range(3):
        for s in (-1, 1):
            U, V = np.meshgrid(t, t); q = np.zeros((n + 1, n + 1, 3)); q[..., ax] = s; q[..., (ax + 1) % 3] = U * s; q[..., (ax + 2) % 3] = V; d = q / (np.abs(q) ** tondo).sum(-1, keepdims=True) ** (1 / tondo); b = np.sort(np.abs(q), -1); sp = sm_(.72, 1.0, b[..., 1]) * (.45 + .55 * sm_(.6, 1., b[..., 0])); r = sum(np.sin(q @ w + f) for w, f in on) / 3; d = d * (1 - consuma * sp * np.clip(.55 + r, 0, 1.3))[..., None]; uv = np.stack([(U * .485 + .5) * W, (V * .485 + .5) * W], -1).reshape(-1, 2); cc = np.asarray(c, float) * np.ones((n + 1, n + 1, 1)); Q += pelle(d * lato / 2, mat, (1, 1, 1), uv=uv); Q[-1].c = cc.reshape(-1, 3)
    return Q
def zolletta(l=False): return dado(2 if l else 7, 4.72, 9, 'zucchero', 4.6, V3(1, 1, 1), 0 if l else .11, 5)
def caramella(l=False): # a candy of gold: a cube with a cushion on each face, and the seam of the two halves
    R = dado(2 if l else 6, 2.2, 3.6, 'bianco', 1, ORO1); return R if l else R + Pz(q for a in (0, 1) for q in tubo([(1.06 * math.cos(k) * (abs(math.cos(k)) ** 3.6 + abs(math.sin(k)) ** 3.6) ** (-1 / 3.6), 1.06 * math.sin(k) * (abs(math.cos(k)) ** 3.6 + abs(math.sin(k)) ** 3.6) ** (-1 / 3.6), 0) for k in np.linspace(0, 2 * PI, 25)], .075, 5, 'bianco', ORO1 * [1, .9, .8], False).t(RY(a * PI / 2)))
def ciliegia(l=False): # a candied cherry: round, with its dimple, its stalk bent by the sugar
    n, m = (10, 6) if l else (28, 16); th = np.linspace(-PI / 2, PI / 2, m + 1); pr = [(max(1e-3, 2.3 * math.cos(t) * (1 - .05 * math.sin(t))), 2.3 * (.94 * math.sin(t) - .42 * math.exp(-(max(0, math.cos(t)) / .30) ** 2) * (t > 0) + .10 * math.exp(-(max(0, math.cos(t)) / .22) ** 2) * (t < 0))) for t in th]; R = tornio(pr, n, 'bianco', lin('#b3121c'), 180)
    for q in R: y = q.v[:, 1:2] / 2.3; q.c = lin('#a50d1a') * (1 - .35 * np.clip(-y, 0, 1)) + lin('#d8382c') * np.clip(.35 * y, 0, 1)
    return R + tubo([(0, 1.25, 0), (.05, 2.1, .02), (.22, 3.1, .10), (.62, 4.1, .16), (1.20, 4.9, .10)], [.14, .12, .11, .12, .20], 4 if l else 7, 'bianco', lin('#7d9a3a'))
def cialda(l=False): # a wafer rolled up on itself: the axis along x
    L, R0 = 7., 1.35
    if l: a = np.linspace(0, 2 * PI, 9); return pelle([[(x, R0 * math.sin(t), R0 * math.cos(t)) for t in a] for x in (L, -L)], 'cialda_t', (1, 1, 1), uv=[(t / (2 * PI) * 8.48, 2.1 + .29 * x) for x in (L, -L) for t in a]) + Pz(q for s in (-1, 1) for q in disco(R0, 8, 'bianco', CIA2 * .45).t(RZ(-s * PI / 2)).t(T(s * L, 0, 0)))
    g = 2.15; a = np.linspace(0, g * 2 * PI, 58); r = R0 * (1 - .40 * a / a[-1]); sp = .115; X = np.linspace(L, -L, 5); R = Pz()
    for k, (f, dd) in enumerate(((1, 0.), (-1, -sp))): # its outer and its inner face
        P = [[(x, (q + dd) * math.sin(t), (q + dd) * math.cos(t)) for t, q in zip(a, r)] for x in X]; uv = [((t / (2 * PI) * 8.48) % 1e9, 2.12 + .29 * x) for x in X for t in a]; P = P if f > 0 else P[::-1]; uv = uv if f > 0 else [((t / (2 * PI) * 8.48), 2.12 + .29 * x) for x in X[::-1] for t in a]
        for j in range(3): i0, i1 = (0, 20, 39)[j], (20, 39, 57)[j] + 1; Q = [[p for p in row[i0:i1]] for row in P]; u = [(uv[q * 58 + i][0] - j * 8.48 * .72 * 0, uv[q * 58 + i][1]) for q in range(5) for i in range(i0, i1)]; u0 = math.floor(min(x for x, _ in u) / 8.48) * 8.48; u = [(x - u0, y) for x, y in u]; over = max(x for x, _ in u) - 8.48; u = [(x - max(0, over), y) for x, y in u]; R += pelle(Q, 'cialda_t', (1, 1, 1), uv=u)
    for s in (-1, 1): R += pelle([[(s * L, q * math.sin(t), q * math.cos(t)) for t, q in zip(a, r)][::s], [(s * L, (q - sp) * math.sin(t), (q - sp) * math.cos(t)) for t, q in zip(a, r)][::s]], 'bianco', CIA2 * .9)
    return R
def biscotto(l=False): # it stands like a wheel: the axis along x
    n = 22 if l else 66; R0, sp = 3.2, 1.2; a = np.linspace(0, 2 * PI, n + 1); orlo = lambda t: R0 * (1 + (.030 * abs(math.sin(t * 11)) - .012 if not l else .004)); R = Pz(); W = 6.9
    for s in (-1, 1):
        P = []; uv = []
        for k in ((.002, .5, .985) if not l else (.002, .985)): P.append([(s * (sp / 2 - (.10 if k > .9 else 0)), k * orlo(t) * math.cos(t), -s * k * orlo(t) * math.sin(t)) for t in a]); uv += [(W / 2 + k * orlo(t) * .985 * math.sin(t), W / 2 + k * orlo(t) * .985 * math.cos(t)) for t in a]
        R += pelle(P, 'biscotto_t', (1, 1, 1), uv=uv)
    zz = (.50, .28, -.28, -.50) if not l else (.50, -.50); rr = (.985, 1.02, 1.02, .985) if not l else (.985, .985); R += pelle([[(x, k * orlo(t) * math.cos(t), -k * orlo(t) * math.sin(t)) for t in a] for x, k in zip(zz, rr)], 'bianco', COTTO * 1.15); return R
def panna(l=False): # the cloud of whipped cream under the tray: three turns of a star shaped nozzle, a dust of cocoa; the top is pressed flat by the silver (y = -2.75)
    nu, nv = (36, 12) if l else (108, 36); P, C = [], []; giri = [(-19., 31.5, 7.2), (-11.3, 23.5, 6.2), (-5.8, 15.2, 4.6)]
    for t in np.linspace(0, 1, nv + 1):
        k = min(2, int(t * 3)); f = t * 3 - k; y0, r0, h_ = giri[k]; y1 = giri[k + 1][0] + 1.2 if k < 2 else -2.75; y = y0 + (y1 - y0) * (f - .10 * math.sin(f * 2 * PI)); gonfio = math.sin(min(1, f * 1.02) * PI) ** .55; row, cr = [], []
        for i in range(nu + 1): a = i * 2 * PI / nu; lobo = abs(math.cos(4.5 * (a + t * 2.3))) ** .8; r = (r0 - 5.5 + 5.5 * gonfio) * (1 - .17 * (1 - lobo)) * (1 + .03 * math.sin(a * 2 + 1)); r = r if k < 2 or f < .8 else r * (1 - .35 * (f - .8) / .2); row.append((r * math.sin(a), y, r * math.cos(a))); s = np.clip(.5 + .5 * math.sin(a * 7 + t * 31) * math.sin(a * 13 - t * 47), 0, 1) ** 3 * sm_(.45, .85, f) * .55; cr.append(lin('#fbf3e4') * (1 - s) + lin('#6b4226') * s)
        P.append(row); C.append(cr)
    R = pelle(P, 'bianco'); R[0].c = np.array(C).reshape(-1, 3); return R + disco(10.5, 18 if l else 36, 'bianco', lin('#fbf3e4'), y=-2.75)
def manico(l=False): # one handle of the tray (the one on the side of +x): a bow of cast silver, a feather of gold where it holds
    n = 9 if l else 23; k = [(42.3, -.15, -9.2), (44.9, .55, -9.9), (47.9, 1.35, -7.4), (49.6, 1.85, -3.4), (50.0, 1.95, 0), (49.6, 1.85, 3.4), (47.9, 1.35, 7.4), (44.9, .55, 9.9), (42.3, -.15, 9.2)]; P = np.array(k, float); t = np.linspace(0, len(k) - 1, n); Q = []
    for x in t: i = min(len(k) - 2, int(x)); f = x - i; a, b, c, d = (P[max(0, i - 1)], P[i], P[i + 1], P[min(len(k) - 1, i + 2)]); Q.append(.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3))
    w = np.abs(np.linspace(-1, 1, n)); R = tubo(Q, list(.62 + .34 * np.cos(w * PI / 2) + .16 * sm_(.82, 1, w)), 5 if l else 10, 'bianco', ARGENTO)
    if not l:
        for s in (-1, 1):
            R += Pz(q for z, r in ((3.2, .98), (4.3, .90)) for q in sfera(r, 10, 7, 'bianco', ORO1, .62).t(T(49.75 - z * .16, 1.88 - z * .03, s * z)) if 0) # (beads on the grip: not needed)
            i = 4 if s < 0 else n - 5 # two golden collars where the bow leaves the tray, and a bead between them
            for j, r in ((0, .98), (1, 1.16), (2, .98)): k_ = i + s * (1 - j); d = np.array(Q[k_ + 1]) - np.array(Q[k_ - 1]); d /= np.linalg.norm(d); c = np.array(Q[k_]); R += tubo([c - d * .42, c - d * .30, c + d * .30, c + d * .42], [r * .86, r, r, r * .86], 12, 'bianco', ORO1)
    return R
def bordo(l=False): # the edge of the tray: a soft step, a string of pearls, the belly underneath. The floor itself is drawn by the game
    n = 72 if l else 144; pr = [(6, -2.75), (16, -2.6), (27, -2.15), (36, -1.35), (41.2, -.62), (43.3, -.22), (43.55, .02), (43.35, .20), (42.95, .28), (42.55, .34), (42.05, .36), (41.65, .30), (41.25, .14), (41.0, .0)]; pr = pr if not l else [pr[i] for i in (0, 3, 5, 7, 10, 13)]
    R = tornio(pr, n, 'bianco', ARGENTO, 60); [setattr(q, 'c', np.where((np.hypot(q.v[:, 0], q.v[:, 2]) < 42.5)[:, None] & (q.v[:, 1] > -.05)[:, None], ORO1, ARGENTO)) for q in R]
    if not l:
        m = 264; V, F = [], []; f6 = np.array([[0, 1, 4, 3], [1, 2, 5, 4], [3, 4, 7, 6], [4, 5, 8, 7]])
        for i in range(m): a = i * 2 * PI / m; R += sfera(.40, 6, 4, 'bianco', ARGENTO * 1.1).t(T(42.95 * math.sin(a), .22, 42.95 * math.cos(a)))
    return R
def cucchiaino(l=False): # the spoon, standing in the cup: its bowl deep in the chocolate, its stem on the rim, towards +z; the end is a feather, its shaft in gold
    n = 11 if l else 30; A = np.array([0, -25., 54.]); L = 146.; R = Pz(); m = 5 if l else 9; P = []; arco = 1.9 # its stem lies on the rim of the cup (a ring 1.75 thick, 83.2 from the middle, at y 5.6)
    def asse(g): d = np.array([0, math.sin(g), math.cos(g)]); return d, np.cross(d, (1., 0, 0))
    def tocca(g): d, su = asse(g); return min(np.linalg.norm(A + d * L * t + su * arco * math.sin(PI * t) - (0, 5.6, 83.2)) for t in np.linspace(.2, .5, 200)) - 1.75 - .80
    a, b = .70, 1.1 # the steeper, the farther from the rim
    for _ in range(40): g = (a + b) / 2; a, b = (a, g) if tocca(g) > 0 else (g, b)
    d, su = asse(g)
    for t in np.linspace(0, 1, n):
        w = 2.1 + 9.2 * max(0, 1 - t / .16) ** .7 * (1 if t < .16 else 0) + .9 * sm_(.2, .62, t) + 5.2 * math.sin(PI * np.clip((t - .62) / .38, 0, 1) ** .72) ** .8 * (t > .62); w = w if t < .999 else .3; h_ = .85 - .35 * sm_(.62, .8, t); c = A + d * L * t + su * arco * math.sin(PI * t); P.append([c + np.array([1., 0, 0]) * (w * math.cos(a)) + su * (h_ * math.sin(a) * (1 + .6 * (1 - abs(math.cos(a))) * (t > .62))) for a in np.linspace(0, 2 * PI, 2 * m + 1)])
    Q = pelle(P, 'bianco', ARGENTO); R += Q
    if not l:
        for s in (-1, 1): R += tubo([A + d * L * t + su * (arco * math.sin(PI * t) + s * 1.10) for t in np.linspace(.58, .985, 9)], [.55, .6, .6, .55, .5, .45, .4, .3, .15], 6, 'bianco', ORO1)
    return R
FORME = dict(zolletta=zolletta, caramella=caramella, ciliegia=ciliegia, cialda=cialda, biscotto=biscotto, panna=panna, manico=manico, bordo=bordo, cucchiaino=cucchiaino)
TIPO = dict(zolletta=ZUC, caramella=DOR, ciliegia=LUCIDO, cialda=OPACO, biscotto=OPACO, panna=OPACO, manico=ARG, bordo=ARG, cucchiaino=ARG); SUOLO_ = dict(zolletta=(0, 2.), caramella=(0, 1.), ciliegia=(0, 1.5), cialda=(0, 1.6), biscotto=(0, 1.), panna=(0, 9.), manico=(0, 3.), bordo=(0, 1.2), cucchiaino=(0, 4.))
if IO_ == '__main__':
    lavora({}, TOPPE, D_T, 'spec_case')
    if not SOLO or 'forme' in SOLO:
        X = {}; PR = os.environ.get('PRIMA'); X.update(np.load(PR, allow_pickle=True)) if PR and os.path.exists(PR) else None
        for n, f in FORME.items():
            if os.environ.get('QUALI') and n not in os.environ['QUALI'].split(','): continue
            for l in (False, True):
                q = forma(f(l), *SUOLO_[n]); oro = (q['C'][:, 2] < q['C'][:, 0] * .5) & (TIPO[n] in (ARG, DOR)); q['W'] = np.where(oro, DOR, TIPO[n]); k = n + ('_l' if l else ''); X.update({f'{k}.{a}': b for a, b in q.items()}); dice(k, len(q['I']) + len(q['J']), 'triangles', len(q['P']), 'points', q['P'].min(0).round(2), q['P'].max(0).round(2))
        np.savez(os.path.join(OUT, 'forme_case.npz'), **X)
