# The Volcano (course 98, game/terranera.js): what people have built on the black lava. The village of Terranera (a name of ours): cubes of lava stone with pale joints, low white domes, doors of coral and sea green, tiles painted
# in blue and yellow, bougainvillea; its gate astride the road, its clock tower. Further on the same houses come out of a flow that has set. All our own drawing, no signs of any faith: on the tower turns a cockatiel of gold.
# Same tools and same method as the village in the snow and the lighthouse (giro_case.py, giro_faro.py): what has many small parts is modelled in full and photographed straight from the front, what stands out is a true solid.
#   blender --background --python terranera.py -- <folder> [samples] [only=lava,porta_a,forme]        then art/terranera_pacco.py
# axes of every shape: y = 0 the ground (the gate: the road), the front on +z, towards who arrives; x to his right
import os; exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'giro_faro.py'), encoding='utf-8').read().replace("__name__ == '__main__'", 'False'), 'giro_faro.py', 'exec'))
luce_((1.12, .92, .76), .67); h = visto # the black coast in the late afternoon
CAL, CAL2, MAL = h('#f1e7d7'), h('#d9c8b0'), h('#a3948a'); LAV = [h(x) for x in ('#574b4f', '#4a4047', '#64544f', '#51464d', '#6d5a53', '#443b43')]; LAV_ = np.mean(LAV, 0)
COR, TEA, COB, VRD, OCR, RSA, TER_ = h('#d9573d'), h('#2b918d'), h('#2f62ad'), h('#4f8759'), h('#e3ad62'), h('#d37659'), h('#c4704c'); LEG, FER_, GIA = h('#8a6042'), h('#3a3338'), h('#f0c04a'); LU = V3(1., .72, .34)

# ================= the pictures =================
def lava(): return conci_(211, 3.2, 7, .40, 6, LAV, .060, .017, .022, .62, MAL, 7), 3.2, 2.8 # blocks of lava stone, none like another, in their pale mortar
def secco_n(): return conci_(213, 3.2, 6, .27, 7, LAV + [h('#7d5f52')], .12, .014, .012, .80, h('#2a2428'), 7), 3.2, 1.62 # the dry walls of the terraces
def calce_n(): return conci_(215, 3.0, 6, .40, 5, [CAL, CAL * .975, CAL * [1, .985, .955]], .034, .006, .004, .55, CAL * .85, 7), 3.0, 2.4
def coppi_n(): return coppi(-.1, 2.26, 2.3, TER_, g0(217), .27, .42), 2.16, 2.1
def porta_n(c, seme): # two leaves with their raised panels under a round arch, the white band that is painted round every opening, a fan of glass, a lantern over it
    g = g0(seme); W, H_ = 2.7, 3.7; x, r, ya = W / 2, .76, 2.02; R = vano_(x, r, 0, ya, .26, CAL2) + archivolto(x, r, ya, .27, .09, 'm', CAL, 1., False, 12) + Pz(q for s in (-1, 1) for q in cubo(.27, ya, .18, 'm', CAL, 'XxZ', b=.02).t(T(x + s * (r + .135), 0, 0))) + lunetta(r, -.19, g, 4).t(T(x, ya, 0)) + cubo(2 * r, .11, .14, 'm', c * .75, b=.02).t(T(x, ya - .05, -.15))
    for s in (-1, 1):
        R += cubo(r - .012, ya - .05, .07, 'm', c * (.95 + .08 * g.random()), 'XxYyZ', b=.012).t(T(x + s * r / 2, 0, -.20))
        for y0, y1 in ((.14, .74), (.86, 1.42), (1.54, 1.88)): R += cubo(r - .22, y1 - y0, .05, 'm', c * 1.12, b=.03).t(T(x + s * r / 2, y0, -.150)) + cubo(r - .36, y1 - y0 - .14, .05, 'm', c * .92, b=.025).t(T(x + s * r / 2, y0 + .07, -.118))
        R += sfera(.045, 8, 6, 'm', ORO_).t(T(x + s * .11, 1.06, -.10))
    R += tubo([(x, ya + r + .30, .0), (x, ya + r + .44, .10), (x, ya + r + .40, .22)], .022, 5, 'm', FER_) + tornio([(.07, 0), (.12, .05), (.13, .26), (.05, .36)], 6, 'vetro', LU).luce(1.).t(T(x, ya + r + .04, .22)) + tornio([(.16, .26), (.05, .40)], 6, 'm', FER_).t(T(x, ya + r + .04, .22))
    return R, W, H_
def finestra_n(c, seme, fi): # open shutters of thin slats, the white band, pots on the sill
    g = g0(seme); W, H_ = 2.5, 2.35; x, w, hh, y0 = W / 2, .94, 1.34, .56; R = finestra_dentro(w, hh, -.20, g, 'velo').t(T(x, y0, 0)) + buco(x - w / 2 - .19, x + w / 2 + .19, y0 - .04, y0 + hh + .20, x - w / 2, x + w / 2, y0, y0 + hh, 'm', CAL, .05, .26) + infisso(w, hh, -.12, 2, (.66,), CAL2, .060).t(T(x, y0, 0)) + cubo(w + .56, .12, .30, 'm', CAL, b=.025).t(T(x, y0 - .13, .06))
    for s in (-1, 1):
        xs = x + s * (w / 2 + .20 + .25); R += cubo(.50, hh + .04, .045, 'm', c, b=.01).t(T(xs, y0 - .02, .08)) + Pz(q for k in range(17) for q in pelle([[(xs - .185, y0 + .09 + k * .070, .112), (xs + .185, y0 + .09 + k * .070, .112)], [(xs - .185, y0 + .15 + k * .070, .090), (xs + .185, y0 + .15 + k * .070, .090)]], 'm', c * (1.10 if k != 8 else .9)))
        R += Pz(q for xx in (xs - .215, xs + .215) for q in cubo(.07, hh, .03, 'm', c * .96, b=.008).t(T(xx, y0, .11))) + Pz(q for yy in (0, hh * .5, hh - .08) for q in cubo(.40, .08, .03, 'm', c * .96, b=.008).t(T(xs, y0 + yy, .11)))
    for k in (-.38, 0, .36): R += tornio([(.085, 0), (.13, .17), (.145, .17), (.145, .21)], 9, 'm', TER_ * (.95 + .15 * g.random())).t(T(x + k, y0 - .01, .14))
    return R + fiori(x, y0 + .17, w + .12, .14, g, fi), W, H_
def finestrella(): # a small arched window in the thick wall, a grate, the light of a lamp behind it
    g = g0(231); W, H_ = 1.5, 2.1; x, r, ya, y0 = W / 2, .36, 1.16, .46; A = [(x + r, y0)] + [(x + r * math.cos(t), ya + r * math.sin(t)) for t in np.linspace(0, PI, 13)] + [(x - r, y0)]; R = poligono(np.array([(a, b, -.24) for a, b in A]), 'vetro', LU).luce(.86) + vano_(x, r, y0, ya, .26, CAL2) + archivolto(x, r, ya, .20, .08, 'm', CAL, 1., False, 9) + Pz(q for s in (-1, 1) for q in cubo(.20, ya - y0, .16, 'm', CAL, 'XxZ', b=.015).t(T(x + s * (r + .10), y0, 0))) + cubo(1.24, .13, .30, 'm', CAL, b=.02).t(T(x, y0 - .13, .05))
    return R + Pz(q for k in (-.18, 0, .18) for q in tubo([(x + k, y0, -.06), (x + k, ya + math.sqrt(r * r - k * k), -.06)], .020, 5, 'm', FER_, False)) + Pz(q for yy in (.30, .62) for q in tubo([(x - r, y0 + yy, -.05), (x + r, y0 + yy, -.05)], .018, 5, 'm', FER_, False)), W, H_
def arcata(): # an arch that opens on a room: a lamp that hangs, jars against the wall
    g = g0(233); W, H_ = 3.1, 4.0; x, r, ya = W / 2, 1.10, 2.42; R = vano_(x, r, 0, ya, .62, CAL2) + archivolto(x, r, ya, .30, .10, 'm', CAL, 1., False, 13) + Pz(q for s in (-1, 1) for q in cubo(.30, ya, .20, 'm', CAL, 'XxZ', b=.02).t(T(x + s * (r + .15), 0, 0))) + Pz(q for s in (-1, 1) for q in cubo(.40, .16, .30, 'm', CAL, b=.02).t(T(x + s * (r + .15), ya - .08, .02)))
    R += poligono(np.array([(x + 1.2, 0, -2.0)] + [(x + 1.2 * math.cos(t), ya + 1.2 * math.sin(t), -2.0) for t in np.linspace(0, PI, 15)] + [(x - 1.2, 0, -2.0)]), 'vetro', h('#b9683c')).luce(.30) + pelle([[(x - 1.15, 0, 0), (x + 1.15, 0, 0)], [(x - 1.15, 0, -2.0), (x + 1.15, 0, -2.0)]], 'm', h('#a98a70')) + tubo([(x + .1, 3.5, -1.0), (x + .1, 2.55, -1.0)], .015, 4, 'm', FER_) + sfera(.24, 12, 8, 'vetro', V3(1., .86, .56)).luce(1.).t(T(x + .1, 2.36, -1.0)) + tornio([(.10, 0), (.30, -.10), (.34, -.16)][::-1], 10, 'm', h('#c98a3c')).t(T(x + .1, 2.72, -1.0))
    for k, (a, s, c) in enumerate(((-.66, 1.15, TER_), (-.18, .82, h('#d8a070')), (.62, 1.0, TER_ * .85))): R += tornio([(.13, 0), (.28, .22), (.33, .48), (.26, .78), (.12, .94), (.11, 1.06), (.18, 1.12)], 12, 'm', c).t(S(s)).t(T(x + a, 0, -1.35 - .2 * k))
    return R, W, H_
