# The attic: old beams, the moon through the skylights, furniture asleep under white sheets that look like ghosts, trunks, a gramophone, a rocking horse, a great round window; at its end two doors open on the void of the hall.
from mobili import *
from s_cantina import ragnatela, MATT, PIE
from s_biblioteca import pila, S_
X0, X1, Z0, Z1, Y, GR, CO = -44, 402, 16, 178, 186, 222, 258; LE = (.46, .36, .28); BIANCO = (.86, .86, .88)
def telo(w=12, d=11, h=14, seme=1, punta=0.0, strascico=1.5): # a sheet thrown over something: flat on top, folds that open towards the floor
    g = np.random.default_rng(seme); n = 44; f = g.uniform(0, 6.28, 5); A = np.linspace(0, 2 * PI, n + 1); P = []
    for t in (0, .35, .75, .95, 1.0, 1.1, 1.3, 1.6, 1.85, 2.0): # up to 1: the top, from the middle to the edge; then down to the floor
        r = []
        for a in A:
            k = (abs(math.cos(a)) ** 4 + abs(math.sin(a)) ** 4) ** -.25; o = min(1.0, t); q = max(0.0, t - 1.0); pie = q ** .8 * (1.0 * math.sin(7 * a + f[0]) + .6 * math.sin(12 * a + f[1]) + .4 * math.sin(19 * a + f[2])); y = h * (1 - q) + (punta * h * .22 * (1 - o) ** 1.5 if punta else 0) + .22 * math.sin(3 * a + f[3]) * o
            r.append((math.sin(a) * (w / 2 * k * o * .92 + q * strascico + pie * .55), max(.05, y), math.cos(a) * (d / 2 * k * o * .92 + q * strascico + pie * .55)))
        P.append(r)
    return V_(pelle(np.array(P)[:, ::-1], 'lino', BIANCO))
def baule(c=(.30, .19, .12)): # a round-topped trunk with straps
    R = cubo(15, 7, 9, 'legno', c, 'XxZz', .2); t = np.linspace(0, PI, 11); R += pelle([[(x, 7 + math.sin(a) * 3.2, 4.5 * math.cos(a)) for a in t] for x in (-7.5, 7.5)], 'legno', c)
    for sd in (1, -1): R += pelle([[(sd * 7.5, 7 + math.sin(a) * 3.2, 4.5 * math.cos(a)) for a in t[::sd]], [(sd * 7.5, 7, 0)] * 11], 'legno', c)
    for x in (-6.9, -2.6, 2.6, 6.9): R += pelle([[(x + e, 7 + math.sin(a) * 3.35, 4.65 * math.cos(a)) for a in t] for e in (-.5, .5)], 'metallo', (.34, .30, .22)) + piano((x - .5, 0, 4.62), (1, 0, 0), (0, 7, 0), 'metallo', (.34, .30, .22))
    return V_(R + cubo(2, 2, .5, 'metallo', OTTONE, 'XxYyZ', .1).t(T(0, 5.4, 4.7)) + Pz(q for sd in (1, -1) for q in tubo([(sd * 7.6, 5, -1.6), (sd * 8.6, 4, -1), (sd * 8.6, 4, 1), (sd * 7.6, 5, 1.6)], .24, 6, 'metallo', OTTONE)))
def grammofono(): # its horn towards +z
    R = cubo(8, 4.6, 8, 'legno', (.52, .33, .20), 'XxYZz', .3) + disco(3.4, 24, 'opaco', (.03, .03, .035), 4.95) + disco(1.0, 14, 'opaco', (.60, .16, .10), 5.0) + cerchio(3.4, .14, 24, 'metallo', OTTONE, 5).t(T(0, 4.85, 0) @ RX(PI / 2)); R += tubo([(3.6, 5, -2.6), (3.6, 7.2, -2.8), (1.6, 8.4, -2.4), (0, 9.6, -2.6), (0, 11.4, -1.6)], .5, 8, 'metallo', OTTONE)
    pr = [(.6, 0), (.9, 2.4), (1.7, 5.2), (3.4, 7.8), (6.2, 9.6), (6.6, 9.7)]; M = T(0, 11.2, -1.6) @ RX(1.12); q = tornio(pr, 28, 'metallo', OTTONE, 180); z = tornio([(r * .96, y) for r, y in pr], 28, 'metallo', (1.0, .72, .36), 180); [setattr(p, 'f', p.f[:, ::-1]) for p in z]; return V_(R + (q + z).t(M) + tubo([(4.0, 2.6, 0), (6.0, 2.6, 0), (6.0, 1.2, 0), (7.2, 1.2, 0)], .22, 6, 'metallo', OTTONE))
