"""Gli scogli dell'Isola (game/isola.js). Disegno nostro, scolpito con le distanze:
  amante     uno dei due cigni di calcare bianco che con i colli fanno un cuore sopra la strada (l'altro e' lo stesso allo specchio): il becco di lichene arancione col nodo scuro, gli occhi chiusi, le ali un po' alzate, il verde solo sul dorso
  guardiano  le statue antiche della salita: corpo e testa staccati, perche' la testa gira
  colosso, testone, ala, muretto  in cima alla salita: la madre di tutti i guardiani, a cavallo della strada, che apre le ali; e il muretto lungo la salita
  scoglio_a, scoglio_b, scoglio_c  gli scogli della laguna, mangiati dall'onda alla base, col verde in cima
Misure in metri, x = lontano dalla strada, y = su (0 = il mare), z = avanti lungo la strada.
blender --background --python scogli.py -- cartella_uscita [lato del foglio] [only=a,b] [prova]
Scrive scogli.json (forme vicine e lontane), scogli.webp (colore) e scogli_n.webp (rilievo, nello spazio della forma)."""
import bpy, bmesh, sys, os, json, math, time, base64, numpy as np
ARG = sys.argv[sys.argv.index('--') + 1:]; OUT = ARG[0]; LATO = next((int(a) for a in ARG[1:] if a.isdigit()), 2048); PROVA = 'prova' in ARG; SOLO = next((a[5:].split(',') for a in ARG if a.startswith('only=')), None); T0 = time.time(); f4 = np.float32
def dice(*a): print('[%5.1f]' % (time.time() - T0), *a, flush=True)
A3 = lambda *q: np.array(q, float); vN = lambda a: a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-9)
def sm(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
TAV = np.random.default_rng(7).random(65536).astype(f4)
def rum(X, Y, Z, k, s=0): # soft noise in space, 0..1
    x, y, z = X * k + s * 17.31, Y * k + s * 31.73, Z * k + s * 7.97; i, j, l = np.floor(x), np.floor(y), np.floor(z); f, g, h = x - i, y - j, z - l; f, g, h = f * f * (3 - 2 * f), g * g * (3 - 2 * g), h * h * (3 - 2 * h); i, j, l = i.astype(np.int32), j.astype(np.int32), l.astype(np.int32); r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): r = r + TAV[((i + a) * 1619 + (j + b) * 31337 + (l + c) * 6971 + s * 1013) & 65535] * (f if a else 1 - f) * (g if b else 1 - g) * (h if c else 1 - h)
    return r
def fbm(X, Y, Z, k, n=3, s=0):
    r, a, q = 0., 1., 0.
    for i in range(n): r = r + a * rum(X, Y, Z, k, s + i); q += a; a *= .5; k *= 2.07
    return r / q
# ---------------- le distanze
def ell_(X, Y, Z, c, r): x, y, z = X - c[0], Y - c[1], Z - c[2]; a = np.sqrt((x / r[0]) ** 2 + (y / r[1]) ** 2 + (z / r[2]) ** 2); b = np.sqrt((x / r[0] ** 2) ** 2 + (y / r[1] ** 2) ** 2 + (z / r[2] ** 2) ** 2); return a * (a - 1) / np.maximum(b, 1e-6)
def ellr(X, Y, Z, c, E, r): x, y, z = X - c[0], Y - c[1], Z - c[2]; p = [x * e[0] + y * e[1] + z * e[2] for e in E]; return ell_(*p, (0, 0, 0), r)
def cap_(X, Y, Z, a, b, r0, r1, kz=1.): a, b = A3(*a), A3(*b); d = b - a; t = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1] + (Z - a[2]) * d[2]) / (d @ d), 0, 1); return np.sqrt((X - a[0] - t * d[0]) ** 2 + (Y - a[1] - t * d[1]) ** 2 + ((Z - a[2] - t * d[2]) * kz) ** 2) - (r0 + (r1 - r0) * t)
def fus(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def tag(a, b, k): return -fus(-a, -b, k)
def filo(X, Y, Z, L, kz=1., k=.6): # a chain of points (x, y, z, radius) melted together
    d = None
    for a, b in zip(L, L[1:]): c = cap_(X, Y, Z, a[:3], b[:3], a[3], b[3], kz); d = c if d is None else fus(d, c, k)
    return d
def strati(s, n): # layers of stone: -1 in the groove, +1 on the belly of the layer; no two of the same thickness
    q = s / 2.3 + .35 * np.sin(s * .9 + 1.3); return 1 - 2 * np.clip((np.abs(q - np.floor(q) - .5) * 2 - .55 + .25 * (n - .5)) / .45, 0, 1) ** 1.5
# ---------------- Gli Innamorati: due cigni, uno solo scolpito, a sinistra della strada, guarda verso x = 0 (l'altro e' lo stesso allo specchio). I due colli fanno un cuore e la strada ci passa in mezzo
AN = math.radians(63); HF, HU = A3(-math.cos(AN), -math.sin(AN), 0), A3(-math.sin(AN), math.cos(AN), 0); HC = A3(3.95, 30.7, 0); hp = lambda f, u, z=0.: HC + HF * f + HU * u + A3(0, 0, z) # HF: where the head looks; HU: its crown
def curva_(L, n): # a smooth line through the points
    P = A3(*L); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); R = []
    for i in range(1, len(Q) - 2):
        for t in np.arange(n) / n: a, b, c, d = Q[i - 1:i + 3]; R.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return [tuple(r) for r in R] + [tuple(P[-1])]
COLLO = curva_([(22.2, 7.2, 0, 6.3), (19.9, 11.4, 0, 5.0), (20.0, 15.2, 0, 3.85), (22.2, 19.5, 0, 3.05), (24.7, 24.2, 0, 2.62), (25.5, 29.3, 0, 2.38), (23.7, 34.1, 0, 2.22), (19.4, 37.5, 0, 2.12), (13.9, 38.2, 0, 2.05), (8.9, 36.2, 0, 2.05), (5.7, 33.2, 0, 2.15)], 3)
BECCO = [(*hp(2.2, .0), 2.02), (*hp(4.2, -.26), 1.72), (*hp(6.1, -.60), 1.46), (*hp(7.7, -.86), 1.28), (*hp(8.6, -1.02), 1.04)]; NODO = hp(3.30, 1.52); NOR = (1.12, 1.18, 1.0); OC = hp(.70, .62) # the knob at the root of the beak, the eye
VELE = [[A3(*p) for p in curva_(L, 2)] for L in ( # the long feathers of the raised wing, from the lowest to the highest: where they are born, where they go, their half width
    [(24, 7.6, 1.5), (35, 8.3, 1.85), (45.0, 11.6, 1.15)], [(24, 9.2, 1.5), (36, 10.5, 1.85), (47.0, 14.6, 1.15)], [(24, 10.8, 1.5), (36, 12.7, 1.85), (47.6, 17.6, 1.15)], [(24, 12.0, 1.5), (35.6, 14.8, 1.85), (46.8, 20.4, 1.15)], [(24.4, 13.0, 1.5), (34.8, 16.6, 1.8), (44.8, 22.8, 1.15)],
    [(25, 13.8, 1.5), (33.6, 18.0, 1.75), (41.9, 24.5, 1.1)], [(25.4, 14.4, 1.4), (32.2, 18.8, 1.65), (38.6, 25.3, 1.05)], [(25.6, 14.8, 1.3), (30.6, 19.0, 1.55), (35.2, 25.1, 1.0)], [(25.4, 14.8, 1.2), (28.9, 18.6, 1.4), (31.9, 23.9, .95)])]
