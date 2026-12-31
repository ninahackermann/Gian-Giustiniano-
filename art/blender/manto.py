# The skins of the roads: each one a square plate that repeats, made of true things (stones pressed in bitumen, slabs with grass in the joints, cobbles, the heads of basalt columns)
# and photographed from above by Cycles: colour, relief, and what is hollow. In the game (strade.js) it lies on the road at its true size, so that near the kart one sees every stone.
#   blender --background --python manto.py -- <folder> <which> [samples] [prova]
# writes <which>.webp: on the left the colour, on the right the relief (red, green: the slope; blue: how hollow, 1 = the bottom of a joint)
import bpy, sys, os, math, time, numpy as np, OpenImageIO as oiio
ARG = sys.argv[sys.argv.index('--') + 1:]; OUT, CHE = ARG[0], ARG[1]; CAMP = int(ARG[2]) if len(ARG) > 2 else 48; PROVA = 'prova' in ARG; t0 = time.time(); f4 = np.float32; N = 512 if PROVA else 1024; TAU = 2 * math.pi
dice = lambda *a: print('RISULTATO', *a, flush=True); esa = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255.; lin = lambda c: np.where(np.asarray(c) <= .04045, np.asarray(c) / 12.92, ((np.asarray(c) + .055) / 1.055) ** 2.4); srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055); L_ = lambda h: lin(esa(h)); sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def rumore(seme, giri, largo=.6, n=None): # a noise that repeats: around that many turns in the plate; mean 0, spread 1
    n = n or N; r = np.random.default_rng(seme); F = np.fft.rfft2(r.standard_normal((n, n))); a = np.fft.fftfreq(n)[:, None] * n; b = np.fft.rfftfreq(n)[None] * n; q = np.sqrt(a * a + b * b) + 1e-6; F *= np.exp(-(np.log(q / giri) / largo) ** 2) / q; F[0, 0] = 0; o = np.fft.irfft2(F, s=(n, n)); return (o / o.std()).astype(f4)
def fr(seme, giri, n=None): return sum(rumore(seme + k, giri * 2 ** k, .5, n) * .55 ** k for k in range(4)) / 1.3
def griglia(T, n=None): n = n or N; q = (np.arange(n) + .5) / n * T; return np.meshgrid(q, q[::-1]) # x to the right, y up: the first row is the top one
def celle(T, P, giri=2): # the nearest of the seeds P (they repeat): who, how far from the border with its neighbour, the vector from its middle
    X, Y = griglia(T); k = len(P); g = max(1, int(math.sqrt(k / 2.2))); C = {}; Q = np.floor(P / T * g).astype(int) % g
    for i, (a, b) in enumerate(Q): C.setdefault((a, b), []).append(i)
    m = max(map(len, C.values())); M = np.full((g, g, m), -1); [M.__setitem__((a, b, j), i) for (a, b), l in C.items() for j, i in enumerate(l)]; cx, cy = np.floor(X / T * g).astype(int), np.floor(Y / T * g).astype(int); D1 = np.full(X.shape, 9e9, f4); W = np.zeros(X.shape, int); VX = np.zeros(X.shape, f4); VY = np.zeros(X.shape, f4); L = []
    for da in range(-giri, giri + 1):
        for db in range(-giri, giri + 1):
            for j in range(m):
                i = M[(cx + da) % g, (cy + db) % g, j]; dx = X - P[i, 0]; dy = Y - P[i, 1]; dx -= T * np.round(dx / T); dy -= T * np.round(dy / T); d = np.where(i >= 0, dx * dx + dy * dy, 9e9).astype(f4); L.append((i, dx.astype(f4), dy.astype(f4))); v = d < D1; D1 = np.where(v, d, D1); W = np.where(v, i, W); VX = np.where(v, dx, VX); VY = np.where(v, dy, VY)
    B = np.full(X.shape, 9e9, f4)
    for i, dx, dy in L: # half way between the two middles
        ex, ey = VX - dx, VY - dy; l = np.sqrt(ex * ex + ey * ey); ok = (i >= 0) & (i != W) & (l > 1e-5); B = np.where(ok, np.minimum(B, ((l * l) / 2 - (VX * ex + VY * ey)) / np.maximum(l, 1e-5)), B)
    return W, B, VX, VY
