"""La famiglia del nido all'arrivo: la mamma calopsita in posa naturale, con le penne del corpo e della testa messe una per una e poi "fotografate"
sulla pelle (colore e rilievo), i pulli da coprire di piumino, e l'uovo che si rompe in pezzi veri, con spessore e bordo irregolare.
Usa gli attrezzi di calopsite_vere.py. blender --background --python famiglia.py -- cartella_uscita [solo_forme|solo_pullo]"""
import bpy, bmesh, sys, os, math, random, json, base64
import numpy as np
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1]; FORME = 'solo_forme' in sys.argv; QUI = os.path.dirname(os.path.abspath(__file__))
T_ = open(os.path.join(QUI, 'calopsite_vere.py'), encoding='utf-8').read(); exec(T_[T_.index('# ---------- vettori ----------'):T_.index('# ---------- seduta ----------')].replace("S.ball(q(0, -.0168, .0560), s3((.0078, .0064, .0080)), B * .70, 12, 8);", "J = Geo(q(0, -.0100, .0480)); J.tube([q(0, -.0150, .0470), q(0, -.0172, .0560), q(0, -.0180, .0612), q(0, -.0172, .0640)], [s3(x) for x in ((.0092, .0050), (.0084, .0052), (.0058, .0040), (.0012, .0014))], lambda t, y: B * (.72 - .12 * t), up=(0, 1, 0), rad=12, sub1=3);").replace("return dict(G=G, G2=G2, S=S, C=C,", "return dict(J=J, G=G, G2=G2, S=S, C=C,"))
lin = lambda h: np.array([((int(h[i:i + 2], 16) / 255) / 12.92 if int(h[i:i + 2], 16) / 255 <= .04045 else ((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4) for i in (1, 3, 5)])
TINTE = dict(body='#83858b', belly='#a29f9c', back='#6b6d74', face='#f0dc78', nape='#85878c', cheek='#ea6420', wing='#6f7178', fly='#4a4c54', patch='#f4f1e8', tail='#55575e', bar='#c4b478', c0='#eed65c', c1='#a8a07c', beak='#8d857f', feet='#a98f88', bianco='#f7f3ea', scuro='#1d1614', cera='#c4aea4', unghia='#2c2524', pY='#f4cf52', pL='#fbe9a6', pG='#b9ae92', pO='#f0a35e', pB='#dba793', pF='#dd9f94', pK='#5b4540', pC='#e6b5a4')
PAL = np.array([lin(TINTE[n]) for n in T]); rgb = lambda w: np.asarray(w) @ PAL
# ================= LA MAMMA: petto in fuori, dorso in pendenza, coda lunga dietro =================
LOD['nido'] = dict(bu=64, bv=48, hu=56, hv=42, cr=20, cs=8, cw=1.0, fine=True, seg=3, fz=0, bz=0, lar=1.0, ps=2, ba=0, br=16, bs=5)
HEAD = (0, .128, .036); WING = (.066, .058, .020)
bodyF = blend(.050, ell((0, -.058, -.002), (.0760, .0840, .0830)), ell((0, -.016, .034), (.0670, .0740, .0640)), ell((0, .018, .002), (.0610, .0640, .0620)), ell((0, -.040, -.062), (.0540, .0540, .0740)), ell((0, -.064, -.122), (.0330, .0290, .0600)), ell((0, .078, .030), (.0440, .0600, .0460)), ell((0, .112, .036), (.0450, .0420, .0480)), ell((.035, -.124, .016), (.0270, .0370, .0310)), ell((-.035, -.124, .016), (.0270, .0370, .0310)))
A_ = T_[T_.index('def seduta(lod):'):T_.index('# ---------- in volo ----------')]
for a, b in (("H = testa((0, .163, .035), .945, L, 77, HEAD)", "H = testa((0, .166, .040), .945, L, 77, HEAD)"), ("T0 = (0, -.096, -.120)", "T0 = (0, -.078, -.150)"), ("d = nor((math.sin(a), -.36, -math.cos(a)))", "d = nor((math.sin(a), -.27, -math.cos(a)))"), ("Sh, Ti = (.074, .080, .024), (.014, -.116, -.216)", "Sh, Ti = (.066, .052, .034), (.013, -.080, -.236)"),
             ("h = (s * .046, -.1735, .049)", "h = (s * .042, -.1800, .030)"), ("[(s * .044, -.140, .036), (s * .045, -.160, .043), h]", "[(s * .037, -.146, .018), (s * .040, -.166, .025), h]"), ("return dict(petto=D, body=G, skin=S, wingL=W, wingR=W.mirror(), head=H['G'], fuzz=H['G2'], beak=H['S'], crest=H['C'])", "return dict(petto=D, body=G, skin=S, wingL=W, wingR=W.mirror(), head=H['G'], beak=H['S'], beccogiu=H['J'], crest=H['C'], H_=H)")):
    assert A_.count(a) == 1, a; A_ = A_.replace(a, b)
exec(A_); MA, MI = seduta('nido'); H = MA.pop('H_')
def bodyC(p): # grigio con dorso scuro e ventre chiaro; in alto si sfuma nel giallo della faccia
    back = ss(.02, -.06, p[2] - .15 * p[1]); low = ss(.03, -.12, p[1]) * ss(-.03, .05, p[2]); c = cm(cm(P.body, P.back, back), P.belly, low * .8); return cm(c, H['colr'](p, 0), ss(.080, .116, p[1] + .10 * (p[2] - .03)))
# UV uniche: il corpo a sinistra, la testa a destra
def uv_uniche(g, nu, nv, x0):
    for k in range(len(g.p)): i, j = k % (nu + 1), k // (nu + 1); g.u[k] = (x0 + .004 + .492 * i / nu, .006 + .988 * (1 - j / nv))
L_ = LOD['nido']; uv_uniche(MA['petto'], L_['bu'], L_['bv'], 0); uv_uniche(MA['head'], L_['hu'], L_['hv'], .5)
# ---------- le penne vere, per la fotografia ----------
B3 = lambda p: (p[0], -p[2], p[1])
class Penne:
    def __init__(s): s.v = []; s.f = []; s.c = []; s.u = []
    def penna(s, path, Lf, W, col, r, n=7, bordo=.16):
        k0 = len(s.v); j = r.uniform(.90, 1.08); st = r.uniform(-.06, .06)
        for i in range(n + 1):
            t = i / n; q, m = path(t); d = nor(sub(path(min(1, t + .02))[0], path(max(0, t - .02))[0])); sd = nor(cross(d, m)); w = W * (.40 + .60 * ss(0, .35, t)) * (math.sqrt(max(0, 1 - ((t - .62) / .38) ** 2)) if t > .62 else 1) + W * .03
            for e in (-1, -.5, 0, .5, 1):
                cu = .22 * W * (1 - e * e); s.v.append(B3(add(add(add(q, sd, e * w / 2 + st * W * t), m, cu), d, r.gauss(0, .02) * Lf * abs(e) * ss(.5, 1, t)))); s.u.append((e, t)); c = np.array(col(q)) * j * (.80 + .20 * ss(0, .5, t)); s.c.append(c * (1 + bordo * ss(.55, 1, max(abs(e), t)) - (.10 if e == 0 and t < .9 else 0)))
        for i in range(n):
            for a in range(4): b = k0 + i * 5 + a; s.f.append((b, b + 1, b + 6, b + 5))
    def ogg(s, nome, mat):
        me = bpy.data.meshes.new(nome); me.from_pydata(s.v, [], s.f); me.update(); at = me.attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.concatenate([np.clip(np.array(s.c), 0, 1), np.ones((len(s.c), 1))], 1).astype(np.float32).ravel()); u = me.attributes.new('EU', 'FLOAT_VECTOR', 'POINT'); u.data.foreach_set('vector', np.array([(a, b, 0) for a, b in s.u], np.float32).ravel()); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.materials.append(mat); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); return o
