"""Pista Jazz, il boulevard: i tavolini del caffe' con l'ombrellone, le calopsite sedute, la colonna delle locandine, il carretto dei fiori,
la bancarella dei dischi e l'alberello nella cassetta con le lucine. Disegni originali. Usa gli attrezzi di orchestra_jazz.py.
blender --background --python boulevard_jazz.py -- cartella [subito]   (poi modelli.py porta le raccolte modello_* nel gioco)"""
import sys, os, random
W = sys.argv[sys.argv.index('--') + 1]; O_ = open(W + '/orchestra_jazz.py', encoding='utf-8').read(); exec(O_[:O_.index("nuova('batteria'")])
random.seed(7); verde = mat('ghisa_verde', (.030, .115, .085), .42, .2, .3); crema = mat('crema', (.90, .82, .64), .55); bordo = mat('bordeaux', (.42, .022, .045), .6); marmo = mat('marmo', (.86, .84, .80), .25, 0, .5); paglia_ = mat('vimini', (.62, .40, .17), .7)
foglia, foglia2 = mat('foglia', (.075, .20, .060), .85), mat('foglia2', (.13, .29, .080), .85); blu_ = mat('blu_carta', (.035, .065, .20), .6); oro_ = mat('oro_carta', (.86, .56, .13), .5); nero_ = mat('inchiostro', (.016, .016, .022), .55); rosso_ = mat('rosso_carta', (.66, .055, .050), .55); terra_ = mat('terracotta', (.55, .21, .10), .8)
FIORI = [mat('fiore%d' % i, c, .6) for i, c in enumerate(((.80, .06, .12), (.92, .52, .62), (.95, .72, .12), (.93, .90, .84), (.46, .16, .56)))]
def gira(o, M): o.data.transform(M); return o
def testo(t, h, p, m, inc=0):
    c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.size = h; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = .012; c.resolution_u = 2; k = bpy.data.objects.new('t', c); sc.collection.objects.link(k); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(k.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(k); me.materials.clear(); o = ogg(me, m, False); return gira(o, Matrix.Translation(p) @ Matrix.Rotation(pi / 2 + inc, 4, 'X'))
# ---------- il tavolino con l'ombrellone ----------
nuova('dehors', 1500); disco((0, 0, 1.02), .60, .06, marmo, 'z', 26); anello((0, 0, 1.02), .60, .028, oro, 'z', 26, 6); tubo([(0, 0, .06), (0, 0, 1.0)], .055, verde, 8); disco((0, 0, .05), .34, .10, verde, 'z', 18); tubo([(0, 0, 1.0), (0, 0, 3.72)], .042, crema, 8); palla((0, 0, 3.76), (.07,) * 3, oro, 8)
G_ = 12
for q, m in ((0, bordo), (1, crema)):
    v = []; f = []
    for i in range(q, G_, 2):
        a0, a1 = i / G_ * TAU, (i + 1) / G_ * TAU; am = (a0 + a1) / 2
        for giu in (0, .03):
            k = len(v); v += [(0, 0, 3.66 - giu)] + [(r * cos(a), r * sin(a), z - giu) for r, z in ((1.0, 3.36), (1.86, 2.98)) for a in (a0, a1)] + [(1.88 * cos(a), 1.88 * sin(a), z) for a, z in ((a0, 2.80), (am, 2.72), (a1, 2.80))]
            F = [(k, k + 1, k + 2), (k + 1, k + 3, k + 4, k + 2), (k + 3, k + 5, k + 6, k + 7, k + 4)]; f += F if not giu else [t[::-1] for t in F]
    ogg(mesh(v, f), m, False)
for x, y in ((.24, -.10), (-.22, .14)): disco((x, y, 1.065), .115, .018, marmo, 'z', 14); tubo([(x, y, 1.07), (x, y, 1.17)], [.045, .072], crema, 12); disco((x, y, 1.165), .060, .012, noce2, 'z', 10)
tubo(curva([(-.12, -.26, 1.10), (-.02, -.32, 1.12), (.10, -.27, 1.10)], 3), [.02, .05, .062, .062, .062, .05, .02], paglia_, 8); tubo([(.02, .22, 1.05), (.02, .22, 1.22)], [.05, .035], blu_, 10); palla((.02, .22, 1.33), (.085, .085, .075), FIORI[0], 8)
# ---------- la calopsita al caffe': seduta, col basco e la sciarpa; il gioco la fa ondeggiare ----------
nuova('cliente', 1300)
for a in (.7, 2.4, 3.9, 5.5): tubo([(.24 * cos(a), .24 * sin(a), .56), (.31 * cos(a), .31 * sin(a), .02)], .022, paglia_, 5)
disco((0, 0, .60), .33, .07, paglia_, 'z', 18); tubo(curva([(-.30, .10, .60), (-.32, .34, 1.10), (0, .44, 1.36), (.32, .34, 1.10), (.30, .10, .60)], 4), .030, paglia_, 6); [tubo([(x, .22, .62), (x * .9, .42, 1.30 - abs(x) * .5)], .016, paglia_, 5) for x in (-.14, 0, .14)]
palla((0, .02, 1.06), (.34, .31, .47), piuma, 18); palla((0, -.09, 1.03), (.27, .25, .40), chiaro, 16); palla((0, -.03, 1.66), (.27, .26, .28), chiaro, 18)
for s in (-1, 1): palla((s * .205, -.12, 1.60), (.072, .072, .080), guancia, 10); palla((s * .145, -.21, 1.73), (.042, .034, .050), nero, 10); palla((s * .132, -.240, 1.748), (.013, .010, .015), bianco, 6); tubo([(s * .14, -.20, .70), (s * .15, -.42, .66), (s * .15, -.46, .22)], .034, guancia, 6); palla((s * .15, -.52, .16), (.065, .12, .055), nero, 8)
tubo(curva([(0, -.24, 1.68), (0, -.32, 1.64), (0, -.335, 1.55), (0, -.31, 1.50)], 3), [.068, .072, .068, .060, .050, .038, .028, .018, .010, .005], becco, 9)
tubo(curva([(-.30, -.02, 1.24), (-.40, -.20, 1.02), (-.26, -.44, 1.10)], 4), [.11, .12, .12, .11, .10, .085, .07, .055, .04], piuma, 8); tubo(curva([(.30, -.02, 1.24), (.44, -.14, 1.06), (.36, -.40, 1.26)], 4), [.11, .12, .12, .11, .10, .085, .07, .055, .04], piuma, 8)
tubo([(.35, -.46, 1.22), (.35, -.46, 1.33)], [.045, .070], crema, 10); tubo(curva([(0, .24, .84), (0, .46, .52), (0, .60, .28)], 4), [.10, .10, .095, .085, .075, .06, .05, .035, .02], piuma, 7)
[tubo(curva([(0, .02 + i * .05, 1.90 - i * .02), (0, .06 + i * .09, 2.08 - i * .04), (0, .18 + i * .12, 2.24 - i * .09)], 3), [.030, .036, .036, .030, .022, .012, .004], giallo, 6) for i in range(3)]
palla((.05, .04, 1.875), (.275, .265, .085), bordo, 16); palla((.05, .04, 1.965), (.03,) * 3, bordo, 6); anello((0, -.02, 1.38), .235, .062, blu_, 'z', 18, 7); tubo(curva([(.10, -.25, 1.38), (.13, -.36, 1.22), (.12, -.37, 1.04)], 3), [.055, .058, .058, .056, .054, .050, .046], blu_, 7)
# ---------- la colonna delle locandine ----------
nuova('colonna', 2300); R_ = .92; tubo([(0, 0, z) for z in (0, .10, .16, .62, .70)], [1.10, 1.10, 1.02, 1.00, R_ + .03], verde, 32); tubo([(0, 0, .70), (0, 0, 3.75)], R_, crema, 32); anello((0, 0, .74), R_ + .02, .035, oro, 'z', 32, 6); anello((0, 0, 3.74), R_ + .02, .035, oro, 'z', 32, 6)
tubo([(0, 0, z) for z in (3.75, 3.84, 3.98, 4.04)], [R_ + .04, 1.28, 1.32, 1.18], verde, 32); tubo([(0, 0, z) for z in (4.04, 4.22, 4.52, 4.86, 5.10, 5.20)], [1.06, 1.06, .92, .56, .20, .10], verde, 32); [tubo([((r + .015) * cos(a), (r + .015) * sin(a), z) for r, z in ((1.06, 4.22), (.92, 4.52), (.56, 4.86), (.20, 5.10))], .026, oro, 5) for a in [i / 8 * TAU for i in range(8)]]
palla((0, 0, 5.28), (.10,) * 3, oro, 10); [tubo(curva([(0, i * .02, 5.34), (0, .06 + i * .07, 5.56 - i * .04), (0, .22 + i * .09, 5.72 - i * .10)], 3), [.035, .042, .042, .036, .026, .014, .005], oro, 6) for i in range(3)]; [palla((1.24 * cos(a), 1.24 * sin(a), 3.80), (.055,) * 3, lamp, 6) for a in [i / 16 * TAU for i in range(16)]]
def su(P, a, z, m, r): ogg(mesh([(r * sin(a + x / R_), -r * cos(a + x / R_), z + y) for x, y in P], [tuple(range(len(P)))]), m, False)
def carta(a, m, w=.62, z0=.92, z1=3.52): n = 7; v = [((R_ + .012) * sin(a + (-w + 2 * w * i / n) / R_), -(R_ + .012) * cos(a + (-w + 2 * w * i / n) / R_), z) for i in range(n + 1) for z in (z0, z1)]; ogg(mesh(v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)]), m, False)
tondo = lambda q, n=20: [(q * cos(k / n * TAU), q * sin(k / n * TAU)) for k in range(n)]; riga = lambda w, h: [(-w, -h), (w, -h), (w, h), (-w, h)]; penna = lambda L, s: [(0, 0), (s * .10 + .05, L * .45), (s * .42, L), (s * .16 - .04, L * .62), (-.05, L * .30)]
for a, m in ((0, blu_), (TAU / 3, rosso_), (2 * TAU / 3, crema)): carta(a, m)
su(tondo(.36), 0, 2.72, crema, R_ + .024); su(tondo(.36), .10 / R_, 2.80, blu_, R_ + .032); [su(penna(.62, s), 0, 1.72, oro_, R_ + .024 + .004 * i) for i, s in enumerate((-1, 0, 1))]; su(riga(.46, .055), 0, 1.42, crema, R_ + .024); su(riga(.34, .035), 0, 1.22, crema, R_ + .024)
a = TAU / 3; su(tondo(.50, 26), a, 2.45, nero_, R_ + .024); su(tondo(.19), a, 2.45, oro_, R_ + .032); su(tondo(.035, 8), a, 2.45, nero_, R_ + .040); su(riga(.48, .070), a, 1.52, crema, R_ + .024); su(riga(.36, .040), a, 1.28, crema, R_ + .024)
a = 2 * TAU / 3; [su([(x - .055 + p_[0], p_[1]) for p_ in ((0, -.55), (.095, -.55), (.095, .55), (0, .55))], a, 2.35, nero_, R_ + .024) for x in (-.42, -.21, 0, .21, .42)]; su(tondo(.21), a + .12 / R_, 2.70, rosso_, R_ + .034); su(riga(.46, .060), a, 1.50, rosso_, R_ + .024); su(riga(.30, .035), a, 1.28, nero_, R_ + .024)
# ---------- il carretto dei fiori ----------
nuova('fiori', 2600); box(-1.05, 1.05, -.48, .48, .72, 1.02, verde, .03); box(-1.10, 1.10, -.53, .53, 1.0, 1.07, oro, .02); [tubo([(x, y, 1.05), (x, y, 2.62)], .028, crema, 6) for x in (-1.0, 1.0) for y in (-.44, .44)]
for i in range(8): x0, x1 = -1.2 + i * .30, -.90 + i * .30; v = [(x, y, z) for x in (x0, x1) for y, z in ((-.80, 2.40), (-.78, 2.58), (0, 2.90), (.78, 2.58), (.80, 2.40))]; ogg(mesh(v + [(x, y, z - .03) for x, y, z in v], [(j, j + 1, j + 6, j + 5) for j in range(4)] + [(10 + j, 15 + j, 16 + j, 11 + j) for j in range(4)]), bordo if i % 2 else crema, False)
for s in (-1, 1): anello((s * .62, -.56, .46), .44, .036, noce2, 'y', 26, 6); palla((s * .62, -.60, .46), (.07, .05, .07), oro, 8); [tubo([(s * .62, -.56, .46), (s * .62 + .43 * cos(q), -.56, .46 + .43 * sin(q))], .017, noce2, 5) for q in [k / 8 * TAU for k in range(8)]]
tubo([(1.0, -.36, .85), (1.75, -.36, .98)], .032, noce2, 6); tubo([(1.0, .36, .85), (1.75, .36, .98)], .032, noce2, 6); tubo([(1.75, -.40, .98), (1.75, .40, .98)], .030, noce2, 6)
for i in range(8):
    x, y, m = -.80 + (i % 4) * .53, -.22 + (i // 4) * .44, FIORI[(i * 3 + i // 4) % 5]; z = 1.07 + (i // 4) * .16; tubo([(x, y, z), (x, y, z + .28)], [.13, .175], acciaio, 10); palla((x, y, z + .36), (.20, .19, .14), foglia, 9)
    [palla((x + .15 * cos(q) * k_, y + .14 * sin(q) * k_, z + .46 + .07 * (1 - k_)), (.078, .078, .066), m, 6) for q, k_ in [(j * 1.26, 1) for j in range(5)] + [(0, 0)]]
testo('FIORI', .30, (0, -.50, .87), crema)
# ---------- la bancarella dei dischi ----------
nuova('dischi', 1700); box(-1.15, 1.15, -.42, .42, .78, 1.14, verde, .03); [box(x - .05, x + .05, y - .05, y + .05, 0, .80, verde, .01) for x in (-1.0, 1.0) for y in (-.32, .32)]
k = box(-1.18, 1.18, -.03, .03, 0, .92, verde, .02); gira(k, Matrix.Translation((0, .42, 1.14)) @ Matrix.Rotation(-.35, 4, 'X')); testo('DISCHI', .34, (0, -.43, .96), oro)
C_ = [bordo, blu_, oro_, crema, rosso_, nero_, FIORI[4], terra_]
for r in range(3):
    for i in range(4): x = -.80 + r * .80; y = -.26 + i * .16; k = box(-.29, .29, -.014, .014, 0, .56, C_[(r * 3 + i * 5) % 8], .0); gira(k, Matrix.Translation((x, y, 1.10)) @ Matrix.Rotation(-.20, 4, 'X')); k = disco((0, -.020, .29), .17, .008, C_[(r * 3 + i * 5 + 3) % 8], 'y', 14); gira(k, Matrix.Translation((x, y, 1.10)) @ Matrix.Rotation(-.20, 4, 'X'))
for x, z in ((-.62, .50), (.02, .46), (.66, .52)): k = disco((x, -.05, z), .30, .016, nero_, 'y', 22); gira(k, Matrix.Translation((0, .42, 1.14)) @ Matrix.Rotation(-.35, 4, 'X')); k = disco((x, -.062, z), .11, .012, C_[int(x * 9) % 5], 'y', 12); gira(k, Matrix.Translation((0, .42, 1.14)) @ Matrix.Rotation(-.35, 4, 'X'))
# ---------- l'alberello con le lucine ----------
nuova('alberello', 1500); box(-.50, .50, -.50, .50, .10, .86, crema, .03); [box(x - .07, x + .07, y - .07, y + .07, 0, .96, verde, .02) for x in (-.48, .48) for y in (-.48, .48)]; [palla((x, y, 1.02), (.075,) * 3, oro, 7) for x in (-.48, .48) for y in (-.48, .48)]; [box(-.50, .50, y - .03, y + .03, z, z + .09, verde, .01) for y in (-.50, .50) for z in (.14, .74)]
tubo([(0, 0, .8), (.03, 0, 1.6), (0, .02, 2.5)], [.10, .080, .070], noce2, 8); palla((0, 0, .90), (.40, .40, .10), foglia, 10)
def chioma(c, r, m, n=16):
    o = palla(c, (r, r, r * .92), m, n)
    for v in o.data.vertices: d = v.co - V(c); q = 1 + .085 * sin(d.x * 9 + c[2]) * sin(d.y * 8.3) + .06 * sin(d.z * 11 + d.x * 5); v.co = V(c) + d * q
    return o
chioma((0, 0, 3.05), 1.02, foglia, 20); chioma((.42, -.40, 3.35), .58, foglia2, 13); chioma((-.48, -.22, 2.92), .55, foglia2, 13); chioma((.05, .10, 3.72), .56, foglia2, 13)
for i in range(18): t = i / 17; a = i * 2.4; z = 1 - 1.7 * t; r = math.sqrt(max(.05, 1 - z * z)) * 1.10; palla((r * cos(a), r * sin(a), 3.12 + z * 1.05), (.052,) * 3, lamp, 5)
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/boulevard.blend', compress=True); print('RISULTATO modelli', [c.name for c in bpy.data.collections if c.name.startswith('modello_')]); sys.stdout.flush()
if 'subito' in sys.argv: sys.exit()
DOVE = {'dehors': (-8.6, 0, 0), 'cliente': (-6.0, 0, .35), 'colonna': (-3.0, 0, .3), 'fiori': (.4, 0, -.25), 'dischi': (4.0, 0, .2), 'alberello': (7.4, 0, .3)}
for c_ in [c for c in bpy.data.collections if c.name.startswith('modello_')]:
    x, y, r = DOVE[c_.name.split('_')[-1]]
    for o in c_.objects: o.matrix_world = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(r, 4, 'Z') @ Matrix.Scale(1.35 if 'cliente' in c_.name else 1, 4) @ o.matrix_world
CO = bpy.context.scene.collection; ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); CO.objects.link(ca); sc.camera = ca; ca.data.type = 'ORTHO'; ca.data.ortho_scale = 19.6; ca.location = (-.6, -30, 7.4); ca.rotation_euler = (math.radians(80), 0, 0)
s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 3.4; s.data.angle = .2; s.rotation_euler = (.85, .35, .2); CO.objects.link(s); wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (.55, .58, .72, 1)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 9; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x, sc.render.resolution_y = 1500, 520; sc.render.filepath = W + '/boulevard.png'; bpy.ops.render.render(write_still=True); print('RISULTATO foto')
