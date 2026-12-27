# I tre kart nuovi: torta, luna, glitter (eseguito dentro kart.py: usa colour, loft, tube, seats, V, sweep, ell...).
# Ogni funzione restituisce P (vernice scelta in officina), T (colori propri), M (cromature), GL (vetro); X = pezzi speciali.
SS = (-1, 1)
def E(c, r, col=None, rot=(0, 0, 0), seg=24): o = ell('e', c, r, None, rot, seg); return colour(o, col) if col else o
def outline(hx, hz, n=3.2, k=96): return [(hx * math.copysign(abs(math.cos(a)) ** (2 / n), math.cos(a)), hz * math.copysign(abs(math.sin(a)) ** (2 / n), math.sin(a))) for a in (2 * math.pi * i / k for i in range(k))]
def tier(cz, hx, hz, y0, y1, col, n=3.2, bev=0.05):
    """piano di torta con i bordi arrotondati"""
    O = outline(hx, hz, n); H = y1 - y0; prof = [(0.001, 0), (0.9, 0), (0.975, bev * 0.35), (1, bev)] + [(1 + 0.012 * math.sin(i * 1.7), bev + (H - 2 * bev) * i / 14) for i in range(15)] + [(1, H - bev), (0.975, H - bev * 0.35), (0.9, H), (0.001, H)]
    return colour(mesh('piano', *grid([[V(x * k, y0 + y, cz + z * k) for x, z in O] for k, y in prof])), col)
def icing(cz, hx, hz, y, col, n=3.2, drop=0.10, seed=0.0, th=0.045):
    """glassa che cola: copertura lucida con gocce di lunghezza diversa"""
    O = outline(hx, hz, n, 180); rows = []; L = []
    for i in range(len(O)):
        a = 2 * math.pi * i / len(O); w = 0.5 + 0.5 * math.sin(a * 17 + 1.3 * math.sin(3 * a + seed)); L.append(drop * (0.35 + 1.05 * w ** 1.6 * (0.6 + 0.4 * math.sin(5 * a + seed))))
    for k, dy, out_ in ((0.001, th, 0), (0.6, th, 0), (0.9, th * 0.95, 0), (0.985, th * 0.55, 0.012), (1.0, 0, 0.022)): rows.append([V(x * k + (out_ if x > 0 else -out_), y + dy, cz + z * k + (out_ if z > 0 else -out_)) for x, z in O])
    for t, o_ in ((0.35, 0.026), (0.7, 0.03), (0.92, 0.024), (1.0, 0.004)): rows.append([V(x + math.copysign(o_, x) * min(1, abs(x) / hx * 1.4), y - l * t, cz + z + math.copysign(o_, z) * min(1, abs(z) / hz * 1.4)) for (x, z), l in zip(O, L)])
    o = mesh('glassa', *grid(rows)); return colour(o, col) if col else o
def cream(c, r=0.085, col='#fffaf0', h=1.35):
    """ciuffo di panna a spirale"""
    pts = [V(c[0] + math.cos(a) * r * 0.55 * (1 - t), c[1] + r * h * t, c[2] + math.sin(a) * r * 0.55 * (1 - t)) for t, a in ((i / 22, i / 22 * 2 * math.pi * 2.6) for i in range(23))]
    return colour(sweep('panna', pts, lambda t: r * (0.52 * (1 - t) ** 0.8 + 0.05), None, 1.0, None, 10, 2), col)
def berry(c, r=0.1, tilt=(0, 0, 0)):
    """fragola con semini e fogliolina"""
    from mathutils import Euler
    R = Euler(tilt).to_matrix(); c = V(*c); red = lambda x, y, z: '#ff2b45' if y < c.y + r * 0.7 else '#ff6a6a'; out_ = []
    o = lathe('fragola', [(0.001, -r * 1.05), (r * 0.42, -r * 0.8), (r * 0.82, -r * 0.1), (r * 0.94, r * 0.42), (r * 0.72, r * 0.82), (0.001, r * 0.92)], n=26, soft=4); o.data.transform(R.to_4x4()); o.data.transform(Matrix.Translation(G(c))); out_.append(colour(o, red))
    for k, (h, rr) in enumerate(((-0.45, 0.72), (0.0, 0.93), (0.42, 0.98))):
        for i in range(7): a = 2 * math.pi * (i + k * 0.5) / 7; p = c + V(math.cos(a) * r * rr, h * r, math.sin(a) * r * rr); out_.append(E(p, (r * 0.05, r * 0.085, r * 0.05), '#ffe27a', seg=8))
    for i in range(5): a = 2 * math.pi * i / 5; out_.append(colour(sweep('foglia', [c + V(0, r * 0.95, 0), c + V(math.cos(a) * r * 0.45, r * 1.06, math.sin(a) * r * 0.45), c + V(math.cos(a) * r * 0.85, r * 0.86, math.sin(a) * r * 0.85)], lambda t: r * 0.05 + r * 0.17 * math.sin(math.pi * (0.1 + 0.8 * t)), None, 1.0, (0, 1, 0), 8, 3), '#35b54a'))
    return out_
