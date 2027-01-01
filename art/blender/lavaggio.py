# The giant car wash of the city (game/lavaggio.js, game/lavaggio_forme.js): true shapes, in metres. The streamlined taste of the thirties, at night: sea-green and cream enamel, chrome, towers of glass bricks lit from inside,
# a neon sign in letters of our own drawing and, on top, an enamelled bath-tub with golden feet (who sits in it: bagnante.py). It uses the tools of the drum kit (batteria.py): shade baked by Cycles in every point, the warm light
# of the bulbs in one number, that of the neon tubes in another.
#   blender --background --python lavaggio.py -- <where to write> <samples> [only=name,name] [foto=file.png]
import os
QUI = os.path.dirname(os.path.abspath(__file__)); B_ = open(os.path.join(QUI, 'batteria.py'), encoding='utf-8').read(); exec(B_[:B_.index('# ================= THE LETTERS')])
# colour, roughness, metal, kind (0 plain, 1 glass brick with a light behind, 2 neon tube, 7 opal glass, 8 rubber and cloth: no mirror)
MATE = dict(acqua=('#5cb9ac', .16, 0, 0), acqua2=('#2c7f7b', .18, 0, 0), panna=('#f4e8d2', .22, 0, 0), petrolio=('#0e3f45', .14, 0, 0), corallo=('#e4604f', .20, 0, 0), bianco=('#fbf6ea', .10, 0, 0), cromo=('#dfe6ec', .10, 1, 0), acciaio=('#c3ccd4', .30, 1, 0), oro=('#eebc5a', .18, 1, 0), oro2=('#c8913c', .34, 1, 0), nero=('#121216', .30, 0, 0), gomma=('#1d1d22', .80, 0, 8), mattone1=('#d3fff4', .10, 0, 1), mattone2=('#9ff0e2', .10, 0, 1), mattone3=('#7fdccf', .10, 0, 1), opale=('#fff0d0', .20, 0, 7), lettera=('#ffc4ac', .3, 0, 7), neon=('#ff6656', .3, 0, 2), neon2=('#5ff2dc', .3, 0, 2), quadrante=('#f7f0de', .3, 0, 7))
NOMI = list(MATE); NEON = {}
# ---------- more shapes ----------
def stadio(r, d, n=11): a = np.linspace(-PI / 2, PI / 2, n); b = a + PI; return np.concatenate([np.stack([r * np.sin(a), d + r * np.cos(a)], 1), np.stack([r * np.sin(b), -d + r * np.cos(b)], 1)]), np.concatenate([np.stack([np.sin(a), np.cos(a)], 1), np.stack([np.sin(b), np.cos(b)], 1)]) # seen from above (x, z): two half circles, in front and behind
def modana(c, O, N, U, P, mat, chiuso=True): # a moulding: P = (outwards, along U) runs along the line O (n, 3) whose outward directions are N
    O, N, U, P = np.asarray(O, float), np.asarray(N, float), V3(*U), np.asarray(P, float); O, N = (np.concatenate([O, O[:1]]), np.concatenate([N, N[:1]])) if chiuso else (O, N); n = len(O); V = O[None] + N[None] * P[:, None, :1] + U * P[:, None, 1:]; F = rete(n - 1, len(P) - 1); i = int(np.argmax(np.linalg.norm(np.diff(P, axis=0), axis=1))); a, b, d = V[i, 0], V[i, 1], V[i + 1, 0]; g = np.cross(b - a, d - a); k = P[i + 1] - P[i]; c.m((V.reshape(-1, 3), F), mat, giu=bool(g @ (N[0] * k[1] - U * k[0]) < 0))
def tappo(c, O, y, mat, su=True): O = np.asarray(O, float); n = len(O); k = np.arange(n); V = np.concatenate([np.c_[O[:, 0], np.full(n, y), O[:, 1]], [[O[:, 0].mean(), y, O[:, 1].mean()]]]); F = np.stack([k, (k + 1) % n, np.full(n, n), np.full(n, -1)], 1); c.m((V, F), mat, giu=(np.cross(V[1] - V[-1], V[0] - V[-1])[1] > 0) == su)
def spinto(c, xs, sez, mat, giu=False): # a section (z, y) that changes along x
    V = np.stack([np.concatenate([np.full((len(q), 1), x), np.asarray(q, float)[:, ::-1]], 1) for x, q in ((x, sez(x)) for x in xs)]); nv = V.shape[1]; c.m((V.reshape(-1, 3), rete(nv - 1, len(xs) - 1)), mat, giu=giu)
def asse_(V, d, o): # what was turned round y now lies along d, from o
    d = vN(V3(*d)); a = vN(np.cross(d, V3(0, 1, 0) if abs(d[1]) < .9 else V3(1, 0, 0))); b = np.cross(d, a); return np.asarray(V, float)[:, :1] * a + V[:, 1:2] * d + V[:, 2:] * -b * (1 if np.dot(np.cross(a, d), -b) > 0 else -1) + V3(*o)
def neon(c, P, r=.05, mat='neon', n=5, chiuso=False, forza=1.): # a glass tube, and the light it gives to what is near
    P = np.asarray(P, float); P = np.concatenate([P, P[:1]]) if chiuso else P; c.m(tubo(P, r, n, not chiuso), mat); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; m = max(2, int(l[-1] / .4)); q = (np.arange(m) + .5) / m * l[-1]; NEON.setdefault(c.nome, []).append(np.c_[[np.interp(q, l, P[:, k]) for k in range(3)] + [np.full(m, forza if mat == 'neon' else 0.)]].T if False else np.stack([np.interp(q, l, P[:, k]) for k in range(3)] + [np.full(m, forza if mat == 'neon' else 0.)], 1))
