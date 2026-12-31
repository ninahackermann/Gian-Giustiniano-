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

def flat(pts, th=0.02, dome=0.0):
    """sagoma piatta e cicciotta nel piano xy, rivolta verso +z"""
    n = len(pts); cx, cy = sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n
    return mesh('sagoma', *grid([[V(cx + (x - cx) * k, cy + (y - cy) * k, h * th) for x, y in pts] for k, h in ((0.001, 1 + dome), (0.6, 1 + dome * 0.7), (0.93, 1), (1, 0.55), (1, -1), (0.001, -1))]))
def onto(o, c, nrm): o.data.transform(Matrix.Translation(G(c)) @ Vector((0, -1, 0)).rotation_difference(G(nrm).normalized()).to_matrix().to_4x4()); return o
def circ(r, cx=0, cy=0, ry=None, n=40): return [(cx + r * math.cos(2 * math.pi * i / n), cy + (ry or r) * math.sin(2 * math.pi * i / n)) for i in range(n)]
def dense(Q, k=8): return [(lerp(a[0], b[0], t / k), lerp(a[1], b[1], t / k)) for a, b in zip(Q, Q[1:] + Q[:1]) for t in range(k)]
def emblem(T, c, nrm, r, base, ring, shapes):
    """stemma tondo: disco, bordo e sagome (punti, colore, spessore)"""
    T.append(colour(onto(flat(circ(r * 1.1), 0.030), c, nrm), ring)); T.append(colour(onto(flat(circ(r), 0.040), c, nrm), base))
    for pts, col, th in shapes: T.append(colour(onto(flat([(x * r, y * r) for x, y in pts], th), c, nrm), col))
def fenders(P, h=0.0):
    for s in SS:
        for wz, u in ((1.4, 0.0), (-1.4, 0.04)): P.append(loft([(wz + 0.72, 0.60, 0.03, 0.03, 2.1, 2.4), (wz + 0.55, 0.69, 0.18, 0.15, 2.1, 2.4), (wz + 0.15, 0.77 + u + h, 0.25, 0.20, 2.1, 2.4), (wz - 0.3, 0.75 + u + h, 0.24, 0.18, 2.1, 2.4), (wz - 0.62, 0.67, 0.14, 0.10, 2.1, 2.4), (wz - 0.78, 0.61, 0.03, 0.03, 2.1, 2.4)], NC=28, xc=s * 0.88))

