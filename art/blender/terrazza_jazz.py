"""Pista Jazz: la terrazza sul burrone. Un disco in vinile gigante sospeso nel vuoto, dove ballano Sincopina e Beccobasso, le due
calopsite dello swing: personaggi, costumi e luogo inventati per questo gioco. Usa gli attrezzi di scena_jazz.py.
blender --background --python terrazza_jazz.py -- cartella"""
import os, sys
W = sys.argv[sys.argv.index('--') + 1]; T_ = open(W + '/scena_jazz.py', encoding='utf-8').read(); exec(T_[:T_.index("# ---------- auto d'epoca")])
piuma, chiaro, giallo, guancia, becco = mat('piuma', (.36, .37, .42), .7), mat('chiaro', (.90, .87, .78), .7), mat('ciuffo', (.98, .70, .10), .55), mat('guancia', (.94, .27, .05), .6), mat('becco', (.22, .17, .16), .4)
corallo, corallo2, verde, verde2 = mat('corallo', (.86, .16, .12), .6), mat('corallo2', (.98, .46, .34), .5), mat('verde', (.03, .30, .20), .7), mat('verde2', (.10, .48, .33), .7); paglia = mat('paglia', (.84, .66, .34), .8)
def pezzo(n, perno, L): # parti che si muovono: girano attorno al loro perno
    e = bpy.data.objects.new('perno_' + n, None); e.location = perno; CO.objects.link(e)
    for o in L: o['pezzo'] = n
def calopsita(id, corpo, ventre, vestito):
    nuova(id, 5200); palla((0, 0, .98), (.40, .36, .52), corpo, 28); palla((0, -.09, .95), (.32, .30, .45), ventre, 24); palla((0, -.02, 1.62), (.31, .30, .32), chiaro, 28); tubo([(0, 0, 1.25), (0, -.01, 1.5)], [.30, .24], chiaro, 20)
    for s in (-1, 1): palla((s * .235, -.13, 1.55), (.085, .085, .095), guancia, 16); palla((s * .165, -.235, 1.70), (.048, .040, .058), nero, 14); palla((s * .150, -.272, 1.72), (.014, .010, .016), bianco, 8)
    tubo(curva([(0, -.27, 1.66), (0, -.36, 1.62), (0, -.385, 1.54), (0, -.355, 1.48)], 4), [.075, .080, .078, .072, .064, .056, .046, .036, .028, .022, .016, .012, .006], becco, 14); palla((0, -.30, 1.50), (.045, .05, .035), becco, 12)
    coda = [tubo(curva([(x * .5, .26, .72), (x, .52, .46), (x * 1.5, .80, .26)], 5), [.10, .095, .09, .085, .08, .072, .064, .054, .044, .032, .015], corpo, 8) for x in (-.09, 0, .09)]
    for s, n in ((-1, 'gamba_d'), (1, 'gamba_s')): L = [tubo([(s * .15, 0, .58), (s * .16, -.01, .10)], .036, guancia, 10), palla((s * .16, -.07, .065), (.075, .155, .070), nero, 16), box(s * .16 - .055, s * .16 + .055, -.20, -.10, .0, .018, cromo, .004), palla((s * .16, -.13, .115), (.055, .075, .035), bianco, 12)]; pezzo(n, (s * .15, 0, .58), L)
    for s, n in ((-1, 'ala_d'), (1, 'ala_s')): # ali aperte: il gioco le alza e le abbassa
        L = [palla((s * .56, .02, 1.22), (.26, .07, .13), corpo, 18)]
        for i in range(6): a = math.radians(4 - i * 13); q = .50 - i * .045; L.append(tubo(curva([(s * (.52 - i * .035), .03 + i * .004, 1.20 - i * .02), (s * (.52 + q * .55 * math.cos(a)), .03, 1.20 + q * .55 * math.sin(a)), (s * (.52 + q * math.cos(a) * 1.15), .04, 1.20 + q * math.sin(a) * 1.15 - .03)], 4), [.050, .058, .062, .062, .058, .050, .040, .028, .010], bianco if i in (1, 2, 3) else corpo, 8))
        pezzo(n, (s * .34, 0, 1.24), L)
    ciuffo = [tubo(curva([(0, .02 + i * .05, 1.90 - i * .02), (0, .06 + i * .10, 2.12 - i * .04), (0, .20 + i * .13, 2.32 - i * .10)], 5), [.034, .038, .040, .040, .038, .035, .031, .026, .020, .013, .005], giallo, 8) for i in range(5)]; vestito(ciuffo)
