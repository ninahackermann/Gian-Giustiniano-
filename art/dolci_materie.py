# The matter of the sweets course: sixteen little pictures that repeat without a seam (biscuit, gingerbread, wafer, sponge, icing...), worked out grain by
# grain as a relief and then coloured. Two sheets of 4 x 4: colour (alpha: how much a tint changes it), and relief (red, green), roughness (blue).
# python dolci_materie.py <game folder> [preview.png]
import sys, numpy as np, OpenImageIO as oiio
N = 512; Y, X = np.mgrid[0:N, 0:N].astype(np.float32); fx = np.fft.fftfreq(N) * N; FX, FY = np.meshgrid(fx, fx); FR = np.hypot(FX, FY); FR[0, 0] = 1
G = lambda s: np.random.default_rng(s); lin = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)
def rum(b=2., s=0, lo=1, hi=200, sx=1., sy=1.): # noise that repeats: each frequency weighs 1/f^b; sx, sy stretch it
    r = G(s); f = np.hypot(FX * sx, FY * sy); f[0, 0] = 1; a = np.where((f >= lo) & (f <= hi), f ** (-b / 2 - .5), 0) * np.exp(2j * np.pi * r.random((N, N))); q = np.fft.ifft2(a).real; return ((q - q.mean()) / q.std()).astype(np.float32)
S01 = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); u01 = lambda q: S01(-1.6, 1.6, q); sf = lambda h, r: np.fft.ifft2(np.fft.fft2(h) * np.exp(-2 * (np.pi * FR * r / N) ** 2)).real.astype(np.float32)
def sposta(h, dx, dy): x = (X + dx) % N; y = (Y + dy) % N; i, j = x.astype(int), y.astype(int); a, b = x - i, y - j; p = lambda u, v: h[v % N, u % N]; return p(i, j) * (1 - a) * (1 - b) + p(i + 1, j) * a * (1 - b) + p(i, j + 1) * (1 - a) * b + p(i + 1, j + 1) * a * b
def semi(h, n, r0, r1, f, s, k=1.6, come=np.maximum, onda=0.): # scatters n round things: f(distance 0..1, random) = their height
    r = G(s)
    for _ in range(n):
        x, y = r.random(2) * N; R = r0 + (r1 - r0) * r.random() ** k; m = int(R * (1.3 + onda)) + 2; i = np.arange(int(x) - m, int(x) + m + 1); j = np.arange(int(y) - m, int(y) + m + 1); dx, dy = np.meshgrid(i - x, j - y); a = r.random() * 6.28; e = 1 + .35 * r.random(); d = np.hypot((dx * np.cos(a) + dy * np.sin(a)) * e, (dy * np.cos(a) - dx * np.sin(a)) / e) / R
        if onda: t = np.arctan2(dy, dx); d = d * (1 + onda * (np.sin(3 * t + a) + .6 * np.sin(5 * t + 2 * a)))
        J = np.ix_(j % N, i % N); h[J] = come(h[J], np.where(d < 1, f(np.minimum(d, 1), r.random()), h[J] if come is not np.add else 0))
    return h
def celle(n, s, giro=0.): # Voronoi, joined at the edges: distances from the two nearest seeds, and which cell
    r = G(s); P = r.random((n, 2)).astype(np.float32) * N; d1 = np.full((N, N), 1e9, np.float32); d2 = d1.copy(); k = np.zeros((N, N), int)
    for i, (x, y) in enumerate(P): dx = np.abs(X - x); dy = np.abs(Y - y); d = np.hypot(np.minimum(dx, N - dx), np.minimum(dy, N - dy)); v = d < d1; d2 = np.where(v, d1, np.minimum(d2, d)); k = np.where(v, i, k); d1 = np.where(v, d, d1)
    return d1, d2, k, P, r
mix = lambda a, b, t: a + (b - a) * (t[..., None] if isinstance(t, np.ndarray) and t.ndim == 2 else t); L = []
def strato(nome, h, c, ril=1., r=.6, tinta=1., ao=1., blu=(3, 14), mn=.55): # relief in pixels, colour, roughness
    o = np.ones((N, N), np.float32)
    for q in blu: o *= np.clip(1 - ao * np.maximum(0, sf(h, q) - h) / q * .9, mn, 1)
    c = np.clip(c * o[..., None], 0, 1); nx = (np.roll(h, 1, 1) - np.roll(h, -1, 1)) * .5 * ril; ny = (np.roll(h, 1, 0) - np.roll(h, -1, 0)) * .5 * ril; q = 1 / np.sqrt(nx * nx + ny * ny + 1)
    f = lambda v: np.broadcast_to(np.asarray(v, np.float32), (N, N)); L.append((nome, np.dstack([c, f(tinta)]).astype(np.float32), np.dstack([nx * q * .5 + .5, ny * q * .5 + .5, f(r)]).astype(np.float32))); print(len(L) - 1, nome, 'rilievo', h.min().round(1), h.max().round(1), 'colore', (c.mean((0, 1)) * 255).round().astype(int), flush=True)
