# The witch's house of gingerbread, at metre 3440 of the sweets course: the front with its doors of chocolate, the hall one drives through, the oven and its crooked chimney,
# the witch with her baker's shovel, the cage of candy canes, the cauldron. Places in metres of the road: x to the left (as one drives), y up from the road, z onwards from metre 3440.
# The hall and the oven are lit here once and for all (lamps, windows, fire, embers): the light is written in the points. Original design throughout.
from dolci_kit import *
CAT = {}
def pezzo(f): CAT[f.__name__] = f; return f
V3 = lambda *a: np.array(a, float); PANE, PIETRA = (1.35, 1.25, 1.1), (1.25, 1.18, 1.05)
def volta(p, verso): # turns every patch so that its front looks that way (a direction, or a point → direction)
    for q in p:
        a, b, c = q.v[q.f[:, 0]], q.v[q.f[:, 1]], q.v[q.f[:, 2]]; n = np.cross(b - a, c - a); m = (a + b + c) / 3; d = np.array([verso(x) for x in m], float) if callable(verso) else np.broadcast_to(np.array(verso, float), m.shape)
        if (n * d).sum() < 0: q.f = q.f[:, ::-1]
    return p
def telo(f, nu, nv, mat, c, verso, uv=None): # a surface from a function of (0..1, 0..1)
    P = np.array([[f(i / nu, j / nv) for j in range(nv + 1)] for i in range(nu + 1)], float); return volta(pelle(P, mat, c, uv=uv(P) if uv else None), verso)
XY, ZY, XZ = (lambda P: P[..., [0, 1]]), (lambda P: P[..., [2, 1]]), (lambda P: P[..., [0, 2]])
def lente(r, h, c, n=9, mat='glassa'): return tornio([(r * .55, 0), (r * .92, h * .22), (r, h * .5), (r * .92, h * .78), (r * .55, h), (.01, h * 1.06)], n, mat, c, 180) # a sugared button
def goccia(r, h, c, n=10): return tornio([(r * .90, 0), (r, h * .12), (r * .93, h * .4), (r * .66, h * .8), (r * .3, h * .97), (.01, h)], n, 'zucchero', c, 180) # a gumdrop
CARA = [RAPA, LIMONE, MENTA, LILLA, ARAN, CIELO, ROSA]

