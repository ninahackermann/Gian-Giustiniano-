"""PULLI Grand Tour - the two protagonists' parts, modelled in Blender (run headless: python art/characters.py).

Builds sculpted hair, hands with fingers, tee sleeves, shorts legs and sneakers, and exports them to
game/characters.json. The game keeps its own posing code: these meshes replace the simple spheres and cylinders.
Coordinates are written in game space (x right, y up, z forward, head centre = origin for hair; head radius R).
"""
import bpy, bmesh, math, random, sys, os
from mathutils import Vector

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'game', 'characters.gltf')
R = 0.275; SX, SY, SZ = 1.0, 0.97, 0.94            # head ellipsoid used by the game
rnd = random.Random(7)

def G(x, y, z): return Vector((x, -z, y))           # game (y-up, z forward) -> Blender (z-up); glTF export converts back
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def link(o): bpy.context.scene.collection.objects.link(o); return o
def activate(o):
    for x in bpy.context.scene.objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active = o
def lerp(a, b, t): return a + (b - a) * t
def smooth(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)

def head_pt(lat, lon, off=0.0):
    """point on (or off) the head surface; lat/lon in degrees, lon 0 = front (+z), 90 = left (+x)"""
    la, lo = math.radians(lat), math.radians(lon)
    k = 1 + off / R
    return (R * SX * math.cos(la) * math.sin(lo) * k, R * SY * math.sin(la) * k, R * SZ * math.cos(la) * math.cos(lo) * k)

def catmull(pts, n=10):
    P = [Vector(p) for p in pts]; P = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]; out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for j in range(n):
            t = j / n; t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(P[-2]); return out

def strand(pts, r0, r1=None, name='s', prof=None):
    """a tapered round tube along game-space points (a hair clump, a finger...)"""
    r1 = r0 * 0.25 if r1 is None else r1
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1.0; cu.bevel_resolution = 3; cu.use_fill_caps = True
    path = catmull(pts, 8); sp = cu.splines.new('POLY'); sp.points.add(len(path) - 1)
    for i, p in enumerate(path):
        t = i / (len(path) - 1); sp.points[i].co = (*G(*p), 1.0)
        sp.points[i].radius = prof(t) if prof else lerp(r0, r1, t ** 1.3)
    return link(bpy.data.objects.new(name, cu))

def to_mesh_join(objs, name):
    for o in bpy.context.scene.objects: o.select_set(False)
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.convert(target='MESH')
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)   # real-size vertices before joining / remeshing
    if len(objs) > 1: bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active; o.name = name; o.data.name = name; return o

def remesh(o, voxel, smooth_it=6, ratio=None, tris=None):
    activate(o); o.data.remesh_voxel_size = voxel; o.data.remesh_voxel_adaptivity = 0.0; bpy.ops.object.voxel_remesh()
    if smooth_it:
        m = o.modifiers.new('sm', 'SMOOTH'); m.factor = 0.6; m.iterations = smooth_it; bpy.ops.object.modifier_apply(modifier=m.name)
    if tris:
        n = sum(len(p.vertices) - 2 for p in o.data.polygons); ratio = min(1.0, tris / max(1, n))
    if ratio and ratio < 1:
        m = o.modifiers.new('dc', 'DECIMATE'); m.ratio = ratio; bpy.ops.object.modifier_apply(modifier=m.name)
    o.data.shade_smooth(); return o

def paint(o, fn):
    """vertex colours from a function of the game-space position"""
    me = o.data; ca = me.color_attributes.new('Col', 'BYTE_COLOR', 'POINT')
    for i, v in enumerate(me.vertices):
        b = v.co; c = fn(b.x, b.z, -b.y); ca.data[i].color = (*c, 1.0)

def hexc(h):
    def lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4   # sRGB -> linear (glTF vertex colours are linear)
    return tuple(lin(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5))
def mix(a, b, t): t = max(0, min(1, t)); return tuple(lerp(a[i], b[i], t) for i in range(3))

