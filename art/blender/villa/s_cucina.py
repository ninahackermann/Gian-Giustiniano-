# The kitchen: through the swing doors onto the long worktop that winds between the tiles, over the burners, towards the great iron stove; then the pantry, a shelf among jars and hams, up to the trapdoor.
from mobili import *
from losco import anta_botola
X0, X1, Z0, Z1, Y, TOP, YB = -336, 104, 846, 1006, 80, 166, 98; LB = 14.4
RAME, GHISA, SMALTO, CREMA, COTTO, VERDE = (.86, .40, .22), (.050, .052, .056), (.88, .86, .80), (.90, .84, .70), (.56, .24, .13), (.10, .26, .08)
# ---------- things of a kitchen ----------
def padella(r=4.6, h=2.2, c=RAME, l=9.0): # hangs by its handle from y = 0, its round bottom towards +z
    P = tornio([(.02, 0), (r * .86, 0), (r * .96, .35), (r, h), (r * .96, h), (r * .90, .5), (.02, .35)], 20, 'metallo', c, 40).t(T(0, -l - r * .9, 1.4 + h) @ RX(-PI / 2) @ S(1, -1, 1)); return V_(P + pelle([[(-.42, 0, .5), (.42, 0, .5)], [(-.5, -l * .5, .8), (.5, -l * .5, .8)], [(-.7, -l - .4, 1.5), (.7, -l - .4, 1.5)]][::-1], 'metallo', GHISA) + cerchio(.62, .16, 12, 'metallo', GHISA, 6).t(T(0, .3, .5)))
def mestolo(l=8, r=1.5, c=ARGENTO, forato=False): return V_(pelle([[(-.22, 0, .3), (.22, 0, .3)], [(-.26, -l, .5), (.26, -l, .5)]][::-1], 'metallo', c) + (disco(r, 14, 'metallo', c).t(T(0, -l - r * .8, .6) @ RX(PI / 2)) if forato else sfera(r, 12, 8, 'metallo', c, .8).t(T(0, -l - r * .6, .9))) + cerchio(.4, .12, 10, 'metallo', c, 5).t(T(0, .1, .3)))
def pentola(r=4.6, h=6, c=RAME, coperchio=True, fumo=False):
    R = tornio([(r * .96, 0), (r, .3), (r, h - .3), (r * 1.05, h), (r * .98, h), (r * .95, h - 1.2), (.02, h - 1.2)], 24, 'metallo', c, 40)
    if coperchio: R += tornio([(r * 1.04, h), (r * 1.02, h + .25), (r * .7, h + .9), (r * .2, h + 1.25), (.35, h + 1.3), (.4, h + 1.9), (.85, h + 2.3), (.6, h + 2.8), (.02, h + 2.9)], 24, 'metallo', c, 45)
    for sd in (1, -1): R += tubo([(sd * r * .98, h - 1.6, -1.3), (sd * (r + 1.3), h - 1.3, -1.1), (sd * (r + 1.3), h - 1.3, 1.1), (sd * r * .98, h - 1.6, 1.3)], .28, 6, 'metallo', OTTONE)
    return V_(R)
def barattolo(r=1.8, h=4.6, c=(.80, .62, .36), tappo=(.62, .44, .26), collo=True): # a jar: what is inside shows through
    return V_(tornio([(r * .92, 0), (r, .3), (r, h * .78), (r * .86, h * .88), (r * .8, h * .90)], 16, 'liscio', c, 50) + tornio([(r * .84, h * .88), (r * .88, h * .9), (r * .88, h * 1.05), (.02, h * 1.05)], 14, 'legno_c' if tappo[0] < .7 else 'metallo', tappo, 40) + tornio([(r * 1.01, h * .30), (r * 1.01, h * .60)], 14, 'opaco', (.84, .80, .68), 40))
def uovo(r=.8, c=(.88, .74, .60)): return V_(tornio([(.02, -r * 1.0), (r * .62, -r * .78), (r * .96, -r * .25), (r * .96, r * .25), (r * .70, r * .85), (r * .30, r * 1.22), (.02, r * 1.32)], 12, 'liscio', c, 180))
def ciotola(r=2.6, c=SMALTO, bordo=(.10, .20, .42)): return V_(tornio([(r * .4, 0), (r * .45, .3), (r * .8, r * .32), (r, r * .62), (r * 1.02, r * .66), (r * .95, r * .62), (r * .74, r * .34), (.02, r * .16)], 20, 'liscio', c, 50) + tornio([(r * 1.02, r * .60), (r * 1.03, r * .66), (r * .98, r * .665)], 20, 'liscio', bordo, 60))
def pomodoro(r=1.15): return V_(sfera(r, 12, 8, 'liscio', (.70, .07, .04), .84).t(T(0, r * .82, 0)) + Pz(q for i in range(5) for q in foglia(1.0, .22, VERDE).t(T(0, r * 1.62, 0) @ RY(i * 1.26))))
def limone(r=.9): return V_(tornio([(.02, -r * 1.35), (r * .3, -r * 1.2), (r * .8, -r * .7), (r, 0), (r * .8, r * .7), (r * .3, r * 1.2), (.02, r * 1.38)], 12, 'liscio', (.88, .70, .08), 180).t(T(0, r * .95, 0) @ RZ(PI / 2)))
def cipolla(r=1.2, c=(.66, .36, .16)): return V_(tornio([(.02, 0), (r * .5, .1), (r, r * .7), (r * .9, r * 1.2), (r * .35, r * 1.7), (r * .12, r * 2.3), (.02, r * 2.4)], 12, 'liscio', c, 180))
def basilico(r=1.7, seme=1): # a pot of basil
    g = np.random.default_rng(seme); R = V_(tornio([(r * .7, 0), (r * .95, r * 1.35), (r * 1.08, r * 1.35), (r * 1.08, r * 1.7), (r * .9, r * 1.7), (.02, r * 1.55)], 14, 'opaco', COTTO, 40))
    for i in range(26): a, k = g.random() * 2 * PI, math.sqrt(g.random()); R += V_(foglia(1.5, .62, (.12 + .08 * g.random(), .34 + .12 * g.random(), .06)).t(T(math.sin(a) * k * r * .9, r * (1.8 + 1.5 * (1 - k) + .5 * g.random()), math.cos(a) * k * r * .9) @ RY(a) @ RX(-.5 + .9 * k)))
    return R
