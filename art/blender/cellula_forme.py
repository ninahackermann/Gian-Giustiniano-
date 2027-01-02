"""Dentro la cellula (Evoluzione, pista 99, game/cellula.js), scolpito con le distanze: attrezzi di scogli.py, svolgimento di roma_giganti.py. Disegno nostro, dalla biologia che e' di tutti:
MITO il mitocondrio aperto, con le creste accese come una fornace; RER il reticolo, tende una sull'altra coi granelli d'oro; PETALO e ANELLO il poro del nucleo, otto parti come quello vero: un fiore che si apre davanti a chi arriva; ROSONE lo stesso poro piccolo,
le finestre della cattedrale; ORLO un sedicesimo del bordo della membrana (due file di perle e le code in mezzo); ZUCCHERO un anello della catena del DNA; BASEA e BASEB le due meta' di un gradino, vetro in una cornice d'oro;
CORDA la cromatina; PIEDE lo stivaletto della chinesina che cammina sul filo.
Assi: x a destra di chi guarda, y in alto, z verso chi guarda. Metri veri (il giocatore e' grande come un batterio).
blender --background --python cellula_forme.py -- cartella_uscita lato [only=mito,rer,...] [insieme]"""
import os, sys
_r = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'roma_giganti.py'), encoding='utf-8').read(); exec(compile(_r[:_r.index('# ---------------- LA LUPA')], 'roma_giganti.py', 'exec')) # the tools, without the wolf
SOLE = np.array([1.16, 1.02, 1.00]); _V.clear()
def schermo(c, ex=.78): return _sch(c, ex)
caso = lambda k, s=0: np.take(TAV, (np.floor(k).astype(np.int64) * 7919 + s * 1013 + 17) & 65535) # a number 0..1 for each k
mu_ = lambda a, b, t: a + (b - a) * t; PI_ = math.pi
# ---------------- IL MITOCONDRIO: a bean 27 m long, cut open towards who looks. Inside, the folds of the second skin come alternately from above and from below
MIR = lambda X: 5.5 + .20 * np.sin(X * .55 + .7) + .13 * np.sin(X * 1.15 + 2.) # how thick it is along its length
def mito_(X, Y, Z): # the bean: how far from its axis, and its radius there
    y = Y - (1.5 * np.cos(X * .115) - .75); return y, np.sqrt(MX(np.abs(X) - 7.9, 0) ** 2 + y ** 2 + (Z * 1.03) ** 2), MIR(X)
MP = 2.12
def crista(X, y, Z): # the nearest fold: how far from its middle, its number, where it ends
    u = X / MP + .20 * np.sin(y * .60 + 1.2) + .13 * np.sin(Z * .85 + X * .35) + .07 * np.sin(y * 1.7 + X); k = np.floor(u); q = (u - k - .5) * MP * .94; su = np.where(k % 2 == 0, 1., -1.); return q, k, su * y + .6 + 2.1 * caso(k, 3)
def taglio_m(X, y, Z): return Z - (1.55 + .45 * np.sin(X * .42 + .6) + .30 * np.sin(y * .75 + X * .2))
def mito0(X, Y, Z, fine=False):
    y, r, R = mito_(X, Y, Z); t = taglio_m(X, y, Z); q, k, e = crista(X, y, Z); lama = np.sqrt(q * q + MN(e, 0) ** 2) - (.46 + .10 * sm(1.1, .2, np.abs(e))) # (the tip of a fold is a little swollen)
    lama = tag(lama, t + .25 + .75 * caso(k, 5), .30); cav = MX(r - (R - 1.62), -(Z + 3.3)); d = tag(r - R, t, .42); d = fus(d, np.sqrt((r - R + .42) ** 2 + (t + .30) ** 2) - .50, .30); d = tag(d, -tag(cav, -lama, .34), .30) # the lip of the cut is round
    return tag(d, -MX(np.abs(r - (R - 1.02)) - .17, -(t + 1.1)), .16) # the thin space between the two skins
def mito(X, Y, Z, fine=False):
    d = mito0(X, Y, Z)
    if fine:
        y, r, R = mito_(X, Y, Z); t = taglio_m(X, y, Z); q, k, e = crista(X, y, Z); fuori = sm(-.30, -.02, r - R) * sm(.1, -.5, t); d = d - .075 * fuori * sm(.34, .62, rum(X, Y, Z, 1.45, 11)) - .05 * fuori * (np.sin(X * 1.9 + 1.6 * np.sin(y * .8)) + 1) * .5 # the outer skin: fine grains, soft wrinkles
        dentro = sm(.0, -.3, r - R + 1.5); d = d + .11 * dentro * sm(.16, .05, np.abs(q)) * sm(-.3, .3, e) * sm(-1.3, -.6, t); d = d - .09 * dentro * sm(.45, .66, rum(X, Y, Z, 2.3, 12)) # each fold is two skins: a groove along its edge; and the grains on it
    return d
mito.g = mito0
# ---------------- IL RETICOLO: sheets one over the other, wavy, each one reaching out a little differently; golden grains on them
RP = 1.72
def strato_r(X, Y, Z): # which sheet, how far from its middle
    w = Y + 2.3 * np.sin(X * .115 + .10 * Z + .5 + .05 * Y) + .75 * np.sin(X * .27 - Z * .16 + 1.9 - .10 * Y) + .035 * X * np.sin(Y * .21) + .30 * np.sin(Z * .62 + X * .22); u = w / RP; k = np.floor(u); return (u - k - .5) * RP * .92, k
def bordo_r(X, Y, Z, k): # the front of sheet k: how far beyond it we are; the heap is higher in the middle, and bulges
    f = 2.9 + 1.5 * np.sin(X * .17 + k * .55) + .7 * np.sin(X * .41 + k * 1.3) + .9 * np.sin(k * 2.4) - .085 * MX(Y - 9, 0) ** 1.28; cima = 20.5 - .030 * X ** 2 + 1.6 * np.sin(X * .33 + 1.); lati = np.sqrt(MX(np.abs(X) - 11.2 - 1.3 * np.sin(k * 2.3), 0) ** 2 + MX(-Z - 1.0, 0) ** 2 * .0); return MX(MX(Z - f, lati - 3.6), (Y - cima) * .8)
