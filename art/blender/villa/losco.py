# Shady things: the laboratory of poisons and the table of the two who plot (cellar), the leaves of the trapdoor (pantry), the corner of the investigator (library).
from mobili import *
NERO, SUGHERO, CARTA = (.030, .026, .028), (.52, .35, .19), (.84, .78, .62)
VEL = {'verde': (.22, 1.0, .16), 'viola': (.62, .20, 1.0), 'ambra': (1.0, .52, .08), 'ciano': (.16, .90, .86), 'rosa': (1.0, .20, .42)} # the poisons shine by themselves
def tondo(r, x, y, z, c, sx=1, n=12, mat='opaco'): t = np.linspace(0, 2 * PI, n + 1); return pelle([[(x + math.cos(a) * r * sx * q, y + math.sin(a) * r * q, z) for a in t] for q in (1, .001)], mat, c)
def etichetta(w, h): # a black label with a skull and crossed bones
    k = min(w, h) / 2.5; b = (.88, .84, .70); R = piano((-w / 2, -h / 2, 0), (w, 0, 0), (0, h, 0), 'opaco', NERO)
    for a in (.52, -.52): R += piano((-1.0, -.13, 0), (2.0, 0, 0), (0, .26, 0), 'opaco', b).t(T(0, -.62 * k, .02 if a > 0 else .035) @ RZ(a) @ S(k))
    R += tondo(.62 * k, 0, .34 * k, .065, b) + piano((-.30 * k, -.36 * k, .05), (.60 * k, 0, 0), (0, .34 * k, 0), 'opaco', b)
    for x in (-.25, .25): R += tondo(.17 * k, x * k, .28 * k, .09, NERO, 1, 8)
    return R + tondo(.08 * k, 0, .02 * k, .09, NERO, 1, 6)
def veleno(tipo=0, col='verde', k=1.0, teschio=True): # a bottle: what is inside gives light, the glass above it is dark
    c = VEL[col]; v = tuple(.05 + .22 * np.array(c)); L = E_(c, 1.7); su_ = [(1.75, 7.4), (1.9, 6.4), (1.35, 9.6), (2.3, 6.0)][tipo % 4]; r, h = su_[0] * k, su_[1] * k
    if tipo % 4 == 0: R = V_(tornio([(r * .9, 0), (r, .25)], 14, 'liscio', v)) + tornio([(r, .25), (r, h * .46)], 14, 'liscio', c).luce(L) + V_(tornio([(r, h * .46), (r, h * .56), (r * .82, h * .66), (r * .36, h * .74), (r * .34, h * .90), (r * .5, h * .91), (r * .5, h * .95)], 14, 'liscio', v))
    elif tipo % 4 == 1: R = V_(tornio([(r, 0), (r * 1.08, .3)], 14, 'liscio', v)) + tornio([(r * 1.08, .3), (r * .74, h * .42)], 14, 'liscio', c).luce(L) + V_(tornio([(r * .74, h * .42), (r * .34, h * .76), (r * .32, h * .92), (r * .46, h * .95)], 14, 'liscio', v))
    elif tipo % 4 == 2: R = V_(tornio([(r * .9, 0), (r, .3)], 12, 'liscio', v)) + tornio([(r, .3), (r, h * .62)], 12, 'liscio', c).luce(L) + V_(tornio([(r, h * .62), (r, h * .72), (r * .4, h * .80), (r * .38, h * .93), (r * .6, h * .95)], 12, 'liscio', v))
    else: q = [(r * math.sin(a), r * .98 - r * math.cos(a)) for a in np.linspace(.35, 2.72, 9)]; R = tornio(q[:6], 16, 'liscio', c, 180).luce(L) + V_(tornio(q[5:] + [(r * .36, r * 2.1), (r * .34, h * .93), (r * .5, h * .96)], 16, 'liscio', v, 180))
    R += V_(tornio([(r * .34, h * .90), (r * .40, h * 1.04), (.02, h * 1.06)], 9, 'opaco', (.50, .33, .18)))
    if teschio and tipo % 4 != 1: e = min(1.5 * r, h * .40); R += V_(etichetta(e, e)).t(T(0, (h * .26 if tipo % 4 != 3 else r * .95), r * 1.03 + .05))
    return R
