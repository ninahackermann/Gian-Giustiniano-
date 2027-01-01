"""La collina dei geyser dell'Isola (game/geyser.js). Disegno nostro, scolpito con le distanze come gli scogli (usa gli attrezzi di scogli.py):
  cono        un geyser antico fatto di minerali: tre torri fuse insieme, bianche in cima e poi gialle, arancioni, corallo; ai piedi vasche a gradini piene d'acqua turchese
  terrazza_a, terrazza_b  vasche a gradini lungo la strada, che salgono allontanandosi
  fonte       la bocca di un geyser nella strada
  uovo        il grande uovo di pietra inciso che balla sul getto
Misure in metri, x = lontano dalla strada, y = su (0 = la strada), z = avanti lungo la strada (chi guida arriva da z negativo).
blender --background --python geyser.py -- cartella_uscita [larghezza del foglio] [only=a,b]     poi      ... -- cartella_uscita larghezza insieme
Scrive pezzo_<nome>.npz, poi geyser.webp, geyser_n.webp e geyser.npz (li legge art/geyser_pacco.py)."""
import sys, os
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scogli.py'), encoding='utf-8').read(); exec(compile(_src.replace("__name__ == '__main__'", "False"), 'scogli.py', 'exec')) # its tools, without its work
# ---------------- le vasche: gradini dal bordo a petali, l'orlo un po' piu' alto dell'acqua, le pareti che colano
def anelli(X, Z, c, R, sx, sz, seme):
    x, z = X - c[0], Z - c[1]; x = np.where(x < 0, x * sx[0], x * sx[1]); z = np.where(z < 0, z * sz[0], z * sz[1]); r = np.sqrt(x * x + z * z) + 1e-5; th = np.arctan2(z, x)
    for k, Rk in enumerate(R): n = max(3, round(Rk * 1.05)); f = seme * 1.7 + k * 2.1; yield k, r - .36 * Rk ** .5 * np.abs(np.sin(th * n / 2 + f)) - .30 * np.sin(th * 2 + f * 2) - Rk, th # how far outside the edge of this basin
def gradini(X, Y, Z, c, R, H, sx, sz, seme):
    d = None
    for k, q, th in anelli(X, Z, c, R, sx, sz, seme):
        w = R[k] * 1.15; cola = rum(np.cos(th) * w, Y * .12, np.sin(th) * w, 1.05, seme + k) - .5; su = q - .42 * sm(H[k] - 1.5, H[k] - .1, Y) + .55 * sm(H[k] - .9, H[k] - 2.4, Y) - .34 * cola * sm(H[k], H[k] - .5, Y); e = fus(tag(su * .85, Y - (H[k] - .15), .22), np.sqrt(((q + .22) * .85) ** 2 + (Y - H[k]) ** 2) - .21, .16); d = e if d is None else fus(d, e, .2)
    return d
def dove(X, Y, Z, c, R, H, sx, sz, seme): # which basin we are in: how far from its rim (inside > 0), how high over its water, how much on the rim
    A = np.full(np.broadcast(X, Z).shape, -9.); S_ = np.full(A.shape, 9.); O = np.zeros(A.shape)
    for k, q, th in anelli(X, Z, c, R, sx, sz, seme): dentro = (-q > .30) & (np.abs(Y - (H[k] - .15)) < .14); A = np.where(dentro, -q - .30, A); S_ = np.where(dentro, 0, S_); O = np.maximum(O, sm(.42, .18, np.sqrt(((q + .22) * .85) ** 2 + (Y - H[k]) ** 2)))
    return A, O
# ---------------- il cono
TORRI = [(1.5, 1.4, 14.6, 4.3, 1.55, 1), (-1.9, -2.3, 9.0, 2.7, 1.05, 5), (4.6, -1.9, 6.6, 2.6, 1.0, 9)]; GC = dict(c=(1.0, .6), R=[4.9, 7.0, 9.2, 11.3], H=[3.5, 2.3, 1.25, .42], sx=(1.62, 1.35), sz=(.92, 1.30), seme=3)
def torri(X, Y, Z):
    d = None
    for x, z, h, r0, r1, s in TORRI:
        a, b = X - x, Z - z; r = np.sqrt(a * a + b * b) + 1e-5; c, e = a / r, b / r; t = np.clip(Y / h, 0, 1.15); R = r0 + (r1 - r0) * t ** .70; R = R + (.34 - .14 * t) * np.sin(Y * 1.75 + s + 2.2 * rum(c * 1.6, Y * .3, e * 1.6, .9, s)) + .95 * (rum(c * r0 * 1.2, Y * .10, e * r0 * 1.2, .85, s + 1) - .5) * (1 - .5 * t); q = tag((r - R) * .86, Y - h, .95); q = tag(q, -ell_(a, Y - h, b, (0, .25, 0), (r1 * .60, 1.5, r1 * .60)), .35); d = q if d is None else fus(d, q, 1.5)
    return d
