# The arena of the eggs (game/arena.js): a town of neon in the shape of a birthday cake with two layers, a great candle in the middle, white little towers with dark blue roofs all round.
# The way through it is via.json (via.py). Everything is built here, lit by its neon and by a violet sky with Cycles (one colour of light for every vertex) and written for the game.
#   python arena.py out.bin [samples] [picture prefix]
import bpy, numpy as np, json, math, sys, os, struct
QUI = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/arena.bin'; CAMP = int(sys.argv[2]) if len(sys.argv) > 2 else 96; FOTO = sys.argv[3] if len(sys.argv) > 3 else ''
D = np.array(json.load(open(QUI + '/via.json')), float); LA, ORLO, ATT = 1600, 1350.8, 1478.8; CX, CZ = 239.25, -13.32; R1, R2, RC = 120., 66., 15.; Y1, Y2 = 13., 26.; HW = 12.9
Xs, Zs, Hs, Ys = -D[:, 1], D[:, 2] - 60, D[:, 3], D[:, 4]; Ys[-1] = Ys[0]
def via(s): s = np.asarray(s, float) % LA; i = np.minimum((s / 4).astype(int), 399); t = s / 4 - i; f = lambda A: A[i] * (1 - t) + A[i + 1] * t; return f(Xs), f(Zs), f(Hs), f(Ys)
def su(s, u, y=0.): # the point u metres to the left of the way, at height y over it
    x, z, h, q = via(s); return np.stack(np.broadcast_arrays(x + np.cos(h) * u, q + y, z - np.sin(h) * u), -1)
def polo(r, a, y): return np.stack(np.broadcast_arrays(CX + r * np.cos(a), np.asarray(y, float), CZ + r * np.sin(a)), -1)
raggio = lambda P: np.hypot(P[..., 0] - CX, P[..., 2] - CZ)
SS = np.arange(0, LA, 2.); _x, _z, _h, _y = via(SS); PT = np.stack([_x, _z], 1)
def dove(P, a=0, b=LA): # how far from the way (only the metres from a to b) every point is, and at which metre
    Q = P[..., [0, 2]].reshape(-1, 2); k = (SS >= a) & (SS <= b); W = PT[k]; o = np.empty(len(Q)); m = np.empty(len(Q))
    for i in range(0, len(Q), 4000): d = np.hypot(Q[i:i + 4000, None, 0] - W[None, :, 0], Q[i:i + 4000, None, 1] - W[None, :, 1]); j = d.argmin(1); o[i:i + 4000] = d[np.arange(len(j)), j]; m[i:i + 4000] = SS[k][j]
    return o.reshape(P.shape[:-1]), m.reshape(P.shape[:-1])
