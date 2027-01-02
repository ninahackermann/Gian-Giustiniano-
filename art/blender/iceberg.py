"""Gli iceberg di «Fuga sul ghiaccio» (game/fuga_forme.js): una tavola, due guglie, un arco. Blocchi tagliati uno sull'altro: neve in cima, ghiaccio vivo sui fianchi, turchese dove la luce entra. Disegno originale.
Metri veri, h = in su dall'acqua. python iceberg.py -- cartella -> iceberg.blend, poi modelli.py"""
import bpy, bmesh, sys, os, math, random
from math import pi, sin, cos, radians
from mathutils import Vector as V, Matrix, noise
from mathutils.bvhtree import BVHTree
W = sys.argv[sys.argv.index('--') + 1]; os.makedirs(W, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); TAU = 2 * pi
m = bpy.data.materials.new('ghiaccio'); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (1, 1, 1, 1); p.inputs['Roughness'].default_value = .5; n_ = m.node_tree.nodes.new('ShaderNodeVertexColor'); n_.layer_name = 'Col'; m.node_tree.links.new(n_.outputs['Color'], p.inputs['Base Color']); m['tinta'] = 'berg'
COL = None
def nuova(nome): global COL; COL = bpy.data.collections.new('modello_' + nome); bpy.context.scene.collection.children.link(COL); COL['triangoli'] = 99999
def blocco(P, tagli=2, mosso=.05, seme=0, grana=.16): # a convex block through those points, then chiselled
    bm = bmesh.new(); [bm.verts.new(q) for q in P]; r = bmesh.ops.convex_hull(bm, input=bm.verts[:]); bmesh.ops.delete(bm, geom=list({g for g in r['geom_interior'] + r['geom_unused'] if isinstance(g, bmesh.types.BMVert)}), context='VERTS'); bmesh.ops.dissolve_limit(bm, angle_limit=radians(4), verts=bm.verts[:], edges=bm.edges[:]); bmesh.ops.triangulate(bm, faces=bm.faces[:])
    L = max((a.co - b.co).length for a in bm.verts for b in bm.verts)
    for _ in range(tagli): bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > L * .16], cuts=1, use_grid_fill=True); bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bm.normal_update(); N = [v.normal.copy() for v in bm.verts]
    for v, n in zip(bm.verts, N): q = v.co * grana + V((seme, seme * 1.7, 0)); a = noise.noise(q) + .5 * abs(noise.noise(q * 2.3)) + .3 * noise.noise(q * 5.1); v.co += n * (a * mosso * L * (.35 if n.z > .6 else 1)) + V((0, 0, -.02 * L * abs(a) * (n.z > .6)))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('b', me); COL.objects.link(o); me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.set_sharp_from_angle(angle=radians(24)); return o
def colonna(R, x, y, r0, r1, h, n=9, piega=(0, 0), pende=0., sotto=-3.): # the points of a block that stands on the sea: wide at the foot, cut slanting at the top
    P = []
    for i in range(n): a = i / n * TAU + R.uniform(-.2, .2); k = R.uniform(.82, 1.14); P.append((x + r0 * k * cos(a), y + r0 * k * sin(a) * .85, sotto)); P.append((x + r0 * k * .97 * cos(a), y + r0 * k * .97 * sin(a) * .85, h * .22)); q = R.uniform(.8, 1.1); P.append((x + piega[0] + r1 * q * cos(a), y + piega[1] + r1 * q * sin(a) * .85, h * (1 + pende * cos(a - .7)) * R.uniform(.96, 1.02)))
    return P
