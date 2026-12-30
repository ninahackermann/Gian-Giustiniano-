# Bakes a room of the villa: python cuoci.py <room> [prova] [viste] [soloviste]. The room is a function of stanze_*.py that returns a Stanza.
# Two maps of light are made with Cycles: the warm one (candles, lamps, fire: colours) and the cold one (moon and lightning: grey, the game gives it its colour and its flashes).
# Big surfaces get their light in a picture, small things in their vertices. Out: game/modelli/villa_<room>.bin, game/foto/villa_<room>_l.webp, _m.webp, _r.webp (what shines sees)
import bpy, numpy as np, sys, json, os, math, struct, time, subprocess, importlib, rectpack, cv2
from kit import *
TMP = os.environ.get('VILLA_TMP', '/tmp/villa'); os.makedirs(TMP, exist_ok=True); FOTO, MOD = RADICE + '/game/foto/villa_', RADICE + '/game/modelli/villa_'; t0 = time.time(); dico = lambda *a: print(f'[{time.time() - t0:.0f}s]', *a, flush=True)
nome = sys.argv[1]; PROVA = 'prova' in sys.argv; SOLO = 'soloviste' in sys.argv; import stanze; R = getattr(stanze, nome)(); B2 = lambda v: np.stack([v[:, 0], -v[:, 2], v[:, 1]], 1)
# ---- which side of every surface is seen from the road: rays from the driver's eyes. What is seen only from behind is turned round, what is seen from both sides gets a back of its own; what is never seen is counted
def orienta(R):
    from mathutils.bvhtree import BVHTree
    chi, V, F, di, o = [], [], [], [], 0 # owners: every single patch, and every patch of the repeated things (all its copies together)
    def metti(p, v, k):
        nonlocal o
        f = p.f; f = f if f.shape[1] == 3 else np.concatenate([f[:, [0, 1, 2]], f[:, [0, 2, 3]]]); V.append(v); F.append(f + o); o += len(v)
    camp = [] # (owner, centre, normal)
    def prove(p, v, k, n):
        f = p.f; i = np.unique(np.linspace(0, len(f) - 1, min(n, len(f))).astype(int)); q = v[f[i]]; c = q.mean(1); m = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]) + (np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 0]) if q.shape[1] == 4 else 0); camp.extend((k, a, b) for a, b in zip(c, m) if np.dot(b, b) > 1e-12)
    for p in R.pezzi: metti(p, p.v, 0); chi.append(p); prove(p, p.v, len(chi) - 1, 10)
    for b, Ms in R.rip.values():
        for p in b:
            chi.append(p); k = len(chi) - 1; pochi = set(np.unique(np.linspace(0, len(Ms) - 1, min(16, len(Ms))).astype(int)))
            for j, M in enumerate(Ms):
                v = p.v @ M[:3, :3].T + M[:3, 3]; metti(p, v, k)
                if j in pochi: prove(p, v, k, 4)
    A = BVHTree.FromPolygons(np.concatenate(V).tolist(), np.concatenate(F).tolist(), all_triangles=True); E, D = [], []
    for i in range(len(R.sonde)):
        s = R.sa + i * R.sp; h = via(s)[3]
        for u in (-6, 0, 6): E.append(su(s, u, 3.4)); D.append((math.sin(h), 0, math.cos(h)))
    for e, d in getattr(R, 'occhi', []): E.append(e); D.append(np.array(d, float) / np.linalg.norm(d))
    E, D = np.array(E, float), np.array(D, float); su_, giu_, tiri = np.zeros(len(chi)), np.zeros(len(chi)), np.zeros(len(chi))
    for k, c, n in camp:
        w = c - E; d = np.linalg.norm(w, axis=1); ok = np.where((np.einsum('ij,ij->i', w, D) > .25 * d) & (d < 300) & (d > .5))[0]
        if not len(ok): continue
        ok = ok[np.argsort(d[ok])]; ok = np.concatenate([ok[:4], ok[4:][np.unique(np.linspace(0, len(ok) - 5, 10).astype(int))]]) if len(ok) > 14 else ok; tiri[k] += len(ok)
        for j in ok:
            h = A.ray_cast(E[j].tolist(), (w[j] / d[j]).tolist(), float(d[j]) + 1)
            if h[0] is None or h[3] > d[j] - max(.12, .004 * d[j]): (su_ if np.dot(n, w[j]) < 0 else giu_)[k] += 1
    gi, do, mai, tm = 0, 0, 0, 0
    for k, p in enumerate(chi):
        a, b = su_[k], giu_[k]; p.visto = a + b
        if b > a: p.f = p.f[:, ::-1]; gi += 1 # the light of a sheet is the light of the side that is seen most (the game draws both sides)
        elif b >= 2 and b >= .1 * (a + b): do += 1
        if a + b == 0 and tiri[k] > 8: mai += 1; tm += len(p.f) * (p.f.shape[1] - 2)
    dico('verso delle superfici: girate', gi, 'doppie', do, 'mai viste', mai, 'con', tm, 'triangoli, raggi', int(tiri.sum()))
