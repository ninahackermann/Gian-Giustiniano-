# The night outside the windows of the villa, all around: game/foto/villa_notte.webp (2048 x 1024; across: the whole circle, up: from 14 degrees under the horizon to 76 above it).
# Two grey pictures, one above the other: the sky with the moon behind the clouds and what stands in front of it; the same clouds when lightning lights them from inside, with the trees black against them.
# The game puts them together (villa_casa.js, 'notte'), with the rain on the panes. Clouds: numbers; trees, hedges, hills: Blender.  blender --background --python notte.py -- [rays]
import bpy, numpy as np, sys, os, math
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, QUI); from kit import *
W, H, E0, E1 = 2048, 512, -14.0, 76.0; N_ = int(sys.argv[-1]) if sys.argv[-1].isdigit() else 48; r = np.random.default_rng(11); S01 = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); lerp = lambda a, b, t: a + (b - a) * t
# ---------- the clouds ----------
TAB = r.random((256, 256))
def rum(x, y): i, j = np.floor(x).astype(int), np.floor(y).astype(int); a, b = x - i, y - j; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b); q = lambda p, s: TAB[(j + s) & 255, (i + p) & 255]; return (q(0, 0) * (1 - a) + q(1, 0) * a) * (1 - b) + (q(0, 1) * (1 - a) + q(1, 1) * a) * b
def nuvole(x, y, o=7, k=.5): v, a, t = 0, 1, 0; c, s = math.cos(.6), math.sin(.6); return sum_(x, y, o, k, c, s)
def sum_(x, y, o, k, c, s):
    v, a, t = np.zeros_like(x), 1.0, 0.0
    for i in range(o): v += a * rum(x + 17.3 * i, y + 9.1 * i); t += a; a *= k; x, y = (c * x - s * y) * 2.03, (s * x + c * y) * 2.03
    return v / t
az = (np.arange(W) + .5) / W * 2 * PI - PI; el = np.radians(E1 - (np.arange(H) + .5) / H * (E1 - E0)); A, E = np.meshgrid(az, el); D = np.stack([np.sin(A) * np.cos(E), np.sin(E), -np.cos(A) * np.cos(E)], 2); q = 1.6 / (np.maximum(D[:, :, 1], 0) + .16); X, Y = D[:, :, 0] * q, D[:, :, 2] * q # a flat layer of clouds, that comes down to the horizon
wx, wy = nuvole(X * 1.1 + 5, Y * 1.1, 4) - .5, nuvole(X * 1.1, Y * 1.1 + 9, 4) - .5; n = nuvole(X * 1.5 + 2.4 * wx, Y * 1.5 + 2.4 * wy); fi = nuvole(X * 5 + 3 * wx, Y * 5 + 3 * wy, 5); d = S01(.36, .66, n + .10 * (fi - .5))
M = np.array([math.sin(-2.35) * math.cos(.62), math.sin(.62), -math.cos(-2.35) * math.cos(.62)]); c = np.clip(D @ M, -1, 1); an = np.degrees(np.arccos(c)); bagliore = np.exp(-(an / 7) ** 2) + .42 * np.exp(-(an / 24) ** 2); orlo = np.exp(-((d - .42) / .20) ** 2)
cielo = .10 + .13 * (1 - d) + .16 * fi * (.4 + .6 * d) + bagliore * (.95 * orlo + .50 * (1 - d) + .16) + S01(1.05, .75, an) * (1 - .75 * d) * 1.6; cielo *= lerp(.55, 1, S01(-2, 26, np.degrees(E)))
lampo = np.full_like(d, .10) + .30 * fi * (1 - .4 * d)
for a0, e0, g, f in ((.2, 24, 26, 1.25), (1.5, 15, 17, .8), (-1.4, 33, 20, .55)): L = np.array([math.sin(a0) * math.cos(math.radians(e0)), math.sin(math.radians(e0)), -math.cos(a0) * math.cos(math.radians(e0))]); q = np.degrees(np.arccos(np.clip(D @ L, -1, 1))); lampo += f * np.exp(-(q / g) ** 2) * (.30 + 1.0 * S01(.25, .75, n) * (.55 + .9 * fi))
# two bolts, each with its branches
def fulmine(a0, e0, a1, e1, seme, w=1.0, liv=0):
    g = np.random.default_rng(seme); P = [np.array((a0, e0), float), np.array((a1, e1), float)]
    for k in range(6): Q = [P[0]]; [Q.extend([(p + q) / 2 + g.normal(0, 1, 2) * (.17, .10) * np.linalg.norm(q - p), q]) for p, q in zip(P, P[1:])]; P = Q
    P = np.array(P); K = np.zeros((H, W)); x, y = (np.degrees(A)), np.degrees(E)
    for p, q in zip(P, P[1:]):
        x0, x1, y0, y1 = min(p[0], q[0]) - 3, max(p[0], q[0]) + 3, min(p[1], q[1]) - 3, max(p[1], q[1]) + 3; j = np.where((np.degrees(el) > y0) & (np.degrees(el) < y1))[0]; i = np.where((np.degrees(az) > x0) & (np.degrees(az) < x1))[0]
        if not len(i) or not len(j): continue
        s = np.ix_(j, i); v = q - p; t = np.clip(((x[s] - p[0]) * v[0] + (y[s] - p[1]) * v[1]) / max(1e-9, v @ v), 0, 1); e = np.hypot(x[s] - p[0] - t * v[0], y[s] - p[1] - t * v[1]); K[s] = np.maximum(K[s], w * (1.5 * np.exp(-(e / .13) ** 2) + .42 * np.exp(-e / .75)))
    if liv < 2: [np.maximum(K, fulmine(*P[i], P[i][0] + g.normal(0, 9), P[i][1] - g.uniform(6, 16), seme * 7 + i, w * .5, liv + 1), out=K) for i in g.choice(np.arange(10, len(P) - 8), 3, replace=False)]
    return K
