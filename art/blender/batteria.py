# The giant drum kit of the Jazz course and the sign of the theatre the drummer sits on: true shapes, in metres. Turned shells, hoops, lugs, a kettledrum of hammered copper with its
# brass stand and its long mallet, an art-deco sign over the street with its bulbs and letters of our own drawing. Every point carries its colour (with the shade that Cycles bakes),
# how rough and how metallic it is, what it is made of, and how much light it gets from the two families of bulbs that take turns on the beat.
#   blender --background --python batteria.py -- <where to write> <samples> [only=name,name] [foto=file.png]
import bpy, bmesh, sys, os, math, json, base64, time
import numpy as np
A = sys.argv[sys.argv.index('--') + 1:]; OUT, CAMP = A[0], int(A[1]); OPZ = dict(q.split('=', 1) for q in A[2:] if '=' in q); SOLO = OPZ.get('only', '').split(',') if OPZ.get('only') else None; t0 = time.time()
TAU, PI, f4 = math.tau, math.pi, np.float32; dice = lambda *a: print('RISULTATO', *a, flush=True); V3 = lambda *a: np.array(a, float); vN = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12); sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
sc = bpy.context.scene
for q in list(bpy.data.objects): bpy.data.objects.remove(q)
# ---------- what things are made of: colour, roughness, metal, kind (0 plain, 1 hammered copper, 2 lacquer full of glitter, 3 4 5 wood along x y z, 6 velvet, 7 lit glass, 8 metal turned on the lathe, 9 felt) ----------
MATE = dict(cromo=('#dfe6ec', .12, 1, 0), acciaio=('#cdd5dc', .22, 1, 8), ottone=('#e2b252', .20, 1, 0), oro=('#f0c566', .16, 1, 0), oro2=('#c8913c', .34, 1, 0), rame=('#d98a5c', .24, 1, 1), bronzo=('#d9a748', .30, 1, 8), lacca=('#8f0f1c', .16, 0, 2), smalto=('#7c0f1f', .14, 0, 0), smalto2=('#a51d2c', .20, 0, 0), crema=('#efe2c4', .30, 0, 0), marmo=('#17171c', .12, 0, 0), notte=('#142a3a', .16, 0, 0), legno=('#8a5630', .42, 0, 4), legnox=('#8a5630', .42, 0, 3), legnoz=('#8a5630', .42, 0, 5), acero=('#cfa268', .40, 0, 4), velluto=('#a11426', .95, 0, 6), vetro=('#fff0cf', .30, 0, 7), feltro=('#efe6d2', .98, 0, 9), feltro2=('#9a1522', .98, 0, 9), gomma=('#1b1b1f', .70, 0, 0), nero=('#0f0f13', .22, 0, 0))
esa = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]); NOMI = list(MATE)
# ---------- shapes ----------
def rete(nu, nv, giu=False): i, j = np.meshgrid(np.arange(nv), np.arange(nu), indexing='ij'); a = i * (nu + 1) + j; q = np.stack([a, a + 1, a + nu + 2, a + nu + 1], -1).reshape(-1, 4); return q[:, ::-1] if giu else q
def smussa(P, r=.06, k=2, chiuso=False, K=[1]): # the corners of a profile, rounded
    P = np.array(P, float); n = len(P); O = []; k = min(k, K[0])
    for i in range(n):
        if not chiuso and i in (0, n - 1): O.append(P[i]); continue
        b = P[i]; u, v = P[i - 1] - b, P[(i + 1) % n] - b; lu, lv = np.linalg.norm(u), np.linalg.norm(v); u, v = u / lu, v / lv; t = min(r, .46 * lu, .46 * lv)
        if np.dot(u, v) < -.996 or t < 1e-4: O.append(b); continue
        for s in np.linspace(0, 1, k + 1): O.append((1 - s) ** 2 * (b + u * t) + 2 * s * (1 - s) * b + s * s * (b + v * t))
    return np.array(O + [O[0]] if chiuso else O)
def giro(P, n=64, a0=0., a1=TAU): # turned round y; the profile goes up on the outside
    P = np.asarray(P, float); a = np.linspace(a0, a1, n + 1); V = np.stack([P[:, None, 0] * np.sin(a), np.repeat(P[:, None, 1], n + 1, 1), P[:, None, 0] * np.cos(a)], -1); return V.reshape(-1, 3), rete(n, len(P) - 1)
def tubo(P, r, n=10, tappi=True):
    P = np.asarray(P, float); m = len(P); r = np.broadcast_to(np.asarray(r, float), (m,)); T = vN(np.gradient(P, axis=0)); N = np.zeros_like(P); q = V3(0, 1, 0) if abs(T[0][1]) < .9 else V3(1, 0, 0); N[0] = vN(q - T[0] * (q @ T[0]))
    for i in range(1, m): q = N[i - 1] - T[i] * (N[i - 1] @ T[i]); N[i] = vN(q)
    B = np.cross(T, N); a = np.linspace(0, TAU, n + 1); V = P[:, None] + r[:, None, None] * (np.cos(a)[None, :, None] * N[:, None] + np.sin(a)[None, :, None] * B[:, None]); F = rete(n, m - 1, True); V = V.reshape(-1, 3)
    if tappi:
        for i, g in ((0, 0), (m - 1, 1)): c = len(V); V = np.concatenate([V, P[i][None]]); k = i * (n + 1) + np.arange(n); f = np.stack([k, k + 1, np.full(n, c), np.full(n, -1)], 1); f = f[:, [1, 0, 2, 3]] if g else f; F = np.concatenate([F, f[:, [1, 0, 2, 3]]])
    return V, F
def scatola(c, d, r=.08, seg=1): # a box with rounded edges
    b = bmesh.new(); bmesh.ops.create_cube(b, size=1.); seg = 1
    for v in b.verts: v.co = (v.co[0] * d[0], v.co[1] * d[1], v.co[2] * d[2])
    if r > 0: bmesh.ops.bevel(b, geom=list(b.edges), offset=min(r, .45 * min(d)), segments=seg, affect='EDGES', profile=.5)
    b.verts.index_update(); V = np.array([v.co[:] for v in b.verts]) + V3(*c); F = [[v.index for v in f.verts] for f in b.faces]; F = np.array([(f + [-1])[:4] for f in F]); b.free(); return V, F
def palla(c, r, nu=16, nv=10, su=1.): # an ellipsoid
    r = np.broadcast_to(np.asarray(r, float), (3,)); t = np.linspace(-PI / 2, PI / 2 * su, nv + 1); P = np.stack([np.cos(t), np.sin(t)], 1); V, F = giro(P, nu); return V * r + V3(*c), F
def estrudi(Q, z0, z1, s=.05): # a flat shape (convex or star-shaped seen from its middle, counterclockwise), with its front edge cut
    Q = np.asarray(Q, float); n = len(Q); c = Q.mean(0); N = np.roll(Q, -1, 0) - np.roll(Q, 1, 0); N = vN(np.stack([N[:, 1], -N[:, 0]], 1)); q = Q - N * s; k = np.arange(n); j = (k + 1) % n; A_ = lambda P, z: np.c_[P, np.full(n, z)]; V = np.concatenate([A_(Q, z0), A_(Q, z1 - s), A_(q, z1), [[*c, z1]]]); F = np.concatenate([np.stack([k, j, j + n, k + n], 1), np.stack([k + n, j + n, j + 2 * n, k + 2 * n], 1), np.stack([k + 2 * n, j + 2 * n, np.full(n, 3 * n), np.full(n, -1)], 1)]); return V, F
