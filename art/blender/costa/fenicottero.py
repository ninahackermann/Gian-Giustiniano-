# The flamingos of the lagoon (game/fenicotteri.js), the shapes: a grown one near and far, and the little grey one. Every limb stands in its own frame (the neck unrolled along t, the head from where
# the neck ends, the legs from their joints, the wings from the shoulder): the game bends them. Metres of the real bird.
#   python fenicottero.py <costa_animali.js>      (it also holds the monkeys, art/blender/costa/scimmia.py: only the lines of the flamingos are written again)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'faro')); from argilla import *
K = lambda h: (np.array([h >> 16 & 255, h >> 8 & 255, h & 255]) / 255)**2.2; mix = lambda a, b, t: np.asarray(a) * (1 - np.asarray(t)[:, None]) + np.asarray(b) * np.asarray(t)[:, None]; rn = np.random.default_rng(5)
CORPO, COLLO, TESTA, TIBIA, TARSO, PIEDE, ALA, MANTO = 0, 1, 2, 3, 4, 5, 6, 8; BIANCO = (.945, .055)
class Pezzi: # gathers the parts: positions, normals, colours (the fourth: how much it is plumage), what they are
    def __init__(s): s.P, s.N, s.C, s.E, s.F, s.n = [], [], [], [], [], 0
    def metti(s, P, N, C, F, parte, t=0., uv=None):
        m = len(P); s.P.append(np.asarray(P, float)); s.N.append(np.asarray(N, float)); s.C.append(np.asarray(C, float)); u = np.tile([BIANCO], (m, 1)) if uv is None else np.asarray(uv, float); s.E.append(np.c_[np.full(m, parte), np.broadcast_to(np.asarray(t, float), (m,)) * 255, u * 255]); s.F.append(np.asarray(F) + s.n); s.n += m
    def tutto(s): return [np.concatenate(q) for q in (s.P, s.N, s.C, s.E, s.F)]
def tubo(cen, rad, lati, col, asse='t', oval=1.): # rings along t (asse 't': the tube of the neck, unrolled) or down along -y (a bone); col(t) -> colour
    n = len(rad); a = np.arange(lati) / lati * 2 * np.pi; P, N, C, T = [], [], [], []
    for j, (c, r) in enumerate(zip(cen, rad)):
        q = np.stack([np.cos(a), np.sin(a)], 1)
        if asse == 't': P.append(np.c_[q[:, 0] * r * oval, q[:, 1] * r, np.zeros(lati)]); N.append(np.c_[q, np.zeros(lati)])
        else: P.append(np.c_[q[:, 0] * r + c[0], np.full(lati, c[1]), q[:, 1] * r + c[2]]); N.append(np.c_[q[:, 0], np.zeros(lati), q[:, 1]])
        C.append(np.tile([col(j / (n - 1))], (lati, 1))); T.append(np.full(lati, j / (n - 1)))
    i, j = np.meshgrid(np.arange(n - 1), np.arange(lati), indexing='ij'); A, B = i * lati + j, i * lati + (j + 1) % lati; F = np.concatenate([np.stack([A, A + lati, B + lati], 2).reshape(-1, 3), np.stack([A, B + lati, B], 2).reshape(-1, 3)])
    return np.concatenate(P), np.concatenate(N), np.concatenate(C), F, np.concatenate(T)
def gira(F, P, N): # the triangles look outwards
    fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); return F[:, ::-1] if (fn * N[F[:, 0]]).sum() < 0 else F
def scolpita(D, d, facce, col, liscio=.55): v, f, N, ao = D.maglia(gaussian_filter(d, liscio), facce); return v, N, col(v, N, ao), f
ROSA, CHIARO, CORALLO, FONDO = K(0xf7b4a4), K(0xfcd9cd), K(0xee7b67), K(0xe2604f)

