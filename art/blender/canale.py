# What stands along the canal and in the squares of the city that folds: the river boat with its striped awning, the rowing boat, the balustrade, the arch of the bridge, the quay, the
# golden cockatiel on its pedestal, the bench, the fountain, the flower bed. Executed by arredi.py: same tools, same sheet.
PIE, PIE2, LEGNO, LEGNO2 = h('#e6dac4'), h('#cdbda2'), h('#d6a669'), h('#8a5a3a'); VERDE, CRE, ROSSO, VETRO, ACQUA = h('#1f6a62'), h('#f2e8d3'), h('#b8372f'), V3(.30, .38, .42), V3(.50, .80, .84)
def faccia_(P, mat='m', c=(1, 1, 1), uv=None): # a flat convex shape, its corners counted anticlockwise as one sees them
    P = np.asarray(P, float); n = len(P); return Pz([Patch(P, np.array([[0, i, i + 1] for i in range(1, n - 1)]), np.asarray(uv if uv is not None else np.full((n, 2), .5), float), mat, c, np.zeros((n, 2)))])
def trave(pr, x0, x1, c, n=1, tappi=(1, 1)): # a length of moulding along x: profile [(z, y)] from the foot of the front, over the top, to the foot of the back
    R = Pz(); x = np.linspace(x0, x1, n + 1)
    for (z0, y0), (z1, y1) in zip(pr, pr[1:]): R += pelle([[(a, y0, z0) for a in x], [(a, y1, z1) for a in x]], 'm', c)
    for s, xx, t in ((-1, x0, tappi[0]), (1, x1, tappi[1])):
        if t: R += faccia_([(xx, y, z) for z, y in (pr if s < 0 else pr[::-1])][::-1], 'm', c)
    return R
def arco_(w, hh, k=6): a = np.linspace(0, PI, k + 1); return [(-w / 2, 0)] and [(w / 2, 0)] + [(w / 2 * math.cos(t), hh - w / 2 + w / 2 * math.sin(t)) for t in a] + [(-w / 2, 0)] # an arched opening, its foot at the origin
def vetro(w, hh, k=6, cor=None): # a window with a round top on the plane z = 0
    f = lambda q, z: [(x, y, z) for x, y in q]; return faccia_(f([(x * (1 + .22 / w), y * (1 + .11 / hh) - .05) for x, y in arco_(w, hh, k)], .035), 'm', CRE * 1.05 if cor is None else cor) + faccia_(f(arco_(w, hh, k), .055), 'globo', VETRO)
def scafo(L, B, bordo, righe, n, prua=.35, poppa=.30): # the skin of a hull: L long, B half its breadth, bordo(z) how high its side is, righe = [((how wide, height), (how wide, height), colour)]
    z = np.sin(np.linspace(-PI / 2, PI / 2, n + 1)); hb = np.maximum(.004, 1 - poppa * np.clip((-.45 - z) / .55, 0, 1) ** 2 - np.clip((z - .1) / .9, 0, 1) ** 2.1); X = np.concatenate([[0, -.45 * (1 - poppa) / .7], -hb, hb[::-1][1:], [.45 * (1 - poppa) / .7, 0]]); Z = np.concatenate([[-1.06, -1.045], z, z[::-1][1:], [-1.045, -1.06]]); Y = bordo(Z); riga = lambda f, y: np.stack([X * B * f, np.broadcast_to(y, X.shape), Z * L / 2 + prua * np.broadcast_to(y, X.shape) * sm(.55, 1, Z)], 1); R = Pz()
    for (fa, ya), (fb, yb), c in righe: R += pelle(np.array([riga(fa, ya(Y)), riga(fb, yb(Y))]), 'm', c)
    return R, riga, Y, z, hb
def ponte_(riga, Y, giu, f, c, n): # the deck inside the hull, and the inner side of its edge
    P = riga(f, Y - giu); m = len(P); k = n + 1; a, b = P[2:2 + k], P[2 + k - 1:2 + 2 * k - 1][::-1]; R = pelle(np.array([[b[i] * (1 - t) + a[i] * t for t in (0, .33, .67, 1)] for i in range(k)]), 'm', c); R += faccia_([P[2], P[1], P[0], P[-2], P[-3]][::-1], 'm', c); return R + pelle(np.array([riga(f, Y)[::-1], P[::-1]])[::-1], 'm', CRE * .94)