def orologio_n(): # a clock of painted tiles: a ring of cobalt with its yellow marks, a sun in the middle
    R = Pz(); x = y = 1.4; R += tornio([(1.38, 0), (1.38, .09), (1.28, .14), (1.20, .12)], 40, 'm', CAL).t(RX(PI / 2)).t(T(x, y, 0)) + disco(1.22, 40, 'm', COB).t(RX(PI / 2)).t(T(x, y, .05)) + disco(.86, 40, 'vetro', CAL).luce(.20).t(RX(PI / 2)).t(T(x, y, .07)) + tubo([(x + .87 * math.cos(a), y + .87 * math.sin(a), .07) for a in np.linspace(0, 2 * PI, 41)], .022, 5, 'm', GIA, False)
    for k in range(16): a = k * PI / 8; l = .60 if k % 2 == 0 else .46; d, n = V3(math.sin(a), math.cos(a), 0), V3(math.cos(a), -math.sin(a), 0); C = V3(x, y, .08); R += pelle([[C + d * .20 + n * .075, C + d * .20 - n * .075], [C + d * l, C + d * l]], 'm', GIA if k % 2 == 0 else h('#e08a3c'))
    R += disco(.25, 24, 'm', GIA).t(RX(PI / 2)).t(T(x, y, .09))
    for k in range(12): a = k * PI / 6; w, l = (.12, .25) if k % 3 == 0 else (.07, .17); R += cubo(w, l, .02, 'm', GIA if k % 3 else CAL).t(T(0, .92, .06)).t(RZ(-a)).t(T(x, y, 0))
    for a, l, w in ((-PI * .36, .50, .085), (PI / 3, .78, .060)): R += pelle([[(e * ww, yy, .12) for e in (-1, 1)] for yy, ww in ((-.14, w * .5), (0, w * .8), (l * .72, w), (l, .004))], 'm', h('#2a2a3c')).t(RZ(a)).t(T(x, y, 0))
    return R + sfera(.07, 10, 7, 'm', h('#2a2a3c')).t(T(x, y, .11)), 2.8, 2.8
def petali(seme, cs, verdi, n, W, H_, dove, l0=.17): # bracts by the hundred: dove(g) -> place, which way it looks
    g = g0(seme); V, F, C = [], [], []; fq = np.array([[0, 1, 4, 3], [1, 2, 5, 4]])
    for i in range(n):
        p, d = dove(g, i / n); d = d / np.linalg.norm(d); su = vN_(np.cross(d, V3(g.normal(), g.normal(), g.normal()))); b = np.cross(su, d); v = g.random() < verdi; l = l0 * (.75 + .5 * g.random()) * (1.15 if v else 1); w = l * (.30 if v else .42); c = h(('#4f7a3c', '#6b9448', '#3d6434')[g.integers(3)]) if v else cs[g.integers(len(cs))] * (.88 + .24 * g.random())
        F.append(fq + 6 * len(V)); m = su * .30 * l; V.append(np.array([p - b * w * .5, p, p + b * w * .5, p + d * l * .55 - b * w + m, p + d * l * .62, p + d * l * .55 + b * w + m])); C.append(np.stack([c * .80, c * .86, c * .80, c, c * 1.05, c])); F.append(np.array([[3, 4, 6, 6], [4, 5, 6, 6]]) + 6 * (len(V) - 1)) if False else None; V[-1] = np.concatenate([V[-1], [p + d * l, p + d * l, p + d * l]]); F[-1] = np.array([[0, 1, 4, 3], [1, 2, 5, 4], [3, 4, 7, 6], [4, 5, 8, 7]]) + 9 * (len(V) - 1); C[-1] = np.concatenate([C[-1], [c * 1.10] * 3])
    return Pz([Patch(np.concatenate(V), np.concatenate(F), np.zeros((9 * len(V), 2)), 'm', np.clip(np.concatenate(C), 0, 1), np.zeros((9 * len(V), 2)))])
vN_ = lambda a: a / max(1e-9, np.linalg.norm(a))
def spruzzo(): # a spray of broom: thin green arcs that open like a fountain, gold all along
    g = g0(247); R = Pz(); W, H_ = 2.6, 2.3; L = []
    for i in range(150):
        a = (g.random() * 2 - 1) * 1.45; l = (1.30 + .75 * g.random()) * (1 - .10 * abs(a)); x, y, z = 1.3 + .10 * g.normal(), .06, .4 * (g.random() - .5); b = a * .62; P = []
        for k in range(9): P.append((x, y, z)); b += a * .060 + .012 * math.sin(i * 1.7); x += math.sin(b) * l / 8; y += math.cos(b) * l / 8; z += .02 * math.sin(i)
        R += pelle([[(px - .010 * (1 - k / 10), py, pz) for k, (px, py, pz) in enumerate(P)], [(px + .010 * (1 - k / 10), py, pz) for k, (px, py, pz) in enumerate(P)]][::-1], 'm', h(('#7f9a4a', '#94ac58', '#68833e')[i % 3])); L.append(np.array(P))
    cs = [h(x) for x in ('#f7c62a', '#ffdd58', '#eaa91c', '#ffd23c', '#ffe98c')]
    def dove(g, t): P = L[g.integers(len(L))]; k = 1.2 + 6.8 * g.random() ** .72; i = min(7, int(k)); p = P[i] * (1 - k + i) + P[i + 1] * (k - i); return p + V3(g.normal() * .030, g.normal() * .026, .03 + .05 * g.random()), V3(g.normal() * .7, .4 + .6 * g.random(), .7)
    return R + petali(249, cs, 0., 2900, W, H_, dove, .115), W, H_
def boug(seme): # a cascade of bougainvillea
    cs = [h(x) for x in ('#c8358a', '#dd58a6', '#a92a77', '#e87db9', '#d1408f')]
    def dove(g, t):
        k = g.integers(7); cx, cy, r = ((1.4, 1.75, .78), (.85, 1.45, .62), (1.95, 1.50, .62), (1.25, .95, .58), (1.75, .85, .46), (.75, 2.05, .45), (1.45, .48, .36))[k]; a, q = 6.283 * g.random(), math.sqrt(g.random()) * 1.02; z = .42 * math.sqrt(max(0, 1 - q * q)); n = V3(math.cos(a) * q, math.sin(a) * q, .55 + .5 * g.random()); return V3(cx + r * q * math.cos(a), cy + r * q * math.sin(a), z * r + .10 * g.random()), n + V3(0, -.35, 0)
    return lambda: (petali(seme, cs, .17, 2100, 2.8, 2.8, dove), 2.8, 2.8)
def ginestra_(): # broom in flower: green stems like rushes, each full of yellow towards its tip
    g = g0(241); R = Pz(); W, H_ = 3.4, 2.5; L = []
    for i in range(190):
        a = g.normal() * .50; x0 = 1.7 + .55 * (g.random() - .5) + .25 * a; l = (1.55 + .85 * g.random()) * (1 - .22 * abs(a)); z0 = .5 * (g.random() - .5); P = []; x, y, z = x0, -.05, z0; b = a * .55
        for k in range(8): P.append((x, y, z)); b += a * .085; x += math.sin(b) * l / 7; y += math.cos(b) * l / 7; z += .03 * math.sin(i)
        R += pelle([[(px - .013 * (1 - k / 9), py, pz) for k, (px, py, pz) in enumerate(P)], [(px + .013 * (1 - k / 9), py, pz) for k, (px, py, pz) in enumerate(P)]][::-1], 'm', h(('#6f8d47', '#86a354', '#5b7a3d')[i % 3])); L.append(np.array(P))
    cs = [h(x) for x in ('#f5c52c', '#ffdc55', '#e9ac1e', '#f9d23c')]
    def dove(g, t): P = L[g.integers(len(L))]; k = 2.4 + 4.6 * g.random() ** .8; i = min(6, int(k)); p = P[i] * (1 - k + i) + P[i + 1] * (k - i); return p + V3(g.normal() * .035, g.normal() * .03, .03 + .05 * g.random()), V3(g.normal() * .7, .5 + .5 * g.random(), .6)
    return R + petali(243, cs, 0., 2300, W, H_, dove, .125), W, H_
def canne_n(): # the roof of a pergola: canes tied side by side
    g = g0(245); R = piano((-.1, -.1, -.05), (2.6, 0, 0), (0, 2.6, 0), 'm', LEG * .30)
    for i in range(-1, 41): q = g0(600 + i % 40); c = h(('#c8a671', '#b8935e', '#d6b884', '#a98352')[q.integers(4)]) * (.90 + .2 * q.random()); y = (i + .5) * .06; R += pelle([[(x, y + .027 * math.sin(a), .03 * math.cos(a) + .008 * math.sin(x * 2.618 * 2 + i)) for x in np.linspace(-.1, 2.5, 6)] for a in (-1.4, 0, 1.4)], 'm', c)
    return R + Pz(q for x in (.3, 1.1, 1.9) for q in cubo(.05, 2.6, .02, 'm', LEG * .8).t(T(x, -.1, .04))), 2.4, 2.4
def ringhiera_n(): # iron, with its curls
    R = cubo(2.3, .05, .07, 'm', FER_, b=.01).t(T(1, .98, 0)) + cubo(2.3, .04, .05, 'm', FER_, b=.01).t(T(1, .10, 0)) + cubo(2.3, .03, .04, 'm', FER_).t(T(1, .74, 0))
    for i in range(-1, 17): R += tubo([((i + .5) * .125, .12, 0), ((i + .5) * .125, .76, 0)], .012, 5, 'm', FER_, False)
    for i in range(-1, 5): R += tubo([(.25 + i * .5 + .085 * math.cos(a) * (1 if a < 6.28 else .6), .865 + .085 * math.sin(a), 0) for a in np.linspace(0, 2 * PI, 15)], .013, 5, 'm', FER_, False) + tubo([(i * .5 + .055 * math.cos(a), .865 + .085 * math.sin(a), 0) for a in np.linspace(0, 2 * PI, 11)], .011, 5, 'm', FER_, False)
    return R, 2, 1.06
