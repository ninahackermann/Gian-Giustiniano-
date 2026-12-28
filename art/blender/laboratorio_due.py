"""Pista Origini, il laboratorio: la dottoressa calopsita e il suo mostro cucito (Frankencip), il lettino, la pedana che vola davanti al kart. E le mongolfiere del Deserto.
Disegni originali. Usa gli attrezzi di origini.py e la calopsita di terrazza_jazz.py. blender --background --python laboratorio_due.py -- cartella [subito]"""
import sys, os
W = sys.argv[sys.argv.index('--') + 1]; T3_ = open(W + '/laboratorio.py', encoding='utf-8').read(); exec(T3_[:T3_.index("# ================= IL LABORATORIO")])
TUTTE.clear() if hasattr(TUTTE, 'clear') else None
zinco, ferro2, filo_, pcuoio = mat('lab_zinco', (.60, .63, .66), .32, .9), mat('lab_ferro2', (.16, .17, .19), .45, .8), mat('lab_filo', (.030, .022, .020), .8), mat('lab_cuoio', (.28, .11, .045), .55, 0, .2)
gelido, camiceM, guantoM = mat('lab_gelido', (.55, .95, 1), .3, em=5), mat('lab_camice', (.93, .95, .97), .7), mat('lab_guanto', (.50, .16, .62), .45, 0, .3); occhioM = mat('lab_occhio', (.80, 1, .22), .3, em=2.6)
GR, GR2, GI, BI, CA, TE, LI = (.27, .28, .34), (.16, .17, .22), (.98, .78, .24), (.90, .88, .80), (.55, .36, .22), (.30, .50, .40), (.50, .42, .62)
VE, VE2, NR = (.36, .60, .22), (.25, .47, .27), (.035, .030, .045) # la faccia verde e i capelli piatti: si deve capire subito chi e'
def spezzoni(F, resto): # il colore dipende da che parte delle cuciture si sta: pezzi di calopsite diverse
    def f(p, n, c): i = sum((1 << k) for k, (a, d) in enumerate(F) if (p - V(a)).dot(V(d)) > 0); q = V(resto[i % len(resto)]) if c[0] > .98 else V(c); pi_ = 1 + .22 * nz(p, 9) + .16 * nz(p, 24); return tuple(max(0, q[k] * pi_ * (.80 + .20 * n.z)) for k in range(3))
    return f
def cuci(o, c, n, passo=.135, r=.017, larg=.075, arco=(0, TAU)): # la cucitura vera: un filo che segue la pelle e i punti messi di traverso
    dg = bpy.context.evaluated_depsgraph_get(); t = BVHTree.FromObject(o, dg); c, n = V(c), V(n).normalized(); u = n.orthogonal().normalized(); u = (V((0, -1, 0)) - n * n.dot(V((0, -1, 0)))).normalized() if abs(n.y) < .9 else u; v = n.cross(u); P = []; k = 90; L = []
    for i in range(k + 1):
        a = arco[0] + (arco[1] - arco[0]) * i / k; d = u * cos(a) + v * sin(a); h = t.ray_cast(c + d * 4, -d)
        if h[0]: P.append((h[0], h[1]))
    ch = abs(arco[1] - arco[0] - TAU) < 1e-3
    if ch: P = P[:-1]
    L.append(tubo([p + q * .006 for p, q in P], r, filo_, 5, ch)); ac = passo / 2
    for i in range(len(P) - 1):
        l = (P[i + 1][0] - P[i][0]).length; ac -= l
        if ac < 0: ac += passo; p, q = P[i]; w = (n - q * n.dot(q)).normalized(); L.append(tubo([p - w * larg - q * .004, p - w * larg * .7 + q * .026, p + w * larg * .7 + q * .026, p + w * larg - q * .004], r * .92, filo_, 5))
    return L
