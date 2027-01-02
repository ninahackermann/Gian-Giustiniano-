# The valley behind the great cherry tree of «Uova al nido» (209): one picture, rendered once (the eye of the game never moves).
# python valle_ciliegi.py -- <out folder> 4096 36      -> col.npy (linear rgb), prof.npy (km); then art/valle_ciliegi.py <out folder> game/foto/valle.webp 78
import bpy, sys, math, numpy as np
A = sys.argv[sys.argv.index('--') + 1:]; OUT, W, SP = A[0], int(A[1]), int(A[2]); LON, LA0, LA1 = 62, -10, 14; H = round(W * (LA1 - LA0) / (2 * LON))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; rs = np.random.RandomState(7)
# ---- noise ----
def rum(x, y, seme=0):
    def h(i, j): n = (i.astype(np.int64) * 374761393 + j.astype(np.int64) * 668265263 + seme * 974711) & 0xffffffff; n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff; return ((n ^ (n >> 16)) & 0xffff) / 65535.0
    i, j = np.floor(x), np.floor(y); f, g = x - i, y - j; f = f * f * f * (f * (f * 6 - 15) + 10); g = g * g * g * (g * (g * 6 - 15) + 10)
    return (h(i, j) * (1 - f) + h(i + 1, j) * f) * (1 - g) + (h(i, j + 1) * (1 - f) + h(i + 1, j + 1) * f) * g
def fbm(x, y, o, seme=0, g=0.5): s = 0; a = 1; t = 0; 
def fbm(x, y, o, seme=0, g=0.5):
    s = 0; a = 1.0; t = 0
    for k in range(o): s = s + a * (rum(x * 2 ** k + 17.3 * k, y * 2 ** k - 9.1 * k, seme + k) * 2 - 1); t += a; a *= g
    return s / t
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
# ---- the land: metres, the eye at (0, 0, 46) on the edge of a hill; y = ahead, x = to the right ----
OCCHIO = 46.0
fiume = lambda y: 90 * np.sin(y * 0.0032 + 0.6) + 55 * np.sin(y * 0.0071 + 2) - 20
def terra(x, y):
    d = np.abs(x - fiume(y)); v = ss(40, 620, d); r = np.hypot(x, y)
    h = -6 + 62 * v * (0.72 + 0.5 * fbm(x / 420, y / 420, 4, 3)) + 30 * v * fbm(x / 190 + 4, y / 190, 4, 11) + 5 * fbm(x / 46, y / 46, 3, 5) * v + 1.2 * fbm(x / 15, y / 15, 2, 8)
    h = h + ss(900, 2600, y) * (150 * (0.5 + 0.5 * fbm(x / 900, y / 900, 5, 21)) + 40 * fbm(x / 260, y / 260, 4, 23)) * (0.35 + 0.65 * ss(60, 700, d))
    h = np.where(d < 22, np.minimum(h, -7 + 0.02 * d), h)
    return h + (34 - h) * ss(150, 60, r) * 0.9
def griglia(nome, X, Y, Z, mat):
    n, m = X.shape; V = np.stack([X, Y, Z], -1).reshape(-1, 3); i = np.arange(n * m).reshape(n, m); F = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4)
    me = bpy.data.meshes.new(nome); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, 4, dtype=np.int32)); me.polygons.foreach_set('loop_total', np.full(len(F), 4, dtype=np.int32)); me.update(); me.validate(); me.polygons.foreach_set('use_smooth', np.ones(len(F), dtype=bool)); o = bpy.data.objects.new(nome, me); sc.collection.objects.link(o); me.materials.append(mat); return o
def materia(nome, col=(0.5, 0.5, 0.5), ro=0.9):
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = ro; 
    for k in ('Specular IOR Level', 'Specular'):
        if k in b.inputs: b.inputs[k].default_value = 0.15
    return m
def a_colori(nome, ro=0.95):
    m = materia(nome, ro=ro); t = m.node_tree; a = t.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; t.links.new(a.outputs['Color'], t.nodes['Principled BSDF'].inputs['Base Color']); return m