def fascia(E, I, z0, z1, s=.05): # a band between two lines of as many points (outside, inside), pushed out from z0 to z1
    E, I = np.asarray(E, float), np.asarray(I, float); n = len(E); d = vN(E - I); e, i_ = E - d * s, I + d * s; A_ = lambda P, z: np.c_[P, np.full(n, z)]; V = np.concatenate([A_(E, z0), A_(E, z1 - s), A_(e, z1), A_(i_, z1), A_(I, z1 - s), A_(I, z0)]); k = np.arange(n - 1); F = [np.stack([k + a * n, k + 1 + a * n, k + 1 + (a + 1) * n, k + (a + 1) * n], 1) for a in range(5)]
    for a, g in ((0, 1), (n - 1, 0)): f = np.array([[a, a + n, a + 4 * n, a + 5 * n], [a + n, a + 2 * n, a + 3 * n, a + 4 * n]]); F.append(f[:, ::-1] if g else f)
    return V, np.concatenate(F)
def gira(V, ax=0., ay=0., az=0., p=(0, 0, 0)): # turned round x, then z, then y, and moved
    V = np.asarray(V, float)
    if ax: c, s = math.cos(ax), math.sin(ax); V = V @ np.array([[1, 0, 0], [0, c, s], [0, -s, c]])
    if az: c, s = math.cos(az), math.sin(az); V = V @ np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]])
    if ay: c, s = math.cos(ay), math.sin(ay); V = V @ np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]])
    return V + V3(*p)
class Cosa:
    def __init__(s, nome): s.nome, s.V, s.F, s.M, s.n, s.luci = nome, [], [], [], 0, []
    def m(s, q, mat, T=None, giu=False): # a shape, of what, moved how
        V, F = q; V = T(V) if T else np.asarray(V, float); F = np.asarray(F); G = F.copy(); G[G >= 0] += s.n
        if giu: G = np.where(G[:, 3:] < 0, G[:, [2, 1, 0, 3]], G[:, ::-1])
        s.V.append(V); s.F.append(G); s.M.append(np.full(len(F), NOMI.index(mat))); s.n += len(V); return s
    def lampada(s, p, fase, d=None, r=.24): # a bulb in its brass socket; d: the way it looks
        s.luci.append([*p, fase, r]); d = vN(V3(*d)) if d is not None else V3(0, 0, 1); P = V3(*p); s.m(tubo([P - d * r * 1.25, P - d * r * .35], [r * 1.05, r * .80], 6, False), 'oro2'); return s
