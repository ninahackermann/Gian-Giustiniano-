"""La nave rompighiaccio di «Fuga sul ghiaccio» (game/fuga.js): legno, verde petrolio, panna e ottone; la poppa si apre e fa da rampa, il ponte e' libero. Disegno originale.
Misure vere, in metri: x di lato, f = in avanti (-y di Blender), h = in su dall'acqua; l'origine e' dove comincia la rampa. python nave.py -- cartella  ->  nave.blend, poi modelli.py -- cartella_js 99999 nave.blend"""
import bpy, bmesh, sys, os, math, random
from math import pi, sin, cos, radians
from mathutils import Vector as V, Matrix
from mathutils.bvhtree import BVHTree
W = sys.argv[sys.argv.index('--') + 1]; os.makedirs(W, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); TAU = 2 * pi; R_ = random.Random(7)
def mat(nome, c, r=.5, m=0., tinta='', e=0.):
    a = bpy.data.materials.new(nome); a.use_nodes = True; p = a.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*c, 1); p.inputs['Roughness'].default_value = r; p.inputs['Metallic'].default_value = m; p.inputs['Emission Strength'].default_value = e
    n = a.node_tree.nodes.new('ShaderNodeVertexColor'); n.layer_name = 'Col'; a['tinta'] = tinta; a['base'] = c; a['luce'] = e; return a
PETROLIO = mat('petrolio', (.022, .115, .125), .42); PANNA = mat('panna', (.80, .71, .55), .5); OTTONE = mat('ottone', (.78, .47, .15), .26, 1.); RUGGINE = mat('carena', (.20, .035, .022), .6); SCURO = mat('scuro', (.025, .028, .032), .5)
LEGNI = [mat('legno%d' % i, c, .55) for i, c in enumerate([(.34, .175, .078), (.40, .215, .098), (.29, .145, .064), (.37, .195, .088)])]; MOGANO = mat('mogano', (.17, .052, .022), .32); FERRO = mat('ferro', (.10, .11, .12), .45, .6); CORDA = mat('corda', (.52, .40, .24), .9)
LUCE = mat('luce', (1., .70, .34), .4, 0, '', 1.6); ORO = mat('oro', (.95, .62, .14), .35, .6); ROSSO = mat('rosso', (.50, .05, .035), .5); NEVE = mat('neve', (.86, .91, .97), .9)
COL = bpy.data.collections.new('modello_artico_nave'); bpy.context.scene.collection.children.link(COL); COL['triangoli'] = 99999
def ogg(bm, m, smusso=0., passi=2, piega=32):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if smusso: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > radians(50)], offset=smusso, segments=passi, profile=.5, affect='EDGES', clamp_overlap=True)
    me = bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('o', me); COL.objects.link(o); me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.set_sharp_from_angle(angle=radians(piega)); w = o.modifiers.new('n', 'WEIGHTED_NORMAL'); w.keep_sharp = True; w.weight = 60; return o
def box(x0, x1, f0, f1, h0, h1, m, smusso=.06, passi=1, M=None):
    x0, x1 = sorted((x0, x1)); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = V((x0 + (v.co.x + .5) * (x1 - x0), -f1 + (v.co.y + .5) * (f1 - f0), h0 + (v.co.z + .5) * (h1 - h0)))
    if smusso: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=smusso, segments=passi, profile=.5, affect='EDGES', clamp_overlap=True)
    if M: bm.transform(M)
    return ogg(bm, m)
def giro(P, n, m, M=None, piega=32, sx=1., sy=1.):
    bm = bmesh.new(); A = []
    for r, z in P: A.append([bm.verts.new((r * cos(a) * sx, r * sin(a) * sy, z)) for a in [i / n * TAU for i in range(n)]] if r > 1e-5 else [bm.verts.new((0, 0, z))])
    for a, b in zip(A, A[1:]):
        for i in range(n):
            j = (i + 1) % n; q = ([a[i], a[j]] if len(a) > 1 else [a[0]]) + ([b[j], b[i]] if len(b) > 1 else [b[0]])
            if len(q) > 2: bm.faces.new(q)
    for a, s in ((A[0], -1), (A[-1], 1)):
        if len(a) > 1: bm.faces.new(a if s > 0 else a[::-1])
    if M: bm.transform(M)
    return ogg(bm, m, piega=piega)
