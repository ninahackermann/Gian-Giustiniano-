"""Le posate d'argento della cena con delitto (pista 102): coltello da tavola con la punta tonda, forchetta, cucchiaio. Disegno nostro: in fondo al manico una crestina di tre piume e due fili incisi.
Ognuna e' lunga 1, in piedi lungo +y (fondo del manico a y = 0), piatta verso +z. La forma e' scritta in formule (sagoma, spessore, curva); la fotografia si calcola punto per punto: che cosa vede l'argento
in uno studio con una grande luce in alto, due strisce ai lati e il pavimento scuro. Il dietro porta la stessa fotografia, girata.
python -I art/posate.py <cartella> [anteprima.jpg]     -> cartella/posate.npz (p, n, u, i e da-a di ogni posata; C, N: il foglio di 1024 x 512)"""
import sys, math, os, numpy as np, OpenImageIO as oiio
OUT = sys.argv[1]; TAU = math.tau; A3 = lambda *v: np.array(v, float); vN = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12); sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); ga = lambda x, s: np.exp(-(x / s) ** 2)
def curva(P, n): # passa per tutti i punti
    P = np.asarray(P, float); d = np.concatenate([[0], np.sqrt(np.linalg.norm(np.diff(P, axis=0), axis=1)).cumsum()]); Q = np.concatenate([[2 * P[0] - P[1]], P, [2 * P[-1] - P[-2]]]); t = np.linspace(0, d[-1], n); k = np.clip(np.searchsorted(d, t, 'right') - 1, 0, len(P) - 2); u = ((t - d[k]) / (d[k + 1] - d[k]))[:, None]; a, b, c, e = Q[k], Q[k + 1], Q[k + 2], Q[k + 3]; return .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - e) * u ** 2 + (3 * b - a - 3 * c + e) * u ** 3)
def tondo(P, n=130): # mezza sagoma da (0, 0) a (0, 1): agli estremi gira tonda perche' continua dall'altra parte
    P = [tuple(p) for p in P]; Q = [(-x, y) for x, y in P[3:0:-1]] + P + [(-x, y) for x, y in P[-2:-5:-1]]; C = curva(Q, n * 2); a = np.argmin(np.hypot(C[:, 0], C[:, 1])); b = np.argmin(np.hypot(C[:, 0], C[:, 1] - P[-1][1])); C = C[a:b + 1]; C[0], C[-1] = P[0], P[-1]; return C
def dist(Q, X, Y): # quanto si e' fuori da una sagoma chiusa (< 0 dentro)
    d, f = np.full(X.shape, 9., np.float32), np.zeros(X.shape, bool); X, Y = X.astype(np.float32), Y.astype(np.float32)
    for (x0, y0), (x1, y1) in zip(Q, np.roll(Q, -1, 0)):
        dx, dy = float(x1 - x0), float(y1 - y0); l = dx * dx + dy * dy
        if l < 1e-14: continue
        t = np.clip(((X - x0) * dx + (Y - y0) * dy) / l, 0, 1); d = np.minimum(d, (X - x0 - t * dx) ** 2 + (Y - y0 - t * dy) ** 2)
        if dy: f ^= ((y0 > Y) != (y1 > Y)) & (X < x0 + (Y - y0) * (dx / dy))
    return np.where(f, -1, 1) * np.sqrt(d)
LI = lambda P: (lambda C: (lambda y: np.interp(y, C[:, 0], C[:, 1])))(curva(P, 300)) # una linea morbida y -> valore
# ---------- l'incisione: tre piume e due fili (metri di altezza, e quanto e' scuro il solco) ----------
def piume(x, y, k, y0): # k = grandezza; nascono a y0 e vanno verso il fondo del manico
    h, buio = np.zeros(x.shape), np.zeros(x.shape)
    for a, l, w in ((.285, .070, .0088), (-.285, .070, .0088), (0., .100, .0112)):
        dx, dy = x / k, (y0 - y) / k; t = (dx * math.sin(a) + dy * math.cos(a)) / l; q = dx * math.cos(a) - dy * math.sin(a) - (.0050 * math.copysign(1, a) * t * t if a else 0); m = w * np.sin(math.pi * np.clip(t, 0, 1) ** .62) ** .8 + 1e-5; r = np.abs(q) / m; d = (t > 0) & (t < 1) & (r < 1); b = np.where(d, .0021 * (1 - r ** 2.6) - .0007 * ga(q, .0011) - .00035 * (.5 + .5 * np.cos((np.abs(q) * 620 - t * l * 900))) * sm(.12, .3, r), 0); g = d | ((t > -.05) & (t < 1.06) & (r < 1.45)); h = np.where(g, b, h); buio = np.where(g, np.where(d, .75 * ga(1 - r, .16) + .42 * ga(q, .0009), .8 * sm(1.45, 1.0, r)), buio)
    for c, r_ in ((0., .0060), (-.0098, .0042), (.0098, .0042)): e = np.hypot(x / k - c, (y - y0) / k - .0105 + abs(c) * .35) / r_; h = np.where(e < 1, .0019 * np.sqrt(np.clip(1 - e * e, 0, 1)), h); buio = np.where((e >= 1) & (e < 1.5), .8, np.where(e < 1, .5 * ga(1 - e, .2), buio))
    return h * k, buio