def lei(ciuffo): # fascia con la piuma, collana, gonnellino a tre giri di frange
    disco((0, -.02, 1.79), .285, .065, corallo, 'z', 28); palla((.20, -.20, 1.80), (.055, .03, .055), ottone, 14); tubo(curva([(.21, -.20, 1.82), (.30, -.17, 2.05), (.24, -.10, 2.30)], 4), [.03, .05, .065, .07, .065, .055, .04, .025, .008], corallo2, 8); [palla((.27 * math.sin(a), -.30 * math.cos(a) + .02, 1.33 - .05 * math.cos(a)), (.026,) * 3, bianco, 8) for a in [i / 16 * math.tau for i in range(16)]]
    tubo([(0, 0, .90), (0, 0, 1.20)], [.425, .40], corallo, 28)
    for g, (z, r0, r1, m) in enumerate(((.96, .42, .50, corallo), (.82, .44, .56, corallo2), (.68, .44, .62, corallo))): [tubo([(r0 * math.cos(a), r0 * math.sin(a), z), (r1 * math.cos(a), r1 * math.sin(a), z - .19)], [.030, .038], m, 6) for a in [(i + g * .5) / 26 * math.tau for i in range(26)]]
def lui(ciuffo): # paglietta, papillon, gilet a quadri
    disco((0, -.02, 1.905), .40, .025, paglia, 'z', 30); disco((0, -.02, 1.985), .255, .14, paglia, 'z', 30); disco((0, -.02, 1.95), .262, .055, verde, 'z', 30); [setattr(o, 'location', (0, .10, .03)) for o in ciuffo]
    for s in (-1, 1): sagoma([(0, 1.30), (s * .17, 1.38), (s * .17, 1.20)][::s], -.375, -.325, corallo, .01)
    palla((0, -.36, 1.29), (.04, .035, .04), corallo, 12); n = 24
    for r in range(5):
        for i in range(n):
            a0, a1 = [(-math.pi / 2 + .30) + (math.tau - .60) * q / n for q in (i, i + 1)]; f = lambda a, t: (.425 * math.cos(a) * math.sqrt(max(.01, 1 - ((t - .98) / .56) ** 2)), .385 * math.sin(a) * math.sqrt(max(.01, 1 - ((t - .98) / .56) ** 2)), t); z0, z1 = .62 + r * .13, .62 + (r + 1) * .13; ogg(mesh([f(a0, z0), f(a1, z0), f(a1, z1), f(a0, z1)], [(0, 1, 2, 3)]), verde if (i + r) % 2 else verde2, False)
calopsita('sincopina', chiaro, bianco, lei); calopsita('beccobasso', piuma, chiaro, lui)
# ---------- la terrazza: il disco, la ringhiera verso il vuoto, i fili di lampadine, il grammofono ----------
nuova('terrazza', 6500); vinile, solco = mat('vinile', (.018, .018, .022), .22, 0, .8), mat('solco', (.055, .055, .065), .35); lamp = mat('lampadina', (1, .74, .40), .4, em=4); R = 9.0
disco((0, 0, .15), R, .30, vinile, 'z', 72); [tubo([(q * math.cos(a), q * math.sin(a), .302) for a in [i / 72 * math.tau for i in range(72)]], .028, solco, 4, True) for q in (8.4, 7.7, 7.0, 6.3, 5.6, 4.9, 4.2, 3.5)]; disco((0, 0, .31), 2.7, .03, corallo, 'z', 48); disco((0, 0, .325), 2.35, .02, chiaro, 'z', 48); disco((0, 0, .335), .32, .03, ottone, 'z', 24); tubo([(R * math.cos(a), R * math.sin(a), .16) for a in [i / 72 * math.tau for i in range(72)]], .17, ottone, 8, True)
AN = [math.radians(d) for d in range(-10, 191, 10)]
for a in AN: x, y = 8.75 * math.cos(a), 8.75 * math.sin(a); tubo([(x, y, .3), (x, y, 1.42)], .045, ottone, 8); palla((x, y, 1.50), (.085,) * 3, ottone, 12)
for z in (.62, 1.40): tubo([(8.75 * math.cos(math.radians(d)), 8.75 * math.sin(math.radians(d)), z) for d in range(-10, 191, 5)], .038, ottone, 8)
for i in range(len(AN) - 1): # una nota d'ottone in ogni riquadro
    a = (AN[i] + AN[i + 1]) / 2; P = lambda t, z: (8.75 * math.cos(a + t / 8.75), 8.75 * math.sin(a + t / 8.75), z); palla(P(-.12, .80), (.10, .10, .075), ottone, 10); tubo([P(-.03, .80), P(-.03, 1.22)], .018, ottone, 6); tubo([P(-.03, 1.22), P(.14, 1.08)], .024, ottone, 6)
