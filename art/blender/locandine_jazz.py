"""Pista Jazz: i cartelloni giganti. Quattro musical inventati per il gioco, con le calopsite come dive: titoli, scene, costumi e colori
sono originali. Ogni locandina e' un piccolo teatrino in rilievo, largo 12 e alto 6; il foglio e' 2 x 2.
blender --background --python locandine_jazz.py -- cartella"""
import bpy, math, sys, os, random
from mathutils import Vector as V
W = sys.argv[sys.argv.index('--') + 1]; R = random.Random(5)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; OX = OZ = 0
def mat(n, c, r=.55, em=0, m=0):
    k = bpy.data.materials.get(n)
    if k: return k
    k = bpy.data.materials.new(n); k.use_nodes = True; I = k.node_tree.nodes['Principled BSDF'].inputs; I['Base Color'].default_value = (*c, 1); I['Roughness'].default_value = r; I['Metallic'].default_value = m
    if em: I['Emission Color'].default_value = (*c, 1); I['Emission Strength'].default_value = em
    return k
def ogg(me, m): me.materials.append(m); o = bpy.data.objects.new('o', me); sc.collection.objects.link(o); return o
def ritaglia(P): # niente esce dalla propria locandina
    for k, lim, s in ((0, 0, 1), (0, 12, -1), (1, 0, 1), (1, 6, -1)):
        o = []; d = lambda p: s * (p[k] - lim)
        for i, p in enumerate(P):
            q = P[i - 1]; a, b = d(q), d(p)
            if (a >= 0) != (b >= 0): f = a / (a - b); o.append((q[0] + (p[0] - q[0]) * f, q[1] + (p[1] - q[1]) * f))
            if b >= 0: o.append(p)
        P = o
        if not P: break
    return P
