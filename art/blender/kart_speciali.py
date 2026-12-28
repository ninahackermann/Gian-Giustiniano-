"""DeLorean volante e Slitta di Babbo Natale. Coordinate del gioco (x sinistra, y alto, z avanti), non accorciate.
blender --background --python kart_speciali.py -- delorean|slitta  file.blend  cartella_render"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comune import *
import random
ID, OUT, RD = sys.argv[sys.argv.index('--') + 1:]
start(); random.seed(3); SS = (1, -1)
trim = mat('finiture', '#ffffff', 0.32, 0.8, vc=True); soft = mat('morbido', '#ffffff', 0.8, 0.0, vc=True); chrome = mat('cromature', '#e6ebf5', 0.12, 0.3, metal=1.0); gold = mat('oro', '#f0b83c', 0.2, 0.5, metal=1.0)
glass = mat('vetro', '#bfeaff', 0.03, 1.0, glass=True); rub = mat('gomma', '#1b1b20', 0.6, 0.1)
def luce(n, c, e=3.0): m = mat(n, c, 0.2, 0.0, emit=e); m['tinta'] = 'luce'; return m
def C(o, c, m=None, part=None):
    f = c if callable(c) else (lambda *a, k=hexc(c): k)
    if 'Col' not in o.data.color_attributes: paint(o, f)
    o.data.materials.clear(); o.data.materials.append(m or trim)
    if part: o['pezzo'] = part
    return o
def M_(o, m, part=None):
    o.data.materials.clear(); o.data.materials.append(m)
    if part: o['pezzo'] = part
    return o
def hard(o, bev=0.012, ang=28, seg=2):
    b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(ang); b.harden_normals = False; bake(o); o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(38)); return o
def box(c, s, r=(0, 0, 0), bev=0.01):
    from mathutils import Euler
    R = Euler(r).to_matrix(); vs = [V(*c) + R @ V(x * s[0] / 2, y * s[1] / 2, z * s[2] / 2) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    o = mesh('b', vs, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); return hard(o, min(bev, min(s) * 0.3)) if bev else o
def plate(pts, x0, x1, bev=0.012):       # sagoma (z, y) estrusa lungo x
    n = len(pts); vs = [V(x, y, z) for x in (x0, x1) for z, y in pts]; return hard(mesh('p', vs, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]), bev)
def cushion(c, w, h, d, rx=0.0):
    R = Matrix.Rotation(-rx, 3, 'X'); rows = []
    for k, z in ((0.001, -1), (0.55, -0.98), (0.85, -0.82), (0.97, -0.45), (1, 0), (0.97, 0.45), (0.85, 0.82), (0.55, 1.0), (0.001, 1.06)):
        rows.append([V(*c) + R @ V(w / 2 * k * math.copysign(abs(math.cos(a)) ** 0.5, math.cos(a)), h / 2 * k * math.copysign(abs(math.sin(a)) ** 0.5, math.sin(a)), z * d / 2) for a in (2 * math.pi * j / 40 for j in range(40))])
    return mesh('cuscino', *grid(rows))
def curve(P):
    def f(z):
        if z <= P[0][0]: return P[0][1]
        for (a, u), (b, v) in zip(P, P[1:]):
            if z <= b: return lerp(u, v, (z - a) / (b - a))
        return P[-1][1]
    return f
def volante(col, hub):
    wc = V(0.42, 0.98, 0.24); T_ = Matrix.Rotation(-0.5, 3, 'X'); at = lambda x, y, z=0: tuple(wc + T_ @ V(x, y, z)); L = [C(sweep('v', [at(0.185 * math.cos(a), 0.185 * math.sin(a)) for a in (i / 24 * 2 * math.pi for i in range(25))], 0.026, None, 1, None, 12, 3, False), col)]
    for a in (-math.pi / 2, 0.3, math.pi - 0.3): L.append(M_(sweep('r', [at(0, 0), at(0.17 * math.cos(a), 0.17 * math.sin(a))], 0.017), chrome))
    L.append(C(ell('h', at(0, 0, -0.01), (0.055, 0.055, 0.03), None, (0, 0, 0), 20), hub))
    for o in L: o['pezzo'] = 'volante'; o.data.transform(Matrix.Translation(-G(wc))); o.location = G(wc)
def pivot(objs, part, c):
    e = bpy.data.objects.new('perno_' + part, None); bpy.context.scene.collection.objects.link(e); e.location = G(c)
    for o in objs: o['pezzo'] = part

def delorean():
    steel = mat('vernice', '#b9bdc0', 0.33, 0.25, metal=0.85); steel['tinta'] = 'vernice'; DK, BK = '#1a1b1e', '#0c0d0f'; blu = luce('luce_blu', '#4fc8ff', 3.2); red = luce('luce_rossa', '#ff2418', 1.6); amb = luce('luce_ambra', '#ff9a28', 1.6); wht = luce('luce_bianca', '#fff3dc', 2.6)
    W = curve([(-2.36, .90), (-1.9, .95), (-.6, .955), (.8, .95), (1.8, .93), (2.2, .89), (2.36, .86)]); T = curve([(-2.36, .885), (-2.2, .90), (-1.2, .915), (-.98, .90), (.66, .845), (1.4, .765), (2.1, .635), (2.36, .575)]); B = curve([(-2.36, .40), (-1.95, .27), (1.95, .25), (2.36, .30)])
    ZS = [-2.36, -2.2, -1.9, -1.4, -.98, -.5, 0, .4, .66, 1.0, 1.4, 1.8, 2.1, 2.26, 2.36]
    def sec(z): w, t, b = W(z), T(z), B(z); m = lerp(b, t, .52); return [(w - .07, b), (w, b + .07), (w + .008, m), (w - .012, m + .02), (w - .045, t - .045), (w - .13, t), (w * .45, t + .018), (0, t + .024)]
    def shell(zs, top):
        rows = []
        for z in zs:
            s = sec(z); q = s if top else s[:6] + [(.745, T(z) - .005), (.735, .42)]; rows.append([V(x, y, z) for x, y in q])
        return rows
    vs, fs = [], []
    def add(rows, s, caps):
        k = len(vs); n = len(rows[0]); vs.extend(V(p.x * s, p.y, p.z) for r in rows for p in r)
        for i in range(len(rows) - 1):
            for j in range(n - 1): fs.append((k + i * n + j, k + i * n + j + 1, k + (i + 1) * n + j + 1, k + (i + 1) * n + j))
        for i in caps: fs.append(tuple(k + i * n + j for j in range(n)) + ((len(vs),) if 0 else ()))
    for s in SS: add(shell([z for z in ZS if z <= -.98], True), s, []); add(shell([z for z in ZS if -.98 <= z <= .66], False), s, []); add(shell([z for z in ZS if z >= .66], True), s, [])
    M_(hard(mesh('scocca', vs, fs), .010, 20), steel)
    f = lambda z, e: [V(x * s, y, z + e) for s in (1, -1) for x, y in (sec(z) if s > 0 else sec(z)[::-1])]
    for z, e in ((2.36, -.004), (-2.36, .004)): p = f(z, e); C(mesh('muso', p, [tuple(range(len(p)))]), DK)
    C(box((0, .27, 0), (1.72, .05, 4.3)), BK); C(box((0, .40, -.16), (1.46, .04, 1.62)), '#2a2b30', soft)
    for z in (.655, -.975): C(box((0, .62, z), (1.48, .42, .03)), DK)
    # paraurti, fascia nera, scritta
    for s in (1, -1):
        z = 2.30 * s; bw = .88; C(hard(mesh('par', [V(x, y, z + dz * s) for x, dz in ((-bw - .03, -.22), (-bw + .06, .10), (bw - .06, .10), (bw + .03, -.22)) for y in (.30, .46)] + [V(x, y, z + dz * s) for x, dz in ((-bw - .03, -.30), (-bw + .06, -.02), (bw - .06, -.02), (bw + .03, -.30)) for y in (.30, .46)], [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6), (8, 10, 11, 9), (10, 12, 13, 11), (12, 14, 15, 13), (1, 9, 11, 3), (3, 11, 13, 5), (5, 13, 15, 7), (0, 2, 10, 8), (2, 4, 12, 10), (4, 6, 14, 12), (0, 8, 9, 1), (6, 7, 15, 14)]), .02), '#6d7074' if s > 0 else '#5d6064')
    for s in SS:
        C(hard(mesh('fascia', [V(s * (W(z) + o), y, z) for z in (-1.95, -.9, .9, 1.95) for o, y in ((.004, .50), (.026, .515), (.026, .565), (.004, .58))], [(i * 4 + j, i * 4 + j + 1, i * 4 + j + 5, i * 4 + j + 4) for i in range(3) for j in range(3)]), .004), BK)
        M_(sweep('striscia', [(s * (W(z) + .03), .54, z) for z in (-.88, 0, .88)], .011, None, 1.2, (1, 0, 0), 8, 6), blu)
        for z in (1.4, -1.4): C(sweep('arco', [(s * .955, .355 + .475 * math.sin(a), z + .60 * math.cos(a)) for a in (math.pi * i / 10 for i in range(11))], .028, None, 1.3, (1, 0, 0), 8, 3), BK)
        # fari quadrati doppi nella mascherina
        C(box((s * .52, .505, 2.352), (.68, .15, .05), bev=.008), BK)
        for x in (.37, .66): M_(box((s * x, .507, 2.372), (.25, .128, .04), bev=.01), chrome); M_(box((s * x, .507, 2.388), (.212, .096, .03), bev=.012), wht)
        M_(box((s * .845, .50, 2.31), (.05, .10, .10), bev=.01), amb); M_(box((s * .52, .385, 2.405), (.42, .035, .02), bev=.006), amb)
        # fanali a scacchi
        C(box((s * .54, .69, -2.362), (.62, .245, .04), bev=.008), BK)
        for i in range(3):
            for j in range(2): M_(box((s * (.33 + i * .205), .632 + j * .115, -2.384), (.185, .095, .03), bev=.008), wht if (i, j) == (0, 0) else amb if i == 2 and j == 0 else red)
        # pilastri posteriori inclinati, prese d'aria, specchi
        M_(plate([(-.90, .89), (-.93, 1.27), (-1.02, 1.30), (-2.02, .92), (-2.02, .89)], s * .70, s * .80, .012), steel); C(plate([(-1.02, .93), (-1.04, 1.19), (-1.55, 1.00), (-1.55, .93)], s * .796, s * .806, 0.001), BK)
        for i in range(4): M_(box((s * .81, 1.10 - i * .012, -1.10 - i * .10), (.014, .17 - i * .035, .025), (0, 0, 0), .003), chrome)
        C(box((s * .97, .93, .60), (.17, .10, .07), (0, s * -.12, 0), .02), DK); M_(box((s * .97, .93, .563), (.14, .075, .012), (0, s * -.12, 0), .003), chrome)
        M_(sweep('montante', [(s * .74, .845, .76), (s * .68, 1.235, .36)], .022, None, 1.5, (0, 0, 1), 10, 6), steel)
        # ugelli di scarico inclinati con bagliore
        C(plate([(-1.72, .92), (-1.80, 1.20), (-2.40, 1.30), (-2.46, 1.02), (-2.2, .90)], s * .20, s * .62, .02), '#3a3d42'); C(box((s * .41, 1.165, -2.435), (.34, .20, .03), (.2, 0, 0), .01), BK)
        for i in range(4): M_(box((s * .41, 1.10 + i * .047, -2.452 + i * .009), (.31, .015, .03), (.2, 0, 0), .003), chrome)
        M_(box((s * .41, 1.165, -2.446), (.30, .16, .008), (.2, 0, 0), .002), blu)
        for i in range(3): M_(torus('spira', (s * .69, 1.02 + .02 * i, -1.62 - i * .11), .055, .055, .014, None, (0, 0, math.pi / 2), 20, 8), gold)
        for k in range(3): C(sweep('cavo', [(s * (.12 + .03 * k), .95, -1.12), (s * (.17 + .05 * k), 1.06 + .03 * k, -1.36), (s * (.22 + .05 * k), 1.10 - .03 * k, -1.62), (s * (.26 + .06 * k), 1.12, -1.80)], .014, None, 1, None, 8, 5), ('#c43c2c', '#d8a93a', '#3b5fa8')[k])
        M_(sweep('banda', [(s * .80, .935, -2.1), (s * .84, .935, -1.5), (s * .845, .925, -1.0)], .012, None, 1.4, (0, 1, 0), 8, 5), blu); M_(sweep('banda2', [(s * .80, .862, .8), (s * .80, .785, 1.4), (s * .77, .668, 2.05)], .011, None, 1.4, (0, 1, 0), 8, 5), blu)
        # porta ad ala di gabbiano: si apre in volo
        A = [(s * .80, .92), (s * .90, 1.42), (s * 1.02, 1.86), (s * 1.10, 1.98)]; D = []
        def lam(z0, z1, ks, th, m, off=0):
            Q = [V(A[k][0], A[k][1], z) for z in (z0, z1) for k in ks]; n = len(ks); N_ = V(s, -.22, 0).normalized(); q = [p + N_ * (off + th) for p in Q] + [p + N_ * off for p in Q]; o = hard(mesh('porta', q, [(i, i + 1, i + n + 1, i + n) for i in range(n - 1)] + [(2 * n + i, 3 * n + i, 3 * n + i + 1, 2 * n + i + 1) for i in range(n - 1)] + [(0, n, 3 * n, 2 * n), (n - 1, 3 * n - 1, 4 * n - 1, 2 * n - 1)] + [(i, 2 * n + i, 2 * n + i + 1, i + 1) for i in range(n - 1)] + [(n + i, n + i + 1, 3 * n + i + 1, 3 * n + i) for i in range(n - 1)]), .008); D.append(M_(o, m) if m is not trim else C(o, DK)); return o
        lam(-.80, .52, (1, 2, 3), .055, steel); lam(-.80, -.62, (0, 1), .045, steel); lam(.36, .52, (0, 1), .045, steel); lam(-.62, .36, (0, 1), .012, glass, .015); lam(-.74, .46, (1, 2), .02, trim, -.02)
        for z in (-.7, .42): D.append(M_(sweep('pistone', [(s * .78, .90, z), (s * .93, 1.55, z)], .014, None, 1, None, 8, 4), chrome))
        D.append(M_(sweep('bordo', [(s * 1.125, 2.0, -.78), (s * 1.125, 2.0, .5)], .013, None, 1, None, 8, 4), blu)); pivot(D, 'ali_L' if s > 0 else 'ali_R', (s * .80, .92, 0))
    M_(sweep('traversa', [(-.68, 1.235, .36), (.68, 1.235, .36)], .022, None, 1.5, (0, 0, 1), 10, 8), steel); M_(mesh('parabrezza', [V(-.73, .85, .755), V(.73, .85, .755), V(.67, 1.225, .368), V(-.67, 1.225, .368)], [(0, 1, 2, 3)]), glass)
    # mascherina, griglia, scritte
    C(box((0, .505, 2.352), (.42, .15, .045), bev=.006), DK)
    for i in range(5): C(box((0, .452 + i * .027, 2.376), (.40, .008, .012), bev=.002), '#3c3e44')
    M_(text('sigla', 'DMC', .105, (0, .507, 2.386), (math.pi / 2, 0, 0), chrome, .006), chrome); C(box((0, .70, -2.366), (.40, .15, .03), bev=.008), '#e8e4d6'); C(text('targa', 'DeLorean', .083, (0, .70, -2.384), (math.pi / 2, 0, math.pi), trim, .003), '#8a2a1c')
    C(text('nome', 'DeLorean', .12, (.52, .378, -2.41), (math.pi / 2, 0, math.pi), trim, .003), '#e9e9ea')
    # griglia sul lunotto e reattore bianco
    for i in range(6): C(box((0, 1.215 - i * .055, -1.06 - i * .125), (1.34 if i < 4 else .34, .02, .13), (-.30, 0, 0), .005), DK)
    C(lathe('reattore', [(.001, 1.0), (.115, 1.0), (.12, 1.03), (.12, 1.24), (.10, 1.27), (.075, 1.28), (.075, 1.36), (.06, 1.385), (.001, 1.39)], None, (0, 0, -1.98), n=36, soft=0), '#e9e7e0'); M_(torus('anello', (0, 1.12, -1.98), .122, .122, .012), chrome); M_(torus('anello', (0, 1.225, -1.98), .121, .121, .008), blu)
    for s in (1, -1): z = 2.42 * s; M_(sweep('luce_bordo', [(-.62, .335, z), (.62, .335, z)], .009, None, 1.6, (0, 1, 0), 8, 6), blu)
    M_(box((0, .795, 1.36), (.012, .008, 1.2), (.088, 0, 0), .002), chrome)
    # interni
    for x in (-.42, .42):
        C(cushion((x, .60, -.36), .56, .58, .18, math.pi / 2), '#3a3b40', soft); C(cushion((x, .90, -.70), .56, .64, .18, .22), '#3a3b40', soft); C(cushion((x, .60, -.32), .30, .44, .20, math.pi / 2), '#5a5b61', soft); C(cushion((x, .90, -.66), .30, .42, .17, .22), '#5a5b61', soft); C(cushion((x, 1.22, -.79), .30, .16, .13, .22), '#3a3b40', soft)
    C(box((0, .74, .54), (1.44, .17, .26), (.15, 0, 0), .04), DK); C(box((0, .60, -.1), (.16, .30, 1.1), bev=.03), '#26272b')
    for i, c in enumerate(('luce_rossa', 'luce_ambra', 'luce_blu')): M_(box((-.30, .80 - i * .035, .405), (.26, .022, .01), (.15, 0, 0), .002), bpy.data.materials[c])      # tre file di cifre luminose
    M_(sweep('ipsilon', [(-.0, .52, .46), (0, .60, .455)], .014, None, 1, None, 8, 4), wht)
    for s in SS: M_(sweep('ipsilon', [(0, .60, .455), (s * .06, .67, .45)], .014, None, 1, None, 8, 4), wht)
    volante('#1c1d21', '#8d9096')
    for nm, z, R, h in (('ruota_ant', 1.4, .39, .15), ('ruota_post', -1.4, .41, .18)):
        L = []; y = (R - .03) / 1.08; c = V(.855, y, z)
        L.append(M_(lathe('g', [(R * .62, -h), (R * .9, -h), (R, -h * .72), (R, h * .72), (R * .9, h), (R * .62, h)], None, c, axis='x', soft=3, n=44), rub)); L.append(M_(lathe('c', [(R * .67, h * .4), (R * .68, h * 1.03), (R * .62, h * 1.05), (R * .58, h * .62), (R * .2, h * .55), (R * .17, h * .9), (.001, h * .95)], None, c, axis='x', soft=0, n=44), chrome))
        for i in range(16):
            a = i / 16 * 2 * math.pi; o = box((h * .78, 0, 0), (.02, R * .40, .030), (0, .5, 0), .004); o.data.transform(Matrix.Rotation(-a, 4, 'X') @ Matrix.Translation(G((0, R * .39, 0)))); o.data.transform(Matrix.Translation(G(c))); L.append(M_(o, chrome))
        L.append(M_(torus('l', (c.x + h * .98, c.y, c.z), R * .645, R * .645, .008, None, (0, 0, math.pi / 2), 36, 6), blu)); pivot(L, nm + '_L', c)

def slitta():
    pa = mat('vernice', '#b3121f', 0.22, 1.0, metal=0.1); pa['tinta'] = 'vernice'; warm = luce('luce_calda', '#ffc465', 2.6); nose = luce('luce_naso', '#ff2a1a', 2.2)
    # fianco: riccio davanti, schienale alto dietro
    top = catmull([(0, 1.06, -1.98), (0, 1.12, -1.80), (0, .98, -1.45), (0, .86, -1.0), (0, .80, -.4), (0, .80, .3), (0, .86, .95), (0, 1.04, 1.45), (0, 1.26, 1.72), (0, 1.40, 1.98), (0, 1.33, 2.20), (0, 1.16, 2.22), (0, 1.10, 2.08)], 6); bot = catmull([(0, .98, 2.02), (0, .86, 1.86), (0, .62, 1.55), (0, .46, 1.05), (0, .42, .3), (0, .42, -.6), (0, .46, -1.2), (0, .62, -1.68), (0, .86, -1.92)], 6)
    ol = [(p.z, p.y) for p in top] + [(p.z, p.y) for p in bot]
    for s in SS:
        M_(plate(ol, s * .76, s * .84, .02), pa); M_(sweep('filo', [(s * .80, p.y, p.z) for p in top[::3]], .034, None, 1.3, (1, 0, 0), 10, 3), gold); M_(sweep('filo2', [(s * .842, p.y - .0 + .05, p.z) for p in bot[4:-3:4]], .014, None, 1.3, (1, 0, 0), 8, 3), gold); M_(ell('riccio', (s * .80, 1.12, 2.06), (.075, .06, .06), None, (0, 0, 0), 20), gold)
        # volute dorate dipinte sul fianco
        for z0, k, d in ((.55, 1, 1), (-.55, 1, -1), (1.32, .8, 1), (-1.35, .8, -1)):
            pts = []
            for i in range(26): a = i / 25 * 3.6 * math.pi; r = .15 * k * (1 - i / 29); pts.append((s * .848, .63 + (.12 if abs(z0) > 1 else 0) + r * math.sin(a), z0 + d * r * math.cos(a)))
            M_(sweep('voluta', pts, lambda t: .013 * (1 - .4 * t), None, 1, (1, 0, 0), 6, 2), gold)
        for z in (-1.0, 0, 1.0): M_(ell('gemma', (s * .85, .62 + (.06 if z else 0), z), (.018, .035, .035), None, (0, 0, 0), 14), gold)
        # pattini
        M_(sweep('pattino', [(s * .72, .20, -2.1), (s * .72, .09, -1.75), (s * .72, .075, -.8), (s * .72, .075, .8), (s * .72, .10, 1.55), (s * .72, .28, 2.10), (s * .72, .62, 2.42), (s * .72, .90, 2.38), (s * .72, .96, 2.18), (s * .72, .84, 2.08), (s * .72, .74, 2.20)], .040, None, .8, (0, 0, 1), 10, 6), gold)
        for z in (-1.3, -.35, .6, 1.4): M_(sweep('gamba', [(s * .72, .09, z - .10), (s * .72, .26, z), (s * .76, .50, z + .02)], .026, None, 1.2, (0, 0, 1), 8, 5), gold); M_(sweep('gamba', [(s * .72, .09, z + .22), (s * .72, .26, z + .06), (s * .76, .50, z + .02)], .022, None, 1.2, (0, 0, 1), 8, 5), gold)
        # lanterne
        c = (s * .90, 1.10, 1.02); C(lathe('l', [(.001, -.10), (.075, -.10), (.075, -.08), (.055, -.075)], None, c, n=6, soft=0), '#3a2a1c'); M_(lathe('l', [(.052, -.08), (.058, .0), (.052, .075)], None, c, n=16, soft=0), glass); M_(ell('fiamma', (c[0], c[1] - .01, c[2]), (.024, .045, .024), None, (0, 0, 0), 14), warm); M_(lathe('l', [(.075, .07), (.08, .085), (.03, .135), (.012, .15), (.001, .15)], None, c, n=6, soft=0), gold); M_(sweep('braccio', [(s * .82, .92, 1.02), (s * .84, 1.22, 1.02), (s * .90, 1.27, 1.02), (s * .90, 1.24, 1.02)], .012, None, 1, None, 8, 5), gold)
    # fondo, cruscotto ricurvo, schienale
    q = [(0, p.y + .03, p.z) for p in bot]; M_(hard(mesh('fondo', [V(x, p[1] + d, p[2]) for d in (0, .05) for p in q for x in (-.77, .77)], [(2 * i + k * 2 * len(q), 2 * i + 1 + k * 2 * len(q), 2 * i + 3 + k * 2 * len(q), 2 * i + 2 + k * 2 * len(q)) for i in range(len(q) - 1) for k in (0, 1)]), .001), pa)
    C(box((0, .505, -.1), (1.5, .03, 1.9)), '#5a3420'); M_(box((0, .78, .66), (1.52, .20, .07), (-.25, 0, 0), .03), pa); M_(sweep('b', [(-.76, .89, .69), (.76, .89, .69)], .028, None, 1, None, 10, 4), gold)
    for x in (-.42, .42):
        C(cushion((x, .60, -.36), .58, .60, .20, math.pi / 2), '#1f5a35', soft); C(cushion((x, .93, -.74), .60, .66, .20, .22), '#1f5a35', soft)
        for i in (-1, 0, 1): M_(ell('bott', (x + i * .15, .98, -.632), (.016, .016, .010), None, (0, 0, 0), 10), gold)
    pel = C(sweep('pelliccia', [(-.74, 1.27, -.84), (-.3, 1.31, -.86), (.3, 1.31, -.86), (.74, 1.27, -.84)], .075, None, 1.1, None, 28, 24), '#fbf7ee', soft); r = random.Random(5)
    for v in pel.data.vertices: v.co += v.normal * (r.random() * .028)
    # il sacco dei regali
    rows = []
    for i in range(20):
        t = i / 19; y = .50 + 1.12 * t; R = .60 * math.sin(math.pi * min(1, .20 + t * .80)) ** .55 + (.10 if t > .93 else 0); R = max(R, .16)
        rows.append([V(math.cos(a) * R * (1.05 + .035 * math.sin(9 * a + 2 * t)) + .05 * t, y + .02 * math.sin(5 * a) * t, -1.42 + math.sin(a) * R * .84 * (1 + .035 * math.sin(11 * a + 3 * t)) - .08 * t) for a in (2 * math.pi * j / 60 for j in range(60))])
    C(mesh('sacco', *grid(rows)), lambda x, y, z: mix(hexc('#6e4526'), hexc('#a5774a'), .5 + .5 * math.sin(9 * math.atan2(z + 1.42, x) + 3 * y)), soft); M_(torus('corda', (.05, 1.52, -1.50), .20, .17, .028, None, (.05, 0, .05), 36, 10), gold)
    def dono(c, s, ry, a, b):
        L = [box((0, 0, 0), s, bev=.012), box((0, 0, 0), (s[0] * .2, s[1] * 1.02, s[2] * 1.02), bev=.004), box((0, 0, 0), (s[0] * 1.02, s[1] * 1.02, s[2] * .2), bev=.004)] + [torus('f', (k * s[0] * .16, s[1] * .5 + .035, 0), s[0] * .16, .035, .014, None, (0, 0, k * .35), 20, 8) for k in (1, -1)]
        for i, o in enumerate(L): o.data.transform(Matrix.Translation(G(c)) @ Matrix.Rotation(ry, 4, 'Z') @ Matrix.Rotation(.12, 4, 'X')); C(o, a if i == 0 else b)
    dono((.05, 1.66, -1.48), (.30, .26, .28), .4, '#1f7a4a', '#f3c13c'); dono((-.22, 1.60, -1.36), (.24, .22, .24), -.3, '#2f66b8', '#ffffff'); dono((.30, 1.58, -1.62), (.22, .30, .22), .9, '#d23a4a', '#fff3d8'); dono((.56, .98, -1.50), (.26, .30, .30), .2, '#f0e6d0', '#c0202e'); dono((-.58, .96, -1.42), (.24, .26, .30), -.2, '#7a3a9a', '#f3c13c'); C(cushion((-.04, 1.80, -1.62), .22, .26, .2), '#a8703c', soft)
    for s in SS: C(ell('orecchio', (-.04 + s * .085, 1.93, -1.60), (.045, .045, .03), None, (0, 0, 0), 14), '#a8703c', soft); C(ell('occhio', (-.04 + s * .045, 1.84, -1.505), (.014, .016, .01), None, (0, 0, 0), 10), '#17110d')
    C(ell('muso', (-.04, 1.785, -1.51), (.05, .04, .04), None, (0, 0, 0), 14), '#e0bb8a', soft)
    for i in range(3): M_(sweep('bastoncino', [(-.36 + i * .02, 1.4, -1.62), (-.40 + i * .02, 1.86, -1.66), (-.46 + i * .02, 1.95, -1.66), (-.53 + i * .02, 1.87, -1.66)], .022, None, 1, None, 10, 6), chrome) if 0 else C(sweep('bastoncino', [(-.36, 1.4, -1.66), (-.40, 1.86, -1.70), (-.46, 1.95, -1.70), (-.53, 1.87, -1.70)], .024, None, 1, None, 12, 14), lambda x, y, z: hexc('#d8202e') if math.sin((y - x) * 62) > 0 else hexc('#fffaf2')) if i == 0 else None
    # ghirlanda con le lucine sul retro
    gh = [(-.78, 1.08, -1.9), (-.4, .90, -2.02), (0, .84, -2.05), (.4, .90, -2.02), (.78, 1.08, -1.9)]; M_(box((0, .90, -1.80), (1.5, .36, .05), (.30, 0, 0), .02), pa); o = C(sweep('ghirlanda', gh, .06, None, 1, None, 18, 18), '#1d5a2c', soft)
    for v in o.data.vertices: v.co += v.normal * (r.random() * .055)
    for i, p in enumerate(catmull(gh, 4)): M_(ell('lucina', (p.x, p.y + .02, p.z - .085), (.022, .022, .022), None, (0, 0, 0), 10), (warm, nose)[i % 2])
    volante('#6a3a20', '#f0b83c')
    # ruote nascoste dentro la slitta (il gioco ne vuole quattro)
    for nm, z in (('ruota_ant', 1.0), ('ruota_post', -1.0)): pivot([M_(ell('w', (.5, .47, z), (.01, .01, .01), None, (0, 0, 0), 6), rub)], nm + '_L', (.5, .47, z))
    # due renne al galoppo
    F, FD, FL = hexc('#8a5a36'), hexc('#5a3820'), hexc('#d9bd96'); LEG = {}
    for s in SS:
        x0 = s * .40; z0 = 3.42; at = lambda x, y, z: (x0 + x, y, z0 + z)
        def pelo(x, y, z): t = smooth((y - .62) / .35); c = mix(FL, mix(F, FD, smooth((y - 1.02) / .22) * .5), t); return mix(c, FL, smooth((z - z0 - .28) / .14) * smooth((1.22 - y) / .2) * .8) if z - z0 < .55 else c
        L = [ell('b', at(0, .84, -.30), (.17, .19, .24)), ell('b', at(0, .85, -.02), (.165, .185, .30)), ell('b', at(0, .87, .22), (.16, .20, .20)), sweep('collo', [at(0, .92, .26), at(0, 1.08, .42), at(0, 1.25, .52)], (.125, .085), None, .85), ell('t', at(0, 1.30, .58), (.082, .088, .12)), sweep('muso', [at(0, 1.29, .62), at(0, 1.225, .80)], (.068, .046), None, 1.1), ell('coda', at(0, .97, -.53), (.045, .07, .06), None, (.5, 0, 0))]
        for e in SS: L += [ell('coscia', at(e * .10, .76, -.34), (.075, .16, .11)), ell('spalla', at(e * .10, .78, .24), (.065, .15, .085))]
        C(fuse('renna', L, .014, 7), pelo, soft)
        for e in SS:
            C(sweep('orecchio', [at(e * .06, 1.36, .54), at(e * .15, 1.41, .50), at(e * .20, 1.40, .48)], lambda t: .035 * (1 - t) ** .6 + .004, None, .6), '#7a4e2e', soft); C(ell('occhio', at(e * .074, 1.315, .645), (.014, .019, .019), None, (0, 0, 0), 14), '#0f0a08')
            hb = [at(e * .045, 1.37, .55), at(e * .12, 1.55, .46), at(e * .22, 1.72, .42), at(e * .21, 1.90, .50)]; C(sweep('corno', hb, lambda t: .020 * (1 - .65 * t), None, 1, None, 8, 6), '#b89a72', soft)
            for a, b in (((e * .10, 1.50, .48), (e * .09, 1.60, .60)), ((e * .165, 1.63, .435), (e * .28, 1.75, .36)), ((e * .215, 1.74, .425), (e * .32, 1.86, .46)), ((e * .22, 1.82, .455), (e * .14, 1.95, .44))): C(sweep('punta', [at(*a), at((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - .015, (a[2] + b[2]) / 2), at(*b)], (.013, .005), None, 1, None, 7, 4), '#c9ac84', soft)
            for z, fr in ((.25, 1), (-.36, 0)):
                k = ('ant' if fr else 'post') + ('_a' if (e * s > 0) == bool(fr) else '_b'); P_ = [at(e * .10, .74, z), at(e * .10, .47, z + (.03 if fr else -.07)), at(e * .10, .22, z + (0 if fr else -.02)), at(e * .10, .09, z + .02)]
                LEG.setdefault(k, []).extend([C(sweep('zampa', P_, lambda t: lerp(.058, .021, min(1, t * 1.7)), None, 1, None, 12, 6), lambda x, y, z: mix(FD, F, smooth((y - .2) / .4)), soft), C(ell('zoccolo', at(e * .10, .055, z + .035), (.034, .045, .046), None, (0, 0, 0), 14), '#1c1512')])
        M_(ell('naso', at(0, 1.225, .845), (.036, .032, .026), None, (0, 0, 0), 18), nose) if s > 0 else C(ell('naso', at(0, 1.225, .84), (.032, .026, .022), None, (0, 0, 0), 18), '#1c1310')
        # finimenti rossi con sonagli
        def cintura(z, y, rx, ry, tilt): return torus('c', at(0, y, z), rx, ry, .017, None, (math.pi / 2 + tilt, 0, 0), 40, 8)
        for o in (cintura(.30, .92, .150, .20, -.55), cintura(-.02, .85, .172, .192, 0)): C(o, '#b3121f')
        for i in range(7): a = math.pi * (1.1 + .8 * i / 6); M_(ell('sonaglio', at(.155 * math.cos(a), .90 + .20 * math.sin(a), .33 + .10 * -math.sin(a)), (.02, .02, .02), None, (0, 0, 0), 12), gold)
        for e in SS: C(sweep('tirella', [at(e * .165, .90, .22), at(e * .18, .86, -.4), (x0 * .9 + e * .17, .80, 2.45), (x0 * .8 + e * .15, .80, 1.78)], .012, None, 1.6, (1, 0, 0), 8, 6), '#7a1a18')
        C(sweep('redini', [at(0, 1.25, .66), at(-s * .10, 1.16, .2), (x0 * .85, 1.22, 2.5), (x0 * .85, 1.02, 1.2), (.42 if s > 0 else .36, 1.0, .34)], .010, None, 1.5, None, 6, 8), '#7a1a18')
    for k, L in LEG.items(): pivot(L, 'zampe_' + k, (0, .74, 3.42 + (.25 if k.startswith('ant') else -.36)))
{'delorean': delorean, 'slitta': slitta}[ID]()
for s in ('_L',):                                # solo per la foto: le altre due ruote
    for o in [o for o in bpy.data.objects if str(o.get('pezzo', '')).startswith('ruota')]: d = o.copy(); d.data = o.data.copy(); d.data.transform(Matrix.Scale(-1, 4, (1, 0, 0))); d.data.flip_normals(); d['pezzo'] = 'scarta'; bpy.context.scene.collection.objects.link(d)
col, lo, hi = gather('kart_' + ID); c, r, cam = studio(lo, hi, '#8fc7dc'); S_ = bpy.context.scene; S_.eevee.taa_render_samples = 16
shot(cam, c, (-.80, -1, .42), r * 4.6, os.path.join(RD, ID + '_fronte.png'), (960, 660)); shot(cam, c, (.75, 1, .45), r * 4.6, os.path.join(RD, ID + '_retro.png'), (960, 660))
save(OUT); print('RISULTATO', ID, 'facce', sum(len(o.data.polygons) for o in col.objects if o.type == 'MESH'), [round(x, 2) for x in hi - lo])
