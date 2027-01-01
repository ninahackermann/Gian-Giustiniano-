# The great paper cockatiel of the "Fiabe di Carta": a model to cut out, printed on the road, that comes off the page, folds itself piece by piece and flies away with us (game/origami.js).
# The shape is the realistic flying cockatiel made of few flat faces; every part is then unrolled flat as in a book of models to cut out (each face turns round the edge it shares with the one before),
# and on the flat sheet the feathers are printed by asking the realistic bird what colour it has there.
#   blender --background --python-exit-code 7 --python calopsita_carta.py -- <out folder> <calopsite_vere.blend> [prova]
import bpy, sys, os, math, json, time, random, numpy as np
from mathutils import Vector as V, Matrix, geometry
from mathutils.bvhtree import BVHTree
OUT, VERE = sys.argv[sys.argv.index('--') + 1:][:2]; t0 = time.time(); dice = lambda *a: print(f'{time.time() - t0:6.1f}', *a, flush=True); f4 = np.float32
bpy.ops.wm.open_mainfile(filepath=VERE); bpy.context.view_layer.update(); D = bpy.context.evaluated_depsgraph_get(); coll = bpy.data.collections['calopsita_volo']; inv = next(o for o in coll.objects if o.type == 'EMPTY').matrix_world.inverted(); PEZZI = {}
for o in coll.objects:
    if o.type != 'MESH': continue
    m = o.evaluated_get(D).to_mesh(); m.calc_loop_triangles(); M = np.array(inv @ o.matrix_world); n = len(m.vertices); P = np.empty(n * 3, f4); m.vertices.foreach_get('co', P); P = P.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; T = np.empty(len(m.loop_triangles) * 3, np.int32); m.loop_triangles.foreach_get('vertices', T); C = np.empty(n * 4, f4); m.attributes['Col'].data.foreach_get('color', C); PEZZI[o.name.split('.')[0]] = (P, T.reshape(-1, 3), C.reshape(-1, 4)[:, :3])
def unisci(nomi): P, T, C, k = [], [], [], 0; [(P.append(PEZZI[n][0]), T.append(PEZZI[n][1] + sum(len(PEZZI[q][0]) for q in nomi[:i])), C.append(PEZZI[n][2])) for i, n in enumerate(nomi)]; return np.concatenate(P), np.concatenate(T), np.concatenate(C)
VP, VT, VC = unisci(['petto', 'body', 'skin', 'wingL', 'wingR']); BV = BVHTree.FromPolygons(VP.tolist(), VT.tolist())
def colore_vivo(p): # the colour of the realistic bird at the point nearest to p
    q, n, i, d = BV.find_nearest(p)
    if q is None: return (.5, .5, .5)
    a, b, c = (V(VP[j]) for j in VT[i]); w = geometry.barycentric_transform(q, a, b, c, V((1, 0, 0)), V((0, 1, 0)), V((0, 0, 1))); w = w if all(math.isfinite(v) for v in w) and max(map(abs, w)) < 4 else V((1 / 3, 1 / 3, 1 / 3)); return w[0] * VC[VT[i][0]] + w[1] * VC[VT[i][1]] + w[2] * VC[VT[i][2]]
srgb = lambda c: np.where(c < .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-6) ** (1 / 2.4) - .055)
def foto(nome, bv, col, viste, w=420, h=330): # quick pictures by rays: from above, from the side, from the front
    R = []
    for (o, dx, dy, dv) in viste:
        I = np.ones((h, w, 3), f4) * .93
        for y in range(h):
            for x in range(w):
                p = V(o) + V(dx) * ((x + .5) / w - .5) + V(dy) * (.5 - (y + .5) / h); q, n, i, d = bv.ray_cast(p, V(dv))
                if q is not None: I[y, x] = np.clip(srgb(np.array(col(i, q))) * (.62 + .38 * abs(n.dot(V((.35, -.35, .87)).normalized()))), 0, 1)
        R.append(I)
    salva(nome, np.concatenate(R, 1))
def salva(nome, I): im = bpy.data.images.new(nome, I.shape[1], I.shape[0]); im.colorspace_settings.name = 'Non-Color'; A = np.ones((I.shape[0], I.shape[1], 4), f4); A[..., :3] = I[::-1]; im.pixels.foreach_set(A.ravel()); im.filepath_raw = os.path.join(OUT, nome + '.png'); im.file_format = 'PNG'; im.save()
VISTE = [((0, .07, .5), (.9, 0, 0), (0, -.707, 0), (0, 0, -1)), ((.6, .07, .02), (0, .7, 0), (0, 0, .55), (-1, 0, 0)), ((0, -.6, .02), (.9, 0, 0), (0, 0, .707), (0, 1, 0))]
if 'guarda' in sys.argv: foto('vero', BV, lambda i, q: VC[VT[i]].mean(0), VISTE); dice('guardata', {k: (v[0].min(0).round(3).tolist(), v[0].max(0).round(3).tolist()) for k, v in PEZZI.items()}); sys.exit()