def fili(d, y, fine, r=(.0052, .0083)): k = sm(fine, fine - .06, y); a, b = ga(d - r[0], .00105), ga(d - r[1], .0008); return -(.0009 * a + .0006 * b) * k, (.85 * a + .7 * b) * k
# ---------- le tre posate: sagoma(X, Y) -> distanza; poi curva, spessore, orlo ----------
MAN = [(0, 0), (.0190, .0045), (.0318, .0200), (.0372, .0500), (.0350, .0950), (.0275, .1700), (.0196, .2700), (.0143, .3700)]
class Cucchiaio:
    nome, largo, K, yp = 'cucchiaio', .214, 1., .158; S = tondo(MAN + [(.0120, .4600), (.0130, .5400), (.0205, .6000), (.0430, .6520), (.0745, .7000), (.0962, .7550), (.1035, .8150), (.0985, .8750), (.0800, .9300), (.0500, .9735), (.0210, .9950), (0, 1)]); za = staticmethod(LI([(0, -.020), (.06, -.008), (.20, .010), (.42, .024), (.54, .020), (.62, .008), (.70, .002), (1., .0)])); t_ = staticmethod(LI([(0, .0080), (.2, .0080), (.45, .0120), (.56, .0110), (.66, .0062), (1, .0050)])); R_ = staticmethod(LI([(0, .0085), (.25, .0100), (.45, .0118), (.56, .0110), (.66, .0060), (1, .0050)]))
    def sag(s, X, Y): return dist(np.concatenate([s.S, (s.S * (-1, 1))[-2:0:-1]]), X, Y)
    def zc(s, X, Y): a = np.where(Y > .815, .192, .215); k = np.clip(1 - (X / .1045) ** 2 - ((Y - .815) / a) ** 2, 0, 1); return s.za(Y) - .060 * k ** 1.10
    def t(s, X, Y): return s.t_(Y)
    def R(s, X, Y): return s.R_(Y)
    def cor(s, Y): return .0034 * sm(.60, .48, Y)
    w = lambda s, y: np.interp(y, s.S[:, 1], s.S[:, 0]); fine_fili = .44
class Forchetta(Cucchiaio):
    nome, largo = 'forchetta', .136; S = tondo(MAN + [(.0120, .4400), (.0135, .4950), (.0230, .5380), (.0450, .5800), (.0600, .6280), (.0640, .6800), (.0636, .7600), (.0622, .9000), (.0610, 1.02), (.04, 1.08), (0, 1.1)]); za = staticmethod(LI([(0, -.020), (.06, -.008), (.20, .010), (.42, .024), (.53, .019), (.62, .002), (.72, -.012), (.82, -.016), (.92, -.006), (1., .016)])); t_ = staticmethod(LI([(0, .0080), (.2, .0080), (.45, .0120), (.56, .0095), (.66, .0066), (.9, .0058), (1, .0040)])); R_ = staticmethod(LI([(0, .0085), (.25, .0100), (.45, .0118), (.56, .0095), (.68, .0066), (1, .0052)]))
    def sag(s, X, Y):
        d = dist(np.concatenate([s.S, (s.S * (-1, 1))[-2:0:-1]]), X, Y)
        for c in (-.0352, 0, .0352): cc = c * (1 - .03 * np.clip((Y - .72) / .28, 0, 1)); r = .0074 + .0034 * np.clip((Y - .74) / .26, 0, 1) ** 1.5; d = np.maximum(d, r - np.hypot(X - cc, np.minimum(Y - .727, 0)))
        q = np.abs(np.abs(X) - .0345 * .985 * (np.abs(X) > .0172 * 1) * 1 - .0175 * 0); i = np.argmin(np.stack([np.abs(X - c) for c in s.PU]), 0); q = np.abs(X - np.array(s.PU)[i]); return np.maximum(d, (Y - 1 + 46. * q * q + 2200 * q ** 3) * .6)
    PU = (-.0516, -.0171, .0171, .0516)
    def zc(s, X, Y): return s.za(Y) - .0045 * (1 - (X / .064) ** 2) * sm(.56, .68, Y)
