"""Isola dei Pulli: la pista e il suo mondo, design originale.
blender --background --python ambiente.py -- file.blend cartella_render [bozza]"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comune import *
import numpy as np
OUT, RD = sys.argv[sys.argv.index('--') + 1:][:2]
start(); S = bpy.context.scene; rnd = random.Random(12); SS = (-1, 1)
M = lambda n, c, r=0.45, k=0.25, **q: mat(n, c, r, k, **q)
white, cream, red = M('bianco', '#fffdf5', 0.3, 0.6), M('crema', '#fff1cf'), M('rosso', '#ff3b4e', 0.3, 0.7)
yellow, orange, teal, blue, pink = M('giallo', '#ffcf24', 0.3, 0.7), M('arancio', '#ff8a24', 0.3, 0.7), M('turchese', '#1fd0c2', 0.3, 0.7), M('blu', '#2f7bff', 0.3, 0.7), M('rosa', '#ff86b4', 0.3, 0.7)
wood, trunk, dark = M('legno', '#b9743a'), M('tronco', '#a8693a'), M('scuro', '#2a2536', 0.3, 0.6); leafA, leafB, leafC = M('foglia_a', '#35c25a', 0.45, 0.35), M('foglia_b', '#7edb3f', 0.45, 0.35), M('foglia_c', '#159a5c', 0.45, 0.35)
COLS = {}
def coll(n):
    if n not in COLS: COLS[n] = bpy.data.collections.new(n); ROOT.children.link(COLS[n])
    return COLS[n]
ROOT = bpy.data.collections.new('Isola_dei_Pulli'); S.collection.children.link(ROOT)
def join(name, objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1: bpy.ops.object.join()
    o = objs[0]; o.name = o.data.name = name; S.collection.objects.unlink(o); return o.data
def put(me, x, z, s=1.0, rot=0.0, y=None, c='Vegetazione', tilt=0.0):
    o = bpy.data.objects.new(me.name, me); coll(c).objects.link(o); o.location = G((x, height(x, z) if y is None else y, z)); o.scale = (s,) * 3 if not isinstance(s, tuple) else s; o.rotation_euler = (tilt, 0, rot); return o
def move(o, c): S.collection.objects.unlink(o); coll(c).objects.link(o); return o
def rbox(c, s, b, m, top=1.0, seg=4, ry=0.0):
    """scatola con spigoli tondi; top < 1 restringe la cima"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); R = Matrix.Rotation(ry, 3, 'Z')
    for v in bm.verts: k = top if v.co.z > 0 else 1; v.co = Vector((v.co.x * s[0] * k, v.co.y * s[2] * k, v.co.z * s[1]))
    bmesh.ops.bevel(bm, geom=list(bm.edges) + list(bm.verts), offset=b, segments=seg, profile=0.5, affect='EDGES'); me = bpy.data.meshes.new('b')
    for v in bm.verts: v.co = R @ v.co + G(c)
    bm.to_mesh(me); bm.free(); me.shade_smooth(); me.materials.append(m); o = bpy.data.objects.new('b', me); S.collection.objects.link(o); return o

# ------------------------------------------------------------ tracciato
PT = [(0, -18, 1.3), (0, 2, 1.3), (0, 22, 1.3), (12, 38, 1.3), (34, 42, 1.3), (52, 28, 1.6), (50, 6, 1.8), (35, -8, 2.2), (34, -28, 3.4), (46, -46, 5.2), (32, -62, 6.4), (8, -60, 6.2), (-14, -66, 5.4), (-38, -58, 4.6), (-48, -36, 3.4), (-37, -16, 2.2), (-45, 4, 1.6), (-36, 22, 1.3), (-18, 16, 1.3), (-15, -8, 1.3), (-14, -30, 1.3), (-3, -36, 1.3)]
n = len(PT); fine = []
for i in range(n):
    a, b, c, d = (V(PT[(i + k) % n][0], PT[(i + k) % n][2], PT[(i + k) % n][1]) for k in (-1, 0, 1, 2))
    for j in range(60): t = j / 60; fine.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
cum = [0]
for a, b in zip(fine, fine[1:] + fine[:1]): cum.append(cum[-1] + (b - a).length)
LEN = cum[-1]; NS = int(LEN); PATH = []; k = 0
for i in range(NS):
    s = i * LEN / NS
    while cum[k + 1] < s: k += 1
    PATH.append(fine[k].lerp(fine[(k + 1) % len(fine)], (s - cum[k]) / (cum[k + 1] - cum[k])))
TAN = [(PATH[(i + 1) % NS] - PATH[i - 1]).normalized() for i in range(NS)]; LEFT = [V(t.z, 0, -t.x).normalized() for t in TAN]   # sinistra guardando avanti
CURV = [TAN[(i + 4) % NS].cross(TAN[i - 4]).y for i in range(NS)]; HW = 4.6
at = lambda i, u, h=0.0: PATH[i % NS] + LEFT[i % NS] * u + V(0, h, 0)
PA = np.array([[p.x, p.z] for p in PATH]); PH = np.array([p.y for p in PATH])