A = lambda *q: np.stack([np.broadcast_to(v, (N, N)) for v in q], -1)
# 0 biscuit: golden, toasted where it stands higher, with pores and crumbs
b = rum(2.4, 1, 1, 60); f = rum(1.2, 2, 20, 250); h = b * 2.2 + f * .5; h = semi(h, 420, 2, 6, lambda d, r: (1 - d * d) * (1.4 + r), 3, come=np.add); h = semi(h, 520, 1.5, 7, lambda d, r: -(1 - d ** 3) * (2.2 + 2 * r), 4, 2.6, np.add, .12)
strato('biscotto', h, mix(mix(lin('#e8bd74'), lin('#c98a40'), u01(b * .8 + rum(2, 5, 1, 12) * .9)), lin('#a5662a'), .55 * S01(-1.0, -4.5, h - sf(h, 9)) + .16 * u01(f)), .85, .74)
# 1 gingerbread: darker, closer, a little shiny on top
b = rum(2.6, 11, 1, 50); f = rum(1.0, 12, 30, 250); h = b * 2.4 + f * .38; h = semi(h, 300, 1.2, 4.6, lambda d, r: -(1 - d ** 3) * (1.6 + 1.6 * r), 13, 2.4, np.add); q = np.abs(rum(2.2, 14, 2, 40)); h -= .5 * S01(.05, 0, q)
strato('panpepato', h, mix(mix(lin('#a9632f'), lin('#7f4219'), .30 + .40 * u01(b + rum(2, 15, 1, 10))), lin('#54270d'), .7 * S01(-.8, -3.2, h - sf(h, 8))), .8, .56)
# 2 wafer: a net of ridges with square hollows
g = N / 8; ax, ay = np.abs((X % g) / g - .5) * 2, np.abs((Y % g) / g - .5) * 2; m = np.maximum(ax, ay); v = (ax ** 6 + ay ** 6) ** (1 / 6); h = 13 * S01(.60, .90, v) - 3.0 * S01(.5, 0, v) + rum(1.4, 21, 6, 200) * .55; h = semi(h, 420, 1.2, 4, lambda d, r: -(1 - d ** 2) * (1 + 1.2 * r), 22, 2, np.add)
strato('cialda', h, mix(mix(lin('#d99c50'), lin('#efc988'), S01(.55, .93, v)), lin('#b87331'), .42 * u01(rum(2.2, 23, 1, 14)) * S01(.2, .8, v) + .30 * S01(.62, .78, v) * S01(.95, .8, v)), .8, .70, ao=.8)
# 3 sponge: air bubbles of every size
h = rum(2, 31, 2, 80) * 1.6; h = semi(h, 700, 2, 6, lambda d, r: -(1 - d ** 4) * (3 + 3 * r), 32, 2, np.minimum, .10); h = semi(h, 210, 6, 17, lambda d, r: -(1 - d ** 4) * (7 + 6 * r), 33, 2.2, np.minimum, .13); h += rum(1, 34, 40, 250) * .6
strato('spugna', h, mix(mix(lin('#f7dc93'), lin('#eec46a'), u01(rum(2, 35, 1, 20))), lin('#c98d38'), S01(-2, -10, h)), .7, .88, ao=.6, mn=.62)
# 4 icing: smooth, with the soft dents of the spatula and a few tiny bubbles
h = rum(3.2, 41, 1, 14) * 3.4 + rum(2, 42, 8, 60) * .22; h = semi(h, 60, 1.2, 3.2, lambda d, r: -(1 - d * d) * 1.1, 43, 2, np.add)
strato('glassa', h, A(*(.955 + .02 * u01(rum(2, 44, 1, 9)) for _ in range(3))) * lin('#fffdf8'), .6, .26 + .05 * u01(rum(2, 45, 2, 40)), ao=.35)
# 5 chocolate: folds of the melted mass, a breath of bloom
w = rum(2.6, 51, 1, 7); z = sposta(rum(2.6, 52, 1, 10, 1, .45), w * 26, rum(2.6, 53, 1, 7) * 26); h = z * 3.0 + rum(2, 54, 20, 200) * .10
strato('cioccolato', h, mix(lin('#8d5633'), lin('#74401f'), u01(z)) * (1 + .05 * rum(1.4, 55, 6, 90)[..., None]), .75, .24 + .10 * u01(rum(1.6, 56, 2, 60)), ao=.4)
# 6 sugar: every crystal a facet of its own
d1, d2, k, P, r = celle(1500, 61); T = r.normal(size=(1500, 2)) * .55; dx = (X - P[k, 0] + N / 2) % N - N / 2; dy = (Y - P[k, 1] + N / 2) % N - N / 2; h = dx * T[k, 0] + dy * T[k, 1] + 6 * r.random(1500)[k] - 3.5 * S01(1.8, 0, d2 - d1)
strato('zucchero', h, A(*(.86 + .13 * r.random(1500)[k],) * 3) * lin('#fffdf9'), .62, .16 + .22 * r.random(1500)[k], ao=.42, blu=(4,))
# 7 hard candy: threads of colour pulled along, bubbles inside
q = sposta(rum(1.6, 71, 1, 60, 1, .08), rum(3, 72, 1, 4) * 14, 0 * X); h = rum(3.2, 73, 1, 10) * 1.6
strato('caramella', h, A(*(.90 + .09 * u01(q),) * 3) * lin('#fffefc'), .5, .09 + .05 * u01(rum(2, 74, 1, 20)), ao=.2)
# 8 whipped cream: soft folds
w = rum(2.8, 81, 1, 8); z = sposta(rum(2.4, 82, 2, 14), w * 20, rum(2.8, 83, 1, 8) * 20); z = 1 - np.abs(z) * .8; h = sf(z, 3) * 5 + rum(1.4, 84, 20, 220) * .16; h = semi(h, 160, 1, 2.6, lambda d, r: -(1 - d * d) * .9, 85, 2, np.add)
strato('panna', h, mix(lin('#fffaf0'), lin('#f6e8d2'), S01(5, -4, h)), .75, .42, ao=.55)
# 9 sprinkles on icing: the rods keep their colours, the icing takes the tint
h = rum(3, 91, 1, 12) * 1.8; c = A(.965, .955, .945).copy(); t = np.ones((N, N), np.float32); ro = np.full((N, N), .24, np.float32); r = G(92); C9 = [lin(q) for q in ('#e8455f', '#f7c23c', '#4fb7a5', '#5a8fd6', '#f28a3c', '#fdf4e6', '#9b6fc4')]; F = []
for i in range(4000):
    if len(F) > 118: break
    x, y, a = r.random() * N, r.random() * N, r.random() * np.pi; l, R = 17, 5.4
    if any(np.hypot((x - p + N / 2) % N - N / 2, (y - q + N / 2) % N - N / 2) < 25 for p, q in F): continue
    F.append((x, y)); dx = (X - x + N / 2) % N - N / 2; dy = (Y - y + N / 2) % N - N / 2; p = np.clip(dx * np.cos(a) + dy * np.sin(a), -l, l); d = np.hypot(dx - p * np.cos(a), dy - p * np.sin(a)) / R; v = d < 1; h = np.where(v, h * 0 + 1 + 6.5 * np.sqrt(np.maximum(0, 1 - d * d)), h); c[v] = C9[r.integers(7)]; t[v] = 0; ro[v] = .18
