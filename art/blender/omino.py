"""L'omino che nasce dal quinto uovo, nel nido della pista "Da Zero a Noi": testa rasata, barba piena, occhi azzurri, camicia di jeans aperta con le maniche
arrotolate, maglietta chiara (l'albero lo disegna il gioco), pantaloni scuri. Viso fatto con lo stesso sistema dei piloti (personaggi.py, volti.py, ritratti.py).
Esce una pelle sola con le ossa: nel gioco sta rannicchiato nell'uovo e poi si alza (game/omino.js).
blender --background --python omino.py -- cartella_degli_attrezzi uscita.js cartella_foto"""
import sys, os
QUI, FUORI, FOTO = sys.argv[sys.argv.index('--') + 1:][:3]
sys.argv = ['blender', '--', 'elfo', FUORI, FUORI]; os.environ['VISO'] = '2'; sys.path.insert(0, QUI); t = open(QUI + '/personaggi.py', encoding='utf-8').read().replace('\r', '')
MIO = {'elfo': dict(SK='#f3bd98', viso=None, lar=.985, occhiaia=0, naso=.132, nw=.128, nh=.082, nla=-.262, ponte=.060, pw=.066, fossetta=0, barba=.0,
    EA=13.2, EB=9.6, low=.66, tilt=.2, iris=8.9, iy=.5, ix=-.3, EL=2.0, EO=24.0, I=('#0d2350', '#2f78d8', '#9fd2ff'), lash='#3a2214', lid='#c98058', palp='#e29f74', brow='#4a2c19',
    B=((18.2, 8.6), (20.2, 15), (21.4, 24), (20.0, 32.5), (15.8, 40.5)), bt=.0092, bw=2.0, W=19.4, YB=-31.6, sor=6.6, sto=.15, su=2.0, giu=2.8, spesse=1.0, col='#c87a62', dentro='#5a2320', luc=(.4, .4), aperta=6.2)}
t = t.replace("VO = dict(", "VOLTI.update(MIO)\nVO = dict(", 1).replace("WHO != 'elfo'", "False").replace("(1.12 if lat > 0 else 1.06)", "(1.175 if lat > 0 else 1.06)")
__file__ = QUI + '/personaggi.py'; exec(compile(t[:t.index("# ------------------------------------------------------------ capelli")], 'personaggi.py', 'exec'))
import random, json, base64, numpy as np
from comune import _principled
from mathutils import noise
RR = random.Random(8); PZ = {}      # nome oggetto -> (a quali ossa va, quanto brilla)
prima = set(bpy.context.scene.objects)
tinta = lambda o, f: (o.data.color_attributes.get('Col') and o.data.color_attributes.remove(o.data.color_attributes['Col']), paint(o, f))[1]
# ================= LE ORECCHIE: padiglione con l'orlo, la conca e il lobo =================
for s in (-1, 1):
    c0 = surf(-3, s * 91, .010); su, ind, fu = V(0, 1, 0), V(-s * .30, 0, -1).normalized(), V(s, 0, -.30).normalized(); q = lambda a, b, f: c0 + (ind * a + su * b + fu * f) * 1.16
    orlo = [q(.004, -.052, .012), q(-.018, -.012, .012), q(-.014, .036, .016), q(.010, .064, .020), q(.038, .054, .026), q(.050, .018, .028), q(.042, -.022, .026), q(.022, -.052, .020)]
    o = fuse('orecchio' + ('_L' if s > 0 else '_R'), [ell('e', q(.014, .004, .004), (.015, .064, .039), rot=(0, s * .30, 0)), ell('e', q(.012, -.054, .014), (.014, .019, .017)), sweep('e', orlo, lambda t: .0105, None, 1.0, None, 10, 5)], .0042, 2, skin)
    tinta(o, lambda x, y, z: mix(sk, hexc('#b9643f'), .75 * math.exp(-((V(x, y, z) - q(.012, .010, .014)).length / .020) ** 2)))
    PZ[o.name] = ('testa', .25)
