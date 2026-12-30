"""Pista Jazz, gli incontri in mezzo alla strada: il trio "Le Ciuffette", tre cantanti anni Quaranta attorno a un microfono d'epoca, e il loro palco tondo
con la conchiglia di lampadine. Persone, abiti e nomi inventati per questo gioco. Usa gli attrezzi di ballo_jazz.py.
blender --background --python cantanti_jazz.py -- cartella [subito]      (poi modelli.py porta le raccolte modello_* nel gioco)"""
import sys, os
W = sys.argv[sys.argv.index('--') + 1]; B_ = open(W + '/ballo_jazz.py', encoding='utf-8').read(); exec(B_[:B_.index("lei('tap_lei'); lui('tap_lui')")])
guanti, perla = mat('guanti', (.94, .92, .88), .5, 0, .2), mat('perla', (.96, .92, .86), .18, 0, .8); gola, lingua, denti = mat('gola', (.13, .010, .018), .7), mat('lingua', (.74, .20, .20), .5), mat('denti', (.96, .95, .92), .3); ciglia = mat('ciglia', (.018, .010, .010), .5); strass = mat('strass', (1, .90, .62), .12, .4, 1)
PELLI = [mat('pelle_1', (.90, .585, .43), .5), mat('pelle_2', (.93, .64, .50), .5), mat('pelle_3', (.40, .195, .105), .48)]
def volto(m, ombra, rossetto, sopr, gota): # il viso di chi canta: occhi chiusi e sorridenti, ciglia lunghe, sopracciglia morbide, una bocca piccola che si apre
    k0 = len(CO.objects); palla((0, 0, 1.590), (.124, .134, .154), m, 32); palla((0, -.022, 1.512), (.082, .098, .074), m, 26); palla((0, -.040, 1.466), (.040, .058, .026), m, 18); palla((0, -.1400, 1.560), (.0105, .0170, .0125), m, 12)
    for s in (-1, 1):
        palla((s * .050, -.1130, 1.596), (.0265, .0215, .0200), ombra, 18); tubo(curva([(s * .024, -.1355, 1.594), (s * .049, -.1400, 1.5795), (s * .078, -.1215, 1.5925)], 5), [.0014, .0022, .0029, .0033, .0035, .0035, .0034, .0031, .0027, .0022, .0016], ciglia, 6)
        for x, y, z, d in ((.056, -.1385, 1.581, .006), (.066, -.1330, 1.585, .010), (.075, -.1250, 1.590, .014)): tubo([(s * x, y, z), (s * (x + d * .6), y - .007, z - .006), (s * (x + d), y - .012, z - .006)], [.0021, .0016, .0008], ciglia, 5)
        tubo(curva([(s * .024, -.1335, 1.652), (s * .052, -.1330, 1.663), (s * .086, -.1090, 1.647)], 4), [.0030, .0036, .0039, .0038, .0034, .0029, .0023, .0017, .0010], sopr, 6); palla((s * .074, -.0975, 1.548), (.026, .0165, .0185), gota, 14)
        palla((s * .1255, .010, 1.580), (.012, .023, .030), m, 10); palla((s * .134, -.002, 1.543), (.0110,) * 3, perla, 10)
    TE = list(CO.objects)[k0:]; k1 = len(CO.objects); zb = 1.5135; palla((0, -.1235, zb), (.0205, .0120, .0195), gola, 16); palla((0, -.1300, zb - .0110), (.0125, .0060, .0065), lingua, 10); palla((0, -.1318, zb + .0125), (.0125, .0040, .0042), denti, 10)
    n = 24; tubo([(.0225 * cos(t), -.1322 + .0060 * cos(t) ** 2, zb + .0195 * sin(t) + .0035 * cos(t) ** 2 - (.0028 * math.exp(-(cos(t) / .26) ** 2) if sin(t) > 0 else 0)) for t in [i / n * TAU for i in range(n)]], [.0036 + .0022 * abs(sin(i / n * TAU)) for i in range(n)], rossetto, 7, True); perno('bocca', (0, -.1322, zb), list(CO.objects)[k1:]); return TE