def macaron(c, r, axis='z', a='#ffb3cf', b='#fff6e8', d=0.9):
    """due gusci e la crema in mezzo; axis = dove guarda"""
    out_ = []; q = lambda u: (u, 0)
    for s in SS: out_.append((lathe('guscio', [(0.001, s * r * d * 0.62), (r * 0.6, s * r * d * 0.56), (r * 0.95, s * r * d * 0.34), (r * 1.02, s * r * d * 0.2), (r * 0.98, s * r * d * 0.12), (0.001, s * r * d * 0.1)], n=36, soft=4), a))
    out_.append((lathe('crema', [(0.001, -r * d * 0.14), (r * 0.94, -r * d * 0.13), (r * 1.0, 0), (r * 0.94, r * d * 0.13), (0.001, r * d * 0.14)], n=36, soft=4), b)); R = Matrix.Rotation(math.pi / 2, 4, 'X') if axis == 'z' else Matrix.Rotation(math.pi / 2, 4, 'Y')
    for o, _ in out_: o.data.transform(Matrix.Translation(G(c)) @ R)
    return [colour(o, k) for o, k in out_]
def star2(c, r, col, th=0.35, nrm=(0, 0, 1), k=0.52):
    """stellina cicciotta con le punte arrotondate"""
    rows = []; N = 80
    f = lambda a: r * (k + (1 - k) * (0.5 + 0.5 * math.cos(5 * (a - math.pi / 2))) ** 1.5)
    for q, h in ((0.001, 1), (0.45, 0.93), (0.75, 0.72), (0.93, 0.36), (1, 0), (0.93, -0.36), (0.75, -0.72), (0.45, -0.93), (0.001, -1)): rows.append([V(math.cos(a) * f(a) * q, math.sin(a) * f(a) * q, h * r * th) for a in (2 * math.pi * i / N for i in range(N))])
    o = mesh('stella', *grid(rows)); o.data.transform(Matrix.Translation(G(c)) @ Vector((0, -1, 0)).rotation_difference(G(nrm).normalized()).to_matrix().to_4x4()); return colour(o, col) if col else o