def piano_(X, Y): return 7.15 - .30 * (Y - 9) + .6 * (1 - ((X - 34) / 13) ** 2) - .6 # how far from the middle the wing stands: it leans in towards the top
def lunghe(X, Y, z): # the long feathers, each one a little more outside than the one below
    d = None; p0 = piano_(X, Y); k = sm(8., 13.5, np.sqrt((X - 20) ** 2 + (Y - 8) ** 2)); p0 = p0 - 1.9 * (1 - k) # (they are born under the small feathers)
    for i, L in enumerate(VELE):
        dd = None
        for p, q in zip(L, L[1:]): v = q - p; t = np.clip(((X - p[0]) * v[0] + (Y - p[1]) * v[1]) / (v[0] ** 2 + v[1] ** 2), 0, 1); e = np.sqrt((X - p[0] - t * v[0]) ** 2 + (Y - p[1] - t * v[1]) ** 2); e = np.stack([e - p[2] - t * v[2], e]); dd = e if dd is None else np.where(e[0] < dd[0], e, dd)
        g = np.maximum(dd[0] + .45, 0); h = np.abs(z - p0 - .42 * i * k + .18 * (dd[1] / 1.8) ** 2) - .17 - .15 * sm(.30, .08, dd[1]); q = np.sqrt(g * g + np.maximum(h, 0) ** 2) - .45 + np.minimum(np.maximum(dd[0] + .45, h), 0); d = q if d is None else fus(d, q, .10) # (rounded edges; a thin shaft in the middle)
    return d
def spalla(X, Y, z): return fus(ellr(X, Y, z - 5.7 + .17 * (Y - 12), (26.6, 12.0, 0), (A3(.86, .51, 0), A3(-.51, .86, 0), A3(0, 0, 1)), (8.8, 6.3, 2.30)), ell_(X, Y, z, (28.5, 9.0, 5.0), (8.0, 4.8, 2.3)), 1.5) # the shoulder with the small feathers
def amante0(X, Y, Z):
    z = np.abs(Z); e1, e2 = A3(math.cos(.12), math.sin(.12), 0), A3(-math.sin(.12), math.cos(.12), 0); d = ellr(X, Y, Z, (31.5, 6.2, 0), (e1, e2, A3(0, 0, 1)), (14.4, 8.0, 7.7)); d = fus(d, ell_(X, Y, Z, (22.6, 6.8, 0), (7.9, 7.8, 7.2)), 4.)
    d = fus(d, filo(X, Y, Z, [(42.0, 9.0, 0, 4.0), (47.4, 11.2, 0, 1.9), (50.0, 12.3, 0, 1.0)], .55, 1.5), 2.2); d = fus(d, filo(X, Y, Z, COLLO[:9], 1., .9), 5.); d = fus(d, filo(X, Y, Z, COLLO[8:], 1., .9), .5) # the tail; the neck
    d = fus(d, ellr(X, Y, Z, HC, (HF, HU, A3(0, 0, 1)), (3.35, 2.42, 2.20)), 1.0); d = fus(d, ellr(X, Y, Z, hp(-.9, .2), (HF, HU, A3(0, 0, 1)), (2.7, 2.3, 2.20)), 1.2); d = fus(d, becco(X, Y, Z), .5); d = fus(d, ell_(X, Y, Z, NODO, NOR), .30) # a small long head, the beak, its knob
    d = fus(d, spalla(X, Y, z), 1.0); d = fus(d, lunghe(X, Y, z), .25) # the wings, raised like sails
    for p, r in (((31.5, -3.4, 0), (15.0, 4.6, 9.4)), ((40.5, -.7, 7.0), (5.2, 3.3, 3.6)), ((27.0, -.9, -8.2), (5.0, 3.2, 3.2))): d = fus(d, ell_(X, Y, Z, p, r), 1.4) # the rocks under the swan
    return d
def becco(X, Y, Z): f = (X - HC[0]) * HF[0] + (Y - HC[1]) * HF[1]; return filo(X, Y, Z, BECCO, 1., .6) + .22 * sm(3.5, 8.0, f) * (1.35 - 1.1 * np.minimum(np.abs(Z), 1.3)) # flatter and wider towards the point
def faccia(X, Y, Z): # how much we are on the beak, on the eye, on the knob; and on head and neck, where the stone is smooth
    b = becco(X, Y, Z); o = np.sqrt((X - OC[0]) ** 2 + (Y - OC[1]) ** 2 + (np.abs(Z) - 2.) ** 2); k = ell_(X, Y, Z, NODO, NOR); return b, o, k, np.minimum(filo(X, Y, Z, COLLO[6:], 1., .9), np.sqrt((X - HC[0]) ** 2 + (Y - HC[1]) ** 2 + Z * Z) - 3.2)
def occhio(X, Y, Z): # the closed eye: how far its line is (a calm curve)
    a, b, z = (X - OC[0]) * HF[0] + (Y - OC[1]) * HF[1], (X - OC[0]) * HU[0] + (Y - OC[1]) * HU[1], np.abs(Z); r = np.sqrt(a ** 2 + (b - .28) ** 2); return np.where((b < .10) & (z > 1.1), np.abs(r - .78), 9.)
def penne_(X, Y, Z): # the shoulder: rows of great round feathers that open like a fan, every row over the one behind it. 0..1: how high
    x, y, z = X - 18.6, Y - 6.2, np.abs(Z); ro = np.sqrt(x * x + y * y); an = np.arctan2(y, x) / 1.5708; r = ro / 3.15; k = np.floor(r); q = r - k
    def riga(j, s): n = np.maximum(np.round((j + 1.2) * 1.62), 1); u = an * n + .5 * (j % 2); return s + .42 * (np.abs(u - np.floor(u) - .5) * 2) ** 2
    w = sm(1.44, 1.36, riga(k - 1, q + 1)); h = (.34 + .66 * q / 1.44) * (1 - w) + (.34 + .66 * np.minimum((q + 1) / 1.44, 1)) * w; return h * sm(1.5, .95, spalla(X, Y, z)) * sm(3.4, 4.4, z) * sm(4.2, 5.4, Y)
def cenge(Y, X, Z, n1): s = Y + 3.4 * (n1 - .5) + .12 * X + .08 * Z; return s, np.sin(s * .92 + 1.1 * np.sin(s * .37 + .6)) # ledges: no two at the same distance
def roccia(X, Y, Z, d, liscio, fine, morso=2.3): # the stone: runnels that the rain has dug downwards, a few ledges, the notch the waves have eaten, and (fine) grain and cracks
    n1 = rum(X, Y, Z, .085, 3); s, c = cenge(Y, X, Z, n1); w = 1 - .85 * liscio; d = d - .17 * w * c - w * 1.30 * (rum(X, Y * .22, Z, .30, 11) - .5) - w * .75 * (rum(X, Y * .16, Z, .72, 21) - .5) - w * .9 * (rum(X, Y, Z, .13, 12) - .5); d = d + morso * np.exp(-((Y - .7) / 1.25) ** 2) * sm(6, 3, Y)
    if fine: d = d - .26 * w * (fbm(X, Y * .35, Z, 1.3, 3, 31) - .5) - .07 * (fbm(X, Y, Z, 3.6, 2, 41) - .5) + .13 * w * sm(.07, .0, np.abs(rum(X + 1.5 * n1, Y * .40, Z, .30, 51) - .5))
    return d
