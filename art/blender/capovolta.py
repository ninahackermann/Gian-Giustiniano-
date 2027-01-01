# The city that folds (course 104, «Capovolta»): its houses. Each front is built here for true, stone by stone (arches with their shops, pediments, shutters, balconies, modillions,
# copper roofs with their dormers), and photographed straight from the front by Cycles: colour, how much sky every point sees, which way it looks, what shines when the evening comes.
# The houses of the game are light shells with that picture laid on from the front: walls with true hollows for the windows, balconies, cornices, roofs, chimneys (a point at least every
# 5 m, so that they bend with the city). Two bays of every front (8 m) are in the picture; a house has four to six of them.
#   blender --background --python capovolta.py -- <folder> [samples] [only=casa1,casa2] [forme]       writes <folder>/<name>.npz (pictures) and forme.json; then art/capo_pacco.py
import sys, os, math, json, time, numpy as np, bpy, OpenImageIO as oiio
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, QUI + '/villa'); from kit import *
ARG = sys.argv[sys.argv.index('--') + 1:]; OUT = ARG[0]; CAMP = next((int(a) for a in ARG[1:] if a.isdigit()), 48); SOLO = next((a[5:].split(',') for a in ARG if a.startswith('only=')), None); t0 = time.time()
dice = lambda *a: print('RISULTATO', *a, round(time.time() - t0, 1), 's', flush=True); h = lambda s: np.array(srgb(int(s.lstrip('#'), 16))); mx = lambda a, b, t: np.asarray(a) + (np.asarray(b) - np.asarray(a)) * t; sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
B, D = 4.0, 40 # a bay, metres; dots for each metre of the picture
ORO, FERRO = h('#d9a53f'), h('#20282a'); INF = h('#f2ead8')

# ================= the pieces =================
def finestra_dentro(w, hh, z, g, tipo='tende', riga=.66): # what is behind the panes: curtains, the dark of the room; and how it shines in the evening
    nu, nv = 30, 44; x, y = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1)); P = np.stack([x * w - w / 2, y * hh, np.full(x.shape, z)], 2); q = pelle(P, 'v')[0]; X, Y = x.ravel(), y.ravel()
    bu = np.array([.030, .042, .056]); c = np.repeat(bu[None], len(X), 0) * (1 + .9 * Y[:, None] ** 2); e = .50 + .40 * np.exp(-((X - .5) / .34) ** 2 - ((Y - .78) / .30) ** 2)
    ap = .20 + .16 * g.random(); td = np.where(X < .5, X, 1 - X) + .05 * np.sin(Y * 3.1) * (1 - Y); te = sm(ap + .02, ap - .02, td + .10 * (1 - Y) ** 2); pie = .5 + .5 * np.sin(X * w * 21); ct = mx(h('#e9dcc3'), h('#d9b89a'), g.random())
    if tipo == 'tende': c = c + (ct * (.46 + .34 * pie)[:, None] - c) * (te * .86)[:, None]; e = e * (1 - te * .55) + te * .30 * (.55 + .45 * pie)
    if tipo == 'velo': v = .55 + .2 * np.sin(X * w * 15); c = c + (h('#f1ead9') * (.42 + .28 * v)[:, None] - c) * .62; e = e * .62 + .22 * v
    if tipo == 'chiusa': c = c * .8; e = e * .0
    q.c = c; q.luce = np.clip(e, 0, 1); q.mat = 'vetro'; return Pz([q])
def infisso(w, hh, z, n=2, righe=(.68,), c=INF, s=.085):
    R = cubo(w, s * 1.3, .10, 'm', c).t(T(0, 0, z)) + cubo(w, s * 1.3, .10, 'm', c).t(T(0, hh - s * 1.3, z))
    for i in range(n + 1): R += cubo(s * (1.5 if 0 < i < n else 1.2), hh, .11 if 0 < i < n else .10, 'm', c, 'XxZ').t(T(-w / 2 + i * w / n, 0, z))
    for r in righe: R += cubo(w, s, .10, 'm', c, 'YyZ').t(T(0, hh * r, z))
    return R
def buco(x0, x1, y0, y1, a, b, c_, d, mat, col, z=0, prof=.45, n=1): # a wall with a rectangular hole [a, b] x [c_, d] and its sides
    col2 = np.asarray(col) * .96; R = Pz()
    for (p, q, r, s) in ((x0, a, y0, y1), (b, x1, y0, y1), (a, b, y0, c_), (a, b, d, y1)):
        if q - p > 1e-3 and s - r > 1e-3: R += piano((p, r, z), (q - p, 0, 0), (0, s - r, 0), mat, col)
    R += piano((a, c_, z - prof), (0, 0, prof), (0, d - c_, 0), mat, col2) + piano((b, c_, z), (0, 0, -prof), (0, d - c_, 0), mat, col2) + piano((a, c_, z), (b - a, 0, 0), (0, 0, -prof), mat, col2) + piano((a, d, z - prof), (b - a, 0, 0), (0, 0, prof), mat, col2); return R
def arco_(xc, r, y0, n=17, k=1.): t = np.linspace(PI, 0, n); return np.stack([xc + r * np.cos(t), y0 + r * k * np.sin(t)], 1)
def muro_arco(x0, x1, y0, y1, xc, r, ya, yi, mat, col, prof=.6, k=1.): # a wall with an arch: the feet at yi, the curve begins at ya
    A = arco_(xc, r, ya, 21, k); R = piano((x0, yi, 0), (xc - r - x0, 0, 0), (0, ya - yi, 0), mat, col) + piano((xc + r, yi, 0), (x1 - xc - r, 0, 0), (0, ya - yi, 0), mat, col); X = np.concatenate([[x0], A[:, 0], [x1]]); Y = np.concatenate([[ya], A[:, 1], [ya]]); R += pelle(np.array([np.stack([X, Y, 0 * X], 1), np.stack([X, np.full(len(X), y1), 0 * X], 1)]), mat, col)
    gx = np.concatenate([[xc - r], A[:, 0], [xc + r]]); gy = np.concatenate([[yi], A[:, 1], [yi]]); R += pelle(np.array([np.stack([gx, gy, np.full(len(gx), -prof)], 1), np.stack([gx, gy, 0 * gx], 1)]), mat, np.asarray(col) * .96); return R
