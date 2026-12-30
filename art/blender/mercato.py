"""Visita Roma: il mercato degli ingredienti della pasta. Tre bancarelle (pomodori e basilico; pecorino, uova e guanciale; limoni, carciofi e fiori), il furgoncino
a tre ruote con la faccia da calopsita che perde i pomodori, l'ortolano con la coppola, la fioraia con il cappello di paglia, il pomodoro costoluto.
blender --background --python mercato.py -- cartella   (vuole origini.py, scena_jazz.py, terrazza_jazz.py, ballo_jazz.py e pasta.py nella cartella; poi modelli.py)"""
import sys, os
W = sys.argv[sys.argv.index('--') + 1]; Q_ = open(W + '/pasta.py', encoding='utf-8').read(); exec(Q_[:Q_.index("# ================= IL RIGATONE")])
H = lambda h: np.array(lin(h)); g_ = random.Random(31); U = g_.uniform; smalto = tinto('smalto', 'ceramica', .12, 1); dopo = lambda k: list(CO.objects)[k:]
class Muc: # tanti pezzi piccoli in una maglia sola
    def __init__(s): s.P, s.F, s.C, s.n = [], [], [], 0
    def add(s, P, F, C): P = np.asarray(P, float).reshape(-1, 3); s.F += [tuple(int(i) + s.n for i in f) for f in F]; s.P.append(P); s.C.append(np.broadcast_to(np.asarray(C, float).reshape(-1, 3), P.shape)); s.n += len(P)
    def fine(s, m, liscio=True):
        o = maglia(np.concatenate(s.P), s.F, np.concatenate(s.C), m, False)
        if not liscio: o.data.shade_flat()
        return o
rotm = lambda r: np.array(Matrix.Rotation(r[2], 3, 'Z') @ Matrix.Rotation(r[1], 3, 'Y') @ Matrix.Rotation(r[0], 3, 'X'))
CUBO = np.array([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], float) / 2; FC = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
class Posto: # un angolo dove mettere le cose: origine e inclinazione
    def __init__(s, c, r=(0, 0, 0)): s.c, s.M = np.array(c, float), rotm(r)
    def __call__(s, P): return np.asarray(P, float) @ s.M.T + s.c
TERRA = Posto((0, 0, 0))
def asse(L, c, d, r=(0, 0, 0), col='#a9783f', var=.14, q=TERRA): P = CUBO * np.array(d) @ rotm(r).T + np.array(c); L.add(q(P), FC, H(col) * (1 + U(-var, var)) * (.94 + .12 * np.array([g_.random() for _ in range(8)]))[:, None])
def sfera(seg, nu): # una pallina leggera con i suoi due poli
    P = [(0, 0, -1)] + [(cos(a) * cos(b), sin(a) * cos(b), sin(b)) for b in [-pi / 2 + pi * i / nu for i in range(1, nu)] for a in [2 * pi * j / seg for j in range(seg)]] + [(0, 0, 1)]; F = [(0, 1 + (j + 1) % seg, 1 + j) for j in range(seg)]
    for i in range(nu - 2): F += [(1 + i * seg + j, 1 + i * seg + (j + 1) % seg, 1 + (i + 1) * seg + (j + 1) % seg, 1 + (i + 1) * seg + j) for j in range(seg)]
    k = 1 + (nu - 2) * seg; return np.array(P), F + [(k + j, k + (j + 1) % seg, len(P) - 1) for j in range(seg)]
SF = {(s, n): sfera(s, n) for s, n in ((6, 4), (7, 4), (8, 5), (8, 6), (10, 6), (5, 3), (9, 6), (13, 9))}
def frutto(L, c, r, sotto, sopra, gira=None, q=TERRA, s=(7, 4), forma=None):
    P, F = SF[s]; t = P[:, 2] * .5 + .5; Q = P * np.array(r if hasattr(r, '__len__') else (r,) * 3); Q = forma(Q, P) if forma else Q; L.add(q(Q @ rotm(gira if gira is not None else (U(-.5, .5), U(-.5, .5), U(0, 6))).T + np.array(c)), F, mesc(np.broadcast_to(H(sotto), P.shape), H(sopra), t) * U(.88, 1.08))
def foglia(L, c, verso, l, w, col, q=TERRA, piega_=.25): # una foglia sola: due triangoli piegati lungo il nervo
    d = V(verso).normalized(); s = d.cross(V((0, 0, 1))); s = s.normalized() if s.length > .05 else V((1, 0, 0)); n = s.cross(d); c = V(c); P = [c, c + d * l * .45 + s * w + n * l * piega_ * .5, c + d * l + n * l * -.1, c + d * l * .45 - s * w + n * l * piega_ * .5]; k = H(col) * U(.75, 1.15); L.add(q([tuple(p) for p in P]), [(0, 1, 2), (0, 2, 3)], np.stack([k * .7, k, k * 1.12, k]))
def cassetta(LG, c, lx, ly, h, tilt, col='#c39a5e', rz=0): # fondo, sponde di due assicelle, quattro spigoli. Torna il posto per metterci dentro le cose
    q = Posto(c, (tilt, 0, rz)); asse(LG, (0, 0, .02), (lx, ly, .04), col='#7c5a30', q=q)
    for z in (.30, .78):
        for s in (-1, 1): asse(LG, (0, s * ly / 2, z * h), (lx, .035, h * .38), col=col, q=q); asse(LG, (s * lx / 2, 0, z * h), (.035, ly, h * .38), col=col, q=q)
    for sx in (-1, 1):
        for sy in (-1, 1): asse(LG, (sx * (lx / 2 - .05), sy * (ly / 2 - .05), h * .52), (.07, .07, h * 1.06), col='#8d6838', q=q)
    return q
def riempi(q, lx, ly, h, r, f, colmo=.12, fitto=1.0): # una cassetta piena, a mucchio
    nx, ny = max(2, int(lx / (r * 2.02) * fitto)), max(2, int(ly / (r * 2.02) * fitto))
    for i in range(nx):
        for j in range(ny): x, y = ((i + .5 + .5 * (j % 2) * .6) / (nx + .3) - .5) * lx * .93, ((j + .5) / ny - .5) * ly * .93; f((x + U(-.2, .2) * r, y + U(-.2, .2) * r, h * .72 + colmo * (1 - (2 * x / lx) ** 2) * (1 - (2 * y / ly) ** 2) + U(-.25, .25) * r))
    for _ in range(int(nx * ny * .34)): x, y = U(-.32, .32) * lx, U(-.30, .30) * ly; f((x, y, h * .72 + colmo + r * 1.15 + U(-.1, .1) * r))
