# The kit of the villa (course "villa", game/villa.js): everything of the house is built here out of patches, in the coordinates of the game (y up, metres of the game:
# 20 of them make one real metre, the karts are toys). A patch is a small piece of surface with its own grid: that gives the grain of the material (uv0, in metres),
# the place in the map of the light (its size in metres) and its normals. A piece (Pz) is a list of patches; a room (Stanza) collects pieces.
import numpy as np, json, os, math
PI = math.pi; QUI = os.path.dirname(os.path.abspath(__file__)); RADICE = os.path.abspath(QUI + '/../../..')
def srgb(h): c = np.array([(h >> 16) & 255, (h >> 8) & 255, h & 255]) / 255.0; return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def T(x=0, y=0, z=0): m = np.eye(4); m[:3, 3] = (x, y, z); return m
def S(x, y=None, z=None): return np.diag([x, x if y is None else y, x if z is None else z, 1.0])
def RY(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s, 0], [0, 1, 0, 0], [-s, 0, c, 0], [0, 0, 0, 1.0]])
def RX(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0, 0], [0, c, -s, 0], [0, s, c, 0], [0, 0, 0, 1.0]])
def RZ(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0, 0], [s, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1.0]])
def TR(x, y, z, a=0, k=1): return T(x, y, z) @ RY(a) @ S(k)

class Patch:
    __slots__ = ('v', 'f', 'uv', 'c', 'mat', 'lu', 'n', 'gira', 'luce', 'nodo', 'visto', 'doppio')
    def __init__(s, v, f, uv, mat, c, lu): s.v = np.asarray(v, float); s.f = np.asarray(f, int); s.uv = np.asarray(uv, float); s.mat = mat; s.c = np.broadcast_to(np.asarray(c, float), (len(s.v), 3)).copy(); s.lu = np.asarray(lu, float); s.n = None; s.gira = False; s.luce = None; s.nodo = None
    def copia(s, M=None, tinta=None):
        q = Patch(s.v if M is None else s.v @ M[:3, :3].T + M[:3, 3], s.f, s.uv, s.mat, s.c if tinta is None else s.c * tinta, s.lu); q.luce = s.luce; q.nodo = s.nodo
        if M is not None:
            k = abs(np.linalg.det(M[:3, :3])) ** (1 / 3)
            if abs(k - 1) > 1e-3: q.uv = s.uv * k; q.lu = s.lu * k
            if np.linalg.det(M[:3, :3]) < 0: q.f = q.f[:, ::-1]
        return q
class Pz(list):
    def t(s, M, tinta=None): return Pz(p.copia(M, tinta) for p in s)
    def __add__(s, o): return Pz(list(s) + list(o))
    def mat(s, m):
        for p in s: p.mat = m
        return s
    def luce(s, l):
        for p in s: p.luce = l
        return s
    def nodo(s, n):
        for p in s: p.nodo = n
        return s
    def tinta(s, c):
        for p in s: p.c = np.broadcast_to(np.asarray(c, float), p.c.shape).copy()
        return s

def griglia(nu, nv, chiuso=False):
    i, j = np.meshgrid(np.arange(nv), np.arange(nu), indexing='ij'); a = (i * (nu + 1) + j).ravel(); return np.stack([a, a + 1, a + nu + 2, a + nu + 1], 1)
# a surface given by its points on a grid P[j][i] (nv+1 rows of nu+1); uv0 and light in metres along the grid
def pelle(P, mat, c=(1, 1, 1), uv=None, chiusa=False):
    P = np.asarray(P, float); nv, nu = P.shape[0] - 1, P.shape[1] - 1
    a = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=1), axis=2).mean(0))]); b = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=2).mean(1))])
    A, B = np.meshgrid(a, b); lu = np.stack([A.ravel(), B.ravel()], 1); return Pz([Patch(P.reshape(-1, 3), griglia(nu, nv), lu if uv is None else np.asarray(uv, float).reshape(-1, 2), mat, c, lu)])
