# What a cold lava flow leaves by the sea, for the course of the volcano: «la Volta delle Canne», a cave the road goes through, whose walls and ceiling are columns of basalt (as in the
# caves of Staffa and of Iceland); «la Rosa di Basalto», columns that open like the petals of a flower round a heart that is still warm; and the little chimneys of spatter that the
# lava builds drop by drop. Every column has five or six sides of its own, shares its corners with its neighbours, and only what can be seen from the road is kept.
# The cave is built as if the road were straight (x = sideways, left positive; y = above the road; z = metres from its mouth): game/canne.js bends it along the road.
#   blender --background --python canne.py -- <folder> [only=grotta,rosa,camini,bombe]      writes canne.json (+ canne.png to look at it); the plate of the stone is manto.py canne
import bpy, sys, os, math, json, time, base64, zlib, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
ARG = sys.argv[sys.argv.index('--') + 1:]; OUT = ARG[0]; SOLO = next((a[5:].split(',') for a in ARG if a.startswith('only=')), None); QUI = os.path.dirname(os.path.abspath(__file__)); t0 = time.time(); TAU = 2 * math.pi
T_ = open(os.path.join(QUI, '..', 'batteria_pacco.py'), encoding='utf-8').read(); exec(T_[T_.index('b64 = lambda'):T_.index('def forma(')])
dice = lambda *a: print('RISULTATO', *a, round(time.time() - t0, 1), 's', flush=True); sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
def caso(*q): # a number between 0 and 1 that belongs to these whole numbers
    h = 2166136261
    for v in q: h = ((h ^ (int(v) & 0xffffffff)) * 16777619) & 0xffffffff; h ^= h >> 13; h = (h * 1274126177) & 0xffffffff
    return ((h ^ (h >> 16)) & 0xffffff) / 0xffffff
def vn(x, y, s=0): # soft noise, 0..1
    i, j = math.floor(x), math.floor(y); f, g = x - i, y - j; f = f * f * (3 - 2 * f); g = g * g * (3 - 2 * g); return (caso(i, j, s) * (1 - f) + caso(i + 1, j, s) * f) * (1 - g) + (caso(i, j + 1, s) * (1 - f) + caso(i + 1, j + 1, s) * f) * g
Q3 = 3 ** .5
class Masso: # faces with their points: position, normal, place on the plate (u: which of the eight sides; v: along the column), tone, kind (0 side, 1 head, 2 broken end)
    def __init__(s): s.P, s.N, s.U, s.K, s.F, s.M = [], [], [], [], [], []   # M: for each face, the middle
    def faccia(s, pts, n, uv, tono, tipo, tri):
        k = len(s.P); c = np.mean(pts, 0); v0 = math.floor(min(q[1] for q in uv)); uv = [(a, b - v0) for a, b in uv]; s.P += [tuple(p) for p in pts]; s.N += [tuple(n)] * len(pts); s.U += uv; s.K += [(tono, tipo)] * len(pts); s.F.append((k, len(pts), tri)); s.M.append(c)
def colonne_(ms, nodi, angoli, tratti, seme, R, fini=8.): # nodi: {(i, k): (x, z)}; tratti: {(i, k): [[from, to, tilt at the top, tilt at the bottom]...]}
    vic = lambda i, k, m: [(i + 1, k + (i & 1)), (i, k + 1), (i - 1, k + (i & 1)), (i - 1, k - 1 + (i & 1)), (i, k - 1), (i + 1, k - 1 + (i & 1))][m]
    for (i, k), L in tratti.items():
        cx, cz = nodi[i, k]; A = [angoli(i, k, m) for m in range(6)]; off = caso(i, k, seme, 7) * 2; to = caso(i, k, seme, 8)
        for a, b, ta, tb in L:
            su = lambda p, y, t: y + t[0] * (p[0] - cx) + t[1] * (p[1] - cz)
            for m in range(6):
                p, q = A[m], A[(m + 1) % 6]; coperti = sorted((c, d) for c, d, _, _ in tratti.get(vic(i, k, m), [])); y = a; pezzi = []
                for c, d in coperti:
                    if c > y: pezzi.append((y, min(c, b)))
                    y = max(y, d)
                    if y >= b: break
                if y < b: pezzi.append((y, b))
                l = math.hypot(q[0] - p[0], q[1] - p[1]); n = np.array([(q[1] - p[1]) / l, 0, -(q[0] - p[0]) / l]); st = int(caso(i, k, m, seme, 9) * 8) % 8; gi = caso(i, k, m, seme, 10) < .5
                for y0, y1 in pezzi:
                    if y1 - y0 < .03: continue
                    e0, e1 = y0 <= a + 1e-6, y1 >= b - 1e-6; f0 = y0 - (0 if e0 else .18); f1 = y1 + (0 if e1 else .18); Y = [f0]
                    if f1 - f0 > 2.4: Y.append(f0 + .8)
                    while f1 - Y[-1] > 4.4: Y.append(Y[-1] + 3.2)
                    if f1 - Y[-1] > 2.4: Y.append(f1 - .8)
                    Y.append(f1); pts, uv = [], []
                    for j, y in enumerate(Y):
                        for z, c in ((0, p), (1, q)): yy = su(c, y, tb) if j == 0 and e0 else su(c, y, ta) if j == len(Y) - 1 and e1 else y; pts.append((c[0], yy, c[1])); uv.append(((st + (1 - z if gi else z)) / 8, yy / 9.6 + off))
                    tri = []
                    for j in range(len(Y) - 1): o = j * 2; tri += [(o, o + 2, o + 3), (o, o + 3, o + 1)]
                    ms.faccia(pts, n, uv, to, 0, tri)
            # the head of the column, worn round where one sees it from near; and its broken end
            if b < 90:
                h = .03 + .05 * caso(i, k, seme, 11); C = [(p[0], su(p, b, ta), p[1]) for p in A]
                if b < fini: D = [(cx + (p[0] - cx) * .80, su((cx + (p[0] - cx) * .8, cz + (p[1] - cz) * .8), b, ta) + h, cz + (p[1] - cz) * .80) for p in A]; pts = C + D + [(cx, b + h * 1.25, cz)]; tri = [t for m in range(6) for t in ((m, 6 + m, 6 + (m + 1) % 6), (m, 6 + (m + 1) % 6, (m + 1) % 6), (6 + m, 12, 6 + (m + 1) % 6))]
                else: pts = C + [(cx, b + h, cz)]; tri = [(m, 6, (m + 1) % 6) for m in range(6)]
                ms.faccia(pts, (0, 1, 0), [(0, 0)] * len(pts), to, 1, tri)
            if a > -2.9: h = (.10 + .26 * caso(i, k, seme, 12)) * (1 if caso(i, k, seme, 13) < .7 else -.7); pts = [(p[0], su(p, a, tb), p[1]) for p in A] + [(cx + .2 * (caso(i, k, 3) - .5), a + h, cz + .2 * (caso(i, k, 4) - .5))]; ms.faccia(pts, (0, -1, 0), [(0, 0)] * 7, to, 2, [(m, (m + 1) % 6, 6) for m in range(6)])