def tela(x, z0, z1, y, su, n, c, k=6, orlo=.34, sotto=True): # an awning: n stripes one after the other, arched from side to side, with its scalloped edge
    R = Pz(); X = np.linspace(x, -x, k + 1); yy = lambda a: y + su * (1 - (a / x) ** 2); q = np.linspace(z0, z1, n + 1)
    for i in range(n):
        a, b, t = q[i], q[i + 1], c[i % len(c)]; R += pelle([[(u, yy(u), a) for u in X], [(u, yy(u), b) for u in X]], 'm', t)
        if sotto: R += pelle([[(u, yy(u) - .03, b) for u in X[::2]], [(u, yy(u) - .03, a) for u in X[::2]]], 'm', t * .55)
        for s in (-1, 1): e = [(s * x, y, a), (s * x, y, b), (s * x, y - orlo * .62, b), (s * x, y - orlo, (a + b) / 2), (s * x, y - orlo * .62, a)]; R += faccia_(e if s < 0 else e[::-1], 'm', t * .95) + faccia_([(p[0] - s * .02, p[1], p[2]) for p in (e[::-1] if s < 0 else e)], 'm', t * .6)
    for s, zz in ((-1, z0), (1, z1)):
        for j in range(k): a, b = X[j], X[j + 1]; e = [(a, yy(a), zz), (b, yy(b), zz), (b, yy(b) - orlo * .62, zz), ((a + b) / 2, yy((a + b) / 2) - orlo, zz), (a, yy(a) - orlo * .62, zz)]; R += faccia_(e if s < 0 else e[::-1], 'm', c[j % len(c)] * .95)
    return R
