"""Pista Neve: il pinguino reale, con le sue penne una per una (schiena d'ardesia, petto bianco che diventa oro verso la gola, la macchia arancio dietro l'occhio), in due misure: «grande» e' il
portiere, coi guantoni e il berretto; «piccola» e' la folla, chi con la sciarpa, chi col berretto, chi senza niente (quelli del lago). Alto 2, guarda verso +z, y in su.
Ogni pezzo e' una griglia stesa su un suo rettangolo del foglio: la forma, il colore e il rilievo escono dalla stessa funzione, a tutte e due le misure.
blender --background --python pinguino.py -- cartella [foto] [mezzo]      scrive pinguino.json, pinguino.webp (colore), pinguino_n.webp (pendenze e lucido)"""
import bpy, sys, os, math, json, time, base64, zlib, numpy as np, OpenImageIO as oiio
QUI = os.path.dirname(os.path.abspath(__file__)); C_ = open(os.path.join(QUI, 'canne.py'), encoding='utf-8').read(); exec(C_[C_.index('ARG = sys.argv'):C_.index('def colonne_(')].replace('from mathutils', '#'))
D_ = open(os.path.join(QUI, 'draghetto.py'), encoding='utf-8').read(); vN = lambda V, a=-1: V / np.maximum(np.linalg.norm(V, axis=a, keepdims=True), 1e-9)
for a_, b_ in (('A3 = lambda', 'OC, OR, OD'), ('def verso_fuori', '# ================= I COLORI'), ('def fr(P, k)', 'def colori(')): exec(D_[D_.index(a_):D_.index(b_)])
pi = math.pi; f4 = np.float32; esa = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]); al = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); L_ = lambda h: al(esa(h)); srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055)
mx = lambda a, h, m: a + ((L_(h) if isinstance(h, str) else h) - a) * np.clip(m, 0, 1)[..., None]
hs = lambda a, b, s=0.: np.modf(np.abs(np.sin(a * 127.1 + b * 311.7 + s * 74.7) * 43758.5453))[0]
LATO = 1024; MEZZO = 'mezzo' in ARG; SS = 1 if MEZZO else 2
# ================= LA FORMA =================
EC = vN(A3(0, -.62, -.78)); EN = np.cross(A3(1, 0, 0), EC)
def busto(X, Y, Z): return np.maximum(fus(fus(fus(ell_(X, Y, Z, (0, .60, .045), (.530, .505, .490)), ell_(X, Y, Z, (0, .86, -.015), (.490, .62, .445)), .12), ell_(X, Y, Z, (0, 1.26, -.025), (.345, .40, .325)), .16), ellr(X, Y, Z, (0, .225, -.50), (A3(1, 0, 0), EC, EN), (.120, .265, .052)), .085), Y - 1.60)
def testa(X, Y, Z): return fus(fus(ell_(X, Y, Z, (0, 1.708, .010), (.264, .256, .280)), ell_(X, Y, Z, (0, 1.49, -.02), (.238, .235, .238)), .10), ell_(X, Y, Z, (0, 1.665, .20), (.13, .11, .13)), .10)
def traccia(f, O, D, r=.95): # da fuori verso dentro, finche' si tocca la pelle
    O, D = O.reshape(-1, 3), D.reshape(-1, 3); r = np.full(len(D), r)
    for _ in range(46): r = r - np.clip(f(*(O + D * r[:, None]).T), -.06, .12) * .8
    return O + D * r[:, None]
def giro(az, el): return np.stack([np.sin(az) * np.cos(el), np.sin(el), np.cos(az) * np.cos(el)], -1)
def F_busto(u, v): # sotto si guarda dal centro della pancia, sopra dall'asse
    az = (u - .5) * TAU; k = .40; el = np.where(v < k, (v / k - 1) * 1.566, 0.); y = np.where(v < k, .62, .62 + (v - k) / (1 - k) * .965); O = np.stack([0 * y, y, 0 * y], -1); P = traccia(busto, O, giro(az, el)).reshape(*u.shape, 3); return P, P - A3(0, .75, 0)
