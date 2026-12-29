"""Pista Origini, la valle degli uomini: la grande montagna rocciosa, le rupi ai lati della strada, le guglie e l'insegna di legno vecchio.
Usa gli attrezzi di origini.py. blender --background --python valle.py -- cartella [subito]"""
import sys, os, bmesh, random
W = sys.argv[sys.argv.index('--') + 1]; T0_ = open(W + '/origini.py', encoding='utf-8').read(); exec(T0_[:T0_.index("# ================= I MICROBI")]); pi = math.pi
def sst(a, b, x): t = max(0, min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def cassa(x, y, z, a, b, c, g=0, h=0, k=0, s=.84, d=0): # uno scatolone inclinato: centro, mezze misure, gradi; s = quanto si stringe in cima, d = di quanto la cima si sposta
    v = [(sx * a * (s if sz > 0 else 1) + (d if sz > 0 else 0), sy * b * (s if sz > 0 else 1), sz * c) for sz in (-1, 1) for sy in (-1, 1) for sx in (-1, 1)]; M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(g), 4, 'Y') @ Matrix.Rotation(math.radians(k), 4, 'X') @ Matrix.Rotation(math.radians(h), 4, 'Z')
    return [M @ V(p) for p in v], [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]
TERRE = ((.42, .345, .275), (.30, .268, .240), (.54, .46, .365), (.355, .28, .215)); DOLOMIA = ((.60, .49, .41), (.47, .385, .335), (.70, .59, .49), (.54, .42, .345))
def rupe(L, vox, strato, forza, m, neve=1e9, prato=.74, liscia=1, T=TERRE, gradino=.17, spacchi=1): # scatoloni fusi, poi consumati: strati orizzontali, spaccature verticali, erba sui ripiani
    vv, ff = [], []
    for v, f in L: k = len(vv); vv += [tuple(p) for p in v]; ff += [tuple(i + k for i in q) for q in f]
    o = ogg(mesh(vv, ff), m); q = o.modifiers.new('r', 'REMESH'); q.mode = 'VOXEL'; q.voxel_size = vox; s = o.modifiers.new('s', 'SMOOTH'); s.factor = .5; s.iterations = liscia
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); H = {}
    for v in me.vertices:
        p = v.co.copy(); n = v.normal; l = V((n.x, n.y, 0)); a = l.length; h = p.z / strato + 1.1 * nz(p, .30 / strato) + .5 * nz((p.x, p.y, 0), .9 / strato); t = h - math.floor(h); H[v.index] = h
        g = sst(0, .10, t) - sst(.35, 1, t) * .9; q_ = (p.x, p.y, p.z * .22); d = forza * (.9 * nz(p, .20 / strato) + spacchi * (.85 * (.42 - 1.7 * abs(nz(q_, .42 / strato))) + .45 * (.35 - 1.5 * abs(nz(q_, 1.05 / strato)))) + .16 * nz(p, 1.6 / strato))
        if a > .05: p += l / a * (d + strato * gradino * (g - .4)) * min(1, a * 1.4)
        p.z += (forza * .5 * nz(p, .4 / strato)) * (1 - a * .6); v.co = p
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.smooth_vert(b, verts=b.verts, factor=.4, use_axis_x=True, use_axis_y=True, use_axis_z=True); b.to_mesh(me); b.free(); me.update(); o = ogg(me, m); C = []
    for v in me.vertices:
        p, n = v.co, v.normal; h = H[v.index]; i = int(math.floor(h)); t = h - i; c = V(T[(i * 7 + 3) % 4]).lerp(V(T[(i * 5 + 1) % 4]), sst(.55, 1, t)) * (1 + .30 * nz(p, 1.1 / strato) + .20 * nz(p, 3.1 / strato)) * (.72 + .28 * sst(.0, .3, t)) * (.70 + .30 * sst(-2, strato * 1.6, p.z))
        w = sst(prato - .16, prato + .10, n.z + .16 * nz(p, .8 / strato)); c = c.lerp(V((.245, .275, .085)) * (1 + .5 * nz(p, 1.6 / strato)), w * .92)
        if p.z > neve * .72: c = c.lerp(V((.88, .90, .95)), sst(.30, .62, n.z + .5 * (p.z / neve - 1) + .25 * nz(p, .9 / strato)))
        C.append(c)
    at = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', [x for c in C for x in (*[max(.008, min(1, y)) for y in c], 1)]); [p_.__setattr__('use_smooth', True) for p_ in me.polygons]; return o