# ================= outside =================
LARGA, GRONDA, COLMO, PORTA, IMPOSTA, ALTA = 30., 21., 50., 15.8, 9.5, 20.5
arco = lambda x: IMPOSTA + (ALTA - IMPOSTA) * math.sqrt(max(0, 1 - (x / PORTA) ** 2)); falda = lambda x: COLMO - (COLMO - GRONDA) * abs(x) / LARGA
@pezzo
def casa_fuori():
    r = np.random.default_rng(7); o = Pz(); xs = [(x, 0) for x in np.linspace(-LARGA, -PORTA, 8)] + [(-PORTA * math.cos(t), 1) for t in np.linspace(0, PI, 25)] + [(x, 0) for x in np.linspace(PORTA, LARGA, 8)]
    P = np.array([[(x, (arco(x) if k else 0) + (falda(x) - (arco(x) if k else 0)) * j / 12, .10 * rm(V3(x, j * 3., 0), .3)) for j in range(13)] for x, k in xs]); o += volta(pelle(P, 'panpepato', PANE, uv=XY(P)), (0, 0, -1))
    bordo = [(-PORTA, y, 0) for y in np.linspace(0, IMPOSTA, 5)[:-1]] + [(-PORTA * math.cos(t), arco(PORTA * math.cos(t)), 0) for t in np.linspace(0, PI, 21)] + [(PORTA, y, 0) for y in np.linspace(IMPOSTA, 0, 5)[1:]]; B_ = np.array(bordo)
    o += volta(pelle(np.stack([B_ + V3(0, 0, z) for z in (0, 1.3, 2.7)]), 'panpepato', (1.1, 1., .9)), lambda q: (-q[0], 6 - q[1], 0))
    for s in (-1, 1): o += telo(lambda a, b: (s * LARGA, GRONDA * b, 168 * a), 14, 3, 'panpepato', PANE, (s, 0, 0), ZY)
    # the roof: rows of wafers one over the other, and icing like snow along the ridge
    for s in (-1, 1):
        for k in range(8): a, b = k / 8, (k + 1.12) / 8; y = lambda t: COLMO + 1.5 - (COLMO - GRONDA + 5.4) * t; o += telo(lambda u, v: (s * 36 * (a + (b - a) * v), y(a + (b - a) * v) + .55 * v, -4.6 + 174 * u), 22, 1, ('cialda', 'biscotto')[k % 2], (1.05 + .1 * (k % 3), 1, .9), (s * .6, 1, 0), XZ)
        n = 30; o += telo(lambda u, v: (s * 36 * v * (.30 + .10 * math.sin(u * 61) + .05 * math.sin(u * 143 + 2)), COLMO + 2.2 - (COLMO - GRONDA + 5.4) * v * (.30 + .10 * math.sin(u * 61) + .05 * math.sin(u * 143 + 2)) + .25 * math.sin(v * PI), -5.0 + 175 * u), 40, 3, 'glassa', BIANCO, (s * .6, 1, 0), XZ)
        o += telo(lambda u, v: (s * 36 * u, COLMO + .6 - (COLMO - GRONDA + 5.4) * u, -4.5 + 4.6 * v), 8, 1, 'cioccolato', (1.4, 1.3, 1.2), (0, -1, 0), XZ) # under the eaves
    # thick icing along the gable, dripping; sugared buttons on it
    g = [(x, COLMO + 1.0 - (COLMO - GRONDA + 5.4) / 36 * abs(x), -4.8) for x in np.linspace(-36, 36, 49)]; o += spinta(g, [1.15 + .28 * math.sin(i * 1.9) + .18 * math.sin(i * .7) for i in range(49)], lambda a, k: 1 + 0 * a * k, 8, 'glassa', BIANCO)
    for i, x in enumerate(np.linspace(-35, 35, 34)): y = COLMO + .4 - (COLMO - GRONDA + 5.4) / 36 * abs(x); l = 1.3 + 2.6 * r.random() ** 1.5; o += tubo([(x, y, -4.9), (x, y - l * .6, -4.95), (x, y - l, -4.95)], [.62, .42, .50], 6, 'glassa', BIANCO)
    for i, x in enumerate(np.linspace(-33, 33, 23)): y = COLMO + 1.6 - (COLMO - GRONDA + 5.4) / 36 * abs(x); o += dote(lente(1.25, 1.0, CARA[i % 7]), .1, 0, 0).t(T(x, y, -5.7) @ RX(-PI / 2))
    # the door: canes at its sides, gumdrops round the arch, two leaves of chocolate thrown open
    o += spinta([(q[0] * 1.045, q[1] * 1.045 + (.0 if q[1] < IMPOSTA else .2), -.35) for q in bordo], .62, lambda a, k: 1 + .16 * np.cos(4 * a + k * 90), 8, 'glassa', BIANCO)
    for i, t in enumerate(np.linspace(.10, PI - .10, 13)): o += dote(goccia(1.3, 1.7, CARA[(i * 3) % 7]), .5).t(T(-18.0 * math.cos(t), IMPOSTA + (ALTA - IMPOSTA + 2.4) * math.sin(t), -.4) @ RX(-PI / 2))
    for s in (-1, 1): o += dote(canna([(s * 18.6, y, -1.6) for y in np.linspace(0, 10.5, 12)], 1.25, [(BIANCO, 1.3), (RAPA, 1.1), (BIANCO, .5), (RAPA, .4)], .11, 'caramella', 3), .3) + dote(tonda(1.75, 14, 8, 'caramella', CARA[1 if s > 0 else 2]), .4).t(T(s * 18.6, 11.8, -1.6))
    def anta(s):
        a = Pz(); q = 15.4; al = lambda x: arco(PORTA - x) - .5; Q = np.array([[(x, y_ * al(x), z) for z in (0,)] for x in (0,) for y_ in (0,)]); o_ = Pz()
        for z, v in ((-.45, -1), (.45, 1)): R_ = np.array([[(x, al(x) * j / 6, z) for j in range(7)] for x in np.linspace(.1, q, 12)]); o_ += volta(pelle(R_, 'cioccolato', LATTE, uv=XY(R_)), (0, 0, v))
        B2 = np.array([(.1, 0)] + [(x, al(x)) for x in np.linspace(.1, q, 12)] + [(q, 0)]); o_ += volta(pelle(np.stack([np.c_[B2, np.full(len(B2), z)] for z in (-.45, .45)]), 'cioccolato', LATTE), lambda p: (p[0] - q / 2, p[1] - 8, 0))
        for i in range(3):
            for j in range(4):
                x, y = .7 + i * 4.9, .8 + j * 4.3; h = min(3.7, al(x + (4.2 if i == 0 else 0)) - y - .6, al(x) - y - .6)
                if h > 1.2:
                    for z in (-1, 1): o_ += cubo(4.3, .5, h, 'cioccolato', LATTE, 'XxYZz', .32).t(T(x + 2.15, y + h / 2, z * .42) @ RX(z * PI / 2))
        o_ += tonda(.7, 10, 6, 'glassa', LIMONE).t(T(q - 1.4, 8.4, -.9)) + tonda(.7, 10, 6, 'glassa', LIMONE).t(T(q - 1.4, 8.4, .9)); return o_
    for s in (-1, 1): o += anta(s).t(T(s * (PORTA + .5), 0, 3.4) @ RY(-PI / 2 + s * .30))
    # windows of boiled sugar, and lines of icing on the walls
    def oblo(x, y, R, spicchi):
        q = Pz(); n = len(spicchi)
        for i, c in enumerate(spicchi): t = np.linspace(i / n, (i + 1) / n, max(3, 24 // n) + 1) * 2 * PI; q += dote(volta(pelle(np.stack([np.stack([k * R * np.cos(t), k * R * np.sin(t), 0 * t - .25 * (1 - k)], 1) for k in (.02, .55, 1.)]), 'caramella', c), (0, 0, -1)), .4, .55)
        q += spinta([(R * 1.04 * math.cos(t), R * 1.04 * math.sin(t), -.15) for t in np.linspace(0, 2 * PI, 25)], .55, lambda a, k: 1 + .15 * np.cos(4 * a + k * 60), 6, 'glassa', BIANCO, False)
        for i in range(n): a = i / n * 2 * PI; q += filo([(0, 0, -.34), (R * math.cos(a), R * math.sin(a), -.2)], .2, n=5)
        return q.t(T(x, y, -.1))
    for s in (-1, 1): o += oblo(s * 24.2, 12.6, 3.6, [LIMONE, h_('#ffb35a')] * 2); o += dote(cubo(8.6, 1.0, 1.8, 'biscotto', (1.2, 1.1, 1)).t(T(s * 24.2, 7.0, -1.1)))
    for s in (-1, 1):
        for i in range(5): o += dote(goccia(.62, .9, CARA[(i * 2 + (s > 0)) % 7], 8), .5).t(T(s * 24.2 - 3.2 + i * 1.6, 8.0, -1.2))
    o += oblo(0, 33.4, 5.4, [RAPA, LIMONE, MENTA, LILLA, ARAN, CIELO])
    for s in (-1, 1):
        for a, b in (((29.4, .4), (29.4, 20.6)), ((19.4, 18.4), (29.4, 18.4)), ((20, 4.6), (29.4, 4.6)), ((8.2, 27.2), (21.6, 27.2)), ((8.6, 28), (14.6, 34.2)), ((3.4, 41.2), (7.6, 41.2))): L = np.linspace(0, 1, 9)[:, None]; q = np.array([a]) * (1 - L) + np.array([b]) * L; o += filo([(s * x + .12 * math.sin(i * 2.4), y + .12 * math.cos(i * 3.1), -.18) for i, (x, y) in enumerate(q)], .30, n=5)
        for i in range(5): o += dote(lente(.95, .7, CARA[(i + 3) % 7], 8), .1).t(T(s * (10.6 + 2.3 * i), 24.7 - .2 * i, -.1) @ RX(-PI / 2))
    for q in o: q.luce = q.luce if q.luce and q.luce[1] > 0 else ((q.luce or (0, 0, 0))[0], .16 if q.mat in ('panpepato', 'glassa', 'zucchero', 'caramella') else .10, (q.luce or (0, 0, 0))[2])
    # a crooked chimney of nougat, with a collar of icing
    y = 31.; x, z = -21., 26.
    for i in range(7): o += cubo(7.4 - .25 * i, 3.3, 7.4 - .25 * i, 'torrone', (1.05 - .08 * (i % 2),) * 3, 'XxYyZz', .4).t(T(x + .5 * math.sin(i * 1.3), y + 3.1 * i, z) @ RY(.16 * math.sin(i * 2.1)) @ RZ(.05 * math.sin(i * 1.7)))
    o += spinta([(x + 4.0 * math.cos(t), y + 22.2, z + 4.0 * math.sin(t)) for t in np.linspace(0, 2 * PI, 17)], [1.25 + .3 * math.sin(i * 2.2) for i in range(17)], lambda a, k: 1 + 0 * a * k, 7, 'glassa', BIANCO, False); return o

# ================= the hall =================
H0, H1, MX, MY = 2.7, 164., 25., 21.; soffitto = lambda x: MY + (MX - abs(x)) * .92; FX, FI, FA = 15.4, 5., 16.6; bocca = lambda x: FI + (FA - FI) * math.sqrt(max(0, 1 - (x / FX) ** 2))
def barattolo(r, h, c, n=11): return tornio([(r * .86, 0), (r, h * .08), (r, h * .62)], n, 'zuccherini', c, 180) + dote(tornio([(r, h * .62), (r, h * .74), (r * .74, h * .86), (r * .74, h * .90)], n, 'caramella', (.86, .95, .92), 180), .6) + tornio([(r * .86, h * .88), (r * .9, h * .92), (r * .86, h * .99), (.3, h * 1.02), (.01, h * 1.1)], n, 'biscotto', BIANCO)
def sacco(r, h, c): return tornio([(r * .8, 0), (r * 1.05, h * .15), (r, h * .55), (r * .62, h * .80), (r * .42, h * .86), (r * .66, h * 1.0), (r * .5, h * .98)], 14, 'panna', c, 180)
def dentro():
    r = np.random.default_rng(11); o = Pz(); verso = lambda q: (-q[0], 12 - q[1] if abs(q[0]) < 24 else 0, 0)
    for s in (-1, 1):
        o += telo(lambda a, b: (s * MX, MY * b, H0 + (H1 - H0) * a), 44, 7, 'panpepato', PANE, (-s, 0, 0), ZY) + telo(lambda a, b: (s * MX * (1 - b), soffitto(MX * (1 - b)), H0 + (H1 - H0) * a), 44, 7, 'cialda', (.86, .84, .84), (0, -1, 0), XZ)
        for i in range(40):
            for j in range(3): x0, x1 = 14.7 + j * 3.45, 14.7 + (j + 1) * 3.45; z0, z1 = H0 + i * 4.0325, H0 + (i + 1) * 4.0325; o += telo(lambda a, b: (s * (x0 + (x1 - x0) * b), .05, z0 + (z1 - z0) * a), 1, 1, ('panpepato', 'torrone')[(i + j) % 2], (1.1, 1.05, .95), (0, 1, 0), XZ)
        o += telo(lambda a, b: (s * (MX - .5 * math.sin(b * PI)), .1 + 1.5 * b, H0 + (H1 - H0) * a), 30, 2, 'glassa', BIANCO, (-s, .4, 0)) # skirting of icing
        for i in range(24): z = 8 + i * 6.6; o += dote(goccia(.75, 1.0, CARA[(i * 3 + (s > 0)) % 7], 8), .5).t(T(s * 24.2, 1.5, z)) # gumdrops all along it
    # the end wall round the mouth of the oven: bricks of nougat, and slabs of chocolate round the arch
    xs = [(x, 0) for x in np.linspace(-MX, -FX, 6)] + [(-FX * math.cos(t), 1) for t in np.linspace(0, PI, 25)] + [(x, 0) for x in np.linspace(FX, MX, 6)]; P = np.array([[(x, (bocca(x) if k else 0) + (soffitto(x) - (bocca(x) if k else 0)) * j / 9, H1) for j in range(10)] for x, k in xs]); o += volta(pelle(P, 'torrone', PIETRA, uv=XY(P)), (0, 0, -1))
    for i, t in enumerate(np.linspace(.04, PI - .04, 17)): o += cubo(2.9, 1.5, 3.2, 'cioccolato', LATTE, 'XxYyZz', .35).t(T(-(FX + 1.4) * math.cos(t), FI + (FA - FI + 1.5) * math.sin(t), H1 - .7) @ RZ(PI / 2 - t) @ RX(-PI / 2) @ T(0, -.7, 0))
    for s in (-1, 1):
        for i in range(2): o += cubo(3.2, 2.4, 1.6, 'cioccolato', LATTE, 'XxYyZz', .35).t(T(s * (FX + 1.5), .1 + 2.5 * i, H1 - .7))
    o += cubo(40, 1.6, 3.4, 'biscotto', (1.2, 1.1, .95), 'XxYyZz', .3).t(T(0, 21.0, H1 - 1.6)) # the mantelpiece, full of good things
    for i, x in enumerate((-17, -13, -8.6, 8.4, 12.6, 17)): o += barattolo(1.5, 4.2 + (i % 3) * .7, CARA[i], 12).t(T(x, 22.6, H1 - 1.8))
    o += dote(ciuffo(2.6, 3.4, 2.2, 7, 'panna', BIANCO, 24, 14), .4).t(T(-2.6, 22.6, H1 - 1.8)) + dote(tonda(2.2, 16, 10, 'fragola', BIANCO), .3).t(T(2.6, 24.7, H1 - 1.8))
    # six frames: columns of candy cane and beams of chocolate; lamps like sweets between them
    for k in range(6):
        z = 14 + 28.6 * k
        for s in (-1, 1): o += dote(canna([(s * 21.6, y, z) for y in np.linspace(.2, 20.4, 13)], 1.15, [(BIANCO, 1.2), ((RAPA, h_('#3f9f6a'), ARAN)[k % 3], 1.2)] * 2, .085, 'caramella', 3, False), .3) + tornio([(1.9, 0), (2.0, .5), (1.5, 1.1)], 12, 'glassa', BIANCO).t(T(s * 21.6, .05, z)) + tornio([(1.3, 0), (2.1, .8), (2.2, 1.5)], 12, 'glassa', BIANCO).t(T(s * 21.6, 19.4, z))
        o += tubo([(x, 21.4 + .5 * math.cos(x * .07), z) for x in np.linspace(-24, 24, 13)], .95, 8, 'cioccolato', (1.3, 1.2, 1.1), False)
        for s in (-1, 1): o += tubo([(s * 23.4, 21.6, z), (s * 12, 32.2, z), (0, 43.2, z)], .7, 7, 'cioccolato', (1.3, 1.2, 1.1), False)
        o += filo([(x, 20.5 - 1.6 * math.sin((x + 24) / 48 * PI * 4) ** 2, z) for x in np.linspace(-22, 22, 33)], .22, n=4)
    for k in range(5): z = 28.3 + 28.6 * k; c = [LIMONE, ROSA, h_('#ffd9a0'), MENTA, LIMONE][k]; o += tubo([(0, 42, z), (0, 26.4, z)], .10, 4, 'cioccolato', SCURO) + dote(tonda(2.3, 16, 10, 'caramella', c), .5, .95).t(T(0, 24, z)) + tornio([(1.5, 0), (1.1, .7), (.2, 1.1)], 12, 'glassa', BIANCO).t(T(0, 25.8, z))
    # windows of boiled sugar
    for s in (-1, 1):
        for k in range(5):
            z = 28.3 + 28.6 * k; c = CARA[(k * 2 + (s > 0)) % 7]
            if z > 150 and s < 0: continue
            o += dote(telo(lambda a, b: (s * 24.86, 14.4 + 3.1 * b * math.sin(a * 2 * PI), z + 3.1 * b * math.cos(a * 2 * PI)), 20, 2, 'caramella', c, (-s, 0, 0)), .4, .9) + spinta([(s * 24.7, 14.4 + 3.3 * math.sin(t), z + 3.3 * math.cos(t)) for t in np.linspace(0, 2 * PI, 21)], .42, lambda a, k: 1 + 0 * a * k, 6, 'glassa', BIANCO, False) + filo([(s * 24.6, 11.4, z), (s * 24.6, 17.4, z)], .18, n=4) + filo([(s * 24.6, 14.4, z - 3), (s * 24.6, 14.4, z + 3)], .18, n=4)
    # left: the pantry, shelves of jars; right: the bench with bowls, sacks and biscuits
    for y in (4.9, 9.4): o += cubo(3.6, .5, 118, 'cioccolato', (1.5, 1.35, 1.2), 'XxYyZz', .1).t(T(23.2, y, 76))
    for j, y in enumerate((5.4, 9.9)):
        for i in range(17):
            z = 20 + i * 7.0 + r.random() * 1.6; q = r.random()
            if j and abs((z - 28.3) % 28.6 - 0) < 3.8 or j and abs((z - 28.3) % 28.6 - 28.6) < 3.8: continue
            if q < .62: h = 2.6 + 1.1 * r.random(); o += barattolo(1.05 + .3 * r.random(), h, CARA[r.integers(7)]).t(T(23.0, y, z))
            elif q < .82:
                for k in range(4): o += tornio([(1.0, 0), (1.12, .22), (1.0, .46), (.01, .5)], 12, 'biscotto', (1.1 - .12 * (k % 2),) * 3).t(T(23.0 + .12 * math.sin(k * 3), y + .47 * k, z))
            else: o += dote(ciuffo(1.2, 1.8, 2.2, 6, 'panna', CARA[r.integers(7)], 16, 10), .4).t(T(23, y, z))
    for i in range(7): o += sacco(2.1, 4.2, (.95, .88, .74) if i % 2 else (.98, .80, .78)).t(T(21.4 + 1.3 * (i % 2), .05, 34 + i * 9.5) @ RY(i * 1.3))
    o += cubo(5.2, .8, 74, 'biscotto', (1.2, 1.1, .95), 'XxYyZz', .2).t(T(-22.2, 5.6, 50)) + cubo(4.4, 5.6, 72, 'panpepato', (1.0, .92, .8), 'XxYZz').t(T(-22.6, 0, 50))
    for i, z in enumerate((18, 26, 40, 48, 58, 70, 80)):
        if i % 3 == 0: o += tornio([(.8, 0), (1.7, .7), (2.1, 1.9), (2.15, 2.1), (1.9, 1.9), (1.4, 1.5), (.01, 1.45)], 16, 'glassa', (MENTA, ROSA, CIELO)[i % 3]).t(T(-21.8, 6.4, z)) + dote(ciuffo(1.5, 1.7, 2, 6, 'panna', BIANCO, 14, 9), .4).t(T(-21.8, 7.7, z))
        elif i % 3 == 1: o += tubo([(-21.8, 6.9, z - 2.4), (-21.8, 6.9, z + 2.4)], .52, 10, 'biscotto') + tubo([(-21.8, 6.9, z - 3.4), (-21.8, 6.9, z + 3.4)], .2, 6, 'cioccolato')
        else:
            for k in range(5): o += tornio([(1.2, 0), (1.35, .25), (1.2, .52), (.01, .55)], 12, 'biscotto', (1.12 - .1 * (k % 2),) * 3).t(T(-21.8 + .15 * math.sin(k * 2), 6.4 + .52 * k, z))
    return o
def lampade(bpy, sc, w, L, amb): # [(kind, place, colour, power, size)] in places of the house
    w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (*amb, 1); bg.inputs[1].default_value = 1
    for p, c, e, r in L: q = bpy.data.lights.new('l', 'POINT'); q.color = c; q.energy = e; q.shadow_soft_size = r; o = bpy.data.objects.new('l', q); o.location = (p[0], -p[2], p[1]); sc.collection.objects.link(o)
def accendi(L, amb, rif, alb=.55, camp=96): # the light of a closed room, point by point
    def f(bpy, sc, w, mesh, cuoci, appiana, v, f_, c, m):
        ob = mesh('d', v, f_); lampade(bpy, sc, w, L, amb); mt = bpy.data.materials.new('m'); mt.use_nodes = True; b = next(n for n in mt.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (alb, alb * .86, alb * .70, 1); b.inputs['Roughness'].default_value = 1
        for k in ('Specular IOR Level', 'Specular'):
            if k in b.inputs: b.inputs[k].default_value = 0
        ob.data.materials.append(mt); sc.cycles.samples = camp; sc.cycles.max_bounces = 4; E = cuoci(ob, 'DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}); E = appiana(v, f_, np.maximum(E, 0), 2); I = E.max(1, keepdims=True) + 1e-6; print('   luce: mediana %.3f  90%% %.3f' % (np.median(I), np.quantile(I, .9))); acceso = m[:, 2:3] > .5
        t = np.clip(I / rif, 0, 1.6) ** .95 / 1.6 ** .95; h = E / I; h = h.mean(1, keepdims=True) * .30 + h * .70; c = np.where(acceso, c, c * h); m[:, 2] = np.where(acceso[:, 0], m[:, 2], t[:, 0]); return c
    return f
FUOCO, CALDA, VERDE = (1., .34, .10), (1., .80, .58), (.42, 1., .30)
@pezzo
def casa_dentro():
    L = [((0, 22, 28.3 + 28.6 * k), CALDA, 11000, 2.2) for k in range(5)] + [((0, 7, 170), FUOCO, 60000, 5), ((0, 12, 156), FUOCO, 9000, 4), ((-15, 9, 112), VERDE, 6000, 2.5), ((0, 14, -6), (1., .86, .74), 26000, 6)]
    L += [((s * 21.5, 14.4, 28.3 + 28.6 * k), CARA[(k * 2 + (s > 0)) % 7], 2600, 1.5) for s in (-1, 1) for k in range(5)]; return {'': (dentro(), (0, 0, 0)), 'luci': accendi(L, (.07, .06, .06), 1.25)}

# ================= the oven and the crooked chimney =================
F1, F2 = 244., 284.; rampa = lambda z: 12 * max(0, min(1, (z - F1) / 36)) ** 1.5
def sezione(a, z): # the vault: a 0..1 from the left foot to the right one
    k = max(0., (z - F1) / (F2 - F1)); w = FX - 2.6 * k; y0 = rampa(z) if k else 0; i, t = FI, FA + 1.0 * k; l = .20
    if a < l: x, y = w, i * a / l
    elif a > 1 - l: x, y = -w, i * (1 - a) / l
    else: q = (a - l) / (1 - 2 * l) * PI; x, y = w * math.cos(q), i + (t - i) * math.sin(q)
    return x, y0 + y, z
@pezzo
def casa_forno():
    r = np.random.default_rng(5); o = telo(lambda a, b: sezione(b, H1 + (F2 - H1) * a), 44, 22, 'torrone', PIETRA, lambda q: (-q[0], rampa(q[2]) + 7 - q[1], 0), lambda P: np.stack([P[..., 2], np.cumsum(np.concatenate([np.zeros((P.shape[0], 1)), np.linalg.norm(np.diff(P, axis=1), axis=2)], 1), 1)], -1))
    # ribs of chocolate, every eight metres
    for z in np.arange(H1 + 8, F2, 13): o += volta(pelle(np.stack([np.array([V3(*sezione(b, z + d)) * V3(k, 1, 1) - V3(0, (1 - k) * 8, 0) for b in np.linspace(0, 1, 23)]) for d, k in ((-.8, 1.), (-.6, .955), (.6, .955), (.8, 1.))]), 'cioccolato', LATTE), lambda q: (-q[0], rampa(q[2]) + 6 - q[1], 0))
    # the beds of embers along the sides: crust and glow
    for s in (-1, 1):
        nz, nx = 62, 5; P = np.zeros((nz + 1, nx + 1, 3)); C = np.zeros((nz + 1, nx + 1, 3)); L = np.zeros((nz + 1, nx + 1))
        for i in range(nz + 1):
            for j in range(nx + 1): z = H1 + 1 + (F1 - H1 - 4) * i / nz; a = j / nx; x = s * (11.9 + 3.4 * a); h = (.05 + 1.7 * a ** .8 * (.75 + .5 * float(rm(V3(z * .9, a * 3, s), 1.)))) if j else .02; P[i, j] = (x, h, z); k = float(rm(V3(z * 1.3, a * 4, s + 5), 1.1)); g = min(1, max(0, .45 + 1.1 * k)); C[i, j] = np.array((1., .16, .015)) * (1 - g) * .6 + np.array((1., .46, .07)) * g; L[i, j] = .25 + .75 * g
        p = volta(pelle(P, 'zucchero', BIANCO), (0, 1, 0)); p[0].c = C.reshape(-1, 3); p[0].luce = (.0, .99, 0); o += p
    # the way up: planks of biscuit with arrows of icing
    P = np.array([[(x, rampa(z) + .04, z) for x in np.linspace(-14.4, 14.4, 9)] for z in np.linspace(F1 - 1, F1 + 36, 20)]); o += volta(pelle(P, 'biscotto', (1.15, 1.1, 1), uv=XZ(P)), (0, 1, 0))
    for k in range(4):
        z = F1 + 5 + k * 8
        for s in (-1, 1): o += dote(volta(pelle(np.array([[(s * x, rampa(z + 4.4 - x * .62 + d) + .10, z + 4.4 - x * .62 + d) for d in (0, 1.5)] for x in np.linspace(0, 7, 6)]), 'glassa', LIMONE), (0, 1, 0)), 0, .85)
    # its mouth, with a collar of icing
    o += dote(spinta([V3(*sezione(b, F2 + .2)) * V3(1.03, 1, 1) + V3(0, .3, 0) for b in np.linspace(0, 1, 31)], [1.2 + .3 * math.sin(i * 2.1) for i in range(31)], lambda a, k: 1 + 0 * a * k, 8, 'glassa', BIANCO), 0, 0)
    L = [((s * 12.6, 2.6, z), FUOCO, 5200, 1.6) for s in (-1, 1) for z in range(170, 244, 14)] + [((0, 24, 290), (1., .84, .74), 22000, 6), ((0, 9, 160), CALDA, 5000, 4)]; return {'': (o, (0, 0, 0)), 'luci': accendi(L, (.02, .012, .01), 7.5)}

# ================= the witch =================
PELLE, VIOLA, NERO = h_('#f2b48c'), h_('#6d4a9c'), (.05, .04, .06)
@pezzo
def strega(): # a plump, merry old lady, 17 m tall with her hat; she looks towards -z; parts: head, two arms (they hold the shovel)
    G = lambda p, mo=.25: dote(p, mo, .30); b = Pz()
    for s in (-1, 1): b += G(canna([(s * 1.5, y, 0) for y in np.linspace(.5, 3.4, 6)], .52, [(BIANCO, 1), (RAPA, 1)] * 2, .0, 'glassa', 3, False)) + G(tubo([(s * 1.5, .55, .5), (s * 1.55, .5, -.8), (s * 1.6, .55, -1.9), (s * 1.62, 1.05, -2.6)], [.62, .66, .46, .16], 9, 'cioccolato', LATTE)) + tonda(.32, 8, 5, 'caramella', RAPA).t(T(s * 1.62, 1.25, -2.65))
    pr = [(4.3, 2.0), (4.9, 1.9), (4.75, 2.9), (4.2, 4.6), (3.4, 6.6), (2.55, 8.4), (2.35, 9.0), (2.65, 10.0), (2.6, 11.2), (1.9, 12.0), (.9, 12.3)]; n = 28; t = np.linspace(2 * PI, 0, n + 1); P = np.array([[(np.sin(a) * r * (1 + .05 * math.cos(9 * a) * max(0, 1 - (y - 2) / 6)), y, np.cos(a) * r * .92 * (1 + .05 * math.cos(9 * a) * max(0, 1 - (y - 2) / 6))) for a in t] for r, y in pr]); b += G(volta(pelle(P, 'glassa', VIOLA), lambda q: (q[0], 0, q[2])))
    b += G(spinta([(4.85 * math.sin(a), 2.0 + .12 * math.cos(9 * a), 4.5 * math.cos(a)) for a in np.linspace(0, 2 * PI, 37)], .42, lambda a, k: 1 + .2 * np.cos(4 * a + k * 150), 6, 'panna', BIANCO, False)) # lace of cream on the hem
    A = np.array([[(np.sin(a) * r * 1.035, y, -np.cos(a) * r * .955) for a in np.linspace(-.62, .62, 7)] for r, y in [(4.75, 2.9), (4.2, 4.6), (3.4, 6.6), (2.6, 8.3), (2.5, 9.3), (2.7, 10.3)]]); b += G(volta(pelle(A, 'panna', (1, .97, .92)), (0, 0, -1))) # the apron
    b += G(spinta([(2.62 * math.sin(a), 8.6, 2.42 * math.cos(a)) for a in np.linspace(0, 2 * PI, 25)], .3, lambda a, k: 1 + 0 * a * k, 6, 'glassa', LIMONE, False)) + sum((G(tonda(.34, 8, 5, 'caramella', CARA[i])).t(T(0, 9.6 + .75 * i, -2.72 + .05 * i)) for i in range(3)), Pz())
    b += G(spinta([(2.15 * math.sin(a), 11.75 + .1 * math.cos(7 * a), 1.95 * math.cos(a)) for a in np.linspace(0, 2 * PI, 25)], .5, lambda a, k: 1 + .2 * np.cos(4 * a + k * 100), 6, 'panna', BIANCO, False)) # collar
    # the head: around its own middle, the neck at (0, 12.3, 0)
    h = Pz(); h += G(tonda(2.45, 24, 16, 'glassa', PELLE, .02, .7, 3, .98), .5).t(T(0, 2.1, 0)); h += G(tonda(1.35, 14, 9, 'glassa', PELLE), .5).t(T(0, .62, -.75) @ S(1.05, .62, .9))
    for s in (-1, 1):
        h += G(tonda(.72, 12, 8, 'glassa', h_('#f08a86')), .5).t(T(s * 1.45, 1.35, -1.72) @ S(1, .82, .55)) # cheeks
        h += dote(tonda(.60, 14, 10, 'glassa', BIANCO)).t(T(s * .86, 2.55, -2.02) @ S(1, 1.08, .55)) + dote(tonda(.30, 10, 7, 'caramella', NERO)).t(T(s * .80, 2.52, -2.34) @ S(1, 1.1, .5)) + dote(tonda(.10, 6, 4, 'glassa', BIANCO), 0, .9).t(T(s * .80 - .1, 2.66, -2.50))
        h += spinta([(s * .86 + .80 * math.cos(a), 2.5 + .80 * math.sin(a), -2.42) for a in np.linspace(0, 2 * PI, 21)], .10, lambda a, k: 1 + 0 * a * k, 5, 'cioccolato', SCURO, False) + tubo([(s * 1.66, 2.5, -2.42), (s * 2.35, 2.6, -1.0)], .08, 5, 'cioccolato', SCURO)
        h += tubo([(s * .35, 3.52, -2.22), (s * .85, 3.74, -2.16), (s * 1.42, 3.50, -1.92)], [.14, .19, .10], 6, 'panna', (.92, .90, .95)) # brows
        h += G(tonda(1.25, 14, 9, 'panna', (.90, .86, .96), .22, 1.6, 4 + s), .4).t(T(s * 2.2, 1.7, .55) @ S(.8, 1.35, 1)) + G(tonda(.95, 12, 8, 'panna', (.90, .86, .96), .22, 1.6, 8 + s), .4).t(T(s * 2.45, .2, .75))
    h += G(tubo([(0, 2.15, -2.2), (0, 1.98, -2.95), (0, 1.66, -3.55), (0, 1.25, -3.75)], [.52, .56, .44, .20], 12, 'glassa', h_('#ee9c78')), .6) # her nose
    h += tubo([(-.86, .98, -2.02), (-.45, .72, -2.22), (0, .64, -2.28), (.45, .72, -2.22), (.86, .98, -2.02)], [.06, .13, .15, .13, .06], 7, 'fragola') + cubo(.26, .3, .12, 'glassa', BIANCO).t(T(.22, .62, -2.42)) # a smile with one tooth
    pr = [(4.5, .10), (4.55, .24), (3.2, .5), (2.6, .62), (2.42, 1.2)]; h += dote(tornio([(1.6, .0), (4.52, .02)], 26, 'cioccolato', LATTE)).t(T(0, 3.44, .1)) + dote(tornio(pr, 26, 'cioccolato', LATTE, 180)).t(T(0, 3.35, .1))
    q = curva([(0, 4.4, .1), (0, 6.2, .25), (.25, 7.9, .8), (1.1, 9.2, 1.5), (2.3, 9.7, 1.9)], 12); h += dote(spinta(q, np.array([2.44, 2.2, 1.96, 1.7, 1.45, 1.22, 1.0, .82, .66, .5, .34, .18]), lambda a, k: 1 + .03 * np.cos(3 * a + k * 20), 18, 'cioccolato', LATTE)) + dote(tornio([(2.52, 0), (2.56, .35), (2.44, .72)], 24, 'glassa', RAPA)).t(T(0, 4.0, .1)) + dote(tonda(.62, 12, 8, 'caramella', LIMONE), .3).t(T(2.55, 9.75, 2.0))
    h += spinta([(4.5 * math.cos(a), 3.52 - .10 * math.cos(11 * a), .1 + 4.5 * math.sin(a)) for a in np.linspace(0, 2 * PI, 45)], .20, lambda a, k: 1 + 0 * a * k, 5, 'glassa', BIANCO, False)
    for i in range(5): a = -PI / 2 + (i - 2) * .55; h += dote(lente(.34, .3, CARA[i], 8)).t(T(3.4 * math.cos(a), 3.86, .1 + 3.4 * math.sin(a)))
    # the arms: from the shoulder (at the origin) straight ahead towards -z, 6 m, with a sleeve and a hand
    def braccio(s): a = G(tubo([(0, 0, .3), (0, -.1, -1.6), (0, -.1, -3.6), (0, -.05, -4.3)], [.86, .92, 1.12, 1.35], 12, 'glassa', VIOLA)) + G(spinta([(1.36 * math.cos(k), -.05 + 1.36 * math.sin(k), -4.35) for k in np.linspace(0, 2 * PI, 19)], .24, lambda a, k: 1 + .2 * np.cos(4 * a + k * 60), 5, 'panna', BIANCO, False)); a += G(tubo([(0, 0, -4.1), (0, 0, -5.3)], [.42, .40], 9, 'glassa', PELLE), .5) + G(tonda(.72, 12, 8, 'glassa', PELLE), .5).t(T(0, 0, -5.8) @ S(1, .9, 1.1)); return a + sum((G(tubo([(.42 * j, .35, -6.0), (.44 * j, .1, -6.65), (.40 * j, -.45, -6.6)], .20, 6, 'glassa', PELLE), .5) for j in (-1, 0, 1)), Pz())
    for q in h + b: q.luce = q.luce if q.luce and q.luce[1] > .2 else ((q.luce or (0,))[0], .30, 0)
    return {'': (b, (0, 0, 0)), 'testa': (h, (0, 12.2, 0)), 'braccio_d': (braccio(-1), (-2.35, 10.9, -.2)), 'braccio_s': (braccio(1), (2.35, 10.9, -.2))}
@pezzo
def pala(): # the baker's shovel: the blade lies flat at the origin (7 x 8 m), its handle goes back along +z
    B_ = sagoma([(-3.5, -3.0), (-2.6, -4.0), (2.6, -4.0), (3.5, -3.0), (3.5, 2.6), (2.0, 4.0), (-2.0, 4.0), (-3.5, 2.6)], .55, 'biscotto', (1.25, 1.12, .95), .05).t(RX(PI / 2) @ S(1, 1, -1) @ T(0, 0, 0)); volta(B_, lambda q: (0, q[1] - .27, 0)); Q = np.array([[(x * (1 if abs(z) < 2.6 else .78 if abs(z) > 3.4 else .93), -.02, z) for x in np.linspace(-3.5, 3.5, 6)] for z in np.linspace(-4, 4, 8)]); B_ += volta(pelle(Q, 'biscotto', (1.25, 1.12, .95), uv=XZ(Q)), (0, -1, 0)); B_ += filo([(-2.6, .0, -4), (2.6, .0, -4), (3.5, 0, -3), (3.5, 0, 2.6), (2, 0, 4), (-2, 0, 4), (-3.5, 0, 2.6), (-3.5, 0, -3), (-2.6, 0, -4)], .22, n=5); B_ += tubo([(0, .3, 4.4), (0, -.05, 2.2), (0, -.06, -.6)], [.42, .38, .16], 7, 'cialda', (1.05, .95, .8)); L = tubo([(0, .3, 3.2), (0, .45, 6), (0, .5, 32)], [.42, .40, .46], 9, 'cialda', (1.05, .95, .8)) + tubo([(0, .5, 32), (0, .5, 32.6)], [.62, .5], 10, 'cioccolato')
    for q in B_ + L: q.luce = (.1, .22, 0)
    return B_ + L + sum((filo([(x, .60 - .05, z) for z in (-3.0, 2.6)], .12, n=4) for x in (-2.0, 0, 2.0) for _ in (0,)), Pz())
# ================= cage, cauldron =================
@pezzo
def gabbia(): # the floor and the roof (the canes are copies of 'stecca')
    o = dote(tornio([(3.5, 0), (3.7, .2), (3.7, .7), (3.45, .9), (.01, .95)], 24, 'biscotto', BIANCO)); return o + dote(spinta([(3.6 * math.cos(a), .95, 3.6 * math.sin(a)) for a in np.linspace(0, 2 * PI, 33)], .26, lambda a, k: 1 + .2 * np.cos(4 * a + k * 90), 6, 'panna', BIANCO, False))
@pezzo
def gabbia_su():
    o = dote(tornio([(3.9, 0), (3.95, .35), (3.3, 1.15), (2.1, 2.2), (.9, 2.9), (.01, 3.0)], 24, 'glassa', ROSA, 180), .2) + dote(spinta([(3.85 * math.cos(a), .02 - .16 * math.cos(9 * a), 3.85 * math.sin(a)) for a in np.linspace(0, 2 * PI, 46)], .32, lambda a, k: 1 + 0 * a * k, 6, 'glassa', BIANCO, False)); o += dote(tonda(.7, 12, 8, 'fragola'), .3).t(T(0, 3.5, 0));
    for i in range(9): a = i / 9 * 2 * PI; o += dote(lente(.36, .3, CARA[i % 7], 8)).t(T(2.9 * math.cos(a), 1.52, 2.9 * math.sin(a)))
    return o + tubo([(0, 0, 0), (0, -1.0, 0)], .08, 4, 'cioccolato')
@pezzo
def stecca(): return dote(canna([(0, y, 0) for y in np.linspace(0, 6.4, 9)], .24, [(BIANCO, 1), (RAPA, 1)] * 2, .30, 'caramella', 2), .3)
@pezzo
def calderone(): # an iron pot (of dark chocolate) over logs of cinnamon; the brew itself is drawn by the game at y = 6.3, radius 4.3
    n = 28; o = dote(tornio([(1.4, 1.5), (3.6, 2.1), (4.9, 3.6), (5.15, 5.0), (4.85, 6.4), (4.6, 6.9), (4.95, 7.3), (5.2, 7.55), (4.9, 7.75), (4.45, 7.5), (4.4, 6.0)], n, 'cioccolato', (.55, .5, .52), 40))
    for s in (-1, 1): o += tubo([(s * 4.9, 6.2, -1), (s * 6.1, 6.0, -.6), (s * 6.1, 6.0, .6), (s * 4.9, 6.2, 1)], .32, 7, 'cioccolato', SCURO)
    for i in range(3): a = i / 3 * 2 * PI + .5; o += tubo([(3.4 * math.cos(a), 2.4, 3.4 * math.sin(a)), (4.3 * math.cos(a), 0, 4.3 * math.sin(a))], [.55, .42], 7, 'cioccolato', SCURO)
    for i in range(5): a = i / 5 * 2 * PI; o += tubo([(.4 * math.cos(a), .9, .4 * math.sin(a)), (4.8 * math.cos(a), .45, 4.8 * math.sin(a))], .46, 7, 'corteccia', (1.3, 1.1, 1))
    for i in range(16): a = i / 16 * 2 * PI + .2; o += dote(lente(.42, .35, CARA[i % 7], 8)).t(T(5.05 * math.cos(a), 5.0, 5.05 * math.sin(a)) @ RY(-a) @ RZ(-PI / 2))
    q = [(1.2, 6.0, .6), (2.6, 9.4, 1.4), (3.7, 12.0, 2.0)]; return o + tubo(q, .28, 7, 'cialda') # her long spoon
