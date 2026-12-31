"""Visita Roma, seconda mano: la Carbonara Gigante diventa un vero monumento (un tempio rotondo di marmo con le colonne, e il piatto sopra), Cesare Calopsita che ci grattugia
il pecorino, la pappamobile con la calopsita vestita di bianco che saluta, le due guardie a strisce, e le rovine dei fori da mettere lungo tutta la strada.
Usa gli attrezzi e il piatto di pasta.py.   blender --background --python roma_due.py -- cartella_di_questi_script cartella_d_uscita   (poi modelli.py)"""
import sys, os
A_ = sys.argv[sys.argv.index('--') + 1:]; USCITA = A_[1]; SOLO = os.environ.get("SOLO", "").split()  # per rifarne solo qualcuno: SOLO="cesare guardia"
P_ = open(A_[0] + '/pasta.py', encoding='utf-8').read(); exec(P_[:P_.index("# ================= IL RIGATONE")])
def nuova(n, tri=99999): global CO; CO = bpy.data.collections.new('modello_roma_' + n); CO['triangoli'] = tri; sc.collection.children.link(CO); TUTTE.append(CO)
marmo_, traver, bronzo, oro_, stoff, liscio_ = tinto('marmo_', 'marmo', .72), tinto('traver', 'pietra', .84), tinto('bronzo', 'liscia', .4), tinto('oro_', 'lucido', .28), stoffa, tinto('liscio_', 'liscia', .5)
MA, MC, TV, TS, ORO, BRO = lin('#f4ecdc'), lin('#d9cbb2'), lin('#dcc9a4'), lin('#b89c70'), lin('#e9b44a'), lin('#5b4a30')
def vena(c1, c2, f=.8, s=0): return lambda r, z, b: mesc(c1, c2, np.array(np.clip(.32 + .42 * float(rum(np.array([[r * math.cos(b), r * math.sin(b), z * 1.6]]), f, s)[0]), 0, 1)))
def colonna_(x, y, z0, h, r, m=marmo_, C=None, n=14, rotta=0, cap=True): # base, fusto rastremato con le scanalature, capitello svasato con l'abaco
    C = C or vena(MA, MC, .9); pr = [(r * 1.42, 0), (r * 1.42, r * .30), (r * 1.18, r * .42), (r * 1.30, r * .62), (r * 1.02, r * .80)]; H = h if rotta else h - r * 2.3; k = 7
    pr += [(r * (1.0 - .14 * (i / k) ** 1.6), r * .85 + (H - r * .85) * i / k) for i in range(k + 1)]
    if rotta: pr += [(r * .55, H + r * .25 * rotta), (0, H + r * .1)]
    elif cap: pr += [(r * .92, H + .02), (r * .84, H + r * .10), (r * 1.02, H + r * .55), (r * .98, H + r * .75), (r * 1.22, H + r * 1.25), (r * 1.18, H + r * 1.45), (r * 1.46, H + r * 1.95)]
    o = tornio([(q[0], z0 + q[1]) for q in pr], m, C, x, y, n); L = [o]
    if cap and not rotta: L.append(box(x - r * 1.42, x + r * 1.42, y - r * 1.42, y + r * 1.42, z0 + h - r * .36, z0 + h, m)); vernicia(L[-1], C)
    return L
def vernicia(o, C): # il colore, punto per punto, a un pezzo fatto con box o palla
    me = o.data; a = me.color_attributes.get('Col') or me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); c = np.array([C(math.hypot(v.co.x, v.co.y), v.co.z, math.atan2(v.co.y, v.co.x)) if callable(C) else C for v in me.vertices]); a.data.foreach_set('color', np.concatenate([np.clip(c, 0, 1), np.ones((len(c), 1))], 1).ravel()); return o
