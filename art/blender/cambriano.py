"""Gli animali del mare del Cambriano (game/cambriano.js): il grande Anomalocaris, il trilobite che si appallottola, il pesce che fa i primi passi sulla terra. Disegno originale, a partire dai fossili.
Metri veri: x = a sinistra, f = in avanti (-y di Blender), h = in su. python cambriano.py -- cartella -> cambriano.blend (camb_gigante, camb_trilobite, camb_passo), poi modelli.py"""
import bpy, bmesh, sys, os, math, random
from math import pi, sin, cos, radians
from mathutils import Vector as V, Matrix, noise
from mathutils.bvhtree import BVHTree
W = sys.argv[sys.argv.index('--') + 1]; os.makedirs(W, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); TAU = 2 * pi; R_ = random.Random(7)
def mat(nome, c, r=.5, tinta=''):
    q = bpy.data.materials.new(nome); q.use_nodes = True; p = q.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*c, 1); p.inputs['Roughness'].default_value = r
    n = q.node_tree.nodes.new('ShaderNodeVertexColor'); n.layer_name = 'Col'; q['tinta'] = tinta; q['base'] = c; return q
CORPO = mat('corpo', (.70, .19, .035), .42, 'corpo'); ALA = mat('ala', (.84, .30, .055), .40, 'ala'); BRANCHIA = mat('branchia', (.30, .035, .030), .6, 'corpo'); SCUDO = mat('scudo', (.50, .085, .025), .30, 'corpo'); ARTO = mat('arto', (.76, .25, .045), .38, 'corpo'); SPINA = mat('spina', (.90, .62, .30), .35, 'corpo')
BOCCA = mat('bocca', (.86, .66, .42), .45, 'corpo'); OCCHIO = mat('occhio', (.60, .30, .04), .10, 'occhio'); CORAZZA = mat('corazza', (.33, .25, .17), .35, 'corazza'); ZAMPA = mat('zampa', (.42, .24, .12), .5, 'zampa'); OCCHIETTO = mat('occhietto', (.02, .016, .014), .1, 'corazza'); PELLE = mat('pelle', (.20, .22, .11), .45, 'pelle'); PINNA = mat('pinna', (.34, .24, .10), .5, 'pelle')
COL = None; PEZZO = ''
def modello(nome, tri=99999):
    global COL; COL = bpy.data.collections.new('modello_' + nome); bpy.context.scene.collection.children.link(COL); COL['triangoli'] = tri
def perno(nome, x, f, h): e = bpy.data.objects.new('perno_' + nome, None); e.location = (x, -f, h); COL.objects.link(e)
def B(x, f, h): return V((x, -f, h))
def ogg(bm, m, piega=42, gira=True):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    if gira: bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('o', me); COL.objects.link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    me.set_sharp_from_angle(angle=radians(piega))
    if PEZZO: o['pezzo'] = PEZZO
    return o
def griglia(F, nu, nv, m, giro=False, piega=42, su=None, gira=True): # a sheet: F(i, j) -> point; giro: closed along j
    bm = bmesh.new(); A = [[bm.verts.new(F(i, j)) for j in range(nv + (0 if giro else 1))] for i in range(nu + 1)]; n = nv if giro else nv
    for a, b in zip(A, A[1:]):
        for j in range(n): k = (j + 1) % nv if giro else j + 1; bm.faces.new((a[j], a[k], b[k], b[j]))
    o = ogg(bm, m, piega, gira)
    if su is not None and sum((p.normal.dot(su) * p.area) for p in o.data.polygons) < 0: o.data.flip_normals()
    return o
def curva(K, t): # smooth line through points (t, a, b, c...)
    i = 0
    while i < len(K) - 2 and t > K[i + 1][0]: i += 1
    a, b = K[i], K[i + 1]; p = K[max(0, i - 1)]; q = K[min(len(K) - 1, i + 2)]; h = b[0] - a[0]; x = max(0, min(1, (t - a[0]) / h)); R = []
    for k in range(1, len(a)):
        d0 = (b[k] - p[k]) / max(1e-6, b[0] - p[0]); d1 = (q[k] - a[k]) / max(1e-6, q[0] - a[0]); R.append((2 * x ** 3 - 3 * x * x + 1) * a[k] + (x ** 3 - 2 * x * x + x) * h * d0 + (-2 * x ** 3 + 3 * x * x) * b[k] + (x ** 3 - x * x) * h * d1)
    return R
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(max(0, min(1, (x - a) / (b - a))))