# ================= THE MODEL =================
# x to the right, y towards the tail, z up, in the units of the realistic bird (span .84). A piece is a list of faces: each one has its corners on the flat sheet (q, two numbers), the face it hangs from,
# the edge they share and how far it turns round it. What is printed looks up
class Pezzo:
    def __init__(p, nome): p.nome, p.F = nome, []
    def faccia(p, q, padre=-1, spigolo=None, ang=0., P=None, quando=0.): p.F.append(dict(q=np.array(q, float), padre=padre, sp=spigolo, ang=ang, P=P, quando=quando)); return len(p.F) - 1
TESTA = V((0, -.195, .026)); GRANDE = 1.14 # the head a little larger than true, as in every good model to cut out
SEZ = [(-.2580, .010, .0035), (-.2440, .021, .0150), (-.2260, .029, .0300), (-.1980, .027, .0405), (-.1680, .021, .0415), (-.1400, .010, .0430), (-.0950, .000, .0530), (-.0300, -.002, .0505), (.0350, -.003, .0425), (.0950, .001, .0275), (.1420, .002, .0120)]
def sez(i, j):
    y, zc, a = SEZ[i]; k = GRANDE if i <= 4 else 1.05 if i == 5 else 1; w = math.radians(90 - 22.5 - 45 * j); p = V((a * math.cos(w) / math.cos(math.radians(22.5)), y, zc + a * 1.10 * math.sin(w) / math.cos(math.radians(22.5)))); return TESTA + (p - TESTA) * k if i <= 5 else p
def piano(P): # the corners of a flat face in its own plane, its frame: the normal looks out
    n = geometry.normal(*P); x = (P[1] - P[0]).normalized(); y = n.cross(x); return [(float((p - P[0]).dot(x)), float((p - P[0]).dot(y))) for p in P], x, y, n
def attacca(pz, i, a, b, P, quando): # a face in space that shares with face i of the piece the edge a-b: where it goes on the sheet and how far it turns
    f = pz.F[i]; ia, ib = [min(range(len(f['P'])), key=lambda k: (f['P'][k] - p).length) for p in (a, b)]; A, B = f['q'][ia], f['q'][ib]; q, x, y, n = piano(P); ja, jb = [min(range(len(P)), key=lambda k: (P[k] - p).length) for p in (a, b)]; q = np.array(q); d0, d1 = q[jb] - q[ja], B - A; w = math.atan2(d1[1], d1[0]) - math.atan2(d0[1], d0[0]); R = np.array([[math.cos(w), -math.sin(w)], [math.sin(w), math.cos(w)]]); Q = (q - q[ja]) @ R.T + A
    asse = (b - a).normalized(); n0 = geometry.normal(*f['P']); ang = math.atan2(n0.cross(n).dot(asse), n0.dot(n)); return pz.faccia(Q, i, (A.tolist(), B.tolist()), ang, P, quando)
corpo = Pezzo('corpo'); K0 = 6; quad = lambda i, j: [sez(i, j - 1), sez(i + 1, j - 1), sez(i + 1, j), sez(i, j)] # strip j lies between the corners j-1 and j: strip 0 is the back
def giusta(P): n = geometry.normal(*P); c = sum(P, V()) / 4; i = min(range(len(SEZ)), key=lambda k: abs(SEZ[k][0] - c.y)); return P if n.dot(c - V((0, c.y, SEZ[i][1]))) > 0 else P[::-1]
IND = {}
P = giusta(quad(K0, 0)); q, x, y, n = piano(P); c2 = np.array(q).mean(0); m3 = sum(P, V()) / 4; M3 = [V((1, 0, 0)), None]; yb = (sez(K0 + 1, 0) + sez(K0 + 1, -1) - sez(K0, 0) - sez(K0, -1)).normalized(); q = [(-float((p - m3).x), -float((p - m3).dot(yb))) for p in P]; IND[K0, 0] = corpo.faccia(q, P=P) # the sheet has the head towards +y: seen from above the x of the bird goes to the left
def posa(X, Y, t): X = V(X).normalized(); N = X.cross(V(Y)).normalized(); M = Matrix((X, N.cross(X), N)).transposed().to_4x4(); M.translation = V(t); return M # where the x, the y and the normal of the sheet go in the bird
RC = posa((-1, 0, 0), -yb, m3)
for lato in (0, 1, -1, 2, -2, 3, -3, 4):
    if lato: pa = lato - (1 if lato > 0 else -1); e = (sez(K0, min(pa, lato) if lato > 0 else lato), sez(K0 + 1, min(pa, lato) if lato > 0 else lato)); IND[K0, lato] = attacca(corpo, IND[K0, pa], *e, giusta(quad(K0, lato)), .16 * abs(lato))
    for verso in (1, -1):
        i = K0
        while 0 <= i + verso < len(SEZ) - 1: j = i + verso; r = max(i, j); IND[j, lato] = attacca(corpo, IND[i, lato], sez(r, lato - 1), sez(r, lato), giusta(quad(j, lato)), .16 * abs(lato) + .07 * abs(j - K0)); i = j
