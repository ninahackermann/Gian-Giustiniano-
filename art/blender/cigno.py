"""L'Isola: i cigni vivi della laguna (game/isola.js). Il cigno reale, bianco, col becco arancione e il nodo nero, e il suo piccolo grigio. Misure vere in metri, guarda verso +z, y in su, 0 = il pelo dell'acqua.
  cigno       tutto intero: corpo, ali raccolte un po' alzate a vela (nel mezzo c'e' il posto per i piccoli), coda, collo e testa. Il collo nasce DRITTO verso l'alto dall'origine ATTACCO e si piega nel gioco: quattro
              angoli (da sotto in su, dalla verticale, + in avanti) e l'inclinazione della testa, cosi' lo stesso cigno nuota, beve, si pulisce o fa mezzo cuore. Il numero «t» di ogni punto: -3 le zampe nere, che si vedono solo in volo, -2 le ali raccolte (spariscono quando si aprono quelle vere), -1 corpo, 0…1 lungo il collo, 1 testa
  cigno_ala   l'ala destra aperta, origine alla spalla
  cignetto    il piccolo, tutto intero
Ogni pezzo e' una griglia stesa su un suo rettangolo del foglio: forma, colore e rilievo escono dalle stesse funzioni, da vicino e da lontano («_l»).
blender --background --python cigno.py -- cartella [vedi]     scrive cigni.webp (colore) e cigni_n.webp (pendenze e lucido), 1024 x 512, e cigni.npz"""
import os
QUI = os.path.dirname(os.path.abspath(__file__)); PG = open(os.path.join(QUI, 'pinguino.py'), encoding='utf-8').read(); exec(PG[PG.index('import bpy'):PG.index('# ================= LA FORMA')])
for a_, b_ in (('def traccia(', 'def F_busto('), ('def penne(', 'PROF = {}'), ('def cielo(', 'piede = lambda'), ('def normale(', 'for k, (x, y, w, h, F, C) in CARTE'), ('def webp(', "webp('pinguino', COL")): exec(PG[PG.index(a_):PG.index(b_)])
LA, AL, SS, M_ = 1024, 512, 2, 3; LC = .80; ATTACCO = (0, .185, .335) # the length of the neck; where it comes out of the breast
# ================= LA FORMA =================
def liscia(u, *q): # a smooth curve through the given points (x, y)
    a = np.array(q, float); x, y = a[:, 0], a[:, 1]; m = np.gradient(y, x); i = np.clip(np.searchsorted(x, u, side='right') - 1, 0, len(x) - 2); h = x[i + 1] - x[i]; s = np.clip((u - x[i]) / h, 0, 1); return y[i] * (1 + 2 * s) * (1 - s) ** 2 + h * m[i] * s * (1 - s) ** 2 + y[i + 1] * s * s * (3 - 2 * s) + h * m[i + 1] * s * s * (s - 1)
def corpo(X, Y, Z):
    d = ell_(X, Y, Z, (0, .060, -.05), (.200, .185, .440)); d = fus(d, ell_(X, Y, Z, (0, .105, .225), (.172, .185, .245)), .12); d = fus(d, ell_(X, Y, Z, (0, .205, .315), (.092, .105, .105)), .12); return fus(d, ell_(X, Y, Z, (0, .140, -.40), (.080, .065, .160)), .10)
def F_corpo(u, v): # v: from the tail to the breast; u: around, the seam under the belly
    a = (u - .5) * TAU; el = np.where(v < .20, (v / .20 - 1) * 1.566, np.where(v > .74, (v - .74) / .26 * 1.566, 0.)); zc = -.42 + .65 * np.clip((v - .20) / .54, 0, 1); D = np.stack([np.sin(a) * np.cos(el), np.cos(a) * np.cos(el), np.sin(el)], -1); O = np.stack([0 * u, .115 + .03 * sm(-.25, -.42, zc), zc], -1); P = traccia(corpo, O, D, .7).reshape(*u.shape, 3); return P, D
