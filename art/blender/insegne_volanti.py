"""Pista Jazz: le facce delle insegne che volano sopra la strada. Otto locali inventati: musica e calopsite. Foglio 2 x 4, ogni insegna 8,5 x 2,64.
blender --background --python insegne_volanti.py -- cartella locandine_jazz.py [quale: 4 = JAZZ IN VOLO, l'unica che vola nel gioco]"""
import bpy, math, sys, os
A = sys.argv[sys.argv.index('--') + 1:]; W = A[0]; src = open(A[1], encoding='utf-8').read(); src = src[:src.index('# 1. tre ballerine')].replace("W = sys.argv[sys.argv.index('--') + 1]", 'W = W'); exec(src, globals())
LX, LZ = 8.5, 2.64; SOLA = int(A[2]) if len(A) > 2 else None
def ritaglia(P): # ogni insegna nel suo rettangolo
    for k, lim, s in ((0, 0, 1), (0, LX, -1), (1, 0, 1), (1, LZ, -1)):
        o = []; d = lambda p: s * (p[k] - lim)
        for i, p in enumerate(P):
            q = P[i - 1]; a, b = d(q), d(p)
            if (a >= 0) != (b >= 0): f = a / (a - b); o.append((q[0] + (p[0] - q[0]) * f, q[1] + (p[1] - q[1]) * f))
            if b >= 0: o.append(p)
        P = o
        if not P: break
    return P
def neon(t, x, z, h, c, largo, em=3.2, f=DECO):
    k = 'n_%.2f_%.2f_%.2f_%.1f' % (*c, em); o = scritta(t, x, z, h, mat(k, tuple(.35 + .65 * v for v in c), em=em), largo, f, -1.1); o.data.extrude = .02
    a = scritta(t, x, z, h, mat(k + 'a', c, em=1.1), largo, f, -.72); a.data.offset = h * .035; a.data.extrude = .10; a.scale = o.scale
    b = scritta(t, x + .05, z - .06, h, mat('ombra', (.004, .003, .008), .9), largo, f, -.30); b.data.offset = h * .055; b.scale = o.scale; return o
def cornice(c1, c2, em=1.6):
    for g, m, y in ((.0, c1, .3), (.13, c2, .1)):
        P = [(g, g), (LX - g, g), (LX - g, LZ - g), (g, LZ - g)]
        for i in range(4): (x0, z0), (x1, z1) = P[i], P[(i + 1) % 4]; w = .055; box(min(x0, x1) - w, max(x0, x1) + w, min(z0, z1) - w, max(z0, z1) + w, y - .4, m, .1)
def raggi_(x, z, m, n=26, r=9.):
    for i in range(n): a = i / n * math.tau; lastra([(x, z), (x + r * math.cos(a - .055), z + r * math.sin(a - .055)), (x + r * math.cos(a + .055), z + r * math.sin(a + .055))], .45, m, .02)
def tasti(x0, x1, z0, z1): # una tastiera in basso
    n = round((x1 - x0) / .30); w = (x1 - x0) / n
    for i in range(n): box(x0 + i * w + .012, x0 + (i + 1) * w - .012, z0, z1, -.35, bianco, .1)
    for i in range(n):
        if i % 7 not in (2, 6): box(x0 + (i + 1) * w - .08, x0 + (i + 1) * w + .08, z0 + (z1 - z0) * .40, z1, -.50, nero, .12)
def sax(x, z, s): # sassofono in tubo d'oro
    P = [(-.55, 1.55), (-.30, 1.75), (-.08, 1.55), (.02, .9), (.10, .10), (.28, -.22), (.58, -.10), (.68, .35)]
    for i in range(len(P) - 1): tubo([(x + P[i][0] * s, z + P[i][1] * s), (x + (P[i][0] + P[i + 1][0]) / 2 * s, z + (P[i][1] + P[i + 1][1]) / 2 * s), (x + P[i + 1][0] * s, z + P[i + 1][1] * s)], (.035 + .022 * i) * s, -.95, oro)
    palla(x + .72 * s, z + .52 * s, .27 * s, -.95, oro, 1.15, .75); [palla(x + (.02 + .02 * i) * s, z + (1.05 - .22 * i) * s, .055 * s, -1.25, bianco) for i in range(4)]
