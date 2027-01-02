"""Le macchine del deserto: la mietitrice del miglio d'oro e la libellula volante (game/verme.js). Smalto turchese sbiadito dal sole, panna, ottone e legno. Disegno originale.
Metri veri: x di lato, f = in avanti (-y di Blender), h = in su; l'origine e' a terra sotto il centro (mietitrice) o fra le ali (libellula). python macchine.py -- cartella -> macchine.blend, poi modelli.py"""
import bpy, bmesh, sys, os, math, random
from math import pi, sin, cos, radians
from mathutils import Vector as V, Matrix, noise
from mathutils.bvhtree import BVHTree
W = sys.argv[sys.argv.index('--') + 1]; os.makedirs(W, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); TAU = 2 * pi; R_ = random.Random(11)
def mat(nome, c, r=.5, m=0., tinta='', e=0., a=1., coat=0.):
    q = bpy.data.materials.new(nome); q.use_nodes = True; p = q.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*c, 1); p.inputs['Roughness'].default_value = r; p.inputs['Metallic'].default_value = m; p.inputs['Emission Strength'].default_value = e; p.inputs['Alpha'].default_value = a; p.inputs['Coat Weight'].default_value = coat
    n = q.node_tree.nodes.new('ShaderNodeVertexColor'); n.layer_name = 'Col'; q['tinta'] = tinta; q['base'] = c; q['luce'] = e; return q
TURCO = mat('turchese', (.105, .36, .345), .46); PANNA = mat('panna', (.74, .63, .44), .55); OTTONE = mat('ottone', (.80, .47, .14), .28, 1.); FERRO = mat('ferro', (.115, .10, .09), .55, .5); SCURO = mat('scuro', (.03, .028, .026), .5); LEGNO = [mat('legno%d' % i, c, .65) for i, c in enumerate([(.36, .20, .095), (.43, .25, .125), (.30, .165, .078)])]
LUCE = mat('luce', (1., .66, .28), .4, 0, '', 1.5); MIGLIO = mat('miglio', (.95, .56, .10), .5, .25); VETRO = mat('vetro', (.62, .86, .84), .08, 0., '', 0., .26); TELA = mat('tela', (.62, .48, .30), .95); RUGGINE = mat('ruggine', (.30, .115, .045), .8); SMERALDO = mat('smeraldo', (.020, .17, .135), .22, .35); LENTE = mat('lente', (.10, .42, .36), .06, .1, '', 0., .62)
COL = None; PEZZO = ''; BELLI = (LUCE, VETRO, LENTE)
def modello(nome, tri=99999):
    global COL; COL = bpy.data.collections.new('modello_' + nome); bpy.context.scene.collection.children.link(COL); COL['triangoli'] = tri
def perno(nome, x, f, h): e = bpy.data.objects.new('perno_' + nome, None); e.location = (x, -f, h); COL.objects.link(e)
def ogg(bm, m, smusso=0., passi=2, piega=32):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if smusso: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > radians(50)], offset=smusso, segments=passi, profile=.5, affect='EDGES', clamp_overlap=True)
    me = bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('o', me); COL.objects.link(o); me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.set_sharp_from_angle(angle=radians(piega)); w = o.modifiers.new('n', 'WEIGHTED_NORMAL'); w.keep_sharp = True; w.weight = 60
    if PEZZO: o['pezzo'] = PEZZO
    return o
def box(x0, x1, f0, f1, h0, h1, m, smusso=.05, passi=1, M=None):
    x0, x1 = sorted((x0, x1)); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = V((x0 + (v.co.x + .5) * (x1 - x0), -f1 + (v.co.y + .5) * (f1 - f0), h0 + (v.co.z + .5) * (h1 - h0)))
    if smusso: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=smusso, segments=passi, profile=.5, affect='EDGES', clamp_overlap=True)
    if M: bm.transform(M)
    return ogg(bm, m)
