# The giant cockatiel of the city: body, folded wings, head, lower beak. Sculpted as distance fields, then made light. z towards the breast, y up; 1 = 28 metres in the game.
# Neck, crest, open wings, tail and feet are made in game/calopsitona.js, and so are the feathers painted on the body: here only how closed in each point is.
#   python3 calopsitona.py <calopsitona.js> [preview.png]
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'faro')); from argilla import *
def pezzo(D, d, facce, col, liscio=.6): v, f, N, ao = D.maglia(gaussian_filter(d, liscio), facce); return v, N, col(v, N, ao), f
mis = lambda a, b, t: np.array(a) * (1 - np.clip(t, 0, 1)[:, None]) + np.array(b) * np.clip(t, 0, 1)[:, None]
RX = .664; U = np.array([0, np.cos(RX), np.sin(RX)]); V = np.array([0, -np.sin(RX), np.cos(RX)]) # from the tail to the head; from the back to the breast
P = lambda x, u, v: tuple(np.array([x, 0, 0]) + U * u + V * v)
# ---- the body: a plump egg, breast forward, the rump that becomes the tail, thighs of soft feathers ----
D = Campo(.0125, (-.36, -.50, -.46), (.36, .46, .44))
d = D.ell((0, 0, 0), (.282, .355, .262), rx=RX); d = smin(d, D.ell(P(0, .070, .075), (.268, .250, .222), rx=RX), .10); d = smin(d, D.ell(P(0, -.150, .055), (.258, .225, .212), rx=RX), .09)
d = smin(d, D.ell(P(0, -.365, -.045), (.120, .190, .100), rx=RX), .11); d = smin(d, D.ell(P(0, .300, .020), (.196, .170, .186), rx=RX), .12)
d = smin(d, D.cap((.140, -.150, -.010), (.178, -.335, .020), .124, .064), .07)
d = d + .0035 * np.sin(D.X * 31 + 2.1 * np.sin(D.Y * 17)) * np.sin(D.Y * 23 + D.Z * 14 + 1.7 * np.sin(D.X * 13)) # tufts of soft feathers
corpo = pezzo(D, d, 5200, lambda p, N, ao: np.c_[.25 + .75 * ao, .25 + .75 * ao, .25 + .75 * ao, ss(-.26, -.31, p[:, 1]) * ss(.09, .13, np.abs(p[:, 0]))])
# ---- the folded wings: shoulder, a shield of coverts, the long feathers that cross over the tail ----
W = D.ell(P(.250, .020, -.015), (.058, .285, .172), rx=RX, rz=.03); W = smin(W, D.ell(P(.226, .190, .045), (.070, .120, .112), rx=RX), .06)
W = smin(W, D.cap(P(.205, -.12, -.09), P(.060, -.50, -.150), .072, .022), .06); W = smin(W, D.cap(P(.240, -.12, .01), P(.135, -.38, -.080), .056, .024), .05)
t_ = D.Y * U[1] + D.Z * U[2]; v_ = D.Y * V[1] + D.Z * V[2]; W = W + .0036 * np.sin(v_ * 70 + 2.2 * t_) * ss(-.06, -.20, t_); W = np.maximum(W, -(D.AX - .035))
q_ = D.campo if hasattr(D, 'campo') else None
def cola(p, N, ao): b = map_coordinates(d, ((p - D.lo) / D.V).T, order=1, mode='nearest'); o = ss(-.02, .035, b); return np.c_[.35 + .65 * o * ao, o, ao, np.zeros(len(p))]
ali = pezzo(D, W, 3000, cola)
# ---- the head: 0 is the joint of the neck, z towards the beak ----
H = Campo(.0062, (-.235, -.235, -.235), (.235, .235, .275)); C = np.array([0, .02, .02])
h = H.ell((0, .030, .010), (.178, .166, .180)); h = smin(h, H.ell((.084, -.048, .066), (.100, .098, .102)), .05); h = smin(h, H.ell((0, .070, .062), (.122, .104, .112)), .05); h = smin(h, H.ell((0, -.085, .045), (.115, .080, .098)), .05); h = smin(h, H.ell((0, -.055, -.070), (.158, .150, .135)), .06)
h = h + .0022 * np.sin(H.X * 52 + 2 * np.sin(H.Y * 30)) * np.sin(H.Y * 47 + H.Z * 21) # soft down
b = smin(H.cap((0, .014, .138), (0, -.030, .184), .052, .043), H.cap((0, -.030, .184), (0, -.078, .188), .043, .024), .016); b = smin(b, H.cap((0, -.078, .188), (0, -.112, .166), .024, .007), .012); ce = H.ell((0, .034, .160), (.052, .027, .030)); b = smin(b, ce, .008); b = -smin(-b, H.ell((.022, .040, .190), (.0085, .0070, .012)), .004) # the hooked beak, the cere with its nostrils
h = -smin(-h, H.ell((.158, .042, .108), (.030, .030, .032)), .016) # a nest for the eye
hh = np.minimum(smin(h, b, .008), 1)
def colh(p, N, ao):
    x, y, z = np.abs(p[:, 0]), p[:, 1], p[:, 2]; q = lambda F: map_coordinates(F, ((p - H.lo) / H.V).T, order=1, mode='nearest'); n = .012 * np.sin(p[:, 1] * 70 + 3 * np.sin(p[:, 2] * 41)) + .010 * np.sin(p[:, 2] * 83 + p[:, 1] * 37)
    c = mis([.235, .250, .270], [.92, .74, .20], ss(-.055, .035, z + .30 * y + n)); c = mis(c, [.97, .90, .55], ss(.06, .14, z) * ss(.0, -.09, y) * .55) # grey nape, yellow face
    r = np.sqrt(((y + .050) / 1.0)**2 + ((z - .050) / 1.08)**2) + n * .5; c = mis(c, [.95, .22, .03], ss(.082, .060, r) * ss(.09, .125, x)); c = mis(c, [1., .42, .10], ss(.050, .015, r) * ss(.10, .135, x) * .40) # the cheeks
    e = np.sqrt((y - .042)**2 + (z - .106)**2); c = mis(c, [.60, .56, .52], ss(.046, .034, e) * ss(.11, .13, x)); bk = ss(.004, -.004, q(b) - q(h)); c = mis(c, mis([.20, .19, .20], [.42, .37, .36], ss(.010, .026, y)), bk); c = mis(c, [.10, .09, .10], bk * ss(-.05, -.10, y) * .6)
    return np.c_[c * (.38 + .62 * ao)[:, None], np.clip(1 - bk, 0, 1)]
