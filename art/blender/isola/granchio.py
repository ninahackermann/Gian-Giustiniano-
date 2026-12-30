# The giant coconut crab of the island (Birgus latro): body, arm with the pincer, the finger that moves, a walking leg. Sculpted as distance fields, then made light.
#   python3 granchio.py <granchio.js> [preview.png]
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'faro')); from argilla import *
viola, blu, rosso, arancio, crema, scuro = [np.array(c) for c in ((.130, .055, .185), (.062, .088, .235), (.47, .075, .024), (.78, .245, .042), (1.0, .66, .36), (.055, .026, .035))]
rng = np.random.default_rng(5)
mis = lambda a, b, t: a + (b - a) * np.clip(t, 0, 1)[:, None]
def macchie(P, f, seme): # soft spots, the same everywhere on the shell
    g = np.random.default_rng(seme); v = np.zeros(len(P))
    for i in range(5): k = g.normal(0, 1, 3); k *= f * (1 + i * .45) / np.linalg.norm(k); v += np.sin(P @ k + g.random() * 6.28) * np.sin(P @ np.roll(k, 1) * 1.3 + g.random() * 6.28) / (1 + i * .35)
    return np.clip(.5 + .42 * v, 0, 1)
def pezzo(D, d, facce, col, liscio=.45): v, f, N, ao = D.maglia(gaussian_filter(d, liscio), facce); c = col(v, N) * (.50 + .56 * ao)[:, None]; return v, N, np.c_[c, np.zeros(len(v))], f
# ---- the body: x across, y up, z towards who comes ----
D = Campo(.0100, (-.62, -.40, -.86), (.62, .46, .74))
d = smin(D.ell((0, .06, -.12), (.430, .215, .350)), D.ell((0, .075, .20), (.265, .180, .270)), .09); d = smin(d, D.ell((.205, .02, .20), (.125, .125, .190)), .06); d = smin(d, D.ell((0, -.085, .0), (.310, .125, .420)), .06)
solco = np.abs(D.X * .55 + (D.Z + .02) * .0) ; d = d + .020 * np.exp(-((D.Z - .035 - .55 * (D.AX - .05)**2) / .022)**2) * (D.Y > .02) # the groove across the shell
d = d + .012 * np.exp(-(D.AX / .016)**2) * ((D.Y > .05) & (D.Z < .03)) # and the one along the back
ad = smin(D.ell((0, .015, -.50), (.330, .225, .250)), D.ell((0, -.10, -.60), (.230, .190, .190)), .08); an = np.arctan2(D.Y + .12, -(D.Z + .30)); ad = ad + .022 * np.clip(1 - np.abs(np.sin(an * 4.6 + .4)) * 4.2, 0, 1); d = smin(d, ad, .030)
d = smin(d, D.cap((0, .165, .38), (0, .130, .545), .060, .016), .04); d = smin(d, D.ell((.115, .165, .370), (.070, .042, .085)), .035) # beak of the shell, brows
for z, x in ((.17, .335), (-.02, .395), (-.21, .385)): d = smin(d, D.ell((x, -.055, z), (.105, .100, .095)), .045)
d = smin(d, D.ell((.235, -.045, .345), (.125, .115, .125)), .05)
for x0, x1, y1, r in ((.050, .038, -.205, .046), (.120, .098, -.150, .036)): d = smin(d, D.cap((x0, -.01, .44), (x0 * .95, -.10, .495), r, r * .92), .022); d = smin(d, D.cap((x0 * .95, -.10, .495), (x1, y1, .470), r * .9, r * .45), .016) # the feelers of the mouth
d = D.riccioli(d, (0, .052, -.12), (.420, .205, .338), 46, .020, .036, 3, .040)
def col(P, N):
    x, y, z = P.T; m = macchie(P, 15, 1); t = macchie(P, 34, 2); c = mis(blu, viola, ss(.24, .02, y) * .8 + m * .25); c = mis(c, rosso, ss(.12, -.02, y) * .9); c = mis(c, arancio, ss(.00, -.10, y) * .85); c = mis(c, np.array([.98, .43, .17]), ss(-.35, -.85, N[:, 1]) * .75)
    a = z < -.30; an = np.arctan2(y + .12, -(z + .30)); r = np.clip(1 - np.abs(np.sin(an * 4.6 + .4)) * 3.0, 0, 1); c[a] = mis(mis(viola, rosso, ss(.22, -.10, y[a])), scuro, r[a] * .85); b = (z > .425) & (y < .03) & (np.abs(x) < .17); c[b] = mis(rosso, arancio, ss(0, -.15, y[b])) * .85; return c