def alambicco(): # a copper still on its tripod, its swan neck drips into a round flask
    ra = (.80, .38, .20); R = tornio([(1.6, 0), (3.6, .7), (4.5, 2.4), (4.1, 4.6), (2.9, 6.2), (1.7, 7.0), (1.45, 7.8), (2.4, 9.0), (2.8, 10.4), (2.2, 11.8), (1.1, 12.6), (.02, 12.9)], 22, 'metallo', ra, 60).t(T(0, 4.2, 0)) + cerchio(4.1, .28, 26, 'metallo', (.16, .15, .15), 5).t(T(0, 5.4, 0) @ RX(PI / 2))
    for i in range(3): a = i * 2 * PI / 3 + .5; R += tubo([(math.sin(a) * 4.1, 5.4, math.cos(a) * 4.1), (math.sin(a) * 4.9, 0, math.cos(a) * 4.9)], .3, 6, 'metallo', (.16, .15, .15), False)
    for y in (8.0, 11.4): R += cerchio((3.55, 1.72)[y > 9], .22, 24, 'metallo', OTTONE, 5).t(T(0, y + (.6 if y < 9 else 0), 0) @ RX(PI / 2))
    R += tubo([(0, 16.6, 0), (.6, 18.2, .0), (2.4, 19.2, 0), (5.2, 18.6, .2), (8.0, 15.4, .4), (10.2, 11.0, .5), (11.4, 7.4, .5)], [1.15, 1.0, .85, .72, .58, .46, .36], 10, 'metallo', ra)
    return V_(R) + fiamma(2.6).t(T(0, .9, 0)) + V_(tornio([(1.5, 0), (1.7, .5), (.9, 1.0), (.02, 1.0)], 12, 'metallo', OTTONE)) + veleno(3, 'verde', 1.35, False).t(T(11.6, 0, .5))
def serpentina(): # a coil of glass between two flasks on a stand
    t = np.linspace(0, 1, 60); R = tubo([(1.7 * math.cos(q * 34), 5.2 + 8.4 * q, 1.7 * math.sin(q * 34)) for q in t], .26, 6, 'liscio', (.62, .30, .85)).luce(E_(VEL['viola'], .8)); f = (.16, .15, .15)
    R += V_(tubo([(-3.4, 0, -1.2), (-3.4, 15.6, -1.2)], .26, 6, 'metallo', f) + cubo(6.4, .7, 4.4, 'legno', (.40, .28, .20), 'XxYZz', .1).t(T(-1, 0, 0)) + tubo([(-3.4, 9.6, -1.2), (-1.4, 9.6, 0)], .22, 5, 'metallo', f) + tubo([(-3.4, 14.4, -1.2), (0, 14.4, 0)], .22, 5, 'metallo', f) + tubo([(1.7, 5.2, 0), (2.2, 4.2, .2), (4.0, 3.6, .3), (5.6, 5.4, .3)], .26, 6, 'liscio', (.60, .55, .70), False))
    return R + veleno(3, 'viola', .95, False).t(T(0, 13.8, 0) @ S(.8)) + veleno(3, 'viola', 1.25, False).t(T(6.4, 0, .4))
def pentolone(): # the great cauldron over its embers; its middle is at y = 0, the brew at y = 11.4
    g = np.random.default_rng(4); f = (.055, .055, .06); R = V_(tornio([(1.5, 2.6), (6.4, 3.6), (8.8, 6.6), (9.3, 9.4), (8.4, 11.8), (7.7, 12.7), (8.7, 13.5), (8.8, 14.1), (7.6, 13.9), (7.2, 12.6), (7.3, 11.6)], 30, 'liscio', f, 50))
    for i in range(3): a = i * 2 * PI / 3 + .3; R += V_(tubo([(math.sin(a) * 6.4, 5.0, math.cos(a) * 6.4), (math.sin(a) * 8.4, 2.6, math.cos(a) * 8.4), (math.sin(a) * 8.0, 0, math.cos(a) * 8.0)], [1.1, .8, .6], 8, 'liscio', f))
    for s in (1, -1): R += V_(cerchio(1.9, .34, 16, 'metallo', (.20, .19, .19), 6).t(T(0, 10.6, s * 9.4) @ RY(PI / 2)))
    R += disco(7.4, 30, 'liscio', VEL['verde'], 11.5).luce(E_(VEL['verde'], 2.6))
    for i in range(15): a, q, r = g.random() * 2 * PI, 6.2 * math.sqrt(g.random()), g.uniform(.45, 1.25); R += tornio([(r, 0), (r * .92, r * .4), (r * .6, r * .8), (.02, r)], 9, 'liscio', (.45, 1.0, .35), 180).luce(E_((.42, 1.0, .30), 2.2)).t(T(math.sin(a) * q, 11.5, math.cos(a) * q))
    for i in range(7): a = i * .9 + .2; R += V_(tubo([(math.sin(a) * 1.0, 1.2, math.cos(a) * 1.0), (math.sin(a) * 7.4, .8, math.cos(a) * 7.4)], [.8, .95], 7, 'legno', (.30, .20, .14)))
    R += tornio([(6.2, 0), (4.4, .9), (2.0, 1.5), (.02, 1.6)], 18, 'opaco', (1, .4, .1), 180).luce(E_((1.0, .30, .05), 1.5)); R += V_(tubo([(1.5, 9.4, .8), (5.4, 15.4, 2.6), (10.4, 23.0, 5.2)], [.42, .40, .46], 8, 'legno', (.48, .34, .22)))
    return R