def reticolo(x0, x1, z0, z1, R, seme, mosso=.24):
    nodi = {}
    for i in range(math.floor(x0 / 1.5 / R) - 1, math.ceil(x1 / 1.5 / R) + 2):
        for k in range(math.floor(z0 / Q3 / R) - 1, math.ceil(z1 / Q3 / R) + 2):
            x, z = i * 1.5 * R, (k + .5 * (i & 1)) * Q3 * R
            if x0 <= x <= x1 and z0 <= z <= z1: nodi[i, k] = (x, z)
    def angoli(i, k, m):
        a = m * math.pi / 3; x, z = i * 1.5 * R + R * math.cos(a), (k + .5 * (i & 1)) * Q3 * R + R * math.sin(a); u, v = round(x * 50), round(z * 50); return (x + R * mosso * (caso(u, v, seme, 1) * 2 - 1), z + R * mosso * (caso(u, v, seme, 2) * 2 - 1))
    return nodi, angoli
# ================= the light: how much sky a point sees, how much of the glow of the lava reaches it =================
def raggi(n): i = np.arange(n) + .5; r = np.sqrt(i / n); a = i * 2.399963; return np.stack([r * np.cos(a), np.sqrt(1 - r * r), r * np.sin(a)], 1)
def luce(ms, n, fuochi, suolo, strada=15.2, pav=True): # fuochi: (x, y, z, strength, how far); suolo(x, z): the height of the ground
    P, N = np.array(ms.P), np.array(ms.N); tri = [(k + a, k + b, k + c) for k, _, T in ms.F for a, b, c in T]; X = np.arange(-60, 61, 10.); Z = np.arange(-60, 181, 12.); g = [(x, suolo(x, z), z) for z in Z for x in X]; w = len(X); gt = [t for j in range(len(Z) - 1) for i in range(w - 1) for t in ((j * w + i, (j + 1) * w + i, j * w + i + 1), (j * w + i + 1, (j + 1) * w + i, (j + 1) * w + i + 1))]; k = len(P)
    B = BVHTree.FromPolygons([Vector(p) for p in ms.P] + [Vector(p) for p in g], tri + [tuple(k + i for i in t) for t in gt]); ms.B = B; C = np.zeros((len(P), 3)); 
    for (k, q, _), c in zip(ms.F, ms.M): C[k:k + q] = c
    O = P + (C - P) * .07 + N * .05; R0 = raggi(n); V = np.zeros(len(P)); memo = {}
    for i in range(len(P)):
        m = tuple(N[i].round(3))
        if m not in memo: y = N[i] / np.linalg.norm(N[i]); a = np.cross(y, [0, 0, 1.] if abs(y[2]) < .9 else [1., 0, 0]); a /= np.linalg.norm(a); b = np.cross(a, y); memo[m] = [Vector(v) for v in (R0[:, :1] * a + R0[:, 1:2] * y + R0[:, 2:] * b)]
        o = Vector(O[i]); s = 0.
        for d in memo[m]:
            h = B.ray_cast(o, d, 90.)
            if h[0] is None: s += .74 + .26 * d.y if d.y > 0 else .40
            elif h[2] >= len(tri): s += .24 if pav and abs(h[0].x) < strada else .17
            else: s += .05 * min(1., h[3] / 6)
        V[i] = s / n
    G = np.zeros(len(P))
    for x, y, z, f, r in fuochi: d = np.array([x, y, z]) - O; l = np.linalg.norm(d, axis=1) + 1e-6; G += f * np.clip((d * N).sum(1) / l * .75 + .25, 0, 1) / (1 + (l / r) ** 2)
    ms.V, ms.G = np.clip(V, 0, 1), np.clip(G, 0, 1)
