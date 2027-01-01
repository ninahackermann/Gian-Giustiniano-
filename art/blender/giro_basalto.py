"""Il VULCANO del Gran Tour (pista 92, game/giro.js): la gola di basalto. Colonne a cinque o sei lati, ognuna con i suoi, che salgono a gradini come le canne di un organo; dove la lava ha scavato, quelle davanti
sono spezzate e pendono sopra la cascata. Disegno nostro, dal vero: Svartifoss, Reynisfjara, Staffa. Misure in metri; y = su, 0 = la strada; il fronte verso +z, x di lato.
  canne_a, canne_b   due pezzi di parete, 36 m: si usano piu' volte, anche girati verso chi arriva
  organo             la parete in fondo alla curva, 2214-2350 m, costruita sulla strada vera (strada.json: metro, x, z, direzione, altezza) attorno al metro S0
  lava_a, lava_o     la lava che cade (un'altra superficie): di traverso 0..1, da quanti secondi e' uscita / 10
Ogni punto: di traverso alla faccia (0..1: il gioco ci smussa lo spigolo), altezza, quanto cielo vede, quanto fuoco gli arriva, il tono della sua colonna, che faccia e' (0 fianco, 1 testa, 2 rotta).
  blender --background --python giro_basalto.py -- cartella strada.json [only=a,b,organo]      scrive basalto_<nome>.npz; poi art/giro_pacco.py"""
import bpy, sys, os, math, json, time, numpy as np
from mathutils import Vector; from mathutils.bvhtree import BVHTree
ARG = sys.argv[sys.argv.index('--') + 1:]; OUT, STR = ARG[:2]; SOLO = next((a[5:].split(',') for a in ARG if a.startswith('only=')), None); t0 = time.time(); TAU = 2 * math.pi; QUI = os.path.dirname(os.path.abspath(__file__))
dice = lambda *a: print('RISULTATO', *a, round(time.time() - t0, 1), 's', flush=True); sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
_c = open(os.path.join(QUI, 'canne.py'), encoding='utf-8').read(); exec(_c[_c.index('def caso('):_c.index('Q3 = 3')]); Q3 = 3 ** .5; exec(_c[_c.index('def reticolo('):_c.index('# ================= the light')]) # caso, vn, reticolo
R = 1.86; PASSO = .62 # how wide a column is; the steps come in layers, as the joints do
class Mucchio:
    def __init__(s): s.P, s.N, s.U, s.K, s.F = [], [], [], [], [] # points, normals, place on the face, (tone, kind), faces: first point, how many, triangles
    def faccia(s, pts, n, u, to, tipo, tri): k = len(s.P); s.P += [tuple(p) for p in pts]; s.N += [tuple(q) for q in n]; s.U += u; s.K += [(to, tipo)] * len(pts); s.F.append((k, len(pts), tri))