def battello(l=False): # the river boat: 20 m long, 5.4 wide; the line of the water is y = 0, the bow looks at +z
    n = 9 if l else 18; bordo = lambda z: 1.15 + .55 * sm(.25, 1., z) + .18 * sm(-.6, -1.05, z); B = 2.7; K = lambda v: (lambda Y: Y * 0 + v); M = lambda v: (lambda Y: Y + v)
    R, riga, Y, z, hb = scafo(20, B, bordo, [((.78, K(-.7)), (.985, M(-.44)), VERDE), ((1.03, M(-.44)), (1.03, M(0)), CRE)] if l else [((.78, K(-.7)), (.94, K(.10)), VERDE * .72), ((.94, K(.10)), (.985, M(-.46)), VERDE), ((1.0, M(-.46)), (1.015, M(-.37)), ORO), ((1.015, M(-.37)), (1.03, M(0)), CRE)], n); R += ponte_(riga, Y, .24, .99, LEGNO, n)
    if not l: R += tubo(riga(1.03, Y), .075, 5, 'm', LEGNO2, False)
    # the cabin, round at the front, and its roof
    k = 3 if l else 6; a = np.linspace(0, PI, k + 1); via = [(0, -1.7), (-1.75, -1.7), (-1.75, .1), (-1.75, 1.9)] + [(-1.75 * math.cos(t), 3.5 + 1.25 * math.sin(t)) for t in a] + [(1.75, 1.9), (1.75, .1), (1.75, -1.7), (0, -1.7)]; an = lambda d, y: [(x * (1 + d / 1.75), y, .9 + (zz - .9) * (1 + d / 3.2)) for x, zz in via]
    R += pelle([an(0, .9), an(0, 1.34)], 'm', VERDE) + pelle([an(.03, 1.34), an(.03, 1.42)], 'm', ORO) + pelle([an(0, 1.42), an(0, 3.02)], 'm', CRE) + pelle([an(.30, 3.02), an(.34, 3.14)], 'm', ORO) + pelle([an(.34, 3.14), an(.10, 3.30), an(-.7, 3.44), an(-1.74, 3.50)], 'm', VERDE * 1.15) + pelle([an(0, 2.98), an(.30, 3.02)], 'm', CRE * .6)
    if l: R += pelle([[(-1.79, 1.75, x) for x in (-1.3, 3.4)], [(-1.79, 2.7, x) for x in (-1.3, 3.4)]], 'globo', VETRO) + pelle([[(1.79, 1.75, x) for x in (3.4, -1.3)], [(1.79, 2.7, x) for x in (3.4, -1.3)]], 'globo', VETRO)
    else:
        for s in (-1, 1):
            for zz in (-1.05, -.05, .95, 1.95, 2.95): R += vetro(.66, 1.12).t(T(0, 1.62, 0)).t(RY(s * PI / 2)).t(T(s * 1.75, 0, zz))
        for t in (.75, PI / 2, PI - .75): R += vetro(.66, 1.12).t(T(0, 1.62, 0)).t(RY(math.atan2(-math.cos(t) * 1.25, math.sin(t) * 1.75))).t(T(-1.765 * math.cos(t), 0, 3.5 + 1.265 * math.sin(t)))
        for s in (-1, 1):
            for zz in (.45, 2.45): # the lifebuoys
                t = np.linspace(0, 2 * PI, 13); R += Pz(q for j in range(4) for q in tubo([(s * 1.86, 2.18 + .30 * math.sin(b), zz + .30 * math.cos(b)) for b in t[j * 3:j * 3 + 4]], .075, 5, 'm', ROSSO if j % 2 else CRE * 1.1, False))
    # the wheelhouse, the funnel
    R += cubo(2.0, 1.15, 1.7, 'm', CRE).t(T(0, 3.42, 2.9)) + cubo(2.06, .12, 1.76, 'm', ORO).t(T(0, 3.42, 2.9)) + (cubo(2.5, .16, 2.2, 'm', VERDE * 1.15, b=.05) if not l else cubo(2.5, .16, 2.2, 'm', VERDE * 1.15)).t(T(0, 4.55, 2.9))
    for M_, w in ((T(0, 0, .86), 1.7), (T(0, 0, -.86) @ RY(PI), 1.7), (T(1.01, 0, 0) @ RY(PI / 2), 1.4), (T(-1.01, 0, 0) @ RY(-PI / 2), 1.4)): R += faccia_([(-w / 2, 3.78, .01), (w / 2, 3.78, .01), (w / 2, 4.42, .01), (-w / 2, 4.42, .01)], 'globo', VETRO).t(M_ if M_[0, 0] else M_).t(T(0, 0, 2.9))
    R += tornio([(.34, 3.3), (.30, 4.55), (.36, 4.60), (.36, 4.86), (.30, 4.90), (.29, 5.15)], 6 if l else 12, 'm', ROSSO) + (tornio([(.31, 4.20), (.345, 4.24), (.345, 4.40), (.305, 4.44)], 12, 'm', ORO) + disco(.27, 10, 'm', h('#3a3534'), 5.10) if not l else Pz())
    # the awning at the stern, on its golden posts, with a string of lights
    R += tela(2.35, -9.2, -2.0, 3.02, .46, 7 if l else 11, [h('#c8443a'), CRE * 1.06], 3 if l else 6, .38, not l)
    for s in (-1, 1):
        for zz in ((-8.7, -2.3) if l else (-8.7, -6.6, -4.45, -2.3)): R += tubo([(s * min(2.2, 2.7 * (1 - .30 * max(0, (-.45 - zz / 10) / .55) ** 2) - .25), 1.0, zz), (s * 2.25, 3.06, zz)], .05, 3 if l else 6, 'm', ORO, False)
        for j in range(3 if l else 8): R += sfera(.16 if l else .115, 4 if l else 6, 3 if l else 4, 'globo', (1, .96, .88)).t(T(s * 2.44, 2.60, -8.9 + j * (3.2 if l else .93)))
    if not l:
        for x, zz in ((-.85, -7.6), (.85, -6.0), (-.85, -4.3)): # little tables with their stools
            R += tornio([(.005, 1.66), (.46, 1.66), (.46, 1.72), (.005, 1.725)], 10, 'm', CRE).t(T(x, 0, zz)) + tornio([(.24, .94), (.05, 1.02), (.05, 1.68)], 6, 'm', GHISA).t(T(x, 0, zz)); R += Pz(q for b in (.6, 2.7, 4.8) for q in tornio([(.16, .94), (.16, 1.34), (.20, 1.38), (.005, 1.42)], 7, 'm', ROSSO).t(T(x + .72 * math.cos(b), 0, zz + .72 * math.sin(b))))
        R += cubo(1.9, .46, .62, 'm', LEGNO2, b=.03).t(T(0, 1.15, 6.1)) + Pz(q for x in (-.62, 0, .62) for q in carta(V3(x, 1.86, 6.1), V3(.1 * x, .35, 1), V3(0, 1, 0), 1.0, .74, 'mazzo', 1.2, .9, nor=V3(0, .7, .7)))
        R += tubo([(0, 1.2, -9.9), (0, 3.9, -10.7)], .035, 5, 'm', ORO, False); q = np.linspace(0, 1, 7)
        for j, c in enumerate((VERDE, CRE, ROSSO)): P = np.array([[(.10 * math.sin(u * 5.5) * u, 3.72 - .28 * (j + e) - .10 * u, -10.66 - 1.5 * u) for u in q] for e in (1, 0)]); R += pelle(P, 'm', c) + pelle(P[:, ::-1], 'm', c * .85)
        R += Pz(setattr(q, 'nodo', 'oro') or q for q in calopsita_d_oro(True)).t(RX(-.55)).t(S(3.0, 3.0, 3.0)).t(T(0, 2.35, 10.9))
    return R
