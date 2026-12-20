"""PULLI Grand Tour - the two protagonists' parts, modelled in Blender (run headless: python art/characters.py).

Builds kart-racer (chibi) bodies: egg-shaped torsos, chunky cartoon hair, big gripping hands, sleeves, short legs and round sneakers, and exports them to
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

# ---------------------------------------------------------------- head (unit size: the game scales it to the head ellipsoid; UVs as three.js SphereGeometry, so the painted face lands right)
def head():
    W, H = 64, 48
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new('UVMap'); V = {}
    def shape(u, v):
        ph, th = u * 2 * math.pi, v * math.pi
        x, y, z = -math.cos(ph) * math.sin(th), math.cos(th), math.sin(ph) * math.sin(th)
        lat = math.asin(max(-1, min(1, y))); lon = math.atan2(x, z)            # lon 0 = front (+z)
        front = max(0.0, math.cos(lon)); side = abs(math.sin(lon))
        k = 1.0
        k += 0.03 * math.exp(-((lat - 0.15) / 0.35) ** 2) * math.exp(-((abs(lon) - 1.2) / 0.5) ** 2)    # a broad cranium at the temples
        k += 0.045 * math.exp(-((lat + 0.3) / 0.22) ** 2) * math.exp(-((abs(lon) - 0.75) / 0.38) ** 2)   # soft, high cheeks
        k -= 0.12 * smooth((-lat - 0.38) / 0.7) * side ** 1.4                                            # the jaw narrows under the cheeks
        k -= 0.05 * smooth((-lat - 0.55) / 0.5) * (1 - front)                                            # and towards the neck
        k += 0.028 * math.exp(-((lat + 0.86) / 0.17) ** 2) * front ** 6                                  # a small rounded chin
        k += 0.03 * math.exp(-((lat - 0.1) / 0.5) ** 2) * max(0.0, -math.cos(lon))                       # a fuller back of the head
        zf = 1.0 - 0.03 * front ** 3 * math.exp(-((lat + 0.05) / 0.45) ** 2)                             # the face is a touch flatter
        return x * k, y * (1 - 0.03 * max(0, -y)), z * k * zf
    for iy in range(H + 1):
        for ix in range(W):
            if (iy == 0 or iy == H) and ix > 0: V[(ix, iy)] = V[(0, iy)]; continue
            V[(ix, iy)] = bm.verts.new(G(*shape(ix / W, iy / H)))
    for iy in range(H):
        for ix in range(W):
            a, b, c, d = (ix, iy), (ix, iy + 1), (ix + 1, iy + 1), (ix + 1, iy)
            corners = [a, b, c, d]
            if iy == 0: corners = [a, b, c]
            elif iy == H - 1: corners = [a, b, d]
            vs = [V[(cx % W, cy)] for cx, cy in corners]
            try: f = bm.faces.new(vs)
            except ValueError: continue
            for lp, (cx, cy) in zip(f.loops, corners): lp[uvl].uv = (cx / W, 1 - cy / H)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('head'); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new('head', me)); o.data.shade_smooth(); return o

# ---------------------------------------------------------------- torso (kart-racer egg shape, UV-mapped like the game's lathe: u = 0.5 is the chest)
def torso(name, prof, front=0.84, back=0.78, shoulder=0.024, belly=0.0):
    """rings up the body: prof(v) is the radius at height v (0..1 of H); the shirt print keeps the game's UV layout"""
    H = 0.49; NI, NJ = 48, 40
    me = bpy.data.meshes.new(name); bm = bmesh.new(); uvl = bm.loops.layers.uv.new('UVMap'); V = {}
    for j in range(NJ + 1):
        v = j / NJ; y = v * H; r = prof(v)
        for i in range(NI + 1):
            u = i / NI; ph = math.pi + 2 * math.pi * u; sx, cz = math.sin(ph), math.cos(ph)
            band = smooth((v - 0.62) / 0.12) * smooth((0.97 - v) / 0.12)                      # round shoulders on the sides
            rx = r * (1 + shoulder / max(r, 0.02) * band * sx * sx)
            rz = r * (front if cz > 0 else back) + belly * cz * max(0, cz) * math.exp(-((v - 0.28) / 0.13) ** 2)
            hem = 0.006 * smooth((0.05 - v) / 0.03) * (1 if r > 0.05 else 0)                    # a little rolled hem
            V[(i, j)] = (bm.verts.new(G(sx * (rx + hem), y, cz * (rz + hem))), (u, v))
    bm.verts.ensure_lookup_table()
    for j in range(NJ):
        for i in range(NI):
            q = [V[(i, j)], V[(i + 1, j)], V[(i + 1, j + 1)], V[(i, j + 1)]]
            try: f = bm.faces.new([x[0] for x in q])
            except ValueError: continue
            for lp, x in zip(f.loops, q): lp[uvl].uv = x[1]
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me)); o.data.shade_smooth(); return o