def F_testa(u, v): az = (u - .5) * TAU; el = -1.05 + v * (1.05 + pi / 2); D = giro(az, el); P = traccia(testa, np.broadcast_to(A3(0, 1.60, -.005), D.shape), D, .6).reshape(*u.shape, 3); return P, D
BE = np.array([(.16, 1.690, .100), (.27, 1.684, .088), (.36, 1.678, .070), (.45, 1.668, .052), (.54, 1.650, .036), (.61, 1.627, .022), (.66, 1.604, .010), (.668, 1.600, .002)]) # il becco: z, y, raggio
def F_becco(u, v): z, y, r = (np.interp(u, np.linspace(0, 1, len(BE)), BE[:, j]) for j in range(3)); b = (v - .5) * TAU; sotto = np.cos(b) < 0; r = r * (1 - .10 * np.exp(-((np.abs(b) - 1.75) / .16) ** 2)); O = np.stack([np.sin(b) * .80, np.cos(b) * np.where(sotto, .86, .96), 0 * b], -1); return np.stack([0 * z, y, z], -1) + O * r[..., None], O + A3(0, 0, .15)
OCC, OCR, OCD = A3(.193, 1.758, .150), .050, vN(A3(.78, .06, .62)); OA_ = vN(np.cross((0, 1, 0), OCD)); OB_ = np.cross(OCD, OA_)
def F_occhio(u, v): b, th = u * TAU, (1 - v) * 1.45; D = (np.sin(th) * np.cos(b))[..., None] * OA_ + (np.sin(th) * np.sin(b))[..., None] * OB_ + np.cos(th)[..., None] * OCD; return OCC + D * OCR, D
AS, AD, AL = A3(.425, 1.205, -.03), vN(A3(.235, -.82, -.06)), .86; AW = vN(A3(0, 0, 1) - AD * AD[2]); AN = np.cross(AD, AW); AN = AN * np.sign(AN[0]) # l'ala: dove comincia, verso dove, di traverso, in fuori
def ala_(t, v, lato): ro = np.sqrt(np.clip(1 - (np.maximum(t - .78, 0) / .222) ** 2, 0, 1)) * np.sqrt(np.clip(1 - (np.maximum(.10 - t, 0) / .16) ** 2, 0, 1)); h, th = .152 * (1 - .40 * t ** 2) * ro, .034 * (1 - .35 * t) * ro; c = np.sin(v * pi / 2); return AS + AD * (t * AL)[..., None] + AW * (c * h - .05 * t * t)[..., None] + AN * (lato * th * np.cos(v * pi / 2) + .045 * np.sin(pi * t))[..., None]
def F_alaf(u, v): return ala_(u, v * 2 - 1, 1.), np.broadcast_to(AN, u.shape + (3,)) + AW * (v * 2 - 1)[..., None] * .6
def F_alad(u, v): return ala_(u, v * 2 - 1, -1.), np.broadcast_to(-AN, u.shape + (3,)) + AW * (v * 2 - 1)[..., None] * .6
def tubo_(A, B, ra, rb, piatto=1., su=(0, 1, 0), punta=True, pancia=0.): # un dito, un artiglio: u lungo, v intorno
    A, B = A3(*A), A3(*B); T = vN(B - A); S_ = vN(A3(*su) - T * (A3(*su) @ T)); W_ = np.cross(T, S_); l = np.linalg.norm(B - A)
    def F(u, v): b = (v - .5) * TAU; t = np.clip(u, 0, 1); r = (ra + (rb - ra) * t) * (1 + pancia * np.sin(pi * t)); q = 1 - .0 * t; e = rb / l * 1.0; r = r * np.sqrt(np.clip(1 - (np.maximum(t - (1 - e), 0) / e) ** 2, 0, 1)) * (np.sqrt(np.clip(1 - (np.maximum(.12 - t, 0) / .125) ** 2, 0, 1)) if punta else 1.); O = np.cos(b)[..., None] * S_ * piatto + np.sin(b)[..., None] * W_; return A + T * (t * l)[..., None] + O * r[..., None], O + T * (t[..., None] > .97) * 2 - T * ((t[..., None] < .02) & punta) * 2
    return F
def uovo(c, E, r): # u intorno, v dal basso in alto lungo E[1]
    c = A3(*c); E = [A3(*e) for e in E]
    def F(u, v): a, e = (u - .5) * TAU, (v - .5) * pi; q = (np.sin(a) * np.cos(e), np.sin(e), np.cos(a) * np.cos(e)); return c + sum((q[j] * r[j])[..., None] * E[j] for j in range(3)), sum((q[j] / r[j])[..., None] * E[j] for j in range(3))
    return F
# i guantoni: il palmo guarda avanti (chi alza le ali li apre verso chi tira)
GW = AW; GX = AN; GC = AS + AD * .66 + AN * .035; gp = lambda d, x, w=0.: GC + AD * d + GX * x + GW * w
DITA = [(gp(.08, -.118, .0), gp(.255, -.196, .02), .058, .052), (gp(.11, -.043, .0), gp(.345, -.070, .02), .060, .054), (gp(.11, .040, .0), gp(.335, .058, .02), .060, .053), (gp(.07, .115, .0), gp(.255, .186, .02), .056, .049)]; POLL = (gp(-.05, .11, .01), gp(.075, .275, .045), .066, .055)
F_palmo = uovo(gp(.005, .0), (GX, -AD, GW), (.172, .175, .092)); 
def F_polso(u, v): b = (v - .5) * TAU; t = u; q = np.interp(t, (0, .06, .14, .5, .86, .94, 1), (.80, 1.0, 1.05, 1.0, 1.10, 1.06, .85)); O = np.cos(b)[..., None] * GW * .098 + np.sin(b)[..., None] * GX * .128; return gp(-.14, 0) - AD * (t * .16)[..., None] + O * q[..., None], O
# il berretto: un profilo girato, un po' di traverso; il pompon
BP = np.array([(.93, .030), (1.03, .000), (1.095, .018), (1.115, .050), (1.095, .085), (1.03, .103), (1.000, .108), (.995, .150), (.955, .205), (.850, .258), (.660, .302), (.400, .330), (.160, .342), (0, .345)]); BL = np.r_[0, np.cumsum(np.hypot(*(np.diff(BP, axis=0) * (.28, 1)).T))]; BL /= BL[-1]; BX, BY = vN(A3(1, .09, 0)), vN(A3(-.09, 1, -.27)); BZ = np.cross(BX, BY); BC = A3(0, 1.806, -.030)
def F_berr(u, v): a = (u - .5) * TAU; r, y = (np.interp(np.clip(v, 0, 1), BL, BP[:, j]) for j in (0, 1)); co = np.sin(a) * .276, np.cos(a) * .290; r = r * (1 + .012 * np.sin(5 * a + y * 20) * sm(.11, .2, y)); return BC + (r * co[0])[..., None] * BX + y[..., None] * BY + (r * co[1])[..., None] * BZ, (np.sin(a) * np.sign(.5 + r))[..., None] * BX + (sm(.10, .34, y) * 1.6)[..., None] * BY + np.cos(a)[..., None] * BZ
PC = BC + BY * .405 + BX * .012; 
def F_pon(u, v): P, O = uovo(PC, (BX, BY, BZ), (.100, .092, .100))(u, v); d = vN(P - PC); q = (fr((d * 3.1 + 7).reshape(-1, 3), 2.6).reshape(u.shape) - .5) * .30; return PC + (P - PC) * (1 + q)[..., None], O
# la sciarpa: un giro intorno al collo e due capi sul petto
def F_anello(u, v): f, b = (u - .5) * TAU, (v - .5) * TAU; k = lambda q: np.sign(q) * np.abs(q) ** .9; C = np.stack([(.316 + .006 * np.sin(5 * f)) * np.sin(f), 1.420 - .066 * np.cos(f) + .014 * np.sin(2 * f + 1), -.016 + .304 * np.cos(f)], -1); R = np.stack([np.sin(f), .12 + 0 * f, np.cos(f)], -1); q = 1 + .12 * np.sin(3 * f + .8) + .06 * np.sin(7 * f); O = R * (k(np.cos(b)) * .064 * q)[..., None] + A3(0, 1, 0) * (k(np.sin(b)) * .080 * (1 + .12 * np.sin(4 * f + 2)))[..., None]; return C + O, O
def capo(f0, f1, y0, y1, w0, w1, fuori=.030):
    t = np.linspace(0, 1, 40); f, y = f0 + (f1 - f0) * t, y0 + (y1 - y0) * t; P = traccia(busto, np.stack([0 * y, y, 0 * y], -1), giro(f, 0 * f)); N = verso_fuori(busto, P); P = P + N * (fuori + .020 * np.sin(t * 7) * t + .035 * np.exp(-(t / .08) ** 2))[:, None]; T = vN(np.gradient(P, axis=0)); W_ = vN(np.cross(N, T)); N = np.cross(T, W_); N = N * np.sign((N * giro(f, 0 * f)).sum(1, keepdims=True)); g = lambda Q, u: np.stack([np.interp(u, t, Q[:, j]) for j in range(3)], -1)
    def F(u, v): b = (v - .5) * TAU; k = lambda q: np.sign(q) * np.abs(q) ** .55; u = np.clip(u, 0, 1); c = (w0 + (w1 - w0) * u) * k(np.sin(b)); O = g(N, u) * (k(np.cos(b)) * .017)[..., None]; return g(P, u) + g(W_, u) * c[..., None] + O, O * 9 + g(W_, u) * (c * .3)[..., None]
    F.fine = (P[-1], T[-1], W_[-1], N[-1], w1); return F