MATT = [('mattone1', .30), ('mattone2', .45), ('mattone3', .25)]; caso = np.random.default_rng(4)
def mattoni(c, dove, colonne, righe, passo): # glass bricks: dove(i, j) -> what takes a flat brick to its place
    q = np.array([-.5, -.33, .33, .5]) * passo * .93; X, Y = np.meshgrid(q, q); Z = np.where((np.abs(X) > passo * .4) | (np.abs(Y) > passo * .4), -.03, .05); V = np.stack([X, Y, Z], -1).reshape(-1, 3)
    for i in range(colonne):
        for j in range(righe): c.m((V, rete(3, 3)), MATT[int(np.searchsorted(np.cumsum([m[1] for m in MATT]), caso.random() * .999))][0], dove(i, j))
def bordi(c, O, N, y, r=.055, d=.0, mat='cromo'): modana(c, O, N, (0, 1, 0), [(d - .01, y - r), (d + r * .8, y - r * .75), (d + r * 1.15, y), (d + r * .8, y + r * .75), (d - .01, y + r)], mat)
# ================= A TOWER: x = where its middle is, R the radius of its round ends, D half of its straight part =================
def torre(c, x, R, D, alto, corona=True, colonne=7, n=11):
    o, m = stadio(R, D, n); O = np.c_[o[:, 0] + x, np.zeros(len(o)), o[:, 1]]; N = np.c_[m[:, 0], np.zeros(len(m)), m[:, 1]]; g = lambda P, mat: modana(c, O, N, (0, 1, 0), P, mat)
    g([(.17, 0), (.17, .13), (.10, .19)], 'cromo'); g([(.09, .19), (.09, .98)], 'panna'); [bordi(c, O, N, y, .05, .09) for y in (.40, .62, .84)]; g(smussa([(.09, .97), (.16, 1.0), (.16, 1.08), (.0, 1.16)], .03, 1), 'cromo'); g([(0, y) for y in np.linspace(1.15, alto - .28, 7)], 'acqua'); g(smussa([(0, alto - .29), (.12, alto - .25), (.12, alto - .12), (.02, alto - .06)], .03, 1), 'cromo')
    if corona:
        y = alto - .06; g(smussa([(.02, y), (.02, y + .74), (-.06, y + .84), (-.24, y + .84)], .06, 2), 'panna'); bordi(c, O, N, y + .24, .045, .02); bordi(c, O, N, y + .46, .045, .02); g(smussa([(-.24, y + .83), (-.24, y + 1.02), (-.52, y + 1.06)], .05, 1), 'acqua'); g(smussa([(-.52, y + 1.05), (-.52, y + 1.18), (-.80, y + 1.22)], .04, 1), 'cromo'); tappo(c, (o + (x, 0)) - m * .80, y + 1.21, 'acqua2'); c.m(giro(smussa([(.30, 0), (.30, .08), (.22, .14)], .03, 1), 16), 'cromo', lambda V: V + V3(x, y + 1.2, 0)); c.m(palla((x, y + 1.56, 0), .33, 18, 11), 'opale')
    else: tappo(c, (o + (x, 0)), alto - .06, 'panna')
    # the bricks round the front, in a chrome frame
    p = .355 if colonne > 1 else .40; k = p / R; righe = int((alto - 2.0) / p); y0 = 1.40 + p / 2; am = k * colonne / 2
    a = np.linspace(-am - .02, am + .02, 9); V = np.stack([np.c_[x + (R + .012) * np.sin(a), np.full(9, y), D + (R + .012) * np.cos(a)] for y in (y0 - p / 2 - .02, y0 + p * (righe - .5) + .02)]); c.m((V.reshape(-1, 3), rete(8, 1)), 'petrolio')
    mattoni(c, lambda i, j: (lambda V, a=(i - (colonne - 1) / 2) * k, y=y0 + j * p: np.stack([x + (R + .03 + V[:, 2]) * np.sin(a + V[:, 0] / R), y + V[:, 1], D + (R + .03 + V[:, 2]) * np.cos(a + V[:, 0] / R)], 1)), colonne, righe, p)
    for e in (-1, 1): b = e * (am + .045); c.m(tubo([(x + (R + .03) * math.sin(b), y0 - p / 2 - .06, D + (R + .03) * math.cos(b)), (x + (R + .03) * math.sin(b), y0 + p * (righe - .5) + .06, D + (R + .03) * math.cos(b))], .045, 6), 'cromo')
    for y in (y0 - p / 2 - .05, y0 + p * (righe - .5) + .05): c.m(tubo([(x + (R + .03) * math.sin(b), y, D + (R + .03) * math.cos(b)) for b in np.linspace(-am - .045, am + .045, 9)], .045, 6), 'cromo')
    return y0 + p * righe
# ================= THE LETTERS: round, of one line, as a glass-blower bends them; ours =================
def ar(cx, cy, rx, ry, a0, a1, n=12): a = np.radians(np.linspace(a0, a1, n)); return [(cx + rx * math.cos(q), cy + ry * math.sin(q)) for q in a]
LETT = dict(L=(.54, [[(0, 1), (0, .5), (0, .16)] + ar(.16, .16, .16, .16, 180, 270, 6) + [(.35, 0), (.54, 0)]]), A=(.74, [[(0, 0), (0, .3), (0, .62)] + ar(.37, .62, .37, .38, 180, 0, 16) + [(.74, .3), (.74, 0)], [(.17, .33), (.37, .33), (.57, .33)]]), V=(.78, [[(0, 1), (.16, .55), (.31, .12)] + ar(.39, .10, .085, .10, 195, 345, 7) + [(.47, .12), (.62, .55), (.78, 1)]]),
  G=(.76, [ar(.38, .62, .38, .38, 22, 180, 13) + [(0, .5)] + ar(.38, .38, .38, .38, 180, 360, 15) + [(.76, .47), (.62, .47), (.46, .47)]]), I=(.0, [[(0, 0), (0, .5), (0, 1)]]), O=(.76, [ar(.38, .62, .38, .38, 0, 180, 15) + ar(.38, .38, .38, .38, 180, 360, 15)]))
