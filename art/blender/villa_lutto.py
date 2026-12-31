# python villa_lutto.py <out.bin>: the mourning in the villa ("Cena con delitto"): the Count's coffin on its catafalque (the velvet slope in front is a ramp for the karts) and its lid, the wreaths with their ribbons,
# the candles, the black cloths over the mirrors and across the hall, the throne at the head of the table, the skeleton in the wardrobe. Same kind of file as villa_cose.py: shapes made with Blender, shadows by rays, colours in the points.
# Then: python art/sacchi.py villa_lutto. Everything is written in metres of the game and made small at the end (the k of each thing is in KK: the game must use the same one).
import sys, os
QUI = os.path.dirname(os.path.abspath(__file__)); OUT_ = [a for a in sys.argv[1:] if not a.startswith('-')][0]; SOLO = [a[1:] for a in sys.argv[1:] if a.startswith('-')]
sys.argv = ['x', OUT_]; exec(open(os.path.join(QUI, 'villa_cose.py'), encoding='utf-8').read().split('# ---------- all into one file ----------')[0])
KK = dict(bara=60, coperchio=60, corona=40, nastro1=40, nastro2=40, nastro3=40, nastro4=40, cero=34, candela=14, drappo=135, festone=210, trono=86, scheletro=40, armadio=90, anta=90, corvo=14)
ARG, LUTTO, VIOLA_, SANGUE, AVO, FERRO_ = 0xc9ced8, 0x15131a, 0x2a1230, 0x8c0f1e, 0xeadfc4, 0x1d1c20
rn = np.random.default_rng(7)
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
HF = [(-2.75, 0.), (-4.35, 9.9), (-3.0, 17.4), (3.0, 17.4), (4.35, 9.9), (2.75, 0.)] # the coffin from above: narrow at the feet, wide at the shoulders
RIM, LR = 4.4, 11.
def bara():
    o = Cosa()
    # the box: polished wood, two mouldings, a hem of brass
    o.piu(fianchi(HF, [(-.45, .7), (.10, .75), (.10, 1.15), (-.10, 1.35), (-.16, 1.9), (-.16, 3.45), (-.05, 3.62), (.14, 3.80), (.14, 4.22), (.02, 4.38), (-.05, 4.4), (-.42, 4.4)]), None, 0x3a120c, 1, 30)
    o.piu(fianchi(HF, [(-.14, 1.40), (-.09, 1.46), (-.14, 1.52)]), None, ORO, 2); o.piu(fianchi(HF, [(-.03, 3.60), (.04, 3.66), (-.02, 3.72)]), None, ORO, 2)
    # inside: quilted satin, a mattress and a pillow
    I0 = scosta(HF, -.42); n = len(I0)
    for i in range(n):
        a, b = I0[i], I0[(i + 1) % n]; l = np.linalg.norm(b - a); t = (b - a) / l; m = np.array([-t[1], t[0]]); c = I0.mean(0); m = m if (c - a) @ m > 0 else -m; k = max(4, int(l / .55))
        def f(u, v, a=a, t=t, l=l, m=m): y = 4.36 - 3.1 * v; w = .30 * capiton(u * l, y, 1.75) * min(1, 6 * v + .25); q = a + t * u * l + m * (w - .02); return [q[0], y, q[1]]
        V, F = griglia(f, k, 9); e1, e2 = V[F[0][1]] - V[F[0][0]], V[F[0][2]] - V[F[0][0]]; nn = np.cross(e1, e2); F = F if nn[0] * m[0] + nn[2] * m[1] > 0 else F[:, ::-1]
        o.piu((V, F), None, 0, 0, 180, colore=lambda p, nr: srgb(SANGUE) * (.62 + .5 * abs(nr[1]) + .25 * max(0, nr[1])))
    x0, x1 = 3.9, 17.0
    def letto(u, v):
        z = .4 + v * 16.6; w = np.interp(z, [0, 9.9, 17.4], [2.75, 4.35, 3.0]) - .5; x = (u * 2 - 1) * w; return [x, 1.15 + .28 * capiton(x, z, 2.1), z]
    o.piu(griglia(letto, 12, 24, False), None, 0, 0, 180, colore=lambda p, nr: srgb(SANGUE) * (.75 + .3 * nr[1]))
    V, F = sfera_(1, 3); V = V.copy(); V = np.sign(V) * np.abs(V) ** .72; o.piu((V, F), T(0, 1.75, 15.4) @ S(2.0, .62, 1.05), AVO, 0, 80)
    # brass handles on the two sides, with their plates
    for e in (1, -1):
        for z in (3.0, 7.0, 12.6, 15.4):
            w = np.interp(z, [0, 9.9, 17.4], [2.75, 4.35, 3.0]) + .02; a = math.atan2(1.6 if z < 9.9 else -1.35, 9.9 if z < 9.9 else 7.5) * e; M = T(e * w, 2.7, z) @ RY(a if e > 0 else a)
            for q in (-.62, .62): o.piu(giro([(0, 0), (.24, .02), (.26, .10), (.12, .18), (.08, .34)], 14), M @ T(0, 0, q) @ RZ(-e * PI / 2), ORO, 2)
            o.piu(tubo(curva([(e * .30, 0, -.62), (e * .52, -.30, -.50), (e * .56, -.42, 0), (e * .52, -.30, .50), (e * .30, 0, .62)], 4), .085, 8), M, ORO, 2, 60)
    # the catafalque: a black cloth that falls in folds all round, with its silver fringe
    B = [(-4.3, -.2), (-5.25, 9.9), (-4.2, 18.6), (4.2, 18.6), (5.25, 9.9), (4.3, -.2)]; o.piu(fianchi(B, [(0, 1.02), (.08, 1.10), (.04, 1.16), (-1.3, 1.16)]), None, ARG, 2, 40)
    L = scosta(B, .05); per = [np.linalg.norm(L[(i + 1) % 6] - L[i]) for i in range(6)]
    for i in range(5):
        a, b = L[i], L[i + 1]; l = per[i]; t = (b - a) / l; m = np.array([-t[1], t[0]]); m = m if m @ (a - np.array([0, 9.])) > 0 else -m
        def f(u, v, a=a, t=t, l=l, m=m): s = u * l; q = a + t * s + m * (.05 + v * (.22 + .17 * math.sin(s * 3.1) + .07 * math.sin(s * 7.7 + 1))); return [q[0], 1.10 * (1 - v) + .02, q[1]]
        V, F = griglia(f, int(l * 3.4), 3); nn = np.cross(V[F[0][1]] - V[F[0][0]], V[F[0][2]] - V[F[0][0]]); F = F if nn[0] * m[0] + nn[2] * m[1] > 0 else F[:, ::-1]
        o.piu((V, F), None, 0, 0, 180, colore=lambda p, nr: srgb(ARG) * .8 if p[1] < .30 else srgb(0x1b1622))
    # the slope: purple velvet with silver hems, and on it a ladder of silver feathers that shows the way up
    Y = lambda z: RIM * (max(0, (z + LR) / LR)) ** 1.25
    def viola(u, v): z = -LR + v * LR; x = (u * 2 - 1) * 4.1; return [x, Y(z) + .03, z]
    o.piu(griglia(viola, 10, 20, False), None, 0, 0, 180, colore=lambda p, nr: srgb(ARG) * .95 if 3.45 < abs(p[0]) < 3.9 or abs(p[2] + LR) < .1 else srgb(0x3a1546))
    for e in (1, -1):
        o.piu(tubo([(e * 4.1, Y(z) + .06, z) for z in np.linspace(-LR, 0, 16)], .16, 8), None, ARG, 2, 60)
        def lato(u, v, e=e): z = -LR + u * LR; y = Y(z); return [e * (4.12 + v * (.12 + .16 * math.sin(z * 3.3) + .06 * math.sin(z * 8)) * min(1, y / 1.5)), y * (1 - v) + .01, z]
        o.piu(griglia(lato, 34, 4, e < 0), None, 0, 0, 180, colore=lambda p, nr: srgb(ARG) * .8 if p[1] < .28 else srgb(0x1b1622))
    for z in (-8.6, -6.2, -3.8, -1.4):
        for e in (1, -1): # a feather lying on the cloth, pointing up the slope
            P = [(e * .15, z), (e * .9, z - .95), (e * 2.0, z - 1.55), (e * 2.6, z - 1.5), (e * 2.0, z - .85), (e * 1.0, z - .1), (e * .15, z + .55)]; V = np.array([[x, Y(q) + .075, q] for x, q in P]); F = np.array([[0, i, i + 1] for i in range(1, len(P) - 1)]); F = F if np.cross(V[1] - V[0], V[2] - V[0])[1] > 0 else F[:, ::-1]; o.piu((V, F), None, ARG, 7, 60)
    return o
