"""Pista Origini, la Terra giovane: il vulcano (forma scavata dall'erosione, colate di lava, cratere) e gli sbuffi di fumo.
La forma e' un rilievo calcolato punto per punto a 1024x1024; da li' escono la mesh (Blender), il colore con le ombre, le normali e il calore della lava.
blender --background --python vulcani_origini.py -- cartella [anteprima]"""
import bpy, sys, os, base64, json, numpy as np
A = sys.argv[sys.argv.index('--') + 1:]; W = A[0]; rg = np.random.default_rng(11); N = 1024; H = .60; RC = .135
def salva(a, nome, q=88):
    h, w = a.shape[:2]; k = a.shape[2]; im = bpy.data.images.new(nome, w, h, alpha=k == 4); b = np.ones((h, w, 4), np.float32); b[..., :k] = np.clip(a[::-1], 0, 1); im.alpha_mode = 'CHANNEL_PACKED' if k == 4 else 'NONE'; im.pixels.foreach_set(b.ravel()); im.update(); p = os.path.join(W, nome + '.webp'); im.filepath_raw = p; im.file_format = 'WEBP'; im.save(filepath=p, quality=q); im.file_format = 'PNG'; im.save(filepath=os.path.join(W, nome + '.png')); return p
TAB = rg.random((64, 64, 64), dtype=np.float32)
def rum(x, y, z):
    x, y, z = np.broadcast_arrays(x, y, z); xi, yi, zi = np.floor(x).astype(int), np.floor(y).astype(int), np.floor(z).astype(int); fx, fy, fz = x - xi, y - yi, z - zi; fx, fy, fz = (f * f * f * (f * (f * 6 - 15) + 10) for f in (fx, fy, fz)); o = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): o = o + (fx if a else 1 - fx) * (fy if b else 1 - fy) * (fz if c else 1 - fz) * TAB[(xi + a) & 63, (yi + b) & 63, (zi + c) & 63]
    return o
def fbm(x, y, z, n=5, g=.5):
    s = 0; a = 1; t = 0
    for i in range(n): s = s + a * rum(x * 2 ** i + 7.3 * i, y * 2 ** i + 3.1 * i, z * 2 ** i + 5.7 * i); t += a; a *= g
    return s / t
cre = lambda n: 1 - np.abs(2 * n - 1)
sm = lambda a, b, v: (lambda q: q * q * (3 - 2 * q))(np.clip((v - a) / (b - a), 0, 1))
KX = np.fft.fftfreq(N)[None, :]; KY = np.fft.fftfreq(N)[:, None]
sfo = lambda a, t: np.fft.ifft2(np.fft.fft2(a) * np.exp(-2 * (np.pi * t) ** 2 * (KX ** 2 + KY ** 2))).real.astype(np.float32)
zz, xx = np.mgrid[0:N, 0:N].astype(np.float32); xx = (xx + .5) / N * 2 - 1; zz = (zz + .5) / N * 2 - 1; r0 = np.hypot(xx, zz)
X = xx + .15 * (fbm(xx * 2.3 + 3, zz * 2.3 + 7, 1.3) - .5) + .03 * (fbm(xx * 9, zz * 9 + 3, 2.3) - .5); Z = zz + .15 * (fbm(xx * 2.3 + 13, zz * 2.3 + 1, 4.3) - .5) + .03 * (fbm(xx * 9 + 6, zz * 9, 6.3) - .5); R = np.hypot(X, Z) + 1e-5; c, s = X / R, Z / R; TH = np.arctan2(Z, X)
pend = np.clip((1 - R) / (1 - RC), 0, 1); bordo = np.exp(-((R - RC) / .045) ** 2); amb = np.clip((R - RC - .015) / .16, 0, 1) * np.clip((1.02 - r0) / .22, 0, 1)
h = np.where(R > RC, pend ** 1.62, 1 - .26 * (1 - np.clip(R / RC, 0, 1) ** 2.6)); h = h + bordo * .10 * (fbm(c * 2.2 + 4, s * 2.2 + 4, 5.1, 4) - .5)
g1 = cre(fbm(c * 3.4 + 9, s * 3.4 + 9, R * 1.1 + 2, 4)); g2 = cre(fbm(c * 9 + 5, s * 9 + 5, R * 2.4 + 7, 4, .55)); h = h + amb * (.150 * (g1 - .66) * (.35 + pend) + .060 * (g2 - .62)); h = h + amb * .030 * (fbm(xx * 13, zz * 13, 3.3, 5, .55) - .5) + .012 * amb * (cre(fbm(xx * 34, zz * 34, 8.3, 3)) - .6)
strati = fbm(xx * 3, zz * 3, 9.9, 3); h = h + .0075 * amb * np.sin(h * 74 + strati * 9)
# le colate: partono dal cratere, serpeggiano, si dividono
D = np.full((N, N), 9., np.float32); LG = np.full((N, N), .02, np.float32); FL = []
for i, (a0, fine, lar) in enumerate([(.35, 1.05, 1.25), (1.75, .74, .8), (2.75, 1.05, 1.1), (4.05, .92, 1.0), (5.15, 1.05, 1.15)]): FL.append((a0, RC * .55, fine, lar, rg.random(4) * 6.28)); FL.append((a0 + .10 * (1 if i % 2 else -1), .40 + .1 * rg.random(), fine * .93, lar * .7, rg.random(4) * 6.28))
for k, (a0, ini, fine, lar, f) in enumerate(FL):
    q = R - RC; ap = 0 if k % 2 == 0 else np.clip(R - ini, 0, 1) * (1.1 if k % 4 == 1 else -1.1); a = a0 + ap * .62 + (.052 * np.sin(R * 8 + f[0]) + .026 * np.sin(R * 21 + f[1]) + .010 * np.sin(R * 47 + f[2])) * np.clip(q * 6, 0, 1) / np.maximum(R, .1); d = np.abs((TH - a + np.pi) % (2 * np.pi) - np.pi) * R; w = lar * (.0120 + .030 * np.clip(q, 0, 1) ** 1.2) * (.75 + .6 * rum(R * 11 + k * 3, 0 * R + k, 0 * R)); d = d / w + 6 * sm(ini, ini - .05, R) + 6 * sm(fine - .05, fine + .02, R); m = d < D; D = np.where(m, d, D); LG = np.where(m, w, LG)