# ================= LA BARBA: un corpo morbido da orecchio a orecchio, e sopra tante ciocche a punta =================
hl_ = lambda T_, a: next(lerp(p[1], q[1], smooth((a - p[0]) / (q[0] - p[0]))) for p, q in zip(T_, T_[1:]) if a <= q[0] + 1e-6)
SU, GIU = ((0, -42.0), (11, -41.6), (18, -38.0), (24, -32.0), (34, -27.5), (48, -23), (62, -18), (78, -7), (94, 9)), ((0, -88), (24, -84), (45, -74), (70, -54), (94, -16))
def pelo(u, w): # un punto della barba: u da orecchio a orecchio, w dall'alto in basso (oltre 1 pende sotto il mento)
    a = min(1, abs(u)) * 94; ww = min(1, w); la = lerp(hl_(SU, a), hl_(GIU, a), ww); sp = min(1, ww * 5 + .10, (1 - min(1, abs(u))) * 7 + .1); gonf = (.008 + .040 * smooth(ww * 1.25) * (1 - .55 * abs(u) ** 2)) * sp; k = max(0, 1 - abs(u) ** 2.2)
    return surf(la, u * 94, gonf) + V(0, -.078 * smooth((ww - .10) / .90) * k - max(0, w - 1) * (.05 + .10 * k), .020 * smooth(ww) * (1 - abs(u)))
bruno = lambda k: mix(mix(hexc('#24140b'), hexc('#5a3820'), min(1, k * 1.6)), hexc('#94633c'), max(0, k - .62) * 2.0)
barbam = mat('barba', '#ffffff', .62, .1, vc=True)
o = mesh('barba', *grid([[pelo(i / 26 - 1, j / 9) for i in range(53)] for j in range(10)], False), barbam); tinta(o, lambda x, y, z: bruno(.16 + .10 * noise.noise(V(x, y, z) * 60))); PZ['barba'] = ('testa', .06)
def ciocca(u, w, dw, r, giro=0): # segue la barba, nasce sotto la ciocca di sopra e finisce a punta
    P, n = [], None
    for q, su in ((0, -.006), (.34, .007), (.70, .011), (1, .003)):
        p = pelo(u + giro * q * q, w + dw * q); d = p - C; d.y *= .55; P.append(p + d.normalized() * su); n = d.normalized() if n is None else n
    tono = RR.uniform(-.13, .17); o = sweep('ciocca', P, lambda t: max(.0004, r * math.sin(math.pi * min(1, .16 + t * .62)) ** .8 * (1 - smooth((t - .50) / .50))), barbam, 2.1, lambda q: (lambda d: V(d.x, d.y * .5, d.z))(q - C), 4, 2, False)
    y0, y1 = P[0].y, P[-1].y; tinta(o, lambda x, y, z: bruno(.30 + tono + .42 * smooth((y0 - y) / max(.01, y0 - y1)))); PZ[o.name] = ('testa', .10)
for w, n, dw, r in ((.02, 25, .30, .0105), (.16, 25, .32, .0118), (.30, 24, .34, .0128), (.45, 23, .36, .0136), (.60, 21, .38, .0142), (.76, 19, .42, .0142), (.92, 15, .50, .0135)):
    for i in range(n): u = -.96 + 1.92 * (i + .5 + (.25 if int(w * 100) % 4 else -.25)) / n + RR.uniform(-.012, .012); e = abs(u) ** 3; ciocca(max(-.97, min(.97, u)), w + RR.uniform(-.03, .03), dw * RR.uniform(.85, 1.15) * (1 - .30 * e), r * (1 - .35 * e) * RR.uniform(.9, 1.1), RR.uniform(-.035, .035) - .02 * u)
for s in (-1, 1): # i baffi: pieni, scendono ai lati del sorriso fino alla barba
    for k, (dl, r, h) in enumerate(((0, .0165, 0), (1.7, .0135, .004), (-1.9, .0125, .003))):
        P = [surf(-24.6 + dl * .7, s * 1.2, .010 + h), surf(-24.4 + dl, s * 9, .015 + h), surf(-25.6 + dl, s * 17.5, .014 + h), surf(-31.0 + dl, s * 24.5, .013 + h), surf(-39.0, s * 28.0, .012)]
        o = sweep('baffo', P, lambda t: r * (.50 + .60 * math.sin(math.pi * min(1, .18 + t * .72))) * max(.05, 1 - smooth((t - .62) / .38)), barbam, 1.35, out, 7, 3, True); tinta(o, lambda x, y, z: bruno(.40 + .10 * k + .30 * noise.noise(V(x * 30, y * 110, z * 30)))); PZ[o.name] = ('testa', .12)