def giro(P, n, m, M=None, piega=32, sx=1., sy=1., chiudi=True):
    bm = bmesh.new(); A = []
    for r, z in P: A.append([bm.verts.new((r * cos(a) * sx, r * sin(a) * sy, z)) for a in [i / n * TAU for i in range(n)]] if r > 1e-5 else [bm.verts.new((0, 0, z))])
    for a, b in zip(A, A[1:]):
        for i in range(n):
            j = (i + 1) % n; q = ([a[i], a[j]] if len(a) > 1 else [a[0]]) + ([b[j], b[i]] if len(b) > 1 else [b[0]])
            if len(q) > 2: bm.faces.new(q)
    for a, s in ((A[0], -1), (A[-1], 1)):
        if len(a) > 1 and chiudi: bm.faces.new(a if s > 0 else a[::-1])
    if M: bm.transform(M)
    return ogg(bm, m, piega=piega)
def tubo(P, r, m, k=6, chiudi=True):
    P = [V((x, -f, h)) for x, f, h in P]; bm = bmesh.new(); A = []; a = None
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); q0 = t.cross(V((0, 1, 0))) if a is None else a - t * a.dot(t); a = q0.normalized() if q0.length > .05 else V((1, 0, 0)); b = a.cross(t).normalized(); rr = r(i / (len(P) - 1)) if callable(r) else r; A.append([bm.verts.new(p + a * (rr * cos(q)) + b * (rr * sin(q))) for q in [j / k * TAU for j in range(k)]])
    for a_, b_ in zip(A, A[1:]): [bm.faces.new((a_[j], a_[(j + 1) % k], b_[(j + 1) % k], b_[j])) for j in range(k)]
    if chiudi: bm.faces.new(A[0][::-1]); bm.faces.new(A[-1])
    return ogg(bm, m, piega=50)
su = lambda x, f, h: Matrix.Translation((x, -f, h)); ASSE = Matrix.Rotation(pi / 2, 4, 'Y'); AV = Matrix.Rotation(pi / 2, 4, 'X') # ASSE: the lathe's axis across; AV: pointing ahead

def sup(a, rx, ry, e): c, s = cos(a), sin(a); return rx * math.copysign(abs(c) ** (2 / e), c), ry * math.copysign(abs(s) ** (2 / e), s)
def scocca(S, n, m, chiudi=True, piega=40): # a hull: sections (f, x, h, half width, half height, how square); m: a material, or which one for an angle
    righe = {}
    for i in range(n): righe.setdefault(m if not callable(m) else m((i + .5) / n * TAU), []).append(i)
    for mm, I in righe.items():
        bm = bmesh.new(); A = [[bm.verts.new((x + sup(j / n * TAU, rx, ry, e)[0], -f, h + sup(j / n * TAU, rx, ry, e)[1])) for j in range(n)] for f, x, h, rx, ry, e in S]
        for a, b in zip(A, A[1:]): [bm.faces.new((a[j], a[(j + 1) % n], b[(j + 1) % n], b[j])) for j in I]
        if chiudi and len(I) == n: bm.faces.new(A[0]); bm.faces.new(A[-1])
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); o = ogg(bm, mm, piega=piega); me = o.data; c = sum((v.co for v in me.vertices), V()) / max(1, len(me.vertices)); hm = sum(q[2] for q in S) / len(S)
        if sum(p.area * p.normal.dot(p.center - V((0, p.center.y, hm))) for p in me.polygons) < 0: me.flip_normals()
def chiodi(P, r, m=None): # rivets
    for x, f, h, nx, nf, nh in P: n = V((nx, -nf, nh)).normalized(); giro([(r, -.01), (r * .8, r * .45), (0, r * .7)], 5, m or OTTONE, su(x, f, h) @ n.to_track_quat('Z', 'Y').to_matrix().to_4x4(), piega=80, chiudi=False)
