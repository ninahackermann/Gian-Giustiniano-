# «Il vassoio» (course 203): the cafe' around the cup, as a tiny lens in the middle of the cup would photograph it: everything soft, because it is near the cup that the picture is sharp.
#   blender --background --python caffe.py -- <folder> [width of the whole picture, 1536] [samples, 128]
# It writes fascia.png (2048 x 512: all round, from 12 degrees under the horizon to 78 over it) and giro.png (512 x 256: everything, for what reflects it).
# One unit here is 100 metres of the game, that is 8 true centimetres. Axes of the game: x, y up, z; the picture's middle looks towards -z, its right is +x. Everything is drawn here: no logo, no name.
import bpy, sys, os, math, random, numpy as np, OpenImageIO as oiio
from mathutils import Vector, Matrix
ARG = sys.argv[sys.argv.index('--') + 1:]; OUT = ARG[0]; LARGO = int(ARG[1]) if len(ARG) > 1 else 1536; CAMP = int(ARG[2]) if len(ARG) > 2 else 128; PI = math.pi; R_ = random.Random(203)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; B = lambda x, y, z: Vector((x, -z, y)); lin = lambda s: tuple((lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4)(int(s[i:i + 2], 16) / 255) for i in (1, 3, 5))
MAT = {}
def mat(nome, c='#ffffff', r=.6, metal=0., em=0., tras=0., sub=0.):
    if nome in MAT: return MAT[nome]
    m = bpy.data.materials.new(nome); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); p.inputs['Base Color'].default_value = (*lin(c), 1); p.inputs['Roughness'].default_value = r; p.inputs['Metallic'].default_value = metal
    if em: p.inputs['Emission Color'].default_value = (*lin(c), 1); p.inputs['Emission Strength'].default_value = em
    if tras: p.inputs['Transmission Weight'].default_value = tras
    if sub: p.inputs['Subsurface Weight'].default_value = sub; p.inputs['Subsurface Scale'].default_value = .3
    MAT[nome] = m; return m
def maglia(nome, V, F, m, liscio=True):
    me = bpy.data.meshes.new(nome); me.from_pydata([tuple(B(*v)) for v in V], [], F); me.update(); o = bpy.data.objects.new(nome, me); sc.collection.objects.link(o); me.materials.append(m); me.polygons.foreach_set('use_smooth', [liscio] * len(me.polygons)); return o
def scatola(x0, x1, y0, y1, z0, z1, m): V = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]; return maglia('s', V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], m, False)
def tornio(pr, c, m, n=40, gira=None): # a profile [(r, y)] turned round the axis through c
    V = [(c[0] + r * math.sin(a * 2 * PI / n), c[1] + y, c[2] + r * math.cos(a * 2 * PI / n)) for r, y in pr for a in range(n)]; F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(pr) - 1) for i in range(n)]; return maglia('t', V, F, m)
def palla(c, r, m, sx=1, sy=1, sz=1, n=24, M=None):
    V, F = [], []; k = n // 2
    for j in range(k + 1):
        for i in range(n): t, a = PI * j / k, 2 * PI * i / n; v = Vector((sx * math.sin(t) * math.sin(a), sy * math.cos(t), sz * math.sin(t) * math.cos(a))) * r; v = M @ v if M else v; V.append((c[0] + v.x, c[1] + v.y, c[2] + v.z))
    return maglia('p', V, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(k) for i in range(n)], m)