if 'testa' not in sys.argv: orienta(R)
# ---- normals, light sheet
def normali(p):
    v, f = p.v, p.f; q = np.unique(np.round(v, 4), axis=0, return_inverse=True)[1].ravel(); a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; n = np.cross(b - a, c - a); 
    if f.shape[1] == 4: n = n + np.cross(c - a, v[f[:, 3]] - a)
    m = np.zeros((q.max() + 1, 3)); [np.add.at(m, q[f[:, k]], n) for k in range(f.shape[1])]; m = m[q]; l = np.linalg.norm(m, axis=1); m[l < 1e-9] = (0, 1, 0); return m / np.maximum(l, 1e-9)[:, None]
# soup of triangles that share vertices inside a patch; patches of vertex light are cut finer, so that the light can change along them
def fitto(p, passo):
    if p.f.shape[1] != 4: return p
    v = p.v; f = p.f; a = max(np.linalg.norm(v[f[:, 1]] - v[f[:, 0]], axis=1).max(), np.linalg.norm(v[f[:, 2]] - v[f[:, 3]], axis=1).max()); b = max(np.linalg.norm(v[f[:, 3]] - v[f[:, 0]], axis=1).max(), np.linalg.norm(v[f[:, 2]] - v[f[:, 1]], axis=1).max()); nu, nv = max(1, math.ceil(a / passo)), max(1, math.ceil(b / passo))
    if nu * nv == 1: return p
    i, j = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1)); i, j = i.ravel(), j.ravel(); w = np.stack([(1 - i) * (1 - j), i * (1 - j), i * j, (1 - i) * j], 1); g = griglia(nu, nv); m = len(i); mi = lambda A: np.einsum('kq,fqc->fkc', w, A[f]).reshape(-1, A.shape[1])
    q = Patch(mi(v), (g[None] + (np.arange(len(f)) * m)[:, None, None]).reshape(-1, 4), mi(p.uv), p.mat, mi(p.c), mi(p.lu)); q.luce = p.luce; q.nodo = p.nodo; return q
def dividi(p, m=130.0): # long pieces are cut, so that each finds its place on the sheet
    e = p.lu.max(0) - p.lu.min(0)
    if e.max() <= m or p.f.shape[1] != 4: return [p]
    p = fitto(p, m); ce = p.lu[p.f].mean(1) - p.lu.min(0); e = p.lu.max(0) - p.lu.min(0); n = np.maximum(1, np.ceil(e / m)); k = np.minimum(np.floor(ce / np.maximum(e, 1e-9) * n), n - 1).astype(int); o = []
    for q in np.unique(k, axis=0): f = p.f[(k == q).all(1)]; i, j = np.unique(f, return_inverse=True); x = Patch(p.v[i], j.reshape(f.shape), p.uv[i], p.mat, p.c[i], p.lu[i]); x.luce = p.luce; x.nodo = p.nodo; o.append(x)
    return o
PASSO = 9.0; RIP = {}
for k, (b, Ms) in R.rip.items():
    b = [fitto(p, PASSO) if not isinstance(p.luce, tuple) else p for p in b]
    for p in b: p.luce = p.luce if isinstance(p.luce, tuple) else 'v'
    RIP[k] = (b, Ms, [[p.copia(M) for p in b] for M in Ms])
PZ = [p if p.luce is None or isinstance(p.luce, (int, float)) else fitto(p, PASSO) if p.luce == 'v' else p for p in R.pezzi]
PZ = [q for p in PZ for q in (dividi(p) if p.luce is None or isinstance(p.luce, (int, float)) else [p])]; LM = [p for p in PZ if p.luce is None or isinstance(p.luce, (int, float))]; COP = [p for _, _, c in RIP.values() for L in c for p in L]; VE = [p for p in PZ + COP if p.luce == 'v']; EM = [p for p in PZ + COP if isinstance(p.luce, tuple)]
if 'testa' in sys.argv:
    b = open(MOD + nome + '.bin', 'rb').read(); n = struct.unpack('<I', b[:4])[0]; h = json.loads(b[4:4 + n]); h.update(sa=getattr(R, 'sa', 0), sp=getattr(R, 'sp', 12), fuochi=[[round(float(x), 2) for x in p.v.mean(0)] for p in EM if len(p.luce) > 3 and p.luce[3] == 'fiamma'], dati=getattr(R, 'dati', None), k=R.k); h.pop('dove', 0); q = json.dumps(h, separators=(',', ':')).encode(); q += b' ' * (-len(q) % 4); open(MOD + nome + '.bin', 'wb').write(struct.pack('<I', len(q)) + q + b[4 + n:]); dico('testa', len(q)); sys.exit()