# the wing seen from above, the shoulder at the origin: x outwards, y towards the tail; three panels and the fingers of the long feathers
ORLO_A = [(0, -.062), (.060, -.078), (.125, -.097), (.185, -.101), (.250, -.092), (.318, -.076), (.398, -.046), (.366, -.040), (.392, -.010), (.345, -.018), (.368, .022), (.318, .002), (.336, .047), (.288, .020), (.298, .063), (.253, .034), (.255, .070), (.215, .046), (.205, .068), (.165, .050), (.120, .066), (.060, .070), (0, .064)]
def taglia(Q, x0, x1): # the part of an outline between two creases
    for x, s in ((x0, 1), (x1, -1)):
        R = []
        for k, a in enumerate(Q):
            b = Q[(k + 1) % len(Q)]; da, db = (a[0] - x) * s, (b[0] - x) * s
            if da >= -1e-9: R.append(a)
            if da * db < -1e-15: t = da / (da - db); R.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
        Q = R
    return Q
def ala(nome, v):
    p = Pezzo(nome); X = [0, .112, .224, .5]; g = [(0, 0), (.16, .30), (.20, .45)]
    for k in range(3): Q = [(-x * v, -y) for x, y in taglia(ORLO_A, X[k], X[k + 1])]; ys = [y for x, y in Q if abs(abs(x) - X[k]) < 1e-6]; p.faccia(Q if geometry.normal(*[V((*q, 0)) for q in Q]).z > 0 else Q[::-1], k - 1, None if not k else ([-X[k] * v, min(ys)], [-X[k] * v, max(ys)]), -g[k][0] * v, None, g[k][1])
    return p
CODA = [(0, .0), (.020, .006), (.040, .070), (.066, .168), (.050, .160), (.052, .212), (.036, .200), (.036, .248), (.021, .234), (.018, .274), (.008, .258), (0, .300)]
coda = Pezzo('coda'); coda.faccia([(x, -y) for x, y in CODA], -1); coda.faccia([(-x, -y) for x, y in CODA][::-1], 0, ([0, 0], [0, -.300]), .24, None, .2)
for f in coda.F:
    if geometry.normal(*[V((*q, 0)) for q in f['q']]).z < 0: f['q'] = f['q'][::-1]
# the crest: two equal sides joined along the front edge, folded back to back. Seen from the left side: a = backwards, b = up
CIUFFO = [(0, 0), (.030, .092), (.044, .060), (.060, .104), (.064, .062), (.088, .100), (.084, .056), (.114, .084), (.100, .042), (.128, .054), (.100, .022), (.070, .004)]
ciuffo = Pezzo('ciuffo'); w = math.atan2(.092, .030); gir = lambda a, b: (a * math.sin(w) - b * math.cos(w), a * math.cos(w) + b * math.sin(w)); C1 = [gir(*p) for p in CIUFFO]; ciuffo.faccia(C1, -1); ciuffo.faccia([(-x, y) for x, y in C1], 0, ([0, 0], [0, math.hypot(.030, .092)]), math.radians(-162), None, .1)
for f in ciuffo.F:
    if geometry.normal(*[V((*q, 0)) for q in f['q']]).z < 0: f['q'] = f['q'][::-1]
PZ = [corpo, ala('ala_s', -1), ala('ala_d', 1), coda, ciuffo]
a1 = .07
c_, s_ = math.cos(w), math.sin(w); cy, cz = V((0, 1, 0)), V((0, 0, 1)); xa, ya = (cy * s_ - cz * c_), (cy * c_ + cz * s_) # the first side of the crest stands upright: its printed face looks to one side
CASA = [RC, posa((-1, 0, a1), (0, -1, 0), (-.043, -.004, .026)), posa((-1, 0, -a1), (0, -1, 0), (.043, -.004, .026)), posa((-1, 0, -.12), (0, -1, -.02), (0, .104, .010)), Matrix.Translation((0, -.222, .070)) @ Matrix.Rotation(math.radians(9), 4, 'Z') @ posa(xa, ya, (0, 0, 0))]
def pieghe(pz, k=1., extra=None): # the matrices of all the faces of a piece on its sheet, folded for a part k
    R = []
    for i, f in enumerate(pz.F):
        if f['padre'] < 0: R.append(Matrix.Identity(4)); continue
        A, B = (V((*p, 0)) for p in f['sp']); R.append(R[f['padre']] @ Matrix.Translation(A) @ Matrix.Rotation(f['ang'] * k, 4, B - A) @ Matrix.Translation(-A))
    return R
