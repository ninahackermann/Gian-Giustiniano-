# The night train that passes behind the windows of the dining room (villa): one carriage seen from the side, ten compartments with their lamps, and who travels in them. It goes round and round in the game (villa_vita.js).
#   cd <scratchpad>; python villa_treno.py <game/modelli/villa_gente.bin> <game/foto/villa_treno.webp> [samples]
# 600 x 120 metres of the game become 2000 x 400 pixels; alpha: outside of the train
import bpy, sys, struct, json, math, os
import numpy as np
BIN, OUT = sys.argv[1:3]; SP = int(sys.argv[3]) if len(sys.argv) > 3 else 96
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def mat(n, c, r=.5, m=0., e=None, k=0.): M = bpy.data.materials.new(n); M.use_nodes = True; b = M.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = m; (e and (b.inputs['Emission Color'].__setattr__('default_value', (*e, 1)), b.inputs['Emission Strength'].__setattr__('default_value', k))); return M
def maglia(n, V, F, M): me = bpy.data.meshes.new(n); me.from_pydata([tuple(map(float, v)) for v in V], [], [tuple(int(i) for i in f) for f in F]); me.materials.append(M); o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); return o
def cubo(a, b, M, sm=0.): x0, y0, z0 = a; x1, y1, z1 = b; o = maglia('c', [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], M); (sm and (lambda q: (setattr(q, 'width', sm), setattr(q, 'segments', 3)))(o.modifiers.new('b', 'BEVEL'))); return o
# x along the train (0..60), z up (0..12), the camera looks towards +y; one unit = 10 metres of the game
BORDO = mat('bordo', (.055, .008, .014), .32); PANNA = mat('panna', (.42, .30, .15), .4); ORO = mat('oro', (.80, .50, .16), .3, 1.); NERO = mat('nero', (.01, .01, .012), .5); TETTO = mat('tetto', (.05, .055, .065), .5); LEGNO = mat('legno', (.20, .075, .025), .45); VELL = mat('vell', (.30, .012, .020), .85); STOFFA = mat('stoffa', (.50, .30, .16), .8, 0, (1., .52, .20), .55); PARAL = mat('paral', (.9, .6, .3), .7, 0, (1., .60, .24), 7.); CARTA = mat('carta', (.80, .76, .66), .8); MURO = mat('muro', (.34, .15, .06), .6)
P = 6.; W2, Z0, Z1 = 2.05, 4.0, 8.55; n = 10
# the wall of the carriage: strips around the windows
cubo((-1, 0, 1.6), (61, .25, Z0), BORDO); cubo((-1, 0, Z1), (61, .25, 10.0), PANNA)
for i in range(n + 1): x = i * P; cubo((x - (P / 2 - W2), 0, Z0), (x + (P / 2 - W2), .25, Z1), BORDO)
for z, h in ((3.55, .10), (Z1 + .28, .10), (1.75, .07), (9.86, .10)): cubo((-1, -.07, z), (61, .02, z + h), ORO, .03)
for i in range(60): # the roof, round
    a, b = math.pi * .5 * i / 60, math.pi * .5 * (i + 1) / 60; cubo((-1, .0 + 3.0 * (1 - math.cos(a)), 10.0 + 1.35 * math.sin(a)), (61, .0 + 3.0 * (1 - math.cos(b)) + .02, 10.0 + 1.35 * math.sin(b)), TETTO)