CAPI = [capo(.36, .47, 1.36, .84, .070, .076, .034), capo(.74, 1.02, 1.37, .98, .066, .072, .030)]
PZ = A3(.20, 0, 0); TOE = [((.20 + .045 * j, .058, .05), (.20 + .125 * j, .040, .335 - .030 * abs(j)), .056, .037) for j in (-1, 0, 1)]
F_tallone = uovo((.20, .085, -.01), ((1, 0, 0), (0, 1, 0), (0, 0, 1)), (.112, .085, .140))
def F_tela(u, v): a = (u - .5) * .86; r = .04 + .255 * v * (1 - .22 * np.cos(a * 4 / .43 * pi / 2) ** 2); return np.stack([.20 + np.sin(a) * r, .050 - .020 * v, .04 + np.cos(a) * r], -1), np.broadcast_to(A3(0, 1, 0), u.shape + (3,))
# ================= LE PENNE: come le tegole, la punta di quella sopra copre la radice di quella sotto =================
def penne(s, col, h, seme, L=2.35): # s: cresce verso la radice; col(r): quale colonna, per la riga r -> (colonna, quante)
    r0 = np.floor(s / h); t_, rn, bo = np.full(s.shape, .2), np.full(s.shape, .5), np.zeros(s.shape); fatto = np.zeros(s.shape, bool)
    for j in (2, 1, 0):
        r = r0 + j; c, n = col(r); c = c + .5 * (r % 2) + .3 * hs(r, 3.3, seme); i = np.round(c); iw = np.mod(i, n) if n is not None else i; q = hs(r, iw, seme); t = ((r + 1) + .45 * (q - .5) - s / h) / L; da = np.abs(c - i + .10 * (hs(iw, r, seme + 2) - .5)); w = .53 * np.sqrt(np.clip(1 - (np.maximum(t - .35, 0) / .65) ** 2, 0, 1)); m = ~fatto & (t > 0) & (t < 1) & (da < w); t_[m], rn[m], bo[m] = t[m], hs(r, iw, seme + 5)[m], np.minimum((w - da) / .2, (1 - t) * 3)[m]; fatto |= m
    return t_, rn, np.clip(bo, 0, 1)
PROF = {}
def righe(f, O, y0, y1): # quanto e' largo il giro a ogni altezza
    y = np.linspace(y0, y1, 60); P = traccia(f, np.stack([0 * y, y, 0 * y], -1), giro(0 * y + 1.57, 0 * y)); return y, np.maximum(P[:, 0], .02)
MACC = np.array([(.222, 1.715, -.075), (.246, 1.655, -.075), (.252, 1.590, -.045), (.242, 1.520, .020), (.205, 1.455, .110), (.13, 1.395, .215)]); MACR = np.array([.030, .056, .060, .050, .050, .075])
def macchia(P):
    Q = np.abs(P * (1, 0, 0)) + P * (0, 1, 1); d = np.full(P.shape[:-1], 9.)
    for a, b, ra, rb in zip(MACC[:-1], MACC[1:], MACR[:-1], MACR[1:]): e = b - a; t = np.clip(((Q - a) @ e) / (e @ e), 0, 1); d = np.minimum(d, np.linalg.norm(Q - a - t[..., None] * e, axis=-1) - ra - (rb - ra) * t)
    return d
