# The witch's house of gingerbread, at metre 3440 of the sweets course: the front with its doors of chocolate, the hall one drives through, the oven and its crooked chimney,
# the witch with her baker's shovel, the cage of candy canes, the cauldron. Places in metres of the road: x to the left (as one drives), y up from the road, z onwards from metre 3440.
# The hall, the cellar and the oven are lit here once and for all (lamps, windows, jars that glow): the light is written in the points. Original design throughout.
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
GRANDE = .52 # (the nougat of the big walls: larger nuts)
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
    for s in (-1, 1): o += telo(lambda a, b: (s * LARGA, -1.2 + (GRONDA + 1.2) * b, 262 * a), 20, 3, 'panpepato', PANE, (s, 0, 0), ZY)
    # the roof: rows of wafers one over the other, and icing like snow along the ridge
    for s in (-1, 1):
        for k in range(8): a, b = k / 8, (k + 1.12) / 8; y = lambda t: COLMO + 1.5 - (COLMO - GRONDA + 5.4) * t; o += telo(lambda u, v: (s * 36 * (a + (b - a) * v), y(a + (b - a) * v) + .55 * v, -4.6 + 268 * u), 30, 1, ('cialda', 'biscotto')[k % 2], (1.05 + .1 * (k % 3), 1, .9), (s * .6, 1, 0), XZ)
        n = 30; o += telo(lambda u, v: (s * 36 * v * (.30 + .10 * math.sin(u * 61) + .05 * math.sin(u * 143 + 2)), COLMO + 2.2 - (COLMO - GRONDA + 5.4) * v * (.30 + .10 * math.sin(u * 61) + .05 * math.sin(u * 143 + 2)) + .25 * math.sin(v * PI), -5.0 + 269 * u), 56, 3, 'glassa', BIANCO, (s * .6, 1, 0), XZ)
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

# ================= the hall, and the four ways through it =================
# The road goes straight on, towards the witch. From its left edge a way climbs to a gallery, runs along it over the hall and comes down on a slide of icing; from the right edge another one
# goes down into the cellar of the jams; a third one, on the left, is a secret: a shelf of jars sinks into the floor and lets one into the passage under the gallery.
# U*: how far across a way runs, Y*: how high, at z metres from the door. The same numbers are in game/dolci_vie.js
H0, H1, MX, MY = 2.7, 258., 25., 21.; soffitto = lambda x: MY + (MX - abs(x)) * .92; FX, FI, FA = 15.4, 5., 16.6; bocca = lambda x: FI + (FA - FI) * math.sqrt(max(0, 1 - (x / FX) ** 2))
def sm(t): t = max(0., min(1., t)); return t * t * (3 - 2 * t)
def dolce_(t, r=.25): # from 0 to 1 at an even slope, with its two ends rounded
    t = max(0., min(1., t)); v = 1 / (1 - r); return v * t * t / (2 * r) if t < r else 1 - v * (1 - t) ** 2 / (2 * r) if t > 1 - r else v * (t - r / 2)
va_e_torna = lambda z, a, b, l: sm((z - a) / l) - sm((z - b) / l)
Usu = lambda z: 8.5 + 12 * va_e_torna(z, 12, 206, 48); Ysu = lambda z: 9.5 * (dolce_((z - 54) / 40) - dolce_((z - 172) / 40))
Ugi = lambda z: -8.5 - 12 * va_e_torna(z, 12, 206, 48) + 3.6 * va_e_torna(z, 92, 148, 26); Ygi = lambda z: -Ysu(z)
Ula = lambda z: 8.5 + 12.4 * va_e_torna(z, 78, 150, 40); piatto = lambda z: 0.
TELAI = (25, 55, 90, 112, 134, 156, 178); BX = 17.0 # the frames of the hall; where the gallery begins
BUCHI = ((54, 78), (186, 214)); BU = (16.2, 24.8) # the openings in the floor on the right
def gallone(z0, U, Y, c, w=2.4, luce=.85): # an arrow of icing on the floor, along a way
    a = math.atan(U(z0 + .5) - U(z0 - .5)); o = Pz()
    def q(lx, lz): z = z0 + lz * math.cos(a) - lx * math.sin(a); return U(z0) + lx * math.cos(a) + lz * math.sin(a), Y(z) + .09, z
    for s in (-1, 1): o += volta(pelle(np.array([[q(s * x, 1.5 - x * .62 + d) for d in (0, 1.15)] for x in np.linspace(0, w, 4)]), 'glassa', c), (0, 1, 0))
    return dote(o, 0, luce)
def barattolo(r, h, c, n=11): return tornio([(r * .86, 0), (r, h * .08), (r, h * .62)], n, 'zuccherini', c, 180) + dote(tornio([(r, h * .62), (r, h * .74), (r * .74, h * .86), (r * .74, h * .90)], n, 'caramella', (.86, .95, .92), 180), .6) + tornio([(r * .86, h * .88), (r * .9, h * .92), (r * .86, h * .99), (.3, h * 1.02), (.01, h * 1.1)], n, 'biscotto', BIANCO)
def sacco(r, h, c): return tornio([(r * .8, 0), (r * 1.05, h * .15), (r, h * .55), (r * .62, h * .80), (r * .42, h * .86), (r * .66, h * 1.0), (r * .5, h * .98)], 12, 'panna', c, 180)
def pila_(n, r=1.0): return sum((tornio([(r, 0), (r * 1.12, .22), (r, .46), (.01, .5)], 11, 'biscotto', (1.1 - .12 * (k % 2),) * 3).t(T(.12 * math.sin(k * 3), .47 * k, 0)) for k in range(n)), Pz())
def scaffale(z0, z1, r, vuoto=None): # shelves one looks through: boards and jars, no back
    L = z1 - z0; m = (z0 + z1) / 2; o = Pz(); X_ = 16.0; LEGNO = (1.5, 1.35, 1.2)
    for y in (.0, 2.85, 5.65): o += cubo(2.0, .3, L, 'cioccolato', LEGNO, 'XxYyZz', .08).t(T(X_, y + .02, m))
    o += cubo(2.2, .4, L, 'cioccolato', LEGNO, 'XxYyZz', .1).t(T(X_, 8.35, m))
    for z in (z0 + .2, z1 - .2): o += cubo(2.0, 8.4, .4, 'cioccolato', LEGNO, 'XxZz', .1).t(T(X_, 0, z))
    for j, y in enumerate((.32, 3.17, 5.97)):
        n = int((L - 1.6) / 2.75)
        for i in range(n): z = z0 + 1.6 + (i + .5) * (L - 3.2) / n + .3 * (r.random() - .5); o += (barattolo(.82 + .16 * r.random(), 1.75 + .5 * r.random(), CARA[r.integers(7)], 9) if r.random() < .80 else pila_(3, .85)).t(T(X_ + .2 * (r.random() - .5), y, z))
    return o