# ================= the giant =================
modello('camb_gigante')
K = [(-9.2, .16, .14, .10), (-8.3, .60, .44, .32), (-6, 1.04, .70, .52), (-3, 1.52, .96, .70), (0, 1.88, 1.16, .82), (2.5, 2.04, 1.26, .88), (4.2, 1.98, 1.24, .88), (5.4, 1.84, 1.16, .84), (6.6, 1.46, .94, .68), (7.35, .92, .60, .44), (7.7, .20, .14, .10)]
PASSO, FR = .88, 3.9 # the rings of its back
def corpo(a, f, k=1.): w, u, d = curva(K, f); c, s = cos(a), sin(a); return B(w * k * math.copysign(abs(c) ** .86, c), f, (u if s > 0 else d) * k * math.copysign(abs(s) ** .94, s))
S = [(7.7, .03), (7.7, 1)] + [(f, 1) for f in (7.55, 7.3, 6.95, 6.5, 6.0, 5.4, 4.8, 4.3)]
for i in range(13):
    f0 = FR - i * PASSO; S += [(f0 - PASSO * q, 1 + b) for q, b in ((.0, .0), (.30, .030), (.72, .052), (.93, .050), (.985, .022))]
S += [(FR - 13 * PASSO - .02, 1), (-8.0, 1), (-8.6, 1), (-9.2, 1), (-9.2, .03)]; NA = 26
griglia(lambda i, j: corpo(j / NA * TAU, S[i][0], S[i][1]), len(S) - 1, NA, CORPO, True, 34)
# the shield of the head, between the eyes
def scudo(i, j): r, a = i / 7, j / 22 * TAU; x = 1.22 * r * cos(a); f = 6.0 + 1.42 * r * sin(a); w, u, d = curva(K, f); z = u * math.sqrt(max(0, 1 - min(1, abs(x) / w) ** 2.15)); return B(x, f, z + .14 * (1 - r ** 4) + .012)
griglia(scudo, 7, 22, SCUDO, True, 60, V((0, 0, 1)))
# the thirteen pairs of wings: each one lies over the next, like shingles; rounded, swept back
LU = [2.5, 3.9, 4.9, 5.5, 5.8, 5.7, 5.4, 5.0, 4.5, 3.9, 3.3, 2.7, 2.1]
for lato in (1, -1):
    for i, L in enumerate(LU):
        fi = FR - (i + .45) * PASSO; w0 = curva(K, fi)[0]
        def ala(a, b, L=L, fi=fi, w0=w0, i=i):
            t, v = sin(a / 11 * pi / 2) ** .92, b / 5 - .5; c = 1.24 * (1 + .55 * sin(pi * min(1, t * 1.15)) * (L / 5.8)) * max(.0, 1 - t ** 3.4) ** .5 + .03; x = w0 * .84 + L * t; f = fi - .44 * L * t ** 1.3 - c * v; z = -.06 + .115 * L * t - .15 * L * t * t + .16 * v + .045 * sin(v * 9) * t; return B(lato * x, f, z)
        griglia(ala, 11, 5, ALA, False, 70, V((0, 0, 1)))
    # the gills: on every ring of the back a comb of thin blades
    for i in range(1, 13):
        f0 = FR - i * PASSO - .30; w, u, d = curva(K, f0)
        griglia(lambda a, b, f0=f0, w=w, u=u: (lambda x: B(lato * x, f0 - .34 * b, u * 1.03 * math.sqrt(max(0, 1 - (x / w) ** 2.1)) + .02 + .24 * b * sin(pi * min(1, .12 + .88 * (a / 9)))))(w * (.06 + .84 * a / 9)), 9, 1, BRANCHIA, False, 80, V((0, -1, 1)))
    # the fan of the tail
    for j, (fi, L, fi_) in enumerate(((-7.3, 3.5, 66), (-7.95, 3.3, 44), (-8.55, 2.9, 20))):
        q = radians(fi_); D = V((sin(q), .92, cos(q) * .86)).normalized(); N = V((cos(q), 0, -sin(q))); T = D.cross(N).normalized()
        griglia(lambda a, b, fi=fi, L=L, D=D, T=T, N=N: (lambda t, v: (lambda p: V((lato * p.x, p.y, p.z)))(V((.16, -fi, .10)) + D * (L * t) + T * (v * (.55 + .95 * sin(pi * min(1, t * .9 + .05)) ** .8) * max(.02, 1 - t ** 4.) ** .5) + N * (.16 * sin(pi * t) * (1 - 4 * v * v))))(a / 9, b / 4 - .5), 9, 4, ALA, False, 80, V((-lato * .3, 1, 1)))