def sopra(g, X, Y, Z, e=.8): return (g(X, Y + e, Z) - g(X, Y - e, Z)) / (2 * e) # how much the great shape looks up
def cuscini(G, X, Y, Z): return G * (.22 + .62 * sm(.25, .75, rum(X, Y, Z, .62, 65)) + .18 * (rum(X, Y, Z, 1.9, 66) - .5))
def verde(ny, X, Y, Z, liscio, da=(7, 11)): return sm(.40, .62, ny + .50 * (rum(X, Y, Z, .30, 61) - .5) + .14 * (rum(X, Y, Z, 1.1, 62) - .5)) * sm(*da, Y) * (1 - sm(.25, .7, liscio))
def amante(X, Y, Z, fine=False):
    b, o, k, c = faccia(X, Y, Z); z = np.abs(Z); l = np.maximum.reduce([sm(.8, .05, b), sm(2.2, 1.4, o), sm(.6, .05, k), .94 * sm(3.0, .9, c)]); q = penne_(X, Y, Z); al = np.maximum(sm(.05, .3, q), sm(2.2, 1.3, lunghe(X, Y, z))); d = roccia(X, Y, Z, amante0(X, Y, Z), np.maximum(l, .90 * al + .78 * (1 - al) * (Y > 2.5)), fine, .75); d = d - (.62 if fine else .25) * q - .8 * cuscini(verde(sopra(amante0, X, Y, Z), X, Y, Z, dove_no(X, Y, Z, l, al)), X, Y, Z)
    d = d + .24 * sm(.24, .07, occhio(X, Y, Z)); f, u = (X - HC[0]) * HF[0] + (Y - HC[1]) * HF[1], (X - HC[0]) * HU[0] + (Y - HC[1]) * HU[1]; m = np.abs(u + .74 + .085 * (f - 3.)); return d + .16 * sm(.20, .05, m) * sm(.5, .1, b) * (f > 1.6) * sm(8.6, 8.2, f) # (the line of the mouth)
def dove_no(X, Y, Z, l, al): return np.maximum.reduce([l, 1. * (X < 25.5) * (Y > 3.5), al, 1. * (np.abs(Z) > 5.6) * (Y > 3.5)]) # no moss on neck, head, breast and feathers: only on the back and on the rocks
# ---------------- I Guardiani: statue antiche, guardano avanti (+z); la testa e' staccata e gira intorno a y
def scat_(X, Y, Z, c, h, r): q = [np.abs(a - b) - (k - r) for a, b, k in zip((X, Y, Z), c, h)]; return np.sqrt(sum(np.maximum(a, 0) ** 2 for a in q)) + np.minimum(np.maximum.reduce(q), 0) - r
def vecchia(X, Y, Z, d, fine, k=1.): # worn stone: broad dents, holes, cracks
    d = d - .16 * k * (fbm(X, Y, Z, .55, 2, 71) - .5) + .10 * k * sm(.74, .86, rum(X, Y, Z, 1.3, 72))
    if fine: d = d - .050 * (fbm(X, Y, Z, 2.6, 3, 73) - .5) + .045 * sm(.66, .80, rum(X, Y, Z, 5.1, 76)) + .07 * sm(.06, .0, np.abs(rum(X, Y * .7, Z, .55, 77) - .5))
    return d
def squame(a, b): # rows of round scales: a = how many rows down, b = how many scales across; each ends with an edge over the next one
    r = a + .12 * np.cos(b * .7); k = np.floor(r); q = r - k; u = b + .5 * (k % 2); v = np.abs(u - np.floor(u) - .5) * 2; return .08 + .92 * q * sm(1.0, .86, q + .46 * v * v)
def conci(a, y, la, al): # blocks laid in rows, each row moved by half a block: how far the nearest joint is
    r = np.floor(y / al); q = a / la + .5 * (r % 2); return np.minimum(np.abs(q - np.round(q)) * la, np.abs(y / al - np.round(y / al)) * al)
def corpo(X, Y, Z, fine=False):
    x = np.abs(X); d = fus(scat_(X, Y, Z, (0, 4.1, -.05), (1.95, 3.2, 1.45), 1.15), ell_(X, Y, Z, (0, 3.5, .65), (1.75, 2.5, 1.35)), .8); d = fus(d, ell_(x, Y, Z, (1.45, 5.8, -.1), (1.0, 1.25, 1.15)), .6); d = fus(d, cap_(X, Y, Z, (0, 5.6, 0), (0, 6.9, 0), 1.75, 1.45), .6)
    wy, wz = Y - 4.0, Z + .15; ala = ellr(x, Y, Z, (2.05, 3.9, -.15), (A3(.10, .99, -.05), A3(0, .05, 1), A3(.99, -.10, 0)), (2.75, 1.35, .46)); d = fus(d, ala, .10); k = (wy + .55 * (wz / 1.1) ** 2 + 3) / .82; d = d + .12 * sm(.22, .04, np.abs(k - np.floor(k) - .5)) * sm(.14, .0, ala) # the wings, three rows of feathers cut into the stone
    p = np.where(Z > .3, sm(1.35, 1.0, x / (.55 + .32 * np.clip(5.9 - Y, 0, 3))), 0) * sm(6.1, 5.7, Y) * sm(1.7, 2.1, Y); d = d - .17 * p * squame((6.2 - Y) / .74, X / .80) # and the scales on the breast
    for q in (.42, .86, 1.30): d = fus(d, cap_(x, Y, Z, (.86, 1.35, .9), (q, 1.18, 2.0), .36, .24), .12)
    b = scat_(X, Y, Z, (0, -1.1, .1), (3.0, 2.3, 2.55), .22); d = np.minimum(d, b + .10 * sm(.13, .03, conci(X + Z * .6, Y - .35, 1.5, .95))); return vecchia(X, Y, Z, d, fine) # (the plinth goes deep: the road climbs)
def piume_(): # five slender feathers that grow close together out of one tuft, the middle one the longest
    R = []
    for g, lu, r in ((0, 4.5, .40), (11, 4.15, .385), (-11, 4.15, .385), (22.5, 3.3, .35), (-22.5, 3.3, .35)):
        s, c = math.sin(math.radians(g)), math.cos(math.radians(g)); R.append([(s * lu * u * (1 + .12 * u) + .012 * g, 10.25 + c * lu * u, -.15 - .95 * u * u + .03 * abs(g) * (u - .5) * .6, r * w) for u, w in ((0, .80), (.25, 1.0), (.5, 1.02), (.75, .74), (.92, .36), (1, .08))])
    return R