lampo = np.maximum(lampo, fulmine(14, 44, 27, 1, 5)); lampo = np.maximum(lampo, fulmine(92, 30, 80, 0, 8, .8))
# ---------- what stands in the garden, in real metres (the eyes are 5 metres up, at a window) ----------
V, F, o = [], [], 0
def metti(R):
    global o
    for p in R: f = p.f if p.f.shape[1] == 3 else np.concatenate([p.f[:, [0, 1, 2]], p.f[:, [0, 2, 3]]]); V.append(p.v); F.append(f + o); o += len(p.v)
suolo = lambda x, z: 1.2 * (rum(np.array([x * .03 + 40]), np.array([z * .03 + 40]))[0] - .5) - 5.0
def ramo(p, v, l, s, k, g): # a bare tree, from the trunk to the twigs
    P = [p]; w = v.copy()
    for i in range(5): w = w + g.normal(0, .17, 3) + (0, .05, 0); w /= np.linalg.norm(w); P.append(P[-1] + w * l / 5)
    metti(tubo(P, np.linspace(s, s * .62, 6), 6 if k > 3 else 4, 'opaco', tappi=False))
    if k:
        for i in range(3 if k > 4 or g.random() < .45 else 2): t = g.normal(0, 1, 3); t -= w * (t @ w); t /= np.linalg.norm(t); a = g.uniform(.35, .85); q = w * math.cos(a) + t * math.sin(a); q[1] += .10; ramo(P[-1] if i else P[-2 + (g.random() < .5)], q / np.linalg.norm(q), l * g.uniform(.62, .84), s * .60, k - 1, g)
def cipresso(x, z, h, g):
    n, m = 44, 60; t = np.linspace(0, 1, m + 1); a = np.linspace(0, 2 * PI, n + 1); R = h * .105 * np.sin(PI * np.clip(t * .97 + .03, 0, 1) ** .62) ** .8 + .02; s = g.uniform(0, 99); K = np.array([[R[j] * (.72 + .62 * rum(np.array([math.cos(b) * 3.1 + s]), np.array([math.sin(b) * 3.1 + t[j] * 26]))[0] * (1 + .3 * math.sin(j * 2.4 + b * 5))) for b in a] for j in range(m + 1)]); y = suolo(x, z); P = np.stack([x + K * np.sin(a)[None], y + (t * h)[:, None] + .35 * (K / np.maximum(R[:, None], .01) - 1), z + K * np.cos(a)[None]], 2); metti(pelle(P, 'opaco'))
def cespuglio(x, z, R, g, sy=.8):
    for i in range(7): b = g.uniform(0, 2 * PI); q = g.uniform(0, .7) * R; k = R * g.uniform(.45, .8); S_ = sfera(k, 16, 12, 'opaco', sy=sy); [setattr(p, 'v', p.v * (1 + .5 * (rum(p.v[:, 0] * 3.1 / k * 2 + i, p.v[:, 1] * 3.3 / k * 2 + p.v[:, 2] * 2.7)[:, None] - .5))) for p in S_]; metti(S_.t(T(x + math.cos(b) * q, suolo(x, z) + k * .5, z + math.sin(b) * q)))
