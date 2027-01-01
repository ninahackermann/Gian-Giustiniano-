# The Gran Tour (course 92): the lighthouse on the brow of the cliff, white with red bands, with its lantern of glass, the keeper's cottage, the boats turned over that serve as sheds, the heather and the gorse along the climb.
# Same tools and same method as the village in the snow (giro_case.py): what has many small parts is modelled in full and photographed straight from the front, what stands out is a true solid with its own shade by rays.
#   blender --background --python giro_faro.py -- <folder> [samples] [only=granito,porta_t,forme]        then art/giro_pacco.py
# axes of every shape: y = 0 the top of the rock (the ground for the boats), the front on +z, towards who arrives; x to his right
import os; exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'giro_case.py'), encoding='utf-8').read().replace("__name__ == '__main__'", 'False'), 'giro_case.py', 'exec'))
luce_((1.06, .97, .88), .62); h = visto # the coast in the afternoon: a low golden sun from the right (less golden here than it is, so that what it touches keeps its gold)
BIA, ROS, ROS2, GRA, GRA2, ARD, ORO_, VIN = h('#f3eee4'), h('#c4402f'), h('#8e2b25'), h('#b3a99a'), h('#8b867f'), h('#6f757f'), h('#e2ae42'), h('#5b2622'); LUME = V3(1., .80, .44)

