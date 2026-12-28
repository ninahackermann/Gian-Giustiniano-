"""La stampa sulla maglietta di Gabri: il muso di un bovaro del bernese e una calopsita ancestrale (grigia) tutta intera.
python stampa_maglia.py uscita.png   (solo numpy: ogni forma e' una distanza, quindi i bordi sono puliti)"""
import sys, zlib, struct
import numpy as np
N, K = 1024, 2; M = N * K
im = np.ones((M, M, 3), 'f4') * np.array([1.0, 0.995, 0.98], 'f4')
hx = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], 'f4')
class F:
    """una forma: distanza dal bordo (negativa dentro) e il riquadro che la contiene, cosi' si calcola solo dove serve"""
    def __init__(s, f, b): s.f, s.b = f, b
    def __add__(s, k): return F(lambda x, y: s.f(x, y) + k, s.b)
def ell(cx, cy, a, b, r=0.0):
    c, s = np.cos(np.radians(r)), np.sin(np.radians(r)); m = max(a, b)
    return F(lambda x, y: (np.sqrt((((x - cx) * c + (y - cy) * s) / a) ** 2 + ((-(x - cx) * s + (y - cy) * c) / b) ** 2) - 1) * min(a, b), (cx - m, cy - m, cx + m, cy + m))
def via(P, R, n=8):
    """una pennellata: linea morbida per i punti P, spessa R (un numero per punto)"""
    P = np.array(P, 'f4'); R = np.array(R, 'f4') * np.ones(len(P)); t = np.linspace(0, len(P) - 1, (len(P) - 1) * n + 1); Q = []; r = np.interp(t, range(len(P)), R)
    for u in t:
        i = min(int(u), len(P) - 2); f = u - i; p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]; Q.append(.5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3))
    Q = np.array(Q); m = r.max()
    def f(x, y):
        d = np.full(x.shape, 1e9, 'f4')
        for (ax, ay), (bx, by), ra, rb in zip(Q[:-1], Q[1:], r[:-1], r[1:]):
            vx, vy = bx - ax, by - ay; h = np.clip(((x - ax) * vx + (y - ay) * vy) / (vx * vx + vy * vy + 1e-6), 0, 1); d = np.minimum(d, np.hypot(x - ax - vx * h, y - ay - vy * h) - (ra + (rb - ra) * h))
        return d
    return F(f, (Q[:, 0].min() - m, Q[:, 1].min() - m, Q[:, 0].max() + m, Q[:, 1].max() + m))
def mn(*L): return F(lambda x, y: np.minimum.reduce([q.f(x, y) for q in L]), (min(q.b[0] for q in L), min(q.b[1] for q in L), max(q.b[2] for q in L), max(q.b[3] for q in L)))
def su(d, c, dentro=None, soft=0.6, k=1.0, ombra=0.0):
    x0, y0, x1, y1 = (int(max(0, min(M, v * K))) for v in (d.b[0] - soft - 2, d.b[1] - soft - 2, d.b[2] + soft + 3, d.b[3] + soft + 3)); y, x = np.mgrid[y0:y1, x0:x1].astype('f4'); x = (x + .5) / K; y = (y + .5) / K
    a = np.clip(.5 - d.f(x, y) / soft / 1.2, 0, 1) * k
    if dentro is not None: a = a * np.clip(.5 - dentro.f(x, y) / .72, 0, 1)
    ym, yh = (d.b[1] + d.b[3]) / 2, (d.b[3] - d.b[1]) / 2; col = hx(c)[None, None] * (1 - ombra * ((y - ym) / yh)[..., None]); z = im[y0:y1, x0:x1]; im[y0:y1, x0:x1] = z * (1 - a[..., None]) + np.clip(col, 0, 1) * a[..., None]
