# python villa_festa.py <out.bin> [-name...]: the party in the villa ("Cena con delitto"): the bed of the Count, who has only fainted (the quilt that comes down to the floor is a ramp for the karts), the end of the quilt that he pulls over
# his head, the wet cloth for his forehead, the tables of the refreshments, the cake that had disappeared; and the throne at the head of the table, the wardrobe of the attic. Same kind of file as villa_cose.py: shapes made with Blender,
# shadows by rays, colours in the points. Then: python art/sacchi.py villa_festa. Everything is written in metres of the game and made small at the end (the k of each thing is in KK: the game must use the same one).
import sys, os
if '--' in sys.argv: sys.argv = ['x'] + sys.argv[sys.argv.index('--') + 1:] # inside Blender
QUI = os.path.dirname(os.path.abspath(__file__)); OUT_ = [a for a in sys.argv[1:] if not a.startswith('-')][0]; SOLO = [a[1:] for a in sys.argv[1:] if a.startswith('-')]
sys.argv = ['x', OUT_]; exec(open(os.path.join(QUI, 'villa_cose.py'), encoding='utf-8').read().split('# ---------- all into one file ----------')[0])
KK = dict(letto=60, lembo=40, pezzuola=14, rinfresco1=40, rinfresco2=40, torta=14, candela=14, trono=86, armadio=90, anta=90)
def scosta(P, d): # a convex outline moved outwards by d
    P = np.array(P, float); n = len(P); Q = []; ar = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)); s = 1 if ar > 0 else -1
    L = []
    for i in range(n): a, b = P[i], P[(i + 1) % n]; t = (b - a) / np.linalg.norm(b - a); m = np.array([t[1], -t[0]]) * s; L.append((a + m * d, t))
    for i in range(n): (a, t), (b, w) = L[i - 1], L[i]; k = np.linalg.solve(np.array([t, -w]).T, b - a); Q.append(a + t * k[0])
    return np.array(Q)
def fianchi(P, prof, sotto=False, sopra=False): # walls that go all round: prof = [(how far out, height)]
    n = len(P); V = np.concatenate([np.c_[scosta(P, d)[:, 0], np.full(n, y), scosta(P, d)[:, 1]] for d, y in prof]); F = []
    ar = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n))
    for j in range(len(prof) - 1):
        for i in range(n): a, b = j * n + i, j * n + (i + 1) % n; F += [[a, a + n, b], [b, a + n, b + n]] if ar < 0 else [[a, b, a + n], [b, b + n, a + n]]
    return V, np.array(F)
def griglia(f, nu, nv, su=True): # a sheet: f(u, v) with u, v in 0..1
    V = np.array([f(i / nu, j / nv) for j in range(nv + 1) for i in range(nu + 1)], float); F = []
    for j in range(nv):
        for i in range(nu): a = j * (nu + 1) + i; q = [[a, a + 1, a + nu + 1], [a + 1, a + nu + 2, a + nu + 1]]; F += q if su else [t[::-1] for t in q]
    return V, np.array(F)
def capiton(x, y, p): # how swollen a quilted cloth is at a point: diamonds, with a button where they meet
    a, b = (x + y) / p, (x - y) / p; return abs(math.sin(math.pi * a) * math.sin(math.pi * b)) ** .45
def foglia(l, w, M, col, o, piega=.35): V = np.array([[0, 0, 0], [w, w * piega, l * .42], [0, 0, l * .5], [-w, w * piega, l * .42], [0, -.05 * l, l]]); F = np.array([[0, 2, 1], [0, 3, 2], [2, 4, 1], [2, 3, 4]]); o.piu((V, F), M, col, 7, 60)
def rosa(r, M, col, o):
    for j, (k, h, n) in enumerate(((.42, .75, 5), (.75, .60, 6), (1., .38, 7))):
        for i in range(n):
            a = i * 2 * PI / n + j * .7; V = np.array([[-.36, 0, .12], [.36, 0, .12], [.44, h * .7, k * .85], [0, h, k * 1.02], [-.44, h * .7, k * .85]]) * r; F = np.array([[0, 1, 2], [0, 2, 3], [0, 3, 4]]); o.piu((V, F), M @ RY(a), 0, 7, 180, colore=lambda p, nr, j=j: srgb(col) * (.55 + .26 * j + .25 * p[1] / r))
# ---------- the Count's bed: he has fainted at table, and they have put him to bed in the middle of the party. The quilt comes down to the floor in front: for the karts it is a ramp, and the mattress throws them up ----------
RIM, LR, LB = 4.4, 11., 18.7; PETR, LINO, CREMA, LACCA, AVO = 0x37626e, 0xf6f1e6, 0xe8dcc4, 0xefe6d2, 0xeadfc4
Y = lambda z: RIM * (max(0, (z + LR) / LR)) ** 1.25 if z < 0 else RIM
def ss(a, b, x): t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def verso_(vf, su): # a sheet with its good side where su (point, normal -> number) says
    V, F = vf; n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); c = V[F].mean(1); return V, (F if sum(su(p, m) for p, m in zip(c, n)) > 0 else F[:, ::-1])
def tela(z, u, y0, giu, w=4.35, gonfio=0., q=0.): # a point of a cloth that lies on something as wide as 2w and comes down at the sides: u from -1 to 1
    a, e = abs(u), 1 if u > 0 else -1
    if a < .58: x = a / .58 * w; return [e * x, y0 + .10 + gonfio * math.exp(-(x / 2.5) ** 2) + q * capiton(e * x, z, 2.3), z]
    t = (a - .58) / .42; h = max(.02, y0 - giu); r = min(.42, h * .5); k = min(1, t / .22) * PI / 2; s = max(0, (t - .22) / .78); p = (.10 + .34 * s) * min(1, h / 1.6); return [e * (w + r * math.sin(k) + s * .18 + p * (.55 * math.sin(z * 2.5) + .30 * math.sin(z * 4.7 + 1.3))), y0 + .10 - r * (1 - math.cos(k)) - s * (h - r), z]