for i in range(6): cubo((4 + i * 10, 1.4, 11.1), (6.2 + i * 10, 2.4, 11.75), TETTO, .12)
cubo((-1, .3, .5), (61, 2, 1.6), NERO)
def tondo(x, z, r, y, M, s=.18): bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=s, location=(x, y, z), rotation=(math.pi / 2, 0, 0), vertices=48); bpy.context.object.data.materials.append(M)
for c in (8., 13., 47., 52.): tondo(c, .95, .95, .1, NERO); tondo(c, .95, .62, -.02, TETTO); tondo(c, .95, .16, -.12, ORO)
# frames, glass sill, compartment behind
for i in range(n):
    x = P * (i + .5); 
    for a, b in (((x - W2 - .10, -.10, Z0 - .12), (x + W2 + .10, .05, Z0 + .06)), ((x - W2 - .10, -.10, Z1 - .06), (x + W2 + .10, .05, Z1 + .12)), ((x - W2 - .12, -.10, Z0), (x - W2 + .06, .05, Z1)), ((x + W2 - .06, -.10, Z0), (x + W2 + .12, .05, Z1))): cubo(a, b, ORO, .03)
    cubo((x - 2.8, 5.0, 1.6), (x + 2.8, 5.2, 10), MURO); cubo((x - 2.95, .3, 1.6), (x - 2.8, 5.2, 10), LEGNO); cubo((x + 2.8, .3, 1.6), (x + 2.95, 5.2, 10), LEGNO); cubo((x - 2.9, .3, 9.4), (x + 2.9, 5.2, 9.5), LEGNO); cubo((x - 2.9, .3, 2.4), (x + 2.9, 5.2, 2.5), LEGNO)
    for q in range(3): cubo((x - 2.3 + q * 1.6, 4.9, 4.4), (x - 1.0 + q * 1.6, 5.0, 7.6), LEGNO, .05)
    for e in (-1, 1): # curtains with their folds, gathered at the sides
        V, F = [], []; k = 24
        for a in range(k + 1):
            for b in range(13): t = b / 12; w = 1.05 - .42 * math.exp(-((t - .38) / .16) ** 2); xx = x + e * (W2 + .05 - w * a / k); V.append((xx, .55 + .10 * math.sin(a * 1.9), Z0 - .1 + (Z1 - Z0 + .2) * t))
        for a in range(k):
            for b in range(12): F.append((a * 13 + b, a * 13 + b + 1, (a + 1) * 13 + b + 1, (a + 1) * 13 + b))
        o = maglia('t', V, F, VELL); [setattr(p, 'use_smooth', True) for p in o.data.polygons]
    # a table with a little lamp
    if i not in (3,): cubo((x - .9, 1.0, 4.30), (x + .9, 2.4, 4.42), LEGNO, .03); bpy.ops.mesh.primitive_cone_add(radius1=.42, radius2=.22, depth=.55, location=(x + (1.05 if i % 2 else -1.05) * .55, 1.5, 5.35), vertices=40); bpy.context.object.data.materials.append(PARAL); bpy.ops.mesh.primitive_cylinder_add(radius=.05, depth=.7, location=(x + (1.05 if i % 2 else -1.05) * .55, 1.5, 4.75)); bpy.context.object.data.materials.append(ORO)
    L = bpy.data.lights.new('l', 'AREA'); L.energy = 210; L.color = (1., .58, .26); L.size = 1.6; lo = bpy.data.objects.new('l', L); lo.location = (x, 2.2, 9.2); sc.collection.objects.link(lo)
