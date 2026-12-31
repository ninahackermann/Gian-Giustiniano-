# What is painted on the asphalt of the town, and its iron: arrows for the three lanes, their numbers, the cockatiel (cut out like a stencil, from the true model), a round cover, a drain, the word NIDO.
# All in one sheet of 1024 dots, 100 to a metre, seen from above with the way of the race upwards. Red: how much paint; green: how much iron; blue: how light the iron is (around .5), or how new the asphalt round it.
#   blender --background --python segni.py -- <calopsite_vere.blend> <folder>      writes manto_segni.webp and segni.jpg to look at
import bpy, sys, os, math, numpy as np, OpenImageIO as oiio
ARG = sys.argv[sys.argv.index('--') + 1:]; OUT = ARG[1]; N = 1024; K = 3; PPM = 100.; f4 = np.float32
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
# ---------- the shadow of a cockatiel seen from the side ----------
bpy.ops.wm.open_mainfile(filepath=ARG[0]); sc = bpy.context.scene; bianco = bpy.data.materials.new('b'); bianco.use_nodes = True; t = bianco.node_tree; t.nodes.clear(); e = t.nodes.new('ShaderNodeEmission'); o_ = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0], o_.inputs[0])
tieni = [o for o in bpy.data.objects if o.type == 'MESH' and any(c.name == 'calopsita_alta' for c in o.users_collection)]
for o in list(bpy.data.objects):
    if o not in tieni: bpy.data.objects.remove(o)
bpy.context.view_layer.update(); P = np.concatenate([np.array([o.matrix_world @ v.co for v in o.data.vertices]) for o in tieni]); a, b = P.min(0), P.max(0); print('RIS', a.round(3), b.round(3)); OC = [o.matrix_world @ (sum((v.co for v in o.data.vertices), start=o.data.vertices[0].co * 0) / len(o.data.vertices)) for o in tieni if o.name.startswith('occhio')][0]
for o in tieni: o.hide_render = False; o.data.materials.clear(); o.data.materials.append(bianco)
for c in bpy.data.collections: c.hide_render = False
for l in sc.view_layers[0].layer_collection.children: l.exclude = False; l.hide_viewport = False
c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; L = max(b[1] - a[1], b[2] - a[2]) * 1.10; c.ortho_scale = L; k = bpy.data.objects.new('c', c); CY, CZ = (a[1] + b[1]) / 2, (a[2] + b[2]) / 2; k.location = (a[0] + 3, CY, CZ); k.rotation_euler = (math.pi / 2, 0, math.pi / 2); sc.collection.objects.link(k); sc.camera = k
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; next(q for q in w.node_tree.nodes if q.type == 'BACKGROUND').inputs[1].default_value = 0
sc.render.engine = 'CYCLES'; sc.cycles.samples = 16; sc.cycles.use_denoising = False; sc.view_settings.view_transform = 'Raw'; sc.render.resolution_x = sc.render.resolution_y = 1200; sc.render.resolution_percentage = 100; sc.render.film_transparent = False; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = os.path.join(OUT, 'sagoma.png'); bpy.ops.render.render(write_still=True)
g = oiio.ImageBuf(os.path.join(OUT, 'sagoma.png')).get_pixels(oiio.FLOAT)[..., 0]; r, cc = np.where(g > .5); print('RIS sagoma', r.min(), r.max(), cc.min(), cc.max()); riga = lambda z: (CZ - z) / L * 1200 + 600; colo = lambda y: (y - CY) / L * 1200 + 600; r0, r1 = r.min(), int(riga(OC[2] - .112)); T_ = g[r0:r1]; cc = np.where(T_ > .5)[1]; c0 = cc.min(); SAG = T_[:, c0:cc.max() + 1]; OCC = ((colo(OC[1]) - c0) / SAG.shape[1], (riga(OC[2]) - r0) / SAG.shape[0]); UN = 1200 / L; print('RIS busto', SAG.shape, 'occhio', np.round(OCC, 3)) # the head, the crest and the neck
def sagoma(X, Y, w, h): # the shadow stretched to w by h, its middle at 0
    n, m = SAG.shape; x = (X / w + .5) * (m - 1); y = (.5 - Y / h) * (n - 1); v = (x >= 0) & (x <= m - 1) & (y >= 0) & (y <= n - 1); i, j = np.clip(y, 0, n - 2).astype(int), np.clip(x, 0, m - 2).astype(int); p, q = np.clip(y - i, 0, 1), np.clip(x - j, 0, 1); return np.where(v, (SAG[i, j] * (1 - q) + SAG[i, j + 1] * q) * (1 - p) + (SAG[i + 1, j] * (1 - q) + SAG[i + 1, j + 1] * q) * p, 0)
