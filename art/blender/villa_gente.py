# python villa_gente.py <folder of art/villa_gente.js> <out.bin>: the guests of the villa made light, one mesh each with their shadows in the colours. What the clothes hide is taken away, the rest has fewer triangles
# (few on the bird's body, more on the face and the small things), and for every point a rain of rays says how much light arrives there. A ghost under a sheet is made here too.
import sys, os, json, base64, struct, math
import numpy as np, bpy, mathutils
from mathutils.bvhtree import BVHTree
try: from scipy.spatial import cKDTree
except ImportError: cKDTree = None # only the guests need it
DA, OUT = sys.argv[-2:]; ORD = ['maggiordomo', 'cantante', 'mago', 'giardiniera', 'capitano', 'pittrice', 'conte', 'nonna', 'detective', 'baffi', 'cuoco', 'dama', 'signore']; K = 0.40
def leggi(s, t): return np.frombuffer(base64.b64decode(s), t)
def sfera(n, seme=1): i = np.arange(n) + .5; z = 1 - 2 * i / n; a = i * 2.399963 + seme; r = np.sqrt(1 - z * z); return np.stack([np.cos(a) * r, np.sin(a) * r, z], 1)
RS = sfera(96)
def salda(P, F): q, inv = np.unique(np.round(P * 2e4).astype(np.int64), axis=0, return_inverse=True); inv = inv.ravel(); n = len(q); W = np.zeros((n, 3)); c = np.bincount(inv, minlength=n)[:, None]; np.add.at(W, inv, P); G = inv[F]; G = G[(G[:, 0] != G[:, 1]) & (G[:, 1] != G[:, 2]) & (G[:, 0] != G[:, 2])]; return W / c, G
def oggetto(P, F): me = bpy.data.meshes.new('g'); me.from_pydata([tuple(x) for x in P], [], [tuple(int(k) for k in t) for t in F]); me.validate(); o = bpy.data.objects.new('g', me); bpy.context.scene.collection.objects.link(o); return o
def esce(o): dg = bpy.context.evaluated_depsgraph_get(); m = o.evaluated_get(dg).to_mesh(); m.calc_loop_triangles(); V = np.zeros(len(m.vertices) * 3); m.vertices.foreach_get('co', V); T = np.zeros(len(m.loop_triangles) * 3, np.int64); m.loop_triangles.foreach_get('vertices', T); me = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me); return V.reshape(-1, 3), T.reshape(-1, 3)
def decima(P, F, n): # Blender's own way: it keeps the hems of the cloths
    if n >= len(F) * .95: return P, F
    o = oggetto(P, F); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = max(.02, n / len(F)); return esce(o)
def chiuso(P, F, vox, n, liscia=4): # feathers one over the other become one closed skin
    o = oggetto(P, F); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = vox * 1.3; s.offset = -1; m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = vox; k = o.modifiers.new('l', 'SMOOTH'); k.factor = .6; k.iterations = liscia; V, T = esce(o)
    # only the skin outside: the shells that were left inside are not seen
    U = np.arange(len(V)); from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; nc, L = connected_components(coo_matrix((np.ones(len(T) * 2), (np.r_[T[:, 0], T[:, 1]], np.r_[T[:, 1], T[:, 2]])), shape=(len(V), len(V))), False); sz = [np.ptp(V[L == q], axis=0).prod() for q in range(nc)]; q = int(np.argmax(sz)); T = T[L[T[:, 0]] == q]; u = np.unique(T); mp = -np.ones(len(V), int); mp[u] = np.arange(len(u)); return decima(V[u], mp[T], n)