def barchetta(l=False): # the rowing boat, 4.6 m: the water is y = 0
    n = 6 if l else 12; bordo = lambda z: .40 + .26 * sm(.2, 1., z) + .07 * sm(-.5, -1.05, z); K = lambda v: (lambda Y: Y * 0 + v); M = lambda v: (lambda Y: Y + v); c = h('#3a8f8a')
    R, riga, Y, z, hb = scafo(4.6, .78, bordo, [((.60, K(-.22)), (1.0, M(0)), c)] if l else [((.55, K(-.25)), (.86, K(.06)), c * .75), ((.86, K(.06)), (.98, M(-.12)), c), ((1.0, M(-.12)), (1.03, M(0)), CRE)], n, .5, .34); R += ponte_(riga, Y, .30, .93, LEGNO, n)
    for zz, w in ((-1.5, 1.05), (-.1, 1.42), (1.15, 1.0)): R += cubo(w, .05, .30, 'm', LEGNO2).t(T(0, .30, zz))
    if not l:
        R += tubo(riga(1.02, Y), .030, 4, 'm', LEGNO2, False) + cubo(.9, .10, .36, 'm', ROSSO, b=.04).t(T(0, .35, -1.5))
        for s in (-1, 1): R += tubo([(s * .25, .62, -.35), (s * .82, .47, .15), (s * 2.0, .10, 1.15)], .024, 4, 'm', LEGNO, False) + cubo(.17, .025, .62, 'm', CRE).t(RY(s * .86)).t(T(s * 2.22, .05, 1.34))
    return R
def parapetto(l=False): # 8 m of stone balustrade along x, 1.2 m high, a pillar with its ball at the left end
    g = [(.30, 0), (.30, .17), (.24, .23), (-.24, .23), (-.30, .17), (-.30, 0)]; s = [(.20, .95), (.28, 1.0), (.28, 1.12), (.22, 1.18), (-.22, 1.18), (-.28, 1.12), (-.28, 1.0), (-.20, .95)]
    if l: g, s = [(.28, 0), (.28, .22), (-.28, .22), (-.28, 0)], [(.26, .97), (.26, 1.17), (-.26, 1.17), (-.26, .97)]
    R = trave(g, -4, 4, PIE, tappi=(0, 0)) + trave(s, -4, 4, PIE, tappi=(0, 0)); nb = 12
    for i in range(nb):
        x = -2.92 + i * .583
        if l: R += pelle([[(x - .085, .2, .05), (x + .085, .2, .05)], [(x - .085, 1, .05), (x + .085, 1, .05)]], 'm', PIE * .97) + pelle([[(x + .085, .2, -.05), (x - .085, .2, -.05)], [(x + .085, 1, -.05), (x - .085, 1, -.05)]], 'm', PIE * .97)
        else: R += tornio([(.115, .22), (.062, .33), (.130, .53), (.056, .84), (.11, .96)], 6, 'm', PIE, ang=70).t(T(x, 0, 0))
    R += cubo(.78, 1.16, .70, 'm', PIE, b=0 if l else .035).t(T(-3.6, 0, 0)) + cubo(.92, .17, .84, 'm', PIE, b=0 if l else .04).t(T(-3.6, 1.14, 0))
    if not l: R += tornio([(.20, 1.30), (.14, 1.38), (.17, 1.42)], 10, 'm', PIE).t(T(-3.6, 0, 0)) + Pz(faccia_([(-.24, .36, .357), (.24, .36, .357), (.24, .98, .357), (-.24, .98, .357)], 'm', PIE * .86)).t(T(-3.6, 0, 0))
    return R + sfera(.27, 6 if l else 12, 4 if l else 8, 'm', PIE).t(T(-3.6, 1.66, 0))