def archivolto(xc, r, ya, l, z, mat, col, k=1., chiave=True, n=13): # the stones of an arch
    R = Pz(); t = np.linspace(0, PI, n + 1)
    for i in range(n):
        a, b = t[i] + .012, t[i + 1] - .012; m = i == n // 2; l_ = l * (1.28 if m and chiave else 1); z_ = z + (.07 if m and chiave else .015 * (i % 2)); q = [(r, a), (r, b), (r + l_, b), (r + l_, a)]; P = [(xc + p * math.cos(s), ya + p * k * math.sin(s)) for p, s in q]
        V = np.array([[(*P[1], z_), (*P[0], z_)], [(*P[2], z_), (*P[3], z_)]]); R += pelle(V[:, ::-1] if np.cross(V[0, 1] - V[0, 0], V[1, 0] - V[0, 0])[2] < 0 else V, mat, col)
        for (p0, p1) in ((P[0], P[3]), (P[2], P[1]), (P[3], P[2])): R += pelle(np.array([[(*p0, 0), (*p1, 0)], [(*p0, z_), (*p1, z_)]]), mat, col)
    return R
def timpano(xc, y, w, a, p, mat, col, tondo=False): # a pediment: triangular or round, with a moulding
    R = cubo(w, .20, p, mat, col, b=.03).t(T(xc, y, p / 2)) + cubo(w - .24, .10, p * .7, mat, col).t(T(xc, y - .10, p * .35)); n = 15 if tondo else 3; t = np.linspace(-1, 1, n); Y = (np.sqrt(np.maximum(0, 1.18 - t * t)) - math.sqrt(.18)) / (math.sqrt(1.18) - math.sqrt(.18)) * a if tondo else (1 - np.abs(t)) * a; X = xc + t * w / 2
    R += pelle(np.array([np.stack([X, np.full(n, y + .2), np.full(n, p * .55)], 1), np.stack([X, y + .2 + Y, np.full(n, p * .55)], 1)]), mat, np.asarray(col) * .97)
    for dz0, dz1, dy0, dy1 in ((p, p, 0, .17),): V0 = np.stack([X, y + .2 + Y, np.full(n, p)], 1); V1 = V0 + [0, .19, 0]; R += pelle(np.array([V0, V1]), mat, col) + pelle(np.array([V1, V1 - [0, 0, p]]), mat, col) + pelle(np.array([V0 - [0, 0, p * .5], V0]), mat, col)
    return R
def persiane(xc, yb, w, hh, col, aperte=True, l=.72):
    R = Pz(); col = np.asarray(col)
    for s in (-1, 1):
        x = xc + s * (w / 2 + .22 + l / 2) if aperte else xc + s * w / 4; l_ = l if aperte else w / 2 - .03; z = .09 if aperte else -.05; R += Pz(q for a in (-1, 1) for q in cubo(.085, hh, .07, 'm', col).t(T(x + a * (l_ / 2 - .042), yb, z))) + Pz(q for y in (0, .48, .94) for q in cubo(l_, .11, .07, 'm', col).t(T(x, yb + (hh - .11) * y / .94, z)))
        for y in np.arange(.14, hh - .12, .105): R += pelle(np.array([[(x - l_ / 2 + .08, yb + y, z + .032), (x + l_ / 2 - .08, yb + y, z + .032)], [(x - l_ / 2 + .08, yb + y + .095, z - .02), (x + l_ / 2 - .08, yb + y + .095, z - .02)]]), 'm', col * .93)
    return R
def fiori(xc, y, w, z, g, cs): # a box of flowers on the sill
    R = cubo(w, .26, .30, 'm', h('#7a4a30'), b=.03).t(T(xc, y, z)); n = int(w * 34); V, F, C = [], [], []
    for i in range(n):
        p = np.array([xc + (g.random() - .5) * w * 1.02, y + .28 + .22 * g.random() ** 1.5 - .25 * (g.random() < .25) * g.random(), z + .17 * (g.random() - .2) + .07]); a = g.normal(size=3); a /= np.linalg.norm(a); b = np.cross(a, g.normal(size=3)); b /= np.linalg.norm(b); k = .050 + .035 * g.random(); fi = g.random() < .42; c = h(cs[g.integers(len(cs))]) if fi else mx(h('#4f7f36'), h('#7fa84a'), g.random()); j = len(V); V += [p - a * k - b * k * .7, p + a * k - b * k * .7, p + a * k + b * k * .7, p - a * k + b * k * .7]; F.append((j, j + 1, j + 2, j + 3)); C += [c] * 4
    return R + Pz([Patch(np.array(V), np.array(F), np.zeros((len(V), 2)), 'm', np.array(C), np.zeros((len(V), 2)))])
def bugne(x0, x1, y0, y1, mat, col, g, alto=.52, z=.10, fughe=.045, passo=1.05, buchi=()): # rusticated stone, course after course; buchi: (x centre, half width at the height y)
    R = Pz(); n = max(1, round((y1 - y0) / alto)); a = (y1 - y0) / n
    for j in range(n):
        y = y0 + j * a; L = [(x0, x1)]
        for f in buchi:
            v = f(y + a / 2)
            if v: L = [q for p0, p1 in L for q in ((p0, min(p1, v[0])), (max(p0, v[1]), p1)) if q[1] - q[0] > .12]
        for p0, p1 in L:
            m = max(1, round((p1 - p0) / passo)); X = np.linspace(p0, p1, m + 1)
            if m > 1 and j % 2: X = np.concatenate([[p0], (X[:-1] + X[1:]) / 2, [p1]])
            for s0, s1 in zip(X[:-1], X[1:]): R += cubo(s1 - s0 - fughe, a - fughe, z, mat, np.asarray(col) * (1 + .07 * (g.random() - .5)), 'XxYyZ', .028).t(T((s0 + s1) / 2, y + fughe / 2, z / 2))
    return R