def copri(f, c, n, colr, L0, W0, giu, r, alz, skip=lambda o: False): # penne posate dal fondo verso il becco: ogni fila copre la radice di quella dopo
    N = Penne()
    for i in range(n):
        o = hit(f, c, fib(i, n))
        if skip(o): continue
        m = grad(f, o); d = flow(m, giu(o)); d = nor(add(d, cross(m, d), r.gauss(0, .09))); Lf = L0(o) * r.uniform(.85, 1.15); up = r.uniform(*alz); w = W0(o) * r.uniform(.9, 1.15)
        def path(t): p = add(add(o, d, Lf * t), m, -.0010 + Lf * up * t); g = grad(f, p); e = f(p) - (-.0010 + Lf * up * t); return add(p, g, -e), g
        N.penna(path, Lf, w, lambda q: rgb(colr(q)), r)
    return N
def fotografa():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 40; sc.cycles.max_bounces = 3; sc.cycles.use_denoising = False; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 1.12; sc.view_settings.view_transform = 'Standard'
    m = bpy.data.materials.new('penna'); m.use_nodes = True; t = m.node_tree; N, K = t.nodes, t.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = .75; b.inputs['Specular IOR Level'].default_value = .15; a = N.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; u = N.new('ShaderNodeAttribute'); u.attribute_name = 'EU'; s = N.new('ShaderNodeSeparateXYZ'); K.new(u.outputs['Vector'], s.inputs[0])
    def mt(op, x, y=None): n = N.new('ShaderNodeMath'); n.operation = op; [K.new(q, n.inputs[i]) if not isinstance(q, (int, float)) else setattr(n.inputs[i], 'default_value', q) for i, q in enumerate((x, y)) if q is not None]; return n.outputs[0]
    ab = mt('ABSOLUTE', s.outputs[0]); fase = mt('SUBTRACT', mt('MULTIPLY', s.outputs[1], 88.0), mt('MULTIPLY', mt('POWER', ab, 1.3), 21.0)); barbe = mt('ADD', mt('MULTIPLY', mt('SINE', fase), .5), .5); lu = mt('ADD', mt('MULTIPLY', barbe, .26), .84); mx = N.new('ShaderNodeVectorMath'); mx.operation = 'SCALE'; K.new(a.outputs['Color'], mx.inputs[0]); K.new(lu, mx.inputs['Scale']); K.new(mx.outputs[0], b.inputs['Base Color']); bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .5; bu.inputs['Distance'].default_value = .0006; K.new(barbe, bu.inputs['Height']); K.new(bu.outputs[0], b.inputs['Normal'])
    r = random.Random(5); becco = (0, .156, .108)
    def giu(o): t = ss(.02, -.12, o[1]); return (0, -1 + .62 * t, -.22 - .95 * ss(.01, -.05, o[2]) - .5 * t)
    corpo = copri(bodyF, (0, -.02, 0), 5200, bodyC, lambda o: .021 + .010 * ss(.06, -.06, o[1]), lambda o: .0125 + .0060 * ss(.06, -.06, o[1]), giu, r, (.035, .085)).ogg('penne_corpo', m)
    ea = [e['p'] for e in MI['eyes']]; testa_ = copri(H['f'], (0, .166, .040), 5200, H['colr'], lambda o: .0085 + .0085 * ss(.055, -.02, o[2]), lambda o: .0050 + .0040 * ss(.055, -.02, o[2]), lambda o: add(nor(sub(o, becco)), (0, -.14, -.30)), r, (.03, .085), lambda o: any(ln(sub(e, o)) < .0118 for e in ea)).ogg('penne_testa', m)
    im = {k: bpy.data.images.new(k, 2048, 1024) for k in ('col', 'nor')}; im['nor'].colorspace_settings.name = 'Non-Color'; bassi = []
    for nome, g in (('petto', MA['petto']), ('head', MA['head'])):
        me = bpy.data.meshes.new(nome); me.from_pydata([B3(add(p, g.o)) for p in g.p], [], [tuple(g.i[k:k + 3]) for k in range(0, len(g.i), 3)]); uv = me.uv_layers.new(name='U'); [setattr(uv.data[l.index], 'uv', g.u[l.vertex_index]) for l in me.loops]; me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.update(); k = bpy.data.materials.new('b_' + nome); k.use_nodes = True; tx = k.node_tree.nodes.new('ShaderNodeTexImage'); k.node_tree.nodes.active = tx; me.materials.append(k); o = bpy.data.objects.new(nome, me); sc.collection.objects.link(o); bassi.append((o, tx, corpo if nome == 'petto' else testa_))
    for quale, camp in (('col', 40), ('nor', 12)):
        sc.cycles.samples = camp
        for i, (o, tx, alto) in enumerate(bassi):
            tx.image = im[quale]; [q.select_set(False) for q in sc.objects]; alto.select_set(True); o.select_set(True); bpy.context.view_layer.objects.active = o; altri = [q for q in (corpo, testa_) if q is not alto]; [setattr(q, 'hide_render', True) for q in altri]; [setattr(q, 'hide_render', True) for q, _, _ in bassi if q is not o]; o.hide_render = False; alto.hide_render = False
            kw = dict(use_selected_to_active=True, cage_extrusion=.012, max_ray_distance=.030, margin=10, use_clear=i == 0); bpy.ops.object.bake(type='DIFFUSE', pass_filter={'COLOR', 'DIRECT', 'INDIRECT'}, **kw) if quale == 'col' else bpy.ops.object.bake(type='NORMAL', normal_space='TANGENT', **kw); print('RISULTATO foto', quale, o.name)
    for k, q, dim in (('col', 86, (2048, 1024)), ('nor', 84, (2048, 1024))):
        g = im[k]; g.filepath_raw = os.path.join(OUT, k + '.png'); g.file_format = 'PNG'; g.save(); sc.render.image_settings.file_format = 'WEBP'; sc.render.image_settings.color_mode = 'RGB'; sc.render.image_settings.quality = q; g.save_render(os.path.join(OUT, k + '.webp'), scene=sc)