# ================= the pictures =================
def conci_(seme, W, righe, hr, nb, cs, sp, scabro, fuga=.014, irr=0., fondo=None, passo=7, sfalsa=None): # courses of stones, that go on from one picture to the next on every side
    g = g0(seme); R = piano((-.1, -.1, -sp), (W + .2, 0, 0), (0, righe * hr + .2, 0), 'm', fondo if fondo is not None else np.mean(cs, 0) * .55)
    for j in range(righe):
        w = np.array([1 + irr * (g.random() - .5) * 2 for _ in range(nb)]); w = w / w.sum() * W; X = np.concatenate([[0], np.cumsum(w)]) + (sfalsa * (j % 2) if sfalsa is not None else W / nb * g.random())
        for i in range(-2, nb + 1):
            k = i % nb; x0 = X[k] + W * ((i - k) // nb); ww = w[k]; q = g0(seme * 97 + j * 31 + k); c = cs[q.integers(len(cs))] * (.93 + .14 * q.random()); u = np.linspace(-1, 1, passo); f1, f2, f3 = q.random(3) * 6.28; P = []
            if x0 > W + .1 or x0 + ww < -.1: continue
            for b in u: P.append([(x0 + ww / 2 + e * (ww / 2 - fuga) * (1 - irr * .10 * abs(b) ** 4), (j + .5) * hr + b * (hr / 2 - fuga) * (1 - irr * .12 * abs(e) ** 4), -sp + sp * 1.35 * (max(0, 1 - abs(e) ** 7) * max(0, 1 - abs(b) ** 7)) ** .5 + scabro * (math.sin(e * 3.1 + f1) * math.cos(b * 2.7 + f2) + .6 * math.sin(e * 7.3 + b * 5.9 + f3))) for e in u])
            R += pelle(P, 'm', c)
    return R
def intonaco(): return conci_(31, 3.2, 6, .45, 4, [BIA, BIA * .985, BIA * [1., .985, .965]], .022, .0035, .008, .0, BIA * .80, 9, .4), 3.2, 2.7 # blocks of stone under a hundred years of white paint
def granito(): return conci_(33, 3.6, 4, .6, 3, [GRA, h('#bfae9c'), h('#a9a199'), h('#c2aa96')], .075, .012, .016, .30, GRA2 * .5, 9), 3.6, 2.4
def secco(): return conci_(35, 3.2, 6, .27, 7, [h(x) for x in ('#9b968c', '#87847e', '#aaa294', '#938a7c', '#b0aca2')], .11, .012, .014, .75, h('#4a4640') * .6, 7), 3.2, 1.62
def calce(): return conci_(37, 3.0, 6, .40, 5, [BIA * 1., BIA * .97, BIA * [1, .99, .96]], .035, .006, .004, .55, BIA * .86, 7), 3.0, 2.4 # the cottage: field stones under the lime
def ardesia(): # 2.4 x 2.4 m of slates
    g = g0(39); R = piano((-.1, -.1, -.05), (2.6, 0, 0), (0, 2.6, 0), 'm', ARD * .25); cs = [ARD, h('#7f848c'), h('#5f656f'), h('#8a8a8c'), h('#747881')]
    for j in range(-1, 10):
        for i in range(-1, 10): k = i % 8; q = g0(5000 + (j % 10) * 20 + k); a = i * .3 + (.15 if j % 2 else 0); c = cs[q.integers(5)] * (.86 + .28 * q.random()); d = .016 * q.random(); z = .030 + .010 * q.random(); R += pelle([[(a + .005, j * .24 - d, z), (a + .295, j * .24 - d * .6, z)], [(a + .005, j * .24 + .012, z + .004), (a + .295, j * .24 + .012, z + .004)], [(a + .005, j * .24 + .30, .002), (a + .295, j * .24 + .30, .002)]], 'm', c) + (pelle([[(a + .05 + .2 * q.random(), j * .24 + .06, z + .002), (a + .16 + .1 * q.random(), j * .24 + .05, z + .002)], [(a + .06, j * .24 + .15, z), (a + .2, j * .24 + .16, z)]], 'm', h('#a7a27a')) if q.random() < .10 else Pz())
    return R, 2.4, 2.4
def spalla_(x, r, n, y0, hh, c, z=.16): return Pz(q for s in (-1, 1) for i in range(n) for q in cubo(.34 - .09 * (i % 2), hh / n - .012, z * 2, 'm', c * (.94 + .05 * (i % 3)), 'XxYyZ', b=.022).t(T(x + s * (r + (.17 - .045 * (i % 2))), y0 + i * hh / n, 0)))
def vano_(x, r, y0, ya, prof, c): A = np.array([(x + r, y0)] + [(x + r * math.cos(t), ya + r * math.sin(t)) for t in np.linspace(0, PI, 15)] + [(x - r, y0)]); return pelle(np.array([[(a, b, -prof) for a, b in A], [(a, b, 0) for a, b in A]])[:, ::-1], 'm', c * .9) # the inner side of an arched opening
def finestra_t(): # a window of the tower: an arch of granite, a red frame with its small panes
    g = g0(41); W, H_ = 1.9, 3.0; x, r, y0, ya = W / 2, .45, .44, 1.86; R = finestra_dentro(2 * r, ya + r - y0, -.26, g, 'velo').t(T(x, y0, 0)) + vano_(x, r, y0, ya, .28, GRA) + spalla_(x, r, 4, y0, ya - y0, GRA * 1.06) + archivolto(x, r, ya, .30, .17, 'm', GRA * 1.06, 1., True, 7)
    R += infisso(2 * r, ya + r - y0, -.14, 2, (.30, .60), ROS, .058).t(T(x, y0, 0)) + cubo(1.62, .17, .46, 'm', GRA * 1.12, b=.03).t(T(x, y0 - .17, .02)) + Pz(q for s in (-1, 1) for q in cubo(.16, .20, .24, 'm', GRA, b=.02).t(T(x + s * .5, y0 - .37, .0)))
    return R, W, H_
def rosa_(x, y, R_, z, c): # the rose of the winds, in gold
    Q = Pz()
    for k in range(8): a = k * PI / 4; l = R_ if k % 2 == 0 else R_ * .62; d, n = V3(math.sin(a), math.cos(a), 0), V3(math.cos(a), -math.sin(a), 0); w = R_ * .17; C = V3(x, y, z); t = C + d * l; Q += pelle([[C + V3(0, 0, .05), C + d * w * 1.2 + n * w], [t, t]], 'm', c * .70) + pelle([[C + d * w * 1.2 - n * w, C + V3(0, 0, .05)], [t, t]], 'm', c * 1.15)
    return Q
def porta_t(): # the door of the lighthouse: an arch of rusticated granite, two red leaves with portholes of brass, a fan of glass, the rose of the winds over it
    g = g0(43); W, H_ = 3.7, 5.0; x, r, ya = W / 2, 1.0, 2.55; R = vano_(x, r, 0, ya, .34, GRA) + spalla_(x, r, 6, 0, ya, GRA * 1.05, .24) + archivolto(x, r, ya, .46, .26, 'm', GRA * 1.08, 1., True, 9) + lunetta(r, -.26, g, 5).t(T(x, ya, 0)) + cubo(2 * r, .14, .16, 'm', ROS2, b=.02).t(T(x, ya - .07, -.20))
    for s in (-1, 1):
        for i in range(4): a = .02 + i * .245; R += cubo(.236, ya - .10, .07, 'm', ROS * (.90 + .16 * g.random()), 'XxYyZ', b=.012).t(T(x + s * (a + .118), .02, -.24))
        for y in (.40, 1.45): R += cubo(.80, .11, .05, 'm', FER * 1.6, b=.01).t(T(x + s * .56, y, -.18)) + sfera(.06, 8, 5, 'm', FER * 1.6).t(T(x + s * .18, y + .055, -.16))
        R += tornio([(.27, 0), (.27, .07), (.21, .10), (.18, .04)], 20, 'm', ORO_).t(RX(PI / 2)).t(T(x + s * .50, 1.98, -.20)) + disco(.19, 18, 'vetro', LUME).luce(.80).t(RX(PI / 2)).t(T(x + s * .50, 1.98, -.17)) + sfera(.055, 8, 6, 'm', ORO_).t(T(x + s * .10, 1.18, -.13))
    return R + rosa_(x, ya + r + .78, .44, .10, ORO_) + tornio([(.52, 0), (.52, .08), (.46, .11)], 24, 'm', GRA * 1.1).t(RX(PI / 2)).t(T(x, ya + r + .78, 0)) + disco(.47, 24, 'm', h('#33506e')).t(RX(PI / 2)).t(T(x, ya + r + .78, .05)), W, H_
def finestra_c(): # a window of the cottage: a sash painted red, a slab of granite over and under it, pink thrift in the box
    g = g0(45); W, H_ = 2.1, 2.25; x, w, hh, y0 = W / 2, 1.06, 1.30, .56; R = finestra_dentro(w, hh, -.24, g, 'tende').t(T(x, y0, 0)) + buco(x - w / 2 - .17, x + w / 2 + .17, y0 - .02, y0 + hh + .02, x - w / 2, x + w / 2, y0, y0 + hh, 'm', BIA * .97, .05, .28) + infisso(w, hh, -.13, 2, (.5,), ROS, .066).t(T(x, y0, 0)) + Pz(q for s in (.25, .75) for q in cubo(w, .035, .06, 'm', ROS, 'YyZ').t(T(x, y0 + hh * s, -.11)))
    R += cubo(w + .62, .27, .22, 'm', GRA * 1.08, b=.03).t(T(x, y0 + hh + .02, .02)) + cubo(w + .46, .13, .36, 'm', GRA * 1.12, b=.025).t(T(x, y0 - .14, .07)) + cubo(w + .26, .26, .26, 'm', h('#8a5a3c'), b=.02).t(T(x, y0 - .42, .16)) + fiori(x, y0 - .18, w + .18, .17, g, ['#e58aa8', '#f0b0c4', '#d8607f']); return R, W, H_
def porta_c(): # the door of the cottage, cut in two as in the stables
    g = g0(47); W, H_ = 2.0, 2.9; x, w, hh = W / 2, 1.04, 2.14; R = buco(x - w / 2 - .16, x + w / 2 + .16, 0, hh + .05, x - w / 2, x + w / 2, 0, hh, 'm', BIA * .97, .05, .26) + cubo(w + .66, .30, .24, 'm', GRA * 1.08, b=.03).t(T(x, hh + .05, .02)) + piano((x - w / 2, 0, -.20), (w, 0, 0), (0, hh, 0), 'm', ROS2 * .3)
    for i in range(5):
        for y, a in ((.03, 1.0), (1.07, 1.05)): R += cubo(w / 5 - .012, a - .03, .06, 'm', ROS * (.88 + .18 * g.random()), 'XxYyZ', b=.010).t(T(x - w / 2 + (i + .5) * w / 5, y, -.14))
    R += cubo(w - .06, .09, .05, 'm', ROS2, b=.01).t(T(x, 1.02, -.09)) + cubo(.44, .44, .05, 'm', ROS2, b=.012).t(T(x, 1.42, -.10)) + piano((x - .16, 1.48, -.045), (.32, 0, 0), (0, .32, 0), 'vetro', LUME).luce(.62) + cubo(.02, .32, .03, 'm', ROS2).t(T(x, 1.48, -.04)) + cubo(.32, .02, .03, 'm', ROS2).t(T(x, 1.63, -.04)) + sfera(.05, 8, 6, 'm', ORO_).t(T(x + .40, 1.16, -.07)); return R, W, H_
def ringhiera_t(): # the rail of the gallery: rings between two bars, thin balusters
    R = cubo(2.3, .085, .09, 'm', ROS, 'XxYyZz', b=.014).t(T(1.1, 1.36, 0)) + cubo(2.3, .06, .07, 'm', ROS, b=.01).t(T(1.1, 1.00, 0)) + cubo(2.3, .07, .08, 'm', ROS, b=.01).t(T(1.1, .07, 0))
    for i in range(-1, 11): x = (i + .5) * .22; R += tubo([(x, .10, 0), (x, 1.02, 0)], .024, 6, 'm', ROS, False) + sfera(.045, 8, 6, 'm', ORO_).t(T(x, .56, 0)) + tubo([(x + .125 * math.sin(a), 1.195 + .125 * math.cos(a), 0) for a in np.linspace(0, 2 * PI, 15)], .020, 5, 'm', ROS, False)
    return R, 2.2, 1.5
def vetrata(): # one pane of the lantern: bars that cross aslant, rings of brass
    W, H_ = 1.52, 4.8; R = Pz(q for x in (.035, W - .035) for q in cubo(.09, H_ + .2, .12, 'm', VIN * 1.3, 'XxZz', b=.012).t(T(x, -.1, 0))) + Pz(q for y in (.05, 1.57, 3.13, H_ - .13) for q in cubo(W + .2, .085, .10, 'm', VIN * 1.3, 'YyZz', b=.012).t(T(W / 2, y, .01)))
    for j in range(3):
        a, b = .09 + j * 1.56, .09 + (j + 1) * 1.56
        for p, q in (((.05, a), (W - .05, b)), ((W - .05, a), (.05, b))): R += tubo([(*p, .0), (*q, .0)], .024, 5, 'm', VIN * 1.5, False)
        R += sfera(.06, 10, 7, 'm', ORO_).t(T(W / 2, (a + b) / 2, .02))
    return R, W, H_
def lente(): # the great lens: rings of glass round its eye, prisms curved over and under it, all full of light
    W, H_ = 1.3, 4.4; x, y = W / 2, H_ / 2; V = lambda r: np.clip(V3(1., .90, .66) * r, 0, 1); R = piano((-.1, -.1, -.06), (W + .2, 0, 0), (0, H_ + .2, 0), 'vetro', V(.72)).luce(.72)
    for k, (r0, r1) in enumerate(((0., .15), (.16, .25), (.26, .35), (.36, .44), (.45, .53), (.54, .61))): t = np.linspace(0, 2 * PI, 33); R += pelle([[(x + q * math.cos(a), y + q * math.sin(a), z) for a in t][::-1] for q, z in ((r1, .0), (r1 * .55 + r0 * .45, .075 if k else .12), (max(r0, .002), .01 if k else .15))][::-1], 'vetro', V(1. - .05 * (k % 2))).luce(1. - .30 * (k / 6) - .10 * (k % 2))
    for s in (-1, 1):
        for i in range(11): yy = .70 + i * .135; X = np.linspace(-.1, W + .1, 9); R += pelle([[(a, y + s * (yy + d + .07 * (1 - ((a - x) / x) ** 2)), z) for a in X][::s] for d, z in ((0, .0), (.050, .075), (.120, .005))], 'vetro', V(.96 - .08 * (i % 2) - .018 * i)).luce(.74 - .042 * i)
    return R + Pz(q for xx in (.02, W - .02) for q in cubo(.07, H_ + .2, .16, 'm', ORO_, 'XxZ', b=.012).t(T(xx, -.1, .02))) + Pz(q for yy in (.02, y - .68, y + .62, H_ - .09) for q in cubo(W + .2, .07, .15, 'm', ORO_, 'YyZ', b=.012).t(T(x, yy, .02))), W, H_
def salvagente(): # a ring buoy, white and red, with its rope
    R = Pz(); x = .6; n = 48; t = np.linspace(0, 2 * PI, n + 1)
    for i in range(n): a, b = t[i], t[i + 1]; c = ROS if (i // 6) % 2 else BIA; R += pelle([[(x + (.40 + .135 * math.cos(p)) * math.cos(q), x + (.40 + .135 * math.cos(p)) * math.sin(q), .02 + .13 * math.sin(p)) for p in np.linspace(-.2, PI + .2, 9)] for q in (a, b)][::-1], 'm', c)
    return R + tubo([(x + (.555 + .03 * math.cos(a * 4)) * math.cos(a), x + (.555 + .03 * math.cos(a * 4)) * math.sin(a), .05) for a in np.linspace(0, 2 * PI, 41)], .018, 5, 'm', h('#d8c49a'), False), 1.2, 1.2
def quadri_(V, C): n = len(V); return Patch(np.concatenate(V), np.concatenate([griglia(1, 1) + 4 * i for i in range(n)]), np.zeros((4 * n, 2)), 'm', np.repeat(np.array(C), 4, 0), np.zeros((4 * n, 2)))
def erica(seme): # 4 x 1.1 m of heather in flower, as one sees it from the road: stems full of small bells, the darker ones behind
    def f():
        g = g0(seme); V, C = [], []; fi = [h(x) for x in ('#b0569f', '#c878b4', '#93488c', '#d99ac8', '#bb66a6')]; ve = [h(x) for x in ('#5a6a34', '#74803e', '#46552c', '#8a8a4a')]; on = lambda x: .5 + .5 * math.sin(x * 1.5708 * 1 + seme) * math.cos(x * 4.7124 + seme * 2)
        for i in range(1150):
            z = .42 * (i / 1150) ** .8 - .30; x = -.15 + 4.3 * g.random(); l = (.50 + .34 * on(x) + .20 * g.random()) * (1.04 - .42 * (z + .30) / .42 * g.random()); pe = g.normal() * .16 + .05; dz = .14 * g.normal(); c = fi[g.integers(5)] * (.62 + .48 * (z + .30) / .42) * (.86 + .28 * g.random()); cv = ve[g.integers(4)] * (.55 + .5 * (z + .30) / .42)
            p = lambda t: V3(x + pe * t * t * l, l * t, z + dz * t * t); b = V3(.007, 0, 0); a0, a1, a2 = p(0), p(.5), p(1); V += [np.array([a0 - b, a0 + b, a1 - b, a1 + b]), np.array([a1 - b, a1 + b, a2 - b * .4, a2 + b * .4])]; C += [cv * .7, cv]
            for k in range(7): t = .06 + .5 * g.random(); q = p(t); d = V3(g.normal(), .5 + g.random(), .5 * g.normal()); d = d / np.linalg.norm(d) * (.05 + .05 * g.random()); e = np.cross(d, (0, 0, 1.)); e = e / max(1e-6, np.linalg.norm(e)) * .007; V.append(np.array([q - e, q + e, q + d - e * .3, q + d + e * .3])); C.append(cv * (.8 + .5 * g.random()))
            for k in range(15): t = .40 + .60 * (k + g.random()) / 15; q = p(t) + V3(g.normal() * .020, 0, g.normal() * .020) * (1.35 - t * .8); r = .019 * (1.25 - .55 * t) * (.8 + .5 * g.random()); an = g.random() * 3; u = V3(math.cos(an), math.sin(an), .5 * g.normal()) * r; w = V3(-math.sin(an), math.cos(an), .5 * g.normal()) * r * 1.3; V.append(np.array([q - u - w, q + u - w, q - u + w, q + u + w])); C.append(np.clip(c * (.78 + .5 * g.random()) * (.82 + .3 * t), 0, .95))
        return Pz([quadri_(V, C)]), 4.0, 1.15
    return f
def ginestra(): # 2.8 x 1.8 m of gorse: green thorns, all yellow with flowers
    g = g0(53); V, C = [], []; ve = [h(x) for x in ('#4c6230', '#62783a', '#3b4d28', '#7c8a48')]; gi = [h(x) for x in ('#f6c81e', '#ffe04a', '#e8ae10', '#fbd630')]
    for i in range(3400):
        a = PI * g.random(); k = math.sqrt(g.random()); R_ = (1.18 + .13 * math.sin(a * 7 + 1) + .09 * math.sin(a * 13)); d = V3(math.cos(a), math.sin(a) * 1.22, 0); z = .55 * math.sqrt(max(0, 1 - k * k)) + .1 * g.normal() * 0; q = V3(1.4, .02, 0) + d * (R_ * k) * V3(1.06, 1.0, 1) + V3(0, 0, z); o = V3(d[0] * k + .4 * g.normal(), d[1] * k + .35 + .4 * g.normal(), .7 * (1 - k) + .3 * g.normal()); o = o / np.linalg.norm(o) * (.11 + .09 * g.random()); e = np.cross(o, (0, 0, 1.)); e = e / max(1e-6, np.linalg.norm(e)) * .012
        lu = (.50 + .5 * (q[1] / 1.5)) * (.62 + .5 * z / .55); c = ve[g.integers(4)] * lu * (.8 + .4 * g.random()); V.append(np.array([q - e, q + e, q + o - e * .15, q + o + e * .15])); C.append(c)
        if g.random() < .62 * (.35 + .65 * min(1, q[1] / .8)):
            for j in range(3): p = q + o * (.45 + .5 * g.random()) + V3(*(g.normal(size=3) * .028)); r = .026 * (.8 + .5 * g.random()); an = g.random() * 3; u = V3(math.cos(an), math.sin(an), .5 * g.normal()) * r; w = V3(-math.sin(an), math.cos(an), .5 * g.normal()) * r; V.append(np.array([p - u - w, p + u - w, p - u + w, p + u + w])); C.append(np.clip(gi[g.integers(4)] * (.55 + .5 * lu) * (.85 + .25 * g.random()), 0, .95))
    return Pz([quadri_(V, C)]), 2.8, 1.8
def doghe(): # 3 x 1.5 m of painted boards, one over the other as on the side of a boat (almost white: each boat gives them its own colour)
    g = g0(55); R = Pz(); c0 = V3(.86, .86, .85)
    for j in range(5):
        y0 = j * .3; xx = np.linspace(-.1, 3.1, 9); R += pelle([[(x, y0 + a * .31, z) for x in xx] for a, z in ((-.02, .004), (0, .040), (.05, .046), (.9, .016), (1.0, .010))], 'm', c0 * (.94 + .10 * g.random()))
        for k in range(11): y = y0 + .04 + .22 * g.random(); L = .3 + 1.1 * g.random(); x = 3.2 * g.random() - .1; z = .047 - .033 * (y - y0) / .3; R += pelle([[(a, y + b, z) for a in (x, min(3.1, x + L))] for b in (-.004, .004)], 'm', c0 * (.80 if g.random() < .75 else 1.08))
        for x in (.25, .75, 1.25, 1.75, 2.25, 2.75): R += disco(.014, 7, 'm', c0 * .62).t(RX(PI / 2)).t(T(x, y0 + .045, .052))
    return R, 3.0, 1.5
def nassa(): # a lobster pot: hoops of wood, a net, a mouth
    R = cubo(1.3, .06, .10, 'm', h('#8a6a48'), b=.01).t(T(.65, 0, 0)); L = h('#9c7a52'); ne = h('#5f8a86'); W, Hh = 1.3, .78
    for x in (.05, .65, 1.25): R += tubo([(x - .0, 0, 0), (x, .42, 0), (x, .70, 0)], .030, 6, 'm', L)
    for y in (.06, .24, .42, .60, .74): R += cubo(W, .042, .04, 'm', L * (.9 + .1 * (y * 7 % 1)), b=.008).t(T(W / 2, y, .03))
    for k in range(-4, 14):
        for s in (-1, 1): P = [(.05 + k * .12 + s * t * .70, .05 + t * .68, .0) for t in np.linspace(0, 1, 9)]; P = [p for p in P if .05 <= p[0] <= 1.25]; R += tubo(P, .009, 4, 'm', ne, False) if len(P) > 1 else Pz()
    return R + tubo([(.65 + .17 * math.cos(a), .40 + .17 * math.sin(a), .05) for a in np.linspace(0, 2 * PI, 17)], .022, 5, 'm', L, False), 1.3, .85
TOPPE = dict(bianco=tinta_(), globo=tinta_(1.), intonaco=intonaco, granito=granito, secco=secco, calce=calce, ardesia=ardesia, finestra_t=finestra_t, porta_t=porta_t, finestra_c=finestra_c, porta_c=porta_c, ringhiera_t=ringhiera_t, vetrata=vetrata, lente=lente, salvagente=salvagente, erica_a=erica(3), erica_b=erica(8), ginestra=ginestra, doghe=doghe, nassa=nassa)
D_T = dict(bianco=16, globo=16, intonaco=56, granito=62, secco=72, calce=56, ardesia=64, finestra_t=84, porta_t=72, finestra_c=88, porta_c=84, ringhiera_t=84, vetrata=56, lente=54, salvagente=84, erica_a=84, erica_b=84, ginestra=78, doghe=60, nassa=80)
MISURE = dict(intonaco=(3.2, 2.7), granito=(3.6, 2.4), secco=(3.2, 1.62), calce=(3., 2.4), ardesia=(2.4, 2.4), doghe=(3., 1.5))
TOPPE_M = dict(finestra_t=(1.9, 3.0), porta_t=(3.7, 5.0), finestra_c=(2.1, 2.25), porta_c=(2.0, 2.9), ringhiera_t=(2.2, 1.5), vetrata=(1.52, 4.8), lente=(1.3, 4.4), salvagente=(1.2, 1.2), nassa=(1.3, .85), ginestra=(2.8, 1.8), erica_a=(4., 1.15), erica_b=(4., 1.15))

# ================= the shapes =================
_ta = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'arredi.py'), encoding='utf-8').read(); _tf = _ta[_ta.index('def forma('):_ta.index('def carta(')]; assert 'if m not in FERRO_: tv.append' in _tf; exec(_tf.replace('if m not in FERRO_: tv.append', "if m not in FERRO_ and q.nodo != 'lieve': tv.append")) # what hangs on a wall ('lieve') throws no shade on it: the points of the wall that lie behind a picture would turn black
lieve = lambda q: q.nodo('lieve')
def finestra_(a, y, k=1.10): # a window of the tower, that follows the round of the wall
    w, hh = TOPPE_M['finestra_t']; P, N, U = [], [], []
    for v in (0, .34, .67, 1):
        r = raggio_t(y + v * hh * k) + .10; t = np.linspace(-.5, .5, 6) * w * k / r; P.append([(r * math.sin(a + e), y + v * hh * k, r * math.cos(a + e)) for e in t]); N += [(math.sin(a + e), .04, math.cos(a + e)) for e in t]; U += [(.01 + e * (w - .02), .01 + v * (hh - .02)) for e in np.linspace(0, 1, 6)]
    q = pelle(P, 'finestra_t', (1, 1, 1), uv=U); q[0].n = np.array(N, float); r = raggio_t(y + .4); return lieve(q + cubo(1.78, .20, .62, 'bianco', GRA * 1.12, b=.03).t(RY(a) @ T(0, y + .28, r)))