PIU = piume_(); BEG = [(0, 8.35, 1.80, .74), (0, 8.00, 2.35, .58), (0, 7.45, 2.62, .36), (0, 7.02, 2.46, .12)]
ciuffo_ = lambda X, Y, Z: np.minimum.reduce([filo(X, Y, Z, L, 1.25, .3) for L in PIU])
ON, OE, OU = vN(A3(.55, .04, .84)), vN(A3(.84, 0, -.55)), A3(-.022, .999, -.034) # the eye: which way it looks, and its two directions
def occhio_(x, Y, Z): # the closed eye, a smile: how far the line is
    ox, oy, oz = x - 1.06, Y - 8.80, Z - 1.66; a = ox * OE[0] + oz * OE[2]; b = ox * OU[0] + oy * OU[1] + oz * OU[2]; h = ox * ON[0] + oy * ON[1] + oz * ON[2]; r = np.sqrt(a * a + b * b); l = np.where((b < .10) & (np.abs(h) < .8), np.abs(r - .50), 9.)
    for an in (-2.75, -2.25): p = (-math.cos(an), math.sin(an)); q = np.clip(a * p[0] + b * p[1], .50, .80); l = np.minimum(l, np.where(np.abs(h) < .8, np.sqrt((a - p[0] * q) ** 2 + (b - p[1] * q) ** 2) + .025, 9.))
    return l, r
def testa(X, Y, Z, fine=False):
    x = np.abs(X); d = fus(ell_(X, Y, Z, (0, 8.75, 0), (2.25, 2.2, 2.0)), cap_(X, Y, Z, (0, 6.55, 0), (0, 7.9, .05), 1.38, 1.7), .7); d = fus(d, ellr(x, Y, Z, (.98, 8.80, 1.50), (OE, OU, ON), (.80, .74, .42)), .22); l, r = occhio_(x, Y, Z); d = d + .11 * sm(.125, .03, l)
    gx, gy, gz = x - 1.84, Y - 7.78, Z - .78; d = fus(d, ell_(x, Y, Z, (1.62, 7.78, .70), (.72, .70, .72)), .2); d = fus(d, filo(X, Y, Z, BEG, 1., .4), .12); d = fus(d, cap_(X, Y, Z, (0, 7.72, 1.75), (0, 7.25, 2.10), .44, .20), .10); d = d + .06 * sm(.09, .02, np.abs(Y - 7.86 + .34 * np.clip(Z - 2, 0, 2))) * sm(.25, .0, filo(X, Y, Z, BEG)); d = fus(d, ell_(X, Y, Z, (0, 10.45, -.1), (1.25, .95, .85)), .5)
    return fus(vecchia(X, Y, Z, d, fine, .7), ciuffo_(X, Y, Z) - (.03 * (fbm(X, Y, Z, 3.1, 2, 81) - .5) if fine else 0), .12)
# ---------------- Il Colosso: la statua grande in cima alla salita, seduta a cavallo della strada (x = 0 il mezzo della strada, y = 0 la strada); testa e ali sono staccate
KT = 2.9; PERNO_T, PERNO_A = A3(0, 22.3, .3), A3(14.6, 20.6, .4)
def volta(X, Y): return np.sqrt(X ** 2 + (np.maximum(Y - 3.5, 0) * 1.85) ** 2) - 15.7 # the opening for the road: 31 m wide, 12 m high
def petto(X, Y, Z): x = np.abs(X); return sm(11.2, 10.0, x) * sm(12.9, 13.9, Y + .012 * X * X) * sm(21.9, 21.1, Y + .022 * X * X) * (Z > 1.5)
def colosso(X, Y, Z, fine=False):
    x = np.abs(X); v = volta(X, Y); d = ell_(X, Y, Z, (0, 16.6, -.4), (15.6, 9.2, 7.6)); d = fus(d, ell_(x, Y, Z, (18.2, 10.6, -.3), (7.4, 10.4, 7.0)), 3.5); d = fus(d, ell_(X, Y, Z, (0, 17.2, 2.4), (10.4, 7.8, 7.0)), 2.2); d = fus(d, cap_(X, Y, Z, (0, 19, 0), (0, 22.2, .3), 7.6, 5.3), 3.0)
    d = fus(d, ell_(x, Y, Z, (14.2, 20.2, .2), (3.7, 3.6, 3.5)), 1.4); co = np.sqrt(X ** 2 + (Z - .3) ** 2); d = fus(d, np.maximum(np.abs(co - 5.0) - .75, np.abs(Y - 21.9) - .55), .3) # the shoulders, and the collar on which the head turns
    for q in (-2.9, 0, 2.9): d = fus(d, filo(x, Y, Z, [(21.3, 8.0, 1.6, 2.3), (21.3 + .75 * q, 6.7, 5.6, 1.25), (21.3 + 1.05 * q, 6.3, 8.2, 1.0), (21.3 + 1.15 * q, 5.7, 9.9, .62), (21.3 + 1.17 * q, 4.5, 10.5, .14)], 1., .5), .35) # three toes for each foot
    d = d - .62 * petto(X, Y, Z) * squame((23.4 - Y) / 2.25, X / 2.5) # the scales on the breast, softer ones on the thighs
    c_ = np.arctan2(x - 18.2, np.maximum(Z + .3, .01)); d = d - .40 * sm(18.6, 17.2, Y) * sm(6.8, 8.6, Y) * sm(12.6, 13.8, x) * (Z > -1) * squame((18.6 - Y) / 2.5, c_ * 7.2 / 2.7)
    an = np.arctan2(np.maximum(Y - 3.5, 0) * 1.85, x) / (math.pi / 2); a7 = an * 8.5; fa = sm(2.45, 2.25, v) * (Y > 5.2); d = d - .42 * fa + .22 * fa * sm(.10, .03, np.minimum(np.abs(a7 - np.round(a7)), np.abs(v - 2.05) * .5 + .02)) # the arch of cut stones round the opening
    d = tag(d, -v, .35); b = scat_(x, Y, Z, (21.5, -4.6, .9), (5.8, 10.0, 7.9), .45); d = np.minimum(d, b + .22 * sm(.24, .07, conci(x + Z * .7, Y, 3.9, 2.3))); return vecchia(X * .42, Y * .42, Z * .42, d * .42, fine) / .42
def testone(X, Y, Z, fine=False): return KT * testa(X / KT, Y / KT + 6.35, Z / KT, fine) # the same face as the guardians: she is the mother of all of them
POLSO = A3(10.4, 3.7)
def penne_ala(): # the open wing, x = away from the body, y = up: (base, angle, length, half width, how far forward)
    L = []
    for i in range(7): L.append((POLSO + (.5 - .55 * i, -.15 - .42 * i), 7 - 12.2 * i, 15.2 - .36 * i, 1.34, .10 * (i % 2) - .05, .40))
    for j in range(5): t = (j + 1) / 5.6; L.append((POLSO * (1 - t) + (-.9, -1.1), -79 - 2.6 * j, 11.8 - .35 * j, 1.30, .10 * (j % 2) - .05, .40))
    for s in (-1, 1):
        for i in range(7): L.append((POLSO + (.1 - .62 * i, -.15 - .36 * i), 2 - 12.2 * i, 8.0 - .25 * i, 1.18, s * .52, .30))
        for j in range(5): t = (j + .75) / 5.6; L.append((POLSO * (1 - t) + (-.9, -.9), -80 - 2.4 * j, 6.4 - .2 * j, 1.15, s * .52, .30))
        for i in range(5): L.append((POLSO + (-.2 - .9 * i, .0 - .35 * i), -4 - 17 * i, 4.2, 1.05, s * .92, .30))
        for j in range(4): t = (j + .9) / 4.8; L.append((POLSO * (1 - t) + (-.4, -.5), -82 - 2 * j, 3.3, 1.05, s * .92, .30))
    return L
