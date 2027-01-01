# The clouds of every sky: cumulus built like a cauliflower (puffs on puffs on puffs), then the light goes THROUGH them from five sides, one picture for each side.
# The game mixes the five with where its sun is, so the same clouds are right at noon, against the light and at sunset (game/cielo.js).
#   python -I art/nuvole.py <out folder> cumuli|veli [seed] [half]
# cumuli_a = light from the right, from the left, from above; cumuli_b = from behind the cloud, how much cloud there is, from us. 2048 x 768 = 120 degrees x 45, periodic sideways
# veli = the thin clouds very high up, 1024 x 1024, periodic both ways: combed cirrus, little sheep, soft veil
import sys, os, math, time, numpy as np, OpenImageIO as oiio
from concurrent.futures import ThreadPoolExecutor
OUT, CHE = sys.argv[1:3]; SEME = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 7; Q = 0.5 if 'half' in sys.argv else 1.; W, H = int(2048 * Q), int(768 * Q); f4 = np.float32; t0 = time.time(); dice = lambda *a: print(f'{time.time() - t0:6.1f}', *a, flush=True)
DZ = 2. # a slice every two pixels of depth
def webp(n, M, q): M = np.ascontiguousarray(np.clip(M[::-1], 0, 1), f4); s = oiio.ImageSpec(M.shape[1], M.shape[0], 3, 'uint8'); s.attribute('Compression', f'webp:{q}'); b = oiio.ImageBuf(s); b.set_pixels(oiio.ROI(), M); p = os.path.join(OUT, n + '.webp'); assert b.write(p), b.geterror(); dice(n, os.path.getsize(p) // 1024, 'KB')
def jpg(n, M): M = np.ascontiguousarray(np.clip(M[::-1], 0, 1), f4); s = oiio.ImageSpec(M.shape[1], M.shape[0], 3, 'uint8'); b = oiio.ImageBuf(s); b.set_pixels(oiio.ROI(), M); b.write(os.path.join(OUT, n + '.jpg'))
def sm(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
# ================= the high ones =================
if CHE == 'veli':
    N = 1024; r = np.random.default_rng(SEME); k = np.fft.fftfreq(N) * N; KX, KY = np.meshgrid(k, k); K = np.hypot(KX, KY); K[0, 0] = 1
    def campo(a, lo, hi, sx=1., sy=1.): # soft periodic noise: power law between two sizes
        F = np.fft.fft2(r.normal(size=(N, N))); q = np.hypot(KX * sx, KY * sy); q[0, 0] = 1; G = np.real(np.fft.ifft2(F * q ** -a * (q > lo) * np.exp(-(q / hi) ** 2))); return ((G - G.mean()) / G.std()).astype(f4)
    def leggi(A, y, x): yi, xi = np.floor(y).astype(int), np.floor(x).astype(int); fy, fx = (y - yi)[..., None] if A.ndim == 3 else y - yi, (x - xi)[..., None] if A.ndim == 3 else x - xi; a, b, c, d = A[yi % N, xi % N], A[yi % N, (xi + 1) % N], A[(yi + 1) % N, xi % N], A[(yi + 1) % N, (xi + 1) % N]; return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy
    Y, X = np.meshgrid(np.arange(N), np.arange(N), indexing='ij'); Y, X = Y.astype(f4), X.astype(f4)
    # cirrus: noise pulled along the lines of the wind, long fibres that curl at one end
    p1, p2 = campo(3.2, 0, 6), campo(2.8, 1, 14); vx, vy = 1 + .15 * p2, .42 * p1 + .16 * p2; l = np.hypot(vx, vy); V = np.stack([vx / l, vy / l], -1); G = np.stack([campo(1.05, 7, 150), campo(1.9, 2, 40, .6, 1.)], -1); acc = np.zeros((N, N, 2), f4); M = 512
    def tira(y0): # a strip of rows, both ways along the wind: the fibres go on for a long way on one side only, as if they fell
        o = np.zeros((128, N, 2), f4)
        for v, n, m in ((1, 60, 30), (-1, 26, 11)):
            y, x = Y[y0:y0 + 128].copy(), X[y0:y0 + 128].copy()
            for i in range(n): o += leggi(G, y, x) * math.exp(-(i / m) ** 2); q = leggi(V, y, x); x += q[..., 0] * v * 3.; y += q[..., 1] * v * 3.
        return y0, o
    with ThreadPoolExecutor(4) as ex:
        for y0, o in ex.map(tira, range(0, N, 128)): acc[y0:y0 + 128] = o
    acc -= acc.mean((0, 1)); acc /= acc.std((0, 1)); fibre, ciuffi = acc[..., 0], acc[..., 1]; zone = campo(2.6, 0, 5); cir = sm(-.1, 2.7, .55 * zone + .86 * ciuffi + .34 * fibre) * (.80 + .20 * sm(-1.5, 1.5, fibre)); dice('cirri', cir.mean())
    # little sheep: rows of small puffs, close together in some places and scattered in others
    def chiazze(k0, largo, sx, sy): # soft spots, all of about one size: noise that has only waves of that length
        F = np.fft.fft2(r.normal(size=(N, N))); q = np.hypot(KX * sx, KY * sy); G = np.real(np.fft.ifft2(F * np.exp(-((q / k0 - 1) / largo) ** 2))); return ((G - G.mean()) / G.std()).astype(f4)
    banchi = campo(2.7, 1, 7); w1, w2 = campo(2.0, 3, 30) * 7, campo(2.0, 3, 30) * 7; spo = leggi(.80 * chiazze(44, .30, 1.25, .82) + .45 * chiazze(84, .35, 1.1, .9), Y + w1, X + w2); sf = campo(1.3, 24, 300); q = spo + .95 * banchi - .10
    pe = sm(-.1, 2.5, q + .16 * sf) ** 1.15 * (.86 + .14 * sm(-1.4, 1.4, spo)); dice('pecorelle', pe.mean())
    # a veil
    ve = sm(-1.9, 2.5, campo(2.5, 1, 40, .6, 1.) + .5 * ciuffi + .12 * fibre); M = np.stack([cir, pe, ve], -1).astype(f4); webp('veli', M, 76); jpg('veli_p', np.concatenate([np.repeat(M[:, :, i:i + 1], 3, 2)[::2, ::2] for i in range(3)], 1)); dice('fatto'); sys.exit()
# ================= the big ones =================
def pesi(n, passo, r): # how each of n places mixes the knots of a soft noise, one knot every `passo`
    x = np.arange(n) / passo + r.random(); i = np.floor(x).astype(int); f = x - i; m = i[-1] + 3; M = np.zeros((n, m), f4); R = np.arange(n); f = f * f * (3 - 2 * f); M[R, i] = 1 - f; M[R, i + 1] = f; return M
def rumore(sh, passo, r): # soft noise -1..1, knots every `passo` pixels (fast: three products of matrices)
    Ay, Ax, Az = pesi(sh[0], passo, r), pesi(sh[1], passo, r), pesi(sh[2], passo / DZ, r); N = r.uniform(-1, 1, (Ay.shape[1], Ax.shape[1], Az.shape[1])).astype(f4); N = np.tensordot(Ay, N, (1, 0)); N = np.einsum('yjk,xj->yxk', N, Ax, optimize=True); return N @ Az.T
def versi(n, r, giu): # directions spread evenly over the side that can be seen, a little shaken (we are at -z)
    i = np.arange(n) + .5; f = math.pi * (1 + 5 ** .5) * i + r.uniform(0, 6.28); z = 1 - 2 * i / n; s = np.sqrt(1 - z * z); v = np.stack([np.cos(f) * s, np.sin(f) * s, z], 1) + r.normal(size=(n, 3)) * .17; v /= np.linalg.norm(v, axis=1, keepdims=True); return v[(v[:, 2] < .42) & (v[:, 1] > giu)]
def cumulo(w, h, seme, tilt=.0, torri=None, rado=0.): # one cloud, w x h pixels; tilt: how much we look at it from below; rado: how torn it is
    r = np.random.default_rng(seme); d = min(w * .42, h * 1.15); S = []; nt = torri or max(1, int(round(w / h * r.uniform(.9, 1.5)))); cime = [(r.uniform(-.62, .62) if nt > 1 else r.uniform(-.2, .2), r.uniform(.5, 1.), r.uniform(.20, .36)) for _ in range(nt)]; cime[r.integers(nt)] = (r.uniform(-.34, .34), 1., r.uniform(.26, .40)); n0 = max(4, int(round(w / h * 4.6)))
    prof = lambda q: max([.13 + .10 * (1 - q * q)] + [a * math.exp(-((q - c) / (l * (1. if q < c else 1.15))) ** 2 * 1.35) for c, a, l in cime]) # how tall the cloud is at q, from -1 to 1
    for i in range(n0): # the big heads
        q = (i + .5 + r.uniform(-.36, .36)) / n0 * 2 - 1; k = prof(q); R = h * (.11 + .22 * k) * r.uniform(.85, 1.15); x = q * (w / 2 - R * .6)
        if rado and k < .36: continue
        S.append((x, max(R * .3, h * k - R), r.uniform(-.30, .30) * d, R))
        y = h * k - R * 1.9
        while y > R * .2: S.append((x + r.uniform(-.55, .55) * R, y, r.uniform(-.42, .30) * d, R * r.uniform(.95, 1.25))); y -= R * 1.1
    L = [S]
    for liv, (n, a, b) in enumerate(((30, .32, .55), (20, .32, .52), (16, .34, .56))):
        N = []
        for x, y, z, R in L[-1]:
            if R < 5.: continue
            for v in versi(n if R > 12 else n // 2, r, -.35 if liv == 0 else -.6): e = R * r.uniform(a, b); g = R * r.uniform(.74, 1.); N.append((x + v[0] * g, y + v[1] * g, z + v[2] * g, e))
        L.append(N)
    A = np.array([q for l in L for q in l]); A = A[A[:, 1] > -A[:, 3] * .5]; lo, hi = (A[:, :3] - A[:, 3:4]).min(0), (A[:, :3] + A[:, 3:4]).max(0); A[:, 1] -= (A[:, 2] - lo[2]) * tilt; lo[1] = -(hi[2] - lo[2]) * tilt - 6; m = 9; X, Y, Z = int(hi[0] - lo[0]) + 2 * m, int(hi[1] - lo[1]) + 2 * m, int((hi[2] - lo[2]) / DZ) + 9; F = np.full((Y, X, Z), -90., f4); base = m - lo[1]
    for x, y, z, R in A:
        yy, xx, zz = base + y, x - lo[0] + m, z - lo[2] + 8; R_ = R + 3.; y0, y1, x0, x1, z0, z1 = max(0, int(yy - R_)), min(Y, int(yy + R_) + 2), max(0, int(xx - R_)), min(X, int(xx + R_) + 2), max(0, int((zz - R_) / DZ)), min(Z, int((zz + R_) / DZ) + 2)
        if y0 >= y1 or x0 >= x1 or z0 >= z1: continue
        a, b, c = (np.arange(y0, y1) - yy) ** 2, (np.arange(x0, x1) - xx) ** 2, (np.arange(z0, z1) * DZ - zz) ** 2; G = R - np.sqrt(a[:, None, None] + b[None, :, None] + c[None, None, :]).astype(f4); V = F[y0:y1, x0:x1, z0:z1]; np.maximum(V, G, out=V)
    sh = F.shape; u = h / 300; n1 = rumore(sh, max(5, 50 * u), r); n2 = rumore(sh, max(4, 20 * u), r); n1 *= 11 * u; n1 += n2 * (8 * u) - 4 * u; n3 = rumore(sh, max(3, 8 * u), r); n1 += n3 * (4. * u + .5); n4 = rumore(sh, 3.1, r); n1 += n4 * 1.2; F += np.minimum(n1, 2.6); del n1, n4 # (it only eats them away: growing out of a puff it would be cut where the puff was measured)
    alto = (np.arange(Y)[:, None, None] - base + (np.arange(Z)[None, None, :] * DZ - 8) * tilt).astype(f4); lato = np.abs((np.arange(X) - X / 2) / (X / 2))[None, :, None].astype(f4); mo = 1.6 + 6. * u * np.clip(1 - alto / (h * .30), 0, 1) + 4. * u * np.clip(lato - .5, 0, 1) + rado * 16 * u # crisp on top, frayed at the foot and at the sides
    D = np.clip((F + 1.2 - rado * 10 * u) / (mo + 2.2), 0, 1); D *= D * (3 - 2 * D); D *= np.clip((alto + 9 * u * n2 + 5 * u * n3 + 2.) / (11 * u + 2.5), 0, 1); del F, n2, n3, alto; D *= 46. / h * (1 - .6 * rado) # how thick: the same for a cloud near or far
    P = []; Tv = np.cumsum(D * DZ, 2); We = np.exp(-(Tv - D * DZ)) * (1 - np.exp(-D * DZ)); al = 1 - np.exp(-Tv[:, :, -1]); del Tv
    def luce(t): return .50 * np.exp(-t) + .31 * np.exp(-.26 * t) + .19 * np.exp(-.055 * t) # what gets through by bouncing from drop to drop
    def prendi(t): P.append((We * luce(t)).sum(2) / np.maximum(We.sum(2), 1e-5))
    c = np.cumsum(D, 1); prendi(c[:, -1:, :] - c); prendi(c - D); c = np.cumsum(D, 0); prendi(c[-1:, :, :] - c); c = np.cumsum(D, 2) * DZ; prendi(c[:, :, -1:] - c); prendi(c - D * DZ); return np.stack(P + [al], -1).astype(f4), base, X / 2
def compone(L): # from the farthest to the nearest, one over the other; what leaves on the right comes back on the left
    T = np.zeros((H, W, 6), f4); gr = [q for q in L if q[2] * q[3] * Q * Q > 9e4]
    with ThreadPoolExecutor(4) as ex: fatti = dict(zip([id(q) for q in L if q not in gr], ex.map(lambda q: cumulo(*[v * Q for v in q[2:4]], *q[4:]), [q for q in L if q not in gr])))
    for q in L:
        P, b, cx = fatti[id(q)] if id(q) in fatti else cumulo(*[v * Q for v in q[2:4]], *q[4:]); x, y = q[:2]; y0 = int(y * Q - b); ix = (np.arange(P.shape[1]) + int(x * Q - cx)) % W; j = np.arange(P.shape[0]); k = (j + y0 >= 0) & (j + y0 < H); V = T[np.ix_(j[k] + y0, ix)]; a = P[k][..., 5:6]; T[np.ix_(j[k] + y0, ix)] = V * (1 - a) + np.concatenate([P[k][..., :5] * a, a], -1)
    return T
r = np.random.default_rng(SEME); L = []; seme = lambda: int(r.integers(1e6))
for i in range(30): q = r.random(); w = 40 + 190 * q * q * r.uniform(.7, 1.3) + 50 * r.random(); L.append(((i + r.uniform(0, 1)) / 30 * 2048, 2 + 62 * q + 10 * r.random(), w, w * r.uniform(.18, .46), seme(), .03)) # a far row along the horizon
L.sort(key=lambda q: -q[1]) # the higher, the nearer: but among the far ones the lower hides the higher
for i in range(6): w = r.uniform(200, 330); L.append(((i + r.uniform(.15, .85)) / 6 * 2048, r.uniform(84, 150), w, w * r.uniform(.36, .56), seme(), .10))
for x, y, w, h, n in ((330, 112, 880, 262, 5), (1120, 132, 380, 318, 2), (1660, 168, 560, 214, 3)): L.append((x + r.uniform(-30, 30), y + r.uniform(-10, 14), w, h, seme(), .16, n))
for x, y, w in ((800, 330, 250), (1420, 392, 300), (60, 470, 220), (1960, 300, 190), (640, 540, 330)): L.append((x + r.uniform(-40, 40), y, w, w * r.uniform(.20, .28), seme(), .22, None, r.uniform(.7, 1.1))) # torn rags of cloud higher up
T = compone(L); dice('nubi', len(L)); T[-int(40 * Q):] *= np.linspace(1, 0, int(40 * Q))[:, None, None] ** 1.5; A = T[..., 5:6]; P = np.where(A > 1e-4, T[..., :5] / np.maximum(A, 1e-4), 0)
# where there is no cloud the light goes on with the colour of the nearest cloud, so that the edges do not darken
num, den = P * A, A + 1e-6
for s in (1, 2, 4, 8, 16, 32, 64, 128, 256): # (as far as the picture goes: where the colour stops the format leaves thin lines in the empty sky)
    for ax in (0, 1): num = num + .5 * (np.roll(num, s, ax) + np.roll(num, -s, ax)); den = den + .5 * (np.roll(den, s, ax) + np.roll(den, -s, ax))
P = np.where(A > .03, P, num / den); np.savez_compressed(os.path.join(OUT, 'T.npz'), P=(np.clip(P, 0, 1) * 255).astype(np.uint8), A=(A * 255).astype(np.uint8))
webp(CHE + '_a', P[..., :3], 80); webp(CHE + '_b', np.concatenate([P[..., 3:4], A, P[..., 4:5]], -1), 82) # (how much cloud there is goes in the green: it is the one the format keeps sharp); dice('media dove c e nube', [round(float((P[..., i] * A[..., 0]).sum() / A.sum()), 3) for i in range(5)], 'coperto', round(float(A.mean()), 3))
# proofs with the colours of the game: the sun high on the right, in front of us behind the clouds, low on the left
lin = lambda h: np.array([((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 for i in (0, 2, 4)])
def prova(l, n, hz, zn, cA, cB, sg):
    hz, zn, cA, cB, sg = map(lin, (hz, zn, cA, cB, sg)); y = np.arange(H)[:, None, None] / H * .707; az = (np.arange(W) / W - .5)[None, :, None] * 2.094; l = np.array(l, float); l /= np.linalg.norm(l); dx, dz = np.sin(az), np.cos(az); ds = l[0] * np.cos(az) - l[2] * np.sin(az); di = l[0] * dx + l[2] * dz; w = [np.maximum(ds, 0) ** 2, np.maximum(-ds, 0) ** 2, l[1] ** 2 + 0 * ds, np.maximum(di, 0) ** 2, np.maximum(-di, 0) ** 2]; d = sum(P[..., i:i + 1] * w[i] for i in range(5)); av = P[..., 2:3] * .6 + P[..., 4:5] * .4; s = np.maximum(di * np.sqrt(1 - y * y) + l[1] * y, 0); c = hz + (zn - hz) * y ** .45 + sg * (s ** 6 * .18 + s ** 64 * .35); lit = -.30 + .95 * av + 1.25 * d; m = cA + (cB - cA) * np.clip(lit, -.25, 1.15) + sg * P[..., 3:4] * s ** 10 * .6; f = np.exp(-y * 9) * .55; m = m * (1 - f) + hz * f; I = c * (1 - A) + m * A; I = np.clip(I, 0, 1); jpg(n, np.where(I < .0031308, I * 12.92, 1.055 * I ** (1 / 2.4) - .055))
prova((.6, .7, -.35), 'p_giorno', 'c4e8f6', '1466d2', 'b4c4d4', 'ffffff', 'fff4dc'); prova((.1, .30, .9), 'p_sole', 'ffc08a', '3d6cc4', 'b48a9c', 'ffd8b4', 'ffb870'); prova((-.8, .35, .3), 'p_jazz', 'bce0f2', '1a56be', 'e0a8b4', 'fffaee', 'ffe2ac'); dice('fatto')