COSE = {}
def cosa(nome): c = COSE[nome] = Cosa(nome); return c
# ================= THE LETTERS: a broad stem and thin lines, as they did in the twenties; drawn by us =================
def arco(cx, cy, rx, ry, a0, a1, n=18): a = np.linspace(math.radians(a0), math.radians(a1), n); return np.stack([cx + rx * np.cos(a), cy + ry * np.sin(a)], 1)
def ret(x0, y0, x1, y1): return ('p', [(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
G_, L_ = .30, .085 # broad, thin
LETT = dict(I=(.30, [ret(0, 0, G_, 1)]), L=(.68, [ret(0, 0, G_, 1), ret(G_, 0, .68, L_)]),
  P=(.74, [ret(0, 0, G_, 1), ('f', arco(.32, .705, .42, .295, 90, -90), arco(.30, .705, .27, .295 - L_, 90, -90))]),
  B=(.80, [ret(0, 0, G_, 1), ('f', arco(.32, .765, .38, .235, 90, -90), arco(.30, .765, .24, .235 - L_ * .9, 90, -90)), ('f', arco(.32, .285, .48, .285, 90, -90), arco(.30, .285, .30, .285 - L_, 90, -90))]),
  D=(.90, [ret(0, 0, G_, 1), ('f', arco(.32, .50, .58, .50, 90, -90, 26), arco(.30, .50, .42, .50 - L_, 90, -90, 26))]),
  U=(.80, [ret(0, .38, G_, 1), ret(.80 - L_, .38, .80, 1), ('f', arco(.40, .39, .40, .39, 180, 360, 24), np.stack([np.linspace(G_, .80 - L_, 24), .39 - .30 * np.sqrt(np.maximum(0, 1 - np.linspace(-1, 1, 24) ** 2))], 1))]),
  G=(.92, [('f', arco(.48, .50, .48, .50, 48, 330, 34), np.stack([.60 + .27 * np.cos(np.radians(np.linspace(62, 316, 34))), .50 + .41 * np.sin(np.radians(np.linspace(62, 316, 34)))], 1)), ret(.60, .36, .92, .36 + L_), ret(.92 - L_, .12, .92, .42)]),
  A=(.94, [('p', [(0, 0), (L_ * 1.05, 0), (.47, .86), (.42, 1.0)]), ('p', [(.58, 0), (.94, 0), (.55, 1.0), (.42, 1.0), (.38, .90)]), ret(.20, .27, .68, .27 + L_)]),
  N=(.88, [ret(0, 0, L_, 1), ret(.88 - L_, 0, .88, 1), ('p', [(0, 1.0), (.56, 0), (.88, 0), (.34, 1.0)])]))
STELI = dict(I=[(.15, 4)], L=[(.15, 4)], P=[(.15, 4)], B=[(.15, 4)], D=[(.15, 4)], U=[(.15, 3)]) # where bulbs run along the broad stem
def scritta(c, T, alto, dove, spazio=.16, fase=0, bulbi=False): # dove(x, y, z): from the flat of the letters (x from the middle, y from the bottom, z outwards) to the place where they stand
    w = [LETT[k][0] if k != ' ' else .45 for k in T]; tot = sum(w) + spazio * (len(T) - 1); x = -tot / 2; j = fase
    for k, wi in zip(T, w):
        if k != ' ':
            for p in LETT[k][1]:
                for bordo, z0, z1, mat in ((.035, 0., .055, 'oro'), (0., .03, .115, 'smalto')): # a golden outline, and the red letter on it
                    if p[0] == 'p': Q = np.array(p[1], float); ce = Q.mean(0); N = np.roll(Q, -1, 0) - np.roll(Q, 1, 0); N = vN(np.stack([N[:, 1], -N[:, 0]], 1)); q = estrudi(Q + N * bordo * 1.3, z0, z1, .018)
                    else: E, I = np.array(p[1], float), np.array(p[2], float); d = vN(E - I); q = fascia(E + d * bordo, I - d * bordo, z0, z1, .018); q = (q[0], q[1] if np.cross(E[1] - E[0], (I - E)[0]) > 0 else q[1][:, ::-1])
                    c.m(q, mat, lambda V: dove((V[:, 0] + x) * alto, V[:, 1] * alto, V[:, 2] * alto))
            for sx, n in (STELI.get(k, []) if bulbi else []):
                for y in np.linspace(.14, .86, n) if k != 'U' else np.linspace(.40, .86, n): a = dove(np.array([(sx + x) * alto]), np.array([y * alto]), np.array([.15 * alto]))[0]; b = dove(np.array([(sx + x) * alto]), np.array([y * alto]), np.array([.05 * alto]))[0]; c.lampada(a, j % 2, a - b, .20); j += 1
        x += wi + spazio
# ================= THE SIGN OF THE THEATRE =================
# origin: the middle of the road, on the ground; z towards who arrives; x to the right of who arrives. The opening is 31 m wide and 14.3 high; the roof is 18.5 high
def insegna():
    c = cosa('insegna'); Y0, Y1, ZF, XT, ZT, RT = 14.3, 18.5, 6.6, 14.95, 6.9, 7.6
    # the outline of the sign seen from above: a straight front between two round towers
    a0 = math.degrees(math.asin((ZF - ZT) / RT)); tx = XT - RT * math.cos(math.radians(a0)); T1 = [(XT - RT * math.cos(math.radians(a)), ZT + RT * math.sin(math.radians(a))) for a in np.linspace(a0, 205, 25)]; L1 = np.array([(x, ZF) for x in np.linspace(-tx, tx, 5)][1:-1]); D1 = np.array(T1); S1 = D1[::-1] * (-1, 1); LIN = np.concatenate([S1, L1, D1]); n = len(LIN); T = vN(np.gradient(LIN, axis=0)); NO = np.stack([-T[:, 1], T[:, 0]], 1) * (1 if True else 1); NO = NO * np.sign((NO * (LIN - V3(0, -9))).sum(1))[:, None]; l_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(LIN, axis=0), axis=1))]
    def corre(P, mat, giu=False): P = np.asarray(P, float); V = np.stack([LIN[None, :, 0] + NO[None, :, 0] * P[:, None, 0], np.repeat(P[:, None, 1], n, 1), LIN[None, :, 1] + NO[None, :, 1] * P[:, None, 0]], -1); c.m((V.reshape(-1, 3), rete(n - 1, len(P) - 1)), mat, giu=giu) # a moulding that runs along the outline: P = (outwards, height), going up
    def lungo(l): return np.array([np.interp(l, l_, LIN[:, 0]), np.interp(l, l_, LIN[:, 1])]), vN(np.array([np.interp(l, l_, NO[:, 0]), np.interp(l, l_, NO[:, 1])]))
    H = Y1 - Y0
    corre(smussa([(-1.2, Y0 + .02), (.10, Y0 + .02), (.42, Y0 + .10), (.55, Y0 + .30), (.42, Y0 + .52), (.42, Y0 + .60), (.20, Y0 + .74), (.05, Y0 + .80)], .09, 3), 'oro'); corre([(.02, Y0 + .78), (.02, Y1 - .86)], 'vetro'); corre(smussa([(.05, Y1 - .88), (.20, Y1 - .82), (.42, Y1 - .68), (.42, Y1 - .60), (.58, Y1 - .36), (.58, Y1 - .16), (.36, Y1 + .02), (.36, Y1 + .30), (.10, Y1 + .42), (-.5, Y1 + .42), (-.6, Y1)], .09, 3), 'oro')
    corre(smussa([(.06, Y0 + .84), (.13, Y0 + .84), (.13, Y0 + .96), (.03, Y0 + .96)], .02, 1), 'smalto2'); corre(smussa([(.06, Y1 - 1.04), (.13, Y1 - 1.04), (.13, Y1 - .92), (.03, Y1 - .92)], .02, 1), 'smalto2')
    for y, d, k in ((Y0 + .31, .60, 0), (Y1 - .27, .63, 1)): # two rows of bulbs that chase each other
        m = int(round(l_[-1] / 1.22)) // 2 * 2
        for i in range(m):
            p, q = lungo((i + .5) / m * l_[-1])
            if p[1] > -4.2: c.lampada((p[0] + q[0] * d, y, p[1] + q[1] * d), (i + k) % 2, (q[0], 0, q[1]), .21)
    # roof and ceiling, with its golden ribs and its bulbs
    ce = np.array([(0, -5.6)]); C_ = np.concatenate([LIN - NO * .55, [(XT + 3, -5.6)], ce, [(-XT - 3, -5.6)]]); k = np.arange(len(C_)); j = (k + 1) % len(C_); m0 = V3(0, 0)
    for y, mat, g in ((Y1 + .02, 'marmo', 0), (Y0 + .04, 'smalto', 1)): V = np.concatenate([np.stack([C_[:, 0], np.full(len(C_), y), C_[:, 1]], 1), [[0, y, 0]]]); F = np.stack([j, k, np.full(len(k), len(C_)), np.full(len(k), -1)], 1); c.m((V, F), mat, giu=bool(g) == (np.cross(V[1] - V[-1], V[0] - V[-1])[1] > 0))
    for x in np.linspace(-13, 13, 9): c.m(scatola((x, Y0 - .02, .5), (.34, .26, 11.4), .08, 2), 'oro')
    for z in np.linspace(-4.4, 5.2, 4): c.m(scatola((0, Y0 + .0, z), (27.5, .20, .26), .06, 1), 'oro2')
    for i, x in enumerate(np.linspace(-11.4, 11.4, 8)):
        for u, z in enumerate((-2.8, .4, 3.6)): c.m(giro(smussa([(.01, Y0 - .10), (.55, Y0 - .10), (.85, Y0 + .02)], .05, 2), 14), 'oro2', lambda V: V + V3(x, 0, z), giu=False); c.lampada((x, Y0 - .24, z), (i + u) % 2, (0, -1, 0), .30)
    # the back: closed
    c.m(scatola((0, (Y0 + Y1) / 2, -5.4), (36, H, .5), .06, 1), 'smalto')
    # under each tower a cup in steps, down to the pillar
    for e in (1, -1):
        P = [(.4, 7.4), (1.5, 7.4), (1.9, 7.9), (2.4, 8.0), (2.5, 8.9), (3.1, 9.1), (3.2, 9.9), (3.9, 10.1), (4.0, 10.9), (4.8, 11.1), (4.95, 11.9), (5.8, 12.1), (5.95, 12.9), (6.9, 13.1), (7.1, 13.8), (7.1, 14.4)]; 
        mat = ['oro', 'oro', 'oro', 'smalto', 'oro', 'smalto2', 'oro', 'smalto', 'oro', 'smalto2', 'oro', 'smalto', 'oro', 'smalto2', 'smalto2']
        for i in range(len(P) - 1): c.m(giro([P[i], P[i + 1]], 30), mat[i], lambda V: V + V3(e * XT, 0, ZT))
        for r, y, m in ((3.62, 9.98, 9), (5.42, 11.98, 14), (6.50, 12.98, 18)):
            for i in range(m): a = (i + .5) / m * TAU; c.lampada((e * XT + r * math.sin(a), y - .06, ZT + r * math.cos(a)), i % 2, (math.sin(a) * .5, -1, math.cos(a) * .5), .19)
    # the pillars: black marble at the foot, burgundy enamel with golden half columns, a fan of feathers over the door of the box office
    for e in (1, -1):
        X = e * 18.4; c.m(scatola((X, .75, 0), (6.0, 1.5, 11.2), .10, 2), 'marmo'); c.m(scatola((X, 1.62, 0), (5.7, .26, 10.9), .08, 2), 'oro'); c.m(scatola((X, 7.7, 0), (5.2, 12.2, 10.4), .10, 2), 'smalto'); c.m(scatola((X, 13.75, 0), (5.9, .9, 11.0), .12, 2), 'oro')
        for i, x in enumerate(np.linspace(-1.9, 1.9, 5)): P = [(.01, 1.75), (.36, 1.75), (.36, 2.0), (.28, 2.15), (.28, 12.2), (.36, 12.35), (.36, 12.9), (.01, 13.2)]; c.m(giro(P, 8, -PI / 2, PI / 2), 'oro' if i % 2 == 0 else 'crema', lambda V: V + V3(X + x, 0, 5.2))
        for z in np.linspace(-3.6, 3.6, 5): P = [(.01, 1.75), (.36, 1.75), (.36, 2.0), (.28, 2.15), (.28, 12.2), (.36, 12.35), (.36, 12.9), (.01, 13.2)]; c.m(giro(P, 8, -PI / 2, PI / 2), 'oro' if abs(z) > 1 else 'crema', lambda V: gira(V, ay=-e * PI / 2, p=(X - e * 2.6, 0, z)))
        for i, x in enumerate((-1.42, 1.42)):
            for u, y in enumerate(np.linspace(2.7, 7.0, 5)): c.lampada((X + x, y, 5.36), (i + u) % 2, (0, 0, 1), .19)
        for z in (-2.7, 2.7):
            for u, y in enumerate(np.linspace(2.7, 11.7, 8)): c.lampada((X - e * 2.78, y, z), (u + int(z > 0)) % 2, (-e, 0, 0), .19)
    # letters: PULLI on the left tower, BIG between his legs, BAND on the right one
    def suTorre(e): return lambda x, y, z: (lambda a: np.stack([e * XT + (RT + .02 + z) * np.sin(a), Y0 + 1.12 + y, ZT + (RT + .02 + z) * np.cos(a)], 1))(e * math.radians(-14) + x / RT)
    scritta(c, 'PULLI', 2.02, suTorre(-1)); scritta(c, 'BAND', 2.02, suTorre(1), fase=1); scritta(c, 'BIG', 2.02, lambda x, y, z: np.stack([x, Y0 + 1.12 + y, ZF + .02 + z], 1), .14)
    # the cushion he sits on: red velvet, a golden cord, tassels at the corners
    a, b, h, y = 8.4, 6.4, 1.0, Y1 + 1.0; nu, nv = 32, 14; u, v = np.meshgrid(np.linspace(-PI, PI, nu + 1), np.linspace(-PI / 2, PI / 2, nv + 1)); sp = lambda q, m: np.sign(q) * np.abs(q) ** m; X = a * sp(np.cos(v), .55) * sp(np.sin(u), .42); Z = b * sp(np.cos(v), .55) * sp(np.cos(u), .42); r = np.maximum(np.abs(X) / a, np.abs(Z) / b); ang = np.abs(X * Z) / (a * b); Y = h * sp(np.sin(v), .75) * (1.0 - .62 * ang ** 3) * (1 + .05 * np.sin(X * 1.7) * np.sin(Z * 1.9)); c.m((np.stack([X, y + Y - .30 * np.exp(-(X ** 2 + (Z - 1) ** 2) / 9) * (Y > 0), Z + .4], -1).reshape(-1, 3), rete(nu, nv)), 'velluto')
    t = np.linspace(-PI, PI, 49); c.m(tubo(np.stack([(a + .05) * sp(np.sin(t), .42), np.full(49, y), (b + .05) * sp(np.cos(t), .42) + .4], 1), .15, 6, False), 'oro')
    for ex in (1, -1): p = V3(ex * (a + .1), y, b + .5); c.m(palla(p, .34, 10, 6), 'oro'); c.m(giro([(.30, -.30), (.44, -1.5), (.40, -1.75)][::-1], 10), 'oro2', lambda V: V + p); c.m(giro(smussa([(.16, -.45), (.33, -.40), (.33, -.28), (.16, -.2)], .04, 1), 10), 'oro', lambda V: V + p)
    # his floor tom on the right tower, his cymbal's stand on the left one
    K, y0 = 11.5, 20.3; X, Z, yt, R = 1.30 * K, .72 * K, y0 + .64 * K, .46 * K; tamburo(c, R, yt, Y1 + 1.1, 10, V3(X, 0, Z), pelle=True, n=48)
    for i in range(3): g = i / 3 * TAU + .5; q = V3(X + (R + .25) * math.sin(g), 0, Z + (R + .25) * math.cos(g)); c.m(tubo([q + V3(0, yt - 3.2, 0), q + V3(0, Y1 + 1.0, 0), q + V3(math.sin(g) * .5, Y1 + .55, math.cos(g) * .5)], .17, 8), 'cromo'); c.m(palla(q + V3(math.sin(g) * .55, Y1 + .52, math.cos(g) * .55), (.34, .26, .34), 10, 6), 'gomma')
    X, Z, yt = -1.30 * K, .78 * K, y0 + 1.25 * K; c.m(tubo([(X, Y1 + .9, Z), (X, yt - 5.2, Z)], .30, 12), 'cromo'); c.m(tubo([(X, yt - 5.4, Z), (X, yt + .75, Z)], .17, 10), 'cromo'); c.m(giro(smussa([(.17, -.3), (.44, -.3), (.44, .3), (.17, .3)], .06, 2), 14), 'ottone', lambda V: V + V3(X, yt - 5.3, Z)); c.m(giro(smussa([(.17, -.34), (.62, -.34), (.62, -.08), (.17, -.08)], .06, 2), 14), 'feltro2', lambda V: V + V3(X, yt, Z)); c.m(giro(smussa([(.17, .30), (.36, .30), (.30, .62), (.17, .66)], .05, 2), 12), 'ottone', lambda V: V + V3(X, yt, Z))
    for i in range(3): g = i / 3 * TAU + .2; d = V3(math.sin(g), 0, math.cos(g)); q = V3(X, 0, Z); c.m(tubo([q + V3(0, Y1 + 3.9, 0) + d * .2, q + d * 2.7 + V3(0, Y1 + .75, 0)], .15, 8), 'cromo'); c.m(palla(q + d * 2.75 + V3(0, Y1 + .70, 0), .30, 10, 6), 'gomma')
