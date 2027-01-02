"""Il VULCANO (pista 98, game/terranera.js): la gola delle canne d'organo, 2716-3000 m. Stessi attrezzi della gola del Gran Tour (giro_basalto.py): colonne a cinque o sei lati, a gradini, spezzate dove cade la lava.
  c1 c2 c3 c4   quattro pezzi di parete, 36 m l'uno, che si usano piu' volte (il gioco li rispecchia da solo)
  ponte         l'arco di colonne a cavallo della strada, 2872 m: le canne spezzate pendono dalla volta
  organo        la parete che chiude la curva, 2872-3004 m, costruita sulla strada vera (strada.json: metro, x, z, direzione, altezza) attorno al metro S0, con la cascata grande
  braciere      una corona di colonne con il fuoco in grembo (viale dei bracieri, 3430-3690 m): il fronte e' +z, sta dritto, lo gira il gioco
  lava_<nome>   la lava che cade davanti a ognuna
  blender --background --python terranera_gola.py -- cartella strada.json [only=c1,ponte]      scrive basalto_<nome>.npz; poi art/terranera_pacco.py"""
import os; _g = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'giro_basalto.py'), encoding='utf-8').read(); _g = _g[:_g.index('# ---------------- the pieces')].replace("n = 'lava_' + nome[0]", "n = 'lava_' + nome").replace('def fai(nome, alto, piano, colate, occhi, curva=None, piega=None):', 'def fai(nome, alto, piano, colate, occhi, curva=None, piega=None, dietro=True, fuoco=lambda x: True):').replace("'canne_' + nome if nome != 'organo' else nome", "nome").replace('fondale(ms, min(xs) + 1, max(xs) - 1, alto, colate);', '(fondale(ms, min(xs) + 1, max(xs) - 1, alto, colate) if dietro is True else dietro(ms) if dietro else None);').replace('ok[-1] = True;', 'ok[-1] = ok[-1] or bool(dietro);').replace('for x in np.arange(min(xs), max(xs), 3.4)]', 'for x in np.arange(min(xs), max(xs), 3.4) if fuoco(x)]').replace('f0, f1 = y0 - (0 if e0 else .2), y1 + (0 if e1 else .2)', 'f0, f1 = y0 - (0 if e0 else .2), y1 + (0 if e1 else .2 if y1 < 4.5 else .85)').replace('p = p + n * .05; O = Vector(p)', 'p = p + n * (.05 if ms.K[k][1] == 0 else .52 if ms.K[k][1] == 2 else .12); O = Vector(p)').replace('for b in (.985, .5, .15, .85, .32, .68, .03) for a in (.06, .5, .94)]', 'for b in (.985, .5, .15, .85, .32, .68, .03, .07, .24) for a in (.03, .25, .5, .75, .97)]'); _g = _g.replace('fuochi = []; LV = []', 'fuochi = list(FUOCHI_); LV = []').replace('LV.append(colata(*c[:3], **(c[3] if len(c) > 3 else {})))', 'LV.append(c() if callable(c) else colata(*c[:3], **(c[3] if len(c) > 3 else {})))'); FUOCHI_, LUME_ = [], (.95, 3.4); _g = _g.replace('(*p, .95, 3.4)', '(*p, *LUME_)'); exec(compile(_g, 'giro_basalto.py', 'exec'))
vuoi = lambda n: SOLO is None or n in SOLO
def piega_(P, k=.0017, v=.008, L=18.): P = P.copy(); y = np.clip(P[:, 1], 0, 60); P[:, 2] += k * y * y; P[:, 0] += v * y * P[:, 0] / L; return P # the wall leans over the road and opens like a fan
OCCHI = [(x, y, z) for x in range(-108, 109, 9) for y, z in ((2.6, 15), (6.5, 19), (4.0, 26))] + [(x, y + .16 * abs(x) * (x < 0), z) for x in range(-126, 57, 14) for y, z in ((0., 42), (3., 70), (-3., 100))]
if vuoi('c1'): # a fall between two towers
    A_ = linea([(-20, 18), (-15, 26), (-12, 29), (-8, 24), (-3, 18.5), (2.5, 18), (6, 23), (10.5, 33), (13.5, 33), (20, 20)])
    fai('c1', A_, parete(-18, 18, 107, A_, lambda x: .1 + 1.4 * picco((x - 11.5) / 8) + 1.1 * picco((x + 12.) / 7) - .6, [(.2, 4.0, 15.5)]), [(.2, 2.6, 14.8)], OCCHI, piega=piega_)