def normali(W, G): fn = np.cross(W[G[:, 1]] - W[G[:, 0]], W[G[:, 2]] - W[G[:, 0]]); vn = np.zeros_like(W); [np.add.at(vn, G[:, j], fn) for j in range(3)]; return vn / (np.linalg.norm(vn, axis=1)[:, None] + 1e-12)
cotti = {}; PENNE = {0: (.0085, 430), 1: (.0060, 520), 2: (.0055, 130), 3: (.0055, 120)}
def riduci(P, N, C, FL, I, cappello=False):
    if cappello: q = (FL[:, 0] == 1) & (FL[:, 1] == 4) & (P[:, 1] > .188); P[q, 1] = .188 + (P[q, 1] - .188) * .25 # under a hat the head is lower
    T = I.reshape(-1, 3); ar = np.linalg.norm(np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]), axis=1) / 2; T = T[ar > 1e-10]; ar = ar[ar > 1e-10]; pa, fl = FL[T[:, 0], 0].astype(int), FL[T[:, 0], 1].astype(int); col = (np.round(C[T[:, 0]] * 40).astype(int) * [10000, 100, 1]).sum(1); OP, ON, OC, OF, OI = [], [], [], [], []; z = 0
    def metti(W, G, nm, cc, p, f): nonlocal z; OP.append(W); ON.append(nm); OC.append(cc); OF.append(np.tile([p, f], (len(W), 1))); OI.append(G + z); z += len(W)
    for p in range(4): # the bird: crest apart (its feathers are to be seen one by one)
        q = (pa == p) & (fl == 4); t = T[q]
        if not len(t): continue
        cr = np.zeros(len(t), bool)
        if p == 1: cr = P[t].mean(1)[:, 1] > .205
        vi, inv = np.unique(t[~cr], return_inverse=True); F = inv.reshape(-1, 3); W, G = salda(P[vi], F); ch = (p, len(W), round(float(W.sum()), 3))
        if ch not in cotti: cotti[ch] = chiuso(W, G, *PENNE[p])
        V, H = cotti[ch]; vn = normali(V, H); dd, ii = cKDTree(P[vi]).query(V, k=6); w = 1 / (dd + 2e-3); w /= w.sum(1)[:, None]; metti(V, H, vn, (C[vi][ii] * w[..., None]).sum(1), p, 4)
        if cr.any(): vi, inv = np.unique(t[cr], return_inverse=True); W, G = salda(P[vi], inv.reshape(-1, 3)); V, H = decima(W, G, 120); dd, ii = cKDTree(P[vi]).query(V, k=3); metti(V, H, normali(V, H), C[vi][ii].mean(1), p, 4)
    for k in np.unique(np.where(fl != 4, (pa * 10 + fl) * 1000000 + col, -1)): # clothes, beak, feet, eyes: piece by piece, colour by colour
        if k < 0: continue
        q = (fl != 4) & ((pa * 10 + fl) * 1000000 + col == k); t = T[q]; p, f = pa[q][0], fl[q][0]; vi, inv = np.unique(t, return_inverse=True); W, G = salda(P[vi], inv.reshape(-1, 3)); A = ar[q].sum(); n = max(24 if f == 1 else 16, min(len(G), (.20 if f == 7 else .30 if len(G) < 900 else .085) * len(G))); V, H = decima(W, G, n); u = np.unique(H); mp = -np.ones(len(V), int); mp[u] = np.arange(len(u)); V, H = V[u], mp[H]; vn = normali(V, H); dd, ii = cKDTree(P[vi]).query(V, k=min(4, len(vi))); ii = ii.reshape(len(V), -1); w = np.maximum(.02, np.einsum('ij,ikj->ik', vn, N[vi][ii])); w /= w.sum(1)[:, None]; nm = (N[vi][ii] * w[..., None]).sum(1) + vn * .1; nm /= np.linalg.norm(nm, axis=1)[:, None] + 1e-12; metti(V, H, nm, C[vi][ii[:, :1]].mean(1), p, f)
    P, N, C, F, I = map(np.concatenate, (OP, ON, OC, OF, OI)); B = BVHTree.FromPolygons([tuple(x) for x in P], [tuple(int(k) for k in t) for t in I]); return ombre(B, P, N, C, F, I)
def ombre(B, P, N, C, F, I):
    ao = np.zeros(len(P)); brutte = ~(np.linalg.norm(N, axis=1) > .5); q = P - P.mean(0); N = np.where(brutte[:, None], q / (np.linalg.norm(q, axis=1)[:, None] + 1e-9), N)
    for i in range(len(P)):
        n = N[i]; o = mathutils.Vector(P[i] + n * .0022); s = w = 0.
        for d in RS:
            c = d @ n
            if c <= .05: continue
            w += c; h = B.ray_cast(o, mathutils.Vector(d), .30)
            s += c if h[0] is None else c * min(1., h[3] / .30) * .6
        ao[i] = s / w if w > 0 else .8
    return P, N, C, F, I, ao