def fitto(P, passo, chiuso=False): P = np.asarray(P, float); P = np.concatenate([P, P[:1]]) if chiuso else P; l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; q = np.linspace(0, l[-1], max(3, int(l[-1] / passo) + 1)); P = np.stack([np.interp(q, l, P[:, k]) for k in range(P.shape[1])], 1); return P[:-1] if chiuso else P
def insegna(c, T, alto, y0, z, spazio=.37, w=.115):
    tot = sum(LETT[k][0] for k in T) + spazio * (len(T) - 1); x = -tot / 2; f = lambda Q, dz: np.c_[(Q[:, 0] + x) * alto, y0 + Q[:, 1] * alto, np.full(len(Q), z + dz)]
    for k in T:
        for P in LETT[k][1]:
            ch = k == 'O'; Q = fitto(P, .076, ch); q = np.concatenate([Q[-1:], Q, Q[:1]]) if ch else np.concatenate([2 * Q[:1] - Q[1:2], Q, 2 * Q[-1:] - Q[-2:-1]]); t = vN(q[2:] - q[:-2]); n = np.stack([-t[:, 1], t[:, 0]], 1)
            # the body of the letter: a soft cream band, with round ends
            a = np.linspace(-PI / 2, PI / 2, 5); s = np.stack([np.sin(a), np.cos(a)], 1); m = len(Q); r = np.full(m, w); G = Q
            if not ch: b = np.linspace(0, PI / 2, 5)[1:]; G = np.concatenate([[Q[0] - t[0] * w * math.sin(v) for v in b[::-1]], Q, [Q[-1] + t[-1] * w * math.sin(v) for v in b]]); r = np.concatenate([w * np.cos(b[::-1]), r, w * np.cos(b)]); n = np.concatenate([np.repeat(n[:1], 4, 0), n, np.repeat(n[-1:], 4, 0)]); m += 8
            else: G, r, n, m = np.concatenate([Q, Q[:1]]), np.full(m + 1, w), np.concatenate([n, n[:1]]), m + 1
            V = np.stack([np.concatenate([G + n * (r * u)[:, None], (-.02 + .062 * v * (r / w))[:, None]], 1) for u, v in s]); W = f(V.reshape(-1, 3)[:, :2], 0); W[:, 2] += V.reshape(-1, 3)[:, 2] * alto; c.m((W, rete(m - 1, 4)), 'lettera', giu=True)
            # the tube: it goes up one side of the band and comes back along the other
            d = w * .50
            if ch: [neon(c, f(Q + n[:len(Q)] * e * d, .066 * alto), .024 * alto, chiuso=True) for e in (1, -1)]
            else: nn = n[4:-4]; b = np.linspace(0, PI, 6)[1:-1]; L = np.concatenate([Q + nn * d, [Q[-1] + d * (nn[-1] * math.cos(v) + t[-1] * math.sin(v)) for v in b], (Q - nn * d)[::-1], [Q[0] + d * (-nn[0] * math.cos(v) - t[0] * math.sin(v)) for v in b]]); neon(c, f(L, .066 * alto), .024 * alto, chiuso=True)
        x += LETT[k][0] + spazio
