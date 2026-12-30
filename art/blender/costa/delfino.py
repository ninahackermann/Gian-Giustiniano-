# The dolphin of the coast: a bottlenose, sculpted as one distance field (body, melon, beak with its smile, fins, flukes), turned into a mesh, thinned,
# coloured.   python3 delfino.py <out.js> [preview.png]
import sys, os, base64, numpy as np
from skimage.measure import marching_cubes
import fast_simplification
from scipy.ndimage import map_coordinates, gaussian_filter
V = .0165; lo = np.array([-.86, -.55, -1.72]); hi = np.array([.86, .78, 1.62]); n = np.ceil((hi - lo) / V).astype(int)
X, Y, Z = np.meshgrid(*[lo[i] + V * np.arange(n[i]) for i in range(3)], indexing='ij'); X, Y, Z = [a.astype(np.float32) for a in (X, Y, Z)]; AX = np.abs(X)
def I(z, t):
    from scipy.interpolate import PchipInterpolator
    return PchipInterpolator([q[0] for q in t], [q[1] for q in t], extrapolate=True)(np.clip(z, t[0][0], t[-1][0])).astype(np.float32)
smin = lambda a, b, k: (lambda t: b * (1 - t) + a * t - k * t * (1 - t))(np.clip(.5 + .5 * (b - a) / k, 0, 1))
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
# half width, half height and middle line, from the tail to the forehead
wB = [(-1.50, .022), (-1.25, .045), (-1.0, .085), (-.6, .165), (-.2, .240), (.2, .272), (.55, .255), (.85, .205), (1.05, .150), (1.16, .095), (1.22, .03)]
hB = [(-1.50, .040), (-1.25, .080), (-1.0, .125), (-.6, .200), (-.2, .262), (.2, .285), (.55, .262), (.85, .205), (1.05, .150), (1.16, .095), (1.22, .03)]
cB = [(-1.50, .015), (-1.0, .02), (-.2, .0), (.2, -.01), (.55, .0), (.85, .015), (1.05, .015), (1.22, .0)]
W, H, CY = I(Z, wB), I(Z, hB), I(Z, cB); r = np.sqrt((AX / W)**2 + ((Y - CY) / H)**2); corpo = np.maximum((r - 1) * np.minimum(W, H) * .95, np.maximum(-1.50 - Z, Z - 1.22))
# the forehead (melon) and the beak: upper jaw, lower jaw a little longer, the line of the mouth between them turned up behind
corpo = smin(corpo, np.sqrt((AX * 1.15)**2 + (Y - .055)**2 + ((Z - 1.0) * .85)**2) - .150, .10)
def cap(p, q, ra, rb, sy=1.):
    p, q = np.array(p), np.array(q); d = q - p; t = np.clip(((AX - p[0]) * d[0] + (Y - p[1]) * d[1] + (Z - p[2]) * d[2]) / d.dot(d), 0, 1); return np.sqrt((AX - p[0] - d[0] * t)**2 + ((Y - p[1] - d[1] * t) * sy)**2 + (Z - p[2] - d[2] * t)**2) - (ra + (rb - ra) * t)