VIC = lambda i, k, m: [(i + 1, k + (i & 1)), (i, k + 1), (i - 1, k + (i & 1)), (i - 1, k - 1 + (i & 1)), (i, k - 1), (i + 1, k - 1 + (i & 1))][m]
def canne_(ms, nodi, angoli, TR, seme, liv, fini): # TR: {(i, k): [[from, to, tilt at the top, tilt at the bottom]...]}; liv: where the sides are cut across; fini: the heads below this height are worn round
    for (i, k), L in TR.items():
        cx, cz = nodi[i, k]; A = [angoli(i, k, m) for m in range(6)]; to = caso(i, k, seme, 8)
        for a, b, ta, tb in L:
            su = lambda p, y, t: y + t[0] * (p[0] - cx) + t[1] * (p[1] - cz)
            for m in range(6):
                p, q = A[m], A[(m + 1) % 6]; cop = sorted((c, d) for c, d, _, _ in TR.get(VIC(i, k, m), [])); y = a; pz = []
                for c, d in cop:
                    if c > y: pz.append((y, min(c, b)))
                    y = max(y, d)
                    if y >= b: break
                if y < b: pz.append((y, b))
                l = math.hypot(q[0] - p[0], q[1] - p[1]); n = ((q[1] - p[1]) / l, 0, -(q[0] - p[0]) / l)
                if n[2] < -.8: continue # it looks into the rock
                for y0, y1 in pz:
                    if y1 - y0 < .05: continue
                    e0, e1 = y0 <= a + 1e-6, y1 >= b - 1e-6; f0, f1 = y0 - (0 if e0 else .2), y1 + (0 if e1 else .2); Y = [f0] + [h for h in liv if f0 + .5 < h < f1 - .5] + [f1]; pts, u = [], []
                    for j, h in enumerate(Y):
                        for z, c in ((0., p), (1., q)): yy = su(c, h, tb) if j == 0 and e0 else su(c, h, ta) if j == len(Y) - 1 and e1 else h; pts.append((c[0], yy, c[1])); u.append((z, yy))
                    ms.faccia(pts, [n] * len(pts), u, to, 0, [t for j in range(len(Y) - 1) for t in ((j * 2, j * 2 + 2, j * 2 + 3), (j * 2, j * 2 + 3, j * 2 + 1))])
            C = [(p[0], su(p, b, ta), p[1]) for p in A]; fuori = [(p[0] - cx, p[1] - cz) for p in A]
            if b < fini: # its head, worn round
                D = [(cx + x * .74, su((cx + x * .74, cz + z * .74), b, ta) + .07, cz + z * .74) for x, z in fuori]; N = [(x * .62 / R, .78, z * .62 / R) for x, z in fuori] + [(x * .12 / R, .99, z * .12 / R) for x, z in fuori]
                ms.faccia(C + D, N, [(1., b)] * 6 + [(.45, b)] * 6, to, 1, [t for m in range(6) for t in ((m, 6 + m, 6 + (m + 1) % 6), (m, 6 + (m + 1) % 6, (m + 1) % 6))] + [(6, 6 + m + 1, 6 + m) for m in range(1, 5)])
            elif b < 14: ms.faccia(C, [(0, 1, 0)] * 6, [(.6, b)] * 6, to, 1, [(0, m + 1, m) for m in range(1, 5)])
            if a > -2.5: C = [(p[0], su(p, a, tb), p[1]) for p in A] + [(cx + .3 * (caso(i, k, 3) - .5), a + (.35 if caso(i, k, 13) < .6 else -.45), cz + .3 * (caso(i, k, 4) - .5))]; ms.faccia(C, [(x * .3 / R, -.95, z * .3 / R) for x, z in fuori] + [(0, -1, 0)], [(.9, a)] * 6 + [(.2, a)], to, 2, [(m, (m + 1) % 6, 6) for m in range(6)])
# ---------------- the walls: how high the columns are, where the front is, where the lava falls
def linea(L): x, y = zip(*L); return lambda q: float(np.interp(q, x, y)) # the outline of a wall, by points
def picco(t, a=1.25): return max(0., 1 - abs(t) ** a) # the outline of the pipes of an organ
def parete(x0, x1, seme, alto, fronte, cadute, passi=1., pieno=None): # alto(x): how high the top; fronte(x): where the wall begins; cadute: [(middle, half width, where it comes out)]
    nodi, angoli = reticolo(x0, x1, -15.5, 5.4, R, seme, .17); TR = {}
    for (i, k), (x, z) in nodi.items():
        r1, r2, r3 = caso(i, k, seme, 21), caso(i, k, seme, 22), caso(i, k, seme, 23); ti = lambda a, n: (a * (caso(i, k, n) - .5), a * (caso(i, k, n + 1) - .5)); zf = fronte(x) + .5 * (r3 - .5); q = lambda h, p=PASSO: round(h / p) * p
        cad = next((c for c in cadute if abs(x - c[0]) < c[1] + .5 * R), None); t = (x - cad[0]) / cad[1] if cad else 9
        if z > zf: # the low heads before the wall, like steps down to the lava
            h = (.35 + 3.1 * math.exp(-(z - zf) / 1.5) * (.35 + 1.0 * r1) + .9 * r2 * r2) * passi
            if cad and abs(t) < .85: continue
            if h > .62 and r3 > .10 + .09 * (z - zf): TR[i, k] = [[-3.2, q(h, .31) + .04 * r3, ti(.12, 41), (0, 0)]]
            continue
        H = q(alto(x) + .78 * (zf - z) * (.55 + .45 * min(1, alto(x) / 22)) + 1.9 * (r1 - .5) + (1.6 if r2 > .88 else 0) - (1.3 if r2 < .10 else 0)) + .12 * r3
        if pieno and not pieno(x, z): continue
        if cad and z > -6.4 - .6 * r1 and abs(t) < 1.06: # where the lava comes out the front ones hang, broken
            yh = cad[2] - 7.5 * abs(t) ** 2.2 - 1.3 * (z + 4.4) * .5 + 3.0 * (r2 - .5); L = [[q(min(yh, H - 2), .31), H, ti(.10, 45), ti(.34, 47)]]
            if abs(t) > .62: L.insert(0, [-3.2, q(.5 + 2.2 * r1, .31), ti(.14, 49), (0, 0)])
            TR[i, k] = L; continue
        TR[i, k] = [[-3.2 if z > -10.5 else max(2., H - 16), H, ti(.10, 43), (0, 0)]]
    return nodi, angoli, TR
