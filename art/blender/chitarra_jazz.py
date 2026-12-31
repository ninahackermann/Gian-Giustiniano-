"""Pista Jazz: la chitarra gigante che prende il posto della strada. Lunga 232 metri: si arriva dalla paletta, si corre sulla tastiera, si passa sopra
la buca (vera, con l'interno acceso e l'etichetta del liutaio) e si riparte dal fondo della cassa. Le corde non sono qui: le fa il gioco, perche'
vibrano (game/chitarra.js). Disegno originale, della liuteria inventata "Piumini & Figli". Usa gli attrezzi di scena_jazz.py.
x = metri lungo la strada, y = verso sinistra, z = in alto; il gioco la stende lungo la strada, con le sue curve e la sua pendenza.
blender --background --python chitarra_jazz.py -- cartella [subito]      (poi modelli.py porta le raccolte modello_* nel gioco)"""
import os, sys
W = sys.argv[sys.argv.index('--') + 1]; QUI = os.path.dirname(os.path.abspath(__file__)); T_ = open(QUI + '/scena_jazz.py', encoding='utf-8').read(); exec(T_[:T_.index("# ---------- auto d'epoca")]); exec(T_[T_.index('def scritta('):T_.index("box(-4.9, 4.9, -.24")])
from mathutils.geometry import delaunay_2d_cdt
from mathutils import Vector as V
pi, TAU, sin, cos, hyp = math.pi, math.tau, math.sin, math.cos, math.hypot
LUN, CAPO, PONTE, BUCA, RB, FINE_T, TAV = 232, 28.5, 193.5, 160, 12.5, 143, 118 # lunghezza, capotasto, ponticello, centro e raggio della buca, fine della tastiera, inizio della cassa
SC = PONTE - CAPO; tasto = lambda n: CAPO + SC * (1 - 2 ** (-n / 12)); mix = lambda a, b, t: tuple(x + (y - x) * t for x, y in zip(a, b)); sst = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(max(0, min(1, (x - a) / (b - a)))); lin = lambda *c: tuple((v / 255 / 12.92 if v < 11 else ((v / 255 + .055) / 1.055) ** 2.4) for v in c)
def colmat(n, r, m=0, coat=0, em=0): # materiale che prende il colore dai vertici
    k = mat(n, (.8, .8, .8), r, m, coat, em); t = k.node_tree
    if not any(q.type == 'VERTEX_COLOR' for q in t.nodes): a = t.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; P = next(q for q in t.nodes if q.type == 'BSDF_PRINCIPLED'); t.links.new(a.outputs[0], P.inputs['Base Color']); em and t.links.new(a.outputs[0], P.inputs['Emission Color'])
    return k
abete, palis, mogano, lucido, oro, perla, dentro = colmat('abete', .30, 0, .8), colmat('palissandro', .42), colmat('mogano', .30, 0, .8), colmat('lucido', .12, 0, 1), colmat('oro_c', .26, .8), colmat('perla', .22, 0, .7), colmat('dentro', .9, 0, 0, 1.2)
def pz(v, f, col, m, parte, liscio=False): # col: un colore, o una funzione (faccia, vertice) -> colore
    me = mesh(v, f); o = ogg(me, m, liscio); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); o['pezzo'] = parte
    for p in me.polygons:
        for l in p.loop_indices: a.data[l].color = (*(col(p.index, me.loops[l].vertex_index) if callable(col) else col), 1)
    return o
def tinto(o, c, parte): # un pezzo fatto con gli attrezzi comuni: colore ai vertici e nome della parte
    me = o.data; a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); [setattr(d, 'color', (*c, 1)) for d in a.data]; o['pezzo'] = parte; return o
