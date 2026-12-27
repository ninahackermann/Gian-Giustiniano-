"""Roma di PULLI Grand Tour: monumenti e arredi cartoon, morbidi e leggeri.
blender --background --python roma.py -- monumenti|arredi  file.blend  cartella_immagini  [id,id...]
Misure in metri e assi del gioco: x = si allontana dalla strada (facciata verso -x), z = lungo la strada, y = alto. modelli.py -> game/modelli/roma_<id>.js
Le forme sono generate con le normali gia' arrotondate: pochi triangoli e nessuno spigolo vivo."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comune import *
SET, OUT, IMG = sys.argv[sys.argv.index('--') + 1:][:3]; ONLY = sys.argv[sys.argv.index('--') + 4].split(',') if len(sys.argv) > sys.argv.index('--') + 4 else None
start(); SS = (-1, 1); PI = math.pi
TRA, MAR, CRE, BRI, TER, LEA, BRO, ORO, SCU, VER = '#f7e0b4', '#fff6e6', '#ffeccb', '#e8905c', '#e8743c', '#8fc3d2', '#46a98a', '#ffc93c', '#7a4a34', '#3f9a5a'
MT = {'pietra': dict(rough=0.55, coat=0.2), 'muro': dict(rough=0.6, coat=0.15), 'lucido': dict(rough=0.25, coat=0.8), 'finestra': dict(rough=0.2, coat=0.6), 'luce': dict(rough=0.3, coat=0, emit=1.0), 'acqua': dict(rough=0.08, coat=0.9), 'foglia': dict(rough=0.6, coat=0.1)}
MATS = {}
for k, d in MT.items(): MATS[k] = mat(k, '#ffffff', d['rough'], d['coat'], emit=d.get('emit', 0), vc=True); MATS[k]['tinta'] = k
BUF = {}; TR = [Matrix.Identity(4)]
class at:          # sposta e gira tutto quello che viene disegnato dentro il "with"
    def __init__(s, x=0, y=0, z=0, ry=0, k=1, rx=0, rz=0): s.m = Matrix.Translation((x, y, z)) @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rx, 4, 'X') @ Matrix.Rotation(rz, 4, 'Z') @ (Matrix.Diagonal((*(k if isinstance(k, tuple) else (k, k, k)), 1)))
    def __enter__(s): TR.append(TR[-1] @ s.m)
    def __exit__(s, *a): TR.pop()
def put(P, N, F, col, m='pietra'):
    b = BUF.setdefault(m, ([], [], [], [])); o = len(b[0]); M = TR[-1]; R = M.to_3x3().inverted_safe().transposed(); fn = col if callable(col) else None; c = None if fn else hexc(col)
    for p, n in zip(P, N): b[0].append(M @ p); b[1].append((R @ n).normalized()); b[3].append(fn(p.x, p.y, p.z) if fn else c)
    for f in F:       # ogni faccia guarda dalla parte delle sue normali
        A_, d = V(0, 0, 0), V(0, 0, 0)
        for i in range(1, len(f) - 1): A_ += (P[f[i]] - P[f[0]]).cross(P[f[i + 1]] - P[f[0]])
        for i in f: d += N[i]
        b[2].append(tuple(o + i for i in (f if A_.dot(d) >= 0 else f[::-1])))
def g2(a, b, lo, hi): return lambda x, y, z: mix(hexc(a), hexc(b), smooth((y - lo) / (hi - lo)))          # sfumatura dal basso
def rbox(x, y, z, w, h, d, col, r=0.25, m='pietra', ry=0):
    """scatola con gli spigoli tondi; x, z centro, y base"""
    r = min(r, w * 0.45, h * 0.45, d * 0.45); a, b, c = w / 2, h / 2, d / 2; P, N, F, I = [], [], [], {}
    for ax in range(3):
        for s in SS:
            u, v = [i for i in range(3) if i != ax]; e = [a, b, c]
            for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                q = [0, 0, 0]; q[ax] = s * e[ax]; q[u] = i * (e[u] - r); q[v] = j * (e[v] - r); n = [0, 0, 0]; n[ax] = s; g = [0, 0, 0]; g[ax] = s; g[u] = i; g[v] = j; I[(ax, tuple(g))] = len(P); P.append(V(*q) + V(0, b, 0)); N.append(V(*n))
            F.append(tuple(I[(ax, tuple({ax: s, u: i, v: j}[k] for k in range(3)))] for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))))
    S3 = [(i, j, k) for i in SS for j in SS for k in SS]
    for g in S3: F.append(tuple(I[(ax, g)] for ax in range(3)))
    for ax in range(3):
        u, v = [i for i in range(3) if i != ax]
        for i in SS:
            for j in SS: A_, B_ = [0, 0, 0], [0, 0, 0]; A_[ax], B_[ax] = -1, 1; A_[u] = B_[u] = i; A_[v] = B_[v] = j; F.append((I[(u, tuple(A_))], I[(u, tuple(B_))], I[(v, tuple(B_))], I[(v, tuple(A_))]))
    G_ = []
    for f in F:       # orientamento verso fuori
        p = [P[i] for i in f]; n = (p[1] - p[0]).cross(p[2] - p[0]); c_ = sum(p, V(0, 0, 0)) / len(p) - V(0, b, 0); G_.append(f if n.dot(c_) > 0 else f[::-1])
    with at(x, y, z, ry): put(P, N, G_, col, m)
def grid2(rows, nor, col, m, close=True, flip=False):
    n = len(rows[0]); P = [p for r in rows for p in r]; N = [q for r in nor for q in r]; F = []
    for i in range(len(rows) - 1):
        for j in range(n if close else n - 1): k = (j + 1) % n; f = (i * n + j, (i + 1) * n + j, (i + 1) * n + k, i * n + k); F.append(f[::-1] if flip else f)
    put(P, N, F, col, m)
def rot(prof, x=0, y=0, z=0, n=20, col=TRA, m='pietra', sx=1, sz=1, a0=0, a1=2 * PI, sharp=0.55):
    """solido di rotazione; prof = [(raggio, altezza)]. Gli angoli piu' netti di "sharp" restano leggibili ma smussati"""
    Q = []; pr = [p for i, p in enumerate(prof) if i == 0 or abs(p[0] - prof[i - 1][0]) + abs(p[1] - prof[i - 1][1]) > 1e-5]; sg = []
    for i in range(len(pr) - 1): dx, dy = pr[i + 1][0] - pr[i][0], pr[i + 1][1] - pr[i][1]; L = math.hypot(dx, dy); sg.append((dy / L, -dx / L))
    for i, p in enumerate(pr):
        A_, B_ = sg[max(0, i - 1)], sg[min(len(sg) - 1, i)]
        if A_[0] * B_[0] + A_[1] * B_[1] < sharp and 0 < i < len(pr) - 1: Q += [(p, A_), (p, B_)]
        else: L = math.hypot(A_[0] + B_[0], A_[1] + B_[1]) or 1; Q.append((p, ((A_[0] + B_[0]) / L, (A_[1] + B_[1]) / L)))
    full = abs(a1 - a0 - 2 * PI) < 1e-6; an = [a0 + (a1 - a0) * j / n for j in range(n if full else n + 1)]
    rows = [[V(p[0] * math.cos(a) * sx, p[1], p[0] * math.sin(a) * sz) for a in an] for p, _ in Q]; nor = [[V(q[0] * math.cos(a) / sx, q[1], q[0] * math.sin(a) / sz).normalized() for a in an] for _, q in Q]
    with at(x, y, z): grid2(rows, nor, col, m, full)