pos_ = lambda u: 8 * np.clip(u, -.5, 1.5) + .16 * np.sin(u * 23.) # which long feather is there, along the free edge
def F_vela(u, v): # the folded wing of its left side: u from the shoulder to the tail, v from the flank to the free edge; the edge is the tips of the long feathers
    sc_ = (.030 * (1 - np.abs(2 * (pos_(u) % 1) - .72) ** 1.6) - .012) * sm(.22, .42, u) * sm(1.02, .96, u) - .008; y0 = liscia(u, (0, .215), (.15, .130), (.45, .085), (.75, .130), (1, .225)); y1 = liscia(u, (0, .235), (.15, .330), (.40, .400), (.65, .405), (.85, .355), (1, .262)) + sc_; x0 = liscia(u, (0, .112), (.18, .182), (.45, .204), (.75, .158), (1, .045)); x1 = liscia(u, (0, .100), (.15, .132), (.40, .130), (.65, .108), (.85, .070), (1, .028)); g = .046 * np.sin(pi * np.clip(v, 0, 1)) * np.sin(pi * np.clip(.90 * u + .08, 0, 1)); k = np.clip(v, 0, 1)
    return np.stack([x0 + (x1 - x0) * k ** 1.25 + g, y0 + (y1 - y0) * k, .215 - .88 * u - .05 * k * u], -1), np.stack([1 + 0 * u, .25 + 0 * u, 0 * u], -1)
def penna_(A, d, lu, la, su=(0, 1, 0), cur=.05): # one long feather: from A along d, flat towards «su»
    A, d = A3(*A), vN(A3(*d)); s_ = A3(*su); w = vN(np.cross(s_, d)); s_ = np.cross(d, w)
    def F(u, v): b = v * 2 - 1; r = la * (.55 + .45 * sm(0, .35, u)) * np.sqrt(np.clip(1 - (np.maximum(u - .86, 0) / .142) ** 2, 0, 1)); return A + d * (u * lu)[..., None] + w * (b * r)[..., None] + s_ * (cur * u * u - .22 * la * b * b)[..., None], np.broadcast_to(s_, u.shape + (3,))
    return F
CODA = [penna_((.016 * i, .168 - .006 * abs(i), -.44), (.17 * i, .24 - .03 * abs(i), -1), .235 - .018 * abs(i), .036, cur=.018) for i in (-2, 2, -1, 1, 0)]
RC = np.array([(0, .098), (.06, .082), (.14, .066), (.26, .054), (.42, .046), (.60, .041), (.78, .0375), (.92, .0365), (1., .0385)])
def F_collo(u, v): a = (u - .5) * TAU; r = np.interp(v, RC[:, 0], RC[:, 1]); return np.stack([np.sin(a) * r * .96, v * LC, np.cos(a) * r * 1.04 - .004 * sm(.8, 1., v)], -1), np.stack([np.sin(a), 0 * a, np.cos(a)], -1)
def testa(X, Y, Z): y = Y - LC; d = ell_(X, y, Z, (0, .014, .014), (.0395, .0425, .055)); d = fus(d, ell_(X, y, Z, (0, .010, .060), (.0315, .033, .052)), .035); return fus(d, ell_(X, y, Z, (0, -.012, .000), (.036, .040, .036)), .03)
def F_testa(u, v): a, el = (u - .5) * TAU, (v - .5) * 3.13; D = np.stack([np.sin(a) * np.cos(el), np.cos(a) * np.cos(el), np.sin(el)], -1); P = traccia(testa, np.broadcast_to(A3(0, LC + .008, .030), D.shape), D, .12).reshape(*u.shape, 3); return P, D
BE = np.array([(.086, .010, .0265, .0265), (.100, .009, .0245, .0255), (.120, .004, .0205, .0235), (.145, -.003, .0160, .0220), (.170, -.0095, .0120, .0215), (.190, -.0145, .0090, .0190), (.201, -.0175, .0060, .0120), (.204, -.0185, .0010, .0015)]) # the beak: z, y, half height, half width
def F_becco(u, v): z, y, h, w = (np.interp(u, np.linspace(0, 1, len(BE)), BE[:, j]) for j in range(4)); b = (v - .5) * TAU; k = lambda q: np.sign(q) * np.abs(q) ** .85; return np.stack([k(np.sin(b)) * w, LC + y + k(np.cos(b)) * h, z], -1), np.stack([np.sin(b), np.cos(b), 0 * b + .1], -1)
F_nodo = uovo_ = None
def sfera_(c, r):
    def F(u, v): a, e = (u - .5) * TAU, (v - .5) * 3.13; D = np.stack([np.sin(a) * np.cos(e), np.sin(e), np.cos(a) * np.cos(e)], -1); return A3(*c) + D * A3(*r), D / A3(*r)
    return F