def prof_gabri(v):   # pear-ish: wide at the hem, soft round belly, round shoulders, short neck
    return table([(0, 0.004), (0.015, 0.14), (0.06, 0.152), (0.25, 0.16), (0.5, 0.158), (0.7, 0.162), (0.82, 0.15), (0.9, 0.12), (0.96, 0.078), (1.0, 0.004)], v)
def prof_lei(v):     # softer, a gentle waist
    return table([(0, 0.004), (0.015, 0.138), (0.07, 0.148), (0.3, 0.13), (0.55, 0.14), (0.72, 0.148), (0.83, 0.136), (0.91, 0.108), (0.965, 0.07), (1.0, 0.004)], v)
def table(t, a):
    for i in range(1, len(t)):
        if a <= t[i][0]:
            (a0, v0), (a1, v1) = t[i - 1], t[i]; return lerp(v0, v1, smooth((a - a0) / (a1 - a0)))
    return t[-1][1]

# ---------------------------------------------------------------- smooth scalp cap (no grooves: cartoon hair is a few big, clean shapes)
def scalp_shell(name, hairline, thick, lift=0.0):
    bm = bmesh.new(); NA, NL = 96, 30; verts = {}
    for j in range(NL + 1):
        t = j / NL
        for i in range(NA):
            lon = -180 + 360 * i / NA; h0 = hairline(lon); lat = h0 + (89.5 - h0) * t
            off = 0.003 + thick * smooth(t * 4) + lift * smooth((lat - 30) / 50) * (0.55 + 0.45 * math.cos(math.radians(lon)))
            verts[(i, j)] = bm.verts.new(G(*head_pt(lat, lon, off)))
    for j in range(NL):
        for i in range(NA):
            bm.faces.new([verts[k] for k in [(i, j), ((i + 1) % NA, j), ((i + 1) % NA, j + 1), (i, j + 1)]])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me))
    m = o.modifiers.new('so', 'SOLIDIFY'); m.thickness = 0.02; m.offset = -1; activate(o); bpy.ops.object.modifier_apply(modifier=m.name)
    return o

def lock(pts, r0, tip=0.004):
    """a chunky cartoon lock: full at the root, bulging in the middle, ending in a point"""
    return strand(pts, r0, prof=lambda t: r0 * (0.85 + 0.5 * math.sin(min(1, t * 1.6) * math.pi * 0.5)) * (1 - smooth((t - 0.45) / 0.55)) + tip)