def coperchio(): # its hinge is the line x = 0, on the floor of the shape; it lies towards -x, shut
    o = Cosa(); c = (0, 8.7); n = 6
    o.piu(fianchi(HF, [(-.42, 0), (.20, 0), (.24, .12), (.20, .42), (.0, .60), (-.35, .68), (-1.15, 1.12), (-1.45, 1.22)]), None, 0x3a120c, 1, 30); P = scosta(HF, -1.45); V = np.vstack([np.c_[P[:, 0], np.full(n, 1.22), P[:, 1]], [[0, 1.30, 8.7]]]); F = np.array([[i, (i + 1) % n, n] for i in range(n)]); F = F if np.cross(V[F[0][1]] - V[F[0][0]], V[F[0][2]] - V[F[0][0]])[1] > 0 else F[:, ::-1]; o.piu((V, F), None, 0x43160e, 1, 30)
    o.piu(fianchi(HF, [(.02, .56), (.09, .64), (-.02, .70)]), None, ORO, 2)
    # a big golden feather on the top, and four studs
    def penna(u, v): s = (u * 2 - 1); z = 3.0 + v * 10.6; w = 1.15 * math.sin(PI * min(1, (v + .02) ** .7)) ** .8; return [s * w * (1 - .1 * v), 1.33 + .14 * (1 - abs(s)) + .05 * math.cos(s * 3 + v * 46), z + 1.2 * abs(s)]
    o.piu(griglia(penna, 6, 26, False), None, ORO, 2, 40); o.piu(tubo([(0, 1.42, 1.9), (0, 1.52, 7), (0, 1.40, 13.4)], .10, 6), None, ORO, 2)
    for x, z in ((-1.9, 1.3), (1.9, 1.3), (-2.9, 9.8), (2.9, 9.8), (-2.0, 16.0), (2.0, 16.0)): o.piu(sfera_(.26, 2), T(x, .98, z) @ S(1, .8, 1), ORO, 2)
    def sotto(u, v): z = .5 + v * 16.4; w = np.interp(z, [0, 9.9, 17.4], [2.75, 4.35, 3.0]) - .46; x = (u * 2 - 1) * w; return [x, .10 - .42 * capiton(x, z, 1.9) * min(1, 9 * (1 - abs(u * 2 - 1)) + .1), z]
    o.piu(griglia(sotto, 18, 34), None, 0, 0, 180, colore=lambda p, nr: srgb(SANGUE) * (.62 + .55 * abs(nr[1])))
    q = Cosa(); q.con(o, T(-4.55, 0, 0)); return q