def oblo(M, r, luce=True): giro([(r * 1.28, 0), (r * 1.28, .07), (r * 1.05, .12), (r, .05)], 14, OTTONE, M, chiudi=False); giro([(r * 1.02, .045), (0, .06)], 12, LUCE if luce else SCURO, M, chiudi=False)

# =============================================================== LA MIETITRICE ===============================================================
modello('dune_mietitrice', 13500)
for s in (1, -1): box(s * 2.2, s * 2.72, -9.2, 5.6, 1.78, 2.36, FERRO, .07)
for f in (-8.9, -7.0, -3.6, 0, 3.0, 5.2): box(-2.3, 2.3, f - .16, f + .16, 1.86, 2.24, FERRO, .04)
def ruota(R, L, x, f, h, n): # a steel wheel for the sand: broad, with chevrons
    M = su(x, f, h) @ ASSE; giro([(R - .42, -L / 2), (R - .08, -L / 2 + .03), (R, -L / 2 + .16), (R, L / 2 - .16), (R - .08, L / 2 - .03), (R - .42, L / 2)], 26, FERRO, M, chiudi=False, piega=50)
    for s in (1, -1): giro([(R - .40, s * (L / 2 - .02)), (R - .46, s * (L / 2 - .30)), (R * .42, s * (L / 2 - .46)), (R * .36, s * (L / 2 - .24))][::s], 22, PANNA, M, chiudi=False, piega=40); giro([(R * .37, s * (L / 2 - .26)), (R * .30, s * (L / 2 + .02)), (R * .16, s * (L / 2 + .12)), (0, s * (L / 2 + .14))][::s], 16, OTTONE, M, chiudi=False, piega=40)
    for i in range(7):
        for s in (1, -1): giro([(.13 * R, 0), (.13 * R, .03)], 10, SCURO, M @ Matrix.Translation((R * .62 * cos(i / 7 * TAU), R * .62 * sin(i / 7 * TAU), s * (L / 2 - .385) - .015)))
    for i in range(n):
        for s in (1, -1): a = (i + (.25 if s > 0 else -.25) * 0) / n * TAU; box(-.15, .15, -L * .27, L * .27, -.02, .26, FERRO, .05, 1, M @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Translation((R - .04, 0, s * L * .245)) @ Matrix.Rotation(pi / 2, 4, 'Y') @ Matrix.Rotation(pi / 2, 4, 'Z') @ Matrix.Rotation(s * .42, 4, 'Z'))
for nome, f, R, L, x, n in (('ruote_a', 2.5, 2.25, 1.75, 4.05, 13), ('ruote_p', -6.3, 1.72, 1.35, 3.75, 11)):
    perno(nome, 0, f, R + .12); PEZZO = nome
    for s in (1, -1): ruota(R, L, s * x, f, R + .12, n)
    tubo([(-x, f, R + .12), (x, f, R + .12)], .17, FERRO, 8); PEZZO = ''
# mudguards
for s in (1, -1):
    bm = bmesh.new(); T = [[bm.verts.new((s * x_, -(2.5 - (2.66 + d) * cos(a)), 2.37 + (2.66 + d) * sin(a))) for x_, d in ((2.95, 0), (5.15, 0), (5.22, -.22), (5.15, .07), (2.95, .07))] for a in [radians(14 + 152 * i / 14) for i in range(15)]]
    for a, b in zip(T, T[1:]): [bm.faces.new((a[j], a[(j + 1) % 5], b[(j + 1) % 5], b[j])) for j in range(5)]
    bm.faces.new(T[0]); bm.faces.new(T[-1]); ogg(bm, TURCO, piega=40); tubo([(s * 5.2, 2.5 - 2.72 * cos(a), 2.37 + 2.72 * sin(a)) for a in [radians(14 + 152 * i / 14) for i in range(15)]], .07, OTTONE, 5)
