"""Pista Origini, dentro la cellula: l'enzima che legge il DNA (RNA polimerasi), il ribosoma e il reticolo endoplasmatico con i suoi ribosomi.
Il DNA, il filo di RNA e le vescicole sono disegnati dal gioco (game/cellula.js), perche' si aprono e si muovono con la corsa.
Usa gli attrezzi di origini.py. blender --background --python cellula.py -- cartella [subito]"""
import sys, os, random
W = sys.argv[sys.argv.index('--') + 1]; T0_ = open(W + '/origini.py', encoding='utf-8').read(); exec(T0_[:T0_.index("# ================= I MICROBI")]); pi = math.pi
R = random.Random(11)
def pelle(k=.32, s=1.6, su=.22): # chiazze morbide, piu' chiaro in alto
    return lambda p, n, c: c * (.86 + k * nz(p, s) + .10 * nz(p, s * 4)) * (1 + su * n.z)
# ---------- l'enzima che legge il DNA: un corpo morbido a pinza, con la faccia ----------
nuova('polimerasi', 3600); pa, pb, pc = mat('pol_a', (.34, .10, .70), .4), mat('pol_b', (.80, .30, .84), .4), mat('pol_c', (.98, .56, .72), .4)
fondi([palla(p, s, m, 24) for p, s, m in [((-1.28, .1, .15), (1.02, 1.55, 1.20), pa), ((1.28, .1, .15), (1.02, 1.55, 1.20), pa), ((0, .25, 1.30), (1.62, 1.42, .86), pb), ((0, -.55, 1.38), (1.10, .90, .78), pb), ((-1.42, -.50, -1.02), (.70, .92, .72), pb), ((1.42, -.50, -1.02), (.70, .92, .72), pb),
    ((-1.05, .95, 1.05), (.72, .70, .62), pc), ((1.15, .80, 1.22), (.62, .64, .56), pc), ((-1.95, .35, .10), (.52, .66, .60), pc), ((1.98, .10, -.05), (.50, .60, .58), pc), ((0, 1.25, .55), (.95, .62, .80), pa), ((-.88, -.95, -1.42), (.40, .46, .34), pc), ((.88, -.95, -1.42), (.40, .46, .34), pc)]], .085, pelle(), 7)
for s in (-1, 1): occhio((s * .46, -1.30, 1.62), .36, mat('iride_pol', (.05, .32, .62), .2), (s * .06, -1, .02), True)
tubo(curva([(-.34, -1.44, 1.10), (-.14, -1.50, 1.00), (.14, -1.50, 1.00), (.34, -1.44, 1.10)], 5), .045, mat('bocca_pol', (.10, .02, .12), .5), 7); [palla((s * .82, -1.24, 1.22), (.20, .10, .13), mat('guance', (1, .40, .55), .6), 12) for s in (-1, 1)]
# ---------- il ribosoma: due pezzi che si chiudono sul filo ----------
nuova('ribosoma', 820); rg, rp = mat('rib_g', (.03, .42, .50), .42), mat('rib_p', (.98, .58, .10), .42)
fondi([palla(p, s, rg, 18) for p, s in [((0, 0, .62), (.98, .86, .60)), ((.56, .10, 1.02), (.44, .42, .36)), ((-.52, -.08, 1.06), (.42, .42, .34)), ((0, .22, 1.18), (.38, .38, .30)), ((.10, -.52, .80), (.40, .34, .34))]], .075, pelle(.4, 2.2), 4)
fondi([palla(p, s, rp, 16) for p, s in [((0, 0, -.26), (.90, .66, .32)), ((.66, .02, -.16), (.32, .36, .30)), ((-.62, .06, -.20), (.30, .32, .28))]], .07, pelle(.4, 2.2), 4)
# ---------- il reticolo endoplasmatico: pieghe morbide una sull'altra, coperte di ribosomi ----------
nuova('reticolo', 5200); ra, rb = mat('ret_a', (.93, .36, .30), .5), mat('ret_b', (.99, .60, .36), .5); L = []; SCH = .25
for i in range(4):
    f = i * 1.15; n = 34; P = [((t - .5) * (8.2 - .9 * abs(i - 1.3)), 1.25 * sin(t * TAU * 1.05 + f) + .55 * sin(t * TAU * 2.1 + f * 2), (i * 1.02 + .30 * sin(t * 8 + f)) / SCH) for t in [j / n for j in range(n + 1)]]
    o = tubo(P, [1.02 * min(1, .30 + 6 * min(j, n - j) / n) * (1 + .16 * sin(j * .9 + f)) for j in range(n + 1)], rb if i % 2 else ra, 14); o.data.transform(Matrix.Scale(SCH, 4, (0, 0, 1))); L.append(o)
for i in range(3):
    for t in (.10 + .13 * i, .52, .90 - .10 * i): k = lambda q: V(((t - .5) * 7.2, 1.25 * sin(t * TAU * 1.05 + q * 1.15) + .55 * sin(t * TAU * 2.1 + q * 2.3), q * 1.02 + .30 * sin(t * 8 + q * 1.15))); L.append(tubo([k(i), (k(i) + k(i + 1)) / 2 + V((.12, 0, 0)), k(i + 1)], [.42, .30, .42], ra, 9))
for s, y, z in ((1, .5, .3), (1, -.6, 2.0), (-1, .4, 1.1), (-1, -.5, 2.9)): L.append(tubo(curva([(s * 3.5, y, z), (s * 4.5, y + .5, z + .35), (s * 5.2, y - .1, z + .1), (s * 6.0, y + .4, z + .6)], 5), .23, rb, 9))
corpo = fondi(L, .115, pelle(.30, .9, .26), 5); vs = [v for v in corpo.data.vertices if v.normal.z > -.35]; corpo['peso'] = 2.4; presi = []
for v in R.sample(vs, len(vs)):
    if len(presi) >= 95: break
    if all((v.co - q).length > .52 for q in presi): presi.append(v.co.copy()); o = palla(v.co + v.normal * .07, (.155,) * 3, mat('punto_rib', (.05, .34, .46), .4), 6); o['peso'] = .5
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/cellula.blend', compress=True); print('RISULTATO modelli', len(TUTTE)); sys.stdout.flush()
if 'subito' in sys.argv: sys.exit()
for c_, x, k, a in zip(TUTTE, (0, 4.6, 12.2), (1, 1.1, .8), (.5, .4, .35)):
    for o in c_.objects: o.matrix_world = Matrix.Translation((x, 0, 0)) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Scale(k, 4) @ o.matrix_world
CO = sc.collection; ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); CO.objects.link(ca); sc.camera = ca; ca.data.type = 'ORTHO'; ca.data.ortho_scale = 20.5; ca.location = (7.2, -40, 3.6); ca.rotation_euler = (math.radians(86), 0, 0)
s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 3.4; s.data.angle = .2; s.rotation_euler = (.85, .35, .2); CO.objects.link(s); wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (.42, .62, .70, 1)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 28; sc.cycles.use_denoising = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 9; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x, sc.render.resolution_y = 1500, 560; sc.render.filepath = W + '/cellula.png'; bpy.ops.render.render(write_still=True); print('RISULTATO foto')