def rer0(X, Y, Z, fine=False):
    q, k = strato_r(X, Y, Z); b = bordo_r(X, Y, Z, k); h = .36 + .24 * sm(-1.5, -.2, b); g = MX(b + .55, 0); d = np.sqrt(MX(np.abs(q) - h + .34, 0) ** 2 + g ** 2) - .34 + MN(MX(np.abs(q) - h + .34, b + .55), 0) # a sheet with a full round edge
    buco = np.sqrt(((rum(X, k * 3.7, Z, .24, 31) - .5) * 9) ** 2 + ((rum(X, k * 3.7, Z, .24, 33) - .5) * 9) ** 2) - .62; d = tag(d, -buco, .3) # windows in the sheets
    w = np.sqrt(((rum(X, .0 * Y, Z, .17, 41) - .5) * 13) ** 2 + ((rum(X, .0 * Y, Z, .17, 43) - .5) * 13) ** 2) - 1.0; col = tag(w, b + .9, .5); d = fus(d, col, .8); return MX(d, -(Z + 4.4)) # and passages from one to the next
def grani(a, b, s): # little balls in rows, each a little out of its place: 0..1 how high
    i, j = np.floor(a), np.floor(b); h = 0
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1): p, q = i + di, j + dj; c = p * 131 + q * 57; x = a - p - .5 - .34 * (caso(c, s) - .5); y = b - q - .5 - .34 * (caso(c, s + 1) - .5); h = MX(h, np.sqrt(MX(1 - (x ** 2 + y ** 2) / .135, 0)) * (caso(c, s + 2) > .10))
    return h
def rib_r(X, Y, Z): # the grains on the sheets: on their flat faces and along the edge
    q, k = strato_r(X, Y, Z); b = bordo_r(X, Y, Z, k); pi = sm(.22, .42, np.abs(q)); return MX(grani(X / .62, Z / .62 + k * .37, 51) * pi, grani(X / .62 + k * .61, q / .60 + .5, 54) * sm(-.7, -.2, b) * (1 - pi))
def rer(X, Y, Z, fine=False):
    d = rer0(X, Y, Z)
    if fine: d = d - .17 * rib_r(X, Y, Z) - .05 * (rum(X, Y, Z, 1.7, 15) - .5)
    return d
rer.g = rer0
# ---------------- SHAPES THAT ARE ONE SHEET: F(u, v) says where each point lies, C(u, v, P, N, h) its colour, its relief and how much shade it is in. Every point of the picture is worked out by itself; the net of the game is taken from the same sheet
def sfuma_(A, r): # blurred by about r points
    for asse in (0, 1):
        for _ in range(2): n = A.shape[asse]; k = max(1, int(round(r))); q = np.pad(A, [(k, k) if i == asse else (0, 0) for i in range(A.ndim)], 'edge'); c = np.cumsum(np.concatenate([np.zeros_like(np.take(q, [0], asse)), q], asse), asse); A = (np.take(c, np.arange(2 * k + 1, n + 2 * k + 1), asse) - np.take(c, np.arange(0, n), asse)) / (2 * k + 1)
    return A
def verso_(P): du, dv = np.gradient(P, axis=1), np.gradient(P, axis=0); return vN(np.cross(du, dv).reshape(-1, 3)).reshape(P.shape)
def lamina(nome, F, C, nu, nv, W, H, su=1.): # su = -1 if u x v looks inside
    v, u = np.meshgrid(((np.arange(H) + .5) / H - .012) / .976, ((np.arange(W) + .5) / W - .012) / .976, indexing='ij'); u = np.clip(u, 0, 1); P = F(u, v); N = verso_(P) * su; h, c, ao = C(u, v, P, N); N = verso_(P + N * h[..., None]) * su; c = c * (.30 + .70 * np.clip(ao, 0, 1) ** 1.15)[..., None] ** np.array([1., 1.06, 1.14])
    j, i = np.meshgrid(np.arange(nv + 1), np.arange(nu + 1), indexing='ij'); p = F(i / nu, j / nv).reshape(-1, 3); e = 1e-3; n = vN(np.cross(F(np.minimum(i / nu + e, 1), j / nv) - F(np.maximum(i / nu - e, 0), j / nv), F(i / nu, j / nv + e) - F(i / nu, j / nv - e)).reshape(-1, 3)) * su; q = (np.arange(nv)[:, None] * (nu + 1) + np.arange(nu)).ravel(); I = np.concatenate([np.stack([q, q + 1, q + nu + 1], 1), np.stack([q + 1, q + nu + 2, q + nu + 1], 1)]); I = I if su > 0 else I[:, ::-1]
    return c.astype(f4), (N * .5 + .5).astype(f4), p, n, np.stack([.012 + .976 * i / nu, .012 + .976 * j / nv], 2).reshape(-1, 2), I
def piatta(alto, C, x0, x1, y0, y1, p2, I, W, H, z): # a flat thing with a relief: alto(x, y) its height, the same on the two faces. p2 = the net, seen from the front
    Y, X = np.meshgrid(y0 + (np.arange(H) + .5) / H * (y1 - y0), x0 + (np.arange(W) + .5) / W * (x1 - x0), indexing='ij'); Z = alto(X, Y); gy, gx = np.gradient(Z, (y1 - y0) / H, (x1 - x0) / W); N = vN(np.stack([-gx, -gy, np.ones_like(Z)], 2).reshape(-1, 3)).reshape(H, W, 3); m = (x1 - x0) / W
    ao = 1 - np.clip(.55 * (sfuma_(Z, .35 / m) - Z), 0, .6) - np.clip(.30 * (sfuma_(Z, 1.1 / m) - Z), 0, .4); c = C(X, Y, Z, N); c = c * (.30 + .70 * np.clip(ao, 0, 1) ** 1.15)[..., None] ** np.array([1., 1.06, 1.14]); p = np.column_stack([p2, z]); n = np.repeat([[0., 0., 1.]], len(p2), 0)
    return c.astype(f4), (N * .5 + .5).astype(f4), p, n, np.stack([(p2[:, 0] - x0) / (x1 - x0), (p2[:, 1] - y0) / (y1 - y0)], 1), I
