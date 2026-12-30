# The crocodile of the pool in the jungle: sculpted as one distance field (body, plates on the back, jaws open, legs), turned into a mesh,
# thinned, coloured. The lower jaw is marked, so that the game can close it.   python3 coccodrillo.py <out.js> [preview.png]
import sys, base64, numpy as np
from skimage.measure import marching_cubes
import fast_simplification
from scipy.ndimage import map_coordinates, gaussian_filter
V = .021; lo = np.array([-.92, -.62, -3.1]); hi = np.array([.92, .62, 2.85]); n = np.ceil((hi - lo) / V).astype(int)
X, Y, Z = np.meshgrid(*[lo[i] + V * np.arange(n[i]) for i in range(3)], indexing='ij'); X, Y, Z = [a.astype(np.float32) for a in (X, Y, Z)]; AX = np.abs(X)
I = lambda z, t: np.interp(z, [q[0] for q in t], [q[1] for q in t]).astype(np.float32)
def tubo(x, y, z, w, h, c, a, b, e=2.0): # an elliptic tube along z whose width, height and centre change
    W, H = I(z, w), I(z, h); r = ((np.abs(x) / W)**e + (np.abs(y - I(z, c)) / H)**e)**(1 / e); d = (r - 1) * np.minimum(W, H) * .9; return np.maximum(d, np.maximum(a - z, z - b))
def smin(a, b, k): t = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - t) + a * t - k * t * (1 - t)
def caps(p, q, r, r2=None):
    p, q = np.array(p), np.array(q); d = q - p; t = np.clip(((AX - p[0]) * d[0] + (Y - p[1]) * d[1] + (Z - p[2]) * d[2]) / d.dot(d), 0, 1); return np.sqrt((AX - p[0] - t * d[0])**2 + (Y - p[1] - t * d[1])**2 + (Z - p[2] - t * d[2])**2) - (r + ((r2 if r2 is not None else r) - r) * t)
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
wB = [(-3.05, .012), (-2.6, .045), (-2.0, .10), (-1.4, .19), (-.9, .30), (-.4, .41), (.1, .45), (.55, .39), (.9, .31), (1.3, .28)]
hB = [(-3.05, .03), (-2.6, .085), (-2.0, .135), (-1.4, .17), (-.9, .21), (-.4, .26), (.1, .28), (.55, .25), (.9, .20), (1.3, .16)]
cB = [(-3.05, -.14), (-2.0, -.12), (-1.2, -.07), (0, 0), (.9, .02), (1.3, .03)]
corpo = tubo(X, Y, Z, wB, hB, cB, -3.05, 1.35, 2.3)
# plates: rows of keels on the back, that meet in one crest on the tail
q = AX / I(Z, wB); sopra = ss(-.02, .10, Y - I(Z, cB)); step = .148; tooth = np.clip(1 - np.abs(((Z + .02) / step) % 1 - .42) * 2.0, 0, 1)**.8; g = lambda c, s: np.exp(-((q - c) / s)**2)
righe = .034 * (g(.16, .10) + g(.45, .10) * .95 + g(.73, .09) * .75) * ss(-1.75, -1.2, Z) * ss(1.25, .9, Z) + .095 * ((g(.0, .30) * ss(-1.7, -2.1, Z)) + g(.55, .30) * .8 * ss(-1.2, -1.45, Z) * ss(-2.15, -1.8, Z)) * ss(-3.06, -2.8, Z)
corpo = corpo - righe * tooth * sopra * .95
# the head: hinge at z 1.18; the upper jaw goes up a little, the lower one down
def gira(a, z0=1.18, y0=-.03): c, s = np.cos(a), np.sin(a); y, z = Y - y0, Z - z0; return y * c - z * s + y0, y * s + z * c + z0
y1, z1 = gira(np.radians(8)); wT = [(.95, .27), (1.2, .315), (1.45, .30), (1.65, .245), (1.95, .195), (2.25, .180), (2.45, .198), (2.58, .17), (2.68, .08)]; hT = [(.95, .16), (1.2, .165), (1.45, .15), (1.65, .115), (1.95, .082), (2.3, .07), (2.5, .078), (2.68, .035)]
su = tubo(X, y1, z1, wT, hT, [(.95, .03), (1.3, .065), (1.6, .05), (2.0, .035), (2.7, .03)], .95, 2.68, 2.6); su = np.maximum(su, -(y1 + .025 + .012 * np.sin(z1 * 19)) * np.where(z1 > 1.25, 1, 0) - np.where(z1 > 1.25, 0, 9))
su = smin(su, np.sqrt((AX - .135)**2 + (y1 - .195)**2 + ((z1 - 1.50) * .8)**2) - .078, .05); su = smin(su, np.sqrt((AX - .05)**2 + (y1 - .098)**2 + (z1 - 2.52)**2) - .04, .04); su = smin(su, np.sqrt((AX - .27)**2 + ((y1 - .03) * 1.0)**2 + ((z1 - 1.28) * .8)**2) - .10, .08)
y2, z2 = gira(np.radians(-15)); wG = [(.9, .25), (1.2, .295), (1.45, .275), (1.65, .22), (1.95, .17), (2.25, .155), (2.45, .160), (2.6, .07)]; hG = [(.9, .12), (1.3, .115), (1.65, .075), (2.0, .058), (2.45, .055), (2.6, .03)]
giu = tubo(X, y2, z2, wG, hG, [(.9, -.06), (1.3, -.095), (1.65, -.085), (2.6, -.08)], .9, 2.6, 2.6); giu = np.maximum(giu, (y2 + .045 - .010 * np.sin(z2 * 19 + 1)) * np.where(z2 > 1.25, 1, 0) - np.where(z2 > 1.25, 0, 9))
testa = smin(su, giu, .02); d = smin(corpo, testa, .09)
for a, b, c, r, dt in (((.30, -.06, .62), (.62, -.17, .42), (.70, -.40, .66), .105, .30), ((.30, -.05, -.52), (.68, -.12, -.30), (.70, -.40, -.60), .135, .34)):
    d = smin(d, smin(caps(a, b, r, r * .72), caps(b, c, r * .72, r * .52), .05), .07)
    for k in (-1, -.3, .4, 1.05): d = smin(d, caps(c, (c[0] + .16 * np.sin(k), c[1] - .03, c[2] + .20 * np.cos(k)), .036, .014), .025)