def alberelli(o, n, h0, h1, zmin, zmax, seme, dav=True): # piccoli abeti selvatici sui ripiani: danno la misura della montagna
    D_ = random.Random(seme); P = [p for p in o.data.polygons if p.normal.z > .70 and zmin < p.center.z < zmax and (not dav or p.center.y < 20)]; v, f, C = [], [], []
    for _ in range(n):
        q = D_.choice(P).center; h = h0 + (h1 - h0) * D_.random(); r = h * .24; k0 = len(v); v.append(V((q.x, q.y, q.z + h))); C.append((.13, .20, .06))
        for z, rr in ((.45, .62), (.50, .34), (.0, 1.0)): v += [V((q.x + r * rr * cos(i * TAU / 6 + z * 3), q.y + r * rr * sin(i * TAU / 6 + z * 3), q.z + h * z + .02)) for i in range(6)]; C += [(.055, .10, .030) if rr < .9 else (.075, .125, .035)] * 6
        f += [(k0, k0 + 1 + i, k0 + 1 + (i + 1) % 6) for i in range(6)] + [(k0 + 7 + i, k0 + 13 + i, k0 + 13 + (i + 1) % 6, k0 + 7 + (i + 1) % 6) for i in range(6)]
    t = ogg(mesh(v, f), pitt('abeti', .5)); t.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', [x for c in C for x in (*c, 1)]); t['peso'] = 12; return t
SOLO = next((a[5:] for a in sys.argv if a.startswith('solo:')), ''); R_ = random.Random(4); pietra = pitt('pietra_v', .95)
# ---------- la montagna: tre cime di roccia chiara su un largo zoccolo verde, larga 190 e alta 104; il lato -Y guarda la strada, fra la cima grande e quella di destra scende la cascata ----------
if SOLO in ('', 'monte'):
    nuova('monte', 8200)
    L = [cassa(0, 26, 2, 92, 44, 13, 0, 4, 0, .60), cassa(4, 28, 17, 66, 31, 11, 0, -6, 0, .66), # lo zoccolo
         cassa(-4, 28, 46, 24, 19, 35, -1, 12, 0, .74), cassa(-5, 28, 88, 17.5, 13, 18, 0, 12, 0, .16, -6), cassa(13, 25, 58, 11, 11, 28, 0, -14, 0, .26, -5), cassa(-25, 25, 47, 10, 10, 27, 0, 20, 0, .26, 5), # la cima grande
         cassa(47, 30, 42, 17, 15, 29, 1, -12, 0, .74), cassa(48, 30, 79, 12.5, 10, 15, 0, -12, 0, .15, 5), cassa(63, 27, 35, 9, 9, 23, 0, 6, 0, .25, -5), # la cima di destra
         cassa(-47, 28, 36, 13, 12, 25, -1, 10, 0, .70), cassa(-47, 28, 70, 9, 8, 14, 0, 10, 0, .14, -3), cassa(-67, 26, 26, 8, 8, 21, 0, -12, 0, .18, 3), # la piccola, con la sua punta
         cassa(-26, 2, 13, 13, 10, 16, -4, -10, 0, .45), cassa(8, -1, 12, 11, 9, 15, 5, 16, 0, .45), cassa(48, 3, 11, 13, 10, 15, 6, -14, 0, .45), cassa(-60, 6, 8, 12, 9, 11, -7, 12, 0, .45), cassa(74, 12, 7, 11, 9, 11, 8, 10, 0, .45), cassa(27, 24, 32, 9, 9, 21, 0, 8, 0, .6)] # la sella da cui scende l'acqua
    m_ = rupe(L, 1.35, 8.0, 2.8, pietra, 112, .72, 1, DOLOMIA, .045, 1.75); alberelli(m_, 80, 3.4, 6.6, 6, 34, 5)
