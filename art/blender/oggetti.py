"""Gli oggetti dei cubi. 1) icone lucide (WebP trasparente) per i rulli e le caselle; 2) modelli leggeri per la corsa: uova, seme,
ali in picchiata dello Speedfly (raccolte modello_*, poi portate nel gioco da modelli.py).
blender --background --python oggetti.py -- cartella uscita.js calopsite_vere.blend [solo,questi]"""
import bpy, math, sys, os, json, base64, random
from mathutils import Vector as V, Matrix
A = sys.argv[sys.argv.index('--') + 1:]; W, OUT, CAL = A[:3]; SOLO = A[3].split(',') if len(A) > 3 else None
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; R = random.Random(3)
def mat(n, c, r=.25, m=0, coat=.6, em=0, sss=0):
    k = bpy.data.materials.new(n); k.use_nodes = True; b = k.node_tree.nodes['Principled BSDF']; I = b.inputs
    I['Base Color'].default_value = (*c, 1); I['Roughness'].default_value = r; I['Metallic'].default_value = m; I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .08
    if em: I['Emission Color'].default_value = (*c, 1); I['Emission Strength'].default_value = em
    if sss: I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = (.3, .15, .1)
    return k
cols = {}
def ob(name, me, m, coll, sub=0, smooth=True):
    o = bpy.data.objects.new(name, me); coll.objects.link(o); me.materials.clear(); [me.materials.append(x) for x in (m if isinstance(m, list) else [m])]
    if smooth: me.shade_smooth()
    if sub: q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = sub
    return o
def mesh(v, f): me = bpy.data.meshes.new('m'); me.from_pydata([tuple(x) for x in v], [], f); me.update(); return me
def tubo(P, r, seg=16, cap=True): # tubo lungo punti con raggi
    v = []; f = []; n = len(P)
    for i, p in enumerate(P):
        t = (V(P[min(n - 1, i + 1)]) - V(P[max(0, i - 1)])).normalized(); a = t.orthogonal().normalized() if i == 0 else (a - t * a.dot(t)).normalized(); b = t.cross(a); q = r[i] if hasattr(r, '__len__') else r
        v += [V(p) + a * math.cos(k / seg * math.tau) * q + b * math.sin(k / seg * math.tau) * q for k in range(seg)]
    for i in range(n - 1): f += [(i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k) for k in range(seg)]
    if cap: f += [tuple(range(seg))[::-1], tuple((n - 1) * seg + k for k in range(seg))]
    return mesh(v, f)
def giro(prof, seg=48): # solido di rivoluzione (r, z)
    v = [(r * math.cos(k / seg * math.tau), r * math.sin(k / seg * math.tau), z) for r, z in prof for k in range(seg)]
    return mesh(v, [(i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k) for i in range(len(prof) - 1) for k in range(seg)])
def uovo(c, m, sg=48, an=40): return ob('uovo', giro([(max(1e-4, math.sin(t) * .78 * (1 + .16 * math.cos(t))), -math.cos(t) * 1.02) for t in [i / an * math.pi for i in range(an + 1)]], sg), m, c)
def penna(c, m, L=1, w=.2, curva=.3, spess=.03, n=18): # penna: rachide curva e vessillo
    v = []; f = []
    for i in range(n + 1):
        t = i / n; y = curva * t * t; wd = w * math.sin(math.pi * min(1, .08 + t * .95)) ** .65 * (1 if t < .97 else .3)
        for x, z in ((-wd, 0), (-wd * .5, spess * 1.4), (0, spess * 2.2), (wd * .5, spess * 1.4), (wd, 0), (0, -spess)): v.append((x, y + z, t * L))
    for i in range(n): f += [(i * 6 + k, i * 6 + (k + 1) % 6, (i + 1) * 6 + (k + 1) % 6, (i + 1) * 6 + k) for k in range(6)]
    return ob('penna', mesh(v, f), m, c)