# ---------------- il bovaro: orecchie morbide, macchia bianca, guance ruggine, lingua fuori
X, Y = 372, 610
testa = mn(ell(X, Y - 40, 196, 176), ell(X, Y + 70, 158, 128)); orS = via([(X - 128, Y - 176), (X - 226, Y - 118), (X - 238, Y + 22), (X - 206, Y + 92)], [58, 66, 58, 34]); orD = via([(X + 128, Y - 176), (X + 226, Y - 118), (X + 238, Y + 22), (X + 206, Y + 92)], [58, 66, 58, 34])
su(mn(orS, orD), '#17141a'); su(testa, '#241f25', ombra=.12); su(mn(orS, orD) + 16, '#2d272e', soft=14, k=.8)
su(mn(ell(X - 112, Y + 74, 74, 92, 18), ell(X + 112, Y + 74, 74, 92, -18)), '#b4622c', testa, soft=5); su(mn(ell(X - 118, Y + 100, 40, 54, 18), ell(X + 118, Y + 100, 40, 54, -18)), '#cd7c3e', testa, soft=26, k=.8)
muso = mn(via([(X, Y - 206), (X, Y - 120), (X, Y - 30), (X, Y + 40)], [15, 20, 24, 58]), ell(X, Y + 92, 96, 74)); su(muso, '#fffaf0', testa, soft=3); su(ell(X, Y + 172, 78, 40), '#fffaf0', testa, soft=3)
for s in (-1, 1):
    su(ell(X + s * 82, Y - 96, 27, 19, s * 22), '#c9732f', soft=3); su(ell(X + s * 80, Y - 32, 30, 32), '#0c0a0d'); su(ell(X + s * 80, Y - 31, 23, 25), '#5a2f16'); su(ell(X + s * 80, Y - 32, 13, 14), '#0c0a0d'); su(ell(X + s * 80 - 9, Y - 43, 8.5, 9), '#ffffff'); su(ell(X + s * 80 + 9, Y - 20, 4, 4), '#ffffff', k=.8)
lingua = via([(X, Y + 128), (X + 2, Y + 160), (X + 4, Y + 186)], [25, 30, 25]); su(lingua, '#f2879a'); su(via([(X + 1, Y + 138), (X + 3, Y + 182)], [2.4, 1.6]), '#d15c74')
su(mn(via([(X, Y + 66), (X, Y + 112)], 4.5), via([(X, Y + 112), (X - 30, Y + 132), (X - 62, Y + 116)], [5, 5, 2.5]), via([(X, Y + 112), (X + 30, Y + 132), (X + 62, Y + 116)], [5, 5, 2.5])), '#1b1619')
su(mn(ell(X, Y + 46, 38, 26), ell(X, Y + 58, 22, 18)), '#121013'); su(ell(X - 11, Y + 36, 13, 6, -12), '#8d868e', soft=4)
for s in (-1, 1):
    for i in range(3): su(ell(X + s * (44 + 13 * (i % 2)), Y + 78 + 13 * i, 2.6, 2.6), '#b9aca2')