def ombra():
    """una manta che scivola silenziosa: ali, codina, periscopio e valigetta a forma di uovo"""
    P, T, M = [], [], []; IV, GO, DK = '#f6ead0', '#ffc93c', '#123238'
    P.append(loft([(2.44, 0.46, 0.34, 0.05, 2.3, 2.6), (2.26, 0.48, 0.64, 0.14, 2.3, 2.6), (1.9, 0.54, 0.76, 0.22, 2.4, 2.8), (1.3, 0.60, 0.78, 0.28, 2.4, 3), (0.86, 0.62, 0.77, 0.27, 2.5, 3), (0.62, 0.50, 0.76, 0.16, 3, 3), (-0.86, 0.50, 0.76, 0.16, 3, 3), (-1.06, 0.66, 0.76, 0.30, 2.5, 3), (-1.6, 0.69, 0.70, 0.30, 2.4, 3), (-2.05, 0.64, 0.54, 0.21, 2.3, 2.8), (-2.34, 0.58, 0.20, 0.07, 2.3, 2.6)], NC=40)); hood = bvh(P[0]); fenders(P)
    for s in SS:
        P.append(loft([(1.0, 0.62, 0.03, 0.04, 2.2, 3), (0.8, 0.64, 0.10, 0.16, 2.2, 3), (-0.9, 0.64, 0.10, 0.17, 2.2, 3), (-1.15, 0.62, 0.03, 0.04, 2.2, 3)], NC=24, xc=s * 0.74))
        P.append(sweep('ala', [(s * 0.55, 0.90, -1.30), (s * 0.86, 1.05, -1.72), (s * 1.06, 1.22, -2.10), (s * 1.14, 1.36, -2.42)], lambda t: 0.012 + 0.050 * (1 - t) ** 0.8, None, 5.2, (0, 1, 0.35), 18)); T.append(E((s * 1.14, 1.365, -2.43), (0.040, 0.030, 0.045), GO))
        T.append(colour(sweep('corno', [(s * 0.36, 0.47, 2.28), (s * 0.44, 0.45, 2.48), (s * 0.34, 0.42, 2.62)], lambda t: 0.075 - 0.035 * t, None, 0.7, (0, 1, 0)), IV)); T.append(colour(tube([(s * 0.80, 0.37, 0.88), (s * 0.84, 0.35, 0.0), (s * 0.80, 0.37, -0.88)], 0.055), IV))
        X.append((ell('luce', (s * 0.50, 0.655, 2.05), (0.185, 0.062, 0.12), None, (0, 0, s * 0.30)), 'luce', mat('luce_calda', '#fff3c4', 0.2, 0, emit=1.2))); T.append(colour(sweep('palpebra', [(s * 0.30, 0.660, 2.16), (s * 0.49, 0.745, 2.12), (s * 0.70, 0.790, 1.98)], 0.030, None, 1.6, (0, 1, 0)), DK))
        X.append((ell('stop', (s * 0.40, 0.70, -2.13), (0.14, 0.045, 0.05), None, (0, 0, s * 0.3)), 'luce', mat('luce_stop', '#ff4f3d', 0.2, 0, emit=0.9))); M.append(tube([(s * 0.24, 0.42, -1.9), (s * 0.24, 0.42, -2.34)], 0.068)); T.append(colour(ell('b', (s * 0.24, 0.42, -2.345), (0.052, 0.052, 0.02)), DK))
        for k in range(3): T.append(colour(sweep('branchia', [(s * 0.846, 0.75, 0.42 - 0.17 * k), (s * 0.856, 0.62, 0.36 - 0.17 * k)], 0.018, None, 1, None, 10, 3), GO))
    T.append(colour(sweep('coda', [(0, 0.66, -2.24), (0, 0.80, -2.50), (0, 1.02, -2.62), (0.05, 1.20, -2.56)], lambda t: 0.050 - 0.026 * t, None), IV)); T.append(E((0.055, 1.22, -2.545), (0.055, 0.055, 0.055), GO))
    y = hood.ray_cast(G((0, 3, 1.42)), G((0, -1, 0)))[0].z
    brim = [(0.74 * math.cos(a), 0.17 + 0.12 * math.sin(a) + 0.07 * math.cos(a) ** 2) for a in (2 * math.pi * i / 40 for i in range(40))]; crown = dense([(-0.42, 0.20), (0.42, 0.20), (0.36, 0.66), (0.14, 0.72), (0, 0.64), (-0.14, 0.72), (-0.36, 0.66)]); band = dense([(-0.42, 0.24), (0.42, 0.24), (0.41, 0.35), (-0.41, 0.35)])
    emblem(T, (0, y + 0.004, 1.42), (0, 1, 0.13), 0.40, IV, GO, [(crown, DK, 0.056), (brim, DK, 0.060), (band, GO, 0.064), (circ(0.22, -0.27, -0.20, 0.18), DK, 0.058), (circ(0.22, 0.27, -0.20, 0.18), DK, 0.058), (dense([(-0.14, -0.10), (0.14, -0.10), (0.14, -0.18), (-0.14, -0.18)]), DK, 0.056), (circ(0.07, -0.32, -0.14, 0.05), '#bff4ee', 0.066), (circ(0.07, 0.22, -0.14, 0.05), '#bff4ee', 0.066)])
    egg = lathe('uovo', [(0.001, -0.33), (0.13, -0.30), (0.215, -0.17), (0.235, 0.0), (0.20, 0.17), (0.115, 0.31), (0.001, 0.36)], n=44, soft=5); egg.data.transform(Matrix.Translation(G((0, 1.175, -1.68))) @ Matrix.Rotation(math.pi / 2, 4, 'Y')); T.append(colour(egg, lambda x, y, z: GO if abs(y - 1.175) < 0.016 else '#8a4f2a' if y > 1.175 else '#a5653a'))      # valigetta
    T.append(colour(sweep('manico', [(-0.10, 1.38, -1.68), (-0.08, 1.48, -1.68), (0.08, 1.48, -1.68), (0.10, 1.38, -1.68)], 0.022, None), DK)); [T.append(colour(box((x, 1.175, -1.445), (0.07, 0.085, 0.04), 0.015), GO)) for x in (-0.13, 0.13)]; [T.append(E((x, 0.985, -1.68), (0.09, 0.05, 0.15), IV)) for x in (-0.16, 0.16)]
    M.append(tube([(-0.50, 0.92, -1.42), (-0.50, 1.62, -1.42)], 0.045)); T.append(colour(sweep('periscopio', [(-0.50, 1.56, -1.42), (-0.50, 1.74, -1.42), (-0.50, 1.80, -1.32), (-0.50, 1.80, -1.16)], 0.072, None), '#0f6a70')); T.append(colour(torus('g', (-0.50, 1.80, -1.16), 0.078, 0.078, 0.020, None, (math.pi / 2, 0, 0)), GO)); X.append((ell('lente', (-0.50, 1.80, -1.155), (0.064, 0.064, 0.026)), 'luce', mat('lente_periscopio', '#9ffaf0', 0.1, 1, emit=0.7)))
    M.append(tube([(-0.68, 0.82, 0.74), (-0.66, 1.08, 0.54), (0.66, 1.08, 0.54), (0.68, 0.82, 0.74)], 0.030)); GL = [box((0, 0.95, 0.63), (1.3, 0.28, 0.012), 0, rx=-0.55)]
    seats(T, '#174f58', '#1f6f78'); N['column'](T); T.append(colour(box((0, 0.76, 0.62), (1.3, 0.17, 0.24), 0.05), DK)); [T.append(E((x, 0.80, 0.50), (0.035, 0.035, 0.02), c)) for x, c in ((-0.45, '#ff5a4a'), (-0.33, GO), (-0.21, '#5fe0a0'))]
    return P, T, M, GL