R = random.Random(11); nuova('artico_berg_tavola'); blocco(colonna(R, 0, 0, 17, 14.5, 13, 11, (0, 1), .10), 3, .030, 1); blocco(colonna(R, 14, 6, 9, 6.5, 8.5, 8, (1.5, 0), .2), 2, .045, 2); blocco(colonna(R, -15, 4, 7, 4.5, 6.5, 8, (-1, 0), .25), 2, .05, 3); blocco(colonna(R, 3, -12, 7.5, 5, 5, 8, (0, -1), .2), 2, .05, 4)
R = random.Random(23); nuova('artico_berg_guglia'); blocco(colonna(R, 0, 0, 11, 2.2, 31, 9, (2.5, 1), .15), 3, .045, 5); blocco(colonna(R, -8, 2, 8, 2.0, 20, 8, (-2, 0), .25), 2, .05, 6); blocco(colonna(R, 8.5, -3, 8, 3.2, 13.5, 8, (1.5, -1), .3), 2, .05, 7); blocco(colonna(R, 1, -9, 8, 4, 8, 8, (0, -1), .2), 2, .05, 8)
R = random.Random(37); nuova('artico_berg_vela'); blocco(colonna(R, 0, 0, 12, 4.5, 22, 8, (-6, 0), .42), 3, .04, 9); blocco(colonna(R, 9, 3, 8, 3, 12, 8, (2, 0), .35), 2, .05, 10); blocco(colonna(R, -7, -6, 7.5, 4, 7, 8, (-1, -1), .25), 2, .05, 11)
R = random.Random(41); nuova('artico_berg_arco'); blocco(colonna(R, -21.5, 0, 6.4, 5.0, 15.5, 9, (2.2, 0), .1), 3, .04, 12); blocco(colonna(R, 21.5, 0, 6.0, 4.6, 14.0, 9, (-2.2, 0), .1), 3, .04, 13)
for i in range(5):
    Q = []
    for j in (0, 1, 2): t = (i * 2 + j) / 10; x = -20 + 40 * t; h = 10.2 + 5.2 * sin(pi * t) ** .75; [Q.append((x + R.uniform(-.3, .3), y * R.uniform(.85, 1.08), h + d + R.uniform(-.3, .5))) for y in (-4.4, 4.2) for d in (0, 4.6 + 3.0 * abs(t * 2 - 1) ** 1.5)]
    blocco(Q, 2, .03, 14 + i)