# the mouth, under the head: a ring of plates like the slices of a pineapple
fb = 5.35; zb = -curva(K, fb)[2] - .02
for k in range(32):
    a = k / 32 * TAU; g = 1.13 if k % 8 == 0 else 1.; bm = bmesh.new(); L = []
    for r, z, l in ((.36, .02, .30), (.42, -.09, .42), (.74 * g, -.12, .46), (1.0 * g, -.06, .44), (1.04 * g, .05, .40)):
        L.append([bm.verts.new(B(r * cos(a + s * l * TAU / 32), fb + r * sin(a + s * l * TAU / 32), zb + z + (0 if s else -.035))) for s in (-1, 0, 1)])
    for p, q in zip(L, L[1:]): [bm.faces.new((p[j], p[j + 1], q[j + 1], q[j])) for j in (0, 1)]
    o = ogg(bm, BOCCA, 50)
    if sum(p.normal.z * p.area for p in o.data.polygons) > 0: o.data.flip_normals()
griglia(lambda i, j: B(.40 * i * cos(j / 16 * TAU), fb + .40 * i * sin(j / 16 * TAU), zb + .03), 1, 16, BRANCHIA, True, 60, V((0, 0, -1)))
# the eyes on their stalks: they turn by themselves
for lato, n in ((1, 'occhio_s'), (-1, 'occhio_d')):
    PEZZO = n; P0, P1 = V((lato * 1.42, 5.75, .42)), V((lato * 2.50, 5.95, 1.22)); perno(n, *P0); D = (P1 - P0); L = D.length; D.normalize(); A1 = D.cross(V((0, 0, 1))).normalized(); A2 = D.cross(A1)
    def gambo(i, j): t = i / 6; r = .40 - .10 * sin(pi * t) + .10 * t ** 3; a = j / 14 * TAU; p = P0 + D * (L * t - .15) + (A1 * cos(a) + A2 * sin(a)) * r; return B(*p)
    griglia(gambo, 6, 14, ARTO, True, 60); C = P1 + D * .42
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=30, v_segments=18, radius=.96); bm.transform(Matrix.Translation(B(*C)) @ Matrix.Diagonal((1, 1.06, .94, 1))); ogg(bm, OCCHIO, 180); print('RISULTATO occhio', n, 'centro rispetto al perno', [round(a - b, 3) for a, b in zip(C, P0)])
PEZZO = ''
# the two great arms: thirteen joints that curl like a trunk, with a comb of spines on the inside
for lato, n in ((1, 'braccio_s'), (-1, 'braccio_d')):
    PEZZO = n; P0 = V((lato * .72, 7.0, -.22)); perno(n, *P0); p = P0.copy(); th = radians(10); la = radians(20) * lato; NG = 14; LT = 6.9; ST = []
    for i in range(NG + 1): ST.append((p.copy(), th, la, .50 * (1 - i / NG) ** .8 + .075)); l = LT / NG * (1.25 - .5 * i / NG); d = V((sin(la) * cos(th), cos(la) * cos(th), sin(th))); p = p + d * l; th -= radians(5 + 15 * (i / NG) ** 1.2 * 1.25); la -= lato * radians(3.6)
    bm = bmesh.new(); pr = None; RI = []
    for (a, t0, l0, r0), (b, t1, l1, r1) in zip(ST, ST[1:]):
        for q, kr in ((.02, .86), (.25, 1.), (.80, 1.06), (.97, 1.13), (1., .86)): RI.append((a.lerp(b, q), t0 + (t1 - t0) * q, l0 + (l1 - l0) * q, (r0 + (r1 - r0) * q) * kr))
    def anello(i, j): c, t, l, r = RI[i]; d = V((sin(l) * cos(t), cos(l) * cos(t), sin(t))); a = d.cross(V((0, 0, 1))).normalized(); b = a.cross(d); q = j / 12 * TAU; return B(*(c + a * (r * .82 * cos(q)) + b * (r * sin(q))))
    griglia(anello, len(RI) - 1, 12, ARTO, True, 40)
    bm = bmesh.new(); RI_ = RI[-1]; 
    for i in range(1, NG):
        (a, t0, l0, r0), (b, t1, l1, r1) = ST[i], ST[i + 1] if i + 1 < len(ST) else ST[i]; c = a.lerp(b, .55); d = V((sin(l0) * cos(t0), cos(l0) * cos(t0), sin(t0))); x = d.cross(V((0, 0, 1))).normalized(); z = x.cross(d)
        for s in (1, -1):
            Ls = (1.35 if i % 2 else .78) * (1 - .55 * i / NG); base = c - z * r0 * .75 + x * (s * r0 * .42); pun = base - z * Ls + d * (Ls * .34) + x * (s * Ls * .20); R0 = .105 * (1 - .4 * i / NG); bm = bmesh.new(); ax = (pun - base).normalized(); u = ax.cross(d).normalized(); w = ax.cross(u); A = []
            for t in (0, .5, 1): cc = base.lerp(pun, t) + d * (.10 * Ls * sin(pi * t)); A.append([bm.verts.new(B(*(cc + (u * cos(k / 5 * TAU) + w * sin(k / 5 * TAU)) * (R0 * (1 - t) + .008)))) for k in range(5)])
            for g, h in zip(A, A[1:]): [bm.faces.new((g[k], g[(k + 1) % 5], h[(k + 1) % 5], h[k])) for k in range(5)]
            ogg(bm, SPINA, 70)