def mensola_(x, y, l, a, p, col): # a little console in the shape of an S
    t = np.linspace(0, 1, 9); pr = np.stack([p * (1 - .72 * sm(0, 1, t)) * (1 + .16 * np.sin(t * PI * 2)), -a * t], 1); P = np.array([[(x - l / 2, y + q[1], q[0]), (x + l / 2, y + q[1], q[0])] for q in pr[::-1]]); R = pelle(P, 'm', col)
    for s in (-1, 1): R += poligono([(x + s * l / 2, y + q[1], q[0]) for q in pr] + [(x + s * l / 2, y - a, 0), (x + s * l / 2, y, 0)], 'm', col)
    return R
def dritta(pr, x0, x1, y, col, mat='m'): return cornice(pr, [(x1, 0), (x0, 0)], mat, col).t(T(0, y, 0)) # a straight moulding along the front
def ghirlanda(xc, y, w, a, z, col, g): # a festoon of fruits and leaves
    R = Pz()
    for t in np.linspace(-1, 1, 21): x = xc + t * w / 2; yy = y - a * (1 - t * t); r = .075 + .055 * (1 - t * t); R += sfera(r, 8, 5, 'm', col).t(T(x + .02 * g.normal(), yy + .02 * g.normal(), z))
    for s in (-1, 1): R += sfera(.11, 8, 5, 'm', col).t(T(xc + s * w / 2, y + .02, z)) + tubo([(xc + s * w / 2, y, z), (xc + s * (w / 2 + .03), y - .34, z), (xc + s * (w / 2 - .02), y - .55, z)], [.05, .06, .03], 6, 'm', col)
    return R
def tenda_(xc, w, y0, y1, p, c1, c2, n=9): # an awning in stripes, with its scalloped edge
    R = Pz(); X = np.linspace(xc - w / 2, xc + w / 2, n + 1)
    for i in range(n):
        c = c1 if i % 2 == 0 else c2; a, b = X[i], X[i + 1]; R += pelle(np.array([[(a, y0, p), (b, y0, p)], [(a, y1, .06), (b, y1, .06)]]), 'm', c); t = np.linspace(0, 1, 7); R += pelle(np.array([np.stack([a + (b - a) * t, y0 - .30 - .10 * np.sin(t * PI), np.full(7, p + .01)], 1), np.stack([a + (b - a) * t, np.full(7, y0), np.full(7, p + .01)], 1)]), 'm', np.asarray(c) * .94)
    return R
def vetrina(xc, w, hh, z, g, col, tondo=False): # a shop: its frame, the things on show, a warm light
    nu, nv = 46, 46; x, y = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1)); Y = y * hh; half = np.full(y.shape, w / 2); ya = hh - w / 2
    if tondo: half = np.where(Y > ya, np.sqrt(np.maximum(0, (w / 2) ** 2 - (Y - ya) ** 2)), w / 2)
    P = np.stack([xc + (x - .5) * 2 * half, Y, np.full(x.shape, z)], 2); q = pelle(P, 'v')[0]; X = ((x - .5) * 2 * half).ravel(); Y = Y.ravel(); c = np.repeat((mx(h('#54301a'), h('#c9883e'), .35))[None], len(X), 0) * (.55 + .7 * sm(.2, hh * .75, Y))[:, None]; e = .40 + .50 * np.exp(-((Y - hh * .62) / (hh * .30)) ** 2)
    for k in range(4): # shelves with their wares
        yy = .75 + k * .62
        for i in range(9): xx = -w / 2 + .25 + i * (w - .5) / 8; r = .13 + .09 * g.random(); d = np.hypot((X - xx), (Y - yy - r) * (.8 + .5 * g.random())); v = d < r; c[v] = h(['#c8452f', '#e2b23c', '#2f6f62', '#e9dcc3', '#8a4a6a', '#3f6fa0'][g.integers(6)]) * .8; e[v] *= .8
        v = np.abs(Y - yy) < .045; c[v] = h('#3c2213'); e[v] = .12
    q.c = c; q.luce = np.clip(e, 0, 1); q.mat = 'vetro'; R = Pz([q]); R += cubo(w, .62, .12, 'm', np.asarray(col) * .9, b=.02).t(T(xc, 0, z + .08))
    for i in range(3): R += cubo(.09, (hh if i == 1 else (ya if tondo else hh)), .12, 'm', col, 'XxZ').t(T(xc + (i - 1) * (w / 2 - .045), 0, z + .08))
    R += cubo(w, .10, .12, 'm', col).t(T(xc, hh * .70, z + .08)); return R
def rame(c, x, y, s=0): # copper that the rain has turned green: streaks, lighter and darker sheets
    k = .5 + .5 * np.sin(np.floor(x / .5) * 12.9898 + s) ; k = (k * 43.7) % 1; v = .5 + .5 * np.sin(x * 9 + 3 * np.sin(y * .9 + x)); return np.asarray(c)[None] * (.80 + .22 * k + .12 * v)[:, None] + np.array([.02, .012, .0]) * (1 - v)[:, None]
