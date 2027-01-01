"""Le persone della villa (pista 102, game/persone.js): il conte, il maggiordomo, la cuoca, la diva, il mago, il capitano, la pittrice, l'investigatore. Disegno nostro.
Ognuna e' scolpita a strati (pelle, camicia, giacca, sciarpa...): ogni strato e' una distanza, il colore lo da' lo strato piu' in fuori. Misure vere in metri, piedi a y = 0, guarda verso +z;
la sua sinistra e' x > 0. La testa ha misure sue: 1 = mezza larghezza di una testa (HS metri).
blender --background --python persone.py -- cartella nome [prova] [teste] [campioni=32]
Scrive <nome>.npz (forma, pesi delle ossa), <nome>_c.npy e <nome>_n.npy (colore; pendenze e lucido) e <nome>_ritratto.png"""
import bpy, os, sys, math, json, time, numpy as np
from mathutils import Vector
ARG = sys.argv[sys.argv.index('--') + 1:]; OUT, CHI = ARG[0], ARG[1]; PROVA, TESTE = 'prova' in ARG, 'teste' in ARG; CAMP = next((int(a[9:]) for a in ARG if a.startswith('campioni=')), 32); t0 = time.time(); f4 = np.float32; TAU, pi = math.tau, math.pi
dice = lambda *a: print('RISULTATO', *a, '%.0f s' % (time.time() - t0), flush=True); A3 = lambda *q: np.array(q, float); vN = lambda V: V / np.maximum(np.linalg.norm(V, axis=-1, keepdims=True), 1e-9)
def sm(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
esa = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]); al = lambda c: np.where(c <= .04045, c / 12.92, ((np.maximum(c, 0) + .055) / 1.055) ** 2.4); srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055); L_ = lambda h: al(esa(h)) if isinstance(h, str) else np.asarray(h, float)
mx = lambda a, h, m: a + (L_(h) - a) * np.clip(m, 0, 1)[..., None]; tinta = lambda h, n: np.repeat(L_(h)[None], n, 0)
# ================= GLI ATTREZZI: distanze =================
def ell_(X, Y, Z, c, r): x, y, z = X - c[0], Y - c[1], Z - c[2]; a = np.sqrt((x / r[0]) ** 2 + (y / r[1]) ** 2 + (z / r[2]) ** 2); b = np.sqrt((x / r[0] ** 2) ** 2 + (y / r[1] ** 2) ** 2 + (z / r[2] ** 2) ** 2); return a * (a - 1) / np.maximum(b, 1e-6)
def ellr(X, Y, Z, c, E, r): x, y, z = X - c[0], Y - c[1], Z - c[2]; return ell_(*[x * e[0] + y * e[1] + z * e[2] for e in E], (0, 0, 0), r)
def cap_(X, Y, Z, a, b, r0, r1): a, b = A3(*a), A3(*b); d = b - a; t = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1] + (Z - a[2]) * d[2]) / max(d @ d, 1e-12), 0, 1); return np.sqrt((X - a[0] - t * d[0]) ** 2 + (Y - a[1] - t * d[1]) ** 2 + (Z - a[2] - t * d[2]) ** 2) - (r0 + (r1 - r0) * t)
def fus(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def tag(a, b, k): return -fus(-a, -b, k)
def catena(X, Y, Z, P, r, k=.0): # una fila di capsule, morbida se k > 0
    d = None
    for i in range(len(P) - 1): c = cap_(X, Y, Z, P[i], P[i + 1], r[i], r[i + 1]); d = c if d is None else (fus(d, c, k) if k else np.minimum(d, c))
    return d
def curva(P, n): # passa per tutti i punti
    P = np.asarray(P, float); d = np.concatenate([[0], np.sqrt(np.linalg.norm(np.diff(P, axis=0), axis=1)).cumsum()]); Q = np.concatenate([[2 * P[0] - P[1]], P, [2 * P[-1] - P[-2]]]); t = np.linspace(0, d[-1], n); k = np.clip(np.searchsorted(d, t, 'right') - 1, 0, len(P) - 2); u = ((t - d[k]) / (d[k + 1] - d[k]))[:, None]; a, b, c, e = Q[k], Q[k + 1], Q[k + 2], Q[k + 3]; return .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - e) * u ** 2 + (3 * b - a - 3 * c + e) * u ** 3)
def filo(X, Y, Z, P, r, n=14, k=0.): Q = curva(P, n); t = np.linspace(0, 1, len(P)); return catena(X, Y, Z, Q, np.interp(np.linspace(0, 1, n), t, np.broadcast_to(r, (len(P),))), k) # una linea morbida
def toro(X, Y, Z, c, n, R, r): n = vN(A3(*n)); x, y, z = X - c[0], Y - c[1], Z - c[2]; h = x * n[0] + y * n[1] + z * n[2]; return np.sqrt((np.sqrt(np.maximum(x * x + y * y + z * z - h * h, 0)) - R) ** 2 + h * h) - r
def tornio(X, Y, Z, c, n, prof, k=.9): # prof = [(altezza lungo n, raggio)...]
    n = vN(A3(*n)); x, y, z = X - c[0], Y - c[1], Z - c[2]; h = x * n[0] + y * n[1] + z * n[2]; ro = np.sqrt(np.maximum(x * x + y * y + z * z - h * h, 0)); a, b = np.array(prof, float).T; d = (ro - np.interp(h, a, b)) * k; return np.maximum(d, np.maximum(a[0] - h, h - a[-1]))
def linea(xs, ys, n=90): P = curva(np.c_[np.asarray(xs, float), ys, np.zeros(len(xs))], n); o = np.argsort(P[:, 0]); a, b = P[o, 0], P[o, 1]; return lambda v: np.interp(v, a, b).astype(f4)
def cresta(q): q = q - np.floor(q); return (.5 + .5 * np.cos(TAU * q)) ** 2 # una piega tonda in cima e stretta in fondo
onda = lambda q: .5 + .5 * np.cos(TAU * q)
def lungo(X, Y, Z, a, b): a, b = A3(*a), A3(*b); d = b - a; return ((X - a[0]) * d[0] + (Y - a[1]) * d[1] + (Z - a[2]) * d[2]) / (d @ d)
def rot(yaw=0., pit=0., rol=0.): cy, sy, cp, sp, cr, sr = math.cos(yaw), math.sin(yaw), math.cos(pit), math.sin(pit), math.cos(rol), math.sin(rol); return np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]]) @ np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]]) # yaw: verso la sua sinistra; pit: in giu'; rol: verso la sua destra
def rete_(f, lo, hi, h): # la superficie dove f = 0: un punto per casella
    lo, hi = A3(*lo), A3(*hi); B = 8; nb = np.ceil((np.ceil((hi - lo) / h) + 1) / B).astype(int); n = nb * B; ax = [(lo[i] + h * (B * np.arange(nb[i]) + (B - 1) / 2)).astype(f4) for i in range(3)]; C = f(*np.meshgrid(*ax, indexing='ij')).astype(f4); F = np.repeat(np.repeat(np.repeat(C, B, 0), B, 1), B, 2)
    Q = np.argwhere(np.abs(C) < h * B * .87 * 1.9 + .004); o = np.stack(np.meshgrid(*[np.arange(B)] * 3, indexing='ij'), -1).reshape(-1, 3) # prima a blocchi, poi solo dove passa la pelle
    for i in range(0, len(Q), 1500): J = (Q[i:i + 1500, None] * B + o[None]).reshape(-1, 3); F[tuple(J.T)] = f(*[(lo[j] + h * J[:, j]).astype(f4) for j in range(3)])
    m = n - 1; idx = lambda J: (J[:, 0] * m[1] + J[:, 1]) * m[2] + J[:, 2]; S, K = np.zeros((m.prod(), 3)), np.zeros(m.prod()); ed = []
    for a in range(3):
        G = np.moveaxis(F, a, 0); u, v = G[:-1], G[1:]; M = (u < 0) != (v < 0); t = u / np.where(M, u - v, 1); I = np.argwhere(np.moveaxis(M, 0, a)); q = tuple(I.T); p = I.astype(float); p[:, a] += np.moveaxis(t, 0, a)[q]; b, c = (a + 1) % 3, (a + 2) % 3; L, ok = [], np.ones(len(I), bool)
        for db, dc in ((1, 1), (0, 1), (0, 0), (1, 0)): J = I.copy(); J[:, b] -= db; J[:, c] -= dc; g = (J >= 0).all(1) & (J < m).all(1); k = idx(J); np.add.at(S, k[g], p[g]); np.add.at(K, k[g], 1); L.append(k); ok &= g
        ed.append((np.stack(L, 1)[ok], np.moveaxis(u < 0, 0, a)[q][ok]))
    V = np.flatnonzero(K); ID = np.full(len(K), -1); ID[V] = np.arange(len(V)); P = lo + h * S[V] / K[V][:, None]; Q = np.concatenate([np.where(d[:, None], q, q[:, ::-1]) for q, d in ed]); return P, ID[Q]
def fr(P, k): # rumore morbido nello spazio, 0..1
    p = P * k; i = np.floor(p).astype(int); f = p - i; f = f * f * (3 - 2 * f); s = 0.
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): s = s + (np.sin((i[:, 0] + a) * 127.1 + (i[:, 1] + b) * 311.7 + (i[:, 2] + c) * 74.7) * 43758.5453 % 1) * (f[:, 0] if a else 1 - f[:, 0]) * (f[:, 1] if b else 1 - f[:, 1]) * (f[:, 2] if c else 1 - f[:, 2])
    return s
class Parte: # un pezzo della persona: strati = {nome: (distanza, colore, lucido, rilievo)}; colore = '#...' oppure f(P) -> n x 3; lucido 0-1 (oltre .95 = metallo); rilievo f(P) -> metri
    def __init__(s, nome, L, lo, hi, passo, tri=0, peso=1., osso=None): s.nome, s.L, s.lo, s.hi, s.passo, s.tri, s.peso, s.osso = nome, L, lo, hi, passo, tri, peso, osso
    def f(s, X, Y, Z): return np.minimum.reduce([q[0](X, Y, Z) for q in s.L.values()])
    def chi(s, P): return np.argmin(np.stack([q[0](*P.T.astype(f4)) for q in s.L.values()]), 0)
    def c(s, P): # colore e lucido
        k = s.chi(P); C, G = np.zeros((len(P), 3)), np.zeros(len(P))
        for i, q in enumerate(s.L.values()):
            m = k == i
            if m.any(): p = P[m]; C[m] = tinta(q[1], len(p)) if isinstance(q[1], str) else q[1](p); G[m] = q[2](p) if callable(q[2]) else q[2]
        return C, G
    def r(s, P): # il rilievo fine, in metri
        if not any(len(q) > 3 and q[3] for q in s.L.values()): return np.zeros(len(P))
        k = s.chi(P); R = np.zeros(len(P))
        for i, q in enumerate(s.L.values()):
            m = k == i
            if len(q) > 3 and q[3] and m.any(): R[m] = q[3](P[m])
        return R
# ================= LE STOFFE =================
def panno(h, k=.10, passo=.0022): return lambda P: tinta(h, len(P)) * (1 - k / 2 + k * fr(P, 60.) + .10 * (fr(P, 420.) - .5))[:, None]
def velluto(h): return lambda P: tinta(h, len(P)) * (.80 + .40 * fr(P + 3, 26.))[:, None]
trama = lambda P: .0004 * np.sin(P[:, 0] * TAU / .006) * np.sin((P[:, 1] + .3 * P[:, 2]) * TAU / .006)
def righe(h, h2, passo=.022, w=.10, asse=0): return lambda P: mx(panno(h)(P), h2, (np.abs((P[:, asse] / passo) % 1 - .5) < w / 2) * .8)
# ================= LA TESTA =================
HS = .125
class Testa:
    BASE = dict(fossa=.42, w=1., alt=1., jaw=1., chin=1., lu=0., cz=0., gu=1., fronte=1., naso=.0, nw=1., ponte=1., ny=0., ali=1., ore=1., E=(.365, .05, .535), ER=.300, EA=54, U=30, D=23, tilt=3., yE=.14, lid=.028, iris=('#2a1a10', '#6b4526', '#b98a58'), ir=.47, pu=.21, sguardo=(0., 0.),
        pelle='#eebd9d', rosa='#e8846a', gote=.45, ombra=None, ciglia=('#1b1210', .030, .0), W=.33, ym=-.64, sor=.10, sto=0., labbra='#c9786a', labk=.55, su=.045, giu=.055, aperta=None, rughe=0., naso_rosso=.25, lentig=0., barba=0., chiusi=False)
    def __init__(s, C, yaw=0., pit=0., rol=0., hs=HS, **q): s.q = {**s.BASE, **q}; s.C, s.R, s.k = A3(*C), rot(yaw, pit, rol), hs; s.__dict__.update({k: v for k, v in s.q.items() if k != 'pelle'}); s.pre()
    def L(s, X, Y, Z): x, y, z = X - s.C[0], Y - s.C[1], Z - s.C[2]; R = s.R; return [(x * R[0, i] + y * R[1, i] + z * R[2, i]) / s.k for i in range(3)]
    def via(s, p): return s.C + s.k * (s.R @ A3(*p)) # dalla testa al mondo
    def st(s, f): return lambda X, Y, Z: s.k * (lambda q: f(q[0], np.abs(q[0]), q[1], q[2]))(s.L(X, Y, Z)) # uno strato scritto nelle misure della testa: f(X, |X|, y, z)
    def base(s, x, y, z): # cranio, viso, mascella, mento, guance, fronte
        w, lu = s.w, s.lu; d = ell_(x, y, z, (0, .30, -.10), (.92 * w, .90 * s.alt, 1.02)); d = fus(d, ell_(x, y, z, (0, -.28 - lu * .4, .16), (.77 * w, .92 + lu * .4, .78)), .22); d = fus(d, cap_(x, y, z, (.43 * s.jaw, -.60 - lu * .6, .06), (.10, -1.0 - lu, .50 + s.cz * .6), .31, .23 * s.chin), .20); d = fus(d, ell_(x, y, z, (0, -1.03 - lu, .58 + s.cz), (.22 * s.chin, .17, .17)), .14)
        d = fus(d, ell_(x, y, z, (.45 * w, -.28, .54), (.30 * s.gu, .27 * s.gu, .25 * s.gu)), .18); return fus(d, cap_(x, y, z, (.12, .34, .83), (.60 * w, .29, .56), .12 * s.fronte, .09 * s.fronte), .12)
    def davanti(s, x, y): # dove sta la pelle, guardando da davanti
        a, b = 0., 1.6
        for _ in range(34): m = (a + b) / 2; a, b = (m, b) if float(s.base(np.array([abs(x)]), np.array([y]), np.array([m]))[0]) < 0 else (a, m)
        return a
    def pre(s): # la linea della bocca, una volta sola
        t = np.linspace(-1, 1, 11); s.bx = t * s.W; s.by = s.ym + s.sor * np.abs(t) ** 1.8 + s.sto * .05 * t; s.bz = np.array([s.davanti(x, y) for x, y in zip(s.bx, s.by)]); s.lab = [(s.bx, s.by + .030 - .010 * np.exp(-(t / .18) ** 2), s.bz - .006, s.su * (1 - .75 * np.abs(t) ** 2.2)), (s.bx, s.by - .040, s.bz - .012, s.giu * (1 - .80 * np.abs(t) ** 2.0))]
    def occhio(s, X, y, z): # distanza dal centro dell'occhio, angoli, e quanto si e' dentro l'apertura delle palpebre
        x = np.abs(X); dx, dy, dz = x - s.E[0], y - s.E[1], z - s.E[2]; r = np.sqrt(dx * dx + dy * dy + dz * dz) + 1e-9; c, n = math.cos(s.yE), math.sin(s.yE); a = np.arctan2(dx * c - dz * n, dx * n + dz * c); e = np.arcsin(np.clip(dy / r, -1, 1)); A = math.radians(s.EA); t = np.clip(a / A, -1, 1); ar = np.sqrt(1 - t * t); ti = math.radians(s.tilt) * a / .5; up = math.radians(s.U) * ar ** .80 * (1 + .10 * t) + ti; lo = -math.radians(s.D) * ar ** .95 + ti; return r, a, e, np.minimum(np.minimum(up - e, e - lo), (A - np.abs(a)) * .8) * s.ER, up, lo
    def viso(s, X, x, y, z):
        d = s.base(x, y, z); E = s.E; R = s.ER; d = tag(d, -ell_(x, y, z, (E[0], E[1] + .02, E[2] + s.fossa), (.27, .21, .24)), .16); n, w = s.naso, s.nw; yn = s.ny
        d = fus(d, cap_(x, y, z, (0, .24, .84), (0, -.22 + yn, 1.04 + n), .080 * s.ponte, .098 * w), .13); d = fus(d, ell_(x, y, z, (0, -.29 + yn, 1.08 + n), (.135 * w, .120 * w, .130 * w)), .07); d = fus(d, ell_(x, y, z, (.125 * w, -.335 + yn, .97 + n * .6), (.085 * s.ali, .075 * s.ali, .100)), .05); d = tag(d, -ell_(x, y, z, (.066 * w, -.405 + yn, 1.03 + n * .8), (.034, .034, .050)), .025)
        r, a, e, o, up, lo = s.occhio(X, y, z); pal = tag(r - (R + s.lid), o, .010); d = fus(d, pal, .05); d = np.maximum(d, -np.maximum(-o, r - (R + .30)))
        for bx, by, bz, ra in s.lab: d = fus(d, catena(X, y, z, np.c_[bx, by, bz], ra), .045)
        d = tag(d, -catena(X, y, z, np.c_[s.bx, s.by, s.bz + .030], np.full(11, .010)), .022)
        if s.rughe: d = tag(d, -filo(x, y, z, [(.17 * w, -.34, .96), (.30, -.50, .90), (s.W + .07, -.66, .78)], [.006, .012, .004], 8), .05 * s.rughe)
        if s.aperta: d = tag(d, -s.cavo(X, y, z), .02)
        h = s.ore; eo = ((.80, 0, .60), (-.10, .985, .135), (-.59, -.168, .79)); o1 = fus(ellr(x, y, z, (.935 * w, .02, -.12), eo, (.075, .27 * h, .165 * h)), ellr(x, y, z, (.90 * w, -.21 * h, -.06), eo, (.065, .10 * h, .085 * h)), .06); o1 = tag(o1, -ellr(x, y, z, (.990 * w, .05, -.065), eo, (.072, .190 * h, .100 * h)), .030); return fus(d, o1, .07)
    def cavo(s, X, y, z): # la bocca aperta in un sorriso: sopra la linea delle labbra, sotto un arco
        t = np.clip(np.abs(X) / (s.W * .92), 0, 1); su = s.ym + s.sor * t ** 1.8 - .004; giu = su - s.aperta * np.sqrt(np.maximum(1 - t ** 2.2, 0)) - .0; return np.maximum(np.maximum(np.maximum(y - su, giu - y), .62 - z), np.abs(X) - s.W * .90)
    def strati(s): # pelle e occhi
        L = dict(pelle=(s.st(s.viso), s.c_pelle, s.l_pelle), occhi=(s.st(lambda X, x, y, z: s.occhio(X, y, z)[0] - s.ER), s.c_occhi, .90))
        if s.aperta: L['denti'] = (s.st(lambda X, x, y, z: np.maximum(ell_(x, y, z, (0, s.ym + .10, .42), (.34, .30, .46)), np.maximum(y - (s.ym + .30), (s.ym + s.sor * .3 - s.aperta * .42) - y))), '#f4eee2', .6)
        return L
    def q3(s, P): return s.L(*P.T)
    def c_pelle(s, P):
        X, y, z = s.q3(P); x = np.abs(X); n1, n2 = fr(P + 5, 24.), fr(P + 9, 230.); c = tinta(s.q['pelle'], len(P)) * (.97 + .06 * n1)[:, None]; g = lambda a, b, r: np.exp(-(((x - a) / r[0]) ** 2 + ((y - b) / r[1]) ** 2)) * (z > .1)
        c = mx(c, s.rosa, s.gote * g(.52 * s.w, -.30, (.24, .19))); c = mx(c, s.rosa, s.naso_rosso * np.exp(-((x / .17) ** 2 + ((y + .30 - s.ny) / .17) ** 2)) * (z > .9)); c = mx(c, s.rosa, .35 * sm(.90, 1.0, x / s.w) * (np.abs(y) < .3)); c = mx(c, c.mean(0) * .62, .55 * np.exp(-((x - .066 * s.nw) ** 2 + (y + .415 - s.ny) ** 2) / .0016) * (z > .9)) # narici
        r, a, e, o, up, lo = s.occhio(X, y, z); vic = (r < s.ER + .10) & (z > .2)
        if s.ombra: c = mx(c, s.ombra[0], s.ombra[1] * vic * sm(-.02, .05, e - up) * sm(.46, .06, e - up) * sm(-.75, .15, a / math.radians(s.EA)) * sm(1.15, .70, a / math.radians(s.EA)))
        c = mx(c, s.q['pelle'] if s.ombra else s.rosa, .0 * vic); cu = np.exp(-((e - up - .30) / .045) ** 2) * vic * (np.abs(a) < math.radians(s.EA)); c = mx(c, L_(s.q['pelle']) * np.array([.60, .44, .38]), .45 * cu) # la piega della palpebra
        ci, sp, al_ = s.ciglia; out = sm(.25, 1.0, a / math.radians(s.EA)); k = 1. * sm(-(sp * (.22 + 1.0 * out) + al_ * out) - .006, -(sp * (.22 + 1.0 * out) + al_ * out) + .004, o) * (e > (up + lo) / 2 - .02) * vic * (np.abs(a) < math.radians(s.EA) * 1.22); c = mx(c, ci, k * .96); c = mx(c, L_(s.q['pelle']) * np.array([.66, .42, .38]), .55 * sm(-.018, -.002, o) * (e < (up + lo) / 2) * vic)
        t = X / s.W; by = s.ym + s.sor * np.abs(t) ** 1.8 + s.sto * .05 * t; dy = y - by; fo = np.sqrt(np.clip(1 - t * t, 0, 1)); fr_ = z > .4; su = (s.su * 1.55 * fo - .018 * np.exp(-(t / .16) ** 2)) ; gi = s.giu * 1.75 * fo; lb = np.where(dy > 0, sm(.012, -.010, dy - su), sm(.012, -.010, -dy - gi)) * (np.abs(t) < 1) * fr_; c = mx(c, s.labbra, s.labk * lb); c = mx(c, L_(s.labbra) * .30, .85 * sm(.013, .005, np.abs(dy)) * (np.abs(t) < 1.02) * fr_ * (0 if s.aperta else 1))
        if s.aperta: cv = s.cavo(X, y, z); c = mx(c, '#5a1a1c', (cv < .012) & (z < s.davanti(0, s.ym) + .03)); c = mx(c, '#c9655f', ((cv < .012) * sm(-.10, -.16, dy)) * (z < .92))
        if s.lentig: c = mx(c, '#b0623c', s.lentig * sm(.66, .74, n2) * np.exp(-(((x - .36) / .30) ** 2 + ((y + .20) / .15) ** 2)) * (z > .3))
        if s.barba: c = mx(c, '#6d5b56', s.barba * sm(-.36, -.52, y + .25 * np.maximum(x - .3, 0)) * (z > -.2))
        if s.rughe: q = np.minimum.reduce([np.abs(y - .62 - .03 * np.cos(x * 5)), np.abs(y - .74 - .03 * np.cos(x * 5 + .5))]); c = mx(c, L_(s.q['pelle']) * np.array([.70, .52, .46]), .40 * s.rughe * sm(.016, .004, q) * (x < .42) * (z > .3)); rz = np.minimum.reduce([np.abs((y - .05) - m * (x - .74)) for m in (-.35, .05, .45)]); c = mx(c, L_(s.q['pelle']) * np.array([.70, .52, .46]), .45 * s.rughe * sm(.013, .004, rz) * (x > .76) * (x < .90) * (z > .1))
        return c
    def l_pelle(s, P): X, y, z = s.q3(P); t = X / s.W; return .30 + .30 * s.labk * (np.abs(y - s.ym - s.sor * np.abs(t) ** 1.8) < .07) * (np.abs(t) < .95) * (z > .5)
    def c_occhi(s, P):
        X, y, z = s.q3(P); x = np.abs(X); r, a, e, o, up, lo = s.occhio(X, y, z); D = np.stack([(X - np.sign(X) * s.E[0]) / r, (y - s.E[1]) / r, (z - s.E[2]) / r], 1); G = vN(A3(math.sin(s.sguardo[0]), math.sin(s.sguardo[1]), 1)); g = np.arccos(np.clip(D @ G, -1, 1)); u = np.arctan2(D[:, 1] - G[1], D[:, 0] - G[0]); rg = .5 + .5 * np.sin(u * 19 + 2.5 * np.sin(u * 4)); c = tinta('#f3efe8', len(P)); c = mx(c, '#dba497', .35 * sm(.55, 1., np.abs(a) / math.radians(s.EA)))
        c = mx(c, s.iris[0], sm(s.ir + .03, s.ir - .01, g)); c = mx(c, s.iris[1], sm(s.ir - .03, s.ir - .09, g)); c = mx(c, s.iris[2], sm(s.ir - .06, s.pu + .04, g) * (.35 + .35 * rg) * (.45 + .55 * sm(.25, -.35, np.sin(u)))); c = mx(c, '#07050a', sm(s.pu + .03, s.pu - .01, g)); c = c * (1 - .50 * sm(.20, .0, up - e))[:, None]; h1 = vN(G + A3(-.20, .22, 0)); h2 = vN(G + A3(.17, -.19, 0)); c = mx(c, '#ffffff', sm(.105, .080, np.arccos(np.clip(D @ h1, -1, 1)))); return mx(c, '#ffffff', .45 * sm(.065, .045, np.arccos(np.clip(D @ h2, -1, 1))))
    def ciglio(s, P, r, asim=0., sch=1.): # un sopracciglio per parte: P sul lato x > 0; asim alza quello di sinistra
        Q = curva(P, 9); rr = np.interp(np.linspace(0, 1, 9), np.linspace(0, 1, len(r)), r); Q[:, 2] = [s.davanti(a, b) + .38 * c for (a, b, _), c in zip(Q, rr)]
        def f(X, x, y, z): return catena(x, (y - asim * (X > 0) * .09), z, Q, rr) * sch
        return s.st(f)
    def corti(s, hl, sp=.06, part=0., n=15, amp=.018): # capelli pettinati all'indietro: hl = attaccatura (z -> y)
        w = s.w
        def f(X, x, y, z): a = np.arctan2(X - part, np.maximum(y - .1, -.2) + .45); d = ell_(x, y, z, (0, .32, -.13), (.93 * w + sp, .90 * s.alt + sp, 1.02 + sp)); d = fus(d, ell_(x, y, z, (0, -.20, -.34), (.80 * w + sp, .62, .70 + sp)), .15) - amp * (cresta(a * n / 2.4 + .25 * np.sin(z * 3)) - .4); return tag(d, hl(z) - y, .05)
        return s.st(f)
