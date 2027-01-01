"""Le cose della cena con delitto (pista 102, game/persone.js): un indizio per ogni persona (la torta fumante col mestolo, il vassoio con la campana, il microfono, il cilindro con tre carte e la bacchetta,
il timone, la tavolozza col pennello) e le posate d'argento. Disegno nostro. Stesso modo delle persone (persone.py, da cui vengono gli attrezzi): la forma vera e' a strati di distanze; la forma leggera qui
si costruisce a mano, pezzo per pezzo, e su di lei si fotografano colore, rilievo, lucido e ombre. Si modella alto circa mezzo metro e diritto; alla fine ogni cosa e' inclinata verso chi guarda, alta 1, centrata.
blender --background --python indizi.py -- cartella nome [campioni=32] [lato=768]      -> cartella/nome.npz (e una fotografia nome_vista.png)      nomi: torta vassoio microfono cilindro timone tavolozza"""
import os; _t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'persone.py'), encoding='utf-8').read(); exec(_t[:_t.index('# ================= LA TESTA =================')]); exec(_t[_t.index('# ================= IN BLENDER ================='):_t.index('if PROVA and not TESTE:')])
LATO = next((int(a[5:]) for a in ARG if a.startswith('lato=')), 768)
def tornio(X, Y, Z, c, n, prof, k=.9): # un pezzo tornito con la distanza vera (quella di persone.py e' solo per le forme dolci): prof = [(altezza lungo n, raggio)...], anche con facce piatte e rientranze; si chiude da solo sull'asse
    n = vN(A3(*n)); x, y, z = X - c[0], Y - c[1], Z - c[2]; h = (x * n[0] + y * n[1] + z * n[2]).astype(f4); ro = np.sqrt(np.maximum(x * x + y * y + z * z - h * h, 0)).astype(f4); Q = [tuple(map(float, q)) for q in prof]; Q = ([(Q[0][0], 0.)] if Q[0][1] > 1e-9 else []) + Q + ([(Q[-1][0], 0.)] if Q[-1][1] > 1e-9 else []); d2, fu = None, np.zeros(h.shape, bool)
    for (h0, r0), (h1, r1) in zip(Q, Q[1:] + Q[:1]):
        dh, dr = h1 - h0, r1 - r0
        if max(r0, r1) > 1e-9 and dh * dh + dr * dr > 1e-16: t = np.clip(((h - h0) * dh + (ro - r0) * dr) / (dh * dh + dr * dr), 0, 1); e = (h - h0 - t * dh) ** 2 + (ro - r0 - t * dr) ** 2; d2 = e if d2 is None else np.minimum(d2, e)
        if h0 != h1: fu ^= ((h0 > h) != (h1 > h)) & (ro < r0 + (h - h0) * (dr / dh))
    return np.where(fu, -1, 1) * np.sqrt(d2)
# ================= LA FORMA LEGGERA: pezzi semplici, ognuno col suo foglio in metri =================
I3 = np.eye(3); asse_ = lambda n: (lambda y: (lambda x: np.stack([x, y, np.cross(x, y)], 1))(vN(np.cross(y, A3(0, 0, 1) if abs(y[2]) < .9 else A3(1, 0, 0)))))(vN(A3(*n))) # una terna con y lungo n
class Basso: # V punti, F facce (3 o 4 punti), U foglio per ogni angolo
    def __init__(s, V, F, U, dens=1., g=None): s.V, s.F, s.U, s.dens, s.g = np.asarray(V, float), F, U, dens, g
    def t(s, R=I3, c=(0, 0, 0)): return Basso(s.V @ np.asarray(R).T + A3(*c), s.F if np.linalg.det(R) > 0 else [f[::-1] for f in s.F], s.U if np.linalg.det(R) > 0 else [u[::-1] for u in s.U], s.dens, s.g)
def fette(n, lung, pezzi): # una striscia lunga si taglia: n spicchi lunghi 'lung' in tutto; pezzi < 0 = tutti uguali, uno sopra l'altro. Torna per ogni spicchio (da, a)
    u = pezzi is not None and pezzi < 0; k = abs(pezzi) if pezzi else max(1, round(lung / .40)); q = [i * k // n for i in range(n)]; p0 = [q.index(j) for j in q]; e = lung / n; return [((i - p0[i]) * e + (0 if u else q[i] * (lung / k + .06)), (i + 1 - p0[i]) * e + (0 if u else q[i] * (lung / k + .06))) for i in range(n)]
def b_giro(prof, n, c=(0, 0, 0), E=None, a0=0., a1=TAU, dens=1., sx=1., sz=1., pezzi=None): # [(altezza, raggio)] dal basso in alto, fuori; raggio 0 = chiuso
    prof = [(float(h), float(r)) for h, r in prof]; A = np.linspace(a0, a1, n + 1); V, F, U = [], [], []; L = np.concatenate([[0], np.cumsum([math.hypot(prof[i + 1][0] - prof[i][0], prof[i + 1][1] - prof[i][1]) for i in range(len(prof) - 1)])]); rm = max(r for _, r in prof)
    for h, r in prof: V += [(math.sin(a) * r * sx, h, math.cos(a) * r * sz) for a in A]
    N = n + 1; X = fette(n, (a1 - a0) * rm * dens, pezzi); X = [(a / dens, b / dens) for a, b in X]
    for j in range(len(prof) - 1):
        r0, r1 = prof[j][1], prof[j + 1][1]
        for i in range(n):
            q = [j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i]; u = [(X[i][0], L[j]), (X[i][1], L[j]), (X[i][1], L[j + 1]), (X[i][0], L[j + 1])]
            if r0 < 1e-6: q, u = [q[0], q[2], q[3]], [u[0], u[2], u[3]]
            elif r1 < 1e-6: q, u = q[:3], u[:3]
            F.append(q); U.append(u)
    b = Basso(V, F, U, dens); return b.t(I3 if E is None else E, c)
def b_disco(r, n, c, E, buco=0., dens=1., anelli=1, sx=1., sz=1.): # un tondo piatto che guarda lungo l'asse y di E; foglio visto da davanti
    V, F, U = [], [], []; A = np.linspace(0, TAU, n, endpoint=False); rr = np.linspace(r, buco, anelli + 1)
    for k in rr[:-1] if buco < 1e-6 else rr: V += [(math.sin(a) * k * sx, 0, math.cos(a) * k * sz) for a in A]
    m = len(rr) - 1 if buco >= 1e-6 else len(rr) - 2
    for j in range(m):
        for i in range(n): i2 = (i + 1) % n; F.append([j * n + i, j * n + i2, (j + 1) * n + i2, (j + 1) * n + i])
    if buco < 1e-6: V.append((0, 0, 0)); F += [[m * n + i, m * n + (i + 1) % n, len(V) - 1] for i in range(n)]
    V = np.array(V, float); U = [[(V[k, 0], -V[k, 2]) for k in f] for f in F]; return Basso(V, F, U, dens).t(E, c)
def b_tubo(P, r, n, dens=1., tappi=True, v0=0.): # un tubo lungo una linea
    P = np.asarray(P, float); m = len(P); r = np.broadcast_to(np.asarray(r, float), (m,)); T = vN(np.gradient(P, axis=0)); q = A3(0, 1, 0) if abs(T[0][1]) < .9 else A3(1, 0, 0); N = vN(q - T[0] * (q @ T[0])); V, F, U = [], [], []; A = np.linspace(0, TAU, n + 1); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); rm = r.max()
    for i in range(m): N = vN(N - T[i] * (N @ T[i])); B = np.cross(T[i], N); V += [P[i] + r[i] * (math.cos(a) * N + math.sin(a) * B) for a in A]
    k = n + 1
    for i in range(m - 1):
        for j in range(n): F.append([i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j]); U.append([(A[j] * rm, L[i] + v0), (A[j + 1] * rm, L[i] + v0), (A[j + 1] * rm, L[i + 1] + v0), (A[j] * rm, L[i + 1] + v0)])
    if tappi:
        for i, g in ((0, 1), (m - 1, 0)):
            if r[i] < 1e-5: continue
            f = [i * k + j for j in range(n)]; u = [(math.cos(A[j]) * r[i] + 9 + i, math.sin(A[j]) * r[i]) for j in range(n)]; F.append(f[::-1] if g else f); U.append(u[::-1] if g else u)
    return Basso(V, F, U, dens)
