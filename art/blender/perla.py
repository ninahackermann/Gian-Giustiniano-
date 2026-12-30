"""La famiglia perlata del nido del Vulcano: le stesse forme di famiglia.py con un altro mantello. Nuca, dorso e spalle a scaglie (ogni piuma color
crema con l'orlo grigio), faccia giallo chiaro, petto beige; i pulli hanno il piumino davanti e le prime penne perlate sul dorso e sul capo.
Colore e rilievo si fotografano sulla pelle come per la famiglia grigia; ali, coda e ciuffo li disegna il gioco, penna per penna, con il tipo di penna
che esce da qui. blender --background --python perla.py -- cartella_uscita [campioni] [solo_mamma|solo_pullo|solo_tipi]"""
import sys, os
QUI_ = os.path.dirname(os.path.abspath(__file__)); ARG = sys.argv[sys.argv.index('--') + 1:]; CAMP = next((int(a) for a in ARG if a.isdigit()), 40)
F_ = open(os.path.join(QUI_, 'famiglia.py'), encoding='utf-8').read(); F_ = F_[:F_.index("PULLO = 'solo_pullo' in sys.argv")]
TIPO = [0, 0.0]
def etichetta(A): # il tipo di ogni penna: 1 remiganti, 2 terziarie, 3 fascia, 4 copritrici, 5 e 6 coda, 7 e 8 copritrici della coda, 10 fondo dell'ala
    for a, b in (("a = s * i * .046;", "TIPO[0] = 6 if i > 2 else 5; a = s * i * .046;"), ("    for k in range(3 if fine else 2): # copritrici", "    TIPO[0] = 7\n    for k in range(3 if fine else 2): # copritrici"), ("    for i in range(7): a = (i - 3) * .2;", "    TIPO[0] = 8\n    for i in range(7): a = (i - 3) * .2;"), ("    F = P.feet", "    TIPO[0] = 0; F = P.feet"),
                 ("    for j in range(10):\n", "    TIPO[0] = 10\n    for j in range(10):\n"), ("lay(.40,", "TIPO[0] = 1; lay(.40,"), ("lay(.28,", "TIPO[0] = 2; lay(.28,"), ("lay(.12 + .02", "TIPO[0] = 3; lay(.12 + .02"), ("            lay(d, q, d + (.105", "            TIPO[0] = 4; lay(d, q, d + (.105")):
        assert A.count(a) == 1, (a, A.count(a)); A = A.replace(a, b)
    return A
def marca(Geo): # ogni punto ricorda il tipo e la sorte della sua penna, senza toccare i numeri a caso delle forme
    import random as R_
    caso = R_.Random(3); i0, v0, f0 = Geo.__init__, Geo.v, Geo.feather
    def init(s, off=(0, 0, 0)): i0(s, off); s.z = []
    def v(s, *a, **k): s.z.append((TIPO[0], int(TIPO[1] * 255))); return v0(s, *a, **k)
    def feather(s, *a, **k): TIPO[1] = caso.random(); return f0(s, *a, **k)
    Geo.__init__, Geo.v, Geo.feather = init, v, feather
for a, b in (("exec(A_); MA, MI = seduta('nido')", "A_ = etichetta(A_); marca(Geo); exec(A_); MA, MI = seduta('nido')"),): assert F_.count(a) == 1, a; F_ = F_.replace(a, b)
exec(F_)
# ---------- le tinte della perlata ----------
Q = {k: lin(v) for k, v in dict(crema='#f3eccb', giallo='#f3e6a0', orlo='#6b645c', orlo2='#7d776d', petto='#bcb6a8', pancia='#cac3b4', fianco='#aba497', collo='#d3cec2', faccia='#f1de8c', fronte='#f3e08a', guancia='#e27f45', piumino='#f6da72', chiaro='#fbeeb6', cenere='#c9c0a4', pguancia='#ef8b47').items()}
mm = lambda a, b, t: a + (b - a) * t
HC = (0, .166, .040); HK = .945
dorso = lambda p: ss(.024, -.020, p[2] - .038 * ss(0, .10, p[1]) - .10 * abs(p[0]) + .040 * ss(-.02, -.10, p[1])) # quanto un punto del corpo sta sul dorso
def testaL(p): return (p[0] - HC[0]) / HK, (p[1] - HC[1]) / HK, (p[2] - HC[2]) / HK
def nuca(p): x, y, z = testaL(p); return ss(-.008, -.026, z + .24 * y + .10 * abs(x))
def corpoC(p): # petto e pancia beige chiaro e caldo, i fianchi un poco piu' scuri, il collo sfuma verso la faccia
    c = mm(Q['petto'], Q['pancia'], ss(.0, -.11, p[1]) * ss(-.03, .05, p[2])); c = mm(c, Q['fianco'], ss(.03, .065, abs(p[0])) * .55); c = mm(c, Q['orlo2'] * 1.25, dorso(p) * .5); return mm(c, testaC(p), ss(.080, .116, p[1] + .10 * (p[2] - .03)))