def chioma(h, h2, dire=None, k=60.): # il colore dei capelli: ciocche chiare e scure
    def c(P): n = fr(P * np.array([1., .35, 1.]), k); m = fr(P + 2, 22.); return mx(tinta(h, len(P)) * (.78 + .30 * m)[:, None], h2, sm(.45, .85, n) * .55)
    return c
CAPI = {}
def persona(f): CAPI[f.__name__] = f; return f
HL_UOMO = linea([-1.2, -.8, -.35, .0, .10, .34, .52, .70, .9], [-.75, -.66, -.42, -.10, .06, .34, .66, .98, 1.3])
# ---------- il Conte Millefoglie: tondo, baffoni bianchi all'insu', monocolo
def testa_conte(C, yaw=0., pit=0., rol=0., dorme=False):
    T = Testa(C, yaw, pit, rol, w=1.10, jaw=1.22, chin=1.25, gu=1.28, naso=.10, nw=1.42, ali=1.25, ny=.02, ponte=1.1, ore=1.08, E=(.40, .06, .56), ER=.290, EA=50, U=-24 if dorme else 25, D=26 if dorme else 17, tilt=-4, iris=('#1d2c3a', '#3f6a8c', '#9cc3da'), pelle='#efb899', rosa='#e0715c', gote=.62, naso_rosso=.60, rughe=.8, ciglia=('#6d5a52', .020, 0), W=.25, ym=-.72, sor=.05, labbra='#c4685c', labk=.5, giu=.050, su=.02, sguardo=(.0, .0)); L = T.strati(); bi = chioma('#dcd9d2', '#ffffff')
    L['baffi'] = (T.st(lambda X, x, y, z: catena(x, y, z, curva([(.02, -.47, 1.16), (.24, -.58, 1.15), (.52, -.60, 1.00), (.78, -.38, .82), (.92, -.06, .74), (.84, .12, .78), (.74, .06, .84)], 16), np.interp(np.linspace(0, 1, 16), (0, .2, .42, .62, .8, .92, 1), (.08, .155, .165, .105, .060, .045, .030)), .03) - .012 * cresta(np.hypot(x - .5, y - .5) * 9)), bi, .25)
    L['sopracciglia'] = (T.ciglio([(.15, .42, .92), (.36, .56, .90), (.60, .52, .74), (.72, .40, .62)], (.060, .095, .080, .035), .5), bi, .2)
    L['ciuffi'] = (T.st(lambda X, x, y, z: fus(fus(ell_(x, y, z, (1.03, .12, -.38), (.19, .36, .34)), ell_(x, y, z, (1.16, .34, -.50), (.13, .24, .22)), .10), ell_(x, y, z, (.0, -.22, -.82), (.92, .36, .42)), .16) - .020 * cresta((y * .8 - z * .6) * 6 + np.sin(x * 4) * .3)), bi, .2)
    em = T.E; L['monocolo'] = (T.st(lambda X, x, y, z: np.minimum(toro(X, y, z, (em[0] + .01, em[1] - .02, em[2] + .31), (.16, 0, 1), .275, .026), filo(X, y, z, [(em[0] + .24, em[1] - .16, em[2] + .24), (.80, -.50, .74), (.86, -.95, .52), (.62, -1.45, .55)], .020, 16))), '#d8ab4e', 1.); return T, L
# ---------- il maggiordomo: lungo e magro, palpebre a mezz'asta
def testa_maggiordomo(C, yaw=0., pit=-.10, rol=0.):
    T = Testa(C, yaw, pit, rol, w=.86, lu=.26, jaw=.86, chin=1.0, cz=.05, gu=.82, naso=.22, nw=.92, ny=-.10, ponte=1.05, ore=1.22, E=(.325, .06, .55), ER=.285, EA=52, U=11, D=20, tilt=-2, iris=('#23262b', '#59636d', '#a5b0b8'), pelle='#e9c3aa', rosa='#d98a76', gote=.22, naso_rosso=.25, rughe=.7, ciglia=('#4a4240', .020, 0), W=.25, ym=-.76, sor=-.015, sto=.5, labbra='#bd7f72', labk=.5, su=.030, giu=.046, sguardo=(0., -.05)); L = T.strati(); gr = chioma('#4c4d52', '#8c8d92')
    hl = linea([-1.2, -.8, -.35, .0, .12, .30, .50, .62, .9], [-.75, -.66, -.42, -.05, .22, .46, .86, 1.10, 1.4]); L['capelli'] = (T.corti(hl, .055, .25, 21, .010), lambda P: mx(gr(P), '#dedcd8', .85 * sm(.30, .05, T.q3(P)[1])), .55); L['sopracciglia'] = (T.ciglio([(.12, .40, .90), (.32, .52, .86), (.56, .44, .66)], (.030, .042, .018), .9), '#4c4a4c', .2); return T, L
# ---------- la cuoca: viso di mela, riccioli rossi, cappello alto
def testa_cuoca(C, yaw=0., pit=0., rol=.06):
    T = Testa(C, yaw, pit, rol, w=1.12, jaw=1.18, chin=1.08, gu=1.35, naso=-.02, nw=1.12, ny=.05, ponte=.8, ore=.85, fronte=.60, fossa=.45, E=(.395, .04, .55), ER=.295, EA=54, U=34, D=13, tilt=-3.5, iris=('#16301c', '#3f7f46', '#a8d08a'), pelle='#f3c0a0', rosa='#e8705c', gote=.72, naso_rosso=.45, lentig=.55, ciglia=('#4a2214', .028, .02), W=.36, ym=-.58, sor=.13, labbra='#cf5a50', labk=.75, su=.040, giu=.050, aperta=.20); L = T.strati(); ro = chioma('#9c3416', '#dd6a2a'); rr = np.random.default_rng(4); B = []
    for i in range(46): a = rr.uniform(.62, 2 * pi - .62); h = rr.uniform(-.55, .62); r = 1.02 - .10 * abs(h); B.append((math.sin(a) * r * 1.10, h, math.cos(a) * r - .12, rr.uniform(.15, .235)))
    for sx in (-1, 1): B += [(sx * .86, .52, .46, .17), (sx * .66, .66, .68, .15), (sx * .42, .74, .84, .125), (sx * .99, .22, .26, .18), (sx * 1.03, -.08, .16, .17), (sx * 1.02, .58, .18, .17), (sx * 1.06, .46, -.14, .18)]
    def ric(X, x, y, z):
        d = ell_(x, y, z, (0, .1, -.30), (1.0, .72, .86)); hl = np.interp(z, (-1.2, -.3, .05, .30, .52, .72, 1.), (-.6, -.5, .0, .34, .60, .86, 1.3)).astype(f4); d = fus(d, tag(ell_(x, y, z, (0, .30, -.10), (1.11, .99, 1.10)), hl - y, .06), .08)
        for a, b, c, r in B: q = np.sqrt((X - a) ** 2 + (y - b) ** 2 + (z - c) ** 2); d = fus(d, q - r - .016 * np.cos(q * 0 + np.arctan2(y - b, X - a) + np.hypot(X - a, y - b) * 46), .05)
        return d
    L['riccioli'] = (T.st(ric), ro, .35); L['sopracciglia'] = (T.ciglio([(.17, .52, .90), (.38, .60, .87), (.66, .46, .68)], (.030, .042, .018), .3), '#8a3a1c', .2); ta = rot(0, -.10, -.10)
    def cap(X, x, y, z): q = [X * ta[0, i] + (y - .70) * ta[1, i] + (z + .06) * ta[2, i] for i in range(3)]; a = np.arctan2(q[0], q[2]); ro_ = np.hypot(q[0], q[2]); gi = .022 * cresta(a * 22 / TAU); d = np.maximum(ro_ - (.97 + .03 * q[1]) - gi * .5, np.maximum(-q[1], q[1] - .62)); pu = fus(ell_(q[0], q[1], q[2], (0, 1.30, 0), (1.16, .62, 1.16)), ell_(q[0], q[1], q[2], (.18, 1.78, -.10), (.92, .46, .92)), .22) - .065 * cresta(a * 9 / TAU + .15 * np.sin(q[1] * 3)) * sm(.5, .9, q[1]); return fus(tag(d, -.0 - q[1], .03), tag(pu, .58 - q[1], .10), .05)
    L['cappello'] = (T.st(cap), lambda P: mx(tinta('#f4f1ea', len(P)), '#c9ccd6', .30 * sm(.4, .7, fr(P, 14.))), .12); return T, L
# ---------- la diva: pelle scura, onde degli anni Venti, fascia d'oro e piuma
def testa_diva(C, yaw=0., pit=0., rol=-.07):
    T = Testa(C, yaw, pit, rol, w=.95, jaw=.92, chin=.84, lu=-.01, gu=1.06, fronte=.20, fossa=.50, naso=-.03, nw=1.0, ali=1.08, ny=.04, ponte=.72, ore=.80, E=(.375, .05, .56), ER=.322, EA=54, U=37, D=20, tilt=-2.5, iris=('#1a0d08', '#5a3217', '#a86f3c'), ir=.52, pelle='#936a56', rosa='#a8564a', gote=.50, naso_rosso=.0, ombra=('#b8763c', .35), ciglia=('#0c0808', .032, .050), W=.30, ym=-.60, sor=.150, labbra='#b3182c', labk=.97, su=.056, giu=.068, sguardo=(0., .02)); L = T.strati(); ne = chioma('#15100f', '#3a2c28')
    def onde(X, x, y, z): a = np.arctan2(X + .25, np.maximum(y - .05, -.15) + .5); d = ell_(x, y, z, (0, .30, -.14), (1.03, 1.00, 1.13)); d = fus(d, ell_(x, y, z, (0, -.20, -.36), (.92, .58, .74)), .15) - .040 * onda(np.abs(a) * 2.6 + .22 * np.sin(z * 4.2)); h = np.interp(z, (-1.2, -.7, -.3, .0, .2, .42, .62, .80, 1.), (-.70, -.66, -.46, -.34, .06, .44, .70, .92, 1.3)).astype(f4); return tag(d, h - y, .06)
    L['capelli'] = (T.st(onde), ne, .62); L['ricciolo'] = (T.st(lambda X, x, y, z: filo(x, y, z, [(.88, .16, .34), (.87, -.12, .44)] + [(a, b, T.davanti(a, b) + .012) for a, b in ((.80, -.30), (.70, -.325), (.635, -.235), (.69, -.165))], [.075, .070, .060, .050, .042, .034], 18)), ne, .62); L['sopracciglia'] = (T.ciglio([(.19, .600, .88), (.37, .655, .85), (.56, .610, .75), (.73, .470, .57)], (.015, .023, .018, .008)), '#120c0b', .2)
    fa = lambda y, z: y - .76 - .10 * z; L['fascia'] = (T.st(lambda X, x, y, z: tag(ell_(x, y, z, (0, .30, -.12), (1.085, 1.055, 1.185)), np.abs(fa(y, z)) - .085, .02) - .010 * onda(np.arctan2(X, z) * 9)), '#d9a53c', 1.); ge = (.58, .85, .70); L['gemma'] = (T.st(lambda X, x, y, z: ellr(X, y, z, ge, (vN(A3(.8, 0, -.6)), A3(0, 1, 0), vN(A3(.6, 0, .8))), (.115, .15, .07))), '#1f8f7a', .92); L['gemma_o'] = (T.st(lambda X, x, y, z: toro(X, (y - ge[1]) * .78 + ge[1], z, ge, (.6, 0, .8), .135, .030)), '#e3b550', 1.)
    def piuma(X, x, y, z):
        d = None; y, z = y - .12, z + .12
        for P, r in (([(.64, .78, .70), (.80, 1.30, .62), (.86, 1.90, .38), (.74, 2.40, .0), (.58, 2.58, -.36), (.52, 2.36, -.62)], (.05, .17, .24, .24, .18, .09)), ([(.66, .76, .64), (.98, 1.20, .50), (1.18, 1.66, .28), (1.24, 2.00, .0), (1.16, 2.10, -.26)], (.04, .14, .19, .17, .08)), ([(.62, .78, .62), (.58, 1.30, .42), (.44, 1.80, .10), (.26, 2.12, -.22), (.14, 2.10, -.46)], (.04, .14, .19, .17, .08))): Q = curva(P, 12); c = catena(X, y, z, Q, np.interp(np.linspace(0, 1, 12), np.linspace(0, 1, len(r)), r)); d = c if d is None else np.minimum(d, c)
        return d - .030 * onda(np.arctan2(y - .75, X - .64) * 4.5 + 1.5 * z) * sm(.8, 1.2, y)
    L['piuma'] = (T.st(piuma), lambda P: mx(tinta('#f3e6c8', len(P)) * (.80 + .30 * fr(P * np.array([1., .5, 1.]), 130.))[:, None], '#e9b04c', .55 * sm(1.6, 1.0, T.q3(P)[1])), .15, lambda P: (lambda q: .0022 * onda(np.arctan2(q[1] - .87, q[0] - .64) * 11 + 1.5 * q[2]) * sm(.9, 1.2, q[1]))(T.q3(P))); L['orecchini'] = (T.st(lambda X, x, y, z: np.minimum(ell_(x, y, z, (.95, -.50, -.02), (.05, .17, .05)), np.sqrt((x - .95) ** 2 + (y + .30) ** 2 + (z + .02) ** 2) - .055)), '#e3b550', 1.); return T, L
