"""Strumenti comuni: geometria morbida, materiali lucidi e studio luci.
Coordinate "gioco": x = sinistra del personaggio, y = alto, z = avanti (in Blender: x, -y, z)."""
import bpy, bmesh, math, os
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

V = lambda x, y, z: Vector((x, y, z))
def G(p): return Vector((p[0], -p[2], p[1]))
def lerp(a, b, t): return a + (b - a) * t
def smooth(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def hexc(h):
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return tuple(f(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5))
def mix(a, b, t): t = max(0, min(1, t)); return tuple(lerp(a[i], b[i], t) for i in range(3))

# ------------------------------------------------------------ materiali
_mats = {}
def _principled(m):
    m.use_nodes = True
    return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
def mat(name, col='#ffffff', rough=0.3, coat=0.6, metal=0.0, sss=0.0, emit=0.0, glass=False, vc=False):
    if name in _mats: return _mats[name]
    m = bpy.data.materials.new(name); p = _principled(m); i = p.inputs; c = (*hexc(col), 1)
    i['Base Color'].default_value = c; m.diffuse_color = c
    i['Roughness'].default_value = rough; i['Metallic'].default_value = metal
    i['Coat Weight'].default_value = coat; i['Coat Roughness'].default_value = 0.05
    if sss: i['Subsurface Weight'].default_value = sss; i['Subsurface Radius'].default_value = (1, 0.35, 0.2); i['Subsurface Scale'].default_value = 0.03
    if emit: i['Emission Color'].default_value = c; i['Emission Strength'].default_value = emit
    if glass: i['Alpha'].default_value = 0.22; m.surface_render_method = 'BLENDED'
    if vc:
        nt = m.node_tree; a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; a.location = (-500, 200)
        nt.links.new(a.outputs['Color'], i['Base Color'])
    _mats[name] = m; return m

def srgb(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
def texmat(name, w, h, fn, uv, o, **k):
    """materiale con una texture disegnata da fn(u, v) -> '#rrggbb'; uv(x, y, z) = coordinate dalla posizione. Funziona anche in .glb"""
    m = mat(name, **k); im = bpy.data.images.new(name, w, h); px = []
    for j in range(h):
        for i in range(w): px += [*srgb(fn((i + 0.5) / w, (j + 0.5) / h)), 1]
    im.pixels.foreach_set(px); im.update(); im.pack(); nt = m.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; t.location = (-400, 200)
    nt.links.new(t.outputs[0], next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'])
    o.data.materials.clear(); o.data.materials.append(m); setuv(o, uv); return m
def setuv(o, uv):
    me = o.data; L = me.uv_layers.new(name='UVMap') if not me.uv_layers else me.uv_layers[0]
    for l in me.loops: c = me.vertices[l.vertex_index].co; L.data[l.index].uv = uv(c.x, c.z, -c.y)

# ------------------------------------------------------------ geometria
def mesh(name, verts, faces, m=None):
    me = bpy.data.meshes.new(name); me.from_pydata([G(v) for v in verts], [], faces)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.shade_smooth()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if m: me.materials.append(m)
    return o

def grid(rows, closed=True):
    n = len(rows[0]); vs = [p for r in rows for p in r]; fs = []
    for i in range(len(rows) - 1):
        for j in range(n if closed else n - 1):
            k = (j + 1) % n; fs.append((i * n + j, i * n + k, (i + 1) * n + k, (i + 1) * n + j))
    return vs, fs

def catmull(pts, n=8):
    P = [Vector(p) for p in pts]; P = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]; out = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i - 1:i + 3]
        for j in range(n):
            t = j / n; out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    out.append(P[-2]); return out

def ell(name, c, r, m=None, rot=(0, 0, 0), seg=32):
    from mathutils import Euler
    R = Euler(rot).to_matrix(); rows = []
    for i in range(seg // 2 + 1):
        a = math.pi * i / (seg // 2)
        rows.append([V(*c) + R @ V(r[0] * math.sin(a) * math.cos(b), r[1] * math.cos(a), r[2] * math.sin(a) * math.sin(b)) for b in (2 * math.pi * j / seg for j in range(seg))])
    return mesh(name, *_fix(grid(rows)), m)
def _fix(vf): return vf

def sweep(name, pts, prof, m=None, wide=1.0, normal=None, n=16, res=8, cap=True):
    """tubo morbido lungo i punti: prof = raggio, (r0, r1) o funzione di t; wide = larghezza rispetto allo spessore"""
    path = catmull(pts, res) if len(pts) > 2 else [V(*pts[0]).lerp(V(*pts[1]), i / res) for i in range(res + 1)]
    L = len(path) - 1; f = prof if callable(prof) else (lambda t: lerp(prof[0], prof[1], t)) if isinstance(prof, tuple) else (lambda t: prof)
    rows = []; last = None
    for i, p in enumerate(path):
        T = (path[min(i + 1, L)] - path[max(i - 1, 0)]).normalized()
        N = Vector(normal(p)) if callable(normal) else Vector(normal) if normal else (last or (V(0, 0, 1) if abs(T.z) < 0.9 else V(1, 0, 0)))
        N = (N - T * N.dot(T)).normalized(); last = N; B = T.cross(N); r = f(i / L)
        ring = lambda q, k: [q + B * (math.cos(a) * r * k * wide) + N * (math.sin(a) * r * k) for a in (2 * math.pi * j / n for j in range(n))]
        if i == 0 and cap: rows += [ring(p - T * r * math.sin(b), max(1e-4, math.cos(b))) for b in (math.pi / 2, 1.1, 0.6)]
        rows.append(ring(p, 1))
        if i == L and cap: rows += [ring(p + T * r * math.sin(b), max(1e-4, math.cos(b))) for b in (0.6, 1.1, math.pi / 2)]
    return mesh(name, *grid(rows), m)

def torus(name, c, rx, rz, r, m=None, rot=(0, 0, 0), n=48, k=14):
    from mathutils import Euler
    R = Euler(rot).to_matrix(); rows = []
    for i in range(n + 1):
        a = 2 * math.pi * i / n; d = V(math.cos(a), 0, math.sin(a)); q = V(d.x * rx, 0, d.z * rz)
        rows.append([V(*c) + R @ (q + d * (math.cos(b) * r) + V(0, math.sin(b) * r, 0)) for b in (2 * math.pi * j / k for j in range(k))])
    return mesh(name, *grid(rows), m)

def lathe(name, prof, m=None, c=(0, 0, 0), sx=1.0, sz=1.0, n=56, soft=5, axis='y'):
    """solido di rotazione: prof = [(raggio, altezza)]"""
    P = catmull([(r, h, 0) for r, h in prof], soft) if soft else [V(r, h, 0) for r, h in prof]; rows = []
    for p in P:
        r = max(1e-4, p.x); row = []
        for j in range(n):
            a = 2 * math.pi * j / n; q = (math.cos(a) * r * sx, p.y, math.sin(a) * r * sz)
            row.append(V(*c) + (V(*q) if axis == 'y' else V(q[1], q[0], q[2])))
        rows.append(row)
    return mesh(name, *grid(rows), m)

def bake(o):
    dg = bpy.context.evaluated_depsgraph_get(); dg.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me; return o
def fuse(name, objs, voxel, it, m=None, fac=0.5):
    """fonde piu' forme in una superficie unica e la ammorbidisce"""
    bm = bmesh.new()
    for o in objs: bm.from_mesh(o.data); bpy.data.objects.remove(o)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = voxel; r.use_smooth_shade = True
    s = o.modifiers.new('s', 'SMOOTH'); s.factor = fac; s.iterations = it
    bake(o); o.data.name = name; o.data.materials.clear(); o.data.shade_smooth()
    if m: o.data.materials.append(m)
    return o
def folds(o, amp=0.0035, seed=0.0):
    """pieghe morbide della stoffa: onde larghe, piu' marcate in vita, ai gomiti e in basso"""
    me = o.data
    if len(me.vertices) < 900: return o
    nr = [v.normal.copy() for v in me.vertices]; ys = [v.co.z for v in me.vertices]; y0, y1 = min(ys), max(ys); H = max(1e-4, y1 - y0)
    for v, n in zip(me.vertices, nr):
        x, y, z = v.co.x, v.co.z, -v.co.y; a = math.atan2(z, x); t = (y - y0) / H; q = a * 3 + 9 * y + seed
        w = math.sin(q + 1.7 * math.sin(14 * y + 2 * a)) * 0.6 + math.sin(26 * y + 2.6 * math.sin(2 * a + seed)) * 0.4
        v.co += n * amp * w * (0.45 + 0.55 * (1 - smooth(min(t, 1 - t) * 3.2)))
    me.update(); return o
def paint(o, fn):
    me = o.data; ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
    for i, v in enumerate(me.vertices): ca.data[i].color = (*fn(v.co.x, v.co.z, -v.co.y), 1)
def bvh(o): return BVHTree.FromPolygons([v.co.copy() for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons])
def text(name, s, size, c, rot, m, depth=0.006):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = s; cu.size = size; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = depth; cu.offset = size * 0.02
    o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o); dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = rot; o.location = G(c); me.materials.clear(); me.materials.append(m); return o

# ------------------------------------------------------------ scena
def start():
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.preferences.filepaths.save_version = 0
def gather(name):
    S = bpy.context.scene; col = bpy.data.collections.new(name); S.collection.children.link(col)
    root = bpy.data.objects.new(name + '_radice', None); root.empty_display_size = 0.3; col.objects.link(root)
    for o in list(S.collection.objects): S.collection.objects.unlink(o); col.objects.link(o); o.parent = root
    bpy.context.view_layer.update(); P = [o.matrix_world @ v.co for o in col.objects if o.type == 'MESH' for v in o.data.vertices]
    return col, Vector([min(p[i] for p in P) for i in range(3)]), Vector([max(p[i] for p in P) for i in range(3)])
def look(o, t): o.rotation_euler = (Vector(t) - o.location).to_track_quat('-Z', 'Y').to_euler()

def studio(lo, hi, bg='#5bc8f5', floor=None, aim=None, rad=None):
    """fondale curvo colorato, tre softbox e un cielo sfumato che si riflette nella vernice"""
    S = bpy.context.scene; st = bpy.data.collections.new('Studio'); S.collection.children.link(st)
    c = aim or (lo + hi) / 2; r = rad or (hi - lo).length / 2
    w = bpy.data.worlds.new('Cielo'); S.world = w; w.use_nodes = True; nt = w.node_tree; b = next(n for n in nt.nodes if n.type == 'BACKGROUND')
    tc = nt.nodes.new('ShaderNodeTexCoord'); se = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange'); ra = nt.nodes.new('ShaderNodeValToRGB')
    mr.inputs['From Min'].default_value = -1; e = ra.color_ramp.elements
    e[0].position = 0.0; e[0].color = (0.35, 0.3, 0.32, 1); e[1].position = 1.0; e[1].color = (0.18, 0.42, 0.95, 1)
    for p, k in ((0.47, (0.55, 0.45, 0.42, 1)), (0.51, (1, 0.97, 0.9, 1)), (0.64, (0.62, 0.84, 1, 1))): ne = e.new(p); ne.color = k
    nt.links.new(tc.outputs['Generated'], se.inputs[0]); nt.links.new(se.outputs['Z'], mr.inputs['Value']); nt.links.new(mr.outputs['Result'], ra.inputs[0]); nt.links.new(ra.outputs[0], b.inputs[0]); b.inputs[1].default_value = 0.75
    for n, d, en, sz, k in (('Luce_principale', (-1.5, -2.0, 2.3), 62, 1.6, (1, 0.94, 0.85)), ('Luce_riempimento', (2.4, -1.5, 0.9), 20, 2.2, (0.8, 0.9, 1)),
                            ('Controluce_sx', (1.9, 1.9, 1.7), 60, 0.9, (0.85, 0.93, 1)), ('Controluce_dx', (-2.0, 1.7, 1.2), 42, 0.9, (1, 0.85, 0.75))) + ((('Luce_viso', (-0.5, -2.7, -0.45), float(os.environ['LUCE_VISO']), 1.8, (1, 0.96, 0.93)),) if os.environ.get('LUCE_VISO') else ()):
        L = bpy.data.lights.new(n, 'AREA'); L.energy = en * r * r; L.size = sz * r; L.color = k; o = bpy.data.objects.new(n, L); st.objects.link(o); o.location = c + Vector(d) * r; look(o, c)
    y1 = c.y + 8 * r; q = 2.5 * r; pr = [(-14 * r, 0)] + [(y1 - q + q * math.sin(a), q - q * math.cos(a)) for a in (i / 14 * math.pi / 2 for i in range(15))] + [(y1, 14 * r)]
    me = bpy.data.meshes.new('Fondale'); W = 16 * r; me.from_pydata([(s * W, y, z) for y, z in pr for s in (-1, 1)], [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(pr) - 1)]); me.shade_smooth()
    o = bpy.data.objects.new('Fondale', me); st.objects.link(o); me.materials.append(mat('fondale', floor or bg, 0.45, 0.15, emit=float(os.environ.get('FONDO', '0'))))
    cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); st.objects.link(cam); S.camera = cam; cam.data.lens = 70
    S.render.engine = 'BLENDER_EEVEE'; S.eevee.taa_render_samples = int(os.environ.get('CAMPIONI', '32')); S.eevee.use_raytracing = True
    try: S.view_settings.view_transform = 'Khronos PBR Neutral'
    except TypeError: S.view_settings.view_transform = 'Standard'
    for sc in bpy.data.screens:
        for ar in sc.areas:
            if ar.type == 'VIEW_3D': sp = ar.spaces.active; sp.shading.type = 'RENDERED'; sp.region_3d.view_perspective = 'CAMERA'; sp.overlay.show_overlays = False
    return c, r, cam
def shot(cam, c, d, dist, png, res=(700, 700)):
    S = bpy.context.scene; cam.location = c + Vector(d).normalized() * dist; look(cam, c); S.render.resolution_x, S.render.resolution_y = res
    if png: S.render.filepath = png; bpy.ops.render.render(write_still=True); S.render.filepath = '//'
def save(path):
    bpy.ops.outliner.orphans_purge(do_recursive=True); bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=path, compress=True); print('SALVATO', path)
