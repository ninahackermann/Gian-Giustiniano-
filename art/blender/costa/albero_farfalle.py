# The tree of the butterflies in the glass house of the Costa: an old fig whose five roots climb round each other and each one becomes a branch, towards the road (+x).
#   <bl>/bin/python -W ignore art/blender/costa/albero_farfalle.py game/modelli/costa_animali.js [preview.png]     (only the line «albero» of that file is written again)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'faro')); from argilla import *
from scipy.ndimage import distance_transform_edt
K = lambda h: (np.array([h >> 16 & 255, h >> 8 & 255, h & 255]) / 255)**2.2; g = np.random.default_rng(11)
def linea(Q, n):  # smooth through the points: x y z radius
    Q = np.array(Q, float); m = len(Q); o = []
    for i in range(m - 1):
        a, b, c, d = Q[max(i - 1, 0)], Q[i], Q[i + 1], Q[min(i + 2, m - 1)]; t = np.linspace(0, 1, n, endpoint=False)[:, None]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t**3))
    return np.concatenate(o + [Q[-1:]])
ASSE = linea([[0, 0, 0, 0], [.35, 2.2, .15, 0], [1.3, 4.6, .1, 0], [3.0, 7.2, -.1, 0], [4.4, 8.8, 0, 0]], 12)
def asse(t): i = t * (len(ASSE) - 1); j = int(min(i, len(ASSE) - 2)); return ASSE[j, :3] + (ASSE[j + 1, :3] - ASSE[j, :3]) * (i - j)
RAMI = [[(7.0, 10.6, 1.6), (10.6, 12.1, 3.2), (14.2, 12.6, 4.4)], [(6.0, 11.6, -2.2), (8.0, 14.6, -4.6), (10.6, 16.0, -7.4)], [(4.2, 11.6, 2.6), (3.6, 14.6, 5.4), (4.6, 17.2, 8.2)], [(3.4, 11.2, -2.4), (1.4, 14.0, -5.4), (.2, 15.6, -8.8)], [(5.8, 12.4, .4), (7.4, 15.6, .8), (8.0, 19.0, .6)], [(7.4, 10.2, -1.6), (11.2, 10.9, -3.4), (15.0, 10.6, -5.4)]]
FILI = []
for k, R in enumerate(RAMI):
    f0 = k / len(RAMI) * 2 * np.pi; Q = []
    for r, y, w in ((3.3, -.55, .22), (2.3, .10, .34), (1.35, .85, .50)): Q.append((np.cos(f0) * r * (1 + .2 * np.sin(k * 5)), y, np.sin(f0) * r, w))
    for t in np.linspace(.22, .92, 6): c = asse(t); a = f0 + 2.6 * t; r = .74 - .30 * t; Q.append((c[0] + np.cos(a) * r, c[1], c[2] + np.sin(a) * r, .56 - .13 * t))
    for i, p in enumerate(R): Q.append((*p, (.36, .25, .13)[i]))
    FILI.append(linea(Q, 7))
C = Campo(.115, (-4.4, -1.2, -10), (16, 20, 9.4)); d = np.full(C.X.shape, 9., np.float32)
def capsula(d, a, b, k):  # only in the block round it
    p, q, ra, rb = a[:3], b[:3], a[3], b[3]; R = max(ra, rb) + .9; lo = np.minimum(p, q) - R; hi = np.maximum(p, q) + R; w = tuple(slice(max(0, int((lo[i] - C.lo[i]) / C.V)), min(C.n[i], int((hi[i] - C.lo[i]) / C.V) + 2)) for i in range(3)); v = q - p; X, Y, Z = C.X[w], C.Y[w], C.Z[w]; t = np.clip(((X - p[0]) * v[0] + (Y - p[1]) * v[1] + (Z - p[2]) * v[2]) / (v.dot(v) + 1e-9), 0, 1); d[w] = smin(d[w], np.sqrt((X - p[0] - v[0] * t)**2 + (Y - p[1] - v[1] * t)**2 + (Z - p[2] - v[2] * t)**2) - (ra + (rb - ra) * t), k)
for F in FILI:
    s = np.full(d.shape, 9., np.float32) if 0 else None
    for a, b in zip(F[:-1], F[1:]): capsula(d, a, b, .16)
