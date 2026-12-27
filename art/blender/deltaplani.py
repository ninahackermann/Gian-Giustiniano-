"""Deltaplani di PULLI Grand Tour, da scegliere in Officina.
blender --background --python deltaplani.py -- classico|piuma|petali|stelle|foglia  file.blend  cartella_immagini
Apertura +-3.8, naso verso z+, la vela (pezzo "vela") si muove sul telaio. modelli.py li porta nel gioco come deltaplano_<nome>.js"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comune import *
ID, OUT, IMG = sys.argv[sys.argv.index('--') + 1:][:3]
start(); SS = (-1, 1)
tela = mat('tela', '#ffffff', 0.30, 0.8, vc=True); lucido = mat('lucido', '#ffffff', 0.18, 1.0, vc=True); oro = mat('oro', '#ffc93c', 0.18, 1.0, metal=0.25)
def dye(o, fn, m=tela, part='vela'):
    f = fn if callable(fn) else (lambda x, y, z, c=hexc(fn): c); paint(o, f); o.data.materials.clear(); o.data.materials.append(m)
    if part: o['pezzo'] = part
    return o
def grad(cs, t): cs = [hexc(c) for c in cs]; q = max(0, min(0.9999, t)) * (len(cs) - 1); i = int(q); return mix(cs[i], cs[i + 1], smooth(q - i))
A = lambda x: -0.055 * x * x          # le ali scendono verso le punte
def vela(ZL, ZT, X=3.8, puff=0.16, ribs=5, th=0.045, nu=97, nv=22, dome=0.10):
    """vela gonfia a spicchi: ZL, ZT = bordo davanti e dietro in funzione di x"""
    rows = []
    for i in range(nu):
        u = 2 * i / (nu - 1) - 1; x = u * X; zl, zt = ZL(x), ZT(x); row = []
        rb = abs(math.sin(math.pi * u * ribs)) ** 0.8
        for k in range(2 * nv):
            top = k < nv; v = k / (nv - 1) if top else (2 * nv - 1 - k) / (nv - 1); z = lerp(zl, zt, v); h = math.sin(math.pi * min(1, v * 1.25 + 0.02) ** 0.7) if v < 0.78 else math.sin(math.pi * 0.995) + 0.05 * (1 - v)
            y = A(x) + (dome + puff * rb) * max(0, math.sin(math.pi * v ** 0.75)) + (th if top else -th) * min(1, 6 * v + 0.1, 6 * (1 - v) + 0.1); row.append(V(x, y, z))
        rows.append(row)
    return mesh('vela', *grid(rows))
def bordo(ZL, X, r, fn, m=lucido): return dye(sweep('longherone', [V(x, A(x) + 0.0, ZL(x) + 0.01) for x in (X * (i / 14 - 1) for i in range(29))], lambda t: r * (0.45 + 0.55 * math.sin(math.pi * t) ** 0.5), None, 1, None, 14, 4), fn, m)
def stella(c, r, col, n=(0, 1, 0), th=0.3, k=0.50, rot=0.0, m=lucido):
    rows = []; f = lambda a: r * (k + (1 - k) * (0.5 + 0.5 * math.cos(5 * a)) ** 1.5); N = 60; q = V(0, 1, 0).rotation_difference(V(*n))
    for w, h in ((0.001, 1), (0.5, 0.92), (0.8, 0.66), (0.95, 0.3), (1, 0), (0.95, -0.3), (0.5, -0.9), (0.001, -1)): rows.append([V(*c) + q @ V(math.sin(a + rot) * f(a) * w, h * r * th, math.cos(a + rot) * f(a) * w) for a in (2 * math.pi * i / N for i in range(N))])
    return dye(mesh('stella', *grid(rows)), col, m)
def petalo(pts, w, th, nrm, fn, m=tela, k=0.8, n=20, res=7): return dye(sweep('petalo', pts, lambda t: th * max(0.10, math.sin(math.pi * (0.03 + 0.955 * t) ** k)) ** 0.62, None, w / th, nrm, n, res), fn, m)
# telaio: trapezio imbottito e chiglia
def telaio(c1, c2):
    for z in SS:
        for s in SS: dye(sweep('montante', [(s * 0.22, -0.02, z * 0.25), (s * 0.55, -0.85, z * 0.50), (s * 0.84, -1.66, z * 0.72)], 0.055, None, 1, None, 14, 6), c1, lucido, '')
    for s in SS: dye(sweep('barra', [(s * 0.84, -1.66, -0.72), (s * 0.90, -1.70, 0), (s * 0.84, -1.66, 0.72)], 0.065, None, 1, None, 14, 6), c2, lucido, ''); [dye(ell('giunto', (s * 0.84, -1.66, z * 0.72), (0.10, 0.10, 0.10), None, (0, 0, 0), 18), '#ffc93c', lucido, '') for z in SS]
    dye(sweep('chiglia', [(0, -0.06, 1.55), (0, -0.05, 0), (0, -0.06, -1.55)], 0.065, None, 1, None, 14, 6), c1); dye(ell('punta', (0, -0.06, -1.60), (0.10, 0.10, 0.14), None, (0, 0, 0), 18), '#ffc93c', lucido)

if ID == 'classico':         # spicchi lucidi corallo-sole-laguna, una piuma sul naso
    ZL = lambda x: 1.55 - 2.05 * (abs(x) / 3.8) ** 1.45; ZT = lambda x: -1.02 + 0.10 * abs(x) - 0.20 * abs(math.sin(math.pi * x / 3.8 * 5)) + 0.10 * smooth((abs(x) - 3.2) / 0.6)
    def col(x, y, z):
        i = int(abs(x) / 3.8 * 5 + 1e-6); c = hexc(('#ffffff', '#ffd23f', '#ff8a3d', '#ff5a7a', '#2ec4d6', '#2ec4d6')[min(5, i)]); v = (ZL(x) - z) / max(0.1, ZL(x) - ZT(x)); c = mix(c, hexc('#ffffff'), 0.85 if 0.80 < v < 0.90 else 0.22 * (1 - v)); return c
    dye(vela(ZL, ZT), col); bordo(ZL, 3.8, 0.10, '#1fa8c4'); telaio('#ffffff', '#ff5a7a')
    for i, (dx, L) in enumerate(((0, 1), (0.10, 0.8), (-0.10, 0.8))): petalo([(dx, 0.02, 1.52), (dx * 1.8, 0.32 * L, 1.42), (dx * 2.6, 0.56 * L, 0.98), (dx * 3.0, 0.52 * L, 0.55)], 0.10, 0.045, (1, 0, 0), '#ffd23f', lucido)
    dye(ell('naso', (0, 0.0, 1.56), (0.17, 0.14, 0.18), None, (0, 0, 0), 26), '#ff7a2a', lucido)
    for s in SS:
        dye(ell('guancia', (s * 0.40, 0.205, 0.40), (0.20, 0.05, 0.20), None, (0, 0, 0), 26), '#ff7a2a', lucido); c = V(s * 3.80, A(3.8), -0.50); dye(ell('punta', c, (0.12, 0.10, 0.20), None, (0, 0, 0), 18), '#ffc93c', lucido)
        for k in range(2): dye(sweep('nastro', [c, c + V(s * 0.05, -0.05 - 0.10 * k, -0.40), c + V(s * -0.04, 0.05 - 0.16 * k, -0.85), c + V(s * 0.08, -0.06 - 0.20 * k, -1.30)], lambda t: 0.018 * (1 - 0.5 * t), None, 4.0, (0, 1, 0), 10, 8), ('#ff5a7a', '#ffffff')[k])

elif ID == 'piuma':          # due ali di calopsita, penne grandi a tre file, ciuffo giallo e guance arancioni
    telaio('#f3f1ec', '#ff8a3d'); n = (0, 1, 0)
    for s in SS:
        for i in range(9):          # remiganti
            t = i / 8; x = s * (0.45 + 3.0 * t); a = lerp(0.10, 1.02, t ** 1.5); b = V(x * 0.84, A(x * 0.84) + 0.02, 0.62 - 0.42 * t); L = 1.95 - 0.35 * t; d = V(s * math.sin(a), 0, -math.cos(a)); e = b + d * L
            petalo([b, b + d * L * 0.5 + V(0, 0.10, 0), V(e.x, A(e.x) - 0.02, e.z)], 0.30, 0.055, n, lambda X, Y, Z, b=b, L=L: grad(('#e8eaf0', '#a4a8b6', '#70748a'), (V(X, Y, Z) - b).length / L), tela, 0.55)
        for i in range(8):          # copritrici chiare
            t = i / 7; x = s * (0.35 + 2.75 * t); a = lerp(0.05, 0.85, t ** 1.4); b = V(x * 0.9, A(x * 0.9) + 0.11, 0.78 - 0.40 * t); d = V(s * math.sin(a), 0, -math.cos(a)); L = 1.02
            petalo([b, b + d * L * 0.5 + V(0, 0.09, 0), b + d * L + V(0, -0.03, 0)], 0.27, 0.06, n, lambda X, Y, Z, b=b: grad(('#ffffff', '#ffffff', '#dfe3ee'), (V(X, Y, Z) - b).length), tela, 0.6)
        for i in range(7):          # piccole gialle sul bordo
            t = i / 6; x = s * (0.28 + 2.4 * t); a = lerp(0.0, 0.8, t); b = V(x, A(x) + 0.19, 0.98 - 0.40 * t); d = V(s * math.sin(a), 0, -math.cos(a)); petalo([b, b + d * 0.28 + V(0, 0.06, 0), b + d * 0.56 - V(0, 0.02, 0)], 0.23, 0.06, n, lambda X, Y, Z, b=b: grad(('#ffc21f', '#ffe27a'), (V(X, Y, Z) - b).length / 0.56), tela, 0.65)
        dye(sweep('braccio', [(0, 0.10, 1.05), (s * 1.1, A(1.1) + 0.14, 0.98), (s * 2.3, A(2.3) + 0.12, 0.70), (s * 3.05, A(3.05) + 0.05, 0.40)], lambda t: 0.17 * (1 - 0.62 * t), None, 1.25, n, 18, 8), lambda x, y, z: grad(('#ffd23f', '#c9ccd8', '#8f93a4'), abs(x) / 3))
        dye(ell('guancia', (s * 0.27, 0.12, 1.16), (0.10, 0.14, 0.14), None, (0, 0, 0), 26), '#ff7a2a', lucido)
        for (r, c, k, o) in ((0.085, '#1a0d12', 0, 0.0), (0.032, '#ffffff', 1, 0.0)): dye(ell('occhio', (s * (0.215 + 0.055 * k), 0.24 + 0.03 * k, 1.36 + 0.02 * k), (r, r, r), None, (0, 0, 0), 18), c, lucido)
    dye(ell('testa', (0, 0.14, 1.22), (0.31, 0.25, 0.33), None, (0, 0, 0), 34), '#ffd93b', lucido); dye(sweep('becco', [(0, 0.17, 1.44), (0, 0.14, 1.60), (0, 0.02, 1.64)], (0.09, 0.03), None, 1.1, None, 16, 6), '#d9b6a6', lucido)
    for dx, L in ((0, 1), (0.08, 0.85), (-0.08, 0.85), (0.04, 0.68), (-0.04, 0.68)): dye(sweep('ciuffo', [(dx, 0.34, 1.26), (dx * 1.5, 0.34 + 0.30 * L, 1.22), (dx * 2.2, 0.34 + 0.50 * L, 0.94), (dx * 2.6, 0.34 + 0.52 * L, 0.56)], lambda t: 0.058 * (1 - 0.85 * t ** 1.5), None, 1, (1, 0, 0), 12, 7), lambda x, y, z: grad(('#ffcf1f', '#ffe98a'), (1.2 - z) / 0.6), lucido)
    for a in (-0.30, 0.30, 0): d = V(math.sin(a), 0, -math.cos(a)); petalo([V(a * 0.3, 0.03, -0.55), V(a * 0.3, 0.10, -0.55) + d * 0.8, V(a * 0.3, 0.0, -0.55) + d * 1.6], 0.24, 0.05, n, lambda x, y, z: grad(('#b4b8c6', '#6a6e84'), (-z - 0.6) / 1.4), tela, 0.55)

elif ID == 'petali':         # un fiore aperto: petali sfumati, cuore dorato, foglioline
    telaio('#5cc46a', '#ff7fae'); n = (0, 1, 0)
    P_ = [(1.22, 3.95, 0.62, 0), (0.70, 3.0, 0.60, 0.05), (1.78, 3.35, 0.56, 0.05), (0.24, 1.75, 0.50, 0.10), (2.40, 1.95, 0.50, 0.10)]
    for s in SS:
        for a, L, w, up in P_:
            d = V(s * math.sin(a), 0, math.cos(a)); b = V(s * 0.12, 0.06 + up, 0.18); q = [b + d * L * t for t in (0, 0.33, 0.68, 1)]; q = [V(p.x, A(p.x) + up + h, p.z) for p, h in zip(q, (0.06, 0.20, 0.14, 0.02))]
            petalo(q, w, 0.065, n, lambda x, y, z, b=b, L=L: grad(('#ff4f93', '#ff86b8', '#ffc4dc', '#fff0f6'), (V(x, 0, z) - V(b.x, 0, b.z)).length / L), tela, 0.95, 24)
            for k in (-1, 0, 1): e = [p + V(-d.z * s, 0, d.x * s).normalized() * 0.16 * k * (0.4 + t) + V(0, 0.062, 0) for p, t in zip(q[:3], (0.2, 0.7, 1))]; dye(sweep('nervo', e, (0.020, 0.006), None, 1, None, 7, 5), '#ff5f9f')
        for a in (1.52, 0.98, 2.1): d = V(s * math.sin(a), 0, math.cos(a)); L = 2.6; petalo([V(0, -0.05, 0.1), V(0, -0.02, 0.1) + d * L * 0.5 + V(0, A(L * 0.5 * d.x), 0), V(0, -0.06, 0.1) + d * L + V(0, A(L * d.x), 0)], 0.34, 0.045, n, lambda x, y, z: grad(('#2f9a48', '#8fe06a'), abs(x) / 2.6), lucido, 0.9)
    for a, L in ((0, 1.72), (math.pi, 1.75)): d = V(math.sin(a), 0, math.cos(a)); petalo([V(0, 0.14, 0.18), V(0, 0.32, 0.18) + d * L * 0.5, V(0, 0.10, 0.18) + d * L], 0.52, 0.065, n, lambda x, y, z: grad(('#ff4f93', '#ff9cc6', '#fff0f6'), abs(z - 0.18) / 1.7))
    dye(ell('cuore', (0, 0.25, 0.18), (0.44, 0.20, 0.44), None, (0, 0, 0), 34), lambda x, y, z: grad(('#ff9f1f', '#ffd93b', '#fff0a0'), (y - 0.2) / 0.25), lucido)
    for i in range(26): a = i * 2.4; r = 0.40 * math.sqrt((i + 0.5) / 26); dye(ell('polline', (r * math.sin(a), 0.25 + 0.20 * math.sqrt(max(0, 1 - (r / 0.44) ** 2)), 0.18 + r * math.cos(a)), (0.040,) * 3, None, (0, 0, 0), 10), ('#fff3b0', '#ffb01f')[i % 2], lucido)
    for s in SS: dye(ell('rugiada', (s * 1.55, A(1.55) + 0.26, 0.55), (0.07, 0.05, 0.07), None, (0, 0, 0), 18), '#eafcff', lucido); dye(ell('rugiada', (s * 1.95, A(1.95) + 0.22, 0.22), (0.045, 0.035, 0.045), None, (0, 0, 0), 14), '#eafcff', lucido)

elif ID == 'stelle':         # vela notturna a punte, stelline dorate e una luna sul naso
    ZL = lambda x: 1.50 - 1.95 * (abs(x) / 3.8) ** 1.3; ZT = lambda x: -1.30 + 0.13 * abs(x) + 0.42 * abs(math.sin(math.pi * x / 3.8 * 2.5 + math.pi / 2)) ** 0.7 - 0.10
    dye(vela(ZL, ZT, puff=0.10, ribs=2.5, dome=0.14), lambda x, y, z: mix(grad(('#ff8fd0', '#9a5cf0', '#4b3fd0', '#231d78'), (z + 1.3) / 2.6 + 0.10 * math.sin(x * 1.3)), (1, 1, 1), 0.10 * (abs(z - ZT(x)) < 0.10)))
    bordo(ZL, 3.8, 0.10, '#ffd23f'); telaio('#d9dcf5', '#6a4bd8'); top = lambda x, z: A(x) + (0.14 + 0.10 * abs(math.sin(math.pi * x / 3.8 * 2.5)) ** 0.8) * max(0, math.sin(math.pi * max(0, min(1, (ZL(x) - z) / (ZL(x) - ZT(x)))) ** 0.75)) + 0.05
    import random; rr = random.Random(8)
    for i, (x, z, r) in enumerate(((0.95, 0.35, 0.22), (1.75, 0.10, 0.15), (2.45, -0.15, 0.19), (1.25, -0.45, 0.13), (0.55, -0.65, 0.17), (2.05, -0.62, 0.11), (3.05, -0.42, 0.12), (0.45, 0.95, 0.11))):
        for s in SS: stella((s * x, top(x, z), z), r, ('#ffe27a', '#ffffff', '#ffd23f')[i % 3], (s * 0.11 * x, 1, 0), 0.22, rot=0.4 * i * s)
    for i in range(34): x = rr.uniform(-3.3, 3.3); z = lerp(ZL(x) - 0.2, ZT(x) + 0.25, rr.random()); dye(ell('puntino', (x, top(abs(x), z) + 0.005, z), (0.026, 0.02, 0.026), None, (0, 0, 0), 8), '#fff8dc', lucido)
    pts = [V(0.36 * math.sin(a) , 0.36, 0.36 * math.cos(a) + 0.42) for a in (math.radians(20 + 14 * i) for i in range(20))]; dye(sweep('luna', pts, lambda t: 0.012 + 0.125 * math.sin(math.pi * t) ** 0.9, None, 1.0, (0, 1, 0), 18, 3), '#fff3c4', lucido)
    for s in SS:
        stella((s * 3.80, A(3.8) + 0.02, -0.46), 0.34, '#ffd23f', (s * 0.4, 1, 0), 0.30)
        for k in range(3): c = V(s * 3.80, A(3.8), -0.60); stella(c + V(s * 0.06 * math.sin(k * 2), -0.10 * k - 0.08, -0.42 - 0.34 * k), 0.13 - 0.025 * k, ('#ffffff', '#ff9ad6', '#9ad8ff')[k], (0, 1, 0), 0.3)
        dye(sweep('scia', [(s * 3.80, A(3.8), -0.60), (s * 3.86, A(3.8) - 0.12, -1.1), (s * 3.80, A(3.8) - 0.30, -1.75)], (0.016, 0.006), None, 1, None, 7, 5), '#fff3c4')
    stella((0, 0.05, 1.62), 0.26, '#ffd23f', (0, 1, 0.3), 0.34)

elif ID == 'foglia':         # due grandi foglie tropicali con i tagli morbidi, una coccinella sul naso
    telaio('#c98a4c', '#ffd23f'); n = (0, 1, 0)
    for s in SS:
        spine = [V(0, 0.04, 0.55), V(s * 1.2, A(1.2) + 0.16, 0.55), V(s * 2.5, A(2.5) + 0.12, 0.30), V(s * 3.75, A(3.75) + 0.0, -0.30)]; ps = catmull(spine, 12); dye(sweep('nervo', spine, lambda t: 0.085 * (1 - 0.75 * t), None, 1, n, 14, 10), '#d8f08a', lucido)
        for i in range(9):          # lobi davanti e dietro
            t = 0.04 + 0.90 * i / 8; b = ps[int(t * (len(ps) - 1))]; W = math.sin(math.pi * (0.16 + 0.74 * t)) ** 0.75
            for f, L, a in ((1, 0.90 * W, 0.55), (-1, 1.75 * W, 0.50)):
                d = V(s * math.sin(a), 0, f * math.cos(a)); e = b + d * L; petalo([b, V(b.x + d.x * L * 0.5, b.y + 0.07, b.z + d.z * L * 0.5), V(e.x, A(e.x) - 0.04, e.z)], 0.30, 0.050, n, lambda x, y, z, b=b, L=L, i=i: mix(grad(('#1f9a4a', '#3fc45a', '#a6ec5a'), (V(x, y, z) - b).length / L), hexc('#157a3c'), 0.25 * (i % 2)), lucido, 0.62, 18)
                dye(sweep('venatura', [b + V(0, 0.05, 0), V(b.x + d.x * L * 0.45, b.y + 0.115, b.z + d.z * L * 0.45), V(b.x + d.x * L * 0.82, A(b.x + d.x * L * 0.82) + 0.05, b.z + d.z * L * 0.82)], (0.026, 0.008), None, 1, None, 7, 5), '#c9f07a')
    for i in range(5):          # fiore d'ibisco al centro
        a = 2 * math.pi * i / 5; d = V(math.sin(a), 0, math.cos(a)); c = V(0, 0.24, 0.55); petalo([c, c + d * 0.34 + V(0, 0.12, 0), c + d * 0.70 + V(0, 0.02, 0)], 0.30, 0.055, n, lambda x, y, z: grad(('#c41f5a', '#ff4f7f', '#ff9ab8'), math.hypot(x, z - 0.55) / 0.7), lucido, 0.7, 18)
    dye(sweep('pistillo', [(0, 0.28, 0.55), (0, 0.55, 0.62), (0, 0.72, 0.78)], (0.05, 0.035), None, 1, None, 12, 6), '#ffd23f', lucido); [dye(ell('p', (0.07 * math.sin(k * 1.3), 0.62 + 0.03 * k, 0.70 + 0.05 * math.cos(k * 1.3)), (0.03,) * 3, None, (0, 0, 0), 10), '#fff0a0', lucido) for k in range(5)]
    c = V(0, 0.10, 1.42)          # coccinella
    dye(ell('guscio', c, (0.27, 0.20, 0.30), None, (0, 0, 0), 32), lambda x, y, z: hexc('#2a1a22') if abs(x) < 0.014 or z > 1.60 else hexc('#ff3b4e'), lucido); dye(ell('testa', c + V(0, 0.0, 0.28), (0.17, 0.14, 0.13), None, (0, 0, 0), 24), '#2a1a22', lucido)
    for s in SS:
        for x, z in ((0.13, 0.10), (0.17, -0.08), (0.08, -0.18)): dye(ell('punto', c + V(s * x, 0.20 * math.sqrt(1 - (x / 0.27) ** 2 - (z / 0.30) ** 2) - 0.012, z), (0.05, 0.03, 0.05), None, (0, 0, 0), 12), '#2a1a22', lucido)
        dye(ell('occhio', c + V(s * 0.085, 0.06, 0.36), (0.055,) * 3, None, (0, 0, 0), 16), '#ffffff', lucido); dye(ell('pupilla', c + V(s * 0.090, 0.07, 0.402), (0.028,) * 3, None, (0, 0, 0), 12), '#1a0d12', lucido)
        dye(sweep('antenna', [c + V(s * 0.06, 0.10, 0.34), c + V(s * 0.10, 0.24, 0.42), c + V(s * 0.16, 0.30, 0.50)], (0.016, 0.012), None, 1, None, 7, 4), '#2a1a22', lucido); dye(ell('pallina', c + V(s * 0.16, 0.30, 0.50), (0.035,) * 3, None, (0, 0, 0), 12), '#ffd23f', lucido)

e = bpy.data.objects.new('perno_vela', None); bpy.context.scene.collection.objects.link(e)
col, lo, hi = gather('modello_deltaplano_' + ID); c, r, cam = studio(lo, hi, {'classico': '#7fc8f5', 'piuma': '#f2b8a0', 'petali': '#8fdcc0', 'stelle': '#6f7fe0', 'foglia': '#ffc7a0'}[ID])
bpy.data.objects['Fondale'].location.z = lo.z - 0.5; bpy.context.scene.eevee.taa_render_samples = 24
shot(cam, c, (0.55, -1, 0.75), r * 4.0, os.path.join(IMG, ID + '_1.png'), (700, 500)); shot(cam, c, (-0.75, 1, 0.55), r * 4.0, os.path.join(IMG, ID + '_2.png'), (700, 500))
save(OUT); print('RISULTATO', ID, sum(len(o.data.polygons) for o in bpy.data.objects if o.type == 'MESH'))