# ---------- the shapes ----------
FO = np.zeros((N, N, 3), f4); FO[..., 2] = .5
def cella(x0, y0, w, h, m=None): m = m or PPM; q = (np.arange(w * K) + .5) / K / m - w / m / 2; p = h / m / 2 - (np.arange(h * K) + .5) / K / m; X, Y = np.meshgrid(q, p); return X, Y # metres from the middle, x to the right, y forward
def metti(x0, y0, A, canale=0): h, w = A.shape; A = A.reshape(h // K, K, w // K, K).mean((1, 3)); FO[y0:y0 + h // K, x0:x0 + w // K, canale] = A
def tratto(X, Y, P, r): # a brush of half width r along the points P
    d = np.full(X.shape, 9.)
    for (x0, y0), (x1, y1) in zip(P[:-1], P[1:]): ex, ey = x1 - x0, y1 - y0; t = np.clip(((X - x0) * ex + (Y - y0) * ey) / max(ex * ex + ey * ey, 1e-9), 0, 1); d = np.minimum(d, np.hypot(X - x0 - t * ex, Y - y0 - t * ey))
    return d < r
def poligono(X, Y, P): v = np.ones(X.shape, bool); n = len(P); s = np.sign(sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n))); [v.__iand__(s * ((P[(i + 1) % n][0] - P[i][0]) * (Y - P[i][1]) - (P[(i + 1) % n][1] - P[i][1]) * (X - P[i][0])) >= 0) for i in range(n)]; return v # convex
arco = lambda cx, cy, rx, ry, a0, a1, n=24: [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
largo = lambda X, k: X * k # (letters on a road are drawn long: the brush is squeezed with them)
def freccia(X, Y, ramo): # straight on, and with a branch to one side (-1 left, 1 right)
    v = (abs(X) < .17) & (Y > -2.8) & (Y < 1.2); v |= poligono(X, Y, [(-.62, .95), (.62, .95), (0, 2.8)])
    if ramo: x = X * ramo; v |= tratto(x, Y * .55, [(0, -1.25), (.10, -.80), (.34, -.52), (.62, -.44)], .165) & (x > -.05); v |= poligono(x, Y, [(.55, -1.55), (.55, -.05), (.98, -.80)])
    return v
for i, ramo in enumerate((-1, 0, 1)): X, Y = cella(0, 0, 200, 600); metti(i * 200, 0, freccia(X, Y, ramo).astype(f4))
CIFRE = [[[(-.30, .62), (.08, 1.0), (.08, -1.0)], [(-.30, -1.0), (.44, -1.0)]], [arco(0, .50, .40, .50, 165, -28) + [(-.42, -1.0), (.44, -1.0)]], [arco(0, .52, .38, .48, 150, -82) + [(-.02, .04)], arco(0, -.46, .42, .54, 86, -150)]]
for i, L in enumerate(CIFRE): X, Y = cella(0, 0, 140, 400); v = np.zeros(X.shape, bool); [v.__ior__(tratto(X, Y / 1.78, P, .125)) for P in L]; metti(600 + i * 140, 0, v.astype(f4))
# the cockatiel: whole, with a hole for the cheek and thin bridges like those of a stencil
X, Y = cella(0, 0, 260, 400); hS, wS = 3.8, 2.44
def nel(x, y): return ((x - .5) * wS, (.5 - y) * hS) # a point of the picture, from its corner
FO_CAL = (600, 400, 260, 400)
# the cover: iron, a ring of studs, the cockatiel in the middle; round it the asphalt has been cut and laid again
w = 164; X, Y = cella(0, 0, w, w, w / 1.40); R = np.hypot(X, Y); T = np.arctan2(Y, X); H = np.zeros(X.shape); H += .012 * sm(.585, .570, R) * sm(.500, .512, R); H -= .030 * sm(.500, .494, R) * sm(.476, .484, R)
for r0, r1, k in ((.375, .455, 40), (.300, .352, 30)): H += .010 * sm(r0, r0 + .010, R) * sm(r1, r1 - .010, R) * sm(.18, .30, abs(np.sin(T * k / 2)))
H += .009 * sm(.292, .284, R) * sm(.262, .270, R); H += .011 * (sagoma(X, Y, .34, .34 * SAG.shape[0] / SAG.shape[1]) > .5); FE = (R < .585).astype(f4)
from numpy.fft import rfft2, irfft2, fftfreq, rfftfreq
def sfoca(a, s): h_, w_ = a.shape; q = np.exp(-2 * (math.pi * s) ** 2 * (fftfreq(h_)[:, None] ** 2 + rfftfreq(w_)[None] ** 2)); return irfft2(rfft2(a) * q, s=a.shape)
def luce(H, m): gy, gx = np.gradient(H, 1 / m / K); return np.clip(.46 + .30 * (gx * .5 + gy * .9) + 9. * (H - sfoca(H, 9)), .04, 1) # lit from ahead and from the left
def ferro(x0, y0, H, FE, m, nuovo): h_, w_ = H.shape; metti(x0, y0, FE, 1); metti(x0, y0, np.where(FE > .5, luce(H, m), np.where(nuovo, .30, .5)).astype(f4), 2)
ferro(860, 400, H, FE, w / 1.40, np.maximum(abs(X), abs(Y)) < .67)
# the drain at the edge of the road
X, Y = cella(0, 0, 104, 220, 130.); q = np.maximum(abs(X) / .32, abs(Y) / .72); FE = (q < 1).astype(f4); H = .012 * (q < 1); buca = (abs(X) < .23) & (abs(abs(X) - .115) < .085) & (abs((Y + 5.04) % .112 - .056) < .030) & (abs(Y) < .62); H = np.where(sfoca(buca.astype(float), 1.5) > .5, -.035, H); ferro(860, 564, H, FE, 130., np.maximum(abs(X) - .32, abs(Y) - .72) < .06)
# NIDO, and an arrow
X, Y = cella(0, 0, 600, 424); v = np.zeros(X.shape, bool); a = .90; b_ = 1.0; y = (Y - .02) / 1.86
LET = {0: [[(-.42, -b_), (-.42, b_), (.42, -b_), (.42, b_)]], 1: [[(0, -b_), (0, b_)]], 2: [[(-.40, -b_), (-.40, b_), (-.05, b_)] + arco(-.05, .30, .47, .70, 90, 0, 12) + arco(-.05, -.30, .47, .70, 0, -90, 12) + [(-.40, -b_)]], 3: [arco(0, .30, .46, .70, 0, 180, 24) + arco(0, -.30, .46, .70, 180, 360, 24) + [(.46, .30)]]}
for i, x0 in enumerate((-2.18, -1.18, -.22, 1.02)): [v.__ior__(tratto(X - x0, y, P, .125)) for P in LET[i]]
v |= (abs(X - 2.34) < .15) & (Y > -1.95) & (Y < .45); v |= poligono(X - 2.34, Y, [(-.50, .30), (.50, .30), (0, 1.98)]); metti(0, 600, v.astype(f4))
# ---------- the cheek and the eye of the cockatiel are holes in the paint ----------
x0, y0, w, h = FO_CAL; X, Y = cella(0, 0, w, h); V = sagoma(X, Y, wS, hS) > .5
V &= Y > -hS / 2 + .62 * (X / (wS / 2)) ** 2 # the neck ends in a curve, like the head on a coin
ox, oy = nel(*OCC); kx, ky = wS / SAG.shape[1] * UN, hS / SAG.shape[0] * UN; V &= ~(np.hypot((X - ox) / kx, (Y - oy) / ky) < .0088); gx, gy = ox + .020 * kx, oy - .024 * ky; V &= ~((np.hypot((X - gx) / kx, (Y - gy) / ky) < .0175) & (np.hypot((X - gx) / kx, (Y - gy) / ky) > .0135)) # the eye, and the ring of the cheek
metti(x0, y0, V.astype(f4)) # (the picture looks the way the model does: beak to the left)
A = np.clip(FO, 0, 1); b = oiio.ImageBuf(oiio.ImageSpec(N, N, 3, oiio.UINT8)); b.set_pixels(oiio.ROI(0, N, 0, N, 0, 1, 0, 3), np.ascontiguousarray(A)); b.specmod().attribute('Compression', 'webp:88'); p = os.path.join(OUT, 'manto_segni.webp'); b.write(p); b.specmod().attribute('Compression', 'jpeg:92'); b.write(os.path.join(OUT, 'segni.jpg')); print('RIS scritto', os.path.getsize(p))
