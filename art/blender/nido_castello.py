"""Il castello del nido delle Fiabe: cinque cartoni ritagliati da pagine di libro e dipinti ad acquerello (mura, torre a sinistra, torre a destra, palazzo, mastio), che si alzano
dietro la mamma uno per pulcino (game/nido_libro.js). Ogni cartone e' fatto di carte incollate una sull'altra; se ne fa una fotografia di fronte, tutti insieme, e per il gioco
restano le sagome dei pezzi piu' grandi, piegate in mezzo come nei libri che si aprono.
blender --background --python nido_castello.py -- cartella_uscita [campioni] [prova]
Scrive castello.json (t0 ... t4), castello.webp (colore) e castello_n.webp (rosso e verde: rilievo; blu: le finestre accese)."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nidi_forno.py'), encoding='utf-8').read())
from mathutils.geometry import tessellate_polygon
F_ = open(os.path.join(QUI_N, 'nido_libro.py'), encoding='utf-8').read(); exec(F_[F_.index('SU = np.array'):F_.index('def taglio(')]); exec(F_[F_.index('def carta_('):F_.index('def nastri_(')])
FW, FH, PM = 1024, 656, 66.56; LX, LY = FW / PM, FH / PM; rr = np.random.default_rng(21) # il foglio, in metri
AZZ, MAT, ORO, VERDE = ['#92a4b2', '#8698a8', '#9dadb9'], ['#bd8f7f', '#b18272', '#c69b8a'], '#d0b06c', ['#96a480', '#869672', '#a4b08c']
# ================= LE CARTE =================
CARTE = [] # (cartone, contorni, z, spessore, colore, luce, resta nel gioco)
class Cartone: # posto = dove sta nel foglio il suo punto (0, 0); pieghe = [(x della piega, mezza larghezza, quanto sporge)]
    def __init__(s, i, posto, pieghe): s.i, s.o, s.pieghe, s.z0 = i, np.array(posto, float), pieghe, 0.
    def carta(s, L, z, tinta, th=.03, luce=0., gioco=False, scura=0.): L = L if isinstance(L, list) and np.ndim(L[0]) == 2 else [L]; CARTE.append(dict(c=s, L=[np.asarray(q, float) for q in L], z=z + s.z0, th=th, tinta=al(esa(tinta)) * rr.uniform(.95, 1.04), luce=luce, gioco=gioco, scura=scura)); return s
rett = lambda x0, y0, x1, y1: np.array([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], float)
def arco(x, y, w, h, n=12): a = np.linspace(0, math.pi, n + 1); r = w / 2; return np.concatenate([[(x - r, y), (x + r, y)], np.stack([x + r * np.cos(a), y + h - r + r * np.sin(a)], 1)])
def tondo_(x, y, r, n=22): a = np.arange(n) / n * math.tau; return np.stack([x + r * np.cos(a), y + r * np.sin(a)], 1)
def merli(x0, x1, y0, y1, h, n): # una fascia con n denti sopra
    p = [(x0, y0), (x1, y0)]; w = (x1 - x0) / (2 * n - 1); [p.extend([(x1 - 2 * i * w, y1 + h), (x1 - (2 * i + 1) * w, y1 + h)] + ([(x1 - (2 * i + 1) * w, y1), (x1 - (2 * i + 2) * w, y1)] if i < n - 1 else [])) for i in range(n)]; return np.array(p, float)
def archetti(x0, x1, y0, y1, n): # una fascia col bordo di sotto ad archetti
    w = (x1 - x0) / n; p = [(x1, y1), (x0, y1)]
    for i in range(n): a = np.linspace(math.pi, 0, 7); c = x0 + (i + .5) * w; p.append((x0 + i * w, y0)); p += [(c + .38 * w * math.cos(b), y0 + .72 * (y1 - y0) * math.sin(b)) for b in a]; p.append((x0 + (i + 1) * w, y0))
    return np.array(p, float)
def largo_(t, w, sv=.10): return w / 2 * ((1 - t) ** 1.12 + sv * np.maximum(0, 1 - t * 5) ** 2) # il tetto a cono, con la gronda che si apre
def cono(x, y, w, h, n=16): t = np.linspace(0, 1, n); l = largo_(t, w); return np.concatenate([np.stack([x + l, y + h * t], 1)[:], np.stack([x - l, y + h * t], 1)[::-1][1:]])
def scaglie(c, x, y, w, h, z, tinte, passo=.21, mezza=lambda t, w: largo_(t, w)): # tegole di carta tonde, a file
    n = max(3, int(h / passo))
    for j in range(n):
        t0, t1 = j / n, min(1, (j + 1.35) / n); a, b = float(mezza(t0, w)), float(mezza(t1, w)); m = max(1, round(2 * a / .235)); k = 2 * a / m; p = [(x + b, y + h * t1), (x - b, y + h * t1)]; g = .5 * k
        for i in range(m): u = np.linspace(math.pi, math.tau, 6); cx = x - a + (i + .5) * k; p += [(cx + g * .98 * math.cos(q), y + h * t0 + .075 + .085 * math.sin(q)) for q in u]
        c.carta(np.array(p), z + .012 * j, tinte[j % len(tinte)], th=.014)
def finestra(c, x, y, w, h, z=.035, croce=True, davanzale=True, tonda=False): # il vetro di carta oleata con la luce dietro, la cornice, le stecche
    f = (lambda e: tondo_(x, y + h / 2, w / 2 + e)) if tonda else (lambda e: arco(x, y - e * (.4 if davanzale else 1), w + 2 * e, h + 1.4 * e)); c.carta(f(.004), z, '#f2c272', th=.004, luce=1.); c.carta([f(.075), f(0)[::-1]], z + .012, BIANCO[2], th=.035)
    if croce: c.carta(rett(x - .014, y, x + .014, y + h - .01), z + .012, BIANCO[0], th=.014); c.carta(rett(x - w / 2, y + h * .52 - .014, x + w / 2, y + h * .52 + .014), z + .012, BIANCO[0], th=.014)
    if davanzale and not tonda: c.carta(rett(x - w / 2 - .11, y - .085, x + w / 2 + .11, y - .015), z + .03, TE[1], th=.05)
def pietre(c, x0, x1, y0, y1, n, z=.03): # qualche pietra incollata qua e la'
    for i in range(n):
        w, h = rr.uniform(.20, .36), rr.uniform(.10, .15); x, y = rr.uniform(x0 + .04, x1 - w - .04), y0 + (y1 - y0) * (i + rr.uniform(.2, .8)) / n
        if c.i == 0 and -1.0 - w < x < 1.0: x = x - 1.7 if x + w / 2 < 0 else x + 1.7 # non sul portone
        c.carta(rett(x, y, x + w, y + h), z + .002 + .0022 * (i % 5), rr.choice(TE + PANNA[1:2] + BIANCO[1:2]), th=.010)
def torre(c, x, w, h, tetto, tinte, fin=(), sasso=12, denti=5, y0=0.): # il fusto, la corona di merli con gli archetti, il tetto a cono
    c.carta(rett(x - w / 2, y0, x + w / 2, h + .1), 0, rr.choice(PANNA), th=.03, gioco=True); pietre(c, x - w / 2, x + w / 2, y0 + .2, h - .25, sasso); [c.carta(rett(x + s * w / 2 - (.07 if s > 0 else 0), y0, x + s * w / 2 + (0 if s > 0 else .07), h), .032, TE[2], th=.012) for s in (-1, 1)]
    b = w / 2 + .13; c.carta(archetti(x - b, x + b, h - .22, h + .02, max(4, round(2 * b / .24))), .05, TE[0], th=.05); c.carta(merli(x - b, x + b, h, h + .20, .17, denti), .085, BIANCO[0], th=.05, gioco=True); c.carta(rett(x - b - .03, h - .03, x + b + .03, h + .035), .14, PANNA[1], th=.03)
    a, t = tetto; w_ = w + .42; c.carta(cono(x, h + .27, w_, a), .015, tinte[1], th=.05, gioco=True); scaglie(c, x, h + .27, w_, a * .97, .066, tinte); c.carta(tondo_(x, h + .27 + a + .05, .065), .10, ORO, th=.05, gioco=True)
    for q in fin: finestra(c, x + q[0], *q[1:])
def edera(c, x, y0, y1, verso, n, z=.09): # un ramo che si arrampica sul fianco
    t = np.linspace(0, 1, 26); X = x + verso * (.10 * np.sin(t * 9) + .10 * t); Y = y0 + (y1 - y0) * t; d = np.stack([X, Y], 1); q = np.stack([-np.gradient(Y), np.gradient(X)], 1); q /= np.linalg.norm(q, axis=1, keepdims=True); c.carta(np.concatenate([d + .012 * q, (d - .012 * q)[::-1]]), z, VERDE[1], th=.012)
    for i in range(n): k = rr.uniform(.02, 1); a = rr.uniform(-1.2, 1.2) + (math.pi if rr.random() < .5 else 0); l = rr.uniform(.12, .20) * (1.05 - .4 * k); o = np.array([np.interp(k, t, X), np.interp(k, t, Y)]); u = np.linspace(0, 1, 7); g = np.concatenate([np.stack([l * u, .34 * l * np.sin(u * math.pi) ** .8], 1), np.stack([l * u, -.34 * l * np.sin(u * math.pi) ** .8], 1)[::-1][1:-1]]); R = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]); c.carta(o + g @ R, z + rr.uniform(.01, .05), rr.choice(VERDE), th=.010)
# ================= I CINQUE CARTONI =================
mura = Cartone(0, (9.35 + 1.75, .12), [(x, .68, .15) for x in (-3.4, -2.04, -.68, .68, 2.04, 3.4)]); c = mura
for x, w, y, a, ti in ((-1.62, 1.35, 2.35, 1.35, MAT), (1.95, 1.2, 2.35, 1.15, AZZ)): # due case che spuntano da dietro le mura
    c.carta(rett(x - w / 2 + .12, 1.8, x + w / 2 - .12, y + .1), -.10, BIANCO[1], th=.02, gioco=True); p = np.array([(x - w / 2 - .06, y), (x + w / 2 + .06, y), (x, y + a)]); c.carta(p, -.075, ti[1], th=.03, gioco=True); scaglie(c, x, y, w + .12, a, -.04, ti, .19, lambda t, w: w / 2 * (1 - t)); finestra(c, x, y + .24, .28, .28, .12, True, False, True)
c.carta(rett(-3.75, 0, 3.75, 2.30), 0, PANNA[0], th=.03, gioco=True); pietre(c, -3.2, 3.2, .3, 2.0, 34); c.carta(archetti(-3.75, 3.75, 2.04, 2.28, 30), .05, TE[0], th=.045); c.carta(merli(-3.75, 3.75, 2.26, 2.46, .20, 19), .085, BIANCO[1], th=.045, gioco=True); c.carta(rett(-3.75, 2.23, 3.75, 2.295), .135, PANNA[1], th=.03)
for x in (-2.72, -1.45, 1.45, 2.72): finestra(c, x, 1.36, .20, .50, croce=False)
c.carta(arco(0, 0, 1.24, 1.72), .030, '#7d6247', th=.012); [c.carta(rett(x - .012, 0, x + .012, 1.08 + math.sqrt(max(0, .60 ** 2 - x * x))), .044, '#54402c', th=.004) for x in np.linspace(-.46, .46, 5)]; [c.carta(rett(-.60, y, .60, y + .07), .046, SACCO[2], th=.012) for y in (.42, 1.02)]; c.carta([arco(0, 0, 1.56, 1.90), arco(0, 0, 1.24, 1.72)[::-1]], .050, BIANCO[1], th=.05) # il portone
for i in range(9): a = math.pi * (i + .5) / 9; b = .13; c.carta(np.array([(r_ * math.cos(g_), 1.10 + r_ * math.sin(g_)) for r_, g_ in ((.63, a - b), (.80, a - b), (.80, a + b), (.63, a + b))]), .102, (TE + PANNA)[i % 6], th=.012)
c.z0 = .07
for x, h, a, ti in ((-3.62, 2.95, 1.25, AZZ), (3.62, 2.75, 1.15, MAT)): torre(c, x, .86, h, (a, 0), ti, [(0, 2.15 if x < 0 else 2.0, .24, .42)], 8, 4)
c.z0 = 0.; sinistra = Cartone(1, (5.45, .12), [(0, .82, .34)]); torre(sinistra, 0, 1.22, 4.0, (1.80, 0), MAT, [(.05, 2.95, .34, .62), (-.12, 1.72, .28, .50)], 13); edera(sinistra, .50, .2, 3.3, -1, 34)
destra = Cartone(2, (3.42, .12), [(0, .80, .34)]); torre(destra, 0, 1.18, 4.72, (1.90, 0), AZZ, [(-.10, 3.72, .32, .58), (.13, 2.72, .28, .50), (-.13, 1.80, .28, .50)], 15)
palazzo = Cartone(3, (9.35 + .15, 4.86), [(-.9, .98, .20), (.9, .98, .20)]); c = palazzo; c.carta(rett(-1.75, 0, 1.75, 3.30), 0, PANNA[2], th=.03, gioco=True); pietre(c, -1.7, 1.7, .3, 3.0, 20)
mz = lambda t, w: w / 2 * (1 - .36 * t); q = 1.22; c.carta(np.array([(-1.88, 3.28), (1.88, 3.28), (1.88 * .64, 3.28 + q), (-1.88 * .64, 3.28 + q)]), .03, AZZ[1], th=.03, gioco=True); scaglie(c, 0, 3.28, 3.76, q, .062, AZZ, .20, mz); c.carta(merli(-1.88 * .64, 1.88 * .64, 3.24 + q, 3.31 + q, .11, 9), .14, ORO, th=.03, gioco=True); c.carta(archetti(-1.85, 1.85, 3.08, 3.30, 15), .06, TE[0], th=.06)
for x in (-1.12, 1.12): c.carta(np.array([(x - .33, 3.42), (x + .33, 3.42), (x + .33, 3.86), (x, 4.30), (x - .33, 3.86)]), .17, BIANCO[0], th=.03, gioco=True); c.carta([np.array([(x - .42, 3.80), (x, 4.40), (x + .42, 3.80), (x + .33, 3.78), (x, 4.24), (x - .33, 3.78)])], .20, MAT[1], th=.04); finestra(c, x, 3.50, .27, .44, .205)
for x in (-1.22, -.41, .41, 1.22): finestra(c, x, 2.15, .30, .60)
finestra(c, 0, 3.52, .56, .56, .17, True, False, True)
mastio = Cartone(4, (1.28, .12), [(0, 1.02, .40)]); c = mastio; torre(c, 0, 1.52, 5.40, (1.95, 0), MAT, [(-.30, 2.55, .28, .50), (.28, 3.25, .28, .50)], 18, 6); finestra(c, 0, 4.08, .62, .98, croce=False)
o = np.array([(-.17, 0), (.13, 0), (.17, .20), (.15, .38), (.09, .50), (.10, .60), (.05, .68), (.02, .86), (-.03, .70), (-.09, .66), (-.13, .60), (-.20, .555), (-.13, .52), (-.12, .44), (-.19, .30), (-.20, .14)]) * .94 + (.0, 4.09); c.carta(o, .045, '#5b4636', th=.008) # qualcuno e' in casa: la sagoma di una calopsita dietro il vetro
c.carta(rett(-.014, 7.66, .014, 8.22), .05, SACCO[2], th=.02, gioco=True); c.carta(np.array([(.014, 8.20), (.50, 8.17), (.40, 8.04), (.52, 7.90), (.014, 7.93)]), .055, MAT[1], th=.012, gioco=True)
# ================= LA FOTOGRAFIA =================
def solido_(q): # le facce davanti e i bordi di un ritaglio: punti (x, y, z), triangoli
    L = q['L']; P2 = np.concatenate(L); T = np.array([t for t in tessellate_polygon([[Vector((*p, 0)) for p in l] for l in L])], int); a = P2[T]; g = np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]) if len(T) else np.zeros(0); T = np.where(g[:, None] < 0, T[:, ::-1], T); n = len(P2); V = np.concatenate([np.c_[P2, np.full(n, q['z'] + q['th'])], np.c_[P2, np.full(n, q['z'])]]); F, k = [tuple(t) for t in T], 0
    for l in L:
        m = len(l); i = np.arange(m); j = (i + 1) % m; F += [(k + b, k + a_, n + k + a_, n + k + b) for a_, b in zip(i, j)] if False else [(k + a_, n + k + a_, n + k + b, k + b) for a_, b in zip(i, j)]; k += m
    return V, F, T
sc = pulito(.58); su = bpy.data.objects.new('su', bpy.data.lights.new('su', 'SUN')); su.data.energy = 1.75; su.data.angle = .45; su.rotation_euler = (math.radians(46), 0, math.radians(-30)); sc.collection.objects.link(su)
cm = carta_('carta'); lm_ = bpy.data.materials.new('lume'); lm_.use_nodes = True; t = lm_.node_tree; t.nodes.clear(); e, u = t.nodes.new('ShaderNodeEmission'), t.nodes.new('ShaderNodeOutputMaterial'); a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; t.links.new(a.outputs['Color'], e.inputs['Color']); t.links.new(e.outputs[0], u.inputs['Surface'])
for i, q in enumerate(CARTE):
    V, F, T = solido_(q); o = q['c'].o; W3 = V + (o[0], o[1], 0); a = rr.choice((0, 0, 0, math.pi / 2)) + rr.normal(0, .05); g = V[:, :2] @ np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]); v0 = rr.choice((1.0, 2.15, 3.45)); v0 = .55 if np.ptp(g[:, 1]) > 2.2 else v0; U = np.stack([(g[:, 0] + rr.uniform(0, 4)) / LATO, (g[:, 1] - g[:, 1].min() + v0) / LATO], -1); C = np.repeat(q['tinta'][None], len(V), 0)
    if q['luce']: y = V[:, 1]; k = (y - y.min()) / max(1e-6, np.ptp(y)); C = C * (1.08 - .30 * k)[:, None]
    m = bpy.data.meshes.new(f'c{i}'); m.from_pydata([tuple(B3(p)) for p in W3], [], F); m.update(); b = bpy.data.objects.new(f'c{i}', m); sc.collection.objects.link(b); ca = m.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); ca.data.foreach_set('color', np.c_[C, np.ones(len(C))].astype(np.float32).ravel()); cl = m.color_attributes.new('Lux', 'FLOAT_COLOR', 'POINT'); cl.data.foreach_set('color', np.full(len(C) * 4, q['luce'], np.float32)); uv = m.uv_layers.new(name='U'); ix = np.empty(len(m.loops), np.int32); m.loops.foreach_get('vertex_index', ix); uv.data.foreach_set('uv', U[ix].astype(np.float32).ravel()); m.materials.append(lm_ if q['luce'] else cm)
dice('carte', len(CARTE), round(time.time() - t0), 's'); K = 1 if PROVA else 2; o, m = (LX / 2, LY / 2, 9), (LX / 2, LY / 2, 0)
A = scatta(sc, FW * K, FH * K, o, m, LX, max(20, CAMP * 2), 'cast_c.png'); vl = bpy.context.view_layer; vl.material_override = emette('norma', normale_); B_ = scatta(sc, FW, FH, o, m, LX, 12, 'cast_n.png', True)
def lux(t, e): a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'Lux'; t.links.new(a.outputs['Color'], e.inputs['Color'])
vl.material_override = emette('lux', lux); D_ = scatta(sc, FW, FH, o, m, LX, 12, 'cast_l.png', True)
rid = lambda q: q if K == 1 else q.reshape(FH, 2, FW, 2, -1).mean((1, 3)); A = rid(A); pieno = A[..., 3]; col = A[..., :3]; dentro = pieno > .98
def allarga(c, m, n): # il colore del bordo continua fuori, cosi' da lontano non si vede il fondo
    c, m = c.copy(), m.copy()
    for _ in range(n):
        s, k = np.zeros_like(c), np.zeros(m.shape)
        for d in ((0, 1), (0, -1), (1, 0), (-1, 0)): q = np.roll(m, d, (0, 1)); s += np.roll(c, d, (0, 1)) * q[..., None]; k += q
        nu = ~m & (k > 0); c[nu] = s[nu] / k[nu][:, None]; m |= nu
    c[~m] = c[m].mean(0); return c
COL_ = allarga(np.where(dentro[..., None], col, 0), dentro, 14); nn = np.stack([B_[..., 0] * 2 - 1, B_[..., 2] * 2 - 1], -1) * dentro[..., None] * .8; lu = D_[..., 0] * dentro; al_ = sfoca(lu, 9); LUX = np.clip(np.maximum(lu, 1.5 * al_ * (al_ < .5)), 0, 1)
# ================= LE FORME PER IL GIOCO =================
def piega_(P, T, pieghe): # taglia i triangoli sulle pieghe e le fa sporgere
    xs = sorted({x + s * w for x, w, _ in pieghe for s in (-1, 1)} | {x for x, _, _ in pieghe}); L = [P[t] for t in T]
    for x in xs:
        M = []
        for t in L:
            d = t[:, 0] - x
            if (d > -1e-6).all() or (d < 1e-6).all(): M.append(t); continue
            for s in (1, -1):
                q = []
                for i in range(3):
                    a, b, da, db = t[i], t[(i + 1) % 3], d[i] * s, d[(i + 1) % 3] * s
                    if da >= 0: q.append(a)
                    if da * db < 0: q.append(a + (b - a) * da / (da - db))
                M += [np.array([q[0], q[i], q[i + 1]]) for i in range(1, len(q) - 1)]
        L = M
    return np.array(L)
sporge = lambda x, pieghe: np.max([f * np.clip(1 - np.abs(x - c) / w, 0, 1) for c, w, f in pieghe], 0)
J, conta = {}, []
for i, c in enumerate((mura, sinistra, destra, palazzo, mastio)):
    P, NN, U = [], [], []
    for q in CARTE:
        if q['c'] is not c or not q['gioco']: continue
        V, F, T = solido_(q); n = len(V) // 2; A3 = piega_(V[:n], T, c.pieghe); P.append(A3.reshape(-1, 3)); k = 0
        for l in q['L']: # il bordo, spesso come un cartoncino
            m = len(l)
            for a in range(m):
                p, r_ = l[a], l[(a + 1) % m]; xs = [0.] + sorted((x - p[0]) / (r_[0] - p[0]) for x in {x for x, _, _ in c.pieghe} if abs(r_[0] - p[0]) > 1e-6 and 1e-4 < (x - p[0]) / (r_[0] - p[0]) < 1 - 1e-4) + [1.]
                for s0, s1 in zip(xs, xs[1:]): u, v = p + (r_ - p) * s0, p + (r_ - p) * s1; z1, z0 = q['z'] + q['th'], q['z'] + q['th'] - .055; P.append(np.array([(*u, z1), (*u, z0), (*v, z0), (*u, z1), (*v, z0), (*v, z1)]))
    P = np.concatenate(P); U = np.stack([(P[:, 0] + c.o[0]) / LX, (P[:, 1] + c.o[1]) / LY], -1); P[:, 2] += sporge(P[:, 0], c.pieghe); t = P.reshape(-1, 3, 3); g = vN(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])); NN = np.repeat(g, 3, 0); K_, ix, inv = np.unique(np.round(np.c_[P, NN], 4), axis=0, return_index=True, return_inverse=True); inv = np.asarray(inv).ravel(); g = type('G', (), {})(); g.p, g.n, g.u, g.o, g.c, g.i = P[ix], NN[ix], U[ix], (0, 0, 0), al(np.tile((0, .92, .55 + .1 * i), (len(ix), 1))), inv.astype(int); J[f't{i}'] = pacco(g); conta.append((len(ix), len(inv) // 3))
f = os.path.join(OUT, 'castello.json'); json.dump(J, open(f, 'w'), separators=(',', ':')); sc = pulito(1.); r = sc.render.image_settings
for n, a, q in (('', np.concatenate([COL_, np.ones((FH, FW, 1))], -1), 86), ('_n', np.concatenate([nn * .5 + .5, LUX[..., None], np.ones((FH, FW, 1))], -1), 84)): im = bpy.data.images.new('f' + n, FW, FH, alpha=True); im.colorspace_settings.name = 'Non-Color'; im.alpha_mode = 'CHANNEL_PACKED'; im.pixels.foreach_set(np.clip(a, 0, 1).astype(np.float32).ravel()); im.update(); im.filepath_raw = os.path.join(OUT, f'castello{n}.png'); im.file_format = 'PNG'; im.save(); im.scale(FW // 2, FH // 2) if n else None; sc.view_settings.view_transform = 'Raw'; r.file_format = 'WEBP'; r.color_mode = 'RGB'; r.quality = q; im.save_render(os.path.join(OUT, f'castello{n}.webp'), scene=sc)
dice('castello', conta, os.path.getsize(f) // 1024, 'KB', [os.path.getsize(os.path.join(OUT, f'castello{n}.webp')) // 1024 for n in ('', '_n')], round(time.time() - t0), 's')