def b_toro(R, r, n, m, c, E, dens=1., pezzi=None): # un anello: l'asse e' la y di E; r: uno solo, o (r fuori, r in alto)
    ra, rb = (r, r) if np.isscalar(r) else r; A, B = np.linspace(0, TAU, n + 1), np.linspace(0, TAU, m + 1); V = [((R + ra * math.cos(b)) * math.sin(a), rb * math.sin(b), (R + ra * math.cos(b)) * math.cos(a)) for b in B for a in A]; F, U = [], []; X = [(a / dens, b / dens) for a, b in fette(n, TAU * R * dens, pezzi)]; q = max(ra, rb)
    for j in range(m):
        for i in range(n): F.append([j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i]); U.append([(X[i][0], B[j] * q), (X[i][1], B[j] * q), (X[i][1], B[j + 1] * q), (X[i][0], B[j + 1] * q)])
    return Basso(V, F, U, dens).t(E, c)
def b_piastra(Q, z0, z1, n=1, dens=1., curva_=0.): # un rettangolo w x h (Q) spesso da z0 a z1, diviso in n strisce, un po' curvo
    w, h = Q; X = np.linspace(-w / 2, w / 2, n + 1); f = lambda x: -curva_ * (x / (w / 2)) ** 2; V = [(x, y, z + f(x)) for z in (z1, z0) for y in (-h / 2, h / 2) for x in X]; k = n + 1; F, U = [], []
    for i in range(n): F += [[i, i + 1, k + i + 1, k + i], [3 * k + i, 3 * k + i + 1, 2 * k + i + 1, 2 * k + i]]; U += [[(X[i], -h / 2), (X[i + 1], -h / 2), (X[i + 1], h / 2), (X[i], h / 2)], [(X[i] + w * 1.1, h / 2), (X[i + 1] + w * 1.1, h / 2), (X[i + 1] + w * 1.1, -h / 2), (X[i] + w * 1.1, -h / 2)]]
    for a, b, c, d in ((0, n, 2 * k + n, 2 * k), (k + n, k, 3 * k, 3 * k + n), (n, k + n, 3 * k + n, 2 * k + n), (k, 0, 2 * k, 3 * k)): F.append([d, c, b, a]); U.append([(5, 5), (5 + .02, 5), (5 + .02, 5 + z1 - z0), (5, 5 + z1 - z0)])
    return Basso(V, F, U, dens)
def b_lastra(Q, buchi, z0, z1, dens=1., dietro=.42): # una sagoma piatta con i suoi buchi
    cu = bpy.data.curves.new('l', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'
    for P in (Q, *buchi): s = cu.splines.new('POLY'); s.points.add(len(P) - 1); s.use_cyclic_u = True; [setattr(s.points[i], 'co', (*p, 0, 1)) for i, p in enumerate(P)]
    o = bpy.data.objects.new('l', cu); sc.collection.objects.link(o); me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.calc_loop_triangles(); v = np.array([q.co[:2] for q in me.vertices]); t = np.array([q.vertices[:] for q in me.loop_triangles]); bpy.data.objects.remove(o); d = np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]]); t = np.where(d[:, None] > 0, t, t[:, ::-1]); V, F, U = [(*p, z1) for p in v] + [(*p, z0) for p in v], [], []; n = len(v); w = np.ptp(v[:, 0]) * 1.05
    for f in t: F += [list(f), [n + f[2], n + f[1], n + f[0]]]; U += [[tuple(v[k]) for k in f], [(9 - v[k, 0] * dietro, v[k, 1] * dietro) for k in f[::-1]]]
    for P, fuori in ((Q, True), *((b, False) for b in buchi)):
        P = np.array(P, float); ar = np.cross(P, np.roll(P, -1, 0)).sum(); P = P if (ar > 0) == fuori else P[::-1]; L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.roll(P, -1, 0) - P, axis=1))]); b = len(V); m = len(P); V += [(*p, z1) for p in P] + [(*p, z0) for p in P]
        for i in range(m): j = (i + 1) % m; k = int(L[i] / .36); q = 3 - min(x for x in L if int(x / .36) == k); w = .05 * k; F.append([b + m + i, b + m + j, b + j, b + i]); U.append([(L[i] + q, w), (L[i + 1] + q, w), (L[i + 1] + q, w + z1 - z0), (L[i] + q, w + z1 - z0)])
    return Basso(V, F, U, dens)
def molla_(b): b.g = 'molla'; return b
muovi_ = lambda f, R, c: (lambda X, Y, Z: f(*[(X - c[0]) * R[0][i] + (Y - c[1]) * R[1][i] + (Z - c[2]) * R[2][i] for i in range(3)])) # una distanza girata e spostata come Basso.t
dentro_ = lambda g, R, c: (lambda P: g((P - A3(*c)) @ np.asarray(R))) # e il suo colore
def scat_(X, Y, Z, c, d, r=.004): q = [np.abs(a - b) - (e / 2 - r) for a, b, e in zip((X, Y, Z), c, d)]; return np.sqrt(sum(np.maximum(a, 0) ** 2 for a in q)) + np.minimum(np.maximum.reduce(q), 0) - r
# ================= I MATERIALI =================
ARG_, ARG2, ORO, ORO2, RAME = '#d8d6d0', '#bfc2c6', '#e2b04a', '#c08a34', '#c9764a'
def legno(h, h2, asse=0, k=1.): # venature lungo un asse
    def c(P): q = P.copy(); q[:, asse] *= .10; n = fr(q + 7, 150. * k); m = fr(q + 3, 44. * k); return mx(tinta(h, len(P)) * (.86 + .24 * m)[:, None], h2, .62 * sm(.55, .85, n))
    return c
ang_ = lambda P, a=0, b=2: np.arctan2(P[:, a], P[:, b])
class Cosa: # parti: [(Parte, [Basso...])]; incl: come e' girata alla fine
    def __init__(s, incl=I3): s.P, s.incl = [], np.asarray(incl)
    def parte(s, nome, L, lo, hi, passo, bassi): s.P.append((Parte(nome, L, lo, hi, passo), bassi)); return s
conca = lambda fu, de: np.maximum(fu, -de) # un solido scavato: fuori, dentro
COSE = {}
def cosa(f): COSE[f.__name__] = f; return f
YZ = asse_((0, 0, 1)) # un giro che guarda verso chi arriva
def stella(x, y, r, n=5, a=0., k=.45): # quanto si e' dentro una stella (> 0)
    t = np.arctan2(x, y) + a; q = np.abs((t / TAU * n + .5) % 1 - .5) * TAU / n; d = np.hypot(x, y); px, py = d * np.sin(q), d * np.cos(q); b = math.pi / n; A, B = (0., r), (r * k * math.sin(b), r * k * math.cos(b)); nx, ny = A[1] - B[1], B[0] - A[0]; l = math.hypot(nx, ny); return -((px - A[0]) * nx + (py - A[1]) * ny) / l