# ================= IL PULLO: testone, pancia, zampone; il piumino lo mette il gioco =================
PH, PW = (0, .555, .03), (.222, .415, -.005)
pullF = blend(.12, ell((0, .285, -.015), (.232, .232, .226)), ell((0, .235, .045), (.214, .186, .196)), ell((0, .455, .020), (.150, .130, .145)), ell((0, .235, -.175), (.105, .100, .120))); pullH = blend(.060, ell((0, .712, .045), (.188, .178, .188)), ell((.072, .660, .100), (.118, .102, .112)), ell((-.072, .660, .100), (.118, .102, .112)), ell((0, .680, .145), (.092, .085, .080)))
B_ = T_[T_.index('def pulcino():'):T_.index('# ---------- uscita per il gioco ----------')]
for a, b in (("hc0 = (0, .69, .05)", "hc0 = (0, .70, .055)"), ("D.star(pullF, (0, .31, 0), 30, 22, bc,", "D.star(pullF, (0, .31, 0), 30, 20, bc,"), ("V.star(pullH, hc0, 40, 30, hc,", "V.star(pullH, hc0, 34, 24, hc,"), ("1000, bc, lambda o: .085", "0, bc, lambda o: .085"), ("420, bc, lambda o: .115", "0, bc, lambda o: .115"), ("820, hc, lambda o: .046", "0, hc, lambda o: .046"), ("for i in range(46): o = (.222", "for i in range(0): o = (.222"),
             ("SH.ball((0, .628, .212), (.024, .019, .025), B * .82);", "J = Geo((0, .640, .200)); J.tube([(0, .634, .196), (0, .627, .226), (0, .624, .240)], [(.030, .017), (.025, .015), (.006, .005)], B * .84, up=(0, 1, 0), rad=12, sub1=3);"), ("beak=SH,", "beak=SH, beccogiu=J,"), ("S = Geo()", "S = Geo()")):
    if a == b: continue
    assert B_.count(a) == 1, a; B_ = B_.replace(a, b)