PEZZO = ''

# ================= the trilobite: flat on the sand; the game bends it into a ball =================
modello('camb_trilobite')
LT_ = 1.5 # from -1.5 (tail) to +1.5 (head)
def sagoma(f): # half width of the outline
    return curva([(-1.5, .10), (-1.42, .36), (-1.2, .60), (-.8, .80), (-.2, .94), (.4, 1.0), (.62, 1.02), (.95, 1.0), (1.2, .82), (1.38, .52), (1.47, .26), (1.5, .06)], f)[0]
TF = [-1.5, -1.45, -1.34, -1.20, -1.04, -.90]; NS = 11; f0, f1 = -.90, .56
for i in range(NS): a = f0 + (f1 - f0) * i / NS; p = (f1 - f0) / NS; TF += [a + p * .04, a + p * .45, a + p * .97]
TF += [.60, .70, .84, .98, 1.12, 1.25, 1.35, 1.43, 1.48, 1.5]
XS = [-1, -.90, -.74, -.55, -.40, -.33, -.26, -.15, 0]; XS = XS + [-x for x in XS[-2::-1]]
def dorso(f, x):
    w = sagoma(f); t = (f + 1.5) / 3; asse = .300 * sm(-1.45, -1.0, f) * sm(1.45, 1.20, f) ; ax = abs(x); cup = (1 - ax ** 2.6) * .30 * sm(-1.56, -1.05, f) * sm(1.56, 1.1, f); lobo = .15 * sm(.36, .17, ax) * sm(-1.4, -1.0, f) * sm(1.44, 1.05, f); solco = -.035 * math.exp(-((ax - .33) / .035) ** 2)
    z = cup + lobo + solco + .03
    if -.90 <= f <= .56: q = ((f - f0) / ((f1 - f0) / NS)) % 1; z += .040 * (1 - q) * (1 - .5 * ax) # the rings overlap backwards
    elif f < -.9: z += .018 * sin((f + .9) * 30) * sm(1, .5, ax)
    else: z += .05 * math.exp(-(((ax - .52) / .16) ** 2 + ((f - .98) / .13) ** 2)) + .05 * sm(.3, .0, ax) * sm(.6, .9, f) * sm(1.4, 1.2, f)
    return B(x * w, f - .13 * ax * ax * sm(.56, .3, f) * sm(-1.5, -.6, f), z)
