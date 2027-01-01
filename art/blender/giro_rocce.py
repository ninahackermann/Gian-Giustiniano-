"""La natura lungo il Gran Tour (pista 92, game/giro.js): le rocce scolpite con le distanze, come gli scogli dell'Isola (usa gli attrezzi di scogli.py). Disegno nostro.
DESERTO, la gola di arenaria:
  pinna_a, pinna_b, pinna_c   le pareti lungo la strada, con le nicchie scavate dal vento, una finestra nella roccia, i camini di fata in cima
  arco                        l'arco naturale sopra la strada: 36 m di luce, 19 di altezza
  guglie                      tre torri sottili su un piede solo, la piu' alta con un masso in equilibrio
  mesa                        una montagna piatta per lontano
FARO, il ciglio della scogliera:
  rupe                        il granito su cui stanno il faro e la casetta del guardiano, con il prato in cima, la rampa dei gradini, i massi ai lati
Misure in metri; y = su, 0 = il suolo; il fronte verso +z (chi guida ci passa davanti), x di lato. Il colore e' nei punti, con la sua ombra calcolata coi raggi; gli strati li disegna il gioco con le stesse pieghe (piega, letti).
blender --background --python giro_rocce.py -- cartella_uscita [only=arco,guglie]      poi art/giro_pacco.py
Scrive rocce.npz: <nome>_p punti, _N verso, _c colore, _i triangoli; <nome>_l = la stessa da lontano. Con only= le altre restano com'erano."""
import sys, os
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scogli.py'), encoding='utf-8').read(); exec(compile(_src.replace("__name__ == '__main__'", "False"), 'scogli.py', 'exec')) # its tools, without its work
from mathutils.bvhtree import BVHTree; from mathutils.kdtree import KDTree; from mathutils import Vector
def luce_(sole, ex): # the colours as they must be seen on the screen in the light of that landscape
    global SOLE; SOLE = np.array(sole, float); schermo.__defaults__ = (ex,); _V.clear()
# ---------------- l'arenaria
def piega(X, Z): return 1.35 * np.sin(X * .115 + Z * .063) + .95 * np.sin(Z * .141 - X * .052 + 1.7) # how the layers were bent (the game draws them with the same words)
def letti(s): return .5 + .5 * np.sin(s * .92 + 1.1 * np.sin(s * .37 + .6)), .5 + .5 * np.sin(s * 2.9 + 1.7 * np.sin(s * .61 + 2.)) # the great layers and the small ones
def arenaria(X, Y, Z, d, k=1.): # what wind and water do: the soft layers give way, the hard ones stand out; broad hollows, a few runnels
    a, b = letti(Y + piega(X, Z)); n = rum(X, Y * .5, Z, .11, 5); d = d - k * (.95 * (sm(.14, .52, a) - .62) + .15 * (sm(.12, .5, b) - .5)) * (.45 + 1.0 * n); return d - k * 1.7 * (rum(X, Y * .16, Z, .11, 11) - .5) - k * .50 * (rum(X, Y * .10, Z, .40, 21) - .5)
def sabbia(X, Y, Z, d, su=2.3, k=1.7): return fus(d, (Y - (su + .7) * np.exp(-np.maximum(d, 0) / 3.1) + .9 - .5 * (rum(X, 0 * Y, Z, .16, 31) - .5)) * .85, k) # the sand heaped against the foot
def piede(Y, k=1.1): return k * np.exp(-((Y - 3.0) / 1.5) ** 2) # the foot, worn away by the sand that the wind carries
def pinna(L, alto, prof, torri=(), nicchie=(), buchi=(), fessure=(), su=2.3, k=.60):
    def g(X, Y, Z):
        z = Z + prof - .040 * Y; d = tag(tag(np.abs(X) - L - 1.5 * sm(10, -3, Y), np.abs(z) - prof - 1.9 * sm(11, -3, Y), 6.), Y - alto(X), 5.)
        for a, b, r0, r1 in torri: d = fus(d, cap_(X, Y, Z, a, b, r0, r1), 2.4)
        for c, r in nicchie: d = tag(d, -ell_(X, Y, Z, c, r), 2.4)
        for x, y, rx, ry in buchi: d = tag(d, (1 - np.sqrt(((X - x - .10 * Z) / rx) ** 2 + ((Y - y) / ry) ** 2)) * min(rx, ry), 1.8)
        for x, k, w in fessure: d = d + k * np.exp(-((X - x - .8 * np.sin(Y * .17 + x)) / w) ** 2) * sm(1.5, 7, Y)
        return d
    def f(X, Y, Z): return sabbia(X, Y, Z, arenaria(X, Y, Z, g(X, Y, Z), k) + piede(Y), su)
    f.g = g; return f
