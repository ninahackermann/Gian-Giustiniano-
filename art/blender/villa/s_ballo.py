# The ball room, where the culprit is found out: white and gold, mirrors that show the room, great windows at the end where the storm turns into dawn, three golden arches for the three suspects, and the nest on its velvet cushion.
from mobili import *
from s_soffitta import gabbia
X0, X1, Z0, Z1, Y, TOP, XC = -65, 63, 446, 1012, 80, 194, -1; CR, OR_, ROS = (.90, .85, .74), (.86, .68, .36), (.42, .06, .08)
def arco_f(w, h, n=14): # the outline of an opening with a round top, from its left foot to its right foot (width w, height h in all)
    r = w / 2; return [(-r, 0)] + [(-math.cos(a) * r, h - r + math.sin(a) * r) for a in np.linspace(0, PI, n + 1)] + [(r, 0)]
def lastra_f(w, h, z, mat, c=(1, 1, 1), n=14): # a pane that fills an opening with a round top
    t = np.linspace(0, PI, n + 1); y = h - w / 2; return piano((-w / 2, 0, z), (w, 0, 0), (0, y, 0), mat, c) + pelle([[(math.cos(a) * w / 2, y + math.sin(a) * w / 2, z) for a in t], [(math.cos(a) * w * .02, y, z) for a in t]], mat, c)
def finestrona(w, h, nx=3, ny=7, c=(.92, .88, .78)): # a great window with a round top: frame, bars, glass lit by the sky; in the plane z = 0, foot at y = 0
    P = arco_f(w, h, 18); n = len(P); V = lastra_f(w * .985, h * .992, .1, 'liscio').luce(NOTTE_(.34))
    R = tubo([(x, y, .8) for x, y in P], .9, 7, 'legno_c', c) + Pz(q for i in range(1, nx) for q in cubo(.8, h - w / 2 + math.sqrt(max(0, (w / 2) ** 2 - (w * (i / nx - .5)) ** 2)), .8, 'legno_c', c, 'XxZ').t(T(w * (i / nx - .5), 0, .5))) + Pz(q for j in range(1, ny) for q in cubo(w, .6, .7, 'legno_c', c, 'YyZ').t(T(0, (h - w / 2) * j / (ny - 1), .5)))
    return V + V_(R)
def cornice_arco(w, h, pr, mat, c): # a moulding round an opening with a round top; profile [(from the edge outwards, height towards us)]
    P = np.array(arco_f(w, h, 18)); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; N = np.stack([-d[:, 1], d[:, 0]], 1); N[0], N[-1] = (-1, 0), (1, 0); return pelle(np.array([[(p[0] + q[0] * o, p[1] + q[1] * o, z) for p, q in zip(P, N)] for o, z in pr]), mat, c)
PROF = [(0, 0), (.1, 1.0), (.9, 1.5), (1.3, .9), (2.0, 1.2), (2.7, 2.2), (3.3, 1.9), (3.5, 0)]
def paletto(): return V_(tornio([(1.9, 0), (1.9, .4), (.5, .9), (.42, 1.4), (.42, 8.0), (.8, 8.4), (.95, 9.0), (.6, 9.6), (.02, 9.9)], 14, 'metallo', ORO, 45))
def cordone(l): t = np.linspace(-1, 1, 11); return V_(tubo([(0, 7.9 - 2.6 * (1 - x * x), x * l / 2) for x in t], .55, 7, 'velluto', ROS, False))
def divano(c=ROS): return cubo(27, 4.4, 10, 'velluto', c, 'XxYZz', .6).luce('v').t(T(0, 2, 0)) + cuscino(12, 2.6, 8.6, c).t(T(-6.3, 6.2, .5)) + cuscino(12, 2.6, 8.6, c).t(T(6.3, 6.2, .5)) + cuscino(26, 12, 2.6, c, n=9).t(T(0, 12.4, -4.6) @ RX(-.12)) + V_(tubo([(-14, 9, 4), (-14, 13, 0), (-13, 19.4, -5), (0, 21.8, -5.6), (13, 19.4, -5), (14, 13, 0), (14, 9, 4)], .7, 8, 'metallo', OR_) + Pz(q for sx in (1, -1) for sz in (1, -1) for q in tornio([(.4, 0), (.8, 2.1)], 8, 'metallo', OR_).t(T(sx * 12, 0, sz * 4))))
def pianta(seme=1): # an orange tree in a white pot
    g = np.random.default_rng(seme); R = V_(tornio([(3.4, 0), (3.8, .5), (4.6, 6.4), (5.2, 6.8), (5.2, 7.8), (4.4, 7.8), (.02, 7.2)], 18, 'liscio', (.88, .85, .78), 40) + tubo([(0, 7, 0), (.3, 13, .2), (0, 18, 0)], .55, 7, 'legno', (.50, .40, .30)))
    for i in range(80): a, b = g.uniform(0, 6.28), math.acos(g.uniform(-1, 1)); r = 7.0 * g.uniform(.72, 1); R += V_(foglia(3.0, 1.0, (.05 + .05 * g.random(), .19 + .10 * g.random(), .05)).t(T(math.sin(b) * math.sin(a) * r, 23 + math.cos(b) * r, math.sin(b) * math.cos(a) * r) @ RY(a) @ RX(b - PI / 2)))
    for i in range(9): a, b = g.uniform(0, 6.28), g.uniform(.6, 2.3); R += V_(sfera(.95, 9, 6, 'liscio', (.90, .42, .06)).t(T(math.sin(b) * math.sin(a) * 6.8, 23 + math.cos(b) * 6.8, math.sin(b) * math.cos(a) * 6.8)))
    return R
