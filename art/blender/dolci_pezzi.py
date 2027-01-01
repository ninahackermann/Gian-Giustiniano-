# The things of the sweets course, one function each: a function returns its pieces (Pz), or {part: (Pz, hinge)} when something in it moves.
from dolci_kit import *
G_ = lambda s: np.random.default_rng(s); CAT = {}
def pezzo(f): CAT[f.__name__] = f; return f
def bordi_glassa(R0, r, h, colate, giu, seme=0, n=72, mat='glassa', c=BIANCO, y=0., sp=.16): # icing poured over a round edge: from the middle out to the edge R0 and down the side in tongues
    a = np.linspace(0, 2 * PI, n + 1); q = G_(seme); l = np.zeros(n + 1)
    for i in range(colate): k = (i + .5 * q.random()) / colate * 2 * PI; w = PI / colate * (.34 + .3 * q.random()); d = np.abs((a - k + PI) % (2 * PI) - PI); l = np.maximum(l, (1 - np.clip(d / w, 0, 1) ** 2.4) * (.35 + .65 * q.random()))
    l[-1] = l[0]; l = giu * (.30 + .70 * l); P = []
    for k in (0, .5, .86, .97): P.append((r + (R0 - r) * k, np.full(n + 1, y + sp * (1 - .1 * k))))
    P.append((R0 + sp * .72, np.full(n + 1, y - .02))); P.append((R0 + sp, y - l * .30)); P.append((R0 + sp * 1.05, y - l * .72)); P.append((R0 + sp * .95, y - l * .93)); P.append((R0 + sp * .35, y - l)); P.append((R0 - sp * .3, y - l * .985)); return pelle(np.array([np.stack([np.sin(a) * R_, H_, np.cos(a) * R_], 1) for R_, H_ in P]), mat, c)

def lecca_(c1, c2): # a lollipop: two ropes of sugar rolled up together
    o = dote(tubo([(0, 0, 0), (0, 3.6, 0), (0, 7.4, 0)], .17, 9, 'glassa', (.97, .95, .90)))
    for j, c in enumerate((c1, c2)): f = np.linspace(.5, 2 * PI * 2.12, 46); q = .62 * f / PI; P = np.stack([q * np.cos(f + j * PI), 9.5 + q * np.sin(f + j * PI), 0 * f], 1); o += dote(spinta(P, np.concatenate([[.20, .29], np.full(42, .325), [.26, .12]]), lambda a, k: 1 + 0 * a, 7, 'caramella', c), .25)
    return o + dote(tonda(.42, 10, 6, 'caramella', c1).t(T(0, 9.5, 0) @ S(1, 1, .8)), .25)
@pezzo
def lecca_a(): return lecca_(RAPA, BIANCO)
@pezzo
def lecca_b(): return lecca_(MENTA, PANNA_)
@pezzo
def lecca_c(): return lecca_(LIMONE, ARAN)
STR = [(RAPA, 1.5), (BIANCO, 1.0), (RAPA, .35), (BIANCO, 1.0)]
@pezzo
def bastone(): a = np.linspace(0, PI * .98, 13); return dote(canna(np.concatenate([np.stack([0 * k, k, 0 * k], 1) for k in [np.linspace(0, 6.0, 13)]] + [np.stack([1.15 - 1.15 * np.cos(a), 6.2 + 1.15 * np.sin(a), 0 * a], 1), [[2.3, 5.6, 0]]]), .38, STR, .42, n=2), .15)
@pezzo
def macaron(): # two shells with their ruffled feet, and the cream between them
    o = Pz(); n = 30
    for s in (1, -1):
        M = T(0, 1.02, 0) @ (np.eye(4) if s > 0 else S(1, -1, 1)); o += dote(tornio([(1.98, .34), (2.06, .52), (1.98, .74), (1.62, .96), (.95, 1.07), (.01, 1.10)], n, 'glassa', BIANCO, 180), .1, 0, 1).t(M)
        a = np.linspace(0, 2 * PI, 61); R_ = [np.stack([np.sin(a) * q, np.full(61, y) + 0 * a, np.cos(a) * q], 1) for q, y in ((1.80, .17), (2.02 + .06 * np.sin(a * 23) + .04 * np.sin(a * 37), .20), (2.10 + .06 * np.sin(a * 29 + 1), .29), (1.98, .36))]; o += dote(pelle(np.array(R_), 'spugna', (1.1, 1.05, 1.1)), .1, 0, 1).t(M)
    return o + dote(tornio([(1.78, -.2), (1.90, -.12), (1.92, .12), (1.78, .2)], n, 'panna', PANNA_, 180).t(T(0, 1.02, 0)), .2, 0, .25)