def foglia(l, w, M, col, o, piega=.35): V = np.array([[0, 0, 0], [w, w * piega, l * .42], [0, 0, l * .5], [-w, w * piega, l * .42], [0, -.05 * l, l]]); F = np.array([[0, 2, 1], [0, 3, 2], [2, 4, 1], [2, 3, 4]]); o.piu((V, F), M, col, 7, 60)
def rosa(r, M, col, o):
    for j, (k, h, n) in enumerate(((.42, .75, 5), (.75, .60, 6), (1., .38, 7))):
        for i in range(n):
            a = i * 2 * PI / n + j * .7; V = np.array([[-.36, 0, .12], [.36, 0, .12], [.44, h * .7, k * .85], [0, h, k * 1.02], [-.44, h * .7, k * .85]]) * r; F = np.array([[0, 1, 2], [0, 2, 3], [0, 3, 4]]); o.piu((V, F), M @ RY(a), 0, 7, 180, colore=lambda p, nr, j=j: srgb(col) * (.55 + .26 * j + .25 * p[1] / r))
def corona(): # a wreath of laurel and roses on its easel; it looks towards +z
    o = Cosa(); C, R0 = 7.6, 2.75; M0 = T(0, C, 0) @ RX(-.16)
    o.piu(tubo([(math.cos(a) * R0, math.sin(a) * R0, 0) for a in np.linspace(0, 2 * PI, 30)], .62, 8, False), M0, 0x14301a, 7)
    for i in range(170):
        a = i * 2.39996; b = rn.uniform(-1.5, 2.2); q = np.array([math.cos(a) * (R0 + .55 * math.cos(b)), math.sin(a) * (R0 + .55 * math.cos(b)), .55 * math.sin(b)]); M = M0 @ T(*q) @ RZ(a - PI / 2 + (.75 if i % 2 else -.55)) @ RX(-PI / 2 + rn.uniform(-.5, .25)) @ RY(rn.uniform(-.5, .5)); foglia(rn.uniform(1.1, 1.6), .34, M, [0x1f4a28, 0x2c5e30, 0x173a22, 0x3a6a34][i % 4], o)
    for i in range(15):
        a = 1.05 + i * (2 * PI - .9) / 15 * .98 + rn.uniform(-.05, .05); q = (math.cos(a) * (R0 + .08), math.sin(a) * (R0 + .08), .62); rosa(rn.uniform(.62, .82), M0 @ T(*q) @ RX(PI / 2 - .1) @ RY(i), [0xf1ead8, 0x7a1030, 0x4a1a58][i % 3], o)
    for e in (1, -1): o.piu(tubo([(e * 2.2, 0, .9), (e * .35, C + 2.6, -.9)], .13, 6), None, 0x23130c, 1)
    o.piu(tubo([(0, 0, -3.6), (0, C + 2.4, -.95)], .12, 6), None, 0x23130c, 1); o.piu(tubo([(-1.9, 3.3, .42), (1.9, 3.3, .42)], .12, 6), None, 0x23130c, 1)
    # the bow
    for e in (1, -1):
        def ansa(u, v, e=e): a = v * 2 * PI; r = 1.15 * math.sin(a / 2) ** .8; return [e * (.1 + 1.75 * (.5 - .5 * math.cos(a))), C + R0 + .1 + r * .62 * math.sin(a) + .10 * math.sin(u * 9), .95 + (u - .5) * .9 + .25 * math.sin(a / 2)]
        o.piu(griglia(ansa, 3, 14), None, 0x17131d, 1, 180)
        def coda(u, v, e=e): return [e * (.25 + v * 1.3) + (u - .5) * .95, C + R0 - v * 2.7 - .25 * abs(u - .5) * (v > .99), 1.05 + .16 * math.sin(v * 7 + e)]
        o.piu(griglia(coda, 2, 8, e > 0), None, 0x17131d, 1, 180)
    o.piu(sfera_(.42, 2), T(0, C + R0 + .1, 1.25) @ S(1.1, .9, .7), 0x211b29, 1); return o
