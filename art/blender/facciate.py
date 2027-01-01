# The houses of two courses are built with this kit: the city that folds (capovolta.py, course 104) and the streets of Rome (roma_case.py, course 90). Each front is modelled here for
# true, stone by stone, and photographed straight from the front by Cycles, twice: A = the wall with its hollows, without what stands out (which still throws its shade on it); B =
# everything. In the game (facciate.js) a house is a light shell: the wall with true hollows wears picture A; cornices, balconies, pediments, sills, shutters, awnings and dormers are
# simple solids that wear picture B from the front. So they keep their relief when they are seen from the side, which is how houses are seen from a road.
# A front is made of bays of 4 m; two of them are photographed (x from -4 to 4) and the shell repeats them as many times as it needs.
import sys, os, math, json, time, numpy as np, bpy, OpenImageIO as oiio
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, QUI + '/villa'); from kit import *
ARG = sys.argv[sys.argv.index('--') + 1:]; OUT = ARG[0]; CAMP = next((int(a) for a in ARG[1:] if a.isdigit()), 64); SOLO = next((a[5:].split(',') for a in ARG if a.startswith('only=')), None); t0 = time.time()
dice = lambda *a: print('RISULTATO', *a, round(time.time() - t0, 1), 's', flush=True); h = lambda s: np.array(srgb(int(s.lstrip('#'), 16))); mx = lambda a, b, t: np.asarray(a) + (np.asarray(b) - np.asarray(a)) * t; sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
# A colour is written as it must be SEEN in the game, in the sun: its conversion for the screen makes warm colours much stronger, so the plaster itself has to be paler (visto turns it round)
_I, _O = np.array([[.59719, .35458, .04823], [.07600, .90834, .01566], [.02840, .13383, .83777]]), np.array([[1.60475, -.53108, -.07367], [-.10208, 1.10813, -.00605], [-.00327, -.07276, 1.07602]]); SOLE = np.array([1.36, 1.19, 1.04]); _V = {}
def schermo(c, ex=.66): v = _I @ (np.asarray(c, float) * 1.08 * ex / .6); v = (v * (v + .0245786) - .000090537) / (v * (.983729 * v + .4329510) + .238081); v = np.clip(_O @ v, 0, 1); l = v @ [.2126, .7152, .0722]; return np.clip(np.maximum(l + (v - l) * 1.42, 0) * [1.06, 1., .92], 0, 1) ** (1 / 2.2)
def visto(s):
    if s not in _V:
        t = np.array([int(s.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)]); l = t ** 2.2; x = np.log(np.maximum(.012, (l + (l @ [.2126, .7152, .0722] - l) * .3) * 1.25 / SOLE)); best = (9, x)
        for _ in range(160):
            f = schermo(np.exp(x) * SOLE) - t; e = np.abs(f).sum()
            if e < best[0]: best = (e, x.copy())
            J = np.stack([(schermo(np.exp(x + d) * SOLE) - t - f) / 1e-3 for d in np.eye(3) * 1e-3], 1); x = np.clip(x - .4 * np.clip(np.linalg.solve(J.T @ J + 2e-3 * np.eye(3), J.T @ f), -.15, .15), -4.6, 0)
        _V[s] = np.clip(np.exp(best[1]), 0, .97)
    return _V[s]
B, D = 4.0, 36 # a bay, metres; dots for each metre of the picture
ORO, FERRO = h('#d9a53f'), h('#20282a'); INF = h('#f2ead8'); BAIE = (-6., -2., 2., 6.)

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
def lunetta(r, z, g, n=3): # the half round of glass over an arched window: a fan of thin bars, a warm light behind
    t = np.linspace(0, PI, 23); q = pelle(np.array([np.stack([r * k * np.cos(t), r * k * np.sin(t), np.full(23, z)], 1) for k in (1, .5, .02)]), 'v', np.array([.030, .042, .056]))[0]; q.luce = np.clip(.62 - .3 * np.hypot(q.v[:, 0], q.v[:, 1]) / r, 0, 1); q.mat = 'vetro'; R = Pz([q])
    for i in range(1, n + 1): a = PI * i / (n + 1); R += tubo([(.3 * r * math.cos(a), .3 * r * math.sin(a), z + .05), (r * math.cos(a), r * math.sin(a), z + .05)], .035, 5, 'm', INF, False)
    return R + cubo(2 * r, .09, .10, 'm', INF).t(T(0, -.04, z + .05)) + tubo([(.3 * r * math.cos(a), .3 * r * math.sin(a), z + .05) for a in np.linspace(0, PI, 11)], .035, 5, 'm', INF, False)