F_nodo = sfera_((0, LC + .0335, .0935), (.0140, .0165, .0190)); OCC = A3(.0335, LC + .0235, .0520)
# the open wing: u from the shoulder to the tip, v from the front edge to the tips of the feathers; the long feathers of the hand are fingers of their own
def F_ala(u, v):
    x = .70 * u; zf = .02 + .15 * sm(0, .62, u) - .05 * sm(.7, 1., u); zd = -.27 - .05 * np.sin(u * 2.6) - .03 * np.abs(np.sin(u * pi * 9)) ** .5 * sm(.72, 1., v); z = zf + (zd - zf) * v; y = .10 * np.sin(u * 1.9) + .045 * np.sin(np.clip(v, 0, 1) * pi) * (1 - .5 * u) - .03 * v; return np.stack([-x, y, z], -1), np.stack([0 * u, 1 + 0 * u, 0 * u], -1)
def dito(i, n=8): # one of the long feathers of the hand
    t0 = i / (n - 1); an = .16 + 1.16 * t0; return penna_((-.60 - .065 * (1 - t0), .094 - .003 * i, .105 - .235 * t0), (-math.cos(an), .10, -math.sin(an) + .14 * (1 - t0)), .52 - .17 * t0, .046 - .006 * t0, cur=.05)
def piccolo(X, Y, Z): d = ell_(X, Y, Z, (0, .050, -.005), (.074, .068, .112)); d = fus(d, ell_(X, Y, Z, (0, .075, -.095), (.034, .026, .042)), .04); return fus(d, ell_(X, Y, Z, (0, .085, .065), (.045, .050, .045)), .04)
def F_pic(u, v): a, el = (u - .5) * TAU, (v - .5) * 3.13; D = np.stack([np.sin(a) * np.cos(el), np.cos(a) * np.cos(el), np.sin(el)], -1); P = traccia(piccolo, np.broadcast_to(A3(0, .055, 0), D.shape), D, .25).reshape(*u.shape, 3); return P, D
VT = np.array([(.070, .055, .046), (.100, .072, .036), (.132, .088, .029), (.160, .098, .0285), (.178, .105, .034), (.196, .112, .0365), (.212, .116, .032), (.222, .119, .020), (.2255, .120, .001)]) # its neck and its head: height, how far forward, radius
def F_vis(u, v): a = (u - .5) * TAU; y, z, r = (np.interp(v, np.linspace(0, 1, len(VT)), VT[:, j]) for j in range(3)); gu = sm(.50, .78, v); return np.stack([np.sin(a) * r * (1 - .06 * gu), y, z + np.cos(a) * r * (1 + .18 * gu)], -1), np.stack([np.sin(a), .25 + 0 * a, np.cos(a)], -1)
def F_bec(u, v): b = (v - .5) * TAU; z = .144 + .046 * u; h = .0125 * (1 - .55 * u) * np.sqrt(np.clip(1 - (np.maximum(u - .8, 0) / .202) ** 2, 0, 1)); w = .0135 * (1 - .18 * u) * np.sqrt(np.clip(1 - (np.maximum(u - .8, 0) / .202) ** 2, 0, 1)); return np.stack([np.sin(b) * w, .190 - .010 * u + np.cos(b) * h, z], -1), np.stack([np.sin(b), np.cos(b), 0 * b + .1], -1)
# ================= I COLORI =================
NEVE, OMBRA = '#fbfaf4', '#aebccb'; BASE = lambda P: np.broadcast_to(L_(NEVE), P.shape)
def piume_(s, col, h, seme, L=2.3): t, rn, bo = penne(s, col, h, seme, L); return sm(.42, .05, bo) * .5 + .30 * sm(.45, .15, t), rn, (t - .5) * np.sqrt(np.clip(bo, 0, 1)) # how much shade there is between feather and feather; its own number; how high
def C_corpo(u, v, P, N):
    X, Y, Z = np.abs(P[..., 0]), P[..., 1], P[..., 2]; a = np.abs(u - .5) * TAU; n = fr(P.reshape(-1, 3), 9.).reshape(u.shape) - .5; m = fr((P * (1, 1, .4)).reshape(-1, 3), 60.).reshape(u.shape) - .5; o, rn, H = piume_(Z + .1, lambda r: (a / .26, None), .040, 3); pl = sm(.995, .90, v); H = H * pl; c = mx(BASE(P), OMBRA, .34 * o * pl); c = mx(c, '#fffdf6', .4 * rn); c = mx(c, '#e9dfc8', .35 * sm(.0, .5, n) * sm(.10, .02, Y)); c = mx(c, '#8fa6ae', .55 * sm(.018, -.03, Y)) # wet where it touches the water
    w = np.exp(-(np.maximum(0, .12 - np.abs(X - .05)) * 0 + np.maximum(0, .190 - Y) / .05)) * sm(.18, .05, Z) * sm(.16, .10, X); return c * (.56 + .44 * cielo(corpo, P, N))[..., None] ** A3(1., .93, .84) * (1 - .22 * w)[..., None], .0042 * H + .0010 * m * pl, .24 + .5 * sm(.03, -.02, Y)
