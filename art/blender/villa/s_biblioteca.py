# The library: a gallery of books thirty steps long and three storeys high. The road runs between the reading tables, climbs onto a ramp that is itself a bookcase, crosses at the height of the balconies and goes on up to the attic.
from mobili import *
from losco import violino, lente, pipa, cappello, cavalletto
X0, X1, Z0, Z1, Y, TOP, GY = 300, 404, 178, 738, 80, 258, 126; LE, LC, VE_ = (.54, .42, .34), (.80, .62, .44), (.19, .28, .22)
def scaffali(R, a, b, y0, y1, buchi=(), passo=26.0, base=True): # shelves full of books on a wall, from y0 to y1; the rows are 6 metres high and start at multiples of 6
    a_, b_ = np.array(a, float), np.array(b, float); L = np.linalg.norm(b_ - a_); n = max(1, round(L / passo)); w = L / n; R.add(muro(a, b, y0, y1, buchi, 'libri', (1, 1, 1))); Q = Pz()
    for y in np.arange(y0, y1 + .1, 6):
        for p, q in tratti(L, buchi, y, y + 1): k = max(1, round((q - p) / 52)); R.add(Pz(z for i in range(k) for z in cubo((q - p) / k, .62, 1.9, 'legno', LE, 'YyZ' if y < y1 - 1 else 'yZ').t(lungo(a, b, p + (q - p) * (i + .5) / k, y - .31, .95))).luce('v'))
    for i in range(n + 1):
        x = min(L - .1, max(.1, i * w));
        if any(h[0] < x < h[1] and h[3] > y0 + 1 and h[2] < y1 - 1 for h in buchi): continue
        R.ripeti('montante%d' % round(y1 - y0), V_(cubo(2.6, y1 - y0, 2.6, 'legno', LE, 'XxZ', .3).t(T(0, 0, 1.3)) + cubo(3.6, 1.6, 3.4, 'legno', LE, 'XxyZ', .3).t(T(0, y1 - y0 - 1.6, 1.7)) + pannello(1.7, y1 - y0 - 8, 'legno', LE, .2).t(T(0, (y1 - y0) / 2, 2.62))), lungo(a, b, x, y0))
def fianco_libri(R, s0, s1, u, giu): # the side of the ramp is a bookcase too
    S = np.linspace(s0, s1, int((s1 - s0) / 5) + 1); P = np.array([[su(s, u) * (1, 0, 1) + (0, giu, 0) for s in S], [su(s, u, -1.6) for s in S]]); uv = np.array([[(s, p[1]) for s, p in zip(S, r)] for r in P]); q = pelle(P if u < 0 else P[:, ::-1], 'libri', (.95, .95, .95), uv if u < 0 else uv[:, ::-1]); R.add(q.luce(.8))
    for y in np.arange(math.ceil(giu / 6) * 6, via(s1)[1], 12):
        ok = [s for s in S if via(s)[1] - 2.2 > y]
        if len(ok) > 1: p, q = su(ok[0], u) * (1, 0, 1) + (0, y, 0), su(ok[-1], u) * (1, 0, 1) + (0, y, 0); m = (p + q) / 2; R.add(cubo(np.linalg.norm(q - p), .7, 2.4, 'legno', LE, 'YyZ').luce('v'), T(m[0], y - .35, m[2]) @ RY(math.copysign(PI / 2, -u) + PI))
def pila(seme, n=5): # a pile of big books
    g = np.random.default_rng(seme); R = Pz(); y = 0; C = [(.42, .10, .07), (.09, .24, .16), (.10, .15, .32), (.46, .30, .12), (.28, .09, .18), (.62, .52, .36)]
    for i in range(n): h, w, d = g.uniform(1.0, 1.9), g.uniform(6.4, 8.6), g.uniform(4.6, 6); c = C[g.integers(len(C))]; a = g.uniform(-.35, .35); R += (cubo(w, .16, d, 'liscio', c, 'XxYyZz').t(T(0, h - .16, 0)) + cubo(w, .16, d, 'liscio', c, 'XxYZz') + cubo(.2, h, d, 'liscio', c, 'XxZz').t(T(-w / 2 + .1, 0, 0)) + cubo(w - .5, h - .32, d - .6, 'opaco', (.80, .72, .56), 'XZz').t(T(.0, .16, 0)) + Pz(q for z in (-.3, .3) for q in cubo(.06, h * .96, .22, 'metallo', ORO, 'x').t(T(-w / 2 - .02, .02, z * d)))).t(T(0, y, 0) @ RY(a)); y += h
    return V_(R)
