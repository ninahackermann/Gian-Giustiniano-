# «Il vassoio» (the silver tray over the cup of hot chocolate): what the chaser's burin and the painter's brush draw, as numbers and not as pictures taken from somewhere.
#   python -I art/vassoio_piume.py <folder>
# piuma.png (512 x 924, goes on for ever both ways): one feather of the corolla engraved on the tray. R, G how the silver is turned, B how deep and dark the cut is. The tray is read as a flower: 32 feathers a ring,
#   five rings, every ring 1.425 times the one inside it (so the map is angle x logarithm of the radius, and no feather is ever stretched); the tips of a ring lie on the roots of the next, half a step aside.
# ghirlanda.png (1024 x 256, goes on for ever across): the painted band under the rim of the cup. R the blue of the brush, G the gold, B the lighter strokes inside the blue
import sys, math, numpy as np, OpenImageIO as oiio
D = sys.argv[1]; SS = 3; sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); rng = np.random.default_rng(4)
def scrivi(nome, A): b = oiio.ImageBuf(oiio.ImageSpec(A.shape[1], A.shape[0], 3, oiio.UINT8)); b.set_pixels(oiio.ROI(0, A.shape[1], 0, A.shape[0], 0, 1, 0, 3), np.ascontiguousarray(np.clip(A, 0, 1).astype(np.float32))); assert b.write(f'{D}/{nome}'), b.geterror(); print(nome, A.shape)
def media(A): h, w = A.shape[:2]; return A.reshape(h // SS, SS, w // SS, SS, -1).mean((1, 3))
def onde(x, seme, n=5): g = np.random.default_rng(seme); return sum(np.sin(x * (k + 1) * 2.1 + g.random() * 6.28) * (.6 ** k) for k in range(n)) # a hand that is never quite still
# ---------- the feather ----------
W, H = 512, 924; RAP = H / W; w, h = W * SS, H * SS; PIU = 8; X, Y = np.meshgrid((np.arange(w) + .5) / w - .5, 1 - (np.arange(-PIU, h + PIU) + .5) / h) # (some rows more at both ends, so that the slopes do not see the edge) y grows outwards: the first row of the picture is the far end
def penna(x, y): # one feather, its root at y = -.05, its tip at y = 1.42: how high, how dark, where it is
    L0, L1 = -.05, 1.42; t = np.clip((y - L0) / (L1 - L0), 0, 1); a = np.abs(x); lato = np.sign(x)
    largo = .530 * np.clip(t / .50, 0, 1) ** .55 * np.clip(1 - np.clip((t - .56) / .44, 0, 1) ** 2.5, 0, 1) ** .58 # half of its width
    bordo = largo * (1 + .012 * onde(y * 7 + lato * 2, 3)); dentro = (bordo - a) # > 0 inside
    asse = .030 * (1 - .80 * t) + .003; q = np.clip(a / np.maximum(bordo, 1e-4), 0, 1)
    s = y * RAP - .62 * a ** .86 - .10 * a # along a barb this stays the same
    passo = 1 / 30.; f = (s / passo + .18 * onde(s * 3.1 + lato, 7)); k = f - np.floor(f); tacca = np.exp(-((k - .5) / .17) ** 2) # the cuts between the barbs, thinner towards the shaft
    fondo = tacca * sm(asse * 1.3, asse * 1.3 + .05, a) * (.45 + .55 * q)
    fessure = np.zeros_like(x) # where the barbs have come apart
    for y0, l, pr in ((.64, 1, .55), (.86, -1, .62), (1.07, 1, .50), (1.20, -1, .42)): s0 = y0 * RAP - .62 * .30 ** .86 - .03; d = np.abs(s - s0); ap = .020 * np.clip((q - (1 - pr)) / pr, 0, 1) ** 1.3; fessure = np.maximum(fessure, np.where(lato == l, sm(ap + .006, ap * .4, d) * (ap > .0006), 0))
    alto = .16 * (1 - q ** 2.4) + .10 * t + .0055 * np.cos(f * 6.283) * sm(asse, asse + .04, a) * (1 - .4 * q) # a soft back, every barb a little round
    alto += .070 * np.sqrt(np.clip(1 - (a / asse) ** 2, 0, 1)) * (1 - .55 * t) # the shaft
    riga = np.exp(-((a - asse * 1.25) / .0035) ** 2) * (t < .97); alto -= .010 * fondo + .030 * riga + .060 * fessure
    buio = np.clip(.50 * fondo + .70 * riga + .95 * fessure, 0, 1); return alto, buio, dentro
Z = np.full(X.shape, -.30); B = np.zeros(X.shape)
def posa(x, y, su): # lay a feather on what there is: it throws a thin dark line round itself
    global Z, B; a, b, d = penna(x, y); dentro = sm(-.0015, .0015, d); ombra = np.exp(-np.clip(-d, 0, 1) / .016) * (d < .002) * (y > .2); B = np.maximum(B, .80 * ombra); orlo = np.exp(-(d / .0050) ** 2) * (y > .1); Z = Z * (1 - dentro) + (su + a - .05 * np.exp(-np.clip(d, 0, 1) / .010)) * dentro; B = B * (1 - dentro) + np.maximum(b, .55 * orlo) * dentro
for dx in (-1, 0, 1): posa(X - dx, Y, 0.) # the ring itself
for dx in (-.5, .5): posa(X - dx, Y + 1, .22) # the tips of the ring inside, half a step aside
ry, rx = np.gradient(np.pad(Z, ((0, 0), (2, 2)), 'wrap')); rx, ry, B = rx[PIU:-PIU, 2:-2] * w, -ry[PIU:-PIU, 2:-2] * w, B[PIU:-PIU]; K = .30; nx, ny = -rx * K, -ry * K; l = np.sqrt(nx * nx + ny * ny + 1); A = media(np.stack([nx / l * .5 + .5, ny / l * .5 + .5, B], -1)); scrivi('piuma.png', A); print('tilt', np.abs(A[..., :2] - .5).mean(), 'dark', A[..., 2].mean())
# ---------- the garland: a stem that waves along, feathers that lean the way it goes, above and below, a golden berry between them; two lines of gold over it, one under ----------
W, H = 1024, 256; w, h = W * SS, H * SS; X, Y = np.meshgrid((np.arange(w) + .5) / w * 4, 1 - (np.arange(h) + .5) / h); R, G, L = np.zeros((h, w)), np.zeros((h, w)), np.zeros((h, w)) # 4 x 1 (the height is the unit)
for y0, sp in ((.935, .026), (.865, .008), (.075, .012)): G = np.maximum(G, sm(sp + .004, sp - .004, np.abs(Y - y0 - .0016 * onde(X * math.pi / 2, 5, 3))))
def pennello(cx, cy, ang, lung, larg, curva, forza=1.): # a small feather made of strokes of the brush
    global R, L
    for k in (-4, 0, 4):
        dx, dy = X - cx - k, Y - cy; c, s = math.cos(ang), math.sin(ang); u = (dx * c + dy * s) / lung; v = (-dx * s + dy * c) / lung; v = v - curva * u * u
        m = (u > -.1) & (u < 1.1); q = np.clip(u, 0, 1); b = larg * np.clip(q / .35, 0, 1) ** .6 * np.clip(1 - np.clip((q - .45) / .55, 0, 1) ** 2, 0, 1) ** .6; e = np.abs(v) / np.maximum(b, 1e-4); d = (1 - e) * b
        barba = .5 + .5 * np.cos((u * 1.0 - .75 * np.abs(v)) * 78); I = sm(.001, .013, d) * m; R = np.maximum(R, I * forza * (.52 + .40 * (1 - q) + .26 * barba * e)); L = np.where(I > .5, .55 * barba * (1 - .4 * e), L); ax = np.exp(-(np.abs(v) / (.012 * (1.2 - q))) ** 2) * (u > -.16) * (u < .93); R = np.maximum(R, ax * .98)
stelo = lambda x: .47 + .055 * np.sin(x * math.pi); R = np.maximum(R, sm(.011, .005, np.abs(Y - stelo(X))) * .92)
for i in range(8):
    c, su = i * .5 + .10, 1 if i % 2 == 0 else -1; y0 = float(stelo(c)); pennello(c, y0, math.radians(su * 40), .40, .20, su * .38); pennello(c + .03, y0, math.radians(-su * 34), .27, .18, -su * .30, .80)
    ax, ay, bx, by = c + .24, float(stelo(c + .24)), c + .37, float(stelo(c + .24)) - su * .17
    for dx in (-4, 0, 4):
        q = np.hypot(X - bx - dx, Y - by); G = np.maximum(G, sm(.034, .024, q)); k = np.clip(((X - dx - ax) * (bx - ax) + (Y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1); R = np.maximum(R, sm(.0075, .003, np.hypot(X - dx - ax - k * (bx - ax), Y - ay - k ** 1.7 * (by - ay))) * .85)
scrivi('ghirlanda.png', media(np.stack([np.clip(R, 0, 1) * (1 - G), G, L * (R > .1)], -1)))