# ================= the scene =================
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = CAMP; sc.cycles.use_denoising = False; sc.view_settings.view_transform = 'Raw'
def materia(nome): # the colour of the points
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = next(q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); a = m.node_tree.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; m.node_tree.links.new(a.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .9; return m
MAT = materia('punti')
def maglia(nome, V, F, C): me = bpy.data.meshes.new(nome); V = np.asarray(V, f4); F = np.asarray(F, np.int32); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.reshape(-1)); k = F.shape[1]; me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.reshape(-1)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, k, dtype=np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); me.update(calc_edges=True); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[np.asarray(C, f4), np.ones(len(V), f4)].reshape(-1)); o = bpy.data.objects.new(nome, me); me.materials.append(MAT); sc.collection.objects.link(o); return o
def terra(T, H, C, orlo=.12): # the ground: a height and a colour for each point of the plate, and a border beyond it, which repeats
    n = H.shape[0]; m = int(n * orlo); i = np.arange(-m, n + m + 1) % n; h = H[np.ix_(i, i)]; c = C[np.ix_(i, i)]; q = (np.arange(-m, n + m + 1) + .5) / n * T; X, Y = np.meshgrid(q, T - q); k = len(q); a = (np.arange(k - 1)[:, None] * k + np.arange(k - 1)[None]).reshape(-1); return maglia('terra', np.stack([X, Y, h], -1).reshape(-1, 3), np.stack([a, a + k, a + k + 1, a + 1], 1), c.reshape(-1, 3))
def palla(liv): import bmesh; b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=liv, radius=1.); V = np.array([v.co[:] for v in b.verts]); F = np.array([[v.index for v in f.verts] for f in b.faces]); b.free(); return V, F
def sassi(nome, T, P, R, Z, colore, liv=2, schiaccia=(.55, .9), seme=1, spigoli=.32): # stones at P, of radius R, their middle at the height Z; colour of each; those near the border are also on the other side
    r = np.random.default_rng(seme); V0, F0 = palla(liv); n = len(P); f = r.normal(size=(24, 6, 3)); f /= np.linalg.norm(f, axis=-1, keepdims=True); forme = [] # 24 kinds of stone: a ball cut by planes
    for k in range(24): V = V0.copy(); [V.__isub__(np.maximum(0, V @ d - (1 - spigoli * (.55 + .6 * r.random())))[:, None] * d) for d in f[k]]; forme.append(V)
    k = r.integers(0, 24, n); a = r.random(n) * TAU; s = np.stack([R * (.82 + .36 * r.random(n)), R * (.82 + .36 * r.random(n)), R * (schiaccia[0] + (schiaccia[1] - schiaccia[0]) * r.random(n))], 1); q = np.stack(forme)[k] * s[:, None]; ti = r.normal(0, .16, (n, 2)); c, d = np.cos(a)[:, None], np.sin(a)[:, None]; x = q[..., 0] * c - q[..., 1] * d; y = q[..., 0] * d + q[..., 1] * c; z = q[..., 2] + x * ti[:, :1] + y * ti[:, 1:]; q = np.stack([x, y, z], -1); G = [(P, q, Z, colore)]; o = R.max() * 1.6
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx or dy: p = P + np.array([dx, dy]) * T; v = (p[:, 0] > -o) & (p[:, 0] < T + o) & (p[:, 1] > -o) & (p[:, 1] < T + o); G.append((p[v], q[v], Z[v], colore[v]))
    P, q, Z, C = [np.concatenate([g[i] for g in G]) for i in range(4)]; m = len(V0); V = q + np.c_[P, Z][:, None]; F = F0[None] + (np.arange(len(P)) * m)[:, None, None]; return maglia(nome, V.reshape(-1, 3), F.reshape(-1, 3), np.repeat(C, m, 0))
def getta(T, r0, r1, n, seme, giri=30): # as many places as fit, each with its radius, none on another
    r = np.random.default_rng(seme); g = max(4, int(T / (2 * r1))); K = [[[] for _ in range(g)] for _ in range(g)]; P, R = [], []
    for rr in np.sort(r0 + (r1 - r0) * r.random(n) ** 1.6)[::-1]:
        for _ in range(giri):
            p = r.random(2) * T; a, b = int(p[0] / T * g) % g, int(p[1] / T * g) % g; ok = True
            for da in (-1, 0, 1):
                for db in (-1, 0, 1):
                    for i in K[(a + da) % g][(b + db) % g]:
                        d = abs(p - P[i]); d = np.minimum(d, T - d)
                        if d @ d < (.93 * (rr + R[i])) ** 2: ok = False; break
                    if not ok: break
                if not ok: break
            if ok: K[a][b].append(len(P)); P.append(p); R.append(rr); break
    return np.array(P), np.array(R)