def mansarda(x0, x1, y, a, z0, z1, c, tipo): # the steep side of the roof, with its seams (or its scales)
    R = Pz(); f = lambda t: (y + a * t, z0 + (z1 - z0) * (.62 * t + .38 * t * t))
    if tipo == 'scaglie':
        nr = 15
        for j in range(nr):
            t = j / nr; yy, zz = f(t); dy = a / nr * 1.5; n = int(round((x1 - x0) / .40))
            for i in range(n + 1): x = x0 + (i + (.5 if j % 2 else 0)) * (x1 - x0) / n; A = arco_(0, .19, 0, 7); V0 = [(x + p, yy - .05 - q * .75 + .13, zz + .045 + .02 * (1 - q)) for p, q in A]; V1 = [(x + p, yy + dy * .72, zz - .02 + (z1 - z0) / nr) for p, _ in A]; k = 1 + .22 * (math.sin(i * 127.1 + j * 311.7) * 43758.5 % 1 - .5); R += pelle(np.array([V0, V1]), 'm', np.asarray(c) * k)
        return R
    t = np.linspace(0, 1, 13); nx = int((x1 - x0) / .1); X = np.linspace(x0, x1, nx + 1); P = np.array([[(x, *f(s)) for x in X] for s in t]); q = pelle(P, 'm')[0]; q.c = rame(c, q.v[:, 0], q.v[:, 1]); R += Pz([q])
    for x in np.arange(x0 + .25, x1, .5): R += tubo([(x, f(s)[0], f(s)[1] + .03) for s in t], .034, 5, 'm', np.asarray(c) * 1.08, False)
    return R
def abbaino(xc, y, z, w, hh, col, ct, g, tondo=True): # a dormer with its window
    R = buco(xc - w / 2 - .28, xc + w / 2 + .28, y, y + hh + .30, xc - w / 2, xc + w / 2, y + .28, y + hh, 'm', col, z, .28) + finestra_dentro(w, hh - .28, z - .25, g).t(T(xc, y + .28, 0)) + infisso(w, hh - .28, z - .2, 2, (.6,), s=.07).t(T(xc, y + .28, 0)); R += cubo(w + .8, .14, .34, 'm', col, b=.02).t(T(xc, y + .12, z + .08))
    if tondo: A = arco_(xc, w / 2 + .42, y + hh + .22, 15, .62); R += pelle(np.array([np.stack([A[:, 0], np.full(15, y + hh + .22), np.full(15, z + .02)], 1), np.stack([A[:, 0], A[:, 1], np.full(15, z + .02)], 1)]), 'm', col); A2 = arco_(xc, w / 2 + .58, y + hh + .22, 15, .70); R += pelle(np.array([np.stack([A[:, 0], A[:, 1], np.full(15, z + .16)], 1), np.stack([A2[:, 0], A2[:, 1], np.full(15, z + .16)], 1)]), 'm', ct) + pelle(np.array([np.stack([A2[:, 0], A2[:, 1], np.full(15, z + .16)], 1), np.stack([A2[:, 0], A2[:, 1], np.full(15, z - 1.)], 1)]), 'm', ct) + sfera(.10, 8, 6, 'm', ORO).t(T(xc, y + hh + .22 + (w / 2 + .58) * .70 + .08, z + .1))
    else: R += timpano(xc, y + hh + .24, w + .95, .62, .30, 'm', col).t(T(0, 0, z))
    for s in (-1, 1): R += mensola_(xc + s * (w / 2 + .42), y + .95, .20, .80, .24, col).t(T(0, 0, z - .1))
    return R
def sporto(y, a, p, col, x0=-8.2, x1=8.2, passo=.66, dent=True): # the great cornice: dentils, consoles, a slab
    R = dritta([(0, 0), (.10, .02), (.13, .22), (.22, .30), (.24, .42)], x0, x1, y, col)
    if dent:
        for x in np.arange(x0 + .1, x1, .24): R += cubo(.13, .16, .15, 'm', col, 'XxyZ').t(T(x, y + .30, .30))
    for x in np.arange(math.floor(x0 / passo) * passo + passo / 2, x1, passo): R += mensola_(x, y + a * .74, .24, a * .34, p * .72, col)
    R += dritta([(0, a * .40), (p * .80, a * .74), (p * .84, a * .78), (p * .84, a * .86), (p, a * .90), (p, a), (0, a + .06)], x0, x1, y, col); return R