# ---------- il mago: cilindro, pizzetto e baffetti arricciati
def testa_mago(C, yaw=0., pit=0., rol=.05):
    T = Testa(C, yaw, pit, rol, w=.90, jaw=.84, chin=.82, lu=.08, cz=.04, gu=.86, naso=.08, nw=.92, ny=-.02, ponte=1., ore=.95, E=(.345, .05, .55), ER=.290, EA=53, U=23, D=17, tilt=1.5, iris=('#10261d', '#2f7a5a', '#8fd0a4'), pelle='#dca782', rosa='#cf7a5c', gote=.20, naso_rosso=.12, ciglia=('#15100f', .026, .012), W=.27, ym=-.66, sor=.085, sto=1.3, labbra='#b06a5a', labk=.5, su=.032, giu=.046, sguardo=(0., 0.)); L = T.strati(); ne = chioma('#17131a', '#3d3644')
    L['capelli'] = (T.corti(HL_UOMO, .060, .1, 15, .016), ne, .6); L['basette'] = (T.st(lambda X, x, y, z: cap_(x, y, z, (.86, .05, .16), (.82, -.34, .24), .075, .035)), ne, .4); L['sopracciglia'] = (T.ciglio([(.13, .38, .92), (.32, .53, .89), (.54, .55, .73), (.70, .40, .58)], (.032, .040, .030, .012), 1.1), '#17131a', .2)
    L['baffi'] = (T.st(lambda X, x, y, z: catena(x, y, z, curva([(.03, -.50, 1.07), (.20, -.53, 1.04), (.40, -.50, .93), (.56, -.36, .84), (.58, -.22, .84), (.48, -.20, .90), (.47, -.28, .92)], 18), np.interp(np.linspace(0, 1, 18), (0, .2, .5, .7, 1), (.050, .060, .036, .024, .016)))), ne, .5); L['pizzetto'] = (T.st(lambda X, x, y, z: fus(catena(x, y, z, [(0, -.86, .90), (0, -1.10, .84), (0, -1.38, .86), (0, -1.52, .94)], (.07, .115, .065, .018)), cap_(x, y, z, (0, -.80, .92), (0, -.74, .95), .045, .02), .04) - .008 * cresta(x * 14)), ne, .4); ta = rot(0, -.06, -.13)
    def cil(X, x, y, z): q = [X * ta[0, i] + (y - .66) * ta[1, i] + (z + .06) * ta[2, i] for i in range(3)]; ro_ = np.hypot(q[0] / .95, q[2] / 1.06); d = (ro_ - np.interp(q[1], (0, .3, .9, 1.55), (.94, .90, .89, .98))) * .9; d = tag(d, np.maximum(-.05 - q[1], q[1] - 1.55), .04); te = q[1] - .10 * (q[0] / 1.3) ** 2 - .02 + .05 * (q[2] / 1.3) ** 2; fa = np.maximum(np.abs(te) - .032, ro_ - 1.40); return fus(d, fa, .05)
    def nas(X, x, y, z): q = [X * ta[0, i] + (y - .66) * ta[1, i] + (z + .06) * ta[2, i] for i in range(3)]; ro_ = np.hypot(q[0] / .95, q[2] / 1.06); return np.maximum((ro_ - .955) * .9, np.abs(q[1] - .20) - .12)
    L['cilindro'] = (T.st(cil), panno('#1a1626', .2), .55); L['nastro'] = (T.st(nas), '#7a1f4a', .6); return T, L
# ---------- il capitano: barba bianca, berretto da marina, pipa
def testa_capitano(C, yaw=0., pit=0., rol=0.):
    T = Testa(C, yaw, pit, rol, w=1.04, jaw=1.16, chin=1.1, gu=1.12, naso=.08, nw=1.25, ali=1.2, ny=-.01, ponte=1.15, ore=1.05, E=(.38, .05, .55), ER=.285, EA=51, U=21, D=15, tilt=-3, iris=('#14283c', '#2f6f9c', '#8cc6e6'), pelle='#dc9f7c', rosa='#cf6248', gote=.50, naso_rosso=.45, rughe=.8, ciglia=('#6a564c', .020, 0), W=.25, ym=-.66, sor=.05, labbra='#b8604f', labk=.5, su=.02, giu=.050); L = T.strati(); bi = chioma('#d9dadb', '#ffffff')
    L['capelli'] = (T.corti(HL_UOMO, .075, 0., 15, .02), bi, .25)
    def barba(X, x, y, z): a = np.arctan2(X, z + .2); d = fus(ell_(x, y, z, (0, -.86, .34), (.86, .62, .66)), ell_(x, y, z, (.70, -.42, .18), (.34, .52, .36)), .18); d = fus(d, ell_(x, y, z, (0, -1.20, .46), (.52, .42, .46)), .22) - .030 * cresta(a * 3.2 + .35 * np.sin(y * 5 + x * 2)) - .012 * cresta(a * 7.4 + y * 1.1); su = np.interp(x, (0, .20, .42, .62, .78, .95), (-.80, -.80, -.52, -.36, -.10, .16)).astype(f4); return tag(d, y - su, .07)
    L['barba'] = (T.st(barba), bi, .2); L['baffi'] = (T.st(lambda X, x, y, z: catena(x, y, z, curva([(.02, -.48, 1.10), (.20, -.53, 1.10), (.42, -.66, .98), (.58, -.84, .86)], 10), np.interp(np.linspace(0, 1, 10), (0, .35, .7, 1), (.085, .125, .115, .050)), .03) - .012 * cresta(np.hypot(x - .2, y - .2) * 8)), bi, .2); L['sopracciglia'] = (T.ciglio([(.14, .36, .93), (.34, .46, .92), (.62, .38, .72)], (.055, .080, .040)), bi, .2); ta = rot(0, -.04, .09); loc = lambda X, y, z: [X * ta[0, i] + (y - .64) * ta[1, i] + (z + .06) * ta[2, i] for i in range(3)]
    def fascia(X, x, y, z): q = loc(X, y, z); return tag((np.hypot(q[0] / 1.01, q[2] / 1.11) - 1) * .95, np.maximum(-.02 - q[1], q[1] - .26), .02)
    def piatto(X, x, y, z): q = loc(X, y, z); d = ell_(q[0], q[1] - .10 * q[2], q[2], (0, .42, .02), (1.34, .30, 1.38)); return tag(d, .22 - q[1], .06) - .010 * onda(np.arctan2(q[0], q[2]) * 3)
    def visiera(X, x, y, z): q = loc(X, y, z); te = q[1] + .30 * (q[2] - 1.0) + .30 * q[0] ** 2 - .02; return tag(np.maximum(np.abs(te) - .028, np.hypot(q[0] / 1.0, (q[2] - .55) / .96) - 1), .62 - q[2], .03)
    L['fascia'] = (T.st(fascia), panno('#1c2744'), .2); L['berretto'] = (T.st(piatto), '#f0efea', .15); L['visiera'] = (T.st(visiera), '#14151c', .85); L['cordone'] = (T.st(lambda X, x, y, z: (lambda q: np.maximum(toro(q[0] / 1.02, q[1], q[2] / 1.13, (0, .05, 0), (0, 1, 0), 1.02, .035), -q[2]))(loc(X, y, z))), '#d9a53c', 1.)
    L['ancora'] = (T.st(lambda X, x, y, z: (lambda q: np.minimum.reduce([cap_(q[0], q[1], q[2], (0, .06, 1.19), (0, .36, 1.27), .030, .030), toro(q[0], q[1], q[2], (0, .42, 1.28), (0, -.1, 1), .050, .020), cap_(np.abs(q[0]), q[1], q[2], (0, .30, 1.25), (.10, .30, 1.24), .022, .022), filo(np.abs(q[0]), q[1], q[2], [(0, .07, 1.19), (.10, .09, 1.18), (.16, .18, 1.19)], .026, 6)]))(loc(X, y, z))), '#e3b550', 1.)
    L['pipa'] = (T.st(lambda X, x, y, z: np.minimum(filo(X, y, z, [(-.14, -.67, 1.00), (-.22, -.76, 1.24), (-.28, -.90, 1.44), (-.30, -.96, 1.52)], [.030, .032, .040, .060], 9), tag(cap_(X, y, z, (-.30, -.94, 1.55), (-.31, -.62, 1.60), .125, .140), y + .58, .02))), '#6a3a1e', .7); L['fornello'] = (T.st(lambda X, x, y, z: toro(X, y, z, (-.31, -.575, 1.61), (0, 1, .1), .105, .030)), '#2a1a12', .4); return T, L
# ---------- la pittrice: caschetto biondo, basco rosso, occhiali tondi
def testa_pittrice(C, yaw=0., pit=0., rol=.08):
    T = Testa(C, yaw, pit, rol, w=.97, jaw=.88, chin=.82, gu=1.05, naso=-.07, nw=.88, ny=.05, ponte=.72, ore=.7, fronte=.45, fossa=.45, E=(.375, .03, .56), ER=.320, EA=55, U=37, D=23, tilt=-3., iris=('#14304a', '#3c86b4', '#a6dcf0'), ir=.50, pelle='#f6cbb0', rosa='#f0806e', gote=.55, naso_rosso=.30, lentig=.25, ombra=('#e2a08c', .25), ciglia=('#3a2416', .030, .030), W=.27, ym=-.60, sor=.125, labbra='#d8606a', labk=.80, su=.040, giu=.052); L = T.strati(); bo = chioma('#d9a449', '#fbe09a')
    def casco(X, x, y, z):
        a = np.arctan2(X, z + .1); d = fus(ell_(x, y, z, (0, .22, -.12), (1.12, 1.06, 1.17)), ell_(x, y, z, (0, -.36, -.14), (1.10, .62, 1.06)), .25) - .020 * cresta(a * 5.2 + .2 * np.sin(y * 3)) - .008 * cresta(a * 13); wx = np.interp(y, (-1.2, -.55, .0, .40, .58), (.62, .62, .74, .74, .30)).astype(f4); d = tag(d, -np.maximum(np.maximum(x - wx, y - .53 - .05 * np.cos(X * 9)), .05 - z), .05); return tag(d, -.80 + .10 * np.cos(a) - y, .10)
    L['capelli'] = (T.st(casco), bo, .5); L['sopracciglia'] = (T.ciglio([(.20, .54, .92), (.39, .58, .89), (.62, .49, .70)], (.018, .026, .012), .3), '#a8742c', .2); E = T.E; oc = (E[0] + .01, E[1] - .01, E[2] + .40)
    L['occhiali'] = (T.st(lambda X, x, y, z: np.minimum.reduce([toro(x, y, z, oc, (.10, 0, 1), .300, .026), filo(x, y, z, [(0, .08, oc[2] + .05), (.05, .08, oc[2] + .05), (.09, .04, oc[2] + .03)], .020, 5), filo(x, y, z, [(.67, .05, oc[2] - .04), (.90, .05, .55), (1.0, .04, .05)], .018, 6)])), '#c9953c', 1.)
    def basco(X, x, y, z): q = [X - .16, y - .98, z + .16]; c, s_ = math.cos(.30), math.sin(.30); u, v = q[0] * c - q[1] * s_, q[0] * s_ + q[1] * c; d = ell_(u, v, q[2], (.10, .0, 0), (1.26, .36, 1.18)) + .020 * np.cos(np.arctan2(u, q[2]) * 5) * sm(.5, 1.1, np.hypot(u, q[2])); d = fus(d, tag(ell_(u, v, q[2], (-.04, -.24, .05), (1.04, .30, 1.06)), -.40 - v, .05), .12); return fus(d, cap_(u, v, q[2], (.10, .30, 0), (.14, .50, .0), .045, .035), .05)
    L['basco'] = (T.st(basco), velluto('#a8242c'), .12); L['macchia'] = (T.st(lambda X, x, y, z: np.maximum(s_viso(T, X, x, y, z) - .012, ell_(X, y, z, (-.56, -.34, .66), (.12, .075, .25)))), '#2f9fb0', .35); return T, L
def s_viso(T, X, x, y, z): return T.base(x, y, z)
# ---------- l'investigatore: viso fino, naso lungo, berretto a due visiere
def testa_investigatore(C, yaw=0., pit=.04, rol=-.04):
    T = Testa(C, yaw, pit, rol, w=.91, jaw=.92, chin=.95, lu=.12, cz=.03, gu=.88, naso=.17, nw=.98, ny=-.05, ponte=1.08, ore=1.05, fronte=.75, fossa=.44, E=(.345, .05, .545), ER=.295, EA=53, U=31, D=18, tilt=-4., iris=('#20130a', '#6a4322', '#bb8a50'), pelle='#efc4a6', rosa='#dd8068', gote=.30, naso_rosso=.25, ciglia=('#2a1c14', .018, 0), W=.28, ym=-.69, sor=.115, sto=.6, labbra='#c27a6c', labk=.5, su=.030, giu=.046); L = T.strati(); ca = chioma('#4a2c18', '#8a5a32')
    L['capelli'] = (T.corti(HL_UOMO, .075, .1, 14, .02), ca, .45); L['basette'] = (T.st(lambda X, x, y, z: ellr(x, y, z, (.79, -.22, .20), ((.90, 0, -.43), (0, 1, 0), (.43, 0, .90)), (.060, .34, .115)) - .006 * cresta(z * 11 + y * 3)), ca, .35); L['sopracciglia'] = (T.ciglio([(.16, .355, .92), (.36, .425, .88), (.62, .335, .69)], (.032, .044, .020), .6), '#4a2c18', .2)
    def cupola(X, x, y, z): a = np.arctan2(X, z); d = ell_(x, y, z, (0, .46, -.10), (1.06, .84, 1.16)); return tag(d, .58 - .03 * z - y, .03) + .012 * (np.abs(np.sin(a * 3)) < .05) * sm(.5, .7, y)
    def visiere(X, x, y, z): zz = np.abs(z + .10); te = y - .60 + .30 * (zz - 1.0) + .22 * x * x; return tag(np.maximum(np.abs(te) - .035, np.hypot(x / .80, (zz - .78) / .74) - 1), .70 - zz, .03)
    def alette(X, x, y, z): n = vN(A3(.62, .78, 0)); v = vN(A3(-.78, .62, 0)); d = ellr(x, y, z, (.53, 1.10, -.10), (n, v, (0, 0, 1)), (.075, .46, .36)); d = np.minimum(d, ell_(x, y, z, (.17, 1.37, -.06), (.17, .085, .10))); return fus(d, ell_(x, y, z, (0, 1.36, -.06), (.065, .07, .08)), .03)
    tw = quadri('#8a6a44', '#5a3f28', '#d8bd8c', .030); L['cupola'] = (T.st(cupola), tw, .08, trama); L['visiere'] = (T.st(visiere), tw, .08, trama); L['alette'] = (T.st(alette), lambda P: mx(tw(P), '#4a2c1a', (T.q3(P)[1] > 1.325) * .9), .08, trama); return T, L
def quadri(h, scuro, riga, passo): # tweed a quadri: fasce scure che si incrociano e un filo chiaro
    def c(P): a = np.arctan2(P[:, 0], P[:, 2] + .03) * .16 / passo; b = P[:, 1] / passo; q = lambda v: sm(.20, .14, np.abs(v - np.round(v))); k = (q(a) + q(b)) / 2; l = np.maximum(sm(.05, .02, np.abs(a + .5 - np.round(a + .5))), sm(.05, .02, np.abs(b + .5 - np.round(b + .5)))); return mx(mx(panno(h, .2)(P), scuro, k * .85), riga, l * .55)
    return c
TESTE_ = dict(conte=testa_conte, maggiordomo=testa_maggiordomo, cuoca=testa_cuoca, diva=testa_diva, mago=testa_mago, capitano=testa_capitano, pittrice=testa_pittrice, investigatore=testa_investigatore)
# ================= IL CORPO: attrezzi =================
def pelle_z(f, x, y): # dove sta la pelle, guardando da davanti
    a, b = -.05, .7
    for _ in range(34): m = (a + b) / 2; a, b = (m, b) if float(f(*[np.array([q], f4) for q in (x, y, m)])[0]) < 0 else (a, m)
    return a
def mucchio(L, k=.06): # ellissoidi ('e', centro, raggi) e capsule ('c', a, b, ra, rb) fusi insieme, uguali a destra e a sinistra
    def f(X, Y, Z):
        x = np.abs(X); d = None
        for q in L: c = ell_(x, Y, Z, q[1], q[2]) if q[0] == 'e' else cap_(x, Y, Z, *q[1:5]); d = c if d is None else fus(d, c, k)
        return d
    return f
def frast(X, Y, Z, a, b, c, A, k=6., w=.30): # le pieghe di una manica o di un pantalone: si stringono dentro la piega del gomito
    a, b, c = A3(*a), A3(*b), A3(*c); l = np.linalg.norm(a - b); t = np.clip(lungo(X, Y, Z, a, b), -.2, 1); s = np.clip(lungo(X, Y, Z, b, c), 0, 1.2); u = np.where(s > 0, 1 + s, t); i = vN(vN(a - b) + vN(c - b) + 1e-6); q = np.stack([X - b[0], Y - b[1], Z - b[2]], -1); d = q @ i / np.maximum(np.sqrt((q * q).sum(-1)), 1e-4); e = q @ np.cross(i, vN(c - a)) / (l * 1.9)
    return A * (np.exp(-((u - 1) / (w * .74)) ** 2) * sm(.05, .95, d) * (cresta(u * k * .80 + 3.2 * e * (u - 1) + .18 * np.sin(11 * e + 3 * u)) - .35) + .44 * np.exp(-((u - .42) / .30) ** 2) * (cresta(u * k * .34 + 3.4 * e + .30 * np.sin(4 * u + 5 * e)) - .35) * (.50 + .50 * np.sin(6 * e + 2.3 * u)) + .42 * np.exp(-((u - 1.80) / .17) ** 2) * (cresta(u * k * .52 - 2.8 * e + .22 * np.sin(9 * e)) - .35) * (.55 + .45 * np.sin(5 * e - 3 * u + 1)))
def manica(S, E, W, r, A=.006, fino=1., k=6.): l = np.linalg.norm(A3(*W) - A3(*E)); return lambda X, Y, Z: fus(cap_(X, Y, Z, S, E, r[0], r[1]), tag(cap_(X, Y, Z, E, W, r[1], r[2]), (lungo(X, Y, Z, E, W) - fino) * l, .006), .035) - frast(X, Y, Z, S, E, W, A, k) * (lungo(X, Y, Z, E, W) < fino + .02)
def polsino(E, W, r, da=.96, a=1.09): l = np.linalg.norm(A3(*W) - A3(*E)); return lambda X, Y, Z: tag(cap_(X, Y, Z, E, A3(*E) + (A3(*W) - A3(*E)) * 1.3, r, r), np.maximum((lungo(X, Y, Z, E, W) - a) * l, (da - lungo(X, Y, Z, E, W)) * l), .004)
def presa(C, A, W, lato=1, rb=.012, s=1.): # la mano chiusa intorno a un'asta: C il mezzo del pugno, A l'asta (verso il pollice), W il polso; lato: da che parte sta il palmo
    C, A, W = A3(*C), vN(A3(*A)), A3(*W); B = W - C; B = vN(B - A * (B @ A)); N = np.cross(A, B) * lato; rf = .0105 * s; ro = rb + rf * .92; pc = C + N * (rb + .010 * s) + B * .030 * s
    def f(X, Y, Z):
        d = ellr(X, Y, Z, pc, (A, B, N), (.043 * s, .046 * s, .0175 * s)); d = fus(d, cap_(X, Y, Z, pc + B * .012, W, .026 * s, .029 * s), .025)
        for i in range(4):
            o = C + A * (-1.5 + i) * .0195 * s; ph = np.radians(np.linspace(-25, 218, 7)); Q = [o + N * math.cos(p) * ro - B * math.sin(p) * ro for p in ph]; d = fus(d, catena(X, Y, Z, Q, np.linspace(1.04, .86, 7) * rf), .006)
        return fus(d, catena(X, Y, Z, [C + A * .034 * s + B * .034 * s + N * .012, C + A * .047 * s + B * .004 * s - N * (ro * .55), C + A * .036 * s - B * .016 * s - N * (ro + .004)], [.0135 * s, .0120 * s, .0100 * s]), .010)
    return f