def C_vela(u, v, P, N): # below, the rows of round feathers; above, the long ones, whose tips make the free edge
    x = u * .88; i = pos_(u + .26 * (1 - v) ** 1.15); f = i - np.floor(i); rn = hs(np.floor(i), 2.2, 5); m = fr(np.stack([x * 9, v * 1.2, 0 * u], -1).reshape(-1, 3), 9.).reshape(u.shape) - .5; lungo_ = sm(.40, .52, v + .03 * m) * sm(.16, .30, u); o, r2, H2 = piume_(-v, lambda r: (x / .052, None), .150, 4, 2.2); ol = sm(.16, .0, f) * .62 + .10 * sm(.05, .0, np.abs(f - .46)) + .18 * sm(.62, .46, v); Hl = (f - .5) * 1.0
    c = mx(BASE(P), OMBRA, .62 * (lungo_ * ol + (1 - lungo_) * o * .9)); c = mx(c, '#fffdf6', .35 * (lungo_ * rn + (1 - lungo_) * r2)); return c * (.74 + .26 * sm(.0, .30, v))[..., None] ** A3(1., .94, .86), .0060 * (lungo_ * Hl + (1 - lungo_) * H2) + .0006 * np.sin(x * 900 + 9 * m) * lungo_, .24 + 0 * u
def C_collo(u, v, P, N): a = (u - .5) * TAU; n = fr((P * (1, .35, 1)).reshape(-1, 3), 26.).reshape(u.shape) - .5; c = mx(BASE(P), OMBRA, .16 * sm(.05, .4, n) + .10 * sm(1.9, 3.0, np.abs(a))); c = mx(c, '#f4e2bb', .36 * sm(.45, 1., v + .3 * n)); return c * (.74 + .26 * sm(-.02, .16, v))[..., None] ** A3(1., .95, .88), .0016 * n, .20 + 0 * u
def C_testa(u, v, P, N):
    x, y, z = np.abs(P[..., 0]), P[..., 1] - LC, P[..., 2]; n = fr(P.reshape(-1, 3), 40.).reshape(u.shape) - .5; c = mx(BASE(P), '#f4e2bb', .38 + .2 * n); lo = np.abs(y - .0165 - .10 * (z - .052)) - .0015 - .26 * np.maximum(z - .050, 0); nero = sm(.0025, -.0015, lo) * sm(.050, .056, z); nero = np.maximum(nero, sm(.082, .087, z)); c = mx(c, '#15130f', nero * .96); d = np.linalg.norm(np.stack([x, P[..., 1], z], -1) - OCC, axis=-1); c = mx(c, '#0d0b0a', sm(.0088, .0070, d)); c = mx(c, '#ffffff', sm(.0024, .0014, np.linalg.norm(np.stack([x, P[..., 1], z], -1) - OCC - A3(0, .0030, .0022), axis=-1))); return c, .0008 * n, np.maximum(.20, .9 * sm(.010, .008, d))