def aperto(w=8, d=5.4): # an open book
    t = np.linspace(-1, 1, 15); P = [[(x * w / 2, .25 + 1.0 * (1 - abs(x)) ** .5 * (abs(x) ** .35) * 1.4, z) for x in t] for z in (d / 2, -d / 2)]; R = pelle(P, 'opaco', (.86, .80, .66)) + cubo(w + .5, .22, d + .5, 'liscio', (.38, .10, .08), 'XxYZz')
    for sd in (1, -1):
        for i in range(7): R += piano((sd * w * .25 - w * .16, 1.42 - .0 * i, -d * .36 + i * d * .115), (w * .32, 0, 0), (0, 0, -.10), 'opaco', (.30, .26, .22))
    return V_(R + piano((-w / 2, .22, d / 2), (w, 0, 0), (0, .3, 0), 'opaco', (.76, .70, .56)))
def tavolo(w=26, d=13, h=15): return cubo(w, 1.3, d, 'legno', LE, 'XxYyZz', .3).t(T(0, h - 1.3, 0)) + piano((-w / 2 + 1.6, h + .02, d / 2 - 1.6), (w - 3.2, 0, 0), (0, 0, -d + 3.2), 'liscio', (.08, .20, .13)).luce('v') + cubo(w - 3, 2.6, d - 3, 'legno', LE, 'XxZz').t(T(0, h - 3.9, 0)).luce('v') + V_(Pz(q for sx in (1, -1) for sz in (1, -1) for q in tornio([(.9, 0), (1.2, .8), (.7, 1.8), (.8, h * .45), (1.3, h * .62), (.8, h * .74), (1.2, h - 3.8)], 10, 'legno', LE).t(T(sx * (w / 2 - 2.2), 0, sz * (d / 2 - 2.2)))))
def poltrona(c=(.26, .07, .06)): return cuscino(8.6, 2.6, 8, c).t(T(0, 5.2, .6)) + cubo(10.8, 5, 9.4, 'velluto', c, 'XxYZz', .5).luce('v').t(T(0, 1.6, 0)) + Pz(q for sd in (1, -1) for q in cubo(2.2, 6.2, 9.4, 'velluto', c, 'XxYZz', .8).t(T(sd * 5.6, 4.6, 0)).luce('v')) + cuscino(9.4, 11.6, 2.4, c).t(T(0, 11.4, -4.2) @ RX(-.16)) + V_(Pz(q for sx in (1, -1) for sz in (1, -1) for q in tornio([(.35, 0), (.7, 1.6)], 8, 'legno', LE).t(T(sx * 4.6, 0, sz * 3.8))))
def mappamondo(r=6.4): # the globe of a world of feathers and seas, in its brass ring
    n, m = 30, 18; P, C = [], [];
    for j in range(m + 1): b = -PI / 2 + PI * j / m; P.append([(math.cos(b) * math.sin(a) * r, math.sin(b) * r, math.cos(b) * math.cos(a) * r) for a in np.linspace(0, 2 * PI, n + 1)])
    q = pelle(P, 'liscio', (.12, .30, .36)); v = q[0].v / r; f = np.sin(v[:, 0] * 3.1 + 1) + np.sin(v[:, 1] * 4.3 + 2 * v[:, 2]) + np.sin(v[:, 2] * 3.7 - v[:, 0] * 2 + 4) + .5 * np.sin(v[:, 0] * 9 + v[:, 1] * 7); q[0].c = np.where((f > .35)[:, None], (.62, .50, .26), np.where((f > .1)[:, None], (.44, .42, .26), (.12, .30, .36)))
    return V_(q.t(RZ(-.41)) + cerchio(r * 1.1, .22, 34, 'metallo', OTTONE, 6) + cerchio(r * 1.16, .5, 34, 'legno', LE, 6).t(RX(PI / 2)) + Pz(p for a in range(4) for p in tubo([(math.sin(a * PI / 2 + .8) * r * 1.16, 0, math.cos(a * PI / 2 + .8) * r * 1.16), (math.sin(a * PI / 2 + .8) * r * .9, -r * 1.5, math.cos(a * PI / 2 + .8) * r * .9)], .5, 8, 'legno', LE)) + cerchio(r * .92, .4, 24, 'legno', LE, 6).t(T(0, -r * 1.15, 0) @ RX(PI / 2))).t(T(0, r * 1.5, 0))
