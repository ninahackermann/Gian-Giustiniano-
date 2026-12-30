# The giant chameleon of the coast garden: body with its legs, head, lower jaw. Sculpted as distance fields, then made light. z towards the snout, y up;
# the branch it holds runs along z at y = -.335. Its colours are painted live in game/camaleonte.js: here only how closed in each point is, and the belly.
#   python3 camaleonte.py <camaleonte.js> [preview.png]
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'faro')); from argilla import *
def pezzo(D, d, facce, col, liscio=.5): v, f, N, ao = D.maglia(gaussian_filter(d, liscio), facce); g, b = col(v, N); return v, N, np.c_[.25 + .75 * ao, g, b, np.zeros(len(v))], f
# ---- the body ----
D = Campo(.0105, (-.32, -.42, -.56), (.32, .33, .47))
d = smin(D.ell((0, .02, -.02), (.118, .200, .330)), D.ell((0, .095, -.03), (.056, .160, .300)), .06); d = smin(d, D.ell((0, -.075, .03), (.106, .130, .260)), .06)
d = d + .0045 * np.sin(D.Z * 58) * ss(.30, .10, np.abs(D.Z)) * ss(.17, .05, np.abs(D.Y - .01)) # the ribs under the skin
d = smin(d, D.ell((0, .050, .300), (.082, .112, .130)), .07); d = smin(d, D.ell((0, -.005, -.300), (.084, .120, .130)), .06); d = smin(d, D.cap((0, -.005, -.36), (0, -.020, -.52), .068, .052), .05)
for S, G_, P_, M_, r in (((.080, -.035, .215), (.200, -.105, .300), (.128, -.250, .225), ((.128, -.330, .175), (.130, -.330, .275)), .040), ((.078, -.055, -.265), (.210, -.105, -.175), (.128, -.250, -.255), ((.128, -.330, -.305), (.130, -.330, -.205)), .046)):
    d = smin(d, D.ell(S, (.052, .078, .066)), .05); d = smin(d, D.cap(S, G_, r * 1.08, r * .80), .035); d = smin(d, D.cap(G_, P_, r * .86, r * .62), .022)
    for m in M_: d = smin(d, D.cap(P_, m, r * .80, r * .66), .018)
corpo = pezzo(D, d, 5600, lambda P, N: (ss(-.06, -.17, P[:, 1]) * (np.abs(P[:, 0]) < .11), ss(.105, .135, np.abs(P[:, 0]))))
# ---- the head: 0 is where it turns on the neck ----
H = Campo(.0078, (-.15, -.075, -.16), (.15, .27, .37))
h = smin(H.ell((0, .030, .110), (.080, .082, .150)), H.cap((0, .165, -.055), (0, .070, .130), .034, .046), .05); h = smin(h, H.ell((0, .02, -.03), (.070, .085, .080)), .05)
h = smin(h, H.cap((.030, .150, -.030), (.068, .070, .175), .015, .015), .018); h = smin(h, H.cap((.068, .070, .175), (.016, .030, .325), .015, .013), .018) # the ridges from the casque to the snout
h = smin(h, H.cap((0, .024, .19), (0, .004, .305), .056, .034), .04); h = smin(h, H.ell((.068, .040, .150), (.036, .050, .050)), .02)
h = h + .003 * np.sin(H.Z * 95 + H.Y * 60) * ss(.09, .16, H.Y); h = np.maximum(h, -.030 - H.Y - .10 * np.clip(H.Z - .27, 0, 1))
testa = pezzo(H, h, 2800, lambda P, N: (ss(.004, -.024, P[:, 1]), np.zeros(len(P))))
# ---- the lower jaw, with its hinge at (0, -.030, .030) ----
J = Campo(.0078, (-.12, -.17, -.09), (.12, .01, .36))
j = smin(J.cap((0, -.046, .03), (0, -.038, .292), .056, .030), J.ell((0, -.082, .070), (.048, .058, .115)), .04); j = np.maximum(j, J.Y + .031)
mandibola = pezzo(J, j, 900, lambda P, N: (ss(-.050, -.090, P[:, 1]), np.zeros(len(P))))
out = open(sys.argv[1], 'w'); out.write('// the giant chameleon, in pieces: made by art/blender/costa/camaleonte.py. Positions in 1/18000 of its size, normals, masks\n')
for n, q in (('corpo', corpo), ('testa', testa), ('mandibola', mandibola)): scrivi(sys.argv[1] + '.t', n, *q); s = open(sys.argv[1] + '.t').read(); out.write('export const %s = ' % n + s[s.index('{p:'):]); os.remove(sys.argv[1] + '.t')
out.close()
if len(sys.argv) > 2:
    o = Image.new('RGB', (1800, 1000)); g = lambda q, *a: guarda(q[0], q[1], np.c_[np.repeat(q[2][:, :1], 3, 1) * np.array([.35, .62, .30]), np.zeros(len(q[0]))], q[3], *a)
    for i, (az, el) in enumerate(((np.pi / 2, .05), (.75, .25), (0., .1))): o.paste(g(corpo, 600, 500, 520, az, el, (0, -.03, -.03)), (i * 600, 0)); o.paste(g(testa, 600, 500, 1000, az, el, (0, .06, .10)), (i * 600, 500))
    o.paste(g(mandibola, 260, 200, 700, np.pi / 2, .1, (0, -.05, .13)), (0, 800)); o.save(sys.argv[2])