pinna_a = pinna(17.5, lambda X: 29 + 2.6 * np.sin(X * .17 + .5) - 7 * sm(8, 18, X) - 3 * sm(-10, -18, X), 5.2, [((-9.5, -4, -1.5), (-9.0, 27.5, -2.6), 5.6, 3.6), ((6.5, -4, -1.0), (6.0, 21, -2.4), 5.2, 3.6)], [((-1.5, 10.5, 1.4), (4.6, 6.4, 3.6)), ((13.2, 9.0, .6), (3.4, 5.0, 3.0))], (), [(-14.8, 1.5, .8), (1.9, 1.2, .7), (11.6, 1.1, .7)])
pinna_b = pinna(16.5, lambda X: 25.5 + 2.2 * np.sin(X * .21 + 2.2) + 4.5 * sm(2, 10, X) - 5 * sm(12.5, 17, X), 4.6, [((10.5, -4, -1.2), (9.6, 29, -3.0), 5.6, 4.0), ((-13.0, -4, -1.0), (-12.2, 18.0, -2.4), 4.6, 3.4)], [((4.0, 7.2, 1.2), (4.4, 4.4, 3.2))], [(-4.6, 15.4, 4.3, 6.0)], [(3.6, 1.0, .7), (-9.6, 1.0, .7)])
def camini(X, Y, Z, d, L): # slender towers with a hat of harder stone
    for (x, z), y0, y1, r, rc in L:
        t = np.clip((Y - y0) / (y1 - y0), 0, 1); rr = r * (1 - .30 * np.sin(t * math.pi * .92) ** 1.5) * (1.15 - .25 * t); R = np.sqrt((X - x - .5 * np.sin(Y * .30 + x)) ** 2 + (Z - z) ** 2); d = fus(d, tag(R - rr, np.maximum(y0 - 4 - Y, Y - y1), 1.2), 1.6); d = fus(d, ell_(X, Y, Z, (x + .5 * math.sin(y1 * .30 + x) + .2, y1 + .5, z), (rc, 1.55, rc * .92)), .7)
    return d
_c0 = pinna(17, lambda X: 15.5 + 3.0 * np.sin(X * .16 + 4.0) + 2.5 * sm(-6, -15, X), 5.4, [((-12.0, -4, -1.0), (-11.5, 17.5, -2.6), 5.4, 3.8), ((2.0, -4, -.8), (2.0, 13.0, -2.6), 5.2, 3.6)], [((9.5, 7.0, 1.0), (4.6, 4.8, 3.2))], (), [(-5.4, 1.2, .8), (6.6, .9, .7)])
def pinna_c(X, Y, Z): return sabbia(X, Y, Z, camini(X, Y, Z, arenaria(X, Y, Z, _c0.g(X, Y, Z), .60) + piede(Y), [((-10.5, -4.6), 16, 25.5, 2.3, 2.9), ((-3.6, -6.4), 15, 29.0, 2.5, 3.1), ((4.4, -5.0), 14, 22.0, 2.0, 2.7), ((11.4, -6.2), 13, 19.0, 1.8, 2.3)]))
ARCO = [(-31, -5, -.5, 7.4), (-27.6, 5, -.4, 6.3), (-23.6, 13.5, -.2, 5.0), (-16.5, 21.0, 0, 4.0), (-6.5, 25.0, .2, 3.5), (4.0, 25.6, .2, 3.9), (13.5, 22.8, 0, 5.0), (21.4, 15.5, -.3, 6.4), (27.0, 6.0, -.5, 8.2), (30, -5, -.6, 10)] # the line of the arch: x, y, z, how thick
def arco_g(X, Y, Z):
    d = filo(X, Y, Z * .84, ARCO, 1., 3.); d = tag(d, np.abs(Z + .2) - 5.6 - 2.2 * sm(14, 0, Y), 2.6); d = fus(d, pinna(12, lambda x: 27.5 - 6 * sm(-2, -11, x) + 1.6 * np.sin(x * .3), 5.6).g(X - 39, Y, Z - 5.4), 4.); d = fus(d, pinna(8, lambda x: 15 + 5 * sm(-5, 5, x), 5.).g(X + 38, Y, Z - 4.6), 4.); return tag(d, 17.4 - np.sqrt(X ** 2 * (1 + .0016 * np.maximum(Y, 0) ** 1.5) + (np.maximum(Y - 6, 0) * 1.30) ** 2), 1.6) # (the passage stays free: 17.4 m on each side, 19 in height)