def tubo(P, r, m, n=10):
    P = [Vector(p) for p in P]; V, F = [], []; r = r if isinstance(r, (list, tuple)) else [r] * len(P); su = Vector((.13, 1, .07)).normalized()
    for i, p in enumerate(P): d = (P[min(len(P) - 1, i + 1)] - P[max(0, i - 1)]).normalized(); x = su.cross(d); x = x.normalized() if x.length > 1e-3 else Vector((1, 0, 0)); y = d.cross(x); V += [tuple(p + (x * math.cos(a * 2 * PI / n) + y * math.sin(a * 2 * PI / n)) * r[i]) for a in range(n)]
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(P) - 1) for i in range(n)]; return maglia('tu', V, F, m)
def foglia(p, d, l, w, m, su=None, curva=.25): # a leaf, or a petal: bent
    d = Vector(d).normalized(); su = Vector(su or (0, 1, 0)); x = d.cross(su); x = x.normalized() if x.length > 1e-3 else Vector((1, 0, 0)); n = x.cross(d); V, F = [], []; p = Vector(p)
    for i in range(5):
        t = i / 4; b = w * math.sin(PI * min(1, .12 + t * .88)) ** .7 * (1 if i < 4 else .1); c = p + d * l * t - n * curva * l * t * t
        V += [tuple(c - x * b + n * .18 * b), tuple(c), tuple(c + x * b + n * .18 * b)]
    for i in range(4): F += [(i * 3, i * 3 + 1, i * 3 + 4, i * 3 + 3), (i * 3 + 1, i * 3 + 2, i * 3 + 5, i * 3 + 4)]
    return maglia('f', V, F, m)
dove = lambda az, d, y=0: (d * math.sin(math.radians(az)), y, d * math.cos(math.radians(az))) # azimuth as in the game: 0 = +z, 90 = +x
TV = -.58 # the top of the table

# ---------- the room ----------
verde, crema, legno, ottone, scuro = mat('parete', '#4f9f98', .75), mat('crema', '#f1e6d0', .6), mat('legno', '#7a4a2a', .45), mat('ottone', '#d9a441', .28, 1.), mat('scuro', '#3a2a20', .5)
X0, X1, Z0, Z1, Y0, Y1 = -36, 46, -72, 17, -9.8, 31
scatola(X0, X1, Y0 - 1, Y0, Z0, Z1, mat('pavimento', '#8a5a36', .35)); scatola(X0, X1, Y1, Y1 + 1, Z0, Z1, mat('soffitto', '#fff4e0', .8, em=.17)); [scatola(x - .9, x + .9, Y1 - 1.9, Y1, Z0, Z1, mat('travi', '#8a5a38', .5)) for x in np.arange(X0 + 13, X1 - 3, 13.6)]; [scatola(X0, X1, Y1 - 1.5, Y1, z - .7, z + .7, mat('travi')) for z in np.arange(Z0 + 11, Z1 - 3, 13.)]; scatola(X0, X1, Y0, Y1, Z0 - 1, Z0, verde); scatola(X0 - 1, X0, Y0, Y1, Z0, Z1, verde); scatola(X1, X1 + 1, Y0, Y1, Z0, Z1, verde)
for x0, x1, z0, z1 in ((X0, X1, Z0, Z0 + .5), (X0, X0 + .5, Z0, Z1), (X1 - .5, X1, Z0, Z1)): # skirting, rail and cornice
    for y0, y1 in ((Y0, Y0 + 1.6), (-1.2, -.3), (24.2, 25.0), (28.6, 31)): scatola(x0, x1, y0, y1, z0, z1, crema)
for z in np.arange(Z0 + 8, Z1 - 6, 13.5): # the panels on the long walls, and the golden frames in them
    for x, s in ((X0 + .05, 1), (X1 - .05, -1)):
        for a, b, c, d in ((z - 5, z + 5, 1.2, 1.7), (z - 5, z + 5, 21.8, 22.3), (z - 5, z - 4.5, 1.2, 22.3), (z + 4.5, z + 5, 1.2, 22.3)): scatola(min(x, x + s * .4), max(x, x + s * .4), c, d, a, b, crema)
        scatola(min(x, x + s * .7), max(x, x + s * .7), 7, 17, z - 3.1, z + 3.1, ottone); scatola(min(x, x + s * .8), max(x, x + s * .8), 7.6, 16.4, z - 2.6, z + 2.6, mat('quadro%d' % (int(z) % 3), ('#e9d9b8', '#d7e3dc', '#ecc9a4')[int(z) % 3], .5)); palla((x + s * .9, 12.4, z), 1.7, mat('uccelli', '#8b8378', .7), .1, 1.25, .7)
        palla((x + s * 1.6, 14.5, z + 6.75), .95, mat('globo', '#ffdcae', .5, em=5.5)); tubo([(x, 13, z + 6.75), (x + s * 1.2, 12.9, z + 6.75), (x + s * 1.6, 13.7, z + 6.75)], .16, ottone)
