# The Gran Tour (course 92): what has been built by hands along the journey. In the snow: the village, with the post office of the mountains astride the road, the chalets, the little church, the great fir
# with its lights, the lanterns. Same tools as the city that folds (facciate.py, arredi.py): the things with many small parts (a window with its shutters, a railing, a branch of fir under the snow) are modelled
# in full and photographed straight from the front, with their shade, how each dot is turned and how much it shines; what stands out is a true solid, with its own shade by rays.
#   blender --background --python giro_case.py -- <folder> [samples] [only=assi,finestra,forme]        then art/giro_pacco.py
# axes of every shape: y = 0 the ground, the front on +z
import os; _t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'arredi.py'), encoding='utf-8').read(); exec(_t[:_t.index('# ================= the shapes =================')])
g0 = lambda k: np.random.default_rng(k)
def luce_(sole, ex): # the colours as they must be seen on the screen in the light of that landscape
    global SOLE; SOLE = np.array(sole, float); schermo.__defaults__ = (ex,); _V.clear()
luce_((.46, .50, .80), .78); h = visto # the snow in the evening: little light, and blue
LARI, LARI2, MIELE, MIELE2, NEVE = h('#7a5142'), h('#5f3f38'), h('#b98a66'), h('#9c7156'), V3(.90, .925, .965); ROSS, VERD, CREM = h('#a8403c'), h('#3f6b5c'), h('#dccfc8'); BRACE = V3(1., .74, .36); FER = h('#2c3040')

# ================= the pictures of the snow =================
def assi(): # 3 x 2.4 m of larch boards, .3 m each, laid flat one over the other
    g = g0(51); R = piano((-.1, -.1, -.06), (3.2, 0, 0), (0, 2.6, 0), 'm', LARI2 * .4); cs = [h(x) for x in ('#7d5344', '#6f4a3e', '#86604e', '#744d42')]
    for j in range(8):
        c = cs[g.integers(4)] * (.93 + .14 * g.random()); y0 = j * .3; t = np.array([0, .05, .10, .5, .92, 1]); z = np.array([-.05, -.012, .010, .022, .034, .030]); xx = np.linspace(-.1, 3.1, 17); P = [[(x, y0 + a * .296, zz + .004 * math.sin(x * 2.094 * 2 + j * 1.7)) for x in xx] for a, zz in zip(t, z)]; R += pelle(P, 'm', c)
        for k in range(16): y = y0 + .03 + .24 * g.random(); L = .5 + 1.3 * g.random(); x = 3.2 * g.random() - .1; zz = .012 + .02 * (y - y0) / .3; R += pelle([[(a, y + b, zz + .006) for a in (x, min(3.1, x + L))] for b in (-.0045, .0045)], 'm', c * (.74 if g.random() < .7 else 1.18))
        if g.random() < .7: x = .3 + 2.4 * g.random(); R += disco(.030, 9, 'm', c * .6).t(RX(PI / 2)).t(S(1.7, 1, 1)).t(T(x, y0 + .16, .034))
    return R, 3, 2.4
def pietre(): # 2.4 x 2.4 m of field stones, with the snow caught between them
    g = g0(52); R = piano((-.1, -.1, -.10), (2.6, 0, 0), (0, 2.6, 0), 'm', h('#9aa0bd')); cs = [h(x) for x in ('#7f8096', '#8f8c9c', '#6f7188', '#9a95a0', '#87808c')]
    for j in range(6):
        x = -.1 * (j % 2); n = 5; w = np.array([.8 + .6 * g.random() for _ in range(n)]); w = w / w.sum() * 2.4; X = np.concatenate([[0], np.cumsum(w)]) + .21 * (j % 2)
        for i in range(-1, n + 1):
            k = i % n; a = X[k] + 2.4 * ((i - k) // n); ww, c = w[k], cs[(j * 3 + k * 2) % 5] * (.90 + .2 * g0(700 + j * 10 + k).random()); q = g0(800 + j * 10 + k); m = 7; u = np.linspace(-1, 1, m); P = []
            for b in u: P.append([(a + ww / 2 + e * (ww / 2 - .022) * (1 - .10 * abs(b) ** 4), j * .4 + .2 + b * .178 * (1 - .10 * abs(e) ** 4), -.07 + .13 * (1 - abs(e) ** 5) ** .5 * (1 - abs(b) ** 5) ** .5 + .012 * math.sin(e * 4 + k) * math.cos(b * 3 + j)) for e in u])
            R += pelle(P, 'm', c)
    return R, 2.4, 2.4
def cuore(x, y, k, z, c): t = np.linspace(0, 2 * PI, 22, endpoint=False); return poligono(np.stack([x + k * .060 * 16 * np.sin(t) ** 3 / 16, y + k * .060 * (13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)) / 15, 0 * t + z], 1)[::-1], 'm', c)
def sbuffo_(x0, x1, y, z0, z1, alto, g, n=14): # a cushion of snow on something flat: from x0 to x1, its foot at y
    X = np.linspace(x0, x1, n); P = []
    for a in np.linspace(0, PI, 7): P.append([(x, y + alto * math.sin(a) ** .7 * (1 - abs(2 * (x - x0) / (x1 - x0) - 1) ** 6) ** .5 * (1 + .18 * math.sin(x * 9 + 1.3) + .10 * math.sin(x * 23)), z1 + (z0 - z1) * (1 - math.cos(a)) / 2 + .02 * math.sin(a) ) for x in X])
    return pelle(P, 'm', NEVE)
def rametti(x0, x1, y, z, g, bacche=True): # branches of fir and red berries in the window box
    V, F, C = [], [], []; fq = griglia(1, 1)
    for i in range(int((x1 - x0) * 130)): p = V3(x0 + (x1 - x0) * g.random(), y + .02 * g.random(), z + .05 * g.random()); d = V3(g.normal() * .8, .25 + .5 * g.random(), .6 + .3 * g.random()); d /= np.linalg.norm(d); l = .12 + .12 * g.random(); b = np.cross(d, (0, 0, 1)); b = b / max(1e-6, np.linalg.norm(b)) * .010; q = np.array([p - b, p + b, p + d * l - b * .3, p + d * l + b * .3]); F.append(fq + 4 * len(V)); V.append(q); C.append(np.repeat((h('#35574f') * (.8 + .7 * g.random()))[None], 4, 0))
    R = Pz([Patch(np.concatenate(V), np.concatenate(F), np.zeros((4 * len(V), 2)), 'm', np.concatenate(C), np.zeros((4 * len(V), 2)))])
    if bacche: R += Pz(q for i in range(int((x1 - x0) * 12)) for q in sfera(.026, 7, 5, 'm', h('#c8323a')).t(T(x0 + (x1 - x0) * g.random(), y + .06 + .08 * g.random(), z + .16 + .05 * g.random())))
    return R
def finestra_(seme, imposte, W=2.5, H_=2.2, w=1.10, hh=1.42, dipinta=False): # a window with its open shutters, a box of fir on the sill, snow on everything that is flat
    g = g0(seme); x, y = W / 2, .52; R = finestra_dentro(w, hh, -.16, g, 'tende').t(T(x, y, 0)); c = MIELE * 1.05 if not dipinta else CREM
    for a, b, u, v in ((x - w / 2 - .09, .12, y - .05, hh + .14), (x + w / 2 + .09, .12, y - .05, hh + .14)): R += cubo(b * 1.5, v, .15, 'm', c, b=.015).t(T(a, u, .0))
    R += cubo(w + .42, .17, .20, 'm', c, b=.02).t(T(x, y + hh + .02, .02)) + infisso(w, hh, -.07, 2, (.52,), CREM, .060).t(T(x, y, 0))
    for s in (-1, 1): # the shutters: boards with a heart cut in them
        xs = x + s * (w / 2 + .17 + .24); R += cubo(.46, hh + .06, .05, 'm', imposte, b=.01).t(T(xs, y - .02, .05)); R += Pz(q for k in (-.155, 0, .155) for q in cubo(.008, hh, .01, 'm', imposte * .45).t(T(xs + k, y, .075))) + Pz(q for v in (.16, .80) for q in cubo(.44, .085, .03, 'm', imposte * 1.15, b=.008).t(T(xs, y + hh * v, .085))) + cuore(xs, y + hh * .56, 1.5, .089, imposte * .16)
    R += cubo(w + .30, .24, .26, 'm', MIELE2, b=.02).t(T(x, y - .31, .13)) + Pz(q for k in (-.4, 0, .4) for q in cuore(x + k, y - .19, .9, .264, MIELE * 1.15)) + rametti(x - w / 2 - .12, x + w / 2 + .12, y - .08, .12, g) + sbuffo_(x - w / 2 - .10, x + w / 2 + .10, y - .08, .0, .15, .10, g) + sbuffo_(x - w / 2 - .22, x + w / 2 + .22, y + hh + .18, -.06, .15, .13, g)
    return R, W, H_