PENNE = penne_ala()
def ala(X, Y, Z, fine=False):
    d = filo(X, Y, Z, [(-1.2, -.6, 0, 2.5), (4.2, 1.7, 0, 1.95), (POLSO[0], POLSO[1], 0, 1.55), (15.6, 4.9, 0, .75)], 1.15, 1.)
    for (b, an, L, w, z0, h) in PENNE:
        c, s = math.cos(math.radians(an)), math.sin(math.radians(an)); a, k = (X - b[0]) * c + (Y - b[1]) * s, -(X - b[0]) * s + (Y - b[1]) * c; w_ = w * (.70 + .30 * sm(0, .55, a / L)); q = np.sqrt((a - np.clip(a, w, L - w)) ** 2 + k ** 2) - w_; z = np.abs(Z - z0) - h * (1 - .42 * np.clip(k / w, -1, 1) ** 2) - .10 * sm(.22, .06, np.abs(k)) * (a < L - .5); e = np.sqrt(np.maximum(q, 0) ** 2 + np.maximum(z, 0) ** 2) + np.minimum(np.maximum(q, z), 0) - .08
        e = e + .07 * sm(.10, .0, np.abs(((a - .9 * np.abs(k)) / 1.35) % 1 - .5)) * sm(.2, .5, np.abs(k)) if fine else e; d = fus(d, e, .10)
    return vecchia(X * .5, Y * .5, Z * .5, d * .5, fine, .7) / .5
MUR = [.80, .62, .86, .70, .50] # the low wall along the climb: five worn blocks in 8 m
def muretto(X, Y, Z, fine=False):
    k = np.clip(np.floor((X + 4) / 1.6), 0, 4).astype(int); al = np.take(MUR, k); u = X + 4 - 1.6 * k - .8; d = scat_(u, Y, Z + .05 * (k % 2), (0, al / 2 - .75, 0), (.79, al / 2 + .75, .46), .15); return vecchia(X + 31, Y, Z, d, fine, .55)
# ---------------- gli scogli della laguna
def scoglio(C, seme, alto, morso=1.7):
    def g(X, Y, Z):
        d = None
        for c, r in C: q = ell_(X, Y, Z, c, r); d = q if d is None else fus(d, q, .7)
        return tag(d, Y - alto, 1.5)
    def f(X, Y, Z, fine=False): k = (rum(X + seme * 37, Y * .10, Z, .55, 7) - .5) * 1.5; return roccia(X + seme * 37, Y, Z + seme * 11, g(X, Y, Z) - k, .0, fine, morso) - cuscini(verde(sopra(g, X, Y, Z), X, Y, Z, 0 * X, (2., 3.6)), X, Y, Z)
    f.g = g; return f
FORME = {'amante': (amante, (-1.2, -7, -12), (52.5, 42, 11.4), .36, 7000, (0, 0, .5, .5)), 'corpo': (corpo, (-3.6, -3.7, -3), (3.6, 7.8, 3.2), .13, 2100, (.5, 0, .25, .25)), 'testa': (testa, (-3.7, 5.0, -2.9), (3.7, 14.8, 3.7), .13, 2300, (.75, 0, .25, .25)),
    'scoglio_a': (scoglio([((-.5, 2, 0), (4.6, 14.5, 4.2)), ((3.6, 1, 1.0), (3.4, 11.0, 3.2)), ((-4.4, 0, 1.0), (3.0, 7.6, 3.2)), ((1.5, 0, -3.4), (3.1, 6.2, 2.4)), ((6.6, -1, -.6), (2.4, 5.2, 2.5))], 1, 16.2), (-11, -4, -9), (12, 19, 9), .30, 2300, (.5, .25, .25, .25)),
    'scoglio_b': (scoglio([((-3.4, 0, 0), (4.0, 7.2, 3.4)), ((.4, -1, 1.2), (3.2, 5.2, 2.8)), ((5.0, -1, .2), (3.2, 6.2, 3.0)), ((-6.6, -1, 1.4), (2.3, 3.9, 2.3))], 2, 6.6, 1.3), (-11, -4, -8), (11, 9, 8), .28, 1500, (.75, .25, .25, .125)), 'scoglio_c': (scoglio([((0, 0, 0), (2.8, 3.9, 2.4)), ((2.6, -1, 1.0), (2.0, 3.3, 1.9)), ((-2.3, -1, .8), (1.7, 2.6, 1.7))], 3, 3.6, .55), (-6, -3, -6), (7, 6, 6), .2, 800, (.75, .375, .25, .125)),
    'colosso': (colosso, (-29, -15, -9.5), (29, 27, 11.5), .36, 5200, (0, .5, .375, .5)), 'testone': (testone, (-10.8, -4.4, -8.6), (10.8, 24.6, 10.8), .34, 3600, (.375, .5, .375, .5)), 'ala': (ala, (-4.5, -14.5, -2.6), (27.5, 7.5, 2.6), .26, 2600, (.75, .5, .25, .375)), 'muretto': (muretto, (-4.3, -1.8, -.9), (4.3, 1.2, .9), .09, 320, (.75, .875, .25, .125))}
# ---------------- i colori, come si devono vedere nel gioco
_I, _O = np.array([[.59719, .35458, .04823], [.07600, .90834, .01566], [.02840, .13383, .83777]]), np.array([[1.60475, -.53108, -.07367], [-.10208, 1.10813, -.00605], [-.00327, -.07276, 1.07602]]); SOLE = np.array([1.30, 1.20, 1.08]); _V = {}
def schermo(c, ex=.58): v = _I @ (np.asarray(c, float) * 1.08 * ex / .6); v = (v * (v + .0245786) - .000090537) / (v * (.983729 * v + .4329510) + .238081); v = np.clip(_O @ v, 0, 1); l = v @ [.2126, .7152, .0722]; return np.clip(np.maximum(l + (v - l) * 1.42, 0) * [1.06, 1., .92], 0, 1) ** (1 / 2.2)
def visto(s): # a colour written as it must be seen in the sun of the island
    if s not in _V:
        t = np.array([int(s.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)]); l = t ** 2.2; x = np.log(np.maximum(.012, (l + (l @ [.2126, .7152, .0722] - l) * .3) * 1.25 / SOLE)); best = (9, x)
        for _ in range(160):
            f = schermo(np.exp(x) * SOLE) - t; e = np.abs(f).sum()
            if e < best[0]: best = (e, x.copy())
            J = np.stack([(schermo(np.exp(x + d) * SOLE) - t - f) / 1e-3 for d in np.eye(3) * 1e-3], 1); x = np.clip(x - .4 * np.clip(np.linalg.solve(J.T @ J + 2e-3 * np.eye(3), J.T @ f), -.15, .15), -4.6, 0)
        _V[s] = np.clip(np.exp(best[1]), 0, .92)
    return _V[s]