# ================= the six houses =================
# every house: its picture (four bays, two are photographed) and what the light shell needs: the floors [y, height, hole (half width, from, to, depth)], the balconies, the strings, the roof
BAIE = (-6., -2., 2., 6.)
def casa1(): # cream stone, blue shutters, green copper: arches with shops, a long balcony, pediments
    g = np.random.default_rng(11); c, c1, c2 = h('#e6d8bf'), h('#f3e9d6'), h('#d8c7a8'); te = h('#2c4674'); ct = h('#6aa69a'); R = Pz(); HG = 6.0; Q = [HG, HG + 4.9, HG + 9.2, HG + 13.5]; H = HG + 17.1
    f = lambda xc: (lambda y: (xc - (1.42 if y < 3.2 else math.sqrt(max(0, 1.42 ** 2 - (y - 3.2) ** 2))) - .34, xc + (1.42 if y < 3.2 else math.sqrt(max(0, 1.42 ** 2 - (y - 3.2) ** 2))) + .34) if y < 4.95 else None)
    for i, xc in enumerate(BAIE):
        k = i % 2; R += muro_arco(xc - 2, xc + 2, -.4, HG, xc, 1.42, 3.2, -.4, 'm', c * .97, .7) + archivolto(xc, 1.42, 3.2, .42, .13, 'm', c1) + vetrina(xc, 2.84, 4.62, -.62, g, te * 1.1, True) + tenda_(xc, 3.1, 3.02, 4.15, 1.45, te, h('#efe6d2'))
        y = Q[0]; R += buco(xc - 2, xc + 2, y, Q[1], xc - .78, xc + .78, y + .42, y + 3.55, 'm', c) + finestra_dentro(1.56, 3.13, -.42, g, 'tende').t(T(xc, y + .42, 0)) + infisso(1.56, 3.13, -.36, 2, (.72, .36)).t(T(xc, y + .42, 0)) + Pz(q for s in (-1, 1) for q in cubo(.24, 3.2, .14, 'm', c1, b=.02).t(T(xc + s * .92, y + .40, .07)) + mensola_(xc + s * 1.02, y + 3.82, .22, .62, .34, c1)) + timpano(xc, y + 3.84, 2.75, .62, .42, 'm', c1)
        for m, (y, w, a, hh) in enumerate(((Q[1], 1.44, .86, 2.66), (Q[2], 1.44, .86, 2.60))):
            R += buco(xc - 2, xc + 2, y, y + 4.3, xc - w / 2, xc + w / 2, y + a, y + a + hh, 'm', c) + finestra_dentro(w, hh, -.42, g, 'velo' if (k + m) % 2 else 'tende').t(T(xc, y + a, 0)) + infisso(w, hh, -.36).t(T(xc, y + a, 0)) + Pz(q for s in (-1, 1) for q in cubo(.17, hh + .1, .10, 'm', c1).t(T(xc + s * (w / 2 + .085), y + a - .05, .05))) + cubo(w + .62, .24, .30, 'm', c1, b=.03).t(T(xc, y + a + hh + .12, .15)) + cubo(w + .36, .14, .16, 'm', c1).t(T(xc, y + a + hh, .08)) + cubo(w + .55, .17, .34, 'm', c1, b=.03).t(T(xc, y + a - .18, .14)) + persiane(xc, y + a, w, hh, te, True)
            if (k + m) % 2 == 0: R += fiori(xc, y + a - .02, w + .1, .30, g, ['#d8452f', '#e86a8a', '#f2e6e0'])
            else: R += archivolto(xc, .0, y + a + hh - .0, .01, .0, 'm', c1) if False else cubo(.30, .44, .26, 'm', c1, b=.04).t(T(xc, y + a + hh - .05, .17))
        y = Q[3]; R += buco(xc - 2, xc + 2, y, H, xc - .68, xc + .68, y + .40, y + 2.60, 'm', c) + finestra_dentro(1.36, 2.20, -.42, g, 'tende').t(T(xc, y + .40, 0)) + infisso(1.36, 2.20, -.36, 2, (.70,)).t(T(xc, y + .40, 0)) + Pz(q for s in (-1, 1) for q in cubo(.16, 2.3, .09, 'm', c1).t(T(xc + s * .76, y + .36, .045))) + cubo(1.8, .17, .14, 'm', c1).t(T(xc, y + 2.60, .07)) + Pz(q for s in (-1, 1) for q in cubo(.95, 2.2, .07, 'm', c1, b=.02).t(T(xc + s * 1.48, y + .42, .035)) + ghirlanda(xc + s * 2, y + 2.2, 1.1, .34, .12, c1, g)[:20])
    R += bugne(-8, 8, -.4, 5.15, 'm', c * .99, g, .50, .11, buchi=[f(x) for x in BAIE]) + dritta([(0, 0), (.16, .03), (.20, .30), (.34, .38), (.42, .62), (.44, .80), (0, .86)], -8.2, 8.2, 5.14, c1)
    for y, p in ((Q[0], 1.0), (Q[3], .85)): R += cubo(16.4, .26, p, 'm', c1, b=.04).t(T(0, y + .02, p / 2)) + Pz(q for x in BAIE for s in (-1, 1) for q in mensola_(x + s * 1.25, y + .02, .30, .66, p * .80, c1))
    R += dritta([(0, 0), (.14, .04), (.16, .20), (0, .24)], -8.2, 8.2, Q[2] - .12, c1) + sporto(H - .10, 1.30, 1.10, c1); ht = H + 1.24; R += mansarda(-8.2, 8.2, ht, 4.2, .05, -1.75, ct, 'rame') + Pz(q for x in BAIE for q in abbaino(x, ht + .25, -.22, 1.12, 2.15, c1, ct, g, x in (-6., 2.))) + dritta([(0, 0), (.16, .05), (.2, .2), (.1, .3), (0, .32)], -8.2, 8.2, ht + 4.1, ct * 1.05).t(T(0, 0, -1.75))
    return R, dict(piani=[(-.4, HG + .4, (1.42, -.4, 4.62, .62, 1))] + [(Q[0], 4.9, (.78, .42, 3.55, .42, 0)), (Q[1], 4.3, (.72, .86, 3.52, .42, 0)), (Q[2], 4.3, (.72, .86, 3.46, .42, 0)), (Q[3], 3.6, (.68, .40, 2.60, .42, 0))], balconi=[(Q[0], 1.0, 0), (Q[3], .85, 0)], fasce=[(5.14, .86, .44)], tende=(3.02, 4.15, 1.45, 1.55, .36), sporto=(H - .10, 1.30, 1.10), tetto=(ht, 4.2, .05, -1.75), abbaini=[(0, .25, 2.9, .84), (1, .25, 3.05, .84)], baie=5, H=H)
