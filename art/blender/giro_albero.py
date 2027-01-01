"""Il grande albero dell'Isola (Gran Tour 92, game/giro.js, verso 1960 m): un ficus vecchissimo che ha messo radici ai due lati della strada; i rami scendono a terra e diventano colonne, la strada ci passa in mezzo
come in una cattedrale, e la chioma e' un tetto di 76 metri. Disegno nostro, scolpito con le distanze come gli scogli (usa gli attrezzi di scogli.py).
Misure in metri: x = di lato (a destra di chi arriva), y = su (0 = la strada a 1960 m), z = verso chi arriva. Almeno 11 m d'aria sopra le corsie.
  legno   tronco, archi, colonne, radici: fasci di fusti cresciuti insieme; ogni punto sa a che altezza del fusto sta e da che parte (la corteccia la disegna il gioco), il suo colore con l'ombra, quanto sole prende
  fili    le radici che pendono dai rami (si muovono col vento): x, da che altezza, z, fino a che altezza, grossezza, fase, se toccano terra, e quanto sole prendono in tre punti
  cupola  il verde scuro dentro la chioma;  fronde = le carte con le foglie (giro_case.py le fotografa): dove stanno, come guardano, quanta luce prendono
blender --background --python giro_albero.py -- cartella_uscita [only=legno,cupola,fili]      poi art/giro_pacco.py"""
import sys, os
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scogli.py'), encoding='utf-8').read(); exec(compile(_src.replace("__name__ == '__main__'", "False"), 'scogli.py', 'exec')) # its tools, without its work
from mathutils.bvhtree import BVHTree; from mathutils.kdtree import KDTree; from mathutils import Vector
LS = vN(A3(.06, .69, .72)); nr = np.linalg.norm # where the sun is
def via(Z): return -.118 * Z # the road climbs
def suolo(X, Z): a = np.abs(X); return via(Z) - .4 - .06 * np.maximum(a - 15, 0) - 10 * sm(36, 62, a) # the hill, as the game has it (core.js, alberoY)
# ---------------- i fusti
class Fascio: # a bundle of stems twisted and grown together along a line: L = [(x, y, z, radius)]; every stem is a round fold of its own, the furrow between two of them is sharp
    DI = {1: (0, 1.), 2: (.42, .70), 3: (.50, .62), 4: (.60, .54), 5: (.66, .50), 6: (.70, .47), 7: (.72, .42), 12: (.78, .28)} # how far from the middle the stems stand, how thick they are
    def __init__(s, L, n, seme, giri=.085, avvolte=0):
        s.L, s.n, s.seme, s.giri, s.avvolte = L, n, seme, giri, avvolte
    def linea(s, passo): # the middle line with a frame that does not twist, a ring every `passo` metres
        Q = np.array(curva_(s.L, 8)); l = np.concatenate([[0], np.cumsum(nr(np.diff(Q[:, :3], axis=0), axis=1))]); k = np.linspace(0, l[-1], max(4, int(round(l[-1] / passo)) + 1)); Q = np.stack([np.interp(k, l, Q[:, i]) for i in range(4)], 1); P, R = Q[:, :3], Q[:, 3]; T = vN(np.gradient(P, axis=0)); A = np.zeros_like(P); a = np.cross(T[0], (0, 0, 1) if abs(T[0][2]) < .9 else (1, 0, 0)); A[0] = a / nr(a)
        for i in range(1, len(P)): b = A[i - 1] - T[i] * (A[i - 1] @ T[i]); A[i] = b / nr(b)
        return P, R, A, np.cross(T, A), k
    def maglia(s, passo, lati): # points, normals, (across, along) in metres, how deep in the furrow, quads
        P, R, A, B, l = s.linea(passo); g = np.random.default_rng(s.seme); off, rs = s.DI[s.n]; V, N, U, D, I = [], [], [], [], []; m = len(P)
        def tubo_(C, r, fuori, fm, k, u0, giu): # one stem: its line, its radius, which way is out, how far round it is seen
            T = vN(np.gradient(C, axis=0)); o = fuori - T * (fuori * T).sum(1)[:, None]; o = vN(o); b = np.cross(T, o); ph = np.linspace(-fm, fm, k + 1); n = o[:, None] * np.cos(ph)[None, :, None] + b[:, None] * np.sin(ph)[None, :, None]; v = C[:, None] + n * r[:, None, None]; j = sum(len(x) for x in V); V.append(v.reshape(-1, 3)); N.append(n.reshape(-1, 3)); U.append(np.stack([np.broadcast_to(ph * r.mean(), v.shape[:2]), np.broadcast_to(l[:, None] + u0, v.shape[:2])], -1).reshape(-1, 2)); D.append(np.broadcast_to(1 - giu * (np.abs(ph) / fm) ** 2.2, v.shape[:2]).ravel())
            q = (np.arange(m - 1)[:, None] * (k + 1) + np.arange(k)[None]).ravel() + j; I.append(np.stack([q, q + 1, q + k + 2, q + k + 1], 1))
        if s.n == 1: tubo_(P, R, np.tile([0., 1, .001], (m, 1)) if abs(P[0, 1] - P[-1, 1]) < .8 * l[-1] else A, 2.0, lati + 3, 7 * g.random(), .25)
        else:
            D0 = 2 * off * math.sin(math.pi / s.n); fm = math.pi / 2 + math.pi / s.n - math.acos(min(1, D0 / (2 * rs))) + .17
            for j in range(s.n):
                an = 2 * math.pi * j / s.n + g.normal() * .10 + s.giri * l + .16 * np.sin(l * .31 + g.random() * 6); o = R * off * (1 + .14 * np.sin(l * .23 + g.random() * 6)); r = R * rs * (.94 + .16 * g.random()) * (1 + .12 * np.sin(l * .47 + g.random() * 6)); fu = A * np.cos(an)[:, None] + B * np.sin(an)[:, None]; tubo_(P + fu * o[:, None], r, fu, fm, lati, 7 * g.random(), .62)
        for j in range(s.avvolte): # thinner roots that climb round it
            an = 6.28 * g.random() + (.17 + .10 * g.random()) * (1 if g.random() < .6 else -1) * l + .5 * np.sin(l * .27 + g.random() * 6); fu = A * np.cos(an)[:, None] + B * np.sin(an)[:, None]; r = R * (.11 + .06 * g.random()); tubo_(P + fu * (R * (1.06 + .05 * np.sin(l * .6)))[:, None], r, fu, 1.9, max(3, lati), 7 * g.random(), .35)
        return [np.concatenate(x) for x in (V, N, U, D, I)]