class Coltello(Cucchiaio):
    nome, largo, K, yp, fine_fili = 'coltello', .092, .78, .140, .40; M = tondo([(0, 0), (.0150, .0040), (.0238, .0170), (.0270, .0450), (.0262, .1000), (.0240, .2000), (.0222, .3200), (.0212, .4300), (.02, .5), (0, .52)]); LA = np.array([(-.0200, .4600)] + [tuple(p) for p in curva([(-.0212, .470), (-.0216, .60), (-.0222, .80), (-.0226, .930), (-.0195, .972), (-.0090, .9955), (.0065, 1.0), (.0220, .9870), (.0335, .9550), (.0392, .9050), (.0400, .8000), (.0372, .6500), (.0322, .5300), (.0268, .4880), (.0212, .4740)], 120)] + [(.0200, .4600)])
    def sag(s, X, Y): m = s.M[s.M[:, 1] < .447]; Q = np.concatenate([m, [(m[-1, 0], .447)], [(-m[-1, 0], .447)], (m * (-1, 1))[::-1][:-1]]); col = np.maximum(np.abs(X) - .0246 + 9 * (Y - .458) ** 2, np.abs(Y - .458) - .0150); s.man, s.col, s.lam = dist(Q, X, Y), col, dist(s.LA, X, Y); return np.minimum(np.minimum(s.man, col), s.lam)
    def zc(s, X, Y): return .0150 * np.sin(math.pi * np.clip((Y - .46) / .56, 0, 1)) ** 1.0 - .0065 * (1 - np.clip(Y / .2, 0, 1)) ** 2 * (Y < .46)
    def t(s, X, Y): u = np.clip((X + .0226) / .0626, 0, 1); return np.where(Y > .473, .0060 * (1 - u) ** 1.5 + .0011, np.where(Y > .443, .0165 - 14 * (Y - .458) ** 2, .0118))
    def R(s, X, Y): return np.where(Y > .473, .0022, np.where(Y > .443, .0100, .0160))
    def cor(s, Y): return np.where(Y < .443, .0034, 0)
    w = lambda s, y: np.interp(y, s.M[:, 1], s.M[:, 0])
def superficie(o, X, Y, rilievo=True, d=None): # davanti: altezza; e dietro
    d = o.sag(X, Y) if d is None else d; R = o.R(X, Y); q = np.clip((R + d) / R, 0, 1); t = o.t(X, Y) * np.sqrt(np.clip(1 - q * q, 0, 1)); c = o.zc(X, Y); w = np.maximum(o.w(Y), .01); k = o.cor(Y) * np.clip(1 - (X / w) ** 2, 0, 1); z = c + t + k; b = np.zeros_like(z)
    if rilievo:
        h, b = piume(X, Y, o.K, o.yp); m = Y < .24; f, e = fili(-d, Y, o.fine_fili, (.0052 * o.K, .0083 * o.K)); h = np.where(m, h, 0); b = np.where(m, b, 0); g = b > 0; z = z + np.where(g & m, h, f); b = np.maximum(b, np.where(g & m, 0, e)) * (d < 0)
    return z, c - t, b, d
# ---------- lo studio del fotografo: che luce arriva da una direzione (x a destra, y su, z verso chi guarda) ----------
def studio(D):
    x, y, z = D[..., 0], D[..., 1], D[..., 2]; el, az = np.degrees(np.arcsin(np.clip(y, -1, 1))), np.degrees(np.arctan2(x, z)); k = .17 + .30 * sm(-26, 12, el) + .98 * ga(el - 43, 15) * ga(az + 12, 58) + .34 * ga(el - 6, 4.) * ga(az + 4, 26) + .20 * ga(el - 20, 4.); k = k * (1 - .55 * ga(el + 28, 9)) * (1 - .45 * ga(el - 13.5, 2.6)) ; k = k + 1.35 * ga(az + 58, 10) * sm(-48, -14, el) * sm(78, 48, el) + .95 * ga(az - 64, 13) * sm(-40, -8, el) + .9 * ga(np.abs(az) - 126, 15); ca = sm(-14, -52, el); C = np.stack([k + .32 * ca, k * .985 + .20 * ca, k * .97 + .09 * ca], -1); return C