su, giu = cap((0, -.028, 1.08), (0, -.052, 1.43), .080, .040, 1.25), cap((0, -.078, 1.04), (0, -.088, 1.455), .080, .036, 1.35); corpo = smin(corpo, smin(su, giu, .03), .055)
yb = -.066 - .012 * ss(1.1, 1.45, Z) + .045 * ss(1.06, .90, Z); corpo = corpo + .020 * np.exp(-((Y - yb) / .013)**2) * ss(.86, .93, Z)
corpo = np.maximum(corpo, -(np.sqrt((AX * .8)**2 + ((Y - .235) * 1.0)**2 + ((Z - .86) * 1.7)**2) - .020)) # the blowhole
corpo = smin(corpo, np.sqrt((AX - .158)**2 + (Y - .005)**2 + ((Z - .93) * .8)**2) - .030, .035) # round the eye
# the back fin: swept, with a hollow behind
t = np.clip((Y - .20) / .34, 0, 1.15); fr = .16 - .30 * t**1.25; re = -.20 - .20 * t + .13 * np.sin(np.clip(t, 0, 1) * 3.14)**1.0 * .55; mid = (fr + re) / 2; half = np.maximum(.012, (fr - re) / 2); th = .042 * (1 - .72 * t)
pd = (np.sqrt(((Z - mid) / half)**2 + (X / th)**2) - 1) * np.minimum(th, half) * .8; pd = np.maximum(pd, np.maximum(Y - .565 + .25 * np.abs(Z - mid), .12 - Y)); corpo = smin(corpo, pd, .06)
# the breast fins
def pinna():
    P = [np.array(p) for p in ((.17, -.15, .52), (.37, -.25, .38), (.56, -.31, .17))]; R = [.115, .095, .025]; d = np.full(X.shape, 9., np.float32)
    for i in range(2):
        p, q = P[i], P[i + 1]; dd = q - p; k = np.clip(((AX - p[0]) * dd[0] + (Y - p[1]) * dd[1] + (Z - p[2]) * dd[2]) / dd.dot(dd), 0, 1); rr = R[i] + (R[i + 1] - R[i]) * k; a, b, c = AX - p[0] - dd[0] * k, Y - p[1] - dd[1] * k, Z - p[2] - dd[2] * k; nn = a * .44 + b * .90; d = np.minimum(d, np.sqrt(a * a + b * b + c * c + 7.5 * nn * nn) - rr)
    return d * .5
pn = pinna()
# flukes: lying flat, a notch in the middle
u = np.clip(AX / .50, 0, 1.2); fr = -1.40 - .20 * u**1.5; re = -1.62 - .02 * u + .10 * np.exp(-(AX / .035)**2) - .03 * np.sin(u * 3.14); mid = (fr + re) / 2; half = np.maximum(.008, (fr - re) / 2 * (1 - u**4)); th = .040 * (1 - .75 * u) + .006
co = (np.sqrt(((Z - mid) / half)**2 + ((Y - .015) / th)**2) - 1) * np.minimum(th, half) * .8; co = np.maximum(co, AX - .50)
d = smin(smin(corpo, pn, .06), co, .06); d = gaussian_filter(d, .7); vt, f, _, _ = marching_cubes(d, 0, spacing=(V,) * 3); vt += lo; full = len(f)
v, f = fast_simplification.simplify(vt.astype(np.float32), f.astype(np.int32), target_count=3300)
campo = lambda F, p: map_coordinates(F, ((p - lo) / V).T, order=1, mode='nearest'); E = .016
N = np.stack([campo(d, v + E * np.eye(3)[i]) - campo(d, v - E * np.eye(3)[i]) for i in range(3)], 1); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
if (fn * N[f[:, 0]]).sum() < 0: f = f[:, ::-1]
ao = np.clip(sum(campo(d, v + N * h) / h for h in (.03, .07, .13)) / 3, 0, 1); x, y, z = v.T; ax = np.abs(x); C = np.array
# a dark cape on the back, grey flanks with a paler blaze, white belly up to the lower jaw
cy, hh = I(z, cB), I(z, hB); q = (y - cy) / hh; su_ = campo(pn, v) < campo(corpo, v) + .01; mant = .34 + .20 * np.sin(z * 2.1 + .6) - .25 * ss(.7, 1.1, z)
c = np.ones((len(v), 3)) * C([.215, .262, .305]); scuro, bianco, chiaro = C([.085, .108, .135]), C([.80, .77, .75]), C([.36, .41, .45])
c = c + (scuro - c) * ss(mant - .10, mant + .22, q)[:, None]; c = c + (chiaro - c) * (np.exp(-((q - .02 - .35 * (z + .3)) / .22)**2) * ss(-1.0, -.4, z) * ss(.6, .2, z) * .7)[:, None]
pan = ss(-.30, -.66, q) * ~su_ * ss(1.10, .98, z); bocca_ = -.066 - .012 * ss(1.1, 1.45, z) + .045 * ss(1.06, .90, z); pan = np.maximum(pan, ss(.96, 1.06, z) * ss(-.002, -.020, y - bocca_)); c = c + (bianco - c) * pan[:, None]
c = c + (scuro - c) * (su_ * .75)[:, None]; c = c + (scuro - c) * (ss(-1.33, -1.42, z) * .8)[:, None]; c = c + (scuro * .8 - c) * (np.exp(-((ax - .17)**2 + (y - .005)**2 * 1.5 + ((z - .95) * .75)**2) / .0022))[:, None]
c = c * (1 - .55 * np.exp(-((y - bocca_) / .010)**2) * ss(.86, .93, z))[:, None]; c = c * (.50 + .50 * ao)[:, None]
P_, Nn, Cc, F = [v], [N], [c], [f]; tot = len(v)
for s in (-1, 1): # the eye
    th_, ph = np.meshgrid(np.linspace(0, np.pi, 5), np.linspace(0, 2 * np.pi, 9)[:-1], indexing='ij'); k = np.stack([np.cos(th_), np.sin(th_) * np.sin(ph), np.sin(th_) * np.cos(ph)], 2).reshape(-1, 3); k[:, 0] *= s; m = 8; col = np.tile([[.012, .011, .012]], (len(k), 1))
    a, b = np.arange(4)[:, None] * m + np.arange(m), np.arange(4)[:, None] * m + (np.arange(m) + 1) % m; fa = np.concatenate([np.stack([a, a + m, b], 2).reshape(-1, 3), np.stack([b, a + m, b + m], 2).reshape(-1, 3)]); fa = fa if s > 0 else fa[:, ::-1]; P_.append(k * [.014, .020, .023] + [s * .197, .012, .945]); Nn.append(k); Cc.append(col); F.append(fa + tot); tot += len(k)
