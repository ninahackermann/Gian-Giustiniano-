"""PULLI Grand Tour - the selectable karts, modelled in Blender (run headless: python art/karts.py).

Original designs (no copies of other games' vehicles):
  freccia - "Freccia Laguna": a single-seat-style racer widened for two, pointed nose, wings, a cockatiel-crest fin
  cocco   - "Cocco Buggy": a coconut-shell hull, bamboo roll bar and bumper, hibiscus flowers, a feather flag
  gelato  - "Gelato Retro": a rounded fifties roadster with chrome grille and bumpers and an ice-cream cone on the boot
Each kart is exported as up to four meshes: <id>_paint (takes the garage paint), <id>_trim (vertex colours),
<id>_chrome and <id>_glass. Game space: x right, y up, z forward, ground at y = 0; the wheels (drawn by the game) sit at
x = +-0.86, z = +-1.4, radius 0.36; the two seats are at x = +-0.42, z = -0.38, the steering wheel at (0.42, 0.96, 0.24).
"""
import bpy, bmesh, math, os, json, base64
from mathutils import Vector

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'game', 'karts.gltf')

def G(x, y, z): return Vector((x, -z, y))
def lerp(a, b, t): return a + (b - a) * t
def smooth(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def link(o): bpy.context.scene.collection.objects.link(o); return o
def activate(o):
    for x in bpy.context.scene.objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active = o
def hexc(h):
    def lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return tuple(lin(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5))

def colour(o, fn):
    """vertex colours: fn is a hex string or a function of the game-space position returning a hex string"""
    if o.type != 'MESH':
        activate(o); bpy.ops.object.convert(target='MESH')
    activate(o); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    me = o.data; ca = me.color_attributes.new('Col', 'BYTE_COLOR', 'POINT')
    for i, v in enumerate(me.vertices):
        h = fn if isinstance(fn, str) else fn(v.co.x, v.co.z, -v.co.y)
        ca.data[i].color = (*hexc(h), 1.0)
    return o

def ell(c, r, seg=18):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1, location=G(*c)); o = bpy.context.active_object
    o.scale = (r[0], r[2], r[1]); return o

def box(c, s, bev=0.02, segs=3, rx=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=G(*c)); o = bpy.context.active_object
    o.scale = (s[0], s[2], s[1]); o.rotation_euler = (-rx, 0, 0)
    activate(o); bpy.ops.object.transform_apply(scale=True)
    if bev > 0:
        m = o.modifiers.new('bv', 'BEVEL'); m.width = bev; m.segments = segs; bpy.ops.object.modifier_apply(modifier=m.name)
    return o

def cyl(c, r, depth, axis='y', seg=24, r2=None):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=seg, radius=r, depth=depth, location=G(*c))
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=seg, radius1=r, radius2=r2, depth=depth, location=G(*c))
    o = bpy.context.active_object
    if axis == 'x': o.rotation_euler = (0, math.pi / 2, 0)
    elif axis == 'z': o.rotation_euler = (math.pi / 2, 0, 0)
    elif axis == '-y': o.rotation_euler = (math.pi, 0, 0)
    return o

def catmull(pts, n=8):
    P = [Vector(p) for p in pts]; P = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]; out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for j in range(n):
            t = j / n; t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(P[-2]); return out

def tube(pts, r0, r1=None, n=6, res=2, prof=None):
    """a round tube along game-space points (bars, pipes, struts, fins)"""
    r1 = r0 if r1 is None else r1
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1.0; cu.bevel_resolution = res; cu.use_fill_caps = True
    path = catmull(pts, n) if len(pts) > 2 else [Vector(p) for p in pts]
    sp = cu.splines.new('POLY'); sp.points.add(len(path) - 1)
    for i, p in enumerate(path):
        t = i / (len(path) - 1); sp.points[i].co = (*G(*p), 1.0); sp.points[i].radius = prof(t) if prof else lerp(r0, r1, t)
    o = link(bpy.data.objects.new('t', cu)); activate(o); bpy.ops.object.convert(target='MESH'); return o

def ring(c, rx, ry, r, plane='xy', n=28):
    """a closed loop (grille surround, rims): plane 'xy' faces forward, 'xz' lies flat"""
    pts = []
    for i in range(n + 1):
        a = i / n * math.pi * 2
        pts.append((c[0] + math.cos(a) * rx, c[1] + math.sin(a) * ry, c[2]) if plane == 'xy' else (c[0] + math.cos(a) * rx, c[1], c[2] + math.sin(a) * ry))
    return tube(pts, r, n=1)