B_ = B_.replace("(0, .698, .185), (0, .697, .222), (0, .676, .250), (0, .646, .255), (0, .622, .243), (0, .608, .228)", "(0, .706, .195), (0, .705, .236), (0, .684, .266), (0, .652, .272), (0, .628, .258), (0, .613, .242)").replace("SH.ball((0, .708, .205), (.040, .020, .024), P.pC, 16, 9)", "SH.ball((0, .716, .218), (.042, .021, .025), P.pC, 16, 9); SH.ball((0, .668, .276), (.0065, .0065, .0050), P.bianco, 8, 6)").replace("SH.ball((s * .016, .716, .2235), (.0040, .0032, .0032), P.pK, 8, 6)", "SH.ball((s * .017, .724, .2370), (.0042, .0034, .0034), P.pK, 8, 6)").replace("r=.041)", "r=.046)").replace("bo = (0, .660, .225)", "bo = (0, .668, .240)")
assert '.0065, .0065, .0050' in B_ and 'r=.046' in B_
exec(B_); PU, PI_ = pulcino()
# zampe del pullo separate, una per lato, con il perno all'anca
def dividi(g, piv):
    q = {}
    for lato in (1, -1):
        n = Geo(piv(lato)); mp = {}
        for t in range(0, len(g.i), 3):
            a = g.i[t:t + 3]
            if (g.p[a[0]][0] + g.p[a[1]][0] + g.p[a[2]][0]) * lato <= 0: continue
            for k in a:
                if k not in mp: mp[k] = n.v(add(g.p[k], g.o), g.n[k], g.c[k], *g.u[k])
                n.i.append(mp[k])
        q[lato] = n
    return q
