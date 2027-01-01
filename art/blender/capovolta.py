# The city that folds (course 104, «Capovolta»): its six houses and the patches they share (roofs from above, blank sides, railings). The kit is facciate.py; then art/facciate_pacco.py
# lays every picture on one sheet, and game/facciate.js builds the light houses.
#   blender --background --python capovolta.py -- <folder> [samples] [only=casa1,casa2]
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'facciate.py'), encoding='utf-8').read())
h = visto # every colour below is the one wanted on the screen
ORO, INF = h('#e2ab45'), h('#f6efdf'); CAL = h('#ece2cc'); ROSSO, BLU, VERDE = h('#a8322c'), h('#2d4a7c'), h('#1f5c57'); PANNA = h('#efe6d2')
# the hole of an arch at the height y, for the stones that run up to it
buca = lambda xc, r, ya, m=.34, su=.95: (lambda y: (xc - (r if y < ya else math.sqrt(max(0, r * r - (y - ya) ** 2))) - m, xc + (r if y < ya else math.sqrt(max(0, r * r - (y - ya) ** 2))) + m) if y < ya + r + m * su else None)
def tetto(C, H, sp, alto, ct, tipo, z0=-.35, z1=-2.1, cresta=None): # the steep roof behind the cornice; ht = where it starts
    ht = H + sp; C.base(mansarda(-8.2, 8.2, ht, alto, z0, z1, ct, tipo) + piano((-8.2, ht - .04, z0 - .2), (16.4, 0, 0), (0, 0, .6), 'm', ct * .7)[:0] + dritta([(0, 0), (.16, .05), (.2, .2), (.1, .3), (0, .32)], -8.2, 8.2, ht + alto - .1, ct * 1.05 if cresta is None else cresta).t(T(0, 0, z1))); C.tetto = dict(tipo='mansarda', tipo2=tipo, y=round(ht, 3), a=alto, z0=z0, z1=z1, c=[round(float(v), 3) for v in ct]); return ht
def casa1(): # cream stone, blue shutters, green copper: arches with shops, a long balcony, pediments
    C = Casa(11, h('#e7cbab'), CAL, 5); g, c, c1 = C.g, C.c, C.c1; ct = h('#6fa88e'); HG = 6.0; Q = [HG, HG + 4.9, HG + 9.2, HG + 13.5]; H = HG + 17.1
    for i, xc in enumerate(BAIE):
        k = (i + 1) % 2; C.arco(i, -.4, HG, 1.42, 3.2, -.4, .62, c * .97, .42, .13, vetrina(0, 2.84, 4.62, -.62, g, BLU * 1.1, True)); C.tendone(i, 3.1, 3.02, 4.15, 1.45, BLU, PANNA)
        C.fin(i, Q[0], 4.9, 1.56, .42, 3.13, 'tende', (.72, .36), st=.24, sp=.14); C.timpano(i, Q[0] + 3.84, 2.75, .62, .46, k == 1)
        for m, (y, hh) in enumerate(((Q[1], 2.66), (Q[2], 2.60))):
            C.fin(i, y, 4.3, 1.44, .86, hh, 'velo' if (k + m) % 2 else 'tende'); C.cappello(i, y + .98 + hh, 2.06); C.davanzale(i, y + .86, 2.0); C.scuri(i, y + .86, 1.44, hh, BLU)
            if (k + m) % 2 == 0: C.fiori(i, y + .84, 1.54, ['#d8452f', '#e86a8a', '#f2e6e0'])
            else: C.base(cubo(.34, .50, .18, 'm', c1, b=.04).t(T(xc, y + .86 + hh - .02, .10)))
        y = Q[3]; C.fin(i, y, 3.6, 1.36, .40, 2.20, 'tende', (.70,)); C.base(Pz(q for s in (-1, 1) for q in cubo(.95, 2.2, .07, 'm', c1, b=.02).t(T(xc + s * 1.48, y + .42, .035))) + ghirlanda(xc + 2, y + 2.2, 1.1, .34, .12, c1, g))
    C.base(bugne(-8, 8, -.4, 5.15, 'm', c * .99, g, .50, .11, passo=1, buchi=[buca(x, 1.42, 3.2) for x in BAIE])); C.fascia(5.14, [(0, 0), (.16, .03), (.20, .30), (.34, .38), (.42, .62), (.44, .80), (0, .86)])
    C.balcone(Q[0] + .02, 1.0); C.balcone(Q[3] + .02, .85, ring=1); C.fascia(Q[2] - .12, [(0, 0), (.14, .04), (.16, .20), (0, .24)]); C.sporto(H - .10, 1.30, 1.10); ht = tetto(C, H, 1.24, 4.2, ct, 'rame')
    for i in range(4): C.abbaino(i, ht + .25, 1.12, 2.15, ct, i % 2 == 0)
    C.fine = C.dati(H=H, alto=ht + 4.2, tetto=C.tetto, fondo=13); return C