def colature(X, Y, Z, d, fine): # the skin of the mineral: small curtains, pearls
    if fine: d = d - .085 * (rum(X, Y * .22, Z, 2.1, 31) - .5) - .045 * (fbm(X, Y * .6, Z, 4.2, 2, 32) - .5) - .03 * sm(.55, .85, rum(X, Y, Z, 5.5, 33))
    return d
def cono(X, Y, Z, fine=False): return colature(X, Y, Z, fus(torri(X, Y, Z), gradini(X, Y, Z, **GC), .55), fine)
GA = dict(c=(8.2, 0), R=[2.6, 4.8, 6.8, 8.6], H=[2.95, 2.0, 1.1, .36], sx=(1, 1), sz=(1.12, 1.12), seme=7); GB = dict(c=(7.4, .6), R=[2.9, 5.2, 7.6], H=[2.3, 1.3, .42], sx=(1, 1), sz=(.95, 1.1), seme=12)
def terrazza_a(X, Y, Z, fine=False): return colature(X, Y, Z, gradini(X, Y, Z, **GA), fine)
def terrazza_b(X, Y, Z, fine=False): return colature(X, Y, Z, gradini(X, Y, Z, **GB), fine)
# ---------------- la bocca nella strada
def bocca(X, Z): r = np.sqrt(X * X + Z * Z) / 1.34 + 1e-5; th = np.arctan2(Z, X); return r * (1 + .07 * np.sin(th * 5 + .4) + .045 * np.sin(th * 9 + 2)), th
def fonte(X, Y, Z, fine=False):
    r, th = bocca(X, Z); d = (Y - .25 * sm(2.15, 1.50, r) - .03 * sm(1.75, 1.45, r) * np.sin(th * 13) + .15 * sm(1.42, 1.26, r)) * .7; d = np.maximum(d, (r - 2.3) * 1.34); d = np.maximum(d, -.35 - Y)
    return d - (.02 * (fbm(X, Y, Z, 6., 2, 34) - .5) if fine else 0)