def colata(x, w, su, zf=0., n=6, m=18, fondo=4.6): # the lava: it comes out from under the broken ones, falls along the wall, spreads out at the foot
    L = [(su + .6, -5.6, .55), (su - .2, -4.7, .66), (su - 2.0, -3.9, .72), (su * .62, -3.3, .78), (su * .34, -2.7, .84), (su * .14, -2.0, .92), (.95, -.9, 1.06), (.10, .7, 1.28), (-.22, 2.6, 1.6), (-.30, fondo, 2.0)]
    A = np.array(L); d = np.concatenate([[0], np.cumsum(np.hypot(np.diff(A[:, 0]), np.diff(A[:, 1])))]); s = np.linspace(0, d[-1], m + 1); y, z, k = (np.interp(s, d, A[:, j]) for j in range(3)); P, U, C, I = [], [], [], []
    tau = np.concatenate([[0], np.cumsum(np.diff(s) / (1.0 + 4.6 * np.array([float(sm(.2, 3.5, q)) for q in (y[1:] + y[:-1]) / 2])))])
    for j in range(m + 1):
        for i in range(n + 1): e = i / n * 2 - 1; giu = float(sm(3., -.1, y[j])); P.append((x + e * w * k[j], y[j] - .10 * e * e * giu, z[j] + zf * 1. + (.62 * (1 - e * e) - .35 * abs(e) ** 3) * (1 - giu))); U.append((i / n, tau[j])); C.append((min(1., .55 + .6 * s[j] / d[-1]) * (1 - .6 * giu), 1 - giu, .5, 1.))
    for j in range(m):
        for i in range(n): a = j * (n + 1) + i; I += [(a, a + n + 1, a + n + 2), (a, a + n + 2, a + 1)]
    return np.array(P), np.array(U), np.array(C), np.array(I)
# ---------------- the light: how much sky a point sees, how much of the glow of the lava reaches it
def luce(P, N, I, fuochi, n=72, raggio=17., suolo=-.5):
    B = BVHTree.FromPolygons(P.tolist(), I.tolist()); i = np.arange(n) + .5; r = np.sqrt(i / n); a = i * 2.399963; D = np.stack([r * np.cos(a), np.sqrt(1 - r * r), r * np.sin(a)], 1); V, G = np.ones(len(P)), np.zeros(len(P)); F = np.array(fuochi, float).reshape(-1, 5)
    for k in range(len(P)):
        m = N[k] / np.linalg.norm(N[k]); t = np.array([1., 0, 0]) if abs(m[1]) > .9 else np.array([0, 1., 0]); x = np.cross(t, m); x /= np.linalg.norm(x); W = D @ np.stack([x, m, np.cross(x, m)]); o = P[k] + m * .10; O = Vector(o); s = 0.
        for q in W:
            h = B.ray_cast(O, Vector(q), raggio)[3]
            if h is not None: s += (1 - h / raggio) ** .55
            elif q[1] < 0 and 0 < (h := (suolo - o[1]) / q[1]) < raggio: s += .45 * (1 - h / raggio)
        V[k] = 1 - s / n
        if len(F):
            d = F[:, :3] - o; l = np.linalg.norm(d, axis=1) + 1e-6; g = F[:, 3] * np.clip((d @ m) / l * .72 + .28, 0, 1) / (1 + (l / F[:, 4]) ** 2)
            for j in np.argsort(-g)[:7]:
                if g[j] > .012: h = B.ray_cast(O, Vector(d[j] / l[j]), l[j] - .25)[3]; G[k] += g[j] * (1. if h is None else .22)
            G[k] += .22 * np.sort(g)[:-7].sum()
    return V, np.clip(G, 0, 1)