def loft(secs, NC=32, xc=0.0):
    """a smooth shell through cross-sections (z, yc, hw, hh, nTop, nBot): superellipses, closed at both ends"""
    bm = bmesh.new(); rows = []
    for (z, yc, hw, hh, nt, nb) in secs:
        row = []
        for j in range(NC):
            a = j / NC * math.pi * 2; c, s = math.cos(a), math.sin(a); n = nt if s > 0 else nb
            x = xc + hw * math.copysign(abs(c) ** (2 / n), c); y = yc + hh * math.copysign(abs(s) ** (2 / n), s)
            row.append(bm.verts.new(G(x, y, z)))
        rows.append(row)
    for i in range(len(rows) - 1):
        for j in range(NC):
            bm.faces.new([rows[i][j], rows[i][(j + 1) % NC], rows[i + 1][(j + 1) % NC], rows[i + 1][j]])
    for row, rev in ((rows[0], True), (rows[-1], False)):
        f = bm.faces.new(row[::-1] if rev else row)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('loft'); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new('loft', me))
    m = o.modifiers.new('ss', 'SUBSURF'); m.levels = 1; activate(o); bpy.ops.object.modifier_apply(modifier=m.name)
    return o

def join(objs, name, smooth_angle=40):
    objs = [o for o in objs if o]
    for o in objs:
        if o.type != 'MESH': activate(o); bpy.ops.object.convert(target='MESH')
    for o in bpy.context.scene.objects: o.select_set(False)
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    if len(objs) > 1: bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active; o.name = name; o.data.name = name
    try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(smooth_angle))
    except Exception: bpy.ops.object.shade_smooth()
    return o

def seats(T, col, back_col=None):
    for x in (-0.42, 0.42):
        T.append(colour(box((x, 0.6, -0.36), (0.5, 0.12, 0.52), 0.04), col))
        T.append(colour(box((x, 0.86, -0.68), (0.48, 0.42, 0.12), 0.05, rx=-0.22), back_col or col))

def column(T, top=(0.42, 0.9, 0.34), bottom=(0.42, 0.74, 0.6)):
    T.append(colour(tube([top, bottom], 0.024), '#1b1c20'))