Z = dividi(PU.pop('skin'), lambda l: (l * .084, .14, .045)); PU['zampaL'], PU['zampaR'] = Z[1], Z[-1]
# ================= L'UOVO CHE SI ROMPE =================
def uovo(R=.41, n_pezzi=8, seme=4):
    r = random.Random(seme); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1); vs = [v.co.copy() for v in bm.verts]; fs = [[v.index for v in f.verts] for f in bm.faces]; bm.free(); jit = [Vector((r.gauss(0, .022), r.gauss(0, .022), r.gauss(0, .022))) for _ in vs]; vs = [(v + j).normalized() for v, j in zip(vs, jit)]
    forma_ = lambda d, k=1.0: tuple(R * k * x for x in (d.x * (1 - .13 * max(0, d.y) + .02 * min(0, d.y)), d.y * (1.42 if d.y > 0 else 1.14), d.z * (1 - .13 * max(0, d.y) + .02 * min(0, d.y)))); semi = [Vector((0, 1, .25)).normalized()] + [Vector((math.sin(a) * .86, .48 + .10 * math.sin(i * 2.3), math.cos(a) * .86)).normalized() for i, a in enumerate([i / (n_pezzi - 1) * math.tau + .2 for i in range(n_pezzi - 1)])]; pz = []
    for f in fs:
        c = sum((vs[k] for k in f), Vector()) / 3; a = math.atan2(c.x, c.z); bordo = .10 + .085 * math.sin(a * 3 + 1) + .06 * math.sin(a * 7 + 2) + .035 * math.sin(a * 13)
        pz.append(0 if c.y < bordo else 1 + max(range(len(semi)), key=lambda i: c.dot(semi[i]) + .05 * math.sin(c.x * 17 + i) * math.cos(c.z * 15 + i * 2)))
    col = lambda p: np.array(lin('#f3ebdc')) * (1 + .05 * math.sin(p[0] * 23) * math.sin(p[1] * 19 + p[2] * 27)); dentro = np.array(lin('#f8efe2')); taglio = np.array(lin('#fffaf0')); q = {}
    for k in sorted(set(pz)):
        F = [f for f, z in zip(fs, pz) if z == k]; cen = [0, 0, 0] if k == 0 else [sum(forma_(vs[i])[a] for f in F for i in f) / (3 * len(F)) for a in range(3)]; g = Geo(tuple(cen)); lato = {}
        for sp, verso, cc in ((1.0, 1, None), (.945, -1, dentro)):
            mp = {}
            for f in F:
                a = [mp.setdefault(i, None) for i in f]
                for i in f:
                    if mp[i] is None: p = forma_(vs[i], sp); m = nor((vs[i].x, vs[i].y / 1.25, vs[i].z)); mp[i] = g.v(p, mul(m, verso), cc if cc is not None else col(p))
                t = [mp[i] for i in f]; g.i += t if verso > 0 else t[::-1]
        for f in F:
            for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])): lato[(a, b)] = 1
        for a, b in lato:
            if (b, a) in lato: continue
            p = [forma_(vs[a]), forma_(vs[b]), forma_(vs[b], .945), forma_(vs[a], .945)]; m = nor(cross(sub(p[1], p[0]), sub(p[3], p[0]))); t = [g.v(x, m, taglio) for x in p]; g.i += [t[0], t[2], t[1], t[0], t[3], t[2]]
        q['guscio' + str(k)] = g
    return q
