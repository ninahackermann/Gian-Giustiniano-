"""Il VULCANO (pista 98, game/terranera.js): il cratere spento con il lago verde smeraldo che la strada attraversa fra 940 e 1100 m. Disegno nostro.
  cratere_d   la parete di destra: un torrione, la breccia bassa da cui si affaccia il vulcano, il grande anfiteatro a strati, lo stipite dell'uscita; due faraglioni nell'acqua
  cratere_s   la parete di sinistra, che si abbassa verso il mare
  verde       l'acqua smeraldo che cade dalle pareti (u: di lato 0..1, secondi di caduta / 10)
Costruito sulla strada vera (strada98.json: metro, x, z, direzione, altezza). Assi: origine sulla strada a S0 = 1020, y = 0 il pelo dell'acqua (CONCA.y in core.js), z verso chi arriva, x a destra.
Gli strati (STRATI) li scolpisce questo file e li colora il gioco con la stessa tabella e le stesse pieghe (piega).
blender --background --python terranera_cratere.py -- cartella_uscita strada98.json [only=cratere_d]      poi art/terranera_pacco.py"""
import sys, os, json
_g = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'giro_rocce.py'), encoding='utf-8').read(); exec(compile(_g.replace("__name__ == '__main__'", 'False'), 'giro_rocce.py', 'exec'))
STR = json.load(open(ARG[1])); STR = np.array(STR if isinstance(STR, list) else STR['righe'], float); S0, L0 = 1020., 57.6
_v = lambda m, k: np.interp(m, STR[:, 0], np.unwrap(STR[:, k]) if k == 3 else STR[:, k]); X0, Z0, H0 = _v(S0, 1), _v(S0, 2), _v(S0, 3)
def qui_(s, u): # metre along the road, metres to the left -> the axes of this file
    h = _v(s, 3); x, z = _v(s, 1) + math.cos(h) * u - X0, _v(s, 2) - math.sin(h) * u - Z0; return -(x * math.cos(H0) - z * math.sin(H0)), -(x * math.sin(H0) + z * math.cos(H0))
# ---------------- the layers: from this height on (metres, along the folds), how far they stand out
STRATI = [(-9, -.4), (2.0, .2), (6.5, -.75), (8.3, 1.0), (12.2, -.4), (15, .1), (21, .7), (23, -.3), (29, -.8), (33, .3), (41, 1.25), (80, 1.25)]
def piega(X, Z): return 1.35 * np.sin(.115 * X + .063 * Z) + .95 * np.sin(.141 * Z - .052 * X + 1.7) + 3.4 * sm(-.5, .5, .65 * X + .76 * Z - 16.3) - 2.8 * sm(-.5, .5, -.46 * X + .885 * Z - 38.6) # the folds, and two faults where the layers have slipped (the same line is in the game: stratiM)
def sporge(s): # smooth between one and the next
    o = np.full(np.shape(s), STRATI[0][1], f4); b = .32
    for (y, k), (_, p) in zip(STRATI[1:], STRATI): o = o + (k - p) * sm(y - b, y + b, s)
    return o