# ================================================================ Freccia Laguna
def freccia():
    P, T, M = [], [], []
    # the monocoque: pointed nose, dash cowl, low cockpit deck for two, engine cover with headrest humps, tapered tail
    P.append(loft([(2.52, 0.33, 0.02, 0.02, 2.4, 2.4), (2.45, 0.33, 0.08, 0.06, 2.4, 2.4), (2.15, 0.37, 0.17, 0.1, 2.4, 3), (1.65, 0.43, 0.27, 0.15, 2.4, 3),
                   (1.15, 0.5, 0.4, 0.2, 2.6, 3), (0.78, 0.55, 0.55, 0.23, 2.6, 3), (0.58, 0.48, 0.66, 0.15, 3, 3), (0.32, 0.44, 0.7, 0.18, 3.2, 3),
                   (-0.62, 0.44, 0.7, 0.18, 3.2, 3), (-0.9, 0.5, 0.66, 0.22, 3, 3), (-1.08, 0.6, 0.56, 0.34, 2.4, 3), (-1.5, 0.58, 0.46, 0.3, 2.4, 3),
                   (-1.9, 0.54, 0.32, 0.22, 2.4, 3), (-2.16, 0.5, 0.18, 0.13, 2.4, 3), (-2.26, 0.5, 0.03, 0.03, 2.4, 3)], NC=36))
    # side pods: the cockpit walls, with air intakes
    for sx in (-1, 1):
        P.append(loft([(0.62, 0.48, 0.02, 0.02, 2.4, 3), (0.5, 0.5, 0.12, 0.16, 2.4, 3), (0.2, 0.52, 0.17, 0.2, 2.6, 3), (-0.6, 0.5, 0.17, 0.2, 2.6, 3),
                       (-0.9, 0.44, 0.1, 0.12, 2.4, 3), (-1.0, 0.42, 0.02, 0.02, 2.4, 3)], NC=28, xc=sx * 0.8))
        T.append(colour(ell((sx * 0.8, 0.5, 0.52), (0.1, 0.12, 0.03)), '#22252b'))            # intake mouth
        T.append(colour(ell((sx * 0.975, 0.52, -0.2), (0.012, 0.11, 0.11)), '#ff8a3d'))        # orange "cheek" roundel: the cockatiel's blush
    T.append(colour(ell((0, 0.35, 2.36), (0.12, 0.085, 0.2)), '#fbfaf6'))                     # white nose cone
    # front wing: two elements and orange end plates, hung from the nose
    T.append(colour(box((0, 0.16, 2.3), (2.0, 0.035, 0.32), 0.014), '#fbfaf6'))
    T.append(colour(box((0, 0.22, 2.2), (1.86, 0.028, 0.16), 0.012, rx=0.25), '#2ec4b6'))
    for sx in (-1, 1):
        T.append(colour(box((sx * 1.0, 0.22, 2.26), (0.03, 0.17, 0.42), 0.012), '#ff8a3d'))
        T.append(colour(box((sx * 0.13, 0.24, 2.3), (0.03, 0.13, 0.16), 0.01), '#22252b'))
    # rear wing on two struts
    P.append(box((0, 1.12, -2.1), (1.8, 0.045, 0.36), 0.016))
    T.append(colour(box((0, 1.21, -2.0), (1.78, 0.03, 0.18), 0.012, rx=0.35), '#fbfaf6'))
    for sx in (-1, 1):
        T.append(colour(box((sx * 0.92, 1.12, -2.07), (0.03, 0.32, 0.52), 0.012), '#ff8a3d'))
        M.append(tube([(sx * 0.22, 0.72, -1.9), (sx * 0.22, 1.1, -2.08)], 0.03))
    # the crest fin on the engine cover: three swept yellow feathers
    for k, (dz, h) in enumerate(((0.0, 0.34), (-0.12, 0.28), (-0.24, 0.2))):
        T.append(colour(tube([(0, 0.92, -1.12 + dz), (0, 0.98 + h * 0.6, -1.22 + dz), (0, 0.96 + h, -1.45 + dz), (0, 0.9 + h * 0.9, -1.62 + dz)],
                             0.05, prof=lambda t: 0.055 * (1 - 0.85 * t) + 0.006), '#ffd23f' if k == 0 else '#ffe680'))
    # suspension arms, exhaust
    for sx in (-1, 1):
        for z0, z1 in ((1.48, 1.4), (1.3, 1.4), (-1.3, -1.38), (-1.5, -1.38)):
            M.append(tube([(sx * 0.3, 0.42, z0), (sx * 0.74, 0.36, z1)], 0.022))
    M.append(cyl((-0.12, 0.55, -2.24), 0.06, 0.24, 'z')); M.append(cyl((0.12, 0.55, -2.24), 0.06, 0.24, 'z'))
    for x in (-0.42, 0.42): T.append(colour(ell((x, 0.98, -0.8), (0.18, 0.16, 0.08)), '#22252b'))   # headrests
    seats(T, '#2b2e36', '#3a3e48'); column(T)
    T.append(colour(box((0, 0.74, 0.62), (1.3, 0.12, 0.2), 0.04), '#22252b'))                  # dashboard
    return P, T, M, []

