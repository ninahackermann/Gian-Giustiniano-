"""Cresta Volante (il kart con l'id delorean: i salvataggi vecchi restano buoni) e Slitta di Babbo Natale. Coordinate del gioco (x sinistra, y alto, z avanti), non accorciate.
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

def cresta():
    """Cresta Volante: una roadster panciuta coi colori della calopsita. Muso giallo, guance arancio, barra bianca sulle ali, cresta sul parabrezza e coda di penne; in volo apre due ali vere"""
    gr = mat('vernice', '#8f9ab4', 0.26, 0.9, metal=0.15); gr['tinta'] = 'vernice'; wht = luce('luce_bianca', '#fff3dc', 2.2); amb = luce('luce_ambra', '#ff8a2a', 1.4); GI, AR, BI, GS, GC, DK = '#ffd23c', '#ff8430', '#fbf7ec', '#5d6780', '#aab3c8', '#23252e'
    W = curve([(-2.44, .30), (-2.32, .56), (-2.05, .78), (-1.5, .90), (-.9, .93), (0, .92), (.8, .92), (1.5, .92), (1.95, .85), (2.22, .68), (2.38, .44), (2.46, .22)]); T = curve([(-2.44, .70), (-2.25, .83), (-1.7, .97), (-1.2, 1.01), (-.98, .97), (-.5, .91), (.3, .89), (.66, .92), (1.0, .93), (1.5, .87), (1.95, .76), (2.25, .66), (2.46, .55)]); B = curve([(-2.44, .56), (-2.2, .40), (-1.8, .30), (-1.0, .26), (1.6, .26), (2.0, .30), (2.3, .39), (2.46, .47)]); N_ = 15
    def pt(z, a, s=1, off=0.0):      # punto sulla carrozzeria: a da -90 (sotto) a +90 (sopra)
        w, t, b = W(z), T(z), B(z); q = math.radians(a); c, r = abs(math.cos(q)), math.sin(q); e = 2 / 2.7; return V(s * (w + off) * c ** e, (t + b) / 2 + ((t - b) / 2 + off) * math.copysign(abs(r) ** e, r), z)
    def nr(z, a, s=1): d = (pt(z, a + 3, s) - pt(z, a - 3, s)).cross(pt(z + .04, a, s) - pt(z - .04, a, s)).normalized(); return d if d.dot(V(s * math.cos(math.radians(a)), math.sin(math.radians(a)), 0)) > 0 else -d
    def pelle(name, rows, s, m=None): o = mesh(name, *grid(rows if s > 0 else [r[::-1] for r in rows], False)); return M_(o, m) if m else o
    AA = [-90 + 180 * j / N_ for j in range(N_ + 1)]; ZF = [.66, .8, 1.0, 1.15, 1.3, 1.5, 1.65, 1.8, 1.95, 2.08, 2.18, 2.25, 2.32, 2.38, 2.42, 2.46]
    for s in SS:
        pelle('scocca', [[pt(z, a, s) for a in AA] for z in ZF], s, gr); pelle('scocca', [[pt(z, a, s) for a in AA] for z in (-2.44, -2.38, -2.3, -2.18, -2.05, -1.85, -1.6, -1.35, -1.15, -.98)], s, gr)
        def lato(z):      # fianco dell'abitacolo, col bordo arrotondato che scende dentro
            P = [p for p in (pt(z, a, s) for a in AA[:-1]) if abs(p.x) > .70 or p.y < (T(z) + B(z)) / 2]; y = P[-1].y; return P + [V(s * .735, y + .012, z), V(s * .705, y - .012, z), V(s * .700, .42, z)]
        R = [lato(z) for z in (-.98, -.75, -.5, -.25, 0, .25, .5, .66)]; n = min(len(r) for r in R); pelle('scocca', [r[-n:] for r in R], s, gr)
        # maschera gialla sul muso, coi bordi a piumetta; guancia arancio; occhi-faro
        rows = [[pt(lerp(1.74 - .62 * smooth((a + 20) / 110) - .075 * abs(math.sin(math.radians(a - 90) * 3.0)), 2.462, i / 26), a, s, .016 * smooth(i / 1.6)) for a in (-36 + 126 * j / 60 for j in range(61))] for i in range(27)]; C(pelle('maschera', rows, s), GI)
        for z, a, r, th, k in ((1.985, 8, .150, .020, AR), (1.985, 8, .168, .012, BI)): p, d = pt(z, a, s, .006), nr(z, a, s); o = ell('guancia', (0, 0, 0), (r, r, th), None, (0, 0, 0), 32); o.data.transform(Matrix.Translation(G(p)) @ Vector((0, -1, 0)).rotation_difference(G(d).normalized()).to_matrix().to_4x4()); C(o, k)
        p = pt(2.20, 38, s, .0); d = (nr(2.20, 38, s) + V(0, -.25, 1.1)).normalized(); o = lathe('faro', [(.001, .050), (.075, .046), (.105, .030), (.118, .0), (.112, -.08)], None, (0, 0, 0), n=36, soft=3); o.data.transform(Matrix.Translation(G(p)) @ Vector((0, 0, 1)).rotation_difference(G(d)).to_matrix().to_4x4()); M_(o, wht); T_ = lambda q: (o_ := q, o_.data.transform(Matrix.Translation(G(p)) @ Vector((0, 0, 1)).rotation_difference(G(d)).to_matrix().to_4x4()))[0]; C(T_(ell('pupilla', (0, .038, 0), (.076, .024, .076), None, (0, 0, 0), 28)), '#1d1712'); C(T_(ell('riflesso', (-.024, .056, -.030), (.022, .009, .022), None, (0, 0, 0), 14)), '#ffffff'); o = torus('ghiera', (0, 0, 0), .122, .122, .019, None, (0, 0, 0), 36, 10); o.data.transform(Matrix.Translation(G(p + d * .006)) @ Vector((0, 0, 1)).rotation_difference(G(d)).to_matrix().to_4x4()); M_(o, chrome)
        # barra bianca dell'ala sul fianco, parafanghi che sporgono, pedana
        C(mesh('barra', *grid([[pt(z, a, s, .009 + .004 * math.sin(math.pi * q)) for q, a in ((0, 10 + 5 * u), (.33, 24 + 3 * u), (.66, 37 - 2 * u), (1, 48 - 8 * u))][::s] for u, z in ((abs(2 * i / 20 - 1) ** 3, lerp(-1.02, .74, i / 20)) for i in range(21))], False)), BI)
        for wz in (1.4, -1.4):
            q = [V(s * (.90 + .10 * math.sin(math.pi * i / 14)), .36 + .50 * math.sin(math.pi * (i / 14 * 1.04 - .02)), wz + .575 * math.cos(math.pi * i / 14)) for i in range(15)]; M_(sweep('parafango', q, lambda t: .030 + .075 * math.sin(math.pi * t) ** .6, None, 1.9, (s, .25, 0), 14, 3), gr)
        C(sweep('pedana', [(s * .90, .335, .86), (s * .955, .315, 0), (s * .90, .335, -.86)], .038, None, 1.6, (0, 1, 0), 10, 6), DK)
        # scarichi come prima, ma piccoli e tondi; fanalini arancio
        M_(sweep('scarico', [(s * .30, .62, -2.10), (s * .37, .86, -2.32), (s * .41, 1.10, -2.46)], (.050, .058), None, 1, None, 14, 5), chrome); C(ell('buco', (s * .413, 1.122, -2.468), (.044, .012, .040), None, (-.5, 0, 0), 18), DK); p = pt(-2.24, 20, s, .0); M_(ell('stop', p, (.070, .070, .040), None, (0, 0, 0), 24), amb); M_(torus('ghiera2', p + V(0, 0, -.012), .074, .074, .013, None, (math.pi / 2, 0, 0), 30, 8), chrome)
        # specchietti a goccia
        M_(sweep('gambo', [(s * .76, .93, .70), (s * .90, 1.02, .74)], .013, None, 1, None, 8, 3), chrome); C(ell('specchio', (s * .95, 1.05, .74), (.085, .058, .050)), GI); M_(ell('vetrino', (s * .95, 1.05, .700), (.066, .043, .012)), chrome)
        # ALI: si aprono solo in volo. Sette remiganti, copritrici, la barra bianca
        D = []; A0 = V(s * .86, .86, -.06)
        for k in range(8):
            t = k / 7; d = V(s * (1.0 - .62 * t), .46 - .30 * t, .16 - 1.02 * t).normalized(); L = lerp(1.32, .92, t); q0 = A0 + V(s * .10 * (1 - t), .05 * (1 - t), -.62 * t); w = lambda u, L=L: .012 + .122 * math.sin(math.pi * min(1, .10 + .86 * u)) ** .55; pp = [q0, q0 + d * L * .5 + V(0, .10, 0), q0 + d * L + V(0, .05, -.05)]; D.append(C(sweep('remigante', pp, w, None, .16, (0, 1, .15), 12, 8), GS if k % 2 else '#6d7891'))
            if k < 7: d2 = (d + V(0, .05, .03)).normalized(); D.append(C(sweep('copritrice', [q0 + V(0, .035, .02), q0 + d2 * L * .30 + V(0, .085, .01), q0 + d2 * L * .58 + V(0, .085, -.01)], lambda u: .012 + .118 * math.sin(math.pi * min(1, .12 + .84 * u)) ** .55, None, .16, (0, 1, .15), 12, 6), BI if k < 5 else GC))
        D.append(M_(sweep('braccio', [A0 + V(-s * .04, 0, -.55), A0, A0 + V(s * .52, .27, .10), A0 + V(s * 1.16, .56, .16)], (.060, .026), None, 1, None, 14, 6), gr)); pivot(D, 'ali_L' if s > 0 else 'ali_R', (s * .80, .86, 0))
    # becco, targa, stemma-piuma sul cofano
    C(fuse('becco', [ell('b', (0, .555, 2.440), (.150, .100, .105)), ell('b', (0, .500, 2.520), (.092, .085, .070)), sweep('b', [(0, .54, 2.50), (0, .475, 2.590), (0, .385, 2.575), (0, .345, 2.545)], (.074, .014))], .008, 4), lambda x, y, z: mix(hexc('#8b8276'), hexc('#d9cdb8'), smooth((y - .38) / .18))); [C(ell('narice', (s * .052, .608, 2.520), (.016, .012, .010), None, (0, 0, 0), 12), DK) for s in SS]
    C(box((0, .275, 2.265), (.46, .115, .03), bev=.012), BI); C(text('targa', 'PULLI', .092, (0, .275, 2.283), (math.pi / 2, 0, 0), trim, .003), '#33405f'); C(box((0, .53, -2.452), (.46, .115, .03), bev=.012), BI); C(text('targa', 'PULLI', .092, (0, .53, -2.470), (math.pi / 2, 0, math.pi), trim, .003), '#33405f')
    # cresta sul parabrezza: cinque penne che si alzano e si piegano indietro
    M_(sweep('cornice', [(-.755, .90, .74), (-.735, 1.10, .60), (-.62, 1.255, .46), (-.32, 1.30, .41), (0, 1.31, .40), (.32, 1.30, .41), (.62, 1.255, .46), (.735, 1.10, .60), (.755, .90, .74)], .024, None, 1.2, (0, .5, 1), 12, 6), chrome)
    gl = [[V(x * lerp(1.0, .90, t), lerp(.90, 1.29 - .055 * abs(x / .74) ** 3 * 1.6, t), lerp(.76 - .05 * abs(x), .42 + .06 * abs(x), t)) for x in (-.74 + 1.48 * j / 12 for j in range(13))] for t in (0, .33, .66, 1)]; M_(mesh('parabrezza', *grid(gl, False)), glass)
    for k, (a, L) in enumerate(((0, .52), (.20, .45), (-.20, .45), (.42, .34), (-.42, .34))):
        b = V(.10 * a / .2 if a else 0, 1.315, .40 - .05 * abs(a)); C(sweep('cresta', [b, b + V(a * .32, .56 * L, .06 * L), b + V(a * .62, .98 * L, -.30 * L), b + V(a * .80, 1.10 * L, -.74 * L)], lambda u: .009 + .056 * math.sin(math.pi * min(1, .12 + .84 * u)) ** .7, None, .36, (0, .35, 1), 12, 7), lambda x, y, z, L=L: mix(hexc('#ffc21f'), hexc('#fff0a6'), smooth((y - 1.36) / (.95 * L))))
    # coda di penne lunghe e copricoda
    for k, a in enumerate((0, .16, -.16, .33, -.33, .50, -.50)):
        b = V(a * .75, .800 - .012 * k, -2.02); L = .98 - .30 * abs(a) * 1.4; C(sweep('coda', [b, b + V(a * .16, .12, -L * .48), b + V(a * .30, .30, -L)], lambda u: .012 + .092 * math.sin(math.pi * min(1, .16 + .80 * u)) ** .5, None, .20, (0, 1, .2), 12, 7), (GS, '#7d88a2', '#7d88a2', GC, GC, BI, BI)[k])
    C(ell('copricoda', (0, .80, -2.06), (.34, .115, .22)), GC)
    # interni
    C(box((0, .40, -.16), (1.42, .04, 1.66)), '#2a2b30', soft); C(box((0, .62, .655), (1.44, .44, .03)), DK); C(box((0, .62, -.975), (1.44, .44, .03)), DK)
    for x in (-.42, .42):
        C(cushion((x, .60, -.36), .56, .58, .18, math.pi / 2), GI, soft); C(cushion((x, .92, -.70), .56, .68, .18, .22), GI, soft); C(cushion((x, .60, -.32), .30, .44, .20, math.pi / 2), BI, soft); C(cushion((x, .92, -.655), .30, .46, .17, .22), BI, soft); [C(ell('guancetta', (x + q * .20, 1.20, -.735), (.062, .062, .030), None, (-.22, 0, 0), 20), AR) for q in SS]
    C(box((0, .79, .56), (1.40, .20, .22), (.15, 0, 0), .05), GS); C(box((0, .60, -.1), (.16, .28, 1.1), bev=.04), DK)
    for x in (-.14, .14): M_(torus('strumento', (x, .835, .438), .072, .072, .012, None, (math.pi / 2 + .15, 0, 0), 26, 8), chrome); C(ell('quadrante', (x, .835, .440), (.066, .066, .010), None, (.15, 0, 0), 22), BI); C(sweep('lancetta', [(x, .825, .427), (x + .030, .868, .420)], .006, None, 1, None, 6, 2), AR)
    volante('#3a3f52', GI)
    for nm, z, R, h in (('ruota_ant', 1.4, .39, .13), ('ruota_post', -1.4, .41, .155)):
        L = []; y = (R - .03) / 1.08; c = V(.865, y, z); L.append(M_(lathe('g', [(R * .62, -h), (R * .9, -h), (R, -h * .60), (R, h * .60), (R * .9, h), (R * .62, h)], None, c, axis='x', soft=5, n=48), rub)); L.append(C(lathe('fianco', [(R * .60, h * 1.005), (R * .66, h * 1.045), (R * .78, h * 1.045), (R * .84, h * 1.0)], None, c, axis='x', soft=3, n=48), BI)); L.append(M_(lathe('c', [(R * .62, h * .6), (R * .61, h * 1.0), (R * .54, h * .92), (R * .30, h * 1.06), (.001, h * 1.12)], None, c, axis='x', soft=3, n=44), chrome)); L.append(C(ell('mozzo', (c.x + h * 1.08, c.y, c.z), (.030, R * .20, R * .20), None, (0, 0, 0), 24), AR))
        for i in range(8): a = 2 * math.pi * i / 8; L.append(C(sweep('petalo', [(c.x + h * 1.03, c.y + math.cos(a) * R * .22, c.z + math.sin(a) * R * .22), (c.x + h * 1.02, c.y + math.cos(a) * R * .52, c.z + math.sin(a) * R * .52)], lambda u: .010 + .026 * math.sin(math.pi * min(1, .15 + .75 * u)), None, .35, (1, 0, 0), 10, 3), GI))
        pivot(L, nm + '_L', c)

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
{'delorean': cresta, 'slitta': slitta}[ID]()
for s in ('_L',):                                # solo per la foto: le altre due ruote
    for o in [o for o in bpy.data.objects if str(o.get('pezzo', '')).startswith('ruota')]: d = o.copy(); d.data = o.data.copy(); d.data.transform(Matrix.Scale(-1, 4, (1, 0, 0))); d.data.flip_normals(); d['pezzo'] = 'scarta'; bpy.context.scene.collection.objects.link(d)
col, lo, hi = gather('kart_' + ID); c, r, cam = studio(lo, hi, '#8fc7dc'); S_ = bpy.context.scene; S_.eevee.taa_render_samples = 16
shot(cam, c, (-.80, -1, .42), r * 4.6, os.path.join(RD, ID + '_fronte.png'), (960, 660)); shot(cam, c, (.75, 1, .45), r * 4.6, os.path.join(RD, ID + '_retro.png'), (960, 660))
save(OUT); print('RISULTATO', ID, 'facce', sum(len(o.data.polygons) for o in col.objects if o.type == 'MESH'), [round(x, 2) for x in hi - lo])
