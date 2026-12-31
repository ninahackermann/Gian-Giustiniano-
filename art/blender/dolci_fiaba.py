# The things of Hansel and Gretel on the sweets course: the boat of wafers on the river of chocolate, the biscuit they use as a sledge on the icing, the tray in the (cold) oven,
# the mound of cream they fall into, their father's cottage with its woodpile, and their father who waves. Metres; y up, z onwards. Original design throughout.
from dolci_casa import *
CAT = {}
def pezzo(f): CAT[f.__name__] = f; return f
LEGNO, TAVOLA, PAGLIA = (1.5, 1.35, 1.15), (2.6, 2.0, 1.45), h_('#e8c98a')

@pezzo
def barca(): # 6 m long: a hull of wafer, a mast of candy cane, a chequered napkin for a sail
    o = Pz(); W = lambda a: 1.34 * max(0, math.sin(PI * (.13 + .85 * a))) ** .55; oro = lambda a: 1.02 + .75 * abs(a - .42) ** 1.7 * 2.0; Z = lambda a: -2.7 + 5.9 * a + .35 * max(0, a - .8)
    f = lambda k, d: (lambda a, b: (W(a) * k * math.cos(PI * b), oro(a) + d - (oro(a) + .30) * k * max(0, math.sin(PI * b)) ** .62, Z(a)))
    o += telo(f(1., 0), 18, 12, 'cialda', (1.05, 1., .92), lambda q: (q[0], q[1] - 1.3, .4 * q[2]), lambda P: P[..., [2, 0]] * 1.0) + telo(f(.94, 0), 18, 10, 'cialda', (.92, .86, .78), lambda q: (-q[0], 1.6 - q[1], -.4 * q[2]), lambda P: P[..., [2, 0]] * 1.0)
    for a, d in ((.0, -1), (1., 1)): # the board that closes the stern, and the stem
        q = np.array([f(1., 0)(a, b) for b in np.linspace(0, 1, 13)]); c_ = np.stack([q[:, 0] * 0, q[:, 1], q[:, 2]], 1)
        for e in (-1, 1): o += volta(pelle(np.stack([q, c_]), 'cialda', (.98, .92, .84), uv=np.stack([q, c_])[..., [0, 1]]), (0, 0, e))
    g = [(W(a) * s, oro(a) + .03, Z(a)) for s, L_ in ((1, np.linspace(0, 1, 19)), (-1, np.linspace(1, 0, 19))) for a in L_]; o += spinta(g, .16, lambda a, k: 1 + .14 * np.cos(4 * a + k * 160), 6, 'glassa', BIANCO, False)
    for i, a in enumerate(np.linspace(.10, .92, 7)):
        for s in (-1, 1): o += dote(goccia(.17, .24, CARA[(i * 2 + (s > 0)) % 7], 7), .5).t(T(W(a) * s, oro(a) + .15, Z(a)))
    for z in (-1.25, 1.35): o += cubo(2.3, .13, .62, 'biscotto', (1.15, 1.08, 1), 'XxYyZz', .06).t(T(0, .62, z)) # the two benches
    o += dote(canna([(0, y, .35) for y in np.linspace(.05, 6.2, 14)], .13, [(BIANCO, 1.2), (RAPA, 1.)] * 2, .32, 'caramella', 3), .3) + dote(goccia(.28, .42, RAPA, 9), .5).t(T(0, 6.2, .35))
    v = lambda a, b: (lerp_(-1.95, 1.95, a) * (1 - .30 * b), 1.95 + 3.9 * b, .48 + .80 * math.sin(PI * a) * math.sin(PI * min(1, .12 + b * .86)))
    for i in range(6): # red and white squares, as on the napkin of the basket
        for j in range(6):
            c = RAPA if i % 2 and j % 2 else h_('#f0a3a8') if i % 2 or j % 2 else BIANCO
            for s in (-1, 1): o += dote(telo(lambda a, b: tuple(V3(*v((i + a) / 6, (j + b) / 6)) + V3(0, 0, .012 * s)), 2, 2, 'panna', c, (0, 0, s)), .35)
    for a, b in ((0, 1),): o += tubo([(-1.6, 5.85, .46), (0, 5.95, .52), (1.6, 5.85, .46)], .07, 6, 'cioccolato', LATTE) + tubo([(-2.1, 1.92, .46), (2.1, 1.92, .46)], .07, 6, 'cioccolato', LATTE)
    return o
