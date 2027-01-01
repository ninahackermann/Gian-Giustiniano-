# The streets of Rome (course 90): its six great fronts, four or five floors high, and the patches they share (old tiles, blank sides, railings, quoins, roof terraces, ivy). The kit is
# facciate.py; then art/facciate_pacco.py lays every picture on one sheet, and game/facciate.js builds the light houses. Designs of our own, in the manner of the city: travertine,
# ochre and brick plaster, kneeling windows with their iron grates, rusticated portals, louvred shutters, wooden eaves, a loggia under the roof.
# Bay 0 is the ordinary one; bay 1 is the one that is special (the portal, the balcony).
#   blender --background --python roma_case.py -- <folder> [samples] [only=nobile,rosso]
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'facciate.py'), encoding='utf-8').read())
SOLE = np.array([1.26, 1.06, .94]); _V.clear(); h = visto # half way between the golden sun of Rome and its shade (both measured on a grey wall, game/world.js ROMA_); every colour below is the one wanted on the screen
ORO, INF = h('#e2ab45'), h('#f6eedd'); TRAV = h('#e8d8bb'); VERDE, BOSCO, SALVIA, TORTORA = h('#4a7a55'), h('#2f5a44'), h('#8aa18c'), h('#a8927a'); ROSSO, PANNA = h('#a8322c'), h('#f2e8d2'); LEGNO = h('#8a5a34'); FERRO = h('#2b3032')
GERANI, MISTI = ['#d8352f', '#e8553f', '#f0d8d0'], ['#e86a8a', '#f4c8d2', '#f6efe2', '#f0c33c']
buca = lambda xc, r, ya, m=.34, su=.95: (lambda y: (xc - (r if y < ya else math.sqrt(max(0, r * r - (y - ya) ** 2))) - m, xc + (r if y < ya else math.sqrt(max(0, r * r - (y - ya) ** 2))) + m) if y < ya + r + m * su else None)
TERRA = -.4

# ================= Roman pieces =================
def zoccolo(C, su=1.05, buchi=(), z=.13, passo=2.0, col=None): # the plinth of travertine, with its rounded top
    c = C.c1 * .97 if col is None else col; C.base(bugne(-8, 8, TERRA, su, 'm', c, C.g, .72, z, .035, passo, buchi))
def riquadro(C, i, y, w, hh, st=.20, sp=.11, orecchie=.14): # a frame of stone with ears at its upper corners
    xc = BAIE[i]; c1 = C.c1; C.base(Pz(q for k in (-1, 1) for q in cubo(st, hh, sp, 'm', c1, b=.018).t(T(xc + k * (w / 2 + st / 2), y, sp / 2)) + cubo(st + orecchie, .42, sp + .015, 'm', c1, b=.018).t(T(xc + k * (w / 2 + (st + orecchie) / 2), y + hh - .36, sp / 2))) + cubo(w + 2 * st + 2 * orecchie, st * 1.1, sp + .02, 'm', c1, b=.018).t(T(xc, y + hh, sp / 2)))
def inginocchiata(C, i, y, w, hh, al=(TERRA, 4.5)): # a kneeling window: the sill on two long consoles that come down to the plinth, an iron grate, a cap
    xc = BAIE[i]; C.fin(i, al[0], al[1] - al[0], w, y - al[0], hh, 'velo', (.66,), .36, st=.24, sp=.13); C.spo(i, Pz(q for k in (-1, 1) for q in mensola_(xc + k * (w / 2 + .10), y - .16, .30, 1.15, .34, C.c1)) + cubo(w + .86, .20, .44, 'm', C.c1, b=.035).t(T(xc, y - .20, .21)), ('b', -w / 2 - .43, w / 2 + .43, y - .20, y, 0, .42), ('c', -w / 2 - .10, .30, y - .18, 1.13, .32), ('c', w / 2 + .10, .30, y - .18, 1.13, .32))
    C.base(inferriata(w + .10, hh + .04, .10, FERRO).t(T(xc, y, 0))); C.cappello(i, y + hh + .30, w + 1.0, .34, .26); C.base(cubo(w + .5, .16, .09, 'm', C.c1 * .97, b=.015).t(T(xc, y + hh + .20, .05)))
def portale(C, i, r, ya, y1, legno, bal=None): # the great door: long and short stones, an arch of wedges, the coat of arms of the house (a cockatiel's crest) on the keystone
    xc = BAIE[i]; c1 = C.c1; C.arco(i, TERRA, y1, r, ya, TERRA, .75, C.c, .66, .20, portone(2 * r, ya, -.62, legno, True)); P = Pz(); n = 7; a = (ya - TERRA) / n
    for j in range(n): l = .86 if j % 2 == 0 else .60; P += Pz(q for s in (-1, 1) for q in cubo(l, a - .05, .20, 'm', c1 * (1 + .05 * (C.g.random() - .5)), b=.045).t(T(xc + s * (r + .02 + l / 2), TERRA + j * a + .02, .10)))
    C.base(P); C.base(cubo(.62, 1.02, .34, 'm', c1, b=.06).t(T(xc, ya + r - .10, .17)) + cresta(xc, ya + r + .12, .36, .30))
def cresta(xc, y, z, k=.3, c=None): # the tuft of a cockatiel in gold: five feathers out of a little round shield
    c = ORO if c is None else c; R = sfera(k * .52, 12, 8, 'm', c).t(T(xc, y + k * .3, z) @ S(1, 1, .5))
    for a in (-.62, -.30, .02, .34, .62): t = np.linspace(0, 1, 7); R += tubo([(xc + k * (.25 * a + 1.15 * a * s + .25 * s * s), y + k * (.45 + 1.45 * s * (1 - .25 * abs(a)) - .22 * s * s), z + .02) for s in t], [k * .16 * (1 - .75 * s) + .008 for s in t], 6, 'm', c)
    return R