bx = lambda x0, x1, y0, y1, z0, z1, m, C, b=.06: vernicia(box(x0, x1, y0, y1, z0, z1, m, b), C)
# ================= LA CARBONARA GIGANTE, monumento: x = 16 e' il centro, y = 0 il piano; davanti verso -x =================
SU = 2.05 # di quanto sale il piatto
def tempio():
    X = 16.; n = 96; T = vena(TV, TS, .5); M = vena(MA, MC, .55, 2)
    tornio([(15.4, 0), (15.4, .42), (14.8, .44), (14.8, .86), (14.2, .88), (14.2, 1.3), (9.2, 1.3)], traver, T, X, 0, n)
    pr = [(9.5, 1.3), (9.95, 1.32), (9.95, 1.72), (9.62, 1.86)]
    for k in range(5): z = 1.9 + k * .82; pr += [(9.50, z), (9.62, z + .05), (9.62, z + .76), (9.50, z + .81)]
    tornio(pr + [(9.62, 6.05), (9.62, 6.3)], marmo_, vena(lin('#e6d6b8'), lin('#c3a97e'), .7, 5), X, 0, n)
    for i in range(20):
        a = pi + (i + .5) * 2 * pi / 20; colonna_(X + 12.35 * cos(a), 12.35 * sin(a), 1.3, 4.85, .56)
        if i % 2 == 0: # fra una colonna e l'altra, nel muro: nicchie scure con una calopsita di bronzo dorato
            b = pi + i * 2 * pi / 20; q = Matrix.Translation((X, 0, 0)) @ Matrix.Rotation(b, 4, 'Z'); L = [vernicia(palla((9.62, 0, 3.4), (.20, .95, 1.75), bronzo, 14), lin('#4a3a26')), vernicia(palla((9.95, 0, 2.75), (.36, .40, .62), oro_, 12), ORO), vernicia(palla((9.98, 0, 3.52), (.30, .30, .31), oro_, 12), ORO), vernicia(palla((9.90, 0, 3.92), (.08, .09, .30), oro_, 8), ORO), vernicia(palla((10.28, 0, 3.44), (.10, .07, .09), oro_, 8), ORO * .8), vernicia(palla((9.9, 0, 2.05), (.5, .62, .14), marmo_, 12), MA)]
            for o in L: o.data.transform(q)
    tornio([(9.5, 6.12), (12.0, 6.12), (13.02, 6.12), (13.02, 6.44), (13.14, 6.46), (13.14, 6.80), (12.96, 6.84), (12.96, 7.78), (13.2, 7.84), (13.3, 8.02), (13.95, 8.10), (14.0, 8.42), (13.7, 8.52), (11.6, 8.54), (9.0, 8.54)], marmo_, M, X, 0, n)
    for i in range(80): a = (i + .5) * 2 * pi / 80; q = Matrix.Translation((X, 0, 0)) @ Matrix.Rotation(a, 4, 'Z'); o = bx(13.1, 13.62, -.17, .17, 7.80, 8.06, marmo_, MA, .02); o.data.transform(q) # i dentelli sotto la cornice
    for i in range(16): # tutt'attorno al piatto, calopsite di marmo che guardano fuori
        a = pi + (i + .5) * 2 * pi / 16; q = Matrix.Translation((X, 0, 8.5)) @ Matrix.Rotation(a, 4, 'Z'); L = [bx(12.62, 13.38, -.38, .38, 0, .5, marmo_, MA, .05), vernicia(palla((13.0, 0, 1.05), (.32, .36, .60), marmo_, 12), MA), vernicia(palla((13.06, 0, 1.80), (.27, .26, .28), marmo_, 12), MA), vernicia(palla((13.30, 0, 1.73), (.09, .06, .08), marmo_, 6), MC), vernicia(tubo(curva([(13.02, 0, 2.0), (12.96, 0, 2.3), (12.80, 0, 2.52)], 3), [.10, .11, .10, .08, .06, .04, .02][:7], marmo_, 6), MA), vernicia(tubo([(12.75, 0, .95), (12.45, 0, .45)], [.20, .07], marmo_, 6), MA)]
        for o in L: o.data.transform(q)
S0_ = P_[P_.index("# ================= LA CARBONARA GIGANTE"):P_.index("# ================= IL MACINAPEPE")]; S0_ = S0_.replace("Matrix.Translation((X0 + 2.4, -1.9, 15.4)) @ Matrix.Rotation(-.30, 4, 'Y') @ Matrix.Rotation(.12, 4, 'X')", "Matrix.Translation((X0 + 2.0, 2.3, 15.2)) @ Matrix.Rotation(-.16, 4, 'Y') @ Matrix.Rotation(-.26, 4, 'X')").replace("nuova('carbonara', 46000)", "nuova('carbonara', 52000)").replace("tovaglia(); blu", "blu").replace("; ombre(1.8, .62)", "")
exec(S0_)
for o in CO.objects:
    if o.type == 'MESH': o.data.transform(Matrix.Translation((0, 0, SU)))
tornio([(0, 0), (7.4, 0), (7.4, .8), (6.9, .85), (6.9, 1.5), (6.2, 1.6), (6.2, 2.0), (5.9, 2.2), (5.9, 8.0), (6.1, 8.1), (6.1, 8.5), (6.7, 8.7), (6.7, 9.0), (6.0, 9.1), (6.0, 10.0), (6.6, 10.15), (6.6, 10.5), (0, 10.5)], marmo_, vena(MA, MC, .5, 3), 23, -11, 64)
tempio(); ombre(2.2, .70)
# ================= CESARE CALOPSITA: tunica, toga con l'orlo di porpora, corona d'alloro; il pecorino va su e giu' sulla grattugia =================
veste_ = tinto("veste_", "liscia", .82); gira_ = lambda F: [tuple(f)[::-1] for f in F]  # la stoffa si vede da un lato solo
def cesare_(ciuffo):
    lana, porpora = lin('#fbf5e8'), lin('#7d1534')
    w, z = np.meshgrid(np.arange(64) / 64 * 2 * pi, np.linspace(0, 1, 20), indexing='ij'); zz = 1.36 - 1.34 * z; r = .27 + .24 * S01(0, .35, z) + .07 * z; pie = np.cos(w * 13 + 1.5 * np.sin(w * 2)) * .030 * S01(.15, 1, z) + .012 * np.cos(w * 29) * z
    P = np.stack([(r + pie) * np.sin(w), -(r + pie) * np.cos(w) * .94, zz], -1); C = mesc(lana, lana * .80, .5 - .5 * np.cos(w * 13 + 1.5 * np.sin(w * 2) + pi) * S01(.1, .9, z)); C = mesc(C, porpora, S01(.905, .915, z)); maglia(P.reshape(-1, 3), gira_(rete(P, True, False)), C.reshape(-1, 3), veste_, False)
    for k in range(6): # la toga: dalla spalla sinistra, di traverso sul petto, fino al fianco destro e dietro
        P = []; n = 26
        for i in range(n + 1): t = i / n; a = -1.95 + 3.9 * t; q = .43 + .02 * k * .6; q += .035 * (k == 5); P.append((-(q + .02) * math.sin(a), -(q + .015) * math.cos(a) * .95, 1.36 - .070 * k - .62 * t - .10 * math.sin(t * pi) + .012 * math.sin(k * 2 + t * 9)))
        fili([(P, [.052 * (.55 + .45 * math.sin(pi * min(1, .12 + i / n))) for i in range(n + 1)])], lambda i, t, p, k=k: porpora if k == 5 else lana * (.94 + .06 * (k % 2)), veste_, 6, 1.0, .75)
    P = [(-.02 * i + .30, -.02 + .03 * math.sin(i), 1.44 - .006 * i * i) for i in range(8)]; fili([(P, [.09, .10, .10, .09, .08, .07, .06, .05])], lambda i, t, p: lana, veste_, 8)
    for s in (-1, 1):
        for i in range(13): # l'alloro
            a = s * (.32 + i * .21); r = .325; p = V((r * math.sin(a), -r * math.cos(a) * .98 - .01, 1.80 + .05 * (1 - math.cos(a)) * .5)); o = palla((0, 0, 0), (.030, .012, .085), oro_, 8); vernicia(o, ORO * (1.0 if i % 2 else .82)); o.data.transform(Matrix.Translation(p) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Rotation(s * 1.15, 4, 'Y') @ Matrix.Rotation(-.55 if i % 2 else .1, 4, 'X'))
    tubo([(.322 * math.sin(i / 30 * TAU), -.322 * math.cos(i / 30 * TAU) * .98 - .01, 1.80 + .025 * (1 - math.cos(i / 30 * TAU))) for i in range(30)], .012, mat('oro_filo', (.80, .55, .20), .3, 1), 5, True)
    for o in ciuffo: piega(o, 'X', -20, (0, .06, 1.88))