UO = uovo()
def torta(): # pan di semi, glassa che cola, miglio sparso, una candelina per pullo
    r = random.Random(2); g = Geo(); pan, glassa, mig, cera_, filo_ = lin('#c98f4a'), lin('#fff3dc'), [lin(x) for x in ('#e9b93c', '#f3cf62', '#d99a2b', '#c96f3a')], [lin(x) for x in ('#ff8fa8', '#8fd0ff', '#ffe07a', '#b6e39a', '#d6b1ff')], lin('#3a2a20')
    def giro(prof, colr, n=36):
        f = len(g.p)
        for j, (R, y) in enumerate(prof):
            a, b = prof[max(0, j - 1)], prof[min(len(prof) - 1, j + 1)]; ny, nr = -(b[0] - a[0]), b[1] - a[1]; l = math.hypot(ny, nr) or 1
            for i in range(n + 1): t = i / n * math.tau; k = R if not callable(R) else R(t); h = y(t) if callable(y) else y; g.v((math.sin(t) * k, h, math.cos(t) * k), nor((math.sin(t) * nr / l, ny / l, math.cos(t) * nr / l)), colr(t, j) if callable(colr) else colr)
        for j in range(len(prof) - 1):
            for i in range(n): a = f + j * (n + 1) + i; b = a + n + 1; g.i += [a, a + 1, b, a + 1, b + 1, b]
    giro([(.02, .0), (.36, .0), (.385, .04), (.385, .32), (.36, .36)], lambda t, j: pan * (.88 + .16 * math.sin(t * 23 + j * 2)))
    n = 44; f = len(g.p); col_ = lambda t: .10 + .055 * math.sin(t * 5 + 1) + .035 * math.sin(t * 11)
    for j, (R, h) in enumerate(((.405, 0), (.410, .5), (.402, 1), (.34, 1.25), (.0, 1.3))):
        for i in range(n + 1): t = i / n * math.tau; y = (.36 - col_(t) * (1 - h) if h <= 1 else .36) + (.03 if h > 1 else 0) + (.012 if h > 1.27 else 0); g.v((math.sin(t) * R, y, math.cos(t) * R), nor((math.sin(t) * (1 if h < 1 else .5 if h < 1.27 else 0), (0 if h < 1 else 1), math.cos(t) * (1 if h < 1 else .5 if h < 1.27 else 0))), glassa)
    for j in range(4):
        for i in range(n): a = f + j * (n + 1) + i; b = a + n + 1; g.i += [a, a + 1, b, a + 1, b + 1, b]
    for i in range(90): a = r.uniform(0, math.tau); q = .37 * math.sqrt(r.random()); g.ball((math.sin(a) * q, .402, math.cos(a) * q), (.017,) * 3, mig[i % 4], 6, 4)
    for i in range(70): a = r.uniform(0, math.tau); g.ball((math.sin(a) * .388, r.uniform(.03, .22), math.cos(a) * .388), (.014,) * 3, mig[i % 4] * .8, 6, 4)
    for i in range(5): a = i / 5 * math.tau; x, z = math.sin(a) * .17, math.cos(a) * .17; g.tube([(x, .39, z), (x, .55, z), (x, .67, z)], [(.022, .022)] * 3, lambda t, y, c=cera_[i]: c * (.8 + .3 * (math.sin(t * 40) > 0)), up=(1, 0, 0), rad=10, sub1=4); g.ball((x, .67, z), (.022, .010, .022), cera_[i], 10, 6); g.tube([(x, .67, z), (x, .70, z)], [(.004, .004)] * 2, filo_, up=(1, 0, 0), rad=5, sub1=1)
    return g