def arcata(l=False): # 24 m of the side of the bridge: the road is y = 0, its face looks at +z; the vault goes back 21.5 m, half way under the bridge; the pier stands at the left end
    R_, yc, am = 12.99, -14.49, .8785; na = 8 if l else 18; a = np.linspace(am, -am, na + 1); p = lambda r, t, z=0.: (-r * math.sin(t), yc + r * math.cos(t), z); R = Pz(); e = .95
    X = [-p(R_ + e, t)[0] * -1 for t in a]; R += pelle([[p(R_ + e, t) for t in a], [(x, -.55, 0) for x in X]], 'm', PIE2)
    for s in (-1, 1): x0 = abs(X[0]); q = [(s * x0, -8.5), (s * 12, -8.5), (s * 12, -.55), (s * x0, -.55)]; R += faccia_([(x, y, 0) for x, y in (q if s > 0 else q[::-1])], 'm', PIE2)
    R += pelle([[p(R_, t, z) for t in a[::-1]] for z in np.linspace(0, -21.5, 2 if l else 5)], 'm', PIE2 * 1.2) # the vault
    if l: R += pelle([[p(R_, t, .12) for t in a], [p(R_ + e, t, .12) for t in a]], 'm', PIE)
    else:
        m = 19; b = np.linspace(am, -am, m + 1)
        for i in range(m): # the stones of the arch, one in two a little prouder
            k = i == m // 2; z = .42 if k else .20 if i % 2 == 0 else .12; r1 = R_ + e + (.45 if k else .22 if i % 2 == 0 else 0); r0 = R_ - (.16 if k else 0); q = [p(r0, b[i], z), p(r0, b[i + 1], z), p(r1, b[i + 1], z), p(r1, b[i], z)]; d = [p(r0, b[i]), p(r0, b[i + 1]), p(r1, b[i + 1]), p(r1, b[i])]; c = PIE * (1.0 if i % 2 == 0 else .93); R += faccia_(q, 'm', c)
            for j in range(4): R += faccia_([d[j], d[(j + 1) % 4], q[(j + 1) % 4], q[j]], 'm', c)
        for j in range(5): t = (j - 2) * .30; R += tubo([(0, -1.05, .50), (.42 * math.sin(t), -1.05 + .62 * math.cos(t), .58), (.95 * math.sin(t * 1.15), -1.0 + 1.0 * math.cos(t), .66)], [.05, .12, .02], 6, 'm', ORO).nodo('oro')
        R += sfera(.20, 10, 6, 'm', ORO).t(T(0, -1.05, .52)).nodo('oro')
        for s in (-1, 1): t = np.linspace(0, 2 * PI, 19); R += tubo([(s * 9.3 + .95 * math.cos(u), -2.35 + .95 * math.sin(u), .05) for u in t], .11, 6, 'm', ORO, False).nodo('oro') + disco(.92, 18, 'm', VERDE).t(RX(PI / 2)).t(T(s * 9.3, -2.35, .05)) + Pz(q.copia() for q in calopsita_d_oro(True)).t(RX(-1.2)).t(S(2.1, 2.1, 2.1)).t(T(s * 9.3, -2.45, .20)).nodo('oro')
        R += Pz(q for i in range(30) for q in cubo(.34, .22, .20, 'm', PIE, facce='XxYyZ').t(T(-11.6 + i * .8, -.62, .10)))
    R += trave([(0, -.42), (.24, -.34), (.34, -.20), (.34, -.02), (0, 0)] if not l else [(0, -.4), (.34, -.2), (.34, 0), (0, 0)], -12, 12, PIE, tappi=(0, 0))
    n = 5 if l else 10; t = np.linspace(-PI / 2, PI / 2, n + 1); g = lambda r, y: [(-12 + r * math.sin(u), y, r * 1.25 * math.cos(u) - .01) for u in t] # the pier, with the edge that cuts the water
    for (ra, ya), (rb, yb) in zip([(1.95, -8.5), (1.95, -7.7), (1.65, -7.5), (1.65, -3.5), (1.85, -3.35), (1.85, -3.0), (1.2, -2.55), (.02, -2.2)], [(1.95, -7.7), (1.65, -7.5), (1.65, -3.5), (1.85, -3.35), (1.85, -3.0), (1.2, -2.55), (.02, -2.2)]): R += pelle([g(ra, ya), g(rb, yb)], 'm', PIE)
    return R
