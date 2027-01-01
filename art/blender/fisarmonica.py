"""Il ponte a fisarmonica della pista Jazz (game/fisarmonica.js): due casse di madreperla e ottone posate sul viale, una ferma e una che scorre; fra le due il mantice, che disegna il gioco.
'fisa_a': la cassa dove si sale, con due piloni (griglia a ventaglio e bottoni) e la cinghia di cuoio che fa da arco sopra la strada. 'fisa_b': quella in fondo, da cui si scende. Disegno originale.
Misure vere, in metri: x di lato, f = in avanti (-y di Blender), h = in su; l'origine e' dove la cassa comincia. python fisarmonica.py -- cartella  ->  fisarmonica.blend, poi modelli.py -- cartella_js 99999 fisarmonica.blend"""
import bpy, bmesh, sys, os, math, random
from math import pi, sin, cos, radians
from mathutils import Vector as V, Matrix
from mathutils.bvhtree import BVHTree
W = sys.argv[sys.argv.index('--') + 1]; os.makedirs(W, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); TAU = 2 * pi
def mat(nome, c, r=.5, m=0., tinta=''):
    a = bpy.data.materials.new(nome); a.use_nodes = True; p = a.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*c, 1); p.inputs['Roughness'].default_value = r; p.inputs['Metallic'].default_value = m
    n = a.node_tree.nodes.new('ShaderNodeVertexColor'); n.layer_name = 'Col'; a['tinta'] = tinta; a['base'] = c; return a
PERLA = mat('perla', (1, 1, 1), .28, 0, 'perla'); OTTONE = mat('ottone', (.74, .43, .125), .26, 1.); NOCE = mat('noce', (.075, .030, .014), .40); TELA = mat('tela', (.045, .010, .014), .95); CUOIO = mat('cuoio', (.27, .088, .026), .62); BOTTONE = mat('bottone', (.84, .78, .68), .22); FILO = mat('filo', (.72, .55, .32), .8)
COL = None; S0, H0, LR, LC, MEZZO = None, 1.5, 7., 9., 11.5 # the height of the cases, how long is the slope, how long the case, half the width of the road on it
def nuova(nome): global COL; COL = bpy.data.collections.new('modello_' + nome); bpy.context.scene.collection.children.link(COL); COL['triangoli'] = 99999
def ogg(bm, m, smusso=0., passi=2, piega=32):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if smusso: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > radians(50)], offset=smusso, segments=passi, profile=.5, affect='EDGES', clamp_overlap=True)
    me = bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('o', me); COL.objects.link(o); me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.set_sharp_from_angle(angle=radians(piega)); w = o.modifiers.new('n', 'WEIGHTED_NORMAL'); w.keep_sharp = True; w.weight = 60; return o
def taglia(bm, asse, passo):
    a = [v.co[asse] for v in bm.verts]; q = min(a) + passo
    while q < max(a) - passo * .4: n = V((0, 0, 0)); n[asse] = 1; c = V((0, 0, 0)); c[asse] = q; bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=c, plane_no=n); q += passo
def box(x0, x1, f0, f1, h0, h1, m, smusso=.08, passo=0, asse=2, passi=2):
    x0, x1 = sorted((x0, x1)); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = V((x0 + (v.co.x + .5) * (x1 - x0), -f1 + (v.co.y + .5) * (f1 - f0), h0 + (v.co.z + .5) * (h1 - h0)))
    if smusso: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=smusso, segments=passi, profile=.5, affect='EDGES', clamp_overlap=True)
    if passo: taglia(bm, asse, passo)
    return ogg(bm, m)
def giro(P, n, m, M=None, piega=32):
    bm = bmesh.new(); A = []
    for r, z in P: A.append([bm.verts.new((r * cos(a), r * sin(a), z)) for a in [i / n * TAU for i in range(n)]] if r > 1e-5 else [bm.verts.new((0, 0, z))])
    for a, b in zip(A, A[1:]):
        for i in range(n):
            j = (i + 1) % n; q = ([a[i], a[j]] if len(a) > 1 else [a[0]]) + ([b[j], b[i]] if len(b) > 1 else [b[0]])
            if len(q) > 2: bm.faces.new(q)
    for a, s in ((A[0], -1), (A[-1], 1)):
        if len(a) > 1: bm.faces.new(a if s > 0 else a[::-1])
    if M: bm.transform(M)
    return ogg(bm, m, piega=piega)
def tubo(P, r, m, k=8): # a rod along a line of (x, f, h)
    P = [V((x, -f, h)) for x, f, h in P]; bm = bmesh.new(); A = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); a = t.cross(V((0, 1, 0))); a = a.normalized() if a.length > .05 else V((1, 0, 0)); b = a.cross(t).normalized(); A.append([bm.verts.new(p + a * (r * cos(q)) + b * (r * sin(q))) for q in [j / k * TAU for j in range(k)]])
    for a, b in zip(A, A[1:]): [bm.faces.new((a[j], a[(j + 1) % k], b[(j + 1) % k], b[j])) for j in range(k)]
    bm.faces.new(A[0][::-1]); bm.faces.new(A[-1]); return ogg(bm, m, piega=50)