def raso(col, p=2.3, k=.55): return lambda q, n: srgb(col) * (.70 + k * capiton(q[0], q[2], p) + .25 * max(0, n[1]))
def cuscino(w, h, d, M, o, col=LINO, g=12): # swollen in the middle, pinched at the corners, with a cord all round
    L = np.linspace(-1, 1, g); X, Z = np.meshgrid(L, L); q = np.clip((1 - X ** 2) * (1 - Z ** 2), 0, 1); m = np.minimum(np.abs(X), np.abs(Z)); ec = 1 - .10 * (1 - np.maximum(np.abs(X), np.abs(Z)) ** 6 * m ** 2); F = []
    V = np.concatenate([np.stack([X * w * ec, s * h * q ** .40 + .05 * np.sin(X * 5 + Z * 3) * q, Z * d * ec], -1).reshape(-1, 3) for s in (1, -1)])
    for s in (0, 1):
        for j in range(g - 1):
            for i in range(g - 1): a = s * g * g + j * g + i; f = [[a, a + g, a + 1], [a + 1, a + g, a + g + 1]]; F += f if s == 0 else [t[::-1] for t in f]
    o.piu((V, np.array(F)), M, col, 0, 80); B = [(L[i], -1) for i in range(g)] + [(1, L[i]) for i in range(1, g)] + [(L[-1 - i], 1) for i in range(1, g)] + [(-1, L[-1 - i]) for i in range(1, g)]; ec_ = lambda x, z: 1 - .10 * (1 - max(abs(x), abs(z)) ** 6 * min(abs(x), abs(z)) ** 2)
    o.piu(tubo([(x * w * ec_(x, z), 0, z * d * ec_(x, z)) for x, z in B], .10, 6), M, ORO, 0, 70)
# ---------- the blanket: thick cream wool knitted in cables, as the fishermen of the islands wear it. Every cable is a true strand that goes over and under the others, laid on the cloth ----------
CHIARO, FONDO, MIELE = srgb(0xecdfc0), srgb(0x8f7148), srgb(0xe6d3a8)
def maglia(o, M, col, verso=1): # a grid of points M[j][i] with a colour for each of them
    M = np.array(M, float); h, m = M.shape[:2]; K_ = {}; V = M.reshape(-1, 3); [K_.setdefault(tuple(np.round(p, 5)), q) for p, q in zip(V, np.array(col, float).reshape(-1, 3))]
    F = np.array([q for j in range(h - 1) for i in range(m - 1) for q in ([j * m + i, (j + 1) * m + i, j * m + i + 1], [j * m + i + 1, (j + 1) * m + i, (j + 1) * m + i + 1])]); o.piu((V, F if verso > 0 else F[:, ::-1]), None, 0, 0, 180, colore=lambda p, n: K_[tuple(np.round(p, 5))])