class Muro: # a wall along a line on the ground: where it goes (metre, side), how high its crest, how thick towards the lake and behind; bocche: where water comes out of it (how far along, how high, how wide)
    def __init__(s, L, lo, hi, seme, bocche=()):
        s.bocche = bocche; P = np.array([[*qui_(a, b), *r] for a, b, *r in L]); t = np.r_[0, np.cumsum(np.hypot(*np.diff(P[:, :2], axis=0).T))]; T = np.arange(0, t[-1] + 1.5, 1.5).clip(0, t[-1]); Q = []; s.L = t[-1]
        for k in range(P.shape[1]): # a round line through the points
            m = np.gradient(P[:, k], t); i = np.clip(np.searchsorted(t, T, 'right') - 1, 0, len(t) - 2); h = t[i + 1] - t[i]; w = (T - t[i]) / h; Q.append((2 * w ** 3 - 3 * w ** 2 + 1) * P[i, k] + (w ** 3 - 2 * w ** 2 + w) * h * m[i] + (-2 * w ** 3 + 3 * w ** 2) * P[i + 1, k] + (w ** 3 - w ** 2) * h * m[i + 1])
        Q = np.stack(Q, 1); e0, e1 = Q[0] - Q[2], Q[-1] - Q[-3]; e0, e1 = e0 / np.hypot(*e0[:2]) * 30, e1 / np.hypot(*e1[:2]) * 30; e0[2:] = e1[2:] = 0; s.Q = np.vstack([Q[0] + e0, Q, Q[-1] + e1]); s.T = T = np.r_[-30, T, t[-1] + 30] # (it goes on beyond its ends, where the sculpture cuts it round)
        s.seme = seme; s.k = .5; s.o = (lo[0] - 1, lo[2] - 1); nx, nz = int((hi[0] - lo[0] + 2) / s.k) + 2, int((hi[2] - lo[2] + 2) / s.k) + 2; gx, gz = np.meshgrid(s.o[0] + s.k * np.arange(nx), s.o[1] + s.k * np.arange(nz), indexing='ij'); D = np.full(gx.shape, 1e9); s.V = np.zeros(gx.shape); s.U = np.zeros(gx.shape)
        for (a, b), (c, d), t0, t1 in zip(s.Q[:-1, :2], s.Q[1:, :2], T[:-1], T[1:]):
            ex, ez = c - a, d - b; l2 = ex * ex + ez * ez + 1e-9; w = np.clip(((gx - a) * ex + (gz - b) * ez) / l2, 0, 1); dx, dz = gx - a - w * ex, gz - b - w * ez; r = np.hypot(dx, dz); m = r < D; D = np.where(m, r, D); s.V = np.where(m, r * np.sign(ez * dx - ex * dz + 1e-9), s.V); s.U = np.where(m, t0 + w * (t1 - t0), s.U)
    def campo(s, A, X, Z):
        x, z = np.clip((X - s.o[0]) / s.k, 0, A.shape[0] - 1.001), np.clip((Z - s.o[1]) / s.k, 0, A.shape[1] - 1.001); i, j = x.astype(int), z.astype(int); a, b = x - i, z - j; return (A[i, j] * (1 - a) + A[i + 1, j] * a) * (1 - b) + (A[i, j + 1] * (1 - a) + A[i + 1, j + 1] * a) * b
    def leggi(s, X, Z): V, T = s.campo(s.V, X, Z), s.campo(s.U, X, Z); return V, T, *[np.interp(T, s.T, s.Q[:, k]) for k in range(2, s.Q.shape[1])]
    def costola(s, T): n = np.sin(T * .061 + s.seme) * 1.5 + np.sin(T * .143 + 2 * s.seme) * .8; return np.sqrt(np.sin(T * math.pi / 21 + n) ** 2 + .02) # 0 in the gullies, 1 on the ribs
    def d(s, X, Y, Z):
        V, T, H, wf, wb = s.leggi(X, Z); r = s.costola(T); gola = (1 - np.minimum(r, 1)) ** 1.5; n = rum(X, Y * .35, Z, .11, 11 + int(s.seme)); gr = rum(X, 0 * Y, Z, .30, 31 + int(s.seme))
        H = H * (1 + .13 * (r - .62)) + (.035 * H + .4) * (np.sin(T * .11 + s.seme) * 1.0 + np.sin(T * .47 + 1.7 * s.seme) * .35) + .05 * H * np.round(3 * gr) / 3 # the crest: wide shapes, broken off in steps
        h = sporge(Y + piega(X, Z)); pend = .128 * Y + 1.9 * sm(20.4, 23.4, Y + piega(X, Z)) # a ledge half way up
        f = V - (wf + 3.4 - pend + 1.35 * h * (.6 + .8 * n) - gola * (2.6 + .125 * np.clip(Y, 0, 40)) + 2.2 * (n - .5)); d = tag(tag(f * .88, (-V - wb - .30 * np.maximum(H - Y, 0)) * .85, 2.), Y - H, 1.3)
        al = (.10 + .62 * gola) * np.minimum(H, 13) * (.8 + .5 * n)
        for c, y, w, v in s.bocche: al = al * (1 - .85 * np.exp(-((T - c) / (w * 1.1)) ** 2)); d = tag(d, -(np.sqrt(((T - c) / (w * .56)) ** 2 + ((Y - y - .6) / (w * .46)) ** 2 + ((V - v) / 4.3) ** 2) - 1) * w * .46, .6) # a mouth in the rock
        c = (V - wf - 1. - (al - Y) * 1.45) * .57; d = fus(d, np.maximum(c, -V - wb), 1.3) # what has come down heaps against the foot, most of it under the gullies
        return tag(tag(d, (T - s.L + .10 * Y) * .92, 4.5), (-T + .10 * Y) * .92, 4.5)