def maiolica(): # 4 x 4 tiles: quarter rounds of cobalt that meet in a ring, a yellow star
    R = piano((-.1, -.1, -.01), (1.4, 0, 0), (0, 1.4, 0), 'm', CAL2 * .7); a_ = .30
    for i in range(-1, 5):
        for j in range(-1, 5):
            x, y = i * a_, j * a_; q = g0(700 + (i % 4) * 4 + j % 4); k = .94 + .1 * q.random(); R += cubo(a_ - .012, a_ - .012, .02, 'm', CAL * k, 'XxYyZ', b=.006).t(T(x + a_ / 2, y + .006, 0))
            for (u, v), a0 in (((0, 0), 0), ((a_, 0), PI / 2), ((a_, a_), PI), ((0, a_), 1.5 * PI)): t = np.linspace(a0 + .05, a0 + PI / 2 - .05, 7); R += pelle([[(x + u + r * math.cos(b), y + v + r * math.sin(b), .0125) for b in t] for r in (.138, .092)], 'm', COB * k)
            R += poligono(np.array([(x + .15 + (.055 if m % 2 == 0 else .024) * math.cos(m * PI / 4), y + .15 + (.055 if m % 2 == 0 else .024) * math.sin(m * PI / 4), .013) for m in range(8)]), 'm', GIA * k)
    return R, 1.2, 1.2
def tondo_n(): # the roundel of the gate, in painted tiles: a cockatiel of gold on cobalt, among little stars
    R = Pz(); x = y = 1.6; R += tornio([(1.58, 0), (1.58, .10), (1.48, .16), (1.38, .13)], 44, 'm', CAL).t(RX(PI / 2)).t(T(x, y, 0)) + disco(1.42, 44, 'm', COB).t(RX(PI / 2)).t(T(x, y, .04)) + tubo([(x + 1.20 * math.cos(a), y + 1.20 * math.sin(a), .05) for a in np.linspace(0, 2 * PI, 45)], .030, 5, 'm', GIA, False)
    for k in range(24): a = (k + .5) * PI / 12; R += poligono(np.array([(x + 1.31 * math.cos(a) + (.055 if m % 2 == 0 else .024) * math.cos(m * PI / 4), y + 1.31 * math.sin(a) + (.055 if m % 2 == 0 else .024) * math.sin(m * PI / 4), .055) for m in range(8)]), 'm', CAL)
    K_ = lambda L: [(x + .05 + a * .42, y - .42 + b * .42) for a, b in L]; U = [(.10, .06), (.42, .42), (.66, .95), (.66, 1.38), (.72, 1.60), (.96, 1.66), (1.02, 1.80), (.88, 1.96), (.74, 2.08)]; cr = [(.70, 2.18), (.66, 2.52), (.46, 2.98), (.14, 3.20), (.24, 2.86), (-.02, 2.94), (.18, 2.56), (.06, 2.50), (.34, 2.14)]; D = [(.20, 1.80), (-.10, 1.36), (-.52, .84), (-1.05, .30), (-1.72, -.42), (-2.30, -1.02), (-2.12, -1.14), (-1.40, -.62), (-.80, -.18), (-.30, .04)]
    def piatta(L, z, c): # a flat shape of any outline
        from mathutils.geometry import tessellate_polygon; f = np.array(tessellate_polygon([[Vector((a, b, 0)) for a, b in L]])); V = np.array([(a, b, z) for a, b in L]); n = np.cross(V[f[:, 1]] - V[f[:, 0]], V[f[:, 2]] - V[f[:, 0]])[:, 2]; f[n < 0] = f[n < 0][:, ::-1]; return Pz([Patch(V, np.hstack([f, f[:, -1:]]), np.zeros((len(V), 2)), 'm', np.repeat(np.asarray(c)[None], len(V), 0), np.zeros((len(V), 2)))])
    R += piatta(K_(np.vstack([liscia_(U, 4)[:-3], liscia_(cr, 4)[:-3], liscia_(D, 4)[:-3]])), .07, GIA) + piatta(K_(liscia_([(.30, 1.20), (-.06, .92), (-.62, .30), (-1.20, -.20), (-.72, -.02), (-.20, .28), (.26, .78)], 4)), .085, h('#f7e3a8')) + disco(.075, 16, 'm', h('#e2653a')).t(RX(PI / 2)).t(T(*K_([(.48, 1.62)])[0], .09)) + disco(.032, 12, 'm', h('#2a2a3c')).t(RX(PI / 2)).t(T(*K_([(.72, 1.84)])[0], .095))
    R += Pz(q for a, b, s in ((-.62, .52, 1), (.72, -.10, .8), (-.80, .02, .7), (.55, -.72, .9), (-.12, -.92, .7)) for q in poligono(np.array([(x + a + s * (.10 if m % 2 == 0 else .036) * math.cos(m * PI / 4), y + b + s * (.10 if m % 2 == 0 else .036) * math.sin(m * PI / 4), .055) for m in range(8)]), 'm', CAL))
    return R, 3.2, 3.2
TOPPE = dict(bianco=tinta_(), globo=tinta_(1.), lava=lava, secco_n=secco_n, calce_n=calce_n, coppi_n=coppi_n, porta_a=lambda: porta_n(COR, 221), porta_b=lambda: porta_n(TEA, 223), fin_a=lambda: finestra_n(COB, 225, ['#e0443c', '#f0704c', '#c8303a']), fin_b=lambda: finestra_n(VRD, 227, ['#f0b0c4', '#e0558a', '#f5d6dc']), finestrella=finestrella, arcata=arcata, orologio_n=orologio_n, boug_a=boug(235), boug_b=boug(237), ginestra=ginestra_, spruzzo=spruzzo, tondo_n=tondo_n, canne_n=canne_n, ringhiera_n=ringhiera_n, maiolica=maiolica)
D_T = dict(bianco=16, globo=16, lava=92, secco_n=84, calce_n=56, coppi_n=80, porta_a=80, porta_b=80, fin_a=92, fin_b=92, finestrella=92, arcata=80, orologio_n=92, boug_a=84, boug_b=84, ginestra=84, spruzzo=84, tondo_n=84, canne_n=56, ringhiera_n=96, maiolica=120)
TOPPE_M.update(porta_a=(2.7, 3.7), porta_b=(2.7, 3.7), fin_a=(2.5, 2.35), fin_b=(2.5, 2.35), finestrella=(1.5, 2.1), arcata=(3.1, 4.0), orologio_n=(2.8, 2.8), boug_a=(2.8, 2.8), boug_b=(2.8, 2.8), ginestra=(3.4, 2.5), spruzzo=(2.6, 2.3), tondo_n=(3.2, 3.2), ringhiera_n=(2, 1.06)); MISURE.update(lava=(3.2, 2.8), secco_n=(3.2, 1.62), calce_n=(3.0, 2.4), coppi_n=(2.16, 2.1), canne_n=(2.4, 2.4), maiolica=(1.2, 1.2))
_t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'giro_case.py'), encoding='utf-8').read(); exec(_t[_t.index('def calore('):_t.index('\ndef cumulo(')].replace("('finestra', 'finestra_v', 'portafinestra')", "('finestrella', 'arcata')")) # here the warm light comes out of the little windows and of the great arches

# ================= the shapes =================
BOR = [(-.06, -.06), (.07, -.05), (.12, .02), (.12, .34), (.08, .43), (.0, .46), (-.22, .46), (-.30, .36)]; BOR_L = [(-.05, -.06), (.12, .02), (.10, .44), (-.30, .46)]
def giro_q(W, D, r, n): return [(cx + r * math.cos(a0 + t), cz + r * math.sin(a0 + t)) for cx, cz, a0 in ((W - r, -D + r, -PI / 2), (W - r, D - r, 0), (-W + r, D - r, PI / 2), (-W + r, -D + r, PI)) for t in np.linspace(0, PI / 2, n)] # a rectangle with round corners, walked so that outside is on the left
def anello(pr, via, y=0., mat='bianco', c=CAL, chiuso=True): # a moulding in one piece, soft all round
    V = [V3(p[0], y, p[1]) for p in via]; n = len(V); M_ = []
    for i in range(n): a = V[i] - V[i - 1] if i or chiuso else V[1] - V[0]; b = V[(i + 1) % n] - V[i] if i < n - 1 or chiuso else a; a, b = a / np.linalg.norm(a), b / np.linalg.norm(b); m = V3(a[2] + b[2], 0, -a[0] - b[0]); M_.append(2 * m / (m @ m))
    I = list(range(n)) + ([0] if chiuso else []); return pelle(np.array([[V[i] + M_[i] * x + V3(0, q, 0) for i in I] for x, q in pr])[:, ::-1], mat, c)
def scarpa(mat, W, D, H, k=.05, l=False, c=(1, 1, 1), facce='ZXxz', y0=-2.8): # four walls that lean in a little as they go up: W, D half the width and the depth on the ground
    w_, h_ = MISURE[mat]; cw, ch = (w_, h_) if l else (w_ / 2, h_ / 2); R = Pz(); ny = math.ceil((H - y0) / ch - 1e-6); Y = [min(H, y0 + j * ch) for j in range(ny + 1)]
    for f in facce:
        A, B = (W, D) if f in 'Zz' else (D, W); nx = max(1, round(2 * A / cw)); M = RY({'Z': 0, 'X': PI / 2, 'z': PI, 'x': -PI / 2}[f])
        for j in range(ny):
            for i in range(nx): u0, v0, dv = (i * cw) % w_, (j * ch) % h_, Y[j + 1] - Y[j]; R += pelle([[((A - k * y) * (2 * e / nx - 1), y, B - k * y) for e in (i, i + 1)] for y in (Y[j], Y[j + 1])], mat, c, uv=[(.01 + (u0 + a * cw) * .992, .01 + (v0 + b * dv) * .992) for b in (0, 1) for a in (0, 1)]).t(M)
    return R