def tre_archi(): # the three golden arches: 28.8 wide, one lane each; their frames wait for the portraits. Front towards +z
    H, w, h, P = 25, 8.2, 10.6, 9.6; R = Pz(); n = 14; cc = (.88, .80, .64)
    for i in (-1, 0, 1):
        x = i * P; A = arco_f(w, h, n); top = [(x + (k / (len(A) - 1) - .5) * P, H) for k in range(len(A))]; top[0], top[-1] = (x - P / 2, 0), (x + P / 2, 0); top = [(x - P / 2, 0), (x - P / 2, H * .5), *[(x - P / 2 + P * k / (len(A) - 5), H) for k in range(len(A) - 4)], (x + P / 2, H * .5), (x + P / 2, 0)]
        for z, inv in ((1.3, 1), (-1.3, -1)): q = pelle([[(x + a, b, z) for a, b in A], [(a, b, z) for a, b in top]], 'intonaco', cc); [setattr(p, 'f', p.f[:, ::-1]) for p in (q if inv < 0 else [])]; R += q.luce('v')
        q = pelle([[(x + a, b, z) for a, b in A] for z in (-1.3, 1.3)], 'intonaco', cc); R += q.luce('v'); R += V_(cornice_arco(w, h, [(0, 0), (.1, .4), (.55, .5), (.8, 0)], 'metallo', OR_).t(T(x, 0, 1.3))); R += V_(cornicetta(7.2, 8.8, [(a * .36, b * .5) for a, b in CORN], 'metallo', OR_).t(T(x, 17.4, 1.34)))
    for x in (-1.5 * P, -.5 * P, .5 * P, 1.5 * P): R += V_(tornio([(1.1, 0), (1.15, .5), (.8, 1.0), (.72, 9.6), (.95, 10.2), (1.2, 10.8), (1.2, 11.3), (.02, 11.3)], 14, 'marmo', (.88, .84, .76), 40).t(T(x, 0, 1.9)) + sfera(1.0, 12, 8, 'metallo', OR_).t(T(x, H + 2.6, 0)))
    return R + V_(cubo(3 * P + 2.4, 1.8, 4.4, 'metallo', OR_, 'XxYyZz', .4).t(T(0, H, 0)) + Pz(q for sd in (1, -1) for q in cubo(1.0, H, 2.6, 'intonaco', cc, 'XxZz').t(T(sd * (1.5 * P + .4), 0, 0))))