@pezzo
def meringa(): return dote(ciuffo(1.5, 2.3, 3.1, 9), .25, 0, 1)
@pezzo
def panna(): return dote(ciuffo(1.2, 1.5, 2.0, 8, n=22, lati=16), .25, 0, 1)
@pezzo
def panna_l(): return dote(ciuffo(1.2, 1.5, 1.6, 5, n=11, lati=10), .25, 0, 1) # the same, for the far tops of the great cake
@pezzo
def filato(): # a tree of candy floss on its striped paper cone
    o = dote(tornio([(.12, 0), (.62, 5.4)], 12, 'glassa', BIANCO) + canna([(0, .1, 0), (0, 2.7, 0), (0, 5.3, 0)], np.array([.15, .40, .645]), [(LAMPO, 1), (BIANCO, 1), (LAMPO, 1), (BIANCO, 1)], .16, 'glassa', 2, False)); q = G_(4)
    for i, (x, y, z, r) in enumerate([(0, 7.6, 0, 2.5), (1.7, 6.7, .3, 1.7), (-1.6, 6.9, .5, 1.75), (.2, 6.6, 1.6, 1.6), (-.2, 6.7, -1.6, 1.65), (.7, 9.3, .2, 1.75), (-.9, 9.0, -.3, 1.6), (.1, 10.5, 0, 1.05)]): o += dote(tonda(r, 15, 9, 'panna', (1, .97, .98), .16, 2.3, i, .88).t(T(x, y, z) @ RY(i * 1.3)), .85, 0, 1)
    return o
@pezzo
def ciambella(): # it stands upright, its hole along z; the icing is on the +z side
    o = Pz(); R, r = 2.45, 1.12; NA = 65; a = np.linspace(0, 2 * PI, NA); b = np.linspace(0, 2 * PI, 15); q = R + r * np.cos(b)[:, None] * 1.0; k = 1 + .02 * np.sin(a * 5) + .015 * np.sin(a * 9 + 1); P = np.stack([q * np.cos(a) * k, q * np.sin(a) * k, r * .86 * np.sin(b)[:, None] * np.ones(NA)], -1); c = np.array([[(1.02, .80, .60) if abs(math.sin(x)) > .2 else (1.25, 1.22, 1.2)] * NA for x in b]).reshape(-1, 3); p = pelle(P, 'biscotto', BIANCO); p[0].c = c; o += dote(p)
    on = lambda s, f: .16 * np.sin(a * 5 + f) + .10 * np.sin(a * 11 + 2 * f) + .05 * np.sin(a * 17); b0, b1 = .06 + on(0, 0), PI - .10 + on(0, 2.1); K = np.linspace(0, 1, 12); s = r * (1.045 + .035 * np.sin(PI * K)); s[0] = s[-1] = r * .99; B = b0[None] + (b1 - b0)[None] * K[:, None]; q = R + s[:, None] * np.cos(B); P = np.stack([q * np.cos(a) * k, q * np.sin(a) * k, s[:, None] * .90 * np.sin(B)], -1); uv = np.stack([np.broadcast_to(a * R, B.shape), B * r], -1); return o + dote(pelle(P, 'zuccherini', BIANCO, uv), .1, 0, 1)