def tubo(P, r, m, k=6): # a rod along a line of (x, f, h)
    P = [V((x, -f, h)) for x, f, h in P]; bm = bmesh.new(); A = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); a = t.cross(V((0, 1, 0))); a = a.normalized() if a.length > .05 else V((1, 0, 0)); b = a.cross(t).normalized(); rr = r(i / (len(P) - 1)) if callable(r) else r; A.append([bm.verts.new(p + a * (rr * cos(q)) + b * (rr * sin(q))) for q in [j / k * TAU for j in range(k)]])
    for a, b in zip(A, A[1:]): [bm.faces.new((a[j], a[(j + 1) % k], b[(j + 1) % k], b[j])) for j in range(k)]
    bm.faces.new(A[0][::-1]); bm.faces.new(A[-1]); return ogg(bm, m, piega=50)
su = lambda x, f, h: Matrix.Translation((x, -f, h)); lis = lambda t: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, t))); lin = lambda P, f: next((a[1] + (b[1] - a[1]) * lis((f - a[0]) / (b[0] - a[0])) for a, b in zip(P, P[1:]) if f <= b[0]), P[-1][1])

# ================= LO SCAFO =================
PONTE = 3.4; WD = [(8, 9.7), (18, 10.6), (50, 10.6), (74, .5)]; WW = [(8, 9.0), (18, 9.9), (46, 9.9), (71, .25), (74, .25)]; HT = [(8, 5.0), (44, 5.0), (74, 9.4)]; F = [8, 11, 14, 18, 24, 30, 36, 42, 47, 51, 55, 59, 62.5, 65.5, 68, 70.3, 72.3, 74]
def punti(f): a, b, h = lin(WW, f), lin(WD, f), lin(HT, f); sp = 2.6 * lis((f - 60) / 14); return [(a * .86, -2.2, 0), (a, 0., 0), (a + (b - a) * .25, .55, 0), (a + (b - a) * .62, h * .55, sp * .45), (a + (b - a) * .86, h - 1.15, sp * .8), (b, h - 1.0, sp * .85), (b + .05, h - .12, sp), (b + .05, h, sp)]
for s in (1, -1):
    for i0, i1, m in ((0, 2, RUGGINE), (2, 4, PETROLIO), (4, 6, PANNA), (6, 7, OTTONE)):
        bm = bmesh.new(); T = [[bm.verts.new((s * x, -(f + d), h)) for x, h, d in punti(f)[i0:i1 + 1]] for f in F]
        for a, b in zip(T, T[1:]): [bm.faces.new((a[j], a[j + 1], b[j + 1], b[j])[::s]) for j in range(i1 - i0)]
        o = ogg(bm, m, piega=40); me = o.data; n = sum(p.normal.x * s for p in me.polygons)
        if n < 0: me.flip_normals()
    # inside of the bulwark, its wooden rail, the ribs that hold it up
    G = [f for f in F if f <= 62.5]; bm = bmesh.new(); T = [(bm.verts.new((s * (lin(WD, f) - .32), -f, PONTE)), bm.verts.new((s * (lin(WD, f) - .32), -f, lin(HT, f)))) for f in G]; [bm.faces.new((a[0], b[0], b[1], a[1])) for a, b in zip(T, T[1:])]; o = ogg(bm, PANNA, piega=40)
    if sum(p.normal.x * s for p in o.data.polygons) > 0: o.data.flip_normals()
    bm = bmesh.new(); T = [[bm.verts.new((s * (lin(WD, f) + d), -f, lin(HT, f) + k)) for d, k in ((-.5, .02), (-.5, .2), (.2, .2), (.2, .02))] for f in G]; [bm.faces.new((a[j], a[(j + 1) % 4], b[(j + 1) % 4], b[j])) for a, b in zip(T, T[1:]) for j in range(4)]; bm.faces.new(T[0]); ogg(bm, MOGANO, .04, 1)
    for f in range(12, 43, 5): box(s * (lin(WD, f) - .75), s * (lin(WD, f) - .28), f - .12, f + .12, PONTE, 4.9, PANNA, .04, 1)
    # the round of the stern, and the post with its lantern
    giro([(.62, 0), (.62, 3.6), (.72, 3.7), (.72, 4.0), (.5, 4.1)], 16, PETROLIO, su(s * 9.55, 8.2, 1.2)); giro([(.60, 0), (.60, .9)], 16, PANNA, su(s * 9.55, 8.2, 3.9)); giro([(.2, 0), (.16, 3.0), (.30, 3.05), (.34, 3.2)], 10, MOGANO, su(s * 9.55, 8.2, 5.2)); giro([(.30, 0), (.34, .1), (.34, .2)], 12, OTTONE, su(s * 9.55, 8.2, 8.3)); giro([(.24, 0), (.36, .25), (.36, .62), (.22, .86)], 12, LUCE, su(s * 9.55, 8.2, 8.5)); giro([(.46, 0), (.30, .28), (.08, .42), (0, .56)], 12, OTTONE, su(s * 9.55, 8.2, 9.34))