def ufficio():
    """una scrivania che corre: cassetti, lampade per fari, tastiera per paraurti, righello per alettone, caffe' e valigetta"""
    P, T, M = [], [], []; IV, GO, DK, LE = '#fff6e4', '#ffc93c', '#2a2f42', '#9a5a2c'
    wood = lambda x, y, z: '#%02x%02x%02x' % tuple(int(lerp(p, q, 0.5 + 0.5 * math.sin(x * 34 + 2.2 * math.sin(z * 3.1 + x * 5)))) for p, q in zip((201, 138, 74), (230, 176, 112)))
    T.append(colour(box((0, 0.45, 0), (1.54, 0.26, 4.28), 0.05), wood)); P.append(box((0, 0.68, 1.42), (1.40, 0.44, 1.46), 0.05)); P.append(box((0, 0.71, -1.60), (1.40, 0.50, 1.18), 0.05)); fenders(P)
    T.append(colour(box((0, 0.925, 1.40), (1.50, 0.085, 1.56), 0.03), wood)); T.append(colour(box((0, 0.985, -1.60), (1.50, 0.085, 1.28), 0.03), wood))
    for x in (-0.34, 0.34): T.append(colour(box((x, 0.70, 2.135), (0.58, 0.25, 0.06), 0.02), IV)); M.append(ell('pomello', (x, 0.70, 2.185), (0.045, 0.045, 0.035)))      # cassetti davanti
    for x in (-0.36, 0.36): T.append(colour(box((x, 0.73, -2.18), (0.52, 0.24, 0.06), 0.02), IV)); X.append((ell('stop', (x, 0.73, -2.22), (0.075, 0.075, 0.03)), 'luce', mat('luce_stop', '#ff4f3d', 0.2, 0, emit=0.9)))
    T.append(colour(box((0, 0.36, 2.27), (1.34, 0.13, 0.30), 0.04), DK))         # tastiera
    for j in range(2):
        for i in range(10): T.append(colour(box((-0.56 + 0.1245 * i, 0.435, 2.20 + 0.125 * j), (0.10, 0.05, 0.095), 0.015), '#ff7a5a' if (i, j) == (9, 1) else '#7fd8c8' if (i, j) == (0, 0) else IV))
    for s in SS:
        T.append(colour(ell('base', (s * 0.52, 0.985, 1.74), (0.125, 0.035, 0.125)), GO)); M.append(tube([(s * 0.52, 0.99, 1.74), (s * 0.56, 1.14, 1.62), (s * 0.52, 1.25, 1.78)], 0.022))      # lampade
        sh = lathe('paralume', [(0.045, 0.0), (0.075, 0.02), (0.15, 0.17), (0.16, 0.185), (0.145, 0.18), (0.06, 0.05)], n=36, soft=3); X.append((colour(onto2(sh, (s * 0.52, 1.27, 1.76), (0, -0.28, 1)), GO), '', trim)); X.append((ell('luce', (s * 0.52, 1.232, 1.895), (0.085, 0.085, 0.075)), 'luce', mat('luce_calda', '#fff3c4', 0.2, 0, emit=1.2)))
        for z, w in ((0.42, 0.42), (-0.10, 0.50), (-0.58, 0.36)): T.append(colour(box((s * 0.795, 0.52, z), (0.07, 0.20, w), 0.02), IV)); M.append(ell('pomello', (s * 0.845, 0.52, z), (0.025, 0.030, 0.030)))      # cassetti sui fianchi
        P.append(loft([(1.0, 0.68, 0.03, 0.03, 2.2, 3), (0.8, 0.70, 0.09, 0.08, 2.2, 3), (-0.9, 0.70, 0.09, 0.08, 2.2, 3), (-1.15, 0.68, 0.03, 0.03, 2.2, 3)], NC=24, xc=s * 0.76))
        px, pz = s * 0.62, -2.02; T.append(colour(sweep('matita', [(px, 0.98, pz), (px, 1.60, pz)], 0.052, None, 1, None, 6, 10), lambda x, y, z: '#ff8fa8' if y < 1.05 else '#d5dae6' if y < 1.10 else '#ff7a3d')); T.append(colour(lathe('punta', [(0.052, 1.60), (0.017, 1.72), (0.001, 1.775)], c=(px, 0, pz), n=18, soft=2), lambda x, y, z: DK if y > 1.715 else '#f2d2a0'))
        M.append(tube([(s * 0.24, 0.40, -1.9), (s * 0.24, 0.40, -2.34)], 0.068)); T.append(colour(ell('b', (s * 0.24, 0.40, -2.345), (0.052, 0.052, 0.02)), DK))
    T.append(colour(box((0, 1.555, -2.02), (1.78, 0.050, 0.34), 0.02), '#ffe08a'))      # righello
    for i in range(29): l = 0.13 if i % 5 == 0 else 0.07; T.append(colour(box((-0.84 + 0.06 * i, 1.583, -1.865 - l / 2), (0.012, 0.008, l), 0), DK))
    tie = dense([(-0.17, 0.78), (0.17, 0.78), (0.11, 0.50), (0.27, -0.42), (0, -0.76), (-0.27, -0.42), (-0.11, 0.50)]); emblem(T, (0, 0.965, 1.36), (0, 1, 0), 0.36, IV, GO, [(tie, '#2f5fc4', 0.056)] + [(dense([(-0.13 - 0.03 * k, 0.24 - 0.30 * k), (0.15 + 0.03 * k, 0.36 - 0.30 * k), (0.15 + 0.03 * k, 0.27 - 0.30 * k), (-0.13 - 0.03 * k, 0.15 - 0.30 * k)]), GO, 0.062) for k in range(3)])
    for x, z, c, a in ((-0.60, 1.12, '#ffe45a', 0.2), (0.60, 0.98, '#ff9cc2', -0.25), (0.56, 1.16, '#8fe8d8', 0.1)):         # foglietti adesivi
        T.append(colour(onto(flat([(p * math.cos(a) - q * math.sin(a), p * math.sin(a) + q * math.cos(a)) for p, q in dense([(-0.085, -0.085), (0.085, -0.085), (0.085, 0.085), (-0.085, 0.085)])], 0.008), (x, 0.975, z), (0, 1, 0)), c))
    T.append(colour(box((-0.10, 1.215, -1.78), (0.72, 0.40, 0.24), 0.04), LE)); T.append(colour(box((-0.10, 1.30, -1.78), (0.74, 0.030, 0.26), 0.01), '#6b3a1c'))      # valigetta
    for x in (-0.32, 0.12): T.append(colour(box((x, 1.215, -1.78), (0.060, 0.415, 0.262), 0.02), '#6b3a1c')); T.append(colour(box((x, 1.27, -1.645), (0.080, 0.075, 0.03), 0.01), GO))
    T.append(colour(sweep('manico', [(-0.21, 1.40, -1.78), (-0.19, 1.49, -1.78), (-0.01, 1.49, -1.78), (0.01, 1.40, -1.78)], 0.024, None), '#6b3a1c'))
    c = V(0.46, 1.03, -1.52); T.append(colour(lathe('portabicchiere', [(0.001, 0), (0.135, 0), (0.150, 0.03), (0.150, 0.075), (0.120, 0.085), (0.001, 0.085)], c=tuple(c), n=36, soft=3), DK))      # caffe'
    T.append(colour(lathe('bicchiere', [(0.001, 0.02), (0.085, 0.02), (0.128, 0.34), (0.140, 0.355), (0.128, 0.372), (0.112, 0.355), (0.108, 0.325), (0.001, 0.32)], c=tuple(c), n=40, soft=3), lambda x, y, z: '#5a2f16' if y > c.y + 0.30 and math.hypot(x - c.x, z - c.z) < 0.110 else '#ff7a5a' if 0.13 < y - c.y < 0.25 else IV))
    for dx, h in ((-0.045, 0.22), (0.04, 0.28)): T.append(colour(sweep('vapore', [c + V(dx, 0.40, 0), c + V(dx + 0.05, 0.40 + h * 0.35, 0), c + V(dx - 0.03, 0.40 + h * 0.7, 0), c + V(dx + 0.03, 0.40 + h, 0)], lambda t: 0.006 + 0.022 * math.sin(math.pi * (0.1 + 0.85 * t)), None), '#ffffff'))
    seats(T, LE, '#c07a42'); N['column'](T); T.append(colour(box((0, 0.80, 0.62), (1.3, 0.17, 0.22), 0.05), '#7a4524'))
    return P, T, M, []