finestra = lambda: finestra_(61, ROSS); finestra_v = lambda: finestra_(67, VERD, dipinta=True)
def portafinestra(): # the glass door of the balcony, two leaves, with its shutters
    g = g0(63); W, H_ = 2.9, 2.55; x, w, hh = W / 2, 1.42, 2.25; R = finestra_dentro(w, hh, -.16, g, 'tende').t(T(x, 0, 0)) + cubo(w + .46, .17, .20, 'm', MIELE, b=.02).t(T(x, hh + .02, .02)) + sbuffo_(x - w / 2 - .2, x + w / 2 + .2, hh + .18, -.06, .14, .10, g)
    for s in (-1, 1):
        R += cubo(.18, hh + .05, .15, 'm', MIELE, b=.015).t(T(x + s * (w / 2 + .09), 0, 0)) + infisso(w / 2, hh, -.07, 2, (.34, .68), CREM, .060).t(T(x + s * w / 4, 0, 0)) + cubo(w / 2 - .08, .62, .03, 'm', CREM * .9, b=.01).t(T(x + s * w / 4, .05, -.06))
        xs = x + s * (w / 2 + .17 + .25); R += cubo(.48, hh, .05, 'm', ROSS, b=.01).t(T(xs, .02, .05)) + Pz(q for k in (-.16, 0, .16) for q in cubo(.008, hh - .05, .01, 'm', ROSS * .45).t(T(xs + k, .04, .075))) + Pz(q for v in (.10, .46, .84) for q in cubo(.46, .09, .03, 'm', ROSS * 1.15, b=.008).t(T(xs, hh * v, .085))) + cuore(xs, hh * .68, 1.6, .089, ROSS * .16)
    return R, W, H_
def porta(): # the front door under its round arch, with a wreath, a small pane that shines, snow on the step
    g = g0(64); W, H_ = 2.8, 3.2; x, r, ya = W / 2, .88, 1.86; R = archivolto(x, r, ya, .30, .12, 'm', h('#9a98ac'), 1., True, 9) + Pz(q for s in (-1, 1) for i in range(5) for q in cubo(.30 - .05 * (i % 2), .36, .24, 'm', h('#9a98ac') * (.92 + .05 * (i % 3)), b=.02).t(T(x + s * (r + .15), .01 + i * .372, .0)))
    X = np.linspace(-r, r, 8)
    for a, b in zip(X, X[1:]): t = lambda q: ya + math.sqrt(max(0, r * r - q * q)); c = h('#8a4a3a') * (.90 + .2 * g.random()); R += pelle([[(x + a + .008, 0, -.10), (x + (a + b) / 2, 0, -.088), (x + b - .008, 0, -.10)], [(x + a + .008, t(a), -.10), (x + (a + b) / 2, t((a + b) / 2), -.088), (x + b - .008, t(b), -.10)]], 'm', c)
    R += piano((x - r, 0, -.13), (2 * r, 0, 0), (0, ya + r, 0), 'm', LARI2 * .3)
    for y in (.42, 1.62): R += tubo([(x - r + .04, y, -.07), (x + .30, y, -.07)], .030, 6, 'm', FER) + sfera(.055, 8, 6, 'm', FER).t(T(x + .32, y, -.07))
    t = np.linspace(0, 2 * PI, 19, endpoint=False); q = poligono(np.stack([x + .20 * np.cos(t), 2.28 + .20 * np.sin(t), 0 * t - .075], 1), 'vetro', BRACE).luce(.95); R += q + tubo([(x + .21 * math.cos(a), 2.28 + .21 * math.sin(a), -.06) for a in np.linspace(0, 2 * PI, 17)], .028, 5, 'm', MIELE, False) + sfera(.05, 8, 6, 'm', ORO).t(T(x + .62, 1.05, -.03))
    V, F, C = [], [], []; fq = griglia(1, 1) # the wreath
    for i in range(520): a = g.random() * 2 * PI; rr = .33 + .05 * g.normal(); p = V3(x + rr * math.cos(a), 1.46 + rr * math.sin(a), .0 + .05 * g.random()); d = V3(-math.sin(a) + g.normal() * .5, math.cos(a) + g.normal() * .5, .5 * g.random()); d /= np.linalg.norm(d); b = np.cross(d, (0, 0, 1)); b = b / max(1e-6, np.linalg.norm(b)) * .011; l = .15; F.append(fq + 4 * len(V)); V.append(np.array([p - b, p + b, p + d * l - b * .3, p + d * l + b * .3])); C.append(np.repeat((h('#35574f') * (.8 + .8 * g.random()))[None], 4, 0))
    R += Pz([Patch(np.concatenate(V), np.concatenate(F), np.zeros((4 * len(V), 2)), 'm', np.concatenate(C), np.zeros((4 * len(V), 2)))]) + Pz(q for k in range(11) for q in sfera(.032, 7, 5, 'm', h('#c8323a')).t(T(x + .34 * math.cos(k * .571), 1.46 + .34 * math.sin(k * .571), .09)))
    for s in (-1, 1): R += pelle([[(x + s * (.02 + .24 * u) + v * .0, 1.10 - .03 * u + v * (.02 + .09 * u), .11 - .03 * v * v) for u in np.linspace(0, 1, 5)][::s] for v in (-1, 0, 1)], 'm', h('#c8323a')) + pelle([[(x + s * (.03 + .05 * u) + v * .035, 1.08 - .32 * u, .10) for v in (-1, 1)][::1] for u in (1, 0)], 'm', h('#b22a34'))
    return R + sbuffo_(x - r - .35, x + r + .35, .0, -.1, .34, .16, g), W, H_
def ringhiera(): # 2 x 1.1 m of carved boards between two rails
    R = cubo(2.4, .10, .12, 'm', MIELE, 'XxYyZz', b=.015).t(T(1, .98, 0)) + cubo(2.4, .085, .10, 'm', MIELE, 'XxYyZz', b=.015).t(T(1, .09, 0)); pr = [(.02, .060), (.16, .098), (.30, .070), (.42, .046), (.50, .060), (.58, .046), (.70, .070), (.84, .098), (1.0, .060)]; c = MIELE2
    for i in range(-1, 9): x = (i + .5) * .25; R += pelle([[(x + e * w, .12 + .88 * t, .01) for e in (-1, 0, 1)] for t, w in pr], 'm', c * (.93 + .12 * ((i * 7 % 5) / 5))) + cuore(x, .36, .62, .016, LARI2 * .22) + cuore(x, .80, .62, .016, LARI2 * .22)
    return R, 2, 1.1
