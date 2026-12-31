# The secret slide from the pantry, a trough of polished wood inside a stone tunnel, and the cellar at its foot: three vaulted aisles, great barrels (one is to be driven through), bottles, lanterns, cobwebs.
from mobili import *
from s_cucina import pane, formaggio, GHISA, COTTO
from losco import laboratorio, congiura
MATT, PIE, ROV = (.54, .46, .42), (.57, .55, .53), (.50, .42, .33)
CX0, CX1, CZ0, CZ1, CY, IMP, CIMA = 300, 488, 903, 1132, 8, 38, 60
def botte(r=11, l=26, testa=True): # a barrel lying along z, its head towards +z
    n = 9; pr = [(r * (.80 + .20 * (1 - (2 * i / n - 1) ** 2)), l * (i / n - .5)) for i in range(n + 1)]; R = tornio(pr, 26, 'legno_c', ROV, 180).t(RX(PI / 2))
    for k in (-.47, -.36, -.17, .17, .36, .47): a = r * (.80 + .20 * (1 - (2 * k) ** 2)); R += tornio([(a + .10, l * k - .75), (a + .30, l * k - .6), (a + .30, l * k + .6), (a + .10, l * k + .75)], 26, 'metallo', (.16, .15, .15), 60).t(RX(PI / 2))
    if testa: a = r * .80; q = tornio([(a, l * .5), (a * .955, l * .5), (a * .945, l * .5 - 1.3), (.02, l * .5 - 1.3)], 26, 'legno_c', (.58, .50, .41), 40); R += q.t(RX(PI / 2)) + cubo(a * 1.8, a * .30, .7, 'legno_c', (.45, .37, .29), 'XxYyZ', .12).t(T(0, -a * .15, l * .5 - 1.2)) + tornio([(.9, 0), (.7, 2.2), (.5, 2.3), (.02, 2.3)], 10, 'metallo', OTTONE).t(T(0, -a * .62, l * .5 - 1.3) @ RX(PI / 2)) + cubo(.5, 1.6, .5, 'metallo', OTTONE, 'XxYZz').t(T(0, -a * .62 + .3, l * .5 + .5))
    return V_(R)
def culla(r=11, l=22): return V_(Pz(q for z in (-l * .32, l * .32) for q in cubo(r * 1.7, r * .34, 2.2, 'legno', (.42, .30, .22), 'XxYZz', .2).t(T(0, 0, z)) + cubo(2.6, r * .62, 2.2, 'legno', (.42, .30, .22), 'XxYZz', .2).t(T(r * .72, 0, z)) + cubo(2.6, r * .62, 2.2, 'legno', (.42, .30, .22), 'XxYZz', .2).t(T(-r * .72, 0, z))))
def fondo_bottiglia(c): return V_(tornio([(.95, -3), (.98, .3), (.90, .55), (.5, .5), (.02, .2)], 9, 'liscio', c, 50).t(RX(PI / 2)))
def lanterna(h=9): # an iron lantern with a candle inside, hung at y = 0
    f = (.10, .10, .105); R = tubo([(0, 0, 0), (0, -h, 0)], .16, 5, 'metallo', f, False) + cerchio(.8, .16, 12, 'metallo', f, 5).t(T(0, -h - .6, 0)) + tornio([(2.5, -h - 3.0), (1.6, -h - 1.8), (.3, -h - 1.2), (.02, -h - 1.2)], 6, 'metallo', f, 20) + tornio([(1.9, -h - 9.4), (2.4, -h - 9.2), (2.4, -h - 8.6), (.02, -h - 8.6)], 6, 'metallo', f, 20)
    for i in range(6): a = i * PI / 3; R += tubo([(math.sin(a) * 2.2, -h - 3.0, math.cos(a) * 2.2), (math.sin(a) * 2.1, -h - 8.7, math.cos(a) * 2.1)], .2, 5, 'metallo', f, False)
    return V_(R) + candela(3.2, .6).t(T(0, -h - 8.6, 0))
def torcia(): # a torch in its iron ring, on a wall
    R = V_(tubo([(0, 0, 0), (0, -1.6, 2.6), (0, .6, 3.6)], .34, 7, 'metallo', (.10, .10, .105)) + cerchio(1.1, .26, 14, 'metallo', (.10, .10, .105), 6).t(T(0, 1.0, 3.7) @ RX(PI / 2)) + tornio([(.4, -4.6), (.7, 0), (1.2, 3.2), (1.3, 4.0), (.02, 4.1)], 10, 'legno', (.40, .28, .20)).t(T(0, .6, 3.7)))
    return R + Pz(q for a, k in ((0, 3.4), (2.1, 2.6), (4.2, 2.8)) for q in fiamma(k).t(T(math.sin(a) * .5, 4.0, 3.7 + math.cos(a) * .5)))
