# The pigeon that directs the traffic at the nest of the city: grey-blue plumage, the neck that shines green and violet, the white helmet and the white cross-belt of the Italian
# traffic wardens, a golden whistle in the beak. Three pieces: the body with the folded left wing, the head (it turns), the right wing with its white glove (it goes up with the paddle).
# Its own metres: y = up from the feet, z = towards who looks, x = to the right of who looks. For every point also where it lies in the pattern of the feathers (across, along).
#   python3 piccione.py <out.js> [preview.png]
FINE = .42 # how fine it is made: 1 = to stand beside the mother, as big as she is; now it is small, on a roof of the city of twigs
import sys, os, base64, numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'faro'))
from argilla import Campo, smin, ss, gaussian_filter, guarda
nor = lambda a: np.asarray(a, float) / (np.linalg.norm(a) + 1e-12); A = np.array
GRIGIO, CHIARO, TESTA, PETTO, NERO, CERA, BECCO, BUIO, ZAMPA, BIANCO, BLU, ORO, PALP = [A(c) for c in ((.215, .245, .315), (.400, .435, .500), (.120, .145, .200), (.245, .205, .285), (.030, .032, .042), (.80, .77, .74), (.115, .095, .105), (.014, .011, .012), (.66, .175, .135), (.86, .85, .83), (.020, .050, .165), (.80, .47, .10), (.40, .40, .43))]
class Pezzo: # points, normals, colours, how much they are feathers, how much they change colour with the light, place in the pattern, faces
    def __init__(s): s.P, s.N, s.C, s.U, s.F, s.n = [], [], [], [], [], 0
    def metti(s, P, N, C, F, L=0., I=0., U=None):
        P = np.asarray(P, float); n = len(P); f = lambda q: np.broadcast_to(np.asarray(q, float), (n,)); s.P.append(P); s.N.append(np.asarray(N, float)); s.C.append(np.c_[np.asarray(C, float), f(L), f(I)]); s.U.append(np.zeros((n, 2)) if U is None else U); s.F.append(np.asarray(F, int) + s.n); s.n += n
    def tutto(s): return [np.concatenate(q) for q in (s.P, s.N, s.C, s.U, s.F)]
def griglia(nu, nv): i = np.arange(nu)[None] + np.arange(nv)[:, None] * (nu + 1); return np.concatenate([np.stack([i, i + 1, i + nu + 1], 2).reshape(-1, 3), np.stack([i + 1, i + nu + 2, i + nu + 1], 2).reshape(-1, 3)])
def telaio(d, su=(0, 1, 0)): z = nor(d); x = nor(np.cross(su, z)); return np.stack([x, np.cross(z, x), z], 1)
def giro(pz, c, d, righe, m, su=(0, 1, 0)): # turned round the direction d: rows of [angle from d (degrees), radius, colour]
    m = max(7, round(m * FINE ** .55)); R = telaio(d, su); P, N, C = [], [], []
    for a, r, q in righe:
        for j in range(m + 1): b = 2 * np.pi * j / m; e = A([np.sin(np.radians(a)) * np.cos(b), np.sin(np.radians(a)) * np.sin(b), np.cos(np.radians(a))]); P.append(A(c) + R @ (e * r)); N.append(R @ e); C.append(q)
    pz.metti(P, N, C, griglia(m, len(righe) - 1)[:, ::-1])
def tubo(pz, L, r, col, lati=6): # a thin tube along the points L; its ends are closed
    L = np.asarray(L, float); T = np.gradient(L, axis=0); P, N, C = [], [], []; u = nor(np.cross(nor(T[0]), (0.2, 1, .1))); n = len(L)
    for i, p in enumerate(L):
        t = nor(T[i]); u = nor(u - t * (u @ t)); w = np.cross(t, u); k = r(i / (n - 1)) if callable(r) else r; q = col(i / (n - 1)) if callable(col) else col
        for b in 2 * np.pi * np.arange(lati + 1) / lati: P.append(p + (u * np.cos(b) + w * np.sin(b)) * k); N.append(u * np.cos(b) + w * np.sin(b)); C.append(q)
    pz.metti(P, N, C, griglia(lati, n - 1))