lato = R.lato // (2 if PROVA else 1); BORDO = 1 if PROVA else 2
def impacchetta(d):
    pk = rectpack.newPacker(rotation=True, sort_algo=rectpack.SORT_LSIDE, pack_algo=rectpack.MaxRectsBssf if len(LM) < 900 else rectpack.SkylineBlWm); S_ = []
    for i, p in enumerate(LM):
        k = d * (p.luce or 1); mn, mx_ = p.lu.min(0), p.lu.max(0); w, h = (max(1, int(math.ceil((mx_[q] - mn[q]) * k))) + 2 * BORDO for q in (0, 1)); S_.append((mn, k, w, h)); pk.add_rect(w, h, i)
    if any(max(q[2], q[3]) > lato for q in S_): return None
    pk.add_bin(lato, lato); pk.pack(); r = pk.rect_list(); return (r, S_) if len(r) == len(LM) else None
d = R.d / (2 if PROVA else 1); r = impacchetta(d)
if not r:
    while not r:
        d *= .94; r = impacchetta(d)
        if d < .01: sys.exit(f'{nome}: {len(LM)} surfaces do not fit in a sheet of {lato}')
else:
    while True:
        q = impacchetta(d * 1.06) if not PROVA and d < 14 else None
        if not q: break
        r = q; d *= 1.06
for _, x, y, w, h, i in r[0]:
    p = LM[i]; mn, k, w0, h0 = r[1][i]; q = (p.lu - mn); e = np.maximum(p.lu.max(0) - mn, 1e-6); a = BORDO + .5 + q[:, 0] / e[0] * (w0 - 2 * BORDO - 1); b = BORDO + .5 + q[:, 1] / e[1] * (h0 - 2 * BORDO - 1); p.n = np.stack([(x + (a if (w, h) == (w0, h0) else b)) / lato, (y + (b if (w, h) == (w0, h0) else a)) / lato], 1)
nt = sum(len(p.f) * (p.f.shape[1] - 2) for p in PZ + COP); dico(nome, 'superfici', len(LM), 'con luce nei punti', len(VE), 'accese', len(EM), 'triangoli', nt, 'densita', round(d, 2), 'foglio', lato)
# ---- the scene
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.max_bounces = 5; cy.diffuse_bounces = 4; cy.glossy_bounces = 1; cy.transmission_bounces = 2; cy.use_adaptive_sampling = False; cy.sample_clamp_indirect = 12; cy.blur_glossy = 1; cy.caustics_reflective = cy.caustics_refractive = False; sc.view_settings.view_transform = 'Standard'
sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True; BG = sc.world.node_tree.nodes['Background']; BG.inputs[0].default_value = (0, 0, 0, 1)
MT = {}
def materia(m, img=None, foglio=''):
    k = m + foglio
    if k in MT: return MT[k]
    M = bpy.data.materials.new(k); M.use_nodes = True; nt_ = M.node_tree; nt_.nodes.clear(); N, L = nt_.nodes.new, nt_.links.new; o = N('ShaderNodeOutputMaterial'); b = N('ShaderNodeBsdfDiffuse'); a = N('ShaderNodeAttribute'); a.attribute_name = 'tinta'; f = RADICE + f'/game/foto/villa_{ALTRE.get(m, m)}.webp'
    if MAT.get(m, (None,))[0] and os.path.exists(f):
        t = N('ShaderNodeTexImage'); t.image = bpy.data.images.load(f, check_existing=True); u = N('ShaderNodeUVMap'); u.uv_map = 'uv0'; L(u.outputs[0], t.inputs[0]); x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; sp = N('ShaderNodeSeparateColor') if m == 'tappeto_b' else None; co = N('ShaderNodeCombineColor') if sp else None; [L(*q) for q in ((t.outputs[0], sp.inputs[0]), (sp.outputs[2], co.inputs[0]), (sp.outputs[1], co.inputs[1]), (sp.outputs[0], co.inputs[2]))] if sp else None; L((co or t).outputs[0], x.inputs[6]); L(a.outputs[0], x.inputs[7]); L(x.outputs[2], b.inputs[0])
    else: L(a.outputs[0], b.inputs[0])
    if 'dorso' in sys.argv: ge = N('ShaderNodeNewGeometry'); mi = N('ShaderNodeMixShader'); em = N('ShaderNodeEmission'); em.inputs[0].default_value = (1, 0, .8, 1); L(ge.outputs['Backfacing'], mi.inputs[0]); L(b.outputs[0], mi.inputs[1]); L(em.outputs[0], mi.inputs[2]); L(mi.outputs[0], o.inputs[0])
    else: L(b.outputs[0], o.inputs[0])
    if foglio == 'lm': q = N('ShaderNodeTexImage'); q.image = img; u = N('ShaderNodeUVMap'); u.uv_map = 'uv1'; L(u.outputs[0], q.inputs[0]); q.name = 'cottura'; nt_.nodes.active = q; q.select = True
    MT[k] = M; return M