def cesare():
    global nuova; vecchia = nuova; nuova = lambda n, tri: vecchia('cesare', 9000)
    try: calopsita('cesare', mat('c_piuma', (.44, .45, .50), .75), mat('c_faccia', (.98, .84, .36), .75), cesare_)
    finally: nuova = vecchia
    for o in [o for o in CO.objects if o.get('pezzo', '').startswith(('ala_', 'gamba_'))]: bpy.data.objects.remove(o)
    for o in [o for o in CO.objects if o.type == 'EMPTY']: bpy.data.objects.remove(o)
    pi_ = mat('c_piuma', (.44, .45, .50), .75); bi_ = bianco; fc = mat('c_faccia', (.98, .84, .36), .75)
    for o in CO.objects:
        if o.type == 'MESH' and o.data.materials and o.data.materials[0] == chiaro: o.data.materials[0] = fc
    for o in CO.objects: # il becco della calopsita e' corto
        if o.type == "MESH" and o.data.materials and o.data.materials[0] == becco: o.data.transform(Matrix.Translation((0, -.27, 1.60)) @ Matrix.Diagonal((.78, .74, .78, 1)) @ Matrix.Translation((0, .27, -1.60)))
    def ala(s, mano): # un'ala-braccio: dalla spalla alla mano, con le remiganti che pendono come una manica
        a, b = V((s * .33, -.04, 1.22)), V(mano); L = [tubo(curva([a, a.lerp(b, .45) + V((s * .10, 0, -.10)), b], 6), [.10, .105, .11, .11, .105, .10, .095, .09, .085, .08, .075, .07, .06], pi_, 12), palla(b, (.085, .085, .085), pi_, 14)]
        for i in range(7): t = .18 + i * .115; p = a.lerp(b, t) + V((s * .06, 0, -.10)); l = .30 - .018 * i; L.append(tubo(curva([p, p + V((s * .05, .03, -l * .55)), p + V((s * .03, .09, -l))], 4), [.040, .050, .054, .052, .046, .038, .028, .016, .006], bi_ if i in (2, 3, 4) else pi_, 7))
        return L
    # la mano sinistra tiene la grattugia, ferma e un po' inclinata; la destra il pecorino, che corre avanti e indietro
    gx, gy, gz = .20, -.98, 1.30; ala(1, (gx + .06, gy + .10, gz + .30)); g4 = [(-.17, -.05, -.34), (.17, -.05, -.34), (.17, .05, -.34), (-.17, .05, -.34), (-.13, -.035, .30), (.13, -.035, .30), (.13, .035, .30), (-.13, .035, .30)]; G_ = [maglia(g4, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], lin('#c4c9d1'), metallo)]
    for i in range(5):
        for j in range(8): G_.append(palla((-.12 + .06 * (i + (j % 2) * .5), -.052, -.28 + .068 * j), (.015, .012, .010), mat('posata2', (.80, .82, .86), .16, 1), 6))
    G_.append(tubo(curva([(-.11, 0, .30), (-.09, 0, .42), (.09, 0, .42), (.11, 0, .30)], 4), .026, mat('manico2', (.25, .10, .04), .4, 0, .5), 8))
    for o in G_: o.data.transform(Matrix.Translation((gx, gy, gz)) @ Matrix.Rotation(-.35, 4, 'Y') @ Matrix.Rotation(-.30, 4, 'X'))
    k0 = set(CO.objects); ala(-1, (gx - .16, gy - .16, gz + .02)); forma = pietra_((gx - .02, gy - .19, gz + .02), (.23, .13, .19), (.15, .1, .1), lambda q: mesc(lin('#fbe9b4'), lin('#2a1a10'), S01(.80, .93, np.abs(q[:, 2])) * 1.0), cibo, .34, 12, 18, .03); pezzo('braccio', (-.33, -.04, 1.22), [o for o in CO.objects if o not in k0 and o.type == 'MESH'])
    ombre(.35, .6)