d = gaussian_filter(d, .55); vt, f, no, _ = marching_cubes(d, 0, spacing=(V,) * 3); vt = vt + lo; full = len(f)
v, f = fast_simplification.simplify(vt.astype(np.float32), f.astype(np.int32), target_count=3300)
def campo(F, p): return map_coordinates(F, ((p - lo) / V).T, order=1, mode='nearest')
E = .02; N = np.stack([campo(d, v + E * np.eye(3)[i]) - campo(d, v - E * np.eye(3)[i]) for i in range(3)], 1); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); 
if (fn * N[f[:, 0]]).sum() < 0: f = f[:, ::-1]
ao = np.clip(sum(campo(d, v + N * h) / h for h in (.05, .11, .2)) / 3, 0, 1); x, y, z = v.T; ax = np.abs(x)
ry2 = lambda y, z, a: ((y + .03) * np.cos(a) - (z - 1.18) * np.sin(a) - .03, (y + .03) * np.sin(a) + (z - 1.18) * np.cos(a) + 1.18)
jw = ((campo(giu, v) < campo(su, v)) & (z > 1.12)) * ss(1.08, 1.32, z) * (campo(giu, v) < .03); py1, pz1 = ry2(y, z, np.radians(8)); py2, pz2 = ry2(y, z, np.radians(-15))
cy = I(z, cB); hh = np.clip((y - cy) / I(z, hB), -1, 1); C = np.array; pelle = C([.150, .172, .070]); scuro = C([.045, .055, .028]); pancia = C([.62, .58, .38])
band = ss(.15, .75, .5 + .5 * np.sin(z * 9.2 + 1.3 * np.sin(x * 7))) * ss(1.3, .7, z); rg = campo(righe * tooth * sopra, v) / .034
c = pelle + (scuro - pelle) * (band * .85)[:, None]; c = c * (1 + .28 * np.clip(rg, 0, 1.5) - .18 * (ss(.1, 1, hh)))[:, None]; side = ss(-.05, -.62, hh) * (z < 1.3) * ss(1.25, .95, ax / I(z, wB)); c = c + (pancia - c) * side[:, None] * .9; c = np.where((jw > .4)[:, None], C([.47, .45, .27]), c)
boc = ((py1 < -.005) & (N[:, 1] < -.35) & (pz1 > 1.24) & (jw < .4) & (ax < .27) & (z > 1.24)) | ((jw > .4) & (N[:, 1] > .45) & (py2 > -.085) & (pz2 > 1.28)); c = np.where(boc[:, None], C([.62, .27, .22]), c); c = c * (.36 + .64 * ao)[:, None]
P, Nn, Cc, J, F = [v], [N], [c], [jw], [f]; tot = len(v)
def agg(p, nn, col, j, fa): global tot; P.append(p); Nn.append(nn); Cc.append(col); J.append(np.full(len(p), j)); F.append(fa + tot); tot += len(p)
def indietro(p, a): c_, s_ = np.cos(a), np.sin(a); yy, zz = p[:, 1] + .03, p[:, 2] - 1.18; return np.stack([p[:, 0], yy * c_ + zz * s_ - .03, -yy * s_ + zz * c_ + 1.18], 1)
def dente(x, y, z, l, r, sotto, a):
    p = np.array([[x + r, y, z], [x, y, z + r], [x - r, y, z], [x, y, z - r], [x * 1.04, y + (l if sotto else -l), z + .006]]); nn = np.array([[1, .2, 0], [0, .2, 1], [-1, .2, 0], [0, .2, -1], [0, 1 if sotto else -1, 0]]) * 1.0; col = np.tile([[.93, .90, .78]], (5, 1)); col[:4] *= .8
    fa = np.array([[i, 4, (i + 1) % 4] for i in range(4)]); fa = fa[:, ::-1] if sotto else fa; agg(indietro(p, a), nn / np.linalg.norm(nn, axis=1, keepdims=True), col, 1.0 if sotto else 0.0, fa[:, ::-1])