def strisce(*q): # the colours one over the other: (colour, how much)
    c = None
    for k, w in q: k = visto(k) if isinstance(k, str) else A3(*k); w = np.asarray(w, f4); c = np.broadcast_to(k, w.shape + (3,)).astype(f4) if c is None else c + (k - c) * np.clip(w, 0, 1)[..., None]
    return c
liscia_t = lambda L, n=601: (lambda q, T: lambda x: np.interp(x, q, T))(np.linspace(0, 1, n), sfuma_(np.interp(np.linspace(0, 1, n), *zip(*L))[:, None], n * .035)[:, 0]) # a soft line through a few points, 0..1
# ---------------- IL FIORE, the gate of the nucleus. A petal, 24 m long: the hinge at 0, y towards the tip (when the flower is shut: towards the middle of the gate), z = its outer face. v .25 is the middle of the outer face, .75 of the inner one
LP = 24.; WP = liscia_t([(0, 3.5), (.10, 4.7), (.28, 7.1), (.44, 8.1), (.58, 7.9), (.74, 6.3), (.87, 4.0), (.95, 2.0), (1, .16)])
def petalo(q, v):
    f = v * TAU; x = -np.cos(f); w = WP(q); on = np.sin(q * 8.2 + 1.2 * np.sign(x)) * sm(.35, 1, np.abs(x)) * .40 * sm(0, .3, q); z = 7.2 * (1 - (1 - q) ** 2) + 2.3 * sm(.74, 1.06, q) - .20 * w * x ** 2 * (1 - .35 * q) + on; return np.stack([w * x, LP * q - 1.1 * sm(.8, 1, q), z + (.62 - .46 * q) * np.sin(f)], -1)
def petalo_c(q, v, P, N):
    f = v * TAU; x = -np.cos(f); dentro = sm(.15, -.15, np.sin(f)); X, Y, Z = (P[..., i] for i in range(3)); n1, n2 = (fbm(X, Y, Z, k, 2, s) for k, s in ((.16, 61), (.6, 62))); k = np.arcsin(np.clip(x, -1, 1)) / PI_ * 15 + .25 * np.sin(q * 5); ve = np.abs(k - np.round(k)) * 2; riga = sm(.34, .0, ve) * sm(.02, .12, q) * sm(1.0, .80, q) # the veins run from the hinge to the tip
    c0 = strisce(('#e25f7a', np.ones_like(q)), ('#f4868a', sm(.18, .62, q + .2 * (n1 - .5))), ('#ffc0a6', sm(.55, .98, q + .16 * (n1 - .5))), ('#c94a72', .5 * sm(.30, .0, q)), ('#ffd9be', .7 * sm(.80, 1, np.abs(x))), ('#d4567a', .42 * riga)); c1 = strisce(('#ffe7b4', np.ones_like(q)), ((1.30, .62, .12), .92 * sm(.34, .0, q + .10 * (n1 - .5))), ('#ffa492', .92 * sm(.50, .96, q + .14 * (n1 - .5) + .12 * np.abs(x))), ('#ff8f92', .7 * sm(.86, 1.02, q)), ('#fff6dc', .5 * sm(.55, .0, np.abs(x)) * sm(.2, .5, q)), ('#f29a6a', .40 * riga))
    return -.10 * riga * (1 - .4 * dentro) + .05 * (n2 - .5), c0 * (1 - dentro[..., None]) + c1 * dentro[..., None], 1 - .30 * sm(.10, .0, q) - .10 * riga
# ---------------- L'ANELLO round the gate: an eighth, 25 m from the middle: great golden pearls and small ones, in turn. y away from the middle
RA = 25.; PA = 4
def anello(u, v):
    a = (u - .5) * TAU / 8; f = u * PA % 1; f = np.where(u >= 1, 1e-4, f); R = np.where(f < .70, .55 + 1.75 * np.sqrt(np.clip(1 - ((f / .70) * 2 - 1) ** 2, 0, 1)), .55 + .80 * np.sqrt(np.clip(1 - (((f - .70) / .30) * 2 - 1) ** 2, 0, 1))); b = v * TAU; r = RA + R * np.cos(b); return np.stack([r * np.sin(a), r * np.cos(a), R * np.sin(b)], -1)
def anello_c(u, v, P, N): f = u * PA % 1; X, Y, Z = (P[..., i] for i in range(3)); n1 = fbm(X, Y, Z, .5, 2, 63); g = (f < .70) * 1.; b = np.minimum(np.abs(f), np.minimum(np.abs(f - .70), np.abs(f - 1))); return 0 * u, strisce(('#f3ae3e', np.ones_like(u)), ('#ffd98c', .6 * sm(.35, .75, n1)), ('#ffeccb', .85 * (1 - g))), .45 + .55 * sm(0, .085, b)
# ---------------- IL ROSONE: a round window, 9.4 m: a ring of pearls, eight thin ribs, a small ring in the middle. The glass is baked grey: the game lights it
def rosone(X, Y):
    r = np.sqrt(X * X + Y * Y); a = np.arctan2(Y, X) / TAU * 8; c = np.abs(a - np.round(a)) * TAU / 8 * r; p = np.abs(a * 2 - np.round(a * 2)) * TAU / 16 * r; t = lambda d, k: np.sqrt(np.clip(1 - (d / k) ** 2, 0, 1)) * k
    q = np.sqrt((r - 4.12) ** 2 + p ** 2); return np.maximum.reduce([.10 * sm(4.7, 4.5, r), .92 * t(r - 4.12, .56), (.34 + 1.05 * t(q, .60)) * (q < .60), .80 * t(c, .20) * sm(3.9, 3.6, r) * sm(.8, 1.0, r) + .02, .95 * t(r - 1.0, .26)]) * (r < 4.69)