def casa2(): # warm coral plaster, cream pilasters, zinc: round pediments, a balcony for each window
    C = Casa(23, h('#d78d70'), h('#ece0ca'), 4); g, c, c1 = C.g, C.c, C.c1; ct = h('#8497a3'); HG = 5.7; Q = [HG, HG + 4.7, HG + 9.0]; H = HG + 13.1; L = Pz()
    for i, xc in enumerate(BAIE):
        k = (i + 1) % 2; C.base(buco(xc - 2, xc + 2, -.4, HG, xc - 1.38, xc + 1.38, -.4, 4.1, 'm', c1 * .96, 0, .7) + vetrina(0, 2.76, 4.5, -.62, g, VERDE).t(T(xc, -.4, 0)) + cubo(3.3, .30, .18, 'm', c1, b=.03).t(T(xc, 4.1, .09))); C.tendone(i, 3.0, 2.85, 3.95, 1.5, ROSSO, c1); C.base(cubo(.46, .86, .28, 'm', c1, b=.05).t(T(xc, 4.0, .16)))
        if i in (1, 2): C.F.append([i - 1, 1.38, -.4, 4.1, .62, 0])
        for m, (y, w, a, hh, al) in enumerate(((Q[0], 1.5, .40, 3.0, 4.7), (Q[1], 1.42, .55, 2.75, 4.3), (Q[2], 1.42, .70, 2.35, 4.1))):
            C.fin(i, y, al, w, a, hh, ('tende', 'velo', 'tende')[(m + k) % 3], (.70,) if m else (.74, .38), st=.26, sp=.13, col=c * (1 + .05 * (m % 2)))
            if m == 0: C.timpano(i, y + a + hh + .36, w + 1.0, .58, .42, True)
            if m == 1: C.cappello(i, y + a + hh + .34, w + .9, .36); C.base(ghirlanda(xc, y + a + hh + .28, 1.0, .12, .12, c1, g))
            if m == 2: C.base(cubo(.34, .46, .22, 'm', c1, b=.04).t(T(xc, y + a + hh - .10, .13))); C.davanzale(i, y + a, w + .6); (C.fiori(i, y + a - .02, w + .1, ['#f0c33c', '#f6efe2', '#e2653a']) if k else None)
        x = xc + 2; L += cubo(.62, H - HG - .55, .20, 'm', c1, b=.02).t(T(x, HG + .1, .10)) + cubo(.80, .34, .28, 'm', c1, b=.03).t(T(x, HG + .1, .14)) + cubo(.44, H - HG - 1.9, .05, 'm', c1 * .94, b=.015).t(T(x, HG + .8, .215)) + cubo(.84, .18, .30, 'm', c1, b=.03).t(T(x, H - .50, .15)) + Pz(q for j in (-1, 1) for q in tornio([(.02, -.12), (.15, -.10), (.17, 0), (.15, .10), (.02, .12)], 14, 'm', c1).t(T(x + j * .27, H - .66, .18) @ RX(PI / 2))) + tornio([(.01, -.06), (.13, -.05), (.05, .06)], 10, 'm', ORO).t(T(x, H - .68, .26) @ RX(PI / 2))
    C.lesene(HG + .1, H - .32, .31, .20, L); C.base(bugne(-8, 8, -.4, 4.15, 'm', c1 * .97, g, .56, .10, passo=3, buchi=[(lambda x: lambda y: (x - 1.66, x + 1.66))(x) for x in BAIE])); C.fascia(HG - .74, [(0, 0), (.12, .03), (.16, .24), (.30, .32), (.38, .52), (.40, .68), (0, .74)])
    for i in range(4): C.balcone(Q[0] + .03, .95, 1.45, i, ((-1.1, .26), (1.1, .26)), ring=2); C.balcone(Q[1] + .03, .85, 1.25, i, ((-.9, .26), (.9, .26)), ring=2)
    C.fascia(Q[2] - .1, [(0, 0), (.10, .03), (.12, .16), (0, .20)]); C.sporto(H - .12, 1.20, 1.0, .8); ht = tetto(C, H, 1.12, 3.9, ct, 'zinco')
    for i in range(4): C.abbaino(i, ht + .25, 1.2, 2.0, ct, i % 2 == 1)
    C.fine = C.dati(H=H, alto=ht + 3.9, tetto=C.tetto, fondo=13); return C