def vista(ms, P, N, occhi, curva=None): # only the faces that somebody on the road can see
    B = BVHTree.FromPolygons(P.tolist(), [(k + a, k + b, k + c) for k, _, t in ms.F for a, b, c in t]); E = np.array(occhi, float); ok = []
    for k, c, t in ms.F:
        pt = P[k:k + c]; n = N[k:k + c].mean(0); n /= np.linalg.norm(n); m = pt.mean(0); pr = [m] + [m + (p - m) * .85 for p in pt] if ms.K[k][1] else [(pt[0] * (1 - a) + pt[1] * a) * (1 - b) + (pt[-2] * (1 - a) + pt[-1] * a) * b for b in (.985, .5, .15, .85, .32, .68, .03) for a in (.06, .5, .94)]; si = False; d = E - m; e = E[(d @ n) > (0 if ms.K[k][1] == 0 else -.6 * np.linalg.norm(d, axis=1))]
        for p in pr:
            p = p + n * .05; O = Vector(p)
            for w in e:
                v = Vector(w - p); h = B.ray_cast(O, v.normalized(), v.length)
                if h[0] is None: si = True; break
            if si: break
        ok.append(si)
    return ok
def dritti(P, N, I): g = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); w = (g * N[I].mean(1)).sum(1) < 0; I = I.copy(); I[w] = I[w][:, [0, 2, 1]]; return I # every triangle turned the way its points look (the bend mirrors them)
def fondale(ms, x0, x1, alto, cadute, z=-8.6): # the rock behind the columns: nobody sees the sky between one and the next
    X = np.arange(x0, x1 + 1e-6, (x1 - x0) / max(4, round((x1 - x0) / 5.))); pts = [(x, y, z) for x in X for y in (-3.2, max(3., alto(x) + 1.2))]; ms.faccia(pts, [(0, 0, 1)] * len(pts), [(.5, p[1]) for p in pts], .2, 0, [t for j in range(len(X) - 1) for t in ((j * 2, j * 2 + 2, j * 2 + 3), (j * 2, j * 2 + 3, j * 2 + 1))])
def chiudi(nome, ms, ok, P, N, V, G, F):
    fa = [f for f, a in zip(ms.F, ok) if a]; I = dritti(P, N, np.array([(k + a, k + b, k + c) for k, _, t in fa for a, b, c in t])); us, inv = np.unique(I, return_inverse=True); K = np.array(ms.K, float)[us]; U = np.array(ms.U, float)[us]
    F.update({f'{nome}_p': P[us], f'{nome}_N': N[us], f'{nome}_u': np.stack([U[:, 0], (U[:, 1] + 10) / 10], 1), f'{nome}_c': np.stack([V[us], G[us], K[:, 0], K[:, 1] / 2], 1), f'{nome}_i': inv.reshape(-1, 3)}); dice(nome, len(us), 'punti', len(I), 'triangoli, da', np.round(P[us].min(0), 1), 'a', np.round(P[us].max(0), 1))