def torta():
    P, T, M = [], [], []; SP, CR, JAM = '#eeb568', '#fff6e2', '#ff5470'
    def strati(y0, h):
        def f(x, y, z):
            t = (y - y0) / h % 1.0; n = math.sin(x * 47 + z * 31) * math.sin(y * 71 + x * 19 - z * 23)
            return CR if 0.40 < t < 0.56 else JAM if 0.56 <= t < 0.66 else '#d9963f' if n > 0.72 else '#f7c987' if n < -0.7 else SP
        return f
    T.append(tier(0, 0.80, 2.18, 0.26, 0.64, strati(0.26, 0.38), 3.6))
    T.append(tier(1.42, 0.68, 0.72, 0.60, 0.86, strati(0.58, 0.30), 2.8)); P.append(icing(1.42, 0.68, 0.72, 0.86, None, 2.8, 0.13, 0.7))          # cofano
    T.append(tier(-1.55, 0.74, 0.62, 0.60, 0.98, strati(0.58, 0.40), 2.6)); P.append(icing(-1.55, 0.74, 0.62, 0.98, None, 2.6, 0.17, 2.1))        # secondo piano
    T.append(tier(-1.62, 0.46, 0.42, 1.0, 1.30, strati(0.98, 0.32), 2.2)); T.append(icing(-1.62, 0.46, 0.42, 1.30, '#6b3318', 2.2, 0.13, 4.2))     # terzo piano, cioccolato
    for i, (x, z) in enumerate(outline(0.80, 2.18, 3.6, 34)):       # bordo di panna
        if not (abs(abs(z) - 1.4) < 0.52 and abs(x) > 0.6): T.append(cream((x * 1.01, 0.30, z * 1.005), 0.075, CR, 1.0))
    for (x, z) in outline(0.56, 0.60, 2.8, 14): T.append(cream((x, 0.90, 1.42 + z), 0.07))
    for (x, z) in outline(0.63, 0.52, 2.6, 16):
        if z < 0.33: T.append(cream((x, 1.02, -1.55 + z), 0.068))
    for a in range(9): q = 2 * math.pi * a / 9; T.append(cream((0.33 * math.cos(q), 1.335, -1.62 + 0.29 * math.sin(q)), 0.06))
    for c, r, t in (((0, 0.985, 1.42), 0.125, (0.25, 0, 0)), ((-0.24, 0.965, 1.30), 0.095, (0, 0.3, 0.3)), ((0.24, 0.965, 1.30), 0.095, (0, -0.3, -0.3)), ((0, 1.46, -1.62), 0.13, (0.1, 0, 0)), ((-0.60, 1.09, -1.28), 0.085, (0, 0, 0.3)), ((0.60, 1.09, -1.28), 0.085, (0, 0, -0.3))): T.extend(berry(c, r, t))
    for i, (x, z, h) in enumerate(((-0.22, -1.52, 0.30), (0.22, -1.52, 0.30), (-0.17, -1.82, 0.34), (0.17, -1.82, 0.34))):       # candeline
        c = ('#6fd3ff', '#ffd23f', '#a78bff', '#7be0a2')[i]; T.append(colour(sweep('candela', [(x, 1.33, z), (x, 1.33 + h, z)], 0.028, None, 1, None, 14, 20), lambda X, Y, Z, x=x, z=z, c=c: '#ffffff' if math.sin(Y * 62 + math.atan2(Z - z, X - x)) > 0.1 else c))
        T.append(colour(tube([(x, 1.33 + h, z), (x, 1.37 + h, z)], 0.006), '#3b2a22')); X.append((lathe('fiamma', [(0.001, 0), (0.026, 0.03), (0.022, 0.07), (0.001, 0.125)], c=(x, 1.355 + h, z), n=16, soft=4), 'fiamma', mat('fiamma', '#ffb52e', 0.5, 0, emit=1.6)))
    rr = __import__('random').Random(4); PC = ('#ff5a7a', '#ffd23f', '#5fd9d2', '#8f7bff', '#ffffff', '#7be05a')      # zuccherini
    for i in range(80):
        up = i < 38; a = rr.uniform(0, 6.28); q = rr.uniform(0.1, 0.86) ** 0.5; cz, hx, hz, y = (1.42, 0.68, 0.72, 0.905) if up else (-1.55, 0.74, 0.62, 1.025); x, z = hx * q * 0.86 * math.cos(a), cz + hz * q * 0.86 * math.sin(a); b = rr.uniform(0, 3.14); d = V(math.cos(b), 0, math.sin(b)) * 0.022
        T.append(colour(sweep('z', [V(x, y, z) - d, V(x, y, z) + d], 0.0085, None, 1, (0, 1, 0), 6, 1), PC[i % 6]))
    for s in SS:
        T += macaron((s * 0.44, 0.74, 2.12), 0.145, 'z', ('#ff9cc2', '#b7a2ff')[s > 0], '#fff6e8'); X.append((ell('luce', (s * 0.44, 0.74, 2.215), (0.088, 0.088, 0.035)), 'luce', mat('luce_calda', '#fff3c4', 0.2, 0, emit=1.2)))
        T += macaron((s * 0.40, 0.56, -2.16), 0.10, 'z', '#ff4d5e', '#ffd9de')
        T.append(colour(sweep('cialda', [(s * 0.27, 0.38, -1.95), (s * 0.27, 0.40, -2.42)], 0.075, None, 1, None, 18, 24), lambda X_, Y, Z, s=s: '#a5642c' if math.sin(Z * 46 + 2 * math.atan2(Y - 0.39, X_ - s * 0.27)) > 0.35 else '#e8ae62'))      # scarichi: cialde arrotolate
        T.append(colour(ell('buco', (s * 0.27, 0.40, -2.415), (0.05, 0.05, 0.03)), '#4a2412'))
        for wz in (1.4, -1.4):         # parafanghi di glassa con zuccherini e orlo di panna
            P.append(loft([(wz + 0.66, 0.60, 0.03, 0.03, 2.1, 2.4), (wz + 0.5, 0.72, 0.17, 0.11, 2.1, 2.4), (wz + 0.15, 0.83, 0.23, 0.14, 2.1, 2.4), (wz - 0.25, 0.82, 0.22, 0.13, 2.1, 2.4), (wz - 0.55, 0.71, 0.15, 0.09, 2.1, 2.4), (wz - 0.70, 0.60, 0.03, 0.03, 2.1, 2.4)], NC=28, xc=s * 0.86))
            FB = bvh(P[-1])
            for k in range(7):
                h, nm, *_ = FB.ray_cast(G((s * (0.86 + 0.13 * math.cos(k * 2.1)), 2, wz - 0.05 + (-1.0 + 0.33 * k) * 0.45)), G((0, -1, 0)))
                if h: T.append(E((h.x, h.z, -h.y), (0.024, 0.014, 0.024), PC[k % 6], seg=10))
        T.append(colour(sweep('bastoncino', [(s * 0.62, 1.0, -1.95), (s * 0.64, 1.42, -2.02), (s * 0.64, 1.55, -2.05)], 0.036, None, 1, None, 14, 12), lambda X_, Y, Z, s=s: '#ff4d6a' if math.sin(Y * 40 + math.atan2(Z + 2, X_ - s * 0.64)) > 0 else '#fff8f0'))
    T.append(colour(box((0, 1.60, -2.05), (1.72, 0.075, 0.44), 0.025), '#5a2a14'))      # alettone: tavoletta di cioccolato
    for i in range(6):
        for j in range(2): T.append(colour(box((-0.70 + 0.28 * i, 1.645, -2.15 + 0.2 * j), (0.235, 0.045, 0.165), 0.02), '#7a3d1d'))
    seats(T, '#ff9cc2', '#ffc0d8'); N['column'](T); T.append(colour(box((0, 0.80, 0.68), (1.2, 0.17, 0.24), 0.05), '#6b3318'))
    for x in (-0.3, 0, 0.3): T.append(cream((x, 0.885, 0.68), 0.05))
    return P, T, M, []