# ================= THE GATE. x to the right of who arrives, z towards who arrives (turned round at the end: in the game x is the left of the road and z goes forward) =================
def ingresso():
    c = cosa('ingresso'); [torre(c, e * 13.3, 1.3, 1.0, 7.06) for e in (-1, 1)]
    for e in (-1, 1): # round windows on the side of the road
        for y in (2.3, 3.9, 5.5): d = lambda V: asse_(V, (-e, 0, 0), (e * 12.0, y, 0)); c.m(giro(smussa([(.36, -.02), (.52, -.02), (.52, .07), (.44, .11), (.36, .05)], .03, 1), 14), 'cromo', d); c.m(giro([(.38, .03), (.20, .07), (.01, .085)], 14), 'opale', d)
    XT = 12.25; xs = np.linspace(-XT, XT, 25); fr_ = lambda x: 1.35 + .62 * (1 - (x / XT) ** 2)
    spinto(c, xs, lambda x: [(-1.35, 7.0), (0, 7.0), (fr_(x) - .30, 7.0)], 'panna', True); spinto(c, xs, lambda x: smussa([(fr_(x) - .30, 7.0), (fr_(x) - .02, 7.02), (fr_(x) + .06, 7.14), (fr_(x) + .06, 7.24), (fr_(x) - .02, 7.32)], .05, 1), 'cromo', True); spinto(c, xs, lambda x: smussa([(fr_(x) - .02, 7.31), (fr_(x), 7.8), (fr_(x), 8.40), (fr_(x) - .10, 8.60), (fr_(x) - .34, 8.70), (0, 8.72), (-1.35, 8.70)], .10, 2), 'acqua', True); spinto(c, xs, lambda x: [(-1.35, 8.71), (-1.35, 7.8), (-1.35, 7.0)], 'acqua2', True)
    for y in (7.62, 7.86, 8.10): c.m(tubo([(x, y, fr_(x) + .015) for x in np.linspace(-XT, XT, 15)], .045, 5), 'cromo')
    for i, x in enumerate(np.linspace(-11.4, 11.4, 30)): c.lampada((x, 7.02, fr_(x) + .10), i % 2, (0, -.7, 1), .17)
    for i, x in enumerate(np.linspace(-10.4, 10.4, 11)): # cups of light under the beam
        for j, z in enumerate((-.75, .55)): n_ = 18 if abs(x) < 7 else 9; c.m(giro([(.30, 6.97), (.33, 6.915), (.40, 6.90), (.45, 6.935), (.46, 6.99)], n_), 'cromo', lambda V: V + V3(x, 0, z), giu=False); c.m(giro([(.31, 6.968), (.16, 6.945), (.01, 6.94)], n_), 'opale', lambda V: V + V3(x, 0, z), giu=True); c.luci.append([x, 6.84, z, (i + j) % 2, .24])
    for z in (-1.0, -.10, 1.16): c.m(tubo([(x, 6.99, z) for x in np.linspace(-XT, XT, 3)], .035, 6), 'cromo')
    # the sign: a long plate with round ends in front of the beam
    YC, H, L, Z = 8.78, 1.60, 8.05, 2.10; a = np.linspace(-PI / 2, PI / 2, 19); E = np.concatenate([np.c_[L + H * np.cos(a), YC + H * np.sin(a)], np.c_[-L - H * np.cos(a), YC - H * np.sin(a)]]); NE = np.concatenate([np.c_[np.cos(a), np.sin(a)], np.c_[-np.cos(a), -np.sin(a)]]); O = np.c_[E, np.zeros(len(E))]; N = np.c_[NE, np.zeros(len(E))]; g = lambda P, mat: modana(c, O, N, (0, 0, 1), P, mat)
    g(smussa([(-.30, Z - .30), (.02, Z - .28), (.10, Z - .16), (.10, Z + .26), (.03, Z + .36), (-.10, Z + .36), (-.13, Z + .24)], .05, 2), 'cromo'); g(smussa([(-.12, Z + .25), (-.30, Z + .22), (-.42, Z + .25)], .03, 1), 'corallo'); g(smussa([(-.41, Z + .24), (-.45, Z + .29), (-.49, Z + .24)], .02, 1), 'cromo')
    h, X = H - .48, np.concatenate([-L - (H - .48) * np.cos(np.linspace(0, PI / 2, 9))[:-1], np.linspace(-L, L, 53), L + (H - .48) * np.sin(np.linspace(0, PI / 2, 9))[1:]]); yy = np.sqrt(np.maximum(h * h - np.maximum(np.abs(X) - L, 0) ** 2, 1e-6)); t = np.linspace(-1, 1, 11); V = np.stack([np.repeat(X[None], 11, 0), YC + t[:, None] * yy, np.full((11, len(X)), Z + .24)], -1); c.m((V.reshape(-1, 3), rete(len(X) - 1, 10)), 'petrolio')
    Q = fitto(np.c_[E - NE * .27, np.full(len(E), Z + .27)], 5., True); P = np.c_[E - NE * .27, np.full(len(E), Z + .27)]; P = np.concatenate([P, P[:1]]); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; m = int(l[-1] / .58) // 2 * 2; q = np.arange(m) / m * l[-1]
    for i in range(m): c.lampada([np.interp(q[i], l, P[:, k]) for k in range(3)], i % 2, (0, 0, 1), .145)
    neon(c, fitto(np.c_[E - NE * .62, np.full(len(E), Z + .30)], .45, True), .034, 'neon2', 6, True); insegna(c, 'LAVAGGIO', 1.72, YC - .86, Z + .26)
    # the bath-tub on its step
    c.m(scatola((0, 9.35, -.15), (9.6, 1.5, 2.7), .25, 2), 'acqua'); c.m(scatola((0, 10.16, -.15), (9.2, .22, 2.6), .09, 2), 'panna'); c.m(scatola((0, 10.34, -.15), (8.6, .18, 2.3), .08, 2), 'cromo'); vasca(c, V3(0, 10.42, -.10))
def bagliore(): # 22 m x 5.5 m, from x -11 and y 6.0
    import OpenImageIO as oi; W, H = 384, 96; X, Y = np.meshgrid((np.arange(W) + .5) / W * 22 - 11, 6.03 + (np.arange(H) + .5) / H * 5.5); O = np.zeros((H, W, 3))
    for m, col in ((1, (1., .30, .22)), (0, (.20, .95, .80))):
        q = np.concatenate(NEON['ingresso']); q = q[(q[:, 3] > 0) == bool(m)]; a = np.zeros((H, W))
        for p in q: d = (X - p[0]) ** 2 + (Y - p[1]) ** 2; a += np.exp(-d / .16) * .42 + np.exp(-d / 1.3) * .055
        O += np.minimum(a, 1.4)[..., None] * np.array(col) * (.62 if m else .34)
    e = np.minimum(1, np.minimum(np.minimum(X + 11, 11 - X), np.minimum(Y - 6.03, 11.53 - Y)) / .8); O = np.clip(O * np.clip(e, 0, 1)[..., None] ** 1.5, 0, 1) ** (1 / 2.2); bf = oi.ImageBuf(oi.ImageSpec(W, H, 3, oi.FLOAT)); bf.set_pixels(oi.ROI(0, W, 0, H, 0, 1, 0, 3), np.ascontiguousarray(O[::-1], np.float32)); u8 = bf.copy('uint8'); u8.specmod().attribute('Compression', 'webp:88'); assert u8.write(os.path.join(OUT, 'insegna.webp'), 'uint8'), u8.geterror()