# ================= LE PALPEBRE: abbassate quando dorme nell'uovo =================
for s in (-1, 1):
    n = '_L' if s > 0 else '_R'; lo0 = s * EO; K_ = 1.07; bordo_ = lambda ph, k: (lambda q: surf(EL + q[1], lo0 + s * q[0], .0125 + .0075 * math.sqrt(max(0, 1 - min(1, abs(q[0]) / (EA * K_)) ** 2))))(rim(ph, k))
    R_ = [[bordo_(ph, K_ * r) for ph in range(0, 360, 12)] for r in (1e-3, .25, .5, .75, .92, 1)]
    o = mesh('palp' + n, *grid(R_), skin); tinta(o, lambda x, y, z: mix(sk, hexc('#d98f66'), .55)); PZ[o.name] = ('palp' + n, .2)
    o = sweep('cil' + n, [bordo_(ph, K_) + V(0, 0, .002) for ph in range(188, 353, 16)], lambda t: .0010 + .0034 * math.sin(math.pi * t), lash, 1, None, 7, 3); PZ[o.name] = ('palp' + n, .3)
# ---- la testa un po' piu' piccola di quella dei piloti: cosi' sta in piedi con le proporzioni di un ometto vero
KT, BT = .875, V(0, .985, -.004)
for o in bpy.context.scene.objects:
    if o.type == 'MESH':
        for v in o.data.vertices: p = V(v.co.x, v.co.z, -v.co.y); p = BT + (p - BT) * KT; v.co = G(p)
        PZ.setdefault(o.name, ('testa', {'occhio': .9, 'iride': .95, 'pupill': .95, 'rifles': 2, 'denti': .8, 'labbro': .45, 'testa': .30}.get(o.name[:6], .30 if o.name[:5] != 'testa' else .30)))
PALP = {n: [round(x, 4) for x in (BT + (surf(EL + EB * 1.02, s * EO, .010) - BT) * KT)] for n, s in (('palp_L', 1), ('palp_R', -1))}
# ================= IL CORPO =================
k0 = set(bpy.context.scene.objects); dopo = lambda: [o for o in bpy.context.scene.objects if o not in k0]
t2 = t[t.index("# ------------------------------------------------------------ corpo"):t.index("def shoe(s, upper")]; t2 = t2[:t2.index("for s in (-1, 1): arm(s,")] + t2[t2.index("def cuff("):]; exec(compile(t2, 'corpo', 'exec'))
t3 = t[t.index("def shoe(s, upper"):t.index("for s in ((-1, 1) if BASE else ()):")]; exec(compile(t3, 'scarpe', 'exec'))
PZ['collo'] = ('collo', .30); tinta(bpy.data.objects['collo'], lambda x, y, z: mix(sk, hexc('#c07a52'), .5))
crema, jeans, scuro_, cuoio = hexc('#f7ecd8'), hexc('#7f9fd8'), hexc('#3a4152'), hexc('#8a5631')
torso = [(.001, .520), (.10, .520), (.160, .532), (.170, .60), (.171, .70), (.171, .80), (.152, .895), (.092, .958), (.001, .972)]
m_t = mat('stoffa', '#ffffff', .8, .05, vc=True)
o = lathe('maglia', torso, m_t, sz=.84, n=72, soft=6); folds(o, .0045, 2.0); TB = bvh(o); bpy.data.objects.remove(o)
torus('colletto', (0, .950, .010), .088, .079, .0105, m_t, (.18, 0, 0), 40, 9); tinta(bpy.data.objects['colletto'], lambda x, y, z: mix(crema, hexc('#cdbd9e'), .25)); PZ['colletto'] = ('busto', .05)
SX, SY0, SY1 = .150, .530, .962; NX, NY = 16, 16 # il disegno dell'albero lo fa il gioco: qui solo le sue coordinate
prof = lambda y: next(lerp(a[0], b[0], (y - a[1]) / (b[1] - a[1])) for a, b in zip(torso[2:], torso[3:]) if y <= b[1] + 1e-9)
def davanti(an, y): r = prof(max(.533, min(.957, y))) + .0035 * math.sin(an * 5 + y * 26) * smooth((.86 - y) / .10); return V(math.sin(an) * r, y, math.cos(an) * r * .84)
st = mesh('stampa', *grid([[davanti(math.radians(78) * (2 * i / NX - 1), lerp(.957, .533, j / NY)) for i in range(NX + 1)] for j in range(NY + 1)], False), m_t); PZ['stampa'] = ('busto', .05); tinta(st, lambda x, y, z: crema)
# la camicia aperta: un guscio attorno al busto con pieghe grandi, l'orlo tondo, la fila dei bottoni, il taschino
prof = lambda y: next(lerp(a[0], b[0], (y - a[1]) / (b[1] - a[1])) for a, b in zip(torso[2:], torso[3:]) if y <= b[1] + 1e-9)
aper = lambda y: math.radians(lerp(66, 47, smooth((y - .47) / .30)) if y < .77 else lerp(47, 40, smooth((y - .77) / .18)))
def cam(a, h): # a: -1 lembo destro ... 1 lembo sinistro (dietro in mezzo); h: 0 orlo ... 1 collo
    y0 = .452 - .030 * math.cos(math.pi * a) * 1 + .012; y = lerp(y0, .952, h); r = prof(max(.533, min(.957, y))) + .015 + .020 * (1 - smooth((y - .45) / .30)); A0 = aper(y); an = lerp(A0, 2 * math.pi - A0, (a + 1) / 2)
    pie = .0055 * math.sin(an * 7 + y * 21) * (1 - .6 * smooth((y - .75) / .2)) + .0040 * math.sin(an * 12 - y * 33 + 1.0); r += pie * smooth(min(1, (1 - abs(a)) * 5)) + .006 * (1 - smooth((1 - abs(a)) * 9)); return V(-math.sin(an) * r, y, math.cos(an) * r * .86)