def casa3(): # white stone with giant fluted pilasters and golden capitals, slate blue as the evening: arched windows, a theatre of a house
    C = Casa(37, h('#e2dacb'), h('#f0e9da'), 5); g, c, c1 = C.g, C.c, C.c1; te = h('#8f6a2c'); ct = h('#5d7186'); HG = 6.6; Q = [HG, HG + 5.0, HG + 9.6]; H = HG + 14.6; L = Pz()
    for i, xc in enumerate(BAIE):
        k = (i + 1) % 2; C.arco(i, -.4, HG, 1.30, 3.9, -.4, .62, c * .97, .40, .14, vetrina(0, 2.6, 5.2, -.62, g, te, True) if k else portone(2.6, 3.9, -.5, h('#3c5a50'), True)); C.base(tornio([(.02, -.05), (.30, -.04), (.34, .05), (.20, .12), (.02, .13)], 20, 'm', ORO).t(T(xc, 5.52, .20) @ RX(PI / 2)))
        y = Q[0]; C.fin(i, y, 5.0, 1.52, .38, 3.24, 'tende', (.74, .40), st=.20, sp=.12); C.timpano(i, y + 3.92, 2.3, .55, .42, k == 1)
        y = Q[1]; C.fin(i, y, 4.6, 1.44, .70, 2.70, 'velo'); C.cappello(i, y + 3.56, 1.95, .28); C.davanzale(i, y + .70, 1.9); C.base(ghirlanda(xc, y + 4.30, 1.3, .22, .10, ORO if k else c1, g))
        y = Q[2]; C.arco(i, y, H, .78, y + 2.65, y + .6, .45, c, .24, .10, finestra_dentro(1.56, 2.05, -.42, g, 'tende').t(T(0, y + .6, 0)) + infisso(1.56, 2.05, -.36, 2, (.5,)).t(T(0, y + .6, 0)) + lunetta(.78, -.42, g).t(T(0, y + 2.65, 0))); C.davanzale(i, y + .6, 1.9)
        x = xc + 2.; L += cubo(.92, .70, .40, 'm', c1, b=.03).t(T(x, HG + .1, .20)) + cubo(.78, H - HG - 1.9, .26, 'm', c1).t(T(x, HG + .8, .13)) + Pz(q for j in range(5) for q in cubo(.085, H - HG - 2.5, .06, 'm', c1 * .99, 'XxYyZ', .025).t(T(x + (j - 2) * .15, HG + 1.05, .29)))
        y = H - 1.12; L += cubo(.90, .14, .38, 'm', ORO * .96, b=.03).t(T(x, y + .64, .19)) + Pz(q for a in (-1, 0, 1) for m in (0, 1) for q in sfera(.15, 9, 6, 'm', ORO, 1.5).t(T(x + a * .26 + (m - .5) * .13, y + .16 + m * .24, .28) @ S(1, 1, .55))) + Pz(q for a in (-1, 1) for q in tornio([(.02, -.07), (.13, -.06), (.15, .05), (.02, .07)], 12, 'm', ORO).t(T(x + a * .34, y + .50, .32) @ RX(PI / 2)))
    C.lesene(HG + .1, H - .34, .40, .26, L); C.base(bugne(-8, 8, -.4, 5.70, 'm', c * .99, g, .52, .11, passo=1, buchi=[buca(x, 1.30, 3.9, .30) for x in BAIE])); C.fascia(HG - .86, [(0, 0), (.16, .03), (.20, .30), (.34, .38), (.42, .62), (.44, .80), (0, .86)])
    C.balcone(HG + .02, 1.0, mens=((-1.15, .30), (1.15, .30)), ring=3); C.sporto(H - .30, 1.45, 1.15, .5); ht = tetto(C, H, 1.20, 4.4, ct, 'scaglie', cresta=ORO * .9)
    for i in range(4): C.abbaino(i, ht + .25, 1.2, 2.2, ct * .9, True)
    C.fine = C.dati(H=H, alto=ht + 4.4, tetto=C.tetto, fondo=13); return C