# ================= DRUMS: y = the height of the skin (its edge), down to y0 =================
def tamburo(c, R, y, y0, nt, o=(0, 0, 0), pelle=False, acciaio=False, n=72, lampade=0):
    o = V3(*o); sp = lambda V: V + o; W = 'acciaio' if acciaio else 'lacca'
    if acciaio: h = y - y0; c.m(giro(smussa([(R, y0), (R, y - .95), (R + .13, y - .80), (R, y - .65), (R, y - .12)], .06, 2), n), W, sp)
    else: P = [(R, q) for q in np.linspace(y0, y - .12, 6)]; c.m(giro(P, n), W, sp)
    # the hoop that holds the skin: folded three times, chromed; and the one below
    c.m(giro(smussa([(R + .02, y - .66), (R + .30, y - .66), (R + .42, y - .56), (R + .30, y - .46), (R + .30, y - .02), (R + .40, y + .10), (R + .26, y + .24), (R - .02, y + .22), (R - .20, y + .13), (R - .26, y - .02)], .07, 2), n), 'cromo', sp)
    if y0 > -.5: c.m(giro(smussa([(R - .1, y0 - .06), (R + .36, y0 - .06), (R + .44, y0 + .06), (R + .30, y0 + .18), (R + .30, y0 + .52), (R + .02, y0 + .58)], .07, 2), n), 'cromo', sp)
    if pelle: P = [(R - .2, y - .02), (R - .5, y + .04), (R * .55, y + .05), (0.01, y + .05)]; c.m(giro(P, n), 'crema', sp)
    alto = max(y0 + .35, .35) if y0 > -.5 else .4; ym = (y + alto) / 2 if y - alto > 1.6 else y - .75; lb = min(1.7, (y - alto) * .34)
    for i in range(nt):
        a = (i + .5) / nt * TAU; g = lambda V: gira(V, ay=a, p=o); r = R + .52
        c.m(tubo([(0, y - .10, r), (0, alto if y - alto > 1.6 else y - 1.3, r)], .085, 7), 'cromo', g); c.m(scatola((0, y - .20, R + .43), (.52, .40, .42), .08, 2), 'cromo', g); c.m(giro(smussa([(.01, .0), (.15, .0), (.15, .22), (.01, .26)], .03, 1), 6), 'cromo', lambda V: g(V + V3(0, y - .02, r)))
        if y - alto > 1.6 or not acciaio: # the lug: a shield with three steps, like the front of a theatre
            for d, w, h in ((.10, .92, lb), (.24, .66, lb * .82), (.38, .40, lb * .64)): c.m(scatola((0, ym, R + d - .06), (w, h, .26), .09, 2), 'ottone', g)
            c.m(giro(smussa([(.01, -lb * .56), (.17, -lb * .56), (.20, -lb * .46), (.20, lb * .46), (.17, lb * .56), (.01, lb * .56)], .04, 1), 10), 'ottone', lambda V: g(V + V3(0, ym, r)))
    for i in range(lampade): a = i / lampade * TAU; c.lampada((o[0] + (R + .34) * math.sin(a), y - .92, o[2] + (R + .34) * math.cos(a)), i % 2, (math.sin(a), -.2, math.cos(a)), .17)