def piano(o, a, b, mat, c=(1, 1, 1), n=1, m=1, uv0=None): # a rectangle from the corner o along the vectors a and b; its front is on the side of a x b
    o, a, b = (np.asarray(q, float) for q in (o, a, b)); i, j = np.linspace(0, 1, n + 1), np.linspace(0, 1, m + 1); P = o + a * i[None, :, None] + b * j[:, None, None]; p = pelle(P, mat, c)
    if uv0 is not None: p[0].uv = p[0].uv + np.asarray(uv0, float)
    return p
FACCE = {'X': ((1, 0, 1), (0, 0, -1), (0, 1, 0)), 'x': ((0, 0, 0), (0, 0, 1), (0, 1, 0)), 'Y': ((0, 1, 1), (1, 0, 0), (0, 0, -1)), 'y': ((0, 0, 0), (1, 0, 0), (0, 0, 1)), 'Z': ((0, 0, 1), (1, 0, 0), (0, 1, 0)), 'z': ((1, 0, 0), (-1, 0, 0), (0, 1, 0))}
def cubo(w, h, d, mat, c=(1, 1, 1), facce='XxYyZz', b=0): # a box standing on y = 0, centred in x and z; b: how much its edges are cut
    k = np.array([w, h, d], float); o0 = np.array([-w / 2, 0, -d / 2]); R = Pz()
    for q in facce:
        o, a, e = (np.array(x, float) for x in FACCE[q]); O = o0 + o * k; A = a * k; E = e * k
        if b: la, le = np.linalg.norm(A), np.linalg.norm(E); O = O + A / la * b + E / le * b; A = A * (1 - 2 * b / la); E = E * (1 - 2 * b / le)
        R += piano(O, A, E, mat, c)
    if b:
        x, y, z = w / 2, h, d / 2; L = []
        for sy in (0, 1):
            for sz in (-1, 1): Y, q = (0, b) if not sy else (h, h - b); L.append(([-x + b, Y, sz * (z - b)], [x - b, Y, sz * (z - b)], [x - b, q, sz * z], [-x + b, q, sz * z], (0, 2 * sy - 1, sz)))
            for sx in (-1, 1): Y, q = (0, b) if not sy else (h, h - b); L.append(([sx * (x - b), Y, -z + b], [sx * (x - b), Y, z - b], [sx * x, q, z - b], [sx * x, q, -z + b], (sx, 2 * sy - 1, 0)))
        for sx in (-1, 1):
            for sz in (-1, 1): L.append(([sx * (x - b), b, sz * z], [sx * (x - b), h - b, sz * z], [sx * x, h - b, sz * (z - b)], [sx * x, b, sz * (z - b)], (sx, 0, sz)))
        for p0, p1, p2, p3, n in L:
            P = np.array([[p0, p1], [p3, p2]], float); g = np.cross(P[0, 1] - P[0, 0], P[1, 0] - P[0, 0]); R += pelle(P if np.dot(g, n) > 0 else P[:, ::-1], mat, c)
    return R
def spezza(pr, ang=33): # where a profile turns sharply it is cut: each part gets its own normals
    pr = [np.array(p, float) for p in pr]; o = [[pr[0]]]
    for i in range(1, len(pr)):
        o[-1].append(pr[i])
        if i < len(pr) - 1:
            a, b = pr[i] - pr[i - 1], pr[i + 1] - pr[i]; c = np.dot(a, b) / max(1e-9, np.linalg.norm(a) * np.linalg.norm(b))
            if math.degrees(math.acos(max(-1, min(1, c)))) > ang: o.append([pr[i]])
    return [np.array(q) for q in o if len(q) > 1]
DET = [1.0]
class grosso: # with grosso(.6): round things have fewer sides (for what is far, or repeated many times)
    def __init__(s, k): s.k = k
    def __enter__(s): s.o = DET[0]; DET[0] = s.o * s.k
    def __exit__(s, *a): DET[0] = s.o