def casa4(): # sunny ochre, red shutters, a zinc roof: low wide arches with a café, small round windows under the cornice
    C = Casa(53, h('#e2be7e'), h('#ece2cc'), 4); g, c, c1 = C.g, C.c, C.c1; ct = h('#6d8797'); HG = 5.6; Q = [HG, HG + 4.5, HG + 8.7, HG + 12.7]; H = HG + 15.3
    for i, xc in enumerate(BAIE):
        k = (i + 1) % 2; C.arco(i, -.4, HG, 1.55, 2.75, -.4, .7, c1 * .93, .36, .12, vetrina(0, 3.1, 4.3, -.7, g, VERDE * 1.15, True)); C.tendone(i, 3.3, 2.70, 3.75, 1.6, VERDE, PANNA, 11)
        C.fin(i, Q[0], 4.5, 1.6, .30, 3.1, 'tende', (.74, .38), st=.22, sp=.12); C.cappello(i, Q[0] + 3.66, 2.4, .36, .26); C.scuri(i, Q[0] + .30, 1.6, 3.1, ROSSO, .74)
        for m, (y, al, hh) in enumerate(((Q[1], 4.2, 2.6), (Q[2], 4.0, 2.35))):
            C.fin(i, y, al, 1.4, .80, hh, 'tende' if (k + m) % 2 else 'velo'); C.cappello(i, y + .94 + hh, 1.95, .24, .20); C.davanzale(i, y + .80, 1.95); C.scuri(i, y + .80, 1.4, hh, ROSSO, .68)
            if (k + m) % 2: C.fiori(i, y + .78, 1.5, ['#e2453a', '#f4c8d2', '#f6efe2'])
        y = Q[3]; C.base(piano((xc - 2, y, 0), (4, 0, 0), (0, H - y, 0), 'm', c * .98) + tornio([(.86, -.02), (.86, .14), (.72, .20), (.58, .16), (.55, .02)], 28, 'm', c1).t(T(xc, y + 1.25, .0) @ RX(PI / 2)) + disco(.58, 28, 'vetro', np.array([.04, .055, .07])).t(T(xc, y + 1.25, .03) @ RX(PI / 2)).luce(.75) + cubo(1.14, .06, .06, 'm', INF).t(T(xc, y + 1.22, .05)) + cubo(.06, 1.14, .06, 'm', INF).t(T(xc, y + .68, .05)) + ghirlanda(xc + 2, y + 1.65, 1.3, .34, .10, c1, g))
    C.base(bugne(-8, 8, -.4, 4.75, 'm', c1 * .95, g, .56, .10, passo=1.33, buchi=[buca(x, 1.55, 2.75, .30) for x in BAIE])); C.fascia(HG - .70, [(0, 0), (.12, .03), (.16, .22), (.30, .30), (.36, .50), (.38, .64), (0, .70)])
    for i in range(4): C.balcone(Q[0] + .02, .9, 1.7, i, ((-1.3, .28), (1.3, .28)), ring=1)
    C.fascia(Q[1] - .12, [(0, 0), (.12, .04), (.14, .18), (0, .22)]); C.fascia(Q[3] - .10, [(0, 0), (.14, .04), (.18, .22), (0, .26)]); C.sporto(H - .10, 1.15, 1.05, 1.0); ht = tetto(C, H, 1.08, 3.3, ct, 'zinco')
    for i in range(4): C.abbaino(i, ht + .22, 1.1, 1.75, ct, i % 2 == 0)
    C.fine = C.dati(H=H, alto=ht + 3.3, tetto=C.tetto, fondo=13); return C
