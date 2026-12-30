"""La teca degli oggetti: un cubo di cristallo con gli spigoli d'ottone e, dentro, una calopsita che ti guarda, inclina la testa e alza il ciuffo.
Resa in Cycles mentre la teca gira di un quarto di giro (poi e' uguale a prima: il giro si chiude). I fotogrammi finiscono in un solo foglio, che il gioco sfoglia.
1) calopsita.blend:  blender --background --python calopsite.py -- calopsita <cartella> .
2) i 40 fotogrammi:  python cubo_calopsita.py -- calopsita.blend <cartella> 0 39      (una quindicina di secondi l'uno, solo col processore)
3) il foglio:        python cubo_foglio.py <cartella> ../../game/foto/cubo_calopsita.webp 86      (lo legge game/modelli/cubo_vetro.js)
VAR sceglie fra i disegni provati (il gioco usa Dfv: ottone, vetro color mare, alone caldo), CAMP quanti campioni."""
import bpy, sys, math, os, bmesh
from mathutils import Vector as V, Matrix
A = sys.argv[sys.argv.index('--') + 1:]; CAL, W = A[:2]; NX, NY, L = 8, 5, 192; N = NX * NY
VAR = os.environ.get('VAR', 'Dfv'); CAMP = int(os.environ.get('CAMP', '320')); PIUMA = os.environ.get('PIUMA', ''); LUCE = float(os.environ.get('LUCE', '.75')); K = float(os.environ.get('K', '3.25'))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def nodi(n): m = bpy.data.materials.new(n); m.use_nodes = True; return m, m.node_tree, m.node_tree.nodes['Principled BSDF']
def con(sh, o): sc.collection.objects.link(o); return o
# ---------- la calopsita: testa, ciuffo, occhi e il petto, che finisce tondo
with bpy.data.libraries.load(CAL) as (da, a): a.objects = list(da.objects)
perni = {o.name[6:]: o.location.copy() for o in a.objects if o and o.name.startswith('perno_')}
tutta = bpy.data.objects.new('calopsita', None); sc.collection.objects.link(tutta); testa = bpy.data.objects.new('testa_p', None); sc.collection.objects.link(testa); testa.parent = tutta; testa.location = perni['testa']; ciuffo = bpy.data.objects.new('ciuffo_p', None); sc.collection.objects.link(ciuffo); ciuffo.parent = testa; ciuffo.location = perni['ciuffo'] - perni['testa']
OCCHI = []
for o in a.objects:
    if not o or o.type != 'MESH': continue
    p = o.get('pezzo') or ''
    if not (p == 'testa' or p == 'ciuffo' or p.startswith('occhio') or o.name.startswith('corpo')): continue
    sc.collection.objects.link(o); M = o.matrix_world.copy(); me = o.data; me.transform(M); o.matrix_world = Matrix.Identity(4)
    if o.name.startswith('corpo'):
        for v in me.vertices:
            if v.co.z < .085: v.co.z = .085 - .062 * math.tanh((.085 - v.co.z) / .085)
        o.parent = tutta
    elif p == 'ciuffo': me.transform(Matrix.Translation(-perni['ciuffo'])); o.parent = ciuffo
    elif p.startswith('occhio'): c0 = perni.get(p, perni['testa']); me.transform(Matrix.Translation(-c0)); o.parent = testa; o.location = c0 - perni['testa']; OCCHI.append(o)
    else: me.transform(Matrix.Translation(-perni['testa'])); o.parent = testa
for m in bpy.data.materials: # un po' di luce propria: dentro il vetro, di notte, deve restare viva
    if not m.node_tree: continue
    for n in m.node_tree.nodes:
        if n.type == 'VERTEX_COLOR' and PIUMA: n.layer_name = 'Col_' + PIUMA
        if n.type == 'BSDF_PRINCIPLED':
            l = n.inputs['Base Color'].links
            if l and m.name != 'occhi': m.node_tree.links.new(l[0].from_socket, n.inputs['Emission Color']); n.inputs['Emission Strength'].default_value = LUCE