# the hull: a loaf of enamel, a cream belt, brass hoops with their rivets
HH, RX, RY = 4.25, 2.95, 1.95; E_ = 3.0; prof = [(-7.7, .30), (-7.62, .62), (-7.35, .84), (-6.9, .95), (-6.2, 1), (-3.2, 1), (-.2, 1), (2.4, 1), (3.3, .95), (3.9, .82), (4.2, .58), (4.28, .28)]
def fascia(a): _, y = sup(a, RX, RY, E_); return PANNA if -.62 < y < -.02 else TURCO
scocca([(f, 0, HH, RX * k, RY * k, E_) for f, k in prof], 44, fascia); [scocca([(f, 0, HH, RX * q, RY * q, E_)], 44, TURCO) for f, q in ()]
for f in (-7.7, 4.28): giro([(.9, 0), (.0, .02)], 16, OTTONE, su(0, f, HH) @ AV if f > 0 else su(0, f, HH) @ Matrix.Rotation(-pi / 2, 4, 'X'), chiudi=False)
for f in (-6.1, -4.3, -.9, .9, 2.5):
    k = 1.0; scocca([(f - .10, 0, HH, RX + .015, RY + .015, E_), (f - .09, 0, HH, RX + .07, RY + .07, E_), (f + .09, 0, HH, RX + .07, RY + .07, E_), (f + .10, 0, HH, RX + .015, RY + .015, E_)], 44, OTTONE, False)
    for d in (-.26, .26): chiodi([(sup(a, RX + .01, RY + .01, E_)[0], f + d, HH + sup(a, RX + .01, RY + .01, E_)[1], cos(a), 0, sin(a)) for a in [radians(-28 + 236 * i / 21) for i in range(22)]], .055)