def rosone_c(X, Y, Z, N): r = np.sqrt(X * X + Y * Y); ve = sm(.20, .13, Z) * (r < 3.75); n = fbm(X, Y, 0 * X, .9, 2, 64); return strisce(('#f0aa3e', np.ones_like(X)), ('#ffe0a0', .6 * sm(.35, .75, n)), ('#fff0cc', .7 * sm(.75, 1.05, Z)), ((.9, .9, .9), ve))
# ---------------- I GRADINI: half a step each, x from the chain (0) to the middle. A leaf of glass in a golden frame: two panes (A, 16.2 m), one pane (B, 13 m); at the end a pearl, which meets the one of the other half
def foglia(L): # its outline: half width along x
    W_ = liscia_t([(x / L[-1][0], w) for x, w in L]); return lambda x: W_(x / L[-1][0]) * np.sqrt(np.clip((L[-1][0] - x) / .9, 0, 1)) * np.sqrt(np.clip((x + .6) / .5, 0, 1))
def gradino(L, perla):
    w = foglia(L); xs = np.linspace(-.6, L[-1][0], 700); B = np.concatenate([np.stack([xs, w(xs)], 1), np.stack([xs, -w(xs)], 1)])[::3]
    def orlo2(X, Y): x, y = X.ravel(), Y.ravel(); d = np.full(len(x), 1e9); [np.minimum(d, (x - a) ** 2 + (y - b) ** 2, out=d) for a, b in B]; d = np.sqrt(d).reshape(X.shape); return np.where(np.abs(Y) < w(X), d, -d)
    def alto(X, Y): e = orlo2(X, Y); t = .60 * np.sqrt(np.clip(1 - ((e - .48) / .50) ** 2, 0, 1)); v = .12 + .30 * (1 - np.exp(-np.clip(e - .8, 0, 9) * .9)); p = .95 * np.sqrt(np.clip(1 - ((X - perla) ** 2 + Y ** 2) / .95 ** 2, 0, 1)); return np.maximum(np.where(e > .48, np.maximum(t, v * (e > .7)), t), p) * (e > -.95)
    def col(X, Y, Z, N): e = orlo2(X, Y); ve = sm(.93, 1.02, e); n = fbm(X, Y, 0 * X, .7, 2, 65); ri = sm(.5, .0, np.abs((X + Y * .9) * .42 % 2 - 1.1)) * .5; return strisce(('#efa93c', np.ones_like(X)), ('#ffdd98', .6 * sm(.3, .75, n)), ('#fff0cc', .6 * sm(.5, .62, Z) * (1 - ve)), ((.50, .50, .50), ve), ((.96, .96, .96), ve * np.clip(.75 * sm(.9, 2.3, e) + .35 * ri, 0, 1)))
    return w, alto, col
GA = gradino([(-.6, .55), (1.6, .62), (2.8, 1.25), (4.2, 2.15), (5.6, 2.42), (7.0, 2.05), (8.4, 1.30), (9.8, 2.10), (11.4, 2.95), (12.9, 2.75), (14.3, 1.65), (15.5, .6)], 15.35); GB = gradino([(-.6, .55), (2.2, .62), (3.6, 1.30), (5.4, 2.60), (7.2, 3.20), (9.0, 2.85), (10.8, 1.65), (12.3, .6)], 12.15)
def rete_foglia(w, L, nx, ny): # the net of one face, closer where the outline turns
    x = -.6 + (L + .6) * np.linspace(0, 1, nx + 1); x[-1] = L - .05; y = np.sin(np.linspace(-1, 1, ny + 1) * math.pi / 2); X, V = np.meshgrid(x, y, indexing='ij'); p = np.stack([X, V * np.maximum(w(X), .05)], 2).reshape(-1, 2); q = (np.arange(nx)[:, None] * (ny + 1) + np.arange(ny)).ravel(); return p, np.concatenate([np.stack([q, q + ny + 1, q + 1], 1), np.stack([q + 1, q + ny + 1, q + ny + 2], 1)])
def rete_tonda(R, n): # rings of points round the middle
    p = [(0, 0)]; I = []
    for k, r in enumerate(R): a = np.arange(n) / n * TAU; p += [(r * np.cos(b), r * np.sin(b)) for b in a]; o = 1 + k * n; I += [(0, o + j, o + (j + 1) % n) for j in range(n)] if not k else sum(([(o - n + j, o + j, o + (j + 1) % n), (o - n + j, o + (j + 1) % n, o - n + (j + 1) % n)] for j in range(n)), [])
    return np.array(p, float), np.array(I)
def fogli(nome, W, H): # everything that is made in this way: colour, normals, and the net
    if nome == 'zucchero': return anelli(W, H, (17, 12), (20, 8))
    if nome == 'zucchero_l': return anelli(W, H, (9, 6), (10, 4))
    if nome == 'petalo': return lamina(nome, petalo, petalo_c, 16, 16, W, H, -1.)
    if nome == 'anello': return lamina(nome, anello, anello_c, 60, 8, W, H, -1.)
    if nome == 'rosone': p, I = rete_tonda([1.0, 3.6, 3.85, 4.35, 4.69], 24); return piatta(rosone, rosone_c, -4.9, 4.9, -4.9, 4.9, p, I, W, H, np.interp(np.hypot(*p.T), [0, 1, 3.6, 3.85, 4.35, 4.69], [.1, .1, .1, .62, .70, 0]))
    w, alto, col = {'basea': GA, 'baseb': GB}[nome]; L = {'basea': 16.2, 'baseb': 13.0}[nome]; p, I = rete_foglia(w, L - .7, 30 if nome == 'basea' else 24, 4); q = np.clip(np.abs(p[:, 1]) / np.maximum(w(p[:, 0]), .05), 0, 1); c, n, p, N, u, I = piatta(alto, col, -.9, L + .2, -3.5, 3.5, p, I, W, H, .52 * (1 - q ** 3) ** .6 * np.clip((L - .7 - p[:, 0]) / .5, 0, 1) ** .5); k = len(p); return c, n, np.concatenate([p, p * (1, 1, -1)]), np.concatenate([N, N * (1, 1, -1)]), np.concatenate([u, u]), np.concatenate([I, I[:, ::-1] + k]) # the two faces share the picture