# ================= IL MOSTRO: FRANKENCIP =================
nuova('lab_mostro', 9800); K_ = mat('segnaposto', (.99, .99, .99), .7)
T_ = fondi([palla((0, .02, 1.15), (.66, .54, .74), K_, 26), palla((0, .0, 1.72), (.56, .46, .40), K_, 24), palla((0, -.06, .82), (.60, .54, .46), K_, 24), tubo([(0, 0, 1.8), (0, -.03, 2.10)], [.36, .30], mat('seg_te', TE, .7), 20), palla((0, .55, .75), (.24, .40, .20), K_, 16)], .032, spezzoni([((.08, 0, 0), (1, 0, .22)), ((0, 0, 1.30), (.35, .10, 1))], [CA, GR, BI, TE]), 5, pitt('pelle_mostro', .78))
cuci(T_, (.10, 0, 1.15), (1, 0, .22), .15); cuci(T_, (0, 0, 1.30), (.35, .10, 1), .15); cuci(T_, (0, -.01, 1.97), (0, .1, 1), .11, .015, .06)
for s in (-1, 1): disco((s * .44, -.02, 1.98), .085, .30, zinco, 'x', 14); disco((s * .60, -.02, 1.98), .15, .10, zinco, 'x', 6); palla((s * .70, -.02, 1.98), (.075,) * 3, gelido, 12)
tubo([(0, .92, .60), (0, 1.35, .30)], [.16, .05], pcuoio, 10); [tubo(curva([(x, .80, .72), (x * 2.2, 1.15, .42), (x * 3.4, 1.50, .16)], 4), [.10, .12, .125, .12, .11, .095, .075, .05, .02], pitt('pelle_mostro', .78) if 0 else m, 8) for x, m in ((-.10, mat('m_gr', GR, .7)), (0, mat('m_gi', GI, .7)), (.10, mat('m_bi', BI, .7)))]
nT = len(CO.objects) # testa: squadrata sopra, due occhi diversi, becco con la graffa, cresta con le lampadine
H_ = fondi([palla((0, -.02, 2.42), (.50, .47, .42), K_, 26), sagoma([(-.45, 2.44), (.45, 2.44), (.47, 2.78), (.40, 2.86), (-.40, 2.86), (-.47, 2.78)], -.42, .40, K_, .10), palla((0, -.36, 2.60), (.40, .14, .10), K_, 18)], .026, spezzoni([((-.07, 0, 0), (1, 0, -.12)), ((0, 0, 2.70), (-.20, .08, 1))], [VE, VE2, NR, NR]), 4, pitt('pelle_mostro', .78))
cuci(H_, (-.06, 0, 2.5), (1, 0, -.12), .12, .014, .062); cuci(H_, (0, 0, 2.70), (-.20, .08, 1), .12, .014, .062)
for s, r_ in ((-1, .125), (1, .165)):
    e = V((s * .215, -.40, 2.47)); palla(e, (r_, r_ * .8, r_), mat('m_sclera', (.95, .96, .80), .3), 18); palla(e + V((0, -r_ * .58, 0)), (r_ * .60, r_ * .32, r_ * .60), occhioM, 14); palla(e + V((0, -r_ * .82, 0)), (r_ * .24, r_ * .16, r_ * .24), nero, 10); tubo([(e.x + r_ * 1.10 * cos(a), e.y - .015, e.z + r_ * 1.10 * sin(a)) for a in [i / 22 * TAU for i in range(22)]], .024, mat('m_gr2', GR2, .7), 6, True)