def banchina(l=False): # 16 m of the wall of the canal: the street is y = 0, the wall goes down 8 m and looks at +z
    R = trave([(.02, -.62), (.22, -.52), (.30, -.34), (.30, -.04), (.24, 0), (-.5, 0)] if not l else [(0, -.6), (.3, -.34), (.3, 0), (-.5, 0)], -8, 8, PIE, tappi=(0, 0)) + piano((-8, -8, 0), (16, 0, 0), (0, 7.4, 0), 'm', PIE2 * .80)
    if l: return R + Pz(q for j in range(4) for q in piano((-8, -7.9 + j * 1.85, .06), (16, 0, 0), (0, 1.65, 0), 'm', PIE2))
    for j in range(4):
        for i in range(5):
            x0, x1 = -8 + 3.2 * i + (1.6 if j % 2 else 0), -8 + 3.2 * (i + 1) + (1.6 if j % 2 else 0); c = PIE2 * (.95 + .09 * ((i * 7 + j * 5) % 4) / 3)
            for a, b in ((x0, min(8, x1)),) + (((-8, x1 - 16),) if x1 > 8.01 else ()):
                a, b, y0, y1, d, z = a + (.045 if a > -7.99 else 0), b - (.045 if b < 7.99 else 0), -7.9 + j * 1.85, -7.9 + j * 1.85 + 1.76, .09, .13; da, db = (d if a > -7.99 else 0), (d if b < 7.99 else 0); q = [(a, y0), (b, y0), (b, y1), (a, y1)]; r = [(a + da, y0 + d), (b - db, y0 + d), (b - db, y1 - d), (a + da, y1 - d)]; R += faccia_([(x, y, z) for x, y in r], 'm', c)
                for k in range(4): R += faccia_([(*q[k], 0), (*q[(k + 1) % 4], 0), (*r[(k + 1) % 4], z), (*r[k], z)], 'm', c)
    for x in (-4, 4): t = np.linspace(0, 2 * PI, 13); R += tubo([(x + .26 * math.sin(u), -2.35 + .26 * math.cos(u), .26) for u in t], .045, 5, 'm', GHISA, False) + sfera(.11, 6, 4, 'm', GHISA).t(T(x, -2.09, .20))
    return R