def C_becco(u, v, P, N): b = np.abs((v - .5) * TAU); n = fr(P.reshape(-1, 3), 60.).reshape(u.shape) - .5; c = mx(np.broadcast_to(L_('#ee7422'), P.shape) * (1 + .22 * n)[..., None], '#f79a4a', .45 * sm(1.0, .2, b)); nero = np.maximum.reduce([sm(.10, .03, u), sm(.90, .94, u), sm(.16, .09, np.abs(b - 1.78)) * .95]); c = mx(c, '#16130f', nero); c = mx(c, '#16130f', sm(.05, .02, np.hypot((u - .34) * .9, (b - .80) * .10))); return c * (.72 + .28 * sm(2.9, 1.6, b))[..., None], .0006 * n - .0012 * np.exp(-((b - 1.78) / .10) ** 2), .62 + 0 * u
def C_nodo(u, v, P, N): return np.broadcast_to(L_('#191613'), P.shape) * 1., 0 * u, .6 + 0 * u
def C_ala(u, v, P, N):
    x = u * .70; r1 = sm(.56, .62, v); i = x / .050 - .30 * v; f = i - np.floor(i); lung = sm(.16, .0, f) * .60 + .10 * sm(.05, .0, np.abs(f - .46)); o, rn, H = piume_(-v, lambda r: (x / .050, None), .155, 4, 2.2); c = mx(BASE(P), OMBRA, .62 * (r1 * lung + (1 - r1) * o) + .22 * sm(.66, .58, v) * sm(.52, .58, v)); c = mx(c, '#fffdf6', .3 * rn); return c * (.80 + .20 * sm(.0, .25, u))[..., None] ** A3(1., .95, .88), .0055 * (r1 * (f - .5) + (1 - r1) * H), .24 + 0 * u
