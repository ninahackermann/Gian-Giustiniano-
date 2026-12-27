"""Esporta i .blend in .glb leggeri per il gioco (y in alto, fronte verso +z, metri).
blender --background --python esporta.py -- cartella_glb file1.blend file2.blend ..."""
import bpy, sys, os
A = sys.argv[sys.argv.index('--') + 1:]; DST, FILES = A[0], A[1:]
tris = lambda me: sum(len(p.vertices) - 2 for p in me.polygons)
def uses_vc(m): return bool(m and m.node_tree and any(n.type in ('VERTEX_COLOR', 'ATTRIBUTE') for n in m.node_tree.nodes))
def has_tex(m): return bool(m and m.node_tree and any(n.type == 'TEX_IMAGE' for n in m.node_tree.nodes))
def only(objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
def reduce(o, ratio):
    if ratio >= 0.98 or tris(o.data) < 60: return
    m = o.modifiers.new('riduci', 'DECIMATE'); m.ratio = ratio; dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.name = o.data.name; o.modifiers.clear(); return me
def clean(o):
    if not any(uses_vc(m) for m in o.data.materials):
        while o.data.color_attributes: o.data.color_attributes.remove(o.data.color_attributes[0])
    if not any(has_tex(m) for m in o.data.materials):
        while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])
def by_material(objs, prefix, parent=None):
    """unisce gli oggetti che hanno lo stesso materiale: pochi oggetti = gioco fluido"""
    only(objs); bpy.ops.object.make_single_user(type='SELECTED_OBJECTS', object=False, obdata=True); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    if len(objs) > 1: bpy.ops.object.join()
    o = objs[0]; before = set(bpy.data.objects); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='MATERIAL'); bpy.ops.object.mode_set(mode='OBJECT'); out = [q for q in [o] + [q for q in bpy.data.objects if q not in before] if len(q.data.polygons)]
    for q in out:
        m = q.data.materials[min(q.data.polygons[0].material_index, len(q.data.materials) - 1)]; q.data.materials.clear(); q.data.materials.append(m); q.data.polygons.foreach_set('material_index', [0] * len(q.data.polygons)); clean(q); q.name = q.data.name = prefix + m.name
    return out
def export(objs, path):
    only(objs); os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', use_selection=True, export_apply=True, export_yup=True, export_animations=False, export_cameras=False, export_lights=False, export_vertex_color='MATERIAL', export_image_format='AUTO')
    print('RISULTATO', os.path.basename(path), 'oggetti', len([o for o in objs if o.type == 'MESH']), 'triangoli', sum(tris(o.data) for o in objs if o.type == 'MESH'), 'MB', round(os.path.getsize(path) / 1e6, 2), flush=True)
for f in FILES:
    bpy.ops.wm.open_mainfile(filepath=f); n = os.path.splitext(os.path.basename(f))[0]; S = bpy.context.scene
    mod = [c for c in bpy.data.collections if c.name.startswith('modello_')]
    if mod:          # calopsite, deltaplani, Roma: un .glb per modello, in una cartella con lo stesso nome di quella del .blend
        for col in mod:
            root = next((o for o in col.all_objects if o.name.endswith('_radice')), None); objs = [o for o in col.all_objects if o.type == 'MESH']; T = sum(tris(o.data) for o in objs); r = min(1, 24000 / T); nm = col.name[8:]
            if nm.endswith('_l'): continue
            if root: root.location = (0, 0, 0); bpy.context.view_layer.update()
            for o in objs:
                o.hide_set(False); o.hide_viewport = False; me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); w = o.matrix_world.copy(); o.parent = None; o.data = me; o.matrix_world = w; q = reduce(o, r)
                if q: o.data = q
            objs = by_material(objs, nm + '_'); export(objs, os.path.join(DST, os.path.basename(os.path.dirname(f)), nm + '.glb'))
    elif n != 'isola_dei_pulli':
        for giro in (1, 0.72, 0.5):          # se il file supera 1,5 MB si riprova piu' leggero
            if giro < 1: bpy.ops.wm.open_mainfile(filepath=f); S = bpy.context.scene
            col = next(c for c in S.collection.children if c.name == n); objs = [o for o in col.all_objects if o.type == 'MESH']; root = next(o for o in col.all_objects if o.type == 'EMPTY'); T = sum(tris(o.data) for o in objs); K = (60000 if n.startswith('pers') else 48000) * giro
            big = K / T
            for o in objs:
                t = tris(o.data); r = min(1, max(big, 220 / t)) if not any(has_tex(m) for m in o.data.materials) else min(1, max(0.5 * giro, 3000 / t) if t > 3000 else 1); me = reduce(o, r)
                if me: o.data = me
            if n.startswith('pers'):
                mw = root.matrix_world.copy()
                for o in objs: w = o.matrix_world.copy(); o.parent = None; o.matrix_world = w
                objs = by_material(objs, '')
                for o in objs: o.parent = root
            root.name = n; out = os.path.join(DST, 'personaggi' if n.startswith('pers') else 'kart', n + '.glb'); export([root] + objs, out)
            if os.path.getsize(out) < 1.5e6: break
    else:
        root = next(c for c in S.collection.children if c.name == 'Isola_dei_Pulli'); allo = [o for o in root.all_objects]
        for o in [o for o in allo if o.type != 'MESH']: only([o]); bpy.ops.object.convert(target='MESH')
        allo = [o for o in root.all_objects]; U = {}
        for o in allo: U.setdefault(o.data, []).append(o)
        for me, L in U.items():
            t = tris(me); c = L[0].users_collection[0].name; lim = t if me.name.startswith('mongolfiera') else 60000 if me.name.startswith('terreno') else 22000 if me.name.startswith('mare') else 760 if c == 'Vegetazione' and not me.name.startswith('margherita') else 90 if me.name.startswith('margherita') else 1500 if c in ('Spiaggia', 'Mare', 'Cielo') else 300 if me.name.startswith(('barriera', 'cartello')) else 9000 if c in ('Borgo', 'Partenza') else t
            nm = reduce(L[0], min(1, lim / t))
            if nm:
                for o in L: o.data = nm
        seen = set(); piece = {'Borgo', 'Vegetazione', 'Spiaggia', 'Cielo', 'Partenza', 'Mare'}
        for o in allo:      # un file anche per ogni singolo pezzo, da riusare in altre piste
            c = o.users_collection[0].name; nm = o.data.name.split('.')[0]
            if c not in piece or nm in seen or nm.startswith(('mare', 'scritta', 'margherita')): continue
            seen.add(nm); w = o.matrix_world.copy(); o.matrix_world.identity(); bpy.context.view_layer.update(); export([o], os.path.join(DST, 'ambientazione', 'pezzi', nm + '.glb')); o.matrix_world = w
        bpy.context.view_layer.update(); out = []
        for c in root.children: out += by_material(list(c.objects), c.name + '_')
        export(out, os.path.join(DST, 'ambientazione', 'isola_dei_pulli.glb'))
