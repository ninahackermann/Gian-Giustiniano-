"""Scena d'insieme: isola + tutti i personaggi e i kart, ricaricati dai .glb esportati.
blender --background --python scena.py -- isola.blend cartella_glb uscita.blend cartella_render"""
import bpy, sys, os, glob, math
from mathutils import Vector, Matrix
ISO, GLB, OUT, RD = sys.argv[sys.argv.index('--') + 1:]
bpy.ops.wm.open_mainfile(filepath=ISO); S = bpy.context.scene
def load(p, at, rot, coll):
    before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=p); new = [o for o in bpy.data.objects if o not in before]; roots = [o for o in new if o.parent is None]
    n = os.path.splitext(os.path.basename(p))[0]; c = bpy.data.collections.new(n); coll.children.link(c)
    for o in new:
        for k in list(o.users_collection): k.objects.unlink(o)
        c.objects.link(o)
    M = [o for o in new if o.type == 'MESH']; bad = [o.name for o in M if not o.data.materials or not o.data.materials[0]]; bpy.context.view_layer.update(); P = [o.matrix_world @ Vector(b) for o in M for b in o.bound_box]
    img = {t.image.name for o in M for m in o.data.materials if m and m.node_tree for t in m.node_tree.nodes if t.type == 'TEX_IMAGE' and t.image and t.image.size[0]}
    print('RISULTATO', n, 'alt', round(max(q.z for q in P), 2), 'min', round(min(q.z for q in P), 3), 'senza_materiale', bad, 'immagini', len(img), flush=True)
    T = Matrix.Translation(at) @ Matrix.Rotation(rot, 4, 'Z')
    for r in roots: r.matrix_world = T @ r.matrix_world
    if len(roots) != 1: print('RADICI', n, len(roots))
CP = bpy.data.collections.new('Personaggi'); CK = bpy.data.collections.new('Kart'); S.collection.children.link(CP); S.collection.children.link(CK)
ORD = ['gabri', 'lei', 'mezzanotte', 'maga', 'gattina', 'piratessa', 'kimono', 'fata', 'astronauta', 'dama', 'guerriera', 'monaca', 'felina', 'diavoletta', 'comandante', 'impiegato', 'stregone', 'elfo', 'laguna']
R = [ORD[:6], ORD[6:12], ORD[12:]]; Y = 1.32
for j, row in enumerate(R):
    for i, n in enumerate(row): x = (i - (len(row) - 1) / 2) * 1.32; load(os.path.join(GLB, 'personaggi', 'personaggio_' + n + '.glb'), Vector((x, -(17.5 - 1.9 * j), Y)), -x * -0.03, CP)
for n, x, z in (('spider', -2.9, 5.6), ('gelato', 0, 5.6), ('freccia', 2.9, 5.6), ('banana', -1.7, 10.2), ('cocco', 1.7, 10.2), ('torta', -2.9, 0.6), ('luna', 0, 0.6), ('glitter', 2.9, 0.6), ('ombra', -1.7, -4.4), ('ufficio', 1.7, -4.4)): load(os.path.join(GLB, 'kart', 'kart_' + n + '.glb'), Vector((x, -z, Y)), 0, CK)
for n, x, z in (('mirtilla', -4.55, 18.3), ('biscotto', -3.95, 18.6), ('vagone_spider', -4.5, 5.6)): load(os.path.join(GLB, 'mirtilla', n + '.glb'), Vector((x, -z, Y)), 0, CP if n[0] != 'v' else CK)
def cam(n, p, t, l):
    c = bpy.data.objects.new(n, bpy.data.cameras.new(n)); bpy.data.collections['Luci'].objects.link(c); c.data.lens = l; c.data.clip_end = 2000; c.location = p; c.rotation_euler = (Vector(t) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); return c
a = cam('Camera_gruppo', (0.6, -29.0, 5.4), (0, -12.5, 2.7), 36); b = cam('Camera_prima_fila', (0, -25.0, 3.0), (0, -16.5, 2.25), 36); d = cam('Camera_kart', (5.5, -18.0, 5.0), (0, -8.0, 1.6), 30)
S.render.resolution_x, S.render.resolution_y = 1600, 900; S.eevee.taa_render_samples = 32
for c, n in ((a, 'gruppo'), (b, 'prima_fila')): S.camera = c; S.render.filepath = os.path.join(RD, 'scena_' + n + '.png'); bpy.ops.render.render(write_still=True)
CP.hide_render = True; S.camera = d; S.render.filepath = os.path.join(RD, 'scena_kart.png'); bpy.ops.render.render(write_still=True); CP.hide_render = False
S.camera = a; S.render.filepath = '//'; bpy.context.preferences.filepaths.save_version = 0; bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True); print('RISULTATO SCENA', round(os.path.getsize(OUT) / 1e6, 1), 'MB')