TR = -25.5 # the trunk
LEGNO = [Fascio([(TR, -6, 0, 8.4), (TR, -1.5, 0, 7.0), (TR + .2, 3, .1, 5.3), (TR + .5, 8, .2, 4.7), (TR + .8, 12.5, .2, 4.9), (TR + .2, 17, -.5, 3.6), (TR - .6, 21.5, -1, 1.9)], 12, 1, .075, 5),
    # i tre archi: dal tronco, sopra la strada, fino a terra dall'altra parte; non ce n'e' uno uguale all'altro
    Fascio([(-24.5, 7, 1.4, 2.7), (-20.2, 13.0, 2.2, 2.2), (-13.6, 17.2, 1.8, 1.9), (-5, 18.5, .4, 1.75), (3.5, 19.4, -.3, 1.55), (12, 17.6, .2, 1.5), (18.6, 13.2, .1, 1.65), (21.9, 7.6, -.5, 1.95), (23.6, 2.0, -.4, 2.5), (24.2, -4, 0, 3.6)], 6, 2, .085, 2),
    Fascio([(-25.5, 7, -3.5, 2.4), (-21.4, 13.2, -8.0, 1.8), (-14.5, 16.2, -12.6, 1.5), (-5.5, 18.8, -14.6, 1.36), (4.5, 18.0, -15.0, 1.28), (13.5, 16.3, -14.0, 1.25), (19.8, 11.2, -13.4, 1.36), (22.3, 5.0, -13.6, 1.7), (23.3, -3.5, -13.2, 2.6)], 5, 3, .09, 1),
    Fascio([(-26, 9, 3.5, 2.2), (-22.6, 15.6, 8.0, 1.62), (-15.5, 19.6, 11.4, 1.42), (-6, 20.6, 13.8, 1.26), (3.5, 22.0, 14.0, 1.15), (13, 19.6, 13.0, 1.12), (19.6, 14.4, 12.6, 1.2), (22.9, 7.5, 11.4, 1.45), (24.4, -4, 11.3, 2.4)], 5, 4, .095, 2),
    # le colonne: radici venute giu' dai rami, diventate fusti
    Fascio([(-17.4, 18.0, 10.9, .55), (-18.9, 12, 11.9, .66), (-18.7, 5, 11.7, .78), (-19.3, 0, 12.3, 1.05), (-19.6, -4, 12.4, 1.8)], 4, 5), Fascio([(-16.6, 15.2, -11.2, .55), (-18.6, 9, -12.5, .70), (-18.8, 3, -12.3, .92), (-19.3, -3, -12.9, 1.6)], 4, 6),
    Fascio([(17.6, 14.2, -.2, .5), (18.9, 8, .8, .58), (19.0, 2, 1.1, .78), (19.5, -4, 1.5, 1.4)], 3, 7), Fascio([(26.5, 15, 4, .9), (28.1, 9, 5.7, .95), (28.2, 2, 6.0, 1.3), (28.9, -5, 6.7, 2.3)], 4, 8), Fascio([(25, 14.5, -5, .8), (27.0, 8, -6.8, .95), (27.2, 1, -7.0, 1.3), (27.9, -5, -7.5, 2.2)], 4, 9),
    Fascio([(-35, 15.5, 7, 1.0), (-36.4, 9, 8.4, 1.0), (-36.7, 1, 8.9, 1.5), (-37.4, -6, 9.5, 2.5)], 4, 10), Fascio([(18.8, 15.4, 13, .42), (20.3, 8, 14.3, .50), (20.3, 1, 14.5, .70), (20.7, -4, 14.9, 1.2)], 3, 11),
    # i rami che portano la chioma
    Fascio([(-25, 13, 1, 2.3), (-28, 20, 1.5, 1.7), (-31, 26, 2, 1.1), (-33, 31, 2, .6)], 4, 12), Fascio([(-24.5, 13, -2, 2.2), (-19, 21, -4.0, 1.6), (-12.5, 27, -5, 1.1), (-7, 32, -5, .6)], 4, 13), Fascio([(-6, 18.5, .6, 1.3), (-2, 23, .8, 1.0), (4, 28, .4, .7), (8, 32, 0, .4)], 3, 14),
    Fascio([(11, 18.2, .2, 1.2), (17, 22.5, -.4, .95), (23.5, 26, -1.2, .55)], 3, 15), Fascio([(18.8, 13.4, .2, 1.3), (25.6, 17, 2.7, 1.05), (32, 19.6, 4, .6)], 3, 16), Fascio([(-27, 11, 2, 2.2), (-34.5, 16.2, 5.5, 1.5), (-42, 20, 7, .8)], 4, 17), Fascio([(-16, 19.6, 11.2, 1.05), (-20, 24, 14, .75), (-24, 27, 16, .4)], 3, 18), Fascio([(4, 22.0, 14.0, .95), (9.5, 25, 16.6, .7), (15, 27, 18, .4)], 3, 19),
    Fascio([(-5, 18.9, -14.6, 1.0), (-9, 21.5, -19, .75), (-14, 23.5, -24, .4)], 3, 20), Fascio([(5, 18.2, -15, .95), (9, 20.5, -19, .7), (14, 22, -23, .4)], 3, 21)]