def tinte(n, scelte, pesi, seme, sfuma=.10): r = np.random.default_rng(seme); C = np.stack([L_(h) for h in scelte])[r.choice(len(scelte), n, p=np.array(pesi) / sum(pesi))]; return C * np.exp(r.normal(0, sfuma, (n, 1)))
def scatta(T, nome): # from above: colour, how much sky each point sees, which way it looks, how high it is
    c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = T; o = bpy.data.objects.new('c', c); o.location = (T / 2, T / 2, 5); sc.collection.objects.link(o); sc.camera = o; c.clip_end = 20; sc.render.resolution_x = sc.render.resolution_y = N; sc.render.resolution_percentage = 100; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.light_settings.distance = .30 * T / 2; v = sc.view_layers[0]; v.use_pass_diffuse_color = v.use_pass_normal = v.use_pass_ambient_occlusion = v.use_pass_position = True
    sc.render.image_settings.media_type = 'MULTI_LAYER_IMAGE'; sc.render.image_settings.file_format = 'OPEN_EXR_MULTILAYER'
    p = os.path.join(OUT, nome + '.exr'); sc.render.filepath = p; bpy.ops.render.render(write_still=True); L = {}; i = oiio.ImageInput.open(p); k = 0
    while i.seek_subimage(k, 0): L[i.spec().channelnames[0].split('.')[1]] = np.asarray(i.read_image(k, 0, 0, 3, oiio.FLOAT)); k += 1
    i.close(); return L['Diffuse Color'], L['Ambient Occlusion'][..., 0], L['Normal'], L['Position'][..., 2]