def abito(m): # sirena: stretto fino alle ginocchia, poi si apre a corolla
    tubo([(0, .006, 1.35), (0, -.002, 1.47)], [.051, .047], m, 14); anelli([(1.235, .140, .106, -.014), (1.30, .149, .104, -.012), (1.345, .158, .086, -.003), (1.372, .146, .074, 0), (1.396, .104, .060, 0), (1.418, .062, .052, 0)], m, 30)
    anelli([(1.312, .1500, .110, -.013), (1.290, .1560, .124, -.022), (1.250, .1555, .130, -.027), (1.20, .1460, .118, -.018), (1.12, .1260, .098, -.004), (1.03, .1090, .087, 0), (.95, .1290, .109, .004), (.86, .1600, .137, .008), (.74, .1610, .140, .006), (.60, .1440, .130, .004)], veste_, 30)
    tubo([(.1515 * cos(a), -.014 + .1115 * sin(a), 1.312 + .010 * abs(cos(a))) for a in [i / 32 * TAU for i in range(32)]], .0055, strass, 6, True); tubo([(.110 * cos(a), .0885 * sin(a), 1.028) for a in [i / 26 * TAU for i in range(26)]], .0115, strass, 6, True); palla((0, -.094, 1.030), (.022, .012, .026), strass, 8)
    [palla((.092 * sin(a), -.012 - .072 * cos(a), 1.378 - .020 * cos(a)), (.0115,) * 3, perla, 8) for a in [(i - 6) / 6 * 1.75 for i in range(13)]]
    g = anelli([(.68, .1360, .1220, .005, 0), (.61, .1485, .1345, .004, 0), (.47, .1270, .1200, .004, 0), (.34, .1360, .1320, .006, .15), (.23, .1850, .1820, .010, .5), (.13, .2550, .2500, .014, .85), (.04, .3300, .3250, .016, 1), (.012, .3420, .3370, .016, 1)], veste_, 48, .10, 9, False); q = g.modifiers.new('s', 'SOLIDIFY'); q.thickness = .012; k = tubo([(.340 * (1 + .10 * cos(a * 9)) * cos(a), .016 + .335 * (1 + .10 * cos(a * 9)) * sin(a), .026 + .0085 * sin(a * 9)) for a in [i / 72 * TAU for i in range(72)]], .010, strass, 5, True); perno('gonna', (0, 0, .62), [g, k])
    for s, n in ((-1, 'd'), (1, 's')):
        a = arto([(s * .152, 0, 1.346), (s * .194, .004, 1.235), (s * .222, .006, 1.105)], raggi(.0375, .0265, 9, .003), m, 16); b = palla((s * .152, 0, 1.345), (.0405, .0415, .0400), m, 18); c = arto([(s * .2045, .004, 1.196), (s * .2145, .005, 1.150), (s * .222, .006, 1.105)], raggi(.0385, .0335, 9), guanti, 16); d = tubo([(s * .2045 + .040 * cos(t), .004 + .040 * sin(t), 1.196 + s * .010 * cos(t)) for t in [i / 14 * TAU for i in range(14)]], .006, guanti, 6, True); perno('braccio_' + n, (s * .150, 0, 1.346), [a, b, c, d])
        k = len(CO.objects); palla((s * .222, .006, 1.106), (.0338,) * 3, guanti, 14); arto([(s * .222, .006, 1.108), (s * .238, -.012, .990), (s * .248, -.030, .875)], raggi(.0335, .021, 9, .005), guanti, 14); mano(s, (s * .250, -.032, .872), guanti); perno('avambraccio_' + n, (s * .222, .006, 1.106), list(CO.objects)[k:])
lucido = lambda p, n, c: c * (.85 + 1.1 * max(0, sin(p.x * 48 + p.z * 34 + 6 * nz(p, 5))) ** 3 * max(0, n.z + .40))
def rulli(c): # nera: un gran rullo alto sulla fronte, i lati raccolti e i boccoli sulle spalle
    L = [palla((0, .024, 1.626), (.143, .144, .146), c, 26), palla((0, .078, 1.535), (.140, .100, .135), c, 22)]
    L.append(tubo(curva([(-.112, -.052, 1.700), (-.070, -.088, 1.752), (0, -.100, 1.772), (.070, -.088, 1.752), (.112, -.052, 1.700)], 4), [.018, .026, .032, .037, .040, .042, .043, .044, .044, .044, .043, .042, .040, .037, .032, .026, .018], c, 12)); L.append(tubo(curva([(-.090, -.018, 1.752), (0, -.034, 1.794), (.090, -.018, 1.752)], 5), [.022, .030, .035, .038, .040, .040, .040, .038, .035, .030, .022], c, 12))
    for s in (-1, 1): L.append(tubo(curva([(s * .116, -.040, 1.690), (s * .140, .010, 1.610), (s * .128, .050, 1.510)], 4), [.024, .031, .036, .038, .038, .037, .036, .035, .032], c, 10))
    for x in (-.125, -.065, 0, .065, .125): L += [tubo([(x + .032 * cos(t) * (1 if x > 0 else -1), .100 - abs(x) * .42 + .028 * sin(t), 1.455 - .012 * i) for i, t in enumerate([j / 5 * TAU for j in range(10)])], .028, c, 9)]
    return L