@pezzo
def omino(): # a gingerbread man with arms and legs that can move
    PP = dict(sp=.42, mat='panpepato', c=(1.15, 1.1, 1.05)); g = lambda p: dote(p); ic = lambda P, r=.055: dote(filo(P, r)); z = .44
    zig = lambda x0, y0, x1, y1, w, n=6: [(x0 + (x1 - x0) * i / n - (y1 - y0) * (w if i % 2 else -w), y0 + (y1 - y0) * i / n + (x1 - x0) * (w if i % 2 else -w), z) for i in range(n + 1)]
    corpo = g(sagoma([(.50, .95), (.62, 1.35), (.56, 1.9), (.34, 2.18), (-.34, 2.18), (-.56, 1.9), (-.62, 1.35), (-.50, .95), (-.2, .80), (.2, .80)], **PP)) + g(sagoma(cerchio_(.66, 24, 0, 2.72), **PP).t(T(0, 0, .02)))
    corpo += ic([(.30 * math.sin(t), 2.66 - .28 * math.cos(t), z + .03) for t in np.linspace(-1.1, 1.1, 9)]) + dote(Pz(q for x in (-.24, .24) for q in tonda(.095, 9, 6, 'glassa', (.10, .05, .04)).t(T(x, 2.86, z + .02) @ S(1, 1.25, .6)))) + dote(Pz(q for x in (-.40, .40) for q in tonda(.10, 8, 5, 'glassa', ROSA).t(T(x, 2.62, z) @ S(1, 1, .4)))) + ic([(-.36, 3.12, z), (-.18, 3.24, z + .02), (0, 3.17, z + .02), (.18, 3.25, z + .02), (.36, 3.12, z)])
    for i, y in enumerate((1.28, 1.60, 1.90)): corpo += dote(tonda(.105, 10, 6, 'caramella', (RAPA, LIMONE, MENTA)[i]).t(T(0, y, z + .02) @ S(1, 1, .65)), .3)
    corpo += dote(tonda(.17, 8, 5, 'glassa', RAPA).t(T(-.22, 2.10, z + .02) @ RZ(.35) @ S(1.2, .75, .5)) + tonda(.17, 8, 5, 'glassa', RAPA).t(T(.22, 2.10, z + .02) @ RZ(-.35) @ S(1.2, .75, .5)) + tonda(.09, 8, 5, 'glassa', RAPA).t(T(0, 2.10, z + .05)))
    br = lambda s: g(sagoma(capsula(0, 0, .74 * s, .10, .24, .27), **PP)) + ic(zig(.55 * s, -.10, .60 * s, .32, .10, 5)); ga = lambda s: g(sagoma(capsula(0, 0, .10 * s, -.72, .28, .30), **PP)) + ic(zig(-.22 + .09 * s, -.62, .30 + .09 * s, -.62, .09, 5))
    return {'': (corpo, (0, 0, 0)), 'braccio_d': (br(-1), (-.50, 1.92, -.02)), 'braccio_s': (br(1), (.50, 1.92, -.02)), 'gamba_d': (ga(-1), (-.27, 1.0, -.03)), 'gamba_s': (ga(1), (.27, 1.0, -.03))}
@pezzo
def gelatina(): # the jelly one bounces on: a fluted mould, its top flat; radius 1, top at y = 0, foot at y = -1
    a = np.linspace(2 * PI, 0, 49); Q = [(.01, 0, 0), (.45, .0, 0), (.80, -.004, .02), (.875, -.03, .3), (.905, -.09, .7), (.925, -.22, 1), (.95, -.45, 1), (.98, -.72, 1), (1.02, -1.0, 1), (1.03, -1.12, .8)]; P = np.array([np.stack([np.sin(a) * r * (1 + .055 * k * np.cos(a * 12)), np.full(49, y), np.cos(a) * r * (1 + .055 * k * np.cos(a * 12))], 1) for r, y, k in Q]); p = pelle(P, 'glassa', BIANCO); p[0].c = np.repeat(np.array([[.96, .92, .95]] * 3 + [[1.0, 1.0, 1.0]] * 2 + [[.9, .82, .84], [.78, .62, .66], [.62, .42, .47], [.5, .28, .33], [.45, .22, .27]]), 49, 0); return dote(p, 1, 0, 1)