if not SOLO or 'cesare' in SOLO: cesare()
# ================= LA PAPPAMOBILE: una piccola auto bianca col tettuccio di vetro; davanti verso -y =================
def pappamobile():
    nuova('pappamobile', 9000); bi, gi = lin('#fbf8f0'), lin('#f3c33c'); ver = tinto('bianca', 'lucido', .22, 1)
    pf = [(-2.55, .62, .30), (-2.50, .92, .62), (-2.20, 1.02, .82), (-1.40, 1.06, .98), (-.70, 1.08, 1.12), (.4, 1.10, 1.14), (1.6, 1.10, 1.12), (2.30, 1.04, .98), (2.55, .92, .70), (2.60, .70, .40)]; n = 30; a = np.arange(n) / n * 2 * pi; g = lambda x, e: np.sign(x) * np.abs(x) ** e
    P = np.array([[(g(math.cos(t), .5) * w, y, .34 + h * (.5 + .5 * g(math.sin(t), .6)) * 1.0) for t in a] for y, w, h in pf]); C = np.where((np.abs(P[..., 2] - .80) < .05)[..., None], ORO, bi); maglia(P.reshape(-1, 3), rete(P, False, True), C.reshape(-1, 3), ver)
    for y in (-1.55, 1.55): # ruote con la fascia bianca, parafanghi
        for s in (-1, 1): o = tornio([(0, -.14), (.24, -.15), (.26, -.13), (.36, -.13), (.47, -.10), (.48, .10), (.36, .13), (.26, .13), (.24, .15), (0, .14)], liscio_, lambda r, z, b: lin('#141414') if r > .36 else bi if r > .26 else ORO, 0, 0, 24); o.data.transform(Matrix.Translation((s * 1.02, y, .48)) @ Matrix.Rotation(pi / 2, 4, 'Y')); o = tubo([(s * 1.03, y + .60 * math.cos(t), .48 + .60 * math.sin(t)) for t in np.linspace(.05, pi - .05, 12)], .075, mat('parafango', (.93, .91, .86), .3, 0, .6), 8)
    for s in (-1, 1): vernicia(palla((s * .70, -2.42, .86), (.17, .12, .17), oro_, 14), ORO); palla((s * .70, -2.50, .86), (.13, .08, .13), mat('faro', (1, .93, .75), .2, em=1.4), 12); vernicia(palla((s * .82, 2.52, .82), (.09, .06, .12), liscio_, 10), lin('#c8201c'))
    tubo([(-.95, -2.62, .50), (0, -2.74, .50), (.95, -2.62, .50)], .06, mat('cromo2', (.85, .86, .88), .15, 1), 8); tubo([(-.95, 2.66, .50), (0, 2.72, .50), (.95, 2.66, .50)], .06, mat('cromo2', (.85, .86, .88), .15, 1), 8)
    bx(-.98, .98, .05, 2.25, 1.44, 1.56, ver, bi, .04); k0 = set(CO.objects); bx(-.62, .62, 1.20, 1.90, 1.56, 2.15, stoff, lin('#a3142a'), .08); bx(-.62, .62, 1.78, 1.98, 1.56, 3.0, stoff, lin('#a3142a'), .08); [vernicia(palla((s * .62, 1.88, 3.02), (.10, .10, .12), oro_, 10), ORO) for s in (-1, 1)] # la poltrona rossa
    gira = [o for o in CO.objects if o not in k0]
    ve = velo('vetro_p', (.80, .92, 1.0), .16, .04); bx_ = lambda *q: box(*q, ve, .02); bx_(-.96, .96, .08, .11, 1.56, 2.5); bx_(-.99, -.96, .1, 2.2, 1.56, 2.1); bx_(.96, .99, .1, 2.2, 1.56, 2.1) # vetri bassi: chi saluta si vede bene
    [tubo([(s * .97, y, 1.5), (s * .97, y, 4.34)], .035, mat('oro_p', (.80, .55, .20), .25, 1), 8) for s in (-1, 1) for y in (.12, 2.18)]; o = palla((0, 1.15, 4.34), (1.12, 1.22, .24), ver, 26); vernicia(o, lambda r, z, b: ORO if z < 4.32 else bi); [tubo([(1.12 * math.sin(t), 1.15 - 1.22 * math.cos(t), 4.32 - .05 * abs(math.sin(t * 8))) for t in np.arange(64) / 64 * TAU], .035, mat('oro_p', (.80, .55, .20), .25, 1), 5, True)] # il baldacchino
    tubo([(-1.05, -.62, 1.42), (-.86, -.30, 1.95), (.86, -.30, 1.95), (1.05, -.62, 1.42)], .035, mat('oro_p', (.80, .55, .20), .25, 1), 8); bx_(-.86, .86, -.47, -.44, 1.42, 1.93)
    for s in (-1, 1): tubo([(s * .92, -2.0, 1.15), (s * .92, -2.0, 1.95)], .02, mat('oro_p', (.80, .55, .20), .25, 1), 6); P = np.stack(np.meshgrid(np.linspace(0, .62, 7), np.linspace(1.55, 1.93, 5), indexing='ij'), -1); Q = np.stack([s * .92 + .05 * np.sin(P[..., 0] * 9), -2.0 + P[..., 0], P[..., 1]], -1); foglio(Q, .01, np.where((P[..., 0] < .31)[..., None], gi, bi), stoff)
    # chi guida: una guardia con l'elmo
    palla((-.45, -.05, 1.62), (.24, .22, .30), mat('g_blu', (.06, .10, .42), .7), 14); palla((-.45, -.07, 2.02), (.19, .19, .20), chiaro, 14); [palla((-.45 + s * .10, -.21, 2.06), (.028, .024, .034), nero, 8) for s in (-1, 1)]; [palla((-.45 + s * .15, -.15, 1.97), (.05, .05, .055), guancia, 8) for s in (-1, 1)]; palla((-.45, -.27, 1.97), (.05, .07, .06), becco, 8); palla((-.45, -.03, 2.17), (.22, .24, .12), mat('g_elmo', (.62, .64, .70), .25, 1), 14); tubo(curva([(-.45, -.14, 2.28), (-.45, .06, 2.42), (-.45, .28, 2.28)], 4), [.03, .05, .06, .07, .07, .06, .05, .04, .02], mat('g_piuma', (.80, .06, .05), .8), 8)
    # la calopsita vestita di bianco, in piedi davanti alla poltrona: una sta sul volante di dietro, l'altra ala saluta
    k0 = set(CO.objects); X, Y, Z, K = 0, .82, 1.56, .98; av = mat('p_bianca', (.97, .95, .90), .75); fa = mat('p_faccia', (.99, .80, .28), .7); q = lambda x, y, z: (X + x * K, Y + y * K, Z + z * K)
    w, z = np.meshgrid(np.arange(48) / 48 * 2 * pi, np.linspace(0, 1, 12), indexing='ij'); r = .20 + .20 * S01(0, .4, z) + .10 * z + np.cos(w * 11) * .016 * z; Pq = np.stack([X + K * r * np.sin(w), Y - K * r * np.cos(w), Z + K * (1.26 - 1.24 * z)], -1); maglia(Pq.reshape(-1, 3), gira_(rete(Pq, True, False)), mesc(lin('#ffffff'), lin('#e6e2da'), .5 - .5 * np.cos(w * 11 + pi) * z).reshape(-1, 3), veste_, False)
    w, z = np.meshgrid(np.arange(40) / 40 * 2 * pi, np.linspace(0, 1, 6), indexing='ij'); r = .15 + .24 * z; Pq = np.stack([X + K * r * np.sin(w), Y - K * r * np.cos(w) * .95, Z + K * (1.36 - .30 * z ** 1.4)], -1); maglia(Pq.reshape(-1, 3), gira_(rete(Pq, True, False)), np.broadcast_to(lin('#ffffff'), Pq.shape).reshape(-1, 3), veste_, False)
    tubo([q(.405 * math.sin(t), -.385 * math.cos(t), .80) for t in np.arange(30) / 30 * TAU], .035, mat('p_fascia', (.90, .84, .70), .6), 6, True); tubo(curva([q(0, -.33, 1.18), q(.02, -.43, 1.00), q(0, -.42, .92)], 3), .012, mat('oro_p', (.80, .55, .20), .25, 1), 5); palla(q(0, -.425, .90), (.05, .02, .07), mat('oro_p', (.80, .55, .20), .25, 1), 8)
    palla(q(0, -.02, 1.62), (.30 * K, .29 * K, .31 * K), fa, 26); [palla(q(s * .235, -.12, 1.54), (.082, .078, .09), guancia, 14) for s in (-1, 1)]; [palla(q(s * .155, -.232, 1.69), (.045, .038, .054), nero, 12) for s in (-1, 1)]; [palla(q(s * .142, -.266, 1.71), (.013, .010, .015), bianco, 6) for s in (-1, 1)]
    tubo(curva([q(0, -.26, 1.64), q(0, -.33, 1.61), q(0, -.35, 1.55), q(0, -.33, 1.50)], 4), [.056, .060, .058, .053, .047, .040, .033, .026, .020, .015, .011, .008, .004], mat('becco_c', (.62, .40, .28), .45), 12)
    P2 = [(math.sin(t) * .20, math.cos(t)) for t in np.linspace(0, 1.45, 7)]; o = tornio([(.215 * math.sin(t), .10 * math.cos(t)) for t in np.linspace(0, 1.5, 7)] + [(.21, -.03)], stoff, lambda r, z, b: lin('#ffffff'), 0, 0, 28); o.data.transform(Matrix.Translation(q(0, .05, 1.89)) @ Matrix.Rotation(-.22, 4, 'X')); palla(q(0, .07, 2.00), (.018, .018, .03), bianco, 6)
    [tubo(curva([q(x, -.17, 1.88), q(x * 1.6, -.20, 2.06), q(x * 2.2, -.12, 2.20)], 4), [.028, .032, .034, .034, .031, .027, .021, .013, .005], mat('p_ciuffo', (1.0, .84, .32), .6), 7) for x in (-.045, 0, .045)] # il ciuffo spunta davanti allo zucchetto
    tubo(curva([q(-.30, -.05, 1.20), q(-.46, -.18, 1.02), q(-.36, -.40, .98)], 5), [.10, .10, .095, .09, .085, .08, .075, .07, .065, .055, .04], av, 9)
    L = [tubo(curva([q(.30, -.04, 1.20), q(.46, -.10, 1.40), q(.52, -.16, 1.72)], 5), [.10, .10, .095, .09, .085, .08, .075, .07, .065, .06, .05], av, 9)] + [tubo(curva([q(.44 + .02 * i, -.10 - .01 * i, 1.42 + i * .055), q(.56 + .035 * i, -.12, 1.50 + i * .085), q(.64 + .03 * i - .10 * (i / 5) ** 2, -.12, 1.62 + i * .105)], 4), [.036, .042, .045, .044, .040, .034, .026, .016, .006], av, 7) for i in range(6)]; pezzo('saluta', q(.30, -.04, 1.18), L); gira += [o for o in CO.objects if o not in k0]; bpy.context.view_layer.update(); MG = Matrix.Translation((0, 1.12, 0)) @ Matrix.Rotation(pi, 4, 'Z') @ Matrix.Translation((0, -1.12, 0))
    for o in gira:
        if o.type == 'EMPTY': o.location = MG @ o.location
        else: o.data.transform(o.matrix_world.inverted() @ MG @ o.matrix_world)
    ombre(.7, .62)