body = pezzo(D, d, 5200, col)
# ---- the arm: it starts at the shoulder and stretches towards +z ----
def libero(V, lo, hi): D = Campo(V, lo, hi); D.AX = D.X; return D
B = libero(.0100, (-.30, -.34, -.12), (.36, .34, 1.12)); b = smin(B.cap((0, 0, 0), (.045, .035, .235), .078, .098), B.ell((.055, .030, .345), (.118, .112, .118)), .035); b = smin(b, B.ell((.035, -.010, .590), (.150, .188, .230)), .040); b = smin(b, B.ell((-.030, .02, .55), (.110, .130, .170)), .05)
b = smin(b, B.cap((.025, -.105, .740), (.012, -.120, .900), .083, .058), .05); b = smin(b, B.cap((.012, -.120, .900), (.000, -.050, 1.030), .055, .017), .03)
for z, y, r in ((.800, -.045, .030), (.865, -.050, .034), (.930, -.048, .026)): b = smin(b, B.ell((.012, y, z), (r * .9, r * .85, r)), .008)
B2 = B.riccioli(b, (.035, -.010, .590), (.146, .184, .226), 34, .018, .030, 7, .030)
def colb(P, N): x, y, z = P.T; m = macchie(P, 16, 5); t = macchie(P, 38, 6); c = mis(viola, blu, ss(-.08, .14, y)); c = mis(c, rosso, ss(.26, .06, z)); c = mis(c, arancio, ss(-.02, -.17, y) * .7 * ss(.3, .5, z)); c = mis(c, rosso, ss(.72, .82, z) * .75); c = mis(c, crema, ss(.90, .99, z)); g = (z > .775) & (z < .965) & (y > -.075); c[g] = crema * 1.05; return c
arm = pezzo(B, B2, 2300, colb)
E = libero(.0095, (-.14, -.20, -.12), (.18, .16, .44)); e = smin(E.ell((0, 0, .02), (.085, .085, .095)), E.cap((0, .010, .05), (-.010, .035, .190), .074, .056), .03); e = smin(e, E.cap((-.010, .035, .190), (-.022, -.060, .335), .054, .017), .03) # the finger: its hinge is at 0, on the arm it lies at (.02, .085, .72)
for z, y, r in ((.125, -.038, .026), (.185, -.028, .030), (.245, -.040, .023)): e = smin(e, E.ell((-.010, y, z), (r * .9, r * .85, r)), .008)
def cole(P, N): x, y, z = P.T; t = macchie(P, 38, 9); c = mis(viola, blu, ss(-.05, .06, y)); c = mis(c, rosso, ss(.05, .15, z) * .9); c = mis(c, crema, ss(.215, .30, z)); g = (z > .10) & (z < .27) & (y < -.028); c[g] = crema * 1.05; return c
finger = pezzo(E, e, 620, cole)
# ---- a leg: it starts at the hip, goes up to the knee and down to its point, towards +x ----
G = libero(.0115, (-.16, -.96, -.18), (.92, .56, .18)); g = G.cap((0, 0, 0), (.355, .335, 0), .098, .100); g = smin(g, G.ell((.20, .205, 0), (.235, .092, .108), rz=.76), .05); g = smin(g, G.ell((.415, .365, 0), (.112, .098, .098)), .035); g = smin(g, G.cap((.455, .330, 0), (.640, -.260, 0), .088, .070), .03); g = smin(g, G.ell((.648, -.300, 0), (.074, .082, .072)), .025); g = smin(g, G.cap((.652, -.330, 0), (.700, -.900, 0), .064, .013), .02)
def colg(P, N): x, y, z = P.T; m = macchie(P, 18, 11); t = macchie(P, 40, 12); c = mis(viola, blu, ss(-.2, .3, y)); k = np.maximum(np.exp(-((x - .415)**2 + (y - .365)**2) / .013), np.exp(-((x - .648)**2 + (y + .300)**2) / .008)); c = mis(c, arancio, k * 1.1); c = mis(c, rosso, ss(-.33, -.45, y) * .7); c = mis(c, scuro, ss(-.62, -.76, y)); return c
leg = pezzo(G, g, 760, colg)
out = open(sys.argv[1], 'w'); out.write('// the giant coconut crab, in pieces: made by art/blender/isola/granchio.py. Positions in 1/18000 of its size, normals, colours\n')
for n, q in (('corpo', body), ('braccio', arm), ('dito', finger), ('gamba', leg)): scrivi(sys.argv[1] + '.t', n, *q); s = open(sys.argv[1] + '.t').read(); out.write('export const %s = ' % n + s[s.index('{p:'):]); os.remove(sys.argv[1] + '.t')
out.close()
if len(sys.argv) > 2:
    o = Image.new('RGB', (1800, 1000)); g = lambda q, *a: guarda(q[0], q[1], q[2], q[3], *a)
    for i, (az, el) in enumerate(((0., .15), (.7, .35), (np.pi, .5))): o.paste(g(body, 600, 500, 430, az, el, (0, 0, -.05)), (i * 600, 0))
    o.paste(g(arm, 600, 500, 430, np.pi / 2, .15, (0, 0, .5)), (0, 500)); o.paste(g(arm, 400, 500, 430, .5, .5, (0, 0, .5)), (600, 500)); o.paste(g(finger, 300, 500, 700, np.pi / 2, .15, (0, 0, .15)), (1000, 500)); o.paste(g(leg, 500, 500, 330, 0., .1, (.5, -.2, 0)), (1300, 500)); o.save(sys.argv[2])