[palla((s * .36, -.33, 2.24), (.13, .085, .12), guancia, 16) for s in (-1, 1)]
tubo(curva([(0, -.42, 2.42), (0, -.60, 2.36), (0, -.665, 2.22), (0, -.62, 2.08)], 4), [.135, .145, .142, .132, .118, .104, .086, .068, .052, .038, .026, .018, .010], becco, 16); palla((0, -.47, 2.13), (.095, .11, .065), becco, 14); [tubo([(x - .035, -.615, 2.31), (x - .035, -.640, 2.315), (x + .035, -.640, 2.355), (x + .035, -.612, 2.35)], .010, zinco, 5) for x in (-.03, .05)]
[tubo(curva([(-.16 + i * .10, .02 + i * .03, 2.84), (-.22 + i * .13, .06 + i * .06, 3.12 - abs(i - 1) * .04), (-.06 + i * .16, .22 + i * .08, 3.40 - i * .08)], 5), [.045, .06, .072, .078, .078, .072, .062, .05, .036, .02, .008], (giallo, mat('m_brucia', (.07, .05, .05), .9), giallo, mat('m_bi', BI, .7))[i], 8) for i in range(4)]
for s, h in ((-1, .46), (1, .58)): tubo([(s * .33 + .055 * cos(a * 2.6), .05 + .055 * sin(a * 2.6), 2.84 + h * a / 17) for a in range(18)], .016, rame, 6); disco((s * .33, .05, 2.85), .085, .05, zinco, 'z', 12); palla((s * .33, .05, 2.90 + h), (.075, .075, .095), gelido, 12)
perno('testa', (0, 0, 2.02), list(CO.objects)[nT:])
n0 = len(CO.objects); PA = [palla((s * .215, -.405, 2.47), (r_ * 1.09, r_ * .95, r_ * 1.09), mat('m_ve2', VE2, .7), 16) for s, r_ in ((-1, .125), (1, .165))]; perno('palpebre', (0, -.40, 2.47), PA)
for s, n, c1, c2 in ((-1, 'ala_d', GR, GI), (1, 'ala_s', BI, TE)): # braccia tese: maniche di pezze, bende, penne lunghe che pendono
    k = len(CO.objects); m1, m2 = mat('m_' + n, c1, .75), mat('m2_' + n, c2, .75); A = tubo(curva([(s * .42, 0, 1.72), (s * .78, 0, 1.70), (s * 1.18, 0, 1.68), (s * 1.62, 0, 1.70)], 4), [.24, .235, .22, .205, .195, .19, .19, .185, .18, .17, .16, .15, .14], m1, 16); tubo([(s * 1.14, 0, 1.682), (s * 1.70, 0, 1.70)], [.196, .160], m2, 16)
    for x in (1.10,): tubo([(s * x, .205 * cos(a), 1.682 + .205 * sin(a)) for a in [i / 24 * TAU for i in range(24)]], .016, filo_, 5, True); [tubo([(s * (x - .07), .20 * cos(a), 1.682 + .20 * sin(a)), (s * (x - .045), .232 * cos(a), 1.682 + .232 * sin(a)), (s * (x + .045), .228 * cos(a), 1.682 + .228 * sin(a)), (s * (x + .07), .19 * cos(a), 1.682 + .19 * sin(a))], .013, filo_, 5) for a in [i / 9 * TAU for i in range(9)]]
    if s > 0: [tubo([(s * (1.36 + i * .075), .190 * cos(a), 1.69 + .190 * sin(a) + .015 * cos(a * 2 + i)) for a in [q / 18 * TAU for q in range(18)]], .034, mat('m_benda', (.86, .82, .70), .9), 5, True) for i in range(4)]
    for i in range(5): y = -.17 + i * .085; tubo(curva([(s * 1.60, y * .7, 1.70), (s * 1.92, y * 1.25, 1.66 + .03 * (i % 2)), (s * 2.14, y * 1.5, 1.44)], 5), [.075, .095, .105, .108, .105, .098, .086, .068, .046, .024, .008], m2 if i % 2 else m1, 8)
    perno(n, (s * .44, 0, 1.72), list(CO.objects)[k:])
