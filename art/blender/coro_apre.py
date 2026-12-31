"""Pista Jazz: il palco delle Ciuffette si apre in due. Parte da cantanti.blend (cantanti_jazz.py), taglia il palco a meta' con le facce chiuse
e lascia il microfono da solo in mezzo: nel gioco le due meta' scorrono ai lati quando arrivano i kart (incontri.js).
blender --background --python coro_apre.py -- .../cantanti.blend  uscita.blend  [foto.png]"""
import bpy, bmesh, sys, math
from mathutils import Vector, Matrix
A = sys.argv[sys.argv.index('--') + 1:]; bpy.ops.wm.open_mainfile(filepath=A[0]); C = bpy.data.collections['modello_jazz_canto_palco']; dg = bpy.context.evaluated_depsgraph_get(); RP = 3.3
velluto = next(m for m in bpy.data.materials if m.name.startswith('velluto')); oro = next(m for m in bpy.data.materials if m.name.startswith('oro_')); lampada = next(m for m in bpy.data.materials if m.name.startswith('canto_lamp'))
def meta(o, lato):      # mezzo oggetto, chiuso sul taglio con il velluto
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); b = bmesh.new(); b.from_mesh(me)
    r = bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], dist=1e-5, plane_co=(0, 0, 0), plane_no=(-lato, 0, 0), clear_outer=True); E = [e for e in r['geom_cut'] if isinstance(e, bmesh.types.BMEdge)]
    if E:
        f = bmesh.ops.edgenet_fill(b, edges=E, mat_nr=0, use_smooth=False)['faces']; bmesh.ops.recalc_face_normals(b, faces=b.faces[:])
        if velluto.name not in [m.name for m in me.materials if m]: me.materials.append(velluto)
        k = [m.name if m else '' for m in me.materials].index(velluto.name)
        for q in f: q.material_index = k
    n = len(b.faces); b.to_mesh(me); b.free()
    if not n: bpy.data.meshes.remove(me); return
    q = bpy.data.objects.new(o.name + ('_d' if lato > 0 else '_s'), me); C.objects.link(q); q['pezzo'] = 'meta_d' if lato > 0 else 'meta_s'
tagliati = interi = micro = 0
for o in [o for o in C.objects if o.type == 'MESH']:
    P = [o.matrix_world @ Vector(c) for c in o.evaluated_get(dg).bound_box]; x0, x1 = min(p.x for p in P), max(p.x for p in P); y1 = max(p.y for p in P)
    if x0 > -.45 and x1 < .45 and y1 < -.7 and y1 > -1.9 and max(p.z for p in P) - min(p.z for p in P) < 3 and abs((min(p.y for p in P) + y1) / 2 + 1.25) < .1: o['pezzo'] = 'microfono'; micro += 1; continue
    if x1 - x0 < 1.0 or x0 > -.02 or x1 < .02:      # lettere e lampadine restano intere, dalla parte del loro centro
        o['pezzo'] = 'meta_d' if (x0 + x1) / 2 > 0 else 'meta_s'; interi += 1; continue
    for l in (1, -1): meta(o, l)
    bpy.data.objects.remove(o); tagliati += 1
def ogg(me, m, p): o = bpy.data.objects.new('taglio', me); C.objects.link(o); o.data.materials.append(m); o['pezzo'] = p; return o
for l, p in ((1, 'meta_d'), (-1, 'meta_s')):      # una fila di lampadine e un filo d'oro sul bordo del taglio
    for i in range(9):
        b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=2, radius=.085, matrix=Matrix.Translation((l * .045, -2.9 + 5.8 * i / 8, .32))); me = bpy.data.meshes.new('l'); b.to_mesh(me); b.free(); me.shade_smooth(); ogg(me, lampada, p)
    for z in (.10, .53):
        b = bmesh.new(); bmesh.ops.create_cone(b, cap_ends=True, segments=8, radius1=.035, radius2=.035, depth=6.5, matrix=Matrix.Translation((l * .035, 0, z)) @ Matrix.Rotation(math.pi / 2, 4, 'X')); me = bpy.data.meshes.new('f'); b.to_mesh(me); b.free(); me.shade_smooth(); ogg(me, oro, p)
    e = bpy.data.objects.new('perno_' + p, None); e.location = (l * RP / 2, 0, 0); C.objects.link(e)
e = bpy.data.objects.new('perno_microfono', None); e.location = (0, -1.25, .56); C.objects.link(e); C['triangoli'] = 12000
for k in [c for c in bpy.data.collections if c.name.startswith('modello_') and c != C]:
    for o in list(k.objects): bpy.data.objects.remove(o)
    bpy.data.collections.remove(k)
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=A[1], compress=True); print('RISULTATO tagliati', tagliati, 'interi', interi, 'microfono', micro, 'facce', sum(len(o.data.polygons) for o in C.objects if o.type == 'MESH'))
if len(A) > 2:
    sc = bpy.context.scene
    for o in C.objects:
        if o.type == 'MESH' and o['pezzo'] != 'microfono': o.location.x += 3.2 * (1 if o['pezzo'] == 'meta_d' else -1)
    ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(ca); sc.camera = ca; ca.location = (0, -24, 4.2); ca.rotation_euler = (math.radians(87), 0, 0); ca.data.lens = 50; s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 2.6; s.rotation_euler = (.75, .3, .2); sc.collection.objects.link(s)
    sc.render.engine = 'BLENDER_EEVEE'; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x, sc.render.resolution_y = 1000, 560; sc.render.filepath = A[2]; bpy.ops.render.render(write_still=True)