def vasca(c, o): # 7.6 m long; the brim 2.75 above the feet
    n = 44; f = np.linspace(0, TAU, n + 1); sp = lambda q, m: np.sign(q) * np.abs(q) ** m; G = lambda L: np.stack([np.c_[a * sp(np.sin(f), .86), np.full(n + 1, y) + .16 * (y / 2.75) ** 3 * np.sin(f) ** 2, b * sp(np.cos(f), .86)] for a, b, y in L]).reshape(-1, 3) + o
    A = np.array([(1.2, .45, .55), (2.0, .80, .57), (2.55, 1.04, .72), (2.95, 1.24, 1.05), (3.18, 1.36, 1.5), (3.34, 1.45, 2.0), (3.52, 1.55, 2.42), (3.66, 1.63, 2.62)]); s = np.linspace(0, 7, 14); A = np.stack([np.interp(s, range(8), A[:, k]) for k in range(3)], 1)
    for _ in range(2): A[1:-1] = (A[:-2] + 2 * A[1:-1] + A[2:]) / 4
    c.m((G(A), rete(n, len(A) - 1)), 'bianco'); r = np.radians(np.linspace(-90, 200, 8)); K = [(3.66 + .17 * math.cos(q) + .02, 1.63 + .17 * math.cos(q) + .02, 2.78 + .16 * math.sin(q)) for q in r]; c.m((G(K), rete(n, len(K) - 1)), 'bianco'); c.m((G([(3.50, 1.48, 2.74), (3.40, 1.38, 2.4), (3.2, 1.2, 1.9)]), rete(n, 2)), 'bianco'); c.m((G([(3.29, 1.42, 1.66), (3.33, 1.46, 1.72), (3.33, 1.46, 1.84), (3.33, 1.44, 1.90)]), rete(n, 3)), 'corallo')
    for ex in (1, -1):
        for ez in (1, -1): # a golden foot: a scroll, a claw round a ball
            p = o + V3(ex * 2.15, 0, ez * .82); d = V3(ex * .55, 0, ez * .84); q = lambda h, k: p + V3(0, h, 0) + d * k; c.m(tubo(fitto(np.array([q(1.05, .28), q(.86, .50), q(.62, .56), q(.42, .40), q(.30, .22), q(.22, .30), q(.20, .42)]), .09), [.20, .20, .19, .18, .17, .16, .16, .15, .15, .14, .14, .13, .13, .12][:len(fitto(np.array([q(1.05, .28), q(.86, .50), q(.62, .56), q(.42, .40), q(.30, .22), q(.22, .30), q(.20, .42)]), .09))] if False else .15, 9), 'oro'); c.m(palla(q(.17, .30), (.23, .17, .23), 10, 6), 'oro'); c.m(palla(q(.95, .36), (.30, .24, .16), 9, 6), 'oro')
    # the tap: a swan's neck and two handles
    P = np.array([(3.25, 2.75, -.95), (3.25, 3.5, -.95), (3.18, 3.95, -.90), (2.92, 4.16, -.78), (2.62, 4.08, -.64), (2.50, 3.80, -.58)]); s = np.linspace(0, 5, 19); P = np.stack([np.interp(s, range(6), P[:, k]) for k in range(3)], 1)
    for _ in range(3): P[1:-1] = (P[:-2] + 2 * P[1:-1] + P[2:]) / 4
    c.m(tubo(P + o, .11, 10), 'oro'); c.m(palla(P[0] + o + V3(0, .05, 0), (.22, .16, .22), 12, 7), 'oro')
    for dx, dz in ((.12, .42), (-.40, -.20)): q = o + V3(3.25 + dx, 2.98, -.95 + dz); c.m(tubo([q - V3(0, .22, 0), q + V3(0, .22, 0)], .06, 8), 'oro'); [c.m(tubo([q + V3(0, .22, 0) - V3(*u) * .20, q + V3(0, .22, 0) + V3(*u) * .20], .05, 7), 'bianco') for u in ((1, 0, 0), (0, 0, 1))]
# ================= THE THREE ARCHES WITH THE RAIL =================
def trave(c, y0, y1, XT=13.0, d=.62): # a slim beam with two lines of neon
    xs = np.linspace(-XT, XT, 21); f = lambda x: d + .22 * (1 - (x / XT) ** 2); spinto(c, xs, lambda x: smussa([(-d, y0), (0, y0), (f(x) - .04, y0), (f(x), y0 + .05)], .03, 1), 'panna', True); spinto(c, xs, lambda x: smussa([(f(x), y0 + .04), (f(x) + .02, y0 + .12), (f(x) + .02, y1 - .13), (f(x), y1 - .05)], .03, 1), 'petrolio', True); spinto(c, xs, lambda x: smussa([(f(x) + .01, y1 - .10), (f(x) + .07, y1 - .06), (f(x) + .05, y1), (f(x) - .1, y1 + .02), (-d, y1 + .02)], .03, 1), 'cromo', True); spinto(c, xs, lambda x: [(-d, y1 + .02), (-d, y0)], 'acqua2', True)
    for h, m, r in ((y0 + .15, 'neon', .042), (y1 - .16, 'neon2', .030)): neon(c, [(x, h, f(x) + .07) for x in np.linspace(-11.9, 11.9, 25)], r, m, 6, forza=.8)
    return f