# materials: 0 asphalt, 1 white wall with windows, 2 blue roof, 3 glossy icing, 4 neon (its own light), 5 paving, 6 the inside of the cake, 7 arcade, 8 plain porcelain, 9 wax with stripes
ASF, MURO, TETTO, GLASSA, NEON, PIAZZA, SPUGNA, ARCATA, PORC, CERA, INSEGNA = range(11); CEL, MAG, ORO, VIO, ROSA, PANNA = (.16, .78, 1.), (1., .13, .62), (1., .62, .16), (.46, .26, 1.), (1., .45, .72), (.96, .90, .84)
class Rete:
    def __init__(s): s.V, s.N, s.U, s.M, s.C, s.F, s.n = [], [], [], [], [], [], 0
    def pz(s, m, V, uv=None, c=(1, 1, 1), giro=False, via=None): # a sheet of points (a, b, 3); via: True where a little square is not wanted
        V = np.asarray(V, float); a, b = V.shape[:2]; du = np.gradient(V, axis=0); dv = np.gradient(V, axis=1); N = np.cross(du, dv); l = np.linalg.norm(N, axis=-1, keepdims=True); N = np.where(l > 1e-9, N / np.maximum(l, 1e-9), 0)
        if giro: N = -N
        if uv is None: uv = np.stack([np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(V[:, b // 2], axis=0), axis=1))])[:, None] * np.ones((1, b)), np.concatenate([np.zeros((a, 1)), np.cumsum(np.linalg.norm(np.diff(V, axis=1), axis=2), axis=1)], 1)], -1)
        i, j = np.meshgrid(np.arange(a - 1), np.arange(b - 1), indexing='ij'); ok = np.ones(i.shape, bool) if via is None else ~via; i, j = i[ok], j[ok]; o = s.n + i * b + j; q = np.stack([o, o + b, o + b + 1, o + 1], 1); q = q[:, ::-1] if giro else q
        s.V.append(V.reshape(-1, 3)); s.N.append(N.reshape(-1, 3)); s.U.append(np.asarray(uv, float).reshape(-1, 2)); s.M.append(np.full(a * b, m)); s.C.append(np.broadcast_to(np.asarray(c, float), (a, b, 3)).reshape(-1, 3)); s.F.append(q); s.n += a * b
    def scatola(s, m, x, y0, z, lx, ly, lz, g=0., c=(1, 1, 1), sopra=True, nv=2, nu=2): # a box standing on y0, turned by g
        C, S = math.cos(g), math.sin(g); P = lambda a, y, b: np.stack(np.broadcast_arrays(x + a * C + b * S, y, z - a * S + b * C), -1); h = np.linspace(y0, y0 + ly, nv)
        for (ax, az, bx, bz) in [(-1, 1, 1, 1), (1, 1, 1, -1), (1, -1, -1, -1), (-1, -1, -1, 1)]:
            t = np.linspace(0, 1, nu)[:, None]; a, b = (ax + (bx - ax) * t) * lx / 2, (az + (bz - az) * t) * lz / 2; L = lx if az == bz else lz; s.pz(m, P(a, h[None], b), np.stack(np.broadcast_arrays(t * round(L / 2.7), (h[None] - y0) / ly * round(ly / 3.4)), -1) if m == MURO else np.stack(np.broadcast_arrays(t * L - L / 2, h[None] - y0), -1), c)
        if sopra: t = np.linspace(-.5, .5, nu); s.pz(m if sopra is True else sopra, P(t[:, None] * lx, y0 + ly, -t[None] * lz), None, c)
    def giro(s, m, x, z, prof, n=16, c=(1, 1, 1), a0=0., a1=2 * math.pi, flip=False, uv=None): # a turned shape: prof = [(r, y)…]
        A = np.linspace(a0, a1, n + 1); R, Y = np.array(prof, float).T; V = np.stack(np.broadcast_arrays(x + R[None] * np.cos(A)[:, None], Y[None], z + R[None] * np.sin(A)[:, None]), -1); l = np.concatenate([[0], np.cumsum(np.hypot(np.diff(R), np.diff(Y)))]); s.pz(m, V, np.stack(np.broadcast_arrays(A[:, None] * R.max(), l[None]), -1), c, giro=not flip)
    def fine(s): return [np.concatenate(q) for q in (s.V, s.N, s.U, s.M, s.C, s.F)]
A = Rete(); H = Rete(); rng = np.random.default_rng(7)
def alone(V, c, chiuso=False): # V: (points along, 3 across: rim, middle, rim)
    V = np.asarray(V, float); H.pz(0, V, np.stack(np.broadcast_arrays(np.zeros((len(V), 1)), np.array([-1., 0, 1])[None]), -1), c)
def tratto(a, b): return np.arange(a, b + .1, 4.) if b % 4 < .1 else np.append(np.arange(a, b, 4.), b)
# ---------- the road, its two rims with the line of light ----------
UU = np.array([-12.9, -12.3, -11.2, -9.4, -7, -3.6, 0, 3.6, 7, 9.4, 11.2, 12.3, 12.9]); GAP = (ORLO, ATT)
for a, b in [(0, 760), (760, ORLO), (ATT, 1600)]:
    s = tratto(a, b); _hh = via(s)[2]; A.pz(ASF, su(s[:, None], UU[None]), np.stack(np.broadcast_arrays(s[:, None], UU[None]), -1), np.stack([np.sin(_hh) * .5 + .5, np.cos(_hh) * .5 + .5, _hh * 0], -1)[:, None], giro=False)
    for e, c in [(-1, MAG), (1, CEL)]:
        P = lambda pr: su(s[:, None], e * np.array([p[0] for p in pr])[None], np.array([p[1] for p in pr])[None]); g = e > 0
        A.pz(PORC, P([(12.9, 0), (12.98, .55)]), None, (.5, .48, .62), giro=g); A.pz(NEON, P([(12.98, .55), (13.06, .86), (13.3, .92)]), None, c, giro=g); A.pz(PORC, P([(13.3, .92), (13.9, .9), (14.05, .7), (14.05, -.12)]), None, (.55, .52, .68), giro=g); alone(P([(13.02, -.55), (13.10, .74), (13.02, 2.1)]), c)
# the bars of light that stand along both rims, one every 20 metres, light blue and magenta by turns
BARRE = []
for k in range(80):
    s0 = 10 + 20 * k
    if ORLO - 6 < s0 < ATT + 2: continue
    for e in (-1, 1):
        c = CEL if (k + (e > 0)) % 2 else MAG; x, z, h, y = [float(q) for q in via(s0)]; q = su(s0, e * 13.72); alto = 5.2; A.scatola(PORC, q[0], y + .86, q[2], .62, .34, .62, h, (.4, .38, .55)); A.scatola(NEON, q[0], y + 1.2, q[2], .30, alto, .30, h, c, sopra=False); A.scatola(PORC, q[0], y + 1.2 + alto, q[2], .50, .30, .50, h, (.4, .38, .55)); BARRE.append([s0, e])
        for g in (h, h + math.pi / 2): d = np.array([math.cos(g), 0, -math.sin(g)]); alone(np.stack([np.stack([[q[0], y + v, q[2]] + d * w * f for w in (-1.15, 0, 1.15)]) for v, f in ((.9, .25), (1.5, .9), (2.6, 1), (5.0, 1), (6.1, .9), (6.8, .25))]), c)
# the edge of the great jump: the face under it, and a line of light across
for q, y, w in [(ORLO, 0, 0)]:
    t = np.linspace(-13.9, 13.9, 9); V = np.stack([su(np.full(9, q), t, 0), su(np.full(9, q), t, -2.6)], 1); A.pz(PORC, V, None, (.6, .55, .75)); V = np.stack([su(np.full(9, q - .5), t, .03), su(np.full(9, q), t, .03), su(np.full(9, q), t, -.35)], 1); A.pz(NEON, V, None, ORO)
# ---------- pavements at the sides of the ring ----------
for a, b in [(0, 800), (ATT - 60, 1600)]:
    s = tratto(a, b)
    for e in (-1, 1):
        W = np.array([14.05, 15.2, 17, 19.6, 23, 27.5]); V = su(s[:, None], e * W[None]); V[..., 1] = -.03; k = raggio(V) < R1 - 1; A.pz(PIAZZA, V, np.stack(np.broadcast_arrays(s[:, None], e * W[None]), -1), (.72, .66, .84), giro=e > 0, via=(k[:-1, :-1] & k[1:, 1:]))
# ---------- the ground of the town ----------
rr = np.concatenate([np.arange(118, 262, 6.), np.arange(262, 420, 14.), [440, 480, 540, 620]]); aa = np.linspace(0, 2 * math.pi, 241); V = polo(rr[None], aa[:, None], -.13); d, _ = dove(V); c = (V[:-1, :-1] + V[1:, 1:]) / 2; dc, mc = dove(c); A.pz(PIAZZA, V, np.stack([V[..., 0], V[..., 2]], -1), (.60, .55, .74), giro=True, via=(dc < 8) & ~((mc > ORLO) & (mc < ATT + 9)))
# ---------- the cake ----------
def corridoio(P, a, b, w): d, m = dove(P, a, b); return d < w
def parete(R, y0, y1, nb, buco, col, luce, ap=0): # a wall with arcades, half columns, icing that runs down from the rim and a line of light under it
    n = nb * 6; aw = np.linspace(0, 2 * math.pi, n + 1); ys = np.linspace(y0, y1, 6); V = polo(R, aw[:, None], ys[None]); m = polo(R, (aw[:-1] + aw[1:]) / 2, y0); k = buco(m)[:, None]
    A.pz(ARCATA, V, np.stack(np.broadcast_arrays(aw[:, None] / (2 * math.pi) * nb, (ys[None] - y0) / (y1 - y0)), -1), col, giro=True, via=np.broadcast_to(k, (n, 5)))
    for i in range(nb):
        a = 2 * math.pi * i / nb; p = polo(R, a, y0)
        if buco(p[None])[0]: continue
        A.giro(PORC, p[0], p[2], [(.95, y0), (.95, y0 + .8), (.62, y0 + 1.1), (.58, y1 - 2.4), (.95, y1 - 2.0)], 8, (.95, .9, .98), a - 1.7, a + 1.7)
    q = np.arange(n * 2 + 1) / (n * 2) * 2 * math.pi; f = q * nb; goc = .9 + 1.5 * (.5 + .5 * np.sin(f)) ** 3 + 1.1 * (.5 + .5 * np.sin(f * 1.618 + 1)) ** 5 + .5 * np.sin(f * .37) ** 2; pr = [(-.9, .10, 0), (.2, .42, 0), (.95, .30, 0), (1.32, -.25, 0), (1.3, -.8, .35), (1.12, -.9, .85), (.55, -.9, 1)]
    V = np.stack([polo(R + p[0], q, y1 + p[1] - p[2] * goc) for p in pr], 1); m = polo(R, (q[:-1] + q[1:]) / 2, y0); k = buco(m, 1)[:, None]; A.pz(GLASSA, V, np.stack(np.broadcast_arrays(q[:, None] * R, np.arange(7)[None]), -1), luce, giro=False, via=np.broadcast_to(k, (n * 2, 6)))
    Q_ = np.stack([polo(R + .3, q[::2], y1 - 4.6), polo(R + .4, q[::2], y1 - 3.42), polo(R + .3, q[::2], y1 - 2.2)], 1); kb = buco(polo(R, (q[::2][:-1] + q[::2][1:]) / 2, y0)); [alone(Q_[i:i + 2], CEL if ap else MAG) for i in range(n) if not kb[i]]; V = np.stack([polo(R + .16, q[::2], y1 - 3.55), polo(R + .34, q[::2], y1 - 3.42), polo(R + .16, q[::2], y1 - 3.29)], 1); A.pz(NEON, V, None, CEL if ap else MAG, giro=True, via=np.broadcast_to(buco(polo(R, (q[::2][:-1] + q[::2][1:]) / 2, y0))[:, None], (n, 2)))
b1 = lambda P, k=0: corridoio(P, 780, 936, 14.6 + .8 * k); b2 = lambda P, k=0: corridoio(P, 1070, 1204, 14.4 + .8 * k) | (corridoio(P, 1318, ORLO, 14.6) if k else False)
parete(R1, -.1, Y1, 60, b1, (.95, .88, .92), (1., .50, .74)); parete(R2, Y1, Y2, 34, b2, (.90, .88, 1.), (.55, .42, 1.), 1)
def piano(r0, r1, nr, na, y, a, b, w, col, solo): # the top of a layer, without the squares where the way goes
    V = polo(np.linspace(r0, r1, nr)[None], np.linspace(0, 2 * math.pi, na + 1)[:, None], y - .1); c = (V[:-1, :-1] + V[1:, 1:] + V[1:, :-1] + V[:-1, 1:]) / 4; d, m = dove(c, a, b); q = np.interp(m, SS, _y); A.pz(PIAZZA, V, np.stack([V[..., 0], V[..., 2]], -1), col, giro=True, via=np.where(q < y - .4, d < w, d < 9))
piano(R2 - 1, R1 - .7, 14, 150, Y1, 780, 1204, 14.6, (.98, .74, .84), 0); piano(RC - 3, R2 - .7, 14, 96, Y2, 1070, ORLO, 14.4, (.80, .74, 1.), 0)
# the walls of the trench that climbs through the first layer, and of the two ramps
def fianchi(a, b, R, y0, y1):
    s = np.arange(a, b + .1, 2.)
    for e in (-1, 1):
        P = su(s, np.full(len(s), e * 14.05)); q = P[:, 1]; dentro = raggio(P) < R; t = np.linspace(0, 1, 7)
        lo = np.where(dentro, q - .1, y0 - .1); hi = np.where(dentro, np.maximum(y1 + .05, q), q - .1); V = P[:, None].repeat(7, 1); V[..., 1] = lo[:, None] + (hi - lo)[:, None] * t; k = dentro[:-1] != dentro[1:]; al = (hi - lo) < .15; k = k | (al[:-1] & al[1:]); uv = np.stack(np.broadcast_arrays(s[:, None], V[..., 1]), -1)
        A.pz(SPUGNA, V, uv, (1, 1, 1), giro=e > 0, via=np.broadcast_to((k | ~dentro[:-1])[:, None], (len(s) - 1, 6))); A.pz(PORC, V, uv, (.86, .8, .95), giro=e < 0, via=np.broadcast_to((k | dentro[:-1])[:, None], (len(s) - 1, 6)))
fianchi(796, 936, R1 - .5, 0, Y1); fianchi(1046, 1206, R2 - .5, Y1, Y2); fianchi(1318, ORLO, 1e-3, Y2, Y2)
# arches of light over the way: the mouth of the trench, inside it, the foot of the second ramp, the edge
def portale(s, c, h=10.5, w=14.6, d=.9):
    x, z, a, y = [float(q) for q in via(s)]; t = np.linspace(0, math.pi, 21); ex = 2 / 3.2; px = np.sign(np.cos(t)) * np.abs(np.cos(t)) ** ex * w; py = np.abs(np.sin(t)) ** ex * h; pr = np.stack([px, py], 1); pr = np.vstack([[w, -1.], pr, [-w, -1.]]); T_ = np.gradient(pr, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); nn = np.stack([T_[:, 1], -T_[:, 0]], 1) # outwards
    SC = (.34, .30, .52)
    for (o0, z0, o1, z1), m, cc in [((0, -d, 0, -.22), PORC, SC), ((-.04, -.22, -.04, .22), NEON, c), ((0, .22, 0, d), PORC, SC), ((0, d, d * 1.5, d), PORC, SC), ((d * 1.5, d, d * 1.5, -d), PORC, SC), ((d * 1.5, -d, .42, -d), PORC, SC), ((.42, -d - .04, 0, -d - .04), NEON, c)]:
        L = [pr + nn * o for o in (o0, o1)]; V = np.stack([np.stack([x + math.cos(a) * l[:, 0] + math.sin(a) * q, y + l[:, 1], z - math.sin(a) * l[:, 0] + math.cos(a) * q], 1) for l, q in zip(L, (z0, z1))], 1); A.pz(m, V, None, cc)
    L = [pr + nn * o for o in (-2.0, .1, 2.6)]; alone(np.stack([np.stack([x + math.cos(a) * l[:, 0], y + l[:, 1], z - math.sin(a) * l[:, 0]], 1) for l in L], 1), c)
for s, c in [(806, CEL), (836, VIO), (866, MAG), (896, VIO), (926, CEL), (1062, MAG), (1344, ORO)]: portale(s, c, 11.5 if s < 1300 else 9.5)
# ---------- the great candle, the small ones on the rim of the terrace ----------
FIAMME = []
def candela(r, y, h, x, z, c, nc=24, base=True):
    if base: A.giro(PORC, x, z, [(r * 1.9, y - .2), (r * 1.9, y + h * .02), (r * 1.55, y + h * .035), (r * 1.2, y + h * .045), (r, y + h * .05)], nc, (.95, .9, 1.))
    n = 13; ys = np.linspace(y, y + h, n); aw = np.linspace(0, 2 * math.pi, nc + 1); V = np.stack(np.broadcast_arrays(x + r * np.cos(aw)[:, None], ys[None], z + r * np.sin(aw)[:, None]), -1); A.pz(CERA, V, np.stack(np.broadcast_arrays(aw[:, None] / (2 * math.pi), (ys[None] - y) / r), -1), c, giro=True)
    q = 1.3 + 1.6 * (.5 + .5 * np.sin(aw * 5)) ** 2 + 1.4 * (.5 + .5 * np.sin(aw * 3 + 1)) ** 4; V = np.stack([np.stack([x + r * k * np.cos(aw), y + h + r * (yk - g * q * .55), z + r * k * np.sin(aw)], 1) for k, yk, g in [(0., -.06, 0), (.55, -.02, 0), (.92, .10, 0), (1.10, 0, 0), (1.13, -.1, .7), (1.05, -.12, 1)]], 1); A.pz(GLASSA, V, None, (1., .95, .9), giro=True); FIAMME.append([x, y + h + r * .1, z, r])
A.giro(ARCATA, CX, CZ, [(RC, Y2 - .1), (RC, Y2 + 2), (RC, Y2 + 4), (RC, Y2 + 6), (RC, Y2 + 8.5)], 48, (.95, .9, 1.)); A.U[-1][:, 0] *= 12 / (2 * math.pi * RC); A.U[-1][:, 1] /= 8.6
A.giro(GLASSA, CX, CZ, [(RC + .1, Y2 + 7.6), (RC + 1.1, Y2 + 7.9), (RC + 1.3, Y2 + 8.6), (RC + .8, Y2 + 9.2), (RC - 1, Y2 + 9.4), (8.8, Y2 + 9.4)], 48, (1., .50, .74)); A.giro(NEON, CX, CZ, [(RC + .14, Y2 + 7.0), (RC + .34, Y2 + 7.15), (RC + .14, Y2 + 7.3)], 48, CEL)
candela(7.2, Y2 + 9.4, 44, CX, CZ, (1., .42, .70), 32)
for i in range(18):
    a = 2 * math.pi * (i + .5) / 18; p = polo(R1 - 4.2, a, Y1)
    if not corridoio(p[None], 770, 940, 19)[0] and not corridoio(p[None], ORLO - 20, ATT, 17)[0]: candela(1.15, Y1, 9.5 if i % 2 else 12.5, p[0], p[2], [(.35, .75, 1.), (1., .42, .70), (.62, .42, 1.)][i % 3], 12)
# ---------- the towers of the town: six kinds, set down many times (each lit on its own) ----------
TORRI = []
def torre(k):
    B = Rete()
    if k == 0: B.scatola(MURO, 0, 0, 0, 9, 11, 9, sopra=False, nv=5, nu=4); B.scatola(PORC, 0, 11, 0, 10.2, .8, 10.2, sopra=True); tetto(B, 5.6, 11.8, 6.2)
    if k == 1: B.scatola(MURO, 0, 0, 0, 7, 17, 7, sopra=False, nv=6, nu=3); B.scatola(PORC, 0, 17, 0, 8.2, .8, 8.2); tetto(B, 4.6, 17.8, 7.5); B.scatola(MURO, 6, 0, 1, 6, 8, 6.5, sopra=False, nv=4, nu=3); B.scatola(PORC, 6, 8, 1, 6.8, .5, 7.3); tetto(B, 3.9, 8.5, 3.6, 6, 1)
    if k == 2: B.giro(MURO, 0, 0, [(4.4, 0), (4.4, 5), (4.4, 10), (4.4, 15)], 14); B.U[-1] = B.U[-1] / np.array([4.4 * 2 * math.pi / 10, 15 / 4.]); B.giro(PORC, 0, 0, [(4.4, 14.6), (5.2, 15.1), (5.2, 15.9), (4.6, 16)], 14); B.giro(TETTO, 0, 0, [(5.3, 15.8), (3.4, 19.5), (1.5, 23.5), (.05, 27.5)], 14, (.16, .22, .52)); B.giro(NEON, 0, 0, [(5.22, 15.35), (5.36, 15.5), (5.22, 15.65)], 14, CEL)
    if k == 3: B.scatola(MURO, 0, 0, 0, 12, 24, 12, sopra=False, nv=7, nu=4); B.scatola(PORC, 0, 24, 0, 13, .8, 13); B.scatola(MURO, 0, 24.8, 0, 8, 9, 8, sopra=False, nv=4, nu=3); B.scatola(PORC, 0, 33.8, 0, 9, .7, 9); tetto(B, 5.0, 34.5, 8); [tetto(B, 1.6, 24.8, 4.2, x, z) for x in (-5, 5) for z in (-5, 5)]
    if k == 4: B.scatola(MURO, 0, 0, 0, 15, 52, 15, sopra=False, nv=9, nu=4); B.scatola(PORC, 0, 52, 0, 16, 1, 16); B.scatola(MURO, 0, 53, 0, 10, 14, 10, sopra=False, nv=4, nu=3); tetto(B, 6, 67, 15); [B.scatola(NEON, x, 1, z, .5, 50, .5, 0, MAG if x * z > 0 else CEL, nv=3) for x in (-7.6, 7.6) for z in (-7.6, 7.6)]
    if k == 5: B.scatola(MURO, 0, 0, 0, 20, 6.5, 8, sopra=False, nv=4, nu=6); B.scatola(PORC, 0, 6.5, 0, 21, .7, 9); [tetto(B, 2.4, 7.2, 3.6, x, 0) for x in (-7.5, -2.5, 2.5, 7.5)]
    return B
def tetto(B, r, y, h, x=0., z=0.): # a pyramid with a slight curve
    for i in range(4):
        a, b = [(math.pi / 4 + math.pi / 2 * (i + k)) for k in (0, 1)]; t = np.array([0, .3, .65, 1.]); w = (1 - t) ** 1.12 * r * 1.414 + .02; V = np.stack([np.stack([x + w * math.cos(q), y + h * t, z + w * math.sin(q)], 1) for q in (a, b)], 0); m = V.mean(0, keepdims=True); V = np.concatenate([V[:1], m, V[1:]]); B.pz(TETTO, V, np.stack(np.broadcast_arrays(np.array([-1, 0, 1])[:, None] * w[None], t[None] * math.hypot(h, r)), -1), (.16, .22, .52), giro=True)
    B.giro(NEON, x, z, [(.05, y + h - .3), (.16, y + h + .1), (.05, y + h + .5)], 5, ORO)
TIPI = [torre(k) for k in range(6)]; IST = []; pieni = []
def libero(x, z, r, strada=16.): P = np.array([[x, 0, z]]); d, m = dove(P); q = raggio(P)[0]; return d[0] > r + strada and q > R1 + 6 + r and all(math.hypot(x - a, z - b) > r + c + .8 for a, b, c in pieni)
def metti(k, x, z, g, sc=1.): IST.append([k, round(x, 2), round(z, 2), round(g % (2 * math.pi), 3), round(sc, 3)]); pieni.append((x, z, RAG[k] * sc))
RAG = [6., 7., 5.2, 8., 10., 10.]
# a first row close to the road, on its outer side: where the road bends to the left this is what you see ahead
for s in np.arange(4, 1600, 13.):
    if 800 < s < ATT + 4: continue
    for u, KK in [(-27 - 3 * rng.random(), [0, 1, 2, 5, 0, 2]), (27 + 3 * rng.random(), [0, 2, 1, 5])]:
        k = KK[int(rng.integers(len(KK)))]; p = su(s + 3 * rng.random(), u); h = float(via(s)[2]); g = h + (math.pi / 2 if k == 5 else 0) + (0 if rng.random() < .6 else .35 * (rng.random() - .5)); sc = .92 + .22 * rng.random()
        if libero(p[0], p[2], RAG[k] * sc, 9.8 if k != 5 else 6.5): metti(k, p[0], p[2], g, sc)
for r0, r1, n, KK in [(0, 60, 240, [3, 1, 3, 0, 2]), (40, 110, 230, [3, 4, 3, 1]), (100, 230, 190, [4, 3, 4])]: # the rows behind, taller and taller
    for _ in range(n):
        s = rng.random() * 1600
        if 800 < s < ATT: continue
        u = -(34 + r0 + (r1 - r0) * rng.random()); p = su(s, u); k = KK[int(rng.integers(len(KK)))]; sc = .95 + .5 * rng.random() * (1 if k > 2 else .3)
        if libero(p[0], p[2], RAG[k] * sc, 24 if k > 2 else 14) and abs(math.hypot(p[0] - CX, p[2] - CZ)) < 560: metti(k, p[0], p[2], float(via(s)[2]) + .2 * (rng.random() - .5), sc)
print('torri', len(IST), [sum(i[0] == k for i in IST) for k in range(6)])
# ---------- light ----------
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = CAMP; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 3; sc.cycles.sample_clamp_indirect = 6; sc.render.threads_mode = 'FIXED'; sc.render.threads = 4
W = bpy.data.worlds.new('w'); sc.world = W; W.use_nodes = True; nt = W.node_tree; bg = nt.nodes['Background']; tc = nt.nodes.new('ShaderNodeTexCoord'); sx = nt.nodes.new('ShaderNodeSeparateXYZ'); cr = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'], sx.inputs[0]); nt.links.new(sx.outputs['Z'], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs[0]); e = cr.color_ramp.elements; e[0].position = .0; e[0].color = (.60, .20, .62, 1); e[1].position = .7; e[1].color = (.16, .16, .55, 1); q = e.new(.18); q.color = (.36, .20, .70, 1); bg.inputs[1].default_value = .42
sl = bpy.data.lights.new('luna', 'SUN'); sl.energy = .95; sl.color = (.86, .80, 1.); sl.angle = .25; lo = bpy.data.objects.new('luna', sl); sc.collection.objects.link(lo); lo.rotation_euler = (math.radians(38), 0, math.radians(150))
def mat(nome, c, forza=0, luce=None):
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 1; b.inputs['Specular IOR Level'].default_value = 0; at = m.node_tree.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'tinta'; mx = m.node_tree.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; mx.inputs[6].default_value = (*c, 1); m.node_tree.links.new(at.outputs['Color'], mx.inputs[7]); m.node_tree.links.new(mx.outputs[2], b.inputs['Base Color'])
    if forza:
        b.inputs['Emission Strength'].default_value = forza
        if luce: b.inputs['Emission Color'].default_value = (*luce, 1)
        else: m.node_tree.links.new(at.outputs['Color'], b.inputs['Emission Color'])
    return m
MM = [mat('asf', (.07, .065, .085)), mat('muro', (.72, .68, .74), .30, (.85, .72, .55)), mat('tetto', (1, 1, 1)), mat('glassa', (.8, .8, .8)), mat('neon', (.5, .5, .5), 9), mat('piazza', (.26, .24, .30)), mat('spugna', (.62, .40, .20), .10, (1., .55, .2)), mat('arcata', (.7, .66, .72), .55, (1., .62, .30)), mat('porc', (.7, .68, .74)), mat('cera', (.85, .8, .82), .5), mat('insegna', (.1, .1, .1), 3)]
def oggetto(nome, R):
    V, N, U, M, C, F = R.fine(); me = bpy.data.meshes.new(nome); me.vertices.add(len(V)); me.vertices.foreach_set('co', np.stack([V[:, 0], -V[:, 2], V[:, 1]], 1).astype('f').ravel()); me.loops.add(len(F) * 4); me.loops.foreach_set('vertex_index', F.astype('i').ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(len(F), dtype='i') * 4); _m = M.copy(); _m[(M == NEON) & (np.abs(C[:, 0] - 1) < .01) & (np.abs(C[:, 1] - .62) < .01) & (nome != 'arena')] = PORC; me.polygons.foreach_set('material_index', _m[F[:, 0]].astype('i')); # (the little gold balls on the roofs give no light: they would bleach the tips) me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); me.update()
    for m in MM: me.materials.append(m)
    t = me.color_attributes.new('tinta', 'FLOAT_COLOR', 'POINT'); t.data.foreach_set('color', np.concatenate([C, np.ones((len(C), 1))], 1).astype('f').ravel()); l = me.color_attributes.new('luce', 'FLOAT_COLOR', 'POINT'); me.color_attributes.active_color = l; o = bpy.data.objects.new(nome, me); sc.collection.objects.link(o); return o, (V, N, U, M, C, F)
def cuoci(o):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; sc.render.bake.use_pass_direct = sc.render.bake.use_pass_indirect = True; sc.render.bake.use_pass_color = False; sc.render.bake.target = 'VERTEX_COLORS'; bpy.ops.object.bake(type='DIFFUSE'); L = np.empty(len(o.data.vertices) * 4, 'f'); o.data.color_attributes['luce'].data.foreach_get('color', L); return L.reshape(-1, 4)[:, :3].astype(float)
oa, da = oggetto('arena', A); print('punti', len(da[0]), 'triangoli', len(da[5]) * 2)
# the towers stand round the arena while it is lit (as copies), so they throw their shade and their light on it
obT = []
for k, B in enumerate(TIPI): o, d = oggetto(f'torre{k}', B); obT.append((o, d))
cop = []
for k, x, z, g, s_ in IST:
    if min(dove(np.array([[x, 0, z]]))[0][0], 999) > 75: continue
    o = bpy.data.objects.new('c', obT[k][0].data); sc.collection.objects.link(o); o.location = (x, -z, 0); o.rotation_euler = (0, 0, g); o.scale = (s_,) * 3; cop.append(o)
for o, _ in obT: o.hide_render = True
import time; t0 = time.time(); La = cuoci(oa); print('cotta arena', round(time.time() - t0), 's', La.mean(0).round(3), np.percentile(La, [1, 50, 99]).round(3))
# every kind of tower on its own, on a piece of ground, with a little light of neon from below
oa.hide_render = True
for o in cop: o.hide_render = True
gm = bpy.data.meshes.new('g'); gm.from_pydata([(-60, -60, -.05), (60, -60, -.05), (60, 60, -.05), (-60, 60, -.05)], [], [(0, 1, 2, 3)]); gm.materials.append(MM[5]); go = bpy.data.objects.new('g', gm); sc.collection.objects.link(go); LT = []
at = gm.color_attributes.new('tinta', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.full(16, .8, 'f'))
MM[NEON].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.3
for i, (x, y, c) in enumerate([(-19, 0, CEL), (19, 0, MAG), (0, -19, VIO), (0, 19, CEL)]): l = bpy.data.lights.new('n', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = 26, .5; l.energy = 420; l.color = c; q = bpy.data.objects.new('n', l); sc.collection.objects.link(q); q.location = (x, y, 1.2); q.rotation_euler = (math.radians(90), 0, math.atan2(-x, y) + math.pi)
for o, d in obT: o.hide_render = False; LT.append(cuoci(o)); o.hide_render = True
print('cotte torri', round(time.time() - t0), 's', [l.mean().round(2) for l in LT])
exec(open(QUI + '/esporta.py').read())
