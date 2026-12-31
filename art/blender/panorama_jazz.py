# Lo sfondo del percorso Jazz: i tetti di Parigi tutt'intorno, con la torre di ferro col ciuffo, la collina con la basilica bianca, le cupole,
# i due campanili e il mulino. E' una fotografia vera a 360 gradi di una citta' costruita con i palazzi di palazzi_jazz.py (versione lieve).
# Ogni casa ha il suo colore, come lungo la strada (palazzi.js): la foto di giorno e' quella col segno dell'intonaco nella trasparenza (art/foglio_jazz.py).
# blender --background --python panorama_jazz.py -- CARTELLA(giorno.webp notte.webp) jazz_palazzi.js giorno|notte [larghezza] [campioni]
# blender --background --python panorama_jazz.py -- CARTELLA USCITA.js js   (mette insieme le due foto: lontano si vede sempre piu' cielo, come nella foschia)
import bpy, sys, os, math, json, base64, random
import numpy as np
A = sys.argv[sys.argv.index('--') + 1:]; W, JS, COSA = A[:3]; PX = int(A[3]) if len(A) > 3 and COSA != 'js' else 4096; SPP = int(A[4]) if len(A) > 4 and COSA != 'js' else 24
if COSA == 'js':
    import OpenImageIO as oiio
    def leggi(n): # colore, trasparenza, distanza
        f = W + '/pan_' + n + '.exr'; p = oiio.ImageBuf(f, 0, 0).get_pixels(oiio.FLOAT); return p[..., :3], p[..., 3], oiio.ImageBuf(f, 1, 0).get_pixels(oiio.FLOAT)[..., 0]
    srgb = lambda x: np.where(x < .0031308, x * 12.92, 1.055 * np.clip(x, 0, None) ** (1 / 2.4) - .055); C, a, z = leggi('giorno'); L, la, _ = leggi('notte'); z = np.where(a > .02, np.minimum(z, 2500), 2500); neb = 1 - np.exp(-np.maximum(0, z - 200) / 1500); C = C / np.maximum(a, 1e-3)[..., None]; g = C.mean(-1, keepdims=True); C = C * (1 - .35 * neb[..., None]) + g * .35 * neb[..., None]; al = np.clip(a * (1 - .40 * neb), 0, 1); L = L * (1 - .5 * neb[..., None]) * a[..., None]
    def salva(n, rgb, alfa, k=1, qu=86):
        h, w = rgb.shape[:2]; m = np.ones((h, w, 4), 'f4'); m[..., :3] = np.clip(srgb(rgb), 0, 1); m[..., 3] = 1 if alfa is None else alfa; m = m[:h // k * k, :w // k * k].reshape(h // k, k, w // k, k, 4).mean((1, 3)); i = bpy.data.images.new(n, w // k, h // k, alpha=alfa is not None); i.alpha_mode = 'CHANNEL_PACKED' if alfa is not None else 'NONE'; i.pixels = m[::-1].ravel().tolist(); i.file_format = 'WEBP'; i.filepath_raw = W + '/' + n + '.webp'; i.save(quality=qu); return 'data:image/webp;base64,' + base64.b64encode(open(W + '/' + n + '.webp', 'rb').read()).decode()
    D = {'giorno': salva('tetti_giorno', C, al), 'notte': salva('tetti_notte', L, None, 2)}; open(JS, 'w', encoding='utf-8', newline='\n').write('// generato in Blender (art/blender/panorama_jazz.py): non modificare a mano\nexport default ' + json.dumps(D) + ';\n'); print('RISULTATO', C.shape, {k: len(v) // 1024 for k, v in D.items()}); sys.exit()
NOTTE = COSA == 'notte'; R = random.Random(8); sin, cos, pi, TAU = math.sin, math.cos, math.pi, math.tau
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; col = sc.collection; link = lambda o: (col.objects.link(o), o)[1]
def emette(m, colore, forza): b = next(q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); b.inputs['Emission Color'].default_value = (*colore, 1); b.inputs['Emission Strength'].default_value = forza; return b
def mat(n, c, ruv=.8, met=0., luce=None):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = next(q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (*((x * .02 for x in c) if NOTTE else c), 1); b.inputs['Roughness'].default_value = ruv; b.inputs['Metallic'].default_value = 0 if NOTTE else met
    if luce and NOTTE: emette(m, *luce)
    return m
# la pelle dei palazzi: la foto di giorno, oppure solo le finestre accese
fm = bpy.data.materials.new('facciate'); fm.use_nodes = True; t = fm.node_tree; b = next(q for q in t.nodes if q.type == 'BSDF_PRINCIPLED'); im = t.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.abspath(W + ('/notte.webp' if NOTTE else '/giorno.webp'))); b.inputs['Roughness'].default_value = .85
if NOTTE: b.inputs['Base Color'].default_value = (.01, .01, .012, 1); t.links.new(im.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.5
else: # il colore di ogni casa, solo dove c'e' l'intonaco
    im.image.alpha_mode = 'CHANNEL_PACKED'; L_ = t.links.new; oi = t.nodes.new('ShaderNodeObjectInfo'); k_ = t.nodes.new('ShaderNodeMapRange'); k_.inputs['From Min'].default_value = .5; k_.inputs['From Max'].default_value = 1; L_(im.outputs['Alpha'], k_.inputs['Value'])
    mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.clamp_result = False; L_(k_.outputs[0], mx.inputs[0]); L_(im.outputs[0], mx.inputs[6]); L_(oi.outputs['Color'], mx.inputs[7]); L_(mx.outputs[2], b.inputs['Base Color'])
lin_ = lambda c: [(x / 255 / 12.92 if x <= 10 else ((x / 255 + .055) / 1.055) ** 2.4) / .56 for x in c]
COLORI = [lin_(c) for c in ((246, 241, 230), (246, 228, 192), (240, 172, 180), (152, 192, 216), (242, 206, 92), (112, 186, 162), (232, 166, 122), (84, 118, 184), (166, 56, 58), (246, 241, 230), (240, 172, 180), (152, 192, 216))]; RC = random.Random(21)
q = open(JS, encoding='utf-8').read(); D = json.loads(q[q.index('{'):q.rindex('}') + 1]); CASE = {}
for k, c in D['case'].items():
    if k == 'colonna': continue
    nv, ni, s = c['l']; u8 = np.frombuffer(base64.b64decode(s), np.uint8); P = u8[:nv * 6].view('<i2').reshape(-1, 3) / D['passo']; U = u8[nv * 6:nv * 10].view('<u2').reshape(-1, 2) / 65535; I = u8[nv * 10:nv * 10 + ni * 2].view('<u2').reshape(-1, 3)
    me = bpy.data.meshes.new(k); me.from_pydata([(float(x), float(-z), float(y)) for x, y, z in P], [], I.tolist()); l = me.uv_layers.new(); l.data.foreach_set('uv', U[I.ravel()].astype('f4').ravel()); me.materials.append(fm); CASE[k] = (me, c['w']) # la facciata guarda +x
def casa(k, x, y, z, ang, s): o = link(bpy.data.objects.new(k, CASE[k][0])); o.color = (*RC.choice(COLORI), 1); o.location = (x, y, z); o.rotation_euler = (0, 0, ang); o.scale = (s, s, s * R.uniform(.92, 1.2)); return o
# il terreno sale verso la collina: azimut 0 = +y, in senso orario
AZ = lambda d: (sin(math.radians(d)), cos(math.radians(d))); COLLE = (118, 760, 92, 250) # gradi, distanza, altezza, raggio
cx, cy = [q * COLLE[1] for q in AZ(COLLE[0])]; alt = lambda x, y: COLLE[2] * math.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * (COLLE[3] * .52) ** 2))
N = list(CASE); LIB = [(*[q * d for q in AZ(a)], r) for a, d, r in ((8, 900, 95), (118, 760, 62), (214, 640, 60), (262, 560, 55), (322, 760, 62), (168, 700, 30))] # il posto dei monumenti
r = 250
while r < 1500: # anelli di case, sempre piu' radi e grandi lontano; le strade fra un isolato e l'altro restano vuote
    a = R.uniform(0, 5)
    while a < 360:
        k = R.choice(N); w = CASE[k][1] * 1.12; dx, dy = AZ(a); x, y = dx * r, dy * r
        if all(math.hypot(x - u, y - v) > g for u, v, g in LIB): casa(k, x, y, alt(x, y) - 1, math.atan2(-dy, -dx) + R.uniform(-.35, .35) + R.choice((0, 0, 0, pi / 2, -pi / 2)), 1.12 * R.uniform(.92, 1.3))
        a += math.degrees(w / r) * R.choice((1.0, 1.0, 1.05, 1.6))
    r += R.uniform(24, 40) * (1 + (r - 250) / 900)
# ---------- monumenti ----------
pietra, bianco, rame, ardesia, ferro, oro = mat('pietra', (.66, .62, .54), luce=((1, .62, .28), .16)), mat('bianco', (.86, .83, .76), luce=((1, .82, .58), .5)), mat('rame', (.13, .40, .31), luce=((.45, .9, .7), .06)), mat('ardesia', (.07, .12, .28)), mat('ferro', (.13, .09, .065), .7, .15, ((1, .58, .20), .95)), mat('oro', (.85, .58, .18), .35, .6, ((1, .74, .3), 1.7))
def giro(cx, cy, cz, prof, m, n=32): # sagoma (raggio, altezza) che gira
    P = [(cx + r * cos(TAU * i / n), cy + r * sin(TAU * i / n), cz + z) for r, z in prof for i in range(n)]; F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)]; me = bpy.data.meshes.new('g'); me.from_pydata(P, [], F); me.materials.append(m); [setattr(p, 'use_smooth', True) for p in me.polygons]; return link(bpy.data.objects.new('g', me))