# ---------------- l'uovo: squame sotto, una fascia di medaglie, penne in cima
UR, UH = 2.95, 3.85
def faccia2(x, y): # the face of a guardian, drawn flat in a disc of radius 1: < 0 on the lines
    p = np.abs(x); c2 = lambda ax, ay, bx, by, r: (lambda t: np.sqrt((p - ax - t * (bx - ax)) ** 2 + (y - ay - t * (by - ay)) ** 2) - r)(np.clip(((p - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1)); d = np.abs(np.sqrt(x * x + y * y) - .90) - .055; d = np.minimum(d, np.abs(np.sqrt(x * x + (y + .16) ** 2) - .40) - .035)
    for q in ((0, .27, 0, .66, .060), (.10, .26, .20, .59, .055), (.19, .20, .37, .46, .050)): d = np.minimum(d, c2(*q))
    d = np.minimum(d, np.where(y < -.08, np.abs(np.sqrt((p - .17) ** 2 + (y + .08) ** 2) - .075) - .028, 9.)); d = np.minimum(d, np.sqrt((p - .25) ** 2 + (y + .28) ** 2) - .065); return np.minimum(d, np.sqrt((p * 1.25) ** 2 + (y + .29) ** 2) - .09)
def giro(X, Y, Z): # around the egg: angle in medals (-1..1 inside each), height in medals
    th = np.arctan2(Z, X) / (2 * np.pi) * 6; k = np.round(th); return (th - k) * 2 * np.pi / 6 * 2.95 / 1.18, (Y + .25) / 1.18
def disegno(X, Y, Z): # the carving: 0 in the grooves .. 1
    a, b = giro(X, Y, Z); th = np.arctan2(Z, X); m = np.sqrt(a * a + b * b); f = faccia2(a, b); belt = np.abs(b); D = np.zeros(np.broadcast(X, Y, Z).shape); D = D + .10 * sm(1.22, 1.16, belt) - .07 * sm(.06, .02, np.abs(belt - 1.22)) ; D = D + .09 * sm(.04, -.03, f) * (m < 1.02); sq = squame((-1.69 - Y) / .62, th / (2 * np.pi) * 14); D = np.where(Y < -1.72, .13 * sq, D); sp = squame((3.9 - Y) / .78, th / (2 * np.pi) * 12); return np.where(Y > 1.22, .13 * sp, D)
def uovo(X, Y, Z, fine=False):
    k = 1 - .17 * np.clip(Y / UH, -1, 1); d = ell_(X / k, Y, Z / k, (0, 0, 0), (UR, UH, UR)) * .9 - disegno(X, Y, Z) * sm(3.75, 3.3, np.abs(Y))
    return vecchia(X, Y, Z, d, fine, .16)
FORME = {'cono': (cono, (-7.6, -11, -14.6), (11.0, 16.0, 12.0), .30, 4600, (0, 0, .5, 1)), 'terrazza_a': (terrazza_a, (-1.9, -6, -9.6), (11.5, 5.2, 9.6), .24, 1700, (.5, 0, .25, .5)), 'terrazza_b': (terrazza_b, (-1.7, -6, -10.2), (11.0, 3.2, 9.0), .24, 1500, (.75, 0, .25, .5)), 'uovo': (uovo, (-3.6, -4.3, -3.6), (3.6, 4.3, 3.6), .13, 2000, (.5, .5, .25, .5)), 'fonte': (fonte, (-3.4, -.5, -3.4), (3.4, .6, 3.4), .10, 560, (.75, .5, .125, .25))}
def tinte(nome, P, N, d):
    X, Y, Z = P.T.astype(f4); ny = N[:, 1]; C = np.repeat(visto('#f1e2c4')[None], len(P), 0); mx = lambda s, k: C + (visto(s) - C) * np.clip(np.broadcast_to(k, (len(P),)), 0, 1)[:, None]; n1, n2, n3 = fbm(X, Y, Z, .25, 2, 91), fbm(X, Y, Z, .9, 2, 92), fbm(X, Y, Z, 3.1, 2, 93)
    if nome == 'uovo':
        C = np.repeat(visto('#f6ead2')[None], len(P), 0); a, b = giro(X, Y, Z); m = np.sqrt(a * a + b * b); f = faccia2(a, b); belt = np.abs(b) < 1.19; C = mx('#e6d2ac', .35 * sm(.45, .75, n2)); cons = .82 + .18 * sm(.22, .40, n3 + .35 * (n2 - .5)); C = mx('#2fa39b', .96 * cons * belt); C = mx('#f2c24a', .95 * sm(.03, -.02, f) * belt * (m < 1.02)); C = mx('#f2c24a', .9 * sm(.10, .04, np.abs(np.abs(b) - 1.22)))
        th = np.arctan2(Z, X) / (2 * np.pi); q = (-1.69 - Y) / .62; r = q + .12 * np.cos(th * 14 * .7); C = mx('#f3c968', .70 * (Y < -1.72) * sm(.62, .95, r - np.floor(r))); q = (3.9 - Y) / .78; r = q + .12 * np.cos(th * 12 * .7); return mx('#f3c968', .70 * (Y > 1.3) * sm(.62, .95, r - np.floor(r)))
    if nome == 'fonte':
        r, th = bocca(X, Z); s = rum(np.cos(th) * 4, r * .4, np.sin(th) * 4, 1.2, 41) - .5; C = mx('#fae39a', .80 * sm(1.44, 1.70, r + .2 * s)); C = mx('#f2bd78', .85 * sm(1.74, 2.12, r + .25 * s)); C = mx('#fff8e6', sm(1.26, 1.34, r) * sm(1.60, 1.46, r)); C = mx('#9be4ea', sm(1.30, 1.24, r)); C = mx('#35bdd0', sm(1.20, .95, r)); return mx('#1590bd', .9 * sm(.85, .30, r))
    G = {'cono': GC, 'terrazza_a': GA, 'terrazza_b': GB}[nome]; x, z = X - G['c'][0], Z - G['c'][1]; rr = np.sqrt(x * x + z * z) + 1e-5; A, O = dove(X, Y, Z, **G); riga = lambda k, s, y=.10: rum(x / rr * rr.clip(1, 9) * 1.0, Y * y, z / rr * rr.clip(1, 9) * 1.0, k, s)
    s1, s2, s3 = riga(.9, 51), riga(1.5, 52), riga(2.6, 53); C = mx('#f2c38c', .75 * sm(.40, .68, s1)); C = mx('#eb9a4c', .70 * sm(.56, .74, s2)); C = mx('#fdf4df', .65 * sm(.52, .72, s3)); C = mx('#ea9052', .40 * sm(.62, .78, s1 * .5 + s3 * .5))
    if nome == 'cono':
        t = np.zeros(len(P)); w = np.full(len(P), 9.)
        for tx, tz, h, r0, r1, s in TORRI: q = np.sqrt((X - tx) ** 2 + (Z - tz) ** 2) / (r0 + (r1 - r0) * np.clip(Y / h, 0, 1)); m = q < w; w = np.where(m, q, w); t = np.where(m, Y / h, t)
        su = sm(.16, .30, t + .12 * (s1 - .5)) * (A < -5) * (1 - O); u = t + .34 * (s1 - .5) + .26 * (s2 - .5); D = np.repeat(visto('#e4803f')[None], len(P), 0)
        for col, a, b in (('#f0a03c', .30, .44), ('#f9cf47', .50, .64), ('#a6d9b2', .76, .82), ('#fdf3da', .85, .92)): D = D + (visto(col) - D) * sm(a, b, u)[:, None]
        D = D + (visto('#fdeec2') - D) * (.55 * sm(.58, .74, s3))[:, None]; D = D + (visto('#f9d77c') - D) * (.45 * sm(.55, .7, s2 * .5 + s3 * .5) * sm(.7, .4, u))[:, None]; C = C + (D - C) * su[:, None]
        for tx, tz, h, r0, r1, s in TORRI: q = np.sqrt((X - tx) ** 2 + (Z - tz) ** 2); C = mx('#2fb3c8', .95 * sm(r1 * .60, r1 * .44, q) * (Y > h - 2.2) * (Y < h + .2))
    C = mx('#fffaec', .92 * O); C = mx('#9be4ea', (A > -5) * sm(-.1, .05, A)); C = mx('#35bdd0', (A > -5) * sm(.10, .75, A + .3 * (n2 - .5))); C = mx('#148fbb', .75 * (A > -5) * sm(.9, 1.9, A + .5 * (n2 - .5))); return C
if 'insieme' not in ARG:
    LA = LATO; AL = LA // 2
    for nome, (f, lo, hi, passo, tri, (rx, ry, rw, rh)) in FORME.items():
        if SOLO and nome not in SOLO: continue
        sc = pulito(); P, Q = rete_(f, lo, hi, passo); o = magra(oggetto(nome, P, Q), tri); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); P, N, uv, vi, tr = svolge(o); W, H = round(rw * LA), round(rh * AL); c, n, m, ao = cuoce(nome, f, P, N, uv, vi, tr, W, H); c, n = allarga((c, n), m, 10)
        nn = pendio(lambda *q: f(*q), P, e=passo * .5); K, inv = np.unique(np.concatenate([vi[:, None], np.round(uv * 8192).astype(int)], 1), axis=0, return_inverse=True); inv = inv.ravel(); np.savez(f'{OUT}/pezzo_{nome}.npz', c=c, n=n, p=P[K[:, 0]], N=nn[K[:, 0]], u=K[:, 1:] / 8192 * (rw, rh) + (rx, ry), i=inv[tr]); dice(nome, 'triangoli', len(tr), 'punti', len(K), 'foglio pieno %.2f' % m.mean(), 'ombra media %.2f' % ao)
else: # the pieces go on the one sheet
    LA, AL = LATO, LATO // 2; col, nor, J = np.zeros((AL, LA, 3), f4), np.zeros((AL, LA, 3), f4), {}
    for nome, q in FORME.items(): z = np.load(f'{OUT}/pezzo_{nome}.npz'); H, W = z['c'].shape[:2]; y0, x0 = round(q[5][1] * AL), round(q[5][0] * LA); col[y0:y0 + H, x0:x0 + W] = z['c']; nor[y0:y0 + H, x0:x0 + W] = z['n']; J[nome] = {a: z[a] for a in 'pNui'}
    g = np.where(col <= .0031308, col * 12.92, 1.055 * np.maximum(col, 1e-9) ** (1 / 2.4) - .055); dice('colore', webp(f'{OUT}/geyser.webp', g, 84), 'KB; rilievo', webp(f'{OUT}/geyser_n.webp', nor.reshape(AL // 2, 2, LA // 2, 2, 3).mean((1, 3)), 84), 'KB'); np.savez_compressed(f'{OUT}/geyser.npz', **{f'{k}_{a}': v for k, q in J.items() for a, v in q.items()})