def scoglio(X, Y, Z, c, r, H, seme): # a stack left standing in the water
    x, z = qui_(*c); a = np.arctan2(Z - z, X - x); R = np.hypot(X - x, Z - z); h = sporge(Y + piega(X, Z)); n = rum(X, Y * .4, Z, .22, seme); t = np.clip(Y / H, -.3, 1); return tag((R - r * (1.24 - .80 * t + .13 * np.sin(a * 3 + seme) + .07 * np.sin(a * 7 + 2 * seme)) - .62 * h * (.5 + n) - 1.0 * (n - .5)) * .85, Y - H - .9 * (rum(X, 0 * Y, Z, .5, seme) - .5) - .22 * (X - x), .7)
LO_D, HI_D = (12, -6, -108), (136, 57, 128); LO_S, HI_S = (-88, -6, -108), (-14, 48, 84)
DESTRA = Muro([(916, -80, 2.6, 4, 6), (928, -88, 9, 5, 6), (941, -96, 27, 6, 6), (956, -103, 38, 7, 6), (970, -107, 31, 6, 6), (982, -110, 10, 5, 6), (993, -111, 2.6, 5, 6), (1008, -110, 2.4, 5, 6), (1020, -107, 6.0, 5, 6), (1032, -102, 27, 6, 6), (1046, -95, 43, 7, 7), (1060, -86, 48, 7.5, 7), (1074, -74, 44, 7.5, 7), (1087, -58, 41, 7.5, 7), (1097, -42, 43, 7, 7), (1106, -22, 40, 6.5, 7)], LO_D, HI_D, 2., [(61, 21, 5.0, 5.6), (187, 29, 6.4, 1.6), (222, 22, 4.4, 7.4)])
SINISTRA = Muro([(1106, 22, 37, 6.5, 7), (1097, 42, 41, 7, 7), (1081, 57, 36, 7, 7), (1062, 63, 22, 6.5, 6), (1040, 67, 9, 5.5, 5), (1018, 68, 3.4, 4.5, 5), (992, 66, 2.2, 4, 5), (966, 59, 1.8, 4, 4)], LO_S, HI_S, 5., [(40, 20, 4.2, 6.4)])
FARA = [((996, -86), 3.9, 15.5, 3), ((988, -79), 2.5, 8.4, 7), ((1003, -92), 2.0, 6.0, 12)]
def destra(X, Y, Z):
    d = tag(DESTRA.d(X, Y, Z), 17.4 + .05 * np.maximum(Y, 0) - X, .9)
    for c, r, H, k in FARA: d = np.minimum(d, scoglio(X, Y, Z, c, r, H, k))
    return d
