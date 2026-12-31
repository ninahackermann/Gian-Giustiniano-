"""Il forno dei nidi. Ogni pista ha il suo nido: qui ci sono le mani (tornire, piegare, intrecciare, ritagliare) e il forno di Blender, che cuoce su un foglio solo
il colore, l'ombra fra un pezzo e l'altro, il rilievo dei materiali e la luce delle lampade. Ogni nido e' un file accanto a questo (nido_isola.py, nido_neve.py, ...).
blender --background --python nido_<nome>.py -- cartella_uscita [campioni] [prova] [senza_letto]
Scrive nido_<nome>.json (forme, nel formato di famiglia.js: il colore dei punti dice metallo, ruvidezza, luce propria), nido_<nome>.webp (colore, trasparente solo
intorno ai ritagli) e nido_<nome>_n.webp (rosso e verde: rilievo; blu: la luce delle lampade)."""
import sys, os
QUI_N = os.path.dirname(os.path.abspath(__file__)); P_ = open(os.path.join(QUI_N, 'perla.py'), encoding='utf-8').read(); exec(P_[:P_.index("# ================= CHI SI VESTE")])
V_ = open(os.path.join(QUI_N, 'nido_vulcano.py'), encoding='utf-8').read(); LETTO = 'senza_letto' not in ARG; PX = 140.; rumore, mesc = PP.rumore, PP.mesc; W, H = 2048, 1024
for a_, b_ in (('D0, R0 = np.array', 'def basalto'), ('def emette', 'def il_letto'), ('def griglia_', 'def taglia_')): exec(V_[V_.index(a_):V_.index(b_)])
sm = lambda a, b, x: vs(a, b, np.asarray(x, float)); DE, LA = np.array([D0[0], 0, D0[1]]), np.array([R0[0], 0, R0[1]]) # verso chi guarda, e alla sua destra
dice = lambda *a: print('RISULTATO', *a, flush=True)
# ================= LE MANI: ogni forma e' una griglia di punti (righe, colonne, 3) =================
def tondo(L, n=48, onda=None, g0=-180., g1=180.): # al tornio: L = [(raggio, altezza), ...] dal basso in alto; onda(gradi, t) allarga o stringe
    L = np.asarray(L, float); g = np.linspace(g0, g1, n + 1); a = np.radians(g); k = np.ones((len(L), n + 1)) if onda is None else np.array([onda(g, t) for t in np.linspace(0, 1, len(L))]); r = L[:, :1] * k; return (r * np.sin(a))[..., None] * LA + (r * np.cos(a))[..., None] * DE + L[:, 1][:, None, None] * np.array([0, 1., 0])
def cornice_(P, su0=(0.02, 1, .01)): # le due direzioni di traverso lungo una linea, senza che si attorcigli
    T = vN(np.gradient(P, axis=0)); n = np.cross(np.cross(T[0], su0), T[0]); n = n if np.linalg.norm(n) > .05 else np.cross(np.cross(T[0], (1, .1, .2)), T[0]); A = [vN(n)]
    for t in T[1:]: q = A[-1] - t * (A[-1] @ t); A.append(vN(q))
    A = np.array(A); return A, np.cross(T, A)
def tubo(P, r, lati=6, su0=(0.02, 1, .01), schiaccia=(1, 1), giro=0.): # r: numero o elenco lungo la linea
    P = np.asarray(P, float); A, B = cornice_(P, su0); a = np.linspace(0, math.tau, lati + 1) + np.linspace(0, giro, len(P))[:, None]; r = np.broadcast_to(np.asarray(r, float), (len(P),))[:, None, None]; return P[:, None] + r * (A[:, None] * (np.cos(a) * schiaccia[0])[..., None] + B[:, None] * (np.sin(a) * schiaccia[1])[..., None])
def nastro(P, largo, su0=(0.02, 1, .01), m=2, gobba=0.): # una striscia lungo P, larga `largo` (numero o elenco), di piatto rispetto a su0
    P = np.asarray(P, float); A, B = cornice_(P, su0); e = np.linspace(-.5, .5, m + 1); l = np.broadcast_to(np.asarray(largo, float), (len(P),))[:, None, None]; return P[:, None] + l * e[None, :, None] * B[:, None] + (gobba * (1 - 4 * e * e))[None, :, None] * l * A[:, None]
def palla(o, r, nu=12, nv=8, assi=(LA, np.array([0, 1., 0]), DE), da=0., a=math.pi): # r: tre raggi; da, a: solo una fetta dal basso
    A, B = np.meshgrid(np.linspace(0, math.tau, nu + 1), np.linspace(da, a, nv + 1)); r = np.broadcast_to(np.asarray(r, float), (3,)); e = np.stack([np.sin(B) * np.sin(A), -np.cos(B), np.sin(B) * np.cos(A)], -1); return np.asarray(o) + sum((e[..., i] * r[i])[..., None] * np.asarray(assi[i]) for i in range(3))
def curva(P, n): # passa per tutti i punti
    P = np.asarray(P, float); d = np.concatenate([[0], np.sqrt(np.linalg.norm(np.diff(P, axis=0), axis=1)).cumsum()]); Q = np.concatenate([[2 * P[0] - P[1]], P, [2 * P[-1] - P[-2]]]); t = np.linspace(0, d[-1], n); k = np.clip(np.searchsorted(d, t, 'right') - 1, 0, len(P) - 2); u = ((t - d[k]) / (d[k + 1] - d[k]))[:, None]; a, b, c, e = Q[k], Q[k + 1], Q[k + 2], Q[k + 3]; return .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - e) * u ** 2 + (3 * b - a - 3 * c + e) * u ** 3)
def assi(o, su, lato=None, k=1.): # la matrice che porta un oggetto (in piedi, y in su, x a destra) in o, con l'alto verso su
    y = vN(np.asarray(su, float)); x = np.asarray(LA if lato is None else lato, float); x = vN(x - y * (x @ y)); z = np.cross(x, y); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x * k, y * k, z * k, o; return M