def tinge(o, C): me = o.data; a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([C, np.ones((len(C), 1))], 1).astype(np.float32).ravel())
# ---- the meadows: patches with hedges between them, like a quilt ----
pezze = [(0.155, 0.275, 0.045), (0.205, 0.325, 0.055), (0.115, 0.225, 0.040), (0.270, 0.330, 0.075), (0.58, 0.50, 0.055), (0.185, 0.300, 0.050), (0.33, 0.36, 0.11), (0.135, 0.255, 0.050)]
def campi(x, y):
    u = x / 135 + 0.35 * fbm(x / 300, y / 300, 2, 31); v = y / 170 + 0.35 * fbm(x / 300 + 9, y / 300, 2, 33); i, j = np.floor(u), np.floor(v); k = ((i * 7 + j * 13 + np.floor(rum(i * 3.1, j * 2.7, 41) * 8)) % len(pezze)).astype(int); b = np.minimum(np.minimum(u - i, i + 1 - u) * 135, np.minimum(v - j, j + 1 - v) * 170); return k, b, u, v
def bosco(x, y): r = np.hypot(x, y); return ss(0.02, 0.22, fbm(x / 230 + 31, y / 230, 4, 51) + 0.35 * ss(1100, 2400, y) + 0.10 * ss(300, 800, np.abs(x - fiume(y))) - 0.12)
def colora(X, Y):
    k, b, u, v = campi(X, Y); C = np.array(pezze)[k]; n = fbm(X / 30, Y / 30, 4, 61); righe = 0.5 + 0.5 * np.sin((u * 0.8 + v * 0.3) * 190 + k * 2); C = C * (1 + 0.22 * n + 0.10 * (righe - 0.5) * (k % 3 == 0))[..., None]; w = bosco(X, Y)[..., None]; C = C * (1 - w) + np.array([0.060, 0.105, 0.030]) * w
    d = np.abs(X - fiume(Y)); q = ss(34, 24, d)[..., None]; C = C * (1 - q) + np.array([0.30, 0.29, 0.20]) * q; return np.clip(C, 0, 1)
M = a_colori('prato')
# near (fine), far (coarse): strips in polar coordinates, so that the detail goes where the eye sees it
T = np.radians(np.linspace(-LON - 8, LON + 8, 1320)); R = 55 * (5200 / 55) ** np.linspace(0, 1, 900); RR, TT = np.meshgrid(R, T, indexing='ij'); X, Y = RR * np.sin(TT), RR * np.cos(TT); o = griglia('terra', X, Y, terra(X, Y), M); tinge(o, colora(X, Y).reshape(-1, 3))
# ---- the river, the mountains ----
ac = materia('acqua', (0.10, 0.22, 0.27), 0.08); yy = np.linspace(60, 3000, 300); xx = np.linspace(-30, 30, 4); YY, XX = np.meshgrid(yy, xx, indexing='ij'); griglia('fiume', XX + fiume(YY), YY, np.full_like(XX, -6.4), ac)
def creste(x, y, o, seme): # ridges: sharp crests, smaller ones on their sides
    s = 0; a = 1.0; t = 0; w = 1.0
    for k in range(o): r = 1 - np.abs(rum(x * 2 ** k + 13.7 * k, y * 2 ** k - 7.3 * k, seme + k) * 2 - 1); r = r * r; s = s + a * r * w; t += a; w = np.clip(r * 1.6, 0, 1); a *= 0.52
    return s / t