def cavallo(): # a rocking horse
    c, s = (.72, .60, .46), (.32, .10, .08); R = sfera(3.0, 16, 10, 'liscio', c, 1).t(T(0, 10, 0) @ S(.92, 1, 1.9)); R += tubo([(0, 11, 4), (0, 14, 6.4), (0, 16.6, 7.0)], [2.2, 1.7, 1.35], 12, 'liscio', c) + sfera(1.7, 12, 8, 'liscio', c).t(T(0, 17, 8.4) @ RX(.5) @ S(.85, .95, 1.7)) + Pz(q for sd in (1, -1) for q in tornio([(.5, 0), (.4, .8), (.02, 1.5)], 7, 'liscio', c).t(T(sd * .9, 18.2, 6.9)))
    for sx in (1, -1):
        for z, d in ((4.2, 2.2), (-4.2, -2.2)): R += tubo([(sx * 1.4, 9, z), (sx * 1.9, 5.4, z + d * .7), (sx * 2.2, 2.4, z + d)], [1.1, .7, .55], 8, 'liscio', c) + cubo(1.2, .9, 1.5, 'liscio', (.10, .08, .07), 'XxYyZz', .15).t(T(sx * 2.2, 1.6, z + d))
        t = np.linspace(-1.05, 1.05, 14); R += tubo([(sx * 2.4, 14.6 - 13.2 * math.cos(a * .62), 13.2 * math.sin(a * .62) * 1.25) for a in t], .55, 7, 'legno', s)
    for z in (-7, 0, 7): R += tubo([(-2.4, 1.5 + abs(z) * .05, z), (2.4, 1.5 + abs(z) * .05, z)], .4, 6, 'legno', s)
    R += cubo(4.4, 1.0, 4.4, 'velluto', s, 'XxYZz', .4).t(T(0, 12.5, -.2)) + tubo([(0, 12, -5.2), (0, 11, -7.2), (0, 7.6, -8)], [.6, .9, .3], 8, 'opaco', (.20, .13, .09)) + Pz(q for i in range(7) for q in sfera(.85, 7, 5, 'opaco', (.20, .13, .09)).t(T(0, 17.6 - i * .95, 5.7 - i * .42))); return V_(R)
def manichino(): return V_(tornio([(4.6, 0), (4.8, .5), (1.0, 1.4), (.6, 3), (.6, 9), (2.6, 9.6), (3.4, 12), (2.3, 16), (3.3, 20), (3.0, 22.4), (1.1, 23.8), (1.0, 25), (.02, 25.6)], 20, 'lino', (.72, .62, .50), 60).t(S(1, 1, .72)))
def specchio(w=11, h=24): # a tall mirror on its feet, leaning back a little
    n = 34; A = np.linspace(0, 2 * PI, n + 1); e = lambda k, z: [(math.sin(a) * w / 2 * k, h / 2 + math.cos(a) * h / 2 * (k if k <= 1 else 1 + (k - 1) * w / h), z) for a in A]
    R = pelle([e(.001, .1), e(1, .1)], 'metallo', (.86, .90, .92)) + pelle([e(1, .1), e(1.03, .9), e(1.12, 1.2), e(1.22, .7), e(1.24, -.4)], 'metallo', ORO); R = R.t(T(0, 4.4, 0) @ RX(-.10)); return V_(R + Pz(q for sd in (1, -1) for q in tubo([(sd * 7.4, 0, 5), (sd * 7.4, 1.4, 0), (sd * 7.4, 17, -.6)], .5, 8, 'legno', LE) + tubo([(sd * 7.4, 1.4, 0), (sd * 7.4, 0, -5.6)], .5, 8, 'legno', LE)))