def arco(X, Y, Z): d = arenaria(X, Y, Z, arco_g(X, Y, Z), .62) + piede(Y); d = sabbia(X, Y, Z, d); return tag(d, 16.6 - np.sqrt(X ** 2 + (np.maximum(Y - 6, 0) * 1.20) ** 2), .8)
def guglie(X, Y, Z):
    d = ell_(X, Y, Z, (0, -3, -1), (19, 11.5, 12)); d = fus(d, pinna(9, lambda x: 13 + 2 * np.sin(x * .4), 4.2).g(X + 3, Y, Z), 3.); d = arenaria(X, Y, Z, d, .7) + piede(Y, .6)
    T_ = [((-8.5, -5.0), 8, 31.0, 4.0, 4.4), ((1.2, -3.0), 8, 43.0, 4.7, 4.3), ((11.0, -5.5), 6, 25.0, 3.3, 3.9)]
    for (x, z), y0, y1, r, rc in T_: t = np.clip((Y - y0) / (y1 - y0), 0, 1); R = np.sqrt((X - x - .7 * np.sin(Y * .16 + x)) ** 2 + (Z - z) ** 2); q = tag(R - r * (1.22 - .52 * t), np.maximum(y0 - 8 - Y, Y - y1), 2.2); d = fus(d, arenaria(X, Y, Z, q, .58), 2.6)
    b = ell_(X, Y, Z, (2.2, 46.3, -3.2), (4.6, 2.9, 3.9)) - .6 * (rum(X, Y, Z, .35, 41) - .5); return sabbia(X, Y, Z, fus(d, b, .5), 2.6) # the boulder in balance on the tallest
def mesa(X, Y, Z):
    R = np.sqrt((X / 1.32) ** 2 + Z ** 2); n = rum(X, 0 * Y, Z, .045, 51); th = np.arctan2(Z, X); r0 = 33 + 9 * (n - .5) + 2.2 * np.abs(np.sin(th * 7 + 3 * n)) + 1.2 * np.abs(np.sin(th * 17)); d = tag(R - r0 - 3.5 * sm(40, 20, Y), Y - 61 - 5 * (rum(X, 0 * Y, Z, .03, 52) - .5) * 2, 2.5); d = np.minimum(d, tag(R - r0 * .62, Y - 74, 2.5)); a, b = letti(Y * .42 + piega(X * .4, Z * .4)); d = d - 2.0 * (sm(.14, .5, a) - .6) * (.5 + n); return fus(d, (R - r0 - 2 - (27 - Y) * 1.25) * .62 - 1.2 * (rum(X, Y, Z, .07, 53) - .5), 3.) # the skirt of stones that have come down