def oggetto(n, L, foglio='', img=None):
    if not L: return None
    V, F, U0, U1, C, NN, MI, ms = [], [], [], [], [], [], [], []; o = 0
    for p in L:
        nn = normali(p); V.append(p.v); NN.append(nn); C.append(p.c); ti = MAT[p.mat][0]; U0.append(p.uv / np.array(ti if ti else (1, 1))); U1.append(p.n if p.n is not None else np.zeros((len(p.v), 2))); f = p.f if p.f.shape[1] == 3 else np.concatenate([p.f[:, [0, 1, 2]], p.f[:, [0, 2, 3]]]); F.append(f + o); o += len(p.v)
        if p.mat not in ms: ms.append(p.mat)
        MI += [ms.index(p.mat)] * len(f)
    V, F, U0, U1, C, NN = map(np.concatenate, (V, F, U0, U1, C, NN)); me = bpy.data.meshes.new(n); me.from_pydata(B2(V).tolist(), [], F.tolist()); 
    for m in ms: me.materials.append(materia(m, img, foglio))
    me.polygons.foreach_set('material_index', MI); me.polygons.foreach_set('use_smooth', [True] * len(F)); li = F.ravel()
    for k, u in (('uv0', U0), ('uv1', U1)): l = me.uv_layers.new(name=k); l.data.foreach_set('uv', u[li].astype(np.float32).ravel())
    a = me.color_attributes.new('tinta', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([C, np.ones((len(C), 1))], 1).astype(np.float32).ravel()); me.normals_split_custom_set_from_vertices(B2(NN).tolist()); me.update(); ob = bpy.data.objects.new(n, me); sc.collection.objects.link(ob); return ob
img = bpy.data.images.new('luce', lato, lato, float_buffer=True, alpha=False); img.colorspace_settings.name = 'Non-Color'
mo = [p for p in LM if p.nodo is None]; olm = oggetto('grandi', LM, 'lm', img); pv = [p for p in VE if p.mat != 'vetro']; ove = oggetto('piccole', pv); ovt = oggetto('vetri', [p for p in VE if p.mat == 'vetro'])
if ovt: ovt.visible_shadow = ovt.visible_diffuse = False
# the light along the road: tiny crosses of six faces, 1.6 m above it
SO = [q for q in R.sonde]; AX = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1.0]]); so = []
for P_ in SO:
    for a in AX: b = np.cross(a, (0.3, .5, .8)); b /= np.linalg.norm(b); c = np.cross(a, b); e = .02; q = np.asarray(P_, float) + a * .03; so.append(Patch([q + b * e, q + c * e, q - b * e - c * e], [[0, 1, 2]] if np.dot(np.cross(c - b, -2 * b - c), a) > 0 else [[0, 2, 1]], np.zeros((3, 2)), 'opaco', (1, 1, 1), np.zeros((3, 2))))
oso = oggetto('sonde', so)
if oso: oso.visible_shadow = oso.visible_diffuse = oso.visible_camera = False
if EM: # what shines is seen, but gives no light of its own: the lamps do that
    V = []; F = []; C = []; o = 0; g_ = []
    for p in EM: V.append(p.v); F += [tuple(int(k) + o for k in f) for f in p.f]; C.append(np.broadcast_to(np.array(p.luce[1]), (len(p.v), 3))); g_ += [p.luce[2]] * len(p.f); o += len(p.v)
    me = bpy.data.meshes.new('accese'); me.from_pydata(B2(np.concatenate(V)).tolist(), [], F); a = me.color_attributes.new('tinta', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([np.concatenate(C), np.ones((o, 1))], 1).astype(np.float32).ravel()); ACC = {}
    for g in 'wm': m = bpy.data.materials.new('acc' + g); m.use_nodes = True; n = m.node_tree; n.nodes.clear(); e = n.nodes.new('ShaderNodeEmission'); q = n.nodes.new('ShaderNodeAttribute'); q.attribute_name = 'tinta'; z = n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(q.outputs[0], e.inputs[0]); n.links.new(e.outputs[0], z.inputs[0]); me.materials.append(m); ACC[g] = e
    me.polygons.foreach_set('material_index', ['wm'.index(g) for g in g_]); oac = bpy.data.objects.new('accese', me); sc.collection.objects.link(oac); oac.visible_diffuse = oac.visible_shadow = oac.visible_glossy = False
