"""Il draghetto delle Fiabe di Carta (game/draghetto.js): nasce per ultimo, tra i pulcini, da un uovo a scaglie di carta posato su un libricino. Disegno nostro: pelle verdemare a
grani, pancia crema, guance arancioni e ciuffo giallo come le calopsite di casa, ali fatte con una pagina di libro piegata a ventaglio (le muove il gioco, qui c'e' la pagina).
Una pelle sola con le ossa (corpo, testa, coda in due); le braccia, la mandibola e il ciuffo a parte.
blender --background --python draghetto.py -- cartella_uscita [campioni] [prova]
Scrive draghetto.json (forme e pesi), draghetto.webp (colore) e draghetto_n.webp (rilievo)."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nidi_forno.py'), encoding='utf-8').read())
PROVA_ = 'prova' in ARG; PASSO = .0095 if PROVA_ else .0070; FW, FH = 1024, 512 # il foglio: a sinistra la pelle, a destra uovo, pagina delle ali, libricino, ciuffo
# ================= LE FORME: distanze che si fondono una nell'altra =================
A3 = lambda *q: np.array(q, float)
def ell_(X, Y, Z, c, r): x, y, z = X - c[0], Y - c[1], Z - c[2]; a = np.sqrt((x / r[0]) ** 2 + (y / r[1]) ** 2 + (z / r[2]) ** 2); b = np.sqrt((x / r[0] ** 2) ** 2 + (y / r[1] ** 2) ** 2 + (z / r[2] ** 2) ** 2); return a * (a - 1) / np.maximum(b, 1e-6)
def ellr(X, Y, Z, c, E, r): x, y, z = X - c[0], Y - c[1], Z - c[2]; p = [x * e[0] + y * e[1] + z * e[2] for e in E]; return ell_(*p, (0, 0, 0), r)
def cap_(X, Y, Z, a, b, r0, r1): a, b = A3(*a), A3(*b); d = b - a; t = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1] + (Z - a[2]) * d[2]) / (d @ d), 0, 1); return np.sqrt((X - a[0] - t * d[0]) ** 2 + (Y - a[1] - t * d[1]) ** 2 + (Z - a[2] - t * d[2]) ** 2) - (r0 + (r1 - r0) * t)
def fus(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def tag(a, b, k): return -fus(-a, -b, k)
OC, OR, OD = A3(.134, .932, .146), .088, vN(A3(.40, .05, .91)); OA = vN(OD + A3(.06, -.20, 0)) # l'occhio: centro, raggio, dove guarda
CODA = [((0, .20, -.14), .130), ((0, .118, -.31), .098), ((.045, .080, -.47), .067), ((.135, .078, -.60), .045), ((.232, .118, -.67), .029), ((.292, .180, -.685), .016)]
CRESTA = [(0, 1.135, -.075, .050), (0, 1.075, -.175, .062), (0, .965, -.232, .066), (0, .835, -.205, .060), (0, .700, -.180, .058), (0, .560, -.220, .064), (0, .425, -.252, .066), (0, .300, -.285, .060), (0, .235, -.375, .050), (.022, .170, -.468, .040), (.080, .142, -.555, .030), (.150, .135, -.625, .022)]
bocca_ = lambda x, z: .799 + .95 * x * x + .10 * np.clip(.30 - z, -.1, .3) # la linea della bocca: un sorriso
ZB = .135
def dentro_bocca(X, Y, Z): return np.maximum(Y - bocca_(X, Z), ZB - Z)
def muso(X, Y, Z): # la testa intera, senza occhi
    x = np.abs(X); d = ell_(x, Y, Z, (0, .905, -.005), (.247, .218, .232)); d = fus(d, ell_(x, Y, Z, (0, .836, .205), (.150, .097, .148)), .13); d = fus(d, ell_(x, Y, Z, (.158, .838, .085), (.090, .080, .095)), .07); d = fus(d, ell_(x, Y, Z, (0, .866, .300), (.092, .056, .062)), .05)
    d = fus(d, ell_(x, Y, Z, (.044, .893, .333), (.024, .020, .024)), .022); return tag(d, -(np.sqrt((x - .050) ** 2 + (Y - .899) ** 2 + (Z - .357) ** 2) - .0115), .012)
def orecchie(X, Y, Z): x = np.abs(X); a = vN(A3(.80, .34, -.50)); n = vN(np.cross(a, (0, 1, .15))); b = np.cross(n, a); return ellr(x, Y, Z, (.292, .948, -.090), (a, b, n), (.118, .060, .019))
def corna(X, Y, Z): x = np.abs(X); return fus(cap_(x, Y, Z, (.112, 1.075, -.050), (.142, 1.160, -.075), .036, .026), cap_(x, Y, Z, (.142, 1.160, -.075), (.158, 1.232, -.122), .026, .010), .02)
def palpebre(X, Y, Z): x = np.abs(X); q = [x - OC[0], Y - OC[1], Z - OC[2]]; r = np.sqrt(sum(a * a for a in q)); s = sum(a * b for a, b in zip(q, OA)); return tag(np.maximum(r - (OR + .013), -(r - OR * .90)), s - math.cos(math.radians(61)) * r, .010)
def cresta(X, Y, Z): return np.minimum.reduce([ellr((X - c[0]) * 1. + c[0], Y, Z, (c[0], c[1], c[2]), ((1, 0, 0), vN(A3(0, *(vN(A3(c[1] - .72, c[2] + .02)) * (1, 1)))), vN(np.cross((1, 0, 0), A3(0, *vN(A3(c[1] - .72, c[2] + .02)))))), (.0125, c[3], c[3] * .62)) for c in CRESTA])
def braccia(X, Y, Z):
    x = np.abs(X); d = fus(cap_(x, Y, Z, (.168, .528, .058), (.240, .440, .122), .056, .044), cap_(x, Y, Z, (.240, .440, .122), (.150, .420, .278), .043, .033), .03); d = fus(d, ell_(x, Y, Z, (.138, .419, .298), (.041, .032, .041)), .025)
    for q in ((.108, .404, .342), (.138, .398, .350), (.167, .405, .340)): d = fus(d, cap_(x, Y, Z, (.138, .417, .304), q, .021, .014), .012)
    return d
def gambe(X, Y, Z):
    x = np.abs(X); d = fus(ell_(x, Y, Z, (.180, .180, .020), (.108, .148, .158)), cap_(x, Y, Z, (.178, .052, .030), (.202, .044, .180), .050, .054), .05)
    for q in ((.152, .036, .236), (.204, .037, .254), (.252, .036, .230)): d = fus(d, cap_(x, Y, Z, (.200, .044, .175), q, .044, .031), .018)
    return d
def coda(X, Y, Z):
    d = None
    for (a, r), (b, q) in zip(CODA, CODA[1:]): c = cap_(X, Y, Z, a, b, r, q); d = c if d is None else fus(d, c, .05)
    return d
def tronco(X, Y, Z): x = np.abs(X); d = ell_(x, Y, Z, (0, .360, -.020), (.232, .285, .215)); d = fus(d, ell_(x, Y, Z, (0, .300, .062), (.205, .222, .180)), .08); return fus(d, cap_(x, Y, Z, (0, .545, .000), (0, .775, .010), .152, .132), .11)
def pancia_(X, Y, Z): return np.clip(1 - np.abs(X) / (.150 - .10 * np.clip((Y - .46) / .34, 0, 1) ** 1.2 + .02 * np.clip((.25 - Y) / .2, 0, 1)), 0, 1) * (Z > -.05) # quanto si e' in mezzo alla pancia
def artigli(X, Y, Z):
    x = np.abs(X); d = np.full(x.shape, 9., x.dtype)
    for a, b, r in (((.152, .040, .258), (.150, .022, .292), .014), ((.204, .041, .277), (.206, .022, .312), .015), ((.252, .040, .252), (.258, .022, .284), .014), ((.084, .808, .3155), (.0855, .772, .3285), .0125)): d = np.minimum(d, cap_(x, Y, Z, a, b, r, .003)) # le ultime: due dentini che sporgono
    return d
def unghie(X, Y, Z): return np.minimum.reduce([cap_(np.abs(X), Y, Z, a, b, .0085, .003) for a, b in (((.108, .402, .350), (.103, .388, .370)), ((.138, .396, .359), (.137, .381, .379)), ((.167, .402, .348), (.171, .388, .367)))])
def braccio(X, Y, Z): return np.minimum(braccia(X, Y, Z), unghie(X, Y, Z)) # uno solo, quello con x > 0: gira intorno alla spalla
def pelle(X, Y, Z): # tutto tranne la mandibola e le braccia
    t = tag(muso(X, Y, Z), -dentro_bocca(X, Y, Z), .003); t = fus(t, palpebre(X, Y, Z), .020); t = fus(t, orecchie(X, Y, Z), .022); t = fus(t, corna(X, Y, Z), .010); c = tronco(X, Y, Z); p = pancia_(X, Y, Z); onda = np.abs((Y + .28 * X * X) / .056 % 1 - .5) * 2; c = c + .0050 * sm(.72, 1., onda) * sm(0, .25, p)
    c = fus(c, gambe(X, Y, Z), .045); c = fus(c, coda(X, Y, Z), .08); d = fus(c, t, .045); d = fus(d, cresta(X, Y, Z), .012); return np.minimum(d, artigli(X, Y, Z))
def mandibola(X, Y, Z): m = muso(X, Y, Z); g = Y - bocca_(X, Z) + .0035; d = np.minimum(tag(m, np.maximum(g, ZB + .0005 - Z), .004), np.maximum(m + .007, np.maximum(g + .006, ZB - .035 - Z))); return fus(d, ell_(X, Y, Z, (0, .7955, .215), (.058, .013, .100)), .008)
def rete_(f, lo, hi, h): # la superficie dove f = 0: un punto per casella, tutto in numpy
    lo, hi = A3(*lo), A3(*hi); n = np.ceil((hi - lo) / h).astype(int) + 1; ax = [(lo[i] + h * np.arange(n[i])).astype(np.float32) for i in range(3)]; F = np.empty(n, np.float32)
    for i in range(0, n[0], 24): F[i:i + 24] = f(*np.meshgrid(ax[0][i:i + 24], ax[1], ax[2], indexing='ij'))
    m = n - 1; idx = lambda J: (J[:, 0] * m[1] + J[:, 1]) * m[2] + J[:, 2]; S, K = np.zeros((m.prod(), 3)), np.zeros(m.prod()); ed = []
    for a in range(3):
        G = np.moveaxis(F, a, 0); u, v = G[:-1], G[1:]; M = (u < 0) != (v < 0); t = u / np.where(M, u - v, 1); I = np.argwhere(np.moveaxis(M, 0, a)); q = tuple(I.T); p = I.astype(float); p[:, a] += np.moveaxis(t, 0, a)[q]; b, c = (a + 1) % 3, (a + 2) % 3; L, ok = [], np.ones(len(I), bool)
        for db, dc in ((1, 1), (0, 1), (0, 0), (1, 0)): J = I.copy(); J[:, b] -= db; J[:, c] -= dc; g = (J >= 0).all(1) & (J < m).all(1); k = idx(J); np.add.at(S, k[g], p[g]); np.add.at(K, k[g], 1); L.append(k); ok &= g
        ed.append((np.stack(L, 1)[ok], np.moveaxis(u < 0, 0, a)[q][ok]))
    V = np.flatnonzero(K); ID = np.full(len(K), -1); ID[V] = np.arange(len(V)); P = lo + h * S[V] / K[V][:, None]; Q = np.concatenate([np.where(d[:, None], q, q[:, ::-1]) for q, d in ed]); return P, ID[Q]
def verso_fuori(f, P, e=.004): p = P.T; return vN(np.stack([f(*(p + e * np.eye(3)[i][:, None])) - f(*(p - e * np.eye(3)[i][:, None])) for i in range(3)], 1))
# ================= I COLORI =================
T_ = {k: al(esa(v)) for k, v in dict(pelle='#84aa9e', scura='#527f77', chiara='#adc7b6', pancia='#e9dfc2', solco='#c9b992', guancia='#e5a580', corno='#e6d8b6', punta='#b9a27a', dentro='#a85a5c', gola='#5e2a30', lingua='#cf8583', artiglio='#eadfc6', cresta='#e2cf8e', orecchio='#d9b39a').items()}
def fr(P, k): p = P * k; i = np.floor(p).astype(int); f = p - i; f = f * f * (3 - 2 * f); h = lambda a, b, c: np.sin((i[:, 0] + a) * 127.1 + (i[:, 1] + b) * 311.7 + (i[:, 2] + c) * 74.7) * 43758.5453 % 1; q = 0; # rumore morbido nello spazio, 0..1
def fr(P, k):
    p = P * k; i = np.floor(p).astype(int); f = p - i; f = f * f * (3 - 2 * f); s = 0.
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): s = s + (np.sin((i[:, 0] + a) * 127.1 + (i[:, 1] + b) * 311.7 + (i[:, 2] + c) * 74.7) * 43758.5453 % 1) * (f[:, 0] if a else 1 - f[:, 0]) * (f[:, 1] if b else 1 - f[:, 1]) * (f[:, 2] if c else 1 - f[:, 2])
    return s
def colori(P, quale): # colore, e quanto sono grandi i grani della pelle (0 = liscio)
    X, Y, Z = P.T; x = np.abs(X); n1, n2 = fr(P + 5, 7.), fr(P + 9, 22.); mx = lambda c, t, k: c + (T_[t] - c) * np.broadcast_to(np.clip(k, 0, 1), (len(P),))[:, None]; c = np.repeat(T_['pelle'][None], len(P), 0); c = mx(c, 'scura', .75 * sm(-.02, -.24, Z + .10 * (n1 - .5)) * sm(.02, .20, Y) + .35 * sm(1.02, 1.12, Y)); c = mx(c, 'chiara', .55 * sm(.45, .75, n1) + .3 * sm(.5, .8, n2)); c = mx(c, 'chiara', .7 * sm(.10, .30, Z) * sm(.74, .82, Y) * sm(.20, .05, x))
    if quale == 'pelle':
        p = pancia_(X, Y, Z) * (tronco(X, Y, Z) < .02) * sm(.80, .74, Y); onda = np.abs((Y + .28 * X * X) / .056 % 1 - .5) * 2; c = mx(c, 'pancia', sm(.02, .22, p)); c = mx(c, 'solco', .8 * sm(.60, 1., onda) * sm(.05, .3, p)); so = sm(.03, .0, coda(X, Y, Z)) * sm(-.22, -.30, Z) * sm(.02, -.05, Y - np.interp(-Z, [.14, .31, .47, .60, .70], [.13, .07, .045, .055, .11])); c = mx(c, 'pancia', .8 * so)
        for (a, b, r) in ((.206, .846, .066),): d = np.sqrt((x - a) ** 2 + (Y - b) ** 2 + (Z - .112) ** 2); c = mx(c, 'guancia', .92 * sm(r * 1.45, r * .45, d + .008 * (n2 - .5)))
        k = orecchie(X, Y, Z); q = np.stack([x, Y, Z], 1) - A3(.292, .948, -.090); a = vN(A3(.80, .34, -.50)); n = vN(np.cross(a, (0, 1, .15))); b = np.cross(n, a); c = mx(c, 'orecchio', .85 * sm(.012, .0, k) * sm(.0, .006, q @ n) * sm(.80, .35, ((q @ a - .02) / .100) ** 2 + ((q @ b) / .050) ** 2)); k = corna(X, Y, Z); c = mx(c, 'corno', sm(.006, .0, k)); c = mx(c, 'punta', .7 * sm(.004, .0, k) * sm(.5, 1., np.abs((Y * 1.0 - 1.08) / .034 % 1 - .5) * 2)); c = mx(c, 'cresta', sm(.010, .002, cresta(X, Y, Z)) * .9); c = mx(c, 'artiglio', sm(.004, .001, artigli(X, Y, Z)))
        q = -dentro_bocca(X, Y, Z); m = muso(X, Y, Z); k = (np.abs(q) < .010) & (m < -.014 - .032 * sm(ZB + .014, ZB + .004, Z)) & (Z > .06); c = np.where(k[:, None], T_['dentro'] + (T_['gola'] - T_['dentro']) * sm(-.02, -.07, m)[:, None], c); l = palpebre(X, Y, Z); c = mx(c, 'scura', .55 * sm(.008, .0, l)); na = np.sqrt((x - .050) ** 2 + (Y - .899) ** 2 + (Z - .357) ** 2); c = mx(c, 'gola', .85 * sm(.018, .009, na))
        g = sm(.0, .02, orecchie(X, Y, Z)) * sm(.0, .01, corna(X, Y, Z)) * sm(.0, .008, cresta(X, Y, Z)) * sm(.0, .006, artigli(X, Y, Z)) * (1 - sm(.02, .2, p) * .85) * (1 - k * 1.) * (1 - .62 * sm(.70, .80, Y) * sm(-.10, .12, Z)); return np.clip(c, 0, 1), g
    if quale == 'bra': u = unghie(X, Y, Z); return np.clip(mx(mx(c, 'chiara', .45 * sm(.18, .30, Z)), 'artiglio', sm(.004, .001, u)), 0, 1), sm(.0, .006, u) * (1 - .5 * sm(.26, .32, Z))
    c = mx(c, 'chiara', .4); d = np.sqrt((x - .206) ** 2 + (Y - .846) ** 2 + (Z - .112) ** 2); c = mx(c, 'guancia', .92 * sm(.066 * 1.45, .066 * .45, d + .008 * (n2 - .5))); c = mx(c, 'pancia', .85 * sm(.10, .04, x) * sm(.79, .75, Y)); m = muso(X, Y, Z); k = m < -.010; c = np.where(k[:, None], T_['dentro'], c); li = ell_(X, Y, Z, (0, .7955, .215), (.058, .013, .100)); c = np.where((li < .004)[:, None] & k[:, None], T_['lingua'], c); return np.clip(c, 0, 1), .38 * (1. - k * 1.)
# ================= LE OSSA =================
OSSA = [('corpo', -1, (0, 0, 0)), ('testa', 0, (0, .665, -.005)), ('coda1', 0, (0, .185, -.185)), ('coda2', 2, (.050, .085, -.470)), ('braL', 0, (.170, .525, .058)), ('braR', 0, (-.170, .525, .058))]
def pesi_(P): # quanto ogni punto segue ogni osso
    X, Y, Z = P.T; t = sm(.615, .765, Y + .10 * Z); c1 = sm(-.17, -.33, Z) * sm(.34, .24, Y); c2 = sm(-.40, -.55, Z) * c1; W_ = np.stack([0 * t, t * (1 - c1), c1 - c2, c2, 0 * t, 0 * t], 1); W_[:, 0] = np.clip(1 - W_.sum(1), 0, 1); return W_ / W_.sum(1, keepdims=True)
# ================= DALLA FORMA FINE A QUELLA DEL GIOCO, E IL FORNO =================
def oggetto_(nome, P, F, C=None, G=None):
    me = bpy.data.meshes.new(nome); me.from_pydata([(p[0], -p[2], p[1]) for p in P.tolist()], [], [tuple(q) for q in F.tolist()]); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.update(); o = bpy.data.objects.new(nome, me); bpy.context.collection.objects.link(o)
    if C is not None: a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([C, np.ones((len(C), 1))], 1).astype(np.float32).ravel()); a = me.attributes.new('grana', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.asarray(G, np.float32))
    return o
def pelle_mat(): # grani irregolari come quelli di una lucertola: piu' grandi sulla schiena, quasi niente sul muso
    m = bpy.data.materials.new('pelle_'); m.use_nodes = True; T = m.node_tree; T.nodes.clear(); n = lambda t, **k: (lambda q: ([setattr(q, a, b) for a, b in k.items()], q)[1])(T.nodes.new('ShaderNode' + t)); L = T.links.new; co = n('TexCoord'); ma = n('Mapping'); ma.inputs['Scale'].default_value = (44, 44, 44); vo = n('TexVoronoi', feature='SMOOTH_F1'); vo.inputs['Smoothness'].default_value = .10; vf = n('TexVoronoi', feature='F1'); vo.inputs['Scale'].default_value = vf.inputs['Scale'].default_value = 1.; L(co.outputs['Object'], ma.inputs['Vector'])
    for q in (vo, vf): L(ma.outputs['Vector'], q.inputs['Vector'])
    no = n('TexNoise'); no.inputs['Scale'].default_value = 120.; L(co.outputs['Object'], no.inputs['Vector']); at = n('Attribute', attribute_name='Col'); gr = n('Attribute', attribute_name='grana'); r = n('MapRange', interpolation_type='SMOOTHSTEP'); r.inputs['From Min'].default_value, r.inputs['From Max'].default_value = .72, .10; L(vo.outputs['Distance'], r.inputs['Value']); mu = n('Math', operation='MULTIPLY'); L(r.outputs['Result'], mu.inputs[0]); L(gr.outputs['Fac'], mu.inputs[1]); ad = n('Math', operation='ADD'); mn = n('Math', operation='MULTIPLY'); mn.inputs[1].default_value = .16; L(no.outputs[0], mn.inputs[0]); L(mu.outputs[0], ad.inputs[0]); L(mn.outputs[0], ad.inputs[1]); bu = n('Bump'); bu.inputs['Strength'].default_value = .85; bu.inputs['Distance'].default_value = .0062; L(ad.outputs[0], bu.inputs['Height'])
    # il colore: piu' scuro tra un grano e l'altro, ogni grano un poco diverso
    s = n('MapRange'); s.inputs['To Min'].default_value, s.inputs['To Max'].default_value = .66, 1.05; L(r.outputs['Result'], s.inputs['Value']); hv = n('SeparateColor'); L(vf.outputs['Color'], hv.inputs[0]); v2 = n('MapRange'); v2.inputs['To Min'].default_value, v2.inputs['To Max'].default_value = .86, 1.12; L(hv.outputs[0], v2.inputs['Value']); m1 = n('Math', operation='MULTIPLY'); L(s.outputs['Result'], m1.inputs[0]); L(v2.outputs['Result'], m1.inputs[1]); mi = n('Mix', data_type='FLOAT'); mi.inputs[2].default_value = 1.; L(gr.outputs['Fac'], mi.inputs[0]); L(m1.outputs[0], mi.inputs[3]); vm = n('VectorMath', operation='SCALE'); L(at.outputs['Color'], vm.inputs[0]); L(mi.outputs[0], vm.inputs['Scale']); em = n('Emission'); L(vm.outputs[0], em.inputs['Color']); di = n('BsdfDiffuse'); di.inputs['Color'].default_value = (.8, .8, .8, 1); L(bu.outputs['Normal'], di.inputs['Normal']); out = n('OutputMaterial')
    def usa(q): T.links.new((em if q == 'colore' else di).outputs[0], out.inputs['Surface'])
    usa('luce'); return m, usa
def magra(o, tri): q = o.copy(); q.data = o.data.copy(); q.name = o.name + '_m'; bpy.context.collection.objects.link(q); d = q.modifiers.new('d', 'DECIMATE'); d.ratio = tri / max(1, sum(len(p.vertices) - 2 for p in q.data.polygons)); d.use_symmetry = False; bpy.context.view_layer.objects.active = q; q.select_set(True); bpy.ops.object.modifier_apply(modifier='d'); q.select_set(False); return q
sc = pulito(1.); sc.cycles.max_bounces = 3; M_, usa = pelle_mat(); ALTI, BASSI = [], []
for nome, f, lo, hi, tri in (('pelle', pelle, (-.44, -.03, -.74), (.44, 1.27, .42), 2900), ('giu', mandibola, (-.27, .64, .05), (.27, .90, .40), 260), ('bra', braccio, (.06, .33, -.03), (.34, .62, .42), 300)):
    P, F = rete_(f, lo, hi, PASSO if nome == 'pelle' else .005); C, G = colori(P, nome); o = oggetto_(nome, P, F, C, G); o.data.materials.append(M_); ALTI.append(o); b = magra(o, tri); b.data.materials.clear(); BASSI.append(b); dice(nome, len(P), 'punti fini', len(b.data.polygons), 'facce')
# le pieghe del foglio: isole larghe, poi tutte insieme nella meta' sinistra
for o in bpy.context.scene.objects: o.select_set(False)
for b in BASSI: b.select_set(True)
bpy.context.view_layer.objects.active = BASSI[0]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(72), island_margin=.010, area_weight=.3); bpy.ops.object.mode_set(mode='OBJECT')
im = bpy.data.images.new('foglio', 512, 512, alpha=True, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; T = {}
bm_ = bpy.data.materials.new('sotto'); bm_.use_nodes = True; tx = bm_.node_tree.nodes.new('ShaderNodeTexImage'); tx.image = im; bm_.node_tree.nodes.active = tx
for b in BASSI: b.data.materials.append(bm_)
def passa(tipo, quale, camp, **kw):
    usa(quale); sc.cycles.samples = camp
    for i, (a, b) in enumerate(zip(ALTI, BASSI)):
        for o in bpy.context.scene.objects: o.select_set(False); o.hide_render = o not in (a, b)
        a.select_set(True); b.select_set(True); bpy.context.view_layer.objects.active = b; bpy.ops.object.bake(type=tipo, use_selected_to_active=True, cage_extrusion=.018, max_ray_distance=.045, margin=6, use_clear=i == 0, **kw)
    return leggi(im)[..., :3]
c = passa('EMIT', 'colore', 8); l = passa('DIFFUSE', 'luce', max(24, CAMP * 4), pass_filter={'DIRECT', 'INDIRECT'}); n = passa('NORMAL', 'luce', 16, normal_space='TANGENT'); m = c.sum(-1) > 1e-5; l = l.mean(-1); dice('cotto', np.quantile(l[m], (.05, .5, .95)).round(2), 'pieno', round(float(m.mean()), 2)); to = np.clip(l / np.quantile(l[m], .9), .10, 1.10) ** .85; COL = vista_(np.clip(c * to[..., None] ** np.array((.90, 1., 1.06)), 0, 1)); NOR = np.where(m[..., None], n, (.5, .5, 1))
np.savez(os.path.join(OUT, 'pelle.npz'), COL=COL, NOR=NOR, m=m)
# ================= L'ALTRA META' DEL FOGLIO: uovo a scaglie di carta, pagina delle ali, libricino, ciuffo =================
rr = np.random.default_rng(12); FOG = np.concatenate([COL, np.ones((512, 512, 3)) * .8], 1); RIL = np.zeros((512, 512)); quadro = {} # nome -> x, y, larghezza, altezza (pixel, dal basso)
def posa(nome, x, y, C, z=None): h, w = C.shape[:2]; FOG[y:y + h, x:x + w] = np.clip(C, 0, 1); quadro[nome] = (x, y, w, h); RIL[y:y + h, x - 512:x - 512 + w] = 0 if z is None else z
def media_(a, w, h): # rimpicciolisce facendo la media
    for ax, n in ((0, h), (1, w)): a = np.moveaxis(a, ax, 0); c = np.concatenate([np.zeros((1, *a.shape[1:])), np.cumsum(a, 0)]); e = np.linspace(0, len(a), n + 1); i = np.minimum(e.astype(int), len(a) - 1); f = (e - i).reshape(-1, *[1] * (a.ndim - 1)); a = np.moveaxis(np.diff(c[i] * (1 - f) + c[i + 1] * f, axis=0) / (len(a) / n), 0, ax)
    return a
im_ = bpy.data.images.load(os.path.join(QUI_N, 'libro_strisce.webp')); im_.colorspace_settings.name = 'Non-Color'; STA = np.clip(leggi(im_)[..., :3], 0, 1).copy()
def pagina(x, y, w, h, W_, H_): return media_(STA[y:y + h, x:x + w], W_, H_)
# --- l'uovo: file di scaglie ritagliate e piegate a meta', la punta in su; quelle di sotto coprono la base di quelle di sopra
NF, NS, WU, HU = 11, 13, 512, 288; u, v = np.meshgrid((np.arange(WU) + .5) / WU, (np.arange(HU) + .5) / HU); CU, ZU = np.zeros((HU, WU, 3)), np.zeros((HU, WU)); TI = [esa(q) for q in ('#7b9d95', '#93b0a6', '#688a85', '#adc2b5', '#86a69d')]; testo_ = np.tile(pagina(300, 968, 1200, 430, 256, 92), (4, 2, 1))[:288]; gr = fbm(rr, WU, HU, 60, 34, 3)
for k in range(NF, -2, -1):
    a = (u * NS + (k % 2) * .5) % 1 - .5; i = np.floor(u * NS + (k % 2) * .5).astype(int) % NS; b = (v - (k - .15) / NF) / (1.95 / NF); w = .56 * np.clip(1 - np.clip(b, 0, 1) ** 2.1, 0, 1) ** .62; d = w - np.abs(a); m = (b >= 0) & (b <= 1) & (d > 0); t_ = rr.random((NS, 3)); q = t_[i, 0]; tin = np.array(TI)[(t_[i, 1] * 4.99).astype(int)]; scritta = q > .80; c = np.where(scritta[..., None], testo_ * esa('#fbf3df'), tin); piega = np.where(a > 0, 1.05, .90); bordo = sm(.085, .035, d) * sm(.25, .6, b); c = c * piega[..., None]; c = mesc(c, esa('#ecd9a6'), .85 * bordo); om = .52 + .48 * sm(.0, .62, b); c = c * om[..., None] * (1 + .07 * gr)[..., None]; z = .25 + .75 * sm(0, .9, b) - .35 * sm(.05, .0, d) + .12 * (.5 - np.abs(a)); CU = np.where(m[..., None], c, CU); ZU = np.where(m, z, ZU)
posa('uovo', 512, 0, CU, ZU * .020)
# --- la pagina delle ali: testo stampato, e un acquerello verdemare che dalla punta sfuma verso la spalla
WA, HA = 320, 224; c = pagina(180, 90, 1150, 805, WA, HA); u, v = np.meshgrid((np.arange(WA) + .5) / WA, (np.arange(HA) + .5) / HA); q = sm(.30, .95, u + .16 * fbm(rr, WA, HA, 6, 5, 4)); c = c * (1 - q[..., None] * .80) + q[..., None] * .80 * c * esa('#7fb7ab') * 1.12; c = c * (1 + .04 * fbm(rr, WA, HA, 40, 30, 3))[..., None]; posa('ala', 512, 288, c, .002 * fbm(rr, WA, HA, 60, 44, 3))
# --- il libricino: pelle rossa, filo d'oro, l'ombra dell'uovo che ci sta sopra; il taglio dei fogli
WL, HL_ = 192, 128; u, v = np.meshgrid((np.arange(WL) + .5) / WL, (np.arange(HL_) + .5) / HL_); f = fbm(rr, WL, HL_, 40, 27, 4); c = mesc(esa('#6e3431'), esa('#9a5148'), np.clip(.5 + .6 * f, 0, 1)); b = np.minimum(np.minimum(u, 1 - u) * 1.25, np.minimum(v, 1 - v) * .95); oro = sm(.012, .004, np.abs(b - .070)) + .7 * sm(.008, .003, np.abs(b - .098)); c = mesc(c, esa('#dcb968'), .85 * np.clip(oro, 0, 1) * (.75 + .5 * f)); c = mesc(c, esa('#c39a7c'), .6 * sm(.030, .0, b + .02 * f)); c = c * (1 - .55 * sm(.44, .20, np.hypot((u - .5) * 1.25, (v - .5) * .95)))[..., None]; posa('copertina', 832, 288, c, .004 * f)
WF, HF = 192, 40; u, v = np.meshgrid((np.arange(WF) + .5) / WF, (np.arange(HF) + .5) / HF); r = rr.random(80); s = r[(v * 38 + .4 * np.sin(u * 7)).astype(int) + 2]; c = mesc(esa('#b39b70'), esa('#efe4c9'), np.clip(.2 + .9 * s, 0, 1)) * (.72 + .28 * sm(0, .25, v) * sm(1, .75, v))[..., None]; posa('fogli', 832, 416, c, .004 * s)
c = np.ones((56, 48, 3)) * esa('#e8dcc2') * (.80 + .20 * np.linspace(0, 1, 56))[:, None, None] * (1 + .05 * fbm(rr, 48, 56, 7, 8, 3))[..., None]; posa('interno', 832, 456, c); g_ = fbm(rr, 48, 56, 9, 10, 2); posa('verde', 880, 456, np.clip(esa('#6c9f92') * (1 + .10 * g_)[..., None] + .10 * np.clip(g_ - .2, 0, 1)[..., None], 0, 1)); t_ = np.linspace(0, 1, 56)[:, None, None]; c = np.where(t_ < .35, esa('#a9bf9a') + (esa('#e3cf84') - esa('#a9bf9a')) * np.clip(t_ / .35, 0, 1), esa('#e3cf84') + (esa('#f3e8c4') - esa('#e3cf84')) * np.clip((t_ - .35) / .65, 0, 1)) * np.ones((56, 96, 3)); posa('penne', 928, 456, c * (1 + .08 * np.sin(np.linspace(0, 60, 96)))[None, :, None])
gx, gy = np.gradient(RIL, axis=1), np.gradient(RIL, axis=0); nx, ny = -gx * 185, -gy * 170; l_ = np.sqrt(nx * nx + ny * ny + 1); NF_ = np.concatenate([NOR, np.stack([nx / l_, ny / l_, 1 / l_], -1) * .5 + .5], 1)
# ================= USCITA =================
FORME, NV = {}, {}
class Forma: # pezzi di griglia messi insieme, con il posto di ogni punto nel foglio
    def __init__(s): s.P, s.N, s.U, s.I, s.k = [], [], [], [], 0
    def griglia(s, P, q, U, V, verso=None, cu=False): # q: il riquadro del foglio; U, V: da 0 a 1
        P = np.asarray(P, float); r, c = P.shape[:2]; N_ = normali(P, cu, False); U, V = np.broadcast_to(U, (r, c)), np.broadcast_to(V, (r, c)); i = np.arange(r * c).reshape(r, c); a, b, d, e = i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]; T_ = np.stack([a, b, d, a, d, e], -1).reshape(-1, 3)
        if verso is not None and (N_ * np.asarray(verso(P) if callable(verso) else verso)).sum() < 0: N_ = -N_; T_ = T_[:, ::-1]
        g = np.cross(P.reshape(-1, 3)[T_[:, 1]] - P.reshape(-1, 3)[T_[:, 0]], P.reshape(-1, 3)[T_[:, 2]] - P.reshape(-1, 3)[T_[:, 0]]); T_ = np.where(((g * N_.reshape(-1, 3)[T_[:, 0]]).sum(1) < 0)[:, None], T_[:, ::-1], T_); T_ = T_[np.linalg.norm(g, axis=1) > 1e-9]; x, y, w, h = quadro[q]; s.P.append(P.reshape(-1, 3)); s.N.append(N_.reshape(-1, 3)); s.U.append(np.stack([(x + 1 + U * (w - 2)) / FW, (y + 1 + V * (h - 2)) / FH], -1).reshape(-1, 2)); s.I.append(T_ + s.k); s.k += r * c; return s
    def dati(s): g = type('G', (), {})(); g.p, g.n, g.u, g.i = map(np.concatenate, (s.P, s.N, s.U, s.I)); g.i = g.i.ravel(); g.o = (0, 0, 0); g.c = np.full((len(g.p), 3), .8); return pacco(g)
# l'uovo in due: la coppa sotto e il cappello sopra, tagliati a zig zag
HE, RE = 1.18, .435; prof = lambda t, k=1.: (RE * k * np.sin(math.pi * t) ** .92 * (1 + .12 * np.cos(math.pi * t)), HE * (.5 - .5 * k * np.cos(math.pi * t))); NC = 26; an = np.linspace(0, math.tau, NC + 1); zig = .535 + .038 * np.where(np.arange(NC + 1) % 2, 1, -1)
def mezzo(sotto):
    F_ = Forma(); n = 8; s = np.linspace(0, 1, n)[:, None]; t0 = zig[None] * s if sotto else zig[None] + (1 - zig[None]) * s; t0 = np.clip(t0, .004, .996); giro = lambda t, k: np.stack([prof(t, k)[0] * np.sin(an), prof(t, k)[1], prof(t, k)[0] * np.cos(an)], -1); fuori = giro(t0, 1.); dentro_ = giro(t0, .94); asse = lambda P: P - A3(0, HE / 2, 0); F_.griglia(fuori, 'uovo', (an / math.tau)[None], t0, asse, True); F_.griglia(dentro_, 'interno', (an / math.tau)[None], t0 if sotto else 1 - t0, lambda P: -asse(P), True); e = -1 if sotto else 0; F_.griglia(np.stack([fuori[e], dentro_[e]]), 'interno', (an / math.tau)[None], np.array([[1.], [.8]]), (0, 1, 0) if sotto else (0, -1, 0)); return F_.dati()
FORME['coppa'], FORME['cappello'] = mezzo(True), mezzo(False)
# il libricino chiuso su cui sta l'uovo
L_, D_, T__ = 1.22, .94, .27; F_ = Forma(); e = np.array([-.5, .5]); U_, V_2 = np.array([[0, 1.]]), np.array([[0.], [1.]])
for y, s in ((T__, 1), (T__ - .05, -1), (.05, 1), (0, -1)): F_.griglia(np.stack(np.broadcast_arrays(e[None] * L_, y, -e[:, None] * D_), -1), 'copertina', U_ if y == T__ else .03 + .02 * U_, V_2 if y == T__ else .03 + .02 * V_2, (0, s, 0))
for y in (0, T__ - .05):
    for s in (-1, 1): F_.griglia(np.stack(np.broadcast_arrays(e[None] * L_, y + .05 * np.array([[0.], [1.]]), s * D_ / 2), -1), 'copertina', U_, .02 + .03 * V_2, (0, 0, s)); F_.griglia(np.stack(np.broadcast_arrays(s * L_ / 2, y + .05 * np.array([[0.], [1.]]), e[None] * D_), -1), 'copertina', U_, .02 + .03 * V_2, (s, 0, 0))
for s in (-1, 1): F_.griglia(np.stack(np.broadcast_arrays(e[None] * (L_ - .08), .05 + (T__ - .10) * np.array([[0.], [1.]]), s * (D_ / 2 - .04)), -1), 'fogli', U_, V_2, (0, 0, s)); F_.griglia(np.stack(np.broadcast_arrays(s * (L_ / 2 - .04), .05 + (T__ - .10) * np.array([[0.], [1.]]), e[None] * (D_ - .08)), -1), 'fogli', U_, V_2, (s, 0, 0))
F_.griglia(np.stack([np.array([[x, y, z] for y, z in ((0, -.47), (.02, -.515), (.135, -.535), (.25, -.515), (T__, -.47))]) for x in (-L_ / 2, L_ / 2)], 1), 'copertina', U_, np.linspace(.03, .20, 5)[:, None], (0, 0, -1)); FORME['libricino'] = F_.dati()
# il ciuffo: penne lunghe e morbide che nascono sulla fronte e si piegano indietro (l'origine e' dove si alza e si abbassa)
F_ = Forma(); RC = np.random.default_rng(4); PC = A3(0, 1.098, .045)
for i in range(15): x = RC.uniform(-1, 1); f = RC.uniform(0, 1); l = (.30 - .12 * abs(x)) * RC.uniform(.72, 1.05) * (1 - .30 * f); a = A3(.030 * x, -.030 - .02 * x * x, .040 * (f - .5)); d = vN(A3(.30 * x, 1., .12 - .5 * (1 - f))); P = np.stack([a + d * l * s + A3(.10 * x, 0, -.42) * l * s * s for s in np.linspace(0, 1, 5)]); F_.griglia(tubo(P, np.array([.007, .0125, .0125, .008, .0008]) * RC.uniform(.85, 1.2), 3, schiaccia=(.5, 1)), 'penne', np.linspace(0, 1, 4)[None], np.linspace(0, 1, 5)[:, None], None, True)
FORME['ciuffo'] = F_.dati()
def uscita(b, ossa=False): # triangoli con i punti divisi dove il foglio e' tagliato
    me = b.data; me.calc_loop_triangles(); nl = len(me.loops); vi = np.empty(nl, int); me.loops.foreach_get('vertex_index', vi); co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)[:, [0, 2, 1]] * (1, 1, -1); no = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('normal', no); no = no.reshape(-1, 3)[:, [0, 2, 1]] * (1, 1, -1); uv = np.empty(nl * 2); me.uv_layers.active.data.foreach_get('uv', uv); uv = uv.reshape(-1, 2); tr = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('loops', tr); k = np.concatenate([vi[:, None], np.round(uv * 8192).astype(int)], 1); _, ix, inv = np.unique(k, axis=0, return_index=True, return_inverse=True); g = type('G', (), {})(); g.p, g.n, g.u, g.o, g.c, g.i = co[vi[ix]], no[vi[ix]], uv[ix] * (.5, 1), (0, 0, 0), np.full((len(ix), 3), .8), inv.reshape(-1)[tr]; d = pacco(g)
    if ossa: W_ = pesi_(g.p); j = np.argsort(-W_, 1)[:, :4]; w = np.take_along_axis(W_, j, 1); w /= w.sum(1, keepdims=True); w8 = np.round(w * 255).astype(int); w8[:, 0] += 255 - w8.sum(1); d['b'], d['w'] = b64(j.astype(np.uint8)), b64(w8.astype(np.uint8))
    return d, len(ix)

for b, k in zip(BASSI, ('pelle', 'giu', 'bra')): FORME[k], NV[k] = uscita(b, k == 'pelle')
json.dump(dict(ossa=[[n, p, list(q)] for n, p, q in OSSA], ciuffo=PC.tolist(), **{k: [round((q + (1 if i < 2 else -2)) / (FW, FH)[i % 2], 5) for i, q in enumerate(quadro[k])] for k in ('ala', 'verde')}, occhi=[dict(p=[s * OC[0], OC[1], OC[2]], d=[s * OD[0], OD[1], OD[2]], r=OR) for s in (1, -1)], forme=FORME), open(os.path.join(OUT, 'draghetto.json'), 'w'), separators=(',', ':')); r = sc.render.image_settings
for n, a, q in (('', FOG, 88), ('_n', NF_, 88)): im = bpy.data.images.new('f' + n, FW, FH, alpha=False); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(np.concatenate([np.clip(a, 0, 1), np.ones((FH, FW, 1))], -1).astype(np.float32).ravel()); im.update(); im.filepath_raw = os.path.join(OUT, f'draghetto{n}.png'); im.file_format = 'PNG'; im.save(); sc.view_settings.view_transform = 'Raw'; r.file_format = 'WEBP'; r.color_mode = 'RGB'; r.quality = q; im.save_render(os.path.join(OUT, f'draghetto{n}.webp'), scene=sc)
dice('punti', NV, {k: q['n'] for k, q in FORME.items()}, os.path.getsize(os.path.join(OUT, 'draghetto.json')) // 1024, 'KB', [os.path.getsize(os.path.join(OUT, f'draghetto{n}.webp')) // 1024 for n in ('', '_n')])
# ================= FOTO DI PROVA =================
if 'senza_foto' in ARG: dice('fatto', round(time.time() - t0), 's'); os._exit(0)
sc = bpy.context.scene; [bpy.data.objects.remove(b) for b in BASSI]; [setattr(o, 'hide_render', False) for o in sc.objects]
T = M_.node_tree; p = T.nodes.new('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value = .55; em = next(q for q in T.nodes if q.type == 'EMISSION'); T.links.new(em.inputs['Color'].links[0].from_socket, p.inputs['Base Color']); di = next(q for q in T.nodes if q.type == 'BSDF_DIFFUSE'); T.links.new(di.inputs['Normal'].links[0].from_socket, p.inputs['Normal']); T.links.new(p.outputs[0], next(q for q in T.nodes if q.type == 'OUTPUT_MATERIAL').inputs['Surface'])
def liscio(nome, c, r, co=0.): m = bpy.data.materials.new(nome); m.use_nodes = True; q = next(z for z in m.node_tree.nodes if z.type == 'BSDF_PRINCIPLED'); q.inputs['Base Color'].default_value = (*al(esa(c)), 1); q.inputs['Roughness'].default_value = r; return m
def sfera(c, r, m): bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=(c[0], -c[2], c[1]), segments=32, ring_count=20); o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
bruno, nero, bianco = liscio('i', '#6b4a22', .1), liscio('p', '#0a0604', .08), liscio('b', '#ffffff', .1); bianco.node_tree.nodes[0]
for s in (1, -1): o_, d_ = OC * (s, 1, 1), OD * (s, 1, 1); sfera(o_, OR, bruno); sfera(o_ + d_ * OR * .42, OR * .70, nero); sfera(o_ + d_ * OR * .86 + A3(.020, .036, .0), OR * .20, bianco)
bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, 0)); bpy.context.object.data.materials.append(liscio('terra', '#d9cdb4', .9)); w = bpy.data.worlds.new('w') if not sc.world else sc.world; sc.world = w; w.use_nodes = True; next(q for q in w.node_tree.nodes if q.type == 'BACKGROUND').inputs[0].default_value = (.80, .84, .9, 1); su = bpy.data.objects.new('su', bpy.data.lights.new('su', 'SUN')); su.data.energy = 2.6; su.data.angle = .3; su.rotation_euler = (.75, .25, .5); bpy.context.collection.objects.link(su); cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); bpy.context.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 70; sc.cycles.samples = 24; sc.render.resolution_x = sc.render.resolution_y = 560; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'
from mathutils import Vector
for i, (e, t) in enumerate((((.9, .95, 3.0), (0, .60, 0)), ((-2.6, .9, 1.4), (0, .58, -.1)), ((2.2, 1.6, -2.2), (0, .55, -.15)), ((.35, .98, 1.55), (0, .88, .05)))): cam.location = (e[0], -e[2], e[1]); d = Vector((t[0] - e[0], -(t[2] - e[2]), t[1] - e[1])); cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = os.path.join(OUT, f'foto_{i}.png'); bpy.ops.render.render(write_still=True)
dice('fatto', round(time.time() - t0), 's')