# ---------------- i colori
def ombra(P, N, I, raggio=15., n=96, suolo=-.25): # how much of the sky every point sees: rays spread like the light of an overcast sky
    b = BVHTree.FromPolygons(P.tolist(), I.tolist()); i = np.arange(n) + .5; r = np.sqrt(i / n); a = i * 2.399963; D = np.stack([r * np.cos(a), np.sqrt(1 - r * r), r * np.sin(a)], 1); A = np.ones(len(P))
    for k in range(len(P)):
        m = N[k]; t = A3(1, 0, 0) if abs(m[1]) > .9 else A3(0, 1, 0); x = np.cross(t, m); x /= np.linalg.norm(x); R = D @ np.stack([x, m, np.cross(x, m)]); o = P[k] + m * .12; O = Vector(o); s = 0.
        for q in R:
            h = b.ray_cast(O, Vector(q), raggio)[3]
            if h is not None: s += (1 - h / raggio) ** .6
            elif q[1] < 0 and (h := (suolo - o[1]) / q[1]) < raggio and h > 0: s += .35 * (1 - h / raggio)
        A[k] = 1 - s / n
    return A
def desertica(nome, P, N, ao): # sandstone in the late sun: apricot, browner in the hollows, sand on whatever lies flat
    X, Y, Z = P.T.astype(f4); ny = N[:, 1]; C = np.repeat(visto('#dd915c')[None], len(P), 0); mx = lambda s, k: C + (visto(s) - C) * np.clip(np.broadcast_to(k, (len(P),)), 0, 1)[:, None]; k = .42 if nome.startswith('mesa') else 1.; n1, n2 = fbm(X, Y, Z, .06 * k, 2, 91), fbm(X, Y, Z, .22 * k, 2, 92)
    C = mx('#c9744a', .60 * sm(.50, .72, n1)); C = mx('#eab17c', .55 * sm(.52, .74, n2)); C = mx('#b9613f', .30 * sm(.58, .78, fbm(X, Y * .18, Z, .30 * k, 2, 93)) * sm(.5, .1, np.abs(ny))); C = mx('#e3a06c', .75 * sm(.55, .85, ny)); C = mx('#d88c5c', sm(3.0, 1.1, Y + 1.0 * (n2 - .5)) * sm(.15, .45, ny) * (0 if nome.startswith('mesa') else 1))
    w = np.clip(.10 + .90 * ao, 0, 1)[:, None]; return C * (w + (1 - w) * np.array([.52, .33, .30]) * .55) # (in the hollows the light comes back from the sand, warm)
# ---------------- il granito
def caso(a, b, c): q = np.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453; return q - np.floor(q) # a number by lot for every block
def granito(X, Y, Z, d, k=1.): # granite splits in three directions: great blocks with worn edges, some of them a little further out than the others
    x, y, z = X * .978 + Z * .208 + .45 * np.sin(Y * .31 + 1.), Y + .05 * X + .40 * np.sin(X * .13 + Z * .09), Z * .978 - X * .208 + .45 * np.sin(Y * .27 + 2.); iy = np.floor((y + .9) / 2.75); x, z = x / 4.5 + .43 * iy, z / 4.9 + .31 * iy; ix, iz = np.floor(x), np.floor(z); q = lambda t, l: (.5 - np.abs(t - np.floor(t) - .5)) * l; ex, ey, ez = q(x, 4.5), q((y + .9) / 2.75, 2.75), q(z, 4.9); e = np.minimum(np.minimum(ex, ey), ez)
    return d + k * (.62 * np.exp(-(e / .30) ** 2) + .26 * (np.exp(-(ex / 1.0) ** 2) + np.exp(-(ey / .8) ** 2) + np.exp(-(ez / 1.0) ** 2)) - 1.5 * (caso(ix, iy, iz) - .5) * sm(.05, .6, e) - .16 * (rum(X, Y, Z, .45, 72) - .5))
GRADI_ = lambda Z: -.62 - (Z - 10.25) * .449 # under the steps
def _piante(X, Z): # the two flat places, seen from above: that of the tower and that of the cottage
    w = 1.7 * (rum(X, 0 * X, Z, .13, 71) - .5); qx, qz = np.abs(X + 18.9) - 8.4, np.abs(Z - 1.0) - 7.2; return (np.sqrt((X / 11.2) ** 2 + (Z / 11.4) ** 2) - 1) * 11.3 + w, np.sqrt(np.maximum(qx, 0) ** 2 + np.maximum(qz, 0) ** 2) + np.minimum(np.maximum(qx, qz), 0) - 4.2 + w
