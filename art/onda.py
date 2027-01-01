# The foam of the great hollow wave of the island (game/onde.js): a tile without seams, threads of white that close into cells, as on the face of a breaking wave.
# Every value is also how much of the tile is darker than it: a threshold of .8 leaves one fifth of foam.
#   python -I art/onda.py <folder>      -> schiuma.webp, taken into game/modelli/geyser.json by art/geyser_pacco.py
import sys, numpy as np, OpenImageIO as oiio
D = sys.argv[1]; N = 512; R = np.random.default_rng(23); sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); Y, X = np.meshgrid(np.arange(N) / N, np.arange(N) / N, indexing='ij')
def vn(n, x=X, y=Y): # soft noise, n cells a side, closed on itself
    g = R.random((n, n)); i, j = np.floor(y * n).astype(int), np.floor(x * n).astype(int); a, b = y * n - i, x * n - j; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b); q = lambda p, r: g[(i + p) % n, (j + r) % n]; return (q(0, 0) * (1 - b) + q(0, 1) * b) * (1 - a) + (q(1, 0) * (1 - b) + q(1, 1) * b) * a
def celle(nx, ny, x, y): # distance between the two nearest seeds: 0 on the threads
    gx, gy = R.random((ny, nx)) * .9 + .05, R.random((ny, nx)) * .9 + .05; i, j = np.floor(y * ny).astype(int), np.floor(x * nx).astype(int); f1, f2 = np.full(x.shape, 9.), np.full(x.shape, 9.)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1): p, q = (i + a) % ny, (j + b) % nx; d = np.hypot(j + b + gx[p, q] - x * nx, i + a + gy[p, q] - y * ny); f2 = np.where(d < f1, f1, np.minimum(f2, d)); f1 = np.minimum(f1, d)
    return f2 - f1
w = lambda k, n: ((vn(n) - .5) * k, (vn(n) - .5) * k); ax, ay = w(.10, 5); bx, by = w(.045, 13); x, y = X + ax + bx, Y + ay + by; grumi = vn(4) * .5 + vn(9) * .3 + vn(21) * .2
F = .52 * sm(.34, .0, celle(7, 5, x, y)) * (.35 + 1.1 * grumi) + .30 * sm(.36, .0, celle(15, 11, x + .3, y)) * (.3 + 1.2 * vn(6)) + .16 * sm(.40, .0, celle(34, 26, x, y + .2)) + .22 * sm(.52, .72, grumi) + .07 * vn(64) + .05 * vn(128)
o = np.argsort(F.ravel()); Q = np.empty(N * N, np.float32); Q[o] = np.linspace(0, 1, N * N); Q = Q.reshape(N, N)
b = oiio.ImageBuf(oiio.ImageSpec(N, N, 3, oiio.UINT8)); b.set_pixels(oiio.ROI(0, N, 0, N, 0, 1, 0, 3), np.ascontiguousarray(np.repeat(Q[:, :, None], 3, 2), np.float32)); b.specmod().attribute('Compression', 'webp:72'); b.write(D + '/schiuma.webp'); b.specmod().attribute('Compression', 'jpeg:90'); b.write(D + '/schiuma.jpg')
import os; print('schiuma', os.path.getsize(D + '/schiuma.webp') // 1024, 'KB')