@pezzo
def fragola(): # a strawberry lying on its side is made by turning it; here it stands on its tip
    o = dote(tornio([(.02, 0), (.42, .16), (.80, .62), (1.02, 1.22), (1.06, 1.70), (.90, 2.06), (.55, 2.24), (.02, 2.28)], 20, 'fragola', BIANCO, 180), .3); L = h_('#5f9a3c')
    for i in range(8): t = np.linspace(0, 1, 5); o += dote(pelle([[(x * .24 * math.sin(PI * min(1, .12 + k * .86)), .30 * math.sin(k * 2.0) - .42 * k * k, .12 + 1.0 * k) for x in (-1, 0, 1)] for k in t], 'glassa', L).t(T(0, 2.18, 0) @ RY(i * PI / 4 + .2 * (i % 2)) @ S(1, 1, .92 + .2 * (i % 3) / 2)), .3)
    return o + dote(tubo([(0, 2.2, 0), (.08, 2.6, .02), (.22, 2.95, .05)], .07, 6, 'glassa', L))
@pezzo
def candela(): # a birthday candle with its flame
    o = dote(canna([(0, y, 0) for y in np.linspace(0, 7, 12)], .52, [(BIANCO, 1.2), (LAMPO, .8), (BIANCO, 1.2), (LIMONE, .8)], .17, 'glassa', 2, False), .3) + dote(tornio([(.52, 7), (.50, 7.12), (.34, 7.14), (.05, 7.02)], 14, 'glassa', BIANCO)) + tubo([(0, 7, 0), (.03, 7.6, 0)], .05, 5, 'cioccolato', (.2, .15, .12)); return o + dote(tornio([(.02, 7.40), (.26, 7.72), (.34, 8.08), (.24, 8.62), (.02, 9.45)], 10, 'glassa', (1.0, .62, .20), 180), 0, 1) + dote(tornio([(.02, 7.55), (.15, 7.80), (.16, 8.1), (.02, 8.5)], 8, 'glassa', (1.0, .95, .75), 180), 0, 1)
@pezzo
def gommosa(): return dote(tornio([(.86, 0), (.96, .08), (.95, .30), (.84, .72), (.60, 1.02), (.30, 1.15), (.01, 1.18)], 16, 'zucchero', BIANCO, 180), .7, 0, 1)
@pezzo
def incartata(): # a wrapped sweet, lying along x
    o = dote(canna([(x, .78, 0) for x in np.linspace(-.95, .95, 9)], np.array([.42, .64, .74, .78, .78, .78, .74, .64, .42]), [(BIANCO, 1), (LAMPO, 1)] * 3, .22, 'caramella', 2, False), .3, 0, .6)
    for s in (1, -1): a = np.linspace(0, 2 * PI, 31); P = np.array([np.stack([np.full(31, s * x), .78 + r * (1 + k * np.sin(a * 8)) * np.cos(a), r * (1 + k * np.sin(a * 8)) * np.sin(a)], 1) for x, r, k in ((.90, .42, 0), (1.05, .20, .1), (1.30, .50, .22), (1.62, .86, .28))]); o += dote(pelle(P if s > 0 else P[:, ::-1], 'caramella', (1, .86, .9)) + pelle(P[:, ::-1] if s > 0 else P, 'caramella', (1, .86, .9)), .3, 0, .6)
    return o