def onda(c): # bionda: la riga di lato e una sola grande onda che scende sulla spalla
    L = [palla((0, .024, 1.622), (.147, .147, .150), c, 26), palla((0, .080, 1.530), (.146, .104, .150), c, 22)]
    for i, (x0, x1, y1) in enumerate(((-.070, .116, -.070), (-.062, .108, -.084), (-.056, .092, -.092))): L.append(tubo(curva([(x0, -.060 + i * .012, 1.745 - i * .012), (x1 * .4, -.112 - i * .004, 1.758 - i * .012), (x1, y1, 1.706 - i * .010)], 5), [.020, .028, .034, .037, .038, .038, .036, .032, .026, .020, .012], c, 10))
    for s in (-1, 1):
        for j in range(4): a = j * .040; L.append(tubo(curva([(s * .122, -.060 + a, 1.700), (s * .158, -.050 + a, 1.605), (s * .132, -.040 + a * 1.1, 1.510), (s * .168, -.052 + a * 1.1, 1.420), (s * .138, -.050 + a, 1.340), (s * .150, -.062 + a, 1.290)], 4), [.026, .032, .037, .040, .041, .041, .041, .041, .041, .040, .040, .039, .038, .036, .034, .031, .027, .023, .018, .012, .006], c, 9))
    return L
def ricci(c): # rossa: un caschetto di riccioli
    L = [palla((0, .024, 1.622), (.143, .143, .146), c, 24), palla((0, .070, 1.550), (.140, .096, .115), c, 20)]; r = random.Random(3)
    for x, y, z in sfera_f(64):
        if z < -.62 or y < -.52 and z < .42 or y < -.20 and z < -.05: continue
        q = .036 + .010 * r.random(); L.append(palla((x * .148, .020 + y * .146, 1.615 + z * .150), (q, q, q * .92), c, 9))
    return L + [palla((x, y, z), (.034, .030, .028), c, 12) for x, y, z in ((-.070, -.088, 1.716), (-.022, -.104, 1.732), (.030, -.102, 1.732), (.076, -.084, 1.712))]
def fiore(p, m, c): [palla((p[0] + .026 * cos(a) * .5, p[1] + .026 * sin(a), p[2] + .026 * cos(a) * .86), (.016, .022, .022), m, 8) for a in [i / 6 * TAU for i in range(6)]]; palla((p[0] + .006, p[1], p[2] + .004), (.012,) * 3, c, 8)
def cantante(id, pelle, testa_, ombra, rossetto, sopr, gota, adorno):
    nuova(id, 5200); abito(pelle); TE = volto(pelle, ombra, rossetto, sopr, gota); k = len(CO.objects); fondi(testa_[0](testa_[1]), .0125, lucido, 3, pitt('chioma_' + id, .36, .4)); adorno(); perno('testa', (0, .010, 1.430), TE + list(CO.objects)[k:])