tutta.scale = (K, K, K); tutta.location = (0, .035 * K, -.216 * K); tutta.rotation_euler = (-.10, 0, 0)
# ---------- il nido: un anello di steli intrecciati, da cui spunta
import random; rnd = random.Random(4)
nid, tn, bn = nodi('steli'); at = tn.nodes.new('ShaderNodeVertexColor'); at.layer_name = 'Col'; tn.links.new(at.outputs[0], bn.inputs['Base Color']); tn.links.new(at.outputs[0], bn.inputs['Emission Color']); bn.inputs['Emission Strength'].default_value = LUCE * .55; bn.inputs['Roughness'].default_value = .6
bm = bmesh.new(); cl = bm.loops.layers.float_color.new('Col')
for k in range(130):
    a0 = rnd.uniform(0, 6.283); lung = rnd.uniform(.7, 1.7); q = rnd.uniform(0, 6.283); r0 = .098 + .024 * math.cos(q); z0 = .069 + .021 * math.sin(q); sp = rnd.uniform(-.018, .018); col = rnd.choice([(.42, .20, .05), (.62, .34, .09), (.28, .12, .03), (.78, .50, .17)]); pr = None; m = 9
    for i in range(m + 1):
        x = i / m; a = a0 + lung * (x - .5); rr = r0 + .010 * math.sin(x * 9 + q) + .020 * (abs(x - .5) * 2) ** 4 * rnd.uniform(-.2, 1); c = V((rr * math.sin(a), -rr * math.cos(a) * .92, z0 + sp * (x - .5) * 2 + .004 * math.sin(x * 13 + q))); f = V((math.cos(a), math.sin(a) * .92, 0)).normalized(); s = f.cross(V((0, 0, 1))); g = .0056 * (1 - .55 * (abs(x - .5) * 2) ** 3)
        an = [bm.verts.new(c + s * g * math.cos(j * 1.2566) + V((0, 0, 1)) * g * math.sin(j * 1.2566)) for j in range(5)]
        if pr:
            for j in range(5):
                fa = bm.faces.new((pr[j], pr[(j + 1) % 5], an[(j + 1) % 5], an[j])); fa.smooth = True
                for lo in fa.loops: lo[cl] = (*col, 1)
        pr = an
me = bpy.data.meshes.new('nido'); bm.to_mesh(me); me.materials.append(nid); nido = bpy.data.objects.new('nido', me); sc.collection.objects.link(nido); nido.parent = tutta
# ---------- la teca
AS = Matrix.Rotation(.20, 4, 'Y') @ Matrix.Rotation(-.10, 4, 'X'); LATO = 1.15
teca = bpy.data.objects.new('teca', None); sc.collection.objects.link(teca)
vet, t, b = nodi('vetro'); I = b.inputs
TINTA = {'A': (.80, .97, .98), 'B': (.42, .36, .86), 'C': (1, .80, .45), 'D': (.36, .80, .84)}[VAR[0]]
gn = t.nodes.new('ShaderNodeNewGeometry'); dp = t.nodes.new('ShaderNodeVectorMath'); dp.operation = 'DOT_PRODUCT'; dp.inputs[1].default_value = (0, -math.cos(.21), math.sin(.21)); t.links.new(gn.outputs['True Normal'], dp.inputs[0])
bf = t.nodes.new('ShaderNodeMath'); bf.operation = 'MULTIPLY_ADD'; bf.inputs[1].default_value = -2; bf.inputs[2].default_value = 1; t.links.new(gn.outputs['Backfacing'], bf.inputs[0]); mu = t.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; t.links.new(dp.outputs['Value'], mu.inputs[0]); t.links.new(bf.outputs[0], mu.inputs[1])
I['Base Color'].default_value = (.93, .98, 1, 1); I['Roughness'].default_value = .012; I['IOR'].default_value = 1.46; I['Transmission Weight'].default_value = .95; I['Coat Weight'].default_value = 1; I['Coat Roughness'].default_value = .01
def scatola(lato, r, gira):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=lato); bmesh.ops.bevel(bm, geom=bm.edges[:] + bm.verts[:], offset=r, segments=6, profile=.5, affect='EDGES'); me = bpy.data.meshes.new('s')
    if gira: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(me); return me