def scrivi(nome, col, nor, cavo, q=86): # colour (linear), slope, hollow
    A = np.concatenate([np.clip(srgb(col), 0, 1), np.stack([nor[..., 0] * .5 + .5, nor[..., 1] * .5 + .5, np.clip(cavo, 0, 1)], -1)], 1).astype(f4); h, w = A.shape[:2]; b = oiio.ImageBuf(oiio.ImageSpec(w, h, 3, oiio.UINT8)); b.set_pixels(oiio.ROI(0, w, 0, h, 0, 1, 0, 3), np.ascontiguousarray(A)); b.specmod().attribute('Compression', f'webp:{q}'); p = os.path.join(OUT, nome + '.webp'); b.write(p); c = oiio.ImageBuf(p).get_pixels(oiio.FLOAT)[..., :3]; b = oiio.ImageBuf(oiio.ImageSpec(w, h, 3, oiio.UINT8)); b.set_pixels(oiio.ROI(0, w, 0, h, 0, 1, 0, 3), np.ascontiguousarray(c)); b.specmod().attribute('Compression', 'jpeg:92'); b.write(os.path.join(OUT, nome + '.jpg')); dice(nome, os.path.getsize(p) // 1024, 'KB; colour', np.round(lin(c[:, :h]).mean((0, 1)), 4).tolist(), round(time.time() - t0), 's')
def piano(a, giri): # takes away the broad stains: from afar the plate must be one tone, or one would see it repeat
    F = np.fft.rfft2(a, axes=(0, 1)); n = a.shape[0]; q = np.sqrt((np.fft.fftfreq(n)[:, None] * n) ** 2 + (np.fft.rfftfreq(n)[None] * n) ** 2); k = 1 - np.exp(-(q / giri) ** 2); k[0, 0] = 1; return np.fft.irfft2(F * (k[..., None] if a.ndim == 3 else k), s=(n, n), axes=(0, 1))
# ================= the plates =================
def asfalto(): # stones of a quarry of the north, rolled flat in bitumen that the sun has turned grey: 1.8 m
    global N; N = N * 3 // 4; T = 1.8; X, Y = griglia(T, N); P, R = getta(T, .0050, .0145, 17000 if not PROVA else 9000, 5, 22); Z = -R * .52 + np.random.default_rng(3).normal(0, .0009, len(R)); C = tinte(len(P), ['#8e8f92', '#a3a29e', '#77797e', '#b5afa3', '#96887a', '#c9c6bf', '#5f6166'], [5, 5, 4, 2, 1.4, .8, 2.2], 8, .13); sassi('sassi', T, P, R, Z, C, 2, (.60, .92), 4, .46)
    H = -.0042 + .0011 * fr(11, 26) + .0006 * rumore(17, 150); B = L_('#4d4c4d') * (1 + .16 * fr(12, 60) + .10 * rumore(13, 260))[..., None]; terra(T, H, np.clip(B, .01, 1)); c, a, n, z = scatta(T, 'asfalto'); dice(len(P), 'sassi', round(time.time() - t0)); c = c * (.40 + .60 * np.clip(a * 1.15, 0, 1))[..., None]; c = piano(c, 5); m = c.mean((0, 1)); c = m + (c - m) * .90; scrivi('asfalto', c / m.mean() * .26, n, sm(-.0008, -.0062, z), 78)
def basalto(): # the heads of the columns of a cold lava flow, polished by who went by, with ash in the joints: 4.2 m
    T = 4.2; r = np.random.default_rng(21); a, b = 9, 10; P = np.array([((i + .5 * (j % 2) + r.normal(0, .15)) / a * T, (j + .5 + r.normal(0, .13)) / b * T) for j in range(b) for i in range(a)]) % T; W, B, VX, VY = celle(T, P); k = len(P); h = r.normal(0, .0042, k)[W]; t = r.normal(0, .011, (k, 2)); f = .5 * rumore(31, 90) + .5 * fr(32, 22); g = B - .010 - .004 * fr(33, 40); H = h + VX * t[W, 0] + VY * t[W, 1] - .10 * ((VX ** 2 + VY ** 2)) * .10 + .0011 * f - .028 * (1 - sm(-.002, .026, g)) ** 1.6
    bolle = sm(1.75, 2.5, rumore(35, 190)) * sm(.03, .06, B) * (r.random(k)[W] * 1.2); H -= .0045 * bolle; crepe = np.exp(-(np.abs(fr(36, 7)) / .018) ** 2) * (r.random(k)[W] < .22) * sm(.0, .05, B); H -= .0035 * crepe; to = np.exp(r.normal(0, .17, k))[W]; ca = r.random(k)[W]; C = (L_('#55555b') * (1 - ca[..., None] * .5) + L_('#5e5751') * ca[..., None] * .5) * (to * (1 + .13 * fr(37, 30) + .10 * rumore(38, 210)))[..., None]; C = C + (L_('#8f8a84') - C) * (sm(.030, .012, B) * sm(-.006, .012, g) * .40)[..., None]; cen = np.clip(1 - sm(-.012, .010, g + .004 * fr(39, 60)), 0, 1); C = C + (L_('#6c655f') * (1 + .2 * rumore(40, 230))[..., None] - C) * (cen * .85)[..., None]; H = np.maximum(H, -.0175 + .0018 * fr(41, 70)); terra(T, H, np.clip(C, .004, 1))
    Pp, Rr = getta(T, .003, .0085, 5200 if not PROVA else 1500, 44, 1); ix = ((1 - Pp[:, 1] / T) * N).astype(int) % N, (Pp[:, 0] / T * N).astype(int) % N; v = cen[ix] + .10 * (r.random(len(Pp)) < .12) > .55; sassi('cenere', T, Pp[v], Rr[v], H[ix][v] + Rr[v] * .2, tinte(v.sum(), ['#57514d', '#7a726b', '#413d3c'], [3, 2, 2], 45), 1); c, a, n, z = scatta(T, 'basalto'); c = c * (.42 + .58 * np.clip(a * 1.12, 0, 1))[..., None]; c = piano(c, 2.2); scrivi('basalto', c / c.mean() * .20, n, np.maximum(cen, 0) * sm(.012, -.004, g))
def lastre(): # coral stone of the islands, sawn in big slabs, with grass in the joints: 4.8 m
    T = 4.8; r = np.random.default_rng(51); X, Y = griglia(T); righe = np.array([.0, .92, 1.76, 2.86, 3.74, T]); W = np.zeros(X.shape, int); B = np.full(X.shape, 9., f4); VX = np.zeros(X.shape, f4); VY = np.zeros(X.shape, f4); k = 0; on = .010 * fr(52, 5) + .004 * fr(53, 18); Xo, Yo = X + on, Y + np.roll(on, 300, 0)
    for j in range(5):
        y0, y1 = righe[j], righe[j + 1]; q = [r.random() * 1.2]
        while q[-1] < q[0] + T - 1.75: q.append(q[-1] + .95 + .85 * r.random())
        q.append(q[0] + T); s = (Yo % T >= y0) & (Yo % T < y1)
        for x0, x1 in zip(q, q[1:]): d = (Xo - x0) % T; v = s & (d < x1 - x0); W[v] = k; B[v] = np.minimum(np.minimum(d, x1 - x0 - d), np.minimum(Yo % T - y0, y1 - Yo % T))[v]; VX[v] = (d - (x1 - x0) / 2)[v]; VY[v] = (Yo % T - (y0 + y1) / 2)[v]; k += 1
    g = B - .019 - .009 * np.clip(fr(54, 24), -1, 2); h = r.normal(0, .0050, k)[W] + VX * r.normal(0, .0055, k)[W] + VY * r.normal(0, .0055, k)[W]; tufo = fr(55, 34); bu = sm(.95, 1.9, rumore(56, 120)) + .7 * sm(1.3, 2.3, rumore(57, 48)); H = h + .0011 * tufo - .0050 * bu - .034 * (1 - sm(-.003, .030, g)) ** 1.7
    # the prints of old shells and corals: rays and rings pressed in the stone
    to = np.exp(r.normal(0, .075, k))[W]; ca = r.random(k)[W][..., None]; C = (L_('#e9dcc2') * (1 - ca) + L_('#e2cdb0') * ca) * (to * (1 + .055 * tufo + .035 * rumore(58, 200)))[..., None]
    for i in range(46): x, y = r.random(2) * T; q = .035 + .075 * r.random(); dx = (X - x + T / 2) % T - T / 2; dy = (Y - y + T / 2) % T - T / 2; d = np.sqrt(dx * dx + dy * dy) / q; an = np.arctan2(dy, dx) + r.random() * TAU; f = (sm(1., .86, d) * (.5 + .5 * np.cos(d * (15 + 9 * r.random()))) if i % 3 == 0 else sm(1., .8, d) * sm(.10, .25, d) * (.5 + .5 * np.cos(an * (9 + i % 7))) * (np.cos(an) > -.35 if i % 3 == 1 else 1)); H -= .0020 * f * (B > .03); C = C * (1 - .10 * (f * (B > .03))[..., None])
    C = C * (1 - .26 * np.clip(bu, 0, 1))[..., None]; te = 1 - sm(-.006, .010, g); C = C + (L_('#7c8248') * (1 + .22 * fr(59, 50))[..., None] - C) * (te * .95)[..., None]; H = np.maximum(H, -.024 + .003 * fr(60, 60)); terra(T, H, np.clip(C, .01, 1))
    # blades of grass that grow in the joints, thicker here and there
    n = 60000 if not PROVA else 9000; P = r.random((n, 2)) * T; ix = ((1 - P[:, 1] / T) * N).astype(int) % N, (P[:, 0] / T * N).astype(int) % N; v = (te[ix] > .5) & (fr(61, 3.2)[ix] + r.normal(0, .5, n) > -.55); P = P[v]; n = len(P); a = r.random(n) * TAU; l = .012 + .030 * r.random(n) ** 1.5; w = .0011 + .0010 * r.random(n); d = np.stack([np.cos(a), np.sin(a)], 1); z0 = H[ix][v]; V = []
    for t, k_ in ((0., 1.), (.45, .85), (.8, .5), (1., .05)): c = P + d * (l * t ** 1.4 * .85)[:, None]; e = np.stack([-d[:, 1], d[:, 0]], 1) * (w * k_)[:, None]; z = z0 + l * .85 * np.sin(t * 1.5); V += [np.c_[c - e, z], np.c_[c + e, z]]
    V = np.stack(V, 1); F = np.array([[0, 1, 3, 2], [2, 3, 5, 4], [4, 5, 7, 6]]); C = tinte(n, ['#5f8a34', '#7ba045', '#4a7030', '#93ad58', '#b3b36c'], [4, 4, 3, 2, 1], 62, .16); G = []
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1): p = P + np.array([dx, dy]) * T; s = (p > -.06).all(1) & (p < T + .06).all(1); G.append((V[s] + np.array([dx * T, dy * T, 0]), C[s]))
    V, C = np.concatenate([q[0] for q in G]), np.concatenate([q[1] for q in G]); maglia('erba', V.reshape(-1, 3), (F[None] + (np.arange(len(V)) * 8)[:, None, None]).reshape(-1, 4), np.repeat(C, 8, 0) * np.tile([.55, .55, .8, .8, 1., 1., 1.15, 1.15], len(V))[:, None]); c, a, n_, z = scatta(T, 'lastre'); c = c * (.50 + .50 * np.clip(a * 1.1, 0, 1))[..., None]; c = piano(c, 1.6); scrivi('lastre', c / c.mean() * .52, n_, te * sm(.010, -.004, g))