def sinistra(X, Y, Z): return tag(SINISTRA.d(X, Y, Z), 17.4 + .05 * np.maximum(Y, 0) + X, .9)
def craterica(M, P, N, ao): # the colour of the layers is drawn by the game: here how it changes from place to place (.5 = as it is) and where the salts of the water have dried (1)
    X, Y, Z = P.T.astype(f4); ny = N[:, 1]; n1, n2, n3 = fbm(X, Y, Z, .07, 2, 91), fbm(X, Y * .3, Z, .26, 2, 92), fbm(X, Y, Z, .9, 2, 93); C = np.ones((len(P), 3)) * (.80 + .34 * n2 + .12 * n3)[:, None]
    C = C * (1 + (A3(1.10, .96, .90) - 1) * sm(.45, .7, n1)[:, None]); C = C * (1 - (.34 * sm(.55, .74, n2) * sm(.35, .1, np.abs(ny)))[:, None]) # redder here, darker where the water runs down
    V, T, *_ = M.leggi(X, Z); C = C * (1 - .34 * (sm(.62, .05, M.costola(T)) * sm(2, 7, Y))[:, None]) # the gullies are darker
    for c, y, w, v in M.bocche: e = np.sqrt(((T - c) / (w * .56)) ** 2 + ((Y - y - .6) / (w * .46)) ** 2 + ((V - v) / 4.3) ** 2); C = C * (1 - .40 * sm(1.7, 1.0, e))[:, None] # round the mouths the rock is wet (the night inside them is drawn by the game: BOCCHE_)
    C = C * (1 + (A3(1.16, 1.10, 1.02) - 1) * sm(.35, .8, ny)[:, None]); sale = sm(1.25, .25, Y + 1.4 * (n2 - .5)) * sm(-3, -.6, Y) * (.55 + .6 * n3); return np.clip(C * .5, 0, 1), np.clip(sale, 0, 1)
PARETI = {'cratere_d': (destra, LO_D, HI_D, .78, 13000, 3400, DESTRA), 'cratere_s': (sinistra, LO_S, HI_S, .72, 5200, 1400, SINISTRA)}
def fai(nome):
    f, lo, hi, h, tri, tril, M = PARETI[nome]; P, Q = rete_(f, lo, hi, h); dice(nome, 'punti', len(P)); primo = None; F = {}
    for suf, t in (('', tri), ('_l', tril)):
        pulito(); o = magra(oggetto('o', P, Q), t); p, i = legge(o); g = np.cross(p[i[:, 1]] - p[i[:, 0]], p[i[:, 2]] - p[i[:, 0]]); n = pendio(f, p, h * (.8 if not suf else 1.8)); i = i if (g * n[i].mean(1)).sum(1).mean() > 0 else i[:, ::-1]; i = i[p[i][:, :, 1].max(1) > -1.2]
        V, *_ = M.leggi(p[:, 0], p[:, 2]); dietro = (V[i].mean(1) < -3) & (n[i].mean(1)[:, 1] < .55) & (p[i][:, :, 1].mean(1) < 34); i = i[~dietro] if nome == 'cratere_d' else i # nobody ever sees it from behind
        us, inv = np.unique(i, return_inverse=True); p, n, i = p[us], n[us], inv.reshape(-1, 3)
        if primo is None: ao = ombra(p, n, i, 24., 80, suolo=0.); c, u = craterica(M, p, n, ao); V0 = np.hstack([c, ao[:, None], u[:, None]]); primo = KDTree(len(p)); [primo.insert(Vector(q), k) for k, q in enumerate(p)]; primo.balance(); V_ = V0
        else: V_ = np.array([np.mean([V0[k] for _, k, _ in primo.find_n(Vector(q), 3)], 0) for q in p])
        F.update({f'{nome}{suf}_p': p.astype(f4), f'{nome}{suf}_N': n.astype(f4), f'{nome}{suf}_u': np.stack([V_[:, 4], 0 * V_[:, 4]], 1).astype(f4), f'{nome}{suf}_c': np.clip(V_[:, :4], 0, 1).astype(f4), f'{nome}{suf}_i': i.astype(np.int32)}); dice('RISULTATO', nome + suf, len(p), 'punti', len(i), 'triangoli, da', np.round(p.min(0), 1), 'a', np.round(p.max(0), 1), 'luce', round(float(V_[:, 3].mean()), 2))
    np.savez(OUT + '/' + nome + '.npz', **F)