strato('zuccherini', h, c, .8, ro, t, ao=.55, blu=(4, 9))
# 10 crumble of cocoa: lumps big and small
h = rum(2, 101, 2, 40) * 2; h = semi(h, 900, 3, 8, lambda d, r: np.sqrt(np.maximum(0, 1 - d * d)) * (5 + 3 * r), 102, 1.5, np.maximum, .16); h = semi(h, 170, 9, 21, lambda d, r: 2 + np.sqrt(np.maximum(0, 1 - d * d)) * (12 + 7 * r), 103, 2, np.maximum, .17); h += rum(1, 104, 20, 250) * .8
strato('briciole', h, mix(lin('#5b3520'), lin('#9c6a41'), S01(-2, 17, h)) * (1 + .10 * rum(1.2, 105, 8, 200)[..., None]), .55, .86, ao=.75, mn=.4)
# 11 meadow: grated coconut and pistachio crumbs, green, with a few sugar pearls
h = rum(2, 111, 2, 30) * 1.6; r = G(112); c = A(*lin('#4f8a3a')).copy()
for i in range(2300):
    x, y, a = r.random() * N, r.random() * N, r.random() * np.pi; l = 5 + 9 * r.random(); R = 1.7 + 1.5 * r.random(); m = int(l + R) + 2; i0 = np.arange(int(x) - m, int(x) + m + 1); j0 = np.arange(int(y) - m, int(y) + m + 1); dx, dy = np.meshgrid(i0 - x, j0 - y); p = np.clip(dx * np.cos(a) + dy * np.sin(a), -l, l); d = np.hypot(dx - p * np.cos(a), dy - p * np.sin(a)) / R; J = np.ix_(j0 % N, i0 % N); z = 2 + 5 * r.random() + 2.6 * np.sqrt(np.maximum(0, 1 - d * d)); v = (d < 1) & (z > h[J]); q = h[J]; q[v] = z[v]; h[J] = q; q = c[J]; q[v] = mix(lin('#5d9a41'), lin('#a9cf6b'), float(r.random() ** 1.4)); c[J] = q