def ballo():
    R = Stanza('ballo', 2.4, 1024); A, B, C, D = (X0, Z0), (X0, Z1), (X1, Z1), (X1, Z0); LW = X1 - X0
    R.add(lastra(X0, X1, Z0, Z1, Y, 'scacchi', (.94, .92, .88))); R.add(cassettoni(X0, X1, Z0, Z1, TOP, 42, c=CR, alto=5, largo=4.4, fondo='intonaco', cf=(.86, .76, .56)))
    R.add(piano((-19.6, Y + .03, Z0 + .2), (39.2, 0, 0), (0, 0, 441.7 - Z0 - .2), 'marmo', (.40, .15, .12), 4, 1).luce(1.2)) # the threshold between the great hall and this room: seen from the flight there was a black slit
    # ---- the two long walls: windows on one side, mirrors on the other, one by one; pilasters and lamps between them
    with grosso(.6):
        fi_ = finestrona(22, 72) + V_(cornice_arco(22, 72, PROF, 'metallo', OR_)) + tenda(9, 76, 1, c=ROS).t(T(-17, -6, 2.4)) + tenda(9, 76, -1, c=ROS).t(T(17, -6, 2.4)); Q = arco_f(20, 66, 18); q = lastra_f(20, 66, .3, 'specchio', (.92, .93, .92)); sp_ = V_(q + cornice_arco(20, 66, PROF, 'metallo', OR_)) + tavolino(6, 13, 'legno_c', (.92, .86, .74)).luce('v').t(T(0, -16, 6)) + fiori(3.2, ((.86, .80, .70), (.80, .50, .48), (.62, .08, .12)), 6.4, 5, ORO).t(T(0, -3, 6))
    BY = 47; n = int((Z1 - Z0) / BY); of = ((Z1 - Z0) - n * BY) / 2; ap_, _ = applique(ORO, 2)
    for a, b, k0 in ((A, B, 0), (C, D, 1)):
        wi = [(of + (i + .5) * BY - 11, of + (i + .5) * BY + 11, Y + 15, Y + 88) for i in range(n) if (i + k0) % 2 == 0]; R.add(muro(a, b, Y, TOP, [], 'intonaco', CR)); R.add(boiserie(a, b, Y, 13, 11.7, [], 'legno_c', (.90, .86, .76))); R.add(modanatura(a, b, TOP - 11.7, CIMASA, 'metallo', OR_, [], 6)); R.add(modanatura(a, b, TOP - 18, REGOLO, 'metallo', OR_))
        for i in range(n):
            x = of + (i + .5) * BY; P = lungo(a, b, x, Y + 16, .2)
            if (i + k0) % 2 == 0:
                R.ripeti('finestrona', fi_, P); R.luce('area', (P @ np.array([0, 36, 3, 1]))[:3], (.8, .9, 1), 14000, g='m', dir=(1 if a is A else -1, -.2, 0), w=20, h=66)
            else:
                R.ripeti('specchio', sp_, P)
        for i in range(n + 1):
            x = min(max(of + i * BY, 2.2), Z1 - Z0 - 2.2); P = lungo(a, b, x, Y); R.ripeti('lesena', V_(cubo(5.4, 3, 2.6, 'marmo', (.86, .82, .74), 'XxYZ', .3).t(T(0, 13, 1.3)) + cubo(4.2, TOP - 18 - Y - 24, 1.8, 'intonaco', (.94, .90, .82), 'XxZ', .3).t(T(0, 16, .9)) + cubo(6, 5, 3, 'metallo', OR_, 'XxyZ', .8).t(T(0, TOP - 18 - Y - 8, 1.5))), P)
            if 0 < i < n: Q = lungo(a, b, x, Y + 44, 1.8); R.ripeti('applique', ap_, Q @ S(1.5)); R.luce('punto', (Q @ np.array([0, 8, 6, 1]))[:3], FIAMMA, 7000, 1.4)
    # ---- the wall of the hall, behind; the end wall with three great windows
    R.add(muro(D, A, Y, TOP, [(X1 + 19, X1 + 19 + 0.01, Y, Y + .01)] if 0 else [(X1 - 18, X1 + 18, Y, Y + 46)], 'intonaco', CR, 3, 'legno_c', CR)); R.add(boiserie(D, A, Y, 13, 11.7, [(X1 - 18, X1 + 18, Y, Y + 46)], 'legno_c', (.90, .86, .76))); R.add(modanatura(D, A, TOP - 11.7, CIMASA, 'metallo', OR_, [], 6)); R.add(stipite(36, 46, 'metallo', OR_), lungo(D, A, X1, Y))
    R.add(muro(B, C, Y, TOP, [], 'intonaco', CR)); R.add(modanatura(B, C, TOP - 11.7, CIMASA, 'metallo', OR_, [], 6)); R.add(modanatura(B, C, TOP - 18, REGOLO, 'metallo', OR_)); R.add(boiserie(B, C, Y, 9, 11.7, [], 'legno_c', (.90, .86, .76)))
    for x, w, h in ((-1, 38, 88), (-42, 28, 74), (40, 28, 74)): P = lungo(B, C, x - X0, Y + 10, .2); R.add(finestrona(w, h, 5 if w > 30 else 4, 8) + V_(cornice_arco(w, h, PROF, 'metallo', OR_)), P); R.luce('area', (P @ np.array([0, h * .48, 3, 1]))[:3], (.8, .9, 1), 46000 if w > 30 else 26000, g='m', dir=(0, -.18, -1), w=w - 3, h=h - 8)
    for x in (-21, 19): P = lungo(B, C, x - X0, Y); R.add(tenda(12, 96, 1, c=ROS).t(T(-6, 6, 2.6)), P)
    R.luce('sole', (60, 500, 1600), (1, 1, 1), 7.0, r=.02, g='m', dir=(-.10, -.42, -1))
    # ---- the road: polished wood with golden threads, between velvet ropes
    R.add(nastro(3984, 4552, [(14.2, .06), (-14.2, .06)], 'parquet', (.74, .64, .54)).luce(1.5))
    for u in (14.4, -14.4, 11.6, -11.6): R.add(nastro(3984, 4552, [(u + .3, .10), (u - .3, .10)], 'metallo', OR_).luce('v'))
    pa_, co_ = paletto(), cordone(12)
    for sd in (1, -1):
        for s in np.arange(4002, 4336, 12): R.ripeti('paletto', pa_, T(*su(s, sd * 15.8))); (R.ripeti('cordone', co_, T(*su(s + 6, sd * 15.8))) if s < 4322 else None)
    # ---- along it: candelabra as tall as the guests, orange trees, sofas
    with grosso(.7): K, L = candelabro(6, 24, ORO, 4.6); pi_, di_ = pianta(3).t(np.eye(4), (.66, .70, .66)), divano()
    for i, s in enumerate(np.arange(4020, 4330, 38)):
        for sd in (1, -1):
            p = su(s, sd * 20); R.ripeti('candelabro', K, T(*p)); R.luce('punto', (p[0], Y + 27, p[2]), FIAMMA, 6500, 1.8); p = su(s + 19, sd * 21); R.ripeti('pianta', pi_, T(*p) @ RY(i * 1.7 + sd))
            if i % 2 == 0: R.ripeti('divano', di_, T(*su(s + 19, sd * 46)) @ RY(-sd * PI / 2))
    for x, z in ((-44, 850), (-44, 900), (44, 942), (-44, 950), (46, 900)): K2 = K; R.ripeti('candelabro', K, T(x, Y, z)); R.luce('punto', (x, Y + 27, z), FIAMMA, 6500, 1.8)
    # ---- the three arches, the cage that waits above them
    s = 4200; p = su(s, 0); R.add(tre_archi(), T(*p) @ RY(PI)); R.nodo('gabbia', gabbia(9, 22), (XC, TOP - 34, p[2] + 34)); R.luce('faro', (XC, TOP - 20, p[2] - 60), CALDO, 60000, 2.0, dir=(0, -.86, .62), spot=.7)
    # ---- the cushion of the nest, on a round step of marble
    q = su(4412, 26); R.add(tornio([(19, 0), (19, 1.2), (18.4, 1.6), (.02, 1.6)], 44, 'marmo', (.92, .89, .82), 40).luce(1.6), T(q[0], Y, q[2])); R.add(V_(tornio([(13.6, 1.6), (15.4, 2.2), (15.8, 3.4), (14.8, 4.6), (11, 5.2), (.02, 4.6)], 36, 'velluto', ROS, 180) + cerchio(15.8, .42, 40, 'metallo', ORO, 6).t(T(0, 3.4, 0) @ RX(PI / 2)) + Pz(z for i in range(8) for z in tornio([(.02, 0), (.9, .3), (.5, 2.0), (.7, 2.6), (.02, 3.2)], 8, 'metallo', ORO).t(T(math.sin(i * PI / 4 + .4) * 16.4, 1.4, math.cos(i * PI / 4 + .4) * 16.4)))), T(q[0], Y, q[2]))
    # ---- the chandeliers
    with grosso(.5): lp = lampadario(17, 11, 2, ORO, 30)[0]
    la = []
    for z in (512, 588, 664, 740, 816, 892, 960): R.ripeti('lampadario', lp, T(XC, TOP - 2, z)); R.luce('punto', (XC, TOP - 38, z), CALDO, 88000, 9); R.luce('punto', (XC, TOP - 14, z), CALDO, 16000, 4); la.append([XC, TOP - 38, z])
    R.luce('area', (XC, TOP - 7, 729), CALDO, 90000, dir=(0, -1, 0), w=110, h=540)
    R.box = [X0, Y, Z0, X1, TOP, Z1]; R.sa, R.sp = 3976, 12; R.sonde = [su(s, 0, 1.8) for s in range(3976, 4552, 12)]; R.pano = [(XC, Y + 14, 760)]; R.dati = dict(lampadari=la, archi=[round(float(v), 2) for v in su(4200, 0)], nido=[round(float(v), 2) for v in q])
    R.viste = [(3990, 'tutto'), (4100, 'tutto'), (4180, 'tutto'), (4290, 'tutto'), (4350, 'tutto'), ((-14, 90, 851), (25, 86, 873), 'tutto')]; R.k = .8; R.forza = .40; return R
