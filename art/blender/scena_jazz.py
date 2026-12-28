"""Pista Jazz: i pezzi in tre dimensioni. La parata bloccata nel traffico (auto, camioncino, ballerini, banda), gli strumenti giganti
e il Calopsax, il jazz club con il sax al neon che porta il ciuffo della calopsita. Disegni originali del gioco.
blender --background --python scena_jazz.py -- cartella      (poi modelli.py porta le raccolte modello_* nel gioco)"""
import bpy, math, sys, os
from mathutils import Vector as V
W = sys.argv[sys.argv.index('--') + 1]; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; CO = None; TUTTE = []
def nuova(n, tri): global CO; CO = bpy.data.collections.new('modello_jazz_' + n); CO['triangoli'] = tri; sc.collection.children.link(CO); TUTTE.append(CO)
def mat(n, c, r=.5, m=0, coat=0, em=0, tinta=''):
    k = bpy.data.materials.get(n)
    if k: return k
    k = bpy.data.materials.new(n); k.use_nodes = True; I = k.node_tree.nodes['Principled BSDF'].inputs; I['Base Color'].default_value = (*c, 1); I['Roughness'].default_value = r; I['Metallic'].default_value = m; I['Coat Weight'].default_value = coat; I['Emission Strength'].default_value = em
    if em: I['Emission Color'].default_value = (*c, 1)
    if tinta: k['tinta'] = tinta
    return k
def ogg(me, m, liscio=True, bev=0):
    me.materials.append(m); o = bpy.data.objects.new('o', me); CO.objects.link(o)
    if liscio and hasattr(me, 'shade_smooth'): me.shade_smooth()
    if bev: q = o.modifiers.new('b', 'BEVEL'); q.width = bev; q.segments = 2; q.limit_method = 'ANGLE'
    return o
def mesh(v, f): me = bpy.data.meshes.new('m'); me.from_pydata([tuple(p) for p in v], [], f); me.update(); return me
def box(x0, x1, y0, y1, z0, z1, m, bev=.02): return ogg(mesh([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]), m, False, bev)
def palla(p, s, m, seg=20):
    n = seg * 5 // 8; v = [(p[0], p[1], p[2] - s[2])] + [(p[0] + s[0] * math.sin(a) * math.cos(b), p[1] + s[1] * math.sin(a) * math.sin(b), p[2] - s[2] * math.cos(a)) for a in [math.pi * i / n for i in range(1, n)] for b in [math.tau * j / seg for j in range(seg)]] + [(p[0], p[1], p[2] + s[2])]; f = [(0, 1 + (j + 1) % seg, 1 + j) for j in range(seg)]
    for i in range(n - 2): f += [(1 + i * seg + j, 1 + i * seg + (j + 1) % seg, 1 + (i + 1) * seg + (j + 1) % seg, 1 + (i + 1) * seg + j) for j in range(seg)]
    k = 1 + (n - 2) * seg; return ogg(mesh(v, f + [(k + j, k + (j + 1) % seg, len(v) - 1) for j in range(seg)]), m)
def tubo(P, r, m, seg=10, chiuso=False):
    v = []; f = []; n = len(P); a = None
    for i, p in enumerate(P):
        t = (V(P[(i + 1) % n if chiuso else min(n - 1, i + 1)]) - V(P[i - 1 if chiuso else max(0, i - 1)])).normalized(); a = t.orthogonal().normalized() if a is None else (a - t * a.dot(t)).normalized(); b = t.cross(a); q = r[i] if hasattr(r, '__len__') else r; v += [V(p) + a * math.cos(k / seg * math.tau) * q + b * math.sin(k / seg * math.tau) * q for k in range(seg)]
    for i in range(n if chiuso else n - 1): j = (i + 1) % n; f += [(i * seg + k, i * seg + (k + 1) % seg, j * seg + (k + 1) % seg, j * seg + k) for k in range(seg)]
    if not chiuso: f += [tuple(range(seg))[::-1], tuple((n - 1) * seg + k for k in range(seg))]
    return ogg(mesh(v, f), m)