def aperta(W, D, U, lato=1, curva_=.35, apre=.10, s=1.): # la mano distesa: W polso, D verso le dita, U il dorso; lato: da che parte sta il pollice
    W, D = A3(*W), vN(A3(*D)); U = A3(*U); U = vN(U - D * (U @ D)); S = np.cross(D, U) * lato
    def f(X, Y, Z):
        d = ellr(X, Y, Z, W + D * .050 * s, (D, S, U), (.053 * s, .042 * s, .018 * s)); d = fus(d, cap_(X, Y, Z, W - D * .02, W + D * .03 * s, .028 * s, .026 * s), .02)
        for i, (q, l) in enumerate(((.030, .066), (.0105, .075), (-.0095, .070), (-.0285, .056))):
            P = [W + D * .088 * s + S * q * s]; a = curva_ * (.5 + .12 * i); v = vN(D + S * apre * (1.5 - i) * .8)
            for j, m in enumerate((.42, .32, .26)): P.append(P[-1] + (v * math.cos(a) - U * math.sin(a)) * l * m * s); a += curva_ * .9
            d = fus(d, catena(X, Y, Z, P, [.0112 * s, .0105 * s, .0096 * s, .0078 * s]), .007)
        return fus(d, catena(X, Y, Z, [W + D * .024 * s + S * .030 * s, W + D * .052 * s + S * .056 * s - U * .008, W + D * .086 * s + S * .060 * s - U * .016], [.0145 * s, .0122 * s, .0092 * s]), .012)
    return f
def scarpe(C, yaw=.22, L=1., tacco=.018, alta=.0, punta=1.): # C: il mezzo della caviglia a terra (x > 0); uguale per i due piedi
    c, n = math.cos(yaw), math.sin(yaw)
    def loc(X, Y, Z): x, z = np.abs(X) - C[0], Z - C[2]; return (x * n + z * c) / L, (x * c - z * n) / L, Y / L
    def tom(f, r, u): d = fus(ell_(f, r, u, (-.012, 0, .060), (.058, .044, .058)), ell_(f, r, u, (.135, .004, .040 + tacco * .4), (.092 * punta, .049, .036)), .07); d = fus(d, cap_(f, r, u, (-.002, 0, .085 + alta), (.085, 0, .058), .040, .030), .05); return d
    def tomaia(X, Y, Z): f, r, u = loc(X, Y, Z); return tag(tom(f, r, u), .020 - u, .006) * L
    def suola(X, Y, Z): f, r, u = loc(X, Y, Z); p = tom(f, r, np.full_like(u, .034)) - .005; s_ = tag(p, np.abs(u - .014 - tacco * .5 * sm(.05, .0, f)) - .009, .004); return np.minimum(s_, tag(tag(p, f - .018, .005), np.abs(u - .5 * (tacco + .008)) - .5 * (tacco + .008), .004)) * L
    return tomaia, suola
def calzoni(H, K, A, r, bac, pieg=.007, riga=.004): # pantaloni: bacino e due gambe uguali
    lA = np.linalg.norm(A3(*A) - A3(*K))
    def f(X, Y, Z): x = np.abs(X); d = fus(cap_(x, Y, Z, H, K, r[0], r[1]), cap_(x, Y, Z, K, A, r[1], r[2]), .05) - frast(x, Y, Z, H, K, A3(*A) + A3(0, 0, .02), pieg, 5.) - riga * np.exp(-((x - np.interp(Y, (A[1], K[1], H[1]), (A[0], K[0], H[0]))) / .010) ** 2) * (Z > 0) - pieg * .9 * sm(A[1] + .13, A[1] + .02, Y) * (cresta((Y - A[1]) * 17 + 1.2 * np.sin(np.arctan2(x - A[0], Z) * 2)) - .4); d = tag(d, A[1] - .012 - Y, .006); return fus(d, ell_(x, Y, Z, bac[0], bac[1]), .05)
    return f
def gonna(ys, rs, kz=.8, n=11, A=.05, cx=0., cz=0.): # una campana con le pieghe: raggio a ogni altezza; kz: quanto e' stretta davanti e dietro
    ys, rs = np.array(ys, float), np.array(rs, float); pr = linea(ys, rs)
    def f(X, Y, Z): x, z = X - cx, (Z - cz) / kz; th = np.arctan2(x, z); g = np.clip((ys[-1] - Y) / (ys[-1] - ys[0]), 0, 1); r = pr(Y) * (1 + A * g * (cresta(th * n / TAU + .25 * np.sin(Y * 7 + th)) - .4)); return np.maximum((np.hypot(x, z) - r) * .84, np.maximum(ys[0] - Y, Y - ys[-1]))
    return f
def giacca(corpo, XE, XL, orlo, sp=.022, y0=0., y1=9., rs=.010): # la giacca e i suoi rever: XE meta' dell'apertura davanti, XL fin dove arriva il rever, orlo(x, y, z) < 0 dove c'e' stoffa
    def g(X, Y, Z): x = np.abs(X); ap = np.where(Z > -.02, XE(Y) - x, -.3).astype(f4); return tag(corpo(X, Y, Z) - sp, np.maximum(ap, orlo(x, Y, Z)), .008)
    def r(X, Y, Z): x = np.abs(X); ap = np.where(Z > -.02, XE(Y) - x, .3).astype(f4); return tag(corpo(X, Y, Z) - sp - rs - .010 * sm(-.05, 0., x - XL(Y)), np.maximum(np.maximum(ap + .002, x - XL(Y)), np.maximum(y0 - Y, Y - y1)), .006)
    return g, r
def papillon(y, z, s=1.): # fiocco: due ali e il nodo
    def f(X, Y, Z): x, u, v = np.abs(X) / s, (Y - y) / s, (Z - z) / s; h = .012 + .030 * sm(.005, .07, x); d = np.maximum((np.sqrt((u / h) ** 2 + ((v + .25 * x * x * 8) / .014) ** 2) - 1) * .012, x - .078); return np.minimum(d - .002 * onda(np.arctan2(u, x + .01) * 3), ell_(X / s, u, v, (0, 0, .004), (.015, .018, .014))) * s
    return f
def bottoni(f, L, r=.011, sp=.0): # bottoni tondi appoggiati sulla pelle di f
    P = [(x, y, pelle_z(f, x, y) + sp) for x, y in L]; return lambda X, Y, Z: np.minimum.reduce([np.sqrt((X - a) ** 2 + (Y - b) ** 2 + (Z - c) ** 2) - r for a, b, c in P])
def collo_(a, b, ra, rb): return lambda X, Y, Z: cap_(X, Y, Z, a, b, ra, rb)
muove = lambda f, H, R, C: (lambda X, Y, Z: (lambda x, y, z: f(*[(x * R[0, i] + y * R[1, i] + z * R[2, i] + C[i]).astype(f4) for i in range(3)]))(X - H[0], Y - H[1], Z - H[2])) # una forma girata: il punto C di prima va in H
def macchie(base, L, k=30.): # schizzi: (centro, raggio, colore)
    def c(P):
        q = base(P); n = fr(P + 1, k) - .5
        for a, r, h in L: q = mx(q, h, sm(r, r * .72, np.linalg.norm(P - A3(*a), axis=1) + r * .7 * n))
        return q
    return c
def stelle(h, h2, passo=.085): # la fodera del mantello: stelle d'oro di due misure
    def c(P):
        u, v = np.arctan2(P[:, 0], -P[:, 2] + .2) * .42 / passo, P[:, 1] / passo; i, j = np.floor(u), np.floor(v); hs = lambda s: np.modf(np.abs(np.sin(i * 127.1 + j * 311.7 + s) * 43758.5453))[0]; x, y = u - i - .30 - .4 * hs(1.), v - j - .30 - .4 * hs(2.); a = np.arctan2(x, y); r = np.hypot(x, y); R = (.13 + .13 * hs(3.)) * (.62 + .38 * np.abs(np.cos(a * 2.5)) ** 1.5); return mx(panno(h, .15)(P), h2, sm(.02, -.01, r - R) * (hs(4.) > .22))
    return c
def paillettes(h, h2, d=.0105): # lustrini: dischetti in file sfalsate, ognuno girato un po' a modo suo
    def celle(P): v = P[:, 1] / (d * .80); j = np.floor(v); u = np.arctan2(P[:, 0], P[:, 2]) * .125 / d + .5 * (j % 2); i = np.floor(u); q = lambda s: np.modf(np.abs(np.sin(i * 127.1 + j * 311.7 + s) * 43758.5453))[0]; return u - i - .5, v - j - .5, q
    def c(P): x, y, q = celle(P); return mx(mx(tinta(h, len(P)) * (.62 + .60 * q(1.))[:, None], h2, .8 * (q(5.) > .80)), '#5c3710', .55 * sm(.40, .52, np.hypot(x, y)))
    def r(P): x, y, q = celle(P); return .0022 * ((q(2.) - .5) * x + (q(3.) - .5) * y)
    return c, r
OSSA_ = ('bacino', 'busto', 'testa', 'bracciod', 'braccios')
spalle_ = dict(investigatore=.5, mago=.0)
class Persona: # le parti e dove girano: vita, collo, spalla destra (x < 0), spalla sinistra
    def __init__(s, alto, vita, collo, sd, ss): s.alto, s.perni, s.P = alto, [(0, 0, 0), vita, collo, sd, ss], []
    def parte(s, *a, **k): s.P.append(Parte(*a, **k)); return s
STIVALE, CUOIO = '#17161c', '#5a3520'
# ================= IL CONTE =================
NERO, CAMICIA, ORO_ = '#1b1a20', '#eceae4', '#dfae4a'
def conte_corpo(): return mucchio([('e', (0, .98, .055), (.285, .30, .265)), ('e', (0, 1.16, .0), (.215, .17, .165)), ('c', (0, 1.215, -.010), (.20, 1.205, -.020), .085, .072), ('e', (0, .78, .0), (.235, .17, .195))], .09)
def conte_busto():
    co = conte_corpo(); XE = linea([.5, .64, .76, .88, 1.0, 1.12, 1.24, 1.34], [.30, .225, .165, .120, .102, .105, .090, .06]); XL = linea([.80, .90, 1.0, 1.12, 1.24, 1.34], [.15, .165, .185, .195, .165, .10]); g, r = giacca(co, XE, XL, lambda x, y, z: .675 - .10 * np.clip(-z, 0, .25) - y, .026, .84, 1.335, .012)
    gi = lambda X, Y, Z: tag(co(X, Y, Z) - .010 + .002 * (np.abs(X) < .004), np.maximum(.715 - .35 * np.maximum(.06 - np.abs(X), 0) - Y, -.05 - Z), .006); nx = linea([.97, 1.0, 1.08, 1.18, 1.27, 1.34], [-.02, .022, .098, .150, .145, .105])
    def tov(X, Y, Z): a = np.arctan2(X, 1.44 - Y); return tag(co(X, Y, Z) - .056 - .010 * cresta(a * 3.1 + .12) * sm(1.34, 1.18, Y), np.maximum(np.abs(X) - nx(Y), -.0 - Z), .007)
    def nodo(X, Y, Z): x = np.abs(X); return np.minimum(toro(X, Y, Z, (0, 1.318, -.005), (0, 1, .22), .088, .024) - .004 * cresta(np.arctan2(X, Z) * 6), fus(ellr(x, Y, Z, (.105, 1.375, -.095), (vN(A3(.55, .80, -.25)), vN(A3(.80, -.55, 0)), vN(A3(-.137, -.2, -.97))), (.068, .030, .020)), ell_(X, Y, Z, (0, 1.325, -.108), (.032, .030, .026)), .03))
    pz = righe('#34323c', '#77737f', .020, .10); L = dict(camicia=(lambda X, Y, Z: co(X, Y, Z) - .004, lambda P: np.where((P[:, 1] < .90)[:, None], pz(P), tinta(CAMICIA, len(P))), .25), gile=(gi, panno('#d9c79c', .2), .35, trama), giacca=(g, velluto('#701a29'), .22, lambda P: .0008 * fr(P, 300.)), raso=(r, panno('#2b0d16', .1), .62), tovagliolo=(tov, panno('#f6f3ec', .06), .15, trama), nodo=(nodo, panno('#f6f3ec', .06), .15), bottoni=(bottoni(co, [(0, y) for y in (.955, .895, .835, .775)], .0125, .012), ORO_, 1.)); return co, L
def conte_gambe(H=(.105, .72, .0), K=(.130, .40, .025), A=(.130, .105, -.01), bac=((0, .78, 0), (.232, .165, .192)), seduto=False):
    t, s = scarpe((A[0], 0, A[2]), .25, .98, .018); g = calzoni(H, K, A, (.115, .082, .066), bac); return dict(calzoni=(g, righe('#34323c', '#77737f', .020, .10), .2, trama), scarpe=(t, lambda P: mx(tinta('#16151a', len(P)), '#e9e4d8', (P[:, 1] > .058 * .98) | (P[:, 2] < A[2] + .030)), lambda P: np.where((P[:, 1] > .057) | (P[:, 2] < A[2] + .030), .2, .9)), suole=(s, '#241a16', .3))
def calice(C, A): return lambda X, Y, Z: tornio(X, Y, Z, A3(*C) - vN(A3(*A)) * .066, A, [(0, .036), (.004, .036), (.010, .014), (.016, .0075), (.030, .010), (.045, .0065), (.092, .0065), (.100, .016), (.112, .034), (.130, .0445), (.155, .0465), (.180, .0425), (.186, .0420)])
def vino(C, A): return lambda X, Y, Z: tornio(X, Y, Z, A3(*C) - vN(A3(*A)) * .066, A, [(.17, .0385), (.1885, .0385)])
@persona
def conte():
    p = Persona(1.66, (0, .78, 0), (0, 1.30, -.01), (-.235, 1.20, -.015), (.235, 1.20, -.015)); T, L = testa_conte((0, 1.500, .030), rol=-.05); p.capo, p.viso, p.giro = T.C, T.R[:, 2], T.R; L['collo'] = (collo_((0, 1.40, -.01), (0, 1.27, -.02), .070, .088), T.q['pelle'], .3); p.parte('testa', L, (-.24, 1.25, -.22), (.24, 1.74, .26), .0022, 1700, 2.0); co, L = conte_busto(); p.parte('busto', L, (-.38, .56, -.34), (.38, 1.46, .42), .0045, 950, .9)
    S, E, W = p.perni[3], (-.405, 1.03, .075), (-.375, 1.245, .195); C, A = (-.352, 1.318, .232), (.04, 1, .02); m = manica(S, E, W, (.082, .068, .056), .008); p.parte('braccio', dict(manica=(m, velluto('#701a29'), .22), polso=(polsino(E, W, .047), CAMICIA, .25), mano=(presa(C, A, W, -1, .0075), T.q['pelle'], .3), calice=(calice(C, A), '#e6b954', 1.), vino=(vino(C, A), '#6a1020', .9)), (-.50, .92, -.12), (-.14, 1.50, .32), .003, 720, .95, 3)
    S, E, W = p.perni[4], (.420, 1.000, .030), (.330, .925, .235); D = (-.80, .05, .22); p.parte('braccio', dict(manica=(manica(S, E, W, (.082, .068, .056), .008), velluto('#701a29'), .22), polso=(polsino(E, W, .047), CAMICIA, .25), mano=(aperta(A3(*W) + vN(A3(*W) - A3(*E)) * .030, D, (.25, .15, .95), -1, .22), T.q['pelle'], .3)), (.14, .80, -.12), (.52, 1.30, .42), .003, 560, .9, 4)
    return p.parte('gambe', conte_gambe(), (-.30, -.02, -.24), (.30, .98, .28), .0045, 520, .7)
@persona
def conte_giu(): # a tavola, addormentato con la guancia sul budino: sedia a y 0,46, tavolo a 0,76 (il bordo a z = 0,28)
    R = rot(.06, 1.02, -.10); H, C0 = A3(0, .60, -.03), A3(0, .78, 0); g = lambda q: H + R @ (A3(*q) - C0); p = Persona(1.16, tuple(H), (.045, .935, .50), tuple(g((-.235, 1.20, -.015))), tuple(g((.235, 1.20, -.015)))); HC = A3(-.062, .946, .588); T, L = testa_conte(HC, yaw=.10, pit=-.06, rol=1.36, dorme=True); nb = g((0, 1.30, -.01)); p.capo, p.viso, p.giro = T.C, T.R[:, 2], T.R; L['collo'] = (collo_(HC - T.R[:, 1] * .115, nb, .074, .092), T.q['pelle'], .3)
    bu = (-.062, .76, .605); L['budino'] = (lambda X, Y, Z: tornio(X, Y, Z, A3(*bu) + A3(0, .012, 0), (0, 1, 0), [(0, .128), (.006, .130), (.030, .120), (.060, .106), (.078, .092), (.088, .070), (.0885, 0.)]) - .004 * cresta(np.arctan2(X - bu[0], Z - bu[2]) * 12 / TAU), lambda P: mx(tinta('#f0cf8a', len(P)), '#8a4312', sm(.825, .838, P[:, 1] + .010 * np.sin(np.arctan2(P[:, 0] - bu[0], P[:, 2] - bu[2]) * 9))), .7); L['piatto'] = (lambda X, Y, Z: tornio(X, Y, Z, bu, (0, 1, 0), [(0, .10), (.004, .125), (.012, .172), (.017, .186), (.0175, 0.)]), lambda P: mx(tinta('#f3f0ea', len(P)), '#c9a04a', (np.hypot(P[:, 0] - bu[0], P[:, 2] - bu[2]) > .172)), .8)
    p.parte('testa', L, (-.32, .74, .34), (.22, 1.14, .86), .0022, 1700, 2.0); co, L = conte_busto(); L = {k: (muove(q[0], H, R, C0),) + tuple(q[1:]) for k, q in L.items()}; lo = lambda f: (lambda P: f((P - H) @ R + C0)) # i colori seguono il corpo
    L = {k: (q[0], q[1] if isinstance(q[1], str) else lo(q[1])) + tuple(lo(z) if callable(z) else z for z in q[2:]) for k, q in L.items()}; p.parte('busto', L, (-.42, .36, -.36), (.42, 1.16, .70), .0045, 950, .9)
    for e, S, E, W, k in ((-1, p.perni[3], (-.415, .835, .36), (-.335, .808, .60), 3), (1, p.perni[4], (.400, .835, .38), (.300, .808, .62), 4)): D = vN(A3(*W) - A3(*E)); p.parte('braccio', dict(manica=(manica(S, E, W, (.082, .070, .056), .008), velluto('#701a29'), .22), polso=(polsino(E, W, .047), CAMICIA, .25), mano=(aperta(A3(*W) + D * .030 + A3(0, -.008, 0), D + A3(-.15 * e, -.06, .1), (0, 1, .05), -e, .16), T.q['pelle'], .3)), (min(e * .10, e * .54), .70, .0), (max(e * .10, e * .54), 1.12, .86), .003, 520, .9, k)
    return p.parte('gambe', conte_gambe((.11, .55, .02), (.155, .53, .40), (.160, .105, .385), ((0, .60, -.03), (.240, .165, .215))), (-.32, -.02, -.30), (.32, .80, .68), .0045, 520, .7)