# ================= IL PONTE, a tavole =================
def tavole(f0, f1, largo, alto, passo=.95, giu=.02):
    x = -largo; n = 0
    while x < largo - .05:
        x1 = min(largo, x + passo); f = f0 - R_.random() * 3.5
        while f < f1:
            g = min(f1, f + 5.5 + R_.random() * 2.5); a = max(f, f0)
            if g > a + .1: bm = bmesh.new(); A = [bm.verts.new((u, -v, alto(v))) for u, v in ((x + giu, a + giu), (x1 - giu, a + giu), (x1 - giu, g - giu), (x + giu, g - giu))]; bm.faces.new(A); o = ogg(bm, LEGNI[R_.randrange(4)]); o.data.polygons[0].normal.z < 0 and o.data.flip_normals()
            f = g
        x = x1
box(-10.1, 10.1, 8.4, 62, 2.9, PONTE - .035, SCURO, 0); tavole(9.2, 45, 10.0, lambda f: PONTE)
# ================= LA RAMPA =================
RH = lambda f: .95 + (PONTE - .95) * min(1, max(0, f / 9.2)) ; LR = 8.5
bm = bmesh.new(); A = [[bm.verts.new((x, -f, h)) for x, h in ((-LR, RH(f) - .03), (LR, RH(f) - .03), (LR, RH(f) - .5 - .5 * f / 9.2), (-LR, RH(f) - .5 - .5 * f / 9.2))] for f in (0, 9.2)]; [bm.faces.new((A[0][j], A[0][(j + 1) % 4], A[1][(j + 1) % 4], A[1][j])) for j in range(4)]; bm.faces.new(A[0]); bm.faces.new(A[1][::-1]); ogg(bm, FERRO); tavole(.35, 9.15, LR - .35, RH, 1.1)
for s in (1, -1):
    bm = bmesh.new(); A = [[bm.verts.new((s * (LR - .36 + d), -f, RH(f) + k)) for d, k in ((0, -.02), (0, .26), (.42, .26), (.42, -.3))] for f in (.02, 9.15)]; [bm.faces.new((A[0][j], A[0][(j + 1) % 4], A[1][(j + 1) % 4], A[1][j])) for j in range(4)]; bm.faces.new(A[0]); bm.faces.new(A[1][::-1]); ogg(bm, OTTONE, .05, 1)
    tubo([(s * (LR + .05), .6, RH(.6) + .2), (s * 8.95, 3.6, 3.6), (s * 9.3, 6.2, 5.6), (s * 9.45, 8.0, 7.4)], .085, CORDA)
for i in range(6): f = 1.0 + i * 1.45; box(-LR + .5, LR - .5, f - .07, f + .07, RH(f) - .05, RH(f) + .075, OTTONE, .03, 1, None)
box(-LR, LR, -.12, .32, RH(0) - .28, RH(0) + .02, OTTONE, .08)
# ================= IL CASTELLO =================
def oblo(x, f, h, r, verso='f', s=1): # a round window with a brass rim: verso f = looks astern, x = looks to the side
    M = su(x, f, h) @ (Matrix.Rotation(pi / 2, 4, 'X').inverted() if verso == 'f' else Matrix.Rotation(s * pi / 2, 4, 'Y')); giro([(r * 1.34, -.05), (r * 1.34, .10), (r * 1.16, .17), (r, .12), (r, .02)], 14, OTTONE, M, 40); giro([(r * 1.02, .03), (0, .06)], 12, LUCE, M)