def ragnatela(r=12, a0=0, a1=PI / 2, raggi=7, giri=7, seme=1): # a cobweb in a corner of the plane z = 0, from the point 0
    g = np.random.default_rng(seme); A = np.linspace(a0, a1, raggi); L = [r * (.82 + .3 * g.random()) for _ in A]; R = Pz(); f = (.66, .66, .68)
    def filo(p, q, w=.055): p, q = np.array(p, float), np.array(q, float); d = q - p; n = np.array([-d[1], d[0], 0]) / max(1e-6, np.linalg.norm(d)) * w; return pelle([[p - n, q - n], [p + n, q + n]], 'opaco', f)
    for a, l in zip(A, L): R += filo((0, 0, 0), (math.cos(a) * l, math.sin(a) * l, 0), .07)
    for k in range(1, giri + 1):
        for i in range(raggi - 1): t = (k / (giri + .6)) ** 1.1; p = [np.array([math.cos(A[j]) * L[j] * t, math.sin(A[j]) * L[j] * t, 0]) for j in (i, i + 1)]; m = (p[0] + p[1]) / 2 * .93; R += filo(p[0], m) + filo(m, p[1])
    return V_(R)
def cassa(w=11, h=8, d=8): # a crate of boards with bottles in straw
    R = Pz(q for y in (0, 2.8, 5.6) for q in cubo(w, 2.3, d, 'assi', (.72, .56, .40), 'XxZz', .1).t(T(0, y, 0))) + Pz(q for sx in (1, -1) for sz in (1, -1) for q in cubo(1.2, h, 1.2, 'legno', (.50, .36, .26), 'XxYZz').t(T(sx * (w / 2 - .4), 0, sz * (d / 2 - .4)))) + piano((-w / 2 + .3, h * .72, d / 2 - .3), (w - .6, 0, 0), (0, 0, -d + .6), 'opaco', (.62, .48, .22)); R = V_(R)
    for x in (-3.2, 0, 3.2):
        for z in (-1.7, 1.7): R += bottiglia(6.2, .95, ((.03, .10, .04), (.12, .04, .02))[(x > 0) != (z > 0)]).t(T(x, h * .5, z))
    return R