# ================= IL MAGGIORDOMO =================
@persona
def maggiordomo():
    p = Persona(1.97, (0, 1.10, 0), (0, 1.57, -.01), (-.172, 1.530, -.012), (.172, 1.530, -.012)); T, L = testa_maggiordomo((0, 1.800, .035), hs_ := 0) if False else testa_maggiordomo((0, 1.800, .035)); p.capo, p.viso, p.giro = T.C, T.R[:, 2], T.R; L['collo'] = (collo_((0, 1.68, -.005), (0, 1.53, -.015), .050, .056), T.q['pelle'], .3); L['colletto'] = (lambda X, Y, Z: np.minimum(tag(cap_(X, Y, Z, (0, 1.70, .0), (0, 1.50, -.014), .058, .062), np.maximum(1.545 - Y, Y - 1.622), .004), tag(cap_(X, Y, Z, (0, 1.70, .0), (0, 1.50, -.014), .066, .070), np.maximum(np.maximum(np.abs(np.abs(X) - .026) + np.abs(Y - 1.608) * .9 - .024, -Z), 0 * X - .1), .004)), '#f6f4ef', .3); p.parte('testa', L, (-.20, 1.50, -.20), (.20, 2.00, .24), .0022, 1600, 1.9)
    co = mucchio([('e', (0, 1.39, .0), (.152, .20, .108)), ('e', (0, 1.19, .0), (.120, .18, .090)), ('c', (0, 1.525, -.012), (.142, 1.518, -.016), .062, .056), ('e', (0, 1.05, -.005), (.142, .14, .108))], .07); XE = linea([1.0, 1.10, 1.18, 1.28, 1.40, 1.50, 1.57], [.125, .085, .066, .058, .066, .056, .038]); XL = linea([1.20, 1.28, 1.38, 1.47, 1.55], [.085, .098, .118, .108, .070]); g, r = giacca(co, XE, XL, lambda x, y, z: 1.095 + .03 * sm(.10, .0, z) * 0 - y, .016, 1.19, 1.575, .008)
    def code(X, Y, Z): t = np.clip((1.16 - Y) / .58, 0, 1); x = np.abs(X); z = -.108 - .030 * t + .30 * x * x; w = .135 - .050 * t; return tag(np.abs(Z - z) - .012 - .004 * onda(x * 14), np.maximum(np.maximum(.006 + .010 * t - x, x - w), np.maximum(Y - 1.17, .585 + .25 * x - Y)), .007)
    gi = lambda X, Y, Z: tag(co(X, Y, Z) - .008, np.maximum(np.maximum(1.055 - .30 * np.maximum(.05 - np.abs(X), 0) - Y, Y - (1.30 + 1.5 * np.abs(X))), -.03 - Z), .005); zc = pelle_z(co, 0, 1.535)
    p.parte('busto', dict(camicia=(lambda X, Y, Z: co(X, Y, Z) - .003, lambda P: np.where((P[:, 1] < 1.16)[:, None], righe('#2b2b33', '#6c6b76', .016, .10)(P), tinta('#f6f4ef', len(P))), .3), gile=(gi, panno('#ece6d6', .1), .3, trama), giacca=(g, panno('#1d1d25', .25), .16, trama), code=(code, panno('#1d1d25', .25), .16, trama), raso=(r, '#101016', .65), papillon=(papillon(1.558, zc + .030, 1.), '#fbfaf6', .3), perle=(bottoni(co, [(0, 1.44), (0, 1.375), (0, 1.235), (0, 1.175), (0, 1.115)], .0075, .008), '#f3ead2', .9)), (-.24, .55, -.22), (.24, 1.64, .22), .004, 1000, .9)
    S, E, W = p.perni[3], (-.245, 1.275, -.020), (-.262, 1.418, .185); D = vN(A3(*W) - A3(*E)); TR = A3(-.268, 1.487, .290); vas = lambda X, Y, Z: tornio(X, Y, Z, TR, (0, 1, 0), [(0, .135), (.004, .165), (.011, .178), (.018, .184), (.021, .182), (.0215, .172), (.0216, 0.)]); clo = lambda X, Y, Z: np.minimum(tornio(X, Y, Z, TR + A3(0, .020, 0), (0, 1, 0), [(0, .124), (.006, .124), (.012, .116), (.045, .110), (.075, .092), (.098, .062), (.110, .028), (.113, .010), (.124, .007), (.130, .013), (.140, .014), (.149, .008), (.150, 0.)]), 9)
    p.parte('braccio', dict(manica=(manica(S, E, W, (.060, .047, .040), .006), panno('#1d1d25', .25), .16, trama), polso=(polsino(E, W, .035), '#f6f4ef', .3), mano=(aperta(A3(*W) + D * .022, (-.05, .22, .95), (0, -1, .22), 1, .10, .16), '#f7f5f0', .25), vassoio=(vas, '#c9cdd4', 1.), campana=(clo, '#d3d7de', 1.)), (-.47, 1.15, -.12), (-.06, 1.67, .50), .003, 800, .9, 3)
    S, E, W = p.perni[4], (.238, 1.280, -.030), (.085, 1.228, .135); M0, M1 = A3(.215, 1.285, .020), A3(.105, 1.245, .130)
    def telo(X, Y, Z): d = vN(M1 - M0); n = vN(np.cross(d, (0, 1, 0))); q = [X - M0[0], Y - M0[1], Z - M0[2]]; u = q[0] * d[0] + q[1] * d[1] + q[2] * d[2]; v = q[0] * n[0] + q[1] * n[1] + q[2] * n[2]; l = np.linalg.norm(M1 - M0); pg = .007 * onda(u * 30 + .6) * sm(1.27, 1.10, Y); d_ = np.maximum(np.abs(v - .018) - .050 + .10 * np.clip(1.28 - Y, 0, .12) - pg, np.maximum(np.abs(u - l / 2) - l / 2 - .006, np.maximum(1.005 - Y, Y - 1.325 + .9 * (v - .01) ** 2 * 14))); return d_ * .85
    p.parte('braccio', dict(manica=(manica(S, E, W, (.060, .047, .040), .006), panno('#1d1d25', .25), .16, trama), polso=(polsino(E, W, .035), '#f6f4ef', .3), mano=(aperta(A3(*W) + vN(A3(*W) - A3(*E)) * .020, vN(A3(*W) - A3(*E)) + A3(0, .1, .0), (.35, .3, .9), 1, .45), '#f7f5f0', .25), telo=(telo, panno('#fbfaf6', .05), .12, trama)), (-.08, .98, -.12), (.32, 1.62, .30), .003, 600, .85, 4)
    t, s = scarpe((.088, 0, -.010), .20, 1.02, .018); return p.parte('gambe', dict(calzoni=(calzoni((.076, 1.02, 0), (.083, .55, .015), (.088, .105, -.010), (.086, .062, .052), ((0, 1.05, -.005), (.140, .135, .106))), righe('#2b2b33', '#6c6b76', .016, .10), .18, trama), scarpe=(t, '#131318', .92), suole=(s, '#1d1613', .3)), (-.20, -.02, -.20), (.20, 1.20, .24), .0045, 480, .65)
# ================= LA CUOCA =================
@persona
def cuoca():
    p = Persona(1.50, (0, .84, 0), (0, 1.145, -.01), (-.198, 1.080, -.012), (.198, 1.080, -.012)); T, L = testa_cuoca((0, 1.335, .030)); p.capo, p.viso, p.giro = T.C, T.R[:, 2], T.R; L['collo'] = (collo_((0, 1.24, -.01), (0, 1.11, -.02), .062, .078), T.q['pelle'], .3); p.parte('testa', L, (-.25, 1.10, -.25), (.25, 1.76, .24), .0022, 1700, 1.9)
    go = gonna([.27, .40, .60, .78, .90], [.315, .300, .275, .250, .20], .92, 13, .10, 0, .03); bu = mucchio([('e', (0, 1.0, .05), (.198, .13, .172)), ('e', (0, .82, .045), (.245, .20, .225)), ('c', (0, 1.09, -.010), (.168, 1.078, -.018), .078, .064)], .09); co = lambda X, Y, Z: fus(bu(X, Y, Z), go(X, Y, Z), .05)
    def gre(X, Y, Z): a = np.abs(np.arctan2(X, Z + .02)); x = np.abs(X); b = co(X, Y, Z); su = np.maximum(np.maximum(x - .115, .86 - Y), Y - 1.085 + .25 * x); giu = np.maximum(np.maximum(a - 1.22, .375 + .05 * np.cos(a * 2.2) - Y), Y - .895); return tag(b - .010, np.maximum(np.minimum(su, giu), -.02 - Z), .005)
    lacci = lambda X, Y, Z: np.minimum(tag(co(X, Y, Z) - .014, np.abs(Y - .880) - .017, .004), np.minimum(ellr(np.abs(X), Y, Z, (.060, .885, -.255), ((.94, -.2, .2), (.2, .97, 0), (-.2, 0, .97)), (.062, .030, .020)), cap_(np.abs(X), Y, Z, (.015, .875, -.245), (.055, .66, -.300), .016, .020))); ta = lambda X, Y, Z: tag(co(X, Y, Z) - .017, np.maximum(np.maximum(np.abs(X) - .085, np.abs(Y - .68) - .060), -Z), .005); bret = lambda X, Y, Z: tag(co(X, Y, Z) - .016, np.maximum(np.abs(np.abs(X) - .10 - .10 * (Y - 1.07)) - .019, 1.055 - Y), .004)
    abito = lambda P: mx(mx(panno('#dfe5ec', .08)(P), '#3c62a0', (np.abs((np.arctan2(P[:, 0], P[:, 2] + .02) * .25 / .030) % 1 - .5) < .26) * .92), '#fbfaf6', .75 * sm(.60, .74, fr(P + 6, 11.)) * sm(.5, .9, P[:, 1])); bia = macchie(panno('#f4f1ea', .06), [((-.10, .74, .30), .030, '#c8622a'), ((-.145, .69, .29), .016, '#c8622a'), ((.13, .60, .33), .024, '#9c3b1e'), ((.05, .96, .24), .016, '#c8622a'), ((.17, .80, .27), .014, '#d9a02e')])
    col = lambda X, Y, Z: tag(toro(X, Y, Z, (0, 1.125, -.008), (0, 1, .25), .078, .026), -np.maximum(np.abs(X) - .012, -Z), .006); p.parte('busto', dict(abito=(co, abito, .15, trama), grembiule=(gre, bia, .12, trama), lacci=(lacci, panno('#f4f1ea', .06), .12), tasca=(ta, bia, .12, trama), bretelle=(bret, panno('#f4f1ea', .06), .12), colletto=(col, panno('#f4f1ea', .05), .15)), (-.36, .24, -.36), (.36, 1.19, .36), .0045, 1000, .95)
    sb = lambda e: (lambda X, Y, Z: tag(ell_(X, Y, Z, (e * .222, 1.058, -.008), (.088, .088, .086)) - .008 * cresta(np.arctan2(Y - 1.06, Z) * 2.2), (e * X) - .292 + .35 * (Y - 1.0), .010)); S, E, W = p.perni[3], (-.372, .925, .030), (-.352, 1.120, .150); C, A = (-.335, 1.190, .187), (-.16, .97, .16); A_ = vN(A3(*A)); q = A3(*C)
    me = lambda X, Y, Z: np.minimum(cap_(X, Y, Z, q - A_ * .10, q + A_ * .235, .0085, .0075), toro(X, Y, Z, q - A_ * .117, (1, 0, .2), .014, .0055)); cb = q + A_ * .262 + A3(0, 0, .040); cz = vN(A3(.05, .35, .93)); coppa = lambda X, Y, Z: tag(np.abs(np.sqrt((X - cb[0]) ** 2 + (Y - cb[1]) ** 2 + (Z - cb[2]) ** 2) - .056) - .006, (X - cb[0]) * cz[0] + (Y - cb[1]) * cz[1] + (Z - cb[2]) * cz[2] - .016, .004)
    p.parte('braccio', dict(sbuffo=(sb(-1), abito, .15), orlo=(polsino(S, E, .062, .50, .60), panno('#f4f1ea', .05), .15), braccio=(manica(S, E, W, (.060, .052, .036), .0), T.q['pelle'], .3), mano=(presa(C, A, W, -1, .009, 1.02), T.q['pelle'], .3), mestolo=(me, '#c4c8cf', 1.), coppa=(coppa, '#cdd1d8', 1.)), (-.46, .84, -.12), (-.13, 1.56, .34), .003, 760, .9, 3)
    S, E, W = p.perni[4], (.405, .905, -.030), (.292, .800, .110); p.parte('braccio', dict(sbuffo=(sb(1), abito, .15), orlo=(polsino(S, E, .062, .50, .60), panno('#f4f1ea', .05), .15), braccio=(manica(S, E, W, (.060, .052, .036), .0), T.q['pelle'], .3), mano=(aperta(A3(*W) + vN(A3(*W) - A3(*E)) * .012, (-.55, -.10, .70), (.75, .30, .60), 1, .75, .05), T.q['pelle'], .3)), (.13, .66, -.14), (.50, 1.16, .30), .003, 480, .85, 4)
    t, s = scarpe((.105, 0, .0), .28, .96, .024); return p.parte('gambe', dict(calze=(lambda X, Y, Z: cap_(np.abs(X), Y, Z, (.095, .46, .01), (.105, .09, -.005), .062, .046), righe('#b8303a', '#f0e9dc', .034, .5, 1), .15), zoccoli=(t, '#7a4a26', .5), suole=(s, '#c79a62', .3)), (-.20, -.02, -.12), (.20, .50, .26), .0045, 380, .6)
# ================= LA DIVA =================
@persona
def diva():
    p = Persona(1.75, (0, 1.05, 0), (0, 1.385, -.008), (-.150, 1.325, -.010), (.150, 1.325, -.010)); T, L = testa_diva((0, 1.600, .020)); sk = T.q['pelle']; p.capo, p.viso, p.giro = T.C, T.R[:, 2], T.R; L['collo'] = (collo_((0, 1.49, -.006), (0, 1.35, -.014), .043, .052), sk, .35); p.parte('testa', L, (-.20, 1.34, -.20), (.24, 1.98, .22), .0022, 1700, 1.9)
    co = mucchio([('e', (0, 1.225, .0), (.126, .140, .090)), ('e', (.052, 1.215, .048), (.062, .060, .056)), ('e', (0, 1.06, .0), (.100, .14, .080)), ('e', (0, .915, -.008), (.150, .15, .122)), ('c', (0, 1.335, -.012), (.120, 1.322, -.012), .050, .046)], .06); go = gonna([.47, .60, .75, .88], [.168, .160, .158, .152], .84, 9, .05); sci = lambda X, Y, Z: 1.262 + .9 * np.maximum(np.abs(X) - .060, 0) - .75 * np.maximum(.060 - np.abs(X), 0) * (Z > 0) - .03 * (Z < 0)
    ab = lambda X, Y, Z: fus(tag(co(X, Y, Z) - .010, Y - sci(X, Y, Z), .006), go(X, Y, Z), .04); pc, pr = paillettes('#d9a23a', '#fff0c0')
    def fr_(y0, y1, sp): return lambda X, Y, Z: (lambda th, b: np.maximum(b - sp - .010 * np.clip((y1 - Y) / (y1 - y0), 0, 1), np.maximum(y0 - Y, Y - y1)))(np.arctan2(X, Z), fus(co(X, Y, Z) - .010, gonna([.30, .47, .60, .75, .88], [.176, .168, .160, .158, .152], .84, 9, .05)(X, Y, Z), .04))
    fg = lambda P: tinta('#c98d2c', len(P)) * (.55 + .70 * onda(np.arctan2(P[:, 0], P[:, 2]) * 13))[:, None]; fl = lambda P: .0042 * onda(np.arctan2(P[:, 0], P[:, 2]) * 13); br = lambda X, Y, Z: tag(co(X, Y, Z) - .008, np.maximum(np.abs(np.abs(X) - .078) - .009, 1.25 - Y), .003)
    Q = curva([(.050, 1.385, -.030), (.066, 1.34, .035), (.050, 1.24, .125), (.022, 1.10, .118), (0, 1.045, .108)], 60); pe = lambda X, Y, Z: np.minimum.reduce([np.sqrt((np.abs(X) - a) ** 2 + (Y - b) ** 2 + (Z - c) ** 2) - .0092 for a, b, c in Q[::3]]); Q2 = curva([(.046, 1.395, -.030), (.060, 1.355, .035), (.034, 1.29, .088), (0, 1.268, .094)], 40); pe2 = lambda X, Y, Z: np.minimum.reduce([np.sqrt((np.abs(X) - a) ** 2 + (Y - b) ** 2 + (Z - c) ** 2) - .0094 for a, b, c in Q2[::4]])
    p.parte('busto', dict(pelle=(co, sk, .35), abito=(ab, pc, .80, pr), frangia=(fr_(.335, .475, .004), fg, .6, fl), frangia2=(fr_(.545, .615, .014), fg, .6, fl), frangia3=(fr_(.755, .815, .012), fg, .6, fl), spalline=(br, ORO_, 1.), perle=(pe, '#f4ead8', .55), perle2=(pe2, '#f4ead8', .55)), (-.24, .30, -.20), (.24, 1.42, .22), .0036, 1150, .95)
    gu = '#0e5c50'; S, E, W = p.perni[3], (-.262, 1.112, .000), (-.292, 1.245, .145); C, A = (-.305, 1.302, .190), (-.62, .78, .05); q = A3(*C); pf = q + vN(A3(*A)) * .045
    def guanto(E, W): return lambda X, Y, Z: tag(fus(cap_(X, Y, Z, S_(E), E, .049, .0425), cap_(X, Y, Z, E, W, .0425, .0305), .03) - .0015 * cresta(lungo(X, Y, Z, E, W) * 7), .42 - lungo(X, Y, Z, S_(E), E) - 9. * (lungo(X, Y, Z, E, W) > .02), .004)
    S_ = lambda E: p.perni[3] if E[0] < 0 else p.perni[4]; pl = []
    for i in range(9): a = math.radians(-120 + 15.5 * i); d = A3(math.sin(a), math.cos(a), -.05 - .03 * (i % 2)); pl.append((pf + d * .02, pf + d * (.17 + .02 * (i % 2)), pf + d * (.285 + .02 * (i % 2)) + A3(0, -.012, .030), d))
    def vent(X, Y, Z):
        D = None
        for a, b, c, d in pl: z = (Z - pf[2]) * 2.1 + pf[2]; k = lambda v: A3(v[0], v[1], (v[2] - pf[2]) * 2.1 + pf[2]); u = catena(X, Y, z, [k(a), k(a + (b - a) * .5), k(b), k(c)], [.010, .040, .052, .020], .02); D = u if D is None else np.minimum(D, u)
        return D * .75
    def barbe(P): # le barbe delle penne, nel rilievo
        u = np.stack([((P - a) @ np.cross(d, (0, 0, 1)), (P - a) @ d) for a, b, c, d in pl]); k = np.argmin(np.abs(u[:, 0]) + 9 * (u[:, 1] < 0), 0); w = np.take_along_axis(u, k[None, None], 0)[0]; return .0026 * onda(np.abs(w[0]) * 62 - w[1] * 46)
    st = lambda X, Y, Z: cap_(X, Y, Z, q - vN(A3(*A)) * .060, pf, .009, .012)
    def costa(P): u = np.stack([np.abs((P - a) @ np.cross(d, (0, 0, 1))) + 9 * ((P - a) @ d < 0) + .012 * np.clip((P - a) @ d / .24, 0, 1) for a, b, c, d in pl]); return sm(.0165, .0105, u.min(0)) * (P[:, 2] > pf[2])
    cf0 = lambda P: mx(tinta('#f6ead0', len(P)) * (.80 + .28 * fr(P * np.array([1, 1, .3]), 150.))[:, None], '#e2a33c', sm(.20, .31, np.linalg.norm(P - pf, axis=1)) * .75); cf = lambda P: mx(cf0(P), '#c98f2e', costa(P) * .9)
    p.parte('braccio', dict(pelle=(manica(S, E, W, (.046, .038, .026), 0.), sk, .35), guanto=(guanto(E, W), gu, .62), mano=(presa(C, A, W, -1, .010, .90), gu, .62), piume=(vent, cf, .12, barbe), stecche=(st, ORO_, 1.)), (-.68, 1.0, -.10), (-.06, 1.66, .36), .0028, 820, .9, 3)
    S, E, W = p.perni[4], (.300, 1.095, -.035), (.172, .965, .060); p.parte('braccio', dict(pelle=(manica(S, E, W, (.046, .038, .026), 0.), sk, .35), guanto=(guanto(E, W), gu, .62), mano=(aperta(A3(*W) + vN(A3(*W) - A3(*E)) * .008, (-.38, -.55, .62), (.80, .15, .50), 1, .28, .10, .90), gu, .62), bracciale=(lambda X, Y, Z: np.minimum(toro(X, Y, Z, A3(*E) + (A3(*W) - A3(*E)) * .82, A3(*W) - A3(*E), .032, .007), 9), ORO_, 1.)), (.09, .78, -.14), (.37, 1.39, .22), .0028, 520, .85, 4)
    t, s = scarpe((.062, 0, -.015), .16, .86, .060, -.03, 1.); gm = lambda X, Y, Z: fus(cap_(np.abs(X), Y, Z, (.066, .62, .0), (.066, .44, .006), .068, .050), cap_(np.abs(X), Y, Z, (.066, .40, -.004), (.062, .095, -.015), .049, .027), .04); cin = lambda X, Y, Z: toro(np.abs(X), Y, Z, (.062, .105, -.008), (0, 1, .25), .028, .0055); return p.parte('gambe', dict(gambe=(gm, lambda P: tinta(sk, len(P)) * 1.06, .5), scarpe=(t, ORO_, 1.), suole=(s, '#8a5a1c', .5), cinturini=(cin, ORO_, 1.)), (-.17, -.02, -.12), (.17, .66, .22), .0036, 420, .6)