@pezzo
def tortina(): # a cupcake: fluted paper, sponge, a coil of cream, a strawberry
    a = np.linspace(0, 2 * PI, 73); P = np.array([np.stack([np.sin(a) * r * (1 + k * np.cos(a * 24)), np.full(73, y), np.cos(a) * r * (1 + k * np.cos(a * 24))], 1) for r, y, k in ((1.35, 0, .03), (1.62, 1.0, .035), (1.95, 2.1, .04))]); o = dote(pelle(P, 'glassa', BIANCO), .15, 0, 1) + dote(tornio([(1.80, 1.95), (2.10, 2.25), (2.12, 2.5), (1.7, 2.85)], 22, 'spugna', (.95, .85, .7), 180)); return o + dote(ciuffo(2.05, 2.7, 2.8, 9, n=30, lati=20).t(T(0, 2.45, 0)), .25) + CAT['fragola']().t(T(0, 5.95, 0) @ RX(PI) @ S(.42))
@pezzo
def tronco(): # a dead tree of the witch's wood, twisted, with roots and hands of twigs
    q = G_(12); o = Pz(); P = curva([(0, -.6, 0), (.3, 2.4, .2), (-.7, 5.2, .5), (.5, 8.2, -.2), (.1, 11.2, -.7), (1.0, 13.6, -.4)], 15); o += spinta(P, np.interp(np.linspace(0, 1, 15), [0, .12, .5, 1], [1.75, 1.10, .74, .22]), lambda a, k: 1 + .14 * np.sin(5 * a + k * 7) + .08 * np.sin(9 * a - k * 11), 11, 'corteccia', (.80, .74, .70))
    for i in range(7): a = i * .92 + .3; l = 2.4 + 1.6 * q.random(); o += spinta(curva([(.5 * math.cos(a), 1.0, .5 * math.sin(a)), (1.4 * math.cos(a), .42, 1.4 * math.sin(a)), (l * math.cos(a + .2), .05, l * math.sin(a + .2)), ((l + 1.3) * math.cos(a + .1), -.5, (l + 1.3) * math.sin(a + .1))], 6), np.linspace(.50, .10, 6), lambda a, k: 1 + .1 * np.sin(4 * a), 5, 'corteccia', (.80, .74, .70))
    for h, a, l in ((6, .4, 5.4), (7.4, 2.7, 5.8), (8.6, 4.6, 5.0), (9.8, 1.6, 4.6), (10.8, 3.6, 4.2), (12.0, 5.4, 3.2)):
        i = int(np.argmin(abs(P[:, 1] - h))); p = P[i]; d = np.array([math.cos(a), 0, math.sin(a)]); B = curva([p, p + d * l * .35 + [0, .5, 0], p + d * l * .7 + [.3 * math.sin(a), 1.7, -.3 * math.cos(a)], p + d * l + [0, 2.3 + q.random(), 0]], 9); o += spinta(B, np.linspace(.36, .07, 9), lambda a, k: 1 + .12 * np.sin(3 * a + 5 * k), 5, 'corteccia', (.76, .70, .66))
        for j, w in ((4, 1), (6, -1), (8, .4)): e = B[j]; o += tubo([tuple(e), tuple(e + (d * .7 + np.array([-d[2], .3, d[0]]) * w) * 1.0), tuple(e + (d * 1.2 + np.array([-d[2], .9, d[0]]) * w) * 1.4)], np.array([.10, .06, .02]), 3, 'corteccia', (.72, .66, .62), False)
    return dote(o)
@pezzo
def chioma(): # a bough of dark leaves: flat tufts of chocolate shavings and mint for the crowns of the wood
    q = G_(3); o = Pz()
    for i in range(46): d = q.normal(size=3); d /= np.linalg.norm(d); p = d * np.array([3.2, 2.0, 3.2]) * (.55 + .45 * q.random()); l = 1.5 + .7 * q.random(); c = [h_('#5c7f3a'), h_('#7d9a48'), h_('#466a35'), h_('#93a656')][i % 4]; t = np.linspace(0, 1, 3); o += pelle([[(x * .60 * l * math.sin(PI * min(1, .08 + k * .9)), -.28 * l * k * k + .10 * abs(x), l * (k - .3)) for x in (-1, 0, 1)] for k in t], 'glassa', c).t(T(*p) @ RY(math.atan2(d[0], d[2])) @ RX(-.5 * d[1] + .3 * q.normal()))
    return dote(o, .5, 0, .6)