gialla = mat('fiore_g', (.99, .78, .20), .5); panna = mat('fiore_p', (.97, .93, .86), .5)
cantante('canto_mora', PELLI[0], (rulli, mat('mora', (.030, .016, .014), .4)), mat('ombra_1', (.80, .47, .42), .45), mat('ross_1', (.72, .03, .06), .28, 0, .7), mat('sopr_1', (.035, .018, .014), .5), mat('gota_1', (.93, .50, .38), .55), lambda: ciuffo(-.004, -.005, 1.790))
cantante('canto_bionda', PELLI[1], (onda, mat('bionda', (.86, .56, .20), .4)), mat('ombra_2', (.78, .54, .50), .45), mat('ross_2', (.86, .10, .16), .28, 0, .7), mat('sopr_2', (.42, .23, .08), .5), mat('gota_2', (.96, .555, .44), .55), lambda: (ciuffo(-.100, .010, 1.735), fiore((-.128, -.055, 1.690), panna, gialla)))
cantante('canto_riccia', PELLI[2], (ricci, mat('riccia', (.30, .055, .020), .5)), mat('ombra_3', (.44, .205, .10), .42), mat('ross_3', (.58, .02, .10), .28, 0, .7), mat('sopr_3', (.050, .018, .010), .5), mat('gota_3', (.47, .19, .105), .5), lambda: ciuffo(.050, .010, 1.775))
# ---------- il palco: misure vere, in metri del gioco ----------
nuova('canto_palco', 9000); velluto, oro_, crema_, corallo = mat('velluto', (.42, .015, .035), .85), mat('oro_', (.90, .55, .14), .26, .6), mat('crema_', (.95, .86, .66), .5), mat('corallo', (.90, .30, .20), .55); lampada = mat('canto_lamp', (1, .80, .46), .3, em=4.2); legno2, cromo = mat('canto_legno', (.46, .22, .085), .32, 0, .6), mat('cromo', (.80, .82, .86), .14, .9)
RP = 3.3; disco((0, 0, .27), RP, .54, velluto, 'z', 56); disco((0, 0, .555), RP - .06, .03, legno2, 'z', 56); [tubo([(q * cos(a), q * sin(a), z) for a in [i / 56 * TAU for i in range(56)]], r, oro_, 8, True) for q, z, r in ((RP, .55, .060), (RP + .02, .05, .050))]
[tubo([(RP * 1.01 * cos(a), RP * 1.01 * sin(a), .50), (RP * 1.01 * cos(a), RP * 1.01 * sin(a), .10)], .030, oro_, 6) for a in [(i + .5) / 24 * TAU for i in range(24)]]; [palla((RP * 1.025 * cos(a), RP * 1.025 * sin(a), .31), (.105,) * 3, lampada, 10) for a in [i / 24 * TAU for i in range(24)]]
# la conchiglia: nove spicchi che si aprono a ventaglio dietro di loro e si piegano in avanti
NS, a0, a1 = 9, math.radians(4), math.radians(176); NA, NR = NS * 8, 11; v = []; col = []
def punto(a, r): t = (a - a0) / (a1 - a0) * NS; f = abs(sin(pi * t)); R_ = 3.45 * (1 + .085 * f ** .7); g = (.30 * r + .04) * (1 - f ** .8); return V((r * R_ * cos(a), 1.75 - 1.15 * r ** 2.2 + g, .56 + r * R_ * sin(a) * 1.16)), f
for i in range(NA + 1):
    for j in range(NR + 1): p, f = punto(a0 + (a1 - a0) * i / NA, .05 + .95 * j / NR); v.append(p); k = (1 - f ** .55) * .9; col.append([a * (1 - k) + b * k for a, b in zip((.98, .88, .68), (.86, .22, .15))])
F = [(i * (NR + 1) + j, (i + 1) * (NR + 1) + j, (i + 1) * (NR + 1) + j + 1, i * (NR + 1) + j + 1) for i in range(NA) for j in range(NR)]; me = mesh(v, F); at = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', [x for c in col for x in (*c, 1)]); o = ogg(me, pitt('conchiglia', .45, .3)); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .10; q.offset = 1
tubo([punto(a0 + (a1 - a0) * i / NA, 1.0)[0] for i in range(NA + 1)], .070, oro_, 8); [palla(punto(a0 + (a1 - a0) * (i + .5) / (NS * 3), 1.02)[0] + V((0, -.09, 0)), (.115,) * 3, lampada, 10) for i in range(NS * 3)]
# l'insegna ad arco: LE CIUFFETTE
Rn, zc = 4.55, .62; ar = [math.radians(142 - i * 104 / 26) for i in range(27)]; yv = .52
b_ = ogg(mesh([(q * cos(a), yv, zc + q * 1.12 * sin(a)) for a in ar for q in (Rn - .52, Rn + .52)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(26)]), velluto); q = b_.modifiers.new('s', 'SOLIDIFY'); q.thickness = .14; q.offset = 0
[tubo([((Rn + d) * cos(a), yv, zc + (Rn + d) * 1.12 * sin(a)) for a in ar], .060, oro_, 8) for d in (-.54, .54)]; [tubo([((Rn - .54) * cos(a), yv, zc + (Rn - .54) * 1.12 * sin(a)), ((Rn + .54) * cos(a), yv, zc + (Rn + .54) * 1.12 * sin(a))], .060, oro_, 8) for a in (ar[0], ar[-1])]
SCR = 'LE CIUFFETTE'; LAR = [.62 if c == 'L' else .62 if c in 'EFT' else .30 if c == 'I' else .40 if c == ' ' else .74 for c in SCR]; tot = sum(LAR); x = 0
for c, l in zip(SCR, LAR):
    if c != ' ':
        a = math.radians(90) + (tot / 2 - x - l / 2) / (Rn * 1.05); cu = bpy.data.curves.new('t', 'FONT'); cu.body = c; cu.size = .98; cu.extrude = .05; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.resolution_u = 3; cu.offset = .018; t_ = bpy.data.objects.new('t', cu); sc.collection.objects.link(t_); bpy.context.view_layer.update(); m_ = bpy.data.meshes.new_from_object(t_.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t_)
        m_.materials.clear(); m_.transform(Matrix.Translation((Rn * cos(a), yv - .12, zc + Rn * 1.12 * sin(a))) @ Matrix.Rotation(-(a - pi / 2), 4, 'Y') @ Matrix.Rotation(pi / 2, 4, 'X')); o = ogg(m_, lampada, False)
    x += l