def tornito(pz, R, o, L, m, sc=(1, 1, 1)): # a turned shape about the y of R (3x3), at o: L = [radius, height, colour]
    m = max(7, round(m * FINE ** .55)); L_ = A([[a, b] for a, b, _ in L]); d = np.gradient(L_, axis=0); P, N, C = [], [], []; sc = A(sc, float)
    for i, (r, h, q) in enumerate(L):
        n = nor([d[i, 1], -d[i, 0]])
        for j in range(m + 1): b = 2 * np.pi * j / m; P.append(o + R @ (sc * A([r * np.sin(b), h, r * np.cos(b)]))); N.append(R @ nor(A([n[0] * np.sin(b), n[1], n[0] * np.cos(b)]) / sc)); C.append(q)
    pz.metti(P, N, C, griglia(m, len(L) - 1))
def cuci(U, F, P, N, C, giro_): # the pattern goes all round: where it begins again (behind) the points are doubled, or a face would hold the whole of it
    U = U.copy(); F = F.copy(); q = U[F][:, :, 0]; male = np.where(q.max(1) - q.min(1) > giro_ / 2)[0]; nuovi = {}
    ex = []
    for f in male:
        for j in range(3):
            v = F[f, j]
            if U[v, 0] < 0:
                if v not in nuovi: nuovi[v] = len(P) + len(ex); ex.append(v)
                F[f, j] = nuovi[v]
    if ex: e = A(ex); V = U[e].copy(); V[:, 0] += giro_; U = np.r_[U, V]; P, N, C = np.r_[P, P[e]], np.r_[N, N[e]], np.r_[C, C[e]]
    return U, F, P, N, C
tinge = lambda c, w, col: c + (np.asarray(col) - c) * np.asarray(w)[:, None]

# ---------- the head, looking straight ahead; the point round which it turns is (0, 0, 0), in the middle of the skull ----------
H = Campo(.0135, (-.50, -.62, -.50), (.50, .50, .72))
cranio = smin(H.ell((0, .035, -.005), (.335, .330, .345)), H.ell((.135, -.085, .135), (.175, .170, .175)), .10); cranio = smin(cranio, H.ell((0, -.02, .23), (.155, .150, .130)), .08); cranio = smin(cranio, H.ell((.150, .150, .220), (.110, .050, .080), rz=.20), .06) # skull, cheeks, where the beak begins, brows
collo = H.cap((0, -.16, -.03), (0, -.56, -.05), .285, .325); cranio = smin(cranio, collo, .13)
OCC, RO = A([.172, .040, .262]), .112
cranio = np.maximum(cranio, -(np.sqrt((H.AX - OCC[0])**2 + (H.Y - OCC[1])**2 + (H.Z - OCC[2])**2) - (RO - .004)))
bec = smin(H.cap((0, -.070, .300), (0, -.105, .500), .082, .050), H.cap((0, -.105, .500), (0, -.165, .565), .050, .022), .03); sotto = H.cap((0, -.140, .290), (0, -.170, .490), .058, .026); cer = H.ell((.040, -.010, .385), (.052, .044, .066), rx=.30)
T = Pezzo(); d = gaussian_filter(cranio, .6); v, f, N, ao = H.maglia(d, int(1500 * FINE)); camp = H.campo; x, y, z = v.T; ax = np.abs(x)
c = np.tile(TESTA, (len(v), 1)); c = tinge(c, ss(-.02, .16, y) * ss(.05, .25, z) * .55, (.200, .225, .290)); c = tinge(c, np.exp(-(((ax - .235) / .075)**2 + ((y + .105) / .062)**2)) * ss(0, .4, N[:, 2]) * .50, (.52, .20, .22)); c = tinge(c, ss(-.17, -.34, y), (.085, .135, .135)); c *= ((.50 + .58 * ao) * (1 - .38 * ss(.06, .17, y)))[:, None]
u = np.c_[np.arctan2(x, z + .02) * 9.5, -(y - .55 * z) * 27.]; irid = ss(-.12, -.30, y); u, f, v, N, c = cuci(u, f, v, N, np.c_[c, irid], 2 * np.pi * 9.5); T.metti(v, N, c[:, :3], f, 1., c[:, 3], u)
def sul(p, giu=(0, 0, 1), dentro=.0, F=None, k=None): # the point of the shape in front of p
    p = A(p, float); g = nor(giu)
    for _ in range(18): p = p - g * float((k or camp)(d if F is None else F, p[None])[0]) * .8
    return p - g * dentro
