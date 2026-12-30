# Modelling clay: shapes joined softly in a distance field, then a light mesh with colours. Shared by the animals of the lighthouse course.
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
    open(nome, 'w').write('// %s: made by art/blender/faro. Positions in 1/18000 m, normals, colours (the last one: how much it is wool)\nexport default {p:"%s",n:"%s",c:"%s",i:"%s",k:%d};\n' % (chi, b64(np.round(P * K).astype('<i2')), b64(np.round(np.c_[N, np.zeros(len(N))] * 127).astype('i1')), b64(np.round(c * 255).astype('u1')), b64(F.astype('<u2')), K)); print(nome, len(F), 'faces', len(P), 'points', os.path.getsize(nome) // 1024, 'KB')
def guarda(P, N, C, F, W, H, sc, az, el, ce):
    ca, sa, c_, s_ = np.cos(az), np.sin(az), np.cos(el), np.sin(el); R = np.array([[ca, 0, -sa], [-s_ * sa, c_, -s_ * ca], [c_ * sa, s_, c_ * ca]]); q = (P - np.array(ce)) @ R.T; px = q[:, 0] * sc + W / 2; py = H / 2 - q[:, 1] * sc; zb = np.full((H, W), -9.); im = np.full((H, W, 3), .55); lu = np.array([.45, .75, .5]); lu /= np.linalg.norm(lu); sh = (.34 + .80 * np.clip(N @ lu, 0, 1))[:, None] * C[:, :3]
    for t in F:
        a, b = px[t], py[t]; x0, x1, y0, y1 = int(max(0, a.min())), int(min(W - 1, a.max()) + 1), int(max(0, b.min())), int(min(H - 1, b.max()) + 1); D_ = (b[1] - b[2]) * (a[0] - a[2]) + (a[2] - a[1]) * (b[0] - b[2])
        if x1 < x0 or y1 < y0 or abs(D_) < 1e-9: continue
        X_, Y_ = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1)); X_, Y_ = np.clip(X_, 0, W - 1), np.clip(Y_, 0, H - 1); l0 = ((b[1] - b[2]) * (X_ - a[2]) + (a[2] - a[1]) * (Y_ - b[2])) / D_; l1 = ((b[2] - b[0]) * (X_ - a[2]) + (a[0] - a[2]) * (Y_ - b[2])) / D_; l2 = 1 - l0 - l1; m = (l0 >= -.01) & (l1 >= -.01) & (l2 >= -.01); zz = l0 * q[t[0], 2] + l1 * q[t[1], 2] + l2 * q[t[2], 2]; m &= zz > zb[Y_, X_]
        zb[Y_[m], X_[m]] = zz[m]; im[Y_[m], X_[m]] = l0[m][:, None] * sh[t[0]] + l1[m][:, None] * sh[t[1]] + l2[m][:, None] * sh[t[2]]
    return Image.fromarray((np.clip(im, 0, 1)**(1 / 2.2) * 255).astype(np.uint8))