def monti(r0, r1, a, seme, base, neve, largo, punte):
    T = np.radians(np.linspace(-LON - 9, LON + 9, 2360)); R = np.linspace(r0, r1, 300); RR, TT = np.meshgrid(R, T, indexing='ij'); X, Y = RR * np.sin(TT), RR * np.cos(TT); f = ss(r0, r0 + (r1 - r0) * 0.45, RR) * ss(r1, r0 + (r1 - r0) * 0.70, RR); cr = creste(X / largo, Y / largo, 7, seme); su = 0.42 + 0.58 * ss(-0.45, 0.55, fbm(TT * 2.6 + seme, RR * 0 + 2, 3, seme + 9)); Z = base + a * f * su * (0.20 + 1.25 * np.clip(cr, 0, 1) ** punte) + 22 * fbm(X / 260, Y / 260, 4, seme + 3) * f
    o = griglia('monti%d' % seme, X, Y, Z, a_colori('m%d' % seme)); dz = np.gradient(Z, axis=0) / (R[1] - R[0]); dx = np.gradient(Z, axis=1) / (RR * (T[1] - T[0])); pend = np.hypot(dz, dx); n = fbm(X / 340, Y / 340, 4, seme + 5); s = ss(neve - 90, neve + 110, Z + 150 * n) * ss(1.55, 0.80, pend); roccia = ss(neve * 0.55, neve * 0.88, Z + 110 * n); C = np.array([0.070, 0.115, 0.040]) * (1 - roccia[..., None]) + np.array([0.215, 0.205, 0.205]) * roccia[..., None]; C = C * (1 - s[..., None]) + np.array([0.90, 0.92, 0.96]) * s[..., None]; tinge(o, np.clip(C * (1 + 0.18 * n[..., None]), 0, 1).reshape(-1, 3)); return o
monti(3800, 7600, 560, 71, 30, 9000, 1500, 1.2); monti(8500, 16500, 2350, 86, 60, 1020, 4300, 1.45)
# ---- trees: seeds on the land, each kind one mesh copied on all its seeds ----
def chioma(nome, col, r=1.0, al=1.25, seme=0, tronco=True, amp=0.34, sotto=0.5):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=1); o = bpy.context.object; me = o.data; n = len(me.vertices); P = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', P); P = P.reshape(-1, 3); N = P.copy(); f = 1 + amp * (fbm(N[:, 0] * 1.7 + seme + N[:, 2], N[:, 1] * 1.7 + 3 * N[:, 2], 3, 91 + seme)) + 0.30 * amp * fbm(N[:, 0] * 6 + seme + 4 * N[:, 2], N[:, 1] * 6 + 5 * N[:, 2], 2, 95 + seme); Q = N * f[:, None] * np.array([r, r, r * al]); Q[:, 2] += r * al * 0.82 + sotto; me.vertices.foreach_set('co', Q.astype(np.float32).ravel()); me.update(); C = np.array(col) * (0.62 + 0.38 * ss(-0.7, 0.8, N[:, 2]) + 0.30 * (f - 1))[:, None]; tinge(o, np.clip(C, 0, 1)); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), dtype=bool)); me.materials.append(a_colori('c_' + nome)); o.name = nome; return o
def semina(nome, P, o, mi, ma):
    for k in range(3):
        L = P[k::3]
        if not len(L): continue
        me = bpy.data.meshes.new(nome + str(k)); me.vertices.add(len(L)); me.vertices.foreach_set('co', L.astype(np.float32).ravel()); me.update(); pa = bpy.data.objects.new(nome + '_p%d' % k, me); sc.collection.objects.link(pa); pa.instance_type = 'VERTS'; pa.show_instancer_for_render = False; c = bpy.data.objects.new(nome + '_c%d' % k, o.data); sc.collection.objects.link(c); c.parent = pa; s = mi + (ma - mi) * k / 2; c.scale = (s, s, s * (0.95 + 0.1 * k)); c.rotation_euler = (0, 0, 2.1 * k)
    o.hide_render = True