strato('prato', h, c, .6, .72, ao=.85, blu=(3, 9), mn=.35)
# 12 bark of cinnamon and flaked chocolate: long fibres, cracks
z = sposta(rum(1.7, 121, 1, 120, 1, 7), rum(2.6, 122, 1, 8) * 12, 0 * X); q = np.abs(sposta(rum(2, 123, 1, 30, 1, 5), rum(2.4, 124, 1, 9) * 16, 0 * X)); h = z * 3.2 - 9 * S01(.24, 0, q) + rum(1.1, 125, 20, 250) * .5
strato('corteccia', h, mix(mix(lin('#9a6238'), lin('#70411f'), u01(z)), lin('#371a0a'), S01(.30, .02, q)), .7, .72, ao=.8)
# 13 strawberry skin: seeds in their dimples
h = rum(2.6, 131, 1, 20) * 1.4; c = mix(lin('#e2263a'), lin('#c31228'), u01(rum(2, 132, 1, 14))).copy(); t = np.ones((N, N), np.float32); r = G(133)
for i in range(6):
    for j in range(6):
        x, y = ((j + .5 * (i % 2) + .25 + .10 * r.normal()) * N / 6) % N, (i + .5 + .07 * r.normal()) * N / 6; dx = (X - x + N / 2) % N - N / 2; dy = (Y - y + N / 2) % N - N / 2; d = np.hypot(dx / 21, dy / 26); h -= 9 * np.exp(-d * d * 2.2); s = np.hypot(dx / (6.5 * (1 - .25 * np.clip(dy / 11, -1, 1))), dy / 11); v = s < 1; h = np.where(v, h + 7 * np.sqrt(np.maximum(0, 1 - s * s)), h); c[v] = lin('#f0c667'); t[v] = 0