# ================= IL MAGO =================
@persona
def mago():
    p = Persona(1.81, (0, 1.0, 0), (0, 1.43, -.01), (-.178, 1.392, -.012), (.178, 1.392, -.012)); T, L = testa_mago((0, 1.645, .030)); p.capo, p.viso, p.giro = T.C, T.R[:, 2], T.R; L['collo'] = (collo_((0, 1.53, -.005), (0, 1.39, -.015), .050, .058), T.q['pelle'], .3); L['colletto'] = (lambda X, Y, Z: tag(cap_(X, Y, Z, (0, 1.56, .0), (0, 1.37, -.014), .058, .064), np.maximum(1.405 - Y, Y - 1.468), .004), '#f6f4ef', .3); p.parte('testa', L, (-.22, 1.36, -.24), (.22, 1.96, .26), .0022, 1600, 1.9)
    co = mucchio([('e', (0, 1.26, .0), (.155, .20, .110)), ('e', (0, 1.07, .0), (.122, .17, .092)), ('c', (0, 1.390, -.012), (.146, 1.380, -.016), .062, .056), ('e', (0, .93, -.005), (.146, .13, .108))], .07); XE = linea([.86, .96, 1.06, 1.16, 1.28, 1.38, 1.44], [.11, .068, .040, .044, .058, .050, .036]); XL = linea([1.06, 1.15, 1.25, 1.34, 1.42], [.062, .090, .112, .104, .066]); g, r = giacca(co, XE, XL, lambda x, y, z: .865 - y, .016, 1.05, 1.445, .008); zc = pelle_z(co, 0, 1.40); ro = (.108, 1.288, pelle_z(co, .108, 1.288) + .040)
    gi = lambda X, Y, Z: tag(co(X, Y, Z) - .008, np.maximum(np.maximum(.925 - .30 * np.maximum(.05 - np.abs(X), 0) - Y, Y - (1.20 + 1.5 * np.abs(X))), -.03 - Z), .005); rosa = lambda X, Y, Z: ell_(X, Y, Z, ro, (.026, .026, .019)) - .005 * onda(np.hypot(X - ro[0], Y - ro[1]) * 90 + np.arctan2(Y - ro[1], X - ro[0]))
    p.parte('busto', dict(camicia=(lambda X, Y, Z: co(X, Y, Z) - .003, lambda P: np.where((P[:, 1] < 1.04)[:, None], panno('#221c30', .25)(P), tinta('#f6f4ef', len(P))), .3), gile=(gi, lambda P: mx(panno('#7c1d4c', .15)(P), '#c9578a', .5 * (onda(P[:, 0] * 40) * onda(P[:, 1] * 40) > .55)), .4, trama), giacca=(g, panno('#221c30', .25), .2, trama), raso=(r, '#120f1a', .65), papillon=(papillon(1.428, zc + .030, 1.), '#fbfaf6', .3), bottoni=(bottoni(co, [(0, 1.10), (0, 1.04), (0, .98)], .0080, .008), ORO_, 1.), rosa=(rosa, '#c8202e', .35)), (-.24, .82, -.18), (.24, 1.50, .20), .004, 800, .85)
    HM = A3(.470, 1.125, .205)
    def man(X, Y, Z, lato=None): # il mantello: una campana aperta davanti; la mano sinistra ne tira fuori un lembo
        th = np.arctan2(X, Z + .03); t = np.clip((1.425 - Y) / 1.14, 0, 1); ro_ = np.hypot(X, (Z + .03) / .86); at = np.abs(th); gr = t ** .8; R = .185 + .235 * t ** .75 + .030 * gr * np.cos(th * 9 + .8 * np.sin(Y * 3)) + .012 * gr * np.cos(th * 17 + 1); ti = np.exp(-((th - 1.20) / .42) ** 2) * np.exp(-((Y - 1.10) / .34) ** 2); R = R + .225 * ti; ao = np.where(th > 0, np.interp(Y, (.28, .8, 1.12, 1.30, 1.42), (1.00, 1.06, 1.16, .85, .42)), np.interp(Y, (.28, .8, 1.12, 1.30, 1.42), (.95, 1.00, .98, .80, .42))).astype(f4); d = (ro_ - R) * .80
        return d if lato else tag(np.abs(d) - .0085, np.maximum(np.maximum((ao - at) * .25, .285 - Y), Y - 1.425), .005)
    def col(X, Y, Z): th = np.arctan2(X, Z + .02); t = np.clip((Y - 1.39) / .20, 0, 1); R = .125 + .085 * t; at = np.abs(th); return tag(np.abs(np.hypot(X, (Z + .02) / .95) - R) * .85 - .008, np.maximum(np.maximum((1.00 + .75 * t - at) * .15, 1.385 - Y), Y - 1.60 + .05 * np.cos(th)), .005)
    fuori, dentro = panno('#1a2558', .2), stelle('#3b2f8c', '#f2c75a'); cm = lambda P: np.where((man(*P.T, lato=1) > -.001)[:, None], fuori(P), dentro(P)); cc = lambda P: np.where((np.hypot(P[:, 0], (P[:, 2] + .02) / .95) > .125 + .085 * np.clip((P[:, 1] - 1.39) / .20, 0, 1))[:, None], fuori(P), dentro(P)); fib = (0, 1.395, pelle_z(co, 0, 1.395) + .010)
    p.parte('mantello', dict(mantello=(man, cm, .30), colletto=(col, cc, .30)), (-.62, .26, -.52), (.78, 1.62, .46), .0042, 950, .85); p.mano_s = HM
    S, E, W = p.perni[3], (-.300, 1.195, .085), (-.280, 1.410, .200); C, A = (-.268, 1.478, .232), (-.30, .86, .40); A_ = vN(A3(*A)); q = A3(*C); ba = lambda X, Y, Z: cap_(X, Y, Z, q - A_ * .075, q + A_ * .285, .0088, .0088); bc = lambda P: mx(tinta('#16131c', len(P)), '#f7f4ec', ((P - q) @ A_ > .235) | ((P - q) @ A_ < -.045)); so = panno('#221c30', .25)
    p.parte('braccio', dict(manica=(manica(S, E, W, (.060, .048, .041), .006), so, .2, trama), polso=(polsino(E, W, .036), '#f6f4ef', .3), mano=(presa(C, A, W, -1, .009, 1.), '#f7f5f0', .25), bacchetta=(ba, bc, .8)), (-.42, 1.08, -.10), (-.10, 1.78, .40), .003, 560, .85, 3)
    S, E, W = p.perni[4], (.340, 1.180, .040), (.425, 1.118, .180); p.parte('braccio', dict(manica=(manica(S, E, W, (.060, .048, .041), .006), so, .2, trama), polso=(polsino(E, W, .036), '#f6f4ef', .3), mano=(presa(HM, (.15, .95, -.25), W, 1, .008, 1.), '#f7f5f0', .25)), (.10, 1.02, -.10), (.56, 1.47, .30), .003, 460, .8, 4)
    t, s = scarpe((.100, 0, -.012), .22, 1.0, .018); return p.parte('gambe', dict(calzoni=(calzoni((.080, .90, 0), (.094, .49, .02), (.100, .105, -.012), (.086, .062, .052), ((0, .93, -.005), (.144, .125, .106))), panno('#221c30', .25), .2, trama), scarpe=(t, '#121018', .95), suole=(s, '#1d1613', .3)), (-.22, -.02, -.20), (.22, 1.08, .24), .0045, 440, .6)
# ================= IL CAPITANO =================
@persona
def capitano():
    p = Persona(1.73, (0, .92, 0), (0, 1.36, -.01), (-.212, 1.305, -.018), (.212, 1.305, -.018)); T, L = testa_capitano((0, 1.555, .035)); p.capo, p.viso, p.giro = T.C, T.R[:, 2], T.R; L['collo'] = (collo_((0, 1.45, -.01), (0, 1.32, -.02), .062, .074), T.q['pelle'], .3); p.parte('testa', L, (-.24, 1.30, -.24), (.24, 1.80, .32), .0022, 1750, 1.9)
    co = mucchio([('e', (0, 1.18, .010), (.200, .20, .150)), ('e', (0, 1.0, .030), (.192, .19, .170)), ('c', (0, 1.305, -.014), (.176, 1.292, -.020), .078, .068), ('e', (0, .88, .0), (.188, .15, .150))], .08); go = gonna([.655, .78, .90, 1.0], [.235, .222, .208, .19], .84, 7, .04); cg = lambda X, Y, Z: fus(co(X, Y, Z) - .020, go(X, Y, Z), .05)
    def cap(X, Y, Z): b = cg(X, Y, Z); ap = np.where(Z > 0, np.interp(Y, (1.20, 1.27, 1.36), (-.05, .030, .080)) - np.abs(X + .0), -.3).astype(f4); return tag(b + .004 * np.exp(-((X + .070 - .03 * (Y - 1.0)) / .006) ** 2) * (Z > 0) * (Y < 1.20), ap, .008)
    XL = linea([1.10, 1.17, 1.24, 1.31, 1.37], [.060, .120, .165, .150, .105]); rev = lambda X, Y, Z: (lambda x: tag(cg(X, Y, Z) - .013 - .008 * sm(-.05, 0, x - XL(Y)), np.maximum(np.maximum(np.interp(Y, (1.08, 1.20, 1.27, 1.36), (.030, -.01, .034, .084)).astype(f4) - x, x - XL(Y)), np.maximum(np.maximum(1.10 - Y, Y - 1.355), -Z)), .006))(np.abs(X)); bav = lambda X, Y, Z: tag(toro(X, Y, Z, (0, 1.345, -.030), (0, 1, .35), .112, .030), -np.maximum(np.abs(X) - .070, -Z), .01); mag = lambda X, Y, Z: np.minimum(tag(cap_(X, Y, Z, (0, 1.46, -.005), (0, 1.28, -.02), .084, .100), np.maximum(1.25 - Y, Y - 1.395), .012) - .004 * onda(np.arctan2(X, Z) * 9), co(X, Y, Z) - .006)
    pat = lambda X, Y, Z: tag(cg(X, Y, Z) - .010, np.maximum(np.maximum(np.abs(np.abs(X) - .140) - .052, np.abs(Y - .895 - .10 * (np.abs(X) - .14)) - .018), -Z), .004); blu = panno('#1f2c52', .25); bt = [(e * (.074 + .012 * i), 1.155 - .082 * i) for i in range(4) for e in (-1, 1)]
    p.parte('busto', dict(maglia=(mag, panno('#f1eee6', .1), .12, lambda P: .0012 * onda(np.arctan2(P[:, 0], P[:, 2]) * 14)), giaccone=(cap, blu, .16, trama), rever=(rev, blu, .18, trama), bavero=(bav, blu, .16, trama), pattine=(pat, blu, .16, trama), bottoni=(bottoni(cg, bt, .0135, .002), '#e2b04a', 1.)), (-.32, .62, -.26), (.32, 1.43, .28), .0042, 1000, .95)
    S, E, W = p.perni[3], (-.345, 1.075, -.030), (-.372, .860, .085); D = vN(A3(*W) - A3(*E)); gal = lambda E, W: (lambda X, Y, Z: np.minimum.reduce([tag(cap_(X, Y, Z, E, A3(*E) + (A3(*W) - A3(*E)) * 1.3, .059 - .010 * a, .051 - .010 * a), np.abs(lungo(X, Y, Z, E, W) - a) * .24 - .006, .002) for a in (.80, .90)])); p.parte('braccio', dict(manica=(manica(S, E, W, (.080, .064, .054), .008), blu, .16, trama), galloni=(gal(E, W), '#e2b04a', 1.), mano=(aperta(A3(*W) + D * .018, D + A3(.10, -.1, .25), (-.90, .1, .15), -1, .80, .03, 1.04), T.q['pelle'], .3)), (-.50, .64, -.16), (-.12, 1.40, .26), .0032, 560, .85, 3)
    S, E, W = p.perni[4], (.350, 1.080, -.060), (.268, .905, .065); p.parte('braccio', dict(manica=(manica(S, E, W, (.080, .064, .054), .008, .98), blu, .16, trama), galloni=(gal(E, W), '#e2b04a', 1.), mano=(aperta(A3(*W) + vN(A3(*W) - A3(*E)) * .018, vN(A3(*W) - A3(*E)) + A3(.02, -.25, .10), (.90, .1, .15), 1, .80, .03, 1.04), T.q['pelle'], .3)), (.08, .64, -.18), (.46, 1.40, .28), .0032, 560, .85, 4)
    t, s = scarpe((.122, 0, -.005), .24, 1.08, .020, .03); st = lambda X, Y, Z: tag(cap_(np.abs(X), Y, Z, (.118, .50, .010), (.122, .07, -.005), .078, .060) - .003 * cresta(Y * 11 + np.sin(np.arctan2(np.abs(X) - .12, Z) * 2) * .4), np.maximum(.045 - Y, Y - .385), .010); ri = lambda X, Y, Z: toro(np.abs(X), Y, Z, (.1188, .385, .007), (0, 1, 0), .072, .011); return p.parte('gambe', dict(calzoni=(calzoni((.095, .82, 0), (.116, .46, .02), (.120, .30, .005), (.098, .074, .068), ((0, .86, 0), (.180, .13, .145))), panno('#3a3f4e', .2), .15, trama), stivali=(st, '#1c1d24', .75), risvolti=(ri, '#2c2e38', .6), scarpe=(t, '#1c1d24', .78), suole=(s, '#2a2622', .3)), (-.26, -.02, -.22), (.26, 1.0, .28), .0045, 480, .65)
# ================= LA PITTRICE =================
@persona
def pittrice():
    p = Persona(1.60, (0, .92, 0), (0, 1.245, -.01), (-.152, 1.185, -.012), (.152, 1.185, -.012)); T, L = testa_pittrice((0, 1.455, .030)); p.capo, p.viso, p.giro = T.C, T.R[:, 2], T.R; L['collo'] = (collo_((0, 1.345, -.006), (0, 1.21, -.015), .044, .054), T.q['pelle'], .3); p.parte('testa', L, (-.24, 1.20, -.24), (.24, 1.70, .24), .0022, 1650, 1.9)
    bu = mucchio([('e', (0, 1.08, .0), (.140, .14, .105)), ('c', (0, 1.190, -.010), (.124, 1.180, -.014), .058, .052)], .06); go = gonna([.50, .66, .86, 1.02, 1.12], [.222, .204, .172, .150, .125], .86, 10, .13); co = lambda X, Y, Z: fus(bu(X, Y, Z) - .012, go(X, Y, Z), .06); rr = np.random.default_rng(8); S0 = []
    for i in range(26): a = rr.uniform(-1.5, 1.5); y = rr.uniform(.53, 1.12); r = np.interp(y, (.50, .86, 1.12), (.222, .172, .125)); S0.append(((math.sin(a) * r, y, math.cos(a) * r * .86), rr.uniform(.012, .034), ('#d9402f', '#f0b52c', '#2f8fb8', '#3f9a5a', '#e0709a', '#6a4aa8')[i % 6]))
    ca = macchie(panno('#c4d6e6', .08), S0, 26.); col = lambda X, Y, Z: (lambda x: tag(co(X, Y, Z) - .012, np.maximum(np.hypot(x - .050, (Y - 1.198) * 1.1) - .066, -.03 - Z), .005))(np.abs(X)); zc = pelle_z(co, 0, 1.175); ta = lambda X, Y, Z: tag(co(X, Y, Z) - .009, np.maximum(np.maximum(np.abs(np.abs(X) - .095) - .046, np.abs(Y - .80) - .050), -Z), .004); px = (.095, .845, pelle_z(co, .095, .845) + .020); pen = lambda X, Y, Z: np.minimum.reduce([cap_(X, Y, Z, (px[0] + d, px[1] - .02, px[2]), (px[0] + d * 2.2, px[1] + .080 + abs(d), px[2] + .010), .0045, .0045) for d in (-.022, .0, .022)] + [ell_(X, Y, Z, (px[0] + d * 2.4, px[1] + .092 + abs(d), px[2] + .012), (.009, .018, .007)) for d in (-.022, .0, .022)])
    p.parte('busto', dict(camice=(co, ca, .12, trama), colletto=(col, panno('#f6f2e8', .05), .2), fiocco=(papillon(1.150, zc + .030, .95), '#22304e', .35), code=(lambda X, Y, Z: cap_(np.abs(X), Y, Z, (.008, 1.145, zc + .026), (.028, 1.055, zc + .030), .009, .013), '#22304e', .35), tasche=(ta, ca, .12, trama), pennelli=(pen, lambda P: mx(mx(tinta('#c8924e', len(P)), '#d9402f', (P[:, 1] > .918) * (P[:, 0] < .08)), '#2f8fb8', (P[:, 1] > .918) * (P[:, 0] > .11)), .35)), (-.28, .46, -.26), (.28, 1.28, .26), .0042, 950, .95)
    S, E, W = p.perni[3], (-.262, .985, .035), (-.268, 1.170, .165); C, A = (-.262, 1.232, .200), (-.22, .92, .25); A_ = vN(A3(*A)); q = A3(*C); mn = panno('#c4d6e6', .08); pe = lambda X, Y, Z: np.minimum(cap_(X, Y, Z, q - A_ * .10, q + A_ * .145, .0050, .0070), ell_(*[(X - q[0]) * e[0] + (Y - q[1]) * e[1] + (Z - q[2]) * e[2] for e in (vN(np.cross(A_, (0, 0, 1))), A_, vN(np.cross(A_, np.cross((0, 0, 1), A_))))], (0, .182, 0), (.012, .034, .012))); cp = lambda P: (lambda t: mx(mx(tinta('#b87838', len(P)), '#c9ccd4', (t > .120) * (t < .158)), '#d9402f', t > .158))((P - q) @ A_)
    ris = lambda E, W: (lambda X, Y, Z: tag(cap_(X, Y, Z, E, W, .050, .045), np.abs(lungo(X, Y, Z, E, W) - .44) * .22 - .018, .008)); p.parte('braccio', dict(manica=(manica(S, E, W, (.058, .050, .044), .006, .42), ca, .12, trama), risvolto=(ris(E, W), mn, .12), braccio=(manica(S, E, W, (.036, .034, .025), 0.), T.q['pelle'], .3), mano=(presa(C, A, W, -1, .0075, .90), T.q['pelle'], .3), pennello=(pe, cp, .45)), (-.36, .88, -.10), (-.08, 1.47, .34), .0028, 580, .9, 3)
    S, E, W = p.perni[4], (.245, .975, .030), (.205, 1.010, .225); PC = A3(.165, 1.062, .300); Pn = vN(A3(-.10, .62, .78)); Pu = vN(A3(1, 0, 0) - Pn * Pn[0]); Pv = np.cross(Pn, Pu)
    def tav(X, Y, Z): x, y, z = X - PC[0], Y - PC[1], Z - PC[2]; u, v, n = [x * e[0] + y * e[1] + z * e[2] for e in (Pu, Pv, Pn)]; d = np.hypot(u / 1.35, v) - .112 - .012 * np.cos(2 * np.arctan2(v, u) + .8); d = np.maximum(d, -(np.hypot(u - .085, v + .030) - .020)); return tag(np.abs(n) - .0065, d, .004)
    BL = [(-.115, .030, '#d9402f'), (-.070, .070, '#f0b52c'), (-.015, .082, '#f6f2e8'), (.045, .072, '#3f9a5a'), (.095, .040, '#2f8fb8'), (-.115, -.025, '#6a4aa8'), (-.030, .0, '#e0709a')]; bl = lambda X, Y, Z: np.minimum.reduce([ellr(X, Y, Z, PC + Pu * a + Pv * b + Pn * .008, (Pu, Pv, Pn), (.020, .018, .011)) for a, b, h in BL]); cb = lambda P: L_arr([h for a, b, h in BL])[np.argmin(np.stack([np.linalg.norm(P - (PC + Pu * a + Pv * b), axis=1) for a, b, h in BL]), 0)]
    p.parte('braccio', dict(manica=(manica(S, E, W, (.058, .050, .044), .006, .42), ca, .12, trama), risvolto=(ris(E, W), mn, .12), braccio=(manica(S, E, W, (.036, .034, .025), 0.), T.q['pelle'], .3), mano=(aperta(A3(*W) + A3(0, .0, .008) - Pn * .036, (-.25, -.02, .9), (.1, -1, .1), 1, .12, .10, .90), T.q['pelle'], .3), tavolozza=(tav, lambda P: tinta('#b98348', len(P)) * (.82 + .36 * fr(P * np.array([.3, 1, 1]), 60.))[:, None], .45), colori=(bl, cb, .7)), (-.04, .88, -.10), (.36, 1.26, .46), .0028, 620, .95, 4)
    t, s = scarpe((.080, 0, -.005), .20, .90, .022, .02); cz = lambda X, Y, Z: fus(cap_(np.abs(X), Y, Z, (.078, .58, .0), (.080, .40, .012), .066, .050), cap_(np.abs(X), Y, Z, (.080, .36, -.002), (.080, .09, -.006), .050, .036), .04); return p.parte('gambe', dict(calze=(cz, righe('#22304e', '#f0ead8', .046, .5, 1), .15), scarpe=(t, CUOIO, .6), suole=(s, '#2c1a10', .3)), (-.17, -.02, -.12), (.17, .62, .22), .0042, 400, .6)