# ---------- la rupe: una parete lunga 78, alta 34, a gradoni ----------
if SOLO in ('', 'rupe'):
    nuova('rupe', 3000)
    L = [cassa(-28, 4, 11, 13, 9, 17, -5, 6), cassa(-8, 6, 15, 14, 10, 20, 3, -7), cassa(12, 5, 13, 12, 10, 19, -4, 8), cassa(31, 5, 8, 13, 9, 14, 6, -6), cassa(-18, -4, 4, 10, 6, 9, 0, 14), cassa(4, -5, 3, 12, 6, 8, 0, -10), cassa(24, -3, 2, 10, 6, 7, 4, 16), cassa(-40, 3, 3, 8, 7, 8, -10, 0), cassa(43, 3, 1, 8, 7, 7, 12, 10), cassa(-3, 10, 27, 9, 7, 9, 4, 20)]
    r_ = rupe(L, .85, 6.0, 1.9, pietra); alberelli(r_, 16, 3.0, 5.4, 5, 40, 9)
# ---------- la guglia: un dente di roccia alto 27 ----------
if SOLO in ('', 'guglia'):
    nuova('guglia', 1100)
    rupe([cassa(0, 0, 8, 5.4, 4.8, 12, 3, 10), cassa(1.0, .4, 17, 3.9, 3.5, 10, -5, 35), cassa(-3.8, 1.2, 3, 4.2, 3.9, 6, -10, 20), cassa(4.4, -.8, 1.5, 3.6, 3.6, 4.6, 12, 5)], .52, 4.2, 1.15, pietra)
# ---------- l'insegna di legno vecchio: assi larghe 15 e alte in tutto 7.2 (da z 3 a 10.2), pali storti, corde ----------
if SOLO in ('', 'insegna'):
    nuova('insegna', 1700); D_ = random.Random(33); chiaro, legni, corda = pitt('asse_chiara', .9), pitt('legno_vivo', .85), pitt('pelle_abito', .88)
    def tinta_(o, c, f=9, k=.12): a = o.data.color_attributes.get('Col') or o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); g = c if callable(c) else (lambda p: c); a.data.foreach_set('color', [x for q in o.data.vertices for x in (*[max(.008, min(1, y * (1 + k * nz(q.co, f)))) for y in g(q.co)], 1)]); return o
    def dritto(o): b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); return o
    for i in range(5):
        z0, z1 = 3.0 + i * 1.44, 3.0 + i * 1.44 + 1.39; e = [.42 * (D_.random() - .5) for _ in range(4)]; n = 14; N = n + 1; v = []
        for y in (-.15, .15):
            for h in (0, 1): v += [(X, y + .04 * nz((X, i, h), .6), (z0, z1)[h] + .06 * nz((X * .6, i * 3, h * 5), 1)) for x in range(N) for X in [-7.5 + e[h * 2] + (15 - e[h * 2] + e[h * 2 + 1]) * x / n]]
        f = [(x, x + 1, N + x + 1, N + x) for x in range(n)] + [(2 * N + x + 1, 2 * N + x, 3 * N + x, 3 * N + x + 1) for x in range(n)] + [(N + x, N + x + 1, 3 * N + x + 1, 3 * N + x) for x in range(n)] + [(x + 1, x, 2 * N + x, 2 * N + x + 1) for x in range(n)] + [(0, N, 3 * N, 2 * N), (N - 1, 3 * N - 1, 4 * N - 1, 2 * N - 1)]
        o = dritto(ogg(mesh(v, f), chiaro)); tinta_(o, lambda p, s=.84 + .24 * D_.random(): V((.70, .53, .33)) * s * (1 + .12 * sin(p.z * 30 + 6 * nz((p.x * .3, p.z, i), 1.2))), 1.2, .12)['peso'] = 40
    for x, d in ((-5.0, .20), (5.2, -.24)):
        tinta_(tubo(curva([(x - d, .42, -7), (x, .38, 1.5), (x + d, .40, 6.0), (x + d * .4, .38, 11.4)], 4), [.36, .36, .35, .34, .33, .33, .32, .31, .30, .29, .28, .26, .22], legni, 9), (.24, .13, .06), 1.6, .4)['peso'] = 30
        for z in (3.7, 6.6, 9.5): tinta_(tubo([(x + d * .6 + .46 * cos(a), .12 + .54 * sin(a), z + .12 * sin(a * 2)) for a in [j / 10 * TAU for j in range(10)]], .075, corda, 5, True), (.36, .26, .15))['peso'] = 30