def luna():
    P, T, M = [], [], []; import random; rr = random.Random(11)
    Q = [(1.60, 2.42), (1.22, 2.46), (0.90, 2.24), (0.66, 1.78), (0.50, 1.1), (0.45, 0.2), (0.46, -0.7), (0.56, -1.4), (0.80, -1.98), (1.16, -2.36), (1.62, -2.46), (1.98, -2.26)]      # dorso della falce, dalla punta davanti a quella dietro
    th = [0.02, 0.10, 0.17, 0.215, 0.215, 0.19, 0.19, 0.225, 0.235, 0.18, 0.10, 0.02]; wd = [0.02, 0.17, 0.40, 0.62, 0.74, 0.79, 0.79, 0.75, 0.64, 0.42, 0.18, 0.02]
    path = catmull([(0, y, z) for y, z in Q], 9); n_ = len(path) - 1; pick = lambda L, t: (lambda q: lerp(L[int(q)], L[min(len(L) - 1, int(q) + 1)], smooth(q % 1)))(t * (len(L) - 1)); rows = []
    for i, p in enumerate(path):
        d = (path[min(n_, i + 1)] - path[max(0, i - 1)]).normalized(); N_ = V(0, d.z, -d.y); N_ = N_ if N_.y > 0 or abs(d.z) < 0.3 else -N_; a_, b_ = pick(wd, i / n_), pick(th, i / n_)
        N_ = V(0, -d.z, d.y); rows.append([p + V(a_ * math.copysign(abs(math.cos(a)) ** 0.82, math.cos(a)), 0, 0) + N_ * (b_ * math.copysign(abs(math.sin(a)) ** 0.82, math.sin(a))) for a in (2 * math.pi * j / 88 for j in range(88))])
    body = mesh('falce', *grid(rows)); BV = bvh(body); CRAT = []
    for _ in range(400):         # crateri sparsi sulla superficie, non sovrapposti
        p = body.data.vertices[rr.randrange(len(body.data.vertices))]; c = V(p.co.x, p.co.z, -p.co.y); r = rr.uniform(0.07, 0.17)
        if abs(c.z) > 2.2 or (c.y > 0.55 and abs(c.z) < 1.0) or any((c - q).length < (r + s_) * 1.12 for q, s_ in CRAT): continue
        CRAT.append((c, r))
        if len(CRAT) > 30: break
    def dep(p):
        h = 0;
        for c, r in CRAT:
            q = (p - c).length / r
            if q < 1.4: h += r * (0.16 * math.exp(-((q - 1.02) / 0.17) ** 2) - 0.30 * (1 - smooth((q - 0.45) / 0.5)))
        return h
    H = {}
    for v in body.data.vertices: p = V(v.co.x, v.co.z, -v.co.y); H[v.index] = dep(p)
    nn = [v.normal.copy() for v in body.data.vertices]
    for v, n in zip(body.data.vertices, nn): v.co += n * H[v.index]
    body.data.update()
    colour(body, '#f4ecd2'); ca = body.data.color_attributes[0]
    for v in body.data.vertices:
        k = max(0, min(1, -H[v.index] / 0.03)); u = 0.5 + 0.5 * math.sin(v.co.x * 5 + v.co.y * 3.1) * math.sin(v.co.z * 6 + v.co.y * 2); c = mix(mix(hexc('#fff6da'), hexc('#e9e0ee'), u * 0.8), hexc('#8f7fc0'), k * 0.9); ca.data[v.index].color = (*c, 1)
    T.append(body)
    for s in SS:
        T.append(colour(sweep('bordo', [(s * 0.40, 0.93, 0.98), (s * 0.70, 0.82, 0.62), (s * 0.79, 0.74, 0.0), (s * 0.79, 0.76, -0.62), (s * 0.60, 0.98, -1.06)], 0.062, None, 1.2, (0, 1, 0)), '#ffd86a'))      # bordo dorato dell'abitacolo
        for wz in (1.4, -1.4):        # parafanghi notte stellata
            f = loft([(wz + 0.70, 0.58, 0.03, 0.03, 2.1, 2.4), (wz + 0.52, 0.70, 0.18, 0.13, 2.1, 2.4), (wz + 0.15, 0.81, 0.25, 0.17, 2.1, 2.4), (wz - 0.28, 0.80, 0.24, 0.16, 2.1, 2.4), (wz - 0.58, 0.69, 0.16, 0.11, 2.1, 2.4), (wz - 0.74, 0.58, 0.03, 0.03, 2.1, 2.4)], NC=28, xc=s * 0.87); P.append(f); FB = bvh(f)
            for k, (dz, dx, r) in enumerate(((0.28, 0.02, 0.062), (0.02, 0.12, 0.045), (-0.22, -0.02, 0.07), (-0.42, 0.10, 0.04), (0.44, 0.10, 0.04))):
                h, nm, *_ = FB.ray_cast(G((s * (0.87 + dx), 2, wz + dz)), G((0, -1, 0)))
                if h: T.append(star2((h.x, h.z + 0.004, -h.y), r, ('#ffe27a', '#ffffff', '#ffd23f')[k % 3], 0.28, (nm.x, nm.z, -nm.y)))
        X.append((ell('luce', (s * 0.46, 0.72, 2.20), (0.135, 0.135, 0.10)), 'luce', mat('luce_calda', '#fff3c4', 0.2, 0, emit=1.2))); T.append(colour(torus('ghiera', (s * 0.46, 0.72, 2.17), 0.145, 0.145, 0.03, None, (math.pi / 2, 0, 0)), '#ffd86a'))
        T.append(star2((s * 0.40, 0.80, -2.16), 0.10, '#ff5a7a', 0.35, (0, 0.1, -1)))
        M.append(tube([(s * 0.26, 0.42, -1.85), (s * 0.26, 0.42, -2.30)], 0.065)); M.append(torus('bocca', (s * 0.26, 0.42, -2.31), 0.075, 0.075, 0.022, None, (math.pi / 2, 0, 0))); T.append(colour(ell('b', (s * 0.26, 0.42, -2.32), (0.055, 0.055, 0.02)), '#3a2a6a'))
    # il sistema solare gira intorno alla punta della falce
    SUN = V(0, 1.98, -2.02); X.append((ell('sole', SUN, (0.17, 0.17, 0.17)), 'luce', mat('sole', '#ffc23a', 0.4, 0, emit=1.5)))
    for i in range(10): a = 2 * math.pi * i / 10; X.append((sweep('raggio', [SUN + V(math.cos(a) * 0.17, math.sin(a) * 0.17, 0), SUN + V(math.cos(a) * 0.255, math.sin(a) * 0.255, 0)], (0.035, 0.004), None, 1, (0, 0, 1), 10, 3), 'luce', mat('sole', '#ffc23a')))
    band = lambda c, r, cs: (lambda x, y, z: cs[int((((y - c.y) / r + 1) / 2 * 5.99 + 0.25 * math.sin(x * 30))) % len(cs)])
    def planet(name, r, d, cs, ring=None, tilt=0.35, moon=False):
        """pianeta sull'orbita di raggio d: il perno e' il sole"""
        c = SUN + V(d, 0, 0); O = [colour(ell('p', c, (r, r, r), seg=32), band(c, r, cs))]
        if ring:
            for q, k, th_ in ((1.55, ring[0], 0.030), (1.80, ring[1], 0.020)): O.append(colour(torus('anello', c, r * q, r * q, th_, None, (tilt, 0, 0.3), 56, 8), k)); [setattr(v, 'co', v.co) for v in ()]
        if moon: O.append(E(c + V(r * 1.5, r * 0.5, 0), (r * 0.24,) * 3, '#f1ecff', seg=14))
        X.append((N['join'](O, name, 60), name, trim))
    planet('orbita1', 0.085, 0.40, ('#8ff0ff', '#4fc3f0', '#ffffff'), moon=True); planet('orbita2', 0.125, 0.68, ('#ffb27a', '#ff8a5a', '#ffd9a8', '#e86a4a'), ('#ffe6b0', '#ffc86a')); planet('orbita3', 0.105, 0.98, ('#b79cff', '#8f6bff', '#e0d2ff'), ('#9ff0e0', '#d8fff6'), -0.4)
    for r in (0.40, 0.68, 0.98): T.append(colour(torus('orbita', SUN, r, r, 0.0055, None, (0, 0, 0), 72, 6), '#ffe9a8'))
    for s in SS: T.append(colour(tube([(s * 0.42, 0.62, 1.95), (s * 0.46, 0.72, 2.14)], 0.05), '#ffd86a'))
    seats(T, '#4a3aa8', '#6a58d0'); N['column'](T); T.append(colour(box((0, 0.80, 0.70), (1.24, 0.18, 0.24), 0.05), '#2c2470'))
    for x in (-0.38, -0.19, 0): T.append(star2((x, 0.84, 0.575), 0.045, '#ffe27a', 0.3, (0, 0.2, -1)))
    return P, T, M, []