def rullante(): tamburo(cosa('rullante'), 13., 1.5, -1.6, 16, acciaio=True, n=88, lampade=44)
def tom_a(): tamburo(cosa('tom_a'), 12.4, 3.2, -1.6, 14, n=88, lampade=40)
def tom_b(): tamburo(cosa('tom_b'), 12.4, 4.9, -1.6, 14, n=88, lampade=40)
def tom_c(): tamburo(cosa('tom_c'), 7.3, 6.6, -1.6, 10, n=64, lampade=24)
# ================= THE KETTLEDRUM THAT THROWS THE KARTS =================
# origin on the ground under the middle of the skin (which lives in the game: radius 7.06, 6.6 m high); nothing above 6.6 inside a radius of 7
def caldaia():
    c = cosa('caldaia'); f = np.linspace(.12, PI / 2, 14); c.m(giro(np.stack([6.98 * np.sin(f) ** .80, 6.02 - 5.05 * np.cos(f) ** 1.08], 1), 60), 'rame'); c.m(giro([(6.98, 6.0), (7.0, 6.45)], 60), 'rame'); c.m(giro(smussa([(.01, .72), (1.5, .72), (1.75, .95), (1.55, 1.15)], .08, 2), 24), 'ottone')
    c.m(giro(smussa([(7.02, 5.72), (7.36, 5.72), (7.46, 5.86), (7.30, 6.02), (7.30, 6.36), (7.44, 6.48), (7.32, 6.62), (7.08, 6.58), (7.04, 6.40)], .07, 2), 72), 'ottone'); c.m(giro(smussa([(6.86, 4.96), (7.02, 4.96), (7.06, 5.06), (7.02, 5.16), (6.92, 5.16)], .03, 1), 60), 'ottone')
    c.m(giro(smussa([(5.3, .0), (6.6, .0), (6.6, .42), (6.2, .52), (6.0, .66), (.01, .66)], .08, 2), 72), 'legnox'); c.m(giro(smussa([(6.56, .10), (6.70, .10), (6.74, .20), (6.70, .32), (6.56, .32)], .04, 1), 72), 'ottone'); c.m(giro([(6.02, .672), (.5, .672)], 60), 'velluto')
    for i in range(8):
        a = (i + .5) / 8 * TAU; g = lambda V: gira(V, ay=a); t = np.linspace(0, 1, 9)
        c.m(tubo(np.stack([0 * t, .70 + 5.05 * t, 5.15 + 2.42 * np.sin(np.clip(t * 1.25, 0, 1) * PI / 2) ** 1.4], 1), .17 - .04 * t, 8), 'ottone', g) # the ribs that carry it
        c.m(tubo([(0, 4.5, 7.62), (0, 6.72, 7.62)], .10, 8), 'cromo', g); c.m(scatola((0, 5.90, 7.50), (.62, .46, .46), .10, 2), 'ottone', g); c.m(giro(smussa([(.01, 6.52), (.24, 6.52), (.20, 6.74), (.12, 6.86), (.01, 6.88)], .04, 1), 10), 'ottone', lambda V: g(V + V3(0, 0, 7.62)))
        for e in (1, -1): c.m(palla((0, 0, 0), (.27, .15, .07), 10, 6), 'ottone', lambda V: g(gira(V, az=e * .55, p=(e * .26, 6.88, 7.62)))) # its wing nut
    for i in range(6): a = (i + .5) / 6 * TAU; g = lambda V: gira(V, ay=a, p=(6.0 * math.sin(a), 0, 6.0 * math.cos(a))); c.m(palla((0, .82, 0), (.30, .22, .30), 12, 7), 'ottone', g)
    for i in range(26): a = i / 26 * TAU; c.lampada((7.30 * math.sin(a), 5.50, 7.30 * math.cos(a)), i % 2, (math.sin(a), -.35, math.cos(a)), .19)
    for i in range(24): a = i / 24 * TAU; c.lampada((6.72 * math.sin(a), .50, 6.72 * math.cos(a)), i % 2, (math.sin(a), .6, math.cos(a)), .15)
