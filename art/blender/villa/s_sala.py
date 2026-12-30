# The dining room: the carpet climbs onto the long table laid for the dinner; at its far end the swing doors of the kitchen, and above them the portrait of the Count.
from mobili import *
X, Y, Z0, Z1, H, W = -272, 80, 320, 846, 84, 60; ZT0, ZT1, YT = 517, 802, 95; LT = 15.2
def coperto(seme): # one place at the table: its owner sits at z = 0 and looks towards +z
    g = np.random.default_rng(seme); R = piatto(3.05, (.55, .42, .22), ORO).t(T(0, 0, 3.3)) + piatto(2.6).t(T(0, .28, 3.3)) + fondina(1.95).t(T(0, .55, 3.3)); R += posata().t(T(3.7, 0, 3.3)) + posata(l=3.4).t(T(4.4, 0, 3.4)) + posata('coltello').t(T(-3.7, 0, 3.3)) + posata('cucchiaio').t(T(-4.4, 0, 3.3))
    R += calice(4.4, .85).t(T(-2.6, 0, 6.6)) + calice(3.7, .72, (.80, .62, .22)).t(T(-4.2, 0, 6.2)) + calice(3.9, .78, None).t(T(-1.0, 0, 6.9)) + tovagliolo(((.55, .10, .13), (.80, .78, .72))[seme % 2]).t(T(3.4, 0, 6.4) @ RY(.3 * g.random())); return R