class Coperta:
    def __init__(s, o, tl, largo): s.o, s.t, s.w = o, tl, largo # tl(z, u) -> a point of the cloth; largo(z): half of its flat part
    def u(s, z, c): # c: metres from the middle, along the cloth; over the edge a number from 0 to 1 more: how far down the side
        w = s.w(z); return c / w * .58 if abs(c) <= w else math.copysign(.58 + .42 * min(1, abs(c) - w), c)
    def p(s, z, c, h=0.):
        u = s.u(z, c); P = np.array(s.t(z, u)); A_, B_ = np.array(s.t(z, u + .006)) - s.t(z, u - .006), np.array(s.t(z + .05, u)) - s.t(z - .05, u); n = np.cross(B_, A_); n /= np.linalg.norm(n) + 1e-12; return P + n * h, n
    def filo(s, Z, C, H, W, A, tinta_, n=5, passo=0): # a strand of wool along the points (z, c), h above the cloth, W wide and A thick
        m = len(Z); W, A, H = (np.broadcast_to(np.asarray(q, float), m) for q in (W, A, H)); Q = [s.p(z, c, h) for z, c, h in zip(Z, C, H)]; P = np.array([q[0] for q in Q]); N = np.array([q[1] for q in Q]); T_ = np.gradient(P, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None] + 1e-12; B_ = np.cross(N, T_); g = np.radians(np.linspace(-104, 104, n + 1)); R, K_ = [], []
        for j in range(m):
            v = .5 + .5 * math.cos(PI * (j + passo)); al = lambda q: v if abs(q) < .6 else 1 - v; R.append([P[j] + (B_[j] * math.sin(q) * W[j] + N[j] * math.cos(q) * A[j]) * (.93 + .14 * al(q)) for q in g]); K_.append([FONDO * (1 - k) + tinta_ * k for q in g for k in [np.clip(-.04 + .72 * max(0, math.cos(q * .86)) ** .8 + .40 * al(q), 0, 1.08)]]) # the stitches: on every other row the middle is swollen and light, on the others the sides
        maglia(s.o, R, K_)
    def corda(s, z0, z1, c0, A, W, giro_, P=2.3, passo=.215, alto=None, tinta_=CHIARO): # two strands that twist round each other
        Z = np.linspace(z0, z1, max(3, round((z1 - z0) / passo) + 1)); k = np.ones(len(Z)) if alto is None else np.array([alto(z) for z in Z])
        for f in (0, PI): q = giro_ * 2 * PI * Z / P + f; s.filo(Z, c0 + A * np.sin(q), (.05 + .10 * (1 + np.cos(q))) * k, W * (1 - .18 * np.abs(np.cos(q)) ** 2 + .10), .20 * k, tinta_, 5, 0 if f else 1)
    def costa(s, z0, z1, c, W, A, n=24, tinta_=CHIARO, alto=None): Z = np.linspace(z0, z1, n); k = np.ones(n) if alto is None else np.array([alto(z) for z in Z]); s.filo(Z, np.full(n, c), 0., W, A * k, tinta_, 4)
    def spiga(s, z0, z1, L, passo=.98, alto=None): # the cable of the ear of wheat: arms that climb towards the middle, one over the other. It points up the slope, like an arrow
        for i, z in enumerate(np.arange(z0, z1 - 1.3, passo)):
            for e in (1, -1):
                q = np.linspace(0, 1, 10); k = 1. if alto is None else alto(z + .6); so = (i % 2 == 0) == (e > 0); g_ = np.clip(np.minimum(q / .16, (1 - q) / .14), 0, 1) ** .5; c = e * (L * (1 - q) ** 1.04 + .10 - .46 * q ** 2.4); s.filo(z + 1.75 * q ** .86, c, (.02 + .16 * np.sin(PI * np.clip(q * .86, 0, 1)) + (.10 if so else -.02) * q) * k, (.20 + .16 * np.sin(PI * np.clip(.08 + q * .86, 0, 1))) * g_ + .004, (.12 + .13 * np.sin(PI * np.clip(.10 + q * .80, 0, 1))) * g_ * k + .002, MIELE, 5, i) # the two arms cross in the middle: once one is on top, once the other
    def tela_(s, z0, z1, nu, nv, k=1.): # the cloth under the cables: grains of rice
        Z = np.linspace(z0, z1, nv + 1); U = np.r_[np.linspace(-1, -.58, nu // 2 - 2), np.linspace(-.45, .45, 4), np.linspace(.58, 1, nu // 2 - 2)]; nu = len(U) - 1; maglia(s.o, [[s.t(z, u) for u in U] for z in Z], [[(FONDO * .45 + CHIARO * .55) * k * (.80 + .26 * ((i + j) % 2)) for i in range(nu + 1)] for j in range(nv + 1)])
    def frangia(s, Z, e): # tassels along the side
        for z in Z: p = np.array(s.t(z, e * .999)); s.o.piu(giro([(.0, .10), (.085, .05), (.060, -.03), (.120, -.28), (0, -.42)], 9), T(*(p + [e * .03, 0, 0])) @ RZ(e * .10) @ RX(.18 * math.sin(z * 7)), 0xe9dbba, 0, 80)
def letto():
    o = Cosa(); W = 4.7
    # the frame: ivory lacquer and gold, on four turned feet; under it a pleated skirt that comes down to the floor
    for e in (1, -1):
        o.piu(scatola(.55, 1.5, LB - .5, .14), T(e * W, 2.35, LB / 2), LACCA, 1); o.piu(scatola(.16, .20, LB - .9, .05), T(e * (W + .30), 2.62, LB / 2), ORO, 2)
        o.piu(verso_(griglia(lambda u, v, e=e: [e * (W - .05 + (.05 + .14 * v) * math.sin(u * LB * 5.2)), 1.75 - 1.70 * v, .4 + u * (LB - .7)], 84, 2), lambda p, n, e=e: e * n[0]), None, 0, 0, 180, colore=lambda p, n: srgb(ORO) * .9 if p[1] < .06 else srgb(CREMA) * .95)
        for z in (.5, LB - .4): o.piu(giro([(0, 0), (.42, 0), (.50, .25), (.30, .7), (.46, 1.1), (.42, 1.6), (.56, 1.8)], 14), T(e * (W + .05), 0, z), ORO, 2)
    o.piu(scatola(2 * W + .2, 1.5, LB - .8, .5, 3), T(0, 3.55, LB / 2), LINO, 0, 60) # the mattress
    # the blanket: from the floor, up the slope, over the mattress
    wz = lambda z: 4.1 + .35 * ss(-.6, .6, z); C_ = Coperta(o, lambda z, u: tela(z, u, Y(z) if z < 0 else RIM + .03 * ss(0, .5, z), .02 + 1.73 * ss(-.45, 1.2, z), wz(z)), wz); giu_ = lambda z: 1 - .78 * ss(3.3, 4.3, z) * (1 - ss(5., 6.4, z)) # (under the edge of the turned end of the blanket the cables are flat)
    C_.tela_(-LR, 11.6, 20, 42); C_.spiga(-LR + .15, 11.2, 1.66, alto=giu_)
    for e in (1, -1):
        C_.costa(-LR, 11.6, e * 1.98, .17, .15, 32, alto=giu_); C_.corda(-LR + .05, 11.2, e * 2.72, .31, .29, e, passo=.23, alto=giu_); C_.costa(-LR, 11.6, e * 3.46, .17, .15, 32, alto=giu_); C_.costa(-LR, 11.6, e * 3.86, .17, .15, 32, MIELE, giu_)
        C_.corda(-.2, 11.6, e * (4.44 + .46), .085, .27, e, passo=.30, alto=lambda z: ss(-.3, .9, z)); C_.costa(-.2, 11.6, e * (4.44 + .22), .15, .12, 18, alto=lambda z: ss(-.3, .9, z)); C_.costa(-.2, 11.6, e * (4.44 + .74), .15, .12, 18, alto=lambda z: ss(-.3, .9, z)); C_.frangia(np.arange(1.2, 11.5, .92), e)
    for x in np.arange(-4.14, 4.2, .46): o.piu(giro([(.0, .02), (.105, .08), (.072, .17), (.135, .46), (.095, .62), (0, .66)], 9), T(x, .13, -LR + .02) @ RZ(.16 * math.sin(x * 11)) @ RX(-PI / 2 - .10), 0xe9dbba, 0, 80)
    o.piu(tubo([(x, .14, -LR + .06) for x in np.linspace(-4.25, 4.25, 9)], .14, 9), S(1, .8, 1), 0xefe2c4, 0, 80)
    # the pillows, and the head of the bed: padded velvet in a golden frame, with a shell in the middle
    cuscino(4.0, .95, 2.3, T(0, 4.75, 15.1) @ RX(-.16), o); cuscino(3.1, .80, 1.9, T(.7, 5.55, 16.6) @ RY(.10) @ RX(-.62), o)
    P = curva([(-4.9, 0), (-5.0, 3.0), (-5.05, 4.7), (-4.5, 5.35), (-3.3, 5.35), (-2.0, 5.7), (0, 6.25), (2.0, 5.7), (3.3, 5.35), (4.5, 5.35), (5.05, 4.7), (5.0, 3.0), (4.9, 0)], 4)[:, :2]; o.piu(lastra(P, .55, .16), T(0, 0, LB - .28), LACCA, 1, 40)
    o.piu(tubo([(x * .965, y * .985 + .02, LB - .62) for x, y in P if y > 2.4], .15, 7), None, ORO, 2, 60)
    def testata(u, v): x = (u * 2 - 1) * 4.3; alto = np.interp(abs(x), [0, 2.0, 3.3, 4.3], [5.75, 5.2, 4.9, 4.75]); y = 3.6 + v * (alto - 3.6); return [x, y, LB - .62 - .30 * capiton(x, y, 1.5) * min(1, 8 * min(1 - abs(u * 2 - 1), 1 - v) + .15)]
    o.piu(verso_(griglia(testata, 26, 8), lambda p, n: -n[2]), None, 0, 0, 180, colore=lambda p, n: srgb(PETR) * (.60 + .55 * abs(n[2])))
    for i in range(7): a = (i - 3) * .36; o.piu(foglia_(1.15, .24), T(0, 5.72, LB - .66) @ RZ(a), ORO, 2, 70)
    o.piu(sfera_(.26, 2), T(0, 5.70, LB - .72) @ S(1, 1, .6), 0xf6e6c0, 1)
    for e in (1, -1): o.piu(giro([(.30, 0), (.42, .15), (.24, .4), (.40, .75), (.34, 1.05), (.12, 1.3), (0, 1.35)], 12), T(e * 4.72, 5.05, LB - .28), ORO, 2)
    return o
def foglia_(l, w): V = np.array([[0, 0, 0], [w, l * .55, -.10], [0, l * .6, -.20], [-w, l * .55, -.10], [0, l, 0]]); return V, np.array([[0, 2, 1], [0, 3, 2], [2, 4, 1], [2, 3, 4]])
def lembo(): # the end of the quilt with the sheet turned down over it: its edge is the line z = 0. It moves by itself: when the Count is frightened he pulls it over his head
    o = Cosa(); f = lambda z: 1.30 * ss(-7.4, -2.5, z); wz = lambda z: 4.55
    C_ = Coperta(o, lambda z, u: tela(z, u, RIM + .16 * ss(-7.4, -6.6, z), 1.62, 4.55, f(z)), wz); C_.tela_(-7.4, 0., 20, 16); k = lambda z: ss(-7.5, -6.7, z) * (1 - ss(-2.5, -1.9, z)); C_.spiga(-7.3, -1.2, 1.66, alto=k)
    for e in (1, -1):
        C_.costa(-7.4, -1.9, e * 1.98, .17, .15, 14, alto=k); C_.corda(-7.35, -1.9, e * 2.72, .31, .29, e, alto=k); C_.costa(-7.4, -1.9, e * 3.46, .17, .15, 14, alto=k); C_.costa(-7.4, -1.9, e * 3.86, .17, .15, 14, MIELE, k)
        C_.corda(-7.4, -.2, e * (4.55 + .46), .085, .27, e, passo=.30); C_.costa(-7.4, -.2, e * (4.55 + .22), .15, .12, 14); C_.costa(-7.4, -.2, e * (4.55 + .74), .15, .12, 14)
    def risvolto(u, v): z = -2.3 + v * 2.55; p = tela(min(z, .02), u * 2 - 1, RIM + .30, 2.3, 4.60, f(0) + .02, .02); p[1] -= .55 * ss(-.12, .25, z) + .10 * ss(-2.0, -2.3, z); p[2] = z + .05 * math.sin(u * 40); return p
    o.piu(verso_(griglia(risvolto, 34, 9), lambda p, n: n[1]), None, 0, 0, 180, colore=lambda p, n: srgb(0xe6cb96) if -1.98 < p[2] < -1.55 else srgb(LINO))
    return o
def pezzuola(): # a wet cloth, folded, to put on a forehead
    o = Cosa(); f = lambda dy, m: (lambda u, v: [(u * 2 - 1) * m, dy - .95 * (abs(u * 2 - 1) ** 2.2) - .10 * math.sin(v * 9 + u * 4) * .5, (v * 2 - 1) * 1.0])
    for dy, m in ((.34, 1.9), (.18, 1.96), (.02, 2.0)): o.piu(verso_(griglia(f(dy, m), 12, 4), lambda p, n: n[1]), None, 0, 0, 180, colore=lambda p, n: srgb(0x7fa8d8) if abs(abs(p[2]) - .72) < .16 else srgb(0xf4f8fb))
    return o
# ---------- the refreshments: a long table with a white cloth, and good things to eat on it ----------
LUNGA, FONDA, ALTA = 13., 3.7, 8.6
def tavola():
    o = Cosa(); r = 1.0; P = [] ; D_ = [(LUNGA - r, FONDA - r, 0), (-LUNGA + r, FONDA - r, 1), (-LUNGA + r, -FONDA + r, 2), (LUNGA - r, -FONDA + r, 3)]
    for cx, cz, q in D_:
        for a in np.linspace(0, PI / 2, 4): P.append((cx + r * math.cos(a + q * PI / 2), cz + r * math.sin(a + q * PI / 2)))
    P = np.array(P + P[:1]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; N = 100; t = np.linspace(0, s[-1], N, endpoint=False); X, Z = np.interp(t, s, P[:, 0]), np.interp(t, s, P[:, 1]); tx, tz = np.gradient(X), np.gradient(Z); l = np.hypot(tx, tz) + 1e-9; nx, nz = tz / l, -tx / l; g = np.sign((X * nx + Z * nz).mean()); nx, nz = nx * g, nz * g
    R_ = [(0, .02, 0), (.025, .16, 0), (.06, .20, .1), (.35, .26, .6), (.62, .34, .9), (.875, .42, 1), (.876, .43, 1), (.925, .45, 1), (.926, .45, 1), (.985, .48, 1)]; V = []
    for v, fu, k in R_: p = fu + k * (.17 * np.sin(t * 2.05) + .09 * np.sin(t * 3.9 + 1)); V.append(np.stack([X + nx * p, np.full(N, ALTA * (1 - v)), Z + nz * p], 1))
    V = np.concatenate(V); F = np.array([q for j in range(len(R_) - 1) for i in range(N) for q in ([j * N + i, j * N + (i + 1) % N, (j + 1) * N + i], [j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i])]); c = V[F].mean(1); n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); F = F if (n[:, 0] * c[:, 0] / 9 + n[:, 2] * c[:, 2]).sum() > 0 else F[:, ::-1]
    o.piu((V, F), None, 0, 0, 180, colore=lambda p, n: srgb(ORO) if ALTA * (1 - .9255) < p[1] < ALTA * (1 - .8755) else srgb(LINO))
    o.piu(scatola(2 * LUNGA + .1, .12, 2 * FONDA + .1, .04), T(0, ALTA, 0), LINO, 0)
    # satin swags along the front, held up by little roses
    for i in range(4):
        x0, x1 = -LUNGA + .4 + i * (2 * LUNGA - .8) / 4, -LUNGA + .4 + (i + 1) * (2 * LUNGA - .8) / 4
        def fest(u, v, x0=x0, x1=x1): c = 4 * u * (1 - u); y = ALTA - .25 - .25 * c - v * (.35 + 1.55 * c); return [x0 + (x1 - x0) * u, y, FONDA + .34 + .30 * math.sin(v * PI) * (.4 + c) + .07 * math.sin(v * 16) * c + .10 * v]
        o.piu(verso_(griglia(fest, 12, 6), lambda p, n: n[2]), None, 0, 0, 180, colore=lambda p, n: srgb(0xd9bd85) * (.72 + .38 * max(0, n[2])))
    for i in range(5): rosa(.62, T(-LUNGA + .4 + i * (2 * LUNGA - .8) / 4, ALTA - .55, FONDA + .55) @ RX(PI / 2), [0xf0b8bc, 0xf6e4d0][i % 2], o)
    return o
def coppa_(o, x, y, z, k=1., col=0xf0cf6a): # a glass of lemonade
    G = 0xe6eef2; o.piu(giro([(0, 0), (.42, .02), (.07, .12), (.06, .85), (.16, .98)], 12), T(x, y, z) @ S(k), G, 1); o.piu(giro([(.16, .98), (.42, 1.20), (.50, 1.62), (.52, 1.72)], 12), T(x, y, z) @ S(k), G, 1); o.piu(giro([(.50, 1.58), (0, 1.60)], 12), T(x, y, z) @ S(k), col, 1)
def alzata(o, x, y, z): # three plates, one above the other, with small cakes
    Q = [0xf2a7b0, 0xf6e3a1, 0xb9d9b0, 0xc9a4d6, 0xf5efe2, 0x8a5230]; o.piu(tubo([(x, y, z), (x, y + 6.6, z)], .12, 6), None, ORO, 2); o.piu(sfera_(.32, 2), T(x, y + 6.8, z), ORO, 2); c = 0
    for r, h in ((2.5, .55), (1.85, 2.75), (1.2, 4.7)):
        o.piu(giro([(0, 0), (r * .9, .02), (r, .16), (r * 1.02, .20), (r * .9, .10), (0, .08)], 22), T(x, y + h, z), 0xf4f1ea, 1); o.piu(giro([(r * 1.0, .15), (r * 1.04, .20), (r * 1.0, .24)], 22), T(x, y + h, z), ORO, 2); n = int(r * 3.6)
        for i in range(n):
            a = i * 2 * PI / n + r; m = T(x + math.sin(a) * r * .70, y + h + .12, z + math.cos(a) * r * .70); q = Q[c % 6]; c += 1
            if c % 3: o.piu(giro([(0, 0), (.40, .02), (.46, .14), (.40, .26), (.36, .29), (.42, .33), (.46, .45), (.36, .60), (0, .66)], 11), m, q, 7, 60)
            else: o.piu(giro([(.30, 0), (.42, .40), (.46, .46), (.36, .72), (.16, .95), (0, 1.0)], 11), m, [0xf7f0e4, 0xf4b6bf][c % 2], 7, 60); o.piu(sfera_(.15, 1), m @ T(0, 1.05, 0), 0xc3202c, 1)
def frutta(o, x, y, z): # a silver cup full of grapes, lemons and strawberries
    o.piu(giro([(0, 0), (1.0, .04), (.9, .2), (.25, .5), (.22, 1.1), (.6, 1.35), (1.9, 1.75), (2.25, 2.35), (2.32, 2.45), (2.1, 2.40), (0, 2.1)], 22), T(x, y, z), ACC, 2); g = np.random.default_rng(3)
    for i in range(3): a = i * 2.1 + .4; o.piu(sfera_(1, 2), T(x + math.sin(a) * 1.0, y + 2.75, z + math.cos(a) * 1.0) @ RY(a) @ RZ(.3) @ S(.95, .70, .70), 0xf2cc2c, 7)
    for k, (gx, gz, col) in enumerate(((-.9, .9, 0x5b2a6e), (1.2, .7, 0x9cb84a), (.1, -.6, 0x5b2a6e))):
        for i in range(13): h = 1 - i / 13; r = .75 * (1 - h) ** .5; a = i * 2.4; o.piu(sfera_(.30, 1), T(x + gx * (1.25 - .3 * h) + math.sin(a) * r * .8, y + 3.4 - 1.35 * (1 - h) + .5 * (k == 2), z + gz * (1.25 - .3 * h) + math.cos(a) * r * .8), col, 1, 80)
    for i in range(6): a = i * 1.05 + .3; o.piu(giro([(0, -.42), (.22, -.22), (.32, .05), (.22, .24), (0, .28)], 8), T(x + math.sin(a) * 1.75, y + 2.62, z + math.cos(a) * 1.75) @ RZ(g.uniform(-.8, .8)), 0xc8202e, 1)
def ponce(o, x, y, z): # the punch bowl: lemonade with slices of lemon, a ladle, small cups
    o.piu(giro([(0, 0), (1.1, .04), (.95, .22), (.55, .45), (1.5, .85), (2.3, 1.8), (2.5, 2.6), (2.62, 2.72), (2.42, 2.66), (2.35, 2.4)], 26), T(x, y, z), ACC, 2); o.piu(giro([(2.4, 2.38), (0, 2.42)], 26), T(x, y, z), 0xf4d264, 1)
    for i in range(6): a = i * 1.13; r = .7 + .9 * (i % 2); o.piu(giro([(.52, 0), (.52, .08), (.44, .10), (0, .10)], 14), T(x + math.sin(a) * r, y + 2.42, z + math.cos(a) * r), 0xfbe98a, 7); o.piu(giro([(.53, -.01), (.56, .05), (.52, .11)], 14), T(x + math.sin(a) * r, y + 2.42, z + math.cos(a) * r), 0xe0b41c, 7)
    o.piu(tubo(curva([(x + .4, y + 2.2, z + .3), (x + 1.7, y + 3.2, z + .7), (x + 3.0, y + 4.6, z + 1.1), (x + 3.35, y + 4.7, z + 1.2)], 5), .11, 6), None, ACC, 2)
    for i in range(6): a = -1.1 + i * .44; coppa_(o, x + math.sin(a) * 3.9, y, z + math.cos(a) * 2.9 - .3, .95)
def piramide(o, x, y, z): # the glasses one on the other: 10, 6, 3, 1
    k = 1.25; p = 1.16 * k
    for n, liv in ((4, 0), (3, 1), (2, 2), (1, 3)):
        for i in range(n):
            for j in range(n - i): coppa_(o, x + (j + i * .5 - (n - 1) * .5) * p, y + liv * 1.72 * k, z + (i - (n - 1) / 3.) * p * .866, k)
def panico(o, x, y, z): # a vase with ears of millet, what cockatiels like best
    o.piu(giro([(0, 0), (.9, .02), (1.05, .3), (.7, .7), (1.25, 1.8), (1.45, 2.9), (1.0, 3.9), (.72, 4.4), (1.0, 4.9), (.9, 4.9), (.6, 4.4), (0, 4.3)], 20), T(x, y, z), 0x6f9ac4, 1); o.piu(giro([(1.25, 1.75), (1.31, 1.82), (1.27, 1.90)], 20), T(x, y, z), ORO, 2); o.piu(giro([(1.0, 4.85), (1.06, 4.92), (1.0, 4.98)], 20), T(x, y, z), ORO, 2)
    for i in range(9):
        a = i * 2.4; l = .5 + .9 * ((i * .618) % 1); h = 4.2 + 1.7 * ((i * .38) % 1); C = curva([(x + math.sin(a) * .3, y + 4.5, z + math.cos(a) * .3), (x + math.sin(a) * l, y + 4.6 + h * .5, z + math.cos(a) * l), (x + math.sin(a) * l * 2.0, y + 4.4 + h * .92, z + math.cos(a) * l * 1.6), (x + math.sin(a) * l * 3.1, y + 4.6 + h * .80, z + math.cos(a) * l * 2.3)], 6); m = len(C); r = np.array([.05 if j < m * .42 else .34 * math.sin(PI * min(1, .12 + (j / m - .42) / .62)) ** .6 * (1 + .16 * math.sin(j * 2.6)) for j in range(m)])
        o.piu(tubo(C, r, 9), None, 0, 7, 50, colore=lambda q, n: srgb([0xdcae4c, 0xe6c06a, 0xcf9a3a][i % 3]) * (.8 + .3 * abs(math.sin(q[1] * 9 + q[0] * 7))))
    for i in range(6): a = i * 1.05; o.piu(verso_(griglia(lambda u, v, a=a: [x + math.sin(a) * (.4 + 2.1 * u) + math.cos(a) * (v - .5) * .5 * math.sin(PI * min(1, u + .1)), y + 4.7 + 2.0 * u - 2.2 * u * u, z + math.cos(a) * (.4 + 2.1 * u) - math.sin(a) * (v - .5) * .5 * math.sin(PI * min(1, u + .1))], 6, 2), lambda p, n: n[1]), None, 0x7f9a4a, 7, 80)
def tartine(o, x, y, z, w=2.6): # a tray with small open sandwiches
    o.piu(scatola(2 * w, .14, 2.6, .05), T(x, y + .1, z), ACC, 2); o.piu(tubo([(x - w, y + .2, z - 1.3), (x + w, y + .2, z - 1.3), (x + w, y + .2, z + 1.3), (x - w, y + .2, z + 1.3), (x - w, y + .2, z - 1.3)], .09, 5), None, ORO, 2)
    for i in range(8): m = T(x + (i % 4 - 1.5) * w * .46, y + .17, z + (i // 4 - .5) * 1.15) @ RY(i * .5); o.piu(scatola(.86, .26, .62, .06), m @ T(0, .13, 0), 0xd9a860, 7); o.piu(scatola(.76, .10, .54, .04), m @ T(0, .30, 0), [0xf6f0dc, 0xb7d08a, 0xf2b48c][i % 3], 7); o.piu(sfera_(.15, 1), m @ T(0, .42, 0), [0xc3202c, 0x3f5a2a, 0xe8b830][i % 3], 1)
def crostata(o, x, y, z, r=2.0): o.piu(giro([(0, 0), (r * .9, 0), (r, .55), (r * 1.04, .62), (r * .92, .60), (r * .90, .48), (0, .50)], 24), T(x, y, z), 0xd99f56, 7); o.piu(giro([(r * .90, .52), (0, .55)], 24), T(x, y, z), 0xb3222e, 1); [o.piu(tubo([(x - math.sqrt(r * r * .8 - q * q), y + .60, z + q), (x + math.sqrt(r * r * .8 - q * q), y + .60, z + q)] if d else [(x + q, y + .62, z - math.sqrt(r * r * .8 - q * q)), (x + q, y + .62, z + math.sqrt(r * r * .8 - q * q))], .13, 5), None, 0xe0ac62, 7) for d in (0, 1) for q in (-1.1, -.37, .37, 1.1)]
def dolce(o, x, y, z): # the great cake: three storeys of cream, with a small golden cockatiel's crest on the top
    o.piu(giro([(0, 0), (3.5, .02), (3.6, .22), (3.3, .28), (0, .28)], 26), T(x, y, z), ACC, 2); h = .28
    for r, a, c in ((3.0, 2.3, 0xfaf3e6), (2.15, 1.9, 0xf7d9d4), (1.35, 1.6, 0xfaf3e6)):
        o.piu(giro([(r, 0), (r, a - .22), (r - .07, a - .06), (r - .22, a), (0, a + .02)], 30), T(x, y + h, z), c, 7, 50); n = int(r * 6)
        for i in range(n): b = i * 2 * PI / n; o.piu(sfera_(.20, 1), T(x + math.sin(b) * r, y + h + .16, z + math.cos(b) * r), 0xfffaf0, 7, 90); o.piu(giro([(.17, 0), (.13, .2), (0, .32)], 7), T(x + math.sin(b) * (r - .3), y + h + a, z + math.cos(b) * (r - .3)), [0xc3202c, 0xfffaf0][i % 2], [1, 7][i % 2], 80)
        m = int(r * 3)
        for i in range(m): b0, b1 = i * 2 * PI / m, (i + 1) * 2 * PI / m; o.piu(tubo([(x + math.sin(b0 + (b1 - b0) * t) * (r + .07), y + h + a * .80 - .34 * 4 * t * (1 - t), z + math.cos(b0 + (b1 - b0) * t) * (r + .07)) for t in np.linspace(0, 1, 5)], .08, 5, False), None, ORO, 2, 70)
        h += a
    for i, (b, l) in enumerate(((-.5, 1.5), (-.25, 1.9), (0, 2.2), (.28, 1.8), (.55, 1.4))): o.piu(foglia_(l, .26), T(x, y + h, z) @ RZ(b), ORO, 2, 70); o.piu(foglia_(l, .26), T(x, y + h, z) @ RY(PI) @ RZ(-b), ORO, 2, 70)
def rinfresco1(): # cake in the middle
    o = tavola(); y = ALTA + .06; dolce(o, 0, y, -.2); alzata(o, -9.4, y, -.4); ponce(o, 8.8, y, -.5); tartine(o, -5.0, y, 1.7, 1.7); crostata(o, 4.7, y, 1.4, 1.5); [coppa_(o, -12.2 + (i % 2) * .5, y, -2.2 + i * 1.1, .95) for i in range(5)]; return o
def rinfresco2(): # glasses in the middle
    o = tavola(); y = ALTA + .06; piramide(o, 0, y, 0); panico(o, -9.0, y, -.6); frutta(o, 8.8, y, -.3); crostata(o, -5.0, y, 1.0, 1.7); tartine(o, 5.0, y, 1.5, 1.7); [coppa_(o, 11.9 - (i % 2) * .5, y, -2.4 + i * 1.0, .95) for i in range(5)]; return o
def torta(): # the cake that nobody could find, or what is left of it, on its plate
    o = Cosa(); q = Cosa(); q.piu(giro([(3.1, 0), (3.1, 4.7), (3.35, 4.7), (3.35, 5.6), (3.2, 5.7), (0, 5.72)], 26), None, 0xc98a94, 0, 40); q.piu(giro([(3.12, 4.62), (3.38, 4.66), (3.38, 4.78)], 26), None, ORO, 2); [q.piu(scatola(1.0, 5.0, .10, .02), RY(a) @ T(0, 2.5, 3.12), 0xf4e6d2, 0) for a in (0, PI / 2, PI, -PI / 2)]; o.piu(giro([(0, 0), (2.7, .02), (2.95, .26), (2.8, .24), (0, .14)], 24), None, 0xf4f1ea, 1); a0, a1 = 1.05, 2 * PI - .35
    for y0, y1, c in ((.16, .62, 0xc98a4a), (.62, .84, 0xfff6ea), (.84, 1.30, 0xc98a4a), (1.30, 1.50, 0xc3303a), (1.50, 1.96, 0xc98a4a)):
        o.piu(giro([(2.1, y0), (2.1, y1)], 26, a0, a1), None, 0xfbf3e8, 7, 60)
        for a, s in ((a0, 1), (a1, -1)): V = np.array([[0, y0, 0], [math.sin(a) * 2.08, y0, math.cos(a) * 2.08], [math.sin(a) * 2.08, y1, math.cos(a) * 2.08], [0, y1, 0]]); F = np.array([[0, 1, 2], [0, 2, 3]]); o.piu((V, F if s < 0 else F[:, ::-1]), None, c, 7)
    o.piu(giro([(2.1, 1.96), (2.02, 2.12), (0, 2.16)], 26, a0, a1), None, 0xfff8ee, 7, 50)
    for i in range(9): a = a0 + .35 + i * (a1 - a0 - .5) / 8.5; o.piu(sfera_(.24, 1), T(math.sin(a) * 1.65, 2.28, math.cos(a) * 1.65), 0xc3202c, 1, 80); o.piu(giro([(.36, 0), (.26, .16), (.0, .26)], 8), T(math.sin(a) * 1.65, 2.10, math.cos(a) * 1.65), 0xffffff, 7, 80)
    for x, z in ((1.6, 1.5), (2.1, .7), (1.0, 2.2), (2.4, 1.6)): o.piu(sfera_(.13, 1), T(x, .30, z), 0xc98a4a, 7)
    q.con(o, T(0, 5.74, 0)); return q
def candela(): # a stub of a candle on the floor, in its own puddle
    o = Cosa(); o.piu(giro([(1.0, 0), (.95, .10), (.62, .16), (.40, .30), (.37, 1.2), (.38, 2.35), (.42, 2.5), (.34, 2.58), (.22, 2.46), (0, 2.42)], 14), None, AVO, 7, 45)
    for a, h in ((.5, 1.4), (2.4, .9), (4.3, 1.8)): o.piu(tubo([(math.sin(a) * .37, 2.45, math.cos(a) * .37), (math.sin(a) * .42, 2.4 - h * .6, math.cos(a) * .42), (math.sin(a) * .42, 2.4 - h, math.cos(a) * .42)], [.08, .09, .13], 5), None, 0xf3ead2, 7, 60)
    o.piu(tubo([(0, 2.4, 0), (.02, 2.72, .02)], .04, 4), None, 0x0a0808, 7); return o
# ---------- the throne and the wardrobe ----------
def trono(): # the chair of the head of the family, at the end of the table: black oak, red velvet, a raven's crown of points. The seat is at y = 13, as those of the others
    o = Cosa(); N, V_ = 0x1e0f0b, 0x7d1020
    for x in (-1, 1):
        for z in (-1, 1): o.piu(giro([(0, 0), (.75, 0), (.85, .5), (.55, 1.2), (.75, 2.2), (.50, 4), (.62, 7.5), (.95, 8.6), (.70, 9.4), (.75, 12)], 12), T(x * 5.0, 0, z * 4.3), N, 1, 45)
    o.piu(scatola(11.6, 1.6, 10.4, .3), T(0, 11.8, 0), N, 1); V, F = sfera_(1, 3); V = np.sign(V) * np.abs(V) ** .6; o.piu((V, F), T(0, 12.9, .1) @ S(5.2, .95, 4.7), V_, 0, 80)
    for e in (1, -1): o.piu(tubo(curva([(e * 5.4, 12.2, 4.3), (e * 5.7, 16.0, 4.6), (e * 5.7, 17.6, 4.2), (e * 5.6, 17.9, 0), (e * 5.4, 18.4, -4.4)], 5), .62, 8), None, N, 1, 60); o.piu(sfera_(1.0, 2), T(e * 5.7, 17.6, 4.9), N, 1)
    # the back: tall, pointed, with a panel of velvet and studs all round
    P = curva([(-5.6, 12), (-5.7, 22), (-5.5, 31), (-4.2, 35.5), (-2.2, 38.5), (0, 43.5), (2.2, 38.5), (4.2, 35.5), (5.5, 31), (5.7, 22), (5.6, 12)], 4)[:, :2]; o.piu(lastra(P, 1.1, .25), T(0, 0, -4.9), N, 1, 30)
    Q = curva([(-4.1, 14), (-4.2, 22), (-4.0, 30), (-2.6, 34), (0, 37.5), (2.6, 34), (4.0, 30), (4.2, 22), (4.1, 14)], 4)[:, :2]; o.piu(lastra(Q, .5, .3), T(0, 0, -4.35), V_, 0, 40)
    for i in range(0, len(Q) - 1, 2): o.piu(sfera_(.24, 1), T(Q[i][0] * 1.06, Q[i][1] * 1.004 + .1, -4.05), ORO, 2)
    for x, y, h in ((-5.6, 31, 7.5), (5.6, 31, 7.5), (-3.2, 37, 5.5), (3.2, 37, 5.5), (0, 43, 6.5)): o.piu(giro([(.55, 0), (.75, .5), (.40, 1.1), (.55, 1.9), (.28, 3.0), (0, h)], 10), T(x, y, -4.9), N, 1, 50); o.piu(sfera_(.42, 1), T(x, y + 1.9, -4.9), ORO, 2)
    return o
def armadio(): # the wardrobe of the attic: it looks towards +z, 21 wide, 34 tall; the two doors are apart (anta)
    o = Cosa(); N, N2 = 0x2b160d, 0x1a0c07; W, H, D = 10.5, 31., 9.
    o.piu(scatola(2 * W + 1.4, 2.2, D + 1.2, .3), T(0, 1.1, -D / 2), N, 1); o.piu(scatola(2 * W, H, .6, .1), T(0, 2 + H / 2, -D), N2, 7); o.piu(scatola(2 * W, .8, D, .1), T(0, 2.4, -D / 2), N2, 7)
    for e in (1, -1): o.piu(scatola(.9, H, D, .15), T(e * (W - .1), 2 + H / 2, -D / 2), N, 1); o.piu(giro([(.8, 0), (.95, .8), (.6, 1.6), (.72, 3), (.55, 14), (.72, 26), (.6, 27.6), (.95, 28.4), (.8, 29.4)], 12), T(e * (W + .3), 2.4, .2), N, 1, 50)
    o.piu(scatola(2 * W + 2.4, 1.2, D + 1.6, .3), T(0, 2 + H + .5, -D / 2 + .2), N, 1); P = curva([(-W - 1, 0), (-W, 1.4), (-6, 2.2), (-3.2, 5.0), (0, 6.6), (3.2, 5.0), (6, 2.2), (W, 1.4), (W + 1, 0)], 4)[:, :2]; o.piu(lastra(P, 1.0, .2), T(0, 2 + H + 1.0, .3), N, 1, 40)
    for a in np.linspace(-1.1, 1.1, 7): o.piu(lastra(curva([(0, 0), (.42, 1.4), (0, 3.4), (-.42, 1.4)], 3)[:, :2], .5, .1), T(0, H + 3.8, .9) @ RZ(a), 0x6b4a1e, 2, 40)
    # inside: dark, a rail, two forgotten coats and a hat box; cobwebs in the corners
    o.piu(tubo([(-W, H - 2.4, -D / 2), (W, H - 2.4, -D / 2)], .28, 8), None, OTTONE, 2)
    for x, c, l in ((-7.4, 0x25303a, 19), (-5.6, 0x3a1a1e, 16), (7.2, 0x23281f, 20)):
        def f(u, v, x=x, l=l): a = u * 2 * PI; r = (.9 + 1.5 * min(1, v * 6) + .5 * v); return [x + math.cos(a) * r * .55 * (1 + .1 * math.sin(3 * a)), H - 3.2 - v * l, -D / 2 + math.sin(a) * r * 1.35 * (1 + .10 * math.sin(5 * a + v * 3))]
        o.piu(griglia(f, 16, 6), None, c, 0, 180)
    for e in (1, -1):
        for i in range(5): t = i / 4; o.piu(tubo([(e * (W - .6), 2 + H - .6 - t * 5.5, -.4), (e * (W - .6 - 5.5 * (1 - t)), 2 + H - .6, -.4)], .035, 3), None, 0xb8b8bc, 7)
    return o
def anta(): # one door; its hinge is the line x = 0, z = 0, it goes towards +x. (The other one: the same, turned round)
    o = Cosa(); N = 0x2b160d; o.piu(scatola(9.7, 29.6, .7, .12), T(4.95, 17.4, 0), N, 1)
    for e in (1, -1):
        for y, h in ((9.8, 11.), (24.0, 13.)): o.piu(scatola(6.6, h, .3, .12), T(4.95, y, e * .42), 0x3a2013, 1); o.piu(scatola(5.4, h - 1.6, .3, .2), T(4.95, y, e * .55), 0x24110a, 1)
        o.piu(sfera_(.55, 2), T(9.0, 16.6, e * .85), OTTONE, 2)
    return o
# ---------- all into one file ----------
TIPI = [('letto', letto, 0, .22), ('lembo', lembo, None, .45), ('pezzuola', pezzuola, None, .5), ('rinfresco1', rinfresco1, 0, .25), ('rinfresco2', rinfresco2, 0, .25), ('torta', torta, 0, .3), ('candela', candela, 0, .3), ('trono', trono, None, .12), ('armadio', armadio, 0, .05), ('anta', anta, None, .2)]
testa, corpi, ip, iv = {'perni': [[0, .125, .03], [-.078, .088, .01], [.078, .088, .01]], 'tipi': {}, 'misure': KK}, [], 0, 0
for nome, f, terra, base in TIPI:
    if SOLO and nome not in SOLO: continue
    o = Cosa(); o.con(f(), T(0, -.21, 0) @ S(1 / KK[nome])); P, N, C, F, I, ao = o.fatta(None if terra is None else -.21); ao = base + (1 - base) * np.clip(ao * 1.25, 0, 1) ** .85; assert np.abs(P).max() < K, (nome, np.abs(P).max(0)); testa['tipi'][nome] = [iv, len(P), ip, len(I) * 3]; iv += len(P); ip += len(I) * 3; corpi.append((P, N, C, F, I, ao)); print('%10s v %5d t %5d ao %.2f' % (nome, len(P), len(I), ao.mean()), 'da', (P.min(0) * KK[nome]).round(1), 'a', (P.max(0) * KK[nome]).round(1), flush=True)
testa['k'] = K; testa['nv'] = iv; testa['ni'] = ip; cat = lambda i: np.concatenate([q[i] for q in corpi]); gam = lambda c: np.clip(c, 0, 1) ** (1 / 2.2)
F = cat(3); P = np.zeros((iv, 4), '<i2'); P[:, :3] = np.round(cat(0) / K * 32767); P[:, 3] = F[:, 0] * 16 + F[:, 1]; N = np.zeros((iv, 4), 'i1'); n = cat(1); N[:, :3] = np.round(n / (np.linalg.norm(n, axis=1)[:, None] + 1e-12) * 127); C = np.zeros((iv, 4), 'u1'); C[:, :3] = np.round(gam(cat(2)) * 255); C[:, 3] = np.round(np.clip(cat(5), 0, 1) * 255)
h = json.dumps(testa, separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4); assert max(q[4].max() for q in corpi) < 65536; I = np.concatenate([q[4].reshape(-1) for q in corpi]).astype('<u2'); d = struct.pack('<I', len(h)) + h + P.tobytes() + N.tobytes() + C.tobytes() + I.tobytes(); open(OUT, 'wb').write(d); print(OUT, len(d) // 1024, 'KB', iv, 'v', ip // 3, 't')