lerp_ = lambda a, b, t: a + (b - a) * t
@pezzo
def slitta(): # a tea biscuit as long as a sofa, toothed all round, turned up in front; a cushion of pink icing and two strings of liquorice
    o = Pz(); piega_ = lambda x, y, z: (x, y, z) if z < .95 else (x, y * math.cos((z - .95) / .95) + .95 * (1 - math.cos((z - .95) / .95)), .95 + (.95 - y) * math.sin((z - .95) / .95))
    def giro(k, d): # the outline, k times smaller, with its teeth
        q = []; X, Z0, Z1, r = 1.28, -1.80, 2.15, .30; n = 132
        for i in range(n):
            t = i / n * 2 * PI; c, s = math.cos(t), math.sin(t); m = (abs(c) ** 7 + abs(s) ** 7) ** (-1 / 7); x, z = c * m * X, (Z0 + Z1) / 2 + s * m * (Z1 - Z0) / 2; e = 1 + d * (.5 + .5 * math.cos(i / n * 2 * PI * 33)) * (.075 if abs(c) * m > .97 else .035); q.append((x * k * e, (z - .17) * (1 - (1 - k) * .62) * e + .17))
        return q + [q[0]]
    righe = [(.0, .30, 0), (.55, .30, 0), (.86, .30, .0), (.95, .285, .5), (1.0, .24, 1.), (1.015, .16, 1.), (1.0, .07, 1.), (.93, .03, .5), (.0, .03, 0)]; P = np.array([[piega_(x, y, z) for x, z in giro(max(k, .004), d)] for k, y, d in righe])
    c = np.ones(P.shape); c[:] = (1.22, 1.13, 1.0); c[4:7] = (.86, .66, .50); c[3] = (1.05, .90, .74); b_ = pelle(P, 'biscotto', BIANCO, uv=P[..., [0, 2]]); b_[0].c = c.reshape(-1, 3); o += volta(b_, lambda q: (q[0] * .2, (q[1] - .16) * 6, (q[2] - .2) * .1))
    for x in (-.78, -.26, .26, .78):
        for z in (-1.35, -.55, .25): o += tornio([(.085, .0), (.05, -.012), (.01, -.02)], 7, 'cioccolato', SCURO).t(T(x, .318, z))
    k = [(.86 * math.cos(t) * (1 + .07 * math.sin(5 * t + 1)), .82 * math.sin(t) * (1 + .09 * math.sin(4 * t)) - .55) for t in np.linspace(0, 2 * PI, 40)[:-1]]; o += dote(sagoma(k, .15, 'glassa', ROSA).t(T(0, .27, 0) @ RX(-PI / 2) @ S(1, -1, 1)), .1)
    for i in range(9): a = i * 2.4; o += dote(tubo([(.62 * math.cos(a) * (.4 + .06 * i) - .06, .425, -.55 + .62 * math.sin(a) * (.4 + .06 * i)), (.62 * math.cos(a) * (.4 + .06 * i) + .06, .425, -.50 + .62 * math.sin(a) * (.4 + .06 * i))], .032, 5, 'glassa', CARA[i % 7]), .1)
    for s in (-1, 1): o += filo([(s * .86, 1.02, 1.80), (s * .74, .98, 1.2), (s * .50, .90, .55), (s * .24, .95, .18)], .038, SCURO, 'cioccolato', 5)
    return o