# ---------- la torta della cuoca: crosta a canestro, ciliegie, il mestolo piantato dentro, due fili di fumo
@cosa
def torta():
    c = Cosa(rot(0, .50)); pr = [(0, .150), (.005, .156), (.058, .204), (.068, .224), (.076, .227), (.080, .220), (.064, .205)]; A = math.pi / 4; p_, w_ = .066, .040
    def intreccio(X, Z): # altezza delle strisce nei due versi, e del ripieno
        u, v = X * math.cos(A) + Z * math.sin(A), -X * math.sin(A) + Z * math.cos(A); ro2 = (X * X + Z * Z) / .2 ** 2; cu = .070 + .034 * (1 - ro2); H = []
        for a, b, f in ((u, v, 0.), (v, u, 1.)): k = np.floor(b / p_ + .5); q = (b / p_ + .5) % 1 - .5; H.append(np.where(np.abs(q * p_) < w_ / 2, cu + .007 + .0065 * np.cos(math.pi * (a / p_ + k + f)) + .0105 * np.sqrt(np.clip(1 - (q * p_ / (w_ / 2)) ** 2, 0, 1)), -1.))
        ci = np.cos(u * TAU / .027) * np.cos(v * TAU / .027); return H[0], H[1], cu - .004 + .006 * ci
    def sopra(X, Y, Z): h = np.maximum.reduce(intreccio(X, Z)); return np.maximum(np.maximum((Y - h) * .62, np.hypot(X, Z) - .206), .068 - Y)
    def c_sopra(P): a, b, f = intreccio(P[:, 0], P[:, 2]); h = np.maximum(a, b); cr = np.maximum(h, 0) > f; n, m = fr(P, 60.), fr(P, 240.); cu = .070 + .034 * (1 - (P[:, 0] ** 2 + P[:, 2] ** 2) / .04); k = sm(.006, .022, h - cu); C = mx(tinta('#dd9c52', len(P)), '#a8581f', .25 + .55 * k * sm(.25, .8, n)); C = mx(C, '#f0c888', .5 * sm(.72, .9, m) * (1 - k)); D = mx(tinta('#7a0f1c', len(P)), '#c9303a', sm(-.002, .008, f - cu + .004)); return np.where(cr[:, None], C, D)
    l_sopra = lambda P: (lambda q: np.where(np.maximum(q[0], q[1]) > q[2], .42, .88))(intreccio(P[:, 0], P[:, 2]))
    bordo = lambda X, Y, Z: toro(X, Y, Z, (0, .084, 0), (0, 1, 0), .207, .0235) - .0055 * cresta(np.arctan2(X, Z) * 21 / TAU + .6 * (np.hypot(X, Z) - .207) / .024)
    c.parte('torta', dict(piatto=(lambda X, Y, Z: tornio(X, Y, Z, (0, 0, 0), (0, 1, 0), pr) - .0040 * onda(np.arctan2(X, Z) * 26 / TAU) * sm(.006, .018, Y) * sm(.064, .052, Y), lambda P: mx(mx(tinta('#f2e6cd', len(P)), '#2f6f8f', (np.abs(P[:, 1] - .0665) < .0045) * 1.), '#d8c19a', .5 * onda(ang_(P) * 26 / TAU + .5) * (P[:, 1] < .06)), .80), crosta=(sopra, c_sopra, l_sopra), bordo=(bordo, lambda P: mx(tinta('#d9974c', len(P)), '#a2561e', .9 * sm(.35, .8, fr(P, 48.)) * sm(.085, .104, P[:, 1])), .45)), (-.25, -.01, -.25), (.25, .14, .25), .0026,
        [b_giro([(0, .152), (.058, .206), (.072, .229)], 22, dens=.8), b_disco(.152, 11, (0, 0, 0), rot(0, math.pi), dens=.35), b_giro([(.072, .229), (.100, .221), (.106, .203), (.090, .184)], 22, dens=1.1), b_giro([(.088, .184), (.104, .115), (.114, .0)], 16, dens=1.25)])
    c.P[-1][1][-1] = (lambda b: Basso(b.V, b.F, [[(b.V[k, 0], -b.V[k, 2]) for k in f] for f in b.F], 1.35))(c.P[-1][1][-1]) # il sopra, visto dall'alto
    M = [(.055, .104, .045), (.085, .170, .030), (.130, .285, -.005), (.165, .375, -.035), (.185, .415, -.045), (.212, .420, -.045), (.222, .392, -.040)]; rM = [.0115, .0105, .0105, .0115, .0110, .0100, .0080]; cu = curva(M, 9); rr = np.interp(np.linspace(0, 1, 9), np.linspace(0, 1, 7), rM)
    c.parte('mestolo', dict(manico=(lambda X, Y, Z: filo(X, Y, Z, M, rM, 26), lambda P: mx(tinta('#8a4a26', len(P)), ARG_, (P[:, 1] < .215) | (P[:, 1] > .395)), lambda P: np.where((P[:, 1] < .215) | (P[:, 1] > .395), 1., .55)), coppa=(lambda X, Y, Z: np.maximum(np.abs(ell_(X, Y, Z, (.030, .128, .060), (.058, .046, .058))) - .0035, Y - .136), ARG_, 1.), sugo=(lambda X, Y, Z: np.maximum(ell_(X, Y, Z, (.030, .128, .060), (.055, .043, .055)), Y - .131 - .004 * np.cos(X * 90)), '#a01824', .9)), (-.05, .08, -.08), (.25, .45, .13), .0024,
        [b_tubo(cu, rr, 5, dens=.9), b_giro([(-.030, .040), (-.010, .056), (.0095, .0615)], 12, (.030, .128, .060), dens=.7), b_disco(.060, 12, (.030, .1325, .060), I3, dens=.8)])
    for (x, z, h, f, k) in ((-.085, .03, .0, 0., 1.), (-.005, -.07, .02, 2.2, 1.18)): # il fumo
        t = np.linspace(0, 1, 9); P = np.stack([x + .030 * np.sin(t * 6.2 + f) * (.5 + t), .125 + h + .235 * k * t, np.full(9, z)], 1); r = .0235 * np.sin(math.pi * np.clip(t * .93 + .05, 0, 1)) ** .62; c.parte('fumo', dict(fumo=(lambda X, Y, Z, P=P, r=r: catena(X, Y, Z, curva(P, 30), np.interp(np.linspace(0, 1, 30), t, r), .01), lambda Q: mx(tinta('#fffaf0', len(Q)), '#e9dcc8', .5 * sm(.35, .9, fr(Q, 34.))), .05)), tuple(P.min(0) - .035), tuple(P.max(0) + .035), .003, [b_tubo(P, np.maximum(r, .002) * 1.02, 6, dens=.45)])
    return c
