"""La pelle del verme del deserto (game/verme.js): due anelli di placche d'arenaria, 15 m intorno x 5,4 m lungo il corpo, che si ripetono senza giunta; e il vetro venato delle ali della libellula.
Tutto calcolato qui da zero: un rilievo in metri, e da quello colore, luce negli angoli e normali. python pelle.py -- cartella -> pelle.webp, rilievo.webp, ala.webp"""
import numpy as np, cv2, sys, os
from scipy import ndimage as nd
from PIL import Image
O = sys.argv[sys.argv.index('--') + 1]; W, H, LU, LV = 1024, 512, 15.0, 5.4; g = np.random.default_rng(5)
fy, fx = np.meshgrid(np.fft.fftfreq(H) * H, np.fft.rfftfreq(W) * W, indexing='ij')
def nebbia(seme, a, b, e=1.6, lato=1.): # noise that repeats: between a and b waves per picture, longer along the rings if lato > 1
    r = np.random.default_rng(seme); k = np.hypot(fx * lato, fy * W / H * .5); F = (r.normal(size=k.shape) + 1j * r.normal(size=k.shape)) * np.where((k >= a) & (k <= b), np.maximum(k, 1.) ** -e, 0); n = np.fft.irfft2(F, s=(H, W)); return n / np.abs(n).max()
liscio = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); gira = lambda x, s: nd.gaussian_filter(x, s, mode='wrap')
v, u = np.meshgrid(np.arange(H) / H, np.arange(W) / W, indexing='ij'); n1, n2, n3, n4, n5 = nebbia(1, 2, 14, 1.3), nebbia(2, 8, 60, 1.1), nebbia(3, 30, 200, .9), nebbia(4, 120, 500, .4), nebbia(6, 3, 26, 1.2, 2.4)
# shingles: every ring lies over the next one towards the tail, and the back edge of each of its plates is an arc (v grows towards the tail)
NPL = 7; SEAM = [np.sort((np.arange(NPL) + g.uniform(-.20, .20, NPL) + off) / NPL % 1) for off in (.0, .5)]; uu = (u + .010 * n1 + .003 * n2) % 1; VV = v * 2 + .030 * n1 + .016 * n2; PL = []
for a in (0, 1):
    S = SEAM[a]; i = np.searchsorted(S, uu) % NPL; lo, hi = S[(i - 1) % NPL], S[i]; L = (hi - lo) % 1; z = (uu - lo) % 1; PL.append((i + NPL * a, z / L - .5, np.minimum(z, L - z) * LU))
ARCO = .34; B = lambda k: k + 1 - ARCO * np.abs(2 * PL[k % 2][1]) ** 2.3; A = np.zeros((H, W), int); t = np.zeros((H, W)); lungo = np.ones((H, W))
for k in (-1, 0, 1, 2):
    m = (VV > B(k - 1)) & (VV <= B(k)); A[m] = k % 2; lungo[m] = (B(k) - B(k - 1))[m]; t[m] = ((VV - B(k - 1)) / (B(k) - B(k - 1)))[m]
