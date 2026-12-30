# The sheep that looks over the rim of the nest at the lighthouse: up on its hind legs, the front hooves on the rope, a sailor's cap on its curls. The head is a piece of its own, so
# that it can turn towards the chicks. Metres of the nest: z = towards who looks (0 = the rim), y = up from the ground.
#   python3 affacciata.py <out.js> [preview.png]
import sys, os, base64, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from argilla import Campo, smin, ss, gaussian_filter, guarda
nor = lambda a: np.asarray(a, float) / (np.linalg.norm(a) + 1e-12)
LANA, MUSO, NASO, ROSA, PALP, BUIO, UNGHIA = [np.array(c) for c in ((.86, .79, .67), (.70, .55, .40), (.52, .245, .205), (.74, .38, .31), (.50, .36, .25), (.018, .012, .010), (.050, .036, .030))]
class Pezzo: # what a piece is made of: points, normals, colours (the last one: how much it is wool), faces
    def __init__(s): s.P, s.N, s.C, s.F, s.n = [], [], [], [], 0
    def metti(s, P, N, C, F): s.P.append(np.asarray(P, float)); s.N.append(np.asarray(N, float)); s.C.append(np.asarray(C, float)); s.F.append(np.asarray(F, int) + s.n); s.n += len(P)
    def tutto(s): return [np.concatenate(q) for q in (s.P, s.N, s.C, s.F)]
def griglia(nu, nv): i = np.arange(nu)[None] + np.arange(nv)[:, None] * (nu + 1); return np.concatenate([np.stack([i, i + 1, i + nu + 1], 2).reshape(-1, 3), np.stack([i + 1, i + nu + 2, i + nu + 1], 2).reshape(-1, 3)])
def telaio(d, su=(0, 1, 0)): z = nor(d); x = nor(np.cross(su, z)); return np.stack([x, np.cross(z, x), z], 1)
def giro(pz, c, d, righe, m, col, su=(0, 1, 0), el=0.): # turned round the direction d: rows of [angle from d (degrees), radius, colour]
    R = telaio(d, su); P, N, C = [], [], []
    for a, r, q in righe:
        for j in range(m + 1): b = 2 * np.pi * j / m; e = np.array([np.sin(np.radians(a)) * np.cos(b), np.sin(np.radians(a)) * np.sin(b), np.cos(np.radians(a))]); P.append(np.array(c) + R @ (e * r)); N.append(R @ e); C.append([*q, el])
    F = griglia(m, len(righe) - 1)[:, ::-1]; pz.metti(P, N, C, F)
def tubo(pz, L, r, col, lati=5, lana=0.): # a thin tube along the points L
    L = np.asarray(L, float); T = np.gradient(L, axis=0); P, N, C = [], [], []; u = nor(np.cross(nor(T[0]), (0.2, 1, .1)))
    for i, p in enumerate(L): t = nor(T[i]); u = nor(u - t * (u @ t)); w = np.cross(t, u); k = r(i / (len(L) - 1)) if callable(r) else r; [(P.append(p + (u * np.cos(b) + w * np.sin(b)) * k), N.append(u * np.cos(b) + w * np.sin(b)), C.append([*col, lana])) for b in 2 * np.pi * np.arange(lati + 1) / lati]
    pz.metti(P, N, C, griglia(lati, len(L) - 1))
def tornito(pz, R, o, L, m, el=0.): # a turned shape about the y of R (3x3), at o: L = [radius, height, colour]
    L_ = np.array([[a, b] for a, b, _ in L]); d = np.gradient(L_, axis=0); P, N, C = [], [], []
    for i, (r, h, q) in enumerate(L):
        n = nor([d[i, 1], -d[i, 0]])
        for j in range(m + 1): b = 2 * np.pi * j / m; P.append(o + R @ np.array([r * np.sin(b), h, r * np.cos(b)])); N.append(R @ np.array([n[0] * np.sin(b), n[1], n[0] * np.cos(b)])); C.append([*q, el])
    pz.metti(P, N, C, griglia(m, len(L) - 1))