b_ = gaussian_filter(smin(bec, sotto, .010), .5); vb, fb, Nb, ab = H.maglia(b_, int(300 * FINE)); c = np.tile(BECCO, (len(vb), 1)); c = tinge(c, ss(.40, .54, vb[:, 2]) * .6, (.24, .20, .20)); lin = np.abs(vb[:, 1] + .128 + .18 * (vb[:, 2] - .30)) < .012; c[lin & (vb[:, 2] > .34)] *= .30; c *= (.55 + .5 * ab)[:, None]; T.metti(vb, Nb, c, fb)
ce_ = gaussian_filter(cer, .5); vc, fc, Nc, ac = H.maglia(ce_, int(180 * FINE)); T.metti(vc, Nc, CERA * (.55 + .5 * ac)[:, None], fc)
for s_ in (-1, 1): # the eyes: big, an orange ring, the light in them; lids that give it the air of who has an important job
    ce, g = A([OCC[0] * s_, OCC[1], OCC[2]]), nor((.20 * s_, -.02, 1.)); ir, ir2, r = A([.52, .070, .012]), A([.98, .34, .040]), RO
    giro(T, ce, g, [(0, r, BUIO), (24, r, BUIO), (40, r, BUIO), (42, r, ir), (49, r, ir2), (55, r, ir), (58, r, BUIO), (62, r, (.72, .66, .62)), (84, r, (.55, .49, .46)), (112, r * .97, (.36, .30, .28))], 20)
    for a, b, k in ((-.30, .36, .028), (.30, -.36, .013)): e = nor(telaio(g) @ A([a, b, 1.])); giro(T, ce + e * (r - .004), e, [(0, k * .5, (1.6, 1.55, 1.45)), (60, k, (1.6, 1.55, 1.45)), (90, k, (1.6, 1.55, 1.45))], 7)
    su = nor((-.16 * s_, 1., -.52)); giro(T, ce, su, [(0, r * 1.05, TESTA), (36, r * 1.08, TESTA * 1.3), (54, r * 1.11, PALP), (62, r * 1.13, PALP * 1.25), (66, r * 1.14, BUIO), (69, r * 1.03, BUIO)], 20, su=(0, 0, 1))
    gi = nor((.10 * s_, -1., -.52)); giro(T, ce, gi, [(18, r * 1.02, TESTA), (46, r * 1.05, PALP * .9), (55, r * 1.07, PALP * 1.2), (59, r * 1.02, PALP * .6)], 16, su=(0, 0, 1))
# the whistle, held in the beak, and its red cord
o = A([.040, -.222, .575]); asse = nor((.50, .10, .86)); su_ = nor(A([-.30, 1., -.10]) - asse * (A([-.30, 1., -.10]) @ asse)); Q = np.stack([np.cross(asse, su_), asse, su_], 1) # (its axis looks almost towards us; su_: where the mouthpiece goes)
tornito(T, Q, o, [(0, -.046, ORO), (.056, -.046, ORO), (.070, -.036, ORO), (.070, .036, ORO), (.056, .046, ORO), (.044, .047, ORO * .45), (.036, .040, ORO * .45), (0, .040, ORO * .8)], 16); L = [o + Q @ A([.044, 0, .02]), o + Q @ A([.050, 0, .080]), o + Q @ A([.046, 0, .135])]; tubo(T, L, .030, ORO, 6)
# the white helmet: a tall crown, a brim that goes down in front, the blue band with a golden thread, the badge with the egg, the strap
R = np.array([[1, 0, 0], [0, np.cos(.13), np.sin(.13)], [0, -np.sin(.13), np.cos(.13)]]) @ np.array([[np.cos(.07), np.sin(.07), 0], [-np.sin(.07), np.cos(.07), 0], [0, 0, 1]]); o = A([0, .170, -.035]); sc = (.98, 1., 1.10); B_ = BIANCO
tornito(T, R, o, [(.330, -.020, B_ * .5), (.440, -.050, B_ * .75), (.462, -.040, B_), (.440, -.012, B_), (.385, .020, B_), (.368, .034, B_)], 26, sc)
tornito(T, R, o, [(.3715, .026, ORO), (.3735, .034, ORO), (.3715, .042, BLU), (.3735, .046, BLU), (.3700, .096, BLU), (.3705, .100, ORO), (.3700, .110, ORO), (.3640, .114, B_)], 26, sc)
tornito(T, R, o, [(.3640, .112, B_ * .9), (.3560, .170, B_), (.3260, .250, B_), (.2650, .322, B_), (.1700, .368, B_), (.0600, .388, B_), (.0560, .392, B_ * .7), (.0560, .410, B_), (.0360, .430, B_), (0, .436, B_)], 26, sc)
p0 = o + R @ (A(sc) * A([0, .205, .352])); n0 = R @ nor((0, .42, 1.)); E = np.stack([R[:, 0], nor(np.cross(n0, R[:, 0])), n0], 1); K_ = 18
for r_, h_, q_ in ((1., .010, ORO), (.70, .020, A([.90, .88, .84]))): m = np.linspace(0, 2 * np.pi, K_ + 1); P = [p0 + E @ A([np.cos(t) * .050 * r_, np.sin(t) * .068 * r_ * (1 + .10 * np.sin(t)), h_]) for t in m] + [p0 + E @ A([0, 0, h_ + .014])]; NN = [nor(E @ A([np.cos(t) * .7, np.sin(t) * .7, .7])) for t in m] + [n0]; T.metti(P, NN, [q_] * len(P), [[i, i + 1, K_ + 1] for i in range(K_)])
st = []
for a in np.linspace(-1.85, 1.85, 15): # (from under the brim, over the cheeks, to under the beak)
    g = nor((np.sin(a), -.60 * np.cos(a), .75 * np.cos(a))); p_ = g * .85
    for _ in range(40): p_ = p_ - g * float(camp(d, p_[None])[0]) * .7
    st.append(p_ + g * .006)