L_arr = lambda H: np.stack([L_(h) for h in H])
# ================= L'INVESTIGATORE =================
@persona
def investigatore():
    p = Persona(1.80, (0, 1.0, 0), (0, 1.42, -.01), (-.175, 1.375, -.012), (.175, 1.375, -.012)); T, L = testa_investigatore((0, 1.630, .035)); p.capo, p.viso, p.giro = T.C, T.R[:, 2], T.R; L['collo'] = (collo_((0, 1.51, -.005), (0, 1.38, -.015), .050, .058), T.q['pelle'], .3); p.parte('testa', L, (-.22, 1.34, -.26), (.22, 1.88, .28), .0022, 1650, 1.9)
    bu = mucchio([('e', (0, 1.25, .0), (.158, .20, .112)), ('e', (0, 1.06, .0), (.130, .17, .098)), ('c', (0, 1.375, -.012), (.146, 1.365, -.016), .062, .056)], .07); go = gonna([.47, .62, .82, .98, 1.10], [.235, .215, .185, .160, .135], .84, 8, .08); co = lambda X, Y, Z: fus(bu(X, Y, Z) - .014, go(X, Y, Z), .06); cp = lambda X, Y, Z: co(X, Y, Z) + .004 * np.exp(-((X - .035) / .006) ** 2) * (Z > 0)
    def man(X, Y, Z): # la mantellina: dalle spalle al gomito, aperta davanti
        th = np.arctan2(X, Z + .02); ro_ = np.hypot(X, (Z + .02) / .84); t = np.clip((1.425 - Y) / .40, 0, 1); R = .125 + .195 * np.sqrt(np.clip(t * 1.15, 0, 1)) + .045 * t + .016 * t * np.cos(th * 9 + 1.) + .008 * t * np.cos(th * 16); ao = np.where(th < 0, .55 + .85 * t, .30 + .55 * t); return tag(np.abs((ro_ - R) * .80) - .010, np.maximum(np.maximum((ao - np.abs(th)) * .20, 1.030 + .015 * np.cos(th * 9 + 1.) - Y), Y - 1.425), .006)
    tw, sc_ = quadri('#96744c', '#5d4128', '#e2c892', .052), quadri('#6d5236', '#4a3420', '#a88a5c', .052); ver = lambda P: mx(mx(panno('#8a2a2c', .15)(P), '#e0a93a', (np.abs((P[:, 1] * 11 + 2.2 * np.arctan2(P[:, 0], P[:, 2]) * .5) % 1 - .5) < .16) * .9), '#8a2a2c', .0)
    def scia(X, Y, Z): d = toro(X, Y, Z, (0, 1.432, .0), (0, 1, .20), .078, .034) - .006 * cresta(np.arctan2(X, Z) * 2.5 + Y * 9); d = fus(d, toro(X, Y, Z, (0, 1.392, .008), (.10, 1, .30), .098, .032), .02); Q = curva([(.060, 1.385, .110), (.072, 1.28, .172), (.082, 1.14, .188), (.088, 1.00, .186)], 10); q = None
        
    def scia(X, Y, Z):
        d = toro(X, Y, Z, (0, 1.432, .0), (0, 1, .20), .078, .034) - .006 * cresta(np.arctan2(X, Z) * 2.5 + Y * 9); d = fus(d, toro(X, Y, Z, (0, 1.392, .008), (.10, 1, .30), .098, .032), .02); Q = curva([(.050, 1.385, .115), (.064, 1.28, .185), (.074, 1.14, .205), (.080, .985, .205)], 10); q = None
        for a, b in zip(Q, Q[1:]): c = cap_((X - a[0]) * .42 + a[0], Y, Z, (a[0], a[1], a[2]), (a[0] + (b[0] - a[0]) * .42, b[1], b[2]), .0175, .0175); q = c if q is None else fus(q, c, .01)
        fg = np.minimum.reduce([cap_(X, Y, Z, (.080 + o, .985, .205), (.082 + o * 1.05, .915, .206), .0065, .0050) for o in (-.032, -.016, 0, .016, .032)]); return fus(np.minimum(q, fg), d, .02)
    bt = bottoni(co, [(.035, 1.0), (.035, .90), (.035, .80), (.035, .70)], .0125, .002); p.parte('busto', dict(cappotto=(cp, sc_, .1, trama), mantellina=(man, tw, .1, trama), sciarpa=(scia, ver, .12, lambda P: .0012 * onda(P[:, 1] * 110)), bottoni=(bt, '#3a2414', .7)), (-.42, .42, -.38), (.42, 1.49, .36), .0044, 1200, 1.0)
    S, E, W = p.perni[3], (-.262, 1.150, .110), (-.205, 1.345, .235); C, A = (-.198, 1.412, .262), (-.10, .98, .06); A_ = vN(A3(*A)); q = A3(*C); lc = q + A_ * .150; ln = vN(A3(-.10, .02, 1)); ln = vN(ln - A_ * (ln @ A_)); so = sc_
    def vetro(X, Y, Z): x, y, z = X - lc[0], Y - lc[1], Z - lc[2]; n = x * ln[0] + y * ln[1] + z * ln[2]; r = np.sqrt(np.maximum(x * x + y * y + z * z - n * n, 0)); return np.maximum(np.abs(n) - .0085 + 1.1 * r * r, r - .072)
    def cv(P): d = P - lc; u, v = d @ vN(np.cross(A_, ln)), d @ A_; c = mx(tinta('#a9d3e6', len(P)), '#eefaff', sm(-.05, .06, v - u * .6)); return mx(c, '#ffffff', .95 * ((np.abs(u + v * .8 + .018) < .009) | (np.abs(u + v * .8 + .040) < .004)))
    p.parte('braccio', dict(manica=(manica(S, E, W, (.058, .050, .043), .006), so, .1, trama), polso=(polsino(E, W, .035), '#f3efe6', .25), mano=(presa(C, A, W, -1, .0095, 1.), T.q['pelle'], .3), manico=(lambda X, Y, Z: cap_(X, Y, Z, q - A_ * .070, q + A_ * .060, .0130, .0095), '#4a2414', .7), ghiera=(lambda X, Y, Z: np.minimum(toro(X, Y, Z, lc, ln, .076, .0095), cap_(X, Y, Z, q + A_ * .055, q + A_ * .078, .0110, .0090)), '#dfae4a', 1.), vetro=(vetro, cv, .93)), (-.34, 1.04, -.10), (-.06, 1.68, .36), .0028, 640, .9, 3)
    S, E, W = p.perni[4], (.262, 1.125, .030), (.165, 1.075, .225); NB = A3(.085, 1.100, .285); Nn = vN(A3(-.15, .45, .88)); Nu = vN(A3(.95, .25, 0) - Nn * (A3(.95, .25, 0) @ Nn)); Nv = np.cross(Nn, Nu)
    def tac(s0, s1, dz): return lambda X, Y, Z: (lambda u, v, n: np.maximum(np.maximum(np.abs(u) - s0, np.abs(v) - s1), np.abs(n) - dz) - .003)(*[(X - NB[0]) * e[0] + (Y - NB[1]) * e[1] + (Z - NB[2]) * e[2] for e in (Nu, Nv, Nn)])
    p.parte('braccio', dict(manica=(manica(S, E, W, (.058, .050, .043), .006), so, .1, trama), polso=(polsino(E, W, .035), '#f3efe6', .25), mano=(aperta(A3(*W) + vN(A3(*W) - A3(*E)) * .018, (-.62, .18, .50), (.35, -.55, -.70), 1, .50, .05), T.q['pelle'], .3), taccuino=(tac(.046, .062, .0075), '#7a2430', .4), fogli=(tac(.043, .059, .0055), '#f3ead4', .1)), (-.02, .98, -.10), (.36, 1.44, .36), .0028, 520, .85, 4)
    t, s = scarpe((.100, 0, -.010), .22, 1.0, .018); return p.parte('gambe', dict(calzoni=(calzoni((.082, .88, 0), (.096, .49, .02), (.100, .105, -.010), (.088, .066, .055), ((0, .92, -.005), (.140, .12, .104))), panno('#4f4436', .25), .12, trama), scarpe=(t, CUOIO, .72), suole=(s, '#2c1a10', .3)), (-.22, -.02, -.20), (.22, 1.04, .24), .0045, 440, .6)
# ================= IN BLENDER =================
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def materia_(): # colore e lucido presi dai punti
    m = bpy.data.materials.new('strati'); m.use_nodes = True; t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; l = t.nodes.new('ShaderNodeAttribute'); l.attribute_name = 'luc'; t.links.new(a.outputs['Color'], b.inputs['Base Color']); r = t.nodes.new('ShaderNodeMath'); r.operation = 'MULTIPLY_ADD'; r.inputs[1].default_value = -.78; r.inputs[2].default_value = .86; t.links.new(l.outputs['Fac'], r.inputs[0]); t.links.new(r.outputs[0], b.inputs['Roughness']); g = t.nodes.new('ShaderNodeMath'); g.operation = 'GREATER_THAN'; g.inputs[1].default_value = .95; t.links.new(l.outputs['Fac'], g.inputs[0]); t.links.new(g.outputs[0], b.inputs['Metallic']); b.inputs['Specular IOR Level'].default_value = .4; return m
MAT = materia_()
def oggetto_(nome, P, F, C=None, G=None, mat=None):
    P = np.asarray(P, float); F = np.asarray(F); me = bpy.data.meshes.new(nome); me.vertices.add(len(P)); me.vertices.foreach_set('co', np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1).astype(f4).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, F.shape[1], dtype=np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); me.update(calc_edges=True); o = bpy.data.objects.new(nome, me); sc.collection.objects.link(o); n = len(P)
    if C is not None: me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.concatenate([np.clip(C, 0, 1), np.ones((n, 1))], 1).astype(f4).ravel()); me.attributes.new('luc', 'FLOAT', 'POINT').data.foreach_set('value', np.asarray(G, f4))
    if mat: me.materials.append(mat)
    return o
def fine(p, passo=None, n=4):
    P, F = rete_(p.f, p.lo, p.hi, passo or p.passo); assert len(P) and np.isfinite(P).all(), p.nome; C, G = p.c(P); q = P[F]; fa = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1]); N = np.zeros_like(P)
    for k in range(4): np.add.at(N, F[:, k], fa)
    N = vN(N); c = srgb(np.clip(C, 0, 1))[F]; m = (c.max(1) - c.min(1)).max(-1) > .05; L, k0 = [], len(P); u, v = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, n + 1)); w = np.stack([(1 - u) * (1 - v), u * (1 - v), u * v, (1 - u) * v], -1).reshape(-1, 4); Fm = F[m]; Pn = np.einsum('kj,ijd->ikd', w, P[Fm]).reshape(-1, 3); Nn = vN(np.einsum('kj,ijd->ikd', w, N[Fm]).reshape(-1, 3)) # dove il colore cambia, un reticolo piu' fitto
    a = (np.arange(n)[:, None] * (n + 1) + np.arange(n)[None]).ravel(); g = np.stack([a, a + 1, a + n + 2, a + n + 1], 1); Fn = (g[None] + (k0 + np.arange(len(Fm))[:, None, None] * (n + 1) ** 2)).reshape(-1, 4); Cn, Gn = p.c(Pn) if len(Pn) else (C[:0], G[:0]); o = oggetto_(p.nome, np.concatenate([P, Pn]), np.concatenate([F[~m], Fn]), np.concatenate([C, Cn]), np.concatenate([G, Gn]), MAT); NN = np.concatenate([N, Nn]); o.data.normals_split_custom_set_from_vertices(np.stack([NN[:, 0], -NN[:, 2], NN[:, 1]], 1)); dice(p.nome, len(P), 'punti'); return o
def studio(chiaro=1.): # la luce del fotografo: grande finestra davanti a sinistra, un riflesso, il fondo beige
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; b = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); b.inputs[0].default_value = (*L_('#cfc4b4'), 1); b.inputs[1].default_value = .55 * chiaro
    for n, p, a, e, c, s in (('chiave', (-1.5, 2.6, 2.4), (0, 1.4, 0), 62, '#fff1dc', 1.3), ('ombra', (1.9, 1.7, 1.7), (0, 1.4, 0), 16, '#dfe8ff', 1.5), ('dietro', (1.1, 2.5, -1.6), (0, 1.5, 0), 46, '#ffe3bf', .8)): l = bpy.data.lights.new(n, 'AREA'); l.energy = e * chiaro; l.color = L_(c); l.size = s; o = bpy.data.objects.new(n, l); sc.collection.objects.link(o); o.location = (p[0], -p[2], p[1]); o.rotation_euler = Vector((a[0] - p[0], -(a[2] - p[2]), a[1] - p[1])).to_track_quat('-Z', 'Y').to_euler()