def casa5(): # old rose and ivory, green copper: bow windows two floors high, little iron balconies between them
    C = Casa(71, h('#d99d8e'), h('#ece2d0'), 4); g, c, c1 = C.g, C.c, C.c1; ct = h('#86b59a'); HG = 5.4; Q = [HG, HG + 4.4, HG + 8.6]; H = HG + 12.3; BW, BP = 1.55, 1.0
    for i, xc in enumerate(BAIE):
        k = (i + 1) % 2; C.arco(i, -.4, HG, 1.36, 2.95, -.4, .62, c1 * .95, .38, .12, vetrina(0, 2.72, 4.31, -.62, g, h('#6b2f3c'), True) if k else portone(2.72, 2.95, -.5, h('#7a3b2a'), True)); (C.tendone(i, 3.0, 2.75, 3.75, 1.4, h('#8a3040'), PANNA) if k else None)
        if k == 0: # the bow window: three sides of glass and cream frames, a little copper roof of its own
            y0, y1 = Q[0] + .1, Q[1] + 3.5; W = Pz(); P_ = [(-BW - .25, 0), (-BW + .30, BP), (BW - .30, BP), (BW + .25, 0)]
            for (xa, za), (xb, zb) in zip(P_[:-1], P_[1:]):
                l = math.hypot(xb - xa, zb - za); a_ = math.atan2(-(zb - za), xb - xa); M = T((xa + xb) / 2, 0, (za + zb) / 2) @ RY(a_)
                n = 2 if l > 1.6 else 1; F_ = Pz()
                for m, (yy, al) in enumerate(((y0, 4.3), (Q[1] + .1, 3.4))):
                    F_ += buco(-l / 2, l / 2, yy, yy + al, -l / 2 + .14, l / 2 - .14, yy + .95, yy + al - .30, 'm', c1, 0, .16) + finestra_dentro(l - .28, al - 1.25, -.15, g, 'velo' if m else 'tende').t(T(0, yy + .95, 0)) + infisso(l - .28, al - 1.25, -.10, n if n > 1 else 1, (.72,), s=.07).t(T(0, yy + .95, 0)) + cubo(l - .34, .62, .05, 'm', c1 * .94, b=.02).t(T(0, yy + .18, .025)) + cubo(l + .06, .12, .14, 'm', c1, b=.02).t(T(0, yy + .84, .07))
                W += F_.t(M)
            W += cornice([(0, 0), (.06, .02), (.14, .16), (.18, .24), (.18, .32), (0, .36)], [(x, z) for x, z in P_[::-1]], 'm', c1).t(T(0, y1 - .02, 0)) + cornice([(-.05, -.5), (.02, -.40), (.10, -.10), (.12, .06), (0, .10)], [(x, z) for x, z in P_[::-1]], 'm', c1).t(T(0, y0, 0)) + poligono([(x, y0 - .45, z * .8) for x, z in P_], 'm', c1)
            t_ = [(x * 1.05, y1 + .34, z * 1.08) for x, z in P_]; W += Pz(q for (p0, p1) in zip(t_[:-1], t_[1:]) for q in pelle(np.array([[p0, p1], [(p0[0] * .5, y1 + .95, 0), (p1[0] * .5, y1 + .95, 0)]]), 'm', ct))
            C.base(piano((xc - 2, Q[0], 0), (4, 0, 0), (0, Q[2] - Q[0], 0), 'm', c)); C.spo(i, W.t(T(xc, 0, 0)), ('v', [[round(x, 3), round(z, 3)] for x, z in P_], y0 - .45, y1 + .34, y1 + .95, [round(float(v), 3) for v in ct]))
        else:
            for m, y in enumerate(Q[:2]):
                C.fin(i, y, Q[m + 1] - y, 1.5, .30, 3.0 - .2 * m, 'tende', (.74, .38), st=.22, sp=.12); C.balcone(y + .02, .9, 1.35, i, ((-1.0, .26), (1.0, .26)), ring=2)
                if m == 0: C.timpano(i, y + 3.72, 2.4, .50, .40, False)
                else: C.cappello(i, y + 3.42, 2.2, .30)
        y = Q[2]; C.fin(i, y, H - y, 1.3, .70, 2.1, 'velo' if k else 'tende'); C.davanzale(i, y + .70, 1.85); C.scuri(i, y + .70, 1.3, 2.1, h('#4d7f78'), .64); (C.fiori(i, y + .68, 1.4, ['#f0c33c', '#e86a8a', '#f6efe2']) if k == 0 else None)
    C.base(bugne(-8, 8, -.4, 4.62, 'm', c1 * .97, g, .50, .10, passo=1, buchi=[buca(x, 1.36, 2.95, .32) for x in BAIE])); C.fascia(HG - .72, [(0, 0), (.12, .03), (.16, .24), (.30, .32), (.36, .50), (.38, .66), (0, .72)]); C.fascia(Q[2] - .12, [(0, 0), (.14, .04), (.17, .20), (0, .24)]); C.sporto(H - .12, 1.15, 1.0, .8); ht = tetto(C, H, 1.06, 3.6, ct, 'rame')
    for i in range(4): C.abbaino(i, ht + .24, 1.15, 1.9, ct, i % 2 == 1)
    C.fine = C.dati(H=H, alto=ht + 3.6, tetto=C.tetto, fondo=13); return C