testa = pezzo(H, hh, 5200, colh, .5)
m = smin(H.cap((0, -.080, .110), (0, -.098, .150), .042, .028), H.cap((0, -.098, .150), (0, -.090, .164), .026, .012), .01); m = np.maximum(m, H.Y + .070)
becco = pezzo(H, m, 500, lambda p, N, ao: np.c_[np.tile([.17, .16, .17], (len(p), 1)), np.zeros(len(p))], .4)
Z = Campo(.0125, (-.36, -.03, -.62), (.36, .30, .72)); xs = Z.X; f_ = 9 + 0 * xs; un = 9 + 0 * xs; ass = 0 * xs; mig = 9 + 0 * xs
def seg(a, b, ra, rb): a, b = np.array(a, float), np.array(b, float); q = b - a; t = np.clip(((xs - a[0]) * q[0] + (Z.Y - a[1]) * q[1] + (Z.Z - a[2]) * q[2]) / q.dot(q), 0, 1); return np.sqrt((xs - a[0] - q[0] * t)**2 + (Z.Y - a[1] - q[1] * t)**2 + (Z.Z - a[2] - q[2] * t)**2) - ra - (rb - ra) * t, t
for an, L in ((.40, .43), (-.17, .50), (np.pi - .52, .40), (np.pi + .24, .33)):
    s_, c_ = np.sin(an), np.cos(an); q = lambda r, y: (s_ * r, y, c_ * r); K_ = [(0, .100), (.30 * L, .112), (.62 * L, .078), (L, .058)]; R_ = [.066, .056, .049, .040]
    for i in range(3):
        g, t = seg(q(*K_[i]), q(*K_[i + 1]), R_[i], R_[i + 1]); u = (K_[i][0] + (K_[i + 1][0] - K_[i][0]) * t) / L; ass = np.where(g < mig, u, ass); mig = np.minimum(mig, g); f_ = smin(f_, g, .022)
    for r, k in ((.30, .050), (.62, .046), (.97, .043)): f_ = smin(f_, seg(q(r * L - .02, .036), q(r * L + .02, .036), k, k)[0], .016) # pads
    for (r0, y0, r1, y1, ra, rb) in ((L + .015, .070, L + .085, .078, .031, .024), (L + .085, .078, L + .145, .040, .024, .014), (L + .145, .040, L + .175, .000, .014, .005)): un = smin(un, seg(q(r0, y0), q(r1, y1), ra, rb)[0], .008)