griglia(lambda i, j: dorso(TF[i], XS[j]), len(TF) - 1, len(XS) - 1, CORAZZA, False, 32, V((0, 0, 1)))
griglia(lambda i, j: (lambda p: V((p.x * .99, p.y, .02)))(dorso(TF[i * 2], XS[j * 2])), (len(TF) - 1) // 2, (len(XS) - 1) // 2, ZAMPA, False, 32, V((0, 0, -1)))
for s in (1, -1): # the horns of the head, the eyes
    griglia(lambda i, j: (lambda t, a: B(s * (.985 + .05 * sin(pi * t) + .075 * (1 - t) * cos(a)), .74 - 1.15 * t, .065 + .055 * (1 - t) * sin(a)))(i / 6, j / 6 * TAU), 6, 6, CORAZZA, True, 60)
    griglia(lambda i, j: (lambda t, a: B(s * (.50 + .10 * sin(t * pi) + .085 * cos(a) * sin(.25 + t * 2.64)), .84 + .28 * t, .40 + .085 * sin(a) * sin(.25 + t * 2.64)))(i / 7, j / 8 * TAU), 7, 8, OCCHIETTO, True, 70)
    for k in range(3): griglia(lambda i, j, k=k: (lambda t, a: B(s * (.16 + .30 * t ** 1.4 + .30 * t) + .018 * (1 - t) * cos(a), 1.44 + .62 * t - .10 * t * t, .06 + .18 * sin(pi * t * .8) + .018 * (1 - t) * sin(a)))(i / 8, j / 4 * TAU), 8, 4, ZAMPA, True, 80) if k == 0 else None
for s in (1, -1):
    for i in range(11): # the legs: the game moves them
        fz = .80 - i * .185; griglia(lambda a, b, fz=fz: (lambda t, q: B(s * (.24 + .66 * t) * min(1., sagoma(fz) * 1.02) , fz - .10 * t + .030 * cos(q) * (1 - .6 * t), .06 + .05 * sin(pi * t) - .30 * t ** 1.6 + .030 * sin(q) * (1 - .6 * t)))(a / 4, b / 4 * TAU), 4, 4, ZAMPA, True, 80)

# ================= the fish that walks: a flat head with the eyes on top, a neck, two fins with an elbow =================
modello('camb_passo')
KP = [(-3.3, .03, .05, .04), (-2.6, .10, .17, .12), (-1.6, .24, .30, .20), (-.6, .40, .42, .26), (.3, .48, .46, .28), (.85, .46, .42, .26), (1.15, .42, .33, .22), (1.45, .52, .32, .17), (1.9, .50, .26, .13), (2.35, .36, .17, .10), (2.62, .22, .11, .08), (2.72, .05, .03, .03)]
FS = [-3.3, -3.3, -2.95, -2.6, -2.2, -1.8, -1.4, -1.0, -.6, -.25, .1, .4, .7, .95, 1.15, 1.3, 1.45, 1.65, 1.9, 2.12, 2.35, 2.5, 2.62, 2.72, 2.72]
def pes(a, f, k=1.): w, u, d = curva(KP, f); c, s = cos(a), sin(a); return B(k * w * math.copysign(abs(c) ** .8, c), f, .30 + k * (u if s > 0 else d) * math.copysign(abs(s) ** .9, s))
griglia(lambda i, j: pes(j / 18 * TAU, FS[i], .03 if i in (0, len(FS) - 1) else 1.), len(FS) - 1, 18, PELLE, True, 60)
for s in (1, -1):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=14, v_segments=9, radius=.115); bm.transform(Matrix.Translation(B(s * .19, 1.72, .30 + .29))); ogg(bm, OCCHIETTO, 180)
    griglia(lambda i, j: (lambda t, a: B(s * (.19 + (.13 + .03 * sin(2 * a)) * cos(a) * (1 - .25 * t)), 1.72 + .15 * sin(a) * (1 - .25 * t), .30 + .17 + .10 * t))(i / 3, j / 14 * TAU), 3, 14, PELLE, True, 70) # the lids
# the tail: a soft edge above and below
griglia(lambda i, j: (lambda t, v: B(0, -3.55 + 2.5 * t, .30 + (v * 2 - 1) * (.10 + .52 * sin(pi * min(1, .12 + t * .88)) ** .7 * (1 - .35 * t))))(i / 10, j / 4), 10, 4, PINNA, False, 80)
for lato, n in ((1, 'pinna_s'), (-1, 'pinna_d')):
    PEZZO = n; P0 = V((lato * .36, .78, .24)); perno(n, *P0)
    griglia(lambda i, j: (lambda t, a: B(*(P0 + V((lato * (.72 * t), .18 * t, -.02 + .10 * sin(pi * t) - .16 * t * t)) + V((0, cos(a) * (.16 - .05 * t), sin(a) * (.13 - .05 * t))))))(i / 6, j / 8 * TAU), 6, 8, PELLE, True, 70)
    griglia(lambda i, j: (lambda t, v: B(*(P0 + V((lato * (.66 + .50 * t), .18 + (v - .35) * (.24 + .62 * t) * (1 - .25 * t * t), -.12 - .10 * t + .03 * sin(v * 9)))))) (i / 5, j / 6), 5, 6, PINNA, False, 80)
    PEZZO = ''
    griglia(lambda i, j: (lambda t, v: B(lato * (.20 + .44 * t), -1.05 + (v - .6) * (.30 + .35 * t), .18 - .14 * t))(i / 4, j / 4), 4, 4, PINNA, False, 80)