lis = lambda t: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, t)))
def cassa(R): # the slope that one drives on; R(f) = its height at f
    F = [LC * i / 18 for i in range(19)]; X = [-MEZZO + 2 * MEZZO * i / 12 for i in range(13)]; bm = bmesh.new(); T = [[bm.verts.new((x, -f, R(f))) for x in X] for f in F]
    for i in range(18): [bm.faces.new((T[i][j], T[i][j + 1], T[i + 1][j + 1], T[i + 1][j])) for j in range(12)]
    ogg(bm, PERLA, piega=60)
    for s in (1, -1): # its sides, with a brass edge that goes up with it
        bm = bmesh.new(); A = [(bm.verts.new((s * MEZZO, -f, R(f))), bm.verts.new((s * MEZZO, -f, -.1))) for f in F]; [bm.faces.new((a[0], b[0], b[1], a[1])) for a, b in zip(A, A[1:])]; ogg(bm, NOCE); tubo([(s * (MEZZO + .02), f, R(f) + .02) for f in F], .16, OTTONE, 8)
    def nastro(P, w, m=OTTONE, su=.03): # inlaid strips that lie on the slope: P = [(x, f)]
        bm = bmesh.new(); A = []
        for i, (x, f) in enumerate(P): a, b = P[max(0, i - 1)], P[min(len(P) - 1, i + 1)]; t = V((b[0] - a[0], b[1] - a[1])).normalized(); k = w / 2 if not callable(w) else w(i / (len(P) - 1)) / 2; A.append([bm.verts.new((x + s * k * t.y, -(f - s * k * t.x), R(min(LC, max(0, f - s * k * t.x))) + su)) for s in (1, -1)])
        for a, b in zip(A, A[1:]): bm.faces.new((a[0], a[1], b[1], b[0]))
        o = ogg(bm, m); me = o.data
        if sum(p.normal.z for p in me.polygons) < 0: me.flip_normals()
    return nastro
def bottoni(x0, f, h, righe, colonne, px, ph, r): # holes with a brass rim: the buttons themselves, which go in and out, are of the game
    for i in range(righe):
        for j in range(colonne): M = Matrix.Translation((x0 + (j - (colonne - 1) / 2) * px, -f, h + i * ph)) @ Matrix.Rotation(-pi / 2, 4, 'X') @ Matrix.Rotation(pi, 4, 'X'); giro([(r + .13, .0), (r + .13, .10), (r + .04, .14), (r, .06), (r, .0)], 20, OTTONE, M)
# ================= LA CASSA DOVE SI SALE =================
nuova('jazz_fisa_a'); R = lambda f: H0 * lis(f / LR); N = cassa(R)
for a in (-62, -46, -30, -15, 0, 15, 30, 46, 62): # rays of brass that open from the middle of the lower edge
    t = math.tan(radians(a)); P = [(t * (f + 2.6), f) for f in [1.5 + 5.6 * i / 10 for i in range(11)]]; P = [p for p in P if abs(p[0]) < MEZZO - .5]
    if len(P) > 2: N(P, lambda k: .09 + .22 * k)