def cartello(x, y, z, giu, c): # a board of wafer with an arrow of icing, hung from a beam
    o = cubo(6.4, 5.2, .5, 'cialda', (1.15, 1.06, .95), 'XxYyZz', .2).t(T(x, y - 2.6, z)); q = [(-3.1, -2.5), (3.1, -2.5), (3.1, 2.5), (-3.1, 2.5)]
    for i in range(4): a, b = q[i], q[(i + 1) % 4]; o += tubo([(x + a[0], y + a[1], z - .3), (x + b[0], y + b[1], z - .3)], .30, 7, 'cioccolato', LATTE)
    for a in q: o += dote(lente(.62, .5, RAPA, 9)).t(T(x + a[0], y + a[1], z - .45) @ RX(-PI / 2))
    f = 1 if not giu else -1; g = lambda P: P if f > 0 else [(a, -b) for a, b in P][::-1]
    fr = sagoma(g([(-1.75, -.05), (1.75, -.05), (0, 2.0)]), .34, 'glassa', c, .12) + sagoma(g([(-.72, -2.0), (.72, -2.0), (.72, .15), (-.72, .15)]), .34, 'glassa', c, .12); o += dote(fr.t(T(x, y, z - .28) @ RY(PI)), 0, .8)
    for s in (-1, 1): o += tubo([(x + s * 2.4, y + 2.5, z), (x + s * 2.4, 21, z)], .09, 4, 'cioccolato', SCURO)
    return o
def ringhiera(P, passo, r0=0): # posts of candy cane and a rail of icing along a line of the floor
    P = np.array(P, float); L = lunga(P); o = Pz(); n = max(1, int(round(L[-1] / passo))); q = np.array([[np.interp(t, L, P[:, k]) for k in range(3)] for t in np.linspace(0, L[-1], n + 1)])
    for i, p in enumerate(q): o += dote(canna([(p[0], p[1] + y, p[2]) for y in (0, .6, 1.2)], .17, [(BIANCO, 1), ((RAPA, h_('#3f9f6a'))[(i + r0) % 2], 1)] * 2, .30, 'caramella', 1, False), .3)
    k = max(2, int(L[-1] / 4) + 1); R_ = np.array([[np.interp(t, L, P[:, j]) + (1.28 if j == 1 else 0) for j in range(3)] for t in np.linspace(0, L[-1], k)]) if len(P) == 2 else P + V3(0, 1.28, 0); return o + tubo(R_, .26, 7, 'glassa', BIANCO)