for q in LEGNO[11:21]: q.L = q.L[:-1] + [q.L[-1][:3] + (.08,)] # every branch ends in a thin tip among the leaves
_g = np.random.default_rng(5)
for k, (a, L) in enumerate([(.35, 11), (.95, 9), (1.45, 13), (1.95, 12), (2.5, 14), (3.2, 12), (4.0, 10), (4.7, 9), (5.4, 11), (5.95, 10)]): # the great roots that leave the trunk and sink into the hill (0 = towards the road, a quarter of a turn = towards who arrives)
    P = []; d = 0.; an = a; x, z = TR + 4.0 * math.cos(a), 4.0 * math.sin(a)
    for i, r in enumerate((1.75, 1.35, 1.05, .78, .55, .34)): P.append((min(x, -17.6 - .5 * r), suolo(x, z) + (2.9, 1.25, .55, .22, .0, -.35)[i], z, r)); an += _g.normal() * .28; x += math.cos(an) * L / 5; z += math.sin(an) * L / 5
    LEGNO.append(Fascio(P, 1, 30 + k))
for k, (x0, z0, r, an0, L) in enumerate([(24, 0, 1.3, 1.9, 9), (24, 0, 1.3, .6, 8), (24, 0, 1.2, 2.9, 5.5), (23.3, -13, 1.0, 2.0, 6), (24.4, 11.3, .95, 1.3, 7), (24.4, 11.3, .9, 2.6, 5), (28.6, 6.3, .8, .9, 6)]): # and those of the columns
    P = []; an = an0; x, z = x0 + 1.4 * math.cos(an), z0 + 1.4 * math.sin(an)
    for i, q in enumerate((1., .8, .6, .42, .26)): P.append((max(x, 17.6 + .5 * r), suolo(x, z) + (1.5, .65, .25, .05, -.3)[i], z, r * q)); an += _g.normal() * .3; x += math.cos(an) * L / 4; z += math.sin(an) * L / 4
    LEGNO.append(Fascio(P, 1, 50 + k))