def portone(w, hh, z, col, tondo=True, r=None): # a great door in two leaves, with raised panels, a knocker; over it a fan of iron
    col = np.asarray(col); R = cubo(w, hh, .10, 'm', col * .8).t(T(0, 0, z - .05)); 
    for s in (-1, 1):
        R += cubo(.07, hh, .10, 'm', col * .7).t(T(s * .035, 0, z + .03))
        for y, a in ((.18, .16), (.40, .24), (.70, .24)): l = w / 2 - .30; R += cubo(l, hh * a, .09, 'm', col, b=.04).t(T(s * w / 4, hh * y - .05, z + .045)) + cubo(l - .26, hh * a - .26, .08, 'm', col * 1.12, b=.035).t(T(s * w / 4, hh * y + .08, z + .09))
        R += tornio([(.05, -.02), (.11, 0), (.11, .03), (.07, .05)], 12, 'm', ORO * .8).t(T(s * .30, hh * .42, z + .12) @ RX(PI / 2))
    if tondo: R += lunetta(r or w / 2, z, None, 5).t(T(0, hh, 0))
    return R
def inferriata(w, hh, z, c=FERRO): # the iron grate of the windows on the street
    R = Pz(); n = max(3, round(w / .24))
    for i in range(n + 1): R += tubo([(-w / 2 + w * i / n, 0, z), (-w / 2 + w * i / n, hh, z)], .022, 5, 'm', c, False)
    for y in np.linspace(.12, hh - .12, max(3, round(hh / .5))): R += cubo(w + .08, .05, .03, 'm', c).t(T(0, y, z))
    return R
def coppi(x0, x1, L, c, g, passo=.27, fila=.42): # old Roman tiles seen from above their slope: rows of half round tiles, each a little different
    R = Pz(); n = int(round((x1 - x0) / passo)); nr = int(round(L / fila)); R += piano((x0, 0, -.05), (x1 - x0, 0, 0), (0, L, 0), 'm', np.asarray(c) * .45)
    for j in range(nr):
        for i in range(n):
            x = x0 + (i + .5) * (x1 - x0) / n + .012 * g.normal(); y = (nr - 1 - j) * L / nr; k = 1 + .30 * (g.random() - .5) + .12 * math.sin(i * .7 + j * .31); cc = np.asarray(c) * k * np.array([1, 1 + .10 * (g.random() - .5), 1 + .2 * (g.random() - .5)]); t = np.linspace(0, PI, 7); a = (x1 - x0) / n * .47; P = np.array([np.stack([x - a * (1 - .10 * m) * np.cos(t), np.full(7, y + m * (L / nr) * 1.18), .055 * (1 - m) + .085 * (1 - .1 * m) * np.sin(t)], 1) for m in (0, 1)]); R += pelle(P[::1] if True else P, 'm', cc)
            R += poligono([(x - a * math.cos(s), y, .055 + .085 * math.sin(s)) for s in t], 'm', cc * .6)
    return R

