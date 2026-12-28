"""Il fango di Origini: una mattonella di terreno di dieci metri che si ripete, con zolle, sassolini e avvallamenti, modellata come una superficie vera
e fotografata dall'alto in Cycles. In piu' le crepe della terra secca e le impronte (tirannosauro, sauropode, piede umano).
blender --background --python fango.py -- cartella uscita.js"""
import bpy, sys, math, os, base64, json
import numpy as np
D, JS = sys.argv[sys.argv.index('--') + 1:][:2]; N, TL = 1024, 10.24; rg = np.random.default_rng(11); PX = TL / N
def rum(n, lo, hi, beta, sx=1., sy=1.): # rumore che si ripete senza giunte: solo onde intere
    f = np.fft.fftfreq(n) * n; r = np.hypot(f[None, :] * sx, f[:, None] * sy); a = np.where((r >= lo) & (r <= hi), np.maximum(r, 1e-6) ** -beta, 0); h = np.fft.ifft2((rg.normal(size=(n, n)) + 1j * rg.normal(size=(n, n))) * a).real; return h / h.std()
H = .019 * rum(N, 1, 6, 1.2) + .012 * rum(N, 6, 24, 1.) + .0050 * rum(N, 24, 90, .9) + .0016 * rum(N, 90, 420, .5) + .008 * rum(N, 7, 30, .8, 1, 8) # l'ultima: strisciate lungo la pista
col = np.ones((N, N, 3)) * (.50 + .040 * rum(N, 2, 9, 1.) + .025 * rum(N, 20, 110, .6))[..., None]; sasso = np.zeros((N, N), bool)
def timbra(cx, cy, r, h, al, an, sq, tinta=None):
    k = int(r * 1.7) + 2; y, x = np.mgrid[-k:k + 1, -k:k + 1]; c, s = math.cos(an), math.sin(an); X, Y = (x * c + y * s) / al, (-x * s + y * c) * al; d = (np.abs(X) ** sq + np.abs(Y) ** sq) ** (1 / sq) / r; d = d * (1 + .10 * np.sin(3 * np.arctan2(Y, X) + an * 5) + .06 * np.sin(7 * np.arctan2(Y, X) + an * 11))
    iy, ix = (cy + y) % N, (cx + x) % N; q = H[iy, ix]; z = q[d < 1.1].mean() + h * (np.sqrt(np.clip(1 - d ** 2.2, 0, 1)) - .30); m = (d < 1) & (z > q); H[iy[m], ix[m]] = z[m]
    if tinta is not None: col[iy[m], ix[m]] = tinta * (1 + .10 * rg.normal(size=(m.sum(), 1))); sasso[iy[m], ix[m]] = True
for i in range(1500): r = 2 + 6 * rg.random() ** 2.2; timbra(*rg.integers(0, N, 2), r, r * PX * rg.uniform(.45, .8), rg.uniform(.75, 1.3), rg.uniform(0, 6.3), rg.uniform(1.8, 2.6)) # zolle
for i in range(520): # sassi: grigi, ocra, ruggine
    r = 1.6 + 5.2 * rg.random() ** 4; v = rg.uniform(.42, .92); t = [np.array((1, .98, .95)), np.array((1.06, .95, .80)), np.array((1.08, .88, .76))][rg.integers(0, 3)] * v; timbra(*rg.integers(0, N, 2), r, r * PX * rg.uniform(.7, 1.1), rg.uniform(.75, 1.3), rg.uniform(0, 6.3), rg.uniform(2.2, 3.4), t)