def posata(l=False): # the realistic cockatiel, sitting, turned to gold: its feet at the origin, its front looks at +z; the height is that of the true bird. The body is one smooth casting; wings and beak keep their edges
    k = ('posata', l)
    if k not in _C:
        bpy.ops.wm.open_mainfile(filepath=VERE); bpy.context.view_layer.update(); D_ = bpy.context.evaluated_depsgraph_get(); coll = bpy.data.collections['calopsita_media']; inv = next(o for o in coll.objects if o.type == 'EMPTY').matrix_world.inverted()
        def fuso(nomi, spesso, vox, giri, tri, c=ORO):
            V, F = [], []; m = 0
            for o in coll.objects:
                if o.type != 'MESH' or not o.name.startswith(nomi): continue
                e = o.evaluated_get(D_); me = e.to_mesh(); me.calc_loop_triangles(); M = inv @ o.matrix_world; v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3) @ np.array(M)[:3, :3].T + np.array(M)[:3, 3]; t = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('vertices', t); V.append(v); F.append(t.reshape(-1, 3) + m); m += len(v); e.to_mesh_clear()
            V, F = np.concatenate(V), np.concatenate(F); me = bpy.data.meshes.new('oro2'); me.from_pydata(V.tolist(), [], F.tolist()); o = bpy.data.objects.new('oro2', me); bpy.context.scene.collection.objects.link(o); w_ = o.modifiers.new('s', 'SOLIDIFY'); w_.thickness = spesso; w_.offset = 0
            if vox: r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = vox
            if giri: f_ = o.modifiers.new('f', 'SMOOTH'); f_.factor = .5; f_.iterations = giri
            d = o.modifiers.new('d', 'DECIMATE'); d.ratio = 1; bpy.context.view_layer.update(); q = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; n = sum(len(x.vertices) - 2 for x in q.polygons); d.ratio = min(1, tri / n); q = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); q.calc_loop_triangles(); v = np.empty(len(q.vertices) * 3); q.vertices.foreach_get('co', v); v = v.reshape(-1, 3) @ CB; t = np.empty(len(q.loop_triangles) * 3, int); q.loop_triangles.foreach_get('vertices', t); dice('golden', nomi, len(t) // 3, 'of', n, v.min(0).round(3), v.max(0).round(3)); return Pz([Patch(v, t.reshape(-1, 3), np.zeros((len(v), 2)), 'm', c, np.zeros((len(v), 2)))])
        R = fuso(('petto', 'body', 'skin', 'head'), .014, .0040, 9, 300 if l else 1500) + fuso(('wing',), .009, None, 1, 60 if l else 620, ORO * .92) + fuso(('beak',), .002, None, 0, 24 if l else 150, ORO * .70)
        R += Pz(q for i, (b, al, la) in enumerate([(.030, .070, .036), (.012, .092, .006), (-.008, .098, -.030), (-.026, .084, -.060), (-.040, .060, -.076)]) for q in tubo([(0, .200, b + .012), (.003 * (i - 2), .204 + al * .55, b + la * .30), (.004 * (i - 2), .204 + al, b + la)], [.0125, .0135, .002], 4 if l else 6, 'm', ORO)) + Pz(q for s in (-1, 1) for q in sfera(.0125, 5 if l else 9, 4 if l else 6, 'm', V3(.05, .035, .02)).t(T(s * .0425, .172, .060)) + (tornio([(.0165, 0), (.0165, .004), (.011, .006)], 10, 'm', ORO * 1.1).t(RZ(-s * PI / 2)).t(T(s * .0430, .172, .060)) if not l else Pz()))
        _C[k] = R.t(T(0, .186, 0))
    return Pz(p.copia() for p in _C[k])
def statua(l=False): # the golden cockatiel on its pedestal, 8 m in all: one on each side of the head of a bridge; the front looks at +z
    b = 0 if l else .07; R = cubo(3.1, .5, 3.1, 'm', PIE, b=b) + cubo(2.7, .28, 2.7, 'm', PIE, b=b).t(T(0, .5, 0)) + cubo(2.25, 2.0, 2.25, 'm', PIE2 * 1.05, b=b * .6).t(T(0, .78, 0)) + cubo(2.7, .26, 2.7, 'm', PIE, b=b).t(T(0, 2.78, 0)) + cubo(2.95, .22, 2.95, 'm', PIE, b=b).t(T(0, 3.04, 0))
    if not l:
        for i in range(4): R += pelle([[(-.98, 1.28, 1.135), (.98, 1.28, 1.135)], [(-.98, 2.30, 1.135), (.98, 2.30, 1.135)]], 'fregio', (1, 1, 1), uv=[(.04, .34), (1.96, .34), (.04, 1.36), (1.96, 1.36)]).nodo('oro').t(RY(i * PI / 2))
    R += tornio([(1.15, 3.26), (1.15, 3.40), (.95, 3.52), (.90, 3.62), (.02, 3.66)], 8 if l else 18, 'm', ORO).nodo('oro'); return R + posata(l).t(S(9.4, 9.4, 9.4)).t(T(0, 3.60, .1)).nodo('oro')
def panchina(l=False): # the bench: one sits looking at +z
    R = Pz(); L_g = LEGNO * .92
    for i, (y, z) in enumerate([(.46, .24), (.47, .10), (.47, -.04), (.46, -.18)] if not l else [(.46, .03)]): R += cubo(2.3, .045, .115 if not l else .52, 'm', L_g).t(T(0, y, z))
    for y, z in (((.62, -.29), (.76, -.33), (.90, -.37)) if not l else ((.76, -.33),)): R += cubo(2.3, .105 if not l else .36, .04, 'm', L_g).t(RX(-.26)).t(T(0, y, z))
    for s in (-1, 1):
        if l: R += cubo(.06, .45, .5, 'm', GHISA).t(T(s * 1.0, 0, .02)); continue
        R += tubo([(s * 1.0, 0, .30), (s * 1.0, .25, .20), (s * 1.0, .44, .30), (s * 1.0, .62, .30), (s * 1.0, .70, .18), (s * 1.0, .68, -.16)], [.040, .034, .034, .032, .032, .028], 6, 'm', GHISA) + tubo([(s * 1.0, 0, -.34), (s * 1.0, .24, -.20), (s * 1.0, .46, -.24), (s * 1.0, .76, -.34), (s * 1.0, 1.02, -.42)], [.040, .034, .034, .030, .026], 6, 'm', GHISA) + tubo([(s * 1.0, .43, .30), (s * 1.0, .43, -.24)], .028, 5, 'm', GHISA) + sfera(.05, 6, 4, 'm', ORO).t(T(s * 1.0, 1.05, -.43))
    return R
def fontana(l=False): # the fountain of a square, 11 m wide: a round basin, two bowls one above the other, the golden cockatiel on top
    n = 12 if l else 28; R = tornio([(5.6, 0), (5.6, .20), (5.35, .30), (5.25, .66), (5.48, .78), (5.48, .96), (5.38, 1.0), (4.98, 1.0), (4.92, .5)] if not l else [(5.5, 0), (5.4, .9), (4.95, .9), (4.92, .5)], n, 'm', PIE, ang=28) + disco(4.95, n, 'm', ACQUA * .62, .72)
    R += tornio([(1.55, .5), (1.45, 1.0), (.80, 1.45), (.55, 2.0), (.52, 2.5), (.80, 2.85), (1.55, 3.05), (2.35, 3.48), (2.55, 3.66), (2.55, 3.78), (2.38, 3.78), (1.6, 3.55)] if not l else [(1.5, .5), (.55, 1.8), (.7, 2.85), (2.5, 3.6), (2.5, 3.78), (2.2, 3.6)], n // 2 + 4, 'm', PIE, ang=30) + disco(2.40, n // 2 + 4, 'm', ACQUA * .75, 3.68) + tornio([(.62, 3.6), (.40, 4.1), (.36, 4.6), (.55, 4.85), (1.0, 5.05), (1.35, 5.36), (1.35, 5.46), (1.22, 5.46), (.8, 5.3)] if not l else [(.6, 3.6), (.36, 4.5), (1.35, 5.4), (1.1, 5.3)], n // 2, 'm', PIE, ang=30) + disco(1.25, n // 2, 'm', ACQUA * .85, 5.38) + tornio([(.42, 5.3), (.34, 5.7), (.46, 5.82), (.02, 5.9)], 6 if l else 12, 'm', ORO).nodo('oro')
    for r, y0, r1, y1, m in ((2.52, 3.72, 2.95, .74, 9 if l else 20), (1.33, 5.42, 1.68, 3.70, 6 if l else 12)): # the threads of water that fall from one bowl into the next
        for i in range(m): a = i * 2 * PI / m; R += tubo([(q * math.sin(a), y, q * math.cos(a)) for q, y in ((r, y0), (r + (r1 - r) * .62, y0 + (y1 - y0) * .30), (r1, y1))], [.045, .055, .085] if not l else .08, 3 if l else 4, 'm', V3(.86, .96, 1.), False)
    if not l:
        for i in range(8): # jets from the rim towards the middle, out of golden shells
            a = i * PI / 4 + .39; f = lambda q: (lambda r, y: (r * math.sin(a), y, r * math.cos(a)))(4.95 - 2.5 * q, 1.12 + 5.2 * q * (1 - q) * 1.05 - .42 * q); R += tubo([f(q) for q in np.linspace(0, 1, 8)], [.035 + .05 * q for q in np.linspace(0, 1, 8)], 4, 'm', V3(.88, .97, 1.), False) + sfera(.17, 7, 5, 'm', ORO, sy=.8).t(T(5.02 * math.sin(a), 1.08, 5.02 * math.cos(a))).nodo('oro')
    return R + posata(l).t(S(4.4, 4.4, 4.4)).t(T(0, 5.84, 0)).nodo('oro')
def aiuola(l=False): # a flower bed with round ends, 5.4 x 2.2 m
    k = 4 if l else 9; t = np.linspace(-PI / 2, PI / 2, k + 1); via = [(1.6 + 1.1 * math.cos(u), 1.1 * math.sin(u)) for u in t] + [(-1.6 - 1.1 * math.cos(u), -1.1 * math.sin(u)) for u in t]; via.append(via[0]); g = lambda d, y: [(x * (1 - d / 2.7), y, z * (1 - d / 1.1)) for x, z in via][::-1]; R = Pz()
    for (a, b), (c, d) in zip([(0, 0), (0, .30), (.05, .35), (.20, .35)], [(0, .30), (.05, .35), (.20, .35), (.22, .28)]): R += pelle([g(a, b), g(c, d)], 'm', PIE)
    q = [(x * .92, .31, z * .82) for x, z in via[:-1]]; R += faccia_(q[::-1], 'foglie', (.92, .95, .86), uv=[(2 + x * .7, 2 + z * .7) for x, _, z in q[::-1]]); r = np.random.default_rng(8)
    if l: return R + Pz(q_ for x in (-1.3, 0, 1.3) for q_ in carta(V3(x, .72, 0), V3(0, .5, 1), V3(0, 1, 0), 1.3, .95, 'mazzo', 1.2, .9, nor=V3(0, .8, .6)))
    R += chioma(V3(0, .98, 0), .74, 8, 6, .95, r, 9, .18)[0] + tubo([(0, .3, 0), (0, .5, 0)], .07, 5, 'm', LEGNO2, False)
    for x, z in ((-2.05, .1), (-1.35, .42), (-1.2, -.42), (1.25, .42), (1.35, -.40), (2.05, -.05)): R += Pz(q_ for b in (.3, 1.9) for q_ in carta(V3(x, .64, z), V3(math.sin(b), .25, math.cos(b)), V3(0, 1, 0), .98, .74, 'mazzo', 1.2, .9, nor=V3(0, .85, .5)))
    return R
CANALE = dict(battello=battello, barchetta=barchetta, parapetto=parapetto, arcata=arcata, banchina=banchina, statua=statua, panchina=panchina, fontana=fontana, aiuola=aiuola)