def nastro(t): # the ribbon across a wreath, with what somebody wants to say
    def f():
        o = Cosa(); W, H = 4.6, .82; z = lambda x: 1.95 + .55 * (1 - (x / W) ** 2); yy = lambda x: 5.35 + .10 * math.sin(x * 1.3) + .06 * x
        for d, s in ((0, True), (-.05, False)): o.piu(griglia(lambda u, v: [(u * 2 - 1) * W, yy((u * 2 - 1) * W) + (v - .5) * 2 * H, z((u * 2 - 1) * W) + d + .06 * math.sin(v * 3.1)], 24, 2, s), None, 0x120f18, 1, 180)
        for q in (-.86, .86): o.piu(griglia(lambda u, v: [(u * 2 - 1) * W, yy((u * 2 - 1) * W) + q * H + (v - .5) * .09, z((u * 2 - 1) * W) + .13], 24, 1), None, ORO, 2, 180)
        for e in (1, -1): o.piu(griglia(lambda u, v: [e * (W + v * .25) + (u - .5) * .1, yy(e * W) + (u - .5) * 1.7 - v * 1.9, z(W) - .15 - .5 * v], 2, 4, e > 0), None, 0x120f18, 1, 180)
        V, F = testo(t, .92, .02); V = np.array(V); w = np.ptp(V[:, 0]); k = min(1., (2 * W - .55) / w); V[:, 0] *= k; V[:, 1] *= min(1., k * 1.22); V[:, 1] += [yy(x) for x in V[:, 0]]; V[:, 2] += [z(x) + .26 for x in V[:, 0]]; o.piu((V, F), None, 0xf2cf6a, 7, 38); return o
    return f