def pane(l=5.2, r=1.9): # a loaf with three cuts
    P = []; n = 12
    for i in range(n + 1): t = i / n; k = math.sin(PI * (.06 + .88 * t)) ** .5; P.append([(math.cos(a) * r * k, max(0, math.sin(a) * r * .86 * k + r * .32), (t - .5) * l + .0) for a in np.linspace(-.5, PI + .5, 13)])
    R = pelle(np.array(P)[:, ::-1], 'opaco', (.58, .32, .13))
    for z in (-1.4, 0, 1.4): R += pelle([[(-1.0, r * 1.14, z - .5), (1.0, r * 1.14, z + .1)], [(-1.0, r * 1.14, z - .1), (1.0, r * 1.14, z + .5)]][::-1], 'opaco', (.86, .68, .42))
    return V_(R)
def tagliere_(w=7, l=11): return cubo(w, .6, l, 'tagliere', (.86, .74, .60), 'XxYZz', .15).luce('v')
def coltello(l=8): return V_(cubo(.34, 1.2, .16, 'metallo', ARGENTO, 'XxYyZz').t(T(0, 0, 0)) + Pz()) if l < 1 else V_(pelle([[(0, .08, 0), (0, .08, l * .62)], [(1.1, .08, 0), (.5, .08, l * .56)]], 'metallo', (.80, .81, .83)) + cubo(.8, .5, l * .36, 'legno', (.40, .26, .18), 'XxYZz', .12).t(T(.5, 0, -l * .19)))
def ceppo(): # the block with the knives
    R = cubo(3.4, 5.2, 4.2, 'legno_c', (.72, .54, .38), 'XxYZz', .2).t(RX(-.22));
    for i, (x, z) in enumerate(((-.9, -1), (.9, -1), (-.9, .3), (.9, .3), (0, 1.4))): R += cubo(.6, 2.1, .9, 'opaco', (.06, .05, .05), 'XxYZz', .1).t(RX(-.22) @ T(x, 5.2, z))
    return V_(R)
def orcio(r=1.9, c=(.24, .34, .46)): # a crock with wooden spoons
    R = tornio([(r * .72, 0), (r, r * .8), (r * .94, r * 1.7), (r * .78, r * 2.0), (r * .86, r * 2.15), (r * .7, r * 2.05), (.02, r * 1.6)], 16, 'liscio', c, 50)
    for i in range(5): a = i * 1.26 + .3; d = (math.sin(a), math.cos(a)); R += tubo([(d[0] * .3, r, d[1] * .3), (d[0] * r * .95, r * 3.4, d[1] * r * .95)], .2, 6, 'legno_c', (.80, .62, .42)) + sfera(.62, 8, 6, 'legno_c', (.80, .62, .42), 1.3).t(T(d[0] * r * 1.02, r * 3.7, d[1] * r * 1.02))
    return V_(R)
def macinino(c=(.42, .22, .12)): return V_(tornio([(1.0, 0), (1.05, .4), (.7, 1.0), (.62, 1.9), (.95, 2.9), (.9, 3.6), (.55, 4.0), (.75, 4.5), (.7, 5.1), (.2, 5.4), (.02, 5.9)], 14, 'legno', c, 40))
def latte(): return V_(tornio([(1.3, 0), (1.35, .2), (1.35, 3.6), (.75, 4.8), (.72, 5.6), (.9, 5.7), (.9, 6.0), (.02, 6.0)], 16, 'liscio', (.92, .90, .84), 40))
def prosciutto(): # a ham on its string, hanging from y = 0
    R = tornio([(.02, -14.2), (1.7, -13.8), (3.0, -12.0), (3.3, -9.6), (2.7, -6.8), (1.5, -4.4), (.8, -2.8), (.7, -1.8), (.02, -1.6)], 14, 'opaco', (.44, .20, .11), 180).t(S(1, 1, .72)); return V_(R + tubo([(0, 0, 0), (0, -2.4, 0)], .14, 5, 'opaco', (.70, .62, .46), False) + tornio([(2.6, -12.7), (.02, -12.72)], 12, 'opaco', (.78, .56, .42)).t(S(1, 1, .72) @ T(0, 0, 0)))
