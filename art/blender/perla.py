"""La famiglia perlata del nido del Vulcano, rifatta sulla foto di una perlata vera: mamma e pulli hanno piu' di diecimila penne posate una per una, a file
come le tegole (perla_penne.py le dipinge), e poi "fotografate" sulle forme leggere del gioco: colore e rilievo. I pulli sono calopsite di cinque settimane:
testa grande, ciuffo e coda corti, gia' tutte le perle. Usa le forme e gli attrezzi di famiglia.py e calopsite_vere.py.
blender --background --python perla.py -- cartella_uscita [campioni] [mamma|pulli] [prova] [solo_forme]"""
import sys, os
QUI_ = os.path.dirname(os.path.abspath(__file__)); ARG = sys.argv[sys.argv.index('--') + 1:]; CAMP = next((int(a) for a in ARG if a.isdigit()), 40); PROVA = 'prova' in ARG; SOLO = [a for a in ARG if a in ('mamma', 'pulli')] or ['mamma', 'pulli']
F_ = open(os.path.join(QUI_, 'famiglia.py'), encoding='utf-8').read(); exec(F_[:F_.index("# ---------- le penne vere, per la fotografia ----------")]); exec(F_[F_.index("def b64(a)"):F_.index("def ammorbidisci")])
sys.path.insert(0, QUI_); import perla_penne as PP
B3 = lambda p: (p[0], -p[2], p[1]); esa = PP.esa; vs = PP.ss; al = lambda c: np.where(np.asarray(c) <= .04045, np.asarray(c) / 12.92, ((np.asarray(c) + .055) / 1.055) ** 2.4); mm = lambda a, b, k: a + (b - a) * np.asarray(k)[..., None]
# ================= SUPERFICI A MATRICI (le stesse formule di calopsite_vere.py, ma per migliaia di punti insieme) =================
def vE(c, r):
    c, r = np.array(c, float), np.array(r, float); m = -r.min()
    def f(P): q = (P - c) / r; a = np.sqrt((q * q).sum(-1)); b = np.sqrt(((q / r) ** 2).sum(-1)); return np.where(b < 1e-6, m, a * (a - 1) / np.maximum(b, 1e-9))
    return f
def vB(k, *F):
    def f(P):
        d = F[0](P)
        for g in F[1:]: e = g(P); h = np.clip(.5 + .5 * (e - d) / k, 0, 1); d = e + (d - e) * h - k * h * (1 - h)
        return d
    return f
vN = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)
def vG(f, P, e=1e-3): I = np.eye(3) * e; return vN(np.stack([f(P + I[i]) - f(P - I[i]) for i in range(3)], -1))
def vH(f, c, D, R=1.0):
    t = np.full(D.shape[:-1], R); c = np.array(c)
    for _ in range(46): t = t - f(c + D * t[..., None]) * .9
    return c + D * t[..., None]
def testaF(c, k, e=ell, b=blend, giu=()): # la testa di calopsite_vere.py: cranio tondo, fronte che scende nel becco, guance piene; giu = il collo, che scende largo fino alle spalle
    q = lambda x, y, z: (c[0] + x * k, c[1] + y * k, c[2] + z * k); s3 = lambda a: tuple(x * k for x in a); return b(.024 * k, e(q(0, .004, -.008), s3((.0460, .0520, .0600))), e(q(.020, -.018, .010), s3((.0300, .0330, .0400))), e(q(-.020, -.018, .010), s3((.0300, .0330, .0400))), e(q(0, .014, .024), s3((.0290, .0310, .0320))), e(q(0, -.010, .036), s3((.0230, .0240, .0270))), e(q(0, -.050, -.010), s3((.0400, .0360, .0400))), *(e(q(*a), s3(z)) for a, z in giu))
# ================= LE PENNE POSATE =================
def profilo(t): return (.38 + .62 * vs(0, .40, t)) * np.where(t > .60, np.sqrt(np.clip(1 - ((t - .60) / .40) ** 2, 0, 1)), 1)
class Piume:
    def __init__(s): s.V, s.F, s.C, s.U, s.n = [], [], [], [], 0
    # P (N, k, 3) = la linea del calamo, M = le normali, W = larghezza, tipo e variante della casella, C (N, 3) = tinta che moltiplica il disegno
    def metti(s, P, M, T, W, tipo, var, C, r, coppa=.22, ne=7, storta=.10):
        N, k = P.shape[:2]; tg = vN(np.concatenate([P[:, 1:2] - P[:, :1], P[:, 2:] - P[:, :-2], P[:, -1:] - P[:, -2:-1]], 1)); sd = vN(np.cross(tg, M)); tw = r.normal(0, storta, (N, 1, 1)); M2 = vN(M + sd * tw); sd = vN(np.cross(tg, M2)); e = np.linspace(-1, 1, ne); hw = (W[:, None] / 2 * profilo(T)[None])[..., None]
        V = P[:, :, None] + sd[:, :, None] * (e[None, None, :, None] * hw[:, :, None]) + M2[:, :, None] * (coppa * W[:, None, None, None] * (1 - e[None, None, :, None] ** 2) * .5 * profilo(T)[None, :, None, None]); V = V + tg[:, :, None] * (r.normal(0, .012, (N, k, ne)) * np.abs(e)[None, None] ** 3 * W[:, None, None])[..., None]
        u = (np.asarray(tipo)[:, None, None] + .5 + e[None, None] * .485) / len(PP.TIPI); v = (np.asarray(var)[:, None, None] + .006 + .988 * T[None, :, None]) / PP.VARIANTI; s.V.append(V.reshape(-1, 3)); s.U.append(np.stack(np.broadcast_arrays(u, v), -1).reshape(-1, 2)); s.C.append((np.repeat(C[:, :, None], ne, 2) if C.ndim == 3 else np.broadcast_to(C[:, None, None], (N, k, ne, 3))).reshape(-1, 3))
        a = np.arange(k - 1)[:, None] * ne + np.arange(ne - 1)[None]; q = np.stack([a, a + 1, a + ne + 1, a + ne], -1).reshape(-1, 4); s.F.append((q[None] + (np.arange(N) * k * ne)[:, None, None] + s.n).reshape(-1, 4)); s.n += N * k * ne
    def ogg(s, nome, mat): return maglia(nome, np.concatenate(s.V), np.concatenate(s.F), mat, np.concatenate(s.C), np.concatenate(s.U))
TT = 1 - (1 - np.linspace(0, 1, 11)) ** 1.35
def maglia(nome, V, F, mat, C=None, U=None): # punti del gioco -> oggetto di Blender
    V = np.asarray(V, np.float32); F = np.asarray(F, np.int32); m = F.shape[1]; me = bpy.data.meshes.new(nome); me.vertices.add(len(V)); me.vertices.foreach_set('co', np.stack([V[:, 0], -V[:, 2], V[:, 1]], 1).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, m, dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool))
    if C is not None: a = me.attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([np.clip(C, 0, 1.5), np.ones((len(C), 1))], 1).astype(np.float32).ravel())
    if U is not None: l = me.uv_layers.new(name='U'); l.data.foreach_set('uv', np.asarray(U, np.float32)[F.ravel()].ravel())
    me.materials.append(mat); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); return o