def _prato(X, Y, Z): a, b = _piante(X, Z); return np.maximum(sm(1.0, 2.0, -a) * sm(-.9, -.3, Y), sm(.9, 1.9, -b) * sm(-2.1, -1.5, Y)) # where the grass grows
MASSI_ = [((-34.5, -3.2, -1.5), (4.8, 3.0, 4.8), 1.7), ((-34.0, .9, -1.9), (4.0, 2.6, 3.9), 1.4), ((-34.9, 3.9, -1.5), (3.0, 2.3, 2.8), 1.1), ((-33.9, 6.1, -1.9), (2.0, 1.8, 1.9), .9), ((-40.5, -7, 2.0), (4.4, 5.0, 5.4), 2.0), ((-38.8, -.9, 4.6), (2.5, 1.6, 2.3), 1.1),
    ((-10.2, -4.5, 14.4), (3.0, 2.1, 2.2), 1.4), ((-16.4, -5.2, 15.0), (2.4, 1.8, 2.0), 1.3), ((-23.6, -4.0, 14.0), (3.4, 2.6, 2.6), 1.5), ((-6.4, -5.9, 18.0), (1.7, 1.3, 1.5), .95), ((-29.2, -3.4, 12.2), (2.6, 2.9, 2.4), 1.4), ((-13.4, -6.1, 19.0), (1.9, 1.2, 1.5), .9)]
def rupe(X, Y, Z):
    a, b = _piante(X, Z); giu = np.maximum(-Y, 0); d = np.minimum(tag(a - .14 * giu, Y + .05 - .16 * (rum(X, 0 * Y, Z, .30, 73) - .5), .9), tag(b - .20 * giu, Y + 1.24 - .22 * (rum(X, 0 * Y, Z, .30, 74) - .5), .9)); g = GRADI_(Z); x = X + .04 * Z
    d = fus(d, tag(tag(np.abs(x) - 3.7 - .16 * np.maximum(g - Y, 0), (Y - g) * .91, .7), np.maximum(Z - 24, 7 - Z), .8), .8); d = tag(d, -np.maximum(np.maximum(np.abs(x) - 3.15, 9.9 - Z), g - Y), .25) # the slope of the steps, and the cut they go through
    d = fus(d, ell_(X, Y, Z, (-22, -18, -2), (27, 15, 19)), 3.) # its foot, towards the sea
    for i, (c, h, r) in enumerate(MASSI_): t = .35 * math.sin(i * 2.4); co, se = math.cos(t), math.sin(t); d = fus(d, scat_((X - c[0]) * co + (Z - c[2]) * se, Y - c[1] + .06 * (X - c[0]) * math.sin(i * 1.7), (Z - c[2]) * co - (X - c[0]) * se, (0, 0, 0), h, r), .35)
    p = _prato(X, Y, Z); d = granito(X, Y, Z, d, (1 - p) * (1 - .8 * sm(4.0, 3.0, np.abs(x)) * sm(9.5, 10.5, Z))); return tag(d, .908 * X + .419 * Z - 10.5 - .20 * np.minimum(giu, 6.5) + .5 * (rum(X, Y, Z, .35, 75) - .5), .9) # (the road passes on its right: it keeps its distance)
def granitica(nome, P, N, ao): # granite of the coast: rosy grey, with its lichens of gold; grass where it is flat, pink thrift and heather along the edges
    X, Y, Z = P.T.astype(f4); ny = N[:, 1]; C = np.repeat(visto('#b2a79c')[None], len(P), 0); mx = lambda s, k: C + (visto(s) - C) * np.clip(np.broadcast_to(k, (len(P),)), 0, 1)[:, None]; n1, n2, n3 = fbm(X, Y, Z, .13, 2, 81), fbm(X, Y, Z, .42, 2, 82), fbm(X, Y, Z, 1.3, 2, 83)
    C = mx('#c6ab9b', .75 * sm(.46, .68, n1)); C = mx('#8f8b8b', .55 * sm(.54, .74, n2)); C = mx('#d6cfc2', .45 * sm(.55, .72, n3) * sm(-.2, .5, ny)); C = mx('#c9a548', .62 * sm(.56, .70, fbm(X, Y, Z, .62, 2, 84)) * sm(.05, .55, ny)); C = mx('#7d776f', .6 * sm(-5.5, -10, Y))
    p = np.maximum(_prato(X, Y, Z), sm(.80, .93, ny) * sm(.40, .58, n2) * .9); C = mx('#8c9d4a', p); C = mx('#a8a85a', p * .65 * sm(.45, .66, n1)); C = mx('#71873f', p * .6 * sm(.48, .66, n3)); C = mx('#a86a96', .75 * sm(.55, .85, ny) * sm(.55, .68, fbm(X, Y, Z, .30, 2, 85)) * (1 - p))
    w = np.clip(.08 + .92 * ao, 0, 1)[:, None]; return C * (w + (1 - w) * np.array([.42, .40, .42]) * .5)