def casa6(): # the grand hotel: ivory stone, half columns two floors high, a loggia under the cornice, a frieze of gold, slate blue
    C = Casa(97, h('#ecd9c0'), h('#f0e8d6'), 5); g, c, c1 = C.g, C.c, C.c1; ct = h('#5b7a94'); HG = 6.8; Q = [HG, HG + 4.8, HG + 9.0, HG + 14.0]; H = HG + 18.2; L = Pz()
    for i, xc in enumerate(BAIE):
        k = (i + 1) % 2; C.arco(i, -.4, HG, 1.45, 3.9, -.4, .7, c * .97, .44, .15, vetrina(0, 2.9, 5.35, -.7, g, h('#7c5a2a'), True)); C.tendone(i, 3.15, 3.55, 4.85, 1.7, h('#d98f2b'), PANNA)
        C.fin(i, Q[0], 4.8, 1.56, .34, 3.3, 'tende', (.74, .40), st=.22, sp=.13); C.timpano(i, Q[0] + 4.02, 2.4, .46, .42, k == 0, False)
        C.fin(i, Q[1], 4.2, 1.5, .50, 2.75, 'velo' if k else 'tende', (.70,)); C.cappello(i, Q[1] + 3.45, 2.1, .30)
        y = Q[2]; C.arco(i, y, Q[3], 1.15, y + 2.55, y + .30, .9, c, .28, .10, finestra_dentro(2.3, 2.25, -.9, g, 'tende').t(T(0, y + .30, 0)) + infisso(2.3, 2.25, -.84, 2, (.60,)).t(T(0, y + .30, 0)) + lunetta(1.15, -.9, g, 5).t(T(0, y + 2.55, 0)))
        y = Q[3]; C.fin(i, y, H - y, 1.36, .80, 2.3, 'tende' if k else 'velo'); C.davanzale(i, y + .80, 1.9); C.base(ghirlanda(xc + 2, y + 2.9, 1.5, .45, .12, ORO, g))
        x = xc + 2.; L += cubo(.96, .62, .62, 'm', c1, b=.03).t(T(x, HG + .28, .31)) + tornio([(.40, 0), (.42, .12), (.36, .22), (.36, .30), (.355, 3.), (.32, 7.35), (.40, 7.45)], 24, 'm', c1, da=-PI / 2, a=PI).t(T(x, HG + .90, .18)) + cubo(.86, .55, .52, 'm', ORO * .97, b=.06).t(T(x, HG + 8.33, .26)) + Pz(q for a in (-1, 1) for q in tornio([(.02, -.08), (.15, -.07), (.17, .06), (.02, .08)], 12, 'm', ORO).t(T(x + a * .36, HG + 8.72, .52) @ RX(PI / 2)))
    C.lesene(HG + .28, HG + 8.90, .38, .52, L); C.base(bugne(-8, 8, -.4, 5.95, 'm', c * .99, g, .52, .11, passo=1, buchi=[buca(x, 1.45, 3.9, .34) for x in BAIE])); C.fascia(HG - .86, [(0, 0), (.16, .03), (.20, .30), (.34, .38), (.42, .62), (.44, .80), (0, .86)])
    C.balcone(HG + .02, 1.05, mens=((-1.25, .32), (1.25, .32)), ring=3); C.fascia(Q[2] - .22, [(0, 0), (.30, .04), (.34, .20), (.52, .30), (.56, .50), (0, .56)]); C.balcone(Q[3] + .02, .7, mens=((-1.3, .26), (0, .26), (1.3, .26)), ring=3); C.sporto(H - .20, 1.5, 1.25, .5); ht = tetto(C, H, 1.36, 4.6, ct, 'scaglie', cresta=ORO * .9)
    for i in range(4): C.abbaino(i, ht + .25, 1.3, 2.4, ct * .9, i % 2 == 0)
    C.fine = C.dati(H=H, alto=ht + 4.6, tetto=C.tetto, fondo=14); return C