# il microfono cromato, a pastiglia, sul suo stelo
ym = -1.25; disco((0, ym, .60), .40, .07, cromo, 'z', 28); tubo([(0, ym, .60), (0, ym, .74), (0, ym, .80), (0, ym, 2.72)], [.16, .08, .040, .036], cromo, 12); palla((0, ym, 2.78), (.085,) * 3, cromo, 14); palla((0, ym, 3.06), (.185, .160, .275), mat('griglia', (.10, .10, .115), .4, .6), 22)
[tubo([(.192 * k * cos(t), ym + .168 * k * sin(t), 3.06 + z) for t in [i / 24 * TAU for i in range(24)]], .017, cromo, 6, True) for z in (-.20, -.13, -.06, .01, .08, .15, .21) for k in [math.sqrt(max(.01, 1 - (z / .285) ** 2))]]; [tubo([(.040 * s, ym - .172 * math.sqrt(max(.01, 1 - (z / .29) ** 2)), 3.06 + z) for z in [-.26 + .052 * i for i in range(11)]], .018, cromo, 6) for s in (-1, 1)]; palla((0, ym, 3.345), (.050, .050, .035), oro_, 10)
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/cantanti.blend', compress=True); print('RISULTATO modelli', len(TUTTE)); sys.stdout.flush()
if 'subito' in sys.argv: sys.exit()
# ---------- provino: il trio sul palco, e i tre visi da vicino ----------
C = {id: bpy.data.collections['modello_jazz_canto_' + id] for id in ('mora', 'bionda', 'riccia', 'palco')}; COL = dict(mora=(.62, .02, .05), bionda=(.02, .32, .20), riccia=(.24, .07, .46)); POS = dict(bionda=(-1.62, .30, 14), mora=(0, -.25, 0), riccia=(1.62, .30, -14)); bpy.context.view_layer.update(); extra = []
for id, (x, y, g) in POS.items():
    vm = veste_.copy(); vm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*COL[id], 1); M = Matrix.Translation((x, y, .57)) @ Matrix.Scale(2, 4) @ Matrix.Rotation(math.radians(g), 4, 'Z'); X_ = Matrix.Translation(((dict(bionda=-1, mora=0, riccia=1)[id]) * 1.05, -60, 0)) @ Matrix.Scale(2, 4)
    for o in list(C[id].objects):
        if o.type != 'MESH': continue
        for i, s in enumerate(o.data.materials):
            if s == veste_: o.data.materials[i] = vm
        q = o.copy(); sc.collection.objects.link(q); q.matrix_world = X_ @ o.matrix_world; o.matrix_world = M @ o.matrix_world
ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(ca); sc.camera = ca; s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 2.4; s.data.angle = .3; s.rotation_euler = (.75, .30, .2); sc.collection.objects.link(s); wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (.36, .36, .52, 1)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 20; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x, sc.render.resolution_y = 1000, 640
for n, p, r, lente in (('palco', (0, -19, 4.6), (math.radians(86), 0, 0), 62), ('visi', (0, -65.6, 3.12), (math.radians(90), 0, 0), 62)): ca.location = p; ca.rotation_euler = r; ca.data.lens = lente; sc.render.filepath = W + '/coro_' + n + '.png'; bpy.ops.render.render(write_still=True)
print('RISULTATO foto')