def mortaio(): return V_(tornio([(1.7, 0), (1.8, .4), (1.05, 1.1), (1.4, 1.7), (2.5, 2.8), (2.9, 4.6), (2.6, 4.6), (2.1, 3.2), (.02, 2.6)], 18, 'marmo', (.80, .78, .74)) + tubo([(.2, 2.9, .1), (1.6, 5.2, .5), (2.9, 7.6, 1.0)], [.62, .40, .52], 9, 'marmo', (.84, .82, .78)))
def erbe(c=(.13, .24, .08), n=13, l=6.4, seme=1): # a bunch of herbs head down, from y = 0
    g = np.random.default_rng(seme); R = tubo([(0, 0, 0), (0, -2.0, 0)], .12, 4, 'opaco', (.70, .60, .40), False) + tornio([(.62, -2.9), (.70, -2.4), (.5, -1.9)], 8, 'opaco', (.66, .56, .36))
    for i in range(n): a = i * 2.4; R += foglia(l * g.uniform(.7, 1.05), .85, tuple(np.array(c) * g.uniform(.7, 1.3))).t(T(0, -2.4, 0) @ RY(a) @ RX(PI / 2 - g.uniform(.10, .52)))
    return V_(R)
def librone(w=13, d=9): # a great book of recipes on a slope, two pages full of signs
    t = np.linspace(-1, 1, 15); P = [[(x * w / 2, .4 + 2.0 * (1 - abs(x)) ** .5 * abs(x) ** .35, z) for x in t] for z in (d / 2, -d / 2)]; R = pelle(P, 'opaco', CARTA) + cubo(w + .8, .4, d + .8, 'liscio', (.20, .05, .16), 'XxYZz')
    for sd in (1, -1):
        for i in range(8): l = w * (.32 if i % 3 else .22); R += piano((sd * w * .26 - l / 2, 1.92, -d * .38 + i * d * .105), (l, 0, 0), (0, 0, -.16), 'opaco', (.28, .20, .16))
    return V_(R + tondo(1.2, 0, 0, 0, (.45, .10, .08), 1, 14).t(T(w * .26, 1.95, d * .10) @ RX(-PI / 2)) + piano((-w / 2, .4, d / 2), (w, 0, 0), (0, .5, 0), 'opaco', (.74, .66, .50)))
def pugnale(l=7): return V_(cubo(.12, l * .64, .95, 'metallo', ARGENTO, 'XxZz') + cubo(.7, .42, 2.5, 'metallo', ORO, 'XxYyZz', .08).t(T(0, l * .64, 0)) + tornio([(.36, 0), (.46, l * .12), (.36, l * .26), (.6, l * .30), (.02, l * .36)], 9, 'liscio', (.34, .04, .06)).t(T(0, l * .66, 0)))
def mappa(w=9, d=6.4): # an old map with its cross
    X, Z = np.meshgrid(np.linspace(-1, 1, 11), np.linspace(1, -1, 7)); P = np.stack([X * w / 2, .16 + .5 * np.abs(X) ** 5 + .10 * np.sin(X * 5 + Z * 2), Z * d / 2], -1); R = pelle(P, 'opaco', (.76, .62, .38)); ro = (.62, .05, .04)
    for i in range(7): R += piano((-w * .34 + i * .95, .34, 1.1 - 1.5 * math.sin(i * .7)), (.55, 0, 0), (0, 0, -.22), 'opaco', ro)
    for a in (.78, -.78): R += piano((-.75, .38, .14), (1.5, 0, 0), (0, 0, -.28), 'opaco', ro).t(T(w * .30, 0, -.4) @ RY(a))
    return V_(R + tondo(.9, 0, 0, 0, (.30, .22, .14), 1, 12).t(T(-w * .30, .36, -d * .26) @ RX(-PI / 2)))