def selciato(): # small square stones laid in fans, warm grey, their backs worn round: 3.6 m
    T = 3.6; r = np.random.default_rng(71); R0 = 1.2; X, Y = griglia(T); W = np.zeros(X.shape, int) - 1; best = np.full(X.shape, 9., f4); P = []; S = []
    # the fans: arcs of radius up to 1.2 m, whose feet stand in the middle of the fans of the row below
    for j in range(6):
        for i in range(3):
            cx, cy = (i + .5 * (j % 2)) * R0, j * R0 / 2 * 1.0
            for q in range(10):
                ra = (q + .5) * R0 / 2 / 5 * 1.0
                if ra > R0 * .72: break
                n = max(3, int(round(math.pi * ra / .125)))
                for u in range(n): a = (u + .5 + r.normal(0, .06)) / n * math.pi; P.append((cx + ra * math.cos(a) + r.normal(0, .004), cy + ra * math.sin(a) + r.normal(0, .004))); S.append(ra)
    P = np.array(P) % T; tieni = [] # where two fans lie on each other the stones that are too near go away
    for i, p in enumerate(P):
        d = np.abs(P[tieni] - p) if tieni else np.ones((1, 2)); d = np.minimum(d, T - d)
        if (d * d).sum(1).min() > .088 ** 2: tieni.append(i)
    P = P[tieni]; W, B, VX, VY = celle(T, P); k = len(P); g = B - .0055 - .002 * fr(72, 60); D2 = (VX ** 2 + VY ** 2); H = r.normal(0, .0026, k)[W] + VX * r.normal(0, .045, k)[W] + VY * r.normal(0, .045, k)[W] - .85 * D2 + .0008 * fr(73, 50) - .022 * (1 - sm(-.002, .020, g)) ** 1.5; to = np.exp(r.normal(0, .14, k))[W]; ch = r.choice(4, k, p=[.45, .28, .17, .10])[W]; C = np.stack([L_(h) for h in ('#a8988a', '#978d86', '#b9a68f', '#8a7a70')])[ch] * (to * (1 + .07 * fr(74, 70) + .05 * rumore(75, 230)))[..., None]; te = 1 - sm(-.004, .006, g); C = C + (L_('#6d6257') * (1 + .2 * rumore(76, 200))[..., None] - C) * (te * .92)[..., None]; H = np.maximum(H, -.015 + .0014 * fr(77, 90)); terra(T, H, np.clip(C, .01, 1)); c, a, n, z = scatta(T, 'selciato'); dice(k, 'pietre'); c = c * (.45 + .55 * np.clip(a * 1.12, 0, 1))[..., None]; c = piano(c, 2.2); scrivi('selciato', c / c.mean() * .30, n, te)