def arco():
    c = cosa('arco'); [torre(c, e * 12.98, .64, .50, 7.0, False, 1, 7) for e in (-1, 1)]; f = trave(c, 6.96, 7.40)
    c.m(scatola((0, 6.86, 0), (25.0, .06, .34), .02), 'cromo'); c.m(scatola((0, 6.74, 0), (25.0, .20, .07), .0), 'acciaio'); c.m(scatola((0, 6.62, 0), (25.0, .06, .34), .02), 'cromo') # the rail
    for i, x in enumerate(np.linspace(-11.4, 11.4, 20)): c.lampada((x, 6.94, f(x) - .16), i % 2, (0, -1, .3), .13)
    for e in (-1, 1): c.m(scatola((e * 12.2, 6.74, 0), (.22, .46, .52), .05, 2), 'gomma')
def carrello(): # it rolls along the rail and carries the brush: the axis is x = z = 0, the ground y = 0
    c = cosa('carrello'); c.m(tubo([(0, 5.95, 0), (0, 6.50, 0)], .15, 14), 'cromo'); c.m(giro(smussa([(.16, 6.10), (.62, 6.10), (.92, 6.16), (1.0, 6.26), (.92, 6.36), (.50, 6.46), (.16, 6.50)], .05, 2), 32), 'panna'); c.m(giro(smussa([(.98, 6.20), (1.06, 6.22), (1.06, 6.30), (.98, 6.32)], .02, 1), 32), 'cromo')
    for z in (-.27, .27): c.m(scatola((0, 6.68, z), (1.15, .50, .07), .03, 2), 'acqua'); [c.m(giro(smussa([(.01, -.05), (.16, -.05), (.16, .05), (.01, .05)], .02, 1), 14), 'gomma', lambda V: asse_(V, (0, 0, 1), (x, 6.70, z * .55))) or c.m(giro(smussa([(.01, .0), (.09, .0), (.09, .05), (.01, .07)], .015, 1), 12), 'oro', lambda V: asse_(V, (0, 0, 1 if z > 0 else -1), (x, 6.70, z + (.03 if z > 0 else -.03)))) for x in (-.38, .38)]
    c.m(scatola((0, 6.44, 0), (.70, .12, .62), .03, 2), 'acciaio')
# ================= THE LOW GATE THAT RINSES =================
def risciacquo():
    c = cosa('risciacquo'); [torre(c, e * 12.98, .64, .50, 7.0, False, 1, 7) for e in (-1, 1)]; y = 7.30; c.m(tubo([(x, y, 0) for x in np.linspace(-13.0, 13.0, 9)], .27, 18), 'cromo')
    for x in np.linspace(-12.2, 12.2, 9): c.m(giro([(.26, -.11), (.38, -.10), (.38, .10), (.26, .11)], 12), 'oro', lambda V: asse_(V, (1, 0, 0), (x, y, 0)))
    for x in (-12.98, 12.98): c.m(giro(smussa([(.42, 6.90), (.42, 7.02), (.30, 7.10), (.30, 7.3)], .04, 1), 20), 'cromo', lambda V: V + V3(x, 0, 0)); c.m(palla((x, y, 0), (.40, .36, .40), 18, 11), 'acqua')
    for x in np.linspace(-11.7, 11.7, 30): c.m(giro([(.01, 6.80), (.055, 6.80), (.10, 6.88), (.055, 6.95), (.055, 7.06)], 5), 'oro', lambda V: V + V3(x, 0, 0))
    for z, m, r in ((.42, 'neon2', .045),): neon(c, [(x, 7.30, z) for x in np.linspace(-11.8, 11.8, 21)], r, m, 6); [c.m(tubo([(x, 7.30, .26), (x, 7.30, .42)], .02, 5), 'acciaio') for x in np.linspace(-11.2, 11.2, 9)]
    c.m(giro(smussa([(.44, -.05), (.54, -.05), (.54, .05), (.44, .05)], .04, 2), 24), 'corallo', lambda V: asse_(V, (0, 0, 1), (0, 7.62, .52))); [c.m(tubo([V3(0, 7.62, .52) - V3(math.cos(a), math.sin(a), 0) * .47, V3(0, 7.62, .52) + V3(math.cos(a), math.sin(a), 0) * .47], .035, 6), 'corallo') for a in (.5, .5 + PI / 2)]; c.m(tubo([(0, 7.62, .0), (0, 7.62, .60)], .06, 8), 'oro')
