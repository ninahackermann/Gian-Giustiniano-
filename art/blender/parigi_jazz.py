# I palazzi del percorso Jazz: un centro storico europeo, tipo Parigi. Undici palazzi diversi, nessuno copiato da un edificio vero.
# Ogni facciata e' modellata per intero (pietra, finestre, persiane, vetrine, ferri battuti) e fotografata da davanti, di giorno e con le finestre
# accese: sono le due foto grandi (giorno, notte). I volumi (mansarde, abbaini, comignoli, balconi, torrette, cupole, bow-window) stanno in
# palazzi_jazz.py, che riveste con queste foto delle forme leggere.
# I colori sono quelli del Technicolor: blu reale, giallo e rosso, con rosa, celeste, verde e arancio. Gli intonaci si dipingono chiari e neutri: il colore
# di ogni palazzo lo da' il gioco (palazzi.js), cosi' con una sola foto ogni casa ha il suo. Dove sta l'intonaco lo dice la 'maschera', che foglio_jazz.py
# mette nella trasparenza della foto di giorno.
# blender --background --python parigi_jazz.py -- CARTELLA giorno|notte|maschera|ringhiere [lato in pixel] [campioni]
# blender --background --python parigi_jazz.py -- CARTELLA js USCITA.js giorno.webp notte.webp ringhiere.webp
import bpy, sys, os, math, random, json
from mathutils import Vector as V
A = sys.argv[sys.argv.index('--') + 1:]; W = A[0]; COSA = A[1]; PX = int(A[2]) if len(A) > 2 and COSA != 'js' else 2048; SPP = int(A[3]) if len(A) > 3 and COSA != 'js' else 40
if COSA == 'js': # le foto nuove nel foglio del gioco; insegne al neon e locandine restano quelle
    import base64; q = open(A[2], encoding='utf-8').read(); D = json.loads(q[q.index('{'):q.rindex('}') + 1])
    for k, f in (('giorno', A[3]), ('notte', A[4]), ('ringhiere', A[5])): D[k] = 'data:image/webp;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
    open(A[2], 'w', encoding='utf-8', newline='\n').write('// generato in Blender (art/blender/parigi_jazz.py, insegne da insegne_jazz.py): non modificare a mano\nexport default ' + json.dumps(D) + ';\n'); print('RISULTATO', {k: len(v) // 1024 for k, v in D.items()}); sys.exit()
sin, cos, pi, TAU = math.sin, math.cos, math.pi, math.tau; R = random.Random(14)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; NOTTE = COSA == 'notte'

# ---------- dove sta ogni cosa nella foto grande (metri): i palazzi, poi le superfici dei tetti e i pezzi piccoli ----------
MISURE = {'haussmann': (14, 13.3), 'cupola': (17, 13.5), 'frontone': (15, 14.6), 'teatro': (17, 13.4), 'bovindi': (15, 14.1), 'liberty': (11, 13.6), 'graticcio': (8, 14.4),
    'portici': (12, 10.1), 'montmartre': (7.2, 8.7), 'palazzina': (14, 8.2), 'bistrot': (9.5, 7.1), 'fianco': (6, 6), 'ardesia': (4, 4), 'zinco': (4, 4), 'coccio': (3, 3), 'rame': (3, 3), 'pietra': (3, 3),
    'ab_timpano': (1.6, 2.4), 'ab_tondo': (1.6, 2.4), 'ab_occhio': (1.6, 1.8), 'tenda_rossa': (3, 1.6), 'tenda_verde': (3, 1.6), 'tenda_blu': (3, 1.6), 'camino': (1.6, 1.6), 'ferro': (.8, .8), 'oro': (.8, .8), 'pensilina': (6, 1.0), 'mattone': (3, 3), 'murale': (5, 6.5)}
def impacca(): # il foglio piu' piccolo che li contiene tutti: tante prove con ordini diversi, sempre le stesse a ogni avvio
    M = .3; nomi = sorted(MISURE, key=lambda k: -max(MISURE[k])); caso = random.Random(5)
    for lato in [44 + i * .25 for i in range(40)]:
        for giro_ in range(60):
            L, P, ok = [(0., 0., lato, lato)], {}, True; ordine = sorted(nomi, key=lambda k: -(MISURE[k][1] if giro_ % 2 else max(MISURE[k])) * caso.uniform(1 - .012 * giro_, 1))
            for k in ordine:
                w, h = MISURE[k][0] + M, MISURE[k][1] + M; c = [q for q in L if q[2] >= w and q[3] >= h]
                if not c: ok = False; break
                x, z, a, b = min(c, key=lambda q: (min(q[2] - w, q[3] - h), q[1], q[0])); P[k] = (x + M / 2, z + M / 2); N = []
                for (u, v, r, s) in L: # ogni spazio libero toccato si divide in quelli che restano intorno
                    if u >= x + w or u + r <= x or v >= z + h or v + s <= z: N.append((u, v, r, s)); continue
                    if x > u: N.append((u, v, x - u, s))
                    if x + w < u + r: N.append((x + w, v, u + r - x - w, s))
                    if z > v: N.append((u, v, r, z - v))
                    if z + h < v + s: N.append((u, z + h, r, v + s - z - h))
                L = [q for i, q in enumerate(N) if not any(i != j and q[0] >= o[0] and q[1] >= o[1] and q[0] + q[2] <= o[0] + o[2] and q[1] + q[3] <= o[1] + o[3] and (q != o or i > j) for j, o in enumerate(N))]
            if ok: return lato, P
    raise SystemExit('RISULTATO non ci stanno')
LATO, POSTI = impacca(); OX = OZ = 0.; print('RISULTATO lato', LATO)
json.dump({'lato': LATO, 'posti': {k: [*POSTI[k], *MISURE[k]] for k in MISURE}}, open(os.path.join(W, 'posti.json'), 'w'))

# ---------- materiali ----------
lin = lambda *c: tuple((x / 255 / 12.92 if x <= 10 else ((x / 255 + .055) / 1.055) ** 2.4) for x in c)
GI, VE, BL, CE, RO, RS, AR = (239, 201, 2), (48, 161, 131), (47, 89, 163), (135, 173, 196), (236, 142, 156), (127, 7, 17), (201, 113, 41) # la tavolozza
TINTI = {'pietra_a', 'pietra_b', 'pietra_c', 'pietra_e', 'giallo', 'liberty', 'calce', 'intonaco', 'crema', 'fianco', 'canna'} # gli intonaci che prendono il colore nel gioco
def nodo(t, k, **q): n = t.nodes.new(k); [setattr(n, a, b) for a, b in q.items()]; return n
MT = {}
def mat(nome, c, ruv=.85, met=0., var=.16, scala=.55, conci=None, bump=.25, luce=0., strisce=.0, squame=None):
    if nome in MT: return nome
    m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); L = t.links.new; c = lin(*c); MT[nome] = m
    if COSA == 'maschera': k = float(nome in TINTI); b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Specular IOR Level'].default_value = 0; b.inputs['Emission Color'].default_value = (k, k, k, 1); b.inputs['Emission Strength'].default_value = 1; return nome
    b.inputs['Roughness'].default_value = ruv; b.inputs['Metallic'].default_value = met
    if luce: b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = luce if NOTTE else 0
    if NOTTE and luce:
        b.inputs['Base Color'].default_value = (.02, .02, .02, 1); g = nodo(t, 'ShaderNodeNewGeometry'); n = nodo(t, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.1; n.inputs['Detail'].default_value = 2; L(g.outputs['Position'], n.inputs['Vector'])
        r = nodo(t, 'ShaderNodeMapRange'); r.inputs['From Min'].default_value = .32; r.inputs['From Max'].default_value = .68; r.inputs['To Min'].default_value = luce * .62; r.inputs['To Max'].default_value = luce * 1.12; L(n.outputs[0], r.inputs['Value']); L(r.outputs[0], b.inputs['Emission Strength']); return nome
    g = nodo(t, 'ShaderNodeNewGeometry'); sep = nodo(t, 'ShaderNodeSeparateXYZ'); com = nodo(t, 'ShaderNodeCombineXYZ'); L(g.outputs['Position'], sep.inputs[0]); L(sep.outputs['X'], com.inputs[0]); L(sep.outputs['Z'], com.inputs[1])
    n1 = nodo(t, 'ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = scala; n1.inputs['Detail'].default_value = 8; n1.inputs['Roughness'].default_value = .62; L(g.outputs['Position'], n1.inputs['Vector'])
    mr = nodo(t, 'ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .3; mr.inputs['From Max'].default_value = .7; mr.inputs['To Min'].default_value = 1 - var; mr.inputs['To Max'].default_value = 1 + var * .55; L(n1.outputs[0], mr.inputs['Value'])
    col = nodo(t, 'ShaderNodeRGB'); col.outputs[0].default_value = (*c, 1); esce = col.outputs[0]; alto = n1.outputs[0]
    if conci or squame: # filari di pietra, mattoni o scaglie: (larghezza, altezza, fuga, quanto scura la fuga, quanto cambia ogni pezzo)
        w, h, f, sc_, va = conci or squame; bk = nodo(t, 'ShaderNodeTexBrick'); bk.inputs['Scale'].default_value = 1; bk.inputs['Brick Width'].default_value = w; bk.inputs['Row Height'].default_value = h; bk.inputs['Mortar Size'].default_value = f; bk.inputs['Mortar Smooth'].default_value = .3
        bk.inputs['Color1'].default_value = (*[min(1, x * (1 + va)) for x in c], 1); bk.inputs['Color2'].default_value = (*[x * (1 - va) for x in c], 1); bk.inputs['Mortar'].default_value = (*[x * sc_ for x in c], 1); L(com.outputs[0], bk.inputs['Vector']); esce = bk.outputs['Color']
    if strisce: # la pioggia lascia colature verticali
        mp = nodo(t, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (2.6, 2.6, .16); L(g.outputs['Position'], mp.inputs['Vector']); n2 = nodo(t, 'ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 1.5; n2.inputs['Detail'].default_value = 5; L(mp.outputs[0], n2.inputs['Vector'])
        m2 = nodo(t, 'ShaderNodeMapRange'); m2.inputs['From Min'].default_value = .42; m2.inputs['From Max'].default_value = .75; m2.inputs['To Min'].default_value = 1; m2.inputs['To Max'].default_value = 1 - strisce; L(n2.outputs[0], m2.inputs['Value'])
        x2 = nodo(t, 'ShaderNodeVectorMath', operation='SCALE'); L(esce, x2.inputs[0]); L(m2.outputs[0], x2.inputs['Scale']); esce = x2.outputs[0]
    x1 = nodo(t, 'ShaderNodeVectorMath', operation='SCALE'); L(esce, x1.inputs[0]); L(mr.outputs[0], x1.inputs['Scale']); L(x1.outputs[0], b.inputs['Base Color'])
    n3 = nodo(t, 'ShaderNodeTexNoise'); n3.inputs['Scale'].default_value = 16; n3.inputs['Detail'].default_value = 4; L(g.outputs['Position'], n3.inputs['Vector']); bu = nodo(t, 'ShaderNodeBump'); bu.inputs['Strength'].default_value = bump; bu.inputs['Distance'].default_value = .02; L(n3.outputs[0], bu.inputs['Height']); L(bu.outputs[0], b.inputs['Normal']); return nome
pietra = lambda n, c, w=1.05, h=.42: mat(n, c, conci=(w, h, .012, .74, .035), strisce=.16)
liscio = lambda n, c: mat(n, c, strisce=.12, var=.10)
PIETRA, PIETRA2, PIETRA3 = pietra('pietra_a', (222, 218, 210)), pietra('pietra_b', (214, 211, 206)), pietra('pietra_c', (222, 217, 208), 1.3, .5); ORN, ORN2 = liscio('ornato', (247, 240, 224)), liscio('ornato_b', (236, 232, 222)); GIALLO = mat('giallo', (222, 218, 210), strisce=.14, var=.12)
MATT = mat('mattoni', (170, 62, 48), conci=(.42, .13, .012, 1.45, .16), var=.2); BUIO, FERRO, ORO = mat('buio', (22, 20, 20), var=0), mat('ferro', (34, 36, 38), .45, .5, var=.05), mat('oro', (232, 184, 92), .35, .6, var=.05)
TELAIO, TELAIO2, TELAIO3 = mat('telaio', (244, 240, 230), .5, var=.03), mat('telaio_verde', (38, 104, 88), .5, var=.05), mat('telaio_noce', (128, 58, 40), .5, var=.1); TENDINA = mat('tendina', (222, 214, 200), var=.12, scala=5)
VETRI = [mat('vetro%d' % i, c, .12, var=.05) for i, c in enumerate(((40, 50, 62), (58, 72, 88), (84, 100, 116), (30, 36, 46)))]; LUCE = [mat('luce%d' % i, c, luce=s) for i, (c, s) in enumerate((((255, 184, 98), .95), ((255, 200, 124), .82), ((255, 158, 76), .80), ((255, 206, 136), 1.02)))]
LAMPADA = mat('lampada', (255, 208, 140), luce=5.); INSEGNA = mat('insegna', (255, 214, 96), .4, luce=1.25); BLU = mat('lettere_blu', (24, 46, 104), .4, luce=.3)

# ---------- forme: tutto finisce in un solo oggetto per materiale. x a destra, z in alto, y negativo verso chi guarda ----------
BUF = {}
def agg(m, P, F): q = BUF.setdefault(m, ([], [])); k = len(q[0]); q[0].extend((x + OX, y, z + OZ) for x, y, z in P); q[1].extend(tuple(i + k for i in f) for f in F)
def box(x0, x1, z0, z1, y0, y1, m): agg(m, [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], [(0, 4, 5, 1), (2, 3, 7, 6), (0, 1, 3, 2), (4, 6, 7, 5), (1, 5, 7, 3), (0, 2, 6, 4)])
def lastra(P, y0, y1, m): n = len(P); agg(m, [(x, y0, z) for x, z in P] + [(x, y1, z) for x, z in P], [tuple(range(n))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]) # una sagoma con lo spessore
def giro(P, r, m, n=6): # un tondino che passa per i punti (x, y, z)
    P = [V(p) for p in P]; Q = []; F = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); a = t.cross(V((0, 1, 0))); a = a.normalized() if a.length > 1e-4 else V((1, 0, 0)); b = t.cross(a); Q += [tuple(p + (a * cos(TAU * k / n) + b * sin(TAU * k / n)) * r) for k in range(n)]
        if i: F += [((i - 1) * n + k, (i - 1) * n + (k + 1) % n, i * n + (k + 1) % n, i * n + k) for k in range(n)]
    agg(m, Q, F)
def palla(x, y, z, r, m, rz=None, ry=None, n=10):
    rz = rz or r; ry = ry or r; k = n // 2; P = [(x + r * sin(pi * i / k) * cos(TAU * j / n), y + ry * sin(pi * i / k) * sin(TAU * j / n), z + rz * cos(pi * i / k)) for i in range(k + 1) for j in range(n)]; agg(m, P, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k) for j in range(n)])
arco = lambda x, z, r, a0=0, a1=pi, n=14, k=1.: [(x + r * cos(a0 + (a1 - a0) * i / n), z + r * k * sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
def ricciolo(x, z, r, v=1, g=1.6, y=-.12, sp=.013, m=None, su=1): giro([(x + v * r * (1 - t) ** .8 * cos(TAU * g * t), y, z + su * r * (1 - t) ** .8 * sin(TAU * g * t)) for t in [i / 26 for i in range(26)]], sp, m or FERRO, 5)
FONT = {}
def scritta(t, x, z, h, m, largo=None, y=-.1, font='C:/Windows/Fonts/BRITANIC.TTF', prof=.02):
    if font not in FONT: FONT[font] = bpy.data.fonts.load(font) if os.path.exists(font) else None
    c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.size = h * 1.35; c.extrude = prof; c.resolution_u = 3
    if FONT[font]: c.font = FONT[font]
    o = bpy.data.objects.new('t', c); sc.collection.objects.link(o); bpy.context.view_layer.update(); k = min(1, largo / o.dimensions.x) if largo else 1; me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    agg(m, [(v.co.x * k + x, y - v.co.z, v.co.y + z) for v in me.vertices], [tuple(p.vertices) for p in me.polygons]); bpy.data.objects.remove(o)
def muro(x0, x1, z0, z1, fori, m, y=0., sp=.34): # parete con i vuoti; fori = (x al centro, z, larghezza, altezza, arco: 0 dritto, 1 tondo, .3 ribassato)
    X = sorted({x0, x1, *[q for f in fori for q in (f[0] - f[2] / 2, f[0] + f[2] / 2)]}); Z = sorted({z0, z1, *[q for f in fori for q in (f[1], f[1] + f[3])]}); X = [q for q in X if x0 <= q <= x1]; Z = [q for q in Z if z0 <= q <= z1]
    for a, b in zip(X, X[1:]):
        for c, d in zip(Z, Z[1:]):
            if not any(f[0] - f[2] / 2 - 1e-6 < (a + b) / 2 < f[0] + f[2] / 2 + 1e-6 and f[1] < (c + d) / 2 < f[1] + f[3] for f in fori): agg(m, [(a, y, c), (b, y, c), (b, y, d), (a, y, d)], [(0, 1, 2, 3)])
    for x, z, w, h, k, *_ in fori:
        r = w / 2; t = z + h; S = [(x - r, z), (x + r, z)] + ([(x + r, t), (x - r, t)] if not k else [(px, pz) for px, pz in arco(x, t - r * k, r, k=k)])
        agg(m, [(px, y, pz) for px, pz in S] + [(px, y + sp, pz) for px, pz in S], [(i, (i + 1) % len(S), (i + 1) % len(S) + len(S), i + len(S)) for i in range(len(S))])
        if k: # i due angoli sopra l'arco
            Q = arco(x, t - r * k, r, k=k); n = len(Q)
            for lato in (0, 1): q = Q[:n // 2 + 1] if not lato else Q[n // 2:]; agg(m, [(px, y, pz) for px, pz in q] + [(x + r if not lato else x - r, y, t)], [(i, i + 1, len(q)) if not lato else (i, i + 1, len(q)) for i in range(len(q) - 1)])
def finestra(x, z, w, h, k=0, tel=None, y=.2, ante=2, trav=(.33, .66), acceso=None, tenda=True, tipo='francese'):
    tel = tel or TELAIO; r = w / 2; t = z + h; on = R.random() < .5 if acceso is None else acceso; S = [(x - r, z), (x + r, z)] + ([(x + r, t), (x - r, t)] if not k else arco(x, t - r * k, r, k=k)); lu = R.choice(LUCE); alto = t - (r * k if k else 0)
    for i in range(ante): a, b = x - r + w * i / ante, x - r + w * (i + 1) / ante; g = R.choice(VETRI); lastra([(a, z), (b, z), (b, alto), (a, alto)], y + .04, y + .05, lu if on and NOTTE else g)
    if k: lastra(arco(x, alto, r, k=k), y + .04, y + .05, lu if on and NOTTE else R.choice(VETRI))
    if tenda and R.random() < .75: # le tende raccolte ai lati
        q = r * (.35 + R.random() * .3)
        for v in (-1, 1): lastra([(x + v * r, z + .1), (x + v * r, t - .06 - r * k * .7), (x + v * (r - q * 1.5), t - .06 - r * k * .7), (x + v * (r - q * .55), z + h * .45), (x + v * (r - q * .8), z + .1)][::v], y + .03, y + .035, LUCE[1] if on and NOTTE else TENDINA)
    f = .055; box(x - r, x - r + f, z, alto, y, y + .05, tel); box(x + r - f, x + r, z, alto, y, y + .05, tel); box(x - r, x + r, z, z + f * 1.6, y, y + .05, tel)
    if k: giro([(px, y + .02, pz) for px, pz in arco(x, alto, r - f / 2, k=k)], f / 2, tel, 4); box(x - r, x + r, alto - .03, alto + .03, y, y + .05, tel); [giro([(x, y + .02, alto), (x + r * cos(a) * .97, y + .02, alto + r * k * sin(a) * .97)], .018, tel, 4) for a in (pi * .28, pi / 2, pi * .72)]
    else: box(x - r, x + r, t - f, t, y, y + .05, tel)
    for i in range(1, ante): q = x - r + w * i / ante; box(q - .045, q + .045, z, alto, y - .01, y + .05, tel)
    for q in trav: box(x - r, x + r, z + (alto - z) * q - .018, z + (alto - z) * q + .018, y, y + .05, tel)
def persiane(x, z, w, h, m, k=0, aperte=True): # due ante a stecche, aperte contro il muro
    q = w / 2
    for v in (-1, 1):
        a = x + v * (w / 2 + .05); a, b = sorted((a, a + v * q)); box(a, b, z, z + h, -.05, -.015, m); n = int(h / .13); [box(a + .05, b - .05, z + .07 + i * (h - .1) / n, z + .07 + (i + .55) * (h - .1) / n, -.075, -.05, m) for i in range(n) if abs(i / n - .5) > .03]
def cornice(x0, x1, z, h, sp, m, dent=True, gocce=0): # modanatura a gradini, con dentelli o mensoline
    for a, b, s in ((0, .28, .35), (.28, .5, .6), (.5, .8, .9), (.8, 1, 1)): box(x0, x1, z + h * a, z + h * b, -sp * s, .02, m)
    if dent: n = max(2, int((x1 - x0) / .22)); [box(x0 + (i + .2) * (x1 - x0) / n, x0 + (i + .75) * (x1 - x0) / n, z + h * .28, z + h * .5, -sp * .82, 0, m) for i in range(n)]
    if gocce: n = int((x1 - x0) / gocce); [box(x0 + (i + .5) * (x1 - x0) / n - .09, x0 + (i + .5) * (x1 - x0) / n + .09, z - .3, z + .02, -sp * .75, 0, m) for i in range(n)]
def contorno(x, z, w, h, m, k=0, sp=.07, l=.17, chiave=True, davanzale=True): # la mostra di pietra intorno alla finestra, con la chiave
    r = w / 2
    for v in (-1, 1): a, b = sorted((x + v * r, x + v * (r + l))); box(a, b, z, z + h - r * k, -sp, .01, m)
    if k: q = arco(x, z + h - r * k, r + l, k=(r * k + l) / (r + l)); p = arco(x, z + h - r * k, r, k=k)[::-1]; lastra(q + p, -sp, .01, m)
    else: box(x - r - l, x + r + l, z + h, z + h + l, -sp, .01, m)
    if chiave: lastra([(x - .11, z + h - .03), (x + .11, z + h - .03), (x + .17, z + h + l + .13), (x - .17, z + h + l + .13)], -sp - .09, .01, m); palla(x, -sp - .1, z + h + l * .6, .07, m, .1, .05)
    if davanzale: box(x - r - l - .05, x + r + l + .05, z - .12, z, -.17, .02, m); [box(x + v * (r + .02) - .07, x + v * (r + .02) + .07, z - .34, z - .12, -.11, .01, m) for v in (-1, 1)]
def cappello(x, z, w, m, tipo): # il frontoncino sopra la finestra: 't' triangolo, 'c' curvo, 'd' dritto
    a = w / 2 + .32; box(x - a, x + a, z, z + .1, -.24, .02, m); box(x - a + .1, x + a - .1, z - .14, z, -.13, .02, m); [box(x + v * (a - .16) - .07, x + v * (a - .16) + .07, z - .46, z - .02, -.16, .01, m) for v in (-1, 1)]
    if tipo == 't': lastra([(x - a, z + .1), (x + a, z + .1), (x, z + .52)], -.12, .01, m); [giro([(x + v * a, -.19, z + .12), (x, -.19, z + .56)], .055, m, 5) for v in (-1, 1)]
    if tipo == 'c': q = arco(x, z + .1, a, k=.42); lastra(q, -.12, .01, m); giro([(px, -.19, pz + .02) for px, pz in q], .055, m, 5)
    if tipo != 'd': palla(x, -.13, z + .25, .1, m, .12, .06)
def festone(x, z, w, m): # ghirlanda di fiori e foglie
    for i in range(17): t = i / 8 - 1; palla(x + t * w / 2, -.08, z - .28 * (1 - t * t) + R.uniform(-.02, .02), .055 + .03 * (1 - abs(t)), m, n=6)
    for v in (-1, 1): giro([(x + v * w / 2, -.08, z + .04), (x + v * (w / 2 + .04), -.08, z - .3)], .035, m, 5)
def ringhierina(x, z, w, h=.62, y=-.14, stile=0): # il ferro battuto davanti a una sola finestra
    a = w / 2; box(x - a, x + a, z + h - .03, z + h, y - .02, y + .02, FERRO); box(x - a, x + a, z + .05, z + .075, y - .012, y + .012, FERRO); n = max(2, round(w / .42))
    for i in range(n): c = x - a + (i + .5) * w / n; r = w / n * .27; [ricciolo(c + v * r * .75, z + h * q, r * .8, v, su=s) for v in (-1, 1) for q, s in ((.70, 1), (.32, -1))]; giro([(c, y, z + .06), (c, y, z + h)], .012, FERRO, 4)
    for i in range(n + 1): c = x - a + i * w / n; giro([(c, y, z + .06), (c, y, z + h)], .015, FERRO, 4)
def lampada(x, z): box(x - .015, x + .015, z + .3, z + .5, -.3, -.02, FERRO); lastra([(x - .07, z), (x + .07, z), (x + .11, z + .3), (x - .11, z + .3)], -.36, -.2, LAMPADA); lastra([(x - .15, z + .3), (x + .15, z + .3), (x, z + .46)], -.4, -.16, FERRO)
def vernice(n, c): return mat('vernice_' + n, c, .42, var=.07)
def bottega(x0, x1, z1, col, nome, porta=None, h=.62, font=None, tel=None, lett=None): # vetrina di legno dipinto, con l'insegna in lettere d'oro (blu sul giallo)
    box(x0, x1, z1 - h, z1, -.17, .3, col); box(x0 - .06, x1 + .06, z1, z1 + .09, -.27, .3, col); box(x0 - .03, x1 + .03, z1 - h - .07, z1 - h, -.22, .3, col); scritta(nome, (x0 + x1) / 2, z1 - h / 2, h * .56, lett or INSEGNA, (x1 - x0) * .86, -.19, *([font] if font else []))
    n = max(2, round((x1 - x0) / 1.55)); w = (x1 - x0) / n; p = porta if porta is not None else n // 2; z0 = 0; t = z1 - h - .07
    for i in range(n + 1): c = x0 + i * w; box(c - .1, c + .1, z0, t, -.13, .3, col); box(c - .06, c + .06, .75, t - .2, -.16, -.12, col)
    for i in range(n):
        a, b = x0 + i * w + .1, x0 + (i + 1) * w - .1
        if i == p: box(a, b, 0, .12, .02, .3, ORN2); lastra([(a, .12), (b, .12), (b, t), (a, t)], .24, .25, LUCE[1] if NOTTE else VETRI[0]); box(a, a + .09, .12, t, .15, .24, col); box(b - .09, b, .12, t, .15, .24, col); box(a, b, .12, .85, .17, .24, col); box(a + .16, b - .16, .24, .7, .15, .18, col); box(a, b, t - .62, t - .54, .16, .24, col); palla(b - .16, .12, 1.1, .04, ORO)
        else: box(a, b, 0, .68, -.05, .3, col); box(a + .1, b - .1, .12, .56, -.09, -.04, col); lastra([(a, .68), (b, .68), (b, t), (a, t)], .16, .17, LUCE[3] if NOTTE else VETRI[1]); box(a, b, t - .56, t - .5, .06, .16, col); [box(q - .02, q + .02, t - .5, t, .08, .16, col) for q in (a + (b - a) / 3, a + (b - a) * 2 / 3)]; vetrina(a, b, .72, t - .7)
def vetrina(a, b, z, t): # quel che c'e' dietro il vetro, in ombra di giorno e controluce la sera
    m = BUIO; k = R.randrange(4)
    if k == 0: [palla(a + (b - a) * q, .13, z + .16, .11, m, .16, .02) for q in (.2, .45, .7)]
    elif k == 1: ricciolo((a + b) / 2, z + .45, .2, y=.13, sp=.03, m=m); giro([((a + b) / 2 + .02, .13, z), ((a + b) / 2 + .2, .13, z + 1.0)], .03, m)
    elif k == 2: palla((a + b) / 2 - .15, .13, z + .22, .2, m, .26, .02); palla((a + b) / 2 - .02, .13, z + .56, .11, m, .13, .02); giro([((a + b) / 2, .13, z + .62), ((a + b) / 2 - .16, .13, z + .86)], .025, m)
    else: [box(a + .1 + i * .19, a + .2 + i * .19, z, z + .3 + .25 * R.random(), .12, .15, m) for i in range(int((b - a - .2) / .19))]
def portone(x, w, h, col, k=1, m=None): # portone di legno a due battenti con la lunetta di ferro
    r = w / 2; t = h - r * k; m = m or ORN; contorno(x, 0, w, h, m, k, .12, .3, True, False); lastra([(x - r, 0), (x + r, 0), (x + r, t), (x - r, t)], .2, .26, col)
    for v in (-1, 1):
        for a, b in ((.2, .9), (1.05, t - .25)): c, d = sorted((x + v * .1, x + v * (r - .12))); box(c, d, a, b, .15, .2, col); box(c + .1, d - .1, a + .1, b - .1, .12, .15, col)
        palla(x + v * .12, .1, 1.05, .05, ORO)
    if k: lastra(arco(x, t, r, k=k), .22, .23, LUCE[0] if NOTTE else VETRI[0]); [giro([(x, .17, t), (x + r * cos(a), .17, t + r * k * sin(a))], .02, FERRO, 4) for a in [pi * i / 6 for i in range(1, 6)]]; giro([(px, .17, pz) for px, pz in arco(x, t, r * .5, k=k)], .02, FERRO, 4)
    box(x - r, x + r, t - .05, t + .05, .1, .26, col)
def bugne(x0, x1, z0, z1, m, h=.44, fori=()): # il bugnato: fasce di pietra con la fuga profonda
    n = round((z1 - z0) / h); h = (z1 - z0) / n
    for i in range(n):
        a, b = z0 + i * h + .025, z0 + (i + 1) * h - .025; seg = [(x0, x1)]
        for f in fori:
            r = f[2] / 2; q = r
            if a > f[1] + f[3]: continue
            if f[4]: d = max(0, (a + b) / 2 - (f[1] + f[3] - r * f[4])) / f[4]; q = math.sqrt(max(0, r * r - d * d)) + (.12 if d else 0)
            seg = [s for u, v in seg for s in ((u, min(v, f[0] - q - .02)), (max(u, f[0] + q + .02), v)) if s[1] - s[0] > .05]
        for u, v in seg: box(u, v, a, b, -.055, .01, m)
def foglie(x, z, w, h, n, cols, y=-.12): # un rampicante: tante foglie piccole
    for _ in range(n): t = R.random() ** .8; a, b = x + R.gauss(0, 1) * w * (.35 + .65 * (1 - t)) * .5, z + t * h; r = R.uniform(.05, .1); q = R.random() * TAU; c = R.choice(cols); agg(c, [(a + r * cos(q + k * TAU / 4) * (1.5 if k % 2 else .8), y - R.random() * .12, b + r * sin(q + k * TAU / 4)) for k in range(4)], [(0, 1, 2, 3)])
def fiori(x, z, w): box(x - w / 2, x + w / 2, z, z + .17, -.3, -.12, vernice('terracotta', (150, 78, 52))); foglie(x, z + .12, w * .55, .2, 70, [mat('foglia', (58, 128, 74)), mat('fiore', (206, 34, 44)), mat('fiore_b', (240, 158, 172))], -.22)
def colonna(x, z0, z1, r, m, y=0, cap=True): box(x - r * 1.35, x + r * 1.35, z0, z0 + r, -r * 1.35 + y, r, m); n = 20; P = [(x + r * (1 - .1 * t) * cos(TAU * k / n), y + r * (1 - .1 * t) * sin(TAU * k / n), z0 + r + (z1 - z0 - r * 2.2) * t) for t in (0, 1) for k in range(n)]; agg(m, P, [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)]); box(x - r * 1.4, x + r * 1.4, z1 - r * .5, z1, y - r * 1.4, r, m); [ricciolo(x + v * r * 1.02, z1 - r * .9, r * .42, v, y=y - r * 1.1, sp=r * .12, m=m) for v in (-1, 1)] if cap else None
def cresta(x, z, k, m, y=-.2): # il ciuffo della calopsita, firma della citta'
    for i, a in enumerate((-.55, -.2, .18, .55)): giro([(x + k * (sin(a) * t + .10 * a * t * t), y, z + k * cos(a) * t * (1.25 - .2 * abs(i - 1.5))) for t in [j / 7 for j in range(8)]], .05 * k + .012, m, 6)
def calopsita(x, z, k, m, y=-.22, v=1): palla(x, y, z + .42 * k, .27 * k, m, .42 * k, .2 * k); palla(x + v * .09 * k, y - .03, z + .95 * k, .19 * k, m, .2 * k, .17 * k); lastra([(x + v * .25 * k, z + .98 * k), (x + v * .37 * k, z + .86 * k), (x + v * .24 * k, z + .84 * k)][::-v], y - .1, y, m); cresta(x + v * .04 * k, z + 1.1 * k, .34 * k, m, y); giro([(x - v * .1 * k, y, z + .2 * k), (x - v * .38 * k, y, z - .3 * k)], .07 * k, m)
def lira(x, z, k, m, y=-.25): [giro([(x + v * k * (.16 + .34 * sin(t * pi * .9) + .12 * t * t), y, z + k * 1.2 * t) for t in [i / 14 for i in range(15)]], .055 * k, m) for v in (-1, 1)]; giro([(x - .45 * k, y, z + 1.02 * k), (x + .45 * k, y, z + 1.02 * k)], .035 * k, m); [giro([(x + q * k, y, z + .1 * k), (x + q * k, y, z + 1.02 * k)], .012 * k, m, 4) for q in (-.12, -.04, .04, .12)]; palla(x, y, z + .05 * k, .2 * k, m, .13 * k, .1 * k)

# ---------- i palazzi, uno per uno ----------
def haussmann():
    X = [1.7, 4.35, 7, 9.65, 12.3]; fg = [(3.1, 0, 4.9, 3.5, 0), (7, 0, 1.9, 3.45, 1), (10.9, 0, 4.9, 3.5, 0)]; muro(0, 14, 0, 4.0, fg, PIETRA); bugne(0, 14, 0, 4.0, PIETRA, fori=fg); portone(7, 1.9, 3.45, vernice('verde', (28, 118, 96)))
    bottega(.65, 5.55, 3.5, vernice('bordo', (146, 18, 28)), 'Boulangerie Mi Fa Miglio', 1); bottega(8.45, 13.35, 3.5, vernice('blu', (38, 78, 156)), 'Dischi Becco Bop', 2); cornice(0, 14, 4.0, .28, .3, ORN); [lampada(x, 2.2) for x in (5.85, 8.15)]
    fo = [(x, 4.45, 1.2, 2.35, 0) for x in X] + [(x, 7.75, 1.15, 2.05, 0) for x in X] + [(x, 10.55, 1.1, 1.85, .22) for x in X]; muro(0, 14, 4.28, 13.3, fo, PIETRA)
    for i, x in enumerate(X):
        finestra(x, 4.45, 1.2, 2.35); contorno(x, 4.45, 1.2, 2.35, ORN, davanzale=False); cappello(x, 7.06, 1.2, ORN, 'ctctc'[i]); finestra(x, 7.75, 1.15, 2.05); contorno(x, 7.75, 1.15, 2.05, ORN); ringhierina(x, 7.75, 1.3); finestra(x, 10.55, 1.1, 1.85, .22); contorno(x, 10.55, 1.1, 1.85, ORN, .22, davanzale=False)
    for x in (.35, 13.65): [box(x - .3, x + .3, z, z + .36, -.05, .01, ORN) for z in [4.4 + i * .46 for i in range(18)]]
    box(0, 14, 7.42, 7.56, -.09, .01, ORN); box(0, 14, 10.08, 10.3, -.14, .01, ORN); [festone(x, 10.02, 1.0, ORN) for x in (3.02, 5.67, 8.32, 10.97)]; cornice(0, 14, 12.75, .55, .5, ORN, gocce=.66)
def cupola(): # 0-10 la parte dritta, 10-17 la torretta srotolata
    X = [1.9, 5, 8.1]; T = [11.3, 13.5, 15.7]; fg = [(3.3, 0, 5.2, 3.5, 0), (8.05, 0, 2.3, 3.5, 0)]; muro(0, 10, 0, 4.0, fg, PIETRA3); bugne(0, 10, 0, 4.0, PIETRA3, .5, fg); c = vernice('nero', (34, 60, 118)); bottega(.7, 5.9, 3.5, vernice('sole', (236, 192, 20)), 'Brasserie Cresta & Swing', 1, lett=BLU); bottega(6.9, 9.2, 3.5, vernice('bordo', 0), 'Tabacchi Trillo', 1)
    fg = [(x, .0 if x == 13.5 else .7, 1.35, 3.2 if x == 13.5 else 2.5, 1) for x in T]; muro(10, 17, 0, 4.0, fg, PIETRA3); bugne(10, 17, 0, 4.0, PIETRA3, .5, fg); [finestra(x, z, w, h, k, vernice('nero', 0), acceso=True, tenda=False) for x, z, w, h, k in fg]; [contorno(x, z, w, h, ORN, k, davanzale=False) for x, z, w, h, k in fg]
    cornice(0, 17, 4.0, .28, .3, ORN); fo = [(x, 4.45, 1.25, 2.4, 1) for x in X] + [(x, 7.8, 1.15, 2.05, 0) for x in X] + [(x, 10.65, 1.1, 1.8, 0) for x in X]; muro(0, 10, 4.28, 13.5, fo, PIETRA3); ft = [(x, z, .95, h, k) for x in T for z, h, k in ((4.45, 2.4, 1), (7.8, 2.05, 0), (10.65, 1.8, 0))]; muro(10, 17, 4.28, 13.5, ft, PIETRA3)
    for x, z, w, h, k in fo + ft: finestra(x, z, w, h, k); contorno(x, z, w, h, ORN, k, davanzale=z > 7); ringhierina(x, z, w + .14) if 7 < z < 9 or w < 1 and z > 5 else None
    for x in (10.15, 12.4, 14.6, 16.85): [colonna(x, 4.4, 10.1, .13, ORN, -.02)]
    [festone(x, 7.45, 1.1, ORN) for x in X]; box(0, 17, 10.12, 10.36, -.16, .01, ORN); box(0, 17, 7.5, 7.62, -.08, .01, ORN); cornice(0, 17, 12.95, .55, .5, ORN, gocce=.7)
def frontone():
    X = [1.75, 4.6, 7.5, 10.4, 13.25]; fg = [(x, 0 if i == 2 else .55, 1.7, 3.5 if i == 2 else 2.95, 1) for i, x in enumerate(X)]; muro(0, 15, 0, 4.3, fg, PIETRA2); bugne(0, 15, 0, 4.3, PIETRA2, .48, fg); portone(7.5, 1.7, 3.5, vernice('noce', (132, 20, 26)))
    for i, (x, z, w, h, k) in enumerate(fg):
        if i != 2: finestra(x, z, w, h, k, TELAIO2, acceso=True, tenda=False); contorno(x, z, w, h, ORN2, k)
    cornice(0, 15, 4.3, .3, .32, ORN2); fo = [(x, 4.95, 1.3, 2.6, 0) for x in X] + [(x, 8.6, 1.3, 1.9, 0) for x in X] + [(x, 11.5, 1.15, 1.05, .35) for x in X]; muro(0, 15, 4.6, 14.6, fo, PIETRA2)
    for i, x in enumerate(X): finestra(x, 4.95, 1.3, 2.6, 0, TELAIO2); contorno(x, 4.95, 1.3, 2.6, ORN2); cappello(x, 7.85, 1.3, ORN2, 'tcccT'[i].lower()); ringhierina(x, 4.95, 1.5); finestra(x, 8.6, 1.3, 1.9, 0, TELAIO2); contorno(x, 8.6, 1.3, 1.9, ORN2); finestra(x, 11.5, 1.15, 1.05, .35, TELAIO2, trav=(.5,)); contorno(x, 11.5, 1.15, 1.05, ORN2, .35, chiave=False)
    for x in (.3, 3.17, 6.05, 8.95, 11.83, 14.7): box(x - .3, x + .3, 4.6, 10.55, -.13, .01, ORN2); box(x - .2, x + .2, 5.1, 10.2, -.17, -.12, ORN2); box(x - .4, x + .4, 10.55, 10.85, -.22, .01, ORN2); [ricciolo(x + v * .27, 10.62, .15, v, y=-.24, sp=.045, m=ORN2) for v in (-1, 1)]; box(x - .4, x + .4, 4.6, 5.0, -.2, .01, ORN2)
    cornice(0, 15, 10.85, .42, .4, ORN2); cornice(0, 15, 13.1, .4, .42, ORN2, gocce=.6); [box(x - .24, x + .24, 13.6, 14.4, -.05, .02, ORN2) for x in (.4, 3.2, 11.8, 14.6)]; calopsita(7.5, 13.62, .62, ORN2); [festone(7.5 + v * 1.5, 14.15, 1.5, ORN2) for v in (-1, 1)]
def teatro():
    fg = [(x, 0, 2.3, 3.6, 0) for x in (3.6, 6.9, 10.1, 13.4)]; muro(0, 17, 0, 4.4, fg, PIETRA3); bugne(0, 17, 0, 4.4, PIETRA3, .55, fg); r = vernice('rosso', (156, 18, 28))
    for x, *_ in fg: lastra([(x - 1.15, 0), (x + 1.15, 0), (x + 1.15, 3.6), (x - 1.15, 3.6)], .26, .27, LUCE[3] if NOTTE else VETRI[1]); [box(x + q - .07, x + q + .07, 0, 3.6, .1, .26, r) for q in (-1.08, -.02, .02, 1.08)]; [box(x - 1.15, x + 1.15, z, z + .12, .085, .26, r) for z in (0, .9, 2.7, 3.48)]; [palla(x + v * .16, .06, 1.25, .05, ORO, .16) for v in (-1, 1)]
    for x in (1.2, 15.8): box(x - .62, x + .62, 1.0, 3.3, -.1, .01, ORO); box(x - .54, x + .54, 1.08, 3.22, -.12, -.09, vernice('manifesto', (240, 204, 74))); calopsita(x, 1.65, .8, vernice('blu', 0), -.13); scritta('Stasera', x, 3.0, .24, vernice('rosso', 0), .9, -.13); scritta('Gran Swing', x, 1.3, .2, vernice('rosso', 0), .95, -.13)
    cornice(0, 17, 4.4, .35, .4, ORN); X = (5.1, 8.5, 11.9); fo = [(x, 5.15, 2.0, 4.1, 1) for x in X] + [(x, 5.6, 1.1, 2.3, 0) for x in (1.7, 15.3)] + [(x, 8.9, .95, .95, 1) for x in (1.7, 15.3)]; muro(0, 17, 4.75, 13.4, fo, PIETRA3)
    for x, z, w, h, k in fo: finestra(x, z, w, h, k, TELAIO3, acceso=True, ante=2, trav=(.25, .5, .75) if w > 1.5 else (.5,)); contorno(x, z, w, h, ORN, k, l=.24 if w > 1.5 else .16, davanzale=w < 1.5); ringhierina(x, z, w + .2, .8) if w > 1.5 else None
    for x in (3.4, 6.8, 10.2, 13.6): [colonna(x + q, 4.85, 10.2, .21, ORN, -.12) for q in (-.27, .27)]
    cappello(1.7, 8.15, 1.1, ORN, 't'); cappello(15.3, 8.15, 1.1, ORN, 't'); cornice(0, 17, 10.2, .4, .5, ORN); box(2.6, 14.4, 10.68, 11.76, -.1, .02, ORN); box(2.75, 14.25, 10.8, 11.64, -.14, -.1, r); scritta('Teatro Olympiuma', 8.5, 11.22, .66, INSEGNA, 10.6, -.16); cornice(0, 17, 11.85, .5, .55, ORN, gocce=.7); [box(x - .09, x + .09, 12.45, 13.05, -.25, -.05, ORN) for x in [.3 + i * .41 for i in range(41)]]; box(0, 17, 13.05, 13.25, -.32, 0, ORN); box(0, 17, 12.35, 12.47, -.32, 0, ORN); None
def bovindi(): # due colonne di finestre curve (srotolate): 2.2-6.2 e 8.8-12.8
    B = [(2.2, 6.2), (8.8, 12.8)]; M = [1.1, 7.5, 13.9]; fg = [(2.6, 0, 4.2, 3.4, 0), (7.5, 0, 1.7, 3.3, 1), (12.4, 0, 4.2, 3.4, 0)]; muro(0, 15, 0, 3.9, fg, GIALLO); bugne(0, 15, 0, 3.9, GIALLO, .43, fg); portone(7.5, 1.7, 3.3, vernice('blu', 0)); bottega(.5, 4.7, 3.4, vernice('petrolio', (30, 126, 104)), 'Libreria Sol-Fa-Piuma', 2); bottega(10.3, 14.5, 3.4, vernice('senape', (190, 92, 28)), 'Liuteria Cantabecco', 0); cornice(0, 15, 3.9, .28, .32, ORN)
    fo = [(x, z, 1.1, h, k) for x in M for z, h, k in ((4.4, 2.3, 0), (7.6, 2.1, 0), (10.7, 1.9, .3))]
    for a, b in B: fo += [(a + (b - a) * q, z, .95, h, k) for q in (.17, .5, .83) for z, h, k in ((4.4, 2.3, .3), (7.6, 2.1, .3), (10.7, 1.9, 1))]
    muro(0, 15, 4.18, 14.1, fo, GIALLO)
    for x, z, w, h, k in fo: finestra(x, z, w, h, k, trav=(.72,)); contorno(x, z, w, h, ORN, k, chiave=w > 1, l=.13 if w < 1 else .17, davanzale=w > 1); ringhierina(x, z, w + .1, .5) if w > 1 else None
    for a, b in B: [box(a, b, z, z + .55, -.13, .01, ORN) for z in (6.9, 9.95)]; [festone(a + (b - a) * q, z + .45, 1.0, ORN) for q in (.17, .5, .83) for z in (6.9, 9.95)]; [colonna(a + (b - a) * q, 4.3, 12.7, .075, ORN, -.03, False) for q in (.02, .335, .665, .98)]
    [cappello(x, 6.98, 1.1, ORN, 'c') for x in M]; box(0, 15, 10.2, 10.36, -.1, .01, ORN); cornice(0, 15, 13.45, .6, .5, ORN, gocce=.6)
def liberty(): # curve ovunque: arco a omega, bow-window 2.6-8.4 (srotolato), ceramiche con gli iris, cima ondulata
    P, C, F = liscio('liberty', (222, 218, 208)), mat('ceramica', (116, 164, 200), .3, conci=(.3, .3, .01, .7, .12)), vernice('salvia', (44, 134, 110)); fg = [(5.5, 0, 4.6, 3.5, .62), (1.35, 0, 1.25, 2.9, 1), (9.65, .5, 1.25, 2.4, 1)]; muro(0, 11, 0, 4.0, fg, P)
    lastra(arco(5.5, 3.5 - 2.3 * .62, 2.3, k=.62) + [(3.2, 0), (7.8, 0)], .24, .25, LUCE[3] if NOTTE else VETRI[1]); giro([(px, -.06, pz) for px, pz in [(3.0, 0), (3.1, 1.2)] + arco(5.5, 2.07, 2.42, k=.66)[::-1] + [(7.9, 1.2), (8.0, 0)]], .13, ORN); vetrina(3.4, 5.0, .1, 2); vetrina(6, 7.6, .1, 2)
    [giro([(5.5 + q, .15, 0), (5.5 + q * 1.05, .15, 1.6), (5.5 + q * .75, .15, 2.9), (5.5 + q * .2, .15, 3.45)], .045, F) for q in (-1.7, -.75, .75, 1.7)]; giro([(px, .15, pz) for px, pz in arco(5.5, 1.75, 2.25, k=.34)], .045, F); lastra(arco(3.35, 4.17, .33, pi / 2, 1.5 * pi) + arco(7.65, 4.17, .33, -pi / 2, pi / 2), -.27, .01, vernice('smalto', (36, 76, 152))); scritta('Café Bemolle', 5.5, 4.17, .44, INSEGNA, 4.2, -.29, 'C:/Windows/Fonts/HARNGTON.TTF')
    portone(1.35, 1.25, 2.9, F, 1, ORN); finestra(9.65, .5, 1.25, 2.4, 1, F, acceso=True); contorno(9.65, .5, 1.25, 2.4, ORN, 1); box(0, 11, 4.0, 4.22, -.14, .01, ORN); fo = [(x, z, w, h, 1) for z, h in ((4.7, 2.35), (7.75, 2.2), (10.5, 1.75)) for x, w in ((1.35, 1.05), (3.6, 1.15), (5.5, 1.5), (7.4, 1.15), (9.65, 1.05))]; muro(0, 11, 4.22, 13.6, fo, P)
    for x, z, w, h, k in fo: finestra(x, z, w, h, k, F, trav=(.6,)); giro([(x - w * .72, -.05, z - .12), (x - w * .6, -.05, z + h * .4)] + [(px, -.05, pz) for px, pz in arco(x, z + h - w / 2, w * .6, k=1.05)[::-1]] + [(x + w * .6, -.05, z + h * .4), (x + w * .72, -.05, z - .12)], .075, ORN); ringhierina(x, z, w + .25, .55, -.16) if w < 1.4 else None
    for z in (7.2, 10.05):
        box(0, 11, z, z + .42, -.035, .01, C)
        for i in range(14): x = .4 + i * .785; giro([(x, -.07, z + .02), (x + .05, -.07, z + .22)], .015, F, 4); [palla(x + .05 + q, -.07, z + .27 + abs(q) * .2, .05, mat('iris', (236, 120, 142)), .085, .03, 6) for q in (-.07, 0, .07)]
    for v in (-1, 1): giro([(5.5 + v * (2.95 + .25 * sin(t * 5)), -.09, 4.2 + 8.4 * t) for t in [i / 24 for i in range(25)]], .1, ORN); [palla(5.5 + v * 2.95, -.12, z, .2, ORN, .3, .1) for z in (4.5, 12.5)]
    giro([(x, -.12, 12.35 + 1.0 * math.exp(-((x - 5.5) / 2.3) ** 2)) for x in [i * .25 for i in range(45)]], .15, ORN); calopsita(5.5, 12.45, .55, ORN)
def graticcio(): # casa a graticcio, col timpano verso la strada
    T, I = mat('trave', (104, 48, 34), .8, var=.25, scala=3), mat('calce', (224, 219, 209), var=.12, strisce=.1); fg = [(3.0, 0, 4.4, 3.1, 0), (6.75, 0, 1.2, 2.7, .3)]; muro(0, 8, 0, 3.4, fg, pietra('pietra_d', (212, 204, 190), .7, .34)); bottega(.8, 5.2, 3.1, vernice('verde', 0), 'Panetteria La Mi Gola', 2); portone(6.75, 1.2, 2.7, vernice('noce', 0), .3)
    fo = [(x, z, .95, 1.5, 0) for z in (4.35, 7.2) for x in (1.3, 3.1, 4.9, 6.7)] + [(4, 10.6, .95, 1.4, 0)]; lastra([(0, 3.4), (8, 3.4), (8, 9.6), (4, 14.4), (0, 9.6)], .03, .3, I)
    for x, z, w, h, k in fo: finestra(x, z, w, h, k, TELAIO3, .0, trav=(.25, .5, .75)); [box(a, b, c, d, -.09, .02, T) for a, b, c, d in ((x - w / 2 - .14, x - w / 2, z - .14, z + h + .14), (x + w / 2, x + w / 2 + .14, z - .14, z + h + .14), (x - w / 2, x + w / 2, z - .14, z), (x - w / 2, x + w / 2, z + h, z + h + .14))]; fiori(x, z - .1, .9) if z < 5 or z > 10 else None
    for z in (3.4, 3.62, 6.3, 6.5, 9.4): box(0, 8, z, z + .17, -.13, .02, T)
    for z0, z1 in ((3.75, 6.3), (6.65, 9.4)):
        [box(x - .08, x + .08, z0, z1, -.07, .02, T) for x in (.08, 2.2, 4, 5.8, 7.92)]
        for x, v in ((.12, 1), (7.88, -1)): giro([(x, -.04, z1), (x + v * .55, -.04, z0)], .08, T, 4)
        for x in (2.2, 4, 5.8): [giro([(x, -.04, z0 + .75), (x + v * .5, -.04, z0)], .07, T, 4) for v in (-1, 1)]
    for v in (-1, 1): giro([(4 + v * 4.05, -.1, 9.5), (4, -.1, 14.36)], .13, T, 4); giro([(4 + v * 2.3, -.04, 9.6), (4 + v * .7, -.04, 12.2)], .08, T, 4)
    box(2.0, 6.0, 12.2, 12.36, -.08, .02, T); box(3.92, 4.08, 12.3, 14.2, -.07, .02, T); [giro([(4, -.04, 12.4), (4 + v * .85, -.04, 13.2)], .06, T, 4) for v in (-1, 1)]
def portici(): # mattoni e pietra, con il portico
    X = (1.5, 4.5, 7.5, 10.5); fg = [(x, 0, 2.2, 3.3, 1) for x in X]; muro(0, 12, 0, 3.8, fg, PIETRA2, sp=.5)
    for i, (x, *_) in enumerate(fg): contorno(x, 0, 2.2, 3.3, ORN2, 1, .06, .28, True, False); lastra([(x - 1.1, 0), (x + 1.1, 0), (x + 1.1, 3.3), (x - 1.1, 3.3)], .5, .51, BUIO); lastra([(x - .85, .3), (x + .85, .3), (x + .85, 2.3), (x - .85, 2.3)], .47, .48, LUCE[2] if NOTTE else VETRI[3]); vetrina(x - .8, x + .8, .35, 2); lampada(x, 2.72)
    cornice(0, 12, 3.8, .24, .22, ORN2, False); fo = [(x, 4.5, 1.25, 2.25, 0) for x in X] + [(x, 7.35, 1.2, 1.75, 0) for x in X]; muro(0, 12, 4.04, 10.1, fo, MATT)
    for x, z, w, h, k in fo: finestra(x, z, w, h, k, TELAIO, trav=(.3, .62)); contorno(x, z, w, h, ORN2, k); [box(*sorted((x + v * (w / 2 + .17), x + v * (w / 2 + (.42 if i % 2 else .3)))), z + i * .36, z + i * .36 + .3, -.05, .01, ORN2) for v in (-1, 1) for i in range(int(h / .36))]
    for x in (.28, 11.72): [box(x - (.28 if i % 2 else .2), x + (.28 if i % 2 else .2), 4.1 + i * .4, 4.45 + i * .4, -.06, .01, ORN2) for i in range(14)]
    for x in (3, 6, 9): [box(x - (.24 if i % 2 else .15), x + (.24 if i % 2 else .15), 4.1 + i * .4, 4.45 + i * .4, -.05, .01, ORN2) for i in range(14)]
    box(0, 12, 7.02, 7.2, -.1, .01, ORN2); cornice(0, 12, 9.6, .5, .42, ORN2)
def montmartre(): # intonaco chiaro (nel gioco prende la tinta), persiane, glicine
    I = mat('intonaco', (226, 222, 213), var=.13, strisce=.2, scala=.9); p = vernice('persiana', (46, 92, 172)); fg = [(2.5, 0, 3.6, 2.95, 0), (5.85, 0, 1.1, 2.6, .3)]; muro(0, 7.2, 0, 8.7, fg + [(x, z, 1.0, 1.75, 0) for x in (1.75, 5.4) for z in (3.95, 6.45)], I); bottega(.7, 4.3, 2.95, vernice('sole', 0), 'Da Nonna Piuma', 0, .55, lett=BLU); portone(5.85, 1.1, 2.6, p, .3)
    for x in (1.75, 5.4):
        for z in (3.95, 6.45): finestra(x, z, 1.0, 1.75, trav=(.3, .62)); persiane(x, z, 1.0, 1.75, p); box(x - .65, x + .65, z - .1, z, -.16, .02, ORN); fiori(x, z, 1.0) if z < 5 else None
    box(0, 7.2, 3.3, 3.42, -.06, .01, ORN); box(0, 7.2, 0, .5, -.05, .01, ORN2); g = [mat('glicine', (228, 96, 122)), mat('glicine_b', (242, 158, 174)), mat('foglia', 0), mat('foglia_b', (96, 156, 92))]; foglie(3.55, 3.0, 1.0, 5.2, 900, g); foglie(6.9, .2, .8, 6.5, 700, g[2:] + g[:1]); giro([(3.5 + .1 * sin(t * 9), -.06, .2 + 7 * t) for t in [i / 20 for i in range(21)]], .045, mat('trave', 0)); cornice(0, 7.2, 8.4, .3, .3, ORN, False)
def palazzina():
    X = (1.7, 4.4, 9.6, 12.3); C = pietra('pietra_e', (222, 217, 209)); fg = [(7, 0, 2.3, 3.6, 1)] + [(x, .7, 1.25, 2.5, .25) for x in X]; muro(0, 14, 0, 4.2, fg, C); portone(7, 2.3, 3.6, vernice('blu', 0)); q = vernice('grigio', (56, 150, 124))
    for x in X: finestra(x, .7, 1.25, 2.5, .25); contorno(x, .7, 1.25, 2.5, ORN, .25); persiane(x, .7, 1.25, 2.3, q)
    for x in (.35, 5.5, 8.5, 13.65): [box(x - .27, x + .27, i * .5 + .03, i * .5 + .46, -.07, .01, ORN) for i in range(16)]
    cornice(0, 14, 4.2, .22, .2, ORN, False); fo = [(x, 4.95, 1.2, 2.15, 1) for x in (*X, 7)]; muro(0, 14, 4.42, 8.2, fo, C); [(finestra(*f), contorno(*f[:4], ORN, 1), ringhierina(f[0], 4.95, 1.36)) for f in fo]; [persiane(x, 4.95, 1.2, 1.6, q) for x in X]; cornice(0, 14, 7.65, .52, .42, ORN, gocce=.56); [lampada(x, 2.3) for x in (5.5, 8.5)]; calopsita(7, 7.35, .3, ORN, -.2)
def bistrot():
    c = vernice('verde_caffe', (168, 24, 34)); muro(0, 9.5, 0, 3.5, [(4.75, 0, 8.7, 3.2, 0)], liscio('crema', (224, 219, 209))); bottega(.4, 9.1, 3.2, c, 'Bistrot Do Re Miglio', 2, .72); [lampada(x, 2.05) for x in (.4, 9.1)]; X = (1.4, 3.65, 5.85, 8.1); fo = [(x, 4.0, 1.15, 2.05, 1) for x in X]; muro(0, 9.5, 3.5, 7.1, fo, MT and 'crema'); [(finestra(*f, TELAIO2), contorno(*f[:4], ORN, 1), fiori(f[0], 3.92, 1.15)) for f in fo]; box(0, 9.5, 3.42, 3.6, -.12, .01, ORN); [festone(x, 6.25, .8, ORN) for x in (2.52, 4.75, 6.97)]; cornice(0, 9.5, 6.6, .5, .4, ORN)
# ---------- le superfici dei tetti e i pezzi piccoli ----------
def distesa(k, m): w, h = MISURE[k]; box(-.1, w + .1, -.1, h + .1, 0, .2, m)
def pezzi(k):
    if k == 'fianco': # il muro di lato, con le finestrelle delle scale e le canne fumarie
        m = mat('fianco', (208, 203, 195), var=.20, scala=.35, strisce=.32, conci=(1.1, .45, .01, .88, .03)); fo = [(1.5, 1.35, .9, 1.65, 0), (4.0, 1.35, .9, 1.65, .25)]; muro(-.1, 6.1, -.1, 6.1, fo, m, sp=.22); [(finestra(*f, y=.12, acceso=n == 0, trav=(.5,)), contorno(*f[:4], ORN2, f[4], .05, .12, chiave=False)) for n, f in enumerate(fo)]; [box(x, x + .26, -.1, 6.1, -.07, .01, mat('canna', (202, 197, 189), strisce=.3)) for x in (2.62, 5.3)]
    if k == 'murale': # una vecchia pubblicita' dipinta sul muro, un po' mangiata dal tempo
        distesa(k, 'fianco'); d = lambda n, c: mat('dipinto_' + n, c, .95, var=.42, scala=1.5, strisce=.34); blu, oro, crema, rosso, grigio, nero = d('blu', (44, 86, 158)), d('oro', (238, 196, 40)), d('crema', (244, 232, 206)), d('rosso', (190, 40, 40)), d('grigio', (150, 156, 162)), d('nero', (40, 38, 40)); tondo = lambda x, z, a, b, m, y, g=0: lastra([(x + a * cos(q) * cos(g) - b * sin(q) * sin(g), z + a * cos(q) * sin(g) + b * sin(q) * cos(g)) for q in [TAU * i / 26 for i in range(26)]], y, 0, m)
        box(.2, 4.8, .2, 6.3, -.012, 0, crema); box(.34, 4.66, .34, 6.16, -.018, 0, blu); tondo(2.5, 3.35, 1.62, 1.62, oro, -.024); tondo(2.5, 3.35, 1.5, 1.5, crema, -.028); lastra([(1.75, 2.6), (2.05, 2.75), (1.25, 1.55), (1.05, 1.62)], -.032, 0, grigio); tondo(2.2, 3.0, .5, .82, grigio, -.036, -.32); tondo(2.02, 2.92, .26, .62, crema, -.040, -.36); tondo(2.55, 3.92, .42, .42, oro, -.044); tondo(2.68, 3.84, .13, .13, rosso, -.050); tondo(2.72, 4.03, .06, .06, nero, -.050); lastra([(2.92, 4.0), (3.12, 3.84), (2.93, 3.74)], -.050, 0, nero)
        [giro([(2.45 + .5 * (sin(a) * q + .3 * a * q * q) - .1 * q, -.04, 4.28 + .72 * cos(a) * q) for q in [i / 7 for i in range(8)]], .05, oro, 5) for a in (-.75, -.4, -.05)]; giro([(3.05, -.055, 3.78), (3.12, -.055, 3.5), (3.1, -.055, 2.9), (3.2, -.055, 2.5), (3.42, -.055, 2.42), (3.58, -.055, 2.62), (3.62, -.055, 2.95)], .075, oro, 6); tondo(3.64, 3.08, .24, .12, rosso, -.12); tondo(3.64, 3.08, .24, .12, oro, -.10, .1)
        scritta("MIGLIO D'ORO", 2.5, 5.55, .62, crema, 4.0, -.03); scritta('lo spuntino che canta', 2.5, .95, .34, oro, 3.9, -.03)
    if k == 'ardesia': distesa(k, mat('ardesia', (72, 96, 146), .5, conci=(.3, .2, .012, .55, .16), var=.14))
    if k == 'zinco': distesa(k, mat('zinco', (134, 164, 190), .45, .2, var=.16, strisce=.2)); [box(x - .02, x + .02, -.1, 4.1, -.05, 0, 'zinco') for x in [i * .5 for i in range(9)]]; [box(-.1, 4.1, z, z + .02, -.02, 0, 'zinco') for z in (1.3, 2.7)]
    if k == 'coccio': distesa(k, mat('coccio', (192, 92, 46), .8, conci=(.26, .3, .02, .6, .18), var=.2)); [giro([(x, 0, -.1), (x, 0, 3.1)], .07, 'coccio', 8) for x in [.13 + i * .26 for i in range(12)]]
    if k == 'rame': distesa(k, mat('rame', (72, 168, 142), .6, var=.2, strisce=.22)); [box(x - .02, x + .02, -.1, 3.1, -.06, 0, 'rame') for x in [i * .5 for i in range(7)]]
    if k == 'pietra': distesa(k, ORN)
    if k == 'mattone': distesa(k, MATT)
    if k == 'ferro': distesa(k, FERRO)
    if k == 'oro': distesa(k, ORO)
    if k == 'camino': distesa(k, mat('camino', (204, 158, 128), conci=(.36, .12, .012, .8, .1), var=.2, strisce=.2)); box(-.1, 1.7, 1.35, 1.7, -.08, 0, ORN)
    if k in ('ab_timpano', 'ab_tondo', 'ab_occhio'): # il davanti di un abbaino
        w, h = MISURE[k]; q = {'ab_timpano': (.8, .3, .85, 1.45, 0), 'ab_tondo': (.8, .3, .85, 1.7, 1), 'ab_occhio': (.8, .45, .95, .95, 1)}[k]; muro(0, w, 0, h, [q], ORN, sp=.2); finestra(*q, y=.12, trav=(.5,) if k != 'ab_occhio' else (), acceso=R.random() < .7, tenda=False); contorno(*q[:4], ORN, q[4], .06, .13, davanzale=False)
        if k == 'ab_timpano': lastra([(-.02, 1.88), (1.62, 1.88), (.8, 2.4)], -.1, .01, ORN); [giro([(.8 + v * .84, -.12, 1.9), (.8, -.12, 2.38)], .05, ORN, 5) for v in (-1, 1)]; box(0, 1.6, 1.8, 1.9, -.14, .01, ORN)
        else: giro([(px, -.1, pz) for px, pz in arco(.8, h - .85, .78)], .06, ORN)
        [box(.8 + v * .68 - .1, .8 + v * .68 + .1, 0, h - .85, -.06, .01, ORN) for v in (-1, 1)]; box(0, 1.6, 0, .14, -.12, .01, ORN)
    if k.startswith('tenda'):
        a, b = {'tenda_rossa': ((178, 22, 32), (246, 236, 216)), 'tenda_verde': ((238, 194, 16), (248, 240, 220)), 'tenda_blu': ((42, 84, 162), (244, 238, 222))}[k]; distesa(k, mat(k, a, .9, var=.08)); mat(k + 'b', b, .9, var=.06)
        if a != b: [box(x, x + .3, -.1, 1.7, -.01, 0, k + 'b') for x in [i * .6 for i in range(5)]]
        box(-.1, 3.1, .33, .37, -.02, 0, FERRO)
    if k == 'pensilina': distesa(k, vernice('rosso', 0)); scritta('GRAN BALLO DELLE CALOPSITE', 3, .5, .42, INSEGNA, 5.2, -.03); [palla(x, -.06, z, .055, LAMPADA, n=8) for x in [.12 + i * .24 for i in range(25)] for z in (.1, .9)]
# ---------- le ringhiere dei balconi: foto con lo sfondo trasparente (due disegni, uno sopra l'altro: riccioli classici, frusta liberty) ----------
def ringhiere():
    for r in (0, 1):
        z0 = r * 1.0; box(0, 4, z0 + .93, z0 + .985, -.05, .05, FERRO); box(0, 4, z0 + .02, z0 + .06, -.03, .03, FERRO)
        for i in range(8):
            c = .25 + i * .5
            if r == 0: [ricciolo(c + v * .115, z0 + q, .105, v, 1.5, 0, .016, su=s) for v in (-1, 1) for q, s in ((.68, 1), (.32, -1))]; giro([(c, 0, z0 + .05), (c, 0, z0 + .94)], .014, FERRO, 5); giro([(c - .25, 0, z0 + .05), (c - .25, 0, z0 + .94)], .017, FERRO, 5); palla(c, 0, z0 + .5, .035, ORO); giro([(c - .25, 0, z0 + .84), (c + .25, 0, z0 + .84)], .010, FERRO, 4)
            elif i % 2 == 0: [giro([(c + .25 + v * (.42 * sin(t * pi * .95) * (1 - .3 * t)), 0, z0 + .05 + .88 * t) for t in [j / 18 for j in range(19)]], .019, FERRO, 5) for v in (-1, 1)]; [giro([(c + .25 + v * (.18 * sin(t * pi * 1.6)), 0, z0 + .05 + .85 * t) for t in [j / 18 for j in range(19)]], .015, FERRO, 5) for v in (-1, 1)]; [ricciolo(c + .25 + v * .36, z0 + .2, .1, v, 1.3, 0, .013) for v in (-1, 1)]; palla(c + .25, 0, z0 + .55, .05, ORO, .08)
        giro([(3.99, 0, z0 + .05), (3.99, 0, z0 + .94)], .017, FERRO, 5)
if COSA == 'ringhiere': ringhiere()
else:
    for k in MISURE: OX, OZ = POSTI[k]; (globals()[k]() if k in globals() and callable(globals()[k]) and MISURE[k][0] > 7 else pezzi(k))
    OX = OZ = 0; box(-2, LATO + 2, -2, LATO + 2, .62, .7, mat('sfondo', (170, 158, 138), var=0))
for m, (P, F) in BUF.items(): me = bpy.data.meshes.new(m); me.from_pydata(P, [], F); me.update(); o = bpy.data.objects.new(m, me); me.materials.append(MT[m]); sc.collection.objects.link(o)
print('RISULTATO triangoli', sum(len(f) - 2 for _, F in BUF.values() for f in F), 'materiali', len(BUF))
# ---------- la fotografia ----------
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.86, .92, 1, 1); bg.inputs[1].default_value = 1.0 if COSA in ('giorno', 'ringhiere') else 0
if COSA in ('giorno', 'ringhiere'): s = bpy.data.lights.new('sole', 'SUN'); s.energy = 1.9; s.angle = .5; s.color = (1, .95, .86); so = bpy.data.objects.new('sole', s); so.rotation_euler = V((.55, 1.0, -.95)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(so)
c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; co = bpy.data.objects.new('c', c); sc.collection.objects.link(co); sc.camera = co; co.rotation_euler = (pi / 2, 0, 0); r = sc.render; r.engine = 'CYCLES'; r.resolution_percentage = 100
if COSA == 'ringhiere': c.ortho_scale = 4; co.location = (2, -20, 1); r.resolution_x, r.resolution_y = 1024, 512; r.film_transparent = True
else: c.ortho_scale = LATO; co.location = (LATO / 2, -30, LATO / 2); r.resolution_x = r.resolution_y = PX
sc.cycles.samples = SPP; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .03; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = -.42 if COSA in ('giorno', 'ringhiere') else 0
if COSA == 'maschera': sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0; sc.cycles.pixel_filter_type = 'BOX'; sc.cycles.filter_width = 1.; sc.view_settings.view_transform = 'Raw'
f = r.image_settings; f.file_format = 'PNG' if COSA == 'maschera' else 'WEBP'; f.quality = 87; f.color_mode = 'RGBA' if COSA == 'ringhiere' else 'RGB'; r.filepath = os.path.join(W, COSA + ('.png' if COSA == 'maschera' else '.webp')); bpy.ops.render.render(write_still=True); print('RISULTATO', COSA, os.path.getsize(r.filepath) // 1024, 'KB')
if len(A) > 4: f.file_format = 'JPEG'; f.quality = 90; f.color_mode = 'RGB'; bpy.data.images['Render Result'].save_render(os.path.join(W, COSA + '.jpg'))