FOGLI = ('zucchero', 'zucchero_l', 'petalo', 'anello', 'rosone', 'basea', 'baseb')
# ---------------- L'ORLO della membrana: a sixteenth of the gate. y = how far from the middle; outside (z 0) the amber heads, 24 m; inside (z -6.6) the blue ones, 17.6 m; the tails between them
NL = 5; SET = TAU / 16
def orlo_(X, Y, Z): # polar: along the edge (in lipids), across the cut
    r = np.sqrt(X ** 2 + Y ** 2); a = np.arctan2(X, Y) / SET * NL; i = np.floor(a); return r, a - i - .5, i
def orlo0(X, Y, Z, fine=False, pelle=False):
    r, v, i = orlo_(X, Y, Z); la = SET / NL; d = None
    for j, (rr, z, R) in enumerate(((23.6, -.9, .98), (25.35, -.45, 1.0), (27.1, -.35, 1.0))): # heads outside: the edge, and two rows that go on into the wall
        w = v - (.5 * np.sign(v) if j % 2 else 0); q = np.sqrt((w * la * r) ** 2 + (r - rr) ** 2 + (Z - z) ** 2) - R; d = q if d is None else fus(d, q, .22)
    for j, (rr, z, R) in enumerate(((18.3, -6.3, .92), (19.9, -7.5, .90))): w = v - (.5 * np.sign(v) if j % 2 else 0); q = np.sqrt((w * la * r) ** 2 + (r - rr) ** 2 + (Z - z) ** 2) - R; d = fus(d, q, .20)
    n = (A3(18.3, -6.3) - A3(23.6, -.9)); l = np.linalg.norm(n); n = n / l; t = ((r - 23.6) * n[0] + (Z + .9) * n[1]) / l; h = (r - 23.6) * n[1] - (Z + .9) * n[0]; on = .16 * np.sin(t * 15 + i * 1.7) + .10 * np.sin(t * 27 + i * 2.9); w2 = np.abs(np.abs(v + on * .35) - .25) * la * r; code = np.sqrt(w2 ** 2 + (h + .10) ** 2) - .36 * (1 - .40 * sm(.10, .02, np.abs(t - .5))); code = MX(code if not pelle else h - .12, (np.abs(t - .5) - .46) * l); d = fus(d, code, .25) # two tails for each head, wavy, that meet in the middle
    pieno = MX(MX(r - 28.0, Z + .95), h + .62); pieno = MX(pieno, -(Z + 7.4)); return fus(d, pieno, .2)
def orlo(X, Y, Z, fine=False): return orlo0(X, Y, Z) - (.05 * (rum(X, Y, Z, 1.8, 19) - .5) if fine else 0)
orlo.g = orlo0
def orlo_pelle(X, Y, Z): return orlo0(X, Y, Z, pelle=True)
PRO = A3((28.3, -.40), (23.7, -.75), (18.25, -6.25), (20.7, -8.0)) # the outline of the cut, from the outside in
def spicchio(): # the skin it is baked on, already opened: a regular net laid on the heads and on the tails taken as one smooth sheet; along the edge one way, along the outline the other
    L = np.linalg.norm(np.diff(PRO, axis=0), axis=1); s0 = np.concatenate([[0], np.cumsum(L)]); T = np.concatenate([np.linspace(0, L[0] + .9, 13), np.linspace(L[0] + .9, L[0] + L[1] - .9, 5)[1:], np.linspace(L[0] + L[1] - .9, s0[-1], 11)[1:]]); q = np.diff(PRO, axis=0) / L[:, None]; nn = np.stack([q[:, 1], -q[:, 0]], 1); n, m = 30, len(T) - 1
    k = np.clip(np.searchsorted(s0, T, 'right') - 1, 0, 2); c = PRO[k] + q[k] * (T - s0[k])[:, None]; V = nn[k].copy()
    for j in (1, 2): w = np.clip((T - s0[j]) / 1.4, -1, 1) * .5 + .5; v = nn[j - 1] * (1 - w[:, None]) + nn[j] * w[:, None]; z = np.abs(T - s0[j]) < 1.4; V[z] = v[z]
    V /= np.linalg.norm(V, axis=1)[:, None]; i, j = np.meshgrid(np.arange(n + 1), np.arange(m + 1), indexing='ij'); a = (i / n - .5) * SET; si, co = np.sin(a).ravel(), np.cos(a).ravel(); r, z, vr, vz = (x[j].ravel() for x in (c[:, 0], c[:, 1], V[:, 0], V[:, 1])); O = np.stack([r * si, r * co, z], 1); D = np.stack([vr * si, vr * co, vz], 1); h = np.full(len(O), 1.7)
    for _ in range(60): h = np.maximum(h - .8 * np.clip(orlo_pelle(*(O + D * h[:, None]).T.astype(f4)), -.3, .4), -1.3)
    P = O + D * h[:, None]; N = pendio(orlo_pelle, P, .12); uv = np.stack([.012 + .976 * i / n, .012 + .976 * T[j] / s0[-1]], 2).reshape(-1, 2); q = (np.arange(n)[:, None] * (m + 1) + np.arange(m)).ravel(); I = np.concatenate([np.stack([q, q + m + 1, q + 1], 1), np.stack([q + 1, q + m + 1, q + m + 2], 1)]); g = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); I = I if (g * N[I[:, 0]]).sum() > 0 else I[:, ::-1]; return P, N, uv[I].reshape(-1, 2), I.ravel(), np.arange(I.size).reshape(-1, 3), (P, N, uv, I)