# ================================================================ Cocco Buggy
def cocco():
    P, T, M = [], [], []
    def shell(scale, col_fn, flip=False):
        o = ell((0, 0.64, 0), (0.92 * scale, 0.56 * scale, 1.92 * scale), seg=40)
        activate(o); bpy.ops.object.transform_apply(scale=True)
        bm = bmesh.new(); bm.from_mesh(o.data)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > 0.6405], context='VERTS')     # keep the lower half: a bowl
        if flip: bmesh.ops.reverse_faces(bm, faces=bm.faces)
        bm.to_mesh(o.data); bm.free(); return colour(o, col_fn)
    def husk(x, y, z):   # coconut husk: brown with fibrous streaks running along the shell
        k = math.sin(math.atan2(y - 0.64, x) * 23 + z * 3.0) * 0.5 + math.sin(z * 17 + x * 9) * 0.25
        return '#6b4426' if k > 0.35 else '#7d5230' if k > -0.2 else '#5a3720'
    T.append(shell(1.0, husk)); T.append(shell(0.955, '#f6efdc', flip=True))
    T.append(colour(ring((0, 0.64, 0), 0.9, 1.9, 0.05, plane='xz', n=40), '#fbf6e8'))            # the white rim of coconut flesh
    P.append(ring((0, 0.42, 0), 0.82, 1.66, 0.035, plane='xz', n=40))                             # painted band round the hull
    # the three "eyes" of the coconut on the nose
    for x, y in ((-0.12, 0.5), (0.12, 0.5), (0, 0.38)):
        T.append(colour(ell((x, y, 1.86 - abs(x) * 0.3), (0.05, 0.05, 0.03)), '#3b2414'))
    # bamboo: roll bar, front bumper and its posts, with darker nodes
    bam, node = '#d9c27a', '#a88d45'
    def bamboo(pts, r):
        T.append(colour(tube(pts, r), bam))
    bamboo([(-0.72, 0.58, -0.88), (-0.72, 1.2, -0.92), (-0.55, 1.34, -0.92), (0.55, 1.34, -0.92), (0.72, 1.2, -0.92), (0.72, 0.58, -0.88)], 0.045)
    for p in ((-0.72, 0.8, -0.89), (0.72, 0.8, -0.89), (-0.72, 1.06, -0.91), (0.72, 1.06, -0.91), (-0.25, 1.34, -0.92), (0.25, 1.34, -0.92)):
        T.append(colour(ell(p, (0.055, 0.055, 0.055)), node))
    bamboo([(-0.74, 0.34, 1.98), (0, 0.36, 2.06), (0.74, 0.34, 1.98)], 0.045)
    for sx in (-1, 1): bamboo([(sx * 0.4, 0.36, 2.02), (sx * 0.4, 0.4, 1.7)], 0.03)
    for sx in (-1, 1): T.append(colour(cyl((sx * 0.3, 0.4, -1.92), 0.055, 0.34, 'z'), bam))      # bamboo exhausts
    # hibiscus on both sides of the nose
    for sx in (-1, 1):
        cx, cy, cz = sx * 0.62, 0.56, 1.2
        for k in range(5):
            a = k / 5 * math.pi * 2 + 0.3
            T.append(colour(ell((cx + sx * 0.02, cy + math.sin(a) * 0.075, cz + math.cos(a) * 0.075), (0.02, 0.07, 0.07)), '#ff4f7b'))
        T.append(colour(ell((cx + sx * 0.04, cy, cz), (0.03, 0.035, 0.035)), '#ffd23f'))
        T.append(colour(tube([(cx + sx * 0.04, cy, cz), (cx + sx * 0.1, cy + 0.04, cz + 0.02)], 0.01), '#ffd23f'))
    # feather flag at the back
    M.append(tube([(0.62, 0.6, -1.5), (0.62, 1.62, -1.6)], 0.018))
    T.append(colour(tube([(0.62, 1.6, -1.6), (0.62, 1.72, -1.85), (0.62, 1.66, -2.12)], 0.05, prof=lambda t: 0.06 * math.sin(math.pi * min(1, t * 1.2 + 0.1)) + 0.004), '#ffd23f'))
    T.append(colour(tube([(0.62, 1.52, -1.6), (0.62, 1.58, -1.82), (0.62, 1.5, -2.02)], 0.04, prof=lambda t: 0.045 * math.sin(math.pi * min(1, t * 1.2 + 0.1)) + 0.004), '#c9ccd3'))
    for sx in (-1, 1): T.append(colour(ell((sx * 0.4, 0.6, 1.8), (0.1, 0.08, 0.05)), '#fff6d6'))   # headlamps
    seats(T, '#c9a46a', '#b48c52'); column(T)
    P.append(box((0, 0.7, 0.62), (1.2, 0.16, 0.22), 0.05))                                      # dashboard
    return P, T, M, []