NA, NH = 60, 18; o = mesh('camicia', *grid([[cam(2 * i / NA - 1, j / NH) for i in range(NA + 1)] for j in range(NH + 1)], False), m_t); mo = o.modifiers.new('s', 'SOLIDIFY'); mo.thickness = .0085; mo.offset = -1; bake(o)
den = lambda x, y, z, k=0: mix(mix(jeans, hexc('#5a7cbc'), .30 + .55 * noise.noise(V(x * 14, y * 9, z * 14)) + k), hexc('#a9c1ee'), max(0, noise.noise(V(x * 60, y * 60, z * 60))) * .30)
tinta(o, den); PZ['camicia'] = ('busto', .06)
for s in (-1, 1): # i due lembi: una striscia piu' spessa con le cuciture
    P = [cam(s * .985, h) for h in (0, .12, .25, .4, .55, .7, .85, .97)]; o = sweep('lembo', P, lambda t: .0066, m_t, 2.6, lambda q: V(q.x * .6, 0, 1), 8, 4); tinta(o, lambda x, y, z: den(x, y, z, .12)); PZ[o.name] = ('busto', .06)
for h in (.10, .27, .44, .61, .78): p = cam(-.985, h); n_ = V(p.x * .5, 0, 1).normalized(); o = ell('bottone', p + n_ * .0085, (.0105, .0105, .0055), m_t, (0, math.atan2(n_.x, n_.z), 0), 14); tinta(o, lambda x, y, z: hexc('#f3efe6')); PZ[o.name] = ('busto', .7)
R_ = [[(lambda p: p + V(p.x * .5, 0, 1).normalized() * .0055)(cam(lerp(.70, .905, i / 6), lerp(.72, .56, j / 6) + (.020 * abs(i / 3 - 1) if j == 6 else 0))) for i in range(7)] for j in range(7)]; o = mesh('taschino', *grid(R_, False), m_t); mo = o.modifiers.new('s', 'SOLIDIFY'); mo.thickness = .006; mo.offset = 0; bake(o); tinta(o, lambda x, y, z: den(x, y, z, .16)); PZ['taschino'] = ('busto', .06)
def collo_(th, w): # il colletto: th da dietro (0) al davanti (1), w dalla piega (0) alla punta (1); solo il lato sinistro, l'altro e' specchiato
    a = math.pi - th * (math.pi - math.radians(36)); b = V(math.sin(a) * .098, .976 - .034 * th ** 2, math.cos(a) * .088 - .004); fu = V(math.sin(a), 0, math.cos(a)); L = .052 + .040 * smooth((th - .55) / .45); return b + fu * (.012 * math.sin(math.pi * min(1, w * .7)) + .044 * w) + V(0, .010 * math.sin(math.pi * w) - L * w ** 1.25, .010 * w * th) + V(.018 * w * smooth((th - .7) / .3), 0, 0)