def glitter():
    P, T, M, GL = [], [], [], []
    S_ = [loft([(2.50, 0.40, 0.05, 0.03, 2.2, 2.4), (2.38, 0.43, 0.26, 0.10, 2.2, 2.5), (2.05, 0.50, 0.50, 0.19, 2.2, 2.7), (1.5, 0.58, 0.64, 0.27, 2.2, 3), (0.95, 0.63, 0.72, 0.29, 2.3, 3), (0.64, 0.51, 0.76, 0.17, 3, 3), (-0.86, 0.51, 0.77, 0.17, 3, 3), (-1.08, 0.70, 0.76, 0.33, 2.3, 3), (-1.6, 0.74, 0.68, 0.35, 2.2, 3), (-2.08, 0.70, 0.48, 0.25, 2.2, 2.8), (-2.36, 0.66, 0.18, 0.09, 2.2, 2.6)], NC=44)]
    for s in SS:
        S_.append(loft([(1.0, 0.64, 0.03, 0.04, 2.2, 3), (0.8, 0.66, 0.11, 0.17, 2.2, 3), (-0.9, 0.67, 0.11, 0.18, 2.2, 3), (-1.15, 0.64, 0.03, 0.04, 2.2, 3)], NC=26, xc=s * 0.75))
        for wz, h in ((1.4, 0.0), (-1.4, 0.05)): S_.append(loft([(wz + 0.74, 0.60, 0.03, 0.03, 2.1, 2.4), (wz + 0.55, 0.69, 0.19, 0.16, 2.1, 2.4), (wz + 0.14, 0.78 + h, 0.27, 0.22, 2.1, 2.4), (wz - 0.3, 0.76 + h, 0.25, 0.20, 2.1, 2.4), (wz - 0.62, 0.68, 0.15, 0.11, 2.1, 2.4), (wz - 0.84, 0.64, 0.03, 0.03, 2.1, 2.4)], NC=30, xc=s * 0.88))
        S_.append(sweep('pinna', [(s * 0.52, 0.88, -1.15), (s * 0.60, 1.12, -1.65), (s * 0.68, 1.44, -2.12), (s * 0.72, 1.62, -2.42)], lambda t: 0.028 + 0.055 * (1 - t), None, 3.0, (1, 0, 0)))
        S_.append(ell('sp', (s * 0.92, 1.04, 0.62), (0.12, 0.085, 0.07))); M.append(tube([(s * 0.76, 0.90, 0.66), (s * 0.88, 1.02, 0.63)], 0.022))
        X.append((star2((s * 0.46, 0.66, 2.10), 0.17, None, 0.42, (s * 0.12, 0.25, 1)), 'luce', mat('luce_rosa', '#ffe6f4', 0.15, 0, emit=1.3)))      # fari a stella
        h_ = lambda t: V(16 * math.sin(t) ** 3, 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t), 0) * 0.0088
        rows = [[V(s * 0.42, 0.76, -2.20) + V(p.x * k, p.y * k, -0.05 * d) for p in (h_(2 * math.pi * i / 48) for i in range(48))] for k, d in ((0.001, 1), (0.6, 0.9), (0.9, 0.5), (1, 0), (0.9, -0.5), (0.001, -1))]; X.append((mesh('cuore', *grid(rows)), 'luce', mat('luce_cuore', '#ff2f6e', 0.15, 0.6, emit=0.9)))      # fanali a cuore
        M.append(tube([(s * 0.24, 0.42, -1.9), (s * 0.24, 0.42, -2.36)], 0.07)); M.append(torus('bocca', (s * 0.24, 0.42, -2.37), 0.08, 0.08, 0.022, None, (math.pi / 2, 0, 0))); T.append(colour(ell('b', (s * 0.24, 0.42, -2.38), (0.06, 0.06, 0.02)), '#5a1f6a'))
        P.append(tube([(s * 0.83, 0.36, 0.92), (s * 0.86, 0.33, 0.0), (s * 0.83, 0.36, -0.92)], 0.075))
        for z, r in ((0.45, 0.075), (0.18, 0.11), (-0.14, 0.085), (-0.42, 0.06)): T.append(star2((s * 0.868, 0.68, z), r, ('#fff6ff', '#ffe27a')[r > 0.1], 0.22, (s, 0.06, 0)))
        for k, (y, z) in enumerate(((1.12, -1.80), (1.26, -1.99), (1.40, -2.18))): T.append(E((s * (0.655 + 0.022 * k), y, z), (0.03, 0.03, 0.03), '#ffffff', seg=12))
    P.append(tube([(-0.84, 0.36, 2.02), (-0.5, 0.31, 2.34), (0, 0.29, 2.46), (0.5, 0.31, 2.34), (0.84, 0.36, 2.02)], 0.085)); P.append(tube([(-0.80, 0.36, -2.06), (-0.4, 0.32, -2.26), (0.4, 0.32, -2.26), (0.80, 0.36, -2.06)], 0.085))
    S_.append(loft([(-1.92, 1.50, 0.88, 0.02, 2.4, 2.4), (-2.02, 1.53, 0.92, 0.05, 2.4, 2.4), (-2.22, 1.52, 0.92, 0.045, 2.4, 2.4), (-2.40, 1.55, 0.88, 0.012, 2.4, 2.4)], NC=40))      # alettone
    def grad(x, y, z):
        t = max(0, min(1, (z + 2.5) / 5)); cs = [hexc(c) for c in ('#23c8ff', '#7a5cff', '#d03cf0', '#ff3f9e', '#ff9a4a')]; q = t * 4; i = min(3, int(q)); return mix(mix(cs[i], cs[i + 1], q - i), (1, 1, 1), 0.10 * smooth((y - 0.7) / 0.4))
    o = N['join'](S_, 'brillantini', 60); o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); [setattr(o.data.color_attributes['Col'].data[v.index], 'color', (*grad(v.co.x, v.co.z, -v.co.y), 1)) for v in o.data.vertices]
    m = mat('brillantini', '#ffffff', 0.22, 1.0, metal=0.55, vc=True); m['tinta'] = 'brilla'; X.append((o, '', m))
    gem = lathe('gemma', [(0.001, -0.02), (0.17, 0.0), (0.21, 0.05), (0.13, 0.115), (0.001, 0.125)], c=(0, 0.895, 1.32), n=8, soft=0); gem.data.shade_flat(); X.append((gem, '', mat('gemma', '#7ff4ff', 0.05, 1.0)))
    for i in range(12): a = 2 * math.pi * i / 12; M.append(ell('g', (0.225 * math.cos(a), 0.895 - 0.02 * abs(math.sin(a)), 1.32 + 0.225 * math.sin(a)), (0.026, 0.026, 0.026), seg=12))
    M.append(tube([(-0.68, 0.84, 0.76), (-0.66, 1.18, 0.56), (0.66, 1.18, 0.56), (0.68, 0.84, 0.76)], 0.032)); GL.append(box((0, 1.0, 0.65), (1.3, 0.36, 0.012), 0, rx=-0.45))
    seats(T, '#ff8fd0', '#ffb8e4'); N['column'](T); T.append(colour(box((0, 0.78, 0.64), (1.3, 0.17, 0.24), 0.05), '#6a2f9a'))
    return P, T, M, GL