def salame(l=9, r=1.0): R = tornio([(.02, -l - 1), (r * .7, -l - .7), (r, -l), (r * 1.04, -l * .6), (r * .98, -2), (r * .5, -1.2), (.02, -1)], 10, 'opaco', (.50, .22, .17), 180); return V_(R + tubo([(0, 0, 0), (0, -1.2, 0)], .12, 5, 'opaco', (.74, .66, .50), False) + Pz(q for y in np.linspace(-2.2, -l, 5) for q in cerchio(r * 1.04, .09, 10, 'opaco', (.78, .70, .54), 4).t(T(0, y, 0) @ RX(PI / 2))))
def aglio(n=7): # a plait of garlic
    R = tubo([(0, 0, 0), (.1, -n * 1.3 - 1, 0)], .3, 6, 'opaco', (.70, .62, .42))
    for i in range(n):
        for sd in (1, -1): R += tornio([(.02, -.8), (.7, -.6), (.95, 0), (.6, .6), (.15, 1.1), (.02, 1.2)], 10, 'liscio', (.86, .80, .74), 180).t(T(sd * .85, -1.8 - i * 1.3 - (.6 if sd > 0 else 0), .35) @ RZ(sd * .5))
    return V_(R)
def formaggio(r=4.2, h=3.0, c=(.80, .58, .22), fetta=True): # a wheel of cheese with a slice missing
    a = 2 * PI * (.86 if fetta else 1); R = tornio([(r, 0), (r * 1.02, .3), (r * 1.02, h - .3), (r, h)], 26, 'liscio', c, 40, 0, a); t = np.linspace(0, a, 27); R += pelle(np.array([[(0, h, 0)] * 27, [(math.sin(q) * r, h, math.cos(q) * r) for q in t]])[::-1], 'opaco', tuple(np.array(c) * 1.06))
    if fetta: R += pelle([[(0, 0, 0), (0, 0, r)], [(0, h, 0), (0, h, r)]], 'opaco', (.92, .78, .46)) + pelle([[(math.sin(a) * r, 0, math.cos(a) * r), (0, 0, 0)], [(math.sin(a) * r, h, math.cos(a) * r), (0, h, 0)]], 'opaco', (.92, .78, .46))
    return V_(R)
def sacco(r=5, h=11, c=(.66, .54, .36), pieno=(.82, .62, .22)): # a sack rolled down at the top, full of grain
    g = np.random.default_rng(3); P = []; pr = [(r * .8, 0), (r * 1.05, h * .12), (r * 1.1, h * .4), (r * .98, h * .75), (r * .92, h * .86), (r * 1.08, h * .92), (r * 1.06, h), (r * .88, h * .97)]
    for x, y in pr: P.append([(math.sin(t) * x * (1 + .04 * math.sin(3 * t + y)), y, math.cos(t) * x * (1 + .05 * math.sin(4 * t + y * .6))) for t in np.linspace(0, 2 * PI, 21)])
    return V_(pelle(P, 'opaco', c) + tornio([(r * .9, h * .95), (r * .6, h * 1.03), (.02, h * 1.08)], 14, 'opaco', pieno, 180))
def lampada(h=26): # an enamel lamp on its cord, hung at y = 0
    R = tubo([(0, 0, 0), (0, -h, 0)], .16, 5, 'opaco', (.05, .04, .04), False) + tornio([(8.2, -h - 5.2), (8.0, -h - 4.9), (4.6, -h - 2.4), (1.6, -h - 1.0), (1.2, -h + .6), (.02, -h + .8)], 26, 'liscio', (.09, .20, .17), 50) + tornio([(8.2, -h - 5.2), (4.5, -h - 2.7), (1.4, -h - 1.4)], 26, 'liscio', (.92, .90, .84), 50).t(S(1, 1, 1)) ; q = tornio([(8.2, -h - 5.2), (4.5, -h - 2.7), (1.4, -h - 1.4)], 26, 'liscio', (.92, .90, .84), 50); [setattr(p, 'f', p.f[:, ::-1]) for p in q]; return V_(R + q) + sfera(1.5, 12, 8, 'liscio').t(T(0, -h - 3.0, 0)).luce(E_((1.0, .74, .40), 7.0))
def cotto(w): return w
def mobile(w, h=18, d=16, n=4, c=(.62, .70, .62), piano_='marmo', cassetti=True): # base cupboards painted, with a stone top: its back at z = 0, its front at z = d
    R = cubo(w, h - 1.4, d - 1.2, 'legno_c', c, 'XxZ').t(T(0, 0, d / 2 - .6)) + cubo(w + .8, 1.4, d, piano_, (.92, .90, .86), 'XxYyZ', .25).t(T(0, h - 1.4, d / 2)); k = w / n
    for i in range(n):
        x = -w / 2 + (i + .5) * k; R += pannello(k - 1.4, h * .52, 'legno_c', c).t(T(x, h * .34, d - 1.18)) + (pannello(k - 1.4, h * .20, 'legno_c', c).t(T(x, h * .76, d - 1.18)) if cassetti else Pz()); R += V_(sfera(.42, 8, 6, 'metallo', OTTONE).t(T(x, h * .76, d - .4)) + sfera(.42, 8, 6, 'metallo', OTTONE).t(T(x + k * .32, h * .42, d - .4)))
    return R