def orlo(nome, c, n, k): # what lies along the road (gravel, sand): slope, slope, and how light: one picture
    l = (c @ np.array([.2126, .7152, .0722])) * k; l = piano(l, 2.); l = l / l.mean() * .5; A = np.stack([n[..., 0] * .5 + .5, n[..., 1] * .5 + .5, np.clip(l, 0, 1)], -1).astype(f4); h, w = A.shape[:2]; b = oiio.ImageBuf(oiio.ImageSpec(w, h, 3, oiio.UINT8)); b.set_pixels(oiio.ROI(0, w, 0, h, 0, 1, 0, 3), np.ascontiguousarray(A)); b.specmod().attribute('Compression', 'webp:80'); p = os.path.join(OUT, nome + '.webp'); b.write(p); b = oiio.ImageBuf(oiio.ImageSpec(w * 2, h, 3, oiio.UINT8)); b.set_pixels(oiio.ROI(0, w * 2, 0, h, 0, 1, 0, 3), np.ascontiguousarray(np.concatenate([A, np.repeat(A[..., 2:], 3, 2)], 1))); b.specmod().attribute('Compression', 'jpeg:92'); b.write(os.path.join(OUT, nome + '.jpg')); dice(nome, os.path.getsize(p) // 1024, 'KB', round(time.time() - t0), 's')
def ghiaia(): # gravel, in two layers, with sand between: 2.4 m
    global N; N = N * 3 // 4; T = 2.4; P, R = getta(T, .008, .034, 9000 if not PROVA else 3000, 81, 24); Z = R * .25 - .010; sassi('g1', T, P, R, Z, tinte(len(P), ['#a8a49b', '#8d8a86', '#bdb6a6', '#77746f', '#cfc8ba', '#9a8a78'], [5, 4, 4, 2, 2, 1.5], 82, .14), 2, (.55, .85), 83, .40); P, R = getta(T, .003, .010, 9000 if not PROVA else 2000, 84, 8); sassi('g2', T, P, R, -R * .1 - .006, tinte(len(P), ['#a8a49b', '#8d8a86', '#bdb6a6', '#77746f'], [4, 4, 3, 2], 85, .14), 1, (.55, .9), 86, .40); H = -.012 + .0022 * fr(87, 12); terra(T, H, np.clip(L_('#857d70') * (1 + .22 * fr(88, 40) + .16 * rumore(89, 200))[..., None], .01, 1)); c, a, n, z = scatta(T, 'ghiaia'); orlo('ghiaia', c, n, .34 + .66 * np.clip(a * 1.1, 0, 1))
def sabbia(): # sand that the wind has combed, with crumbs of shells and small stones: 3 m
    T = 3.; r = np.random.default_rng(91); X, Y = griglia(T); w = .050 * fr(92, 3.2) + .012 * fr(93, 11); q = ((Y + w + .10 * np.sin(X / T * TAU)) / T * 27) % 1; on = np.where(q < .68, q / .68, (1 - q) / .32); on = on * on * (3 - 2 * on); am = .5 + .5 * np.clip(.5 + .8 * fr(94, 3.5), 0, 1); H = .0085 * on * am + .0030 * fr(95, 7) + .00045 * rumore(96, 330) + .0004 * rumore(97, 210); C = L_('#d9c39a') * (1 + .05 * rumore(98, 330) + .05 * rumore(99, 200) + .06 * (on - .5) * am)[..., None]; terra(T, H, np.clip(C, .01, 1))
    P, R = getta(T, .0022, .0085, 1500 if not PROVA else 500, 101, 4); ix = ((1 - P[:, 1] / T) * N).astype(int) % N, (P[:, 0] / T * N).astype(int) % N; sassi('briciole', T, P, R, H[ix] + R * .15, tinte(len(P), ['#f3e7d2', '#e8cdb4', '#b59a78', '#8c7a66', '#fff6e8'], [4, 2, 2, 1.4, 2], 102), 1, (.35, .7), 103, .4); c, a, n, z = scatta(T, 'sabbia'); orlo('sabbia', c, n, .45 + .55 * np.clip(a * 1.1, 0, 1))
def neve(): # snow that the snow-cat has combed in the evening: soft ridges along the road, broken here and there, crumbs of snow on them: 3.2 m
    T = 3.2; r = np.random.default_rng(111); X, Y = griglia(T); w = .010 * fr(112, 3) + .0035 * fr(113, 12); q = ((X + w) / T * 40) % 1; on = .5 - .5 * np.cos(q * TAU); on = on ** .8; am = sm(-1.4, .5, fr(114, 5)) * (.55 + .45 * sm(-1., .6, fr(115, 14))); H = .0105 * on * am + .0050 * fr(116, 5) + .0016 * fr(117, 30) + .00055 * rumore(118, 260) + .00045 * rumore(119, 380); C = np.ones(X.shape + (3,), f4) * .80; terra(T, H, C)
    P, R = getta(T, .003, .013, 2600 if not PROVA else 600, 121, 5); ix = ((1 - P[:, 1] / T) * N).astype(int) % N, (P[:, 0] / T * N).astype(int) % N; sassi('grumi', T, P, R, H[ix] + R * .12, np.full((len(P), 3), .84), 1, (.45, .8), 122, .3); c, a, n, z = scatta(T, 'neve'); orlo('neve', c, n, .35 + .65 * np.clip(a * 1.1, 0, 1))
{f.__name__: f for f in (asfalto, basalto, lastre, selciato, ghiaia, sabbia, neve)}[CHE]()
