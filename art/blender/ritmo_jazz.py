"""Pista Jazz, il ritmo sulla strada: il tamburo gigante su cui il kart rimbalza (con la salita dello stesso colore della strada), il braccio del giradischi
che passa sopra il disco grande come la carreggiata e il chiosco della musica in mezzo alla strada. Disegni originali.
Usa gli attrezzi di orchestra_jazz.py. blender --background --python ritmo_jazz.py -- cartella [subito]   (poi modelli.py porta le raccolte modello_* nel gioco)"""
import sys, os
W = sys.argv[sys.argv.index('--') + 1]; O_ = open(W + '/orchestra_jazz.py', encoding='utf-8').read(); exec(O_[:O_.index("nuova('batteria'")])
_an = anello
def anello(p, R, r, m, asse='z', n=40, k=8): # l'anello di serie sta sdraiato o di fronte: qui anche di taglio
    if asse != 'x': return _an(p, R, r, m, asse, n, k)
    o = _an((0, 0, 0), R, r, m, 'z', n, k); o.data.transform(Matrix.Rotation(pi / 2, 4, 'Y')); o.data.transform(Matrix.Translation(p)); return o
verde = mat('ghisa_verde', (.030, .115, .085), .42, .2, .3); crema = mat('crema', (.90, .82, .64), .5, 0, .3); rame = mat('rame_tetto', (.13, .36, .30), .5, .2, .2); tappeto = mat('tappeto', (.46, .020, .040), .9)
# ---------- il tamburo: raggio 1, si allarga nel gioco ----------
nuova('tamburo', 3000); disco((0, 0, .075), 1, .21, brilla, 'z', 56); [anello((0, 0, z), 1.012, .022, acciaio, 'z', 56, 8) for z in (.198, -.018)]
disco((0, 0, .192), .985, .012, pellet, 'z', 56); anello((0, 0, .199), .80, .012, oro, 'z', 56, 6); anello((0, 0, .199), .73, .006, laccato, 'z', 56, 6)
for i in range(12): a = (i + .5) / 12 * TAU; p = V((1.02 * cos(a), 1.02 * sin(a), .09)); tubo([p + V((0, 0, -.05)), p + V((0, 0, .05))], .026, oro, 8); tubo([p + V((.02 * cos(a), .02 * sin(a), -.11)), p + V((.02 * cos(a), .02 * sin(a), .13))], .009, acciaio, 6)
for x, y in ((-.24, .10), (.20, -.02)): k = palla((x, y, .202), (.125, .088, .010), laccato, 18); k.data.transform(Matrix.Translation((x, y, 0)) @ Matrix.Rotation(-.45, 4, 'Z') @ Matrix.Translation((-x, -y, 0)))
for x, y in ((-.13, .13), (.31, .01)): tubo([(x, y, .203), (x, y - .50, .203)], .013, laccato, 6)
mesh_o = ogg(mesh([(-.145, -.37, .206), (.325, -.49, .206), (.325, -.40, .206), (-.145, -.28, .206)], [(0, 1, 2, 3)]), laccato, False) # la nota si legge arrivando
strada = mat('strada', (.050, .048, .058), .92); riga = mat('riga', (.80, .78, .72), .7); v = []; n = 9 # la salita ha il colore della strada, con le sue righe
for i in range(n + 1): t = i / n; y = 1.52 - .60 * t; z = -.035 + .232 * (.5 - .5 * cos(pi * t)); v += [(-.60, y, z), (.60, y, z)]
ogg(mesh(v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)]), strada); [tubo([(s * .60, 1.52 - .60 * i / n, -.025 + .232 * (.5 - .5 * cos(pi * i / n))) for i in range(n + 1)], .020, acciaio, 7) for s in (-1, 1)]
for u in (-.36, 0, .36): ogg(mesh([(u + d, 1.52 - .60 * t, -.029 + .232 * (.5 - .5 * cos(pi * t))) for t in [.16 + .72 * j / 6 for j in range(7)] for d in (-.014, .014)], [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(6)]), riga)
# ---------- il braccio del giradischi: la base sta sul marciapiede, la testina scende sul solco (misure vere, in metri) ----------
nuova('braccio', 3200); disco((0, 0, .5), 1.9, 1.2, laccato, 'z', 40); anello((0, 0, 1.12), 1.72, .12, oro, 'z', 40, 8); disco((0, 0, 2.9), .62, 4.0, acciaio, 'z', 26); palla((0, 0, 5.2), (.95, .95, .95), acciaio, 24); anello((0, 0, 5.2), 1.04, .13, oro, 'y', 34, 8)
tubo(curva([(3.4, .15, 5.55), (0, 0, 5.2), (-4.0, -.45, 5.15), (-8.6, .55, 4.75), (-11.6, .10, 3.55), (-12.6, 0, 2.55)], 9), .30, acciaio, 12); disco((3.3, .15, 5.53), 1.05, 1.7, laccato, 'x', 30); [anello((x, .15, 5.53), 1.06, .07, oro, 'x', 30, 6) for x in (2.6, 4.0)]
box(-13.5, -12.0, -.62, .62, 1.55, 2.55, mat('testina', (.72, .03, .05), .22, 0, .9), .18); tubo([(-12.75, 0, 1.6), (-12.95, 0, .16)], [.20, .05], oro, 9); palla((-12.75, -.66, 2.1), (.30, .05, .30), crema, 14); tubo([(-13.4, 0, 2.4), (-14.5, .1, 3.0)], [.09, .13], oro, 8)
# ---------- il chiosco della musica: ghisa verde, cupola di rame, lampadine ----------
nuova('chiosco', 6200); disco((0, 0, -.35), 3.05, 2.1, crema, 'z', 40); disco((0, 0, .74), 3.16, .14, verde, 'z', 40); disco((0, 0, .83), 2.86, .05, tappeto, 'z', 40)
for i in range(16): a = (i + .5) / 16 * TAU; k = box(-.33, .33, -.03, .03, -.02, .52, verde, .02); k.data.transform(Matrix.Rotation(a, 4, 'Z') @ Matrix.Translation((0, 3.06, 0)))
for i in range(8):
    a = i / 8 * TAU + pi / 8; c = V((2.78 * cos(a), 2.78 * sin(a), 0)); tubo([c + V((0, 0, z)) for z in (.8, 1.05, 1.1, 4.7, 4.85, 5.1)], [.15, .13, .075, .070, .13, .17], verde, 9); palla(c + V((0, 0, 5.02)), (.11,) * 3, oro, 8)
    b = (i + 1) / 8 * TAU + pi / 8; q = V((2.78 * cos(b), 2.78 * sin(b), 0)); P = [c.lerp(q, t) + V((0, 0, 4.55 - .55 * abs(2 * t - 1) ** 2.2 + .30)) for t in [j / 8 for j in range(9)]]; tubo(P, .045, verde, 6)
    if i not in (1, 2, 5, 6): [tubo([c + V((0, 0, z)), q + V((0, 0, z))], .040, verde, 6) for z in (1.15, 1.72)]; [tubo([c.lerp(q, t) + V((0, 0, .85)), c.lerp(q, t) + V((0, 0, 1.72))], .020, verde, 5) for t in (.17, .33, .5, .67, .83)] # aperto davanti e dietro
    [palla(c.lerp(q, t) + V((0, 0, 5.02)), (.085,) * 3, lamp, 7) for t in (.2, .4, .6, .8)]