def piattaia(w=96, h=70, d=15, c=(.42, .52, .50)): # the great dresser: cupboards below, plates on edge on the shelves above, a carved top
    R = mobile(w, 24, d, 6, c, 'legno'); D = d * .62; R += cubo(w - 4, h - 24, 1, 'legno_c', tuple(np.array(c) * .8), 'Z').t(T(0, 24, .5))
    for sd in (1, -1): R += cubo(1.6, h - 24, D, 'legno_c', c, 'XxZ').t(T(sd * (w / 2 - 2), 24, D / 2))
    for y in (36, 48, 60): R += cubo(w - 4, .9, D, 'legno_c', c, 'YyZ').t(T(0, y, D / 2)) + cubo(w - 4, .5, .5, 'legno_c', c, 'YZ').t(T(0, y + 2.6, D - .6))
    R += cubo(w + 3, 2.6, D + 2.4, 'legno_c', c, 'XxYyZ', .5).t(T(0, h, D / 2 + .4)); n = 24; P = [[(x, h + 2.6, D), (x, h + 2.6 + 7.5 * math.sin(PI * (x / (w - 10) + .5)) ** 2 + .2, D)] for x in np.linspace(-(w - 10) / 2, (w - 10) / 2, n + 1)]; return R + pelle(np.array(P).transpose(1, 0, 2), 'legno_c', c)
def piatto_in_piedi(r=4.6, c=(.88, .86, .80), f=(.10, .20, .46)): return V_(tornio([(r, 0), (r * .98, .35), (r * .70, .16), (.02, .16)], 22, 'liscio', c, 60).t(S(1, 1, 1)) + tornio([(r * .97, .37), (r * .84, .28)], 22, 'liscio', f, 60) + tornio([(r * .42, .19), (r * .30, .19)], 18, 'liscio', f, 60) + Pz(q for i in range(6) for q in foglia(r * .22, r * .07, f).t(RY(i * PI / 3) @ T(0, .2, r * .02)))).t(RX(PI / 2 - .16))
def tazza(r=1.5, c=SMALTO): return V_(tornio([(r * .6, 0), (r * .7, .2), (r * .95, r * .8), (r, r * 1.5), (r * .92, r * 1.5), (.02, r * 1.2)], 14, 'liscio', c, 50) + cerchio(r * .55, .16, 10, 'liscio', c, 5).t(T(r * 1.1, r * .8, 0) @ S(.8, 1, 1)))
def stufa(): # the iron stove: 96 wide, 24 high, two ovens with the fire behind their bars, a rail of brass. Its back at z = 0
    w, h, d = 96, 24, 26; R = cubo(w, h - 2, d - 1, 'liscio', GHISA, 'XxZ').t(T(0, 0, d / 2 - .5)) + cubo(w + 1.6, 2, d + .6, 'liscio', (.07, .072, .078), 'XxYyZ', .35).t(T(0, h - 2, d / 2))
    for x, l in ((-31, 26), (31, 26)): R += pannello(l, 14, 'liscio', (.075, .078, .085), .7).t(T(x, 10, d - .98)) + V_(tubo([(x - 9, 17.6, d + 1.0), (x + 9, 17.6, d + 1.0)], .42, 8, 'metallo', OTTONE)) + V_(cerchio(3.2, .4, 22, 'metallo', OTTONE, 6).t(T(x, 9.6, d - .2)))
    for x in (-8.5, 8.5): R += pannello(15, 15, 'liscio', (.075, .078, .085), .7).t(T(x, 9.5, d - .98)) + piano((x - 5, 5, d - .05), (10, 0, 0), (0, 8, 0), 'opaco').luce(E_((1.0, .30, .06), 2.6)) + V_(Pz(q for i in range(6) for q in tubo([(x - 4.2 + i * 1.68, 4.6, d + .1), (x - 4.2 + i * 1.68, 13.4, d + .1)], .34, 6, 'metallo', GHISA)))
    R += V_(tubo([(-w / 2 + 3, 21.4, d + 2.2), (w / 2 - 3, 21.4, d + 2.2)], .5, 10, 'metallo', OTTONE) + Pz(q for x in np.linspace(-w / 2 + 4, w / 2 - 4, 6) for q in tubo([(x, 21.4, d + 2.2), (x, 21.4, d - 1)], .34, 6, 'metallo', OTTONE)) + Pz(q for x in (-22, -14, 14, 22) for q in tornio([(.9, 0), (1.0, .8), (.5, 1.2), (.02, 1.3)], 12, 'metallo', OTTONE).t(T(x, 20.2 if abs(x) > 15 else 20.2, d - .9) @ RX(PI / 2))))
    for x in (-36, -13, 13, 36): R += V_(tornio([(5.6, h), (5.4, h + .5), (4.8, h + .5), (4.6, h + .2), (.02, h + .2)], 24, 'liscio', (.035, .036, .04), 40)).t(T(x, 0, 13))
    return R
def cappa(w=104, h=52, d=30): # the hood over the stove: plaster, with a beam of oak and a rail for the ladles; stands on y = 0
    a, b = w / 2, w * .24; R = cubo(w, 5, d, 'legno', (.62, .50, .42), 'XxYyZ', .4).t(T(0, 0, d / 2)); P0, P1 = [(-a + 2, 5, .1), (-a + 2, 5, d - 2), (a - 2, 5, d - 2), (a - 2, 5, .1)], [(-b, h, .1), (-b, h, d * .42), (b, h, d * .42), (b, h, .1)]
    for i in range(3): R += pelle([[P0[i], P0[i + 1]], [P1[i], P1[i + 1]]], 'intonaco', (.80, .72, .58))
    return R + piano((-a + 1, .1, d - 1), (w - 2, 0, 0), (0, 0, -d + 2), 'intonaco', (.30, .26, .22)) + V_(tubo([(-a + 4, -.6, d + 1.4), (a - 4, -.6, d + 1.4)], .34, 8, 'metallo', OTTONE))