# the patches
def tetto_(c, tipo): # a roof from above its slope: 8 x 5 m
    g = np.random.default_rng(5); c = np.asarray(c)
    if tipo == 'scaglie':
        R = piano((0, 0, -.06), (8, 0, 0), (0, 5, 0), 'm', c * .5)
        for j in range(16):
            for i in range(21): x = (i + (.5 if j % 2 else 0)) * .4; y = 5 - (j + 1) * 5 / 15; A = arco_(0, .19, 0, 7); k = 1 + .25 * (g.random() - .5); R += pelle(np.array([[(x + p, y + .13 - q * .75, .05) for p, q in A], [(x + p, y + .52, -.01) for p, _ in A]]), 'm', c * k)
        return R, 8, 5
    x, y = np.meshgrid(np.linspace(0, 8, 81), np.linspace(0, 5, 41)); q = pelle(np.stack([x, y, 0 * x], 2), 'm')[0]; q.c = rame(c, q.v[:, 0], q.v[:, 1]); R = Pz([q])
    for a in np.arange(.25, 8, .5): R += tubo([(a, -.1, .03), (a, 5.1, .03)], .036, 5, 'm', c * 1.08, False)
    for b in (1.2, 3.4): R += Pz(q for i in range(16) for q in cubo(.46, .03, .03, 'm', c * .8).t(T(.5 * i + .0, b + (.5 if i % 2 else 0), .01)))
    return R, 8, 5