def slitta_prima(): # (not used: the first sledge, a plain board)
    o = Pz(); LZ = lambda a: -1.75 + 3.6 * a if a < .72 else .842 + 1.15 * math.sin((a - .72) / .28 * 1.35); LY = lambda a: .10 if a < .72 else .10 + 1.15 * (1 - math.cos((a - .72) / .28 * 1.35)); la = lambda a: 1.22 - .30 * max(0, a - .80) / .2 - .20 * max(0, .08 - a) / .08
    top = lambda a, b: (lerp_(-1, 1, b) * la(a), LY(a) + .24, LZ(a) - .10 * max(0, a - .72) / .28); sot = lambda a, b: (lerp_(-1, 1, b) * la(a) * .96, LY(a), LZ(a) + .10 * max(0, a - .72) / .28)
    o += telo(top, 16, 6, 'biscotto', (1.18, 1.10, 1.), lambda q: (0, 1, -.8 if q[2] > .9 else 0), lambda P: P[..., [0, 2]]) + telo(sot, 16, 3, 'biscotto', (.9, .82, .72), lambda q: (0, -1, .8 if q[2] > .9 else 0), lambda P: P[..., [0, 2]])
    g = [tuple(V3(*top(a, b)) + V3(0, -.10, 0)) for a, b in [(a, 0) for a in np.linspace(0, 1, 17)] + [(1, b) for b in np.linspace(0, 1, 5)[1:]] + [(a, 1) for a in np.linspace(1, 0, 17)[1:]] + [(0, b) for b in np.linspace(1, 0, 5)[1:]]]; o += spinta(g, .155, lambda a, k: 1 + .16 * np.cos(4 * a + k * 210), 6, 'glassa', ROSA, False)
    for i in range(3):
        for j in range(4): o += tornio([(.075, .0), (.055, -.03), (.01, -.035)], 7, 'cioccolato', LATTE).t(T(-.62 + .62 * i, .352, -1.25 + .62 * j)) # the little holes of the biscuit
    for s in (-1, 1): o += filo([(s * .80, 1.36, 1.72), (s * .72, 1.02, 1.1), (s * .48, .86, .55), (s * .24, .92, .18)], .038, SCURO, 'cioccolato', 5)
    for i, z in enumerate((-1.5, -.6, .3, 1.0)):
        for s in (-1, 1): o += dote(lente(.13, .11, CARA[(i * 3 + (s > 0)) % 7], 8), .1).t(T(s * la(.3) * 1.0, .42, z) @ RZ(-s * .3))
    return o
@pezzo
def teglia(): # the baking tray: black iron, paper, gingerbread all round and room for two in the middle
    o = Pz(); FE = (.95, .80, .72); o += cubo(9.2, .22, 5.4, 'cioccolato', FE, 'XxYyZz', .10).t(T(0, .55, 0)) + spinta([(x, .86, z) for x, z in [(-4.6, -2.7), (0, -2.7), (4.6, -2.7), (4.6, 0), (4.6, 2.7), (0, 2.7), (-4.6, 2.7), (-4.6, 0), (-4.6, -2.7)]], .20, lambda a, k: 1 + 0 * a * k, 6, 'cioccolato', FE, False)
    for x in (-3.8, 3.8):
        for z in (-2.2, 2.2): o += tubo([(x, .02, z), (x, .5, z)], .24, 7, 'cioccolato', FE)
    o += telo(lambda a, b: (lerp_(-4.35, 4.35, a), .80 + .03 * math.sin(a * 21) * math.sin(b * 13), lerp_(-2.45, 2.45, b)), 12, 6, 'glassa', (.98, .93, .80), (0, 1, 0), XZ)
    stella = lambda r, k=5: [(r * (1 if i % 2 == 0 else .52) * math.sin(i * PI / k), r * (1 if i % 2 == 0 else .52) * math.cos(i * PI / k)) for i in range(2 * k)][::-1]
    r = np.random.default_rng(4)
    for i, (x, z) in enumerate(((-3.6, -1.7), (-3.5, .1), (-3.6, 1.7), (-2.1, 1.9), (3.6, -1.7), (3.5, .1), (3.6, 1.7), (2.1, 1.9), (-2.2, -1.9), (2.2, -1.9), (0, -2.0), (0, 2.0))):
        p = sagoma(cerchio_(.72, 18), .26, 'panpepato', (1.25, 1.15, 1.)) if i % 3 else sagoma(cerchio_(.66, 6), .26, 'biscotto', (1.15, 1.08, 1.)); q = p + filo([(.46 * math.cos(a) * (1 + .12 * math.cos(6 * a)), .46 * math.sin(a) * (1 + .12 * math.cos(6 * a)), .28) for a in np.linspace(0, 2 * PI, 19)], .05, BIANCO, 'glassa', 5) + dote(lente(.15, .12, CARA[i % 7], 8)).t(T(0, 0, .25) @ RX(PI / 2)); o += q.t(T(x, .80, z) @ RY(r.random() * 6) @ RX(-PI / 2))
    for q in o: q.luce = q.luce if q.luce and q.luce[1] > 0 else ((q.luce or (0, 0, 0))[0], .20, (q.luce or (0, 0, 0))[2]) # (one sees it from below too)
    return o