def telo_(ST, x0, x1, A, B, c1, c2, n=14, m=6, giu=.26, val=.44): # la tenda a strisce: A = (y, z) dietro, B = (y, z) davanti; ogni striscia e' cucita per conto suo
    LX = x1 - x0; zz = lambda x, t: A[1] + (B[1] - A[1]) * t - giu * sin(pi * t) * (.60 - .40 * cos(4 * pi * (x - x0) / LX)); yy = lambda t: A[0] + (B[0] - A[0]) * t; sporco = lambda P: (.90 + .10 * rum(P, 1.3, 4))[:, None]
    for i in range(n):
        a, b = x0 + LX * i / n, x0 + LX * (i + 1) / n; col = H(c1 if i % 2 else c2); xs = (a, (a + b) / 2, b); P = np.array([(x, yy(j / m), zz(x, j / m)) for j in range(m + 1) for x in xs]); ST.add(P, [(j * 3 + k, j * 3 + k + 1, j * 3 + k + 4, j * 3 + k + 3) for j in range(m) for k in (0, 1)], col * sporco(P))
        z, c, r = zz(a, 1), (a + b) / 2, (b - a) / 2; arco = [(c + r * cos(t), z - val * .50 - val * .5 * sin(t)) for t in np.linspace(0, pi, 7)]; onda = lambda x, w: B[1] * 0 + B[0] - .02 - .07 * w * sin(x * 5.3); P = np.array([(a, B[0], z), (b, B[0], zz(b, 1))] + [(x, onda(x, 1), w) for x, w in arco] + [(c, onda(c, .6), z - val * .45)]); ST.add(P, [(9, 0, 1), (9, 1, 2)] + [(9, k, k + 1) for k in range(2, 8)] + [(9, 8, 0)], col * sporco(P) * .96)
    for x, s in ((x0, -1), (x1, 1)): # le balze dei fianchi
        for j in range(6): t0, t1 = j / 6, (j + 1) / 6; p, w = (yy(t0), zz(x, t0)), (yy(t1), zz(x, t1)); c = ((p[0] + w[0]) / 2, (p[1] + w[1]) / 2); arco = [(c[0] + (w[0] - p[0]) / 2 * cos(t), c[1] - val * .42 - val * .5 * sin(t)) for t in np.linspace(0, pi, 6)]; P = np.array([(x, *p), (x, *w)] + [(x + s * .05, a, b) for a, b in arco] + [(x + s * .03, c[0], c[1] - val * .4)]); ST.add(P, [(8, 0, 1), (8, 1, 2)] + [(8, k, k + 1) for k in range(2, 7)] + [(8, 7, 0)], H(c1 if j % 2 else c2) * sporco(P) * .92)
def bancarella(c1, c2, gonna, palo='#2f6b46'): # pali, traverse, cavalletti, piano su due livelli, telo e gonna: quello che hanno tutte
    LG, ST = Muc(), Muc()
    for s in (-1, 1):
        asse(LG, (s * 3.16, -1.95, 1.90), (.13, .13, 3.80), col=palo, var=.05); asse(LG, (s * 3.16, 2.25, 2.36), (.13, .13, 4.72), col=palo, var=.05); asse(LG, (s * 3.16, .15, 4.27), (.09, 4.30, .09), (.222, 0, 0), palo, .05); asse(LG, (s * 3.16, -1.62, 3.42), (.07, .07, .92), (.80, 0, 0), palo, .05)
    asse(LG, (0, -1.95, 3.80), (6.50, .10, .11), col=palo, var=.05); asse(LG, (0, 2.25, 4.74), (6.50, .10, .11), col=palo, var=.05); asse(LG, (0, .15, 4.27), (.08, 4.30, .08), (.222, 0, 0), palo, .05)
    for x in (-2.7, 0, 2.7):
        for y, z in ((-1.15, 1.02), (.85, 1.50)): asse(LG, (x - .20, y, z / 2), (.09, .09, z * 1.02), (0, .16, 0), '#8d6a3c'); asse(LG, (x + .20, y, z / 2), (.09, .09, z * 1.02), (0, -.16, 0), '#8d6a3c')
    for i in range(3): asse(LG, (0, -1.30 + i * .36, 1.02 + i * .075), (6.2, .34, .055), (.20, 0, 0), '#b98a4d')
    for i in range(3): asse(LG, (0, -.05 + i * .36, 1.48 + i * .075), (6.2, .34, .055), (.20, 0, 0), '#b98a4d')
    x, z = np.meshgrid(np.linspace(-3.12, 3.12, 61), np.linspace(1.03, .14, 4), indexing='ij'); f = (1.03 - z) / .89; P = np.stack([x, -1.50 - (.05 + .045 * f) * np.sin(x * 7.2 + 1.2 * np.sin(x * 1.7)) - .10 * f, z + .02 * np.sin(x * 3)], -1); ST.add(P, rete(P), (H(gonna) * (1.05 - .25 * f + .16 * np.sin(x * 7.2 + 1.2 * np.sin(x * 1.7) + 2.6))[..., None]).reshape(-1, 3))
    telo_(ST, -3.42, 3.42, (2.45, 4.92), (-2.12, 3.94), c1, c2); return LG, ST
def treccia(CI, ST, x, y, z, l=.95): # una treccia d'aglio
    for i in range(11): t = i / 10; a = i * 2.4; frutto(CI, (x + .085 * cos(a) * (1.1 - .3 * t), y + .07 * sin(a), z - .14 - t * l), (.095, .095, .10), '#efe6d2', '#fbf6ea', (pi + U(-.6, .6), U(-.6, .6), 0), s=(5, 3), forma=lambda Q, P: Q * (1 - .35 * np.clip(P[:, 2:3], 0, 1)) + np.array([0, 0, 1]) * np.clip(P[:, 2:3] - .7, 0, 1) * .10)
    asse(ST, (x, y, z), (.05, .05, .34), col='#cdbb8a')
def peperoncini(LU, x, y, z, l=.75):
    for i in range(16): a, t = i * 2.4, i / 15; d = V((cos(a) * .55, sin(a) * .55, -1)).normalized(); b = V((x, y, z - .08 - t * l)); q = [b, b + d * .10, b + d * .21, b + d * .30]; r = [.030, .040, .030, .004]; o = d.orthogonal().normalized(); w = d.cross(o); P = [tuple(q[k] + (o * cos(h) + w * sin(h)) * r[k]) for k in range(4) for h in (0, 2.09, 4.19)]; LU.add(P, [(k * 3 + j, k * 3 + (j + 1) % 3, k * 3 + 3 + (j + 1) % 3, k * 3 + 3 + j) for k in range(3) for j in range(3)], H('#d3180c' if i % 4 else '#e8641a') * U(.8, 1.1))
def vaso(CI, ST, c, r=.20, piante=36, col='#3f8a2c', q=TERRA): # un vaso di coccio col basilico
    R_ = [(.0, .02), (.72, .0), (.92, .86), (1.06, .88), (1.06, 1.08), (.90, 1.08), (.86, .96), (0, .94)]; n = 9; a = np.arange(n) / n * 2 * pi; rr = np.array([x[0] for x in R_]) * r; zz = np.array([x[1] for x in R_]) * r * 1.55; P = np.stack([c[0] + rr[:, None] * np.cos(a), c[1] + rr[:, None] * np.sin(a), np.broadcast_to(c[2] + zz[:, None], (len(rr), n))], -1); C = np.broadcast_to(H('#b9603a'), P.shape).copy(); C[-2:] = H('#3a2616'); CI.add(q(P), rete(P, False, True), C.reshape(-1, 3))
    for i in range(piante): b, h = i * 2.39996, 1 - (i + .5) / piante * .95; e = math.sqrt(max(0, 1 - h * h)); p = (c[0] + cos(b) * e * r * 1.05, c[1] + sin(b) * e * r * 1.05, c[2] + r * 1.75 + h * r * 1.25); foglia(ST, p, (cos(b) * (e + .2), sin(b) * (e + .2), .35 + .5 * h), r * .95, r * .34, col, q)