# ---------- the head, looking straight ahead (z), its middle in (0, 0, 0) ----------
H = Campo(.0145, (-.92, -.56, -.62), (.92, .80, .92))
viso = smin(H.ell((0, 0, 0), (.325, .345, .390)), H.cap((0, -.045, .14), (0, -.165, .50), .270, .205), .12) # skull and muzzle
viso = smin(viso, H.ell((.195, -.150, .235), (.155, .140, .170)), .08); viso = smin(viso, H.ell((0, -.300, .500), (.135, .085, .135)), .05); viso = smin(viso, H.ell((.165, .135, .275), (.125, .062, .085), rz=.22), .07) # cheeks, chin, brows
viso = smin(viso, H.ell((.075, -.150, .640), (.105, .085, .075)), .05); viso = smin(viso, H.ell((0, .035, .440), (.105, .100, .170)), .09) # the lips under the nose, the bridge of the nose
for s_ in (1,): viso = np.maximum(viso, -(np.sqrt((H.AX - .176)**2 + (H.Y - .050)**2 + (H.Z - .384)**2) - .104)) # where the eyes sit
or_ = H.ell((.545, .005, -.050), (.270, .070, .135), rz=-.20); or_ = np.maximum(or_, -H.ell((.560, .015, .030), (.215, .045, .085), rz=-.20)); viso = smin(viso, or_, .045)
ciuf = H.ell((0, .340, -.030), (.250, .130, .250)); ciuf = H.riccioli(ciuf, (0, .340, -.030), (.262, .150, .262), 46, .070, .102, 8, .028); nuca = H.ell((0, -.02, -.30), (.330, .350, .220)); nuca = H.riccioli(nuca, (0, -.02, -.30), (.345, .365, .235), 64, .070, .100, 4, .028)
T = Pezzo(); vis = gaussian_filter(viso, .6); v, f, N, ao = H.maglia(vis, 1500); camp = H.campo
x, y, z = v.T; ax = np.abs(x); c = np.tile(MUSO, (len(v), 1)); q = lambda w, col: c.__setitem__(slice(None), c + (np.array(col) - c) * w[:, None])
q(ss(.36, .60, z) * ss(.06, -.10, y) * .85, (.80, .60, .47)); q(ss(.34, .40, ax) * ss(.02, .30, N[:, 2]) * ss(.12, .02, y - .01), ROSA); q(np.exp(-(((ax - .27) / .075)**2 + ((y + .115) / .070)**2)) * ss(.0, .4, N[:, 2]) * .55, (.86, .36, .27)); q(ss(.02, .20, y) * ss(.30, .12, ax) * .35, (.80, .66, .50)) # paler muzzle, pink inside the ears, a blush, the forehead
c *= (.52 + .56 * ao)[:, None]; T.metti(v, N, np.c_[c, np.zeros(len(c))], f)
la = gaussian_filter(np.minimum(ciuf, nuca), .5); v, f, N, ao = H.maglia(la, 950); T.metti(v, N, np.c_[LANA * (.42 + .66 * ao)[:, None], np.ones(len(v))], f)
def sul(p, giu=(0, 0, 1), dentro=.0): # the point of the face in front of p
    p = np.array(p, float)
    for _ in range(14): p = p - np.array(giu) * float(camp(vis, p[None])[0]) * .8
    return p - np.array(giu) * dentro