def hair_gabri():
    def hl(lon):
        a = abs(lon)
        return 40 if a < 45 else lerp(40, 14, smooth((a - 45) / 40)) if a < 100 else lerp(14, -16, smooth((a - 100) / 60))
    S = [scalp_shell('cap', hl, 0.045, lift=0.04)]       # a full, smooth helmet of short hair
    # the swept-up quiff: fat locks rising from the hairline in a wave and flowing back over the crown
    for k in range(7):
        lon = (k - 3) * 16; f = abs(k - 3) / 3; h = 0.1 * (1 - 0.5 * f * f)
        p0 = head_pt(40 + 3 * f, lon, 0.02)
        p1 = head_pt(52, lon * 0.95, 0.06 + h * 0.5); p1 = (p1[0], p1[1] + 0.05 + h * 0.4, p1[2] - 0.005)
        p2 = head_pt(70, lon * 0.85, 0.06 + h * 0.9); p2 = (p2[0], p2[1] + 0.04, p2[2] - 0.02)
        p3 = head_pt(84, lon * 0.6, 0.05 + h * 0.4)
        p4 = head_pt(86, 180 - lon * 0.8, 0.03)
        S.append(lock([p0, p1, p2, p3, p4], 0.058 - 0.012 * f, 0.02))
    # crown and nape: pointed tufts lying on the helmet, overlapping the ends of the quiff
    for k in range(11):   # radiating from the crown whorl, like a real cut seen from behind
        lon = 180 + (k - 5) * 17; f = abs(k - 5) / 5
        S.append(lock([head_pt(89, lon, 0.045), head_pt(70, lon, 0.06), head_pt(45, lon, 0.055), head_pt(25, lon, 0.045), head_pt(2 + 6 * f, lon, 0.04), head_pt(-18 + 20 * f, lon + (k - 4) * 2, 0.025)], 0.05, 0.004))
    for sd in (-1, 1):   # sideburns
        S.append(lock([head_pt(40, sd * 80, 0.035), head_pt(15, sd * 86, 0.03), head_pt(-6, sd * 82, 0.02)], 0.032))
    o = to_mesh_join(S, 'hair_gabri'); remesh(o, 0.005, 9, tris=6000)
    base, hi, dk = hexc('#e8b552'), hexc('#fff3c2'), hexc('#c48b3a')
    def col(x, y, z):
        d = math.sqrt((x / SX) ** 2 + (y / SY) ** 2 + (z / SZ) ** 2) - R
        c = mix(dk, base, smooth((d - 0.015) / 0.03))
        lon = math.atan2(x, z); c = mix(c, dk, 0.22 * max(0, math.cos(lon * 11)) ** 6 * smooth((y - 0.12) / 0.1))   # soft lines between the locks
        ring = math.exp(-((y - R * 0.95 - 0.03) / 0.05) ** 2) * smooth(z / 0.05)             # a glossy band across the quiff
        return mix(c, hi, 0.5 * ring + 0.1 * smooth((d - 0.08) / 0.08))
    paint(o, col); return o