def casa2(): # warm coral plaster, cream mouldings, zinc: pilasters between the windows, round pediments, a balcony for each window
    g = np.random.default_rng(23); c, c1, c2 = h('#d08a6c'), h('#f2e6d0'), h('#bb7357'); te = h('#8c2f28'); ct = h('#8497a3'); R = Pz(); HG = 5.7; Q = [HG, HG + 4.7, HG + 9.0]; H = HG + 13.1
    f = lambda xc: (lambda y: (xc - 1.66, xc + 1.66) if y < 4.2 else None)
    for i, xc in enumerate(BAIE):
        k = i % 2; R += buco(xc - 2, xc + 2, -.4, HG, xc - 1.38, xc + 1.38, -.4, 4.1, 'm', c1 * .96, 0, .7) + vetrina(xc, 2.76, 4.5, -.62, g, h('#2f5a4c')).t(T(0, -.4, 0)) + tenda_(xc, 3.0, 2.85, 3.95, 1.5, te, c1) + cubo(.46, .86, .30, 'm', c1, b=.05).t(T(xc, 4.0, .18)) + cubo(3.3, .30, .18, 'm', c1, b=.03).t(T(xc, 4.1, .09))
        for m, (y, w, a, hh, al) in enumerate(((Q[0], 1.5, .40, 3.0, 4.7), (Q[1], 1.42, .55, 2.75, 4.3), (Q[2], 1.42, .70, 2.35, 4.1))):
            R += buco(xc - 2, xc + 2, y, y + al, xc - w / 2, xc + w / 2, y + a, y + a + hh, 'm', c * (1 + .05 * (m % 2))) + finestra_dentro(w, hh, -.42, g, ('tende', 'velo', 'tende')[(m + k) % 3]).t(T(xc, y + a, 0)) + infisso(w, hh, -.36, 2, (.70,) if m else (.74, .38)).t(T(xc, y + a, 0)) + Pz(q for s in (-1, 1) for q in cubo(.26, hh + .14, .13, 'm', c1, b=.02).t(T(xc + s * (w / 2 + .13), y + a - .06, .065)))
            if m == 0: R += cubo(w + .52, .30, .13, 'm', c1).t(T(xc, y + a + hh, .065)) + Pz(q for s in (-1, 1) for q in mensola_(xc + s * (w / 2 + .18), y + a + hh + .36, .20, .46, .30, c1)) + timpano(xc, y + a + hh + .36, w + 1.0, .58, .38, 'm', c1, True)
            if m == 1: R += cubo(w + .9, .24, .34, 'm', c1, b=.03).t(T(xc, y + a + hh + .34, .17)) + cubo(w + .52, .36, .10, 'm', c1).t(T(xc, y + a + hh, .05)) + ghirlanda(xc, y + a + hh + .28, 1.0, .12, .12, c1, g)
            if m == 2: R += cubo(w + .52, .22, .13, 'm', c1).t(T(xc, y + a + hh, .065)) + cubo(.34, .46, .26, 'm', c1, b=.04).t(T(xc, y + a + hh - .10, .14)) + cubo(w + .6, .17, .32, 'm', c1, b=.03).t(T(xc, y + a - .18, .13)) + (fiori(xc, y + a - .02, w + .1, .30, g, ['#f0c33c', '#f6efe2', '#e2653a']) if k else Pz())
        for s in (2.0,): x = xc + s; R += cubo(.62, H - HG - .55, .17, 'm', c1, b=.02).t(T(x, HG + .1, .085)) + cubo(.80, .34, .26, 'm', c1, b=.03).t(T(x, HG + .1, .13)) + cubo(.44, H - HG - 1.9, .05, 'm', c1 * .94, b=.015).t(T(x, HG + .8, .185)) + cubo(.84, .18, .28, 'm', c1, b=.03).t(T(x, H - .50, .14)) + Pz(q for j in (-1, 1) for q in tornio([(.02, -.12), (.15, -.10), (.17, 0), (.15, .10), (.02, .12)], 14, 'm', c1).t(T(x + j * .27, H - .66, .16) @ RX(PI / 2))) + tornio([(.01, -.06), (.13, -.05), (.05, .06)], 10, 'm', ORO).t(T(x, H - .68, .24) @ RX(PI / 2))
    R += bugne(-8, 8, -.4, 4.15, 'm', c1 * .97, g, .56, .10, passo=3, buchi=[f(x) for x in BAIE]) + dritta([(0, 0), (.12, .03), (.16, .24), (.30, .32), (.38, .52), (.40, .68), (0, .74)], -8.2, 8.2, HG - .74, c1)
    for m, (y, p, l) in enumerate(((Q[0], .95, 2.9), (Q[1], .85, 2.5))):
        for xc in BAIE: R += cubo(l, .24, p, 'm', c1, b=.04).t(T(xc, y + .03, p / 2)) + Pz(q for s in (-1, 1) for q in mensola_(xc + s * (l / 2 - .35), y + .03, .26, .62, p * .78, c1))
    R += dritta([(0, 0), (.10, .03), (.12, .16), (0, .20)], -8.2, 8.2, Q[2] - .1, c1) + sporto(H - .12, 1.20, 1.0, c1, passo=.80); ht = H + 1.12; R += mansarda(-8.2, 8.2, ht, 3.9, .05, -1.7, ct, 'zinco') + Pz(q for x in (-6., 2.) for q in abbaino(x, ht + .25, -.22, 1.2, 2.0, c1, ct, g, False))
    for x in (-2., 6.): # a round eye in the roof
        R += tornio([(.95, -.3), (.95, .18), (.80, .26), (.66, .22), (.62, 0), (.62, -.3)], 30, 'm', c1).t(T(x, ht + 1.75, -.35) @ RX(PI / 2)); q = disco(.64, 30, 'vetro', np.array([.04, .055, .07])).t(T(x, ht + 1.75, -.42) @ RX(PI / 2)); R += q.luce(.75) + cubo(1.3, .07, .08, 'm', INF).t(T(x, ht + 1.71, -.36)) + cubo(.07, 1.3, .08, 'm', INF).t(T(x, ht + 1.1, -.36)) + cubo(2.3, 1.2, .5, 'm', ct * .95, 'XxYZ').t(T(x, ht + .25, -.62))
    R += dritta([(0, 0), (.16, .05), (.2, .2), (.1, .3), (0, .32)], -8.2, 8.2, ht + 3.8, ct * 1.05).t(T(0, 0, -1.7))
    return R, dict(piani=[(-.4, HG + .4, (1.38, 0, 4.5, .62, 1)), (Q[0], 4.7, (.75, .40, 3.40, .42, 0)), (Q[1], 4.3, (.71, .55, 3.30, .42, 0)), (Q[2], 4.1, (.71, .70, 3.05, .42, 0))], balconi=[(Q[0], .95, 1.45), (Q[1], .85, 1.25)], fasce=[(HG - .74, .74, .40)], tende=(2.85, 3.95, 1.5, 1.5, .36), sporto=(H - .12, 1.20, 1.0), tetto=(ht, 3.9, .05, -1.7), abbaini=[(0, .25, 2.75, .9), (1, .55, 2.15, .95)], baie=4, H=H)