R0, SP = (.07, .06) if 'f' in VAR else (.13, .17)
bm = bmesh.new(); [bm.from_mesh(x) for x in (scatola(LATO, R0, False), scatola(LATO - SP, max(.02, R0 - SP / 2), True))]; me = bpy.data.meshes.new('cubo'); bm.to_mesh(me); me.shade_smooth(); me.materials.append(vet); cubo = bpy.data.objects.new('cubo', me); sc.collection.objects.link(cubo); cubo.parent = teca
if 'f' in VAR: # gli spigoli d'ottone, con una pallina a ogni angolo
    ott, t3, b3 = nodi('ottone'); J = b3.inputs; J['Base Color'].default_value = (1, .66, .20, 1); J['Metallic'].default_value = 1; J['Roughness'].default_value = .20; J['Emission Color'].default_value = (1, .58, .14, 1); J['Emission Strength'].default_value = .30
    h = LATO / 2 - .012; bm = bmesh.new()
    for ax in range(3):
        for s1 in (-1, 1):
            for s2 in (-1, 1):
                p = [0, 0, 0]; p[(ax + 1) % 3] = s1 * h; p[(ax + 2) % 3] = s2 * h; R = Matrix.Identity(4) if ax == 2 else Matrix.Rotation(math.pi / 2, 4, 'Y') if ax == 0 else Matrix.Rotation(math.pi / 2, 4, 'X')
                bmesh.ops.create_cone(bm, segments=20, radius1=.036, radius2=.036, depth=2 * h, matrix=Matrix.Translation(p) @ R)
    for x in (-h, h):
        for y in (-h, h):
            for z in (-h, h): bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=.062, matrix=Matrix.Translation((x, y, z)))
    me = bpy.data.meshes.new('telaio'); bm.to_mesh(me); me.shade_smooth(); me.materials.append(ott); tel = bpy.data.objects.new('telaio', me); sc.collection.objects.link(tel); tel.parent = teca
# dietro la calopsita: un velo colorato con un alone caldo, cosi' si legge su ogni strada (di notte, sulla sabbia, sulla neve)
if 'v' in VAR:
    vel = bpy.data.materials.new('velo'); vel.use_nodes = True; tv = vel.node_tree; tv.nodes.clear(); nv = lambda k, **a: (lambda n: ([setattr(n, q, x) for q, x in a.items()], n)[1])(tv.nodes.new(k))
    out = nv('ShaderNodeOutputMaterial'); mx = nv('ShaderNodeMixShader'); tr = nv('ShaderNodeBsdfTransparent'); em = nv('ShaderNodeEmission'); gg = nv('ShaderNodeNewGeometry'); d2 = nv('ShaderNodeVectorMath', operation='DOT_PRODUCT'); d2.inputs[1].default_value = (0, -math.cos(.21), math.sin(.21)); tv.links.new(gg.outputs['True Normal'], d2.inputs[0])
    gt = nv('ShaderNodeMath', operation='GREATER_THAN'); gt.inputs[1].default_value = 0; tv.links.new(d2.outputs['Value'], gt.inputs[0]); lg = nv('ShaderNodeVectorMath', operation='LENGTH'); sb = nv('ShaderNodeVectorMath', operation='SUBTRACT'); sb.inputs[1].default_value = (0, .5, -.05); sc3 = nv('ShaderNodeVectorMath', operation='MULTIPLY'); sc3.inputs[1].default_value = (1, 0, 1); tv.links.new(gg.outputs['Position'], sb.inputs[0]); tv.links.new(sb.outputs[0], sc3.inputs[0]); tv.links.new(sc3.outputs[0], lg.inputs[0])
    rp = nv('ShaderNodeValToRGB'); e = rp.color_ramp; e.elements[0].position = .16; e.elements[0].color = (*{'A': (.85, .62, .95), 'B': (.95, .55, .55), 'C': (1, .86, .52), 'D': (.95, .98, .70)}[VAR[0]], 1); e.elements[1].position = .50; e.elements[1].color = (*{'A': (.20, .16, .52), 'B': (.16, .09, .44), 'C': (.95, .46, .12), 'D': (.0, .30, .38)}[VAR[0]], 1); tv.links.new(lg.outputs['Value'], rp.inputs[0]); tv.links.new(rp.outputs[0], em.inputs[0]); em.inputs[1].default_value = float(os.environ.get('VELO', '.8'))
    k = nv('ShaderNodeMath', operation='MULTIPLY'); k.inputs[1].default_value = float(os.environ.get('OPACO', '.72')); tv.links.new(gg.outputs['Backfacing'], k.inputs[0]); tv.links.new(k.outputs[0], mx.inputs[0]); tv.links.new(tr.outputs[0], mx.inputs[1]); tv.links.new(em.outputs[0], mx.inputs[2]); tv.links.new(mx.outputs[0], out.inputs[0])
    me = scatola(LATO - SP - .03, .03, False); me.materials.append(vel); vo = bpy.data.objects.new('velo', me); sc.collection.objects.link(vo); vo.parent = teca
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); cam.location = (0, -6 * math.cos(.21), 6 * math.sin(.21)); cam.rotation_euler = (-cam.location).to_track_quat('-Z', 'Y').to_euler(); cam.data.type = 'ORTHO'; cam.data.ortho_scale = 1.95; sc.camera = cam
def pannello(p, sz, col, e, vetro=True):
    l = bpy.data.lights.new('p', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = sz; l.color = col; l.energy = e; o = bpy.data.objects.new('p', l); o.location = p; o.rotation_euler = (-V(p)).to_track_quat('-Z', 'Y').to_euler(); o.visible_glossy = o.visible_transmission = vetro; sc.collection.objects.link(o)
def bagliore(p, lato, e, righe): # quello che si specchia nel vetro: strisce di luce morbide che lo attraversano mentre gira
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=60, y_segments=30, size=lato / 2); me = bpy.data.meshes.new('b'); bm.to_mesh(me); ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
    for i, v in enumerate(me.vertices): x, y = v.co.x / lato + .5, v.co.y / lato + .5; q = sum(k * max(0, 1 - ((x + .35 * (y - .5) - c0) / w0) ** 2) ** 1.5 for c0, w0, k in righe) * max(0, 1 - (2 * y - 1) ** 4); ca.data[i].color = (q, q, q, 1)
    m, tb, bb = nodi('bagliore'); at = tb.nodes.new('ShaderNodeVertexColor'); at.layer_name = 'Col'; tb.links.new(at.outputs[0], bb.inputs['Emission Color']); bb.inputs['Emission Strength'].default_value = e; bb.inputs['Base Color'].default_value = (0, 0, 0, 1); bb.inputs['Specular IOR Level'].default_value = 0; me.materials.append(m)
    o = bpy.data.objects.new('bagliore', me); o.location = p; o.rotation_euler = (-V(p)).to_track_quat('Z', 'Y').to_euler(); o.visible_camera = o.visible_diffuse = o.visible_shadow = False; sc.collection.objects.link(o)
