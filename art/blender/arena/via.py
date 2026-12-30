# The course of the arena of the eggs (game/arena.js): a town of neon in the shape of a cake with three layers. Seen from above: a wide ring in waves round the cake,
# a gallery that goes into the first layer and climbs out onto the terrace, a spiral up to the top, round the great candle, and the long flight down to the ring again.
# A closed loop of N steps of exactly 4 metres, which the game repeats lap after lap. Out: via.json (for Blender), info.json and game/arena_via.js.
#   python via.py [picture.png]
import numpy as np, json, math, sys, os
QUI = os.path.dirname(os.path.abspath(__file__)); G = math.pi / 180; DS = 4; HW = 12.5
def sc(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
R1, R2, R3, RI = 150.0, 99.0, 53.0, 68.0; LV, LANCIO = 128.0, 34.0 # radii of the three rings and of the bend after the landing; how long the flight is; metres of straight before the edge
FUORI = LANCIO + LV + 8; b = math.hypot(FUORI, RI - R3); ROUT = b + RI; FI = 90 + math.degrees(math.atan2(RI - R3, FUORI)) # where the bend joins the outer ring
TE = 720 - FI; SAL1, SAL2 = (236, 304), (392, 500) # degrees: the two spirals inwards, the end of the round on the top
ONDA = (9.5, 4.0)  # height of the waves of the ring, how many of them from 0 to the first spiral
def raggio(t):
    r = ROUT + (R1 - ROUT) * sc(0, 122, t); w = sc(20, 60, t) * (1 - sc(SAL1[0] - 40, SAL1[0] - 4, t)); r = r + ONDA[0] * w * np.cos(2 * np.pi * ONDA[1] * (t - 14) / SAL1[0])
    r = r + (R2 - R1) * sc(*SAL1, t); return r + (R3 - R2) * sc(*SAL2, t)
t = np.linspace(0, TE, 40000); r = raggio(t); P = [np.stack([r * np.cos(t * G), r * np.sin(t * G)], 1)]; seg = lambda Q: np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))])
a = TE * G; p0 = P[0][-1]; d = np.array([-math.sin(a), math.cos(a)]); n = np.array([-d[1], d[0]]); q = np.linspace(0, FUORI, 1500)[1:]; P.append(p0 + d * q[:, None]) # the last straight: along the edge of the top, then the flight
c = p0 + d * FUORI + n * RI; g = np.linspace(0, FI * G, 1500)[1:]; P.append(c + RI * (-n * np.cos(g)[:, None] + d * np.sin(g)[:, None])); Q = np.concatenate(P); print('chiusura', np.linalg.norm(Q[0] - Q[-1]).round(4))
# one point every half metre, then smoothed (a closed curve stays closed)
def ricampiona(Q, m): W = np.vstack([Q, Q[:1]]); s = seg(W); x = np.linspace(0, s[-1], m + 1)[:-1]; return np.stack([np.interp(x, s, W[:, k]) for k in (0, 1)], 1), s[-1]
m = int(seg(Q)[-1] * 2); Q1, L1 = ricampiona(Q[:-1], m); sg = 10.0 / (L1 / m); f = np.exp(-2 * (np.pi * np.fft.fftfreq(m) * sg) ** 2); Q2 = np.stack([np.fft.ifft(np.fft.fft(Q1[:, k]) * f).real for k in (0, 1)], 1)
N = int(round(L1 / DS / 40)) * 40; print('metri', round(L1, 1), 'passi', N, '=', N * DS, 'm =', N / 40, 'pezzi')
W, LW = ricampiona(Q2, 200000); W = np.vstack([W, W])
def cammina(k): # N steps of exactly 4 metres along the drawing k times as big: how far from the start they end (metres along it)
    A = W * k; h = LW * k / 200000; i = 0.0; o = [A[0]]
    for _ in range(N):
        p = o[-1]; j = i + DS / h
        for _ in range(6): u = int(j); f_ = j - u; x = A[u] * (1 - f_) + A[u + 1] * f_; e = np.linalg.norm(x - p) - DS; j -= e / h
        i = j; u = int(j); f_ = j - u; o.append(A[u] * (1 - f_) + A[u + 1] * f_)
    return (i - 200000) * h, np.array(o)
lo, hi = .9, 1.1
for _ in range(50):
    k = (lo + hi) / 2; e, o = cammina(k)
    if e > 0: lo = k
    else: hi = k
