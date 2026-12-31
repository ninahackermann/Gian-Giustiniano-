# python villa_cose.py <out.bin> [preview.png]: the things of the investigation in the villa, in the same kind of file as the guests (villa_gente.py): the weapons of the crime on their stands with a yellow number,
# the suits of armour with their halberds (one is a cockatiel in armour: beak, crest and all), the magnifying glass as big as a gate, the numbered cards. Shapes made with Blender, shadows by rays, colours in the points.
import sys, os, json, struct, math
A = [a for a in sys.argv[1:] if not a.startswith('-')]; OUT = A[0]; FOTO = A[1] if len(A) > 1 else ''
sys.argv = ['x', '/', OUT]; QUI = os.path.dirname(os.path.abspath(__file__)); exec(open(os.path.join(QUI, 'villa_gente.py'), encoding='utf-8').read().split('testa, corpi')[0])
import bmesh
PI = math.pi; FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; font = bpy.data.fonts.load(FONT)
def srgb(h): c = np.array([(h >> 16) & 255, (h >> 8) & 255, h & 255]) / 255.; return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def T(x=0, y=0, z=0): m = np.eye(4); m[:3, 3] = x, y, z; return m
def S(x, y=None, z=None): return np.diag([x, x if y is None else y, x if z is None else z, 1.])
def R(a, i): c, s = math.cos(a), math.sin(a); m = np.eye(4); j, k = [(1, 2), (2, 0), (0, 1)][i]; m[j, j] = m[k, k] = c; m[j, k] = -s; m[k, j] = s; return m
RX, RY, RZ = (lambda a: R(a, 0)), (lambda a: R(a, 1)), (lambda a: R(a, 2))
# ---------- shapes: each gives points and triangles ----------
QQ = .62 # how fine the round things are
def giro(P, n=28, a0=0, a1=2 * PI): # a turned shape round y
    n = max(8, round(n * QQ)); P = np.array(P, float); chiuso_ = abs(a1 - a0 - 2 * PI) < 1e-6; A = np.linspace(a0, a1, n + (0 if chiuso_ else 1), endpoint=not chiuso_); m = len(A); V = np.concatenate([np.stack([np.sin(A) * r, np.full(m, y), np.cos(A) * r], 1) for r, y in P]); F = []
    for j in range(len(P) - 1):
        for i in range(m if chiuso_ else m - 1): a, b = j * m + i, j * m + (i + 1) % m; F += [[a, b, a + m], [b, b + m, a + m]]
    return V, np.array(F)
def scatola(w, h, d, b=.004, seg=1): bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(w, h, d), verts=bm.verts); b and bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=seg, profile=.5, affect='EDGES'); return dal(bm)
def dal(bm): bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.verts.ensure_lookup_table(); V = np.array([v.co[:] for v in bm.verts]); F = np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free(); return V, F
def tubo(P, r, n=10, tappi=True): # a tube along a line; r: one number, or one for each point
    P = np.array(P, float); m = len(P); r = np.broadcast_to(r, m); n = max(4, round(n * QQ + .4)); k = np.unique(np.linspace(0, m - 1, max(2, min(m, round(m * .72 + .5)))).round().astype(int)); P, r, m = P[k], r[k], len(k); D = np.gradient(P, axis=0); D /= np.linalg.norm(D, axis=1)[:, None]; u = np.cross(D[0], [0, 1, 0] if abs(D[0][1]) < .9 else [1, 0, 0]); u /= np.linalg.norm(u); V = []
    for i in range(m): u = u - D[i] * (u @ D[i]); u /= np.linalg.norm(u); w = np.cross(D[i], u); a = np.arange(n) * 2 * PI / n; V.append(P[i] + (np.cos(a)[:, None] * u + np.sin(a)[:, None] * w) * r[i])
    F = [t for j in range(m - 1) for i in range(n) for t in ([j * n + i, j * n + (i + 1) % n, (j + 1) * n + i], [j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i])]; V = np.concatenate(V)
    if tappi: b = len(V); V = np.vstack([V, P[0], P[-1]]); F += [[b, (i + 1) % n, i] for i in range(n)] + [[b + 1, (m - 1) * n + i, (m - 1) * n + (i + 1) % n] for i in range(n)]
    return V, np.array(F)
def sfera_(r=1, s=2): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=s, radius=r); return dal(bm)
def curva(P, n=16): # a smooth line through the points
    P = np.array(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); O = []
    for i in range(1, len(Q) - 2):
        for t in np.linspace(0, 1, n, endpoint=False): a, b, c, d = Q[i - 1:i + 3]; O.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(O + [P[-1]])