for s in (-1, 1): R_ = [[(lambda p: V(p.x * s, p.y, p.z))(collo_(i / 16, j / 6)) for i in range(17)] for j in range(7)]; o = mesh('col', *grid(R_, False), m_t); mo = o.modifiers.new('s', 'SOLIDIFY'); mo.thickness = .008; mo.offset = 0; bake(o); tinta(o, lambda x, y, z: den(x, y, z, .10)); PZ[o.name] = ('busto', .06)
# le braccia (con la mano dei piloti), le maniche arrotolate sopra il gomito
for s in (-1, 1):
    o = arm(s, skin); import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); S_ = Vector((s * .13, 0, .905)); d_ = Vector((s * .105, .012, -.105)).normalized(); bmesh.ops.delete(bm, geom=[v for v in bm.verts if (v.co - S_).dot(d_) < .120], context='VERTS'); bm.to_mesh(o.data); bm.free()
    tinta(o, lambda x, y, z: mix(sk, hexc('#c98a5e'), .35 * max(0, noise.noise(V(x, y, z) * 40)))); PZ[o.name] = ('braccio', .25); n = sd(s)
    o = sweep('manica' + n, [(s * .100, .898, -.002), (s * .158, .872, -.004), (s * .214, .818, -.008), (s * .250, .780, -.010)], lambda t: lerp(.068, .060, t) + .0035 * math.sin(t * 17) , m_t, 1.0, None, 26, 8); folds(o, .006, 3 + s); tinta(o, den); PZ[o.name] = ('manica', .06)
    for k, (q, r_, th) in enumerate((((.236, .795, -.010), .0605, .0135), ((.251, .780, -.010), .0600, .0150), ((.264, .766, -.010), .0570, .0125))): o = torus('risvolto_m%d' % k + n, (s * q[0], q[1], q[2]), r_, r_, th, m_t, V(0, 1, 0).rotation_difference(V(s * .7, -.72, 0).normalized()).to_euler(), 30, 9); tinta(o, lambda x, y, z: mix(den(x, y, z), hexc('#c4d5f4'), .42)); PZ[o.name] = ('manica', .06)
# pantaloni scuri con il risvolto, cintura, scarpe di cuoio
B_ = [ell('b', (0, .520, 0), (.158, .080, .134))] + [sweep('g', [(s * .077, .515, 0), (s * .090, .345, .006), (s * .098, .170, -.006), (s * .100, .105, -.014)], (.083, .066)) for s in (-1, 1)]; o = fuse('calzoni', B_, .0072, 5, m_t); folds(o, .0065, 5); jn = lambda x, y, z, k=0: mix(scuro_, hexc('#5b6478'), .25 + .5 * noise.noise(V(x * 18, y * 10, z * 18)) + k); tinta(o, jn); PZ['calzoni'] = ('gambe', .06)
for s in (-1, 1): o = torus('orlo' + sd(s), (s * .100, .108, -.014), .0675, .0675, .0135, m_t, (0, 0, 0), 30, 9); tinta(o, lambda x, y, z: jn(x, y, z, .35)); PZ[o.name] = ('gambe', .06)
ks = set(bpy.context.scene.objects)
for s in (-1, 1): shoe(s, mat('cuoio', '#8a5631', .4, .5), mat('cuoio_2', '#5a3820', .4, .5), sole=mat('suola_', '#efe3cc', .6, .1))
for o in bpy.context.scene.objects:
    if o not in ks: PZ[o.name] = ('caviglia' + ('_L' if o.name.split('.')[0].endswith('_L') else '_R'), .4)