nuova('chitarra', 40000)
CREMA, NERO, OROC, PERLA, EBANO, PALIS, MOG = lin(238, 224, 190), lin(20, 17, 19), lin(226, 172, 84), lin(222, 232, 230), lin(44, 38, 44), lin(136, 94, 74), lin(162, 92, 58)
# ---------- il contorno della cassa ----------
G = [(TAV, 11.4), (TAV + .5, 17), (TAV + 3.2, 24.6), (TAV + 9.5, 30.6), (TAV + 18, 33.0), (TAV + 28, 31.0), (TAV + 38, 27.3), (TAV + 45, 26.6), (TAV + 53, 29.2), (TAV + 63, 36.0), (TAV + 74, 41.6), (TAV + 84, 43.2), (TAV + 94, 40.4), (TAV + 103, 33.0), (TAV + 109.5, 22.6), (TAV + 113, 11.0), (TAV + 114, 0)]
M_ = curva([(x, y, 0) for x, y in G], 5); M_ = [(p.x, p.y) for p in M_]; META = [M_[0]]
for p in M_[1:]:
    if hyp(p[0] - META[-1][0], p[1] - META[-1][1]) > 1.7 or p is M_[-1]: META.append(p)
CONT = META[:-1] + [META[-1]] + [(x, -y) for x, y in META[:-1]][::-1]; NCO = len(CONT) # dalla spalla sinistra, giu' fino al fondo, e su dalla parte destra
def segm(p, a, b): d = (b[0] - a[0], b[1] - a[1]); t = max(0, min(1, ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / max(1e-9, d[0] ** 2 + d[1] ** 2))); return hyp(p[0] - a[0] - d[0] * t, p[1] - a[1] - d[1] * t)
bordo = lambda p: min(segm(p, CONT[i], CONT[(i + 1) % NCO]) for i in range(NCO))
def dentro_p(p): c = False; j = NCO - 1; return [c := (not c if (CONT[i][1] > p[1]) != (CONT[j := i - 1][1] > p[1]) and p[0] < (CONT[j][0] - CONT[i][0]) * (p[1] - CONT[i][1]) / (CONT[j][1] - CONT[i][1]) + CONT[i][0] else c) for i in range(NCO)][-1]
def rientro(d): # il contorno spostato verso l'interno di d metri
    o = []
    for i in range(NCO): a, b = CONT[i - 1], CONT[(i + 1) % NCO]; t = V((b[0] - a[0], b[1] - a[1])).normalized(); o.append((CONT[i][0] - t.y * d * -1 * -1 if False else CONT[i][0] + t.y * d, CONT[i][1] - t.x * d))
    return o