def tetto_(W, D, y, l, c=CAL): return anello(BOR_L if l else BOR, giro_q(W, D, .45, 2 if l else 4), y, c=c) + piano((-W + .3, y + .06, D - .3), (2 * W - .6, 0, 0), (0, 0, -2 * D + .6), 'bianco', c * .97) # a flat white roof, its edge round as if it were icing
def cupola_(rx, rz, hh, l, c=CAL, mat='bianco'): n, m = (8, 2) if l else (20, 6); B_ = np.linspace(-.06, PI / 2, m + 1); return pelle([[(rx * math.cos(b) * math.sin(a), hh * math.sin(b), rz * math.cos(b) * math.cos(a)) for a in np.linspace(0, 2 * PI, n + 1)] for b in B_], mat, c)
def maiolica_(rr, hh, l, n=16, m=6): # a dome in painted tiles
    R = Pz(); n, m = (8, 3) if l else (n, m); p = lambda b, a: (rr * math.cos(b) * math.sin(a), hh * math.sin(b), rr * math.cos(b) * math.cos(a)); N_ = lambda b, a: vN_(V3(math.cos(b) * math.sin(a) / rr, math.sin(b) / hh, math.cos(b) * math.cos(a) / rr))
    for j in range(m):
        b0, b1 = PI / 2 * j / m, PI / 2 * (j + 1) / m
        for i in range(n): a0, a1 = 2 * PI * i / n, 2 * PI * (i + 1) / n; q = pelle([[p(b0, a0), p(b0, a1)], [p(b1, a0), p(b1, a1)]], 'maiolica', (1, 1, 1), uv=[(.01 + .6 * ((i + e) % 2) + (.58 * f if (i + e) % 2 == 0 else .58 * f), .01 + .6 * (j % 2) + .58 * g_) for e in (0,) for g_ in (0, 1) for f in (0, 1)]); q[0].n = np.array([N_(b0, a0), N_(b0, a1), N_(b1, a0), N_(b1, a1)]); R += q
    return R
def tegole(W, D, y, hh, l): # a roof of old tiles on four slopes: W, D half the width and the depth at the eaves (W >= D), hh its height
    L = math.hypot(hh, D); R = Pz(); cw, ch = (2.16, 2.1) if l else (1.08, 1.05)
    for A, o, a, b in ((W, (-W, y, D), (1, 0, 0), (0, hh / L, -D / L)), (D, (W, y, D), (0, 0, -1), (-D / L, hh / L, 0)), (W, (W, y, -D), (-1, 0, 0), (0, hh / L, D / L)), (D, (-W, y, -D), (0, 0, 1), (D / L, hh / L, 0))): R += parete('coppi_n', o, a, b, 2 * A, L, cw, ch, (1, 1, 1), lambda x, A=A: max(1e-4, min(x, 2 * A - x, D) * L / D))
    R += pelle([[(x, y - .16, z) for x, z in q] for q in (((-W, D), (W, D)),)] + [[(-W, y, D), (W, y, D)]], 'bianco', TER_ * .8) + Pz(q for s in (-1, 1) for q in pelle([[(s * W, y - .16, D * s), (s * W, y - .16, -D * s)], [(s * W, y, D * s), (s * W, y, -D * s)]], 'bianco', TER_ * .8))
    if not l: R += Pz(q for P in ([(-W, y + .05, D), (-W + D, y + hh + .05, 0)], [(W, y + .05, D), (W - D, y + hh + .05, 0)], [(-W, y + .05, -D), (-W + D, y + hh + .05, 0)], [(W, y + .05, -D), (W - D, y + hh + .05, 0)], [(-W + D - .05, y + hh + .05, 0), (W - D + .05, y + hh + .05, 0)]) for q in tubo(P, .15, 6, 'bianco', TER_ * 1.05))
    return R
def cantoni(W, D, H, k, l, c=h('#6b6064'), lati=(-1, 1)): # the great stones at the corners of the front
    R = Pz(); n = round(H / .50)
    for s in lati:
        for i in range(-1, n if not l else 0): a, b = (.78, .46) if i % 2 else (.46, .78); y = i * H / n; w = .05 - k * (y + .25); R += cubo(a, H / n - .03, b, 'bianco', c * (.90 + .05 * (i * 7 % 4)), ('X' if s > 0 else 'x') + 'YyZ').t(T(s * (W + w - a / 2), y, D + w - b / 2))
    return R
muro_ = lambda q, B, k, lato=0: lieve(q).t(RY(lato * PI / 2) @ T(0, 0, B) @ RX(-math.atan(k))) # what hangs on a wall that leans: 0 in front, -1 on the side of who arrives (x < 0), 1 on the other
def colonna(x, z, hh, l): return tornio([(.36, -1.6), (.35, .0), (.34, .16), (.27, .26), (.24, hh - .34), (.33, hh - .20), (.34, hh)], 6 if l else 12, 'bianco', CAL, 60).t(T(x, 0, z))
def pergola(x0, x1, z0, z1, y, l, fitta=True): # white columns, two beams, canes laid across them
    R = Pz(q for x in (x0 + .3, (x0 + x1) / 2, x1 - .3) for q in colonna(x, z1 - .3, y - .22, l)) + trave_((x0 - .25, y - .12, z1 - .3), (x1 + .25, y - .12, z1 - .3), .22, LEG, l)
    if not l: R += Pz(q for i in range(6) for x in (x0 + .1 + (x1 - x0 - .2) * i / 5,) for q in trave_((x, y + .05, z0), (x, y + .05, z1 + .35), .13, LEG * .9, True))
    w, d = x1 - x0 + .3, z1 - z0 + .2; cw = 2.4 if not l else 4.8; n, m = max(1, round(w / 2.4)), max(1, round(d / 2.4))
    for i in range(n):
        for j in range(m):
            a, b, e, f = x0 - .15 + w * i / n, x0 - .15 + w * (i + 1) / n, z0 + d * j / m, z0 + d * (j + 1) / m; uv = [(.01, .01), (2.38, .01), (.01, 2.38), (2.38, 2.38)]; R += pelle([[(a, y + .16, f), (b, y + .16, f)], [(a, y + .18, e), (b, y + .18, e)]], 'canne_n', (1, 1, 1), uv=uv) + pelle([[(a, y + .12, e), (b, y + .12, e)], [(a, y + .12, f), (b, y + .12, f)]], 'canne_n', (.8, .8, .8), uv=uv)
    return R
def cascata(L): return lieve(Pz(q for i, (x, y, z, w, a, giu) in enumerate(L) for q in carta(V3(x, y, z), V3(math.sin(a), .25, math.cos(a)), V3(.12 * math.sin(i * 2.1), 1, -giu), w, w, ('boug_a', 'boug_b')[i % 2], 2.8, 2.8, nor=vN_(V3(math.sin(a), .45, math.cos(a)))))) # cards of bougainvillea: place, size, which way it looks, how much it leans back
def vaso(x, y, z, r, c, l): # a pot with its geranium
    R = tornio([(r * .62, 0), (r * .98, r * 1.25), (r * 1.10, r * 1.27), (r * 1.10, r * 1.6), (r * .8, r * 1.62)], 5 if l else 9, 'bianco', TER_).t(T(x, y, z)) + sfera(r * 1.25, 5 if l else 7, 3 if l else 5, 'bianco', VRD * .9, .85).t(T(x, y + r * 2.3, z)); return R if l else R + Pz(q for k in range(7) for a in (k * 2.4,) for b in (.35 + .9 * ((k * .37) % 1),) for q in sfera(r * .36, 5, 3, 'bianco', h(c)).t(T(x + r * 1.2 * math.cos(b) * math.cos(a), y + r * 2.3 + r * 1.05 * math.sin(b), z + r * 1.2 * math.cos(b) * math.sin(a))))
def comignolo(x, y, z, l): return tornio([(.34, -.2), (.30, 1.0), (.44, 1.06), (.44, 1.2), (.30, 1.52), (.05, 1.72)], 5 if l else 10, 'bianco', CAL, 50).t(T(x, y, z))
def panca(x, z, w, l, k=.05): # a bench of masonry along the wall, its back in painted tiles
    R = cubo(w, .50, .62, 'bianco', CAL, 'XxYZ', b=0 if l else .07).t(T(x, 0, z + .31)); n = max(1, round(w / 1.2)); return R + lieve(Pz(q for i in range(n) for q in pelle([[(x - w / 2 + w * (i + a) / n, y, z + .06 - k * y) for a in (0, 1)] for y in (.50, 1.28)], 'maiolica', (1, 1, 1), uv=[(.01, .01), (1.19, .01), (.01, .79), (1.19, .79)])))
def casa_na(l=False): # a cube of black stone with its white dome, a lower one beside it, a pergola on three white columns, the bougainvillea that has climbed on it
    W, D, H, k = 3.9, 3.7, 5.7, .05; A = scarpa('lava', W, D, H, k, l) + tetto_(W - k * H, D - k * H, H, l) + cupola_(2.75, 2.6, 1.75, l).t(T(0, H + .22, 0)) + cantoni(W, D, H, k, l) + (Pz() if l else sfera(.20, 8, 5, 'bianco', CAL).t(T(0, H + 2.05, 0)))
    A += muro_(quadro('porta_a', -1.25, 0, .09, 1.02) + quadro('fin_a', 1.75, 1.05, .09, .98), D, k) + muro_(quadro('fin_a', -.3, 1.25, .09, .98), W, k, -1) + muro_(quadro('finestrella', 1.75, 3.55, .09, .72), D, k)
    W2, D2, H2 = 3.5, 3.0, 3.95; B = scarpa('lava', W2, D2, H2, k, l, facce='ZXz') + tetto_(W2 - k * H2, D2 - k * H2, H2, l) + cantoni(W2, D2, H2, k, l, lati=(1,)) + comignolo(1.9, H2 + .1, -1.4, l) + muro_(quadro('arcata', -.55, 0, .09, .74) + quadro('finestrella', 1.95, .75, .09, .95), D2, k)
    R = A.t(T(-2.9, 0, 0)) + B.t(T(4.1, 0, -.5)) + pergola(1.35, 7.5, 2.2, 5.3, 3.15, l) + panca(5.75, 2.42, 2.2, l)
    L = [(1.55, 3.75, 4.5, 3.3, .1, .5), (3.2, 3.85, 5.1, 3.0, .5, .7), (.75, 5.1, 3.55, 2.7, .2, .25), (1.35, 2.5, 5.35, 1.9, -.2, .1), (4.9, 3.7, 5.2, 2.1, .2, .8)]; return R + cascata(L[:3] if l else L) + (Pz() if l else vaso(-5.9, 0, 4.25, .30, '#e0443c', l) + vaso(-2.55, 0, 4.2, .26, '#f0b0c4', l) + vaso(7.05, 0, 4.6, .28, '#e0443c', l))