# ================================================================ Gelato Retro
def gelato():
    P, T, M = [], [], []
    P.append(loft([(2.36, 0.5, 0.28, 0.1, 2.4, 3), (2.26, 0.5, 0.56, 0.2, 2.4, 3), (1.9, 0.54, 0.7, 0.25, 2.6, 3), (1.2, 0.56, 0.72, 0.25, 2.8, 3),
                   (0.78, 0.58, 0.72, 0.24, 2.8, 3), (0.6, 0.5, 0.72, 0.15, 3, 3), (-0.86, 0.5, 0.72, 0.15, 3, 3), (-1.04, 0.6, 0.72, 0.26, 2.8, 3),
                   (-1.8, 0.58, 0.7, 0.25, 2.6, 3), (-2.2, 0.52, 0.56, 0.2, 2.4, 3), (-2.32, 0.5, 0.28, 0.1, 2.4, 3)], NC=36))
    # round fenders over the wheels: their tops show the paint, the lower half of each wheel stays visible
    for sx in (-1, 1):
        for wz in (1.4, -1.4):
            P.append(loft([(wz + 0.62, 0.6, 0.04, 0.04, 2.2, 2.6), (wz + 0.5, 0.62, 0.16, 0.18, 2.2, 2.6), (wz + 0.2, 0.64, 0.2, 0.22, 2.2, 2.6), (wz - 0.2, 0.64, 0.2, 0.22, 2.2, 2.6),
                           (wz - 0.5, 0.62, 0.16, 0.18, 2.2, 2.6), (wz - 0.62, 0.6, 0.04, 0.04, 2.2, 2.6)], NC=28, xc=sx * 0.86))
        # headlamps in the front fenders, tail lamps in the rear ones
        M.append(ell((sx * 0.86, 0.7, 1.98), (0.13, 0.13, 0.05)))
        T.append(colour(ell((sx * 0.86, 0.7, 2.01), (0.105, 0.105, 0.04)), '#fff8dc'))
        T.append(colour(ell((sx * 0.86, 0.72, -1.99), (0.07, 0.09, 0.04)), '#ff3b3b'))
        M.append(tube([(sx * 0.725, 0.5, 0.8), (sx * 0.725, 0.5, -0.82)], 0.016))                  # side chrome strip
    # chrome: oval grille with bars, bumpers, windscreen frame
    M.append(ring((0, 0.47, 2.37), 0.3, 0.13, 0.025))
    for k in range(4): M.append(tube([(-0.27 + abs(k - 1.5) * 0.03, 0.4 + k * 0.045, 2.36), (0.27 - abs(k - 1.5) * 0.03, 0.4 + k * 0.045, 2.36)], 0.012))
    T.append(colour(ell((0, 0.47, 2.34), (0.28, 0.12, 0.03)), '#1d1e22'))
    M.append(tube([(-0.92, 0.36, 2.22), (-0.6, 0.35, 2.38), (0, 0.34, 2.44), (0.6, 0.35, 2.38), (0.92, 0.36, 2.22)], 0.045))
    M.append(tube([(-0.95, 0.32, -2.28), (-0.6, 0.31, -2.42), (0, 0.3, -2.48), (0.6, 0.31, -2.42), (0.95, 0.32, -2.28)], 0.045))
    M.append(tube([(-0.7, 0.72, 0.66), (-0.72, 1.12, 0.52), (0.72, 1.12, 0.52), (0.7, 0.72, 0.66)], 0.025))
    M.append(ell((0, 0.81, 1.95), (0.04, 0.03, 0.12)))                                            # bonnet ornament
    GL = [box((0, 0.92, 0.585), (1.4, 0.38, 0.01), 0.0, rx=-0.33)]                                # the windscreen
    for sx in (-1, 1): M.append(cyl((sx * 0.45, 0.3, -2.28), 0.05, 0.28, 'z'))                   # exhausts
    # the ice-cream cone on the boot: waffle cone, three scoops, a cherry
    def waffle(x, y, z):
        k = (math.floor((y * 14 + math.atan2(x, z + 1.55) * 3) % 2) + math.floor((y * 14 - math.atan2(x, z + 1.55) * 3) % 2)) % 2
        return '#d79b4e' if k else '#c2843c'
    T.append(colour(cyl((0, 1.0, -1.55), 0.15, 0.4, '-y', seg=24, r2=0.01), waffle))
    for (dx, dy, r, c) in ((0, 1.27, 0.16, '#ff9ec4'), (-0.03, 1.45, 0.14, '#a8f0c8'), (0.02, 1.6, 0.12, '#fff3d6')):
        T.append(colour(ell((dx, dy, -1.55), (r, r * 0.9, r)), c))
    T.append(colour(ell((0.02, 1.74, -1.55), (0.045, 0.045, 0.045)), '#e0203a'))
    seats(T, '#fff1d8', '#f6e2c0'); column(T)
    T.append(colour(box((0, 0.76, 0.62), (1.36, 0.16, 0.22), 0.05), '#fff1d8'))                    # cream dashboard
    return P, T, M, GL