# the wall of the windows: what is between them, and the arches
FIN = [(-23.5, 6.2), (-5.5, 6.2), (12.5, 6.2), (30.5, 6.2)]; yb, ya = -3.4, 16.5
def muro(z, m, bordo=0):
    xs = [X0] + [q for c, h in FIN for q in (c - h + bordo, c + h - bordo)] + [X1]
    for i in range(0, len(xs), 2): scatola(xs[i], xs[i + 1], Y0, Y1, z, z + 1.4, m)
    for c, h in FIN:
        h -= bordo; scatola(c - h, c + h, Y0, yb, z, z + 1.4, m); n = 24; V = [(c + h * math.cos(a * PI / n), ya + h * math.sin(a * PI / n), z) for a in range(n + 1)] + [(c + h * math.cos(a * PI / n), Y1, z) for a in range(n + 1)]; maglia('arco', V, [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], m, False); V = [(c + h * math.cos(a * PI / n), ya + h * math.sin(a * PI / n), z + q) for q in (0, 1.4) for a in range(n + 1)]; maglia('imbotte', V, [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], m, False)
muro(Z1, verde)
for c, h in FIN: # the frames: white, with their bars; cream curtains at the sides
    tubo([(c + (h + .2) * math.cos(a * PI / 24), ya + (h + .2) * math.sin(a * PI / 24), Z1 - .1) for a in range(25)], .55, crema, 8)
    for x in (c - h - .2, c + h + .2): scatola(x - .5, x + .5, yb - .6, ya, Z1 - .5, Z1 + .2, crema)
    scatola(c - h - 1, c + h + 1, yb - .9, yb, Z1 - 1.6, Z1 + .5, crema)
    for x in (c - h / 3, c + h / 3): scatola(x - .16, x + .16, yb, ya + h * .9, Z1 + .6, Z1 + .9, crema)
    for y in (3.4, 10., ya): scatola(c - h, c + h, y - .16, y + .16, Z1 + .6, Z1 + .9, crema)
    for s in (-1, 1): # a curtain, gathered
        V, n = [], 26; F = []
        for j, y in enumerate((20.5, 14, 8, 3, -2, -8)):
            w = (3.6, 3.3, 2.4, 1.5, 2.1, 2.6)[j]
            for i in range(n + 1): t = i / n; V.append((c + s * (h + 1.6 - w * t), y, Z1 - 1.5 - .45 * math.sin(t * 7 * 2 * PI)))
        for j in range(5): F += [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for i in range(n)]
        maglia('tenda', V, F, mat('tenda', '#f6e7c8', .9))