# ================= OSSA E PESI =================
GI = {'bacino': (0, .530, 0), 'schiena': (0, .655, -.006), 'petto': (0, .785, -.008), 'collo': (0, .925, -.010), 'testa': (0, .990, -.006)}
for s, n in ((1, '_L'), (-1, '_R')): GI.update({'spalla' + n: (s * .140, .888, -.004), 'gomito' + n: (s * .258, .768, -.010), 'polso' + n: (s * .350, .585, .042), 'anca' + n: (s * .080, .510, 0), 'ginocchio' + n: (s * .094, .310, .006), 'caviglia' + n: (s * .100, .100, -.016)}); GI['palp' + n] = PALP['palp' + n]
GENI = {'bacino': None, 'schiena': 'bacino', 'petto': 'schiena', 'collo': 'petto', 'testa': 'collo'}
for n in ('_L', '_R'): GENI.update({'spalla' + n: 'petto', 'gomito' + n: 'spalla' + n, 'polso' + n: 'gomito' + n, 'anca' + n: 'bacino', 'ginocchio' + n: 'anca' + n, 'caviglia' + n: 'ginocchio' + n, 'palp' + n: 'testa'})
OSSA = list(GENI); IO = {n: i for i, n in enumerate(OSSA)}; J = {n: np.array(p) for n, p in GI.items()}
S_ = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def pesi(P, che):
    n = len(P); W_ = np.zeros((n, len(OSSA))); x, y = P[:, 0], P[:, 1]; w = lambda b: W_[:, IO[b]]
    def put(b, v): W_[:, IO[b]] += v
    lato = np.where(x >= 0, 1, 0)
    if che in ('busto', 'manica'):
        a, b = S_(.560, .690, y), S_(.700, .840, y); tor = [('bacino', 1 - a), ('schiena', a * (1 - b)), ('petto', a * b)]
        if che == 'busto': c = S_(.118, .185, abs(x)) * S_(.770, .850, y) * .80
        for s, m in ((1, '_L'), (-1, '_R')):
            A, B = J['spalla' + m], J['gomito' + m]; L = np.linalg.norm(B - A); tt = ((P - A) @ (B - A)) / L / L; meta = lato == (1 if s > 0 else 0)
            if che == 'manica': c = S_(-.35, .30, tt); g = S_(.72, 1.25, tt) * .75; put('spalla' + m, meta * c * (1 - g)); put('gomito' + m, meta * c * g)
            else: put('spalla' + m, meta * c)
        for b_, v in tor: put(b_, v * (1 - c))
    elif che == 'braccio':
        for s, m in ((1, '_L'), (-1, '_R')):
            A, B, D = J['spalla' + m], J['gomito' + m], J['polso' + m]; tt = ((P - A) @ (B - A)) / np.dot(B - A, B - A); u = ((P - B) @ (D - B)) / np.dot(D - B, D - B); meta = lato == (1 if s > 0 else 0); g = S_(.78, 1.22, tt); h = S_(.84, 1.06, u); put('spalla' + m, meta * (1 - g)); put('gomito' + m, meta * g * (1 - h)); put('polso' + m, meta * g * h)
    elif che == 'gambe':
        mz = np.clip(.5 + x / .05, 0, 1) * S_(.44, .47, y) + (x >= 0) * (1 - S_(.44, .47, y)); a, b, c = S_(.560, .455, y) if False else 1 - S_(.455, .560, y), 1 - S_(.250, .365, y), 1 - S_(.085, .150, y)
        put('bacino', 1 - a)
        for m, q in (('_L', mz), ('_R', 1 - mz)): put('anca' + m, q * a * (1 - b)); put('ginocchio' + m, q * a * b * (1 - c * .7)); put('caviglia' + m, q * a * b * c * .7)
    elif che == 'collo': a = S_(.90, .985, y); put('petto', (1 - a) * .7); put('collo', .3 + .2 * a); put('testa', .5 * a)
    else: put(che, 1.0)
    return W_ / W_.sum(1, keepdims=True)