TO = torta()
# ================= IL PIUMINO DEL PULLO: migliaia di ciuffetti di fili sottili, fotografati sulla pelle come le penne della mamma =================
def piumino():
    r = random.Random(11); hc0 = (0, .70, .055); uv_uniche(PU['petto'], 30, 20, 0); uv_uniche(PU['viso'], 34, 24, .5)
    bc_ = lambda p: cm(cm(P.pY, P.pG, ss(-.02, -.20, p[2]) * .40), P.pL, ss(0, .2, p[2]) * .75); hc_ = lambda p: cm(cm(cm(P.pY, P.pG, ss(0, -.14, p[2]) * .30), P.pL, ss(.10, .22, p[2]) * .4), P.pO, ss(.076, .030, math.hypot((abs(p[0]) - .150) * .6, p[1] - .640, p[2] - .105)) * .95)
    def fili(nome, f, c0, n, colr, L, W, giu, g, mat):
        V, Fc, C = [], [], []
        for i in range(n):
            o = hit(f, c0, fib(i, n)); m = grad(f, o); base = np.array(rgb(colr(o))); tono = r.uniform(.84, 1.10); fl = flow(m, giu(o)); ciuffo = nor((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1)))
            for k in range(6):
                d = flow(m, add(add(fl, ciuffo, .55), nor((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))), .45)); Lf = L * r.uniform(.65, 1.25); w = W * r.uniform(.7, 1.25); sd = nor(cross(d, m)); k0 = len(V); al = r.uniform(.22, .58); sv = r.gauss(0, .30); luce = tono * r.uniform(.90, 1.10)
                for t in (0, .33, .67, 1):
                    q = add(add(add(o, d, Lf * t), m, Lf * al * t * (1 - .42 * t) - .003), sd, Lf * sv * t * t); ww = w * (1 - .72 * t) / 2; cc = base * luce * (.60 + .50 * t) + np.array((.05, .045, .03)) * t; V += [B3(add(q, sd, ww)), B3(add(q, sd, -ww))]; C += [cc, cc]
                Fc += [(k0 + 2 * a, k0 + 2 * a + 1, k0 + 2 * a + 3, k0 + 2 * a + 2) for a in range(3)]
        k0 = len(V); V += [B3(add(add(p, g.o), nn, -.007)) for p, nn in zip(g.p, g.n)]; C += [np.array(rgb(colr(add(p, g.o)))) * .55 for p in g.p]; Fc += [tuple(k0 + x for x in g.i[a:a + 3]) for a in range(0, len(g.i), 3)] # la pelle sotto
        me = bpy.data.meshes.new(nome); me.from_pydata(V, [], Fc); me.update(); at = me.attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.concatenate([np.clip(np.array(C), 0, 1), np.ones((len(C), 1))], 1).astype(np.float32).ravel()); me.materials.append(mat); ob = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(ob); return ob
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.max_bounces = 4; sc.cycles.use_denoising = False; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (1, 1, 1, 1); bg.inputs[1].default_value = 1.15; sc.view_settings.view_transform = 'Standard'
    m = bpy.data.materials.new('filo'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .9; b.inputs['Specular IOR Level'].default_value = .05; a = m.node_tree.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; m.node_tree.links.new(a.outputs['Color'], b.inputs['Base Color'])
    alti = [fili('fili_corpo', pullF, (0, .31, 0), 9500, bc_, .085, .0062, lambda o: (0, -1, -.25), PU['petto'], m), fili('fili_testa', pullH, hc0, 8200, hc_, .060, .0052, lambda o: add(nor(sub(o, (0, .665, .24))), (0, -.2, -.5)), PU['viso'], m)]
    im = {k: bpy.data.images.new('p' + k, 1024, 512) for k in ('col', 'nor')}; im['nor'].colorspace_settings.name = 'Non-Color'; bassi = []
    for nome, g in (('petto', PU['petto']), ('viso', PU['viso'])):
        me = bpy.data.meshes.new(nome); me.from_pydata([B3(add(p, g.o)) for p in g.p], [], [tuple(g.i[k:k + 3]) for k in range(0, len(g.i), 3)]); uv = me.uv_layers.new(name='U'); [setattr(uv.data[l.index], 'uv', g.u[l.vertex_index]) for l in me.loops]; me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.update(); k = bpy.data.materials.new('b_' + nome); k.use_nodes = True; tx = k.node_tree.nodes.new('ShaderNodeTexImage'); k.node_tree.nodes.active = tx; me.materials.append(k); o = bpy.data.objects.new(nome, me); sc.collection.objects.link(o); bassi.append((o, tx))
    for quale, camp in (('col', 48), ('nor', 16)):
        sc.cycles.samples = camp
        for i, ((o, tx), alto) in enumerate(zip(bassi, alti)):
            tx.image = im[quale]; [q.select_set(False) for q in sc.objects]; alto.select_set(True); o.select_set(True); bpy.context.view_layer.objects.active = o
            for q in alti: q.hide_render = q is not alto
            for q, _ in bassi: q.hide_render = q is not o
            kw = dict(use_selected_to_active=True, cage_extrusion=.045, max_ray_distance=.10, margin=8, use_clear=i == 0); bpy.ops.object.bake(type='DIFFUSE', pass_filter={'COLOR', 'DIRECT', 'INDIRECT'}, **kw) if quale == 'col' else bpy.ops.object.bake(type='NORMAL', normal_space='TANGENT', **kw); print('RISULTATO piumino', quale, o.name)
    for k, q in (('col', 88), ('nor', 82)):
        g = im[k]; g.filepath_raw = os.path.join(OUT, 'p' + k + '.png'); g.file_format = 'PNG'; g.save(); sc.render.image_settings.file_format = 'WEBP'; sc.render.image_settings.color_mode = 'RGB'; sc.render.image_settings.quality = q; g.save_render(os.path.join(OUT, 'p' + k + '.webp'), scene=sc)
# ================= USCITA =================
def b64(a): return base64.b64encode(a.tobytes()).decode()
def pacco(g, colori=True):
    p = np.array(g.p, np.float32); lo, hi = p.min(0), p.max(0); q = np.round((p - lo) / np.maximum(hi - lo, 1e-9) * 65535).astype(np.uint16); n = np.clip(np.round(np.array(g.n, np.float32) * 127), -127, 127).astype(np.int8); u = np.array(g.u, np.float32); ul, uh = u.min(0), u.max(0); uq = np.round((u - ul) / np.maximum(uh - ul, 1e-9) * 65535).astype(np.uint16); c = np.array([x if len(x) == 3 else rgb(x) for x in g.c]); c = np.clip(np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-6) ** (1 / 2.4) - .055), 0, 1)
    return dict(n=len(p), o=[round(float(x), 5) for x in g.o], lo=[round(float(x), 6) for x in lo], hi=[round(float(x), 6) for x in hi], ul=[round(float(x), 5) for x in ul], uh=[round(float(x), 5) for x in uh], p=b64(q), N=b64(n), u=b64(uq), c=b64(np.round(c * 255).astype(np.uint8)), i=b64(np.array(g.i, np.uint32 if len(p) > 65535 else np.uint16)))