# who travels
b = open(BIN, 'rb').read(); m = struct.unpack('<I', b[:4])[0]; h = json.loads(b[4:4 + m]); o = 4 + m; N = h['nv']; PP = np.frombuffer(b, '<i2', N * 4, o).reshape(-1, 4); o += N * 8; o += N * 4; CC = np.frombuffer(b, 'u1', N * 4, o).reshape(-1, 4); o += N * 4; II = np.frombuffer(b, '<u2', h['ni'], o)
G = bpy.data.materials.new('gente'); G.use_nodes = True; t = G.node_tree; a = t.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'C'; t.links.new(a.outputs['Color'], t.nodes['Principled BSDF'].inputs['Base Color']); t.nodes['Principled BSDF'].inputs['Roughness'].default_value = .6
def ry(a, V, c): s, k = math.sin(a), math.cos(a); q = V - c; return np.stack([q[:, 0] * k + q[:, 2] * s, q[:, 1], -q[:, 0] * s + q[:, 2] * k], 1) + c
def rx(a, V, c): s, k = math.sin(a), math.cos(a); q = V - c; return np.stack([q[:, 0], q[:, 1] * k - q[:, 2] * s, q[:, 1] * s + q[:, 2] * k], 1) + c
def rz(a, V, c): s, k = math.sin(a), math.cos(a); q = V - c; return np.stack([q[:, 0] * k - q[:, 1] * s, q[:, 0] * s + q[:, 1] * k, q[:, 2]], 1) + c
def chi(t, x, y, z, giro, k=11.5, yaw=0, pit=0, ad=0, sa=0, tinta=(1, 1, 1), M=None):
    v, nv, i, ni = h['tipi'][t]; V = PP[v:v + nv, :3] / 32767 * h['k']; f = PP[v:v + nv, 3]; pz, fl = f // 16, f % 16; pe = [np.array(q) for q in h['perni']]
    q = pz == 1; V[q] = ry(yaw, rx(pit, V[q], pe[0]), pe[0]); q = pz == 2; V[q] = rz(-ad, rx(-ad * .35, V[q], pe[1]), pe[1]); q = pz == 3; V[q] = rx(-sa, rz(sa * .25, V[q], pe[2]), pe[2]); V = ry(giro, V, np.zeros(3)) * k
    # game: y up, looks at +z → here z up, looks at -y
    W = np.stack([V[:, 0] + x, -V[:, 2] + y, V[:, 1] + z], 1); T = II[i:i + ni].reshape(-1, 3); o = maglia('g_' + t, W, T, M or G); c = (CC[v:v + nv] / 255.) ** 2.2; c[:, 3] = 1; c[fl == 5, :3] *= np.array(tinta); at = o.data.color_attributes.new('C', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', c.astype(np.float32).ravel()); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; return o
X = lambda i: P * (i + .5)
chi('baffi', X(0) - .2, 2.2, 5.3, .35, yaw=.2, pit=.15); chi('dama', X(1) + .5, 2.2, 5.1, -.5, sa=.5, tinta=(.80, .14, .20)); chi('signore', X(2) - .9, 2.3, 5.1, .9, yaw=.2, sa=.4, tinta=(.2, .4, .8)); chi('cantante', X(2) + .95, 2.3, 5.0, -.9, yaw=-.2, ad=.5)
chi('detective', X(4), 2.1, 5.2, -.15, yaw=-.3, sa=.55); chi('capitano', X(5) + .3, 2.3, 5.1, -.3, yaw=.5); chi('nonna', X(6) - .3, 2.2, 5.0, .3, pit=.3); chi('mago', X(7) + .2, 2.2, 4.8, 0, sa=.3, yaw=-.4); chi('pittrice', X(8) - .8, 2.4, 5.1, .8, yaw=.2); chi('giardiniera', X(8) + .95, 2.3, 5.0, -.8, yaw=-.1, ad=.4); chi('maggiordomo', X(9), 2.4, 5.1, .4, yaw=-.5)
for e in (-1,): cubo((X(0) - .8, .75, 4.25), (X(0) + .55, .80, 5.25), CARTA) # the newspaper
# compartment 3: the blind is down, and on it the shadow of somebody with a raised wing... and of somebody who has seen nothing yet
x = X(3); BL = bpy.data.materials.new('tenda'); BL.use_nodes = True; t = BL.node_tree; t.nodes.clear(); O = t.nodes.new('ShaderNodeOutputMaterial'); A = t.nodes.new('ShaderNodeAddShader'); D = t.nodes.new('ShaderNodeBsdfDiffuse'); T_ = t.nodes.new('ShaderNodeBsdfTranslucent'); D.inputs[0].default_value = (.30, .20, .10, 1); T_.inputs[0].default_value = (.95, .62, .30, 1); t.links.new(D.outputs[0], A.inputs[0]); t.links.new(T_.outputs[0], A.inputs[1]); t.links.new(A.outputs[0], O.inputs[0]); cubo((x - W2 - .1, .85, Z0 + .1), (x + W2 + .1, .87, Z1 + .1), BL)
SC = mat('scuro', (.01, .008, .006), .9); chi('signore', x - .75, 1.55, 4.9, 1.35, k=9.6, M=SC); chi('cuoco', x + .95, 1.5, 5.0, -1.35, k=10., ad=1.9, sa=1.5, M=SC)
for l in [o for o in sc.objects if o.type == 'LIGHT' and abs(o.location.x - x) < .1]: l.location = (x, 4.7, 6.4); l.rotation_euler = (math.pi / 2, 0, math.pi); l.data.size = .5; l.data.energy = 420; l.rotation_euler = (math.radians(-90), 0, 0)
f = bpy.data.curves.new('s', 'FONT'); f.body = '·  ESPRESSO  DEL  MIGLIO  ·'; f.size = .92; f.extrude = .03; f.align_x = 'CENTER'; f.space_character = 1.25; f.font = bpy.data.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'); fo = bpy.data.objects.new('s', f); fo.location = (30, -.05, 9.03); fo.rotation_euler = (math.pi / 2, 0, 0); fo.data.materials.append(BORDO); sc.collection.objects.link(fo)
f2 = f.copy(); f2.body = 'CARROZZA  LETTI        N° 13        PRIMA  CLASSE'; f2.size = .62; f2.materials.clear(); f2.materials.append(ORO); f3 = bpy.data.objects.new('s2', f2); f3.location = (30, -.05, 2.42); f3.rotation_euler = (math.pi / 2, 0, 0); sc.collection.objects.link(f3)
# the moon and the lamp of the garden, from outside
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.10, .16, .30, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .55
S = bpy.data.lights.new('luna', 'SUN'); S.energy = 1.1; S.color = (.55, .72, 1.); S.angle = .1; so = bpy.data.objects.new('luna', S); so.rotation_euler = (math.radians(48), 0, math.radians(-24)); sc.collection.objects.link(so)
c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = 60; co = bpy.data.objects.new('c', c); co.location = (30, -40, 6); co.rotation_euler = (math.pi / 2, 0, 0); sc.collection.objects.link(co); sc.camera = co
sc.render.engine = 'CYCLES'; sc.cycles.samples = SP; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 6; sc.render.film_transparent = True; sc.render.resolution_x, sc.render.resolution_y = 2000, 400; sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = -.35
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.filepath = os.path.abspath(OUT + '.png'); bpy.ops.render.render(write_still=True)
from PIL import Image
im = Image.open(OUT + '.png'); im.save(OUT, quality=84, method=6); os.remove(OUT + '.png'); print(OUT, im.size, os.path.getsize(OUT) // 1024, 'KB')