W = A([0, .015, .012]); P = [q_ + e * W for q_ in st for e in (-1, 1)]; NN = [nor((q_[0], q_[1] + .05, q_[2] * .4)) for q_ in st for e in (0, 1)]; T.metti(P, NN, [BUIO * 2.2] * len(P), [t for i in range(14) for t in ((2 * i, 2 * i + 1, 2 * i + 2), (2 * i + 1, 2 * i + 3, 2 * i + 2))])

# ---------- the body ----------
COLLO = A([0, 1.985, .075]); SPALLA = A([-.405, 1.310, .020])
B = Campo(.0185, (-.80, -.06, -1.42), (.80, 1.92, .72)); corpo = smin(B.ell((0, .86, -.10), (.500, .620, .500), rx=-.22), B.ell((0, 1.06, .115), (.470, .470, .410)), .16); corpo = smin(corpo, B.cap((0, 1.34, .060), (0, 1.76, .040), .385, .315), .16); corpo = smin(corpo, B.ell((.205, .36, -.02), (.165, .215, .175)), .09)
coda = B.ell((0, .40, -.82), (.235, .080, .50), rx=-.34); corpo = smin(corpo, coda, .13); sin_ = lambda q: np.where(B.X > -.02, q, 9.)
ala = smin(B.ell((.440, .980, -.135), (.120, .500, .360), rx=-.32), B.cap((.420, .66, -.46), (.300, .40, -1.02), .115, .040), .10); ala = sin_(ala); spal = B.ell((.36, 1.26, .0), (.150, .200, .200)); corpo = smin(corpo, spal, .08); tot = smin(corpo, ala, .022)
zam = B.cap((.205, .30, .0), (.215, .055, .035), .052, .044)
for dx, dz, l in ((.0, 1., .20), (.75, .85, .155), (-.75, .85, .155), (.0, -1., .13)): e = nor((dx, 0, dz)); zam = smin(zam, B.cap((.215, .042, .035), (.215 + e[0] * l, .030, .035 + e[2] * l), .040, .024), .02)
zam = np.maximum(zam, -B.Y); C_ = Pezzo(); D = gaussian_filter(np.minimum(tot, zam), .5); v, f, N, ao = B.maglia(D, int(2700 * FINE)); q = B.campo; w = q(ala, v) < q(corpo, v) + .010; pi_ = q(zam, v) < q(tot, v) - .002; x, y, z = v.T
c = np.tile(GRIGIO, (len(v), 1)); c = tinge(c, ss(.70, 1.05, y) * ss(-.15, .20, z) * .85, PETTO); c = tinge(c, ss(1.30, 1.55, y), (.085, .135, .135)); c = tinge(c, ss(-.70, -1.0, z) * .8, NERO * 1.6); irid = ss(1.22, 1.44, y) * (~w)
al = (1.46 - y) * .80 - (z + .10) * .60; an = z * .80 + (1.0 - y) * .60 # along the folded wing (towards the tail) and across it
c[w] = CHIARO; c = tinge(c, ss(.98, 1.14, al) * w * .85, NERO * 1.8); c *= (.42 + .66 * ao)[:, None]; c[pi_] = ZAMPA * (.5 + .55 * ao)[pi_, None]
u = np.c_[np.arctan2(x, z + .10) * 6.2, -y * 13.5]; u[w] = np.c_[an * 13. + 60., al * 10.5][w]; G = 2 * np.pi * 6.2; F1 = f[~w[f].any(1)]; F2 = f[w[f].any(1)] # (the wing has its own pattern: the points on its border are doubled)
u1, F1, v1, N1, c1 = cuci(u, F1, v, N, np.c_[c, irid, ~pi_], G); C_.metti(v1, N1, c1[:, :3], F1, c1[:, 4], c1[:, 3], u1)
usati = np.unique(F2); m = np.full(len(v), -1); m[usati] = np.arange(len(usati)); uw = np.c_[an * 13. + 60., al * 10.5]; C_.metti(v[usati], N[usati], c[usati], m[F2], 1., 0., uw[usati])
def intorno(a, y0, su=.0, fuori=.012): # the point of the body in the direction a (from the front towards the right), y0 high
    g = A([np.sin(a), 0, np.cos(a)]); p = A([0, y0 + su, -.02]) + g * .95
    for _ in range(40): p = p - g * float(q(corpo, p[None])[0]) * .7
    return p + g * fuori
