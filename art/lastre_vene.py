# What one sees inside clear ice, as on a frozen lake: white cracks that wander, each one with its veil (the surface of the break going down askew into the ice, bright above and fading below), finer cracks between
# them, and columns of small bubbles. A tile 12 metres wide, in greys; the game reads it at three depths.
#   python -I art/lastre_vene.py <out.png> [side in dots = 768]
import sys, math, numpy as np, OpenImageIO as oiio
OUT = sys.argv[1]; L = int(sys.argv[2]) if len(sys.argv) > 2 else 768; M = 12.; S = 2; W = L * S; px = W / M; rg = np.random.default_rng(23); A = np.zeros((W, W)); K = np.zeros((W, W))
def rum(x, k): x = np.asarray(x, float); i = np.floor(x); f = x - i; f = f * f * (3 - 2 * f); h = lambda j: (lambda q: q - np.floor(q))(np.sin(j * 127.1 + k * 311.7) * 43758.5453); return (h(i) * (1 - f) + h(i + 1) * f) * 2 - 1
def metti(B, x, y, v): i = np.mod(np.round(x * px).astype(int), W); j = np.mod(np.round(y * px).astype(int), W); np.maximum.at(B, (j.ravel(), i.ravel()), np.broadcast_to(v, x.shape).ravel())
def crepa(p, a, l, largo, velo, forza, seme, curva=.5): # from p, towards a, l metres long; velo: how wide its veil may be
    n = int(l * px * 1.6); t = np.arange(n) / n * l; dir_ = a + curva * np.cumsum(rum(t * .55, seme)) * (l / n) * 1.1 + .55 * rum(t * 1.7, seme + 1) * .35; x = p[0] + np.cumsum(np.cos(dir_)) * l / n; y = p[1] + np.cumsum(np.sin(dir_)) * l / n; x += .016 * rum(t * 8, seme + 2); y += .016 * rum(t * 8, seme + 3); fine = np.minimum(1, np.minimum(t, l - t) / (.18 * l)); nx, ny = -np.sin(dir_), np.cos(dir_)
    if velo > 0:
        w = velo * (rum(t * .42, seme + 4) * .9 + .35 * np.sign(rum(seme * 1.3, 9))) * fine ** .7; q = np.linspace(0, 1, int(velo * px * 2.2))[None]; ve = (1 - q) ** 1.25 * (.34 + .16 * rum(t * 2.1, seme + 5)[:, None] + .10 * rum(t[:, None] * 5 + q * 3, seme + 6)) + .16 * np.exp(-((q - .97) / .035) ** 2); metti(A, x[:, None] + nx[:, None] * w[:, None] * q, y[:, None] + ny[:, None] * w[:, None] * q, np.clip(ve * forza, 0, 1) * np.minimum(1, np.abs(w)[:, None] * 5))
    r = np.linspace(-1, 1, max(3, int(largo * px * 3)))[None]; g = largo * (.55 + .45 * rum(t * 1.3, seme + 7)) * (.25 + .75 * fine); metti(K, x[:, None] + nx[:, None] * g[:, None] * r * .5, y[:, None] + ny[:, None] * g[:, None] * r * .5, (1 - r ** 2 * .55) * forza * (.55 + .45 * fine[:, None])); return x, y, dir_
s = 1
for i in range(8): # the great ones, across the whole tile
    x, y, d = crepa(rg.uniform(0, M, 2), rg.uniform(0, 2 * math.pi), rg.uniform(9, 15), .055, 1.15, 1., s); s += 10
    for j in range(3): k = int(rg.uniform(.1, .9) * len(x)); crepa((x[k], y[k]), d[k] + rg.choice([-1, 1]) * rg.uniform(.5, 1.3), rg.uniform(1.4, 4.2), .036, .55, .8, s, .6); s += 10
for i in range(26): crepa(rg.uniform(0, M, 2), rg.uniform(0, 2 * math.pi), rg.uniform(.9, 3.2), .022, .30 if i % 3 == 0 else 0, .55, s, .7); s += 10
Y, X = np.mgrid[0:W, 0:W] / px; B = np.zeros((W, W))
for c in range(26): # the bubbles: little columns, one over the other, seen slightly from the side
    p = rg.uniform(0, M, 2); v = rg.uniform(-1, 1, 2) * .10
    for b in range(rg.integers(4, 12)):
        q = p + v * b + rg.normal(0, .025, 2); r = rg.uniform(.018, .07) * (1 - b * .04); i0, j0 = int((q[0] - r * 1.6) * px), int((q[1] - r * 1.6) * px); n = int(r * 3.2 * px) + 2; ii, jj = np.meshgrid(np.arange(i0, i0 + n), np.arange(j0, j0 + n)); d = np.hypot(ii / px - q[0], jj / px - q[1]) / r; np.maximum.at(B, (np.mod(jj, W), np.mod(ii, W)), np.clip((1.08 - d) * 9, 0, 1) * (.38 + .55 * np.clip(d, 0, 1) ** 4))
def sfoca(Z, r): f = np.fft.fftfreq(W) * W; G = np.exp(-2 * (math.pi * r / W) ** 2 * (f[:, None] ** 2 + f[None] ** 2)); return np.real(np.fft.ifft2(np.fft.fft2(Z) * G))
Z = np.maximum(sfoca(A, .030 * px), 0) * .92; Z = 1 - (1 - np.clip(Z, 0, 1)) * (1 - np.clip(sfoca(K, .9) * .95, 0, 1)) * (1 - np.clip(sfoca(B, .7) * .8, 0, 1)); Z = Z.reshape(L, S, L, S).mean((1, 3)); print('media %.3f, oltre meta %.3f' % (Z.mean(), (Z > .5).mean()))
b = oiio.ImageBuf(oiio.ImageSpec(L, L, 3, oiio.UINT8)); b.set_pixels(oiio.ROI(0, L, 0, L, 0, 1, 0, 3), np.ascontiguousarray(np.clip(np.repeat(Z[..., None], 3, 2), 0, 1).astype(np.float32))); assert b.write(OUT), b.geterror()