for i, (a, R, h) in enumerate([(-2.75, 17, 9), (-1.95, 22, 11), (-1.2, 15, 8), (-.62, 26, 12), (.05, 19, 10), (.75, 24, 12), (1.38, 16, 8.5), (2.1, 21, 10.5), (2.72, 18, 9.5)]): g = np.random.default_rng(100 + i); x, z = R * math.sin(a), -R * math.cos(a); ramo(np.array([x, suolo(x, z) - .2, z]), np.array([g.normal(0, .12), 1, g.normal(0, .12)]), h * .30, h * .034, 6, g)
for i in range(26): a = -PI + 2 * PI * (i + r.uniform(-.3, .3)) / 26; R = r.uniform(24, 46); cipresso(R * math.sin(a), -R * math.cos(a), r.uniform(9, 16), r)
for i in range(60): a = -PI + 2 * PI * (i + r.uniform(-.4, .4)) / 60; R = r.uniform(11, 24); cespuglio(R * math.sin(a), -R * math.cos(a), r.uniform(.9, 2.2), r)
for i in range(420): a = r.uniform(-PI, PI); R = r.uniform(90, 190); h = r.uniform(9, 22); x, z = R * math.sin(a), -R * math.cos(a); metti(tornio([(h * .17 * (1 - k / 7) * (1 if j else .55) + .02, h * (k + (0 if j else .75)) / 7.6) for k in range(7) for j in (1, 0)], 9, 'opaco', ang=180).t(T(x, -7, z))) # the wood far away
{ metti(pelle(np.array([[(R * math.sin(a), y0 + (hh * (.35 + .9 * rum(np.array([math.cos(a) * 2.2 + k * 7 + 30]), np.array([math.sin(a) * 2.2 + 30]))[0] + .10 * rum(np.array([math.cos(a) * 14 + 60]), np.array([math.sin(a) * 14 + 60]))[0]) if y0 < 0 and j else 0), -R * math.cos(a)) for a in np.linspace(PI, -PI, 361)] for j, y0 in enumerate((-30, -14))]), 'opaco')) for k, (R, hh) in enumerate(((320, 42), (600, 105)))}
t = np.linspace(-1, 1, 49) * 200; P = np.array([[(x, suolo(x, z), z) for x in t] for z in t[::-1]]); metti(pelle(P, 'opaco')); print('giardino:', o, 'punti')
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.samples = N_; cy.max_bounces = 2; cy.use_denoising = False; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True; bg = sc.world.node_tree.nodes['Background']
me = bpy.data.meshes.new('g'); v = np.concatenate(V); me.from_pydata(np.stack([v[:, 0], -v[:, 2], v[:, 1]], 1).tolist(), [], np.concatenate(F).tolist()); m = bpy.data.materials.new('m'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.5, .5, .5, 1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .75; me.materials.append(m); sc.collection.objects.link(bpy.data.objects.new('g', me))
bg.inputs[0].default_value = (1, 1, 1, 1); bg.inputs[1].default_value = .016; from mathutils import Vector
s = bpy.data.lights.new('luna', 'SUN'); s.energy = .26; s.angle = .05; l = bpy.data.objects.new('luna', s); sc.collection.objects.link(l); l.rotation_mode = 'QUATERNION'; l.rotation_quaternion = Vector((-M[0], M[2], -M[1])).to_track_quat('-Z', 'Y')
c = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', c); sc.collection.objects.link(cam); sc.camera = cam; c.type = 'PANO'; c.panorama_type = 'EQUIRECTANGULAR'; c.latitude_min, c.latitude_max, c.longitude_min, c.longitude_max = math.radians(E0), math.radians(E1), -PI, PI; cam.rotation_euler = (PI / 2, 0, 0)
f = os.path.join(os.environ.get('VILLA_TMP', '/tmp'), 'notte.exr'); sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, H, 100; sc.render.image_settings.file_format = 'OPEN_EXR'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.filepath = f; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(f); a = np.empty(W * H * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(H, W, 4)[::-1]
B = np.clip(a[:, :, 3], 0, 1); alb = a[:, :, :3].mean(2); K = [cielo * (1 - B) + alb, lampo * (1 - B) + alb * .8]; print('alberi: media della luce', alb[B > .5].mean().round(3), 'cielo', cielo.mean().round(3), 'lampo', lampo.mean().round(3))
O = np.ones((2 * H, W, 4), np.float32); O[:, :, :3] = np.clip(np.sqrt(np.clip(np.concatenate(K) / 1.8, 0, 1)) + (r.random((2 * H, W)) - .5) / 255, 0, 1)[..., None]
g = bpy.data.images.new('notte', W, 2 * H, alpha=False); g.pixels.foreach_set(O[::-1].ravel()); g.file_format = 'WEBP'; u = RADICE + '/game/foto/villa_notte.webp'; g.save(filepath=u, quality=84); print('scritto', u, os.path.getsize(u) // 1024, 'KB')