# ---------------------------------------------------------------- hair: Gabri (short sides, big swept-up blond quiff)
def scalp_shell(name, hairline, thick, groove=0.0, grooves=16, lift=0.0):
    """a cap that follows the scalp down to a hairline (lat as a function of lon), with combed grooves"""
    bm = bmesh.new(); NA, NL = 120, 36; verts = {}
    for j in range(NL + 1):
        t = j / NL
        for i in range(NA):
            lon = -180 + 360 * i / NA; h0 = hairline(lon); lat = h0 + (89.5 - h0) * t   # rows follow the hairline: a clean edge
            f = smooth(t * 5)
            off = 0.003 + (thick + groove * math.sin(math.radians(lon) * grooves + lat * 0.05)) * f + lift * smooth((lat - 30) / 50) * (0.55 + 0.45 * math.cos(math.radians(lon)))
            verts[(i, j)] = bm.verts.new(G(*head_pt(lat, lon, off)))
    for j in range(NL):
        for i in range(NA):
            q = [(i, j), ((i + 1) % NA, j), ((i + 1) % NA, j + 1), (i, j + 1)]
            bm.faces.new([verts[k] for k in q])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me))
    m = o.modifiers.new('so', 'SOLIDIFY'); m.thickness = 0.012; m.offset = -1; activate(o); bpy.ops.object.modifier_apply(modifier=m.name)
    return o

def hair_gabri():
    # short back and sides as a sculpted shell: hairline on the forehead, above the ears, down to the nape
    def hl(lon):
        a = abs(lon)
        return 40 if a < 45 else lerp(40, 10, smooth((a - 45) / 40)) if a < 100 else lerp(10, -22, smooth((a - 100) / 60))
    S = [scalp_shell('cap', hl, 0.028, groove=0.006, grooves=22, lift=0.06)]  # fuller towards the top and the front, so the quiff blends in
    # the quiff: thick clumps from the forehead rising up and curling back over the top
    for lon in range(-54, 55, 6):
        f = abs(lon) / 54; h = 0.12 * (1 - 0.6 * f * f) + rnd.uniform(-0.008, 0.008)
        p0 = head_pt(36 + 6 * f, lon, 0.01)
        p1 = head_pt(50, lon * 0.95, 0.05 + h * 0.55); p1 = (p1[0], p1[1] + 0.02, p1[2] + 0.025)
        p2 = head_pt(66, lon * 0.88, 0.04 + h); p2 = (p2[0], p2[1] + 0.03, p2[2] + 0.01)
        p3 = head_pt(78, lon * 0.7, 0.06 + h * 0.25)
        p4 = head_pt(80, 180 - lon * 0.6, 0.05)
        S.append(strand([p0, p1, p2, p3, p4], 0.05 - 0.014 * f, 0.022))
    o = to_mesh_join(S, 'hair_gabri'); remesh(o, 0.006, 6, tris=5200)
    base, hi, dk = hexc('#d9a955'), hexc('#fff1b8'), hexc('#a87a34')
    def col(x, y, z):
        d = math.sqrt((x / SX) ** 2 + (y / SY) ** 2 + (z / SZ) ** 2) - R          # height above the scalp
        c = mix(dk, base, smooth(d / 0.025)); c = mix(c, hi, smooth((d - 0.06) / 0.12) * 0.45)
        return mix(c, hi, 0.08 * smooth((y - 0.2) / 0.12))
    paint(o, col); return o