pannello((-2.6, -2.4, 3.2), (1.8, 1.8), (1, .97, .92), 210, False); bagliore((-2.6, -2.4, 3.2), 2.0, 9, [(.45, .22, 1)]); pannello((3.4, -1.8, 1.4), (1.0, 3), (.86, .96, 1), 62); pannello((-3.4, -.6, -.4), (.8, 2.6), (1, .84, .72), 60, False); bagliore((-3.4, -.6, -.4), 2.8, 4.2, [(.34, .13, 1), (.60, .05, .8)]); pannello((.6, 3, 2.2), (2.4, 1), (1, .92, .7), 160); pannello((0, -2.6, -2.8), (2.6, .8), (1, .90, .72), 60)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.70, .80, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .22
sc.render.engine = 'CYCLES'; c = sc.cycles; c.samples = CAMP; c.use_denoising = True; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.use_adaptive_sampling = False; c.adaptive_threshold = .01; c.max_bounces = 14; c.transmission_bounces = 12; c.film_transparent_glass = True; c.film_transparent_roughness = .1; c.caustics_reflective = c.caustics_refractive = False
sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x = sc.render.resolution_y = L; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.use_persistent_data = True
for i in range(int(A[2]), int(A[3]) + 1):
    f = i / N * 2 * math.pi; teca.matrix_world = AS @ Matrix.Rotation(i / N * math.pi / 2, 4, 'Z')
    testa.rotation_euler = (.05 * math.sin(f + 2), .17 * math.sin(f), .26 * math.sin(f + 1.1)); ciuffo.rotation_euler = (-.05 - .30 * (.5 - .5 * math.cos(2 * f)), 0, 0)
    for o in OCCHI: o.scale = (1, 1, {29: .55, 30: .10, 31: .10, 32: .55}.get(i, 1))
    sc.render.filepath = f'{W}/f{i:02d}.png'; bpy.ops.render.render(write_still=True)
print('RISULTATO', A[2], A[3])