def testaC(p, guancia=1):
    x, y, z = testaL(p); m = ss(-.018, .016, z + .34 * y + .005 * math.sin(y * 300 + x * 200)) * ss(-.064, -.030, y + .22 * z - .002); a = mm(Q['collo'], Q['faccia'], m); a = mm(a, Q['fronte'] * 1.05, ss(.02, .05, y) * ss(-.02, .02, z))
    dx = (abs(x) - .046) * .5; dy = y + .017; dz = z + .001; dd = math.sqrt(dx * dx + dy * dy + dz * dz) + .0012 * math.sin(y * 900 + z * 700); a = mm(a, Q['collo'] * 1.05, ss(.030, .020, dd) * ss(.012, -.004, z)); return mm(a, Q['guancia'], ss(.0210, .0130, dd) * .95 * guancia)
class Scaglie(Penne): # penne con il disegno: s.w = quanto e' perlata, s.k = colore dell'orlo
    def __init__(s): super().__init__(); s.w = []; s.k = []
    def ogg(s, nome, mat):
        o = super().ogg(nome, mat); me = o.data; n = len(s.v); w = np.array(s.w, np.float32) if s.w else np.zeros(n, np.float32); a = me.attributes.new('Perla', 'FLOAT', 'POINT'); a.data.foreach_set('value', w); k = np.array(s.k, np.float32) if s.k else np.zeros((n, 3), np.float32); b = me.attributes.new('Orlo', 'FLOAT_COLOR', 'POINT'); b.data.foreach_set('color', np.concatenate([k, np.ones((n, 1), np.float32)], 1).astype(np.float32).ravel()); return o
def scaglie(f, c, n, crema, orlo, peso, L0, W0, giu, r, alz, su, skip=lambda o: False, N=None, bordo=.04, posto=None, affonda=0.0):
    N = N or Scaglie()
    for i in range(n):
        o = hit(f, c, fib(i, n))
        if skip(o): continue
        q0 = peso(o)
        if q0 < .06: continue
        m = grad(f, o); d = flow(m, giu(o)); d = nor(add(d, cross(m, d), r.gauss(0, .06))); Lf = L0(o) * r.uniform(.92, 1.10); up = r.uniform(*alz); w = W0(o) * r.uniform(.94, 1.10); k0 = len(N.v); q1 = ss(.10, .62, q0); cr = np.array(crema(o)) * r.uniform(.94, 1.05); cr = cr if posto is None else mm(np.array(posto(o)), cr, q1); s0 = su - affonda * (1 - q1); ol = np.array(orlo(o)) * r.uniform(.85, 1.15)
        def path(t): h = s0 + Lf * up * t; p = add(add(o, d, Lf * t), m, h); g = grad(f, p); e = f(p) - h; return add(p, g, -e), g
        N.penna(path, Lf, w, lambda q: cr, r, bordo=bordo); a = len(N.v) - k0; N.w += [q1] * a; N.k += [ol] * a
    return N