def tornio(pr, n, mat, c=(1, 1, 1), ang=33, da=0, a=2 * PI): # turned on the lathe: profile [(radius, height)] from the bottom up, outside
    n = max(4, round(n * DET[0])); R = Pz(); t = np.linspace(da, da + a, n + 1)
    for q in spezza(pr, ang): r, y = q[:, 0], q[:, 1]; P = np.stack([r[:, None] * np.sin(t)[None], np.repeat(y[:, None], n + 1, 1), r[:, None] * np.cos(t)[None]], 2); R += pelle(P, mat, c)
    return R
def disco(r, n, mat, c=(1, 1, 1), y=0, su=True): t = np.linspace(0, 2 * PI, n + 1); P = np.stack([np.stack([np.sin(t) * r * k, np.full(n + 1, y), np.cos(t) * r * k], 1) for k in ((1, 0.001) if su else (0.001, 1))]); return pelle(P, mat, c, uv=P[:, :, [0, 2]])
def sfera(r, n, m, mat, c=(1, 1, 1), sy=1): t = np.linspace(-PI / 2, PI / 2, m + 1); return tornio([(max(1e-4, r * math.cos(k)), r * sy * math.sin(k)) for k in t], n, mat, c, 180)
def tubo(pt, r, n, mat, c=(1, 1, 1), tappi=True): # a round bar along a line of points; r: one radius or one for each point
    n = max(3, round(n * DET[0])); pt = np.asarray(pt, float); r = np.broadcast_to(np.asarray(r, float), (len(pt),)); k_ = np.unique(np.round(np.linspace(0, len(pt) - 1, max(2, 1 + round((len(pt) - 1) * min(1, DET[0] * 1.15))))).astype(int)); pt, r = pt[k_], r[k_]; m = len(pt); d = np.gradient(pt, axis=0); d /= np.maximum(1e-9, np.linalg.norm(d, axis=1))[:, None]; up = np.array([0, 1, 0.0]) if abs(d[0][1]) < .9 else np.array([1.0, 0, 0]); N = np.cross(d[0], up); N /= np.linalg.norm(N); P = []; t = np.linspace(0, 2 * PI, n + 1)
    for i in range(m):
        N = N - d[i] * np.dot(N, d[i]); N /= max(1e-9, np.linalg.norm(N)); B = np.cross(d[i], N); P.append(pt[i] + r[i] * (np.cos(t)[:, None] * N + np.sin(t)[:, None] * B))
    R = pelle(np.array(P), mat, c)
    if tappi:
        for i, s in ((0, -1), (m - 1, 1)):
            if r[i] > 1e-3: q = P[i] if s < 0 else P[i][::-1]; R += pelle(np.array([np.repeat(pt[i][None], n + 1, 0) * .999 + q * .001, q]) if s < 0 else np.array([np.repeat(pt[i][None], n + 1, 0) * .999 + q * .001, q]), mat, c)
    return R
def cornice(pr, via, mat, c=(1, 1, 1), chiusa=False, ang=33): # a moulding: the profile [(outwards, up)] runs along a line on the ground [(x, z)] or [(x, y, z)]; outwards is on its left
    v = [np.array(p if len(p) == 3 else (p[0], 0, p[1]), float) for p in via]; n = len(v); R = Pz(); fr = []
    for i in range(n):
        a = v[i] - v[i - 1] if i or chiusa else v[1] - v[0]; b = (v[(i + 1) % n] - v[i]) if i < n - 1 or chiusa else a; a, b = a / np.linalg.norm(a), b / np.linalg.norm(b); na, nb = np.array([a[2], 0, -a[0]]), np.array([b[2], 0, -b[0]]); m = na + nb; k = np.dot(m, m); fr.append((v[i], 2 * m / k if k > 1e-6 else na))
    if chiusa: fr.append(fr[0])
    for q in spezza(pr, ang):
        for (p0, m0), (p1, m1) in zip(fr[:-1], fr[1:]): P = np.array([[p0 + m0 * x + np.array([0, y, 0]) for x, y in q], [p1 + m1 * x + np.array([0, y, 0]) for x, y in q]]); R += pelle(np.swapaxes(P, 0, 1)[:, ::-1], mat, c)
    return R