def livrea(P, h, seme, prof): # busto e testa insieme: dove si toccano il colore e' lo stesso
    X, Y, Z = P[..., 0], P[..., 1], P[..., 2]; az = np.arctan2(X, Z); a = np.abs(az); n1, n2 = fr((P * 1.).reshape(-1, 3), 7.).reshape(Y.shape) - .5, fr(P.reshape(-1, 3) + 4, 23.).reshape(Y.shape) - .5; y_, R_ = prof
    def col(r): n = np.maximum(np.round(TAU * np.interp((r + 1) * h, y_, R_) / (h * 1.12)), 3); return az / TAU * n, n
    t, rn, bo = penne(Y, col, h, seme); m = Y + .020 * n2
    largo = 1.20 - .34 * sm(1.00, 1.46, Y) - .26 * sm(.42, .14, Y) + .05 * np.sin(Y * 9) + .05 * n1; fo = (1.40 + .10 * sm(.25, .75, a)); q = sm(.05, -.05, a - largo + .05 * (rn - .5)) * sm(fo + .055, fo - .02, m); q = np.maximum(q, sm(.012, -.012, macchia(P) + .018 * n2) * sm(.05, .11, np.abs(X)))
    die = mx(mx(np.broadcast_to(L_('#232b38'), P.shape), '#4d5d73', .30 + .55 * rn), '#a3b4c8', .62 * sm(.66, .98, t) * (.5 + .5 * rn)); ner = mx(np.broadcast_to(L_('#121318'), P.shape), '#3a3f4b', .55 * sm(.60, .98, t) * (.4 + .6 * rn)); die = mx(die, ner, np.maximum(sm(1.38, 1.54, Y), sm(.30, .03, a - largo) * sm(.25, .7, Y))) # la testa e il bordo sono neri
    bia = np.broadcast_to(L_('#f4f3ee'), P.shape) * (.90 + .10 * rn)[..., None]; bia = mx(bia, '#9fb0c4', .30 * (1 - bo) + .16 * sm(.55, .30, t)); bia = mx(bia, '#fff0c4', sm(.92, 1.16, Y) * .8); bia = mx(bia, '#ffc746', sm(1.10, 1.36, Y) * (.75 + .25 * rn)); bia = mx(bia, '#f58a12', sm(1.30, 1.50, Y) * (.8 + .2 * rn)); bia = mx(bia, '#8d8f92', .45 * sm(.34, .12, Y))
    c = mx(die, bia, q); H = .0056 * (t - .5) * np.sqrt(np.clip(bo, 0, 1)) * (h / .034) + .0012 * n2; return c, H, .20 + .12 * (1 - q) * sm(.5, .95, t)
def cielo(f, P, N): # quanto cielo vede un punto: si chiede alla forma quanto e' lontana, un po' piu' in la'
    O, M = P.reshape(-1, 3), N.reshape(-1, 3); a = 0.
    for d, w in ((.05, .30), (.12, .34), (.26, .36)): a = a + w * np.clip(f(*(O + M * d).T) / d, 0, 1)
    return a.reshape(P.shape[:-1])
piede = lambda X, Y, Z: np.minimum(cap_(np.abs(X), Y, Z, (.20, .05, .0), (.20, .05, .28), .09, .09), Y + .0); tutto = lambda X, Y, Z: np.minimum(np.minimum(busto(X, Y, Z), testa(X, Y, Z)), piede(X, Y, Z))
def C_busto(u, v, P, N): c, H, g = livrea(P, .034, 1, PROF['b']); return c * (.34 + .66 * cielo(tutto, P, N))[..., None], H, g
def C_testa(u, v, P, N):
    c, H, g = livrea(P, .024, 5, PROF['t']); d = np.linalg.norm(np.abs(P * (1, 0, 0)) + P * (0, 1, 1) - OCC, axis=-1); c = mx(c, '#2b2622', .8 * sm(.088, .062, d)); H = H + .006 * np.exp(-((d - .068) / .010) ** 2); return c * (.45 + .55 * cielo(lambda *q: np.minimum(busto(*q), testa(*q)), P, N))[..., None], H, g
def C_becco(u, v, P, N): b = (v - .5) * TAU; n = fr((P * (1, 1, .3)).reshape(-1, 3), 40.).reshape(u.shape) - .5; c = np.broadcast_to(L_('#1d1b20'), P.shape) * (1 + .5 * n)[..., None]; q = sm(1.90, 2.06, np.abs(b)) * sm(.14, .24, u) * sm(.90, .74, u); c = mx(c, '#f0732a', q * (.85 + .15 * n)); c = mx(c, '#ff9a5c', q * .5 * sm(2.9, 2.3, np.abs(b))); H = -.006 * np.exp(-((np.abs(b) - 1.80) / .09) ** 2) + .0010 * n; return c * (.55 + .45 * sm(.02, .22, u))[..., None], H, np.full(u.shape, .62)
def C_occhio(u, v, P, N):
    g = np.degrees((1 - v) * 1.45); b = u * TAU; r = .5 + .5 * np.sin(b * 17 + 2 * np.sin(b * 3)); c = np.broadcast_to(L_('#15110f'), P.shape); c = mx(c, '#4a2a16', sm(64, 57, g)); c = mx(c, '#8a5426', sm(57, 50, g) * (.45 + .55 * r)); c = mx(c, '#050404', sm(47, 43, g)); D = vN(P - OCC); k = vN(OCD + A3(-.10, .42, .18)); c = mx(c, '#ffffff', sm(.968, .980, D @ k)); return mx(c, '#8fa6c4', .35 * sm(.985, .96, D @ vN(OCD + A3(.05, -.45, .1))) * 0), 0 * u, np.full(u.shape, 1.)
def c_ala(u, v, P, fuori):
    x = (v * 2 - 1) * .15; h = .020; t, rn, bo = penne(-u * AL, lambda r: (x / (h * 1.15), None), h, 9 if fuori else 11, 2.2); n = fr(P.reshape(-1, 3), 24.).reshape(u.shape) - .5
    if fuori: c = mx(mx(np.broadcast_to(L_('#202834'), P.shape), '#45546a', .3 + .5 * rn), '#8fa2b8', .55 * sm(.62, .98, t) * (.5 + .5 * rn)); c = mx(c, '#0f1116', sm(.80, .97, v + .04 * n)); c = mx(c, '#eef1f2', sm(.075, .035, v + .03 * n) * sm(.05, .2, u))
    else: c = mx(np.broadcast_to(L_('#eceae4'), P.shape) * (.88 + .12 * rn)[..., None], '#93a2b4', .35 * (1 - bo)); c = mx(c, '#1a1c22', np.maximum(sm(.84, .95, u + .05 * n), sm(.90, .98, v + .04 * n))); c = mx(c, '#d8a9a0', .25 * sm(.5, .2, np.abs(v - .5)) * sm(.9, .5, u))
    return c * (.62 + .38 * sm(.0, .22, u))[..., None], .0030 * (t - .5) * np.sqrt(bo), .22 + 0 * u