# ================= colours =================
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); NG = 64; g_ = [V((math.sqrt(1 - z * z) * cos(a), math.sqrt(1 - z * z) * sin(a), z)) for z, a in [(1 - 2 * (i + .5) / NG, i * 2.39996) for i in range(NG)]]
for KK in [c for c in bpy.data.collections if c.name.startswith('modello_')]:
    vs, fs = [], []; L0 = [o for o in KK.objects if o.type == 'MESH']; gig = 'gigante' in KK.name; lung = 5. if gig else .9
    for o in L0: me = o.evaluated_get(dg).to_mesh(); n = len(vs); vs += [v.co.copy() for v in me.vertices]; fs += [[n + i for i in p.vertices] for p in me.polygons]
    T = BVHTree.FromPolygons(vs, fs)
    for o in L0:
        me = o.data; ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); M_ = me.materials[0]; Bc = V(M_['base'])
        for v in me.vertices:
            x, f, h = v.co.x, -v.co.y, v.co.z; N_ = v.normal; q = v.co + N_ * (.06 if gig else .02); su_ = tot = 0.; c = Bc.copy()
            if M_ not in (ALA, OCCHIO, PINNA):
                for d in g_:
                    k = d.dot(N_)
                    if k <= .03: continue
                    hh = T.ray_cast(q, d, lung); tot += k; su_ += k * (1. if hh[0] is None else .25 * min(1, hh[3] / lung))
                ao = min(1, su_ / max(tot, 1e-4) * 1.1)
            else: ao = 1.
            if M_ is CORPO:
                seg = ((FR - f) / PASSO) % 1 if f < FR else .4; w, u, dd = curva(K, max(-9.2, min(7.7, f))); pancia = sm(.15, -.55, h / max(.1, dd)); c = c.lerp(V((.34, .045, .022)), .75 * sm(.55, .98, seg) * (f < FR)); c = c.lerp(V((.90, .52, .16)), .55 * sm(.25, .05, abs(x) / max(.2, w)) * (h > 0)); c *= .90 + .22 * noise.noise(v.co * .9); c = c.lerp(V((.88, .66, .42)), .90 * pancia)
            if M_ is ALA: # the wings: amber at the root, a dark line, a rim of turquoise light
                t = sm(1.6, 7.2, abs(x)) if f > -7.1 or abs(x) > 2.0 else sm(.3, 3.0, abs(x) + max(0, h)); c = c.lerp(V((.93, .47, .10)), .6 * t)
            if M_ is SCUDO: c = c.lerp(V((.86, .44, .10)), .85 * sm(.10, .35, noise.noise(v.co * 2.6)))
            if M_ is ARTO: c = c.lerp(V((.36, .05, .02)), .55 * (.5 + .5 * sin(f * 7.1 + h * 5.)) * sm(6.8, 7.4, f)); c = c.lerp(V((.90, .60, .32)), .6 * sm(.1, -.9, N_.z))
            if M_ is CORAZZA: c = c.lerp(V((.52, .40, .24)), sm(.0, .5, .5 + .9 * noise.noise(v.co * 3.1))); c = c.lerp(V((.16, .12, .09)), .6 * sm(.20, .36, abs(x)) * sm(.50, .36, abs(x))); c *= 1.0 - .28 * sm(.75, 1.0, abs(x) / max(.2, sagoma(max(-1.5, min(1.5, f)))))
            if M_ is PELLE: c = c.lerp(V((.44, .40, .22)), sm(-.1, .5, noise.noise(v.co * 3.4))); c = c.lerp(V((.58, .52, .36)), .85 * sm(.24, .08, h)); c = c.lerp(V((.09, .11, .06)), .6 * sm(.1, .5, noise.noise(v.co * 6.2 + V((9, 0, 0)))) * sm(.2, .4, h))
            if M_ is PELLE and f > 1.5 and abs(h - (.245 + .03 * sm(2.0, 1.5, f))) < .016: c *= .35
            if M_ is PINNA: c *= .8 + .35 * (.5 + .5 * sin(x * 30 + h * 22))
            ca.data[v.index].color = (*[max(0, k * (.24 + .76 * ao)) for k in c], 1)
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/cambriano.blend', compress=True)
for KK in [c for c in bpy.data.collections if c.name.startswith('modello_')]: print('RISULTATO', KK.name, len(KK.objects), 'oggetti', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in KK.objects if o.type == 'MESH'), 'triangoli')