def foglia(p, d, su, l, c, g): # one leaf of the giant fig tree: from p along d, folded along its rib, bending down, its rib pale
    d = d / np.linalg.norm(d); b = np.cross(su, d); b /= max(1e-6, np.linalg.norm(b)); m = np.cross(d, b); u = np.linspace(0, 1, 9); s = np.linspace(1, -1, 7); w = .33 * np.sin(PI * u ** .80) ** .82; w[0] = .03; w[-1] = .004; o = .03 * math.sin(6 * g.random())
    f = lambda a, e, q=0.: p + d * (a * l) + b * (e * l) + m * ((abs(e) * .46 - .26 * a * a + .018 * math.sin(a * 17) * abs(e) / .33 + q) * l); R = pelle([[f(a, e * k + o * math.sin(PI * a)) for e in s] for a, k in zip(u, w)], 'm', c); n = len(u); e_ = np.abs(np.tile(s, n)); a_ = np.repeat(u, 7); R[0].c = np.clip(np.repeat(np.array(c, float)[None], 7 * n, 0) * (.80 + .24 * e_ + .16 * a_)[:, None] * (1 + .05 * np.sin(a_ * 26 + e_ * 7))[:, None], 0, 1)
    return R + pelle([[f(a, k * .020 * (1.15 - a) + o * math.sin(PI * a), .012) for k in (1, -1)] for a in np.linspace(0, .93, 7)], 'm', np.clip(np.array(c, float) * 1.25 + [.13, .16, .03], 0, 1))
def fronda(seme): # a spray of leaves as the sun of the island shows them, 3.6 x 3.6 m: it can be laid at any angle
    def f():
        global SOLE; s0, e0 = SOLE, schermo.__defaults__; luce_((1.30, 1.20, 1.08), .58); g = g0(seme); R = Pz(); cs = [h(x) for x in ('#2f7d3c', '#43943f', '#5fa843', '#84bf4c', '#3a8a46')]; O = V3(1.8, 1.8, 0); i = 0
        for n, r0, z, l, al, k in ((10, .52, 0., 1.22, .10, (0, 0, 1, 4)), (8, .30, .22, 1.18, .24, (0, 1, 1, 2, 4)), (6, .14, .46, 1.02, .42, (1, 2, 2, 3)), (3, .04, .70, .74, .80, (2, 3, 3))):
            for j in range(n): a = i * 2.39996 + .35 * g.normal(); i += 1; d = V3(math.cos(a), math.sin(a), al + .12 * g.normal()); R += foglia(O + V3(math.cos(a), math.sin(a), 0) * r0 + V3(0, 0, z), d, V3(.25 * g.normal(), .25 * g.normal(), 1), l * (.84 + .28 * g.random()), cs[k[g.integers(len(k))]] * (.90 + .2 * g.random()), g)
        SOLE = s0; schermo.__defaults__ = e0; _V.clear(); return R, 3.6, 3.6
    return f
def catasta(): # 2.4 x 1.3 m of logs, cut ends towards us, snow on top
    g = g0(68); R = piano((0, 0, -.22), (2.4, 0, 0), (0, 1.12, 0), 'm', LARI2 * .25)
    for j in range(7):
        for i in range(14): r = .078 + .012 * g.random(); x, y = .08 + i * .172 + .086 * (j % 2), .085 + j * .152; c = h(('#c9a27c', '#b98f70', '#d8b48c')[g.integers(3)]); R += (disco(r, 11, 'm', c).t(RX(PI / 2)).t(T(0, 0, .0)) + disco(r * .55, 9, 'm', c * .80).t(RX(PI / 2)).t(T(0, 0, .002)) + disco(r * .22, 7, 'm', c * .62).t(RX(PI / 2)).t(T(0, 0, .004)) + tornio([(r, -.2), (r, 0)], 10, 'm', LARI2 * .8).t(RX(PI / 2)) + tubo([(r * 1.02 * math.cos(a), r * 1.02 * math.sin(a), 0) for a in np.linspace(0, 2 * PI, 12)], .010, 4, 'm', LARI2, False)).t(T(x, y, -.05 + .09 * g.random()))
    return R + sbuffo_(.02, 2.38, 1.10, -.2, .08, .17, g), 2.4, 1.3
def orologio(): # the clock: a cream face in a carved wooden ring, golden marks, five to twelve
    R = Pz(); x = y = 1.4; t = np.linspace(0, 2 * PI, 49); R += tornio([(1.38, 0), (1.38, .08), (1.28, .14), (1.16, .14), (1.08, .05)], 40, 'm', MIELE).t(RX(PI / 2)).t(T(x, y, 0)) + disco(1.10, 40, 'vetro', CREM * 1.05).luce(.34).t(RX(PI / 2)).t(T(x, y, .03))
    R += Pz(q for k in range(24) for q in sfera(.035, 6, 5, 'm', ORO).t(T(x + 1.22 * math.cos(k * PI / 12), y + 1.22 * math.sin(k * PI / 12), .15)))
    for k in range(12): a = k * PI / 6; w, l = (.11, .25) if k % 3 == 0 else (.065, .17); R += cubo(w, l, .02, 'm', LARI2 * .6).t(T(0, .78, .04)).t(RZ(-a)).t(T(x, y, 0))
    for a, l, w in ((-.10 * PI / 1.0 * .55, .52, .075), (-PI / 6, .80, .050)): R += pelle([[(e * ww, yy, .075) for e in (-1, 1)] for yy, ww in ((-.16, w * .5), (0, w * .8), (l * .72, w), (l, .004))], 'm', LARI2 * .35).t(RZ(-a)).t(T(x, y, 0))
    return R + sfera(.07, 10, 7, 'm', ORO).t(T(x, y, .07)), 2.8, 2.8
def insegna(): # the sign of the post: a carved shield of wood with an envelope, its red seal and two little wings
    R = Pz(); W, H_ = 3.2, 2.0; b = [(.10, .30), (.30, .10), (2.90, .10), (3.10, .30), (3.10, 1.62), (2.80, 1.74), (1.95, 1.78), (1.6, 1.92), (1.25, 1.78), (.40, 1.74), (.10, 1.62)]; R += poligono([(x, y, .0) for x, y in b], 'm', h('#8f5a44')) + tubo([(x, y, .03) for x, y in b + b[:1]], .050, 6, 'm', MIELE * 1.1, False); x0, x1, y0, y1 = .85, 2.35, .42, 1.42
    R += cubo(x1 - x0, y1 - y0, .10, 'm', h('#f0e6da'), b=.02).t(T(1.6, y0, .05)) + pelle([[(x0 + .03, y1 - .03, .125), (1.6, .86, .150), (x1 - .03, y1 - .03, .125)], [(x0 + .03, y1 - .02, .12), (1.6, y1 - .02, .12), (x1 - .03, y1 - .02, .12)]], 'm', h('#e2d3c4')) + tubo([(x0 + .03, y1 - .03, .125), (1.6, .86, .155), (x1 - .03, y1 - .03, .125)], .014, 5, 'm', h('#9a7a68'), False) + sfera(.15, 16, 8, 'm', h('#c8323a'), .45).t(RX(PI / 2)).t(T(1.6, .88, .15)) + cuore(1.6, .87, 1.15, .225, h('#f0b0a0'))
    for s in (-1, 1):
        for k, (an, l) in enumerate(((.42, .62), (.14, .60), (-.14, .50))): R += pelle([[(1.6 + s * (.78 + u * l * math.cos(an)) + 0, .92 + .13 - .10 * k + u * l * math.sin(an) + v * .085 * math.sin(PI * min(1, .18 + .9 * u)) ** .7, .07 + .03 * math.sin(PI * u) - .02 * k) for u in np.linspace(0, 1, 7)][::s] for v in (-1, 0, 1)], 'm', h('#f2e2b0'))
    return R, W, H_
