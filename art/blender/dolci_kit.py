# The tools of the sweets course: the patches of the villa's kit (villa/kit.py) dressed with the sixteen pastry materials (art/dolci_materie.py). Every point carries
# its place on the material (uv), its tint darkened by the shade worked out by Cycles, and four numbers: material, how soft (light passes through), how much
# it shines by itself (or is already lit), how much the colour of each copy changes it. All shapes end up in one file, game/modelli/dolci.bin (read by game/dolci_materie.js).
import sys, os, math, json, struct, numpy as np
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, QUI + '/villa'); from kit import *
MATERIE = 'biscotto panpepato cialda spugna glassa cioccolato zucchero caramella panna zuccherini briciole prato corteccia fragola torrone bosco'.split()
PASSO = dict(biscotto=3.2, panpepato=3.4, cialda=2.6, spugna=3.0, glassa=5.0, cioccolato=5.0, zucchero=1.5, caramella=2.2, panna=3.6, zuccherini=2.4, briciole=3.4, prato=3.0, corteccia=3.2, fragola=2.6, torrone=3.2, bosco=5.0)
MEDIO = dict(biscotto=(.55, .29, .08), panpepato=(.26, .075, .016), cialda=(.45, .24, .07), spugna=(.60, .42, .14), glassa=(.92, .90, .85), cioccolato=(.21, .07, .022), zucchero=(.66, .65, .62), caramella=(.88, .87, .85), panna=(.92, .85, .75), zuccherini=(.68, .62, .6), briciole=(.11, .045, .018), prato=(.095, .21, .042), corteccia=(.19, .067, .02), fragola=(.63, .015, .032), torrone=(.68, .56, .36), bosco=(.115, .063, .015))
h_ = lambda q: tuple(srgb(int(q[1:], 16))); BIANCO = (1, 1, 1)
RAPA, LAMPO, MENTA, LIMONE, LILLA, ROSA, PANNA_, ARAN, CIELO = (h_(q) for q in ('#c4122f', '#e0486f', '#8fd8b4', '#f7d25c', '#c3a4e0', '#f4a6bd', '#fff1da', '#f08a3e', '#8cc4e8'))
SCURO, LATTE = (.34, .30, .28), (1, 1, 1) # chocolate: the tint of the dark one, the milk one as it is
def dote(p, molle=0., luce=0., tinta=0.): # what a piece is like, besides its material
    for q in p: q.luce = (molle, luce, tinta)
    return p
def rm(P, f=1.0, seme=0): # soft noise between -1 and 1 for many points together
    Q = np.asarray(P, float) * f + 37.1 + seme * 17.3; I = np.floor(Q).astype(np.int64); F = Q - I; F = F * F * (3 - 2 * F); o = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1): h = (I[..., 0] + dx) * 374761393 + (I[..., 1] + dy) * 668265263 + (I[..., 2] + dz) * 2147483647; h = (h ^ (h >> 13)) * 1274126177; h = h ^ (h >> 16); o = o + ((h & 0xffff) / 32767.5 - 1) * (F[..., 0] if dx else 1 - F[..., 0]) * (F[..., 1] if dy else 1 - F[..., 1]) * (F[..., 2] if dz else 1 - F[..., 2])
    return o
def terne(P): # along a line: tangents and two axes that do not twist
    P = np.asarray(P, float); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); a = np.cross(t[0], (0, 0, 1.)); a = np.cross(t[0], (1., 0, 0)) if np.linalg.norm(a) < .2 else a; A = []
    for q in t: a = a - q * a.dot(q); a = a / np.linalg.norm(a); A.append(a)
    A = np.array(A); return P, t, A, np.cross(t, A)
def curva(P, n): # an easy line through a few points
    P = np.asarray(P, float); k = len(P); t = np.linspace(0, k - 1, n); i = np.minimum(t.astype(int), k - 2); f = (t - i)[:, None]; g = lambda j: P[np.clip(j, 0, k - 1)]; a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2); return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
lunga = lambda P: np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.asarray(P, float), axis=0), axis=1))])
def canna(P, r, strisce, giri, mat='caramella', n=3, tappi=True): # a candy cane: stripes [(colour, width)] that wind along the line, each with clean edges; giri: turns per metre
    P, t, A, B = terne(P); L = lunga(P); r = np.broadcast_to(r, len(P)); w = sum(q[1] for q in strisce); o = Pz(); a0 = 0
    for c, l in strisce: a = (a0 + np.linspace(0, 1, n + 1) * l) / w * 2 * PI; a0 += l; an = a[None, :] - L[:, None] * giri * 2 * PI; Q = P[:, None] + r[:, None, None] * (np.cos(an)[..., None] * A[:, None] + np.sin(an)[..., None] * B[:, None]); o += pelle(Q, mat, c)
    if tappi:
        for i, s in ((0, -1), (-1, 1)): q = np.linspace(0, 2 * PI, 13); R_ = [P[i] + t[i] * s * r[i] * .5 * math.sin(k * PI / 2) + r[i] * max(.002, math.cos(k * PI / 2)) * (np.cos(q)[:, None] * A[i] + s * np.sin(q)[:, None] * B[i]) for k in (0, .35, .7, 1)]; o += pelle(np.array(R_), mat, strisce[1 if len(strisce) > 1 else 0][0])
    return o