def sacchetto(): # a bag of coins, half open
    R = tornio([(1.5, 0), (2.1, .7), (2.0, 1.9), (1.1, 2.9), (.85, 3.2), (1.3, 3.8), (1.1, 4.0), (.6, 3.4)], 12, 'opaco', (.40, .26, .14), 60) + cerchio(.95, .16, 12, 'opaco', (.70, .16, .10), 4).t(T(0, 3.15, 0) @ RX(PI / 2))
    for x, z, y, a in ((2.6, .8, 0, 0), (3.3, 1.6, 0, .3), (2.3, 1.9, 0, 0), (2.9, 1.3, .2, .2), (3.8, .4, 0, 0), (1.7, 2.5, 0, .1)): R += tornio([(.62, 0), (.62, .16), (.02, .16)], 10, 'metallo', ORO).t(T(x, y, z) @ RX(a))
    return V_(R)
def laboratorio(R, P): # on a wall: P is the matrix of the place on the floor (x along the wall, z into the room); 62 metres long
    le = (.44, .31, .22); B = P @ T(0, 0, 12.6); R.add(cubo(62, 1.8, 15, 'assi', (.60, .46, .34), 'XxYyZz', .2).t(T(0, 15.4, 0)) + cubo(58, 1.4, 12, 'assi', (.50, .38, .28), 'XxYyZz', .15).t(T(0, 4.0, 0)) + V_(Pz(q for x in (-29, 0, 29) for z in (-5.6, 5.6) for q in cubo(2.6, 15.4, 2.6, 'legno', le, 'XxZz').t(T(x, 0, z)))), B)
    b = lambda x, z=0, y=17.2: B @ T(x, y, z)
    R.add(librone().t(RX(.42)), b(-22.5, 1.0, 18.6)); R.add(V_(cubo(12, 3.6, 1.4, 'legno', le)).t(T(-22.5, 17.2, -3.2)), B); R.add(alambicco(), b(-11.0, -1.0)); R.add(serpentina(), b(8.4, -.6)); R.add(mortaio(), b(20.6, 3.4)); K = candela(5.4, .8); R.add(K, b(-29, 4.6)); R.add(K.t(S(1, .7, 1)), b(29, 4.8))
    for x, z, t, c, k in ((4.0, 4.4, 1, 'ambra', .8), (18.2, -3.6, 2, 'verde', 1), (22.4, -3.8, 0, 'viola', 1.05), (26.6, -2.6, 3, 'ciano', 1), (25.6, 3.6, 0, 'rosa', .82), (-3.4, 5.0, 0, 'verde', .7)): R.add(veleno(t, c, k), b(x, z))
    for i, (x, t, c, k) in enumerate(((-26, 0, 'viola', .9), (-20, 3, 'verde', .9), (-14, 2, 'ambra', .8), (14, 0, 'ambra', 1), (20, 1, 'ciano', .9), (26, 0, 'verde', .9))): R.add(veleno(t, c, k, i % 2 == 0), B @ T(x, 5.4, 2.4))
    for y in (27, 38): # two shelves, broken by the pillar in the middle
        for sd in (-1, 1):
            R.add(cubo(26, 1.2, 6.4, 'assi', (.56, .43, .32), 'XxYyZ', .15).t(T(sd * 18, y, 3.4)) + V_(Pz(q for x in (8, 28) for q in cubo(1.2, 4.4, 4.6, 'legno', le, 'XxyZ').t(T(sd * x, y - 4.4, 2.6)))), P)
            for i in range(5): j = i + (3 if sd > 0 else 0) + (5 if y > 30 else 0); R.ripeti('veleno%d' % (j % 7), veleno((0, 3, 2, 0, 1, 3, 2)[j % 7], ('verde', 'viola', 'ambra', 'rosa', 'verde', 'ciano', 'viola')[j % 7], .92), P @ T(sd * (8.4 + i * 4.8), y + 1.2, 3.6) @ RY(.2 * math.sin(j)))
    R.add(V_(tubo([(-30, 48, 9), (30, 48, 9)], .42, 6, 'legno', le) + Pz(q for x in (-24, 24) for q in tubo([(x, 48, 9), (x, 57, 3)], .16, 4, 'opaco', (.70, .60, .40), False))), P); E = [erbe(seme=1), erbe((.30, .18, .30), 11, 5.4, 2), erbe((.34, .30, .10), 12, 6.0, 3)]
    for i in range(10): R.ripeti('erbe%d' % (i % 3), E[i % 3], P @ T(-27 + i * 6, 47.6, 9) @ RY(i * 1.7))
    pe = P @ T(-27, 0, 33); R.add(pentolone(), pe); w = lambda M, *q: (M @ np.array([*q, 1.0]))[:3]
    for q, c, W, r in ((w(pe, 0, 19, 0), (.30, 1.0, .22), 11000, 2.4), (w(B, -8, 30, 3), (.36, 1.0, .30), 7000, 2.0), (w(B, 12, 29, 3), (.66, .34, 1.0), 6500, 2.0), (w(B, 25, 27, 4), (1.0, .62, .26), 4200, 1.6), (w(pe, 0, 2.6, 9), (1.0, .42, .12), 2600, 1.4)): R.luce('punto', q, c, W, r)
    for x, y, z in ((-29, 24.4, 4.6), (29, 22.8, 4.8)): R.luce('punto', w(B, x, y, z), FIAMMA, 1500, .8)
    return dict(pentolone=[round(float(v), 2) for v in w(pe, 0, 11.8, 0)], ampolle=[[round(float(v), 2) for v in w(b(x, z), 0, y, 0)] for x, z, y in ((.7, -.5, 8.6), (8.4, -.6, 19.4), (14.8, -.2, 8.0), (22.4, -3.8, 7.6), (26.6, -2.6, 6.4))])
