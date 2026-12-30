# The giant tortoise of the coast: high shell with its scutes, thick legs, long wrinkled neck, sculpted as one distance field; the shell also gets two
# small pictures (colour and relief), drawn on the shell unrolled from the top: the rings of growth and the yellow star of every scute.
#   python3 tartaruga.py <out.js> [preview.png]
import sys, os, io, base64, numpy as np
from PIL import Image
from skimage.measure import marching_cubes
import fast_simplification
from scipy.ndimage import map_coordinates, gaussian_filter
V = .0150; lo = np.array([-.98, -.05, -1.26]); hi = np.array([.98, 1.02, 1.74]); n = np.ceil((hi - lo) / V).astype(int)
X, Y, Z = np.meshgrid(*[lo[i] + V * np.arange(n[i]) for i in range(3)], indexing='ij'); X, Y, Z = [a.astype(np.float32) for a in (X, Y, Z)]; AX = np.abs(X)
smin = lambda a, b, k: (lambda t: b * (1 - t) + a * t - k * t * (1 - t))(np.clip(.5 + .5 * (b - a) / k, 0, 1))
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def cap(p, q, ra, rb, sx=1.):
    p, q = np.array(p), np.array(q); d = q - p; t = np.clip(((AX - p[0]) * d[0] + (Y - p[1]) * d[1] + (Z - p[2]) * d[2]) / d.dot(d), 0, 1); return np.sqrt(((AX - p[0] - d[0] * t) * sx)**2 + (Y - p[1] - d[1] * t)**2 + (Z - p[2] - d[2] * t)**2) - (ra + (rb - ra) * t)
# ---- the shell, unrolled from the top: q = (side, forward), length 1 at the rim ----
A, H, C, Y0 = .80, .60, 1.0, .30
def srotola(x, y, z):
    a, b, c = x / A, (y - Y0) / H, z / C; r = np.sqrt(a * a + b * b + c * c) + 1e-6; fi = np.arccos(np.clip(b / r, -1, 1)) / (np.pi / 2); h = np.sqrt(a * a + c * c) + 1e-6; return a / h * fi, c / h * fi
SC = np.array([(0, .73), (0, .37), (0, 0), (0, -.38), (0, -.75)] + [(s * a, b) for a, b in ((.47, .52), (.56, .14), (.56, -.26), (.44, -.62)) for s in (1, -1)]); RB = .875; NM = 24
def scuti(qx, qz): # distance from the nearest edge, which scute, position in it
    d = np.stack([np.hypot((qx - a) * .92, qz - b) for a, b in SC]); k = d.argmin(0); d1 = np.take_along_axis(d, k[None], 0)[0]; e = np.full(qx.shape, 9.)
    for j in range(len(SC)):
        L = np.hypot((SC[k, 0] - SC[j, 0]) * .92, SC[k, 1] - SC[j, 1]); e = np.where(k == j, e, np.minimum(e, (d[j]**2 - d1**2) / (2 * np.maximum(L, 1e-3))))
    r = np.hypot(qx, qz); th = np.arctan2(qx, qz); f = (th / (2 * np.pi) * NM) % 1; m = r > RB; em = np.minimum(np.minimum(f, 1 - f) * 2 * np.pi / NM, r - RB); e = np.where(m, em, np.minimum(e, RB - r)); k = np.where(m, 100 + np.floor((th / (2 * np.pi) * NM) % NM), k); return e, k.astype(int), d1
