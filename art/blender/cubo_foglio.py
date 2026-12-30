# cubo_foglio.py <cartella> <uscita.webp> [qualita'] : i 40 fotogrammi di cubo_calopsita.py in un foglio solo; bordi puliti, colori piu' forti e continuati sotto il bordo trasparente
import sys, numpy as np; from PIL import Image, ImageFilter
W, out = sys.argv[1:3]; NX, NY, L = 8, 5, 192; F = Image.new('RGBA', (NX * L, NY * L))
def sfuma(x, r): # box blur of a float picture
    p = np.pad(x, ((r + 1, r), (r + 1, r)), mode='constant'); c = p.cumsum(0).cumsum(1); n = 2 * r + 1; return (c[n:, n:] - c[:-n, n:] - c[n:, :-n] + c[:-n, :-n]) / (n * n)
def pulisci(im):
    a = np.asarray(im).astype(np.float32); al = a[..., 3]; med = np.asarray(im.getchannel('A').filter(ImageFilter.MedianFilter(5))).astype(np.float32); piatto = np.abs(al - med) < 26; al2 = np.where(piatto, med, al)
    rgb = a[..., :3]; med3 = np.stack([np.asarray(Image.fromarray(rgb[..., k].astype(np.uint8)).filter(ImageFilter.MedianFilter(3))).astype(np.float32) for k in range(3)], -1); rgb = np.where((np.abs(rgb - med3).max(-1) < 14)[..., None], med3, rgb) # the grain, not the edges
    g = rgb @ np.array([0.30, 0.59, 0.11], np.float32); rgb = np.clip(g[..., None] + (rgb - g[..., None]) * 1.26, 0, 255); x = rgb / 255; rgb = 255 * np.clip(x + 0.30 * x * (1 - x) * (2 * x - 1) * 1.6, 0, 1) # stronger colours: at night, seen small, they would look washed out
    q = rgb * (al2[..., None] / 255); w = al2 / 255; col = rgb.copy(); pieno = al2 > 8
    for r in (2, 5, 12, 30):
        bq = np.stack([sfuma(q[..., k].astype(np.float64), r) for k in range(3)], -1); bw = sfuma(w.astype(np.float64), r); ok = (bw > 0.004) & ~pieno; col[ok] = bq[ok] / bw[ok][..., None]; pieno = pieno | ok
    return Image.fromarray(np.dstack([np.clip(col, 0, 255), al2]).astype(np.uint8), 'RGBA')
for i in range(NX * NY):
    F.paste(pulisci(Image.open(f'{W}/f{i:02d}.png').convert('RGBA')), (i % NX * L, i // NX * L))
F.save(out, quality=int(sys.argv[3]) if len(sys.argv) > 3 else 88, alpha_quality=92, method=6, exact=True); import os; print(out, os.path.getsize(out))
