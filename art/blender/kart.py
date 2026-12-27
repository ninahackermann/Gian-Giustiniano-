"""I kart in stile cartone 3D lucido. Parte dai disegni di art/karts.py (forme arrotondate, corpo accorciato), con ruote,
vernici e dettagli nuovi. Lo Spider e' rimodellato da zero.
blender --background --python kart.py -- spider|freccia|cocco|gelato|banana|torta|luna|glitter|ombra|ufficio  file.blend  cartella_render  .../art/karts.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comune import *
import comune as K
ID, OUT, RD, SRC = sys.argv[sys.argv.index('--') + 1:]
start()
N = {'__file__': SRC, '__name__': 'karts_src'}
exec(compile(open(SRC, encoding='utf-8').read().split('\nbpy.ops.wm.read_factory_settings(use_empty=True)\nparts')[0], SRC, 'exec'), N)
box0, ell0, tube0, colour = N['box'], N['ell'], N['tube'], N['colour']
N['box'] = lambda c, s, bev=0.02, segs=3, rx=0.0: box0(c, s, min(s) * 0.46, 5, rx) if bev > 0 else box0(c, s, 0, 1, rx)     # spigoli tondi
def ell_(c, r, seg=18):
    if ID == 'banana' and c == (0, 1.12, -2.38): c, r = (0, 0.80, -2.36), (0.10, 0.10, 0.08)                                     # la punta ora tocca la coda
    return ell0(c, r, max(seg, 32))
N['ell'] = ell_
N['tube'] = lambda pts, r0, r1=None, n=6, res=2, prof=None: tube0(pts, r0, r1, 1 if n == 1 else 12, 5, prof)
def cushion(c, w, h, d, rx=0.0):      # cuscino imbottito: superellisse gonfia
    R = Matrix.Rotation(-rx, 3, 'X'); rows = []
    for k, z in ((0.001, -1), (0.55, -0.98), (0.85, -0.82), (0.97, -0.45), (1, 0), (0.97, 0.45), (0.85, 0.82), (0.55, 1.0), (0.001, 1.06)):
        rows.append([V(*c) + R @ V(w / 2 * k * math.copysign(abs(math.cos(a)) ** 0.55, math.cos(a)), h / 2 * k * math.copysign(abs(math.sin(a)) ** 0.55, math.sin(a)), z * d / 2) for a in (2 * math.pi * j / 48 for j in range(48))])
    return mesh('cuscino', *grid(rows))
def seats(T, col, back_col=None, mid='#ffffff'):
    for x in (-0.42, 0.42):
        T.append(colour(cushion((x, 0.62, -0.36), 0.56, 0.58, 0.19, math.pi / 2), col)); T.append(colour(cushion((x, 0.93, -0.70), 0.56, 0.62, 0.20, 0.22), back_col or col))
        T.append(colour(cushion((x, 0.93, -0.655), 0.30, 0.36, 0.17, 0.22), mid))
        for y, z in ((0.93, -0.70),): T.append(colour(cushion((x, 1.235, -0.775), 0.30, 0.17, 0.15, 0.22), back_col or col))
N['seats'] = seats
def peel(z, side, length=1, width=1, curl=1):     # buccia spessa che si apre e ricade di lato
    z = -0.12 if z > -0.5 else -0.62; p = [(side * 0.50, 0.66, z), (side * 0.74, 0.86, z - 0.02), (side * 0.98, 0.84, z - 0.05), (side * 1.12, 0.62, z - 0.08), (side * 1.13, 0.42, z - 0.10)]
    return sweep('buccia', p, lambda t: 0.012 + 0.026 * (1 - t) ** 0.6, None, 6.5, lambda q: (q[0] * 0.8, 1.0, 0))
N['peel'] = peel
box, ell2, tube, loft, cyl = N['box'], N['ell'], N['tube'], N['loft'], N['cyl']

def spider():
    P, T, M = [], [], []; CR, DK = '#fff3dc', '#1d1c26'
    P.append(loft([(2.32, 0.50, 0.26, 0.07, 2.3, 2.6), (2.24, 0.50, 0.52, 0.16, 2.3, 2.6), (1.95, 0.54, 0.70, 0.24, 2.4, 2.8), (1.3, 0.60, 0.74, 0.29, 2.4, 3), (0.86, 0.62, 0.76, 0.27, 2.5, 3), (0.62, 0.50, 0.76, 0.16, 3, 3),
                   (-0.86, 0.50, 0.76, 0.16, 3, 3), (-1.06, 0.66, 0.76, 0.30, 2.5, 3), (-1.6, 0.68, 0.72, 0.31, 2.4, 3), (-2.05, 0.62, 0.58, 0.24, 2.3, 2.8), (-2.28, 0.56, 0.28, 0.09, 2.3, 2.6)], NC=40))
    for s in (-1, 1):
        P.append(loft([(1.0, 0.62, 0.03, 0.04, 2.2, 3), (0.8, 0.64, 0.10, 0.16, 2.2, 3), (-0.9, 0.64, 0.10, 0.17, 2.2, 3), (-1.15, 0.62, 0.03, 0.04, 2.2, 3)], NC=24, xc=s * 0.74))
        for wz, h in ((1.4, 0.0), (-1.4, 0.04)):
            P.append(loft([(wz + 0.70, 0.62, 0.03, 0.03, 2.1, 2.4), (wz + 0.55, 0.68, 0.17, 0.15, 2.1, 2.4), (wz + 0.15, 0.75 + h, 0.25, 0.20, 2.1, 2.4), (wz - 0.3, 0.73 + h, 0.23, 0.18, 2.1, 2.4), (wz - 0.62, 0.66, 0.13, 0.10, 2.1, 2.4), (wz - 0.76, 0.62, 0.03, 0.03, 2.1, 2.4)], NC=28, xc=s * 0.88))
        M.append(ell2((s * 0.50, 0.68, 2.0), (0.165, 0.165, 0.09))); T.append(colour(ell2((s * 0.50, 0.68, 2.05), (0.135, 0.135, 0.075)), '#fff9d8'))
        T.append(colour(ell2((s * 0.42, 0.66, -2.17), (0.15, 0.075, 0.06)), '#ff1f3d')); M.append(cyl((s * 0.24, 0.40, -2.2), 0.075, 0.34, 'z')); T.append(colour(ell2((s * 0.24, 0.40, -2.37), (0.055, 0.055, 0.02)), DK))
        T.append(colour(box((s * 0.86, 1.24, -2.02), (0.07, 0.30, 0.56), 0.02), CR)); T.append(colour(tube([(s * 0.42, 0.88, -1.86), (s * 0.44, 1.2, -2.0)], 0.045), CR))
        P.append(ell2((s * 0.86, 1.02, 0.62), (0.10, 0.075, 0.06))); P.append(ell2((s * 0.42, 0.93, -1.22), (0.20, 0.13, 0.42)))
        T.append(colour(ell2((s * 0.835, 0.64, -0.05), (0.022, 0.155, 0.20)), CR))
    P.append(box((0, 1.27, -2.02), (1.72, 0.085, 0.46), 0.02)); T.append(colour(ell2((0, 0.47, 2.24), (0.36, 0.085, 0.07)), DK))
    for y, z in ((0.33, 2.30), (0.31, -2.30)): T.append(colour(tube([(-0.80, y + 0.03, z * 0.93), (-0.5, y, z), (0, y - 0.01, z * 1.03), (0.5, y, z), (0.80, y + 0.03, z * 0.93)], 0.085), CR))
    M.append(tube([(-0.68, 0.82, 0.74), (-0.66, 1.16, 0.56), (0.66, 1.16, 0.56), (0.68, 0.82, 0.74)], 0.032)); GL = [box((0, 0.98, 0.64), (1.3, 0.36, 0.012), 0, rx=-0.45)]
    N['seats'](T, '#ff9d2e', '#ffb347'); N['column'](T); T.append(colour(box((0, 0.76, 0.62), (1.3, 0.17, 0.24), 0.05), DK))
    return P, T, M, GL
X = []; NEW = ID in ('torta', 'luna', 'glitter', 'ombra', 'ufficio', 'nocciolina')
trim = mat('finiture', '#ffffff', 0.27, 0.9, vc=True)
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kart_nuovi.py'), encoding='utf-8').read(), 'kart_nuovi.py', 'exec'))
P, T, M, GL = spider() if ID == 'spider' else {'torta': torta, 'luna': luna, 'glitter': glitter, 'ombra': ombra, 'ufficio': ufficio, 'nocciolina': nocciolina}[ID]() if NEW else N[ID]()

# volante tondo con tre razze
wc = V(0.42, 0.98, 0.24); tilt = Matrix.Rotation(-0.5, 3, 'X'); at = lambda x, y, z=0: tuple(wc + tilt @ V(x, y, z))
VL = [colour(tube([at(0.185 * math.cos(a), 0.185 * math.sin(a)) for a in (i / 40 * 2 * math.pi for i in range(41))], 0.034, n=1), {'torta': lambda x, y, z: '#ff8fbf' if y > 0.985 else '#e8ae62', 'luna': '#ffd86a', 'glitter': '#ff7ad0', 'ombra': '#f6ead0', 'ufficio': '#7a4524'}.get(ID, '#23212e'))]
for a in (math.pi / 2 + math.pi, 0.35, math.pi - 0.35): VL.append(colour(tube([at(0, 0), at(0.17 * math.cos(a), 0.17 * math.sin(a))], 0.02), '#d5dae6'))
VL.append(colour(ell2(at(0, 0, -0.01), (0.055, 0.055, 0.035)), '#ffcf1f')); vol = N['join'](VL, 'volante', 45)
if ID in ('cocco', 'banana', 'spider', 'gelato'):   # assali: prima le ruote sembravano staccate
    for z in (1.4, -1.4): M.append(tube([(-0.92, 0.36, z), (0.92, 0.36, z)], 0.05))

PAINT = {'spider': '#f0142f', 'freccia': '#0a8dff', 'cocco': '#ff4f6d', 'gelato': '#ff7fb6', 'banana': '#2fc552', 'torta': '#ff86b4', 'luna': '#3a2fb0', 'glitter': '#ffffff', 'ombra': '#0f7f86', 'ufficio': '#2f5fc4', 'nocciolina': '#26232c'}[ID]
RIM = {'spider': ('#ffc21c', '#fff3dc'), 'freccia': ('#ff7a1a', '#19e0cf'), 'cocco': ('#ffb347', '#ff4f6d'), 'gelato': ('#6ff0cf', '#fffaf0'), 'banana': ('#fff0b8', '#2fc552')}.get(ID, ('#ffffff', '#ffffff'))
BG = {'spider': '#ffb92e', 'freccia': '#ff9a4d', 'cocco': '#33cfc4', 'gelato': '#7fdcc4', 'banana': '#8f7bff', 'torta': '#8fdcf0', 'luna': '#2b2f7a', 'glitter': '#ffb3e0', 'ombra': '#ffc58a', 'ufficio': '#8fd8e8', 'nocciolina': '#ffc2d0'}[ID]
paintm = mat('vernice', PAINT, 0.24, 1.0, metal=0.12); paintm['tinta'] = 'vernice'; chrome = mat('cromature', '#e6ebf5', 0.09, 0.3, metal=1.0); glass = mat('vetro', '#bfeaff', 0.03, 1.0, glass=True)

ZK, YK = 0.78, 1.08
def stickers(o):
    """adesivi originali sulle fiancate: seguono la carrozzeria"""
    kind, y0, z0, k = {'spider': ('piuma', 0.80, 1.02, 0.15), 'freccia': ('fulmine', 0.62, -0.75, 0.20), 'cocco': ('fiore', 0.60, 0.30, 0.16), 'gelato': ('cuore', 0.72, 0.10, 0.17), 'banana': ('stella', 0.86, 1.10, 0.12)}[ID]; TB = bvh(o); N_ = 72
    pol = {'stella': lambda a: 0.52 + 0.48 * (0.5 + 0.5 * math.cos(5 * (a - math.pi / 2))) ** 1.5, 'fiore': lambda a: 0.62 + 0.38 * abs(math.cos(2.5 * a)), 'piuma': lambda a: 1 / math.sqrt((math.cos(a) / 1.0) ** 2 + (math.sin(a) / 0.36) ** 2) * (0.9 + 0.1 * math.cos(9 * a))}
    if kind == 'fulmine': Q = [(-1, -0.15), (0.05, 0.62), (0.0, 0.14), (1, 0.2), (-0.12, -0.62), (0.02, -0.12)]; pts = [(lerp(a[0], b[0], t / 12), lerp(a[1], b[1], t / 12)) for a, b in zip(Q, Q[1:] + Q[:1]) for t in range(12)]
    elif kind == 'cuore': pts = [(16 * math.sin(t) ** 3 / 17, (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 17) for t in (2 * math.pi * i / N_ for i in range(N_))]
    else: pts = [(math.cos(a) * pol[kind](a), math.sin(a) * pol[kind](a)) for a in (2 * math.pi * i / N_ for i in range(N_))]
    for s in (-1, 1):
        for nm_, c_, k_, off in (('adesivo_bordo', '#ffffff', 1.22, 0.004), ('adesivo', {'piuma': '#ffc21c', 'fulmine': '#ffd23f', 'fiore': '#ff5f8f', 'cuore': '#ff3f6e', 'stella': '#ff7a3d'}[kind], 1.0, 0.009)):
            rows = []
            for q in (0.001, 0.3, 0.6, 0.85, 1.0, 1.0):
                row = []
                for u, w in pts:
                    zz, yy = z0 * ZK + k * k_ * q * u, y0 * YK + 0.03 + k * k_ * q * w; h = TB.ray_cast(G((s * 3, yy, zz)), G((-s, 0, 0)))[0]; row.append(V((h.x if h else s * 0.8) + s * (off if len(rows) < 5 else -0.01), yy, zz))
                rows.append(row)
            xs = sorted(abs(p.x) for r in rows[:5] for p in r); md = xs[len(xs) // 2]
            for r in rows:
                for p in r: p.x = s * max(md - 0.05, min(md + 0.05, abs(p.x)))
            mesh(nm_, *grid(rows), mat(nm_ + '_' + kind if nm_ == 'adesivo' else nm_, c_, 0.25, 0.9))
for objs, nm, m in ((P, 'vernice', paintm), (T, 'finiture', trim), (M, 'cromature', chrome), (GL, 'vetro', glass)):
    if not objs: continue
    o = N['join'](objs, ID + '_' + nm, 45); o.data.materials.clear(); o.data.materials.append(m)
    for v in o.data.vertices:
        y = v.co.z
        if ID == 'banana' and y < 0.6: y = 0.6 - (0.6 - y) * 0.62           # la pancia toccava terra
        v.co.z = y * YK + 0.03; v.co.y *= ZK
    if nm == 'finiture':     # colori piu' vivi
        for q in o.data.color_attributes[0].data: c = q.color; g = 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]; q.color = (*(max(0, min(1, g + (k - g) * 1.22)) for k in c[:3]), 1)
    while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])
    if ID == 'spider' and nm == 'vernice':      # doppia striscia crema, tagliata nella carrozzeria
        bm = bmesh.new(); bm.from_mesh(o.data)
        for x in (-0.23, -0.06, 0.06, 0.23): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(x, 0, 0), plane_no=(1, 0, 0), dist=1e-5)
        for f_ in bm.faces: q = abs(f_.calc_center_median().x); f_.material_index = 1 if 0.06 < q < 0.23 else 0
        bm.to_mesh(o.data); bm.free(); o.data.materials.append(mat('strisce', '#fff3dc', 0.24, 1.0))
    if nm == 'vernice' and not NEW: stickers(o)

# ------------------------------------------------------------ ruote cicciotte
rub = mat('gomma', '#1c1b24', 0.45, 0.25); rimm = mat('cerchio', RIM[0], 0.2, 1.0, metal=0.15); acc = mat('cerchio_dettagli', RIM[1], 0.22, 1.0)
def wheel(name, s, z, R0, W):
    if NEW: return wheel_new(name, s, z, R0, W)
    c = V(s * 0.95, R0, z); h = W / 2; A = []
    A.append(lathe('gomma', [(R0 * 0.55, -h * 0.72), (R0 * 0.74, -h * 0.98), (R0 * 0.93, -h * 0.86), (R0, -h * 0.4), (R0, h * 0.4), (R0 * 0.93, h * 0.86), (R0 * 0.74, h * 0.98), (R0 * 0.55, h * 0.72)], rub, c, axis='x', soft=6))
    for i in range(18):     # tasselli morbidi del battistrada
        a = 2 * math.pi * i / 18
        for q in (-1, 1): b = a + (0.17 if q > 0 else 0); A.append(ell('tassello', c + V(q * h * 0.43, math.cos(b) * R0 * 0.985, math.sin(b) * R0 * 0.985), (h * 0.36, 0.02, 0.05), rub, (b, 0, 0), 12))
    f = lambda x: c.x + s * x
    A.append(torus('riga', (f(h * 0.93), c.y, c.z), R0 * 0.72, R0 * 0.72, 0.014, acc, (0, 0, math.pi / 2)))
    A.append(lathe('cerchio', [(0.001, 0), (R0 * 0.3, 0), (R0 * 0.52, s * 0.02), (R0 * 0.58, s * 0.075), (R0 * 0.62, s * 0.06), (R0 * 0.62, -s * 0.05)], rimm, (f(h * 0.62), c.y, c.z), axis='x', soft=4))
    for k in range(5):
        a = 2 * math.pi * k / 5 + 0.3; d = V(0, math.cos(a), math.sin(a)); A.append(sweep('razza', [V(f(h * 0.8), c.y, c.z) + d * 0.04, V(f(h * 0.74), c.y, c.z) + d * R0 * 0.52], (0.03, 0.04), acc, 1.2, (1, 0, 0)))
    A.append(ell('mozzo', (f(h * 0.82), c.y, c.z), (0.05, 0.075, 0.075), chrome))
    bpy.ops.object.select_all(action='DESELECT')
    for o in A: o.select_set(True)
    bpy.context.view_layer.objects.active = A[0]; bpy.ops.object.join(); o = A[0]; o.name = o.data.name = name
    o.data.transform(Matrix.Translation(-G(c))); o.location = G(c)          # origine al centro: la ruota gira sul suo asse
for s in (-1, 1):
    big = {'cocco': 0.05, 'banana': 0.02}.get(ID, 0)
    wheel('ruota_ant' + ('_L' if s > 0 else '_R'), s, 1.4 * ZK, 0.40 + big, 0.34); wheel('ruota_post' + ('_L' if s > 0 else '_R'), s, -1.4 * ZK, 0.43 + big, 0.40)

vc_ = V(*wc); vol.data.transform(Matrix.Translation(-G(vc_))); vol.location = G((vc_.x, vc_.y * YK + 0.03, vc_.z * ZK)); vol.data.materials.clear(); vol.data.materials.append(trim); vol['pezzo'] = 'volante'
for o, part, m in X:           # pezzi speciali: luci, brillantini, pianeti
    o.data.materials.clear(); o.data.materials.append(m)
    if part.startswith('orbita'):
        c = V(0, 1.98, -2.02); o.data.transform(Matrix.Translation(-G(c))); o.location = G((0, c.y * YK + 0.03, c.z * ZK)); o.rotation_euler = (0, 0, {'orbita1': 0.6, 'orbita2': 2.7, 'orbita3': 4.6}[part]); o['pezzo'] = part
    else:
        for v in o.data.vertices: v.co.z = v.co.z * YK + 0.03; v.co.y *= ZK
        if part in ('luce', 'fiamma'): m['tinta'] = 'luce'
for o in bpy.data.objects:
    if o.name.startswith('ruota_'): o['pezzo'] = o.name if o.name.endswith('_L') else 'scarta'
if ID == 'spider':
    ink = mat('inchiostro', '#1d1c26', 0.3, 0.8); pl = mat('targa', '#ffffff', 0.25, 0.8)
    for s in (-1, 1): text('numero', '1', 0.27, (s * 0.862, 0.72, -0.04), (math.pi / 2, 0, s * math.pi / 2), ink)
    for s in (-1, 1):
        z = s * 1.93; o = sweep('targa', [(-0.21, 0.37, z), (0.21, 0.37, z)], 0.02, pl, 3.4, (0, 0, 1)); text('scritta_targa', 'PULLI', 0.115, (0, 0.37, z + s * 0.019), (math.pi / 2, 0, 0 if s > 0 else math.pi), ink, 0.003)

col, lo, hi = gather('kart_' + ID); col['zk'], col['yk'] = ZK, YK; c, r, cam = studio(lo, hi, BG)
shot(cam, c, (0.75, 1, 0.42), r * 4.9, os.path.join(RD, ID + '_retro.png'), (640, 440))
shot(cam, c, (-0.72, -1, 0.4), r * 4.9, os.path.join(RD, ID + '_fronte.png'), (960, 660))
save(OUT); print('RISULTATO', ID, 'mesh', len(col.objects), 'facce', sum(len(o.data.polygons) for o in col.objects if o.type == 'MESH'), 'minZ', round(lo.z, 3), 'dim', [round(x, 2) for x in hi - lo])
