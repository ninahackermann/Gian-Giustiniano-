# The flock of the lighthouse course: a sheep all curls of wool with a dark face, and the sheepdog that runs after it (a border collie), each sculpted as one
# distance field and then made light.
#   python3 pecora.py <pecora.js> <cane.js> [preview.png]
import sys, os, base64, numpy as np
from PIL import Image
from skimage.measure import marching_cubes
import fast_simplification
from scipy.ndimage import map_coordinates, gaussian_filter
smin = lambda a, b, k: (lambda t: b * (1 - t) + a * t - k * t * (1 - t))(np.clip(.5 + .5 * (b - a) / k, 0, 1))
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
class Campo: # a block of space, with the shapes one can put in it (AX: the two sides are the same)
    def __init__(s, V, lo, hi):
        s.V, s.lo = V, np.array(lo); s.n = np.ceil((np.array(hi) - s.lo) / V).astype(int); s.X, s.Y, s.Z = [a.astype(np.float32) for a in np.meshgrid(*[s.lo[i] + V * np.arange(s.n[i]) for i in range(3)], indexing='ij')]; s.AX = np.abs(s.X)
    def cap(s, p, q, ra, rb):
        p, q = np.array(p, float), np.array(q, float); d = q - p; t = np.clip(((s.AX - p[0]) * d[0] + (s.Y - p[1]) * d[1] + (s.Z - p[2]) * d[2]) / d.dot(d), 0, 1); return np.sqrt((s.AX - p[0] - d[0] * t)**2 + (s.Y - p[1] - d[1] * t)**2 + (s.Z - p[2] - d[2] * t)**2) - (ra + (rb - ra) * t)
    def ell(s, c, r, rz=0., rx=0.): # rz, rx: turned about z and about x
        x, y, z = s.AX - c[0], s.Y - c[1], s.Z - c[2]; x, y = x * np.cos(rz) + y * np.sin(rz), y * np.cos(rz) - x * np.sin(rz); y, z = y * np.cos(rx) + z * np.sin(rx), z * np.cos(rx) - y * np.sin(rx); q = np.sqrt((x / r[0])**2 + (y / r[1])**2 + (z / r[2])**2); return (q - 1) * min(r) * (.6 + .4 * np.clip(q, 0, 2))
    def riccioli(s, d, c, r, n, a, b, seme, k): # curls: little balls scattered on an ellipsoid, joined to d
        g = np.random.default_rng(seme); i = np.arange(n) + .5; ph = np.arccos(1 - 2 * i / n); th = np.pi * (1 + 5**.5) * i; P = np.stack([np.sin(ph) * np.cos(th), np.cos(ph), np.sin(ph) * np.sin(th)], 1) + g.normal(0, .035, (n, 3)); P = P / np.linalg.norm(P, axis=1, keepdims=True) * np.array(r) + np.array(c); R = a + (b - a) * g.random(n)
        for p, q in zip(P, R):
            m = int(np.ceil((q + .09) / s.V)); j = np.round((p - s.lo) / s.V).astype(int); w = tuple(slice(max(0, j[t] - m), min(s.n[t], j[t] + m + 1)) for t in range(3))
            if any(q_.stop <= q_.start for q_ in w): continue
            d[w] = smin(d[w], np.sqrt((s.X[w] - p[0])**2 + (s.Y[w] - p[1])**2 + (s.Z[w] - p[2])**2) - q, k)
        return d
    def maglia(s, d, facce): # the surface, made light, with its normals and how closed in each point is
        vt, f, _, _ = marching_cubes(d, 0, spacing=(s.V,) * 3); vt += s.lo; pieno = len(f); v, f = fast_simplification.simplify(vt.astype(np.float32), f.astype(np.int32), target_count=facce); E = s.V * .8; q = lambda F, p: map_coordinates(F, ((p - s.lo) / s.V).T, order=1, mode='nearest'); s.campo = q
        N = np.stack([q(d, v + E * np.eye(3)[i]) - q(d, v - E * np.eye(3)[i]) for i in range(3)], 1); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
        if (fn * N[f[:, 0]]).sum() < 0: f = f[:, ::-1]
        ao = np.clip(sum(q(d, v + N * h) / h for h in (.025, .06, .12)) / 3, 0, 1); print(pieno, '->', len(f)); return v, f, N, ao