for s in (1, -1): [oblo(su(s * (RX + .0), f, HH + .62) @ Matrix.Rotation(s * pi / 2, 4, 'Y'), .40) for f in (-5.2, -2.6, 0, 1.7)]
# a round hatch, pipes and a ladder on the left, sand scoops on the right
tubo([(2.9, -3.9, 3.3), (3.3, -3.9, 3.3), (3.38, -3.9, 4.4), (3.38, -3.9, 5.2), (3.0, -3.9, 5.9), (2.2, -3.6, 6.2)], .13, OTTONE, 7); tubo([(2.9, -3.4, 3.0), (3.5, -3.4, 3.1), (3.55, -1.6, 3.1), (3.5, .4, 3.1), (2.9, .4, 3.0)], .10, FERRO, 6)
for x_ in (-3.28, -2.9): pass
[tubo([(-3.14, f, 2.1), (-3.2, f, 4.4), (-2.9, f, 6.0), (-2.2, f, 6.5)], .06, OTTONE, 5) for f in (-1.05, -.35)]; [tubo([(-3.17 + .0 * i, -1.05, 2.5 + .42 * i), (-3.17, -.35, 2.5 + .42 * i)], .045, LEGNO[1], 5) for i in range(7)]
# the hopper: a heap of golden millet under glass
TR = su(0, -2.6, 6.02); giro([(2.72, -.28), (2.72, .18), (2.56, .34), (2.36, .36), (2.30, -.1)], 30, OTTONE, TR, chiudi=False); chiodi([(2.72 * cos(a), -2.6 - 2.72 * sin(a), 6.0, cos(a), -sin(a), 0) for a in [i / 18 * TAU for i in range(18)]], .07)
bm = bmesh.new(); N1, N2 = 9, 26; A = [[bm.verts.new((r * cos(a), 2.6 + r * sin(a), 6.10 + 1.50 * (1 - (r / 2.34) ** 1.7) + .11 * noise.noise(V((r * cos(a) * 1.9, r * sin(a) * 1.9, 3.)))))  for a in [j / N2 * TAU for j in range(N2)]] for r in [2.34 * (i + .02) / (N1 - 1 + .02) for i in range(N1)]]
[bm.faces.new((A[i][j], A[i][(j + 1) % N2], A[i + 1][(j + 1) % N2], A[i + 1][j])) for i in range(N1 - 1) for j in range(N2)]; bm.faces.new(A[0]); ogg(bm, MIGLIO, piega=70)
DO = [(2.44 * cos(q), .30 + 2.35 * sin(q)) for q in [radians(90 * i / 9) for i in range(10)]]; giro(DO[:-1] + [(0, 2.65)], 28, VETRO, TR, chiudi=False, piega=80)
for i in range(6): a = i / 6 * TAU; tubo([((r + .03) * cos(a), -2.6 - (r + .03) * sin(a), 6.02 + z + .02) for r, z in DO[:-1]] + [(.12 * cos(a), -2.6 - .12 * sin(a), 8.70)], .055, OTTONE, 5)
giro([(.52, 2.50), (.58, 2.62), (.50, 2.78), (.26, 2.84), (.22, 3.10), (.34, 3.16), (.30, 3.36), (0, 3.44)], 14, OTTONE, TR, chiudi=False)
# the spout that fills the sacks
tubo([(2.1, -2.6, 5.7), (3.0, -2.75, 6.1), (3.9, -3.0, 6.25), (4.7, -3.3, 6.0), (5.1, -3.5, 5.4)], .36, TURCO, 10); giro([(.36, 0), (.50, .1), (.52, .5), (.44, .55)], 12, OTTONE, su(5.1, -3.5, 5.0), chiudi=False)
# two chimneys
for s in (1, -1): FU = su(s * 1.25, -6.35, 5.6) @ Matrix.Rotation(radians(-9), 4, 'X') @ Matrix.Rotation(s * radians(4), 4, 'Y'); giro([(.50, 0), (.46, 2.9)], 14, PANNA, FU, chiudi=False); giro([(.60, -.1), (.60, .25), (.50, .3)], 14, OTTONE, FU, chiudi=False); giro([(.49, 2.7), (.50, 3.1), (.62, 3.6), (.86, 4.05), (.88, 4.2), (.74, 4.2), (.50, 3.6), (0, 3.3)], 14, OTTONE, FU, chiudi=False); giro([(.505, 1.3), (.505, 1.62)], 14, TURCO, FU, chiudi=False)
# the place of who drives: open, with a canvas roof
box(-2.15, 2.15, 3.6, 6.35, 4.05, 4.28, LEGNO[0], .04); scocca([(6.05, 0, 4.9, 2.10, .78, 3.2), (6.30, 0, 4.9, 2.06, .74, 3.2), (6.42, 0, 4.9, 1.85, .58, 3.0)], 30, TURCO); scocca([(5.98, 0, 5.62, 2.16, .10, 2), (6.46, 0, 5.62, 2.06, .10, 2)], 16, OTTONE)
for s in (1, -1): box(s * 1.98, s * 2.12, 3.7, 6.1, 4.2, 5.35, TURCO, .05); tubo([(s * 2.05, 3.7, 5.36), (s * 2.05, 6.2, 5.62)], .07, OTTONE, 6); [tubo([(s * 2.0, f, 5.3), (s * 1.9, f - .1, 7.95)], .065, OTTONE, 6) for f in (3.85, 6.1)]
bm = bmesh.new(); T = [[bm.verts.new((x, -f, 7.95 + .62 * (1 - (x / 2.5) ** 2) * (1 - ((f - 4.95) / 2.1) ** 2) - .10 * abs(sin(x * 3.1)) * (abs(f - 4.95) > 1.85))) for f in [3.05 + 3.8 * j / 8 for j in range(9)]] for x in [-2.4 + 4.8 * i / 12 for i in range(13)]]
[bm.faces.new((T[i][j], T[i + 1][j], T[i + 1][j + 1], T[i][j + 1])) for i in range(12) for j in range(8)]; bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.07); ogg(bm, PANNA, piega=60)
box(-.85, .85, 3.75, 4.5, 4.28, 4.72, LEGNO[2], .08, 2); box(-.85, .85, 3.68, 3.9, 4.7, 5.5, LEGNO[2], .08, 2); tubo([(0, 6.0, 4.9), (0, 5.55, 5.35)], .05, OTTONE, 5); giro([(.36, -.03), (.42, 0), (.36, .03)], 14, LEGNO[1], su(0, 5.5, 5.40) @ Matrix.Rotation(radians(-48), 4, 'X') @ Matrix.Translation((0, 0, 0)))
for s in (1, -1): L_ = su(s * 1.45, 6.42, 5.0) @ AV; giro([(.16, -.1), (.34, .12), (.40, .34), (.36, .40)], 14, OTTONE, L_, chiudi=False); giro([(.35, .36), (0, .42)], 12, LUCE, L_, chiudi=False)
# elevator, scoop and reel
box(-1.5, 1.5, -.35, 4.0, -.34, .34, PANNA, .08, 1, su(0, 5.9, 1.0) @ Matrix.Rotation(radians(47), 4, 'X') @ Matrix.Rotation(pi, 4, 'Z'))
CO = [(8.9, .20), (7.6, .16), (6.7, .30), (6.15, .75), (5.95, 1.45), (5.95, 2.1)]; bm = bmesh.new(); T = [[bm.verts.new((x, -f, h)) for f, h in CO] for x in [-4.75 + 9.5 * i / 10 for i in range(11)]]; [bm.faces.new((T[i][j], T[i + 1][j], T[i + 1][j + 1], T[i][j + 1])) for i in range(10) for j in range(5)]; bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.10); ogg(bm, TURCO, piega=50)
tubo([(-4.8, 5.95, 2.14), (4.8, 5.95, 2.14)], .10, OTTONE, 6)
for s in (1, -1): bm = bmesh.new(); bm.faces.new([bm.verts.new((s * 4.78, -f, h)) for f, h in CO + [(7.4, 1.9), (8.6, .9)]]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.12); ogg(bm, TURCO, piega=30); box(s * 4.55, s * 4.85, 4.2, 8.5, 2.35, 2.72, FERRO, .05); box(s * 2.5, s * 4.7, 4.3, 4.75, 2.0, 2.6, FERRO, .05)
for i in range(17): x = -4.6 + 9.2 * i / 16; giro([(.20, 0), (.14, .55), (0, 1.0)], 4, OTTONE, su(x, 8.75, .22) @ AV, sy=.5)
perno('aspo', 0, 8.3, 2.75); PEZZO = 'aspo'; AX, AF, AH, AR = 4.45, 8.3, 2.75, 2.05; tubo([(-AX - .2, AF, AH), (AX + .2, AF, AH)], .15, OTTONE, 8)
for x in (-AX, -1.5, 1.5, AX):
    tubo([(x, AF + AR * cos(a), AH + AR * sin(a)) for a in [i / 24 * TAU for i in range(25)]], .07, OTTONE, 5, False); [tubo([(x, AF, AH), (x, AF + AR * cos(a), AH + AR * sin(a))], .055, FERRO, 5) for a in [i / 6 * TAU for i in range(6)]]