def materia(m): # la penna: barbe sottili, e nelle perlate la crema con l'orlo grigio e una fiammella scura lungo il calamo
    m.use_nodes = True; t = m.node_tree; N, K = t.nodes, t.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = .75; b.inputs['Specular IOR Level'].default_value = .15
    def at(n): a = N.new('ShaderNodeAttribute'); a.attribute_name = n; return a
    def mt(op, x, y=None, z=None):
        n = N.new('ShaderNodeMath'); n.operation = op
        for i, q in enumerate((x, y, z)):
            if q is None: continue
            if isinstance(q, (int, float)): n.inputs[i].default_value = q
            else: K.new(q, n.inputs[i])
        return n.outputs[0]
    def sm(a_, b_, x): n = N.new('ShaderNodeMapRange'); n.interpolation_type = 'SMOOTHSTEP'; n.inputs['From Min'].default_value = a_; n.inputs['From Max'].default_value = b_; K.new(x, n.inputs['Value']); return n.outputs['Result']
    def mescola(f, a_, b_): n = N.new('ShaderNodeMix'); n.data_type = 'RGBA'; q = [i for i in n.inputs if i.enabled]; K.new(f, q[0]); K.new(a_, q[1]); K.new(b_, q[2]); return [o for o in n.outputs if o.enabled][0]
    a, u, w, k = at('Col'), at('EU'), at('Perla'), at('Orlo'); s = N.new('ShaderNodeSeparateXYZ'); K.new(u.outputs['Vector'], s.inputs[0]); e, tt = s.outputs[0], s.outputs[1]; ab = mt('ABSOLUTE', e)
    fase = mt('SUBTRACT', mt('MULTIPLY', tt, 88.0), mt('MULTIPLY', mt('POWER', ab, 1.3), 21.0)); barbe = mt('ADD', mt('MULTIPLY', mt('SINE', fase), .5), .5)
    giro = mt('SQRT', mt('ADD', mt('MULTIPLY', ab, ab), mt('POWER', mt('MAXIMUM', mt('DIVIDE', mt('SUBTRACT', tt, .60), .40), 0.0), 2.0))) # 1 = l'orlo della penna
    orlo = sm(.72, .90, mt('ADD', giro, mt('MULTIPLY', mt('SINE', fase), .025))); radice = sm(.36, .22, tt); fiamma = mt('MULTIPLY', sm(.20, .05, ab), sm(.86, .60, tt)); scuro = mt('MAXIMUM', mt('MAXIMUM', orlo, radice), mt('MULTIPLY', fiamma, .45)); col = mescola(mt('MULTIPLY', scuro, w.outputs['Fac']), a.outputs['Color'], k.outputs['Color'])
    lu = mt('ADD', mt('MULTIPLY', barbe, .20), .88); mx = N.new('ShaderNodeVectorMath'); mx.operation = 'SCALE'; K.new(col, mx.inputs[0]); K.new(lu, mx.inputs['Scale']); K.new(mx.outputs[0], b.inputs['Base Color']); bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .5; bu.inputs['Distance'].default_value = .0006; K.new(barbe, bu.inputs['Height']); K.new(bu.outputs[0], b.inputs['Normal']); return m
def studio(luce):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.max_bounces = 3; sc.cycles.use_denoising = False; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (1, 1, 1, 1); bg.inputs[1].default_value = luce; sc.view_settings.view_transform = 'Standard'; return sc
def pelle(nome, g): # la forma bassa, con le sue UV
    me = bpy.data.meshes.new(nome); me.from_pydata([B3(add(p, g.o)) for p in g.p], [], [tuple(g.i[k:k + 3]) for k in range(0, len(g.i), 3)]); uv = me.uv_layers.new(name='U'); [setattr(uv.data[l.index], 'uv', g.u[l.vertex_index]) for l in me.loops]; me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.update(); k = bpy.data.materials.new('b_' + nome); k.use_nodes = True; tx = k.node_tree.nodes.new('ShaderNodeTexImage'); k.node_tree.nodes.active = tx; me.materials.append(k); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); return o, tx
def fondo(nome, g, colr, giu_, mat): # la pelle sotto le penne
    me = bpy.data.meshes.new(nome); me.from_pydata([B3(add(add(p, g.o), n, -giu_)) for p, n in zip(g.p, g.n)], [], [tuple(g.i[a:a + 3]) for a in range(0, len(g.i), 3)]); me.update()
    at = me.attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.array([(*np.clip(colr(add(p, g.o)), 0, 1), 1) for p in g.p], np.float32).ravel()); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.materials.append(mat); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); return o