# ---------- il vassoio del maggiordomo: la campana d'argento, il pomello con la cresta, un tovagliolo piegato
@cosa
def vassoio():
    c = Cosa(rot(-.12, .30)); pt, pt_ = [(0, .206), (.006, .250), (.016, .272), (.0265, .276)], [(.0125, .237), (.0155, .247), (.022, .259), (.0275, .266)]; pc = [(.012, .196), (.018, .201), (.026, .198), (.036, .1975), (.085, .189), (.125, .168), (.160, .132), (.184, .086), (.197, .040), (.2005, .016), (.201, .0)]
    fe = lambda P: (lambda a, y: np.exp(-((y - (.078 - .022 * np.abs(np.sin(a * 4)))) / .0045) ** 2) + .8 * np.exp(-((y - .046) / .0022) ** 2) + np.exp(-(((a * 4 / math.pi + .5) % 1 - .5) / .09) ** 2 - ((y - .084) / .011) ** 2))(ang_(P), P[:, 1]) # festoni incisi
    perle = lambda X, Y, Z: toro(X, Y, Z, (0, .0235, 0), (0, 1, 0), .2665, .0052) - .0028 * onda(np.arctan2(X, Z) * 64 / TAU)
    c.parte('argento', dict(piatto=(lambda X, Y, Z: conca(tornio(X, Y, Z, (0, 0, 0), (0, 1, 0), pt), tornio(X, Y, Z, (0, 0, 0), (0, 1, 0), pt_)), ARG_, 1., lambda P: .0016 * onda(ang_(P) * 32 / TAU) * sm(.205, .215, np.hypot(P[:, 0], P[:, 2])) * sm(.246, .238, np.hypot(P[:, 0], P[:, 2]))), perle=(perle, ORO, 1.), campana=(lambda X, Y, Z: tornio(X, Y, Z, (0, 0, 0), (0, 1, 0), pc), ARG_, 1., lambda P: .0016 * fe(P)), fascia=(lambda X, Y, Z: toro(X, Y, Z, (0, .0245, 0), (0, 1, 0), .1985, .0062), ORO, 1.),
        gambo=(lambda X, Y, Z: tornio(X, Y, Z, (0, .198, 0), (0, 1, 0), [(0, .030), (.004, .027), (.010, .012), (.020, .010), (.026, .0165), (.030, .0165), (.033, .010)]), ORO, 1.), pomo=(lambda X, Y, Z: ell_(X, Y, Z, (0, .250, 0), (.0235, .0225, .0235)), ORO, 1.)), (-.30, -.01, -.30), (.30, .285, .30), .0028,
        [b_giro([(.0, .206), (.016, .272), (.0265, .271), (.0135, .238)], 26, dens=.85), b_disco(.206, 13, (0, 0, 0), rot(0, math.pi), dens=.3), b_disco(.238, 26, (0, .0132, 0), I3, .196, dens=.7), b_giro([(.012, .200), (.030, .2005), (.085, .1905), (.137, .158), (.178, .100), (.200, .027)], 24, dens=1.15, pezzi=-4), b_giro([(.197, .030), (.208, .0125), (.222, .0135), (.229, .0165), (.240, .0225), (.257, .0235), (.269, .0135), (.2735, .0)], 9, dens=.8)])
    def tov(X, Y, Z): # il tovagliolo: due falde che scendono dal bordo davanti
        x, z = X + .135, Z - .215; y0 = .0295 - np.maximum(z - .035, 0) * 2.6; d = np.abs(Y - y0 - .0020 * np.sin(x * 60)) * np.where(z > .035, .36, .9) - .0052; return np.maximum(d, np.maximum(np.abs(x) - .070 + np.maximum(z - .01, 0) * .55, np.maximum(-.055 - z, z - .083)))
    G = [(-.055, 0.), (.0, 0.), (.035, 0.), (.083, -.125)]; V, F, U = [], [], []
    for s in (1, -1):
        for zz, dy in G:
            m = .070 - max(zz - .01, 0) * .55
            for x in (-m, 0, m): V.append((-.135 + x, .028 + dy + s * .0046 * (1 if zz < .04 else .7), .215 + zz + (s * .0022 if zz > .04 else 0)))
    for s in (0, 1):
        for j in range(3):
            for i in range(2): a = s * 12 + j * 3 + i; f = [a, a + 3, a + 4, a + 1]; F.append(f if s == 0 else f[::-1]); U.append([(V[k][0] + s * .2, -V[k][2] - (V[k][1] * .8)) for k in F[-1]])
    R_ = [0, 1, 2, 5, 8, 11, 10, 9, 6, 3]
    for a, b in zip(R_, R_[1:] + R_[:1]): F.append([b, a, a + 12, b + 12]); U.append([(4, 4), (4.02, 4), (4.02, 4.01), (4, 4.01)])
    c.parte('tovagliolo', dict(lino=(tov, lambda P: mx(tinta('#faf6ee', len(P)), '#b8323a', (np.abs(.070 - np.maximum(P[:, 2] - .225, 0) * .55 - .010 - np.abs(P[:, 0] + .135)) < .0022) * .9), .12, trama)), (-.22, -.115, .15), (-.05, .05, .31), .0024, [Basso(V, F, U, .8)]); return c
# ---------- il microfono della diva: l'anello con le molle, la capsula con la griglia, la base a gradini
@cosa
def microfono():
    c = Cosa(rot(.10, .06)); CY = .335; Rn = .158; K = A3(0, CY, 0)
    gr = lambda P: (lambda x, y: (lambda r: np.clip(.5 - 1.5 * np.cos(r / .0094 * TAU), 0, 1) * sm(.0672, .0655, r))(np.hypot(x, y)))(P[:, 0], P[:, 1] - CY) # le fessure tonde
    ca = [(-.040, .0), (-.039, .060), (-.034, .078), (-.024, .088), (.022, .088), (.030, .0845), (.034, .078), (.0335, .070), (.0300, .067), (.0300, .0)]
    def capsula(P): x, y = P[:, 0], P[:, 1] - CY; r = np.hypot(x, y); s = stella(x, y, .034); C = mx(tinta(ORO, len(P)), '#17141a', ((r < .0675) & (P[:, 2] > .02)) * (.35 + .65 * (1 - gr(P)))); C = mx(C, '#f3d078', ((s > 0) & (P[:, 2] > .02)) * 1.); return mx(C, '#1d1a22', (r > .070) * (np.abs(P[:, 2] + .001) < .0165) * .96)
    lc = lambda P: np.where((np.hypot(P[:, 0], P[:, 1] - CY) > .070) & (np.abs(P[:, 2] + .001) < .0165), .86, 1.)
    mo = [(math.sin(a) * .082, CY + math.cos(a) * .082, math.sin(a) * (Rn - .010), CY + math.cos(a) * (Rn - .010)) for a in np.arange(4) * math.pi / 2 + math.pi / 4]
    def molle(X, Y, Z):
        d = None
        for x0, y0, x1, y1 in mo: t = lungo(X, Y, Z, (x0, y0, 0), (x1, y1, 0)); q = cap_(X, Y, Z, (x0, y0, 0), (x1, y1, 0), .0100, .0100) - .0034 * onda(t * 6.5 + np.arctan2(Z, X * (y1 - y0) - Y * (x1 - x0)) / TAU * .0); d = q if d is None else np.minimum(d, q)
        return d
    bs = [(0, .0), (.0005, .116), (.014, .118), (.020, .112), (.022, .094), (.036, .092), (.041, .086), (.043, .066), (.054, .062), (.066, .040), (.084, .022), (.110, .0155), (.140, .0145), (.158, .0165)]
    c.parte('microfono', dict(anello=(lambda X, Y, Z: toro(X, Y, Z, K, (0, 0, 1), Rn, .0165), ORO, 1., lambda P: .0011 * onda(np.arctan2(P[:, 0], P[:, 1] - CY) * 40 / TAU) * (np.abs(np.hypot(P[:, 0], P[:, 1] - CY) - Rn) < .006)), capsula=(lambda X, Y, Z: tornio(X, Y, Z, K, (0, 0, 1), ca), capsula, lc, lambda P: .0026 * gr(P) * (P[:, 2] > .02) * sm(.0008, -.0008, stella(P[:, 0], P[:, 1] - CY, .034)) + .0030 * sm(-.0008, .0008, stella(P[:, 0], P[:, 1] - CY, .034)) * (P[:, 2] > .02)), molle=(molle, ARG_, 1.),
        base=(lambda X, Y, Z: tornio(X, Y, Z, (0, 0, 0), (0, 1, 0), bs), lambda P: mx(tinta('#1d1a22', len(P)), ORO, ((P[:, 1] > .0365) & (P[:, 1] < .044)) | (P[:, 1] > .062) | ((P[:, 1] > .013) & (P[:, 1] < .023))), lambda P: np.where(((P[:, 1] > .0365) & (P[:, 1] < .044)) | (P[:, 1] > .062) | ((P[:, 1] > .013) & (P[:, 1] < .023)), 1., .88)), nodo=(lambda X, Y, Z: ell_(X, Y, Z, (0, CY - Rn - .014, 0), (.024, .018, .022)), ORO, 1.)), (-.19, -.01, -.13), (.19, .53, .13), .0024,
        [b_toro(Rn, .0172, 24, 6, K, YZ, dens=.95, pezzi=4), b_giro([(-.040, .062), (-.026, .088), (.024, .0885), (.034, .077)], 18, K, YZ, dens=.8), b_disco(.077, 18, K + A3(0, 0, .0325), YZ, dens=1.45), b_disco(.062, 9, K - A3(0, 0, .0395), rot(0, -math.pi / 2), dens=.35), b_giro([(0, .117), (.016, .118), (.024, .093), (.040, .088), (.056, .062), (.082, .0225), (.160, .0165)], 16, dens=1., pezzi=-4), b_disco(.117, 9, (0, 0, 0), rot(0, math.pi), dens=.25), b_giro([(-.016, .012), (0, .0245), (.014, .014)], 8, (0, CY - Rn - .014, 0), dens=.7)] + [molla_(b_tubo([(x0, y0, 0), (x1, y1, 0)], .0128, 6, dens=1.2, tappi=False)) for x0, y0, x1, y1 in mo]); return c