LUCI = {desertica: ([1.15, .80, .66], .68), granitica: ([1.06, .97, .88], .62)}; FONDO = {'rupe': -11.} # (below this nobody sees it)
ROCCE = {'pinna_a': (pinna_a, (-25, -3, -18), (25, 37, 9), .42, 2900, 620, desertica), 'pinna_b': (pinna_b, (-24, -3, -17), (25, 38, 9), .42, 2900, 620, desertica), 'pinna_c': (pinna_c, (-25, -3, -19), (25, 36, 9), .40, 3300, 700, desertica),
    'arco': (arco, (-54, -3, -17), (60, 37, 16), .50, 5200, 950, desertica), 'guglie': (guglie, (-26, -3, -19), (26, 54, 17), .45, 3000, 560, desertica), 'mesa': (mesa, (-92, -3, -76), (92, 82, 76), 1.3, 1900, 1900, desertica),
    'rupe': (rupe, (-52, -14, -15), (16, 10, 27), .36, 7400, 1500, granitica)}
def fai(nome, F):
    f, lo, hi, h, tri, tril, colore = ROCCE[nome]; luce_(*LUCI[colore]); P, Q = rete_(f, lo, hi, h); dice(nome, 'punti', len(P)); primo = None
    for suf, t in (('', tri), ('_l', tril)):
        if suf and t == tri: break
        pulito(); o = magra(oggetto('o', P, Q), t); p, i = legge(o); g = np.cross(p[i[:, 1]] - p[i[:, 0]], p[i[:, 2]] - p[i[:, 0]]); n = pendio(f, p, h * (.9 if not suf else 2.2)); i = i if (g * n[i].mean(1)).sum(1).mean() > 0 else i[:, ::-1]; i = i[p[i][:, :, 1].max(1) > FONDO.get(nome, -1.2)]; us, inv = np.unique(i, return_inverse=True); p, n, i = p[us], n[us], inv.reshape(-1, 3)
        if primo is None: ao = ombra(p, n, i, 15. if not nome.startswith('mesa') else 34., suolo=-.25 if nome not in FONDO else -6.); c = colore(nome, p, n, ao); primo = KDTree(len(p)); [primo.insert(Vector(q), k) for k, q in enumerate(p)]; primo.balance(); C0 = c
        else: c = np.array([np.mean([C0[k] for _, k, _ in primo.find_n(Vector(q), 3)], 0) for q in p])
        F.update({f'{nome}{suf}_p': p.astype(f4), f'{nome}{suf}_N': n.astype(f4), f'{nome}{suf}_c': np.clip(c, 0, 1).astype(f4), f'{nome}{suf}_i': i.astype(np.int32)}); dice(nome + suf, len(p), 'punti', len(i), 'triangoli, da', np.round(p.min(0), 1), 'a', np.round(p.max(0), 1))
if __name__ == '__main__':
    W = OUT + '/rocce.npz'; F = dict(np.load(W)) if SOLO and os.path.exists(W) else {}
    for nome in ROCCE:
        if not SOLO or nome in SOLO: fai(nome, F)
    np.savez(W, **F); luce_(*LUCI[desertica]); b = visto('#dd915c'); dice('fatto;', 'crema/base', np.round(visto('#f3d0a0') / b, 3), 'ruggine/base', np.round(visto('#b4583a') / b, 3))