R_ = [(3.30, 5.10), (3.34, 5.28), (2.95, 5.62), (2.30, 6.20), (1.55, 6.72), (.85, 7.06), (.50, 7.22), (.44, 7.62), (.30, 7.90), (.06, 8.25)]; m_ = 48; v = [(r * (1 + (.025 * cos(8 * a) if r > 1 else 0)) * cos(a), r * (1 + (.025 * cos(8 * a) if r > 1 else 0)) * sin(a), z) for r, z in R_ for a in [j / m_ * TAU for j in range(m_)]]
ogg(mesh(v, [(i * m_ + j, i * m_ + (j + 1) % m_, (i + 1) * m_ + (j + 1) % m_, (i + 1) * m_ + j) for i in range(len(R_) - 1) for j in range(m_)]), rame); disco((0, 0, 5.12), 3.24, .06, crema, 'z', 40); anello((0, 0, 5.20), 3.33, .06, oro, 'z', 48, 6)
for i in range(8): a = i / 8 * TAU + pi / 8; tubo([(r * 1.01 * cos(a), r * 1.01 * sin(a), z + .03) for r, z in R_[1:7]], .045, oro, 6)
palla((0, 0, 8.36), (.15,) * 3, oro, 10)
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/ritmo.blend', compress=True); print('RISULTATO modelli', [c.name for c in bpy.data.collections if c.name.startswith('modello_')]); sys.stdout.flush()
if 'subito' in sys.argv: sys.exit()
DOVE = {'tamburo': Matrix.Translation((-13, 0, 0)) @ Matrix.Rotation(pi + .3, 4, 'Z') @ Matrix.Scale(4.6, 4), 'braccio': Matrix.Translation((8, 0, 0)), 'chiosco': Matrix.Translation((14.5, 0, 0)) @ Matrix.Rotation(.3, 4, 'Z')}
for c_ in [c for c in bpy.data.collections if c.name.startswith('modello_')]:
    M = DOVE[c_.name.split('_')[-1]]
    for o in c_.objects: o.matrix_world = M @ o.matrix_world
CO = bpy.context.scene.collection; sc = bpy.context.scene; ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); CO.objects.link(ca); sc.camera = ca; ca.data.type = 'ORTHO'; ca.data.ortho_scale = 38; ca.location = (0, -40, 19); ca.rotation_euler = (math.radians(68), 0, 0)
s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 3.4; s.data.angle = .2; s.rotation_euler = (.85, .35, .2); CO.objects.link(s); wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (.55, .58, .72, 1)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 9; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x, sc.render.resolution_y = 1400, 520; sc.render.filepath = W + '/ritmo.png'; bpy.ops.render.render(write_still=True); print('RISULTATO foto')
