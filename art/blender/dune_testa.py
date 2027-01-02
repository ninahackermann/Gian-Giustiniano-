"""La testa del verme del deserto (game/verme.js): un labbro di roccia, un collare di placche, due occhi assonnati, le guance arancioni e la cresta: il piu' grande parente di pietra della calopsita. Dentro la bocca, un diaframma di dodici lamine. Disegno originale.
Metri veri: f = in avanti (-y di Blender), h = in su; l'origine e' il centro della bocca. python testa.py -- cartella -> testa.blend (dune_testa e dune_lamina), poi modelli.py"""
import bpy, bmesh, sys, os, math, random
from math import pi, sin, cos, radians
from mathutils import Vector as V, Matrix, noise
from mathutils.bvhtree import BVHTree
W = sys.argv[sys.argv.index('--') + 1]; os.makedirs(W, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); TAU = 2 * pi; R_ = random.Random(4)
def mat(nome, c, r=.8, tinta='', e=0., coat=0.):
    q = bpy.data.materials.new(nome); q.use_nodes = True; p = q.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*c, 1); p.inputs['Roughness'].default_value = r; p.inputs['Emission Strength'].default_value = e; p.inputs['Coat Weight'].default_value = coat
    n = q.node_tree.nodes.new('ShaderNodeVertexColor'); n.layer_name = 'Col'; q['tinta'] = tinta; q['base'] = c; return q
PELLE = mat('pelle', (.86, .80, .74), .85, 'pelle'); CRESTA = mat('cresta', (.96, .74, .36), .75, 'cresta'); GUANCIA = mat('guancia', (.80, .215, .045), .7, 'guancia'); DENTE = mat('dente', (.86, .70, .48), .55); GOLA = mat('gola', (.40, .085, .035), .6, 'gola'); OCCHIO = mat('occhio', (.05, .02, .008), .06, 'occhio', 0, 1.); LAMINA = mat('lamina', (.72, .40, .20), .5)
COL = None; PEZZO = ''
def modello(nome, tri=99999):
    global COL; COL = bpy.data.collections.new('modello_' + nome); bpy.context.scene.collection.children.link(COL); COL['triangoli'] = tri
def perno(nome, x, f, h): e = bpy.data.objects.new('perno_' + nome, None); e.location = (x, -f, h); COL.objects.link(e)
def ogg(bm, m, piega=42, peso=True):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('o', me); COL.objects.link(o); me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.set_sharp_from_angle(angle=radians(piega))
    if peso: w = o.modifiers.new('n', 'WEIGHTED_NORMAL'); w.keep_sharp = True; w.weight = 60
    if PEZZO: o['pezzo'] = PEZZO
    return o
E_, KX, KY = 2.4, 1.08, .92
def su(a, r): c, s = sin(a), cos(a); return V((KX * r * math.copysign(abs(c) ** (2 / E_), c), 0, KY * r * math.copysign(abs(s) ** (2 / E_), s))) # a = 0 on top, growing towards +x
def P(a, r, f): q = su(a, r); return V((q.x, -f, q.z))
def anello(S, n, m, piega=60, gira=False, rug=0.): # rings (f, r)
    bm = bmesh.new(); A = [[bm.verts.new(P(j / n * TAU, r + rug * noise.noise(V((sin(j / n * TAU) * 2.6, cos(j / n * TAU) * 2.6, f * .9))), f)) for j in range(n)] for f, r in S]
    for a, b in zip(A, A[1:]): [bm.faces.new((a[j], a[(j + 1) % n], b[(j + 1) % n], b[j])) for j in range(n)]
    o = ogg(bm, m, piega, False); me = o.data; d = sum(p.area * (p.normal.x * p.center.x + p.normal.z * p.center.z) for p in me.polygons)
    if (d < 0) != gira: me.flip_normals()
    return o