# a lyre of brass that carries the mallet: origin on the ground, the pin at 8.3 m
def sostegno():
    c = cosa('sostegno'); c.m(scatola((0, .35, .2), (7.4, .70, 5.0), .12, 2), 'marmo'); c.m(scatola((0, .80, .2), (6.6, .26, 4.3), .08, 2), 'ottone'); c.m(scatola((0, 1.12, .2), (5.6, .42, 3.4), .10, 2), 'smalto')
    K = np.array([(.55, 1.3), (1.6, 1.55), (2.55, 2.3), (3.05, 3.6), (2.85, 5.0), (2.35, 6.2), (2.10, 7.3), (2.30, 8.4), (2.95, 9.5), (3.75, 10.05), (4.30, 9.75), (4.25, 9.15), (3.85, 9.05)]); t = np.linspace(0, len(K) - 1, 46); k = np.arange(len(K)); D = lambda q: np.interp(t, k, q); C = np.stack([D(K[:, 0]), D(K[:, 1])], 1)
    for _ in range(6): C[1:-1] = (C[:-2] + 2 * C[1:-1] + C[2:]) / 4
    r = np.interp(np.linspace(0, 1, 46), [0, .15, .55, .85, 1], [.42, .40, .30, .20, .10])
    for e in (1, -1): c.m(tubo(np.c_[C[:, 0] * e, C[:, 1], np.zeros(46)], r, 12), 'ottone'); c.m(palla((e * 3.80, 9.08, 0), .24, 12, 8), 'ottone'); c.m(palla((e * 2.28, 8.3, 0), (.42, .48, .48), 14, 9), 'ottone'); c.m(tubo([(e * 2.2, 8.2, .2), (e * 2.6, 1.25, 1.75)], .15, 8), 'cromo'); c.m(palla((e * 2.62, 1.25, 1.78), (.30, .22, .30), 10, 6), 'ottone')
    c.m(tubo([(-2.4, 8.3, 0), (2.4, 8.3, 0)], .20, 12), 'cromo'); c.m(palla((0, 1.65, 0), (.85, .55, .55), 16, 9), 'ottone')
    for x in np.linspace(-1.05, 1.05, 4): c.m(tubo([(x, 1.5, 1.0), (x * 1.5, 7.9, .62)], .035, 5, False), 'oro')
    c.m(tubo([(-1.9, 7.9, .62), (1.9, 7.9, .62)], .10, 8), 'ottone')
    for i in range(16): x = -3.45 + i * .46; c.lampada((x, .72, 2.72), i % 2, (0, .3, 1), .15); c.lampada((x, .72, -2.32), i % 2, (0, .3, -1), .15)
# the mallet: origin in the pin, the head of felt 6.6 m above it, a weight below
def mazzuolo():
    c = cosa('mazzuolo'); c.m(tubo([(0, -1.7, 0), (0, 0, 0), (0, 3, 0), (0, 5.6, 0)], [.24, .25, .21, .19], 14, False), 'acero'); c.m(palla((0, 0, 0), .60, 20, 12), 'ottone'); c.m(giro(smussa([(.26, -.95), (.40, -.90), (.40, -.55), (.55, -.45)], .05, 2), 16), 'ottone'); c.m(giro(smussa([(.55, .45), (.40, .55), (.40, .90), (.25, .95)], .05, 2), 16), 'ottone')
    c.m(palla((0, -2.15, 0), (.78, .72, .78), 20, 12), 'ottone'); c.m(giro(smussa([(.66, -2.30), (.82, -2.30), (.86, -2.15), (.82, -2.0), (.66, -2.0)], .05, 2), 24), 'smalto2')
    c.m(giro(smussa([(.20, 4.75), (.34, 4.80), (.38, 5.05), (.62, 5.30), (.78, 5.42), (.60, 5.52)], .06, 2), 20), 'ottone'); t = np.linspace(-PI / 2, PI / 2, 19); a = np.linspace(0, TAU, 33); X = np.cos(t)[:, None] * np.sin(a)[None]; Z = np.cos(t)[:, None] * np.cos(a)[None]; Y = np.sin(t)[:, None] * np.ones(33)[None]; k = 1 - .045 * np.exp(-(Y / .10) ** 2); c.m((np.stack([1.45 * X * k, 6.6 + 1.28 * Y, 1.38 * Z * k], -1).reshape(-1, 3), rete(32, 18)), 'feltro'); c.m(giro(smussa([(1.34, 6.48), (1.43, 6.50), (1.45, 6.60), (1.43, 6.70), (1.34, 6.72)], .03, 1), 32), 'feltro2', lambda V: V * (1, 1, .955)); c.m(giro(smussa([(.60, 7.74), (.50, 7.92), (.22, 7.98), (.16, 8.10), (.01, 8.14)], .04, 2), 18), 'ottone')
# ================= CYMBALS: bronze, thin at the edge =================
def piatto(): c = cosa('piatto'); S = [(11., -.72), (10.6, -.585), (9.2, -.345), (7, -.105), (4.5, .065), (2.6, .165), (2.1, .215), (1.85, .30), (1.55, .50), (1.15, .76), (.70, .92), (.34, .965), (.30, .97)]; G = [(.30, .90), (.70, .85), (1.10, .70), (1.48, .45), (1.80, .24), (2.1, .15), (2.6, .10), (4.5, .0), (7, -.17), (9.2, -.41), (10.6, -.65), (10.97, -.765)]; c.m(giro(smussa(G + S, .03, 1), 96), 'bronzo')
# what carries the big one over the street: two chromed stands and the bar between them; origin on the ground in the middle of the road, the cymbal at 8.2
def regge():
    c = cosa('regge'); h = 8.2; y = h - 1.5
    for e in (1, -1):
        X = e * 16.7; c.m(tubo([(X, .5, 0), (X, 3.7, 0)], .34, 12), 'cromo'); c.m(tubo([(X, 3.6, 0), (X, y + .3, 0)], .23, 12), 'cromo'); c.m(giro(smussa([(.23, 3.35), (.52, 3.35), (.52, 3.95), (.23, 3.95)], .07, 2), 16), 'ottone', lambda V: V + V3(X, 0, 0)); c.m(scatola((X + e * .55, 3.65, 0), (.7, .22, .12), .05, 2), 'ottone'); c.m(palla((X, y, 0), .46, 16, 10), 'ottone')
        for i in range(3): g = i / 3 * TAU + (0 if e > 0 else PI); d = V3(math.sin(g + PI / 2), 0, math.cos(g + PI / 2)); q = V3(X, 0, 0); c.m(tubo([q + d * .25 + V3(0, 2.7, 0), q + d * 2.1 + V3(0, .22, 0)], .15, 8), 'cromo'); c.m(palla(q + d * 2.15 + V3(0, .20, 0), (.30, .22, .30), 10, 6), 'gomma')
    c.m(tubo([(-16.7, y, 0), (16.7, y, 0)], .24, 12), 'cromo'); c.m(scatola((0, y, 0), (1.1, .74, .74), .12, 2), 'ottone'); c.m(tubo([(0, y, 0), (0, h + 1.7, 0)], .18, 12), 'cromo'); c.m(giro(smussa([(.18, h - .42), (.80, h - .42), (.80, h - .06), (.18, h - .06)], .08, 2), 18), 'feltro2'); c.m(giro(smussa([(.18, h + 1.02), (.62, h + 1.02), (.62, h + 1.26), (.18, h + 1.26)], .07, 2), 18), 'feltro2'); c.m(giro(smussa([(.18, h + 1.28), (.42, h + 1.28), (.34, h + 1.60), (.18, h + 1.66)], .05, 2), 12), 'ottone')
    for e in (1, -1): c.m(palla((0, 0, 0), (.36, .19, .09), 10, 6), 'ottone', lambda V: gira(V, az=e * .5, p=(e * .40, h + 1.62, 0)))