@pezzo
def pannona(): # a mound of whipped cream as big as a haystack
    t = np.linspace(0, 1, 60); g = t * 2.7 * 2 * PI; q = 3.1 * (1 - t) ** .74; L_ = np.stack([q * np.cos(g), .55 + 6.4 * t ** 1.08, q * np.sin(g)], 1); R_ = 2.0 * (1 - t) ** .60 * np.clip(.35 + t * 9, 0, 1) + .05
    return dote(spinta(L_, R_, lambda a, k: 1 + .13 * np.cos(6 * a + k * 7) * (1 - .5 * k), 24, 'panna', BIANCO) + tornio([(5.3, -.3), (5.35, .35), (4.9, 1.0), (3.6, 1.75), (1.5, 2.2), (.02, 2.3)], 28, 'panna', BIANCO, 180), .4) + sum((dote(tonda(.62, 10, 7, 'fragola', BIANCO), .3).t(T(4.3 * math.cos(a), 1.3 + .5 * math.sin(a * 3), 4.3 * math.sin(a))) for a in np.arange(5) * 1.257), Pz())
@pezzo
def casetta(): # the woodcutter's cottage, of logs: front towards -z
    o = Pz(); r = np.random.default_rng(3); LX, LZ_, H = 4.6, 3.6, 5.1; TR_ = lambda P, R: tubo(P, R, 8, 'corteccia', LEGNO) + sum((tornio([(R, 0), (R * .55, .02), (.01, .03)], 10, 'biscotto', (1.25, 1.12, .95)).t(T(*P[k]) @ (RZ(PI / 2 * s) if P[0][2] == P[-1][2] else RX(PI / 2 * s))) for k, s in ((0, 1 if P[0][2] == P[-1][2] else -1), (-1, -1 if P[0][2] == P[-1][2] else 1))), Pz())
    for i in range(8):
        y = .34 + .62 * i
        for a, b in ([(-LX - .6, -.15), (1.95, LX + .6)] if y < 3.4 else [(-LX - .6, LX + .6)]): # the front: room for the door and the window
            if 1.5 < y < 3.3 and a < -1: o += TR_([(-LX - .6, y, -LZ_), (-3.6, y, -LZ_)], .33) + TR_([(-1.6, y, -LZ_), (-.15, y, -LZ_)], .33)
            else: o += TR_([(a, y, -LZ_), (b, y, -LZ_)], .33)
        for s in (-1, 1): o += TR_([(s * LX, y + .30, -LZ_ - .6), (s * LX, y + .30, LZ_ + .6)], .33)
    o += telo(lambda a, b: (lerp_(-LX, LX, a), 4.7 + (.35 + 3.95 * (1 - abs(2 * a - 1))) * b, -LZ_ + .05), 12, 5, 'cioccolato', TAVOLA, (0, 0, -1), XY)
    for s in (-1, 1): # the roof: wooden shingles, row over row, some moss
        for k in range(6):
            y0, x0 = 9.35 - 5.05 * k / 6, 6.1 * k / 6; o += telo(lambda a, b: (s * (x0 + 1.24 * b), y0 - .92 * b + .20 * b + .16, lerp_(-LZ_ - 1.2, LZ_ + 1.0, a) + .10 * math.sin(a * 60 + k)), 14, 2, 'corteccia', (2.1 - .18 * (k % 2), 1.75 - .1 * (k % 2), 1.4), (s * .75, 1, 0), XZ)
        o += telo(lambda a, b: (s * 6.3 * b, 9.30 - 5.05 * b, lerp_(-LZ_ - 1.2, LZ_ + 1.0, a)), 2, 3, 'corteccia', (1.7, 1.4, 1.1), (0, 1, 0), XZ) + telo(lambda a, b: (s * 6.3 * b, 9.22 - 5.05 * b, lerp_(-LZ_ - 1.2, LZ_ + 1.0, a)), 2, 3, 'cioccolato', TAVOLA, (0, -1, 0), XZ) + telo(lambda a, b: (s * 6.1 * b, 9.30 - 5.05 * b, -LZ_ - 1.2 + .28 * a), 1, 6, 'cioccolato', TAVOLA, (0, 0, -1)) + tubo([(s * 6.25, 4.2, -LZ_ - 1.25), (0, 9.55, -LZ_ - 1.25)], .17, 6, 'corteccia', LEGNO)
        for i in range(5): o += tonda(.55 + .3 * r.random(), 9, 6, 'prato', (1.2, 1.2, 1.), .2, 2, i).t(T(s * (1 + 4.6 * r.random()), 8.75 - 4.0 * (.2 + .15 * i), -3 + 5.6 * r.random()) @ S(1, .35, 1))
    o += tubo([(0, 9.62, -LZ_ - 1.3), (0, 9.62, LZ_ + 1.1)], .24, 7, 'corteccia', LEGNO)
    for i in range(9): o += cubo(1.75 - .04 * i, .72, 1.75 - .04 * i, 'torrone', (.86 - .08 * (i % 2),) * 3, 'XxYyZz', .14).t(T(-2.9 + .05 * math.sin(i * 2), 5.6 + .72 * i, 1.0) @ RY(.05 * math.sin(i * 1.7))) # stone chimney
    # door with a heart, step, window with light, shutters, flowers
    o += cubo(1.85, 3.35, .18, 'cioccolato', TAVOLA, 'XxYyZz', .05).t(T(.90, .06, -LZ_ - .12)) + sum((filo([(.90 + x, .2, -LZ_ - .24), (.90 + x, 3.3, -LZ_ - .24)], .03, SCURO, 'cioccolato', 4) for x in (-.45, 0, .45)), Pz()) + cubo(2.4, .26, 1.1, 'torrone', (.8, .8, .8), 'XxYZz', .1).t(T(.90, -.02, -LZ_ - .8))
    cu = [(.34 * (math.sin(t) ** 3), .30 * (.81 * math.cos(t) - .31 * math.cos(2 * t) - .125 * math.cos(3 * t))) for t in np.linspace(0, 2 * PI, 19)[:-1]]; o += dote(sagoma(cu[::-1], .08, 'glassa', RAPA), 0, .2).t(T(.90, 2.35, -LZ_ - .36) @ RY(PI)) + tonda(.09, 8, 6, 'zucchero', LIMONE).t(T(1.6, 1.65, -LZ_ - .28))
    o += dote(telo(lambda a, b: (lerp_(-3.55, -1.65, a), lerp_(1.75, 3.15, b), -LZ_ - .02), 4, 4, 'caramella', h_('#ffd27a'), (0, 0, -1)), .3, .95)
    for a, b in (((-3.6, 1.72), (-1.6, 1.72)), ((-3.6, 3.18), (-1.6, 3.18)), ((-3.6, 1.72), (-3.6, 3.18)), ((-1.6, 1.72), (-1.6, 3.18)), ((-2.6, 1.72), (-2.6, 3.18)), ((-3.6, 2.45), (-1.6, 2.45))): o += tubo([(*a, -LZ_ - .12), (*b, -LZ_ - .12)], .085, 5, 'biscotto', (1.3, 1.2, 1.05))
    for s, x in ((-1, -4.12), (1, -1.08)): o += cubo(.86, 1.5, .12, 'glassa', h_('#5f9a6a'), 'XxYyZz', .04).t(T(x, 1.70, -LZ_ - .34) @ RY(s * .25))
    o += cubo(2.3, .42, .52, 'cioccolato', TAVOLA, 'XxYyZz', .05).t(T(-2.6, 1.10, -LZ_ - .58))
    for i in range(9): o += tonda(.17, 7, 5, 'glassa', [RAPA, BIANCO, LIMONE, ROSA][i % 4], .2, 4, i).t(T(-3.55 + .24 * i, 1.68 + .1 * math.sin(i * 2.2), -LZ_ - .62 + .08 * math.cos(i * 3))) + tonda(.16, 6, 4, 'prato', (1.3, 1.3, 1)).t(T(-3.5 + .24 * i, 1.54, -LZ_ - .56))
    # the woodpile, the stump with the axe, the fence
    for k in range(4):
        for i in range(6 - k): o += (tubo([(0, 0, -.75), (0, 0, .75)], .30, 8, 'corteccia', LEGNO) + tornio([(.30, 0), (.16, .015), (.01, .02)], 10, 'biscotto', (1.3, 1.15, .95)).t(T(0, 0, -.75) @ RX(-PI / 2))).t(T(5.75 + .30 * k + .60 * i, .30 + .52 * k, -LZ_ + .2))
    o += tubo([(7.0, 0, -6.4), (7.0, .95, -6.4)], [.72, .62], 10, 'corteccia', LEGNO) + tornio([(.62, 0), (.3, .02), (.01, .03)], 12, 'biscotto', (1.3, 1.15, .95)).t(T(7.0, .95, -6.4)) + tubo([(7.05, 1.05, -6.4), (7.55, 2.45, -6.65)], .07, 6, 'biscotto', (1.0, .8, .6)) + cubo(.55, .42, .10, 'zucchero', (.55, .58, .64), 'XxYyZz', .04).t(T(6.98, .92, -6.38) @ RZ(-.35))
    for s in (-1, 1):
        for i in range(5): x = s * (2.6 + 1.5 * i) + .9; o += tubo([(x, -.2, -9.2), (x, 1.55, -9.2)], [.15, .11], 6, 'corteccia', LEGNO)
        for y in (.62, 1.18): o += tubo([(s * 2.2 + .9, y, -9.2), (s * 9.0 + .9, y + .06, -9.2)], .085, 5, 'corteccia', LEGNO)
    return o