def gronda(C, y, p, tinta, passo=.5): # the eaves of the old houses: rafters with their shaped ends, the boards over them, the gutter of copper, the first tiles. y = where the rafters lie
    R = Pz(); g = C.g; n = int(16.4 / passo); ca = h('#b9835a'); tg = h('#c8795a')
    for i in range(-n // 2, n // 2 + 1): x = (i + .5) * passo; R += pelle(np.array([[(x - .075, y + a, b), (x + .075, y + a, b)] for a, b in ((.0, 0), (.0, p * .72), (.07, p * .84), (.12, p * .92), (.20, p * .94))])[:, ::-1], 'm', tinta) + Pz(q for s in (-1, 1) for q in poligono([(x + s * .075, y + a, b) for a, b in ((.20, 0), (0, 0), (0, p * .72), (.07, p * .84), (.12, p * .92), (.20, p * .94))], 'm', tinta * .92))
    for j in range(7): R += piano((-8.2, y + .20, p * j / 7), (16.4, 0, 0), (0, 0, p / 7 - .012), 'm', tinta * (.80 + .16 * g.random())) + piano((8.2, y + .20, p * j / 7), (-16.4, 0, 0), (0, 0, p / 7 - .012), 'm', tinta * (.80 + .16 * g.random()))
    R += dritta([(p - .02, .20), (p + .02, .24), (p + .10, .24), (p + .15, .29), (p + .15, .36), (p + .11, .40), (p + .05, .38)], -8.2, 8.2, y, ca) # the gutter
    for i in range(-33, 34): x = (i + .5) * .25; t = np.linspace(0, PI, 7); k = 1 + .30 * (g.random() - .5); P = np.array([np.stack([x - .115 * np.cos(t), y + .36 + d + .10 * np.sin(t), np.full(7, z)], 1) for d, z in ((0, p + .06), (.16, p - .5))]); R += pelle(P, 'm', tg * k) + poligono([(x - .115 * math.cos(s), y + .36 + .10 * math.sin(s), p + .06) for s in t], 'm', tg * k * .45)
    C.sotto = (y - .03, y + .2, p); C.spo(None, R, ('p', [[0, round(y - .02, 3)], [.05, round(y + .05, 3)], [round(p * .94, 3), round(y + .05, 3)], [round(p + .14, 3), round(y + .46, 3)], [0, round(y + .62, 3)]], 1)); return y + .62, p + .05
def sotto_gronda(C, y, a, col): C.base(piano((-8.2, y, .012), (16.4, 0, 0), (0, a, 0), 'm', col)) # a painted band under the eaves
def bifora(w, ya, r, col, g, luce=True): # two small arches on a thin column, under the great one: the middle ages of the tower
    R = finestra_dentro(w, ya + r, -.40, g, 'tende') if luce else Pz(); rr = w / 4 - .06; y0 = ya - .55
    R += muro_arco(-w / 2, 0, y0 - .02, ya + r, -w / 4, rr, y0, y0 - .02, 'm', col, .14).t(T(0, 0, -.20)) + muro_arco(0, w / 2, y0 - .02, ya + r, w / 4, rr, y0, y0 - .02, 'm', col, .14).t(T(0, 0, -.20)) + Pz(q for s in (-1, 1) for q in archivolto(s * w / 4, rr, y0, .11, .05, 'm', col * 1.03, n=7).t(T(0, 0, -.20)))
    R += tornio([(.17, 0), (.18, .08), (.11, .16), (.10, .24), (.09, y0 - .34), (.10, y0 - .28), (.17, y0 - .12), (.19, y0 - .02)], 16, 'm', col * 1.02).t(T(0, 0, -.24)) + Pz(q for s in (-1, 1) for q in cubo(.13, y0, .14, 'm', col, b=.02).t(T(s * (w / 2 - .065), 0, -.24))); return R + sfera(.16, 14, 8, 'm', ORO).t(T(0, ya + r * .42, -.18) @ S(1, 1, .5))
def conchiglia(xc, y, r, z, col): # a shell of stucco: a fan of ribs
    R = Pz()
    for a in np.linspace(.12, PI - .12, 9): R += tubo([(xc + .12 * r * math.cos(a), y + .12 * r * math.sin(a), z), (xc + .62 * r * math.cos(a), y + .62 * r * math.sin(a), z + .07), (xc + r * math.cos(a), y + r * math.sin(a), z + .03)], [.04, .085 * r / .5, .10 * r / .5], 7, 'm', col)
    return R + sfera(.10, 9, 6, 'm', col).t(T(xc, y, z + .05))
def ricciolo(x, y, s, k, z, col, giri=3.9, v=1): # a curl of stucco
    t = np.linspace(0, giri, 22); f = k * (1 - .21 * t); return tubo([(x + s * (k - f[i] * math.cos(t[i])), y + v * f[i] * math.sin(t[i]), z) for i in range(22)], [.055 * (1 - .14 * a) + .012 for a in t], 6, 'm', col)
def bottega(C, i, w, hh, legno, c1, c2, tenda=True, n=9): # a shop with its wooden front, the board for its name with a golden border, an awning
    xc = BAIE[i]; C.base(vetrina(0, w, hh, -.34, C.g, legno).t(T(xc, TERRA, 0)) + Pz(q for s in (-1, 1) for q in cubo(.26, hh + .1, .16, 'm', legno, b=.03).t(T(xc + s * (w / 2 + .13), TERRA, .08))) + cubo(w + .64, .66, .18, 'm', legno, b=.04).t(T(xc, TERRA + hh, .09)) + cubo(w + .78, .12, .28, 'm', legno * 1.1, b=.03).t(T(xc, TERRA + hh + .64, .13)))
    b = tubo([(xc + a * (w / 2 + .18), TERRA + hh + .33 + d * .20, .20) for a, d in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], .022, 5, 'm', ORO, False); C.base(b + cresta(xc, TERRA + hh + .20, .19, .17) + Pz(q for s in (-1, 1) for q in sfera(.07, 8, 6, 'm', ORO).t(T(xc + s * .62, TERRA + hh + .33, .19))))
    if tenda: C.tendone(i, w + .5, TERRA + hh - 1.05, TERRA + hh - .02, 1.45, c1, c2, n)
def capitello(x, y, col, oro=None): # a capital with its leaves
    o = col if oro is None else oro; return cubo(.96, .15, .42, 'm', col, b=.03).t(T(x, y + .74, .21)) + Pz(q for m in (0, 1) for a in ((-1, 0, 1) if m == 0 else (-.5, .5)) for q in sfera(.16, 9, 6, 'm', o, 1.5).t(T(x + a * .27, y + .17 + m * .27, .29) @ S(1, 1, .55))) + Pz(q for a in (-1, 1) for q in tornio([(.02, -.07), (.14, -.06), (.16, .05), (.02, .07)], 12, 'm', o).t(T(x + a * .36, y + .58, .34) @ RX(PI / 2)))
def fine(C, H, top, tetto, fondo=12, altre=(), **k): C.fine = C.dati(H=round(H, 3), alto=round(top + .12, 3), tetto=tetto, fondo=fondo, tinte=[[1, 1, 1]] + [[round(float(v), 3) for v in np.clip(h(t) / C.c, .35, 2.6)] for t in altre], **k); return C # altre: the other colours of plaster this house can have

# ================= the six fronts =================
def nobile(): # the noble palace: apricot plaster, travertine; kneeling windows with their grates, the rusticated portal under a balcony, pediments, the great cornice
    C = Casa(101, h('#ecb47c'), TRAV, 5); g, c, c1 = C.g, C.c, C.c1; HG = 6.7; Q = [HG, HG + 5.2, HG + 9.7, HG + 13.6]; H = HG + 16.2
    for i, xc in enumerate(BAIE):
        k = i % 2 # (bays 1 and 2 of the picture are bays 0 and 1 of the house: i = 2 is the special one)
        sp = i % 2 == 0
        if not sp: inginocchiata(C, i, 1.85, 1.46, 2.30, (TERRA, 4.85)); C.fin(i, 4.85, HG - 4.85, 1.10, .42, .86, 'chiusa', (), .30, st=.15, sp=.09); C.base(inferriata(1.12, .86, .06, FERRO).t(T(xc, 5.27, 0)))
        else: portale(C, i, 1.24, 3.25, HG, h('#6d4a30'))
        y = Q[0]
        if sp: C.fin(i, y, 5.2, 1.62, .30, 3.44, 'tende', (.74, .40), st=.24, sp=.15); C.timpano(i, y + 4.06, 2.95, .66, .50, True)
        else: C.fin(i, y, 5.2, 1.52, .98, 2.76, 'tende', (.70,), st=.24, sp=.14); C.timpano(i, y + 4.06, 2.75, .66, .46, False); C.davanzale(i, y + .98, 2.15, .36, .19); C.base(Pz(q for s in (-1, 1) for q in tornio([(.07, 0), (.10, .05), (.06, .12), (.13, .34), (.11, .44), (.06, .60), (.10, .70)], 12, 'm', c1, da=-PI / 2, a=PI).t(T(xc + s * .62, y + .08, .02))) + cubo(1.9, .66, .03, 'm', c * .95).t(T(xc, y + .10, .01)))
        y = Q[1]; C.fin(i, y, 4.5, 1.42, .92, 2.50, 'velo' if sp else 'tende', (.68,), st=.20, sp=.12); C.cappello(i, y + 3.66, 2.25, .36, .26); C.base(Pz(q for s in (-1, 1) for q in mensola_(xc + s * .86, y + 3.66, .18, .46, .26, c1))); C.davanzale(i, y + .92, 2.0); C.scuri(i, y + .92, 1.42, 2.50, SALVIA, .70)
        y = Q[2]; C.fin(i, y, 3.9, 1.34, .86, 2.05, 'tende' if sp else 'velo', (.66,), st=0); riquadro(C, i, y + .86, 1.34, 2.05); C.davanzale(i, y + .86, 1.9); C.scuri(i, y + .86, 1.34, 2.05, SALVIA, .66); (C.fiori(i, y + .84, 1.3, GERANI) if sp else None)
        y = Q[3]; C.fin(i, y, H - y, 1.20, .70, 1.05, 'chiusa' if not sp else 'tende', (), .30, st=.16, sp=.10)
    zoccolo(C, 1.10, [buca(x, 1.24 + .86, 3.25) if i % 2 == 0 else (lambda y: None) for i, x in enumerate(BAIE)]); C.fascia(HG - .34, [(0, 0), (.12, .02), (.14, .24), (.26, .32), (.34, .50), (.36, .64), (0, .70)])
    C.balcone(HG + .34, 1.05, 1.72, 2, ((-1.25, .34), (1.25, .34)), ring=1); C.balcone(HG + .34, 1.05, 1.72, 0, ((-1.25, .34), (1.25, .34)), ring=1)
    C.fascia(Q[1] - .10, [(0, 0), (.10, .03), (.12, .20), (.20, .26), (.20, .36), (0, .40)]); C.fascia(Q[2] - .06, [(0, 0), (.10, .03), (.12, .16), (0, .20)]); C.sporto(H - .35, 1.65, 1.30, 2 / 3); top = H + 1.36
    return fine(C, H, top, dict(tipo='falde', tipo2='coppi', y=round(top, 3), a=0, z0=1.18, z1=1.18, c=[1, 1, 1]), altre=('#e5a088', '#f0c794', '#d98a62'), seq=[0, 0, 1, 0, 0], angoli=1)
def trastevere(): # the house of Trastevere: deep yellow plaster, green shutters, shops under wide arches, iron balconies full of flowers, wooden eaves
    C = Casa(113, h('#e9ab4c'), h('#ecdcbc'), 4); g, c, c1 = C.g, C.c, C.c1; HG = 5.3; Q = [HG, HG + 4.3, HG + 8.3, HG + 12.1]; H = HG + 14.5
    for i, xc in enumerate(BAIE):
        sp = i % 2 == 0
        if not sp: C.arco(i, TERRA, HG, 1.46, 2.55, TERRA, .55, c, .34, .10, vetrina(0, 2.92, 4.41, -.55, g, BOSCO * 1.1, True).t(T(0, TERRA, 0))); C.tendone(i, 3.15, 2.35, 3.45, 1.5, BOSCO * 1.1, PANNA, 9)
        else: bottega(C, i, 2.55, 3.05, ROSSO * .9, ROSSO, PANNA, True, 7); C.base(buco(xc - 2, xc + 2, TERRA, HG, xc - 1.275, xc + 1.275, TERRA, TERRA + 3.05, 'm', c, 0, .34)); C.F.append([1, 1.275, TERRA, TERRA + 3.05, .34, 0]) if i == 2 else None
        y = Q[0]; C.fin(i, y, 4.3, 1.40, .36 if sp else .92, 3.05 if sp else 2.50, 'tende', (.74, .40) if sp else (.68,), st=.20, sp=.09); C.cappello(i, y + 3.66, 2.05, .26, .20); C.scuri(i, y + (.36 if sp else .92), 1.40, 3.05 if sp else 2.50, VERDE, .70)
        if sp: C.balcone(y + .08, .95, 1.45, i, ((-1.05, .24), (1.05, .24)), .20, 0, .52)
        else: C.davanzale(i, y + .92, 1.95); C.fiori(i, y + .90, 1.45, GERANI)
        y = Q[1]; C.fin(i, y, 4.0, 1.34, .90, 2.35, 'velo' if sp else 'tende', (.68,), st=.18, sp=.08); C.davanzale(i, y + .90, 1.85); C.scuri(i, y + .90, 1.34, 2.35, VERDE, .67); (C.fiori(i, y + .88, 1.4, MISTI) if sp else None)
        y = Q[2]; C.fin(i, y, 3.8, 1.28, .84, 2.15, 'tende' if sp else 'chiusa', (.66,), st=.18, sp=.08); C.davanzale(i, y + .84, 1.8); (C.scuri(i, y + .84, 1.28, 2.15, VERDE, .64) if sp else C.base(persiane(xc, y + .84, 1.28, 2.15, VERDE, False)))
        y = Q[3]; C.fin(i, y, H - y, .95, .62, 1.0, 'tende', (), .28, st=.14, sp=.07)
    zoccolo(C, .95, [(lambda x: lambda y: (x - 1.84, x + 1.84))(x) for x in BAIE], .10, col=h('#cdbfa6')); C.fascia(HG - .16, [(0, 0), (.10, .03), (.13, .18), (.20, .24), (.20, .34), (0, .38)]); C.fascia(Q[1] - .08, [(0, 0), (.07, .02), (.08, .16), (0, .18)]); C.fascia(Q[3] - .10, [(0, 0), (.08, .02), (.10, .18), (0, .22)])
    sotto_gronda(C, H - .42, .44, c1); top, p = gronda(C, H, 1.35, LEGNO); return fine(C, H, top, dict(tipo='falde', tipo2='coppi', y=round(top - .12, 3), a=0, z0=p, z1=p, c=[1, 1, 1]), altre=('#e2905a', '#f0c68a', '#d97f6c'))
def rosso(): # Pompeian red between giant pilasters of cream stone: arches with shops, arched windows, a balustrade with its vases, a terrace on the roof
    C = Casa(127, h('#cf5f44'), h('#ebdcc0'), 5); g, c, c1 = C.g, C.c, C.c1; HG = 6.5; Q = [HG, HG + 5.0, HG + 9.5]; H = HG + 13.4; L = Pz(); te = h('#6d4a30')
    for i, xc in enumerate(BAIE):
        sp = i % 2 == 0; C.arco(i, TERRA, HG, 1.38, 3.55, TERRA, .62, c1 * .97, .44, .14, portone(2.76, 3.55, -.5, te, True) if sp else vetrina(0, 2.76, 5.33, -.62, g, te, True).t(T(0, TERRA, 0))); (C.tendone(i, 3.0, 3.25, 4.45, 1.5, h('#c9962f'), PANNA, 9) if not sp else C.base(cubo(.60, .95, .34, 'm', c1, b=.06).t(T(xc, 4.95, .17)) + cresta(xc, 5.16, .36, .28)))
        y = Q[0]; C.arco(i, y, Q[1], .80, y + 2.85, y + .38, .42, c, .24, .13, finestra_dentro(1.60, 2.47, -.40, g, 'tende').t(T(0, y + .38, 0)) + infisso(1.60, 2.47, -.34, 2, (.52,)).t(T(0, y + .38, 0)) + lunetta(.80, -.40, g).t(T(0, y + 2.85, 0))); C.base(Pz(q for s in (-1, 1) for q in cubo(.22, 2.47, .12, 'm', c1, b=.015).t(T(xc + s * .92, y + .38, .06)) + cubo(.34, .18, .18, 'm', c1, b=.02).t(T(xc + s * .92, y + 2.78, .09)))); C.cappello(i, y + 4.12, 2.3, .34, .24)
        y = Q[1]; C.fin(i, y, 4.5, 1.42, .90, 2.45, 'velo' if sp else 'tende', (.68,), st=.22, sp=.13); C.timpano(i, y + 3.56, 2.20, .46, .34, sp); C.davanzale(i, y + .90, 2.0); C.fiori(i, y + .88, 1.45, MISTI) if not sp else None
        y = Q[2]; C.fin(i, y, H - y, 1.30, .86, 1.95, 'tende' if sp else 'velo', (.64,), st=0); riquadro(C, i, y + .86, 1.30, 1.95, .18, .10); C.davanzale(i, y + .86, 1.85)
        x = xc + 2.; L += cubo(.98, .62, .36, 'm', c1, b=.035).t(T(x, HG + .36, .18)) + cubo(.84, .22, .32, 'm', c1, b=.05).t(T(x, HG + .96, .16)) + cubo(.74, H - HG - 2.70, .24, 'm', c1, b=.02).t(T(x, HG + 1.14, .12)) + cubo(.46, H - HG - 3.5, .05, 'm', c1 * .93, b=.015).t(T(x, HG + 1.5, .25)) + capitello(x, H - 1.60, c1)
    C.lesene(HG + .36, H - .70, .40, .26, L); C.base(bugne(-8, 8, TERRA, 5.80, 'm', c1 * .97, g, .52, .11, passo=1, buchi=[buca(x, 1.38, 3.55) for x in BAIE])); C.fascia(HG - .72, [(0, 0), (.14, .03), (.18, .26), (.32, .34), (.40, .56), (.42, .72), (0, .78)])
    C.balcone(HG + .06, .85, mens=((-1.1, .28), (1.1, .28)), ring=2); C.sporto(H - .72, 1.50, 1.15, .5); y = H + .84; P = Pz() # the balustrade: pedestals with their vases, and between them the little columns
    for i, xc in enumerate(BAIE): x = xc + 2; P += cubo(.74, 1.14, .46, 'm', c1, b=.03).t(T(x, y, .42)) + cubo(.88, .14, .60, 'm', c1, b=.03).t(T(x, y + 1.10, .42)) + tornio([(.16, 0), (.18, .08), (.10, .16), (.12, .26), (.32, .62), (.34, .78), (.26, .88), (.34, .96), (.10, 1.0)], 18, 'm', c1).t(T(x, y + 1.24, .42)) + sfera(.34, 10, 7, 'm', h('#5f8a45')).t(T(x, y + 2.28, .42) @ S(1, .8, 1))
    P += cubo(16.4, .20, .36, 'm', c1, b=.03).t(T(0, y, .42)) + cubo(16.4, .18, .42, 'm', c1, b=.04).t(T(0, y + .94, .42)) + Pz(q for xc in BAIE for j in range(9) for q in tornio([(.07, 0), (.11, .05), (.06, .12), (.145, .34), (.12, .44), (.06, .62), (.10, .70), (.10, .76)], 12, 'm', c1).t(T(xc - 1.44 + j * .36, y + .18, .42)))
    C.spo(None, P, ('b', -2., 2., y, y + 1.12, .22, .64), ('b', 1.62, 2.38, y, y + 1.24, .18, .68)); top = y + 2.5
    return fine(C, H, top, dict(tipo='terrazza', tipo2='coppi', y=round(y + .02, 3), a=1.12, z0=.64, z1=.64, c=[1, 1, 1]), altre=('#dfa05a', '#e6b49c', '#b9583f'), seq=[0, 1, 0, 1, 0])
def umbertino(): # the great house of travertine: shops and mezzanine in arches two floors high, windows with their little columns, a loggia under the roof
    C = Casa(139, h('#e4c8a2'), h('#ecdabc'), 5); g, c, c1 = C.g, C.c, C.c1; HG = 8.9; Q = [HG, HG + 4.9, HG + 9.3]; H = HG + 13.7; te = h('#3f5a50')
    for i, xc in enumerate(BAIE):
        sp = i % 2 == 0; r = 1.42; ya = 6.35; F_ = vetrina(0, 2 * r, 4.3, -.70, g, te).t(T(0, TERRA, 0)) + cubo(2 * r, .62, .30, 'm', te, b=.04).t(T(0, 3.9, -.60)) + tubo([(a * 1.2, 4.21 + d * .17, -.43) for a, d in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], .022, 5, 'm', ORO, False) + finestra_dentro(2 * r, 1.84, -.66, g, 'velo').t(T(0, 4.52, 0)) + infisso(2 * r, 1.84, -.60, 3, (.02,), te * 1.1).t(T(0, 4.52, 0)) + lunetta(r, -.66, g, 5).t(T(0, ya, 0)) + cresta(0, 4.06, -.42, .17)
        C.arco(i, TERRA, HG, r, ya, TERRA, .74, c1 * .95, .46, .15, F_); C.tendone(i, 3.05, 2.65, 3.85, 1.5, h('#b0452f') if sp else te * 1.1, PANNA, 9); C.base(cubo(.60, .92, .32, 'm', c1, b=.06).t(T(xc, ya + r - .06, .16)))
        y = Q[0]; C.fin(i, y, 4.9, 1.50, .40, 3.05, 'tende', (.72, .38), st=.16, sp=.10); C.timpano(i, y + 3.76, 2.85, .56, .46, sp, False); C.base(Pz(q for s in (-1, 1) for q in tornio([(.17, 0), (.18, .10), (.13, .18), (.125, 2.55), (.17, 2.66), (.20, 2.82), (.20, 2.90)], 16, 'm', c1, da=-PI / 2, a=PI).t(T(xc + s * 1.08, y + .76, .05)) + cubo(.46, .46, .28, 'm', c1, b=.03).t(T(xc + s * 1.08, y + .30, .14))) + cubo(2.75, .14, .24, 'm', c1, b=.02).t(T(xc, y + 3.64, .12)))
        y = Q[1]; C.fin(i, y, 4.4, 1.42, .88, 2.45, 'velo' if sp else 'tende', (.68,), st=0); riquadro(C, i, y + .88, 1.42, 2.45, .20, .12); C.cappello(i, y + 3.70, 2.3, .32, .24); C.davanzale(i, y + .88, 2.0); C.scuri(i, y + .88, 1.42, 2.45, TORTORA, .70)
        y = Q[2]; C.arco(i, y, H, 1.30, y + 2.35, y + .20, 1.0, c, .26, .10, piano((-1.30, y + .20, -1.0), (2.6, 0, 0), (0, 3.5, 0), 'm', c * .82) + finestra_dentro(1.5, 2.6, -.96, g, 'tende').t(T(0, y + .2, 0)) + infisso(1.5, 2.6, -.92, 2, (.72,)).t(T(0, y + .2, 0))); C.base(cubo(.42, .62, .24, 'm', c1, b=.05).t(T(xc, y + 3.56, .12)))
    C.base(bugne(-8, 8, TERRA, 8.15, 'm', c * 1.0, g, .57, .12, passo=1.333, buchi=[buca(x, 1.42, 6.35, .38) for x in BAIE])); C.fascia(HG - .76, [(0, 0), (.16, .03), (.20, .28), (.34, .36), (.42, .58), (.44, .76), (0, .82)]); C.balcone(HG + .06, .95, mens=((-1.2, .30), (1.2, .30)), ring=2)
    C.fascia(Q[2] - .34, [(0, 0), (.12, .03), (.15, .20), (.28, .28), (.34, .44), (.36, .54), (0, .58)]); C.balcone(Q[2] + .20, .30, None, None, (), .01, ring=2, alto=.95) if False else None
    for i, xc in enumerate(BAIE): C.base(Pz(q for j in range(7) for q in tornio([(.06, 0), (.10, .05), (.055, .12), (.13, .32), (.11, .42), (.055, .60), (.09, .70)], 12, 'm', c1).t(T(xc - 1.08 + j * .36, Q[2] + .34, -.14))) + cubo(2.6, .14, .26, 'm', c1, b=.03).t(T(xc, Q[2] + 1.04, -.14)) + cubo(2.6, .16, .26, 'm', c1, b=.02).t(T(xc, Q[2] + .20, -.14)))
    C.sporto(H - .30, 1.60, 1.30, .8); top = H + 1.36; return fine(C, H, top, dict(tipo='falde', tipo2='coppi', y=round(top, 3), a=0, z0=1.18, z1=1.18, c=[1, 1, 1]), altre=('#e6c29c', '#dfb8a2'), seq=[0, 1, 0, 1, 0])
def aria(): # «the colour of the air»: the pale blue that the houses of the eighteenth century had, white stucco in curls and shells, iron balconies with a round belly
    C = Casa(151, h('#b7c3c6'), h('#eee4d0'), 4); g, c, c1 = C.g, C.c, C.c1; HG = 5.7; Q = [HG, HG + 4.9, HG + 9.2]; H = HG + 12.9; te = h('#5f7f86')
    for i, xc in enumerate(BAIE):
        sp = i % 2 == 0; C.arco(i, TERRA, HG, 1.30, 3.05, TERRA, .60, c1 * .95, .36, .12, portone(2.6, 3.05, -.5, te, True) if sp else vetrina(0, 2.6, 4.75, -.60, g, te, True).t(T(0, TERRA, 0))); (C.tendone(i, 2.9, 2.75, 3.85, 1.4, h('#d98a9a'), PANNA, 9) if not sp else None); C.base(conchiglia(xc, 4.44, .44, .14, c1))
        for m, (y, al, w, a, hh) in enumerate(((Q[0], 4.9, 1.50, .36, 3.05), (Q[1], 4.3, 1.40, .84 if sp else .34, 2.30 if sp else 2.80))):
            C.fin(i, y, al, w, a, hh, 'tende' if (m + sp) % 2 else 'velo', (.72, .38) if a < .5 else (.68,), st=.20, sp=.11); yt = y + a + hh
            C.base(Pz(q for s in (-1, 1) for q in ricciolo(xc + s * (w / 2 + .02), yt + .30, s, .25, .13, c1) + ricciolo(xc + s * (w / 2 + .22), y + a + hh * .52, s, .15, .10, c1, 3.6, -1) + tubo([(xc + s * (w / 2 + .24), y + a + hh * .5, .09), (xc + s * (w / 2 + .34), y + a + hh * .30, .10), (xc + s * (w / 2 + .22), y + a + .12, .09)], [.05, .06, .03], 6, 'm', c1)))
            if m == 0: C.spo(i, conchiglia(xc, yt + .34, .46, .16, c1) + cubo(1.0, .12, .30, 'm', c1, b=.03).t(T(xc, yt + .22, .15)), ('t', 0., 1.15, yt + .20, yt + .34, yt + .86, .24, 1))
            else: C.cappello(i, yt + .36, w + .75, .26, .18); C.base(ghirlanda(xc, yt + .34, .9, .10, .12, c1, g))
            if a < .5: C.balcone(y + .06, .92, 1.42, i, ((-1.0, .24), (1.0, .24)), .20, 1, .56)
            else: C.davanzale(i, y + a, 1.95); C.fiori(i, y + a - .02, 1.45, MISTI)
        y = Q[2]; C.fin(i, y, H - y, 1.26, .78, 1.85, 'tende' if sp else 'velo', (.64,), st=.18, sp=.10); C.davanzale(i, y + .78, 1.8); C.scuri(i, y + .78, 1.26, 1.85, h('#f0e8d8') * .92, .62); C.base(ricciolo(xc - .1, y + 2.92, -1, .17, .10, c1) + ricciolo(xc + .1, y + 2.92, 1, .17, .10, c1))
        x = xc + 2; C.base(cubo(.50, Q[2] - HG - .5, .07, 'm', c1, b=.02).t(T(x, HG + .2, .035)) + cubo(.30, Q[2] - HG - 1.5, .03, 'm', c * 1.02, b=.01).t(T(x, HG + .7, .075)) + conchiglia(x, Q[2] - .62, .26, .10, c1) + cubo(.44, H - Q[2] - .6, .06, 'm', c1, b=.02).t(T(x, Q[2] + .25, .03)))
    C.base(bugne(-8, 8, TERRA, 5.05, 'm', c1 * .96, g, .545, .09, passo=1.333, buchi=[buca(x, 1.30, 3.05, .30) for x in BAIE])); C.fascia(HG - .60, [(0, 0), (.12, .03), (.16, .22), (.28, .28), (.34, .46), (.35, .58), (0, .62)]); C.fascia(Q[2] - .16, [(0, 0), (.10, .03), (.13, .18), (.22, .24), (.24, .36), (0, .40)])
    C.sporto(H - .30, 1.25, 1.10, 1.0, False); top = H + 1.0; return fine(C, H, top, dict(tipo='falde', tipo2='coppi', y=round(top, 3), a=0, z0=.98, z1=.98, c=[1, 1, 1]), altre=('#dcd9b8', '#e2bfae', '#bccaa0'))
def torre_(): # the tower house: bands of brick and tufa, pointed by time; double windows on a thin column, a niche with a golden cockatiel and its lamp, an open loggia under wooden eaves
    C = Casa(163, h('#cc875c'), h('#e0cba6'), 3); g, c, c1 = C.g, C.c, C.c1; HG = 5.6; Q = [HG, HG + 4.3, HG + 8.4, HG + 12.5]; H = HG + 16.6
    for i, xc in enumerate(BAIE):
        sp = i % 2 == 0; C.arco(i, TERRA, HG, 1.34, 2.95, TERRA, .62, c1 * .93, .50, .14, portone(2.68, 2.95, -.5, LEGNO * .8, True) if sp else vetrina(0, 2.68, 4.69, -.62, g, LEGNO * .8, True).t(T(0, TERRA, 0))); (C.tendone(i, 2.95, 2.65, 3.75, 1.4, h('#c9962f'), PANNA, 9) if not sp else None)
        for m, y in enumerate(Q[:3]):
            if m == 1 and sp: # the niche: a little roof, the golden cockatiel in an oval of blue, a lamp on its arm
                C.base(piano((xc - 2, y, 0), (4, 0, 0), (0, Q[2] - y, 0), 'm', c)); N = tornio([(1.02, 0), (1.02, .14), (.90, .20), (.80, .12), (.78, 0)], 32, 'm', c1).t(T(xc, y + 2.10, 0) @ RX(PI / 2) @ S(.80, 1, 1.12)) + disco(.80, 32, 'm', h('#3f6fa0')).t(T(xc, y + 2.10, .03) @ RX(PI / 2) @ S(.80, 1, 1.12)); O = ORO * .97
                N += sfera(.27, 14, 10, 'm', O).t(T(xc, y + 1.95, .12) @ S(.9, 1.45, .55)) + sfera(.17, 12, 9, 'm', O).t(T(xc + .05, y + 2.42, .18) @ S(1, 1, .8)) + cresta(xc + .02, y + 2.44, .18, .26, O) + tubo([(xc - .05, y + 1.75, .12), (xc - .16, y + 1.45, .10), (xc - .20, y + 1.25, .08)], [.10, .07, .02], 7, 'm', O) + sfera(.05, 8, 6, 'm', h('#f0f0e8')).t(T(xc + .20, y + 2.40, .24)); C.base(N)
                C.spo(i, timpano(xc, y + 3.22, 2.0, .48, .55, 'm', c1) + tubo([(xc, y + 3.2, .30), (xc, y + 3.0, .42)], .02, 5, 'm', FERRO) + sfera(.13, 10, 8, 'vetro', h('#ffe2a0')).t(T(xc, y + 2.94, .42)).luce(1.), ('t', 0., 2.0, y + 3.18, y + 3.42, y + 4.05, .55, 0)); continue
            C.arco(i, y, Q[m + 1], .98, y + 2.35, y + .72, .42, c, .30, .10, bifora(1.96, 1.63, .98, c1, g).t(T(0, y + .72, 0))); C.davanzale(i, y + .72, 2.35, .30, .18); (C.fiori(i, y + .70, 1.7, GERANI if m else MISTI) if (m + sp) % 2 == 0 else None)
        y = Q[3]; C.arco(i, y, H, 1.48, y + 2.20, y + .95, 1.15, c, .30, .10, piano((-1.48, y + .95, -1.15), (2.96, 0, 0), (0, 2.75, 0), 'm', c * .62) + finestra_dentro(1.3, 2.2, -1.12, g, 'tende').t(T(0, y + .95, 0)))
        L = C.base(cubo(.30, 1.25, .30, 'm', c1, b=.02).t(T(xc + 2, y + .95, .03)))
    C.spo(None, Pz(q for x in BAIE for q in tornio([(.26, 0), (.27, .10), (.19, .20), (.18, .30), (.165, 1.05), (.20, 1.14), (.28, 1.24), (.30, 1.34)], 18, 'm', c1, da=-PI / 2, a=PI).t(T(x + 2, Q[3] + .95, .02))), ('b', 1.80, 2.20, Q[3] + .95, Q[3] + 2.28, 0, .20))
    def fori(x): # what the bands of tufa must leave free, at every height
        def f(y):
            for m in range(3):
                if Q[m] + .50 < y < Q[m] + 3.75: d = y - Q[m] - 2.35; return (x - (1.34 if d < 0 else math.sqrt(max(0, 1.36 ** 2 - d * d)) + .02), x + (1.34 if d < 0 else math.sqrt(max(0, 1.36 ** 2 - d * d)) + .02)) if d < 1.36 else None
            if y > Q[3] - .4: d = y - Q[3] - 2.20; return (x - 1.9, x + 1.9) if d < 0 else (x - math.sqrt(max(0, 1.86 ** 2 - d * d)), x + math.sqrt(max(0, 1.86 ** 2 - d * d))) if d < 1.86 else None
        return f
    for j, y in enumerate(np.arange(HG + .55, H - .25, .70)): C.base(bugne(-8, 8, y, y + .20, 'm', mx(c, c1, .62), g, .20, .016, .014, .40, [fori(x) for x in BAIE]))
    C.base(bugne(-8, 8, TERRA, 5.05, 'm', c1 * .93, g, .545, .10, passo=.8, buchi=[buca(x, 1.34, 2.95, .42) for x in BAIE])); C.fascia(HG - .46, [(0, 0), (.14, .03), (.18, .22), (.26, .28), (.28, .44), (0, .48)])
    for y in (Q[1], Q[2]): C.fascia(y - .10, [(0, 0), (.10, .02), (.12, .10), (.07, .18), (0, .20)])
    C.fascia(Q[3] - .22, [(0, 0), (.14, .04), (.18, .24), (.30, .34), (.32, .46), (0, .52)]); C.fiori_ = None
    for i in (0, 1, 2, 3): C.spo(i, fiori(BAIE[i], Q[3] + .93, 2.7, .12, g, MISTI), ('b', -1.35, 1.35, Q[3] + .90, Q[3] + 1.42, -.06, .32))
    top, p = gronda(C, H, 1.40, LEGNO); return fine(C, H, top, dict(tipo='falde', tipo2='coppi', y=round(top - .12, 3), a=0, z0=p, z1=p, c=[1, 1, 1]), altre=('#c87c58', '#d9a272'), seq=[0, 1, 0])

# ================= the patches =================
def coppi_(): g = np.random.default_rng(5); return coppi(0, 8, 5, h('#cf8260'), g, .25, .42), 8, 5
def fianco_(): # the blank side of a house: plaster, a few bricks that show where it has fallen (the colour comes from the house)
    g = np.random.default_rng(8); x, y = np.meshgrid(np.linspace(0, 6, 61), np.linspace(0, 6, 61)); q = pelle(np.stack([x, y, 0 * x], 2), 'm')[0]; n = .5 + .5 * np.sin(q.v[:, 0] * 2.1 + 1.3 * np.sin(q.v[:, 1] * 1.05)) * np.cos(q.v[:, 1] * 1.05); q.c = np.array([.84, .82, .80])[None] * (.955 + .045 * n)[:, None]; R = Pz([q])
    for cx, cy, rr in ((1.5, 4.4, .62), (4.5, 1.7, .78)):
        for j in range(-9, 10):
            for i in range(-5, 6):
                bx, by = cx + (i + (.5 if j % 2 else 0)) * .27, cy + j * .09
                if ((bx - cx) / rr) ** 2 + ((by - cy) / (rr * .8)) ** 2 < 1 + .35 * (g.random() - .5): R += cubo(.25, .075, .02, 'm', np.array([.66, .47, .38]) * (1 + .25 * (g.random() - .5)), 'XxYyZ').t(T(bx, by, .004))
    return R, 6, 6
def cantone_(): # the quoins of a corner, long and short, one over the other: 1.2 x 4.2 m, against nothing
    g = np.random.default_rng(9); R = Pz(); a = 4.2 / 8
    for j in range(8): l = 1.16 if j % 2 == 0 else .78; R += cubo(l, a - .03, .14, 'm', TRAV * (1 + .07 * (g.random() - .5)), 'XxYyZ', .035).t(T(l / 2, j * a + .015, .07))
    return R, 1.2, 4.2
def ringhiera(tipo): # 4 m of railing, 1 m high, photographed against nothing
    def f():
        c = FERRO * 1.5; R = Pz()
        if tipo == 2: # a balustrade of stone
            c = h('#f4e9d4'); R += cubo(4.02, .17, .18, 'm', c, b=.02).t(T(2, 0, 0)) + cubo(4.02, .18, .22, 'm', c, b=.03).t(T(2, .82, 0))
            for i in range(12): R += tornio([(.06, .16), (.095, .21), (.055, .27), (.13, .44), (.11, .53), (.055, .68), (.09, .76), (.09, .84)], 14, 'm', c).t(T((i + .5) * 4 / 12, 0, 0))
            return R, 4, 1
        R += cubo(4.02, .065, .07, 'm', c).t(T(2, .935, 0)) + cubo(4.02, .045, .05, 'm', c).t(T(2, .04, 0)) + cubo(4.02, .035, .04, 'm', c).t(T(2, .74, 0)); n = 24
        for i in range(n): x = (i + .5) * 4 / n; R += tubo([(x, .05, 0), (x, .94, 0)], .020, 6, 'm', c, False)
        if tipo == 0: # rings under the rail
            for i in range(n // 2): x = (i + .5) * 8 / n; R += tubo([(x + .085 * math.cos(a), .84 + .085 * math.sin(a), .02) for a in np.linspace(0, 2 * PI, 17)], .018, 5, 'm', c, False)
        else: # leaves and curls of beaten iron, a golden flower in the middle
            for i in range(4):
                xc = i + .5
                for s in (-1, 1): # a lyre: two long curls that lean on each other, rolled up at both ends
                    t = np.linspace(0, 1, 30); R += tubo([(xc + s * (.07 + .19 * math.sin(PI * a) + .10 * (1 - a) * math.cos(6.5 * (1 - a)) * (a < .5)), .10 + .60 * a, .03) for a in t], .028, 6, 'm', c, False); w = np.linspace(0, 5.2, 24); R += tubo([(xc + s * (.33 - (.13 - .021 * a) * math.cos(a)), .58 + (.13 - .021 * a) * math.sin(a), .03) for a in w], .022, 6, 'm', c, False)
                R += sfera(.075, 10, 7, 'm', ORO).t(T(xc, .40, .05)) + sfera(.05, 8, 6, 'm', ORO).t(T(xc + .5, .40, .04))
        return R, 4, 1
    return f
def altana_(): # the open room on the roofs: three arches between small pillars, flowers, its own eaves. 8 x 3.6 m
    g = np.random.default_rng(12); c, c1 = h('#edb784'), TRAV; R = Pz(); k = 8 / 3
    for i in range(3): xc = k * (i + .5); R += muro_arco(xc - k / 2, xc + k / 2, 0, 3.15, xc, 1.05, 1.72, .85, 'm', c, .5) + archivolto(xc, 1.05, 1.72, .18, .07, 'm', c1, n=9) + piano((xc - k / 2, 0, 0), (k, 0, 0), (0, .85, 0), 'm', c) + piano((xc - 1.05, .85, -.5), (2.1, 0, 0), (0, 2.0, 0), 'm', c * .55) + finestra_dentro(1.0, 1.7, -.46, g, 'tende').t(T(xc, .85, 0)) + cubo(2.3, .12, .16, 'm', c1, b=.02).t(T(xc, .80, .06)) + fiori(xc, .90, 1.9, .16, g, MISTI if i % 2 else GERANI)
    R += cubo(8.1, .20, .30, 'm', c1, b=.03).t(T(4, 3.10, .12)); tg = h('#c8795a')
    for i in range(32): x = (i + .5) * .25; t = np.linspace(0, PI, 7); R += poligono([(x - .115 * math.cos(s), 3.34 + .11 * math.sin(s), .42) for s in t], 'm', tg * (1 + .3 * (g.random() - .5))) + cubo(.25, .10, .1, 'm', tg * .6).t(T(x, 3.27, .30))
    return R + piano((0, 3.44, .30), (8, 0, 0), (0, .2, 0), 'm', tg * .9), 8, 3.6
def foglia_(p, n, su, l, c, punte=5): # a leaf with its points, turned towards n
    n = n / np.linalg.norm(n); a = np.cross(su, n); a /= np.linalg.norm(a); b = np.cross(n, a); P = []
    for i in range(2 * punte + 1): t = -PI / 2 + 2 * PI * i / (2 * punte); r = (l if i % 2 else l * .62) * (.72 if i in (0, 2 * punte) else 1); P.append(p + a * r * math.cos(t) * .92 + b * r * math.sin(t))
    return Patch(np.array([p + n * l * .16] + P), np.array([(0, i + 1, i + 2, i + 2) for i in range(2 * punte)]), np.zeros((2 * punte + 2, 2)), 'm', np.array([c] * (2 * punte + 2)), np.zeros((2 * punte + 2, 2)))
def rampicante_(): # the climbing plant: 4 x 6 m, thick at the bottom and in the middle, loose at the edges, with a fall of flowers
    g = np.random.default_rng(21); R = Pz(); ra = []
    for k in range(7):
        x, y, a = 2 + (g.random() - .5) * 1.3, 0., PI / 2 + (g.random() - .5) * .7; L = [(x, y, .03)]
        for _ in range(34): a += (g.random() - .5) * .62 - (a - PI / 2) * .10; x = min(3.35, max(.65, x + .17 * math.cos(a))); y += .17 * math.sin(a); L.append((x, y, .03 + .02 * g.random())); (L.append(L[-1]) if False else None)
        ra.append(L); R += tubo(L, np.linspace(.045, .012, len(L)), 5, 'm', h('#6a4a34'), False)
    V = [h('#4f8040'), h('#6c9a48'), h('#3f6a3a'), h('#86ad55')]; FI = [h('#c85fa8'), h('#d984c0'), h('#b04a92')]
    for L in ra:
        for x, y, z in L:
            for _ in range(15):
                q = np.array([x + g.normal() * (.26 + .12 * (1 - abs(y / 6 - .5))), y + g.normal() * .20, .08 + .22 * g.random() ** 2])
                if not (.12 < q[0] < 3.88 and .02 < q[1] < 5.88): continue
                fi = y > 3.4 and g.random() < .34; c = (FI if fi else V)[g.integers(3 if fi else 4)] * (1 + .25 * (g.random() - .5)); R += Pz([foglia_(q, np.array([g.normal() * .45, .35 + .3 * g.normal(), 1.]), np.array([.3 * g.normal(), -1., 0.]), .095 + .055 * g.random(), c, 4 if fi else 5)])
    return R, 4, 6
def siepe_(): # what grows on the terraces: lemon trees and oleanders in their pots, 4 x 1.6 m
    g = np.random.default_rng(33); R = Pz()
    for i in range(4):
        x = .5 + i; cv = h('#c9764e') * (1 + .15 * (g.random() - .5)); R += tornio([(.16, 0), (.25, .30), (.27, .31), (.27, .38), (.22, .38)], 16, 'm', cv).t(T(x, 0, 0)) + tubo([(x, .3, 0), (x + .03, .62, 0)], .03, 6, 'm', h('#6a4a34'))
        for _ in range(230): d = g.normal(size=3); d /= np.linalg.norm(d); q = np.array([x, .98, 0]) + d * np.array([.42, .46, .36]) * (.62 + .38 * g.random()); f = g.random(); c = h('#f2c62f') if i % 2 == 0 and f < .10 else h('#e87aa4') if i % 2 and f < .20 else [h('#4f8040'), h('#6c9a48'), h('#3f6a3a')][g.integers(3)] * (1 + .2 * (g.random() - .5)); R += Pz([foglia_(q, d + np.array([0, .3, .5]), np.array([0, -1., .2]), .085 + .03 * g.random(), c, 4)])
    return R, 4, 1.6
CASE = dict(nobile=nobile, trastevere=trastevere, rosso=rosso, umbertino=umbertino, aria=aria, torre=torre_)
TOPPE = dict(coppi=coppi_, fianco=fianco_, cantone=cantone_, ring0=ringhiera(0), ring1=ringhiera(1), ring2=ringhiera(2), altana=altana_, rampicante=rampicante_, siepe=siepe_)
if 'libreria' not in ARG: lavora(CASE, TOPPE, dict(coppi=32, fianco=32, cantone=40, ring0=72, ring1=72, ring2=72, altana=32, rampicante=44, siepe=48))