def tinte(nome, P, N, d):
    if nome == 'testone': return tinte('testa', P / KT + A3(0, 6.35, 0), N, d)
    X, Y, Z = P.T.astype(f4); x = np.abs(X); ny = N[:, 1]; C = np.repeat(visto('#ecdcb8')[None], len(P), 0); mx = lambda s, k: C + (visto(s) - C) * np.clip(np.broadcast_to(k, (len(P),)), 0, 1)[:, None]; n1, n2, n3 = fbm(X, Y, Z, .17, 2, 91), fbm(X, Y, Z, .7, 2, 92), fbm(X, Y, Z, 2.9, 2, 93)
    if nome in ('corpo', 'testa', 'colosso', 'ala', 'muretto'):
        if nome in ('colosso', 'ala'): n1, n2, n3 = fbm(X, Y, Z, .09, 2, 91), fbm(X, Y, Z, .26, 2, 92), fbm(X, Y, Z, 1.1, 2, 93)
        C = np.repeat(visto('#d3bf9c')[None], len(P), 0); C = mx('#b9a685', .55 * sm(.40, .70, n2)); C = mx('#e2d2b0', .45 * sm(.48, .74, n3)); C = mx('#a08f78', .22 * sm(.55, .75, rum(X * 1.6, Y * .25, Z * 1.6, 1.2, 94) if nome not in ('colosso', 'ala') else .5)) # (clean stone: the shade and the moss do the rest)
        if nome == 'testa':
            c = ciuffo_(X, Y, Z); l, r = occhio_(x, Y, Z); g = np.sqrt((x - 1.84) ** 2 + (Y - 7.78) ** 2 + (Z - .78) ** 2); b = filo(X, Y, Z, BEG, 1., .4); C = mx('#f0cf7e', .80 * sm(1.0, .45, np.sqrt((X / 2.3) ** 2 + ((Y - 9.05) / 1.75) ** 2) + .35 * (n2 - .5)) * sm(-.3, .9, Z)); C = mx('#f4c94f', .92 * sm(.22, .02, c) * sm(9.9, 10.5, Y + .3 * (n3 - .5))); C = mx('#fbe49a', .6 * sm(.22, .02, c) * sm(12.2, 14.2, Y + (n3 - .5)))
            C = mx('#ec8434', .96 * sm(.80, .62, g + .10 * (n3 - .5))); C = mx('#a8937c', .92 * sm(.10, .0, b)); C = mx('#c9b79f', .5 * sm(.10, .0, b) * sm(.30, .08, np.abs(X))); C = mx('#5d4938', .8 * sm(.075, .02, np.abs(Y - 7.86 + .34 * np.clip(Z - 2, 0, 2))) * sm(.18, .0, b)); C = mx('#4b372a', .95 * sm(.115, .05, l))
        if nome == 'colosso': w = volta(X, Y); C = mx('#dccba9', .55 * sm(2.5, 2.2, w) * sm(-.3, .1, w) * (Y > 5)); C = mx('#a08f78', .28 * sm(.52, .74, rum(X, Y * .18, Z, .5, 95)) * sm(.5, .1, np.abs(ny)))
        cons = sm(.34, .52, n3 + .35 * (n2 - .5)) # (where the paint has held)
        if nome == 'ala': z = np.abs(Z); C = mx('#3fa095', .80 * cons * sm(.86, .98, z)); C = mx('#f3e7cb', .75 * sm(.42, .56, z) * sm(.95, .85, z)); q = np.sqrt((X - POLSO[0] + 4) ** 2 + (Y - POLSO[1] - 1) ** 2); C = mx('#f1c552', .80 * cons * sm(15.2, 17.2, q) * (z < .6))
        if nome == 'corpo': C = mx('#3fa095', .72 * cons * sm(1.9, 2.15, x) * sm(4.6, 5.4, Y + .5 * (Z / 1.1) ** 2)); C = mx('#f3e7cb', .5 * (Z > .6) * sm(1.5, 1.1, x) * sm(1.9, 2.4, Y) * sm(6, 5.6, Y))
        if nome == 'colosso': co = np.sqrt(X ** 2 + (Z - .3) ** 2); C = mx('#3fa095', .8 * cons * sm(1.0, .7, np.abs(Y - 21.9)) * sm(4.9, 5.2, co) * sm(6.6, 6.2, co)); C = mx('#f3e7cb', .6 * petto(X, Y, Z))
        alto_ = {'colosso': 40, 'ala': 40, 'muretto': 40}.get(nome, 9.8); mu = sm(.50, .78, ny + .5 * (n2 - .5)) * sm(.40, .62, n1 + .25 * n2) * (1 - sm(alto_ - .4, alto_ + .4, Y)) + (.8 * sm(1.35, .7, Y) * sm(.45, .62, n2) if nome != 'ala' else 0); C = mx('#86a04c', .85 * mu); C = mx('#a9bd62', .6 * mu * sm(.5, .7, n3)); return C
    if nome == 'amante': b, o, kn, c = faccia(X, Y, Z); l = np.maximum.reduce([sm(.8, .05, b), sm(2.2, 1.4, o), sm(.6, .05, kn), .93 * sm(3.0, .9, c)]); q = penne_(X, Y, Z); al = np.maximum(sm(.05, .3, q), sm(2.2, 1.3, lunghe(X, Y, np.abs(Z)))); C = np.repeat(visto('#f7f0de')[None], len(P), 0)
    else: l = np.zeros(len(P))
    s, k = cenge(Y, X, Z, rum(X, Y, Z, .085, 3)); w = (1 - .85 * l) * (.40 if nome == 'amante' else 1); C = mx('#e3c79b', .55 * w * sm(.1, .9, k)); C = mx('#dca877', .62 * w * sm(.56, .74, rum(X, Y * .30, Z, .21, 96))); C = mx('#f4e9cf', .6 * sm(.5, .72, n2)); C = mx('#c9bfaa', .50 * w * sm(.50, .70, n1)); C = mx('#b0a693', .28 * w * sm(.58, .74, rum(X * 1.3, Y * .13, Z * 1.3, .8, 95)) * sm(.75, .2, np.abs(ny)))
    if nome == 'amante':
        f, u = (X - HC[0]) * HF[0] + (Y - HC[1]) * HF[1], (X - HC[0]) * HU[0] + (Y - HC[1]) * HU[1]; C = mx('#dfd2b8', .45 * sm(.62, .40, q) * sm(.1, .3, q)); C = mx('#fffaf0', .5 * sm(.70, .98, q)); C = mx('#f6dfae', .42 * sm(5.5, 2.6, np.abs(f - .4) + .9 * (n2 - .5)) * sm(3.0, .6, c)) # in the joints of the feathers the shade of time; on the head a breath of gold
        C = mx('#e9913c', .96 * sm(.20, .04, b + .12 * (n3 - .5)) * sm(2.9, 3.3, f + .35 * (n3 - .5))); C = mx('#f2ab57', .5 * sm(.2, .04, b) * sm(.45, .7, n3) * sm(3.2, 3.6, f)); lo = np.abs(u - .30 - .10 * (f - 1.)) - .10 - .36 * np.maximum(f - 1.0, 0); C = mx('#54423a', .94 * np.maximum(sm(.30, .02, kn), sm(.10, -.06, lo) * sm(.85, 1.15, f) * sm(3.45, 3.05, f) * sm(.9, .3, np.minimum(b, c - .2)))) # the beak of orange lichen; dark the knob, and the bare skin between the eye and the beak
        C = mx('#54423a', .8 * sm(.16, .05, np.abs(u + .74 + .085 * (f - 3.))) * sm(.4, .1, b) * (f > 2.8)); C = mx('#4a3a30', .8 * sm(.34, .16, np.sqrt((f - 5.0) ** 2 + ((u - .32) * 1.9) ** 2)) * sm(.5, .1, b)); C = mx('#45342a', .96 * sm(.19, .09, occhio(X, Y, Z))) # mouth, nostril, eye
    v = verde(sopra(amante0, X, Y, Z), X, Y, Z, dove_no(X, Y, Z, l, al)) if nome == 'amante' else verde(sopra(FORME[nome][0].g, X, Y, Z), X, Y, Z, 0 * X, (2., 3.6))
    C = mx('#5f8f36', v); C = mx('#8dbb4c', .8 * v * sm(.42, .66, n3)); C = mx('#3f6f30', .7 * v * sm(.60, .40, n2)); C = mx('#c9d873', .35 * v * sm(.62, .8, n3))
    h = Y + .8 * (n2 - .5); C = mx('#8f8a66', .85 * sm(2.3, 1.3, h)); C = mx('#5f6a4b', .8 * sm(1.15, .45, h)); C = mx('#7fa58c', .8 * sm(.1, -.6, h)); return C