def drum(r, h, x, y, z, col, n=20, b=0.2, **k): b = min(b, r * .4, h * .4); rot([(0.001, 0), (r - b, 0), (r, b), (r, h - b), (r - b, h), (0.001, h)], x, y, z, n, col, **k)
def dome(R, H, x, y, z, col, n=24, k=5, **q): rot([(R * math.cos(PI / 2 * i / k) + 0.001, H * math.sin(PI / 2 * i / k)) for i in range(k + 1)], x, y, z, n, col, **q)
def ball(x, y, z, r, col, n=10, m='pietra', ry=0, k=None):
    r = r if isinstance(r, tuple) else (r, r, r); k = k or max(3, n // 2); rows, nor = [], []
    for i in range(k + 1): f = -PI / 2 + PI * i / k; rows.append([V(r[0] * math.cos(f) * math.cos(a) , r[1] * math.sin(f), r[2] * math.cos(f) * math.sin(a)) for a in (2 * PI * j / n for j in range(n))]); nor.append([V(p.x / r[0] ** 2, p.y / r[1] ** 2, p.z / r[2] ** 2).normalized() for p in rows[-1]])
    with at(x, y, z, ry): grid2(rows, nor, col, m)
def tubo(pts, r, col, n=6, res=3, m='pietra', wide=1.0, nrm=None, cap=True):
    path = catmull(pts, res) if len(pts) > 2 else [V(*p) for p in pts]; L = len(path) - 1; f = r if callable(r) else (lambda t: lerp(r[0], r[1], t)) if isinstance(r, tuple) else (lambda t: r); rows, nor, last = [], [], None
    for i, p in enumerate(path):
        T = (path[min(i + 1, L)] - path[max(0, i - 1)]).normalized(); K = V(*nrm) if nrm else last or (V(0, 1, 0) if abs(T.y) < 0.9 else V(1, 0, 0)); K = (K - T * K.dot(T)).normalized(); last = K; B = T.cross(K); d = [(math.cos(a), math.sin(a)) for a in (2 * PI * j / n for j in range(n))]
        ring = lambda q, s, e: (rows.append([q + B * (c * f(i / L) * s * wide) + K * (z * f(i / L) * s) for c, z in d]), nor.append([(B * (c / wide) * (1 - abs(e)) + K * (z * (1 - abs(e))) + T * e).normalized() for c, z in d]))
        if i == 0 and cap: ring(p, 0.02, -1)
        ring(p, 1, 0)
        if i == L and cap: ring(p, 0.02, 1)
    grid2(rows, nor, col, m, True, True)
def poly(P, n, col, m): put([V(*p) for p in P], [V(*n)] * len(P), [tuple(range(len(P)))], col, m)
# --- elementi di facciata: guardano verso -x, alla quota x
def arco(x, y, z, w, h, col=SCU, m='pietra', fr=None, ft=0.22, k=8, round_=True):
    """vano ad arco scuro con la cornice in rilievo"""
    r = w / 2; top = [(z - r * math.cos(PI * i / k), y + h - r + (r * math.sin(PI * i / k) if round_ else (r if 0 < i < k else r))) for i in range(k + 1)] if round_ else [(z - r, y + h), (z + r, y + h)]
    P = [(x - 0.03, y, z - r)] + [(x - 0.03, b, a) for a, b in top] + [(x - 0.03, y, z + r)]; poly(P, (-1, 0, 0), col, m)
    if fr:        # cornice: nastro bombato di 3 file
        O = [(y, z - r)] + [(b, a) for a, b in top] + [(y, z + r)]; rows, nor = [], []; cy = y + h - r if round_ else y + h / 2
        for off, dx, nx, s in ((0, 0.0, -0.3, -1), (ft * 0.5, -ft * 0.7, -1, 0), (ft * 1.15, 0.0, -0.4, 1)):
            R, Q = [], []
            for b, a in O:
                d = V(0, max(0, b - cy) if round_ else (1 if b > y + h / 2 else 0) * w, a - z); d = d.normalized() if d.length > 1e-4 else V(0, 1, 0); R.append(V(x + dx, b + d.y * off, a + d.z * off)); Q.append((V(nx, 0, 0) + d * s * 0.9).normalized())
            rows.append(R); nor.append(Q)
        grid2(rows, nor, fr, 'pietra', False)
GLA = lambda x, y, z: mix(hexc('#2f6f94'), hexc('#a5e4f5'), 0.5 + 0.35 * math.sin(y * 1.7 + z))
def finestra(x, y, z, w, h, sh=VER, fr=MAR, fiori=None, arch=True):
    """finestra con vetro, cornice, persiane e fioriera"""
    arco(x, y, z, w, h, GLA, 'finestra', fr, 0.20, 6, arch); tubo([(x - 0.06, y, z), (x - 0.06, y + h - 0.1, z)], 0.055, fr, 4, 1, cap=False); tubo([(x - 0.06, y + h * 0.5, z - w / 2), (x - 0.06, y + h * 0.5, z + w / 2)], 0.055, fr, 4, 1, cap=False)
    rbox(x - 0.12, y - 0.28, z, 0.5, 0.28, w + 0.7, fr, 0.1)
    if sh:
        for s in SS: rbox(x - 0.10, y + 0.02, z + s * (w / 2 + 0.24 + w * 0.22), 0.16, h * (0.86 if arch else 1), w * 0.44, sh, 0.06)
    if fiori: fioriera(x - 0.42, y - 0.12, z, w * 0.95, fiori)
def fioriera(x, y, z, L, col):
    rbox(x, y, z, 0.42, 0.34, L, TER, 0.1); n = max(3, int(L / 0.42))
    for i in range(n): a = z - L / 2 + L * (i + 0.5) / n; ball(x - 0.03, y + 0.44 + 0.06 * (i % 2), a, (0.27, 0.22, 0.27), VER if i % 2 else col, 6, 'foglia', k=3); ball(x - 0.18, y + 0.42 - 0.12 * (i % 2), a + 0.1, 0.16, col, 5, 'foglia', k=3)
def colonna(x, y, z, r, h, col=MAR, n=10): b = r * 1.35; rot([(b, 0), (b, r * 0.35), (r * 1.12, r * 0.7), (r, r * 1.1), (r * 1.03, h * 0.35), (r * 0.86, h - r * 1.7), (r * 1.05, h - r * 1.3), (r * 1.45, h - r * 0.55), (r * 1.45, h)], x, y, z, n, col, sharp=0.2)
def fregio(x, y, z, w, h, d, col=MAR): rbox(x, y, z, w, h * 0.62, d, col, 0.2); rbox(x, y + h * 0.58, z, w + 0.9, h * 0.42, d + 0.9, col, 0.25)
def timpano(x, y, z, w, h, d, col=MAR, inn=CRE):
    """frontone: d in profondita' (x), w lungo z"""
    for s in SS: tubo([(x, y + 0.35, z + s * w / 2), (x, y + h, z)], 0.42, col, 6, 1, wide=1)
    P = [(x - d / 2, y, z - w / 2), (x - d / 2, y + h, z), (x - d / 2, y, z + w / 2)]; poly(P, (-1, 0, 0), inn, 'pietra')
    for s in SS: q = V(0, w / 2, s * h).normalized(); put([V(x - d / 2, y + h, z), V(x + d / 2, y + h, z), V(x + d / 2, y, z + s * w / 2), V(x - d / 2, y, z + s * w / 2)], [q] * 4, [(0, 1, 2, 3)[::s]], TER)
    for s in SS: tubo([(x - d / 2, y + 0.1, z + s * (w / 2 + 0.3)), (x - d / 2, y + h + 0.25, z)], 0.38, col, 6, 1)
    tubo([(x - d / 2, y + 0.1, z - w / 2 - 0.3), (x - d / 2, y + 0.1, z + w / 2 + 0.3)], 0.36, col, 6, 1)
def statua(x, y, z, s=1.0, col=MAR, ry=0, alza=0):
    """figura morbida con mantello; alza = braccio alzato"""
    with at(x, y, z, ry, s):
        rot([(0.62, 0), (0.55, 0.35), (0.42, 1.2), (0.46, 1.75), (0.30, 2.1), (0.12, 2.2)], 0, 0, 0, 8, col); ball(0, 2.5, 0, (0.31, 0.36, 0.31), col, 8, k=4)
        for q in SS: tubo([(0, 1.95, q * 0.38), (-0.25, 1.6 if q < 0 or not alza else 2.4, q * 0.66), (-0.5, 1.35 if q < 0 or not alza else 3.0, q * (0.5 if q < 0 or not alza else 0.8))], (0.15, 0.10), col, 5, 2)
def cavallo(x, y, z, s, col=BRO, ry=0):          # guarda verso -x
    with at(x, y, z, ry, s):
        ball(0, 1.6, 0, (1.15, 0.62, 0.55), col, 10, k=5); tubo([(-0.8, 1.85, 0), (-1.25, 2.6, 0), (-1.3, 3.0, 0)], (0.42, 0.28), col, 7, 2); tubo([(-1.15, 3.05, 0), (-1.55, 2.95, 0), (-1.85, 2.65, 0)], (0.28, 0.17), col, 7, 2); tubo([(1.0, 1.9, 0), (1.5, 1.6, 0), (1.55, 0.8, 0)], (0.22, 0.10), col, 5, 2)
        for q in SS: tubo([(0.65, 1.3, q * 0.3), (0.75, 0.6, q * 0.3), (0.65, 0, q * 0.3)], (0.24, 0.14), col, 6, 2); tubo([(-0.7, 1.35, q * 0.3), (-1.25 if q > 0 else -0.75, 1.0 if q > 0 else 0.6, q * 0.3), (-1.2 if q > 0 else -0.7, 0.45 if q > 0 else 0, q * 0.3)], (0.22, 0.13), col, 6, 2); tubo([(-1.15, 3.2, q * 0.13), (-1.13, 3.5, q * 0.16)], (0.09, 0.02), col, 5, 1)
        for i in range(4): ball(-0.72 - 0.16 * i, 2.35 + 0.24 * i, 0, (0.20, 0.24, 0.12), col, 6, k=3)
def obelisco(x, y, z, h, w, col='#f3cf96'):
    rbox(x, y, z, w * 2.4, w * 0.5, w * 2.4, MAR, 0.2); rbox(x, y + w * 0.5, z, w * 1.8, w * 1.3, w * 1.8, CRE, 0.2); Y = y + w * 1.8
    c = 0.10 * w; r0, r1 = w * 0.62, w * 0.42
    P = lambda r, yy: [V(x + a * r, yy, z + b * r) for a, b in ((-1, -0.8), (-0.8, -1), (0.8, -1), (1, -0.8), (1, 0.8), (0.8, 1), (-0.8, 1), (-1, 0.8))]; Q = [V(-1, 0, 0), V(0, 0, -1), V(0, 0, -1), V(1, 0, 0), V(1, 0, 0), V(0, 0, 1), V(0, 0, 1), V(-1, 0, 0)]
    grid2([P(r0, Y), P(r1, Y + h)], [Q, Q], col, 'pietra', True); grid2([P(r1, Y + h), P(0.02, Y + h + w * 1.1)], [[(q + V(0, 0.6, 0)).normalized() for q in Q]] * 2, ORO, 'lucido', True)
    for i in range(5):        # segni incisi inventati
        yy = Y + h * (0.12 + 0.16 * i); r = lerp(r0, r1, (yy - Y) / h) + 0.02
        for a, (nx, nz) in enumerate(((-1, 0), (0, -1), (0, 1))): p = (x + nx * r, yy, z + nz * r); ball(*p, (0.05 if nx else 0.22 * w * 0.5, 0.25 * w * 0.5, 0.05 if nz else 0.22 * w * 0.5), '#c98f4c', 6, k=3) if i % 2 else rbox(p[0], yy - 0.1 * w, p[2], 0.08 if nx else w * 0.5, 0.18 * w, 0.08 if nz else w * 0.5, '#c98f4c', 0.03)
    ball(x, Y + h + w * 1.25, z, 0.22 * w, ORO, 8, 'lucido', k=4); star(x, Y + h + w * 1.75, z, 0.42 * w)
def star(x, y, z, r, col=ORO):
    N_ = 20; f = lambda a: r * (0.5 + 0.5 * (0.5 + 0.5 * math.cos(5 * a)) ** 1.4); rows = [[V(x + h * r * 0.3, y + math.cos(a) * f(a) * k, z + math.sin(a) * f(a) * k) for a in (2 * PI * i / N_ for i in range(N_))] for k, h in ((0.01, -1), (0.8, -0.6), (1, 0), (0.8, 0.6), (0.01, 1))]
    grid2(rows, [[V(h, (p.y - y) / r * (1 - abs(h) * 0.7), (p.z - z) / r * (1 - abs(h) * 0.7)).normalized() for p in R] for R, h in zip(rows, (-1, -0.7, 0, 0.7, 1))], col, 'lucido', True, True)
def vasca(x, y, z, R, h, sx=1, sz=1, col=CRE, n=28, w=0.62): rot([(R + 0.3, 0), (R + 0.3, h * 0.25), (R, h * 0.4), (R - 0.05, h * 0.7), (R + 0.22, h * 0.88), (R + 0.05, h + 0.06), (R - w, h), (R - w - 0.1, h * 0.55)], x, y, z, n, col, sx=sx, sz=sz, sharp=0.1); rot([(0.01, h * 0.80), ((R - w) * 0.55, h * 0.83), (R - w, h * 0.80)], x, y, z, n, lambda X, Y, Z: mix(hexc('#bff6f5'), hexc('#35c8dc'), smooth(math.hypot(X / sx, Z / sz) / R)), 'acqua', sx=sx, sz=sz)
def zampillo(x, y, z, h, r, k=6, dr=1.6):
    ball(x, y + h, z, 0.16, '#eafeff', 6, 'acqua', k=3)
    for i in range(k): a = 2 * PI * i / k; tubo([(x, y + h * 0.7, z), (x + math.cos(a) * dr * 0.45, y + h, z + math.sin(a) * dr * 0.45), (x + math.cos(a) * dr, y, z + math.sin(a) * dr)], (r, r * 0.55), '#dffbff', 5, 3, 'acqua')
def cespuglio(x, y, z, r, col='#4fae5a', fi=None, seed=0):
    R_ = random.Random(seed)
    for i in range(4): a = i * 1.7 + seed; d = 0.55 * r if i else 0; ball(x + math.cos(a) * d, y + r * (0.55 if i else 0.8), z + math.sin(a) * d, (r * 0.62, r * 0.55, r * 0.62), col, 8, 'foglia', k=4)
    if fi:
        for i in range(7): a = R_.uniform(0, 6.28); h = R_.uniform(0.4, 1.2); ball(x + math.cos(a) * r * (1.05 - 0.45 * max(0, h - 0.5)), y + r * h, z + math.sin(a) * r * (1.05 - 0.45 * max(0, h - 0.5)), r * 0.16, fi, 5, 'foglia', k=3)
def pino(x, y, z, s=1.0, H=11.0, seed=0):
    with at(x, y, z, seed * 1.3, s):
        tubo([(0, -0.6, 0), (0.12, H * 0.35, 0), (0.45, H * 0.72, 0.1), (0.5, H, 0.1)], (0.48, 0.30), '#a8663c', 8, 3)
        for a in (0.4, 2.5, 4.5): tubo([(0.42, H * 0.70, 0.1), (0.45 + math.cos(a) * 1.3, H * 0.86, math.sin(a) * 1.3), (0.45 + math.cos(a) * 2.6, H * 1.0, math.sin(a) * 2.6)], (0.20, 0.10), '#a8663c', 5, 2)
        for i in range(7): a = i * 1.047; d = 3.0 if i < 6 else 0; ball(0.45 + math.cos(a) * d, H + (0.35 if d else 1.0) + 0.18 * math.sin(i * 2.3), math.sin(a) * d, (2.75, 1.15, 2.75), g2('#2c7a45', '#7cc85a', -1.0, 1.1), 10, 'foglia', k=5)
def cipresso(x, y, z, s=1.0, H=9.5): tubo([(x, y - 0.4, z), (x, y + 1.6 * s, z)], 0.24 * s, '#8a5636', 6, 1); rot([(0.05, 0.9), (0.95, 1.6), (1.25, 3.0), (1.15, 4.6), (0.82, 6.6), (0.42, 8.4), (0.02, H)], x, y, z, 10, g2('#246b42', '#5cb256', 1, H), 'foglia', sx=s, sz=s) if s == 1 else rot([(r * s, h * s) for r, h in ((0.05, 0.9), (0.95, 1.6), (1.25, 3.0), (1.15, 4.6), (0.82, 6.6), (0.42, 8.4), (0.02, H))], x, y, z, 10, g2('#246b42', '#5cb256', s, H * s), 'foglia')
def lampione(x, y, z, h=5.2, br=0, col='#2f6a58'):
    rot([(0.34, 0), (0.34, 0.25), (0.20, 0.5), (0.13, 0.9), (0.10, h - 0.4), (0.17, h - 0.2), (0.10, h)], x, y, z, 8, col, 'lucido', sharp=0.2); Q = [(0, 0, h + 0.15)] if not br else [(0, s * 0.85, h - 0.35) for s in SS] + [(0, 0, h + 0.35)]
    if br: [tubo([(x, y + h - 0.7, z), (x, y + h - 0.95, z + s * 0.5), (x, y + h - 0.40, z + s * 0.85)], 0.055, col, 5, 3, 'lucido') for s in SS]
    for dx, dz, yy in Q: rot([(0.13, 0), (0.30, 0.14), (0.36, 0.40), (0.26, 0.66), (0.02, 0.72)], x + dx, y + yy, z + dz, 8, '#fff0c0', 'luce'); rot([(0.38, 0.62), (0.22, 0.80), (0.05, 0.98), (0.01, 1.0)], x + dx, y + yy, z + dz, 8, col, 'lucido')
def tetto(x, y, z, d, w, h, col=TER, back=True):
    """tetto a padiglione con le file di coppi (d lungo x, w lungo z)"""
    n = max(6, int(w / 1.05)); rows, nor = [], []; e = 0.55
    for k, t in enumerate((0, 0.5, 1.0)):
        R, Q = [], []
        for i in range(2 * n + 1): u = i / (2 * n) * 2 - 1; hw = lerp(w / 2 + e, w / 2 - min(w, d) * 0.36, t); rd = 0.16 * (i % 2); R.append(V(lerp(x - d / 2 - e, x, t), y + h * t + rd * (1 - 0.4 * t), z + u * hw)); Q.append(V(-h, d / 2, (0.35 if i % 4 < 2 else -0.35) * 0).normalized())
        rows.append(R); nor.append(Q)
    c0, c1 = hexc(col), hexc('#c9552c'); idx = {}
    grid2(rows, nor, lambda X, Y, Z: mix(c1, c0, 1.0 if (Y - y) / h * 1 >= 0 and abs(((Z - z) / (w / 2 + e)) * n * 1.0 % 2 - 1) < 0.0 else 0.55 + 0.45 * math.sin(Z * 3 + Y * 5)), 'pietra', False, True)
    hw, ht = w / 2 + e, w / 2 - min(w, d) * 0.36
    for s in SS:          # falde laterali
        q = V(0, 0.8, s * 0.6).normalized(); put([V(x - d / 2 - e, y, z + s * hw), V(x + d / 2 + e, y, z + s * hw), V(x, y + h, z + s * ht)], [q] * 3, [(0, 1, 2) if s < 0 else (2, 1, 0)], '#d9632f')
        tubo([(x - d / 2 - e, y + 0.1, z + s * hw), (x, y + h + 0.05, z + s * ht)], 0.24, '#f08a52', 5, 1)
    if back: q = V(h, d / 2, 0).normalized(); put([V(x + d / 2 + e, y, z - hw), V(x + d / 2 + e, y, z + hw), V(x, y + h, z + ht), V(x, y + h, z - ht)], [q] * 4, [(3, 2, 1, 0)], '#d9632f')
    tubo([(x, y + h + 0.05, z - ht), (x, y + h + 0.05, z + ht)], 0.26, '#f08a52', 5, 1); tubo([(x - d / 2 - e, y + 0.02, z - hw), (x - d / 2 - e, y + 0.02, z + hw)], 0.20, MAR, 5, 1)

# ================================================================ MONUMENTI
def m_arco():          # si passa sotto: luce libera di 15.9 m per lato
    D, R, SP, TOP = 9.0, 15.9, 4.0, 21.4
    for s in SS:
        rbox(s * 19.8, 0, 0, 7.6, TOP - 0.2, D, g2('#efcf98', TRA, 0, 12), 0.35)
        for zz in SS:
            with at(s * 19.8, 0, 0, PI / 2 if zz < 0 else -PI / 2): arco(-D / 2, 0.8, 0, 2.7, 8.2, g2('#5b3526', '#a8694a', 1, 9), 'pietra', MAR, 0.5)
            for dx in (-2.75, 2.75): rbox(s * 19.8 + dx, 0, zz * (D / 2 + 0.9), 2.0, 3.0, 1.9, CRE, 0.2); colonna(s * 19.8 + dx, 3.0, zz * (D / 2 + 0.95), 0.62, 14.2, '#ffd9a0'); rbox(s * 19.8 + dx, 17.2, zz * (D / 2 + 0.7), 1.9, 1.6, 2.0, MAR, 0.25); statua(s * 19.8 + dx, 21.9, zz * (D / 2 + 0.7), 1.35, '#fff1d6', PI / 2 * (1 if zz > 0 else -1))
            with at(s * 19.8, 12.9, zz * (D / 2), 0, 1, zz * PI / 2): rot([(0.01, 0.30), (1.0, 0.28), (1.15, 0.45), (1.45, 0.40), (1.5, 0)], 0, 0, 0, 16, MAR); rot([(0.01, 0.55), (0.45, 0.42), (0.6, 0.28)], 0, 0, 0, 8, ORO, 'lucido')
    A_ = [PI * i / 20 for i in range(21)]; ar = [(-R * math.cos(a), SP + R * math.sin(a)) for a in A_]
    for zz in SS:         # fronte sopra l'arco, ghiera e chiave
        rows = [[V(a, b, zz * (D / 2 - 0.05)) for a, b in ar], [V(max(-16.4, min(16.4, a * 1.04)), TOP, zz * (D / 2 - 0.05)) for a, b in ar]]; grid2(rows, [[V(0, 0, zz)] * 21] * 2, TRA, 'pietra', False, zz > 0)
        tubo([(a * 1.03, SP + (b - SP) * 1.03, zz * D / 2) for a, b in ar], 0.55, MAR, 6, 1); rbox(0, SP + R - 0.7, zz * (D / 2 + 0.1), 2.0, 2.3, 1.2, MAR, 0.3)
        rbox(0, 23.5, zz * (D / 2 - 0.15), 15.5, 4.6, 0.8, MAR, 0.3)
        for i in range(3): rbox(0, 24.3 + 1.15 * i, zz * (D / 2 + 0.28), 11.5 - 1.6 * (i == 2), 0.42, 0.14, '#d9a45c', 0.06)
        for s in SS: ball(s * 13.4, 18.7, zz * (D / 2 + 0.1), (1.5, 1.0, 0.3), MAR, 10, k=4)
    grid2([[V(a, b, -D / 2) for a, b in ar], [V(a, b, D / 2) for a, b in ar]], [[V(-a, SP - b, 0).normalized() for a, b in ar]] * 2, lambda x, y, z: mix(hexc('#d99a62'), hexc('#f7dcae'), abs(z) / 4.5), 'pietra', False)
    rbox(0, TOP - 0.3, 0, 46.8, 1.3, D + 1.6, MAR, 0.4); rbox(0, 21.9, 0, 45, 6.7, D - 0.4, TRA, 0.5); rbox(0, 28.5, 0, 46.4, 1.2, D + 0.9, MAR, 0.4)
    for s in SS: cespuglio(s * 24.4, -0.1, 5.6, 1.1, '#5cb85c', '#ff7fae', s); cespuglio(s * 24.4, -0.1, -5.6, 1.1, '#5cb85c', '#ffd23f', s + 5)
    cavallo(-2.6, 29.6, 1.3, 1.05, ORO, PI / 2); cavallo(2.6, 29.6, 1.3, 1.05, ORO, PI / 2)
def m_colosseo():
    a, b, N_ = 50, 42, 80; H4 = [0, 11, 22.5, 34, 42.5]; E = lambda t, k=1: (math.cos(t) * b * k, math.sin(t) * a * k); nrm = lambda t: V(math.cos(t) / b, 0, math.sin(t) / a).normalized()
    def top(t): c = math.cos(t); return lerp(42.8, 24.0, smooth((c - 0.30) / 0.42)) + 0.5 * math.sin(9 * t) * smooth((c - 0.25) / 0.2) * smooth((0.9 - c) / 0.2)
    T = [2 * PI * i / N_ for i in range(N_)]; pt = lambda t, k, y: V(E(t, k)[0], y, E(t, k)[1])
    col = lambda x, y, z: mix(hexc('#eebf82'), hexc('#fbe3b6'), smooth(y / 30) + 0.12 * math.sin(x * 0.3 + z * 0.21))
    out_ = [[pt(t, 1, y * top(t) / 43 if y > 24 else y) for t in T] for y in (0, 12, 24, 43)]; grid2(out_, [[nrm(t) for t in T]] * 4, col, 'pietra')
    grid2([[pt(t, 1, top(t)) for t in T], [pt(t, 0.985, top(t) + 0.7) for t in T], [pt(t, 0.94, top(t) + 0.7) for t in T], [pt(t, 0.93, top(t)) for t in T]], [[(nrm(t) + V(0, 0.6, 0)).normalized() for t in T], [V(0, 1, 0)] * N_, [V(0, 1, 0)] * N_, [-nrm(t) for t in T]], MAR, 'pietra'); grid2([[pt(t, 0.93, top(t)) for t in T], [pt(t, 0.92, 18) for t in T]], [[-nrm(t) for t in T]] * 2, '#e2b277', 'pietra')
    for l in range(3):
        y0, h = H4[l], H4[l + 1] - H4[l]; tt = [t for t in T if top(t) > H4[l + 1] - 0.6]
        if len(tt) == N_: tubo([pt(t, 1.004, H4[l + 1] - 0.3) for t in T] + [pt(T[0], 1.004, H4[l + 1] - 0.3)], 0.62, MAR, 6, 1, cap=False)
        else: st = [t for t in T if top(t) > H4[l + 1] - 0.6]; k = next((i for i in range(len(st) - 1) if st[i + 1] - st[i] > 0.1), 0); st = st[k + 1:] + [t + 2 * PI for t in st[:k + 1]] if k else st; tubo([pt(t, 1.004, H4[l + 1] - 0.3) for t in st], 0.62, MAR, 6, 1)
        for i in range(40):
            t = 2 * PI * (i + 0.5) / 40
            if top(t) < y0 + h - 1.5: continue
            x, z = E(t); n = nrm(t); ry = math.atan2(n.z, -n.x)
            with at(x, y0, z, ry):
                arco(-0.05, 0.4 if l else 0, 0, 4.1, h - 3.0, g2('#4e2c22', '#a5623f', 0, h - 2), 'pietra', MAR, 0.42, 6)
                if l and i % 5 == 2: ball(-0.4, 1.1, 0, (0.8, 0.9, 1.4), '#5cb85c', 7, 'foglia', k=3); ball(-0.9, 1.5, 0.5, 0.35, '#ff7fae', 5, 'foglia', k=3)
            t2 = 2 * PI * i / 40; x, z = E(t2, 1.006)
            if top(t2) > y0 + h - 0.5: rot([(0.72, 0), (0.55, 0.5), (0.48, h - 1.8), (0.75, h - 0.9)], x, y0, z, 6, '#ffe9c0')
    for i in range(40):          # attico con finestrelle
        t = 2 * PI * (i + 0.5) / 40; x, z = E(t); n = nrm(t)
        if top(t) > 41.5 and i % 2:
            with at(x, 36.2, z, math.atan2(n.z, -n.x)): arco(-0.05, 0, 0, 1.6, 2.6, '#6b3d2a', 'pietra', MAR, 0.25, 4)
    rot([(0.88, 18), (0.86, 27.5), (0.83, 28.4), (0.80, 27.6), (0.72, 22.0), (0.70, 22.6), (0.62, 16.5), (0.60, 17), (0.52, 10), (0.51, 7.5), (0.001, 7.5)], 0, 0, 0, 48, lambda x, y, z: mix(hexc('#d99a5e'), hexc('#f9e0b0'), smooth((y - 8) / 16)) if y > 7.6 else hexc('#f4cf8e'), sx=b, sz=a, sharp=0.4)
    for i in range(16): t = 2 * PI * i / 16; x, z = E(t, 0.96); y = top(t) + 0.5; tubo([(x, y, z), (x, y + 5, z)], 0.14, '#c98a4c', 5, 1); tubo([(x, y + 4.4, z), (x + 0.3, y + 4.5, z + 1.6), (x, y + 4.2, z + 3.2)], lambda t_: 0.75 * (1 - 0.8 * t_), ('#ff5a5a', '#ffd23f')[i % 2], 6, 2, wide=0.12, nrm=(0, 1, 0))
def m_fori():
    def tempio(x, z, n, r, h, base, dz, w=4.6, ped=True, ry=0):
        with at(x, 0, z, ry):
            L = dz * (n - 1) + 2.6; rbox(w * 0.6, 0, 0, w * 2.2, base, L + 1.6, CRE, 0.3); [rbox(-w * 0.55 - 0.7 * i, 0, 0, 0.9, base * (1 - (i + 1) / 5), L * 0.7, MAR, 0.12) for i in range(4)]
            for i in range(n): colonna(0, base, -dz * (n - 1) / 2 + dz * i, r, h, '#ffe9c6')
            for q in SS: colonna(4.2, base, q * dz * (n - 1) / 2, r, h, '#ffe9c6')
            fregio(1.6, base + h, 0, 6.4, 2.0, L, MAR)
            if ped: timpano(1.6, base + h + 2.0, 0, L, 3.4, 5.6)
    tempio(12, -32, 6, 0.80, 11, 4.0, 3.3)
    with at(27, 0, 14):
        rbox(2, 0, 4, 10, 5, 14, '#f0cf9a', 0.4)
        for i in range(3): colonna(0, 5, 4 * i, 0.85, 12.5, '#fff0d2')
        fregio(0.2, 17.5, 4, 3.0, 2.2, 11.2)
        cespuglio(5, 5, 7, 1.4, '#5cb85c', '#ff7fae', 3)
    with at(52, 0, -4):          # la basilica con le tre volte
        rbox(6, 0, 0, 12, 21, 50, g2('#e2925c', '#f3bd84', 0, 20), 0.8); rbox(5.8, 20.6, 0, 13, 1.4, 51, MAR, 0.5)
        for i in (-1, 0, 1): arco(-0.1, 0, i * 16, 12, 17, g2('#6b3a28', '#c9794e', 0, 17), 'pietra', '#ffd9a4', 0.8, 10)
        for i in range(5): cespuglio(1.0 + (i % 2) * 6, 21.8, -20 + 10 * i, 1.6, '#66bb5a', None, i)
    rbox(22, 0, 62, 6, 5.4, 6, CRE, 0.35); rbox(22, 5.2, 62, 5, 1.0, 5, MAR, 0.3)          # la colonna con la spirale
    rot([(2.3, 0), (2.3, 0.7), (1.9, 1.3), (1.8, 26), (2.2, 27), (2.5, 28)], 22, 6.2, 62, 20, lambda x, y, z: mix(hexc('#fff2d8'), hexc('#dca768'), 0.75 * smooth((math.sin(y * 1.9 + math.atan2(z, x)) - 0.2) / 0.5)), sharp=0.2)
    tubo([(22 + 1.95 * math.cos(q), 7.6 + 24.4 * q / (2 * PI * 8), 62 + 1.95 * math.sin(q)) for q in (2 * PI * 8 * i / 128 for i in range(129))], 0.16, '#f0c078', 4, 1); rbox(22, 34.0, 62, 4.6, 1.0, 4.6, MAR, 0.3); statua(22, 35, 62, 1.5, BRO, alza=1)
    R_ = random.Random(51)
    for i in range(13):
        x, z = 9 + R_.random() * 34, -60 + R_.random() * 112
        if (abs(z + 32) < 14 and x < 26) or (abs(z - 18) < 11 and 20 < x < 36): continue
        if R_.random() < 0.6: h = 1.6 + R_.random() * 4; rot([(0.85, 0), (0.85, 0.3), (0.62, 0.6), (0.58, h), (0.45, h + 0.15), (0.01, h + 0.1)], x, 0, z, 9, '#fbe6c0')
        else:
            with at(x, 0.62, z, R_.random() * 3, 1, 0, PI / 2): drum(0.62, 4, 0, -2, 0, '#fbe6c0', 9, 0.12)
    for i in range(12): x, z = 8 + R_.random() * 40, -62 + R_.random() * 124; cespuglio(x, 0, z, 0.9 + R_.random() * 0.8, ('#5cb85c', '#7cc85a')[i % 2], ('#ff4d4d', '#ffd23f', '#ff8fc0')[i % 3], i)
    pino(40, 0, -48, 1.0, 12, 1); pino(44, 0, 46, 1.1, 12, 2); pino(12, 0, 42, 0.8, 11, 3); cipresso(46, 0, 34); cipresso(34, 0, -56)
def m_vittoriano():
    W = 50; M_ = '#fffaf0'
    for i in range(9): rbox(0.8 + i * 1.55, 0, 0, 1.7, (i + 1) * 1.1, 40 - i * 0.6, M_, 0.18)
    rbox(29.5, 0, 0, 31, 10, 2 * W, g2('#f2dfc2', M_, 0, 8), 0.5); rbox(29.3, 9.7, 0, 32, 1.1, 2 * W + 1, MAR, 0.4)
    for s in SS:
        for i in range(4): finestra(14, 2.8, s * (26 + i * 6.2), 2.4, 4.6, None, MAR)
        tubo([(13.4, 11.6, s * 21), (13.4, 11.6, s * 49.5)], 0.32, MAR, 6, 1); [rot([(0.35, 0), (0.22, 0.4), (0.30, 0.8)], 13.4, 10.7, s * (22.5 + 3 * i), 6, MAR) for i in range(9)]
        for q in (19.4, 47.5): rbox(14.2, 10, s * q, 2.6, 3.0, 2.6, MAR, 0.3); statua(14.2, 13, s * q, 1.5, ORO, 0, 1)
    rbox(21, 10.6, 0, 9, 7.2, 6.4, MAR, 0.5); rbox(21, 17.6, 0, 9.8, 0.8, 7.2, MAR, 0.3); cavallo(21, 18.3, 0, 2.2); statua(21.2, 22.0, 0, 1.5, BRO, 0, 1)
    for i in range(8): rbox(20.4 + i * 1.0, 10.4, 0, 1.2, 1.2 * (i + 1), 24, M_, 0.12)
    rbox(35, 9.8, 0, 20, 11, 2 * W - 1, g2('#f4e4c8', M_, 10, 20), 0.5); rbox(34.7, 20.4, 0, 21, 0.9, 2 * W, MAR, 0.35)
    for i in range(16):        # colonnato leggermente curvo
        z = -36 + i * 4.8; x = 26.4 + 2.4 * (1 - (z / 38) ** 2); colonna(x, 21.2, z, 0.95, 14, MAR)
        if i < 15: arco(33.9, 21.4, z + 2.4, 2.4, 9.5, '#e2b98a', 'pietra', MAR, 0.22, 5)
    rbox(37, 21, 0, 6, 14.4, 77, '#ffe9c8', 0.4); rw = [[V(x, y, z) for z in [-38.5 + 77 * i / 16 for i in range(17)] for x in [(24.6 + 2.4 * (1 - (z / 38.5) ** 2)) - dx]] for dx, y in ((0, 35), (0.9, 35.4), (0.9, 38.2), (0, 38.7), (-14, 38.7))]
    grid2(rw, [[V(-0.7, -0.7, 0).normalized()] * 17, [V(-1, 0, 0)] * 17, [V(-1, 0.2, 0).normalized()] * 17, [V(-0.3, 1, 0).normalized()] * 17, [V(0, 1, 0)] * 17], MAR, 'pietra', False, True)
    for i in range(16): z = -36 + i * 4.8; statua(24.6 + 2.4 * (1 - (z / 38) ** 2), 38.7, z, 0.95, '#fff1d8')
    for s in SS:
        rbox(32.5, 20.8, s * 44.5, 15, 17, 11.5, M_, 0.5); [colonna(24.0, 21.2, s * 44.5 + dz, 0.9, 13.4, MAR) for dz in (-4.4, -1.6, 1.6, 4.4)]; fregio(31.5, 34.6, s * 44.5, 17.6, 3.0, 12.4); timpano(31.5, 37.4, s * 44.5, 12, 2.8, 16); rbox(29.5, 38.8, s * 44.5, 7, 2.4, 7, MAR, 0.4)
        for h in range(3): cavallo(27.6, 41.2, s * 44.5 - 2.1 + h * 2.1, 1.25)
        statua(30.6, 41.6, s * 44.5, 1.9, BRO, 0, 1); [tubo([(30.6, 44.6, s * 44.5 + q * 0.5), (31.4, 46.4, s * 44.5 + q * 2.2), (31.4, 45.0, s * 44.5 + q * 3.4)], (0.45, 0.12), BRO, 6, 3) for q in SS]
        x, z = 17.5, s * 24; tubo([(x, 10.6, z), (x, 22, z)], 0.16, '#d9dce6', 6, 1); ball(x, 22.2, z, 0.35, ORO, 7, 'lucido', k=4)
        for k, c in enumerate(('#2fa85a', '#fffdf5', '#ef4444')): z0 = z + s * (0.2 + 1.6 * k); rows = [[V(x + 0.35 * math.sin(1.2 * (abs(zz - z))), yy, zz) for zz in [z0 + s * 1.6 * j / 3 for j in range(4)]] for yy in (17.8, 21.6)]; [grid2(rows, [[V(q, 0, 0)] * 4] * 2, c, 'lucido', False, q * s > 0) for q in SS]
        for i in range(4): cespuglio(8 + i * 1.6, 0, s * (24 + i * 7), 1.5, '#5cb85c', '#ff7fae', i)
    rot([(0.5, 0), (0.9, 0.7), (0.7, 1.0)], 15.6, 10.8, 0, 10, ORO, 'lucido'); rot([(0.02, 0), (0.42, 0.35), (0.26, 0.95), (0.01, 1.7)], 15.6, 11.7, 0, 8, '#ff9a2a', 'luce')
def m_trinita():
    P_ = g2('#f7cfa4', '#ffe9cc', 0, 18)
    rbox(3, 0, 0, 6, 22, 28, P_, 0.5, 'pietra'); fregio(3, 12.2, 0, 6.2, 1.2, 28); fregio(3, 21.4, 0, 6.4, 1.6, 28.4); rbox(16, 0, 0, 20, 19, 24, '#ffdcb2', 0.5); tetto(16, 19, 0, 20, 24, 5)
    arco(0, 0.8, 0, 4.2, 7.4, '#8a4a2c', 'pietra', MAR, 0.5, 8); finestra(0, 14.4, 0, 4.0, 5.0, None, MAR); timpano(3, 23, 0, 13, 3.8, 6)
    for i in range(5): rbox(-0.8 - i * 0.8, 0, 0, 1.0, 0.95 * (1 - i / 5) + 0.05, 18 - i * 0.2, MAR, 0.1)
    for z in (-12.6, -8.2, -3.8, 3.8, 8.2, 12.6): colonna(-0.35, 0.9, z, 0.55, 11.4, MAR); rbox(-0.25, 13.4, z, 0.9, 8.2, 1.0, MAR, 0.2)
    for s in SS:
        z = s * 10.4; finestra(0, 3.0, z, 2.2, 4.2, None, MAR); finestra(0, 14.6, z, 2.2, 4.2, None, MAR)
        rbox(3, 22.8, z, 6.2, 8.4, 6.2, '#ffe9cc', 0.4); fregio(3, 31, z, 6.4, 1.2, 6.4)
        for a in range(4):
            with at(3, 24.2, z, a * PI / 2): arco(-3.12, 0, 0, 2.4, 5.4, '#7a4630', 'pietra', MAR, 0.35, 6)
        [colonna(3 + a * 3.0, 23.2, z + b * 3.0, 0.4, 7.6, MAR, 8) for a in SS for b in SS]; drum(2.9, 2.2, 3, 32.2, z, '#ffe9cc', 14); dome(3.2, 3.6, 3, 34.2, z, LEA, 14, 4); rot([(0.5, 0), (0.42, 0.9), (0.6, 1.1), (0.02, 1.9)], 3, 37.6, z, 8, MAR); ball(3, 39.8, z, 0.34, ORO, 7, 'lucido', k=4)
        with at(-0.12, 27, z): rot([(0.7, 0), (0.62, 0.4), (0.4, 1.1), (0.1, 1.3)], 0.6, 0, 0, 8, ORO, 'lucido')
        for i in range(3): cespuglio(-3.4, 0, s * (11 + 2.4 * i), 1.15, '#5cb85c', ('#ff6fae', '#ff9ad0', '#ffd23f')[i], i)
        lampione(-4.6, 0, s * 8.8, 4.6, 1)
def m_popolo():
    for i in range(4): rbox(0, 0.45 * i, 0, 13 - 2.0 * i, 0.5, 13 - 2.0 * i, MAR, 0.18)
    obelisco(0, 1.7, 0, 24, 3.0)
    for a in SS:
        for b in SS:
            with at(a * 5.6, 0, b * 5.6, math.atan2(b, -a)):          # leoni con la fontanella
                rbox(0, 0, 0, 3.8, 1.6, 2.2, CRE, 0.25); ball(0.45, 2.35, 0, (1.35, 0.72, 0.75), '#ffe2a8', 10, k=5); ball(-0.95, 3.05, 0, (0.72, 0.85, 0.85), '#f0a84c', 10, k=5); ball(-1.35, 3.10, 0, (0.55, 0.56, 0.55), '#ffe2a8', 10, k=5); ball(-1.83, 2.95, 0, (0.24, 0.20, 0.28), '#fff1d0', 8, k=4); ball(-2.02, 3.05, 0, (0.09, 0.08, 0.11), '#5b3526', 6, k=3)
                for q in SS: ball(-1.80, 3.25, q * 0.22, 0.085, '#3b2420', 6, k=3); ball(-1.05, 3.85, q * 0.45, 0.2, '#ffe2a8', 6, k=3); tubo([(-0.6, 2.1, q * 0.5), (-1.3, 1.75, q * 0.5), (-1.8, 1.72, q * 0.5)], (0.30, 0.24), '#ffe2a8', 7, 2)
                tubo([(-1.9, 2.8, 0), (-2.6, 2.6, 0), (-3.0, 0.7, 0)], (0.12, 0.20), '#c9f7fb', 6, 4, 'acqua'); vasca(-3.0, 0, 0, 1.5, 0.9, n=14, w=0.35)
    for a in range(8): cespuglio(9.8 * math.cos(a * PI / 4 + 0.39), 0, 9.8 * math.sin(a * PI / 4 + 0.39), 1.0, '#5cb85c', ('#ff7fae', '#ffd23f')[a % 2], a)
def m_gemella():
    rbox(9, 0, 0, 16, 14, 17, g2('#f6cf98', '#ffe6bd', 0, 12), 0.5); fregio(9, 13.6, 0, 16.4, 1.7, 17.4); [colonna(-1.6, 1.2, z, 0.62, 10, MAR) for z in (-5.4, -1.9, 1.9, 5.4)]
    for i in range(3): rbox(-2.0 - i * 0.9, 0, 0, 5 - i, 1.2 - 0.4 * i, 14 - i, MAR, 0.12)
    fregio(-0.2, 11.2, 0, 4.4, 1.6, 13.2); timpano(-0.2, 12.9, 0, 13, 3.4, 4.0); arco(0.95, 1.2, 0, 3.4, 6.6, '#8a4a2c', 'pietra', MAR, 0.4, 8); [finestra(0.95, 3, s * 6.4, 2, 4, None, MAR) for s in SS]
    drum(6.6, 5.4, 9, 15.2, 0, '#ffe6bd', 24, 0.3)
    for i in range(12):
        a = 2 * PI * i / 12
        with at(9, 16.0, 0, a): arco(-6.62, 0, 0, 1.5, 3.4, GLA, 'finestra', MAR, 0.22, 5)
        colonna(9 + 6.9 * math.cos(a + 0.26), 15.4, 6.9 * math.sin(a + 0.26), 0.34, 5.0, MAR, 7)
    rot([(7.4, 0), (7.4, 0.6), (6.9, 1.0)], 9, 20.4, 0, 24, MAR); dome(6.9, 7.4, 9, 21.2, 0, LEA, 24, 6)
    for i in range(12): a = 2 * PI * i / 12; tubo([(9 + 6.95 * math.cos(f) * math.cos(a), 21.2 + 7.45 * math.sin(f), 6.95 * math.cos(f) * math.sin(a)) for f in (0, 0.4, 0.8, 1.2, 1.5)], 0.17, '#c9eaf0', 4, 1)
    rot([(1.3, 0), (1.2, 2.2), (1.5, 2.5), (0.9, 3.4), (0.05, 4.4)], 9, 28.3, 0, 10, MAR); ball(9, 33, 0, 0.45, ORO, 8, 'lucido', k=4)
    [statua(-0.6, 16.6 if z == 0 else 13.2, z, 0.95, MAR) for z in (-6.3, 0, 6.3)]
def m_navona():
    X = 18; rbox(X, -0.35, 0, 31, 0.45, 122, '#f2d3a0', 0.2)
    for r, c in ((1.0, '#fbe6bd'), (0.93, '#e9bd84')): rot([(0.01, 0.0), (14.4 * r, 0), (14.6 * r, -0.05)], X, 0.12 + 0.02 * (1 - r) * 10, 0, 40, c, sz=4.05)
    vasca(X, 0.1, 0, 9, 1.4, 1, 1.45)
    R_ = random.Random(7)
    for i in range(12): a = 2 * PI * i / 12; ball(X + 3.0 * math.cos(a), 1.3 + 0.8 * (i % 2), 4.2 * math.sin(a), (2.0, 1.7, 2.1), ('#e8c795', '#f6dfb4')[i % 2], 8, k=4)
    ball(X, 3.0, 0, (3.0, 2.4, 3.8), '#f3d7a6', 10, k=5); obelisco(X, 4.6, 0, 16, 2.0)
    for dx, dz, c in ((-4.4, -5.0, 1), (4.4, -5.0, 0), (-4.4, 5.0, 1), (4.4, 5.0, 0)): statua(X + dx, 2.0, dz, 1.35, MAR, math.atan2(dz, -dx), c); tubo([(X + dx * 0.8, 3.0, dz * 0.8), (X + dx * 1.25, 3.0, dz * 1.2), (X + dx * 1.45, 1.2, dz * 1.4)], (0.16, 0.26), '#d3f9fc', 6, 3, 'acqua')
    for s in SS:
        z = s * 42; vasca(X, 0.1, z, 6.2, 1.1, 1, 1.15); rot([(1.5, 0), (0.7, 0.8), (0.6, 2.0), (2.3, 2.7), (2.5, 3.0), (0.4, 2.95)], X, 0.6, z, 14, CRE); statua(X, 3.5, z, 1.25, MAR, 0, 1); zampillo(X, 1.0, z, 2.6, 0.14, 6, 3.6)
        for q in range(4): a = q * PI / 2 + 0.78; ball(X + 4.0 * math.cos(a), 1.1, z + 4.4 * math.sin(a), (0.7, 0.45, 0.7), '#8fe0d0', 8, k=4)
    for z in (-56, -28, -15, 15, 28, 56):
        for dx in (-12.5, 11): lampione(X + dx, 0.1, z, 5.0, 1)
    for z in (-50, -34, 34, 50): cespuglio(X - 11, 0.1, z, 1.2, '#5cb85c', '#ff7fae', z)
    CX = 40; rows = [[V(CX + 3.2 * math.cos(z / 13 * PI / 2) - 1.5, y, z) for z in [-13 + 26 * i / 12 for i in range(13)]] for y in (0, 20)]; grid2(rows, [[V(-1, 0, -math.sin(z / 13 * PI / 2) * 0.35).normalized() for z in [-13 + 26 * i / 12 for i in range(13)]]] * 2, g2('#ffd9a0', '#fff0d0', 0, 16), 'pietra', False)
    rbox(CX + 8, 0, 0, 13, 20, 27, '#ffe6bd', 0.5); fregio(CX + 6.6, 19.8, 0, 14.6, 1.8, 27.4); [colonna(CX + 1.2 - 2.4 * (abs(z) / 13) ** 2, 1.6, z, 0.72, 16.6, MAR) for z in (-10.5, -7, -3.6, 3.6, 7, 10.5)]
    for i in range(4): rbox(CX - 1.2 - i * 1.0, 0, 0, 3.0, 1.6 - 0.4 * i, 20, MAR, 0.12)
    arco(CX + 1.4, 1.6, 0, 3.8, 7.4, '#8a4a2c', 'pietra', MAR, 0.45, 8); timpano(CX + 1.2, 21.4, 0, 12, 3.8, 3.4); [finestra(CX + 0.6, 11.4, z, 2.0, 4.2, None, MAR) for z in (-5.2, 0, 5.2)]
    drum(7.4, 6.6, CX + 9, 21.4, 0, '#fff0d0', 24, 0.3)
    for i in range(12):
        a = 2 * PI * i / 12
        with at(CX + 9, 22.4, 0, a): arco(-7.42, 0, 0, 1.6, 4.2, GLA, 'finestra', MAR, 0.25, 5)
        colonna(CX + 9 + 7.8 * math.cos(a + 0.26), 21.6, 7.8 * math.sin(a + 0.26), 0.36, 6.2, MAR, 7)
        tubo([(CX + 9 + 7.65 * math.cos(f) * math.cos(a), 28.8 + 9 * math.sin(f), 7.65 * math.cos(f) * math.sin(a)) for f in (0, 0.4, 0.8, 1.2, 1.5)], 0.18, '#c9eaf0', 4, 1)
    rot([(8.2, 0), (8.2, 0.6), (7.6, 1.0)], CX + 9, 27.9, 0, 24, MAR); dome(7.6, 8.9, CX + 9, 28.8, 0, LEA, 24, 6); rot([(1.4, 0), (1.2, 2.4), (1.5, 2.8), (0.9, 3.7), (0.05, 5)], CX + 9, 37.4, 0, 10, MAR); ball(CX + 9, 42.8, 0, 0.5, ORO, 8, 'lucido', k=4)
    for s in SS:
        z = s * 17; rbox(CX + 5, 0, z, 7.4, 22, 7.4, '#ffe6bd', 0.45); fregio(CX + 5, 21.6, z, 7.6, 1.4, 7.6); rbox(CX + 5, 23, z, 5.8, 7.4, 5.8, '#fff0d0', 0.4); fregio(CX + 5, 30, z, 6.0, 1.2, 6.0); finestra(CX + 1.3, 3, z, 2, 4.4, None, MAR); finestra(CX + 1.3, 12, z, 2, 4.4, None, MAR)
        for a in range(4):
            with at(CX + 5, 24.2, z, a * PI / 2): arco(-2.92, 0, 0, 2.2, 5.0, '#7a4630', 'pietra', MAR, 0.3, 6)
        rot([(2.7, 0), (2.5, 1.2), (1.5, 2.6), (1.2, 3.8), (0.4, 5.0), (0.05, 6)], CX + 5, 31.2, z, 12, LEA); ball(CX + 5, 37.4, z, 0.35, ORO, 7, 'lucido', k=4)
def m_pantheon():
    G_ = '#f3d3a0'
    for i in range(4): rbox(5.4 + i * 0.5, 0, 0, 14 - i, 0.55 * (i + 1), 38 - i * 0.8, MAR, 0.15)
    for i in range(8): colonna(2.4, 2.2, -15.4 + i * 4.4, 0.92, 12.6, '#ffe4bd', 12)
    for z in (-15.4, -6.6, 6.6, 15.4): colonna(7.2, 2.2, z, 0.92, 12.6, '#ffe4bd')
    fregio(6.4, 14.8, 0, 11, 2.8, 34.6); timpano(6.6, 17.6, 0, 35, 7.6, 10.4); [rbox(0.75, 15.35, -9 + 2 * i, 0.16, 0.9, 1.2, '#c98f4c', 0.06) for i in range(10)]
    with at(1.35, 19.8, 0, 0, 1, 0, PI / 2): rot([(0.01, 0.2), (1.2, 0.25), (1.6, 0.5), (1.9, 0.3), (2.0, 0)], 0, 0, 0, 16, ORO, 'lucido')
    rbox(14, 0, 0, 8, 24, 31, g2('#f0bf84', '#ffe0b0', 0, 20), 0.5); arco(9.9, 2.2, 0, 6, 11, '#7a4630', 'pietra', MAR, 0.6, 10); fregio(14, 23.4, 0, 8.4, 1.4, 31.4)
    rot([(22.2, 0), (22.2, 1.4), (21.7, 1.7), (21.7, 8.2), (22.4, 8.6), (22.4, 9.3), (21.7, 9.7), (21.7, 16.2), (22.4, 16.6), (22.4, 17.3), (21.7, 17.7), (21.7, 23.6), (23, 24.2), (23, 25.2), (21.6, 25.6)], 37, 0, 0, 44, lambda x, y, z: hexc(MAR) if math.hypot(x, z) > 21.9 else mix(hexc('#eab077'), hexc('#fbdcae'), smooth(y / 20)), sharp=0.6)
    for i in range(18):
        a = 2 * PI * (i + 0.5) / 18
        if math.cos(a) < -0.6: continue
        with at(37, 10.2, 0, PI - a): arco(-21.75, 0, 0, 3.6, 5.6, '#d9945c', 'pietra', MAR, 0.4, 6)
    rot([(21.4, 0), (21.4, 1.2), (20.0, 1.5), (20.0, 2.6), (18.6, 2.9), (18.6, 3.9), (17.4, 4.3)], 37, 25.2, 0, 44, '#ffe9c4', sharp=0.6); dome(17.8, 12.4, 37, 28.6, 0, '#a5cdd6', 40, 7); rot([(3.6, 0), (3.8, 0.5), (3.2, 0.7), (2.9, 0.1)], 37, 40.5, 0, 20, MAR); rot([(0.01, 0), (3.0, 0)], 37, 40.75, 0, 20, '#5b7a88')
    for s in SS: lampione(-3, 0, s * 13, 5, 1); [cespuglio(-1.6, 0, s * (17.6 + 2.2 * i), 1.1, '#5cb85c', ('#ff7fae', '#ffd23f')[i % 2], i) for i in range(2)]
    vasca(-9, 0, 0, 4.2, 1.0, n=20); obelisco(-9, 0.6, 0, 6, 0.95)
def m_trevi():
    rbox(10, 0, 0, 18, 26, 54, g2('#ffc98f', '#ffe3b4', 0, 20), 0.6); fregio(10, 25.4, 0, 18.6, 1.8, 54.6); fregio(10, 5.4, 0, 18.3, 1.0, 54.3)
    rbox(0.2, 0, 0, 3.2, 27, 19, '#fff0d2', 0.5); fregio(0.0, 24.6, 0, 3.8, 2.0, 19.8); rbox(0.6, 27.2, 0, 3.4, 5.6, 15, '#fff6e4', 0.5); fregio(0.4, 32.4, 0, 4.2, 1.2, 16); rbox(-1.2, 28.4, 0, 0.5, 3.2, 9, MAR, 0.2)
    for s in SS:
        for i in range(3): z = s * (13.2 + i * 5.4); finestra(0.95, 7.6, z, 2.5, 5.2, None, MAR); finestra(0.95, 16.4, z, 2.4, 4.4, VER if i % 2 else None, MAR, '#ff7fae' if i == 1 else None)
        for z in (10.6, 15.9, 21.3, 26.3): rbox(0.7, 6.4, s * z, 0.9, 18.4, 1.2, MAR, 0.25)
        for z in (3.9, 7.9): colonna(-2.4, 6.0, s * z, 0.92, 18.2, MAR, 12)
        arco(-1.45, 7.2, s * 5.9, 2.4, 6.0, '#c98a5c', 'pietra', MAR, 0.3, 6); statua(-1.8, 7.3, s * 5.9, 1.35, MAR); [statua(-2.0, 27.4, s * z, 1.25, MAR) for z in (3.9, 7.9)]
    arco(-1.45, 6.0, 0, 5.4, 14.6, g2('#8a5234', '#e2a066', 6, 20), 'pietra', MAR, 0.6, 10)
    with at(-1.6, 18.0, 0): [tubo([(0, 0, 0), (-0.5, 1.5 * math.sin(a), 1.5 * math.cos(a)), (-0.1, 2.5 * math.sin(a), 2.5 * math.cos(a))], (0.22, 0.34), '#ffe9c4', 5, 2) for a in (PI * i / 6 for i in range(7))]
    with at(-0.8, 33.8, 0): ball(0, 1.4, 0, (0.8, 1.7, 1.5), ORO, 10, 'lucido', k=5); [tubo([(0, 0.6, s * 1.2), (0, 2.4, s * 2.6), (0, 0.8, s * 3.6)], (0.4, 0.14), MAR, 6, 3) for s in SS]
    R_ = random.Random(9)
    for i in range(34): z = -17 + 34 * i / 33; k = 1 - (abs(z) / 19) ** 2; ball(-2.6 - R_.random() * 5.6 * k, 0.8 + R_.random() * 3.0 * k, z, (1.5 + R_.random() * 1.1, 1.0 + R_.random() * 1.0, 1.5 + R_.random() * 1.0), ('#f6e0b8', '#ffeccb', '#e9c795')[i % 3], 7, k=4)
    ball(-4.8, 4.4, 0, (2.4, 0.9, 2.8), '#fff3dc', 12, k=5); [tubo([(-3.4, 4.6, 0), (-5.6, 5.0, 0.55 * j), (-6.9, 5.6, 1.05 * j)], (0.2, 0.42), '#fffaf0', 5, 2) for j in (-2, -1, 0, 1, 2)]; statua(-4.4, 5.0, 0, 2.5, '#fffdf6', 0, 1)
    for s in SS: cavallo(-9.4, 1.6, s * 4.4, 1.35, '#fffdf6', -s * 0.35); statua(-7.2, 2.2, s * 5.8, 1.15, '#fff6e6', 0, 1); [tubo([(-7.0, 3.6 - 0.5 * i, s * (1.6 + 2.4 * i)), (-8.6, 3.0 - 0.5 * i, s * (1.7 + 2.4 * i)), (-9.6, 0.8, s * (1.8 + 2.4 * i))], lambda t: 0.5 + 0.35 * t, '#d3f9fc', 6, 3, 'acqua', wide=1.6) for i in range(3)]
    P_ = [(-3, -20), (-14, -19.4), (-19.6, -14), (-21.4, -5), (-21.4, 5), (-19.6, 14), (-14, 19.4), (-3, 20)]; tubo([(x, 0.9, z) for x, z in P_], 0.85, MAR, 8, 4); tubo([(x, 0.2, z) for x, z in P_], 1.15, CRE, 6, 3)
    pa = catmull([(x, 0.75, z) for x, z in P_], 3); put([V(-6, 0.78, 0)] + pa, [V(0, 1, 0)] * (len(pa) + 1), [(0, i + 1, i) for i in range(1, len(pa))], lambda x, y, z: mix(hexc('#c4f8f7'), hexc('#2fc4dc'), smooth((-x - 6) / 14)), 'acqua')
    for i in range(16): a = R_.random() * 2 - 1; ball(-12 - R_.random() * 6, 0.82, a * 13, (0.26, 0.06, 0.26), ORO, 7, 'lucido', k=3)
    for s in SS: lampione(-14, 0, s * 23.4, 5, 1); cespuglio(-6, 0, s * 23.2, 1.4, '#5cb85c', '#ff7fae', s)
def m_barcaccia():
    vasca(0, 0, 0, 7.2, 0.9, n=30); R_ = 6
    S_ = [(-4.9, 0.15, 1.9), (-4.2, 1.1, 1.7), (-2.4, 1.9, 1.35), (0, 2.1, 1.25), (2.4, 1.9, 1.35), (4.2, 1.1, 1.7), (4.9, 0.15, 1.9)]; an = [PI * j / 8 for j in range(9)]
    rows = [[V(w * math.cos(a), 0.4 + (h - 0.4) * (1 - math.sin(a) ** 0.8), z) for a in an] for z, w, h in S_]; nor = [[V(math.cos(a), -0.6 * math.sin(a), z / 9).normalized() for a in an] for z, w, h in S_]; grid2(rows, nor, '#ffe6bd', 'pietra', False); grid2(rows, [[-q for q in r] for r in nor], '#f0cf9a', 'pietra', False, True)
    [tubo([(s * w, h, z) for z, w, h in S_], 0.2, MAR, 6, 3) for s in SS]; rot([(0.01, 1.02), (1.6, 1.0)], 0, 0, 0, 14, '#8ff0ee', 'acqua', sz=2.3); rot([(0.6, 0.8), (0.35, 1.4), (0.9, 1.9), (1.0, 2.1), (0.1, 2.0)], 0, 0, 0, 12, MAR); zampillo(0, 1.4, 0, 1.5, 0.10, 6, 1.4)
    for s in SS: ball(0, 1.7, s * 4.9, 0.55, ORO, 8, 'lucido', k=4); tubo([(0, 1.5, s * 5.2), (0, 1.7, s * 6.0), (0, 0.7, s * 6.5)], (0.12, 0.2), '#d3f9fc', 6, 3, 'acqua')
    for i in range(6): a = 2 * PI * i / 6 + 0.5; rot([(0.62, 0), (0.75, 0.75), (0.85, 0.85), (0.7, 0.9)], 8.8 * math.cos(a), 0, 8.8 * math.sin(a), 9, TER); cespuglio(8.8 * math.cos(a), 0.7, 8.8 * math.sin(a), 0.85, '#5cb85c', ('#ff6fae', '#ffd23f', '#ff9ad0')[i % 3], i)
def m_borghese():
    vasca(0, 0, 0, 6.6, 1.1, n=30); rot([(1.5, 0), (0.8, 0.8), (0.6, 2.0), (1.4, 2.6), (3.0, 3.1), (3.2, 3.4), (2.6, 3.35), (0.4, 3.1)], 0, 0.5, 0, 20, CRE); rot([(0.01, 0), (2.7, 0)], 0, 3.82, 0, 20, '#8ff0ee', 'acqua'); rot([(0.5, 0), (0.35, 0.9), (0.8, 1.4), (1.5, 1.7), (1.55, 1.9), (0.2, 1.8)], 0, 3.6, 0, 14, CRE); ball(0, 5.9, 0, (0.45, 0.6, 0.45), ORO, 9, 'lucido', k=5); zampillo(0, 5.4, 0, 1.6, 0.10, 8, 2.0); zampillo(0, 1.0, 0, 3.0, 0.13, 10, 4.4)
    for i in range(8): a = 2 * PI * i / 8; cespuglio(8.6 * math.cos(a), 0, 8.6 * math.sin(a), 1.0, ('#5cb85c', '#7cc85a')[i % 2], ('#ff7fae', '#ffd23f', '#b79cff')[i % 3], i)
def m_carbonara():
    X = 16; rot([(10.8, 0), (10.8, 0.8), (10.2, 1.2), (8.9, 1.5), (8.3, 3.4), (8.7, 5.4), (9.6, 5.9), (9.6, 6.4), (0.1, 6.4)], X, 0, 0, 40, g2('#f0cf9a', MAR, 0, 5), sharp=0.4)
    rot([(5, 6.3), (9.0, 6.6), (11.2, 7.5), (11.6, 7.9), (11.1, 8.0), (8.6, 7.3), (0.1, 7.1)], X, 0, 0, 44, '#fffdf8', 'lucido', sharp=0.2); tubo([(X + 10.4 * math.cos(a), 7.86, 10.4 * math.sin(a)) for a in (2 * PI * i / 44 for i in range(45))], 0.16, '#ff8a4a', 5, 1, 'lucido', cap=False)
    R_ = random.Random(42); dome(7.0, 4.4, X, 7.1, 0, '#f2b93c', 24, 5, m='lucido'); sp = lambda a, f, d=0: (X + math.cos(a) * (7.1 + d) * math.cos(f), 7.2 + (4.5 + d) * math.sin(f), math.sin(a) * (7.1 + d) * math.cos(f))
    for i in range(46):         # spaghetti: anelli morbidi sulla cupola
        a, f = R_.uniform(0, 6.28), R_.uniform(0.05, 1.25); r = R_.uniform(0.22, 0.42) * (1.5 - f * 0.5); n = 12; q = [sp(a + r * 1.3 * math.cos(t) / max(0.35, math.cos(f)), max(-0.05, min(1.5, f + r * math.sin(t))), 0.12 + 0.22 * math.sin(2 * t + i)) for t in (2 * PI * k / n for k in range(n + 1))]; tubo(q, 0.27, ('#ffd968', '#ffe48a', '#ffcf52')[i % 3], 6, 1, 'lucido', cap=False)
    for i in range(20): a, f = R_.uniform(0, 6.28), R_.uniform(0.25, 1.2); x, y, z = sp(a, f, 0.45); ry = R_.uniform(0, 3); rbox(x, y - 0.2, z, 1.35, 0.5, 0.85, '#e2573c', 0.2, 'lucido', ry); rbox(x, y + 0.22, z, 1.3, 0.24, 0.8, '#ffd6bf', 0.1, 'lucido', ry)
    for i in range(34): ball(*sp(R_.uniform(0, 6.28), R_.uniform(0.1, 1.4), 0.42), 0.12, '#4a3428', 5, k=3)
    for i in range(18): x, y, z = sp(R_.uniform(0, 6.28), R_.uniform(0.3, 1.4), 0.45); rbox(x, y, z, 0.6, 0.12, 0.42, '#fffbe6', 0.05, 'lucido', i)
    ball(X - 1.6, 11.9, 1.2, (1.9, 1.25, 1.9), '#ffa726', 18, 'lucido', k=9); ball(X - 2.4, 12.85, 0.7, (0.42, 0.18, 0.42), '#fff0c4', 8, 'lucido', k=4); ball(X - 1.6, 11.3, 1.2, (2.6, 0.7, 2.6), '#fffdf5', 16, 'lucido', k=6)
    with at(X + 2.4, 11.2, -1.6, 0.4, 1, 0.25, -0.38):          # la forchetta che gira
        for t in range(4): tubo([(-0.84 + t * 0.56, 0, 0), (-0.84 + t * 0.56, 2.6, 0.12), (-0.6 + t * 0.4, 3.9, 0)], (0.10, 0.17), '#dfe6f2', 6, 3, 'lucido')
        rbox(0, 3.4, 0, 2.1, 1.3, 0.42, '#dfe6f2', 0.2, 'lucido'); tubo([(0, 4.4, 0), (0, 7.5, 0), (0, 11.5, 0.2), (0, 15.6, 0.1)], lambda t: 0.26 + 0.26 * smooth(t * 1.3 - 0.3), '#dfe6f2', 8, 4, 'lucido', wide=1.5, nrm=(0, 0, 1)); [tubo([(1.7 * math.cos(q) * (1 - 0.04 * t), 0.4 + 0.55 * t + 0.12 * math.sin(q * 2 + t), 1.5 * math.sin(q)) for q in (2 * PI * k / 12 for k in range(13))], 0.32, ('#ffd968', '#ffe48a')[t % 2], 6, 1, 'lucido', cap=False) for t in range(5)]
    rbox(X - 9.6, 2.0, 0, 0.7, 2.8, 9.4, '#fff3dc', 0.3)
    for s in SS: lampione(X - 12, 0, s * 8.5, 5, 1); cespuglio(X - 10.6, 0, s * 5.6, 1.1, '#5cb85c', '#ffd23f', s)

# ================================================================ PALAZZI E ARREDI (y = 0 al piano strada, facciata a x = 0; muri bianchi da tingere)
def palazzo(w, fl, d, kind):
    """w = larghezza, fl = piani sopra il pianterreno, d = profondita'"""
    H = 4.7 + fl * 3.55 + 0.5; W_ = lambda x, y, z: mix(hexc('#d9c4bc'), (1, 1, 1), smooth((y + 1) / 9)); rbox(d / 2, -4, 0, d, H + 4, w, W_, 0.45, 'muro'); k = max(2, int(w / 4.6)); st = w / k; R_ = random.Random(kind * 7 + fl)
    rbox(d / 2 - 0.12, -4, 0, d + 0.24, 4.7, w + 0.06, '#f4ddb8', 0.3); fregio(d / 2 - 0.1, 4.3, 0, d + 0.3, 0.55, w + 0.1)
    AW = [('#ff5a5a', '#fff6e6'), ('#2fb6c9', '#fff6e6'), ('#ffb52e', '#fff6e6'), ('#5cb85c', '#fff6e6'), ('#ff7fae', '#fff6e6')][kind % 5]
    for i in range(k):
        z = -w / 2 + st * (i + 0.5)
        if (i + kind) % 3 == 0 or k == 1: arco(-0.26, 0.05, z, 2.1, 3.7, ('#8a4a2c', '#3f7a5c', '#a8432f')[kind % 3], 'pietra', MAR, 0.3, 8); ball(-0.4, 1.9, z + 0.55, 0.1, ORO, 5, 'lucido', k=3); rbox(-0.5, 0, z, 0.9, 0.2, 2.8, MAR, 0.08)
        else:
            arco(-0.26, 0.6, z, 2.7, 2.7, GLA, 'finestra', MAR, 0.22, 2, False); rbox(-0.32, 0.2, z, 0.36, 0.5, 3.0, MAR, 0.12)
            for j in range(6):         # tenda a righe con il bordo smerlato
                z0, z1 = z - 1.65 + 0.55 * j, z - 1.65 + 0.55 * (j + 1); c = AW[j % 2]; P = [V(-0.25, 3.95, z0), V(-0.25, 3.95, z1), V(-1.05, 3.72, z1), V(-1.05, 3.72, z0), V(-1.75, 3.2, z1), V(-1.75, 3.2, z0), V(-1.8, 2.92, (z0 + z1) / 2)]; put(P, [V(-0.4, 1, 0).normalized()] * 6 + [V(-1, 0.2, 0).normalized()], [(0, 1, 2, 3), (3, 2, 4, 5), (5, 4, 6)], c, 'lucido')
            if i % 2: rot([(0.36, 0), (0.46, 0.6), (0.5, 0.7), (0.36, 0.72)], -0.9, 0, z + st * 0.42, 7, TER); ball(-0.9, 1.05, z + st * 0.42, (0.5, 0.46, 0.5), '#4fae5a', 7, 'foglia', k=4); ball(-1.15, 1.25, z + st * 0.42, 0.16, '#ff7fae', 5, 'foglia', k=3)
    FI = ['#ff5f8a', '#ff4d4d', '#ffd23f', '#ff9ad0', '#ff8a3d']; SH = ['#3f9a6a', '#2f8a9a', '#a8553a', '#4f7ac0', '#5c9a4a'][kind % 5]
    for f in range(fl):
        y = 5.9 + 3.55 * f
        for i in range(k):
            z = -w / 2 + st * (i + 0.5); balc = (f == 0 and (i + kind) % 2 == 0) or (f == 1 and kind == 2 and i == k // 2); finestra(-0.02, y - (0.5 if balc else 0), z, 1.5, 2.3 + (0.5 if balc else 0), SH, MAR, None if balc or (i + f + kind) % 2 else FI[(i + f + kind) % 5], (f + kind) % 2 == 0)
            if balc:
                rbox(-0.55, y - 0.85, z, 1.25, 0.28, 3.0, MAR, 0.1); tubo([(-0.1, y + 0.4, z - 1.42), (-1.1, y + 0.4, z - 1.42), (-1.1, y + 0.4, z + 1.42), (-0.1, y + 0.4, z + 1.42)], 0.07, '#4a5a58', 4, 1, 'lucido'); [tubo([(-1.1, y - 0.6, z - 1.35 + 0.54 * j), (-1.22, y - 0.1, z - 1.35 + 0.54 * j), (-1.1, y + 0.4, z - 1.35 + 0.54 * j)], 0.04, '#4a5a58', 3, 1, 'lucido', cap=False) for j in range(6)]; fioriera(-1.25, y - 0.1, z, 2.2, FI[(i + kind) % 5])
        if kind == 3 and f == 0: tubo([(-0.12, y + 2.7, -w / 2), (-0.12, y + 2.7, w / 2)], 0.13, MAR, 5, 1)
    for s in SS: [rbox(-0.03, 5.0 + j * 1.5, s * (w / 2 - 0.42), 0.3, 1.0, 0.85 + 0.3 * (j % 2), '#fff0d2', 0.1) for j in range(int((H - 5.4) / 1.5))] if kind % 2 == 0 else None
    fregio(d / 2, H - 0.7, 0, d + 0.3, 1.1, w + 0.3)
    if kind == 1:          # terrazza con pergola
        rbox(d / 2, H + 0.1, 0, d - 0.8, 0.5, w - 0.8, '#e9a878', 0.2); [tubo([(1.2 + 3.4 * a, H + 0.4, b * w * 0.32), (1.2 + 3.4 * a, H + 3.2, b * w * 0.32)], 0.12, MAR, 5, 1) for a in (0, 1) for b in SS]; [tubo([(0.7, H + 3.2, -w * 0.32 + w * 0.64 * j / 4), (5.1, H + 3.2, -w * 0.32 + w * 0.64 * j / 4)], 0.1, '#c98a4c', 4, 1) for j in range(5)]
        for i in range(8): ball(1.0 + 3.8 * (i % 2), H + 3.35, -w * 0.32 + w * 0.64 * i / 7, (1.0, 0.55, 1.0), ('#5cb85c', '#ff7fae', '#7cc85a')[i % 3], 7, 'foglia', k=4)
        for i in range(4): cespuglio(0.8, H + 0.5, -w * 0.40 + w * 0.8 * i / 3, 0.75, '#5cb85c', '#ffd23f', i)
    else: tetto(d / 2, H + 0.25, 0, d, w, 2.7 + 0.5 * (kind % 3))
    if kind in (0, 3): rbox(d * 0.55, H + 1.8, w * 0.2, 1.1, 2.4, 1.1, '#f0c493', 0.2); rbox(d * 0.55, H + 4.1, w * 0.2, 1.5, 0.35, 1.5, TER, 0.12)
    if kind == 4:          # altana
        rbox(d * 0.5, H + 0.8, 0, 6, 4.2, 6, '#ffffff', 0.35, 'muro'); tetto(d * 0.5, H + 5.0, 0, 6, 6, 1.7); [arco(d * 0.5 - 3.02, H + 2.4, z, 1.3, 2.2, GLA, 'finestra', MAR, 0.2, 6) for z in (-1.5, 1.5)]
    if kind in (2, 4):          # edera
        for i in range(12): t = i / 11; ball(-0.12, 5.2 + (H - 6) * t, w / 2 - 0.7 - 0.8 * math.sin(i * 1.9) ** 2, (0.35, 0.62, 0.70), ('#4fae5a', '#6cc24a')[i % 2], 6, 'foglia', k=3)
def m_palazzo_a(): palazzo(14.5, 3, 15, 0)
def m_palazzo_b(): palazzo(19, 3, 16, 1)
def m_palazzo_c(): palazzo(23.5, 4, 17, 2)
def m_palazzo_d(): palazzo(18, 4, 16, 3)
def m_palazzo_e(): palazzo(15, 2, 14, 4)
def dietro(w, fl, d, k):          # seconda fila: solo quello che si vede sopra i tetti
    H = 5 + fl * 3.6; rbox(d / 2, -4, 0, d, H + 4, w, '#ffffff', 0.5, 'muro'); fregio(d / 2, H - 0.6, 0, d + 0.3, 1.0, w + 0.3); tetto(d / 2, H + 0.3, 0, d, w, 3.2)
    for f in range(max(0, fl - 3), fl):
        for i in range(k): z = -w / 2 + w / k * (i + 0.5); arco(-0.03, 5.4 + 3.6 * f, z, 1.5, 2.3, GLA, 'finestra', MAR, 0.2, 4); [rbox(-0.1, 5.4 + 3.6 * f, z + s * 1.15, 0.14, 2.0, 0.6, '#3f9a6a', 0.05) for s in SS]
def m_dietro_a(): dietro(17, 5, 15, 4)
def m_dietro_b():
    dietro(20, 4, 16, 4); rbox(9, 19, 5, 5, 9, 5, '#ffffff', 0.35, 'muro'); fregio(9, 27.4, 5, 5.3, 0.9, 5.3); dome(2.7, 2.8, 9, 28.3, 5, LEA, 12, 4); ball(9, 31.5, 5, 0.4, ORO, 6, 'lucido', k=3); [arco(6.48, 22.4, 5, 1.8, 3.6, '#7a4630', 'pietra', MAR, 0.25, 6)]
def quad(x, y, z, w, h, col, m='pietra', dx=0.0): put([V(x, y, z - w / 2), V(x, y, z + w / 2), V(x + dx, y + h, z + w / 2), V(x + dx, y + h, z - w / 2)], [V(-1, 0, 0) if dx == 0 else V(-1, 0.8, 0).normalized()] * 4, [(0, 1, 2, 3)], col, m)
def lontano(w, fl, d, kind):          # lo stesso palazzo visto da lontano: pochi triangoli
    H = 4.7 + fl * 3.55 + 0.5; k = max(2, int(w / 4.6)); st = w / k; SH = ['#3f9a6a', '#2f8a9a', '#a8553a', '#4f7ac0', '#5c9a4a'][kind]; AW = ('#ff5a5a', '#2fb6c9', '#ffb52e', '#5cb85c', '#ff7fae')[kind]
    rbox(d / 2, -4, 0, d, H + 4, w, '#ffffff', 0.45, 'muro'); rbox(d / 2 - 0.12, -4, 0, d + 0.24, 4.7, w + 0.06, '#f4ddb8', 0.3); rbox(d / 2 - 0.1, 4.3, 0, d + 0.9, 0.5, w + 0.6, MAR, 0.2); rbox(d / 2, H - 0.7, 0, d + 0.9, 1.1, w + 0.9, MAR, 0.3)
    for i in range(k):
        z = -w / 2 + st * (i + 0.5)
        if (i + kind) % 3 == 0: quad(-0.3, 0, z, 2.1, 3.5, '#8a4a2c')
        else: quad(-0.3, 0.6, z, 2.7, 2.7, GLA, 'finestra'); quad(-1.75, 3.0, z, 3.3, 0.95, AW, 'pietra', 1.5)
        for f in range(fl): y = 5.9 + 3.55 * f; quad(-0.08, y, z, 1.5, 2.3, GLA, 'finestra'); [quad(-0.14, y, z + q * 1.3, 0.66, 2.1, SH) for q in SS]; rbox(-0.15, y - 0.3, z, 0.5, 0.3, 2.2, MAR, 0.08) if f % 2 == 0 else quad(-0.35, y - 0.25, z, 1.5, 0.5, ('#ff5f8a', '#ff4d4d', '#ffd23f')[(i + kind) % 3])
    if kind == 1: rbox(d / 2, H + 0.1, 0, d - 0.8, 0.5, w - 0.8, '#e9a878', 0.2); [ball(2.6, H + 3.2, -w * 0.3 + w * 0.2 * i, (2.6, 0.7, 1.9), ('#5cb85c', '#ff7fae')[i % 2], 6, 'foglia', k=3) for i in range(4)]
    else:
        h, e = 2.7 + 0.5 * (kind % 3), 0.55; hw, ht, y = w / 2 + e, w / 2 - min(w, d) * 0.36, H + 0.25; A_, B_, C_, D_ = V(-e, y, -hw), V(-e, y, hw), V(d + e, y, hw), V(d + e, y, -hw); R0, R1 = V(d / 2, y + h, -ht), V(d / 2, y + h, ht)
        for f, n, c in (([A_, B_, R1, R0], V(-h, d / 2, 0), '#e2683a'), ([C_, D_, R0, R1], V(h, d / 2, 0), '#d9632f'), ([B_, C_, R1], V(0, 0.8, 0.6), '#d9632f'), ([D_, A_, R0], V(0, 0.8, -0.6), '#d9632f')): put(f, [n.normalized()] * len(f), [tuple(range(len(f)))], c)
    if kind == 4: rbox(d * 0.5, H + 0.8, 0, 6, 4.4, 6, '#ffffff', 0.35, 'muro'); rot([(4.4, 0), (0.05, 2)], d * 0.5, H + 5.0, 0, 4, '#e2683a', a0=PI / 4, a1=PI / 4 + 2 * PI)
def m_palazzo_a_l(): lontano(14.5, 3, 15, 0)
def m_palazzo_b_l(): lontano(19, 3, 16, 1)
def m_palazzo_c_l(): lontano(23.5, 4, 17, 2)
def m_palazzo_d_l(): lontano(18, 4, 16, 3)
def m_palazzo_e_l(): lontano(15, 2, 14, 4)
def m_pino_l(): tubo([(0, -0.6, 0), (0.45, 7.5, 0.1), (0.5, 11, 0.1)], (0.48, 0.30), '#a8663c', 5, 1); [ball(0.45 + 3 * math.cos(i * 1.257) * (i < 5), 11.4 + 0.6 * (i == 5), 3 * math.sin(i * 1.257) * (i < 5), (2.9, 1.15, 2.9), g2('#2c7a45', '#7cc85a', -1.0, 1.1), 7, 'foglia', k=4) for i in range(6)]
def m_pino(): pino(0, 0, 0, 1.0, 11, 0)
def m_cipresso(): cipresso(0, 0, 0)
def m_lampione():          # braccio verso la strada: x- = strada
    rot([(0.42, 0), (0.42, 0.3), (0.24, 0.6), (0.17, 1.1), (0.12, 5.4), (0.2, 5.6), (0.10, 6.0)], 0, 0, 0, 9, '#2f6a58', 'lucido', sharp=0.2); tubo([(0, 5.7, 0), (-0.5, 6.7, 0), (-1.5, 6.9, 0), (-2.1, 6.4, 0)], (0.10, 0.07), '#2f6a58', 6, 4, 'lucido'); tubo([(0, 5.0, 0), (-0.7, 5.3, 0), (-0.9, 6.0, 0), (-0.45, 6.1, 0), (-0.45, 5.7, 0)], (0.06, 0.03), '#2f6a58', 5, 4, 'lucido')
    rot([(0.13, 0), (0.33, 0.14), (0.40, 0.42), (0.28, 0.70), (0.02, 0.76)], -2.1, 5.62, 0, 9, '#fff0c0', 'luce'); rot([(0.44, 0.62), (0.26, 0.84), (0.05, 1.02), (0.01, 1.04)], -2.1, 5.62, 0, 9, '#2f6a58', 'lucido'); fioriera(-0.05, 2.9, 0.0, 1.2, '#ff5f8a')
def m_nasone():          # la fontanella
    rot([(0.52, 0), (0.52, 0.18), (0.36, 0.34), (0.32, 1.2), (0.40, 1.32), (0.36, 1.45), (0.20, 1.68), (0.06, 1.78), (0.01, 1.8)], 0, 0, 0, 10, '#3f7f6a', 'lucido', sharp=0.2); tubo([(-0.28, 1.12, 0), (-0.62, 1.16, 0), (-0.74, 0.92, 0)], (0.08, 0.06), '#d9c08a', 6, 3, 'lucido'); tubo([(-0.74, 0.90, 0), (-0.78, 0.5, 0), (-0.78, 0.12, 0)], (0.05, 0.08), '#c9f7fb', 5, 2, 'acqua'); vasca(-0.75, 0, 0, 0.55, 0.32, n=12, w=0.14)
def m_vaso(): rot([(0.40, 0), (0.55, 0.62), (0.62, 0.70), (0.58, 0.82), (0.44, 0.80)], 0, 0, 0, 10, TER, sharp=0.3); cespuglio(0, 0.62, 0, 0.72, '#4fae5a', '#ff5f8a', 2); [ball(0.45 * math.cos(a), 1.35, 0.45 * math.sin(a), 0.15, '#ff9ad0', 5, 'foglia', k=3) for a in (0.5, 2, 3.6, 5)]
def m_limone(): rot([(0.40, 0), (0.55, 0.62), (0.62, 0.70), (0.58, 0.82), (0.44, 0.80)], 0, 0, 0, 10, TER, sharp=0.3); tubo([(0, 0.7, 0), (0.05, 1.7, 0)], 0.08, '#a8663c', 5, 1); [ball(0.42 * math.cos(a), 2.05 + 0.2 * math.sin(3 * a), 0.42 * math.sin(a), (0.55, 0.50, 0.55), ('#3f9a4a', '#5cb85c')[i % 2], 8, 'foglia', k=4) for i, a in enumerate((0, 1.6, 3.1, 4.7))]; ball(0, 2.5, 0, 0.5, '#5cb85c', 8, 'foglia', k=4); [ball(0.86 * math.cos(a), 1.9 + 0.35 * math.sin(a * 2), 0.86 * math.sin(a), (0.14, 0.18, 0.14), '#ffe03a', 6, 'lucido', k=4) for a in (0.3, 1.4, 2.4, 3.5, 4.4, 5.6)]
def m_vespa():          # lungo z, muso a z+; carrozzeria bianca da tingere
    for z in (-0.62, 0.66):
        with at(0, 0.27, z, 0, 1, 0, PI / 2): rot([(0.14, -0.09), (0.25, -0.09), (0.28, 0), (0.25, 0.09), (0.14, 0.09)], 0, 0, 0, 10, '#3b3344', 'lucido'); rot([(0.01, -0.10), (0.13, -0.08), (0.13, 0.08), (0.01, 0.10)], 0, 0, 0, 8, '#fff6e6', 'lucido')
    ball(0, 0.62, -0.42, (0.30, 0.32, 0.52), '#ffffff', 10, 'muro', k=6); rbox(0, 0.30, 0.18, 0.40, 0.10, 0.62, '#ffffff', 0.04, 'muro'); tubo([(0, 0.32, 0.42), (0, 0.72, 0.52), (0, 1.12, 0.44)], lambda t: 0.10, '#ffffff', 8, 3, 'muro', wide=3.0, nrm=(0, 0, 1)); ball(0, 0.42, 0.67, (0.12, 0.17, 0.30), '#ffffff', 8, 'muro', k=5); rbox(0, 0.92, -0.35, 0.36, 0.14, 0.78, '#8a4a2c', 0.06, 'lucido'); tubo([(-0.36, 1.22, 0.36), (0, 1.18, 0.44), (0.36, 1.22, 0.36)], 0.035, '#5b6472', 5, 3, 'lucido'); ball(0, 1.18, 0.50, (0.12, 0.12, 0.10), '#fff0c0', 8, 'luce', k=4); [ball(s * 0.36, 1.42, 0.38, (0.08, 0.08, 0.025), '#dfe6f2', 7, 'lucido', k=4) for s in SS]; [tubo([(s * 0.30, 1.21, 0.37), (s * 0.36, 1.40, 0.38)], 0.018, '#5b6472', 4, 1, 'lucido') for s in SS]
def m_tavolino():
    rot([(0.30, 0), (0.05, 0.06), (0.05, 0.70), (0.50, 0.72), (0.52, 0.76), (0.01, 0.78)], 0, 0, 0, 12, MAR, sharp=0.2); tubo([(0, 0.7, 0), (0, 2.5, 0)], 0.04, '#c98a4c', 5, 1); n = 8
    for i in range(n): a0, a1 = 2 * PI * i / n, 2 * PI * (i + 1) / n; q = lambda a, r, y: V(r * math.cos(a), y, r * math.sin(a)); am = (a0 + a1) / 2; put([V(0, 2.85, 0), q(a0, 0.85, 2.62), q(a1, 0.85, 2.62), q(a0, 1.5, 2.25), q(a1, 1.5, 2.25), q(am, 1.52, 2.02)], [V(0, 1, 0)] + [q(a, 0.6, 1).normalized() for a in (a0, a1, a0, a1)] + [q(am, 1, 0.2).normalized()], [(0, 2, 1), (1, 2, 4, 3), (3, 4, 5)], ('#ff5a5a', '#fff6e6')[i % 2], 'lucido'); put([V(0, 2.6, 0), q(a0, 1.5, 2.24), q(a1, 1.5, 2.24)], [V(0, -1, 0)] * 3, [(0, 1, 2)], '#f3c9a0')
    for s in SS: rbox(0, 0.42, s * 0.95, 0.46, 0.08, 0.46, '#3f9a6a', 0.04); [tubo([(a * 0.18, 0, s * 0.95 + b * 0.18), (a * 0.18, 0.44, s * 0.95 + b * 0.18)], 0.025, '#3f9a6a', 4, 1, cap=False) for a in SS for b in SS]; tubo([(-0.2, 0.45, s * 1.16), (-0.2, 0.95, s * 1.22), (0.2, 0.95, s * 1.22), (0.2, 0.45, s * 1.16)], 0.03, '#3f9a6a', 4, 2)
    rot([(0.08, 0), (0.10, 0.12), (0.03, 0.02)], 0.2, 0.78, 0.1, 6, '#fffdf8', 'lucido'); ball(-0.18, 0.92, -0.1, 0.13, '#ff8a3d', 6, 'lucido', k=4)
def m_bancarella():
    rbox(0, 0.1, 0, 2.0, 1.0, 3.6, '#d9985c', 0.15); rbox(-0.15, 1.05, 0, 2.3, 0.14, 3.8, '#f0c07c', 0.06); [tubo([(a * 0.95, 0, b * 1.7), (a * 0.95, 2.75 + 0.35 * (a > 0), b * 1.7)], 0.07, '#fff6e6', 5, 1) for a in SS for b in SS]
    for j in range(7): z0, z1 = -2.0 + 4 * j / 7, -2.0 + 4 * (j + 1) / 7; c = ('#ff5a5a', '#fff6e6')[j % 2]; put([V(1.3, 3.3, z0), V(1.3, 3.3, z1), V(0, 3.25, z1), V(0, 3.25, z0), V(-1.5, 2.7, z1), V(-1.5, 2.7, z0), V(-1.55, 2.38, (z0 + z1) / 2)], [V(0, 1, 0)] * 2 + [V(-0.2, 1, 0).normalized()] * 2 + [V(-0.5, 1, 0).normalized()] * 2 + [V(-1, 0.2, 0).normalized()], [(0, 1, 2, 3), (3, 2, 4, 5), (5, 4, 6)], c, 'lucido'); put([V(1.3, 3.27, z0), V(1.3, 3.27, z1), V(-1.5, 2.67, z1), V(-1.5, 2.67, z0)], [V(0, -1, 0)] * 4, [(3, 2, 1, 0)], '#f3c9a0')
    for i, c in enumerate(('#ff8a1f', '#ff4040', '#8fd14f', '#ffd93b')): z = -1.35 + 0.9 * i; rbox(-0.35, 1.18, z, 1.3, 0.22, 0.8, '#b9743c', 0.06); [ball(-0.70 + 0.35 * a, 1.46 + 0.06 * ((a + b) % 2), z - 0.2 + 0.4 * b, 0.20, c, 7, 'lucido', k=4) for a in range(3) for b in range(2)]

def flush(name, slot):
    S = bpy.context.scene; col = bpy.data.collections.new('modello_roma_' + name); S.collection.children.link(col); root = bpy.data.objects.new('roma_' + name + '_radice', None); col.objects.link(root); lo, hi = Vector((1e9,) * 3), Vector((-1e9,) * 3); T = 0
    for m, (P, N, F, C_) in BUF.items():
        me = bpy.data.meshes.new(name + '_' + m); me.from_pydata([G(p) for p in P], [], F); ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); ca.data.foreach_set('color', [v for c in C_ for v in (*c, 1)]); me.shade_smooth(); me.normals_split_custom_set_from_vertices([G(n) for n in N]); me.materials.append(MATS[m])
        o = bpy.data.objects.new(name + '_' + m, me); col.objects.link(o); o.parent = root; T += sum(len(f) - 2 for f in F)
        for p in P: q = G(p); lo = Vector(map(min, lo, q)); hi = Vector(map(max, hi, q))
    BUF.clear(); col['triangoli'] = 999999; root.location = (slot, 0, 0); return col, lo + root.location, hi + root.location, T
defs = {k[2:]: f for k, f in list(globals().items()) if k.startswith('m_') and callable(f)}; props = [k for k in defs if k.startswith(('palazzo', 'dietro')) or k in ('pino', 'pino_l', 'cipresso', 'lampione', 'nasone', 'vaso', 'limone', 'vespa', 'tavolino', 'bancarella')]
ids = props if SET == 'arredi' else [k for k in defs if k not in props]; ids = [i for i in ids if not ONLY or i in ONLY]; done = []; X0 = 0
for i in ids:
    defs[i](); c_, lo, hi, T = flush(i, 0); w = hi.x - lo.x; dx = X0 - lo.x; next(o for o in c_.objects if o.type == 'EMPTY').location.x = dx; lo.x += dx; hi.x += dx; X0 = hi.x + 12; done.append((i, c_, lo, hi)); print('RISULTATO', i, T, 'triangoli', flush=True)
S = bpy.context.scene; bpy.context.view_layer.update(); c, r, cam = studio(done[0][2], done[0][3], '#8fd0f5', '#f2d3a0'); S.eevee.taa_render_samples = 16; S.eevee.use_raytracing = False; st = bpy.data.collections['Studio']; bpy.data.objects['Fondale'].hide_render = True
L0 = {o.name: (o.location.copy(), o.data.energy, o.data.size) for o in st.objects if o.type == 'LIGHT'}; cam.data.clip_end = 5000; bpy.data.worlds['Cielo'].node_tree.nodes
for i, c_, lo, hi in done:
    for j, d_, _, _ in done: d_.hide_render = j != i
    c1 = (lo + hi) / 2; r1 = (hi - lo).length / 2; k = r1 / r
    for n, (p, e, s) in L0.items(): o = bpy.data.objects[n]; o.location = c1 + (p - c) * k; o.data.energy = e * k * k; o.data.size = s * k
    shot(cam, c1, (-1, -0.55 if i != 'arco' else -2.4, 0.42), r1 * 3.6, os.path.join(IMG, 'roma_' + i + '.png'), (640, 480))
for _, d_, _, _ in done: d_.hide_render = False
save(OUT)