def finestra(x, f, h, l, a, verso='f', s=1):
    if verso == 'f': box(x - l / 2 - .14, x + l / 2 + .14, f - .12, f + .06, h - a / 2 - .14, h + a / 2 + .14, MOGANO, .04, 1); box(x - l / 2, x + l / 2, f - .17, f - .05, h - a / 2, h + a / 2, LUCE, .03, 1); box(x - .04, x + .04, f - .2, f - .1, h - a / 2, h + a / 2, MOGANO, 0)
    else: box(x - .06, x + .12 * s, f - l / 2 - .14, f + l / 2 + .14, h - a / 2 - .14, h + a / 2 + .14, MOGANO, .04, 1); box(x, x + .17 * s, f - l / 2, f + l / 2, h - a / 2, h + a / 2, LUCE, .03, 1)
def ringhiera(P, h=1.05): # posts, and two rails
    for k in (.55, 1.): tubo([(x, f, z + h * k) for x, f, z in P], .055 if k < 1 else .085, OTTONE if k == 1 else PANNA)
    for a, b in zip(P, P[1:]):
        n = max(1, round(math.dist(a, b) / 1.7))
        for i in range(n + 1): p = [a[j] + (b[j] - a[j]) * i / n for j in range(3)]; tubo([(p[0], p[1], p[2]), (p[0], p[1], p[2] + h)], .05, PANNA, 5)
box(-8.4, 8.4, 45, 60, PONTE - .1, 7.5, PANNA, .5, 4); box(-8.75, 8.75, 44.5, 60.4, 7.4, 7.68, MOGANO, .1); box(-8.46, 8.46, 44.94, 60.06, 3.3, 4.15, PETROLIO, .5, 4)
box(-6.3, 6.3, 47.5, 58.5, 7.6, 11.0, PANNA, .45, 4); box(-6.7, 6.7, 47.0, 59.0, 10.9, 11.16, MOGANO, .1); box(-4.3, 4.3, 49.0, 56.0, 11.1, 14.1, PANNA, .5, 4); box(-5.0, 5.0, 48.2, 56.8, 14.0, 14.3, PETROLIO, .14); box(-4.8, 4.8, 48.4, 56.6, 14.26, 14.42, NEVE, .08)
for s in (1, -1):
    for x in (3.6, 6.2): oblo(s * x, 45, 5.75, .62)
    for f in (47.5, 51, 54.5, 58): oblo(s * 8.4, f, 5.75, .55, 'x', s)
    for x in (1.6, 4.5): finestra(s * x, 47.5, 9.35, 2.1, 1.35)
    for f in (50, 53, 56): finestra(s * 6.3, f, 9.35, 1.9, 1.35, 'x', s)
    finestra(s * 2.7, 49, 12.75, 1.9, 1.3)
    for f in (50.9, 54.1): finestra(s * 4.3, f, 12.75, 1.9, 1.3, 'x', s)
    ringhiera([(s * .0, 44.7, 7.68), (s * 8.5, 44.7, 7.68), (s * 8.5, 60.2, 7.68)]); ringhiera([(s * 0., 47.2, 11.16), (s * 6.5, 47.2, 11.16), (s * 6.5, 58.8, 11.16)])
    # a cowl, a lifeboat on its davits
    tubo([(s * 7.4, 46.2, 7.6), (s * 7.4, 46.2, 9.2), (s * 7.4, 46.1, 9.7), (s * 7.4, 45.7, 10.05), (s * 7.4, 45.2, 10.1)], lambda t: .42 + .42 * max(0, t - .55) / .45, PANNA, 12); giro([(.80, 0), (.72, .06), (0, .02)], 12, ROSSO, su(s * 7.4, 45.17, 10.1) @ Matrix.Rotation(pi / 2, 4, 'X').inverted().inverted())
    bm = bmesh.new(); B = [(t, .98 * max(0, 1 - abs(t) ** 3.2) ** .5) for t in [-1 + i / 7 for i in range(15)]]; T = [[bm.verts.new((s * 9.0 + 1.05 * w * cos(a), -(52.6 + 3.4 * t), 9.3 + .95 * w * sin(a) * (1 if a < 0 else .25) + .25 * t * t)) for a in [-pi + j / 9 * pi for j in range(10)]] for t, w in B]; [bm.faces.new((a[j], a[j + 1], b[j + 1], b[j])) for a, b in zip(T, T[1:]) for j in range(9)]; [bm.faces.new((a[0], b[0], b[9], a[9])) for a, b in zip(T, T[1:])]; ogg(bm, PANNA, piega=40)
    tubo([(s * 9.0 + s * 0, 52.6 - 3.4 + i * .97, 9.34 + .25 * ((i * .97 - 3.4) / 3.4) ** 2) for i in range(8)], .14, MOGANO, 6)
    for f in (50.4, 54.8): tubo([(s * 7.9, f, 7.7), (s * 7.95, f, 10.4), (s * 8.3, f, 11.2), (s * 9.0, f, 11.3)], .12, OTTONE); tubo([(s * 9.0, f, 11.3), (s * 9.0, f, 9.5)], .05, CORDA, 5)