def lastra(P, y, m, sp=.08): # sagoma piatta (x, z) con un po' di spessore
    P = ritaglia(list(P))
    if len(P) < 3: return
    n = len(P); v = [(OX + x, y, OZ + z) for x, z in P] + [(OX + x, y + sp, OZ + z) for x, z in P]; me = bpy.data.meshes.new('l'); me.from_pydata(v, [], [tuple(range(n)), tuple(range(n, 2 * n))[::-1], *[(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]]); return ogg(me, m)
def box(x0, x1, z0, z1, y, m, sp=.08): return lastra([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], y, m, sp)
def cerchio(x, z, r, y, m, sp=.08, rz=None, a0=0, a1=math.tau, n=48): return lastra([(x + r * math.cos(a0 + (a1 - a0) * i / n), z + (rz or r) * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n)], y, m, sp)
def palla(x, z, r, y, m, sx=1, sz=1, rot=0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, radius=r, location=(OX + x, y, OZ + z), rotation=(0, rot, 0)); o = bpy.context.object; o.scale = (sx, .55, sz); o.data.materials.append(m); o.data.shade_smooth(); return o
def tubo(P, r, y, m):
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 3; cu.use_fill_caps = True; s = cu.splines.new('NURBS'); s.points.add(len(P) - 1); s.use_endpoint_u = True; s.order_u = 3
    for i, (x, z) in enumerate(P): s.points[i].co = (OX + x, y, OZ + z, 1)
    return ogg(cu, m)
FN = 'C:/Windows/Fonts/'; font = lambda *L: next((FN + f for f in L if os.path.exists(FN + f)), None); DECO, CORSIVO = font('BRITANIC.TTF', 'GOTHICB.TTF', 'arialbd.ttf'), font('BRUSHSCI.TTF', 'segoescb.ttf', 'georgiaz.ttf')
def scritta(t, x, z, h, m, largo, f=DECO, y=-1.1):
    cu = bpy.data.curves.new('s', 'FONT'); cu.body = t; cu.size = h; cu.align_x = cu.align_y = 'CENTER'; cu.extrude = .05
    if f: cu.font = bpy.data.fonts.load(f, check_existing=True)
    o = ogg(cu, m); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (OX + x, y, OZ + z); bpy.context.view_layer.update()
    if o.dimensions.x > largo: o.scale = (largo / o.dimensions.x,) * 3
    return o
crema, giallo, guancia, becco, nero = mat('crema', (.90, .82, .64)), mat('giallo', (.98, .66, .06)), mat('guancia', (.90, .20, .03)), mat('becco', (.20, .14, .13)), mat('nero', (.02, .02, .025), .25)
bianco, oro, grigio = mat('bianco', (.95, .94, .90), .4), mat('oro', (.85, .55, .14), .25, 0, .9), mat('grigio', (.40, .41, .46))
def calopsita(x, z, s, verso=1, corpo=crema, papillon=None, cilindro=False, ali=(.9, -.3), y=-.6):
    """la nostra calopsita: ciuffo giallo, guance arancioni; verso = da che parte guarda, ali = quanto sono alzate"""
    p = lambda a, b: (x + a * s * verso, z + b * s); d = lambda a, b, r, yy, m, sx=1, sz=1, rot=0: palla(*p(a, b), r * s, yy, m, sx, sz, rot * verso)
    lastra([p(-.18, .5), p(-.62, -.72), p(-.36, -.78), p(.12, .3)][::verso], y + .12, grigio); d(0, .78, .56, y, corpo, .8, 1.12); d(.12, 1.62, .42, y - .1, crema)
    for k in range(4): tubo([p(.08 - k * .09, 1.95 - k * .04), p(-.02 - k * .16, 2.32 - k * .08), p(-.26 - k * .17, 2.62 - k * .16)], .055 * s, y - .12, giallo)
    d(-.06, 1.50, .125, y - .33 * s, guancia); d(.26, 1.70, .062, y - .33 * s, nero); d(.275, 1.72, .02, y - .38 * s, bianco); lastra([p(.44, 1.72), p(.62, 1.66), p(.72, 1.50), p(.64, 1.34), p(.55, 1.46), p(.44, 1.44)][::-verso], y - .30 * s, becco)
    for sg, a in zip((1, -1), ali): c, q = math.cos(a), math.sin(a); d(sg * .42 + sg * c * .42, .95 + q * .42, .5, y - .18, grigio if corpo is crema else corpo, 1.1, .36, -a * sg); d(sg * .42 + sg * c * .36, .97 + q * .36, .3, y - .34, bianco, 1.1, .4, -a * sg)
    for a in (-.16, .2): tubo([p(a, .28), p(a + .03, -.02), p(a + .2, -.06)], .045 * s, y - .1, guancia)
    if papillon: lastra([p(-.10, 1.36), p(-.10, 1.12), p(.14, 1.22), p(.38, 1.12), p(.38, 1.36), p(.14, 1.27)], y - .5 * s, papillon)
    if cilindro: box(*sorted((p(-.32, 0)[0], p(.42, 0)[0])), p(0, 1.98)[1], p(0, 2.05)[1], y - .3, nero); box(*sorted((p(-.18, 0)[0], p(.28, 0)[0])), p(0, 2.05)[1], p(0, 2.55)[1], y - .3, nero); box(*sorted((p(-.18, 0)[0], p(.28, 0)[0])), p(0, 2.08)[1], p(0, 2.17)[1], y - .33, papillon or oro)
def fondo(c): box(0, 12, 0, 6, .6, c); [box(a, b, q, e, -1.3, oro, .3) for a, b, q, e in ((0, 12, 0, .14), (0, 12, 5.86, 6), (0, .14, 0, 6), (11.86, 12, 0, 6))]
def stelle(m, n, z0=2.6):
    for _ in range(n): x, z, r = R.uniform(.4, 11.6), R.uniform(z0, 5.7), R.uniform(.03, .09); lastra([(x + (r if i % 2 == 0 else r * .35) * math.cos(i * math.pi / 4), z + (r if i % 2 == 0 else r * .35) * math.sin(i * math.pi / 4)) for i in range(8)], .5, m, .03)
def nota(x, z, s, m, y=-.5): palla(x, z, .2 * s, y, m, 1.2, .85, -.4); tubo([(x + .2 * s, z), (x + .2 * s, z + .5 * s), (x + .2 * s, z + 1.0 * s)], .035 * s, y, m); tubo([(x + .2 * s, z + 1.0 * s), (x + .45 * s, z + .85 * s), (x + .5 * s, z + .55 * s)], .045 * s, y, m)
# 1. tre ballerine di tip tap sui comignoli, all'alba
OX, OZ = 0, 6; fondo(mat('alba', (.93, .42, .24), em=.12)); so = mat('sole', (1, .80, .36), em=.8); cerchio(8.6, 2.2, 1.9, .5, so)
for i in range(9): a = i / 8 * math.pi; lastra([(8.6 + 2.2 * math.cos(a - .04), 2.2 + 2.2 * math.sin(a - .04)), (8.6 + 5.2 * math.cos(a - .07), 2.2 + 5.2 * math.sin(a - .07)), (8.6 + 5.2 * math.cos(a + .07), 2.2 + 5.2 * math.sin(a + .07)), (8.6 + 2.2 * math.cos(a + .04), 2.2 + 2.2 * math.sin(a + .04))], .52, mat('raggio', (.98, .62, .30), em=.2), .03)
for x, w, h, c in ((0, 2.6, 1.5, (.16, .22, .30)), (2.4, 2.5, 1.0, (.24, .16, .22)), (4.7, 2.7, 1.7, (.13, .27, .31)), (7.3, 2.4, 1.2, (.27, .15, .18)), (9.6, 2.4, 1.8, (.15, .19, .30))):
    t = mat('tetto%.1f' % x, c); lastra([(x, 0), (x + w, 0), (x + w, h * .7), (x + w / 2, h), (x, h * .7)], .1, t, .3); [box(x + w * q, x + w * q + .28, .25, .62, -.02, mat('fin', (1, .74, .34), em=.9)) for q in (.2, .6)]
for i, (x, z, v) in enumerate(((6.1, 1.75, 1), (8.5, 1.3, -1), (10.75, 1.85, -1))): box(x - .34, x + .34, z - .75, z - .1, -.2, mat('comignolo', (.52, .20, .13))); calopsita(x, z, .95, v, papillon=mat('verde_a', (.03, .36, .30)), cilindro=True, ali=((1.0, -.2), (.2, .9), (.8, .7))[i])
scritta('TIP TAP', 2.75, 4.65, 1.35, bianco, 4.8); scritta('SUI TETTI', 2.75, 3.45, 1.0, mat('blu_t', (.05, .10, .20)), 4.8); scritta('tutta la città balla', 2.75, 2.5, .55, bianco, 4.6, CORSIVO)
# 2. la luna suona il pianoforte in mezzo al mare
OX, OZ = 6 * 2, 6; fondo(mat('notte', (.02, .09, .16), em=.1)); stelle(mat('stella', (1, .90, .62), em=1.6), 60); lu = mat('luna', (1, .88, .55), .6, .45); cerchio(7.6, 3.5, 1.75, .2, lu, .3); palla(8.15, 3.25, .24, -.1, mat('gota', (.98, .60, .36), .7, .2)); palla(6.75, 3.25, .24, -.1, mat('gota', (0, 0, 0)))
for x in (7.0, 7.95): tubo([(x - .2, 3.8), (x, 3.66), (x + .2, 3.8)], .05, .05, nero)
tubo([(7.1, 2.95), (7.5, 2.75), (7.9, 2.95)], .055, .05, nero)
for j in range(3): m = mat('onda%d' % j, ((.03, .26, .34), (.04, .35, .42), (.06, .46, .50))[j]); n = 60; lastra([(0, 0), (12, 0)] + [(12 - 12 * i / n, 1.45 - j * .42 + .16 * math.sin(i * .62 + j * 2)) for i in range(n + 1)], .15 - j * .45, m)
lastra([(5.7, 1.2), (10.4, 1.2), (10.5, 1.75), (9.4, 1.95), (8.6, 1.8), (5.7, 1.8)], -.55, nero, .3); lastra([(6.6, 1.85), (10.4, 1.9), (10.9, 3.1), (9.6, 3.35), (8.7, 2.75)], -.25, mat('coperchio', (.05, .05, .07), .15)); box(5.35, 6.7, 1.42, 1.62, -.72, bianco); [box(5.45 + i * .15, 5.52 + i * .15, 1.5, 1.63, -.76, nero) for i in range(8)]
tubo([(6.1, 2.6), (5.6, 2.2), (5.75, 1.75)], .13, -.35, lu); calopsita(9.7, 1.95, .8, -1, papillon=mat('rosso_p', (.65, .05, .07)), ali=(.9, .5), y=-.8); [nota(x, z, s, giallo) for x, z, s in ((10.9, 3.9, .7), (11.0, 2.6, .55), (5.2, 3.4, .6), (4.9, 4.7, .5))]
scritta('LA LUNA', 2.55, 4.75, 1.15, mat('t_luna', (1, .88, .55), em=.25), 4.3); scritta('AL PIANOFORTE', 2.55, 3.75, .8, bianco, 4.3); scritta('una serenata sul mare', 2.55, 2.9, .5, giallo, 4.2, CORSIVO)
# 3. l'orchestra gira su un disco gigante
OX, OZ = 0, 0; fondo(mat('verde_f', (.02, .25, .19), em=.08))
for i in range(12): a = i / 12 * math.tau; lastra([(4.6, 2.6), (4.6 + 9 * math.cos(a - .09), 2.6 + 9 * math.sin(a - .09)), (4.6 + 9 * math.cos(a + .09), 2.6 + 9 * math.sin(a + .09))], .55, mat('verde_r', (.05, .36, .26), em=.08), .03)
cerchio(4.6, 1.5, 4.0, .2, nero, .2, 1.05); [cerchio(4.6, 1.52, q, .19 - i * .01, mat('solco%d' % (i % 2), ((.07, .07, .08), (.03, .03, .035))[i % 2], .3), .02, q * .262) for i, q in enumerate((3.7, 3.3, 2.9, 2.5, 2.1))]; cerchio(4.6, 1.55, 1.3, .08, mat('etichetta', (.82, .20, .10)), .05, .36)
for i, (x, z, v) in enumerate(((2.1, 1.7, 1), (4.6, 1.95, 1), (7.0, 1.7, -1))): calopsita(x, z, 1.05, v, papillon=mat('bianco_p', (.95, .94, .90)), ali=((.3, .5), (1.1, 1.1), (.4, .3))[i], y=-.7)
tubo([(2.95, 3.25), (3.5, 3.15), (3.95, 3.2)], .06, -1.0, oro); lastra([(3.85, 3.15), (4.3, 2.88), (4.3, 3.55), (3.85, 3.27)], -1.05, oro); palla(3.3, 3.02, .14, -1.0, oro, 1.6, 1); cerchio(6.0, 2.35, .42, -1.15, bianco, .25); cerchio(6.0, 2.35, .35, -1.18, mat('tamburo', (.80, .18, .12)), .05); [tubo([(6.7 - i * .1, 2.95), (6.35, 2.75), (6.0 + i * .15, 2.62)], .03, -1.25, oro) for i in (0, 1)]
scritta('GRAN', 10.0, 4.95, 1.0, giallo, 3.3); scritta('GIRO DI', 10.0, 4.05, .95, bianco, 3.3); scritta('SWING', 10.0, 2.95, 1.35, giallo, 3.4); scritta('33 giri di felicità', 10.0, 2.0, .5, bianco, 3.2, CORSIVO)
# 4. in volo su una mongolfiera a forma di grammofono
OX, OZ = 12, 0; fondo(mat('cielo', (.22, .58, .74), em=.1)); nv = mat('nuvola', (.96, .93, .88), .9)
for x, z, s in ((1.55, .75, 1.1), (3.6, .85, 1.2), (6.0, .8, 1.2), (8.6, .85, 1.2), (10.45, .8, 1.1), (10.9, 4.9, .6), (5.3, 5.0, .55)): [palla(x + a * s, z + b * s, .6 * s, .25, nv) for a, b in ((-.6, 0), (0, .25), (.6, 0))]
for i in range(8): a0, a1 = i / 8, (i + 1) / 8; f = lambda t: math.pi * (1.02 - 1.04 * t); lastra([(8.3 + .28 * math.cos(f(a0)), 2.55 + .15 * math.sin(f(a0))), (8.3 + 2.1 * math.cos(f(a0)), 3.65 + 1.75 * math.sin(f(a0))), (8.3 + 2.1 * math.cos(f((a0 + a1) / 2)), 3.65 + 1.9 * math.sin(f((a0 + a1) / 2))), (8.3 + 2.1 * math.cos(f(a1)), 3.65 + 1.75 * math.sin(f(a1))), (8.3 + .28 * math.cos(f(a1)), 2.55 + .15 * math.sin(f(a1)))], -.1, (mat('petalo_a', (.88, .22, .20)), mat('petalo_b', (.98, .80, .42)))[i % 2], .15)
for x in (-.5, .5): tubo([(8.3 + x * .5, 2.6), (8.3 + x, 2.2), (8.3 + x * 1.3, 1.75)], .035, -.3, oro)
calopsita(8.3, 1.35, .72, -1, papillon=mat('blu_p', (.05, .12, .42)), ali=(.9, .9), y=-.5); box(7.45, 9.15, .95, 1.75, -.95, mat('cesto', (.42, .22, .09)), .3); [box(7.45, 9.15, 1.05 + i * .2, 1.1 + i * .2, -.99, oro, .03) for i in range(4)]; [nota(x, z, s, mat('blu_n', (.05, .12, .30))) for x, z, s in ((5.6, 2.9, .7), (11.0, 3.2, .7), (6.0, 1.7, .5))]
scritta('CON LA TESTA', 2.85, 4.75, .9, bianco, 4.9); scritta('TRA LE NOTE', 2.85, 3.7, 1.0, mat('blu_n', (0, 0, 0)), 4.9); scritta('un musical da volarci sopra', 2.85, 2.75, .5, bianco, 4.8, CORSIVO)
OX = OZ = 0; ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(ca); sc.camera = ca; ca.data.type = 'ORTHO'; ca.data.ortho_scale = 24; ca.location = (12, -40, 6); ca.rotation_euler = (math.pi / 2, 0, 0); ca.data.clip_end = 100
s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 1.5; s.data.angle = .2; s.rotation_euler = (.85, -.4, 0); sc.collection.objects.link(s)
wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1); wo.node_tree.nodes['Background'].inputs[1].default_value = .42
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 64; sc.cycles.adaptive_threshold = .03; sc.cycles.use_denoising = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 3; sc.view_settings.view_transform = 'Standard'
sc.render.resolution_x, sc.render.resolution_y = 2048, 1024; g = sc.render.image_settings; g.file_format = 'WEBP'; g.quality = 86; sc.render.filepath = W + '/locandine.webp'; bpy.ops.render.render(write_still=True); print('RISULTATO locandine', os.path.getsize(W + '/locandine.webp') // 1024, 'KB')
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/locandine.blend', compress=True)