def reticolo(f, c, ax, passo, b0, b1, r, riga=.70, storto=.09): # file attorno all'asse, sfalsate come le tegole: posizioni sulla pelle e passo di ognuna
    X = np.array(ax, float); A = np.array(nor(cross((0, 0, 1) if abs(ax[1]) > .8 else (0, 1, 0), ax))); B = np.cross(A, X); c = np.array(c, float); L, Q, b, j = [], [], b0, 0; dire = lambda b, a: X * np.cos(b)[:, None] + (A * np.sin(a)[:, None] + B * np.cos(a)[:, None]) * np.sin(b)[:, None]
    while b < b1:
        a = np.arange(28) / 28 * math.tau; P = vH(f, c, dire(np.full(28, b), a)); giro = np.linalg.norm(np.roll(P, -1, 0) - P, axis=1).sum(); R = np.linalg.norm(P - c, axis=1).mean(); s = passo(b); n = max(3, round(giro / s)); a = (np.arange(n) + .5 * (j % 2) + r.normal(0, storto, n)) / n * math.tau
        L.append(vH(f, c, dire(b + r.normal(0, storto * .7, n) * s / R, a))); Q.append(np.full(n, giro / n)); v = P - c; b += s * riga / R * float(np.clip(np.quantile((vG(f, P) * v).sum(1) / np.linalg.norm(v, axis=1), .15), .22, 1)); j += 1 # (dove la pelle scappa di traverso le file si stringono)
    return np.concatenate(L), np.concatenate(Q)
def posa(S, f, O, D, L, W, tipo, var, C, r, h0, h1, coppa=.16, fun=None, storta=.08): # una penna per ogni radice O, stesa lungo la pelle; fun(P) = il colore della pelle in quel punto
    D = vN(D - (D * (G0 := vG(f, O))).sum(-1, keepdims=True) * G0); P, M = [], []
    for t in TT:
        q = O + D * (L * t)[:, None]; h = h0 + (h1 - h0) * t
        for _ in range(3): q = q - vG(f, q) * (f(q) - h)[:, None]
        P.append(q); M.append(vG(f, q))
    P = np.stack(P, 1); C = C if fun is None else fun((P * .84 + O[:, None] * .16).reshape(-1, 3)).reshape(P.shape) * C[:, None]; S.metti(P, np.stack(M, 1), TT, W, tipo, var, C, r, coppa, storta=storta)
# ---------- la penna in Blender: il foglio dipinto per la tinta, il rilievo delle barbe ----------
def pulito(luce): bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.max_bounces = 3; sc.cycles.use_denoising = False; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (1, 1, 1, 1); bg.inputs[1].default_value = luce; sc.view_settings.view_transform = 'Standard'; return sc
def immagine(nome, A, srgb): h, w = A.shape[:2]; A = A if A.ndim == 3 else np.repeat(A[..., None], 3, 2); g = bpy.data.images.new(nome, w, h, alpha=False, float_buffer=False); g.colorspace_settings.name = 'sRGB' if srgb else 'Non-Color'; g.pixels.foreach_set(np.concatenate([A, np.ones((h, w, 1))], 2).astype(np.float32).ravel()); g.update(); g.pack(); return g
def materia():
    C, A = PP.foglio(); m = bpy.data.materials.new('penna'); m.use_nodes = True; t = m.node_tree; N, K = t.nodes, t.links; b = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = .78; b.inputs['Specular IOR Level'].default_value = .12
    x, y = N.new('ShaderNodeTexImage'), N.new('ShaderNodeTexImage'); x.image, y.image = immagine('penne', C, True), immagine('rilievo', A, False); a = N.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; v = N.new('ShaderNodeVectorMath'); v.operation = 'MULTIPLY'; K.new(x.outputs['Color'], v.inputs[0]); K.new(a.outputs['Color'], v.inputs[1]); K.new(v.outputs[0], b.inputs['Base Color']); u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .45; u.inputs['Distance'].default_value = .0007; K.new(y.outputs['Color'], u.inputs['Height']); K.new(u.outputs[0], b.inputs['Normal']); return m
def liscia(nome='sotto'): m = bpy.data.materials.new(nome); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = .9; b.inputs['Specular IOR Level'].default_value = .05; a = m.node_tree.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; m.node_tree.links.new(a.outputs['Color'], b.inputs['Base Color']); return m
def bassa(nome, g): # la forma del gioco con le sue UV, che riceve la fotografia
    me = bpy.data.meshes.new(nome); me.from_pydata([B3(add(p, g.o)) for p in g.p], [], [tuple(g.i[k:k + 3]) for k in range(0, len(g.i), 3)]); uv = me.uv_layers.new(name='U'); [setattr(uv.data[l.index], 'uv', g.u[l.vertex_index]) for l in me.loops]; me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.update(); k = bpy.data.materials.new('b_' + nome); k.use_nodes = True; tx = k.node_tree.nodes.new('ShaderNodeTexImage'); k.node_tree.nodes.active = tx; me.materials.append(k); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); return o, tx
def sotto(nome, g, colr, giu, mat): P = np.array(g.p) + np.array(g.o); C = colr(P); return maglia(nome, P - np.array(g.n) * giu, np.array(g.i).reshape(-1, 3), mat, C)
def riquadro(g, nu, nv, x0, y0, x1, y1): # UV di una griglia (nu, nv) dentro un riquadro del foglio
    for k in range((nu + 1) * (nv + 1)): i, j = k % (nu + 1), k // (nu + 1); g.u[k] = (x0 + (x1 - x0) * (.006 + .988 * i / nu), y0 + (y1 - y0) * (.006 + .988 * (1 - j / nv)))
def leggi(im): a = np.empty(im.size[0] * im.size[1] * 4, np.float32); im.pixels.foreach_get(a); return a.reshape(im.size[1], im.size[0], 4)
def medie(a): return np.median(np.stack([np.roll(a, (dy, dx), (0, 1)) for dy in (-1, 0, 1) for dx in (-1, 0, 1)]), axis=0) # il valore di mezzo fra i nove vicini
def riempi(a, vuoto): # allarga i colori vicini dentro i buchi
    a, v = a.copy(), vuoto.copy()
    for _ in range(40):
        if not v.any(): break
        s, n = np.zeros_like(a[:, :, :3]), np.zeros(v.shape, np.float32)
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)): b, k = np.roll(a[:, :, :3], (dy, dx), (0, 1)), ~np.roll(v, (dy, dx), (0, 1)); s += b * k[..., None]; n += k
        q = v & (n > 0); a[q, :3] = (s[q] / n[q][:, None]); v &= ~q
    return a
def vivace(c): # la luce del cratere e' arancione: i gialli un po' piu' vivi, i grigi un filo piu' freddi (se no il petto diventa rosa e le perle beige)
    c = c * np.array([.950, .985, 1.035]); L = (c @ np.array([.30, .59, .11]))[..., None]; d = c - L; s = (d.max(-1) - d.min(-1))[..., None]; return np.clip(L * (.955 - .03 * vs(.55, 1, L)) + d * (1 + .72 * vs(.05, .20, s)), 0, 1)
