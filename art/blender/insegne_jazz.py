"""Pista Jazz: le insegne al neon appese agli angoli dei palazzi (otto verticali e quattro tonde), modellate con i tubi di vetro e fotografate in un unico foglio.
blender --background --python insegne_jazz.py -- CARTELLA insegne [campioni]
blender --background --python insegne_jazz.py -- CARTELLA js USCITA.js     (cambia solo le insegne nel foglio del gioco: i palazzi vengono da parigi_jazz.py)"""
import bpy, math, sys, os, json, base64, random
from mathutils import Vector as V
A = sys.argv[sys.argv.index('--') + 1:]; W, COSA = A[:2]
if COSA == 'js':
    q = open(A[2], encoding='utf-8').read(); D = json.loads(q[q.index('{'):q.rindex('}') + 1]); D['insegne'] = 'data:image/webp;base64,' + base64.b64encode(open(W + '/insegne.webp', 'rb').read()).decode()
    open(A[2], 'w', encoding='utf-8', newline='\n').write(q[:q.index('export default')] + 'export default ' + json.dumps(D) + ';\n'); print('RISULTATO', os.path.getsize(A[2]) // 1024, 'KB'); sys.exit()
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def nodo(k, t, **q): n = k.node_tree.nodes.new(t); [setattr(n, a, b) for a, b in q.items()]; return n
def mat(n, c, r=.7, m=0, em=0, sporco=0, bump=0, scala=6):
    k = bpy.data.materials.get(n)
    if k: return k
    k = bpy.data.materials.new(n); k.use_nodes = True; b = k.node_tree.nodes['Principled BSDF']; I = b.inputs; I['Base Color'].default_value = (*c, 1); I['Roughness'].default_value = r; I['Metallic'].default_value = m; L = k.node_tree.links.new
    if em: I['Emission Color'].default_value = (*c, 1); I['Emission Strength'].default_value = em
    if sporco or bump:
        g = nodo(k, 'ShaderNodeNewGeometry'); mp = nodo(k, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, .35); L(g.outputs['Position'], mp.inputs['Vector'])
        z = nodo(k, 'ShaderNodeTexNoise'); z.inputs['Scale'].default_value = scala * .25; z.inputs['Detail'].default_value = 8; z.inputs['Roughness'].default_value = .65; L(mp.outputs['Vector'], z.inputs['Vector'])
        rp = nodo(k, 'ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .34; rp.color_ramp.elements[1].position = .62; s = 1 - sporco; rp.color_ramp.elements[0].color = (s * .9, s * .84, s * .76, 1); rp.color_ramp.elements[1].color = (1.05, 1.04, 1.02, 1); L(z.outputs['Fac'], rp.inputs['Fac'])
        mx = nodo(k, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); mx.inputs['Factor'].default_value = 1; mx.inputs['A'].default_value = (*c, 1); L(rp.outputs['Color'], mx.inputs['B']); L(mx.outputs['Result'], I['Base Color'])
        if bump: f = nodo(k, 'ShaderNodeTexNoise'); f.inputs['Scale'].default_value = scala * 9; f.inputs['Detail'].default_value = 5; L(g.outputs['Position'], f.inputs['Vector']); bm = nodo(k, 'ShaderNodeBump'); bm.inputs['Strength'].default_value = bump; bm.inputs['Distance'].default_value = .02; L(f.outputs['Fac'], bm.inputs['Height']); L(bm.outputs['Normal'], I['Normal'])
    return k
OX = OZ = 0; RB = random.Random(5)
def box(x0, x1, z0, z1, y0, y1, m, bev=0, fermo=False):      # y: verso chi guarda e' negativo
    if not fermo: y0 -= RB.random() * .006 # mai due facce sullo stesso piano: dove si incrociano verrebbero macchie nere
    v = [(OX + x, y, OZ + z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]; me = bpy.data.meshes.new('b'); me.from_pydata(v, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); me.materials.append(m)
    o = bpy.data.objects.new('b', me); sc.collection.objects.link(o)
    if bev: q = o.modifiers.new('b', 'BEVEL'); q.width = bev; q.segments = 2
    return o
def tubo(P, r, m, giro=False):
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 2; s = cu.splines.new('POLY'); s.points.add(len(P) - 1); s.use_cyclic_u = giro
    for i, p in enumerate(P): s.points[i].co = (OX + p[0], p[1], OZ + p[2], 1)
    cu.materials.append(m); o = bpy.data.objects.new('t', cu); sc.collection.objects.link(o); return o
def liscia(P, n=6): # curva morbida che passa per tutti i punti
    Q = [V(p) for p in P]; Q = [Q[0] * 2 - Q[1]] + Q + [Q[-1] * 2 - Q[-2]]; o = []
    for i in range(1, len(Q) - 2): o += [.5 * (2 * Q[i] + (Q[i + 1] - Q[i - 1]) * t + (2 * Q[i - 1] - 5 * Q[i] + 4 * Q[i + 1] - Q[i + 2]) * t * t + (3 * Q[i] - Q[i - 1] - 3 * Q[i + 1] + Q[i + 2]) * t ** 3) for t in [k / n for k in range(n)]]
    return o + [Q[-2]]
def disco(x, y, z, r, m, prof=.04, n=24):
    me = bpy.data.meshes.new('d'); v = [(OX + x + r * math.cos(a), y - q, OZ + z + r * math.sin(a)) for q in (0, prof) for a in [i / n * math.tau for i in range(n)]]; me.from_pydata(v, [], [tuple(range(n, 2 * n)), *[(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]]); me.materials.append(m); o = bpy.data.objects.new('d', me); sc.collection.objects.link(o); return o
def scritta(t, x, y, z, h, m, neon=0, font=None, largo=None, prof=.02):
    cu = bpy.data.curves.new('s', 'FONT'); cu.body = t; cu.size = h; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.materials.append(m)
    if font: cu.font = bpy.data.fonts.load(font, check_existing=True)
    if neon: cu.fill_mode = 'NONE'; cu.bevel_depth = neon; cu.bevel_resolution = 2
    else: cu.extrude = prof
    o = bpy.data.objects.new('s', cu); sc.collection.objects.link(o); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (OX + x, y, OZ + z); bpy.context.view_layer.update()
    if largo and o.dimensions.x > largo: o.scale = (largo / o.dimensions.x,) * 3
    return o
FN = 'C:/Windows/Fonts/'; F = {k: next((FN + f for f in L if os.path.exists(FN + f)), None) for k, L in dict(serif=['georgiab.ttf', 'timesbd.ttf'], deco=['BRITANIC.TTF', 'GOTHICB.TTF', 'framd.ttf', 'arialbd.ttf'], corsivo=['BRUSHSCI.TTF', 'segoescb.ttf', 'segoeprb.ttf', 'georgiaz.ttf'], grosso=['impact.ttf', 'ariblk.ttf', 'arialbd.ttf']).items()}
NEON = {n: mat('neon_' + n, c, .4, em=9) for n, c in dict(rosso=(1, .07, .05), rosa=(1, .10, .42), blu=(.08, .30, 1), ciano=(.10, .85, 1), verde=(.10, 1, .35), giallo=(1, .62, .06), bianco=(1, .86, .66), viola=(.52, .12, 1)).items()}
def camera(w, h, pw, ph, x=None, z=None):
    ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(ca); sc.camera = ca; ca.data.type = 'ORTHO'; ca.data.ortho_scale = max(w, h * pw / ph) if pw >= ph else h; ca.data.sensor_fit = 'HORIZONTAL' if pw >= ph else 'VERTICAL'; ca.location = (w / 2, -40, h / 2); ca.rotation_euler = (math.pi / 2, 0, 0); ca.data.clip_end = 100
    sc.render.resolution_x, sc.render.resolution_y = pw, ph
def rendi(nome, spp, thr):
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = spp; sc.cycles.adaptive_threshold = thr; sc.cycles.max_bounces = 4; sc.cycles.use_denoising = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 4; sc.view_settings.view_transform = 'Standard'
    g = sc.render.image_settings; g.file_format = 'WEBP'; g.quality = 84; sc.render.filepath = W + '/' + nome + '.webp'; bpy.ops.render.render(write_still=True); print('RISULTATO', nome, os.path.getsize(W + '/' + nome + '.webp') // 1024, 'KB')
wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; bg = wo.node_tree.nodes['Background']
# otto verticali (2x8) sopra, quattro quadrate (4x4) sotto; il foglio e' 16 x 12
pann = mat('lamiera', (.05, .045, .06), .45, .3, sporco=.3); bordo = mat('bordo', (.45, .30, .12), .35, .9)
for i, (t, a, b, c) in enumerate((('JAZZ', 'rosso', 'giallo', (.10, .02, .03)), ('SWING', 'ciano', 'rosa', (.02, .05, .12)), ('BEBOP', 'giallo', 'rosso', (.03, .03, .035)), ('BLUES', 'blu', 'ciano', (.02, .03, .10)), ('CLUB', 'verde', 'rosa', (.02, .06, .05)), ('HOTEL', 'rosa', 'bianco', (.09, .02, .06)), ('MIGLIO', 'giallo', 'verde', (.07, .04, .01)), ('BALLO', 'viola', 'giallo', (.05, .02, .09)))):
    OX, OZ = i * 2, 4; box(.12, 1.88, .12, 7.88, 0, .2, bordo, .04); box(.2, 1.8, .2, 7.8, -.03, .1, mat('p%d' % i, c, .4)); n = len(t); h = 7.0 / n
    for j, ch in enumerate(t): scritta(ch, 1, -.10, 7.5 - h * (j + .5) - .0, min(1.75, h * 1.12), NEON[a], neon=.055, font=F['deco'], largo=1.25)
    tubo([(.32, -.08, .32), (1.68, -.08, .32), (1.68, -.08, 7.68), (.32, -.08, 7.68)], .03, NEON[b], True)
def note(m): [disco(x, -.1, z, .26, m, .05) and tubo([(x + .24, -.12, z), (x + .24, -.12, z + 1.5)], .05, m) for x, z in ((1.3, 1.1), (2.6, 1.45))]; tubo([(1.54, -.12, 2.6), (2.84, -.12, 2.95)], .10, m)
def sax(m, n):
    P = [(1.25, 3.35), (1.05, 3.45), (.95, 3.3), (1.15, 3.1), (1.45, 2.9), (1.75, 2.2), (2.0, 1.5), (2.15, 1.0), (2.4, .72), (2.75, .70), (3.0, .95), (3.05, 1.4), (3.0, 1.85)]; tubo(liscia([(x, -.12, z) for x, z in P]), .06, m); tubo([(x + .32 - i * .012, -.12, z + .06) for i, (x, z) in enumerate(P[4:8])] + [(2.62, -.12, 1.12), (2.72, -.12, 1.4), (2.55, -.12, 1.9)], .06, m); tubo([(2.5, -.12, 1.95), (3.28, -.12, 1.85)], .06, m)
    for k in range(4): disco(1.72 + k * .14, -.1, 2.55 - k * .36, .085, n, .05)
def calopsita(m, n): tubo(liscia([(2.9, -.12, .6), (2.3, -.12, 1.1), (2.55, -.12, 1.9), (2.4, -.12, 2.5), (1.9, -.12, 2.75), (1.45, -.12, 2.45), (1.2, -.12, 2.15), (1.45, -.12, 2.05), (1.4, -.12, 1.5), (1.65, -.12, 1.0), (2.3, -.12, 1.1)]), .055, m); [tubo([(1.9 + k * .12, -.12, 2.74 - k * .03), (2.15 + k * .25, -.12, 3.35 - k * .16)], .05, n) for k in range(3)]; disco(1.85, -.1, 2.25, .15, NEON['rosso'], .05); disco(1.62, -.1, 2.42, .06, NEON['bianco'], .05); tubo([(2.35, -.12, 1.9), (2.0, -.12, 1.4), (2.3, -.12, 1.15)], .045, n)
def calice(m, n): tubo([(1.0, -.12, 3.0), (3.0, -.12, 3.0), (2.0, -.12, 1.8)], .055, m, True); tubo([(2.0, -.12, 1.8), (2.0, -.12, .8)], .055, m); tubo([(1.4, -.12, .8), (2.6, -.12, .8)], .055, m); disco(2.1, -.12, 2.55, .15, n, .05); tubo([(1.75, -.12, 2.2), (2.75, -.12, 3.45)], .035, n)
for i, (f, a, b, c) in enumerate(((lambda m, n: note(m), 'rosa', 'ciano', (.03, .02, .07)), (sax, 'giallo', 'rosso', (.07, .02, .02)), (calopsita, 'giallo', 'bianco', (.02, .05, .09)), (calice, 'ciano', 'verde', (.02, .06, .06)))):
    OX, OZ = i * 4, 0; box(.12, 3.88, .12, 3.88, 0, .2, bordo, .05); box(.24, 3.76, .24, 3.76, -.03, .1, mat('q%d' % i, c, .4)); tubo([(2 + 1.68 * math.cos(t), -.08, 2 + 1.68 * math.sin(t)) for t in [k / 48 * math.tau for k in range(48)]], .03, NEON[b], True); f(NEON[a], NEON[b])
bg.inputs[0].default_value = (.8, .85, 1, 1); bg.inputs[1].default_value = .12; camera(16, 12, 1024, 768); rendi('insegne', int(A[2]) if len(A) > 2 else 110, .03)
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/insegne_jazz.blend', compress=True)
