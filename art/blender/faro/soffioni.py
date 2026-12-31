# The giant dandelions of the lighthouse course (game/soffioni.js): five little pictures on one sheet, foto/soffioni.webp
#   python soffioni.py [samples]        (needs bpy, numpy, cv2, pillow)
# 1 the seed from the side, 2 its little umbrella from above, 3 the rosette of leaves in the crack of the road, 4 a small one in flower, 5 a small one gone to seed
import bpy, math, random, sys, os
import numpy as np, cv2
from mathutils import Vector, Matrix
from PIL import Image
QUI = os.path.dirname(os.path.abspath(__file__)); FUORI = os.path.join(QUI, '..', '..', '..', 'game', 'foto', 'soffioni.webp'); CAMP = int(sys.argv[1]) if len(sys.argv) > 1 else 96
TMP = os.environ.get('TMPDIR', '/tmp'); C, S, PI = math.cos, math.sin, math.pi

def scena(w, h, larga, mira, da, luce=3.2, cielo=.55):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = CAMP; s.cycles.use_denoising = True
    s.render.film_transparent = True; s.render.resolution_x, s.render.resolution_y = w, h; s.view_settings.view_transform = 'Standard'; s.cycles.transparent_max_bounces = 32; s.cycles.max_bounces = 10; s.cycles.pixel_filter_type = 'BLACKMAN_HARRIS'
    c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); s.collection.objects.link(c); s.camera = c; c.data.type = 'ORTHO'; c.data.ortho_scale = larga; c.location = da
    d = Vector(mira) - Vector(da); c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    W = bpy.data.worlds.new('w'); s.world = W; W.use_nodes = True; W.node_tree.nodes['Background'].inputs[0].default_value = (.80, .84, 1, 1); W.node_tree.nodes['Background'].inputs[1].default_value = cielo
    L = bpy.data.objects.new('sole', bpy.data.lights.new('sole', 'SUN')); s.collection.objects.link(L); L.data.energy = luce; L.data.angle = .12; L.data.color = (1, .93, .82); L.rotation_euler = (math.radians(38), math.radians(24), 0); return s