def curva(P, n=6): # Catmull-Rom
    o = []; Q = [V(p) for p in P]; Q = [Q[0] * 2 - Q[1]] + Q + [Q[-1] * 2 - Q[-2]]
    for i in range(1, len(Q) - 2): o += [.5 * (2 * Q[i] + (Q[i + 1] - Q[i - 1]) * t + (2 * Q[i - 1] - 5 * Q[i] + 4 * Q[i + 1] - Q[i + 2]) * t * t + (3 * Q[i] - Q[i - 1] - 3 * Q[i + 1] + Q[i + 2]) * t ** 3) for t in [k / n for k in range(n)]]
    return o + [Q[-2]]
def disco(p, r, h, m, asse='x', seg=28): d = {'x': V((1, 0, 0)), 'y': V((0, 1, 0)), 'z': V((0, 0, 1))}[asse] * h / 2; return tubo([V(p) - d, V(p) + d], r, m, seg)
def loft(S, m, seg=28, e=3.0): # sezioni (y, mezza larghezza, z basso, z alto) a superellisse: carrozzerie morbide
    v = []; f = []; se = lambda a: math.copysign(abs(a) ** (2 / e), a)
    for y, w, a, b in S: v += [(w * se(math.cos(t)), y, (a + b) / 2 + (b - a) / 2 * se(math.sin(t))) for t in [k / seg * math.tau for k in range(seg)]]
    for i in range(len(S) - 1): f += [(i * seg + k, (i + 1) * seg + k, (i + 1) * seg + (k + 1) % seg, i * seg + (k + 1) % seg) for k in range(seg)]
    return ogg(mesh(v, f + [tuple(range(seg)), tuple((len(S) - 1) * seg + k for k in range(seg))[::-1]]), m)