def giro_t(y0, y1, r, mat, c, n, k, nv=1): # a wall that goes round: r(y) its radius, n sides, one picture every k of them; c(j) the colour of each row of pictures
    W, H_ = MISURE[mat]; R = Pz(); m = max(1, round((y1 - y0) / H_))
    for j in range(m):
        a, b = y0 + (y1 - y0) * j / m, y0 + (y1 - y0) * (j + 1) / m
        for i in range(0, n, k):
            P, N, U = [], [], []
            for v in np.linspace(0, 1, nv + 1):
                y = a + (b - a) * v; rr = r(y); dr = (r(y + .05) - r(y - .05)) / .1; f = [(i + q) * 2 * PI / n for q in range(k + 1)]; P.append([(rr * math.sin(x), y, rr * math.cos(x)) for x in f]); N += [(math.sin(x), -dr, math.cos(x)) for x in f]; U += [(.01 + q / k * W * .992, .01 + v * H_ * .992) for q in range(k + 1)]
            q = pelle(P, mat, c(j), uv=U); q[0].n = np.array(N, float); R += q
    return R
def corona_(n, r, y, mat, w, hh, c=(1, 1, 1), due=True, a0=0.): # flat pictures in a ring; due: one sees them from inside too
    R = Pz(); W, H_ = TOPPE_M[mat]; uv = [(.01, .01), (W - .01, .01), (.01, H_ - .01), (W - .01, H_ - .01)]
    for i in range(n):
        M = RY(a0 + (i + .5) * 2 * PI / n) @ T(0, y, r); q = [[(-w / 2, 0, 0), (w / 2, 0, 0)], [(-w / 2, hh, 0), (w / 2, hh, 0)]]; R += pelle(q, mat, c, uv=uv).t(M)
        if due: R += pelle([b[::-1] for b in q], mat, np.asarray(c) * .86, uv=[uv[1], uv[0], uv[3], uv[2]]).t(M)
    return R