def cero(): # a tall candle of a funeral on its stand
    o = Cosa(); o.piu(giro([(0, 0), (1.35, 0), (1.42, .14), (1.25, .30), (.55, .52), (.30, .90), (.24, 1.6), (.42, 1.85), (.24, 2.1), (.20, 4.6), (.40, 4.9), (.22, 5.15), (.26, 5.6), (.95, 5.95), (1.02, 6.12), (.90, 6.18), (0, 6.15)], 22), None, FERRO_, 2, 45)
    for y, r in ((1.85, .43), (4.9, .41), (6.10, 1.03)): o.piu(giro([(r - .03, y - .05), (r + .05, y), (r - .03, y + .05)], 22), None, ARG, 2)
    def cera(P, k=.42):
        V, F = giro([(k, 6.1), (k, 7.2), (k, 8.6), (k, 9.9), (k + .05, 10.15), (k - .02, 10.32), (k * .62, 10.22), (0, 10.12)], 16); o.piu((V, F), None, AVO, 7, 45)
    cera(None)
    for a, h, r in ((.3, 1.5, .13), (1.7, 2.4, .11), (2.9, 1.1, .14), (4.1, 1.9, .12), (5.2, .9, .13)): o.piu(tubo(curva([(math.sin(a) * .42, 10.2, math.cos(a) * .42), (math.sin(a) * .47, 10.0 - h * .5, math.cos(a) * .47), (math.sin(a) * .46, 10.1 - h, math.cos(a) * .46)], 3), [.08, .10, .10, .11, .12, .13, r + .05], 6), None, 0xf3ead2, 7, 60)
    o.piu(tubo([(0, 10.1, 0), (.02, 10.45, .02)], .045, 4), None, 0x0a0808, 7); return o
def candela(): # a stub of a candle on the floor, in its own puddle
    o = Cosa(); o.piu(giro([(1.0, 0), (.95, .10), (.62, .16), (.40, .30), (.37, 1.2), (.38, 2.35), (.42, 2.5), (.34, 2.58), (.22, 2.46), (0, 2.42)], 14), None, AVO, 7, 45)
    for a, h in ((.5, 1.4), (2.4, .9), (4.3, 1.8)): o.piu(tubo([(math.sin(a) * .37, 2.45, math.cos(a) * .37), (math.sin(a) * .42, 2.4 - h * .6, math.cos(a) * .42), (math.sin(a) * .42, 2.4 - h, math.cos(a) * .42)], [.08, .09, .13], 5), None, 0xf3ead2, 7, 60)
    o.piu(tubo([(0, 2.4, 0), (.02, 2.72, .02)], .04, 4), None, 0x0a0808, 7); return o
def drappo(): # the cloth over a mirror: hung at three points, long folds, its hem on the floor. It looks towards +z, its foot at y = 0; the mirror is 27 wide, from -16 to 69.5
    o = Cosa(); W, A, B = 15.2, 72., .0
    def f(u, v):
        x = (u * 2 - 1); q = abs(((u * 2) % 1) - .5) * 2; pi = v ** .55; X = x * W * (1 + .02 * math.sin(v * 5)); y = A - (A - B) * v - 6.0 * (1 - q ** 1.6) * (1 - v) ** 3 ; z = 13.4 + pi * (.9 * math.sin(X * 1.25 + 1.2 * math.sin(v * 2.4)) + .45 * math.sin(X * 2.9 + v * 2)) + 1.6 * v ** 6 + .5 * (1 - x * x); return [X, max(.05, y), z]
    o.piu(griglia(f, 46, 9), None, 0, 0, 180, colore=lambda p, nr: srgb(0x17141c) * (.7 + .5 * max(0, nr[2])))
    for x in (-1, 0, 1): o.piu(sfera_(1.0, 2), T(x * W * .98, A + .3, 13.8), ARG, 2)
    return o