AA = np.linspace(-np.pi, np.pi, 27); yb = lambda a: 1.09 + .45 * np.sin(a) + .02 * np.cos(2 * a); P, NN = [], []
for a in AA:
    r1, r2 = intorno(a, yb(a), -.060), intorno(a, yb(a), .060); t = intorno(a + .05, yb(a + .05)) - intorno(a - .05, yb(a - .05)); n = nor(np.cross(t, r2 - r1)); n = n if n @ A([np.sin(a), 0, np.cos(a)]) > 0 else -n
    for p_, e in ((r1 - n * .010, -1), (r1, -.4), (r2, .4), (r2 - n * .010, 1)): P.append(p_); NN.append(nor(n + e * .7 * nor(r2 - r1)))
C_.metti(P, NN, [BIANCO * (.80 if i % 4 in (0, 3) else 1.) for i in range(len(P))], griglia(3, len(AA) - 1))
a = -.10; p0 = intorno(a, yb(a), 0, .020); n0 = nor((np.sin(a), .10, np.cos(a))); X = nor(intorno(a + .06, yb(a + .06)) - intorno(a - .06, yb(a - .06))); Y = np.cross(n0, X)
def piastra(pz, p0, X, Y, n0, w, h, s, col): S_ = [(-w, -h), (w, -h), (w, h), (-w, h)]; P = [p0 + X * i + Y * j for i, j in S_] + [p0 + X * i * .86 + Y * j * .86 + n0 * s for i, j in S_]; NN = [nor(X * i / w * .7 + Y * j / h * .7 + n0 * .7) for i, j in S_] + [nor(X * i / w * .25 + Y * j / h * .25 + n0) for i, j in S_]; pz.metti(P, NN, [col] * 8, [(4, 5, 6), (4, 6, 7)] + [t for i in range(4) for t in ((i, (i + 1) % 4, 4 + (i + 1) % 4), (i, 4 + (i + 1) % 4, 4 + i))])
piastra(C_, p0, X, Y, n0, .060, .082, .020, ORO); piastra(C_, p0 + n0 * .012, X, Y, n0, .032, .050, .016, BIANCO)