def sul_giro(q, a, r, y, giu=0.): return q.t(RY(a) @ T(0, y, r) @ RX(-giu)) # a thing that leans on the round wall
def mensole_(n, r0, r1, y0, y1, w, c, l): # the brackets that carry the gallery
    R = Pz(); d, e = r1 - r0, y1 - y0; pr = [(r0 - .05, y0), (r0 + .16 * d, y0 + .22 * e), (r0 + .30 * d, y0 + .55 * e), (r0 + .74 * d, y0 + .78 * e), (r1, y0 + .84 * e), (r1, y1)] if not l else [(r0 - .05, y0), (r0 + .40 * d, y0 + .6 * e), (r1, y0 + .84 * e), (r1, y1)]
    for i in range(n):
        q = pelle([[(-w / 2, y, z), (w / 2, y, z)] for z, y in pr], 'bianco', c)
        for s in (-1, 1): q += pelle([[(s * w / 2, y, z), (s * w / 2, y, r0 - .3)][::s] for z, y in pr], 'bianco', c * .94)
        R += q.t(RY((i + .5) * 2 * PI / n))
    return R
raggio_t = lambda y: 3.78 + 1.95 * max(0., 1 - (y - 9.4) / 27.) ** 1.35 # the tower gets thinner as an oak does
def torre(l=False): # 53 m of stone, five bands of paint, two galleries, the lantern of glass with its lens
    n, k = (32, 4) if not l else (12, 1); n2, k2 = (24, 3) if not l else (8, 1); R = giro_t(-2.6, 9.4, lambda y: 6.05 + .95 * max(0., (9.4 - y) / 12.) ** 1.6, 'granito', lambda j: (1, 1, 1), n, k) + giro_t(9.4, 36.4, raggio_t, 'intonaco', lambda j: h('#b02a1e') if (j // 2) % 2 else (1, 1, 1), n, k)
    G_ = GRA * 1.10; R += tornio([(6.95, -.3), (7.45, -.1), (7.50, .62), (7.25, .86), (6.9, .95)], n, 'bianco', G_) + tornio([(6.02, 9.0), (6.36, 9.2), (6.46, 9.5), (6.36, 9.78), (5.66, 9.98)], n, 'bianco', G_) + tornio([(3.76, 35.5), (4.02, 35.62), (4.06, 35.9), (3.9, 36.1), (3.76, 36.15)], n2, 'bianco', G_)
    for y, a in ((12.0, .34), (19.3, -.24), (27.5, .30), (33.0, -.42), (15.5, -1.5), (23.4, 1.75)): # the windows, one higher than the other, as the stair inside goes up
        if l and abs(a) > 1: continue
        r = raggio_t(y + 1.5); giu = math.atan2(raggio_t(y) - raggio_t(y + 3.), 3.); R += finestra_(a, y) if not l else lieve(sul_giro(quadro('finestra_t', 0, 0, .30, 1.10), a, r, y, giu))
    R += mensole_(16 if not l else 8, 3.72, 6.05, 36.3, 39.05, .62 if not l else .9, BIA, l) + tornio([(3.6, 39.0), (6.2, 39.0), (6.44, 39.18), (6.50, 39.45), (6.36, 39.72), (3.2, 39.78)], n, 'bianco', BIA * .97) + tornio([(3.74, 36.4), (3.66, 39.05)], n2, 'bianco', BIA)
    R += corona_(16, 6.10, 39.72, 'ringhiera_t', 2.43, 1.62) + giro_t(39.75, 43.2, lambda y: 3.34 - .03 * (y - 39.75), 'intonaco', lambda j: (1, 1, 1), n2, k2) + lieve(sul_giro(quadro('porta_c', 0, 0, .12, 1.02), .62, 3.28, 39.78))
    for a in (-.42, -1.5, 1.7): R += sul_giro(tornio([(.62, 0), (.62, .22), (.50, .28), (.44, .10)], 14 if not l else 7, 'bianco', ORO_, 50).t(RX(PI / 2)) + disco(.47, 14 if not l else 7, 'globo', LUME * .62).t(RX(PI / 2)).t(T(0, 0, .12)), a, 3.22, 41.6)
    R += tornio([(3.2, 42.9), (4.02, 43.14), (4.14, 43.36), (4.06, 43.58), (2.6, 43.64)], n2, 'bianco', BIA * .97) + corona_(12, 3.86, 43.6, 'ringhiera_t', 2.07, 1.16) + tornio([(2.84, 43.6), (2.86, 44.35), (3.0, 44.42), (3.0, 44.56), (2.72, 44.6)], n2, 'bianco', ROS2)
    R += corona_(12, 2.80, 44.55, 'vetrata', 1.505, 4.8) + tornio([(2.6, 49.2), (3.44, 49.24), (3.60, 49.44), (3.56, 49.72), (3.16, 50.02), (2.86, 50.72), (2.24, 51.62), (1.42, 52.36), (.78, 52.78), (.66, 53.2), (.0, 53.3)], n2, 'bianco', ROS * 1.05, 40)
    R += tornio([(.0, 44.5), (1.62, 44.5), (1.66, 44.85)], 8, 'bianco', ORO_, da=PI / 8) + tornio([(1.66, 49.0), (1.62, 49.22), (.0, 49.3)], 8, 'bianco', ORO_, da=PI / 8)
    if not l:
        R += Pz(q for i in range(12) for q in pelle([[(-.055, y, r + .05), (.055, y, r + .05)] for r, y in ((3.18, 50.0), (2.88, 50.72), (2.26, 51.62), (1.44, 52.36), (.80, 52.78))], 'bianco', ORO_).t(RY(i * PI / 6))) + Pz(q for i in range(16) for q in sfera(.13, 6, 4, 'bianco', ORO_).t(T(6.12 * math.sin(i * PI / 8), 41.44, 6.12 * math.cos(i * PI / 8))))
    R += sfera(.66, 12 if not l else 6, 7 if not l else 4, 'bianco', ORO_).t(T(0, 53.9, 0)) + tubo([(0, 54.4, 0), (0, 56.1, 0)], .085, 5, 'bianco', ORO_, False) + sfera(.24, 8 if not l else 5, 5 if not l else 3, 'bianco', ORO_).t(T(0, 54.95, 0)); return R
def lampada(l=False): return corona_(8, 1.569, 0, 'lente', 1.3, 4.4, due=False) # the lens: the game turns it
def due_falde(x0, x1, zg, y0, yc, mat, spo, l, dietro=False): # a roof of slates: its ridge along x, at z = 0; zg: half its depth, y0 the height of the eaves, yc of the ridge
    R = Pz(); L = math.hypot(zg, yc - y0); cw, ch = (2.4, 2.4) if l else (1.2, 1.2)
    for s in (1, -1) if dietro else (1,): b = V3(0, (yc - y0) / L, -s * zg / L); o = V3(x0 if s > 0 else x1, y0, s * zg); R += parete(mat, o, (s, 0, 0), b, x1 - x0, L, cw, ch) + pelle([[o + V3(0, -spo, 0), o + V3(s * (x1 - x0), -spo, 0)], [o, o + V3(s * (x1 - x0), 0, 0)]], 'bianco', ROS2)
    return R
def casetta(l=False): # the cottage of the keeper: lime, slates, red frames; two chimneys, two dormers, a bench under the window; its front on +z, y = 0 its floor
    X, Z, H0, HC = 7.2, 3.6, 3.75, 7.35; top = lambda z: H0 + (HC - H0) * (1 - abs(z) / Z); cw, ch = (3., 2.4) if l else (1.5, 1.2); R = parete('calce', (-X, -1.6, Z), (1, 0, 0), (0, 1, 0), 2 * X, H0 + 1.6, cw, ch)
    for s in (-1, 1): R += parete('calce', (s * X, -1.6, Z * s), (0, 0, -s), (0, 1, 0), 2 * Z, 12, cw, ch, (1, 1, 1), lambda x: top(x - Z) + 1.6)
    R += due_falde(-X + .02, X - .02, Z + .42, H0 - .42, HC + .06, 'ardesia', .17, l, True) + tubo([(-X, HC + .10, 0), (X, HC + .10, 0)], .17, 6, 'bianco', h('#b8664c'), False)
    for s in (-1, 1): # the gables go up over the roof with their coping stones; on each a chimney
        for v in (-1, 1): a, b = V3(s * X, H0 - .30, v * (Z + .40)), V3(s * X, HC + .42, 0); d = b - a; L = np.linalg.norm(d); R += cubo(.46, L, .26, 'bianco', GRA * 1.1, 'XxZz' + ('' if l else 'Yy'), b=0 if l else .03).t(mira(a, d / L))
        x = s * (X - .62); R += Pz(q for m in range(4) for q in parete('granito', (-.78 if m % 2 == 0 else -.52, 0, .52 if m % 2 == 0 else .78), (1, 0, 0), (0, 1, 0), 1.56 if m % 2 == 0 else 1.04, 3.0, 1.8, 1.2).t(RY(m * PI / 2)).t(T(x, HC - .9, 0))) + cubo(1.9, .26, 1.34, 'bianco', GRA * 1.1, b=0 if l else .05).t(T(x, HC + 2.05, 0))
        R += Pz(q for e in (-.38, .38) for q in tornio([(.20, 0), (.17, .10), (.16, .70), (.22, .78), (.21, .90), (.13, .90)], 5 if l else 8, 'bianco', h('#b8664c')).t(T(x + e, HC + 2.3, 0)))
    z = Z + .06; R += lieve(quadro('porta_c', .0, .0, z, 1.06) + Pz(q for x in (-5.2, -2.45, 2.45, 5.2) for q in quadro('finestra_c', x, .42, z, 1.02))) + Pz(q for a, b in ((-X, -.70), (.70, X)) for q in cubo(b - a, .46, .10, 'bianco', ROS2, 'YZXx').t(T((a + b) / 2, 0, Z + .03)))
    for x in (-3.5, 3.5): # the dormers
        y = H0 + .55; R += cubo(1.9, 2.0, 2.6, 'bianco', BIA * .98, 'XxZ').t(T(x, y, Z - 2.05)) + lieve(quadro('finestra_c', x, y + .02, Z - .70, .80)) + Pz(q for s in (-1, 1) for q in pelle([[(x + s * 1.22, y + 1.72, Z - .50), (x + s * 1.22, y + 1.72, Z - 3.4)][::s], [(x, y + 2.72, Z - .50), (x, y + 2.72, Z - 3.4)][::s]], 'bianco', ARD)) + pelle([[(x - .95, y + 1.98, Z - .745), (x + .95, y + 1.98, Z - .745)], [(x, y + 2.68, Z - .745), (x, y + 2.68, Z - .745)]], 'bianco', BIA)
        if not l: R += Pz(q for s in (-1, 1) for q in trave_((x + s * 1.24, y + 1.66, Z - .47), (x, y + 2.70, Z - .47), .11, ROS, True))
    if not l:
        R += lieve(quadro('salvagente', -3.82, 1.10, z + .02, .82)) + cubo(2.1, .09, .46, 'bianco', ROS, b=.02).t(T(3.82, .46, Z + .42)) + cubo(2.1, .30, .07, 'bianco', ROS, b=.02).t(T(3.82, .74, Z + .20)) + Pz(q for e in (-.85, .85) for q in cubo(.09, .46, .40, 'bianco', ROS2).t(T(3.82 + e, 0, Z + .40)))
        R += pelle([[(x, 2.62 + .10 * (1 - abs(x) / .95), Z + .95) for x in (-.95, 0, .95)], [(x, 3.05 + .10 * (1 - abs(x) / .95), Z + .02) for x in (-.95, 0, .95)]], 'bianco', ARD) + Pz(q for s in (-1, 1) for q in trave_((s * .80, 2.0, Z + .05), (s * .80, 2.62, Z + .82), .09, ROS2, True)) + tubo([(-X, H0 - .36, Z + .50), (X, H0 - .36, Z + .50)], .075, 5, 'bianco', BIA * .9, False)
    return R
def muretto_(P, hh, l, g, sp=.52): # a dry stone wall along the points [(x, y, z)], its front on the left of whoever walks along it, stones on edge along its top
    R = Pz(); W, H_ = MISURE['secco']; l0 = 0.
    for a, b in zip(P, P[1:]):
        a, b = V3(*a), V3(*b); L = float(np.linalg.norm((b - a)[[0, 2]])); d = (b - a) / L; n_ = V3(d[2], 0, -d[0]); n_ /= np.linalg.norm(n_); m = max(1, math.ceil(L / 1.6))
        for i in range(m):
            p, q = a + (b - a) * i / m, a + (b - a) * (i + 1) / m; u0 = (i % 2) * 1.6; u1 = u0 + L / m
            for s in (1, -1): A = [p + n_ * s * sp / 2, q + n_ * s * sp / 2]; B_ = [p + n_ * s * sp * .42 + V3(0, hh, 0), q + n_ * s * sp * .42 + V3(0, hh, 0)]; U = [(.01 + u0, .01), (min(3.19, .01 + u1), .01), (.01 + u0, min(1.6, hh)), (min(3.19, .01 + u1), min(1.6, hh))]; G_ = lambda q_: q_ if s < 0 else q_[::-1]; R += pelle([G_([A[0] + V3(0, -.9, 0), A[1] + V3(0, -.9, 0)]), G_(B_)], 'secco', (1, 1, 1), uv=[*(G_(U[:2])), *(G_(U[2:]))])
        if l: R += pelle([[a + n_ * -sp * .42 + V3(0, hh, 0), b + n_ * -sp * .42 + V3(0, hh, 0)], [a + n_ * sp * .42 + V3(0, hh, 0), b + n_ * sp * .42 + V3(0, hh, 0)]], 'bianco', GRA2); R += pelle([[b + n_ * -sp * .42 + V3(0, hh, 0), a + n_ * -sp * .42 + V3(0, hh, 0)], [b + n_ * sp * .42 + V3(0, hh, 0), a + n_ * sp * .42 + V3(0, hh, 0)]], 'bianco', GRA2); continue
        x = .12
        while x < L - .1: c = h(('#a19b90', '#8d8982', '#aaa396')[g.integers(3)]) * (.9 + .2 * g.random()); R += cubo(.24 + .08 * g.random(), .28 + .10 * g.random(), sp * 1.02, 'bianco', c, 'XxYZz').t(RZ(.35 * (g.random() - .5)) ).t(RX(.1 * g.normal())).t(RY(math.atan2(-d[2], d[0]))).t(T(*(a + d * x + V3(0, hh - .05, 0)))); x += .33 + .05 * g.random()
    return R
def faro(l=False): # everything that stands on the rock: the tower with its porch and its steps, the cottage, the passage between the two, the wall of the yard, the horn for the fog
    g = g0(71); R = torre(l); A = -.04; cw = 1.8 if not l else 3.6; ch = 1.2 if not l else 2.4; P_ = Pz(); w, d0, d1, y1 = 2.55, 4.8, 8.0, 5.35 # the porch
    P_ += parete('granito', (-w, -1.2, d1), (1, 0, 0), (0, 1, 0), 2 * w, 9, cw, ch, (1, 1, 1), lambda x: y1 + 1.2 + (w - abs(x - w)) * .62) + Pz(q for s in (-1, 1) for q in parete('granito', (s * w, -1.2, d1 if s > 0 else d0), (0, 0, -s), (0, 1, 0), d1 - d0, y1 + 1.2, cw, ch)) + lieve(quadro('porta_t', 0, .0, d1 + .10, 1.0))
    for s in (-1, 1): b = V3(-s * .8498, .5269, 0); o = V3(s * (w + .34), y1 - .20, d1 + .38 if s > 0 else d0); P_ += parete('ardesia', o, (0, 0, -s), b, d1 + .38 - d0, 3.36, 2.4, 2.4) + pelle([[V3(s * (w + .34), y1 - .44, d1 + .40), V3(0, y1 + 1.36, d1 + .40)][::-s], [V3(s * (w + .34), y1 - .16, d1 + .40), V3(0, y1 + 1.64, d1 + .40)][::-s]], 'bianco', ROS2)
    if not l:
        for s in (-1, 1): P_ += tubo([(s * 1.98, 3.5, d1), (s * 1.98, 3.72, d1 + .55)], .045, 5, 'bianco', FER, False) + tornio([(.15, 0), (.24, .05), (.26, .52), (.22, .56)], 6, 'globo', LUME * .9).t(T(s * 1.98, 3.0, d1 + .55)) + tornio([(.33, .54), (.20, .70), (.03, .82)], 6, 'bianco', ROS2).t(T(s * 1.98, 3.0, d1 + .55))
    R += P_.t(RY(A)); M = RY(A); n = 12; R += cubo(6.4, 1.2, 2.3, 'bianco', GRA * 1.06, 'XxYZ', b=0 if l else .05).t(T(0, -1.24, d1 + 1.1)).t(M) # the landing and the steps, with their ends painted white for the dark
    for i in range(n if not l else 6):
        k = 1 if not l else 2; z = d1 + 2.25 + (i * k + .5 * k) * .98; y = -.04 - (i + 1) * k * .44; R += (cubo(4.1, .9, .98 * k, 'bianco', GRA * (1.02 + .06 * (i % 2)), 'YZ', b=0 if l else .035).t(T(0, y - .9, z)) + Pz(q for s in (-1, 1) for q in cubo(.62, 1.5, .98 * k - (.0 if l else .03), 'bianco', BIA, 'XxYZ', b=0 if l else .05).t(T(s * 2.3, y - 1.0, z)))).t(M)
    C = T(-17.4, -1.15, -1.0) @ RY(.16); R += casetta(l).t(C) # the cottage, the passage
    x0, x1, zz = -10.9, -4.9, 1.7; R += parete('calce', (x0, -2.6, zz), (1, 0, 0), (0, 1, 0), x1 - x0, 5.2, 3. if l else 1.5, 2.4 if l else 1.2) + due_falde(x0, x1, 2.1, 2.45, 4.2, 'ardesia', .15, l).t(T(0, 0, zz - 1.75)) + lieve(quadro('finestra_c', -7.9, -.55, zz + .05, .95))
    R += muretto_([(-27.6, -1.5, 1.5), (-26.6, -1.5, 6.2), (-22.5, -1.5, 9.2), (-18.9, -1.45, 9.9)][::-1], 1.15, l, g) + muretto_([(-16.3, -1.4, 10.0), (-10.5, -1.1, 9.8), (-5.2, -.7, 9.2), (-3.4, -.4, 9.4)][::-1], 1.15, l, g) + Pz(q for x in (-18.9, -16.3) for q in cubo(.72, 1.75, .72, 'bianco', BIA, 'XxYZz', b=0 if l else .05).t(T(x, -1.6, 9.95)) + sfera(.34, 5 if l else 9, 3 if l else 6, 'bianco', BIA).t(T(x, .42, 9.95)))
    co = tornio([(.0, 0), (.16, .0), (.17, .9), (.22, 1.5), (.34, 2.0), (.62, 2.4), (1.02, 2.62), (1.10, 2.66), (1.04, 2.70)], 7 if l else 16, 'bianco', ROS * 1.05, 60) + tornio([(1.04, 2.70), (.60, 2.44), (.30, 2.02), (.10, 1.5)][::1], 7 if l else 16, 'bianco', VIN * .6, 60); R += co.t(RX(PI / 2 - .12)).t(RY(.35)).t(T(7.3, 1.75, 4.6)) + cubo(1.3, 3.6, 1.3, 'bianco', BIA, 'XxYZ', b=0 if l else .06).t(T(7.3, -2.2, 4.7)) # the horn that calls in the fog
    return R
def barca_(c0, c1, c2, l): # a fishing boat grown old, turned over: now it is a shed, with its door and a pipe for the stove. Its stern, with the door, on +z
    R = Pz(); L, n, m = 8.4, (4 if l else 11), (3 if l else 7); B_, Hh = 1.95, 2.55; w = lambda t: B_ * (1 - .97 * max(0., (t - .42) / .58) ** 2.1) * (1 - .16 * max(0., (.30 - t) / .30) ** 2); hh = lambda t: Hh * (1 - .20 * max(0., (t - .55) / .45) ** 1.5) - .35 * max(0., (.25 - t) / .25) ** 2 * .3; W, H_ = MISURE['doghe']
    for s in (-1, 1): # the skin: five boards one over the other, from the edge on the ground to the keel
        for j in range(5):
            a0, a1 = j / 5 * PI / 2, (j + 1) / 5 * PI / 2; P = []
            for a, o in ((a0, .055), (a1, .0)): P.append([(s * (w(t) * math.cos(a) ** .72 + o * math.cos(a)), hh(t) * math.sin(a) ** .88 + o * math.sin(a) - .25 * (j == 0 and a == a0), L / 2 - L * t) for t in np.linspace(0, 1, n + 1)])
            uv = [(.01 + (k_ % 2) * 1.49 if not l else .01 + k_ / n * 2.97, .3 * j + y) for y in (.012, .290) for k_ in range(n + 1)]; c = c1 if j == 0 else c0
            for k_ in range(n): q = [[P[0][k_], P[0][k_ + 1]], [P[1][k_], P[1][k_ + 1]]]; u = [(.02, .3 * j + .01), (1.48, .3 * j + .01), (.02, .3 * j + .29), (1.48, .3 * j + .29)]; R += pelle([b[::1 if s > 0 else -1] for b in q], 'doghe', c, uv=[u[i] for i in ((0, 1, 2, 3) if s > 0 else (1, 0, 3, 2))])
    R += tubo([(0, hh(t) + .06, L / 2 - L * t) for t in np.linspace(0, .93, 3 if l else 7)], .11, 4, 'bianco', c2) # the keel
    A = [(w(0) * math.cos(a) ** .72, hh(0) * math.sin(a) ** .88) for a in np.linspace(0, PI / 2, 4 if l else 7)]; A = A + [(-x, y) for x, y in A[::-1][1:]]; R += pelle([[(x, -.3, L / 2 - .05) for x, y in A][::-1], [(x, y, L / 2 - .05) for x, y in A][::-1]], 'bianco', c1 * .96) + quadro('porta_c', 0, -.1, L / 2, .80) # the stern
    if not l: R += tubo([(-.7, 1.9, -.9), (-.7, 3.1, -.9)], .11, 6, 'bianco', FER * 1.5, False) + tornio([(.24, 0), (.03, .16)], 6, 'bianco', FER * 1.5).t(T(-.7, 3.14, -.9)) + quadro('salvagente', 1.22, .55, L / 2 + .03, .55)
    return R
barca_a = lambda l=False: barca_(h('#4f86ad'), BIA, ROS, l); barca_b = lambda l=False: barca_(h('#5a9a86'), BIA, h('#e0a83a'), l)
def nasse(l=False): # lobster pots in a heap, buoys of every colour, two oars
    g = g0(75); R = Pz()
    for x, y, z, a in ((-1.5, 0, 0, .1), (0, 0, .15, -.06), (1.55, 0, -.1, .15), (-.8, .86, .05, -.1), (.75, .86, 0, .12), (0, 1.72, .05, .3)):
        q = Pz()
        for k in range(4): W_ = 1.34 if k % 2 == 0 else .9; q += quadro('nassa', 0, 0, .45 if k % 2 == 0 else .67, 1.0).t(S(W_ / 1.3, 1, 1)).t(RY(k * PI / 2))
        R += (q + pelle([[(-.67, .74, .45), (.67, .74, .45)], [(-.67, .74, -.45), (.67, .74, -.45)]], 'bianco', h('#7d6a52'))).t(RY(a)).t(T(x, y, z))
    for x, y, z, r, c, c_ in ((2.75, .38, .3, .42, '#e8642c', '#f3eee4'), (3.3, .30, -.35, .34, '#f0c030', '#f0c030'), (-2.7, .36, .25, .40, '#c4402f', '#f3eee4'), (-3.25, .28, -.2, .32, '#4f86ad', '#f3eee4'), (.1, 2.72, 0, .30, '#e8642c', '#f3eee4')): R += tornio([(.02, -r), (r * .7, -r * .72), (r, 0), (r * .72, r * .7)], 6 if l else 11, 'bianco', h(c), 180).t(T(x, y, z)) + tornio([(r * .72, r * .7), (r * .2, r * 1.02), (.05, r * 1.5)], 6 if l else 11, 'bianco', h(c_), 180).t(T(x, y, z))
    return R if l else R + Pz(q for s in (-1, 1) for q in tubo([(s * 1.2, .0, .75), (s * .5, 3.2, -.2)], .045, 5, 'bianco', h('#c9a06a')) + cubo(.26, .95, .05, 'bianco', h('#c9a06a')).t(RZ(s * .21)).t(T(s * .56, 2.9, -.14)))
def fanale_(c, lu, l): # the little lights of a harbour mouth: one red, one green
    n = 7 if l else 16; return tornio([(1.25, -2.4), (1.25, .2), (1.02, .45)], n, 'bianco', GRA * 1.08) + tornio([(1.0, .4), (.88, 1.9)], n, 'bianco', c) + tornio([(.88, 1.9), (.80, 3.0)], n, 'bianco', BIA) + tornio([(.80, 3.0), (.72, 4.2), (1.0, 4.45), (1.06, 4.62), (.98, 4.74), (.5, 4.78)], n, 'bianco', c) + tornio([(.50, 4.76), (.56, 4.9), (.56, 5.55), (.50, 5.66)], n if l else 10, 'globo', lu) + tornio([(.72, 5.62), (.74, 5.74), (.42, 6.12), (.10, 6.36)], n, 'bianco', c) + sfera(.16, 5 if l else 8, 3 if l else 5, 'bianco', ORO_).t(T(0, 6.46, 0)) + (Pz() if l else Pz(q for i in range(6) for q in tubo([(.62 * math.sin(i * PI / 3), 4.74, .62 * math.cos(i * PI / 3)), (.64 * math.sin(i * PI / 3), 5.66, .64 * math.cos(i * PI / 3))], .030, 4, 'bianco', c * .8, False)))
fanale_r = lambda l=False: fanale_(ROS, V3(1., .20, .10), l); fanale_v = lambda l=False: fanale_(h('#2f8f6a'), V3(.20, 1., .46), l)
def sagoma_(L, d, b, c, buchi=()): # a shape cut out of a thick sheet of gold, in x y, its edges rounded
    cu = bpy.data.curves.new('l', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = d / 2; cu.bevel_depth = b; cu.bevel_resolution = 0
    for Q in (L, *buchi): s = cu.splines.new('POLY'); s.points.add(len(Q) - 1); s.use_cyclic_u = True; [setattr(s.points[i], 'co', (p[0], p[1], 0, 1)) for i, p in enumerate(Q)]
    o = bpy.data.objects.new('c', cu); bpy.context.scene.collection.objects.link(o); m = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); m.calc_loop_triangles(); V = np.zeros(len(m.vertices) * 3); m.vertices.foreach_get('co', V); F = np.zeros(len(m.loop_triangles) * 3, np.int64); m.loop_triangles.foreach_get('vertices', F); bpy.data.objects.remove(o); V, F = V.reshape(-1, 3), F.reshape(-1, 3); F = np.hstack([F, F[:, -1:]]); V2 = V[F[:, :3].ravel()]; n = np.cross(V2[1::3] - V2[0::3], V2[2::3] - V2[0::3]); n /= np.maximum(1e-9, np.linalg.norm(n, axis=1, keepdims=True))
    k = np.clip(.62 + .34 * n[:, 1] + .22 * np.abs(n[:, 2]) * (V2.reshape(-1, 3, 3)[:, :, 1].mean(1) / 2.4), .25, 1.15); q = Patch(V2, np.hstack([np.arange(len(V2)).reshape(-1, 3), np.arange(len(V2)).reshape(-1, 3)[:, -1:]]), np.zeros((len(V2), 2)), 'bianco', np.repeat((np.asarray(c)[None] * k[:, None]), 3, 0), np.zeros((len(V2), 2))); q.n = np.repeat(n, 3, 0); return Pz([q])
def liscia_(P, k=4): # a smooth line round the points
    P = np.array(P, float); n = len(P); O = []
    for i in range(n):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % n], P[(i + 2) % n]
        for t in np.linspace(0, 1, k, endpoint=False): O.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(O)
def banderuola(l=False): # the weathercock is a cockatiel of gold, its crest up, standing on the arrow; it looks at +z
    k = 2 if l else 4; U = [(.10, .06), (.42, .42), (.66, .95), (.66, 1.38), (.72, 1.60), (.96, 1.66), (1.02, 1.80), (.88, 1.96), (.74, 2.08)]; cr = [(.70, 2.18), (.66, 2.52), (.46, 2.98), (.14, 3.20), (.24, 2.86), (-.02, 2.94), (.18, 2.56), (.06, 2.50), (.34, 2.14)]; D = [(.20, 1.80), (-.10, 1.36), (-.52, .84), (-1.05, .30), (-1.72, -.42), (-2.30, -1.02), (-2.12, -1.14), (-1.40, -.62), (-.80, -.18), (-.30, .04)]
    o = [(.66 + .085 * math.cos(a), 1.80 + .085 * math.sin(a)) for a in np.linspace(0, 2 * PI, 9)[:-1]]; al = [[(.22, 1.10), (-.20, .78), (-.72, .26), (-.66, .22), (-.14, .66), (.28, .98)], [(.24, .80), (-.10, .54), (-.50, .12), (-.44, .08), (-.04, .44), (.28, .70)]]
    R = sagoma_(np.vstack([liscia_(U, k)[:-k + 1], liscia_(cr, k)[:-k + 1], liscia_(D, k)[:-k + 1]]), .10, .05, ORO_ * 1.05, () if l else (o[::-1], *[liscia_(a, 3)[::-1] for a in al])); f = sagoma_([(1.55, .13), (2.35, .0), (1.55, -.13)][::-1] if False else [(1.50, -.30), (2.40, 0), (1.50, .30), (1.66, .05), (-1.5, .05), (-1.95, .42), (-2.35, .42), (-2.0, 0), (-2.35, -.42), (-1.95, -.42), (-1.5, -.05), (1.66, -.05)], .08, .03, ORO_ * .92)
    return (R + f.t(T(0, 0, 0)) + sfera(.20, 6 if l else 9, 4 if l else 6, 'bianco', ORO_)).t(RY(-PI / 2))
TERRA_ = lambda: piano((-40, .0, 40), (80, 0, 0), (0, 0, -80), 'terra') # the ground, only for the shade
def suolo_faro(): return Pz(q for q in disco(13, 24, 'terra', y=0)) + piano((-29, -1.15, 9), (22, 0, 0), (0, 0, -16), 'terra') + piano((-4, -.1, 10.1), (8, 0, 0), (0, 0, -3), 'terra') + piano((-5, -5.4, 22), (10, 0, 0), (0, 5.3, -12), 'terra')
FORME = dict(faro=faro, lampada=lampada, banderuola=banderuola, barca_a=barca_a, barca_b=barca_b, nasse=nasse, fanale_r=fanale_r, fanale_v=fanale_v); SUOLO = dict(faro=suolo_faro, lampada=Pz, banderuola=Pz)
def senza_terra(q): # the ground goes away: it was there only for its shade (and what is painted white stays bright under the eaves)
    m = q['K'] == 'calce'; q['C'][m] = .45 + .55 * np.clip(q['C'][m], .001, 1) ** .62
    b = q['K'] != 'terra'; k = np.cumsum(b) - 1; n = {a: q[a][b] for a in ('P', 'N', 'UV', 'C', 'K')}; n.update({a: k[q[a][b[q[a]].all(1)]] if len(q[a]) else q[a] for a in ('I', 'J', 'O')}); return n
if __name__ == '__main__':
    lavora({}, TOPPE, D_T, 'spec_case')
    if not SOLO or 'forme' in SOLO:
        X = {}; PR = os.environ.get('PRIMA'); X.update(np.load(PR, allow_pickle=True)) if PR and os.path.exists(PR) else None
        for n, f in FORME.items():
            if os.environ.get('QUALI') and n not in os.environ['QUALI'].split(','): continue
            for l in (False, True): pz = f(l); q = senza_terra(forma(pz + SUOLO.get(n, TERRA_)(), 0, 4.)); q['W'] = calore(pz, q); k = n + ('_l' if l else ''); X.update({f'{k}.{a}': b for a, b in q.items()}); dice(k, len(q['I']), 'triangles', len(q['P']), 'points', q['P'].min(0).round(2), q['P'].max(0).round(2))
        np.savez(os.path.join(OUT, 'forme_case.npz'), **X)
