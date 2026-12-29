# I volumi dei palazzi del percorso Jazz: forme leggere vestite con le foto di parigi_jazz.py. Mansarde, abbaini, comignoli coi vasi di coccio,
# balconi di ferro battuto, torrette, cupole, bovindi col tetto a punta, facciate curve. Ogni palazzo ha una versione da vicino e una lieve per lontano.
# blender --background --python palazzi_jazz.py -- CARTELLA(posti.json) USCITA.js [USCITA.blend]
import bpy, sys, os, math, json, base64
import numpy as np
A = sys.argv[sys.argv.index('--') + 1:]; J = json.load(open(A[0] + '/posti.json')); LATO, PO = J['lato'], J['posti']; PO['liscio'] = [PO['fianco'][0] + .08, PO['fianco'][1] + 3.35, 2.45, 2.5] # il muro di lato dove non ci sono finestre
sin, cos, pi, TAU, ceil = math.sin, math.cos, math.pi, math.tau, math.ceil; LIEVE = False; FONDO = 11.0; M = {}
# x a destra guardando la facciata, y verso l'interno (negativo = verso la strada), z in alto

# ---------- mattoni del mestiere ----------
def norm(v): l = math.sqrt(sum(q * q for q in v)) or 1; return tuple(q / l for q in v)
def faccia(P, U, N=None, g='m'): # poligono convesso, in senso antiorario visto da fuori
    if N is None:
        n = [0, 0, 0]
        for (a, b, c), (d, e, f) in zip(P, P[1:] + P[:1]): n[0] += (b - e) * (c + f); n[1] += (c - f) * (a + d); n[2] += (a - d) * (b + e)
        N = [norm(n)] * len(P)
    m = M.setdefault(g, ([], [], [], [])); k = len(m[0]); m[0].extend(P); m[1].extend(N); m[2].extend(U); m[3].extend((k, k + i, k + i + 1) for i in range(1, len(P) - 1))
def uv(k, x, z, e=.03): X, Z, w, h = PO[k]; return ((X + min(max(x, e), w - e)) / LATO, (Z + min(max(z, e), h - e)) / LATO)
dist = lambda a, b: math.sqrt(sum((p - q) ** 2 for p, q in zip(a, b)))
def telo(k, a, b, c, d, uno=False, N=None): # a-b in basso, d-c in alto: la foto k si ripete a specchio, cosi' non si vedono le giunte
    w, h = max(dist(a, b), dist(d, c)), max(dist(a, d), dist(b, c)); rw, rh = PO[k][2:]; nu, nv = (1, 1) if uno else (max(1, ceil(w / rw - .08)), max(1, ceil(h / rh - .08))); fw, fh = min(rw, w / nu), min(rh, h / nv)
    q = lambda s, t: tuple((a[i] * (1 - s) + b[i] * s) * (1 - t) + (d[i] * (1 - s) + c[i] * s) * t for i in range(3))
    for i in range(nu):
        for j in range(nv): l, r = (fw, 0) if i & 1 else (0, fw); faccia([q(i / nu, j / nv), q((i + 1) / nu, j / nv), q((i + 1) / nu, (j + 1) / nv), q(i / nu, (j + 1) / nv)], [uv(k, l, 0), uv(k, r, 0), uv(k, r, fh), uv(k, l, fh)], N)
def scatola(x0, x1, y0, y1, z0, z1, k='pietra', f='fsda'): # f davanti, s sinistra, d destra, a sopra, t sotto, r dietro
    P = {'f': ((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)), 's': ((x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)), 'd': ((x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)), 'a': ((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)), 't': ((x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)), 'r': ((x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1))}
    for q in f: telo(k, *P[q], uno=True)