# ================= USCITA: due pelli (tutto; il davanti della maglietta), colori con le ombre degli angoli =================
TRI = {'testa': 2300, 'barba': 0, 'ciocca': 0, 'baffo': 0, 'stampa': 0, 'orecchio': 300, 'camicia': 2200, 'calzoni': 1100, 'braccio': 800, 'manica': 300, 'collo': 60, 'colletto': 160, 'col': 170, 'occhio': 140, 'iride': 200, 'pupilla': 80, 'riflesso_a': 24, 'riflesso_b': 16, 'sopracciglio': 170,
    'palp': 0, 'palpebra': 90, 'ciglia': 110, 'ciglia_sotto': 50, 'ciglia_piega': 40, 'cil': 0, 'scarpa': 380, 'suola': 150, 'riga_suola': 112, 'puntale': 110, 'collarino': 130, 'laccio': 44, 'fascia': 44, 'risvolto_m': 150, 'orlo': 150, 'bottone': 40, 'lembo': 110, 'taschino': 80, 'labbro': 150, 'denti': 90, 'bocca': 90, 'lingua': 60, 'narice': 30}
quali = [o for o in bpy.context.scene.objects if o.type == 'MESH' and o.name in PZ]; print('OGGETTI senza posto', [o.name for o in bpy.context.scene.objects if o.type == 'MESH' and o.name not in PZ])
def base_col(o):
    me = o.data; m = me.materials[0]; p = _principled(m).inputs; a = me.color_attributes.get('Col'); usa = a and (any(n.type == 'VERTEX_COLOR' for n in m.node_tree.nodes) or o.name in PZ and m in (skin,)); n = len(me.vertices)
    if usa: c = np.empty(n * 4, np.float32); a.data.foreach_get('color', c); return c.reshape(-1, 4)[:, :3]
    return np.tile(np.array(p['Base Color'].default_value[:3], np.float32), (n, 1))
parti = []
for o in quali:
    chi = o.name.split('.')[0]; chiave = next((k for k in sorted(TRI, key=len, reverse=True) if chi.startswith(k)), None); c = base_col(o); a = o.data.color_attributes.get('Col'); a and o.data.color_attributes.remove(a); a = o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([c, np.ones((len(c), 1), np.float32)], 1).ravel())
    nt_ = sum(len(p.vertices) - 2 for p in o.data.polygons); lim = TRI.get(chiave, 160) or nt_
    if nt_ > lim * 1.1: d = o.modifiers.new('d', 'DECIMATE'); d.ratio = lim / nt_; bake(o)
    me = o.data; me.calc_loop_triangles(); n = len(me.vertices); P = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', P); P = P.reshape(-1, 3); N = np.empty(n * 3, np.float32); me.vertices.foreach_get('normal', N); N = N.reshape(-1, 3); I = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', I)
    c = np.empty(n * 4, np.float32); me.color_attributes['Col'].data.foreach_get('color', c); c = c.reshape(-1, 4)[:, :3]; g = lambda q: np.stack([q[:, 0], q[:, 2], -q[:, 1]], 1); P, N = g(P), g(N); parti.append((o.name, P, N, c, I.reshape(-1, 3), PZ[o.name]))
tuttoP = np.concatenate([p[1] for p in parti if not p[0].startswith(('palp', 'cil'))]); ii, k = [], 0
for p in parti:
    if p[0].startswith(('palp', 'cil')): continue
    ii.append(p[4] + k); k += len(p[1])
TT = BVHTree.FromPolygons([tuple(p) for p in tuttoP], [tuple(int(a) for a in f) for f in np.concatenate(ii)]); GG = np.random.default_rng(3); D40 = GG.normal(size=(36, 3)); D40 /= np.linalg.norm(D40, axis=1, keepdims=True)
def ao(P, N):
    r = np.ones(len(P), np.float32)
    for i, (p, n) in enumerate(zip(P, N)):
        D = D40 * np.sign(D40 @ n)[:, None] + n * .35; o_ = Vector(p + n * .004); h = 0.0
        for d in D:
            q = TT.ray_cast(o_, Vector(d), .16)[3]
            if q is not None: h += 1 - q / .16
        r[i] = 1 - h / len(D)
    return r