def punti(n, r0, r1, p): n = int(n * (LON + 6) / 56); a = np.radians(rs.uniform(-LON - 6, LON + 6, n)); r = r0 * (r1 / r0) ** rs.uniform(0, 1, n); x, y = r * np.sin(a), r * np.cos(a); k = rs.uniform(0, 1, n) < p(x, y, r); x, y = x[k], y[k]; return np.stack([x, y, terra(x, y) - 0.3], -1)
asciutto = lambda x, y: np.abs(x - fiume(y)) > 30
semina('querce', punti(95000, 110, 4200, lambda x, y, r: bosco(x, y) ** 1.6 * asciutto(x, y) * 0.55), chioma('q', (0.085, 0.165, 0.030), 4.6, 1.1, 1), 0.8, 1.35)
semina('chiare', punti(95000, 110, 4200, lambda x, y, r: bosco(x, y) ** 1.6 * asciutto(x, y) * 0.35), chioma('f', (0.170, 0.270, 0.040), 4.2, 1.2, 4), 0.8, 1.3)
siepe = lambda x, y, r: ((campi(x, y)[1] < 2.6) & asciutto(x, y)) * (bosco(x, y) < 0.5) * 0.75
semina('siepi', punti(160000, 100, 2400, siepe), chioma('s', (0.080, 0.150, 0.032), 2.3, 1.05, 7, sotto=0), 0.8, 1.5)
# the orchards in bloom: in rows, on two or three of the patches
def frutteto(k0):
    L = []
    for i in range(-9, 10):
        for j in range(0, 9):
            x0, y0 = (i + 0.5) * 135, (j + 0.9) * 170
            if (i * 5 + j * 3 + k0) % 7 or abs(x0 - fiume(np.array(y0))) < 90: continue
            for a in np.arange(-50, 51, 9.0):
                for b in np.arange(-64, 65, 7.5): L.append((x0 + a + 0.14 * b, y0 + b - 0.1 * a))
    P = np.array(L); P = P[(bosco(P[:, 0], P[:, 1]) < 0.35) & asciutto(P[:, 0], P[:, 1])]; P += rs.normal(0, 0.45, P.shape); return np.stack([P[:, 0], P[:, 1], terra(P[:, 0], P[:, 1]) - 0.2], -1)
semina('rosa', frutteto(0), chioma('r', (0.80, 0.40, 0.47), 2.7, 0.92, 9), 0.85, 1.15); semina('bianchi', frutteto(3), chioma('b', (0.86, 0.78, 0.74), 2.7, 0.92, 12), 0.85, 1.15)
semina('pioppi', np.concatenate([np.stack([fiume(yy) + sd * (31 + rs.uniform(0, 7, len(yy))), yy, terra(fiume(yy) + sd * 36, yy) - 0.3], -1) for sd in (-1, 1) for yy in [np.sort(rs.uniform(110, 2300, 210))]]), chioma('p', (0.150, 0.250, 0.045), 2.2, 2.9, 15, amp=0.22), 0.8, 1.35)
# ---- a few farms and a village by the river ----
muro, tetto = materia('muro', (0.66, 0.56, 0.44)), materia('tetto', (0.38, 0.135, 0.070))
def casa(x, y, a, l, p, h, rot=0):
    z = float(terra(np.array([x]), np.array([y]))[0]) - 0.6; V = [(-l, -p, 0), (l, -p, 0), (l, p, 0), (-l, p, 0), (-l, -p, h), (l, -p, h), (l, p, h), (-l, p, h), (-l, 0, h + p * 0.62), (l, 0, h + p * 0.62)]; e = 0.5; T_ = [(-l - e, -p - e, h - 0.3), (l + e, -p - e, h - 0.3), (l + e, 0, h + p * 0.62 + 0.15), (-l - e, 0, h + p * 0.62 + 0.15), (l + e, p + e, h - 0.3), (-l - e, p + e, h - 0.3)]
    for nome, VV, F, m in (('mu', V, [(0, 1, 5, 4), (1, 2, 6, 9, 5), (2, 3, 7, 6), (3, 0, 4, 8, 7)], muro), ('te', T_, [(0, 1, 2, 3), (3, 2, 4, 5)], tetto)): me = bpy.data.meshes.new(nome); me.from_pydata(VV, [], F); me.update(); me.materials.append(m); o = bpy.data.objects.new(nome, me); sc.collection.objects.link(o); o.location = (x, y, z); o.rotation_euler = (0, 0, a)
