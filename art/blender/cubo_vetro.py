"""Il cubo degli oggetti in vetro vero: una scatola di vetro cavo con dentro il punto di domanda, resa in Cycles mentre gira di un quarto
di giro (poi il cubo e' uguale a prima: il giro si chiude). I fotogrammi finiscono in un solo foglio, che il gioco sfoglia.
blender --background --python cubo_vetro.py -- cartella primo ultimo           rende i fotogrammi
blender --background --python cubo_vetro.py -- cartella foglio uscita.js       li mette nel foglio"""
import bpy, sys, math, os, json, base64, bmesh
from mathutils import Vector as V, Matrix
A = sys.argv[sys.argv.index('--') + 1:]; W = A[0]; NX, NY, L = 8, 5, 192; N = NX * NY
if A[1] == 'foglio':
    import numpy as np
    F = np.zeros((NY * L, NX * L, 4), np.float32)
    for i in range(N):
        im = bpy.data.images.load(f'{W}/f{i:02d}.png'); q = np.empty(L * L * 4, np.float32); im.pixels.foreach_get(q); y, x = divmod(i, NX); F[(NY - 1 - y) * L:(NY - y) * L, x * L:(x + 1) * L] = q.reshape(L, L, 4)
    o = bpy.data.images.new('foglio', NX * L, NY * L, alpha=True); o.pixels.foreach_set(F.ravel()); o.update(); p = W + '/cubo_vetro.webp'; sc = bpy.context.scene; sc.view_settings.view_transform = 'Standard'; g = sc.render.image_settings; g.file_format = 'WEBP'; g.color_mode = 'RGBA'; g.quality = 84; o.save_render(p, scene=sc)
    open(A[2], 'w', encoding='utf-8', newline='\n').write('// generato in Blender (art/blender/cubo_vetro.py): non modificare a mano\nexport default ' + json.dumps(dict(nx=NX, ny=NY, lato=1.95, img='data:image/webp;base64,' + base64.b64encode(open(p, 'rb').read()).decode())) + ';\n'); print('RISULTATO foglio', os.path.getsize(A[2]) // 1024, 'KB'); sys.exit()
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def nodi(n): m = bpy.data.materials.new(n); m.use_nodes = True; return m, m.node_tree, m.node_tree.nodes['Principled BSDF']
vet, t, b = nodi('vetro'); I = b.inputs
def nodo(k, **a): n = t.nodes.new(k); [setattr(n, q, v) for q, v in a.items()]; return n
g = nodo('ShaderNodeNewGeometry'); s = nodo('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Position'], s.inputs[0]) # le sfumature stanno ferme nello spazio: il cubo ci gira dentro
m1 = nodo('ShaderNodeMath', operation='MULTIPLY_ADD'); m1.inputs[1].default_value = .42; m1.inputs[2].default_value = .56; t.links.new(s.outputs['X'], m1.inputs[0])
m2 = nodo('ShaderNodeMath', operation='MULTIPLY_ADD'); m2.inputs[1].default_value = .46; t.links.new(s.outputs['Z'], m2.inputs[0]); t.links.new(m1.outputs[0], m2.inputs[2])
fr = nodo('ShaderNodeMath', operation='FRACT'); t.links.new(m2.outputs[0], fr.inputs[0]); h = nodo('ShaderNodeCombineColor', mode='HSV'); h.inputs[1].default_value = .62; h.inputs[2].default_value = 1; t.links.new(fr.outputs[0], h.inputs[0]); t.links.new(h.outputs[0], I['Base Color'])
I['Roughness'].default_value = .015; I['IOR'].default_value = 1.46; I['Transmission Weight'].default_value = .935; I['Coat Weight'].default_value = 1; I['Coat Roughness'].default_value = .01
if 'Thin Film Thickness' in I: I['Thin Film Thickness'].default_value = 430; I['Thin Film IOR'].default_value = 1.55
def scatola(lato, r, gira):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=lato); bmesh.ops.bevel(bm, geom=bm.edges[:] + bm.verts[:], offset=r, segments=6, profile=.5, affect='EDGES'); me = bpy.data.meshes.new('s')
    if gira: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(me); return me