modello('dune_testa', 12500)
# the lip: soft stone that curls inwards
anello([(-3.4, 6.05), (-2.9, 6.30), (-2.2, 6.72), (-1.5, 6.92), (-.8, 6.86), (-.2, 6.55), (.12, 6.10), (.18, 5.72), (.02, 5.38), (-.35, 5.16), (-.95, 5.06)], 44, PELLE, 80, rug=.16)
# its crown of pebbles
for i in range(26):
    a = (i + .5) / 26 * TAU; k = .86 + .28 * R_.random(); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1)
    for v in bm.verts: v.co *= 1 + .10 * noise.noise(v.co * 1.4 + V((i * 3.1, 0, 0)))
    bm.transform(Matrix.Translation(P(a, 5.74, .26)) @ Matrix.Rotation(a, 4, 'Y') @ Matrix.Diagonal((.56 * k, .62 * k, .46 * k, 1))); ogg(bm, DENTE, 80, False)
# the collar: two rows of great shingles that overlap backwards
def placca(a0, L0, f0, f1, r0, r1, sp, m=PELLE, tondo=.9, nu=8, nv=6, piu=0.):
    bm = bmesh.new(); S, I = [], []
    for i in range(nu + 1):
        x = i / nu * 2 - 1; fine = f1 + tondo * abs(x) ** 2.4; S.append([]); I.append([])
        for j in range(nv + 1):
            t = j / nv; f = f0 + (fine - f0) * t; r = r0 + (r1 - r0) * t ** .85 - .30 * x * x + piu; a = a0 + x * L0; r += .10 * noise.noise(V((a * 4, f * .8, r0))); S[i].append(bm.verts.new(P(a, r + sp * (.35 + .65 * t), f))); I[i].append(bm.verts.new(P(a * 1. , r - .05, f)))
    for i in range(nu):
        for j in range(nv): bm.faces.new((S[i][j], S[i + 1][j], S[i + 1][j + 1], S[i][j + 1])); bm.faces.new((I[i][j], I[i][j + 1], I[i + 1][j + 1], I[i + 1][j]))
        bm.faces.new((S[i][nv], S[i + 1][nv], I[i + 1][nv], I[i][nv])); bm.faces.new((S[i][0], I[i][0], I[i + 1][0], S[i + 1][0]))
    for j in range(nv): bm.faces.new((S[0][j], S[0][j + 1], I[0][j + 1], I[0][j])); bm.faces.new((S[nu][j], I[nu][j], I[nu][j + 1], S[nu][j + 1]))
    return ogg(bm, m, 50)
for riga, (n, f0, f1, r0, r1, sp, o_) in enumerate(((13, -2.3, -6.3, 6.30, 7.18, .42, .5), (13, -5.2, -9.9, 6.55, 7.50, .46, 0.), (13, -8.8, -13.2, 6.45, 7.25, .36, .5))):
    for i in range(n):
        a = (i + o_) / n * TAU; a = a - TAU if a > pi else a
        placca(a, pi / n * 1.03, f0, f1 + .5 * (R_.random() - .5), r0, r1 + .22 * (R_.random() - .5), sp)
# the cheeks: round, orange, ring within ring
for s in (1, -1):
    c = P(s * radians(93), 7.55, -5.0); M = Matrix.Translation(c) @ Matrix.Rotation(s * radians(90), 4, 'Y') @ Matrix.Rotation(s * radians(4), 4, 'X'); bm = bmesh.new(); pr = [(2.35, -.55), (2.30, .05), (2.05, .30), (1.86, .25), (1.70, .42), (1.32, .55), (1.16, .47), (1.0, .60), (.58, .69), (.44, .62), (0, .70)]; A = []
    for r, z in pr: A.append([bm.verts.new((r * cos(q) * (1 + .03 * sin(q * 3 + 1)), r * sin(q) * (1 + .03 * cos(q * 2)), z)) for q in [j / 30 * TAU for j in range(30)]] if r else [bm.verts.new((0, 0, z))])
    for a, b in zip(A, A[1:]): [bm.faces.new((a[j], a[(j + 1) % 30]) + ((b[(j + 1) % 30], b[j]) if len(b) > 1 else (b[0],))) for j in range(30)]
    bm.transform(M); o = ogg(bm, GUANCIA, 60, False)
    if sum(p.normal.x for p in o.data.polygons) * s < 0: o.data.flip_normals()