# ---------------------------------------------------------------- hair: her (long straight black hair, centre parting)
def hair_lei():
    top, back = [], []
    # from the parting line (front of the forehead over the crown to the back) the hair falls to both sides
    for i in range(18):
        t = i / 17; lat = lerp(62, 12, t) if t < 0.95 else 10; lonp = lerp(0, 180, t)
        for side in (-1, 1):
            p0 = head_pt(lerp(58, 88, math.sin(t * math.pi)), lonp if t < 0.5 else lonp, 0.004) if False else None
            # parting point (on the sagittal line)
            pl = math.radians(lerp(60, 165, t))       # angle from front over the top
            pp = (0.0, R * SY * math.sin(pl) * 1.01, R * SZ * math.cos(pl) * 1.01)
            lon = side * lerp(70, 120, t) if t < 0.6 else side * lerp(120, 165, (t - 0.6) / 0.4)
            m1 = head_pt(42 - 10 * t, side * lerp(40, 140, t), 0.03)
            m2 = head_pt(5 - 8 * t, lon, 0.04)
            front = t < 0.35
            if front:   # side curtains: down past the cheeks to the shoulders, never over the face
                end1 = head_pt(-40, side * 88, 0.05); end2 = (side * R * 1.12, -R * 1.9, R * 0.12)
                top.append(strand([pp, m1, m2, end1, end2], 0.034, 0.016))
            else:
                end1 = head_pt(-35, lon, 0.04)         # ends at the nape: with the back fall hidden it reads as a bob
                top.append(strand([pp, m1, m2, end1], 0.036, 0.024))
    # the long back fall, a separate piece (hidden by the short-hair costumes)
    for lon in range(96, 265, 8):
        a = math.radians(lon); w = 1.0 + 0.1 * math.sin(lon * 0.37)
        p0 = head_pt(30, lon, 0.02); p1 = head_pt(-35, lon, 0.06)
        p2 = (R * 1.08 * math.sin(a) * w, -R * 1.6, R * 1.0 * math.cos(a) - 0.02)
        p3 = (R * 1.05 * math.sin(a) * w, -R * 3.0 + rnd.uniform(-0.02, 0.02), R * 0.9 * math.cos(a) - 0.05)
        back.append(strand([p0, p1, p2, p3], 0.04, 0.02))
    ot = to_mesh_join(top, 'hair_lei_top'); remesh(ot, 0.006, 5, tris=5200)
    ob = to_mesh_join(back, 'hair_lei_back'); remesh(ob, 0.008, 6, tris=3200)
    base, sheen, dk = hexc('#1a141e'), hexc('#5a5480'), hexc('#0c090e')
    def col(x, y, z):   # anime "halo" highlight band around the head, darker underneath
        ring = math.exp(-((y - R * 0.62) / 0.035) ** 2) * (0.6 + 0.4 * math.sin(math.atan2(x, z) * 9) ** 2)
        c = mix(base, sheen, ring * 0.9); return mix(dk, c, smooth((y + 0.5) / 0.4))
    paint(ot, col); paint(ob, col); return ot, ob

# ---------------------------------------------------------------- hand with fingers (palm centre at origin, fingers +y, palm facing -x)
def hand():
    S = []
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0, 0)); palm = bpy.context.active_object
    palm.scale = (0.026, 0.044, 0.04); palm.location = G(0, -0.005, 0); S.append(palm)
    for j, z in enumerate((-0.03, -0.01, 0.01, 0.03)):
        L = (0.034, 0.04, 0.038, 0.03)[j]; b = 0.9
        p0 = (0.0, 0.03, z); p1 = (-0.006, 0.03 + L * 0.6, z); p2 = (-0.006 - L * 0.5 * math.sin(b), 0.03 + L * 0.6 + L * 0.5 * math.cos(b), z)
        p3 = (p2[0] - L * 0.45, p2[1] - L * 0.05, z)
        S.append(strand([p0, p1, p2, p3], 0.0125, 0.0105))
    S.append(strand([(0.0, -0.01, 0.034), (-0.012, 0.012, 0.05), (-0.03, 0.03, 0.046), (-0.04, 0.035, 0.03)], 0.014, 0.011))  # thumb
    bpy.ops.mesh.primitive_cylinder_add(radius=0.024, depth=0.05, location=G(0, -0.05, 0)); wr = bpy.context.active_object; wr.rotation_euler = (math.pi / 2, 0, 0); wr.scale = (0.9, 1.1, 1); S.append(wr)
    o = to_mesh_join(S, 'hand'); remesh(o, 0.0028, 4, tris=1800); return o

# ---------------------------------------------------------------- tee sleeve (unit tube: radius 1, y -0.5..0.5, hem at the bottom)
def sleeve():
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=1, depth=1, end_fill_type='NOTHING', location=(0, 0, 0)); o = bpy.context.active_object
    o.name = 'sleeve'; o.data.name = 'sleeve'
    activate(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.subdivide(number_cuts=3); bpy.ops.object.mode_set(mode='OBJECT')
    for v in o.data.vertices:
        x, y, z = v.co.x, v.co.y, v.co.z; t = 0.5 - z           # 0 at the top, 1 at the hem
        a = math.atan2(y, x); r = 1 + 0.16 * smooth(t) + 0.035 * math.sin(a * 5 + t * 3) * smooth(t)
        v.co.x, v.co.y = math.cos(a) * r, math.sin(a) * r
    m = o.modifiers.new('so', 'SOLIDIFY'); m.thickness = 0.09; m.offset = -1; bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.12, minor_radius=0.07, major_segments=24, minor_segments=6, location=(0, 0, -0.47)); hem = bpy.context.active_object
    o = to_mesh_join([o, hem], 'sleeve'); o.data.shade_smooth(); return o

