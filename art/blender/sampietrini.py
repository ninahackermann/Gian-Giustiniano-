"""Sampietrini di Roma: cubetti di basalto veri, posati in diagonale e consumati dalle ruote. Una striscia larga quanto la strada, lunga il doppio, che si ripete.
blender --background --python sampietrini.py -- cartella uscita.js"""
import bpy, sys, math, os, base64, json
import numpy as np
D, JS = sys.argv[sys.argv.index('--') + 1:][:2]; W, H = 1024, 2048; rg = np.random.default_rng(7)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 20; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 2; sc.render.film_transparent = False
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 1.0
# un cubetto: sommita' bombata con spigoli tondi (griglia 6x6), misura 1
n = 6; g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g); e = lambda t: np.sign(t) * np.abs(t) ** .62 # piu' punti verso i bordi
X, Y = e(X), e(Y); r = np.maximum(0, (np.abs(X) ** 5 + np.abs(Y) ** 5) ** .2); sq = np.where(r > 1, 1 / np.maximum(r, 1e-6), 1); BX, BY = X * sq * .5, Y * sq * .5; rr = np.clip(r * sq, 0, 1); BZ = .30 * np.sqrt(np.maximum(0, 1 - rr ** 7)) + .05 * (1 - rr ** 2)
F = np.array([[j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i] for j in range(n - 1) for i in range(n - 1)])
# posa in diagonale: periodo esatto in x (2) e in y (4)
m = 68; p = 2 / m; a = p / math.sqrt(2); V, L, tot = [], [], 0; Fs = []
low = lambda x, y: .5 * np.sin(math.pi * (x + 2 * .5 * y) + 1) + .5 * np.sin(math.pi * (2 * x - .5 * y) + 2.2) + .4 * np.sin(math.pi * (.5 * 3 * y) + x * 0 + .4)
for j in range(4 * m):
    for i in range(m):
        cx = (i + .5 * (j % 2) + .5) * p - 1; cy = (j + .5) * p / 2 - 2
        if (j * 7 + i) % 1 == 0:
            s = a * rg.uniform(.86, .95); an = math.pi / 4 + rg.normal(0, .045); tx, ty = rg.normal(0, .05, 2); dz = rg.normal(0, .0011) - .0012 * low(cx, cy); sx, sy = s * rg.uniform(.96, 1.03), s * rg.uniform(.96, 1.03); jx, jy = rg.normal(0, .0011, 2)
            x = BX * sx; y = BY * sy; z = BZ * s * .42 + x * tx + y * ty + dz; c, si = math.cos(an), math.sin(an); q = np.stack([x * c - y * si + cx + jx, x * si + y * c + cy + jy, z], -1).reshape(-1, 3); v = np.clip(.5 + rg.normal(0, .055) + .05 * low(cx + .3, cy * 1.0), .3, .75); t = rg.normal(0, .010)
            for ox in (-2, 0, 2):
                for oy in (-4, 0, 4):
                    if abs(cx + ox) > 1.05 or abs(cy + oy) > 2.05: continue
                    V.append(q + np.array([ox, oy, 0])); Fs.append(F + tot); tot += n * n; L.append(np.tile([v + t, v, v - t, 1], (n * n, 1)))
V, Fs, L = np.concatenate(V), np.concatenate(Fs), np.concatenate(L)
def ogg(V, F, C, nm):
    me = bpy.data.meshes.new(nm); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(len(F), dtype=np.int32) * 4); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); me.update(calc_edges=True); at = me.attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', C.astype(np.float32).ravel()); o = bpy.data.objects.new(nm, me); sc.collection.objects.link(o); return o
o = ogg(V, Fs, L, 'sampietrini'); q = np.array([[-2, -3, -.0052], [2, -3, -.0052], [2, 3, -.0052], [-2, 3, -.0052]], float); fo = ogg(q, np.array([[0, 1, 2, 3]]), np.tile([.30, .29, .27, 1], (4, 1)), 'fuga')
def mat(nm, normale):
    mt = bpy.data.materials.new(nm); mt.use_nodes = True; t = mt.node_tree; N, K = t.nodes, t.links; N.clear(); out = N.new('ShaderNodeOutputMaterial'); tc = N.new('ShaderNodeTexCoord'); no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 95; no.inputs['Detail'].default_value = 4; K.new(tc.outputs['Object'], no.inputs['Vector']); bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .28; bu.inputs['Distance'].default_value = .004; K.new(no.outputs[0], bu.inputs['Height'])
    if normale: e = N.new('ShaderNodeEmission'); a = N.new('ShaderNodeVectorMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = a.inputs[2].default_value = (.5,) * 3; K.new(bu.outputs[0], a.inputs[0]); K.new(a.outputs[0], e.inputs[0]); K.new(e.outputs[0], out.inputs[0])
    else: b = N.new('ShaderNodeBsdfDiffuse'); at = N.new('ShaderNodeAttribute'); at.attribute_name = 'Col'; mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'OVERLAY'; mx.inputs[0].default_value = .35; K.new(at.outputs[0], mx.inputs[6]); K.new(no.outputs[0], mx.inputs[7]); K.new(mx.outputs[2], b.inputs[0]); K.new(bu.outputs[0], b.inputs['Normal']); K.new(b.outputs[0], out.inputs[0])
    return mt
cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = 4; co = bpy.data.objects.new('c', cam); co.location = (0, 0, 3); sc.collection.objects.link(co); sc.camera = co; sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.image_settings.file_format = 'PNG'
def foto(nm, mt, vt):
    for x in (o, fo): x.data.materials.clear(); x.data.materials.append(mt)
    sc.view_settings.view_transform = vt; f = os.path.join(D, nm); sc.render.filepath = f; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(f); im.colorspace_settings.name = 'Non-Color'; a = np.array(im.pixels[:], np.float32).reshape(H, W, 4)[..., :3]; bpy.data.images.remove(im); return a
A = foto('_c.png', mat('c', False), 'Raw'); N_ = foto('_n.png', mat('n', True), 'Raw')
# luce media come prima (circa .47), fughe scure ma non nere, bordi della strada a strisce bianche e rosse
A = A / A.mean() * .47; A = np.clip(.47 + (A - .47) * .85, .14, .80); yy = np.arange(H); kb = np.where(((yy // 64) % 2 == 0)[:, None], np.array([[.722, .325, .165]]), np.array([[.851, .824, .769]])); k = int(W * .035); tex = (.86 + .14 * A.mean(2, keepdims=True) / .47)
for s in (slice(0, k), slice(W - k, W)): A[:, s] = np.clip(kb[:, None, :] * tex[:, s], 0, 1); N_[:, s] = N_[:, s] * .35 + np.array([.5, .5, 1]) * .65
out = {}; s = sc.render.image_settings; s.file_format = 'JPEG'; s.color_mode = 'RGB'; sc.view_settings.view_transform = 'Raw'
for nm, a, q_ in (('c', A, 80), ('n', N_, 82)):
    im = bpy.data.images.new(nm, W, H); im.colorspace_settings.name = 'Non-Color'; b = np.ones((H, W, 4), np.float32); b[..., :3] = a; im.pixels.foreach_set(b.ravel()); s.quality = q_; f = os.path.join(D, 'sampietrini_' + nm + '.jpg'); im.save_render(f, scene=sc); out[nm] = 'data:image/jpeg;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
open(JS, 'w', newline='\n').write('// generato da blend/script/sampietrini.py: non modificare a mano\nexport default ' + json.dumps(out) + ';\n'); print('RISULTATO', os.path.getsize(JS) // 1024, 'KB')