def fette(ax, lo, hi): return tuple(slice(*np.searchsorted(a, (l, h))) for a, l, h in zip(ax, lo, hi))
def legno(l=False): # everything in one net of triangles
    V, N, U, D, I = [], [], [], [], []; j = 0
    for q in LEGNO:
        r = np.mean([p[3] for p in q.L]); v, n, u, d, i = q.maglia((2.0 if q.n > 1 else 2.2) * (1.9 if l else 1) * (1.25 if r > 3 else 1), (2 if q.n > 1 else 2) if l else (4 if q.n in (2, 3, 4) else 3)); V.append(v); N.append(n); U.append(u); D.append(d); I.append(i + j); j += len(v)
    V, N, U, D, I = (np.concatenate(x) for x in (V, N, U, D, I)); I = np.concatenate([I[:, :3], I[:, [0, 2, 3]]]); g = np.cross(V[I[:, 1]] - V[I[:, 0]], V[I[:, 2]] - V[I[:, 0]]); m = (g * N[I].mean(1)).sum(1) < 0; I[m] = I[m][:, ::-1]; return V, N, U, D, I
# ---------------- la chioma: ciuffi tondi uno accanto all'altro
CIUFFI = [(-41, 21, 10, 8.5, 5.4, 7.5), (-31, 26, 15, 9, 5.8, 7.5), (-20, 29.6, 18, 9.5, 6.2, 7.5), (-8, 31.2, 20, 9.6, 6.2, 7.5), (4, 30.4, 20, 9.2, 6, 7.5), (15.5, 27.8, 18, 8.8, 5.6, 7.5), (26, 23.8, 14, 8.2, 5.2, 7.2), (34.5, 18.8, 9, 7, 4.6, 6.5), # the edge that looks at who arrives
    (-46, 22.5, 0, 8, 5.2, 8), (-38, 28.5, 1, 9.5, 6.2, 9), (-28, 34, 2, 10.5, 7, 9.5), (-16, 37.4, 3, 11, 7.5, 10), (-4, 38, 3, 11, 7.5, 10), (8, 35.6, 2, 10.5, 7, 9.5), (19, 31.8, 1, 9.5, 6.5, 9), (29, 26.8, 0, 8.6, 5.8, 8.5), (36.5, 21.2, -1, 7, 4.8, 7), # the top
    (-30, 22.5, 6, 8, 4.5, 8), (-19, 24.2, 9, 8, 4.6, 8), (-7, 25.6, 10, 8.5, 4.6, 8), (5, 25.8, 10, 8.5, 4.6, 8), (16, 23.6, 9, 8, 4.4, 8), (25, 19.8, 6, 7, 4.2, 7.5), # the ceiling
    (-29, 21, -9, 8, 4.4, 8), (-18, 22.2, -10, 8, 4.5, 8), (-6, 23.4, -11, 8.5, 4.5, 8), (6, 23.2, -11, 8.5, 4.5, 8), (17, 21.2, -11, 8, 4.4, 8), (26, 17.8, -8, 7, 4, 7),
    (-36, 20.5, -19, 8, 4.8, 7.5), (-24, 22.0, -23, 8, 4.8, 7.5), (-12, 23.6, -25, 8.5, 4.8, 7.5), (0, 23.8, -25.5, 8.5, 4.8, 7.5), (12, 22.0, -24, 8, 4.6, 7.5), (22, 18.6, -21, 7, 4.2, 7)]