def materia(nome, col, ruv=.6, passa=0., col2=None):
    m = bpy.data.materials.get(nome)
    if m: return m
    m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = ruv; b.inputs['Specular IOR Level'].default_value = .3
    if passa:
        tr = t.nodes.new('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value = (*(col2 or col), 1); mi = t.nodes.new('ShaderNodeMixShader'); mi.inputs[0].default_value = passa; o = t.nodes['Material Output']
        t.links.new(b.outputs[0], mi.inputs[1]); t.links.new(tr.outputs[0], mi.inputs[2]); t.links.new(mi.outputs[0], o.inputs[0])
    return m

def fili(L, mat, r=.004, seg=3): # many thin threads in one object: L = [(points, [radius of each])]
    cu = bpy.data.curves.new('fili', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = seg - 1; cu.use_fill_caps = True
    for P, ra in L:
        s = cu.splines.new('POLY'); s.points.add(len(P) - 1)
        for q, p, k in zip(s.points, P, ra): q.co = (*p, 1); q.radius = k
    o = bpy.data.objects.new('fili', cu); o.data.materials.append(mat); bpy.context.scene.collection.objects.link(o); return o

def tela(V, F, mat, liscia=True): # a mesh
    m = bpy.data.meshes.new('m'); m.from_pydata([tuple(v) for v in V], [], F); m.update(); o = bpy.data.objects.new('m', m); m.materials.append(mat); bpy.context.scene.collection.objects.link(o)
    for p in m.polygons: p.use_smooth = liscia
    return o

def scatta(nome): # premultiplied floats -> straight colours without dark borders
    s = bpy.context.scene; s.render.image_settings.file_format = 'OPEN_EXR'; s.render.image_settings.color_mode = 'RGBA'; s.render.image_settings.color_depth = '32'; p = os.path.join(TMP, nome + '.exr'); s.render.filepath = p; bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(p); w, h = im.size; a = np.array(im.pixels[:], np.float32).reshape(h, w, 4)[::-1].copy(); al = np.clip(a[..., 3], 0, 1); rgb = np.maximum(a[..., :3], 0)
    B, A = rgb.copy(), al.copy(); col = np.where(al[..., None] > .02, rgb / np.maximum(al[..., None], .02), 0); manca = np.clip(1 - al * 8, 0, 1)
    for k in (1.5, 3, 6, 12, 24, 60):
        b, q = cv2.GaussianBlur(B, (0, 0), k), cv2.GaussianBlur(A, (0, 0), k)[..., None]; f = b / np.maximum(q, 1e-4); ok = (np.clip(q * 60, 0, 1) if k < 60 else np.ones_like(q)); m = manca[..., None] * ok; col = col * (1 - m) + f * m; manca = manca * (1 - ok[..., 0])
    srgb = np.where(col <= .0031308, col * 12.92, 1.055 * np.power(np.clip(col, 1e-6, None), 1 / 2.4) - .055); return np.dstack([np.clip(srgb, 0, 1), al])

PELO = lambda: materia('pelo', (.93, .92, .90), .45, .45, (1, .98, .93)); GAMBO = lambda: materia('gambo', (.80, .76, .60), .5, .3); SEME = lambda: materia('seme', (.30, .20, .10), .7); VERDE = lambda: materia('verde', (.12, .26, .05), .45, .25, (.35, .60, .10)); ROSSO = lambda: materia('rossiccio', (.42, .30, .16), .45, .2)

def pappo(R, n, r, apre, alto=0., barbe=11, k=1.0): # the umbrella: n hairs from the centre, apre = how open; barbs along each
    L = []; B = []
    for i in range(n):
        a = i / n * 2 * PI + R.uniform(-.05, .05); q = apre + R.uniform(-.07, .07); l = r * R.uniform(.90, 1.02); P = []
        for j in range(7):
            t = j / 6; e = q - .16 * t * t; P.append((C(a) * S(e) * l * t, S(a) * S(e) * l * t, alto + C(e) * l * t))
        L.append((P, [1.25 * (1 - .45 * j / 6) for j in range(7)]))
        for j in range(barbe):
            t = .22 + .76 * j / barbe; i0 = min(5, int(t * 6)); f = t * 6 - i0; p = Vector(P[i0]).lerp(Vector(P[i0 + 1]), f); d = (Vector(P[i0 + 1]) - Vector(P[i0])).normalized(); la = d.cross(Vector((0, 0, 1))).normalized() * (1 if j % 2 else -1)
            v = (d * .80 + la * .60 + Vector((0, 0, R.uniform(-.25, .25)))).normalized(); B.append(([p, p + v * r * .105 * k], [.62, .30]))
    return L, B

def seme_lato(): # y of the picture = up: the seed below, the umbrella above. 1 unit high
    R = random.Random(3); scena(512, 512, 1.0, (0, 0, 0), (0, -5, 0), 3.0, .75); L, B = pappo(R, 54, .40, 1.17, .17, 9); fili(L, PELO(), .0042); fili(B, PELO(), .0042)
    fili([([(0, 0, -.34), (.004, 0, -.1), (0, 0, .18)], [1.2, .8, 1.0])], GAMBO(), .0065); V, F = [], []; N = 10
    for j in range(9):
        t = j / 8; z = -.485 + .165 * t; q = .0175 * (S(PI * min(1, t * .93 + .06)) ** .6) * (1.25 - .35 * t)
        for i in range(N): V.append((C(i / N * 2 * PI) * q * (1.18 if i % 2 else .9), S(i / N * 2 * PI) * q * (1.18 if i % 2 else .9), z))
    for j in range(8):
        for i in range(N): F.append((j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i))
    tela(V, F, SEME(), False); fili([([(C(a) * .013, S(a) * .013, -.36 + k * .012), (C(a) * .024, S(a) * .024, -.335 + k * .012)], [1, .2]) for k in range(2) for a in [i / 6 * 2 * PI + k for i in range(6)]], SEME(), .004); return scatta('seme')

def pappo_sopra(): R = random.Random(8); scena(512, 512, 1.0, (0, 0, 0), (0, 0, 5), 3.0, .75); L, B = pappo(R, 66, .475, 1.36, 0, 12, 1.05); fili(L, PELO(), .0040); fili(B, PELO(), .0040); return scatta('pappo')

def foglia(R, lunga, larga, su=.10, giu=.02): # a jagged dandelion leaf lying outwards along x; teeth that look back
    n, V, F = 44, [], []
    for j in range(n + 1):
        t = j / n; de = (t * 6.2) % 1; w = larga * (.16 + .84 * S(PI * min(1, t ** 1.25)) ** .8) * (.30 + .70 * (1 - de) ** 1.1 if t < .80 else 1 - .3 * (t - .8) / .2) * (1 - t ** 9); x = lunga * (t - .035 * (1 - de) * (t < .8)); z = giu + su * S(PI * t * .85) * lunga; o = .012 * S(t * 19 + larga * 90)
        V += [(x - .035 * lunga * (1 - de), w, z + w * .22 + o), (lunga * t, w * .18, z), (lunga * t, 0, z - .008), (lunga * t, -w * .18, z), (x - .035 * lunga * (1 - de), -w, z + w * .22 - o)]
        if j: F += [((j - 1) * 5 + k, j * 5 + k, j * 5 + k + 1, (j - 1) * 5 + k + 1) for k in range(4)]
    o = tela(V, F, VERDE()); fili([([(lunga * j / 12, 0, giu + su * S(PI * j / 12 * .85) * lunga + .002) for j in range(12)], [1.5 - 1.1 * j / 12 for j in range(12)])], materia('nervo', (.45, .55, .20), .5, .2), .0055).parent = o; return o

def rosetta():
    R = random.Random(5); s = scena(512, 512, 1.0, (0, 0, 0), (0, 0, 5), 3.4, .5); n = 13
    for i in range(n):
        o = foglia(R, R.uniform(.30, .44) * (1 if i % 2 else .82), R.uniform(.050, .068), R.uniform(.10, .24), .012 + .006 * (i % 3)); o.rotation_euler = (0, 0, i / n * 2 * PI + R.uniform(-.15, .15))
    L = [] # the cracks in the road, from under the leaves outwards
    for i in range(6):
        a = i / 6 * 2 * PI + R.uniform(-.3, .3); p = Vector((0, 0, .001)); P = [p.copy()]
        for j in range(9): a += R.uniform(-.55, .55); p = p + Vector((C(a), S(a), 0)) * R.uniform(.035, .068); P.append(p.copy())
        L.append((P, [1.3 * (1 - j / 10) + .15 for j in range(10)]))
    fili(L, materia('crepa', (.004, .004, .005), 1), .0085, 1).scale = (1, 1, .05); g = tela([(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)], [(0, 1, 2, 3)], materia('terra', (.5, .5, .5), 1)); g.is_shadow_catcher = True
    fili([([(0, 0, 0), (0, 0, .09)], [1, .8])], ROSSO(), .017); return scatta('rosetta')

def fiore_capo(R, z, r): # the yellow head: three rounds of narrow petals, and the green cup below
    GI = materia('petalo', (.95, .55, .012), .5, .35, (1, .72, .03)); V, F = [], []
    for giro, (n, l, e) in enumerate([(46, 1., 1.38), (40, .86, 1.10), (30, .66, .78), (22, .44, .42)]):
        for i in range(n):
            a = i / n * 2 * PI + giro * .37 + R.uniform(-.06, .06); q = e + R.uniform(-.12, .12); L = l * r * R.uniform(.9, 1.05); w = r * .052; b = len(V); la = Vector((-S(a), C(a), 0))
            for j in range(5): t = j / 4; ee = q + .25 * t * t; p = Vector((C(a) * S(ee) * L * t, S(a) * S(ee) * L * t, z + C(ee) * L * t + .012)); ww = w * (.6 + .9 * t) * (1 if t < 1 else .75); V += [p - la * ww, p + la * ww]
            F += [(b + 2 * j, b + 2 * j + 1, b + 2 * j + 3, b + 2 * j + 2) for j in range(4)]
    tela(V, F, GI); bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=r * .36, location=(0, 0, z - r * .10)); o = bpy.context.object; o.scale = (1, 1, .9); o.data.materials.append(VERDE())

def ciuffo(R, n, l): # its leaves, standing
    for i in range(n): o = foglia(R, l * R.uniform(.7, 1.05), l * .13, .5, .0); o.rotation_euler = (0, -R.uniform(.35, .8), i / n * 2 * PI + R.uniform(-.3, .3)); o.location = (0, 0, -.98)

def gambi(R, L): fili([([(x0, y0, -.98), (x0 * .6 + x * .4, y0, -.98 + .5 * (z + .98)), (x, y, z)], [1.15, 1, .85]) for x0, y0, x, y, z in L], ROSSO(), .013)

def piccolo_fiore(): # 256 x 512: one open, one still closed
    R = random.Random(11); scena(256, 512, 2.0, (0, 0, 0), (0, -5, 1.9), 3.4, .6); gambi(R, [(0, 0, .04, 0, .52), (.03, .02, -.22, .1, .05)]); fiore_capo(R, .52, .30)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=9, radius=.085, location=(-.22, .1, .09)); o = bpy.context.object; o.scale = (1, 1, 1.35); o.data.materials.append(VERDE()); ciuffo(R, 9, .62); return scatta('fiore')