def sposta(P, M): return np.asarray(P) @ M[:3, :3].T + M[:3, 3]
def normali(P, cu, cv): # dalla griglia; cu, cv: si chiude su se stessa
    def d(ax, c): q = (np.roll(P, -1, ax) - np.roll(P, 1, ax)); n = P.shape[ax]; i = [slice(None)] * 3; j = [slice(None)] * 3; i[ax], j[ax] = 0, n - 1; g = np.gradient(P, axis=ax); q[tuple(i)] = (np.take(P, 1, ax) - np.take(P, n - 2, ax)) if c else np.take(g, 0, ax); q[tuple(j)] = q[tuple(i)] if c else np.take(g, n - 1, ax); return q
    N = np.cross(d(1, cu), d(0, cv)); l = np.linalg.norm(N, axis=-1); m = l < 1e-9 * max(1e-9, l.max()) + 1e-12
    if m.any(): # dove la griglia si stringe in un punto: la media del giro, o del giro accanto se e' tutto un punto (i poli di una palla)
        q = N.mean(1, keepdims=True); v = np.linalg.norm(q[:, 0], axis=-1) < 1e-9 * max(1e-9, l.max()) + 1e-12
        for i in np.nonzero(v)[0]: q[i] = next((N[j].mean(0, keepdims=True) for j in (i + 1, i - 1) if 0 <= j < len(N) and not v[j]), q[i])
        N = N + np.where(m[..., None], q, 0)
    return vN(N)
# ================= I MATERIALI: un disegno (colore e rilievo) ripetuto ogni tanti metri, piu' un poco di grana =================
MATE = {}
def mate(nome, dis=None, passo=(1., 1.), tinta='#ffffff', ril=.010, grana=(9., .10, .0), macchie=(1.3, .10)): # dis = (colore h x w x 3, rilievo h x w da 0 a 1), dal basso in alto; ril: quanto e' alto in metri; grana: scala, quanto cambia il colore, quanti metri di rilievo
    MATE[nome] = dict(nome=nome, dis=dis, passo=passo, tinta=tinta, ril=ril, grana=grana, macchie=macchie); return nome
def accendi(q): # il materiale di Blender, con tre uscite: solo colore, solo luce, lampada
    m = bpy.data.materials.new(q['nome']); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N, K = t.nodes, t.links; out = N.new('ShaderNodeOutputMaterial'); at = N.new('ShaderNodeAttribute'); at.attribute_name = 'Col'; col, alto = at.outputs['Color'], None
    mol = lambda a, b: (lambda v: (v.__setattr__('operation', 'MULTIPLY'), K.new(a, v.inputs[0]), K.new(b, v.inputs[1]), v.outputs[0])[3])(N.new('ShaderNodeVectorMath'))
    def conto(op, a, b, c=None):
        n = N.new('ShaderNodeMath'); n.operation = op
        for i, x in enumerate((a, b, c)):
            if x is None: continue
            if isinstance(x, (int, float)): n.inputs[i].default_value = x
            else: K.new(x, n.inputs[i])
        return n.outputs[0]
    c = N.new('ShaderNodeRGB'); c.outputs[0].default_value = (*al(esa(q['tinta'])), 1); col = mol(col, c.outputs[0]); geo_ = N.new('ShaderNodeNewGeometry')
    if q['dis'] is not None:
        u = N.new('ShaderNodeUVMap'); u.uv_map = 'M'; mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / q['passo'][0], 1 / q['passo'][1], 1); K.new(u.outputs[0], mp.inputs[0]); x, y = N.new('ShaderNodeTexImage'), N.new('ShaderNodeTexImage'); x.image, y.image = immagine(q['nome'] + 'c', q['dis'][0], True), immagine(q['nome'] + 'h', np.clip(q['dis'][1], 0, 1), False); K.new(mp.outputs[0], x.inputs[0]); K.new(mp.outputs[0], y.inputs[0]); col = mol(col, x.outputs['Color']); alto = conto('MULTIPLY', y.outputs['Color'], q['ril'])
    for sc_, k, h in ((q['grana'][0], q['grana'][1], q['grana'][2]), (*q['macchie'], 0)):
        if not k and not h: continue
        z = N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = sc_; z.inputs['Detail'].default_value = 4; K.new(geo_.outputs['Position'], z.inputs['Vector']); f = z.outputs[0]; v = conto('MULTIPLY_ADD', conto('SUBTRACT', f, .5), 4 * k, 1.); w = N.new('ShaderNodeVectorMath'); w.operation = 'SCALE'; K.new(col, w.inputs[0]); K.new(v, w.inputs['Scale']); col = w.outputs[0]
        if h: g = conto('MULTIPLY', f, h); alto = g if alto is None else conto('ADD', alto, g)
    e, d, l = N.new('ShaderNodeEmission'), N.new('ShaderNodeBsdfDiffuse'), N.new('ShaderNodeEmission'); K.new(col, e.inputs['Color']); K.new(col, d.inputs['Color']); K.new(col, l.inputs['Color'])
    if alto is not None: b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = 1; b.inputs['Distance'].default_value = 1; K.new(alto, b.inputs['Height']); K.new(b.outputs[0], d.inputs['Normal'])
    tx = N.new('ShaderNodeTexImage'); N.active = tx; q['m'], q['usa'], q['tx'], q['lampada'] = m, (lambda k: K.new({'colore': e, 'luce': d, 'lampada': l}[k].outputs[0], out.inputs['Surface'])), tx, l; return m