for s_ in (-1, 1): # eyes: big, dark, with a warm iris, the light in them, and sleepy lids with their dark edge
    ce, g = np.array([.176 * s_, .050, .376]), nor((.20 * s_, -.04, 1.)); ir, ir2 = np.array([.155, .062, .018]), np.array([.30, .135, .040]); r = .108
    giro(T, ce, g, [(0, r, BUIO), (24, r, BUIO), (36, r, BUIO), (38, r, ir), (48, r, ir2), (56, r, ir), (60, r, BUIO), (64, r, (.66, .60, .54)), (84, r, (.52, .44, .38)), (112, r * .97, (.40, .28, .20))], 16, None)
    for a, b, k in ((-.30, .36, .027), (.30, -.36, .013)): d = nor(telaio(g) @ np.array([a, b, 1.])); giro(T, ce + d * (r - .004), d, [(0, k * .5, (1.6, 1.55, 1.45)), (60, k, (1.6, 1.55, 1.45)), (90, k, (1.6, 1.55, 1.45))], 7, None)
    su = nor((.14 * s_, 1., -.86)); giro(T, ce, su, [(0, r * 1.05, MUSO), (40, r * 1.07, MUSO * .96), (58, r * 1.09, PALP * 1.2), (65, r * 1.11, PALP), (68, r * 1.13, BUIO), (71, r * 1.03, BUIO)], 16, None, su=(0, 0, 1))
    gi = nor((.05 * s_, -1., -.46)); giro(T, ce, gi, [(20, r * 1.02, MUSO), (48, r * 1.04, MUSO * .95), (56, r * 1.05, PALP * 1.1), (60, r * 1.02, PALP * .7)], 14, None, su=(0, 0, 1))
    # the nostril, and half a smile that goes up on the cheek
    tubo(T, [sul((s_ * a, b, .9), dentro=-.002) for a, b in ((.030, -.128), (.046, -.110), (.066, -.104), (.080, -.116))], lambda t: .006 + .011 * np.sin(np.pi * min(1, t * 1.1))**.8, BUIO * 2.2, 5)
    tubo(T, [sul((s_ * a, b, .9), dentro=-.004) for a, b in ((0, -.205), (.030, -.224), (.062, -.235), (.100, -.236), (.135, -.224), (.165, -.202), (.190, -.172), (.208, -.138), (.216, -.108))], lambda t: .0095 * (1 - .5 * t), (.10, .045, .035), 4)
n0 = sul((0, -.095, .95)); tornito(T, telaio((0, -1, .15), (0, 0, 1)) @ np.array([[1, 0, 0], [0, .0, 1], [0, 1, 0]]) if 0 else np.stack([(1.30, 0, 0), nor((0, .10, 1)), nor((0, 1, -.10))], 1), n0 - np.array([0, 0, .022]), [(.074, .000, NASO), (.070, .016, NASO), (.045, .030, NASO * 1.15), (0, .034, NASO * 1.25)], 12)
tubo(T, [sul((0, b, .95), dentro=.001) for b in (-.135, -.165, -.205)], .0075, (.10, .045, .035), 4) # from the nose to the mouth
# the cap of a sailor: white, a blue band with two ribbons behind, a red pompon; a little askew
an = np.radians(-13); R = np.array([[np.cos(an), -np.sin(an), 0], [np.sin(an), np.cos(an), 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, np.cos(.10), np.sin(.10)], [0, -np.sin(.10), np.cos(.10)]]); o = np.array([.035, .486, -.030]); BL, BI, RO = np.array((.022, .055, .165)), np.array((.88, .87, .83)), np.array((.62, .035, .030))
tornito(T, R, o, [(.246, -.055, BL), (.262, -.045, BL), (.266, .060, BL), (.262, .066, BL)], 20); tornito(T, R, o, [(.250, .064, BI * .8), (.300, .092, BI), (.335, .140, BI), (.325, .180, BI), (.250, .205, BI), (.120, .214, BI), (0, .215, BI)], 20); tornito(T, R, o, [(.2675, -.002, BI), (.2690, .008, BI), (.2675, .018, BI)], 20)
giro(T, o + R @ np.array([0, .245, 0]), R @ np.array([0, 1., 0]), [(a, .072 * (1 + .05 * (i % 2)), RO * (.7 + .4 * np.cos(np.radians(a) / 2))) for i, a in enumerate((0, 35, 65, 95, 130, 165))], 10, None, su=(0, 0, 1), el=.8)
for s_ in (-1, 1): L = [o + R @ np.array(p) for p in ((s_ * .02, 0, -.262), (s_ * .07, -.06, -.335), (s_ * .10, -.20, -.40), (s_ * .16, -.33, -.415))]; W = np.array([.034, 0, 0]); P = [q_ + e * W for q_ in L for e in (-1, 1)]; T.metti(P, [(0, .3, -1)] * 8, [[*BL, 0]] * 8, [t for i in range(3) for t in ((2 * i, 2 * i + 1, 2 * i + 2), (2 * i + 1, 2 * i + 3, 2 * i + 2))])
# ---------- the body: upright behind the nest, leaning on it ----------
B = Campo(.034, (-1.35, -.06, -2.55), (1.35, 3.75, .30)); lana = smin(B.ell((0, 1.62, -1.32), (.70, 1.02, .66), rx=-.16), B.ell((0, 2.50, -.92), (.53, .58, .46)), .22); lana = B.riccioli(lana, (0, 1.62, -1.34), (.74, 1.06, .69), 150, .155, .215, 3, .055); lana = B.riccioli(lana, (0, 2.55, -.92), (.56, .66, .50), 84, .135, .185, 5, .050); coda = B.riccioli(B.ell((0, .95, -2.02), (.13, .24, .13)), (0, .95, -2.02), (.15, .26, .15), 18, .075, .105, 9, .04); lana = smin(lana, coda, .06)
avanti = smin(B.cap((.38, 2.30, -.72), (.43, 2.72, -.30), .185, .125), B.cap((.43, 2.72, -.30), (.42, 2.665, .035), .118, .098), .05); dietro = smin(B.cap((.40, .95, -1.35), (.42, .48, -1.62), .200, .125), B.cap((.42, .48, -1.62), (.42, .06, -1.50), .110, .095), .05); zam = np.maximum(np.minimum(avanti, dietro), -B.Y)
C_ = Pezzo(); d = gaussian_filter(np.minimum(lana, zam), .5); v, f, N, ao = B.maglia(d, 1700); L = B.campo(lana, v) < B.campo(zam, v) + .01; c = np.where(L[:, None], LANA * (.40 + .68 * ao)[:, None], MUSO * (.50 + .55 * ao)[:, None]); c[~L & (v[:, 2] > -.045) & (v[:, 1] > 2)] = UNGHIA; c[~L & (v[:, 1] < .13)] = UNGHIA; c[L] += (np.array([.40, .32, .22]) - c[L]) * (ss(1.1, .4, v[L, 1]) * .45)[:, None]
C_.metti(v, N, np.c_[c, L.astype(float)], f)