@pezzo
def cespuglio(): # the bush they hide behind: mint leaves, one over the other, with red berries of sugar; 5 m wide, 2.7 high
    r = np.random.default_rng(12); o = Pz(); B = [(-1.45, .95, .1, 1.25), (0, 1.35, 0, 1.45), (1.45, 1.0, .05, 1.25), (-.7, .75, -.75, 1.05), (.85, .7, -.75, 1.05), (.2, .75, .85, 1.1)]
    for i, (x, y, z, R) in enumerate(B): o += tonda(R * .80, 12, 8, 'prato', (.30, .34, .30), .12, 1.4, i).t(T(x, y, z))
    P, C = [], []
    for i, (x, y, z, R) in enumerate(B):
        n = int(60 * R * R); k = np.arange(n) + .5; f = np.arccos(1 - 1.72 * k / n); g = PI * (1 + 5 ** .5) * k
        for a, b in zip(f, g):
            d = V3(math.sin(a) * math.cos(b), math.cos(a), math.sin(a) * math.sin(b)); c = V3(x, y, z) + d * R * (.86 + .16 * r.random())
            if c[1] < .06 or any(np.linalg.norm(c - V3(*q[:3])) < q[3] * .80 for j, q in enumerate(B) if j != i): continue
            t = np.cross(d, r.normal(size=3)); t /= np.linalg.norm(t); w = np.cross(d, t); u = t * .80 + d * (.42 + .35 * r.random()) - V3(0, .30, 0); u /= np.linalg.norm(u); L = .50 + .24 * r.random(); W = .20 + .08 * r.random(); m = d * .05
            v = np.array([[c - u * L * .5, c - u * L * .5], [c + w * W + m * 0, c - w * W + m * 0], [c + u * L * .55 + w * W * .55 - d * .03, c + u * L * .55 - w * W * .55 - d * .03], [c + u * L * .95 - d * .10, c + u * L * .95 - d * .10]]); v[1:3] += 0; P.append(v); C.append((.60 + .60 * r.random()) * V3(*(h_('#4f9a4c') if r.random() < .7 else h_('#7fbf62'))) * (.60 + .40 * min(1, max(0, c[1] / 1.6))))
    for v, c in zip(P, C): q = pelle(v, 'glassa', tuple(c)); o += volta(q, lambda p, z=v.reshape(-1, 3).mean(0): (z[0], z[1] - .4, z[2]))
    for i in range(24): a, h = r.random() * 6.28, r.random(); x, y, z, R = B[i % 6]; d = V3(math.cos(a), .25 + .9 * h, math.sin(a)); d /= np.linalg.norm(d); p = V3(x, y, z) + d * R * 1.04; o += dote(tonda(.115, 8, 6, 'caramella', RAPA), .3).t(T(*p)) if p[1] > .3 and not any(np.linalg.norm(p - V3(*q[:3])) < q[3] * .95 for j, q in enumerate(B) if j != i % 6) else Pz()
    return dote(o, .28)