strato('fragola', h, c, .75, .20, t, ao=.5)
# 14 nougat with chopped hazelnuts and pistachios
h = rum(2.4, 141, 1, 40) * 1.6; c = mix(lin('#fbf1de'), lin('#efdcbb'), u01(rum(2, 142, 1, 30))).copy(); r = G(143); d1, d2, k, P, _ = celle(170, 144); s = r.random(170); o = (d2 - d1) + 5 * rum(1.8, 145, 4, 60); v = (s[k] < .52) & (o > 7) & (d1 < 25); q = S01(7, 15, o) * S01(25, 19, d1) * v; h = np.where(v, 6 * q + rum(1.6, 146, 6, 120) * .7, h); C4 = np.array([lin(z) for z in ('#c98f4d', '#a86a2e', '#dcae70', '#8fae4c')])[r.integers(0, 4, 170)]; c = np.where(v[..., None], C4[k] * (.88 + .16 * u01(rum(1.6, 147, 3, 90)))[..., None], c)
strato('torrone', h, c, .8, .5, ao=.7)
# 15 floor of the wood: fallen leaves over moss
h = rum(2, 151, 2, 60) * 2; r = G(152); c = mix(lin('#2d3a1c'), lin('#48582a'), u01(rum(1.6, 153, 3, 120))).copy(); CF = [lin(z) for z in ('#8a5a2a', '#a8702f', '#6d4420', '#7d6a2e', '#93431f', '#5a3a1e', '#b98a3e')]
for i in range(330):
    x, y, a = r.random() * N, r.random() * N, r.random() * 6.28; l = 17 + 15 * r.random(); m = int(l) + 2; i0 = np.arange(int(x) - m, int(x) + m + 1); j0 = np.arange(int(y) - m, int(y) + m + 1); dx, dy = np.meshgrid(i0 - x, j0 - y); p = (dx * np.cos(a) + dy * np.sin(a)) / l; q = (dy * np.cos(a) - dx * np.sin(a)) / l; w = .42 * (1 - p * p) * (1 + .4 * p) + .035 * np.sin(p * 23) ; v = (np.abs(p) < 1) & (np.abs(q) < w); J = np.ix_(j0 % N, i0 % N); z = 3 + 9 * i / 330 + 5 * (np.abs(q) * (1 + r.random())) + 2.5 * p * r.normal(); g0 = h[J]; v &= z > g0 - 3; g0[v] = z[v]; h[J] = g0; k = CF[r.integers(7)] * (.8 + .35 * r.random()); ven = (np.abs(q) < .018) | (np.abs(np.abs(q) - .55 * ((p * 5) % 1) * .4) < .012); C = c[J]; C[v] = np.where(ven[v][:, None], k * 1.35, k * (.9 + .25 * np.abs(q[v] / .42))[:, None]); c[J] = C
strato('bosco', h, c, .5, .80, ao=.8)
D = sys.argv[1]
def salva(im, f, q): H, W, C = im.shape; s = oiio.ImageSpec(W, H, C, 'uint8'); s.attribute('Compression', 'webp:%d' % q); s.attribute('oiio:UnassociatedAlpha', 1); (setattr(s, 'alpha_channel', 3) if C == 4 else None); o = oiio.ImageOutput.create(f); assert o.open(f, s), oiio.geterror(); o.write_image((np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)); o.close(); import os; print(f, os.path.getsize(f) // 1024, 'KB')
foglio = lambda j: np.concatenate([np.concatenate([L[r * 4 + c][j] for c in range(4)], 1) for r in range(4)], 0)
# the game's picture is 1.4 times as saturated as what it is given, and dark warm colours lose their green and blue on the way: gingerbread and chocolate would come out red. So they start paler
SPENTO = {0: .86, 1: .58, 2: .80, 3: .88, 5: .58, 10: .62, 12: .62, 15: .80}; ali = lambda v: np.where(v <= .04045, v / 12.92, ((np.maximum(v, 0) + .055) / 1.055) ** 2.4); das = lambda v: np.where(v <= .0031308, v * 12.92, 1.055 * np.maximum(v, 0) ** (1 / 2.4) - .055)
for i, k in SPENTO.items(): q = ali(L[i][1][..., :3]); y = (q @ np.array([.2126, .7152, .0722]))[..., None]; L[i][1][..., :3] = das(y + (q - y) * k)
col, nor = foglio(1), foglio(2); salva(np.dstack([col[..., :3]]), D + '/foto/dolci_col.webp', 80); salva((nor[::2, ::2] + nor[1::2, ::2] + nor[::2, 1::2] + nor[1::2, 1::2]) / 4, D + '/foto/dolci_ril.webp', 86); salva(np.repeat(col[::2, ::2, 3:4], 3, 2), D + '/foto/dolci_tinta.webp', 70)
if len(sys.argv) > 2: # as the game would light them
    n = nor[..., :2] * 2 - 1; z = np.sqrt(np.maximum(.05, 1 - (n ** 2).sum(-1))); l = np.array([-.45, .5, .74]); l /= np.linalg.norm(l); dif = np.clip(n[..., 0] * l[0] + n[..., 1] * l[1] + z * l[2], 0, 1); hv = l + [0, 0, 1]; hv /= np.linalg.norm(hv); sp = np.clip(n[..., 0] * hv[0] + n[..., 1] * hv[1] + z * hv[2], 0, 1); R = nor[..., 2]; e = 2 / np.maximum(.02, R ** 4) - 2; im = (col[..., :3] ** 2.2 * (.25 + 1.0 * dif)[..., None] + (.03 * (e + 2) / 8 * sp ** np.minimum(e, 4000) * dif)[..., None].clip(0, 1.2)); salva(np.clip(im, 0, 1) ** (1 / 2.2), sys.argv[2], 90)