def vista(ms, occhi, curva=None): # only the faces that somebody on the road can see (curva: where the road truly takes them)
    B, T = ms.B, []
    E = np.array(occhi); N = np.array([ms.N[k] for k, _, _ in ms.F]); M = np.array(ms.M)
    if curva: PS = ms.P; ms.P = curva(PS).tolist(); M = curva(M); N = np.stack([np.cross(np.subtract(ms.P[k + t[0][1]], ms.P[k + t[0][0]]), np.subtract(ms.P[k + t[0][2]], ms.P[k + t[0][0]])) for k, _, t in ms.F]); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12; B = BVHTree.FromPolygons([Vector(p) for p in ms.P], [(k + a, k + b, k + c) for k, _, t in ms.F for a, b, c in t])
    for j, (k, q, t) in enumerate(ms.F):
        pt = np.array(ms.P[k:k + q]); c = M[j]; pr = [c + N[j] * .04] + [c + (p - c) * .82 + N[j] * .04 for p in (pt if q < 9 else pt[[0, 1, -2, -1]])]; d = E - c; f = (d * N[j]).sum(1) > (.0 if ms.K[k][1] == 0 else -1.); e = E[f]; l = np.linalg.norm(e - c, axis=1); e = e[np.argsort(l)][::1 if len(l) < 60 else 2 if len(l) < 150 else 3]; ok = False
        for p in pr:
            o = Vector(p)
            for w in e:
                v = Vector(w - p); h = B.ray_cast(o, v.normalized(), v.length)
                if h[0] is None: ok = True; break
            if ok: break
        T.append(ok)
    dice('faces', len(T), 'seen', sum(T)); ms.F = [f for f, a in zip(ms.F, T) if a]; ms.M = [m for m, a in zip(ms.M, T) if a]; ms.P = PS if curva else ms.P