def occhi(P_, N_, C_, F_, c, r, col, tot):
    for s in (-1, 1):
        t_, ph = np.meshgrid(np.linspace(0, np.pi, 6), np.linspace(0, 2 * np.pi, 11)[:-1], indexing='ij'); q = np.stack([np.cos(t_), np.sin(t_) * np.sin(ph), np.sin(t_) * np.cos(ph)], 2).reshape(-1, 3); q[:, 0] *= s; m = 10; i, j = np.arange(5)[:, None] * m + np.arange(m), np.arange(5)[:, None] * m + (np.arange(m) + 1) % m
        fa = np.concatenate([np.stack([i, i + m, j], 2).reshape(-1, 3), np.stack([j, i + m, j + m], 2).reshape(-1, 3)]); fa = fa if s > 0 else fa[:, ::-1]; P_.append(q * r + [s * c[0], c[1], c[2]]); N_.append(q); C_.append(np.tile([list(col) + [0]], (len(q), 1))); F_.append(fa + tot); tot += len(q)
    return tot
def scrivi(nome, chi, P, N, C, F): # C: colour and, last, how much it is wool
    b64 = lambda q: base64.b64encode(q.tobytes()).decode(); K = 18000; c = np.concatenate([np.clip(C[:, :3], 0, 1)**(1 / 2.2), C[:, 3:4]], 1)
    open(nome, 'w').write('// %s: made by art/blender/faro/pecora.py. Positions in 1/18000 m, normals, colours (the last one: how much it is wool)\nexport default {p:"%s",n:"%s",c:"%s",i:"%s",k:%d};\n' % (chi, b64(np.round(P * K).astype('<i2')), b64(np.round(np.c_[N, np.zeros(len(N))] * 127).astype('i1')), b64(np.round(c * 255).astype('u1')), b64(F.astype('<u2')), K)); print(nome, len(F), 'faces', len(P), 'points', os.path.getsize(nome) // 1024, 'KB')
# ---------- the sheep ----------
S = Campo(.0135, (-.62, -.03, -.86), (.62, 1.36, 1.14))
lana = S.ell((0, .70, -.06), (.315, .305, .52)); lana = S.riccioli(lana, (0, .70, -.06), (.325, .315, .535), 190, .070, .098, 3, .022)
petto = S.ell((0, .84, .42), (.205, .235, .19)); petto = S.riccioli(petto, (0, .84, .42), (.21, .24, .20), 60, .058, .080, 5, .020); lana = smin(lana, petto, .05)
ciuffo = S.ell((0, 1.155, .60), (.105, .070, .100)); ciuffo = S.riccioli(ciuffo, (0, 1.155, .60), (.108, .072, .102), 26, .036, .052, 8, .014); coda = S.ell((0, .66, -.62), (.070, .150, .070)); coda = S.riccioli(coda, (0, .66, -.62), (.072, .15, .072), 22, .036, .050, 9, .016); lana = np.minimum(smin(lana, coda, .03), ciuffo)
testa = smin(S.ell((0, 1.035, .665), (.118, .135, .150)), S.cap((0, .985, .74), (0, .895, .935), .098, .070), .07); testa = smin(testa, S.cap((0, .90, .46), (0, 1.02, .62), .135, .115), .05); testa = smin(testa, S.ell((.082, 1.035, .770), (.040, .034, .045)), .035) # brows
testa = np.maximum(testa, -(np.sqrt((S.AX - .030)**2 + ((S.Y - .925) * 1.0)**2 + (S.Z - 1.000)**2) - .0125)); testa = testa + .010 * np.exp(-((S.Y - (.875 - .25 * (S.Z - .95))) / .008)**2) * ss(.86, .92, S.Z) * ss(.02, .05, S.AX + .03) # nostrils and mouth
orecchie = S.ell((.215, 1.055, .615), (.125, .030, .058), rz=-.30); orecchie = np.maximum(orecchie, -S.ell((.215, 1.058, .655), (.085, .022, .034), rz=-.30)); testa = smin(testa, orecchie, .025)
za = smin(S.cap((.165, .50, .28), (.165, .27, .285), .062, .045), S.cap((.165, .27, .285), (.165, .07, .275), .043, .036), .02); zp = smin(S.cap((.170, .52, -.36), (.175, .29, -.445), .080, .048), S.cap((.175, .29, -.445), (.172, .07, -.395), .044, .037), .02)
zoc = np.minimum(np.sqrt((S.AX - .165)**2 + ((S.Y - .035) * .9)**2 + ((S.Z - .290) * .8)**2) - .050, np.sqrt((S.AX - .172)**2 + ((S.Y - .035) * .9)**2 + ((S.Z + .380) * .8)**2) - .050); zampe = np.maximum(smin(np.minimum(za, zp), zoc, .012), -S.Y)
pelle = np.minimum(testa, zampe); d = gaussian_filter(np.minimum(lana, pelle), .5); v, f, N, ao = S.maglia(d, 4300); x, y, z = v.T; L = S.campo(lana, v) < S.campo(pelle, v) + .004
c = np.where(L[:, None], np.array([[.83, .765, .64]]), np.array([[.052, .044, .042]])); c[L] *= (.40 + .66 * ao[L])[:, None]; c[L] += (np.array([.40, .33, .22]) - c[L]) * (ss(.52, .34, y[L]) * .45)[:, None]; c[~L] *= (.55 + .6 * ao[~L])[:, None]
nl = ~L; c[nl & (z > .955)] = (.13, .085, .080); c[nl & (y < .062)] = (.018, .016, .015); oi = nl & (np.abs(x) > .13) & (y > .95) & (N[:, 2] > .35); c[oi] = (.20, .10, .095); C = np.c_[c, L.astype(float)]
P_, N_, C_, F_ = [v], [N], [C], [f]; tot = occhi(P_, N_, C_, F_, (.100, 1.020, .792), .0275, (.012, .009, .007), len(v)); Ps, Ns, Cs, Fs = [np.concatenate(q) for q in (P_, N_, C_, F_)]; scrivi(sys.argv[1], 'sheep', Ps, Ns, Cs, Fs)
# ---------- the sheepdog ----------
D = Campo(.0095, (-.26, -.02, -.86), (.26, .90, .78))
corpo = smin(D.ell((0, .455, .16), (.118, .150, .200)), D.ell((0, .470, -.18), (.098, .115, .205)), .07); corpo = smin(corpo, D.ell((0, .43, .02), (.100, .115, .22)), .05)
collo = smin(D.cap((0, .52, .26), (0, .655, .395), .112, .082), D.ell((0, .50, .315), (.092, .120, .085)), .05); test = smin(D.ell((0, .705, .440), (.078, .076, .092)), D.cap((0, .688, .500), (0, .658, .628), .050, .033), .035); test = smin(test, D.ell((0, .672, .652), (.021, .018, .016)), .008)
test = test + .007 * np.exp(-((D.Y - (.645 - .12 * (D.Z - .6))) / .006)**2) * ss(.50, .54, D.Z); test = smin(test, D.ell((.036, .738, .492), (.020, .015, .020)), .015)
orc = D.ell((.056, .790, .405), (.024, .062, .034), rz=.32, rx=-.15); orc = smin(orc, D.ell((.083, .822, .430), (.018, .026, .028), rz=.9), .02); test = smin(test, orc, .018)
cod = smin(D.cap((0, .50, -.35), (0, .44, -.52), .040, .056), D.cap((0, .44, -.52), (0, .475, -.74), .056, .030), .03)
an = smin(smin(D.cap((.075, .43, .19), (.082, .26, .165), .060, .034), D.cap((.082, .26, .165), (.082, .05, .195), .030, .023), .015), D.ell((.082, .024, .214), (.030, .024, .044)), .015); po = smin(smin(D.cap((.072, .46, -.27), (.080, .28, -.235), .082, .046), D.cap((.080, .28, -.235), (.080, .19, -.335), .038, .026), .02), smin(D.cap((.080, .19, -.335), (.080, .045, -.305), .024, .021), D.ell((.080, .024, -.284), (.029, .024, .042)), .012), .015)
cane = smin(smin(corpo, collo, .05), test, .03); cane = smin(smin(cane, cod, .03), np.minimum(an, po), .035); cane = np.maximum(cane, -D.Y)
g = np.random.default_rng(2); pelo = gaussian_filter(g.standard_normal(D.X.shape).astype(np.float32), (1.2, 2.4, 3.4)); pelo /= pelo.std(); cane = cane + .0042 * pelo * ss(.30, .38, D.Y) * ss(.52, .46, D.Z) # the long coat
d = gaussian_filter(cane, .5); v, f, N, ao = D.maglia(d, 2600); x, y, z = v.T; ax = np.abs(x); nero, bianco, foc = np.array([.030, .027, .030]), np.array([.80, .77, .71]), np.array([.36, .17, .06]); w = np.zeros(len(v))
w = np.maximum(w, ss(.045, .020, np.abs((z - .335) + (y - .55) * .55) - .015)); w = np.maximum(w, ((z > .245) & (y < .56)) * 1.); w = np.maximum(w, ((ax < .020 + .12 * np.clip(z - .50, 0, 1)) & (z > .43) & (y > .66)) * 1.); w = np.maximum(w, ((z > .545)) * 1.); w = np.maximum(w, ((z > .05) & (y < .20)) * 1.); w = np.maximum(w, ((z < -.1) & (y < .105)) * 1.); w = np.maximum(w, ss(-.62, -.66, z))
c = nero + (bianco - nero) * w[:, None]; c[(z > .634) & (y > .652)] = (.012, .010, .010); lin = (np.abs(y - (.645 - .12 * (z - .6))) < .008) & (z > .54); c[lin] = (.05, .03, .03); c *= (.50 + .60 * ao)[:, None]; C = np.c_[c, ((y > .30) & (z < .50)).astype(float) * .5]
P_, N_, C_, F_ = [v], [N], [C], [f]; occhi(P_, N_, C_, F_, (.050, .722, .508), .0135, (.045, .020, .006), len(v)); Pd, Nd, Cd, Fd = [np.concatenate(q) for q in (P_, N_, C_, F_)]; scrivi(sys.argv[2], 'sheepdog', Pd, Nd, Cd, Fd)
if len(sys.argv) > 3: # a quick look from three sides, one pixel at a time
    def guarda(P, N, C, F, W, H, sc, az, el, ce):
        ca, sa, c_, s_ = np.cos(az), np.sin(az), np.cos(el), np.sin(el); R = np.array([[ca, 0, -sa], [-s_ * sa, c_, -s_ * ca], [c_ * sa, s_, c_ * ca]]); q = (P - np.array(ce)) @ R.T; px = q[:, 0] * sc + W / 2; py = H / 2 - q[:, 1] * sc; zb = np.full((H, W), -9.); im = np.full((H, W, 3), .55); lu = np.array([.45, .75, .5]); lu /= np.linalg.norm(lu); sh = (.34 + .80 * np.clip(N @ lu, 0, 1))[:, None] * C[:, :3]
        for t in F:
            a, b = px[t], py[t]; x0, x1, y0, y1 = int(max(0, a.min())), int(min(W - 1, a.max()) + 1), int(max(0, b.min())), int(min(H - 1, b.max()) + 1); D_ = (b[1] - b[2]) * (a[0] - a[2]) + (a[2] - a[1]) * (b[0] - b[2])
            if x1 < x0 or y1 < y0 or abs(D_) < 1e-9: continue
            X_, Y_ = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1)); X_, Y_ = np.clip(X_, 0, W - 1), np.clip(Y_, 0, H - 1); l0 = ((b[1] - b[2]) * (X_ - a[2]) + (a[2] - a[1]) * (Y_ - b[2])) / D_; l1 = ((b[2] - b[0]) * (X_ - a[2]) + (a[0] - a[2]) * (Y_ - b[2])) / D_; l2 = 1 - l0 - l1; m = (l0 >= -.01) & (l1 >= -.01) & (l2 >= -.01); zz = l0 * q[t[0], 2] + l1 * q[t[1], 2] + l2 * q[t[2], 2]; m &= zz > zb[Y_, X_]
            zb[Y_[m], X_[m]] = zz[m]; im[Y_[m], X_[m]] = l0[m][:, None] * sh[t[0]] + l1[m][:, None] * sh[t[1]] + l2[m][:, None] * sh[t[2]]
        return Image.fromarray((np.clip(im, 0, 1)**(1 / 2.2) * 255).astype(np.uint8))
    o = Image.new('RGB', (1500, 900))
    for i, (az, el) in enumerate(((np.pi / 2, .1), (.5, .25), (2.5, .35))): o.paste(guarda(Ps, Ns, Cs, Fs, 500, 450, 230, az, el, (0, .62, .1)), (i * 500, 0)); o.paste(guarda(Pd, Nd, Cd, Fd, 500, 450, 300, az, el, (0, .42, -.05)), (i * 500, 450))
    o.save(sys.argv[3])