def scala(h=50, w=8): # the ladder on wheels: leans on the shelves, its foot 9 metres out
    R = Pz(); f = 10.0
    for sd in (1, -1): R += tubo([(sd * w / 2, .8, f), (sd * w / 2 * .8, h, 1.2)], .55, 8, 'legno_c', LC) + cerchio(1.1, .34, 14, 'metallo', OTTONE, 6).t(T(sd * w / 2, 1.2, f) @ RY(PI / 2)) + tubo([(sd * w / 2 * .8, h, 1.2), (sd * w / 2 * .8, h + 1.2, .2)], .3, 6, 'metallo', OTTONE)
    for i in range(1, 15): t = i / 15; R += tubo([(-w / 2 * (1 - .2 * t), .8 + (h - .8) * t, f - (f - 1.2) * t), (w / 2 * (1 - .2 * t), .8 + (h - .8) * t, f - (f - 1.2) * t)], .34, 6, 'legno_c', LC, False)
    return V_(R)
def stella(r=5, n=8): # a golden star for the ceiling, seen from below
    q = [(math.sin(i * PI / n) * r * (1 if i % 2 == 0 else .36), 0, math.cos(i * PI / n) * r * (1 if i % 2 == 0 else .36)) for i in range(2 * n)]; P = Pz([]); c = (0, -.5, 0)
    for i in range(2 * n): a, b = q[i], q[(i + 1) % (2 * n)]; P += pelle([[b, a], [c, c]], 'metallo', ORO)
    return V_(P)