def lavello(w=44): # a stone sink with a tap
    R = cubo(w, 9, 17, 'liscio', SMALTO, 'XxZ', 0).t(T(0, 9.4, 8.7)); y = 18.4
    for x0, x1, z0, z1 in ((-w / 2, w / 2, .2, 3), (-w / 2, w / 2, 14.6, 17.2), (-w / 2, -w / 2 + 2.6, 3, 14.6), (w / 2 - 2.6, w / 2, 3, 14.6)): R += piano((x0, y, z1), (x1 - x0, 0, 0), (0, 0, z0 - z1), 'liscio', SMALTO)
    R += piano((-w / 2 + 2.6, y - 6, 14.6), (w - 5.2, 0, 0), (0, 0, -11.6), 'liscio', (.60, .62, .60)); a = w / 2 - 2.6
    for o, e in (((-a, y - 6, 3), (2 * a, 0, 0)), ((a, y - 6, 14.6), (-2 * a, 0, 0)), ((-a, y - 6, 14.6), (0, 0, -11.6)), ((a, y - 6, 3), (0, 0, 11.6))): R += piano(o, e, (0, 6, 0), 'liscio', (.78, .78, .74))
    return R + V_(tubo([(0, y, 2.2), (0, y + 8, 2.2), (0, y + 9.6, 3.6), (0, y + 9.8, 6), (0, y + 8.6, 7.6), (0, y + 7.6, 7.8)], .55, 9, 'metallo', OTTONE) + Pz(q for sd in (1, -1) for q in tornio([(.5, 0), (.6, 1.6), (.3, 2), (.02, 2.1)], 10, 'metallo', OTTONE).t(T(sd * 4, y, 2.2)) + tubo([(sd * 4 - 1.2, y + 2, 2.2), (sd * 4 + 1.2, y + 2, 2.2)], .26, 6, 'metallo', OTTONE)))
def fornello(r=4.4): # a gas burner sunk in its iron plate; the flames are the game's
    R = tornio([(r * .52, 0), (r * .52, .34), (r * .40, .42), (r * .36, .30), (r * .32, .52), (.02, .56)], 20, 'liscio', (.10, .10, .11), 40) + cerchio(r * .98, .16, 26, 'liscio', (.05, .05, .055), 6).t(T(0, .30, 0) @ RX(PI / 2))
    for i in range(8): a = i * PI / 4; R += cubo(.34, .34, r * .52, 'liscio', (.045, .046, .05), 'XxYZz').t(RY(a) @ T(0, .24, r * .74))
    return V_(R)