N([(-MEZZO + .3 + (2 * MEZZO - .6) * i / 20, 7.55) for i in range(21)], .34); N([(-MEZZO + .3 + (2 * MEZZO - .6) * i / 20, .55) for i in range(21)], .16)
for s in (1, -1):
    X = lambda a: s * a; c = (11.75 + 16.35) / 2
    box(X(11.7), X(16.55), .9, 8.8, -.2, .75, NOCE, .12); box(X(11.78), X(16.47), 1.0, 8.72, .75, .93, OTTONE, .05)
    box(X(11.9), X(16.3), 1.2, 8.6, .9, 6.7, PERLA, .34, .95, passi=3); box(X(12.1), X(16.1), 1.38, 8.4, 6.66, 6.88, OTTONE, .06); box(X(12.4), X(15.8), 1.75, 8.0, 6.8, 7.55, PERLA, .24, passi=3); box(X(12.6), X(15.6), 1.95, 7.8, 7.5, 7.68, OTTONE, .05); box(X(12.95), X(15.25), 2.4, 7.3, 7.6, 8.2, PERLA, .2, passi=3)
    x = s * 14.1 # the grille: a fan of brass over dark cloth, with the buttons under it
    bm = bmesh.new(); k = 26; A = [bm.verts.new((x + 1.78 * cos(pi * i / k), -1.17, 4.35 + 1.78 * sin(pi * i / k))) for i in range(k + 1)]; bm.faces.new(A); ogg(bm, TELA)
    tubo([(x + 1.84 * cos(pi * i / 26), 1.13, 4.35 + 1.84 * sin(pi * i / 26)) for i in range(27)], .13, OTTONE); tubo([(x - 1.96, 1.13, 4.33), (x + 1.96, 1.13, 4.33)], .13, OTTONE)
    for a in range(1, 8): q = pi * a / 8; bm = bmesh.new(); u, w = V((cos(q), 0, sin(q))), V((-sin(q), 0, cos(q))); P = [(.34, .035), (1.72, .15), (1.72, -.15), (.34, -.035)]; A = [[bm.verts.new(V((x, -1.15 + d, 4.35)) + u * l + w * t) for l, t in P] for d in (.13, 0)]; bm.faces.new(A[0]); [bm.faces.new((A[0][i], A[1][i], A[1][(i + 1) % 4], A[0][(i + 1) % 4])) for i in range(4)]; ogg(bm, OTTONE, piega=20)
    tubo([(x + .98 * cos(pi * i / 16), 1.06, 4.35 + .98 * sin(pi * i / 16)) for i in range(17)], .06, OTTONE, 6)
    giro([(.42, -.02), (.42, .10), (.30, .18), (0, .20)], 20, OTTONE, Matrix.Translation((x, -1.14, 4.42)) @ Matrix.Rotation(pi / 2, 4, 'X')); bottoni(x, 1.19, 1.62, 3, 3, 1.3, 1.02, .40)
    for f in (3.1, 4.3, 5.5, 6.7): box(X(11.72), X(11.95), f - .42, f + .42, 2.35, 5.6, OTTONE, .07); box(X(11.66), X(11.80), f - .26, f + .26, 3.7, 4.5, BOTTONE, .06) # the stops, on the side of the road
    for h in (2.02, 5.95): box(X(11.80), X(11.97), 2.2, 7.6, h, h + .12, OTTONE, .03)
    for f0, f1 in ((8.55, 9.05),): box(X(11.45), X(12.95), f0, f1, -.1, 2.35, NOCE, .09); box(X(11.50), X(13.02), f0 + .12, f1 - .12, 2.28, 2.46, OTTONE, .04) # where the bellows begin
# the leather strap, from one tower to the other: under it goes the road
def arco(t): a = pi * t; return 13.9 * cos(a), 7.9 + 8.2 * sin(a) ** .82
n = 48; bm = bmesh.new(); A = []
for i in range(n + 1):
    t = i / n; x, h = arco(t); x1, h1 = arco(max(0, t - .01)); x2, h2 = arco(min(1, t + .01)); d = V((x2 - x1, 0, h2 - h1)).normalized(); nn = V((-d.z, 0, d.x)) * (1 if d.x < 0 else 1); nn = nn if nn.z * 1 + abs(nn.x) * 0 >= 0 else -nn; w = 1.25 - .30 * sin(pi * t); A.append([bm.verts.new(V((x, -4.85 + s * w, h)) + nn * q) for s, q in ((-1, .05), (-.86, .15), (0, .20), (.86, .15), (1, .05), (1, -.05), (-1, -.05))])
for a, b in zip(A, A[1:]): [bm.faces.new((a[j], a[(j + 1) % 7], b[(j + 1) % 7], b[j])) for j in range(7)]
bm.faces.new(A[0]); bm.faces.new(A[-1][::-1]); ogg(bm, CUOIO, piega=40)
for s in (-1, 1): # the stitches, two light lines along its edges
    P = []
    for i in range(1, 120):
        if i % 3 == 0: continue
        P.append(i / 120)
    bm = bmesh.new()
    for i in range(2, 118, 3):
        V_ = []
        for t in (i / 120, (i + 1.7) / 120): x, h = arco(t); x1, h1 = arco(t - .004); x2, h2 = arco(t + .004); d = V((x2 - x1, 0, h2 - h1)).normalized(); nn = V((-d.z, 0, d.x)); nn = nn if nn.z >= 0 else -nn; w = (1.25 - .30 * sin(pi * t)) * .74 * s; V_.append([V((x, -4.85 + w + e, h)) + nn * .20 for e in (-.035, .035)])
        bm.faces.new([bm.verts.new(p) for p in (V_[0][0], V_[0][1], V_[1][1], V_[1][0])])
    o = ogg(bm, FILO)
    for p in o.data.polygons: pass
    if sum(p.normal.z for p in o.data.polygons) < 0: o.data.flip_normals()
for s in (1, -1):
    box(s * 12.9, s * 15.1, 3.3, 6.4, 7.9, 8.5, OTTONE, .12); [giro([(.22, 0), (.22, .05), (.12, .14), (0, .16)], 12, OTTONE, Matrix.Translation((s * 14.1 + a, -4.85 + b, 8.48))) for a in (-.75, .75) for b in (-1.2, 1.2)]