def casa3(): # white stone with giant fluted pilasters and golden capitals, slate blue as the evening: arched windows, a theatre of a house
    g = np.random.default_rng(37); c, c1 = h('#e9e3d6'), h('#f6f1e6'); te = h('#8f6a2c'); ct = h('#5d7186'); R = Pz(); HG = 6.6; Q = [HG, HG + 5.0, HG + 9.6]; H = HG + 14.6
    f = lambda xc: (lambda y: (xc - (1.30 if y < 3.9 else math.sqrt(max(0, 1.30 ** 2 - (y - 3.9) ** 2))) - .30, xc + (1.30 if y < 3.9 else math.sqrt(max(0, 1.30 ** 2 - (y - 3.9) ** 2))) + .30) if y < 5.4 else None)
    for i, xc in enumerate(BAIE):
        k = i % 2; R += muro_arco(xc - 2, xc + 2, -.4, HG, xc, 1.30, 3.9, -.4, 'm', c * .97, .7) + archivolto(xc, 1.30, 3.9, .40, .14, 'm', c1) + vetrina(xc, 2.6, 5.2, -.62, g, te, True) + tornio([(.02, -.05), (.30, -.04), (.34, .05), (.20, .12), (.02, .13)], 20, 'm', ORO).t(T(xc, 5.66, .20) @ RX(PI / 2))
        y = Q[0]; R += buco(xc - 2, xc + 2, y, Q[1], xc - .76, xc + .76, y + .38, y + 3.62, 'm', c) + finestra_dentro(1.52, 3.24, -.42, g, 'tende').t(T(xc, y + .38, 0)) + infisso(1.52, 3.24, -.36, 2, (.74, .40)).t(T(xc, y + .38, 0)) + Pz(q for s in (-1, 1) for q in cubo(.18, 3.3, .12, 'm', c1, b=.02).t(T(xc + s * .85, y + .36, .06))) + cubo(1.88, .24, .14, 'm', c1).t(T(xc, y + 3.62, .07)) + timpano(xc, y + 3.92, 2.3, .55, .36, 'm', c1, k == 1)
        y = Q[1]; R += buco(xc - 2, xc + 2, y, Q[2], xc - .72, xc + .72, y + .70, y + 3.40, 'm', c) + finestra_dentro(1.44, 2.70, -.42, g, 'velo').t(T(xc, y + .70, 0)) + infisso(1.44, 2.70, -.36).t(T(xc, y + .70, 0)) + Pz(q for s in (-1, 1) for q in cubo(.16, 2.8, .10, 'm', c1).t(T(xc + s * .80, y + .65, .05))) + cubo(1.95, .20, .26, 'm', c1, b=.03).t(T(xc, y + 3.46, .13)) + cubo(1.9, .18, .32, 'm', c1, b=.03).t(T(xc, y + .52, .14)) + ghirlanda(xc, y + 4.20, 1.3, .26, .10, ORO if k else c1, g)
        y = Q[2]; R += muro_arco(xc - 2, xc + 2, y + .6, H, xc, .78, y + 2.65, y + .6, 'm', c, .45) + piano((xc - 2, y, 0), (4, 0, 0), (0, .6, 0), 'm', c) + archivolto(xc, .78, y + 2.65, .24, .10, 'm', c1, n=11); q = vetrina(xc, 1.56, 2.83, -.42, g, INF, True); R += finestra_dentro(1.5, 2.1, -.41, g, 'tende').t(T(xc, y + .6, 0)) + q.t(T(0, y + .6, -.02)) + cubo(1.9, .18, .32, 'm', c1, b=.03).t(T(xc, y + .44, .14))
        x = xc + 2.; R += cubo(.92, .70, .36, 'm', c1, b=.03).t(T(x, HG + .1, .18)) + cubo(.78, H - HG - 1.9, .22, 'm', c1).t(T(x, HG + .8, .11)) # the pilaster, fluted
        for j in range(5): R += cubo(.085, H - HG - 2.5, .06, 'm', c1 * .99, 'XxYyZ', .025).t(T(x + (j - 2) * .15, HG + 1.05, .25))
        y = H - 1.12; R += cubo(.90, .14, .34, 'm', ORO * .96, b=.03).t(T(x, y + .64, .17)) + Pz(q for a in (-1, 0, 1) for m in (0, 1) for q in sfera(.15, 9, 6, 'm', ORO, 1.5).t(T(x + a * .26 + (m - .5) * .13, y + .16 + m * .24, .24) @ S(1, 1, .55))) + Pz(q for a in (-1, 1) for q in tornio([(.02, -.07), (.13, -.06), (.15, .05), (.02, .07)], 12, 'm', ORO).t(T(x + a * .34, y + .50, .28) @ RX(PI / 2)))
    R += bugne(-8, 8, -.4, 5.75, 'm', c * .99, g, .52, .11, passo=1.2, buchi=[f(x) for x in BAIE]) + dritta([(0, 0), (.16, .03), (.20, .30), (.34, .38), (.42, .62), (.44, .80), (0, .86)], -8.2, 8.2, HG - .86, c1) + cubo(16.4, .26, 1.0, 'm', c1, b=.04).t(T(0, HG + .02, .5)) + Pz(q for x in BAIE for s in (-1, 1) for q in mensola_(x + s * 1.15, HG + .02, .30, .66, .80, c1)) + sporto(H - .30, 1.45, 1.15, c1, passo=.5)
    ht = H + 1.20; R += mansarda(-8.2, 8.2, ht, 4.4, .05, -1.6, ct, 'scaglie') + Pz(q for x in (-6., 2.) for q in abbaino(x, ht + .25, -.22, 1.2, 2.3, c1, ct * .9, g, True))
    for x in (-2., 6.): R += tornio([(1.0, -.4), (1.0, .2), (.84, .30), (.70, .26), (.66, 0), (.66, -.3)], 30, 'm', ORO * .97).t(T(x, ht + 1.95, -.32) @ RX(PI / 2)) + disco(.68, 30, 'vetro', np.array([.04, .055, .07])).t(T(x, ht + 1.95, -.40) @ RX(PI / 2)).luce(.8) + cubo(1.36, .07, .08, 'm', INF).t(T(x, ht + 1.91, -.34)) + cubo(.07, 1.36, .08, 'm', INF).t(T(x, ht + 1.27, -.34))
    R += dritta([(0, 0), (.16, .05), (.24, .22), (.1, .34), (0, .36)], -8.2, 8.2, ht + 4.3, ORO * .9).t(T(0, 0, -1.6))
    return R, dict(piani=[(-.4, HG + .4, (1.30, 0, 5.6, .62, 1)), (Q[0], 5.0, (.76, .38, 3.62, .42, 0)), (Q[1], 4.6, (.72, .70, 3.40, .42, 0)), (Q[2], 5.0, (.78, .60, 3.43, .42, 0))], balconi=[(HG, 1.0, 0)], fasce=[(HG - .86, .86, .44)], tende=None, sporto=(H - .30, 1.45, 1.15), tetto=(ht, 4.4, .05, -1.6), abbaini=[(0, .25, 3.05, .9), (1, .85, 2.2, 1.0)], baie=5, H=H, lesene=(HG + .1, H - .3, .46, .22))