# ---------------- LA CATENA del DNA: one link, 11.2 m along z: a thread with a great pearl on it (the phosphate) and a five-sided ring (the sugar). Two nets of it: for near and for far
ZL = 11.2
def prof_z(n=900): z = np.linspace(-6.45, .75, n); d = np.abs(z + 2.75); R = np.where(d < 1.95, np.sqrt(np.clip(1.95 ** 2 - d ** 2, 0, 9)), 0); R = np.sqrt(sfuma_(np.maximum(R, .84 + .05 * np.cos(z / ZL * TAU * 2))[:, None] ** 2, 7)[:, 0]); s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(z), np.diff(R)))]); return s / s[-1], z, R
SZ, ZZ, RZ = prof_z()
def filo_d(u, v): z, R, b = np.interp(u, SZ, ZZ), np.interp(u, SZ, RZ), v * TAU; return np.stack([R * np.cos(b), R * np.sin(b), z], -1)
def filo_c(u, v, P, N): z, b = np.interp(u, SZ, ZZ), v * TAU; f = np.abs(z + 2.75); X, Y, Z = (P[..., i] for i in range(3)); n1 = fbm(X, Y, Z, .55, 2, 66); co = np.sqrt(np.clip(1 - ((f - 1.62) / .26) ** 2, 0, 1)); ve = np.abs(np.abs(z + 2.75) - .0); return .20 * co + .10 * np.sqrt(np.clip(1 - (ve / .16) ** 2, 0, 1)), strisce(('#ffe2b0', np.ones_like(u)), ('#f4a63a', sm(2.02, 1.86, f)), ('#ffcf74', .55 * sm(2.02, 1.86, f) * sm(.35, .75, n1)), ('#fff0cc', sm(.0, .35, co)), ('#fff0cc', sm(.17, .12, ve))), 1 - .45 * sm(.30, .0, np.abs(f - 2.0)) - .25 * sm(.10, .0, np.abs(f - 1.33)) - .25 * sm(.07, .0, np.abs(ve - .19)) - .35 * np.maximum(sm(.1, .7, z), sm(-5.9, -6.4, z))
_a5 = np.arange(-360, 1081) / 720 * TAU; _t5 = (_a5 / (TAU / 5) - np.floor(_a5 / (TAU / 5) + .5)) * TAU / 5; R5 = sfuma_((1.55 / (.45 + .55 * np.cos(_t5)))[:, None], 13)[:, 0] # five sides, round corners
def cinque(u, v): a, b = u * TAU, v * TAU; r = np.interp(a, _a5, R5) + .68 * np.cos(b); return np.stack([-.90 * np.sin(b), r * np.sin(a), 2.75 + r * np.cos(a)], -1)
def cinque_c(u, v, P, N): X, Y, Z = (P[..., i] for i in range(3)); n1 = fbm(X, Y, Z, .55, 2, 67); b = v * TAU; return 0 * u, strisce(('#ec747a', np.ones_like(u)), ('#ffae9c', .55 * sm(.3, .75, n1)), ('#ffd8c2', .8 * sm(-.55, -.95, np.cos(b)))), .70 + .30 * sm(-1, -.2, np.cos(b))
def anelli(W, H, a, b): # the two parts side by side on their place
    w = W // 2; q1 = lamina('', filo_d, filo_c, *a, w, H, -1.); q2 = lamina('', cinque, cinque_c, *b, W - w, H, -1.); k = len(q1[2]); f = w / W; return np.concatenate([q1[0], q2[0]], 1), np.concatenate([q1[1], q2[1]], 1), np.concatenate([q1[2], q2[2]]), np.concatenate([q1[3], q2[3]]), np.concatenate([q1[4] * (f, 1), q2[4] * (1 - f, 1) + (f, 0)]), np.concatenate([q1[5], q2[5] + k])
# ---------------- LA CROMATINA: a straight piece of cord along z (eight rounds of the spring, 13 m): round the cord, the thread with its pearls. The game winds it into heaps (cellula.js)
PG = 1.62; LC = 8 * PG
def corda_(X, Y, Z): v = Z / PG - np.arctan2(Y, X) / TAU; return np.sqrt(X * X + Y * Y), v
def corda0(X, Y, Z, fine=False): q, v = corda_(X, Y, Z); v = np.abs(v - np.floor(v) - .5) * 2; return (q - 1.30 - .74 * np.sqrt(MX(1 - (v / .95) ** 2, 0))) * .86
def perla_g(X, Y, Z): q, v = corda_(X, Y, Z); k = np.floor(v); v = np.abs(v - k - .5) * 2; u = np.arctan2(Y, X) / TAU * 7 + .5 * k; u = np.abs(u - np.floor(u) - .5) * 2; return sm(.95, .45, np.sqrt(v ** 2 + u ** 2)) # the pearls along the thread: 0..1
def corda(X, Y, Z, fine=False): return corda0(X, Y, Z) - ((.15 * perla_g(X, Y, Z) + .04 * (rum(X, Y, Z, 2.1, 22) - .5)) if fine else 0)
corda.g = corda0
def rotolo(): # the cylinder it is baked on, already opened: along it one way, round it the other
    n, m = 64, 40; i, j = np.meshgrid(np.arange(n + 1), np.arange(m + 1), indexing='ij'); a = (j / m - .5) * TAU; P = np.stack([1.72 * np.cos(a), 1.72 * np.sin(a), i / n * LC], 2).reshape(-1, 3); N = vN(P * (1, 1, 0)); uv = np.stack([.012 + .976 * i / n, .012 + .976 * j / m], 2).reshape(-1, 2); q = (np.arange(n)[:, None] * (m + 1) + np.arange(m)).ravel(); I = np.concatenate([np.stack([q, q + 1, q + m + 1], 1), np.stack([q + 1, q + m + 2, q + m + 1], 1)]); return P, N, uv[I].reshape(-1, 2), I.ravel(), np.arange(I.size).reshape(-1, 3)