for s, n, c in ((-1, 'gamba_d', TE), (1, 'gamba_s', CA)): k = len(CO.objects); tubo([(s * .30, 0, .58), (s * .31, -.01, .28)], [.20, .15], mat('m_' + n, c, .75), 14); piega(sagoma([(s * .31 + x, z) for x, z in ((-.50, -.02), (.24, -.02), (.24, .30), (.02, .42), (-.24, .32), (-.50, .20))], -.21, .21, ferro2, .05), 'Z', 90, (s * .31, 0, 0)); box(s * .31 - .24, s * .31 + .24, -.52, .30, -.10, .02, zinco, .02); [palla((s * .31 + x * .22, y, .10), (.035, .035, .035), ottone, 8) for x in (-1, 1) for y in (-.30, 0, .18)]; perno(n, (s * .30, 0, .56), list(CO.objects)[k:])
# ================= LA DOTTORESSA =================
def camice2(ciuffo):
    ta = mat('lab_tasca', (.80, .83, .88), .7); tubo([(0, 0, z) for z in (.26, .45, .70, .95, 1.18, 1.36)], [.60, .56, .505, .475, .425, .34], camiceM, 34); tubo([(0, -.02, 1.31), (0, -.02, 1.44)], [.355, .285], camiceM, 30); [tubo([(s * .04, -.592, .28), (s * .035, -.500, .72), (s * .055, -.468, 1.02), (s * .16, -.372, 1.30)], [.016] * 4, ta, 6) for s in (-1, 1)]
    for s in (-1, 1): sagoma([(s * .02, 1.00), (s * .235, 1.36), (s * .06, 1.41)][::s], -.482, -.40, camiceM, .012); box(*sorted((s * .16, s * .42)), -.570, -.49, .50, .72, ta, .015)
    palla((0, -.395, 1.17), (.10, .06, .17), mat('lab_maglia', (.10, .42, .50), .8), 14); [palla((0, -.592 + i * .034, .34 + i * .15), (.024, .016, .024), nero, 8) for i in range(4)]; box(.16, .37, -.500, -.44, .92, 1.10, ta, .01); [box(.18 + i * .055, .212 + i * .055, -.515, -.475, 1.0, 1.21, (rosso, verdel, ambra2)[i], .005) for i in range(3)]
    tubo(curva([(-.20, -.26, 1.40), (-.24, -.42, 1.20), (-.10, -.50, 1.00), (.03, -.50, .95), (.14, -.49, 1.02), (.24, -.42, 1.22), (.20, -.26, 1.40)], 5), .022, nero, 7); disco((.03, -.515, .925), .062, .035, zinco, 'y', 16) # stetoscopio
    tubo([(.330 * cos(a), -.02 + .318 * sin(a), 1.83) for a in [i / 28 * TAU for i in range(28)]], .034, nero, 6, True)
    for s in (-1, 1): disco((s * .135, -.31, 1.865), .125, .12, ottone, 'y', 20); disco((s * .135, -.352, 1.865), .100, .06, ambra2, 'y', 18)
    for o, (a, b) in zip(ciuffo, ((-24, 10), (20, 4), (-8, -14), (34, -18), (-38, -6))): piega(o, 'Y', a, (0, .08, 1.88)); piega(o, 'X', b, (0, .08, 1.88))
    for s, n in ((-1, 'ala_d'), (1, 'ala_s')): # maniche larghe e guanti viola
        for o in [tubo([(s * .36, .01, 1.24), (s * .60, .02, 1.235), (s * .84, .03, 1.20)], [.150, .160, .175], camiceM, 18), tubo([(s * .82, .03, 1.203), (s * .88, .03, 1.195)], [.182, .182], ta, 18), palla((s * .95, .02, 1.19), (.115, .10, .115), guantoM, 14)] + [tubo(curva([(s * .98, y, 1.19), (s * 1.10, y * 1.5, 1.19 + .02 * abs(i - 1)), (s * 1.20, y * 1.7, 1.15)], 4), [.045, .046, .045, .043, .040, .036, .030, .022, .012], guantoM, 8) for i, y in enumerate((-.055, .015, .085))]: o['pezzo'] = n
calopsita('lab_prof', piuma, chiaro, camice2); CO['triangoli'] = 6800
for o in list(CO.objects): # le penne delle ali restano dentro la manica
    if o.get('pezzo') in ('ala_s', 'ala_d') and o.type == 'MESH' and o.data.materials and o.data.materials[0].name in ('bianco', 'piuma'): bpy.data.objects.remove(o)