print('scala', round(k, 5), 'resto', round(e, 6)); K_ = k
# headings of the game: x of the world to the left. The first step looks along +z and starts from the origin
D = np.diff(o, axis=0); an = np.unwrap(np.arctan2(D[:, 1], D[:, 0])); giro = round((an[-1] - an[0]) / (2 * np.pi)); an0 = an[-1] - 2 * np.pi * giro # the step that arrives at the first point
H = np.concatenate([[0], an - an0]); Hc = np.round(H * 1e5) / 1e5; X, Z = [0.0], [0.0]
for h in Hc[1:]: X.append(X[-1] + math.sin(h) * DS); Z.append(Z[-1] + math.cos(h) * DS)
X, Z = np.array(X), np.array(Z); print('si chiude a', round(math.hypot(X[-1], Z[-1]), 4), 'm, giro', round(math.degrees(Hc[-1]), 3))
rot = lambda P: np.stack([-(P[:, 0] * math.sin(an0) - P[:, 1] * math.cos(an0)), P[:, 0] * math.cos(an0) + P[:, 1] * math.sin(an0)], 1)  # drawing -> world (x to the left, z ahead)
C0 = rot((np.zeros((1, 2)) - o[0]))[0]; R_ = np.hypot(X - C0[0], Z - C0[1]); A_ = np.degrees(np.unwrap(np.arctan2(o[:, 1], o[:, 0]))); A_ -= A_[0]; ang0 = math.degrees(math.atan2(Z[0] - C0[1], X[0] - C0[0]))
dove = lambda g: float(np.interp(g, A_, np.arange(N + 1) * DS)); s1a, s1b, s2a, s2b, sTE = (dove(x) for x in (*SAL1, *SAL2, TE))
# heights: ground 0, terrace, top; then the flight: off the edge with a kick, high over the terrace, down to the ring
Y1, Y2, KICK = 13.0, 26.0, 2.2; orlo = sTE + LANCIO * K_; atterra = orlo + LV; g1a, g1b = s1a + 62, s1b + 34
i = np.arange(N) * DS; y = Y1 * sc(g1a, g1b, i) + (Y2 - Y1) * sc(s2a, s2b + 6, i)
VX, VY = [-8, 0, 22, 66, 104, LV + 4], [Y2 + KICK - 1.35, Y2 + KICK, Y2 + KICK + 1.9, 18.6, 5.4, 0] # the flight: metres after the edge, height
def hermite(x, xs, ys): # a smooth line through a few points, without bumps
    xs, ys = np.array(xs, float), np.array(ys, float); dd = np.diff(ys) / np.diff(xs); m = np.concatenate([[dd[0]], [0 if a_ * b_ <= 0 else 2 * a_ * b_ / (a_ + b_) for a_, b_ in zip(dd[:-1], dd[1:])], [0]]); j = np.clip(np.searchsorted(xs, x) - 1, 0, len(xs) - 2); h_ = xs[j + 1] - xs[j]; t_ = np.clip((x - xs[j]) / h_, 0, 1)
    return (2 * t_ ** 3 - 3 * t_ ** 2 + 1) * ys[j] + (t_ ** 3 - 2 * t_ ** 2 + t_) * h_ * m[j] + (-2 * t_ ** 3 + 3 * t_ ** 2) * ys[j + 1] + (t_ ** 3 - t_ ** 2) * h_ * m[j + 1]