def argento(Nn, buio, P, lama): # media di piu' direzioni vicine: l'argento non e' uno specchio perfetto
    V = vN(np.stack([P[..., 0] * -.25, (.5 - P[..., 1]) * .22, np.ones(P.shape[:-1])], -1)); r0 = 2 * (Nn * V).sum(-1, keepdims=True) * Nn - V; C = 0; rg = .085
    for i in range(10): a, r = i * 2.39996, math.sqrt((i + .5) / 10) * rg; C = C + studio(vN(r0 + np.array([math.cos(a) * r, math.sin(a) * r, 0])))
    C = C / 10; f = (1 - np.clip((Nn * V).sum(-1), 0, 1)) ** 4; C = C * np.array([.955, .945, .925]) * (1 - f[..., None]) + f[..., None] * .55 * C; C = C * (1 - .74 * buio[..., None] * np.array([.94, 1., 1.06])); C = C / (1 + .22 * C) * .92; return np.clip(C, 0, 1)
SR = lambda a: np.where(a <= .0031308, 12.92 * a, 1.055 * np.maximum(a, 0) ** (1 / 2.4) - .055)
# ---------- il foglio: sdraiate una sopra l'altra, 1000 punti per ogni metro ----------
W, H, DEN, SS = 1024, 512, 1000, 3; COL, NOR = np.full((H, W, 3), .55), np.full((H, W, 3), .5); NOR[..., 2] = .88; PZ = {}; y0 = 12
def maglia(o): # la forma leggera: file lungo y, colonne sul largo, davanti e dietro attaccati agli orli
    V, T = [], []
    if o.nome == 'forchetta':
        ys = [.005, .020, .050, .100, .190, .310, .440, .505, .545, .585, .635, .7265]; fr = np.array([-1, -.672, -.436, -.1165, .1165, .436, .672, 1]); rr = []
        for j, y in enumerate(ys): w = float(o.w(y)); f = fr if y > .5 else np.array([-1, -.80, -.45, -.14, .14, .45, .80, 1]); rr.append([(a * w, y) for a in f])
        rr[-1] = [(-.0640, .7265), (-.0426, .7265), (-.0278, .7265), (-.0074, .7265), (.0074, .7265), (.0278, .7265), (.0426, .7265), (.0640, .7265)]; return rr
    if o.nome == 'cucchiaio': ys = [.005, .020, .050, .100, .190, .310, .440, .540, .600, .645, .690, .740, .800, .860, .915, .958, .986]; f = np.array([-1, -.80, -.42, 0, .42, .80, 1]); return [[(a * float(o.w(y)), y) for a in f] for y in ys]
    ys = [.004, .018, .045, .110, .210, .330, .443]; f = np.array([-1, -.78, -.38, 0, .38, .78, 1]); R = [[(a * float(o.w(y)), y) for a in f] for y in ys]; R += [[(a * .0246, y) for a in f] for y in (.4445, .458, .4715)]
    l = o.LA; i0 = int(np.argmin(np.hypot(l[:, 0] + .0212, l[:, 1] - .476))); sx, dx = l[:np.argmax(l[:, 1]) + 1], l[np.argmax(l[:, 1]):][::-1]; c = np.array([0, .16, .36, .55, .74, .91, 1.])
    for y in (.476, .530, .640, .780, .890, .935, .970, .991): a, b = float(np.interp(y, sx[:, 1], sx[:, 0])), float(np.interp(y, dx[:, 1], dx[:, 0])); R.append([(a + (b - a) * k, y) for k in c])
    return R
def normale(o, X, Y, su, e=.0011): # dalla superficie, con l'incisione
    f = lambda a, b: superficie(o, a, b, False)[0 if su else 1]; gx, gy = (f(X + e, Y) - f(X - e, Y)) / (2 * e), (f(X, Y + e) - f(X, Y - e)) / (2 * e); return vN(np.stack([-gx, -gy, np.ones_like(gx)], -1) * (1 if su else -1))