# ================= THE CANNON OF FOAM AND THE BLOWER: these are already in the frame of the game, and look along +x =================
MO = {} # where things come out: mouths, and what is tied there
def cannone():
    c = cosa('cannone'); c.gia = True; c.m(giro(smussa([(.01, 0), (.78, 0), (.78, .10), (.66, .18), (.40, .24), (.30, .40), (.30, .62)], .05, 1), 20), 'panna'); c.m(giro([(.74, .06), (.84, .07), (.84, .13), (.74, .14)], 20), 'cromo'); c.m(palla((0, 1.12, 0), .62, 20, 12), 'acqua'); d = vN(V3(1, .62, 0)); o = V3(0, 1.12, 0); g = lambda V: asse_(V, d, o)
    c.m(giro([(.60, -.05), (.66, -.04), (.66, .04), (.60, .05)], 20), 'cromo', g); P = np.array([(.34, .48), (.30, .60), (.24, .74), (.215, .92), (.225, 1.08), (.27, 1.24), (.36, 1.38), (.50, 1.50), (.66, 1.58)]); c.m(giro(P, 20), 'panna', g); c.m(giro(smussa([(.64, 1.55), (.71, 1.58), (.71, 1.64), (.62, 1.65), (.58, 1.60)], .025, 1), 20), 'cromo', g); c.m(giro([(.60, 1.59), (.44, 1.48), (.30, 1.32), (.17, 1.05), (.01, .95)], 20), 'corallo', g); c.m(giro([(.24, .70), (.31, .72), (.31, .79), (.23, .81)], 18), 'oro', g)
    t = np.linspace(0, 1, 15); c.m(tubo(np.c_[-.55 - .55 * np.sin(t * PI) - .1 * t, 1.05 * (1 - t) ** 1.2 + .09, .20 * np.sin(t * TAU)], .085, 8), 'gomma'); q = V3(-.10, 1.62, .0); c.m(tubo([q, q + V3(0, .26, 0)], .045, 7), 'oro'); w = lambda V: asse_(V, vN(V3(-.5, .35, 0)), q + V3(0, .36, 0)); c.m(giro(smussa([(.01, -.05), (.20, -.05), (.20, .05), (.17, .06)], .02, 1), 20), 'oro', w); c.m(giro([(.17, .045), (.01, .05)], 20), 'quadrante', w)
    c.m(giro(smussa([(.20, -.025), (.255, -.025), (.255, .025), (.20, .025)], .02, 1), 18), 'corallo', lambda V: asse_(V, (0, 0, 1), (0, 1.12, .82))); c.m(tubo([(0, 1.12, .55), (0, 1.12, .86)], .04, 7), 'oro'); c.m(tubo([(-.22, 1.12, .82), (.22, 1.12, .82)], .022, 5), 'corallo'); MO['cannone'] = dict(bocca=(o + d * 1.62).round(3).tolist(), verso=d.round(4).tolist())
def soffione():
    c = cosa('soffione'); c.gia = True; d = vN(V3(1, .06, .30)); o = V3(0, 2.62, 0); g = lambda V: asse_(V, d, o); c.m(giro(smussa([(.01, 0), (1.15, 0), (1.15, .12), (1.0, .20), (.40, .27), (.01, .27)], .06, 1), 22), 'panna'); c.m(giro(smussa([(1.12, .05), (1.22, .06), (1.22, .14), (1.12, .15)], .02, 1), 30), 'cromo')
    h = np.linspace(.20, 1.30, 8); a = np.linspace(0, TAU, 21); r = np.interp(h, [.20, .5, .95, 1.30], [.74, .46, .40, .52]); V = np.stack([np.c_[r_ * 1.25 * np.sin(a), y + (.16 * np.cos(a) ** 2 * (y > 1.2)), r_ * .66 * np.cos(a)] for r_, y in zip(r, h)]).reshape(-1, 3); c.m((V, rete(20, 7)), 'acqua', lambda V: gira(V, ay=-.29))
    P = np.array([(.02, -1.62), (.26, -1.58), (.55, -1.42), (.86, -1.12), (1.13, -.72), (1.33, -.20), (1.42, .35), (1.43, .82)]); s = np.linspace(0, 7, 15); P = np.stack([np.interp(s, range(8), P[:, k]) for k in range(2)], 1)
    for _ in range(2): P[1:-1] = (P[:-2] + 2 * P[1:-1] + P[2:]) / 4
    c.m(giro(P, 28), 'acqua', g); q = np.radians(np.linspace(-60, 190, 7)); c.m(giro([(1.36 + .15 * math.cos(v), .92 + .15 * math.sin(v)) for v in q], 28), 'cromo', g); c.m(giro([(1.24, .92), (1.16, .55), (1.13, .1), (1.10, -.4), (.8, -.7), (.01, -.75)], 26), 'panna', g)
    for y in (-.62, .02): R = np.interp(y, P[:, 1], P[:, 0]); c.m(giro(smussa([(R - .02, y - .05), (R + .05, y - .04), (R + .05, y + .04), (R - .02, y + .05)], .0, 1), 24), 'cromo', g)
    for r_ in (.34, .66, .98): t = np.linspace(0, TAU, 19); c.m(tubo(g(np.c_[r_ * np.sin(t), np.full(19, .86), r_ * np.cos(t)]), .024, 4, False), 'cromo')
    for i in range(10): t = i / 10 * TAU; c.m(tubo(g(np.array([(.12 * math.sin(t), .86, .12 * math.cos(t)), (1.26 * math.sin(t), .88, 1.26 * math.cos(t))])), .022, 5, False), 'cromo')
    c.m(giro(smussa([(.15, .82), (.15, .92), (.08, .97), (.01, .98)], .03, 1), 14), 'oro', g); K = [g(np.array([[.66 * math.sin(t), .90, .66 * math.cos(t)]]))[0] for t in (.0, TAU / 3, 2 * TAU / 3)]; [c.m(palla(p, .055, 8, 5), 'oro') for p in K]
    for i in range(18): t = (i + .5) / 18 * TAU; p, p1 = g(np.array([[1.36 * math.sin(t), 1.10, 1.36 * math.cos(t)], [1.36 * math.sin(t), 0, 1.36 * math.cos(t)]])); c.lampada(p, i % 2, p - p1, .10)
    MO['soffione'] = dict(bocca=(o + d * 1.05).round(3).tolist(), verso=d.round(4).tolist(), nastri=[p.round(3).tolist() for p in K], ventola=(o + d * .30).round(3).tolist())