def secchio(ME, c, r, h): # un secchio zincato
    n = 14; a = np.arange(n) / n * 2 * pi; R_ = [(r * .74, 0), (r * .98, h * .97), (r * 1.04, h), (r * .94, h * .98), (r * .90, h * .80), (0, h * .78)]; P = np.stack([c[0] + np.array([x[0] for x in R_])[:, None] * np.cos(a), c[1] + np.array([x[0] for x in R_])[:, None] * np.sin(a), np.broadcast_to(c[2] + np.array([x[1] for x in R_])[:, None], (len(R_), n))], -1); C = np.broadcast_to(H('#aeb7bd'), P.shape).copy(); C[-2:] = H('#23301e'); ME.add(P, rete(P, False, True), C.reshape(-1, 3))
def girasole(ST, CI, c, verso, r): # disco bruno, due giri di petali
    d = V(verso).normalized(); o = d.orthogonal().normalized(); w = d.cross(o); c = V(c); n = 13
    for g in (0, 1):
        for i in range(n): a = (i + g * .5) / n * TAU; e = o * cos(a) + w * sin(a); f = o * -sin(a) + w * cos(a); b = c + e * r * .40 + d * .012 * g; l = r * (1.0 - .12 * g); P = [b, b + e * l * .30 + f * r * .13 + d * r * .06, b + e * l * .62 - d * r * .05, b + e * l * .30 - f * r * .13 + d * r * .06]; k = H('#ffc21a' if g else '#f7a40c') * U(.85, 1.1); ST.add([tuple(p) for p in P], [(0, 1, 2), (0, 2, 3)], np.stack([k * .7, k, k * 1.1, k]))
    M = np.array(Matrix((o, w, d)).transposed()); P, F = SF[(7, 4)]; CI.add(P * np.array([r * .46, r * .46, r * .16]) @ M.T + np.array(c + d * r * .03), F, np.where((np.hypot(P[:, 0], P[:, 1]) < .55)[:, None], H('#2c1608'), H('#6b3a12')))
def mazzo(ST, CI, c, r, h, che): # i fiori in un secchio: steli, foglie, corolle
    n = {'girasole': 7}.get(che, 17)
    for i in range(n):
        b, k = i * 2.39996, math.sqrt((i + .5) / n); d = V((cos(b) * k * .75, sin(b) * k * .75 - .25, 1)).normalized(); l = h * U(.85, 1.1) * (1 - .12 * k); p = V(c) + V((cos(b) * r * .5 * k, sin(b) * r * .5 * k, 0)) + d * l; s0 = V(c) + V((cos(b) * r * .4 * k, sin(b) * r * .4 * k, 0)); o = d.orthogonal().normalized() * .014; ST.add([tuple(s0 - o), tuple(s0 + o), tuple(p + o), tuple(p - o)], [(0, 1, 2, 3)], H('#4c7a2a'))
        if che == 'girasole': girasole(ST, CI, p, (d.x, d.y - .55, d.z * .55), .23)
        else:
            col = {'rosa': ('#e8527a', '#ff9ab4'), 'bianco': ('#e9e2cc', '#fffdf4'), 'lilla': ('#8a5ac8', '#c79af0'), 'rosso': ('#c0121c', '#ff4a3a')}[che]; frutto(CI, p, (.085, .085, .075), *col, s=(5, 3), forma=lambda Q, P: Q * (1 + .22 * np.cos(np.arctan2(P[:, 1:2], P[:, :1]) * 3)))
        if i % 2: foglia(ST, tuple(s0.lerp(p, .55)), (cos(b), sin(b), .4), .22, .06, '#4f8a30')
# ================= LA PRIMA: pomodori, peperoni, zucchine, basilico, aglio e peperoncino =================
nuova('banco_a'); LG, ST = bancarella('#c4261c', '#f3e9d4', '#2f5e3a'); LU, CI, ME = Muc(), Muc(), Muc(); ROSSO = ('#a80c08', '#e8261a')
cost = lambda Q, P: Q * (1 + .10 * np.cos(np.arctan2(P[:, 1:2], P[:, :1]) * 4) * np.sqrt(np.clip(1 - P[:, 2:3] ** 2, 0, 1)))
def pomo(L, c, r, q, foglie=True):
    gi = (U(-.45, .45), U(-.45, .45), U(0, 6)); frutto(L, c, (r, r, r * .82), *ROSSO, gi, q, (7, 4), cost)
    if foglie: M = rotm(gi); p = np.array(c) + M @ np.array([0, 0, r * .74]); [foglia(ST, p, M @ np.array([cos(a), sin(a), .15]), r * .62, r * .15, '#3f7a26', q, .2) for a in (0, 1.6, 3.1, 4.7)]