for i in range(6):
    a = i / 6 * TAU; cf, ch = AF + AR * cos(a), AH + AR * sin(a); box(-AX - .15, AX + .15, cf - .10, cf + .10, ch - .10, ch + .10, LEGNO[i % 3], .03); [tubo([(x, cf, ch), (x, cf + .62 * cos(a - .5), ch + .62 * sin(a - .5))], lambda t: .045 * (1 - .6 * t), OTTONE, 4) for x in [-4.2 + 8.4 * j / 10 for j in range(11)]]
PEZZO = ''
# the platform behind, with its sacks
box(-2.7, 2.7, -9.6, -7.55, 2.36, 2.52, LEGNO[1], .04); [tubo([(s * 2.6, -9.5, 2.5), (s * 2.6, -9.5, 3.7)], .06, OTTONE, 5) for s in (1, -1)]; tubo([(-2.6, -7.7, 3.7), (-2.6, -9.5, 3.7), (2.6, -9.5, 3.7), (2.6, -7.7, 3.7)], .065, OTTONE, 6)
for x, f, r in ((-1.75, -8.6, .62), (-.45, -8.85, .58), (.85, -8.6, .64), (1.95, -8.9, .5)): giro([(r * .8, 0), (r, .2), (r * 1.06, .6), (r * .92, 1.0), (r * .72, 1.18), (r * .8, 1.34)], 12, TELA, su(x, f, 2.5), chiudi=False, piega=60); giro([(r * .74, 1.2), (r * .5, 1.42), (0, 1.55)], 10, MIGLIO, su(x, f, 2.5), chiudi=False, piega=70)
# a lantern and a parasol keep her company
tubo([(2.4, -7.6, 3.7), (2.4, -7.6, 5.2), (2.4, -8.1, 5.4)], .05, FERRO, 5); giro([(.12, .52), (.20, .40), (.20, .1), (.10, 0)], 8, LUCE, su(2.4, -8.1, 4.8), chiudi=False); giro([(.24, .5), (.08, .66), (0, .7)], 8, OTTONE, su(2.4, -8.1, 4.8), chiudi=False)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dune_libellula.py')).read()) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dune_libellula.py')) else None

