# The whale of the lighthouse course: a humpback, sculpted as one distance field (body, hump, bumps on the snout, pleats under the throat,
# long knobbly flippers, flukes), turned into a mesh, thinned, coloured.   python3 balena.py <out.js> [preview.png]
import sys, os, base64, numpy as np
from skimage.measure import marching_cubes
import fast_simplification
from scipy.ndimage import map_coordinates, gaussian_filter
V = .052; lo = np.array([-4.9, -2.3, -7.6]); hi = np.array([4.9, 2.5, 6.9]); n = np.ceil((hi - lo) / V).astype(int)
X, Y, Z = np.meshgrid(*[lo[i] + V * np.arange(n[i]) for i in range(3)], indexing='ij'); X, Y, Z = [a.astype(np.float32) for a in (X, Y, Z)]; AX = np.abs(X)
def I(z, t): # smooth through the points
    from scipy.interpolate import PchipInterpolator
    return PchipInterpolator([q[0] for q in t], [q[1] for q in t], extrapolate=True)(np.clip(z, t[0][0], t[-1][0])).astype(np.float32)
smin = lambda a, b, k: (lambda t: b * (1 - t) + a * t - k * t * (1 - t))(np.clip(.5 + .5 * (b - a) / k, 0, 1))
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
wB = [(-6.9, .08), (-6.2, .20), (-5.2, .42), (-4.0, .85), (-2.6, 1.45), (-1.0, 1.98), (.8, 2.25), (2.4, 2.22), (3.8, 1.95), (5.0, 1.50), (6.0, .92), (6.5, .42), (6.65, .05)]
hB = [(-6.9, .10), (-6.2, .28), (-5.2, .55), (-4.0, .88), (-2.6, 1.25), (-1.0, 1.55), (.8, 1.68), (2.4, 1.60), (3.8, 1.34), (5.0, 1.00), (6.0, .60), (6.5, .30), (6.65, .05)]
cB = [(-6.9, .05), (-5.2, .0), (-2.6, -.02), (.8, 0), (3.8, -.10), (5.0, -.20), (6.65, -.34)]
W, H, CY = I(Z, wB), I(Z, hB), I(Z, cB); yy = (Y - CY) / H; e = 2.25; r = ((AX / W)**e + np.abs(np.where(yy > 0, yy * 1.04, yy))**e)**(1 / e); corpo = np.maximum((r - 1) * np.minimum(W, H) * .92, np.maximum(-6.9 - Z, Z - 6.65))
# the hump with its small fin, the ridge of the tail
corpo = smin(corpo, np.sqrt((AX * 1.5)**2 + (Y - 1.16)**2 + ((Z + 2.0) * .36)**2) - .40, .34); corpo = smin(corpo, np.sqrt((AX * 2.4)**2 + ((Y - 1.50 - (Z + 2.2) * -.16) * 1.15)**2 + ((Z + 2.45) * .62)**2) - .20, .20)
corpo = smin(corpo, np.sqrt((AX * 2.4)**2 + (Y - CY - H * .92)**2) - .13 * ss(-6.4, -4.6, Z) * ss(-2.4, -3.6, Z), .14)
# mouth: a long line that goes down behind; the lower jaw is a little wider
bocca = -.30 - .10 * (6.6 - Z) - .55 * ss(3.7, 2.5, Z); corpo = corpo + .055 * np.exp(-((Y - bocca) / .055)**2) * ss(2.35, 2.8, Z); corpo = corpo - .07 * ss(.0, -.18, Y - bocca) * ss(2.6, 3.6, Z)
# pleats from the chin to the belly
ang = np.arctan2(AX, -(Y - CY)); corpo = corpo + .045 * (.5 + .5 * np.cos(ang * 26)) * ss(1.45, 1.15, ang) * ss(-1.6, -.2, Z) * ss(6.4, 5.8, Z) * ss(.05, -.10, Y - bocca)
# bumps on the snout, the nostrils on their mound
r_ = np.random.default_rng(5)
for x0 in (0, .42, .80): 
    for z0 in np.arange(4.0 + x0 * .4, 6.3 - x0 * .9, .46):
        zz = z0 + r_.random() * .12; w, h, c = [float(I(np.array(zz), t)) for t in (wB, hB, cB)]; q = min(.93, x0 / w if x0 else 0); y0 = c + h * (1 - q**e)**(1 / e) / 1.04; corpo = smin(corpo, np.sqrt((AX - x0)**2 + (Y - y0)**2 + (Z - zz)**2) - .105, .07)