for o in (Coltello(), Forchetta(), Cucchiaio()):
    hh = int(math.ceil(o.largo * DEN)) + 6; xc = (o.LA[:, 0].min() + o.LA[:, 0].max()) / 2 * 0 + .0085 if o.nome == 'coltello' else 0.; n = SS; px = (np.arange(W * n) + .5) / n; py = (np.arange(hh * n) + .5) / n; Yw, Xw = np.meshgrid((px - 12) / DEN, (py - hh / 2) / DEN + xc); gx, gy = np.arange(-1, W + 2) * 1., np.arange(-1, hh + 2) * 1.; dd = o.sag(*np.meshgrid((gy - hh / 2) / DEN + xc, (gx - 12) / DEN, indexing='ij')); iy, ix = np.floor(py).astype(int) + 1, np.floor(px).astype(int) + 1; fy, fx = (py % 1)[:, None], px % 1; d = (dd[iy][:, ix] * (1 - fx) + dd[iy][:, ix + 1] * fx) * (1 - fy) + (dd[iy + 1][:, ix] * (1 - fx) + dd[iy + 1][:, ix + 1] * fx) * fy; z, zb, b, _ = superficie(o, Xw, Yw, True, d); z0 = superficie(o, Xw, Yw, False, d)[0]
    den = DEN * n; grad = lambda Z: np.stack([-np.gradient(Z, axis=0) * den, -np.gradient(Z, axis=1) * den, np.ones_like(Z)], -1); de = d < -.0016; G, G0 = vN(np.clip(grad(z), -2.6, 2.6)), vN(np.clip(grad(z0), -2.6, 2.6)); P = np.stack([Xw, Yw, z], -1); C = argento(G, b, P, o.nome == 'coltello')
    for _ in range(3): # fuori dalla sagoma continua il colore dell'orlo
        pass
    de = d < -.0011; idx = de.copy(); CC, GG, G00 = np.where(de[..., None], C, 0), np.where(de[..., None], G, 0), np.where(de[..., None], G0, 0); pe = de.astype(float)
    for r in (1, 2, 4, 8, 12, 12, 12):
        if pe.min() > 0: break
        S_ = lambda a: sum(np.roll(np.roll(a, i * r, 0), j * r, 1) for i in (-1, 0, 1) for j in (-1, 0, 1)); pp = S_(pe); m = (pe == 0) & (pp > 0); CC[m] = (S_(CC) / np.maximum(pp, 1e-9)[..., None])[m]; GG[m] = (S_(GG) / np.maximum(pp, 1e-9)[..., None])[m]; G00[m] = (S_(G00) / np.maximum(pp, 1e-9)[..., None])[m]; pe[m] = 1
    CC[pe == 0] = .5; GG[pe == 0] = (0, 0, 1); G00[pe == 0] = (0, 0, 1); gi = lambda a: a.reshape(hh, n, W, n, -1).mean((1, 3)); D = vN(GG) - vN(G00); tx, ty = D[..., 1], -D[..., 0] # sul foglio: u lungo y, v contro x
    COL[y0:y0 + hh] = SR(np.clip(gi(CC), 0, 1)); q = gi(np.stack([tx, ty], -1)); NOR[y0:y0 + hh, :, 0] = np.clip(.5 + .5 * q[..., 0], 0, 1); NOR[y0:y0 + hh, :, 1] = np.clip(.5 + .5 * q[..., 1], 0, 1)
    # ---- i punti leggeri
    R = maglia(o); m = len(R[0]); V, N, U, I = [], [], [], []; uv = lambda x, y: ((12 + y * DEN) / W, (y0 + hh / 2 + (x - xc) * DEN) / H)
    def punti(Q, su, orlo): # punti davanti (o dietro) di una fila; gli orli stanno a mezza altezza
        X, Y = np.array(Q, float).T; s_, ec = X.copy(), np.array(orlo); mx_ = X[:] * 0 + X; z_, zb_, _, _ = superficie(o, X, Y, False); c = o.zc(X, Y) + o.cor(Y) * 0; Xi = X + np.where(ec, -np.sign(X - X.mean()) * .0019, 0); nn = normale(o, Xi, Y, su); nn = vN(np.where(ec[:, None], nn * (1, 1, .55) + np.stack([np.sign(X - X.mean()) * .8, 0 * X, 0 * X], 1), nn)); return [(x, y, (c_ if e else (a if su else b_))) for x, y, c_, a, b_, e in zip(X, Y, c, z_, zb_, ec)], nn
    def fila(Q, orlo): k = len(V); a, na = punti(Q, True, orlo); b, nb = punti(Q, False, orlo); V.extend(a + b); N.extend(list(na) + list(nb)); U.extend([uv(x, y) for x, y in Q] * 2); return k
    def striscia(ka, kb, m, chiudi=True): # tra due file: davanti, dietro, e i due orli
        for s in (0, 1):
            for i in range(m - 1): a, b, c, e = ka + s * m + i, ka + s * m + i + 1, kb + s * m + i + 1, kb + s * m + i; I.extend([[a, b, c], [a, c, e]] if s == 0 else [[a, c, b], [a, e, c]])
    K_ = [fila(q, [i in (0, m - 1) for i in range(m)]) for q in R]; [striscia(a, b, m) for a, b in zip(K_, K_[1:])]
    def punta(x, y, k, m, su_): # chiude in un punto
        i = len(V); z_ = float(o.zc(np.array([x]), np.array([y]))[0])
        for s in (1, -1): V.append((x, y, z_)); N.append(vN(A3(0, .8 * su_, .5 * s))); U.append(uv(x, y))
        for s in (0, 1):
            for j in range(m - 1): a, b = k + s * m + j, k + s * m + j + 1; t = [a, b, i + s] if su_ > 0 else [b, a, i + s]; I.append(t if s == 0 else t[::-1])
    punta(0., 0., K_[0], m, -1)
    if o.nome != 'forchetta': punta(.0055 if o.nome == 'coltello' else 0., 1., K_[-1], m, 1)
    else:
        for j, pu in enumerate(o.PU):
            e = [R[-1][2 * j][0], R[-1][2 * j + 1][0]]; k0 = fila([(e[0], .7265), ((e[0] + e[1]) / 2, .7265), (e[1], .7265)], [True, False, True]); L = [k0]
            for y in (.800, .900, .965, .990):
                g = np.linspace(pu - .016, pu + .016, 321); dd = o.sag(g, np.full(321, y)); ok = g[dd < 0]; L.append(fila([(ok[0], y), ((ok[0] + ok[-1]) / 2, y), (ok[-1], y)], [True, False, True]))
            [striscia(a, b, 3) for a, b in zip(L, L[1:])]; punta(pu, 1., L[-1], 3, 1)
        for j in range(3): # il fondo dei tre vuoti
            x0, x1 = R[-1][2 * j + 1][0], R[-1][2 * j + 2][0]; c = (x0 + x1) / 2; k = len(V); f1, b1 = superficie(o, np.array([x0, x1]), np.array([.7235] * 2), False)[:2]
            for x, z_ in ((x0, f1[0]), (x1, f1[1]), (x0, b1[0]), (x1, b1[1])): V.append((x, .7265, z_)); N.append(A3(0, 1, 0)); U.append(uv(c, .722))
            I.extend([[k, k + 1, k + 3], [k, k + 3, k + 2]])
    V, N, U, I = np.array(V), vN(np.array(N)), np.array(U), np.array(I); fa = np.cross(V[I[:, 1]] - V[I[:, 0]], V[I[:, 2]] - V[I[:, 0]]); ar = np.linalg.norm(fa, axis=1); I = I[ar > 1e-9]; fa = fa[ar > 1e-9]; verso = (fa * N[I].mean(1)).sum(1); I = np.where(verso[:, None] >= 0, I, I[:, ::-1]); U = np.stack([U[:, 0], 1 - U[:, 1]], 1); PZ[o.nome] = (V, N, U, I); print(o.nome, len(V), 'punti', len(I), 'triangoli', V.min(0).round(3), V.max(0).round(3), 'girati', int((verso < 0).sum())); y0 += hh + 8
print('foglio usato fino a', y0, 'di', H); np.savez_compressed(os.path.join(OUT, 'posate.npz'), C=np.round(np.clip(COL, 0, 1) * 255).astype(np.uint8), N=np.round(np.clip(NOR, 0, 1) * 255).astype(np.uint8), **{f'{n}_{k}': a for n, q in PZ.items() for k, a in zip('pnui', q)})
if len(sys.argv) > 2: M = np.ascontiguousarray(np.round(np.concatenate([COL, NOR], 0) * 255).astype(np.uint8)); s = oiio.ImageSpec(W, H * 2, 3, 'uint8'); s.attribute('Compression', 'jpeg:93'); f = oiio.ImageOutput.create(sys.argv[2]); f.open(sys.argv[2], s); f.write_image(M); f.close()