def chioma(X, Y, Z):
    d = np.full(X.shape, 9., f4); griglia_ = X.ndim == 3
    if griglia_: ax = X[:, 0, 0], Y[0, :, 0], Z[0, 0, :]
    for cx, cy, cz, a, b, c in CIUFFI:
        m = 3.; lo, hi = A3(cx - a - m, cy - b - m, cz - c - m), A3(cx + a + m, cy + b + m, cz + c + m); s = fette(ax, lo, hi) if griglia_ else np.all([(w > l) & (w < h) for w, l, h in zip((X, Y, Z), lo, hi)], 0)
        if (griglia_ and min(i.stop - i.start for i in s) < 1) or not X[s].size: continue
        x, y, z = X[s], Y[s], Z[s]; e = tag(ell_(x, y, z, (cx, cy, cz), (a, b, c)), cy - .52 * b - y, 1.6); d[s] = fus(d[s], e, 1.5)
    n = rum(X, Y, Z, .30, 61); return d - 1.9 * (n - .5) - 1.1 * (rum(X, Y, Z, .62, 62) - .5)
# ---------------- la luce
def raggi(n): i = np.arange(n) + .5; r = np.sqrt(i / n); a = i * 2.399963; return np.stack([r * np.cos(a), np.sqrt(1 - r * r), r * np.sin(a)], 1)
def cielo_(b, P, N, raggio=16., n=64, su=.14): # how much of the sky every point sees
    D = raggi(n); A = np.ones(len(P))
    for k in range(len(P)):
        m = N[k]; t = A3(1, 0, 0) if abs(m[1]) > .9 else A3(0, 1, 0); x = np.cross(t, m); x /= nr(x); R = D @ np.stack([x, m, np.cross(x, m)]); O = Vector(P[k] + m * su); s = 0.
        for q in R:
            h = b.ray_cast(O, Vector(q), raggio)[3]
            if h is not None: s += (1 - h / raggio) ** .6
            elif q[1] < 0: s += .30 * -q[1] # (the ground sends some light back)
        A[k] = 1 - s / n
    return A
def sole_(bb, P, N, su=.20, n=9): # how much of the sun: bb = [(surfaces, how much they let through)]
    g = np.random.default_rng(3); D = [Vector(vN(LS + .055 * g.normal(size=3))) for _ in range(n)]; A = np.zeros(len(P))
    for k in range(len(P)):
        O = Vector(P[k] + N[k] * su); s = 0.
        for q in D:
            t = 1.
            for b, passa in bb:
                if b.ray_cast(O, q, 120.)[3] is not None: t *= passa
            s += t
        A[k] = s / n
    return A
OCCHI = [A3(x, via(z) + y, z) for z, y in ((150, 5), (110, 5.5), (80, 5.5), (58, 5.5), (42, 5.5), (30, 5.5), (20, 5.5), (11, 5.5), (3, 5.5), (-5, 5.5), (-12, 6)) for x in (-9, 0, 9)] # where who drives looks from
def visibile(b, P, N, su=.15, faccia=-.12, salta=0.): # is the point seen from the road
    O = np.zeros(len(P), bool)
    for k in range(len(P)):
        o = P[k] + N[k] * su
        for e in OCCHI:
            v = e - o; l = nr(v); v = v / l
            if e[2] < o[2] + 1.5 or v @ N[k] < faccia: continue
            h = b.ray_cast(Vector(o), Vector(v), l)[3]
            if h is None or h < salta: O[k] = True; break
    return O