# ---------- the room ----------
def cucina():
    R = Stanza('cucina', 3.4, 1024); le = (.60, .47, .38); A, B, C, D = (X0, Z0), (X0, Z1), (X1, Z1), (X1, Z0); PX = 61; g = np.random.default_rng(11); H = TOP - Y; bianco, crema = (.90, .90, .86), (.84, .76, .62)
    R.add(lastra(X0, X1, Z0, Z1, Y, 'lastre', (.70, .62, .54))); R.add(lastra(X0, X1, Z0, Z1, TOP, 'intonaco', (.62, .52, .38), False))
    for x in np.arange(X0 + 14, X1, 28.5): R.add(cubo(5.4, 6.4, Z1 - Z0, 'legno', le, 'Xxy').t(T(x, TOP - 6.4, (Z0 + Z1) / 2)))
    R.add(cubo(X1 - X0, 8, 7, 'legno', le, 'yZz').t(T((X0 + X1) / 2, TOP - 13.4, 958)))
    wi = [(FX - X0 - 20, FX - X0 + 20, Y + 33, Y + 72) for FX in (-172, -62)]; buB = [(PX - X0 - 17, PX - X0 + 17, Y, Y + 54), *wi]; buD = [(X1 + 272 - 17, X1 + 272 + 17, Y, Y + 48)]
    for a, b, bu in ((A, B, []), (B, C, buB), (C, D, []), (D, A, buD)):
        R.add(muro(a, b, Y, Y + 30, bu, 'piastrelle', bianco, 3, 'legno', le)); R.add(muro(a, b, Y + 30, Y + 44, bu, 'maiolica', (.96, .94, .90), 0)); R.add(muro(a, b, Y + 44, TOP, bu, 'intonaco', crema, 3, 'legno', le)); R.add(modanatura(a, b, Y + 44, REGOLO, 'legno', le, bu)); R.add(modanatura(a, b, Y, ZOCC, 'legno', (.40, .34, .30), bu, 2))
    # ---- windows over the sink, the storm outside
    for FX in (-172, -62):
        P = lungo(B, C, FX - X0, Y + 33); R.ripeti('finestra', finestra(40, 39, 4, 3, c=(.80, .76, .66)) + mantovana(46, (.62, .20, .14), 8).t(T(0, 41, 1.6)) + tenda(9, 40, 1, 'lino', (.86, .82, .74), 5, .45).t(T(-22, 0, 1.8)) + tenda(9, 40, -1, 'lino', (.86, .82, .74), 5, .45).t(T(22, 0, 1.8)), P); R.luce('area', (FX, Y + 52, Z1 + 2), (.8, .9, 1), 14000, g='m', dir=(0, -.2, -1), w=38, h=36)
        R.add(mobile(56 if FX < -100 else 80, 18, 17, 4 if FX < -100 else 6), lungo(B, C, FX - X0 + (52 if FX < -100 else 0), Y));
    R.luce('sole', (-100, 400, 1300), (1, 1, 1), 5.0, r=.03, g='m', dir=(-.18, -.62, -1)); R.add(lavello(46), lungo(B, C, -172 - X0, Y)); R.add(mobile(40, 18, 17, 3), lungo(B, C, -172 - X0 - 44, Y))
    # ---- the frames of the two doors
    P = lungo(D, A, X1 + 272, Y); R.add(stipite(34, 48, c=le), P); a = anta(16.9, 47.6, c=(.70, .58, .50), righe=(.42, .58), oblo=5.4); R.nodo('anta_d', a.t(RY(PI)), P @ T(17, 0, -1.5)); R.nodo('anta_s', a, P @ T(-17, 0, -1.5)); R.add(stipite(34, 54, c=le), lungo(B, C, PX - X0, Y))
    # ---- the dresser in front of the doors
    P = lungo(B, C, -276 - X0, Y); R.add(piattaia(), P); pi = piatto_in_piedi()
    for j, y in enumerate((24.2, 36.9, 48.9, 60.9)):
        for i in range(8):
            x = -39.5 + i * 11.3;
            if (i + j) % 4 == 3: R.ripeti('tazza', tazza(1.9), P @ T(x - 2, y, 5.2), P @ T(x + 2.6, y, 5.6)); R.ripeti('ciotola', ciotola(3.0), P @ T(x, y + 3.6, 5.0) @ RY(1)) if j == 0 else None
            else: R.ripeti('piatto', pi, P @ T(x, y + 4.7 * (1 if j else 1.02), 3.2) @ S(1.0 if j else 1.08))
    # ---- the stove at the end, its hood, the pots on it
    Q = lungo(C, D, Z1 - 922, Y); R.add(stufa(), Q); R.add(cappa(), Q @ T(0, 58, 0)); R.add(muro((-50, 0), (50, 0), 24, 58, [], 'maiolica', (1, .98, .94)).t(T(0, 0, .25) @ RY(PI)), Q)
    for x, r, h, c in ((-36, 6.2, 9, RAME), (-13, 5.0, 6.5, ARGENTO), (13, 5.6, 8, RAME), (36, 4.8, 6, (.62, .10, .08))): R.add(pentola(r, h, c), Q @ T(x, 24.5, 13) @ RY(.3 * x))
    for i, x in enumerate(np.linspace(-44, 44, 9)): R.ripeti('mestolo' if i % 2 else 'schiumarola', mestolo(9, 1.8) if i % 2 else mestolo(9, 2.0, OTTONE, True), Q @ T(x, 57.2, 31.4))
    for x in (-8.5, 8.5): R.luce('punto', (Q @ np.array([x, 9, 30, 1]))[:3], 0xff7a30, 2600, 2.0)
    R.luce('area', (Q @ np.array([0, 57, 14, 1]))[:3], CALDO, 5200, dir=(0, -1, 0), w=22, h=80)
    for sd, l in ((-1, 26), (1, 30)): R.add(mobile(l, 18, 17, 2), lungo(C, D, Z1 - 922 + sd * (52 + l / 2), Y)); R.add(pentola(4.2, 5, RAME), lungo(C, D, Z1 - 922 + sd * (52 + l / 2), Y + 18, 8))
    # ---- shelves with pans on the other walls
    for a, b, x, n in ((B, C, 306, 6), (D, A, 60, 6), (D, A, 150, 7), (D, A, 250, 7), (A, B, 80, 9)):
        P = lungo(a, b, x, Y + 60); w = n * 11 + 4; R.add(cubo(w, 1.4, 9, 'legno', le, 'XxYyZ', .2).t(T(0, 0, 4.5)), P); R.add(V_(tubo([(-w / 2 + 2, -2, 6), (w / 2 - 2, -2, 6)], .3, 6, 'metallo', OTTONE)), P)
        for i in range(n): xx = -w / 2 + 7.5 + i * 11; k = (i * 5 + x) % 3; R.ripeti('padella%d' % (k % 2), padella(4.6 if k % 2 else 3.7, 2.2, RAME if k % 2 else (.90, .52, .30), 8), P @ T(xx, -2.4, 5.2)); R.ripeti('brocca%d' % (i % 2), barattolo(2.6, 7.5, ((.24, .34, .46), (.80, .74, .60))[i % 2]), P @ T(xx, 1.4, 4.6))
    for x, n in ((60, 4), (150, 5), (250, 5)): R.add(mobile(n * 16, 18, 16, n, (.62, .70, .62)), lungo(D, A, x, Y)); R.add(sacco(4.4, 9), lungo(D, A, x + n * 8 + 6, Y, 7))
    # ---- the worktop the karts drive on: it winds from the doors to the pantry
    s0, s1 = 1048, 1474; T0, T1 = 1212, 1318; bo = (.70, .62, .54)
    for a, b, m, c in ((s0, 1186, 'tagliere', bo), (1186, T0, 'marmo', (.44, .50, .46)), (T0, T1, 'liscio', (.085, .088, .095)), (T1, 1342, 'marmo', (.44, .50, .46)), (1342, s1, 'tagliere', bo)): R.add(nastro(a, b, [(LB, 0), (-LB, 0)], m, c).luce(1.35))
    for sd in (1, -1):
        R.add(nastro(s0, s1, [(sd * LB + .9, -2.2), (sd * LB + .9, -.2), (sd * LB + .55, .16), (sd * LB - .5, .16), (sd * LB - .6, 0)][::1 if sd > 0 else 1], 'legno', (.66, .52, .42)) if sd > 0 else nastro(s0, s1, [(sd * LB + .6, 0), (sd * LB + .5, .16), (sd * LB - .55, .16), (sd * LB - .9, -.2), (sd * LB - .9, -2.2)], 'legno', (.66, .52, .42))); R.add(fianco(s0, s1, sd * (LB + .1), Y, 'legno_c', (.58, .66, .58)))
        for s in np.arange(s0 + 6, s1 - 2, 10.4): h = via(s); p = su(s, sd * (LB + .15)); R.add(pannello(8.4, 11.5, 'legno_c', (.58, .66, .58)), T(p[0], Y + 9, p[2]) @ RY(h[3] + sd * PI / 2))
        R.add(nastro(T0, T1, [(sd * 13.2 + .35, .02), (sd * 13.2 + .35, .3), (sd * 13.2 - .35, .3), (sd * 13.2 - .35, .02)], 'metallo', OTTONE))
    fo = [(1228 + i * 25, (4.6, -4.6, 4.2, -4.2)[i]) for i in range(4)]; fb = fornello(4.8); [R.ripeti('fornello', fb, T(*su(s, u)) @ RY(via(s)[3])) for s, u in fo]
    # ---- on the worktop, along the two sides
    RO = [lambda i: barattolo(2.1, 5.6, ((.84, .78, .66), (.70, .16, .06), (.34, .20, .09), (.86, .66, .20))[i % 4]), lambda i: ciotola(2.5) + Pz(q for a in range(5) for q in uovo().t(T(math.sin(a * 1.26) * 1.05, 1.5, math.cos(a * 1.26) * 1.05) @ RZ(.6))) + uovo().t(T(0, 2.2, 0)), lambda i: basilico(1.8, i), lambda i: orcio(1.9), lambda i: Pz(q for a in range(3) for q in pomodoro().t(T(math.sin(a * 2.1) * 1.3, 0, math.cos(a * 2.1) * 1.3) @ RY(a))) + pomodoro(1.05).t(T(0, 1.7, 0)), lambda i: ceppo(), lambda i: latte().t(T(-1, 0, -1)) + limone().t(T(1.3, 0, .6)) + limone().t(T(.2, 0, 2.0) @ RY(1)), lambda i: macinino().t(T(-.9, 0, 0)) + macinino((.80, .66, .46)).t(T(1.3, 0, .7) @ S(.86)), lambda i: cipolla().t(T(-1, 0, 0)) + cipolla(1.1, (.52, .12, .20)).t(T(1.3, 0, .6)) + cipolla(.9, (.84, .76, .62)).t(T(.2, 0, -1.8)), lambda i: bottiglia(8.4, 1.0, (.30, .34, .05), (.84, .80, .66)).t(T(-.8, 0, 0)) + bottiglia(7.2, .9, (.24, .05, .03), (.80, .74, .58)).t(T(1.3, 0, .9))]
    for sd in (1, -1):
        for i, s in enumerate(np.arange(1066, 1470, 8.8)):
            if T0 - 3 < s < T1 + 3: continue
            j = (i * 3 + (4 if sd > 0 else 0)) % len(RO); R.ripeti('cosa%d' % j, RO[j](j), T(*su(s, sd * 12.2)) @ RY(via(s)[3] + i * 1.3))
    for s, u in ((1120, -21), (1176, 21), (1352, 21), (1396, -21)): pass
    # ---- lamps over the worktop
    la = lampada(24)
    for s, u in ((1084, 0), (1140, 0), (1196, 0), (1256, 0), (1316, 0), (1372, 0), (1428, 0)): p = su(s, u); R.ripeti('lampada', la, T(p[0], TOP - 6, p[2])); R.luce('punto', (p[0], TOP - 36.5, p[2]), CALDO, 26000, 3.0); R.luce('area', (p[0], TOP - 36.8, p[2]), CALDO, 9000, dir=(0, -1, 0), w=9, h=9)
    R.luce('area', ((X0 + X1) / 2, TOP - 8, 926), CALDO, 26000, dir=(0, -1, 0), w=60, h=400)
    # ---- hams, sausages and garlic from the beam
    ap = [prosciutto(), salame(), aglio(), salame(7, 1.2)]
    for i, x in enumerate(np.arange(X0 + 40, X1 - 26, 13.5)): R.ripeti('appeso%d' % (i % 4), ap[i % 4], T(x, TOP - 13.4, 958) @ RY(.4 * i))
    # ---- the pantry: a low room of planks and shelves
    U0, U1, W0, W1, PT = 14, 134, 1010, 1116, Y + 66; a, b, c, d = (U0, W0), (U0, W1), (U1, W1), (U1, W0); st = (.66, .56, .44); bo = [(W1 - 1085 - 13, W1 - 1085 + 13, Y, YB + 27)]
    R.add(lastra(U0, U1, W0, W1, Y, 'lastre', (.60, .52, .46))); R.add(lastra(U0, U1, W0, W1, PT, 'assi', (.62, .52, .42), False))
    for x in np.arange(U0 + 10, U1, 20): R.add(cubo(4.4, 5, W1 - W0, 'legno', le, 'Xxy').t(T(x, PT - 5, (W0 + W1) / 2)))
    for p, q, bu in ((a, b, []), (b, c, []), (c, d, bo), (d, a, [(U1 - PX - 17, U1 - PX + 17, Y, Y + 54)])): R.add(muro(p, q, Y, PT, bu, 'pietra', st, 3, 'pietra', st))
    R.add(nastro(1470, 1578, [(11.6, 0), (-11.6, 0)], 'assi', (.78, .72, .65)).luce(1.35)); [R.add(fianco(1474, 1578, sd * 11.6, YB - 2.2, 'legno', le)) for sd in (1, -1)]
    for s in range(1484, 1572, 17):
        for u in (-10, 10): p = su(s, u); R.add(cubo(2.2, YB - Y - 1, 2.2, 'legno', le, 'XxZz').t(T(p[0], Y, p[2]) @ RY(via(s)[3])))
    def scaffale(M, w, mani, k0): # shelves full of jars
        R.add(Pz(q for y in (6, 18.6, 31, 43) for q in cubo(w, 1.2, 9, 'legno', le, 'XxYyZ', .15).t(T(0, y, 4.8))) + Pz(q for x in np.linspace(-w / 2 + 1, w / 2 - 1, max(2, round(w / 26) + 1)) for q in cubo(1.5, 52, 9, 'legno', le, 'XxZ').t(T(x, 0, 4.6))), M)
        for j, y in enumerate((7.2, 19.8, 32.2, 44.2)):
            x = -w / 2 + 4.4; i = k0 + j
            while x < w / 2 - 3.4:
                k = i * 7 % 6; rr = (2.5, 2.0, 2.9, 2.2, 2.6, 3.4)[k];
                if k < 5: R.ripeti('vaso%d' % k, barattolo(rr, (7.4, 9, 5.8, 6.6, 8.4)[k], ((.72, .18, .07), (.84, .64, .20), (.80, .76, .62), (.34, .42, .12), (.42, .10, .16))[k], (.62, .44, .26) if k % 2 else (.80, .78, .74)), M @ T(x + rr, y, 4.9))
                else: R.ripeti('forma', formaggio(3.4, 3.2, fetta=False), M @ T(x + rr, y, 4.9), M @ T(x + rr, y + 3.2, 4.9))
                x += rr * 2 + 1.0; i += 1
    scaffale(lungo(a, b, 52, Y), 96, 0, 1); scaffale(lungo(b, c, 58, Y), 104, 0, 3); scaffale(lungo(c, d, 78, Y), 50, 0, 2)
    for i, (x, z) in enumerate(((44, 1030), (52, 1062), (70, 1086), (92, 1100), (98, 1046), (112, 1060), (84, 1026), (34, 1086))): R.ripeti('appeso%d' % (i % 4), ap[i % 4], T(x, PT - 5, z) @ RY(i))
    for x, z, r in ((98, 1040, 5.6), (110, 1034, 5), (100, 1026, 4.6), (28, 1098, 5.2)): R.add(sacco(r, r * 2.2), T(x, Y, z) @ RY(x))
    for x, z in ((94, 1062), (116, 1056)): R.add(V_(tornio([(5, 0), (6, 6), (6.2, 9), (6, 12), (5, 18), (4.6, 18), (4.6, 17), (.02, 17)], 18, 'legno', le)) + V_(Pz(q for y, r in ((2.4, 5.5), (15.4, 5.55)) for q in cerchio(r, .3, 18, 'metallo', GHISA, 5).t(T(0, y, 0) @ RX(PI / 2)))), T(x, Y, z))
    # ---- the secret door to the slide: a beam round the hole and two leaves of boards (nodes: the game opens them when the first kart comes)
    Q = lungo(c, d, W1 - 1085, YB); R.add(cubo(2.6, 28, 3, 'legno', le, 'XxZ').t(T(-14.2, -1, 1)) + cubo(2.6, 28, 3, 'legno', le, 'XxZ').t(T(14.2, -1, 1)) + cubo(33, 3, 3.6, 'legno', le, 'XxYyZ', .3).t(T(0, 27, 1.2)), Q); bt = anta_botola(12.9, 27.2); R.nodo('botola_d', bt.t(RY(PI)), Q @ T(13, -.5, -1.4)); R.nodo('botola_s', bt, Q @ T(-13, -.5, -1.4))
    for x, z in ((58, 1040), (92, 1076)): R.ripeti('lampada', la, T(x, PT - 3, z)); R.luce('punto', (x, PT - 33.5, z), CALDO, 13000, 3.0); R.luce('area', (x, PT - 33.8, z), CALDO, 4000, dir=(0, -1, 0), w=9, h=9)
    R.luce('area', (74, PT - 6, 1062), CALDO, 6000, dir=(0, -1, 0), w=90, h=90)
    R.dati = dict(fornelli=fo, stufa=[round(float(q), 2) for q in (Q @ np.array([0, 0, 0, 1]))[:3]]); R.box = [X0, Y, Z0, X1, TOP, Z1]; R.sa, R.sp = 1040, 12; R.sonde = [su(s, 0, 1.8) for s in range(1040, 1600, 12)]; R.pano = [(-110, YB + 8, 922)]
    R.viste = [(1062, 'tutto'), (1120, 'tutto'), (1200, 'tutto'), (1300, 'tutto'), (1420, 'tutto'), (1500, 'tutto')]; R.k = .9; R.forza = .45; return R