for k, x in enumerate((-2.32, -.78, .78, 2.32)):
    q = cassetta(LG, (x, -.98, 1.16), 1.42, 1.02, .26, .36)
    if k in (0, 2): riempi(q, 1.36, .96, .26, .165, lambda c: pomo(LU, c, .165, q, g_.random() < .6), .14, .92)
    if k == 1: riempi(q, 1.36, .96, .26, .15, lambda c: frutto(LU, c, (.145, .145, .185), *g_.choice((('#d98a00', '#ffc81e'), ('#b81208', '#ee3018'), ('#dc7a00', '#ff9c1a'))), None, q, (7, 4), lambda Q, P: Q * (1 + .12 * np.cos(np.arctan2(P[:, 1:2], P[:, :1]) * 3)) * (1 + .15 * P[:, 2:3])), .12, .95)
    if k == 3:
        for i in range(20): c = (U(-.42, .42), -.38 + (i % 10) * .085, .20 + .08 * (i // 10)); frutto(LU, c, (.068, .068, .34), '#2f6a1e', '#5f9a34', (pi / 2 + U(-.06, .06), U(-.06, .06), pi / 2 + U(-.14, .14)), q, (7, 4)); (frutto(CI, (c[0] + .33, c[1], c[2]), (.06, .06, .12), '#f0a010', '#ffd84a', (0, pi / 2, 0), q, (5, 3)) if i % 3 == 0 else None)
for i, x in enumerate((-2.75, -2.05, -1.35, 1.35, 2.05, 2.75)): vaso(CI, ST, (x, .30, 1.60), .25, 36)
q = cassetta(LG, (0, .28, 1.64), 1.7, .92, .26, .34); riempi(q, 1.64, .86, .26, .19, lambda c: pomo(LU, c, .19, q), .16, .92)
for x in (-2.72, -1.75, 1.95): treccia(CI, ST, x, -1.95, 3.72)
for x in (-2.25, 1.45, 2.55): peperoncini(LU, x, -1.95, 3.70)
[(secchio(ME, (s * 2.75, -2.02, 0), .30, .56), mazzo(ST, CI, (s * 2.75, -2.02, .45), .30, .62, f)) for s, f in ((-1, 'girasole'), (1, 'rosso'))]
LG.fine(legnoc, False); ST.fine(stoffa); LU.fine(sugo); CI.fine(cibo); ME.fine(metallo)
k = len(CO.objects); BI = Muc(); n = 16; a = np.arange(n) / n * 2 * pi; R_ = [(0, -.62), (.20, -.60), (.31, -.53), (.33, -.50), (.30, -.51), (.18, -.57), (0, -.59)]; P = np.stack([np.array([x[0] for x in R_])[:, None] * np.cos(a), np.array([x[0] for x in R_])[:, None] * np.sin(a), np.broadcast_to(np.array([x[1] for x in R_])[:, None], (len(R_), n))], -1); BI.add(P, rete(P, False, True), H('#d9a441')) # la bilancia: piatto d'ottone, tre catene, il quadrante
[asse(BI, (.155 * cos(t), .155 * sin(t), -.30), (.012, .012, .50), (0, 0, 0), '#b98a34') for t in (0, 2.09, 4.19)]; [asse(BI, (0, 0, -.02), (.30, .06, .30), (0, 0, 0), '#e8dcc0'), asse(BI, (0, -.035, .02), (.02, .02, .22), (0, .5, 0), '#a01810')]
for t in range(4): pomo(BI, (.11 * cos(t * 1.57), .11 * sin(t * 1.57), -.46), .11, TERRA, False)
BI.fine(metallo); L = dopo(k); [o.data.transform(Matrix.Translation((.72, -1.95, 3.60)) @ Matrix.Scale(1.35, 4)) for o in L]; pezzo('bilancia', (.72, -1.95, 3.72), L); ombre(1.4, .85, (.5, .4, .3))
# ================= LA SECONDA: pecorino, uova, guanciale, ricotta, farina, olio =================
nuova('banco_b'); LG, ST = bancarella('#2f7a4a', '#f4ecd8', '#7a2f22', '#6b4a2a'); LU, CI, ME = Muc(), Muc(), Muc()
def forma_(c, r, h, a0, a1, crosta='#2b241e', dentro='#f3e2b0', q=TERRA): # una forma di pecorino, intera o tagliata: la crosta nera e la pasta chiara
    n = max(4, int((a1 - a0) / TAU * 22)); A = np.linspace(a0, a1, n + 1); b = .05; pr = [(r - b, 0), (r, b), (r, h - b), (r - b, h)]; P = np.array([(c[0] + x * cos(t), c[1] + x * sin(t), c[2] + z) for x, z in pr for t in A]); F = [(k * (n + 1) + i, k * (n + 1) + i + 1, (k + 1) * (n + 1) + i + 1, (k + 1) * (n + 1) + i) for k in range(3) for i in range(n)]; ST.add(q(P), F, H(crosta) * U(.9, 1.15))
    P = np.array([(c[0], c[1], c[2] + h)] + [(c[0] + (r - b) * cos(t), c[1] + (r - b) * sin(t), c[2] + h) for t in A]); ST.add(q(P), [(0, i + 1, i + 2) for i in range(n)], H(crosta) * 1.18)
    if a1 - a0 < TAU - .01:
        for t in (a0, a1): P = np.array([(c[0], c[1], c[2]), (c[0] + (r - .03) * cos(t), c[1] + (r - .03) * sin(t), c[2] + .02), (c[0] + (r - .03) * cos(t), c[1] + (r - .03) * sin(t), c[2] + h - .02), (c[0], c[1], c[2] + h)]); CI.add(q(P), [(0, 1, 2, 3)], np.stack([H(dentro), H(dentro) * .86, H(dentro) * .86, H(dentro)]))
def cesto(c, r, h, col='#a8763a'): # un cestino di vimini
    for i in range(5): z = c[2] + h * i / 4; R1 = r * (.82 + .18 * i / 4); n = 16; a = np.arange(n) / n * 2 * pi; P = np.stack([np.stack([c[0] + (R1 + .045 * cos(b)) * np.cos(a), c[1] + (R1 + .045 * cos(b)) * np.sin(a), z + .05 * sin(b) + .02 * np.cos(a * 8 + i * pi)], -1) for b in (0, 1.57, 3.14, 4.71)]); CI.add(P, rete(P, True, True), H(col) * U(.8, 1.1))
for x, lv in ((-2.55, 3), (-1.65, 2)): [forma_((x + U(-.03, .03), -.90, 1.14 + i * .32), .43, .31, 0, TAU) for i in range(lv)]
forma_((-.72, -.95, 1.12), .46, .33, -pi * .15, pi * 1.15); forma_((-.72, -.90, 1.45), .44, .31, pi * .05, pi * 1.0); forma_((-.05, -1.02, 1.12), .42, .30, -pi * .72, -pi * .28)
for x in (.62, 1.45):
    cesto((x, -.98, 1.12), .36, .24)
    for i in range(17): b, k = i * 2.39996, math.sqrt((i + .3) / 17) * .30; frutto(CI, (x + cos(b) * k, -.98 + sin(b) * k, 1.38 + .13 * (1 - k / .3)), (.088, .088, .115), *(('#d9a878', '#f0c9a0') if (i + int(x)) % 2 else ('#e8dfd0', '#fffaf0')), (U(-1, 1), U(-1, 1), 0), s=(7, 4))
for i in range(5): x = 2.10 + (i % 3) * .36; y = -1.18 + (i // 3) * .36; frutto(CI, (x, y, 1.26 + (i // 3) * .08), (.165, .165, .15), '#e9e4d6', '#fffef8', (0, 0, 0), s=(10, 6), forma=lambda Q, P: Q * (1 + .035 * np.cos(np.arctan2(P[:, 1:2], P[:, :1]) * 5)))
for i, x in enumerate((-2.7, -2.25, -1.8, -1.35, -.9)): # bottiglie d'olio
    pr = [(.0, 0), (.10, 0), (.115, .03), (.115, .36), (.09, .46), (.04, .55), (.04, .70), (.05, .71), (.05, .76), (0, .77)]; n = 9; a = np.arange(n) / n * 2 * pi; P = np.stack([x + np.array([v[0] for v in pr])[:, None] * np.cos(a), .15 + np.array([v[0] for v in pr])[:, None] * np.sin(a), np.broadcast_to(1.60 + np.array([v[1] for v in pr])[:, None], (len(pr), n))], -1); C = np.broadcast_to(H('#6f7a12'), P.shape).copy(); C[:2] = H('#2f3a08'); C[-3:] = H('#a9743a'); LU.add(P, rete(P, False, True), C.reshape(-1, 3))
forma_((.2, .30, 1.60), .50, .36, 0, TAU); forma_((.2, .30, 1.96), .48, .34, 0, TAU); forma_((1.35, .32, 1.60), .52, .38, pi * .2, pi * 1.55); forma_((2.45, .30, 1.60), .46, .34, 0, TAU)
def guanciale(x, y, z, k): # un triangolo di guancia appeso per la punta: pepe tutto attorno, sul taglio davanti il grasso chiaro e due vene rosa
    PE, GR, CA = '#33201a', '#f6e4d0', '#cf5f4e'; R_ = [(0, .13, PE), (.03, .235, PE), (.075, .275, GR), (.20, .285, GR), (.215, .283, CA), (.31, .268, CA), (.325, .265, GR), (.46, .235, GR), (.475, .23, CA), (.545, .21, CA), (.56, .205, GR), (.74, .145, GR), (.80, .125, PE), (.95, .06, PE), (1.0, .015, PE)]; n = 10; a = np.arange(n) / n * 2 * pi; se = lambda v, e: np.sign(v) * np.abs(v) ** e; g = U(-.3, .3); s = U(-1, 1) * .05
    P = np.array([[(w * k * c_ + s * k * (h - .4) + .012 * k * sin(h * 21 + g * 9), .085 * k * (.55 + .45 * w / .285) * s_, (h - 1) * .86 * k) for c_, s_ in zip(se(np.cos(a), .72), se(np.sin(a), .62))] for h, w, c in R_]); C = np.array([[H(c) * U(.93, 1.05) if sin(v) < -.2 else H(PE) * U(.75, 1.7) for v in a] for h, w, c in R_]); ST.add(P.reshape(-1, 3) @ rotm((0, 0, g)).T + np.array([x, y, z - .20 * k]), rete(P, False, True), C.reshape(-1, 3)); asse(ST, (x, y, z - .10 * k), (.03, .03, .26 * k), col='#d8c89a')
for i, x in enumerate((-2.62, -1.95, -1.28, 1.35, 2.02, 2.68)): guanciale(x, -1.95, 3.72, 1.0 + .16 * (i % 2))
for x in (-.35, .45): treccia(CI, ST, x, -1.95, 3.72, .80)
def sacco(c, r, h, dentro='#fbf6ea'): # un sacco di iuta col bordo arrotolato
    n = 26; a = np.arange(n) / n * 2 * pi; g0 = U(0, 6); pr = [(.90, 0), (1.06, .05), (1.15, .20), (1.13, .42), (1.02, .64), (.95, .77), (1.05, .775), (1.15, .84), (1.14, .95), (1.03, 1.0), (.93, .97), (.89, .86)]; qd = lambda b: 1 / (np.abs(np.cos(b)) ** 3.2 + np.abs(np.sin(b)) ** 3.2) ** (1 / 3.2)
    P = np.stack([np.stack([c[0] + r * x * (1 + (qd(a + g0) - 1) * .55 * (1 - z * .6)) * (1 + (.018 + .05 * z * (z < .8)) * np.sin(a * 8 + g0 * 3 + z * 2)) * np.cos(a), c[1] + r * x * (1 + (qd(a + g0) - 1) * .55 * (1 - z * .6)) * (1 + (.018 + .05 * z * (z < .8)) * np.sin(a * 8 + g0 * 3 + z * 2)) * np.sin(a), c[2] + h * (z + .015 * np.sin(a * 3 + g0) * (z > .7))], -1) for x, z in pr]); C = np.broadcast_to(H('#efe6d0'), P.shape).copy() * (.90 + .10 * np.sin(a * 8 + g0 * 3 + 2.4))[None, :, None] * (.95 + .10 * rum(P, 9, 3))[..., None]; C[:6, 18:20] = H('#b5473a'); C[:6, 21:22] = H('#b5473a'); C[7:10] = H('#f7f0de'); ST.add(P, rete(P, False, True), C.reshape(-1, 3)); frutto(CI, (c[0], c[1], c[2] + h * .90), (r * .90, r * .90, r * .34), '#efe6d2', dentro, (0, 0, 0), s=(10, 6))
sacco((-2.55, -2.05, 0), .42, .80); sacco((-1.62, -2.10, 0), .36, .66); sacco((2.55, -2.05, 0), .42, .78, '#f0d890')
LG.fine(legnoc, False); ST.fine(stoffa); LU.fine(sugo); CI.fine(cibo); ombre(1.4, .85, (.5, .4, .3))
# ================= LA TERZA: limoni, carciofi, melanzane, arance e tanti fiori =================
nuova('banco_c'); LG, ST = bancarella('#d99a1e', '#f6eedb', '#4a6a86', '#3a6a86'); LU, CI, ME = Muc(), Muc(), Muc()
for k, x in enumerate((-2.32, -.78, .78, 2.32)):
    q = cassetta(LG, (x, -.98, 1.16), 1.42, 1.02, .26, .36)
    if k == 0: riempi(q, 1.36, .96, .26, .135, lambda c: (frutto(CI, c, (.125, .125, .170), '#e8b400', '#ffe24a', None, q, (7, 4)), foglia(ST, c, (U(-1, 1), U(-1, 1), .9), .24, .06, '#3f7a26', q) if g_.random() < .35 else None), .13, .92)
    if k == 1:
        def carcio(c):
            gi = (U(-.5, .5), U(-.5, .5), U(0, 6)); M = rotm(gi); frutto(CI, c, (.15, .15, .17), '#4f6a34', '#8a5a86', gi, q, (7, 4))
            for g in range(3): [foglia(ST, np.array(c) + M @ np.array([cos(a) * .11, sin(a) * .11, -.12 + g * .10]), M @ np.array([cos(a) * .42, sin(a) * .42, 1]), .20, .075, ('#5f7f3c', '#6f7a4a', '#8a5f7c')[g], q, -.35) for a in [(i + g * .5) / 6 * TAU for i in range(6)]]
        riempi(q, 1.36, .96, .26, .20, carcio, .10, .98)
    if k == 2: riempi(q, 1.36, .96, .26, .16, lambda c: frutto(CI, c, .155, '#e06a00', '#ff9a24', None, q, (7, 4)), .14, .95)
    if k == 3:
        for i in range(17): c = np.array((-.50 + (i % 5) * .25, -.25 + (i // 5) * .17, .22 + .09 * (i // 9))); frutto(LU, c, (.105, .105, .24), '#1d0a26', '#4a1f5e', (pi / 2 - .15 + U(-.1, .1), 0, U(-.12, .12)), q, (7, 4), lambda Q, P: Q * (1 - .22 * P[:, 2:3])); frutto(CI, c + np.array([0, .24, .02]), (.06, .06, .06), '#3f6a26', '#5f8f34', (0, 0, 0), q, (5, 3))
for x, f in ((-2.75, 'girasole'), (-1.65, 'rosa'), (-.55, 'bianco'), (.55, 'lilla'), (1.65, 'rosso'), (2.75, 'girasole')): secchio(ME, (x, .30, 1.58), .27, .46); mazzo(ST, CI, (x, .30, 1.96), .27, .52, f)
for x, f in ((-2.80, 'rosso'), (2.10, 'lilla'), (2.80, 'girasole')): secchio(ME, (x, -2.05, 0), .30, .54); mazzo(ST, CI, (x, -2.05, .44), .30, .58, f)
for x in (-2.4, 2.4): peperoncini(LU, x, -1.95, 3.70)
for x in (-1.4, 1.4): vaso(CI, ST, (x, -1.95, 2.92), .20, 34, '#4f8a30'); [asse(ST, (x + s * .13, -1.95, 3.42), (.015, .015, .72), (0, -s * .10, 0), '#8a7a52') for s in (-1, 1)]
LG.fine(legnoc, False); ST.fine(stoffa); LU.fine(sugo); CI.fine(cibo); ME.fine(metallo); ombre(1.4, .85, (.5, .4, .3))
# ================= IL POMODORO costoluto, con la stella verde: grande come un barile sulla strada =================
nuova('pomodoro'); u, v = np.meshgrid(np.linspace(0, pi, 17), np.arange(40) / 40 * 2 * pi, indexing='ij'); co = np.abs(np.cos(v * 4 + .25 * np.sin(v * 2))) ** .7; r = 1 - .13 * (1 - co) * np.sin(u) ** .8 - .20 * np.exp(-(u / .34) ** 2) - .10 * np.exp(-((pi - u) / .30) ** 2)
P = np.stack([r * np.sin(u) * np.cos(v), r * np.sin(u) * np.sin(v), r * np.cos(u) * .80], -1); C = mesc(np.broadcast_to(H('#d5140b'), P.shape), H('#f2421c'), S01(.2, .9, .5 + .5 * rum(P, 1.8, 3)) * .6); C = mesc(C, H('#ff9a3a'), S01(.62, .97, np.cos(u)) * .55); C = C * (.72 + .28 * co)[..., None]; maglia(P.reshape(-1, 3), rete(P, False, True), C.reshape(-1, 3), sugo)
fili([([(.06 * cos(a), .06 * sin(a), .66), (.24 * cos(a), .24 * sin(a), .78), (.48 * cos(a + .1), .48 * sin(a + .1), .70), (.66 * cos(a + .22), .66 * sin(a + .22), .60 + .10 * (i % 2))], np.array([.05, .085, .06, .012])) for i in range(6) for a in [i / 6 * TAU + .2]] + [([(0, 0, .62), (.03, 0, .86), (.12, .04, 1.06)], np.array([.075, .055, .075]))], lambda q, t, p: mesc(H('#3c7424')[None], H('#7aa843'), np.array([t]))[0], cibo, 6, 1.4, .5)
# ================= IL FURGONCINO A TRE RUOTE: davanti e' una calopsita, dietro e' pieno di pomodori. Guarda verso -Y =================
nuova('treruote'); MENTA, PANNA, ROSSA = '#5fae96', '#f3e6c8', '#c4301e'
S = np.array([(-2.42, .30, 1.02, 1.30), (-2.37, .56, .80, 1.52), (-2.22, .78, .68, 1.74), (-1.98, .93, .62, 1.98), (-1.70, 1.02, .58, 2.34), (-1.42, 1.08, .56, 2.74), (-1.10, 1.11, .56, 2.93), (-.80, 1.12, .56, 2.96), (-.58, 1.10, .58, 2.92), (-.50, 1.04, .64, 2.84)])
def pelle(y, a, e=2.9, su=0): # un punto della cabina: quota lungo Y e angolo attorno
    w, z0, z1 = (np.interp(y, S[:, 0], S[:, i]) for i in (1, 2, 3)); se = lambda t: np.sign(t) * np.abs(t) ** (2 / e); return np.stack([(w + su) * se(np.cos(a)), np.broadcast_to(y, np.shape(a)) + 0., (z0 + z1) / 2 + ((z1 - z0) / 2 + su) * se(np.sin(a))], -1)
def taglio(y): cin = 1.42 + .09 * S01(-2.2, -.6, y); z0_, z1_ = np.interp(y, S[:, 0], S[:, 2]), np.interp(y, S[:, 0], S[:, 3]); q_ = np.clip((cin - (z0_ + z1_) / 2) / ((z1_ - z0_) / 2), -.9995, .9995); return np.arcsin(np.sign(q_) * np.abs(q_) ** 1.45) # dove passa il filetto, sezione per sezione
yy_ = np.concatenate([np.linspace(-2.42, -2.36, 9)[:-1], np.linspace(-2.36, -2.0, 11)[:-1], np.linspace(-2.0, -.50, 15)]); ab = taglio(yy_)
for su_, col, n in ((True, MENTA, 27), (False, PANNA, 23)):
    f_ = np.linspace(0, 1, n)[None]; a0, a1 = (ab, pi - ab) if su_ else (pi - ab, 2 * pi + ab); A_ = a0[:, None] + (a1 - a0)[:, None] * f_; Y_ = np.broadcast_to(yy_[:, None], A_.shape); P = pelle(Y_, A_); C = np.broadcast_to(H(col), P.shape); C = mesc(C, H('#6b5336'), S01(.92, .60, P[..., 2] + .10 * rum(P, 4)) * .55); C = C * (.95 + .07 * rum(P, 2.1, 5))[..., None]; maglia(P.reshape(-1, 3), rete(P)[:, ::-1], C.reshape(-1, 3), smalto, False)
yf = np.linspace(-2.404, -.50, 900); L_ = pelle(yf, taglio(yf), su=.004); L_ = L_[L_[:, 2] > 1.405]; L_ = np.concatenate([L_[::-1], L_ * [-1, 1, 1]]); d_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(L_, axis=0), axis=1))]); fili([([tuple(np.array([np.interp(u, d_, L_[:, k]) for k in range(3)])) for u in np.linspace(0, d_[-1], 64)], .024)], lambda q, t, p: H(ROSSA), smalto, 6)
for y0, s_ in ((-2.42, 1), (-.50, -1)): a = np.arange(44) / 44 * 2 * pi; Q = pelle(np.full(44, y0), a); c = Q.mean(0); maglia(np.concatenate([[c], Q]), [(0, i + 1, (i + 1) % 44 + 1) if s_ > 0 else (0, (i + 1) % 44 + 1, i + 1) for i in range(44)], H(PANNA) * np.array([.70, .62, .54]) if y0 < -1 else H(MENTA) * .9, smalto, False)
def finestra(ya, yb, a0, a1, n=9, m=9): # un vetro scuro che segue la lamiera, con la sua guarnizione
    y, a = np.meshgrid(np.linspace(ya, yb, n), np.linspace(a0, a1, m), indexing='ij'); P = pelle(y, a, su=.016); t = S01(P[..., 2].min(), P[..., 2].max(), P[..., 2]); C = mesc(np.broadcast_to(H('#1b2a33'), P.shape), H('#7fa6b4'), t ** 2 * .7 + .18 * (np.abs(np.sin((y - a) * 3.1)) > .93)); maglia(P.reshape(-1, 3), rete(P), C.reshape(-1, 3), smalto); r = [*P[0], *P[1:, -1], *P[-1, ::-1][1:], *P[::-1, 0][1:-1]]; r = r + [r[0]]; fili([(r, .024)], lambda q, t, p: H('#14161a'), smalto, 5)
finestra(-2.02, -1.40, math.radians(48), math.radians(132), 8, 11); [finestra(-1.34, -.70, *x, 7, 7) for x in ((math.radians(16), math.radians(52)), (math.radians(128), math.radians(164)))]
for s in (-1, 1): # le guance arancioni, i fari tondi, gli specchietti
    c = pelle(np.array(-2.20), np.array(pi / 2 - s * 1.32)); LU = Muc(); frutto(LU, c + np.array([s * .05, .0, -.02]), (.09, .20, .20), '#e07818', '#ffa23a', (0, 0, -s * .75), s=(10, 6)); LU.fine(smalto); c = np.array([s * .47, -2.40, 1.56]); L_ = tornio([(0, -.16), (.19, -.16), (.225, -.02), (.215, .03), (.185, .035), (.17, .07), (.125, .105), (.095, .118), (.088, .120), (.05, .132), (0, .136)], smalto, lambda r, z, b: H('#16181c') if r < .09 and z > 0 else H('#fffaf0') if r < .18 and z > .03 else H('#d3d8dd'), n=22); palla((c[0] - .035, c[1] - .135, c[2] + .045), (.026, .014, .030), bianco, 8); L_.data.transform(Matrix.Translation(c) @ Matrix.Rotation(math.radians(90 - s * 0), 4, 'X') @ Matrix.Rotation(s * -.18, 4, 'Y'))
    fili([([(s * 1.06, -1.42, 2.05), (s * 1.34, -1.52, 2.18), (s * 1.42, -1.50, 2.36)], .022)], lambda q, t, p: H('#b9bec4'), smalto, 6); L_ = tornio([(0, -.03), (.15, -.03), (.165, 0), (.15, .02), (0, .02)], smalto, lambda r, z, b: H('#c9d6dc') if z > .01 else H('#8f959b'), n=16); L_.data.transform(Matrix.Translation((s * 1.42, -1.50, 2.48)) @ Matrix.Rotation(math.radians(-90), 4, 'X'))
tubo(curva([(0, -2.38, 1.34), (0, -2.56, 1.28), (0, -2.60, 1.14), (0, -2.52, 1.02)], 5), [.15, .16, .155, .15, .14, .13, .12, .10, .085, .07, .055, .045, .035, .025, .015, .008], mat('becco_f', tuple(H('#cdb89a')), .35, 0, .6), 14) # il becco al posto della mascherina
fili([(curva([(0, -1.20 + i * .16, 2.92), (0, -1.12 + i * .22, 3.22 - i * .03), (0, -.92 + i * .27, 3.52 - i * .09)], 5), np.array([.05, .062, .07, .075, .076, .072, .064, .052, .038, .022, .006])) for i in range(4)], lambda q, t, p: mesc(H('#ffcf2e')[None], H('#ff9a1e'), np.array([t ** 2 * .7]))[0], smalto, 7, .45, 1.3) # il ciuffo sul tetto
LG, SM = Muc(), Muc(); asse(LG, (0, .98, .90), (2.36, 2.86, .10), col='#8d6a3c'); asse(SM, (0, 1.0, .74), (.30, 3.2, .16), col='#3a3f44', var=.03)
for s in (-1, 1):
    for z in (1.10, 1.38, 1.66): asse(LG, (s * 1.22, .98, z), (.055, 2.86, .22), col='#b98a4d')
    for y in (-.36, .53, 1.42, 2.32): asse(SM, (s * 1.265, y, 1.34), (.06, .10, .96), col=MENTA, var=.03)
    P = np.array([[(s * (1.06 + .44 * j), 1.34 + .70 * cos(a), .52 + .70 * sin(a)) for j in (0, 1)] for a in np.linspace(math.radians(8), math.radians(172), 13)]); foglio(P, .035, np.broadcast_to(H(PANNA), P.shape), smalto) # il parafango
for z in (1.10, 1.38, 1.66): asse(LG, (0, -.42, z), (2.40, .055, .22), col='#b98a4d')
LG.fine(legnoc, False); SM.fine(smalto, False)
k = len(CO.objects); LG, SM = Muc(), Muc(); [asse(LG, (0, 2.42, z), (2.40, .06, .24), col='#c39a5e') for z in (1.10, 1.38, 1.66)]; [asse(SM, (x, 2.46, 1.38), (.10, .05, .88), col=MENTA, var=.03) for x in (-1.12, 1.12)]; LG.fine(legnoc, False); SM.fine(smalto, False); pezzo('sponda', (0, 2.42, .98), dopo(k))
for s in (-1, 1): L_ = tornio([(0, -.05), (.12, -.05), (.135, 0), (.12, .03), (.07, .06), (0, .07)], smalto, lambda r, z, b: H('#e02414') if r < .125 and z > .0 else H('#c9ced4'), n=16); L_.data.transform(Matrix.Translation((s * .92, 2.46, .74)) @ Matrix.Rotation(math.radians(-90), 4, 'X'))
fili([([(-.55, 1.2, .56), (-.62, 2.2, .54), (-.62, 2.66, .58)], .055)], lambda q, t, p: H('#8a8f95') * (1 - .7 * S01(.8, 1, t)), metallo, 8)
def gomma_(n, x, y, r, l): # la ruota: gomma, fascia bianca, cerchio rosso, coppa cromata
    pr = [(0, -.36), (.50, -.36), (.56, -.50), (.80, -.52), (.94, -.42), (1.0, -.22), (1.0, .22), (.94, .42), (.80, .52), (.56, .50), (.50, .36), (.30, .40), (.22, .52), (0, .56)]; co_ = lambda q, z, b: H('#e9e0cc') if .54 < q / r < .81 and abs(z) > l * .49 else H('#17181b') * (1 + .4 * (abs(z) < l * .3) * (sin(b * 22) > 0)) if q / r > .8 else H('#c4301e') if q / r > .32 else H('#d2d7dc')
    L = [tornio([(a * r, b * l) for a, b in pr], smalto, co_, n=22)]; [o.data.transform(Matrix.Translation((x, y, r)) @ Matrix.Rotation(math.radians(90 if x >= 0 else -90), 4, 'Y')) for o in L]; pezzo(n, (x, y, r), L)
gomma_('ruota_s', 1.26, 1.34, .52, .32); gomma_('ruota_d', -1.26, 1.34, .52, .32); gomma_('ruota_a', .001, -1.86, .50, .28)
k = len(CO.objects); LU, ST = Muc(), Muc(); nn = 0 # il mucchio: si abbassa man mano che i pomodori cadono
for z, nx, ny in ((1.14, 6, 7), (1.52, 6, 6), (1.88, 5, 5), (2.20, 3, 4)):
    for i in range(nx):
        for j in range(ny):
            if z < 1.8 and 0 < i < nx - 1 and 0 < j < ny - 1: continue
            r = U(.20, .25); c = (((i + .5) / nx - .5) * (2.30 - (z - 1.1) * .75) + U(-.03, .03), .98 + ((j + .5) / ny - .5) * (2.72 - (z - 1.1) * .9) + U(-.03, .03), z + U(-.04, .04)); gi = (U(-.7, .7), U(-.7, .7), U(0, 6)); frutto(LU, c, (r, r, r * .84), *ROSSO, gi, TERRA, (9, 6) if z > 1.4 else (7, 4), cost); M = rotm(gi)
            if z > 1.4: p = np.array(c) + M @ np.array([0, 0, r * .74]); [foglia(ST, p, M @ np.array([cos(a), sin(a), .15]), r * .62, r * .16, '#3f7a26', TERRA, .2) for a in (0, 1.6, 3.1, 4.7)]
LU.fine(sugo); ST.fine(stoffa); pezzo('mucchio', (0, .98, .95), dopo(k)); ombre(1.2, .8, (.4, .35, .3))
# ================= L'ORTOLANO con la coppola e LA FIORAIA con il cappello di paglia =================
def grembiule(chiaro_, riga, tasca): # il pettorale e la gonna, con l'orlo a righe e il fiocco dietro
    w, z = np.meshgrid(np.linspace(-1.10, 1.10, 23), np.linspace(.46, 1.22, 23), indexing='ij'); r = .425 - .060 * S01(1.0, 1.22, z) + .022 * np.cos(w * 9) * S01(1.0, .5, z); k = np.where(z > .98, 1 - .55 * S01(.98, 1.05, z), 1); P = np.stack([r * np.sin(w * .92 * k), -r * np.cos(w * .92 * k) * .94, z], -1); qd = ((z > .50) & (z < .555)) | ((z > .59) & (z < .615)); C = mesc(np.broadcast_to(H(chiaro_), P.shape), H(riga), qd * .95); maglia(P.reshape(-1, 3), rete(P)[:, ::-1], C.reshape(-1, 3), stoffa, False); fili([([((.412 + .022 * max(0, -sin(a))) * cos(a), (.372 if sin(a) > 0 else .412) * sin(a), 1.00 + .012 * sin(a)) for a in [i / 36 * TAU for i in range(37)]], .024), (curva([(-.16, -.345, 1.21), (-.235, -.26, 1.33), (-.255, -.06, 1.42), (-.13, .22, 1.44), (.13, .22, 1.44), (.255, -.06, 1.42), (.235, -.26, 1.33), (.16, -.345, 1.21)], 5), .018)], lambda q, t, p: H(riga), stoffa, 6); box(-.15, .15, -.445, -.405, .68, .87, mat('tasca_' + tasca, tuple(H(tasca)), .8), .012)
indietro = lambda k, g, su=0, dy=0: [o.data.transform(Matrix.Translation((0, dy, 1.82 + su)) @ Matrix.Rotation(-g, 4, 'X') @ Matrix.Translation((0, 0, -1.82)) @ o.matrix_world) or setattr(o, 'matrix_world', Matrix()) for o in dopo(k)]
def ortolano(ciuffo):
    k0 = len(CO.objects)
    lana = pitt('coppola', .9); u, v = np.meshgrid(np.linspace(0, pi * .56, 13), np.arange(40) / 40 * 2 * pi, indexing='ij'); P = np.stack([np.sin(u) * np.cos(v) * .385, np.sin(u) * np.sin(v) * .41 - .02, np.cos(u) * .19], -1); P[..., 2] += 1.83 - .035 * (P[..., 1] < 0) * np.abs(P[..., 1]) / .4; sp = (np.sin((P[..., 0] + P[..., 1]) * 34) > .2).astype(float) * (np.sin((P[..., 0] - P[..., 1]) * 34) > .2); C = mesc(np.broadcast_to(H('#5a5148'), P.shape), H('#80745f'), sp * .6 + .2); maglia(P.reshape(-1, 3), rete(P, False, True), C.reshape(-1, 3), lana, False)
    u, v = np.meshgrid(np.linspace(0, 1, 5), np.linspace(-.95, .95, 15), indexing='ij'); P = np.stack([np.sin(v) * (.33 + .20 * u), -.03 - np.cos(v) * (.31 + .24 * u), 1.80 - .02 * u - .06 * (v * u) ** 2], -1); foglio(P, .035, np.broadcast_to(H('#4a4239'), P.shape), lana); palla((0, -.02, 2.02), (.035, .035, .02), mat('bottone_c', tuple(H('#4a4239')), .8), 8); bpy.context.view_layer.update(); indietro(k0, .30, .05, .02)
    for o in ciuffo: piega(o, 'X', -52, (0, .06, 1.88)); o.data.transform(Matrix.Translation((0, .14, -.02)))
    grembiule('#3f7a52', '#f0e6cc', '#2f5e3e'); ma = mat('matita', tuple(H('#f0a818')), .5); tubo([(.30, .10, 1.78), (.36, -.24, 1.74)], .018, ma, 6); fz = mat('fazzoletto', tuple(H('#c8281c')), .8); tubo([(.27 * cos(b), .25 * sin(b) - .02, 1.32 - .04 * max(0, -sin(b))) for b in [i / 24 * TAU for i in range(24)]], .045, fz, 7, True); [tubo(curva([(0, -.29, 1.29), (s * .06, -.36, 1.20), (s * .10, -.38, 1.08)], 4), [.035, .045, .05, .055, .055, .05, .04, .025, .008], fz, 7) for s in (-1, 1)]
calopsita('ortolano', mat('o_piuma', tuple(H('#8b8c92')), .75), chiaro, ortolano); CO['triangoli'] = 6400
def fioraia(ciuffo):
    k0 = len(CO.objects)
    pg = pitt('paglia_f', .8); n = 44; R_ = [(0, 2.10), (.17, 2.09), (.235, 2.04), (.262, 1.90), (.275, 1.845), (.42, 1.83), (.56, 1.80), (.63, 1.765), (.625, 1.75), (.55, 1.785), (.27, 1.82)]; tornio(R_, pg, lambda r, z, b: H('#c8323a') if .24 < r < .272 and 1.86 < z < 2.0 else H('#e3c071') * (.90 + .16 * (int(b * 14) % 2) * (int(r * 22) % 2)), n=n)
    CI, ST = Muc(), Muc(); [girasole(ST, CI, (x, y - .20, z - .03), (x * 2, y * 3 - .6, .5), .10) for x, y, z in ((-.16, -.27, 1.93), (.16, -.27, 1.93))]; frutto(CI, (0, -.47, 1.90), (.07, .07, .07), '#e8527a', '#ff9ab4', s=(9, 6)); ST.fine(stoffa); CI.fine(cibo); bpy.context.view_layer.update(); indietro(k0, .34, .07, .03)
    for o in ciuffo: piega(o, 'X', -60, (0, .06, 1.88)); o.data.transform(Matrix.Translation((0, .16, -.04)))
    grembiule('#f6efe0', '#d8506c', '#e88aa0'); sc_ = mat('scialle_f', tuple(H('#5a7fb0')), .85); tubo([(.33 * cos(a), .31 * sin(a) - .01, 1.28 + .02 * sin(a * 2)) for a in [i / 30 * TAU for i in range(30)]], .055, sc_, 8, True)
calopsita('fioraia', mat('f_piuma', tuple(H('#f2dc8a')), .75), mat('f_ventre', tuple(H('#fff6da')), .75), fioraia); CO['triangoli'] = 6400
bpy.ops.wm.save_as_mainfile(filepath=W + '/mercato.blend'); print('RISULTATO', [(c.name, sum(len(p.vertices) - 2 for o in c.objects if o.type == 'MESH' for p in o.data.polygons)) for c in TUTTE])