def fotografa_(sc, coppie, nome, W, H, WN, HN, gabbia, raggio, dopo, qual=(84, 80), soffice=.34): # dopo(a, W, H) aggiunge le penne sciolte (coda, ciuffo) al foglio finito
    tutte = [q for _, _, a in coppie for q in a]; puro = None
    for quale, camp, w, h in (('puro', max(4, CAMP // 6), W, H), ('col', CAMP, W, H), ('nor', max(6, CAMP // 4), WN, HN)):
        im = bpy.data.images.new(nome + quale, w, h, alpha=False, float_buffer=False); sc.cycles.samples = camp; im.colorspace_settings.name = 'sRGB' if quale != 'nor' else 'Non-Color'
        for i, (o, tx, alte) in enumerate(coppie):
            tx.image = im
            for z in sc.objects: z.select_set(False)
            for z in tutte: z.hide_render = z not in alte
            for z, _, _ in coppie: z.hide_render = z is not o
            for z in alte: z.select_set(True)
            o.select_set(True); bpy.context.view_layer.objects.active = o; kw = dict(use_selected_to_active=True, cage_extrusion=gabbia, max_ray_distance=raggio, margin=8, use_clear=i == 0)
            bpy.ops.object.bake(type='DIFFUSE', pass_filter={'COLOR'} if quale == 'puro' else {'COLOR', 'DIRECT', 'INDIRECT'}, **kw) if quale != 'nor' else bpy.ops.object.bake(type='NORMAL', normal_space='TANGENT', **kw); print('RISULTATO foto', nome, quale, o.name, flush=True)
        a = leggi(im)
        if quale == 'puro': puro = a[:, :, :3].copy(); vuoto = puro.sum(2) < .30; puro = riempi(a.copy(), vuoto)[:, :, :3]; continue
        if quale == 'col': # ombre fra le penne: presenti ma leggere, e senza i puntini neri dei buchi di un pixel
            k = medie(np.clip(a[:, :, :3].mean(2) / np.maximum(puro.mean(2), .02), 0, 1.25)[..., None]) * 1.05; k = np.clip(k, .70, 1.12); a[:, :, :3] = np.clip(puro * (soffice + (1 - soffice) * k), 0, 1)
        else: g = medie(a[:, :, :3]); q = np.abs(a[:, :, :3] - g).max(2) > .10; a[q, :3] = g[q]
        a = riempi(a, vuoto if vuoto.shape == a.shape[:2] else vuoto[(np.arange(h) * vuoto.shape[0] // h)][:, np.arange(w) * vuoto.shape[1] // w]); dopo(a, w, h, quale); a[:, :, :3] = vivace(a[:, :, :3]) if quale == 'col' else a[:, :, :3]; im.pixels.foreach_set(a.ravel()); im.update(); n = nome + ('_c' if quale == 'col' else '_n'); im.filepath_raw = os.path.join(OUT, n + '.png'); im.file_format = 'PNG'; im.save(); s = sc.render.image_settings; s.file_format = 'WEBP'; s.color_mode = 'RGB'; s.quality = qual[quale == 'nor']; im.save_render(os.path.join(OUT, n + '.webp'), scene=sc)
# ---------- le penne sciolte: strisce dipinte nel foglio, forme ritagliate nel gioco ----------
SCIOLTE = [('coda', 0), ('coda', 1), ('coda', 2), ('coda', 3), ('remigante', 0), ('remigante', 2), ('barrata', 1), ('bianca', 0), ('ciuffo', 0), ('ciuffo', 1)]
def strisce(x0, x1, y1): d = (x1 - x0) / len(SCIOLTE); return {k: (x0 + d * (i + .05), .008, x0 + d * (i + .95), y1 - .008) for i, k in enumerate(SCIOLTE)} # una fila di riquadri stretti e lunghi
def incolla(Q):
    def f(a, W, H, quale):
        for (k, v), (x0, y0, x1, y1) in Q.items():
            X0, X1, Y0, Y1 = round(x0 * W), round(x1 * W), round(y0 * H), round(y1 * H); w, h = X1 - X0, Y1 - Y0
            if quale == 'nor': a[max(0, Y0 - 3):Y1 + 3, max(0, X0 - 2):X1 + 2, :3] = (.5, .5, 1); continue
            c = PP.ciuffo(w * 4, h, v) if k == 'ciuffo' else PP.penna(k, v, w * 4, h * 2)[0]; c = c[::-1]; c = c.reshape(h, c.shape[0] // h, w, 4, 3).mean((1, 3)); a[Y0:Y1, X0:X1, :3] = c
            for s in range(1, 4): a[Y0:Y1, max(0, X0 - s), :3] = c[:, 0]; a[Y0:Y1, min(W - 1, X1 - 1 + s), :3] = c[:, -1]; a[max(0, Y0 - s), X0:X1, :3] = c[0]; a[min(H - 1, Y1 - 1 + s), X0:X1, :3] = c[-1]
    return f
def sciolta(G, P, N, W, q, ne=3, prof=profilo, coppa=.12): # una penna vera per il gioco: P punti del calamo, N normali
    k = len(P); f0 = len(G.p); E = [-1 + 2 * i / (ne - 1) for i in range(ne)]
    for i in range(k):
        t = i / (k - 1); d = nor(sub(P[min(k - 1, i + 1)], P[max(0, i - 1)])); sd = nor(cross(d, N[i])); w = W * float(prof(np.array(t))) if t < 1 else W * .10
        for e in E: G.v(add(add(P[i], sd, e * w / 2), N[i], coppa * w * (1 - e * e) * .5), nor(add(N[i], sd, e * .28)), np.ones(3), q[0] + (q[2] - q[0]) * (.5 + e * .47), q[1] + (q[3] - q[1]) * (.01 + .98 * t))
    for i in range(k - 1):
        for j in range(ne - 1): a = f0 + i * ne + j; G.i += [a, a + 1, a + ne, a + 1, a + ne + 1, a + ne]
# ================= CHI SI VESTE: la mamma nella sua posa, e il pullo di cinque settimane nella stessa misura (poi ingrandito per il gioco) =================
import re
class A_: pass
def testa_(o, c, k, piv): o.HC, o.HK, o.PH = np.array(c), k, piv; o.tF, tV = testaF(c, k), testaF(c, k, vE, vB, o.giu_); o.gV = vB(.022 * k, tV, o.cV) # tF: solo la testa (occhi, becco, ciuffo); gV: testa e corpo in una pelle sola, che si taglia sulle spalle, sotto le penne
M_ = A_(); M_.nome = 'mamma'; M_.cV = eval(re.search(r'^bodyF = (.*)$', F_, re.M).group(1).replace('(0, .078, .030), (.0440, .0600, .0460)', '(0, .072, .025), (.0555, .0600, .0530)').replace('(0, -.016, .034), (.0670, .0740, .0640)', '(0, -.014, .036), (.0730, .0760, .0660)'), dict(ell=vE, blend=vB)); M_.giu_ = (((0, -.055, -.014), (.0465, .0460, .0510)),); M_.taglio = .046; testa_(M_, (0, .166, .040), .945, HEAD); M_.PW = WING; M_.asse, M_.centro = nor((0, 1, .28)), (0, -.028, -.020)
M_.lim = ((-.16, -.10, -.04, .03, .09, .13, .150, .166, .19, .215), (-.075, -.040, -.005, .010, .009, .004, .004, .0110, .0230, .0290)); M_.alto = lambda P: P[:, 1] + .10 * (P[:, 2] - .03); M_.collo = (.100, .142); M_.nuca = .060
M_.giu = lambda P: (lambda t: np.stack([0 * t, -1 + .62 * t, -.22 - .95 * vs(.01, -.05, P[:, 2]) - .5 * t], 1))(vs(.06, -.13, P[:, 1])); M_.passi = (.0085, .0104, .0036, .0052, .0092) # petto, dorso, faccia, nuca in alto, nuca in basso
M_.ala = dict(dietro=((.036, .080, -.006), (.029, .040, -.054), (.019, -.006, -.104), (.010, -.048, -.156), (.007, -.088, -.222)), davanti=((.050, .068, .060), (.070, .014, .058), (.080, -.046, .026), (.064, -.082, -.056), (.017, -.104, -.206)), want=.0070, spess=.011); M_.coda = dict(T0=(0, -.078, -.150), L=.245, passo=.0195, W=.0245, n=5, giu=-.27, cade=.026); M_.ciuffo = dict(n=20, lungo=1.04, lame=3, largo=.0086, nv=6); M_.chiaro = 0; M_.u = 1.0; M_.p0 = .0134
P_ = A_(); P_.nome = 'pullo'; P_.cV = (lambda e, b: b(.032, e((0, .1080, .0097), (.0510, .0548, .0510)), e((0, .0758, -.0032), (.0532, .0484, .0542)), e((0, .0661, -.0419), (.0339, .0274, .0419)), e((0, .1516, .0129), (.0361, .0355, .0361)), e((.0274, .0484, .0097), (.0226, .0258, .0252)), e((-.0274, .0484, .0097), (.0226, .0258, .0252))))(vE, vB); P_.giu_ = (((0, -.050, -.012), (.0445, .0410, .0480)),); P_.taglio = .124; testa_(P_, (0, .2097, .0200), .903, (0, .1800, .0130)); P_.PW = (.0435, .1300, .0080); P_.asse, P_.centro = nor((0, 1, .16)), (0, .094, -.004)
P_.lim = ((.03, .06, .09, .12, .15, .17, .19, .21, .235, .256), (-.040, -.022, -.008, -.004, -.007, -.012, -.014, -.008, .006, .013)); P_.alto = lambda P: P[:, 1] + .10 * (P[:, 2] - .01); P_.collo = (.152, .186); P_.nuca = .128
P_.giu = lambda P: (lambda t: np.stack([0 * t, -1 + .55 * t, -.16 - .85 * vs(.005, -.035, P[:, 2]) - .4 * t], 1))(vs(.125, .030, P[:, 1])); P_.passi = (.0078, .0092, .0038, .0056, .0086)
P_.ala = dict(dietro=((.027, .158, -.006), (.026, .130, -.034), (.021, .100, -.058), (.013, .076, -.082), (.007, .056, -.112)), davanti=((.034, .152, .034), (.047, .120, .038), (.054, .086, .022), (.043, .064, -.022), (.012, .050, -.100)), want=.0050, spess=.007); P_.coda = dict(T0=(0, .0613, -.0726), L=.092, passo=.0075, W=.0140, n=4, giu=-.32, cade=.010); P_.ciuffo = dict(n=15, lungo=.50, lame=2, largo=.0072, nv=5); P_.chiaro = 1; P_.u = 3.10; P_.p0 = .0104
Q = {k: al(esa(v)) for k, v in dict(petto='#c3bbae', pancia='#d3ccbf', fianco='#b7afa3', collo='#cbc4b7', faccia='#ece2b4', fronte='#efe5b0', redine='#ab9d85', palpebra='#bfbab3', guancia='#e68f55', dietro='#ddd6c8', orlo='#6e655e', p_petto='#d3cbbd', p_pancia='#e7e0d0', p_fianco='#c4bcae', p_collo='#d9d2c2', p_faccia='#f1e9c2', p_guancia='#eca877').items()}
def facciaC(o, P): # la testa: giallo davanti, grigio caldo fra occhio e becco, beige dietro, guancia arancio
    L = (P - o.HC) / o.HK; x, y, z = np.abs(L[:, 0]), L[:, 1], L[:, 2]; n = .0010 * np.sin(y * 700 + z * 520) + .0008 * np.sin(z * 1300 + x * 900); p = 'p_' if o.chiaro else ''; g = vs(-.022, .016, z + .34 * y + n) * vs(-.064, -.028, y + .22 * z + n); c = mm(Q[p + 'collo'], Q[p + 'faccia'], g); c = mm(c, Q['fronte'], .8 * vs(.02, .05, y) * vs(-.02, .02, z)); c = mm(c, Q['redine'], (.35 if o.chiaro else .55) * vs(.026, .008, np.sqrt(.6 * (x - .029) ** 2 + (y - .003) ** 2 + (z - .046) ** 2) + n)); c = mm(c, Q['palpebra'], .7 * vs(.0190, .0120, np.sqrt((x - .0414) ** 2 + (y - .0094) ** 2 + (z - .0245) ** 2)))
    d = np.sqrt(((x - .046) * .5) ** 2 + (y + .0115) ** 2 + (z + .0070) ** 2) + n; c = mm(c, Q['dietro'], .85 * vs(.036, .022, d) * vs(.006, -.010, z)); return mm(c, Q[p + 'guancia'], vs(.0196, .0164, d) * .97)
def pelleC(o, P): # corpo e testa con un colore solo che sfuma: sulla gola righe chiare, morbide
    p = 'p_' if o.chiaro else ''; y0, k = o.centro[1], o.HK; c = mm(Q[p + 'petto'], Q[p + 'pancia'], vs(y0 + .02 * k, y0 - .07 * k, P[:, 1]) * vs(-.03, .04, P[:, 2])); c = mm(c, Q[p + 'fianco'], vs(.028, .060, np.abs(P[:, 0])) * .5); c = c * (1 + .045 * np.sin(P[:, 0] * 74 + 2 * np.sin(P[:, 1] * 46)) * np.sin(P[:, 1] * 61 + 1.7 * np.sin(P[:, 2] * 52)) + .020 * np.sin(P[:, 0] * 420 + 3 * np.sin(P[:, 1] * 130)))[:, None]; h = o.alto(P); m = (o.collo[0] + o.collo[1]) / 2; s = np.sin(h * 640 + 1.8 * np.sin(P[:, 0] * 85) + 1.1 * np.sin(P[:, 0] * 210 + h * 90)); c = mm(c, Q['p_pancia'], .55 * vs(.1, .9, s) * vs(m - .045, m - .015, h) * vs(m + .016, m - .004, h)); return mm(c, facciaC(o, P), vs(*o.collo, h))
def perlato(o, P): return np.interp(P[:, 1], *o.lim) + .10 * np.abs(P[:, 0]) - P[:, 2] # > 0: dietro, dove ci sono le perle
def tinta(n, r, k=.055): return np.ones((n, 3)) * r.normal(1, k, (n, 1)) * np.array([1, .995, .97]) ** r.normal(0, 1.5, (n, 1))
ti = PP.TIPI.index
def liscie(o, S, f, O, q, D, r, L=2.9, W=1.9): N = len(O); posa(S, f, O, D, q * L * r.uniform(.90, 1.12, N), q * W, np.full(N, ti('petto')), r.integers(0, 4, N), np.ones((N, 3)) * r.normal(1, .026, (N, 1)), r, .0001, .0006, coppa=.05, fun=lambda P: pelleC(o, P), storta=.03) # le penne semplici: fitte, basse, si vedono appena
def perle(o, S, f, O, q, D, r, tipo, L=2.10, W=1.42): # le prime file, vicino alla faccia e al petto, sono chiare con una fiamma sfumata: cosi' le perle nascono piano
    N = len(O); v = perlato(o, O); tipo = np.where(v < r.uniform(.000, .0090, N), ti('velata'), tipo); k = r.normal(1, .05, N); C = tinta(N, r); C = np.where((tipo == ti('velata'))[:, None], C * mm(np.clip(pelleC(o, O) * 1.10, 0, 1), np.ones((N, 3)), .45), C); posa(S, f, O, D, q * L * k * r.uniform(.92, 1.10, N), q * W * k, tipo, r.integers(0, 4, N), C, r, .0003, .0013, coppa=.09, storta=.07)
def vesti_corpo(o, r):
    S = Piume(); b0 = max(.04, o.b0 - .26); O, q = reticolo(o.gV, o.centro, o.asse, lambda b: o.passi[0] * (1 + .35 * ss(1.0, 2.2, b)), b0, 3.0, r); v = perlato(o, O) + r.normal(0, .0015, len(O)) < .003; liscie(o, S, o.gV, O[v], q[v], o.giu(O[v]), r)
    O, q = reticolo(o.gV, o.centro, o.asse, lambda b: o.passi[1] * (1 + .12 * ss(1.0, 1.8, b)), b0, 2.7, r, .62, .06); v = perlato(o, O) + r.normal(0, .0020, len(O)) > 0; O, q = O[v], q[v]; perle(o, S, o.gV, O, q, o.giu(O), r, np.where(O[:, 1] + r.normal(0, .004, len(O)) > o.nuca, ti('nuca'), ti('dorso'))); return S
def vesti_testa(o, r): # dal becco le penne vanno indietro, poi scendono lungo il collo
    S = Piume(); k = o.HK; becco = o.HC + np.array([0, -.010, .070]) * k
    def verso(P): L = (P - o.HC) / k; g = vs(-.012, -.055, L[:, 1]); d = vN(P - becco) + np.array([0, -.14, -.30]); return d * (1 - g)[:, None] + np.stack([0 * g, -1 - 0 * g, -.18 - .5 * vs(.01, -.03, L[:, 2])], 1) * g[:, None]
    ax = nor((0, 1, .30)); O, q = reticolo(o.gV, o.HC, ax, lambda b: o.passi[2] * (1 + 1.1 * ss(1.7, 2.3, b)), .06, o.b1 + .06, r); ea = [np.array(e['e']) for e in o.occhi]; via = np.minimum(np.linalg.norm(O - ea[0], axis=1), np.linalg.norm(O - ea[1], axis=1)) < o.occhi[0]['r'] * 1.02; via |= np.linalg.norm(O - (o.HC + np.array([0, -.010, .064]) * k), axis=1) < .0125 * k; via |= perlato(o, O) + r.normal(0, .0012, len(O)) > .002; liscie(o, S, o.gV, O[~via], q[~via], verso(O[~via]), r, 3.1, 1.85)
    O, q = reticolo(o.gV, o.HC, ax, lambda b: o.passi[3] + (o.passi[4] - o.passi[3]) * ss(1.0, 2.3, b), .06, o.b1 + .06, r, .62, .06); v = perlato(o, O) + r.normal(0, .0016, len(O)) > 0; O, q = O[v], q[v]; perle(o, S, o.gV, O, q, verso(O), r, np.full(len(O), ti('nuca'))); return S
def vspl(Pt, t): # curva morbida per i punti Pt, a matrici; fuori da 0..1 continua dritta
    Pt = np.array(Pt, float); n = len(Pt) - 1; w = np.clip(t, 0, 1); k = w * n; i = np.minimum(k.astype(int), n - 1); u = (k - i)[..., None]; g = lambda j: Pt[np.clip(j, 0, n)]; a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2); return .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3) + np.where((t < 0)[..., None], Pt[1] - Pt[0], Pt[-1] - Pt[-2]) * n * (t - w)[..., None]
class Ala: # ala chiusa: fra il bordo di dietro (che corre lungo la schiena) e quello davanti, appoggiata al corpo
    def __init__(s, o): s.f = o.gV; s.__dict__.update(o.ala); s.lungo = np.linalg.norm(np.diff((np.array(s.dietro) + np.array(s.davanti)) / 2, axis=0), axis=1).sum()
    def larghezza(s, d): d = np.asarray(d, float); return np.linalg.norm(vspl(s.davanti, d) - vspl(s.dietro, d), axis=-1) * 1.12
    def __call__(s, d, q, off): # d dalla spalla (0) alla punta (1), q dal bordo di dietro (-1) a quello davanti (1)
        d, q = np.broadcast_arrays(np.asarray(d, float), np.asarray(q, float)); R, F = vspl(s.dietro, d), vspl(s.davanti, d); P = R + (F - R) * ((q + 1) / 2)[..., None]; qa = np.minimum(1.1, np.abs(q)) ** 4; want = s.want * (1 - .75 * np.minimum(1, qa)); pull = .9 * (1 - vs(.45, .85, d)); P[..., 0] += s.want * 1.6 * vs(.5, .9, d) * (1 - np.minimum(1, q * q))
        for _ in range(10): e = s.f(P) - want; P = P - vG(s.f, P) * (e * np.where(e < 0, 1, pull))[..., None]
        n = vN(vG(s.f, P) + np.array([.9, .12, 0]) * (.20 + .7 * vs(.3, 1, d))[..., None]); return P + n * (off * (1 - .5 * np.minimum(1, qa)) - s.spess * vs(.09, -.06, d) - s.spess * .5 * vs(.78, 1.08, q) * vs(.75, .30, d) - s.spess * .35 * vs(-.80, -1.08, q) * vs(.6, .25, d))[..., None], n
def vesti_ala(o, r): # dal basso in alto: remiganti scure, terziarie a fasce, fascia bianca, penne chiare dietro, copritrici gialle davanti
    S = Piume(); A = Ala(o); m = o.chiaro; p = o.p0; L0 = A.lungo; larga = lambda d: float(A.larghezza(np.array(d)))
    def stesa(d0, q0, d1, q1, W, off, sale, tipo, coppa=.16, corpo=0):
        d0, q0, d1, q1, W = np.broadcast_arrays(*[np.atleast_1d(np.asarray(x, float)) for x in (d0, q0, d1, q1, W)]); N = len(d0); d = d0[:, None] + (d1 - d0)[:, None] * TT; q = q0[:, None] + (q1 - q0)[:, None] * TT * (1.3 - .3 * TT); P, n = A(d, q, off + sale * TT[None]); S.metti(P, n, TT, W, np.full(N, ti(tipo)), r.integers(0, 4, N), pelleC(o, P[:, len(TT) // 2]) * (1 + r.normal(0, .025, (N, 1))) if corpo else tinta(N, r, .04), r, coppa, storta=.05)
    def fila(d0, lung, q0, q1, W, off, sale, tipo, giro=.0, j=0): # una fila di tegole larghe W fra q0 e q1
        n = max(2, round(larga(d0 + lung * .7) * (q1 - q0) / 2 / (W * .76))); q = q0 + (q1 - q0) * (np.arange(n) + .28 + .44 * (j % 2)) / n + r.normal(0, .010, n); stesa(d0 + r.normal(0, .004, n), q, d0 + lung * r.uniform(.95, 1.06, n), q * (.98 - giro) + .0, W, off, sale, tipo)
    n = 8 if m else 10; t = np.linspace(0, 1, n); stesa(.26 + .10 * t, 1.12 - .34 * t, .74 + .32 * t, 1.04 - .85 * t, p * 1.28, .0004, .0008, 'remigante'); stesa(.44, .50 - 1.40 * t, .96 + .05 * np.sin(t * 9), .22 - 1.05 * t, p * 1.42, .0010, .0010, 'remigante')
    fila(.52, .40, -1.0, .20, p * 1.62, .0020, .0012, 'barrata'); fila(.40, .36, -1.0, .30, p * 1.62, .0025, .0012, 'barrata', j=1)
    for i, d0 in enumerate((.72, .60, .48, .36, .24, .12, 0, -.10, -.20)): q0 = .50 - .16 * float(vs(.45, .80, d0)); fila(d0, .27, q0, 1.0, p * 1.30, .0028 + .0002 * i, .0010, 'bianca', j=i)
    fila(.42, .20, -.42, .56, p * 1.22, .0040, .0010, 'barrata'); fila(.36, .18, -.34, .58, p * 1.18, .0042, .0010, 'barrata', j=1)
    for i, d0 in enumerate((.42, .335, .25, .165, .08, -.005, -.09, -.17, -.24)): fila(d0, .185, -1.0, -.12 + .10 * float(vs(.3, 0, d0)), p * 1.26, .0040 + .0001 * i, .0012, 'mediana', j=i)
    k = np.arange(8) / 7; stesa(-.02 + .54 * k, np.full(8, -.99), .20 + .56 * k, np.full(8, -.95), p * 1.24, .0048, .0010, 'scapolare'); stesa(.06 + .50 * k, np.full(8, -.74), .27 + .50 * k, np.full(8, -.70), p * 1.20, .0046, .0010, 'scapolare')
    d, j = .40, 0; passo = p * .66 / L0
    while d > -.20: g = float(.80 + .26 * vs(-.05, .32, d)); fila(d, p * g * 1.95 / L0, -.16 - .10 * float(vs(.20, 0, d)), .60, p * g * 1.10, .0050, .0014, 'copritrice', j=j); d -= passo * g; j += 1
    for i, d0 in enumerate((-.13, -.17, -.21, -.25)): n = 9 if m else 12; q = -.1 + 1.2 * (np.arange(n) + .5 * (i % 2)) / n; stesa(d0, q, d0 + .150 + .03 * np.sin(q * 5 + i), q, p * 1.05, .0052 + .0002 * i, .0006, 'petto', .06, 1)
    return S
# ================= LE FORME LEGGERE DEL GIOCO =================
UNO = np.ones(3)
def raggi(ax): X = np.array(ax, float); A = np.array(nor(cross((0, 0, 1) if abs(ax[1]) > .8 else (0, 1, 0), ax))); B = np.cross(A, X); return lambda b, a: X * np.cos(b)[..., None] + (A * np.sin(a)[..., None] + B * np.cos(a)[..., None]) * np.sin(b)[..., None]
def anello(f, c, ax, altra, da, a, verso): # l'angolo dove una forma sparisce dentro l'altra: la' si puo' tagliare
    D = raggi(ax); w = np.arange(40) / 40 * math.tau
    for b in np.arange(da, a, verso * .02):
        if altra(vH(f, c, D(np.full(40, b), w))).max() < -.0016: return b
    return a
def stella(f, c, ax, b0, b1, nu, nv, R, orlo=0): # la pelle a raggi, con gli anelli alla stessa distanza: cosi' la fotografia non si stira
    D = raggi(ax); bb = np.linspace(b0, b1, 80); w = np.arange(16) / 16 * math.tau; P = vH(f, c, D(*np.meshgrid(bb, w, indexing='ij'))); s = np.concatenate([[0], np.linalg.norm(np.diff(P, axis=0), axis=-1).mean(1).cumsum()]); b = np.interp(np.linspace(0, s[-1], nv + 1), s, bb); P = vH(f, c, D(*np.meshgrid(b, np.arange(nu + 1) / nu * math.tau, indexing='ij'))); N = vG(f, P); g = Geo()
    for j in range(nv + 1):
        for i in range(nu + 1): g.v(tuple(P[j, i]), tuple(N[j, i]), UNO)
    if orlo: g.p[-(nu + 1):] = [sub(g.p[k], mul(g.n[k], orlo)) for k in range(len(g.p) - nu - 1, len(g.p))]
    g.grid(0, nu, nv); riquadro(g, nu, nv, *R); return g
def sotto_(o, g, at): # la parte del corpo coperta dalla testa rientra: le due pelli non si litigano mai lo stesso posto
    P = np.array(g.p); a = np.arccos(np.clip((vN(P - o.HC) * np.array(at)).sum(-1), -1, 1)); e = .0036 * vs(o.b1 - .085, o.b1 - .22, a); g.p = [tuple(p) for p in P - np.array(g.n) * e[:, None]]
def occhi_(o, k): o.occhi = [dict(e=hit(o.tF, tuple(o.HC), d), d=d, r=.0106 * o.HK * k) for d in (nor((s * .88, .20, .52)) for s in (1, -1))]
def forma_ala(o, R, Qs, nu, nv): # il guscio dell'ala: sopra la fotografia, sotto una pagina chiara, e le punte vere delle remiganti
    A = Ala(o); G = Geo(o.PW); x0, y0, x1, y1 = R; D, K = np.meshgrid(np.linspace(-.11, 1.0, nu + 1), np.linspace(-1.04, 1.08, nv + 1)); P, n = A(D, K, .0042); a, b = np.gradient(P, axis=1), np.gradient(P, axis=0); v = vN(np.cross(a, b)); v *= np.sign((v * n).sum(-1, keepdims=True)); a = np.arange(nv)[:, None] * (nu + 1) + np.arange(nu)[None]; T3 = np.stack([a, a + 1, a + nu + 1, a + 1, a + nu + 2, a + nu + 1], -1).reshape(-1, 3); q = P.reshape(-1, 3)[T3[len(T3) // 2]]
    if np.dot(np.cross(q[1] - q[0], q[2] - q[0]), v.reshape(-1, 3)[T3[len(T3) // 2][0]]) < 0: T3 = T3[:, [0, 2, 1]]
    for j in range(nv + 1):
        for i in range(nu + 1): G.v(tuple(P[j, i]), tuple(v[j, i]), UNO, x0 + (x1 - x0) * (.006 + .988 * i / nu), y0 + (y1 - y0) * (.006 + .988 * j / nv))
    G.i += [int(x) for x in T3.ravel()]; G.n1 = len(G.i); f0 = len(G.p); s = Qs[('bianca', 0)]; P2 = P - n * (.0030 if o.chiaro else .0045)
    for j in range(nv + 1):
        for i in range(nu + 1): G.v(tuple(P[j, i] if i in (0, nu) or j in (0, nv) else P2[j, i]), tuple(-v[j, i]), UNO, s[0] + (s[2] - s[0]) * (.2 + .6 * j / nv), s[1] + (s[3] - s[1]) * (.1 + .8 * i / nu))
    G.i += [int(x) + f0 for x in T3[:, [0, 2, 1]].ravel()]; t = np.linspace(0, 1, 7); N = 4 if o.chiaro else 6; punta = lambda t: .82 * np.where(t > .7, np.sqrt(np.clip(1 - ((t - .7) / .3) ** 2, 0, 1)), 1) + .08
    for i in range(N): k = i / (N - 1); p, m = A(.60 + .08 * k + (.42 - .06 * k) * t, (.66 - .95 * k) * (1 - .35 * t), .0014 + .0005 * i); sciolta(G, [tuple(x) for x in p], [tuple(x) for x in m], o.p0 * 1.35, Qs[('remigante', 0 if i % 2 else 2)], prof=punta)
    for i in range(3): p, m = A(.50 + .05 * i + .40 * t, -.80 + .42 * i - .06 * t, .0050 + .0006 * i + .0018 * t); sciolta(G, [tuple(x) for x in p], [tuple(x) for x in m], o.p0 * 1.55, Qs[('barrata', 1)]) # terziarie sollevate
    return G
def forma_coda(o, Qs, r): # ventaglio lungo: al centro grigio crema, fuori gialle con le righe spezzate; sopra e sotto le copritrici
    c = o.coda; G = Geo(); T0 = c['T0']; k = c['W'] / .0245
    for i in range(c['n'], -1, -1):
        for s in ((-1, 1) if i else (1,)):
            a = s * i * .050; L = c['L'] - i * c['passo']; d = nor((math.sin(a), c['giu'], -math.cos(a))); n = nor((s * i * .06, 1, c['giu'])); o_ = add(T0, (s * i * .0034 * k, (.004 - i * .0017) * k, .02 * k)); P = [add(add(o_, d, L * t), (0, -1, 0), c['cade'] * t * t) for t in [j / 9 for j in range(10)]]; sciolta(G, P, [n] * 10, c['W'], Qs[('coda', (2 + i % 2) if i < 2 else i % 2)], prof=lambda t: (.72 + .28 * vs(0, .3, t)) * np.where(t > .82, np.sqrt(np.clip(1 - ((t - .82) / .18) ** 2, 0, 1)), 1))
    for su in (1, 0):
        for f in range(2 if su else 1):
            for i in range(7 - f): a = (i - 3 + .5 * f) * .19; o_ = add(T0, (math.sin(a) * .034 * k, (.013 + .005 * f if su else -.016) * k, (.024 + .026 * f) * k)); d = nor((math.sin(a) * .40, c['giu'] * 1.05, -1)); n = nor((math.sin(a) * .6, 1 if su else -1, -.2 if su else .1)); sciolta(G, [add(add(o_, d, .068 * k * t), n, .003 * k) for t in (0, .33, .66, 1)], [n] * 4, .025 * k, Qs[('coda', 2 + i % 2) if su else ('bianca', 0)])
    return G
def forma_ciuffo(o, Qs, r): # penne sottili e spettinate: davanti alte, dietro corte, la punta risale
    c = o.ciuffo; k = o.HK; f = o.tF; hc = tuple(o.HC); G = Geo(add(hc, (0, .055 * k, .026 * k))); N = c['nv']; n = c['n']
    for i in range(n):
        t = i / (n - 1); sx = (1 if i % 2 else -1) * r.uniform(.1, 1); a = .80 - t * .92; oo = hit(f, hc, nor((sx * .085, math.cos(a), math.sin(a)))); oo = add(oo, grad(f, oo), -.002 * k); Lc = (.040 + .112 * math.sin(math.pi * clamp(.10 + t * .62)) ** 1.15) * k * c['lungo'] * r.uniform(.86, 1.10); a0 = .36 + .62 * t
        for b in range(c['lame']):
            la = (b - (c['lame'] - 1) / 2); pts = [add(oo, (la * .0022 * k, 0, 0))]; L = Lc * r.uniform(.74, 1.06); da = r.uniform(-.13, .13)
            for s in range(1, N + 1): u = s / N; an = a0 + da * u + .55 * math.sin(math.pi * min(1, u * 1.15)) - .38 * ss(.55, 1, u); pts.append(add(pts[-1], ((sx * .055 + la * .12) * (.15 + u), math.cos(an), -math.sin(an)), L / N))
            tw = r.uniform(-.8, .8) + sx * .35; nn = [flow(nor(sub(pts[min(N, s + 1)], pts[max(0, s - 1)])), (math.sin(tw), .30, math.cos(tw))) for s in range(N + 1)]; sciolta(G, pts, nn, c['largo'] * k * r.uniform(.75, 1.2), Qs[('ciuffo', (i + b) % 2)], prof=lambda t: (.60 + .40 * np.sin(math.pi * np.minimum(1, t * 1.25))) * (1 - .82 * vs(.55, 1, t)) + .02, coppa=.35)
    return G
def zampa(o, s): # pullo: due dita avanti e due dietro, corte e grassocce
    F = lin('#c99e95'); hip, h = (s * .0240, .0450, .0080), (s * .0262, .0080, .0120); G = Geo(hip); sk = lambda t, y: F * ((.86 + .18 * abs(math.sin(t * 24)) ** .6) * (.90 + .12 * y)); G.tube([hip, (s * .0254, .0250, .0100), h], [(.0062, .0062), (.0050, .0050), (.0054, .0050)], sk, up=(0, 0, 1), rad=8, sub1=3); G.ball(h, (.0064, .0050, .0064), F * .95, 10, 6)
    for ax, L1 in ((-.30, .0265), (.26, .0310), (2.72, .0180), (3.50, .0235)):
        dx, dz = math.sin(ax) * s * L1, math.cos(ax) * L1; e = add(h, (dx, -.0050, dz)); kn = [1 + .12 * (i % 2) for i in range(5)]; G.tube([add(h, (dx * t, -.0050 * t + .0026 * math.sin(t * 3.1), dz * t)) for t in (0, .25, .5, .75, 1)], [((.0044 - .0003 * i) * k, (.0040 - .0003 * i) * k) for i, k in enumerate(kn)], sk, rad=7, sub1=2); G.ball(e, (.0036, .0031, .0036), F, 8, 5); G.tube([add(e, (-dx * .04, .0010, -dz * .04)), add(e, (dx * .16, .0014, dz * .16)), add(e, (dx * .30, -.0030, dz * .30))], [(.0021, .0020), (.0015, .0015), (.0003, .0003)], lin('#6d5a55'), rad=6, sub1=2)
    return G
# ================= LA FOTOGRAFIA =================
MIS = dict(mamma=dict(bu=44, bv=26, hu=48, hv=30, au=24, av=10, W=2048, H=1024, WN=1536, HN=768, gabbia=.0085, raggio=.022), pullo=dict(bu=28, bv=16, hu=36, hv=22, au=14, av=7, W=1536, H=768, WN=1024, HN=512, gabbia=.0065, raggio=.017)); R_C, R_A, R_T = (0, .445, .490, 1), (0, 0, .425, .435), (.500, .555, 1, 1)
def solo(g, n): q = Geo(g.o); q.p, q.n, q.c, q.u, q.i = g.p, g.n, g.c, g.u, g.i[:n]; return q
def fodera(o, mat): A = Ala(o); D, K = np.meshgrid(np.linspace(-.13, 1.04, 40), np.linspace(-1.07, 1.12, 20)); P, n = A(D, K, .0002); a = (np.arange(19)[:, None] * 40 + np.arange(39)[None]).ravel(); return maglia('fodera', P.reshape(-1, 3), np.stack([a, a + 40, a + 41, a + 1], 1), mat, mm(mm(np.repeat(Q['orlo'][None] * .8, P.size // 3, 0), al([.52, .47, .38]), vs(.62, .42, D.ravel())), pelleC(o, P.reshape(-1, 3)) * .9, vs(.14, .04, D.ravel()))) # la pelle scura sotto le penne dell'ala: fra una e l'altra non si vede mai il vuoto
def cuoci(o):
    m = MIS[o.nome]; r = np.random.default_rng(5 if o is M_ else 11); rr = random.Random(77 if o is M_ else 31); occhi_(o, 1 if o is M_ else 1.22); Qs = strisce(.43, 1, .545); G = {}; at = nor((0, 1, .30)); DT = raggi(at); o.b1 = next(b for b in np.arange(1.7, 3.05, .01) if vH(o.gV, o.HC, DT(np.full(24, b), np.arange(24) / 24 * math.tau))[:, 1].mean() < o.taglio); X_ = np.array(at); o.b0 = anello(o.cV, o.centro, o.asse, lambda P: np.arccos(np.clip((vN(P - o.HC) * X_).sum(-1), -1, 1)) - (o.b1 - .07), 1.5, .1, -1)
    G['petto'] = stella(o.gV, o.centro, o.asse, o.b0, math.pi, m['bu'], m['bv'], R_C); sotto_(o, G['petto'], at); G['head'] = stella(o.gV, o.HC, at, 0, o.b1, m['hu'], m['hv'], R_T, .0022); G['wing'] = forma_ala(o, R_A, Qs, m['au'], m['av']); G['body'] = forma_coda(o, Qs, rr); G['crest'] = forma_ciuffo(o, Qs, rr)
    print('RISULTATO forme', o.nome, 'tagli', round(o.b0, 2), round(o.b1, 2), {k: (len(g.p), len(g.i) // 3) for k, g in G.items()}, flush=True)
    if 'solo_forme' not in ARG:
        sc = pulito(1.12); pm, lm = materia(), liscia(); k = 2 if PROVA else 1; t0 = __import__('time').time(); pelle = lambda P: np.where((perlato(o, P) > 0)[:, None], Q['orlo'], pelleC(o, P)) * .86
        c = [(*bassa('petto', G['petto']), [vesti_corpo(o, r).ogg('p_corpo', pm), sotto('s_corpo', G['petto'], pelle, .0001, lm)]), (*bassa('head', G['head']), [vesti_testa(o, r).ogg('p_testa', pm), sotto('s_testa', G['head'], pelle, .0001, lm)]), (*bassa('wing', solo(G['wing'], G['wing'].n1)), [vesti_ala(o, r).ogg('p_ala', pm), fodera(o, lm)])]
        print('RISULTATO penne', o.nome, [sum(len(z.data.polygons) for z in a) for _, _, a in c], round(__import__('time').time() - t0), 's', flush=True); fotografa_(sc, c, 'perla_' + o.nome, m['W'] // k, m['H'] // k, m['WN'] // k, m['HN'] // k, m['gabbia'], m['raggio'], incolla(Qs)); print('RISULTATO cotta', o.nome, round(__import__('time').time() - t0), 's', flush=True)
    return G
def viste(o, G, extra, nome): # quattro viste del modello leggero con le sue foto, per giudicare prima di metterlo nel gioco
    sc = pulito(.55); sc.cycles.samples = 24; sole = bpy.data.objects.new('sole', bpy.data.lights.new('sole', 'SUN')); sole.data.energy = 3.0; sole.data.angle = .12; sole.rotation_euler = (.75, .25, .6); sc.collection.objects.link(sole); m = bpy.data.materials.new('foto'); m.use_nodes = True; t = m.node_tree; N, K = t.nodes, t.links; b = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = .85; b.inputs['Specular IOR Level'].default_value = .2; x, y, z = N.new('ShaderNodeTexImage'), N.new('ShaderNodeTexImage'), N.new('ShaderNodeNormalMap'); x.image = bpy.data.images.load(os.path.join(OUT, 'perla_' + o.nome + '_c.png')); y.image = bpy.data.images.load(os.path.join(OUT, 'perla_' + o.nome + '_n.png')); y.image.colorspace_settings.name = 'Non-Color'; K.new(x.outputs[0], b.inputs['Base Color']); K.new(y.outputs[0], z.inputs['Color']); K.new(z.outputs[0], b.inputs['Normal']); vm = liscia('vc'); nero = bpy.data.materials.new('nero'); nero.use_nodes = True; bn = next(n for n in nero.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); bn.inputs['Base Color'].default_value = (.012, .008, .006, 1); bn.inputs['Roughness'].default_value = .08
    wr = G['wing'].mirror(); wr.o = (-G['wing'].o[0], *G['wing'].o[1:])
    for k, g in list(G.items()) + [('wingR', wr)]: maglia(k, np.array(g.p) + np.array(g.o), np.array(g.i).reshape(-1, 3), m, None, g.u)
    for k, g in extra.items(): maglia(k, np.array(g.p) + np.array(g.o), np.array(g.i).reshape(-1, 3), vm, np.array([q if len(q) == 3 else rgb(q) for q in g.c]))
    for e in o.occhi: bpy.ops.mesh.primitive_uv_sphere_add(radius=e['r'], location=B3(add(e['e'], e['d'], -e['r'] * .5)), segments=24, ring_count=16); q = bpy.context.object; q.data.materials.append(nero); [setattr(p, 'use_smooth', True) for p in q.data.polygons]
    c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(c); sc.camera = c; c.data.lens = 70; sc.render.resolution_x, sc.render.resolution_y = 620, 760; sc.render.image_settings.file_format = 'PNG'; R = 1.12 if o is M_ else .60; mira = Vector(B3((0, .01, -.04) if o is M_ else (0, .135, -.015)))
    for i, (x, y, z) in enumerate([(1, .22, .28), (.62, .40, -.85), (.42, .18, 1), (.98, .95, -.30)]): p = Vector(B3((x, y, z))).normalized() * R; c.location = mira + p; c.rotation_euler = (-p).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = os.path.join(OUT, f'vista_{nome}_{i}.png'); bpy.ops.render.render(write_still=True)
USC = {}
def pelle_(G): # testa, collo, corpo e coda in una forma sola, nelle misure del corpo: nel gioco si piega con le ossa
    q = Geo(); f0 = 0
    for g in (G['petto'], G['head'], G['body']): q.p += [add(p, g.o) for p in g.p]; q.n += g.n; q.c += g.c; q.u += g.u; q.i += [int(i) + f0 for i in g.i]; f0 += len(g.p)
    return q
def pezzi(G): return dict(pelle=pelle_(G), wing=G['wing'], crest=G['crest'])
def scala(g, u): q = Geo(mul(g.o, u)); q.p = [mul(p, u) for p in g.p]; q.n, q.c, q.u, q.i = g.n, g.c, g.u, g.i; return q
if 'mamma' in SOLO:
    G = cuoci(M_); USC['mamma'] = dict(g={k: pacco(g) for k, g in pezzi(G).items()}); extra = dict(beak=MA['beak'], giu=MA['beccogiu'], skin=MA['skin'])
    if 'viste' in ARG: viste(M_, G, extra, 'mamma')
if 'pulli' in SOLO:
    G = cuoci(P_); T3 = testa(tuple(P_.HC), P_.HK, dict(LOD['nido'], cr=2, br=12, bs=4, hu=8, hv=6), 7, P_.PH); rosa = lin('#d2ab9b'); base_ = rgb(P.beak); mix3 = lambda c: (rosa * np.clip(c.mean() / base_.mean(), .45, 1.5)) if c.mean() > .02 else c
    def becco_(g): q = Geo(g.o); q.p, q.n, q.u, q.i = g.p, g.n, g.u, g.i; q.c = [mix3(np.asarray(rgb(c))) for c in g.c]; return q
    Z_ = dict(beak=becco_(T3['S']), beccogiu=becco_(T3['J']), zampaL=zampa(P_, 1), zampaR=zampa(P_, -1)); u = P_.u
    if 'viste' in ARG: viste(P_, G, Z_, 'pullo')
    USC['pullo'] = dict(PH=[round(x * u, 5) for x in P_.PH], PW=[round(x * u, 5) for x in P_.PW], eyes=[dict(p=[round(x * u, 5) for x in add(e['e'], e['d'], -e['r'] * .50)], d=[round(x, 4) for x in nor(add(e['d'], (0, -.02, .08)))], r=round(e['r'] * u, 5)) for e in P_.occhi], g={k: pacco(scala(g, u)) for k, g in {**pezzi(G), **Z_}.items()})
json.dump(USC, open(os.path.join(OUT, 'forme_' + '_'.join(SOLO) + '.json'), 'w'), separators=(',', ':'))
# il file del gioco: si scrive quando ci sono tutte e due le meta' (si possono cuocere in due finestre insieme)
F2 = [os.path.join(OUT, 'forme_' + k + '.json') for k in ('mamma', 'pulli')]; T_U = USC if len(SOLO) == 2 else {**json.load(open(F2[0])), **json.load(open(F2[1]))} if all(os.path.exists(f) for f in F2) else None
if T_U: open(os.path.join(OUT, 'famiglia_perla.js'), 'w', newline='\n', encoding='utf-8').write("// generato da art/blender/perla.py: non modificare a mano\nconst U = n => new URL('../foto/' + n, import.meta.url).href;\nexport default { col: U('famiglia_col_perla.webp'), nor: U('famiglia_nor_perla.webp'), pcol: U('famiglia_pcol_perla.webp'), pnor: U('famiglia_pnor_perla.webp'), forme: " + json.dumps(T_U, separators=(',', ':')) + " };\n"); print('RISULTATO file', os.path.getsize(os.path.join(OUT, 'famiglia_perla.js')) // 1024, 'KB')
