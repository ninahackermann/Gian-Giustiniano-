"""Gli scogli dell'Isola (game/isola.js). Disegno nostro, scolpito con le distanze:
  amante     uno dei due scogli che si baciano sopra la strada (l'altro e' lo stesso allo specchio): una calopsita di calcare col ciuffo, la guancia di lichene arancione, il verde in testa e sulla schiena
  guardiano  le statue antiche della salita: corpo e testa staccati, perche' la testa gira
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
# ---------------- Gli Innamorati: uno solo, a sinistra della strada, guarda verso x = 0
AN = math.radians(17); HC = A3(9.0, 26.4, 0); HF, HU = A3(-math.cos(AN), -math.sin(AN), 0), A3(-math.sin(AN), math.cos(AN), 0); hp = lambda f, u, z=0.: HC + HF * f + HU * u + A3(0, 0, z)
BECCO = [(*hp(5.5, -.5), 2.7), (*hp(7.3, -1.5), 2.35), (*hp(8.45, -3.6), 1.65), (*hp(8.45, -5.9), .85), (*hp(7.9, -7.3), .30)]; SOTTO = [(*hp(4.9, -4.2), 1.9), (*hp(6.1, -5.5), 1.25), (*hp(6.7, -6.4), .6)]
def piume(): # the crest: five slender feathers that grow close together, lean back more and more and turn their points up again, as a cockatiel carries it
    R = []
    for da, lu, pe, r in ((4.3, 8.8, -.20, .84), (3.2, 11.4, .00, .96), (1.9, 12.6, .19, 1.00), (.5, 11.6, .40, .96), (-1.0, 9.0, .63, .86)):
        p = hp(da, 4.6 - .07 * da * da); L = []; n = 6
        for i in range(n): t = i / (n - 1); L.append((*p, r * (.95, 1.16, 1.20, 1.02, .66, .08)[i])); tm = t + .5 / (n - 1); an = pe + .95 * (tm - 1.12 * tm * tm); p = p + (HU * math.cos(an) - HF * math.sin(an)) * lu / (n - 1)
        R.append(L)
    return R
CREST = piume(); OC = hp(2.1, 1.3); GU = hp(-1.3, -1.9) # the eye and the cheek
def amante0(X, Y, Z):
    z = np.abs(Z); e1, e2 = A3(-.30, .954, 0), A3(.954, .30, 0); d = ellr(X, Y, Z, (28.0, 9.4, 0), (e2, e1, A3(0, 0, 1)), (8.3, 12.0, 7.4)); d = fus(d, ell_(X, Y, Z, (22.4, 7.6, 0), (6.1, 7.2, 6.4)), 3.5); d = fus(d, ell_(X, Y, Z, (26.6, -2.2, 0), (10.6, 6.2, 10.4)), 4.)
    d = fus(d, filo(X, Y, Z, [(28.2, 15.4, 0, 6.2), (26.0, 21.6, 0, 4.7), (21.2, 26.6, 0, 4.2), (14.6, 28.6, 0, 4.2)], 1., 2.5), 3.0); d = fus(d, ellr(X, Y, Z, HC, (HF, HU, A3(0, 0, 1)), (6.9, 6.6, 6.2)), 1.8); d = fus(d, ell_(X, Y, z, (*GU[:2], 4.0), (3.0, 2.9, 2.2)), 1.2)
    d = fus(d, filo(X, Y, Z, BECCO, 1.12, 1.0), .55); d = fus(d, filo(X, Y, Z, SOTTO, 1.1, .8), .6); d = fus(d, ell_(X, Y, z, (*OC[:2], 4.6), (1.95, 1.75, 1.15)), .35) # the closed lid
    d = fus(d, ellr(X, Y, Z, hp(1.7, 6.3), (HF, HU, A3(0, 0, 1)), (4.3, 2.9, 1.5)), .9) # the feathers rise out of one tuft
    for L in CREST: d = fus(d, filo(X, Y, Z, L, 1.5, .5), .28)
    a1, a2 = A3(.40, -.917, 0), A3(.917, .40, 0); d = fus(d, ellr(X, Y, z, (28.4, 10.8, 5.9), (a1, a2, A3(0, 0, 1)), (11.2, 5.0, 2.9)), .5); return fus(d, filo(X, Y, Z, [(31.5, 5.0, 0, 4.0), (38.5, 1.6, 0, 3.0), (47.0, -2.6, 0, 1.8)], .85, 2.), 2.2)
def faccia(X, Y, Z): # how much we are on beak, eye, cheek, crest: there the stone is smoother
    b = np.minimum(filo(X, Y, Z, BECCO, 1.18), filo(X, Y, Z, SOTTO, 1.1)); z = np.abs(Z); o = np.sqrt((X - OC[0]) ** 2 + (Y - OC[1]) ** 2 + (z - 4.4) ** 2); g = np.sqrt((X - GU[0]) ** 2 + (Y - GU[1]) ** 2 + ((z - 5.) * .7) ** 2); c = np.minimum.reduce([filo(X, Y, Z, L, 1.45) for L in CREST]); return b, o, g, c
def cenge(Y, X, Z, n1): s = Y + 3.4 * (n1 - .5) + .12 * X + .08 * Z; return s, np.sin(s * .92 + 1.1 * np.sin(s * .37 + .6)) # ledges: no two at the same distance
def roccia(X, Y, Z, d, liscio, fine, morso=2.3): # the stone: runnels that the rain has dug downwards, a few ledges, the notch the waves have eaten, and (fine) grain and cracks
    n1 = rum(X, Y, Z, .085, 3); s, c = cenge(Y, X, Z, n1); w = 1 - .85 * liscio; d = d - .17 * w * c - w * 1.30 * (rum(X, Y * .22, Z, .30, 11) - .5) - w * .75 * (rum(X, Y * .16, Z, .72, 21) - .5) - w * .9 * (rum(X, Y, Z, .13, 12) - .5); d = d + morso * np.exp(-((Y - .7) / 1.25) ** 2) * sm(6, 3, Y)
    if fine: d = d - .26 * w * (fbm(X, Y * .35, Z, 1.3, 3, 31) - .5) - .07 * (fbm(X, Y, Z, 3.6, 2, 41) - .5) + .13 * w * sm(.07, .0, np.abs(rum(X + 1.5 * n1, Y * .40, Z, .30, 51) - .5))
    return d
def sopra(g, X, Y, Z, e=.8): return (g(X, Y + e, Z) - g(X, Y - e, Z)) / (2 * e) # how much the great shape looks up
def cuscini(G, X, Y, Z): return G * (.22 + .62 * sm(.25, .75, rum(X, Y, Z, .62, 65)) + .18 * (rum(X, Y, Z, 1.9, 66) - .5))
def penne_(X, Y, Z): # the folded wing: rows of round feather tips, in relief
    x, y = X - 28.6, Y - 11.2; a, b = x * .40 - y * .917, x * .917 + y * .40; r = a / 4.1 + .10 * (b / 2.4) ** 2; k = np.floor(r); q = r - k; u = b / 2.5 + .5 * (k % 2); v = np.abs(u - np.floor(u) - .5) * 2; return np.where(np.abs(Z) > 4.2, (.10 + .90 * q * sm(1.0, .88, q + .42 * v * v)) * sm(1, .75, np.abs(a) / 11) * sm(1., .75, np.abs(b) / 5.4), 0) # every feather comes out from under the one above, and ends with an edge
def verde(ny, X, Y, Z, liscio, da=(7, 11)): return sm(.40, .62, ny + .50 * (rum(X, Y, Z, .30, 61) - .5) + .14 * (rum(X, Y, Z, 1.1, 62) - .5)) * sm(*da, Y) * (1 - sm(.25, .7, liscio))
def amante(X, Y, Z, fine=False):
    b, o, g, c = faccia(X, Y, Z); l = np.maximum.reduce([sm(1.2, .1, b), sm(3.0, 1.9, o), sm(3., 2., g), sm(1., .0, c) * .8]); q = penne_(X, Y, Z); d = roccia(X, Y, Z, amante0(X, Y, Z), np.maximum(l, .80 * sm(0, .1, q)), fine); d = d - 1.0 * q - cuscini(verde(sopra(amante0, X, Y, Z), X, Y, Z, np.maximum.reduce([l, sm(0, .1, q), sm(3.0, 1.4, c), sm(32.5, 31, Y) < 1])), X, Y, Z)
    q = [(X - OC[0]) * HF[0] + (Y - OC[1]) * HF[1], (X - OC[0]) * HU[0] + (Y - OC[1]) * HU[1]]; r = np.sqrt(q[0] ** 2 + q[1] ** 2); z = np.abs(Z); riga = np.where((q[1] < .30) & (z > 3.4), np.abs(r - 1.42), 9.) # the closed eye: a smile, and three lashes
    for an in (-2.85, -2.35, -1.85): p = [math.cos(an), math.sin(an)]; t = np.clip(q[0] * p[0] + q[1] * p[1], 1.42, 2.35); riga = np.minimum(riga, np.where(z > 3.4, np.sqrt((q[0] - p[0] * t) ** 2 + (q[1] - p[1] * t) ** 2) + .08, 9.))
    d = d + .45 * sm(.42, .12, riga); m = np.abs(filo(X, Y, Z, BECCO, 1.18) - filo(X, Y, Z, SOTTO, 1.1) - .35); return d + .30 * sm(.45, .1, m) * sm(.9, .2, b) * (X < 7.5) # (and the line of the mouth)
# ---------------- I Guardiani: statue antiche, guardano avanti (+z); la testa e' staccata e gira intorno a y
def scat_(X, Y, Z, c, h, r): q = [np.abs(a - b) - (k - r) for a, b, k in zip((X, Y, Z), c, h)]; return np.sqrt(sum(np.maximum(a, 0) ** 2 for a in q)) + np.minimum(np.maximum.reduce(q), 0) - r
def vecchia(X, Y, Z, d, fine, k=1.): # worn stone: broad dents, holes, cracks
    d = d - .16 * k * (fbm(X, Y, Z, .55, 2, 71) - .5) + .10 * k * sm(.74, .86, rum(X, Y, Z, 1.3, 72))
    if fine: d = d - .050 * (fbm(X, Y, Z, 2.6, 3, 73) - .5) + .045 * sm(.66, .80, rum(X, Y, Z, 5.1, 76)) + .07 * sm(.06, .0, np.abs(rum(X, Y * .7, Z, .55, 77) - .5))
    return d
def corpo(X, Y, Z, fine=False):
    x = np.abs(X); d = fus(scat_(X, Y, Z, (0, 4.1, -.05), (1.95, 3.2, 1.45), 1.15), ell_(X, Y, Z, (0, 3.5, .65), (1.75, 2.5, 1.35)), .8); d = fus(d, ell_(x, Y, Z, (1.45, 5.8, -.1), (1.0, 1.25, 1.15)), .6); d = fus(d, cap_(X, Y, Z, (0, 5.6, 0), (0, 6.9, 0), 1.75, 1.45), .6)
    wy, wz = Y - 4.0, Z + .15; ala = ellr(x, Y, Z, (2.05, 3.9, -.15), (A3(.10, .99, -.05), A3(0, .05, 1), A3(.99, -.10, 0)), (2.75, 1.35, .46)); d = fus(d, ala, .10); k = (wy + .55 * (wz / 1.1) ** 2 + 3) / .82; d = d + .12 * sm(.22, .04, np.abs(k - np.floor(k) - .5)) * sm(.14, .0, ala) # the wings, three rows of feathers cut into the stone
    p = np.where(Z > .3, sm(1.35, 1.0, x / (.55 + .32 * np.clip(5.9 - Y, 0, 3))), 0) * sm(6.1, 5.7, Y) * sm(1.7, 2.1, Y); q = (Y + .30 * np.cos(x * 5.2)) / .62; d = d + .09 * p * sm(.24, .06, np.abs(q - np.floor(q) - .5)) # and the scales on the breast
    for q in (.42, .86, 1.30): d = fus(d, cap_(x, Y, Z, (.86, 1.35, .9), (q, 1.18, 2.0), .36, .24), .12)
    b = scat_(X, Y, Z, (0, .25, .1), (3.0, .95, 2.55), .22); g = np.minimum(np.abs(((X + (Y > .35) * .7) / 1.5) % 1 - .5) * -1.5 + .75, np.abs(Y - .35)); d = np.minimum(d, b + .10 * sm(.13, .03, g)); return vecchia(X, Y, Z, d, fine)
PIU = [[(0, 10.2, -.2, .62), (0, 11.9, -.35, .74), (0, 13.3, -.85, .52), (0, 14.1, -1.5, .12)]] + [[(s * .62, 10.1, -.2, .55), (s * 1.15, 11.5, -.35, .66), (s * 1.62, 12.6, -.85, .46), (s * 1.95, 13.2, -1.4, .11)] for s in (-1, 1)] + [[(s * 1.15, 9.9, -.3, .48), (s * 1.95, 10.9, -.45, .56), (s * 2.6, 11.55, -.9, .38), (s * 3.0, 11.9, -1.35, .10)] for s in (-1, 1)]
BEG = [(0, 8.75, 1.75, .80), (0, 8.35, 2.65, .66), (0, 7.55, 3.05, .42), (0, 7.0, 2.85, .15)]
ciuffo_ = lambda X, Y, Z: np.minimum.reduce([filo(X, Y, Z, L, 1.15, .3) for L in PIU])
def testa(X, Y, Z, fine=False):
    x = np.abs(X); d = fus(ell_(X, Y, Z, (0, 8.75, 0), (2.2, 2.2, 2.0)), cap_(X, Y, Z, (0, 6.55, 0), (0, 7.9, .05), 1.38, 1.7), .7); d = fus(d, cap_(x, Y, Z, (.35, 9.72, 1.66), (1.62, 9.35, 1.28), .34, .26), .28) # the brow
    ox, oy, oz = x - 1.06, Y - 8.78, Z - 1.62; n = vN(A3(.55, .04, .84)); h = ox * n[0] + oy * n[1] + oz * n[2]; r = np.sqrt(np.maximum(ox * ox + oy * oy + oz * oz - h * h, 0)); d = np.where((np.abs(h) < .7), d - .17 * sm(.20, .06, np.abs(r - .60)) - .20 * sm(.30, .22, r), d) # round eyes: a ring and the pupil
    gx, gy, gz = x - 1.80, Y - 7.72, Z - .80; d = d - .13 * sm(.70, .56, np.sqrt(gx ** 2 + gy ** 2 + gz ** 2)); d = fus(d, filo(X, Y, Z, BEG, 1., .4), .14); d = fus(d, cap_(X, Y, Z, (0, 7.75, 1.75), (0, 7.2, 2.25), .48, .22), .10); d = d + .07 * sm(.10, .02, np.abs(Y - 8.02 + .30 * np.clip(Z - 2, 0, 2))) * sm(.25, .0, filo(X, Y, Z, BEG))
    return fus(vecchia(X, Y, Z, d, fine), ciuffo_(X, Y, Z) - (.03 * (fbm(X, Y, Z, 3.1, 2, 81) - .5) if fine else 0), .12)
# ---------------- gli scogli della laguna
def scoglio(C, seme, alto, morso=1.7):
    def g(X, Y, Z):
        d = None
        for c, r in C: q = ell_(X, Y, Z, c, r); d = q if d is None else fus(d, q, .7)
        return tag(d, Y - alto, 1.5)
    def f(X, Y, Z, fine=False): k = (rum(X + seme * 37, Y * .10, Z, .55, 7) - .5) * 1.5; return roccia(X + seme * 37, Y, Z + seme * 11, g(X, Y, Z) - k, .0, fine, morso) - cuscini(verde(sopra(g, X, Y, Z), X, Y, Z, 0 * X, (2., 3.6)), X, Y, Z)
    f.g = g; return f
FORME = {'amante': (amante, (-1.5, -7, -12), (50, 43, 12), .42, 6400, (0, 0, .5, 1)), 'corpo': (corpo, (-3.6, -1.1, -3), (3.6, 7.8, 3.2), .13, 2100, (.5, 0, .25, .5)), 'testa': (testa, (-3.7, 5.0, -2.9), (3.7, 14.8, 3.7), .13, 2300, (.75, 0, .25, .5)),
    'scoglio_a': (scoglio([((-.5, 2, 0), (4.6, 14.5, 4.2)), ((3.6, 1, 1.0), (3.4, 11.0, 3.2)), ((-4.4, 0, 1.0), (3.0, 7.6, 3.2)), ((1.5, 0, -3.4), (3.1, 6.2, 2.4)), ((6.6, -1, -.6), (2.4, 5.2, 2.5))], 1, 16.2), (-11, -4, -9), (12, 19, 9), .30, 2300, (.5, .5, .25, .5)),
    'scoglio_b': (scoglio([((-3.4, 0, 0), (4.0, 7.2, 3.4)), ((.4, -1, 1.2), (3.2, 5.2, 2.8)), ((5.0, -1, .2), (3.2, 6.2, 3.0)), ((-6.6, -1, 1.4), (2.3, 3.9, 2.3))], 2, 6.6, 1.3), (-11, -4, -8), (11, 9, 8), .28, 1500, (.75, .5, .25, .25)), 'scoglio_c': (scoglio([((0, 0, 0), (2.8, 3.9, 2.4)), ((2.6, -1, 1.0), (2.0, 3.3, 1.9)), ((-2.3, -1, .8), (1.7, 2.6, 1.7))], 3, 3.6, .55), (-6, -3, -6), (7, 6, 6), .2, 800, (.75, .75, .25, .25))}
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
    X, Y, Z = P.T.astype(f4); x = np.abs(X); ny = N[:, 1]; C = np.repeat(visto('#ecdcb8')[None], len(P), 0); mx = lambda s, k: C + (visto(s) - C) * np.clip(np.broadcast_to(k, (len(P),)), 0, 1)[:, None]; n1, n2, n3 = fbm(X, Y, Z, .17, 2, 91), fbm(X, Y, Z, .7, 2, 92), fbm(X, Y, Z, 2.9, 2, 93)
    if nome in ('corpo', 'testa'):
        C = np.repeat(visto('#c9b596')[None], len(P), 0); C = mx('#a8977f', .9 * sm(.42, .66, n2)); C = mx('#dccba9', .7 * sm(.50, .72, n3)); C = mx('#8e8170', .5 * sm(.55, .72, rum(X * 1.6, Y * .25, Z * 1.6, 1.2, 94)))
        if nome == 'testa':
            c = ciuffo_(X, Y, Z); C = mx('#b35a3e', sm(.16, .02, c) * sm(9.6, 10.1, Y)); C = mx('#cf8660', .6 * sm(.16, .02, c) * sm(9.9, 10.4, Y) * sm(.45, .7, n3)); g = np.sqrt((x - 1.80) ** 2 + (Y - 7.72) ** 2 + (Z - .80) ** 2); C = mx('#e8863a', sm(.74, .56, g + .10 * (n3 - .5))); b = filo(X, Y, Z, BEG, 1., .4); C = mx('#8d7b69', .85 * sm(.10, .0, b))
            n = vN(A3(.55, .04, .84)); q = np.stack([x - 1.06, Y - 8.78, Z - 1.62], 1); h = q @ n; r = np.sqrt(np.maximum((q * q).sum(1) - h * h, 0)); C = mx('#4b3c33', sm(.32, .25, r) * (np.abs(h) < .7)); C = mx('#f0e2c2', .8 * sm(.34, .40, r) * sm(.56, .46, r) * (np.abs(h) < .7))
        mu = sm(.50, .78, ny + .5 * (n2 - .5)) * sm(.40, .62, n1 + .25 * n2) * (1 - sm(9.4, 10.2, Y)) + .8 * sm(1.35, .7, Y) * sm(.45, .62, n2); C = mx('#86a04c', .85 * mu); C = mx('#a9bd62', .6 * mu * sm(.5, .7, n3)); return C
    if nome == 'amante': b, o, g, c = faccia(X, Y, Z); l = np.maximum.reduce([sm(1.2, .1, b), sm(3.2, 2.2, o), sm(3.2, 2.2, g), sm(1., .0, c) * .8])
    else: l = np.zeros(len(P))
    s, k = cenge(Y, X, Z, rum(X, Y, Z, .085, 3)); w = 1 - .85 * l; C = mx('#e3c79b', .55 * w * sm(.1, .9, k)); C = mx('#dca877', .62 * w * sm(.56, .74, rum(X, Y * .30, Z, .21, 96))); C = mx('#f4e9cf', .6 * sm(.5, .72, n2)); C = mx('#c9bfaa', .50 * w * sm(.50, .70, n1)); C = mx('#b0a693', .28 * w * sm(.58, .74, rum(X * 1.3, Y * .13, Z * 1.3, .8, 95)) * sm(.75, .2, np.abs(ny)))
    if nome == 'amante':
        r = np.sqrt((X - OC[0]) ** 2 + (Y - OC[1]) ** 2); C = mx('#fbd58c', .85 * sm(7.0, 4.2, np.sqrt((X - hp(3.2, .4)[0]) ** 2 + (Y - hp(3.2, .4)[1]) ** 2) + 2.2 * (n2 - .5)) * sm(-.2, .5, b)); C = mx('#fbd58c', .8 * sm(3.2, 1.2, c + 1.2 * (n2 - .5)) * sm(28.5, 30.5, Y)); C = mx('#f8cf62', .95 * sm(.9, .1, c)); C = mx('#fbe7a4', .6 * sm(.9, .1, c) * sm(35, 40, Y + 2 * (n2 - .5))); C = mx('#a8927c', .92 * sm(.55, .05, b)); C = mx('#c7b299', .5 * sm(.55, .05, b) * sm(.45, .7, n3)); C = mx('#ec8434', .97 * sm(2.55, 1.95, g + .9 * (n3 - .5) + .5 * (n2 - .5)) * (np.abs(Z) > 2.5))
        a = [(X - OC[0]) * HF[0] + (Y - OC[1]) * HF[1], (X - OC[0]) * HU[0] + (Y - OC[1]) * HU[1]]; rr = np.sqrt(a[0] ** 2 + a[1] ** 2); z = np.abs(Z); riga = np.where((a[1] < .30) & (z > 3.4), np.abs(rr - 1.42), 9.)
        for an in (-2.85, -2.35, -1.85): p = [math.cos(an), math.sin(an)]; t_ = np.clip(a[0] * p[0] + a[1] * p[1], 1.42, 2.35); riga = np.minimum(riga, np.where(z > 3.4, np.sqrt((a[0] - p[0] * t_) ** 2 + (a[1] - p[1] * t_) ** 2) + .08, 9.))
        C = mx('#4a3527', .95 * sm(.40, .22, riga)); m = np.abs(filo(X, Y, Z, BECCO, 1.12) - filo(X, Y, Z, SOTTO, 1.1) - .35); C = mx('#6d5748', .8 * sm(.40, .1, m) * sm(.9, .2, b) * (X < 7.5))
    v = verde(sopra(amante0, X, Y, Z), X, Y, Z, np.maximum.reduce([l, sm(0, .1, penne_(X, Y, Z)), sm(3.0, 1.4, c), sm(32.5, 31, Y) < 1])) if nome == 'amante' else verde(sopra(FORME[nome][0].g, X, Y, Z), X, Y, Z, 0 * X, (2., 3.6))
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
    sc = pulito(); nome = (SOLO or ['amante'])[0]; f, lo, hi = FORME[nome][:3]; P, Q = rete_(f, lo, hi, .45); dice(nome, 'punti', len(P)); O = []
    col = lambda P: np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1)
    for sg in (1, -1): o = oggetto(nome + str(sg), col(P * (sg, 1, 1)), Q if sg > 0 else Q[:, ::-1]); O.append(o)
    m = bpy.data.materials.new('m'); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (.62, .55, .42, 1); b.inputs['Roughness'].default_value = .95
    for o in O: o.data.materials.append(m)
    bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, 1.6)); pi = bpy.context.object; pi.scale = (.05, 1, 1); bpy.ops.mesh.primitive_plane_add(size=900, location=(0, 0, 0)); w = bpy.context.object; mw = bpy.data.materials.new('w'); mw.use_nodes = True; next(n for n in mw.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.05, .35, .36, 1); w.data.materials.append(mw)
    wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; bg = next(n for n in wo.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.45, .68, 1, 1); bg.inputs[1].default_value = .9
    su = bpy.data.lights.new('s', 'SUN'); su.energy = 3.6; su.angle = .02; so = bpy.data.objects.new('s', su); sc.collection.objects.link(so); so.rotation_euler = __import__('mathutils').Vector((.62, .55, .72)).to_track_quat('Z', 'Y').to_euler(); sc.render.engine = 'CYCLES'; sc.cycles.samples = 20; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = -.2
    ca = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', ca); sc.collection.objects.link(co); sc.camera = co; from mathutils import Vector
    for i, (p, q, fo, W, H) in enumerate((((0, 95, 7), (0, 0, 13), 55, 420, 720), ((0, 48, 7), (0, 0, 15), 68, 420, 720), ((-46, 60, 20), (-20, 0, 16), 38, 620, 720))):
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
    LA, AL = LATO, LATO // 2
    for nome, (f, lo, hi, passo, tri, (rx, ry, rw, rh)) in FORME.items(): # a file for each shape: several can be baked at the same time (only=)
        if SOLO and nome not in SOLO: continue
        sc = pulito(); P, Q = rete_(f, lo, hi, passo); o = magra(oggetto(nome, P, Q), tri); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); P, N, uv, vi, tr = svolge(o); W, H = round(rw * LA), round(rh * AL); c, n, m, ao = cuoce(nome, f, P, N, uv, vi, tr, W, H); c, n = allarga((c, n), m, 10)
        nn = pendio(lambda *q: f(*q), P, e=passo * .5); K, inv = np.unique(np.concatenate([vi[:, None], np.round(uv * 8192).astype(int)], 1), axis=0, return_inverse=True); inv = inv.ravel(); np.savez(f'{OUT}/pezzo_{nome}.npz', c=c, n=n, p=P[K[:, 0]], N=nn[K[:, 0]], u=K[:, 1:] / 8192 * (rw, rh) + (rx, ry), i=inv[tr]); dice(nome, 'triangoli', len(tr), 'punti', len(K), 'foglio pieno %.2f' % m.mean(), 'ombra media %.2f' % ao)
if 'unisci' in ARG: # the pieces go on the one sheet
    LA, AL = LATO, LATO // 2; col, nor, J = np.zeros((AL, LA, 3), f4), np.zeros((AL, LA, 3), f4), {}
    for nome, q in FORME.items(): z = np.load(f'{OUT}/pezzo_{nome}.npz'); H, W = z['c'].shape[:2]; y0, x0 = round(q[5][1] * AL), round(q[5][0] * LA); col[y0:y0 + H, x0:x0 + W] = z['c']; nor[y0:y0 + H, x0:x0 + W] = z['n']; J[nome] = {a: z[a] for a in 'pNui'}
    g = np.where(col <= .0031308, col * 12.92, 1.055 * np.maximum(col, 1e-9) ** (1 / 2.4) - .055); dice('colore', webp(f'{OUT}/scogli.webp', g, 82), 'KB; rilievo', webp(f'{OUT}/scogli_n.webp', nor.reshape(AL // 2, 2, LA // 2, 2, 3).mean((1, 3)), 84), 'KB'); np.savez_compressed(f'{OUT}/scogli.npz', **{f'{k}_{a}': v for k, q in J.items() for a, v in q.items()})