def raggiera(C, file, r0=.215, L=.64, seq='kfks', giri=5): # le posate d'argento (art/posate.py) in cerchio dietro una testa: le punte verso C
    d = np.load(file); im = bpy.data.images.new('argento', 1024, 512); im.pixels.foreach_set(np.concatenate([np.clip((d['C'][::-1] / 255. - .5) * 1.5 + .44, .03, 1), np.ones((512, 1024, 1))], -1).astype(f4).ravel()); im.update(); m = bpy.data.materials.new('argento'); m.use_nodes = True; t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); i = t.nodes.new('ShaderNodeTexImage'); i.image = im; x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1.; x.inputs[7].default_value = (.50, .50, .50, 1); t.links.new(i.outputs['Color'], x.inputs[6]); t.links.new(x.outputs[2], b.inputs['Base Color']); t.links.new(i.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .34; b.inputs['Roughness'].default_value = .30; N = len(seq) * giri; O = []
    for k in range(N):
        n = dict(k='coltello', f='forchetta', s='cucchiaio')[seq[k % len(seq)]]; a = (k + .5) / N * TAU; l = L * dict(k=1., f=.94, s=.92)[seq[k % len(seq)]]; P, U, I = d[n + '_p'] * l, d[n + '_u'], d[n + '_i']; x, y = P[:, 0], r0 + l - P[:, 1]; Q = np.stack([C[0] - x * math.cos(a) + y * math.sin(a), C[1] + x * math.sin(a) + y * math.cos(a), C[2] + P[:, 2]], 1); o = oggetto_('posata', Q, I, None, None, m); uv = o.data.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv', U[I].astype(f4).ravel()); O.append(o)
    return O
def foto_(nome, da, a, campo, w, h, camp):
    c = sc.camera
    if not c: c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(c); sc.camera = c
    c.location = (da[0], -da[2], da[1]); c.rotation_euler = Vector((a[0] - da[0], -(a[2] - da[2]), a[1] - da[1])).to_track_quat('-Z', 'Y').to_euler(); c.data.sensor_fit = 'VERTICAL'; c.data.angle = math.radians(campo); sc.render.engine = 'CYCLES'; sc.cycles.samples = camp; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, 100; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGB'; sc.render.filepath = os.path.join(OUT, nome + '.png'); bpy.ops.render.render(write_still=True); dice('foto', nome)
if PROVA and not TESTE: # le persone intere, alla svelta: davanti, di tre quarti e il busto
    studio()
    for n in CHI.split(','):
        p = CAPI[n](); oo = [fine(q, {'testa': .0036}.get(q.nome, max(q.passo * 1.7, .0052))) for q in p.P]; h = p.alto; sed = n == 'conte_giu'; m = h * .5 + .06
        if sed: # la sedia e il tavolo ce li mette la stanza
            foto_('p_' + n + '_a', (-2.6, 1.9, 4.4), (0, .62, .22), 17, 420, 620, 16); foto_('p_' + n + '_b', (1.9, 1.75, 4.2), (0, .74, .40), 13, 420, 620, 16); foto_('p_' + n + '_c', (.2, 1.50, 3.0), (-.05, .92, .55), 12, 420, 620, 16)
        else: foto_('p_' + n + '_a', (-.5, m + .15, 7.4), (0, m, 0), 17.6, 420, 620, 16); foto_('p_' + n + '_b', (4.2, m + .35, 5.9), (0, m, 0), 17.6, 420, 620, 16); foto_('p_' + n + '_c', (-1.25, h * .84, 2.7), (.0, h * .76, .03), 17, 420, 620, 16)
        for o in oo: bpy.data.objects.remove(o)
    os._exit(0)
if TESTE: # solo le teste, per guardare i visi
    studio()
    for n in CHI.split(','):
        T, L = TESTE_[n]((0, 1.5, 0)); L['collo'] = (lambda X, Y, Z: cap_(X, Y, Z, (0, 1.42, -.012), (0, 1.24, -.03), .052, .066), T.q['pelle'], .3); o = fine(Parte('testa', L, (-.26, 1.24, -.24), (.26, 1.90, .28), .0044 if PROVA else .0027)); foto_('t_' + n + '_a', (-.20, 1.52, 1.9), (0, 1.53, .02), 17, 420, 520, 20); foto_('t_' + n + '_b', (1.15, 1.54, 1.50), (0, 1.53, .02), 17, 420, 520, 16); bpy.data.objects.remove(o)
    os._exit(0)
# ================= DALLA FORMA VERA A QUELLA LEGGERA =================
LATO = next((int(a[5:]) for a in ARG if a.startswith('lato=')), 1024); NOME = CHI; p = CAPI[NOME](); seduto = NOME == 'conte_giu'; ALTI = []
for q in p.P: o = fine(q, {'busto': .0030, 'mantello': .0034, 'braccio': .0025, 'gambe': .0036}.get(q.nome, q.passo)); ALTI.append(o)
cima = max(float(np.max([v.co.z for v in o.data.vertices])) for o in ALTI[:1]); 
for q in p.P: q.tri *= 1.55 if q.osso else .97
tot = sum(q.tri for q in p.P); R0 = 5600 / tot; nota = {}
if not seduto: # ---------- il ritratto: mezzo busto, luce da fotografo, fondo beige ----------
    LAME = next((a[5:] for a in ARG if a.startswith('lame=')), ''); CF = ('#1e4a36', '#050f0a') if LAME else ('#ead6ae', '#a98a5e') # lame=<posate.npz>: dietro la testa la raggiera d'argento, un po' sfocata, su fondo verde bottiglia
    studio(.92); n = 40; x, y = np.meshgrid(np.linspace(-1.6, 1.6, n), np.linspace(-.6, 2.9, n)); g = np.clip(np.hypot((x - .05) / 1.05, (y - p.perni[2][1] - .12) / 1.15), 0, 1); C = L_(CF[0]) + (L_(CF[1]) - L_(CF[0])) * (g ** (.8 if LAME else 1.5))[..., None]; k = (np.arange(n - 1)[:, None] * n + np.arange(n - 1)[None]).ravel(); fo = oggetto_('fondo', np.stack([x, y, np.full_like(x, -1.25)], -1).reshape(-1, 3), np.stack([k, k + 1, k + n + 1, k + n], 1), C.reshape(-1, 3), np.zeros(n * n)); mf = bpy.data.materials.new('fondo'); mf.use_nodes = True; tr = mf.node_tree; tr.nodes.clear(); a = tr.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; e = tr.nodes.new('ShaderNodeEmission'); u = tr.nodes.new('ShaderNodeOutputMaterial'); tr.links.new(a.outputs['Color'], e.inputs['Color']); tr.links.new(e.outputs[0], u.inputs[0]); fo.data.materials.append(mf)
    if LAME: RG = raggiera((p.capo[0], p.capo[1] + .015, -.50), LAME); c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(c); sc.camera = c; c.data.dof.use_dof = True; c.data.dof.focus_distance = 4.50; c.data.dof.aperture_fstop = 1.9
    giu = p.capo[1] - .39; su = min(cima + .045, p.capo[1] + {'cuoca': .46, 'diva': .40}.get(NOME, .37)); h = su - giu; m = (su + giu) / 2; foto_(NOME + ('_lame' if LAME else '_ritratto'), (-.42, m + .03, 4.6), (.0, m, 0), math.degrees(2 * math.atan(h / 2 / 4.62)), 768, 960, CAMP); bpy.data.objects.remove(fo)
    for l in [o for o in sc.objects if o.type == 'LIGHT']: bpy.data.objects.remove(l)
if 'ritratto' in ARG: os._exit(0)
def magra(z_, tri):
    q = oggetto_(z_.nome + '_m', *rete_(z_.f, z_.lo, z_.hi, {'testa': .0029, 'braccio': .0034}.get(z_.nome, .0046)))
    d = q.modifiers.new('d', 'DECIMATE'); d.ratio = tri / (2 * len(q.data.polygons)); d.use_collapse_triangulate = True
    for z in sc.objects: z.select_set(z is q)
    bpy.context.view_layer.objects.active = q; bpy.ops.object.modifier_apply(modifier='d'); q.data.set_sharp_from_angle(angle=math.radians(64)); return q
def nuda(o): # punti e triangoli di un oggetto, nelle nostre coordinate (le normali: una per ogni angolo)
    me = o.data; me.calc_loop_triangles(); co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); no = np.empty(len(me.loops) * 3); me.corner_normals.foreach_get('vector', no); tr = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('loops', tr); vi = np.empty(len(me.loops), int); me.loops.foreach_get('vertex_index', vi); uv = np.empty(len(vi) * 2); me.uv_layers.active.data.foreach_get('uv', uv); g = lambda q: q.reshape(-1, 3)[:, [0, 2, 1]] * (1, 1, -1); return g(co), g(no), vi, uv.reshape(-1, 2), tr.reshape(-1, 3)
def isole(U, T): # quali punti del foglio stanno insieme
    L = np.arange(len(U))
    while True:
        m = L[T].min(1); N_ = L.copy(); np.minimum.at(N_, T.ravel(), np.repeat(m, 3)); N_ = N_[N_]
        if (N_ == L).all(): return L
        L = N_
BASSI = [magra(q, int(q.tri * R0)) for q in p.P]; dice('leggere', [len(o.data.polygons) for o in BASSI])
for q, o in zip(p.P, BASSI): # ogni pezzo sul suo foglio, tutti alla stessa scala (il viso di piu', le schiene di meno)
    for z in sc.objects: z.select_set(z is o)
    bpy.context.view_layer.objects.active = o; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(76), island_margin=.004, area_weight=.35); bpy.ops.object.mode_set(mode='OBJECT'); P, N_, vi, uv, tr = nuda(o); A = np.linalg.norm(np.cross(P[vi[tr[:, 1]]] - P[vi[tr[:, 0]]], P[vi[tr[:, 2]]] - P[vi[tr[:, 0]]]), axis=1).sum(); d1, d2 = uv[tr[:, 1]] - uv[tr[:, 0]], uv[tr[:, 2]] - uv[tr[:, 0]]; B = np.abs(d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]).sum(); uv = uv * math.sqrt(A / max(B, 1e-9)) * q.peso * .1; viso = np.zeros(len(vi), bool)
    if q.nome == 'testa': # il viso tutto in un pezzo, visto da davanti
        c = P[vi[tr]].mean(1); nf = vN(np.cross(P[vi[tr[:, 1]]] - P[vi[tr[:, 0]]], P[vi[tr[:, 2]]] - P[vi[tr[:, 0]]])); R = p.giro; lo = (c - p.capo) @ R; nomi = list(q.L); k = q.chi(c); ok = np.isin(k, [nomi.index(a) for a in ('pelle', 'occhi', 'denti') if a in nomi]) & (nf @ R[:, 2] > .26) & (np.abs(lo[:, 0]) < .098) & (lo[:, 2] > -.01); viso[tr[ok]] = True; z = (P[vi[viso]] - p.capo) @ R; uv[viso] = z[:, :2] * .1 * q.peso * 1.22 + 50; dice('viso', int(ok.sum()), 'triangoli')
    ke, ix, inv = np.unique(np.concatenate([vi[:, None], np.round(uv * 1e5).astype(int)], 1), axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1); L = isole(ix, inv[tr])[inv]; nz, pz = N_, P[vi]
    for i in np.unique(L[~viso]):
        m = (L == i) & ~viso; g = nz[m].mean(0); f = float(np.clip(.80 + .28 * g[2], .50, 1.))
        if q.nome == 'testa': z = float(g @ p.viso); f = float(np.clip(.70 + .42 * z, .42, 1.05)) * (1.25 if z > .5 and (pz[m].mean(0) - p.capo) @ p.viso > .07 else 1.)
        c = uv[m].mean(0); uv[m] = c + (uv[m] - c) * f
    o.data.uv_layers.active.data.foreach_set('uv', uv.astype(f4).ravel())
for z in sc.objects: z.select_set(z in BASSI)
bpy.context.view_layer.objects.active = BASSI[0]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(rotate=True, scale=True, margin_method='FRACTION', margin=2.6 / LATO, shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT'); dice('foglio')
def stendi_(uv, tr, n): # ogni punto del foglio: su quale triangolo sta, e dove
    I = np.full((n, n), -1); B0, B1 = np.zeros((n, n), f4), np.zeros((n, n), f4); Q = uv[tr] * n - .5
    for i, q in enumerate(Q):
        x0, y0 = np.maximum(np.ceil(q.min(0) - .35), 0).astype(int); x1, y1 = np.minimum(np.floor(q.max(0) + .35), n - 1).astype(int); d = (q[1, 0] - q[0, 0]) * (q[2, 1] - q[0, 1]) - (q[1, 1] - q[0, 1]) * (q[2, 0] - q[0, 0])
        if abs(d) < 1e-9 or x1 < x0 or y1 < y0: continue
        X, Y = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1)); b1 = ((X - q[0, 0]) * (q[2, 1] - q[0, 1]) - (Y - q[0, 1]) * (q[2, 0] - q[0, 0])) / d; b2 = ((q[1, 0] - q[0, 0]) * (Y - q[0, 1]) - (q[1, 1] - q[0, 1]) * (X - q[0, 0])) / d; e = .35 / math.sqrt(abs(d)) * 1.2; m = (b1 >= -e) & (b2 >= -e) & (b1 + b2 <= 1 + e); m &= (I[y0:y1 + 1, x0:x1 + 1] < 0) | ((b1 >= 0) & (b2 >= 0) & (b1 + b2 <= 1)); I[y0:y1 + 1, x0:x1 + 1][m] = i; B0[y0:y1 + 1, x0:x1 + 1][m] = b1[m]; B1[y0:y1 + 1, x0:x1 + 1][m] = b2[m]
    return I, B0, B1
COL, LUC, NOR, PIENO = np.ones((LATO, LATO, 3)) * .4, np.zeros((LATO, LATO)), np.zeros((LATO, LATO, 3)), np.zeros((LATO, LATO), bool); NOR[..., 2] = 1; POS = np.zeros((LATO, LATO, 3), f4)
def pezzi_(q, f, passo=120000): return np.concatenate([f(q[i:i + passo]) for i in range(0, len(q), passo)])
for q_, o in zip(p.P, BASSI): # dalla pelle leggera si va fino alla forma vera, e li' si chiedono colore, lucido e rilievo
    P, N_, vi, uv, tr = nuda(o); I, b1, b2 = stendi_(uv, tr, LATO); m = I >= 0; t = tr[I[m]]; v = vi[t]; b = np.stack([1 - b1[m] - b2[m], b1[m], b2[m]], 1)[..., None]; p0 = (P[v] * b).sum(1); n0 = vN((N_[t] * b).sum(1)); nf = vN(np.cross(P[v[:, 1]] - P[v[:, 0]], P[v[:, 2]] - P[v[:, 0]])); k = sm(.55, .88, (n0 * nf).sum(1))[:, None]; nd = vN(n0 * k + nf * (1 - k)); du, dv = uv[t[:, 1]] - uv[t[:, 0]], uv[t[:, 2]] - uv[t[:, 0]]; e1, e2 = P[v[:, 1]] - P[v[:, 0]], P[v[:, 2]] - P[v[:, 0]]; de = du[:, 0] * dv[:, 1] - du[:, 1] * dv[:, 0]; de = np.where(np.abs(de) < 1e-12, 1e-12, de)[:, None]; T = (e1 * dv[:, 1:] - e2 * du[:, 1:]) / de; B = (e2 * du[:, :1] - e1 * dv[:, :1]) / de; T = vN(T - n0 * (T * n0).sum(1, keepdims=True)); B = vN(B - n0 * (B * n0).sum(1, keepdims=True)); PIENO |= m; d_ = lambda z: q_.f(*z.T.astype(f4)).astype(float)
    fuori = .008; q = p0 + nd * fuori; h = np.full(len(q), fuori)
    att = np.arange(len(q))
    for _ in range(20):
        e = np.clip(pezzi_(q[att], d_), -.012, .012) * .9; h[att] = np.clip(h[att] - e, -.030, .024); q[att] = p0[att] + nd[att] * h[att][:, None]; att = att[np.abs(e) > .00012]
        if not len(att): break
    lon = np.abs(pezzi_(q, d_)); bad = lon > .004 # chi non ha trovato la pelle resta dov'era
    q[bad] = p0[bad]; C, l = [np.concatenate(a) for a in zip(*[q_.c(q[i:i + 120000].astype(f4)) for i in range(0, len(q), 120000)])]; G = np.zeros_like(q); ep = .0013 if q_.nome == 'testa' else .0020; r = lambda z: pezzi_(z, lambda a: d_(a) - q_.r(a.astype(f4)))
    for j in range(3): e = np.zeros(3); e[j] = ep; G[:, j] = r(q + e) - r(q - e)
    G = vN(G); G[bad] = n0[bad]; COL[m], LUC[m], POS[m] = C, l, q; NOR[m] = np.stack([(G * T).sum(1), (G * B).sum(1), np.maximum((G * n0).sum(1), .05)], 1); dice('fotografata', q_.nome, int(m.sum()), 'punti, persi', round(float(bad.mean()), 3))
# ---------- le ombre: cielo bianco da ogni parte, il pavimento sotto (e la tavola, per il conte che dorme) ----------
bi = bpy.data.materials.new('bianco'); bi.use_nodes = True; w = bpy.data.worlds.new('b'); sc.world = w; w.use_nodes = True; k = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); k.inputs[0].default_value = (1, 1, 1, 1); k.inputs[1].default_value = 1.
for o in ALTI: o.data.materials.clear(); o.data.materials.append(bi)
quadro = lambda n, x0, x1, y, z0, z1: oggetto_(n, [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], [[0, 3, 2, 1]], mat=bi); AIUTO = [quadro('terra', -2, 2, -.004, -2, 2)] + ([quadro('tavola', -.9, .9, .752, .28, 1.5)] if seduto else [])
LU = LATO // 2; im = bpy.data.images.new('ombre', LU, LU, alpha=False, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; so = bpy.data.materials.new('sotto'); so.use_nodes = True; x = so.node_tree.nodes.new('ShaderNodeTexImage'); x.image = im; so.node_tree.nodes.active = x; sc.render.engine = 'CYCLES'; sc.cycles.samples = max(24, CAMP * 2); sc.cycles.max_bounces = 3
for o in BASSI: o.data.materials.append(so)
for i, (o, a) in enumerate(zip(BASSI, ALTI)):
    for z in sc.objects: z.select_set(z in (o, a)); z.hide_render = z in BASSI and z is not o
    bpy.context.view_layer.objects.active = o; bpy.ops.object.bake(type='DIFFUSE', use_selected_to_active=True, cage_extrusion=.010, max_ray_distance=.026, margin=4, use_clear=i == 0, pass_filter={'DIRECT', 'INDIRECT'})
a = np.empty(LU * LU * 4, f4); im.pixels.foreach_get(a); O_ = a.reshape(LU, LU, 4)[..., :3].mean(-1).astype(float); g = np.linspace(-.25, LU - .75, LATO); i = np.clip(np.floor(g).astype(int), 0, LU - 2); f = np.clip(g - i, 0, 1); O_ = O_[i] * (1 - f)[:, None] + O_[i + 1] * f[:, None]; O_ = O_[:, i] * (1 - f) + O_[:, i + 1] * f; dice('ombre', np.quantile(O_[PIENO], (.05, .5, .95)).round(2))
def allarga_(A, m, giri=6): # i bordi delle isole si allungano sul vuoto
    A, m = A.copy(), m.copy()
    for _ in range(giri):
        s, k = np.zeros_like(A), np.zeros(m.shape)
        for ax in (0, 1):
            for d in (-1, 1): q = np.roll(m, d, ax); s += np.roll(A, d, ax) * q[..., None]; k += q
        v = ~m & (k > 0); A[v] = s[v] / k[v][:, None]; m |= v
    return A, m
O_ = allarga_(O_[..., None], PIENO & (O_ > .012), 40)[0][..., 0]; met = sm(.95, .97, LUC); to = np.clip(.34 + .69 * O_ / np.quantile(O_[PIENO], .90), .34, 1.06) ** (.95 - .45 * met)
for c, r in ((p.perni[3], .13), (p.perni[4], .13), (p.perni[2], .085)): k = np.exp(-(np.linalg.norm(POS - A3(*c), axis=-1) / r) ** 2); to = to + np.maximum(.86 - to, 0) * k
CF = srgb(np.clip(COL * to[..., None] ** np.array((.90, 1., 1.06)), 0, 1)); NF = np.stack([NOR[..., 0] * .5 + .5, NOR[..., 1] * .5 + .5, np.clip(LUC, 0, 1)], -1)
CF, pm = allarga_(CF, PIENO, 12); NF, _ = allarga_(NF, PIENO, 12); CF[~pm] = CF[PIENO].mean(0); NF[~pm] = (.5, .5, .3)
def pesi_(q, P): # quanto ogni punto segue ogni osso
    W_ = np.zeros((len(P), 5)); V_, C_ = A3(*p.perni[1]), A3(*p.perni[2]); H_ = p.capo; k = sm(-.05, .15, (P - V_) @ vN(C_ - V_))
    if q.nome == 'gambe': W_[:, 0] = 1
    elif q.nome == 'testa': k = sm(-.005, .075, (P - C_) @ vN(H_ - C_)); W_[:, 2], W_[:, 1] = k, 1 - k
    elif q.osso: k = sm(.05, .15, np.linalg.norm(P - A3(*p.perni[q.osso]), axis=1)); W_[:, q.osso], W_[:, 1] = k, 1 - k
    else:
        W_[:, 1], W_[:, 0] = k, 1 - k
        if q.nome == 'mantello': a = .85 * sm(.44, .08, np.linalg.norm(P - p.mano_s, axis=1)); W_ *= 1 - a[:, None]; W_[:, 4] += a
        if NOME == 'investigatore':
            for e, j in ((-1, 3), (1, 4)): a = .55 * sm(.15, .30, e * P[:, 0]) * sm(1.00, 1.06, P[:, 1]) * sm(1.43, 1.32, P[:, 1]); W_ *= 1 - a[:, None]; W_[:, j] += a
    return W_
def uscita(q, o): P, N_, vi, uv, tr = nuda(o); z = np.concatenate([vi[:, None], np.round(uv * 8192).astype(int), np.round(N_ * 24).astype(int)], 1); _, ix, inv = np.unique(z, axis=0, return_index=True, return_inverse=True); return P[vi[ix]], N_[ix], uv[ix], inv.reshape(-1)[tr], pesi_(q, P[vi[ix]])
Q = [uscita(q, o) for q, o in zip(p.P, BASSI)]; n = np.cumsum([0] + [len(q[0]) for q in Q]); u8 = lambda a: np.round(np.clip(a, 0, 1) * 255).astype(np.uint8)
np.savez_compressed(os.path.join(OUT, NOME + '.npz'), p=np.concatenate([q[0] for q in Q]), n=np.concatenate([q[1] for q in Q]), u=np.concatenate([q[2] for q in Q]), i=np.concatenate([q[3] + a for q, a in zip(Q, n)]), w=np.concatenate([q[4] for q in Q]), perni=np.array(p.perni, float), capo=np.array(p.capo, float), C=u8(CF), N=u8(NF)); dice('FATTO', NOME, int(n[-1]), 'punti', sum(len(q[3]) for q in Q), 'triangoli, alto', round(float(max(q[0][:, 1].max() for q in Q)), 3))