# the door, with its lamp, and the name of the ship in brass
box(-1.55, 1.55, 44.86, 45.1, 3.4, 6.7, MOGANO, .12); [box(s * .06, s * 1.3, 44.78, 44.95, 3.55, 6.45, LEGNI[1], .1) for s in (1, -1)]; [oblo(s * .7, 44.8, 5.7, .33) for s in (1, -1)]
cu = bpy.data.curves.new('t', 'FONT'); cu.body = 'PULLI'; cu.size = 1.28; cu.extrude = .06; cu.bevel_depth = .02; cu.align_x = 'CENTER'; cu.resolution_u = 3; to = bpy.data.objects.new('t', cu); bpy.context.scene.collection.objects.link(to); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(to.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(to); bm = bmesh.new(); bm.from_mesh(me); bm.transform(su(0, 44.42, 7.98) @ Matrix.Rotation(pi, 4, 'Z') @ Matrix.Rotation(pi / 2, 4, 'X')); SCRITTA = bm; box(-2.7, 2.7, 44.48, 44.66, 7.72, 9.14, MOGANO, .09); box(-2.82, 2.82, 44.54, 44.70, 7.62, 9.24, OTTONE, .07)
# ================= IL FUMAIOLO =================
FU = su(0, 59.2, 11.0) @ Matrix.Rotation(radians(-7), 4, 'X'); giro([(2.0, -.4), (2.0, 6.0)], 28, PANNA, FU, sx=1, sy=1.28); giro([(2.03, 6.0), (2.03, 7.0)], 28, OTTONE, FU, sx=1, sy=1.28); giro([(2.0, 7.0), (2.0, 9.6), (2.22, 9.7), (2.22, 10.0), (1.8, 10.05), (1.7, 8.6), (0, 8.5)], 28, PETROLIO, FU, sx=1, sy=1.28)
for s in (1, -1): giro([(.34, 0), (.34, 10.6), (.48, 10.7), (.48, 11.0), (.3, 11.05), (0, 10.9)], 10, OTTONE, FU @ Matrix.Translation((s * 2.5, 1.4, 0)))
for k in range(7): # an ear of millet in gold
    for s in (1, -1): giro([(0, -.52), (.20, -.25), (.25, .05), (.15, .34), (0, .52)], 8, ORO, FU @ Matrix.Translation((s * (.36 + .05 * (k % 2)), 2.56 - .0 * k, 1.5 + k * .52)) @ Matrix.Rotation(s * radians(-28), 4, 'Y') @ Matrix.Scale(.5, 4, (0, 1, 0)))
giro([(0, -.5), (.2, -.2), (.24, .1), (0, .6)], 8, ORO, FU @ Matrix.Translation((0, 2.58, 5.25)) @ Matrix.Scale(.5, 4, (0, 1, 0)))
# ================= L'ALBERO, la coffa, le luci =================
giro([(.42, 0), (.34, 8), (.20, 17), (.05, 17.4)], 12, MOGANO, su(0, 52, 14.2)); giro([(.9, 0), (1.25, .15), (1.38, 1.5), (1.46, 1.6), (1.3, 1.62), (1.2, .3), (0, .3)], 16, LEGNI[1], su(0, 52, 23.2)); [giro([(1.34 + .05 * i, 0), (1.34 + .05 * i, .14)], 16, OTTONE, su(0, 52, 23.6 + .65 * i)) for i in (0, 1)]
tubo([(-4.4, 52, 27.4), (4.4, 52, 27.4)], .13, MOGANO); tubo([(0, 52, 31.2), (0, 52, 32.2)], .07, OTTONE); giro([(.22, 0), (.32, .2), (.32, .5), (.18, .7)], 10, LUCE, su(0, 52, 32.1))
def festone(a, b, n, giu):
    P = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t - giu * 4 * t * (1 - t)) for t in [i / n for i in range(n + 1)]]; tubo(P, .045, SCURO, 4); [giro([(0, -.26), (.18, -.08), (.12, .12), (0, .22)], 5, LUCE, su(x, f, h - .24)) for x, f, h in P[1:-1]]
