# Continua calopsite_vere.py: gli stessi modelli come oggetti Blender, con le penne applicate, e un'immagine di anteprima
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
TINTE = dict(body='#8b8d92', belly='#a5a4a4', back='#74767c', face='#efdc80', nape='#8f9195', cheek='#ee6a24', wing='#74767d', fly='#55575f', patch='#f3f1ea', tail='#5f6168', bar='#c9bb7c', c0='#ecd766', c1='#a39e80', beak='#8f8781', feet='#a88f88', bianco='#f7f3ea', scuro='#1d1614', cera='#c4aea4', unghia='#2c2524', pY='#f1d56c', pL='#f8e9b0', pG='#b9ae92', pO='#f0a35e', pB='#d9a08c', pF='#dba394', pK='#5b4540', pC='#e3b3a2')
lin = lambda h: [((c / 12.92) if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))]
TA = np.array([lin(TINTE[n]) for n in T]); im = {n: bpy.data.images.load(os.path.join(PEN, n + '.png')) for n in ('atlante', 'petto', 'petto_n', 'capo', 'capo_n')}
for n, i in im.items(): i.colorspace_settings.name = 'Non-Color' if n.endswith('_n') else 'sRGB'; i.pack()
def mater(nome, luce=None, nor_=None, rug=.8, atl=False):
    m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; N, Lk = t.nodes, t.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = rug; a = N.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; out = a.outputs['Color']
    if luce:
        uv = N.new('ShaderNodeUVMap'); g = N.new('ShaderNodeTexImage'); g.image = im[luce]; src = uv.outputs[0]
        if atl:
            mp = N.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (0, .5, 0); mp.inputs['Scale'].default_value = (1, .5, 1); Lk.new(src, mp.inputs[0]); m2 = N.new('ShaderNodeMapping'); m2.inputs['Scale'].default_value = (1, .5, 1); Lk.new(src, m2.inputs[0]); g2 = N.new('ShaderNodeTexImage'); g2.image = im[luce]; Lk.new(m2.outputs[0], g2.inputs[0]); mt = N.new('ShaderNodeMath'); mt.operation = 'GREATER_THAN'; mt.inputs[1].default_value = .2; Lk.new(g2.outputs[0], mt.inputs[0]); Lk.new(mt.outputs[0], b.inputs['Alpha']); src = mp.outputs[0]
        Lk.new(src, g.inputs[0]); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; Lk.new(out, x.inputs[6]); Lk.new(g.outputs[0], x.inputs[7]); out = x.outputs[2]
    if nor_: n = N.new('ShaderNodeNormalMap'); n.inputs[0].default_value = .5; g = N.new('ShaderNodeTexImage'); g.image = im[nor_]; Lk.new(g.outputs[0], n.inputs[1]); Lk.new(n.outputs[0], b.inputs['Normal'])
    Lk.new(out, b.inputs['Base Color']); return m
MA = dict(petto=mater('manto_petto', 'petto', 'petto_n'), capo=mater('manto_capo', 'capo', 'capo_n'), piuma=mater('penne', 'atlante', atl=True), pelle=mater('pelle', rug=.4)); oc = bpy.data.materials.new('occhio'); oc.use_nodes = True; oc.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.006, .004, .004, 1); oc.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .06
G2 = lambda p: (p[0], -p[2], p[1]); POS = {'alta': (-.42, 0, .19, 1), 'volo': (.10, .15, .42, 1), 'pullo': (.42, 0, 0, .30), 'media': (.95, 0, .19, 1)}
for k, (parti, info) in MOD.items():
    col_ = bpy.data.collections.new('calopsita_' + k); sc.collection.children.link(col_); X = POS[k]; rad = bpy.data.objects.new('calopsita_' + k, None); rad.location = X[:3]; rad.scale = (X[3],) * 3; rad.rotation_euler = (0, 0, .55 if k != 'volo' else .75); col_.objects.link(rad)
    for n, g in parti.items():
        if not g.p: continue
        off = {'wingL': g.o, 'wingR': (-parti['wingL'].o[0],) + tuple(parti['wingL'].o[1:])}.get(n, g.o); f = np.array(g.i).reshape(-1, 3); me = bpy.data.meshes.new(n); me.from_pydata([G2(p) for p in g.p], [], f.tolist()); me.normals_split_custom_set_from_vertices([G2(x) for x in g.n]); C = np.ones((len(g.p), 4), np.float32); C[:, :3] = np.array(g.c) @ TA; a = me.attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', C.ravel()); uv = me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv', np.array(g.u, np.float32)[f.ravel()].ravel())
        o = bpy.data.objects.new(n, me); o.location = G2(off); o.parent = rad; me.materials.append(MA['petto' if n == 'petto' else 'capo' if n == 'viso' or (n == 'head' and k != 'pullo') else 'pelle' if n in ('skin', 'beak') else 'piuma']); col_.objects.link(o)
    piv = {'alta': HEAD, 'media': HEAD, 'pullo': PH}.get(k)
    for e in info.get('eyes', []): bpy.ops.mesh.primitive_uv_sphere_add(radius=e['r'], segments=24, ring_count=16); o = bpy.context.object; o.name = 'occhio'; o.location = G2(e['p']); o.parent = rad; o.data.materials.append(oc); bpy.ops.object.shade_smooth(); [c.objects.unlink(o) for c in list(o.users_collection)]; col_.objects.link(o)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .70, .82, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .8
s = bpy.data.lights.new('sole', 'SUN'); s.energy = 3.2; s.angle = .06; s.color = (1, .93, .82); so = bpy.data.objects.new('sole', s); so.rotation_euler = (.75, .35, .4); sc.collection.objects.link(so)
bpy.ops.mesh.primitive_plane_add(size=30); pl = bpy.context.object; pl.name = 'terra'; pm = bpy.data.materials.new('terra'); pm.use_nodes = True; pm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.42, .50, .52, 1); pl.data.materials.append(pm)
cam = bpy.data.cameras.new('camera'); cam.lens = 62; co = bpy.data.objects.new('camera', cam); co.location = (0, -2.25, .52); co.rotation_euler = (math.radians(83), 0, 0); sc.collection.objects.link(co); sc.camera = co
sc.render.engine = 'CYCLES'; sc.cycles.samples = 40; sc.cycles.use_denoising = True; sc.cycles.transparent_max_bounces = 24; sc.render.resolution_x = 1200; sc.render.resolution_y = 760; sc.view_settings.view_transform = 'AgX'; sc.render.filepath = os.path.join(IMG, 'calopsite_vere.png')
bpy.ops.wm.save_as_mainfile(filepath=BLEND, compress=True); bpy.ops.render.render(write_still=True); print('RISULTATO scena')