# ================= IL LETTINO =================
nuova('lab_tavolo', 3400); IN = 24; G = lambda *a: [piega(o, 'X', -IN, (0, .9, .3)) for o in a]
G(box(-1.75, 1.75, .60, .95, .25, 5.5, zinco, .08), box(-1.5, 1.5, .52, .62, .5, 5.2, mat('lab_pelle_v', (.10, .20, .19), .5, 0, .3), .08), *[box(s * 1.80 - .10, s * 1.80 + .10, .50, 1.0, .2, 5.6, ferro2, .04) for s in (-1, 1)], *[box(s * 1.80 - .115, s * 1.80 + .115, .46, .52, .4 + i * .62, .72 + i * .62, giallov if i % 2 else nero, .01) for s in (-1, 1) for i in range(8)])
G(*[tubo(curva([(s * 1.7, .45, z), (s * 1.95, .30, z - .10), (s * 2.15, .42, z - .55), (s * 2.0, .35, z - .95)], 4), .10, pcuoio, 6) for s in (-1, 1) for z in (1.6, 3.0)], *[box(s * 1.92 - .09, s * 1.92 + .09, .22, .34, z - .20, z + .02, ottone, .02) for s in (-1, 1) for z in (1.55, 2.95)])
A_ = [tubo([(1.35 * cos(a), .55, 5.55 + 1.35 * sin(a)) for a in [i / 24 * pi for i in range(25)]], .11, rame, 10)] + [tubo([(1.35 * cos(a), .52, 5.55 + 1.35 * sin(a)), (.86 * cos(a), .35, 5.55 + .86 * sin(a))], [.07, .02], zinco, 8) for a in [(i + .5) / 6 * pi for i in range(6)]] + [palla((1.35 * cos(a), .55, 5.55 + 1.35 * sin(a)), (.19,) * 3, gelido, 12) for a in (0, pi / 2, pi)]; G(*A_)
disco((0, 1.1, .20), 1.55, .40, ferro2, 'z', 28); tubo([(0, 1.6, .3), (0, 1.75, 2.0)], [.42, .30], ferro2, 16); [disco((s * .55, 1.65, 1.35), .62, .22, ottone, 'x', 22) for s in (-1, 1)]; [piega(box(s * .55 - .10, s * .55 + .10, 1.56, 1.74, 1.88, 2.10, ottone, .02), 'X', i * 30, (0, 1.65, 1.35)) for s in (-1, 1) for i in range(12)]
# ================= LA PEDANA CHE VOLA (corre davanti al kart, dentro la galleria) =================
nuova('lab_pedana', 8200); H = 6.6; LM = 11.6; box(-LM, LM, -3.4, 3.4, H - .38, H, ferro2, .04); [box(-LM, LM, *sorted((s * 3.35, s * 3.75)), H - 1.35, H + .12, acciaio, .06) for s in (-1, 1)]; zebra(-LM, LM, -3.78, H - 1.28, H - .82, 24); box(-LM, LM, -3.86, -3.76, H - .62, H - .46, ciano, .02); box(-LM, LM, -3.86, -3.76, H - .06, H + .06, ambra2, .02)
AR = lambda s, r, z, n=20: [(s * (LM + r * sin(a)), -r * cos(a), z) for a in [i / n * pi for i in range(n + 1)]]
for s in (-1, 1): # le due punte rotonde, le turbine, i serbatoi
    disco((s * LM, 0, H - .62), 3.72, 1.42, acciaio, 'z', 44); disco((s * LM, 0, H + .02), 3.30, .20, ferro2, 'z', 40); tubo(AR(s, 3.78, H - .54), .09, ciano, 6); tubo(AR(s, 3.78, H), .07, ambra2, 6)
    cx = s * 8.3; tubo([(cx + 2.45 * cos(a), 2.45 * sin(a), H - 2.05) for a in [i / 36 * TAU for i in range(36)]], .46, scuro, 12, True); tubo([(cx + 2.45 * cos(a), 2.45 * sin(a), H - 2.48) for a in [i / 36 * TAU for i in range(36)]], .13, ciano, 6, True); tubo([(cx + 2.93 * cos(a), 2.93 * sin(a), H - 2.0) for a in [i / 36 * TAU for i in range(36)]], .07, giallov, 6, True)
    disco((cx, 0, H - 1.95), 2.15, .10, ciano, 'z', 32); palla((cx, 0, H - 2.15), (.62, .62, .5), acciaio, 18); [piega(box(cx + .4, cx + 2.2, -.16, .16, H - 2.20, H - 2.12, scuro, .02), 'Z', i * 60, (cx, 0, 0)) for i in range(6)]; [tubo([(cx + 2.45 * cos(a), 2.45 * sin(a), H - 1.9), (cx + 1.9 * cos(a), 1.9 * sin(a), H - .4)], .13, acciaio, 8) for a in (.785, 2.356, 3.927, 5.498)]
    [tubo([(s * (8.6 + i * 2.4), -3.2, H), (s * (8.6 + i * 2.4), -3.2, H + 1.6)], .08, acciaio, 6) for i in range(3)]; [tubo([(s * 8.6, -3.2, H + z), (s * 13.4, -3.2, H + z)], .07, giallov if z > 1.2 else acciaio, 6) for z in (.85, 1.6)]
    vs = mat('lab_verde_serb', (.10, .30, .22), .3, .3, .5); disco((s * 12.2, .5, H + 1.5), 1.45, 3.0, vs, 'z', 24); palla((s * 12.2, .5, H + 3.0), (1.45, 1.45, .95), vs, 22); [tubo([(s * 12.2 + 1.5 * cos(a), .5 + 1.5 * sin(a), H + z) for a in [i / 24 * TAU for i in range(24)]], .08, rame, 6, True) for z in (.7, 2.4)]; disco((s * 12.2, -1.02, H + 1.6), .48, .14, panna, 'y', 20); tubo([(s * 12.2, -1.12, H + 1.6), (s * 12.2 + .27, -1.12, H + 1.9)], .04, rossol, 5)
    tubo(curva([(s * 11.0, 1.2, H + 2.7), (s * 9.4, 1.9, H + 3.8), (s * 7.0, 2.2, H + 2.4), (s * 4.6, 2.3, H + .8), (s * 2.4, 2.2, H + .4)], 5), .15, rame, 7); tubo(curva([(s * 10.8, .6, H + .7), (s * 9.6, .2, H + .3), (s * 8.4, .9, H + 1.2), (s * 7.2, 1.3, H + .4)], 5), .17, nero, 7); [tubo([(s * 5.6, -3.7, H - 1.3), (s * 5.6, -3.92, H - 1.9)], .05, zinco, 5)]