# ------------------------------------------------------------ terreno
BLOB = [(21, 13, 36, 2.3), (-66, -14, 20, 3.4), (12, -30, 20, 3.6), (-8, -104, 46, 30), (76, 22, 17, 4.0), (-24, 44, 20, 1.5), (72, -70, 30, 13), (-72, -76, 30, 12), (28, 60, 17, 1.4), (-30, -34, 12, 3.0), (-60, 34, 16, 1.6), (30, -92, 30, 17)]
def field(X, Z):
    X = np.asarray(X, float); Z = np.asarray(Z, float); sh = X.shape; P = np.stack([X.ravel(), Z.ravel()], 1); D = np.empty(len(P)); H = np.empty(len(P))
    for q in range(0, len(P), 20000):
        d2 = ((P[q:q + 20000, None] - PA[None]) ** 2).sum(2); j = d2.argmin(1); D[q:q + 20000] = np.sqrt(d2.min(1)); w = np.exp(-(d2 - d2.min(1)[:, None]) / 14); H[q:q + 20000] = (w * PH).sum(1) / w.sum(1)
    D = D.reshape(sh); H = H.reshape(sh); sm = lambda t: (lambda c: c * c * (3 - 2 * c))(np.clip(t, 0, 1)); wob = 1.6 * np.sin(X * 0.21 + 1) * np.cos(Z * 0.17) + 0.9 * np.sin(X * 0.43 - Z * 0.37)
    land = -3.2 + (H + 3.1) * sm((17 + wob - D) / 10); blob = np.full(sh, -3.2)
    for x, z, r, h in BLOB: t = sm(1.25 * (1 - np.hypot(X - x, Z - z) / (r + wob))); blob = np.maximum(blob, -3.2 + (h + 3.2) * t + (0.9 * np.sin(X * 0.3) * np.cos(Z * 0.27) * t if h > 9 else 0))
    y = np.logaddexp(land * 2.2, blob * 2.2) / 2.2; f = sm((D - 6.6) / 5); return (H - 0.16) * (1 - f) + y * f, D