def sagoma(P, y0, y1, m, bev=.03): n = len(P); return ogg(mesh([(x, y0, z) for x, z in P] + [(x, y1, z) for x, z in P], [tuple(range(n)), tuple(range(n, 2 * n))[::-1], *[(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]]), m, False, bev)
vern = mat('vernice', (.92, .92, .92), .25, 0, .9, tinta='vernice'); veste = mat('veste', (.92, .92, .92), .75, tinta='veste'); cromo = mat('cromo', (.75, .77, .80), .16, 1); gomma = mat('gomma', (.025, .025, .028), .8); fascia = mat('fascia', (.88, .86, .80), .6); vetro = mat('vetro', (.05, .08, .11), .08, 0, .9); faro = mat('faro', (1, .86, .58), .3, em=2.5); stop = mat('stop', (.9, .04, .03), .3, em=1.6)
nero, legno, ottone, bianco, rosso = mat('nero', (.022, .022, .027), .3, 0, .6), mat('legno', (.42, .15, .045), .28, 0, .8), mat('ottone', (.86, .55, .16), .22, 1), mat('bianco', (.90, .87, .80), .45), mat('rosso', (.62, .05, .05), .5)
PELLE = [mat('pelle%d' % i, c, .55) for i, c in enumerate(((.80, .50, .34), (.36, .17, .09), (.58, .32, .18)))]; CAP = [mat('cap%d' % i, c, .6) for i, c in enumerate(((.05, .03, .02), (.25, .10, .04), (.02, .018, .02)))]
def ruota(x, y, r=.36): disco((x, y, r), r, .20, gomma); s = 1 if x > 0 else -1; disco((x + s * .10, y, r), r * .78, .03, fascia); disco((x + s * .115, y, r), r * .52, .04, cromo); palla((x + s * .13, y, r), (.05, .09, .09), cromo, 12)
def muso(y, w, z): [(disco((s * w, y, z), .15, .16, cromo, 'y'), palla((s * w, y - .07, z), (.125, .05, .125), faro, 14)) for s in (-1, 1)]; [box(-.42 + i * .12, -.36 + i * .12, y - .10, y + .05, z - .30, z + .06, cromo, .01) for i in range(8)]
def paraurti(y, w, z=.38): tubo(curva([(-w, y + .22, z), (-w * .82, y, z), (0, y - .04, z), (w * .82, y, z), (w, y + .22, z)], 4), .07, cromo)
# ---------- auto d'epoca ----------
nuova('berlina', 3200); loft([(-2.25, .50, .42, .80), (-2.05, .66, .34, .98), (-1.4, .76, .30, 1.06), (-.5, .84, .28, 1.08), (.8, .85, .28, 1.08), (1.6, .76, .30, 1.02), (2.15, .56, .36, .86), (2.3, .36, .44, .72)], vern); loft([(-.95, .60, .95, 1.06), (-.55, .68, .95, 1.50), (.1, .70, .95, 1.60), (.75, .68, .95, 1.55), (1.35, .58, .95, 1.22), (1.7, .42, .92, 1.02)], vern, 28, 3.4)
sagoma([(-.54, 1.10), (.54, 1.10), (.46, 1.44), (-.46, 1.44)], -.86, -.70, vetro, .02).rotation_euler = (0, 0, 0)
for s in (-1, 1): [box(*sorted((s * .665, s * .715)), a, b, 1.12, 1.44, vetro, .03) for a, b in ((-.42, .16), (.24, .82))]; [(palla((s * .80, y, .46), (.20, .56, .34), vern, 22), ruota(s * .84, y)) for y in (-1.42, 1.38)]; box(*sorted((s * .84, s * .95)), -.85, .82, .26, .33, cromo, .02); palla((s * .52, 2.20, .70), (.07, .05, .09), stop, 12)
muso(-2.2, .62, .74); paraurti(-2.42, .84); tubo(curva([(-.8, 2.2, .38), (-.65, 2.42, .38), (0, 2.46, .38), (.65, 2.42, .38), (.8, 2.2, .38)], 4), .07, cromo)
nuova('gelati', 3400); loft([(-2.1, .62, .40, .95), (-1.9, .76, .32, 1.12), (-1.2, .84, .30, 1.16), (-1.0, .86, .30, 1.2)], vern); loft([(-1.35, .74, 1.0, 1.2), (-1.05, .82, .9, 1.85), (-.4, .86, .4, 1.98), (-.3, .86, .4, 1.98)], vern, 28, 4); box(-.95, .95, -.35, 2.3, .42, 2.25, bianco, .14); box(-.98, .98, -.38, 2.33, .95, 1.10, vern, .03)      # il camioncino dei gelati fa da palco
sagoma([(-.60, 1.28), (.60, 1.28), (.52, 1.74), (-.52, 1.74)], -1.27, -1.05, vetro, .02)
for s in (-1, 1): box(*sorted((s * .94, s * .97)), .35, 1.65, 1.25, 1.90, vetro, .01); [box(*sorted((s * .95, s * 1.45)), .25 + i * .15, .40 + i * .15, 1.96 - .0, 2.02, rosso if i % 2 else bianco, .01) for i in range(10)]; [(palla((s * .82, y, .46), (.20, .52, .34), vern, 20), ruota(s * .86, y)) for y in (-1.35, 1.55)]; box(*sorted((s * .84, s * .90)), -.98, -.45, 1.28, 1.72, vetro, .02)
box(-1.0, 1.0, -.42, 2.36, 2.25, 2.33, legno, .02); muso(-2.05, .66, .82); paraurti(-2.28, .88)
# ---------- ballerini e banda: in piedi sull'origine, cosi' cadono a domino girando sui piedi ----------
def corpo(pelle, cap, gonna, mani, gambe, cappello=None, testa=0):
    for s, (gx, gy) in zip((-1, 1), gambe): an = V((s * .10 + gx, gy, .07)); tubo(curva([(s * .09, 0, .92), (s * .12 + gx * .6, gy * .5 - .05, .50), an], 5), [.085, .08, .075, .07, .066, .062, .06, .057, .054, .05, .05], PELLE[pelle] if gonna else mat('calzoni', (.10, .11, .16), .8), 10); palla((an.x, an.y - .06, .05), (.055, .13, .055), nero, 12)
    loft([(0, .001, 0, .001)] * 2, veste) if False else None
    def anelli(Z): seg = 20; v = [(rx * math.cos(k / seg * math.tau), ry * math.sin(k / seg * math.tau) + y, z) for z, rx, ry, y in Z for k in range(seg)]; return ogg(mesh(v, [(i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k) for i in range(len(Z) - 1) for k in range(seg)] + [tuple(range(seg))[::-1], tuple((len(Z) - 1) * seg + k for k in range(seg))]), veste)
    anelli(([(.56, .36, .33, .02), (.72, .27, .24, .01)] if gonna else [(.86, .165, .125, 0)]) + [(.95, .155, .12, 0), (1.06, .13, .10, 0), (1.22, .165, .118, 0), (1.36, .185, .11, 0), (1.44, .12, .085, 0), (1.47, .06, .055, 0)])
    tubo([(0, 0, 1.44), (0, -.01, 1.56)], .05, PELLE[pelle]); palla((testa, -.02, 1.66), (.105, .12, .135), PELLE[pelle], 18); palla((testa, .025, 1.70), (.118, .125, .125), CAP[cap], 18); [palla((testa + s * .04, -.128, 1.675), (.014, .010, .020), nero, 8) for s in (-1, 1)]; tubo(curva([(testa - .035, -.128, 1.615), (testa, -.140, 1.600), (testa + .035, -.128, 1.615)], 3), .008, rosso, 6)
    if gonna: palla((testa, .13, 1.63), (.10, .09, .13), CAP[cap], 14)
    # la divisa della banda: fascia bianca, bottoni e spalline d'ottone, cappello alto con la piuma (il ciuffo delle calopsite)
    tubo(curva([(-.150, -.100, 1.40), (-.06, -.135, 1.26), (.06, -.135, 1.10), (.150, -.115, .97)], 4), .030, bianco, 8); [palla((-.035 + i * .012, -.128 - .004 * i, 1.37 - i * .10), (.015, .012, .015), ottone, 8) for i in range(4)]
    for s in (-1, 1): disco((s * .175, 0, 1.415), .065, .025, ottone, 'z', 14); [tubo([(s * .175 + .055 * math.cos(a), .055 * math.sin(a), 1.41), (s * .175 + .062 * math.cos(a), .062 * math.sin(a), 1.355)], .010, ottone, 5) for a in [q / 8 * math.tau for q in range(8)]]
    if gonna: tubo([(.362 * math.cos(a), .332 * math.sin(a) + .02, .575) for a in [q / 20 * math.tau for q in range(20)]], .020, bianco, 6, True)
    tubo([(testa, .01, 1.765), (testa, .01, 1.990)], [.118, .132], veste, 20); tubo([(testa, .01, 1.768), (testa, .01, 1.800)], .124, ottone, 20); disco((testa, .01, 1.995), .136, .018, bianco, 'z', 20); palla((testa, -.10, 1.762), (.105, .075, .014), nero, 14); disco((testa, -.125, 1.885), .035, .016, ottone, 'y', 12)
    tubo(curva([(testa, -.09, 1.96), (testa, -.11, 2.12), (testa, -.04, 2.27), (testa, .07, 2.33)], 4), [.022, .032, .040, .046, .050, .050, .047, .042, .034, .024, .014, .008, .004], mat('piumino', (.98, .80, .30), .8), 8)
    for s, (g, m) in zip((-1, 1), mani): tubo(curva([(s * .17, 0, 1.38), g, m], 5), [.055, .052, .050, .048, .046, .044, .042, .040, .038, .036, .034], veste if not gonna else PELLE[pelle], 10); palla(m, (.042, .042, .05), PELLE[pelle], 12)
nuova('balla_a', 1700); corpo(0, 1, True, (((-.40, -.05, 1.52), (-.46, -.08, 1.86)), ((.42, -.05, 1.42), (.62, -.10, 1.66))), ((0, 0), (.16, -.12)), testa=.02)
nuova('balla_b', 1700); corpo(1, 2, False, (((-.44, -.02, 1.36), (-.70, -.06, 1.48)), ((.36, -.12, 1.52), (.34, -.16, 1.88))), ((-.14, .02), (.10, -.05)), mat('paglia', (.80, .62, .34), .8))
nuova('ombrellino', 2000); corpo(2, 0, True, (((-.36, -.10, 1.18), (-.30, -.24, 1.02)), ((.34, -.06, 1.50), (.36, -.10, 1.84))), ((0, .06), (.05, -.16))); tubo([(.36, -.10, 1.72), (.36, -.10, 2.52)], .014, legno, 8); p = 16
for k in range(8): a0, a1 = k / 8 * math.tau, (k + 1) / 8 * math.tau; P = lambda a, t: (.36 + .62 * math.sin(t) * math.cos(a), -.10 + .62 * math.sin(t) * math.sin(a), 2.20 + .32 * math.cos(t)); T = [0.02, .4, .8, 1.2, 1.5]; ogg(mesh([P(a, t) for t in T for a in (a0, (a0 + a1) / 2, a1)], [(i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3) for i in range(4) for j in (0, 1)]), veste if k % 2 else bianco).modifiers.new('s', 'SOLIDIFY').thickness = .012
nuova('trombettista', 2000); corpo(1, 2, False, (((-.30, -.22, 1.38), (-.08, -.42, 1.56)), ((.30, -.24, 1.36), (.09, -.50, 1.55))), ((-.06, 0), (.08, -.06)), nero); tubo([(0, -.15, 1.61), (0, -.62, 1.62)], .014, ottone, 8); tubo(curva([(0, -.60, 1.62), (0, -.72, 1.625), (0, -.80, 1.63), (0, -.86, 1.63)], 3), [.014, .016, .019, .024, .030, .038, .050, .066, .085, .11], ottone, 18); tubo([(0, -.28, 1.61), (0, -.30, 1.52), (0, -.52, 1.53), (0, -.54, 1.62)], .013, ottone, 8); [disco((0, -.36 - i * .05, 1.60), .016, .13, ottone, 'z', 10) for i in range(3)]
# ---------- strumenti giganti, a lato della pista ----------
def fianco(n=40): # profilo del contrabbasso: spalle cadenti, vita stretta, fondo largo
    P = curva([(0, 0, .10), (.62, 0, .16), (1.05, 0, .62), (1.02, 0, 1.25), (.66, 0, 1.72), (.70, 0, 2.10), (.84, 0, 2.45), (.66, 0, 2.95), (.22, 0, 3.42), (.12, 0, 3.52)], 5); D = [(p.x, p.z) for p in P]; return D + [(-x, z) for x, z in D[::-1] if x > .01]
nuova('contrabbasso', 2600); F = fianco(); sagoma(F, -.36, .36, legno, .07); sagoma([(x * 1.05, 1.75 + (z - 1.75) * 1.03) for x, z in F], -.42, -.35, mat('legno_c', (.62, .27, .08), .25, 0, .9), .02); sagoma([(-.10, 1.9), (.10, 1.9), (.075, 5.0), (-.075, 5.0)], -.56, -.46, nero, .01); box(-.085, .085, -.48, -.30, 3.4, 5.05, legno); tubo(curva([(0, -.38, 5.0), (0, -.36, 5.28), (0, -.18, 5.42), (0, -.06, 5.28), (0, -.18, 5.18), (0, -.24, 5.28)], 5), .085, legno); box(-.24, .24, -.56, -.42, 1.28, 1.52, bianco, .02); tubo([(0, 0, 0), (0, 0, .2)], .04, cromo)
for i in range(4): x = -.054 + i * .036; tubo([(x * 2.2, -.50, .45), (x * 2.6, -.60, 1.50), (x, -.59, 5.0)], .009, cromo, 6); s = 1 if i % 2 else -1; tubo([(0, -.30, 5.08 + (i // 2) * .14), (s * .24, -.30, 5.08 + (i // 2) * .14)], .022, ottone, 8)
for s in (-1, 1): tubo(curva([(s * .34, -.43, 1.95), (s * .42, -.43, 1.88), (s * .40, -.43, 1.62), (s * .46, -.43, 1.36), (s * .38, -.43, 1.28)], 4), .028, nero, 8)
nuova('sassofono', 2600); P = curva([(-.95, 0, 5.05), (-.55, 0, 5.18), (-.12, 0, 5.05), (.02, 0, 4.65), (.12, 0, 3.2), (.22, 0, 1.7), (.42, 0, .75), (.95, 0, .42), (1.45, 0, .85), (1.58, 0, 1.75), (1.72, 0, 2.55), (1.95, 0, 3.05)], 5); n = len(P); tubo(P, [.07 + .10 * (i / n) + .20 * max(0, i / n - .45) + 1.9 * max(0, i / n - .84) ** 1.5 * 2.2 for i in range(n)], ottone, 24); tubo([(-1.35, 0, 4.86), (-.92, 0, 5.05)], [.05, .09], nero, 12)
for i in range(7): z = 4.2 - i * .48; disco((.05 + (4.2 - z) * .07, -.26 - i * .02, z), .15 + i * .012, .07, ottone, 'y', 20); disco((.05 + (4.2 - z) * .07, -.31 - i * .02, z), .10 + i * .01, .03, bianco, 'y', 20)
tubo([(.30, -.24, 4.3), (.52, -.30, 1.5)], .03, ottone, 8)
nuova('pianoforte', 3000); C1 = curva([(-1.5, -1.2, 0), (-1.5, 1.2, 0), (-1.2, 2.2, 0), (-.5, 2.5, 0), (.1, 2.0, 0), (.45, 1.1, 0), (1.1, .5, 0), (1.5, -.1, 0), (1.5, -1.2, 0)], 5)
def piastra(P, z0, z1, m): n = len(P); return ogg(mesh([(p.x, p.y, z0) for p in P] + [(p.x, p.y, z1) for p in P], [tuple(range(n)), tuple(range(n, 2 * n))[::-1], *[(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]]), m, False, .02)
piastra(C1, .95, 1.35, nero); piastra([V((p.x * .93, p.y * .94, 0)) for p in C1], 1.34, 1.37, ottone); box(-1.5, 1.5, -1.65, -1.15, .95, 1.10, nero, .03); [box(-1.36 + i * .1048, -1.36 + i * .1048 + .098, -1.60, -1.20, 1.10, 1.14, bianco, .006) for i in range(26)]; [box(-1.36 + i * .1048 - .03, -1.36 + i * .1048 + .03, -1.46, -1.20, 1.14, 1.18, nero, .006) for i in range(1, 26) if i % 7 not in (3, 0)]; [tubo([(x, y, 0), (x, y, .95)], [.07, .11], nero, 14) for x, y in ((-1.25, -.9), (1.25, -.9), (-.6, 1.9))]
q = piastra([V((p.x + 1.5, p.y, 0)) for p in C1], 0, .05, nero); q.location = (-1.5, 0, 1.38); q.rotation_euler = (0, -math.radians(42), 0); tubo([(.75, -.2, 1.36), (.55, -.2, 3.05 - .0)], .025, ottone, 8)
# ---------- Calopsax: scantinato con la scala, la porta accesa e il sax al neon ----------
nuova('calopsax', 5200); mur = mat('mattone', (.30, .095, .06), .9); pie = mat('pietra', (.50, .44, .36), .85); caldo = mat('caldo', (1, .58, .22), .6, em=2.2); n1, n2 = mat('neon_ambra', (1, .55, .08), .4, em=5), mat('neon_verde', (.10, 1, .48), .4, em=5)
for a in ((-5, -1.5, 0, 6.5), (1.5, 5, 0, 6.5), (-1.5, 1.5, 2.1, 6.5)): box(a[0], a[1], 0, 1.2, a[2], a[3], mur)
for r in range(26): [box(x, x + .46, -.03, .05, r * .25 + .01, r * .25 + .22, mur, .015) for x in [-5 + (r % 2) * .25 + i * .5 for i in range(20)] if x + .46 < 5 and (x > 1.5 or x + .46 < -1.5 or r * .25 > 2.1) and not any(abs(abs(x + .23) - c) < a + .23 and z0 < r * .25 + .23 and r * .25 < z1 for c, a, z0, z1 in ((3.6, .55, 3.5, 5.4), (3.3, 1.1, .5, 2.0)))]
box(-5.1, 5.1, -.22, .3, 6.4, 6.75, pie, .05); box(-1.75, 1.75, -.16, .1, 2.0, 2.32, pie, .04); [box(*sorted((s * 1.5, s * 1.75)), -.16, .1, 0, 2.0, pie, .03) for s in (-1, 1)]
box(-1.5, 1.5, .85, .95, -.6, 2.1, caldo, 0); box(-.62, .62, .72, .84, -.6, 1.72, mat('porta', (.05, .20, .15), .35, 0, .7), .03); disco((0, .70, 1.12), .30, .06, caldo, 'y'); disco((0, .69, 1.12), .35, .05, ottone, 'y'); palla((.48, .66, .55), (.045, .045, .045), ottone, 12)
for i in range(4): box(-1.45, 1.45, -.75 + i * .38, -.37 + i * .38, -.7, -.05 - i * .15, pie, .02)
for s in (-1, 1): tubo(curva([(s * 1.6, -1.0, 0), (s * 1.6, -1.0, .95), (s * 1.6, -.6, 1.0), (s * 1.6, .0, .98)], 4), .035, nero); [tubo([(s * 1.6, -.85 + i * .17, 0), (s * 1.6, -.85 + i * .17, .98)], .014, nero, 6) for i in range(5)]; box(*sorted((s * 2.3, s * 4.4)), -.03, .1, .5, 2.0, caldo, 0); [box(*sorted((s * (2.2 + i * .74), s * (2.26 + i * .74))), -.06, .1, .5, 2.0, nero, .01) for i in range(4)]; box(*sorted((s * 2.15, s * 4.5)), -.14, .1, .36, .5, pie, .03); box(*sorted((s * 2.15, s * 4.5)), -.14, .1, 2.0, 2.2, pie, .03); tubo(curva([(s * 1.95, 0, 2.75), (s * 1.95, -.35, 2.95), (s * 1.95, -.55, 2.72)], 4), .025, ottone); palla((s * 1.95, -.55, 2.58), (.13, .13, .16), caldo, 14)
for x in (-3.6, 3.6): box(x - .55, x + .55, -.02, .1, 3.5, 5.4, caldo if x < 0 else vetro, 0); [box(x - .55 + i * .53, x - .49 + i * .53, -.07, .05, 3.5, 5.4, bianco, .01) for i in range(3)]; box(x - .7, x + .7, -.14, .1, 3.32, 3.5, pie, .03); box(x - .7, x + .7, -.14, .1, 5.4, 5.6, pie, .03)
box(-1.45, 1.45, -.50, -.30, 2.75, 8.9, nero, .12); K = lambda x, z: ((x - .3) * .72, -.56, 3.75 + (z - .4) * .72); SX = curva([(-1.35, 0, 4.86), (-.95, 0, 5.05), (-.55, 0, 5.18), (-.12, 0, 5.05), (.02, 0, 4.65), (.12, 0, 3.2), (.22, 0, 1.7), (.42, 0, .75), (.95, 0, .42), (1.45, 0, .85), (1.58, 0, 1.75), (1.45, 0, 2.95)], 5); tubo([K(p.x, p.z) for p in SX], .05, n1, 8); tubo(curva([K(.36, 4.5), K(.48, 3.2), K(.60, 1.9), K(.78, 1.25), (K(1.0, 1.15)), K(1.12, 1.7), K(1.0, 2.75)], 5), .05, n1, 8); tubo(curva([K(.95, 2.75), K(1.4, 2.62), K(1.95, 2.98)], 4), .05, n1, 8)
for i in range(5): disco(K(.24 + i * .055, 4.0 - i * .52), .085, .05, n2, 'y', 14)
giallo_n, gota_n = mat('neon_giallo', (1, .80, .10), .4, em=5), mat('neon_gota', (1, .22, .04), .4, em=5); disco(K(1.25, 1.95), .15, .05, gota_n, 'y', 18)      # il sax ha il ciuffo e la guancia della calopsita
for i in range(3): tubo(curva([K(-.15 - i * .22, 5.25), K(.10 - i * .30, 5.95 - i * .12), K(-.25 - i * .42, 6.55 - i * .22)], 5), .045, giallo_n, 8)
tubo([(-1.3, -.55, 2.9), (1.3, -.55, 2.9), (1.3, -.55, 8.75), (-1.3, -.55, 8.75)], .03, n2, 8, True)
def scritta(t, x, y, z, h, m, largo, f):
    cu = bpy.data.curves.new('s', 'FONT'); cu.body = t; cu.size = h; cu.align_x = cu.align_y = 'CENTER'; cu.extrude = .03; cu.resolution_u = 3
    if os.path.exists(f): cu.font = bpy.data.fonts.load(f, check_existing=True)
    o = ogg(cu, m, False); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x, y, z); bpy.context.view_layer.update()
    if o.dimensions.x > largo: o.scale = (largo / o.dimensions.x,) * 3
box(-4.9, 4.9, -.24, -.06, 2.42, 3.12, nero, .04) if False else None; [box(*q, -.30, -.10, 2.55, 3.20, nero, .05) for q in ((-4.9, -1.55), (1.55, 4.9))]; FN = 'C:/Windows/Fonts/'; scritta('Calopsax', -3.22, -.33, 2.88, .52, n1, 2.9, FN + 'BRITANIC.TTF'); scritta('jazz dal vivo', 3.22, -.33, 2.88, .52, n1, 2.9, FN + 'BRITANIC.TTF')
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/scena_jazz.blend', compress=True)
# ---------- provino (si salta aggiungendo la parola: subito) ----------
if 'subito' in sys.argv: print('RISULTATO modelli salvati'); sys.exit()
X = dict(berlina=(-9, 0), gelati=(-6, 0), balla_a=(-4, 0), balla_b=(-2.6, 0), ombrellino=(-1.2, 0), trombettista=(.2, 0), contrabbasso=(2.2, .5), sassofono=(4.6, .5), pianoforte=(8.2, 0), calopsax=(15, 1.5))
for c in TUTTE: d = X[c.name[13:]]; [setattr(o, 'location', o.location + V((d[0], d[1], 0))) for o in c.objects]
CO = sc.collection; box(-14, 22, -8, 12, -1.0, -.72, mat('suolo', (.25, .24, .27), .7), 0); ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); CO.objects.link(ca); sc.camera = ca; ca.data.type = 'ORTHO'; ca.data.ortho_scale = 33; ca.location = (4.5 - 9, -30, 14); ca.rotation_euler = (V((4.5, 0, 3.2)) - ca.location).to_track_quat('-Z', 'Y').to_euler()
s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 3; s.data.angle = .2; s.rotation_euler = (.8, -.5, 0); CO.objects.link(s); wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (.75, .82, 1, 1); wo.node_tree.nodes['Background'].inputs[1].default_value = .6
for m in (vern, veste): m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.10, .42, .50, 1)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 3; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x, sc.render.resolution_y = 1980, 760; sc.render.filepath = W + '/provino_scena.png'; bpy.ops.render.render(write_still=True); print('RISULTATO provino')