box(-5.2, 5.2, -1.3, 1.3, H - 1.5, H - .38, scuro, .25); [tubo([(-5.2, y, H - 1.2), (5.2, y, H - 1.2)], .18, m, 8) for y, m in ((-1.6, rame), (1.6, zinco))]
# il quadro con la leva (x negativa: a sinistra di chi arriva) e lo schermo del cuore
box(-9.3, -6.5, .5, 2.3, H, H + 3.0, scuro, .12); box(-9.05, -6.75, .34, .54, H + .5, H + 2.75, panna, .05); [disco((-8.6 + i * .70, .28, H + 2.35), .21, .12, (rossol, verdel, ambra2)[i], 'y', 14) for i in range(3)]; [box(-8.75 + i * .34, -8.53 + i * .34, .24, .38, H + .75, H + 1.0 + .20 * ((i * 5) % 4), ciano, .01) for i in range(6)]
perno('leva', (-6.2, 1.2, H + 1.8), [tubo([(-6.2, 1.2, H + 1.8), (-6.2, .7, H + 3.9)], .12, zinco, 8), palla((-6.2, .66, H + 4.05), (.36,) * 3, rossol, 16)]); disco((-6.35, 1.2, H + 1.8), .58, .36, ottone, 'x', 20)
box(6.0, 10.2, 1.75, 2.25, H + 3.2, H + 6.4, scuro, .14); tubo([(8.1, 2.1, H), (8.1, 2.1, H + 3.3)], .20, acciaio, 8); box(6.25, 9.95, 1.66, 1.78, H + 3.45, H + 6.15, mat('lab_schermo', (.02, .06, .05), .3), .02)
# ================= LE MONGOLFIERE =================
def mongolfiera(id, dis, cesta_c=(.42, .24, .10)): # dis(i, t): colore dello spicchio i all'altezza t (0 bocca, 1 cima)
    nuova(id, 2300); global CO_; CO_ = CO; ns, nv = 24, 20; v, f, col = [], [], []; R0 = 7.4
    prof = lambda t: R0 * (.20 + .80 * sin(min(1, t / .66) * pi / 2) ** 1.25) if t < .66 else R0 * cos((t - .66) / .34 * pi / 2) ** .62
    zz_ = lambda t: 5.2 + 15.4 * (t if t < .66 else .66 + .34 * sin((t - .66) / .34 * pi / 2))
    for i in range(ns):
        for j in range(nv):
            q = [(i, j), (i + .5, j), (i + 1, j), (i + 1, j + 1), (i + .5, j + 1), (i, j + 1)]; b = len(v)
            for a, t in q: tt = t / nv; r = prof(min(tt, .9995)) * (1 + (.045 if a % 1 else 0)); an = a / ns * TAU; v.append((r * cos(an), r * sin(an), zz_(tt)))
            f += [(b, b + 1, b + 4, b + 5), (b + 1, b + 2, b + 3, b + 4)]; col += [dis(i, (j + .5) / nv)] * 6
    m = mesh(v, f); at = m.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', [x for c in col for x in (*c, 1)]); o = ogg(m, pitt('tela', .55), True); tubo([(.20 * R0 * 1.02 * cos(a), .20 * R0 * 1.02 * sin(a), 5.2) for a in [i / 24 * TAU for i in range(24)]], .10, mat('orlo', (.85, .70, .30), .5), 6, True)
    vim, vim2, corda_, fiam = mat('vimini', cesta_c, .85), mat('vimini2', tuple(x * .6 for x in cesta_c), .85), mat('corda_m', (.55, .45, .30), .9), mat('fiamma_m', (1, .55, .12), .4, em=5)
    box(-1.05, 1.05, -1.05, 1.05, 0, .12, vim2, .03); [box(*(sorted((s * 1.0, s * 1.10)) + [-1.1, 1.1] if ax else [-1.1, 1.1] + sorted((s * 1.0, s * 1.10))), .1, 1.35, vim, .02) for s in (-1, 1) for ax in (0, 1)]; [tubo([(-1.12, -1.12, z), (1.12, -1.12, z), (1.12, 1.12, z), (-1.12, 1.12, z)], .075 if z > 1.3 else .05, mat('orlo_c', (.30, .12, .05), .6) if z > 1.3 else vim2, 6, True) for z in (.35, .85, 1.40)]
    [tubo([(sx * 1.05, sy * 1.05, 1.35), (sx * .62, sy * .62, 3.1)], .045, mat('palo_m', (.55, .56, .58), .4, .8), 5) for sx in (-1, 1) for sy in (-1, 1)]; [tubo([(sx * .62, sy * .62, 3.1), (sx * 1.02, sy * 1.02, 5.2)], .025, corda_, 4) for sx in (-1, 1) for sy in (-1, 1)]; box(-.62, .62, -.62, .62, 3.02, 3.16, mat('palo_m', (.55, .56, .58), .4, .8), .02); [disco((x, 0, 3.32), .20, .34, mat('palo_m', (.55, .56, .58), .4, .8), 'z', 10) for x in (-.28, .28)]
    perno('fiamma', (0, 0, 3.45), [tubo([(x, 0, z) for z in (3.45, 3.7, 4.2, 4.9)], [.13, .22, .15, .02], fiam, 8) for x in (-.28, .28)])
    for x, y, s_ in ((-.42, -.72, 1), (.45, -.66, .92)): # due calopsite affacciate alla cesta
        palla((x, y, 1.62 * s_ + .08), (.24, .23, .27), chiaro, 12); palla((x, y + .04, 1.28), (.28, .24, .28), piuma, 12); palla((x, y - .22, 1.62 * s_ + .06), (.055, .09, .07), becco, 8); [(palla((x + s * .15, y - .15, 1.57 * s_ + .06), (.065, .05, .06), guancia, 8), palla((x + s * .11, y - .19, 1.70 * s_ + .08), (.035, .03, .04), nero, 6)) for s in (-1, 1)]; [tubo(curva([(x, y + .02 + i * .04, 1.84 * s_ + .10), (x, y + .07 + i * .07, 2.02 * s_ + .10), (x, y + .20 + i * .08, 2.14 * s_ + .08)], 3), [.03, .036, .036, .032, .024, .014, .004], giallo, 6) for i in range(3)]; tubo(curva([(x + .22, y, 1.36), (x + .42, y - .10, 1.62), (x + .50, y - .12, 1.92)], 3), [.07, .085, .08, .07, .05, .03, .01], piuma, 7)