# ================= sky light in the corners, and the sand that settles wherever it can =================
SABBIA = V((.60, .345, .145)); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); NG = 90; g_ = [V((math.sqrt(1 - z * z) * cos(a), math.sqrt(1 - z * z) * sin(a), z)) for z, a in [(1 - 2 * (i + .5) / NG, i * 2.39996) for i in range(NG)]]
for K in [c for c in bpy.data.collections if c.name.startswith('modello_')]:
    vs, fs = [], []; L0 = [o for o in K.objects if o.type == 'MESH']
    for o in L0:
        if o.data.materials[0] in (VETRO, LENTE): continue
        me = o.evaluated_get(dg).to_mesh(); n = len(vs); vs += [v.co.copy() for v in me.vertices]; fs += [[n + i for i in p.vertices] for p in me.polygons]
    T = BVHTree.FromPolygons(vs, fs); terra = 1 if 'mietitrice' in K.name else 0
    for o in L0:
        me = o.data; ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); M_ = me.materials[0]; B = V(M_['base']); gr = .94 + .14 * R_.random()
        for v in me.vertices:
            if M_ in BELLI: ca.data[v.index].color = (*B, 1); continue
            N_ = v.normal; q = v.co + N_ * .04; su_ = tot = 0.
            for d in g_:
                c = d.dot(N_)
                if c <= .03: continue
                w = max(0, c * (.62 + .38 * d.z)); tot += w; h = T.ray_cast(q, d, 7.); su_ += w * (1. if d.z > -.05 else .62) if h[0] is None else w * .34 * min(1, h[3] / 7.)
            ao = min(1, su_ / max(tot, 1e-4) * 1.12); c = B * gr; n1 = noise.noise(v.co * .9) * .5 + .5; n2 = noise.noise(v.co * 3.1 + V((7, 1, 3))) * .5 + .5
            if terra and M_ is not MIGLIO:
                p = max(0, min(1, (2.9 - v.co.z) / 2.9)) * .62 + max(0, N_.z) * .30 * n1 + (1 - ao) * .16; c = c.lerp(SABBIA, min(.80, p * (.55 + .9 * n2)))
                if M_ in (TURCO, PANNA): c = c.lerp(V((.27, .10, .04)), max(0, n1 * n2 - .36) * 1.9)
            ca.data[v.index].color = (*[x * (.30 + .70 * ao) for x in c], 1)
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/macchine.blend', compress=True)
for K in [c for c in bpy.data.collections if c.name.startswith('modello_')]: print('RISULTATO', K.name, len(K.objects), 'oggetti', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in K.objects if o.type == 'MESH'), 'triangoli')