pick = lambda j: np.where(A == 0, PL[0][j], PL[1][j]); iP = pick(0).astype(int); centro = pick(1); d = pick(2)
off, tilt, tinta = g.uniform(-.03, .04, 2 * NPL)[iP], g.uniform(-.05, .05, 2 * NPL)[iP], g.uniform(-1, 1, 2 * NPL)[iP]
dietro = (1 - t) * lungo * LV / 2 # metres to its own back edge
bordo = liscio(0, .05, dietro); fianco = liscio(.0, .13, d + .035 * n3 + .05 * n2); corpo = np.minimum(bordo, .35 + .65 * fianco)
# layers of stone, worn one after the other
f = np.clip(t, 0, 1) ** 1.2 * .74 + .20 * n1 + .20 * n5 + .07 * n2 + tinta * .2; G = f * 10; st = G - np.floor(G); terr = (np.floor(G) + liscio(.62, 1., st)) / 9
crepe = np.exp(-(np.abs(nebbia(8, 2, 14, 1.1)) / .010) ** 2) * liscio(.05, .3, nebbia(9, 2, 9)) * .7; buchi = liscio(.34, .52, nebbia(10, 26, 90, .5)) * (n1 > -.1)
h = corpo * (.10 + off + tilt * centro * 2 + .24 * np.clip(t, 0, 1) ** .8 + .09 * np.sqrt(np.clip(1 - (2 * centro) ** 2, 0, 1))) + corpo * (.17 * terr + .026 * n2 + .016 * n3) - .05 * crepe * corpo - .04 * buchi * corpo + .005 * n4
h = gira(h, .8); px, py = LU / W, LV / H; gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / (2 * px); gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) / (2 * py); gy = np.clip(gy, -2.6, 2.6); gx = np.clip(gx, -2.6, 2.6)
N = np.dstack([-gx, gy, np.ones_like(h)]); N /= np.linalg.norm(N, axis=2, keepdims=True) # (the v of the picture runs down, the one of the surface up)
cavo = sum(w * (gira(h, s) - h) for w, s in ((1.2, 3), (1.4, 9), (1.2, 26))); ao = np.clip(1 - np.maximum(cavo, 0) * 4.2, .22, 1); spigolo = np.clip(-(gira(h, 2.2) - h) * 26, 0, 1)
C = lambda *c: (np.array(c) / 255.) ** 2.2; k = (np.floor(G) % 5) / 4; pal = np.stack([C(214, 160, 104), C(196, 128, 78), C(226, 184, 132), C(181, 104, 66), C(206, 146, 96)]); base = pal[(np.floor(G).astype(int) % 5)]; nxt = pal[((np.floor(G).astype(int) + 1) % 5)]
col = base + (nxt - base) * liscio(.80, 1., st)[..., None]; col = col * (1 + .13 * tinta + .22 * n2 + .12 * n3)[..., None]; col = col * .62 + .38 * C(203, 142, 92)
col = col * (ao ** 1.25)[..., None]; col = col + (C(236, 204, 160) - col) * (spigolo * .42)[..., None]; solco = np.clip(1 - corpo + .55 * liscio(.20, .0, t), 0, 1); col = col + (C(96, 54, 36) - col) * (solco * .58)[..., None]; polvere = liscio(.45, .95, solco) * liscio(-.3, .5, n2); col = col + (C(214, 164, 108) - col) * (polvere * .30)[..., None]; col = col * (1 - .5 * crepe * corpo)[..., None]
srgb = (np.clip(col, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8); Image.fromarray(srgb).save(O + '/pelle.webp', quality=80, method=6); Image.fromarray(((N * .5 + .5) * 255).round().astype(np.uint8)).save(O + '/rilievo.webp', quality=86, method=6); np.save(O + '/h.npy', h)

# ---------- the wing: veins like those of a leaf, thicker near the root, and glass between them (u: root -> tip, v: front edge -> back edge) ----------
W2, H2 = 640, 200; r = np.random.default_rng(3); P = []
for i in range(23):
    for j in range(7): P.append(((i + .5 + r.uniform(-.34, .34)) / 23 * W2, (j + .5 + r.uniform(-.34, .34)) / 7 * H2))
P = np.array(P); yy, xx = np.mgrid[0:H2, 0:W2]; D = np.stack([np.hypot((xx - p[0]) * .80, yy - p[1]) for p in P]); D.sort(0); ve = D[1] - D[0]; x, y = xx / W2, yy / H2
m = 1 - liscio(.6, 2.3, ve); L = np.zeros((H2, W2))
for k, (y0, y1, w) in enumerate(((.035, .05, 4.4), (.16, .30, 2.6), (.30, .58, 2.2), (.42, .86, 1.9))): L = np.maximum(L, 1 - liscio(w * .5, w, np.abs(y - (y0 + (y1 - y0) * x ** 1.3)) * H2))
fuori = np.minimum(np.minimum(y, 1 - y) * H2, (1 - x) * W2); orlo = 1 - liscio(1.2, 3.4, fuori); vena = np.maximum(np.maximum(m * (.95 - .35 * x), L), orlo); macchia = liscio(1, .55, np.hypot((x - .865) / .045, (y - .10) / .075))
arco = .5 + .5 * np.cos(6.283 * (np.array([0, .33, .62])[:, None, None] + x * 1.6 + y * 1.1 + nebbia(21, 2, 9)[:H2, :W2] * .5)); vet = np.stack([.72 + .26 * arco[0], .78 + .20 * arco[1], .74 + .24 * arco[2]], -1); ve_c = np.array([.30, .17, .07]); rgb = vet * (1 - vena[..., None]) + ve_c * vena[..., None]; rgb = rgb * (1 - macchia[..., None]) + np.array([.42, .16, .06]) * macchia[..., None]; al = np.clip(.30 + .68 * vena + .6 * macchia, 0, .97)
Image.fromarray((np.dstack([np.clip(rgb, 0, 1), al]) * 255).astype(np.uint8)).save(O + '/ala.webp', quality=82, method=6)
luce = np.clip(N @ (np.array([-.5, .55, .67]) / np.linalg.norm([-.5, .55, .67])), 0, 1); prova = np.clip(col * (.35 * ao[..., None] + 1.15 * luce[..., None]), 0, 1) ** (1 / 2.2); Image.fromarray((np.tile(prova, (2, 1, 1)) * 255).astype(np.uint8)).save(O + '/prova_pelle.jpg', quality=88); a = np.array(Image.open(O + '/ala.webp')).astype(float) / 255; Image.fromarray(((a[..., :3] * a[..., 3:] + np.array([.55, .74, .92]) * (1 - a[..., 3:])) * 255).astype(np.uint8)).save(O + '/prova_ala.jpg', quality=88)
print({f: os.path.getsize(O + '/' + f) for f in ('pelle.webp', 'rilievo.webp', 'ala.webp')}, 'rilievo', round(float(h.min()), 2), round(float(h.max()), 2))