# ---------- the right wing: an arm that ends in a white glove. It hangs from (0, 0, 0) along -y; its broad side looks along x ----------
W_ = Campo(.0145, (-.24, -1.24, -.42), (.24, .20, .42)); b = W_.ell((0, -.33, -.02), (.085, .460, .260), rx=.10); b = smin(b, W_.ell((0, -.04, .0), (.115, .150, .165)), .08); b = smin(b, W_.cap((0, -.55, .02), (0, -.82, .055), .092, .068), .07)
for i, (z0, y1, z1) in enumerate(((-.10, -.80, -.24), (-.06, -.90, -.16))): b = smin(b, W_.cap((0, -.48, z0), (0, y1, z1), .070, .034), .035) # the long feathers come out behind
g = W_.ell((0, -.93, .070), (.072, .105, .098)); pol = W_.ell((0, -.825, .055), (.092, .040, .098))
for z0, y1, z1, r in ((.130, -1.045, .150, .036), (.085, -1.085, .090, .037), (.035, -1.075, .030, .036), (-.010, -1.030, -.020, .033)): g = smin(g, W_.cap((.0, -.97, z0), (.030, y1, z1), r, r * .92), .018)
g = smin(g, W_.cap((.030, -.90, .135), (.085, -.985, .110), .036, .032), .02); g = np.where(W_.AX >= 0, g, g); guan = np.minimum(g, pol); D = gaussian_filter(np.minimum(b, guan), .45); v, f, N, ao = W_.maglia(D, int(1700 * FINE)); q = W_.campo; w = q(guan, v) < q(b, v) + .004; x, y, z = v.T
al = -y; c = np.tile(CHIARO, (len(v), 1)); c = tinge(c, ss(.66, .80, al) * ss(.05, -.06, z) * .9, NERO * 1.8); c[w] = BIANCO; c *= (.45 + .62 * ao)[:, None]
M = Pezzo(); M.metti(v, N, c, f, (~w).astype(float), 0., np.c_[z * 13. + 100., (al - .25 * z) * 10.5 + .6])

def scrivi(q, K): P, N, C, U, F = q; G = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); F = np.where(((G * N[F].sum(1)).sum(1) < 0)[:, None], F[:, [0, 2, 1]], F); b64 = lambda a: base64.b64encode(a.tobytes()).decode(); c = np.concatenate([np.clip(C[:, :3], 0, 1)**(1 / 2.2), C[:, 3:4]], 1); return '{p:"%s",n:"%s",c:"%s",u:"%s",i:"%s",k:%d}' % (b64(np.round(P * K).astype('<i2')), b64(np.round(np.c_[N, C[:, 4]] * 127).astype('i1')), b64(np.round(c * 255).astype('u1')), b64(np.round(U * 256).astype('<i2')), b64(F.astype('<u2')), K)
te, co, br = T.tutto(), C_.tutto(), M.tutto(); lista = lambda a: '[' + ', '.join('%.4f' % i for i in a) + ']'
open(sys.argv[1], 'w').write('// the pigeon that directs the traffic at the nest of the city: made by art/blender/citta/piccione.py. Head (it turns round its middle, at COLLO), body, right wing (it hangs from SPALLA). p: points, n: normals and how much\n// the colour changes with the light, c: colours and how much they are feathers, u: place in the pattern of the feathers x 256\nexport const COLLO = %s, SPALLA = %s;\nexport const testa = %s;\nexport const corpo = %s;\nexport const ala = %s;\n' % (lista(COLLO), lista(SPALLA), scrivi(te, 24000), scrivi(co, 15000), scrivi(br, 24000)))
print('head', len(te[4]), len(te[0]), 'body', len(co[4]), len(co[0]), 'wing', len(br[4]), len(br[0]), os.path.getsize(sys.argv[1]) // 1024, 'KB')
if len(sys.argv) > 2:
    def vista(az, el, alza, W, H, sc, ce):
        a = alza; Rz = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]]); t = 1.45 if a else 0; Ry = np.array([[np.cos(t), 0, np.sin(t)], [0, 1, 0], [-np.sin(t), 0, np.cos(t)]]); Q = Rz @ Ry; P, N, C, F, n = [], [], [], [], 0
        for (p, m, c, _, fa), (R, o) in zip((te, co, br), ((np.eye(3), COLLO), (np.eye(3), A([0, 0, 0])), (Q, SPALLA))): P.append(p @ R.T + o); N.append(m @ R.T); C.append(c[:, :4]); F.append(fa + n); n += len(p)
        return guarda(np.concatenate(P), np.concatenate(N), np.concatenate(C), np.concatenate(F), W, H, sc, az, el, ce)
    o = Image.new('RGB', (1620, 640)); o.paste(vista(0, .08, -2.5, 540, 640, 330, (0, 1.75, 0)), (0, 0)); o.paste(vista(-.6, .10, -.12, 540, 640, 230, (0, 1.32, -.15)), (540, 0)); o.paste(vista(.9, .10, -.12, 540, 640, 230, (0, 1.32, -.15)), (1080, 0)); o.save(sys.argv[2])