def congiura(R, M): # the small round table of the two who plot: a map, a candle, a bag of coins, a dagger
    R.add(tavolino(6.6, 13, c=(.70, .58, .50)), M); q = M @ T(0, 13, 0); R.add(mappa(), q @ T(.6, .05, .6) @ RY(.25)); R.add(candela(4.6, .7), q @ T(-3.6, 0, -2.6)); R.add(sacchetto(), q @ T(3.4, 0, -2.4) @ RY(.5)); R.add(pugnale(), q @ T(-1.6, .1, 2.0) @ RZ(.24)); R.luce('punto', (M @ np.array([-3.6, 21, -2.0, 1]))[:3], FIAMMA, 5200, 1.0)
    return [[round(float(v), 2) for v in (M @ np.array([x, 0, z, 1]))[:3]] for x, z in ((-11.5, .6), (11.5, .6))]
def anta_botola(w=13, h=27): # a leaf of rough boards that looks like the wall of the pantry: hinge on its left edge (x = 0..w)
    R = Pz(); c = (.80, .66, .52); fe = (.11, .105, .11)
    for sd in (1, -1): F = Pz(q for i in range(3) for q in cubo(w / 3 - .12, h, .5, 'assi', tuple(np.array(c) * (1, .9, .96)[i]), 'XxYyZ').t(T(w / 3 * (i + .5), 0, .25))) + Pz(q for y in (h * .18, h * .80) for q in cubo(w * .86, 1.5, .34, 'metallo', fe, 'XxYyZ', .08).t(T(w * .45, y, .72)) + tornio([(.5, 0), (.4, .26), (.02, .34)], 8, 'metallo', fe).t(T(w * .84, y + .75, .88) @ RX(PI / 2))); R += F if sd > 0 else F.t(T(w, 0, 0) @ RY(PI))
    return V_(R) + V_(cerchio(1.5, .26, 16, 'metallo', OTTONE, 6).t(T(w - 2.2, h * .48, 1.0)) + cerchio(1.5, .26, 16, 'metallo', OTTONE, 6).t(T(w - 2.2, h * .48, -1.0)))