PARETE_ = (1.16, 1.26, 1.36) # (the gingerbread of the walls, a little paler than outside)
def cuore_(r, c, i): # a gingerbread heart with its icing, as at a fair
    P = [(16 * math.sin(t) ** 3 / 16 * r, (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16 * r) for t in np.linspace(2 * PI, 0, 29)[:-1]]; o = sagoma(P, .36, 'panpepato', (1.3, 1.2, 1.1), .10); g = lambda k: [(x * k, y * k + .05 * r, .42) for x, y in P + P[:1]]
    o += filo(g(.84), .13, BIANCO, n=5) + sum((dote(lente(.24, .2, CARA[(i + j) % 7], 7), .1).t(T(P[k][0] * .68, P[k][1] * .68 + .05 * r, .32) @ RX(PI / 2)) for j, k in enumerate(range(0, 28, 4))), Pz()); return o + filo([(-.55 * r, .1, .42), (-.25 * r, .3, .44), (0, .02, .42), (.25 * r, .3, .44), (.55 * r, .1, .42)], .11, c, n=5)
def mattone(q, n, sp, c, g=.035, mat='panpepato', b=.13): # one brick of gingerbread on a surface q(0..1, 0..1): raised along n(point), with soft edges
    k = (g, g + b, 1 - g - b, 1 - g); P = np.array([[np.array(q(x, y), float) + np.array(n(*q(x, y)), float) * (sp if 0 < i < 3 and 0 < j < 3 else 0) for j, y in enumerate(k)] for i, x in enumerate(k)]); return volta(pelle(P, mat, c), n(*q(.5, .5)))
def fronte(): # the oven of the witch, as tall as the hall: rings of gingerbread bricks round a mouth on fire, two round panes that glow like eyes, a dial for a nose, icing that drips from the top
    r = np.random.default_rng(3); o = Pz(); Z0, Z1 = H1, H1 - 4.2; anello = lambda k, t: ((FX + .5 + 8.3 * k) * math.cos(t), FI * (1 - k) * 1. + (FA - FI + .5 + 16.4 * k) * math.sin(t) + FI * k * .4)
    P = np.array([[(x, max(0, soffitto(x)) * j / 6, Z0) for j in range(7)] for x in np.linspace(-MX, MX, 15)]); q = [f for f in range(0)]
    xs = [(x, 0) for x in np.linspace(-MX, -FX, 6)] + [(-FX * math.cos(t), 1) for t in np.linspace(0, PI, 25)] + [(x, 0) for x in np.linspace(FX, MX, 6)]; P = np.array([[(x, (bocca(x) if k else 0) + (soffitto(x) - (bocca(x) if k else 0)) * j / 9, Z0) for j in range(10)] for x, k in xs]); o += volta(pelle(P, 'panpepato', PARETE_, uv=XY(P)), (0, 0, -1))
    # the body of the oven stands out of the wall: cream of mortar behind, bricks before
    for k0, k1, n, off in ((.0, .30, 15, 0), (.32, .64, 17, .5), (.66, 1.0, 19, 0)):
        for i in range(-1, n + 1):
            t0, t1 = PI * (i + off) / n, PI * (i + 1 + off) / n; t0, t1 = max(0, t0), min(PI, t1)
            if t1 - t0 < .05: continue
            tinta = 1.06 + .34 * r.random(); o += mattone(lambda a, b: (*anello(k0 + (k1 - k0) * b, t0 + (t1 - t0) * a), Z1 + 1.6 * (k0 + (k1 - k0) * b) ** 2), lambda *q: (0, 0, -1), .85, (tinta * .46, tinta * .235, tinta * .10), mat='glassa')
        for s in (-1, 1):
            for j in range(2): x0, x1, y0, y1 = FX + .5 + 8.3 * k0, FX + .5 + 8.3 * k1, FI * (1 - .6 * k0) * j / 2, FI * (1 - .6 * k0) * (j + 1) / 2; tinta = 1.06 + .34 * r.random(); o += mattone(lambda a, b: (s * (x0 + (x1 - x0) * b), y0 + (y1 - y0) * a, Z1 + 1.6 * (k0 + (k1 - k0) * b) ** 2), lambda *q: (0, 0, -1), .85, (tinta * .46, tinta * .235, tinta * .10), mat='glassa')
    tt = np.linspace(0, PI, 41); via = lambda k: [(anello(k, 0)[0], y) for y in (0, FI * (1 - .6 * k) * .5)] + [anello(k, t) for t in tt] + [(-anello(k, 0)[0], y) for y in (FI * (1 - .6 * k) * .5, 0)]
    M_ = np.array([[(x, y, Z1 + .25 + 1.6 * k * k) for x, y in via(k)] for k in np.linspace(0, 1, 6)]); o += volta(pelle(M_, 'glassa', (.96, .80, .62)), (0, 0, -1)) # the mortar
    o += volta(pelle(np.array([[(x * f, y * f, z) for x, y in via(1.)] for f, z in ((1., Z1 + 1.85), (1.035, Z1 + 2.5), (1.05, Z0))]), 'panpepato', (1.3, 1.2, 1.05)), lambda q: (q[0], q[1] + 4, 0)) # its round shoulder
    o += dote(volta(pelle(np.array([[(x, y, z) for x, y in via(0.)] for z in (Z1 - .5, Z1 + 1.4, Z0 + .3)]), 'glassa', (.78, .30, .07)), lambda q: (-q[0], 6 - q[1], 0)), 0, .62) # the lip of the mouth, lit by the fire
    o += spinta([(x * 1.012, y * 1.012 + .1, Z1 - .75) for x, y in via(0.)], .62, lambda a, k: 1 + .16 * np.cos(4 * a + k * 110), 8, 'glassa', BIANCO, False)
    # icing over its top: a thick, smooth cap with a few fat drips
    C_ = np.linspace(.50, PI - .50, 45); orlo = lambda i: 1.5 + .9 * math.sin(i * .9) + .5 * math.sin(i * .37 + 1); R_ = []
    for f, dz, dy, g in ((1.07, 3.6, .4, 0), (1.06, 1.6, 1.1, 0), (1.025, .1, 1.1, .25), (.985, -.35, .2, .7), (.965, .1, -.3, 1)): R_.append([(anello(1., t)[0] * f, anello(1., t)[1] * f + dy - orlo(i) * g, Z1 + dz) for i, t in enumerate(C_)])
    o += volta(pelle(np.array(R_), 'glassa', BIANCO), lambda q: (0, .6, -1))
    for i in range(3, 43, 5): x, y = anello(1., C_[i]); y = y * .965 - .3 - orlo(i); l = 1.6 + 2.2 * r.random(); o += tubo([(x * .965, y + 1.6, Z1 - .1), (x * .965, y - l * .4, Z1 - .15), (x * .965, y - l, Z1 - .15)], [.95, .62, .74], 9, 'glassa', BIANCO) + tonda(.74, 9, 6, 'glassa').t(T(x * .965, y - l, Z1 - .15))
    # the eyes: round panes of boiled sugar with the fire behind; the nose: a dial that says how hot it is
    for s in (-1, 1):
        x, y = s * 8.0, 23.4
        for i in range(4): t = np.linspace(i / 4, (i + 1) / 4, 7) * 2 * PI + PI / 4; o += dote(volta(pelle(np.stack([np.stack([x + k * 3.1 * np.cos(t), y + k * 3.1 * np.sin(t), Z1 - .55 - .5 * (1 - k * k) + 0 * t], 1) for k in (.02, .6, 1.)]), 'caramella', ((.70, .15, .012), (.80, .22, .02))[i % 2]), (0, 0, -1)), .2, .97)
        o += spinta([(x + 3.35 * math.cos(t), y + 3.35 * math.sin(t), Z1 - .6) for t in np.linspace(0, 2 * PI, 29)], .62, lambda a, k: 1 + .16 * np.cos(4 * a + k * 70), 8, 'glassa', BIANCO, False)
        for a in (0, PI / 2): o += filo([(x - 3.1 * math.cos(a), y - 3.1 * math.sin(a), Z1 - .75), (x, y, Z1 - 1.25), (x + 3.1 * math.cos(a), y + 3.1 * math.sin(a), Z1 - .75)], .24, n=6)
        o += tubo([(x - 3.4, y + 4.6 + s * .5, Z1 - .5), (x, y + 5.3, Z1 - .7), (x + 3.4, y + 4.6 - s * .5, Z1 - .5)], [.4, .62, .4], 7, 'cioccolato', LATTE) # brows of chocolate
    o += tornio([(2.5, 0), (2.5, .5), (2.1, .8)], 24, 'glassa', LIMONE).t(T(0, 20.3, Z1 - .2) @ RX(-PI / 2)) + dote(tornio([(2.15, 0), (.01, .05)], 24, 'glassa', (1, .97, .9)), 0, .6).t(T(0, 20.3, Z1 - .85) @ RX(-PI / 2))
    for i in range(7): a = PI * (1.15 - i * .215); o += dote(tonda(.19, 7, 5, 'caramella', (MENTA, MENTA, LIMONE, LIMONE, ARAN, RAPA, RAPA)[i]), 0, .7).t(T(1.62 * math.cos(a), 20.3 + 1.62 * math.sin(a), Z1 - 1.0))
    o += tubo([(-.3, 20.1, Z1 - 1.05), (1.2, 20.9, Z1 - 1.05)], [.22, .06], 6, 'cioccolato', SCURO)
    for s in (-1, 1): o += dote(cubo(3.4, 1.2, 3.0, 'biscotto', (1.2, 1.1, .95), 'XxYyZz', .3)).t(T(s * (FX + 1.9), 0, Z1 - .6))
    return o
def dentro(): # (the building, and the small things in it: those are drawn only from nearer)
    r = np.random.default_rng(11); o = Pz(); A = Pz(); LZ = H1 - H0
    for s in (-1, 1):
        o += telo(lambda a, b: (s * MX, MY * b, H0 + LZ * a), 64, 7, 'panpepato', PARETE_, (-s, 0, 0), ZY) + telo(lambda a, b: (s * MX * (1 - b), soffitto(MX * (1 - b)), H0 + LZ * a), 58, 6, 'glassa', (.93, .78, .58), (0, -1, 0), XZ)
        # the floor beside the road; on the right it is open over the two ramps of the cellar
        zz = [H0]
        for b in ([54, 78, 186, 214] if s < 0 else []) + [H1]: a = zz[-1]; n = max(1, round((b - a) / 4.2)); zz += [a + (b - a) * (i + 1) / n for i in range(n)]
        xx = (14.7, 16.2, 19.07, 21.93, 24.8, 25.05) if s < 0 else (14.7, 18.15, 21.6, 25.05)
        for i in range(len(zz) - 1):
            for j in range(len(xx) - 1):
                x0, x1, z0, z1 = xx[j], xx[j + 1], zz[i], zz[i + 1]
                if s < 0 and x0 > 16 and x1 < 24.9 and any(a - .1 < (z0 + z1) / 2 < b + .1 for a, b in BUCHI): continue
                o += telo(lambda a, b: (s * (x0 + (x1 - x0) * b), .05, z0 + (z1 - z0) * a), 1, 1, 'biscotto', ((1.02, .96, .90), (.95, .90, .84))[i % 2], (0, 1, 0), XZ)
        o += telo(lambda a, b: (s * (MX - .5 * math.sin(b * PI)), .1 + 1.5 * b, H0 + LZ * a), 40, 2, 'glassa', BIANCO, (-s, .4, 0)) # skirting of icing
        for i in range(36): A += dote(goccia(.75, 1.0, CARA[(i * 3 + (s > 0)) % 7], 7), .5).t(T(s * 24.2, 1.5, 8 + i * 6.9)) # gumdrops all along it
    o += fronte()
    # the frames: columns of candy cane and beams of chocolate; lamps like sweets between them
    for k, z in enumerate(TELAI):
        for s in (-1, 1): o += dote(canna([(s * 15.8, y, z) for y in np.linspace(.2, 20.4, 13)], 1.1, [(BIANCO, 1.2), ((RAPA, h_('#3f9f6a'), ARAN)[k % 3], 1.2)] * 2, .085, 'caramella', 2, False), .3) + tornio([(1.7, 0), (1.8, .5), (1.4, 1.1)], 16, 'glassa', BIANCO).t(T(s * 15.8, .05, z)) + tornio([(1.3, 0), (2.0, .8), (2.1, 1.5)], 18, 'glassa', BIANCO).t(T(s * 15.8, 19.4, z))
        o += tubo([(x, 21.4 + .5 * math.cos(x * .07), z) for x in np.linspace(-24, 24, 11)], .95, 7, 'cioccolato', (1.3, 1.2, 1.1), False)
        for s in (-1, 1): o += tubo([(s * 23.4, 21.6, z), (s * 12, 32.2, z), (0, 43.2, z)], .7, 6, 'cioccolato', (1.3, 1.2, 1.1), False)
        A += filo([(x, 20.5 - 1.6 * math.sin((x + 24) / 48 * PI * 4) ** 2, z) for x in np.linspace(-22, 22, 29)], .22, n=4)
    for k, z in enumerate(LUMI): c = [LIMONE, ROSA, h_('#ffd9a0'), MENTA][k % 4]; o += tubo([(0, 42, z), (0, 26.4, z)], .10, 4, 'cioccolato', SCURO) + dote(tonda(2.3, 14, 9, 'caramella', c), .5, .95).t(T(0, 24, z)) + tornio([(1.5, 0), (1.1, .7), (.2, 1.1)], 11, 'glassa', BIANCO).t(T(0, 25.8, z))
    # windows of boiled sugar: from the gallery one passes close to them
    for s in (-1, 1):
        for k, z in enumerate(FINESTRE):
            c = CARA[(k * 2 + (s > 0)) % 7]; y = 14.4
            o += dote(telo(lambda a, b: (s * (24.86 - .22 * (1 - b * b)), y + 3.1 * b * math.sin(a * 2 * PI), z + 3.1 * b * math.cos(a * 2 * PI)), 30, 2, 'caramella', c, (-s, 0, 0)), .4, .9) + spinta([(s * 24.7, y + 3.3 * math.sin(t), z + 3.3 * math.cos(t)) for t in np.linspace(0, 2 * PI, 31)], .42, lambda a, k: 1 + 0 * a * k, 6, 'glassa', BIANCO, False) + filo([(s * 24.6, y + q, z) for q in np.linspace(-2.9, 2.9, 6)], .18, n=4) + filo([(s * 24.6, y, z + q) for q in np.linspace(-2.9, 2.9, 6)], .18, n=4)
    for i, z in enumerate((87, 112, 134, 156, 180)): A += cuore_(1.75, CARA[(i * 3 + 1) % 7], i).t(T(24.72, 14.2 if i < 4 else 13.4, z) @ RY(-PI / 2)) + filo([(24.7, 15.2, z), (24.75, 17.2, z)], .07, RAPA, n=4) # hearts on the wall of the gallery
    # ---- up: a ramp of wafer, the gallery, the slide of icing
    piano = lambda z0, z1, n, mat, c: telo(lambda a, b: (BX + (MX - BX) * b, Ysu(z0 + (z1 - z0) * a), z0 + (z1 - z0) * a), n, 5, mat, c, (0, 1, 0), XZ)
    o += piano(54, 94, 20, 'cialda', (1.02, 1.08, 1.10)) + piano(94, 172, 34, 'biscotto', (.98, 1.03, 1.12)) + piano(172, 212, 20, 'zuccherini', (.98, .54, .64))
    for x in (17.7, 24.4): o += tubo([(x, Ysu(z) + .10, z) for z in np.linspace(54, 212, 60)], .24, 6, 'glassa', BIANCO, False) # a line of icing on each side of it
    zz = np.linspace(54, 212, 70); o += volta(pelle(np.array([[(BX, Ysu(z) - .75 * k, z) for k in (0, 1)] for z in zz]), 'cioccolato', LATTE, uv=ZY(np.array([[(BX, Ysu(z) - .75 * k, z) for k in (0, 1)] for z in zz]))), (-1, 0, 0))
    zz = np.linspace(54, 212, 112); o += volta(pelle(np.array([[(BX - .05 - .10 * k, Ysu(z) + .12 - k * (.42 + .34 * abs(math.sin(i * .83)) + .2 * math.sin(i * 1.9)), z) for k in (0, .6, 1)] for i, z in enumerate(zz)]), 'glassa', BIANCO), (-1, .2, 0)) # icing that drips from its edge
    for i in range(20): z = 96 + 4 * i; A += dote(lente(.42, .35, CARA[i % 7], 8), .1).t(T(BX - .12, Ysu(z) - .56, z) @ RZ(PI / 2))
    o += volta(pelle(np.array([[(BX + (MX - BX) * b, Ysu(z) - .75, z) for b in (0, .5, 1)] for z in np.linspace(80, 178, 34)]), 'cialda', (.95, .88, .80), uv=XZ(np.array([[(BX + (MX - BX) * b, 0, z) for b in (0, .5, 1)] for z in np.linspace(80, 178, 34)]))), (0, -1, 0)) # from below
    for a, b in ((54, 90), (176, 212)): P = np.array([[(BX + .02, max(0, Ysu(z) - .7) * k / 4, z) for k in range(5)] for z in np.linspace(a, b, 15)]); o += volta(pelle(P, 'panpepato', PANE, uv=ZY(P)), (-1, 0, 0))
    P = np.array([[(BX + (MX - BX) * a, 8.8 * b, 176) for b in np.linspace(0, 1, 5)] for a in np.linspace(0, 1, 5)]); o += volta(pelle(P, 'panpepato', PARETE_, uv=XY(P)), (0, 0, -1)) # where the secret passage ends: the way is to the right
    o += dote((sagoma([(-1.7, -1.7), (.1, 0), (-1.7, 1.7)], .3, 'glassa', LIMONE, .12) + sagoma([(.4, -1.7), (2.2, 0), (.4, 1.7)], .3, 'glassa', LIMONE, .12)).t(T(20.8, 4.2, 175.9) @ RY(PI)), 0, .85)
    o += ringhiera([(BX + .3, Ysu(z), z) for z in np.linspace(60, 94, 10)], 4.) + ringhiera([(BX + .3, Ysu(z), z) for z in np.linspace(94, 174, 21)], 2.6) + ringhiera([(BX + .3, Ysu(z), z) for z in np.linspace(174, 206, 9)], 4.)
    for z in (62, 70, 78, 86): o += gallone(z, lambda q: 20.9, Ysu, LIMONE, 2.8)
    # ---- the secret: the passage under the gallery, behind the jars
    for z0, z1 in ((113.4, 132.6), (135.4, 154.6)): A += scaffale(z0, z1, r)
    for i in range(12): A += dote(goccia(.36, .6, CARA[(i * 3) % 7], 7), .4, .95).t(T((17.8, 24.3)[i % 2], 8.55, 96 + 6.6 * i) @ RX(PI))
    for i, z in enumerate((119, 129, 139, 149)): # small windows of sugar on its wall
        c = CARA[(i * 2 + 1) % 7]; A += dote(telo(lambda a, b: (24.86, 4.6 + 1.5 * b * math.sin(a * 2 * PI), z + 1.5 * b * math.cos(a * 2 * PI)), 14, 1, 'caramella', c, (-1, 0, 0)), .4, .9) + spinta([(24.75, 4.6 + 1.62 * math.sin(t), z + 1.62 * math.cos(t)) for t in np.linspace(0, 2 * PI, 15)], .26, lambda a, k: 1 + 0 * a * k, 5, 'glassa', BIANCO, False)
    for z in (90.95, 111.05): o += dote(telo(lambda a, b: (14.95 + .25 * a, .3 + 8 * b, z + (.12 if z < 100 else -.12)), 1, 1, 'caramella', LIMONE, (-1, 0, 0)), .4, .95) # a thread of light at the sides of the shelf that opens
    for i in range(6): t = i / 5; q = tonda(.30 + .08 * r.random(), 7, 5, 'briciole' if 0 else 'biscotto', (1.15, 1.05, .9), .25, 2.2, i); z = 80 + 15 * t; A += dote(q, .2, .25).t(T(Ula(z) + .5 * math.sin(i * 2.6), .20, z)) # crumbs that lead there
    # ---- down: the opening in the floor on the right, with a rail round it
    o += ringhiera([(-15.95, .05, 57), (-15.95, .05, 78.4)], 2.7) + ringhiera([(-15.95, .05, 78.4), (-24.7, .05, 78.4)], 2.9, 1) + ringhiera([(-15.95, .05, 185.6), (-15.95, .05, 211)], 2.8) + ringhiera([(-15.95, .05, 185.6), (-24.7, .05, 185.6)], 2.9, 1)
    for x, z in ((-15.95, 78.4), (-15.95, 185.6), (-15.95, 57)): o += dote(tonda(.62, 12, 8, 'caramella', MENTA), .4, .95).t(T(x, 2.1, z))
    # the arrows that show the ways, on the floor and on two boards
    for z in (7, 15, 23, 31, 39, 47): o += gallone(z, Usu, piatto, LIMONE) + gallone(z, Ugi, piatto, MENTA)
    o += cartello(10.0, 13.4, 25, False, LIMONE) + cartello(-10.0, 13.4, 25, True, MENTA)
    # ---- what stands along the walls. Left: the pantry and the sacks; right: the benches with bowls and biscuits
    for y in (4.9, 9.4): o += cubo(3.0, .5, 34, 'cioccolato', (1.5, 1.35, 1.2), 'XxYyZz', .1).t(T(23.5, y, 23))
    for j, y in enumerate((5.4, 9.9)):
        for i in range(9):
            z = 8.4 + i * 3.7 + r.random(); q = r.random()
            if j and abs(z - 40) < 4.4: continue
            if q < .66: h = 2.4 + 1.1 * r.random(); A += barattolo(1.0 + .25 * r.random(), h, CARA[r.integers(7)], 9).t(T(23.4, y, z))
            elif q < .84: A += pila_(4).t(T(23.4, y, z))
            else: A += dote(ciuffo(1.2, 1.8, 2.2, 6, 'panna', CARA[r.integers(7)], 14, 9), .4).t(T(23.4, y, z))
    for i, (x, z) in enumerate(((22.0, 9), (23.2, 14.4), (21.8, 19.2), (22.9, 26))): A += sacco(2.0, 4.0, (.95, .88, .74) if i % 2 else (.98, .80, .78)).t(T(x, .05, z) @ RY(i * 1.3))
    for s, L in ((1, ((21.6, 246), (23, 251), (20.4, 253.6))), (-1, ((21.6, 247), (22.9, 252.4)))):
        for i, (x, z) in enumerate(L): A += sacco(2.1, 4.2, (.98, .80, .78) if i % 2 else (.95, .88, .74)).t(T(s * x, .05, z) @ RY(i * 1.7 + s))
    for a, b in ((6, 42), (88, 128)):
        m, l = (a + b) / 2, b - a; o += cubo(5.0, .8, l, 'biscotto', (1.2, 1.1, .95), 'XxYyZz', .2).t(T(-22.4, 5.6, m)) + cubo(4.2, 5.6, l - 2, 'panpepato', (1.0, .92, .8), 'XxYZz').t(T(-22.8, 0, m))
        for i, z in enumerate(np.arange(a + 4, b - 2, 7.4)):
            if i % 3 == 0: A += tornio([(.8, 0), (1.7, .7), (2.1, 1.9), (2.15, 2.1), (1.9, 1.9), (1.4, 1.5), (.01, 1.45)], 14, 'glassa', (MENTA, ROSA, CIELO)[(i // 3 + (a > 50)) % 3]).t(T(-22.0, 6.4, z)) + dote(ciuffo(1.5, 1.7, 2, 6, 'panna', BIANCO, 13, 8), .4).t(T(-22.0, 7.7, z))
            elif i % 3 == 1: A += tubo([(-22.0, 6.9, z - 2.4), (-22.0, 6.9, z + 2.4)], .52, 10, 'biscotto') + tubo([(-22.0, 6.9, z - 3.4), (-22.0, 6.9, z + 3.4)], .2, 6, 'cioccolato')
            else: A += pila_(5, 1.2).t(T(-22.0, 6.4, z))
    return o, A
LUMI = (40, 72.5, 101, 123, 145, 167, 193, 225); FINESTRE = (12, 40, 72, 101, 123, 145, 167, 193, 225, 249)
def lampade(bpy, sc, w, L, amb): # [(kind, place, colour, power, size)] in places of the house
    w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (*amb, 1); bg.inputs[1].default_value = 1
    for p, c, e, r in L: q = bpy.data.lights.new('l', 'POINT'); q.color = c; q.energy = e; q.shadow_soft_size = r; o = bpy.data.objects.new('l', q); o.location = (p[0], -p[2], p[1]); sc.collection.objects.link(o)
def accendi(L, amb, rif, alb=.55, camp=96): # the light of a closed room, point by point
    def f(bpy, sc, w, mesh, cuoci, appiana, v, f_, c, m):
        ob = mesh('d', v, f_); lampade(bpy, sc, w, L, amb); mt = bpy.data.materials.new('m'); mt.use_nodes = True; b = next(n for n in mt.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (alb, alb * .86, alb * .70, 1); b.inputs['Roughness'].default_value = 1
        for k in ('Specular IOR Level', 'Specular'):
            if k in b.inputs: b.inputs[k].default_value = 0
        ob.data.materials.append(mt); sc.cycles.samples = camp; sc.cycles.max_bounces = 4; E = cuoci(ob, 'DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}); E = appiana(v, f_, np.maximum(E, 0), 2); I = E.max(1, keepdims=True) + 1e-6; print('   luce: mediana %.3f  90%% %.3f' % (np.median(I), np.quantile(I, .9))); acceso = m[:, 2:3] > .5
        t = np.clip(I / rif, 0, 1.6) ** .95 / 1.6 ** .95; h = E / I; h = h.mean(1, keepdims=True) * .42 + h * .58; c = np.where(acceso, c, c * h); m[:, 2] = np.where(acceso[:, 0], m[:, 2], t[:, 0]); return c
    return f
FUOCO = (1., .50, .17); AMBRA, CALDA, VERDE = (1., .74, .46), (1., .90, .76), (.42, 1., .30); chiara = lambda c, k=.5: tuple(k + (1 - k) * v / max(c) for v in c)
@pezzo
def casa_dentro():
    r = np.random.default_rng(23); L = [((0, 22, z), CALDA, 10500, 2.2) for z in LUMI] + [((0, 9, 262), FUOCO, 62000, 5), ((0, 10, 244), FUOCO, 11000, 4), ((0, 26, 240), FUOCO, 5200, 3), ((-15, 9, 143), VERDE, 5000, 2.5), ((0, 14, -6), (1., .86, .74), 26000, 6)]
    L += [((s * 21.5, 14.4, z), chiara(CARA[(k * 2 + (s > 0)) % 7]), 2100, 1.5) for s in (-1, 1) for k, z in enumerate(FINESTRE)] + [((21, 7.6, z), CALDA, 620, .8) for z in (98, 109, 120, 131, 142, 153, 164, 172)] # (and the small lamps of the secret passage)
    L += [((-20.5, -4, z), c, 1500, 1.5) for z, c in ((66, (1., .55, .42)), (200, (1., .78, .50)))]; o, A = dentro(); return {'': (o, (0, 0, 0)), 'arredo': (A, (0, 0, 0)), 'scaffale': (scaffale(91.9, 110.1, r), (0, 0, 0)), 'luci': accendi(L, (.07, .06, .06), 1.25)}

# ================= the cellar of the jams =================
KY, KS, KX = -9.5, -.75, (8., 25.) # its floor, its ceiling, how far across it goes (on the right)
def vasetto(r, h, c, stoffa, n=9): # a jar of jam with a lamp behind it: dark at its foot, bright where the jam ends; clear glass above, a paper label, a cloth tied over the lid
    k = lambda q: tuple(v * q for v in c); o = dote(tornio([(r * .80, 0), (r * .98, h * .06), (r, h * .18)], n, 'caramella', k(.42), 180), .3, .30) + dote(tornio([(r, h * .18), (r, h * .44), (r, h * .52)], n, 'caramella', k(.95), 180), .3, .56) + dote(tornio([(r, h * .52), (r * .99, h * .60), (r * .80, h * .70)], n, 'caramella', (.92, .95, .90), 180), .4, .50)
    o += tornio([(r * 1.17, h * .64), (r * 1.02, h * .72), (r * .90, h * .76), (r * .92, h * .90), (r * .80, h * .95), (.01, h * .97)], n, 'panna', stoffa, 180); f = lambda a, b: (r * 1.035 * math.cos((a - .5) * 1.3), h * (.17 + .27 * b), r * 1.035 * math.sin((a - .5) * 1.3))
    return o + telo(f, 3, 1, 'glassa', (.96, .90, .78), lambda p: (p[0], 0, p[2])) + telo(lambda a, b: tuple(V3(*f(.25 + .5 * a, .35 + .3 * b)) * V3(1.012, 1, 1.012)), 2, 1, 'glassa', k(.8), lambda p: (p[0], 0, p[2]))
@pezzo
def casa_cantina():
    r = np.random.default_rng(4); o = Pz(); a_, b_ = BU; SCU = (1.02, 1.04, 1.06)
    # the two ramps between their walls
    for z0, z1 in ((54, 94), (172, 212)):
        P = np.array([[(-a_ - (b_ - a_) * j / 4, Ygi(z) + .03, z) for j in range(5)] for z in np.linspace(z0, z1, 21)]); o += volta(pelle(P, 'cioccolato', (1.5, 1.35, 1.2), uv=XZ(P)), (0, 1, 0))
    for s, x, z0, z1 in ((1, -a_, 54, 92), (-1, -b_, 54, 92), (1, -a_, 178, 212), (-1, -b_, 178, 212)):
        P = np.array([[(x, min(-.0, Ygi(z)) + (0 - min(0, Ygi(z))) * j / 4, z) for j in range(5)] for z in np.linspace(z0, z1, 15)]); o += volta(pelle(P, 'panpepato', SCU, uv=ZY(P)), (-s, 0, 0))
    for z in (60, 68, 76, 84, 180, 188, 196, 204): o += gallone(z, lambda q: -20.5, lambda q: Ygi(q) + .03, MENTA, 2.6)
    for z in (62, 74, 86, 182, 194, 204): # sweets for lanterns on the walls of the ramps
        for x in (-a_ - .35, -b_ + .35): o += dote(goccia(.42, .7, CARA[int(z / 6) % 7], 8), .4, .95).t(T(x, min(-1.3, Ygi(z) + 4.6), z) @ RZ(PI / 2 if x > -20 else -PI / 2))
    # the room
    for i in range(22):
        for j in range(4): x0 = -8 - 4.25 * j; z0 = 92 + 86 / 22 * i; o += telo(lambda a, b: (x0 - 4.25 * b, KY, z0 + 86 / 22 * a), 1, 1, 'cioccolato', ((1.5, 1.3, 1.15), (1.36, 1.2, 1.06))[i % 2], (0, 1, 0), XZ)
    o += telo(lambda a, b: (-25 + 17 * b, KS - .3 * math.sin(b * PI) * 0, 78 + 108 * a), 30, 5, 'cialda', (.86, .78, .70), (0, -1, 0), XZ)
    for x, v in ((-25, 1), (-8, -1)): o += telo(lambda a, b: (x, KY + (KS - KY) * b, 92 + 86 * a), 26, 4, 'panpepato', SCU, (v, 0, 0), ZY)
    P = np.array([[(-8 - 8.2 * a, KY + (KS - KY) * b, 178) for b in np.linspace(0, 1, 5)] for a in np.linspace(0, 1, 4)]); o += volta(pelle(P, 'panpepato', PARETE_, uv=XY(P)), (0, 0, -1))
    for x in (-8, -25): o += telo(lambda a, b: (x + (-.45 if x > -20 else .45) * math.sin(b * PI), KY + .05 + 1.1 * b, 92 + 86 * a), 20, 2, 'glassa', BIANCO, (-1 if x > -20 else 1, .4, 0))
    # ribs of chocolate, like the staves of a barrel
    for z in (94, 111, 128, 145, 162, 176): o += tubo([(-24.6, KY, z), (-24.5, -3.6, z), (-22.8, -1.5, z), (-16.5, -1.15, z), (-10.2, -1.5, z), (-8.5, -3.6, z), (-8.4, KY, z)], .62, 7, 'cioccolato', (1.3, 1.2, 1.1), False)
    # lanterns: a sweet hung from the ceiling between two ribs
    for k, z in enumerate(LUCI_C): o += tubo([(-16.5, KS, z), (-16.5, -1.9, z)], .07, 4, 'cioccolato', SCURO) + dote(tonda(.72, 12, 8, 'caramella', (LIMONE, ROSA, h_('#ffd9a0'))[k % 3]), .5, .95).t(T(-16.5, -2.4, z)) + tornio([(.6, 0), (.4, .3), (.1, .5)], 9, 'glassa', BIANCO).t(T(-16.5, -1.95, z))
    # on the right wall the jams, each with its light; on the left the barrels of syrup
    for y in (-7.3, -4.4): o += cubo(2.4, .35, 82, 'cioccolato', (1.5, 1.35, 1.2), 'XxYyZz', .1).t(T(-23.8, y, 135))
    MARM = [RAPA, ARAN, LIMONE, h_('#a8d85a'), LILLA, LAMPO, h_('#d63a5e')]
    for j, y in enumerate((-6.95, -4.05)):
        for i in range(21):
            z = 97.4 + i * 3.8 + (.5 * r.random())
            if min(abs(z - q) for q in (94, 111, 128, 145, 162, 176)) < 1.3: continue
            o += vasetto(.90 + .16 * r.random(), 1.95 + .35 * r.random(), MARM[(i + 3 * j) % 7], [BIANCO, ROSA, h_('#d8e8c8'), h_('#f6e2a8')][(i * 5 + j) % 4]).t(T(-23.6, y, z))
    for i, z in enumerate((103, 119.5, 136.5, 153.5)):
        R_ = 2.35; q = [(R_ * .80, 0), (R_ * .95, .55), (R_, 1.5), (R_ * .95, 2.45), (R_ * .80, 3.0)]; b = tornio(q, 16, 'cialda', (1.05, .95, .85), 180) + tornio([(.01, 3.0), (R_ * .80, 3.0)][::-1], 16, 'biscotto', (1.1, 1., .9)) + sum((tornio([(R_ * k + .06, h), (R_ * k + .14, h + .16), (R_ * k + .06, h + .32)], 16, 'cioccolato', LATTE) for k, h in ((.93, .42), (.99, 1.34), (.93, 2.26))), Pz())
        o += b.t(T(-8.2, KY + 2.6, z) @ RZ(PI / 2)) + dote(tubo([(-11.1, KY + 1.5, z), (-11.9, KY + 1.5, z), (-12.0, KY + 1.0, z)], [.22, .24, .16], 7, 'caramella', LIMONE), .4, .3) + dote(lente(1.1, .5, MARM[i * 2], 11), .5, .6).t(T(-11.2, KY + 3.1, z) @ RZ(PI / 2))
        for d in (-1.6, 1.6): o += cubo(2.8, 1.1, .8, 'cioccolato', LATTE, 'XxYZz', .15).t(T(-9.6, KY, z + d))
    L = [((-16.5, -3.4, z), CALDA, 520, .8) for z in LUCI_C] + [((-22.4, -5.4, 100 + 11 * i), chiara(MARM[(i * 3) % 7], .35), 460, 1.0) for i in range(8)] + [((-20.5, 5, z), CALDA, 2600, 3) for z in (64, 202)] + [((-20.5, 1.5, 214), CALDA, 700, 2)]
    return {'': (o, (0, 0, 0)), 'luci': accendi(L, (.05, .04, .045), .85)}
LUCI_C = (102, 119.5, 136.5, 153.5, 170)
@pezzo
def forziere(): # the witch's treasure, as in the tale: pearls and golden coins, here of sugar and chocolate. The lid turns on its back edge; it opens towards -z
    G = lambda p, l=.30: dote(p, .15, l); o = G(cubo(4.4, 2.0, 2.8, 'panpepato', (1.25, 1.1, .95), 'XxYyZz', .15), .22); r = np.random.default_rng(6)
    for x in (-2.0, 0, 2.0): o += G(tubo([(x, .1, -1.46), (x, 1.95, -1.46)], .16, 6, 'glassa', LIMONE))
    for s in (-1, 1): o += G(tubo([(s * 2.24, .1, -1.4), (s * 2.24, 1.95, -1.4)], .17, 6, 'glassa', LIMONE)) + G(tubo([(s * 2.24, .1, 1.4), (s * 2.24, 1.95, 1.4)], .17, 6, 'glassa', LIMONE))
    o += G(tonda(1.9, 14, 7, 'zucchero', LIMONE, .12, 1.4, 2, .42, 0), .5).t(T(0, 1.75, 0) @ S(1, 1, .62))
    for i in range(16): a, d = r.random() * 6.28, math.sqrt(r.random()); x, z = 1.75 * d * math.cos(a), 1.05 * d * math.sin(a); y = 1.95 + .55 * (1 - d * d); o += (G(tonda(.26, 8, 5, 'caramella', [ROSA, CIELO, MENTA, BIANCO][i % 4]), .55).t(T(x, y + .12, z)) if i % 2 else G(tornio([(.34, 0), (.36, .05), (.34, .10), (.01, .11)], 10, 'glassa', LIMONE), .6).t(T(x, y + .06, z) @ RX(.9 * math.sin(i * 2.)) @ RZ(.8 * math.cos(i * 3.))))
    q = Pz(); n = 9; P = np.array([[(x, 1.4 * math.sin(t) * .86, -1.4 - 1.4 * math.cos(t)) for t in np.linspace(0, PI, n)] for x in (-2.2, 2.2)]); q += volta(pelle(P, 'panpepato', (1.25, 1.1, .95)), lambda v: (0, v[1], v[2] + 1.4)) + volta(pelle(P * V3(.99, .96, 1), 'biscotto', (1.0, .9, .8)), lambda v: (0, -v[1], -v[2] - 1.4))
    for s in (-1, 1): C_ = np.array([[(s * 2.2, 1.4 * math.sin(t) * .86 * k, -1.4 - 1.4 * math.cos(t) * k) for t in np.linspace(0, PI, n)] for k in (.02, 1)]); q += volta(pelle(C_, 'panpepato', (1.25, 1.1, .95)), (s, 0, 0))
    for x in (-2.2, 0, 2.2): q += tubo([(x * 1.01, 1.45 * math.sin(t) * .86, -1.4 - 1.45 * math.cos(t)) for t in np.linspace(0, PI, 9)], .16, 6, 'glassa', LIMONE)
    q += dote(tonda(.42, 10, 7, 'caramella', RAPA), .4, .4).t(T(0, .05, -2.9)); return {'': (o, (0, 0, 0)), 'coperchio': (G(q, .22), (0, 2.0, 1.4))}

# ================= the oven, cold, and the crooked chimney =================
F1, F2 = 324., 364.; rampa = lambda z: 12 * max(0, min(1, (z - F1) / 36)) ** 1.5
def sezione(a, z): # the vault: a 0..1 from the left foot to the right one
    k = max(0., (z - F1) / (F2 - F1)); w = FX - 2.6 * k; y0 = rampa(z) if k else 0; i, t = FI, FA + 1.0 * k; l = .20
    if a < l: x, y = w, i * a / l
    elif a > 1 - l: x, y = -w, i * (1 - a) / l
    else: q = (a - l) / (1 - 2 * l) * PI; x, y = w * math.cos(q), i + (t - i) * math.sin(q)
    return x, y0 + y, z
def ometto_(r, i): # a flat gingerbread man with his icing, 4 m tall, facing -z
    q = Pz(); C1 = (1.22, 1.06, .90)
    for p in (cerchio_(.86, 14, 0, 1.25), capsula(0, .45, 0, -.45, .68, .62, 6), capsula(-.3, .25, -1.40, .62, .36, .33, 5), capsula(.3, .25, 1.40, .62, .36, .33, 5), capsula(-.28, -.55, -.66, -1.70, .38, .38, 5), capsula(.28, -.55, .66, -1.70, .38, .38, 5)):
        a = np.array(p); ar = sum(a[j][0] * a[(j + 1) % len(a)][1] - a[(j + 1) % len(a)][0] * a[j][1] for j in range(len(a))); q += sagoma(p if ar > 0 else p[::-1], .42, 'biscotto', C1, .16)
    q += tonda(.14, 7, 5, 'glassa').t(T(-.30, 1.42, .46)) + tonda(.14, 7, 5, 'glassa').t(T(.30, 1.42, .46)) + filo([(-.40, 1.02, .46), (-.2, .88, .48), (.2, .88, .48), (.40, 1.02, .46)], .08, n=5) + sum((tonda(.17, 7, 5, 'caramella', CARA[(i + j) % 7]).t(T(0, .40 - .48 * j, .46)) for j in range(3)), Pz())
    for s in (-1, 1): q += filo([(s * 1.50, .32, .46), (s * 1.32, .90, .46)], .08, n=5) + filo([(s * .34, -1.60, .46), (s * 1.0, -1.48, .46)], .08, n=5)
    return q
def teglia_(r, k): # a baking tray that stands upright, 6 x 8 m, with four giant biscuits on it; its face looks to -z
    o = Pz(); FE = (.62, .56, .56); o += cubo(6.6, 8.4, .25, 'cioccolato', FE, 'XxYyZz', .06).t(T(0, -4.2, .3))
    q = [(-3.3, -4.2), (3.3, -4.2), (3.3, 4.2), (-3.3, 4.2)]
    for i in range(4): a, b = q[i], q[(i + 1) % 4]; o += tubo([(a[0], a[1], -.05), (b[0], b[1], -.05)], .24, 7, 'cioccolato', (1.0, .9, .86))
    for i, (x, y) in enumerate(((-1.62, 2.1), (1.62, 2.1), (-1.62, -2.1), (1.62, -2.1))):
        g = .22 * (r.random() - .5); w = (k + i + (i > 1)) % 3
        if w == 0: q = ometto_(r, i + k).t(S(.98, .98, 1))
        elif w == 1: q = cuore_(1.45, CARA[(i * 2 + k) % 7], i)
        else: q = sagoma(cerchio_(1.45, 18), .5, 'biscotto', (1.0, .88, .72), .18) + sum((tonda(.25, 7, 4, 'cioccolato', SCURO).t(T(.95 * math.cos(j * 2.4) * (.35 + .1 * j), .95 * math.sin(j * 2.4) * (.35 + .1 * j), .50) @ S(1, 1, .5)) for j in range(7)), Pz())
        o += q.t(T(x, y, .12) @ RY(PI) @ RZ(g))
    return o
@pezzo
def casa_forno(): # lit by its own fire: a vault of gingerbread bricks, beds of embers along both sides, trays of giant biscuits over them, and the way up into the flames of the chimney
    r = np.random.default_rng(5); Z1 = H1 - 1.; LU = F2 - Z1; o = telo(lambda a, b: V3(*sezione(b, Z1 + LU * a)) * V3(1.03, 1.02, 1), 30, 20, 'glassa', (.93, .70, .46), lambda q: (-q[0], rampa(q[2]) + 7 - q[1], 0))
    M_, N_ = 17, 21 # bricks round the vault and along it
    for i in range(N_):
        for j in range(M_ + 1):
            b0, b1 = (j - .5 * (i % 2)) / M_, (j + 1 - .5 * (i % 2)) / M_; b0, b1 = max(0, b0), min(1, b1)
            if b1 - b0 < .02: continue
            z0, z1 = Z1 + LU * i / N_, Z1 + LU * (i + 1) / N_; f = 1.25 + .42 * r.random(); cz = (z0 + z1) / 2
            def nn(x, y, z): d = V3(-x, rampa(z) + 6.5 - y, 0); return d / max(1e-6, np.linalg.norm(d))
            o += mattone(lambda a, b: sezione(b0 + (b1 - b0) * b, z0 + (z1 - z0) * a), nn, .55, (f * .44, f * .225, f * .095), .03, 'glassa', b=.10)
    # the embers: behind a low kerb, higher towards the wall
    for s in (-1, 1):
        for i in range(13): z0 = H1 + 1 + i * 5.0; o += mattone(lambda a, b: (s * 12.0, 1.25 * b, z0 + 5.0 * a), lambda *q: (-s, 0, 0), .30, (1.5, 1.3, 1.1), .02, b=.08) + mattone(lambda a, b: (s * (12.0 + .9 * b), 1.25, z0 + 5.0 * a), lambda *q: (0, 1, 0), .16, (1.5, 1.3, 1.1), .02, b=.08)
        o += dote(telo(lambda a, b: (s * (12.7 + 2.9 * b), .95 + .9 * b, H1 + 1 + 65 * a), 26, 2, 'caramella', (.55, .07, .006), (-s * .3, 1, 0)), .0, .92)
        for i in range(58):
            z = H1 + 1.6 + i * 1.11 + .5 * r.random(); x = 13.0 + 2.2 * r.random(); k = .62 + .5 * r.random(); brace = r.random() < .55
            o += dote(tonda(k, 7, 4, 'caramella' if brace else 'cioccolato', ((.72, .09 + .09 * r.random(), .008) if brace else (.55, .38, .32)), .16, 1.5, i), 0, .93 if brace else 0).t(T(s * x, .9 + .32 * (x - 12.6) + .1, z) @ S(1.1, .8, 1.2))
        for i in range(3): o += teglia_(r, i * 2 + (s > 0)).t(T(s * 13.3, 5.9, H1 + 12 + i * 19.5) @ RY(-s * .72)) # the trays stand over the fire, turned towards who comes in
    # the way up: the same chocolate as the road, with a border of caramel
    P = np.array([[(x, rampa(z) + .04, z) for x in np.linspace(-14.4, 14.4, 9)] for z in np.linspace(F1 - 1, F1 + 36, 20)]); o += volta(pelle(P, 'cioccolato', (.98, .80, .70), uv=XZ(P)), (0, 1, 0))
    for s in (-1, 1): o += dote(spinta([(s * 13.9, rampa(z) + .25, z) for z in np.linspace(F1 - 1, F1 + 36, 20)], .55, lambda a, k: 1 + .2 * np.cos(3 * a + k * 60), 7, 'caramella', (1.7, .78, .20), False), .3, .55) + dote(volta(pelle(np.array([[(s * x, rampa(z) + .10, z) for x in (10.3, 10.75)] for z in np.linspace(F1 - 1, F1 + 36, 20)]), 'glassa', BIANCO), (0, 1, 0)), 0, .5)
    for k in range(3):
        z = F1 + 7 + k * 9
        for s in (-1, 1): o += dote(volta(pelle(np.array([[(s * x, rampa(z + 2.2 - x * .62 + d) + .10, z + 2.2 - x * .62 + d) for d in (0, .9)] for x in np.linspace(0, 3.6, 5)]), 'glassa', (1., .93, .80)), (0, 1, 0)), 0, .7)
    o += dote(spinta([V3(*sezione(b, F2 + .2)) * V3(1.03, 1, 1) + V3(0, .3, 0) for b in np.linspace(0, 1, 31)], [1.2 + .3 * math.sin(i * 2.1) for i in range(31)], lambda a, k: 1 + 0 * a * k, 8, 'glassa', BIANCO), 0, 0) # its mouth, with a collar of icing
    L = [((s * 12.0, 3.4, H1 + 2 + i * 7.6), (1., .58, .26), 1700, 1.0) for i in range(9) for s in (-1, 1)] + [((0, 15, 358), (1., .66, .32), 34000, 6), ((0, 9, 246), (1., .72, .44), 9000, 4)]; return {'': (o, (0, 0, 0)), 'luci': accendi(L, (.055, .035, .028), 1.7)}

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
def tinozza(): # a tub of biscuit staves with two hoops of red sugar, full of whipped cream
    o = Pz(); n = 20; R0, R1, Hh = 4.7, 5.5, 4.4
    for i in range(n): t0, t1 = 2 * PI * i / n, 2 * PI * (i + 1) / n; f = 1.25 + .18 * (i % 2) + .05 * math.sin(i * 2.3); rr = lambda y: R0 + (R1 - R0) * y / Hh; o += mattone(lambda a, b: (rr(Hh * b) * math.cos(t0 + (t1 - t0) * a), Hh * b, rr(Hh * b) * math.sin(t0 + (t1 - t0) * a)), lambda x, y, z: V3(x, 0, z) / max(.1, math.hypot(x, z)), .22, (f, f * .93, f * .82), .01, 'biscotto', .08)
    for y in (.9, 3.3): k = R0 + (R1 - R0) * y / Hh + .28; o += spinta([(k * math.cos(a), y, k * math.sin(a)) for a in np.linspace(0, 2 * PI, 31)], .26, lambda a, k: 1 + 0 * a * k, 6, 'caramella', RAPA, False)
    t = np.linspace(0, 2 * PI, 37); P = np.array([[(k * 5.45 * math.cos(a), 4.0 + h + .34 * math.sin(a * 5 + k * 7) * (.3 + k * .7), k * 5.45 * math.sin(a)) for a in t] for k, h in ((1.03, .25), (.92, .75), (.72, 1.25), (.45, 1.65), (.2, 1.85), (.01, 1.95))]); o += dote(volta(pelle(P, 'panna', BIANCO), (0, 1, 0)), .4)
    for i in range(9): a = i * 2 * PI / 9; o += dote(ciuffo(1.35, 1.7, 1.8, 6, 'panna', (BIANCO, ROSA)[i % 2], 12, 8), .4).t(T(4.35 * math.cos(a), 4.35, 4.35 * math.sin(a)))
    return o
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
