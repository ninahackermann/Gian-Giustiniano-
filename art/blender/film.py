"""Pista Jazz: "La piuma nera", il giallo anni '60 (inventato) che un furgoncino proietta sulle case, e i due modelli che servono: il furgoncino del cinema e il metronomo gigante.
blender --background --python film.py -- cartella film [da a]   -> i fotogrammi in cartella/f          (vuole origini.py, scena_jazz.py, terrazza_jazz.py, ballo_jazz.py e pasta.py nella cartella)
blender --background --python film.py -- cartella foglio       -> game/modelli/film_giallo.js (un foglio solo, in bianco e nero)
blender --background --python film.py -- cartella modelli      -> film.blend (poi modelli.py)"""
import sys, os, base64
A_ = sys.argv[sys.argv.index('--') + 1:]; W, COSA = A_[0], A_[1]; FW, FH, COL, NF = 480, 204, 6, 72
import bpy, numpy as np
if COSA == 'foglio':
    R = -(-NF // COL); D = np.zeros((R * FH, COL * FW), np.float32)
    for i in range(NF):
        im = bpy.data.images.load(f'{W}/f/{i:03d}.png'); im.colorspace_settings.name = 'Non-Color'; q = np.empty(FW * FH * 4, np.float32); im.pixels.foreach_get(q); q = q.reshape(FH, FW, 4)[..., :3] @ np.array((.30, .59, .11), np.float32); bpy.data.images.remove(im)
        q = np.clip((q - .02) * 1.12, 0, 1); q = q * q * (3 - 2 * q) * .45 + q * .55; r = R - 1 - i // COL; D[r * FH:(r + 1) * FH, (i % COL) * FW:(i % COL + 1) * FW] = q # un po' di contrasto
    P = np.ones((R * FH, COL * FW, 4), np.float32); P[..., :3] = D[..., None]; o = bpy.data.images.new('f', COL * FW, R * FH, alpha=False); o.colorspace_settings.name = 'Non-Color'; o.pixels.foreach_set(P.ravel()); o.file_format = 'WEBP'; o.filepath_raw = W + '/foglio.webp'
    sc = bpy.context.scene; o.save(filepath=W + '/foglio.webp', quality=62); b = open(W + '/foglio.webp', 'rb').read()
    open(W + '/js/film_giallo.js', 'w', encoding='utf-8', newline='\n').write(f'// "La piuma nera", the mystery film projected on the houses of the Jazz course: {NF} pictures on one sheet, black and white (art/blender/film.py)\nexport default {{ w: {FW}, h: {FH}, col: {COL}, n: {NF}, src: "data:image/webp;base64,{base64.b64encode(b).decode()}" }};\n'); print('RISULTATO foglio', len(b) // 1024, 'KB'); sys.stdout.flush(); os._exit(0)
O_ = open(W + '/origini.py', encoding='utf-8').read(); exec(O_[:O_.index("# ================= I MICROBI")]); import bmesh
Q_ = open(W + '/pasta.py', encoding='utf-8').read(); exec(Q_[:Q_.index("# ================= IL RIGATONE")])
pi = math.pi; dopo = lambda k: list(CO.objects)[k:]; G = random.Random(5); H = lambda h: np.array(lin(h)); palla_ = palla; T_, R_ = Matrix.Translation, Matrix.Rotation
def palla(p, r, m, n=16): return palla_(p, r if hasattr(r, '__len__') else (r, r, r), m, n)
def gira(p, ax, a): return T_(p) @ R_(a, 4, ax) @ T_(-V(p))
FNT = lambda f: bpy.data.fonts.load('C:/Windows/Fonts/' + f)
def testo(t, p, h, m, rot=(pi / 2, 0, 0), sp=.05, f='georgiab.ttf', bev=.0):
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = t; cu.size = h; cu.extrude = sp; cu.bevel_depth = bev; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.font = FNT(f); cu.materials.append(m); o = bpy.data.objects.new('t', cu); o.location = p; o.rotation_euler = rot; CO.objects.link(o); return o
nero2 = mat('stoffa_n', (.025, .025, .03), .8); grigio = mat('n_piuma', (.40, .41, .45), .75); panno = mat('panno', (.42, .36, .27), .9); feltro = mat('feltro', (.13, .12, .11), .9); nastro = mat('nastro', (.02, .02, .02), .6); perla = mat('perla', (.92, .90, .86), .25, 0, .6); lucido = mat('lucido', (.012, .012, .014), .10, 0, .9)

if COSA == 'modelli':
    def nuova(n, tri=99999): global CO; CO = bpy.data.collections.new('modello_jazz_' + n); CO['triangoli'] = tri; sc.collection.children.link(CO); TUTTE.append(CO)
    def segna(L, n): [o.__setitem__('pezzo', n) for o in L]
    crema, bordo, ottone2 = mat('f_crema', tuple(H('#efe2c4')), .35, 0, .6), mat('f_bordo', tuple(H('#7a1f2b')), .30, 0, .8), mat('f_ottone', (.80, .56, .22), .25, 1); ferro = mat('f_ferro', (.05, .055, .06), .45, .6); gomma = mat('f_gomma', (.02, .02, .022), .9); luce = mat('f_luce', (1, .86, .55), .4, em=5); rossa = mat('f_rossa', (1, .10, .05), .4, em=3); acciaio = mat('f_acciaio', (.55, .57, .60), .3, 1); vetro = mat('f_vetro', (.05, .08, .10), .08, 0, 1)
    # ---------- il furgoncino del cinema: il muso guarda -Y, da dietro si legge l'insegna ----------
    def operatore(c): # berretto e gilet
        disco((0, -.02, 1.90), .30, .10, bordo, 'z', 22); disco((0, -.24, 1.87), .22, .03, bordo, 'z', 18); tubo([(0, 0, .72), (0, 0, 1.22)], [.44, .40], bordo, 20); [piega(o, 'X', -34, (0, .06, 1.88)) for o in c]
    calopsita('proiettore', grigio, chiaro, operatore); CO['triangoli'] = 9000; bpy.context.view_layer.update(); M_ = T_((1.55, .75, 2.36)) @ R_(-.9, 4, 'Z') @ Matrix.Scale(1.12, 4)
    for o in CO.objects: o.matrix_world = M_ @ o.matrix_world
    fondi([box(-1.25, 1.25, -3.1, 2.3, .55, 2.15, bordo, .35), box(-1.18, 1.18, -2.2, -.6, 1.9, 2.9, bordo, .35)], .12, None, 4, bordo, 4) if False else None
    box(-1.25, 1.25, -1.0, 2.6, .60, 2.30, bordo, .22); box(-1.28, 1.28, -1.02, 2.64, 1.36, 1.56, crema, .03); box(-1.18, 1.18, -2.55, -.9, .60, 2.75, bordo, .42); box(-1.10, 1.10, -3.15, -2.2, .60, 1.55, bordo, .32); box(-.98, .98, -2.60, -2.30, 1.75, 2.50, vetro, .10); [box(s * 1.17 - .03, s * 1.17 + .03, -2.25, -1.15, 1.75, 2.48, vetro, .08) for s in (-1, 1)]
    box(-1.32, 1.32, -.95, 2.75, 2.28, 2.40, crema, .04)
    for x, y in ((-1.12, -2.15), (1.12, -2.15), (-1.12, 1.65), (1.12, 1.65)): disco((x, y, .50), .50, .30, gomma, 'x', 26); disco((x + (.17 if x > 0 else -.17), y, .50), .27, .04, crema, 'x', 20); disco((x + (.20 if x > 0 else -.20), y, .50), .10, .04, ottone2, 'x', 14)
    [palla((s * .72, -3.16, 1.08), (.20, .08, .20), luce, 14) for s in (-1, 1)]; [box(s * 1.02 - .10, s * 1.02 + .10, 2.60, 2.66, .92, 1.16, rossa, .02) for s in (-1, 1)]; tubo([(-1.2, 2.72, .66), (1.2, 2.72, .66)], .075, acciaio, 8); tubo([(-1.1, -3.24, .66), (1.1, -3.24, .66)], .075, acciaio, 8)
    testo('CINEMA', (0, 2.67, 1.96), .50, crema, (pi / 2, 0, pi), .02); testo('PIUMINI', (0, 2.67, 1.16), .34, bordo, (pi / 2, 0, pi), .02); [testo('CINEMA PIUMINI', (s * 1.30, .85, 1.46), .30, bordo, (pi / 2, 0, s * pi / 2), .01) for s in (-1, 1)]
    for o in list(CO.objects):
        if o.type == 'FONT': bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); q = bpy.data.objects.new('scritta', me); q.matrix_world = o.matrix_world.copy(); CO.objects.link(q); bpy.data.objects.remove(o)
    # il proiettore: cavalletto, corpo, camino della lampada, obiettivo, le due bobine girate verso chi arriva
    [tubo([(x, y, 2.4), (x * .45, y * .3 + .1, 3.25)], .055, ferro, 7) for x, y in ((-.7, -.6), (.7, -.6), (-.7, 1.1), (.7, 1.1))]; box(-.46, .46, -.95, .95, 3.2, 4.45, ferro, .10); box(-.50, .50, -.70, .70, 3.45, 4.20, crema, .06); disco((0, 1.12, 3.85), .40, .60, ferro, 'y', 22); [disco((0, .95 + i * .11, 3.85), .46, .04, acciaio, 'y', 22) for i in range(4)]; tubo([(0, 1.05, 4.2), (0, 1.05, 4.75)], [.15, .15], ferro, 12); disco((0, 1.05, 4.86), .25, .08, ferro, 'z', 16)
    disco((0, -1.20, 3.85), .27, .55, ottone2, 'y', 24); disco((0, -1.52, 3.85), .33, .16, ottone2, 'y', 24); disco((0, -1.60, 3.85), .27, .03, luce, 'y', 24)
    ax = V((.64, .77, 0)).normalized(); RA = V((0, 0, 1)).rotation_difference(ax).to_matrix().to_4x4()
    for n, c in (('bobina_a', (0, -.55, 5.35)), ('bobina_b', (0, .75, 5.75))):
        tubo([(0, c[1] * .55, 4.4), c], .07, ferro, 8); k = len(CO.objects); disco((0, 0, 0), .30, .26, ottone2, 'z', 18); disco((0, 0, 0), .78, .16, lucido, 'z', 30)
        for z in (-.12, .12): tubo([(.98 * cos(a), .98 * sin(a), z) for a in [i / 36 * TAU for i in range(36)]], .045, acciaio, 6, True); [tubo([(.22 * cos(a), .22 * sin(a), z), (.97 * cos(a), .97 * sin(a), z)], .055, acciaio, 5) for a in [i / 5 * TAU for i in range(5)]]
        L = dopo(k); [o.data.transform(T_(c) @ RA) for o in L]; perno(n, c, L)
    tubo(curva([(.45, -1.35, 5.1), (.35, -1.0, 4.6), (.1, -.7, 4.4)], 4), .02, lucido, 5); k = len(CO.objects); tubo([(.52, .2, 3.8), (.86, .2, 3.8)], .045, acciaio, 7); tubo([(.86, .2, 3.8), (.86, .2, 3.42)], .045, acciaio, 7); disco((.98, .2, 3.42), .06, .22, bordo, 'x', 10); perno('manovella', (.6, .2, 3.8), dopo(k))
    # ---------- il metronomo gigante, alto otto metri: sta in mezzo alla strada, l'asta batte il tempo ----------
    legno2 = pitt('noce', .42, .55); venat = lambda p, n, c: H('#7a4522') * (.72 + .55 * (.5 + .5 * noise.noise(V((p.x * 2.2, p.y * 2.2, p.z * .35)))) + .16 * noise.noise(V((p.x * 9, p.y * 9, p.z * 1.1))))
    nuova('metronomo', 5200); prof = [(0, 2.05), (.35, 2.05), (.45, 1.85), (2.6, 1.50), (5.2, 1.05), (7.4, .66), (7.6, .74), (7.9, .74)]; P = np.array([[(s0 * w, s1 * w, z) for s0, s1 in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for z, w in prof]); P = P.reshape(-1, 3)
    vv, ff = [], []
    def lastrina(a, b, c, d, n=10): # un pannello a scacchi, per avere le vene del legno punto per punto
        i0 = len(vv); [vv.append(tuple((V(a) * (1 - u) + V(b) * u) * (1 - v) + (V(d) * (1 - u) + V(c) * u) * v)) for v in np.linspace(0, 1, n + 1) for u in np.linspace(0, 1, 7)]; [ff.append((i0 + j * 7 + i, i0 + j * 7 + i + 1, i0 + j * 7 + i + 8, i0 + j * 7 + i + 7)) for j in range(n) for i in range(6)]
    for j in range(len(prof) - 1):
        for e in range(4): a, b = P[j * 4 + e], P[j * 4 + (e + 1) % 4]; c, d = P[j * 4 + 4 + (e + 1) % 4], P[j * 4 + 4 + e]; lastrina(a, b, c, d, 3 if j in (0, 1, 5, 6) else 8)
    lastrina(*[P[-4 + e] for e in range(4)], 3); C = np.array([venat(V(p), None, None) for p in vv]); maglia(np.array(vv), np.array(ff), C, legno2, False); palla((0, 0, 8.15), (.26, .26, .30), ottone2, 14)
    # davanti (verso chi arriva, -Y): la finestra scura con la scala, l'asta con il peso
    z0, z1 = 1.5, 6.7; w = lambda z: (1.72 + (1.05 - 1.72) * (z - .9) / 4.3) * .72; y = lambda z: -(1.85 + (.66 - 1.85) * (z - .45) / 6.95) - .03
    sagoma([(-w(z0), 0), (w(z0), 0), (w(z1), z1 - z0), (-w(z1), z1 - z0)], -.02, .02, mat('m_fondo', tuple(H('#f3e7c8')), .6), .01).data.transform(T_((0, y(z0), z0)) @ R_(-math.atan2(y(z1) - y(z0), z1 - z0), 4, 'X'))
    [box(-w(z) * (.9 if i % 2 == 0 else .5), w(z) * (.9 if i % 2 == 0 else .5), y(z) - .06, y(z) - .02, z - .025, z + .025, nero2, 0) for i, z in enumerate(np.linspace(z0 + .4, z1 - .3, 15))]
    k = len(CO.objects); tubo([(0, y(1.7) - .28, 1.7), (0, y(1.7) - .28, 9.6)], .085, ottone2, 10); q = y(1.7) - .28; sagoma([(-.62, -.45), (.62, -.45), (.42, .45), (-.42, .45)], q - .16, q + .16, ottone2, .05).data.transform(T_((0, 0, 6.4))); palla((0, q, 9.75), .22, bordo, 14); perno('asta', (0, q, 1.7), dopo(k)); disco((0, q + .12, 1.7), .20, .35, ottone2, 'y', 16)
    [palla((x, yy, .10), (.24, .24, .16), ottone2, 12) for x in (-1.75, 1.75) for yy in (-1.75, 1.75)]; disco((2.0, 0, 1.6), .10, .7, ottone2, 'x', 10); box(2.2, 2.36, -.35, .35, 1.45, 1.75, ottone2, .05)
    bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/film.blend', compress=True); print('RISULTATO modelli', len(TUTTE)); sys.stdout.flush(); os._exit(0)

# ================= IL FILM =================
class Attore:
    def __init__(s, id, corpo, ventre, vest):
        s.cr = []; calopsita(id, corpo, ventre, lambda c: (s.cr.extend(c), vest(c))); bpy.context.view_layer.update(); s.L = []; s.C = CO
        for o in CO.objects:
            if o.type != 'MESH': continue
            c = o.matrix_world @ (sum((V(q) for q in o.bound_box), V((0, 0, 0))) / 8); s.L.append((o, o.matrix_world.copy(), o.get('pezzo') or ('cresta' if o in s.cr else 'testa' if c.z > 1.46 else 'corpo')))
    def posa(s, p, g=0, k=1, ali=(-62, -62), testa=(0, 0, 0), cresta=0, passo=0): # gradi; ali: destra (-x), sinistra (+x); testa: giu', di lato, gira
        M = T_(p) @ R_(math.radians(g), 4, 'Z') @ Matrix.Scale(k, 4); t = T_((0, 0, 1.38)) @ R_(math.radians(testa[2]), 4, 'Z') @ R_(math.radians(testa[1]), 4, 'Y') @ R_(math.radians(testa[0]), 4, 'X') @ T_((0, 0, -1.38))
        Q = dict(corpo=M, testa=M @ t, cresta=M @ t @ gira((0, .06, 1.88), 'X', math.radians(cresta)), ala_d=M @ gira((-.34, 0, 1.24), 'Y', math.radians(ali[0])), ala_s=M @ gira((.34, 0, 1.24), 'Y', -math.radians(ali[1])), gamba_d=M @ gira((-.15, 0, .58), 'X', passo), gamba_s=M @ gira((.15, 0, .58), 'X', -passo))
        for o, B, n in s.L: o.matrix_world = Q[n] @ B
def scena(n, x): global CO; CO = bpy.data.collections.new('scena_' + n); sc.collection.children.link(CO); SC[n] = [CO]; return V((x, 0, 0))
SC = {}; LUCI = {}
def lampada(n, tipo, p, a, e, r=.1, ang=60, dim=1): l = bpy.data.lights.new('l', tipo); l.energy = e; o = bpy.data.objects.new('l', l); CO.objects.link(o); o.location = p; o.rotation_euler = (V(a) - V(p)).to_track_quat('-Z', 'Y').to_euler(); LUCI[n] = l; l.color = (1, 1, 1); (setattr(l, 'spot_size', math.radians(ang)), setattr(l, 'spot_blend', .25), setattr(l, 'shadow_soft_size', r)) if tipo == 'SPOT' else setattr(l, 'size', dim) if tipo == 'AREA' else setattr(l, 'angle', .02) if tipo == 'SUN' else setattr(l, 'shadow_soft_size', r); return o
def piuma(m, L=1.5): # una penna: il fusto e le barbe, con due strappi
    k = len(CO.objects); n = 34; P = []
    for i in range(n + 1): t = i / n; P.append((-.17 * L * math.sin(pi * min(1, t * 1.02)) ** .7 * (1 if i not in (12, 13, 23) else .45), t * L))
    for i in range(n, -1, -1): t = i / n; P.append((.12 * L * math.sin(pi * min(1, t * 1.02)) ** .7 * (1 if i not in (8, 19) else .5), t * L))
    a = sagoma(P, -.012, .012, m, 0); b = tubo([(0, 0, -.35 * L), (.01, 0, .4 * L), (-.02, 0, .98 * L)], [.022, .018, .006], mat('fusto', (.5, .5, .5), .5), 6); return [a, b]
bianca, carta, mezzo, buio = mat('emi_b', (1, 1, 1), .5, em=1.0), mat('emi_c', (.62, .62, .62), .5, em=.62), mat('emi_m', (.30, .30, .30), .5, em=.30), mat('emi_n', (.0, .0, .0), 1)
# la coda della pellicola: 3, 2, 1
xA = scena('A', 0); box(-6, 6, .5, .52, -3, 3, carta, 0); [tubo([(r * cos(a), 0, r * sin(a)) for a in [i / 64 * TAU for i in range(64)]], .025, buio, 5, True) for r in (1.02, 1.16)]; box(-4, 4, -.01, .0, -.012, .012, buio, 0); box(-.012, .012, -.01, .0, -2, 2, buio, 0); NUM = [testo(t, (0, -.2, .0), 1.5, buio, f='georgiab.ttf', sp=.01) for t in '321']; lanc = box(-.02, .02, -.12, -.10, 0, 3.2, buio, 0); fetta = sagoma([(0, 0)] + [(4 * sin(a), 4 * cos(a)) for a in np.linspace(0, pi / 2, 9)], .1, .12, mezzo, 0)
# il titolo
xB = scena('B', 100); box(94, 106, 1.2, 1.3, -4, 4, mat('muro_t', (.80, .80, .80), .9), 0); gesso = mat('gesso', (.95, .95, .95), .5); inch = mat('inchiostro', (.004, .004, .004), .6); T1 = testo('LA PIUMA NERA', (100, .9, .20), .98, inch, sp=.10, bev=.012, f='georgiaz.ttf'); T2 = testo('un giallo con le ali', (100, .9, -.86), .52, inch, sp=.03, f='georgiai.ttf'); lampada('B1', 'SPOT', (99.2, -9, 1.2), (100.0, 1, -.1), 1500, .3, 44); PB = piuma(lucido, 2.0)
# il corridoio: l'ispettore e la sua ombra, le righe della persiana
def ispettore(c):
    tubo([(0, 0, .36), (0, 0, .62), (0, 0, .95), (0, 0, 1.28)], [.56, .50, .43, .35], panno, 26); tubo([(0, 0, .86), (0, 0, .98)], [.47, .455], feltro, 26); [sagoma([(0, 1.18), (s * .10, 1.20), (s * .36, 1.52), (s * .22, 1.50)][::s], -.36, -.30, panno, .02) for s in (-1, 1)]; [palla((.12, -.47, z), .03, feltro, 8) for z in (.72, 1.08)]
    disco((0, -.04, 1.90), .50, .035, feltro, 'z', 32); tubo([(0, -.02, 1.90), (0, -.01, 2.08), (0, 0, 2.20)], [.30, .285, .22], feltro, 26); disco((0, -.02, 1.955), .308, .08, nastro, 'z', 28); [piega(o, 'X', -30, (0, .06, 1.88)) for o in c]; [setattr(o, 'location', (0, .10, .02)) for o in c]
xC = scena('C', 200); muro = mat('muro_c', (.46, .46, .46), .85); box(188, 212, 2.4, 2.5, -.2, 6, muro, 0); box(188, 212, 2.30, 2.42, 0, 1.10, mat('boiserie', (.10, .10, .10), .5), 0); box(188, 212, 2.26, 2.40, 1.08, 1.18, mat('listello', (.18, .18, .18), .4), 0)
for i in range(-10, 11): box(200 + i * 1.15 - .42, 200 + i * 1.15 + .42, 2.26, 2.32, .22, .92, mat('pannello', (.15, .15, .15), .45), .03)
for i in range(-9, 10):
    for j in range(9): box(200 + i * 1.1, 200 + i * 1.1 + 1.1, -7.5 + j * 1.1, -6.4 + j * 1.1, -.05, 0, mat('scacco' + str((i + j) % 2), (.55, .55, .55) if (i + j) % 2 else (.04, .04, .04), .25), 0)
box(197.1, 198.7, 2.24, 2.36, 2.0, 3.9, mat('cornice', (.30, .30, .30), .35), .04); box(197.25, 198.55, 2.21, 2.26, 2.15, 3.75, nero2, 0); palla((197.9, 2.22, 2.75), (.36, .03, .46), grigio, 20); palla((197.9, 2.20, 3.12), (.21, .03, .21), chiaro, 18); [palla((197.9 + s * .10, 2.17, 3.16), .035, nero2, 8) for s in (-1, 1)]; [tubo([(197.9, 2.18, 3.3), (197.92 + i * .06, 2.18, 3.58)], .02, chiaro, 5) for i in range(3)]
lampada('C1', 'SPOT', (195.2, -8.6, 1.0), (200.6, 2, 1.9), 5200, .02, 50); lampada('C2', 'AREA', (204, -6, 5), (200, 0, 1), 60, dim=4); lampada('C3', 'SUN', (190, -8, 8), (200, 2, 1), 0)
for z in np.arange(.2, 3.8, .24): o = box(194.5, 200.5, -5.2, -5.17, z, z + .085, nero2, 0); o.data.transform(gira((197, -5.2, z), 'Z', -.5)); o.visible_camera = False # la persiana: si vede solo la sua ombra
isp = Attore('ispettore', grigio, chiaro, ispettore); lente = []; k = len(CO.objects); tubo([(.26 * cos(a), 0, .26 * sin(a)) for a in [i / 30 * TAU for i in range(30)]], .034, ottone, 8, True); tubo([(0, 0, -.26), (0, 0, -.75)], [.035, .05], legno, 9); lente = dopo(k)
# il primo piano: l'occhio dentro la lente
xD = scena('D', 300); box(290, 310, 3.0, 3.1, -1, 5, mat('muro_d', (.10, .10, .10), .9), 0); isp2 = Attore('ispettore2', grigio, chiaro, ispettore); CO = SC['D'][0]
LX, LZ = 300 - .16, 1.70; tubo([(LX + .235 * cos(a), -.62, LZ + .235 * sin(a)) for a in [i / 40 * TAU for i in range(40)]], .026, ottone, 10, True); tubo([(LX - .02, -.62, LZ - .26), (LX - .16, -.62, LZ - .72)], [.03, .045], legno, 10); disco((LX, -.60, LZ), .228, .01, chiaro, 'y', 40); iride = palla((LX, -.60, LZ), (.168, .05, .175), mat('iride', (.10, .075, .06), .15, 0, 1), 34); pupilla = palla((LX, -.635, LZ), (.105, .03, .11), lucido, 28); lume = palla((LX - .055, -.672, LZ + .065), (.035, .012, .042), bianca, 14); lume2 = palla((LX + .05, -.668, LZ - .05), (.015, .010, .018), bianca, 10); chiuso = tubo(curva([(LX - .165, -.64, LZ + .03), (LX - .08, -.65, LZ - .045), (LX + .08, -.65, LZ - .045), (LX + .165, -.64, LZ + .03)], 6), .014, lucido, 7) # l'occhio chiuso
lampada('D1', 'SPOT', (298.2, -4, 3.2), (300, 0, 1.6), 420, .05, 40); lampada('D2', 'AREA', (302.4, -1.2, 1.4), (300, 0, 1.6), 22, dim=1); lampada('D3', 'SUN', (296, -6, 6), (300, 0, 1.6), 0)
# i sospettati
def maggiordomo(c): [sagoma([(0, 1.30), (s * .17, 1.39), (s * .17, 1.21)][::s], -.375, -.325, nero2, .01) for s in (-1, 1)]; palla((0, -.36, 1.30), (.04, .035, .04), nero2, 10); [palla((0, -.405, z), .022, nero2, 8) for z in (1.12, .98, .84)]; [piega(o, 'X', -20, (0, .06, 1.88)) for o in c]
def contessa(c): [palla(((.30 - .02 * j) * sin(a), -(.33 + .03 * j) * cos(a) + .02, 1.33 - .10 * j - .07 * cos(a)), .030, perla, 8) for j in range(3) for a in [i / 20 * TAU for i in range(20)]]; disco((.05, -.04, 1.93), .36, .03, nero2, 'z', 26); tubo([(.05, -.02, 1.93), (.05, 0, 2.05)], [.22, .17], nero2, 20); [palla((s * .30, -.10, 1.42), .035, perla, 8) for s in (-1, 1)]; [piega(o, 'X', -24, (0, .06, 1.88)) for o in c]
def cuoco(c): tubo([(0, .0, 1.86), (0, .0, 2.12)], [.27, .285], gesso, 24); [palla((.17 * cos(a), .17 * sin(a), 2.24), (.17, .17, .16), gesso, 14) for a in [i / 6 * TAU for i in range(6)]]; palla((0, 0, 2.32), (.20, .20, .14), gesso, 14); tubo([(0, 0, .55), (0, 0, 1.15)], [.46, .425], gesso, 26); [sagoma([(0, 1.26), (s * .15, 1.18), (s * .10, 1.34)][::s], -.37, -.33, panno, .01) for s in (-1, 1)]; [piega(o, 'X', -30, (0, .06, 1.88)) for o in c]; [setattr(o, 'location', (0, -.20, .0)) for o in c]
xE = scena('E', 400); [tubo([(400 + i * .42, 2.0 + .16 * sin(i * 1.7), -.2), (400 + i * .42, 2.0 + .16 * sin(i * 1.7), 5)], .25, mat('tenda' + str(i % 2), (.16, .16, .16) if i % 2 else (.10, .10, .10), .8), 12) for i in range(-16, 17)]; box(390, 410, -8, 3, -.1, 0, mat('pav_e', (.06, .06, .06), .25), 0)
SOS = [Attore('maggiordomo', nero2, bianco, maggiordomo), Attore('contessa', chiaro, bianco, contessa), Attore('cuoco', grigio, chiaro, cuoco)]; CO = SC['E'][0]; box(399.0, 401.0, -1.75, -.95, .60, .68, legno, .03); box(399.9, 400.1, -1.4, -1.3, 0, .6, legno, 0); disco((400, -1.35, .70), .42, .04, mat('vassoio', (.8, .8, .8), .15, 1), 'z', 36); PE = piuma(lucido, .62)
lampada('E1', 'SPOT', (397.5, -6.5, 4.6), (400, 0, 1.2), 1500, .08, 42); lampada('E2', 'AREA', (403.5, -3, 3), (400, 0, 1.2), 70, dim=2); lampada('E3', 'SUN', (395, -9, 5), (400, 0, 1), 0)
# fine?
xF = scena('F', 500); box(494, 506, 1.2, 1.3, -4, 4, mat('muro_f', (.80, .80, .80), .9), 0); FI = testo('FINE', (499.4, .9, 0), 1.6, inch, sp=.12, bev=.012, f='georgiaz.ttf'); PU = testo('?', (502.25, .8, .05), 2.1, inch, sp=.12, bev=.012, f='georgiaz.ttf'); lampada('F1', 'SPOT', (499.4, -9, 1.2), (500.2, 1, 0), 1500, .3, 44); PF = piuma(lucido, 1.7)
for n, L in (('C', [isp]), ('D', [isp2]), ('E', SOS)): SC[n] += [a.C for a in L]
CO = sc.collection; ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); CO.objects.link(ca); sc.camera = ca; wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (.02, .02, .02, 1)
def guarda(p, a, l): ca.data.lens = l; ca.location = p; ca.rotation_euler = (V(a) - V(p)).to_track_quat('-Z', 'Y').to_euler()
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 28; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3; sc.render.threads_mode = 'FIXED'; sc.render.threads = 5; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x, sc.render.resolution_y = FW, FH; sc.render.resolution_percentage = 100; sc.render.use_persistent_data = True; sc.render.image_settings.color_mode = 'RGB'
def metti(L, M): [setattr(o, 'matrix_world', M) for o in L]
SS = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (x - a) / (b - a))))
FR = [int(q) for q in A_[2].split(',')] if len(A_) == 3 else range(int(A_[2]), int(A_[3])) if len(A_) > 3 else range(NF) # una lista, un tratto, o tutto
for i in FR:
    n = 'A' if i < 9 else 'B' if i < 23 else 'C' if i < 39 else 'D' if i < 51 else 'E' if i < 63 else 'F'
    for k, L in SC.items():
        for c in L: c.hide_render = k != n
    if n == 'A': j = i // 3; [setattr(o, 'hide_render', q != j) for q, o in enumerate(NUM)]; g = (i % 3 + .5) / 3 * TAU; lanc.matrix_world = R_(g, 4, 'Y'); fetta.matrix_world = R_(g - pi / 2, 4, 'Y'); guarda((0, -8, 0), (0, 0, 0), 36 * 8 / 6.2)
    if n == 'B': t = (i - 9) / 13; metti(PB, T_((103.6 - 2.6 * t + .5 * sin(t * 7), -.75, 2.5 - 4.4 * t)) @ R_(.9 * sin(t * 7) + .7, 4, 'Y') @ R_(.5 + t * .8, 4, 'Z')); guarda((100, -9.6 + .7 * t, -.1), (100, 0, -.12), 48)
    if n == 'C': t = (i - 23) / 15; x = 203.6 - 3.3 * SS(0, .8, t); f = min(1, t / .8) * 3.2; g = -28 + 12 * SS(.7, 1, t); isp.posa((x, .1, .05 * abs(sin(f * pi))), g, 1.18, (-66, 6 + 26 * SS(.45, .85, t)), (4, 4 * sin(f * pi), -10 * SS(.7, 1, t)), 0, .55 * sin(f * pi) * (1 - SS(.75, .85, t))); a = isp.L[0][0]; M = T_((x, .1, 0)) @ R_(math.radians(g), 4, 'Z') @ Matrix.Scale(1.18, 4); metti(lente, M @ gira((.34, 0, 1.24), 'Y', -math.radians(6 + 26 * SS(.45, .85, t))) @ T_((1.06, -.12, 1.52))); b = i in (31, 32, 34); LUCI['C3'].energy = 7 if b else 0; guarda((199.9, -8.3 + .5 * t, 1.75), (199.9, 2, 1.85), 34)
    if n == 'D':
        t = (i - 39) / 11; isp2.posa((300, 0, 0), 9, 1, (-60, -60), (0, 0, 0), 38 * SS(.70, .95, t)); c = 1 if i in (44, 45) else .5 if i in (43, 46) else 0; z = 1 + .13 * SS(.75, .95, t)
        chiuso.hide_render = c < 1; [setattr(o, 'hide_render', c == 1) for o in (iride, pupilla, lume, lume2)]; h = .34 if c == .5 else 1
        dx = .035 * sin(t * 5); [setattr(o, 'matrix_world', T_(((dx if o is not iride else 0) + (1 - z) * LX, 0, (1 - z * h) * LZ)) @ Matrix.Diagonal((z, 1, z * h, 1))) for o in (iride, pupilla, lume, lume2)]; LUCI['D3'].energy = 5 if i in (47, 49) else 0; guarda((300.02, -2.55 + .25 * t, 1.70), (300.02, 0, 1.66), 52)
    if n == 'E':
        t = (i - 51) / 11; u = SS(.10, .34, t); tr = .05 * sin(i * 2.6) * u
        for j, (a, x) in enumerate(zip(SOS, (398.62, 400, 401.38))): a.posa((x + tr * (1, -1, 1)[j], .1 * abs(j - 1), .10 * u * (1 - SS(.34, .6, t))), (14, 0, -14)[j], 1, (-62 + (112 + 12 * sin(i * 1.9 + j)) * u, -62 + (112 + 12 * sin(i * 1.9 + j + 1)) * u), (-9 * u, (6, 0, -6)[j] * u, 0), (34, 40, 26)[j] * u)
        metti(PE, T_((400.14, -1.42, .75)) @ R_(-1.45, 4, 'X') @ R_(.5, 4, 'Y')); LUCI['E3'].energy = 6 if i in (52, 53, 55) else 0; guarda((400, -6.4 + .9 * SS(.05, .3, t), 1.55), (400, 0, 1.36), 44)
    if n == 'F': t = (i - 63) / 8; PU.hide_render = i < 66; PU.matrix_world = T_((502.25, .8, .05)) @ R_(pi / 2, 4, 'X') @ Matrix.Scale(1.45 - .45 * SS(.35, .55, t), 4); metti(PF, T_((497.4 + 1.1 * t, -.8, 2.0 - 2.7 * t)) @ R_(-.8 - .5 * sin(t * 6), 4, 'Y') @ R_(.4 + .5 * t, 4, 'Z')); guarda((500.2, -9.2, -.05), (500.2, 0, -.05), 48)
    sc.render.filepath = f'{W}/f/{i:03d}.png'; bpy.ops.render.render(write_still=True)
print('RISULTATO film', len(FR)); sys.stdout.flush(); os._exit(0)