def spinta(P, R, sez, n, mat, c=BIANCO, chiudi=True): # any section pushed along a line: sez(angle, 0..1) = how far from its middle; R: radius along the way
    P, t, A, B = terne(P); m = len(P); k = np.linspace(0, 1, m); R = np.broadcast_to(R, m); a = np.linspace(0, 2 * PI, n + 1); q = R[:, None] * sez(a[None, :], k[:, None]); Q = P[:, None] + q[..., None] * (np.cos(a)[None, :, None] * A[:, None] + np.sin(a)[None, :, None] * B[:, None]); o = pelle(Q, mat, c)
    if chiudi: o += pelle(np.stack([Q[-1], np.broadcast_to(P[-1] + t[-1] * R[-1] * .6, Q[-1].shape)]), mat, c)
    return o
def ciuffo(r=1., h=1.3, giri=2.6, punte=8, mat='panna', c=BIANCO, n=34, lati=24): # cream out of a star nozzle: a coil that climbs and narrows to a tip
    t = np.linspace(0, 1, n); g = t * giri * 2 * PI; q = r * .62 * (1 - t) ** .72; P = np.stack([q * np.cos(g), h * (.16 + .84 * t ** 1.15), q * np.sin(g)], 1); R = r * .40 * (1 - t) ** .62 + .02 * r
    return spinta(P, R, lambda a, k: 1 + .20 * np.cos(punte * a + k * 9) * (1 - .5 * k), lati, mat, c) + tornio([(r * .93, 0), (r * .98, h * .10), (r * .70, h * .26)], 20, mat, c)
def tonda(r, n, m, mat, c=BIANCO, onda=0., f=1., seme=0, sy=1., giu=None): # a ball with bumps
    t = np.linspace(0, 2 * PI, n + 1); p = np.linspace(-PI / 2 if giu is None else giu, PI / 2, m + 1); D = np.stack([np.sin(t)[None] * np.cos(p)[:, None], np.broadcast_to(np.sin(p)[:, None], (m + 1, n + 1)), np.cos(t)[None] * np.cos(p)[:, None]], -1); k = 1 + onda * rm(D, f, seme); k[:, -1] = k[:, 0]; k[-1] = k[-1].mean(); k[0] = k[0].mean() if giu is None else k[0]; return pelle(D * k[..., None] * np.array([r, r * sy, r]), mat, c)
def sagoma(pt, sp, mat, c=BIANCO, b=.10, su=True): # a convex biscuit cut out of the dough: outline [(x, y)] counterclockwise, thickness (it lies in the plane z = 0, facing +z), rounded edges
    P = np.array(pt, float); m = P.mean(0); d = P - m; R_ = []; pr = [(0, sp), (.80, sp), (1 - .6 * b, sp * .985), (1 - .18 * b, sp * .84), (1, sp * .5), (1 - .18 * b, sp * .16), (1 - .6 * b, 0)]
    for k, z in pr: q = m + d * (k if k > 1e-6 else 1e-3); R_.append(np.concatenate([np.stack([q[:, 0], q[:, 1], np.full(len(q), z)], 1), [[q[0, 0], q[0, 1], z]]]))
    R_ = np.array(R_)[:, ::-1]; return pelle(R_, mat, c, uv=R_[..., :2])
cerchio_ = lambda r, n=22, x=0, y=0, sy=1.: [(x + r * math.cos(a), y + r * sy * math.sin(a)) for a in np.arange(n) / n * 2 * PI]
def capsula(x0, y0, x1, y1, r0, r1, n=9): # outline of a limb
    a = math.atan2(y1 - y0, x1 - x0); return [(x1 + r1 * math.cos(a + k), y1 + r1 * math.sin(a + k)) for k in np.linspace(-PI / 2, PI / 2, n)] + [(x0 + r0 * math.cos(a + k), y0 + r0 * math.sin(a + k)) for k in np.linspace(PI / 2, 3 * PI / 2, n)]
filo = lambda P, r, c=BIANCO, mat='glassa', n=6: tubo([tuple(q) for q in P], r, n, mat, c) # a thread of icing

# ================= from patches to one shape =================
def unisci(pz):
    V, F, U, C, M, o = [], [], [], [], [], 0
    for q in pz: f = q.f if q.f.shape[1] == 3 else np.concatenate([q.f[:, [0, 1, 2]], q.f[:, [0, 2, 3]]]); V.append(q.v); F.append(f + o); U.append(q.uv / PASSO[q.mat]); C.append(q.c); l = q.luce or (0, 0, 0); M.append(np.tile([MATERIE.index(q.mat), *l], (len(q.v), 1))); o += len(q.v)
    V, F, U, C, M = map(np.concatenate, (V, F, U, C, M)); a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; g = np.cross(b - a, c - a); ok = np.linalg.norm(g, axis=1) > 1e-7; F = F[ok]; return V, F, U, C, M.astype(float)
def normali(V, F, pz): # smooth inside a patch, and across the seam where two patches meet almost flat
    g = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); n = np.zeros_like(V)
    for k in range(3): np.add.at(n, F[:, k], g)
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9); q = np.round(V * 400).astype(np.int64); _, i = np.unique(q, axis=0, return_inverse=True); i = i.reshape(-1); s = np.zeros((i.max() + 1, 3)); np.add.at(s, i, n); s /= np.maximum(np.linalg.norm(s, axis=1, keepdims=True), 1e-9); m = s[i]; return np.where(((m * n).sum(1) > .80)[:, None], m, n)