# ---------------------------------------------------------------- shorts leg (real size, along y, centred: like the game's cylinder)
def shorts_leg():
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.082, depth=0.44, end_fill_type='NGON', location=(0, 0, 0)); o = bpy.context.active_object
    activate(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.subdivide(number_cuts=3); bpy.ops.object.mode_set(mode='OBJECT')
    for v in o.data.vertices:
        x, y, z = v.co.x, v.co.y, v.co.z; t = (0.22 - z) / 0.44    # 0 at the hip end, 1 at the knee end (hem)
        a = math.atan2(y, x); r = math.hypot(x, y)
        if r > 0.01:
            k = 1 + 0.06 * smooth((t - 0.6) / 0.4) + 0.03 * math.sin(a * 4 + t * 9) * math.sin(t * math.pi)
            v.co.x, v.co.y = x * k, y * k
    bpy.ops.mesh.primitive_torus_add(major_radius=0.088, minor_radius=0.009, major_segments=24, minor_segments=6, location=(0, 0, -0.205)); hem = bpy.context.active_object
    o = to_mesh_join([o, hem], 'shorts_leg'); o.data.shade_smooth(); return o

# ---------------------------------------------------------------- sneaker (centred on the old foot sphere: toes towards +z)
def shoe(name, stripe):
    bpy.ops.mesh.primitive_cube_add(size=1, location=G(0, 0.005, 0.0)); up = bpy.context.active_object; up.scale = (0.105, 0.19, 0.075)
    b = up.modifiers.new('bv', 'BEVEL'); b.width = 0.03; b.segments = 4; activate(up); bpy.ops.object.modifier_apply(modifier=b.name)
    for v in up.data.vertices:   # lower, rounded toe; higher heel collar
        gz = -v.co.y; gy = v.co.z
        if gz > 0.02: v.co.z = gy - 0.25 * (gz - 0.02) * max(0, gy + 0.01) / 0.05
    bpy.ops.mesh.primitive_cube_add(size=1, location=G(0, -0.038, 0.004)); so = bpy.context.active_object; so.scale = (0.115, 0.205, 0.022)
    b = so.modifiers.new('bv', 'BEVEL'); b.width = 0.01; b.segments = 3; activate(so); bpy.ops.object.modifier_apply(modifier=b.name)
    o = to_mesh_join([up, so], name)
    m = o.modifiers.new('ss', 'SUBSURF'); m.levels = 1; activate(o); bpy.ops.object.modifier_apply(modifier=m.name); o.data.shade_smooth()
    white, sole, st, lace = hexc('#f7f5f0'), hexc('#d9d4c8'), hexc(stripe), hexc('#e8e4da')
    def col(x, y, z):
        if y < -0.026: return sole
        if abs(abs(x) - 0.052) < 0.006 and -0.06 < z < 0.06 and abs(y + 0.005 - z * 0.15) < 0.012: return st   # side swoosh-free stripe
        return white
    paint(o, col); return o

clear()
parts = [hair_gabri(), *hair_lei(), hand(), sleeve(), shorts_leg(), shoe('shoe_gabri', '#2f6fb0'), shoe('shoe_lei', '#e8556a')]
for o in bpy.context.scene.objects: o.select_set(o in parts)
for o in list(bpy.context.scene.objects):
    if o not in parts: bpy.data.objects.remove(o)
for o in parts:   # bake every object transform into the vertices: the game uses the bare geometry
    activate(o); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
for o in parts: print(o.name, len(o.data.vertices), 'verts', sum(len(p.vertices) - 2 for p in o.data.polygons), 'tris')
bpy.ops.export_scene.gltf(filepath=os.path.abspath(OUT), export_format='GLTF_SEPARATE', export_apply=True, export_vertex_color='ACTIVE', export_materials='NONE', export_normals=True, export_texcoords=False, export_yup=True)
# served as .json (plain glTF JSON with the buffers embedded): the artifact host serves JSON, and the loader reads it as glTF
import json, base64
src = os.path.abspath(OUT); gl = json.load(open(src)); d = os.path.dirname(src)
for b in gl['buffers']:
    binp = os.path.join(d, b['uri']); b['uri'] = 'data:application/octet-stream;base64,' + base64.b64encode(open(binp, 'rb').read()).decode(); os.remove(binp)
J = os.path.splitext(src)[0] + '.json'; json.dump(gl, open(J, 'w'), separators=(',', ':')); os.remove(src)
print('exported', J, os.path.getsize(J), 'bytes')