rr = np.random.default_rng(3)
for s in (-1, 1):
    for i, zz in enumerate(np.linspace(1.42, 2.58, 13)): dente(s * (I(np.array(zz), wT) * .90), -.012, zz, .048 + .03 * (i in (4, 5, 10, 11)) + .008 * rr.random(), .017, False, np.radians(8))
    for i, zz in enumerate(np.linspace(1.45, 2.50, 12)): dente(s * (I(np.array(zz), wG) * .86), -.052, zz, .045 + .035 * (i in (3, 10)) + .008 * rr.random(), .016, True, np.radians(-15))
    # the eye: amber, with an upright slit
    th, ph = np.meshgrid(np.linspace(.0, np.pi, 6), np.linspace(0, 2 * np.pi, 9)[:-1], indexing='ij'); e = np.stack([np.cos(th), np.sin(th) * np.sin(ph), np.sin(th) * np.cos(ph)], 2).reshape(-1, 3); e[:, 0] *= s; col = np.where((np.arange(len(e)) // 8 == 0)[:, None], [[.02, .02, .01]], [[.85, .60, .12]]); q0 = np.arange(5)[:, None] * 8 + np.arange(8); q1 = np.arange(5)[:, None] * 8 + (np.arange(8) + 1) % 8
    fa = np.concatenate([np.stack([q0, q0 + 8, q1], 2).reshape(-1, 3), np.stack([q1, q0 + 8, q1 + 8], 2).reshape(-1, 3)]); fa = fa if s > 0 else fa[:, ::-1]; agg(indietro(e * [.044, .050, .058] + [s * .186, .222, 1.522], np.radians(8)), e, col, 0.0, fa)
P, Nn, Cc, J = np.concatenate(P), np.concatenate(Nn), np.concatenate(Cc), np.concatenate(J); F = np.concatenate(F).astype(np.uint16)
b64 = lambda a: base64.b64encode(a.tobytes()).decode(); srgb = np.clip(Cc, 0, 1)**(1 / 2.2)
open(sys.argv[1], 'w').write('// crocodile: made by art/blender/isola/coccodrillo.py. Positions in 1/8000 m, normals, colours, how much each point belongs to the lower jaw\nexport default ' + '{p:"%s",n:"%s",c:"%s",i:"%s"};\n' % (b64(np.round(P * 8000).astype(np.int16)), b64(np.round(np.c_[Nn, np.zeros(len(Nn))] * 127).astype(np.int8)), b64(np.round(np.c_[srgb, J] * 255).astype(np.uint8)), b64(F)))
import os; print(full, 'faces ->', len(F), 'points', len(P), os.path.getsize(sys.argv[1]) // 1024, 'KB')
if len(sys.argv) > 2:
    from PIL import Image
    im = Image.new('RGB', (1500, 900))
    def vista(rot, W, H, sc, ce):
        R = np.array(rot, float); p = P @ R.T; nn = Nn @ R.T; zb = np.full((H, W), -9e9); o = np.tile(np.array([.55, .66, .74]), (H, W, 1)); L = np.array([-.4, .75, .55]); L /= np.linalg.norm(L); sx = (p[:, 0] - ce[0]) * sc + W / 2; sy = H / 2 - (p[:, 1] - ce[1]) * sc
        for t in F:
            xs, ys = sx[t], sy[t]; x0, x1, y0, y1 = int(max(0, xs.min())), int(min(W - 1, xs.max() + 1)), int(max(0, ys.min())), int(min(H - 1, ys.max() + 1)); D = (xs[1] - xs[0]) * (ys[2] - ys[0]) - (xs[2] - xs[0]) * (ys[1] - ys[0])
            if x1 < x0 or y1 < y0 or abs(D) < 1e-6 or D > 0: continue
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5); a = ((xs[1] - gx) * (ys[2] - gy) - (xs[2] - gx) * (ys[1] - gy)) / D; b = ((xs[2] - gx) * (ys[0] - gy) - (xs[0] - gx) * (ys[2] - gy)) / D; c_ = 1 - a - b; ok = (a >= -.01) & (b >= -.01) & (c_ >= -.01); zz = a * p[t[0], 2] + b * p[t[1], 2] + c_ * p[t[2], 2]; ok &= zz > zb[y0:y1 + 1, x0:x1 + 1]
            if not ok.any(): continue
            m = a[..., None] * nn[t[0]] + b[..., None] * nn[t[1]] + c_[..., None] * nn[t[2]]; m /= np.linalg.norm(m, axis=2, keepdims=True); l = np.clip(m @ L, 0, 1) * 1.15 + .35 + .25 * m[..., 1]; k = (a[..., None] * Cc[t[0]] + b[..., None] * Cc[t[1]] + c_[..., None] * Cc[t[2]]) * l[..., None]; zb[y0:y1 + 1, x0:x1 + 1][ok] = zz[ok]; o[y0:y1 + 1, x0:x1 + 1][ok] = np.clip(k, 0, 1)[ok]**(1 / 2.2)
        return Image.fromarray((o * 255).astype(np.uint8))
    im.paste(vista([[0, 0, 1], [0, 1, 0], [-1, 0, 0]], 1500, 330, 245, (-.1, 0)), (0, 0)); a = .75; e = .45; ca, sa, ce, se = np.cos(a), np.sin(a), np.cos(e), np.sin(e)
    im.paste(vista([[ca, 0, -sa], [-se * sa, ce, -se * ca], [ce * sa, se, ce * ca]], 900, 570, 215, (0, -.1)), (0, 330)); a = .55; e = .22; ca, sa, ce, se = np.cos(a), np.sin(a), np.cos(e), np.sin(e); im.paste(vista([[ca, 0, -sa], [-se * sa, ce, -se * ca], [ce * sa, se, ce * ca]], 600, 570, 480, (-.95, -.3)), (900, 330)); im.save(sys.argv[2])