PALI = [math.radians(d) for d in (-8, 48, 90, 132, 188)]; cima = [(8.75 * math.cos(a), 8.75 * math.sin(a), 5.2) for a in PALI]
for p in cima: tubo([(p[0], p[1], .3), p], [.09, .06], nero, 8); palla(p, (.12,) * 3, ottone, 12)
def filo(a, b, cala, n):
    P = [V(a).lerp(V(b), i / n) - V((0, 0, cala * 4 * (i / n) * (1 - i / n))) for i in range(n + 1)]; tubo(P, .014, nero, 5); [palla(p - V((0, 0, .11)), (.085, .085, .11), lamp, 8) for p in P[1:-1]]
for i in range(4): filo(cima[i], cima[i + 1], .75, 11)
filo(cima[0], cima[3], 1.3, 18); filo(cima[1], cima[4], 1.3, 18)
gx, gy = -5.9, 4.2; box(gx - .55, gx + .55, gy - .55, gy + .55, .3, 1.25, legno, .05); box(gx - .62, gx + .62, gy - .62, gy + .62, 1.22, 1.34, legno, .03); disco((gx, gy, 1.38), .48, .05, vinile, 'z', 30); disco((gx, gy, 1.41), .16, .02, corallo, 'z', 18)
tubo(curva([(gx + .1, gy - .2, 1.46), (gx + .45, gy + .35, 1.62), (gx + .35, gy + .55, 2.25), (gx + .1, gy + .1, 2.75), (gx - .1, gy - .55, 3.0), (gx - .2, gy - .95, 3.1)], 5), [.03, .035, .04, .045, .05, .055, .06, .065, .07, .08, .09, .10, .115, .13, .15, .17, .20, .24, .29, .35, .42, .50, .60, .72, .86, 1.0], ottone, 22)
tubo([(0, 0, 0), (0, 0, -3.2)], [3.4, 1.5], mat('cemento', (.40, .37, .34), .9), 24); tubo([(0, 0, -3.0), (0, 0, -30)], [1.5, 1.9], mat('cemento', (0, 0, 0)), 18); [tubo([(7.6 * math.cos(a), 7.6 * math.sin(a), 0), (1.5 * math.cos(a), 1.5 * math.sin(a), -5.5)], .20, nero, 8) for a in [i / 10 * math.tau for i in range(10)]]
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/terrazza_jazz.blend', compress=True); print('RISULTATO modelli')
# ---------- provino: la coppia sulla terrazza, di notte ----------
X = dict(sincopina=(1.5, -3.6, .32, 1.55, .5), beccobasso=(-1.5, -3.6, .32, 1.55, -.5), terrazza=(0, 0, 0, 1, 0))
from mathutils import Matrix
bpy.context.view_layer.update()
for c in TUTTE:
    x, y, z, k, g = X[c.name[13:]]; M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(g, 4, 'Z') @ Matrix.Scale(k, 4)
    for o in c.objects: o.matrix_world = M @ o.matrix_world
CO = sc.collection; ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); CO.objects.link(ca); sc.camera = ca; ca.data.lens = 40; ca.location = (4.5, -17, 4.6); ca.rotation_euler = (V((-.4, 0, 1.9)) - ca.location).to_track_quat('-Z', 'Y').to_euler()
s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 1.6; s.data.color = (1, .86, .72); s.data.angle = .3; s.rotation_euler = (.9, .5, 0); CO.objects.link(s); wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (.10, .10, .30, 1); wo.node_tree.nodes['Background'].inputs[1].default_value = 1.1
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 40; sc.cycles.use_denoising = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 4; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x, sc.render.resolution_y = 1280, 800; sc.render.filepath = W + '/provino_terrazza.png'; bpy.ops.render.render(write_still=True); print('RISULTATO provino')