n = gaussian_filter(g.normal(0, 1, d.shape).astype(np.float32), (2.0, 7, 2.0)); d += .05 * n / n.std() * np.clip(1.6 - np.abs(d), 0, 1) * .55  # the bark, along the trunk
v, f, N, _ = C.maglia(d, int(os.environ.get('FACCE', 3400)))
ao = np.clip(sum(C.campo(d, v + N * h) / h for h in (.25, .6, 1.2)) / 3, 0, 1); rr = gaussian_filter(g.normal(0, 1, d.shape).astype(np.float32), 5); rr /= rr.std(); q = C.campo(rr, v)
c = K(0x94806a) * (1 + .10 * q[:, None]); m = ss(.2, .9, N[:, 1] * .5 + .35 * q + .5 * ss(4, 0, v[:, 1])); c = c * (1 - .55 * m[:, None]) + K(0x6b7a3c) * .55 * m[:, None]; c = c * (.34 + .66 * ao[:, None]); P, Nn, Cc, Ff = [v], [N], [c], [f]; tot = len(v); POSTI = []
# the twigs: thin tubes that leave the branches
for i, F in enumerate(FILI):
    B = F[-15:]
    for j, t in enumerate((3, 6, 9, 11, 14)):
        a = B[t, :3]; tg = B[min(t + 1, 14), :3] - B[max(t - 1, 0), :3]; tg /= np.linalg.norm(tg); z = g.normal(0, 1, 3); z -= tg * z.dot(tg); z /= np.linalg.norm(z); z[1] = abs(z[1]) * .6 + .1; L = 1.5 + 1.7 * g.random(); D = tg * .75 + z * .85; D /= np.linalg.norm(D); T = linea([(*a, B[t, 3] * .62), (*(a + D * L * .5 + [0, .12, 0]), .075), (*(a + D * L + [0, -.10, 0]), .03)], 3)
        T = T[::1]; e1 = np.cross(D, [0, 1, .01]); e1 /= np.linalg.norm(e1); e2 = np.cross(D, e1); an = np.arange(4) / 4 * 2 * np.pi; r_ = np.cos(an)[:, None] * e1 + np.sin(an)[:, None] * e2; V = (T[:, None, :3] + r_[None] * T[:, None, 3:4]).reshape(-1, 3); NN = np.tile(r_, (len(T), 1)); ii = []
        for u in range(len(T) - 1):
            for w in range(4): x0, x1, y0, y1 = u * 4 + w, u * 4 + (w + 1) % 4, (u + 1) * 4 + w, (u + 1) * 4 + (w + 1) % 4; ii += [(x0, y0, x1), (x1, y0, y1)]
        ii = np.array(ii); fn = np.cross(V[ii[:, 1]] - V[ii[:, 0]], V[ii[:, 2]] - V[ii[:, 0]]); ii = np.where(((fn * NN[ii[:, 0]]).sum(1) < 0)[:, None], ii[:, ::-1], ii); P.append(V); Nn.append(NN); Cc.append(np.tile(K(0x8a7560) * .8, (len(V), 1))); Ff.append(ii + tot); tot += len(V)
        for u in range(1, len(T)): POSTI.append((T[u, :3], r_[(u * 3 + j) % 4]))
P, Nn, Cc, Ff = map(np.concatenate, (P, Nn, Cc, Ff))
# where a butterfly can rest: on the branches and the twigs, not too close to one another
al = [(v[i], N[i]) for i in g.permutation(len(v)) if v[i, 1] > 5.2]; scelti = []
for p, nn in [POSTI[i] for i in g.permutation(len(POSTI))] + al:
    if all(np.sum((p - q_)**2) > .52**2 for q_, _ in scelti): scelti.append((p, nn))
    if len(scelti) >= 260: break
g.shuffle(scelti := list(scelti)) if 0 else None; S = np.array([np.r_[p, nn * 12] for p, nn in scelti]); S = S[g.permutation(len(S))]; print(len(S), 'places', P.min(0).round(1), P.max(0).round(1), len(P), 'points', len(Ff), 'faces')
b64 = lambda q: base64.b64encode(q.tobytes()).decode(); H = 1500; f_ = sys.argv[1]; righe = [r for r in open(f_).read().split('\n') if r and not r.startswith('export const albero')]
righe.append('export const albero = {p:"%s",n:"%s",c:"%s",i:"%s",s:"%s",k:%d};' % (b64(np.round(P * H).astype('<i2')), b64(np.round(np.c_[Nn, np.zeros(len(Nn))] * 127).astype('i1')), b64((np.c_[np.clip(Cc, 0, 1)**(1 / 2.2), np.zeros(len(Cc))] * 255 + .5).astype('u1')), b64(Ff.astype('<u2')), b64(np.round(S * H).astype('<i2')), H)); open(f_, 'w').write('\n'.join(righe) + '\n'); print(os.path.getsize(f_) // 1024, 'KB')
if len(sys.argv) > 2: W = [guarda(P, Nn, Cc, Ff, 700, 760, 32, az, .12, (5, 9.5, 0)) for az in (0., -1.57)]; im = Image.new('RGB', (1400, 760)); [im.paste(w, (i * 700, 0)) for i, w in enumerate(W)]; im.save(sys.argv[2])
