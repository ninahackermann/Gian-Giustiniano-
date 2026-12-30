# The start: a garden at night after the rain. A path of wet flagstones between lanterns, roses and box hedges, two stone cockatiels on guard, the front of the villa with its lit windows (somebody is looking out), and the great door.
from mobili import *
from s_cantina import MATT, PIE
Y0, Y, ZF = 76, 80, 180; FA, BI, ERBA, BOX = (.60, .50, .40), (.80, .76, .68), (.045, .085, .035), (.040, .085, .032); FERRO = (.10, .10, .11)
def siepe(L=26, h=22, d=13, seme=1): # a box hedge: a dark body and hundreds of small leaves that catch the light
    g = np.random.default_rng(seme); R = cubo(L, h - 1, d - 1.2, 'opaco', tuple(q * .5 for q in BOX), 'XxYZz', 1.2).luce('v'); V, F, C = [], [], []
    def foglia_(p, n): # one leaf: two triangles, bent along the middle
        n = n + g.normal(0, .55, 3); n /= np.linalg.norm(n); a = np.cross(n, g.normal(0, 1, 3)); a /= np.linalg.norm(a); b = np.cross(n, a); l, w = g.uniform(.95, 1.6), g.uniform(.42, .66); i = len(V); V.extend([p - a * l, p + b * w + n * .18, p + a * l, p - b * w + n * .18]); F.append([i, i + 3, i + 2, i + 1] if np.dot(np.cross(-b, a), n) > 0 else [i, i + 1, i + 2, i + 3]); k = g.uniform(.65, 1.5); C.extend([[BOX[0] * k * g.uniform(.8, 1.3), BOX[1] * k, BOX[2] * k * .9]] * 4)
    for ax, o, area in ((0, 1, h * d), (0, -1, h * d), (1, 1, L * d), (2, 1, L * h), (2, -1, L * h)):
        for i in range(int(area * .62)):
            p = np.array([g.uniform(-L / 2, L / 2), g.uniform(.3, h), g.uniform(-d / 2, d / 2)]); n = np.zeros(3); n[ax] = o; p[ax] = (o * (L / 2 if ax == 0 else d / 2) if ax != 1 else h) + g.uniform(-.5, .5) * (1 if ax != 1 else .8); foglia_(p, n)
    return R + V_(Pz([Patch(np.array(V), np.array(F), np.zeros((len(V), 2)), 'opaco', np.array(C), np.zeros((len(V), 2)))]))
def bosso(r=6, seme=1, coda=True): # a ball of box on a short trunk in a stone vase
    g = np.random.default_rng(seme); cy = 17 + r * .2; R = V_(tornio([(3.6, 0), (3.6, .8), (2.4, 1.6), (2.2, 2.4), (4.0, 5.2), (5.0, 7.8), (5.4, 8.2), (5.4, 9.0), (4.6, 9.0), (.02, 8.4)], 18, 'liscio', PIE, 40) + tubo([(0, 8, 0), (.2, cy - r * .7, 0)], .6, 7, 'legno', (.40, .32, .25)) + sfera(r * .93, 14, 9, 'opaco', tuple(q * .5 for q in BOX)).t(T(0, cy, 0))); V, F, C = [], [], []
    for i in range(int(4 * PI * r * r * .62)):
        n = g.normal(0, 1, 3); n /= np.linalg.norm(n); p = np.array([0, cy, 0]) + n * r * g.uniform(.95, 1.06); n = n + g.normal(0, .5, 3); n /= np.linalg.norm(n); a = np.cross(n, g.normal(0, 1, 3)); a /= np.linalg.norm(a); b = np.cross(n, a); l, w = g.uniform(.9, 1.5), g.uniform(.4, .62); j = len(V); V.extend([p - a * l, p + b * w + n * .15, p + a * l, p - b * w + n * .15]); F.append([j, j + 3, j + 2, j + 1] if np.dot(np.cross(-b, a), n) > 0 else [j, j + 1, j + 2, j + 3]); k = g.uniform(.65, 1.5); C.extend([[BOX[0] * k * g.uniform(.8, 1.3), BOX[1] * k, BOX[2] * k * .9]] * 4)
    return R + V_(Pz([Patch(np.array(V), np.array(F), np.zeros((len(V), 2)), 'opaco', np.array(C), np.zeros((len(V), 2)))]))