err = max((CASA[0] @ M @ V((*q, 0)) - p).length for f, M in zip(corpo.F, pieghe(corpo)) for q, p in zip(f['q'], f['P'])); dice('facce', [len(p.F) for p in PZ], 'errore della piega', round(err, 6)); assert err < 2e-4
def tutto(k=1., dove=None): # the whole model as triangles, with the piece and the face of each
    P, T, I = [], [], []
    for n, pz in enumerate(PZ):
        C = CASA[n] if dove is None else dove[n]
        for i, (f, M) in enumerate(zip(pz.F, pieghe(pz, k))):
            b = len(P); P += [C @ M @ V((*q, 0)) for q in f['q']]; tr = geometry.tessellate_polygon([[V((*q, 0)) for q in f['q']]]); T += [tuple(b + j for j in t) for t in tr]; I += [(n, i)] * len(tr)
    return P, T, I
# ================= THE SHEET: where each piece is printed (metres on the road: u to the right, v ahead) =================
K = 29.; FOGLIO = [(0, -1, 0), (.8, 13.2, 0), (-.8, 13.2, 0), (10.2, 3.0, 0), (-10.4, -2.5, 0)]
BX = [(np.concatenate([f['q'] for f in p.F]).min(0), np.concatenate([f['q'] for f in p.F]).max(0)) for p in PZ]; dice('misure in metri', [(p.nome, ((b - a) * K).round(1).tolist()) for p, (a, b) in zip(PZ, BX)])
if 'forma' in sys.argv:
    P, T, I = tutto(); bv = BVHTree.FromPolygons(P, T); COL = {'corpo': (.35, .36, .38), 'ala_s': (.30, .31, .34), 'ala_d': (.30, .31, .34), 'coda': (.4, .4, .38), 'ciuffo': (.85, .7, .15)}
    foto('forma', bv, lambda i, q: np.array(COL[PZ[I[i][0]].nome]) * (1 + .12 * ((I[i][1] * 7) % 3 - 1)), [VISTE[0], VISTE[1], ((.35, -.62, .34), (.68, .40, 0), (-.18, .30, .62), (-.50, .80, -.42))])
    P, T, I = tutto(0., [Matrix.Translation((x / K, y / K, 0)) for x, y, _ in FOGLIO]); bv = BVHTree.FromPolygons(P, T); foto('foglio', bv, lambda i, q: np.array(COL[PZ[I[i][0]].nome]) * (1 + .25 * ((I[i][1] * 7) % 3 - 1)), [((0, .2, .5), (1.15, 0, 0), (0, 1.15, 0), (0, 0, -1))], 560, 560); dice('foto della forma'); sys.exit()

# ================= THE PRINT =================
R_, SS = 50, 2; RS = R_ * SS; MARG = 5 # pixels per metre on the finished sheet, and how much finer it is drawn
U8 = lambda *c: np.array(c, f4) / 255; CARTA = U8(243, 240, 231); INCH = U8(44, 48, 66); cam = lambda a, b, x: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1)); mi = lambda a, b, t: a + (b - a) * t[..., None]
def segm(X, Y, a, b): # distance from a segment, and on which side
    d = np.array(b) - np.array(a); t = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1]) / (d @ d), 0, 1); return np.hypot(X - a[0] - d[0] * t, Y - a[1] - d[1] * t), (X - a[0]) * d[1] - (Y - a[1]) * d[0]
def dentro(X, Y, Q): # inside an outline
    r = np.zeros(X.shape, bool); n = len(Q)
    for i in range(n): (x0, y0), (x1, y1) = Q[i], Q[(i + 1) % n]; r ^= ((y0 > Y) != (y1 > Y)) & (X < (x1 - x0) * (Y - y0) / ((y1 - y0) or 1e-9) + x0)
    return r