def cantina():
    R = Stanza('cantina', 3.4, 1024); le = (.52, .38, .28); g = np.random.default_rng(5)
    # ---- the slide: a trough of polished boards between two rails, in a tunnel that goes down with it
    pr = [(10.6, 6.2), (10.0, 6.4), (9.3, 5.4), (8.7, 3.2), (7.6, 1.3), (5.8, .35), (3.6, 0), (0, 0), (-3.6, 0), (-5.8, .35), (-7.6, 1.3), (-8.7, 3.2), (-9.3, 5.4), (-10.0, 6.4), (-10.6, 6.2)]
    q = nastro(1577, 1778, pr, 'assi', (.86, .79, .71)); [setattr(p, 'uv', p.uv[:, ::-1]) for p in q]; R.add(q.luce(1.3)) # boards that run down with the road; ss_ = np.arange(1574, 1790, 6.0)
    arco = [(13.4, -3), (13.4, 13), (12.6, 18), (10.0, 22.4), (5.6, 25.4), (0, 26.6), (-5.6, 25.4), (-10.0, 22.4), (-12.6, 18), (-13.4, 13), (-13.4, -3)]
    def tunnel(s0, s1, pr, mat, c, passo=6): ss = np.linspace(s0, s1, max(2, int(round((s1 - s0) / passo)) + 1)); P = np.array([[su(s, u, y) for u, y in pr] for s in ss]); q = pelle(P[::-1], mat, c); return q
    R.add(tunnel(1589, 1758, arco, 'pietra', PIE).luce(.8))
    for s in np.arange(1614, 1758, 24): # ribs of brick, and a lantern under each second one
        R.add(tunnel(s - 1.6, s + 1.6, [(u * .925, y if y < 0 else y * .955) for u, y in arco], 'pietra', MATT, 3.2).luce('v'));
        for d in (-1.6, 1.6): A = np.array([[su(s + d, u * k, y if y < 0 else y * (.955 if k < .93 else 1)) for u, y in arco] for k in (.925, 1.0)]); R.add(V_(pelle(A if d > 0 else A[::-1], 'pietra', MATT)))
    la = lanterna(3)
    for s in np.arange(1602, 1758, 24): p = su(s, 0, 25.4); R.ripeti('lanterna', la, T(*p)); R.luce('punto', p - (0, 9.4, 0), FIAMMA, 11000, 1.0)
    # ---- the cellar: floor, walls, three aisles of vaults on stone pillars
    R.add(lastra(CX0, CX1, CZ0, CZ1, CY, 'lastre', (.52, .49, .46))); A, B, C, D = (CX0, CZ0), (CX0, CZ1), (CX1, CZ1), (CX1, CZ0); us = 427.5 - CX0
    for a, b, bu in ((A, B, [(1085 - CZ0 - 13.6, 1085 - CZ0 + 13.6, CY, CY + 33)]), (B, C, []), (C, D, []), (D, A, [(CX1 - 429 - 15, CX1 - 429 + 15, CY, CY + 30)])): R.add(muro(a, b, CY, CIMA + 2, bu, 'pietra', PIE, 4, 'pietra', PIE))
    NX = [(CX0, 366), (366, 488)]; PZ_ = [CZ0, 960, 1017, 1074, CZ1]
    def volta(x0, x1, z0, z1): # a barrel along z between two pillars rows, cut in boards of light
        n = 12; t = np.linspace(0, PI, n + 1); m = (x0 + x1) / 2; w = (x1 - x0) / 2; return pelle([[(m - math.cos(a) * w, IMP + math.sin(a) ** .8 * (CIMA - IMP), z) for a in t] for z in (z0, z1)], 'pietra', MATT)
    for x0, x1 in NX:
        for z0, z1 in zip(PZ_, PZ_[1:]): R.add(volta(x0, x1, z0, z1))
        for z in PZ_: # an arch of cut stones under the vault at every pillar
            n = 12; t = np.linspace(0, PI, n + 1); m = (x0 + x1) / 2; w = (x1 - x0) / 2; f = lambda k, zz: [(m - math.cos(a) * w * k, IMP + math.sin(a) ** .8 * (CIMA - IMP) * k, zz) for a in t]; R.add(V_(pelle([f(.945, z - 2.6), f(.945, z + 2.6)], 'pietra', PIE) + pelle([f(1.0, z - 2.6), f(.945, z - 2.6)], 'pietra', PIE) + pelle([f(.945, z + 2.6), f(1.0, z + 2.6)], 'pietra', PIE)))
    for z in PZ_[1:-1]:
        R.add(cubo(9, IMP - CY - 3, 9, 'pietra', PIE, 'XxZz', .6).t(T(366, CY, z)) + cubo(11.5, 3.4, 11.5, 'pietra', PIE, 'XxYyZz', .5).t(T(366, IMP - 3.4, z)) + cubo(11.5, 3, 11.5, 'pietra', PIE, 'XxYZz', .5).t(T(366, CY, z)))
        for x, s in ((CX0, 1), (CX1, -1)): R.add(cubo(5, IMP - CY - 3, 8, 'pietra', PIE, 'XxZz', .4).t(T(x + s * 2, CY, z)) + cubo(7, 3.4, 10.5, 'pietra', PIE, 'XxYyZz', .4).t(T(x + s * 2, IMP - 3.4, z)))
    # ---- the way of the karts: worn planks between two rails of iron
    R.add(nastro(1772, 2040, [(10.4, .10), (-10.4, .10)], 'assi', (.74, .68, .61)).luce(1.35))
    for sd in (1, -1): R.add(V_(nastro(1782, 2036, [(sd * 10.6 + .35, .0), (sd * 10.6 + .35, .5), (sd * 10.6 - .35, .5), (sd * 10.6 - .35, .0)], 'metallo', (.24, .22, .21))))
    # ---- the barrel to drive through
    s = 1966; r = 16.6; l = 44; q = su(s, 0); M = T(q[0], CY + 10.6, q[2]) @ RY(via(s)[3]); n = 10; pr2 = [(r * (.86 + .14 * (1 - (2 * i / n - 1) ** 2)), l * (i / n - .5)) for i in range(n + 1)]
    R.add(V_(tornio(pr2, 34, 'legno_c', ROV, 180).t(RX(PI / 2))), M); w = tornio([(a - 1.1, y) for a, y in pr2], 34, 'legno_c', (.53, .45, .36), 180); [setattr(p, 'f', p.f[:, ::-1]) for p in w]; R.add(V_(w.t(RX(PI / 2))), M)
    for sd in (1, -1): a = pr2[0][0]; k = pelle([[(math.sin(t) * (a - 1.1 * j), math.cos(t) * (a - 1.1 * j), sd * l / 2) for t in np.linspace(0, 2 * PI, 35)] for j in (0, 1)], 'legno_c', (.60, .52, .43)); [setattr(p, 'f', p.f[:, ::-1]) for p in (k if sd > 0 else [])]; R.add(V_(k), M)
    for k in (-.485, -.40, -.26, -.09, .09, .26, .40, .485): a = r * (.86 + .14 * (1 - (2 * k) ** 2)); R.add(V_(tornio([(a + .05, l * k - 1.1), (a + .42, l * k - .9), (a + .42, l * k + .9), (a + .05, l * k + 1.1)], 34, 'metallo', (.22, .20, .19), 60).t(RX(PI / 2))), M)
    for sd in (1, -1): R.add(cubo(3.2, 9, 4, 'legno', (.42, .30, .22), 'XxYZz', .3).t(T(sd * 15.4, -10.6, 14)) + cubo(3.2, 9, 4, 'legno', (.42, .30, .22), 'XxYZz', .3).t(T(sd * 15.4, -10.6, -14)), M)
    # ---- barrels along the outer walls, small ones upright, crates, a table for the tasting
    bo, cu = botte(11, 26), culla(11, 22)
    for i, s in enumerate((1802, 1826.5, 1851)): h = via(s); p = su(s, -30); a = PI; R.ripeti('botte', bo, T(p[0], CY + 14.0, 1117) @ RY(a)); R.ripeti('culla', cu, T(p[0], CY, 1117) @ RY(a))
    for z in (1000, 976, 952, 928): R.ripeti('botte', bo, T(474, CY + 14.0, z) @ RY(-PI / 2)); R.ripeti('culla', cu, T(474, CY, z) @ RY(-PI / 2))
    for x, z, a in ((322, 1052, PI / 2), (322, 1026, PI / 2), (322, 1000, PI / 2)): R.ripeti('botte', bo, T(x - 6, CY + 14.0, z) @ RY(a)); R.ripeti('culla', cu, T(x - 6, CY, z) @ RY(a))
    pic = V_(botte(6.6, 17, True)).t(RX(-PI / 2));
    for x, z in ((404, 1040), (412, 1026), (398, 1020), (416, 972), (418, 954)): R.ripeti('barile', pic, T(x, CY + 8.5, z) @ RY(x))
    ca = cassa()
    for x, z, y, a in ((394, 1056, 0, .3), (382, 1046, 0, 1.2), (384, 1050, 8, .8), (404, 958, 0, .2), (400, 944, 0, 1.1), (350, 1108, 0, .1), (338, 1110, 0, -.2), (344, 1109, 8, .3), (462, 1020, 0, .4)): R.ripeti('cassa', ca, T(x, CY + y, z) @ RY(a))
    # ---- racks of bottles on the inner wall
    fb = [fondo_bottiglia((.03, .11, .05)), fondo_bottiglia((.14, .05, .03))]
    def rastrelliera(M, w, h, nx, ny):
        R.add(cubo(w + 2, 1.2, 6, 'legno', le, 'XxYZ').t(T(0, 0, 3)) + cubo(w + 2, 1.4, 6.6, 'legno', le, 'XxYyZ').t(T(0, h, 3.3)), M); dx, dy = w / nx, (h - 1.4) / ny
        R.add(V_(Pz(q for i in range(nx + 1) for q in piano((-w / 2 + i * dx - .3, 1.2, 6), (.6, 0, 0), (0, h - 1.2, 0), 'legno', le)) + Pz(q for j in range(1, ny + 1) for q in piano((-w / 2, 1.0 + j * dy - .3, 6.02), (w, 0, 0), (0, .55, 0), 'legno', le))) + piano((-w / 2, 1, 1.0), (w, 0, 0), (0, h, 0), 'opaco', (.05, .04, .035)), M)
        for i in range(nx):
            for j in range(ny):
                if g.random() < .86: R.ripeti('fondo%d' % (g.random() < .35), fb[0] if True else 0, M @ T(-w / 2 + (i + .5) * dx, 1.3 + (j + .5) * dy, 5.2 + g.random() * .5))
    R.rip.pop('fondo1', None); R.ripeti('fondo1', fb[1])
    rastrelliera(lungo(A, B, 18, CY), 30, 26, 10, 9); rastrelliera(lungo(A, B, 54, CY), 30, 26, 10, 9); rastrelliera(lungo(D, A, 100, CY), 34, 26, 11, 9)
    tv = T(340, CY, 1020); R.add(cubo(26, 1.6, 17, 'assi', (.70, .56, .42), 'XxYyZz', .2).t(T(0, 14, 0)) + V_(Pz(q for sx in (1, -1) for sz in (1, -1) for q in cubo(2, 14, 2, 'legno', le, 'XxZz').t(T(sx * 11, 0, sz * 6.5)))), tv); K, L = candelabro(3, 8, (.62, .60, .56)); R.add(K, tv @ T(-6, 15.6, 0)); R.luce('punto', (334, CY + 25, 1020), FIAMMA, 3400, 1.0); R.add(formaggio(3.4, 2.6).t(T(4, 15.6, 2)) + pane().t(T(3, 15.6, -4) @ RY(1.2)) + bottiglia(6.6, 1.0).t(T(-1, 15.6, 3)) + calice(4.6, .95).t(T(9.6, 15.6, -1)) + calice(4.6, .95).t(T(-9.8, 15.6, 3.6)), tv)
    # ---- in front of the slide: the laboratory of poisons on the far wall, and the small table of the two who plot
    R.dati = laboratorio(R, lungo(C, D, CZ1 - 1074, CY)); R.dati['cospiratori'] = congiura(R, T(438, CY, 1106) @ RY(-PI / 2 - .12))
    # ---- lanterns from the vaults, torches at the door of the passage, cobwebs, a small window with the storm
    for s, u in ((1796, 0), (1836, 0), (1878, 0), (1918, 0), (2008, 0)): p = su(s, u); y = CIMA - 3; R.ripeti('lanterna', la, T(p[0], y, p[2])); R.luce('punto', (p[0], y - 9.4, p[2]), FIAMMA, 34000, 1.6)
    for x, z in ((333, 1060), (333, 984), (333, 930), (392, 994)): R.ripeti('lanterna', la, T(x, CIMA - 3, z)); R.luce('punto', (x, CIMA - 12.4, z), FIAMMA, 16000, 1.4)
    q = su(1966, 0); R.luce('punto', (q[0], CY + 22, q[2]), CALDO, 6000, 1.6)
    to = torcia()
    for x in (429 - 21, 429 + 21): P = lungo(D, A, CX1 - x, CY + 20); R.ripeti('torcia', to, P); R.luce('punto', (P @ np.array([0, 7, 6, 1]))[:3], 0xff8a3a, 15000, 1.6)
    for a, b, x in ((C, D, 176), (A, B, 90)): P = lungo(a, b, x, CY + 24); R.ripeti('torcia', to, P); R.luce('punto', (P @ np.array([0, 7, 6, 1]))[:3], 0xff8a3a, 13000, 1.6)
    R.add(stipite(30, 30, c=le), lungo(D, A, CX1 - 429, CY))
    for M, r, a in ((lungo(A, B, CZ1 - CZ0, CIMA - 14, .5), 15, (PI, 1.5 * PI)), (lungo(D, A, CX1 - 429 + 15.5, CY + 29.5, 1.6), 11, (PI, 1.5 * PI)), (lungo(D, A, CX1 - 429 - 15.5, CY + 29.5, 1.6), 9, (1.5 * PI, 2 * PI)), (lungo(C, D, 2, CY + 46, .6), 15, (1.5 * PI, 2 * PI)), (T(366 + 5.8, IMP - 3.6, 1017), 12, (1.5 * PI, 2 * PI))): R.add(ragnatela(r, *a, seme=int(r * 7)), M)
    P = lungo(C, D, CZ1 - 1024, CY + 38); R.add(V_(finestra(22, 12, 5, 1, c=(.30, .28, .26))), P); R.luce('area', (CX1 + 3, CY + 45, 1024), (.8, .9, 1), 9000, g='m', dir=(-1, -.5, 0), w=11, h=22); R.luce('sole', (900, 500, 1024), (1, 1, 1), 5.0, r=.03, g='m', dir=(-1, -.62, .05))
    R.luce('area', (400, CIMA - 6, 1010), CALDO, 26000, dir=(0, -1, 0), w=130, h=150)
    R.box = [CX0, CY, CZ0, CX1, CIMA, CZ1]; R.sa, R.sp = 1568, 12; R.sonde = [su(s, 0, 1.8) for s in range(1568, 2050, 12)]; R.pano = [(418, CY + 14, 1030)]
    R.viste = [(1590, 'tutto'), (1690, 'tutto'), (1790, 'tutto'), (1862, 'tutto'), (1915, 'tutto'), (1995, 'tutto')]; R.k = .9; R.forza = 1.4; return R