def grande(Q, vicino):
    A = Pezzi()
    # ---- body: an egg, breast high, the short tail low ----
    D = Campo(.0095 if vicino else .014, (-.17, .56, -.44), (.17, 1.14, .30)); d = D.ell((0, .885, -.045), (.104, .118, .215), rx=-.30); d = smin(d, D.ell((0, .935, .085), (.082, .098, .098)), .07); d = smin(d, D.ell((0, .990, .150), (.046, .056, .046)), .05)
    d = smin(d, D.ell((0, .800, -.265), (.052, .044, .105), rx=-.45), .05); d = smin(d, D.cap((.046, .800, -.015), (.048, .665, .000), .050, .018), .045) # rump, the feathered thighs
    def col(P, N, ao):
        y, z = P[:, 1], P[:, 2]; c = mix(np.tile([ROSA], (len(P), 1)), CHIARO, ss(.88, .76, y) * .8); c = mix(c, CORALLO, ss(.95, 1.02, y) * ss(.10, -.05, z) * .55); c = mix(c, CORALLO, ss(-.18, -.32, z) * .5); return np.c_[c * (.42 + .58 * ao)[:, None], np.ones(len(P))]
    A.metti(*scolpita(D, d, 560 if vicino else 120, col), CORPO)
    # ---- the folded wings: a shell on each side, under loose plumes that hang over the tail ----
    w = D.ell((.090, .930, -.075), (.034, .096, .205), rz=.16, rx=-.34); w = smin(w, D.ell((.080, .965, .060), (.036, .062, .074)), .05); w = w + .0032 * np.sin(D.Y * 95 + D.Z * 42) * ss(.05, -.10, D.Z)
    def colm(P, N, ao): y, z = P[:, 1], P[:, 2]; c = mix(np.tile([CORALLO], (len(P), 1)), FONDO, ss(.05, -.05, z) * ss(.86, .95, y) * .6); c = mix(c, ROSA, ss(.05, .11, z) * .7); c = mix(c, ROSA, ss(-.14, -.26, z) * .8); return np.c_[c * (.45 + .55 * ao)[:, None], np.ones(len(P))]
    A.metti(*scolpita(D, w, 300 if vicino else 56, colm, .4), MANTO)
    n = 6 if vicino else 2
    for s in (-1, 1):
        for i in range(n):
            q = (i + .5) / n; seg = 3 if vicino else 1; a0 = np.array([.052 + .062 * q, 1.022 - .080 * q, -.02 + .02 * q]); L = .35 - .06 * q; la = .036 if vicino else .075; asse = [a0 + np.array([.030 * np.sin(t * 2.2) * (1 - .3 * q), -.045 * t - (.150 - .02 * q) * t * t, -L * t]) for t in np.linspace(0, 1, seg + 1)]; P, N, U = [], [], []
            for j, p in enumerate(asse):
                t = j / seg; no = np.array([.62 + .3 * q, .78 - .3 * q, -.10 - .25 * t]); no /= np.linalg.norm(no); di = np.array([.0, -.35 - .3 * t, -.9]); la_ = np.cross(no, di); la_ /= np.linalg.norm(la_)
                for e in (-1, 1): P.append((p + la_ * la * e) * [s, 1, 1]); N.append(no * [s, 1, 1]); U.append((.012 + .74 * t, 1 - (((250, 338), (343, 431))[(i + (s > 0)) % 2][(e + 1) // 2]) / 512))
            F = np.concatenate([[[2 * j, 2 * j + 2, 2 * j + 3], [2 * j, 2 * j + 3, 2 * j + 1]] for j in range(seg)]); P, N = np.array(P), np.array(N); A.metti(P, N, np.tile([[1.02, .98, .98, 0]], (len(P), 1)), gira(F, P, N), MANTO, 1., U)
    # ---- the neck, unrolled: x across, y towards the back ----
    t = np.linspace(0, 1, 15 if vicino else 8); r = np.interp(t, (0, .10, .22, .45, .80, .93, 1), (.050, .039, .0290, .0222, .0198, .0212, .0240)); P, N, C, F, T = tubo([(0, 0, 0)] * len(t), r, 8 if vicino else 4, lambda q: (*mix(ROSA[None], CORALLO, [.25 * ss(.0, .25, q) + .25 * ss(.7, 1, q)])[0], 1), 't', .92); A.metti(P, N, C, F, COLLO, T)
    # ---- the head: the thick bill bends half way down, its end is black ----
    D = Campo(.0036 if vicino else .0055, (-.050, -.105, -.045), (.050, .060, .185)); h = smin(D.ell((0, .010, .022), (.0285, .0310, .0430)), D.ell((0, .002, -.004), (.0245, .0250, .0280)), .02); h = smin(h, D.ell((0, .000, .056), (.0205, .0205, .0260)), .018)
    b = smin(D.cap((0, -.002, .062), (0, -.008, .108), .0168, .0165), D.cap((0, -.010, .108), (0, -.058, .134), .0168, .0088), .014); b = smin(b, D.cap((0, -.058, .134), (0, -.070, .134), .0080, .0045), .006); h = smin(h, b, .012)
    def colt(P, N, ao):
        x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; c = mix(np.tile([mix(ROSA[None], CORALLO, [.45])[0]], (len(P), 1)), K(0xfbdccb), ss(.040, .056, z)); c = mix(c, K(0xf6c3ad), ss(.070, .085, z)); c = mix(c, K(0x17110f), ss(.103, .112, z + .16 * (-y - .012))); g = np.exp(-(np.abs(y + .0105 + .25 * np.maximum(0, z - .098)) / .0016)**2) * ss(.066, .074, z) * ss(.112, .100, z); c = mix(c, K(0x7a4038), g * .75)
        c = mix(c, K(0xfae6da), np.exp(-((y - .0125)**2 + (z - .0345)**2) / .00016) * ss(.015, .022, x) * .8); return np.c_[c * (.5 + .5 * ao)[:, None], ss(.066, .052, z)]
    A.metti(*scolpita(D, h, 420 if vicino else 90, colt, .4), TESTA)
    if vicino: occhio(A, (.0232, .0135, .0360), .0088, 5, 8, K(0xf3d983), K(0x0c0808))
    # ---- legs ----
    for s in (-1, 1):
        m, l = (5, 6) if vicino else (2, 3); t = np.linspace(0, 1, m); g = lambda q: (*mix(K(0xf0868a)[None], K(0xd4505c), [ss(.75, 1, q)])[0], 0); P, N, C, F, _ = tubo([(s * .048, -.325 * q, 0) for q in t], np.interp(t, (0, .30, .8, 1), (.0190, .0130, .0108, .0172)), l, g, 'y'); A.metti(P, N, C, gira(F, P, N), TIBIA)
        g = lambda q: (*mix(K(0xd4505c)[None], K(0xec7e84), [ss(.0, .25, q)])[0], 0); P, N, C, F, _ = tubo([(s * .048, -.415 * q, 0) for q in t], np.interp(t, (0, .14, .85, 1), (.0172, .0108, .0098, .0135)), l, g, 'y'); A.metti(P, N, C, gira(F, P, N), TARSO)
        V = [(0, .010, -.018), (0, .010, .012), (-.046, 0, .078), (-.024, 0, .070), (0, .002, .098), (.024, 0, .070), (.046, 0, .078)]; V = np.array(V) + [s * .048, 0, 0]; F = [[0, 2, 1], [1, 2, 3], [1, 3, 4], [1, 4, 5], [1, 5, 6], [0, 1, 6]] if vicino else [[0, 2, 4], [0, 4, 6]]; A.metti(V, np.tile([[0, 1, 0]], (7, 1)), np.tile([[*K(0xd9626b), 0]], (7, 1)), gira(np.array(F), V, np.tile([[0, 1., 0]], (7, 1))), PIEDE)
    # ---- open wings ----
    X, Y = ((-.04, 1.1, 2.3, 3.45, 4.6, 5.7, 6.8, 7.96), (1.06, .2, -.9, -1.8, -2.69)) if vicino else ((-.04, 2.0, 3.45, 5.7, 7.96), (1.06, -.8, -2.69)); arco = lambda y: .014 - .028 * ((y + .7) / 2.)**2
    for s in (-1, 1):
        P = np.array([[s * max(.004, x * .1), arco(y), y * .1] for x in X for y in Y]); N = np.array([[0, 1, .28 * (y + .7) / 2.] for x in X for y in Y]); N /= np.linalg.norm(N, axis=1, keepdims=True); U = np.array([[(x + .04) / 8., 1 - (1.06 - y) * 64 / 512] for x in X for y in Y]); m = len(Y); F = np.concatenate([[[a * m + b, a * m + b + 1, a * m + m + b + 1], [a * m + b, a * m + m + b + 1, a * m + m + b]] for a in range(len(X) - 1) for b in range(m - 1)]); A.metti(P, N, np.tile([[1, 1, 1, 0]], (len(P), 1)), gira(F, P, N), ALA, [abs(p[0]) / .8 for p in P], U)
    Q.append(A.tutto())

def occhio(A, c, r, n, m, iride, nero, luce=True):
    for s in (-1, 1):
        t, ph = np.meshgrid(np.linspace(0, np.pi * .62, n), np.linspace(0, 2 * np.pi, m + 1)[:-1], indexing='ij'); q = np.stack([np.cos(t) * s, np.sin(t) * np.sin(ph), np.sin(t) * np.cos(ph)], 2).reshape(-1, 3); i, j = np.meshgrid(np.arange(n - 1), np.arange(m), indexing='ij'); a, b = i * m + j, i * m + (j + 1) % m; F = np.concatenate([np.stack([a, a + m, b], 2).reshape(-1, 3), np.stack([b, a + m, b + m], 2).reshape(-1, 3)]); P = q * r + [s * c[0], c[1], c[2]]
        C = np.where((t.reshape(-1) < .78)[:, None], nero, iride); A.metti(P, q, np.c_[C, np.zeros(len(P))], gira(F, P, q), TESTA)

def piccolo(Q): # the little one: a ball of grey down on long grey legs
    A = Pezzi(); D = Campo(.0066, (-.20, .20, -.26), (.20, .70, .24)); d = D.ell((0, .460, -.012), (.128, .122, .150), rx=-.18); d = smin(d, D.ell((0, .505, .070), (.092, .092, .082)), .06); d = smin(d, D.ell((0, .565, .098), (.050, .052, .046)), .05); d = smin(d, D.ell((0, .430, -.150), (.060, .050, .060)), .05); d = smin(d, D.cap((.050, .400, -.010), (.050, .315, .000), .050, .026), .04)
    ru = gaussian_filter(rn.normal(0, 1, d.shape), 1.6); ru /= ru.std(); d = d + .0036 * ru; GR, CH, SC = K(0xcdbcae), K(0xf3e8dc), K(0xa08e84)
    def col(P, N, ao): y, z = P[:, 1], P[:, 2]; n = np.interp(rn.normal(0, 1, len(P)), (-2, 2), (.90, 1.12)); c = mix(np.tile([GR], (len(P), 1)), CH, ss(.47, .37, y) * .8); c = mix(c, SC, ss(.52, .58, y) * ss(.06, -.06, z) * .55); c = mix(c, CH, ss(.04, .12, z) * .55); return np.c_[c * n[:, None] * (.42 + .58 * ao)[:, None], np.ones(len(P))]
    A.metti(*scolpita(D, d, 900, col, .45), CORPO)
    D = Campo(.0055, (-.005, -.07, -.13), (.30, .07, .11)); w = smin(D.cap((.0, 0, 0), (.105, .004, -.004), .044, .036), D.cap((.105, .004, -.004), (.195, .0, -.045), .034, .016), .03); w = smin(w, D.ell((.10, -.004, -.050), (.085, .022, .055)), .03); ru = gaussian_filter(rn.normal(0, 1, w.shape), 1.5); w = w + .0030 * ru / ru.std() # the little wing, seen from the shoulder
    v, N, C, f = scolpita(D, w, 260, lambda P, N, ao: np.c_[mix(mix(np.tile([GR], (len(P), 1)), SC, ss(.05, .18, P[:, 0])), CH, ss(-.03, -.09, P[:, 2]) * .4) * (.5 + .5 * ao)[:, None], np.ones(len(P))], .4); v[:, 0] = np.maximum(v[:, 0], .004)
    for s in (-1, 1): A.metti(v * [s, 1, 1], N * [s, 1, 1], C, f if s > 0 else f[:, ::-1], ALA, np.clip(v[:, 0] / .22, 0, 1))
    # the real wings, that open for the first time when it takes off (part 9: the game keeps them closed until then)
    X, Y = (-.04, 1.1, 2.3, 3.45, 4.6, 5.7, 6.8, 7.96), (1.06, .2, -.9, -1.8, -2.69); arco = lambda y: .014 - .028 * ((y + .7) / 2.)**2
    for s in (-1, 1):
        P = np.array([[s * max(.004, x * .1), arco(y), y * .1] for x in X for y in Y]); N = np.array([[0, 1, .28 * (y + .7) / 2.] for x in X for y in Y]); N /= np.linalg.norm(N, axis=1, keepdims=True); U = np.array([[(x + .04) / 8., 1 - (1.06 - y) * 64 / 512] for x in X for y in Y]); m = len(Y); F = np.concatenate([[[a * m + b, a * m + b + 1, a * m + m + b + 1], [a * m + b, a * m + m + b + 1, a * m + m + b]] for a in range(len(X) - 1) for b in range(m - 1)]); A.metti(P, N, np.tile([[1, 1, 1, 0]], (len(P), 1)), gira(F, P, N), 9, [abs(p[0]) / .8 for p in P], U)
    t = np.linspace(0, 1, 9); P, N, C, F, T = tubo([(0, 0, 0)] * 9, np.interp(t, (0, .2, .6, 1), (.056, .046, .041, .043)), 10, lambda q: (*mix(GR[None], CH, [.5 * q])[0], 1), 't'); A.metti(P, N, C, F, COLLO, T)
    D = Campo(.0044, (-.085, -.080, -.075), (.085, .085, .165)); h = smin(D.ell((0, .012, .018), (.064, .062, .066)), D.ell((0, -.006, .045), (.044, .040, .042)), .03); ru = gaussian_filter(rn.normal(0, 1, h.shape), 1.4); h = h + .0022 * ru / ru.std() * ss(.075, .055, D.Z); b = smin(D.cap((0, -.004, .078), (0, -.008, .112), .0190, .0165), D.cap((0, -.008, .112), (0, -.026, .138), .0160, .0085), .012); h = smin(h, b, .012)
    def colt(P, N, ao):
        x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; c = mix(np.tile([GR], (len(P), 1)), CH, ss(.02, .05, z) * .75); c = mix(c, SC, ss(.045, .068, y) * .5); c = mix(c, K(0xf2b9a4), np.exp(-((y + .010)**2 + (z - .046)**2) / .00030) * ss(.020, .036, x) * .55); c = mix(c, K(0x8d7c78), ss(.080, .090, z)); c = mix(c, K(0x2a2224), ss(.112, .122, z - .3 * (y + .01))); g = np.exp(-(np.abs(y + .0150 + .3 * np.maximum(0, z - .108)) / .0018)**2) * ss(.078, .088, z) * ss(.128, .112, z); return np.c_[mix(c, K(0x3a2a28), g * .8) * (.5 + .5 * ao)[:, None], ss(.084, .072, z)]
    A.metti(*scolpita(D, h, 760, colt, .4), TESTA); occhio(A, (.0475, .0190, .0400), .0175, 7, 14, K(0x2c1a12), K(0x060404))
    for s in (-1, 1):
        t = np.linspace(0, 1, 5); g = lambda q: (*mix(K(0x6d6068)[None], K(0x544850), [ss(.7, 1, q)])[0], 0); P, N, C, F, _ = tubo([(s * .050, -.155 * q, 0) for q in t], np.interp(t, (0, .75, 1), (.026, .0190, .0260)), 8, g, 'y'); A.metti(P, N, C, gira(F, P, N), TIBIA); P, N, C, F, _ = tubo([(s * .050, -.185 * q, 0) for q in t], np.interp(t, (0, .2, .8, 1), (.0260, .0180, .0165, .0215)), 8, g, 'y'); A.metti(P, N, C, gira(F, P, N), TARSO)
        V = np.array([(0, .014, -.022), (0, .014, .016), (-.052, 0, .070), (-.028, 0, .064), (0, .003, .088), (.028, 0, .064), (.052, 0, .070)]) + [s * .050, 0, 0]; A.metti(V, np.tile([[0, 1, 0]], (7, 1)), np.tile([[*K(0x5d5058), 0]], (7, 1)), gira(np.array([[0, 2, 1], [1, 2, 3], [1, 3, 4], [1, 4, 5], [1, 5, 6], [0, 1, 6]]), V, np.tile([[0, 1., 0]], (7, 1))), PIEDE)
    Q.append(A.tutto())

if __name__ == '__main__':
    Q = []; grande(Q, True); grande(Q, False); piccolo(Q); f = sys.argv[1]; vecchio = [r for r in open(f).read().split('\n') if r and not r.startswith('// ') and not r.startswith('export const fenicottero')] if os.path.exists(f) else []
    b64 = lambda q: base64.b64encode(q.tobytes()).decode(); out = open(f, 'w'); out.write('// Animals of the coast course: the little acrobat monkey, near and far (art/blender/costa/scimmia.py) and the flamingos, near, far and the little grey one (art/blender/costa/fenicottero.py). Positions in 1/k of their size, normals, colours; e of the flamingos: which limb, how far along it, where on the picture\n'); out.write('\n'.join(vecchio) + '\n' if vecchio else '')
    for n, (P, N, C, E, F) in zip(('fenicottero', 'fenicottero_lontano', 'fenicottero_piccolo'), Q): print(n, len(P), 'vertices', len(F), 'triangles'); out.write('export const %s = {p:"%s",n:"%s",c:"%s",e:"%s",i:"%s",k:18000};\n' % (n, b64(np.round(P * 18000).astype('<i2')), b64(np.round(np.c_[N, np.zeros(len(N))] * 127).astype('i1')), b64((np.c_[np.clip(C[:, :3], 0, 1)**(1 / 2.2), C[:, 3]] * 255 + .5).astype('u1')), b64((np.clip(E, 0, 255) + .5).astype('u1')), b64(F.astype('<u2'))))
    out.close(); print(os.path.getsize(f) // 1024, 'KB')