def albero_(P, I): return BVHTree.FromPolygons(P.tolist(), I.tolist())
mx = lambda C, s, k: C + (visto(s) - C) * np.clip(np.broadcast_to(k, (len(C),)), 0, 1)[:, None]
def corteccia(P, N, cielo, fondo): # ash and honey, darker between one stem and the next, moss on whatever looks up, a little earth at the foot
    X, Y, Z = P.T.astype(f4); ny = N[:, 1]; C = np.repeat(visto('#b6906c')[None], len(P), 0); C = mx(C, '#cdb08a', .8 * sm(.48, .74, fbm(X, Y * .35, Z, .16, 2, 71))); C = mx(C, '#94704f', .6 * sm(.52, .76, fbm(X, Y * .3, Z, .22, 2, 72)))
    m = sm(.30, .80, ny + .5 * (rum(X, Y, Z, .35, 73) - .5)) * sm(.30, .55, fbm(X, Y, Z, .30, 2, 74) + .12); C = mx(C, '#8c9a4c', .80 * m); C = mx(C, '#a9b45a', .5 * m * sm(.5, .8, rum(X, Y, Z, .9, 75))); C = mx(C, '#8a6a4a', .55 * sm(2.2, .0, Y - suolo(X, Z)))
    w = np.clip(.16 + .84 * cielo, 0, 1)[:, None]; C = C * (w + (1 - w) * np.array([.50, .36, .26]) * .50); q = np.clip(fondo, 0, 1)[:, None]; return C * (q + (1 - q) * np.array([.34, .22, .16]))
def scrivi(F, nome, P, N, U, C, I, buchi=None): # U by corners
    k = I.ravel(); F.update({f'{nome}_P'.replace('_P', '_p'): P[k].astype(f4), f'{nome}_N': N[k].astype(f4), f'{nome}_u': U.reshape(-1, 2).astype(f4), f'{nome}_c': np.clip(C[k], 0, 1).astype(f4), f'{nome}_i': np.arange(len(k)).reshape(-1, 3).astype(np.int32)}); dice(nome, len(I), 'triangoli, da', P.min(0).round(1), 'a', P.max(0).round(1), 'u', U.reshape(-1, 2).min(0).round(1), U.reshape(-1, 2).max(0).round(1))