# ================================================================ Banana Sbucciata (a half-peeled banana: peel flaps curling back behind the seats)
def banana_sec(z):
    """centre height and half sizes of the banana at z: it curves up at both ends and is ridged like the real fruit"""
    t = max(-1.0, min(1.0, z / 2.4))
    yc = 0.5 + 0.34 * t * t + 0.06 * t
    w = 0.74 * (1 - abs(t) ** 2.6) ** 0.55 + 0.02
    return yc, w, w * 0.78

def banana_body(z0, z1, n=30, NC=30, dip=None):
    bm = bmesh.new(); rows = []
    for i in range(n + 1):
        z = lerp(z0, z1, i / n); yc, hw, hh = banana_sec(z); row = []
        for j in range(NC):
            a = j / NC * math.pi * 2; c, sn = math.cos(a), math.sin(a)
            k = 1 + 0.035 * math.cos(a * 5 + 0.3)                                  # five soft ridges
            x, y = hw * k * c, hh * k * sn
            if dip and sn > 0: y = min(y, dip(z) - yc + 0.0) if dip(z) is not None else y   # the open cockpit: the top is pressed down
            row.append(bm.verts.new(G(x, yc + y, z)))
        rows.append(row)
    for i in range(n):
        for j in range(NC):
            bm.faces.new([rows[i][j], rows[i][(j + 1) % NC], rows[i + 1][(j + 1) % NC], rows[i + 1][j]])
    bm.faces.new(rows[0][::-1]); bm.faces.new(rows[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('banana'); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new('banana', me))
    m = o.modifiers.new('ss', 'SUBSURF'); m.levels = 1; activate(o); bpy.ops.object.modifier_apply(modifier=m.name)
    return o

def peel(z_root, side, length=1.05, width=0.36, curl=1.0):
    """one flap of peel, hanging from the cockpit rim and curling outwards and backwards"""
    bm = bmesh.new(); rows = []; NL, NW = 12, 4
    yc, hw, hh = banana_sec(z_root)
    for i in range(NL + 1):
        t = i / NL; ang = side * (0.35 + 1.9 * t * curl)                            # rolls out from the rim
        r = hw * 0.98 + 0.25 * t * t
        cx, cy, cz = math.sin(ang) * r, 0.66 + 0.06 * math.sin(t * math.pi) - 0.42 * t * t, z_root - length * t
        w = width * (1 - 0.75 * t) * (1 - 0.3 * (1 - t) ** 6)
        row = []
        for j in range(NW + 1):
            u = (j / NW - 0.5) * w
            row.append(bm.verts.new(G(cx, cy + u * 0.15, cz + u)))
        rows.append(row)
    for i in range(NL):
        for j in range(NW):
            bm.faces.new([rows[i][j], rows[i][j + 1], rows[i + 1][j + 1], rows[i + 1][j]])
    me = bpy.data.meshes.new('peel'); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new('peel', me))
    m = o.modifiers.new('so', 'SOLIDIFY'); m.thickness = 0.035; activate(o); bpy.ops.object.modifier_apply(modifier=m.name)
    m = o.modifiers.new('ss', 'SUBSURF'); m.levels = 1; bpy.ops.object.modifier_apply(modifier=m.name)
    return o