def piccolo_soffione():
    R = random.Random(21); scena(256, 512, 2.0, (0, 0, 0), (0, -5, .9), 3.0, .75); gambi(R, [(0, 0, 0, 0, .46)]); L, B = [], []; N = 120; g = PI * (3 - 5 ** .5)
    for i in range(N):
        y = 1 - 2 * (i + .5) / N
        if y < -.90: continue
        q = math.sqrt(1 - y * y); d = Vector((C(i * g) * q, S(i * g) * q, y)); M = d.to_track_quat('Z', 'Y').to_matrix(); c = Vector((0, 0, .53)); L.append(([c + d * .05, c + d * .30], [.8, .55]))
        for j in range(17): a = j / 17 * 2 * PI + i; e = 1.22 + R.uniform(-.1, .1); L.append(([c + d * .30, c + d * .30 + M @ Vector((C(a) * S(e), S(a) * S(e), C(e))) * .098], [.62, .38]))
    fili(L, PELO(), .0052, 1); bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=.058, location=(0, 0, .53)); bpy.context.object.data.materials.append(GAMBO()); ciuffo(R, 8, .60); return scatta('soffione')

if __name__ == '__main__':
    F = [seme_lato(), pappo_sopra(), rosetta(), piccolo_fiore(), piccolo_soffione()]; T = np.concatenate(F, 1); im = Image.fromarray((T * 255 + .5).astype(np.uint8), 'RGBA'); im.save(FUORI, 'WEBP', quality=76, alpha_quality=72, method=6, exact=True); print('scritto', im.size, os.path.getsize(FUORI) // 1024, 'KB')
    f = Image.new('RGBA', im.size, (92, 104, 132, 255)); f.alpha_composite(im); f.convert('RGB').save(os.path.join(TMP, 'soffioni_prova.png'))