def chiudi(ms, passo=.002, liscio=None): # the numbers of the game
    I = np.array([(k + a, k + b, k + c) for k, _, T in ms.F for a, b, c in T]); P, N, U, K = np.array(ms.P), np.array(ms.N, float), np.array(ms.U, float), np.array(ms.K, float); N /= np.linalg.norm(N, axis=1, keepdims=True); o, J = ordina(I, len(P)); P, N, U, K, V, G = P[o], N[o], U[o], K[o], ms.V[o], ms.G[o]; lo = P.min(0); assert len(P) < 65536, len(P)
    S = np.stack([V * 255, G * 255, K[:, 0] * 255, K[:, 1] * 127], 1).round().clip(0, 255); d = dict(n=len(P), t=len(J), lo=[round(float(x), 4) for x in lo], s=passo, p=colonne(np.round((P - lo) / passo), 16), N=colonne(np.round(N * 127), 8), u=colonne(np.round(U * 8192), 16), m=colonne(S, 8), i=indici(J)); dice(len(P), 'points', len(J) // 3, 'triangles'); return d, (P, N, S, J.reshape(-1, 3))
# the road of the course (metre, x, z, height): from it one sees the cave and the rose, and only what one sees is kept
STRADA = [[30,0,30,4],[42,0,42,4],[54,0,54,4],[66,0,66,4],[78,0,78,4],[90,0,90,4],[102,0,102,4],[114,0,114,4],[126,0,126,4],[138,0,138,4],[150,-0.1,150,4],[162,-0.3,162,4],[174,-0.8,174,4],[186,-1.7,185.9,4],[198,-3.4,197.8,4],[210,-5.8,209.6,4],[222,-9.1,221.1,4],[234,-13.4,232.3,4],[246,-18.5,243.2,4],[258,-24.4,253.6,4],[270,-31.2,263.5,4],[282,-38.8,272.8,4],[294,-47,281.5,4],[306,-55.9,289.6,4],[318,-65.4,296.9,4],[330,-75.3,303.7,4],[342,-85.5,310.1,4],[354,-95.8,316.1,4.1],[366,-106.3,322,4.2],[378,-116.8,327.8,4.4],[390,-127.3,333.6,4.7],[402,-137.8,339.4,5.2],[414,-148.3,345.2,5.8],[426,-158.8,351,6.6],[438,-169.3,356.8,7.5],[450,-179.8,362.6,8.6],[462,-190.3,368.4,9.8],[474,-200.8,374.2,11.2],[486,-211.3,380,12.6],[498,-221.8,385.8,14.2],[510,-232.3,391.7,15.7],[522,-242.6,397.9,17.3],[534,-252.6,404.4,18.8],[546,-262.3,411.5,20.4],[558,-271.5,419.2,21.9],[570,-280.1,427.6,23.5],[582,-287.9,436.7,25.1],[594,-294.9,446.4,26.6],[606,-301.1,456.7,28.2],[618,-306.5,467.4,29.7],[630,-311.1,478.5,31.3],[642,-315.3,489.7,32.9],[654,-319.1,501.1,34.4],[666,-322.6,512.6,36],[678,-326.2,524.1,37.5],[690,-329.6,535.5,39.1],[702,-333.1,547,40.7],[714,-336.6,558.5,42.2],[726,-340.1,570,43.8],[738,-343.6,581.5,45.3],[750,-347.1,592.9,46.9],[762,-350.6,604.4,48.5],[774,-354.1,615.9,50],[786,-357.4,627.4,51.6],[798,-360.5,639,53.1],[810,-363.1,650.8,54.7],[822,-365,662.6,56.3],[834,-366,674.6,57.8],[846,-366,686.5,59.4],[858,-365,698.5,60.9],[870,-362.8,710.3,62.5],[882,-359.5,721.8,64],[894,-355.2,733,65.6],[906,-349.9,743.8,67],[918,-343.7,754,68.4]]
def dalla_strada(x0, z0, h, y0, da, a, gira=False, alti=(3.2, 5.6)): # the eyes of who drives, seen from the cave (or from the rose, which looks back)
    O = []; c, k = math.cos(h), math.sin(h)
    for s, x, z, y in STRADA:
        if da <= s <= a:
            dx, dz = x - x0, z - z0; X, Z = dx * c - dz * k, dx * k + dz * c; X, Z = (-X, -Z) if gira else (X, Z); O += [(X + o, y - y0 + t, Z) for o in (-6., 6.) for t in alti] + ([(X, y - y0 + 11., Z)] if 90 < s < 210 else [])
    return O
CURVA = np.array([[196,-3.04,195.86,-0.1469],[204,-4.48,203.73,-0.1923],[212,-6.3,211.52,-0.2416],[220,-8.51,219.21,-0.2935],[228,-11.13,226.77,-0.3467],[236,-14.14,234.17,-0.4],[244,-17.55,241.41,-0.4533],[252,-21.34,248.46,-0.5067],[260,-25.5,255.29,-0.56],[268,-30.01,261.89,-0.6133],[276,-34.88,268.24,-0.6667],[284,-40.07,274.33,-0.72],[292,-45.58,280.13,-0.7732],[300,-51.39,285.63,-0.8251],[308,-57.46,290.83,-0.8743],[316,-63.77,295.75,-0.9198],[324,-70.28,300.4,-0.96],[332,-76.95,304.82,-0.9938],[340,-83.74,309.05,-1.0204],[348,-90.62,313.13,-1.04],[356,-97.56,317.11,-1.0531],[364,-104.54,321.02,-1.061]]) # the bend in which the cave stands (metre, x, z, heading), every eight metres
def in_curva(P, s0=236., y0=0.): # as the game bends it (piega of canne.js): beyond 16 m the ground is squeezed on the inner side
    P = np.asarray(P, float); s = s0 + P[:, 2]; c = [np.interp(s, CURVA[:, 0], CURVA[:, j]) for j in (1, 2, 3)]; k = np.interp(s, CURVA[:, 0], np.gradient(CURVA[:, 3], CURVA[:, 0])); u = P[:, 0]; a = np.abs(u); R = np.maximum(1 / np.maximum(np.abs(k), 1e-6) - 16, 4); d = np.maximum(a - 16, 0); w = np.where((u * k > 0) & (R < 900), np.sign(u) * (np.minimum(a, 16) + d / (1 + d / (.9 * R))), u); return np.stack([c[0] + np.cos(c[2]) * w, P[:, 1] + y0, c[1] - np.sin(c[2]) * w], 1)
FORME, GUARDA = {}, {}; vuoi = lambda n: SOLO is None or n in SOLO
# ================= 1. the cave =================
if vuoi('grotta'):
    R = 1.22; LU = 110.; nodi, angoli = reticolo(-47, 37, -11, LU + 1, R, 5); TR = {}; PIL = [(11.5, 2.3), (31., 1.9), (50., 1.7), (69.5, 2.2), (88., 1.8), (105., 3.0)]; suolo = lambda x, z: -.1 - 1.1 * max(0, abs(x) - 19) ** .5 if abs(x) > 15 else 0.
    FU = [(-17.7, .5, z, .95, 2.9) for z in (17., 38., 57., 75., 94.)] + [(17.2, .4, z, .55, 2.0) for z in (36., 73.)] # where the lava shows: pools at the foot of the walls
    for (i, k), (x, z) in nodi.items():
        r1, r2, r3 = caso(i, k, 21), caso(i, k, 22), caso(i, k, 23); ti = lambda a, n: (a * (caso(i, k, n) - .5), a * (caso(i, k, n + 1) - .5)); ax = abs(x); L = []; quota = .62 # the steps come in layers, as the joints do
        boc = 1.5 * (vn(x / 7, 3.1, 31) - .5) + .9 * (r1 - .5); dentro = z > boc; fuori = z < boc # the front of the cliff is not flat
        H = 25.5 - .0085 * (x - 3) ** 2 - .010 * max(0, x - 3) ** 2 + 5. * (vn(x / 9, z / 11, 32) - .5) + 2.4 * (r2 - .5); H = round(H / quota) * quota
        cs = 15.2 - 5.4 * (min(ax, 22) / 16.5) ** 2.1 + 2.6 * (vn(x / 8, z / 8, 33) - .5) + 1.5 * (r1 - .5) * (1.5 if r3 > .8 else 1) + 2.4 * sm(9, 0, z) + 1.8 * sm(LU - 9, LU, z); cs = max(cs, 9.6 if ax < 11 else 7.6); cs = round(cs / quota) * quota + .2 * r3
        if fuori: # the causeway before the mouth: low heads that climb towards the cliff
            if ax > 15.9: h = .35 + 3.4 * max(0, 1 + (z - boc) / 9.) ** 1.5 * sm(15.5, 21, ax) + 1.5 * r1 * sm(-10, 0, z) + .25 * r2; h *= 1 - .6 * sm(28, 42, ax); L.append([-3., round(h / .31) * .31 + .05 * r3, ti(.10, 41), None]) if z > -8 + 5 * vn(x / 5, 9, 34) else None
        else:
            sin = x > 0; muro = False
            if sin: muro = any(abs(z - a) < b + .8 * (r1 - .5) for a, b in PIL) and 16.3 + 1.2 * r2 < x < 20.8 + 1.5 * r1 or x > 15.8 and z < 4.5 or x > 24.5 and z < 9
            else: muro = x < -(19.3 + 2.6 * (vn(z / 9, 1, 35) - .5) * 2 + .8 * r1)
            if sin and x > 23.4 + 1.6 * r1 and not muro: continue
            if ax > 27 and z > 9: continue # behind the front there is nothing to see
            if muro: L.append([-3., H, ti(.12, 43), None])
            else:
                L.append([cs, H, ti(.10, 45), ti(.17, 47)])
                if ax > 15.75 and min(math.hypot((x - a) * (1.15 if x < 0 else 1.3), (z - c) * .62) for a, _, c, _, _ in FU) > 1.9: h = (.35 + 1.3 * r1 * r1 + .8 * vn(z / 4, x / 3, 36)) if sin else .4 + 5.2 * ((ax - 15.75) / 4.2) ** 1.15 + 1.2 * (r2 - .35) + 1.5 * (vn(z / 6, 2, 37) - .5); L.append([-3., min(max(.3, round(h / .31) * .31 + .05 * r3), cs - 1.2), ti(.10, 49), None])
        if L: TR[i, k] = [[a, b, t, u or (0, 0)] for a, b, t, u in L]
    G = Masso(); colonne_(G, nodi, angoli, TR, 5, R); dice('cave', len(TR), 'columns', len(G.F), 'faces')
    luce(G, 40, FU, suolo); dice('light'); occhi = [(x + o * math.cos(h), y - 4. + t, z - o * math.sin(h)) for s, x, z, y in STRADA if s < 236 for h in (float(np.interp(s, CURVA[:, 0], CURVA[:, 3], 0.)),) for o in (-7., 0., 7.) for t in ((3.2, 5.6, 11.) if 90 < s < 210 else (3.2, 5.6))] + in_curva([(x, y, z) for z in np.arange(-22, 126, 4.) for x, y in ((-7., 3.2), (0., 5.4), (7., 3.2))]).tolist(); dentro_ = len(occhi); vista(G, occhi, in_curva)
    P = np.array(G.P); P[:, 0] += .030 * np.clip(P[:, 1], 0, 40) * np.sin(P[:, 2] / 21 + 1) ; G.P = P.tolist(); FORME['grotta'], GUARDA['grotta'] = chiudi(G)
    # how dark it is on the road inside (a carpet 30 x 126 m), and the glow on it
    X, Z = np.linspace(-15, 15, 13), np.linspace(-8, LU + 8, 43); m = Masso(); m.P = [(x, 0, z) for z in Z for x in X]; B = G.B; R0 = [Vector(v) for v in raggi(90)]; buio = []
    for p in m.P:
        o = Vector(p) + Vector((0, .25, 0)); s = 0.
        for d in R0: h = B.ray_cast(o, d, 90.); s += 1. if h[0] is None else .06
        g = sum(f / (1 + (((p[0] - x) ** 2 + (p[2] - z) ** 2 + y * y) ** .5 / (r * 1.15)) ** 2) for x, y, z, f, r in FU); buio += [int(round(255 * s / 90)), int(round(255 * min(1, g)))]
    FORME['tappeto'] = dict(x=[-15, 15, 13], z=[-8, LU + 8, 43], v=buio); FORME['fuochi'] = [[round(v, 2) for v in f] for f in FU]; FORME['pilastri'] = PIL
# ================= 2. the rose =================
if vuoi('rosa'): # x to the right, y up (0 = the road), z towards who arrives
    R = 1.35; RA, YC = 13.2, 17.5; nodi, angoli = reticolo(-29, 29, -13, 1.5, R, 15); TR = {}
    for (i, k), (x, z) in nodi.items():
        r1, r2, r3 = caso(i, k, 61), caso(i, k, 62), caso(i, k, 63); ti = lambda a, n: (a * (caso(i, k, n) - .5), a * (caso(i, k, n + 1) - .5)); fr_ = 1.2 * (vn(x / 6, 1, 64) - .5) * 2 + .8 * (r1 - .5) - .0055 * x * x
        H = 34.0 - .010 * x * x - (.62 if x < 0 else .34) * max(0, abs(x) - 15) ** 1.25 + 6.5 * (vn(x / 6.5, z / 7, 65) - .5) + 3.2 * (r2 - .5) + .10 * x; H = round(H / .62) * .62; gr = 1 - sm(0, 7, fr_ - z) # the lower steps
        if z > fr_: continue
        d = RA + .7 * (r3 - .3); L = []
        if abs(x) < d and z > -6.4: c = (d * d - x * x) ** .5; L = [[-24., YC - c, ti(.16, 71), None], [YC + c, max(H, YC + c + 2.2), ti(.12, 73), ti(.22, 75)]]
        else: L = [[-24., H, ti(.12, 73), None]]
        TR[i, k] = [[a, b, t, u or (0, 0)] for a, b, t, u in L]
    # the steps at its foot
    for (i, k), (x, z) in reticolo(-29, 29, 1.5, 15, R, 15)[0].items():
        r1, r2 = caso(i, k, 66), caso(i, k, 67); q = 1 - z / (10.5 + 5 * vn(x / 6, 5, 68)); h = -3.2 + 8.5 * max(0, q) ** 1.4 + 1.9 * (r1 - .5) - .16 * max(0, abs(x) - 15) ** 1.3
        if q > 0: TR[i, k] = [[-24., round(h / .31) * .31 + .05 * r2, (.10 * (r1 - .5), .10 * (r2 - .5)), (0, 0)]]
    nodi.update(reticolo(-29, 29, 1.5, 15, R, 15)[0]); G = Masso(); colonne_(G, nodi, angoli, TR, 15, R, 9.)
    def raggio(a, r0, r1, z, w0, w1, s, apre=3.4): # one petal: a column of six sides that lies along the ray at the angle a and grows wider outwards
        u, t = np.array([math.cos(a), math.sin(a), 0]), np.array([-math.sin(a), math.cos(a), 0]); n_ = np.array([0, 0, 1.]); C = np.array([0, YC, z]); gi = (caso(s, 1) - .5) * .5; V = [[(math.cos(gi + m * math.pi / 3), math.sin(gi + m * math.pi / 3) * .92) for m in range(6)]] * 2; RR = [r0, r0 + (r1 - r0) * .28, r0 + (r1 - r0) * .62, r1]; pi = [(caso(s, 2) - .5) * .5, (caso(s, 3) - .5) * .5]; to = caso(s, 4); off = caso(s, 5)
        p = lambda m, r: C + n_ * (apre * (r - r0) / (r1 - r0)) + u * (r + (pi[0] * V[0][m % 6][0] + pi[1] * V[0][m % 6][1]) * (r == r1) * (w0 + (w1 - w0) * (r - r0) / (r1 - r0))) + (t * V[0][m % 6][0] + n_ * V[0][m % 6][1]) * (w0 + (w1 - w0) * (r - r0) / (r1 - r0))
        for m in range(6):
            nn = t * math.cos(gi + (m + .5) * math.pi / 3) + n_ * math.sin(gi + (m + .5) * math.pi / 3)
            if nn[2] < -.55: continue
            st = int(caso(s, m, 6) * 8) % 8; pts, uv = [], []
            for r in RR:
                for q in (0, 1): pts.append(p(m + q, r)); uv.append(((st + q) / 8, r / 9.6 + off))
            f = np.cross(pts[1] - pts[0], pts[2] - pts[0]); tri = [(o, o + 1, o + 3) if f @ nn > 0 else (o, o + 3, o + 1) for o in (0, 2, 4)] + [(o, o + 3, o + 2) if f @ nn > 0 else (o, o + 2, o + 3) for o in (0, 2, 4)]; G.faccia(pts, nn, uv, to, 0, tri)
        pts = [p(m, r1) for m in range(6)]; c = np.mean(pts, 0) + u * .12; f = np.cross(pts[1] - pts[0], c - pts[0]); G.faccia(pts + [c], u, [(0, 0)] * 7, to, 2, [(m, (m + 1) % 6, 6) if f @ u > 0 else (m, 6, (m + 1) % 6) for m in range(6)])
    n1, n2 = 30, 30
    for j in range(n1): a = (j + .52 * (caso(j, 81) - .5)) / n1 * TAU; raggio(a, 2.0 + .9 * caso(j, 82), RA + .2 + 2.5 * caso(j, 83), -6.0, .24, 1.36 + .46 * caso(j, 91), j)
    for j in range(n2): a = (j + .5 + .60 * (caso(j, 84) - .5)) / n2 * TAU; raggio(a, 2.5 + 1.3 * caso(j, 85), RA - 1.6 - 5.6 * caso(j, 86) ** 1.2, -4.9, .28, .92 + .55 * caso(j, 92), 100 + j, 4.4)
    # its heart: seven short columns that look at who comes, with fire between them
    for j, (x, y, r, z) in enumerate([(0, 0, 1.02, -3.1)] + [(1.72 * math.cos(q * TAU / 6 + .3), 1.72 * math.sin(q * TAU / 6 + .3), .86, -3.5 - .5 * caso(q, 88)) for q in range(6)]):
        pts = [np.array([x + r * math.cos(m * math.pi / 3 + .2 * j), YC + y + r * math.sin(m * math.pi / 3 + .2 * j), z]) for m in range(6)]; G.faccia(pts + [np.array([x, YC + y, z + .14])], (0, 0, 1), [(0, 0)] * 7, caso(j, 89), 2, [(m, (m + 1) % 6, 6) for m in range(6)])
        for m in range(6):
            p, q = pts[m], pts[(m + 1) % 6]; nn = (p + q) / 2 - np.array([x, YC + y, z]); nn /= np.linalg.norm(nn); st = int(caso(j, m, 90) * 8) % 8; d = np.array([0, 0, 3.]); G.faccia([p, q, p - d, q - d], nn, [(st / 8, .1), ((st + 1) / 8, .1), (st / 8, .42), ((st + 1) / 8, .42)], caso(j, 89), 0, [(0, 2, 3), (0, 3, 1)])
    suolo = lambda x, z: -2.5 - .2 * max(0, -z); luce(G, 40, [(0, YC, -4.0, 1.7, 3.4)] + [(3.0 * math.cos(q * TAU / 8), YC + 3.0 * math.sin(q * TAU / 8), -5.8, .42, 1.5) for q in range(8)], suolo, pav=False); dice('light'); vista(G, [(x, y, z) for z in (150., 110., 80., 60., 45., 33., 24., 17.) for x in (-34., -22., -10., 0., 12., 26.) for y in (3., 7.)] + dalla_strada(-354.622 + 100 * math.sin(-.289) - 4 * math.cos(-.289), 617.836 + 100 * math.cos(-.289) + 4 * math.sin(-.289), -.289, 59.38, 290, 906, True)); FORME['rosa'], GUARDA['rosa'] = chiudi(G)
# ================= 3. the chimneys =================
if vuoi('camini'):
    D_ = open(os.path.join(QUI, 'draghetto.py'), encoding='utf-8').read(); vN = lambda V, a=1: V / np.maximum(np.linalg.norm(V, axis=a, keepdims=True), 1e-9)
    for a_, b_ in (('A3 = lambda', 'OC, OR, OD'), ('def rete_(', '# ================= I COLORI'), ('def fr(P, k)', 'def colori('), ('def magra(', 'sc = pulito(1.)')): exec(D_[D_.index(a_):D_.index(b_)])
    for v in range(2): # drops of lava that fell one on the other: a tower of lumps, with a mouth at the top and a window at its side
        H, r = (6.6, np.random.default_rng(91)) if v == 0 else (4.3, np.random.default_rng(97)); nL = 17 if v == 0 else 12; gocce = []
        for j in range(nL):
            t = j / (nL - 1); ra = (1.95 - 1.28 * t ** .72) * (1 + .13 * r.normal()); m = int(4 + 8 * (1 - t)); 
            for q in range(m): a = (q + .7 * r.random()) / m * TAU + j * 1.3; s = (.66 - .30 * t) * (.75 + .5 * r.random()); gocce.append((ra * math.cos(a), t * H * .96 + .25 * r.normal() * (1 - t), ra * math.sin(a), s, s * (.7 + .9 * r.random())))
        for q in range(26): a = r.random() * TAU; ra = 1.9 + 1.5 * r.random(); s = .22 + .42 * r.random(); gocce.append((ra * math.cos(a), .05, ra * math.sin(a), s, s * .7))
        lx, lz = (.55, .30) if v == 0 else (-.35, .25) # it leans a little
        def f(X, Y, Z):
            t = np.clip(Y / H, 0, 1.2); x, z = X - lx * t * t, Z - lz * t * t; d = np.sqrt(x * x + z * z) - (1.78 - 1.18 * np.clip(t, 0, 1) ** .72); d = np.maximum(d * .86, Y - H * .97)
            for a, b, c, s, al in gocce: e = np.sqrt(((x - a) / s) ** 2 + ((Y - b) / al) ** 2 + ((z - c) / s) ** 2); d = np.minimum(d, (e - 1) * min(s, al) * .8) if False else -np.log(np.exp(-np.clip(d, -3, 3) * 9) + np.exp(-np.clip((e - 1) * min(s, al) * .85, -3, 3) * 9)) / 9
            bo = np.sqrt(x * x + z * z + ((Y - H * 1.0) * .62) ** 2) - .52; fi = np.sqrt((x - 1.2 * math.cos(.9)) ** 2 * 1.3 + (Y - H * .44) ** 2 * .45 + (z - 1.2 * math.sin(.9)) ** 2 * 1.3) - .36; d = np.maximum(d, -bo); d = np.maximum(d, -fi); return np.maximum(d, -.4 - Y)
        V, F = rete_(f, (-4, -.5, -4), (4, H + .8, 4), .105); F = np.asarray(F); me = bpy.data.meshes.new('c'); me.from_pydata([tuple(q) for q in V], [], [tuple(int(a) for a in q) for q in F]); me.update(); o = bpy.data.objects.new('c', me); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.objects.active = o; md = o.modifiers.new('d', 'DECIMATE'); md.ratio = 1500 / max(1, len(F) * 2); dg = bpy.context.evaluated_depsgraph_get(); m2 = o.evaluated_get(dg).to_mesh(); m2.calc_loop_triangles(); P = np.array([q.co[:] for q in m2.vertices]); I = np.array([q.vertices[:] for q in m2.loop_triangles]); N = np.array([q.normal[:] for q in m2.vertices])
        c = P.mean(0); G = Masso(); G.P, G.N = P.tolist(), N.tolist(); t = np.clip(P[:, 1] / H, 0, 1); G.U = [(0, 0)] * len(P); G.K = [(float(np.clip(.30 + .55 * a, 0, 1)), 1.5) for a in t]; G.F = [(0, len(P), [tuple(int(a) for a in q) for q in I])]; G.M = [P.mean(0)]
        # its own light: the sky, and what burns inside the mouth and behind the window
        B = BVHTree.FromPolygons([Vector(p) for p in P], [tuple(int(a) for a in q) for q in I]); R0 = raggi(40); Vv = []
        for p, n_ in zip(P, vN(N)):
            a = np.cross(n_, [0, 0, 1.] if abs(n_[2]) < .9 else [1., 0, 0]); a /= np.linalg.norm(a); b = np.cross(a, n_); s = 0
            for d in R0[:, :1] * a + R0[:, 1:2] * n_ + R0[:, 2:] * b: h = B.ray_cast(Vector(p + n_ * .05), Vector(d), 30.); s += (.74 + .26 * d[1] if d[1] > 0 else .22) if h[0] is None else .04
            Vv.append(s / 40)
        x, z = P[:, 0] - lx * t * t, P[:, 2] - lz * t * t; bo = np.sqrt(x * x + z * z + ((P[:, 1] - H) * .62) ** 2); fi = np.sqrt((x - 1.2 * math.cos(.9)) ** 2 * 1.3 + (P[:, 1] - H * .44) ** 2 * .45 + (z - 1.2 * math.sin(.9)) ** 2 * 1.3); G.V = np.clip(Vv, 0, 1); G.G = np.clip(1.25 * np.exp(-np.clip(bo - .50, 0, 9) / .30) + 1.15 * np.exp(-np.clip(fi - .36, 0, 9) / .20), 0, 1); FORME[f'camino{v}'], GUARDA[f'camino{v}'] = chiudi(G, .001); FORME[f'camino{v}']['bocca'] = [lx, H, lz]
# ================= 4. the black boulders =================
if vuoi('bombe'): # blocks thrown out of the crater: they cooled while they flew, so their skin is cracked like the crust of bread; in the second one the fire is still inside
    if 'rete_' not in globals():
        D_ = open(os.path.join(QUI, 'draghetto.py'), encoding='utf-8').read(); vN = lambda V, a=1: V / np.maximum(np.linalg.norm(V, axis=a, keepdims=True), 1e-9)
        for a_, b_ in (('A3 = lambda', 'OC, OR, OD'), ('def rete_(', '# ================= I COLORI'), ('def fr(P, k)', 'def colori('), ('def magra(', 'sc = pulito(1.)')): exec(D_[D_.index(a_):D_.index(b_)])
    for v in range(3):
        r = np.random.default_rng(121 + v); piani = [(lambda d: d / np.linalg.norm(d))(r.normal(size=3)) for _ in range(9)]; q_ = .66 + .26 * r.random(9); ax = np.array([(1.25, .92, 1.0), (1.0, 1.12, .9), (1.45, .74, 1.1)][v])
        def f(X, Y, Z):
            x, y, z = X / ax[0], Y / ax[1], Z / ax[2]; P = np.stack([X, Y, Z], -1).reshape(-1, 3); n_ = (np.asarray(fr(P, 1.5)).reshape(X.shape) - .5) * .30 + (np.asarray(fr(P + 7, 4.2)).reshape(X.shape) - .5) * .13; d = np.sqrt(x * x + y * y + z * z) - 1.
            for p, q in zip(piani, q_): d = np.maximum(d, x * p[0] + y * p[1] + z * p[2] - q)
            return d + n_
        V, F = rete_(f, (-1.9, -1.6, -1.9), (1.9, 1.7, 1.9), .085); F = np.asarray(F); me = bpy.data.meshes.new('b'); me.from_pydata([tuple(q) for q in V], [], [tuple(int(a) for a in q) for q in F]); me.update(); o = bpy.data.objects.new('b', me); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.objects.active = o; md = o.modifiers.new('d', 'DECIMATE'); md.ratio = 620 / max(1, len(F) * 2); dg = bpy.context.evaluated_depsgraph_get(); m2 = o.evaluated_get(dg).to_mesh(); m2.calc_loop_triangles(); P = np.array([q.co[:] for q in m2.vertices]); I = np.array([q.vertices[:] for q in m2.loop_triangles]); N = np.array([q.normal[:] for q in m2.vertices])
        G = Masso(); G.P, G.N = P.tolist(), N.tolist(); G.U = [(0, 0)] * len(P); G.K = [(float(r.random()), 1.25)] * len(P); G.F = [(0, len(P), [tuple(int(a) for a in q) for q in I])]; G.M = [P.mean(0)]; G.V = np.clip(.60 + .34 * N[:, 1] + .10 * P[:, 1], .12, 1) * np.clip(.35 + .75 * (P[:, 1] + .75), .3, 1); G.G = np.full(len(P), .82 if v == 1 else 0.) * np.clip(1.1 - .35 * P[:, 1], .3, 1); FORME[f'bomba{v}'], GUARDA[f'bomba{v}'] = chiudi(G, .001)
json.dump(FORME, open(os.path.join(OUT, 'canne_' + '_'.join(SOLO) + '.json' if SOLO else os.path.join(OUT, 'canne.json')), 'w'), separators=(',', ':')); np.save(os.path.join(OUT, 'guarda.npy'), np.array([GUARDA], object), allow_pickle=True); dice('written', {k: len(json.dumps(v)) // 1024 for k, v in FORME.items()})