S_ = S
def biblioteca():
    R = Stanza('biblioteca', 2.0, 1024); A, B, C, D = (X0, Z0), (X0, Z1), (X1, Z1), (X1, Z0); g = np.random.default_rng(8); H1, H2 = 96, 192
    R.add(lastra(X0, X1, Z0, Z1, Y, 'parquet', (.80, .70, .62))); R.add(cassettoni(X0, X1, Z0, Z1, TOP, 34.6, c=LE, alto=6, largo=4.4, fondo='intonaco', cf=(.040, .065, .16))); st = stella()
    nx, nz = max(1, round((X1 - X0) / 34.6)), max(1, round((Z1 - Z0) / 34.6)); [R.ripeti('stella', st, T(X0 + (i + .5) * (X1 - X0) / nx, TOP - .5, Z0 + (j + .5) * (Z1 - Z0) / nz) @ S_(1 if (i + j) % 2 else .66)) for i in range(nx) for j in range(nz)]
    # ---- the two long walls: cupboards, books, a balcony, books, a frieze with round windows
    for a, b in ((A, B), (C, D)):
        R.add(boiserie(a, b, Y, H1 - Y - .3, 13, [], c=LE)); scaffali(R, a, b, H1, 120); scaffali(R, a, b, 138, H2); R.add(muro(a, b, 120, 138, [], 'legno', LE)); R.add(modanatura(a, b, H2, CIMASA, 'legno', LE, [], 6)); fi = [(z - 13, z + 13, 208, 234) for z in np.arange(56, 540, 112)]
        R.add(muro(a, b, H2, TOP, [], 'damasco', VE_)); R.add(modanatura(a, b, TOP - 11.7, CIMASA, 'intonaco', (.72, .58, .34), [], 6))
        for z in np.arange(56, 540, 112): P = lungo(a, b, z, 224); R.ripeti('oblo', V_(cerchio(13, 1.3, 32, 'legno', LE, 7).t(T(0, 0, .8)) + Pz(q for i in range(4) for q in cubo(25, .8, .8, 'legno', LE, 'YyZ').t(RZ(i * PI / 4) @ T(0, -.4, .5)))) + disco(13, 30, 'liscio').t(T(0, 0, .25) @ RX(PI / 2)).luce(NOTTE_(.16)), P); R.luce('area', (P @ np.array([0, 0, 3, 1]))[:3], (.8, .9, 1), 6500, g='m', dir=(1 if a is A else -1, -.35, 0), w=22, h=22)
    # ---- the wall behind (the bookcase that turns is in it) and the one at the end, with the way to the attic, two tall windows and a rose
    ap = (330.5, 358.6); xb = [(ap[0] - X0, ap[1] - X0, Y, 111)]; R.add(boiserie(B, C, Y, H1 - Y - .3, 13, xb, c=LE)); scaffali(R, B, C, H1, H2, xb); R.add(muro(B, C, H2, TOP, [], 'damasco', VE_)); R.add(modanatura(B, C, H2, CIMASA, 'legno', LE, [], 6))
    xe = [(38, 66, 164, 203)]; wi = [(q - 10, q + 10, 102, 194) for q in (17, 87)]; R.add(muro(D, A, Y, TOP, xe + wi, 'damasco', VE_, 3, 'legno', LE)); R.add(boiserie(D, A, Y, 16, 13, [], c=LE)); R.add(modanatura(D, A, H2 + 12, CIMASA, 'legno', LE, [], 6)); R.add(stipite(28, 38, c=LE), lungo(D, A, 52, 165))
    for q in (17, 87): P = lungo(D, A, q, 102); R.ripeti('finestrone', finestra(20, 92, 3, 8, c=(.56, .46, .38)) + tenda(9, 100, 1, c=(.07, .15, .11)).t(T(-15.5, -8, 1.6)) + tenda(9, 100, -1, c=(.07, .15, .11)).t(T(15.5, -8, 1.6)) + mantovana(33, (.07, .15, .11), 10).t(T(0, 95, 1.6)), P); R.luce('area', (P @ np.array([0, 46, -3, 1]))[:3], (.8, .9, 1), 26000, g='m', dir=(0, -.15, 1), w=20, h=88)
    P = lungo(D, A, 52, 233); R.add(V_(cerchio(19, 1.8, 44, 'legno', LE, 8).t(T(0, 0, 1)) + cerchio(9, .9, 30, 'legno', LE, 7).t(T(0, 0, .7)) + Pz(q for i in range(8) for q in cubo(10, .9, .9, 'legno', LE, 'YyZ').t(RZ(i * PI / 4) @ T(14, -.45, .5)))) + disco(19, 40, 'liscio').t(T(0, 0, .25) @ RX(PI / 2)).luce(NOTTE_(.22)), P); R.luce('area', (P @ np.array([0, 0, 3, 1]))[:3], (.8, .9, 1), 14000, g='m', dir=(0, -.2, 1), w=32, h=32)
    R.luce('sole', (352, 500, -300), (1, 1, 1), 5.0, r=.03, g='m', dir=(.04, -.42, 1))
    # ---- the balconies
    G = 17; ba = balaustro(13, (.62, .46, .33)); ba = Pz(q.copia() for q in ba)
    for x0, x1, sd in ((X0, X0 + G, 1), (X1 - G, X1, -1)):
        R.add(lastra(x0, x1, Z0, Z1, GY, 'parquet', (.78, .68, .60)) + lastra(x0, x1, Z0, Z1, GY - 4, 'legno', LE, False)); xe_ = x1 if sd > 0 else x0; via_ = [(xe_, GY - 4, Z1), (xe_, GY - 4, Z0)] if sd > 0 else [(xe_, GY - 4, Z0), (xe_, GY - 4, Z1)]
        R.add(cornice([(0, 0), (.6, .4), (.6, 1.4), (1.3, 2.2), (1.3, 3.2), (0, 4)], via_, 'legno', LE)); R.add(corrimano([(xe_ - sd * 1.2, GY, z) for z in np.linspace(Z1, Z0, 9)], 13, c=LE)); n = int((Z1 - Z0) / 5.6); R.ripeti('balaustro', ba, *[T(xe_ - sd * 1.2, GY, Z0 + (i + .5) * (Z1 - Z0) / n) for i in range(n)])
        co = colonna(GY - 4 - Y, 1.9, 'legno', LE, 14); R.ripeti('colonna', V_(co), *[T(xe_ - sd * 1.6, Y, z) for z in np.arange(Z0 + 26, Z1, 56)])
    # ---- the road: a dark blue carpet, the first ramp, the bridge between the balconies, the second ramp
    blu = (.70, .90, .98); R.add(nastro(2648, 2798, [(11.6, .07), (-11.6, .07)], 'tappeto_b', blu, larga=23.2).luce(1.6)); R.add(nastro(2798, 3222, [(10.4, .05), (-10.4, .05)], 'tappeto_b', blu, larga=20.8).luce(1.6))
    for sd in (1, -1):
        R.add(V_(nastro(2796, 3222, [(sd * 11.4 + 1.2, -1.8), (sd * 11.4 + 1.2, .2), (sd * 11.4 + .9, .5), (sd * 11.4 - .9, .5), (sd * 11.4 - 1.2, .2), (sd * 11.4 - 1.2, -1.8)], 'legno', LE))); fianco_libri(R, 2812, 3222, sd * 11.5, Y)
        R.ripeti('balaustro', ba, *[T(*su(s, sd * 11.4, .3)) @ S_(.62) for s in np.arange(2826, 3205, 5.6)]); R.add(corrimano([su(s, sd * 11.4, .3) for s in np.arange(2822, 3208, 12)], 8.1, c=LE))
        for s in (2820, 3010, 3068, 3206): p = su(s, sd * 11.4, .3); R.add(V_(cubo(2.6, 11, 2.6, 'legno', LE, 'XxYZz', .3) + sfera(1.7, 12, 8, 'metallo', OTTONE).t(T(0, 12.4, 0))), T(*p))
    # ---- the bridge that joins the two balconies to the road
    for z0, z1 in ((338, 372),): R.add(lastra(X0 + G, 340.4, z0, z1, GY - .4, 'parquet', (.78, .68, .60)) + lastra(363.6, X1 - G, z0, z1, GY - .4, 'parquet', (.78, .68, .60)) + lastra(X0 + G, 340.4, z0, z1, GY - 4, 'legno', LE, False) + lastra(363.6, X1 - G, z0, z1, GY - 4, 'legno', LE, False))
    # ---- reading tables with green lamps, armchairs, piles of books, the globe
    lu = lume(9)[0]; ta = tavolo(); po = poltrona(); ab = aperto()
    for i, z in enumerate((712, 668, 624, 580, 536, 492, 448)):
        for sd in (1, -1):
            x = 352 + sd * (25.5 if z > 600 else 26); M = T(x, Y, z) @ RY(PI / 2); R.ripeti('tavolo', ta, M);
            for k in (-8, 8): R.ripeti('lume', lu, M @ T(k, 15, 0)); R.luce('punto', (M @ np.array([k, 21, 0, 1]))[:3], CALDO, 5200, 1.2)
            if (z, sd) == (580, 1): R.ripeti('poltrona', po, T(x + sd * 11.2, Y, z + 1) @ RY(-sd * PI / 2 + .1 * (i % 3 - 1))); continue # (the table of the investigator)
            R.ripeti('aperto', ab, M @ T(0, 15, sd * 1.5) @ RY(.2 * (i % 3 - 1))); R.ripeti('pila%d' % ((i + (sd > 0)) % 3), pila((i + (sd > 0)) % 3 + 1, 5), M @ T(-3.5, 15, -3.6 * sd) @ RY(i) @ S_(.62)); R.ripeti('poltrona', po, T(x + sd * 11.2, Y, z + 1) @ RY(-sd * PI / 2 + .1 * (i % 3 - 1)))
    for x, z, a, k, j in ((334, 690, .4, 1.3, 0), (371, 646, 1.4, 1.2, 1), (333, 602, .2, 1.25, 2), (372, 560, 2.2, 1.1, 0), (331, 470, .8, 1.3, 1), (374, 420, .1, 1.4, 2)): R.ripeti('pila%d' % j, pila(j + 1, 5), T(x, Y, z) @ RY(a) @ S_(k))
    # ---- the corner of the investigator: the board of the case behind his table, a violin, a great lens, a pipe, the hat with two peaks
    tv = lambda x, z, y=15: T(x, Y + y, z); cavalletto(R, T(383, Y, 555) @ RY(-.20)); p1, p2 = pila(4, 6).t(S_(.8)), pila(6, 5).t(S_(.74)); hp = max(q.v[:, 1].max() for q in p2); R.add(p1, tv(374.6, 570.5) @ RY(.2)); R.add(p2, tv(381, 576) @ RY(-.3)); R.add(cappello().t(S_(1.15)), tv(381, 576, 15 + hp) @ RY(.35)); R.add(violino(1.12), tv(374.8, 575.6) @ RY(-.12) @ RX(-.16)); R.add(pipa().t(S_(1.35)), tv(379, 587) @ RY(.5)); R.add(aperto(9, 6), tv(375.4, 585) @ RY(-.2)); R.add(lente(), T(367.6, Y + 5.2, 595.4) @ RY(-.1) @ RX(-.10) @ RZ(1.222)); R.luce('punto', (377, Y + 43, 572), CALDO, 8000, 1.6)
    ma = mappamondo(); R.ripeti('mappamondo', ma, T(374, Y, 603), T(330, Y, 646) @ RY(2)); R.nodo('scala', scala(41), T(X0 + 2.4, Y, 560) @ RY(PI / 2)); R.nodo('scala_b', scala(41), T(X1 - 2.4, Y, 470) @ RY(-PI / 2))
    # ---- on the balconies: marble birds, lamps on the wall; chandeliers over the road
    for z in (640, 528, 416, 304, 206): [R.ripeti('busto', V_(cubo(6, 12, 6, 'legno', LE, 'XxYZz', .4) + statua(11).t(T(0, 12, 0))), T(X0 + 8 if sd > 0 else X1 - 8, GY, z) @ RY(sd * PI / 2)) for sd in (1, -1)]
    ap_, _ = applique()
    for a, b in ((A, B), (C, D)):
        for z in np.arange(26, 556, 52): P = lungo(a, b, z, GY + 24, 2.7); R.ripeti('applique', ap_, P); R.luce('punto', (P @ np.array([0, 5, 4, 1]))[:3], FIAMMA, 3400, .9)
        for z in np.arange(52, 556, 52): P = lungo(a, b, z, Y + 32, 2.7); R.ripeti('applique', ap_, P); R.luce('punto', (P @ np.array([0, 5, 4, 1]))[:3], FIAMMA, 2600, .9)
    with grosso(.5): lp = lampadario(14, 10, 2, ORO, 30)[0]
    la = []
    for x, z, y in ((352, 684, 182), (352, 596, 184), (352, 508, 190), (352, 420, 200), (326, 330, 214), (378, 330, 214), (326, 246, 224), (378, 246, 224)): R.ripeti('lampadario', lp, T(x, y + 30, z)); R.add(V_(tubo([(x, y + 30, z), (x, TOP - 2, z)], .22, 5, 'metallo', ORO, False))); R.luce('punto', (x, y + 4, z), CALDO, 62000, 7.5); R.luce('punto', (x, y + 24, z), CALDO, 14000, 3); la.append([x, y, z])
    R.luce('area', (352, TOP - 8, 458), CALDO, 60000, dir=(0, -1, 0), w=80, h=520)
    R.box = [X0, Y, Z0, X1, TOP, Z1]; R.sa, R.sp = 2632, 12; R.sonde = [su(s, 0, 1.8) for s in range(2632, 3228, 12)]; R.pano = [(352, 118, 470)]; R.dati = dict(lampadari=la, scala=[[X0 + 2.4, 560], [X1 - 2.4, 470]], investigatore=[367.4, Y, 563])
    R.viste = [(2660, 'tutto'), (2740, 'tutto'), (2830, 'tutto'), (2960, 'tutto'), (3060, 'tutto'), (3160, 'tutto')]; R.k = .9; return R