C_alaf = lambda u, v, P, N: c_ala(u, v, P, True); C_alad = lambda u, v, P, N: c_ala(u, v, P, False)
def gomma(P, u, v, davanti, passo=.0165): # il palmo di gomma, a righine; dietro la stoffa trapuntata
    n = fr(P.reshape(-1, 3), 30.).reshape(u.shape) - .5; r = np.sin((P @ AD) / passo * TAU); c = mx(np.broadcast_to(L_('#c9311f'), P.shape) * (1 + .25 * n)[..., None], '#fff3dc', davanti); return c, r, n
def C_dito(u, v, P, N): da = sm(-.05, .25, N @ GW); c, r, n = gomma(P, u, v, da); g = np.exp(-((u - .40) / .018) ** 2) + np.exp(-((u - .70) / .018) ** 2); c = mx(c, '#b98d63', .55 * g * da); c = mx(c, '#fff3dc', (1 - da) * (np.exp(-((u - .22) / .03) ** 2) > .5) * .9); return c * (.55 + .45 * sm(.0, .30, u))[..., None], .0016 * r * da - .010 * g * da + .002 * n, .22 + 0 * u
def C_palmo(u, v, P, N): da = sm(-.05, .25, N @ GW); c, r, n = gomma(P, u, v, da); x, d = (P - GC) @ GX, (P - GC) @ AD; k = np.hypot(x, d - .01); an = np.exp(-((k - .085) / .012) ** 2); c = mx(c, '#1f5fb8', da * sm(.084, .078, k)); c = mx(c, '#c9311f', da * (an > .5)); b = (1 - da) * (np.abs(np.abs(x) - .05) < .012); c = mx(c, '#fff3dc', b * .9); return c * (.72 + .28 * sm(.17, .05, np.abs(d)))[..., None], .0016 * r * da + .004 * sm(.084, .075, k) * da + .002 * n, .22 + 0 * u
def C_polso(u, v, P, N): n = fr(P.reshape(-1, 3), 30.).reshape(u.shape) - .5; c = np.broadcast_to(L_('#1b2c52'), P.shape) * (1 + .4 * n)[..., None]; c = mx(c, '#fff3dc', sm(.03, .0, np.abs(u - .50) - .17)); c = mx(c, '#c9311f', sm(.03, .0, np.abs(u - .50) - .045)); return c, .006 * sm(.03, .0, np.abs(u - .5) - .17) + .0012 * np.sin(v * TAU * 40), .15 + 0 * u
# la lana: R quanto e' chiara, G dove la riga e' color panna, B come R. Maglia dritta: file di V
def maglia_(a, b, pa, pb): i = np.floor(b / pb); x = (b / pb - i) * 2 - 1; y = a / pa + .50 * np.abs(x); f = y - np.floor(y); o = (1 - np.abs(x) ** 2.2) * (.35 + .65 * np.sin(f * pi) ** .7); q = hs(np.floor(y), i, 3); return o * (1 - .45 * np.exp(-(x / .12) ** 2)), q
def lana(t, riga, q, P): n = fr(P.reshape(-1, 3), 15.).reshape(t.shape) - .5; T = np.clip(.50 + .46 * t + .10 * (q - .5) + .10 * n, .08, 1.); return np.stack([T, riga * 1., T], -1)
def C_berr(u, v, P, N): l = v * .50; ri = v < BL[6]; o1, q1 = maglia_(l, u * 1.86, .021, .0233); o2 = np.abs(np.sin(u * TAU * 46 / 2)) ** .8; t = np.where(ri, o2, o1); y = np.interp(v, BL, BP[:, 1]); riga = np.where(ri, 1., (np.abs(y - .185) < .020) | (np.abs(y - .262) < .012)); return lana(t, riga, np.where(ri, .5, q1), P) * np.array([1, 1, 1.]) ** 1, .0075 * t, 0 * u
def C_pon(u, v, P, N): d = vN(P - PC); n = fr((d * 5).reshape(-1, 3), 9.).reshape(u.shape); m = fr((d * 5 + 2).reshape(-1, 3), 22.).reshape(u.shape); t = np.clip(.15 + .6 * n + .5 * (m - .3), 0, 1); return lana(t, 1. + 0 * u, .5, P), .016 * t, 0 * u
def C_anello(u, v, P, N): o, q = maglia_(u * 2.10, v * .46, .021, .0230); r = (np.mod(u * 2.10 + .05, .30) < .085) * 1.; b = (v - .5) * TAU; c = lana(o, r, q, P); return c * np.stack([(.55 + .45 * sm(2.6, 1.2, np.abs(b)))] * 3, -1) ** np.array([1, 0, 1]), .0070 * o, 0 * u
def C_nastro(u, v, P, N): o, q = maglia_(u * .52, (v - .25) * .34, .021, .0230); r = (np.mod(u * .52 + .02, .15) < .045) * 1.; c = lana(o, r, q, P); return c * np.stack([(.60 + .40 * sm(.0, .12, u))] * 3, -1) ** np.array([1, 0, 1]), .0070 * o, 0 * u
def C_ditone(u, v, P, N): b = np.abs((v - .5) * TAU); n = fr(P.reshape(-1, 3), 30.).reshape(u.shape) - .5; an = np.abs(np.sin(u * pi * 9 + .6 * np.sin(v * 30))); c = mx(np.broadcast_to(L_('#35323a'), P.shape) * (1 + .5 * n)[..., None], '#77717c', .5 * an * sm(1.9, .4, b)); c = mx(c, '#0d0c0f', sm(.86, .90, u)); return c * (.6 + .4 * sm(2.4, 1.2, b))[..., None], .0032 * an * sm(.88, .8, u), .30 + .3 * sm(.86, .9, u)
def C_tallone(u, v, P, N): n = fr(P.reshape(-1, 3), 26.).reshape(u.shape); return np.broadcast_to(L_('#3a363e'), P.shape) * (.55 + .7 * n)[..., None], .004 * n, .25 + 0 * u
def C_tela(u, v, P, N): n = fr(P.reshape(-1, 3), 34.).reshape(u.shape); return np.broadcast_to(L_('#3c3840'), P.shape) * (.6 + .6 * n)[..., None], .003 * n, .3 + 0 * u
# ================= IL FOGLIO =================
CARTE = dict(busto=(0, 0, 1024, 470, F_busto, C_busto), testa=(0, 470, 560, 240, F_testa, C_testa), becco=(560, 470, 170, 128, F_becco, C_becco), occhio=(730, 470, 96, 64, F_occhio, C_occhio), pon=(826, 470, 192, 96, F_pon, C_pon), berr=(560, 598, 464, 112, F_berr, C_berr), alaf=(0, 710, 300, 112, F_alaf, C_alaf), alad=(300, 710, 300, 112, F_alad, C_alad), palmo=(600, 710, 200, 130, F_palmo, C_palmo), dito=(800, 710, 110, 130, tubo_(*DITA[1], 1., tuple(GW), True, .10), C_dito), polso=(910, 710, 70, 170, F_polso, C_polso), anello=(0, 822, 600, 90, F_anello, C_anello), nastro=(0, 912, 180, 110, CAPI[0], C_nastro), ditone=(180, 912, 120, 90, tubo_(*TOE[1], .80, (0, 1, 0)), C_ditone), tallone=(300, 912, 90, 70, F_tallone, C_tallone), tela=(390, 912, 90, 60, F_tela, C_tela))
PROF['b'] = righe(busto, None, .16, 1.58); y_ = np.linspace(1.30, 1.95, 40); PROF['t'] = (y_, np.maximum(.262 * np.sqrt(np.clip(1 - ((y_ - 1.69) / .262) ** 2, 0, 1)), np.where(y_ < 1.62, .25, .03)))
COL, RIL = np.ones((LATO, LATO, 3), f4) * .3, np.ones((LATO, LATO, 3), f4) * .5; M_ = 3
def normale(F, u, v, e=2e-3): P, O = F(u, v); a = F(np.minimum(u + e, 1.02), v)[0] - F(np.maximum(u - e, -.02), v)[0]; b = F(u, np.clip(v + e, 0, 1))[0] - F(u, np.clip(v - e, 0, 1))[0]; N = np.cross(a, b); l = np.linalg.norm(N, axis=-1, keepdims=True); N = np.where(l < 1e-10, O, N / np.maximum(l, 1e-12)); N = vN(N) * np.sign((N * O).sum(-1, keepdims=True) + 1e-12); return P, vN(N)
for k, (x, y, w, h, F, C) in CARTE.items():
    gu, gv = (np.arange(w * SS) + .5) / SS, (np.arange(h * SS) + .5) / SS; u, v = np.meshgrid((gu - M_) / (w - 2 * M_), 1 - (gv - M_) / (h - 2 * M_)); vc = np.clip(v, 0, 1)
    if k in ('busto', 'testa'): # le forme cercate: si trovano su una griglia larga e si stendono
        q = 3; U, V = np.meshgrid(np.linspace(u[0, 0], u[0, -1], w // q + 1), np.linspace(0, 1, h // q + 1)); P, N = normale(F, U, V, 4e-3)
        def su(A): i, j = (u - U[0, 0]) / (U[0, -1] - U[0, 0]) * (w // q), vc * (h // q); i0, j0 = np.clip(i.astype(int), 0, w // q - 1), np.clip(j.astype(int), 0, h // q - 1); a, b = (i - i0)[..., None], (j - j0)[..., None]; return (A[j0, i0] * (1 - a) + A[j0, i0 + 1] * a) * (1 - b) + (A[j0 + 1, i0] * (1 - a) + A[j0 + 1, i0 + 1] * a) * b
        P, N = su(P), vN(su(N))
    else: P, N = normale(F, np.clip(u, 0, 1) if k not in ('anello', 'berr', 'pon', 'occhio', 'palmo', 'tallone') else u, vc if k not in ('becco', 'dito', 'polso', 'anello', 'nastro', 'ditone') else v)
    c, H, g = C(np.clip(u, 0, 1), vc, P, N); lu, lv = np.linalg.norm(np.gradient(P, axis=1), axis=-1), np.linalg.norm(np.gradient(P, axis=0), axis=-1); l = np.maximum(np.minimum(np.maximum(lu, .0006), np.maximum(lv, .0006)), .0008 / SS); sl = np.stack([-np.gradient(H, axis=1) / l, np.gradient(H, axis=0) / l], -1); sl = np.tanh(sl * .8); R = np.concatenate([sl * .5 + .5, np.clip(g, 0, 1)[..., None]], -1)
    if C in (C_berr, C_pon, C_anello, C_nastro): c = al(np.clip(c, 0, 1)) # la lana non e' un colore: resta com'e'
    me = lambda A: A.reshape(h, SS, w, SS, 3).mean((1, 3)); COL[y:y + h, x:x + w], RIL[y:y + h, x:x + w] = srgb(np.clip(me(c), 0, 1)), me(R); dice(k, w, h, np.quantile(np.abs(sl), (.5, .95)).round(2))
def webp(nome, A, q): A = np.ascontiguousarray(np.clip(A, 0, 1), f4); s = oiio.ImageSpec(A.shape[1], A.shape[0], 3, 'uint8'); s.attribute('Compression', f'webp:{q}'); b = oiio.ImageBuf(s); b.set_pixels(oiio.ROI(), A); assert b.write(os.path.join(OUT, nome + '.webp')), b.geterror(); dice(nome, os.path.getsize(os.path.join(OUT, nome + '.webp')) // 1024, 'KB')
webp('pinguino', COL, 86); webp('pinguino_n', RIL.reshape(512, 2, 512, 2, 3).mean((1, 3)) if 'ril512' in ARG else RIL, 76)
# ================= LE DUE MISURE =================
PERNI = [(0, 0, 0), (0, 1.44, -.02), (.44, 1.17, -.03), (-.44, 1.17, -.03), (.20, .16, -.02), (-.20, .16, -.02)] # busto, testa, ala sinistra, ala destra, zampa sinistra, zampa destra
class Pinguino:
    def __init__(s): s.P, s.N, s.U, s.K, s.I, s.n = [], [], [], [], [], 0
    def pezzo(s, carta, nu, nv, perno, tipo=0, F=None, specchio=False, us=None, vs=None):
        x, y, w, h = CARTE[carta][:4]; F = F or CARTE[carta][4]; u, v = np.meshgrid(np.linspace(0, 1, nu + 1) if us is None else np.asarray(us, float), np.linspace(0, 1, nv + 1) if vs is None else np.asarray(vs, float)); nv, nu = u.shape[0] - 1, u.shape[1] - 1; P, N = normale(F, u, v); P, N = P.reshape(-1, 3), N.reshape(-1, 3); U = np.stack([(x + M_ + u * (w - 2 * M_)) / LATO, 1 - (y + M_ + (1 - v) * (h - 2 * M_)) / LATO], -1).reshape(-1, 2); o = (np.arange(nv)[:, None] * (nu + 1) + np.arange(nu)[None]).ravel(); I = np.concatenate([np.stack([o, o + 1, o + nu + 2], 1), np.stack([o, o + nu + 2, o + nu + 1], 1)]); G = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); I = I[np.linalg.norm(G, axis=1) > 1e-9]; G = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); g = (G * N[I].mean(1)).sum(1) < 0; I[g] = I[g][:, [0, 2, 1]]
        if specchio: P, N, I = P * (-1, 1, 1), N * (-1, 1, 1), I[:, [0, 2, 1]]
        s.P.append(P); s.N.append(N); s.U.append(U); s.K.append(np.tile((perno, tipo), (len(P), 1))); s.I.append(I + s.n); s.n += len(P)
    def frangia(s, F, n, perno, tipo): # i fili in fondo alla sciarpa, visti dai due lati
        P0, T, W_, N_, w = F.fine; x, y, a, h = CARTE['nastro'][:4]
        for i in range(n):
            c = P0 + W_ * (w * (-.86 + 1.72 * (i + .5) / n)) - T * .006; b = w * .62 / n; l = .070 + .018 * math.sin(i * 2.7); q = np.stack([c - W_ * b, c + W_ * b, c + W_ * b * .7 + T * l + N_ * .008, c - W_ * b * .7 + T * l + N_ * .008]); U = np.array([(x + 20 + 14 * p, y + 40 + 10 * r) for p, r in ((0, 0), (0, 1), (1, 1), (1, 0))], float); U = np.stack([U[:, 0] / LATO, 1 - U[:, 1] / LATO], 1)
            for e in (1, -1): s.P.append(q); s.N.append(np.tile(N_ * e, (4, 1))); s.U.append(U); s.K.append(np.tile((perno, tipo), (4, 1))); t = np.array([(0, 1, 2), (0, 2, 3)]); G = np.cross(q[1] - q[0], q[2] - q[0]) @ N_ * e; s.I.append((t if G > 0 else t[:, [0, 2, 1]]) + s.n); s.n += 4
    def chiudi(s, passo=.0005):
        P, N, U, K, I = (np.concatenate(q) for q in (s.P, s.N, s.U, s.K, s.I)); o, J = ordina(I, len(P)); P, N, U, K = P[o], N[o], U[o], K[o]; lo = P.min(0); s.fin = (P, N, U, K, J.reshape(-1, 3)); return dict(n=len(P), t=len(J), lo=[round(float(q), 4) for q in lo], s=passo, p=colonne(np.round((P - lo) / passo), 16), N=colonne(np.round(N * 127), 8), u=colonne(np.round(U * 8192), 16), m=colonne(K, 8), i=indici(J))
VB = lambda n, m: np.r_[np.linspace(.0, .40, n)[:-1], .40 + .60 * np.linspace(0, 1, m) ** 1.0]; G, Q_ = Pinguino(), Pinguino()
AZ = lambda n: np.linspace(0, 1, n + 1)
G.pezzo('busto', 0, 0, 0, us=AZ(34), vs=VB(9, 13)); G.pezzo('testa', 0, 0, 1, us=AZ(26), vs=np.linspace(.10, 1, 14)); G.pezzo('becco', 9, 12, 1); G.pezzo('berr', 0, 0, 1, 2, us=AZ(24), vs=BL); G.pezzo('pon', 14, 9, 1, 2)
Q_.pezzo('busto', 0, 0, 0, us=AZ(18), vs=VB(5, 7)); Q_.pezzo('testa', 0, 0, 1, us=AZ(14), vs=np.array([.12, .30, .46, .60, .74, .86, .95, 1])); Q_.pezzo('becco', 4, 5, 1); Q_.pezzo('berr', 0, 0, 1, 2, us=AZ(14), vs=BL[[1, 3, 5, 8, 10, 13]]); Q_.pezzo('pon', 7, 4, 1, 2)
for e in (False, True):
    for g, k in ((G, 1), (Q_, 0)):
        g.pezzo('occhio', (12, 7)[1 - k], (5, 2)[1 - k], 1, specchio=e); al_ = [(0, .05, .12, .25, .40, .55, .70, .80, .88, .94, .98, 1), (0, .10, .40, .75, .93, 1)][1 - k]; ac_ = [np.linspace(0, 1, 7), (0, .5, 1)][1 - k]; a = 2 + e; z = 4 + e
        g.pezzo('alaf', 0, 0, a, us=al_, vs=ac_, specchio=e); g.pezzo('alad', 0, 0, a, us=al_, vs=ac_, specchio=e); g.pezzo('tallone', (10, 6)[1 - k], (6, 3)[1 - k], z, specchio=e); g.pezzo('tela', (6, 3)[1 - k], (3, 1)[1 - k], z, specchio=e)
        for t in TOE: g.pezzo('ditone', 0, 0, z, F=tubo_(*t, .80, (0, 1, 0)), specchio=e, us=[(0, .05, .12, .45, .80, .90, .96, 1), (0, .12, .88, 1)][1 - k], vs=np.linspace(0, 1, (9, 5)[1 - k]))
    for d in DITA + [POLL]: G.pezzo('dito', 0, 0, 2 + e, 3, F=tubo_(*d, 1., tuple(GW), True, .10), specchio=e, us=(0, .05, .12, .45, .75, .87, .95, 1), vs=np.linspace(0, 1, 11))
    G.pezzo('palmo', 16, 9, 2 + e, 3, specchio=e); G.pezzo('polso', 0, 0, 2 + e, 3, specchio=e, us=(0, .06, .14, .5, .86, .94, 1), vs=np.linspace(0, 1, 17))
Q_.pezzo('anello', 20, 6, 0, 1)
for i, f in enumerate(CAPI): Q_.pezzo('nastro', (6, 5)[i], 6, 0, 1, F=f); Q_.frangia(f, 5, 0, 1)
T = dict(perni=PERNI, forme=dict(grande=G.chiudi(), piccola=Q_.chiudi())); json.dump(T, open(os.path.join(OUT, 'pinguino.json'), 'w'), separators=(',', ':')); dice('scritto', {k: [q['n'], q['t'] // 3] for k, q in T['forme'].items()}, {t: int((g.fin[3][g.fin[4][:, 0], 1] == t).sum()) for g in (Q_,) for t in (0, 1, 2)})
# ================= UNA FOTO PER GUARDARLO =================
if 'foto' in ARG:
    from mathutils import Vector
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 14; sc.cycles.use_denoising = True; im = bpy.data.images.load(os.path.join(OUT, 'pinguino.webp')); W_ = bpy.data.worlds.new('w'); sc.world = W_; W_.use_nodes = True; b = next(q for q in W_.node_tree.nodes if q.type == 'BACKGROUND'); b.inputs[0].default_value = (.55, .70, .95, 1); b.inputs[1].default_value = .9
    def metti(g, x, ro, a, lane, tinta):
        P, N, U, K, I = g.fin; P = P.copy(); rz = lambda p, c, w: c + np.stack([(p - c)[:, 0] * math.cos(w) - (p - c)[:, 1] * math.sin(w), (p - c)[:, 0] * math.sin(w) + (p - c)[:, 1] * math.cos(w), (p - c)[:, 2]], 1)
        for c, w in ((2, a), (3, -a)): m = K[:, 0] == c; P[m] = rz(P[m], np.array(PERNI[c], float), w)
        I = I[np.isin(K[I[:, 0], 1], lane)]; c, s = math.cos(ro), math.sin(ro); P = np.stack([P[:, 0] * c + P[:, 2] * s + x, P[:, 1], P[:, 2] * c - P[:, 0] * s], 1); me = bpy.data.meshes.new('p'); me.from_pydata([(p[0], -p[2], p[1]) for p in P.tolist()], [], I.tolist()); uv = me.uv_layers.new(name='uv'); uv.data.foreach_set('uv', U[I.ravel()].astype(f4).ravel()); me.polygons.foreach_set('use_smooth', [True] * len(I)); me.update(); o = bpy.data.objects.new('p', me); sc.collection.objects.link(o)
        for j, lana_ in enumerate((False, True)):
            m = bpy.data.materials.new('m'); m.use_nodes = True; t = m.node_tree; bs = next(q for q in t.nodes if q.type == 'BSDF_PRINCIPLED'); bs.inputs['Roughness'].default_value = .6; x_ = t.nodes.new('ShaderNodeTexImage'); x_.image = im
            if lana_: se = t.nodes.new('ShaderNodeSeparateColor'); mi = t.nodes.new('ShaderNodeMix'); mi.data_type = 'RGBA'; mi.inputs[6].default_value = (*tinta, 1); mi.inputs[7].default_value = (.85, .80, .68, 1); mu = t.nodes.new('ShaderNodeMix'); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs[0].default_value = 1; t.links.new(x_.outputs[0], se.inputs[0]); t.links.new(se.outputs[1], mi.inputs[0]); t.links.new(mi.outputs[2], mu.inputs[6]); t.links.new(se.outputs[0], mu.inputs[7]); t.links.new(mu.outputs[2], bs.inputs['Base Color'])
            else: t.links.new(x_.outputs[0], bs.inputs['Base Color'])
            me.materials.append(m)
        me.polygons.foreach_set('material_index', np.isin(K[I[:, 0], 1], (1, 2)).astype(np.int32))
    metti(G, -1.9, .25, 1.25, (0, 2, 3), (.03, .10, .36)); metti(Q_, .35, -.15, .25, (0, 1), (.55, .03, .02)); metti(Q_, 1.9, -.9, .9, (0, 1, 2), (.02, .22, .30)); metti(Q_, 3.35, 2.6, .15, (0,), (0, 0, 0))
    l = bpy.data.lights.new('s', 'SUN'); l.energy = 3.2; l.angle = .03; l.color = (1, .90, .76); o = bpy.data.objects.new('s', l); o.rotation_euler = Vector((.55, .65, -.55)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o); me = bpy.data.meshes.new('t'); me.from_pydata([(-30, -30, 0), (30, -30, 0), (30, 30, 0), (-30, 30, 0)], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new('t', me); m = bpy.data.materials.new('n'); m.use_nodes = True; next(q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.85, .9, .97, 1); me.materials.append(m); sc.collection.objects.link(o)
    c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera = c; c.location = (.8, -9.2, 1.9); c.data.lens = 46; c.rotation_euler = (Vector((.72, 0, 1.02)) - c.location).to_track_quat('-Z', 'Y').to_euler(); sc.render.resolution_x, sc.render.resolution_y = 1400, 720; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'JPEG'; sc.render.filepath = os.path.join(OUT, 'foto_pinguini.jpg'); bpy.ops.render.render(write_still=True); dice('foto')