@pezzo
def cialdone(): # eight metres of parapet of the wafer bridge: rolled wafers with chocolate tips
    o = Pz(); sp = lambda P, r: canna(P, r, [((1.05, 1, .95), 3), ((.55, .42, .34), .35)] * 2, .55, 'biscotto', 3); z = np.linspace(-4, 4, 9); o += sp([(0, 1.75, k) for k in z], .34)
    for k in (-3, -1, 1, 3): o += sp([(0, y, k) for y in np.linspace(-.6, 1.6, 4)], .25)
    for k in (-3, 1): o += dote(ciuffo(.42, .62, 2, 7, n=14, lati=12).t(T(0, 2.02, k)), .2)
    return dote(o) if False else o
@pezzo
def savoiardo(): # a lady finger standing in a fence, with sugar on it
    p = tonda(1, 14, 9, 'biscotto', (1.12, 1.08, 1.0), .05, 2.0, 2); [q.v.__setitem__(slice(None), np.sign(q.v) * np.abs(q.v) ** np.array([1, .62, 1]) * np.array([.52, 1.45, .30]) + np.array([0, 1.25, 0])) for q in p]; return dote(p)
@pezzo
def marsh(): return dote(tornio([(.01, 0), (.80, 0), (.96, .10), (1.0, .32), (1.0, .95), (.96, 1.18), (.80, 1.28), (.01, 1.30)], 20, 'panna', BIANCO, 180), .45, 0, 1)
@pezzo
def briciola(): return dote(tonda(.44, 9, 6, 'panna', (1.0, .90, .72), .34, 2.4, 5, .80).t(T(0, .30, 0)), .5, .34) + dote(tonda(.475, 9, 3, 'biscotto', (1.5, 1.25, .95), .34, 2.4, 5, .80, .55).t(T(0, .30, 0) @ RZ(.7) @ RX(.35)), .2, .22) # a piece of white bread, with a bit of crust
@pezzo
def tavoletta(): # a bar of chocolate stuck in the ground, one corner bitten
    o = cubo(6.2, 9.0, .75, 'cioccolato', (.62, .56, .52), 'XxYyZz', .16)
    for i in range(3):
        for j in range(4): x, y = -1.95 + i * 1.95, 1.25 + j * 2.12; o += Pz(q for s in (1, -1) for q in cubo(1.7, .34, 1.86, 'cioccolato', (.62, .56, .52), 'XxYZz', .17).t(T(x, y, .36 * s) @ RX(PI / 2 * s)))
    return dote(o)
@pezzo
def perla(): return dote(tonda(.5, 10, 7, 'caramella', BIANCO), .2, 0, 1)
# ---- the valley of chocolate: a few big things
@pezzo
def zucca(): # a candied pumpkin as big as a hut: deep lobes, a curl of green for a stalk, a collar of sugar; 6.4 m wide
    a = np.linspace(0, 2 * PI, 73); p = np.linspace(-PI / 2, PI / 2, 15); N = 9; l = 1 - .12 * np.abs(np.cos(a * N / 2)) ** 3 + .012 * np.sin(a * 2 + 1)
    R = np.cos(p)[:, None] ** .80 * 3.2 * (1 - (1 - l)[None] * np.cos(p)[:, None] ** .35); Y = 2.25 + np.sin(p)[:, None] * 2.25 - .55 * np.exp(-(np.cos(p)[:, None] / .30) ** 2) * (p[:, None] > 0); P = np.stack([R * np.sin(a), np.broadcast_to(Y, R.shape), R * np.cos(a)], -1); q = pelle(P, 'caramella', h_('#f07a1c')); k = (np.clip(1 - l, 0, 1) / .12)[None] ** 1.5 * np.ones((15, 1)); q[0].c = np.array(h_('#f88c26')) * (1 - .40 * k.reshape(-1, 1)) + np.array(h_('#d8600f')) * (.40 * k.reshape(-1, 1)); o = dote(q, .45)
    o += dote(spinta(curva([(0, 3.7, 0), (.05, 4.5, .05), (.45, 5.3, .1), (1.25, 5.6, .1), (1.5, 5.0, .05), (1.1, 4.7, 0)], 16), np.linspace(.50, .13, 16), lambda a, k: 1 + .16 * np.cos(5 * a), 10, 'glassa', h_('#6f9f3c')), .3)
    for i in range(3): t = np.linspace(0, 1, 15); g = i * 2.1 + .4; o += dote(filo([(math.cos(g) * (.5 + 1.9 * x) + .28 * (1 - x * .5) * math.cos(x * 17), 3.95 - .1 * x + .28 * math.sin(x * 17) * (1 - x * .4) + .25, math.sin(g) * (.5 + 1.9 * x)) for x in t], .085, h_('#86b84c')), .3)
    return o