def fantasma():
    nu, nv = 44, 20; P, N = [], []; A = np.linspace(0, 2 * np.pi, nu, endpoint=False)
    def pt(a, t): # t 0 top .. 1 hem
        y = .245 - .455 * t; r = .070 * math.sin(min(1., t / .20) * math.pi / 2) + .085 * max(0, t - .16) ** .9 + .03 * max(0, t - .7) ** 2; o = max(0, t - .22) ** 1.2 * (.030 * math.sin(7 * a + .5) + .014 * math.sin(13 * a + 1.7) + .010 * math.sin(4 * a)); r += o
        return [math.sin(a) * r, y + .010 * t * math.sin(5 * a), math.cos(a) * r * 1.02 + .020 * math.exp(-((t - .22) / .1) ** 2) * max(0, math.cos(a)) ** 6]
    V = [[0, .249, 0]] + [pt(a, j / nv) for j in range(1, nv + 1) for a in A]; I = [[0, 1 + i, 1 + (i + 1) % nu] for i in range(nu)] + [t for j in range(nv - 1) for i in range(nu) for t in ([1 + j * nu + i, 1 + (j + 1) * nu + i, 1 + j * nu + (i + 1) % nu], [1 + j * nu + (i + 1) % nu, 1 + (j + 1) * nu + i, 1 + (j + 1) * nu + (i + 1) % nu])]
    V, I = np.array(V), np.array(I); fn = np.cross(V[I[:, 1]] - V[I[:, 0]], V[I[:, 2]] - V[I[:, 0]]); vn = np.zeros_like(V); [np.add.at(vn, I[:, j], fn) for j in range(3)]; vn /= np.linalg.norm(vn, axis=1)[:, None]; n = len(V); C = np.tile([.80, .82, .86], (n, 1)); F = np.tile([0, 6], (n, 1))
    # the two holes for the eyes, and a small round mouth: dark ovals a hair in front of the sheet
    B = BVHTree.FromPolygons([tuple(x) for x in V], [tuple(int(k) for k in t) for t in I])
    for x, y, a, b in [(-.027, .176, .0125, .0190), (.027, .176, .0125, .0190), (0, .132, .0085, .0110)]:
        q = [(x, y)] + [(x + a * math.cos(k * math.pi / 6), y + b * math.sin(k * math.pi / 6)) for k in range(12)]; W = []
        for X, Y in q: h = B.ray_cast(mathutils.Vector((X, Y, 1)), mathutils.Vector((0, 0, -1))); W.append([X, Y, h[0][2] + .0022])
        b0 = len(V); V = np.vstack([V, W]); vn = np.vstack([vn, np.tile([0, 0, 1.], (13, 1))]); C = np.vstack([C, np.tile([.012, .012, .02], (13, 1))]); F = np.vstack([F, np.tile([0, 1], (13, 1))]); I = np.vstack([I, [[b0, b0 + 1 + k, b0 + 1 + (k + 1) % 12] for k in range(12)]])
    B = BVHTree.FromPolygons([tuple(x) for x in V], [tuple(int(k) for k in t) for t in I]); return ombre(B, V, vn, C, F, I)
testa, corpi, ip, iv = {}, [], 0, 0; massimo = 0
for k in ORD + ['fantasma']:
    if k == 'fantasma': R = fantasma()
    else: J = json.load(open(os.path.join(DA, k + '.json'))); R = riduci(leggi(J['P'], np.float32).reshape(-1, 3).astype(float), leggi(J['N'], np.float32).reshape(-1, 3).astype(float), leggi(J['C'], np.float32).reshape(-1, 3).astype(float), leggi(J['F'], np.uint8).reshape(-1, 2), leggi(J['I'], np.uint32).astype(np.int64), k in ('nonna', 'mago', 'conte', 'giardiniera', 'capitano', 'detective', 'baffi', 'cuoco')); testa.setdefault('perni', [J['testa'], *J['ala']])
    P, N, C, F, I, ao = R; massimo = max(massimo, np.abs(P).max()); testa.setdefault('tipi', {})[k] = [iv, len(P), ip, len(I) * 3]; iv += len(P); ip += len(I) * 3; corpi.append((P, N, C, F, I, ao)); print(k, len(P), 'v', len(I), 't', 'ao %.2f' % ao.mean(), flush=True)
testa['k'] = K; testa['nv'] = iv; testa['ni'] = ip; assert massimo < K, massimo; cat = lambda i: np.concatenate([q[i] for q in corpi]); srgb = lambda c: np.clip(c, 0, 1) ** (1 / 2.2)
F = cat(3); P = np.zeros((iv, 4), '<i2'); P[:, :3] = np.round(cat(0) / K * 32767); P[:, 3] = F[:, 0] * 16 + F[:, 1]; N = np.zeros((iv, 4), 'i1'); N[:, :3] = np.round(cat(1) * 127); C = np.zeros((iv, 4), 'u1'); C[:, :3] = np.round(srgb(cat(2)) * 255); C[:, 3] = np.round(np.clip(cat(5), 0, 1) * 255);
h = json.dumps(testa, separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4); I = np.concatenate([q[4].reshape(-1) for q in corpi]).astype('<u2'); d = struct.pack('<I', len(h)) + h + P.tobytes() + N.tobytes() + C.tobytes() + I.tobytes(); open(OUT, 'wb').write(d); print(OUT, len(d) // 1024, 'KB', iv, 'v', ip // 3, 't', 'max %.3f' % massimo)