def scala_(n, z0, z1, x0, x1, H, l): # a white stair along the wall, tiles on its risers, black stone under it
    R = Pz(); dz = (z0 - z1) / n
    for i in range(n):
        y, z = (i + 1) * H / n, z0 - i * dz; w = x1 - x0; xm = (x0 + x1) / 2; R += pelle([[(x0 - .06, y, z + .05), (x1, y, z + .05)], [(x0 - .06, y, z - dz), (x1, y, z - dz)]], 'bianco', CAL) + pelle([[(x0, y - H / n, z), (x1, y - H / n, z)], [(x0, y - .07, z), (x1, y - .07, z)]], 'maiolica', (1, 1, 1), uv=[(.01, .31), (1.19, .31), (.01, .59), (1.19, .59)])
        R += pelle([[(x0 - .06, y - .13, z - dz), (x0 - .06, y - .13, z + .05)], [(x0 - .06, y, z - dz), (x0 - .06, y, z + .05)]], 'bianco', CAL) + (Pz() if l else pelle([[(x0 - .06, y - .13, z + .05), (x1, y - .13, z + .05)], [(x0 - .06, y, z + .05), (x1, y, z + .05)]], 'bianco', CAL)); u = (i * dz) % 2.2; yy = y - .1
        for a, b in ((-2.6, min(0., yy)), (0., min(2.7, yy)), (2.7, yy)):
            if b - a > .02: R += pelle([[(x0, a, z - dz), (x0, a, z)], [(x0, b, z - dz), (x0, b, z)]], 'lava', (1, 1, 1), uv=[(.01 + u, .01), (.01 + u + dz, .01), (.01 + u, .01 + b - a), (.01 + u + dz, .01 + b - a)])
    return R
def casa_nb(l=False): # two floors: an arch with its lamp, a white stair along the side up to the terrace, the upper room in lime with its dome
    W, D, H, k = 4.9, 4.0, 4.7, .045; R = scarpa('lava', W, D, H, k, l) + tetto_(W - k * H, D - k * H, H, l) + cantoni(W, D, H, k, l, lati=(1,)) + muro_(quadro('arcata', -1.95, 0, .09, 1.0) + quadro('porta_b', 1.75, 0, .09, 1.02), D, k) + muro_(quadro('finestrella', 3.85, 1.2, .09, .9), D, k)
    W2, D2, H2 = 3.1, 2.9, 3.75; U = scarpa('calce_n', W2, D2, H2, .03, l, y0=0) + tegole(W2 + .32, D2 + .32, H2 + .02, 1.55, l) + comignolo(1.5, H2 + .9, -.9, l) + muro_(quadro('fin_b', .55, .75, .09, .95) + quadro('finestrella', -1.75, .8, .09, .85), D2, .03) + muro_(quadro('porta_b', .2, .0, .09, .80), W2, .03, -1)
    R += U.t(T(1.45, H + .1, -.9)) + scala_(12 if not l else 6, 4.3, -2.3, -W - 1.35, -W + .25, H, l); z = D - k * H + .05; n = 2 # a rail of iron along the terrace
    R += lieve(Pz(q for i in range(n) for q in pelle([[(-W + .25 + 2.0 * (i + a), y, z) for a in (0, 1)] for y in (H + .55, H + 1.58)], 'ringhiera_n', (1, 1, 1), uv=[(.01, .01), (1.99, .01), (.01, 1.05), (1.99, 1.05)])))
    L = [(4.75, 3.9, 4.15, 3.1, .35, .1), (4.4, 1.9, 4.35, 2.3, .2, .0), (3.9, 5.15, 3.9, 2.5, .0, .5), (5.05, 2.9, 3.0, 2.6, 1.3, .1)]; return R + cascata(L[:2] if l else L) + (Pz() if l else Pz(q for x, y, z, r, c in ((-W - .95, H * 3 / 12, 3.0, .22, '#e0443c'), (-W - .95, H * 7 / 12, .8, .22, '#f0b0c4'), (-W - .95, H * 11 / 12, -1.4, .22, '#e0443c'), (-.05, 0, 4.5, .32, '#e0558a'), (-3.2, H + .1, 1.9, .34, '#e0443c')) for q in vaso(x, y, z, r, c, l)))
ROSA = np.clip(h('#e09a78') / np.maximum(CAL, 1e-3), 0, 1)
def casa_nc(l=False): # the rose one: plaster the colour of a shell on a foot of black stone, a vault for a roof, an eye in its front
    W, D, H, k = 4.0, 4.4, 4.3, .035; R = scarpa('calce_n', W, D, H, k, l, ROSA, y0=.9) + scarpa('lava', W + .12, D + .12, .9, k, l) + anello([(-.02, 0), (.0, .06), (-.14, .14)] if not l else [(0, 0), (-.16, .12)], giro_q(W + .12 - .03, D + .12 - .03, .05, 2), .88, c=CAL); w, d = W - k * H, D - k * H; n, m = (6, 1) if l else (14, 3); hh = 2.45; f = lambda a, o: ((w + o) * math.cos(a), H + .30 + (hh + o) * math.sin(a))
    A = np.linspace(0, PI, n + 1); R += anello(BOR_L if l else BOR, giro_q(w, d, .30, 2 if l else 3), H - .25, c=CAL) + pelle([[(*f(a, -.18), d - .25 - 2 * (d - .25) * j / m) for a in A] for j in range(m + 1)][::-1], 'bianco', h('#eeb89c')) # the vault
    R += pelle([[(*f(a, .10), d + .02) for a in A], [(*f(a, -.24), d + .02) for a in A]], 'bianco', CAL) + pelle([[(*f(a, .10), d + .02) for a in A], [(*f(a, .10), d - .5) for a in A]][::-1], 'bianco', CAL) + pelle([[(x, H + .2, d - .10) for x, y in [f(a, -.2) for a in A]][::-1], [(x, y, d - .10) for x, y in [f(a, -.2) for a in A]][::-1]], 'calce_n', ROSA, uv=[((x + w) % 2.9, v) for v in (0.01, 1.6) for x, y in [f(a, -.2) for a in A][::-1]])
    R += lieve(quadro('tondo_n', 0, H + .62, d - .02, .50)) + muro_(quadro('porta_b', -1.75, 0, .22, 1.02) + quadro('fin_b', 1.55, 1.15, .09, 1.0), D, k) + muro_(quadro('fin_b', 1.5, 1.2, .09, .98) + quadro('finestrella', -1.7, 1.25, .09, .95), W, k, -1) + cantoni(W, D, H, k, l)
    L = [(3.7, 3.3, 4.75, 2.7, .25, .1), (3.95, 1.6, 4.85, 1.9, .3, 0), (2.85, 4.5, 4.55, 2.2, .0, .3)]; return R + cascata(L[:2] if l else L) + (Pz() if l else vaso(-3.45, 0, 4.95, .32, '#e0443c', l) + vaso(.05, 0, 4.95, .28, '#f0b0c4', l))
def torre_n(l=False): # the tower of the clock: black stone below, a white room open to the winds with its lamp, a dome in painted tiles, the cockatiel of gold that turns
    W, H, k = 3.1, 13.0, .045; w = W - k * H; R = scarpa('lava', W, W, H, k, l) + cantoni(W, W, H, k, l) + tetto_(w, w, H, l) + muro_(quadro('porta_a', 0, 0, .09, 1.05) + quadro('finestrella', 0, 5.0, .09, .95) + quadro('orologio_n', 0, 8.7, .12, 1.12), W, k) + muro_(quadro('orologio_n', 0, 8.7, .12, 1.12) + quadro('finestrella', 0, 4.2, .09, .95), W, k, -1) + muro_(quadro('orologio_n', 0, 8.7, .12, 1.12), W, k, 1)
    b, y, a = w - .32, H + .1, 4.3
    for f in range(4): # the white room: an arch on every side
        n = 4 if l else 9; r = 1.02; ya = y + 2.3; M = RY(f * PI / 2); A = [(r * math.cos(t), ya + r * math.sin(t)) for t in np.linspace(0, PI, n)]; q = pelle([[(x, yy, b) for x, yy in A][::-1], [(x, y + a, b) for x, yy in A][::-1]], 'bianco', CAL)
        for s in (-1, 1): q += pelle([[(min(s * r, s * b), yy, b), (max(s * r, s * b), yy, b)] for yy in (y, ya, y + a)], 'bianco', CAL) + pelle([[(s * r, yy, b - (0 if s < 0 else .55)), (s * r, yy, b - (.55 if s < 0 else 0))] for yy in (y, ya)], 'bianco', CAL * .9)
        q += pelle([[(x, yy, b - .55) for x, yy in A][::-1], [(x, yy, b) for x, yy in A][::-1]], 'bianco', CAL * .9); R += q.t(M)
    R += sfera(.55, 6 if l else 12, 4 if l else 8, 'globo', LU).t(T(0, y + 2.2, 0)) + anello(BOR_L if l else BOR, giro_q(b + .05, b + .05, .25, 2 if l else 3), y + a - .1); yd = y + a + .35; n, m = (8, 3) if l else (16, 6); rr = b + .02
    R += tornio([(rr + .08, yd - .1), (rr + .08, yd + .35), (rr - .02, yd + .42)], n, 'bianco', CAL); yd += .40
    R += maiolica_(rr, 2.75, l).t(T(0, yd, 0))
    return R + tornio([(.42, 0), (.34, .14), (.20, .34), (.16, .8), (.0, .86)], 5 if l else 10, 'bianco', CAL).t(T(0, yd + 2.68, 0)) + banderuola(l).t(S(.62)).t(T(0, yd + 4.0, 0)) + cascata([(2.2, 2.4, 3.3, 3.0, .2, .05), (2.75, 4.4, 2.95, 2.3, .6, .05)])