def pacco(L):
    P = np.concatenate([p[1] for p in L]); N = np.concatenate([p[2] for p in L]); C_ = np.concatenate([p[3] for p in L]); W_ = np.concatenate([pesi(p[1], p[5][0]) for p in L]); GL = np.concatenate([np.full(len(p[1]), p[5][1], np.float32) for p in L]); I, k = [], 0
    for p in L: I.append(p[4] + k); k += len(p[1])
    I = np.concatenate(I); occ = np.concatenate([np.ones(len(p[1]), np.float32) if p[0].startswith(('occhio', 'iride', 'pupilla', 'riflesso', 'palp', 'cil', 'denti')) else np.maximum(ao(p[1], p[2]), .74 if p[0].startswith('braccio') else 0) for p in L]); occ = np.clip(.30 + .78 * occ, 0, 1)[:, None]; C_ = C_ * (occ ** np.array([.85, 1.0, 1.08]))
    s = np.where(C_ <= .0031308, C_ * 12.92, 1.055 * np.maximum(C_, 1e-6) ** (1 / 2.4) - .055); col = np.concatenate([np.clip(s, 0, 1), np.clip(GL / 2, 0, 1)[:, None]], 1); lo, hi = P.min(0), P.max(0); j = np.argsort(-W_, 1)[:, :4]; w = np.take_along_axis(W_, j, 1); w /= w.sum(1, keepdims=True); w8 = np.round(w * 255).astype(int); w8[:, 0] += 255 - w8.sum(1)
    b = lambda a: base64.b64encode(a.tobytes()).decode(); return dict(n=len(P), lo=[round(float(x), 5) for x in lo], hi=[round(float(x), 5) for x in hi], p=b(np.round((P - lo) / (hi - lo) * 65535).astype(np.uint16)), N=b(np.round(N * 127).astype(np.int8)), c=b(np.round(col * 255).astype(np.uint8)), b=b(j.astype(np.uint8)), w=b(w8.astype(np.uint8)), i=b(I.astype(np.uint16).ravel()), tri=len(I)), P
A, _ = pacco([p for p in parti if p[0] != 'stampa']); T_, Pt = pacco([p for p in parti if p[0] == 'stampa']); uv = np.stack([(Pt[:, 0] + SX) / (2 * SX), (Pt[:, 1] - SY0) / (SY1 - SY0)], 1); T_['u'] = base64.b64encode(np.round(np.clip(uv, 0, 1) * 65535).astype(np.uint16).tobytes()).decode()
open(FUORI, 'w', encoding='utf-8').write('// fatto da art/blender/omino.py\nexport default ' + json.dumps(dict(ossa=[[n, OSSA.index(GENI[n]) if GENI[n] else -1, [round(float(x), 4) for x in GI[n]]] for n in OSSA], corpo=A, stampa=T_), separators=(',', ':')) + ';\n'); print('PER PARTE', sorted(((sum(len(p[4]) for p in parti if p[0].split('.')[0].rstrip('_LR') == k), k) for k in {p[0].split('.')[0].rstrip('_LR') for p in parti}), reverse=True)[:22]); print('RISULTATO vertici', A['n'], 'triangoli', A['tri'], 'stampa', T_['tri'], 'byte', os.path.getsize(FUORI))
# ================= FOTO =================
for o in list(bpy.context.scene.objects):
    if o.type == 'MESH' and o.name.startswith(('palp', 'cil')): bpy.data.objects.remove(o)
for o in bpy.context.scene.objects:
    if o.type == 'MESH':
        m = o.data.materials[0]
        if o.data.color_attributes.get('Col') and not any(n.type == 'VERTEX_COLOR' for n in m.node_tree.nodes): nt = m.node_tree; a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; nt.links.new(a.outputs['Color'], _principled(m).inputs['Base Color'])
col, lo, hi = gather('omino'); c, r, cam_ = studio(lo, hi, '#c9a06a'); shot(cam_, c, (-.35, -1, .10), r * 4.4, FOTO + '/om_fronte.png', (560, 810)); shot(cam_, c, (.9, .5, .15), r * 4.4, FOTO + '/om_retro.png', (560, 810)); c2 = Vector((0, 0, 1.20)); shot(cam_, c2, (-.25, -1, .03), r * 1.75, FOTO + '/om_volto.png', (720, 720)); shot(cam_, c2, (-1, -.55, .05), r * 1.75, FOTO + '/om_lato.png', (720, 720))