from mathutils import Vector
LU = []
for l in R.luci:
    p = l['pos']; t = l['tipo']; D = bpy.data.lights.new('l', {'punto': 'POINT', 'area': 'AREA', 'sole': 'SUN', 'faro': 'SPOT'}[t]); D.color = l['col']; D.energy = l['W'] * (R.forza if l['g'] != 'm' else 1); ob = bpy.data.objects.new('l', D); sc.collection.objects.link(ob); ob.location = B2(p[None])[0]
    if t == 'area': D.shape = 'RECTANGLE'; D.size, D.size_y = l['w'], l['h']
    elif t == 'sole': D.angle = l['r']
    else: D.shadow_soft_size = l['r']
    if t == 'faro': D.spot_size = l['spot']; D.spot_blend = .6
    if l['dir'] is not None: ob.rotation_mode = 'QUATERNION'; ob.rotation_quaternion = Vector(B2(np.asarray(l['dir'], float)[None])[0]).to_track_quat('-Z', 'Y')
    ob.visible_camera = False; LU.append((ob, l['g']))
def accendi(g):
    for ob, q in LU: ob.hide_render = g != 'tutto' and q != g
    BG.inputs[0].default_value = (*(R.ambiente if g != 'w' else (0, 0, 0)), 1)
    if EM: ACC['w'].inputs[1].default_value = float(g != 'm'); ACC['m'].inputs[1].default_value = float(g != 'w')
def pulisci(a, *q): np.save(TMP + '/p.npy', a.astype(np.float32)); subprocess.run([sys.executable, QUI + '/pulisci.py', TMP + '/p.npy', *q], check=True); return np.load(TMP + '/p.npy')
def scatta(w, h, n): sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, 100; cy.samples = n; sc.render.image_settings.file_format = 'OPEN_EXR'; sc.render.filepath = TMP + '/r.exr'; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(TMP + '/r.exr'); a = np.empty(w * h * im.channels, np.float32); im.pixels.foreach_get(a); a = a.reshape(h, w, im.channels)[::-1, :, :3].copy(); bpy.data.images.remove(im); return a
cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_end = 3000; cam.data.clip_start = .05
tono = lambda x: np.clip((x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14), 0, 1); s8 = lambda x: (np.where(x <= .0031308, x * 12.92, 1.055 * np.maximum(x, 1e-9) ** (1 / 2.4) - .055) * 255 + .5).astype(np.uint8)
def guarda(da, a, fov): cam.location = B2(np.asarray(da, float)[None])[0]; cam.rotation_mode = 'QUATERNION'; cam.rotation_quaternion = Vector(B2((np.asarray(a, float) - np.asarray(da, float))[None])[0]).to_track_quat('-Z', 'Y'); cam.data.type = 'PERSP'; cam.data.sensor_fit = 'VERTICAL'; cam.data.angle = math.radians(fov)
if 'viste' in sys.argv or SOLO: # how the driver will see it: (metre, light) or (from, to, light)
    F = []; W_, H_ = (300, 560)
    for v in R.viste:
        if len(v) == 2: s, g = v; guarda(su(s - 7.4, 0, 3.6), su(s + 12, 0, 1.6), 62)
        else: guarda(v[0], v[1], 62); g = v[2]
        accendi(g); L_ = pulisci(scatta(W_, H_, 40)); F.append(s8(tono(L_ * 2.0 * R.k * (L_.max(2, keepdims=True) + 1e-4) ** -.26))) # with the eye of the game (villa_casa.js, occhio)
    from PIL import Image; o = Image.new('RGB', (W_ * len(F), H_)); [o.paste(Image.fromarray(f), (i * W_, 0)) for i, f in enumerate(F)]; o.save(os.environ.get('VISTE', TMP + '/viste.png')); dico('viste')
if SOLO: sys.exit()
def scegli(ob): bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True); bpy.context.view_layer.objects.active = ob
def cuoci_foglio(n):
    if not olm: return np.zeros((lato, lato, 3), np.float32)
    scegli(olm); cy.samples = n; bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, margin=0, use_clear=True, target='IMAGE_TEXTURES', uv_layer='uv1'); a = np.empty(lato * lato * 4, np.float32); img.pixels.foreach_get(a); return a.reshape(lato, lato, 4)[:, :, :3].copy()
