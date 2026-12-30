# The water of the great fall: thousands of lumps of water that break away, each with a round head and a torn veil behind it, heaped up into
# a relief and lit from above on the left. The picture repeats on both sides. Across: 16 m. Upwards: 3 s of falling (later water is higher up).
#   red = light on the relief, green = how thick the water is, blue = loose drops and threads.      python3 acqua_che_cade.py <out.js> <preview.png>
import sys, io, base64, numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from PIL import Image
W, H = 512, 1024; r = np.random.default_rng(11); X, Y = np.meshgrid(np.arange(W), np.arange(H))
def rum(fx, fy, k): # smooth noise that repeats, fx and fy cells across the picture
    g = np.random.default_rng(k).random((fy, fx)); return map_coordinates(g, [(Y / H * fy) % fy, (X / W * fx) % fx], order=3, mode='grid-wrap')
def fili(fx, fy, k): return rum(fx, fy, k) * .5 + rum(fx * 2, fy * 2, k + 1) * .3 + rum(fx * 4, fy * 3, k + 2) * .2
onda = (rum(5, 6, 1) - .5) * 26 + (rum(14, 14, 2) - .5) * 9                                                 # the threads are never straight
def lungo(a): return map_coordinates(a, [Y, (X + onda) % W], order=1, mode='grid-wrap')
velo = lungo(fili(46, 5, 5)) * .55 + lungo(fili(120, 9, 9)) * .45; h = .75 * (velo - .5) + .55 * (lungo(rum(9, 4, 14)) - .5)
D = np.zeros((H, W)); gocce = np.zeros((H, W))
def timbro(A, cx, cy, w, l, a, seme):
    # head at cy, the veil goes back (upwards, +y) for l
    x0, x1, y0, y1 = int(cx - w * 2.2), int(cx + w * 2.2) + 1, int(cy - w * 1.6), int(cy + l) + 1; yy, xx = np.mgrid[y0:y1, x0:x1].astype(float); dy = yy - cy; dx = (xx - cx) / w; q = np.clip(dy / l, 0, 1)
    larg = 1 + .9 * q; testa = np.where(dy < 0, np.sqrt(np.clip(1 - (dy / (w * 1.5))**2, 0, 1)), 1.0); f = np.exp(-(dx / larg)**2 * 1.8) * testa * (1 - q)**1.5; n = map_coordinates(FINE, [(yy * .35 + seme * 37) % H, (xx * 1.0 + seme * 91) % W], order=1, mode='grid-wrap'); f = f * (1 - .85 * q * n * 1.4).clip(0, 1); np.maximum.at(A, (yy.astype(int) % H, xx.astype(int) % W), a * f)
FINE = fili(110, 40, 30); FINE = (FINE - FINE.min()) / np.ptp(FINE)
for i in range(1500): w = 2.2 + 9 * r.random()**3.2; timbro(D, r.random() * W, r.random() * H, w, w * (7 + 11 * r.random()), .45 + .55 * r.random(), i)
for i in range(2600): w = .7 + 1.0 * r.random()**2; timbro(gocce, r.random() * W, r.random() * H, w, w * (3 + 12 * r.random()), .35 + .65 * r.random(), i)
grumi = map_coordinates(D, [Y, (X + onda * .6) % W], order=1, mode='grid-wrap'); wr = dict(mode='wrap')
Z = 1.0 * h + 1.15 * grumi + .30 * (fili(150, 60, 50) - .5) + .18 * gocce; Zs = gaussian_filter(Z, (1.6, .8), **wr); gx = np.gradient(np.pad(Zs, 1, 'wrap'), axis=1)[1:-1, 1:-1]; gy = np.gradient(np.pad(Zs, 1, 'wrap'), axis=0)[1:-1, 1:-1]
cav = Zs - gaussian_filter(Z, (34, 9), **wr); luce = .52 + 2.3 * gx - 2.2 * gy + .42 * cav + .16 * (Zs - Zs.mean()); luce = np.clip(luce, 0, 1.15); luce = (luce - np.percentile(luce, 1)) / (np.percentile(luce, 99.3) - np.percentile(luce, 1))
sp = np.clip(.42 + .55 * h + .75 * gaussian_filter(grumi, (3, 1), **wr), 0, 1); sp = (sp - np.percentile(sp, 1)) / (np.percentile(sp, 99) - np.percentile(sp, 1))
im = np.stack([luce, sp, np.clip(gocce * 1.1 + .35 * np.clip(grumi - .45, 0, 1), 0, 1)], 2); im = (np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)[::-1]                     # v goes up in the picture
I = Image.fromarray(im); b = io.BytesIO(); I.save(b, 'WEBP', quality=80, method=6); open(sys.argv[1], 'w').write('// falling water: made by art/blender/isola/acqua_che_cade.py\nexport default "data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode() + '";\n'); print(len(b.getvalue()) // 1024, 'KB')
o = Image.new('RGB', (W * 3 + 20, H)); [o.paste(Image.fromarray(im[..., k]).convert('RGB'), (k * (W + 10), 0)) for k in range(3)]; o.save(sys.argv[2])