rosso, blu, verde, viola, notte_ = (1, .10, .07), (.10, .42, 1), (.10, 1, .42), (.62, .22, 1), (1, .62, .16); rosa = (1, .16, .46); F = lambda n, c: mat(n, c, .7)
I = [('CIP & BLUES', "dal tramonto all'alba", (.014, .032, .110), blu, notte_), ('LA CRESTA BLU', 'jazz club', (.014, .036, .125), notte_, rosa), ('SWING IN GABBIA', 'la porta è sempre aperta', (.010, .055, .042), verde, notte_), ('DO RE MI FA CIP', 'si suona con le ruote', (.050, .012, .012), notte_, rosa),
     ('JAZZ IN VOLO', 'solo posti in aria', (.012, .036, .125), notte_, rosso), ("BECCO D'ORO", 'swing e semi di girasole', (.075, .040, .004), notte_, rosso), ('TIP TAP TOP', 'scarpe che cantano', (.060, .005, .010), rosso, notte_), ('BIS! BIS!', 'gran finale', (.060, .005, .010), notte_, rosa)]
for i, (t, s, f, c1, c2) in enumerate(I):
    if SOLA not in (None, i): continue
    OX, OZ = (i % 2) * LX, (3 - i // 2) * LZ; globals().update(OX=OX, OZ=OZ); box(0, LX, 0, LZ, .6, F('f%d' % i, f)); raggi_(1.35 if i % 2 == 0 else LX - 1.35, 1.0, F('r%d' % i, tuple(min(1, v * 2.4 + .012) for v in f))); cornice(mat('cor1', (.98, .62, .16), em=.9), mat('c%d' % i, c2, em=2.2))
    sx = i % 2 == 0; xa = 1.28 if sx else LX - 1.28; xt = 5.05 if sx else LX - 5.05; calopsita(xa - (.05 if sx else -.05), .30, .80, 1 if sx else -1, crema if i % 3 else grigio, mat('pap%d' % (i % 3), [(.75, .04, .05), (.05, .25, .75), (.85, .50, .05)][i % 3]), i % 2 == 0, (.55, -.35) if i % 2 else (.2, .75), -.55)
    neon(t, xt, 1.62, 1.14, c1, 5.6); neon(s, xt, .66, .50, c2, 5.2, 2.4, CORSIVO)
    for k, (dx, dz, q) in enumerate(((-2.75, 2.12, .38), (2.75, .42, .34))): nota(xt + dx, dz, q, mat('no%d' % i, c2, em=2.0), -.8)
OX = OZ = 0; globals().update(OX=0, OZ=0); ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(ca); sc.camera = ca; ca.data.type = 'ORTHO'; ca.data.ortho_scale = LX * (2 if SOLA is None else 1); ca.location = (LX, -40, LZ * 2) if SOLA is None else ((SOLA % 2 + .5) * LX, -40, (3.5 - SOLA // 2) * LZ); ca.rotation_euler = (math.pi / 2, 0, 0); ca.data.clip_end = 100
s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 1.4; s.data.angle = .2; s.rotation_euler = (.85, -.4, 0); sc.collection.objects.link(s); wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[1].default_value = .35; wo.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 40; sc.cycles.adaptive_threshold = .04; sc.cycles.use_denoising = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 4; sc.view_settings.view_transform = 'Standard'
sc.render.resolution_x, sc.render.resolution_y = (2048, round(2048 * (LZ * 4) / (LX * 2))) if SOLA is None else (1024, 318); g = sc.render.image_settings; g.file_format = 'WEBP'; g.quality = 88; sc.render.filepath = W + '/insegne_volanti.webp'; bpy.ops.render.render(write_still=True); print('RISULTATO', sc.render.resolution_x, sc.render.resolution_y, os.path.getsize(W + '/insegne_volanti.webp') // 1024, 'KB')
g.file_format = 'PNG'; bpy.data.images['Render Result'].save_render(W + '/provino.png')