def sfuma(a, b, t): return '#%02x%02x%02x' % tuple(round(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t) for i in (1, 3, 5))
def nocciolina():
    """Mirtillo Turbo: il kart blu mirtillo, panna e verde foglia di Mirtilla. Mirtillo sul cofano, fari accesi, impronte di Biscotto e tre mirtilli giganti come bagaglio"""
    P, T, M = [], [], []; GO, PK, DK, NU = '#fff0d2', '#b9a6ff', '#262348', '#5a63d8'
    P.append(loft([(2.30, 0.46, 0.40, 0.08, 2.6, 2.8), (2.16, 0.50, 0.62, 0.19, 2.6, 2.8), (1.8, 0.57, 0.68, 0.27, 2.6, 3), (1.3, 0.64, 0.70, 0.33, 2.6, 3), (0.86, 0.68, 0.74, 0.33, 2.6, 3), (0.62, 0.50, 0.76, 0.16, 3, 3), (-0.86, 0.50, 0.76, 0.16, 3, 3), (-1.06, 0.66, 0.76, 0.30, 2.6, 3), (-1.6, 0.68, 0.70, 0.30, 2.6, 3), (-2.05, 0.62, 0.60, 0.24, 2.6, 2.8), (-2.28, 0.56, 0.34, 0.10, 2.6, 2.6)], NC=44)); hood = bvh(P[0]); fenders(P)
    top = lambda x, z, off=0.0: (lambda h: V(x, h.z + off, z))(hood.ray_cast(G((x, 3, z)), G((0, -1, 0)))[0])
    for s in SS:
        P.append(loft([(1.0, 0.62, 0.03, 0.04, 2.2, 3), (0.8, 0.64, 0.10, 0.16, 2.2, 3), (-0.9, 0.64, 0.10, 0.17, 2.2, 3), (-1.15, 0.62, 0.03, 0.04, 2.2, 3)], NC=24, xc=s * 0.74))
        T.append(colour(sweep('listello', [top(s * 0.50, z, 0.012) for z in (0.86, 1.15, 1.45, 1.75, 2.02)] + [V(s * 0.50, 0.52, 2.27)], 0.030, None, 2.4, (0, 1, 0.2), 14), GO))      # binari d'oro sul cofano
        T.append(colour(box((s * 0.55, 0.56, 2.16), (0.40, 0.27, 0.26), 0.10), GO)); X.append((ell('luce', (s * 0.56, 0.56, 2.285), (0.135, 0.098, 0.05)), 'luce', mat('luce_calda', '#fff1bd', 0.2, 0, emit=1.5)))       # fari
        for wz, u in ((1.4, 0.0), (-1.4, 0.04)): T.append(colour(sweep('arco', [V(s * 1.045, 0.42 + u + 0.555 * math.sin(a), wz - 0.04 + 0.66 * math.cos(a)) for a in (math.pi * (0.12 + 0.76 * i / 12) for i in range(13))], 0.030, None, 1.8, lambda p, wz=wz: (0, p[1] - 0.42, p[2] - wz)), GO if wz > 0 else PK))
        T.append(colour(tube([(s * 0.82, 0.40, 0.88), (s * 0.86, 0.38, 0.0), (s * 0.82, 0.40, -0.88)], 0.055), GO)); T.append(colour(sweep('riga', [(s * 0.842, 0.74, 0.62), (s * 0.852, 0.75, -0.05), (s * 0.842, 0.74, -0.76)], 0.020, None, 1.8, (s, 0, 0)), PK))
        for x_, y_, k in ((0, -0.30, 0.56), (-0.66, 0.24, 0.23), (-0.25, 0.62, 0.25), (0.25, 0.62, 0.25), (0.66, 0.24, 0.23)): T.append(E((s * 0.850, 0.600 + 0.135 * y_, -0.05 + 0.150 * x_), (0.016, 0.135 * k * 0.95, 0.150 * k), PK, seg=16))
        X.append((ell('stop', (s * 0.42, 0.68, -2.14), (0.12, 0.060, 0.05)), 'luce', mat('luce_stop', '#ff5d74', 0.2, 0, emit=0.9))); M.append(tube([(s * 0.24, 0.40, -1.9), (s * 0.24, 0.40, -2.34)], 0.068)); T.append(colour(ell('b', (s * 0.24, 0.40, -2.345), (0.052, 0.052, 0.02)), DK))
    T.append(colour(box((0, 0.545, 2.275), (0.80, 0.085, 0.07), 0.03), GO)); T.append(colour(box((0, 0.375, 2.31), (1.36, 0.135, 0.15), 0.05), PK)); T.append(colour(tube([(-0.78, 0.36, -2.14), (-0.5, 0.33, -2.30), (0.5, 0.33, -2.30), (0.78, 0.36, -2.14)], 0.075), PK))
    q = 0.75; rot = lambda x, y: (x * math.cos(q) - y * math.sin(q), x * math.sin(q) + y * math.cos(q)); nut = [rot(math.cos(a) * r, math.sin(a) * r) for a, r in ((a, 0.60 + 0.24 * math.cos(2 * a)) for a in (2 * math.pi * i / 72 for i in range(72)))]
    c = top(0, 1.42, 0.006); nz = (top(0, 1.32) - top(0, 1.52)); nr = V(0, 0.20, nz.y).normalized()
    leaf = lambda q0, L: [(0.0 + math.cos(q0) * t * L - math.sin(q0) * w * math.sin(math.pi * t) * 0.30 * L, 0.30 + math.sin(q0) * t * L + math.cos(q0) * w * math.sin(math.pi * t) * 0.30 * L) for w, tt in ((1, [i / 10 for i in range(11)]), (-1, [i / 10 for i in range(9, 0, -1)])) for t in tt]
    emblem(T, tuple(c), tuple(nr), 0.40, '#fff0d2', PK, [(leaf(0.55, 0.80), '#57b35a', 0.052), (leaf(math.pi - 0.55, 0.80), '#3f9a4c', 0.054), (circ(0.60, 0, -0.10), NU, 0.066), (circ(0.40, -0.08, -0.02), '#6f79ea', 0.072), ([(math.cos(a) * r, -0.06 + math.sin(a) * r) for a, r in ((math.pi / 2 + math.pi * i / 5, 0.25 if i % 2 == 0 else 0.11) for i in range(10))], DK, 0.080), (circ(0.075, -0.26, 0.20), '#c9d0ff', 0.078)])
    for x, y, z, r in ((-0.33, 1.08, -1.66, 0.215), (0.33, 1.08, -1.66, 0.215), (0.0, 1.13, -1.62, 0.245)):      # tre mirtilli giganti come bagaglio, con la coroncina
        b = E((x, y, z), (r, r * 0.92, r), None, seg=30); T.append(colour(b, lambda X, Y, Z, y=y, r=r: sfuma('#3d43b4', '#8f97f2', smooth((Y - y + r * 0.55) / (r * 1.35))))); T.append(colour(ell('buco', (x, y + r * 0.86, z + 0.01), (r * 0.36, r * 0.09, r * 0.36)), DK))
        for i in range(5): a = 2 * math.pi * i / 5; T.append(colour(sweep('corona', [(x + math.cos(a) * r * 0.30, y + r * 0.85, z + math.sin(a) * r * 0.30), (x + math.cos(a) * r * 0.42, y + r * 1.02, z + math.sin(a) * r * 0.42)], lambda t, r=r: r * 0.13 * (1 - t) + 0.004, None, 1.6, (math.cos(a), 0.4, math.sin(a)), 8, 2), '#4a52c6'))
    for q in SS: T.append(colour(sweep('foglia', [(q * 0.10, 1.33, -1.60), (q * 0.26, 1.42, -1.58), (q * 0.44, 1.38, -1.56)], lambda t: 0.008 + 0.055 * math.sin(math.pi * min(1, 0.1 + 0.88 * t)), None, 0.22, (0, 1, 0), 10, 4), '#57b35a'))
    T.append(colour(sweep('cinghia', [(-0.62, 0.90, -1.52), (-0.40, 1.26, -1.55), (0, 1.33, -1.56), (0.40, 1.26, -1.55), (0.62, 0.90, -1.52)], 0.020, None, 2.0, (0, 0.3, 1), 10, 6), GO))
    seats(T, '#f3e6ff', '#f3e6ff', PK); [T.append(colour(tube([(x - 0.285, 0.72, -0.60), (x - 0.27, 1.16, -0.70), (x - 0.13, 1.33, -0.75), (x + 0.13, 1.33, -0.75), (x + 0.27, 1.16, -0.70), (x + 0.285, 0.72, -0.60)], 0.026), GO)) for x in (-0.42, 0.42)]
    N['column'](T); T.append(colour(box((0, 0.78, 0.62), (1.3, 0.17, 0.24), 0.05), DK)); T.append(colour(tube([(-0.64, 0.885, 0.66), (0, 0.90, 0.68), (0.64, 0.885, 0.66)], 0.022), GO))
    return P, T, M, []