if vuoi('c2'): # the pipes of an organ: three towers, the middle one the tallest
    A_ = linea([(-20, 14), (-14, 23), (-11.5, 23), (-7.5, 15), (-3, 30), (0, 35), (3, 30), (7.5, 14.5), (11.5, 21), (14, 21), (20, 13)])
    fai('c2', A_, parete(-18, 18, 117, A_, lambda x: .0 + 1.9 * picco(x / 7) + 1.1 * picco((x - 12.5) / 5) + 1.1 * picco((x + 12.5) / 5) - .6, []), [], OCCHI, piega=piega_)
if vuoi('c3'): # broken: where the sky comes in
    A_ = linea([(-20, 20), (-15, 27), (-12, 26), (-6, 14), (0, 9.5), (5, 10.5), (10, 15), (14, 25), (17, 27), (20, 20)])
    fai('c3', A_, parete(-18, 18, 127, A_, lambda x: .4 + 1.3 * picco((x - 15.) / 6) + 1.2 * picco((x + 13.5) / 7) - .6, [(-.4, 2.6, 7.6)], 1.15), [(-.4, 1.7, 7.0)], OCCHI, piega=piega_)
if vuoi('c4'): # two falls and a tower between them
    A_ = linea([(-20, 22), (-15, 17), (-10.5, 16.5), (-6, 26), (-1, 33), (2, 33), (7, 25), (11, 16), (15, 15.5), (20, 21)])
    fai('c4', A_, parete(-18, 18, 137, A_, lambda x: .0 + 1.9 * picco(x / 8) + .6 * picco((x - 18) / 4) - .5, [(-12.2, 2.9, 13.6), (12.8, 2.7, 12.6)]), [(-12.2, 1.9, 13.), (12.8, 1.75, 12.)], OCCHI, piega=piega_)
if vuoi('ponte'): # the bridge: columns that hang from a vault, 35 m wide and 16 high
    HW, YI, AL = 17.9, 4.6, 12.4; A_ = linea([(-40, 24), (-33, 33), (-28, 37), (-24, 35), (-17, 28), (-8, 24.5), (0, 23), (7, 25), (16, 29), (23, 36), (27, 38.5), (33, 33), (40, 23)]); nodi, angoli = reticolo(-39, 39, -7.6, 7.2, R, 147, .17); TR = {}
    for (i, k), (x, z) in nodi.items():
        r1, r2, r3 = (caso(i, k, 147, q) for q in (21, 22, 23)); q = lambda h, p=PASSO: round(h / p) * p; ti = lambda a, n: (a * (caso(i, k, n) - .5), a * (caso(i, k, n + 1) - .5)); ax = abs(x); f = 4.9 + 1.9 * sm(22, 30, ax) + .8 * (r3 - .5) # the front
        H = q(A_(x) - .55 * max(0, z - 1) + 2.1 * (r1 - .5) + (1.7 if r2 > .88 else 0) - (1.4 if r2 < .10 else 0)) + .12 * r3
        if z > f: # steps at the foot of the piers
            h = (.35 + 3.0 * math.exp(-(z - f) / 1.5) * (.35 + r1) + .8 * r2 * r2)
            if ax > HW + .9 and h > .62: TR[i, k] = [[-4.5, q(h, .31) + .04 * r3, ti(.12, 41), (0, 0)]]
            continue
        if ax < HW + .6: # it hangs: shorter towards the middle, each broken at its own height
            yi = YI + AL * math.sqrt(max(0., 1 - (min(ax, HW) / (HW + .7)) ** 2)) + 1.9 * (r2 - .35) + .25 * max(0, -z) * .4; TR[i, k] = [[q(max(yi, 5.2), .31), H, ti(.10, 45), ti(.16, 47)]]
        else: TR[i, k] = [[-4.5, H, ti(.10, 43), (0, 0)]]
    def volta(ms): # a dark sheet inside the vault: no sky between one broken end and the next
        X = np.linspace(-HW - 1, HW + 1, 15); pts = [(x, YI + AL * math.sqrt(max(0., 1 - (min(abs(x), HW) / (HW + .7)) ** 2)) + 2.1, z) for x in X for z in (-7.2, 4.4)]; ms.faccia(pts, [(0, -1, 0)] * len(pts), [(.2, p[1]) for p in pts], .1, 2, [t for j in range(len(X) - 1) for t in ((j * 2, j * 2 + 2, j * 2 + 3), (j * 2, j * 2 + 3, j * 2 + 1))])
    EY = [(x, .1625 * z + y, z) for z in (5, 9, 14, 20, 28, 38, 50, 64, 80, 100, 124, 150) for x in (-8, 0, 8) for y in (2.6, 7.2)] + [(x, y, z) for z in (-4, 0) for x in (-8, 0, 8) for y in (2.6, 7.)]
    fai('ponte', A_, (nodi, angoli, TR), [], EY, None, lambda P: P, volta, lambda x: abs(x) > 18.5)