corpo = smin(corpo, np.sqrt((AX * 1.1)**2 + ((Y - 1.36) * 1.5)**2 + ((Z - 3.05) * .7)**2) - .42, .22); corpo = np.maximum(corpo, -(np.sqrt(((AX - .13 - (3.2 - Z) * .16) * 3.4)**2 + (Y - 1.68)**2 + ((Z - 3.05) * 1.0)**2) - .22))
# eye bulge
ox, oy, oz = 1.93, -.62, 2.62; corpo = smin(corpo, np.sqrt((AX - ox)**2 + (Y - oy)**2 + ((Z - oz) * .8)**2) - .17, .12)
# flippers: long, spread on the water, knobbly in front
def pinna():
    d = np.full(X.shape, 9., np.float32); P = [np.array(p) for p in ((1.55, -.55, 1.7), (2.55, -.50, 1.15), (3.55, -.35, .35), (4.55, -.32, -.75))]; R = [.60, .62, .50, .16]
    for i in range(3):
        p, q = P[i], P[i + 1]; dd = q - p; t = np.clip(((AX - p[0]) * dd[0] + (Y - p[1]) * dd[1] + (Z - p[2]) * dd[2]) / dd.dot(dd), 0, 1); rr = R[i] + (R[i + 1] - R[i]) * t; cx, cy, cz = [p[k] + dd[k] * t for k in range(3)]
        d = np.minimum(d, np.sqrt(((AX - cx) * 1.0)**2 + ((Y - cy) * 3.6)**2 + ((Z - cz))**2) - rr)
    return d * .55