# il percorso della facciata: tratti dritti o curvi, ogni punto = (metri sulla foto, x, y, normale x, normale y)
def dritto(X0, X1, x0, x1, y0=0., y1=None): y1 = y0 if y1 is None else y1; l = math.hypot(x1 - x0, y1 - y0); n = ((y1 - y0) / l, -(x1 - x0) / l); return [(X0, x0, y0, *n), (X1, x1, y1, *n)]
def curva(X0, X1, cx, cy, R, a0, a1, n): n = max(3, n // 2) if LIEVE else n; return [(X0 + (X1 - X0) * i / n, cx + R * sin(a0 + (a1 - a0) * i / n), cy - R * cos(a0 + (a1 - a0) * i / n), sin(a0 + (a1 - a0) * i / n), -cos(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
def sposta(PC, sp): # lo stesso percorso piu' in fuori, con gli spigoli uniti
    O = [[(X, x + nx * sp, y + ny * sp, nx, ny) for X, x, y, nx, ny in t] for t in PC]
    for a, b, p, q in zip(PC, PC[1:], O, O[1:]):
        if math.hypot(a[-1][1] - b[0][1], a[-1][2] - b[0][2]) < .02:
            n = norm((a[-1][3] + b[0][3], a[-1][4] + b[0][4])); c = max(.45, n[0] * a[-1][3] + n[1] * a[-1][4]); x, y = a[-1][1] + n[0] * sp / c, a[-1][2] + n[1] * sp / c; p[-1] = (p[-1][0], x, y, *p[-1][3:]); q[0] = (q[0][0], x, y, *q[0][3:])
    return O
def taglia(PC, X0, X1):
    T = []
    for t in PC:
        r = []
        for a, b in zip(t, t[1:]):
            if b[0] <= X0 or a[0] >= X1: continue
            f, g = max(0, (X0 - a[0]) / (b[0] - a[0])), min(1, (X1 - a[0]) / (b[0] - a[0])); p, q = [tuple(u + (v - u) * s for u, v in zip(a, b)) for s in (f, g)]; r = r or [p]; r.append(q)
        if r: T.append(r)
    return T
def parete(k, PC, z0, z1, alto=None):
    for t in PC:
        for a, b in zip(t, t[1:]): p, q = (alto(a[0]), alto(b[0])) if alto else (z1, z1); na, nb = (a[3], a[4], 0), (b[3], b[4], 0); faccia([(a[1], a[2], z0), (b[1], b[2], z0), (b[1], b[2], q), (a[1], a[2], p)], [uv(k, a[0], z0), uv(k, b[0], z0), uv(k, b[0], q), uv(k, a[0], p)], [na, nb, nb, na])
def fascia(k, PC, z0, z1, sp, su='zinco', sotto=True, dentro=.02): # cornicione o marcapiano che sporge, con la sua foto davanti
    O = sposta(PC, sp); I = sposta(PC, -dentro); parete(k, O, z0, z1)
    for o, i in zip(O, I):
        for a, b, c, d in zip(o, o[1:], i, i[1:]):
            telo(su, (a[1], a[2], z1), (b[1], b[2], z1), (d[1], d[2], z1), (c[1], c[2], z1), uno=True)
            if sotto and not LIEVE: telo('pietra', (c[1], c[2], z0), (d[1], d[2], z0), (b[1], b[2], z0), (a[1], a[2], z0), uno=True)
    a, c, b, d = O[0][0], I[0][0], O[-1][-1], I[-1][-1]; telo('pietra', (c[1], c[2], z0), (a[1], a[2], z0), (a[1], a[2], z1), (c[1], c[2], z1), uno=True); telo('pietra', (b[1], b[2], z0), (d[1], d[2], z0), (d[1], d[2], z1), (b[1], b[2], z1), uno=True)
def ringhiera(P, z, dis=0, h=.95): # P = punti (x, y); due disegni nella foto, uno sopra l'altro
    if LIEVE: return
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        l = math.hypot(x1 - x0, y1 - y0); n = ceil(l / 4 - .02) or 1; pa = 1.0 if dis else .5; u = min(4, max(1, round(l / n / pa)) * pa) / 4
        for i in range(n): a, b = [(x0 + (x1 - x0) * q / n, y0 + (y1 - y0) * q / n) for q in (i, i + 1)]; faccia([(*a, z), (*b, z), (*b, z + h), (*a, z + h)], [(0, dis / 2 + .004), (u, dis / 2 + .004), (u, dis / 2 + .495), (0, dis / 2 + .495)], g='f')
def balcone(PC, X0, X1, z, sp=.72, dis=0, passo=1.5):
    T = taglia(PC, X0, X1); O = sposta(T, sp); s = .17
    for o, t in zip(O, T):
        for a, b, c, d in zip(o, o[1:], t, t[1:]): na, nb = (a[3], a[4], 0), (b[3], b[4], 0); telo('pietra', (a[1], a[2], z - s), (b[1], b[2], z - s), (b[1], b[2], z), (a[1], a[2], z), uno=True); telo('zinco', (a[1], a[2], z), (b[1], b[2], z), (d[1], d[2], z), (c[1], c[2], z), uno=True); None if LIEVE else telo('pietra', (c[1], c[2], z - s), (d[1], d[2], z - s), (b[1], b[2], z - s), (a[1], a[2], z - s), uno=True)
    a, c, b, d = O[0][0], T[0][0], O[-1][-1], T[-1][-1]; telo('pietra', (c[1], c[2], z - s), (a[1], a[2], z - s), (a[1], a[2], z), (c[1], c[2], z), uno=True); telo('pietra', (b[1], b[2], z - s), (d[1], d[2], z - s), (d[1], d[2], z), (b[1], b[2], z), uno=True)
    if LIEVE: return
    R = sposta(T, sp - .06); P = []
    for r in R: P += [(q[1], q[2]) for q in r if not P or math.hypot(q[1] - P[-1][0], q[2] - P[-1][1]) > .03]
    ringhiera([(c[1], c[2]), *P, (d[1], d[2])], z, dis)
    for t in T:
        if len(t) == 2 and t[0][4] < -.99: n = max(2, round((t[1][1] - t[0][1]) / passo)); [scatola(t[0][1] + (i + .5) * (t[1][1] - t[0][1]) / n - .1, t[0][1] + (i + .5) * (t[1][1] - t[0][1]) / n + .1, t[0][2] - sp * .72, t[0][2], z - .52, z - s, 'pietra', 'fsd') for i in range(n)]
def rilievo(k, X0, X1, z0, z1, sp, x=None, l=1., su='pietra', y=0): # un pezzo di facciata che sporge: vetrine, lesene, portali
    if LIEVE: return
    a, b = (X0 if x is None else x), (X0 if x is None else x) + (X1 - X0) * l; faccia([(a, y - sp, z0), (b, y - sp, z0), (b, y - sp, z1), (a, y - sp, z1)], [uv(k, X0, z0), uv(k, X1, z0), uv(k, X1, z1), uv(k, X0, z1)])
    for x_, q, v in ((a, X0 + .02, 0), (b, X1 - .1, 1)): P = [(x_, y, z0), (x_, y - sp, z0), (x_, y - sp, z1), (x_, y, z1)]; U = [uv(k, q, z0), uv(k, q + .08, z0), uv(k, q + .08, z1), uv(k, q, z1)]; faccia(P[::-1] if v else P, U[::-1] if v else U)
    telo(su, (a, y - sp, z1), (b, y - sp, z1), (b, y, z1), (a, y, z1), uno=True)
def tetto(x0, x1, prof): # prof = [(y, z, foto della falda che arriva qui)]
    for (y0, z0, _), (y1, z1, k) in zip(prof, prof[1:]): telo(k, (x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1))
def fianchi(x0, x1, prof, su=.3, y0=None, muro='fianco'): # i muri ai lati, un po' piu' alti del tetto come a Parigi
    zc = min(prof[0][1], prof[-1][1]); ya = prof[0][0] if y0 is None else y0; yb = prof[-1][0]; s = 0 if LIEVE else su
    for x, v in ((x0, -1), (x1, 1)):
        a, b = ((yb, ya) if v < 0 else (ya, yb)); telo(muro, (x, a, 0), (x, b, 0), (x, b, zc), (x, a, zc))
        for (p, z, _), (q, w, _) in zip(prof, prof[1:]):
            if p < ya and v > 0 and y0 is not None: p, z = ya, z
            if q - p < .01: continue
            Q = [(x, q, zc), (x, p, zc), (x, p, z + s), (x, q, w + s)]; U = [uv(muro, min(5.9, q - p), 0), uv(muro, 0, 0), uv(muro, 0, z + s - zc), uv(muro, min(5.9, q - p), w + s - zc)]
            if v > 0: Q = Q[::-1]; U = U[::-1]
            faccia(Q, U)
            if s: i = x - v * .34; l, r = min(x, i), max(x, i); telo('pietra', (l, p, z + s), (r, p, z + s), (r, q, w + s), (l, q, w + s), uno=True); T = [(i, q, w - .02), (i, p, z - .02), (i, p, z + s), (i, q, w + s)]; telo(muro, *(T if v > 0 else [T[1], T[0], T[3], T[2]]), uno=True)
    telo(muro, (x1, yb, 0), (x0, yb, 0), (x0, yb, prof[-1][1]), (x1, yb, prof[-1][1]), uno=LIEVE)
def murale(x, v, y=3.0, z=5.2, s=1.): # la pubblicita' dipinta sul muro di lato (v: -1 sinistra, 1 destra)
    x += v * .03; a, b = (y + 5 * s, y) if v < 0 else (y, y + 5 * s); faccia([(x, a, z), (x, b, z), (x, b, z + 6.5 * s), (x, a, z + 6.5 * s)], [uv('murale', 0, 0), uv('murale', 5, 0), uv('murale', 5, 6.5), uv('murale', 0, 6.5)])
def abbaino(k, x, y, z, s=1., d=1.7, su='zinco'):
    w, h = PO[k][2:]; r = .8 * s; b = {'ab_timpano': 1.88, 'ab_tondo': 1.55, 'ab_occhio': .95}[k]; n = 3 if LIEVE else 7
    F = [(0, 0), (1.6, 0), (1.6, b)] + ([(.8, 2.38)] if k == 'ab_timpano' else [(.8 + .78 * cos(pi * i / n), b + .8 * sin(pi * i / n)) for i in range(1, n)]) + [(0, b)]; P = [(x + (a - .8) * s, y, z + c * s) for a, c in F]; faccia(P, [uv(k, *q) for q in F])
    if not LIEVE: telo(su, (x - r, y + d, z), (x - r, y, z), (x - r, y, z + b * s), (x - r, y + d, z + b * s), uno=True); telo(su, (x + r, y, z), (x + r, y + d, z), (x + r, y + d, z + b * s), (x + r, y, z + b * s), uno=True)
    G = P[2:]; e = 0 if LIEVE else .1
    for p, q in zip(G, G[1:]):
        m = lambda c: norm((c[0] - x, 0, max(.05, c[2] - (z + b * s)))); telo(su, (p[0], y - e, p[2] + e * .3), (p[0], y + d, p[2] + e * .3), (q[0], y + d, q[2] + e * .3), (q[0], y - e, q[2] + e * .3), uno=True, N=None if k == 'ab_timpano' else [m(p), m(p), m(q), m(q)])
def comignolo(x, y, z0, z1, l=1.5, vasi=4, w=.5, k='camino'):
    if LIEVE: scatola(x - w / 2, x + w / 2, y - l / 2, y + l / 2, z0, z1, k, 'fsda'); scatola(x - .11, x + .11, y - l / 2 + .15, y + l / 2 - .15, z1, z1 + .5, 'coccio', 'fsd'); return
    scatola(x - w / 2, x + w / 2, y - l / 2, y + l / 2, z0, z1, k, 'fsdar'); scatola(x - w / 2 - .07, x + w / 2 + .07, y - l / 2 - .07, y + l / 2 + .07, z1 - .22, z1, 'pietra', 'fsdart')
    for i in range(vasi): c = y - l / 2 + (i + .5) * l / vasi; gira(x, c, [(.15, z1), (.115, z1 + .55)], 4 if LIEVE else 6, 'coccio', tappo='ferro')
def gira(cx, cy, R, n, k, a0=0., a1=TAU, spigoli=False, tappo=None, minimo=5): # una sagoma (r, z) che gira intorno all'asse: cupole, torrette, vasi
    if LIEVE: n = max(minimo, n // 2); R = R if len(R) < 5 else [R[0], *R[1:-1:2], R[-1]]
    m = len(R) - 1; D = [norm((b[1] - a[1], a[0] - b[0])) for a, b in zip(R, R[1:])]; V_ = [norm(tuple(p + q for p, q in zip(D[max(0, j - 1)], D[min(m - 1, j)]))) for j in range(m + 1)]
    for j in range(m):
        (r0, z0), (r1, z1) = R[j], R[j + 1]; e, f = (D[j], D[j]) if spigoli else (V_[j], V_[j + 1]); h = math.hypot(r1 - r0, z1 - z0)
        for i in range(n):
            a, b = [a0 + (a1 - a0) * q / n for q in (i, i + 1)]; P = [(cx + r * sin(t), cy - r * cos(t), z) for r, z, t in ((r0, z0, a), (r0, z0, b), (r1, z1, b), (r1, z1, a))]; N = [(q[0] * sin(t), -q[0] * cos(t), q[1]) for q, t in ((e, a), (e, b), (f, b), (f, a))]; rw, rh = PO[k][2:]; w0, w1 = min(rw, r0 * (b - a)), min(rw, r1 * (b - a)); c = max(w0, w1) / 2; U = [uv(k, c - w0 / 2, 0), uv(k, c + w0 / 2, 0), uv(k, c + w1 / 2, min(rh, h)), uv(k, c - w1 / 2, min(rh, h))]
            if r1 < 1e-4: P, N, U = P[:3], N[:3], U[:3]
            faccia(P, U, N)
    if tappo: r, z = R[-1]; faccia([(cx + r * sin(a0 + (a1 - a0) * i / n), cy - r * cos(a0 + (a1 - a0) * i / n), z) for i in range(n)], [uv(tappo, .4 + .3 * sin(TAU * i / n), .4 + .3 * cos(TAU * i / n)) for i in range(n)])
def palla(x, y, z, r, k='oro', n=10, m=5, rz=None):
    if LIEVE: scatola(x - r * .7, x + r * .7, y - r * .7, y + r * .7, z - r * .7, z + r * .7, k, 'fsd'); return
    rz = rz or r; gira(x, y, [(r * sin(pi * i / m) if 0 < i < m else (1e-3 if not i else 0), z - rz * cos(pi * i / m)) for i in range(m + 1)], n, k)
def ciuffo(x, y, z, k, tex='oro'): # la cresta della calopsita: cinque penne d'oro che si aprono, la firma sui tetti
    for a, l in ((-.62, .74), (-.28, .94), (.04, 1.05), (.36, .92), (.70, .70)):
        if LIEVE: e = (x + k * l * (sin(a) + .16 * a), y - k * .05, z + k * l * 1.12 * cos(a)); q = k * .13; P = [(x - q * cos(a), y, z), (x + q * cos(a), y, z), e]; U = [uv(tex, .2, .2), uv(tex, .6, .2), uv(tex, .4, .6)]; faccia(P, U); faccia(P[::-1], U[::-1]); continue
        n = 4; C = [(x + k * l * (sin(a) * t + .16 * a * t * t), y - k * .05 * t, z + k * l * (cos(a) * t + .12 * t * t)) for t in [i / n for i in range(n + 1)]]; W_ = [k * .115 * (.45 + 2.2 * t * (1 - t) + .2 * (1 - t)) * (1 if t < 1 else .02) for t in [i / n for i in range(n + 1)]]
        for p, q, u, v in zip(C, C[1:], W_, W_[1:]):
            r = (cos(a), 0, -sin(a)); S = [(r, 1), ((0, -1, 0), .6), (r, -1), ((0, -1, 0), -.6)]; G = lambda c, w: [tuple(c[i] + d[i] * w * s for i in range(3)) for d, s in S]; g, h = G(p, u), G(q, v); [telo(tex, g[i], g[(i + 3) % 4], h[(i + 3) % 4], h[i], uno=True) for i in range(4)]
def statua(x, y, z, k, v=1): # una calopsita d'oro
    if LIEVE: scatola(x - .16 * k, x + .16 * k, y - .14 * k, y + .14 * k, z, z + 1.1 * k, 'oro'); return
    palla(x, y, z + .5 * k, .27 * k, n=8, rz=.46 * k); palla(x + v * .07 * k, y - .05 * k, z + 1.06 * k, .19 * k, n=8, rz=.2 * k); ciuffo(x + v * .03 * k, y, z + 1.18 * k, .42 * k); telo('oro', (x + v * .2 * k - .05 * k, y - .12 * k, z + 1.0 * k), (x + v * .2 * k + .05 * k, y - .12 * k, z + 1.0 * k), (x + v * .2 * k + .03 * k, y - .2 * k, z + 1.1 * k), (x + v * .2 * k - .03 * k, y - .2 * k, z + 1.1 * k), uno=True); scatola(x - .3 * k, x + .3 * k, y - .3 * k, y + .3 * k, z - .25 * k, z + .08 * k, 'pietra')
def tenda(k, x0, x1, z, sp=1.15, giu=.6, y=-.18): # la tenda di una bottega, con la balza
    n = max(1, round((x1 - x0) / 3)); a, b, c = (y, z), (y - sp, z - giu), (y - sp, z - giu - .3)
    for i in range(n):
        p, q = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n
        for (u, v), (s, t), h0, h1 in ((b, a, .4, 1.57), (c, b, .03, .33)):
            P = [(p, u, v), (q, u, v), (q, s, t), (p, s, t)]; U = [uv(k, .03, h0), uv(k, 2.97, h0), uv(k, 2.97, h1), uv(k, .03, h1)]; faccia(P, U); None if LIEVE else faccia(P[::-1], U[::-1])
    if not LIEVE:
        for x in (x0, x1): P = [(x, a[0], a[1]), (x, b[0], b[1]), (x, a[0], b[1])]; U = [uv(k, .1, 1.5), uv(k, .5, .5), uv(k, .1, .5)]; faccia(P, U); faccia(P[::-1], U[::-1])
def tavolini(X, y=-1.9): # tre tavolini rotondi con le sedie: un po' di vita davanti ai caffe'
    if LIEVE: return
    for i, x in enumerate(X):
        yy = y - .25 * (i % 2); gira(x, yy, [(.03, .12), (.03, .86)], 4, 'ferro'); gira(x, yy, [(.42, .86), (.42, .92)], 10, 'pietra', tappo='pietra')
        for v in (-1, 1): c = x + v * .72; scatola(c - .2, c + .2, yy - .2, yy + .2, .48, .54, 'tenda_rossa', 'fsda'); scatola(c + v * .17, c + v * .21, yy - .2, yy + .2, .5, 1.05, 'tenda_rossa', 'fsdar') if v > 0 else scatola(c - .21, c - .17, yy - .2, yy + .2, .5, 1.05, 'tenda_rossa', 'fsdar'); [scatola(c + a - .02, c + a + .02, yy + b - .02, yy + b + .02, .12, .5, 'ferro', 'fsd') for a in (-.17, .17) for b in (-.17, .17)]
def mansarda(z, alta=3.0, dentro=1.15, colmo=1.0, y=.35, k='ardesia', tonda=0): # il tetto alla Mansart: falda ripida, poi zinco quasi piano
    q = [(y, z, k)]; n = 1 if not tonda else 2 if LIEVE else 4; q += [(y + dentro * ((i / n) ** (1 + tonda)), z + alta * (i / n), k) for i in range(1, n + 1)]; b = FONDO - y - .2; return q + [((y + dentro + b) / 2, z + alta + colmo, 'zinco'), (b - .9, z + alta, 'zinco'), (FONDO, z, k)]

def zoccolo(PC, sp=.27, giu=1.9): # nelle strade in salita la casa resta diritta: sotto si vede la pietra
    for o, i in zip(sposta(PC, sp), PC):
        for a, b, c, d in zip(o, o[1:], i, i[1:]): telo('liscio', (a[1], a[2], -giu), (b[1], b[2], -giu), (b[1], b[2], .03), (a[1], a[2], .03), uno=True); telo('pietra', (a[1], a[2], .03), (b[1], b[2], .03), (d[1], d[2], .03), (c[1], c[2], .03), uno=True)
    for x, v in ((PC[0][0][1], 0), (PC[-1][-1][1], 1)): telo('liscio', *(((x, FONDO, -giu), (x, -sp, -giu), (x, -sp, 0), (x, FONDO, 0)) if not v else ((x, -sp, -giu), (x, FONDO, -giu), (x, FONDO, 0), (x, -sp, 0))), uno=True)

# ---------- gli undici palazzi ----------
def haussmann():
    k, w = 'haussmann', 14; PC = [dritto(0, w, 0, w)]; X = [1.7, 4.35, 7, 9.65, 12.3]; parete(k, PC, 0, 13.3); zoccolo(PC); [rilievo(k, a, b, 0, 3.6, .22) for a, b in ((.6, 5.6), (8.4, 13.4))]; fascia(k, PC, 4.0, 4.28, .22); fascia(k, PC, 12.75, 13.3, .55); balcone(PC, .5, 13.5, 10.32); balcone(PC, 3.4, 10.6, 4.36, .8); tenda('tenda_rossa', .7, 5.5, 2.92); p = mansarda(13.3); tetto(0, w, p); fianchi(0, w, p); [abbaino('ab_timpano', x, .5, 13.5, .95) for x in X]; [murale(x, v) for x, v in ((0, -1), (w, 1))]
    for x, y, v in ((.2, 3.4, 5), (.2, 7.6, 4), (w - .2, 3.9, 4), (w - .2, 8, 3)): comignolo(x, y, 15.4, 18.7 + .15 * v, 1.9, v)
    return w
def cupola():
    k = 'cupola'; r = 2.6; cx, cy = 10 + r * sin(pi / 3), r * cos(pi / 3); a1 = -pi / 3 + 7 / r; PC = [dritto(0, 10, 0, 10), curva(10, 17, cx, cy, r, -pi / 3, a1, 14)]; w = cx + r; parete(k, PC, 0, 13.5); zoccolo(PC); [rilievo(k, a, b, 0, 3.6, .22) for a, b in ((.65, 5.95), (6.85, 9.25))]; fascia(k, PC, 4.0, 4.28, .25); fascia(k, PC, 12.95, 13.5, .55); balcone(PC, .4, 16.9, 10.38, .7, 1); balcone(PC, .9, 9.2, 4.36, .75, 1); p = mansarda(13.5, 3.2, 1.2); tetto(0, 10.6, p); tetto(10.6, w, [(3.6, 13.5, 'zinco'), (5.4, 15.6, 'ardesia'), (9, 15.6, 'zinco'), (FONDO, 13.5, 'ardesia')]); fianchi(0, w, p, y0=None); [abbaino('ab_tondo', x, .5, 13.7) for x in (1.9, 5, 8.1)]
    gira(cx, cy, [(2.72, 13.5), (2.72, 14.0), (2.6, 14.05), (2.68, 15.0), (2.5, 16.0), (2.08, 17.0), (1.42, 17.9), (.72, 18.5), (.55, 18.6)], 20, 'ardesia', minimo=9); gira(cx, cy, [(.5, 18.5), (.5, 19.5), (.74, 19.55), (.7, 19.7), (.38, 20.2), (.06, 20.6)], 10, 'rame'); palla(cx, cy, 20.75, .22); ciuffo(cx, cy, 20.9, 1.5)
    for a in (-.45, .32, 1.09): # occhi di bue sulla cupola
        if LIEVE: continue
        s, c = sin(a), cos(a); W_ = PO['ab_occhio']; n = 8; F = [(0, .1), (1.6, .1), (1.6, .95)] + [(.8 + .78 * cos(pi * i / n), .95 + .8 * sin(pi * i / n)) for i in range(1, n)] + [(0, .95)]; T = lambda u, d, z: (cx + d * s + u * c, cy - d * c + u * s, z); P = [T((u - .8) * .8, 2.95, 14.3 + z * .8) for u, z in F]; faccia(P, [uv('ab_occhio', *q) for q in F]); Q = [T((u - .8) * .8, 2.0, 14.3 + z * .8) for u, z in F]; [telo('zinco', P[i], Q[i], Q[(i + 1) % len(P)], P[(i + 1) % len(P)], uno=True) for i in range(1, len(P))]
    tavolini((1.6, 3.5, 5.4)); [comignolo(x, y, 15.6, 19.2, 1.9, v) for x, y, v in ((.2, 3.6, 4), (.2, 7.8, 5), (w - .2, 7.4, 3))]; return w
def frontone():
    k, w = 'frontone', 15; PC = [dritto(0, 5.72, 0, 5.72), dritto(5.72, 9.28, 5.72, 9.28, -.5), dritto(9.28, 15, 9.28, 15)]; parete(k, PC, 0, 14.6); zoccolo(PC); [telo('liscio', *(((5.72, 0, 0), (5.72, -.5, 0), (5.72, -.5, 14.6), (5.72, 0, 14.6)) if v else ((9.28, -.5, 0), (9.28, 0, 0), (9.28, 0, 14.6), (9.28, -.5, 14.6))), uno=True) for v in (1, 0)]
    for z0, z1, s in ((4.3, 4.6, .25), (10.85, 11.27, .35), (13.1, 13.5, .5)): fascia(k, PC, z0, z1, s)
    [rilievo(k, x - .3, x + .3, 4.6, 10.85, .16) for x in (.32, 3.17, 11.83, 14.68)]; balcone(PC, 5.8, 9.2, 4.66, .8, 1); [balcone(PC, x - 1, x + 1, 4.66, .6, 1) for x in (1.75, 13.25)]; n = 5 if LIEVE else 12; AR = [(7.5 - 2.35 * cos(pi * i / n), 14.55 + 1.25 * sin(pi * i / n)) for i in range(n + 1)]; faccia([(x, -.55, z) for x, z in AR[::-1]], [uv('pietra', 1.5 + (x - 7.5) * .55, z - 14.4) for x, z in AR[::-1]])
    for (a, b), (c, d) in zip(AR, AR[1:]): telo('pietra', (a, -.82, b + .14), (c, -.82, d + .14), (c, .4, d + .14), (a, .4, b + .14), uno=True); None if LIEVE else (telo('pietra', (a, -.82, b - .1), (c, -.82, d - .1), (c, -.82, d + .14), (a, -.82, b + .14), uno=True), telo('pietra', (a, -.55, b - .1), (c, -.55, d - .1), (c, -.82, d - .1), (a, -.82, b - .1), uno=True))
    statua(7.5, -.1, 16.1, 1.5); [statua(x, .1, 14.85, .8, v) for x, v in ((.5, 1), (14.5, -1))] if not LIEVE else None; p = mansarda(14.4, 2.4, 1.3, .7); tetto(0, w, p); fianchi(0, w, p); [abbaino('ab_timpano', x, .6, 14.6, .85) for x in (1.75, 4.2, 10.8, 13.25)]
    C, D = (7.5, 4.4), [(3.1, 14.6), (3.05, 16.2), (2.75, 17.6), (2.2, 18.7), (1.5, 19.4), (1.42, 19.5)]; s2 = math.sqrt(2) # il padiglione al centro: cupola quadrata, con la cresta di ferro
    for (a, b), (c, d) in zip(D, D[1:]): [telo('ardesia', *[(C[0] + q[0], C[1] + q[1], z) for q, z in (((-a * u[0] - a * v[0], -a * u[1] - a * v[1]), b), ((a * u[0] - a * v[0], a * u[1] - a * v[1]), b), ((c * u[0] - c * v[0], c * u[1] - c * v[1]), d), ((-c * u[0] - c * v[0], -c * u[1] - c * v[1]), d))]) for u, v in (((1, 0), (0, 1)), ((0, 1), (-1, 0)), ((-1, 0), (0, -1)), ((0, -1), (1, 0)))]
    telo('zinco', (6.08, 2.98, 19.5), (8.92, 2.98, 19.5), (8.92, 5.82, 19.5), (6.08, 5.82, 19.5), uno=True); ringhiera([(6.1, 3), (8.9, 3), (8.9, 5.8), (6.1, 5.8), (6.1, 3)], 19.5, 1, .8); [ciuffo(x, 3, 19.5, 1.0) for x in (6.1, 8.9)]; abbaino('ab_occhio', 7.5, 1.05, 16.2, 1.25, 1.2); [comignolo(x, y, 15.8, 19, 1.7, v) for x, y, v in ((.2, 4.4, 4), (.2, 8, 3), (w - .2, 4.6, 5))]; return w
def teatro(): # la facciata si incurva come un palco
    k = 'teatro'; R = 8.69; al = 10.9 / R / 2; ch = 2 * R * sin(al); w = 6.1 + ch; c = 3.05 + ch / 2; PC = [dritto(0, 3.05, 0, 3.05), curva(3.05, 13.95, c, R * cos(al), R, -al, al, 14), dritto(13.95, 17, 3.05 + ch, w)]; parete(k, PC, 0, 13.4); zoccolo(PC); fascia(k, PC, 4.4, 4.75, .3); fascia(k, PC, 10.2, 10.6, .3); fascia(k, PC, 11.85, 12.35, .55); O = sposta(PC, .12); I = sposta(PC, -.3)
    for o, i in zip(O, I): [(telo('pietra', (a[1], a[2], 13.4), (b[1], b[2], 13.4), (d[1], d[2], 13.4), (e[1], e[2], 13.4), uno=True)) for a, b, e, d in zip(o, o[1:], i, i[1:])]
    balcone(PC, 4.0, 13.0, 5.05, .85); T = taglia(PC, 4.7, 12.3); B = sposta(T, 1.9)[0]; Z = T[0]; n = len(B) - 1 # la pensilina illuminata segue la curva
    for i in range(n): a, b, e, d = B[i], B[i + 1], Z[i], Z[i + 1]; u, v = 6 * i / n, 6 * (i + 1) / n; faccia([(a[1], a[2], 3.55), (b[1], b[2], 3.55), (b[1], b[2], 4.4), (a[1], a[2], 4.4)], [uv('pensilina', u, 0), uv('pensilina', v, 0), uv('pensilina', v, 1), uv('pensilina', u, 1)], [(a[3], a[4], 0), (b[3], b[4], 0), (b[3], b[4], 0), (a[3], a[4], 0)]); telo('zinco', (a[1], a[2], 4.4), (b[1], b[2], 4.4), (d[1], d[2], 4.4), (e[1], e[2], 4.4), uno=True); telo('oro', (e[1], e[2], 3.55), (d[1], d[2], 3.55), (b[1], b[2], 3.55), (a[1], a[2], 3.55), uno=True)
    a, b, e, d = B[0], B[-1], Z[0], Z[-1]; telo('tenda_rossa', (e[1], e[2], 3.55), (a[1], a[2], 3.55), (a[1], a[2], 4.4), (e[1], e[2], 4.4), uno=True); telo('tenda_rossa', (b[1], b[2], 3.55), (d[1], d[2], 3.55), (d[1], d[2], 4.4), (b[1], b[2], 4.4), uno=True); p = [(.3, 12.9, 'zinco'), (5.5, 13.6, 'zinco'), (FONDO, 12.9, 'zinco')]; tetto(0, w, p); fianchi(0, w, p, .5)
    for a, b in zip(PC[1], PC[1][1:]): telo('zinco', (a[1], a[2] + .1, 12.9), (b[1], b[2] + .1, 12.9), (b[1], .32, 12.9), (a[1], .32, 12.9), uno=True)
    gira(c, 5.4, [(4.3, 12.9), (4.3, 14.7), (4.55, 14.75), (4.5, 15.0), (4.25, 15.1), (4.15, 16.2), (3.75, 17.4), (3.05, 18.5), (2.1, 19.35), (1.0, 19.85), (.8, 19.9)], 24, 'rame', minimo=11); gira(c, 5.4, [(.75, 19.8), (.75, 21.0), (1.0, 21.05), (.9, 21.25), (.5, 21.8), (.08, 22.2)], 10, 'pietra'); palla(c, 5.4, 22.4, .3); ciuffo(c, 5.4, 22.6, 2.2); [statua(x, .05, 13.65, 1.7, v) for x, v in ((1.5, 1), (w - 1.5, -1))]; return w
def bovindi():
    k = 'bovindi'; al = 1.055; R = 4 / 2 / al; ch = 2 * R * sin(al); cy = R * cos(al); w = 7 + 2 * ch; c1, c2 = 2.2 + ch / 2, 4.8 + ch * 1.5; PC = [dritto(0, 2.2, 0, 2.2), curva(2.2, 6.2, c1, cy, R, -al, al, 10), dritto(6.2, 8.8, 2.2 + ch, 4.8 + ch), curva(8.8, 12.8, c2, cy, R, -al, al, 10), dritto(12.8, 15, 4.8 + 2 * ch, w)]; l = w / 15; PT = [dritto(0, 15, 0, w)]; parete(k, PT, 0, 4.18); zoccolo(PT); parete(k, PC, 4.18, 14.1); [rilievo(k, a, b, 0, 3.5, .22, a * l, l) for a, b in ((.45, 4.75), (10.25, 14.55))]; fascia(k, PT, 3.9, 4.18, .24); fascia(k, PC, 13.45, 14.05, .45); fascia(k, PC, 10.2, 10.36, .1, sotto=False)
    for c, t in ((c1, PC[1]), (c2, PC[3])): # sotto e sopra ogni bovindo: mensola tonda e tetto a punta
        gira(c, cy, [(.35, 2.95), (.9, 3.35), (1.6, 3.85), (R + .06, 4.2)], 10, 'pietra', -al, al); gira(c, cy, [(R + .42, 14.05), (R + .2, 14.35), (1.45, 15.5), (.85, 17.0), (.36, 18.4), (.05, 19.3)], 16, 'ardesia', minimo=8); palla(c, cy, 19.4, .17); ciuffo(c, cy, 19.5, .8)
    tenda('tenda_blu', .7 * l, 4.5 * l, 2.75); p = mansarda(14.1, 2.7, 1.1); tetto(0, w, p); fianchi(0, w, p); [abbaino('ab_tondo', x, .5, 14.25, .95) for x in (1.05, w / 2, w - 1.05)]; balcone([dritto(6.2, 8.8, 2.2 + ch, 4.8 + ch)], 6.35, 8.65, 7.62, .6); [comignolo(x, y, 15.8, 19.4, 1.8, v) for x, y, v in ((.2, 5.2, 5), (w - .2, 4, 4), (w - .2, 7.8, 3))]; return w
def liberty(): # tutto a onde: bovindo centrale, cimasa ondulata, tetto di rame tondo
    k = 'liberty'; al = .935; R = 5.8 / 2 / al; ch = 2 * R * sin(al); cy = R * cos(al); w = 5.2 + ch; c = w / 2; l = w / 11; PC = [dritto(0, 2.6, 0, 2.6), curva(2.6, 8.4, c, cy, R, -al, al, 14), dritto(8.4, 11, 2.6 + ch, w)]; PT = [dritto(0, 11, 0, w)]; h = lambda X: 12.55 + 1.0 * math.exp(-((X - 5.5) / 2.3) ** 2); parete(k, PT, 0, 4.22); zoccolo(PT); fascia(k, PT, 4.0, 4.22, .2); PC2 = PC if LIEVE else [[*[tuple(u + (v - u) * i / 4 for u, v in zip(t[0], t[-1])) for i in range(5)]] if len(t) == 2 else t for t in PC]; parete(k, PC2, 4.22, 0, h); gira(c, cy, [(.5, 3.2), (1.6, 3.45), (2.5, 3.8), (R + .08, 4.24)], 12, 'pietra', -al, al)
    for t in sposta(PC2, .02):
        for a, b in zip(t, t[1:]): # la cimasa: un'onda di pietra che sporge
            q = [(a[1] + a[3] * d, a[2] + a[4] * d, h(a[0]) + z) for d, z in ((0, -.3), (.34, -.12), (.36, .12), (-.25, .24))]; s = [(b[1] + b[3] * d, b[2] + b[4] * d, h(b[0]) + z) for d, z in ((0, -.3), (.34, -.12), (.36, .12), (-.25, .24))]; [telo('pietra', q[i], s[i], s[i + 1], q[i + 1], uno=True) for i in range(3)]
    for z in (7.62, 4.72): balcone([PC[1]], 3.0, 8.0, z, .5, 1) if z > 7 else None
    [balcone([PC[i]], X0, X1, z, .6, 1) for i, X0, X1 in ((0, .5, 2.2), (2, 8.8, 10.5)) for z in (7.68,)]; n = 3 if LIEVE else 7; p = [(.2, 12.4, 'rame')] + [(.2 + 5.3 * (1 - cos(pi / 2 * i / n)), 12.4 + 3.4 * sin(pi / 2 * i / n), 'rame') for i in range(1, n + 1)] + [(9, 14.8, 'rame'), (FONDO, 12.4, 'rame')]; tetto(0, w, p); fianchi(0, w, p, .25); gira(c, 3.0, [(2.55, 13.2), (2.6, 14.4), (2.35, 15.6), (1.75, 16.6), (.95, 17.3), (.5, 17.55), (.3, 17.9), (.07, 18.6)], 18, 'rame', minimo=9); palla(c, 3.0, 18.7, .2); ciuffo(c, 3.0, 18.85, 1.3); [abbaino('ab_occhio', x, .55, 13.0, .95, 1.4, 'rame') for x in (1.35, w - 1.35)]; tavolini((2.9, 4.9, 7.2)); comignolo(.2, 6, 14.6, 17.6, 1.7, 4); return w
def graticcio(): # ogni piano sporge un po' sopra l'altro, il tetto si allarga come una campana
    k, w = 'graticcio', 8; parete(k, [dritto(0, w, 0, w)], 0, 3.4); zoccolo([dritto(0, w, 0, w)]); rilievo(k, .75, 5.25, 0, 3.2, .16); e = [(3.4, 6.3, -.35), (6.3, 9.6, -.7)]
    for z0, z1, y in e: parete(k, [dritto(0, w, 0, w, y)], z0, z1); telo('liscio', (0, 0, z0), (w, 0, z0), (w, y, z0), (0, y, z0), uno=True); [telo('graticcio' if 0 else 'fianco', *(((x, 0, z0), (x, y, z0), (x, y, z1), (x, 0, z1)) if not x else ((x, y, z0), (x, 0, z0), (x, 0, z1), (x, y, z1))), uno=True) for x in (0, w)]
    faccia([(0, -.7, 9.6), (w, -.7, 9.6), (4, -.7, 14.4)], [uv(k, 0, 9.6), uv(k, 8, 9.6), uv(k, 4, 14.4)]); G = [(4, 14.95), (2.0, 12.35), (.45, 10.5), (-.75, 9.35)]
    for v in (-1, 1):
        S = [(4 + v * (4 - x), z) for x, z in G]
        for (a, b), (c, d) in zip(S, S[1:]): Q = [(c, -1.25, d), (c, FONDO, d), (a, FONDO, b), (a, -1.25, b)]; telo('coccio', *(Q if v > 0 else [Q[1], Q[0], Q[3], Q[2]])); T = [(c, -1.25, d - .32), (a, -1.25, b - .32), (a, -1.25, b), (c, -1.25, d)]; U = [uv(k, .3, 3.42), uv(k, 3, 3.42), uv(k, 3, 3.56), uv(k, .3, 3.56)]; T = T if v < 0 else [T[1], T[0], T[3], T[2]]; faccia(T, U); None if LIEVE else telo('liscio', *([(c, FONDO, d - .05), (c, -1.25, d - .05), (a, -1.25, b - .05), (a, FONDO, b - .05)] if v > 0 else [(c, -1.25, d - .05), (c, FONDO, d - .05), (a, FONDO, b - .05), (a, -1.25, b - .05)]), uno=True)
    [telo('fianco', *(((x, FONDO, 0), (x, 0, 0), (x, 0, 9.9), (x, FONDO, 9.9)) if not x else ((x, 0, 0), (x, FONDO, 0), (x, FONDO, 9.9), (x, 0, 9.9)))) for x in (0, w)]; faccia([(w, FONDO, 0), (0, FONDO, 0), (0, FONDO, 9.8), (4, FONDO, 14.6), (w, FONDO, 9.8)], [uv('fianco', 6, 0), uv('fianco', 0, 0), uv('fianco', 0, 4), uv('fianco', 3, 6), uv('fianco', 6, 4)]); comignolo(5.6, 5.5, 11.6, 16.2, 1.3, 3, .7, 'mattone'); None if LIEVE else (ciuffo(4, -1.2, 14.9, .8), scatola(4.95, 5.05, -1.5, -.05, 3.25, 3.32, 'ferro', 'fsdat')); return w
def portici(): # tetto alto a padiglione, comignoli di mattoni
    k, w = 'portici', 12; PC = [dritto(0, w, 0, w)]; parete(k, PC, 0, 10.1); zoccolo(PC); fascia(k, PC, 3.8, 4.04, .2); fascia(k, PC, 9.6, 10.1, .45); [rilievo(k, x - .5, x + .5, 0, 2.2, .16) for x in (3, 6, 9)]; balcone(PC, 3.4, 8.6, 4.16, .75); b, t = [(-.15, -.2), (w + .15, -.2), (w + .15, FONDO), (-.15, FONDO)], [(2.4, 3.4), (w - 2.4, 3.4), (w - 2.4, 7.4), (2.4, 7.4)]; m = [(.75, .75), (w - .75, .75), (w - .75, 10), (.75, 10)]
    for i in range(4): j = (i + 1) % 4; telo('ardesia', (*b[i], 10.1), (*b[j], 10.1), (*m[j], 11.6), (*m[i], 11.6)); telo('ardesia', (*m[i], 11.6), (*m[j], 11.6), (*t[j], 15.9), (*t[i], 15.9))
    telo('zinco', *[(*q, 15.9) for q in t], uno=True); [telo('fianco', *(((x, FONDO, 0), (x, 0, 0), (x, 0, 10.1), (x, FONDO, 10.1)) if not x else ((x, 0, 0), (x, FONDO, 0), (x, FONDO, 10.1), (x, 0, 10.1)))) for x in (0, w)]; telo('fianco', (w, FONDO, 0), (0, FONDO, 0), (0, FONDO, 10.1), (w, FONDO, 10.1), uno=LIEVE); [abbaino('ab_timpano', x, .35, 10.3, 1.05, 1.9) for x in (3, 9)]; [murale(x, v, 2.8, 3.0) for x, v in ((0, -1), (w, 1))]; abbaino('ab_occhio', 6, .5, 10.5, 1.15, 1.8); [abbaino('ab_occhio', x, 2.2, 13.3, .7, 1.2) for x in (4.4, 7.6)]; [ciuffo(x, 3.4, 15.9, .8) for x in (2.5, w - 2.5)]; [comignolo(x, y, 11, 18, 1.5, 3, .9, 'mattone') for x, y in ((1.3, 6.4), (w - 1.3, 5))]; return w
def montmartre():
    k, w = 'montmartre', 7.2; PC = [dritto(0, w, 0, w)]; parete(k, PC, 0, 8.7); zoccolo(PC); rilievo(k, .65, 4.35, 0, 3.05, .16); fascia(k, PC, 8.4, 8.7, .28); tenda('tenda_blu', .8, 4.2, 2.42, 1.0, .5); p = [(-.45, 8.55, 'coccio'), (.9, 9.45, 'coccio'), (4.6, 12.4, 'coccio'), (9.6, 9.0, 'coccio')]; tetto(-.05, w + .05, p)
    for x, v in ((0, -1), (w, 1)): a, b = (9.6, 0) if v < 0 else (0, 9.6); telo('fianco', (x, a, 0), (x, b, 0), (x, b, 8.7), (x, a, 8.7)); P = [(x, 9.6, 8.7), (x, 0, 8.7), (x, .9, 9.4), (x, 4.6, 12.35), (x, 9.6, 8.95)]; U = [uv('fianco', 6, 0), uv('fianco', 0, 0), uv('fianco', .6, .7), uv('fianco', 3, 3.6), uv('fianco', 6, .3)]; faccia(P if v < 0 else P[::-1], U if v < 0 else U[::-1])
    telo('fianco', (w, 9.6, 0), (0, 9.6, 0), (0, 9.6, 8.95), (w, 9.6, 8.95), uno=LIEVE); abbaino('ab_tondo', 3.6, 1.0, 9.4, .95, 2.2, 'coccio'); comignolo(.6, 4.6, 11, 14.2, 1.4, 3, .6); comignolo(w - .5, 6, 10, 13.4, 1.0, 2, .6); return w
def palazzina():
    k, w = 'palazzina', 14; PC = [dritto(0, w, 0, w)]; parete(k, PC, 0, 8.2); zoccolo(PC); fascia(k, PC, 4.2, 4.42, .18); fascia(k, PC, 7.65, 8.17, .55); rilievo(k, 5.25, 8.75, 0, 4.2, .22); balcone(PC, 5.3, 8.7, 4.5, 1.0, 1); b, t = [(-.3, -.5), (w + .3, -.5), (w + .3, FONDO), (-.3, FONDO)], [(4.6, 5), (w - 4.6, 5), (w - 4.6, 6), (4.6, 6)]
    for i in range(4): j = (i + 1) % 4; telo('ardesia', (*b[i], 8.17), (*b[j], 8.17), (*t[j], 11.6), (*t[i], 11.6))
    telo('zinco', *[(*q, 11.6) for q in t], uno=True); [telo('fianco', *(((x, FONDO, 0), (x, 0, 0), (x, 0, 8.2), (x, FONDO, 8.2)) if not x else ((x, 0, 0), (x, FONDO, 0), (x, FONDO, 8.2), (x, 0, 8.2)))) for x in (0, w)]; telo('fianco', (w, FONDO, 0), (0, FONDO, 0), (0, FONDO, 8.2), (w, FONDO, 8.2), uno=LIEVE); [abbaino('ab_tondo', x, .3, 8.45, .95, 2.4) for x in (3.4, w - 3.4)]; abbaino('ab_timpano', 7, -.1, 8.3, 1.5, 3); [comignolo(x, 5.4, 9.6, 13.6, 1.6, 4) for x in (3.2, w - 3.2)]; None if LIEVE else [ciuffo(x, 5.5, 11.6, .8) for x in (4.7, w - 4.7)]; return w
def bistrot():
    k, w = 'bistrot', 9.5; PC = [dritto(0, w, 0, w)]; parete(k, PC, 0, 7.1); zoccolo(PC); rilievo(k, .35, 9.15, 0, 3.3, .24); fascia(k, PC, 6.6, 7.1, .42); tenda('tenda_verde', .5, 9.0, 2.46, 1.5, .5, -.25); p = mansarda(7.1, 2.5, 1.5, .7, tonda=.8); tetto(0, w, p); fianchi(0, w, p); [abbaino('ab_tondo', x, .5, 7.3, .95) for x in (2.2, 4.75, 7.3)]; comignolo(.2, 4.2, 8.8, 12.2, 1.7, 4); comignolo(w - .2, 6.5, 8.8, 11.8, 1.5, 3); tavolini((1.5, 3.4, 6.2, 8.1), -2.1); return w
def colonna(): # la colonna dei manifesti, col tetto a squame e il ciuffo
    gira(0, 0, [(.8, 0), (.8, .35), (.66, .4)], 12, 'tenda_verde'); n = 12
    for i in range(n):
        a, b = TAU * i / n, TAU * (i + 1) / n; f = i % 4; P = [(.62 * sin(t), -.62 * cos(t), z) for t, z in ((a, .4), (b, .4), (b, 3.0), (a, 3.0))]; N = [(sin(t), -cos(t), 0) for t in (a, b, b, a)]
        if f < 3: u0, u1 = .68 + 1.04 * f / 3, .68 + 1.04 * (f + 1) / 3; faccia(P, [uv('teatro', u0, 1.02), uv('teatro', u1, 1.02), uv('teatro', u1, 3.28), uv('teatro', u0, 3.28)], N)
        else: faccia(P, [uv('tenda_verde', .7, .4), uv('tenda_verde', 1.1, .4), uv('tenda_verde', 1.1, 1.5), uv('tenda_verde', .7, 1.5)], N)
    gira(0, 0, [(.66, 2.95), (.9, 3.05), (.9, 3.3), (.72, 3.5), (.55, 3.95), (.2, 4.35), (.05, 4.5)], 12, 'rame'); palla(0, 0, 4.55, .09); ciuffo(0, 0, 4.6, .55); return 1.8

# ---------- esce per il gioco ----------
PASSO = 400; D = {}; TOT = [0, 0]
def scrivi(g, w): # coordinate del gioco: la facciata guarda +x, l'alto e' y, la destra di chi guarda e' -z
    P, N, U, I = g; P = np.array(P); N = np.array(N); P = np.stack([-P[:, 1], P[:, 2], -(P[:, 0] - w / 2)], 1); N = np.stack([-N[:, 1], N[:, 2], -N[:, 0]], 1); U = np.array(U); I = np.array(I)
    ch, uno, inv = np.unique(np.concatenate([np.round(P * PASSO), np.round(N * 127), np.round(U * 65535)], 1), axis=0, return_index=True, return_inverse=True); inv = np.asarray(inv).reshape(-1); I = inv[I]; I = I[(I[:, 0] != I[:, 1]) & (I[:, 1] != I[:, 2]) & (I[:, 0] != I[:, 2])]; assert len(ch) < 65536 and abs(ch[:, :3]).max() < 32767
    b = ch[:, :3].astype('<i2').tobytes() + ch[:, 6:8].astype('<u2').tobytes() + I.astype('<u2').tobytes() + ch[:, 3:6].astype('i1').tobytes(); return [len(ch), int(I.size), base64.b64encode(b).decode()], P[:, 1].max()
SCENA = []
for f in (haussmann, cupola, frontone, teatro, bovindi, liberty, graticcio, portici, montmartre, palazzina, bistrot, colonna):
    q = {}
    for LIEVE in (False, True):
        M = {}; w = f() if f is not colonna else (f(), 0)[1]
        if not LIEVE: SCENA.append((f.__name__, {k: tuple(list(x) for x in v) for k, v in M.items()}, w))
        a, h = scrivi(M['m'], w); q['l' if LIEVE else 'm'] = a
        if not LIEVE: q['f'] = scrivi(M['f'], w)[0] if 'f' in M else None; q['h'] = round(float(h), 2)
    q['w'] = round(w or 1.8, 3); D[f.__name__] = q; TOT[0] += q['m'][1] // 3; TOT[1] += q['l'][1] // 3; print('RISULTATO %-11s largo %5.2f alto %5.2f  vicino %5d  ferri %4d  lontano %4d' % (f.__name__, q['w'], q['h'], q['m'][1] // 3, q['f'][1] // 3 if q['f'] else 0, q['l'][1] // 3))
open(A[1], 'w', encoding='utf-8', newline='\n').write('// generato in Blender (art/blender/palazzi_jazz.py): non modificare a mano\nexport default ' + json.dumps({'passo': PASSO, 'case': D}) + ';\n'); print('RISULTATO', TOT, os.path.getsize(A[1]) // 1024, 'KB')
if len(A) > 2: # la stessa strada anche come scena di Blender, con le foto addosso
    bpy.ops.wm.read_factory_settings(use_empty=True); X = 0
    def pelle(n, img, alfa): m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; b = next(q for q in t.nodes if q.type == 'BSDF_PRINCIPLED'); i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(os.path.abspath(img)); i.image.pack(); t.links.new(i.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .8; alfa and t.links.new(i.outputs[1], b.inputs['Alpha']); return m
    MM = {'m': pelle('facciate', A[0] + '/giorno.webp', 0), 'f': pelle('ringhiere', A[0] + '/ringhiere.webp', 1)}
    for n, g, w in SCENA:
        for k, (P, N, U, I) in g.items(): me = bpy.data.meshes.new(n + '_' + k); me.from_pydata([(x + X, y, z) for x, y, z in P], [], I); l = me.uv_layers.new(); [setattr(l.data[lo.index], 'uv', U[lo.vertex_index]) for lo in me.loops]; me.materials.append(MM[k]); bpy.context.scene.collection.objects.link(bpy.data.objects.new(n + '_' + k, me))
        X += w + (3 if n == 'bistrot' else .1)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(A[2]), compress=True); print('RISULTATO scena salvata')