def foglie(L): # many leaves in one piece, two bent triangles each: L = [(matrix, length, width, colour)]; a leaf lies along +z, its face up
    V, F, C = [], [], []
    for M, l, w, c in L: P = np.array([(0, 0, 0, 1), (w / 2, .12 * w, l * .45, 1), (0, -.10 * l, l, 1), (-w / 2, .12 * w, l * .45, 1)]) @ M.T; j = len(V); V.extend(P[:, :3]); F.append([j, j + 1, j + 2, j + 3]); C.extend([[q * .7 for q in c], c, [q * 1.25 for q in c], c])
    return Pz([Patch(np.array(V), np.array(F), np.zeros((len(V), 2)), 'opaco', np.array(C), np.zeros((len(V), 2)))])
def rosella(r, c): return tornio([(.05, -r * .7), (r, -r * .1), (r * .86, r * .42), (r * .66, r * .2)], 7, 'opaco', c, 60) + tornio([(r * .66, 0), (r * .5, r * .62), (r * .3, r * .3), (.02, r * .5)], 6, 'opaco', tuple(min(1, q * 1.2) for q in c), 60)
def ciuffo(seme=1, n=16, h=4.6): # a tuft of grass
    g = np.random.default_rng(seme); V, F, C = [], [], []
    for i in range(n):
        a, r = g.uniform(0, 6.28), g.uniform(0, 1.6); b, k, w = g.uniform(0, 6.28), h * g.uniform(.6, 1.15), g.uniform(.20, .34); p = np.array([math.sin(a) * r, 0, math.cos(a) * r]); d = np.array([math.sin(b), 0, math.cos(b)]); s = np.array([d[2], 0, -d[0]]) * w; t = g.uniform(.25, .75) * k; j = len(V); V.extend([p - s, p + s, p + d * t * .35 + s * .8 + (0, k * .6, 0), p + d * t * .35 - s * .8 + (0, k * .6, 0), p + d * t + (0, k, 0)]); F += [[j, j + 1, j + 2], [j, j + 2, j + 3], [j + 3, j + 2, j + 4]]; q = g.uniform(.7, 1.7); C.extend([[ERBA[0] * q * .55, ERBA[1] * q * .55, ERBA[2] * q * .5]] * 2 + [[ERBA[0] * q * 1.1, ERBA[1] * q * 1.1, ERBA[2] * q]] * 2 + [[ERBA[0] * q * 1.7, ERBA[1] * q * 1.6, ERBA[2] * q * 1.2]])
    return V_(Pz([Patch(np.array(V), np.array(F), np.zeros((len(V), 2)), 'opaco', np.array(C), np.zeros((len(V), 2)))]))
def roseto(seme=1, c=((.62, .04, .07), (.80, .20, .26), (.86, .80, .70))): # a rose bush
    g = np.random.default_rng(seme); R = Pz(); FO = []
    for i in range(9):
        a, r, h = g.uniform(0, 6.28), g.uniform(1.0, 4.2), g.uniform(6, 11.5); p = np.array([math.sin(a) * r, h, math.cos(a) * r]); R += tubo([(p[0] * .2, 0, p[2] * .2), (p[0] * .7, h * .55, p[2] * .7), tuple(p)], .16, 4, 'opaco', (.10, .14, .05), False); R += rosella(g.uniform(1.0, 1.5), c[g.integers(len(c))]).t(T(*p) @ RY(a) @ RX(g.uniform(.1, .7)))
        for k in range(9): t = g.uniform(.25, .95); b = g.uniform(0, 6.28); FO.append((T(p[0] * t, h * t, p[2] * t) @ RY(b) @ RX(g.uniform(-.7, .3)), 2.2, 1.0, (BOX[0] * g.uniform(.9, 1.7), BOX[1] * g.uniform(.9, 1.6), BOX[2])))
    return V_(R + foglie(FO))