@pezzo
def papa(): # their father, the woodcutter: 3.6 m tall, he looks towards -z; the right arm waves
    G = lambda p, mo=.2: dote(p, mo, .16); b = Pz(); ROSSO, SC, PL, BR = h_('#b8382f'), (.42, .36, .34), h_('#f0b58e'), h_('#8a5526')
    for s in (-1, 1): b += G(tubo([(s * .34, 1.75, 0), (s * .38, 1.0, 0), (s * .40, .42, .02)], [.36, .30, .27], 10, 'glassa', h_('#5a6b86'))) + G(tubo([(s * .40, .60, .02), (s * .41, .22, .02), (s * .42, .18, -.30), (s * .43, .17, -.52)], [.31, .29, .26, .16], 9, 'cioccolato', LATTE)) + G(tornio([(.34, 0), (.36, .06), (.33, .12)], 10, 'panna', (.95, .90, .82))).t(T(s * .40, .60, .02))
    pr = [(.62, 1.45), (.76, 1.62), (.80, 2.0), (.86, 2.4), (.84, 2.75), (.60, 3.02), (.28, 3.12)]; t = np.linspace(2 * PI, 0, 21); P = np.array([[(np.sin(a) * r, y, np.cos(a) * r * .80) for a in t] for r, y in pr]); b += G(volta(pelle(P, 'panna', ROSSO), lambda q: (q[0], .2, q[2])))
    for k in range(3): b += G(spinta([(math.sin(a) * rr * 1.012, y, math.cos(a) * rr * .81) for a in np.linspace(0, 2 * PI, 21)], .045, lambda a, k: 1 + 0 * a * k, 5, 'glassa', h_('#7a1f1c'), False)) if (y := (1.95, 2.3, 2.62)[k]) and (rr := (.795, .845, .85)[k]) else Pz()
    b += G(spinta([(math.sin(a) * .775, 1.62, math.cos(a) * .62) for a in np.linspace(0, 2 * PI, 21)], .085, lambda a, k: 1 + 0 * a * k, 6, 'cioccolato', SCURO, False)) + tonda(.10, 8, 5, 'zucchero', LIMONE).t(T(0, 1.62, -.70))
    for s in (-1, 1): b += G(tubo([(s * .34, 1.66, -.58), (s * .36, 2.3, -.72), (s * .36, 2.8, -.56), (s * .34, 3.02, -.20)], .07, 6, 'cioccolato', LATTE))
    b += G(tubo([(.74, 2.82, 0), (1.06, 2.30, .05), (.84, 1.86, -.28)], [.23, .20, .17], 9, 'panna', ROSSO)) + G(tonda(.18, 9, 6, 'glassa', PL)).t(T(.76, 1.80, -.36)) # one hand on his hip
    h = Pz(); h += G(tonda(.60, 18, 12, 'glassa', PL, .02, 2, 3, 1.0), .5).t(T(0, .62, 0)) + G(tonda(.15, 9, 6, 'glassa', h_('#e8987a')), .5).t(T(0, .60, -.62) @ S(1, .9, .9))
    h += G(tonda(.56, 16, 10, 'panna', BR, .16, 3.4, 5), .2).t(T(0, .28, -.16) @ S(1.04, .74, .86)) + G(tubo([(-.34, .40, -.56), (-.12, .47, -.66), (0, .44, -.68), (.12, .47, -.66), (.34, .40, -.56)], [.05, .11, .08, .11, .05], 7, 'panna', BR), .2)
    for s in (-1, 1): h += dote(tonda(.105, 10, 7, 'glassa', BIANCO)).t(T(s * .21, .80, -.50) @ S(1, 1.1, .5)) + dote(tonda(.060, 8, 6, 'caramella', NERO)).t(T(s * .20, .79, -.555) @ S(1, 1.1, .5)) + dote(tonda(.02, 5, 4, 'glassa', BIANCO), 0, .9).t(T(s * .20 - .02, .82, -.59)) + tubo([(s * .10, .98, -.55), (s * .22, 1.03, -.54), (s * .34, .97, -.47)], [.03, .05, .025], 5, 'panna', BR) + G(tonda(.14, 8, 6, 'glassa', h_('#f0a088')), .5).t(T(s * .60, .64, .02) @ S(.5, 1, .8))
    h += G(tonda(.655, 18, 8, 'panna', BR, .05, 4, 2, 1, -.25), .2).t(T(0, .76, .09)) + G(tornio([(.98, 0), (1.0, .05), (.66, .10), (.64, .34), (.56, .56), (.30, .66), (.01, .66)], 18, 'panna', h_('#4c7a50'))).t(T(0, 1.02, .02) @ RX(-.10)) + G(spinta([(.655 * math.sin(a), 1.17, .02 + .655 * math.cos(a)) for a in np.linspace(0, 2 * PI, 17)], .06, lambda a, k: 1 + 0 * a * k, 5, 'glassa', RAPA, False)) + G(tornio([(.94, .02), (.62, .08)], 18, 'panna', h_('#36593a'), 180)).t(T(0, 1.0, .02) @ RX(-.10))
    a = G(tubo([(0, 0, 0), (-.18, .46, -.05), (-.10, .92, -.12)], [.24, .20, .16], 9, 'panna', ROSSO)) + G(tonda(.20, 10, 7, 'glassa', PL)).t(T(-.08, 1.08, -.14) @ S(1, 1.2, .7)) + sum((G(tubo([(-.08 + .085 * (k - 1.5), 1.20, -.14), (-.08 + .12 * (k - 1.5), 1.42 - .03 * abs(k - 1.5), -.14)], [.055, .04], 6, 'glassa', PL)) for k in range(4)), Pz()) + G(tubo([(.10, 1.05, -.14), (.24, 1.20, -.14)], [.055, .04], 6, 'glassa', PL))
    return {'': (b, (0, 0, 0)), 'testa': (h, (0, 3.05, 0)), 'braccio': (a, (-.72, 2.80, 0))}