h0, h1 = np.percentile(H, [.5, 99.5]); Hn = np.clip((H - h0) / (h1 - h0), 0, 1); m = ~sasso; col[m] = (col * (.80 + .42 * Hn[..., None]))[m]; col = np.clip(col, .08, 1) # le creste asciugano e schiariscono
gx, gy = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) / (2 * PX), (np.roll(H, -1, 0) - np.roll(H, 1, 0)) / (2 * PX); q = np.sqrt(gx ** 2 + gy ** 2 + 1); NRM = np.stack([-gx / q * .5 + .5, -gy / q * .5 + .5, Hn], -1)
# la superficie, un po' piu' larga della foto perche' anche le ombre combacino ai bordi
M = 56; I = np.arange(-M, N + M); n = len(I); X, Y = np.meshgrid((I + .5) * PX, (I + .5) * PX); V = np.stack([X, Y, H[I % N][:, I % N]], -1).reshape(-1, 3).astype(np.float32); C = np.concatenate([col[I % N][:, I % N], np.ones((n, n, 1))], -1).reshape(-1, 4).astype(np.float32); a = np.arange(n * n, dtype=np.int32).reshape(n, n); F = np.stack([a[:-1, :-1], a[:-1, 1:], a[1:, 1:], a[1:, :-1]], -1).reshape(-1, 4)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; me = bpy.data.meshes.new('fango'); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(len(F), dtype=np.int32) * 4); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); me.update(calc_edges=True); at = me.attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', C.ravel()); o = bpy.data.objects.new('fango', me); sc.collection.objects.link(o)
mt = bpy.data.materials.new('f'); mt.use_nodes = True; t = mt.node_tree; t.nodes.clear(); out, b, vc = t.nodes.new('ShaderNodeOutputMaterial'), t.nodes.new('ShaderNodeBsdfDiffuse'), t.nodes.new('ShaderNodeAttribute'); vc.attribute_name = 'Col'; t.links.new(vc.outputs[0], b.inputs[0]); t.links.new(b.outputs[0], out.inputs[0]); me.materials.append(mt)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 1
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 28; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 1; sc.render.threads_mode = 'FIXED'; sc.render.threads = 6; sc.view_settings.view_transform = 'Raw'
cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = TL; co = bpy.data.objects.new('c', cam); co.location = (TL / 2, TL / 2, 4); sc.collection.objects.link(co); sc.camera = co; sc.render.resolution_x = sc.render.resolution_y = N; R_ = sc.render.image_settings; R_.file_format = 'PNG'; sc.render.filepath = os.path.join(D, '_c.png'); bpy.ops.render.render(write_still=True); print('RISULTATO foto'); sys.stdout.flush()
im = bpy.data.images.load(sc.render.filepath); im.colorspace_settings.name = 'Non-Color'; A = np.array(im.pixels[:], np.float32).reshape(N, N, 4)[..., :3]; A = np.clip(A / A.mean() * .5, 0, 1)
# crepe della terra secca (R), impronta del tirannosauro (G) e del sauropode (B)
K = 512; P = (np.stack(np.meshgrid(np.arange(15), np.arange(15)), -1).reshape(-1, 2) + rg.uniform(.08, .92, (225, 2))) / 15 * K; yy, xx = np.mgrid[0:K, 0:K].astype(np.float32); xx = xx + 4 * rum(K, 4, 30, .9); yy = yy + 4 * rum(K, 4, 30, .9); f1 = np.full((K, K), 9e9); f2 = f1.copy()
for px, py in P: dx = (xx - px + K / 2) % K - K / 2; dy = (yy - py + K / 2) % K - K / 2; d = np.hypot(dx, dy); f2 = np.where(d < f1, f1, np.minimum(f2, d)); f1 = np.minimum(f1, d)
crepe = np.clip((f2 - f1) / (5 + 3 * np.clip(rum(K, 2, 8, 1.), -1, 1.5)), 0, 1) ** .7
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def griglia(k): g = (np.arange(k) + .5) / k * 2 - 1; return np.meshgrid(g, g)
def caps(X, Y, a, b, ra, rb): ax, ay = a; dx, dy = b[0] - ax, b[1] - ay; t = np.clip(((X - ax) * dx + (Y - ay) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1); return np.hypot(X - ax - dx * t, Y - ay - dy * t) - (ra + (rb - ra) * t)
def orma(k, L): X, Y = griglia(k); X = X + .02 * rum(k, 3, 12, 1.); Y = Y + .02 * rum(k, 3, 12, 1.); d = np.full((k, k), 9.); [d := np.minimum(d, caps(X, Y, *q)) for q in L]; return np.clip(.5 - .44 * ss(.05, -.07, d) + .34 * np.exp(-((d - .085) / .055) ** 2) + .02 * rum(k, 6, 60, .8) * ss(.0, -.1, d), 0, 1)
rex = orma(K, [((0, -.42), (0, -.22), .20, .22), ((0, -.25), (.02, .55), .15, .10), ((-.08, -.22), (-.50, .30), .14, .09), ((.08, -.22), (.52, .32), .14, .09), ((.02, .55), (.03, .78), .06, .01), ((-.50, .30), (-.62, .48), .055, .01), ((.52, .32), (.64, .50), .055, .01)])
sau = orma(K, [((0, -.22), (.03, .18), .52, .50), ((-.36, .52), (-.40, .66), .10, .05), ((-.10, .62), (-.10, .80), .11, .05), ((.18, .60), (.22, .76), .10, .05), ((.42, .46), (.50, .60), .09, .04)])
uomo = orma(256, [((.02, -.66), (.05, -.52), .19, .18), ((.12, -.45), (.12, .05), .11, .14), ((-.02, .18), (.14, .10), .20, .17), ((-.20, .48), (-.21, .56), .10, .095), ((-.02, .56), (-.02, .60), .065, .06), ((.12, .54), (.12, .57), .055, .05), ((.23, .47), (.24, .50), .05, .045), ((.32, .37), (.33, .40), .045, .04)])
out_ = {}; sc.view_settings.view_transform = 'Raw'; R_.file_format = 'WEBP'; R_.color_mode = 'RGB'
for nm, a, q_ in (('c', A, 84), ('n', NRM, 90), ('o', np.stack([crepe, rex, sau], -1), 86), ('p', np.stack([uomo] * 3, -1), 84)):
    h_, w_ = a.shape[:2]; im = bpy.data.images.new(nm, w_, h_); im.colorspace_settings.name = 'Non-Color'; b_ = np.ones((h_, w_, 4), np.float32); b_[..., :3] = a; im.pixels.foreach_set(b_.ravel()); R_.quality = q_; f = os.path.join(D, 'fango_' + nm + '.webp'); im.save_render(f, scene=sc); print('RISULTATO', nm, os.path.getsize(f) // 1024, 'KB'); out_[nm] = 'data:image/webp;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
open(JS, 'w', newline='\n').write('// generato da art/blender/fango.py: non modificare a mano\nexport default ' + json.dumps(out_) + ';\n'); print('RISULTATO', os.path.getsize(JS) // 1024, 'KB in tutto')