P, Nn, Cc, F = np.concatenate(P_), np.concatenate(Nn), np.concatenate(Cc), np.concatenate(F).astype(np.uint16); b64 = lambda a: base64.b64encode(a.tobytes()).decode(); srgb = np.clip(Cc, 0, 1)**(1 / 2.2)
open(sys.argv[1], 'w').write('// dolphin: made by art/blender/costa/delfino.py. Positions in 1/16000 m, normals, colours\nexport default ' + '{p:"%s",n:"%s",c:"%s",i:"%s",k:16000};\n' % (b64(np.round(P * 16000).astype(np.int16)), b64(np.round(np.c_[Nn, np.zeros(len(Nn))] * 127).astype(np.int8)), b64(np.round(np.c_[srgb, np.zeros(len(Nn))] * 255).astype(np.uint8)), b64(F)))
print(full, 'faces ->', len(F), 'points', len(P), os.path.getsize(sys.argv[1]) // 1024, 'KB')
if len(sys.argv) > 2:
    from PIL import Image
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../isola/coccodrillo.py')).read(); a = src.index('    def vista('); b = src.index("        return Image.fromarray((o * 255)", a); b = src.index('\n', b); exec('\n'.join(l[4:] for l in src[a:b].split('\n')))
    im = Image.new('RGB', (1500, 1000)); im.paste(vista([[0, 0, 1], [0, 1, 0], [-1, 0, 0]], 1500, 480, 440, (-.05, 0)), (0, 0))
    for k, (a, e, sc, ce, W_) in enumerate(((.62, .32, 440, (.1, .1), 750), (3.14 - .55, .5, 380, (0, 0), 750))): ca, sa, c_, s_ = np.cos(a), np.sin(a), np.cos(e), np.sin(e); im.paste(vista([[ca, 0, -sa], [-s_ * sa, c_, -s_ * ca], [c_ * sa, s_, c_ * ca]], W_, 520, sc, ce), (k * 750, 480))
    im.save(sys.argv[2])