def hair_spiky():
    """tousled white hair standing up in soft spikes (the blindfolded sorcerer costume): a full cap plus tapered spikes"""
    def hl(lon):
        a = abs(lon)
        return 30 if a < 50 else lerp(30, 8, smooth((a - 50) / 50)) if a < 110 else lerp(8, -12, smooth((a - 110) / 60))
    S = [scalp_shell('cap', hl, 0.035, lift=0.03)]
    r = random.Random(11)
    # rings of long spikes from the crown outwards, swept up and a little to one side; the higher the root, the more upright
    sweep = Vector((0.18, 0, -0.08))
    for ring_lat, n, L in ((84, 4, 0.3), (70, 8, 0.3), (55, 12, 0.27), (40, 14, 0.22), (24, 14, 0.16)):
        for i in range(n):
            lon = i / n * 360 + r.uniform(-10, 10) + ring_lat * 0.7
            if ring_lat <= 40 and abs(((lon + 180) % 360) - 180) < 38: continue   # keep the forehead for the fringe
            la = ring_lat + r.uniform(-4, 4); root = head_pt(la, lon, 0.015)
            out = Vector(head_pt(la, lon, 0.0)).normalized(); up = Vector((0, 1, 0))
            d = (out * (0.45 + (90 - la) / 130) + up * (0.95 - (90 - la) / 150) + sweep).normalized()
            d = (d + Vector((r.uniform(-0.18, 0.18), r.uniform(-0.05, 0.1), r.uniform(-0.18, 0.1)))).normalized()
            ln = L * 0.82 * r.uniform(0.8, 1.2); bend = up * 0.03 + sweep * 0.08
            p1 = Vector(root) + d * ln * 0.4 + out * 0.025; p2 = Vector(root) + d * ln * 0.75 + bend; tip = Vector(root) + d * ln + bend * 1.8
            S.append(strand([root, tuple(p1), tuple(p2), tuple(tip)], 0.04, prof=lambda t, w=r.uniform(0.85, 1.15): 0.052 * w * (1 - t) ** 1.3 + 0.002))
    # a fringe of sharp spikes falling forward over the blindfold
    for k in range(7):
        lon = (k - 3) * 14 + r.uniform(-4, 4); root = head_pt(56, lon, 0.03)
        S.append(strand([root, head_pt(42, lon * 1.1, 0.08), head_pt(28, lon * 1.25, 0.1), head_pt(16 + r.uniform(-5, 5), lon * 1.35, 0.1)], 0.04, prof=lambda t: 0.04 * (1 - t) ** 1.1 + 0.002))
    o = to_mesh_join(S, 'hair_spiky'); remesh(o, 0.0038, 3, tris=7000)
    base, shade, tint = hexc('#fbfcff'), hexc('#cfd6e4'), hexc('#eef2fa')
    def col(x, y, z):
        d = math.sqrt((x / SX) ** 2 + (y / SY) ** 2 + (z / SZ) ** 2) - R
        c = mix(shade, base, smooth((d - 0.01) / 0.05)); return mix(c, tint, 0.25 * smooth(-z / 0.2))
    paint(o, col); return o

def hair_lei():
    top, back = [], []
    # top: from the centre parting, a few broad locks to each side
    for i in range(9):
        t = i / 8
        for side in (-1, 1):
            pl = math.radians(lerp(62, 168, t)); pp = (0.0, R * SY * math.sin(pl) * 1.02, R * SZ * math.cos(pl) * 1.02)
            lon = side * lerp(70, 165, t)
            m1 = head_pt(45 - 10 * t, side * lerp(40, 140, t), 0.04)
            m2 = head_pt(5 - 8 * t, lon, 0.05)
            if t < 0.3:   # front curtains: frame the face, down past the cheeks to the shoulders
                top.append(lock([pp, m1, m2, head_pt(-40, side * 90, 0.06), (side * R * 1.12, -R * 1.85, R * 0.12)], 0.05, 0.006))
            else:
                top.append(lock([pp, m1, m2, head_pt(-38, lon, 0.05)], 0.055, 0.01))
    # the long back fall: fat locks that melt into one glossy mass, with pointed ends
    for k in range(13):
        lon = 100 + k * 13.3; a = math.radians(lon); w = 1.0 + 0.08 * math.sin(lon * 0.37)
        p0 = head_pt(32, lon, 0.03); p1 = head_pt(-35, lon, 0.07)
        p2 = (R * 1.1 * math.sin(a) * w, -R * 1.6, R * 1.0 * math.cos(a) - 0.02)
        p3 = (R * 1.04 * math.sin(a) * w, -R * (2.95 + 0.12 * math.sin(k * 2.1)), R * 0.88 * math.cos(a) - 0.05)
        back.append(lock([p0, p1, p2, p3], 0.062, 0.006))
    ot = to_mesh_join(top, 'hair_lei_top'); remesh(ot, 0.005, 5, tris=6000)
    ob = to_mesh_join(back, 'hair_lei_back'); remesh(ob, 0.007, 6, tris=3600)
    base, sheen, dk = hexc('#1c1622'), hexc('#6a6496'), hexc('#0c090e')
    def col(x, y, z):   # the cartoon "halo" highlight around the head, darker underneath
        ring = math.exp(-((y - R * 0.6) / 0.04) ** 2) * (0.7 + 0.3 * math.sin(math.atan2(x, z) * 7) ** 2)
        ring2 = math.exp(-((y + R * 1.2) / 0.05) ** 2) * 0.5
        c = mix(base, sheen, ring * 0.95 + ring2); return mix(dk, c, smooth((y + 0.6) / 0.4))
    paint(ot, col); paint(ob, col); return ot, ob