# ================= a house: the same things said twice, once in full for the photograph, once in a few numbers for the shell of the game =================
# what the shell knows, dx from the middle of its bay (bay 2 = every bay): b box · t pediment · p moulding that runs along the front · c console · a awning · r railing · s shutter · d dormer
class Casa:
    def __init__(s, seme, muro, chiaro, baie=5): s.g = np.random.default_rng(seme); s.c, s.c1 = np.asarray(muro), np.asarray(chiaro); s.R = Pz(); s.E = []; s.F = []; s.baie = baie; s.tetto = None; s.extra = {}
    def base(s, p): s.R += p
    def spo(s, i, p, *E): # what stands out (i = which bay; None = all along)
        s.R += Pz(p).nodo('S')
        for e in E:
            if i is None or i in (1, 2): s.E.append([e[0], 2 if i is None else i - 1, *[round(float(v), 3) if isinstance(v, (float, np.floating)) else v for v in e[1:]]])
    def fin(s, i, y, al, w, a, hh, tipo='tende', righe=(.68,), prof=.42, st=.17, sp=.10, col=None): # a window in the bay i of the floor that goes from y to y + al
        xc = BAIE[i]; s.base(buco(xc - 2, xc + 2, y, y + al, xc - w / 2, xc + w / 2, y + a, y + a + hh, 'm', s.c if col is None else col, 0, prof) + finestra_dentro(w, hh, -prof, s.g, tipo).t(T(xc, y + a, 0)) + infisso(w, hh, -prof + .06, 2, righe).t(T(xc, y + a, 0)))
        if st: s.base(Pz(q for k in (-1, 1) for q in cubo(st, hh + .06, sp, 'm', s.c1, b=.015).t(T(xc + k * (w / 2 + st / 2), y + a - .03, sp / 2))) + cubo(w + 2 * st, st, sp, 'm', s.c1, b=.015).t(T(xc, y + a + hh, sp / 2)))
        if i in (1, 2): s.F.append([i - 1, w / 2, y + a, y + a + hh, prof, 0])
    def arco(s, i, y0, y1, r, ya, yi, prof=.6, col=None, l=.40, lz=.13, fondo=None): # an arch; fondo = what closes it
        xc = BAIE[i]; s.base(muro_arco(xc - 2, xc + 2, y0, y1, xc, r, ya, yi, 'm', s.c if col is None else col, prof) + (archivolto(xc, r, ya, l, lz, 'm', s.c1) if l else Pz()))
        if y0 < yi - 1e-3: s.base(piano((xc - 2, y0, 0), (4, 0, 0), (0, yi - y0, 0), 'm', s.c if col is None else col))
        if fondo is not None: s.base(fondo.t(T(xc, 0, 0)))
        if i in (1, 2): s.F.append([i - 1, r, yi, ya, prof, 1])
    def davanzale(s, i, y, w, p=.34, a=.17): s.spo(i, cubo(w, a, p, 'm', s.c1, b=.03).t(T(BAIE[i], y - a, p / 2 - .02)), ('b', -w / 2, w / 2, y - a, y, 0, p - .02))
    def cappello(s, i, y, w, p=.30, a=.24): s.spo(i, cubo(w, a, p, 'm', s.c1, b=.035).t(T(BAIE[i], y, p / 2)) + cubo(w - .2, .10, p * .6, 'm', s.c1).t(T(BAIE[i], y - .10, p * .3)), ('b', -w / 2, w / 2, y - .04, y + a, 0, p))
    def timpano(s, i, y, w, a, p, tondo=False, mens=True):
        xc = BAIE[i]; P = timpano(xc, y, w, a, p, 'm', s.c1, tondo)
        if mens: P += Pz(q for k in (-1, 1) for q in mensola_(xc + k * (w / 2 - .34), y - .02, .20, .52, p * .8, s.c1))
        s.spo(i, P, ('t', 0., w, y - .04, y + .20, y + .39 + a, p, int(tondo)), *([('c', k * (w / 2 - .34), .20, y - .04, .50, p * .8) for k in (-1, 1)] if mens else []))
    def scuri(s, i, y, w, hh, col, l=.72): # shutters: in the picture they lie flat on the wall, in the game each is turned by its own angle
        xc = BAIE[i]; s.spo(i, persiane(xc, y, w, hh, col, True, l), *[('s', k * (w / 2 + .20), k, y, y + hh, l, (.10, .10, .22, .42, .75)[s.g.integers(5)]) for k in (-1, 1)])
    def fiori(s, i, y, w, cs): s.spo(i, fiori(BAIE[i], y, w, .30, s.g, cs), ('b', -w / 2, w / 2, y - .02, y + .50, .12, .50))
    def balcone(s, y, p, l=None, i=None, mens=((-1.25, .30), (1.25, .30)), a=.26, ring=0, ma=.62, alto=1.0): # a slab on its consoles; l = half width (None: along the whole front)
        xs = BAIE if i is None else (BAIE[i],); w = 16.4 if l is None else 2 * l; R = cubo(w, a, p, 'm', s.c1, b=.04).t(T(0 if i is None else BAIE[i], y, p / 2)) + cubo(w - (0 if l is None else .16), .10, p - .10, 'm', s.c1).t(T(0 if i is None else BAIE[i], y - .10, p / 2 - .05)) + Pz(q for x in xs for dx, m in mens for q in mensola_(x + dx, y, m, ma, p * .80, s.c1)); e = (-2., 2.) if l is None else (-float(l), float(l))
        s.spo(i, R, ('b', *e, y - .06, y + a, 0, p), *[('c', dx, m, y - .06, ma - .06, p * .8) for dx, m in mens], *([] if ring is None else [('r', *e, y + a, y + a + alto, p - .07, ring)]))
    def fascia(s, y, pr, x0=-8.2, x1=8.2, sempl=None): # a moulding along the front; sempl = the few points the shell keeps
        pr = [(float(a), float(b)) for a, b in pr]; m = max(a for a, _ in pr); s.spo(None, dritta(pr, x0, x1, y, s.c1), ('p', [[round(a, 3), round(y + b, 3)] for a, b in (sempl or [pr[0], next(q for q in pr if q[0] >= m * .75), (m, pr[-1][1] - .02), (0., pr[-1][1] + .02)])], 0))
    def sporto(s, y, a, p, passo=2 / 3, dent=True): # the great cornice, seen also from below
        R = dritta([(0, 0), (.10, .02), (.13, .22), (.22, .30), (.24, .42)], -8.2, 8.2, y, s.c1)
        if dent:
            for x in np.arange(-8, 8, .25): R += cubo(.13, .16, .15, 'm', s.c1, 'XxyZ').t(T(x + .125, y + .30, .30))
        n = round(4 / passo)
        for i in range(-2 * n, 2 * n): R += mensola_((i + .5) * 4 / n, y + a * .74, .24, a * .34, p * .72, s.c1)
        R += dritta([(0, a * .40), (p * .80, a * .74), (p * .84, a * .78), (p * .84, a * .86), (p, a * .90), (p, a), (0, a + .06)], -8.2, 8.2, y, s.c1); s.sotto = (y + .42, y + a * .74, p * .84)
        s.spo(None, R, ('p', [[0, round(y, 3)], [.24, round(y + .42, 3)], [.28, round(y + a * .70, 3)], [round(p * .84, 3), round(y + a * .74, 3)], [round(p, 3), round(y + a, 3)], [0, round(y + a + .06, 3)]], 1))
    def tendone(s, i, w, y0, y1, p, c1, c2, n=9): s.spo(i, tenda_(BAIE[i], w, y0, y1, p, c1, c2, n), ('a', -w / 2, w / 2, y0, y1, p, .36))
    def lesene(s, y0, y1, half, d, R): s.spo(None, R, ('b', 2 - half, 2 + half, y0, y1, 0, d)) # pilasters between the bays: R = all of them, in full
    def abbaino(s, i, y, w, hh, ct, tondo, z=.12, dietro=-1.5): s.spo(i, abbaino(BAIE[i], y, z, w, hh, s.c1, ct, s.g, tondo), ('d', w / 2 + .30, y, y + hh + .24, y + hh + (.22 + (w / 2 + .58) * .70 if tondo else 1.25), z + .04, int(tondo), dietro, [round(float(v), 3) for v in ct]))
    def dati(s, **k): # everything the shell of this house needs
        righe = []
        for e in s.E:
            y = {'b': lambda: (e[4], e[5]), 't': lambda: (e[4], e[6]), 'p': lambda: (min(q[1] for q in e[2]), max(q[1] for q in e[2])), 'c': lambda: (e[4] - e[5], e[4]), 'a': lambda: (e[4] - e[7], e[5]), 's': lambda: (e[4], e[5]), 'd': lambda: (e[3], e[5]), 'v': lambda: (e[3], e[5])}.get(e[0], lambda: None)()
            if y: righe.append([y[0] - .05, y[1] + .05])
        righe.sort(); U = []
        for a, b in righe:
            if U and a < U[-1][1] + .25: U[-1][1] = max(U[-1][1], b)
            else: U.append([a, b])
        return dict(baie=s.baie, F=[[round(float(v), 3) for v in f] for f in s.F], E=s.E, righe=[[round(a, 3), round(b, 3)] for a, b in U], muro=[round(float(v), 3) for v in s.c], chiaro=[round(float(v), 3) for v in s.c1], **k)