def C_dito(u, v, P, N): b = v * 2 - 1; m = fr(np.stack([u * 3, v * 40, 0 * u], -1).reshape(-1, 3), 3.).reshape(u.shape) - .5; c = mx(BASE(P), OMBRA, .50 * sm(.70, 1., np.abs(b)) + .34 * sm(.09, .03, np.abs(b)) + .10 * np.abs(m)); return c * (.80 + .20 * sm(.0, .3, u))[..., None] ** A3(1., .95, .88), .0016 * (1 - np.abs(b)) + .0012 * sm(.10, .03, np.abs(b)) + .0003 * np.sin((u * 30 + np.abs(b) * 6) * TAU), .24 + 0 * u
def piumino_(P, k=62.): q = P.reshape(-1, 3); return (fr(q * (1, 1, .45), k) * .5 + fr(q * (1, 1, .35) + 3, k * 2.4) * .5).reshape(P.shape[:-1]) - .5
def C_pic(u, v, P, N): n = piumino_(P); c = mx(np.broadcast_to(L_('#b9b2a8'), P.shape), '#eeeae2', np.clip(sm(.066, .020, P[..., 1]) + .45 * n, 0, 1)); c = mx(c, '#948d85', .38 * sm(.02, .40, -n) * sm(.03, .07, P[..., 1])); return c * (.60 + .40 * cielo(piccolo, P, N))[..., None], .0030 * n, .10 + 0 * u
def C_vis(u, v, P, N): n = piumino_(P); a = np.abs((u - .5) * TAU); c = mx(np.broadcast_to(L_('#bfb8ae'), P.shape), '#f2eee6', np.clip(sm(1.5, .5, a) * .8 + .45 * n, 0, 1)); c = mx(c, '#968f87', .32 * sm(.02, .40, -n)); d = np.hypot((a - 1.02) * .034, P[..., 1] - .1985); c = mx(c, '#17130f', sm(.0062, .0046, d)); c = mx(c, '#ffffff', sm(.0019, .0011, np.hypot((a - .97) * .034, P[..., 1] - .2003))); c = mx(c, '#3a3838', .9 * sm(.34, .22, a) * sm(.012, .008, np.abs(P[..., 1] - .190))); return c * (.66 + .34 * sm(.0, .25, v))[..., None], .0024 * n, np.maximum(.10, .9 * sm(.0062, .0046, d))
def C_bec(u, v, P, N): return mx(np.broadcast_to(L_('#37363b'), P.shape), '#6a6970', .5 * sm(1.3, .3, np.abs((v - .5) * TAU))) * 1., 0 * u, .5 + 0 * u
# ================= IL FOGLIO =================
CARTE = dict(corpo=(0, 0, 440, 300, F_corpo, C_corpo), vela=(440, 0, 360, 230, F_vela, C_vela), collo=(800, 0, 160, 300, F_collo, C_collo), ala=(0, 300, 340, 212, F_ala, C_ala), testa=(340, 300, 250, 190, F_testa, C_testa), becco=(590, 300, 140, 110, F_becco, C_becco), dito=(590, 414, 200, 44, dito(2), C_dito), pic=(796, 300, 228, 130, F_pic, C_pic), vis=(796, 430, 228, 82, F_vis, C_vis), nodo=(440, 236, 60, 50, F_nodo, C_nodo), bec=(505, 236, 70, 50, F_bec, C_bec))
COL, RIL = np.broadcast_to(al(esa(NEVE)), (AL, LA, 3)).astype(f4).copy(), np.broadcast_to(np.array([.5, .5, .2], f4), (AL, LA, 3)).copy()
for k, (x, y, w, h, F, C) in CARTE.items():
    gu, gv = (np.arange(w * SS) + .5) / SS, (np.arange(h * SS) + .5) / SS; u, v = np.meshgrid(np.clip((gu - M_) / (w - 2 * M_), 0, 1), np.clip(1 - (gv - M_) / (h - 2 * M_), 0, 1))
    if k in ('corpo', 'testa', 'pic'): # the shapes that are looked for: on a wide grid, then spread
        q = 4; U, V = np.meshgrid(np.linspace(0, 1, w // q + 1), np.linspace(0, 1, h // q + 1)); P, N = normale(F, U, V, 4e-3)
        def su(A): i, j = u * (w // q), v * (h // q); i0, j0 = np.clip(i.astype(int), 0, w // q - 1), np.clip(j.astype(int), 0, h // q - 1); a, b = (i - i0)[..., None], (j - j0)[..., None]; return (A[j0, i0] * (1 - a) + A[j0, i0 + 1] * a) * (1 - b) + (A[j0 + 1, i0] * (1 - a) + A[j0 + 1, i0 + 1] * a) * b
        P, N = su(P), vN(su(N))
    else: P, N = normale(F, u, v)
    c, H, g = C(u, v, P, N); lu, lv = np.linalg.norm(np.gradient(P, axis=1), axis=-1), np.linalg.norm(np.gradient(P, axis=0), axis=-1); l = np.maximum(np.minimum(np.maximum(lu, .0004), np.maximum(lv, .0004)), .0004); sl = np.tanh(np.stack([-np.gradient(H, axis=1) / l, np.gradient(H, axis=0) / l], -1) * .9); me = lambda A: A.reshape(h, SS, w, SS, 3).mean((1, 3)); COL[y:y + h, x:x + w] = me(np.clip(c, 0, 1)); RIL[y:y + h, x:x + w] = me(np.concatenate([sl * .5 + .5, np.clip(g, 0, 1)[..., None] * np.ones_like(u)[..., None]], -1)); dice(k, w, h, 'chiaro %.2f' % c.mean())
OUT = ARG[0]; webp('cigni', srgb(COL), 88); webp('cigni_n', RIL, 80)
# ================= LE FORME =================
class Pezzo:
    def __init__(s): s.P, s.N, s.U, s.I, s.T, s.n = [], [], [], [], [], 0
    def metti(s, carta, nu, nv, F=None, us=None, vs=None, due=False, t=-1., sp=False):
        x, y, w, h = CARTE[carta][:4]; F = F or CARTE[carta][4]; u, v = np.meshgrid(np.linspace(0, 1, nu + 1) if us is None else np.asarray(us, float), np.linspace(0, 1, nv + 1) if vs is None else np.asarray(vs, float)); nv, nu = u.shape[0] - 1, u.shape[1] - 1; P, N = normale(F, u, v); P, N = P.reshape(-1, 3), N.reshape(-1, 3); U = np.stack([(x + M_ + u * (w - 2 * M_)) / LA, 1 - (y + M_ + (1 - v) * (h - 2 * M_)) / AL], -1).reshape(-1, 2)
        o = (np.arange(nv)[:, None] * (nu + 1) + np.arange(nu)[None]).ravel(); I = np.concatenate([np.stack([o, o + 1, o + nu + 2], 1), np.stack([o, o + nu + 2, o + nu + 1], 1)]); G = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); I = I[np.linalg.norm(G, axis=1) > 1e-10]; G = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); g = (G * N[I].mean(1)).sum(1) < 0; I[g] = I[g][:, [0, 2, 1]]; assert np.isfinite(P).all() and np.isfinite(N).all(), carta; T = v.reshape(-1) if t == 'collo' else np.full(len(P), float(t))
        if sp: P, N, I = P * (-1, 1, 1), N * (-1, 1, 1), I[:, [0, 2, 1]] # (its other side)
        s.P.append(P); s.N.append(N); s.U.append(U); s.T.append(T); s.I.append(I + s.n); s.n += len(P)
        if due: s.P.append(P - N * .004); s.N.append(-N); s.U.append(U); s.T.append(T); s.I.append(I[:, [0, 2, 1]] + s.n); s.n += len(P) # (seen from under too)
        return s
    def fine(s): return dict(p=np.concatenate(s.P), N=np.concatenate(s.N), u=np.concatenate(s.U), i=np.concatenate(s.I), t=np.concatenate(s.T))
def adulto(l=False):
    q = Pezzo(); q.metti('corpo', *((11, 8) if l else (20, 14)))
    for sp in (False, True): q.metti('vela', *((6, 2) if l else (18, 4)), due=True, sp=sp, t=-2)
    for F in CODA[2:] if l else CODA: q.metti('dito', *((1, 1) if l else (3, 2)), F=F, due=True)
    q.metti('collo', *((5, 9) if l else (9, 18)), t='collo').metti('testa', *((6, 4) if l else (12, 8)), t=1).metti('becco', *((2, 5) if l else (7, 8)), us=(0, .6, 1) if l else None, t=1)
    if not l: q.metti('nodo', 6, 4, t=1)
    return q
def zampa(): # the black foot stretched out behind, under the tail, when it flies: a thin leg and the web
    d = vN(A3(.02, -.03, -1)); O = A3(-.050, .035, -.40); w = vN(np.cross(A3(0, 1, 0), d)); s_ = np.cross(d, w)
    def F(u, v): b = v * 2 - 1; r = np.interp(u, (0, .45, .58, .80, .96, 1.), (.016, .013, .030, .060, .062, .030)); z = .36 * u + .018 * np.abs(b) * sm(.7, 1., u); return O + d * z[..., None] + w * (b * r)[..., None] + s_ * (.012 * (1 - b * b) * (1 - .6 * u))[..., None], np.broadcast_to(s_, u.shape + (3,))
    return F
def aperta(l=False):
    q = Pezzo();
    if not l: q.metti('nodo', 5, 2, F=zampa(), due=True, t=-3)
    q.metti('ala', *((4, 2) if l else (10, 4)), due=True)
    for i in range(8): q.metti('dito', *((1, 1) if l else (4, 2)), F=dito(i), due=True)
    return q
FORME = {'cigno': adulto(), 'cigno_l': adulto(True), 'cigno_ala': aperta(), 'cigno_ala_l': aperta(True), 'cignetto': Pezzo().metti('pic', 12, 8).metti('vis', 9, 8).metti('bec', 3, 6), 'cignetto_l': Pezzo().metti('pic', 7, 4).metti('vis', 5, 5)}
Q = {k: p.fine() for k, p in FORME.items()}; np.savez(os.path.join(OUT, 'cigni.npz'), **{f'{k}.{a}': v for k, q in Q.items() for a, v in q.items()})
for k, q in Q.items(): dice(k, len(q['i']), 'triangoli', len(q['p']), 'punti; x %.2f %.2f y %.2f %.2f z %.2f %.2f' % tuple(np.stack([q['p'].min(0), q['p'].max(0)], 1).ravel()))
if 'vedi' in ARG: # a quick look, with the neck bent as in the game
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; im = bpy.data.images.load(os.path.join(OUT, 'cigni.webp')); m = bpy.data.materials.new('c'); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = im; nt.links.new(ti.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .55; tn = nt.nodes.new('ShaderNodeTexImage'); tn.image = bpy.data.images.load(os.path.join(OUT, 'cigni_n.webp')); tn.image.colorspace_settings.name = 'Non-Color'; se, co_ = nt.nodes.new('ShaderNodeSeparateColor'), nt.nodes.new('ShaderNodeCombineColor'); co_.inputs[2].default_value = .93; nm = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tn.outputs[0], se.inputs[0]); nt.links.new(se.outputs[0], co_.inputs[0]); nt.links.new(se.outputs[1], co_.inputs[1]); nt.links.new(co_.outputs[0], nm.inputs['Color']); nt.links.new(nm.outputs[0], b.inputs['Normal'])
    def piega_(q, a, b_, c, d, te): # the same bend as the swans of game/isola.js
        P, N = q['p'].copy(), q['N'].copy(); m = q['t'] >= 0; t = np.clip(q['t'], 0, 1); th = lambda s: (1 - s) ** 3 * a + 3 * (1 - s) ** 2 * s * b_ + 3 * (1 - s) * s * s * c + s ** 3 * d; cy, cz = np.zeros(len(P)), np.zeros(len(P)); k = 10
        for i in range(k): s = th(t * (i + .5) / k); cy += np.cos(s) * t * LC / k; cz += np.sin(s) * t * LC / k
        an = th(t) + (te - d) * sm(.84, 1., t); y, z = P[:, 1] - t * LC, P[:, 2]; Y, Z_ = ATTACCO[1] + cy + y * np.cos(an) - z * np.sin(an), ATTACCO[2] + cz + y * np.sin(an) + z * np.cos(an); P[m, 1], P[m, 2] = Y[m], Z_[m]; y_, z_ = N[:, 1].copy(), N[:, 2].copy(); N[m, 1], N[m, 2] = (y_ * np.cos(an) - z_ * np.sin(an))[m], (y_ * np.sin(an) + z_ * np.cos(an))[m]; return dict(q, p=P, N=N)
    def ogg(q, pos, ry, sp=False):
        P = q['p'] * ((-1, 1, 1) if sp else 1); c, s = math.cos(ry), math.sin(ry); P = np.stack([P[:, 0] * c + P[:, 2] * s, P[:, 1], -P[:, 0] * s + P[:, 2] * c], 1) + pos; I = q['i'][:, [0, 2, 1]] if sp else q['i']; me = bpy.data.meshes.new('m'); me.from_pydata(np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1).tolist(), [], I.tolist()); uv = me.uv_layers.new(name='uv'); uv.data.foreach_set('uv', q['u'][I.ravel()].ravel()); me.polygons.foreach_set('use_smooth', [True] * len(I)); me.materials.append(m); o = bpy.data.objects.new('o', me); sc.collection.objects.link(o)
    def cigno_(x, z, ry, posa, ali=False, pic=0, l=''):
        c, s = math.cos(ry), math.sin(ry); V = lambda p: A3(x + p[0] * c + p[2] * s, p[1], z - p[0] * s + p[2] * c); ogg(piega_(Q['cigno' + l], *posa), V((0, 0, 0)), ry)
        if ali: ogg(Q['cigno_ala'], V((-.13, .26, .16)), ry); ogg(Q['cigno_ala'], V((.13, .26, .16)), ry, True)
        for i in range(pic): ogg(Q['cignetto'], V((.0, .235, .09 - .17 * i)), ry + .5 * (i % 2) - .2)
    NUOTA, CUORE, DRITTO = (.55, -1.15, -.25, 1.05, .60), (.10, -1.95, 1.05, 1.75, 1.50), (.25, -.5, -.05, .45, .20); cigno_(-1.9, 0, .9, NUOTA, pic=2); cigno_(.02, 0, pi / 2, CUORE); cigno_(1.25, 0, -pi / 2, CUORE); cigno_(3.3, .2, -.5, DRITTO, ali=True); cigno_(-2.6, -3., 1.2, NUOTA, l='_l'); ogg(Q['cignetto'], A3(-1.15, 0, .75), .6); ogg(Q['cignetto'], A3(-.8, 0, .55), .9)
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0)); w = bpy.context.object; mw = bpy.data.materials.new('w'); mw.use_nodes = True; bw = next(n for n in mw.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); bw.inputs['Base Color'].default_value = (.02, .26, .28, 1); bw.inputs['Roughness'].default_value = .12; w.data.materials.append(mw)
    wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; bg = next(n for n in wo.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.45, .68, 1, 1); bg.inputs[1].default_value = .7; from mathutils import Vector
    su = bpy.data.lights.new('s', 'SUN'); su.energy = 2.6; su.angle = .03; so = bpy.data.objects.new('s', su); sc.collection.objects.link(so); so.rotation_euler = Vector((-.5, -.7, .8)).to_track_quat('Z', 'Y').to_euler(); sc.render.engine = 'CYCLES'; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = -.35
    ca = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', ca); sc.collection.objects.link(co); sc.camera = co
    for i, (p, q, fo, W, H) in enumerate((((.8, -6.6, 1.9), (.8, 0, .45), 46, 1500, 640), ((-3.3, -2.3, 1.25), (-1.8, 0, .42), 40, 760, 640), ((.63, -2.6, .85), (.63, 0, .55), 36, 760, 640), ((3.1, -3.4, 1.5), (3.3, -.2, .42), 40, 760, 640), ((-.9, 1.5, .8), (-1.9, 0, .45), 44, 760, 640))): co.location = p; co.rotation_euler = (Vector(q) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); ca.angle = math.radians(fo); sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.filepath = os.path.join(OUT, f'cigni_{i}.png'); bpy.ops.render.render(write_still=True); dice('vista', i)