# ---------------------------------------------------------------- chunky cartoon hand (palm centre at origin, fingers +y, palm facing -x), curled to grip
def hand():
    S = []
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0, 0)); palm = bpy.context.active_object
    palm.scale = (0.032, 0.046, 0.046); palm.location = G(0, -0.002, 0); S.append(palm)
    for j, z in enumerate((-0.03, -0.01, 0.01, 0.03)):
        L = (0.03, 0.036, 0.034, 0.027)[j]
        p0 = (0.0, 0.032, z); p1 = (-0.004, 0.032 + L * 0.55, z); p2 = (-0.022, 0.032 + L * 0.85, z); p3 = (-0.04, 0.032 + L * 0.5, z * 0.95)
        S.append(strand([p0, p1, p2, p3], 0.0165, 0.0145))
    S.append(strand([(0.0, -0.008, 0.036), (-0.014, 0.014, 0.054), (-0.032, 0.03, 0.05), (-0.042, 0.03, 0.032)], 0.018, 0.015))  # thumb
    bpy.ops.mesh.primitive_cylinder_add(radius=0.026, depth=0.05, location=G(0, -0.05, 0)); wr = bpy.context.active_object; wr.rotation_euler = (math.pi / 2, 0, 0); S.append(wr)
    o = to_mesh_join(S, 'hand'); remesh(o, 0.003, 5, tris=1800); return o

# ---------------------------------------------------------------- tee sleeve (unit tube: radius 1, y -0.5..0.5, puffed hem at the bottom)
def sleeve():
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=1, depth=1, end_fill_type='NOTHING', location=(0, 0, 0)); o = bpy.context.active_object
    o.name = 'sleeve'; o.data.name = 'sleeve'
    activate(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.subdivide(number_cuts=4); bpy.ops.object.mode_set(mode='OBJECT')
    for v in o.data.vertices:
        z = v.co.z; t = 0.5 - z; a = math.atan2(v.co.y, v.co.x); r = 1 + 0.22 * math.sin(t * math.pi * 0.85) + 0.03 * math.sin(a * 4 + t * 3) * smooth(t)
        v.co.x, v.co.y = math.cos(a) * r, math.sin(a) * r
    m = o.modifiers.new('so', 'SOLIDIFY'); m.thickness = 0.09; m.offset = -1; bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.1, minor_radius=0.08, major_segments=24, minor_segments=6, location=(0, 0, -0.47)); hem = bpy.context.active_object
    o = to_mesh_join([o, hem], 'sleeve'); o.data.shade_smooth(); return o