def verso_(f, P, I, h): g = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); n = pendio(f, P, h); return (I if (g * n[I].mean(1)).sum(1).mean() > 0 else I[:, ::-1]), n
if __name__ == '__main__':
    W = OUT + '/albero.npz'; F = dict(np.load(W)) if SOLO and os.path.exists(W) else {}; fa = lambda n: not SOLO or n in SOLO
    LO, HI = (-57, -7, -35), (46, 48, 30)
    # the green inside the crown, always needed for the light
    Pc, Qc = rete_(lambda X, Y, Z: chioma(X, Y, Z) + 1.0, LO, HI, .75); dice('cupola: punti', len(Pc)); pulito(); pc, ic = legge(magra(oggetto('c', Pc, Qc), 3600)); ic, nc = verso_(chioma, pc, ic, .5); bc = albero_(pc, ic)
    pl, nl, ul, dl, il = legno(); bl = albero_(pl, il); tutti = albero_(np.vstack([pl, pc]), np.vstack([il, ic + len(pl)])); dice('legno intero', len(il)); bb = [(bl, 0.), (bc, .10)]
    if fa('legno'):
        for suf in ('',):
            p, n, uu, fo, i = legno(bool(suf)); g = p[i].mean(1); sopra = (p[i][:, :, 1] > suolo(p[i][:, :, 0], p[i][:, :, 2]) - .5).any(1); i, g = i[sopra], g[sopra]; ve = np.zeros(len(i), bool)
            for w in ((.34, .33, .33), (.72, .14, .14), (.14, .72, .14), (.14, .14, .72), (.46, .46, .08), (.46, .08, .46), (.08, .46, .46)): k = np.flatnonzero(~ve); a_ = np.array(w)[None, :, None]; ve[k] = visibile(tutti, (p[i[k]] * a_).sum(1), vN((n[i[k]] * a_).sum(1)), .10, -.3) # (many points: a fold half hidden must stay whole)
            i = i[ve]; u = np.unique(i); ci, so = np.ones(len(p)), np.ones(len(p))
            ci[u] = cielo_(tutti, p[u], n[u]); so[u] = sole_(bb, p[u], n[u]); c = np.hstack([corteccia(p, n, ci, fo), so[:, None]]); scrivi(F, 'legno' + suf, p, n, (uu[i] + [4, 1]) / [4, 12], c, i)
    if fa('cupola'):
        for suf, t in (('', 3600), ('_l', 900)):
            if suf: pulito(); p, i = legge(magra(oggetto('c', Pc, Qc), t)); i, n = verso_(chioma, p, i, .9)
            else: p, i, n = pc, ic, nc
            g = p[i].mean(1); gn = vN(n[i].mean(1)); ve = visibile(bc, g, gn, .2, -.3); u = np.unique(i); vv = np.zeros(len(p), bool); vv[u] = visibile(bc, p[u], n[u], .2, -.25); i = i[ve | vv[i].any(1)]; u = np.unique(i); ci, so = np.ones(len(p)), np.ones(len(p)); ci[u] = cielo_(bc, p[u], n[u], 12., su=.35); so[u] = sole_([(bc, .12)], p[u], n[u], .4)
            X, Y, Z = p.T.astype(f4); C = np.repeat(visto('#2f6b33')[None], len(p), 0); C = mx(C, '#4f8f3a', .7 * sm(.45, .75, fbm(X, Y, Z, .2, 2, 81))); C = mx(C, '#234f33', .6 * sm(.3, -.5, n[:, 1])); scrivi(F, 'cupola' + suf, p, n, np.zeros((len(i), 3, 2)) + .5, np.hstack([C * (.25 + .75 * ci)[:, None], so[:, None]]), i)
        # the cards with the leaves: here and there on the whole crown, none too near to another, only where somebody can see them
        g = np.random.default_rng(21); Ps, Qs = rete_(chioma, LO, HI, .9); pulito(); ps, is_ = legge(oggetto('s', Ps, Qs)); is_, ns = verso_(chioma, ps, is_, .8); ar = nr(np.cross(ps[is_[:, 1]] - ps[is_[:, 0]], ps[is_[:, 2]] - ps[is_[:, 0]]), axis=1); w = np.cumsum(ar) / ar.sum(); M = 16000; j = np.searchsorted(w, g.random(M)); a, b = g.random((2, M)); a, b = np.where(a + b > 1, 1 - a, a), np.where(a + b > 1, 1 - b, b); q = ps[is_[j, 0]] * (1 - a - b)[:, None] + ps[is_[j, 1]] * a[:, None] + ps[is_[j, 2]] * b[:, None]; m = vN(ns[is_[j]].mean(1)); kd = KDTree(M); [kd.insert(Vector(x), k) for k, x in enumerate(q)]; kd.balance(); tolti = np.zeros(M, bool); tieni = []
        for k in range(M):
            if tolti[k]: continue
            tieni.append(k); [tolti.__setitem__(l, True) for _, l, _ in kd.find_range(Vector(q[k]), 2.45)]
        q, m = q[tieni], m[tieni]; ve = visibile(bc, q, m, .3, -.45, 1.6); dice('carte', len(q), 'viste', int(ve.sum())); q, m = q[ve], m[ve]
        for b in LEGNO[11:21]: # where a branch goes in among the leaves, a few of them close round it
            P_, R_ = b.linea(.4)[:2]; d = chioma(*P_.T); k = np.flatnonzero(d < .5); i = int(k[0]) if len(k) else len(P_) - 1; T_ = vN(P_[min(i + 2, len(P_) - 1)] - P_[max(i - 2, 0)])
            for h in range(5): a = 1.2566 * h + .4; o = A3(math.cos(a) * 1.0, math.sin(a) * .8, 1.1 + .5 * (h % 2)) * (.55 + .8 * R_[i]); q = np.vstack([q, P_[i] + T_ * .7 + o]); m = np.vstack([m, vN(A3(o[0] * .5, o[1] * .5 + .2, 1.))])
        ci, so = cielo_(bc, q, m, 12., su=.6), sole_([(bc, .12), (bl, .2)], q, m, .9); dd = vN(m + .42 * g.normal(size=m.shape) + [0, -.05, .10])
        o = np.argsort(-(g.random(len(q)) + .9 * (m[:, 2] > .15) + .5 * (q[:, 1] > 24))); Y = q[:, 1]; verde = np.clip(.25 + .5 * sm(16, 34, Y) + .35 * m[:, 1] + .25 * g.normal(size=len(q)), 0, 1); F.update(fronde_p=q[o].astype(f4), fronde_n=dd[o].astype(f4), fronde_m=m[o].astype(f4), fronde_a=np.stack([g.random(len(q)), .5 + .5 * g.random(len(q)), ci, so, verde, g.integers(2, size=len(q)).astype(float)], 1)[o].astype(f4)); dice('sole', so.mean().round(2), 'cielo', ci.mean().round(2))
    if fa('fili'): # the roots that hang from the branches: over the lanes they stop high up, at the sides they reach for the ground
        g = np.random.default_rng(9); L = []; RA = [q.linea(2.)[:2] for q in LEGNO[1:4]] + [q.linea(2.)[:2] for q in LEGNO[11:21]]
        for k in range(96):
            P_, R_ = RA[int(g.integers(3)) if k < 64 else 3 + int(g.integers(10))]; t = g.random() * (len(P_) - 1.01); i = int(t); p = P_[i] + (P_[i + 1] - P_[i]) * (t - i); r = R_[i]
            if p[1] < 12: continue
            x, z = p[0] + r * .5 * g.normal(), p[2] + r * .5 * g.normal(); y0 = p[1] - r * .7; terra = abs(x) >= 16 and g.random() < .45; y1 = via(z) + 11.2 + 3.5 * g.random() if abs(x) < 16 else suolo(x, z) + (-.3 if terra else 2 + 7 * g.random())
            if y0 - y1 < 2: continue
            L.append((x, y0, z, y1, (.07 + .10 * g.random() ** 2) * (1 if abs(x) < 16 else 1.6), g.random() * 6.28, float(terra)))
        L = np.array(L); so = np.stack([sole_(bb, np.stack([L[:, 0], L[:, 1] + (L[:, 3] - L[:, 1]) * v, L[:, 2]], 1), np.tile([0, 0, 1.], (len(L), 1)), .3) for v in (.15, .5, .9)], 1); F['fili'] = np.hstack([L, so]).astype(f4); dice('fili', len(L))
    if fa('terra'): # the ground and the road under the crown: how much sky, how much sun (the spots of light between the leaves are made by the game), on a grid of 1.75 metres
        bo = albero_(F['cupola_l_p'], F['cupola_l_i']); xs, zs = np.arange(-60, 60.1, 1.75), np.arange(40, -100.1, -1.75); Z, X = np.meshgrid(zs, xs, indexing='ij'); P = np.stack([X, np.where(abs(X) < 15.2, via(Z), suolo(X, Z)), Z], -1).reshape(-1, 3); N = np.tile([0, 1., 0], (len(P), 1))
        F['terra'] = np.stack([cielo_(tutti, P, N, 45., 48, .1), sole_([(bl, 0.), (bo, 0.)], P, N, .1)], 1).astype(f4); F['terra_g'] = np.array([xs[0], zs[0], 1.75, len(xs), len(zs)], f4); dice('terra', len(xs), len(zs), 'cielo', F['terra'][:, 0].min().round(2), 'sole', F['terra'][:, 1].mean().round(2))
    if fa('posati'): # where the cockatiels sit, white among the leaves like flowers: on the arch that is seen first and along the edge of the crown that looks at who arrives
        g = np.random.default_rng(31); P_, R_ = LEGNO[3].linea(.5)[:2]; L = []; x0 = -15.
        for p, r in zip(P_, R_):
            if p[0] > x0 and p[0] < 15.5: L.append((p[0], p[1] + 1.08 * r, p[2], .9 * g.normal(), 0)); x0 = p[0] + 2.4 + 2.6 * g.random()
        q, m = F['fronde_p'].astype(float), F['fronde_m'].astype(float); OCCHI[:] = [A3(x, via(z) + 5, z) for z in (170, 130, 100) for x in (-6, 6)]; k = np.flatnonzero((m[:, 2] > .30) & (m[:, 1] > -.35) & (q[:, 2] > 9) & (q[:, 1] > 17) & (q[:, 1] < 35)); k = k[visibile(tutti, q[k] + m[k] * 1.5, m[k], .1, -1.)]; n = len(L)
        for i in k[np.argsort(g.random(len(k)))]:
            p = q[i] + m[i] * (1.9 - .8 * max(m[i][1], 0)) + [0, .1, 0]
            if all(nr(p - A3(*l[:3])) > 4.3 for l in L): L.append((*p, 1.1 * g.normal(), 1))
            if len(L) >= n + 34: break
        F['posati'] = np.array(L, f4); dice('posati', n, len(L) - n, F['posati'][:, :3].min(0).round(1), F['posati'][:, :3].max(0).round(1))
    np.savez(W, **F); dice('fatto')