def height(x, z): return float(field([x], [z])[0][0])
gx = np.linspace(-108, 108, 217); gz = np.linspace(-150, 84, 235); X, Z = np.meshgrid(gx, gz); Y, D = field(X, Z)
pts = [V(x, y, z) for x, y, z in zip(X.ravel(), Y.ravel(), Z.ravel())]; W = len(gx)
faces = [(j * W + i, j * W + i + 1, (j + 1) * W + i + 1, (j + 1) * W + i) for j in range(len(gz) - 1) for i in range(W - 1) if Y[j:j + 2, i:i + 2].max() > -2.9]
ground = move(mesh('terreno', pts, faces, mat('terreno', '#ffffff', 0.62, 0.12, vc=True)), 'Terreno'); bm = bmesh.new(); bm.from_mesh(ground.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bmesh.ops.reverse_faces(bm, faces=bm.faces); bm.normal_update(); bm.to_mesh(ground.data); bm.free()
gA, gB, gC, sA, sB, rock, dirt = (hexc(h) for h in ('#58cf3f', '#7fe04a', '#2fae4c', '#ffe3a0', '#f2c878', '#e79a5c', '#ffd98c')); co = np.array([v.co[:] for v in ground.data.vertices]); nz = np.array([v.normal.z for v in ground.data.vertices]); _, dd = field(co[:, 0], -co[:, 1]); ca = ground.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
for i, (x, y, h) in enumerate(co):
    q = 0.5 + 0.5 * math.sin(x * 0.16 + 1.5 * math.sin(y * 0.09)) * math.cos(y * 0.13); g = mix(mix(gA, gB, q), gC, smooth((h - 9) / 14)); g = mix(rock, g, smooth((nz[i] - 0.62) / 0.16)); c = mix(mix(sB, sA, smooth((h + 0.5) / 0.7)), g, smooth((h - 0.75 - 0.2 * math.sin(x * 0.5 + y * 0.4)) / 0.35)); c = mix(dirt, c, smooth((dd[i] - 5.7) / 0.9)); ca.data[i].color = (*c, 1)

# ------------------------------------------------------------ mare
sx = np.linspace(-150, 150, 241); sz = np.linspace(-190, 130, 257); X2, Z2 = np.meshgrid(sx, sz); Y2, _ = field(X2, Z2); W2 = len(sx)
sea = move(mesh('mare', [V(x, 0.05 * math.sin(x * 0.5 + z * 0.23) + 0.05 * math.sin(z * 0.61 - x * 0.2), z) for x, z in zip(X2.ravel(), Z2.ravel())], [(j * W2 + i, j * W2 + i + 1, (j + 1) * W2 + i + 1, (j + 1) * W2 + i) for j in range(len(sz) - 1) for i in range(W2 - 1) if Y2[j:j + 2, i:i + 2].min() < 0.4], mat('acqua', '#ffffff', 0.08, 0.6, vc=True)), 'Mare')
bm = bmesh.new(); bm.from_mesh(sea.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bmesh.ops.reverse_faces(bm, faces=bm.faces); bm.normal_update(); bm.to_mesh(sea.data); bm.free()
sc = np.array([v.co[:] for v in sea.data.vertices]); sy, _ = field(sc[:, 0], -sc[:, 1]); ca = sea.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); w0, w1, w2, w3 = (hexc(h) for h in ('#d6fff4', '#4fe6dc', '#16b4e0', '#0a7fd0'))
for i, h in enumerate(sy): far = smooth((math.hypot(sc[i][0], sc[i][1] - 30) - 95) / 50); c = mix(mix(w0, w1, smooth((-0.15 - h) / 0.55)), w2, smooth((-0.9 - h) / 2.2)); ca.data[i].color = (*mix(c, w3, far), 1)
o = move(lathe('mare_aperto', [(0.001, -0.12), (150, -0.12), (900, -0.12)], M('acqua_fonda', '#0a7fd0', 0.1, 0.6), (0, 0, -30), n=48, soft=0), 'Mare')

# ------------------------------------------------------------ pista
def ribbon(name, us, hs, mats, pick=None, i0=0, i1=None, c='Pista'):
    i1 = NS if i1 is None else i1; closed = i1 - i0 >= NS; R = [[at(i, u, h) for u, h in zip(us, hs)] for i in range(i0, i1 + 1)]; k = len(us)
    o = mesh(name, [p for r in R for p in r], [(a * k + j, a * k + j + 1, (a + 1) * k + j + 1, (a + 1) * k + j) for a in range(len(R) - 1) for j in range(k - 1)])
    for m in mats: o.data.materials.append(m)
    if pick:
        ce = [p.center for p in o.data.polygons]
        for a, p in enumerate(o.data.polygons): p.material_index = pick(a // (k - 1), a % (k - 1)) if len(o.data.polygons) == (len(R) - 1) * (k - 1) else 0
    if sum(p.normal.z for p in o.data.polygons) < 0: o.data.flip_normals()
    return move(o, c)
asph = M('asfalto', '#6f7690', 0.5, 0.25); asp2 = M('asfalto_chiaro', '#7a82a0', 0.5, 0.25)
ribbon('asfalto', [-HW, -3, -1.5, 0, 1.5, 3, HW], [0.0] * 7, [asph, asp2], lambda a, j: (a // 6) % 2)
for s in SS: ribbon('linea_bordo', [s * (HW - 0.42), s * (HW - 0.18)], [0.02, 0.02], [white]); ribbon('cordolo', [s * HW, s * (HW + 0.12), s * (HW + 0.5), s * (HW + 0.88), s * (HW + 1.0)], [-0.02, 0.11, 0.16, 0.11, -0.12], [red, white], lambda a, j: (a // 2) % 2)
for i in range(6, NS - 4, 8): ribbon('tratteggio', [-0.13, 0.13], [0.02, 0.02], [white], None, i, i + 3)
i_s = min(range(NS), key=lambda i: (PATH[i] - V(0, 1.3, 6)).length)
nx = 12; o = mesh('traguardo', [at(i_s, -4 + 8 * a / nx, 0.03) + TAN[i_s] * (b * 0.667) for b in range(4) for a in range(nx + 1)], [(b * (nx + 1) + a, b * (nx + 1) + a + 1, (b + 1) * (nx + 1) + a + 1, (b + 1) * (nx + 1) + a) for b in range(3) for a in range(nx)]); o.data.materials.append(white); o.data.materials.append(dark)
for a, p in enumerate(o.data.polygons): p.material_index = (a // nx + a % nx) % 2
move(o, 'Pista')
for q in range(6):   # griglia di partenza
    i = i_s - 5 - 5 * (q // 2) - (2 if q % 2 else 0); u = -2 if q % 2 else 2
    for a, b, c, d in ((-1.35, 1.35, 0, 0.18), (-1.35, -1.17, -1.4, 0.18), (1.17, 1.35, -1.4, 0.18)): move(mesh('griglia', [at(i, u + x, 0.025) + TAN[i % NS] * y for x, y in ((a, c), (b, c), (b, d), (a, d))], [(0, 1, 2, 3)], white), 'Pista')
glow, padm = M('freccia_turbo', '#ffe14a', 0.2, 0.8, emit=0.9), M('pedana_turbo', '#ff7a1c', 0.2, 0.9)
for f in (0.17, 0.40, 0.66, 0.84):
    i = int(NS * f); u = 1.6 if CURV[i] > 0 else -1.6; ribbon('pedana_turbo', [u - 1.5, u - 1.4, u + 1.4, u + 1.5], [0.02, 0.07, 0.07, 0.02], [padm], None, i, i + 5)
    for q in range(3): b = at(i + 1, u, 0.085) + TAN[i] * (q * 1.35 - 0.6); L_, T_ = LEFT[i], TAN[i]; move(mesh('freccia_turbo', [b - L_ * 1.1, b + T_ * 0.75, b + L_ * 1.1, b + L_ * 1.1 + T_ * 0.45, b + T_ * 1.2, b - L_ * 1.1 + T_ * 0.45], [(0, 1, 4, 5), (1, 2, 3, 4)], glow), 'Pista')
bar = [join('barriera_' + nme, [rbox((0, 0.42, 0), (1.9, 0.84, 0.62), 0.24, m), rbox((0, 0.44, 0), (1.95, 0.24, 0.66), 0.09, white)]) for nme, m in (('rossa', red), ('gialla', yellow), ('blu', blue))]
arrow = join('cartello_curva', [rbox((0, 1.35, 0), (2.4, 1.2, 0.2), 0.09, yellow), rbox((0, 1.35, 0), (2.62, 1.42, 0.14), 0.07, white)] + [sweep('p', [(s * 0.75, 0, 0), (s * 0.75, 1.0, 0)], 0.08, white) for s in SS] + [sweep('f', [(q * 0.55 - 0.18, 1.72, 0.12), (q * 0.55 + 0.18, 1.35, 0.12), (q * 0.55 - 0.18, 0.98, 0.12)], 0.085, dark, res=1) for q in (-1, 0, 1)])
last = -9
for i in range(0, NS, 2):
    if abs(CURV[i]) > 0.30 and abs((i - i_s + NS // 2) % NS - NS // 2) > 16:
        s = -1 if CURV[i] > 0 else 1; s = -s if (at(i + 4, 0) - at(i, 0)).cross(at(i - 4, 0) - at(i, 0)).y * 0 else s; r = math.atan2(TAN[i].x, TAN[i].z) + math.pi / 2; p = at(i, s * (HW + 1.75)); put(bar[(i // 2) % 3], p.x, p.z, 1, r, p.y - 0.12, 'Pista')
        if i - last > 13: last = i; p = at(i, s * (HW + 3.0)); put(arrow, p.x, p.z, 1.15, math.atan2(TAN[i].x, TAN[i].z) + math.pi if False else math.atan2(-TAN[i].x, -TAN[i].z), p.y - 0.1, 'Pista').scale = (1.15 * (1 if s > 0 else -1), 1.15, 1.15)

# ------------------------------------------------------------ arco di partenza
z0 = PATH[i_s].z; y0 = 1.25; A = []
for s in SS: A += [sweep('a', [(s * 6.6, y0 - 0.6, z0), (s * 6.6, y0 + 3.0, z0)], 0.62, teal), torus('a', (s * 6.6, y0 + 0.3, z0), 0.72, 0.72, 0.22, yellow), torus('a', (s * 6.6, y0 + 3.0, z0), 0.68, 0.68, 0.18, white)]
A += [sweep('a', [(6.6 * math.cos(a), y0 + 3.0 + 2.9 * math.sin(a), z0) for a in (math.pi * i / 16 for i in range(17))], 0.62, teal, n=24), rbox((0, y0 + 4.6, z0), (9.6, 1.9, 0.9), 0.4, red), rbox((0, y0 + 4.6, z0), (10.0, 2.25, 0.62), 0.3, yellow)]
for i in range(9): a = math.pi * (0.1 + 0.8 * i / 8); A.append(ell('a', (6.6 * math.cos(a), y0 + 3.0 + 2.9 * math.sin(a), z0 + 0.6), (0.2, 0.2, 0.14), M('lampadina', '#fff3b0', 0.2, 0.6, emit=1.0), seg=16))
for i in range(5): d = i - 2; H = 2.6 - 0.5 * abs(d); A.append(sweep('a', [(d * 0.35, y0 + 5.8, z0), (d * 0.62, y0 + 6.2 + H * 0.5, z0 + 0.05), (d * 1.05, y0 + 6.0 + H, z0 - 0.2)], lambda t: 0.10 + 0.34 * math.sin(math.pi * (0.15 + 0.75 * t)), yellow if i % 2 == 0 else orange))
arch = join('arco', A); put(arch, 0, 0, 1, 0, 0, 'Partenza')
for f, r in ((0.47, 0), (-0.47, math.pi)): o = text('scritta', 'ISOLA DEI PULLI', 1.02, (0, y0 + 4.58, z0 + f), (math.pi / 2, 0, r), white, 0.06); move(o, 'Partenza')
flagc = [red, yellow, teal, blue, pink]
for zz in (-24, -16, -8):   # festoni di bandierine
    F = []; f = lambda t: V(lerp(-7, 7, t), 6.0 - 1.4 * math.sin(math.pi * t), zz)
    F.append(sweep('f', [f(i / 10) for i in range(11)], 0.035, white, res=2, n=8))
    for s in SS: F += [sweep('f', [(s * 7, 0.8, zz), (s * 7, 6.2, zz)], 0.12, white), ell('f', (s * 7, 6.35, zz), (0.24,) * 3, red, seg=16)]
    for i in range(13): p = f((i + 0.5) / 13); F.append(mesh('f', [p + V(-0.36, 0, 0), p + V(0.36, 0, 0), p + V(0, -0.75, 0.05), p + V(-0.36, 0, 0.04), p + V(0.36, 0, 0.04)], [(0, 1, 2), (4, 3, 2), (0, 3, 4, 1)], flagc[i % 5]))
    put(join('festone', F), 0, 0, 1, 0, 0, 'Partenza')
def stand():   # tribuna con pulcini tifosi
    A = [rbox((0, 0.55 + 0.75 * k, -1.3 * k), (9, 0.55, 1.5), 0.15, (white, teal, white, teal)[k]) for k in range(4)] + [rbox((0, 5.9, -1.9), (10.4, 0.28, 6.4), 0.13, red), rbox((0, 1.3, -2.6), (8.6, 2.4, 4.2), 0.1, cream)] + [sweep('t', [(s * 4.7, 0, z), (s * 4.7, 5.8, z)], 0.13, white) for s in SS for z in (0.7, -4.6)]
    for k in range(4):
        for j in range(7):
            x = -3.7 + j * 1.24 + 0.2 * (k % 2); y = 1.18 + 0.75 * k; z = -1.3 * k; c = (yellow, orange, white, pink, teal, yellow, blue)[(j * 3 + k * 2) % 7]
            A += [ell('p', (x, y, z), (0.36, 0.40, 0.34), c, seg=16), ell('p', (x, y + 0.5, z + 0.03), (0.28, 0.27, 0.27), c, seg=16), ell('p', (x, y + 0.46, z + 0.31), (0.09, 0.06, 0.09), orange if c is not orange else yellow, seg=10)] + [ell('p', (x + s * 0.11, y + 0.56, z + 0.26), (0.045, 0.055, 0.03), dark, seg=10) for s in SS]
    return join('tribuna', A)
st = stand(); put(st, 12.6, -2, 1, -math.pi / 2, 1.0, 'Partenza')

# ------------------------------------------------------------ vegetazione
def palm(k):
    q = random.Random(k); b = q.uniform(0.6, 1.3); top = V(b, 5.6, 0); A = [sweep('t', [(0, -0.4, 0), (b * 0.1, 1.8, 0), (b * 0.45, 3.8, 0), top], lambda t: 0.34 - 0.13 * t, trunk, res=6)] + [torus('t', (b * (0.1 + 0.9 * (h / 5.6) ** 2) * (h / 5.6), h, 0), 0.30 - 0.018 * h, 0.30 - 0.018 * h, 0.055, wood, n=20, k=8) for h in (0.6, 1.4, 2.2, 3.0, 3.8, 4.6)]
    for i in range(9): a = 2 * math.pi * i / 9 + k; e = V(math.cos(a), 0, math.sin(a)); L = q.uniform(2.6, 3.2); A.append(sweep('f', [top, top + e * L * 0.35 + V(0, 0.75, 0), top + e * L * 0.75 + V(0, 0.35, 0), top + e * L + V(0, -0.95, 0)], lambda t: 0.03 + 0.085 * math.sin(math.pi * (0.08 + 0.86 * t)), (leafA, leafB, leafC)[i % 3], 5.6, (0, 1, 0), n=10, res=5))
    for i in range(3): a = 2.1 * i; A.append(ell('c', top + V(0.28 * math.cos(a), -0.28, 0.28 * math.sin(a)), (0.21,) * 3, M('cocco', '#7a4322'), seg=14))
    return join('palma_%d' % k, A)
def tree(nme, ms, fruit=None):
    A = [sweep('t', [(0, -0.3, 0), (0.08, 1.1, 0), (0, 2.1, 0)], (0.32, 0.24), trunk)] ; BL = ((0, 3.2, 0, 1.35), (0.95, 2.7, 0.3, 0.95), (-0.9, 2.75, 0.25, 1.0), (0.1, 2.6, -0.9, 0.95), (0.0, 2.55, 0.95, 0.85), (0.35, 4.15, 0.0, 0.85))
    for i, (x, y, z, r) in enumerate(BL): A.append(ell('c', (x, y, z), (r, r * 0.92, r), ms[i % len(ms)], seg=20))
    if fruit:
        for i in range(16): x, y, z, r = BL[i % 6]; a = i * 2.4; e = V(math.cos(a), 0.25 * math.sin(i * 1.7), math.sin(a)).normalized(); A.append(ell('l', V(x, y, z) + e * r * 0.98, (0.17, 0.21, 0.17), fruit, seg=12))
    return join(nme, A)
def bush(nme, m, fl):
    A = [ell('b', p, r, m, seg=18) for p, r in (((0, 0.35, 0), (0.75, 0.6, 0.7)), ((0.6, 0.25, 0.1), (0.5, 0.42, 0.5)), ((-0.6, 0.28, 0.05), (0.52, 0.45, 0.5)))]
    for i in range(9):
        a = i * 0.7 + 0.2; e = V(math.cos(a) * 0.95, 0, math.sin(a) * 0.72); p = V(e.x, 0.40 + 0.28 * math.sin(i * 2.1), e.z) * 0.95; A.append(ell('f', p, (0.17, 0.15, 0.17), fl, seg=10)); A.append(ell('f', p * 1.09, (0.07, 0.07, 0.07), yellow, seg=8))
    return join(nme, A)
palms = [palm(i) for i in range(3)]; trees = [tree('albero_a', (leafA, leafB)), tree('albero_b', (leafC, leafA)), tree('limone', (leafA, leafC), yellow), tree('arancio_albero', (leafC, leafB), orange)]; bushes = [bush('cespuglio_rosa', leafA, pink), bush('cespuglio_bianco', leafC, white), bush('ibisco', leafB, red)]
SITES = [(20, 14, 13), (12.6, -2, 7.5), (12, -30, 9), (76, 22, 6), (-24, 46, 6), (28, 60, 6), (0, z0, 9), (-60, 34, 6), (-7, 24, 7), (-64, -11, 9)]
cand = [(rnd.uniform(-95, 95), rnd.uniform(-125, 74)) for _ in range(4200)]; hy, hd = field(np.array([c[0] for c in cand]), np.array([c[1] for c in cand])); used = []; cnt = 0
for (x, z), h, d in zip(cand, hy, hd):
    if h < 0.35 or d < 7.6 or any(math.hypot(x - a, z - b) < r for a, b, r in SITES): continue
    beach = h < 1.0; gap = 4.6 if beach else 3.4 if h < 12 else 4.4
    if any((x - a) ** 2 + (z - b) ** 2 < gap * gap for a, b in used): continue
    used.append((x, z)); cnt += 1; s = rnd.uniform(0.85, 1.25); r = rnd.uniform(0, 6.28); q = rnd.random()
    put(palms[cnt % 3] if beach or q < 0.2 else bushes[cnt % 3] if q < 0.42 else trees[cnt % 4], x, z, s, r)
fl = [join('margherita_' + nme, [ell('f', (0.17 * math.cos(a), 0.34, 0.17 * math.sin(a)), (0.11, 0.04, 0.11), m, seg=10) for a in (2 * math.pi * i / 6 for i in range(6))] + [ell('f', (0, 0.36, 0), (0.09, 0.06, 0.09), yellow if m is not yellow else orange, seg=10), sweep('f', [(0, -0.1, 0), (0, 0.33, 0)], 0.022, leafC, n=6)]) for nme, m in (('bianca', white), ('rosa', pink), ('gialla', yellow), ('blu', blue))]
for i in range(260):
    j = rnd.randrange(NS); u = rnd.choice(SS) * rnd.uniform(6.6, 11); p = at(j, u)
    y = height(p.x, p.z); dmin = float(np.sqrt(((PA - [p.x, p.z]) ** 2).sum(1).min()))
    if y > 0.95 and dmin > 6.4 and not any(math.hypot(p.x - a, p.z - b) < r * 0.6 for a, b, r in SITES): put(fl[i % 4], p.x, p.z, rnd.uniform(1.0, 1.7), rnd.uniform(0, 6), y)

# ------------------------------------------------------------ borgo mediterraneo
roof = M('tegole', '#f2683c', 0.45, 0.3); shut = [M('persiana_verde', '#1fae7a'), M('persiana_blu', '#2f7bff'), M('persiana_rosa', '#e8457e')]; gls = M('finestra', '#9fe6ff', 0.08, 1.0)
def house(nme, wc, w, h, d, sh):
    A = [rbox((0, h / 2 - 0.3, 0), (w, h + 0.6, d), 0.28, wc), rbox((0, h + 0.62, 0), (w + 0.9, 1.35, d + 0.9), 0.26, roof, 0.42), rbox((0, h + 0.02, 0), (w + 1.0, 0.26, d + 1.0), 0.12, white), rbox((0, 0.12, 0), (w + 0.25, 0.7, d + 0.25), 0.12, M('zoccolo', '#ffd9a0')), rbox((w * 0.28, h + 1.35, -d * 0.12), (0.55, 1.3, 0.55), 0.12, wc)]
    nf = int(h // 2.4)
    for fl_ in range(nf):
        for x in ((-0.3, 0.3) if w < 4.6 else (-0.33, 0, 0.33)):
            for s in SS:
                if s > 0 and fl_ == 0 and abs(x) < 0.05: continue
                y = 1.65 + 2.4 * fl_; z = s * (d / 2); xx = x * w; A += [rbox((xx, y, z), (0.98, 1.28, 0.16), 0.07, white, seg=2), rbox((xx, y, z + s * 0.05), (0.72, 1.02, 0.14), 0.05, gls, seg=2)] + [rbox((xx + q * 0.72, y, z + s * 0.06), (0.42, 1.24, 0.12), 0.05, sh, seg=2) for q in SS]
                if fl_: A += [rbox((xx, y - 0.78, z + s * 0.2), (1.2, 0.26, 0.4), 0.09, wood, seg=2)] + [ell('g', (xx + q * 0.34, y - 0.56, z + s * 0.24), (0.21, 0.19, 0.21), (red, pink, yellow)[(q + 1 + fl_) % 3], seg=10) for q in (-1, 0, 1)]
    z = d / 2; A += [rbox((0, 1.05, z), (1.25, 2.3, 0.2), 0.1, white, seg=3), rbox((0, 1.0, z + 0.07), (0.95, 2.0, 0.16), 0.08, sh, seg=3), ell('g', (0.3, 1.0, z + 0.18), (0.07,) * 3, yellow, seg=10)] + [rbox((q * 0.36, 2.55 - 0.12 * 0, z + 0.55), (0.36, 0.13, 1.15), 0.05, red if q % 2 else white, seg=2) for q in range(-2, 3)]
    return join(nme, A)
walls = [M('muro_giallo', '#ffd873'), M('muro_rosa', '#ffb0b8'), M('muro_azzurro', '#a9e2ff'), M('muro_pesca', '#ffc08a'), M('muro_menta', '#b6f0c8')]
hs = [house('casa_%d' % i, walls[i], w, h, d, shut[i % 3]) for i, (w, h, d) in enumerate(((5.0, 5.0, 4.4), (4.2, 7.4, 4.2), (5.4, 5.0, 4.2), (4.2, 5.2, 4.4), (4.4, 7.4, 4.4)))]
for i, (x, z, r) in enumerate(((13.5, 14, -0.2), (19.5, 8.5, 0.0), (26.5, 11, 0.3), (21, 21.5, 0.1), (29, 19.5, 0.5))): put(hs[i], x, z, 1, r, height(x, z) - 0.05, 'Borgo')
for i, (x, z, r) in enumerate(((-62, -18, 1.2), (-68, -10, 1.5), (-63, -4, 1.7))): put(hs[(i * 2 + 1) % 5], x, z, 0.95, r, height(x, z) - 0.05, 'Borgo')
LH = [lathe('f', [(0.001, 0), (3.4, 0), (3.4, 0.5), (2.9, 0.9), (0.001, 0.95)], cream, soft=0)] + [lathe('f', [(2.4 - 0.16 * i, 0.9 + 2.1 * i), (2.4 - 0.16 * (i + 1), 0.9 + 2.1 * (i + 1))], red if i % 2 == 0 else white, soft=0) for i in range(6)]
LH += [lathe('f', [(1.4, 13.5), (2.2, 13.55), (2.25, 13.9), (1.2, 13.95)], white, soft=2), lathe('f', [(1.05, 13.9), (1.05, 15.6)], M('lanterna', '#fff0a0', 0.1, 0.8, emit=1.5), soft=0), lathe('f', [(1.55, 15.55), (1.5, 15.8), (0.9, 16.8), (0.2, 17.3), (0.001, 17.35)], red, soft=4), ell('f', (0, 17.5, 0), (0.24,) * 3, yellow), rbox((0, 2.0, 2.3), (1.2, 2.2, 0.4), 0.15, blue)] + [torus('f', (0, 14.4 + 0.45 * k, 0), 2.05, 2.05, 0.05, white, k=8) for k in range(2)]
put(join('faro', LH), 76, 22, 1.15, -1.2, height(76, 22) - 0.2, 'Borgo')
K_ = [lathe('k', [(0.001, 0), (2.2, 0), (2.3, 0.3), (2.15, 1.25), (2.35, 1.35), (2.35, 1.5), (0.001, 1.5)], pink, soft=0), lathe('k', [(2.4, 3.55), (2.6, 3.4), (2.75, 3.55), (2.55, 3.85), (0.001, 3.95)], M('cialda', '#e8a34f'), soft=2)] + [sweep('k', [(1.95 * math.cos(a), 1.4, 1.95 * math.sin(a)), (1.95 * math.cos(a), 3.6, 1.95 * math.sin(a))], 0.11, white) for a in (math.pi * (i / 3 + 1 / 6) for i in range(6))]
K_ += [ell('k', c, r, m) for c, r, m in (((0, 4.4, 0), (2.25, 1.35, 2.25), M('fragola', '#ff9ec4', 0.3, 0.7)), ((-0.1, 5.7, 0), (1.75, 1.2, 1.75), M('menta', '#9ff0cf', 0.3, 0.7)), ((0.1, 6.8, 0), (1.3, 1.0, 1.3), cream), ((0.1, 7.9, 0), (0.42,) * 3, red))] + [sweep('k', [(0.1, 8.2, 0), (0.3, 8.7, 0.05), (0.6, 8.9, 0.05)], 0.06, leafC)] + [ell('k', (2.1 * math.cos(a), 3.85, 2.1 * math.sin(a)), (0.42, 0.55, 0.42), M('fragola', '#ff9ec4', 0.3, 0.7), seg=16) for a in (i * 0.698 for i in range(9))]
put(join('chiosco_gelati', K_), -24, 46, 1.0, 0, None, 'Borgo')
# la grande calopsita nel nido, simbolo dell'isola
gr = M('piume_grigie', '#aab2c8', 0.35, 0.5); q = random.Random(3); NE = []
for i in range(34): a = 2 * math.pi * i / 34 + q.uniform(-0.1, 0.1); y = 0.5 + 0.42 * (i % 4); r = 3.7 + 0.18 * (i % 4); NE.append(sweep('n', [(r * math.cos(a + t), y + 0.22 * math.sin(i + t * 3), r * math.sin(a + t)) for t in (-0.45, -0.15, 0.15, 0.45)], 0.24, (wood, trunk, M('paglia', '#e8b562'))[i % 3], n=10, res=4))
NE += [lathe('n', [(0.001, 0.2), (3.7, 0.3), (3.8, 1.2), (2.9, 1.3), (0.001, 0.9)], trunk, soft=2)] + [ell('n', p, (0.8, 1.05, 0.8), white, (0, 0, t), 20) for p, t in (((2.2, 1.8, 1.4), 0.3), ((-2.3, 1.8, 1.2), -0.3), ((1.2, 1.7, 2.4), 0.1))]
NE += [fuse('n', [ell('u', (0, 3.7, 0), (1.9, 2.4, 1.75)), ell('u', (0, 6.2, 0.35), (1.45, 1.4, 1.4)), ell('u', (0, 5.1, 0.1), (1.5, 1.4, 1.4))], 0.12, 5, gr), ell('n', (0, 3.5, 0.62), (1.45, 1.95, 1.35), M('piume_chiare', '#f1f2f8', 0.35, 0.5)), ell('n', (0, 6.3, 0.62), (1.28, 1.24, 1.28), yellow), sweep('n', [(0, 6.25, 1.75), (0, 6.1, 2.15), (0, 5.72, 2.2)], (0.34, 0.08), M('becco', '#ffb27a'))]
for s in SS: NE += [ell('n', (s * 0.95, 5.95, 1.25), (0.40, 0.40, 0.24), orange, (0, s * 0.6, 0), 24), ell('n', (s * 0.62, 6.65, 1.60), (0.23, 0.27, 0.16), dark, (0, s * 0.35, 0), 20), ell('n', (s * 0.56, 6.76, 1.74), (0.075, 0.085, 0.05), white, seg=12), sweep('n', [(s * 1.5, 4.9, 0.1), (s * 2.15, 3.7, -0.2), (s * 1.75, 2.3, -0.9), (s * 0.9, 1.7, -1.7)], lambda t: 0.16 + 0.42 * math.sin(math.pi * (0.15 + 0.75 * t)), M('ali_grigie', '#8d96b0', 0.35, 0.5), 1.9, (s, 0, 0.2)), sweep('n', [(s * 1.75, 4.6, 0.25), (s * 2.35, 3.6, 0.05), (s * 2.05, 2.7, -0.5)], lambda t: 0.08 + 0.18 * math.sin(math.pi * (0.1 + 0.8 * t)), white, 2.0, (s, 0, 0.3))]
for i in range(5): d = i - 2; H = 2.5 - 0.45 * abs(d); NE.append(sweep('n', [(d * 0.16, 7.35, 0.7), (d * 0.28, 7.6 + H * 0.5, 0.55), (d * 0.42, 7.4 + H, -0.25), (d * 0.5, 7.3 + H * 1.02, -0.9)], lambda t: 0.07 + 0.22 * math.sin(math.pi * (0.15 + 0.78 * t)), yellow if i % 2 == 0 else orange, 1.2, (0, 0.3, 1)))
put(join('calopsita_nel_nido', NE), 12, -30, 1.2, -0.25, height(12, -30) - 0.3, 'Borgo')

# ------------------------------------------------------------ spiaggia, mare e cielo
def gores(o, ms, n_, c=(0, 0)):
    o.data.materials.clear(); [o.data.materials.append(m) for m in ms]
    for p in o.data.polygons: p.material_index = int((math.atan2(-p.center.y - c[1], p.center.x - c[0]) / (2 * math.pi) % 1) * n_) % len(ms)
    return o
umb = [join('ombrellone_%d' % i, [gores(lathe('o', [(0.001, 2.75), (0.7, 2.6), (1.35, 2.2), (1.7, 1.8), (1.62, 1.8), (1.2, 2.1), (0.001, 2.6)], None, soft=0, n=48), (m, white), 8), sweep('o', [(0, -0.4, 0), (0, 2.75, 0)], 0.055, white), ell('o', (0, 2.85, 0), (0.12,) * 3, m, seg=12), rbox((1.5, 0.12, 0.4), (0.95, 0.12, 2.0), 0.05, m), rbox((1.5, 0.19, 0.4), (0.3, 0.05, 2.0), 0.02, white)]) for i, m in enumerate((red, blue, orange, pink))]
sp = 0
for _ in range(3000):
    x, z = rnd.uniform(-85, 90), rnd.uniform(-20, 78); h = height(x, z) if sp < 26 else -9
    if 0.25 < h < 0.85 and float(np.sqrt(((PA - [x, z]) ** 2).sum(1).min())) > 9 and not any((x - a) ** 2 + (z - b) ** 2 < 14 for a, b in used): used.append((x, z)); put(umb[sp % 4], x, z, 1, rnd.uniform(0, 6), h, 'Spiaggia'); sp += 1
def boat(nme, m, sail):
    R = []
    for i in range(17): t = i / 16; w = 1.15 * math.sin(math.pi * min(1, 0.22 + t * 0.78)) ** 0.8 if t < 1 else 0.01; y = 0.75 + 0.45 * t ** 3; R.append([V(w * math.cos(a) * (1 if math.sin(a) < 0 else 0.9), (y if math.sin(a) >= 0 else y + 1.0 * math.sin(a)) - 0.12 * (math.sin(a) > 0.5), -2.6 + 5.4 * t) for a in (2 * math.pi * j / 24 for j in range(24))])
    A = [mesh('b', *grid(R), m), rbox((0, 0.86, -0.2), (1.7, 0.1, 3.4), 0.04, wood), sweep('b', [(0, 0.6, 0.3), (0, 6.2, 0.3)], 0.09, wood)]
    for s, L in ((-1, 3.0), (1, 1.9)): A.append(mesh('b', *grid([[V(0.35 * math.sin(math.pi * u) * math.sin(math.pi * v) + 0.03, 1.4 + 4.5 * v, 0.3 + s * (0.14 + u * L * (1 - v))) for u in (i / 8 for i in range(9))] for v in (j / 10 for j in range(11))], False), sail))
    for o in A[-2:]: q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = 0.05; bake(o)
    return join(nme, A)
bt = [boat('barca_a', red, white), boat('barca_b', teal, yellow), boat('barca_c', white, pink)]
for i, (x, z, r) in enumerate(((-52, 58, 0.6), (56, 62, -0.9), (4, 74, 1.9), (92, -8, 0.2), (-88, 10, 2.4), (-6, 60, -0.5), (84, 52, 1.0))):
    if height(x, z) < -0.6: put(bt[i % 3], x, z, 1.15, r, -0.15, 'Mare')
def balloon(nme, ms):
    b = gores(lathe('m', [(0.9, 0), (1.6, 1.2), (3.1, 3.4), (3.7, 5.6), (3.2, 7.8), (1.7, 9.2), (0.001, 9.6)], None, soft=5, n=64), ms, 16); return join(nme, [b, torus('m', (0, 0, 0), 0.9, 0.9, 0.12, ms[0]), rbox((0, -2.3, 0), (1.3, 1.0, 1.3), 0.2, wood), torus('m', (0, -1.8, 0), 0.68, 0.68, 0.12, trunk)] + [sweep('m', [(s * 0.55, -1.8, q * 0.55), (s * 0.62, 0, q * 0.62)], 0.035, trunk, n=6) for s in SS for q in SS])
bl = [balloon('mongolfiera_a', (red, white)), balloon('mongolfiera_b', (yellow, orange)), balloon('mongolfiera_c', (blue, teal, white)), balloon('mongolfiera_d', (pink, yellow))]
for i, (x, y, z, s) in enumerate(((-38, 24, -40, 1.0), (30, 30, -52, 1.15), (62, 21, 0, 0.9), (-66, 32, -70, 1.3), (6, 40, -92, 1.4))): put(bl[i % 4], x, z, s, i, y, 'Cielo')
def cloud(k): q = random.Random(k); return join('nuvola_%d' % k, [fuse('n', [ell('n', (x, q.uniform(0, 0.5) + 0.9 * math.cos(x / 5), q.uniform(-1, 1)), (r, r * 0.72, r * 0.85), seg=20) for x, r in ((-4.4, 1.6), (-2.4, 2.4), (0, 3.0), (2.5, 2.5), (4.6, 1.7), (1, 2.6))], 0.32, 6, M('nuvola', '#ffffff', 0.9, 0.0, emit=0.25))])
cl = [cloud(i) for i in range(3)]
for i in range(20): a = math.pi * (1.02 + 0.96 * (i + rnd.uniform(-0.3, 0.3)) / 19); r = rnd.uniform(150, 260); put(cl[i % 3], r * math.cos(a), r * math.sin(a) - 20, rnd.uniform(2.2, 4.8), rnd.uniform(-0.4, 0.4), rnd.uniform(34, 95), 'Cielo')

# ------------------------------------------------------------ luce
lc = bpy.data.collections.new('Luci'); S.collection.children.link(lc); su = bpy.data.lights.new('Sole', 'SUN'); su.energy = 4.2; su.angle = 0.03; su.color = (1, 0.93, 0.80); o = bpy.data.objects.new('Sole', su); lc.objects.link(o); o.rotation_euler = (0.80, 0.12, -0.62)
w = bpy.data.worlds.new('Cielo'); S.world = w; w.use_nodes = True; nt = w.node_tree; b = next(n_ for n_ in nt.nodes if n_.type == 'BACKGROUND'); tc = nt.nodes.new('ShaderNodeTexCoord'); se = nt.nodes.new('ShaderNodeSeparateXYZ'); ra = nt.nodes.new('ShaderNodeValToRGB'); e = ra.color_ramp.elements
e[0].position = 0.0; e[0].color = (*hexc('#c9f3ff'), 1); e[1].position = 0.75; e[1].color = (*hexc('#1767e0'), 1)
for p, c in ((0.10, '#8fdcff'), (0.32, '#3fa6ff')): ne = e.new(p); ne.color = (*hexc(c), 1)
nt.links.new(tc.outputs['Generated'], se.inputs[0]); nt.links.new(se.outputs['Z'], ra.inputs[0]); nt.links.new(ra.outputs[0], b.inputs[0]); b.inputs[1].default_value = 0.95
S.render.engine = 'BLENDER_EEVEE'; S.eevee.taa_render_samples = 24; S.eevee.use_raytracing = True; S.view_settings.view_transform = 'Khronos PBR Neutral'
cams = {}
for nme, p, t, l in (('Camera_panorama', (-46, 48, 104), (3, 2, -14), 34), ('Camera_partenza', (-3.2, 4.2, 25), (0.8, 4.6, 0), 28), ('Camera_borgo', (38, 15, 46), (17, 3.5, 2), 32)):
    c = bpy.data.objects.new(nme, bpy.data.cameras.new(nme)); lc.objects.link(c); c.data.lens = l; c.data.clip_end = 2000; c.location = G(p); look(c, G(t)); cams[nme] = c
for sc_ in bpy.data.screens:
    for ar in sc_.areas:
        if ar.type == 'VIEW_3D': sp_ = ar.spaces.active; sp_.shading.type = 'RENDERED'; sp_.region_3d.view_perspective = 'CAMERA'; sp_.overlay.show_overlays = False; sp_.clip_end = 2000
S.render.resolution_x, S.render.resolution_y = 1280, 720
for nme, c in cams.items(): S.camera = c; S.render.filepath = os.path.join(RD, 'isola_' + nme[7:] + '.png'); bpy.ops.render.render(write_still=True)
S.camera = cams['Camera_panorama']; S.render.filepath = '//'; save(OUT); obs = [o for o in ROOT.all_objects]
print('RISULTATO isola oggetti', len(obs), 'mesh', len({o.data for o in obs}), 'facce_uniche', sum(len(m.polygons) for m in {o.data for o in obs}), 'pista_m', round(LEN), 'piante', cnt)