if vuoi('organo'):
    S0 = 2936.; T = np.array(json.load(open(STR)), float); T = T[(T[:, 0] > 2600) & (T[:, 0] < 3300)]; U0 = 19.6; it = lambda s, j: np.interp(s, T[:, 0], T[:, j]); rho = np.cumsum(np.concatenate([[0], np.diff(T[:, 0]) * (1 + U0 * np.diff(T[:, 3]) / np.diff(T[:, 0]))])); rho -= np.interp(S0, T[:, 0], rho)
    SEG = -1. # the wall stands on the LEFT (u > 0), the road bends to the right: outside the bend it is longer than the middle of the road
    rho = np.cumsum(np.concatenate([[0], np.diff(T[:, 0]) * (1 + SEG * U0 * np.diff(T[:, 3]) / np.diff(T[:, 0]))])); rho -= np.interp(S0, T[:, 0], rho)
    o = [it(S0, j) for j in range(5)]; h0 = o[3]; co, si = math.cos(h0), math.sin(h0)
    def strada(s, u, y=0.): # (metre, to the side, above the road) in the axes of the piece: the piece is turned by h0 + pi: +x = to the right of the road, +z = towards who arrives
        x, z, h = it(s, 1) + np.cos(it(s, 3)) * u - o[1], it(s, 2) - np.sin(it(s, 3)) * u - o[2], it(s, 4) - o[4] + y; return np.stack([-(x * co - z * si), h, -(x * si + z * co)], -1)
    def curva(P, N=None): # x: metres along the wall, the MORE the NEARER (so that the front, +z, looks at the road from the left side); z: towards the road
        s = np.interp(-P[:, 0], rho, T[:, 0]); Q = strada(s, U0 - P[:, 2], P[:, 1])
        if N is None: return Q, None
        a = it(s, 3) - h0; fx, fz = N[:, 0], N[:, 2]; av = np.stack([np.sin(a), 0 * a, np.cos(a)], 1); la = np.stack([np.cos(a), 0 * a, -np.sin(a)], 1); return Q, av * fx[:, None] + la * fz[:, None] + np.stack([0 * a, N[:, 1], 0 * a], 1)
    PIANO = lambda p: float(it(S0 - p[2], 4) - o[4]); X = lambda s: -float(np.interp(s, T[:, 0], rho)); a_, b_ = X(3002.), X(2872.); dice('organo: da', round(a_, 1), 'a', round(b_, 1)); c1, c2, c3 = X(2948), X(2902), X(2984)
    O_ = linea(sorted((X(s), h) for s, h in ((2868, 16), (2882, 26), (2886, 26), (2897, 17), (2904, 15.5), (2915, 25), (2928, 34.5), (2932, 35), (2940, 25), (2948, 22), (2956, 25), (2963, 33.5), (2967, 34), (2976, 24), (2984, 15), (2992, 12), (2999, 6), (3004, 3))))
    fai('organo', O_, parete(a_, b_, 157, O_, lambda x: -.5 + 1.7 * picco((x - X(2930)) / 11) + 1.7 * picco((x - X(2965)) / 10) + 1.1 * picco((x - X(2884)) / 9), [(c1, 7.0, 18.0), (c2, 3.3, 11.5), (c3, 3.3, 10.5)]), [(c1, 5.2, 17.0, dict(n=6, m=20)), (c2, 2.1, 10.9), (c3, 2.1, 9.8)], [strada(s, u, y).tolist() for s in np.arange(2760., 3000., 7.) for u in (-7., 0., 7.) for y in (2.6, 7.)], curva, lambda P: np.stack([P[:, 0], P[:, 1], P[:, 2] + .0015 * np.clip(P[:, 1], 0, 60) ** 2], 1))