def ammorbidisci(forza=.60, luce=.94): # il piumino vero e' soffice: i fili si vedono appena, tra l'uno e l'altro non c'e' mai il nero
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.view_settings.view_transform = 'Standard'; g = bpy.data.images.load(os.path.join(OUT, 'pcol.png')); W, H = g.size; a = np.empty(W * H * 4, np.float32); g.pixels.foreach_get(a); a = a.reshape(H, W, 4)[:, :, :3]; a = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4) if g.colorspace_settings.name == 'Non-Color' else a; out = np.zeros_like(a)
    def sfuma(x, R):
        for ax in (0, 1):
            p = np.concatenate([np.flip(x, 0)[-R - 1:], x, np.flip(x, 0)[:R]], 0) if ax == 0 else np.concatenate([x[:, -R - 1:], x, x[:, :R]], 1); c = np.cumsum(p, ax); x = (c[2 * R + 1:] - c[:-2 * R - 1]) / (2 * R + 1) if ax == 0 else (c[:, 2 * R + 1:] - c[:, :-2 * R - 1]) / (2 * R + 1)
        return x
    for x0 in (0, W // 2):
        q = a[:, x0:x0 + W // 2]; q = np.where(q.sum(2, keepdims=True) < .004, np.nan, q); m = np.nanmean(q, axis=(0, 1)); q = np.where(np.isnan(q), m, q); b = sfuma(sfuma(q, 9), 9); L = q.mean(2, keepdims=True); Lb = b.mean(2, keepdims=True); d = np.clip(L / np.maximum(Lb, 1e-4) - 1, -1, 1.6); fino = sfuma(d, 1) * .6 + d * .4; out[:, x0:x0 + W // 2] = b / Lb * (Lb * 1.55 * luce) * (1 + forza * fino)
    out = np.clip(out, 0, 1); s = np.where(out <= .0031308, out * 12.92, 1.055 * out ** (1 / 2.4) - .055); n = bpy.data.images.new('morbido', W, H); n.colorspace_settings.name = 'sRGB'; n.pixels.foreach_set(np.concatenate([s, np.ones((H, W, 1))], 2).astype(np.float32).ravel()); n.update(); n.filepath_raw = os.path.join(OUT, 'pcol_morbido.png'); n.file_format = 'PNG'; n.save(); sc.render.image_settings.file_format = 'WEBP'; sc.render.image_settings.color_mode = 'RGB'; sc.render.image_settings.quality = 88
    k = bpy.data.images.load(os.path.join(OUT, 'pcol_morbido.png')); k.save_render(os.path.join(OUT, 'pcol.webp'), scene=sc)
PULLO = 'solo_pullo' in sys.argv
if not FORME and not PULLO: fotografa()
if not FORME: piumino()
ammorbidisci()
if FORME: uv_uniche(PU['petto'], 30, 20, 0); uv_uniche(PU['viso'], 34, 24, .5)
o = dict(off=dict(HEAD=HEAD, WING=WING, PH=PH, PW=PW), mamma=dict(MI, g={k: pacco(g) for k, g in MA.items() if g.p}), pullo=dict(PI_, g={k: pacco(g) for k, g in PU.items() if g.p}), uovo={k: pacco(g) for k, g in UO.items()}, torta=pacco(TO))
for k in ('col', 'nor', 'pcol', 'pnor'): o[k] = 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(OUT, k + '.webp'), 'rb').read()).decode()
open(os.path.join(OUT, 'famiglia.js'), 'w', newline='\n', encoding='utf-8').write('// generato da art/blender/famiglia.py: non modificare a mano\nexport default ' + json.dumps(o, separators=(',', ':')) + ';\n')
print('RISULTATO', {k: sum(len(g.i) for g in d.values()) // 3 for k, d in (('mamma', MA), ('pullo', PU), ('uovo', UO))}, os.path.getsize(os.path.join(OUT, 'famiglia.js')) // 1024, 'KB', [os.path.getsize(os.path.join(OUT, k + '.webp')) // 1024 for k in ('col', 'nor', 'pcol', 'pnor')])
