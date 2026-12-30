# The clouds one bounces on in the island course: real little volumes (heaps of billows with finer billows on them), lit through and
# through by the sun and seen from the front. Saved as an atlas: red = light of the sun, green = light of the sky, alpha = how thick.
#   python3 nuvole.py <out.js> <preview.png>
import sys, io, base64, numpy as np
from scipy.ndimage import gaussian_filter, zoom
from scipy.spatial import cKDTree
from PIL import Image
from multiprocessing import Pool
def sposta(t, f, a): u = np.roll(t, 1, a); u[(0,) if a == 0 else (slice(None), 0)] = 0; return t * (1 - f) + u * f
def nuvola(seme, W, H, palle, SS=1.0):
    r = np.random.default_rng(seme); nx, ny, nz = W, H, 150; S = 2.0 / nx            # x from -1 to 1, y up from 0
    x = (np.arange(nx) + .5) * S - 1; y = (np.arange(ny) + .5) * S; z = (np.arange(nz) + .5) * S * 1.8 - nz * S * .9
    X, Y, Z = np.meshgrid(x, y, z, indexing='ij'); X, Y, Z = [a.astype(np.float32) for a in (X, Y, Z)]
    d = np.full(X.shape, 9, np.float32)
    for (cx, cy, cz, R, sy) in palle: d = np.minimum(d, (np.sqrt((X - cx)**2 + ((Y - cy) / sy)**2 + (Z - cz)**2) - R).astype(np.float32))
    ok = d < .16; P = np.stack([X[ok], Y[ok], Z[ok]], 1); b = np.zeros(len(P), np.float32)
    for c, a in ((.17, .105), (.075, .048), (.034, .022)):                             # billows on billows
        n = int(2.3 * (2 * ny * S * nz * S * 1.8) / c**3); Q = np.stack([r.uniform(-1.1, 1.1, n), r.uniform(-.1, ny * S + .1, n), r.uniform(z[0] - .1, z[-1] + .1, n)], 1)
        q = np.minimum(cKDTree(Q).query(P, workers=1)[0] / c, 1.2); b += a * (1 - q * 1.15).astype(np.float32)
    e = np.full(X.shape, 1, np.float32); e[ok] = d[ok] - b; e += .10 * np.exp(-(Y / .05)**2)                              # flat, frayed underneath
    D = np.clip(-e / .035, 0, 1) * 46
    # the sun comes from high up on the left, a little from the front
    A = np.zeros_like(D); t = np.zeros((nx, nz), np.float32); up = np.zeros_like(D); tu = np.zeros((nx, nz), np.float32)
    for j in range(ny - 1, -1, -1):
        A[:, j] = t; up[:, j] = tu; t = sposta(sposta(t + D[:, j] * S, .45, 0), .42, 1); tu = tu + D[:, j] * S
    luce = .50 * np.exp(-A * .95) + .30 * np.exp(-A * .22) + .20 * np.exp(-A * .05); up = gaussian_filter(up, (7, 2, 5)); cielo = .35 + .65 * np.exp(-up * .42); cielo *= .72 + .28 * np.clip(Y / (ny * S) * 1.6, 0, 1)
    T = np.ones((nx, ny), np.float32); L = np.zeros((nx, ny), np.float32); C = np.zeros((nx, ny), np.float32)
    for k in range(nz): a = 1 - np.exp(-D[:, :, k] * S * 1.8); L += T * a * luce[:, :, k]; C += T * a * cielo[:, :, k]; T *= 1 - a
    a = 1 - T; m = np.maximum(a, 1e-3); im = np.stack([L / m, C / m, a, a], 2)                                                  # blue: spare
    im[..., :2] = np.where((a > .02)[..., None], im[..., :2], .8); return np.flip(im.transpose(1, 0, 2), 0)
def mucchio(r, w, h, n, base=.10, piatto=False):
    P = []
    for i in range(n): u = r.uniform(-1, 1); R = r.uniform(.10, .19) * (1.15 - .45 * abs(u)); top = h * (1 - abs(u)**2.2) if not piatto else h * (1 - abs(u)**6); P.append((u * w, base + r.uniform(0, 1) * max(0, top - R), r.uniform(-.22, .22) * (1.1 - abs(u)), R, r.uniform(.8, 1)))
    return P
R = np.random.default_rng(5); L = []
L.append((1, 512, 208, mucchio(R, .70, .40, 46, .13, True)))                       # to bounce on: broad, with an even top
L.append((2, 512, 208, mucchio(R, .72, .38, 46, .13, True)))
L.append((3, 512, 400, [(c[0], c[1], c[2], c[3] * 1.25, c[4]) for c in mucchio(R, .62, 1.05, 60, .16)]))          # a tower
L.append((4, 512, 400, [(c[0] - .1 * c[1], c[1], c[2], c[3] * 1.3, c[4]) for c in mucchio(R, .66, .95, 56, .16)]))
L.append((5, 512, 200, mucchio(R, .78, .34, 30, .11)))                             # low and long
L.append((6, 512, 200, mucchio(R, .74, .40, 26, .12)))
L = Pool(4).starmap(nuvola, L)
A = np.zeros((1024, 1024, 4), np.float32); posti = [(0, 0), (512, 0), (0, 212), (512, 212), (0, 616), (512, 616)]
for im, (x, y) in zip(L, posti): A[y:y + im.shape[0], x:x + im.shape[1]] = im
A[..., 2] = 0; I = Image.fromarray((np.clip(A, 0, 1) * 255 + .5).astype(np.uint8), 'RGBA').crop((0, 0, 1024, 820)); b = io.BytesIO(); I.save(b, 'WEBP', quality=86, method=6, exact=True, alpha_quality=88)
open(sys.argv[1], 'w').write('// clouds: made by art/blender/isola/nuvole.py\nexport default "data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode() + '";\n'); print(len(b.getvalue()) // 1024, 'KB')
a = A[..., 3:]; sole = np.array([1., .97, .9]); omb = np.array([.45, .58, .82]); c = A[..., :1] * sole * 1.05 + A[..., 1:2] * omb * .55; sf = np.linspace(0, 1, 1024)[:, None, None] * .25 + np.array([.25, .5, .85]); Image.fromarray((np.clip(c * a + sf * (1 - a), 0, 1) * 255).astype(np.uint8)).crop((0, 0, 1024, 820)).save(sys.argv[2])