def fianco_(): # the blank side of a house: plaster, a few stones that show, the line of an old chimney (the colour comes from the house)
    g = np.random.default_rng(8); x, y = np.meshgrid(np.linspace(0, 6, 61), np.linspace(0, 6, 61)); q = pelle(np.stack([x, y, 0 * x], 2), 'm')[0]; n = .5 + .5 * np.sin(q.v[:, 0] * 1.05 * 2 + 1.3 * np.sin(q.v[:, 1] * 1.05)) * np.cos(q.v[:, 1] * 1.05); q.c = np.array([.82, .80, .77])[None] * (.965 + .035 * n)[:, None]; R = Pz([q])
    for j in range(5): R += cubo(6.02, .05, .02, 'm', np.array([.74, .71, .67])).t(T(3, .6 + 1.2 * j, .005)) # the line of every floor
    return R, 6, 6
def ringhiera(tipo): # 4 m of railing, 1 m high, photographed against nothing
    def f():
        c = FERRO * 1.3 if tipo != 3 else h('#f2e8d6'); R = Pz()
        if tipo == 3: # a balustrade of stone
            R += cubo(4.02, .16, .16, 'm', c, b=.02).t(T(2, 0, 0)) + cubo(4.02, .17, .20, 'm', c, b=.03).t(T(2, .83, 0))
            for i in range(14): R += tornio([(.055, .16), (.085, .20), (.05, .26), (.115, .42), (.10, .50), (.05, .68), (.08, .76), (.08, .84)], 14, 'm', c).t(T((i + .5) * 4 / 14, 0, 0))
            return R, 4, 1
        R += cubo(4.02, .055, .06, 'm', c).t(T(2, .94, 0)) + cubo(4.02, .04, .04, 'm', c).t(T(2, .08, 0)) + cubo(4.02, .03, .03, 'm', c).t(T(2, .78, 0)); n = 28
        for i in range(n): x = (i + .5) * 4 / n; R += tubo([(x, .08, 0), (x, .94, 0)], .016, 6, 'm', c, False)
        if tipo == 1: # hearts and rings of beaten iron
            for i in range(4): xc = i + .5; t = np.linspace(0, 2 * PI, 25); R += tubo([(xc + .20 * math.cos(a), .43 + .20 * math.sin(a), .03) for a in t], .026, 6, 'm', c, False) + tubo([(xc + .30 * math.sin(a) ** 3 * .9, .43 + .26 * (.8 * math.cos(a) - .32 * math.cos(2 * a) - .12 * math.cos(3 * a)), .03) for a in t], .022, 6, 'm', c, False) + sfera(.05, 8, 6, 'm', ORO).t(T(xc, .43, .04))
        if tipo == 2: # a crest: the cockatiel's tuft, in gold, between two curls
            for i in range(2):
                xc = 1 + 2 * i
                for s in (-1, 1): t = np.linspace(0, 4.4, 26); R += tubo([(xc + s * (.52 - (.24 - .045 * a) * math.cos(a)), .40 + (.24 - .045 * a) * math.sin(a) * s, .03) for a in t], .024, 6, 'm', c, False)
                for a in (-.5, -.2, .1, .4): R += tubo([(xc, .22, .03), (xc + .16 * a, .45, .04), (xc + .55 * a + .05, .70 - .25 * abs(a), .03)], [.03, .035, .012], 6, 'm', ORO)
        return R, 4, 1
    return f
CASE = dict(casa1=casa1, casa2=casa2, casa3=casa3, casa4=casa4, casa5=casa5, casa6=casa6)
TOPPE = dict(rame=lambda: tetto_(h('#6fa88e'), 'rame'), zinco=lambda: tetto_(h('#8497a3'), 'zinco'), ardesia=lambda: tetto_(h('#5d7186'), 'scaglie'), fianco=fianco_, ring0=ringhiera(0), ring1=ringhiera(1), ring2=ringhiera(2), ring3=ringhiera(3))
if 'libreria' not in ARG: lavora(CASE, TOPPE, dict(rame=32, zinco=32, ardesia=32, fianco=32, ring0=72, ring1=72, ring2=72, ring3=72))