# ================= the photographs =================
CB = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)
def oggetto(sc, pz, nome, m):
    k = 0; V, F, C, E = [], [], [], []
    for p in pz: f = p.f; f = np.hstack([f, f[:, -1:]]) if f.shape[1] == 3 else f; V.append(p.v); F.append(f + k); C.append(p.c); E.append(np.broadcast_to(0. if p.luce is None else np.asarray(p.luce, float), (len(p.v),))); k += len(p.v)
    if not V: return None
    V, F, C, E = np.concatenate(V) @ CB.T, np.concatenate(F), np.concatenate(C), np.concatenate(E); assert np.isfinite(V).all() and np.isfinite(C).all(); tri = F[:, 2] == F[:, 3]; cont = np.where(tri, 3, 4); start = np.concatenate([[0], np.cumsum(cont)[:-1]]); lo = F.ravel()[np.stack([np.ones(len(F), bool)] * 3 + [~tri], 1).ravel()]
    me = bpy.data.meshes.new(nome); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(len(lo)); me.loops.foreach_set('vertex_index', lo.astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', start.astype(np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); me.update(calc_edges=True)
    a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.hstack([np.clip(C, 0, 1), np.ones((len(V), 1))]).astype(np.float32).ravel()); e = me.attributes.new('Em', 'FLOAT', 'POINT'); e.data.foreach_set('value', E.astype(np.float32)); o = bpy.data.objects.new(nome, me); sc.collection.objects.link(o); me.materials.append(m); return o