def scandole(): # 2 x 2 m of wooden shingles, grey with the years
    g = g0(69); R = piano((-.1, -.1, -.06), (2.2, 0, 0), (0, 2.2, 0), 'm', LARI2 * .3); cs = [h(x) for x in ('#77707c', '#68626f', '#857a80')]
    for j in range(-1, 9):
        w = np.full(12, 2 / 12); X = np.concatenate([[0], np.cumsum(w)]) + (.08 if j % 2 else 0)
        for i in range(-1, 13): k = i % 12; a = X[k] + 2 * ((i - k) // 12); q = g0(900 + (j % 8) * 20 + k); c = cs[q.integers(3)] * (.85 + .3 * q.random()); d = .02 * q.random(); R += pelle([[(a + .006, j * .25 - d, .035), (a + w[k] - .006, j * .25 - d, .035)], [(a + .006, j * .25 + .30, .004), (a + w[k] - .006, j * .25 + .30, .004)]], 'm', c)
    return R, 2, 2
TOPPE = dict(bianco=tinta_(), globo=tinta_(1.), assi=assi, pietre=pietre, finestra=finestra, finestra_v=finestra_v, portafinestra=portafinestra, porta=porta, ringhiera=ringhiera, fronda_a=fronda(61), fronda_b=fronda(64), catasta=catasta, orologio=orologio, insegna=insegna, scandole=scandole)
D_T = dict(bianco=16, globo=16, assi=84, pietre=90, finestra=104, finestra_v=104, portafinestra=92, porta=84, ringhiera=120, fronda_a=71, fronda_b=71, catasta=84, orologio=84, insegna=84, scandole=96)
MISURE = dict(assi=(3, 2.4), pietre=(2.4, 2.4), scandole=(2, 2))

# ================= the shapes =================
def calore(pz, q, raggio=7.5, fari=()): # for every point: what it is (0 a thing, 100 snow, 255 its own light) and how much warm light reaches it from the windows and from the lamps (0..99)
    P, N = q['P'], q['N']; E = np.zeros(len(P))
    for p in pz:
        fi = p.mat in ('finestra', 'finestra_v', 'portafinestra'); lu = p.mat == 'globo'
        if not (fi or lu): continue
        f = p.f; f = np.hstack([f, f[:, -1:]]) if f.shape[1] == 3 else f; A = np.concatenate([f[:, [0, 1, 2]], f[:, [0, 2, 3]]]); e = np.cross(p.v[A[:, 1]] - p.v[A[:, 0]], p.v[A[:, 2]] - p.v[A[:, 0]]) / 2; ar = float(np.linalg.norm(e, axis=1).sum()); c = p.v.mean(0); n = e.sum(0); piano_ = np.linalg.norm(n) > .6 * ar; n = n / max(1e-9, np.linalg.norm(n)); k = (.11 * ar if fi else .34 * min(ar, 1.3)); d = (c + n * (.25 if piano_ else 0)) - P; r = np.linalg.norm(d, axis=1); l = d / np.maximum(r, 1e-6)[:, None]; w = np.clip((N * l).sum(1) * .85 + .15, 0, 1)
        if piano_: w = w * np.clip(-(l @ n) * .9 + .1, 0, 1)
        E += k * w / (r * r + .16) * np.clip(1 - (r / raggio) ** 2, 0, 1) ** 2
    for c, k, lo in fari: d = V3(*c) - P; r = np.linalg.norm(d, axis=1); E += k * np.clip((N * d).sum(1) / np.maximum(r, 1e-6) * .9 + .1, 0, 1) * np.exp(-r / lo) # floodlights
    w = np.round(99 * (1 - np.exp(-1.9 * E))); tipo = np.concatenate([np.full(len(p.v), 255 if p.mat == 'globo' else 100 if p.mat in ('bianco', 'm') and np.abs(np.asarray(p.c).reshape(-1, 3) - NEVE).max() < 1e-3 else 0) for p in pz]); return np.where(tipo == 255, 255, tipo + w).astype(np.uint8)
def cumulo(W, L, D_=3.6, porta=1.5, l=False, y0=.55, seme=5): # the snow in front of a house: heaped against the wall, trodden before the door
    nx, nz = (7, 3) if l else (17, 7); X = np.linspace(-W, W, nx); Z = L + D_ * np.linspace(0, 1, nz) ** 1.25; P = []
    for z in Z: k = (z - L) / D_; P.append([(x, (y0 * math.exp(-k * 2.6) + .16 * math.sin(x * 1.3 + seme) * math.sin(k * 5 + x * .4) + .10) * (1 - .92 * math.exp(-(x / porta) ** 4)) * (1 - abs(x / W) ** 6) - .55 * k ** 3 - .9 * abs(x / W) ** 9, z) for x in X])
    P.append([(x * 1.03, y - 2.6, z + .5) for x, y, z in P[-1]]); return pelle(np.array(P)[::-1], 'bianco', NEVE)
exec(_t[_t.index('# ================= the shapes ================='):_t.index('def lampione(')]) # forma(), carta()
FERRO_ = () # (one surface for everything: the pictures with holes are cut by the same program)
def parete(mat, o, a, b, A, B, cw, ch, c=(1, 1, 1), cima=None, giro=(0, 0)): # a wall in cells, each with its piece of the picture, that goes on from one to the next; cima(x): how high the wall is there
    o, a, b = V3(*o), V3(*a), V3(*b); W, H_ = MISURE[mat]; nx = max(1, math.ceil(A / cw - 1e-6)); R = Pz(); X = np.minimum(np.arange(nx + 1) * cw, A); cima = cima or (lambda x: B)
    for i in range(nx):
        x0, x1 = X[i], X[i + 1]; t0, t1 = cima(x0), cima(x1); u0 = (x0 + giro[0]) % W; u0 = 0 if u0 > W - 1e-6 else u0; j = 0
        while j * ch < max(t0, t1) - 1e-3:
            y0, y1 = j * ch, (j + 1) * ch; v0 = (y0 + giro[1]) % H_; v0 = 0 if v0 > H_ - 1e-6 else v0; q = [(x0, min(y0, t0)), (x1, min(y0, t1)), (x0, min(y1, t0)), (x1, min(y1, t1))]; R += pelle([[o + a * x + b * y for x, y in q[:2]], [o + a * x + b * y for x, y in q[2:]]], mat, c, uv=[(.01 + (u0 + x - x0) * .992, .01 + (v0 + y - y0) * .992) for x, y in q]); j += 1
    return R
def quadro(mat, x, y, z, k=1., M=None): w, hh = TOPPE_M[mat]; q = pelle([[(x - w * k / 2, y, z), (x + w * k / 2, y, z)], [(x - w * k / 2, y + hh * k, z), (x + w * k / 2, y + hh * k, z)]], mat, (1, 1, 1), uv=[(.01, .01), (w - .01, .01), (.01, hh - .01), (w - .01, hh - .01)]); return q if M is None else q.t(M)
TOPPE_M = dict(finestra=(2.5, 2.2), finestra_v=(2.5, 2.2), portafinestra=(2.9, 2.55), porta=(2.8, 3.2), ringhiera=(2, 1.1), fronda_a=(3.6, 3.6), fronda_b=(3.6, 3.6), catasta=(2.4, 1.3), orologio=(2.8, 2.8), insegna=(3.2, 2.0))
BORDO_ = [(0, -.12), (.17, .02), (.30, .26), (.31, .52), (.17, .80), (-.12, .96), (-.62, 1.)]; BORDO_L = [(0, -.12), (.30, .34), (-.05, .92)]
def coltre(W, Z0, Z1, y0, pend, sp, l, nx=6, nz=3, colmo=.9): # the snow on a roof with two slopes: a thick cushion, full and round at the edges, that comes out a little; W = half width, from Z0 to Z1, y0 = the height of the boards at the eaves
    E = BORDO_L if l else BORDO_; nx, nz = (2, 1) if l else (nx, nz); ba = lambda x: y0 + pend * (W - np.sqrt(x * x + colmo ** 2) + colmo * .55); ix = W + E[-1][0] * sp; iz = (Z1 - Z0) / 2 + E[-1][0] * sp; zm = (Z0 + Z1) / 2; xm = np.linspace(-ix, ix, 2 * nx + 1)[1:-1]; zs = np.linspace(-iz, iz, 2 * nz + 1)[1:-1]
    X = [(-(W + o * sp), u) for o, u in E] + [(x, 1.) for x in xm] + [(W + o * sp, u) for o, u in E[::-1]]; Z = [(zm - (Z1 - Z0) / 2 - o * sp, u) for o, u in E] + [(zm + z, 1.) for z in zs] + [(zm + (Z1 - Z0) / 2 + o * sp, u) for o, u in E[::-1]]; P = []
    for z, v in Z: P.append([(x, ba(max(-W, min(W, x))) + sp * (min(u, v) if min(u, v) < .05 else u * v) * (1 if l else 1 + .07 * math.sin(z * .9 + x * .35) + .06 * math.sin(x * 1.1 + 2 + z * .5)), z) for x, u in X])
    return pelle(np.array(P)[:, ::-1], 'bianco', NEVE)
def ghiaccioli(P0, P1, n, g, lung=.8, r=.07): # icicles along a line
    R = Pz(); P0, P1 = V3(*P0), V3(*P1); c = V3(.66, .80, .95)
    for i in range(n): p = P0 + (P1 - P0) * (i + .2 + .6 * g.random()) / n; l_ = lung * (.35 + .9 * g.random() ** 1.6); rr = r * (.6 + .5 * l_ / lung); R += pelle([[p + V3(rr * math.sin(t), 0, rr * math.cos(t)) for t in np.linspace(0, 2 * PI, 4)][::-1], [p + V3(0, -l_, 0)] * 4][::-1], 'bianco', c)
    return R
trave_ = lambda a, b, s, c, l=False: (lambda d, L: cubo(s, L, s, 'bianco', c, 'XxZz' + ('' if l else 'Yy'), b=0 if l else s * .12).t(mira(a, d)))((V3(*b) - V3(*a)) / np.linalg.norm(V3(*b) - V3(*a)), float(np.linalg.norm(V3(*b) - V3(*a))))
def mira(a, d): # a piece that stands on y = 0 is laid from a along d
    d = V3(*d); z = np.cross(d, (1, 0, 0)) if abs(d[0]) < .9 else np.cross(d, (0, 0, 1)); z /= np.linalg.norm(z); x = np.cross(d, z); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, d, z, V3(*a); return M
def lucina(x, y, z, r=.15, c=BRACE): return pelle([[V3(x, y - r, z)] * 5, [V3(x + r * math.cos(t), y, z - r * math.sin(t)) for t in np.linspace(0, 2 * PI, 5)], [V3(x, y + r, z)] * 5], 'globo', c)
def balconata(x0, x1, y, z, p, l, g, mens=3., neve=True): # a balcony along the front: boards, consoles, the carved railing, snow on the hand rail
    w = x1 - x0; xm = (x0 + x1) / 2; R = cubo(w, .26, p, 'bianco', MIELE2, 'XxYyZ').t(T(xm, y - .26, z + p / 2)); n = max(1, round(w / 2)); q = Pz()
    for i in range(n): q += pelle([[(x0 + w * i / n, y, z + p), (x0 + w * (i + 1) / n, y, z + p)], [(x0 + w * i / n, y + 1.15, z + p), (x0 + w * (i + 1) / n, y + 1.15, z + p)]], 'ringhiera', (1, 1, 1), uv=[(.01, .01), (1.99, .01), (.01, 1.09), (1.99, 1.09)])
    for s, x in ((-1, x0), (1, x1)): A = [(x, y, z), (x, y, z + p)] if s < 0 else [(x, y, z + p), (x, y, z)]; q += pelle([A, [(a, b + 1.15, c) for a, b, c in A]], 'ringhiera', (1, 1, 1), uv=[(.01, .01), (min(1.99, p), .01), (.01, 1.09), (min(1.99, p), 1.09)])
    R += q
    if not l: R += Pz(k for i in range(int(w / mens) + 1) for k in (cubo(.24, .30, p * .92, 'bianco', MIELE, 'XxyZ', b=0).t(T(x0 + .3 + (w - .6) * i / int(w / mens), y - .56, z + p * .46)) + trave_((x0 + .3 + (w - .6) * i / int(w / mens), y - 1.35, z + .05), (x0 + .3 + (w - .6) * i / int(w / mens), y - .50, z + p * .78), .18, MIELE, True)))
    if neve: R += pelle([[(x, y + 1.14 + .16 * math.sin(a) * (1 + .2 * math.sin(x * 1.9)), z + p + .13 * math.cos(a)) for x in np.linspace(x0, x1, 2 if l else max(3, round(w / 1.1)))] for a in np.linspace(0, PI, 3 if l else 5)], 'bianco', NEVE)
    return R
def tetto_legno(W, Z0, Z1, y0, pend, l, travi, davanti=True, c=MIELE): # under the snow: the boards, the great beams that come out of the gable, the edge boards
    R = Pz(); sl = math.hypot(1, pend); L = W * sl; zm, D_ = (Z0 + Z1) / 2, Z1 - Z0
    for s in (-1, 1):
        a = V3(-s / sl, pend / sl, 0); o = V3(s * W, y0 - .10, Z0 if s > 0 else Z1); R += parete('assi', o, (0, 0, s), a, D_, L, 3. if not l else 6., 2.4, MIELE2 * 1.25) if not l else pelle([[o, o + V3(0, 0, s * D_)], [o + a * L, o + a * L + V3(0, 0, s * D_)]], 'bianco', LARI)
        e = V3(s * W, y0 + .10, Z1 + .03); R += pelle([[e + V3(0, -.42, 0), e + a * L + V3(0, -.42, 0)][::-s], [e, e + a * L][::-s]], 'bianco', c) + (Pz() if l else pelle([[e + V3(0, -.42, 0), e + a * L + V3(0, -.42, 0)][::-s], [e + V3(0, -.42, -.18), e + a * L + V3(0, -.42, -.18)][::-s]][::-1], 'bianco', c * .7)) # the edge board
        R += pelle([[(s * W, y0 - .32, Z1), (s * W, y0 - .32, Z0)][::s], [(s * W, y0 + .08, Z1), (s * W, y0 + .08, Z0)][::s]], 'bianco', c)
    if not l:
        for x in travi: y = y0 - .34 + pend * (W - abs(x)); R += cubo(.34, .36, 2.4, 'bianco', c, 'XxyZ', b=.05).t(T(x, y - .20, Z1 - 1.15))
    return R
def baita(l=False, W=7.2, L=6.4, H0=3.3, H1=3.0, pend=.55, sb=2.0, v=0): # a chalet: stone below, larch above, a balcony along the whole front, a great roof full of snow
    g = g0(80 + v); R = Pz(); Hg = H0 + H1; top = lambda x: Hg + (W - abs(x)) * pend; cw = 1.5 if not l else 3.; ch = 1.2 if not l else 2.4; giu = 1.4; F_ = ('finestra', 'finestra_v', 'finestra')[v % 3]; leg = ((1, 1, 1), (1.22, 1.10, 1.0), (.86, .80, .82))[v % 3]
    R += parete('pietre', (-W, -giu, L), (1, 0, 0), (0, 1, 0), 2 * W, H0 + giu, 1.2 if not l else 2.4, 1.2 if not l else 2.4) + parete('assi', (-W, H0, L + .06), (1, 0, 0), (0, 1, 0), 2 * W, 9, cw, ch, leg, lambda x: top(x - W) - H0)
    for s in (-1, 1): R += parete('pietre', (s * W, -giu, L * s), (0, 0, -s), (0, 1, 0), 2 * L, H0 + giu, 2.4, 2.4 if l else 1.2) + parete('assi', (s * (W + .06), H0, L * s), (0, 0, -s), (0, 1, 0), 2 * L, H1, 3., 2.4 if l else 1.2, leg) + Pz(q for z in (-L * .45, L * .45) for y, n in ((.75, F_), (H0 + .55, F_)) for q in quadro(n, 0, y, .09, 1.05).t(RY(s * PI / 2)).t(T(s * (W + .02), 0, z))) # the sides
    xs = (-W * .64, W * .64); R += quadro('porta', 0, 0, L + .10, 1.08) + Pz(q for x in xs for q in quadro(F_, x, .70, L + .09, 1.12)) + quadro('portafinestra', 0, H0 + .10, L + .14, 1.08) + Pz(q for x in xs for q in quadro(F_, x, H0 + .45, L + .14, 1.12))
    yb = Hg + (.55 if W > 5 else .2); R += (quadro('portafinestra', 0, yb, L + .14, 1.0) + Pz(q for x in (-W * .46, W * .46) for q in quadro(F_, x, yb + .15, L + .14, .95))) if W > 5 else quadro('portafinestra', 0, yb, L + .14, .95)
    R += balconata(-W - .3, W + .3, H0 + .10, L, 1.45, l, g) + (balconata(-W * .62, W * .62, yb, L, 1.15, l, g, 2.4) if W > 5 else balconata(-2.1, 2.1, yb, L, 1.1, l, g, 2.))
    WR, yr = W + 1.55, Hg - 1.55 * pend + .22; R += tetto_legno(WR, -L - 1.0, L + sb, yr, pend, l, [s * WR * k for s in (-1, 1) for k in (.92, .50)] + [0]) + coltre(WR + .05, -L - 1.05, L + sb + .05, yr + .05, pend, 1.05, l)
    if not l:
        for s in (-1, 1): R += ghiaccioli((s * (WR + .05), yr - .05, -L), (s * (WR + .05), yr - .05, L + sb), 15, g, .95) + ghiaccioli((s * WR * .96, yr + .02, L + sb + .1), (s * WR * .30, yr + .02 + pend * WR * .66, L + sb + .1), 9, g, .6)
        for s in (-1, 1): # posts at the corners, a pile of wood by the wall, a heap of snow at the foot
            R += cubo(.34, H1 + .3, .34, 'bianco', MIELE, 'XxZz').t(T(s * (W + .02), H0 - .1, L + .02)) + quadro('catasta', s * W * .32, .0, L + .42, 1.0) + cubo(2.3, .05, .5, 'bianco', NEVE, 'Y').t(T(s * W * .32, 1.14, L + .22))
        R += Pz(q for i in range(13) for q in lucina(-W - .2 + (2 * W + .4) * i / 12, H0 - .30, L + 1.50, .11))
    R += cumulo(W + 1.1, L + .10, 3.8, 1.35, l, .62, 5 + v)
    # the chimney
    x, z = W * .42, -L * .2; y = top(x); R += cubo(1.3, 2.9, 1.3, 'bianco', h('#8f8c9c'), 'XxZz').t(T(x, y - .6, z)) + cubo(1.7, .28, 1.7, 'bianco', h('#77788e'), 'XxyZzY').t(T(x, y + 2.3, z)) + (pelle([[(x + 1.0 * math.cos(b) * math.cos(a), y + 2.56 + .55 * math.sin(b), z - 1.0 * math.cos(b) * math.sin(a)) for a in np.linspace(0, 2 * PI, 9)] for b in np.linspace(0, PI / 2, 4)], 'bianco', NEVE) if not l else cubo(1.7, .5, 1.7, 'bianco', NEVE, 'XxZzY').t(T(x, y + 2.56, z)))
    return R
baita_a = lambda l=False: baita(l); baita_b = lambda l=False: baita(l, 4.7, 5.6, 3.3, 5.6, 1.12, 1.6, 1) # the second one is narrow and tall, with a steep roof
def chiesa(l=False): # the little church: a white tower with its clock and bells, a pointed roof full of snow, the nave behind
    g = g0(90); R = Pz(); BI_ = h('#f0ecf3'); w = 3.1; H = 19.; cu = lambda w, hh, d, c, f='XxZz', b=0: cubo(w, hh, d, 'bianco', c, f, b=b)
    for a in range(4): # four faces in rows, so that the shade has where to lie
        n = 3 if l else 9; M = RY(a * PI / 2); R += pelle([[(x, -1.5 + (H + 1.5) * j / n, w) for x in (-w, 0, w)] for j in range(n + 1)], 'bianco', BI_).t(M)
        if a in (0, 1, 3): R += quadro('orologio', 0, H - 4.6, w + .06, 1.25).t(M)
        R += parete('pietre', (-w - .12, -1.5, w + .14), (1, 0, 0), (0, 1, 0), 2 * w + .24, 4.3, 2.4, 2.4).t(M) + (quadro('porta', 0, .1, w + .26, 1.15).t(M) if a == 0 else Pz())
        for yy in (6.6, 10.2): A_ = [(x, yy + 1.5 + math.sqrt(max(0, .1225 - x * x))) for x in np.linspace(-.35, .35, 3 if l else 5)]; R += pelle([[(x, yy, w + .05) for x, _ in A_], [(x, b, w + .05) for x, b in A_]], 'globo', BRACE * .8).t(M)
        for s in (-1, 1): R += (Pz() if l else cu(.55, H + 1.4, .22, h('#b9b5c6'), 'XxZ', .0).t(T(s * (w - .25), -1.5, w + .06)).t(M))
        y = H + .35; A = [(x, y + 1.9 + math.sqrt(max(0, 1.05 ** 2 - x * x))) for x in np.linspace(-1.05, 1.05, 3 if l else 7)]; R += pelle([[(x, y + .2, w - .12) for x, _ in A], [(x, b, w - .12) for x, b in A]], 'globo', BRACE * .62).t(M) # the belfry, lit from inside
        R += pelle([[(-w, y - .35, w - .2), (-1.05, y - .35, w - .2)], [(-w, y + 4.1, w - .2), (-1.05, y + 4.1, w - .2)]], 'bianco', BI_).t(M) + pelle([[(1.05, y - .35, w - .2), (w, y - .35, w - .2)], [(1.05, y + 4.1, w - .2), (w, y + 4.1, w - .2)]], 'bianco', BI_).t(M) + pelle([[(x, b, w - .2) for x, b in A], [(x, y + 4.1, w - .2) for x, _ in A]], 'bianco', BI_).t(M)
    R += cu(2 * w + .9, .45, 2 * w + .9, h('#b9b5c6'), 'XxYyZz', 0 if l else .08).t(T(0, H - .1, 0)) + cu(2 * w + 1.1, .5, 2 * w + 1.1, h('#b9b5c6'), 'XxYyZz', 0 if l else .1).t(T(0, H + 4.4, 0))
    if not l: R += tornio([(.0, 0), (.62, .05), (.55, .35), (.36, .75), (.30, 1.05), (.05, 1.25)][::1], 10, 'bianco', ORO * .8).t(T(0, H + 1.25, w - .75)) + Pz(q for k in range(4) for q in sbuffetto(w + .45, H + .35, w + .32).t(RY(k * PI / 2)))
    n = 8; yt = H + 4.9; pr = [(w * 1.42, 0), (w * 1.18, 1.0), (w * .86, 2.7), (w * .46, 7.2), (.10, 13.2)]; a0 = PI / 8
    for i in range(n): # the spire: shingles in the lee, snow where the wind has thrown it
        a, b = a0 + i * 2 * PI / n, a0 + (i + 1) * 2 * PI / n
        for (r0, y0), (r1, y1) in zip(pr, pr[1:]): q = [[(r0 * math.sin(a), yt + y0, r0 * math.cos(a)), (r0 * math.sin(b), yt + y0, r0 * math.cos(b))], [(r1 * math.sin(a), yt + y1, r1 * math.cos(a)), (r1 * math.sin(b), yt + y1, r1 * math.cos(b))]]; d = min(1.9, 2 * r0 * math.sin(PI / n)); R += pelle(q, 'scandole', (1, 1, 1), uv=[(.05, .05), (.05 + d, .05), (.05, min(1.95, .05 + y1 - y0)), (.05 + d * r1 / r0, min(1.95, .05 + y1 - y0))]) if i % 2 and y0 > .5 else pelle(q, 'bianco', NEVE)
    R += tubo([(0, yt + 13, 0), (0, yt + 15.2, 0)], .07, 5, 'bianco', ORO) + sfera(.30, 8 if not l else 5, 6 if not l else 3, 'bianco', ORO).t(T(0, yt + 13.6, 0))
    if not l: # a cockatiel of gold turns on the top
        q = [(-1.3, .55), (-.5, .62), (.1, .78), (.45, 1.15), (.35, 1.75), (.62, 1.42), (.80, 1.25), (1.0, 1.05), (.80, .95), (.72, .65), (.45, .30), (-.1, .18), (-.5, .35)]; M = T(0, yt + 14.9, 0) @ S(.95); R += poligono([(x, y, .05) for x, y in q][::-1], 'bianco', ORO).t(M) + poligono([(x, y, -.05) for x, y in q], 'bianco', ORO * .9).t(M)
    zn, L_, Wn, Hn, p = -w, 15., 5.4, 7.2, 1.0 # the nave
    for s in (-1, 1): R += pelle([[(s * Wn, y, zn - L_ * u) for u in ((0, .5, 1) if s > 0 else (1, .5, 0))] for y in (-1.5, 1., 4., Hn)], 'bianco', BI_) + pelle([[(s * w, y, zn) if s > 0 else (-Wn, y, zn), (Wn, y, zn) if s > 0 else (-w, y, zn)] for y in (-1.5, 2., Hn)], 'bianco', BI_)
    for s in (-1, 1):
        for k in range(1, 4): z = zn - L_ * (k - .5) / 3; A = [(x, 4.4 + math.sqrt(max(0, .8 - x * x))) for x in np.linspace(-.894, .894, 3 if l else 6)]; R += (pelle([[(x, 2.0, .05) for x, _ in A], [(x, b, .05) for x, b in A]], 'globo', BRACE * .75)).t(RY(s * PI / 2)).t(T(s * Wn, 0, z))
    R += pelle([[(-Wn, Hn, zn + .02), (-w, Hn, zn + .02)], [(-w, Hn + (Wn - w) * p, zn + .02), (-w, Hn + (Wn - w) * p, zn + .02)]], 'bianco', BI_) + pelle([[(w, Hn, zn + .02), (Wn, Hn, zn + .02)], [(w, Hn + (Wn - w) * p, zn + .02), (w, Hn + (Wn - w) * p, zn + .02)]], 'bianco', BI_)
    return R + coltre(Wn + .9, zn - L_ - .5, zn + .5, Hn - .7, p, .80, l, 4, 2, .6)
def sbuffetto(W, y, z): return pelle([[(x, y + .30 * math.sin(a) ** .8, z + .28 * math.cos(a)) for x in np.linspace(-W, W, 5)] for a in np.linspace(0, PI, 4)], 'bianco', NEVE)
def abete(l=False): # what makes the great fir of the village a feast: a warm light on the tips of its branches, a star. The tree is one of the wood (firs of paesaggi.js, the third kind), 2.6 times as big: 25 m
    R = Pz(); K_ = 2.6; M = T(0, 25.2, 0)
    for i in range(9):
        t = i / 9; r = ((1 - t) ** .85 * 2.36 + .22) * K_; y = (1.5 + 8.3 * t - (2.1 - .7 * t) / 2) * K_ - .45; m = (7 if l else 13) - int((4 if l else 8) * t)
        for k in range(m): a = (k + .5 * (i % 2)) * 2 * PI / m; R += lucina(r * math.sin(a), y, r * math.cos(a), .34 if l else .25, (BRACE, V3(1., .60, .34), V3(1., .88, .62))[(i * 5 + k) % 3])
    p = [(math.sin(k * PI / 5) * (1.8 if k % 2 == 0 else .76), math.cos(k * PI / 5) * (1.8 if k % 2 == 0 else .76)) for k in range(10)]
    for s in (1, -1): R += Pz(q for k in range(10) for q in pelle([[(0, 0, s * .45), (0, 0, s * .45)], [(*p[k], 0), (*p[(k + 1) % 10], 0)][::s]], 'globo', V3(1., .84, .42) * (1 if k % 2 else .80)).t(M))
    return R
vers_ = lambda v: v / np.linalg.norm(v)
def lanterna(l=False): # a post with a lantern hanging from its arm, a cap of snow
    R = cubo(.26, 4.9, .26, 'bianco', LARI, 'XxZz' + ('' if l else 'Y'), b=0 if l else .04).t(T(0, -.5, 0)) + trave_((0, 3.9, 0), (0, 4.15, 1.25), .16, LARI, l); z, y = 1.12, 2.92
    if not l: R += trave_((0, 3.0, .08), (0, 3.98, .80), .11, LARI, True) + cubo(.05, .32, .05, 'bianco', FER, 'XxZz').t(T(0, 3.80, z))
    R += tornio([(.20, 0), (.33, .06), (.36, .62), (.33, .66)], 4 if l else 6, 'globo', BRACE).t(T(0, y, z)) + tornio([(.46, .64), (.30, .82), (.06, .95)], 4 if l else 6, 'bianco', FER).t(T(0, y, z)) + tornio([(.10, -.10), (.28, -.04), (.28, .04)], 4 if l else 6, 'bianco', FER).t(T(0, y, z))
    if not l: R += Pz(q for k in range(6) for q in tubo([(.345 * math.sin(k * PI / 3), y + .02, z + .345 * math.cos(k * PI / 3)), (.375 * math.sin(k * PI / 3), y + .64, z + .375 * math.cos(k * PI / 3))], .022, 3, 'bianco', FER, False))
    R += tornio([(.47, .66), (.44, .84), (.26, 1.02), (.02, 1.08)], 4 if l else 8, 'bianco', NEVE, 180).t(T(0, y, z)) + tornio([(.24, 4.36), (.25, 4.56), (.14, 4.72), (.01, 4.76)], 4 if l else 7, 'bianco', NEVE, 180) + tornio([(.95, -.3), (.62, .12), (.16, .34)], 5 if l else 9, 'bianco', NEVE, 180)
    return R
def casaporta(l=False): # the post office of the mountains, astride the road: two piers of stone, an arch of timber 32 m wide, two floors of larch with their balconies, the clock, the sign with the envelope, a great white roof
    g = g0(97); R = Pz(); HW, PI_, Z = 16.0, 23.4, 5.2; ym, al = 8.6, 4.2; arco = lambda x: ym + al * math.sqrt(max(0, 1 - (x / HW) ** 2)); n = 8 if l else 20; A = np.array([(-HW * math.cos(t), ym + al * math.sin(t)) for t in np.linspace(0, PI, n + 1)]); Y1, Y2 = 13.5, 18.2; W = 24.6; pend = .50; top = lambda x: Y2 + (W - abs(x)) * pend
    for s in (-1, 1): # the piers
        x0 = HW if s > 0 else -PI_; L_ = PI_ - HW; c = 1.2 if not l else 2.4; R += parete('pietre', (x0, -2.4, Z), (1, 0, 0), (0, 1, 0), L_, 2.4 + Y1, c, c if not l else 2.4) + parete('pietre', (s * HW, -2.4, Z if s < 0 else -Z), (0, 0, -1 if s < 0 else 1), (0, 1, 0), 2 * Z, ym + 2.4, 2.4, 2.4 if l else 1.2)
        R += parete('pietre', (s * PI_, -2.4, -Z if s < 0 else Z), (0, 0, 1 if s < 0 else -1), (0, 1, 0), 2 * Z, 2.4 + Y1, 2.4, 2.4) + quadro('porta', s * 19.7, .6, Z + .10, 1.35) + quadro('finestra', s * 19.7, 6.6, Z + .10, 1.5)
        if not l:
            R += Pz(q for i in range(13) for xx in (HW + .02, PI_ - .02) for q in cubo(.95 - .28 * (i % 2), .98, .5, 'bianco', h('#a19eb0') * (.94 + .04 * (i % 3)), 'XxYyZ', b=.05).t(T(s * (xx + (.36 - .14 * (i % 2)) * (1 if xx < 20 else -1)), -.6 + i * 1.08, Z + .02))) # the corner stones
            R += tornio([(2.6, -.9), (2.2, .2), (1.3, .95), (.1, 1.25)], 10, 'bianco', NEVE, 180).t(S(1.25, 1, .7)).t(T(s * 22.3, .6, Z + .9)) + trave_((s * 17.1, 6.4, Z), (s * 17.1, 6.7, Z + 1.7), .2, LARI) + tornio([(.28, 0), (.46, .08), (.50, .86), (.46, .92)], 6, 'globo', BRACE).t(T(s * 17.1, 5.0, Z + 1.5)) + tornio([(.64, .90), (.42, 1.14), (.08, 1.32)], 6, 'bianco', NEVE).t(T(s * 17.1, 5.0, Z + 1.5)) + tubo([(s * 17.1, 6.3, Z + 1.5), (s * 17.1, 6.7, Z + 1.5)], .05, 4, 'bianco', FER)
    X = np.concatenate([[-HW], A[:, 0], [HW]]); q = A # the wall over the arch, its underside
    R += pelle([[(x, y, Z) for x, y in q], [(x, max(y, (y + Y1) / 2), Z) for x, y in q], [(x, Y1, Z) for x, y in q]], 'bianco', LARI) + pelle([[(x, y, -Z) for x, y in q], [(x, y, 0) for x, y in q], [(x, y, Z) for x, y in q]], 'bianco', MIELE2 * .9)
    if not l: # the arch of timber: two curved beams with their pegs, struts that open like a fan
        for r0, r1, z, c in ((.02, 1.05, .42, MIELE), (1.35, 1.85, .28, MIELE2)):
            E = lambda r: [(x * (HW + r) / HW, ym + (y - ym) * (al + r) / al) for x, y in A]; a, b = E(r0), E(r1); R += pelle([[(x, y, Z + z) for x, y in a], [(x, y, Z + z) for x, y in b]], 'bianco', c) + pelle([[(x, y, Z) for x, y in a], [(x, y, Z + z) for x, y in a]], 'bianco', c * .8) + pelle([[(x, y, Z + z) for x, y in b], [(x, y, Z) for x, y in b]], 'bianco', c)
        R += Pz(q for t in np.linspace(.10, PI - .10, 17) for q in cubo(.34, .34, .20, 'bianco', ORO * .9, 'XxYyZ', b=.05).t(T(-(HW + .53) * math.cos(t), ym + (al + .53) * math.sin(t) - .17, Z + .50)))
        R += Pz(q for i in range(25) for q in lucina(-(HW - .10) * math.cos(i * PI / 24), ym + (al - .12) * math.sin(i * PI / 24), Z + .62, .16))
    R += parete('assi', (-W, Y1, Z + .1), (1, 0, 0), (0, 1, 0), 2 * W, 20, 3. if l else 1.5, 2.4 if l else 1.2, (1, 1, 1), lambda x: top(x - W) - Y1)
    for s in (-1, 1): R += parete('assi', (s * W, Y1, (Z + .1) * s), (0, 0, -s), (0, 1, 0), 2 * Z + .1, Y2 - Y1, 3., 2.4, (1, 1, 1)) + pelle([[(s * PI_, Y1, s * Z), (s * PI_, Y1, -s * Z)], [(s * W, Y1, s * Z), (s * W, Y1, -s * Z)]][::-1], 'bianco', MIELE2 * .7) + Pz(q for z in (-2.5, 2.5) for q in quadro('finestra', 0, Y1 + .8, .09, 1.3).t(RY(s * PI / 2)).t(T(s * W, 0, z)))
    R += Pz(q for i in range(8) for q in (quadro('finestra', -21 + i * 6, Y1 + .95, Z + .18, 1.5) if i not in (3, 4) else quadro('portafinestra', -21 + i * 6, Y1 + .30, Z + .18, 1.45))) + balconata(-W - .2, W + .2, Y1 + .25, Z + .1, 1.9, l, g, 3.5)
    y = Y2 + .9; R += Pz(q for x in (-12.5, -7.2, 7.2, 12.5) for q in quadro('finestra_v', x, y + .25, Z + .18, 1.5)) + quadro('portafinestra', -2.3, y, Z + .18, 1.45) + quadro('portafinestra', 2.3, y, Z + .18, 1.45) + balconata(-9.9, 9.9, y, Z + .1, 1.6, l, g, 3.3) + quadro('orologio', 0, y + 4.7, Z + .22, 1.55)
    R += quadro('insegna', 0, Y1 - .55, Z + 2.35, 2.2) + (Pz() if l else pelle([[(x, Y1 + 3.72 + .30 * math.sin(a), Z + 2.25 + .2 * math.cos(a)) for x in np.linspace(-3.3, 3.3, 6)] for a in np.linspace(0, PI, 4)], 'bianco', NEVE))
    WR = W + 2.3; yr = Y2 - 2.3 * pend + .3; R += tetto_legno(WR, -Z - 1, Z + 2.9, yr, pend, l, [s * WR * k for s in (-1, 1) for k in (.94, .70, .46, .22)] + [0]) + coltre(WR + .1, -Z - 1.1, Z + 3.0, yr + .05, pend, 1.55, l, 9, 3, 1.3)
    if not l:
        for s in (-1, 1): R += ghiaccioli((s * WR * .98, yr, Z + 3.0), (s * WR * .20, yr + pend * WR * .78, Z + 3.0), 26, g, 1.25, .11) + ghiaccioli((s * (WR + .1), yr - .05, -Z), (s * (WR + .1), yr - .05, Z + 3), 9, g, 1.5, .12) + Pz(q for i in range(17) for q in lucina(s * WR * (.97 - .90 * i / 16), yr - .42 + pend * WR * (.03 + .90 * i / 16), Z + 2.98, .14))
        for s in (-1, 1): x, z = s * 15.5, -1.; yc = top(x); R += cubo(2.0, 4.6, 2.0, 'bianco', h('#8f8c9c'), 'XxZz').t(T(x, yc - .6, z)) + cubo(2.5, .4, 2.5, 'bianco', h('#77788e'), 'XxyZzY').t(T(x, yc + 4.0, z)) + pelle([[(x + 1.45 * math.cos(b) * math.cos(a), yc + 4.36 + .75 * math.sin(b), z - 1.45 * math.cos(b) * math.sin(a)) for a in np.linspace(0, 2 * PI, 10)] for b in np.linspace(0, PI / 2, 4)], 'bianco', NEVE)
    return R
FARI = dict(chiesa=[((s * 17, -3, z), .95, 17.) for s in (-1, 1) for z in (17, -17)] + [((0, -3, 22), .8, 19.), ((0, 27, 13), .45, 11.)] + [((s * 13, 17, z), .5, 15.) for s in (-1, 1) for z in (13, -13)], casaporta=[((s * 20, -2, 20), .55, 16.) for s in (-1, 1)])
FORME = dict(baita_a=baita_a, baita_b=baita_b, chiesa=chiesa, abete=abete, lanterna=lanterna, casaporta=casaporta)
if __name__ == '__main__':
    lavora({}, TOPPE, D_T, 'spec_case')
    if not SOLO or 'forme' in SOLO:
        X = {}; PR = os.environ.get('PRIMA'); X.update(np.load(PR, allow_pickle=True)) if PR and os.path.exists(PR) else None
        for n, f in FORME.items():
            if os.environ.get('QUALI') and n not in os.environ['QUALI'].split(','): continue
            for l in (False, True): pz = f(l); q = forma(pz, .30, 4.); q['W'] = calore(pz, q, fari=FARI.get(n, ())); c0 = np.concatenate([p.c for p in pz]); r_ = q['K'] == 'ramo'; q['C'][r_] = c0[r_] * (.42 + .58 * q['C'][r_] / np.maximum(c0[r_], 1e-6)); k = n + ('_l' if l else ''); X.update({f'{k}.{a}': b for a, b in q.items()}); dice(k, len(q['I']), 'triangles', len(q['P']), 'points', q['P'].min(0).round(2), q['P'].max(0).round(2))
        np.savez(os.path.join(OUT, 'forme_case.npz'), **X)