def fai(nome, alto, piano, colate, occhi, curva=None, piega=None):
    F = {}; nodi, angoli, TR = piano; fuochi = []; LV = []
    for c in colate: LV.append(colata(*c[:3], **(c[3] if len(c) > 3 else {}))); q = LV[-1][0]; n = 7; fuochi += [(*p, .95, 3.4) for p in q.reshape(-1, n, 3)[1::2, n // 2] + np.array([0, 0, .2])]
    xs = [p[0] for p in nodi.values()]; fuochi += [(x, -.2, 3.9, .42, 2.3) for x in np.arange(min(xs), max(xs), 3.4)] # the lava that runs along the foot of the wall
    buoni = None
    for suf, liv, fini in (('', (.6, 2.4, 5.5, 11., 19., 29.), 8.5),): # (so few triangles that the same shape does from afar too)
        tr = TR if not suf else {c: [t for t in L if t[1] > 1.3] for c, L in TR.items()}; ms = Mucchio(); canne_(ms, nodi, angoli, tr, 5, liv, fini); fondale(ms, min(xs) + 1, max(xs) - 1, alto, colate); P, N = np.array(ms.P), np.array(ms.N, float); N /= np.linalg.norm(N, axis=1, keepdims=True); FU = np.array(fuochi, float)
        if piega: P = piega(P)
        if curva: P, N = curva(P, N); FU = np.hstack([curva(FU[:, :3])[0], FU[:, 3:]])
        ok = vista(ms, P, N, occhi); ok[-1] = True; I = np.array([(k + a, k + b, k + c) for k, _, t in ms.F for a, b, c in t]); V = np.ones(len(P)); G = np.zeros(len(P)); usa = np.zeros(len(P), bool)
        for (k, c, _), a in zip(ms.F, ok): usa[k:k + c] = a
        V[usa], G[usa] = luce_di(P, N, I, FU, usa); chiudi('canne_' + nome if nome != 'organo' else nome, ms, ok, P, N, V, G, F) if not suf else chiudi(('canne_' + nome if nome != 'organo' else nome) + '_l', ms, ok, P, N, V, G, F)
    if LV: # the lava, all in one shape
        P = np.concatenate([q[0] for q in LV]); U = np.concatenate([q[1] for q in LV]); C = np.concatenate([q[2] for q in LV]); I = np.concatenate([q[3] + sum(len(p[0]) for p in LV[:j]) for j, q in enumerate(LV)]); N = np.zeros_like(P); N[:, 2] = 1
        if piega: P = piega(P)
        if curva: P, N = curva(P, N)
        n = 'lava_' + nome[0]; F.update({f'{n}_p': P, f'{n}_N': N, f'{n}_u': np.stack([U[:, 0], U[:, 1] / 10], 1), f'{n}_c': C, f'{n}_i': I}); dice(n, len(P), 'punti', len(I), 'triangoli')
    np.savez(f'{OUT}/basalto_{nome}.npz', **F)
def luce_di(P, N, I, FU, usa): # (only for the points that will be used)
    B = BVHTree.FromPolygons(P.tolist(), I.tolist()); w = np.nonzero(usa)[0]; V, G = np.ones(len(w)), np.zeros(len(w)); n, raggio, suolo = 72, 17., -.5; i = np.arange(n) + .5; r = np.sqrt(i / n); a = i * 2.399963; D = np.stack([r * np.cos(a), np.sqrt(1 - r * r), r * np.sin(a)], 1)
    for j, k in enumerate(w):
        m = N[k]; t = np.array([1., 0, 0]) if abs(m[1]) > .9 else np.array([0, 1., 0]); x = np.cross(t, m); x /= np.linalg.norm(x); W = D @ np.stack([x, m, np.cross(x, m)]); o = P[k] + m * .10; O = Vector(o); s = 0.
        for q in W:
            h = B.ray_cast(O, Vector(q), raggio)[3]
            if h is not None: s += (1 - h / raggio) ** .55
            elif q[1] < 0 and 0 < (h := (suolo + PIANO(P[k]) - o[1]) / q[1]) < raggio: s += .45 * (1 - h / raggio)
        V[j] = 1 - s / n; d = FU[:, :3] - o; l = np.linalg.norm(d, axis=1) + 1e-6; g = FU[:, 3] * np.clip((d @ m) / l * .72 + .28, 0, 1) / (1 + (l / FU[:, 4]) ** 2); ord_ = np.argsort(-g)
        for c in ord_[:7]:
            if g[c] > .012: h = B.ray_cast(O, Vector(d[c] / l[c]), max(.01, l[c] - .25))[3]; G[j] += g[c] * (1. if h is None else .22)
        G[j] += .22 * g[ord_[7:]].sum()
    return V, np.clip(G, 0, 1)
PIANO = lambda p: 0.
# ---------------- the pieces
vuoi = lambda n: SOLO is None or n in SOLO
def piega_(P, k=.0016, v=.010, L=18.): # the whole wall leans a little over the road, and its columns open like a fan
    P = P.copy(); y = np.clip(P[:, 1], 0, 60); P[:, 2] += k * y * y; P[:, 0] += v * y * P[:, 0] / L; return P
OCCHI = [(x, y, z) for x in range(-108, 109, 9) for y, z in ((2.6, 15), (6.5, 19), (4.0, 26))] + [(x, y, z) for x in range(-56, 57, 14) for y, z in ((0., 42), (3., 70), (-3., 100))]
if vuoi('a'):
    A_ = linea([(-20, 8), (-14, 17), (-11, 20), (-6, 15.5), (-2.6, 14.5), (1, 17), (8, 29), (11, 28), (20, 14)])
    fai('a', A_, parete(-18, 18, 7, A_, lambda x: .2 + 1.2 * picco((x - 7.5) / 9) + .8 * picco((x + 11.5) / 6) - .6, [(-2.6, 3.6, 12.5)]), [(-2.6, 2.3, 11.8)], OCCHI, piega=piega_)
if vuoi('b'):
    B_ = linea([(-20, 15), (-9, 31), (-6, 32), (4, 16), (6, 15), (12, 21), (20, 9)])
    fai('b', B_, parete(-18, 18, 17, B_, lambda x: .1 + 1.5 * picco((x + 6.) / 9) + .7 * picco((x - 10.5) / 6) - .6, []), [], OCCHI, piega=piega_)
if vuoi('organo'):
    S0 = 2300.; T = np.array(json.load(open(STR)), float); U0 = 19.6; it = lambda s, j: np.interp(s, T[:, 0], T[:, j]); rho = np.cumsum(np.concatenate([[0], np.diff(T[:, 0]) * (1 + U0 * np.diff(T[:, 3]) / np.diff(T[:, 0]))])); rho -= np.interp(S0, T[:, 0], rho) # rho: the metres along the wall, longer than along the middle of the road
    o = [it(S0, j) for j in range(5)]; h0 = o[3]; co, si = math.cos(h0), math.sin(h0)
    # the axes of the piece in the game: turned by h0 + pi: +x = to the right of the road, +z = towards who arrives
    def strada(s, u, y=0.): # the place of (metre, to the side, above the road) in the axes of the piece
        x, z, h = it(s, 1) + np.cos(it(s, 3)) * u - o[1], it(s, 2) - np.sin(it(s, 3)) * u - o[2], it(s, 4) - o[4] + y; return np.stack([-(x * co - z * si), h, -(x * si + z * co)], -1)
    def curva(P, N=None): # x: metres along the wall, the more the farther (the road goes away from who looks); z: towards the road
        s = np.interp(P[:, 0], rho, T[:, 0]); Q = strada(s, -(U0 - P[:, 2]), P[:, 1])
        if N is None: return Q, None
        a = it(s, 3) - h0; fx, fz = N[:, 0], N[:, 2]; # along the road, and towards it (= +u), in the axes of the piece
        av = np.stack([-np.sin(a), 0 * a, -np.cos(a)], 1); la = np.stack([-np.cos(a), 0 * a, np.sin(a)], 1); return Q, av * fx[:, None] + la * fz[:, None] + np.stack([0 * a, N[:, 1], 0 * a], 1)
    PIANO = lambda p: float(it(S0 - p[2], 4) - o[4]); a_, b_ = np.interp(2207., T[:, 0], rho), np.interp(2399., T[:, 0], rho); dice('organo: da', round(a_, 1), 'a', round(b_, 1)); X = lambda s: float(np.interp(s, T[:, 0], rho)); c1, c2, c3 = X(2306), X(2262), X(2366)
    O_ = linea([(X(s), h) for s, h in ((2200, 15), (2222, 25), (2226, 25), (2246, 15), (2262, 13), (2283, 28), (2286, 28), (2299, 21.5), (2313, 21.5), (2330, 32), (2334, 32), (2356, 16), (2366, 14), (2378, 18), (2381, 18), (2396, 6), (2402, 3))])
    fai('organo', O_, parete(a_, b_, 27, O_, lambda x: -.5 + 1.6 * picco((x - X(2285)) / 11) + 1.8 * picco((x - X(2332)) / 12) + 1.3 * picco((x - X(2224)) / 11) + 1. * picco((x - X(2380)) / 9), [(c1, 7.2, 17.0), (c2, 3.4, 10.0), (c3, 3.4, 10.5)]), [(c1, 5.4, 16.0, dict(n=6, m=20)), (c2, 2.1, 9.4), (c3, 2.1, 9.8)], [strada(s, u, y).tolist() for s in np.arange(2096., 2398., 7.) for u in (-7., 0., 7.) for y in (2.6, 7.)], curva, lambda P: np.stack([P[:, 0], P[:, 1], P[:, 2] + .0015 * np.clip(P[:, 1], 0, 60) ** 2], 1))
dice('fatto')