ro, ar, gi, cr, bl, az, vi, te, ma, rs = (.62, .025, .03), (.90, .24, .02), (.98, .62, .04), (.93, .86, .70), (.02, .07, .34), (.05, .42, .72), (.24, .05, .40), (.01, .36, .32), (.20, .06, .03), (.90, .22, .38)
mongolfiera('mongolfiera_a', lambda i, t: ((ro, ar, gi, cr, az, bl)[int((i + t * 14) // 2) % 6])) # spirale arcobaleno
mongolfiera('mongolfiera_b', lambda i, t: cr if t < .16 or t > .93 else ((ro, cr)[(i // 2) % 2] if t > .66 else (bl if abs((t - .40) * 14 - abs((i % 6) - 2.5) * 1.5 + 2) < 1.25 else (az if t < .40 else gi)))) # zig zag
mongolfiera('mongolfiera_c', lambda i, t: ma if t < .10 else (vi if t < .24 else (rs if t < .42 else (ar if t < .60 else (gi if t < .80 else cr)))) if i % 2 else (vi if t < .16 else (rs if t < .32 else (ar if t < .50 else (gi if t < .70 else cr))))) # tramonto
def faccia(i, t): # una calopsita: testa chiara, guance arancioni, occhi, becco (davanti: spicchio 18)
    return (.36, .37, .42) if t < .20 else ((.97, .80, .34) if t > .74 else (.95, .90, .72))
mongolfiera('mongolfiera_d', faccia)
def sulla_tela(ang, t, s, m, fuori=0., seg=18): # un pezzo appoggiato alla tela, girato verso l'esterno
    r = 7.4 * (.20 + .80 * sin(min(1, t / .66) * pi / 2) ** 1.25); z = 5.2 + 15.4 * t; o = palla((0, 0, 0), s, m, seg); o.data.transform(Matrix.Translation((0, -(r + fuori), z)) @ Matrix.Rotation(math.radians(-14), 4, 'X')); piega(o, 'Z', ang); return o
for s in (-1, 1): sulla_tela(s * 24, .56, (.78, .30, .95), nero); sulla_tela(s * 22.4, .592, (.24, .14, .28), bianco, .26, 10); sulla_tela(s * 44, .42, (1.35, .32, 1.25), guancia)
sulla_tela(0, .47, (.95, 1.5, 1.05), becco, -.1); sulla_tela(0, .41, (.55, 1.0, .85), becco, .55, 14)
[tubo(curva([(-.5 + i * .5, .6, 20.3), (-.8 + i * .8, .8, 22.4 - abs(i - 1) * .2), (-.2 + i * .8, 2.4, 24.0 - i * .5)], 5), [.35, .48, .56, .60, .60, .55, .48, .38, .26, .13, .04], giallo, 8) for i in range(3)]
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/laboratorio_due.blend', compress=True); print('RISULTATO modelli', len(TUTTE)); sys.stdout.flush()
if 'subito' in sys.argv: sys.exit()
IDS = 'lab_mostro lab_prof lab_tavolo lab_pedana mongolfiera_a mongolfiera_b mongolfiera_c mongolfiera_d'.split(); per = 4
for i, id in enumerate(IDS):
    c_ = bpy.data.collections['modello_ori_' + id]; bpy.context.view_layer.update(); B_ = [o.matrix_world @ V(q) for o in c_.objects if o.type == 'MESH' for q in o.bound_box]; mn = V([min(b[j] for b in B_) for j in range(3)]); mx = V([max(b[j] for b in B_) for j in range(3)]); k = 1.85 / max(mx - mn); ce = (mn + mx) / 2
    M = Matrix.Translation(((i % per) * 2, 0, -(i // per) * 2.05)) @ Matrix.Scale(k, 4) @ Matrix.Rotation(math.radians(-22 if i < 2 else -10), 4, 'Z') @ Matrix.Translation((-ce.x, -ce.y, -mn.z))
    for o in c_.objects: o.matrix_world = M @ o.matrix_world
CO = sc.collection; ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); CO.objects.link(ca); sc.camera = ca; ca.data.type = 'ORTHO'; s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 3.2; s.data.angle = .2; s.rotation_euler = (.85, .35, .2); CO.objects.link(s); wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (.42, .52, .68, 1)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 6; sc.view_settings.view_transform = 'Standard'; r = (len(IDS) - 1) // per + 1; sc.render.resolution_x, sc.render.resolution_y = 1500, int(1500 * (r * 2.05 + .15) / (per * 2 + .2)); ca.data.ortho_scale = per * 2 + .2; ca.rotation_euler = (math.radians(84), 0, 0); ca.location = (per - 1, -40, 4.2 + .95 - (r - 1) * 1.02); sc.render.filepath = W + '/provino_lab2.png'; bpy.ops.render.render(write_still=True); print('RISULTATO foto')