if vuoi('braciere'): # a crown of columns with the fire in its lap: lava comes up in the middle and runs over between the front ones. Tall behind, low in front; it opens like a flower
    R = .98; nodi, angoli = reticolo(-5.4, 5.4, -5.2, 5.6, R, 163, .15); TR = {}; q = lambda h, p=.31: round(h / p) * p
    for (i, k), (x, z) in nodi.items():
        d, a = math.hypot(x, z), abs(math.atan2(x, z)); r1, r2, r3 = (caso(i, k, 163, j) for j in (21, 22, 23)); ti = lambda w, n: (w * (caso(i, k, n) - .5), w * (caso(i, k, n + 1) - .5)); dietro_ = float(sm(.7, 2.9, a))
        if d < .9: H = 3.9
        elif d < 2.5: H = (3.1 if a < .75 else 4.9 + 3.3 * dietro_ + 1.3 * (r1 - .5))
        elif d < 4.2: H = .55 + .9 * r1 + 4.6 * dietro_ ** 1.3 + 2.2 * (r2 - .35) * dietro_
        elif d < 5.3 and r3 > .35: H = .35 + .8 * r1 + 1.9 * dietro_ * r2
        else: continue
        if d > 2.5 and a < .42: continue # the way of the lava
        TR[i, k] = [[-2.6, q(H) + .05 * r3, ti(.13 if d > .9 else .02, 43), (0, 0)]]
    def versa(n=6, m=16): # the lava: a pool in the lap, then over the edge and down, and a puddle at the foot
        A = np.array([(4.22, -1.35, .9), (4.28, -.5, 1.45), (4.26, .45, 1.3), (4.10, 1.10, .78), (3.62, 1.75, .60), (3.42, 2.45, .58), (3.00, 2.86, .56), (1.9, 3.04, .56), (.95, 3.2, .66), (.34, 3.55, .95), (.06, 4.2, 1.4), (-.12, 5.3, 1.9)]); d = np.concatenate([[0], np.cumsum(np.hypot(np.diff(A[:, 0]), np.diff(A[:, 1])))]); s = np.linspace(0, d[-1], m + 1); y, z, k = (np.interp(s, d, A[:, j]) for j in range(3)); P, U, C, I = [], [], [], []; tau = np.concatenate([[0], np.cumsum(np.diff(s) / (.7 + 2.6 * np.array([float(sm(.3, 1.2, abs(v))) for v in np.diff(y) / np.diff(s)])))])
        for j in range(m + 1):
            for i in range(n + 1): e = i / n * 2 - 1; giu = float(sm(1.2, -.1, y[j])); P.append((e * k[j], y[j] - .10 * e * e, z[j] + (.24 * (1 - e * e) if 2.5 < z[j] < 3.5 else 0))); U.append((i / n, tau[j])); C.append((min(1., .60 + .4 * s[j] / d[-1]) * (1 - .6 * giu), 1 - giu, .5, 1.))
        for j in range(m):
            for i in range(n): a = j * (n + 1) + i; I += [(a, a + n + 1, a + n + 2), (a, a + n + 2, a + 1)]
        return np.array(P), np.array(U), np.array(C), np.array(I)
    def anima(ms): # two dark pipes inside the crown: no blade of light between one column and the next, in its shadow
        pts, n, u, tri = [], [], [], []
        for r, H in ((1.75, lambda a, e: 2.7 if a < .75 else 4.3 + 3.3 * e), (3.3, lambda a, e: .2 + max(0., 4.6 * e ** 1.3 - .8 * e - .3))):
            k = len(pts)
            for j in range(15): a = -math.pi + j * math.pi / 7; x, z = r * math.sin(a), r * math.cos(a); pts += [(x, -2.4, z), (x, H(abs(a), float(sm(.7, 2.9, abs(a)))), z)]; n += [(x / r, 0, z / r)] * 2; u += [(.5, 0.), (.5, 2.)]
            tri += [t for j in range(14) for t in ((k + j * 2, k + j * 2 + 2, k + j * 2 + 3), (k + j * 2, k + j * 2 + 3, k + j * 2 + 1))]
        ms.faccia(pts, n, u, .1, 0, tri)
    LUME_ = (.50, 1.5); FUOCHI_ = [(0, 4.9, .1, .76, 2.0), (0, 7.2, -.1, .54, 2.6)]; EY = [(d * math.sin(a), y, d * math.cos(a)) for d in (15, 26, 48, 100) for a in (-.95, -.6, -.3, 0, .3, .6, .95) for y in (1.5, 4.5, 8.)]
    def corona_(P): P = P.copy(); y = np.clip(P[:, 1], 0, 20); P[:, 0] *= 1 + .020 * y; P[:, 2] = P[:, 2] * (1 + .016 * y) - .012 * y * y * (P[:, 2] < 1.); return P
    fai('braciere', lambda x: 8., (nodi, angoli, TR), [versa], EY, None, corona_, anima, lambda x: False); FUOCHI_, LUME_ = [], (.95, 3.4)
dice('fatto')