bm = bmesh.new(); [bm.from_mesh(x) for x in (scatola(1.15, .13, False), scatola(1.15 - .17, .07, True))]; me = bpy.data.meshes.new('cubo'); bm.to_mesh(me); me.shade_smooth(); me.materials.append(vet); cubo = bpy.data.objects.new('cubo', me); sc.collection.objects.link(cubo)
seg, t2, b2 = nodi('segno'); b2.inputs['Base Color'].default_value = (1, .985, .95, 1); b2.inputs['Roughness'].default_value = .25; b2.inputs['Emission Color'].default_value = (1, .97, .90, 1); b2.inputs['Emission Strength'].default_value = 1.5
cu = bpy.data.curves.new('d', 'FONT'); cu.body = '?'; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = 1.12; cu.extrude = .03; cu.bevel_depth = .018; cu.bevel_resolution = 3; cu.offset = .004; cu.materials.append(seg); q = bpy.data.objects.new('segno', cu); sc.collection.objects.link(q); q.rotation_euler = (math.pi / 2 - .16, 0, 0); q.location = (0, 0, .02)
bpy.context.view_layer.update(); bb = [q.matrix_world @ V(c) for c in q.bound_box]; q.location -= V(((min(c.x for c in bb) + max(c.x for c in bb)) / 2, 0, (min(c.z for c in bb) + max(c.z for c in bb)) / 2))
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); cam.location = (0, -6 * math.cos(.21), 6 * math.sin(.21)); cam.rotation_euler = (-cam.location).to_track_quat('-Z', 'Y').to_euler(); cam.data.type = 'ORTHO'; cam.data.ortho_scale = 1.95; sc.camera = cam
def pannello(p, sz, col, e): # pannelli di luce: sono loro i riflessi lunghi e puliti sul vetro
    l = bpy.data.lights.new('p', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = sz; l.color = col; l.energy = e; o = bpy.data.objects.new('p', l); o.location = p; o.rotation_euler = (-V(p)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o)
pannello((-2.6, -2.4, 3.2), (1.6, 1.6), (1, 1, 1), 260); pannello((3.2, -1.6, 1.2), (.5, 3), (.75, .92, 1), 120); pannello((-3.2, -.4, -.4), (.4, 2.6), (1, .72, .90), 90); pannello((.6, 3, 2.2), (2.4, 1), (1, .92, .7), 160); pannello((0, -2.4, -2.8), (2.6, .6), (.72, 1, .86), 70)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.62, .80, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .55
sc.render.engine = 'CYCLES'; c = sc.cycles; c.samples = 140; c.use_denoising = True; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.max_bounces = 14; c.transmission_bounces = 12; c.film_transparent_glass = True; c.film_transparent_roughness = .1; c.caustics_reflective = c.caustics_refractive = False
sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x = sc.render.resolution_y = L; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.use_persistent_data = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 5
AS = Matrix.Rotation(.20, 4, 'Y') @ Matrix.Rotation(-.10, 4, 'X')
if A[1] == '0': bpy.context.preferences.filepaths.save_version = 0; cubo.matrix_world = AS @ Matrix.Rotation(.45, 4, 'Z'); bpy.ops.wm.save_as_mainfile(filepath=W + '/cubo_vetro.blend', compress=True)
for i in range(int(A[1]), int(A[2]) + 1): cubo.matrix_world = AS @ Matrix.Rotation(i / N * math.pi / 2, 4, 'Z'); sc.render.filepath = f'{W}/f{i:02d}.png'; bpy.ops.render.render(write_still=True)
print('RISULTATO', A[1], A[2])