# ---------------- dalla distanza alla rete: un punto per casella
def rete_(f, lo, hi, h):
    lo, hi = A3(*lo), A3(*hi); n = np.ceil((hi - lo) / h).astype(int) + 1; ax = [(lo[i] + h * np.arange(n[i])).astype(f4) for i in range(3)]; F = np.empty(n, f4)
    for i in range(0, n[0], 24): F[i:i + 24] = f(*np.meshgrid(ax[0][i:i + 24], ax[1], ax[2], indexing='ij'))
    m = n - 1; idx = lambda J: (J[:, 0] * m[1] + J[:, 1]) * m[2] + J[:, 2]; S, K = np.zeros((m.prod(), 3)), np.zeros(m.prod()); ed = []
    for a in range(3):
        G = np.moveaxis(F, a, 0); u, v = G[:-1], G[1:]; M = (u < 0) != (v < 0); t = u / np.where(M, u - v, 1); I = np.argwhere(np.moveaxis(M, 0, a)); q = tuple(I.T); p = I.astype(float); p[:, a] += np.moveaxis(t, 0, a)[q]; b, c = (a + 1) % 3, (a + 2) % 3; L, ok = [], np.ones(len(I), bool)
        for db, dc in ((1, 1), (0, 1), (0, 0), (1, 0)): J = I.copy(); J[:, b] -= db; J[:, c] -= dc; g = (J >= 0).all(1) & (J < m).all(1); k = idx(J); np.add.at(S, k[g], p[g]); np.add.at(K, k[g], 1); L.append(k); ok &= g
        ed.append((np.stack(L, 1)[ok], np.moveaxis(u < 0, 0, a)[q][ok]))
    V = np.flatnonzero(K); ID = np.full(len(K), -1); ID[V] = np.arange(len(V)); P = lo + h * S[V] / K[V][:, None]; Q = np.concatenate([np.where(d[:, None], q, q[:, ::-1]) for q, d in ed]); return P, ID[Q]
def pendio(f, P, e=.05): p = P.T.astype(f4); return vN(np.stack([f(*(p + (e * np.eye(3)[i][:, None]).astype(f4))) - f(*(p - (e * np.eye(3)[i][:, None]).astype(f4))) for i in range(3)], 1).astype(float))
def oggetto(nome, P, Q, smooth=True): me = bpy.data.meshes.new(nome); me.from_pydata(P.tolist(), [], Q.tolist()); me.update(); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); me.polygons.foreach_set('use_smooth', [smooth] * len(me.polygons)); return o
def magra(o, tri): # fewer triangles, where the shape can bear it
    n = sum(len(p.vertices) - 2 for p in o.data.polygons); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = min(1, tri / n); m.use_collapse_triangulate = True; bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.modifier_apply(modifier='d'); return o
def legge(o): me = o.data; me.calc_loop_triangles(); P = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', P); I = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('vertices', I); return P.reshape(-1, 3), I.reshape(-1, 3)
def pulito(): bpy.ops.wm.read_factory_settings(use_empty=True); return bpy.context.scene
if __name__ == '__main__' and PROVA: # a quick look at the shape alone, from the road
    sc = pulito(); nome = (SOLO or ['amante'])[0]; f, lo, hi = FORME[nome][:3]; P, Q = rete_(f, lo, hi, .27 if nome == 'amante' else .45); dice(nome, 'punti', len(P)); O = []
    col = lambda P: np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1)
    for sg in (1, -1): o = oggetto(nome + str(sg), col(P * (sg, 1, 1)), Q if sg > 0 else Q[:, ::-1]); O.append(o)
    m = bpy.data.materials.new('m'); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (.62, .55, .42, 1); b.inputs['Roughness'].default_value = .95
    for o in O: o.data.materials.append(m)
    bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, 1.6)); pi = bpy.context.object; pi.scale = (.05, 1, 1); bpy.ops.mesh.primitive_plane_add(size=900, location=(0, 0, 0)); w = bpy.context.object; mw = bpy.data.materials.new('w'); mw.use_nodes = True; next(n for n in mw.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.05, .35, .36, 1); w.data.materials.append(mw)
    wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; bg = next(n for n in wo.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.45, .68, 1, 1); bg.inputs[1].default_value = .9
    su = bpy.data.lights.new('s', 'SUN'); su.energy = 3.6; su.angle = .02; so = bpy.data.objects.new('s', su); sc.collection.objects.link(so); so.rotation_euler = __import__('mathutils').Vector((.62, .55, .72)).to_track_quat('Z', 'Y').to_euler(); sc.render.engine = 'CYCLES'; sc.cycles.samples = 20; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = -.2
    ca = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', ca); sc.collection.objects.link(co); sc.camera = co; from mathutils import Vector
    for i, (p, q, fo, W, H) in enumerate((((0, 150, 7), (0, 0, 15), 40, 420, 720), ((0, 62, 7), (0, 0, 17), 62, 420, 720), ((-58, 58, 24), (-30, 0, 13), 40, 620, 720))):
        co.location = p; co.rotation_euler = (Vector(q) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); ca.sensor_fit = 'VERTICAL'; ca.angle = math.radians(fo); sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.filepath = f'{OUT}/prova_{i}.png'; bpy.ops.render.render(write_still=True); dice('vista', i)

