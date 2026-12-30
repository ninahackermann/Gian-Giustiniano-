# The great hall: the marble floor and the carpet, the double staircase round the arch of the ball room, two storeys of galleries, the ring of candles the karts will fly through on their way back.
from mobili import *
from pezzi import *
X0, X1, Z0, Z1, Y, TOP, GA = -165, 112, 180, 442, 80, 252, 133
def salone():
    R = Stanza('salone', 3.0, 1024); le = (.58, .46, .40); pa = (.50, .20, .20); ma = (.90, .86, .80); A, B, C, D = (X0, Z0), (X0, Z1), (X1, Z1), (X1, Z0); PS = 381; or_ = (.74, .58, .32)
    R.add(lastra(X0, X1, Z0, Z1, Y, 'scacchi', (.92, .90, .86))); s0, s1 = 176, 497; R.add(nastro(s0, s1, [(9.8, .06), (-9.8, .06)], 'tappeto', larga=19.6).luce(1.3))
    R.add(cassettoni(X0, X1, Z0, Z1, TOP, 40, c=le, alto=6, largo=5, fondo='intonaco', cf=(.50, .40, .30)))
    # ---- walls
    bA = [(PS - 21 - Z0, PS + 21 - Z0, Y, Y + 47)]; bB = [(-X0 - 18, -X0 + 18, Y, Y + 46)]; bD = [(X1 - 17, X1 + 17, Y, Y + 50), (X1 - 14, X1 + 14, 184, 218)]; FI = {0: (60, 131, 202), 2: (60, 131, 202)}; hf = (152, 214)
    for i, (a, b, bu) in enumerate(((A, B, bA), (B, C, bB), (C, D, []), (D, A, bD))):
        fi = [(z - 11, z + 11, *hf) for z in FI.get(i, ())]; R.add(boiserie(a, b, Y, 30, 14, bu, c=le)); R.add(muro(a, b, Y + 30, GA, bu, 'damasco', pa, 3, 'legno', le)); R.add(boiserie(a, b, GA, 14, 14, [], c=le)); R.add(muro(a, b, GA + 14, TOP, bu + fi, 'damasco', pa, 3, 'legno', le)); R.add(modanatura(a, b, TOP - 11.7, CIMASA, 'intonaco', or_, [], 6)); R.add(modanatura(a, b, TOP - 22, REGOLO, 'metallo', ORO))
        for z in FI.get(i, ()): P = lungo(a, b, z, hf[0]); R.ripeti('finestrone', finestra(22, hf[1] - hf[0], 3, 5, c=(.62, .52, .46)) + mantovana(34, (.20, .045, .06), 10).t(T(0, 66, 1.4)) + tenda(12, 70, 1, c=(.20, .045, .06)).t(T(-18, -4, 1.6)) + tenda(12, 70, -1, c=(.20, .045, .06)).t(T(18, -4, 1.6)), P); q = (P @ np.array([0, 31, -3, 1]))[:3]; R.luce('area', q, (.8, .9, 1), 14000, g='m', dir=(1 if i == 0 else -1, -.15, 0), w=22, h=62)
    R.luce('sole', (300, 500, 200), (1, 1, 1), 5.0, r=.03, g='m', dir=(-1, -.72, .16)); R.luce('sole', (-300, 500, 200), (1, 1, 1), 3.0, r=.03, g='m', dir=(1, -.60, .22))
    # ---- galleries on three sides, on columns
    G = 20; sl = lambda x0, x1, z0, z1: lastra(x0, x1, z0, z1, GA, 'parquet', (.8, .7, .62)) + lastra(x0, x1, z0, z1, GA - 4.5, 'legno', le, False)
    for x0, x1, z0, z1 in ((X0, X0 + G, Z0, Z1), (X1 - G, X1, Z0, Z1), (X0 + G, X1 - G, Z0, Z0 + G)): R.add(sl(x0, x1, z0, z1))
    bo = [(X0 + G, Z1), (X0 + G, Z0 + G), (X1 - G, Z0 + G), (X1 - G, Z1)]; R.add(cornice([(0, 0), (.6, .4), (.6, 1.6), (1.4, 2.4), (1.4, 3.6), (.8, 4.5), (0, 4.5)], [(x, GA - 4.5, z) for x, z in bo[::-1]], 'intonaco', or_)); ba = balaustro(15)
    def ringhiera(P, passo=4.2): # along a line of points (x, y, z)
        R.add(corrimano(P, 15))
        for p, q in zip(P, P[1:]): p, q = np.array(p, float), np.array(q, float); n = max(1, int(np.linalg.norm(q - p) / passo)); R.ripeti('balaustro', ba, *[T(*(p + (q - p) * (i + .5) / n)) for i in range(n)])
    ringhiera([(x + (1.2 if x < 0 else -1.2) * -1, GA, z + (0 if abs(z - Z1) < 1 else -1.2)) for x, z in bo])
    co = colonna(GA - 4.5 - Y, 2.7, c=ma); P = [(X0 + G - 1, z) for z in (212, 268, 324, 420)] + [(X1 - G + 1, z) for z in (212, 262, 312, 362)] + [(x, Z0 + G - 1) for x in (-100, -52, 52)]; R.ripeti('colonna', V_(co), *[T(x, Y, z) for x, z in P])
    # ---- the double staircase and the balcony over the arch
    n = 15; run = 78; dz0, dz1 = 409, Z1; h = (GA - Y) / n; w = run / n
    for sd in (-1, 1):
        cx = lambda i: sd * (30 + run - i * w); PR = []
        for i in range(n):
            x0, x1 = sorted((cx(i), cx(i + 1))); y = Y + (i + 1) * h; R.add(piano((x0, y, dz1), (x1 - x0, 0, 0), (0, 0, dz0 - dz1), 'marmo', ma) + piano((x0, y - .05 + .1, dz1 - 7), (x1 - x0, 0, 0), (0, 0, -(dz1 - dz0 - 14)), 'velluto', (.36, .07, .09)))
            xf = cx(i); R.add((piano((xf, y - h, dz0), (0, 0, dz1 - dz0), (0, h, 0), 'marmo', ma) + piano((xf - .06, y - h, dz0 + 7), (0, 0, dz1 - dz0 - 14), (0, h, 0), 'velluto', (.36, .07, .09))) if sd < 0 else (piano((xf, y - h, dz1), (0, 0, dz0 - dz1), (0, h, 0), 'marmo', ma) + piano((xf + .06, y - h, dz1 - 7), (0, 0, dz0 - dz1 + 14), (0, h, 0), 'velluto', (.36, .07, .09))))
        R.add(fianco_scala(cx, n, Y, h, dz0, sd, ma, da=0))
        a, b = (cx(0), Y + h * .6, dz0 + 1.6), (cx(n), GA + h * .2, dz0 + 1.6); ringhiera([a, b] if sd < 0 else [b, a], 5.0)
        q = T(cx(0) + sd * 2, Y, dz0 + 1.8); R.add(cubo(6, 19, 6, 'marmo', ma, 'XxYZz', .3) + statua(15).t(T(0, 19, 0)), q @ RY(PI)); K, L = candelabro(5, 11, ORO); q2 = T(sd * 33, GA + 16.5, dz0 + 1.6); R.add(K, q2); R.luce('punto', (sd * 33, GA + 28, dz0 - 2), FIAMMA, 5000, 1.5)
    R.add(sl(-30, 30, 402, Z1)); R.add(cornice([(0, 0), (.6, .4), (.6, 1.6), (1.4, 2.4), (1.4, 3.6), (.8, 4.5), (0, 4.5)], [(-30, GA - 4.5, 409), (-30, GA - 4.5, 402), (30, GA - 4.5, 402), (30, GA - 4.5, 409)], 'intonaco', or_)); ringhiera([(-29, GA, 403.2), (29, GA, 403.2)])
    R.add(piano((-30, Y, Z1), (0, 0, 409 - Z1), (0, GA - Y, 0), 'marmo', ma)); R.add(piano((30, Y, 409), (0, 0, Z1 - 409), (0, GA - Y, 0), 'marmo', ma)) # the inner sides of the stairs, beside the arch
    for x in (-27, 27): R.add(colonna(GA - 4.5 - Y, 2.9, c=ma), T(x, Y, 405))
    # ---- the arch of the ball room, its doors, the clock above
    P = lungo(B, C, -X0, Y); R.add(stipite(36, 46, c=le), P); a = anta(17.9, 45.6, c=(.66, .54, .46), righe=(.30, .20, .50)); R.nodo('gala_d', a + maniglia().t(T(16.4, 21, .45)), P @ T(-18, 0, -1.5)); R.nodo('gala_s', a.t(T(-17.9, 0, 0)) + maniglia().t(T(-16.4, 21, .45)), P @ T(18, 0, -1.5))
    O = lungo(B, C, -X0, 182, .8); R.add(orologio(15), O); R.nodo('ore', lancetta(8, .7), O @ T(0, 0, .5) @ RZ(.04)); R.nodo('minuti', lancetta(12, .5), O @ T(0, 0, .8) @ RZ(PI / 6)); R.luce('punto', (0, 178, 432), CALDO, 6000, 3)
    # ---- the door of the dining room; doors upstairs; the round opening of the attic
    P = lungo(A, B, PS - Z0, Y); R.add(stipite(42, 47, c=le), P); a = anta(20.9, 46.6, c=(.66, .54, .46), righe=(.30, .20, .50)); R.nodo('sala_d', a + maniglia().t(T(19.4, 21, .45)), P @ T(-21, 0, -1.5)); R.nodo('sala_s', a.t(T(-20.9, 0, 0)) + maniglia().t(T(-19.4, 21, .45)), P @ T(21, 0, -1.5))
    for a, b, x in ((A, B, 96), (A, B, 166), (C, D, 96), (C, D, 166), (B, C, 62), (B, C, 232)): Q = lungo(a, b, x, GA); R.add(stipite(19, 40, c=le), Q); R.add(anta(18.8, 39.6, c=(.62, .50, .44)), Q @ T(-9.4, 0, .1))
    P = lungo(D, A, X1, 184); R.add(stipite(28, 34, c=le), P @ T(0, 0, .2)); a = anta(13.9, 33.6, c=(.50, .42, .38), righe=(.45, .55)); R.nodo('alto_d', a, P @ T(-14, 0, -2)); R.nodo('alto_s', a.t(T(-13.9, 0, 0)), P @ T(14, 0, -2))
    P = lungo(D, A, X1, Y); R.add(stipite(34, 50, c=le), P)
    # ---- the little passage to the dining room: low, dark blue, two lamps, and velvet curtains to go through
    V0, V1, VX, VT = 360, 405, -212, Y + 53; vb = (.13, .17, .30); R.add(lastra(VX, X0, V0, V1, Y, 'parquet', (.80, .74, .70)) + lastra(VX, X0, V0, V1, VT, 'intonaco', (.50, .42, .32), False))
    for a, b, bu in (((VX, V1), (X0, V1), []), ((X0, V0), (VX, V0), []), ((VX + .4, V0), (VX + .4, V1), [(3, 45, Y, Y + 47)])): R.add(boiserie(a, b, Y, 24, 11.75, bu, c=le)); R.add(muro(a, b, Y + 24, VT, bu, 'damasco', vb)); R.add(modanatura(a, b, VT - 6, CIMASA, 'intonaco', or_, bu, 6))
    Q = lungo((VX + .4, V0), (VX + .4, V1), 24, Y); R.add(stipite(42, 47, c=le), Q); [R.add(tenda(8.5, 48, k, c=(.24, .05, .075), raccolta=.5, n=4), Q @ T(-22.5 * k, 0, 3.4)) for k in (1, -1)]; R.add(mantovana(46, (.24, .05, .075), 9), Q @ T(0, 48.5, 3.6))
    # ---- the ring of candles
    K, L = corona(26, 24); q = T(0, 144, 300); R.add(K, q); R.luce('punto', (0, 150, 300), CALDO, 150000, 18); R.luce('punto', (0, 232, 300), CALDO, 40000, 10); R.luce('area', (-26, TOP - 8, 310), CALDO, 90000, dir=(0, -1, 0), w=230, h=220)
    # ---- lamps, pictures, armour, furniture
    ap, _ = applique()
    for a, b in (((VX, V1), (X0, V1)), ((X0, V0), (VX, V0))): Q = lungo(a, b, 23.5, Y + 33); R.ripeti('applique', ap, Q); R.luce('punto', (Q @ np.array([0, 5, 4, 1]))[:3], FIAMMA, 5200, .9)
    for a, b, xs in ((A, B, (24, 76, 128, 164, 240)), (C, D, (22, 70, 120, 170, 226)), (D, A, (60, 180, 240))):
        for x in xs: Q = lungo(a, b, x, Y + 37); R.ripeti('applique', ap, Q); R.luce('punto', (Q @ np.array([0, 5, 4, 1]))[:3], FIAMMA, 3200, .9); Q = lungo(a, b, x + 14, GA + 30); R.ripeti('applique', ap, Q); R.luce('punto', (Q @ np.array([0, 5, 4, 1]))[:3], FIAMMA, 2600, .9)
    pit = lambda i: ((i % 4) * .25, .5 * (i // 4), (i % 4) * .25 + .25, .5 * (i // 4) + .5)
    for k, (a, b, x, y, w) in enumerate(((B, C, 92, 152, 20), (B, C, 238, 152, 20), (B, C, 120, 212, 22), (B, C, 210, 212, 22), (A, B, 50, 118 - 4, 19), (A, B, 104, 114, 19), (C, D, 46, 114, 19), (C, D, 144, 114, 19), (D, A, 86, 114, 18), (D, A, 206, 114, 18), (B, C, 58, 100, 17), (B, C, 272, 100, 17))): R.add(quadro(w, w * 1.22, pit((k * 3 + 1) % 8), k=w / 20), lungo(a, b, x, y if y != 114 else Y + 41, .4))
    for x, z, a in ((-40, 330, .5), (-74, 408, PI), (-128, 408, PI), (-128, 352, 0), (26, 210, -PI / 2), (-26, 210, PI / 2), (34, 300, -PI / 2), (34, 352, -PI / 2)): R.ripeti('armatura', armatura(), T(x, Y, z) @ RY(a))
    R.add(tavolino(9, 15) + fiori(5.4, h=9.6, seme=3, vaso=ORO).t(T(0, 15, 0) @ S(1.25)), T(-58, Y, 338)); R.add(tavolino(7, 15) + V_(tornio([(1.8, 0), (2.4, 2), (1.0, 5), (1.3, 6.2)], 14, 'liscio', (.10, .18, .34))).t(T(0, 15, 0)) + fiori(4.2, h=9, seme=6, vaso=(.10, .18, .34)).t(T(0, 15, 0)), T(40, Y, 250))
    R.box = [X0, Y, Z0, X1, TOP, Z1]; R.sa, R.sp = 170, 12; R.sonde = [su(s, 0, 1.8) for s in range(170, 512, 12)]; R.pano = [(-20, Y + 22, 320)]; R.dati = dict(corona=[0, 144, 300], orologio=[0, 182, 441]); R.viste = [(196, 'tutto'), (258, 'tutto'), (330, 'tutto'), ((0, 150, 420), (-60, 130, 200), 'tutto'), ((-20, 100, 420), (100, 128, 230), 'tutto')]; R.k = .9; return R