def lampioncino(h=15): # a low iron lantern beside the path
    R = tornio([(1.7, 0), (1.7, .5), (.8, 1.2), (.5, 2.2), (.42, h * .55), (.75, h * .60), (.42, h * .66), (.4, h - 1), (1.5, h - .4), (1.9, h), (.02, h)], 12, 'metallo', FERRO, 40); n = 6; r0, r1, hh = 1.7, 2.6, 5.6
    for i in range(n): a, b = 2 * PI * i / n, 2 * PI * (i + 1) / n; R += tubo([(math.sin(a) * r0, h, math.cos(a) * r0), (math.sin(a) * r1, h + hh, math.cos(a) * r1)], .17, 4, 'metallo', FERRO, False); R += pelle([[(math.sin(a) * r1 * 1.2, h + hh, math.cos(a) * r1 * 1.2), (math.sin(b) * r1 * 1.2, h + hh, math.cos(b) * r1 * 1.2)], [(math.sin(a) * .5, h + hh + 2.2, math.cos(a) * .5), (math.sin(b) * .5, h + hh + 2.2, math.cos(b) * .5)]], 'metallo', FERRO)
    vetri = tornio([(r0 * .84, h + .1), (r1 * .84, h + hh - .1)], n, 'liscio', (1, 1, 1), 10).luce(E_((1.0, .58, .22), .9)); return V_(R + cerchio(r1 * 1.05, .2, n, 'metallo', FERRO, 4).t(T(0, h + hh, 0) @ RX(PI / 2)) + sfera(.5, 8, 6, 'metallo', FERRO).t(T(0, h + hh + 2.6, 0))) + vetri + candela(2.8, .55).t(T(0, h, 0))