# outside: a bright afternoon, trees and honey coloured houses, all soft
m = bpy.data.materials.new('fuori'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear(); o_ = N.new('ShaderNodeOutputMaterial'); e_ = N.new('ShaderNodeEmission'); g_ = N.new('ShaderNodeNewGeometry'); s_ = N.new('ShaderNodeSeparateXYZ'); L.new(g_.outputs['Position'], s_.inputs[0]); n_ = N.new('ShaderNodeTexNoise'); n_.inputs['Scale'].default_value = .11; n_.inputs['Detail'].default_value = 3; L.new(g_.outputs['Position'], n_.inputs['Vector'])
a_ = N.new('ShaderNodeMath'); a_.operation = 'MULTIPLY_ADD'; L.new(n_.outputs['Fac'], a_.inputs[0]); a_.inputs[1].default_value = 34; L.new(s_.outputs['Z'], a_.inputs[2]); r_ = N.new('ShaderNodeMapRange'); r_.inputs['From Min'].default_value = 8; r_.inputs['From Max'].default_value = 100; L.new(a_.outputs[0], r_.inputs[0]); c_ = N.new('ShaderNodeValToRGB'); L.new(r_.outputs[0], c_.inputs[0]); E = c_.color_ramp.elements
for p, c in ((.0, (.10, .15, .035)), (.34, (.24, .36, .06)), (.46, (.56, .58, .13)), (.56, (1.0, .80, .36)), (.72, (1., .90, .58)), (1., (1., .95, .78))):
    q = E[0] if p == 0 else E[1] if p == 1 else E.new(p); q.position = p; q.color = (*c, 1)
L.new(c_.outputs[0], e_.inputs[0]); lp = N.new('ShaderNodeLightPath'); mr = N.new('ShaderNodeMapRange'); L.new(lp.outputs['Is Camera Ray'], mr.inputs[0]); mr.inputs['To Min'].default_value = 10.; mr.inputs['To Max'].default_value = 2.3; L.new(mr.outputs[0], e_.inputs[1]); L.new(e_.outputs[0], o_.inputs[0]); maglia('fuori', [(-90, -30, 46), (100, -30, 46), (100, 70, 46), (-90, 70, 46)], [(0, 1, 2, 3)], m, False).visible_shadow = False # (the sun comes from behind it)
# the lamps that hang: opal globes on brass
for x, z, y in ((-20, -8, 15), (2, -14, 17), (24, -7, 15.5), (-22, -30, 16), (1, -36, 15), (25, -31, 16.5), (-14, -54, 15.5), (14, -56, 15.5), (36, -48, 15), (38, 4, 16)): palla((x, y, z), 1.55, mat('opale', '#ffe2b8', .4, em=5.)); tubo([(x, y + 1.4, z), (x, Y1, z)], .11, ottone, 6); tornio([(.7, 1.3), (.9, 1.55), (.2, 2.1)], (x, y, z), ottone, 16)
# the counter at the end, with its shelves full of cups and jars, and a warm light behind them
scatola(-26, 30, Y0, .6, -60, -55, legno); scatola(-27, 31, .6, 1.3, -61, -54.2, mat('marmo', '#ece7df', .25)); scatola(-22, 26, 2, 24, Z0 + .2, Z0 + .4, mat('retro', '#ffcf94', .5, em=1.7))
for y in (4.5, 10, 15.5, 21):
    scatola(-23, 27, y - .3, y, Z0 + .4, Z0 + 4, legno)
    for i in range(30): x = -22 + i * 1.66 + R_.random() * .5; h_ = .9 + 1.5 * R_.random(); tornio([(0, 0), (.45 + .3 * R_.random(), .05), (.55 + .2 * R_.random(), h_ * .6), (.4, h_), (0, h_)], (x, y, Z0 + 2.2), mat('v%d' % R_.randrange(6), ('#f3eadb', '#2d6f6b', '#c9703c', '#e8c16a', '#b7474a', '#dfe7e4')[int(str(R_.randrange(6)))], .3), 12)
tornio([(0, 0), (2.2, .1), (2.4, 2), (1.9, 3.6), (1.2, 4.2), (.5, 5.4), (0, 5.6)], (-12, 1.3, -57.5), ottone, 28); scatola(4, 13, 1.3, 5.6, -59.5, -56, mat('vetrina', '#f7e2b8', .2, em=.8))
# the other tables with their white cloths, and the bent wood chairs
def sedia(x, z, a): M = Matrix.Rotation(a, 3, 'Y'); P = lambda u, y, w: tuple(Vector((x, Y0, z)) + M @ Vector((u, y, w))); tubo([P(-2.1 + .0 * t, 5.2 + 0 * t, -2.2) if 0 else P(2.2 * math.cos(t * PI), 5.3 + 7.6 * math.sin(t * PI) ** .62, -2.2 - .5 * math.sin(t * PI)) for t in np.linspace(0, 1, 17)], .20, scuro, 8); tubo([P(1.35 * math.cos(t * PI), 5.3 + 5.6 * math.sin(t * PI) ** .62, -2.2 - .35 * math.sin(t * PI)) for t in np.linspace(0, 1, 15)], .15, scuro, 8); tornio([(0, 5.1), (2.3, 5.1), (2.4, 5.4), (0, 5.5)], P(0, 0, 0), mat('paglia', '#c99a58', .8), 20); [tubo([P(u, 5.1, w), P(u * 1.15, 0, w * 1.15)], .18, scuro, 8) for u in (-1.6, 1.6) for w in (-1.6, 1.6)]
for x, z in ((-21, -3), (19, -2), (-14, -25), (13, -23), (33, -18), (-26, -46), (22, -44), (0, -46)):
    tornio([(0, 9.25), (4.2, 9.25), (4.35, 9.1), (4.6, 6.2)], (x, Y0, z), mat('tovaglia', '#f4ecdd', .8), 40); tornio([(.5, 0), (.35, 1), (.3, 9)], (x, Y0, z), scuro, 12); palla((x + 1, Y0 + 9.9, z), .55, mat('tazzine', '#f8f3ea', .2)); tornio([(0, 0), (.35, 0), (.2, 1.4), (.3, 1.7)], (x - .8, Y0 + 9.25, z + .6), mat('vasetti', '#4b8f88', .3), 14)
    for i in range(9): palla((x - .8 + R_.uniform(-.6, .6), Y0 + 11.4 + R_.uniform(-.3, .6), z + .6 + R_.uniform(-.6, .6)), .33, mat('fi%d' % (i % 3), ('#f2a7a0', '#fbe9d8', '#e5636a')[i % 3], .8), n=10)
    for k in range(3): a = R_.random() * 6.28 + k * 2.1; sedia(x - 6.3 * math.sin(a), z - 6.3 * math.cos(a), a)
for x, z, s in ((-31, 10, 1.0), (41, 11, 1.2), (-31, -62, 1.3), (41, -26, 1.1)): # big plants in the corners
    tornio([(0, 0), (1.7, 0), (2.3, 3.6), (2.5, 3.8), (2.3, 3.9), (0, 3.6)], (x, Y0, z), mat('vaso', '#c46a3e', .7), 24)
    for i in range(44): a, e = R_.random() * 6.28, .25 + 1.2 * R_.random(); d = (math.sin(a) * math.cos(e), math.sin(e), math.cos(a) * math.cos(e)); foglia((x + d[0] * 1.2, Y0 + 5 + 9 * R_.random() * s, z + d[2] * 1.2), d, (5 + 4 * R_.random()) * s, .95 * s, mat('fo%d' % (i % 3), ('#3f7a35', '#5d9a3e', '#2c6138')[i % 3], .5), curva=.5)

# ---------- our table ----------
tornio([(0, TV), (4.25, TV), (4.37, TV - .05), (4.42, TV - .4), (4.6, TV - 3.)], (0, 0, 0), mat('lino', '#f7efe0', .85), 96); tornio([(3.92, TV + .004), (4.04, TV + .004)], (0, 0, 0), verde, 96)
porc, oro, blu = mat('porcellana', '#fbf6ec', .12), mat('oro', '#f0b64a', .22, 1.), mat('blu', '#2f6f95', .3)
piatto = lambda c, r: (tornio([(0, .02), (r * .62, .02), (r * .70, .05), (r, .15), (r, .17), (r * .7, .075), (r * .62, .045), (0, .045)], c, porc, 56), tornio([(r * .985, .158), (r * 1.008, .168), (r * .985, .178)], c, oro, 56), tornio([(r * .78, .105), (r * .90, .142)], (c[0], c[1] + .004, c[2]), blu, 56))
# the slice of cake: three layers, cream and strawberries between them; a strawberry and a curl of cream on top
def spicchio(c, gira, y0, y1, m, l=1.75, w=1.10, gonfio=0., n=9):
    M = Matrix.Rotation(gira, 3, 'Y'); P = [(0., -l * .55)] + [(w / 2 * (i / n * 2 - 1), l * .45 + .10 * math.cos((i / n - .5) * PI)) for i in range(n + 1)]; P = [(x * (1 + gonfio), z * (1 + gonfio * .6)) for x, z in P]; k = len(P); V = [tuple(Vector((c[0], y, c[2])) + M @ Vector((x, 0, z))) for y in (y0, y1) for x, z in P]; return maglia('fetta', V, [tuple(range(k))[::-1], tuple(range(k, 2 * k))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], m, False)
c = dove(131, 2.45, TV); piatto(c, 1.35); g = math.radians(131 + 62); y = TV + .06; pan, pa2, fra = mat('pandispagna', '#edbd72', .9), mat('panna', '#fff6e6', .5, sub=.4), mat('fragola', '#d3222a', .28)
for i in range(3):
    spicchio(c, g, y, y + .30, pan); y += .30
    if i < 2:
        spicchio(c, g, y, y + .15, pa2, gonfio=.025); M = Matrix.Rotation(g, 3, 'Y')
        for s in (-1, 1):
            for j in range(4): t = .16 + .23 * j; p = Vector((c[0], y + .075, c[2])) + M @ Vector((s * (.03 + .55 * t), 0, -1.75 * .55 + 1.75 * t)); palla(tuple(p), .105, fra, n=12)
        y += .15
spicchio(c, g, y, y + .13, pa2, gonfio=.045); y += .13; M = Matrix.Rotation(g, 3, 'Y'); p = Vector((c[0], y, c[2])) + M @ Vector((0, 0, .30)); tornio([(0, 0), (.30, .02), (.33, .12), (.26, .2), (.24, .26), (.0, .36)], tuple(p), pa2, 20); palla((p.x, p.y + .50, p.z), .25, fra, 1, 1.22, 1); [foglia((p.x, p.y + .76, p.z), (math.sin(a), .25, math.cos(a)), .24, .06, mat('verdino', '#5f9b36', .6)) for a in np.arange(0, 6.2, 1.05)]
for i in range(3): q = Vector((c[0], TV + .1, c[2])) + M @ Vector((.75 + .1 * i, .07, -.3 + .42 * i)); palla(tuple(q), .17, fra, 1, 1.1, 1, 14)
# the sugar bowl, heaped with lumps
c = dove(84, 2.05, TV); tornio([(0, 0), (.42, 0), (.44, .06), (.30, .12), (.62, .34), (.76, .62), (.72, .86), (.78, .94), (.73, .95), (.66, .84), (0, .80)], c, porc, 48); tornio([(.772, .93), (.795, .945), (.77, .965)], c, oro, 48); tornio([(.735, .50), (.772, .62), (.752, .74)], (c[0], c[1], c[2]), blu, 48); [tubo([(c[0] + s * .72, c[1] + .74, c[2]), (c[0] + s * 1.02, c[1] + .80, c[2]), (c[0] + s * 1.05, c[1] + .56, c[2]), (c[0] + s * .76, c[1] + .44, c[2])], .05, oro) for s in (-1, 1)]
zu = mat('zucchero', '#fffaf0', .5, sub=.3)
for i in range(46): a, r = R_.random() * 6.28, .62 * math.sqrt(R_.random()); q = Vector((c[0] + r * math.sin(a), c[1] + .90 + .34 * (1 - (r / .66) ** 2) * (.55 + .45 * R_.random()), c[2] + r * math.cos(a))); M = Matrix.Rotation(R_.random() * 6, 3, 'X') @ Matrix.Rotation(R_.random() * 6, 3, 'Y'); V = [tuple(q + M @ Vector((x, y_, z)) * .082) for x in (-1, 1) for y_ in (-1, 1) for z in (-1, 1)]; maglia('z', V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], zu, False)
# the chocolate pot: a porcelain cockatiel, seen from its side
c = dove(183, 3.05, TV); e = Vector(dove(183 + 90, 1)); P = lambda u, y, w=0: tuple(Vector(c) + e * u + Vector((0, y, 0)) + Vector(c).normalized().cross(Vector((0, 1, 0))).cross(Vector((0, 1, 0))) * -w if 0 else Vector(c) + e * u + Vector((0, y, 0)) - Vector((c[0], 0, c[2])).normalized() * w); gri = mat('ali', '#a9b0b2', .15); gia = mat('testa', '#fbe08a', .14); ara = mat('guancia', '#f07a2a', .25)
tornio([(0, 0), (.50, 0), (.56, .08), (.40, .16), (.78, .46), (.90, .86), (.78, 1.28), (.54, 1.58), (.40, 1.74)], c, porc, 48); tornio([(.55, .04), (.575, .08), (.55, .12)], c, oro, 48); tornio([(.415, 1.70), (.45, 1.73), (.415, 1.76)], c, oro, 40); palla(P(.05, 2.02), .47, gia, n=30)
[palla(P(.20, 1.97, s * .38), .135, ara, n=16) for s in (-1, 1)]; [palla(P(.30, 2.16, s * .34), .085, mat('occhi', '#14100e', .08), n=14) for s in (-1, 1)]; tubo([P(.44, 2.06), P(.66, 2.02), P(.82, 1.86), P(.86, 1.74)], [.13, .11, .07, .045], mat('becco', '#d9cdb8', .2))
for i in range(5): t = (i - 1.5) * .20; tubo([P(.16 - .10 * i, 2.40), P(.10 - .16 * i, 2.74 + .05 * (2 - abs(i - 2))), P(-.10 - .22 * i, 3.00 + .07 * (2 - abs(i - 2))), P(-.22 - .25 * i, 3.16 + .05 * (2 - abs(i - 2)))], [.05, .062, .045, .012], gia)
[palla(P(-.10, 1.02, s * .56), .58, gri, 1.0, .88, .42, 24, Matrix.Rotation(math.radians(183), 3, 'Y')) for s in (-1, 1)]; tubo([P(-.50, 1.52), P(-1.02, 1.62), P(-1.30, 1.26), P(-1.16, .84), P(-.78, .62)], [.07, .085, .09, .08, .06], oro, 12); tubo([P(.72, .74), P(1.04, .92), P(1.18, 1.30), P(1.36, 1.56)], [.20, .15, .11, .09], porc, 14); tubo([P(1.35, 1.55), P(1.38, 1.59)], [.105, .10], oro, 14)
# a plate with the biscuits, and the wafers in a glass
c = dove(236, 2.1, TV); piatto(c, 1.25)
for i in range(4): a = i * .5; q = (c[0] + .32 + .05 * math.sin(i * 3), c[1] + .10 + .175 * i, c[2] - .18 + .05 * math.cos(i * 2)); tornio([(0, 0), (.46, 0), (.50, .05), (.48, .14), (0, .15)], q, mat('frolla%d' % (i % 2), ('#dfa357', '#8a5230')[i % 2], .8), 26); tornio([(0, .15), (.46, .15), (.47, .17), (0, .175)], q, pa2, 26)
q = (c[0] - .42, c[1] + .05, c[2] + .30); tornio([(0, 0), (.26, 0), (.30, .1), (.34, .9), (.33, .9), (.29, .12), (0, .06)], q, verde, 30)
for i in range(6): a = i * 1.05; tubo([(q[0] + .10 * math.sin(a), q[1] + .1, q[2] + .10 * math.cos(a)), (q[0] + .30 * math.sin(a), q[1] + 1.50 + .12 * (i % 3), q[2] + .30 * math.cos(a))], .085, mat('cialde', '#dca456', .8), 12)
# the flowers: peonies, white little ones, leaves of eucalyptus
c = dove(42, 3.4, TV); tornio([(0, 0), (.44, 0), (.58, .3), (.62, .8), (.40, 1.34), (.36, 1.55), (.44, 1.66), (.38, 1.64), (.3, 1.5)], c, porc, 40); tornio([(.60, .46), (.632, .62), (.632, .74), (.61, .9)], c, blu, 40); tornio([(.435, 1.64), (.46, 1.665), (.43, 1.69)], c, oro, 40)
for i in range(13):
    a, r = i * 2.4, .28 + .82 * math.sqrt(i / 13); q = Vector((c[0] + r * math.sin(a), c[1] + 2.72 - .55 * (r / 1.1) ** 2 + .1 * (i % 3), c[2] + r * math.cos(a))); m = mat('pet%d' % (i % 4), ('#f5a3ae', '#f9cfca', '#fff3e8', '#ee7389')[i % 4], .7, em=.34); su = (q - Vector((c[0], c[1] + 1.3, c[2]))).normalized(); palla(tuple(q), .17, m, n=12); x = su.orthogonal().normalized(); y_ = su.cross(x)
    for k, (n, l, al) in enumerate(((5, .26, .9), (7, .34, .45), (8, .40, .05))):
        for j in range(n): b = j * 2 * PI / n + k; d = (x * math.cos(b) + y_ * math.sin(b)) + su * al; foglia(tuple(q - su * .08), d, l, .17, m, tuple(su), -.35)