for i in range(46):
    a = rs.uniform(0, 6.28); r = 88 * rs.uniform(0, 1) ** 0.6; x, y = 205 + r * math.cos(a), 760 + r * 1.3 * math.sin(a); casa(x, y, rs.choice([0.2, 1.77]) + rs.normal(0, 0.15), rs.uniform(4.5, 8), rs.uniform(3.2, 4.6), rs.uniform(5, 8.5))
casa(212, 752, 0.2, 2.6, 2.6, 27)
for x, y in [(-190, 420), (-176, 436), (118, 330), (-420, 760), (-404, 772), (430, 1100), (446, 1090), (-90, 980), (-310, 1250)]: casa(x, y, rs.uniform(0, 3), rs.uniform(6, 9), 4.4, 6.5)
# ---- sun, sky, eye ----
su = bpy.data.lights.new('sole', 'SUN'); su.energy = 4.2; su.angle = 0.02; su.color = (1.0, 0.90, 0.76); so = bpy.data.objects.new('sole', su); sc.collection.objects.link(so)
from mathutils import Vector
SOLE = Vector((-0.72, -0.30, 0.56)).normalized(); so.rotation_euler = SOLE.to_track_quat('Z', 'Y').to_euler() # (the same side as in the game: from the left, a little behind the eye)
w = bpy.data.worlds.new('cielo'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (0.50, 0.68, 1.0, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 0.85
c = bpy.data.cameras.new('o'); co = bpy.data.objects.new('o', c); sc.collection.objects.link(co); sc.camera = co; co.location = (0, 0, OCCHIO); co.rotation_euler = (math.pi / 2, 0, 0); c.type = 'PANO'; c.clip_end = 40000
P_ = c if hasattr(c, 'panorama_type') else c.cycles; P_.panorama_type = 'EQUIRECTANGULAR'; P_.longitude_min, P_.longitude_max, P_.latitude_min, P_.latitude_max = [math.radians(q) for q in (-LON, LON, LA0, LA1)]
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SP; sc.cycles.max_bounces = 3; sc.cycles.use_denoising = False; sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.film_transparent = True; sc.view_layers[0].use_pass_z = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 3
sc.render.image_settings.file_format = 'OPEN_EXR'; sc.render.image_settings.color_depth = '16'; sc.render.image_settings.color_mode = 'RGBA'; sc.view_settings.view_transform = 'Raw' if 'Raw' in [e.identifier for e in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Standard'
def leggi(f): i = bpy.data.images.load(f); i.colorspace_settings.name = 'Non-Color'; w, h = i.size; p = np.empty(w * h * 4, np.float32); i.pixels.foreach_get(p); return p.reshape(h, w, 4)[::-1]
sc.render.filepath = OUT + '/col.exr'; bpy.ops.render.render(write_still=True); np.save(OUT + '/col.npy', leggi(OUT + '/col.exr'))
m = bpy.data.materials.new('lontano'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); e, k, q, d = t.nodes.new('ShaderNodeEmission'), t.nodes.new('ShaderNodeCameraData'), t.nodes.new('ShaderNodeOutputMaterial'), t.nodes.new('ShaderNodeMath'); d.operation = 'DIVIDE'; d.inputs[1].default_value = 1000; t.links.new(k.outputs['View Distance'], d.inputs[0]); t.links.new(d.outputs[0], e.inputs['Strength']); e.inputs['Color'].default_value = (1, 1, 1, 1); t.links.new(e.outputs[0], q.inputs['Surface'])
sc.view_layers[0].material_override = m; sc.cycles.samples = max(4, SP // 6); sc.cycles.max_bounces = 0; sc.render.filepath = OUT + '/prof.exr'; bpy.ops.render.render(write_still=True); np.save(OUT + '/prof.npy', leggi(OUT + '/prof.exr')); print('FATTO', W, H)