# the eyes: a socket of stone, a dark wet ball, a lid that is always a little down
for s in (1, -1):
    a = s * radians(50); c = P(a, 6.95, -2.75); n = V((sin(a) * .95, -.62, cos(a) * .80)).normalized(); Q = n.to_track_quat('Z', 'Y').to_matrix().to_4x4(); M = Matrix.Translation(c) @ Q; RO = 1.02
    bm = bmesh.new(); A = [[bm.verts.new((r * cos(q), r * sin(q), z)) for q in [j / 22 * TAU for j in range(22)]] for r, z in ((1.75, -.7), (1.62, .02), (1.38, .36), (1.12, .36), (1.02, .05))]; [bm.faces.new((a_[j], a_[(j + 1) % 22], b_[(j + 1) % 22], b_[j])) for a_, b_ in zip(A, A[1:]) for j in range(22)]; bm.transform(M); o = ogg(bm, PELLE, 70, False)
    if sum(p.normal.dot(n) for p in o.data.polygons) < 0: o.data.flip_normals()
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=RO); bm.transform(M @ Matrix.Translation((0, 0, .02))); o = ogg(bm, OCCHIO, 90, False); o['guarda'] = tuple(n); o['centro'] = tuple(M @ V((0, 0, .02)))
    nome = 'ciglio_' + ('s' if s > 0 else 'd'); k0 = M @ V((0, 0, .02)); perno(nome, k0.x, -k0.y, k0.z); PEZZO = nome; bm = bmesh.new(); X = V((1, 0, 0)); X = (X - n * X.dot(n)).normalized(); Y = n.cross(X).normalized(); Y = Y if Y.z > 0 else -Y; G = [] # a lid: half a shell, over the upper half of the ball
    for i in range(7):
        t = radians(8 + 96 * i / 6); G.append([bm.verts.new(k0 + (X * cos(q) + (n * cos(t) + Y * sin(t)) * sin(q)) * (RO + .10 + .05 * sin(q))) for q in [radians(180 * j / 14) for j in range(15)]])
    [bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1])) for i in range(6) for j in range(14)]; bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.12); ogg(bm, PELLE, 70, False); PEZZO = ''
# the crest: three tall blades on each side, and a free way between them
def pala(x0, a_, l, cor, sp, ap): # a blade rooted at angle a_, as long as l, leaning outwards by ap
    bm = bmesh.new(); base = P(a_, 7.15, -7.2); N = 9; rows = []
    for i in range(N + 1):
        t = i / N; ang = radians(74 - 46 * t); cy = V((0, 0, 0)); c_ = base + V((sin(ap) * l * t * (.55 + .35 * t), l * (1.05 * t * cos(radians(58 - 24 * t))), l * t * sin(radians(66 - 30 * t)) * cos(ap))); w = cor * (sin(pi * min(1, .20 + .80 * t)) ** .62 * (1 - .18 * t) + .02); tang = V((sin(ap) * .5, cos(radians(50 - 20 * t)), sin(radians(50 - 20 * t)))).normalized(); lat = V((cos(ap), 0, -sin(ap))); av = lat.cross(tang).normalized()
        if av.y > 0: av = -av
        s_ = sp * (1 - .62 * t); rows.append([bm.verts.new(c_ + av * (w * u_) + lat * (s_ * v_ + .05 * noise.noise(c_ * 1.3 + V((u_, v_, 0))))) for u_, v_ in ((-1, 0), (-.5, .42), (0, .55), (.55, .45), (1, 0), (.55, -.45), (0, -.55), (-.5, -.42))])
    for a, b in zip(rows, rows[1:]): [bm.faces.new((a[j], a[(j + 1) % 8], b[(j + 1) % 8], b[j])) for j in range(8)]
    bm.faces.new(rows[0]); bm.faces.new(rows[-1]); ogg(bm, CRESTA, 48, False)
for s in (1, -1):
    nome = 'cresta_' + ('s' if s > 0 else 'd'); perno(nome, s * 4.2, -7.2, 5.9); PEZZO = nome
    for g_, l, cor, ap in ((36, 8.4, 1.05, 13), (49, 7.0, .95, 30), (62, 5.4, .82, 48)): pala(0, s * radians(g_), l, cor, .50, s * radians(ap))
    PEZZO = ''
# the throat, ring after ring, into the dark
S = []
for i in range(25): t = i / 24; S.append((-.75 - 13 * t, 5.10 - 1.75 * t ** .8 + .20 * cos(t * 24 * pi / 2)))
o = anello(S, 30, GOLA, 80, True); bm = bmesh.new(); bm.faces.new([bm.verts.new(P(j / 30 * TAU, 3.5, -13.6)) for j in range(30)]); q = ogg(bm, GOLA, 80, False)
if q.data.polygons[0].normal.y > 0: q.data.flip_normals()