def gabbia(r=6, h=16, c=ORO, n=18): # a birdcage
    R = tornio([(r * 1.06, 0), (r * 1.08, .9), (r, 1.2), (.02, 1.2)], 26, 'metallo', c, 40) + cerchio(r, .22, 26, 'metallo', c, 5).t(T(0, h * .5, 0) @ RX(PI / 2)) + cerchio(1.0, .24, 14, 'metallo', c, 5).t(T(0, h + 1.6, 0))
    for i in range(n): a = 2 * PI * i / n; R += tubo([(math.sin(a) * r * k, y, math.cos(a) * r * k) for k, y in ((1, 1), (1, h * .62), (.92, h * .76), (.70, h * .88), (.38, h * .965), (.04, h))], .13, 4, 'metallo', c, False)
    return V_(R + tubo([(-r * .6, h * .42, 0), (r * .6, h * .42, 0)], .3, 6, 'legno_c', (.8, .64, .44)))
def cappelliere(seme=1): # hat boxes, one on the other
    g = np.random.default_rng(seme); R = Pz(); y = 0
    for r, h, c in ((5.0, 4.2, (.36, .12, .16)), (4.2, 3.6, (.70, .62, .46)), (3.3, 3.0, (.14, .24, .26))): M = T(g.uniform(-.5, .5), y, g.uniform(-.5, .5)); R += (tornio([(r, 0), (r, h - 1)], 22, 'liscio', c, 40) + tornio([(r * 1.04, h - 1.4), (r * 1.04, h), (.02, h)], 22, 'liscio', tuple(min(1, q * 1.25) for q in c), 40) + cubo(r * 2.1, .06, .7, 'opaco', (.80, .72, .54), 'YZz').t(T(0, h, 0))).t(M); y += h
    return V_(R)
def telescopio(): R = Pz(q for a in (0, 2.1, 4.2) for q in tubo([(0, 17, 0), (math.sin(a) * 6, 0, math.cos(a) * 6)], .45, 7, 'legno', (.50, .34, .22))); return V_(R + (tornio([(1.1, -8), (1.3, -7.6), (1.3, -4), (1.6, -3.6), (1.6, 3), (2.0, 3.4), (2.0, 11), (2.3, 11.2), (2.3, 12), (1.9, 12), (.02, 11.6)], 18, 'metallo', OTTONE, 40)).t(T(0, 18, 0) @ RX(PI / 2 - .5)))
def filo_panni(L=34, n=3, seme=2): # a line with sheets on it, along x, at height 21
    g = np.random.default_rng(seme); R = tubo([(-L / 2, 21, 0), (0, 20.4, 0), (L / 2, 21, 0)], .12, 4, 'opaco', (.70, .64, .50), False); w = L / n
    for i in range(n):
        x0 = -L / 2 + w * (i + .08); N = 16; M = 8; f = g.uniform(0, 6, 2); hh = g.uniform(14, 17)
        for sd in (1, -1): P = np.array([[(x0 + w * .84 * u / N, 20.7 - hh * v / M * (1 if sd > 0 else .72), sd * (.14 + .5 * v / M) + (v / M) * (.9 * math.sin(u * .9 + f[0]) + .5 * math.sin(u * 1.7 + f[1]))) for u in range(N + 1)] for v in range(M + 1)]); R += pelle(P[::-1] if sd > 0 else P, 'lino', BIANCO)
        R += Pz(q for k in (.06, .5, .94) for q in cubo(.4, 1.6, .7, 'legno_c', (.80, .64, .46), 'XxYyZz').t(T(x0 + w * .84 * k, 20.2, 0)))
    return V_(R)