def orlo_(X, Y, Q): return np.min([segm(X, Y, Q[i], Q[(i + 1) % len(Q)])[0] for i in range(len(Q))], 0)
def griglia(x0, y0, x1, y1): w, h = (int(math.ceil((b - a) * K * RS / SS) * SS) for a, b in ((x0, x1), (y0, y1))); return np.meshgrid(x0 + (np.arange(w) + .5) / (K * RS), y0 + (np.arange(h) + .5) / (K * RS))
rng = np.random.default_rng(3); GR = rng.random((97, 89)).astype(f4)
def grana(X, Y, p): u, v = X * K / p, Y * K / p; i, j = np.floor(u).astype(int), np.floor(v).astype(int); a, b = u - i, v - j; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b); G = lambda q, w: GR[w % 97, q % 89]; return (G(i, j) * (1 - a) + G(i + 1, j) * a) * (1 - b) + (G(i, j + 1) * (1 - a) + G(i + 1, j + 1) * a) * b
def penna(C, X, Y, Q, base, nota): # the white border that is left all round when one cuts, the worn creases, the grain of the paper
    C = C * (.965 + .07 * grana(X, Y, .05))[..., None] * (.97 + .06 * grana(X, Y, .9))[..., None]; return mi(C, CARTA, cam(.105 / K, .070 / K, base)) if nota is None else mi(mi(C, CARTA, .62 * cam(.050 / K, .020 / K, nota)), CARTA, cam(.105 / K, .070 / K, base))
def squame(u, v): # rounded feathers laid like tiles, tips towards +v: how dark the edge of the one on top is, and how far along it one is
    ink, lu = np.zeros(u.shape, f4), np.zeros(u.shape, f4); fatto = np.zeros(u.shape, bool)
    for r in range(-1, 2):
        R0 = np.floor(v) + r - 1; c = np.round(u - .5 * (R0 % 2)) + .5 * (R0 % 2); a, b = (u - c) / .62, (v - R0) / 1.55; d = np.sqrt(np.maximum(np.abs(a) ** 2.2 + np.maximum(b, 0) ** 2.6, 0)); q = (d < 1) & ~fatto & (b > -.2); ink[q] = cam(.84, .97, d[q]); lu[q] = np.clip(b[q], 0, 1); fatto |= q
    return ink, lu
TIPI = [(.398, -.046), (.392, -.010), (.368, .022), (.336, .047), (.298, .063), (.255, .070), (.205, .068)]; TAGLI = [(.366, -.040), (.345, -.018), (.318, .002), (.288, .020), (.253, .034), (.215, .046), (.165, .050)]; BASI = [(.236, -.071), (.223, -.056), (.210, -.043), (.196, -.032), (.181, -.022), (.165, -.014), (.147, -.008)]
def stampa_ala(sotto): # x outwards, y towards the tail
    X, Y = griglia(0, -.101, .398, .070); X, Y = X, Y; P1, P2, SE, CO, BI = U8(74, 78, 92), U8(104, 108, 122), U8(150, 153, 162), U8(112, 116, 128), U8(246, 243, 234)
    n = np.zeros(X.shape, int); li = np.full(X.shape, 9., f4)
    for a, b in zip(BASI, TAGLI): d, l = segm(X, Y, a, b); n += l < 0; li = np.minimum(li, np.where(segm(X, Y, a, (b[0] + (b[0] - a[0]) * 2, b[1] + (b[1] - a[1]) * 2))[0] < d, 9, d))
    LI = [(.286, -.100), *BASI, (.150, .075)]; d, l = zip(*[segm(X, Y, LI[i], LI[i + 1]) for i in range(len(LI) - 1)]); dd = np.min(d, 0); mano = dentro(X, Y, LI + [(.5, .075), (.5, -.100)]); k = n / 7.
    C = mi(np.broadcast_to(P1, X.shape + (3,)), P2, np.clip(k, 0, 1)); sh = np.full(X.shape, 9., f4) # the long feathers: each with its shaft and a paler edge
    for i, t in enumerate(TIPI): a = BASI[i]; b = BASI[i - 1] if i else (.262, -.088); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); sh = np.where(n == 7 - i, segm(X, Y, m, t)[0], sh)
    C = mi(C, P2 * 1.25, .55 * cam(.012, .002, li)); C = mi(C, CARTA, .55 * cam(.0016, .0006, sh)); C = mi(C, INCH, .80 * cam(.0017, .0007, li))
    w = .0178; u = (X + .004 * cam(-.01, .07, Y)) / w; fu = np.abs(u - np.round(u)) * w; C2 = np.broadcast_to(SE, X.shape + (3,)) * (.90 + .16 * (np.round(u - .5) % 2))[..., None]; C2 = mi(C2, CARTA, .45 * cam(.0014, .0005, np.abs(u - np.floor(u) - .5) * w)); C2 = mi(C2, INCH, .62 * cam(.0016, .0006, fu)) # the short ones
    yb, ya_ = -.004 + .006 * np.abs(np.sin(X / .0178 * math.pi)) ** .6 - .02 * cam(.13, .20, X), -.040 - .024 * cam(.06, .20, X); bi = cam(-.0008, .0008, Y - ya_) * cam(.0008, -.0008, Y - yb) * cam(.214, .206, X); C2 = mi(C2, INCH, .5 * cam(.0060, .0, Y - yb) * (Y > yb)); C2 = mi(C2, BI, bi); C2 = mi(C2, INCH, .40 * bi * cam(.0015, .0006, fu) * cam(-.020, -.006, Y))
    ik, lu = squame(X / .0150, (Y + .11) / .0125); cv = cam(.0008, -.0008, Y - ya_); C3 = np.broadcast_to(CO, X.shape + (3,)) * (.82 + .30 * lu)[..., None]; C3 = mi(C3, INCH, .62 * ik); C2 = mi(C2, C3, cv); C2 = mi(C2, INCH, .55 * cam(.0016, .0006, np.abs(Y - ya_)) * (X < .21)); oltre = cam(.0008, -.0008, Y - ya_ - .002) * mano; C = mi(C2, C, cam(-.0006, .0006, np.where(mano, dd, -dd))); C = mi(C, INCH, .5 * cam(.0018, .0007, dd))
    if sotto: C = C * .36 + CARTA * .63
    Q = ORLO_A; ba = orlo_(X, Y, Q); pi_ = np.minimum(np.abs(X - .112), np.abs(X - .224)); return penna(C, X, Y, Q, ba, pi_)