# ---------- the investigator ----------
def violino(k=1.0): # stands on its end, its front towards +z, 14 metres tall
    y = np.linspace(0, 1, 25); w = np.interp(y, (0, .04, .14, .26, .40, .52, .62, .74, .86, .96, 1), (.04, .58, .95, 1.0, .74, .60, .66, .80, .74, .42, .03)); x = np.linspace(-1, 1, 11); c = (.50, .17, .045); R = Pz()
    for sd in (1, -1): P = [[(a * q * 2.3, b * 7.4, sd * (.55 + .30 * (1 - a * a) * min(1, q * 1.6))) for a in x] for b, q in zip(y, w)]; R += pelle(P if sd > 0 else np.array(P)[:, ::-1], 'liscio', c)
    for sd in (1, -1): P = [[(sd * q * 2.3, b * 7.4, z) for z in ((.55, -.55) if sd > 0 else (-.55, .55))] for b, q in zip(y, w)]; R += pelle(P, 'liscio', (.34, .11, .03))
    for sd in (1, -1): R += tubo([(sd * .78, 2.6, .90), (sd * .92, 3.2, .92), (sd * .74, 3.8, .94), (sd * .86, 4.3, .90)], .09, 5, 'opaco', NERO, False)
    R += cubo(.62, 6.8, .42, 'opaco', (.045, .035, .035), 'XxYZz').t(T(0, 5.6, .95)) + cubo(.9, 2.6, .26, 'opaco', (.045, .035, .035), 'XxYZz').t(T(0, .4, .86)) + cubo(1.5, .7, .16, 'opaco', (.72, .52, .30), 'XxYZz').t(T(0, 3.2, .92)) + cubo(.5, 6.0, .5, 'liscio', c, 'XxZz').t(T(0, 7.2, .35)) + tornio([(.62, -.45), (.62, .45)], 12, 'liscio', c).t(T(0, 13.7, .35) @ RZ(PI / 2)) + tornio([(.30, -.7), (.30, .7), (.02, .7)], 8, 'liscio', (.36, .12, .035)).t(T(0, 13.7, .35) @ RZ(PI / 2))
    for i in range(4): a = (i - 1.5) * .12; R += tubo([(a, 1.4, 1.02), (a * 1.6, 3.6, 1.16), (a, 12.8, 1.22)], .035, 3, 'metallo', ARGENTO, False)
    for i in range(4): R += tubo([((-1) ** i * .2, 12.4 + i * .3, .35), ((-1) ** i * .95, 12.4 + i * .3, .35)], .16, 5, 'opaco', NERO)
    return V_(R).t(S(k))
def lente(r=4.6): return V_(cerchio(r, .55, 34, 'metallo', OTTONE, 8) + tornio([(.55, -r - 1.6), (.7, -r - .4)], 10, 'metallo', OTTONE) + tornio([(.02, -r - 10.4), (.95, -r - 9.8), (1.0, -r - 6), (.62, -r - 1.7)], 12, 'legno', (.40, .24, .15))) + V_(tondo(r, 0, 0, 0, (.86, .94, 1.0), 1, 30, 'vetro'))
def pipa(): return V_(tornio([(.02, 0), (1.0, .3), (1.25, 1.4), (1.15, 2.6), (.85, 2.6), (.7, 1.8), (.02, 1.4)], 14, 'liscio', (.24, .10, .045), 60) + tubo([(.8, .7, 0), (2.4, .5, 0), (4.2, 1.1, 0), (5.6, 2.2, 0)], [.46, .36, .28, .22], 8, 'liscio', (.035, .03, .03)) + cerchio(1.02, .13, 14, 'metallo', OTTONE, 4).t(T(0, 2.6, 0) @ RX(PI / 2)))
def cappello(): # the hat with two peaks
    c = (.50, .37, .24); R = tornio([(3.0, 0), (3.15, .9), (2.8, 2.2), (1.8, 3.2), (.02, 3.6)], 18, 'lino', c, 180) + tornio([(.4, 3.5), (.45, 3.8), (.02, 3.95)], 8, 'lino', (.36, .25, .16))
    for sd in (1, -1): t = np.linspace(-1.05, 1.05, 11); R += pelle([[(math.sin(a) * r * .98, .25 - (.9 if r > 3.1 else 0) * math.cos(a) ** 2, sd * math.cos(a) * r) for a in t] for r in (3.05, 4.9)], 'lino', (.44, .32, .20))
    for sd in (1, -1): R += pelle([[(sd * (3.15 + .12 * math.sin(k * PI)), .4 + 2.6 * k, z * (1 - .55 * k)) for z in (-1.7, 0, 1.7)] for k in (0, .5, 1)], 'lino', (.42, .30, .19))
    return V_(R + tubo([(-1.0, 3.4, 0), (0, 4.4, .1), (1.0, 3.4, 0)], .22, 5, 'opaco', (.30, .10, .08)))