f_ = smin(f_, seg((0, .115, -.02), (0, .26, -.015), .088, .070)[0], .035); piu = smin(f_, un, .004)
def colf(p, N, ao): q = lambda F: map_coordinates(F, ((p - Z.lo) / Z.V).T, order=1, mode='nearest'); a, u = q(ass), ss(.004, -.004, q(un) - q(f_)); c = mis([.44, .355, .365], [.60, .49, .485], ss(.055, .015, p[:, 1])); c = mis(c, [.060, .050, .055], u); return np.c_[c * (.45 + .55 * ao)[:, None], np.clip(a, 0, 1) * (1 - u)]
Z.AX = Z.X; piede = pezzo(Z, piu, 2300, colf, .5)
out = open(sys.argv[1], 'w'); out.write('// the giant cockatiel, in pieces: made by art/blender/citta/calopsitona.py. Positions in 1/18000 of its size, normals, how closed in (body, wings) or colours (head, beak)\n')
for n, q in (('corpo', corpo), ('ali', ali), ('testa', testa), ('becco', becco), ('piede', piede)): scrivi(sys.argv[1] + '.t', n, *q); s = open(sys.argv[1] + '.t').read(); out.write('export const %s = ' % n + s[s.index('{p:'):]); os.remove(sys.argv[1] + '.t')
out.close()
if len(sys.argv) > 2:
    o = Image.new('RGB', (1800, 1300)); g = lambda q, k: np.c_[q[2][:, :1] * np.array([k]), np.zeros(len(q[0]))]; TE = np.array([0, .46, .285]); tutto = [np.r_[corpo[0], ali[0], testa[0] + TE, becco[0] + TE], np.r_[corpo[1], ali[1], testa[1], becco[1]], np.r_[g(corpo, [.33, .35, .38]), g(ali, [.42, .43, .45]), testa[2], becco[2]]]; f = []; n = 0
    for q in (corpo, ali, testa, becco): f.append(q[3] + n); n += len(q[0])
    f = np.concatenate(f)
    for i, (az, el) in enumerate(((0, .05), (.8, .12), (np.pi / 2, .0))): o.paste(guarda(*tutto, f, 600, 800, 640, az, el, (0, .10, 0)), (i * 600, 0)); o.paste(guarda(np.r_[testa[0], becco[0]], np.r_[testa[1], becco[1]], np.r_[testa[2], becco[2]], np.r_[testa[3], becco[3] + len(testa[0])], 600, 500, 1050, az, el, (0, 0, .02)), (i * 600, 800))
    F_ = Image.new('RGB', (1200, 500)); F_.paste(guarda(piede[0], piede[1], piede[2], piede[3], 600, 500, 560, .7, .35, (0, .1, .05)), (0, 0)); F_.paste(guarda(piede[0], piede[1], piede[2], piede[3], 600, 500, 560, 0, 1.3, (0, .1, .05)), (600, 0)); O = Image.new('RGB', (1800, 1800)); O.paste(o, (0, 0)); O.paste(F_, (0, 1300)); O.save(sys.argv[2])