qx, qz = srotola(X, Y, Z); e, k, _ = scuti(qx, qz)
p = 2.35; gu = (((AX / A)**p + (np.maximum(Y - Y0, 0) / H)**p + (np.abs(Z) / C)**p)**(1 / p) - 1) * .60; gu = np.maximum(gu, Y0 - .035 - Y) # flat below
bozza = .026 * ss(0, .05, e) + .020 * np.clip(e / .17, 0, 1); guscio = gu - bozza * ss(Y0 - .02, Y0 + .05, Y) + .012
# the rim: turned up over the neck and at the back, scalloped
rm = np.hypot(X / A, Z / C); th = np.arctan2(X / A, Z / C); alza = .075 * np.exp(-(th / .42)**2) + .03 * np.exp(-((np.abs(th) - np.pi) / .5)**2); onda = .020 * np.abs(np.cos(th * NM / 2))
bordo = np.sqrt(((rm - 1.0 - onda) * .85)**2 + ((Y - Y0 - .012 - alza) * 1.15)**2) - .050; guscio = smin(guscio, bordo, .045)
# ---- the body under it, legs like columns, tail ----
corpo = (np.sqrt((AX / .66)**2 + ((Y - .27) / .15)**2 + (Z / .86)**2) - 1) * .15
za1 = smin(cap((.46, .30, .60), (.58, .20, .70), .175, .155), cap((.58, .20, .70), (.55, .065, .74), .150, .135), .05); za1 = smin(za1, np.sqrt(((AX - .55) / 1.12)**2 + ((Y - .03) * 1.5)**2 + ((Z - .755) / 1.18)**2) - .125, .05)
za2 = smin(cap((.44, .30, -.58), (.55, .19, -.64), .170, .150), cap((.55, .19, -.64), (.54, .065, -.64), .145, .135), .05); za2 = smin(za2, np.sqrt(((AX - .54) / 1.1)**2 + ((Y - .03) * 1.5)**2 + ((Z + .63) / 1.15)**2) - .125, .05)
zampe = np.minimum(za1, za2)
for zz, x0 in ((.885, .55), (-.505, .54)): # five broad nails each
    for j in range(5): a = (j - 2) * .40; zampe = smin(zampe, np.sqrt(((AX - x0 - .135 * np.sin(a)) * 1.0)**2 + ((Y - .022) * 1.0)**2 + ((Z - (zz - .135 + .135 * np.cos(a))) * .8)**2) - .027, .010)