def scena(pz): # two objects: the wall, and what stands out
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    m = bpy.data.materials.new('m'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; P = next(q for q in N if q.type == 'BSDF_PRINCIPLED'); P.inputs['Roughness'].default_value = .9; P.inputs['Specular IOR Level'].default_value = 0; a = N.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; e = N.new('ShaderNodeAttribute'); e.attribute_name = 'Em'; L.new(a.outputs['Color'], P.inputs['Base Color']); P.inputs['Emission Color'].default_value = (1, 1, 1, 1); L.new(e.outputs['Fac'], P.inputs['Emission Strength'])
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = CAMP; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0; sc.view_settings.view_transform = 'Raw'; sc.render.film_transparent = True; sc.render.resolution_percentage = 100; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.light_settings.distance = 2.6; v = sc.view_layers[0]; v.use_pass_combined = v.use_pass_diffuse_color = v.use_pass_normal = v.use_pass_ambient_occlusion = v.use_pass_emit = True; sc.render.use_persistent_data = True
    return sc, oggetto(sc, [p for p in pz if p.nodo != 'S'], 'muro', m), oggetto(sc, [p for p in pz if p.nodo == 'S'], 'sporge', m)
def scatta(sc, nome, x0, x1, y0, y1, dens=D, vista='fronte', quota=60): # straight from the front; 'sopra': from above, 'sotto': from below (y0 and y1 are then z, quota = the height of the eye)
    c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; W, H_ = x1 - x0, y1 - y0; c.ortho_scale = max(W, H_); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; c.clip_start = .01; c.clip_end = 90
    if vista == 'sopra': o.location = ((x0 + x1) / 2, -(y0 + y1) / 2, quota)
    elif vista == 'sotto': o.location = ((x0 + x1) / 2, -(y0 + y1) / 2, quota); o.rotation_euler = (PI, 0, 0)
    else: o.location = ((x0 + x1) / 2, -40, (y0 + y1) / 2); o.rotation_euler = (PI / 2, 0, 0)
    sc.render.resolution_x = round(W * dens); sc.render.resolution_y = round(H_ * dens); sc.render.image_settings.media_type = 'MULTI_LAYER_IMAGE'; sc.render.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; p = os.path.join(OUT, nome + '.exr'); sc.render.filepath = p; bpy.ops.render.render(write_still=True); L = {}; i = oiio.ImageInput.open(p); k = 0
    while i.seek_subimage(k, 0): s = i.spec(); L[s.channelnames[0].split('.')[1]] = np.asarray(i.read_image(k, 0, 0, s.nchannels, oiio.FLOAT)); k += 1
    i.close(); os.remove(p); n = L['Normal'][..., :3]; n = np.stack([n[..., 0], n[..., 2], -n[..., 1]], -1); al = L['Combined'][..., 3]; f = 1 / np.maximum(al, 1e-3)[..., None]
    return dict(col=np.clip(L['Diffuse Color'][..., :3] * f, 0, 1), ao=L['Ambient Occlusion'][..., 0] * f[..., 0], n=n * f, luce=L['Emission'][..., 0] * f[..., 0], al=al)
def lavora(CASE, TOPPE, D_TOPPE={}, nome='spec'): # every house: pictures A and B, the cornice from below, the corner; then the patches (roofs, sides, railings)
    SPEC = dict(case={}, toppe={})
    for n, f in CASE.items():
        C = f(); SPEC['case'][n] = q = C.fine; al = q['alto'] + .3; q['foto'] = [-.4, al]
        if hasattr(C, 'sotto'): q['sotto'] = [.24, round(C.sotto[2], 3)]
        if SOLO and n not in SOLO: continue
        sc, a, b = scena(C.R); X = {}
        X.update({'A_' + k: v for k, v in (b and setattr(b, 'visible_camera', False), scatta(sc, n, -4, 4, -.4, al))[1].items()}); b.visible_camera = True; X.update({'B_' + k: v for k, v in scatta(sc, n, -4, 4, -.4, al).items()})
        if hasattr(C, 'sotto'): y, yt, p = C.sotto; X.update({'S_' + k: v for k, v in scatta(sc, n, -4, 4, .24, p, vista='sotto', quota=y).items()})
        if 'cantone' in q: X.update({'C_' + k: v for k, v in scatta(sc, n, 8 - q['cantone'], 8, -.4, al).items()})
        np.savez(os.path.join(OUT, n + '.npz'), **{k: v.astype(np.float32) for k, v in X.items()}); dice(n, len(a.data.polygons), '+', len(b.data.polygons), 'faces;', X['A_col'].shape, 'rows', sum(b - a for a, b in q['righe']))
    for n, f in TOPPE.items():
        R, w, hh = f(); d = D_TOPPE.get(n, D); SPEC['toppe'][n] = [w, hh, d]
        if SOLO and n not in SOLO: continue
        sc, a, b = scena(R); X = scatta(sc, n, 0, w, 0, hh, d); np.savez(os.path.join(OUT, n + '.npz'), **{k: v.astype(np.float32) for k, v in X.items()}); dice('patch', n, X['col'].shape, 'cover', round(float(X['al'].mean()), 2))
    json.dump(SPEC, open(os.path.join(OUT, nome + '.json'), 'w')); dice('done')