def nuova(n): c = bpy.data.collections.new(n); sc.collection.children.link(c); cols[n] = c; return c
def ciuffo(c, m, z=.95, k=4, n=18):
    for i in range(k): p = penna(c, m, .55 - i * .07, .07, .22, n=n); p.location = (0, -.05 + i * .09, z - i * .03); p.rotation_euler = (-.25 - i * .3, 0, 0)
def sfera(c, m, p, s, sg=32): bpy.ops.mesh.primitive_uv_sphere_add(segments=sg, ring_count=sg * 5 // 8, radius=1); o = bpy.context.object; [q.objects.unlink(o) for q in o.users_collection]; c.objects.link(o); o.data.materials.append(m); o.data.shade_smooth(); o.location = p; o.scale = s; return o
giallo, arancio, oro = mat('giallo', (1, .72, .06), .3), mat('guancia', (1, .22, .03), .35), mat('oro', (1, .56, .08), .18, 1, .3)
bianco = mat('guscio', (.96, .88, .74), .3, sss=.15)
# 1 uovo bianco: guance arancioni e ciuffo, e' un uovo di calopsita
c = nuova('uovo'); uovo(c, bianco); ciuffo(c, giallo)
for x in (-1, 1): sfera(c, arancio, (x * .47, -.52, -.02), (.17, .10, .17))
# 2 uovo rosso: con le ali, perche' insegue
c = nuova('rosso'); uovo(c, mat('rosso', (.86, .025, .02), .18)); ala = mat('ala', (.97, .97, 1), .4)
for sx in (-1, 1):
    for i in range(5): p = penna(c, ala, 1.02 - i * .13, .15, .18 * 1); p.location = (sx * .62, .15, .12 - i * .13); p.rotation_euler = (.15, sx * (.72 + i * .22), 0)
for x in (-1, 1): sfera(c, mat('occhio', (.02, .02, .02), .1), (x * .27, -.72, .14), (.10, .07, .15))
for x in (-1, 1): s = penna(c, mat('sopr', (.02, .02, .02), .4), .34, .05, .02); s.location = (x * .08, -.80, .28); s.rotation_euler = (.1, x * 1.05, 0)
# 3 cocco turbo: fiamme dietro
c = nuova('cocco'); sh = sfera(c, mat('cocco', (.20, .085, .03), .55, 0, .25), (.12, 0, .1), (.80, .80, .80)); tx = bpy.data.textures.new('n', 'STUCCI'); tx.noise_scale = .12; sh.modifiers.new('s', 'SUBSURF').render_levels = 3; d = sh.modifiers.new('d', 'DISPLACE'); d.texture = tx; d.strength = .05
for x, z in ((-.17, .28), (.22, .30), (.03, .02)): sfera(c, mat('buco', (.02, .008, .004), .8, 0, 0), (.12 + x, -.76, .1 + z), (.09, .06, .10))
for i, (col, s) in enumerate((((1, .10, .01), 1), ((1, .42, .02), .74), ((1, .86, .25), .45))):
    fm = mat('fiamma%d' % i, col, .5, 0, 0, 2.2)
    for dx, dz, L in ((-.2, .3, 1.0), (-.35, 0, 1.35), (-.2, -.32, .95)): o = ob('f', giro([(0.0001, 0), (.30 * s, .14), (.34 * s, .34 * s), (.20 * s, .7 * s), (.0001, L * s)]), fm, c); o.location = (dx * .8, .12 - i * .16, dz + .1); o.rotation_euler = (0, -1.75 - dz * .4, 0)
# 4 calamita
c = nuova('calamita'); arco = [(-.52, 0, .62), (-.52, 0, .2)] + [(-.52 * math.cos(t), 0, -.1 - .56 * math.sin(t)) for t in [i / 20 * math.pi for i in range(21)]] + [(.52, 0, .2), (.52, 0, .62)]
ob('m', tubo(arco, .24, 24), mat('mag', (.90, .02, .03), .16), c)
for x in (-.52, .52): ob('p', tubo([(x, 0, .56), (x, 0, 1.0)], .25, 24), mat('ferro', (.86, .88, .92), .2, .9, .2), c)
for x, z, a in ((-.95, 1.12, .5), (.95, 1.12, -.5), (0, 1.2, 0)): o = ob('s', mesh([(-.05, -.04, 0), (.07, -.04, .16), (.0, -.04, .16), (.1, -.04, .4), (-.09, -.04, .18), (0, -.04, .18)], [(0, 1, 2, 5), (2, 3, 4, 5)]), mat('lampo', (.35, .78, 1), .4, 0, 0, 2), c, smooth=False); o.scale = (1.5, 1, 1.1); o.location = (x, 0, z - .15); o.rotation_euler = (0, -a, 0); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .08
# 5 ibisco
c = nuova('ibisco'); pet = mat('petalo', (1, .06, .30), .4, 0, .3, sss=.2)
for k in range(5):
    v = []; f = []; n = 14; mm = 10
    for i in range(n + 1):
        t = i / n; w = .50 * math.sin(math.pi * (.08 + t * .80)) ** .9
        for j in range(mm + 1): q = j / mm * 2 - 1; v.append((w * q, -.22 * math.sin(t * 2.4) + .10 * math.sin(q * 7 + k) * t * t + .10 * q * q * t, t * 1.12 - .16 * q * q * t))
    for i in range(n): f += [(i * (mm + 1) + j, i * (mm + 1) + j + 1, (i + 1) * (mm + 1) + j + 1, (i + 1) * (mm + 1) + j) for j in range(mm)]
    o = ob('pt', mesh(v, f), pet, c, 1); o.rotation_euler = (.10 * (k % 2), k / 5 * math.tau + .3, 0); o.location.y = -.07 * (k * 2 % 5) / 2; q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .035
for k in range(5): a = k / 5 * math.tau + .3; o = ob('ve', giro([(.0001, 0), (.10, .25), (.05, .62), (.0001, .8)], 10), mat('vena', (.62, 0, .14), .5, 0, .1), c); o.scale = (1, .25, 1); o.rotation_euler = (0, a, 0); o.location.y = -.26
sfera(c, mat('cuore', (.55, .0, .10), .5), (0, -.06, 0), (.24, .16, .24)); ob('st', tubo([(0, -.1, 0), (.06, -.5, .10), (.14, -.86, .24)], [.07, .055, .04], 12), mat('pist', (1, .72, .30), .4), c)
for i in range(16): t = .45 + i / 30; a = i * 2.4; sfera(c, giallo, (.13 * t + .09 * math.cos(a), -.1 - .76 * t, .22 * t + .09 * math.sin(a)), (.045,) * 3)
# 6 piuma d'oro
c = nuova('spiga'); p = penna(c, oro, 2.15, .40, .32, .035); p.location = (.45, 0, -1.02); p.rotation_euler = (0, -.45, 0); ob('r', tubo([(.45 - .43 * t * 2.15 * 1.0, .32 * t * t - .09, -1.02 + .90 * 2.15 * t) for t in [i / 14 for i in range(-2, 15)]], [.035 * (1 - .05 * i) for i in range(17)], 10), mat('rach', (1, .80, .35), .2, 1), c)
for x, z, s in ((-.75, -.35, .17), (.70, .55, .22), (.25, 1.05, .13), (-.95, .45, .12)):
    v = [(0, -.05, 0)] + [((s if i % 2 == 0 else s * .26) * math.sin(i / 8 * math.tau), 0, (s if i % 2 == 0 else s * .26) * math.cos(i / 8 * math.tau)) for i in range(8)]; o = ob('st', mesh(v, [(0, i + 1, (i + 1) % 8 + 1) for i in range(8)]), mat('luc', (1, .9, .5), .3, 0, 0, 3), c, smooth=False); o.location = (x, -.3, z)
# 7 semi di girasole
c = nuova('semi'); s1, s2 = mat('seme', (.045, .04, .045), .35), mat('riga', (.86, .82, .74), .4)
def seme(p, r, k=1):
    pr = [(max(1e-4, .21 * math.sin(t) ** .8 * (1 - .28 * math.cos(math.pi - t))), .46 * math.cos(math.pi - t)) for t in [i / 24 * math.pi for i in range(25)]]; me = giro(pr, 72); o = ob('sm', me, [s1, s2], c)
    for f in me.polygons: f.material_index = 1 if int((math.atan2(f.center.y, f.center.x) + math.pi) / math.tau * 72 + .5) % 18 in (0, 1, 2, 3) else 0
    o.scale = (k, k * .62, k); o.location = p; o.rotation_euler = r
for i, (x, z) in enumerate(((-.62, -.55), (0, -.62), (.62, -.55), (-.32, -.12), (.34, -.10), (0, .36), (-.72, .42), (.74, .50))): seme((x, -.12 * (i % 3), z), (R.uniform(-.3, .3), R.uniform(-1.1, 1.1) if i < 5 else (0, -.7, .7)[i - 5], R.uniform(-.4, .4)), 1.12)
# 8 stormo: tre calopsite vere in volo
c = nuova('stormo')
with bpy.data.libraries.load(CAL) as (src, dst): dst.collections = ['calopsita_alta']
AL = dst.collections[0]; sc.collection.children.link(AL); bpy.context.view_layer.update(); B = [(o, o.matrix_world.copy()) for o in AL.objects if o.type == 'MESH']; sc.collection.children.unlink(AL)
P = [m @ V(b) for o, m in B for b in o.bound_box]; lo = V([min(p[i] for p in P) for i in range(3)]); hi = V([max(p[i] for p in P) for i in range(3)]); mid = (lo + hi) / 2; k = 1.95 / (hi.z - lo.z)
for x, z, s, y, g in ((.02, -.10, 1, -.7, -.25), (-.72, .16, .80, .3, .25), (.74, .20, .78, .5, -.75)):
    for o, m in B: q = o.copy(); q.parent = None; c.objects.link(q); q.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(g, 4, 'Z') @ Matrix.Scale(k * s, 4) @ Matrix.Translation(-mid) @ m
# 9 spiga di miglio: lunga e piegata dal peso, tutta chicchi, con le reste
c = nuova('dieci'); gr = [mat('grano%d' % i, k, .28) for i, k in enumerate(((1, .56, .05), (1, .68, .14), (.92, .44, .04)))]; ste = mat('stelo', (.42, .60, .12), .5)
AS = lambda t: V((-.62 + 1.30 * t ** 1.5, 0, -1.05 + 2.02 * math.sin(min(1, t * .92) * 1.75) / math.sin(1.61) * .98 - .62 * max(0, t - .55) ** 1.6))
ob('g', tubo([AS(i / 24) for i in range(25)], [.055 - .0015 * i for i in range(25)], 10), ste, c)
for i in range(330):
    t = .27 + .73 * i / 330; q = AS(t); d = (AS(min(1, t + .01)) - AS(t - .01)).normalized(); n = V((-d.z, 0, d.x)); a = i * 2.39996; rr = .27 * math.sin(math.pi * (.10 + .86 * (t - .27) / .73)) ** .6 * (.8 + .28 * R.random())
    o = sfera(c, gr[i % 3], q + n * math.cos(a) * rr + V((0, 1, 0)) * math.sin(a) * rr, (.062, .062, .078), 16)
    if i % 7 == 0: e = q + n * math.cos(a) * rr * 1.75 + V((0, 1, 0)) * math.sin(a) * rr * 1.7 + d * .20; ob('re', tubo([q + n * math.cos(a) * rr, e], [.012, .003], 5), gr[1], c)
for x, a, L in ((-.60, -.75, .95), (-.52, .95, .8)): p = penna(c, mat('foglia', (.20, .50, .06), .45), L, .10, .30); p.location = (x, 0, -.92); p.rotation_euler = (0, a, 0)
# 10 fischio: una calopsita che fischia a becco aperto, e il suono che corre via in archi d'oro
c = nuova('fischio'); gial2, chiaro_, grigio_ = mat('muso', (1, .70, .10), .42, 0, .25, sss=.12), mat('collo', (.86, .85, .84), .5, 0, .15), mat('beccoG', (.34, .30, .31), .28)
sfera(c, chiaro_, (-.62, .12, -.86), (.60, .52, .62), 40); sfera(c, gial2, (-.50, 0, -.06), (.70, .62, .68), 48)
sfera(c, arancio, (-.50, -.56, -.20), (.23, .12, .22), 28); sfera(c, mat('nero2', (.012, .012, .014), .06, 0, 1), (-.20, -.54, .16), (.125, .09, .135), 28); sfera(c, mat('luce2', (1, 1, 1), .2, 0, 0, 1.4), (-.165, -.632, .215), (.034, .022, .036), 14)
for i, (L_, a_) in enumerate(((1.02, -.62), (.98, -.40), (.86, -.18), (.70, .05), (.54, .28))):
    p = penna(c, giallo, L_, .085, -.30, .03); p.location = (-.62 + .085 * i, .03 * (i % 2), .50 + .05 * math.sin(i)); p.rotation_euler = (0, a_, math.pi / 2)
SU_ = [(.10, -.16, .10), (.26, -.18, .12), (.37, -.18, .04), (.40, -.18, -.08), (.37, -.18, -.17)]; ob('bs', tubo(SU_, [.17, .145, .105, .06, .012], 20), grigio_, c)
GI_ = [(.02, -.16, -.24), (.14, -.18, -.36), (.23, -.18, -.40), (.29, -.18, -.38)]; ob('bg', tubo(GI_, [.13, .105, .06, .012], 18), grigio_, c); sfera(c, mat('gola', (.30, .02, .03), .5, 0, .2), (.09, -.16, -.10), (.15, .10, .17), 20)
sfera(c, mat('narice', (.62, .56, .55), .5), (.12, -.29, .19), (.07, .05, .06), 16)
for k_, (r_, w_) in enumerate(((.40, .062), (.66, .070), (.92, .076))):
    A_ = [(-.80 + 1.60 * i / 26) * (1 - .10 * k_) for i in range(27)]; ob('arco', tubo([(.24 + r_ * math.cos(a), -.30, -.12 + r_ * math.sin(a)) for a in A_], [w_ * max(.16, math.cos(a / (.80 * (1 - .10 * k_)) * 1.45)) for a in A_], 16), mat('suono%d' % k_, (1, .62, .10), .2, .85, .4, .25), c)
# 11 speedfly: due ali di calopsita raccolte in picchiata
def verniciato(n, r=.45, m=0, coat=.3, em=0):
    k = mat(n, (1, 1, 1), r, m, coat, 0); q = k.node_tree; b = q.nodes['Principled BSDF']; a = q.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; q.links.new(a.outputs['Color'], b.inputs['Base Color'])
    if em: q.links.new(a.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = em
    return k
def tingi(o, f):
    me = o.data; a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
    for i, v in enumerate(me.vertices): a.data[i].color = (*f(v.co, i), 1)
PIU = verniciato('piume'); G1, G2, G3, BI, GI = (.045, .047, .055), (.115, .118, .13), (.215, .22, .235), (.95, .94, .90), (1, .80, .22)
def ala(c, sx, n=7, pezzo=''):
    """ala chiusa in picchiata: il polso davanti, le remiganti stese all'indietro (fronte del kart = -y)"""
    SP, GO, PO, MA = V((.10, .10, 0)), V((.52, .42, .06)), V((1.02, .02, .16)), V((1.30, .22, .20)); out = []
    def lungo(P, t): # punto a frazione t della spezzata
        k = t * (len(P) - 1); i = min(len(P) - 2, int(k)); return P[i].lerp(P[i + 1], k - i)
    def metti(p, ang, L, w, col, alza=0, su=0, punta=None):
        d = V((math.sin(ang), math.cos(ang), su)).normalized(); N = (V((-.12, 0, 1)) - d * V((-.12, 0, 1)).dot(d)).normalized(); X = N.cross(d); o = penna(c, PIU, L, w, -.05 * L, .012 + .02 * w, n); bordo = punta or tuple(min(1, x * 1.6 + .03) for x in col)
        tingi(o, lambda co, i: tuple(a * 1.9 + .03 for a in col) if i % 6 == 2 else bordo if co.z > L * .90 or i % 6 in (0, 4) else col)
        M = Matrix((X, N, d)).transposed().to_4x4(); M.translation = p + V((0, 0, alza)); o.matrix_world = Matrix.Scale(sx, 4, (1, 0, 0)) @ M; out.append(o)
    for i in range(9): t = i / 8; metti(PO.lerp(MA, t), .02 + .30 * t, 1.55 + .75 * math.sin(math.pi * (.25 + .5 * t)), .105, G1, .012 * i, .03)          # remiganti primarie
    for i in range(9): t = i / 8; metti(lungo([SP, GO, PO], t), -.10 + .11 * t, .95 + .55 * t, .12, G2, .01 * i, .02)                                       # secondarie
    for i in range(9): t = i / 8; metti(lungo([SP, GO, PO], t) + V((0, -.02, .03)), -.10 + .14 * t, .62 + .28 * t, .115, BI, .03 + .01 * i, .03, (.80, .80, .78))   # lo specchio bianco della calopsita
    for i in range(6): t = i / 5; metti(PO.lerp(MA, t) + V((0, -.03, .03)), .06 + .26 * t, .80 - .10 * t, .085, G1, .03 + .012 * i, .03)
    for i in range(11): t = i / 10; metti(lungo([SP, GO, PO, MA], t) + V((0, -.06, .06)), -.08 + .30 * t, .40, .10, G3, .05 + .006 * i, .04)
    for i in range(12): t = i / 11; metti(lungo([SP, GO, PO, MA], t) + V((0, -.10, .08)), -.05 + .30 * t, .22, .075, G2 if i % 2 else G3, .065, .05)
    b = ob('braccio', tubo([SP, SP.lerp(GO, .5), GO, GO.lerp(PO, .5) + V((0, -.04, 0)), PO, PO.lerp(MA, .5) + V((0, -.02, 0)), MA], [.05, .085, .095, .09, .085, .06, .02], 10), PIU, c); tingi(b, lambda co, i: G3); b.matrix_world = Matrix.Translation((0, 0, .05)) if sx > 0 else Matrix.Scale(-1, 4, (1, 0, 0)) @ Matrix.Translation((0, 0, .05)); out.append(b)
    for o in out: # niente scale negative: i triangoli restano girati dalla parte giusta
        me = o.data; me.transform(o.matrix_world); o.matrix_world = Matrix.Identity(4)
        if sx < 0: me.flip_normals()
        me.shade_smooth()
        if pezzo: o['pezzo'] = pezzo
    return out
c = nuova('speedfly')
for sx in (-1, 1):
    for o in ala(c, sx, 12): o.matrix_world = Matrix.Translation((0, 0, .62)) @ Matrix.Scale(.74, 4) @ Matrix.Rotation(math.pi, 4, 'Y') @ Matrix.Rotation(1.30, 4, 'X') @ Matrix.Rotation(-sx * .34, 4, 'Z')
SC = mat('scia', (.10, .62, 1), .4, 0, 0, 1)
for x, z, L in ((-.42, -.52, .62), (0, -.40, .85), (.42, -.52, .62)): o = ob('sc', giro([(.0001, 0), (.055, .10), (.035, .5 * L), (.0001, L)], 10), SC, c); o.location = (x, -.2, z); o.rotation_euler = (math.pi, 0, 0)
# luci, camera
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); cam.location = (1.25, -6.2, 1.35); cam.rotation_euler = (V((0, 0, .06)) - cam.location).to_track_quat('-Z', 'Y').to_euler(); cam.data.type = 'ORTHO'; cam.data.ortho_scale = 2.75; sc.camera = cam
for p, e, s, col in (((-3, -4, 5), 420, 2.2, (1, .96, .9)), ((4, -3, 1.5), 170, 3, (.8, .9, 1)), ((1.5, 4, 4), 520, 2, (1, .85, .7))): l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.size = s; l.color = col; o = bpy.data.objects.new('l', l); o.location = p; o.rotation_euler = (-V(p)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.75, .85, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .55
sc.render.engine = 'CYCLES'; sc.cycles.samples = 40; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x = sc.render.resolution_y = 176; sc.render.image_settings.file_format = 'WEBP'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.quality = 88
for n, c in cols.items(): c.hide_render = True
for n, c in cols.items():
    if SOLO and n not in SOLO: continue
    c.hide_render = False; sc.render.filepath = W + '/' + n + '.webp'; bpy.ops.render.render(write_still=True); c.hide_render = True
D = {n: 'data:image/webp;base64,' + base64.b64encode(open(W + '/' + n + '.webp', 'rb').read()).decode() for n in cols}
open(OUT, 'w', encoding='utf-8', newline='\n').write('// generato in Blender (art/blender/oggetti.py): non modificare a mano\nexport default ' + json.dumps(D) + ';\n'); print('RISULTATO', os.path.getsize(OUT) // 1024, 'KB')
# ---------- modelli per la corsa ----------
def gioco(n): k = bpy.data.collections.new('modello_' + n); sc.collection.children.link(k); k['triangoli'] = 60000; return k
def lucido(n, col): return mat(n, col, .22, 0, .8)
def rimpicciolisci(k, s, su=0):
    for o in k.objects: o.matrix_world = Matrix.Translation((0, 0, su)) @ Matrix.Scale(s, 4) @ o.matrix_world
k = gioco('ogg_uovo'); uovo(k, lucido('l1', (.96, .88, .74)), 22, 16); ciuffo(k, lucido('l2', (1, .72, .06)), .95, 4, 5)
for x in (-1, 1): sfera(k, lucido('l3', (1, .22, .03)), (x * .47, -.52, -.02), (.17, .10, .17), 12)
bpy.context.view_layer.update(); rimpicciolisci(k, .56)
k = gioco('ogg_rosso'); uovo(k, lucido('l4', (.86, .025, .02)), 22, 16)
for sx in (-1, 1):
    for i in range(5): p = penna(k, lucido('l5', (.97, .97, 1)), 1.02 - i * .13, .15, .18, n=6); p.location = (sx * .62, .15, .12 - i * .13); p.rotation_euler = (.15, sx * (.72 + i * .22), 0)
    sfera(k, lucido('l6', (.02, .02, .02)), (sx * .27, -.72, .14), (.10, .07, .15), 10); s = penna(k, lucido('l6b', (.02, .02, .02)), .34, .05, .02, n=5); s.location = (sx * .08, -.80, .28); s.rotation_euler = (.1, sx * 1.05, 0)
bpy.context.view_layer.update(); rimpicciolisci(k, .58)
k = gioco('ogg_seme'); PS = verniciato('seme', .3, 0, .7); pr = [(max(1e-4, .21 * math.sin(t) ** .8 * (1 - .28 * math.cos(math.pi - t))), .46 * math.cos(math.pi - t)) for t in [i / 14 * math.pi for i in range(15)]]
o = ob('seme', giro(pr, 32), PS, k); tingi(o, lambda co, i: (.90, .86, .76) if i % 8 in (0, 1) else (.03, .027, .032)); o.scale = (1.9, 1.25, 1.9); o.rotation_euler = (-.38, 0, 0); o.location = (0, 0, .82)
k = gioco('ogg_ali')
for sx, n in ((1, 'L'), (-1, 'R')): # la sinistra del gioco e' +x
    ala(k, sx, 6, n); e = bpy.data.objects.new('perno_' + n, None); e.location = (0, 0, 0); k.objects.link(e)
for q in list(bpy.data.collections):
    if q.name.startswith('modello_'): print('RISULTATO', q.name, sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in q.objects if o.type == 'MESH'))
for i, c in enumerate(cols.values()):
    c.hide_render = False
    for o in c.objects:
        if not o.parent: o.matrix_world = Matrix.Translation(((i % 5) * 3, 0, -(i // 5) * 3)) @ o.matrix_world
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/oggetti.blend', compress=True)