# ---------------- la calopsita ancestrale: grigia, spalla bianca, faccia gialla, guancia arancio, cresta alta e coda lunga
X, Y = 742, 470
ramo = via([(520, 846), (640, 826), (780, 838), (960, 806)], [10, 13, 12, 6]); su(ramo, '#7a4a2a'); su(via([(530, 842), (640, 821), (780, 833), (950, 802)], [2.5, 3.5, 3, 1.5]), '#a9713f')
for p, a in (((598, 806), -40), ((902, 794), 30)): su(ell(p[0], p[1], 30, 12, a), '#6fa65a'); su(ell(p[0] + 4, p[1] - 3, 20, 3, a), '#9ccb7f')
coda = mn(via([(X + 58, Y + 250), (X + 104, Y + 390), (X + 132, Y + 500)], [30, 22, 6]), via([(X + 40, Y + 260), (X + 78, Y + 390), (X + 96, Y + 478)], [28, 20, 6])); su(coda, '#5a5e68'); su(via([(X + 62, Y + 268), (X + 104, Y + 400), (X + 124, Y + 480)], [5, 4, 1.5]), '#83889a')
corpo = via([(X - 26, Y - 70), (X - 34, Y + 40), (X - 6, Y + 170), (X + 44, Y + 282)], [72, 104, 104, 44]); su(corpo, '#a5aab4', ombra=.10); su(via([(X - 84, Y + 0), (X - 96, Y + 90), (X - 56, Y + 200)], [26, 34, 26]), '#bcc1ca', corpo, soft=30, k=.8)
ala = via([(X + 26, Y + 10), (X + 52, Y + 120), (X + 74, Y + 250), (X + 100, Y + 344)], [56, 74, 46, 7]); su(ala, '#6e737f', ombra=.10); su(via([(X - 6, Y + 6), (X - 4, Y + 80), (X + 26, Y + 176)], [26, 38, 13]), '#ffffff', ala, soft=3)
for i in range(4): su(via([(X + 62 - 8 * i, Y + 118 + 20 * i), (X + 84 - 6 * i, Y + 220 + 14 * i), (X + 100 - 4 * i, Y + 312 + 4 * i)], [3, 3, 1.5]), '#4f535e', ala)
testa = mn(ell(X - 34, Y - 128, 86, 82), via([(X - 30, Y - 100), (X - 26, Y - 40)], [80, 74]))
for P, R, c in (([(X - 6, Y - 186), (X + 24, Y - 268), (X + 92, Y - 330)], [20, 17, 4], '#8f8a6a'), ([(X - 22, Y - 190), (X - 4, Y - 290), (X + 50, Y - 372)], [21, 18, 4], '#d9c25a'), ([(X - 42, Y - 188), (X - 36, Y - 290), (X - 2, Y - 388)], [20, 16, 4], '#f3dc62'), ([(X - 60, Y - 180), (X - 66, Y - 262), (X - 44, Y - 340)], [16, 13, 3], '#f8e67c')): su(via(P, R), c)
su(testa, '#aeb0ae'); su(mn(ell(X - 56, Y - 136, 72, 70), ell(X - 62, Y - 92, 58, 46)), '#f7de57', testa, soft=16)
su(ell(X - 12, Y - 98, 31, 30), '#f07f2c', soft=4); su(ell(X - 18, Y - 106, 14, 12), '#ff9e4c', soft=14)
becco = mn(via([(X - 116, Y - 142), (X - 140, Y - 116), (X - 132, Y - 82)], [19, 19, 5]), ell(X - 112, Y - 112, 15, 19)); su(becco, '#77727b'); su(via([(X - 118, Y - 148), (X - 138, Y - 124)], [5, 4]), '#a9a4ad', becco, soft=4)
su(ell(X - 64, Y - 152, 16.5, 17), '#15110f'); su(ell(X - 69, Y - 158, 5.6, 6), '#ffffff')
for x in (X - 30, X + 14): su(mn(via([(x, Y + 262), (x - 2, Y + 340)], [15, 9]), via([(x - 4, Y + 344), (x - 24, Y + 356), (x - 28, Y + 372)], [8, 8, 5]), via([(x, Y + 344), (x + 12, Y + 358), (x + 10, Y + 374)], [8, 8, 5])), '#a98e8c')
su(ell(X - 28, Y + 258, 34, 26, 20), '#b4b9c3', soft=4); su(ell(X + 16, Y + 262, 30, 24, 10), '#a2a7b2', soft=4)
# ---------------- un cuore fra i due
cx, cy = 566, 330; su(mn(ell(cx - 19, cy - 6, 25, 23, 40), ell(cx + 19, cy - 6, 25, 23, -40), via([(cx, cy + 2), (cx, cy + 34)], [24, 3])), '#e8485e')
im = im.reshape(N, K, N, K, 3).mean((1, 3)); a = (np.clip(im, 0, 1) * 255 + .5).astype('u1'); raw = b''.join(b'\0' + r.tobytes() for r in a)
ch = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d)); open(sys.argv[1], 'wb').write(b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', N, N, 8, 2, 0, 0, 0)) + ch(b'IDAT', zlib.compress(raw, 6)) + ch(b'IEND', b'')); print('stampa fatta')