def sala():
    R = Stanza('sala', 4.0, 1024); M = T(X, Y, 0); TOP = Y + H; pa = (.42, .50, .43); le = (.62, .50, .44)
    # ---- floor, ceiling
    R.add(lastra(X - W, X + W, Z0, Z1, Y, 'parquet', (.80, .74, .70))); R.add(cassettoni(X - W, X + W, Z0, Z1, TOP, 24, c=le, alto=4.6, largo=3.2, fondo='intonaco', cf=(.52, .42, .28)))
    g = nastro(700, 1012, [(26, .06), (-26, .06)], 'tappeto', (.55, .62, .78), larga=52); [setattr(p, 'v', p.v * (1, 0, 1) + (0, Y + .08, 0)) for p in g]; R.add(g)
    # ---- walls: +x is on the left of who drives along the table
    PO = (384 - 21, 384 + 21, Y, Y + 47); A, B, C, D = (X - W, Z0), (X - W, Z1), (X + W, Z1), (X + W, Z0); FIN = [Z0 + 34 + i * 62 for i in range(8)]; hf = (Y + 12, Y + 66)
    buA = [(z - Z0 - 9.5, z - Z0 + 9.5, *hf) for z in FIN]; buC = [(Z1 - PO[1], Z1 - PO[0], PO[2], PO[3])]; buB = [(W - 17, W + 17, Y, Y + 48)]; CAM = 640; buC.append((Z1 - CAM - 22, Z1 - CAM + 22, Y, TOP - 8))
    for a, b, bu in ((A, B, buA), (B, C, buB), (C, D, buC), (D, A, [])):
        R.add(boiserie(a, b, Y, 24, 12, bu, c=le)); R.add(muro(a, b, Y + 24, TOP, bu, 'damasco', pa, sp=0 if bu is buA else 3, mb='legno', cb=le)); R.add(modanatura(a, b, TOP - 10.4, CIMASA, 'intonaco', (.72, .58, .34), bu, 6)); R.add(modanatura(a, b, TOP - 17, REGOLO, 'legno', le, bu))
    # ---- windows with the storm behind them
    for z in FIN:
        P = lungo(A, B, z - Z0, hf[0]); w, h = 19, hf[1] - hf[0]; q = T(0, -10, 2.2); F = finestra(w, h, 2, 5, c=(.80, .72, .62)) + mantovana(w + 13, (.30, .055, .075), 8).t(T(0, h + 3.4, 1.6))
        for sd in (1, -1): F += tenda(9, h + 13, sd, c=(.30, .055, .075), raccolta=.42, n=5).t(q @ T(-sd * (w / 2 + 5.5), 0, 0))
        R.ripeti('finestra', F, P); R.luce('area', (X - W - 2, (hf[0] + hf[1]) / 2, z), (.8, .9, 1), 9000, g='m', dir=(1, -.12, 0), w=w, h=h)
    R.luce('sole', (X - 400, 300, 600), (1, 1, 1), 7.0, r=.03, g='m', dir=(1, -.62, .28))
    # ---- the swing doors of the kitchen, the portrait above
    P = lungo(B, C, W, Y); R.add(stipite(34, 48, c=le), P); a = anta(16.9, 47.6, c=(.70, .58, .50), righe=(.42, .58), oblo=5.4)
    R.nodo('anta_d', a, P @ T(-17, 0, -1.5)); R.nodo('anta_s', a.t(RY(PI)), P @ T(17, 0, -1.5)); R.add(quadro(20, 24, (0, .5, .25, 1), k=1.1), lungo(B, C, W, Y + 68, 1.0)); R.luce('faro', (X, Y + 80, Z1 - 24), CALDO, 9000, 1.0, dir=(0, -.42, 1), spot=.9)
    for sd in (-1, 1): R.add(credenza(26, 18, 8, 2), lungo(B, C, W + sd * 38, Y, 4.4)); R.add(quadro(15, 19, (.25 if sd < 0 else .5, .5, .5 if sd < 0 else .75, 1), k=.8), lungo(B, C, W + sd * 37, Y + 47, .3)); K, L = candelabro(5, 10); Q = lungo(B, C, W + sd * 38, Y + 18, 4.4); R.add(K, Q); R.luce('punto', (Q @ np.array([0, 9.5, 0, 1]))[:3], FIAMMA, 900, .8); R.add(cloche(3.4), Q @ T(-8, 0, 0), Q @ T(8, 0, 0))
    # ---- the door of the hall
    R.add(stipite(42, 47, c=le), lungo(C, D, Z1 - 384, Y))
    # ---- the fireplace
    P = lungo(C, D, Z1 - CAM, Y); mc = (.86, .80, .74); F = cubo(6.5, 26, 6, 'marmo', mc, 'XxYZ', .4).t(T(-17.5, 0, 2.6)) + cubo(6.5, 26, 6, 'marmo', mc, 'XxYZ', .4).t(T(17.5, 0, 2.6)) + cubo(41.5, 7, 6, 'marmo', mc, 'XxyZ', .4).t(T(0, 24, 2.6)) + cubo(46, 1.8, 9.5, 'marmo', mc, 'XxYyZ', .4).t(T(0, 31, 3.4)) + cubo(44, 1.0, 14, 'marmo', (.40, .36, .34), 'XxYZ').t(T(0, 0, 5))
    F += piano((-14.4, 0, -7), (28.8, 0, 0), (0, 24, 0), 'pietra', (.42, .34, .30)) + piano((-14.4, 0, 1), (0, 0, -8), (0, 24, 0), 'pietra', (.42, .34, .30)) + piano((14.4, 0, -7), (0, 0, 8), (0, 24, 0), 'pietra', (.42, .34, .30)) + piano((-14.4, .2, 1), (28.8, 0, 0), (0, 0, -8), 'pietra', (.25, .2, .18))
    F += muro((-22, 0), (22, 0), 0, 0) if 0 else Pz(); F += cubo(38, H - 8 - 32.8, 3.4, 'intonaco', (.56, .50, .38), 'XxZ').t(T(0, 32.8, 0)) + modanatura((22, 1.7), (-22, 1.7), H - 14, CIMASA, 'intonaco', (.72, .58, .34)); F += quadro(26, 32, (.75, .5, 1, 1), k=1.2).t(T(0, 53, 2.0)); R.add(F, P)
    for i, (x, z, a) in enumerate([(-5, -2.5, .2), (5, -2.2, -.25), (0, -3.4, .05), (-1, -1.6, -.08)]): R.add(V_(tubo([(-7, 0, 0), (7, 0, 0)], 1.25, 8, 'opaco', (.10, .05, .03))), P @ T(x * .4, 1.8 + (2.2 if i > 1 else 0), z) @ RY(a))
    q = (P @ np.array([0, 6, -1.5, 1]))[:3]; R.luce('punto', q, 0xff7a2a, 9000, 3.0); R.luce('area', (P @ np.array([0, 12, 1.5, 1]))[:3], 0xff8434, 7000, dir=(-1, -.1, 0), w=22, h=16); R.dati = dict(fuoco=[round(float(x), 2) for x in q])
    for x in (-15, 15): K, L = candelabro(4, 9, ORO); R.add(K, P @ T(x, 32.8, 4)); R.luce('punto', (P @ np.array([x, 41, 5, 1]))[:3], FIAMMA, 500, .7)
    R.add(fiori(2.8, h=5.4, seme=4, vaso=ORO), P @ T(0, 32.8, 4))
    # ---- pictures and lamps on the walls
    for i, z in enumerate((452, 505, 560, 726, 780)):
        R.add(quadro(21, 26, ((i % 4) * .25, 0, (i % 4) * .25 + .25, .5), k=1.0), lungo(C, D, Z1 - z, Y + 47, .3)); R.add(credenza(30, 18, 8, 3) + frutta(3.4, i).t(T(0, 18, 0)), lungo(C, D, Z1 - z, Y, 4.6)) if i in (0, 2, 4) else None
    for z in (428, 480, 532, 592, 690, 752, 812): K, L = applique(); Q = lungo(C, D, Z1 - z, Y + 36); R.ripeti('applique', K, Q); R.luce('punto', (Q @ np.array([0, 5, 4, 1]))[:3], FIAMMA, 1300, .9)
    for z in FIN[:-1]: K, L = applique(); Q = lungo(A, B, z + 31 - Z0, Y + 38); R.ripeti('applique', K, Q); R.luce('punto', (Q @ np.array([0, 5, 4, 1]))[:3], FIAMMA, 1300, .9)
    # ---- the ramp and the runner
    R.add(nastro(499, 560, [(9.6, .05), (-9.6, .05)], 'tappeto', larga=19.2).luce(1.4)); R.add(nastro(560, 722, [(9.6, .03), (-9.6, .03)], 'tappeto', larga=19.2).luce(1.4))
    for sd in (1, -1): R.add(fianco(556, 722, sd * 10.4, Y, 'legno', le)); R.add(nastro(556, 722, [(sd * 10.4 + .8, -.25), (sd * 10.4 + .8, .30), (sd * 10.4 - .8, .30), (sd * 10.4 - .8, -.1)][::1], 'legno', le))
    R.add(nastro(722, 1006, [(8.8, .03), (-8.8, .03)], 'tappeto', larga=17.6).luce(1.6))
    R.luce('punto', (-176, Y + 34, 381), CALDO, 2600, 3)
    # ---- the table
    R.add(lastra(X - LT, X + LT, ZT0, ZT1, YT - .04, 'lino').luce(1.7)); d = 6.4; c = [(X - LT, YT - .04, ZT0), (X - LT, YT - .04, ZT1), (X + LT, YT - .04, ZT1), (X + LT, YT - .04, ZT0)]
    for i in range(4): R.add(tende_lungo(c[(i + 1) % 4], c[i], d, 4.6, 'lino', (.97, .96, .94)))
    for z in np.linspace(ZT0 + 14, ZT1 - 14, 7):
        for sx in (-1, 1): R.add(tornio([(1.5, 0), (1.9, 1), (1.2, 2.4), (1.0, 6), (1.9, 9), (1.3, 11), (1.6, 14.5)], 10, 'legno', le).luce('v'), T(X + sx * 9, Y, z))
    posti = []; Z = np.arange(ZT0 + 12, ZT1 - 16, 14.4); s1, s2 = sedia((.30, .055, .075), alta=1.33), 0
    for i, z in enumerate(Z):
        for sd in (1, -1): Q = T(X + sd * LT, YT, z) @ RY(-sd * PI / 2); R.ripeti('coperto%d' % ((i + (sd > 0)) % 2), coperto((i + (sd > 0)) % 2), Q); R.ripeti('sedia', s1, T(X + sd * (LT + 4.2), Y, z) @ RY(-sd * PI / 2)); posti.append([round(float(X + sd * (LT + 3.0)), 2), round(Y + 9.2 * 1.33 + .9, 2), round(float(z), 2), sd])
        if i == len(Z) - 1: break
        for sd in (1, -1):
            k = (i + (1 if sd < 0 else 0)) % 4; q = T(X + sd * 10.4, YT, z + 7.2)
            if k == 0: K, L = candelabro(4, 9.5); R.ripeti('candelabro', K, q @ RY(i)); R.luce('punto', (X + sd * 10.4, YT + 9.4, z + 7.2), FIAMMA, 1000, 1.2)
            elif k == 1: R.ripeti('fiori', fiori(2.3, seme=3), q @ RY(i * 1.7))
            elif k == 2: R.ripeti('frutta', frutta(2.3, 1), q @ RY(i * 2.1))
            else: R.ripeti('bottiglie', bottiglia().t(T(-1.1, 0, -.6)) + bottiglia(6.9, c=(.10, .03, .02), et=(.62, .52, .36)).t(T(1.0, 0, .8)) + (candela(4.2, .5) + piatto(1.2, ARGENTO).mat('metallo')).t(T(0, 0, -3.2)), q @ RY(i))
    # ---- the trolley that joins the table to the doors
    for sd in (1, -1): R.add(nastro(1008, 1046, [(sd * 10.8 + .4, -.1), (sd * 10.8 + .4, .5), (sd * 10.8 - .4, .5), (sd * 10.8 - .4, -.1)], 'metallo', ARGENTO)); R.add(fianco(1008, 1046, sd * 10.6, YT - 2.4, 'metallo', ARGENTO).luce('v'))
    R.add(nastro(1008, 1046, [(10.6, 0), (-10.6, 0)], 'lino').luce(1.4))
    for s in (1010, 1044):
        for u in (-10, 10): p = su(s, u); R.add(V_(tubo([(p[0], Y + 2.4, p[2]), (p[0], p[1], p[2])], .5, 8, 'metallo', ARGENTO)) + V_(cerchio(1.7, .5, 16, 'opaco', (.04, .04, .04)).t(T(p[0], Y + 2.2, p[2]) @ RY(PI / 2))))
    # ---- chandeliers
    R.luce('area', (X, TOP - 6, 580), CALDO, 60000, dir=(0, -1, 0), w=100, h=480)
    lamp = []
    for z in (392, 470, 556, 642, 728, 806): K, L = lampadario(12.5, 10, 2, ORO, 22); R.ripeti('lampadario', K, T(X, TOP - 22, z)); R.luce('punto', (X, TOP - 30, z), CALDO, 52000, 6.5); R.luce('punto', (X, TOP - 14, z), CALDO, 9000, 3); lamp.append([X, TOP - 34, z])
    R.dati.update(posti=posti, lampadari=lamp); R.box = [X - W, Y, Z0, X + W, TOP, Z1]; R.sa, R.sp = 500, 12; R.sonde = [su(s, 0, 1.8) for s in range(500, 1056, 12)]; R.pano = [(X, YT + 5, 640)]
    R.viste = [(545, 'tutto'), (640, 'tutto'), (760, 'tutto'), (900, 'm'), (930, 'tutto')]; R.k = .9; R.forza = .85; return R