blocco(colonna(R, -28.5, 4, 5, 3.0, 7.5, 8, (-1, 0), .3), 2, .05, 20); blocco(colonna(R, 28, -4, 5, 3.0, 6, 8, (1, 0), .3), 2, .05, 21)
def scolpisci(C, voxel, cella, piano, tri, seme): # one body out of the blocks; each cell of the surface is brought towards a plane of its own, as ice breaks
    bpy.context.view_layer.update(); bm = bmesh.new()
    for o in list(C.objects): bm.from_mesh(o.data); bpy.data.objects.remove(o)
    me = bpy.data.meshes.new('u'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('u', me); C.objects.link(o); d = o.modifiers.new('r', 'REMESH'); d.mode = 'VOXEL'; d.voxel_size = voxel; d.adaptivity = 0
    bpy.context.view_layer.update(); q = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); bm = bmesh.new(); bm.from_mesh(q)
    for _ in range(2): bmesh.ops.smooth_vert(bm, verts=bm.verts[:], factor=.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    R2 = random.Random(seme); lim = [(min(v.co[i] for v in bm.verts), max(v.co[i] for v in bm.verts)) for i in range(3)]; K = [V([R2.uniform(*lim[i]) for i in range(3)]) for _ in range(900)]; from mathutils.kdtree import KDTree
    bm.verts.ensure_lookup_table(); tv = KDTree(len(bm.verts)); [tv.insert(v.co, i) for i, v in enumerate(bm.verts)]; tv.balance(); P = []
    for k in K: # seeds on the surface, not nearer than a cell
        co, i, d_ = tv.find(k)
        if all((co - p).length > cella * (.55 + .9 * abs(noise.noise(co * .11))) for p in P): P.append(co.copy())
    kt = KDTree(len(P)); [kt.insert(p, i) for i, p in enumerate(P)]; kt.balance(); bm.normal_update(); G = {}
    for v in bm.verts: w = V((v.co.x, v.co.y, v.co.z * .62)); i = min(kt.find_n(v.co, 4), key=lambda t: (V((t[0].x, t[0].y, t[0].z * .62)) - w).length)[1]; G.setdefault(i, []).append(v)
    for i, L in G.items():
        n = sum((v.normal for v in L), V()).normalized(); m_ = sum((v.co for v in L), V()) / len(L); n = (n + V((R2.uniform(-.16, .16), R2.uniform(-.16, .16), R2.uniform(-.10, .10)))).normalized()
        for v in L: v.co -= n * ((v.co - m_).dot(n) * (piano if n.z < .72 else piano * .55))
    bmesh.ops.smooth_vert(bm, verts=bm.verts[:], factor=.22, use_axis_x=True, use_axis_y=True, use_axis_z=True); bm.to_mesh(q); bm.free()
    o = bpy.data.objects.new('b', q); C.objects.link(o); d = o.modifiers.new('d', 'DECIMATE'); d.ratio = min(1, tri / sum(len(p.vertices) - 2 for p in q.polygons)); bpy.context.view_layer.update(); z = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    bm = bmesh.new(); bm.from_mesh(z); bmesh.ops.delete(bm, geom=[f for f in bm.faces if max(v.co.z for v in f.verts) < -1.6], context='FACES'); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(z); bm.free(); z.materials.clear(); z.materials.append(m); o = bpy.data.objects.new('b', z); C.objects.link(o); z.polygons.foreach_set('use_smooth', [True] * len(z.polygons)); z.set_sharp_from_angle(angle=radians(21))
for C, (vo, ce, pi_, tr) in zip(bpy.data.collections, [(.62, 5.0, .86, 2600), (.62, 4.6, .88, 2600), (.62, 4.8, .86, 2200), (.66, 5.2, .88, 3000)]):
    vo, ce, pi_, tr = {'modello_artico_berg_tavola': (.62, 5.2, .86, 2200), 'modello_artico_berg_guglia': (.62, 5.4, .90, 2200), 'modello_artico_berg_vela': (.6, 5.2, .90, 1800), 'modello_artico_berg_arco': (.62, 5.4, .90, 2800)}[C.name]; scolpisci(C, vo, ce, pi_, tr, len(C.name))
# the colour: snow on what looks up, bare ice on the sides with the layers it was made of, turquoise where little sky comes in
bpy.context.view_layer.update(); NG = 120; g_ = [V((math.sqrt(1 - z * z) * cos(a), math.sqrt(1 - z * z) * sin(a), z)) for z, a in [(1 - 2 * (i + .5) / NG, i * 2.39996) for i in range(NG)]]; mix = lambda a, b, k: [x + (y - x) * min(1, max(0, k)) for x, y in zip(a, b)]
for C in bpy.data.collections:
    vs, fs = [], []
    for o in C.objects: me = o.data; n = len(vs); vs += [v.co.copy() for v in me.vertices]; fs += [[n + i for i in q.vertices] for q in me.polygons]
    T = BVHTree.FromPolygons(vs, fs); tot = 0
    for o in C.objects:
        me = o.data; ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); tot += len(me.polygons); AO = []
        for v in me.vertices:
            s = t = 0.; q = v.co + v.normal * .15
            for d in g_:
                c = d.dot(v.normal)
                if c > .03: w = c * (.6 + .4 * d.z); t += max(0, w); h = T.ray_cast(q, d, 26.); s += max(0, w) * (1 if h[0] is None else .3 * min(1, h[3] / 26.))
            AO.append(min(1, s / max(t, 1e-4) * 1.1))
        for f in me.polygons:
            for li in f.loop_indices:
                v = me.vertices[me.loops[li].vertex_index]; ao = AO[v.index]; n = f.normal; h = v.co.z; st = .5 + .5 * sin(h * 1.1 + 2.2 * noise.noise(v.co * .12)); fianco = mix((.20, .52, .66), (.56, .80, .90), .25 + .45 * st + .012 * h); fianco = mix((.03, .36, .47), fianco, ao * 1.15 - .05); c = mix(fianco, (.90, .95, 1.), (n.z + .16 * noise.noise(v.co * .3) - .42) / .22); k = .55 + .45 * ao; c = mix((.02, .30, .42), [x * k for x in c], (h + .8) / 2.2); ca.data[li].color = (*c, 1)
    print('RISULTATO', C.name, tot, 'triangoli')
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/iceberg.blend', compress=True)
