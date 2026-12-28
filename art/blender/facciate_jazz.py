"""Pista Jazz: le case delle quattro epoche, modellate mattone per mattone e fotografate di fronte in un unico foglio 4x3
(New Orleans, Harlem, 52a Strada, Los Angeles), una volta di giorno e una con le sole luci accese; poi il foglio delle insegne al neon.
blender --background --python facciate_jazz.py -- cartella giorno|notte|insegne|js [uscita.js]"""
import bpy, math, sys, os, json, base64, random
from mathutils import Vector as V
A = sys.argv[sys.argv.index('--') + 1:]; W, COSA = A[:2]; R = random.Random(11)
NX, NY, CW, CH = 4, 3, 8.0, 10.0      # ogni casa sta in una cella 8 x 10
if COSA == 'js':
    D = {n: 'data:image/webp;base64,' + base64.b64encode(open(W + '/' + n + '.webp', 'rb').read()).decode() for n in ('giorno', 'notte', 'insegne', 'locandine')}
    open(A[2], 'w', encoding='utf-8', newline='\n').write('// generato in Blender (art/blender/facciate_jazz.py): non modificare a mano\nexport default ' + json.dumps(D) + ';\n'); print('RISULTATO', os.path.getsize(A[2]) // 1024, 'KB'); sys.exit()
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; NOTTE = COSA == 'notte'
def nodo(k, t, **q): n = k.node_tree.nodes.new(t); [setattr(n, a, b) for a, b in q.items()]; return n
def mat(n, c, r=.7, m=0, em=0, sporco=0, bump=0, scala=6):
    k = bpy.data.materials.get(n)
    if k: return k
    k = bpy.data.materials.new(n); k.use_nodes = True; b = k.node_tree.nodes['Principled BSDF']; I = b.inputs; I['Base Color'].default_value = (*c, 1); I['Roughness'].default_value = r; I['Metallic'].default_value = m; L = k.node_tree.links.new
    if em: I['Emission Color'].default_value = (*c, 1); I['Emission Strength'].default_value = em
    if sporco or bump:
        g = nodo(k, 'ShaderNodeNewGeometry'); mp = nodo(k, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, .35); L(g.outputs['Position'], mp.inputs['Vector'])
        z = nodo(k, 'ShaderNodeTexNoise'); z.inputs['Scale'].default_value = scala * .25; z.inputs['Detail'].default_value = 8; z.inputs['Roughness'].default_value = .65; L(mp.outputs['Vector'], z.inputs['Vector'])
        rp = nodo(k, 'ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .34; rp.color_ramp.elements[1].position = .62; s = 1 - sporco; rp.color_ramp.elements[0].color = (s * .9, s * .84, s * .76, 1); rp.color_ramp.elements[1].color = (1.05, 1.04, 1.02, 1); L(z.outputs['Fac'], rp.inputs['Fac'])
        mx = nodo(k, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); mx.inputs['Factor'].default_value = 1; mx.inputs['A'].default_value = (*c, 1); L(rp.outputs['Color'], mx.inputs['B']); L(mx.outputs['Result'], I['Base Color'])
        if bump: f = nodo(k, 'ShaderNodeTexNoise'); f.inputs['Scale'].default_value = scala * 9; f.inputs['Detail'].default_value = 5; L(g.outputs['Position'], f.inputs['Vector']); bm = nodo(k, 'ShaderNodeBump'); bm.inputs['Strength'].default_value = bump; bm.inputs['Distance'].default_value = .02; L(f.outputs['Fac'], bm.inputs['Height']); L(bm.outputs['Normal'], I['Normal'])
    return k
def mattoni(n, c1, c2, malta=(.42, .39, .35), s=1.0):
    k = bpy.data.materials.new(n); k.use_nodes = True; I = k.node_tree.nodes['Principled BSDF'].inputs; L = k.node_tree.links.new; I['Roughness'].default_value = .88
    g = nodo(k, 'ShaderNodeNewGeometry'); sx = nodo(k, 'ShaderNodeSeparateXYZ'); cx = nodo(k, 'ShaderNodeCombineXYZ'); L(g.outputs['Position'], sx.inputs[0]); L(sx.outputs['X'], cx.inputs['X']); L(sx.outputs['Z'], cx.inputs['Y'])
    b = nodo(k, 'ShaderNodeTexBrick'); b.inputs['Scale'].default_value = 1; b.inputs['Brick Width'].default_value = .27 * s; b.inputs['Row Height'].default_value = .092 * s; b.inputs['Mortar Size'].default_value = .009; b.inputs['Mortar Smooth'].default_value = .3; b.inputs['Bias'].default_value = -.1
    b.inputs['Color1'].default_value = (*c1, 1); b.inputs['Color2'].default_value = (*c2, 1); b.inputs['Mortar'].default_value = (*malta, 1); L(cx.outputs[0], b.inputs['Vector'])
    z = nodo(k, 'ShaderNodeTexNoise'); z.inputs['Scale'].default_value = 1.1; z.inputs['Detail'].default_value = 9; L(g.outputs['Position'], z.inputs['Vector']); rp = nodo(k, 'ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .3; rp.color_ramp.elements[1].position = .66; rp.color_ramp.elements[0].color = (.52, .48, .46, 1); rp.color_ramp.elements[1].color = (1.08, 1.05, 1, 1); L(z.outputs['Fac'], rp.inputs['Fac'])
    mx = nodo(k, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); mx.inputs['Factor'].default_value = 1; L(b.outputs['Color'], mx.inputs['A']); L(rp.outputs['Color'], mx.inputs['B']); L(mx.outputs['Result'], I['Base Color'])
    bm = nodo(k, 'ShaderNodeBump', invert=True); bm.inputs['Strength'].default_value = .7; bm.inputs['Distance'].default_value = .02; L(b.outputs['Fac'], bm.inputs['Height']); L(bm.outputs['Normal'], I['Normal']); return k
OX = OZ = 0; RB = random.Random(5)
def box(x0, x1, z0, z1, y0, y1, m, bev=0, fermo=False):      # y: verso chi guarda e' negativo
    if not fermo: y0 -= RB.random() * .006 # mai due facce sullo stesso piano: dove si incrociano verrebbero macchie nere
    v = [(OX + x, y, OZ + z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]; me = bpy.data.meshes.new('b'); me.from_pydata(v, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); me.materials.append(m)
    o = bpy.data.objects.new('b', me); sc.collection.objects.link(o)
    if bev: q = o.modifiers.new('b', 'BEVEL'); q.width = bev; q.segments = 2
    return o
def tubo(P, r, m, giro=False):
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 2; s = cu.splines.new('POLY'); s.points.add(len(P) - 1); s.use_cyclic_u = giro
    for i, p in enumerate(P): s.points[i].co = (OX + p[0], p[1], OZ + p[2], 1)
    cu.materials.append(m); o = bpy.data.objects.new('t', cu); sc.collection.objects.link(o); return o
def liscia(P, n=6): # curva morbida che passa per tutti i punti
    Q = [V(p) for p in P]; Q = [Q[0] * 2 - Q[1]] + Q + [Q[-1] * 2 - Q[-2]]; o = []
    for i in range(1, len(Q) - 2): o += [.5 * (2 * Q[i] + (Q[i + 1] - Q[i - 1]) * t + (2 * Q[i - 1] - 5 * Q[i] + 4 * Q[i + 1] - Q[i + 2]) * t * t + (3 * Q[i] - Q[i - 1] - 3 * Q[i + 1] + Q[i + 2]) * t ** 3) for t in [k / n for k in range(n)]]
    return o + [Q[-2]]
def disco(x, y, z, r, m, prof=.04, n=24):
    me = bpy.data.meshes.new('d'); v = [(OX + x + r * math.cos(a), y - q, OZ + z + r * math.sin(a)) for q in (0, prof) for a in [i / n * math.tau for i in range(n)]]; me.from_pydata(v, [], [tuple(range(n, 2 * n)), *[(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]]); me.materials.append(m); o = bpy.data.objects.new('d', me); sc.collection.objects.link(o); return o
def scritta(t, x, y, z, h, m, neon=0, font=None, largo=None, prof=.02):
    cu = bpy.data.curves.new('s', 'FONT'); cu.body = t; cu.size = h; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.materials.append(m)
    if font: cu.font = bpy.data.fonts.load(font, check_existing=True)
    if neon: cu.fill_mode = 'NONE'; cu.bevel_depth = neon; cu.bevel_resolution = 2
    else: cu.extrude = prof
    o = bpy.data.objects.new('s', cu); sc.collection.objects.link(o); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (OX + x, y, OZ + z); bpy.context.view_layer.update()
    if largo and o.dimensions.x > largo: o.scale = (largo / o.dimensions.x,) * 3
    return o
FN = 'C:/Windows/Fonts/'; F = {k: next((FN + f for f in L if os.path.exists(FN + f)), None) for k, L in dict(serif=['georgiab.ttf', 'timesbd.ttf'], deco=['BRITANIC.TTF', 'GOTHICB.TTF', 'framd.ttf', 'arialbd.ttf'], corsivo=['BRUSHSCI.TTF', 'segoescb.ttf', 'segoeprb.ttf', 'georgiaz.ttf'], grosso=['impact.ttf', 'ariblk.ttf', 'arialbd.ttf']).items()}
def muro(fori, m, w=CW, h=CH, z0=0, y=0):       # parete con i vuoti delle finestre
    X = sorted({0, w, *[a for f in fori for a in f[:2]]}); Z = sorted({z0, h, *[a for f in fori for a in f[2:4]]})
    for i in range(len(X) - 1):
        for j in range(len(Z) - 1):
            cx, cz = (X[i] + X[i + 1]) / 2, (Z[j] + Z[j + 1]) / 2
            if not any(f[0] < cx < f[1] and f[2] < cz < f[3] for f in fori): box(X[i], X[i + 1], Z[j], Z[j + 1], y, .5, m, 0, True)
vetro = mat('vetro', (.020, .030, .042), .06); buio = mat('buio', (.012, .011, .013), .9)
CALDO = [mat('luce%d' % i, c, .6, em=e if NOTTE else e * .10) for i, (c, e) in enumerate((((1, .56, .20), 2.6), ((1, .68, .34), 2.0), ((1, .44, .14), 1.7), ((.62, .74, 1), 1.2)))]
def finestra(f, tel, ante=(1, 2), acceso=None, tende=True, arco=0):
    x0, x1, z0, z1 = f[:4]; t = .065; acceso = R.random() < .5 if acceso is None else acceso
    box(x0, x1, z0, z1, .34, .36, R.choice(CALDO[:3]) if acceso else buio)
    if tende:
        st = mat('tenda%d' % R.randrange(3), R.choice(((.72, .62, .46), (.62, .28, .22), (.78, .76, .70))), .9); q = (x1 - x0) * R.uniform(.16, .30)
        for a, b in ((x0, x0 + q), (x1 - q, x1)):
            n = 5
            for i in range(n): box(a + (b - a) * i / n, a + (b - a) * (i + .72) / n, z0, z1, .27, .31, st)
        if R.random() < .5: box(x0, x1, z1 - (z1 - z0) * R.uniform(.15, .45), z1, .30, .32, st)
    if not acceso: box(x0, x1, z0, z1, .215, .22, vetro)
    for a, b, c, d in ((x0, x0 + t, z0, z1), (x1 - t, x1, z0, z1), (x0, x1, z0, z0 + t), (x0, x1, z1 - t, z1)): box(a, b, c, d, .10, .24, tel)
    for i in range(1, ante[0] + 0): box(x0 + (x1 - x0) * i / ante[0] - .02, x0 + (x1 - x0) * i / ante[0] + .02, z0, z1, .14, .22, tel)
    for i in range(1, ante[1]): box(x0, x1, z0 + (z1 - z0) * i / ante[1] - .024, z0 + (z1 - z0) * i / ante[1] + .024, .14, .22, tel)
def persiana(x0, x1, z0, z1, m):
    for a, b, c, d in ((x0, x0 + .05, z0, z1), (x1 - .05, x1, z0, z1), (x0, x1, z0, z0 + .07), (x0, x1, z1 - .07, z1), (x0, x1, (z0 + z1) / 2 - .03, (z0 + z1) / 2 + .03)): box(a, b, c, d, -.07, 0, m)
    n = int((z1 - z0) / .062)
    for i in range(n): z = z0 + .06 + (z1 - z0 - .12) * i / n; o = box(x0 + .05, x1 - .05, z, z + .05, -.045, -.012, m)
def cornice(z, h, m, sp=.35, dent=True, passo=.26):
    box(-.1, CW + .1, z, z + h * .45, -sp * .5, .1, m, .02); box(-.1, CW + .1, z + h * .45, z + h, -sp, .1, m, .03)
    if dent:
        for i in range(int(CW / passo)): box(i * passo + .05, i * passo + passo * .6, z - h * .28, z, -sp * .42, .05, m, .01)
def lampada(x, z, m=None): box(x - .09, x + .09, z, z + .28, -.42, -.24, CALDO[1], .02); box(x - .11, x + .11, z + .28, z + .34, -.44, -.22, ferro); box(x - .015, x + .015, z + .34, z + .5, -.35, -.31, ferro); box(x - .015, x + .015, z + .47, z + .5, -.35, 0, ferro)
ferro = mat('ferro', (.022, .026, .024), .45, .6); pietra = mat('pietra', (.52, .46, .38), .8, sporco=.35, bump=.3); bianco = mat('bianco', (.80, .77, .70), .55, sporco=.18); oro = mat('oro', (.80, .52, .16), .3, 1)
NEON = {n: mat('neon_' + n, c, .4, em=(9 if NOTTE or COSA == 'insegne' else 1.1)) for n, c in dict(rosso=(1, .07, .05), rosa=(1, .10, .42), blu=(.08, .30, 1), ciano=(.10, .85, 1), verde=(.10, 1, .35), giallo=(1, .62, .06), bianco=(1, .86, .66), viola=(.52, .12, 1)).items()}
def porta(x0, x1, z1, m, tel, lux=True):
    box(x0, x1, 0, z1, .20, .30, m, .01); n = 3
    for i in range(n): box(x0 + .10, x1 - .10, .12 + (z1 - .5) * i / n, .12 + (z1 - .5) * (i + .82) / n, .165, .20, m, .02)
    box(x0, x1, z1 - .30, z1 - .02, .15, .17, CALDO[0] if lux else vetro)
    for a, b, c, d in ((x0 - .1, x0, 0, z1 + .1), (x1, x1 + .1, 0, z1 + .1), (x0 - .1, x1 + .1, z1, z1 + .12)): box(a, b, c, d, -.05, .24, tel, .01)
    disco(x1 - .18, .15, z1 * .42, .045, oro, .05)
# ---------- New Orleans: intonaci pastello, persiane, gallerie (il merletto di ghisa e' nel gioco, qui c'e' la sua ombra) ----------
def nola(col, per, matt=None, tetto=True, piani=2):
    m = matt or mat('intonaco%s' % (col,), col, .85, sporco=.34, bump=.35); tel = bianco; pr = mat('persiana%s' % (per,), per, .55, sporco=.2); H = 8.3; f = []
    for p, (z0, z1) in enumerate(((.15, 3.0), (4.15, 7.0))):
        for i in range(3): x = .75 + i * 2.35; f.append((x, x + 1.8 * .62 + .1, z0 + (0 if p else 0), z1, p, i))
    muro(f, m, h=H)
    for q in f:
        if q[4] == 0 and q[5] == 1: porta(q[0], q[1], q[3], pr, tel); lampada(q[0] - .42, 2.35); continue
        finestra(q, tel, (2, 4), arco=1); [persiana(a, b, q[2], q[3], pr) for a, b in ((q[0] - .56, q[0] - .02), (q[1] + .02, q[1] + .56))]; box(q[0] - .12, q[1] + .12, q[3], q[3] + .16, -.10, .1, tel, .02)
    box(-.05, CW + .05, 3.62, 3.86, -.30, .1, tel, .02); cornice(H - .35, .55, tel); lampada(5.75, 2.35)
    te = mat('ardesia', (.10, .11, .125), .7, sporco=.3, bump=.4)
    for i in range(9): box(0, CW, H + .2 + i * .17, H + .2 + (i + 1) * .17, -.05 + i * .11, .1 + i * .11, te)
    for x in (1.5, 5.1): box(x, x + 1.35, H + .35, H + 1.55, -.05, .8, m); finestra((x + .28, x + 1.07, H + .5, H + 1.42), tel, (2, 2)); box(x - .12, x + 1.47, H + 1.5, H + 1.66, -.16, .8, tel, .02)
# ---------- Harlem: arenaria e mattoni ----------
def harlem(col, brown=True, fuoco=False):
    m = mat('arenaria', col, .85, sporco=.36, bump=.4) if brown else mattoni('mattoni%s' % (col,), col, tuple(c * .72 for c in col)); tel = mat('legno_scuro', (.075, .045, .030), .5) if brown else bianco; f = [(5.3, 6.9, 1.0, 3.55, 0, 9)]
    for p in range(4):
        z = (.75, 3.95, 6.15, 8.0)[p]; h = (1.95, 1.85, 1.5, 1.2)[p]
        for i, x in enumerate((.75, 2.95, 5.45)):
            if p == 0 and i == 2: continue
            f.append((x, x + 1.25, z, z + h, p, i))
    muro(f, m)
    for q in f:
        if q[5] == 9: OZ0 = 1.0; box(q[0], q[1], 1.0, q[3], .2, .3, mat('porta_h', (.16, .035, .025), .35), .01); box(q[0] + .15, q[1] - .15, 2.95, q[3] - .1, .15, .19, CALDO[0]); [box(q[0] + .15 + i * .7, q[0] + .75 + i * .7, 1.2 + j * .85, 1.95 + j * .85, .16, .2, tel, .03) for i in (0, 1) for j in (0, 1)]; box(q[0] - .22, q[0], 1.0, q[3], -.12, .1, pietra if not brown else m, .03); box(q[1], q[1] + .22, 1.0, q[3], -.12, .1, pietra if not brown else m, .03); box(q[0] - .4, q[1] + .4, q[3], q[3] + .3, -.34, .1, pietra if not brown else m, .05); continue
        finestra(q, tel, (1, 2)); s = pietra if not brown else m; box(q[0] - .14, q[1] + .14, q[2] - .13, q[2], -.14, .1, s, .02); box(q[0] - .18, q[1] + .18, q[3], q[3] + .26, -.13, .1, s, .04)
        if brown and q[4] == 1: box(q[0] - .24, q[1] + .24, q[3] + .26, q[3] + .36, -.22, .1, s, .03)
    for i in range(6): box(5.0, 7.2, i * .167, (i + 1) * .167, -1.3 + i * .2, .1, pietra if not brown else m, .01)   # la scala
    for x in (4.9, 7.2): box(x, x + .14, 0, 1.55, -1.25, 0, pietra if not brown else m, .03)
    box(-.02, CW + .02, 3.45, 3.62, -.10, .1, pietra if not brown else m, .02); cornice(9.3, .62, mat('cornice_h', (.10, .055, .04) if brown else (.13, .17, .13), .6, sporco=.2), .5, passo=.34)
    if fuoco: # scala antincendio
        for z in (3.7, 5.9, 7.75):
            for i in range(9): box(.4, 4.6, z, z + .03, -.9 + i * .1, -.87 + i * .1, ferro)
            for i in range(15): box(.4 + i * .298, .42 + i * .298, z, z + .75, -.92, -.90, ferro)
            box(.4, 4.6, z + .72, z + .77, -.94, -.88, ferro)
        for z, d in ((3.7, 1), (5.9, -1)):
            for e in (0, .28): tubo([(2.5 - d * 1.2 + e, -.7, z), (2.5 + d * 1.2 + e, -.7, z + 2.1)], .025, ferro)
            for i in range(9): x = 2.5 - d * 1.2 + d * 2.4 * i / 9; box(x, x + .3, z + 2.1 * i / 9, z + 2.1 * i / 9 + .03, -.8, -.5, ferro)
def teatro(nome, col, neon, base):                # sala da ballo / cinema: pensilina con le lampadine
    m = mat('deco%s' % (col,), col, .6, sporco=.22, bump=.15); ac = mat('fascia%s' % (base,), base, .4); f = [(.6, 7.4, .1, 2.6, 0, 0)] + [(x, x + .8, 5.6, 8.0, 1, i) for i, x in enumerate((1.0, 2.35, 4.85, 6.2))]; muro(f, m)
    box(.6, 7.4, .1, 2.6, .36, .40, CALDO[1]); [box(.6 + i * 1.36, .66 + i * 1.36, .1, 2.6, .1, .3, oro) for i in range(6)]; [box(1.0 + i * 1.36, 1.7 + i * 1.36, .7, 2.2, .3, .33, mat('manif%d' % i, c, .8)) for i, c in enumerate(((.7, .15, .1), (.1, .25, .5), (.75, .55, .15), (.15, .4, .25), (.55, .15, .4)))]
    for q in f[1:]: finestra(q, oro, (2, 5), tende=False)
    for i, x in enumerate((.12, 3.42, 7.05)): w = (.75, 1.16, .83)[i]; [box(x + j * w / 4, x + j * w / 4 + w * .16, 4.7, 9.4 + (.5 if i == 1 else 0) - abs(j - 1.5) * .15, -.12 - .05 * (1.5 - abs(j - 1.5)), .1, ac if j % 3 else m, .02) for j in range(4)]
    box(-.1, 8.1, 2.85, 4.25, -1.6, .1, ac, .03); box(.1, 7.9, 3.0, 4.1, -1.64, -1.58, mat('pannello', (.86, .82, .70), .5, em=1.6 if NOTTE else .15)); scritta(nome[1], 4, -1.66, 3.36, .42, mat('nero', (.02, .02, .02), .6), font=F['grosso'], largo=7.2); scritta(nome[2], 4, -1.66, 3.80, .32, mat('rosso_s', (.6, .04, .03), .6), font=F['grosso'], largo=6.6)
    for z in (2.92, 4.18):
        for i in range(30): disco(.0 + i * .275, -1.62, z, .055, NEON['bianco'], .06, 10)
    box(.9, 7.1, 4.36, 5.50, -.34, -.24, mat('fascia_c', (.035, .03, .04), .35), .03); [tubo([(1.0, -.37, z), (7.0, -.37, z)], .022, NEON['bianco']) for z in (4.44, 5.42)]; scritta(nome[0], 4, -.38, 4.95, 1.12, NEON[neon], font=F['deco'], largo=5.7); cornice(9.25, .5, ac, .3, False)
def club(col, tenda, nome, neon, neon2, segno=None):
    m = mattoni('mc%s' % (col,), col, tuple(c * .68 for c in col)) if col else mat('pietra_c', (.36, .33, .30), .8, sporco=.4, bump=.4); tel = mat('tel_c', (.05, .05, .055), .5); f = [(2.9, 5.1, .1, 2.75, 0, 9), (.5, 2.3, .8, 2.7, 0, 0), (5.7, 7.5, .8, 2.7, 0, 1)]
    for p in range(3):
        for i, x in enumerate((.85, 3.3, 5.75)): f.append((x, x + 1.4, 4.45 + p * 1.75, 5.65 + p * 1.75, 1 + p, i))
    muro(f, m); box(-.02, CW + .02, 3.0, 3.75, -.12, .1, mat('fascia_c', (.035, .03, .04), .35), .02)
    for q in f:
        if q[5] == 9: porta(q[0] + .2, q[1] - .2, q[3] - .1, mat('porta_c', (.30, .03, .035), .3), oro); continue
        finestra(q, tel, (1, 1) if q[4] == 0 else (1, 2), acceso=True if q[4] == 0 else None); box(q[0] - .1, q[1] + .1, q[2] - .12, q[2], -.12, .1, pietra, .02); box(q[0] - .1, q[1] + .1, q[3], q[3] + .2, -.06, .1, pietra, .02)
    t1, t2 = mat('tenda_a%s' % (tenda,), tenda, .8), mat('tenda_b', (.82, .78, .68), .8)      # tenda a righe
    for i in range(16): x = 2.55 + i * .181; me = box(x, x + .181, 2.55, 3.0, -1.25, -.0, t1 if i % 2 else t2)
    scritta(nome, 4, -.17, 3.39, .74, NEON[neon], font=F['deco'], largo=6.9)
    for z in (3.06, 3.70): tubo([(.15, -.17, z), (7.85, -.17, z)], .022, NEON[neon2])
    for x in (1.4, 6.6): tubo([(x + .42 * math.cos(a), .16, 1.8 + .42 * math.sin(a)) for a in [i / 20 * math.tau for i in range(20)]], .018, NEON[neon2], True); scritta('\u266B' if x < 4 else 'BAR', x, .15, 1.8, .60 if x < 4 else .34, NEON[neon], font=FN + ('seguisym.ttf' if x < 4 else 'arialbd.ttf'))
    cornice(9.45, .5, mat('cornice_c', (.16, .15, .14), .7, sporco=.3), .4, passo=.3)
def deco_la(col, base):                            # palazzina di Los Angeles: curve, fasce, terrazze
    m = mat('la%s' % (col,), col, .6, sporco=.12, bump=.1); ac = mat('la_f%s' % (base,), base, .5); f = [(3.2, 4.8, .1, 2.6, 0, 9)] + [(x, x + 2.2, .7, 2.5, 0, i) for i, x in enumerate((.5, 5.3))] + [(x, x + 2.0, 3.6 + p * 2.05, 5.0 + p * 2.05, 1 + p, i) for p in range(3) for i, x in enumerate((.5, 3.0, 5.5))]; muro(f, m)
    for q in f:
        if q[5] == 9: porta(q[0], q[1], q[3], ac, bianco); continue
        finestra(q, bianco, (3, 2))
    for p in range(4): z = 3.05 + p * 2.05; [box(-.02, CW + .02, z + j * .11, z + j * .11 + .06, -.08, .1, ac, .015) for j in range(3)]
    box(2.7, 5.3, 2.75, 2.95, -1.0, .1, m, .06); [box(3.6 + i * .28, 3.72 + i * .28, 9.2, 10.0 - abs(i - 1) * .12, -.2, .1, ac, .02) for i in range(3)]; box(-.05, CW + .05, 9.45, 9.62, -.18, .1, m, .04)
CASE = [lambda: nola((.80, .52, .22), (.05, .20, .13)), lambda: nola((.66, .28, .22), (.80, .77, .68), mattoni('mat_nola', (.40, .13, .075), (.27, .085, .055))), lambda: nola((.40, .56, .58), (.58, .10, .07)), lambda: teatro(('Pappajazz', 'STASERA GRAN BALLO', 'BIG BAND DELLE CALOPSITE'), (.50, .40, .30), 'rosso', (.20, .035, .04)),
    lambda: harlem((.235, .115, .070)), lambda: harlem((.36, .105, .065), False, True), lambda: harlem((.40, .26, .16), False), lambda: club((.30, .085, .06), (.45, .03, .04), 'Do Re Miglio', 'blu', 'rosa'),
    lambda: club(None, (.03, .16, .10), 'Becco Bop', 'rosso', 'ciano'), lambda: club((.22, .12, .09), (.05, .07, .28), 'Ara che Musica!', 'giallo', 'verde'), lambda: deco_la((.80, .58, .50), (.16, .42, .44)), lambda: teatro(('Cine Ciuffo', 'TIP TAP SUI TETTI', 'PRIMA VISIONE'), (.30, .52, .54), 'rosa', (.62, .20, .22))]
def camera(w, h, pw, ph, x=None, z=None):
    ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(ca); sc.camera = ca; ca.data.type = 'ORTHO'; ca.data.ortho_scale = max(w, h * pw / ph) if pw >= ph else h; ca.data.sensor_fit = 'HORIZONTAL' if pw >= ph else 'VERTICAL'; ca.location = (w / 2, -40, h / 2); ca.rotation_euler = (math.pi / 2, 0, 0); ca.data.clip_end = 100
    sc.render.resolution_x, sc.render.resolution_y = pw, ph
def rendi(nome, spp, thr):
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = spp; sc.cycles.adaptive_threshold = thr; sc.cycles.max_bounces = 4; sc.cycles.use_denoising = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 4; sc.view_settings.view_transform = 'Standard'
    g = sc.render.image_settings; g.file_format = 'WEBP'; g.quality = 84; sc.render.filepath = W + '/' + nome + '.webp'; bpy.ops.render.render(write_still=True); print('RISULTATO', nome, os.path.getsize(W + '/' + nome + '.webp') // 1024, 'KB')
wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; bg = wo.node_tree.nodes['Background']
if COSA in ('giorno', 'notte'):
    for i, f in enumerate(CASE): OX, OZ = (i % NX) * CW, (NY - 1 - i // NX) * CH; R.seed(40 + i); f()
    bg.inputs[0].default_value = (1, .99, .97, 1); bg.inputs[1].default_value = 0 if NOTTE else 1.0
    if not NOTTE: s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 1.1; s.data.angle = .5; s.rotation_euler = (.75, .35, 0); sc.collection.objects.link(s)
    camera(NX * CW, NY * CH, 1024 if NOTTE else 2048, 960 if NOTTE else 1920); rendi(COSA, 160 if NOTTE else 72, .03)
else: # ---------- insegne: 8 verticali (2x8) sopra, 4 quadrate (4x4) sotto; il foglio e' 16 x 12 ----------
    pann = mat('lamiera', (.05, .045, .06), .45, .3, sporco=.3); bordo = mat('bordo', (.45, .30, .12), .35, .9)
    for i, (t, a, b, c) in enumerate((('JAZZ', 'rosso', 'giallo', (.10, .02, .03)), ('SWING', 'ciano', 'rosa', (.02, .05, .12)), ('BEBOP', 'giallo', 'rosso', (.03, .03, .035)), ('BLUES', 'blu', 'ciano', (.02, .03, .10)), ('CLUB', 'verde', 'rosa', (.02, .06, .05)), ('HOTEL', 'rosa', 'bianco', (.09, .02, .06)), ('MIGLIO', 'giallo', 'verde', (.07, .04, .01)), ('BALLO', 'viola', 'giallo', (.05, .02, .09)))):
        OX, OZ = i * 2, 4; box(.12, 1.88, .12, 7.88, 0, .2, bordo, .04); box(.2, 1.8, .2, 7.8, -.03, .1, mat('p%d' % i, c, .4)); n = len(t); h = 7.0 / n
        for j, ch in enumerate(t): scritta(ch, 1, -.10, 7.5 - h * (j + .5) - .0, min(1.75, h * 1.12), NEON[a], neon=.055, font=F['deco'], largo=1.25)
        tubo([(.32, -.08, .32), (1.68, -.08, .32), (1.68, -.08, 7.68), (.32, -.08, 7.68)], .03, NEON[b], True)
    def note(m): [disco(x, -.1, z, .26, m, .05) and tubo([(x + .24, -.12, z), (x + .24, -.12, z + 1.5)], .05, m) for x, z in ((1.3, 1.1), (2.6, 1.45))]; tubo([(1.54, -.12, 2.6), (2.84, -.12, 2.95)], .10, m)
    def sax(m, n):
        P = [(1.25, 3.35), (1.05, 3.45), (.95, 3.3), (1.15, 3.1), (1.45, 2.9), (1.75, 2.2), (2.0, 1.5), (2.15, 1.0), (2.4, .72), (2.75, .70), (3.0, .95), (3.05, 1.4), (3.0, 1.85)]; tubo(liscia([(x, -.12, z) for x, z in P]), .06, m); tubo([(x + .32 - i * .012, -.12, z + .06) for i, (x, z) in enumerate(P[4:8])] + [(2.62, -.12, 1.12), (2.72, -.12, 1.4), (2.55, -.12, 1.9)], .06, m); tubo([(2.5, -.12, 1.95), (3.28, -.12, 1.85)], .06, m)
        for k in range(4): disco(1.72 + k * .14, -.1, 2.55 - k * .36, .085, n, .05)
    def calopsita(m, n): tubo(liscia([(2.9, -.12, .6), (2.3, -.12, 1.1), (2.55, -.12, 1.9), (2.4, -.12, 2.5), (1.9, -.12, 2.75), (1.45, -.12, 2.45), (1.2, -.12, 2.15), (1.45, -.12, 2.05), (1.4, -.12, 1.5), (1.65, -.12, 1.0), (2.3, -.12, 1.1)]), .055, m); [tubo([(1.9 + k * .12, -.12, 2.74 - k * .03), (2.15 + k * .25, -.12, 3.35 - k * .16)], .05, n) for k in range(3)]; disco(1.85, -.1, 2.25, .15, NEON['rosso'], .05); disco(1.62, -.1, 2.42, .06, NEON['bianco'], .05); tubo([(2.35, -.12, 1.9), (2.0, -.12, 1.4), (2.3, -.12, 1.15)], .045, n)
    def calice(m, n): tubo([(1.0, -.12, 3.0), (3.0, -.12, 3.0), (2.0, -.12, 1.8)], .055, m, True); tubo([(2.0, -.12, 1.8), (2.0, -.12, .8)], .055, m); tubo([(1.4, -.12, .8), (2.6, -.12, .8)], .055, m); disco(2.1, -.12, 2.55, .15, n, .05); tubo([(1.75, -.12, 2.2), (2.75, -.12, 3.45)], .035, n)
    for i, (f, a, b, c) in enumerate(((lambda m, n: note(m), 'rosa', 'ciano', (.03, .02, .07)), (sax, 'giallo', 'rosso', (.07, .02, .02)), (calopsita, 'giallo', 'bianco', (.02, .05, .09)), (calice, 'ciano', 'verde', (.02, .06, .06)))):
        OX, OZ = i * 4, 0; box(.12, 3.88, .12, 3.88, 0, .2, bordo, .05); box(.24, 3.76, .24, 3.76, -.03, .1, mat('q%d' % i, c, .4)); tubo([(2 + 1.68 * math.cos(t), -.08, 2 + 1.68 * math.sin(t)) for t in [k / 48 * math.tau for k in range(48)]], .03, NEON[b], True); f(NEON[a], NEON[b])
    bg.inputs[0].default_value = (.8, .85, 1, 1); bg.inputs[1].default_value = .12; camera(16, 12, 1024, 768); rendi('insegne', 110, .03)
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/facciate_%s.blend' % COSA, compress=True)