def onto2(o, c, d): o.data.transform(Matrix.Translation(G(c)) @ Vector((0, 0, 1)).rotation_difference(G(d).normalized()).to_matrix().to_4x4()); return o      # come onto, ma per i solidi girati attorno a y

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
    elif ID == 'nocciolina':      # gomme lisce e cerchi d'oro a sei razze
        put(lathe('gomma', [(R0 * 0.5, -h * 0.72), (R0 * 0.74, -h * 0.98), (R0 * 0.93, -h * 0.88), (R0, -h * 0.5), (R0, h * 0.5), (R0 * 0.93, h * 0.88), (R0 * 0.74, h * 0.98), (R0 * 0.5, h * 0.72)], axis='x', soft=6), '#26244a')
        for x in (-0.5, 0, 0.5): put(torus('solco', (x * h, 0, 0), R0 * 0.992, R0 * 0.992, 0.010, None, (0, 0, math.pi / 2), 60, 8), '#4b4880')
        put(lathe('disco', [(0.001, f(h * 0.70)), (R0 * 0.60, f(h * 0.70)), (R0 * 0.66, f(h * 0.60))], axis='x', soft=3), '#6a5fd0'); put(torus('ghiera', (f(h * 0.90), 0, 0), R0 * 0.66, R0 * 0.66, 0.034, None, (0, 0, math.pi / 2)), '#fff0d2')
        for i in range(6): a = 2 * math.pi * i / 6; put(sweep('razza', [V(f(h * 0.88), math.cos(a) * R0 * 0.08, math.sin(a) * R0 * 0.08), V(f(h * 0.84), math.cos(a) * R0 * 0.62, math.sin(a) * R0 * 0.62)], (0.036, 0.046), None, 1.2, (1, 0, 0), 12, 3), '#fff0d2')
        put(ell('mozzo', (f(h * 0.96), 0, 0), (0.045, 0.085, 0.085)), '#57b35a')
    elif ID in ('ombra', 'ufficio'):
        om = ID == 'ombra'; put(lathe('gomma', [(R0 * 0.5, -h * 0.72), (R0 * 0.74, -h * 0.98), (R0 * 0.93, -h * 0.86), (R0, -h * 0.4), (R0, h * 0.4), (R0 * 0.93, h * 0.86), (R0 * 0.74, h * 0.98), (R0 * 0.5, h * 0.72)], axis='x', soft=6), '#14262b' if om else '#262a3a')
        for i in range(16):
            a = 2 * math.pi * i / 16
            for q in SS: b = a + (0.19 if q > 0 else 0); put(ell('t', (q * h * 0.43, math.cos(b) * R0 * 0.985, math.sin(b) * R0 * 0.985), (h * 0.36, 0.02, 0.05), None, (b, 0, 0), 12), '#24434a' if om else '#3a4056')
        P_ = lambda a, r, x: V(f(h * x), math.cos(a) * R0 * r, math.sin(a) * R0 * r)
        put(lathe('disco', [(0.001, f(h * 0.84)), (R0 * 0.62, f(h * 0.84)), (R0 * 0.68, f(h * 0.62))], axis='x', soft=3), '#0f8f96' if om else '#fff6e4'); put(torus('ghiera', (f(h * 0.90), 0, 0), R0 * 0.68, R0 * 0.68, 0.026, None, (0, 0, math.pi / 2)), '#ffc93c')
        if om:         # onde della laguna che girano
            for i in range(5): a = 2 * math.pi * i / 5; put(sweep('onda', [P_(a, 0.14, 0.92), P_(a + 0.45, 0.36, 0.92), P_(a + 1.05, 0.58, 0.90)], lambda t: 0.012 + 0.030 * math.sin(math.pi * (0.15 + 0.7 * t)), None, 0.8, (1, 0, 0), 12, 5), '#f6ead0')
        else:          # un orologio: tacche e lancette
            for i in range(12): a = 2 * math.pi * i / 12; put(sweep('tacca', [P_(a, 0.47 if i % 3 else 0.42, 0.88), P_(a, 0.57, 0.88)], 0.010 if i % 3 else 0.016, None, 1, (1, 0, 0), 8, 2), '#2a2f42')
            put(sweep('lancetta', [P_(0.9, 0.0, 0.92), P_(0.9, 0.30, 0.92)], 0.020, None, 1, (1, 0, 0), 10, 2), '#2a2f42'); put(sweep('lancetta', [P_(-0.7, 0.0, 0.95), P_(-0.7, 0.46, 0.95)], 0.015, None, 1, (1, 0, 0), 10, 2), '#ff5a3d')
        put(ell('mozzo', (f(h * 0.95), 0, 0), (0.035, 0.05, 0.05)), '#ffc93c')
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