if not SOLO or 'pappamobile' in SOLO: pappamobile()
# ================= LE GUARDIE: farsetto e calzoni a strisce, elmo con la piuma rossa, alabarda; davanti verso -y =================
def guardia_(ciuffo):
    bl, gi, ro = lin('#1c3f94'), lin('#f0b323'), lin('#c02a22')
    def sacco(r0, r1, z0, z1, gonfio, n, x=0, sy=1): # stoffa a strisce, gonfia
        w, z = np.meshgrid(np.arange(56) / 56 * 2 * pi, np.linspace(0, 1, 9), indexing='ij'); r = r0 + (r1 - r0) * z + gonfio * np.sin(z * pi) + .010 * np.cos(w * n * 2); P = np.stack([x + r * np.sin(w), -r * np.cos(w) * sy, z0 + (z1 - z0) * z], -1); k = np.floor(w / (2 * pi) * n * 2).astype(int) % 4; C = np.where((k % 2 == 0)[..., None], bl, np.where((k == 1)[..., None], gi, ro)); maglia(P.reshape(-1, 3), rete(P, True, False), C.reshape(-1, 3), stoff, False)
    sacco(.36, .30, .66, 1.34, .10, 11); [sacco(.10, .17, .10, .66, .05, 5, s * .16) for s in (-1, 1)]; [sacco(.10, .11, 1.02, 1.36, .055, 5, s * .38) for s in (-1, 1)]
    tubo([(.24 * math.sin(t), -.23 * math.cos(t), 1.37 + .012 * math.sin(t * 12)) for t in np.arange(48) / 48 * TAU], .045, bianco, 6, True); el = mat('g_elmo', (.62, .64, .70), .25, 1); palla((0, .01, 1.86), (.335, .335, .20), el, 20); disco((0, -.01, 1.79), .42, .025, el, 'z', 26)
    tubo(curva([(0, -.26, 1.98), (0, .02, 2.20), (0, .36, 1.98), (0, .44, 1.76)], 5), [.03, .05, .07, .085, .095, .10, .105, .105, .10, .095, .09, .08, .07, .055, .04, .015], mat('g_piuma', (.80, .06, .05), .8), 9)
    for o in ciuffo: bpy.data.objects.remove(o)
    le = mat('asta', (.20, .10, .045), .6); tubo([(-.60, -.20, .0), (-.60, -.20, 2.75)], .026, le, 8); tubo([(-.60, -.20, 2.75), (-.60, -.20, 3.20)], [.04, .004], el, 6); sagoma([(-.60, 2.42), (-.90, 2.32), (-.97, 2.56), (-.90, 2.80), (-.60, 2.70)][::-1], -.212, -.188, el, .008); sagoma([(-.60, 2.50), (-.40, 2.56), (-.60, 2.62)], -.212, -.188, el, .006); palla((-.60, -.20, 1.12), (.07, .07, .07), chiaro, 10); tubo([(-.40, -.02, 1.14), (-.58, -.17, 1.12)], [.075, .055], chiaro, 8)