# ---------------- LO STIVALETTO: z = the way it walks, the sole at y 0, the ankle at the top (0, 4.1, -.7)
def piede0(X, Y, Z, fine=False):
    d = ell_(X, Y, Z, (0, 1.15, .75), (1.45, 1.20, 2.25)); d = fus(d, ell_(X, Y, Z, (0, 1.55, -.75), (1.20, 1.45, 1.35)), .8); d = fus(d, cap_(X, Y, Z, (0, 2.0, -.7), (0, 4.0, -.75), .84, .74), .6); d = fus(d, np.sqrt((np.sqrt(X ** 2 + (Z + .75) ** 2) - .74) ** 2 + (Y - 3.75) ** 2) - .34, .15)
    return tag(d, -(Y - .02), .25)
def piede(X, Y, Z, fine=False):
    d = piede0(X, Y, Z); return d + (.07 * sm(.10, .02, np.abs(Y - .52 - .05 * np.sin(Z))) * sm(.0, .6, np.abs(d) * 0 + 1) - .04 * (rum(X, Y, Z, 2.2, 24) - .5) if fine else 0)
piede.g = piede0
# ---------------- the colours, as they must be seen in the light of the cell
def tinte(nome, P, N, d):
    X, Y, Z = P.T.astype(f4); n = len(P); g = FORME[nome][0].g; G = lambda e: g(*(P + N * e).T.astype(f4)); n1, n2, n3 = fbm(X, Y, Z, .20, 2, 91), fbm(X, Y, Z, .75, 2, 92), fbm(X, Y, Z, 2.4, 2, 93); C = None
    def su(c, k): nonlocal C; c = visto(c) if isinstance(c, str) else A3(*c); C = np.repeat(c[None], n, 0) if C is None else C + (c - C) * np.clip(np.broadcast_to(k, (n,)), 0, 1)[:, None]
    if nome == 'mito':
        y, r, R = mito_(X, Y, Z); t = taglio_m(X, y, Z); q, k, e = crista(X, y, Z); dentro = sm(-.9, -1.5, r - R); prof = np.clip((-t - .2) / 3.6, 0, 1)
        su('#e06a78', 1); su('#f08c86', .7 * sm(.42, .70, n1)); su('#c04d70', .6 * sm(.50, .74, n2)); su('#ffb6a0', .5 * sm(.52, .74, n3)); su('#a83c6c', .55 * sm(.2, -.8, N[:, 1])); lab = sm(-1.35, -.35, t) * sm(.95, .35, R - r) ; su('#ffe0c0', .92 * lab) # coral outside, the cut edge like cream
        su('#ffd9a6', dentro); lam = sm(.75, .25, np.abs(q)) * sm(-.9, .1, e); su('#ffeccb', .8 * dentro * lam * sm(-.9, -.2, t)); su((1.35, .58, .085), dentro * sm(.06, .55, prof)); su((1.60, .34, .020), .85 * dentro * sm(.50, .95, prof)); su((.95, .16, .03), .55 * dentro * sm(.45, .8, prof) * sm(.45, .7, n2)) # the deeper, the more it glows
    elif nome == 'rer':
        q, k = strato_r(X, Y, Z); b = bordo_r(X, Y, Z, k); su('#b65a9e', 1); su('#d97fae', .8 * sm(-2.6, -.3, b)); su('#f3a6b6', .75 * sm(-.9, -.1, b) * sm(.3, .6, n1 + .2)); su('#8c4a9c', .7 * sm(.55, .75, n2)); su('#7a3f94', .75 * sm(-2.2, -4.5, b)); su('#ffd37c', .95 * sm(.35, .70, rib_r(X, Y, Z))); su('#fff0c4', .6 * sm(.80, .98, rib_r(X, Y, Z)))
    elif nome == 'orlo':
        r, v, i = orlo_(X, Y, Z); t = ((r - 23.6) * (18.3 - 23.6) + (Z + .9) * (-5.4)) / (5.3 ** 2 + 5.4 ** 2); su('#ffe9cc', 1); su('#e9bfa6', .7 * sm(.45, .7, n3)); su('#f5b04c', sm(.07, -.02, t)); su('#ffdf9c', .6 * sm(.07, -.02, t) * sm(.45, .7, n2)); su('#62b8e0', sm(.93, 1.02, t)); su('#c2ecff', .5 * sm(.93, 1.02, t) * sm(.45, .7, n2)); su('#b0705e', .45 * sm(.7, .25, np.clip(G(.7) / .7, 0, 1)) * sm(.1, .2, t) * sm(.9, .8, t))
    elif nome == 'corda':
        q, v = corda_(X, Y, Z); su('#8f6fd0', 1); su('#c9a2ec', .75 * perla_g(X, Y, Z)); su('#5a3fa0', .8 * sm(1.75, 1.35, q)); su('#ffd0e0', .35 * sm(.5, .9, perla_g(X, Y, Z)) * sm(.3, .8, n2))
    else: su('#f28a5c', 1); su('#ffb98a', .7 * sm(.42, .7, n2)); su('#fff0d8', .92 * sm(.62, .46, Y)); su('#ffe6b0', .95 * sm(3.35, 3.5, Y) * sm(4.2, 4.0, Y)); su('#c9603e', .5 * sm(.2, -.6, N[:, 1]))
    return C