def sughero(w=30, h=21): # the board of the case: portraits, notes, a red thread from pin to pin, a great question mark
    le = (.46, .33, .24); R = piano((-w / 2, 0, 0), (w, 0, 0), (0, h, 0), 'opaco', SUGHERO) + piano((w / 2, 0, -1.0), (-w, 0, 0), (0, h, 0), 'legno', le) + cornicetta(w, h, [(0, .2), (.3, .9), (1.4, .9), (1.6, -.9)], 'legno', le).t(T(0, h / 2, 0)); ro = (.70, .035, .03); pin = []
    pit = lambda k: ((k % 4) * .25, .5 * (k // 4), (k % 4) * .25 + .25, .5 * (k // 4) + .5)
    for i, (x, y, a, q) in enumerate(((-11, 15.2, .10, 4), (-3.8, 16.2, -.06, 5), (10.8, 15.8, .08, 6), (-10.6, 6.0, -.12, 1), (4.2, 5.0, .07, 2), (11.4, 5.6, -.10, 3))): # the suspects, on white cards
        W_, H_ = 4.7, 5.8; F = piano((-W_ / 2, -H_ / 2, .18), (W_, 0, 0), (0, H_, 0), 'opaco', (.88, .85, .78)); u = pit(q); G = piano((-W_ / 2 + .4, -H_ / 2 + 1.0, .24), (W_ - .8, 0, 0), (0, H_ - 1.4, 0), 'quadri'); G[0].uv = np.array([(u[0], u[1]), (u[2], u[1]), (u[0], u[3]), (u[2], u[3])], float); R += (F + G).t(T(x, y, 0) @ RZ(a)); pin.append((x, y + H_ / 2 - .5))
    for x, y, a, w_, h_ in ((-4.6, 8.2, .1, 3.8, 3.0), (3.0, 11.6, -.12, 3.4, 2.6), (-5.0, 3.0, -.05, 4.4, 2.4), (8.4, 10.8, .16, 2.8, 2.4)): R += (piano((-w_ / 2, -h_ / 2, .16), (w_, 0, 0), (0, h_, 0), 'opaco', (.90, .84, .60)) + Pz(q for i in range(3) for q in piano((-w_ * .38, h_ * (.22 - .24 * i), .2), (w_ * (.74 if i < 2 else .44), 0, 0), (0, .16, 0), 'opaco', (.25, .20, .18)))).t(T(x, y, 0) @ RZ(a)); pin.append((x, y + h_ / 2 - .3))
    for a, b in ((0, 1), (1, 7), (7, 2), (0, 3), (3, 6), (6, 7), (7, 4), (4, 5), (5, 2), (1, 6)): p, q = pin[a], pin[b]; R += tubo([(p[0], p[1], .55), ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - .35, .55), (q[0], q[1], .55)], .10, 4, 'opaco', ro, False)
    for x, y in pin: R += sfera(.34, 7, 5, 'liscio', ro).t(T(x, y, .55))
    q = [(-1.5, 3.6), (-1.35, 4.9), (-.2, 5.7), (1.2, 5.2), (1.6, 3.9), (.9, 2.8), (.1, 2.1), (0, 1.1)]; R += tubo([(x, y, 0) for x, y in q], .34, 6, 'opaco', ro).t(T(-.2, 9.6, .5) @ S(.86)) + sfera(.46, 8, 5, 'opaco', ro).t(T(-.2, 9.6, .5)); return V_(R)
def cavalletto(R, M, w=30, h=21, y=16): # the board on its easel
    le = (.50, .36, .26); R.add(sughero(w, h), M @ T(0, y, 0) @ RX(-.07)); R.add(V_(tubo([(-w * .34, 0, 2.2), (-w * .20, y + h + 3, -1.8)], .75, 7, 'legno', le) + tubo([(w * .34, 0, 2.2), (w * .20, y + h + 3, -1.8)], .75, 7, 'legno', le) + tubo([(0, 0, -11), (0, y + h + 2, -2.2)], .7, 7, 'legno', le) + cubo(w * .94, 1.3, 3.0, 'legno', le, 'XxYyZz', .2).t(T(0, y - 1.4, .9))), M)