pn = pinna()
for t in np.linspace(.12, .95, 8): x0 = 1.7 + 2.75 * t; z0 = 1.75 - .35 * t - 1.75 * t * t + .42 * (1 - t); pn = smin(pn, np.sqrt((AX - x0)**2 + ((Y + .42 - .1 * t) * 1.3)**2 + (Z - z0 - .02)**2) - .12 * (1.1 - .5 * t), .10)
# flukes: two swept wings with a notch in the middle
u = np.clip(AX / 2.75, 0, 1.2); fr = -6.25 - .55 * u**1.6 - .10 * u; re = -7.15 + .10 * np.sin(np.clip(AX * 5.5, 0, 9)) * u + .42 * np.exp(-(AX / .16)**2) - .22 * np.sin(u * 3.14); mid = (fr + re) / 2; half = np.maximum(.02, (fr - re) / 2 * (1 - u**5)); th = .17 * (1 - .75 * u) + .02
co = np.maximum(np.sqrt(((Z - mid) / half)**2 + ((Y - .06 - .12 * u) / th)**2) - 1, 0) ; co = (np.sqrt(((Z - mid) / half)**2 + ((Y - .06 - .10 * u) / th)**2) - 1) * np.minimum(th, half) * .8; co = np.maximum(co, AX - 2.75)
d = smin(smin(corpo, pn, .22), co, .16); d = gaussian_filter(d, .6); vt, f, _, _ = marching_cubes(d, 0, spacing=(V,) * 3); vt += lo; full = len(f)
v, f = fast_simplification.simplify(vt.astype(np.float32), f.astype(np.int32), target_count=7000)
campo = lambda F, p: map_coordinates(F, ((p - lo) / V).T, order=1, mode='nearest'); E = .05
N = np.stack([campo(d, v + E * np.eye(3)[i]) - campo(d, v - E * np.eye(3)[i]) for i in range(3)], 1); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
if (fn * N[f[:, 0]]).sum() < 0: f = f[:, ::-1]
ao = np.clip(sum(campo(d, v + N * h) / h for h in (.1, .22, .4)) / 3, 0, 1); x, y, z = v.T; ax = np.abs(x); C = np.array
cy, hh = I(z, cB), I(z, hB); q = (y - cy) / hh; boc = -.30 - .10 * (6.6 - z) - .55 * ss(3.7, 2.5, z); su = campo(pn, v) < campo(corpo, v); 
from scipy.ndimage import zoom
g = np.random.default_rng(2).random((9, 9, 14)); nz = lambda p, k: map_coordinates(g, (p * k + 4.5).T, order=1, mode='wrap'); m1 = nz(v, .8) * .6 + nz(v, 2.1) * .4
blu, chiaro, bianco = C([.040, .068, .098]), C([.105, .155, .195]), C([.62, .66, .66]); c = blu + (chiaro - blu) * (ss(.3, .8, m1) * .7)[:, None]
pan = ss(-.42, -.80, q + .25 * (m1 - .5)) * ~su; pan = np.maximum(pan, su * ss(.1, -.4, N[:, 1]) * .9); pan = np.maximum(pan, su * ss(2.6, 4.2, ax) * .55); c = c + (bianco - c) * pan[:, None]
c = c * (1 - .45 * (np.exp(-((y - boc) / .07)**2) * ss(2.4, 2.8, z)))[:, None]; tub = ss(4.0, 4.3, z) * (q > .3) * ss(.55, .8, nz(v, 3.3)); c = c + (C([.24, .28, .29]) - c) * (tub * .35)[:, None]
c = c + (C([.55, .56, .52]) - c) * (ss(.74, .86, nz(v + 7, 2.6)) * ss(2.2, 4.5, z) * .0)[:, None]; c = c * (.42 + .58 * ao)[:, None]
P_, Nn, Cc, F = [v], [N], [c], [f]; tot = len(v)
for s in (-1, 1): # the eye
    th, ph = np.meshgrid(np.linspace(0, np.pi, 6), np.linspace(0, 2 * np.pi, 10)[:-1], indexing='ij'); k = np.stack([np.cos(th), np.sin(th) * np.sin(ph), np.sin(th) * np.cos(ph)], 2).reshape(-1, 3); k[:, 0] *= s; col = np.where((np.arange(len(k)) // 9 < 2)[:, None], [[.008, .008, .012]], [[.16, .10, .07]])
    a, b = np.arange(5)[:, None] * 9 + np.arange(9), np.arange(5)[:, None] * 9 + (np.arange(9) + 1) % 9; fa = np.concatenate([np.stack([a, a + 9, b], 2).reshape(-1, 3), np.stack([b, a + 9, b + 9], 2).reshape(-1, 3)]); fa = fa if s > 0 else fa[:, ::-1]; P_.append(k * [.115, .13, .15] + [s * (ox + .10), oy + .02, oz]); Nn.append(k); Cc.append(col); F.append(fa + tot); tot += len(k)
P, Nn, Cc, F = np.concatenate(P_), np.concatenate(Nn), np.concatenate(Cc), np.concatenate(F).astype(np.uint16); b64 = lambda a: base64.b64encode(a.tobytes()).decode(); srgb = np.clip(Cc, 0, 1)**(1 / 2.2)
open(sys.argv[1], 'w').write('// whale: made by art/blender/faro/balena.py. Positions in 1/4000 m, normals, colours\nexport default ' + '{p:"%s",n:"%s",c:"%s",i:"%s"};\n' % (b64(np.round(P * 4000).astype(np.int16)), b64(np.round(np.c_[Nn, np.zeros(len(Nn))] * 127).astype(np.int8)), b64(np.round(np.c_[srgb, np.zeros(len(Nn))] * 255).astype(np.uint8)), b64(F)))
print(full, 'faces ->', len(F), 'points', len(P), os.path.getsize(sys.argv[1]) // 1024, 'KB')
if len(sys.argv) > 2:
    from PIL import Image
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../isola/coccodrillo.py')).read(); a = src.index('    def vista('); b = src.index("        return Image.fromarray((o * 255)", a); b = src.index('\n', b); exec('\n'.join(l[4:] for l in src[a:b].split('\n')))
    im = Image.new('RGB', (1500, 1150)); im.paste(vista([[0, 0, 1], [0, 1, 0], [-1, 0, 0]], 1500, 420, 98, (-.35, 0)), (0, 0))
    for k, (a, e, sc, ce, W_) in enumerate(((.62, .32, 118, (.3, -.2), 750), (3.14 - .35, .5, 88, (0, 0), 750))): ca, sa, c_, s_ = np.cos(a), np.sin(a), np.cos(e), np.sin(e); im.paste(vista([[ca, 0, -sa], [-s_ * sa, c_, -s_ * ca], [c_ * sa, s_, c_ * ca]], W_, 730, sc, ce), (k * 750, 420))
    im.save(sys.argv[2])