# ================= THE BASS DRUM ONE DRIVES THROUGH =================
# origin: the middle of the road on the ground; it stands across the street, 9 m deep: its front skin looks at -z (at who arrives, when z runs along the road); inside radius 17.9, middle at 9 m
def cassa():
    c = cosa('cassa'); YC, RO, RI, d = 9., 19.2, 17.9, 4.5; g0, g1 = math.radians(-33), math.radians(213); n = 84
    def arco3(P, mat, giu=False, n=n, a0=g0, a1=g1): # a moulding turned round the axis of the drum: P = (radius, depth)
        P = np.asarray(P, float); a = np.linspace(a0, a1, n + 1); V = np.stack([P[:, None, 0] * np.cos(a)[None], YC + P[:, None, 0] * np.sin(a)[None], np.repeat(P[:, None, 1], n + 1, 1)], -1); c.m((V.reshape(-1, 3), rete(n, len(P) - 1)), mat, giu=giu)
    arco3([(RO, q) for q in np.linspace(-d, d, 7)], 'lacca', giu=True); arco3([(RI, q) for q in np.linspace(-d, d, 7)], 'legnoz')
    for e in (-1, 1): # the hoops: turned maple with a red line, and the chromed ring that holds the skin
        z = lambda q: e * (d + .1) + e * q; f = lambda P, m: arco3([(r, z(q)) for r, q in P], m, giu=e > 0)
        f(smussa([(RO + .02, -.62), (RO + .62, -.62), (RO + .72, -.50), (RO + .72, .56), (RO + .58, .70), (RI + 1.16, .70)], .10, 2), 'acero'); f(smussa([(RI + 1.16, .70), (RI + 1.10, .74), (RI + .52, .74), (RI + .46, .70)], .04, 1), 'smalto'); f(smussa([(RI + .46, .70), (RI + .02, .70), (RI - .16, .56), (RI - .16, -.50), (RI + .02, -.62)], .10, 2), 'acero'); f(smussa([(RI - .10, .10), (RI - .42, .10), (RI - .52, -.02), (RI - .42, -.16), (RI - .10, -.16)], .05, 1), 'cromo')
    for i in range(12): # the tension rods with their claws, their keys and their lugs
        a = math.radians(-22 + i * 224 / 11); ca, sa = math.cos(a), math.sin(a); L = lambda V: np.stack([V[:, 0] * ca - V[:, 1] * sa, YC + V[:, 0] * sa + V[:, 1] * ca, V[:, 2]], 1); r = RO + 1.02
        c.m(tubo([(r, 0, -d - .9), (r, 0, d + .9)], .125, 8), 'cromo', L)
        for e in (-1, 1):
            c.m(scatola((RO + .80, 0, e * (d + .42)), (.62, .92, .78), .12), 'cromo', L); c.m(scatola((RO + .28, 0, e * (d + .90)), (1.05, .72, .20), .07), 'cromo', L); c.m(tubo([(r, 0, e * (d + .8)), (r, 0, e * (d + 1.55))], .20, 8), 'ottone', L); c.m(palla((r, 0, e * (d + 1.62)), (.15, .52, .17), 10, 6), 'ottone', L)
            for q, w, h, l in ((.16, 1.05, .34, 2.3), (.42, .78, .34, 1.9), (.68, .50, .34, 1.5)): c.m(scatola((RO + q, 0, e * d * .46), (h, w, l), .10), 'ottone', L)
    for e in (-1, 1): # its spurs, and the blocks of rubber they stand on
        c.m(tubo([(e * 18.3, 5.2, 1.5), (e * 21.9, .25, -1.2)], [.30, .24], 12), 'cromo'); c.m(giro(smussa([(.30, -.4), (.62, -.4), (.62, .4), (.30, .4)], .08, 2), 14), 'ottone', lambda V: gira(V, az=e * .63, p=(e * 19.2, 3.98, .82))); c.m(palla((e * 21.95, .22, -1.24), (.52, .34, .52), 14, 8), 'gomma')
    # the brass edge of the opening and its bulbs: half width 12.6, the arch begins at 4.4 and ends at 10.7
    aw, ah, at = 12.6, 4.4, 10.7; q = np.linspace(0, PI, 41); K = np.concatenate([[(aw, y) for y in (-.3, 1.4, 2.9)], np.stack([aw * np.cos(q), ah + (at - ah) * np.sin(q)], 1), [(-aw, y) for y in (2.9, 1.4, -.3)]])
    c.m(tubo(np.c_[K, np.full(len(K), -d - .02)], .27, 8), 'ottone'); D = np.r_[0, np.cumsum(np.linalg.norm(np.diff(K, axis=0), axis=1))]; T = vN(np.gradient(K, axis=0)); N = np.stack([T[:, 1], -T[:, 0]], 1); m = 40
    for i in range(m): l = (i + .5) / m * D[-1]; p = np.array([np.interp(l, D, K[:, 0]), np.interp(l, D, K[:, 1])]); w = np.array([np.interp(l, D, N[:, 0]), np.interp(l, D, N[:, 1])]); p = p + w * .62; c.lampada((p[0], p[1], -d - .22), i % 2, (0, 0, -1), .20)
# the small cymbals on the pavements: a thin stand; origin on the ground, h = the height of the cymbal
def asta(nome, h):
    c = cosa(nome); c.m(tubo([(0, .7, 0), (0, h * .55, 0)], .16, 10), 'cromo'); c.m(tubo([(0, h * .53, 0), (0, h + .55, 0)], .095, 8), 'cromo'); c.m(giro(smussa([(.10, h * .55 - .2), (.27, h * .55 - .2), (.27, h * .55 + .2), (.10, h * .55 + .2)], .05, 2), 12), 'ottone'); c.m(scatola((.34, h * .55, 0), (.42, .14, .08), .03), 'ottone'); c.m(giro(smussa([(.10, h - .16), (.32, h - .16), (.32, h - .03), (.10, h - .03)], .03, 1), 12), 'feltro2'); c.m(giro(smussa([(.10, h + .36), (.26, h + .36), (.22, h + .56), (.10, h + .60)], .03, 1), 10), 'ottone')
    for i in range(3): g = i / 3 * TAU + .4; d = V3(math.sin(g), 0, math.cos(g)); c.m(tubo([V3(0, 1.75, 0) + d * .13, d * 1.35 + V3(0, .18, 0)], .085, 7), 'cromo'); c.m(palla(d * 1.40 + V3(0, .16, 0), (.19, .15, .19), 8, 5), 'gomma')