def poligono(pt, mat, c=(1, 1, 1), su=True): # a flat convex shape (fan), counted so that it faces up (points [(x, y, z)])
    pt = np.asarray(pt, float); m = pt.mean(0); v = np.vstack([m, pt]); n = len(pt); f = np.array([[0, 1 + i, 1 + (i + 1) % n] for i in range(n)]); e = np.cross(pt[1] - pt[0], pt[2] - pt[1]); a = pt[1] - pt[0]; a /= np.linalg.norm(a); b = np.cross(e / max(1e-9, np.linalg.norm(e)), a); lu = np.stack([(v - pt[0]) @ a, (v - pt[0]) @ b], 1); lu -= lu.min(0); return Pz([Patch(v, f, lu, mat, c, lu)])
def cornicetta(w, h, pr, mat, c=(1, 1, 1)): # the frame of a picture w x h in the plane z = 0, facing +z; profile [(from the edge outwards, height towards us)]
    a = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]; R = cornice([(x, y) for x, y in pr][::-1], [(p[0], -p[1]) for p in a[::-1]], mat, c, True); return R.t(RX(PI / 2))

# ---------- the road ----------
VIA = np.array(json.load(open(os.environ.get('VIA', QUI + '/via.json')))) if os.path.exists(os.environ.get('VIA', QUI + '/via.json')) else None
def via(s): # x, y, z, heading of the course at a metre
    i = min(len(VIA) - 2, max(0, int(s // 4))); k = s / 4 - i; a, b = VIA[i], VIA[i + 1]; return (-(a[1] + (b[1] - a[1]) * k), a[4] + (b[4] - a[4]) * k, a[2] + (b[2] - a[2]) * k - 60, a[3] + (b[3] - a[3]) * k)
def su(s, u, y=0): x, h, z, a = via(s); return np.array([x + math.cos(a) * u, h + y, z - math.sin(a) * u])
def nastro(s0, s1, us, mat, c=(1, 1, 1), passo=4, larga=None, uvu=None): # a ribbon that follows the road; us = [(u, height)] from left to right; uv0: across (metres, or 0..1 with larga), along (metres)
    ss = np.linspace(s0, s1, max(2, int(round((s1 - s0) / passo)) + 1)); P = np.array([[su(s, u, y) for u, y in us] for s in ss]); a = np.array(uvu if uvu is not None else [us[0][0] - u for u, _ in us]); uv = np.array([[(x / larga, s / larga * 2) if larga else (x, s) for x in a] for s in ss]); return pelle(P, mat, c, uv=uv)
def fianco(s0, s1, u, giu, mat, c=(1, 1, 1), y=0, passo=4): # the side of a ramp: from the edge of the road down to the height 'giu'
    ss = np.linspace(s0, s1, max(2, int(round((s1 - s0) / passo)) + 1)); A = np.array([su(s, u, y) for s in ss]); B = A.copy(); B[:, 1] = giu; P = np.array([B, A]); return pelle(P if u < 0 else P[:, ::-1], mat, c)
def tende_lungo(p, q, h, onda, mat, c=(1, 1, 1), amp=.6): # cloth that hangs in folds from the line p-q (its front on the left of p-q), h metres down
    p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p); n = int(L / onda * 6); d = (q - p) / L; o = np.array([d[2], 0, -d[0]]); P = [[p + d * L * i / n + o * (amp * t ** .7 * (1 + math.sin(i / 6 * 2 * PI) + .35 * math.sin(i * .37))) - np.array([0, h * t, 0]) for i in range(n + 1)] for t in (1, .55, .15, 0)]; return pelle(np.array(P)[:, ::-1], mat, c)

def lastra(x0, x1, z0, z1, y, mat, c=(1, 1, 1), su_=True, passo=130, buchi=()): # a floor (or a ceiling, su_=False) in pieces, with rectangular holes (x0, x1, z0, z1)
    X = sorted({x0, x1, *[q for h in buchi for q in h[:2]], *np.linspace(x0, x1, max(2, math.ceil((x1 - x0) / passo) + 1))}); Z = sorted({z0, z1, *[q for h in buchi for q in h[2:]], *np.linspace(z0, z1, max(2, math.ceil((z1 - z0) / passo) + 1))}); R = Pz()
    for a, b in zip(X, X[1:]):
        for d, e in zip(Z, Z[1:]):
            if any(h[0] < (a + b) / 2 < h[1] and h[2] < (d + e) / 2 < h[3] for h in buchi): continue
            R += piano((a, y, e), (b - a, 0, 0), (0, 0, d - e), mat, c, uv0=(a, -e)) if su_ else piano((a, y, d), (b - a, 0, 0), (0, 0, e - d), mat, c, uv0=(a, d))
    return R
# ---------- a room ----------
# tile: how many metres of the game one picture covers (x, y); rif: how much it shines (reflection seen from above, how blurred 0..1); metals take the colour of the vertices
MAT = { 'legno': ((20, 10), (.05, .35)), 'legno_c': ((20, 10), (.05, .4)), 'parquet': ((24, 24), (.05, .22)), 'scacchi': ((32, 32), (.06, .06)), 'marmo': ((56, 56), (.05, .12)), 'tappeto': ((1, 1), None), 'tappeto_b': ((1, 1), None), 'damasco': ((16, 16), None), 'lino': ((8, 8), None), 'pietra': ((24, 24), None),
        'lastre': ((40, 40), (.05, .45)), 'piastrelle': ((12, 12), (.05, .15)), 'maiolica': ((14, 14), (.05, .2)), 'tagliere': ((20, 20), (.04, .5)), 'assi': ((30, 30), None), 'intonaco': ((40, 40), None), 'velluto': ((8, 8), None), 'libri': ((16, 24), None),
        'liscio': (None, (.05, .2)), 'opaco': (None, None), 'metallo': (None, (1, .18)), 'acciaio': (None, (1, .46)), 'vetro': (None, (.05, .02)), 'specchio': (None, (1, .03)), 'bagnate': ((40, 40), (.30, .14)), 'quadri': ((1, 1), None) }
ALTRE = {'bagnate': 'lastre', 'tappeto_b': 'tappeto'} # the same picture, another shine: the flagstones after the rain; the same carpet with its red and its blue exchanged
class Stanza:
    def __init__(s, nome, d=3.5, lato=2048): s.nome = nome; s.pezzi = Pz(); s.luci = []; s.d = d; s.lato = lato; s.nodi = {}; s.sonde = []; s.pano = []; s.viste = []; s.k = 1.0; s.ambiente = (0, 0, 0); s.rip = {}; s.forza = 1.0 # forza: how strong the lamps of the room are, all together
    def add(s, p, *M):
        for m in M or (None,): s.pezzi += p.t(m) if m is not None else p
        return s
    def ripeti(s, n, p, *M): # the same thing in many places: it is drawn once, every copy keeps its own light
        if n not in s.rip: s.rip[n] = (Pz(q.copia() for q in p), [])
        s.rip[n][1].extend(M); return s
    def nodo(s, n, p, perno, M=None): # a part that moves: p is drawn around its hinge, which stands at 'perno' (a matrix or a point)
        B = perno if np.ndim(perno) == 2 else T(*perno); s.nodi[n] = B; s.pezzi += p.t(B if M is None else B @ M).nodo(n); return s
    def luce(s, tipo, pos, col, W, r=.5, g='w', dir=None, w=None, h=None, spot=None): s.luci.append(dict(tipo=tipo, pos=np.asarray(pos, float), col=np.asarray(srgb(col) if isinstance(col, int) else col, float), W=W, r=r, g=g, dir=dir, w=w, h=h, spot=spot)); return s
CALDO = 0xffb066; FIAMMA = 0xffa24e; LUNA = (1, 1, 1)
E_ = lambda c, k=1.0, g='w': ('e', tuple(np.asarray(srgb(c) if isinstance(c, int) else c, float) * k), g) # the light of a patch that shines by itself
