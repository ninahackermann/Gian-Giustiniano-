"""Pista Origini: il mammut che corre, con zampe, coda e proboscide mobili (la mandria dopo l'arco). Disegno originale.
Usa gli attrezzi di origini.py. blender --background --python mammut_corsa.py -- cartella"""
import sys, os
W = sys.argv[sys.argv.index('--') + 1]; T0_ = open(W + '/origini.py', encoding='utf-8').read(); exec(T0_[:T0_.index("# ================= I MICROBI")]); pi = math.pi
def tinta_(o, c, f=9, k=.30): # un colore vivo, con chiazze e venature
    a = o.data.color_attributes.get('Col') or o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); g = c if callable(c) else (lambda p: c); a.data.foreach_set('color', [x for q in o.data.vertices for x in (*[max(.01, min(1, y * (1 + k * nz(q.co, f) + .16 * nz(q.co, f * 3)))) for y in g(q.co)], 1)]); return o
ossa_, avor, legno_, pelle_, sasso_ = pitt('osso_vero', .55), pitt('avorio_vero', .38, .25), pitt('legno_vecchio', .85), pitt('pelle_tesa', .88), pitt('sasso_vivo', .92); corda = mat('corda', (.30, .22, .12), .95)
OS, AV, LE, ROSSO, NERO, GIALLO, BIANCO = (.60, .50, .35), (.66, .54, .36), (.20, .115, .06), (.42, .075, .025), (.035, .025, .02), (.72, .42, .06), (.78, .70, .56)
# ================= IL MAMMUT CHE CORRE =================
nuova('mammut_corsa', 7200); mm, mc, mv = mat('mam', (.20, .095, .045), .95), mat('mam_c', (.34, .18, .09), .95), mat('avorio', (.88, .80, .64), .35, 0, .5)
fp = lambda p, n, c: c * (1 + .35 * nz((p.x * 7, p.y * 7, p.z * 1.3), 1) + .22 * nz((p.x * 16, p.y * 16, p.z * 2.2), 1)) * (.72 + .5 * max(0, n.z))
L = [palla((0, .1, 2.25), (.98, 1.65, 1.05), mm, 26), palla((0, -.85, 2.75), (.85, .95, .90), mm, 22), palla((0, 1.35, 2.05), (.75, .70, .85), mm, 18), palla((0, -1.85, 3.05), (.62, .62, .78), mm, 22), palla((0, -1.80, 3.72), (.40, .38, .36), mc, 16), palla((0, -2.15, 2.72), (.42, .40, .45), mm, 16)]
for s in (-1, 1): L += [palla((s * .72, -1.55, 3.05), (.11, .32, .38), mc, 14)] + [tubo(curva([(s * (.70 + .1 * sin(i)), -.9 + i * .28, 1.75), (s * (.86 + .05 * cos(i * 2)), -.9 + i * .28, 1.25), (s * .72, -.88 + i * .28, .92 + .1 * sin(i * 3))], 3), [.20, .20, .19, .16, .12, .08, .03], mc, 7) for i in range(9)] + [palla((s * .50, y, 1.95), (.44, .50, .50), mm, 16) for y in (-1.0, 1.15)]
fondi(L, .062, fp, 2); [occhio((s * .47, -2.28, 3.10), .062, bruno, (s, -.7, 0)) for s in (-1, 1)]
[tubo(curva([(s * .30, -2.25, 2.62), (s * .55, -2.85, 1.85), (s * .95, -3.75, 1.55), (s * .95, -4.45, 2.15), (s * .45, -4.65, 2.95)], 6), [.155 * (1 - i / 25) ** .7 + .015 for i in range(25)], mv, 12) for s in (-1, 1)]
perno('proboscide', (0, -2.40, 2.75), [fondi([tubo(curva([(0, -2.30, 2.85), (0, -2.75, 2.15), (0, -2.85, 1.25), (0, -3.05, .62), (0, -3.42, .60)], 5), [.33 - .0115 * i for i in range(21)], mm, 14)], .05, fp, 2)])
for s, d in ((-1, 'd'), (1, 's')):
    for y, a in ((-1.0, 'a'), (1.15, 'p')): # una zampa: pelo lungo in alto, piede largo con le unghie
        o = fondi([tubo(curva([(s * .52, y, 2.05), (s * .59, y - .06, 1.1), (s * .59, y, .18)], 4), [.44, .44, .43, .41, .38, .36, .35, .36, .38], mm, 14), palla((s * .59, y - .06, .16), (.37, .42, .17), mm, 14)] + [tubo(curva([(s * .59 + .40 * cos(t), y + .40 * sin(t), 1.35), (s * .59 + .46 * cos(t), y + .46 * sin(t), .95), (s * .59 + .42 * cos(t), y + .42 * sin(t), .62)], 3), [.13, .13, .12, .10, .07, .05, .02], mc, 6) for t in [i / 6 * TAU for i in range(6)]], .06, fp, 2)
        perno('gamba_' + a + d, (s * .54, y, 2.0), [o] + [palla((s * .59 + k * .16, y - .43, .13), (.09, .07, .10), osso, 7) for k in (-1, 0, 1)])
perno('coda', (0, 2.02, 2.35), [fondi([tubo(curva([(0, 1.98, 2.38), (0, 2.25, 1.95), (0, 2.28, 1.35)], 4), [.12, .11, .10, .09, .08, .075, .07, .09, .03], mm, 9), palla((0, 2.29, 1.25), (.10, .10, .24), mc, 9)], .04, fp, 1)])
bpy.ops.wm.save_as_mainfile(filepath=W + '/mammut_corsa.blend'); print('RISULTATO modelli', len(TUTTE), [(c.name, sum(len(o.data.polygons) for o in c.objects if o.type == 'MESH')) for c in TUTTE]); sys.stdout.flush()