@pezzo
def griglia(): # the rack of the oven, from wall to wall (30.4 m), with the two rails it stands on; its top at y = 0
    o = Pz(); FE = (.98, .52, .16)
    for z in np.linspace(-3.1, 3.1, 9): o += dote(tubo([(-15.2, -.16, z), (0, -.20, z), (15.2, -.16, z)], .15, 6, 'caramella', FE), .4, .34)
    for x in (-15.0, -10.0, -5.0, 0, 5.0, 10.0, 15.0): o += dote(tubo([(x, -.42, -3.35), (x, -.42, 3.35)], .20 if abs(x) < 14 else .34, 6, 'caramella', FE), .4, .34)
    for s in (-1, 1):
        for z in (-2.2, 2.2): o += cubo(1.1, 1.3, .7, 'torrone', (.9, .82, .72), 'XxYyZz', .15).t(T(s * 15.1, -1.9, z))
    return o
@pezzo
def paracadute(): # the napkin of the basket: a square cloth full of wind, with four strings that meet in the hands (at 0, 0, 0)
    o = Pz(); f = lambda a, b: (3.1 * a * (1 - .10 * b * b), 3.5 + 1.35 * (1 - (abs(a) ** 2.2 + abs(b) ** 2.2) / 2) - .10 * math.cos(a * PI * 3) * abs(b), 3.1 * b * (1 - .10 * a * a))
    for i in range(6):
        for j in range(6):
            c = RAPA if i % 2 and j % 2 else h_('#f0a3a8') if i % 2 or j % 2 else BIANCO
            for s in (-1, 1): o += dote(telo(lambda a, b: tuple(V3(*f(-1 + (i + a) / 3, -1 + (j + b) / 3)) + V3(0, .02 * s, 0)), 3, 3, 'panna', c, (0, s, 0)), .55)
    for a in (-1, 1):
        for b in (-1, 1): p = V3(*f(a, b)); o += filo([p, p * V3(.62, .60, .62), V3(a * .42, .05, 0)], .035, (.9, .85, .75), 'glassa', 4) + tonda(.13, 7, 5, 'panna', BIANCO).t(T(*p))
    return o