def soffitta():
    R = Stanza('soffitta', 2.6, 1024); A, B, C, D = (X0, Z0), (X0, Z1), (X1, Z1), (X1, Z0); ZM = (Z0 + Z1) / 2; as_ = (.60, .50, .42); BU = (338.4, 365.6, 104, Z1)
    R.add(lastra(X0, X1, Z0, Z1, Y, 'assi', (.56, .47, .40), buchi=[BU])); xh = (-14, 14)
    # ---- walls: planks along the sides, bricks at the two ends; the doors on the hall
    R.add(muro(D, A, Y, GR, [], 'assi', as_)); R.add(muro(B, C, Y, GR, [(xh[0] - X0, xh[1] - X0, Y, Y + 32)], 'assi', as_, 3, 'legno', LE)); R.add(stipite(28, 32, c=(.56, .42, .32)), lungo(B, C, -X0, Y))
    for x, p, q in ((X0, A, B), (X1, C, D)): # the gables
        R.add(muro(p, q, Y, GR, [], 'pietra', MATT)); s = 1 if x == X0 else -1; z = np.linspace(Z0, Z1, 9)[::(-1 if s > 0 else 1)]; R.add(pelle([[(x, GR, k) for k in z], [(x, GR + (CO - GR) * (1 - abs(k - ZM) / (ZM - Z0)) + .01, k) for k in z]], 'pietra', MATT))
    for z0, z1, y0, y1 in ((Z0, ZM, GR, CO), (ZM, Z1, CO, GR)): # the two slopes, in boards
        for x0, x1 in zip(np.linspace(X0, X1, 5), np.linspace(X0, X1, 5)[1:]): R.add(pelle([[(x0, y0, z0), (x1, y0, z0)], [(x0, y1, z1), (x1, y1, z1)]], 'assi', (.52, .43, .36)))
    # ---- the beams
    for x in np.arange(X0 + 22, X1 - 4, 44.4):
        R.add(cubo(4.4, 5, Z1 - Z0, 'legno', LE, 'XxYy').t(T(x, GR - 2, ZM)) + cubo(4, CO - GR - 3, 4, 'legno', LE, 'XxZz').t(T(x, GR + 3, ZM)));
        for sd in (1, -1): L = math.hypot(ZM - Z0, CO - GR); an = math.atan2(CO - GR, ZM - Z0); R.add(cubo(4.2, L, 4.2, 'legno', LE, 'XxZz').t(T(x, GR - 1.5, ZM - sd * (ZM - Z0)) @ RX(sd * (PI / 2 - an)) @ T(0, 0, 0))); R.add(cubo(3.4, 34, 3.4, 'legno', LE, 'XxZz').t(T(x, GR + 3, ZM + sd * 3) @ RX(sd * .98))); R.add(cubo(4.4, GR - Y, 4.4, 'legno', LE, 'XxZz').t(T(x, Y, ZM + sd * (ZM - Z0 - 2.2))))
    for sd in (1, -1): R.add(cubo(X1 - X0, 3.6, 3.6, 'legno', LE, 'yZz').t(T((X0 + X1) / 2, (GR + CO) / 2 - 3.2, ZM + sd * (ZM - Z0) * .5)))
    # ---- the ramp that comes up from the library, its well and railing; the road of lighter boards
    R.add(nastro(3218, 3296, [(10.4, .05), (-10.4, .05)], 'assi', (.92, .80, .66)).luce(1.4)); R.add(nastro(3296, 3712, [(10.8, .07), (-10.8, .07)], 'assi', (.92, .80, .66)).luce(1.4)); x0, x1, z0, z1 = BU
    for o, e in (((x0, 158, z0), (0, 0, z1 - z0)), ((x1, 158, z1), (0, 0, z0 - z1))): R.add(piano((o[0], o[1], o[2] + e[2]) if o[0] == x0 else (o[0], o[1], o[2] + e[2]), (0, 0, -e[2]), (0, Y - 158, 0), 'legno', LE))
    ba = balaustro(11, (.46, .36, .28));
    for x in (x0 - 1.4, x1 + 1.4): R.ripeti('balaustro', ba, *[T(x, Y, z) for z in np.arange(z0 + 14, z1 - 1, 5.4)]); R.add(corrimano([(x, Y, z0 + 11), (x, Y, z1)], 11, c=LE)); R.add(V_(cubo(3, 14, 3, 'legno', LE, 'XxYZz', .4)), T(x, Y, z0 + 11))
    # ---- the skylights and the great round window
    for sd, xs in ((-1, (330, 241, 152, 63)), (1, (286, 197, 108))):
        for x in xs:
            t = .46; z = ZM + sd * (ZM - Z0) * (1 - t); y = GR + (CO - GR) * t; an = math.atan2(CO - GR, ZM - Z0); M = T(x, y - .4, z) @ (RY(PI) if sd > 0 else np.eye(4)) @ RX(PI / 2 - an) ; w, h = 24, 30
            q = finestra(w, h, 3, 3, c=(.44, .36, .30), cielo=.30).t(T(0, -h / 2, 0)); R.ripeti('lucernario', q, M); c = (M @ np.array([0, 0, 4, 1]))[:3]; R.luce('area', c, (.8, .9, 1), 20000, g='m', dir=(0, -1, -sd * .5), w=w - 2, h=h - 2)
    P = T(X0 + .4, 214, 72) @ RY(PI / 2); R.add(V_(cerchio(21, 1.9, 48, 'legno', LE, 8).t(T(0, 0, 1)) + cerchio(9.5, .8, 30, 'legno', LE, 6).t(T(0, 0, .8)) + Pz(q for i in range(8) for q in cubo(11.6, .9, .9, 'legno', LE, 'YyZ').t(RZ(i * PI / 4) @ T(15.2, -.45, .5)))) + disco(21, 44, 'liscio').t(T(0, 0, .3) @ RX(PI / 2)).luce(E_((.5, .58, .72), .34, 'm')), P); R.luce('area', (X0 + 4, 214, 72), (.8, .9, 1), 42000, g='m', dir=(1, -.22, 0), w=36, h=36)
    R.luce('sole', (-400, 500, 60), (1, 1, 1), 6.0, r=.02, g='m', dir=(1, -.50, .05)); R.luce('sole', (200, 600, -300), (1, 1, 1), 5.0, r=.02, g='m', dir=(-.12, -1, .62)); R.luce('area', (180, 246, ZM), (.8, .9, 1), 26000, g='m', dir=(0, -1, 0), w=380, h=60)
    # ---- the sleeping furniture: ghosts of cloth on both sides of the road
    te = [telo(13, 12, 17, 1), telo(10, 10, 27, 2, .9), telo(26, 13, 14, 3), telo(15, 10, 34, 4), telo(9, 9, 20, 5, 1.0, 2.2)]
    for k, x, z, a in ((1, 372, 70, .3), (0, 372, 44, 1.0), (3, 340, 28, 0), (2, 306, 36, .1), (4, 286, 100, .6), (0, 270, 114, .4), (2, 236, 34, -.06), (1, 214, 98, 1.2), (4, 200, 36, .2), (3, 164, 30, .05), (0, 146, 98, .9), (2, 112, 32, .04), (4, 92, 40, 1.4), (1, 72, 30, .2), (0, 34, 38, .7), (3, 4, 30, .1), (4, -26, 104, .8), (2, -31, 140, PI / 2), (1, 32, 128, .5), (0, 36, 154, .2), (4, 392, 100, 2), (3, 250, 164, PI), (2, 190, 162, .1), (0, 130, 160, .3), (1, 90, 150, .3)): R.ripeti('telo%d' % k, te[k], T(x, Y, z) @ RY(a))
    # ---- things with a story
    gr, ca_, ma, sp, ga, cp, bl, fp = grammofono(), cavallo(), manichino(), specchio(), gabbia(), cappelliere(), baule(), filo_panni()
    R.add(tavolino(6.5, 13) + gr.t(T(0, 13, 0) @ S(1.15)), T(258, Y, 43) @ RY(.55)); R.add(ca_.t(S(1.15)), T(182, Y, 47) @ RY(1.0)); R.add(ma, T(222, Y, 40)); R.add(ma, T(112, Y, 106) @ RY(1)); R.add(sp, T(136, Y, 36) @ RY(.35)); R.add(telescopio().t(S(1.2)), T(-20, Y, 72) @ RY(-PI / 2 - .1))
    R.ripeti('gabbia', ga, T(300, 208, 54), T(96, 206, 98), T(18, 207, 44) @ S(1.2)); [R.add(V_(tubo([(x, y, z), (x, 232, z)], .12, 4, 'metallo', OTTONE, False))) for x, y, z in ((300, 225.6, 54), (96, 223.6, 98), (18, 228, 44))]
    for x, z, a in ((322, 46, .2), (246, 92, -.3), (172, 100, .5), (128, 44, 1.2), (54, 104, .3), (-28, 40, .8), (208, 118, 1), (30, 58, 1.1)): R.ripeti('baule', bl, T(x, Y, z) @ RY(a))
    for x, z in ((290, 45), (158, 44), (80, 98), (-32, 118)): R.ripeti('cappelliere', cp, T(x, Y, z) @ RY(x))
    for x, z, a, j in ((313, 100, .3, 1), (228, 90, 1.2, 2), (98, 46, .5, 0), (20, 112, .9, 1), (60, 46, 2, 2)): R.ripeti('pila%d' % j, pila(j + 1, 5), T(x, Y, z) @ RY(a) @ S_(1.2))
    for x, z, a in ((300, 116, .05), (186, 122, -.05), (70, 122, .08)): R.ripeti('panni', fp, T(x, Y, z) @ RY(a)); R.ripeti('palo', V_(cubo(1.6, 24, 1.6, 'legno', LE, 'XxYZz', .2)), T(x - 17.6 * math.cos(a), Y, z + 17.6 * math.sin(a)), T(x + 17.6 * math.cos(a), Y, z - 17.6 * math.sin(a)))
    for i, (x, w, k) in enumerate(((210, 20, 0), (176, 16, 3), (84, 22, 5), (52, 17, 6), (280, 18, 1))): R.add(quadro(w, w * 1.22, ((k % 4) * .25, .5 * (k // 4), (k % 4) * .25 + .25, .5 * (k // 4) + .5), k=w / 20), T(x, Y + w * .61 + 1, Z0 + 5) @ RX(-.16))
    for x, z in ((160, 128), (20, 27)): R.add(cubo(24, CO - Y, 20, 'pietra', MATT, 'XxZz').t(T(x, Y, z)) + cubo(26, 3, 22, 'pietra', PIE, 'XxYyZz', .4).t(T(x, Y + 12, z)))
    # ---- three old lanterns, cobwebs under the beams
    from s_cantina import lanterna
    la = lanterna(8);
    for s in (3330, 3420, 3510, 3600, 3680): p = su(s, 0); R.ripeti('lanterna', la, T(p[0], GR - 2, p[2])); R.luce('punto', (p[0], GR - 17, p[2]), FIAMMA, 15000, 1.6)
    for x, z, r, a in ((X0 + 22 + 44.4 * 2, Z0 + 4.6, 15, 0), (X0 + 22 + 44.4 * 4, Z0 + 4.6, 17, 0), (X0 + 22 + 44.4 * 6, Z0 + 4.6, 14, 0), (X0 + 22 + 44.4 * 3, Z1 - 4.6, 16, 1), (X0 + 22 + 44.4 * 5, Z1 - 4.6, 16, 1)): R.add(ragnatela(r, *((1.5 * PI, 2 * PI) if a else (PI, 1.5 * PI)), seme=int(x)), T(x + 2.4, GR - 2.2, z) @ RY(PI / 2))
    R.box = [X0, Y, Z0, X1, GR + 14, Z1]; R.sa, R.sp = 3208, 12; R.sonde = [su(s, 0, 1.8) for s in range(3208, 3724, 12)]; R.pano = [(150, Y + 12, 66)]; R.dati = dict(gabbia=[18, 207, 44], finestra=[X0, 214, 72])
    R.viste = [(3262, 'tutto'), (3316, 'tutto'), (3400, 'tutto'), (3500, 'tutto'), (3580, 'tutto'), (3650, 'tutto')]; R.k = 1.1; return R