def cuoci_punti(ob, n):
    if not ob: return np.zeros((0, 3), np.float32)
    me = ob.data; k = me.color_attributes.get('luce') or me.color_attributes.new('luce', 'FLOAT_COLOR', 'POINT'); me.color_attributes.active_color = me.color_attributes['luce']; scegli(ob); cy.samples = n; bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, use_clear=True, target='VERTEX_COLORS'); a = np.empty(len(me.vertices) * 4, np.float32); me.color_attributes['luce'].data.foreach_get('color', a); return a.reshape(-1, 4)[:, :3].copy()
# where the sheet is covered (for the edges)
cop = np.zeros((lato, lato), np.uint8)
for p in LM:
    q = p.n * lato - .5; a, b = np.floor(q.min(0) + 1e-4).astype(int), np.ceil(q.max(0) - 1e-4).astype(int); cop[max(0, a[1]):b[1] + 1, max(0, a[0]):b[0] + 1] = 1
def riempi(a, m, giri): # spreads the colours into the gaps between the pieces
    a, m = a.copy(), m.astype(np.float32); K = np.ones((3, 3), np.float32)
    for _ in range(giri): s, n = cv2.filter2D(a * m[..., None], -1, K, borderType=cv2.BORDER_REPLICATE), cv2.filter2D(m, -1, K, borderType=cv2.BORDER_REPLICATE); v = (m < .5) & (n > 0); a[v] = s[v] / n[v][:, None]; m[v] = 1
    return a
RIUSA = 'riusa' in sys.argv; FATTO = TMP + '/es_' + nome + '.npz'; ES = {}; nf, nv = (24, 64) if PROVA else (int(os.environ.get('CAMP', 128)), int(os.environ.get('PUNTI', 160))); vuoti = None
def area(p): f = p.f; q = lambda i, j, k: np.linalg.norm(np.cross(p.v[f[:, j]] - p.v[f[:, i]], p.v[f[:, k]] - p.v[f[:, i]]), axis=1).sum() / 2; return q(0, 1, 2) + (q(0, 2, 3) if f.shape[1] == 4 else 0)
def liscia(L, a): # the light of the points, a little smoother among neighbours of the same piece that look the same way: fewer rays are enough
    if not L or not len(a): return a
    from scipy.spatial import cKDTree
    v = np.concatenate([p.v for p in L]); nn = np.concatenate([normali(p) for p in L]); q = np.concatenate([np.full(len(p.v), i) for i, p in enumerate(L)]); r_ = np.concatenate([np.full(len(p.v), max(.25, 1.7 * np.sqrt(max(1e-6, area(p)) / max(1, len(p.v))))) for p in L]); X = np.concatenate([v / r_[:, None], nn * 2.2, q[:, None] * 50.0], 1)
    d, k = cKDTree(X).query(X, k=min(10, len(X)), workers=-1); w = np.exp(-d ** 2 * 1.1); w /= w.sum(1, keepdims=True); b = a.astype(np.float64)
    for _ in range(2): b = (b[k] * w[..., None]).sum(1)
    return b.astype(np.float32)
if RIUSA: z_ = np.load(FATTO); ES = {g: tuple(z_[g + str(i)].astype(np.float32) for i in range(4)) for g in 'wm'}; assert len(ES['w'][1]) == sum(len(p.v) for p in pv) and len(ES['w'][0]) == lato, 'la stanza e\' cambiata: va cotta di nuovo'
for g in [] if RIUSA else 'wm':
    accendi(g); a = cuoci_foglio(nf); a = np.nan_to_num(a, nan=0, posinf=0); m = cop > 0; a = riempi(a, m, 3); a = pulisci(a, 'luce'); a[~m] = 0; a = riempi(a, m, 6); dico('foglio', g); ES[g] = (a, liscia(pv, cuoci_punti(ove, nv)), cuoci_punti(ovt, 64), cuoci_punti(oso, 512)); dico('luce', g, 'media', a[m].mean(0).round(4) if m.any() else '', 'max', np.percentile(a[m], 99.8).round(2) if m.any() else '')
# ---- what the shiny things see
PAN = []
if RIUSA: PAN = [[z_[f'p{i}{g}'].astype(np.float32) for g in 'wm'] for i in range(len(R.pano))]
for i, P_ in enumerate([] if RIUSA else R.pano):
    cam.data.type = 'PANO'; cam.data.panorama_type = 'EQUIRECTANGULAR'; cam.location = B2(np.asarray(P_, float)[None])[0]; cam.rotation_mode = 'XYZ'; cam.rotation_euler = (math.pi / 2, 0, 0); q = []
    for g in 'wm': accendi(g); q.append(pulisci(scatta(*((256, 128) if PROVA else (1024, 512)), 32 if PROVA else 40)))
    PAN.append(q); dico('panorama', i)