def stelle(E, HW, al, quali, righe): # stars of gold on the painted belly of an arch: E(t, 0) its curve, so many rows from one foot to the other
    R = Pz()
    for i in quali:
        for j in range(4):
            t = PI * (i + .5) / righe; z = -2.95 + 1.72 * j + (.86 if i % 2 else 0) - .1; r = (.46, .30, .38)[(i + 2 * j) % 3]; C = V3(*E(t, 0), z); a = vN_(V3(HW * math.sin(t), al * math.cos(t), 0)); b = V3(0, 0, 1.); n = np.cross(b, a); n = n * np.sign(-n[1] if abs(n[1]) > .2 else -n[0] * np.sign(C[0])); C = C + n * .035
            V = [C] + [C + (a * math.cos(k * PI / 4) + b * math.sin(k * PI / 4)) * (r if k % 2 == 0 else r * .30) for k in range(8)]; F = np.array([[0, 1 + (2 * k - 1) % 8, 1 + 2 * k, 1 + (2 * k + 1) % 8] for k in range(4)]); V = np.array(V); e = np.cross(V[F[0, 1]] - V[0], V[F[0, 2]] - V[0]); F = F if e @ n > 0 else F[:, ::-1]; R += Pz([Patch(V, F, np.zeros((9, 2)), 'globo', V3(.79, .49, .144) * (.92 if (i + j) % 2 else 1.08), np.zeros((9, 2)))])
    return R
def porta_paese(l=False): # the gate of the village, astride the road: two towers with their domes, an arch of 32 m in stones black and white by turns, a white gallery open on the sky, the cockatiel in painted tiles over it all. y = 0 is the road
    HW, PI_, Z = 16.0, 23.0, 3.7; ym, al = 4.7, 6.9; arco = lambda x, o=0.: ym + (al + o) * math.sqrt(max(0, 1 - (x / (HW + o)) ** 2)) if abs(x) < HW + o else ym; Y1 = 14.2; R = Pz(); HT = 13.6
    for s in (-1, 1): # the towers
        w = (PI_ - HW) / 2; x = s * (HW + w); R += (scarpa('lava', w, Z + .5, HT, .0, l, facce='Z' + ('x' if s > 0 else 'X') + ('X' if s > 0 else 'x'), y0=-4.2) + tetto_(w + .12, Z + .62, HT, l) + tornio([(2.95, HT + .1), (2.95, HT + .75), (2.80, HT + .85)], 8 if l else 16, 'bianco', CAL) + maiolica_(2.78, 2.35, l).t(T(0, HT + .8, 0)) + (Pz() if l else tornio([(.34, 0), (.24, .16), (.13, .42), (.0, .6)], 8, 'bianco', CAL).t(T(0, HT + 3.1, 0))) + lieve(quadro('fin_a', 0, 7.6, Z + .6, 1.25) + quadro('porta_a', .0, .0, Z + .6, 1.22)) + cantoni(w, Z + .5, HT, 0, l)).t(T(x, 0, 0))
        R += anello([(-.05, 0), (.22, .08), (.26, .34), (.06, .48)] if not l else [(0, 0), (.26, .20), (.0, .46)], giro_q(w, Z + .5, .1, 2), 5.9).t(T(x, 0, 0)) # a white band where the arch begins
        if not l: xx = s * (HW + .55); R += tubo([(xx, 6.9, Z + .5), (xx, 7.25, Z + 1.0), (xx, 7.1, Z + 1.35)], .05, 5, 'bianco', FER_) + tornio([(.20, 0), (.33, .10), (.36, .78), (.20, .98)], 6, 'globo', LU).t(T(xx, 5.95, Z + 1.35)) + tornio([(.46, .76), (.22, 1.04), (.05, 1.16)], 6, 'bianco', FER_).t(T(xx, 5.95, Z + 1.35))
    n = 15 if l else 33; T_ = np.linspace(0, PI, n + 1); E = lambda t, o: (-(HW + o) * math.cos(t), ym + (al + o) * math.sin(t))
    for i in range(n): # the stones of the arch
        t0, t1 = T_[i], T_[i + 1]; c, z = (CAL, Z + .46) if i % 2 == 0 else (h('#85757a'), Z + .38); a, b, d, e = E(t0, 0), E(t1, 0), E(t0, 1.45), E(t1, 1.45); R += pelle([[(*a, z), (*b, z)], [(*d, z), (*e, z)]], 'bianco', c) + pelle([[(*a, Z - .2), (*b, Z - .2)], [(*a, z), (*b, z)]], 'bianco', c * .92) + pelle([[(*d, z), (*e, z)], [(*d, Z), (*e, Z)]], 'bianco', c)
        if not l and i % 2 == 0: R += pelle([[(*a, z - .1), (*d, z - .1)], [(*a, z), (*d, z)]][::-1], 'bianco', c * .9) + pelle([[(*b, z), (*e, z)], [(*b, z - .1), (*e, z - .1)]][::-1], 'bianco', c * .9)
    m = 12 if l else 28; TT = np.linspace(0, PI, m + 1); ZZ = (-Z, Z - .15) if l else (-Z, -1.3, 1.3, Z - .15); vo = pelle([[(*E(t, 0), z) for t in TT] for z in ZZ], 'globo', V3(.052, .085, .229)); vo[0].c = np.asarray(vo[0].c) * np.concatenate([(.66 + .62 * np.abs(np.cos(TT)) ** 2) * (1.18 if abs(z) > 2 else .86) for z in ZZ])[:, None]; R += vo # the belly of the arch: a painted sky, which shines a little by itself (the light that comes up from the road)
    R += Pz() if l else stelle(E, HW, al, range(21), 21)
    w_, h_ = MISURE['lava']; cw, ch = (w_, h_) if l else (w_ / 2, h_ / 2) # the wall over it
    for i in range(round(2 * HW / cw)):
        x0, x1 = -HW + i * cw, -HW + (i + 1) * cw; f0, f1 = arco(x0, 1.2), arco(x1, 1.2)
        for j in range(math.ceil(Y1 / ch)):
            y0, y1 = j * ch, min(Y1, (j + 1) * ch)
            if y1 <= min(f0, f1): continue
            u, v = (i * cw) % w_, (j * ch) % h_; q = [(x0, max(y0, min(y1, f0))), (x1, max(y0, min(y1, f1))), (x0, y1), (x1, y1)]; R += pelle([[(a, b, Z) for a, b in q[:2]], [(a, b, Z) for a, b in q[2:]]], 'lava', (1, 1, 1), uv=[(.01 + (u + a - x0) * .992, .01 + (v + b - y0) * .992) for a, b in q])
    R += lieve(Pz(q for i in range(13) for q in pelle([[(-HW + .4 + (2 * HW - .8) * (i + a) / 13, y, Z + .05) for a in (0, 1)] for y in (Y1 - 1.15, Y1 - .05)], 'maiolica', (1, 1, 1), uv=[(.01, .01), (1.19, .01), (.01, .59), (1.19, .59)]))) # a band of painted tiles
    pr = [(-.1, -.1), (.30, .0), (.52, .22), (.56, .50), (.30, .62), (-.3, .62)] if not l else [(0, -.1), (.55, .25), (.50, .60), (-.3, .62)]; R += anello(pr, [(HW + .1, Z), (-HW - .1, Z)], Y1, chiuso=False) # the moulding under the gallery
    g7, yg, hg = 7, Y1 + .55, 4.3; p = 2 * (HW - 1.2) / g7; r = 1.45; n = 4 if l else 9
    for i in range(g7): # the gallery: seven arches with the sky in them
        xc = -HW + 1.2 + (i + .5) * p; ya = yg + 1.75; A = [(xc + r * math.cos(t), ya + r * math.sin(t)) for t in np.linspace(0, PI, n)]; zf, zb = Z - .05, Z - 1.0
        R += pelle([[(x, y, zf) for x, y in A][::-1], [(x, yg + hg, zf) for x, y in A][::-1]], 'bianco', CAL) + pelle([[(x, y, zb) for x, y in A][::-1], [(x, y, zf) for x, y in A][::-1]], 'bianco', CAL2)
        for s in (-1, 1): a, b = sorted((xc + s * r, xc + s * p / 2)); R += pelle([[(a, y, zf), (b, y, zf)] for y in (yg, ya, yg + hg)], 'bianco', CAL) + pelle([[(xc + s * r, y, zf if s > 0 else zb), (xc + s * r, y, zb if s > 0 else zf)] for y in (yg, ya)], 'bianco', CAL2)
        R += lieve(pelle([[(xc + s * r, y, zf - .3) for s in (-1, 1)] for y in (yg, yg + 1.05)], 'ringhiera_n', (1, 1, 1), uv=[(.01, .01), (1.99, .01), (.01, 1.05), (1.99, 1.05)]))
    R += Pz(q for s in (-1, 1) for q in pelle([[(s * (HW - 1.2), y, Z - .05 if s > 0 else Z - 1.), (s * (HW - 1.2), y, Z - 1. if s > 0 else Z - .05)] for y in (yg, yg + hg)], 'bianco', CAL)) + anello(pr, [(HW - 1.0, Z - .1), (-HW + 1.0, Z - .1)], yg + hg, chiuso=False) + piano((-HW + 1., yg + hg + .6, Z), (2 * HW - 2, 0, 0), (0, 0, -1.2), 'bianco', CAL)
    yc = yg + hg + .5; B_ = [(-5.2, 0), (-4.9, .55), (-4.2, .75), (-3.5, .95), (-3.1, 1.6), (-3.0, 2.6), (-2.7, 3.6), (-1.9, 4.4), (-1.0, 4.85), (0, 5.0)]; B_ = B_ + [(-x, y) for x, y in B_[::-1][1:]]; zc = Z - .2 # the crest that holds the cockatiel
    R += pelle([[(x * (1 - .06 * e), yc - .2 + (y * .97 + .2) * e, zc) for x, y in B_] for e in ((0, 1) if l else (0, .3, .65, .9, 1))], 'bianco', CAL) + pelle([[(x, yc + y, zc - .7) for x, y in B_], [(x, yc + y, zc + .10) for x, y in B_]][::-1], 'bianco', CAL) + pelle([[(x * .94, yc + y * .94, zc + .10) for x, y in B_], [(x, yc + y, zc + .10) for x, y in B_]], 'bianco', CAL) + lieve(quadro('tondo_n', 0, yc + .55, zc + .14, 1.18))
    R += tornio([(.5, 0), (.34, .2), (.22, .5), (.20, .9), (.0, .95)], 5 if l else 10, 'bianco', CAL).t(T(0, yc + 4.95, zc - .3)) + sfera(.34, 6 if l else 10, 4 if l else 7, 'bianco', ORO_).t(T(0, yc + 6.1, zc - .3)) + (Pz() if l else Pz(q for s in (-1, 1) for x in (HW - 1.5, 9.6) for q in tornio([(.34, 0), (.26, .15), (.24, .3), (.42, .55), (.36, .9), (.14, 1.15), (.0, 1.3)], 9, 'bianco', CAL).t(T(s * x, yg + hg + .55, Z - .5))))
    L = [(s * x, y, z, w, s * a, g_) for s in (-1, 1) for x, y, z, w, a, g_ in ((14.6, 14.6, Z + .75, 5.2, .1, .15), (15.6, 11.6, Z + .95, 4.4, .0, .05), (12.2, 15.0, Z + .7, 3.8, .2, .2), (17.6, 13.2, Z + 1.0, 4.0, .1, .1), (15.2, 9.3, Z + .95, 3.0, -.1, .05))]; return R + cascata([q for i, q in enumerate(L) if not l or i % 5 < 3])