def festone(): # black crape across the whole hall, from wall to wall, with silver tassels; the middle comes down
    o = Cosa(); W = 62.
    for k, (xa, xb) in enumerate(((-W, -22), (-22, 22), (22, W))):
        def f(u, v, xa=xa, xb=xb, k=k):
            t = u * 2 - 1; x = xa + (xb - xa) * u; giu = (11.5 if k == 1 else 10.) * (1 - t * t); y = 0 - giu * (.42 + .58 * v) - v * (5.6 if k == 1 else 4.8) * (1 - .55 * abs(t) ** 3); z = 1.5 * math.sin(v * 9.5 + .4 * t) * (.35 + .65 * (1 - t * t)) + .8 * math.sin(u * 12 + v * 3); return [x, y, z]
        o.piu(griglia(f, 26, 11), None, 0, 0, 180, colore=lambda p, nr: srgb(0x17131d) * (.7 + .5 * abs(nr[2]))); o.piu(griglia(f, 26, 11, False), None, 0, 0, 180, colore=lambda p, nr: srgb(0x120f17))
        o.piu(tubo([np.array(f(u, 1.)) + [0, -.15, 0] for u in np.linspace(0, 1, 24)], .42, 6), None, ARG, 0, 180)
    for x in (-22, 22, -W, W):
        def coda(u, v, x=x): a = (u - .5) * PI * 1.5; r = 2.2 + 1.9 * v; return [x + math.sin(a) * r * (.8 + .2 * math.sin(a * 6)), 1.0 - 17. * v - 3.0 * v * math.cos(a * 2), math.cos(a) * r * .55 * (1 + .25 * math.sin(a * 9))]
        o.piu(griglia(coda, 18, 5), None, 0, 0, 180, colore=lambda p, nr: srgb(0x17131d) * (.65 + .5 * max(0, nr[2]))); o.piu(sfera_(2.3, 2), T(x, .6, .9) @ S(1, .85, .7), ARG, 2)
        o.piu(giro([(.35, 0), (.85, -.9), (.75, -1.5), (1.05, -2.0), (1.15, -5.4), (0, -5.4)], 12), T(x, -.6, 2.4), ARG, 0)
    return o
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
OSSO, OSSO2 = 0xe9e0c8, 0xcfc3a4
def scheletro(): # a cockatiel, or what is left of it: beak, crest and all. Parts as the guests: 1 the head, 2 the right wing (-x), 3 the left one. In units, as the guests
    o = Cosa(); b = lambda P, r, p=0, c=OSSO, n=6: o.piu(tubo(P, r, n), None, c, 7, 60, p); TE, AD, AS = np.array([0, .125, .03]), np.array([-.078, .088, .01]), np.array([.078, .088, .01])
    # spine, ribs, the keel of the breast bone
    sp = curva([(0, .115, .004), (0, .080, -.026), (0, .030, -.040), (0, -.030, -.036), (0, -.075, -.040)], 5)
    for i in range(0, len(sp) - 1): o.piu(sfera_(.0082, 1), T(*sp[i]) @ S(1, .75, 1), OSSO, 7, 60); o.piu(tubo([sp[i], sp[i] + [0, .002, -.017]], [.0035, .0012], 4), None, OSSO2, 7)
    for i in range(6):
        y = .066 - i * .0215; r = [.044, .056, .062, .062, .056, .046][i]
        for e in (1, -1): b(curva([(0, y + .006, -.036), (e * r * .75, y + .004, -.030), (e * r, y - .008, .006), (e * r * .72, y - .018, .042), (e * .006, y - .020, .058)], 4), .0036)
    o.piu(lastra(curva([(.050, .058), (.075, .030), (.082, -.010), (.066, -.052), (.050, -.060), (.052, 0)], 4), .003, .0015), RY(-PI / 2), OSSO, 7, 40)
    for e in (1, -1): b(curva([(e * .072, .092, .008), (e * .040, .086, .040), (0, .066, .058)], 4), .0042); b([(e * .070, .090, .006), (e * .030, .084, -.030)], .0040)
    # hips, legs, feet with two toes in front and two behind
    o.piu(sfera_(.030, 2), T(0, -.076, -.030) @ S(1.15, .62, 1.0), OSSO, 7, 50)
    for e in (1, -1):
        b([(e * .026, -.080, -.020), (e * .044, -.115, .016)], [.0062, .0054]); o.piu(sfera_(.0085, 1), T(e * .044, -.115, .016), OSSO, 7); b([(e * .044, -.115, .016), (e * .036, -.168, -.010)], [.0056, .0044]); o.piu(sfera_(.0070, 1), T(e * .036, -.168, -.010), OSSO, 7); b([(e * .036, -.168, -.010), (e * .036, -.196, .004)], .0046)
        for a, l in ((.30, .046), (-.26, .044), (PI - .45, .030), (PI + .5, .030)): P = curva([(0, .002, 0), (0, .006, l * .45), (0, -.006, l)], 3); o.piu(tubo(P, np.linspace(.0044, .0020, len(P)), 5), T(e * .036, -.198, .004) @ RY(a), OSSO, 7, 60)
    # what is left of the tail: a few long feathers, all ragged
    for i, a in enumerate((-.16, -.05, .07, .17)): M = T(0, -.082, -.046) @ RX(-.36 - .03 * i) @ RY(PI + a); V, F = griglia(lambda u, v: [(u - .5) * .022 * (1 - .55 * v) + .003 * math.sin(v * 30 + i), .001, v * (.20 + .02 * i) * (1 - .10 * ((u * 7 + i) % 1))], 3, 8); o.piu((V, F), M, [0x5d5a63, 0x77737c, 0x4d4a54, 0x6b6770][i], 7, 60)
    # the head: skull, hooked beak, two holes; the crest has stayed, and it is still proud
    o.piu(sfera_(.044, 3), T(0, .172, .020) @ S(.98, .95, 1.02), OSSO, 7, 60, 1); o.piu(sfera_(.020, 2), T(0, .150, .012) @ S(1.3, 1, 1.2), OSSO2, 7, 60, 1)
    for e in (1, -1):
        o.piu(sfera_(.0150, 2), T(e * .0245, .176, .0520) @ RY(e * .52) @ S(1, 1.08, .45), 0x070508, 7, 60, 1); o.piu(tubo([(math.cos(a) * .0165, math.sin(a) * .0175, 0) for a in np.linspace(0, 2 * PI, 15)], .0026, 5, False), T(e * .0250, .176, .0535) @ RY(e * .52), OSSO, 7, 60, 1); o.piu(sfera_(.0024, 1), T(e * .0068, .159, .0668) @ S(1, 1.4, .6), 0x0a070a, 7, 60, 1)
    bk = curva([(0, .160, .054), (0, .156, .074), (0, .142, .083), (0, .124, .076)], 4); o.piu(tubo(bk, np.linspace(.0170, .0016, len(bk)), 10), S(1, 1, 1), 0xb9ad93, 7, 60, 1); b(curva([(0, .132, .040), (0, .124, .058), (0, .127, .070)], 4), np.linspace(.0110, .0030, 9), 1, 0xa89c82, 8)
    for i in range(6): a = -.42 + i * .22; l = .085 - .006 * abs(i - 2); P = curva([(0, .208 - .003 * i, .034 - i * .011), (0, .206 + l * .55, .026 - i * .015), (0, .196 + l * .95, -.010 - i * .022)], 4); o.piu(tubo(P, np.r_[np.linspace(.0030, .0075, 5), np.linspace(.0070, .0010, len(P) - 5)], 5), S(.7, 1, 1), [0xe8c95a, 0xd9b545, 0xb8953a][i % 3], 4, 60, 1)
    b(curva([(0, .150, .008), (0, .132, .006), (0, .116, .004)], 3), .0072, 1)
    # the wings: arm, forearm, hand, and three long fingers that were feathers
    for e, p, A in ((-1, 2, AD), (1, 3, AS)):
        g, m = A + [e * .030, -.052, -.004], A + [e * .012, -.108, .014]; o.piu(sfera_(.0085, 1), T(*A), OSSO, 7, 60, p); b([A, g], [.0062, .0052], p); o.piu(sfera_(.0074, 1), T(*g), OSSO, 7, 60, p); b([g + [0, 0, .004], m], .0038, p); b([g + [0, 0, -.006], m + [0, 0, -.004]], .0032, p); o.piu(sfera_(.0062, 1), T(*m), OSSO, 7, 60, p)
        for j, (dx, dz, l) in enumerate(((.016, -.010, .060), (.004, .004, .070), (-.010, .016, .056))): q = m + np.array([e * dx, -l, dz]); w = (m + q) / 2 + [e * .007, 0, .006]; b(curva([m, w, q], 3), np.linspace(.0042, .0014, 7), p)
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
def corvo(): # a raven, perched. Parts: 1 the head, 2 and 3 the wings (shut). In metres of its own (k 14)
    o = Cosa(); C1, C2 = 0x0d0e14, 0x171923
    V, F = sfera_(1, 3); V = V.copy(); V[:, 1] *= 1 - .18 * V[:, 2]; o.piu((V, F), T(0, 1.75, 0) @ RX(-.62) @ S(.78, .80, 1.45), C1, 4, 80)
    o.piu(sfera_(.62, 2), T(0, 2.95, .72) @ S(.95, 1, 1.05), C1, 4, 80, 1); o.piu(tubo(curva([(0, 3.0, 1.10), (0, 2.99, 1.65), (0, 2.80, 2.05)], 4), np.linspace(.27, .03, 9), 8), S(.8, 1, 1), 0x1b1b20, 1, 60, 1)
    for e in (1, -1): o.piu(sfera_(.095, 1), T(e * .43, 3.10, 1.12), 0xd8a12a, 1, 60, 1); o.piu(tubo([(e * .3, .95, -.1), (e * .3, .06, .0)], .07, 5), None, 0x24201c, 7); [o.piu(tubo([(0, .08, 0), (0, .05, l)], .055, 4), T(e * .3, 0, 0) @ RY(a), 0x24201c, 7) for a, l in ((0, .55), (.5, .5), (-.5, .5), (PI, .4))]
    for e, p in ((-1, 2), (1, 3)): V, F = griglia(lambda u, v: [e * (.62 + .26 * math.sin(PI * u)), 2.45 - 1.35 * v - .50 * u, .75 - 2.5 * v - (.4 * u) * v], 6, 8, e < 0); o.piu((V, F), None, C2, 4, 80, p); V, F = griglia(lambda u, v: [e * (.60 + .20 * math.sin(PI * u)), 2.45 - 1.35 * v - .50 * u, .75 - 2.5 * v - (.4 * u) * v], 6, 8, e > 0); o.piu((V, F), None, C2, 4, 80, p)
    for i in range(5): a = (i - 2) * .10; o.piu(scatola(.30, .05, 1.9, .02), T(0, 1.05, -1.25) @ RX(.50) @ RY(a) @ T(0, .02 * i, -.8), C2, 4)
    return o