# ---------- il cilindro del mago: rovesciato, la fodera di seta rossa, tre carte con le stelle, la bacchetta
@cosa
def cilindro():
    c = Cosa(rot(0, .46)); EL = 1.10; pr, pr_ = [(0, .118), (.006, .127), (.030, .126), (.110, .117), (.190, .124), (.224, .138)], [(.040, .108), (.110, .105), (.180, .112), (.2225, .127), (.240, .133)]
    st = lambda f: (lambda X, Y, Z: f(X / EL, Y, Z)) # un cappello e' un po' ovale
    def tesa(X, Y, Z): x = X / EL; r = np.hypot(x, Z); a = np.arctan2(x, Z); h = .222 + .030 * np.abs(np.sin(a)) ** 2.2 * sm(.13, .215, r) - .008 * np.abs(np.cos(a)) * sm(.13, .215, r); return np.maximum(np.abs(Y - h) * .9 - .0055, np.maximum(r - .208, .128 - r))
    orlo = lambda X, Y, Z: (lambda x: (lambda r, a: np.sqrt((r - .208) ** 2 + (Y - .222 - .030 * np.abs(np.sin(a)) ** 2.2 + .008 * np.abs(np.cos(a))) ** 2) - .0085)(np.hypot(x, Z), np.arctan2(x, Z)))(X / EL)
    dent = lambda P: (np.hypot(P[:, 0] / EL, P[:, 2]) < np.interp(P[:, 1], [.0, .04, .11, .18, .2225], [.108, .1195, .112, .119, .1325])) & (P[:, 1] > .0385) # dentro il cappello
    col = lambda P: np.where(dent(P)[:, None], tinta('#a8182c', len(P)) * (.72 + .40 * onda(ang_(P) * 18 / TAU))[:, None], mx(tinta('#211d2b', len(P)) * (.9 + .3 * fr(P, 40.))[:, None], '#c22a3c', ((P[:, 1] > .158) & (P[:, 1] < .206)) * 1.))
    luc = lambda P: np.where(dent(P), .62, np.where((P[:, 1] > .158) & (P[:, 1] < .206), .66, .50)); c.parte('cappello', dict(tuba=(st(lambda X, Y, Z: conca(tornio(X, Y, Z, (0, 0, 0), (0, 1, 0), pr), tornio(X, Y, Z, (0, 0, 0), (0, 1, 0), pr_))), col, luc), tesa=(tesa, '#211d2b', .48), orlo=(orlo, '#3a3348', .72), fibbia=(lambda X, Y, Z: np.maximum(np.abs(np.maximum(np.abs(X) - .026, np.abs(Y - .182) - .021)) - .0048, np.abs(Z - .1245) - .009), ORO, 1.)), (-.25, -.01, -.23), (.25, .27, .23), .0026, [])
    def b_tesa(su): # sopra e sotto la tesa
        V, F, U = [], [], []; A = np.linspace(0, TAU, 23); rr = (.2165, .172, .130)
        for r in rr: V += [(math.sin(a) * r * EL, .222 + (.030 * abs(math.sin(a)) ** 2.2 - .008 * abs(math.cos(a))) * float(sm(.13, .215, r)) + (.0062 if su else -.0062) * (1 if r < .21 else .2), math.cos(a) * r) for a in A]
        for j in range(2):
            for i in range(22): a = j * 23 + i; f = [a, a + 1, a + 24, a + 23]; f = f if su else f[::-1]; F.append(f); U.append([(V[k][0] + (0 if su else .6), -V[k][2] if su else V[k][2]) for k in f])
        return Basso(V, F, U, .9 if su else .6)
    sc_ = lambda b: Basso(b.V * (EL, 1, 1), b.F, b.U, b.dens); inv = lambda b: Basso(b.V, [f[::-1] for f in b.F], [u[::-1] for u in b.U], b.dens)
    c.P[-1][1].extend([sc_(b_giro([(0, .124), (.110, .1185), (.190, .1255), (.220, .134)], 20, dens=.85)), sc_(b_disco(.124, 10, (0, 0, 0), rot(0, math.pi), dens=.3)), b_tesa(1), b_tesa(0), sc_(inv(b_giro([(.110, .1065), (.180, .1135), (.2225, .129)], 18, dens=.7))), sc_(b_disco(.108, 9, (0, .105, 0), I3, dens=.25))])
    SEME = [('#c0182c', '#f0b83a'), ('#1f2c6a', '#f0b83a'), ('#c0182c', '#1f2c6a')]
    for k, (x, a, z) in enumerate(((-.082, .34, -.012), (.000, .02, .018), (.078, -.30, -.006))): # le tre carte
        Rk = rot(0, -.10, 0) @ rot(0, 0, a); ck = (x - math.sin(a) * .11, .215 + math.cos(a) * .075, z); W_, H_ = .125, .185; f1, f2 = SEME[k]
        def facc(P, f1=f1, f2=f2): x, y = P[:, 0], P[:, 1]; C = tinta('#fbf5e6', len(P)); b = np.minimum(W_ / 2 - np.abs(x), H_ / 2 - np.abs(y)); C = mx(C, f1, (np.abs(b - .0085) < .0016) * 1.); C = mx(C, f1, (stella(x, y, .046) > 0) * 1.); C = mx(C, f2, (stella(x, y, .024) > 0) * 1.); [None for _ in ()]; s1 = stella(x + .040, y - .070, .0125) > 0; s2 = stella(x - .040, y + .070, .0125, 5, math.pi) > 0; C = mx(C, f1, (s1 | s2) * 1.); D = mx(tinta(f1, len(P)), '#f0d9a0', (np.abs(np.sin((x + y) * 130)) > .86) | (np.abs(np.sin((x - y) * 130)) > .86)); return np.where((P[:, 2] > -.0005 - .012 * (x / (W_ / 2)) ** 2)[:, None], C, mx(D, '#fbf5e6', (b < .009) * 1.))
        fo = lambda X, Y, Z: scat_(X, Y, Z + .012 * (X / (W_ / 2)) ** 2, (0, 0, 0), (W_, H_, .0052), .0018); c.parte('carta', dict(carta=(muovi_(fo, Rk, ck), dentro_(facc, Rk, ck), .45)), tuple(A3(*ck) - .125), tuple(A3(*ck) + .125), .0021, [b_piastra((W_, H_), -.0028, .0028, 3, 1.25, .012).t(Rk, ck)])
    a, b = A3(-.085, .085, .045), A3(.300, .470, -.050); q = vN(b - a); L = float(np.linalg.norm(b - a)); c.parte('bacchetta', dict(nera=(lambda X, Y, Z: cap_(X, Y, Z, a, b, .0125, .0125), lambda P: mx(tinta('#1a1720', len(P)), '#fdf8ec', (lungo(*P.T, a, b) > .83) * 1.), .82), anello=(lambda X, Y, Z: np.maximum(cap_(X, Y, Z, a, b, .0150, .0150), np.abs(lungo(X, Y, Z, a, b) - .825) * L - .006), ORO, 1.)), (.02, .19, -.09), (.33, .50, .05), .0022, [b_tubo([a + q * L * .36, a + q * L * .815, a + q * L * .825, b - q * .002, b + q * .0105], [.0128, .0128, .0140, .0128, .0060], 6, dens=.9)]); return c