# ---------- le piante leggere per il telefono: stessa forma, pochi triangoli, niente foglie strappate ----------
if SOLO in ('', 'piante'):
    q_ = T0_.index('def fronda('); exec(T0_[q_:T0_.index('nuova(\'felce\'', q_)])
    nuova('araucaria_l', 9000); tubo([(0, 0, -.5), (.1, 0, 5), (-.1, .1, 10), (0, 0, 15.6)], [.66, .52, .36, .10], mat('tronco_a', (.24, .15, .10), .85), 6)
    def ramo(a, l, z, m): # due anelli di quattro punti e la punta: dodici triangoli
        d, w = V((cos(a), sin(a), 0)), V((-sin(a), cos(a), 0)); v = [V((0, 0, z)) + d * x + w * r * cos(k * pi / 2) + V((0, 0, h + r * sin(k * pi / 2))) for x, h, r in ((.12, 0, .15), (l * .62, -.18, .30)) for k in range(4)] + [V((0, 0, z + .66)) + d * l * 1.04]
        ogg(mesh(v, [(k, (k + 1) % 4, 4 + (k + 1) % 4, 4 + k) for k in range(4)] + [(4 + k, 4 + (k + 1) % 4, 8) for k in range(4)]), m)
    for j in range(8):
        for i in range(8 - j // 3): ramo(i / (8 - j // 3) * TAU + j * .4, (4.2 - .42 * j) * (1 + .1 * sin(i * 3 + j)), 7.6 + j * 1.05, VF[(i + j) % 3])
    nuova('felce_l', 9000)
    for i in range(9):
        a = i / 9 * TAU + .2 * sin(i); d = V((cos(a), sin(a), .95 + .15 * sin(i * 3))); L_ = 2.3 + .4 * sin(i * 2.2); n = 8; h = V((d.x, d.y, 0)).normalized(); lato = V((-h.y, h.x, 0)); v, f = [], []
        P = [V((0, 0, .1)) + h * L_ * t * (1 - .15 * t) + V((0, 0, d.z * L_ * t - .55 * L_ * t * t)) for t in [k / n for k in range(n + 1)]]
        for k in range(1, n):
            t = k / n; w = .50 * math.sin(math.pi * min(1, t * .85 + .16)) ** .8; e = (P[k + 1] - P[k - 1]).normalized()
            for s_ in (-1, 1): b_ = len(v); v += [P[k] - e * L_ / n * .50, P[k] + lato * s_ * w + e * w * .45 - V((0, 0, w * .22)), P[k] + e * L_ / n * .50]; f += [(b_, b_ + 1, b_ + 2), (b_, b_ + 2, b_ + 1)]
        b_ = len(v); v += [P[0] - lato * .05, P[0] + lato * .05, P[4] + lato * .03, P[4] - lato * .03]; f += [(b_, b_ + 1, b_ + 2), (b_, b_ + 2, b_ + 3), (b_, b_ + 2, b_ + 1), (b_, b_ + 3, b_ + 2)]
        ogg(mesh(v, f), VF[i % 3], False)
bpy.ops.wm.save_as_mainfile(filepath=W + '/valle' + SOLO + '.blend'); print('RISULTATO modelli', len(TUTTE), [(c.name, sum(len(o.data.polygons) for o in c.objects if o.type == 'MESH')) for c in TUTTE]); sys.stdout.flush()
if 'subito' in sys.argv: sys.exit()
CO = sc.collection; ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); CO.objects.link(ca); sc.camera = ca; ca.data.lens = 42; ca.data.clip_end = 2000
for id, x, y, k in (('rupe', -112, 6, 1), ('guglia', 104, -6, 1), ('insegna', 78, -46, 1.6)):
    for o in bpy.data.collections['modello_ori_' + id].objects: o.matrix_world = Matrix.Translation((x, y, 0)) @ Matrix.Scale(k, 4) @ o.matrix_world
s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 3.4; s.data.angle = .05; s.data.color = (1, .80, .58); s.rotation_euler = (.95, .25, -.5); CO.objects.link(s); wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (.50, .50, .68, 1)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 8; sc.cycles.use_denoising = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 8; sc.view_settings.view_transform = 'Standard'
sc.render.resolution_x, sc.render.resolution_y = 1400, 760; ca.location = (-6, -262, 30); ca.rotation_euler = (math.radians(92.5), 0, 0); sc.render.filepath = W + '/provino_valle.png'; bpy.ops.render.render(write_still=True); print('RISULTATO provino'); sys.stdout.flush()