def rudere(l=False): # half of the old gate, that the flow has broken: one tower, and the arch that hangs in the air with what is left of its painted sky. The other half is the same in a mirror, sunk and bent in its own way
    HW, PI_, Z = 16.0, 23.0, 3.7; ym, al, HT, tf = 4.7, 6.9, 13.6, 1.21; w = (PI_ - HW) / 2; x = -(HW + w); E = lambda t, o: (-(HW + o) * math.cos(t), ym + (al + o) * math.sin(t)); arco = lambda x, o=0.: ym + (al + o) * math.sqrt(max(0, 1 - (x / (HW + o)) ** 2)) if abs(x) < HW + o else ym; xe, ye = E(tf, 0)
    R = (scarpa('lava', w, Z + .5, HT, .0, l, facce='ZXx', y0=-4.2) + tetto_(w + .12, Z + .62, HT, l) + tornio([(2.95, HT + .1), (2.95, HT + .75), (2.80, HT + .85)], 8 if l else 16, 'bianco', CAL) + maiolica_(2.78, 2.35, l).t(T(0, HT + .8, 0)) + lieve(quadro('fin_a', 0, 7.6, Z + .6, 1.25) + quadro('porta_a', .0, .0, Z + .6, 1.22)) + cantoni(w, Z + .5, HT, 0, l)).t(T(x, 0, 0))
    R += anello([(-.05, 0), (.22, .08), (.26, .34), (.06, .48)] if not l else [(0, 0), (.26, .20), (.0, .46)], giro_q(w, Z + .5, .1, 2), 5.9).t(T(x, 0, 0)); n = 6 if l else 13; T_ = np.linspace(0, tf, n + 1)
    for i in range(n): t0, t1 = T_[i], T_[i + 1]; c, z = (CAL, Z + .46) if i % 2 == 0 else (h('#85757a'), Z + .38); a, b, d, e = E(t0, 0), E(t1, 0), E(t0, 1.45), E(t1, 1.45); R += pelle([[(*a, z), (*b, z)], [(*d, z), (*e, z)]], 'bianco', c) + pelle([[(*a, Z - .2), (*b, Z - .2)], [(*a, z), (*b, z)]], 'bianco', c * .92) + pelle([[(*d, z), (*e, z)], [(*d, Z), (*e, Z)]], 'bianco', c) + (pelle([[(*b, z), (*b, Z - .3)], [(*e, z), (*e, Z - .3)]], 'bianco', c * .8) if i == n - 1 else Pz())
    m = 5 if l else 12; TT = np.linspace(0, tf, m + 1); ZZ = (-Z, Z - .15) if l else (-Z, -1.3, 1.3, Z - .15); vo = pelle([[(*E(t, 0), z) for t in TT] for z in ZZ], 'globo', V3(.052, .085, .229) * .9); vo[0].c = np.asarray(vo[0].c) * np.concatenate([(.66 + .62 * np.abs(np.cos(TT)) ** 2) * (1.18 if abs(z) > 2 else .86) for z in ZZ])[:, None]; R += vo + (Pz() if l else stelle(E, HW, al, range(8), 21))
    w_, h_ = MISURE['lava']; cw, ch = 1.6, 1.4; top = [14.2, 14.2, 13.3, 14.0, 13.3, 12.9, 12.9]; yp = HT # what is left of the wall over it: stones that end in steps
    for i, y1_ in enumerate(top):
        x0, x1 = -HW + i * cw, min(xe, -HW + (i + 1) * cw); f0, f1 = arco(x0, 1.2), arco(x1, 1.2); dk = LAV[i % 6] * 1.05
        for j in range(math.ceil(y1_ / ch)):
            y0, y1 = j * ch, min(y1_, (j + 1) * ch)
            if y1 <= min(f0, f1): continue
            u, v = (i * cw) % w_, (j * ch) % h_; q = [(x0, max(y0, min(y1, f0))), (x1, max(y0, min(y1, f1))), (x0, y1), (x1, y1)]; R += pelle([[(a, b, Z) for a, b in q[:2]], [(a, b, Z) for a, b in q[2:]]], 'lava', (1, 1, 1), uv=[(.01 + (u + a - x0) * .992, .01 + (v + b - y0) * .992) for a, b in q])
        R += pelle([[(x0, y1_, Z), (x1, y1_, Z)], [(x0, y1_, -Z), (x1, y1_, -Z)]], 'bianco', dk) + (pelle([[(x0, min(yp, y1_), Z if y1_ < yp else -Z), (x0, min(yp, y1_), -Z if y1_ < yp else Z)], [(x0, max(yp, y1_), Z if y1_ < yp else -Z), (x0, max(yp, y1_), -Z if y1_ < yp else Z)]], 'bianco', dk * .9) if abs(y1_ - yp) > .05 else Pz()); yp = y1_
    a_ = np.array([(xe, ye), E(tf, 1.45), (xe, 12.9)]); k = 1 if l else 3 # the broken end
    for (p0, p1) in zip(a_[:-1], a_[1:]): R += Pz(q for i in range(k) for z0, z1 in ((Z - 2 * Z * i / k, Z - 2 * Z * (i + 1) / k),) for q in pelle([[(*p0, z0), (*p0, z1)], [(*p1, z0), (*p1, z1)]], 'secco_n', (1, 1, 1), uv=[(.02, .02), (3.16, .02), (.02, 1.58), (3.16, 1.58)]))
    L = [(-14.9, 14.5, Z + .75, 5.0, .1, .15), (-12.3, 14.7, Z + .7, 4.0, -.2, .2), (-15.9, 11.5, Z + .95, 4.3, .0, .05), (-9.3, 13.9, Z + .65, 3.5, .15, .15), (-17.9, 13.4, Z + 1.0, 3.6, .1, .1), (-6.3, 12.6, Z + .6, 3.2, -.1, .1), (-5.4, 10.9, Z + .2, 2.5, .2, .05)]; return R + cascata([q for i, q in enumerate(L) if not l or i % 5 < 3])
def muretto_n(l=False): # 8 m of wall along the road: dry stones, a white top, two pots
    R = Pz(); n = 5 if not l else 2; d = 8.06 / n
    for s in (1, -1): R += Pz(q for i in range(n) for q in pelle([[(-4.03 + d * (i + a), y, s * (.30 - .03 * (y + .5))) for a in ((0, 1) if s > 0 else (1, 0))] for y in (-.52, 1.06)], 'secco_n', (1, 1, 1), uv=[(.01 + 1.6 * (i % 2), .01), (1.59 + 1.6 * (i % 2), .01), (.01 + 1.6 * (i % 2), 1.60), (1.59 + 1.6 * (i % 2), 1.60)]))
    return R + pelle([[(x, 1.02 + q, z) for x in np.linspace(-4.03, 4.03, 2)] for z, q in ((.33, -.02), (.34, .10), (.22, .17), (-.22, .17), (-.34, .10), (-.33, -.02))], 'bianco', CAL) + (Pz() if l else vaso(-1.7, 1.18, 0, .24, '#e0443c', l) + vaso(2.5, 1.18, 0, .21, '#f0b0c4', l))
def soglia(l=False): # a strip of pale stones across the road, where the paving of the village begins and where it ends
    g = g0(91); return Pz(q for r in (0, 1) for i in range(20 if not l else 10) for w in (29.9 / (20 if not l else 10),) for q in cubo(w - .05, .12, .78, 'bianco', CAL2 * (.90 + .14 * g.random()) * .86, 'YZ').t(T(-14.95 + (i + .5) * w + (w * .5 if False else 0), -.07, -.40 + r * .82)))
def pala_(M, a, b, t, c, l): # one pad: an egg pressed flat, paler along its edge
    q = sfera(1., 8, 2 if l else 4, 'bianco').t(RX(PI / 2))
    for p in q: r, y = np.hypot(p.v[:, 0], p.v[:, 1]), p.v[:, 1]; p.c = np.repeat(np.asarray(c, float)[None], len(p.v), 0) * (.78 + .36 * r ** 2)[:, None] * np.stack([1 + .10 * r ** 3, 1 + .05 * r ** 3, 1 - .12 * r ** 3], 1); p.v = p.v * np.stack([b * (.84 + .11 * (y + 1)), np.full(len(y), a), np.full(len(y), t)], 1)
    return q.t(M @ T(0, a * .94, 0))