def da_curva(cu): o = bpy.data.objects.new('c', cu); bpy.context.scene.collection.objects.link(o); dg = bpy.context.evaluated_depsgraph_get(); m = o.evaluated_get(dg).to_mesh(); m.calc_loop_triangles(); V = np.zeros(len(m.vertices) * 3); m.vertices.foreach_get('co', V); F = np.zeros(len(m.loop_triangles) * 3, np.int64); m.loop_triangles.foreach_get('vertices', F); bpy.data.objects.remove(o); return V.reshape(-1, 3), F.reshape(-1, 3)
def lastra(L, d, b=.003, buchi=()): # a flat shape cut out of a sheet, in x y, thick along z
    cu = bpy.data.curves.new('l', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = d / 2; cu.bevel_depth = b; cu.bevel_resolution = 1
    for Q in (L, *buchi): s = cu.splines.new('POLY'); s.points.add(len(Q) - 1); s.use_cyclic_u = True; [setattr(s.points[i], 'co', (p[0], p[1], 0, 1)) for i, p in enumerate(Q)]
    return da_curva(cu)
def testo(t, h, d=.002): cu = bpy.data.curves.new('t', 'FONT'); cu.body = t; cu.font = font; cu.size = h / .73; cu.extrude = d; cu.resolution_u = 2; V, F = da_curva(cu); lo, hi = V.min(0), V.max(0); V[:, :2] -= (lo[:2] + hi[:2]) / 2; return V, F
# ---------- a thing: pieces with their colour and what they are made of (0 cloth, 1 shiny, 2 metal, 4 feathers, 7 matt); hard corners stay hard ----------
class Cosa:
    def __init__(s): s.P, s.N, s.C, s.F, s.I, s.z = [], [], [], [], [], 0
    def piu(s, vf, M=None, col=0xffffff, f=1, spigolo=38, parte=0, colore=None):
        V, F = vf; V = np.array(V, float); F = np.array(F); V0 = V
        if M is not None: V = V @ M[:3, :3].T + M[:3, 3]; F = F[:, ::-1] if np.linalg.det(M[:3, :3]) < 0 else F
        V, G = salda(V, F) if colore is None else (V, F); fn = np.cross(V[G[:, 1]] - V[G[:, 0]], V[G[:, 2]] - V[G[:, 0]]); ar = np.linalg.norm(fn, axis=1); ok = ar > 1e-13; G, fn, ar = G[ok], fn[ok], ar[ok]; un = fn / ar[:, None]
        chi = [[] for _ in V]; [chi[v].append(t) for t in range(len(G)) for v in G[t]]; cs = math.cos(math.radians(spigolo)); W, NN, CC, H, mp = [], [], [], [], {}
        for t in range(len(G)):
            q = []
            for v in G[t]:
                L = chi[v]; n = sum((fn[k] for k in L if un[k] @ un[t] > cs), np.zeros(3)); n = n / (np.linalg.norm(n) + 1e-15); key = (v, *np.round(n * 200).astype(int))
                if key not in mp: mp[key] = len(W); W.append(V[v]); NN.append(n); CC.append(srgb(col) if colore is None else colore(V0[v], n))
                q.append(mp[key])
            H.append(q)
        s.P.append(np.array(W)); s.N.append(np.array(NN)); s.C.append(np.array(CC, float)); s.F.append(np.tile([parte, f], (len(W), 1))); s.I.append(np.array(H) + s.z); s.z += len(W); return s
    def con(s, o, M): # another thing inside this one
        for P, N, C, F in zip(o.P, o.N, o.C, o.F): s.P.append(P @ M[:3, :3].T + M[:3, 3]); n = N @ np.linalg.inv(M[:3, :3]); s.N.append(n / np.linalg.norm(n, axis=1)[:, None]); s.C.append(C); s.F.append(F)
        for I in o.I: s.I.append(I + s.z)
        s.z += o.z; return s
    def fatta(s, terra=None): # terra: the height of the floor, that takes light from below
        P, N, C, F, I = map(np.concatenate, (s.P, s.N, s.C, s.F, s.I)); Q, J = P, I
        if terra is not None: b = len(P); Q = np.vstack([P, [[-2, terra, -2], [2, terra, -2], [2, terra, 2], [-2, terra, 2]]]); J = np.vstack([I, [[b, b + 2, b + 1], [b, b + 3, b + 2]]])
        B = BVHTree.FromPolygons([tuple(x) for x in Q], [tuple(int(k) for k in t) for t in J]); return ombre(B, P, N, C, F, I)
ORO, OTTONE, FERRO, ACC = 0xd9a63a, 0xb98534, 0x2c2e33, 0xc3c9d2; NOCE, MOGANO, FAGGIO = 0x4a2412, 0x5e2214, 0xc98f52; VELLUTO, GIALLO, NERO, BIANCO = 0x9c1420, 0xf6bf1c, 0x0e0e10, 0xf1ece0
def cartellino(n, k=1.): # the yellow card with its number, bent in two
    o = Cosa()
    for e in (1, -1): o.piu(scatola(.050, .062, .0022, .0008, 1), T(0, .030, e * .0125) @ RX(-e * .40), GIALLO, 7); o.piu(testo(str(n), .038, .0006), T(0, .031, e * .0142) @ (RY(PI) if e < 0 else np.eye(4)) @ RX(-.40), NERO, 7)
    return o
def piedistallo(n):
    o = Cosa(); o.piu(scatola(.150, .022, .150, .004), T(0, -.199, 0), MOGANO, 1); o.piu(scatola(.128, .010, .128, .003), T(0, -.183, 0), OTTONE, 2)
    o.piu(giro([(.050, -.178), (.054, -.172), (.050, -.166), (.040, -.160), (.036, -.150), (.034, -.120), (.034, -.095), (.036, -.088), (.043, -.082), (.050, -.076), (.050, -.072)], 24), None, MOGANO, 1)
    for a in range(12): o.piu(tubo([(math.sin(a * PI / 6) * .0345, -.150, math.cos(a * PI / 6) * .0345), (math.sin(a * PI / 6) * .0335, -.094, math.cos(a * PI / 6) * .0335)], .0040, 6), None, 0x6f2a18, 1)
    o.piu(giro([(.041, -.163), (.0435, -.160), (.041, -.157)], 24), None, ORO, 2); o.piu(giro([(.0375, -.092), (.040, -.089), (.0375, -.086)], 24), None, ORO, 2)
    o.piu(scatola(.156, .016, .156, .004), T(0, -.064, 0), MOGANO, 1); o.piu(scatola(.160, .004, .160, .001, 1), T(0, -.064, 0), OTTONE, 2)
    # the cushion: swollen in the middle, pinched at the corners
    g = 11; L = np.linspace(-1, 1, g); X, Z = np.meshgrid(L, L); q = (1 - X ** 2) * (1 - Z ** 2); ec = 1 - .10 * (np.minimum(np.abs(X), np.abs(Z)) < 2) * (1 - np.maximum(np.abs(X), np.abs(Z)) ** 6 * np.minimum(np.abs(X), np.abs(Z)) ** 2); V = np.concatenate([np.stack([X * .072 * ec, s * .020 * q ** .42, Z * .072 * ec], -1).reshape(-1, 3) for s in (1, -1)]); F = []
    for s in (0, 1):
        for j in range(g - 1):
            for i in range(g - 1): a = s * g * g + j * g + i; f = [[a, a + g, a + 1], [a + 1, a + g, a + g + 1]]; F += f if s == 0 else [t[::-1] for t in f]
    o.piu((V, np.array(F)), T(0, -.038, 0), VELLUTO, 0, 80); 
    for sx in (-1, 1):
        for sz in (-1, 1): o.piu(sfera_(.0062, 1), T(sx * .071, -.038, sz * .071), ORO, 2); o.piu(giro([(.0025, 0), (.0055, -.006), (.0075, -.022), (0, -.022)], 8), T(sx * .074, -.042, sz * .074), ORO, 0)
    o.con(cartellino(n), T(0, -.056, .0975) @ S(.86)); o.piu(scatola(.056, .004, .034, .001, 1), T(0, -.057, .094), OTTONE, 2); return o
# ---------- the weapons of the crime ----------
def padella(): # somebody's head has left its print on it, crest and all
    o = Cosa(); nr, na = 13, 40; R0 = .076
    def sag(x, y): # how much of the head there is at this point (the print, seen from the front)
        d = math.hypot((x + .004) / 1.0, (y + .012) / 1.05) - .034; b = math.hypot(x - .036, (y + .016) * 1.3) - .012; m = min(d, b)
        for i in range(5): a = 2.02 + i * .20; l = .044 + .011 * math.sin(i * PI / 4 + .3); u = (x + .010) * math.cos(a) + (y - .014) * math.sin(a); v = -(x + .010) * math.sin(a) + (y - .014) * math.cos(a) - .5 * max(0, u) ** 1.4; m = min(m, max(abs(v) - .0062 * (1 - max(0, u) / l * .55), abs(u - l / 2) - l / 2))
        return min(1., max(0., .5 - m / .009)) ** 1.5
    V = [[0, 0, 0]]; F = []
    for j in range(1, nr + 1):
        for i in range(na): r = R0 * .93 * j / nr; a = 2 * PI * i / na; V.append([r * math.cos(a), r * math.sin(a), 0])
    V = np.array(V); H = np.array([sag(x, y) for x, y, _ in V]); V[:, 2] = -H * .013; F += [[0, 1 + i, 1 + (i + 1) % na] for i in range(na)] + [t for j in range(nr - 1) for i in range(na) for t in ([1 + j * na + i, 1 + (j + 1) * na + i, 1 + j * na + (i + 1) % na], [1 + j * na + (i + 1) % na, 1 + (j + 1) * na + i, 1 + (j + 1) * na + (i + 1) % na])]
    M = T(0, .066, 0); ch = {tuple(np.round(p[:2], 6)): h for p, h in zip(V, H)}
    o.piu((V, np.array(F)), M, 0, 2, 70, colore=lambda p, n: srgb(0x5b5f68) * (1 - .55 * ch.get(tuple(np.round(p[:2], 6)), 0)) + np.array([1., .92, .8]) * .55 * min(1, 1.6 * math.hypot(n[0], n[1])))
    o.piu(giro([(R0 * .925, 0), (R0 * .97, .006), (R0 * 1.02, .020), (R0 * 1.05, .021), (R0 * 1.045, .015), (R0 * .99, -.002), (R0 * .93, -.0045), (0, -.0045)], 44), M @ RX(PI / 2), 0x26282d, 2)
    o.piu(tubo(curva([(0, R0, .012), (0, R0 + .030, .020), (0, R0 + .10, .022)], 6), [.0085] * 4 + [.0078] * 4 + [.0085] * 4 + [.0070], 10), M @ RZ(-.62), 0x26282d, 2); o.piu(giro([(.0085, .0), (.0105, .01), (.0098, .05), (.0110, .075), (.0060, .082), (0, .083)], 14), M @ RZ(-.62) @ T(0, R0 + .045, .0215), 0x3a1a0c, 1); return o
def baguette(): # three days old: as hard as a stone
    o = Cosa(); n, m = 40, 12; V, F = [], []
    for i in range(n + 1):
        t = i / n; x = (t - .5) * .215; r = .0215 * (max(0, 1 - abs(2 * t - 1) ** 5)) ** .5 * (1 + .03 * math.sin(t * 40))
        for j in range(m):
            a = 2 * PI * j / m; tag = 0.; y, z = math.cos(a) * r, math.sin(a) * r * 1.12
            for c in range(5): q = ((x - (c - 2) * .040) - z * .9) / .0085; tag = max(tag, math.exp(-q * q) * max(0, math.cos(a - .5)) ** .7)
            k = 1 - .16 * tag; V.append([x, y * k * (.86 if math.cos(a) < 0 else 1), z * k])
    F = [t for i in range(n) for j in range(m) for t in ([i * m + j, i * m + (j + 1) % m, (i + 1) * m + j], [i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j])]
    def col(p, nn):
        x, y, z = p; tag = 0
        for c in range(5): q = ((x - (c - 2) * .040) - z * .9) / .0080; tag = max(tag, math.exp(-q * q) * (1 if y > 0 else 0))
        n1 = .5 + .5 * math.sin(x * 310 + z * 200) * math.sin(z * 420 + x * 90); return srgb(0xa8611f) * (.72 + .35 * n1) * (1 - tag) + srgb(0xf0cf95) * tag
    o.piu((np.array(V), np.array(F)), T(0, .012, 0) @ RY(.18) @ RZ(.10), 0, 7, 60, colore=col); return o
def stoccafisso(): # a dried cod, standing on its nose
    o = Cosa(); L = curva([(0, -.10), (.013, -.085), (.024, -.055), (.028, -.02), (.022, .02), (.013, .052), (.009, .066), (.030, .098), (.012, .094), (0, .083), (-.012, .094), (-.030, .098), (-.009, .066), (-.014, .05), (-.026, .01), (-.030, -.03), (-.022, -.065), (-.010, -.09)], 5)
    V, F = lastra(L, .010, .0045); V = V.copy(); V[:, 2] *= 1 + 1.4 * np.exp(-((V[:, 1] + .045) / .035) ** 2)
    def col(p, n): x, y, z = p; s = .5 + .5 * math.sin((y + abs(x) * .8) * 420) * math.cos(x * 380); return (srgb(0xb79a6c) * (1 - .45 * s) if y > -.055 else srgb(0x8d7450)) * (.8 + 3.0 * max(0, .03 - abs(x))) 
    o.piu((V, F), T(0, .080, 0) @ RZ(.16) @ RY(.25), 0, 7, 50, colore=col)
    for e in (1, -1): o.piu(sfera_(.0052, 1), T(0, .080, 0) @ RZ(.16) @ RY(.25) @ T(.004, -.070, e * .0135) @ S(1, 1, .5), BIANCO, 1); o.piu(sfera_(.0030, 1), T(0, .080, 0) @ RZ(.16) @ RY(.25) @ T(.004, -.070, e * .0162) @ S(1, 1, .5), NERO, 1)
    for y, l in ((-.03, .020), (.008, .016)): o.piu(lastra([(0, 0), (l, .014), (l * .9, -.004), (l * .3, -.010)], .002, .001), T(0, .080, 0) @ RZ(.16) @ RY(.25) @ T(.024, y, 0), 0x94784f, 7)
    o.piu(giro([(.0095, 0), (.0105, .003), (.0095, .006)], 12), T(-.012, .148, 0) @ RZ(.16), 0x9c1420, 0); return o
def mattarello():
    o = Cosa(); M = T(0, .008, .004) @ RY(-.16) @ RZ(PI / 2 - .10); G = lambda p, n: srgb(0xd39a5c) * (.80 + .26 * math.sin(p[0] * 700 + 9 * math.sin(p[1] * 60)) ** 2) * (1 - .5 * math.exp(-((p[1] - .02) / .012) ** 2 - ((p[2] - .02) / .014) ** 2))
    o.piu(giro([(0, -.072), (.020, -.072), (.0245, -.068), (.0255, -.03), (.0255, .03), (.0245, .068), (.020, .072), (0, .072)], 26), M, 0, 1, 40, colore=G)
    for e in (1, -1): o.piu(giro([(0, .072), (.0085, .072), (.0085, .078), (.0070, .081), (.0100, .090), (.0118, .100), (.0095, .112), (.0055, .117), (0, .118)], 16), M @ (np.eye(4) if e > 0 else RX(PI)), 0x9c1420, 1)
    return o
def teiera(): # do not drink from it
    o = Cosa(); P = [(0, 0), (.030, 0), (.034, .003), (.030, .007), (.046, .020), (.055, .038), (.053, .055), (.040, .071), (.026, .077), (.026, .080)]; o.piu(giro(P, 34), T(0, -.016, 0), 0xf3efe6, 1, 50)
    o.piu(giro([(.028, .080), (.028, .083), (.020, .089), (.008, .093), (.0045, .096), (.0045, .098), (.0085, .103), (.006, .108), (0, .110)], 26), T(0, -.016, 0), 0xf3efe6, 1, 50); o.piu(giro([(.0285, .078), (.0300, .080), (.0285, .082)], 30), T(0, -.016, 0), ORO, 2); o.piu(giro([(.0345, .002), (.0355, .004), (.0325, .006)], 30), T(0, -.016, 0), ORO, 2)
    o.piu(tubo(curva([(.048, .014, 0), (.070, .022, 0), (.080, .044, 0), (.094, .064, 0)], 6), np.linspace(.0125, .0058, 19), 12), None, 0xf3efe6, 1, 60); o.piu(tubo(curva([(-.046, .044, 0), (-.074, .050, 0), (-.082, .026, 0), (-.064, .008, 0), (-.049, .012, 0)], 6), .0048, 10), None, ORO, 2, 60)
    o.piu(sfera_(.0062, 1), T(.0955, .0645, 0) @ S(1, .6, 1), 0x4fd13a, 1); o.piu(tubo(curva([(.097, .062, 0), (.0995, .050, 0), (.0990, .040, 0)], 4), [.0026] * 3 + [.0022] * 3 + [.0030, .0036, .0026], 8), None, 0x4fd13a, 1)
    M = T(0, .024, .0545) @ RX(-.05); C = lambda r, n=22: [(r * math.cos(a), r * math.sin(a)) for a in np.linspace(0, 2 * PI, n, endpoint=False)] # the little skull with its crossed bones
    o.piu(lastra(C(.0255), .001, .0010), M, 0x1a1a1e, 1)
    for a in (.62, -.62): o.piu(tubo([(-.018, 0, 0), (.018, 0, 0)], .0026, 6), M @ T(0, -.004, .0022) @ RZ(a), BIANCO, 1); [o.piu(sfera_(.0036, 1), M @ T(0, -.004, .0022) @ RZ(a) @ T(e * .018, f * .0022, 0), BIANCO, 1) for e in (1, -1) for f in (1, -1)]
    o.piu(sfera_(.0112, 1), M @ T(0, .0045, .003) @ S(1, .92, .55), BIANCO, 1); o.piu(scatola(.0105, .0080, .006, .0018, 1), M @ T(0, -.0065, .0035), BIANCO, 1)
    for e in (1, -1): o.piu(sfera_(.0034, 1), M @ T(e * .0044, .0040, .0082) @ S(1, 1.15, .5), NERO, 1)
    o.piu(sfera_(.0016, 1), M @ T(0, -.0010, .0088) @ S(1, 1, .5), NERO, 1); return o
def vaso(): # it fell from a balcony, they say
    o = Cosa(); o.piu(giro([(0, 0), (.030, 0), (.043, .050), (.050, .050), (.051, .066), (.045, .067), (.043, .058), (0, .057)], 26), T(0, -.018, 0), 0xb0532c, 7); o.piu(giro([(0, .058), (.030, .061), (.043, .057)], 20), T(0, -.018, 0), 0x2b1a10, 7)
    for P in ([(.010, .046, .0425), (.006, .036, .0405), (.013, .028, .0375), (.008, .018, .0355)],): o.piu(tubo(P, .0011, 5), None, 0x24100a, 7)
    def cactus(r, h, M, c=0x3f8a3c):
        V, F = giro([(.001, 0), (r * .85, h * .02), (r, h * .3), (r, h * .7), (r * .75, h * .92), (.001, h)], 40); V = V.copy(); a = np.arctan2(V[:, 0], V[:, 2]); k = 1 + .10 * np.cos(a * 10); V[:, 0] *= k; V[:, 2] *= k; o.piu((V, F), M, 0, 7, 70, colore=lambda p, n: srgb(c) * (.62 + .55 * (.5 + .5 * math.cos(math.atan2(p[0], p[2]) * 10))))
        for i in range(8):
            for j in range(3): b = i * PI / 4; y = h * (.2 + .2 * j); o.piu(tubo([(math.sin(b) * r * 1.08, y, math.cos(b) * r * 1.08), (math.sin(b) * r * 1.38, y + .004, math.cos(b) * r * 1.38)], [.0009, .0002], 4, False), M, 0xf4ecd0, 7)
    cactus(.024, .085, T(0, .038, 0)); cactus(.013, .040, T(.022, .072, .004) @ RZ(-.75) @ T(0, 0, 0)); cactus(.012, .036, T(-.022, .062, .002) @ RZ(.70))
    for i in range(9): a = i * 2 * PI / 9; o.piu(sfera_(1, 1), T(0, .124, 0) @ RY(a) @ RX(.85) @ T(0, .009, 0) @ S(.0045, .010, .0018), 0xe8437a, 7)
    o.piu(sfera_(.0052, 1), T(0, .126, 0), 0xf6cf3a, 7); return o
ARMI = [padella, baguette, teiera, mattarello, stoccafisso, vaso]
# ---------- the suit of armour: made for a cockatiel ----------
PUGNO = (.052, .004, .092); PERNO = (.0, .0, .0)
def armatura():
    o = Cosa(); A1, A2 = 0xa9b0ba, 0x7d8590
    o.piu(scatola(.190, .016, .170, .004), T(0, -.202, .010), 0x35180d, 1); o.piu(scatola(.194, .004, .174, .001, 1), T(0, -.203, .010), OTTONE, 2)
    for e in (1, -1): # legs and feet: two toes in front and two behind
        o.piu(giro([(.018, -.186), (.021, -.176), (.018, -.166), (.022, -.150), (.027, -.130), (.024, -.112), (.026, -.100)], 16), T(e * .036, 0, 0), A1, 2); o.piu(giro([(.023, -.168), (.0245, -.165), (.022, -.162)], 16), T(e * .036, 0, 0), ORO, 2); o.piu(sfera_(.017, 1), T(e * .036, -.118, .014) @ S(1, 1.1, .8), A1, 2)
        for a, l in ((.28, .040), (-.28, .040), (PI - .5, .026), (PI + .5, .026)): o.piu(tubo(curva([(0, .006, 0), (0, .009, l * .5), (0, .001, l)], 4), np.linspace(.0085, .0035, 9), 8), T(e * .036, -.190, .004) @ RY(a), A2, 2)
    o.piu(giro([(.050, -.118), (.079, -.122), (.081, -.118), (.070, -.092), (.074, -.090), (.075, -.086), (.066, -.064), (.070, -.062), (.071, -.058), (.062, -.040)], 30), S(1, 1, .92), A1, 2, 30)
    for y, r in ((-.120, .0805), (-.088, .0752), (-.060, .0712)): o.piu(giro([(r - .001, y - .002), (r + .0018, y), (r - .001, y + .002)], 30), S(1, 1, .92), ORO, 2)
    V, F = giro([(.058, -.052), (.074, -.030), (.080, -.002), (.074, .030), (.056, .056), (.034, .070), (.030, .074)], 34); V = V.copy(); f = np.clip(V[:, 2] / .08, 0, 1); V[:, 2] += .020 * f ** 2 * np.exp(-(V[:, 0] / .016) ** 2) + .010 * f; o.piu((V, F), None, A1, 2, 50) # the breastplate with its keel, as birds have
    o.piu(giro([(.0590, -.055), (.0615, -.051), (.0600, -.047)], 30), None, ORO, 2); o.piu(lastra([(0, .018), (.011, .006), (.007, -.010), (0, -.017), (-.007, -.010), (-.011, .006)], .002, .0014), T(0, .012, .1105) @ RX(-.10), ORO, 2)
    for a in np.linspace(-1.1, 1.1, 7): o.piu(sfera_(.0030, 1), T(math.sin(a) * .0665, -.036, math.cos(a) * .0735), ORO, 2)
    for e in (1, -1): # shoulders, arms, gloves: the left one holds the halberd, the right one rests on the hip
        for j, (y, r) in enumerate(((.050, .034), (.036, .036), (.022, .034))): V, F = giro([(.001, r * .62), (r * .5, r * .54), (r * .86, r * .26), (r, -.04 * r), (r * .97, -.12 * r)], 20); o.piu((V, F), T(e * .080, y, 0) @ RZ(-e * .42), A1, 2, 50); o.piu(giro([(r * .975, -.14 * r), (r * 1.03, -.08 * r), (r * .985, -.02 * r)], 20), T(e * .080, y, 0) @ RZ(-e * .42), ORO, 2)
        P = curva([(.088, .024, 0), (.106, -.010, .018), (.094, -.012, .060), PUGNO], 6) if e > 0 else curva([(-.088, .024, 0), (-.118, -.014, .004), (-.104, -.046, .030), (-.074, -.062, .046)], 6)
        o.piu(tubo(P, np.r_[np.full(7, .016), np.linspace(.017, .0135, len(P) - 7)], 12), None, A2, 2, 60); o.piu(sfera_(.0185, 1), T(*P[6]), A1, 2); q = P[-1]; o.piu(sfera_(.0165, 1), T(*q) @ S(1, .92, 1.05), A1, 2)
        for i in range(4): o.piu(tubo(curva([(q[0] - e * .004, q[1] + .009 - i * .006, q[2] + .012), (q[0] - e * .015, q[1] + .009 - i * .006, q[2] + .014), (q[0] - e * .019, q[1] + .009 - i * .006, q[2] + .002)], 3), .0036, 6), None, A2, 2)
        o.piu(giro([(.0150, 0), (.0205, .012), (.0215, .014), (.0200, .015)], 16), T(*P[-5]) @ (RX(1.2) if e > 0 else RX(.9) @ RZ(-.7)), A1, 2)
    # the helmet: a beak for a visor, a black slit, and the crest
    o.piu(giro([(.034, .070), (.045, .074), (.046, .079), (.038, .084)], 26), None, ORO, 2); V, F = giro([(.040, .080), (.053, .096), (.0595, .120), (.0565, .146), (.043, .168), (.022, .180), (.001, .184)], 34); V = V.copy(); f = np.clip(V[:, 2] / .06, 0, 1); V[:, 2] += .012 * f; o.piu((V, F), None, A1, 2, 50)
    o.piu(tubo([(0, .070 + .115 * math.sin(a) + .0005, .0085 - .0635 * math.cos(a + PI)) for a in np.linspace(.62, 2.2, 14)], .0040, 6), T(0, .002, -.002), ORO, 2)
    n = 14; V = []; F = [] # the beak
    for j in range(8):
        t = j / 7; r = .034 * (1 - t) ** .8 + .001; cx = [0, .112 - .030 * t ** 1.7, .054 + .058 * t ** .9]
        for i in range(n): a = 2 * PI * i / n; V.append([cx[0] + math.cos(a) * r * .92, cx[1] + math.sin(a) * r * (1.0 if math.sin(a) > 0 else .7), cx[2]])
    F = [t for j in range(7) for i in range(n) for t in ([j * n + i, j * n + (i + 1) % n, (j + 1) * n + i], [j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i])]; o.piu((np.array(V), np.array(F)), None, 0x9aa1ab, 2, 60)
    o.piu(tubo([(math.sin(a) * .0605, .1395 - .006 * abs(math.sin(a)), math.cos(a) * .0600 + .0125 * max(0, math.cos(a))) for a in np.linspace(-1.05, 1.05, 18)], .0062, 8), S(1, 1, 1), NERO, 7); 
    for e in (1, -1): o.piu(tubo([(math.sin(a) * .0615, .1395 + e * .0068 - .006 * abs(math.sin(a)), math.cos(a) * .0612 + .0125 * max(0, math.cos(a))) for a in np.linspace(-1.12, 1.12, 18)], .0020, 6), None, ORO, 2); o.piu(sfera_(.0085, 1), T(e * .058, .118, .010) @ S(.6, 1, 1), ORO, 2); [o.piu(sfera_(.0022, 1), T(e * (.0200 - i * .003), .104 - i * .004, .078 + i * .006), NERO, 7) for i in range(3)]
    for i in range(7): a = -.50 + i * .24; l = .095 - .008 * abs(i - 2); P = curva([(0, .176 - .004 * i, .022 - i * .010), (0, .176 + l * .55 * math.cos(a * .8), .020 - i * .013 - .014), (0, .172 + l * math.cos(a * .9) * .9, -.004 - i * .021 - .010)], 5); o.piu(tubo(P, np.r_[np.linspace(.006, .0105, 6), np.linspace(.0100, .0012, 5)], 7), S(.62, 1, 1), 0xc4141f if i % 2 == 0 else 0xe03038, 4, 60)
    return o
def alabarda(): # held at the point (0, 0, 0): it falls forward, towards +z; the blade in the plane y z
    o = Cosa(); o.piu(tubo([(0, -.200, 0), (0, .02, 0), (0, .315, 0)], .0068, 10), None, 0x5a2412, 1); o.piu(giro([(0, -.206), (.0085, -.200), (.0095, -.186), (.0070, -.180)], 12), None, ORO, 2)
    for y in (.02, .035, .05, .215, .228): o.piu(giro([(.0066, y - .003), (.0090, y), (.0066, y + .003)], 12), None, ORO, 2)
    M = T(0, .300, 0) @ RY(-PI / 2) # x of the plate becomes z
    L = curva([(.006, -.034), (.022, -.030), (.040, -.050), (.062, -.058), (.074, -.030), (.077, .002), (.072, .034), (.060, .060), (.040, .046), (.022, .026), (.006, .030)], 4); V, F = lastra(L, .003, .0032); V = V.copy(); V[:, 2] *= np.clip(1.25 - V[:, 0] / .070, .12, 1); o.piu((V, F), M, 0xd5dbe3, 2, 30)
    o.piu(lastra(curva([(-.006, .022), (-.024, .016), (-.052, -.012), (-.030, -.006), (-.006, -.018)], 4), .004, .002), M, 0xc3c9d2, 2, 30); o.piu(lastra([(-.0095, 0), (0, -.012), (.0095, 0), (.0065, .046), (0, .098), (-.0065, .046)], .004, .003), T(0, .335, 0), 0xd5dbe3, 2, 30); o.piu(lastra([(-.0095, 0), (0, -.012), (.0095, 0), (.0065, .046), (0, .090), (-.0065, .046)], .003, .003), T(0, .335, 0) @ RY(PI / 2), 0xd5dbe3, 2, 30)
    o.piu(giro([(.0072, .255), (.0125, .262), (.0125, .338), (.0072, .345)], 14), None, ORO, 2)
    for i in range(10): a = i * PI / 5; o.piu(tubo([(math.sin(a) * .007, .250, math.cos(a) * .007), (math.sin(a) * .013, .236, math.cos(a) * .013), (math.sin(a) * .014, .205, math.cos(a) * .014)], [.0030, .0038, .0022], 5), None, 0xc4141f, 0)
    return o
def lente(): # the glass is not here: the game puts it. Its middle is at (0, 0, 0), the handle goes down to the right of who comes (-x)
    o = Cosa(); r = .235; prof = [(r - .004, .0065), (r + .004, .0115), (r + .012, .0120), (r + .016, .0070), (r + .016, -.0070), (r + .012, -.0120), (r + .004, -.0115), (r - .004, -.0065), (r - .006, 0), (r - .004, .0065)]; o.piu(giro(prof, 110), RX(PI / 2), ORO, 2, 40)
    for e in (1, -1): o.piu(giro([(r + .006, 0), (r + .0085, .0022), (r + .011, 0)], 80), T(0, 0, e * .0118) @ RX(e * PI / 2), OTTONE, 2)
    M = RZ(-1.94) # the way of the handle
    o.piu(giro([(.012, r + .010), (.016, r + .016), (.013, r + .026), (.0165, r + .034), (.0165, r + .040), (.012, r + .046)], 20), M, ORO, 2)
    o.piu(giro([(.011, r + .044), (.0135, r + .052), (.0180, r + .068), (.0170, r + .086), (.0125, r + .098), (.0140, r + .102)], 22), M, MOGANO, 1, 60); o.piu(giro([(.0142, r + .100), (.0165, r + .103), (.0160, r + .109), (.008, r + .114), (0, r + .115)], 20), M, ORO, 2); return o
def cadavere(): # the numbered cards round the chalk outline, a monocle, a spoon, a napkin (z towards who arrives)
    o = Cosa()
    for i, (x, z, a) in enumerate([(-.30, .10, .5), (.27, .22, -.35), (.31, -.12, -.5), (-.25, -.24, .35), (.03, .335, 0)]): o.con(cartellino(i + 1), T(x, -.21, z) @ RY(a) @ S(1.35))
    o.piu(tubo([(math.cos(a) * .030, 0, math.sin(a) * .030) for a in np.linspace(0, 2 * PI, 30)], .0030, 8, False), T(-.235, -.204, .150), ORO, 2); o.piu(tubo(curva([(.030, 0, 0), (.050, 0, .020), (.040, 0, .055), (.070, 0, .075)], 5), .0012, 5), T(-.235, -.206, .150), ORO, 2)
    V, F = sfera_(1, 2); o.piu((V, F), T(.205, -.205, .100) @ RY(.6) @ S(.017, .005, .026), ACC, 2); o.piu(tubo(curva([(0, 0, -.022), (0, .006, -.05), (0, .002, -.115)], 5), [.0045] * 3 + [.0032] * 4 + [.0060] * 4, 8), T(.205, -.204, .100) @ RY(.6), ACC, 2); return o
# ---------- all into one file ----------
testa, corpi, ip, iv = {'perni': [[0, 0, 0]] * 3, 'tipi': {}}, [], 0, 0
def dentro(nome, R_, base=0.):
    global ip, iv; P, N, C, F, I, ao = R_; ao = base + (1 - base) * np.clip(ao * 1.25, 0, 1) ** .8; assert np.abs(P).max() < K, (nome, np.abs(P).max(0)); testa['tipi'][nome] = [iv, len(P), ip, len(I) * 3]; iv += len(P); ip += len(I) * 3; corpi.append((P, N, C, F, I, ao)); print(nome, len(P), 'v', len(I), 't', 'ao %.2f' % ao.mean(), flush=True)
def sposta(R_, M, k): P, N, C, F, I, ao = R_; return (P @ M[:3, :3].T + M[:3, 3]) * k, N @ np.linalg.inv(M[:3, :3]), C, F, I, ao
for i, f in enumerate(ARMI): o = piedistallo(i + 1); o.con(f(), T(0, .012, -.006)); dentro('arma%d' % (i + 1), o.fatta(-.21))
dentro('armatura', armatura().fatta(-.21), .15)
ALA = json.loads(open(os.path.join(QUI, '../../game/modelli/villa_gente.bin'), 'rb').read()[4:3000].split(b'"tipi"')[0].rstrip(b', ') + b'}')['perni'][2] # the game turns it round the same point as the guests' left wing
o = Cosa(); o.con(alabarda(), T(*ALA) @ S(.66)); P, N, C, F, I, ao = o.fatta(); F = F.copy(); F[:, 0] = 3; dentro('alabarda', (P, N, C, F, I, ao))
o = Cosa(); o.con(lente(), S(.95)); dentro('lente', o.fatta(), .6); dentro('indagine', cadavere().fatta(-.21))
testa['k'] = K; testa['nv'] = iv; testa['ni'] = ip; testa['pugno'] = PUGNO; testa['ala'] = ALA; cat = lambda i: np.concatenate([q[i] for q in corpi]); gam = lambda c: np.clip(c, 0, 1) ** (1 / 2.2)
F = cat(3); P = np.zeros((iv, 4), '<i2'); P[:, :3] = np.round(cat(0) / K * 32767); P[:, 3] = F[:, 0] * 16 + F[:, 1]; N = np.zeros((iv, 4), 'i1'); n = cat(1); N[:, :3] = np.round(n / (np.linalg.norm(n, axis=1)[:, None] + 1e-12) * 127); C = np.zeros((iv, 4), 'u1'); C[:, :3] = np.round(gam(cat(2)) * 255); C[:, 3] = np.round(np.clip(cat(5), 0, 1) * 255)
h = json.dumps(testa, separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4); I = np.concatenate([q[4].reshape(-1) for q in corpi]).astype('<u2'); d = struct.pack('<I', len(h)) + h + P.tobytes() + N.tobytes() + C.tobytes() + I.tobytes(); open(OUT, 'wb').write(d); print(OUT, len(d) // 1024, 'KB', iv, 'v', ip // 3, 't')