# ================= IL NIDO =================
class Nido:
    def __init__(s, nome, seme=5): s.nome, s.z, s.cop, s.ric, s.foto_, s.gr, s.rr = nome, [], [], [], {}, None, np.random.default_rng(seme); s.COL, s.NOR, s.LAM, s.ALFA = np.ones((H, W, 3)) * .4, np.zeros((H, W, 3)), np.zeros((H, W)), np.ones((H, W)); s.NOR[..., 2] = 1
    # una pezza: P griglia di punti; dens: quanto spazio merita sul foglio; da / verso: da che punto o in che direzione guardano le facce; m = (metallo, ruvidezza, luce propria)
    def pezza(s, P, mat, dens=1., da=None, verso=None, tinta=None, m=(0., .8, 0.), cu=False, cv=False, UM=None, lampada=0.):
        P = np.asarray(P, float); nv, nu = P.shape[0] - 1, P.shape[1] - 1; U = np.concatenate([[0], np.linalg.norm(np.diff(P, axis=1), axis=2).mean(0).cumsum()]); V = np.concatenate([[0], np.linalg.norm(np.diff(P, axis=0), axis=2).mean(1).cumsum()]); N = normali(P, cu, cv); T = griglia_(nu, nv); q = P.reshape(-1, 3); w = np.cross(q[T[:, 1]] - q[T[:, 0]], q[T[:, 2]] - q[T[:, 0]]); gn = N.reshape(-1, 3)[T].mean(1)
        if (w * gn).sum() < 0: T = T[:, ::-1]
        if da is not None or verso is not None:
            f = (P - np.asarray(da, float)) if da is not None else np.broadcast_to(np.asarray(verso, float), P.shape)
            if (N * f).sum() < 0: N = -N; T = T[:, ::-1]
        ar = np.linalg.norm(w, axis=1) > 1e-9; T = T[ar]; UU, VV = np.meshgrid(U, V); UM = np.stack([UU, VV], -1) if UM is None else np.asarray(UM, float); t = np.ones(3) if tinta is None else (al(esa(tinta)) if isinstance(tinta, str) else np.asarray(tinta, float)); s.z.append(dict(P=P, N=N, T=T, U=UU / max(U[-1], 1e-6), V=VV / max(V[-1], 1e-6), a=max(U[-1] * dens, .02), b=max(V[-1] * dens, .02), mat=mat, UM=UM, tinta=np.broadcast_to(t, P.shape), m=m, gr=s.gr, lampada=lampada)); return len(s.z) - 1
    def gruppo(s, nome): s.gr = nome; return s
    def __enter__(s): return s
    def __exit__(s, *a): s.gr = None
    def copia(s, nome, *M): s.cop += [(nome, m) for m in M] # le copie stanno nello stesso posto del foglio
    # un ritaglio: una foglia, un rametto, una penna fotografati di fronte (foto) e messi su una griglia di punti
    def ritaglio(s, P, foto, u=(0, 1), v=(0, 1), verso=None, muove=1.): P = np.asarray(P, float); nv, nu = P.shape[0] - 1, P.shape[1] - 1; x, y = np.meshgrid(np.linspace(*u, nu + 1), np.linspace(*v, nv + 1)); n = np.broadcast_to(vN(np.asarray(verso, float)) if verso is not None else vN(DE * .5 + (0, 1, 0)), P.shape); s.ric.append(dict(P=P, N=n, T=griglia_(nu, nv), foto=foto, x=x, y=y, muove=muove)) # muove: quanto dondola la punta col vento
    def foto(s, k, w, h, C, A, N=None): s.foto_[k] = dict(w=w, h=h, C=C, A=A, N=N)
    # ---------- il foglio: a sinistra il letto (1024 x 1024), a destra tutto il resto ----------
    def impacca(s):
        fissi = sorted(s.foto_.items(), key=lambda q: -q[1]['h'])
        def prova(k):
            sk = [[0, 0, 1024]]; posti = {} # il profilo: x, y, larghezza
            def metti(w, h):
                best = None
                for i in range(len(sk)):
                    x = sk[i][0]
                    if x + w > 1024: break
                    y, r, j = 0, w, i
                    while r > 0: y = max(y, sk[j][1]); r -= sk[j][2] if j > i else sk[j][2]; j += 1
                    if y + h <= 1024 and (best is None or y + h < best[0]): best = (y + h, x, y)
                if best is None: return None
                _, x, y = best; nuovo, L = [], [x, y + h, w]
                for a in sk:
                    if a[0] + a[2] <= x or a[0] >= x + w: nuovo.append(a); continue
                    if a[0] < x: nuovo.append([a[0], a[1], x - a[0]])
                    if a[0] + a[2] > x + w: nuovo.append([x + w, a[1], a[0] + a[2] - x - w])
                nuovo.append(L); nuovo.sort(); sk[:] = nuovo; return x, y
            for n, q in fissi:
                p = metti(q['w'] + 4, q['h'] + 4)
                if p is None: return None
                posti[n] = (p[0] + 2, p[1] + 2)
            R = []
            for i, z in enumerate(s.z): a, b = z['a'] * k, z['b'] * k; g = b > a; w, h = (b, a) if g else (a, b); R.append((max(6, min(1016, round(w))) + 6, max(5, round(h)) + 6, g, i))
            for w, h, g, i in sorted(R, key=lambda q: (-q[1], -q[0])):
                p = metti(w, h)
                if p is None: return None
                posti[i] = (p[0] + 3, p[1] + 3, w - 6, h - 6, g)
            return posti
        a, b = 1., 3000.
        for _ in range(26): m = math.sqrt(a * b); a, b = (m, b) if prova(m) else (a, m)
        s.posti = prova(a); s.px = a; assert s.posti, 'non ci sta'
        for i, z in enumerate(s.z): x, y, w, h, g = s.posti[i]; p, q = (z['V'], z['U']) if g else (z['U'], z['V']); z['F'] = np.stack([(x + .5 + p * (w - 1)) / 1024, (y + .5 + q * (h - 1)) / 1024], -1)
        dice('foglio', len(s.z), 'pezze', round(s.px), 'punti al metro')
    # ---------- il forno ----------
    def oggetto(s, nome, L): # L = [(pezza, matrice o None)]: una sola forma, con due mappe: U (foglio) e M (metri)
        P, N, T, U, M, C, I, k = [], [], [], [], [], [], [], 0; mats = sorted({z['mat'] for z, _ in L})
        for z, A in L: p, n = z['P'].reshape(-1, 3), z['N'].reshape(-1, 3); p, n = (p, n) if A is None else (sposta(p, A), vN(n @ np.linalg.inv(A[:3, :3]))); P.append(p); N.append(n); T.append(z['T'] + k); U.append(z['F'].reshape(-1, 2)); M.append(z['UM'].reshape(-1, 2)); C.append(z['tinta'].reshape(-1, 3)); I.append(np.full(len(z['T']), mats.index(z['mat']))); k += len(p)
        P, N, T, U, M, C, I = map(np.concatenate, (P, N, T, U, M, C, I)); o = maglia(nome, P, T, accese(mats[0]), C, U); l = o.data.uv_layers.new(name='M'); l.data.foreach_set('uv', M.astype(np.float32)[T.ravel()].ravel()); [o.data.materials.append(accese(m)) for m in mats[1:]]; o.data.polygons.foreach_set('material_index', I.astype(np.int32)); o.data.normals_split_custom_set_from_vertices([B3(x) for x in N]); o.data.uv_layers['U'].active_render = True; o.data.uv_layers.active = o.data.uv_layers['U']; return o
    def cuoci(s, cielo=1., altri=None, lampade=None, terra=True, scuro=.92, caldo=(1., 1., 1.)): # caldo: l'ombra tira al colore (esponente per rosso, verde, blu)
        sc = pulito(cielo); sc.cycles.max_bounces = 4; [q.pop('m', None) for q in MATE.values()]; a = s.oggetto('nido', [(z, None) for z in s.z]); per = {}
        for z in s.z: per.setdefault(z['gr'], []).append(z)
        L = [(z, m) for g, m in s.cop for z in per[g]]; b = s.oggetto('copie', L) if L else None; k = 40; g = np.linspace(-3.4, 3.4, k); X, Z = np.meshgrid(g, g); R = np.hypot(X, Z); i = (np.arange(k - 1)[:, None] * k + np.arange(k - 1)[None]).ravel(); lm = liscia('letto_'); F = np.stack([i, i + k, i + k + 1, i + 1], 1); F = F[(R.ravel()[F] < 3.38).all(1)]; maglia('letto_', np.stack([X, letto(R), Z], -1).reshape(-1, 3), F, lm, np.repeat(s.COL[:, :1024].mean((0, 1))[None] ** 2.2, k * k, 0)); maglia('terra_', [(-9, 0, -9), (9, 0, -9), (9, 0, 9), (-9, 0, 9)], [(0, 3, 2, 1)], lm, np.ones((4, 3)) * .22) if terra else None; altri(sc) if altri else None
        def passa(tipo, quale, camp, srgb=False, **kw):
            im = bpy.data.images.new('p' + quale + tipo, 1024, 1024, alpha=False, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; sc.cycles.samples = camp
            for q in MATE.values():
                if 'm' in q: q['usa'](quale); q['tx'].image = im
            for z in sc.objects: z.select_set(z is a)
            bpy.context.view_layer.objects.active = a; bpy.ops.object.bake(type=tipo, margin=5, use_clear=True, **kw); return leggi(im)[..., :3]
        c = passa('EMIT', 'colore', 6); l = passa('DIFFUSE', 'luce', max(24, CAMP * 3), pass_filter={'DIRECT', 'INDIRECT'}); n = passa('NORMAL', 'luce', 12); m = c.sum(-1) > 1e-5; f = lambda q: pulisci(q, m); l = f(l.mean(-1)); s.luce = l; tono = np.clip(l, .04, 1.12) ** scuro; ax, ay = slice(0, 1024), slice(1024, 2048); s.COL[ax, ay] = vista_(np.clip(c * tono[..., None] ** np.array(caldo), 0, 1)); s.NOR[ax, ay] = np.where(m[..., None], n * 2 - 1, (0, 0, 1))
        if lampade: # la luce calda delle lampade, da sola
            next(x for x in sc.world.node_tree.nodes if x.type == 'BACKGROUND').inputs[1].default_value = 0; lampade(sc); w = f(passa('DIFFUSE', 'luce', max(48, CAMP * 5), pass_filter={'DIRECT', 'INDIRECT'}).mean(-1)); s.LAM[ax, ay] = np.clip(1 - np.exp(-w * 1.3), 0, 1)
        for k, q in s.foto_.items(): x, y = s.posti[k]; y0, x0 = slice(y, y + q['h']), slice(1024 + x, 1024 + x + q['w']); s.COL[y0, x0], s.ALFA[y0, x0], s.NOR[y0, x0] = q['C'], q['A'], (0, 0, 1) if q['N'] is None else q['N']
        dice('cotto', 'ombra', np.quantile(l[m], (.05, .5, .95)).round(2), 'pieno', round(float(m.mean()), 2))
    def letto(s, fun, spento=.86, k=.86): # fun(rr) stende sul fondo cio' di cui e' fatto il letto; poi una fotografia dall'alto
        p = os.path.join(OUT, f'letto_{s.nome}.npz')
        if not LETTO and os.path.exists(p): d = np.load(p); s.COL[:, :1024], s.NOR[:, :1024] = d['c'], d['n']; return
        sc = pulito(1.0); fun(np.random.default_rng(7)); n = 1024 // (2 if PROVA else 1); a = scatta(sc, n, n, (0, 20, 0), (0, 0, 0), 7.0, max(24, CAMP * 2), 'letto_c.png', su='giu'); vl = bpy.context.view_layer; vl.material_override = emette('norma', normale_); b = scatta(sc, n, n, (0, 20, 0), (0, 0, 0), 7.0, 16, 'letto_n.png', True, 'giu'); z2 = lambda q: np.repeat(np.repeat(q, 2, 0), 2, 1) if PROVA else q; a, b = z2(a), z2(b); col = np.clip(a[..., :3], 0, 1); m = col.mean((0, 1)); col = np.clip((m + (col - m) * spento) * k, 0, 1); nn = b[..., :3] * 2 - 1; nn[..., 2] = np.maximum(nn[..., 2], .15); nn /= np.linalg.norm(nn, axis=-1, keepdims=True); s.COL[:, :1024], s.NOR[:, :1024] = col, nn; np.savez_compressed(p, c=col.astype(np.float32), n=nn.astype(np.float32)); dice('letto', round(time.time() - t0), 's')
    # ---------- fuori dal forno ----------
    def esporta(s, qual=(80, 84), orlo=3.38):
        nu, nv = 44, 8; th = np.linspace(0, math.tau, nu + 1); R_ = np.array([.001, .7, 1.4, 2.0, 2.4, 2.75, 3.0, 3.2, orlo]); y = letto(R_) + .045; y[-1] -= .10; X = np.stack([np.cos(th)[None] * R_[:, None], np.repeat(y[:, None], nu + 1, 1), np.sin(th)[None] * R_[:, None]], -1); s_ = np.gradient(letto(R_), R_); N = np.stack([-np.cos(th)[None] * s_[:, None], np.ones((nv + 1, nu + 1)), -np.sin(th)[None] * s_[:, None]], -1); T = griglia_(nu, nv); q = X.reshape(-1, 3); w = np.cross(q[T[60][1]] - q[T[60][0]], q[T[60][2]] - q[T[60][0]]); T = T if w[1] > 0 else T[:, ::-1]
        per = {}; [per.setdefault(z['gr'], []).append(z) for z in s.z]; L = [(z, None) for z in s.z] + [(z, m) for g, m in s.cop for z in per[g]]; P, NN, U, C, I, k = [X.reshape(-1, 3)], [vN(N.reshape(-1, 3))], [np.stack([(.5 + X[..., 0] / 7) * .5, .5 - X[..., 2] / 7], -1).reshape(-1, 2)], [np.tile((0, .92, 0), (X.shape[0] * X.shape[1], 1))], [T], X.shape[0] * X.shape[1]
        for z, A in L: p, n = z['P'].reshape(-1, 3), z['N'].reshape(-1, 3); p, n = (p, n) if A is None else (sposta(p, A), vN(n @ np.linalg.inv(A[:3, :3]))); P.append(p); NN.append(n); f = z['F'].reshape(-1, 2); U.append(np.stack([.5 + f[:, 0] / 2, f[:, 1]], 1)); C.append(np.tile(np.asarray(z['m'], float), (len(p), 1))); I.append(z['T'] + k); k += len(p)
        out = {'solido': tuple(map(np.concatenate, (P, NN, U, C, I)))}
        if s.ric:
            P, NN, U, C, I, k = [], [], [], [], [], 0
            for r in s.ric: x, y = s.posti[r['foto']]; w, h = s.foto_[r['foto']]['w'], s.foto_[r['foto']]['h']; n = r['P'].shape[0] * r['P'].shape[1]; P.append(r['P'].reshape(-1, 3)); NN.append(r['N'].reshape(-1, 3)); U.append(np.stack([(1024 + x + .5 + r['x'] * (w - 1)) / W, (y + .5 + r['y'] * (h - 1)) / H], -1).reshape(-1, 2)); C.append(np.stack([0 * r['y'], .85 + 0 * r['y'], np.clip(r['muove'] * r['y'], 0, 1)], -1).reshape(-1, 3)); I.append(r['T'] + k); k += n
            out['velo'] = tuple(map(np.concatenate, (P, NN, U, C, I)))
        J = {}
        for k, (p, n, u, c, i) in out.items(): g = type('G', (), {})(); g.p, g.n, g.u, g.o, g.c, g.i = p, n, u, (0, 0, 0), al(np.clip(c, 0, 1)), i.ravel(); J[k] = pacco(g)
        f = os.path.join(OUT, f'nido_{s.nome}.json'); json.dump(J, open(f, 'w'), separators=(',', ':')); sc = pulito(1.); r = sc.render.image_settings
        for n, a, q in (('', np.concatenate([s.COL, s.ALFA[..., None]], -1), qual[0]), ('_n', np.concatenate([s.NOR[..., :2] * .5 + .5, s.LAM[..., None], np.ones((H, W, 1))], -1), qual[1])): im = bpy.data.images.new('f' + n, W, H, alpha=True); im.colorspace_settings.name = 'Non-Color'; im.alpha_mode = 'CHANNEL_PACKED'; im.pixels.foreach_set(np.clip(a, 0, 1).astype(np.float32).ravel()); im.update(); im.filepath_raw = os.path.join(OUT, f'nido_{s.nome}{n}.png'); im.file_format = 'PNG'; im.save(); im.scale(W // 2, H // 2) if n else None; sc.view_settings.view_transform = 'Raw'; r.file_format = 'WEBP'; r.color_mode = 'RGB' if n else 'RGBA'; r.quality = q; im.save_render(os.path.join(OUT, f'nido_{s.nome}{n}.webp'), scene=sc)
        dice('fatto', s.nome, {k: (len(v[0]), len(v[4])) for k, v in out.items()}, os.path.getsize(f) // 1024, 'KB', [os.path.getsize(os.path.join(OUT, f'nido_{s.nome}{n}.webp')) // 1024 for n in ('', '_n')], round(time.time() - t0), 's')
def accese(n): q = MATE[n]; return q['m'] if 'm' in q else accendi(q)
def vista_(c): return np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055)
def pulisci(q, m): # toglie la grana del forno senza mescolare le pezze: la media dei vicini che stanno nel disegno
    k = m.astype(float); a = q * k; b = sfoca(a, 2) / np.maximum(sfoca(k, 2), 1e-6); return np.where(m, .25 * q + .75 * b, 1.)
import time; t0 = time.time()
# ---------- penne e piumino per i letti: uguali a quelle della famiglia, stese lungo la conca ----------
def stendi(S, rr, x, z, phi, L, W_, h0, h1, tipo, C, coppa=.2, storta=.2):
    t = TT[None]; dx, dz = np.cos(phi), np.sin(phi); cu = rr.normal(0, .35, len(x)); a_ = phi[:, None] + cu[:, None] * (t - .5); px = x[:, None] + np.cumsum(np.cos(a_) * np.gradient(TT)[None], 1) * L[:, None] - dx[:, None] * L[:, None] * .5; pz = z[:, None] + np.cumsum(np.sin(a_) * np.gradient(TT)[None], 1) * L[:, None] - dz[:, None] * L[:, None] * .5; r = np.hypot(px, pz); P = np.stack([px, letto(r) + h0[:, None] + (h1 - h0)[:, None] * t + .02 * np.sin(math.pi * t), pz], -1); s = .02; kr = (letto(r + s) - letto(r - s)) / (2 * s); M = vN(np.stack([-kr * px / np.maximum(r, .05), np.ones_like(r), -kr * pz / np.maximum(r, .05)], -1) + rr.normal(0, .10, (len(x), 1, 3))); S.metti(P, M, TT, W_, tipo, rr.integers(0, 4, len(x)), C, rr, coppa, ne=5, storta=storta)
def piumino(rr, N, tinte, tipi=('petto',), lung=(.26, .52), alto=(0, .085), r0=3.45, giro=.75): # un tappeto di penne, tutte piu' o meno in tondo
    S = Piume(); N = int(N * (.55 if PROVA else 1)); r = r0 * np.sqrt(rr.random(N)); w = rr.random(N) * math.tau; x, z = r * np.cos(w), r * np.sin(w); C = np.array([al(esa(h)) for h in tinte])[rr.integers(0, len(tinte), N)] * rr.normal(1, .07, (N, 1)); L = rr.uniform(*lung, N); stendi(S, rr, x, z, np.arctan2(z, x) + math.pi / 2 + rr.normal(0, giro, N) + math.pi * (rr.random(N) < .5), L, L * rr.uniform(.34, .5, N), rr.uniform(alto[0], alto[0] + .035, N), rr.uniform(alto[0] + .02, alto[1], N), rr.choice([PP.TIPI.index(k) for k in tipi], N), C, .28, .24); m = materia(); next(n for n in m.node_tree.nodes if n.type == 'BUMP').inputs['Distance'].default_value = .006; S.ogg('piumino', m)
def fondo(colore, amp=.02): k = 90; g = np.linspace(-3.6, 3.6, k); X, Z = np.meshgrid(g, g); Y = letto(np.hypot(X, Z)) - .015 + amp * rumore(np.random.default_rng(3), k, k, 22, 22); a = (np.arange(k - 1)[:, None] * k + np.arange(k - 1)[None]).ravel(); maglia('fondo', np.stack([X, Y, Z], -1).reshape(-1, 3), np.stack([a, a + k, a + k + 1, a + 1], 1), liscia('fondo'), np.repeat(al(esa(colore))[None], k * k, 0))
def paglia(rr, N, tinte, lung=(.8, 2.0), grosso=(.010, .022), alto=(.03, .14), r0=3.4, storto=.30, onda=.03): # fili in tondo: paglia, fibre, erba
    L = []
    for i in range(int(N * (.55 if PROVA else 1))): r = r0 * math.sqrt(rr.uniform(.02, 1)); w = rr.random() * math.tau; n = 9; l = rr.uniform(*lung); t = np.linspace(-.5, .5, n); b = rr.normal(0, storto); a = w + t * l / max(r, .6); R_ = np.maximum(.02, r + b * t * l + onda * np.sin(t * 9 + i)); L.append((np.stack([R_ * np.cos(a), letto(R_) + rr.uniform(*alto) + onda * np.sin(t * 7 + i), R_ * np.sin(a)], 1), rr.uniform(*grosso), al(esa(rr.choice(tinte))) * rr.uniform(.85, 1.1)))
    V, F, C = fili(L); return maglia('paglia', V, F, liscia('paglia'), C)
# ================= IL NIDO VERO: rametti, erbe e strisce di foglia intrecciati, con i loro colori =================
# La parete e' la fotografia di centinaia di fili stesi uno sull'altro (un quarto di giro, che poi si ripete); sull'orlo e sui fianchi ci sono fili veri che sporgono.
PARETE = np.array([(2.62, .00), (3.06, .30), (3.40, .82), (3.57, 1.40), (3.58, 1.92), (3.46, 2.36), (3.28, 2.53)]); QUARTO = math.tau * 3.5 / 4; ALTA = 2.86
def fuso_(t): return np.interp(t, (0, .12, .85, 1), (.72, 1, .86, .30))
def filari(P, r, piatto, C, lati=6, giro=None, pari=False): # n fili insieme: P (n, k, 3), r il raggio, piatto da 0 (tondo) a 1 (striscia), C il colore; torna punti, facce, colori, UV (metri lungo il filo, giro)
    n, k = P.shape[:2]; T = vN(np.gradient(P, axis=1)); A = vN(np.cross(T, (0.02, 1, .01))); B = np.cross(T, A); a = np.linspace(0, math.tau, lati + 1); R = np.asarray(r)[:, None] * (np.ones(k) if pari else fuso_(np.linspace(0, 1, k)))[None]; piatto = np.broadcast_to(np.asarray(piatto, float), (n,)); s = R * (1 - .88 * piatto[:, None])
    if giro is not None: c_, s_ = np.cos(giro)[:, None, None], np.sin(giro)[:, None, None]; A, B = A * c_ + B * s_, B * c_ - A * s_
    V = P[:, :, None] + (s[..., None, None] * A[:, :, None]) * np.cos(a)[None, None, :, None] + (R[..., None, None] * B[:, :, None]) * np.sin(a)[None, None, :, None]; m = lati + 1; q = (np.arange(n)[:, None, None] * k * m + np.arange(k - 1)[None, :, None] * m + np.arange(lati)[None, None]).ravel(); F = np.stack([q, q + 1, q + m + 1, q + m], 1); l = np.concatenate([np.zeros((n, 1)), np.linalg.norm(np.diff(P, axis=1), axis=2).cumsum(1)], 1); U = np.stack([np.broadcast_to(l[..., None], (n, k, m)) + (np.arange(n) * 1.37)[:, None, None], np.broadcast_to(a / math.tau, (n, k, m)) * (np.asarray(r) * 6)[:, None, None]], -1); C = np.asarray(C); C = np.broadcast_to(C[:, None, None] if C.ndim == 2 else C[:, :, None], (n, k, m, 3)); return V.reshape(-1, 3), F, C.reshape(-1, 3), U.reshape(-1, 2)
def fibrosa(nome, lungo=5., largo=90., forza=.55, ril=.004): # il materiale dei fili: venature per il lungo
    m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; N, K = t.nodes, t.links; b = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = .85; b.inputs['Specular IOR Level'].default_value = .08; a = N.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; u = N.new('ShaderNodeUVMap'); u.uv_map = 'U'; mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (lungo, largo, 1); K.new(u.outputs[0], mp.inputs[0]); z = N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = 1; z.inputs['Detail'].default_value = 5; K.new(mp.outputs[0], z.inputs['Vector']); r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .28; r.inputs['From Max'].default_value = .72; r.inputs['To Min'].default_value = 1 - forza; r.inputs['To Max'].default_value = 1 + forza * .45; K.new(z.outputs[0], r.inputs['Value']); w = N.new('ShaderNodeVectorMath'); w.operation = 'SCALE'; K.new(a.outputs['Color'], w.inputs[0]); K.new(r.outputs[0], w.inputs['Scale']); K.new(w.outputs[0], b.inputs['Base Color']); g = N.new('ShaderNodeBump'); g.inputs['Distance'].default_value = ril; K.new(z.outputs[0], g.inputs['Height']); K.new(g.outputs[0], b.inputs['Normal']); return m
def muro(ricetta, fondo_='#33271b', polvere=None, seme=4, altro=None): # ricetta: file di fili, dal fondo verso chi guarda; polvere = (colore, fino a che altezza); altro(sc, rr): cose da posare sopra prima della fotografia
    sc = pulito(.62); rr = np.random.default_rng(seme); Lx = QUARTO; w = 1024 if PROVA else 2048; h = round(w * ALTA / Lx); su = bpy.data.objects.new('su', bpy.data.lights.new('su', 'SUN')); su.data.energy = 1.5; su.data.angle = 1.1; su.rotation_euler = (math.radians(38), 0, math.radians(-14)); sc.collection.objects.link(su); maglia('dietro', [(-1, -1, -.07), (Lx + 1, -1, -.07), (Lx + 1, ALTA + 1, -.07), (-1, ALTA + 1, -.07)], [(0, 1, 2, 3)], liscia('dietro'), np.repeat(al(esa(fondo_))[None], 4, 0))
    for j, q in enumerate(ricetta):
        n = int(q['n'] * (.6 if PROVA else 1)); k = q.get('punti', 13); t = np.linspace(-.5, .5, k)[None]; l = rr.uniform(*q['lung'], n)[:, None]; cx, cy = rr.uniform(0, Lx, n)[:, None], rr.uniform(-.05, ALTA + .05, n)[:, None]; pe = np.radians(rr.normal(0, q.get('pend', 14), n) + q.get('due', 0) * rr.choice((-1, 1), n))[:, None]; f1, f2, f3 = rr.uniform(0, 6.28, (3, n, 1)); on = q.get('onda', .03) * rr.uniform(.3, 1.4, (n, 1)); x = cx + np.cos(pe) * t * l; y = cy + np.sin(pe) * t * l + on * np.sin(t * l * 2.6 + f1) - rr.uniform(-.02, .05, (n, 1)) * (t * l) ** 2; z0, z1 = q['alto']; z = rr.uniform(z0, z1, (n, 1)) + q.get('trama', .022) * np.sin(t * l * rr.uniform(4, 9, (n, 1)) + f2); P = np.stack([x, y, z], -1); r = rr.uniform(*q['grosso'], n); C = np.array([al(esa(c)) for c in q['tinte']])[rr.integers(0, len(q['tinte']), n)] * rr.normal(1, .10, (n, 1)); C = C[:, None] * (1 + .16 * np.sin(t * l * 3.1 + f3))[..., None]
        if polvere: c, a_ = polvere; m = .75 * np.clip(1 - y / a_, 0, 1) ** 1.3; C = C * (1 - m[..., None]) + al(esa(c)) * m[..., None]
        s_, d_ = x.min(1) < .1, x.max(1) > Lx - .1; P = np.concatenate([P, P[s_] + (Lx, 0, 0), P[d_] - (Lx, 0, 0)]); r, C = np.concatenate([r, r[s_], r[d_]]), np.concatenate([C, C[s_], C[d_]]); V, F, C, U = filari(P, r, q.get('piatto', 0), np.clip(C, 0, 1), q.get('lati', 6 if q['grosso'][1] > .012 else 4), pari=q.get('pari', False)); # pari: grosso uguale da un capo all'altro
        maglia(f'fila{j}', V, F, fibrosa(f'fila{j}', *q.get('vena', (5., 90., .55, .003))), C, U)
    altro and altro(sc, rr); o, m = (Lx / 2, ALTA / 2, 8), (Lx / 2, ALTA / 2, 0); a = scatta(sc, w, h, o, m, Lx, max(20, CAMP * 2), 'muro_c.png'); zb = max(q['alto'][1] for q in ricetta) + .10
    def alta(t, e): g, s, r = t.nodes.new('ShaderNodeNewGeometry'), t.nodes.new('ShaderNodeSeparateXYZ'), t.nodes.new('ShaderNodeMapRange'); t.links.new(g.outputs['Position'], s.inputs[0]); r.inputs['From Min'].default_value = .07; r.inputs['From Max'].default_value = -zb; t.links.new(s.outputs['Y'], r.inputs['Value']); t.links.new(r.outputs[0], e.inputs['Color'])
    bpy.context.view_layer.material_override = emette('alta', alta); b = scatta(sc, w, h, o, m, Lx, 12, 'muro_h.png', True); c = np.clip(a[..., :3], 0, 1); b = b[..., 0]; b = .5 * b + .125 * sum(np.roll(b, d, x) for d in (-1, 1) for x in (0, 1)); mate('muro', (c, b), (Lx, ALTA), ril=.8 * (zb + .07), grana=(1, 0, 0), macchie=(1.1, .05)); dice('muro', round(time.time() - t0), 's', c.mean((0, 1)).round(2)); return c, b
def giraY(g, dy=0., pende=(0., 0.)): a = math.radians(g); R = np.eye(4); R[0, 0] = R[2, 2] = math.cos(a); R[0, 2] = math.sin(a); R[2, 0] = -math.sin(a); I = np.eye(4); I[1, 0], I[1, 2], I[1, 3] = pende[0], pende[1], dy; return I @ R
raggio = lambda y: np.interp(y, PARETE[:, 1], PARETE[:, 0])
def parete(N, dens=1., onda=.022, m=(0., .8, 0.)): # un quarto davanti, cotto con le ombre di cio' che ci sta appeso, e tre copie
    L = curva(np.c_[PARETE, 0 * PARETE[:, 0]], 11)[:, :2]; f = lambda g, t: 1 + onda * (np.sin(np.radians(g * 4 + 30)) + .6 * np.sin(np.radians(g * 8 + 70) + 3 * t)) * math.sin(math.pi * min(1, .15 + t)); P = tondo(L, 18, f, -45, 45); v = np.concatenate([[0], np.linalg.norm(np.diff(L, axis=0), axis=1).cumsum()]); v = v / v[-1] * ALTA
    with N.gruppo('muro'): N.pezza(P, 'muro', dens, da=(0, 1.2, 0), UM=np.stack(np.meshgrid(np.linspace(0, QUARTO, 19), v), -1), m=m)
    N.copia('muro', *[giraY(g) for g in (90, 180, 270)])
def fili_veri(N, rr, n, specie, r=(3.36, 3.64), y=(2.28, 2.60), lung=(1.0, 2.8), punta=.20, gruppo='orlo', copie=((92, .01), (184, -.015), (271, .015)), dens=.8, pend=.05, m=(0, .9, 0)): # specie = [(materiale, tinte, (raggio da, a), piatto, peso)]; punta: di quanto sporgono le estremita'
    p = np.array([q[4] for q in specie], float); p /= p.sum()
    with N.gruppo(gruppo) if gruppo else N:
        for i in range(n):
            q_, ti, gr, pi, _ = specie[rr.choice(len(specie), p=p)]; l = rr.uniform(*lung); k = max(5, int(3.2 * l + 2.5)); t = np.linspace(-.5, .5, k); g0 = rr.uniform(-45, 45); y0 = rr.uniform(*y); R0_ = rr.uniform(*r); e = np.clip((np.abs(t) - .30) / .20, 0, 1) ** 1.5 * np.where(t > 0, rr.uniform(.2, 1.3), rr.uniform(.0, .8)); g = g0 + np.degrees(t * l / R0_); f1, f2 = rr.uniform(0, 6.28, 2); yy = y0 + rr.normal(0, pend) * t * l * 2 + .03 * np.sin(t * l * 3 + f1) + e * punta * rr.uniform(-.25, .9); rr_ = R0_ + .035 * np.sin(t * l * 4 + f2) + e * punta * rr.uniform(.1, 1.); P = np.stack([qui(a, b, c) for a, b, c in zip(g, rr_, yy)]); gg = rr.uniform(*gr); c = al(esa(rr.choice(ti))) * rr.uniform(.86, 1.12); N.pezza(tubo(P, gg * fuso_(np.linspace(0, 1, k)), 4, giro=rr.uniform(-.4, .4), schiaccia=(1 - .82 * pi, 1.)), q_, dens, tinta=c, m=m, cu=True)
    if gruppo: N.copia(gruppo, *[giraY(a + rr.uniform(-6, 6), d, rr.normal(0, .006, 2)) for a, d in copie])
def vena(w=96, h=512, seme=41, forza=.32): rr = np.random.default_rng(seme); f = rumore(rr, w, h, 26, 5); g = rumore(rr, w, h, 60, 40); z = np.clip(.5 + .5 * f + .15 * g, 0, 1); return np.clip(np.repeat((1 - forza + forza * 1.25 * z)[..., None], 3, 2) * np.array([1.0, .985, .955]), 0, 1), z # le venature di una foglia secca, da colorare
def scorza(w=96, h=512, seme=43): rr = np.random.default_rng(seme); f = rumore(rr, w, h, 5, 40); g = rumore(rr, w, h, 18, 14); n = sm(.45, .75, rumore(rr, w, h, 7, 60)); z = np.clip(.5 + .35 * f + .3 * g, 0, 1); c = (.72 + .36 * z)[..., None] * np.array([1.0, .97, .93]); return np.clip(c * (1 - .28 * n)[..., None], 0, 1), np.clip(z + .3 * n, 0, 1) # la scorza di un rametto, da colorare
def rametti_(): mate('vena', vena(), (.30, 1.3), ril=.008, grana=(12, .06, .0)); mate('scorza', scorza(), (.24, .9), ril=.010, grana=(16, .08, .0))