for t in (.13, .87): # a brass keeper on each side of it
    x, h = arco(t); x1, h1 = arco(t - .01); x2, h2 = arco(t + .01); a = math.atan2(h2 - h1, x2 - x1); M = Matrix.Translation((x, -4.85, h + .04)) @ Matrix.Rotation(-a, 4, 'Y'); w = 1.38
    for p, q in (((-w), 0), (w, 0)): bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); [setattr(v, 'co', V((v.co.x * .75, v.co.y * .16 + p, v.co.z * .5))) for v in bm.verts]; bm.transform(M); ogg(bm, OTTONE, .05)
    for q in (-.3, .3): bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); [setattr(v, 'co', V((v.co.x * .16 + q, v.co.y * 2 * w, v.co.z * .14 + .24))) for v in bm.verts]; bm.transform(M); ogg(bm, OTTONE, .05)
# ================= LA CASSA IN FONDO =================
nuova('jazz_fisa_b'); R = lambda f: H0 * lis((LC - f) / LR); N = cassa(R); N([(-MEZZO + .3 + (2 * MEZZO - .6) * i / 20, LC - 7.55) for i in range(21)], .34); N([(-MEZZO + .3 + (2 * MEZZO - .6) * i / 20, LC - .55) for i in range(21)], .16)
for a in (-56, -34, -12, 12, 34, 56): t = math.tan(radians(a)); P = [(t * (LC - f + 2.6), f) for f in [LC - 1.5 - 5.6 * i / 10 for i in range(11)]]; P = [p for p in P if abs(p[0]) < MEZZO - .5]; N(P, lambda k: .09 + .22 * k)
for s in (1, -1):
    X = lambda a: s * a; box(X(11.45), X(12.95), -.05, .45, -.1, 2.35, NOCE, .09); box(X(11.50), X(13.02), .07, .33, 2.28, 2.46, OTTONE, .04)
    box(X(11.7), X(14.75), .4, 8.2, .25, .75, NOCE, .1); box(X(11.85), X(14.6), .55, 8.0, .7, 2.9, PERLA, .30, 1.1, passi=3); box(X(12.05), X(14.4), .8, 7.75, 2.86, 3.02, OTTONE, .05); box(X(12.3), X(14.15), 1.1, 7.4, 2.96, 3.5, PERLA, .2, passi=3)
    for i in range(6): giro([(.34, 0), (.34, .12), (.26, .2), (0, .24)], 16, BOTTONE, Matrix.Translation((s * 13.22 + (.42 if i % 2 else -.42), -(1.9 + i * .92), 3.48)))
    for f in (2.1, 6.6): giro([(.46, -.16), (.46, .16), (.30, .2), (.12, .24), (0, .24)], 18, OTTONE, Matrix.Translation((s * 14.1, -f, .40)) @ Matrix.Rotation(s * pi / 2, 4, 'Y'))
# ================= LA LUCE DEL CIELO, negli angoli meno =================
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); g_ = [V((math.sqrt(1 - z * z) * cos(a), math.sqrt(1 - z * z) * sin(a), z)) for z, a in [(1 - 2 * (i + .5) / 220, i * 2.39996) for i in range(220)]]
for C in bpy.data.collections:
    if not C.name.startswith('modello_'): continue
    vs, fs = [], []
    for o in C.objects: me = o.evaluated_get(dg).to_mesh(); n = len(vs); vs += [v.co.copy() for v in me.vertices]; fs += [[n + i for i in p.vertices] for p in me.polygons]
    n = len(vs); vs += [V((x, y, -.02)) for x, y in ((-90, -90), (90, -90), (90, 90), (-90, 90))]; fs.append([n, n + 1, n + 2, n + 3]); T = BVHTree.FromPolygons(vs, fs)
    for o in C.objects:
        me = o.data; ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); B = me.materials[0]['base']; pe = me.materials[0].name == 'perla'
        for v in me.vertices:
            N_ = v.normal; q = v.co + N_ * .035; su = tot = 0.
            for d in g_:
                c = d.dot(N_)
                if c <= .03: continue
                w = max(0, c * (.62 + .38 * d.z)); tot += w; h = T.ray_cast(q, d, 9.)
                su += w * (1. if d.z > -.05 else .55) if h[0] is None else w * .34 * min(1, h[3] / 9.)
            ao = min(1, su / max(tot, 1e-4) * 1.12); ca.data[v.index].color = (*[x * (.30 + .70 * ao) for x in B], 1)
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/fisarmonica.blend', compress=True); print('RISULTATO', {c.name: sum(len(o.data.polygons) for o in c.objects if o.type == 'MESH') for c in bpy.data.collections})