# ---------------------------------------------------------------- shorts leg (real size, along y, centred: short and chunky)
LEG_T = 0.30
def shorts_leg():
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.098, depth=LEG_T, end_fill_type='NGON', location=(0, 0, 0)); o = bpy.context.active_object
    activate(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.subdivide(number_cuts=3); bpy.ops.object.mode_set(mode='OBJECT')
    for v in o.data.vertices:
        x, y, z = v.co.x, v.co.y, v.co.z; t = (LEG_T / 2 - z) / LEG_T; a = math.atan2(y, x)
        if math.hypot(x, y) > 0.01:
            k = 1 + 0.1 * smooth((t - 0.5) / 0.5) + 0.03 * math.sin(a * 4 + t * 9) * math.sin(t * math.pi)
            v.co.x, v.co.y = x * k, y * k
    bpy.ops.mesh.primitive_torus_add(major_radius=0.108, minor_radius=0.011, major_segments=24, minor_segments=6, location=(0, 0, -LEG_T / 2 + 0.01)); hem = bpy.context.active_object
    o = to_mesh_join([o, hem], 'shorts_leg'); o.data.shade_smooth(); return o

# ---------------------------------------------------------------- big round cartoon sneaker (centred on the foot: toes towards +z)
def shoe(name, stripe):
    bpy.ops.mesh.primitive_cube_add(size=1, location=G(0, 0.01, 0.01)); up = bpy.context.active_object; up.scale = (0.13, 0.25, 0.1)
    activate(up); bpy.ops.object.transform_apply(scale=True)
    for v in up.data.vertices:   # a bulbous toe, a higher heel
        gz = -v.co.y
        if gz > 0: v.co.x *= 1.12; v.co.z += 0.012
        if gz < -0.05 and v.co.z > 0: v.co.z += 0.02
    m = up.modifiers.new('ss', 'SUBSURF'); m.levels = 3; bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.ops.mesh.primitive_cube_add(size=1, location=G(0, -0.045, 0.012)); so = bpy.context.active_object; so.scale = (0.15, 0.27, 0.03)
    b = so.modifiers.new('bv', 'BEVEL'); b.width = 0.012; b.segments = 3; activate(so); bpy.ops.object.modifier_apply(modifier=b.name)
    o = to_mesh_join([up, so], name); o.data.shade_smooth()
    white, sole, st = hexc('#f7f5f0'), hexc('#d9d4c8'), hexc(stripe)
    def col(x, y, z):
        if y < -0.03: return sole
        if abs(y - 0.0 - z * 0.12) < 0.012 and abs(x) > 0.045 and -0.08 < z < 0.08: return st
        if y > 0.03 and z > -0.02 and abs(x) < 0.03: return st                    # laces panel
        return white
    paint(o, col); return o

clear()
parts = [head(), torso('torso_gabri', prof_gabri, belly=0.012), torso('torso_lei', prof_lei, front=0.82, shoulder=0.016), hair_gabri(), hair_spiky(), *hair_lei(), hand(), sleeve(), shorts_leg(), shoe('shoe_gabri', '#2f6fb0'), shoe('shoe_lei', '#e8556a')]
for o in parts:   # only the torsos carry UVs (the shirt print)
    if not (o.name.startswith('torso') or o.name == 'head'):
        while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])
for o in bpy.context.scene.objects: o.select_set(o in parts)
for o in list(bpy.context.scene.objects):
    if o not in parts: bpy.data.objects.remove(o)
for o in parts:   # bake every object transform into the vertices: the game uses the bare geometry
    activate(o); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
for o in parts: print(o.name, len(o.data.vertices), 'verts', sum(len(p.vertices) - 2 for p in o.data.polygons), 'tris')
bpy.ops.export_scene.gltf(filepath=os.path.abspath(OUT), export_format='GLTF_SEPARATE', export_apply=True, export_vertex_color='ACTIVE', export_materials='NONE', export_normals=True, export_texcoords=True, export_yup=True)
# served as a .js module (glTF JSON with the buffer embedded); the game turns it into a GLB in memory
import json, base64
src = os.path.abspath(OUT); gl = json.load(open(src)); d = os.path.dirname(src)
for b in gl['buffers']:
    binp = os.path.join(d, b['uri']); b['uri'] = 'data:application/octet-stream;base64,' + base64.b64encode(open(binp, 'rb').read()).decode(); os.remove(binp)
J = os.path.splitext(src)[0] + '.js'   # a JS module: the page may not fetch the data: URIs a plain .gltf/.json would use
open(J, 'w').write('// glTF made in Blender (' + os.path.basename(__file__) + '), shipped as a JS module: the page may not fetch data: URIs\nexport default ' + json.dumps(gl, separators=(',', ':')) + ';\n'); os.remove(src)
print('exported', J, os.path.getsize(J), 'bytes')