# ---------------- shapes: (function, from, to, step, triangles, place on the sheet)
PESI, ZONE = {}, {'rer': lambda ce: (ce[:, 0] > -5) * 1 + (ce[:, 0] > 5), 'mito': lambda ce: (ce[:, 0] > 0) * 1}
FORME = {'mito': (mito, (-14.6, -6.6, -6.2), (14.6, 7.4, 3.6), .17, 7200, (0, 0, .5, .5)), 'rer': (rer, (-16.6, -.9, -4.9), (16.6, 23.6, 8.2), .24, 7400, (.5, 0, .5, .5)), 'petalo': (None, 0, 0, 0, 0, (0, .5, .375, .375)), 'anello': (None, 0, 0, 0, 0, (.375, .8125, .3125, .0625)), 'orlo': (orlo, (-6.2, 16.6, -8.6), (6.2, 29.2, 1.2), .13, 1900, (.375, .5, .3125, .3125)),
  'corda': (corda, (-2.4, -2.4, 0), (2.4, 2.4, LC), .10, 0, (.6875, .5, .25, .25)), 'zucchero': (None, 0, 0, 0, 0, (0, .875, .25, .125)), 'zucchero_l': (None, 0, 0, 0, 0, (0, .875, .25, .125)), 'basea': (None, 0, 0, 0, 0, (.25, .875, .25, .125)), 'baseb': (None, 0, 0, 0, 0, (.5, .875, .1875, .125)), 'rosone': (None, 0, 0, 0, 0, (.6875, .8125, .1875, .1875)), 'piede': (piede, (-1.9, -.3, -2.6), (1.9, 4.5, 3.3), .07, 520, (.875, .8125, .125, .1875))}
if 'attrezzi' not in ARG and 'insieme' not in ARG:
    LA = AL = LATO
    for nome, (f, lo, hi, passo, tri, (rx, ry, rw, rh)) in FORME.items():
        if SOLO and nome not in SOLO: continue
        sc = pulito(); W, H = round(rw * LA), round(rh * AL)
        if nome in FOGLI: c, n, p, nn, u, i = fogli(nome, W, H); np.savez(f'{OUT}/pezzo_{nome}.npz', c=c, n=n, p=p, N=nn, u=u * (rw, rh) + (rx, ry), i=i); dice(nome, 'triangoli', len(i), 'punti', len(p), 'volume', round(float(np.einsum('ij,ij->i', p[i[:, 0]], np.cross(p[i[:, 1]], p[i[:, 2]])).sum() / 6), 1)); continue
        if nome == 'corda': P, N, uv, vi, tr = rotolo(); c, n, m, ao = cuoce(nome, f, P, N, uv, vi, tr, W, H); c, n = allarga((c, n), m, 10); np.savez(f'{OUT}/pezzo_{nome}.npz', c=c, n=n, p=P[:3], N=N[:3], u=np.zeros((3, 2)), i=np.array([[0, 1, 2]])); dice(nome, 'foglio pieno %.2f' % m.mean(), 'ombra media %.2f' % ao); continue
        if nome == 'orlo': P, N, uv, vi, tr, (p, nn, u, i) = spicchio(); c, n, m, ao = cuoce(nome, f, P, N, uv, vi, tr, W, H); c, n = allarga((c, n), m, 10); np.savez(f'{OUT}/pezzo_{nome}.npz', c=c, n=n, p=p, N=nn, u=u * (rw, rh) + (rx, ry), i=i); dice(nome, 'triangoli', len(i), 'punti', len(p), 'foglio pieno %.2f' % m.mean(), 'ombra media %.2f' % ao); continue
        P, Q = rete_(f, lo, hi, passo); dice(nome, 'rete', len(P))
        if nome in ('mito', 'rer'): lim = {'mito': -4.6, 'rer': -4.2}[nome]; Q = Q[~((P[Q][:, :, 2] < lim).all(1))] if nome == 'rer' else Q; u, i = np.unique(Q, return_inverse=True); P, Q = P[u], i.reshape(-1, 4) # what is never seen stays out
        o = magra(oggetto(nome, P, Q), tri); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); P, N, uv, vi, tr = svolge(o, rw / rh, peso=PESI.get(nome), zone=ZONE.get(nome)); c, n, m, ao = cuoce(nome, f, P, N, uv, vi, tr, W, H); c, n = allarga((c, n), m, 10)
        nn = pendio(lambda *q: f(*q), P, e=passo * .5); K, inv = np.unique(np.concatenate([vi[:, None], np.round(uv * 8192).astype(int)], 1), axis=0, return_inverse=True); inv = inv.ravel(); np.savez(f'{OUT}/pezzo_{nome}.npz', c=c, n=n, p=P[K[:, 0]], N=nn[K[:, 0]], u=K[:, 1:] / 8192 * (rw, rh) + (rx, ry), i=inv[tr]); dice(nome, 'triangoli', len(tr), 'punti', len(K), 'foglio pieno %.2f' % m.mean(), 'ombra media %.2f' % ao)
if 'insieme' in ARG: # the pieces on the one sheet
    LA = AL = LATO; col, nor, J = np.zeros((AL, LA, 3), f4), np.full((AL, LA, 3), .5, f4), {}
    for nome, q in FORME.items(): z = np.load(f'{OUT}/pezzo_{nome}.npz'); H, W = z['c'].shape[:2]; y0, x0 = round(q[5][1] * AL), round(q[5][0] * LA); col[y0:y0 + H, x0:x0 + W] = z['c']; nor[y0:y0 + H, x0:x0 + W] = z['n']; J[nome] = {a: z[a] for a in 'pNui'}
    g = np.where(col <= .0031308, col * 12.92, 1.055 * np.maximum(col, 1e-9) ** (1 / 2.4) - .055); dice('colore', webp(f'{OUT}/cellula.webp', g, 84), 'KB; rilievo', webp(f'{OUT}/cellula_n.webp', nor.reshape(AL // 2, 2, LA // 2, 2, 3).mean((1, 3)), 88), 'KB'); np.savez_compressed(f'{OUT}/cellula.npz', **{f'{k}_{a}': v for k, q in J.items() for a, v in q.items()})