# ---------------- il forno: per ogni punto del foglio la forma fine, la sua luce e il suo colore
def svolge(o): # opens the shape on a square
    bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.006, area_weight=.3); bpy.ops.uv.pack_islands(rotate=True, margin=.006); bpy.ops.object.mode_set(mode='OBJECT')
    me = o.data; me.calc_loop_triangles(); n = len(me.loops); uv = np.empty(n * 2); me.uv_layers.active.data.foreach_get('uv', uv); vi = np.empty(n, int); me.loops.foreach_get('vertex_index', vi); tr = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('loops', tr); P = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', P); N = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('normal', N); return P.reshape(-1, 3), N.reshape(-1, 3), uv.reshape(-1, 2), vi, tr.reshape(-1, 3)
def cuoce(nome, f, P, N, uv, vi, tr, W, H): # W x H points: where each one lies on the shape
    dove = np.zeros((H, W, 3), f4); pieno = np.zeros((H, W), bool); ver = np.zeros((H, W, 3), f4)
    for t in tr:
        q = uv[t] * (W, H) - .5; x0, y0 = np.maximum(np.floor(q.min(0)).astype(int) - 1, 0); x1, y1 = np.minimum(np.ceil(q.max(0)).astype(int) + 2, (W, H)); a, b, c = q; de = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if abs(de) < 1e-9: continue
        gx, gy = np.meshgrid(np.arange(x0, x1), np.arange(y0, y1)); w1 = ((gx - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (gy - a[1])) / de; w2 = ((b[0] - a[0]) * (gy - a[1]) - (gx - a[0]) * (b[1] - a[1])) / de; w0 = 1 - w1 - w2; lim = -.75 / math.sqrt(abs(de)); m = (w0 >= lim) & (w1 >= lim) & (w2 >= lim) & ~(pieno[y0:y1, x0:x1] & ~((w0 >= 0) & (w1 >= 0) & (w2 >= 0)))
        if not m.any(): continue
        w = np.stack([w0[m], w1[m], w2[m]], 1); p = w @ P[vi[t]]; dove[gy[m], gx[m]] = p; ver[gy[m], gx[m]] = w @ N[vi[t]]; pieno[gy[m], gx[m]] = True
    I = np.argwhere(pieno); Q = dove[pieno].astype(f4); F = lambda p: f(*p.T.astype(f4), fine=True); V = vN(ver[pieno].astype(float)); R = []
    for k in range(0, len(Q), 150000):
        p = Q[k:k + 150000].copy(); v = V[k:k + 150000]
        for _ in range(2): d = F(p); p = (p - np.clip(d, -.5, .5)[:, None] * v * .8).astype(f4)
        e = .5 * FORME[nome][3] * .28; n = vN(np.stack([F(p + (e * np.eye(3)[i]).astype(f4)) - F(p - (e * np.eye(3)[i]).astype(f4)) for i in range(3)], 1).astype(float)); ao = np.zeros(len(p)); g = lambda q: f(*q.T.astype(f4)); S_ = FORME[nome][3] / .42
        for d_, w in ((.45, .30), (1.1, .26), (2.6, .24), (6.0, .20)): u = vN(.8 * n + .2 * v); ao += w * np.clip(1 - g(p + u * d_ * S_) / (d_ * S_ * .92), 0, 1)
        ao = 1 - ao; c = tinte(nome, p, n, None); c = c * (.30 + .70 * ao ** 1.15)[:, None] ** np.array([1., 1.06, 1.14]); R.append((c, n, ao))
    c, n, ao = (np.concatenate(a) for a in zip(*R)); col = np.zeros((H, W, 3), f4); nor = np.zeros((H, W, 3), f4); col[pieno] = c; nor[pieno] = n * .5 + .5; return col, nor, pieno, ao.mean()
def allarga(A, m, giri): # the edges go on over the empty part, so that from afar no seam shows
    m = m.copy(); A = [a.copy() for a in A]
    for _ in range(giri):
        k = np.zeros(m.shape, f4); S = [np.zeros_like(a) for a in A]
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)): r = np.roll(m, (dy, dx), (0, 1)); k += r; S = [s + np.roll(a, (dy, dx), (0, 1)) * r[..., None] for s, a in zip(S, A)]
        q = ~m & (k > 0); A = [np.where(q[..., None], s / np.maximum(k, 1)[..., None], a) for s, a in zip(S, A)]; m |= q
    return [np.where(m[..., None], a, a[m].mean(0)) for a in A]
def webp(p, M, q): import OpenImageIO as oiio; M = np.ascontiguousarray(np.clip(M[::-1], 0, 1), f4); s = oiio.ImageSpec(M.shape[1], M.shape[0], 3, 'uint8'); s.attribute('Compression', f'webp:{q}'); b = oiio.ImageBuf(s); b.set_pixels(oiio.ROI(), M); assert b.write(p), b.geterror(); return os.path.getsize(p) // 1024
if __name__ == '__main__' and not PROVA and 'unisci' not in ARG:
    LA, AL = LATO, LATO
    for nome, (f, lo, hi, passo, tri, (rx, ry, rw, rh)) in FORME.items(): # a file for each shape: several can be baked at the same time (only=)
        if SOLO and nome not in SOLO: continue
        sc = pulito(); P, Q = rete_(f, lo, hi, passo); o = magra(oggetto(nome, P, Q), tri); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); P, N, uv, vi, tr = svolge(o); W, H = round(rw * LA), round(rh * AL); c, n, m, ao = cuoce(nome, f, P, N, uv, vi, tr, W, H); c, n = allarga((c, n), m, 10)
        nn = pendio(lambda *q: f(*q), P, e=passo * .5); K, inv = np.unique(np.concatenate([vi[:, None], np.round(uv * 8192).astype(int)], 1), axis=0, return_inverse=True); inv = inv.ravel(); np.savez(f'{OUT}/pezzo_{nome}.npz', c=c, n=n, p=P[K[:, 0]], N=nn[K[:, 0]], u=K[:, 1:] / 8192 * (rw, rh) + (rx, ry), i=inv[tr]); dice(nome, 'triangoli', len(tr), 'punti', len(K), 'foglio pieno %.2f' % m.mean(), 'ombra media %.2f' % ao)
if 'unisci' in ARG: # the pieces go on the one sheet
    LA, AL = LATO, LATO; col, nor, J = np.zeros((AL, LA, 3), f4), np.zeros((AL, LA, 3), f4), {}
    for nome, q in FORME.items(): z = np.load(f'{OUT}/pezzo_{nome}.npz'); H, W = z['c'].shape[:2]; y0, x0 = round(q[5][1] * AL), round(q[5][0] * LA); col[y0:y0 + H, x0:x0 + W] = z['c']; nor[y0:y0 + H, x0:x0 + W] = z['n']; J[nome] = {a: z[a] for a in 'pNui'}
    g = np.where(col <= .0031308, col * 12.92, 1.055 * np.maximum(col, 1e-9) ** (1 / 2.4) - .055); dice('colore', webp(f'{OUT}/scogli.webp', g, 82), 'KB; rilievo', webp(f'{OUT}/scogli_n.webp', nor.reshape(AL // 2, 2, LA // 2, 2, 3).mean((1, 3)), 84), 'KB'); np.savez_compressed(f'{OUT}/scogli.npz', **{f'{k}_{a}': v for k, q in J.items() for a, v in q.items()})