def leggi(im): a = np.empty(im.size[0] * im.size[1] * 4, np.float32); im.pixels.foreach_get(a); return a.reshape(im.size[1], im.size[0], 4)
def scatta(sc, coppie, nomi, W, H, gabbia, raggio, qual, soffice=.3, mis=None): # coppie = [(bassa, tx, [alte])], nomi = file del colore e del rilievo; soffice = quanto conta il colore senza ombre; mis = misura del rilievo
    tutte = [q for _, _, a in coppie for q in a]
    for nome, quale, camp, q in ((nomi[0], 'puro', max(4, CAMP // 6), 0), (nomi[0], 'col', CAMP, qual[0]), (nomi[1], 'nor', max(6, CAMP // 4), qual[1])):
        im = bpy.data.images.new(nome + quale, *((W, H) if quale != 'nor' or not mis else mis)); sc.cycles.samples = camp
        if quale == 'nor': im.colorspace_settings.name = 'Non-Color'
        for i, (o, tx, alte) in enumerate(coppie):
            tx.image = im
            for z in sc.objects: z.select_set(False)
            for z in tutte: z.hide_render = z not in alte
            for z, _, _ in coppie: z.hide_render = z is not o
            for z in alte: z.select_set(True)
            o.select_set(True); bpy.context.view_layer.objects.active = o; kw = dict(use_selected_to_active=True, cage_extrusion=gabbia, max_ray_distance=raggio, margin=10, use_clear=i == 0)
            bpy.ops.object.bake(type='DIFFUSE', pass_filter={'COLOR'} if quale == 'puro' else {'COLOR', 'DIRECT', 'INDIRECT'}, **kw) if quale != 'nor' else bpy.ops.object.bake(type='NORMAL', normal_space='TANGENT', **kw); print('RISULTATO foto', nome, quale, o.name, flush=True)
        if quale == 'puro': puro = leggi(im); continue
        if quale == 'col': a = leggi(im); a[:, :, :3] = np.clip(a[:, :, :3] * 1.04 * (1 - soffice) + puro[:, :, :3] * soffice, 0, 1); im.pixels.foreach_set(a.ravel()); im.update()
        im.filepath_raw = os.path.join(OUT, nome + '.png'); im.file_format = 'PNG'; im.save(); s = sc.render.image_settings; s.file_format = 'WEBP'; s.color_mode = 'RGB'; s.quality = q; im.save_render(os.path.join(OUT, nome + '.webp'), scene=sc)
def mamma():
    sc = studio(1.12); m = materia(bpy.data.materials.new('penna')); r = random.Random(5); becco = (0, .156, .108)
    def giu(o): t = ss(.02, -.12, o[1]); return (0, -1 + .62 * t, -.22 - .95 * ss(.01, -.05, o[2]) - .5 * t)
    def liscio(N): a = Scaglie(); a.v, a.f, a.c, a.u = N.v, N.f, N.c, N.u; return a
    vero = globals()['rgb']; globals()['rgb'] = lambda w: np.asarray(w) # i colori qui sono gia' colori
    corpo = liscio(copri(bodyF, (0, -.02, 0), 5200, corpoC, lambda o: .021 + .010 * ss(.06, -.06, o[1]), lambda o: .0125 + .0060 * ss(.06, -.06, o[1]), giu, r, (.030, .070), lambda o: dorso(o) > .80 and o[1] < .100)).ogg('penne_corpo', m)
    ea = [e['p'] for e in MI['eyes']]; occhio = lambda o: any(ln(sub(e, o)) < .0118 for e in ea); versoT = lambda o: add(nor(sub(o, becco)), (0, -.14, -.30))
    capo = liscio(copri(H['f'], HC, 5200, testaC, lambda o: .0085 + .0085 * ss(.055, -.02, o[2]), lambda o: .0050 + .0040 * ss(.055, -.02, o[2]), versoT, r, (.03, .075), lambda o: occhio(o) or nuca(o) > .85)).ogg('penne_testa', m)
    globals()['rgb'] = vero
    crema = lambda o: mm(Q['crema'], Q['giallo'], .30 + .30 * math.sin(o[0] * 90 + o[1] * 70)); orlo = lambda o: mm(Q['orlo'], Q['orlo2'], ss(.02, .10, o[1]))
    fc, ft = fondo('fondo_corpo', MA['petto'], lambda p: mm(corpoC(p), Q['orlo'], dorso(p)) * .8, .0014, m), fondo('fondo_testa', MA['head'], lambda p: mm(testaC(p), Q['orlo2'], nuca(p)) * .8, .0014, m)
    S = scaglie(bodyF, (0, -.02, 0), 980, crema, orlo, lambda o: dorso(o) * ss(.075, .050, o[1]), lambda o: .0275, lambda o: .0175, giu, r, (.045, .080), .0010, posto=corpoC, affonda=.0012) # dorso: scaglie grandi
    scaglie(bodyF, (0, -.02, 0), 1900, crema, orlo, lambda o: dorso(o) * ss(.050, .068, o[1]), lambda o: .0185, lambda o: .0118, giu, r, (.050, .090), .0016, N=S, posto=corpoC, affonda=.0016) # spalle e collo: piu' fitte
    dietro = S.ogg('perle_corpo', m); N2 = scaglie(H['f'], HC, 900, lambda o: mm(Q['crema'], Q['giallo'], .75 * ss(-.03, .03, testaL(o)[2] + .3 * testaL(o)[1])), lambda o: Q['orlo2'], nuca, lambda o: .0118, lambda o: .0082, versoT, r, (.05, .09), .0008, occhio, posto=testaC, affonda=.0010).ogg('perle_testa', m)
    scatta(sc, [(*pelle('petto', MA['petto']), [corpo, dietro, fc]), (*pelle('head', MA['head']), [capo, N2, ft])], ('famiglia_col_perla', 'famiglia_nor_perla'), 2048, 1024, .012, .030, (78, 72), .30, (1536, 768))
def pullo():
    r = random.Random(11); hc0 = (0, .70, .055); uv_uniche(PU['petto'], 30, 20, 0); uv_uniche(PU['viso'], 34, 24, .5); sc = studio(1.15); sc.cycles.max_bounces = 4
    schiena = lambda p: ss(.045, -.045, p[2] - .055 * ss(.30, .55, p[1]) - .12 * abs(p[0])) * ss(.07, .17, p[1]); capo = lambda p: ss(-.020, -.100, p[2] - .055 + .20 * (p[1] - .70) + .16 * abs(p[0])) # dove le prime penne hanno gia' preso il posto del piumino
    def bc_(p): return mm(mm(Q['piumino'], Q['chiaro'], .25 + .60 * ss(0, .2, p[2])), Q['cenere'], .55 * schiena(p))
    def hc_(p): c = mm(mm(Q['piumino'], Q['chiaro'], ss(.10, .22, p[2]) * .35), Q['cenere'], .45 * capo(p)); return mm(c, Q['pguancia'], ss(.074, .036, math.hypot((abs(p[0]) - .150) * .6, p[1] - .640, p[2] - .105)))
    m = bpy.data.materials.new('filo'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .9; b.inputs['Specular IOR Level'].default_value = .05; a = m.node_tree.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; m.node_tree.links.new(a.outputs['Color'], b.inputs['Base Color']); pm = materia(bpy.data.materials.new('penna'))
    def fili(nome, f, c0, n, colr, L, W, giu, g):
        V, Fc, C = [], [], []
        for i in range(n):
            o = hit(f, c0, fib(i, n)); mz = grad(f, o); base = np.array(colr(o)); tono = r.uniform(.88, 1.08); fl = flow(mz, giu(o)); ciuffo = nor((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1)))
            for k in range(6):
                d = flow(mz, add(add(fl, ciuffo, .55), nor((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))), .45)); Lf = L * r.uniform(.65, 1.25); w = W * r.uniform(.7, 1.25); sd = nor(cross(d, mz)); k0 = len(V); al = r.uniform(.15, .40); sv = r.gauss(0, .30); luce = tono * r.uniform(.92, 1.08)
                for t in (0, .33, .67, 1):
                    q = add(add(add(o, d, Lf * t), mz, Lf * al * t * (1 - .42 * t) - .003), sd, Lf * sv * t * t); ww = w * (1 - .72 * t) / 2; cc = base * luce * (.72 + .36 * t); V += [B3(add(q, sd, ww)), B3(add(q, sd, -ww))]; C += [cc, cc]
                Fc += [(k0 + 2 * a, k0 + 2 * a + 1, k0 + 2 * a + 3, k0 + 2 * a + 2) for a in range(3)]
        k0 = len(V); V += [B3(add(add(p, g.o), nn, -.007)) for p, nn in zip(g.p, g.n)]; C += [np.array(colr(add(p, g.o))) * .70 for p in g.p]; Fc += [tuple(k0 + x for x in g.i[a:a + 3]) for a in range(0, len(g.i), 3)]
        me = bpy.data.meshes.new(nome); me.from_pydata(V, [], Fc); me.update(); at = me.attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.concatenate([np.clip(np.array(C), 0, 1), np.ones((len(C), 1))], 1).astype(np.float32).ravel()); me.materials.append(m); ob = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(ob); return ob
    versoB = lambda o: (0, -1, -.25); versoC = lambda o: add(nor(sub(o, (0, .665, .24))), (0, -.2, -.5))
    a1 = fili('fili_corpo', pullF, (0, .31, 0), 9500, bc_, .080, .0066, versoB, PU['petto']); a2 = fili('fili_testa', pullH, hc0, 8200, hc_, .056, .0056, versoC, PU['viso'])
    crema = lambda o: mm(Q['crema'], Q['giallo'], .55 + .35 * math.sin(o[0] * 21 + o[1] * 17)); orlo = lambda o: Q['orlo'] * 1.05
    s1 = scaglie(pullF, (0, .31, 0), 620, crema, orlo, schiena, lambda o: .080, lambda o: .052, versoB, r, (.05, .11), .022, posto=bc_, affonda=.026).ogg('perle_schiena', pm); s2 = scaglie(pullH, hc0, 760, crema, lambda o: Q['orlo2'], capo, lambda o: .050, lambda o: .034, versoC, r, (.05, .11), .016, posto=hc_, affonda=.020).ogg('perle_capo', pm)
    scatta(sc, [(*pelle('petto', PU['petto']), [a1, s1]), (*pelle('viso', PU['viso']), [a2, s2])], ('famiglia_pcol_perla', 'famiglia_pnor_perla'), 1536, 768, .055, .12, (80, 72), .62, (1024, 512))
if 'solo_pullo' not in ARG and 'solo_tipi' not in ARG: mamma()
if 'solo_mamma' not in ARG and 'solo_tipi' not in ARG: pullo()
z = lambda g, tipo=None: b64(np.array([(t if tipo is None else tipo, q) for t, q in g.z], np.uint8))
json.dump(dict(m_wing=z(MA['wingL']), m_body=z(MA['body']), m_crest=z(MA['crest'], 9), p_wing=z(PU['wingL'], 4), p_head=z(PU['head'], 9), n={k: len(g.p) for k, g in (('m_wing', MA['wingL']), ('m_body', MA['body']), ('m_crest', MA['crest']), ('p_wing', PU['wingL']), ('p_head', PU['head']))}), open(os.path.join(OUT, 'tipi.json'), 'w'))
open(os.path.join(OUT, 'famiglia_perla.js'), 'w', newline='\n', encoding='utf-8').write("// generato da art/blender/perla.py: non modificare a mano\nconst U = n => new URL('../foto/' + n, import.meta.url).href;\nexport default { col: U('famiglia_col_perla.webp'), nor: U('famiglia_nor_perla.webp'), pcol: U('famiglia_pcol_perla.webp'), pnor: U('famiglia_pnor_perla.webp'), z: " + json.dumps(dict(m_wing=z(MA['wingL']), m_body=z(MA['body']), m_crest=z(MA['crest'], 9), p_wing=z(PU['wingL'], 4), p_head=z(PU['head'], 9)), separators=(',', ':')) + " };\n")
print('RISULTATO tipi', {k: len(g.p) for k, g in (('m_wing', MA['wingL']), ('m_body', MA['body']), ('m_crest', MA['crest']), ('p_wing', PU['wingL']), ('p_head', PU['head']))}, [(k, os.path.getsize(os.path.join(OUT, k)) // 1024) for k in os.listdir(OUT) if k.endswith('.webp')])