# ---------- il timone del capitano: legno e ottone, otto razze tornite
@cosa
def timone():
    c = Cosa(rot(0, .0)); n = 8; Rr = .158
    def anello(X, Y, Z): r = np.hypot(X, Y); return tag(tag(np.abs(r - Rr) - .0235, np.abs(Z) - .0185, .010), np.hypot(np.abs(r - Rr) - .0235, np.abs(Z) - .0185) * 0 - 1, .001)
    def razza(P): return np.hypot(P[:, 0], P[:, 1])
    pz = [(.030, .0130), (.052, .0165), (.066, .0120), (.072, .0155), (.078, .0120), (.120, .0135), (.184, .0135), (.190, .0175), (.197, .0120), (.214, .0165), (.236, .0180), (.256, .0125), (.262, .0)]
    def razze(X, Y, Z): a = np.arctan2(X, Y); q = ((a / TAU * n + .5) % 1 - .5) * TAU / n; r = np.hypot(X, Y); return tornio(r * np.sin(q), r * np.cos(q), Z, (0, 0, 0), (0, 1, 0), pz)
    mozzo = [(-.034, .0), (-.033, .040), (-.026, .046), (.022, .046), (.030, .042), (.0335, .036), (.0345, .0)]; ott = lambda P: (np.abs(razza(P) - .187) < .0062)
    ven = legno('#9a5a2c', '#5a2f16', 1, .8)
    def c_raz(P): a = np.round(ang_(P, 0, 1) / TAU * n) * TAU / n; q = np.stack([P[:, 0] * np.cos(a) - P[:, 1] * np.sin(a), P[:, 0] * np.sin(a) + P[:, 1] * np.cos(a), P[:, 2]], 1); return mx(ven(q), ORO, ott(P) * 1.)
    def c_an(P): a = ang_(P, 0, 1); r = razza(P); q = np.stack([(r - Rr), a * Rr * .5, P[:, 2]], 1); C = ven(q); C = mx(C, '#3a1c0e', (np.abs((a / TAU * n) % 1 - .5) < .010) * .8); return mx(C, ORO, ((np.abs(r - Rr) < .0095) & (np.abs(P[:, 2]) > .012)) * 1.)
    l_an = lambda P: np.where((np.abs(razza(P) - Rr) < .0095) & (np.abs(P[:, 2]) > .012), 1., .66)
    c.parte('timone', dict(anello=(anello, c_an, l_an, lambda P: -.0012 * (np.abs(np.abs(razza(P) - Rr) - .0095) < .0012)), razze=(razze, c_raz, lambda P: np.where(ott(P), 1., .66)), mozzo=(lambda X, Y, Z: tornio(X, Y, Z, (0, 0, 0), (0, 0, 1), mozzo), lambda P: mx(mx(tinta(ORO, len(P)), '#123a5a', ((razza(P) < .031) & (P[:, 2] > .02)) * .96), '#f6dc92', ((stella(P[:, 0], P[:, 1], .027, 4, 0., .36) > 0) | (stella(P[:, 0], P[:, 1], .017, 4, math.pi / 4, .42) > 0)) & (P[:, 2] > .02)), lambda P: np.where((razza(P) < .031) & (P[:, 2] > .02) & ~((stella(P[:, 0], P[:, 1], .027, 4, 0., .36) > 0) | (stella(P[:, 0], P[:, 1], .017, 4, math.pi / 4, .42) > 0)), .88, 1.))), (-.28, -.28, -.045), (.28, .28, .045), .0024, [])
    q = lambda k: (lambda a: np.array([[math.cos(a), math.sin(a), 0], [-math.sin(a), math.cos(a), 0], [0, 0, 1]]))(k * TAU / n); V, F, U = [], [], []; N_ = 24; A = np.linspace(-TAU / 16, TAU * 15 / 16, N_ + 1); X_ = [(a / 1.5, b / 1.5) for a, b in fette(N_, TAU * Rr * 1.5, -8)]; S_ = [(.0238, -.011), (.0238, .011), (.012, .0192), (-.012, .0192), (-.0238, .011), (-.0238, -.011), (-.012, -.0192), (.012, -.0192)]; S_ = [(.0240, 0), (.0130, .0195), (-.0130, .0195), (-.0240, 0), (-.0130, -.0195), (.0130, -.0195)]
    for dr, z in S_ + S_[:1]: V += [(math.sin(a) * (Rr + dr), math.cos(a) * (Rr + dr), z) for a in A]
    L = np.concatenate([[0], np.cumsum([math.dist(S_[i], S_[(i + 1) % 6]) for i in range(6)])])
    for j in range(6):
        for i in range(N_): a = j * (N_ + 1) + i; F.append([a, a + N_ + 1, a + N_ + 2, a + 1]); U.append([(X_[i][0], L[j]), (X_[i][0], L[j + 1]), (X_[i][1], L[j + 1]), (X_[i][1], L[j])])
    ra = b_giro([(.036, .0140), (.130, .0135)], 4, dens=1.5, pezzi=1); ma = b_giro([(.180, .0140), (.190, .0180), (.198, .0130), (.230, .0185), (.256, .0130), (.2635, .0)], 5, dens=1.5, pezzi=1); ra.g, ma.g = 'razza', 'manico'
    c.P[-1][1].extend([Basso(V, F, U, 1.5), b_giro([(-.033, .040), (-.022, .047), (.024, .0465), (.0345, .035)], 14, (0, 0, 0), YZ, dens=.8), b_disco(.035, 14, (0, 0, .0345), YZ, dens=1.6), b_disco(.040, 7, (0, 0, -.033), rot(0, -math.pi / 2), dens=.3)] + [b.t(q(k)) for k in range(n) for b in (ra, ma)]); return c