def stampa_coda(sotto): # x sideways, y towards the tip
    X, Y = griglia(-.066, 0, .066, .300); A = np.abs(X); T1, T2, T3 = U8(86, 90, 104), U8(150, 146, 120), U8(206, 196, 142); NO = [(.050, .160), (.036, .200), (.021, .234), (.008, .258)]; BA = [(.017, .012), (.012, .012), (.008, .012), (.0035, .012)]; n = np.zeros(X.shape, int); li = np.full(X.shape, 9., f4)
    for a, b in zip(BA, NO): d, l = segm(A, Y, a, b); n += l < 0; li = np.minimum(li, d)
    n = 4 - n; C = np.where((n == 0)[..., None], T1, np.where((n <= 2)[..., None], T1 * .6 + T2 * .4, T3)); ba_ = .5 + .5 * np.sin(Y * 420 + A * 160); C = mi(C, T1, .35 * cam(.35, .8, ba_) * (n > 2)); C = mi(C, INCH, .75 * cam(.0016, .0006, li)); C = mi(C, CARTA, .35 * cam(.030, .0, Y) * 0)
    for t, a, b in zip([(.066, .168), (.052, .212), (.036, .248), (.018, .274), (0, .300)], [(.020, .010), *BA], [*BA, (0, .012)]): C = mi(C, CARTA, .5 * cam(.0013, .0005, segm(A, Y, ((a[0] + b[0]) / 2, .012), t)[0]) * (n == 4 - [(.066, .168), (.052, .212), (.036, .248), (.018, .274), (0, .300)].index(t)))
    if sotto: C = C * .36 + CARTA * .63
    return penna(C, X, Y, None, orlo_(A, Y, [(-.02, 0)] + CODA[1:-1] + [(0, .300), (-.02, .31)]), A)
def stampa_ciuffo(): # on the sheet: the front edge is the y axis
    Q = C1; X, Y = griglia(min(p[0] for p in Q), min(p[1] for p in Q), max(p[0] for p in Q), max(p[1] for p in Q)); G1, G2, G3 = U8(250, 214, 92), U8(236, 184, 52), U8(188, 176, 140); c0 = np.array(gir(.035, .002)); r = np.hypot(X - c0[0], Y - c0[1]); C = mi(np.broadcast_to(G2, X.shape + (3,)), G1, cam(.0, .07, r)); co = np.array(gir(.128, .054)); C = mi(C, G3, .75 * cam(.060, .025, np.hypot(X - co[0], Y - co[1]))); li = np.full(X.shape, 9., f4); sh = li.copy()
    for p in CIUFFO[2:-1:2]: li = np.minimum(li, segm(X, Y, tuple(c0 + (np.array(gir(*p)) - c0) * .25), gir(*p))[0])
    for p in CIUFFO[1:-1:2]: sh = np.minimum(sh, segm(X, Y, tuple(c0 + (np.array(gir(*p)) - c0) * .35), gir(*p))[0])
    C = mi(C, U8(196, 128, 30), .75 * cam(.0016, .0006, li)); C = mi(C, CARTA, .6 * cam(.0013, .0005, sh)); return penna(C, X, Y, Q, orlo_(X, Y, Q), None)