y = np.where(i > orlo, hermite(i - orlo, VX, VY), y + KICK * np.clip((i - (orlo - 24)) / 24, 0, 1) ** 1.6); y = np.where(i > atterra + 3, 0, np.maximum(y, 0))
k = np.exp(-.5 * (np.arange(-2, 3) * 4 / 4.0) ** 2); k /= k.sum(); y = np.convolve(np.concatenate([y[-2:], y, y[:2]]), k, 'valid'); y = np.round(y, 3)
KK = np.diff(np.concatenate([Hc, [Hc[-1] + Hc[1]]])) / DS; K = KK[:N]; print('raggio minimo sinistra', round(1 / K.max(), 1), 'destra', round(-1 / min(-1e-6, K.min()), 1), 'pendenza', round(np.abs(np.diff(y)).max() / 4, 3))
json.dump([[int(j * DS), round(-float(X[j % N]) if j < N else 0.0, 4), round(float(Z[j % N]) + 60 if j < N else 60.0, 4), round(float(Hc[j]), 5), float(y[j % N])] for j in range(N + 1)], open(QUI + '/via.json', 'w'), separators=(',', ':'))
info = dict(L=N * DS, centro=[round(float(q), 3) for q in C0], ang0=round(ang0, 3), entra=round(s1a), galleria=[round(g1a), round(g1b)], cima=[round(s2a), round(s2b)], orlo=round(orlo), atterra=round(atterra), y=[Y1, Y2], r=[round(q * K_, 2) for q in (R1, R2, R3)], fuori=round(ROUT * K_, 2), scala=round(K_, 5)); json.dump(info, open(QUI + '/info.json', 'w')); print(info)
# where the flight passes over the terrace: how much room there is between the two
for j in range(N):
    if orlo < j * DS < atterra:
        d_ = np.hypot(X[:N] - X[j], Z[:N] - Z[j]); v = np.where((d_ < HW * 1.45) & (np.abs(i - j * DS) > 200))[0]
        if len(v): print('volo', j * DS, 'y', y[j], 'r', R_[j].round(1), '| sotto', v[0] * DS, v[-1] * DS, 'y', y[v].min(), y[v].max(), 'aria', round(float(y[j] - y[v].max()), 1))
if '--js' in sys.argv:
    cod = lambda a, k: ','.join(str(int(round(q * k))) for q in a)
    open(QUI + '/../../../game/arena_via.js', 'w').write(f'''// The course of the arena of the eggs, made by art/blender/arena/via.py: one lap, a step every 4 metres. K: how much the road bends (radians, x 1e5, at every step), Y: how high it lies (millimetres)
export const LA = {N * DS}, ORLO = {round(orlo, 1)}, ATTERRA = {round(atterra, 1)}, CENTRO = [{C0[0]:.2f}, {C0[1]:.2f}], PIANI = [{Y1}, {Y2}], RAGGI = [{R1 * K_:.1f}, {R2 * K_:.1f}, {R3 * K_:.1f}], GALLERIA = [{round(s1a)}, {round(g1a)}, {round(g1b)}], CIMA = [{round(s2a)}, {round(s2b)}], LARGA = {HW};
const k = [{cod(np.diff(np.concatenate([Hc, [Hc[-1] + Hc[1]]]))[:N], 1e5)}], y = [{cod(y, 1000)}];
export const K = Float32Array.from(k, v => v / 4e5), Y = Float32Array.from(y, v => v / 1000);
''')
fig = [q for q in sys.argv[1:] if q.endswith('.png')]
if fig:
    from PIL import Image, ImageDraw
    k = 1.8; w = int(500 * k); im = Image.new('RGB', (w, w + 220), (24, 18, 48)); g = ImageDraw.Draw(im); ox, oz = (X.min() + X.max()) / 2, (Z.min() + Z.max()) / 2; p = lambda x, z: (w / 2 - (x - ox) * k, w / 2 - (z - oz) * k)
    for r_, c_ in ((125 * K_, (90, 70, 140)), (69 * K_, (150, 110, 190)), (16, (255, 220, 120))): x, zz = p(*C0); g.ellipse([x - r_ * k, zz - r_ * k, x + r_ * k, zz + r_ * k], outline=c_, fill=tuple(int(q * .5) for q in c_), width=2)
    for j in range(N):
        q = [(X[j] + math.cos(Hc[j]) * u, Z[j] - math.sin(Hc[j]) * u) for u in (HW, -HW)] + [(X[(j + 1) % N] + math.cos(Hc[j + 1]) * u, Z[(j + 1) % N] - math.sin(Hc[j + 1]) * u) for u in (-HW, HW)]; h = y[j] / 28; col = (int(60 + 180 * h), int(200 - 120 * h), 230) if not orlo < j * DS < atterra else (120, 120, 60); g.polygon([p(*a) for a in q], fill=col)
    for j in range(0, N, 10): x, zz = p(X[j], Z[j]); g.text((x - 10, zz - 5), str(j * DS), fill=(255, 255, 255))
    for j in range(N): x = 20 + j * (w - 40) / N; g.line([(x, w + 100), (x, w + 100 - y[j] * 3)], fill=(120, 220, 255)); g.point((x, w + 160 - K[j] * 1800), fill=(255, 200, 90))
    g.line([(20, w + 160), (w - 20, w + 160)], fill=(90, 90, 90)); im.save(fig[0])