@pezzo
def mela(): # a candy apple, its stick up, on a puddle of caramel; 5.6 m wide
    a = np.linspace(0, 2 * PI, 41); p = np.linspace(-PI / 2, PI / 2, 17); R = 2.8 * np.cos(p) ** .86 * (1 + .05 * np.sin(p)); Y = 2.75 + 2.55 * np.sin(p) - .85 * np.exp(-(np.cos(p) / .30) ** 2) * (p > 0) + .35 * np.exp(-(np.cos(p) / .30) ** 2) * (p < 0); k = 1 + .025 * np.sin(5 * a)
    P = np.stack([R[:, None] * k * np.sin(a), np.repeat(Y[:, None], 41, 1), R[:, None] * k * np.cos(a)], -1); o = dote(pelle(P, 'caramella', h_('#d8101c')), .55)
    o += dote(tornio([(3.5, 0), (3.45, .28), (2.9, .50), (1.9, .55)], 28, 'caramella', h_('#c0181c')), .5) + dote(tornio([(.30, 4.2), (.30, 8.0), (.24, 8.25), (.01, 8.35)], 12, 'glassa', (.98, .88, .68)))
    for i in range(4): g = .6 + i * 1.57; d = np.array([math.sin(g), 0, math.cos(g)]); o += dote(tonda(.33, 9, 6, 'caramella', h_('#d8101c')).t(T(*(d * 3.55)) @ T(0, .22, 0) @ S(1, .8, 1)), .5)
    return o
@pezzo
def fungo(): # a mushroom of cream: a stalk of marshmallow, a cap of glossy icing with sugar dots; 7 m high
    o = dote(tornio([(1.5, 0), (1.25, .5), (1.0, 1.8), (.92, 3.2), (1.05, 4.0), (1.5, 4.35)], 20, 'panna', (1, .97, .92), 180), .5); a = np.linspace(0, 2 * PI, 41)
    Q = [(1.0, 4.35, 0), (2.2, 4.10, .02), (3.15, 4.00, .04), (3.55, 4.18, .05), (3.62, 4.55, .05), (3.35, 5.25, .04), (2.75, 6.00, .03), (1.8, 6.62, .02), (.8, 6.95, 0), (.02, 7.02, 0)]; P = np.array([np.stack([r * (1 + k * np.sin(a * 5)) * np.sin(a), np.full(41, y) + .9 * k * np.sin(a * 5), r * (1 + k * np.sin(a * 5)) * np.cos(a)], 1) for r, y, k in Q]); o += dote(pelle(P[:3], 'panna', (1, .93, .84)), .5) + dote(pelle(P[2:], 'caramella', BIANCO), .35, 0, 1)
    for i, (e, g, r) in enumerate([(.25, .3, .42), (.32, 1.5, .55), (.22, 2.7, .40), (.34, 3.8, .50), (.24, 5.0, .46), (.72, .9, .42), (.78, 2.9, .5), (.70, 4.7, .40), (1.3, 0, .46)]): x = 3.45 * math.cos(e) ** .8; y = 4.45 + 2.6 * math.sin(e); o += dote(tonda(r, 9, 6, 'zucchero', (1, 1, 1)).t(T(x * math.sin(g) * .97, y, x * math.cos(g) * .97) @ S(1, .75, 1)), .4)
    return o