def verde(): # the water that comes out of the mouths and falls into the lake in one leap, clear of the rock
    P, N, U, C, I = [], [], [], [], []
    for M, f in ((DESTRA, destra), (SINISTRA, sinistra)):
        for t, su, w, vb in M.bocche:
            c = np.array([np.interp(t, M.T, M.Q[:, k]) for k in (0, 1)]); e = np.array([np.interp(t + 1, M.T, M.Q[:, k]) - np.interp(t - 1, M.T, M.Q[:, k]) for k in (0, 1)]); e /= np.hypot(*e); m = np.array([e[1], -e[0]]); a = c + m * 3; m = m if M.leggi(a[:1], a[1:])[0][0] > 0 else -m; v = np.arange(13, -12, -.2)
            def pelle(y, lati=(0,)):
                o = -99.
                for l in lati: k = np.nonzero(f(c[0] + e[0] * l + m[0] * v, np.full(len(v), y), c[1] + e[1] * l + m[1] * v) < 0)[0]; o = max(o, v[k[0]] if len(k) else -99.)
                return o
            su = su - .46 * w * .55; y = np.r_[su + .05, su - .15 - (su + .75) * np.linspace(0, 1, 26) ** 1.5]; dice('BOCCA', np.round(c + m * vb, 1), 'y', su + .46 * w * .55 + .6, 'larga', w); g0 = pelle(su - w * .30) - .2; pr = np.array([pelle(q, (-.42 * w, 0, .42 * w) if q < su - .4 * w else (0,)) for q in y]); dice('  pelle', t, np.round(pr[::3], 1), 'g0', round(g0, 1)); tp = np.sqrt(2 * np.maximum(su - y, 0) / 9.8); v0 = max([(p + .7 - g0) / k for p, k in zip(pr, tp) if k > .45] + [1.6]); g = g0 + v0 * tp
            y, g, tp = np.r_[su + .1, su + .08, y], np.r_[g0 - 5., g0 - 1.6, g], np.r_[-.9, -.3, tp]; x = np.linspace(-1, 1, 9); b = len(P); dice('CASCATA', t, 'alta', round(su, 1), 'velocita', round(v0, 1), 'piede', np.round(c + m * g[-1], 1)); L = w * (.40 + .26 * np.clip((su - y) / 26, 0, 1.2) ** .7)
            for k in range(len(y)):
                for a in x: q = g[k] + .55 * (1 - a * a) * min(1, max(0, tp[k])); P.append([c[0] + e[0] * a * L[k] + m[0] * q, y[k] - .25 * a * a * (tp[k] < .2), c[1] + e[1] * a * L[k] + m[1] * q]); N.append([m[0], .15, m[1]]); U.append([a * .5 + .5, (tp[k] + 1) / 10]); C.append([.5, .5, .5, np.clip((su - y[k]) / su, 0, 1)])
                if k: n = len(x); I += [q for j in range(n - 1) for q in ([b + (k - 1) * n + j, b + k * n + j, b + (k - 1) * n + j + 1], [b + (k - 1) * n + j + 1, b + k * n + j, b + k * n + j + 1])]
    N = np.array(N); np.savez(OUT + '/verde.npz', verde_p=np.array(P, f4), verde_N=(N / np.linalg.norm(N, axis=1, keepdims=True)).astype(f4), verde_u=np.array(U, f4), verde_c=np.array(C, f4), verde_i=np.array(I, np.int32)); dice('RISULTATO verde', len(P), 'punti', len(I), 'triangoli')
if __name__ == '__main__':
    if not SOLO or 'verde' in SOLO: verde()
    for nome in PARETI:
        if not SOLO or nome in SOLO: fai(nome)