for s in (1, -1): festone((s * 4.3, 52, 27.3), (s * 9.55, 8.2, 9.8), 20, 4.0); tubo([(0, 52, 30.5), (s * 6.4, 58.5, 11.3)], .05, SCURO, 4); tubo([(0, 52, 30.8), (0, 72, 9.6)], .05, SCURO, 4) if s > 0 else None
# ================= SUL PONTE: l'argano, le corde, le casse, i barili =================
for s in (1, -1):
    giro([(.55, 0), (.55, .18), (.32, .32), (.30, .75), (.55, .95), (.55, 1.1), (0, 1.16)], 14, OTTONE if s > 0 else FERRO, su(s * 8.6, 13, PONTE))
    for i in range(3): bm = bmesh.new(); r, h = .75 - .06 * i, .12 + .2 * i; T = [[bm.verts.new((s * 8.3 + (r + .11 * cos(q)) * cos(a), -(40.6 + 0) + (r + .11 * cos(q)) * sin(a), PONTE + h + .11 * sin(q))) for q in [j / 6 * TAU for j in range(6)]] for a in [k / 16 * TAU for k in range(16)]]; [bm.faces.new((T[k][j], T[k][(j + 1) % 6], T[(k + 1) % 16][(j + 1) % 6], T[(k + 1) % 16][j])) for k in range(16) for j in range(6)]; ogg(bm, CORDA, piega=60)
    for x, f, l, h in ((8.3, 43.2, 1.5, 1.3), (6.7, 43.6, 1.1, 1.0), (8.5, 43.3, 1.1, 2.2)): box(s * x - l / 2, s * x + l / 2, f - l / 2, f + l / 2, PONTE + (1.3 if h > 2 else 0), PONTE + h, LEGNI[(int(x * 7) + (s > 0)) % 4], .07)
    giro([(.48, 0), (.60, .3), (.64, .6), (.60, .9), (.48, 1.2), (0, 1.18)], 14, LEGNI[2], su(s * 5.5, 44.0, PONTE)); [giro([(r, 0), (r, .1)], 14, FERRO, su(s * 5.5, 44.0, PONTE + h)) for r, h in ((.60, .22), (.60, .88))]
    # bow: the anchor's winch and a heap of snow, for who sees her from the front
box(-1.6, 1.6, 63, 65.4, PONTE + 1.2, PONTE + 2.6, FERRO, .2); tavole(60, 66, 5.4, lambda f: PONTE + 1.3)
for x0, x1, f0, f1, h, a in ((-8.2, 8.2, 44.8, 47.2, 7.68, .0), ): pass
# ================= LA LUCE DEL CIELO, negli angoli meno =================
ogg(SCRITTA, OTTONE, piega=40)
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); NG = 110; g_ = [V((math.sqrt(1 - z * z) * cos(a), math.sqrt(1 - z * z) * sin(a), z)) for z, a in [(1 - 2 * (i + .5) / NG, i * 2.39996) for i in range(NG)]]
vs, fs = [], []
for o in COL.objects: me = o.evaluated_get(dg).to_mesh(); n = len(vs); vs += [v.co.copy() for v in me.vertices]; fs += [[n + i for i in p.vertices] for p in me.polygons]
T = BVHTree.FromPolygons(vs, fs)
for o in COL.objects:
    me = o.data; ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); B = me.materials[0]['base']; L = me.materials[0]['luce'] > 0
    for v in me.vertices:
        if L: ca.data[v.index].color = (*B, 1); continue
        N_ = v.normal; q = v.co + N_ * .04; su_ = tot = 0.
        for d in g_:
            c = d.dot(N_)
            if c <= .03: continue
            w = max(0, c * (.62 + .38 * d.z)); tot += w; h = T.ray_cast(q, d, 9.); su_ += w * (1. if d.z > -.05 else .62) if h[0] is None else w * .34 * min(1, h[3] / 9.)
        ao = min(1, su_ / max(tot, 1e-4) * 1.12); k = .94 + .12 * R_.random() if me.materials[0].name.startswith('legno') and v.index == 0 else None; ca.data[v.index].color = (*[x * (.30 + .70 * ao) for x in B], 1)
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/nave.blend', compress=True); print('RISULTATO', len(COL.objects), 'oggetti', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in COL.objects), 'triangoli')