# ---- out
from PIL import Image
if not RIUSA: np.savez(FATTO, **{g + str(i): ES[g][i].astype(np.float16) for g in 'wm' for i in range(4)}, **{f'p{i}{g}': PAN[i][k].astype(np.float16) for i in range(len(PAN)) for k, g in enumerate('wm')})
alto = lambda a, p, m: float(np.clip(np.percentile(a, p), *m)) if a.size else m[0]
LF, LG = (alto(ES[g][0][cop > 0], 99.9, (.02, 6)) for g in 'wm'); LW, LM_ = (alto(ES[g][1], 99.5, (.05, 5)) for g in 'wm')
cod = lambda a, k: (np.sqrt(np.clip(a / k, 0, 1)) * 255 + np.random.default_rng(1).random(a.shape) * .8 + .1).astype(np.uint8)
grigio = lambda a: a @ np.array([.3, .5, .2], np.float32)
if LM: Image.fromarray(cod(ES['w'][0], LF)[::-1]).save(FOTO + nome + '_l.webp', quality=86, method=6); mm = grigio(ES['m'][0]); mm = cv2.resize(mm, (lato // 2, lato // 2), interpolation=cv2.INTER_AREA); Image.fromarray(np.repeat(cod(mm, LG)[::-1, :, None], 3, 2)).save(FOTO + nome + '_m.webp', quality=84, method=6)
for i, (a, b) in enumerate(PAN): Image.fromarray(cod(np.concatenate([a, np.repeat(grigio(b)[..., None], 3, 2) * LW / LM_]), LW)).save(FOTO + nome + f'_r{i or ""}.webp', quality=82, method=6) # above: warm, below: cold
V = np.concatenate([p.v for p in PZ]); mn, mx_ = V.min(0), V.max(0); cen = (mn + mx_) / 2; scala = float((mx_ - mn).max() / 2 * 1.001); ORD = {}; iw = {'w': 0, 'm': 0}; kv = kt = 0
LV = {g: ES[g][1] for g in 'wm'}; LT = {g: ES[g][2] for g in 'wm'}
gr = lambda p: (p.luce[3] if len(p.luce) > 3 else 'luce') if isinstance(p.luce, tuple) else p.mat
for p in PZ: ORD.setdefault((p.nodo or '', gr(p)), []).append(p)
pos = {id(p): i for i, p in enumerate(pv)}; off = np.cumsum([0] + [len(p.v) for p in pv]); vt = [p for p in VE if p.mat == 'vetro']; MED = {}; RI = []
post = {id(p): i for i, p in enumerate(vt)}; offt = np.cumsum([0] + [len(p.v) for p in vt])
def cotta(p): q, w_, m_ = (post[id(p)], LT['w'], LT['m']) if p.mat == 'vetro' else (pos[id(p)], LV['w'], LV['m']); a = (offt if p.mat == 'vetro' else off)[q]; return np.concatenate([w_[a:a + len(p.v)] / LW, grigio(m_[a:a + len(p.v)])[:, None] / LM_], 1)
# the light of repeated things: one shape of light for the model, one colour for each copy
for k, (b, Ms, cc) in RIP.items():
    vi = [i for i, p in enumerate(b) if p.luce == 'v']
    L = np.array([np.concatenate([cotta(c[i]) for i in vi]) for c in cc]) if vi else np.ones((len(Ms), 1, 4)); Y_ = np.array([.3, .59, .11]); m = np.maximum(L.mean(1), 1e-5); wl = m[:, :3] @ Y_ + 1e-5; f = np.stack([(L[:, :, :3] @ Y_).sum(0) / wl.sum(), L[:, :, 3].sum(0) / m[:, 3].sum()], 1); o_ = 0
    for i in vi: MED[id(b[i])] = f[o_:o_ + len(b[i].v)] / 4; o_ += len(b[i].v)
    RI.append(dict(nome=k, m=[[round(float(x), 4) for x in M[:3].T.ravel()] for M in Ms], l=[[round(float(x), 4) for x in q] for q in m]))
    for p in b: ORD.setdefault(('*' + k, gr(p)), []).append(p)
A = {k: [] for k in ('p', 'n', 'u', 'l', 'c', 'e')}; I = []; G = []; o = 0
for (nd, m), L in ORD.items():
    da = sum(map(len, I)); INV = np.linalg.inv(R.nodi[nd]) if nd and nd[0] != '*' else np.eye(4) if nd else None
    for p in L:
        v, nn = p.v, normali(p)
        if nd: v = v @ INV[:3, :3].T + INV[:3, 3]; nn = nn @ INV[:3, :3].T
        A['p'].append((v if nd else v - cen) / scala); A['n'].append(nn); ti = MAT[p.mat][0]; uv = p.uv / np.array(ti) if ti else np.zeros_like(p.uv) # without a picture the place on it does not matter
        if ti and MAT[p.mat][0] != (1, 1): uv = uv - np.round((uv.min(0) + uv.max(0)) / 2)
        elif m in ('tappeto', 'tappeto_b'): uv = uv - np.array([0, np.round((uv[:, 1].min() + uv[:, 1].max()) / 2)])
        A['u'].append(uv); A['c'].append(p.c)
        if p.n is not None: A['l'].append(np.stack([p.n[:, 0], p.n[:, 1]], 1)); A['e'].append(np.full((len(v), 4), -1.0))
        else:
            A['l'].append(np.full((len(v), 2), -1.0))
            if isinstance(p.luce, tuple): c = np.array(p.luce[1]) / LW if p.luce[2] == 'w' else np.zeros(3); e = np.concatenate([np.broadcast_to(c, (len(v), 3)), np.full((len(v), 1), grigio(np.array(p.luce[1])) / LM_ if p.luce[2] == 'm' else 0)], 1)
            elif id(p) in MED: q = MED[id(p)]; e = np.concatenate([np.repeat(q[:, :1], 3, 1), q[:, 1:]], 1)
            else: e = cotta(p)
            A['e'].append(e)
        f = p.f if p.f.shape[1] == 3 else np.concatenate([p.f[:, [0, 1, 2]], p.f[:, [0, 2, 3]]]); I.append((f + o).ravel()); o += len(v)
    G.append(dict(m=m, da=int(da), n=int(sum(map(len, I)) - da), **({'rip': nd[1:]} if nd[:1] == '*' else {'nodo': nd} if nd else {})))
A = {k: np.concatenate(v) for k, v in A.items()}; I = np.concatenate(I); ms = A['u'].max() if len(A['u']) else 1; assert np.abs(A['u']).max() < 32, ('uv', np.abs(A['u']).max()); lm = A['l'][:, 0] >= 0; n = len(A['p'])
# the first texel of the sheet is kept white for what has its light in the vertices
e = np.where(lm[:, None], 1.0, np.sqrt(np.clip(A['e'] / 1.0, 0, 1))); PZT = 65535
buf = [np.concatenate([np.round(A['p'] * 32767).clip(-32767, 32767), np.zeros((n, 1))], 1).astype('<i2'), np.concatenate([np.round(A['n'] * 127), np.zeros((n, 1))], 1).astype('i1'), np.round(A['u'] * 1024).astype('<i2'), np.where(lm[:, None], np.round(np.clip(A['l'], 0, 1) * PZT), 0).astype('<u2'), np.concatenate([np.round(np.clip(np.sqrt(A['c']), 0, 1) * 255), np.where(lm, 255, 0)[:, None]], 1).astype('u1'), np.round(e * 255).astype('u1'), I.astype('<u4')]
FU = [[round(float(x), 2) for x in p.v.mean(0)] for p in EM if len(p.luce) > 3 and p.luce[3] == 'fiamma']
sonde = np.concatenate([ES['w'][3].reshape(-1, 6, 3, 3).mean(2), grigio(ES['m'][3]).reshape(-1, 6, 3).mean(2)[..., None]], 2) if SO else np.zeros((0, 6, 4)); ND = {k: [round(float(x), 4) for x in m.T.ravel()] for k, m in R.nodi.items()}
testa = dict(n=n, i=len(I), cen=[round(float(x), 3) for x in cen], scala=scala, lw=LW, lm=LM_, lf=LF, lg=LG, gruppi=G, nodi=ND, rip=RI, sonde=[[round(float(x), 4) for x in q.ravel()] for q in sonde], sa=getattr(R, 'sa', 0), sp=getattr(R, 'sp', 12), fuochi=FU, pano=[[round(float(x), 2) for x in p] for p in R.pano], box=getattr(R, 'box', None), dati=getattr(R, 'dati', None), k=R.k); h = json.dumps(testa, separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4)
with open(MOD + nome + '.bin', 'wb') as f:
    f.write(struct.pack('<I', len(h))); f.write(h); [f.write(b.tobytes()) for b in buf]
dico('scritto', os.path.getsize(MOD + nome + '.bin') // 1024, 'KB', 'punti', n, 'triangoli', len(I) // 3, 'gruppi', len(G), 'luce max', round(LW, 2), round(LM_, 2), *[f'{q}:{os.path.getsize(FOTO + nome + q + ".webp") // 1024}KB' for q in ('_l', '_m', '_r') if os.path.exists(FOTO + nome + q + '.webp')])