def fico(seme, n, l, a0=.80, alto=2): # a prickly pear: flat pads one on the other, its fruits along the edges; alto: how many times it grows
    g = g0(seme); R = Pz(); cs = [h(x) for x in ('#7f9a5c', '#6c8a52', '#8fa866', '#5f7c4c')]; fr = [h(x) for x in ('#d8352a', '#ee6a2a', '#c8285a', '#f09a30')]; gi = h('#f2c83a')
    def cresce(M, liv, a):
        b = a * (.66 + .10 * g.random()); leg = max(0, .55 - .55 * liv) if alto > 2 else 0; c = cs[g.integers(4)] * (.92 + .16 * g.random()) * (1 if liv else .82); R.extend(pala_(M, a, b, (.17 if alto > 2 else .13, .11, .09, .085)[min(3, liv)] * a / .8, c * (1 - leg) + h('#6e5c48') * leg, l))
        if liv < alto:
            m = (2 if g.random() < .6 else 3) if liv < alto - 1 or g.random() < .75 else 1; w = np.linspace(-.78, .78, m) if m > 1 else np.array([.3 * g.normal()])
            for i in range(m): t = w[i] + .26 * g.normal(); cresce(M @ T(b * math.sin(t) * .90, a * .94 + a * math.cos(t) * .92, 0) @ RZ(-t * .72) @ RY(.85 * (g.random() - .5) + (.28 if i % 2 else -.28)) @ RX(.20 * g.normal()), liv + 1, a * (.82 + .12 * g.random()))
        if liv >= alto - 1:
            for i in range(3 if liv == alto else 1):
                t = (-.85 + .85 * i if liv == alto else 1.1 * (1 if g.random() < .5 else -1)) + .20 * g.normal(); c = fr[g.integers(4)] * (.9 + .2 * g.random()); f = g.random() < .16
                if l and i != 1 and liv == alto: continue
                F = sfera(.20, 4, 2, 'bianco', c, 1.35) if l else tornio([(.06, -.10), (.15, .06), (.12, .22), (.0, .25)], 5, 'bianco', c, 60) + (tornio([(.06, .22), (.16, .36), (.0, .30)], 5, 'bianco', gi, 30) if f else Pz())
                R.extend(F.t(M @ T(b * math.sin(t) * 1.03, a * .94 + a * math.cos(t) * 1.03, 0) @ RZ(-t) @ S(a / .62, a / .62, a / .62)))
    for i in range(n): a = i * 2.4 + g.random(); r = .55 * math.sqrt(i) * a0 / .8; cresce(T(r * math.cos(a), -.25, r * math.sin(a)) @ RY(.9 * (g.random() - .5)) @ RZ(.30 * g.normal() * (1 if alto < 3 else .35)), 0, a0 * (1 + .2 * g.random()))
    return R
fico_a = lambda l=False: fico(401, 3, l); fico_b = lambda l=False: fico(417, 2, l); fico_c = lambda l=False: fico(431, 2, l, 1.08, 3) # (c: the giant, 7 m)
def muro_t(l=False): # 8 m of the wall of a terrace: dry black stones, leaning back, big ones along its top
    g = g0(95); R = Pz(); n = 3 if l else 5; d = 8.06 / n; Y = (-.55, .98, 2.5)
    for j in (0, 1): R += Pz(q for i in range(n) for q in pelle([[(-4.03 + d * (i + a), y, .44 - .085 * (y + .55)) for a in (0, 1)] for y in Y[j:j + 2]], 'secco_n', (1, 1, 1), uv=[(.01 + (1.6 * (i % 2) if not l else 0), .01), (.01 + (1.6 * (i % 2) if not l else 0) + min(d, 3.16), .01), (.01 + (1.6 * (i % 2) if not l else 0), 1.58), (.01 + (1.6 * (i % 2) if not l else 0) + min(d, 3.16), 1.58)]))
    R += pelle([[(x, 2.46, .22) for x in (-4.03, 4.03)], [(x, 2.50, -.9) for x in (-4.03, 4.03)]], 'bianco', h('#4a3f3c')); x = -4.03
    if l: return R + pelle([[(s, y, z) for s in (-4.03, 4.03)] for y, z in ((2.42, .26), (2.74, .20), (2.72, -.25))], 'bianco', h('#55494a'))
    while x < 3.8: w = .42 + .42 * g.random(); w = min(w, 4.03 - x); R += sfera(1, 7, 4, 'bianco', h(('#4c4248', '#5a4c4a', '#6b564c', '#433c42')[g.integers(4)]) * (.9 + .2 * g.random())).t(T(x + w / 2, 2.50 + .03 * g.normal(), .05 + .05 * g.normal()) @ RY(.4 * g.normal()) @ S(w * .58, .20 + .09 * g.random(), .33)); x += w
    return R
# ---- the broom of the volcano: little trees with a cloud of gold on top, that lean over the road (front +z)
def fontane(g, c, r, n, l, giu=-.35): # n sprays that burst from the heart of a cloud: two in five stand on it like a fringe (the outline), the others lie on it and look outwards; lit as one round thing
    R = Pz(); c = V3(*c)
    for i in range(n):
        y = giu + (1 - giu) * ((i + .5) / n) ** .85; a = i * 2.39996 + .5 * g.random(); q = math.sqrt(max(0, 1 - y * y)); d = V3(q * math.cos(a), y, q * math.sin(a)); w = r * (1.30 + .30 * g.random()); t = .5 + .5 * d[1]; ca = V3(.58, .60, .44) * (1 - t) + V3(1.0, .98, .92) * t; no = vN_(d + V3(0, .35, .25)); e = V3(g.normal(), g.normal(), g.normal())
        if i % 5 < 2: nn = np.cross(d, V3(e[0], e[1] * .4, e[2])); nn = vN_(nn); nn = nn if nn[2] > 0 else -nn; R += lieve(carta(c + d * (w * .46), nn, d, w * 1.13, w, 'spruzzo', 2.6, 2.3, ca, nor=no))
        else: R += lieve(carta(c + d * (r * .74), vN_(d + e * .24), vN_(V3(0, 1, 0) - d * d[1] + e * .45), w * 1.13, w, 'spruzzo', 2.6, 2.3, ca, nor=no))
    return R
def alberello(seme, P, tronco, l, n): # P: the clouds (x, y, z, radius); tronco: where it forks
    g = g0(seme); R = Pz(); T_ = V3(*tronco); leg = h('#6b5646'); R += tubo([(0, -.9, 0), (.06, .4, .03), tuple(T_ * .55 + V3(.10, 0, -.05)), tuple(T_)], [.24, .17, .13, .11], 3 if l else 6, 'bianco', leg, False)
    for i, (x, y, z, r) in enumerate(P):
        c = V3(x, y, z); m = (T_ + c) / 2 + V3(.10 * math.sin(i * 2.), -.18, .10 * math.cos(i * 3.)); R += tubo([tuple(T_ - V3(0, .12, 0)), tuple(c - V3(0, .1, 0))] if l else [tuple(T_ - V3(0, .12, 0)), tuple(m), tuple(c - V3(0, .1, 0))], [.095, .05] if l else [.085, .065, .035], 3 if l else 4, 'bianco', leg, False)
        q = sfera(1, 5 if l else 7, 3 if l else 4, 'bianco', h('#b8983e') if l else h('#6a5a24')); R += q.t(T(x, y - .04 * r, z) @ S(r * .64, r * .50, r * .64) if not l else T(x, y - .02 * r, z) @ S(r * .56, r * .42, r * .56)); R += fontane(g, (x, y - .12 * r, z), r, 9 if l else n, l)
    return R
gin_a = lambda l=False: alberello(501, [(-1.15, 3.75, .25, 1.15), (1.20, 4.05, -.10, 1.20), (.05, 4.95, .35, 1.30), (.35, 3.55, 1.45, 1.05), (-.35, 4.20, -1.15, 1.05)], (.10, 2.05, .10), l, 22)
gin_b = lambda l=False: alberello(517, [(-1.05, 2.75, .30, 1.05), (.95, 3.10, .35, 1.15), (-.10, 3.65, -.35, 1.15), (.10, 2.55, 1.35, .90)], (-.12, 1.40, .05), l, 22)
def gin_c(l=False): g = g0(533); return sfera(1, 5 if l else 7, 3 if l else 4, 'bianco', h('#9a7c2a') if l else h('#6a5a24')).t(T(0, .45, 0) @ S(.95, .62, .85)) + fontane(g, (0, .35, 0), 1.20, 9 if l else 20, l, .05) # a bush
SUOLO_ = lambda: piano((-40, .0, 40), (80, 0, 0), (0, 0, -80), 'terra'); SUOLI = dict(soglia=Pz, rudere=lambda: piano((-40, .8, 40), (80, 0, 0), (0, 0, -80), 'terra'), porta_paese=lambda: piano((-40, -.6, 40), (80, 0, 0), (0, 0, -80), 'terra'))
FORME = dict(casa_na=casa_na, casa_nb=casa_nb, casa_nc=casa_nc, torre_n=torre_n, porta_paese=porta_paese, muretto_n=muretto_n, rudere=rudere, soglia=soglia, fico_a=fico_a, fico_b=fico_b, fico_c=fico_c, muro_t=muro_t, gin_a=gin_a, gin_b=gin_b, gin_c=gin_c)
if __name__ == '__main__':
    lavora({}, TOPPE, D_T, 'spec_case')
    if not SOLO or 'forme' in SOLO:
        X = {}; n_ = os.environ.get('QUALI') # one file per shape, so that several can be made at the same time: forme_<name>.npz
        for n, f in FORME.items():
            if n_ and n not in n_.split(','): continue
            X = {}
            for l in (False, True): pz = f(l); q = senza_terra(forma(pz + SUOLI.get(n, SUOLO_)(), 0, 4.)); c0 = np.concatenate([p.c for p in pz]); A_ = q['P'][q['I']]; q['I'] = q['I'][np.linalg.norm(np.cross(A_[:, 1] - A_[:, 0], A_[:, 2] - A_[:, 0]), axis=1) > 4e-4]; m = (q['K'] == 'bianco') & (np.abs(c0 / CAL - 1).max(1) < .12); q['C'][m] = c0[m] * (.34 + .66 * np.clip(q['C'][m] / np.maximum(c0[m], 1e-6), 0, 1) ** .75); m = q['K'] == 'globo'; q['C'][m] = c0[m]; q['W'] = calore(pz, q); k = n + ('_l' if l else ''); X.update({f'{k}.{a}': b for a, b in q.items()}); dice(k, len(q['I']) + len(q['J']), 'triangles', len(q['P']), 'points', q['P'].min(0).round(2), q['P'].max(0).round(2))
            np.savez(os.path.join(OUT, 'forme_' + n + '.npz'), **X)