zampe = np.maximum(zampe, -Y)
coda = cap((0, .25, -.92), (0, .16, -1.12), .075, .022)
# ---- neck and head ----
collo = smin(cap((0, .30, .78), (0, .36, 1.05), .150, .125), smin(cap((0, .36, 1.05), (0, .52, 1.27), .125, .100), cap((0, .52, 1.27), (0, .62, 1.38), .100, .095), .05), .06)
rug = np.sin((Z * .80 + Y * .75) * 62) * .5 + .5; collo = collo + .008 * rug * ss(.95, 1.05, Z + Y * .3)
testa = np.sqrt((AX / .112)**2 + ((Y - .665) / .098)**2 + ((Z - 1.44) / .170)**2); testa = (testa - 1) * .10; muso = np.sqrt((AX / .078)**2 + ((Y - .640) / .070)**2 + ((Z - 1.555) / .085)**2); testa = smin(testa, (muso - 1) * .07, .05)
testa = smin(testa, np.sqrt((AX - .075)**2 + (Y - .715)**2 + ((Z - 1.47) * .75)**2) - .034, .03) # brow
yb = .622 - .05 * (Z - 1.45) + .03 * ss(1.42, 1.34, Z); testa = testa + .011 * np.exp(-((Y - yb) / .009)**2) * ss(1.36, 1.42, Z)
testa = np.maximum(testa, -(np.sqrt((AX - .022)**2 + (Y - .672)**2 + (Z - 1.628)**2) - .0085))
pelle = smin(smin(corpo, zampe, .07), smin(collo, testa, .04), .06); pelle = smin(pelle, coda, .05)
d = smin(np.maximum(pelle, -(guscio + .0)), guscio, .012); d = gaussian_filter(d, .55); vt, f, _, _ = marching_cubes(d, 0, spacing=(V,) * 3); vt += lo; pieno = len(f)
v, f = fast_simplification.simplify(vt.astype(np.float32), f.astype(np.int32), target_count=5600)
campo = lambda F, q: map_coordinates(F, ((q - lo) / V).T, order=1, mode='nearest'); E = .012
N = np.stack([campo(d, v + E * np.eye(3)[i]) - campo(d, v - E * np.eye(3)[i]) for i in range(3)], 1); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
if (fn * N[f[:, 0]]).sum() < 0: f = f[:, ::-1]
ao = np.clip(sum(campo(d, v + N * h) / h for h in (.03, .07, .14)) / 3, 0, 1)
# which faces are shell: those take the picture; the vertices on the border are doubled
gg, pp = campo(guscio, v), campo(pelle, v); sg = (gg < pp + .004) & (v[:, 1] > Y0 - .075); fs = sg[f].sum(1) >= 2; old = np.concatenate([f[fs].ravel(), f[~fs].ravel()]); lab = np.r_[np.ones(fs.sum() * 3, int), np.zeros((~fs).sum() * 3, int)]
u, inv = np.unique(np.stack([old, lab], 1), axis=0, return_inverse=True); inv = inv.ravel(); v, N, ao = v[u[:, 0]], N[u[:, 0]], ao[u[:, 0]]; g = u[:, 1] > 0; f = inv.reshape(-1, 3); x, y, z = v.T
a, b = srotola(x, y, z); r = np.hypot(a, b); lim = np.minimum(1, .995 / np.maximum(r, 1e-6)); UV = np.stack([a * lim, b * lim], 1) * .5 + .5; UV[~g] = (.02, .02)
c = np.array([[.205, .175, .135]]) * np.ones((len(v), 3)); c += (np.array([.31, .27, .21]) - c) * (ss(1.30, 1.50, z) * .8)[:, None]; c += (np.array([.10, .085, .07]) - c) * (ss(.055, .0, y) * .55)[:, None]; ung = (y < .055) & ((z > .85) | ((z > -.53) & (z < -.45))); c[ung] = (.36, .31, .24); c += (np.array([.30, .24, .14]) - c) * (ss(.17, .10, y) * ss(.5, .3, np.abs(x)) * ss(.8, .6, np.abs(z)))[:, None]
bc = .622 - .05 * (z - 1.45) + .03 * ss(1.42, 1.34, z); c *= (1 - .6 * np.exp(-((y - bc) / .008)**2) * ss(1.36, 1.42, z))[:, None]
c[g] = 1; c *= (.42 + .58 * ao)[:, None]; P_, N_, C_, U_, F_ = [v], [N], [c], [UV], [f]; tot = len(v)
for s in (-1, 1): # the eyes: black and glossy
    t_, ph = np.meshgrid(np.linspace(0, np.pi, 6), np.linspace(0, 2 * np.pi, 11)[:-1], indexing='ij'); q = np.stack([np.cos(t_), np.sin(t_) * np.sin(ph), np.sin(t_) * np.cos(ph)], 2).reshape(-1, 3); q[:, 0] *= s; m = 10; i, j = np.arange(5)[:, None] * m + np.arange(m), np.arange(5)[:, None] * m + (np.arange(m) + 1) % m
    fa = np.concatenate([np.stack([i, i + m, j], 2).reshape(-1, 3), np.stack([j, i + m, j + m], 2).reshape(-1, 3)]); fa = fa if s > 0 else fa[:, ::-1]; P_.append(q * .021 + [s * .097, .690, 1.492]); N_.append(q); C_.append(np.tile([[.010, .009, .008]], (len(q), 1))); U_.append(np.full((len(q), 2), .02)); F_.append(fa + tot); tot += len(q)