def guardia():
    global nuova; vecchia = nuova; nuova = lambda n, tri: vecchia('guardia', 5200)
    try: calopsita('guardia', chiaro, chiaro, guardia_)
    finally: nuova = vecchia
    via = [o for o in CO.objects if o.get('pezzo', '').startswith('ala_') or o.type == 'EMPTY' and 'ala_' in o.name]
    for o in via: bpy.data.objects.remove(o)
    ombre(.3, .6)
if not SOLO or 'guardia' in SOLO: guardia()
# ================= LE ROVINE DEI FORI: davanti verso -x, come tutti i monumenti di Roma =================
TR = vena(lin('#efe0c2'), lin('#cdb48a'), .5, 3); TM = vena(lin('#c98a62'), lin('#9c5f42'), .9, 4)
def trabeazione(x, y0, y1, z, m=marmo_, C=None, rotto=0): # architrave, fregio e cornice; rotto = l'ultimo pezzo e' sbrecciato
    C = C or vena(MA, MC, .6); bx(x - .62, x + .62, y0, y1, z, z + .70, m, C, .03); bx(x - .54, x + .54, y0 + .05, y1 - .05 - rotto * .8, z + .70, z + 1.35, m, C, .03); bx(x - .98, x + .98, y0 - .3, y1 + .3 - rotto * 2.6, z + 1.35, z + 1.68, m, C, .05)
    for i in range(int((y1 - y0 - rotto * 2.6) / .55)): bx(x - .80, x - .54, y0 + .1 + i * .55, y0 + .36 + i * .55, z + 1.13, z + 1.35, m, C, .01)
def blocchi(L): # pietre cadute: rocchi di colonna e dadi
    for x, y, r, a, b in L:
        if b: o = bx(-r, r, -r * 1.3, r * 1.3, 0, r * 1.2, traver, TR, .08); o.data.transform(Matrix.Translation((x, y, -.05)) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Rotation(.12, 4, 'X'))
        else: o = tornio([(0, -r * .8), (r, -r * .8), (r * .98, 0), (r * .96, r * .8), (0, r * .85)], marmo_, vena(MA, MC, .9), 0, 0, 14); o.data.transform(Matrix.Translation((x, y, r * .95)) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Rotation(pi / 2, 4, 'Y'))