def banana():
    P, T, M = [], [], []
    def skin(x, y, z):   # ripe yellow with brown sugar spots, darker along the ridges' undersides
        yc, hw, hh = banana_sec(max(-2.3, min(2.3, z)))
        n = math.sin(x * 23 + z * 7) * math.sin(z * 19 - y * 13) + math.sin(x * 41 - z * 29) * 0.5
        if n > 1.22: return '#8a5a24'
        if n > 1.12: return '#d4a73a'
        return '#ffd84a' if y > yc - hh * 0.3 else '#f2c232'
    def dip(z):   # open from just behind the dash to the seat backs
        if -0.98 < z < 0.62: return 0.62 + 0.18 * (smooth((z - 0.45) / 0.17) + smooth((-0.82 - z) / 0.16))
        return None
    T.append(colour(banana_body(-2.38, 2.38, dip=dip), skin))
    # the fruit inside: a cream floor where the travellers sit
    T.append(colour(box((0, 0.6, -0.18), (1.18, 0.05, 1.5), 0.05), '#fff1c8'))
    # peel flaps rolled back from the rim: two on each side, one over the tail
    for side in (-1, 1):
        T.append(colour(peel(-0.86, side, 1.25, 0.5, 1.0), skin))
        T.append(colour(peel(-0.3, side, 1.0, 0.42, 0.8), skin))
    # stem at the nose, dark blossom end at the tail
    T.append(colour(tube([(0, 0.98, 2.3), (0, 1.12, 2.45), (0, 1.2, 2.62)], 0.07, 0.05), '#6b4a1e'))
    T.append(colour(ell((0, 1.18, 2.63), (0.06, 0.04, 0.06)), '#3b2410'))
    T.append(colour(ell((0, 1.12, -2.38), (0.07, 0.07, 0.05)), '#3b2410'))
    # painted parts: rounded mudguards over the wheels, a front bumper rail
    for sx in (-1, 1):
        for wz in (1.4, -1.4):
            P.append(loft([(wz + 0.48, 0.74, 0.03, 0.03, 2.2, 2.2), (wz + 0.36, 0.78, 0.18, 0.05, 2.2, 2.2), (wz, 0.8, 0.2, 0.05, 2.2, 2.2), (wz - 0.36, 0.78, 0.18, 0.05, 2.2, 2.2), (wz - 0.48, 0.74, 0.03, 0.03, 2.2, 2.2)], NC=24, xc=sx * 0.88))
            M.append(tube([(sx * 0.5, 0.6, wz + 0.1), (sx * 0.82, 0.76, wz + 0.05)], 0.025))     # mudguard stays
    P.append(tube([(-0.6, 0.42, 1.98), (0, 0.4, 2.12), (0.6, 0.42, 1.98)], 0.05))
    for sx in (-1, 1): M.append(cyl((sx * 0.28, 0.5, -2.1), 0.055, 0.3, 'z'))                    # exhausts
    for sx in (-1, 1): T.append(colour(ell((sx * 0.34, 0.74, 1.8), (0.09, 0.07, 0.05)), '#fff8dc'))   # headlamps
    seats(T, '#fff1c8', '#f4dfa6'); column(T)
    T.append(colour(box((0, 0.74, 0.6), (1.1, 0.14, 0.2), 0.05), '#f4dfa6'))                     # dashboard
    return P, T, M, []

bpy.ops.wm.read_factory_settings(use_empty=True)
parts = []
for kid, fn in (('freccia', freccia), ('cocco', cocco), ('gelato', gelato), ('banana', banana)):
    P, T, M, GL = fn()
    parts.append(join(P, kid + '_paint')); parts.append(join(T, kid + '_trim')); parts.append(join(M, kid + '_chrome'))
    if GL: parts.append(join(GL, kid + '_glass'))
for o in list(bpy.context.scene.objects):
    if o not in parts: bpy.data.objects.remove(o)
for o in parts:
    while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])
    if not o.name.endswith('_trim'):
        while o.data.color_attributes: o.data.color_attributes.remove(o.data.color_attributes[0])
    print(o.name, len(o.data.vertices), 'verts', sum(len(p.vertices) - 2 for p in o.data.polygons), 'tris')
bpy.ops.export_scene.gltf(filepath=os.path.abspath(OUT), export_format='GLTF_SEPARATE', export_apply=True, export_vertex_color='ACTIVE', export_materials='NONE', export_normals=True, export_texcoords=False, export_yup=True)
src = os.path.abspath(OUT); gl = json.load(open(src)); d = os.path.dirname(src)
for b in gl['buffers']:
    binp = os.path.join(d, b['uri']); b['uri'] = 'data:application/octet-stream;base64,' + base64.b64encode(open(binp, 'rb').read()).decode(); os.remove(binp)
J = os.path.splitext(src)[0] + '.js'   # a JS module: the page may not fetch the data: URIs a plain .gltf/.json would use
open(J, 'w').write('// glTF made in Blender (' + os.path.basename(__file__) + '), shipped as a JS module: the page may not fetch data: URIs\nexport default ' + json.dumps(gl, separators=(',', ':')) + ';\n'); os.remove(src)
print('exported', J, os.path.getsize(J), 'bytes')