P, Nn, Cc, UU, F = [np.concatenate(q) for q in (P_, N_, C_, U_, F_)]
# ---- the pictures ----
T = 640; j, i = np.meshgrid(np.arange(T), np.arange(T)); a, b = (j + .5) / T * 2 - 1, 1 - (i + .5) / T * 2; rng = np.random.default_rng(4)
def rum(sg, k): q = gaussian_filter(rng.standard_normal((T, T)), sg); q /= q.std(); return q * k
wx, wy = rum(10, .006), rum(10, .006); e, k, d1 = scuti(a + wx, b + wy); m = k >= 100; cx, cy = SC[np.where(m, 0, k)].transpose(2, 0, 1); th = np.arctan2(a - cx, b - cy); fz = np.where(m, 0, (k * 1.7) % 6.28)
an = np.sin(e / .0170 * 2 * np.pi + rum(14, .5)); an2 = np.sin(e / .0062 * 2 * np.pi + rum(9, .8)) # rings of growth, parallel to the edges
nr = np.where(k < 5, 7, 8); ra = np.abs(((th + fz + rum(22, .10) + rum(9, .03)) / (2 * np.pi) * nr) % 1 - .5) * 2; largo = .10 + .17 * ss(.02, .22, d1) + .05 * np.sin(k * 3.1 + np.floor((th + fz) / (2 * np.pi) * nr) * 2.3); stella = ss(1 - largo - .05, 1 - largo + .05, ra); areo = ss(.060, .040, d1 + rum(8, .005)); st = np.maximum(stella, areo)
f = (np.arctan2(a, b) / (2 * np.pi) * NM) % 1; st = np.where(m, ss(.17, .11, np.abs(f - .5 + rum(12, .03))) , st)
scuro, giallo, chiaro = np.array([.052, .039, .028]), np.array([.55, .37, .13]), np.array([.68, .53, .27]); col = scuro + (giallo - scuro) * st[..., None]; col += (chiaro - col) * (np.maximum(areo * ~m, st * ss(-.2, 1, an) * .35))[..., None]; col *= (1 + .13 * an + .05 * an2)[..., None]; col *= (1 + rum(2.2, .05) + rum(20, .06))[..., None]
gola = ss(.012, .002, e); col += (np.array([.055, .045, .030]) - col) * (gola * .85)[..., None]; mus = np.clip(rum(16, .5) + rum(5, .25) - .55, 0, 1) * ss(.03, .0, e) * .9; col += (np.array([.07, .11, .03]) - col) * mus[..., None]
rr = np.hypot(a, b); col[rr > 1.03] = 1; al = .5 + .16 * (ss(0, .016, e) - 1) + .055 * an * ss(.0, .02, e) + .025 * an2 + rum(1.4, .012); al[rr > 1.03] = .5
def jpg(q, md, Q): s = io.BytesIO(); Image.fromarray(np.round(np.clip(q, 0, 1) * 255).astype(np.uint8), md).save(s, 'JPEG', quality=Q, optimize=True); return base64.b64encode(s.getvalue()).decode()
jc, jh = jpg(np.clip(col, 0, 1)**(1 / 2.2), 'RGB', 80), jpg(al, 'L', 80)
b64 = lambda q: base64.b64encode(q.tobytes()).decode(); K = 18000
open(sys.argv[1], 'w').write('// giant tortoise: made by art/blender/costa/tartaruga.py. Positions in 1/18000 m, normals, colours, place on the pictures of the shell\nexport default ' + '{p:"%s",n:"%s",c:"%s",u:"%s",i:"%s",k:%d,pelle:"data:image/jpeg;base64,%s",rilievo:"data:image/jpeg;base64,%s"};\n' % (b64(np.round(P * K).astype(np.int16)), b64(np.round(np.c_[Nn, np.zeros(len(Nn))] * 127).astype(np.int8)), b64(np.round(np.c_[np.clip(Cc, 0, 1)**(1 / 2.2), np.ones(len(Cc))] * 255).astype(np.uint8)), b64(np.round(UU * 65535).astype(np.uint16)), b64(F.astype(np.uint16)), K, jc, jh))
print(pieno, 'faces ->', len(F), 'points', len(P), os.path.getsize(sys.argv[1]) // 1024, 'KB', len(jc) // 1024, len(jh) // 1024)
if len(sys.argv) > 2:
    px = np.clip((UU[:, 0] * T).astype(int), 0, T - 1), np.clip(((1 - UU[:, 1]) * T).astype(int), 0, T - 1); Cc = Cc * np.clip(col, 0, 1)[px[1], px[0]]
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../isola/coccodrillo.py')).read(); a = src.index('    def vista('); b = src.index("        return Image.fromarray((o * 255)", a); b = src.index('\n', b); exec('\n'.join(l[4:] for l in src[a:b].split('\n')))
    im = Image.new('RGB', (1500, 1000)); im.paste(vista([[0, 0, 1], [0, 1, 0], [-1, 0, 0]], 900, 480, 270, (.2, .45)), (0, 0)); im.paste(Image.fromarray((np.clip(col, 0, 1)**(1 / 2.2) * 255).astype(np.uint8)).resize((480, 480)), (960, 0))
    for q, (a, e_, sc, ce) in enumerate(((.62, .32, 270, (.0, .35)), (3.14 - .35, .45, 270, (0, .3)))): ca, sa, c_, s_ = np.cos(a), np.sin(a), np.cos(e_), np.sin(e_); im.paste(vista([[ca, 0, -sa], [-s_ * sa, c_, -s_ * ca], [c_ * sa, s_, c_ * ca]], 750, 520, sc, ce), (q * 750, 480))
    im.save(sys.argv[2])