def asta_a(): asta('asta_a', 9.2)
def asta_b(): asta('asta_b', 10.6)
def asta_c(): asta('asta_c', 6.0)
# the two sticks that count us in: hickory, along y, the point up
def bacchetta(): c = cosa('bacchetta'); c.m(giro(smussa([(.01, 0), (.30, .02), (.42, .28), (.42, 9.4), (.30, 12.2), (.19, 13.0), (.165, 13.3), (.29, 13.62), (.33, 14.0), (.23, 14.38), (.01, 14.55)], .05, 1), 14), 'acero')
# ================= FROM THE SHAPES TO THE GAME =================
def dentro(V, F): # equal points become one, flat faces go away
    V = np.asarray(V, float); _, ix, inv = np.unique(np.round(V * 2e4).astype(np.int64), axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1); G = np.where(F >= 0, inv[np.maximum(F, 0)], -1); O = []
    for f in G:
        q = []; [q.append(int(a)) for a in f if a >= 0 and a not in q]
        if len(q) > 2: O.append(q)
    return V[ix], O
def monta(c): # one Blender object, with the material of each face
    VV, FF, MM, n = [], [], [], 0
    for V, F, M in zip(c.V, c.F, c.M): lo = F[F >= 0].min(); v, f = dentro(V, np.where(F >= 0, F - lo, -1)); VV.append(v); FF += [[a + n for a in q] for q in f]; MM += [int(M[0])] * len(f); n += len(v)
    me = bpy.data.meshes.new(c.nome); me.from_pydata(np.concatenate(VV).tolist(), [], FF); me.update(); o = bpy.data.objects.new(c.nome, me); sc.collection.objects.link(o)
    for k in NOMI: me.materials.append(MAT[k])
    me.polygons.foreach_set('material_index', MM); [q.select_set(False) for q in sc.objects]; o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40)); return o
def materia(k): h, r, m, _ = MATE[k]; a = bpy.data.materials.new(k); a.use_nodes = True; b = next(q for q in a.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); e = esa(h) ** 2.2; b.inputs['Base Color'].default_value = (*e, 1); b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = m; b.inputs['Emission Color'].default_value = (*e, 1); b.inputs['Emission Strength'].default_value = 1.6 if k == 'vetro' else 0; return a
MAT = {k: materia(k) for k in NOMI}; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = CAMP; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.light_settings.distance = 3.5
b64 = lambda a: base64.b64encode(np.ascontiguousarray(a).tobytes()).decode(); lin = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055)
def scrivi(c, o, terra):
    me = o.data; a = me.color_attributes.new('ombra', 'FLOAT_COLOR', 'CORNER'); me.color_attributes.active_color = a; suolo = None
    if terra: suolo = bpy.data.objects.new('suolo', bpy.data.meshes.new('suolo')); suolo.data.from_pydata([(-60, 0, -60), (-60, 0, 60), (60, 0, 60), (60, 0, -60)], [], [(0, 1, 2, 3)]); sc.collection.objects.link(suolo)
    for q in sc.objects: q.hide_render = q not in (o, suolo); q.select_set(q is o)
    bpy.context.view_layer.objects.active = o; bpy.ops.object.bake(type='AO', target='VERTEX_COLORS'); me = o.data; me.calc_loop_triangles(); nl = len(me.loops); q = np.empty(nl * 4, f4); me.color_attributes['ombra'].data.foreach_get('color', q); ao = q.reshape(-1, 4)[:, 0]; vi = np.empty(nl, int); me.loops.foreach_get('vertex_index', vi); no = np.empty(nl * 3, f4); me.corner_normals.foreach_get('vector', no); no = no.reshape(-1, 3); co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); T = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('loops', T); mi = np.empty(len(me.polygons), int); me.polygons.foreach_get('material_index', mi); ls = np.empty(len(me.polygons), int); me.polygons.foreach_get('loop_total', ls); mi = np.repeat(mi, ls)
    ke = np.concatenate([vi[:, None], np.round(no * (400 if c.nome in ('piatto', 'caldaia') else 40)).astype(int), mi[:, None]], 1); _, ix, inv = np.unique(ke, axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1); n = len(ix); s = np.bincount(inv, ao, n) / np.bincount(inv, minlength=n); P, N, M = co[vi[ix]], no[ix], mi[ix]; ta = [MATE[k] for k in NOMI]; OM = .18 + .82 * np.clip(s * 1.06, 0, 1) ** 1.15; L = np.zeros((n, 2)); B = np.array(c.luci) if c.luci else np.zeros((0, 5))
    for fase in (0, 1): # the light of the bulbs, those of the first family and those of the second
        q = B[B[:, 3] == fase][:, :3]
        for i in range(0, n, 4000):
            if len(q): d = q[None] - P[i:i + 4000, None]; r2 = (d * d).sum(-1); co_ = (d * N[i:i + 4000, None]).sum(-1) / np.sqrt(r2 + 1e-6); L[i:i + 4000, fase] = (np.clip(co_ * .85 + .15, 0, 1) / (r2 + .10) * np.exp(-r2 / 14)).sum(1)
    L = 1 - np.exp(-L * .55); lo, hi = P.min(0), P.max(0); d = dict(n=n, lo=lo.round(4).tolist(), hi=hi.round(4).tolist(), p=b64(np.round((P - lo) / np.maximum(hi - lo, 1e-9) * 65535).astype(np.uint16)), N=b64(np.round(vN(N) * 32767).astype(np.int16)) if c.nome in ('piatto', 'caldaia') else b64(np.round(vN(N) * 127).astype(np.int8)), fini=int(c.nome in ('piatto', 'caldaia')), m=b64(np.concatenate([M[:, None], np.round(np.clip(np.stack([OM ** (1 / 2.2), L[:, 0], L[:, 1]], 1), 0, 1) * 255)], 1).astype(np.uint8)), i=b64(inv[T].astype(np.uint16 if n < 65536 else np.uint32)), luci=[round(float(x), 2) for q in c.luci for x in q])
    if suolo: bpy.data.objects.remove(suolo)
    dice(c.nome, n, 'punti', len(T) // 3, 'triangoli', len(c.luci), 'lampadine', round(time.time() - t0), 's'); return d
FATTI = {}
for f in (insegna, cassa, rullante, tom_a, tom_b, tom_c, caldaia, sostegno, mazzuolo, piatto, regge, asta_a, asta_b, asta_c, bacchetta):
    if SOLO and f.__name__ not in SOLO: continue
    f(); c = COSE[f.__name__]; o = monta(c); FATTI[c.nome] = scrivi(c, o, c.nome not in ('mazzuolo', 'piatto', 'bacchetta')); o.name = 'fatto_' + c.nome
FATTI['mate'] = [[*[int(MATE[k][0][i:i + 2], 16) for i in (1, 3, 5)], MATE[k][3], round(MATE[k][1] * 255), round(MATE[k][2] * 255)] for k in NOMI]; json.dump(FATTI, open(os.path.join(OUT, 'batteria.json'), 'w'), separators=(',', ':')); dice('scritto', os.path.getsize(os.path.join(OUT, 'batteria.json')) // 1024, 'KB', round(time.time() - t0), 's')