@pezzo
def spuma(): # foam where the chocolate lands: a bank of cream bubbles, 10 m long, along x
    q = G_(8); o = Pz()
    for i in range(17): x = (i / 16 - .5) * 9.6; r = .95 + 1.25 * q.random(); o += dote(tonda(r, 9, 5, 'panna', (1, .95, .88), .05, 1.7, i, .82).t(T(x, .15 + .35 * q.random(), (q.random() - .5) * 3.4) @ RY(i)), .6, 0, .5)
    return o
@pezzo
def fiocco(): # a great tree of candy floss: three soft clouds on a trunk of twisted sugar; 17 m high
    o = dote(canna(curva([(0, -.5, 0), (.25, 3, .1), (-.15, 6, .2), (.1, 9.4, 0)], 14), np.linspace(1.15, .55, 14), [(BIANCO, 1.3), (ROSA, 1), (BIANCO, 1.3), (LAMPO, .5)], .10, 'caramella', 3, False), .25); q = G_(21)
    for i, (x, y, z, r) in enumerate([(0, 11.2, 0, 4.5), (3.3, 9.6, .8, 3.1), (-3.2, 9.9, -.5, 3.2), (.6, 9.4, 3.2, 2.9), (-.4, 9.6, -3.2, 3.0), (1.5, 14.0, .2, 3.1), (-1.7, 13.6, -.4, 2.9), (.1, 16.0, 0, 2.0)]): o += dote(tonda(r, 15, 9, 'panna', (1, .97, .98), .13, 2.6, i + 3, .90).t(T(x, y, z) @ RY(i * 1.3)), .85, 0, 1)
    return o
@pezzo
def ghiera(): # a ring of golden caramel that holds the glass pipes: radius 1, 1.1 high, along y
    return dote(tornio([(.98, 0), (1.16, .06), (1.22, .22), (1.14, .40), (1.10, .55), (1.14, .70), (1.22, .88), (1.16, 1.04), (.98, 1.10)], 26, 'caramella', h_('#e0a02c')), .1)
@pezzo
def collina(): # an island of sugar grass in the river, its foot in the foam; 20 m wide, 5 m high in the middle (x = z = 0)
    a = np.linspace(0, 2 * PI, 49); W = 1 + .10 * np.sin(a * 2 + .6) + .07 * np.sin(a * 3 + 2) + .03 * np.sin(a * 7); R_ = []; C_ = []
    for r, y, c in ((10.0, -1.6, (.80, .62, .40)), (10.05, .1, (.95, .78, .55)), (9.85, 1.0, (.95, .78, .55)), (9.5, 1.55, (.36, .62, .12)), (8.4, 2.35, (.40, .70, .14)), (6.6, 3.3, (.44, .76, .16)), (4.4, 4.2, (.48, .82, .18)), (2.2, 4.8, (.52, .86, .20)), (.02, 5.0, (.54, .88, .21))): R_.append(np.stack([r * W * np.sin(a), y + .22 * np.sin(a * 3 + r) * (r < 9), r * W * np.cos(a)], 1)); C_.append(np.tile(c, (49, 1)))
    P = np.array(R_); q = pelle(P[:4], 'spugna', BIANCO); q[0].c = np.concatenate(C_[:4]); g = pelle(P[3:], 'zucchero', BIANCO); g[0].c = np.concatenate(C_[3:]) * 1.0; o = dote(q, .2) + dote(g, .35)
    for i in range(40): t = i / 40 * 2 * PI; w = 1 + .10 * math.sin(t * 2 + .6) + .07 * math.sin(t * 3 + 2); o += dote(tonda(.62 + .22 * math.sin(i * 2.3), 9, 5, 'panna', (1, .96, .88), .06, 1.9, i, .8).t(T(10.0 * w * math.sin(t), 1.45, 10.0 * w * math.cos(t))), .5)
    return o