OCCHIO, GUANCIA = np.array([.0305, -.2100, .0395]), np.array([.0385, -.1930, .0160])
def stampa_corpo():
    (x0, y0), (x1, y1) = BX[0]; X, Y = griglia(x0, y0, x1, y1); C = np.broadcast_to(CARTA, X.shape + (3,)).copy(); Me = pieghe(corpo); ce = {(f['padre'], i) for i, f in enumerate(corpo.F)}; N = 9
    for i, f in enumerate(corpo.F):
        q = f['q']; a, b = q.min(0) - .004, q.max(0) + .004; cx = slice(max(0, int((a[0] - x0) * K * RS)), int((b[0] - x0) * K * RS) + 1); cy_ = slice(max(0, int((a[1] - y0) * K * RS)), int((b[1] - y0) * K * RS) + 1); x, y = X[cy_, cx], Y[cy_, cx]; m = dentro(x, y, q.tolist()) | (orlo_(x, y, q.tolist()) < .0012)
        M = np.array(CASA[0] @ Me[i]); gx, gy = np.linspace(a[0], b[0], N), np.linspace(a[1], b[1], N); H = np.zeros((N, N, 3), f4); vero = lambda p: TESTA + (V(p) - TESTA) / (GRANDE + (1 - GRANDE) * min(1, max(0, (p[1] + .16) / .03)))
        for r, yy in enumerate(gy):
            for c, xx in enumerate(gx): p = M[:3, :3] @ (xx, yy, 0) + M[:3, 3]; H[r, c] = colore_vivo(vero(p))
        u, v = (x - a[0]) / (b[0] - a[0]) * (N - 1), (y - a[1]) / (b[1] - a[1]) * (N - 1); iu, iv = np.clip(u.astype(int), 0, N - 2), np.clip(v.astype(int), 0, N - 2); u, v = np.clip(u - iu, 0, 1)[..., None], np.clip(v - iv, 0, 1)[..., None]; L = (H[iv, iu] * (1 - u) + H[iv, iu + 1] * u) * (1 - v) + (H[iv + 1, iu] * (1 - u) + H[iv + 1, iu + 1] * u) * v
        P3 = np.stack([M[k, 0] * x + M[k, 1] * y + M[k, 3] for k in range(3)], -1); T0 = np.array(TESTA); te = 1 / (GRANDE + (1 - GRANDE) * np.clip((P3[..., 1] + .16) / .03, 0, 1)); W = T0 + (P3 - T0) * te[..., None]
        c = srgb(np.clip(L, 0, 1)); lum = c.mean(-1); giallo = np.clip((c[..., 0] - c[..., 2]) * 3.2, 0, 1) * cam(-.135, -.155, W[..., 1]); gr = CARTA * (.44 + .62 * np.clip(lum - .18, 0, 1))[..., None] * np.array([.98, 1., 1.05]); ang = np.arctan2(W[..., 0], W[..., 2] - .005); ik, lu = squame(ang * 3.4, (W[..., 1] + .3) / .0185); corp = cam(-.150, -.125, W[..., 1]); gr = gr * (1 - corp * .16 * (1 - lu))[..., None]; gr = mi(gr, INCH, .42 * ik * corp)
        o = mi(gr, U8(252, 220, 104), giallo); ax = np.stack([np.abs(W[..., 0]), W[..., 1], W[..., 2]], -1); dg = np.linalg.norm((ax - GUANCIA) * (.9, 1, 1), axis=-1); o = mi(o, U8(238, 118, 46), cam(.0150, .0115, dg)); be = cam(-.2375, -.2410, W[..., 1]); o = mi(o, U8(150, 142, 138), be); o = mi(o, INCH, .6 * cam(.0012, .0004, np.abs(W[..., 1] + .2392)))
        de = np.linalg.norm(ax - OCCHIO, axis=-1); o = mi(o, U8(255, 250, 236), cam(.0125, .0112, de)); o = mi(o, U8(28, 24, 30), cam(.0098, .0086, de)); gl = np.linalg.norm(ax - OCCHIO - np.array([0, -.0028, .0036]), axis=-1); o = mi(o, U8(255, 255, 255), cam(.0031, .0023, gl))
        n = len(q); lib, pie = np.full(x.shape, 9., f4), np.full(x.shape, 9., f4)
        for k in range(n):
            e0, e1 = q[k], q[(k + 1) % n]; d = segm(x, y, e0, e1)[0]; cer = any(np.hypot(*((np.array(g['sp'][0]) + g['sp'][1]) / 2 - (e0 + e1) / 2)) < 1e-5 for h, g in enumerate(corpo.F) if g['padre'] >= 0 and (h == i or g['padre'] == i))
            if cer: pie = np.minimum(pie, d)
            else: lib = np.minimum(lib, d)
        o = penna(o, x, y, None, lib * 1.35, pie); C[cy_, cx][m] = o[m]
    return C