def chiocciola(): # a snail out for a walk after the rain
    t = np.linspace(0, 2 * PI * 2.6, 46); r = .30 * np.exp(.135 * t); P = [(0.25 * math.sin(k * .5), 3.0 + math.sin(-k) * q * .9, math.cos(-k) * q * .9 - .3) for k, q in zip(t, r)]; sh = tubo(P, [q * .62 for q in r], 10, 'liscio', (.52, .32, .16)); C = np.array([[.52, .32, .16], [.74, .55, .32]]); [setattr(p, 'c', C[(np.arange(len(p.v)) // 11 // 2 % 2)]) for p in sh if len(p.v) > 40]; c = (.58, .46, .34)
    return V_(sh + tubo([(0, .35, -4.2), (0, .7, -2), (0, .85, 1), (0, 1.2, 3.2), (0, 2.4, 4.6), (0, 2.9, 5.1)], [.15, .75, .95, .85, .7, .45], 10, 'liscio', c) + Pz(q for sd in (1, -1) for q in tubo([(sd * .3, 2.9, 4.9), (sd * .8, 4.5, 5.6)], .13, 5, 'liscio', c) + sfera(.28, 8, 6, 'liscio', (.05, .04, .04)).t(T(sd * .8, 4.6, 5.65))))
def ombrello(c, h=19): # a wet umbrella, closed
    return V_(tornio([(.12, 0), (.16, 1.6), (.9, 3.4), (1.25, 6), (1.05, 11), (.42, 14), (.02, 14.1)], 14, 'velluto', c, 60) + tubo([(0, 13.8, 0), (0, h, 0), (0, h + 1.2, .5), (0, h + 1.3, 1.6), (0, h + .4, 2.2), (0, h - .5, 2.0)], .3, 7, 'legno_c', (.60, .42, .26)))
def busta(): # the invitation: an envelope with a seal of red wax, and on it a crest
    R = piano((-7, 0, 0), (14, 0, 0), (0, 9.4, 0), 'liscio', (.86, .80, .66)) + piano((7, 0, -.12), (-14, 0, 0), (0, 9.4, 0), 'liscio', (.80, .74, .60)); 
    for a, b in (((-7, 9.4), (0, 4.0)), ((7, 9.4), (0, 4.0)), ((-7, 0), (-1.2, 4.7)), ((7, 0), (1.2, 4.7))): R += tubo([(a[0], a[1], .06), (b[0], b[1], .06)], .09, 4, 'opaco', (.56, .48, .36), False)
    t = np.linspace(0, 2 * PI, 23); R += pelle([[(math.sin(a) * r * (1 + .06 * math.sin(5 * a)), 4.2 + math.cos(a) * r * (1 + .06 * math.sin(7 * a + 1)), z) for a in t] for r, z in ((1.9, .02), (1.85, .45), (1.4, .5), (1.3, .36), (.01, .36))][::-1], 'liscio', (.46, .02, .03)); 
    for a in (-.5, 0, .5): R += foglia(1.5, .5, (.62, .06, .06), 'liscio').t(T(0, 3.5, .5) @ RZ(a) @ RX(-PI / 2 + .1))
    return V_(R)
def finestra_villa(w, h, luce=1.0, persiane=True): # a lit window seen from outside: stone frame, bars, warm glass, curtains inside, shutters
    R = piano((-w / 2, 0, .2), (w, 0, 0), (0, h, 0), 'liscio').luce(E_((1.0, .60, .24), .50 * luce)); te = (.74, .40, .18)
    for sd in (1, -1): R += Pz(q for i in range(3) for q in piano((sd * w * (.5 - .13 * i) - w * .055, 0, .32 + .1 * (i % 2)), (w * .11, 0, 0), (0, h, 0), 'opaco', te).luce(E_((.62, .22, .10), (.30 - .06 * i) * luce)))
    R += V_(Pz(q for i in (0, 1, 2) for q in cubo(.9, h, .7, 'legno', (.70, .62, .52), 'XxZ').t(T((i - 1) * w * .5 * .98, 0, .6))) + Pz(q for j in range(5) for q in cubo(w, .7, .7, 'legno', (.70, .62, .52), 'YyZ').t(T(0, h * j / 4 - .35, .6)))); fr = V_(cornicetta(w + .4, h + .4, [(0, 0), (.1, 1.6), (2.4, 1.9), (3.0, 1.2), (3.2, 0)], 'opaco', BI).t(T(0, h / 2, 0)) + cubo(w + 10, 1.8, 4.4, 'opaco', BI, 'XxYyZ', .3).t(T(0, -4.6, 1.6)) + cubo(w + 9, 2.6, 3.4, 'opaco', BI, 'XxYyZ', .4).t(T(0, h + 4.2, 1.2))); R += fr
    if persiane:
        for sd in (1, -1): q = cubo(w * .5, h + 1, .8, 'legno', (.12, .20, .17), 'XxYyZ') + Pz(z for i in range(int(h / 2.2)) for z in cubo(w * .5 - 2.4, .9, .5, 'legno', (.17, .27, .23), 'YyZ').t(T(0, 1.8 + i * 2.2, .55) @ RX(.5))); R += V_(q.t(T(sd * (w * .75 + 3.6), -.5, 1.0)))
    return R
def sagoma_misteriosa(): # who is it behind the curtains? a cockatiel with a top hat, all shadow
    P = [(-4.6, 0), (-4.8, 6), (-4.2, 11), (-3.0, 14), (-3.2, 17), (-2.7, 19.6), (-4.4, 19.8), (-4.4, 20.6), (-2.6, 20.6), (-2.4, 26.4), (2.4, 26.4), (2.6, 20.6), (4.4, 20.6), (4.4, 19.8), (3.0, 19.6), (3.4, 18.0), (4.7, 16.6), (4.4, 15.4), (3.2, 15.8), (2.9, 14), (4.0, 11), (4.6, 6), (4.5, 0)]; c = (0, 9, 0); R = Pz()
    for a, b in zip(P, P[1:] + P[:1]): R += pelle([[(*b, 0), (*a, 0)], [c, c]], 'opaco', (.012, .008, .008))
    return R.luce(E_((.030, .012, .010), .4))
def giardino():
    R = Stanza('giardino', 1.6, 1024); W0, W1 = -190, 176; ZI = -96
    # ---- the path, its kerbs, the lawn
    R.add(nastro(-96, 112, [(13, 0), (-13, 0)], 'bagnate', (.80, .82, .88)).luce(1.6)); 
    for sd in (1, -1): R.add(nastro(-96, 104, [(sd * 14 + 1.1, .2), (sd * 14 + .9, 1.3), (sd * 14 - .9, 1.3), (sd * 14 - 1.1, .2)], 'pietra', PIE).luce('v'))
    R.add(lastra(W0, -14.6, ZI, 104, Y0 - .2, 'opaco', ERBA).luce(.5)); R.add(lastra(14.6, W1, ZI, 104, Y0 - .2, 'opaco', ERBA).luce(.5))
    g = np.random.default_rng(4); M = [[], [], []]
    for i in range(760): sd = 1 if i % 2 else -1; u = 16 + abs(g.normal(0, 1)) * 9; z = g.uniform(-60, 103); (M[i % 3].append(T(sd * u, Y0 - .2, z) @ RY(g.uniform(0, 6.28)) @ S(g.uniform(.7, 1.25))) if u < 62 else None)
    for k in range(3): R.ripeti('ciuffo%d' % k, ciuffo(k + 1), *M[k])
    for i in range(70): sd = 1 if i % 2 else -1; R.ripeti('sasso%d' % (i % 3), V_(sfera(1.0, 9, 6, 'liscio', ((.42, .40, .38), (.55, .52, .47), (.33, .33, .36))[i % 3]).t(S(1.3, .62, 1))), T(sd * (15.6 + abs(g.normal(0, 1.4))), Y0 + .1, g.uniform(-50, 104)) @ RY(g.uniform(0, 6)) @ S(g.uniform(.5, 1.3)))
    # ---- lanterns, roses, balls of box, hedges, statues
    la = lampioncino()
    for z in (-28, 8, 44, 80):
        for sd in (1, -1): p = (sd * 17.6, Y0, z); R.ripeti('lampioncino', la, T(*p)); R.luce('punto', (p[0], Y0 + 18.4, z), FIAMMA, 9000, .9)
    for i, z in enumerate((-46, -10, 26, 62, 95)):
        for sd in (1, -1): R.ripeti('roseto%d' % ((i + (sd > 0)) % 3), roseto((i + (sd > 0)) % 3 + 1, (((.62, .04, .07), (.72, .10, .14)), ((.86, .80, .70), (.90, .84, .60)), ((.80, .28, .34), (.88, .62, .56)))[(i + (sd > 0)) % 3]), T(sd * 21.5, Y0, z) @ RY(i * 1.3)); R.ripeti('roseto%d' % ((i + (sd > 0) + 1) % 3), roseto(1), T(sd * 27, Y0, z + 17) @ RY(i * 2.1))
    si = siepe()
    for z in np.arange(-78, 100, 26): [R.ripeti('siepe', si, T(sd * 43, Y0 - .4, z + 13) @ RY(PI / 2)) for sd in (1, -1)]
    for i, z in enumerate((-20, 34, 88)): [R.ripeti('bosso', bosso(), T(sd * 31, Y0, z)) for sd in (1, -1)]
    # ---- the fountain on the left, a snail on the kerb, the wall and the gate behind the start
    F_ = T(86, Y0, 20); R.add(V_(tornio([(27, 0), (27, 1.2), (25.6, 1.8), (25.6, 7.2), (27.4, 8.0), (27.4, 9.4), (24.4, 9.4), (24.2, 6.4)], 40, 'pietra', PIE, 40) + tornio([(4.6, 6), (4.2, 8), (2.6, 11), (3.2, 20), (13, 23.4), (13.4, 24.6), (12, 24.6), (.02, 22.8)], 28, 'pietra', PIE, 40) + statua(22, 'pietra', (.9, .87, .8)).t(T(0, 24, 0))) + V_(disco(24.4, 40, 'vetro', (.05, .07, .09), 7.4) + disco(12, 24, 'vetro', (.05, .07, .09), 24.0)), F_)
    R.add(chiocciola().t(S(1.15)), T(14, Y0 + 1.35, 66) @ RY(.25)); R.add(chiocciola().t(S(.8)), T(-14, Y0 + 1.35, 22) @ RY(PI - .3))
    for a, b in (((W0, ZI), (-24, ZI)), ((24, ZI), (W1, ZI))): R.add(muro(b, a, Y0 - 1, Y0 + 44, [], 'pietra', MATT).luce(.4)) if 0 else R.add(piano((a[0], Y0 - 1, ZI), (b[0] - a[0], 0, 0), (0, 45, 0), 'pietra', MATT).luce(.5))
    for sd in (1, -1): R.add(V_(cubo(11, 58, 11, 'pietra', PIE, 'XxYZz', .5) + cubo(14, 3, 14, 'pietra', BI, 'XxYyZz', .6).t(T(0, 58, 0)) + sfera(5, 16, 10, 'pietra', PIE).t(T(0, 66, 0))), T(sd * 25, Y0 - 1, ZI + 2)); R.add(V_(Pz(q for i in range(7) for q in tubo([(sd * (3 + i * 2.7), 0, 0), (sd * (3 + i * 2.7), 46 - i * 2.2 * 0 - abs(i - 3) * 1.2, 0)], .5, 5, 'metallo', FERRO, False) + tornio([(.02, 0), (.9, .8), (.02, 3)], 6, 'metallo', ORO).t(T(sd * (3 + i * 2.7), 46 - abs(i - 3) * 1.2, 0))) + cubo(20, 1.2, 1, 'metallo', FERRO, 'XxYyZz').t(T(sd * 11, 8, 0)) + cubo(20, 1.2, 1, 'metallo', FERRO, 'XxYyZz').t(T(sd * 11, 38, 0))), T(0, Y0, ZI + 2))
    # ---- the steps, the ramp with its carpet, the porch
    R.add(nastro(104, 180.5, [(12.2, 0), (-12.2, 0)], 'pietra', PIE).luce(1.2)); R.add(nastro(116, 180, [(9.8, .07), (-9.8, .07)], 'tappeto', larga=19.6).luce(1.8))
    for k in range(4):
        z = 112 + 12 * k; y = Y0 + k + 1
        for sd in (1, -1): x0, x1 = (12.2, 74) if sd > 0 else (-74, -12.2); z1 = z + 12 if k < 3 else ZF; R.add(piano((x0, y, z1), (x1 - x0, 0, 0), (0, 0, z - z1), 'pietra', BI).luce(.9)); R.add(piano((x1, y - 1, z), (x0 - x1, 0, 0), (0, 1, 0), 'pietra', BI).luce('v')); R.add(piano((sd * 74, y - 1, z if sd < 0 else ZF), (0, 0, (ZF - z) * (1 if sd < 0 else -1)), (0, 1, 0), 'pietra', BI).t(np.eye(4)).luce('v'))
    for sd in (1, -1):
        R.add(lastra(*((74, W1) if sd > 0 else (W0, -74)), 104, ZF, Y0 - .2, 'opaco', ERBA).luce(.4)); R.add(lastra(*((14.6, 74) if sd > 0 else (-74, -14.6)), 104, 112.2, Y0 - .2, 'pietra', BI).luce(.6)); x = sd * 13.9
        R.add(V_(cubo(3.6, 7.4, 62, 'pietra', PIE, 'XxYZz', .3).t(T(x, Y0 - .4, 135)) + cubo(4.6, 1.2, 63, 'pietra', BI, 'XxYyZz', .3).t(T(x, Y0 + 6.6, 135)) + cubo(8.4, 15, 8.4, 'pietra', PIE, 'XxYZz', .4).t(T(sd * 17, Y0, 104)) + cubo(9.8, 1.6, 9.8, 'pietra', BI, 'XxYyZz', .4).t(T(sd * 17, Y0 + 14.6, 104)))); R.add(statua(23, 'pietra', (.92, .88, .80)), T(sd * 17, Y0 + 16, 104) @ RY(PI - sd * .12))
        for z in (128, 152): p = (sd * 13.9, Y0 + 7.8, z); R.ripeti('lanternina', lampioncino(3.0), T(*p)); R.luce('punto', (p[0], p[1] + 6.4, z), FIAMMA, 5200, .8)
    CP = 60 # the columns of the porch, its ceiling, its lantern
    for x in (-62, -27, 27, 62): R.ripeti('colonna', V_(colonna(CP, 3.3, 'pietra', BI, 18)), T(x, Y, 156)); 
    R.add(lastra(-70, 70, 148, ZF, Y + CP, 'intonaco', (.74, .68, .58), False)); R.add(V_(cornice([(0, 0), (.8, .5), (.8, 3.4), (1.8, 4.4), (1.8, 6.4), (3.4, 8.2), (3.4, 9.6), (0, 9.6)], [(70, Y + CP, ZF), (70, Y + CP, 148), (-70, Y + CP, 148), (-70, Y + CP, ZF)], 'pietra', BI))); R.add(lastra(-73, 73, 145, ZF, Y + CP + 9.6, 'pietra', PIE).luce(.4)); ba = balaustro(13, BI); R.ripeti('balaustro', ba, *[T(x, Y + CP + 9.6, 147) for x in np.arange(-70, 71, 5)]); R.add(corrimano([(72, Y + CP + 9.6, 147), (-72, Y + CP + 9.6, 147)], 13, 'pietra', BI))
    R.add(lampioncino(3).t(S(2.6)), T(0, Y + CP - 26, 158)); R.add(V_(tubo([(0, Y + CP - 26 + 29, 158), (0, Y + CP, 158)], .3, 5, 'metallo', FERRO, False))); R.luce('punto', (0, Y + CP - 13, 158), FIAMMA, 42000, 3)
    # ---- the front of the house: stone below, plaster above, windows, ivy, the door
    fi = [(-w, w, y0, y1) for w, y0, y1 in ()]; A, B = (W0, ZF), (W1, ZF); xs = (-132, -92, -50, 50, 92, 132); bu = [(-W0 - 17, -W0 + 17, Y, Y + 50)]; R.add(muro(A, B, Y0 - 1, Y0 + 14, bu, 'pietra', MATT, 6, 'pietra', PIE)); R.add(muro(A, B, Y0 + 14, 268, bu, 'intonaco', FA, 6, 'pietra', PIE)); R.add(modanatura(A, B, 150, [(0, 0), (1.4, .6), (1.4, 3.4), (2.4, 4.6), (0, 4.6)], 'pietra', BI, [], 8)); R.add(modanatura(A, B, 258, [(0, 0), (1.4, .8), (2.6, 4.2), (5.4, 6), (5.4, 9), (0, 9)], 'pietra', BI, [], 8))
    for i, x in enumerate(xs):
        for y, h, l in ((Y + 13, 42, (0, .8, 1, 1, .9, .5)[i]), (166, 46, (.7, 0, .5, .8, 0, .9)[i])): P = lungo(A, B, x - W0, y); R.ripeti('finestra%d' % round(l * 10), finestra_villa(20, h if h == 42 else 42, l), P); (R.luce('area', (P @ np.array([0, h / 2, 5, 1]))[:3], (1.0, .62, .28), 7000 * l, dir=(0, -.25, -1), w=18, h=h - 4) if l else None)
    P = lungo(A, B, -W0, 160); R.ripeti('finestra10', finestra_villa(20, 42, 1), P @ T(0, 6, 0)); R.luce('area', (P @ np.array([0, 27, 5, 1]))[:3], (1.0, .62, .28), 7000, dir=(0, -.25, -1), w=18, h=38)
    R.nodo('ombra', sagoma_misteriosa().t(S(1.12)), lungo(A, B, 50 - W0, Y + 13.4, .30)); O = lungo(A, B, -W0, Y); OP = lungo(B, A, W1, Y) # OP: the frame of the doors (the game turns them), seen from the hall; R.add(stipite(34, 50, 'legno', (.62, .50, .40)), O); R.add(V_(cornicetta(47, 56, [(0, 0), (.2, 2.4), (3.2, 3.0), (4.2, 2.0), (4.6, 0)], 'pietra', BI).t(T(0, 27, 0))), O)
    a = anta(16.9, 49.6, c=(.34, .20, .15), righe=(.30, .20, .50)); ba_ = V_(cerchio(2.0, .38, 18, 'metallo', OTTONE, 7).t(T(0, -1.8, .9)) + sfera(1.2, 10, 7, 'metallo', OTTONE).t(T(0, .2, .6))); fuo = lambda sx: maniglia().t(T(sx * 15.4, 22, .45)) + (maniglia().t(T(sx * 15.4, 22, .45)) + ba_.t(T(sx * 8.4, 31, .5))).t(S(1, 1, -1)); R.nodo('porta_d', a + fuo(1), OP @ T(-17, 0, 1.4)); R.nodo('porta_s', a.t(T(-16.9, 0, 0)) + fuo(-1), OP @ T(17, 0, 1.4))
    for sd in (1, -1): p = (sd * 25.5, Y + 34, ZF - 5); R.add(lampioncino(1.2).t(S(1.7)), T(p[0], p[1] - 6, p[2])); R.add(V_(tubo([(p[0], p[1] - 6, ZF - .4), (p[0], p[1] - 8, ZF - 3), (p[0], p[1] - 6, p[2])], .5, 6, 'metallo', FERRO))); R.luce('punto', (p[0], p[1] + 2, p[2] - 1), FIAMMA, 12000, 1.4)
    for x, n, h in ((-108, 90, 120), (74, 70, 96), (112, 80, 140), (-72, 60, 80)): # ivy that climbs between the windows
        FO = []; g2 = np.random.default_rng(int(x + 500))
        for i in range(n * 5): t = g2.random() ** .8; y = Y0 + t * h; w = 9 * (1 - t * .6); xx = x + g2.normal(0, w * .5); FO.append((T(xx, y, ZF - .6 - g2.random() * 1.6) @ RY(PI + g2.normal(0, .5)) @ RX(1.15 + g2.normal(0, .3)) @ RY(g2.uniform(-.8, .8)), g2.uniform(2.6, 4.2), g2.uniform(2.0, 3.0), (BOX[0] * g2.uniform(.8, 1.6), BOX[1] * g2.uniform(.8, 1.5), BOX[2] * 1.1)))
        R.add(V_(foglie(FO)))
    # ---- before the door: the mat, the umbrellas of the six guests, the invitation somebody has dropped
    R.add(V_(tornio([(4.2, 0), (4.4, .6), (3.8, 1.2), (4.6, 11), (5.0, 11.4), (4.4, 11.6), (3.6, 2), (.02, 2)], 20, 'metallo', OTTONE, 40)), T(22, Y, 172)); [R.add(ombrello(c), T(22 + math.sin(i * 1.05) * 2.2, Y + 1.6, 172 + math.cos(i * 1.05) * 2.2) @ RY(i * 1.05) @ RX(.12)) for i, c in enumerate(((.42, .05, .08), (.07, .16, .30), (.08, .22, .15), (.36, .24, .08), (.22, .10, .28), (.07, .07, .08)))]
    R.add(busta(), T(-21, Y, 170) @ RY(PI - .35) @ RX(-.22)); R.add(bosso(5.2, 3), T(-34, Y, 170)); R.add(bosso(5.2, 4), T(36, Y, 170))
    # ---- the moon behind the clouds, the sky
    R.ambiente = (.030, .040, .060); R.luce('sole', (200, 400, -300), (1, 1, 1), 2.4, r=.10, g='m', dir=(-.42, -.80, .52))
    R.box = [-60, Y0, ZI, 60, 210, ZF]; R.sa, R.sp = -60, 12; R.sonde = [su(s, 0, 1.8) for s in range(0, 192, 12)]; R.sa = 0; R.pano = [(0, Y0 + 14, 62)]; R.dati = dict(finestra=[50, Y + 13, ZF], fontana=[86, Y0, 20])
    R.viste = [(0, 'tutto'), (44, 'tutto'), (92, 'tutto'), (128, 'tutto'), ((36, 118, -40), (0, 110, 160), 'tutto'), ((-10, 92, 126), (12, 96, 176), 'tutto')]; R.k = 1.0; return R