CASE = dict(casa1=casa1, casa2=casa2, casa3=casa3)

# ================= the photograph =================
CB = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)
def scena(pz):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; k = 0; V, F, C, E = [], [], [], []
    for p in pz: f = p.f; f = np.hstack([f, f[:, -1:]]) if f.shape[1] == 3 else f; V.append(p.v); F.append(f + k); C.append(p.c); E.append(np.broadcast_to(0. if p.luce is None else np.asarray(p.luce, float), (len(p.v),))); k += len(p.v)
    V, F, C, E = np.concatenate(V) @ CB.T, np.concatenate(F), np.concatenate(C), np.concatenate(E); assert np.isfinite(V).all() and np.isfinite(C).all(); tri = F[:, 2] == F[:, 3]; cont = np.where(tri, 3, 4); start = np.concatenate([[0], np.cumsum(cont)[:-1]]); lo = F.ravel()[np.stack([np.ones(len(F), bool)] * 3 + [~tri], 1).ravel()]
    me = bpy.data.meshes.new('casa'); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(len(lo)); me.loops.foreach_set('vertex_index', lo.astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', start.astype(np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); me.update(calc_edges=True)
    a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.hstack([np.clip(C, 0, 1), np.ones((len(V), 1))]).astype(np.float32).ravel()); e = me.attributes.new('Em', 'FLOAT', 'POINT'); e.data.foreach_set('value', E.astype(np.float32)); o = bpy.data.objects.new('casa', me); sc.collection.objects.link(o)
    m = bpy.data.materials.new('m'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; P = next(q for q in N if q.type == 'BSDF_PRINCIPLED'); P.inputs['Roughness'].default_value = .9; P.inputs['Specular IOR Level'].default_value = 0; a = N.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; e = N.new('ShaderNodeAttribute'); e.attribute_name = 'Em'; L.new(a.outputs['Color'], P.inputs['Base Color']); P.inputs['Emission Color'].default_value = (1, 1, 1, 1); L.new(e.outputs['Fac'], P.inputs['Emission Strength']); me.materials.append(m); return sc, len(F)
def scatta(sc, nome, x0, x1, y0, y1, dens=D, giu=False): # straight from the front (giu: straight from above, y0 and y1 are then z)
    c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; W, H_ = x1 - x0, y1 - y0; c.ortho_scale = max(W, H_); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; c.clip_end = 90
    if giu: o.location = ((x0 + x1) / 2, -(y0 + y1) / 2, 60)
    else: o.location = ((x0 + x1) / 2, -40, (y0 + y1) / 2); o.rotation_euler = (PI / 2, 0, 0)
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = CAMP; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0; sc.view_settings.view_transform = 'Raw'; sc.render.resolution_x = round(W * dens); sc.render.resolution_y = round(H_ * dens); sc.render.resolution_percentage = 100; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.light_settings.distance = 2.6; v = sc.view_layers[0]; v.use_pass_diffuse_color = v.use_pass_normal = v.use_pass_ambient_occlusion = v.use_pass_position = v.use_pass_emit = True
    sc.render.image_settings.media_type = 'MULTI_LAYER_IMAGE'; sc.render.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; p = os.path.join(OUT, nome + '.exr'); sc.render.filepath = p; bpy.ops.render.render(write_still=True); L = {}; i = oiio.ImageInput.open(p); k = 0
    while i.seek_subimage(k, 0): L[i.spec().channelnames[0].split('.')[1]] = np.asarray(i.read_image(k, 0, 0, 3, oiio.FLOAT)); k += 1
    i.close(); os.remove(p); n = L['Normal']; n = n if giu else np.stack([n[..., 0], n[..., 2], -n[..., 1]], -1); po = L['Position']; return dict(col=L['Diffuse Color'], ao=L['Ambient Occlusion'][..., 0], n=n, z=po[..., 2] if giu else -po[..., 1], luce=L['Emission'][..., 0])
SPEC = {}
for n, f in CASE.items():
    R, q = f(); ht, a = q['tetto'][:2]; SPEC[n] = dict(q, alto=ht + a)
    if SOLO and n not in SOLO: continue
    sc, k = scena(R); dice(n, k, 'faces'); d = scatta(sc, n, -4, 4, -.4, ht + a + .3); np.savez(os.path.join(OUT, n + '.npz'), **{k_: v.astype(np.float32) for k_, v in d.items()}); dice(n, d['col'].shape, 'ao', round(float(d['ao'].mean()), 3))
json.dump(SPEC, open(os.path.join(OUT, 'spec.json'), 'w'))