TAV = {'corpo': stampa_corpo(), 'ala': stampa_ala(0), 'ala_sotto': stampa_ala(1), 'coda': stampa_coda(0), 'coda_sotto': stampa_coda(1), 'ciuffo': stampa_ciuffo()}; dice('stampe', {k: v.shape[:2] for k, v in TAV.items()})
# all on one sheet: each print has a strip of white paper round it
POSTI, W_, H_ = {}, 0, 0
def metti(n, x, y): global W_, H_; h, w = (v // SS for v in TAV[n].shape[:2]); POSTI[n] = (x, y, w, h); W_, H_ = max(W_, x + w + MARG), max(H_, y + h + MARG); return x + w + 2 * MARG, y + h + 2 * MARG
xb, yb_ = metti('corpo', MARG, MARG); x2, y2 = metti('ala', xb, MARG); _, y3 = metti('ala_sotto', xb, y2); x4, _ = metti('ciuffo', xb, y3); x3, y4 = metti('coda', x2, MARG); metti('coda_sotto', x3, MARG); FO = np.broadcast_to(CARTA, (H_, W_, 3)).copy()
for n, (x, y, w, h) in POSTI.items(): FO[y:y + h, x:x + w] = TAV[n][:h * SS, :w * SS].reshape(h, SS, w, SS, 3).mean((1, 3))
salva('stampa', FO); dice('foglio', FO.shape, POSTI)

# ================= FOR THE GAME =================
assert np.isfinite(FO).all(), 'numeri rotti nella stampa'
RG = {'corpo': ('corpo', None), 'ala_s': ('ala', 'ala_sotto'), 'ala_d': ('ala', 'ala_sotto'), 'coda': ('coda', 'coda_sotto'), 'ciuffo': ('ciuffo', None)}; cmin = (min(p[0] for p in C1), min(p[1] for p in C1))
def uv_(nome, reg, x, y):
    if reg is None: return [.5 / W_, .5 / H_] # white paper
    X0, Y0, w, h = POSTI[reg]; a, b = {'corpo': lambda: (x - BX[0][0][0], y - BX[0][0][1]), 'ala': lambda: (abs(x), -y + .101), 'coda': lambda: (x + .066, -y), 'ciuffo': lambda: (abs(x) - cmin[0], y - cmin[1])}[reg.split('_')[0]](); return [(X0 + a * K * R_) / W_, (Y0 + b * K * R_) / H_]
tondo = lambda L, n=4: [round(float(v), n) for v in L]; J = dict(k=K, lati=[W_, H_], pezzi=[], orma=[])
for n, pz in enumerate(PZ):
    qm = max(f['quando'] for f in pz.F) or 1; M = CASA[n]; fx, fy, _ = FOGLIO[n]; FF = []; cerniere = [((np.array(f['sp'][0]) + f['sp'][1]) / 2) for f in pz.F if f['padre'] >= 0]
    for f in pz.F:
        q = f['q']; tr = geometry.tessellate_polygon([[V((*p, 0)) for p in q]]); tr = [t if (q[t[1]] - q[t[0]])[0] * (q[t[2]] - q[t[0]])[1] - (q[t[1]] - q[t[0]])[1] * (q[t[2]] - q[t[0]])[0] > 0 else t[::-1] for t in tr]; fuori, sotto = RG[pz.nome]
        FF.append(dict(p=f['padre'], a=tondo([*(np.array(f['sp'][0]) * K), *(np.array(f['sp'][1]) * K)]) if f['padre'] >= 0 else 0, g=round(f['ang'], 5), w=round(f['quando'] / qm, 3), v=tondo((q * K).ravel(), 3), t=[int(i) for t in tr for i in t], u=tondo([c for p in q for c in uv_(pz.nome, fuori, *p)], 5), s=tondo([c for p in q for c in uv_(pz.nome, sotto, *p)], 5)))
        for i in range(len(q)):
            a, b = q[i], q[(i + 1) % len(q)]
            if any(np.hypot(*(c - (a + b) / 2)) < 1e-5 for c in cerniere): continue
            a, b = a * K + (fx, fy), b * K + (fx, fy); J['orma'].append(tondo([*a, *b], 2))
    J['pezzi'].append(dict(n=pz.nome, c=tondo([M[r][c] * (K if c == 3 else 1) for c in range(4) for r in range(3)], 5), f=[fx, fy], F=FF))
json.dump(J, open(os.path.join(OUT, 'origami.json'), 'w'), separators=(',', ':')); dice('scritto', os.path.getsize(os.path.join(OUT, 'origami.json')), 'bordi', len(J['orma']))
