"""Le penne delle calopsite: ogni barba e' un nastro vero. Ne escono le immagini usate dal gioco.
blender --background --python penne.py -- cartella
atlante.png  4 caselle (contorno, remigante, piumino, manto) luce + trasparenza; petto/capo .png  manto che si ripete (luce e rilievo)"""
import bpy, sys, math, random, os
import numpy as np
OUT = sys.argv[sys.argv.index('--') + 1]; R = random.Random(12)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 28; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 3; sc.cycles.transparent_max_bounces = 4
sc.view_settings.view_transform = 'Standard'; sc.render.film_transparent = True; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 0.62
def emi(): # normale del mondo come colore
    m = bpy.data.materials.new('n'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); o = t.nodes.new('ShaderNodeOutputMaterial'); e = t.nodes.new('ShaderNodeEmission'); g = t.nodes.new('ShaderNodeNewGeometry'); a = t.nodes.new('ShaderNodeVectorMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = (.5, .5, .5); a.inputs[2].default_value = (.5, .5, .5); t.links.new(g.outputs['Normal'], a.inputs[0]); t.links.new(a.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], o.inputs[0]); return m
def dif():
    m = bpy.data.materials.new('d'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .7; a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'L'; t.links.new(a.outputs['Color'], b.inputs['Base Color']); return m
DIF, NRM = dif(), emi()
sun = bpy.data.lights.new('s', 'SUN'); sun.energy = 1.9; sun.angle = .5; so = bpy.data.objects.new('s', sun); so.rotation_euler = (math.radians(-38), math.radians(22), 0); sc.collection.objects.link(so)
cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; co = bpy.data.objects.new('c', cam); co.location = (0, 0, 10); sc.collection.objects.link(co); sc.camera = co
class Nastri:
    def __init__(s): s.v = []; s.f = []; s.l = []; s.n = 0
    def nastro(s, P, W, lum): # P (n,3), larghezza W(n), nastro largo nel piano, un po' inclinato
        P = np.asarray(P, float); d = np.gradient(P, axis=0); q = np.stack([-d[:, 1], d[:, 0], np.zeros(len(P))], 1); q /= np.linalg.norm(q, axis=1)[:, None] + 1e-9; W = np.asarray(W)[:, None]; t = q * W / 2; t2 = t.copy(); t2[:, 2] = W[:, 0] * .22
        k = len(P); s.v.append(np.concatenate([P - t2, P + t2])); i = np.arange(k - 1) + s.n; s.f.append(np.stack([i, i + 1, i + k + 1, i + k], 1)); s.l.append(np.full(2 * k, lum)); s.n += 2 * k
    def arr(s): return np.concatenate(s.v), np.concatenate(s.f), np.concatenate(s.l)
def ogg(v, f, l, name):
    me = bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co', v.astype(np.float32).ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.astype(np.int32).ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(len(f), dtype=np.int32) * 4); me.update(calc_edges=True)
    a = me.attributes.new('L', 'FLOAT_COLOR', 'POINT'); c = np.ones((len(v), 4), np.float32); c[:, :3] = l[:, None]; a.data.foreach_set('color', c.ravel()); me.polygons.foreach_set('use_smooth', np.ones(len(f), bool)); o = bpy.data.objects.new(name, me); me.materials.append(DIF); sc.collection.objects.link(o); return o
def ss(a, b, x): t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
# una penna: rachide lungo +y da 0 a L, vessilli larghi prof(t)*W; 'spacchi' = gruppi di barbe che si aprono, 'sciolte' = quanto le punte sono libere
def penna(L, W, prof, n, ang, sciolte, spacchi, rach, seg=6, nudo=0.0, chiaro=1.0, asim=0.0, cop=1.45):
    N = Nastri(); step = L / n; bend = R.uniform(-.03, .03) * L
    X = lambda t: bend * t * t
    for e in (-1, 1):
        off = 0.0; g = 0; grp = 0.0
        for i in range(n):
            t = (i + .5) / n
            if g <= 0: g = R.randint(5, 24); grp = R.uniform(-1, 1) * spacchi
            g -= 1; w = prof(t) * W * (1 + e * asim) * R.uniform(1 - .10 * sciolte, 1 + .05 * sciolte)
            if w < W * .02 or R.random() < nudo * (1 - ss(0, .25, t)): continue
            a = ang * (1.0 - .25 * t) + (1.42 - ang) * ss(.66, 1, t) + grp + R.gauss(0, .05 * sciolte); P = []; ww = []
            for k in range(seg + 1):
                u = k / seg; x = w * (u * math.cos(a) * (1 - .10 * u)) ; y = w * (u * math.sin(a) + .28 * u * u * u) + R.gauss(0, .004) * sciolte * W * u
                P.append((X(t) + e * x, t * L + y, .10 * W * math.sin(min(1, u * 1.2) * 2.4) - .10 * W * u * u + R.gauss(0, .0012) * W)); ww.append(step * cop * (1 - .55 * u ** 3 * (1 + sciolte * .6)))
            N.nastro(P, ww, chiaro * R.uniform(.82, 1.0) * (.90 + .10 * t))
    if rach > 0:
        P = [(X(t), t * L * .985, .12 * W * (1 - .5 * t) + .02 * W) for t in np.linspace(0, 1, 14)]; N.nastro(P, [rach * (1 - .85 * t) for t in np.linspace(0, 1, 14)], .98)
    return N
def pezzo(N, x, y, z=0): v, f, l = N.arr(); v = v + np.array([x, y, z]); return ogg(v, f, l, 'p')
def foto(path, wx, wy, px, py, scale):
    cam.ortho_scale = scale; sc.render.resolution_x = px; sc.render.resolution_y = py; sc.render.resolution_percentage = 100; sc.render.filepath = path; bpy.ops.render.render(write_still=True)
def leggi(p): im = bpy.data.images.load(p); im.colorspace_settings.name = 'Non-Color'; a = np.array(im.pixels[:], np.float32).reshape(im.size[1], im.size[0], 4); bpy.data.images.remove(im); return a
def salva(p, a): # a (h,w,3) 0..1
    h, wd = a.shape[:2]; im = bpy.data.images.new('x', wd, h); im.colorspace_settings.name = 'Non-Color'; b = np.ones((h, wd, 4), np.float32); b[..., :3] = a; im.pixels.foreach_set(b.ravel()); im.filepath_raw = p; im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im)
def via():
    for o in [o for o in bpy.data.objects if o.type == 'MESH']: bpy.data.meshes.remove(o.data)
# ---------- atlante: casella 1 x 2, quattro affiancate ----------
pc = lambda t: (math.sin(math.pi * min(1, max(0, t * .80 + .115))) ** .55) * (math.sqrt(max(0, 1 - ((t - .7) / .3) ** 2)) if t > .7 else 1)
pf = lambda t: (.62 + .38 * ss(0, .35, t)) * (math.sqrt(max(0, 1 - ((t - .8) / .2) ** 2.2)) if t > .8 else 1)
pezzo(penna(1.72, .43, pc, 210, .62, 1.0, .05, .018, nudo=.35), -1.5, -.98)
pezzo(penna(1.78, .455, pf, 330, .66, .30, .022, .034, chiaro=.97), -.5, -.98)
N = Nastri() # piumino: fili sciolti
for i in range(330):
    bx = R.gauss(0, .17); a = R.gauss(0, .30) + bx * 1.0; Lh = 1.9 * R.uniform(.34, .97) * (1 - abs(bx) * .8); P = [(max(-.47, min(.47, bx + math.sin(a) * Lh * u * .42 + R.gauss(0, .006) * u)), -.99 + Lh * u, .05 + .1 * R.random() + .08 * math.sin(u * 3)) for u in np.linspace(0, 1, 9)]; N.nastro(P, [.017 * (1 - .72 * u) * (1.0) for u in np.linspace(0, 1, 9)], R.uniform(.84, 1.0))
pezzo(N, .5, 0)
# manto pieno: barbe fitte
N = Nastri()
for i in range(5200):
    x = R.uniform(-.56, .56); y = R.uniform(-1.2, 1.0); Lh = R.uniform(.10, .26); a = R.gauss(0, .16); P = [(x + math.sin(a) * Lh * u, y + Lh * u, .02 + .10 * u + R.random() * .01) for u in np.linspace(0, 1, 4)]; N.nastro(P, [.013, .013, .011, .004], R.uniform(.80, 1.0))
v, f, l = N.arr(); ok = (v[f].reshape(len(f), 4, 3)[..., 0].min(1) > -.5) & (v[f].reshape(len(f), 4, 3)[..., 0].max(1) < .5); ogg(v + np.array([1.5, 0, 0]), f[ok], l, 'manto'); pl = np.array([[1.0, -1, 0], [2.0, -1, 0], [2.0, 1, 0], [1.0, 1, 0]], float); ogg(pl, np.array([[0, 1, 2, 3]]), np.full(4, .7), 'fondo')
foto(OUT + '/_atl.png', 4, 2, 1024, 512, 4); a = leggi(OUT + '/_atl.png'); lum = a[..., :3].mean(2); al = a[..., 3]
for c in range(4):
    s = slice(c * 256, c * 256 + 256); m = al[:, s] > .6; q = lum[:, s]; k = .90 / np.percentile(q[m], 78); lum[:, s] = np.clip(q * k, 0, 1)
    if c < 3: lum[:, s] = np.where(m, lum[:, s], 0); 
    if c < 3: # il colore continua oltre il bordo: niente contorni scuri
        L, M = lum[:, s].copy(), m.astype(np.float32)
        for _ in range(26):
            A = sum(np.roll(L * M, d, x) for d in (1, -1) for x in (0, 1)); B = sum(np.roll(M, d, x) for d in (1, -1) for x in (0, 1)); new = (M == 0) & (B > 0); L[new] = A[new] / B[new]; M[new] = 1
        L[M == 0] = .85; lum[:, s] = L
salva(OUT + '/atlante.png', np.repeat(np.concatenate([al, lum], 0)[..., None], 3, 2)) # sopra la luce, sotto la trasparenza (righe dal basso)
via()
# ---------- manti che si ripetono: penne vere sovrapposte come tegole, punte verso il basso ----------
def manto(nome, nx, ny, L, W, n, sciolte, salita, px, ang):
    tipi = [penna(L * R.uniform(.9, 1.1), W * R.uniform(.9, 1.1), pc, n, ang, sciolte, .07, W * .018, seg=4, cop=1.7).arr() for _ in range(7)]; V, F, Lm = [], [], []; tot = 0
    for j in range(ny):
        for i in range(nx):
            v, f, l = tipi[R.randrange(7)]; a = math.pi + R.gauss(0, .11); x = (i + .5 + .5 * (j % 2) + R.uniform(-.26, .26)) / nx * 2 - 1; y = (j + .5 + R.uniform(-.3, .3)) / ny * 2 - 1; k = R.uniform(.92, 1.0); dz = R.uniform(0, .012); c, s = math.cos(a), math.sin(a); vz = v[:, 2] * .55 + v[:, 1] * salita + dz; q = np.stack([v[:, 0] * c - v[:, 1] * s + x, v[:, 0] * s + v[:, 1] * c + y, vz], 1)
            for ox in (-2, 0, 2):
                for oy in (-2, 0, 2):
                    p = q + np.array([ox, oy, 0]);
                    if p[:, 0].max() < -1 or p[:, 0].min() > 1 or p[:, 1].max() < -1 or p[:, 1].min() > 1: continue
                    V.append(p); F.append(f + tot); Lm.append(l * k); tot += len(v)
    o = ogg(np.concatenate(V), np.concatenate(F), np.concatenate(Lm), nome); pl = np.array([[-1.5, -1.5, 0], [1.5, -1.5, 0], [1.5, 1.5, 0], [-1.5, 1.5, 0]], float); b = ogg(pl, np.array([[0, 1, 2, 3]]), np.full(4, .6), 'fondo')
    foto(OUT + '/_l.png', 2, 2, px, px, 2); a = leggi(OUT + '/_l.png')[..., :3].mean(2)
    from numpy.fft import fft2, ifft2, fftfreq
    fy, fx = np.meshgrid(fftfreq(px), fftfreq(px), indexing='ij'); low = np.real(ifft2(fft2(a) * np.exp(-(fx ** 2 + fy ** 2) * (px * .10) ** 2 * 19.7))); a = a / low; a = np.clip(.945 + (a - 1) * .27, 0, 1); salva(OUT + '/' + nome + '.png', np.repeat(a[..., None], 3, 2))
    for q in (o, b): q.data.materials[0] = NRM
    vt = sc.view_settings; vt.view_transform = 'Raw'; sc.cycles.samples = 20; foto(OUT + '/_n.png', 2, 2, px, px, 2); vt.view_transform = 'Standard'; sc.cycles.samples = 28; m = leggi(OUT + '/_n.png')[..., :3] * 2 - 1; m[..., 2] = np.abs(m[..., 2]); m[..., 0] -= m[..., 0].mean(); m[..., 1] -= m[..., 1].mean(); m[..., 2] = np.maximum(m[..., 2], .25); m /= np.linalg.norm(m, axis=2)[..., None]; salva(OUT + '/' + nome + '_n.png', m * .5 + .5); via()
manto("petto", 10, 15, .44, .165, 40, 1.9, .15, 768, 1.02)
manto("capo", 24, 38, .20, .046, 15, 2.2, .13, 768, 1.22)
for f in ('_atl', '_l', '_n'): os.remove(OUT + '/' + f + '.png')
print('RISULTATO ok')