def scrivi(P, N, C, F, K): b64 = lambda q: base64.b64encode(q.tobytes()).decode(); c = np.concatenate([np.clip(C[:, :3], 0, 1)**(1 / 2.2), C[:, 3:4]], 1); return '{p:"%s",n:"%s",c:"%s",i:"%s",k:%d}' % (b64(np.round(P * K).astype('<i2')), b64(np.round(np.c_[N, np.zeros(len(N))] * 127).astype('i1')), b64(np.round(c * 255).astype('u1')), b64(F.astype('<u2')), K)
te, co = T.tutto(), C_.tutto(); open(sys.argv[1], 'w').write('// the sheep that looks over the rim of the nest at the lighthouse: made by art/blender/faro/affacciata.py. Head (its middle in 0) and body; colours: the last one is how much it is wool\nexport const testa = %s;\nexport const corpo = %s;\n' % (scrivi(*te, 30000), scrivi(*co, 8000))); print('head', len(te[3]), len(te[0]), 'body', len(co[3]), len(co[0]), os.path.getsize(sys.argv[1]) // 1024, 'KB')
if len(sys.argv) > 2:
    o = Image.new('RGB', (1560, 560)); o.paste(guarda(*te, 520, 560, 480, 0., .10, (0, .08, 0)), (0, 0)); o.paste(guarda(*te, 520, 560, 400, .75, .15, (0, .05, .1)), (520, 0)); pi = np.radians(20); Rx = np.array([[1, 0, 0], [0, np.cos(pi), -np.sin(pi)], [0, np.sin(pi), np.cos(pi)]]); P = np.concatenate([te[0] @ Rx.T + (0, 3.42, -.34), co[0]]); N = np.concatenate([te[1] @ Rx.T, co[1]]); C = np.concatenate([te[2], co[2]]); F = np.concatenate([te[3], co[3] + len(te[0])]); o.paste(guarda(P, N, C, F, 520, 560, 120, .45, .12, (0, 2.0, -.8)), (1040, 0)); o.save(sys.argv[2])