# one of the twelve leaves of the diaphragm: its pivot is the origin; it lies along +x when it points to the middle of the mouth (the game turns it)
modello('dune_lamina'); bm = bmesh.new(); N = 10; A = []
for i in range(N + 1):
    t = i / N; x = 5.55 * t; mezzo = 1.25 * sin(pi * (.16 + .84 * t) ** .9) ** .8 * (1 - .25 * t) + .03; cur = .85 * sin(pi * t) * .9; A.append([bm.verts.new((x, -(.10 + .16 * (1 - u_ * u_) - .30 * t * t + (.05 if abs(u_) < .01 else 0)) + d_, cur + mezzo * u_)) for u_, d_ in ((-1, 0), (-.5, 0), (0, 0), (.5, 0), (1, 0), (.5, .16), (0, .2), (-.5, .16))])
for a, b in zip(A, A[1:]): [bm.faces.new((a[j], a[(j + 1) % 8], b[(j + 1) % 8], b[j])) for j in range(8)]
bm.faces.new(A[0]); bm.faces.new(A[-1]); ogg(bm, LAMINA, 50, False)

# ================= colours: light of the sky in the corners, darker in the throat, the iris of the eyes =================
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); NG = 90; g_ = [V((math.sqrt(1 - z * z) * cos(a), math.sqrt(1 - z * z) * sin(a), z)) for z, a in [(1 - 2 * (i + .5) / NG, i * 2.39996) for i in range(NG)]]
for K in [c for c in bpy.data.collections if c.name.startswith('modello_')]:
    vs, fs = [], []; L0 = [o for o in K.objects if o.type == 'MESH']
    for o in L0: me = o.evaluated_get(dg).to_mesh(); n = len(vs); vs += [v.co.copy() for v in me.vertices]; fs += [[n + i for i in p.vertices] for p in me.polygons]
    T = BVHTree.FromPolygons(vs, fs)
    for o in L0:
        me = o.data; ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); M_ = me.materials[0]; B = V(M_['base']); gr = .90 + .2 * R_.random() if M_ is PELLE else 1
        for v in me.vertices:
            if M_ is OCCHIO:
                d = (v.co - V(o['centro'])).normalized().dot(V(o['guarda'])); c = V((.012, .006, .004)) if d > .90 else V((.86, .40, .055)) if d > .66 else V((.20, .07, .018)) if d > .56 else V((.62, .46, .30)); ca.data[v.index].color = (*c, 1); continue
            if M_ is GOLA: t = max(0, min(1, (v.co.y - .6) / 12)); w = .5 + .5 * cos((v.co.y - .75) / 13 * 24 * pi / 2); c = B * ((1 - t) ** 1.9) * (.45 + .75 * w); ca.data[v.index].color = (*c, 1); continue
            N_ = v.normal; q = v.co + N_ * .07; su_ = tot = 0.
            for d in g_:
                c = d.dot(N_)
                if c <= .03: continue
                h = T.ray_cast(q, d, 9.); tot += c; su_ += c * (1. if h[0] is None else .30 * min(1, h[3] / 9.))
            ao = min(1, su_ / max(tot, 1e-4) * 1.08); c = B * gr
            if M_ is CRESTA: t = max(0, min(1, (v.co.z - 6.) / 6.)); c = c.lerp(V((.88, .50, .20)), .55 * (1 - t) + .25 * noise.noise(v.co * 1.1)); c *= .94 + .12 * sin(v.co.z * 5.2 + v.co.y * 2.1)
            if M_ is GUANCIA: c = c.lerp(V((.90, .44, .15)), max(0, .4 * noise.noise(v.co * 1.5)))
            ca.data[v.index].color = (*[max(0, x * (.26 + .74 * ao)) for x in c], 1)
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/testa.blend', compress=True)
for K in [c for c in bpy.data.collections if c.name.startswith('modello_')]: print('RISULTATO', K.name, len(K.objects), 'oggetti', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in K.objects if o.type == 'MESH'), 'triangoli')