for i in range(26): a, e_2 = R_.random() * 6.28, .1 + .9 * R_.random(); d = Vector((math.sin(a) * math.cos(e_2), math.sin(e_2), math.cos(a) * math.cos(e_2))); foglia((c[0] + d.x * .35, c[1] + 1.8 + d.y * .4, c[2] + d.z * .35), d, 1.0 + .5 * R_.random(), .15, mat('euc%d' % (i % 2), ('#8fb09a', '#5f9462')[i % 2], .6, em=.10), curva=.3)
for i in range(22): a, r = R_.random() * 6.28, .5 + .8 * R_.random(); palla((c[0] + r * math.sin(a), c[1] + 2.35 + .75 * R_.random(), c[2] + r * math.cos(a)), .065, mat('bianchi', '#fffaf2', .7), n=8)

# ---------- the light ----------
l = bpy.data.lights.new('sole', 'SUN'); l.energy = 5.5; l.color = (1., .80, .55); l.angle = math.radians(1.2); o = bpy.data.objects.new('sole', l); sc.collection.objects.link(o); o.rotation_euler = B(-.314, .545, .778).to_track_quat('Z', 'Y').to_euler()
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; b_ = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); b_.inputs[0].default_value = (.95, .90, .82, 1); b_.inputs[1].default_value = .30
ca = bpy.data.cameras.new('c'); ca.type = 'PANO'
try: ca.panorama_type = 'EQUIRECTANGULAR'
except Exception: ca.cycles.panorama_type = 'EQUIRECTANGULAR'
ca.dof.use_dof = True; ca.dof.focus_distance = 1.75; ca.dof.aperture_fstop = ca.lens * 1e-3 / (2 * .060); ca.clip_start = .01; ca.clip_end = 400; o = bpy.data.objects.new('c', ca); sc.collection.objects.link(o); o.location = B(0, .11, 0); o.rotation_euler = (PI / 2, 0, 0); sc.camera = o
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = CAMP; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .03; sc.cycles.max_bounces = 7; sc.cycles.diffuse_bounces = 4; sc.cycles.sample_clamp_indirect = 6; sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False
try: sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'
except Exception as e: print('RISULTATO no denoiser', e)
sc.view_settings.view_transform = 'Raw'; sc.render.resolution_x = LARGO; sc.render.resolution_y = LARGO // 2; sc.render.resolution_percentage = 100; sc.render.image_settings.file_format = 'OPEN_EXR'; sc.render.image_settings.color_mode = 'RGB'; sc.render.filepath = os.path.join(OUT, 'caffe.exr'); bpy.ops.render.render(write_still=True)