def ventola(): # it turns round its own x: hub at the origin
    c = cosa('ventola'); c.gia = True; g = lambda V: asse_(V, (1, 0, 0), (0, 0, 0)); c.m(giro(smussa([(.01, -.16), (.24, -.16), (.26, .0), (.20, .18), (.09, .30), (.01, .33)], .05, 2), 20), 'cromo', g)
    for i in range(6): # curved blades
        t = i / 6 * TAU; u, v = np.meshgrid(np.linspace(0, 1, 7), np.linspace(-.5, .5, 5)); r = .20 + .86 * u; w = (.26 + .34 * np.sin(np.clip(u * 1.05, 0, 1) * PI * .72)) * np.where(u > .85, np.sqrt(np.maximum(.05, 1 - ((u - .85) / .15) ** 2 * .75)), 1); inc = 1.0 - .62 * u; b = v * w / r * math.cos(.5); x = v * w * np.sin(inc) * 1.0 + .05 * (1 - 4 * v * v); an = t + b * 1.25 + .35 * u * u; V = np.stack([x, r * np.cos(an), r * np.sin(an)], -1); F = rete(6, 4)
        for e in (0, 1): c.m(((V + (V3(-.016, 0, 0) if e else 0)).reshape(-1, 3), F), 'corallo' if i % 2 else 'panna', giu=bool(e))
# ================= FROM THE SHAPES TO THE GAME =================
C_ = B_[B_.index('# ================= FROM THE SHAPES TO THE GAME'):B_.index('FATTI = {}')]
for a_, b_ in (("(1.6 if k == 'vetro' else 0)", "0"), ("q = B[B[:, 3] == fase][:, :3]", "q = B[:, :3] if fase == 0 else (np.concatenate(NEON[c.nome]) if c.nome in NEON else np.zeros((0, 4))); pe = 1. if fase == 0 else q[:, 3] * .30; q = q[:, :3]"), ("(np.clip(co_ * .85 + .15, 0, 1) / (r2 + .10) * np.exp(-r2 / 14))", "(np.clip(co_ * .80 + .20, 0, 1) / (r2 + (.10 if fase == 0 else .05)) * np.exp(-r2 / 12) * pe)")):
    if a_ in C_: C_ = C_.replace(a_, b_)
    else: assert 'vetro' in a_, a_
exec(C_); FATTI = {}
for f in (ingresso, arco, carrello, risciacquo, cannone, soffione, ventola):
    if SOLO and f.__name__ not in SOLO: continue
    f(); c = COSE[f.__name__]
    if f is ingresso: bagliore()
    if not getattr(c, 'gia', False): # half a turn: from who arrives to who goes
        c.V = [V * (-1, 1, -1) for V in c.V]; c.luci = [[-q[0], q[1], -q[2], *q[3:]] for q in c.luci]
        if c.nome in NEON: NEON[c.nome] = [q * (-1, 1, -1, 1) for q in NEON[c.nome]]
    o = monta(c); FATTI[c.nome] = scrivi(c, o, c.nome not in ('carrello', 'ventola')); o.name = 'fatto_' + c.nome
FATTI['mate'] = [[*[int(MATE[k][0][i:i + 2], 16) for i in (1, 3, 5)], MATE[k][3], round(MATE[k][1] * 255), round(MATE[k][2] * 255)] for k in NOMI]; FATTI['bocche'] = MO; json.dump(FATTI, open(os.path.join(OUT, 'lavaggio.json'), 'w'), separators=(',', ':')); dice('scritto', os.path.getsize(os.path.join(OUT, 'lavaggio.json')) // 1024, 'KB', round(time.time() - t0), 's')
if 'foto' in OPZ: # a look at one piece, with the lights of the night
    for k in NOMI:
        b = next(q for q in MAT[k].node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); b.inputs['Emission Strength'].default_value = {'mattone1': 1.3, 'mattone2': 1., 'mattone3': .8, 'opale': 2., 'neon': 6., 'neon2': 4., 'quadrante': .5}.get(k, 0)
    fo = next(q for q in w.node_tree.nodes if q.type == 'BACKGROUND'); fo.inputs[0].default_value = (.035, .05, .13, 1); fo.inputs[1].default_value = 1.4; n_ = OPZ.get('pezzo', 'ingresso'); o = bpy.data.objects['fatto_' + n_]
    for q in sc.objects: q.hide_render = q is not o
    for q in COSE[n_].luci: l = bpy.data.lights.new('l', 'POINT'); l.energy = 9; l.color = (1, .62, .30); l.shadow_soft_size = .08; a = bpy.data.objects.new('l', l); a.location = V3(*q[:3]) * (1, 1, 1); sc.collection.objects.link(a)
    s = bpy.data.lights.new('s', 'SUN'); s.energy = .5; s.color = (.6, .7, 1.); a = bpy.data.objects.new('s', s); a.rotation_euler = (2.2, .4, 0); sc.collection.objects.link(a); ca = bpy.data.objects.new('ca', bpy.data.cameras.new('ca')); sc.collection.objects.link(ca); sc.camera = ca; from mathutils import Matrix, Vector
    da, ve = [Vector([float(v) for v in OPZ[k].split(',')]) for k in ('da', 'a')]; z = (da - ve).normalized(); x = Vector((0, 1, 0)).cross(z).normalized(); y = z.cross(x); M = Matrix((x, y, z)).transposed().to_4x4(); M.translation = da; ca.matrix_world = M; ca.data.lens = float(OPZ.get('lente', 35)); r = sc.render; r.resolution_x, r.resolution_y = [int(v) for v in OPZ.get('lato', '900x900').split('x')]; sc.cycles.samples = 48; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'AgX'; r.filepath = OPZ['foto']; bpy.ops.render.render(write_still=True); dice('foto', round(time.time() - t0), 's')