# ---------- la tavolozza della pittrice: legno chiaro, sette colori, il pennello di traverso
@cosa
def tavolozza():
    c = Cosa(rot(0, .0)); 
    def sag(X, Y): d = ell_(X, Y, X * 0, (0, 0, 0), (.245, .188, 1e3)); d = fus(d, ell_(X, Y, X * 0, (-.070, .030, 0), (.165, .170, 1e3)), .05); d = tag(d, -(np.hypot(X - .150, Y + .205) - .088), .045); return tag(d, -ell_(X, Y, X * 0, (.083, -.072, 0), (.038, .029, 1e3)), .006)
    def raggio(a): # fin dove arriva il legno in una direzione
        t = np.linspace(.05, .32, 600); d = sag(t * math.cos(a), t * math.sin(a)); ok = np.hypot(t * math.cos(a) - .083, t * math.sin(a) + .072) > .05; return float(t[np.flatnonzero((d < 0) & ok).max()])
    BL = [(-.165, .030, .034, '#d8242f'), (-.128, .105, .033, '#f08a1e'), (-.045, .140, .034, '#f6c81e'), (.045, .132, .032, '#3fa84a'), (.125, .092, .033, '#1f86c8'), (.172, .020, .030, '#6a3aa8'), (-.150, -.060, .031, '#f6f0e4')]
    leg = legno('#d9a566', '#a86c34', 0, .7); mac = [(-.05, .02, .050, '#e9b0b8'), (.01, -.06, .042, '#8fc0d8'), (.05, .03, .036, '#e8cf7a')]
    def c_leg(P): C = leg(P); n = fr(P, 46.); [C := mx(C, h, .55 * (P[:, 2] > .004) * sm(1., .7, np.hypot(P[:, 0] - x, (P[:, 1] - y) * 1.35) / (r * (.75 + .5 * n)))) for x, y, r, h in mac]; return C
    def colori(X, Y, Z): d = None; L = [ell_(X + .006 * np.sin(Y * 70 + k), Y + .004 * np.sin(X * 90 + k), Z, (x, y, .006), (r * (1 + .10 * math.sin(k * 2.3)), r * .86, .021)) for k, (x, y, r, _) in enumerate(BL)]; return np.minimum.reduce(L)
    def c_col(P): k = np.argmin(np.stack([(P[:, 0] - x) ** 2 + (P[:, 1] - y) ** 2 for x, y, _, _ in BL]), 0); C = np.stack([L_(q[3]) for q in BL])[k]; return C * (.90 + .22 * fr(P, 90.))[:, None]
    Q = [(raggio(a) * math.cos(a), raggio(a) * math.sin(a)) for a in np.linspace(0, TAU, 40, endpoint=False)]; buco = [(.083 + .0385 * math.cos(a), -.072 + .0295 * math.sin(a)) for a in np.linspace(0, TAU, 12, endpoint=False)]
    bl = [b_giro([(0, r * 1.02), (.013, r * .80), (.0212, 0)], 9, (x, y, .006), YZ, dens=.95, sz=.88) for x, y, r, _ in BL]; bl = [Basso(b.V, b.F, [[tuple(b.V[k, :2]) for k in f] for f in b.F], 1.) for b in bl]
    c.parte('tavolozza', dict(legno=(lambda X, Y, Z: tag(sag(X, Y), np.abs(Z) - .0085, .004), c_leg, .58), colori=(colori, c_col, .82)), (-.28, -.24, -.02), (.28, .24, .04), .0026, [b_lastra(Q, [buco], -.0088, .0088, 1.)] + bl)
    a, b = A3(-.215, -.250, .034), A3(.205, .205, .046); d = vN(b - a); L = float(np.linalg.norm(b - a)); pr = [(0, .0), (.002, .0055), (.10, .0095), (.25, .0125), (.345, .0115), (.352, .0135), (.358, .0120), (.420, .0150), (.426, .0145)]; se = [(.424, .0145), (.450, .0195), (.480, .0190), (.510, .0125), (.540, .0035), (.545, .0)]
    c.parte('pennello', dict(manico=(lambda X, Y, Z: tornio(X, Y, Z, a, d, pr), lambda P: (lambda t: mx(mx(tinta('#1f6f78', len(P)), '#f0e4c8', (t < .045) * 1.), ORO, (t > .345) * 1.))((P - a) @ d), lambda P: np.where((P - a) @ d > .345, 1., .84)), setole=(lambda X, Y, Z: tornio(X, Y, Z, a, d, se), lambda P: (lambda t: mx(tinta('#8a5a34', len(P)) * (.75 + .5 * fr(P * 1., 300.))[:, None], '#d8242f', sm(.466, .482, t + .010 * fr(P, 120.))))((P - a) @ d), lambda P: np.where((P - a) @ d > .472, .82, .35))), tuple(np.minimum(a, a + d * .55) - .03), tuple(np.maximum(a, a + d * .55) + .03), .0021,
        [b_tubo([a + d * t for t in (0, .10, .25, .349, .356, .424, .455, .485, .515, .5445)], [.0058, .0098, .0128, .0120, .0138, .0152, .0198, .0190, .0115, .0012], 6, dens=1.)]); return c
# ================= DALLA FORMA VERA A QUELLA LEGGERA =================
NOME = CHI; K = COSE[NOME](); MIST = {}
posto_ = {}
def oggetto_b(nome, L): # tanti pezzi in un oggetto solo, ognuno col suo foglio
    V, F, U, k = [], [], [], 0
    for b in L: h = posto_.setdefault(b.g or ('_', len(posto_)), len(posto_)); V.append(b.V); F += [[i + k for i in f] for f in b.F]; U += [[(u * b.dens, v * b.dens + 12 * h) for u, v in q] for q in b.U]; k += len(b.V)
    V = np.concatenate(V); me = bpy.data.meshes.new(nome); me.from_pydata(np.stack([V[:, 0], -V[:, 2], V[:, 1]], 1).tolist(), [], F); me.update(); l = me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv', np.array([q for u in U for q in u], f4).ravel()); o = bpy.data.objects.new(nome, me); sc.collection.objects.link(o)
    bm = __import__('bmesh').new(); bm.from_mesh(me); __import__('bmesh').ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.set_sharp_from_angle(angle=math.radians(46)); return o
ga = lambda x, s: np.exp(-(x / s) ** 2)
def specchio(n, C, l): # che cosa vede il metallo in uno studio: fasce di luce e di scuro che dipendono solo da quanto guarda in su (cosi' valgono anche se la cosa gira, e per i pezzi uguali)
    y = np.clip(n[:, 1], -1, 1); el = np.degrees(np.arcsin(np.clip(2 * y * np.sqrt(1 - y * y), -1, 1))); k = .17 + .36 * sm(-26, 12, el) + .98 * ga(el - 41, 15) + .36 * ga(el - 5, 4.5); k = k * (1 - .55 * ga(el + 28, 9)) * (1 - .55 * ga(el - 15, 4.)); su = sm(.66, .80, y); k = k * (1 - su) + (.50 + .36 * sm(.86, 1., y)) * su; giu = sm(-.45, -.90, y)
    grigio = (C.max(1) - C.min(1)) < .10; k = np.where(grigio, k * .84, .30 + .86 * k); ca = np.stack([1 + .18 * giu, 1 + .06 * giu, 1 - .10 * giu], 1); m = l > .95
    return np.where(m[:, None], np.clip(C * k[:, None] * ca, 0, 1), C), np.where(m, .91, l)