h = h - .021 * sm(2.0, .8, D) * np.clip(LG / .02, .4, 1.6) + .010 * np.exp(-((D - 2.15) / .6) ** 2); lago = sm(RC * .74, RC * .60, R); h = np.where(lago > 0, h * (1 - lago) + lago * .76, h); h = np.clip(h, 0, 2) * np.clip((1.0 - r0) / .05, 0, 1) ** .6
# calore: 1 = lava viva; le croste scure galleggiano sopra
wa = fbm(xx * 11, zz * 11 + 5, 2.2, 3) - .5; wb = fbm(xx * 11 + 5, zz * 11, 7.2, 3) - .5; cr = fbm((xx * .8 + zz * .6) * 44 + 7 * wa, (zz * .8 - xx * .6) * 44 + 7 * wb, 1.7, 4, .55); fil = cre(fbm(xx * 21 + 3, zz * 21, 7.1, 4, .55)); cal = np.maximum(sm(1.12, .55, D) * (.42 + .75 * sm(.36, .62, cr)), lago * (.40 + .80 * sm(.40, .60, cr))); cal = np.maximum(cal, .62 * sm(.90, .985, fil) * np.exp(-np.clip(D - 1, 0, 99) / 3.4) * np.clip((r0 - RC * .5) / .1, 0, 1)); cal = np.maximum(cal, .55 * sm(.93, .99, fil) * bordo); cal *= np.clip((1.0 - r0) / .04, 0, 1); alone = np.clip(sfo(cal, 7) * .85 + sfo(cal, 24) * 1.25 + sfo(cal, 60) * .9, 0, 1)
# normali e ombre
hh = h * H; dx = np.gradient(hh, axis=1) * N / 2; dz = np.gradient(hh, axis=0) * N / 2; n = np.stack([-dx, np.ones_like(dx), -dz], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); occ = 1.; 
for t, k in ((3, 26), (9, 13), (28, 6), (70, 2.6)): occ = occ * np.clip(1 - k * np.maximum(0, sfo(hh, t) - hh), .30, 1)
luce = np.clip(1 + 9 * (hh - sfo(hh, 5)), .72, 1.35)
nn = fbm(xx * 6, zz * 6, 4.4, 5, .6); sc = fbm(xx * 24, zz * 24, 5.5, 4, .6); alb = np.array([.060, .053, .054]) + (np.array([.165, .140, .128]) - np.array([.060, .053, .054])) * (sm(.34, .70, nn) * (.45 + .9 * sc))[..., None]
oss = (sm(.30, .92, pend) * sm(.42, .66, fbm(xx * 4 + 8, zz * 4, 2.9, 5)) * .85)[..., None]; alb = alb * (1 - oss) + oss * np.array([.255, .082, .046]) * (.6 + .8 * sc)[..., None]; fas = (.35 * sm(.55, .95, np.sin(h * 74 + strati * 9)) * amb)[..., None]; alb = alb * (1 - fas) + fas * np.array([.20, .165, .15]); zol = (sm(.30, 0, np.abs(R - RC * 1.12) / .10) * sm(.50, .68, fbm(xx * 15, zz * 15, 6.6, 4)) * .8)[..., None]; alb = alb * (1 - zol) + zol * np.array([.50, .40, .13]); nero = (sm(5.2, 1.4, D) * .85)[..., None]; alb = alb * (1 - nero) + nero * np.array([.022, .019, .021]) * (.6 + 1.1 * sc)[..., None]
F = {'colore': salva(np.clip(alb * occ[..., None] * luce[..., None] * 1.55, 0, 1) ** (1 / 2.2), 'vulcano_colore', 86), 'normali': salva(n * .5 + .5, 'vulcano_normali', 90), 'calore': salva(np.stack([cal, alone, sm(.32, .68, fbm((xx * .8 + zz * .6) * 34 + 9 * wa, (zz * .8 - xx * .6) * 34 + 9 * wb, 3.9, 5, .62))], -1), 'vulcano_calore', 86)}
# fumo: quattro sbuffi in un foglio, chiaro = parte in luce; trasparenza a parte
M = 256; fy, fx = np.mgrid[0:M, 0:M].astype(np.float32); fx = (fx + .5) / M * 2 - 1; fy = (fy + .5) / M * 2 - 1; fog = np.zeros((M * 2, M * 2, 4), np.float32)
for i in range(4):
    z = 3.3 + i * 11.7; wx = fx + .55 * (fbm(fx * 1.9 + z, fy * 1.9, z, 5) - .5); wy = fy + .55 * (fbm(fx * 1.9, fy * 1.9 + z, z + 3, 5) - .5); rr = np.hypot(wx, wy); den = np.clip(1.10 - rr * 1.35 + 1.15 * (fbm(fx * 3.2 + z, fy * 3.2 + 2, z + 1, 6, .58) - .5), 0, 1); al = sm(.10, .62, den) * np.clip((1 - np.hypot(fx, fy)) / .16, 0, 1); up = np.roll(den, 9, 0); lu = np.clip(.50 + 1.5 * (den - up) + .55 * (fbm(fx * 6.4 + z, fy * 6.4, z + 5, 5, .6) - .5), 0, 1); fog[(i // 2) * M:(i // 2 + 1) * M, (i % 2) * M:(i % 2 + 1) * M] = np.stack([lu, lu, lu, al], -1)
F['fumo'] = salva(fog, 'vulcano_fumo', 82)
# la mesh: anelli fitti vicino al cratere
SP, AN = 92, 32; hl = sfo(hh, 2.2); q = np.linspace(0, 1, AN + 1)[1:]; rag = np.where(q < .26, q / .26 * RC * 1.05, RC * 1.05 + (1 - RC * 1.05) * ((q - .26) / .74) ** 1.12); V = [(0., float(hl[N // 2, N // 2]), 0.)]; U = [(.5, .5)]
for j, rr in enumerate(rag):
    for i in range(SP): a = (i + (j & 1) * .5) / SP * 2 * np.pi; x, z = rr * np.cos(a) * .998, rr * np.sin(a) * .998; V.append((x, float(hl[min(N - 1, int((z + 1) / 2 * N)), min(N - 1, int((x + 1) / 2 * N))]), z)); U.append(((x + 1) / 2, (1 - z) / 2))
T = [(0, 1 + (i + 1) % SP, 1 + i) for i in range(SP)]
for j in range(AN - 1):
    for i in range(SP): a, b = 1 + j * SP + i, 1 + j * SP + (i + 1) % SP; c_, d_ = a + SP, b + SP; T += [(a, b, c_), (b, d_, c_)] if j & 1 == 0 else [(a, d_, c_), (a, b, d_)]
V = np.array(V, np.float32); U = np.array(U, np.float32); T = np.array(T, np.uint16); e1 = V[T[:, 1]] - V[T[:, 0]]; e2 = V[T[:, 2]] - V[T[:, 0]]; g = np.cross(e1, e2)[:, 1] < 0; T[g] = T[g][:, ::-1]
me = bpy.data.meshes.new('vulcano'); me.from_pydata([(float(x), float(-z), float(y)) for x, y, z in V], [], [tuple(int(k) for k in t) for t in T]); me.update(); ob = bpy.data.objects.new('vulcano', me); bpy.context.collection.objects.link(ob); uv = me.uv_layers.new(); li = np.empty(len(me.loops), int); me.loops.foreach_get('vertex_index', li); uv.data.foreach_set('uv', U[li].ravel())
b64 = lambda a: base64.b64encode(a.tobytes()).decode(); mm = {'p': b64(np.round(V * 32000).astype('<i2')), 'u': b64(np.round(U * 65535).astype('<u2')), 'i': b64(T.astype('<u2')), 'h': float(hl.max())}
open(os.path.join(W, 'vulcano_origini.js'), 'w', encoding='utf-8', newline='\n').write('// generato in Blender (art/blender/vulcani_origini.py): non modificare a mano\nexport default { mesh: ' + json.dumps(mm) + ', foto: {' + ', '.join('"%s": "data:image/webp;base64,%s"' % (k, base64.b64encode(open(p, 'rb').read()).decode()) for k, p in F.items()) + '} };\n')
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(W, 'vulcano.blend')); print('RISULTATO', len(V), 'vertici', len(T), 'triangoli', {k: os.path.getsize(p) // 1024 for k, p in F.items()}, 'alto %.3f' % hl.max())