def cassa(x, y, z, a, b, h, ang, m): P = [(x + u * cos(ang) - v * sin(ang), y + u * sin(ang) + v * cos(ang), z + w) for w in (0, h) for u, v in ((-a / 2, -b / 2), (a / 2, -b / 2), (a / 2, b / 2), (-a / 2, b / 2))]; me = bpy.data.meshes.new('c'); me.from_pydata(P, [], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)]); me.materials.append(m); return link(bpy.data.objects.new('c', me))
def aste(S, raggio, m): # tanti tondini fra due punti in un solo oggetto
    c = bpy.data.curves.new('a', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = raggio; c.bevel_resolution = 0; c.resolution_u = 1
    for p in S: s = c.splines.new('POLY'); s.points.add(len(p) - 1); [setattr(s.points[i], 'co', (*v, 1)) for i, v in enumerate(p)]
    c.materials.append(m); return link(bpy.data.objects.new('a', c))
def ciuffo(x, y, z, k, ang, m): # la cresta della calopsita
    for a, l in ((-.62, .74), (-.28, .94), (.04, 1.05), (.36, .92), (.70, .70)):
        C = [(k * l * (sin(a) * t + .16 * a * t * t), k * l * (cos(a) * t + .12 * t * t)) for t in [i / 8 for i in range(9)]]; P = []; w = [k * .11 * (.5 + 2.2 * t * (1 - t)) * (1 - t * .9) for t in [i / 8 for i in range(9)]]
        for (u, v), g in zip(C, w): P += [(x + (u - g) * cos(ang), y + (u - g) * sin(ang), z + v), (x + (u + g) * cos(ang), y + (u + g) * sin(ang), z + v)]
        me = bpy.data.meshes.new('p'); me.from_pydata(P, [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(8)]); me.materials.append(m); o = link(bpy.data.objects.new('p', me)); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = k * .08
def torre(az, d, H): # la torre di ferro: quattro gambe che si uniscono, tralicci a croce, tre piani, e in cima un ciuffo d'oro
    x, y = [q * d for q in AZ(az)]; ang = math.atan2(-y, -x) + pi / 4 + .25; f = lambda t: H * (.19 * (1 - t) ** 2.7 + .012); g = lambda t: max(.0, f(t) * (.42 if t < .19 else .5 if t < .36 else 1)); S, s2 = [], []; n = 34; Q = lambda u, v, z: (x + u * cos(ang) - v * sin(ang), y + u * sin(ang) + v * cos(ang), z)
    T = [(i / n) ** 1.0 for i in range(n + 1)]
    for i in range(n):
        a, c = T[i], T[i + 1]; ra, rc, wa, wc = f(a), f(c), g(a), g(c)
        for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            pa = [Q(sx * ra, sy * ra, a * H), Q(sx * (ra - wa), sy * ra, a * H), Q(sx * (ra - wa), sy * (ra - wa), a * H), Q(sx * ra, sy * (ra - wa), a * H)]; pc = [Q(sx * rc, sy * rc, c * H), Q(sx * (rc - wc), sy * rc, c * H), Q(sx * (rc - wc), sy * (rc - wc), c * H), Q(sx * rc, sy * (rc - wc), c * H)]
            for j in range(4): k = (j + 1) % 4; S.append([pa[j], pc[j]]); s2 += [[pa[j], pc[k]], [pa[k], pc[j]], [pa[j], pa[k]]]
    aste(S, H * .0042, ferro); aste(s2, H * .0021, ferro)
    for t, e, h in ((.185, 1.16, .022), (.355, 1.3, .02), (.88, 2.2, .018)): cassa(x, y, t * H, 2 * f(t) * e, 2 * f(t) * e, H * h, ang, ferro)
    for v in range(4): a = ang + v * pi / 2; r0 = f(.0) * .98; aste([[(x + cos(a) * r0 * .97 + -sin(a) * r0 * .60 * cos(q), y + sin(a) * r0 * .97 + cos(a) * r0 * .60 * cos(q), H * .165 * sin(q)) for q in [pi * i / 18 for i in range(19)]]], H * .005, ferro)
    giro(x, y, H * .9, [(H * .022, 0), (H * .024, H * .02), (H * .014, H * .04), (H * .005, H * .055)], ferro, 12); ciuffo(x, y, H * .95, H * .13, math.atan2(-y, -x) + pi / 2, oro)
def cupolone(az, d, s, m, tamburo=pietra, base=0): # una cupola su un tamburo di colonne
    x, y = [q * d for q in AZ(az)]; a = math.atan2(-y, -x); cassa(x, y, base - 4, 74 * s, 46 * s, 30 * s, a + pi / 2, tamburo); cassa(x + cos(a) * 26 * s, y + sin(a) * 26 * s, base, 30 * s, 12 * s, 34 * s, a + pi / 2, tamburo); giro(x, y, base + 26 * s, [(17 * s, 0), (17 * s, 20 * s), (18.4 * s, 20.5 * s), (18.4 * s, 22 * s), (16 * s, 23 * s)], tamburo); aste([[(x + 18 * s * cos(TAU * i / 28), y + 18 * s * sin(TAU * i / 28), base + 27 * s), (x + 18 * s * cos(TAU * i / 28), y + 18 * s * sin(TAU * i / 28), base + 46 * s)] for i in range(28)], .75 * s, tamburo)
    giro(x, y, base + 48 * s, [(16 * s * cos(t * pi / 2) ** .8 if t < 1 else 2 * s, 21 * s * sin(t * pi / 2)) for t in [i / 12 for i in range(13)]], m); giro(x, y, base + 68 * s, [(3 * s, 0), (3 * s, 7 * s), (3.6 * s, 7.4 * s), (.3 * s, 12 * s)], tamburo, 14); ciuffo(x, y, base + 79 * s, 11 * s, a + pi / 2, oro)
torre(8, 900, 232); cupolone(214, 640, 1.15, mat('dorata', (.60, .46, .20), .4, .5, ((1, .72, .32), .7))); cupolone(322, 760, 1.0, rame)
x, y = [q * COLLE[1] for q in AZ(COLLE[0])]; z = COLLE[2] - 3; a = math.atan2(-y, -x) # la basilica bianca sulla collina: cupole allungate
cassa(x, y, z, 54, 40, 26, a + pi / 2, bianco); cassa(x + cos(a) * 24, y + sin(a) * 24, z, 30, 10, 20, a + pi / 2, bianco); uovo = lambda r, h: [(r, 0), (r, h * .34), (r * 1.08, h * .36), (r * 1.02, h * .52), (r * .86, h * .72), (r * .58, h * .9), (r * .22, h * 1.0), (r * .2, h * 1.12), (.1, h * 1.24)]; giro(x, y, z + 24, uovo(12, 46), bianco); [giro(x + u * cos(a) - v * sin(a), y + u * sin(a) + v * cos(a), z + 22, uovo(5.5, 26), bianco, 20) for u, v in ((14, 19), (14, -19), (-13, 19), (-13, -19))]; cassa(x - cos(a) * 30, y - sin(a) * 30, z, 11, 11, 70, a, bianco); giro(x - cos(a) * 30, y - sin(a) * 30, z + 70, uovo(5, 18), bianco, 16)
x, y = [q * 560 for q in AZ(262)]; a = math.atan2(-y, -x); [cassa(x - v * sin(a) * 17, y + v * cos(a) * 17, 0, 15, 15, 66, a, pietra) for v in (-1, 1)]; cassa(x, y, 0, 16, 24, 42, a, pietra); cassa(x - cos(a) * 38, y - sin(a) * 38, 0, 66, 18, 36, a, pietra); giro(x - cos(a) * 34, y - sin(a) * 34, 34, [(3.2, 0), (2.6, 14), (.1, 48)], ardesia, 8); [cassa(x - v * sin(a) * 17 + cos(a) * 7.6, y + v * cos(a) * 17 + sin(a) * 7.6, 44, .6, 3.0, 15, a, ardesia) for v in (-1.13, -.87, .87, 1.13)]; giro(x + cos(a) * 8.2, y + sin(a) * 8.2, 29, [(5.2, 0), (5.2, .1)], ardesia, 20) # la cattedrale con i due campanili
x, y = [q * 700 for q in AZ(168)]; a = math.atan2(-y, -x); giro(x, y, 10, [(7, 0), (5.4, 24), (5.8, 24.5), (4, 30), (.1, 33)], pietra, 16); C = (x + cos(a) * 7.5, y + sin(a) * 7.5, 35); aste([[C, (C[0] - sin(a) * 19 * cos(w), C[1] + cos(a) * 19 * cos(w), C[2] + 19 * sin(w))] for w in (.5, .5 + pi / 2, .5 + pi, .5 + pi * 1.5)], .7, ferro) # il mulino
for i in range(150): # alberi fra le case e sul colle
    a = R.uniform(0, 360) if i < 70 else R.gauss(COLLE[0], 12); d = R.uniform(260, 700) if i < 70 else R.uniform(560, 760); x, y = [q * d for q in AZ(a)]; s = R.uniform(5, 9); giro(x, y, alt(x, y) + 6, [(.1, 0), (s * .8, s * .4), (s, s), (s * .75, s * 1.7), (.1, s * 2.1)], bpy.data.materials.get('verde') or mat('verde', (.10, .17, .07)), 9)
# ---------- foschia, luce, macchina fotografica a 360 gradi ----------
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.80, .88, 1, 1); bg.inputs[1].default_value = 0 if NOTTE else .95
if not NOTTE: s = bpy.data.lights.new('s', 'SUN'); s.energy = 2.4; s.color = (1, .92, .78); s.angle = .05; o = link(bpy.data.objects.new('s', s)); o.rotation_euler = (math.radians(58), 0, math.radians(40))
c = bpy.data.cameras.new('c'); c.type = 'PANO'; c.panorama_type = 'EQUIRECTANGULAR'; c.latitude_min = math.radians(-1.0); c.latitude_max = math.radians(18.0); c.longitude_min = -pi; c.longitude_max = pi; c.clip_end = 4000; o = link(bpy.data.objects.new('c', c)); o.location = (0, 0, 13); o.rotation_euler = (pi / 2, 0, 0); sc.camera = o
r = sc.render; r.engine = 'CYCLES'; r.film_transparent = True; r.resolution_x, r.resolution_y, r.resolution_percentage = PX, round(PX * 19 / 360), 100; sc.cycles.samples = SPP; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .04; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 2; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = 0 if NOTTE else -.55
bpy.context.view_layer.use_pass_z = True # la foschia si aggiunge dopo, con la distanza
f = r.image_settings; f.media_type = 'MULTI_LAYER_IMAGE'; f.file_format = 'OPEN_EXR_MULTILAYER'; f.color_depth = '16'; r.filepath = os.path.join(os.path.abspath(W), 'pan_' + COSA + '.exr'); print('RISULTATO oggetti', len(sc.objects)); bpy.ops.render.render(write_still=True); print('RISULTATO', COSA, r.resolution_x, r.resolution_y, os.path.getsize(r.filepath) // 1024, 'KB')