q = rientro(.5); 
if not dentro_p(q[NCO // 4]): rientro_ = rientro; rientro = lambda d: rientro_(-d)
F1, F2 = rientro(.62), rientro(.98)
# ---------- la tavola di abete, sfumata dal miele al bruno verso il bordo ----------
MIELE, AMBRA, BRUCIA = lin(255, 206, 128), lin(238, 142, 62), lin(112, 42, 24); sole = lambda d: mix(mix(BRUCIA, AMBRA, sst(.8, 8.5, d)), MIELE, sst(6, 19, d))
RR = 17.2; NC_ = 120; cer = lambda r, n=NC_: [(BUCA + r * cos(TAU * i / n), r * sin(TAU * i / n)) for i in range(n)]; pt = []; ed = []
for L_ in (CONT, F1, F2, cer(RR)): k = len(pt); pt += L_; ed += [(k + i, k + (i + 1) % len(L_)) for i in range(len(L_))]
y = -45; r = 0
while y < 45:
    x = TAV + (r % 2) * 1.6
    while x < LUN:
        if dentro_p((x, y)) and hyp(x - BUCA, y) > RR + 1.6 and bordo((x, y)) > 2.2: pt.append((x, y))
        x += 3.2
    y += 2.8; r += 1
vv, _, ff, *_ = delaunay_2d_cdt([V(p) for p in pt], ed, [], 0, 1e-4); ff = [f for f in ff if (lambda c: dentro_p(c) and hyp(c[0] - BUCA, c[1]) > RR - .05)((sum(vv[i].x for i in f) / 3, sum(vv[i].y for i in f) / 3))]
DB = [bordo((p.x, p.y)) for p in vv]; CB = [sum(DB[i] for i in f) / 3 for f in ff]; su = lambda f: f if (vv[f[1]] - vv[f[0]]).cross(vv[f[2]] - vv[f[0]]) > 0 else f[::-1]; ff = [su(f) for f in ff]
fil = [i for i, c in enumerate(CB) if c < .96]; leg = [i for i, c in enumerate(CB) if c >= .96]; PT = [(p.x, p.y, 0) for p in vv]
pz(PT, [ff[i] for i in leg], lambda f, v: sole(DB[v]), abete, 'abete'); pz(PT, [ff[i] for i in fil], lambda f, v: CREMA if CB[fil[f]] < .5 else NERO, perla, 'perla')
# ---------- la rosetta: fili neri e crema, e un mosaico di piccole penne ----------
AN = [RB, 12.9, 13.25, 13.85, 14.45, 15.05, 15.65, 16.25, 16.6, RR]; TEAL, COR = lin(20, 128, 122), lin(226, 92, 62); BLU, ROS = lin(47, 89, 163), lin(178, 22, 32); MOS2 = [BLU, BLU, CREMA, ROS, ROS, CREMA]; rv = [(x, y, 0) for r in AN for x, y in cer(r)]
pz(rv, [(a * NC_ + i, (a + 1) * NC_ + i, (a + 1) * NC_ + (i + 1) % NC_, a * NC_ + (i + 1) % NC_) for a in range(9) for i in range(NC_)], lambda f, v: (lambda a, i: [NERO, CREMA, *[MOS2[(i + abs(k - 2)) % 6] for k in range(5)], CREMA, NERO][a])(f // NC_, f % NC_), perla, 'perla')
pz([(x, y, z) for z in (0, -.62) for x, y in cer(RB)], [(i, (i + 1) % NC_, NC_ + (i + 1) % NC_, NC_ + i) for i in range(NC_)], lin(226, 176, 112), abete, 'abete')
# ---------- le fasce, e l'interno acceso ----------
def fascia_(P, Z, col, m, parte, giro=False, chiuso=True): n = len(P); k = n if chiuso else n - 1; f = [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(len(Z) - 1) for i in range(k)]; return pz([(x, y, z) for z in Z for x, y in P], [q[::-1] for q in f] if giro else f, (lambda f, v: col(f // k, v // n, P[v % n])) if callable(col) else col, m, parte, True)
AL = 10.6; est = CONT; g_ = not True
fascia_(CONT, [0, -.55], CREMA, perla, 'perla', True); fascia_(CONT, [-.55, -4, -AL + .5], lambda j, k, p: mix(MOG, BRUCIA, [.55, 0, .6][k]), mogano, 'mogano', True); fascia_(CONT, [-AL + .5, -AL], CREMA, perla, 'perla', True)
lume = lambda p, z=-10: max(.10, 1.25 * math.exp(-(hyp(p[0] - BUCA - 4, p[1]) / 30) ** 2)); CALDO = lin(255, 176, 92)
fascia_(rientro(.3), [-.7, -AL + .2], lambda j, k, p: tuple(c * (.30 + .30 * k) * (.35 + lume(p)) for c in CALDO), dentro, 'interno', False)
largo = lambda x: next((abs(a[1]) + (abs(b[1]) - abs(a[1])) * (x - a[0]) / max(1e-6, b[0] - a[0]) for a, b in zip(META, META[1:]) if a[0] <= x <= b[0]), 0) # mezza larghezza della cassa
FX = [BUCA - 20 + i * 5.2 for i in range(15)]; FY = [-1 + i / 7 for i in range(15)]; PF = [(x, q * (largo(x) - 1.2), -AL + 1.1) for x in FX for q in FY] # il fondo: doghe, catene, luce che si allontana
pz(PF, [(i * 15 + j, (i + 1) * 15 + j, (i + 1) * 15 + j + 1, i * 15 + j + 1) for i in range(14) for j in range(14)], lambda f, v: tuple(c * lume(PF[v]) * (.92 + .12 * (f % 2)) for c in CALDO), dentro, 'interno')
xf = FX[-1]; pz([(xf, y, z) for y in (-36, -18, 0, 18, 36) for z in (-.7, -AL + 1.1)], [(i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2) for i in range(4)], lambda f, v: tuple(c * (.20 if v % 2 else .11) for c in CALDO), dentro, 'interno')
for x in (BUCA - 14, BUCA + 20, BUCA + 42): pz([(x + a, q * (largo(x) - 1.4), -AL + 1 + b) for q in (-1, -.5, 0, .5, 1) for a, b in ((-.7, .1), (-.5, 1.3), (.5, 1.3), (.7, .1))], [(i * 4 + j, i * 4 + j + 1, i * 4 + j + 5, i * 4 + j + 4) for i in range(4) for j in range(3)], lambda f, v: tuple(c * .72 * lume((x, (v // 4 - 2) * 18)) for c in CALDO), dentro, 'interno')
pz([(BUCA + 3 + a, b, -AL + 1.16) for a, b in ((-3.9, -6.7), (3.9, -6.7), (3.9, 6.7), (-3.9, 6.7))], [(0, 1, 2, 3)], lin(255, 236, 196), dentro, 'interno') # l'etichetta del liutaio, da leggere passandoci sopra
FN = 'C:/Windows/Fonts/'
def lettere(t, x, y, z, h, m, c, parte, largo, font=FN + 'BRITANIC.TTF'):
    cu = bpy.data.curves.new('s', 'FONT'); cu.body = t; cu.size = h; cu.align_x = cu.align_y = 'CENTER'; cu.resolution_u = 2; os.path.exists(font) and setattr(cu, 'font', bpy.data.fonts.load(font, check_existing=True))
    o = bpy.data.objects.new('t', cu); sc.collection.objects.link(o); bpy.context.view_layer.update(); k = min(1, largo / max(.01, o.dimensions.x)); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); vv = [(x + v.co.y * k, y - v.co.x * k, z) for v in me.vertices]; return pz(vv, [tuple(p.vertices) for p in me.polygons], c, m, parte)
lettere('Piumini & Figli', BUCA + 4.3, 0, -AL + 1.22, 2.4, dentro, lin(96, 40, 22), 'interno', 11.6); lettere('chitarre per pennuti', BUCA + 1.2, 0, -AL + 1.22, 1.5, dentro, lin(150, 70, 40), 'interno', 10.4)
# ---------- la tastiera, i tasti, le penne di madreperla ----------
xs = [CAPO + (FINE_T - CAPO) * i / 28 for i in range(29)]; Y_ = [-11.4, -10.95, -5.5, 0, 5.5, 10.95, 11.4]; ZT = .05
pz([(x, y, ZT) for x in xs for y in Y_], [(i * 7 + j, (i + 1) * 7 + j, (i + 1) * 7 + j + 1, i * 7 + j + 1) for i in range(28) for j in range(1, 5)], lambda f, v: tuple(c * (.94 + .12 * ((v // 7 * 7 + v % 7 * 3) % 5) / 4) for c in PALIS), palis, 'palissandro')
pz([(x, y, ZT) for x in xs for y in Y_], [(i * 7 + j, (i + 1) * 7 + j, (i + 1) * 7 + j + 1, i * 7 + j + 1) for i in range(28) for j in (0, 5)], CREMA, perla, 'perla')
for s in (-1, 1): f = [(i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2) for i in range(28)]; pz([(x, s * 11.4, z) for x in xs for z in (ZT, -.95)], f if s < 0 else [q[::-1] for q in f], lambda f, v: CREMA if v % 2 == 0 else PALIS, palis, 'palissandro')
pz([(FINE_T, y, z) for y in (-11.4, 11.4) for z in (ZT, 0)], [(0, 1, 3, 2)], PALIS, palis, 'palissandro')
for n in range(1, 21): x = tasto(n); a = [(-.21, 0), (-.13, .085), (0, .115), (.13, .085), (.21, 0)]; pz([(x + p, y, ZT + z) for y in (-11.3, 0, 11.3) for p, z in a], [(i * 5 + j, i * 5 + j + 5, i * 5 + j + 6, i * 5 + j + 1) for i in range(2) for j in range(4)], OROC, oro, 'oro', True)
def penna(x, y, L, W_, a, z, c1, c2, parte='perla', m=None, piega=.16): # una penna intarsiata: due meta' di colore diverso, qualche barba aperta, la rachide scura
    n = 12; P = []; R = lambda t, w: (x + (t - .5) * L * cos(a) - (w + piega * L * (t - .5) ** 2) * sin(a), y + (t - .5) * L * sin(a) + (w + piega * L * (t - .5) ** 2) * cos(a), z); hw = lambda t, k: W_ / 2 * max(0, sin(pi * min(1, t * 1.02) ** .72)) ** .8 * (1 - .20 * (k and int(t * n) % 4 == 3))
    for s, c in ((1, c1), (-1, c2)): pz([R(.10 + .90 * i / n, w * s) for i in range(n + 1) for w in (.03, hw(i / n, True) + .031)], [((i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1) if s > 0 else (i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2)) for i in range(n)], c, m or perla, parte)
    pz([R(0, .07), R(0, -.07), R(.96, -.03), R(.96, .03)], [(0, 1, 2, 3)], lin(96, 84, 78), m or perla, parte)
P1, P2, P3 = lin(236, 244, 240), lin(196, 224, 232), lin(246, 218, 214)
for n in (3, 5, 7, 9, 15, 17, 19): a, b = tasto(n - 1), tasto(n); L = (b - a) * .80; penna((a + b) / 2, 0, L, min(2.1, L * .36), 0, ZT + .045, P1, P2 if n % 4 == 1 else P3)
def testolina(x, y, k, s, z): # la calopsita del dodicesimo tasto: guarda verso l'altra
    R = lambda a, b: (x + a * k, y - s * b * k, z); d = lambda cx, cy, r, c, q=0, n=18: pz([(*R(cx + r * cos(TAU * i / n), cy + r * sin(TAU * i / n))[:2], z + q) for i in range(n)], [tuple(range(n)) if s < 0 else tuple(range(n))[::-1]], c, perla, 'perla')
    d(0, 0, 1.0, P1); d(-.80, -.42, .80, P1, -.004); d(-.10, .10, .34, COR, .006); d(.28, .42, .13, NERO, .006); f = [(.36, .84), (.10, 1.18), (-.34, 1.22), (-.30, .98), (-.10, .84)]; pz([R(a, b) for a, b in f], [tuple(range(5)) if s < 0 else tuple(range(5))[::-1]], lin(110, 96, 92), perla, 'perla')
    for i, (a, l) in enumerate(((.10, 1.55), (.48, 1.75), (.86, 1.45))): penna(x + (.86 + .30 * cos(a) * l / 1.5) * k * .98, y + s * (.10 + .55 * i + .30 * l * sin(a)) * k * .62, l * k * 1.05, .42 * k, s * a, z + .004 + .002 * i, lin(250, 208, 92), lin(255, 228, 140), piega=.10 * s)
a, b = tasto(11), tasto(12); [testolina((a + b) / 2 - .5, s * 5.1, 1.55, s, ZT + .045) for s in (-1, 1)]
pz([(CAPO + a, y, b) for y in (-11.4, 0, 11.4) for a, b in ((-1.0, .02), (-.86, .20), (-.1, .24), (0, ZT))], [(i * 4 + j, i * 4 + j + 4, i * 4 + j + 5, i * 4 + j + 1) for i in range(2) for j in range(3)], CREMA, perla, 'perla') # il capotasto d'osso
# ---------- il manico, visto da sotto ----------
SZ = [(CAPO - 3, 2.6, 0), (CAPO + 6, 3.7, 0), (62, 3.9, 0), (104, 4.2, 0), (111, 5.2, .3), (116, 8.6, .8), (TAV + .6, AL - .4, 1)]; ns = 12; v = []
for x, h, k in SZ: v += [(x, -11.2 * cos(pi * i / ns), -.9 - h * sin(pi * i / ns) ** (.72 - .3 * k)) for i in range(ns + 1)]
pz(v, [(j * (ns + 1) + i, (j + 1) * (ns + 1) + i, (j + 1) * (ns + 1) + i + 1, j * (ns + 1) + i + 1)[::-1] for j in range(len(SZ) - 1) for i in range(ns)], MOG, mogano, 'mogano', True)
# ---------- la paletta: ebano, il bordo a tre penne, il nome in oro, le meccaniche ----------
mz = curva([(CAPO - .9, 11.4, 0), (CAPO - 3.4, 12.3, 0), (CAPO - 7, 15.4, 0), (15, 16.7, 0), (6, 17.4, 0), (0, 16.9, 0), (-3.2, 14.2, 0)], 4); lob = [(-3.2 - 2.6 * sin(pi * t) ** .7 * (1.25 if abs(c) < 1 else 1), c + 4.7 * cos(pi * t)) for c in (9.4, 0, -9.4) for t in [i / 8 for i in range(9)]]
PL = [(p.x, p.y) for p in mz] + lob + [(p.x, -p.y) for p in mz][::-1]; PP = [PL[0]]
for p in PL[1:]:
    if hyp(p[0] - PP[-1][0], p[1] - PP[-1][1]) > .25: PP.append(p)
n = len(PP); cx = 12; ar = sum(PP[i][0] * PP[(i + 1) % n][1] - PP[(i + 1) % n][0] * PP[i][1] for i in range(n)); PP = PP if ar > 0 else PP[::-1]; int_ = [(cx + (x - cx) * .972, y * .968) for x, y in PP]; ZP = .06
pz([(x, y, ZP) for x, y in PP + int_], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], CREMA, perla, 'perla'); pz([(x, y, ZP) for x, y in int_], [tuple(range(n))], EBANO, lucido, 'lucido')
pz([(x, y, z) for z in (ZP, -.5, -2.4) for x, y in PP], [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(2) for i in range(n)], lambda f, v: CREMA if v < n else MOG, mogano, 'mogano', False)
lettere('Piumini', 8.2, 0, ZP + .05, 6.4, oro, OROC, 'oro', 17.5); lettere('& Figli', 3.0, 0, ZP + .05, 3.0, oro, OROC, 'oro', 9); [penna(15.6 + abs(i) * -.9, i * 3.1, 5.4 - abs(i) * .7, 1.8, i * -.42, ZP + .05, P1, P2 if i else P3) for i in (-1, 0, 1)] # sopra il nome, un ciuffo di tre penne
for s in (-1, 1):
    for x in (4.6, 12.0, 19.4):
        y = 13.4 if x > 6 else 13.6; tinto(tubo([(x, s * y, 0), (x, s * y, .5), (x, s * y, .52), (x, s * y, 1.55), (x, s * y, 1.7)], [1.25, 1.15, .74, .70, .5], oro, 16), OROC, 'oro'); [tinto(tubo([(x + .84 * cos(TAU * i / 12), s * y + .84 * sin(TAU * i / 12), .70 + j * .22) for i in range(12)], .11, oro, 5, True), lin(214, 150, 92), 'oro') for j in range(3)]
        w = 17.1 if x < 16 else 16.1; tinto(tubo([(x, s * (w - .4), -.9), (x, s * (w + 1.9), -.9)], .42, oro, 10), OROC, 'oro'); tinto(disco((x, s * (w + .35), -.9), .95, .5, oro, 'y', 16), OROC, 'oro'); tinto(palla((x, s * (w + 3.3), -.9), (1.75, 1.75, .72), perla, 18), P1, 'perla')
# ---------- il ponticello e il battipenna (dalla parte delle corde acute: a sinistra per chi arriva dalla paletta) ----------
PB = curva([(188.2, 0, 0), (188.2, 13.5, 0), (190.6, 17.5, 0), (191.6, 23.5, 0), (194.6, 26.2, 0), (198.4, 24.6, 0), (200.2, 18.5, 0), (202.6, 13.5, 0), (202.8, 0, 0)], 4); PB = [(p.x, p.y) for p in PB]; PB = PB + [(x, -y) for x, y in PB[::-1] if y > .1]; n = len(PB); alza = [(195.4 + (x - 195.4) * .90, y * .965) for x, y in PB]
ar = sum(PB[i][0] * PB[(i + 1) % n][1] - PB[(i + 1) % n][0] * PB[i][1] for i in range(n)); PB, alza = (PB, alza) if ar > 0 else (PB[::-1], alza[::-1])
pz([(x, y, 0) for x, y in PB] + [(x, y, .13) for x, y in alza], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n, 2 * n))], tuple(c * .50 for c in PALIS), palis, 'palissandro')
pz([(PONTE + a, y, b) for y in (-10.6, 0, 10.6) for a, b in ((-.42, .12), (-.28, .26), (.28, .26), (.42, .12))], [(i * 4 + j, i * 4 + j + 4, i * 4 + j + 5, i * 4 + j + 1) for i in range(2) for j in range(3)], CREMA, perla, 'perla')
for i in range(6): y = (i - 2.5) * 3.4; tinto(palla((198.6, y, .13), (.62, .62, .26), lucido, 14), EBANO, 'lucido'); tinto(palla((198.6, y, .33), (.24, .24, .09), perla, 10), P1, 'perla')
BT = curva([(BUCA - 9.6, -15.0, 0), (BUCA - 3, -17.6, 0), (BUCA + 6, -16.8, 0), (BUCA + 13, -12.6, 0), (BUCA + 18, -11.6, 0), (BUCA + 24, -16, 0), (BUCA + 25, -23, 0), (BUCA + 18, -28.6, 0), (BUCA + 7, -28.0, 0), (BUCA - 3, -23.2, 0), (BUCA - 9.6, -15.0, 0)], 4)[:-1]; BT = [(p.x, -p.y) for p in BT]; n = len(BT); ar = sum(BT[i][0] * BT[(i + 1) % n][1] - BT[(i + 1) % n][0] * BT[i][1] for i in range(n)); BT = BT if ar > 0 else BT[::-1]
pz([(x, y, .05) for x, y in BT], [tuple(range(n))], lin(96, 30, 18), lucido, 'lucido')
# ---------- si salva ----------
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/chitarra_jazz.blend', compress=True); print('RISULTATO modello salvato: oggetti', len(CO.objects), 'triangoli', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in CO.objects if o.type == 'MESH'))
if 'subito' in sys.argv: sys.exit()
# ---------- provino ----------
mt = mat('prato', (.10, .20, .06), .9); g = mesh([(-60, -140, -AL - .1), (300, -140, -AL - .1), (300, 140, -AL - .1), (-60, 140, -AL - .1)], [(0, 1, 2, 3)]); ogg(g, mt, False)
co = [tinto(tubo([(x0, y0, 1.2), (CAPO - .5, y, .36), (PONTE, y, .40), (198.6, y, .1)], r, oro, 6), OROC, 'oro') for (x0, y0), y, r in zip(((19.4, -13.4), (12, -13.4), (4.6, -13.6), (4.6, 13.6), (12, 13.4), (19.4, 13.4)), [(i - 2.5) * 3.4 for i in range(6)], (.09, .10, .11, .13, .15, .17))]
s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 3; s.data.angle = .1; s.rotation_euler = (.7, -.5, .3); CO.objects.link(s); wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; bg = next(n for n in wo.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.72, .74, .95, 1); bg.inputs[1].default_value = .8
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 10; sc.cycles.use_denoising = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 5; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x, sc.render.resolution_y = 780, 540
for i, (p, q, l) in enumerate((((-60, 0, 46), (95, 0, 0), 24), ((118, 0, 9), (165, 0, -4), 22), ((20, 0, 26), (24, 0, 0), 18), ((60, 0, 11), (100, 0, 0), 20))):
    ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); CO.objects.link(ca); sc.camera = ca; ca.data.lens = l; ca.data.clip_end = 900; ca.location = p; d = V(q) - V(p); ca.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler() if abs(d.x) > 6 else (0, 0, -pi / 2); sc.render.filepath = W + '/chit%d.png' % i; bpy.ops.render.render(write_still=True)
print('RISULTATO provini')
