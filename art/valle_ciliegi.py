# From the render to the picture: haze by distance, a warm light, a soft curve. python valle_ciliegi.py <folder> <out.webp|png> [quality]
import sys, numpy as np; from PIL import Image
D, OUT = sys.argv[1], sys.argv[2]; Q = int(sys.argv[3]) if len(sys.argv) > 3 else 86
c = np.load(D + '/col.npy').astype(np.float64); p = np.load(D + '/prof.npy').astype(np.float64); a = c[..., 3:4]; col = c[..., :3] / np.maximum(a, 1e-4); d = p[..., :1] / np.maximum(p[..., 3:4], 1e-4) # km
v = 1 - np.exp(-np.maximum(0, d - 0.12) / np.array([15.5, 11.5, 8.2])) * 0.92 # the blue goes first
H = col.shape[0]; lat = np.linspace(14, -10, H)[:, None, None]; foschia = np.array([0.50, 0.665, 0.90]) * 0.95
col = col * 1.02 * (1 - v) + foschia * v
g = (col * np.array([0.3, 0.55, 0.15])).sum(-1, keepdims=True); col = np.maximum(0, g + (col - g) * 1.26)
col = np.clip(col, 0, None); col = col * (1 + col / 2.6 ** 2) / (1 + col * 0.42); s = np.where(col <= 0.0031308, col * 12.92, 1.055 * np.clip(col, 1e-6, None) ** (1 / 2.4) - 0.055)
im = np.concatenate([np.clip(s, 0, 1), np.clip(a, 0, 1)], -1); i = Image.fromarray((im * 255 + 0.5).astype(np.uint8), 'RGBA')
if OUT.endswith('.webp'): i.save(OUT, quality=Q, method=6, alpha_quality=90)
else: b = Image.new('RGBA', i.size, (150, 190, 232, 255)); b.alpha_composite(i); b.convert('RGB').save(OUT)
print(i.size)
