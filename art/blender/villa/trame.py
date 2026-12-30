# The surfaces of the villa, painted by numbers: every picture repeats without a seam. python trame.py [name ...] -> game/foto/villa_<name>.webp
import numpy as np, sys, os, math
from PIL import Image, ImageDraw, ImageFilter
from kit import RADICE, PI
OUT = RADICE + '/game/foto/'; R = np.random.default_rng(7)
def nub(h, w, a, b=None, p=1.6, seme=0): # tiling cloud noise, 0..1: a, b = size of its largest patches (in tiles of the picture), along x and y; p: how rough
    b = b or a; r = np.random.default_rng(seme); fy, fx = np.fft.fftfreq(h) * h, np.fft.rfftfreq(w) * w; k = np.sqrt((fx[None] / a) ** 2 + (fy[:, None] / b) ** 2); A = np.where(k > 0, 1 / np.maximum(k, 1) ** p, 0); A[0, 0] = 0
    n = np.fft.irfft2(A * np.exp(2j * PI * r.random((h, w // 2 + 1))), (h, w)); n = (n - n.mean()) / n.std(); return np.clip(.5 + n * .22, 0, 1)
def pres(n, x, y): # reads a tiling picture at any place (bilinear)
    h, w = n.shape[:2]; x, y = x % 1 * w, y % 1 * h; i, j = np.floor(x).astype(int), np.floor(y).astype(int); a, b = x - i, y - j; q = lambda q, r: n[r % h, q % w]
    if n.ndim == 3: a, b = a[..., None], b[..., None]
    return (q(i, j) * (1 - a) + q(i + 1, j) * a) * (1 - b) + (q(i, j + 1) * (1 - a) + q(i + 1, j + 1) * a) * b
mix = lambda a, b, k: a + (b - a) * (k if np.ndim(k) == 0 else np.asarray(k)[..., None]); ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); col = lambda *c: np.array(c, float) / 255
LEGNI = {'legno': .66, 'legno_c': .66, 'parquet': .52, 'tagliere': .42, 'assi': .62, 'pietra': .50} # real wood under a candle: red is about three times the blue (it was five to eight times, and every wooden thing glowed orange)
def vero(c, k=.66): L = np.clip(c, 0, 1) ** 2.2; g = (L @ np.array([.3, .59, .11]))[..., None]; return np.clip(g + (L - g) * k, 0, 1) ** (1 / 2.2)
def salva(n, c, q=82): c = np.clip(vero(c, LEGNI[n]) if n in LEGNI else c, 0, 1); im = Image.fromarray((c * 255 + .5).astype(np.uint8)); im.save(OUT + f'villa_{n}.webp', quality=q, method=6); print(n, im.size, os.path.getsize(OUT + f'villa_{n}.webp') // 1024, 'KB', 'media', (c.reshape(-1, 3).mean(0) * 255).round())
def griglia(h, w): return np.meshgrid((np.arange(w) + .5) / w, (np.arange(h) + .5) / h)
# wood: rings cut lengthwise, stretched along x; pores as short dark strokes. Returns a picture that tiles
def venature(h, w, giri=9, seme=1, chiaro=col(150, 96, 56), scuro=col(84, 47, 25)):
    X, Y = griglia(h, w); d = nub(h, w, 1.2, 3, 1.9, seme) - .5; e = nub(h, w, 1.5, 16, 1.6, seme + 1) - .5; f = Y * giri + d * 5.5 + e * .55; a = f - np.floor(f); r = ss(0, .75, a) * (1 - ss(.86, 1, a)); po = nub(h, w, 6, 190, .8, seme + 2); fi = nub(h, w, 3, 120, 1.0, seme + 3); c = mix(scuro, chiaro, .25 + .6 * r + .35 * (fi - .5)); c = c * (1 - .30 * ss(.60, .78, po))[..., None]; return c * (0.9 + .22 * nub(h, w, 2, 2, 1.8, seme + 4))[..., None]
def legno(): salva('legno', venature(512, 1024, 7, 11, col(134, 82, 46), col(70, 38, 20)))
def legno_c(): salva('legno_c', venature(512, 1024, 6, 31, col(196, 148, 96), col(142, 96, 56)))
def parquet(): # herringbone: blocks 1 x 6, two directions
    N = 1024; V = [venature(256, 1024, 2.4, 50 + k, col(168, 112, 66), col(104, 62, 34)) for k in range(4)]; X, Y = griglia(N, N); n = 12.0; x, y = X * n, Y * n; o = np.zeros((N, N, 3)); fuga = np.zeros((N, N)); L = 3
    # a herringbone of cells: (i + j) mod 2L tells which way the block of this cell lies
    i, j = np.floor(x).astype(int), np.floor(y).astype(int); k = (i - j) % (2 * L); oriz = k < L; ix = np.where(oriz, i - k, i); iy = np.where(oriz, j, j - (2 * L - 1 - k)); lu = np.where(oriz, x - ix, y - iy) / L; la = np.where(oriz, y - iy, x - ix); se = (np.where(oriz, ix % 12 * 31 + iy % 12 * 17, ix % 12 * 13 + iy % 12 * 47 + 5)) % 997; h = (se * .6180339) % 1; h2 = (se * .381966 * 7.3) % 1
    for q in range(4): m = (se % 4) == q; o[m] = pres(V[q], lu * .25 + h * 3, (la * .16 + h2))[m]
    o *= (.80 + .40 * h2)[..., None]; bo = np.minimum(np.minimum(la, 1 - la), np.minimum(lu, 1 - lu) * L); o *= (1 - .62 * ss(.045, .0, bo) - .10 * ss(.12, .03, bo))[..., None]; salva('parquet', o)
def vene(h, w, fondo, vena, seme, forza=1.0, quante=2.2): # marble: thin veins where a warped noise crosses its middle
    X, Y = griglia(h, w); a = nub(h, w, 2, 2, 1.9, seme); b = nub(h, w, 2, 2, 1.9, seme + 1); n = pres(nub(h, w, quante, quante, 1.7, seme + 2), X + (a - .5) * .35, Y + (b - .5) * .35); v = np.exp(-(np.abs(n - .5) / .012) ** .8) + .5 * np.exp(-(np.abs(n - .62) / .02) ** .9); n2 = pres(nub(h, w, 6, 6, 1.5, seme + 5), X + (a - .5) * .2, Y + (b - .5) * .2); v2 = np.exp(-(np.abs(n2 - .5) / .010)) * .35; ombra = ss(.3, .8, nub(h, w, 2, 3, 2, seme + 7)); c = mix(fondo, vena, np.clip((v + v2) * forza * (.25 + .9 * ombra), 0, 1)); return c * (.94 + .10 * nub(h, w, 3, 3, 1.6, seme + 9))[..., None]
def scacchi(): # the floor of the hall: white and black marble, 4 x 4 slabs, each cut from another place of the block, a small dark square at the corners
    N = 1024; W = vene(N, N, col(226, 221, 212), col(140, 134, 130), 3); B = vene(N, N, col(34, 33, 36), col(168, 160, 150), 23, .8); X, Y = griglia(N, N); i, j = np.floor(X * 4).astype(int), np.floor(Y * 4).astype(int); se = i * 7 + j * 13; h, h2 = (se * .618) % 1, (se * .273 + .4) % 1; fx, fy = X * 4 - i, Y * 4 - j; b = np.minimum(np.minimum(fx, 1 - fx), np.minimum(fy, 1 - fy)); nero = (i + j) % 2 == 1; c = np.where(nero[..., None], pres(B, X * .9 + h, Y * .9 + h2), pres(W, X * .9 + h, Y * .9 + h2)) * (.93 + .14 * h2)[..., None]; salva('scacchi', c * (1 - .55 * ss(.010, .002, b))[..., None], 80)
def marmo(): # white stone with long slanting clouds and a few fine grey veins: calm, it covers large walls
    N = 1024; X, Y = griglia(N, N); a, b_ = nub(N, N, 2, 2, 2.0, 71) - .5, nub(N, N, 2, 2, 2.0, 72) - .5; n = pres(nub(N, N, 2, 5, 1.9, 73), X + a * .22, Y + X + b_ * .22); nu = pres(nub(N, N, 2, 7, 1.7, 75), X + a * .1, Y + X + b_ * .1); v = np.exp(-(np.abs(n - .5) / .006) ** .9) * ss(.42, .75, nub(N, N, 3, 3, 1.8, 76))
    c = mix(col(229, 225, 218), col(200, 196, 191), .34 * ss(.40, .85, nu)); salva('marmo', mix(c, col(142, 138, 138), .55 * v), 80)
def tappeto(): # the runner: the full width across x; a quiet field, a border of two lines and a fret of small feathers; the weave
    W, H = 1024, 512; S = 2; im = Image.new('RGB', (W * S, H * S), (78, 45, 58)); d = ImageDraw.Draw(im); oro, scuro, crema = (176, 148, 98), (40, 26, 30), (202, 188, 158)
    chiaro, medio = (98, 62, 73), (88, 53, 65)
    def medaglione(cx, cy, k): # four lobes, a ring, a small star of four points
        r = 46 * k * S
        for a in range(4): x, y = cx + math.sin(a * PI / 2) * r * .74, cy - math.cos(a * PI / 2) * r * .74; d.ellipse([x - r * .62, y - r * .62, x + r * .62, y + r * .62], fill=chiaro)
        d.rectangle([cx - r * .62, cy - r * .62, cx + r * .62, cy + r * .62], fill=chiaro)
        for a in range(4): x, y = cx + math.sin(a * PI / 2) * r * .74, cy - math.cos(a * PI / 2) * r * .74; d.ellipse([x - r * .46, y - r * .46, x + r * .46, y + r * .46], fill=(78, 45, 58))
        d.rectangle([cx - r * .50, cy - r * .50, cx + r * .50, cy + r * .50], fill=(78, 45, 58)); d.ellipse([cx - r * .62, cy - r * .62, cx + r * .62, cy + r * .62], fill=medio); d.ellipse([cx - r * .50, cy - r * .50, cx + r * .50, cy + r * .50], fill=(78, 45, 58))
        d.polygon([(cx + math.sin(q * PI / 4) * r * (.42 if q % 2 == 0 else .14), cy - math.cos(q * PI / 4) * r * (.42 if q % 2 == 0 else .14)) for q in range(8)], fill=chiaro)
    medaglione(512 * S, 256 * S, 1.5)
    for x, y in ((300, 0), (300, 512), (724, 0), (724, 512)): medaglione(x * S, y * S, .85)
    for x, y in ((512, 0), (512, 512), (300, 256), (724, 256)): d.polygon([((x + a) * S, (y + b) * S) for a, b in ((0, -22), (14, 0), (0, 22), (-14, 0))], fill=chiaro)
    for sd in (0, 1):
        x = lambda a, b: [((a if not sd else 1024 - b) * S, 0), ((b if not sd else 1024 - a) * S, H * S)]
        d.rectangle(x(0, 14), fill=oro); d.rectangle(x(14, 84), fill=scuro); d.rectangle(x(84, 90), fill=oro); d.rectangle(x(98, 101), fill=oro)
        for k in range(8): # feathers in the border
            cy = (k + .5) * H / 8 * S; cx = (49 if not sd else 1024 - 49) * S; r = 23 * S
            for a in (-.62, 0, .62):
                pts = [(cx + math.sin(a) * r * q + math.cos(a) * w * r * .30, cy - math.cos(a) * r * q - math.sin(a) * -w * r * .30 + r * .45) for q, w in [(0, 0), (.35, .8), (.7, .9), (1.12, 0), (.7, -.9), (.35, -.8)]]; d.polygon(pts, fill=oro if a else crema)
            d.ellipse([cx - 3.4 * S, cy + r * .62, cx + 3.4 * S, cy + r * .62 + 7 * S], fill=crema)
    im = im.resize((W, H), Image.LANCZOS); c = np.asarray(im, float) / 255; X, Y = griglia(H, W); pelo = .5 + .5 * np.sin(X * W * PI / 2.0) * np.sin(Y * H * PI / 2.0 + (np.floor(X * W / 2) % 2) * PI); c = c * (.88 + .12 * pelo + .16 * (nub(H, W, 40, 40, .7, 5) - .5) + .10 * (nub(H, W, 4, 3, 1.8, 6) - .5))[..., None]; salva('tappeto', c, 80)
def damasco(): # wallpaper, almost grey: the tint comes from the wall. A tall motif of plumes and a crest, tone on tone
    N = 512; S = 3; im = Image.new('L', (N * S, N * S), 158); d = ImageDraw.Draw(im)
    def motivo(cx, cy, k):
        def petalo(a, l, w, oy, f, q=1.0): # rounded, wide near its tip
            P = [(l * x, w * math.sin(PI * x ** 1.7) ** .7) for x in np.linspace(0.02, 1, 26)]; g = lambda s: [(cx + (math.sin(a) * r + math.cos(a) * h * s) * k * S, cy + (oy - math.cos(a) * r + math.sin(a) * h * s) * k * S) for r, h in P]; d.polygon(g(1) + g(-1)[::-1], fill=f)
        for f, e in ((186, 1.0), (158, .74), (180, .46)):
            for a, l, w, oy in ((0, 72, 15, 0), (.58, 62, 14, 2), (-.58, 62, 14, 2), (1.18, 52, 12, 6), (-1.18, 52, 12, 6)): petalo(a, l * (1 - (1 - e) * .25), w * e, oy, f)
        for sd in (-1, 1): # two curls below
            for f, w in ((186, 7.0),): q = np.linspace(0, 1, 26); L = [(cx + sd * (6 + 36 * x + 9 * math.sin(x * 5)) * k * S, cy + (14 + 30 * math.sin(x * 2.6)) * k * S) for x in q]; d.line(L, fill=f, width=int(w * k * S), joint='curve'); x, y = L[-1]; r = 7.5 * k * S; d.ellipse([x - r, y - r, x + r, y + r], fill=f)
        d.ellipse([cx - 10 * k * S, cy - 2 * k * S, cx + 10 * k * S, cy + 20 * k * S], fill=192); d.ellipse([cx - 5 * k * S, cy + 3 * k * S, cx + 5 * k * S, cy + 15 * k * S], fill=158)
        for sd in (-1, 1): # the stems that join one crest to the next
            q = np.linspace(0, 1, 30); d.line([(cx + sd * (10 + 74 * math.sin(PI * x) ** 1.2) * k * S, cy + (52 - 178 * x) * k * S) for x in q], fill=184, width=int(4.5 * k * S))
    for (x, y) in [(0, 0), (1, 0), (0, 1), (1, 1), (.5, .5)]: motivo(x * N * S, y * N * S, 1.44)
    c = np.asarray(im.resize((N, N), Image.LANCZOS), float) / 255; X, Y = griglia(N, N); t = .5 + .5 * np.sin(Y * N * PI / 1.5); c = c * (.93 + .07 * t) + .05 * (nub(N, N, 3, 3, 1.8, 8) - .5); salva('damasco', np.repeat(c[..., None], 3, 2) * np.array([1, .985, .95]), 78)
def lino(): # table linen: warp and weft, a damask of small diamonds
    N = 512; X, Y = griglia(N, N); a, b = np.sin(X * N * PI / 2), np.sin(Y * N * PI / 2); t = np.where((np.floor(X * N / 2) + np.floor(Y * N / 2)) % 2 == 0, a * a, b * b); ro = np.abs((X * 4) % 1 - .5) + np.abs((Y * 4) % 1 - .5); m = ss(.30, .26, ro) * .035 - ss(.12, .09, ro) * .03; c = .865 + .05 * t + m + .05 * (nub(N, N, 60, 60, .8, 3) - .5) + .06 * (nub(N, N, 3, 3, 1.8, 4) - .5); salva('lino', c[..., None] * np.array([1.0, .985, .945]), 80)
def blocchi(N, righe, colonne, seme, base, fuga, irregolare=.12, giunto=.05): # courses of stones: returns colour and the distance from the joints
    X, Y = griglia(N, N); w1, w2 = nub(N, N, 5, 5, 1.6, seme + 1) - .5, nub(N, N, 5, 5, 1.6, seme + 2) - .5; y = Y * righe + w1 * .16; j = np.floor(y).astype(int); fy = y - j; j %= righe; r = np.random.default_rng(seme); off = r.random(righe); tagli = [np.sort((np.arange(colonne) + (r.random(colonne) - .5) * 2 * irregolare) / colonne) for _ in range(righe)]; x = (X + w2 * .03 / 1.0 + off[j] * .5) % 1; k = np.zeros((N, N), int); dx = np.full((N, N), 9.0)
    for q in range(righe):
        m = j == q; t = tagli[q]; ix = np.searchsorted(t, x[m]) % colonne; k[m] = ix + q * 37
        for c in t: d = np.abs(x[m] - c); dx[m] = np.minimum(dx[m], np.minimum(d, 1 - d))
    d = np.minimum(np.minimum(fy, 1 - fy), dx * righe); h = (k * .6180339) % 1; h2 = (k * .754877) % 1; return X, Y, d, h, h2
def pietra(): # the wall of the cellar: grey-ochre blocks, worn edges, damp stains
    N = 1024; X, Y, d, h, h2 = blocchi(N, 8, 4, 41, None, None); n = nub(N, N, 9, 9, 1.35, 42); g = nub(N, N, 60, 60, .8, 43); c = mix(col(132, 118, 98), col(98, 94, 88), h) * (.80 + .36 * h2)[..., None]; c = c * (.62 + .55 * n + .26 * (g - .5))[..., None]; c = mix(c, col(66, 60, 52), ss(.085, .02, d + (n - .5) * .05) * .85); c = mix(c, c * np.array([.62, .74, .58]), ss(.55, .85, nub(N, N, 3, 2, 1.8, 44)) * .7); salva('pietra', c, 80)
def lastre(): # flagstones: large, worn smooth
    N = 1024; X, Y, d, h, h2 = blocchi(N, 5, 4, 61, None, None, .2); n = nub(N, N, 7, 7, 1.5, 62); g = nub(N, N, 90, 90, .7, 63); c = mix(col(126, 120, 112), col(104, 104, 108), h) * (.86 + .24 * h2)[..., None]; c = c * (.76 + .38 * n + .18 * (g - .5))[..., None]; c = mix(c, col(52, 48, 44), ss(.040, .012, d + (n - .5) * .02) * .9); salva('lastre', c, 80)
def piastrelle(): # white tiles of the kitchen, laid like bricks
    N = 512; X, Y = griglia(N, N); r = np.floor(Y * 8); x = X * 4 + (r % 2) * .5; i = np.floor(x) % 4; fx, fy = x % 1, (Y * 8) % 1; d = np.minimum(np.minimum(fx, 1 - fx) * 2, np.minimum(fy, 1 - fy)); h = ((r * 7 + i * 3) * .618) % 1; b = ss(.04, .13, d); c = mix(col(150, 144, 132), col(232, 230, 222) * 1.0, ss(.025, .05, d)) * (.95 + .07 * h)[..., None]; c = c * (.90 + .10 * b + .05 * (nub(N, N, 6, 6, 1.6, 9) - .5))[..., None]; salva('piastrelle', c, 82)
def maiolica(): # the floor of the kitchen: blue and white tiles with a star of feathers
    N = 512; S = 3; im = Image.new('RGB', (N * S, N * S), (222, 216, 200)); d = ImageDraw.Draw(im); blu, ocra = (52, 82, 120), (188, 142, 74); q = N * S / 2
    for i in range(3):
        for j in range(3):
            cx, cy = i * q, j * q
            for k in range(8):
                a = k * PI / 4; l = q * (.46 if k % 2 else .40); w = q * .075; P = [(cx + math.cos(a) * l * t + math.sin(a) * w * math.sin(PI * t ** .8) * s, cy + math.sin(a) * l * t - math.cos(a) * w * math.sin(PI * t ** .8) * s) for s, T in ((1, np.linspace(.12, 1, 12)), (-1, np.linspace(1, .12, 12))) for t in T]; d.polygon(P, fill=blu if k % 2 == 0 else (96, 124, 152))
            d.ellipse([cx - q * .09, cy - q * .09, cx + q * .09, cy + q * .09], fill=ocra); 
    for i in range(2):
        for j in range(2):
            cx, cy = (i + .5) * q, (j + .5) * q; d.ellipse([cx - q * .15, cy - q * .15, cx + q * .15, cy + q * .15], outline=blu, width=int(q * .03)); d.ellipse([cx - q * .06, cy - q * .06, cx + q * .06, cy + q * .06], fill=ocra)
    c = np.asarray(im.resize((N, N), Image.LANCZOS), float) / 255; X, Y = griglia(N, N); fx, fy = (X * 2) % 1, (Y * 2) % 1; b = np.minimum(np.minimum(fx, 1 - fx), np.minimum(fy, 1 - fy)); c = mix(c, col(118, 110, 98), ss(.014, .005, b)); n = nub(N, N, 5, 5, 1.6, 12); c = mix(c, col(190, 180, 160), .25 + .25 * n) * (.90 + .16 * nub(N, N, 30, 30, 1, 13))[..., None]; salva('maiolica', c, 80)
def tagliere(): # a thick wooden worktop glued from long strips
    N = 512; V = [venature(256, 1024, 2, 150 + k, col(202, 154, 100), col(158, 108, 64)) for k in range(3)]; X, Y = griglia(N, N); r = np.floor(Y * 10).astype(int); off = (r * .37) % 1; x = X * 2 + off; i = np.floor(x).astype(int) % 2; se = r * 5 + i * 3; h = (se * .618) % 1; o = np.zeros((N, N, 3))
    for q in range(3): m = se % 3 == q; o[m] = pres(V[q], (x * .5 + h * 2), (Y * 10 % 1) * .14 + h * 3.3)[m]
    fy = (Y * 10) % 1; fx = x % 1; b = np.minimum(np.minimum(fy, 1 - fy), np.minimum(fx, 1 - fx) * 5); salva('tagliere', o * (.84 + .30 * h)[..., None] * (1 - .45 * ss(.06, .01, b))[..., None], 80)
def assi(): # the boards of the attic: old, grey, with gaps, knots and nails
    N = 1024; V = [venature(256, 1024, 2.2, 250 + k, col(150, 122, 94), col(92, 70, 52)) for k in range(4)]; X, Y = griglia(N, N); n = 6; r = np.floor(Y * n).astype(int); off = (r * .43) % 1; x = X + off; i = np.floor(x).astype(int); se = r * 3 + 1; h = (se * .618) % 1; o = np.zeros((N, N, 3)); fy = (Y * n) % 1
    for q in range(4): m = se % 4 == q; o[m] = pres(V[q], X + h, fy * .22 + h * 3.1)[m]
    b = np.minimum(fy, 1 - fy); t = np.abs((x % 1) - .5) * 2; g = nub(N, N, 3, 3, 1.8, 260); o = mix(o, col(128, 118, 106), .28 + .3 * g) * (.80 + .34 * h)[..., None]; o *= (1 - .75 * ss(.035, .008, b) - .18 * ss(.10, .03, b))[..., None]; ch = ((np.abs((X * 4 + off) % 1 - .5) - .0) * 6) ** 2 + ((np.minimum(np.abs(fy - .22), np.abs(fy - .78))) * 24) ** 2 * .12; o *= (1 - .6 * ss(.030, .010, ch))[..., None]; salva('assi', o, 80)
def intonaco(): N = 512; c = .90 + .10 * (nub(N, N, 3, 3, 1.8, 90) - .5) + .07 * (nub(N, N, 40, 40, 1.0, 91) - .5); salva('intonaco', c[..., None] * np.array([1, .985, .955]), 76)
def velluto(): N = 256; c = .80 + .16 * (nub(N, N, 60, 8, .8, 95) - .5) + .10 * (nub(N, N, 3, 3, 1.8, 96) - .5); salva('velluto', np.repeat(c[..., None], 3, 2), 78)
def libri(): # the backs of the books: 16 across, 4 down; every one with its colour, its bands, its label in gold
    W, H = 1024, 1024; S = 2; im = Image.new('RGB', (W * S, H * S)); d = ImageDraw.Draw(im); r = np.random.default_rng(15); cw, ch = W * S / 16, H * S / 4; TINTE = [(92, 28, 24), (30, 54, 42), (28, 38, 66), (96, 62, 32), (58, 34, 24), (120, 88, 50), (64, 24, 38), (40, 44, 46), (140, 116, 82), (84, 74, 34), (52, 66, 74), (112, 46, 26)]
    for j in range(4):
        for i in range(16):
            x0, y0 = i * cw, j * ch; c = TINTE[r.integers(len(TINTE))]; oro = [(200, 160, 88), (176, 138, 74), (214, 190, 140)][r.integers(3)]; d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=c); n = int(r.integers(3, 6)); fam = r.integers(3)
            for k in range(n + 1):
                y = y0 + ch * (.05 + .90 * k / n); d.rectangle([x0, y - 2.2 * S, x0 + cw, y + 2.2 * S], fill=tuple(int(v * .72) for v in c)); d.rectangle([x0, y - 4 * S, x0 + cw, y - 3 * S], fill=oro); d.rectangle([x0, y + 3 * S, x0 + cw, y + 4 * S], fill=oro)
            k = 1 if n > 3 else 0; y = y0 + ch * (.05 + .90 * (k + .5) / n); hh = ch * .90 / n * .36
            if fam != 2: d.rectangle([x0 + cw * .14, y - hh, x0 + cw * .86, y + hh], fill=tuple(int(v * .5) for v in c), outline=oro, width=S)
            for q in range(3): lx = cw * r.uniform(.16, .30); d.rectangle([x0 + cw * .5 - lx, y - hh * .6 + q * hh * .5, x0 + cw * .5 + lx, y - hh * .6 + q * hh * .5 + 2 * S], fill=oro)
            for q in range(n):
                if q != k and fam == 0: yy = y0 + ch * (.05 + .90 * (q + .5) / n); e = cw * .13; d.polygon([(x0 + cw / 2, yy - e * 1.5), (x0 + cw / 2 + e, yy), (x0 + cw / 2, yy + e * 1.5), (x0 + cw / 2 - e, yy)], fill=oro)
    c = np.asarray(im.resize((W, H), Image.LANCZOS), float) / 255; X, Y = griglia(H, W); fx = (X * 16) % 1; tondo = .42 + .62 * np.sin(PI * np.clip(fx, 0, 1)) ** .6; c = c * tondo[..., None] * (.80 + .34 * nub(H, W, 30, 12, 1.1, 16))[..., None]; salva('libri', c, 80)
if __name__ == '__main__':
    N = sys.argv[1:] or 'legno legno_c parquet scacchi marmo tappeto damasco lino pietra lastre piastrelle maiolica tagliere assi intonaco velluto libri'.split()
    for n in N: globals()[n]()