def rovine():
    # A: tre colonne altissime con il loro pezzo di trabeazione, sul podio a gradoni
    nuova('rovina_a', 5200); bx(1.2, 8.8, -6.2, 6.2, 0, 1.0, traver, TR); bx(1.9, 8.1, -5.4, 5.4, 1.0, 2.0, traver, TR); bx(2.6, 7.4, -4.8, 4.8, 2.0, 2.9, traver, TM); [colonna_(5, y, 2.9, 11.6, .78, n=16) for y in (-3.4, 0, 3.4)]; trabeazione(5, -4.4, 4.4, 14.5, rotto=1); blocchi([(1.0, -7.6, .8, .5, 0), (2.6, 7.8, .7, 1.7, 0), (6.8, 8.4, .8, .3, 1), (.8, 7.2, .45, .8, 1)]); ombre(2.4, .7)
    # B: la fronte di un tempio, sei colonne e il timpano sbrecciato
    nuova('rovina_b', 7600); [bx(k * .55, 13.5, -9.6 + k * .35, 9.6 - k * .35, k * .42, (k + 1) * .42, traver, TR, .03) for k in range(6)]; [colonna_(4.6, -7.5 + i * 3.0, 2.52, 8.6, .66) for i in range(6)]; colonna_(8.2, -7.5, 2.52, 8.6, .66); colonna_(8.2, 7.5, 2.52, 8.6, .66); colonna_(11.8, 7.5, 2.52, 5.2, .66, rotta=1); trabeazione(4.6, -8.5, 8.5, 11.12)
    P = [(4.1, -8.6, 12.8), (4.1, 4.2, 12.8), (4.1, 3.4, 14.6), (4.1, 1.6, 15.0), (4.1, .2, 16.0)]; me = maglia(P + [(5.1, y, z) for _, y, z in P], [(4, 3, 2, 1, 0), (5, 6, 7, 8, 9), (0, 5, 9, 4), (4, 9, 8, 3), (3, 8, 7, 2), (2, 7, 6, 1)], MA * .92, marmo_); o = bx(-.9, .9, 0, 9.4, 0, .42, marmo_, vena(MA, MC, .6), .04); o.data.transform(Matrix.Translation((4.6, -9.0, 12.8)) @ Matrix.Rotation(.355, 4, 'X')); blocchi([(1.4, 11.0, .75, .4, 0), (3.2, -11.2, .8, 1.9, 0), (10.5, 0, .7, .4, 0), (9.5, 3.2, .8, 1.0, 1)]); ombre(2.4, .7)
    # C: un arco di trionfo piu' piccolo
    nuova('rovina_c', 5200); ar = [(math.cos(t) * 2.7, 6.2 + math.sin(t) * 2.7) for t in np.linspace(pi, 0, 15)]; M = vena(MA, MC, .5, 6)
    for s in (-1, 1): bx(.8, 5.2, s * 2.7 if s > 0 else -6.0, 6.0 if s > 0 else -2.7, 0, 9.4, marmo_, M, .05); bx(.4, 5.6, min(s * 2.5, s * 6.3), max(s * 2.5, s * 6.3), 0, 1.2, marmo_, M, .06); [colonna_(.55, s * y, 1.2, 7.8, .40, n=12) for y in (3.15, 5.6)]
    for x, inv in ((.8, 1), (5.2, -1)):
        for i in range(14): q = [(x, ar[i][0], ar[i][1]), (x, ar[i + 1][0], ar[i + 1][1]), (x, ar[i + 1][0], 9.4), (x, ar[i][0], 9.4)]; maglia(q, [(0, 1, 2, 3)[::inv]], MA, marmo_, False)
    P = np.array([[(x, a, b) for a, b in ar] for x in (.8, 5.2)]); maglia(P.reshape(-1, 3), rete(P)[:, ::-1], np.broadcast_to(MC, P.shape).reshape(-1, 3), marmo_, False); bx(.1, 5.9, -6.6, 6.6, 9.0, 9.6, marmo_, M, .06); bx(.7, 5.3, -6.1, 6.1, 9.6, 12.6, marmo_, M, .05); bx(.2, 5.8, -6.5, 6.5, 12.6, 13.1, marmo_, M, .07); bx(.55, .72, -4.2, 4.2, 10.2, 12.0, traver, lin('#e2cfa6'), .02); ombre(2.0, .72)
    # D: una colonna sola con la calopsita d'oro in cima, muretti e pavimento antico
    nuova('rovina_d', 4200); [bx(4 - 2.2 + k * .5, 4 + 2.2 - k * .5, -2.2 + k * .5, 2.2 - k * .5, k * .5, (k + 1) * .5, traver, TR, .04) for k in range(3)]; bx(3.0, 5.0, -1.0, 1.0, 1.5, 3.4, marmo_, vena(MA, MC, .6), .06); colonna_(4, 0, 3.4, 11.2, .74, n=16); bx(3.3, 4.7, -.7, .7, 14.6, 15.1, marmo_, MA, .05); [vernicia(o, ORO) for o in (palla((4, 0, 15.9), (.52, .55, .85), oro_, 16), palla((3.9, 0, 17.0), (.42, .42, .44), oro_, 16), palla((3.46, 0, 16.9), (.16, .11, .15), oro_, 8), tubo(curva([(3.9, 0, 17.35), (4.0, 0, 17.85), (4.3, 0, 18.2)], 4), [.13, .15, .15, .14, .12, .10, .07, .05, .02], oro_, 8))]
    for i in range(7): bx(8.0 + .1 * (i % 2), 9.2, -7 + i * 2.0, -5.05 + i * 2.0, 0, 1.0 + 1.6 * abs(math.sin(i * 1.9)), traver, TM, .08)
    colonna_(7.4, -5.6, 0, 5.4, .55, rotta=1); colonna_(7.4, 5.8, 0, 3.2, .55, rotta=1); blocchi([(1.5, -5.6, .6, .8, 0), (1.9, 5.4, .7, 2.2, 0), (5.6, 6.6, .55, .4, 1)]); ombre(2.2, .7)