# ---------- the same colours as the game (core.js), then the two pictures ----------
A = np.asarray(oiio.ImageBuf(os.path.join(OUT, 'caffe.exr')).get_pixels(oiio.FLOAT))[..., :3]
def schermo(c, ex):
    c = np.maximum(c, 0) * 1.08 * ex / .6; M1 = np.array([[.59719, .35458, .04823], [.07600, .90834, .01566], [.02840, .13383, .83777]]); M2 = np.array([[1.60475, -.53108, -.07367], [-.10208, 1.10813, -.00605], [-.00327, -.07276, 1.07602]]); v = c @ M1.T; v = (v * (v + .0245786) - .000090537) / (v * (.983729 * v + .4329510) + .238081); v = np.clip(v @ M2.T, 0, 1); l = (v @ [.2126, .7152, .0722])[..., None]; v = np.maximum(l + (v - l) * 1.16, 0) * [1.02, 1., .97]; v = np.clip(v, 0, 1); return np.where(v <= .0031308, v * 12.92, 1.055 * v ** (1 / 2.4) - .055)
I = schermo(A, float(os.environ.get('ESPO', .74))); print('RISULTATO', A.shape, 'mean', A.mean((0, 1)).round(3), I.mean((0, 1)).round(3))
def scrivi(nome, I, w, h): b = oiio.ImageBuf(oiio.ImageSpec(I.shape[1], I.shape[0], 3, oiio.FLOAT)); b.set_pixels(oiio.ROI(0, I.shape[1], 0, I.shape[0], 0, 1, 0, 3), np.ascontiguousarray(I.astype(np.float32))); r = oiio.ImageBufAlgo.resize(b, '', 0, oiio.ROI(0, w, 0, h, 0, 1, 0, 3)); r.set_write_format(oiio.UINT8); r.write(os.path.join(OUT, nome))
H = I.shape[0]; scrivi('fascia.png', I[round(H * 12 / 180):round(H * 102 / 180)], 2048, 512); scrivi('giro.png', I, 512, 256); print('RISULTATO fatto')