# ---------- all into one file ----------
TIPI = [('bara', bara, 0, .10), ('coperchio', coperchio, None, .15), ('corona', corona, 0, .1), ('nastro1', nastro('NON SONO STATO IO'), None, .5), ('nastro2', nastro('CON AFFETTO, IL COLPEVOLE'), None, .5), ('nastro3', nastro('RIPOSA IN PACE (SPERIAMO)'), None, .5), ('nastro4', nastro('CI MANCHERAI. UN PO\''), None, .5),
        ('cero', cero, 0, .2), ('candela', candela, 0, .3), ('drappo', drappo, None, .35), ('festone', festone, None, .35), ('trono', trono, None, .12), ('scheletro', scheletro, None, .18), ('armadio', armadio, 0, .05), ('anta', anta, None, .2), ('corvo', corvo, 0, .3)]
testa, corpi, ip, iv = {'perni': [[0, .125, .03], [-.078, .088, .01], [.078, .088, .01]], 'tipi': {}, 'misure': KK}, [], 0, 0
for nome, f, terra, base in TIPI:
    if SOLO and nome not in SOLO: continue
    o = Cosa(); o.con(f(), np.eye(4) if nome == 'scheletro' else T(0, -.21, 0) @ S(1 / KK[nome])); P, N, C, F, I, ao = o.fatta(None if terra is None else -.21); ao = base + (1 - base) * np.clip(ao * 1.25, 0, 1) ** .85; assert np.abs(P).max() < K, (nome, np.abs(P).max(0)); testa['tipi'][nome] = [iv, len(P), ip, len(I) * 3]; iv += len(P); ip += len(I) * 3; corpi.append((P, N, C, F, I, ao)); print('%10s v %5d t %5d ao %.2f' % (nome, len(P), len(I), ao.mean()), 'da', (P.min(0) * KK[nome]).round(1), 'a', (P.max(0) * KK[nome]).round(1), flush=True)
testa['k'] = K; testa['nv'] = iv; testa['ni'] = ip; cat = lambda i: np.concatenate([q[i] for q in corpi]); gam = lambda c: np.clip(c, 0, 1) ** (1 / 2.2)
F = cat(3); P = np.zeros((iv, 4), '<i2'); P[:, :3] = np.round(cat(0) / K * 32767); P[:, 3] = F[:, 0] * 16 + F[:, 1]; N = np.zeros((iv, 4), 'i1'); n = cat(1); N[:, :3] = np.round(n / (np.linalg.norm(n, axis=1)[:, None] + 1e-12) * 127); C = np.zeros((iv, 4), 'u1'); C[:, :3] = np.round(gam(cat(2)) * 255); C[:, 3] = np.round(np.clip(cat(5), 0, 1) * 255)
h = json.dumps(testa, separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4); assert max(q[4].max() for q in corpi) < 65536; I = np.concatenate([q[4].reshape(-1) for q in corpi]).astype('<u2'); d = struct.pack('<I', len(h)) + h + P.tobytes() + N.tobytes() + C.tobytes() + I.tobytes(); open(OUT, 'wb').write(d); print(OUT, len(d) // 1024, 'KB', iv, 'v', ip // 3, 't')