if not SOLO or 'rovine' in SOLO: rovine()
# ================= LA PASTA CHE ROTOLA GIU' DAI GRADINI: rigatone, rotella, conchiglia (l'asse e' x, cioe' di traverso alla strada) =================
def nuova_p(n, tri): global CO; CO = bpy.data.collections.new('modello_pasta_' + n); CO['triangoli'] = tri; sc.collection.children.link(CO); TUTTE.append(CO)
AM_, CH_, PA_ = lin('#d9a75e'), lin('#f6e2b2'), lin('#ecd3a0')
def pasta_varia():
    nuova_p('rigatoncino', 1700); n = 132; t = np.arange(n) / n * 2 * pi; zz = [-1.95, -1.90, -1.2, -.4, .4, 1.2, 1.90, 1.95]; pr = [(z, 1) for z in zz] + [(1.96, .5)] + [(z, 0) for z in zz[::-1]] + [(-1.96, .5)]; T_, K = np.meshgrid(t, np.arange(len(pr)), indexing='ij'); X = np.array([p[0] for p in pr])[K]; e = np.array([p[1] for p in pr])[K]
    rg = (.5 + .5 * np.cos(20 * (T_ + .05 * X))) ** .7; r = np.where(e > .9, 1.30 + .13 * rg, np.where(e < .1, 1.02, 1.16)); P = np.stack([X + .10 * np.sin(T_ * 2) * (np.abs(X) > 1.5), r * np.cos(T_), r * np.sin(T_)], -1); C = np.where((e > .9)[..., None], mesc(AM_, CH_, np.clip(.15 + .85 * rg, 0, 1)), np.broadcast_to(PA_, P.shape)); maglia(P.reshape(-1, 3), rete(P, True, True), C.reshape(-1, 3), pasta); ombre(1, .75)
    nuova_p('rotella', 2000)
    def anello(R0, R1, w, k, cr): # un cerchio di pasta: fuori rigato
        n = 120; t = np.arange(n) / n * 2 * pi; pr = [(-w, R0 + .05), (-w * .92, R1 - .06), (-w * .7, R1), (0, R1 + .02), (w * .7, R1), (w * .92, R1 - .06), (w, R0 + .05), (w * .8, R0), (-w * .8, R0)]; T_, K = np.meshgrid(t, np.arange(len(pr)), indexing='ij'); X = np.array([p[0] for p in pr])[K]; R_ = np.array([p[1] for p in pr])[K]; fu = (K >= 1) & (K <= 5); rg = .5 + .5 * np.cos(k * T_); R_ = R_ + np.where(fu, .10 * rg * cr, 0); P = np.stack([X, R_ * np.cos(T_), R_ * np.sin(T_)], -1); C = np.where(fu[..., None], mesc(AM_, CH_, np.clip(.2 + .8 * rg, 0, 1)), np.broadcast_to(PA_, P.shape)); maglia(P.reshape(-1, 3), rete(P, True, True), C.reshape(-1, 3), pasta)
    anello(1.16, 1.44, .78, 30, 1); anello(.20, .44, .70, 8, .4)
    for i in range(6): a = i * pi / 3; q = Matrix.Rotation(a, 4, 'X'); g = np.array([[(x, y, z) for x, z in ((-.62, -.10), (-.62, .10), (.62, .10), (.62, -.10))] for y in (.36, .6, .9, 1.22)]); o = maglia(g.reshape(-1, 3), rete(g, False, True), np.broadcast_to(mesc(AM_, CH_, .55), g.shape).reshape(-1, 3), pasta); o.data.transform(q)
    ombre(1, .8)
    nuova_p('conchiglia', 1900); nu, nv = 56, 64; u = np.linspace(-1, 1, nu); v = np.radians(np.linspace(-122, 122, nv)); U, V_ = np.meshgrid(u, v, indexing='ij'); k = np.sqrt(np.clip(1 - U ** 2, .0, 1)) ** .8; S_ = []
    for es in (1, 0): rg = (.5 + .5 * np.cos(17 * V_ * (1 + .10 * U))) ** .8; rr = (.16 + 1.26 * k) + (.10 * rg if es else -.17); ch = 1 - .34 * S01(.9, 2.2, np.abs(V_)); S_.append(np.stack([U * 2.05, rr * ch * np.sin(V_) * 1.02, rr * np.cos(V_)], -1)); S_.append(mesc(AM_, CH_, np.clip(.15 + .85 * rg, 0, 1)) if es else np.broadcast_to(PA_, V_.shape + (3,)))
    A, B_ = S_[0], S_[2]; P = np.concatenate([A, B_[:, ::-1]], 1); C = np.concatenate([S_[1], S_[3][:, ::-1]], 1); maglia(P.reshape(-1, 3), rete(P, False, True), C.reshape(-1, 3), pasta); ombre(1, .75)
if not SOLO or 'pasta' in SOLO: pasta_varia()
bpy.ops.wm.save_as_mainfile(filepath=USCITA + '/roma_due.blend')
for c in TUTTE: print('MODELLO', c.name, sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in c.objects if o.type == 'MESH'))
