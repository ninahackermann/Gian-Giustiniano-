# The giant peacock at the end of the coast: body with folded wings and thighs, head. Sculpted as distance fields, then made light. z towards the breast, y up.
# The neck, the crown, the legs and the great fan are made in game/pavone.js; the colours of the body are painted live there: here only how closed in each
# point is, and where the wings (g), the long rusty feathers (b) and the golden scales of the back (the fourth) are. The head has its own colours.
#   python3 pavone.py <pavone.js> [preview.png]
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'faro')); from argilla import *
def pezzo(D, d, facce, col, liscio=.6): v, f, N, ao = D.maglia(gaussian_filter(d, liscio), facce); return v, N, col(v, N, ao), f
mis = lambda a, b, t: np.array(a) * (1 - np.clip(t, 0, 1)[:, None]) + np.array(b) * np.clip(t, 0, 1)[:, None] if np.ndim(a) == 1 else a * (1 - np.clip(t, 0, 1)[:, None]) + np.array(b) * np.clip(t, 0, 1)[:, None]
# ---- the body ----
D = Campo(.0125, (-.44, -.56, -.68), (.44, .50, .62))
d = D.ell((0, .00, -.02), (.270, .300, .480), rx=-.20); d = smin(d, D.ell((0, .085, .250), (.225, .270, .250)), .12); d = smin(d, D.ell((0, .235, .365), (.180, .190, .170)), .10) # belly, breast, root of the neck
d = smin(d, D.ell((0, .075, -.400), (.200, .165, .230)), .10) # the rump, where the fan is planted
W = D.ell((.226, .045, -.085), (.066, .215, .430), rz=.30, rx=-.10); W = smin(W, D.ell((.205, .120, .150), (.090, .150, .190)), .06) # folded wing with its shoulder
W = W + .0042 * np.sin(D.Y * 66 + D.Z * 10) * ss(.05, -.16, D.Z) # the edges of the feathers
R = None
for k in range(6): y_ = k / 5; c_ = D.cap((.262 + .020 * y_, -.050 - .120 * y_, .03 + .02 * y_), (.205 + .050 * y_, -.120 - .235 * y_, -.640 + .16 * y_ + .05 * (k % 2)), .050, .024); R = c_ if R is None else smin(R, c_, .012) # the long rusty feathers, lowered as when it shows off
co = smin(D.cap((.150, -.170, .040), (.172, -.420, .075), .135, .062), D.ell((.150, -.150, .030), (.120, .140, .150)), .05) # the thigh, with its short feathers
e = smin(smin(d, co, .06), W, .028); e = smin(e, R, .022)
def colb(P, N, ao): q = D.campo; co_ = 1 - ss(.012, -.012, q(co, P) - np.minimum(np.minimum(q(d, P), q(W, P)), q(R, P))); w = ss(.018, -.004, q(W, P) - q(d, P)) * co_; r = ss(.016, -.006, q(R, P) - np.minimum(q(d, P), q(W, P))) * co_; return np.c_[.22 + .78 * ao, w * (1 - r), r, ss(-.02, .10, P[:, 1] - .02) * ss(.24, .02, P[:, 2]) * (1 - w) * (1 - r)]
corpo = pezzo(D, e, 6400, colb)
# ---- the head: 0 is where the neck ends, z towards the beak ----
H = Campo(.0052, (-.105, -.105, -.10), (.105, .115, .265))
h = smin(H.ell((0, .010, .055), (.062, .064, .088)), H.ell((0, -.004, -.02), (.058, .060, .070)), .04); h = smin(h, H.ell((.030, -.010, .070), (.036, .042, .050)), .02); h = smin(h, H.cap((0, .036, .060), (0, .014, .120), .036, .024), .03)
b = smin(H.cap((0, .004, .110), (0, -.020, .205), .028, .0085), H.cap((0, -.020, .200), (0, -.040, .210), .0100, .0055), .01); b = smin(b, H.cap((0, -.018, .105), (0, -.030, .180), .020, .008), .006); h = np.minimum(smin(h, b, .012), 1) # the beak, with its line
def colh(P, N, ao):
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; c = mis([.010, .060, .42], [.010, .18, .40], ss(.0, .07, y)); c = mis(c, [.92, .90, .84], np.exp(-((y - .042 - .10 * (z - .06))**2 / .00010 + (z - .072)**2 / .0011)) * 1.5 * ss(.022, .036, x)); c = mis(c, [.92, .90, .84], np.exp(-((y + .020 + .06 * (z - .06))**2 / .00022 + (z - .062)**2 / .0012)) * 1.6 * ss(.030, .044, x))
    c = mis(c, [.006, .008, .020], np.exp(-((y - .012 - .16 * (z - .07))**2 / .00010 + (z - .070)**2 / .0045)) * 1.4 * ss(.02, .035, x)); c = mis(c, [.30, .27, .22], ss(.112, .122, z - .10 * np.abs(y))); c = mis(c, [.08, .07, .06], ss(.185, .215, z) * .7); c = mis(c, [.05, .04, .035], np.exp(-(y + .0150 + .10 * (z - .12))**2 / .000012) * ss(.095, .115, z) * .8); return np.c_[c * (.35 + .65 * ao)[:, None], ss(.112, .122, z)]
testa = pezzo(H, h, 3400, colh, .45)
out = open(sys.argv[1], 'w'); out.write('// the giant peacock, in pieces: made by art/blender/costa/pavone.py. Positions in 1/18000 of its size, normals, masks (body) or colours (head)\n')
for n, q in (('corpo', corpo), ('testa', testa)): scrivi(sys.argv[1] + '.t', n, *q); s = open(sys.argv[1] + '.t').read(); out.write('export const %s = ' % n + s[s.index('{p:'):]); os.remove(sys.argv[1] + '.t')
out.close()
if len(sys.argv) > 2:
    o = Image.new('RGB', (1800, 1000)); vis = lambda q: np.c_[q[2][:, :1] * (np.array([[.05, .22, .5]]) + q[2][:, 1:2] * np.array([[.6, .5, .1]]) + q[2][:, 2:3] * np.array([[.7, .15, 0]]) + q[2][:, 3:4] * np.array([[.2, .5, 0]])), np.zeros(len(q[0]))]
    for i, (az, el) in enumerate(((np.pi / 2, .05), (.75, .25), (np.pi + .5, .35))): o.paste(guarda(corpo[0], corpo[1], vis(corpo), corpo[3], 600, 560, 440, az, el, (0, -.03, -.03)), (i * 600, 0)); o.paste(guarda(testa[0], testa[1], testa[2], testa[3], 600, 440, 1350, az, el, (0, 0, .07)), (i * 600, 560))
    o.save(sys.argv[2])