def wheel_new(name, s, z, R0, W):
    """ruote a tema: biscotto, pianeta con anello, palla da discoteca"""
    c = V(s * 0.95, R0, z); h = W / 2; A = []; f = lambda x: s * x; put = lambda o, k: A.append(colour(o, k))
    if ID == 'torta':
        for q in SS:
            rows = []; ed = lambda a: R0 * (0.965 + 0.035 * abs(math.sin(9 * a)))          # bordo a onde, come un biscotto
            for k, x in ((0.001, 0.50), (0.55, 0.50), (0.88, 0.46), (0.98, 0.36), (1.0, 0.27), (0.97, 0.19), (0.001, 0.18)): rows.append([V(q * h * 2 * x, math.cos(a) * ed(a) * k, math.sin(a) * ed(a) * k) for a in (2 * math.pi * i / 108 for i in range(108))])
            put(mesh('biscotto', *grid(rows)), lambda x, y, z_: '#a9682c' if math.hypot(y, z_) > R0 * 0.93 else '#e2a65a' if math.sin(y * 60 + z_ * 37) * math.sin(z_ * 71) < 0.5 else '#d1924a')
        put(lathe('ripieno', [(R0 * 0.6, -h * 0.42), (R0 * 0.93, -h * 0.40), (R0 * 0.99, 0), (R0 * 0.93, h * 0.40), (R0 * 0.6, h * 0.42)], axis='x', soft=5), '#fff4de')
        for i, (a, r) in enumerate(((0.3, 0.62), (1.5, 0.72), (2.6, 0.55), (3.7, 0.70), (4.8, 0.60), (5.7, 0.74), (0.9, 0.36), (3.0, 0.30), (4.3, 0.34))): put(ell('goccia', (f(h * 0.99), math.cos(a) * R0 * r, math.sin(a) * R0 * r), (0.022, 0.042, 0.042), seg=14), '#4a2010')
        put(ell('mozzo', (f(h * 1.02), 0, 0), (0.05, 0.07, 0.07)), '#ff5470'); put(torus('m', (f(h * 1.0), 0, 0), 0.075, 0.075, 0.02, None, (0, 0, math.pi / 2)), '#fff8ee')
    else:
        lu = ID == 'luna'; put(lathe('gomma', [(R0 * 0.5, -h * 0.72), (R0 * 0.74, -h * 0.98), (R0 * 0.93, -h * 0.86), (R0, -h * 0.4), (R0, h * 0.4), (R0 * 0.93, h * 0.86), (R0 * 0.74, h * 0.98), (R0 * 0.5, h * 0.72)], axis='x', soft=6), '#1b1740' if lu else '#26182e')
        for i in range(16):
            a = 2 * math.pi * i / 16
            for q in SS: b = a + (0.19 if q > 0 else 0); put(ell('t', (q * h * 0.43, math.cos(b) * R0 * 0.985, math.sin(b) * R0 * 0.985), (h * 0.36, 0.02, 0.05), None, (b, 0, 0), 12), '#2c2660' if lu else '#3a2546')
        if lu:
            put(ell('pianeta', (f(h * 0.55), 0, 0), (0.15, R0 * 0.52, R0 * 0.52), seg=36), lambda x, y, z_: ('#ffcf8a', '#ff9f5a', '#ffe2b8', '#f07f4a', '#ffd79a')[int((y / (R0 * 0.52) + 1) * 2.49)]); put(torus('anello', (f(h * 0.98), 0, 0), R0 * 0.68, R0 * 0.68, 0.032, None, (0, 0, math.pi / 2)), '#ffe08a')
            for i in range(5): a = 2 * math.pi * i / 5 + 0.3; put(star2((f(h * 0.98), math.cos(a) * R0 * 0.83, math.sin(a) * R0 * 0.83), 0.034, None, 0.3, (s, 0, 0)), '#fff6c8')
        else:
            put(torus('riga', (f(h * 0.93), 0, 0), R0 * 0.73, R0 * 0.73, 0.02, None, (0, 0, math.pi / 2)), '#ff7ad0'); put(star2((f(h * 0.80), 0, 0), R0 * 0.60, None, 0.30, (s, 0, 0)), '#ffe9ff'); put(lathe('fondo', [(0.001, f(h * 0.4)), (R0 * 0.6, f(h * 0.4)), (R0 * 0.63, f(h * 0.8))], axis='x', soft=3), '#a03ce0'); put(ell('mozzo', (f(h * 1.14), 0, 0), (0.04, 0.06, 0.06)), '#ffd23f')
    o = N['join'](A, name, 55); o.data.materials.clear(); o.data.materials.append(trim); o.location = G(c); return o