exec(_t[_t.index('def nuda(o)'):_t.index('BASSI = [magra')]); exec(_t[_t.index('def stendi_('):_t.index('COL, LUC, NOR, PIENO')]); exec(_t[_t.index('def allarga_('):_t.index('O_ = allarga_(')])
BASSI = [oggetto_b(q.nome, b) for q, b in K.P]; ALTI = [fine(q) for q, _ in K.P]; dice('triangoli', [sum(len(p.vertices) - 2 for p in o.data.polygons) for o in BASSI], sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in BASSI))
for z in sc.objects: z.select_set(z in BASSI)
bpy.context.view_layer.objects.active = BASSI[0]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(rotate=True, scale=True, merge_overlap=True, margin_method='FRACTION', margin=3.2 / LATO, shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT'); dice('foglio')
COL, LUC, NOR, PIENO = np.ones((LATO, LATO, 3)) * .4, np.zeros((LATO, LATO)), np.zeros((LATO, LATO, 3)), np.zeros((LATO, LATO), bool); NOR[..., 2] = 1
for (q_, _), o in zip(K.P, BASSI): # dalla pelle leggera fino alla forma vera: colore, lucido, rilievo
    P, N_, vi, uv, tr = nuda(o); I, b1, b2 = stendi_(uv, tr, LATO); m = I >= 0; t = tr[I[m]]; v = vi[t]; b = np.stack([1 - b1[m] - b2[m], b1[m], b2[m]], 1)[..., None]; p0 = (P[v] * b).sum(1); n0 = vN((N_[t] * b).sum(1)); nf = vN(np.cross(P[v[:, 1]] - P[v[:, 0]], P[v[:, 2]] - P[v[:, 0]])); k = sm(.55, .88, (n0 * nf).sum(1))[:, None]; nd = vN(n0 * k + nf * (1 - k)); du, dv = uv[t[:, 1]] - uv[t[:, 0]], uv[t[:, 2]] - uv[t[:, 0]]; e1, e2 = P[v[:, 1]] - P[v[:, 0]], P[v[:, 2]] - P[v[:, 0]]; de = du[:, 0] * dv[:, 1] - du[:, 1] * dv[:, 0]; de = np.where(np.abs(de) < 1e-12, 1e-12, de)[:, None]; T = (e1 * dv[:, 1:] - e2 * du[:, 1:]) / de; B = (e2 * du[:, :1] - e1 * dv[:, :1]) / de; T = vN(T - n0 * (T * n0).sum(1, keepdims=True)); B = vN(B - n0 * (B * n0).sum(1, keepdims=True)); PIENO |= m; d_ = lambda z: q_.f(*z.T.astype(f4)).astype(float)
    fuori = .010 if q_.nome != 'carta' else .004; q = p0 + nd * fuori; h = np.full(len(q), fuori); pz = lambda z, f: np.concatenate([f(z[i:i + 120000]) for i in range(0, len(z), 120000)])
    for _ in range(26): e = np.clip(pz(q, d_), -.012, .012) * .85; h = np.clip(h - e, -.024, .026); q = p0 + nd * h[:, None]
    lon = np.abs(pz(q, d_)); bad = lon > .004; q[bad] = p0[bad]; C, l = q_.c(q.astype(f4)); G = np.zeros_like(q); ep = .0012; r = lambda z: pz(z, lambda a: d_(a) - q_.r(a.astype(f4)))
    for j in range(3): e = np.zeros(3); e[j] = ep; G[:, j] = r(q + e) - r(q - e)
    G = vN(G); G[bad] = n0[bad]; C, l = specchio(G, C, l); C[bad] = (1, 0, 1) if 'persi' in ARG else C[bad]; COL[m], LUC[m] = C, l; NOR[m] = np.stack([(G * T).sum(1), (G * B).sum(1), np.maximum((G * n0).sum(1), .05)], 1); dice('fotografata', q_.nome, int(m.sum()), 'punti, persi', round(float(bad.mean()), 3))
# ---------- le ombre: cielo bianco da ogni parte ----------
bi = bpy.data.materials.new('bianco'); bi.use_nodes = True; w = bpy.data.worlds.new('b'); sc.world = w; w.use_nodes = True; k = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); k.inputs[0].default_value = (1, 1, 1, 1); k.inputs[1].default_value = 1.
for o in ALTI: o.data.materials.clear(); o.data.materials.append(bi)
LU = LATO // 2; im = bpy.data.images.new('ombre', LU, LU, alpha=False, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; so = bpy.data.materials.new('sotto'); so.use_nodes = True; x = so.node_tree.nodes.new('ShaderNodeTexImage'); x.image = im; so.node_tree.nodes.active = x; sc.render.engine = 'CYCLES'; sc.cycles.samples = max(24, CAMP * 2); sc.cycles.max_bounces = 3
for o in BASSI: o.data.materials.append(so)
for i, (o, a) in enumerate(zip(BASSI, ALTI)):
    for z in sc.objects: z.select_set(z in (o, a)); z.hide_render = z in BASSI and z is not o
    bpy.context.view_layer.objects.active = o; bpy.ops.object.bake(type='DIFFUSE', use_selected_to_active=True, cage_extrusion=.008, max_ray_distance=.022, margin=4, use_clear=i == 0, pass_filter={'DIRECT', 'INDIRECT'})
a = np.empty(LU * LU * 4, f4); im.pixels.foreach_get(a); O_ = a.reshape(LU, LU, 4)[..., :3].mean(-1).astype(float); g = np.linspace(-.25, LU - .75, LATO); i = np.clip(np.floor(g).astype(int), 0, LU - 2); f = np.clip(g - i, 0, 1); O_ = O_[i] * (1 - f)[:, None] + O_[i + 1] * f[:, None]; O_ = O_[:, i] * (1 - f) + O_[:, i + 1] * f
O_ = allarga_(O_[..., None], PIENO & (O_ > .012), 40)[0][..., 0]; met = sm(.95, .97, LUC); to = np.clip(.30 + .73 * O_ / np.quantile(O_[PIENO], .90), .30, 1.06) ** (1. - .35 * met); dice('ombre', np.quantile(O_[PIENO], (.05, .5, .95)).round(2))
CF = srgb(np.clip(COL * to[..., None] ** np.array((.90, 1., 1.06)), 0, 1)); NF = np.stack([NOR[..., 0] * .5 + .5, NOR[..., 1] * .5 + .5, np.clip(LUC, 0, 1)], -1); CF, pm = allarga_(CF, PIENO, 12); NF, _ = allarga_(NF, PIENO, 12); CF[~pm] = CF[PIENO].mean(0); NF[~pm] = (.5, .5, .3)
def uscita(o): P, N_, vi, uv, tr = nuda(o); z = np.concatenate([vi[:, None], np.round(uv * 8192).astype(int), np.round(N_ * 24).astype(int)], 1); _, ix, inv = np.unique(z, axis=0, return_index=True, return_inverse=True); return P[vi[ix]], N_[ix], uv[ix], inv.reshape(-1)[tr]
Q = [uscita(o) for o in BASSI]; n = np.cumsum([0] + [len(q[0]) for q in Q]); u8 = lambda a: np.round(np.clip(a, 0, 1) * 255).astype(np.uint8); P = np.concatenate([q[0] for q in Q]) @ K.incl.T; N = np.concatenate([q[1] for q in Q]) @ K.incl.T; lo, hi = P.min(0), P.max(0); s = 1 / max((hi - lo)[:2]); P = (P - (lo + hi) / 2) * s
np.savez_compressed(os.path.join(OUT, NOME + '.npz'), p=P, n=N, u=np.concatenate([q[2] for q in Q]), i=np.concatenate([q[3] + a for q, a in zip(Q, n)]), C=u8(CF), N=u8(NF)); dice('FATTO', NOME, int(n[-1]), 'punti', sum(len(q[3]) for q in Q), 'triangoli', P.min(0).round(2), P.max(0).round(2))
if 'vista' in ARG: # una fotografia della forma vera
    for o in BASSI: bpy.data.objects.remove(o)
    for o in ALTI: o.data.materials.clear(); o.data.materials.append(MAT); o.rotation_euler = __import__('mathutils').Matrix([[K.incl[a][b] * (-1 if (a == 2) != (b == 2) else 1) for b in (0, 2, 1)] for a in (0, 2, 1)]).to_euler()
    studio(1.); m = float(((lo + hi) / 2)[1]); [setattr(l, 'location', l.location + Vector((0, 0, m - 1.45))) for l in sc.objects if l.type == 'LIGHT']; foto_(NOME + '_vista', (-.25, m + .10, 2.6), (float((lo + hi)[0] / 2), m, 0), math.degrees(2 * math.atan(.56 * max((hi - lo)[:2]) / 2.6)), 480, 480, 20)
