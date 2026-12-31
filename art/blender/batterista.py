"""Il batterista gigante della pista Jazz (game/batterista.js): una calopsita in frac, seduta sull'insegna luminosa sopra la strada. Disegno nostro.
Una pelle sola con le ossa (bacino, busto, testa, becco, ciuffo, occhi e palpebre, braccia, avambracci, mani con la bacchetta, gambe, scarpe): nel gioco e' un disegno solo.
Le penne della testa sono messe una per una e poi "fotografate" sulla pelle, come quelle della mamma del nido. Una unita' = 11,5 metri nel gioco; y = 0 dove siede, z verso chi arriva.
blender --background --python batterista.py -- cartella_uscita [campioni] [prova] [solo_foto] [pezzi=testa,busto,...]
Scrive batterista.json (forme e pesi), batterista.webp (colore) e batterista_n.webp (rosso e verde: rilievo; blu: quanto e' lucido)."""
import os
QUI_B = os.path.dirname(os.path.abspath(__file__)); exec(open(os.path.join(QUI_B, 'nidi_forno.py'), encoding='utf-8').read())
D_ = open(os.path.join(QUI_B, 'draghetto.py'), encoding='utf-8').read()
for a_, b_ in (('A3 = lambda', 'OC, OR, OD'), ('def rete_(', '# ================= I COLORI'), ('def fr(P, k)', 'def colori('), ('def magra(', 'sc = pulito(1.)')): exec(D_[D_.index(a_):D_.index(b_)])
f4 = np.float32; PASSO = .016 if PROVA else .0085; SOLO_FOTO = 'solo_foto' in ARG; QUALI = next((a[6:].split(',') for a in ARG if a.startswith('pezzi=')), None)
def linea(xs, ys, n=90): P = curva(np.c_[np.asarray(xs, float) * 1., ys, np.zeros(len(xs))], n); o = np.argsort(P[:, 0]); a, b = P[o, 0], P[o, 1]; return lambda v: np.interp(v, a, b).astype(f4) # una linea morbida che passa per i punti
def cr3(P): # le tre direzioni di un punto qualunque: serve alle funzioni che vogliono X, Y, Z
    return P[..., 0], P[..., 1], P[..., 2]
def cresta_(q): q = q - np.floor(q); return (.5 + .5 * np.cos(2 * math.pi * q)) ** 2 # una piega tonda in cima e stretta in fondo
def lungo(X, Y, Z, a, b): a, b = A3(*a), A3(*b); d = b - a; return ((X - a[0]) * d[0] + (Y - a[1]) * d[1] + (Z - a[2]) * d[2]) / (d @ d)
# ================= IL BUSTO: camicia, gile' di picche', giacca con i rever di raso, colletto ad alette, papillon =================
def corpo0(X, Y, Z):
    x = np.abs(X); d = ell_(x, Y, Z, (0, .43, .05), (.525, .46, .465)); d = fus(d, ell_(x, Y, Z, (0, .88, -.01), (.44, .44, .35)), .22); d = fus(d, cap_(x, Y, Z, (0, 1.125, -.04), (.42, 1.035, -.05), .20, .166), .14); return fus(d, cap_(x, Y, Z, (0, 1.10, -.03), (0, 1.42, .0), .21, .195), .08)
XE = linea([-.30, .14, .22, .29, .35, .43, .60, .80, 1.00, 1.20, 1.36], [1.2, .72, .58, .46, .375, .315, .262, .218, .176, .128, .09]) # il bordo davanti della giacca: in basso scappa verso i fianchi
XL = linea([.55, .62, .80, .95, 1.055], [.27, .300, .378, .445, .500]); XM = linea([1.055, 1.12, 1.22, 1.36], [.415, .365, .285, .20]) # il rever fino alla punta, poi il collo della giacca
VY = linea([0, .06, .13, .20, .30, .6], [.735, .80, .945, 1.12, 1.36, 2.0]); GB = linea([0, .10, .20, .40, .7], [.215, .130, .20, .27, .33])
def tondo_(X, Y, Z, c, r): return np.sqrt((X - c[0]) ** 2 + (Y - c[1]) ** 2 + (Z - c[2]) ** 2) - r
def davanti(y, x=0.): # dove sta la pelle davanti, a quell'altezza
    a, b = 0., .9
    for _ in range(40): m = (a + b) / 2; a, b = (m, b) if float(corpo0(*[np.array([q], f4) for q in (x, y, m)])[0]) < 0 else (a, m)
    return a
ZB = davanti(1.285)
def papillon(X, Y, Z):
    x = np.abs(X); d = None
    for dz, gi, k in ((.050, .05, 1.), (.018, -.16, 1.04)): # due paia di fiocchi, uno dietro l'altro
        y = Y - 1.285 - gi * x; z = Z - (ZB + dz) + .42 * x * x; h = (.040 + .118 * sm(.02, .30, x) ** 1.25) * k; t = .018 + .040 * np.maximum(np.sin(math.pi * np.clip(x / .36, 0, 1)), 0) ** .8; an = np.arctan2(y, x + .015); q = (np.sqrt((y / h) ** 2 + (z / t) ** 2) - 1) * t - .013 * cresta_(an * 1.55 + .5) * sm(.33, .08, x) * sm(.02, .06, x); q = tag(q, x - (.300 + .035 * (np.abs(y) / .13) ** 2) * k, .030); d = q if d is None else np.minimum(d, q)
    return np.minimum(d, ell_(X, Y, Z, (0, 1.285, ZB + .070), (.060, .070, .050)) - .006 * cresta_(X / .040))
def strati(X, Y, Z): # ogni capo per conto suo
    x = np.abs(X); b = corpo0(X, Y, Z); dav = Z > -.06; ap = np.where(dav, XE(Y) - x, -.35).astype(f4); fuori = np.where(dav, 0, .5).astype(f4); L = {}
    pg = .010 * np.exp(-((Y - .60) / .16) ** 2) * (cresta_(Y * 9 + 1.3 * x + .5 * np.sin(5 * x)) - .4) * sm(.22, .40, x) # la giacca tira al bottone
    L['camicia'] = b - .003 * (np.abs(x - .045) < .010) * (Y > .7); L['gile'] = tag(b - .020, np.maximum(np.maximum(Y - VY(x), GB(x) - Y), fuori), .010); L['revgile'] = tag(b - .032, np.maximum(np.maximum(np.abs(Y - VY(x) + .045 + .10 * x) - .050 - .05 * x, x - .30), fuori), .010)
    L['giacca'] = tag(b - .046 - pg, np.maximum(ap, .08 - Y - .35 * np.clip(-Z, 0, .2)), .016); r = np.where(Y < 1.056, XL(Y), XM(Y)); L['raso'] = tag(b - .070 - .016 * sm(-.10, 0., x - r), np.maximum(np.maximum(np.maximum(ap + .004, x - r), np.maximum(.555 - Y, Y - 1.345)), fuori), .014)
    L['colletto'] = np.minimum(tag(b - .024, np.abs(Y - 1.335) - .072, .012), tag(b - .046, np.maximum(np.abs(x - .092) * 1.0 + np.abs(Y - 1.362) * 1.15 - .062, fuori), .010)); L['papillon'] = papillon(X, Y, Z)
    q = [tondo_(x, Y, Z, (float(XE(np.array([y]))[0]) + .050, y, davanti(y, float(XE(np.array([y]))[0]) + .050) + .050), .024) for y in (.455, .565)]; L['bottoni'] = np.minimum(*q); L['perle'] = np.minimum.reduce([tondo_(X, Y, Z, (0, y, davanti(y) + .022), .019) for y in (.34, .46, .58, .69)]); L['oro'] = np.minimum.reduce([tondo_(X, Y, Z, (0, y, davanti(y) + .004), .017) for y in (.86, 1.00)]); return L
def busto(X, Y, Z): return np.minimum.reduce(list(strati(X, Y, Z).values()))
# ================= LE BRACCIA (quella con x > 0: l'altra e' il suo specchio) =================
SP, GO, PO = A3(.455, 1.070, -.05), A3(.800, .700, .060), A3(.735, .860, .545); AF = vN(PO - GO); INT = vN(vN(SP - GO) + vN(PO - GO)) # spalla, gomito, polso
def frastaglio(X, Y, Z, a, b, c, A, k, w=.30): # le pieghe di una manica o di un pantalone: si stringono dentro la piega del gomito o del ginocchio
    t = np.clip(lungo(X, Y, Z, a, b), -.2, 1); s = np.clip(lungo(X, Y, Z, b, c), 0, 1.2); u = np.where(s > 0, 1 + s, t); i = vN(vN(A3(*a) - A3(*b)) + vN(A3(*c) - A3(*b))); q = np.stack([X - b[0], Y - b[1], Z - b[2]], -1); d = q @ i / np.maximum(np.sqrt((q * q).sum(-1)), 1e-3); lato = np.cross(i, vN(A3(*c) - A3(*a))); e = q @ lato
    return A * (np.exp(-((u - 1) / (w * .74)) ** 2) * sm(.05, .95, d) * (cresta_(u * k * .80 + 3.2 * e * (u - 1) + .18 * np.sin(11 * e + 3 * u)) - .35) + .44 * np.exp(-((u - .42) / .30) ** 2) * (cresta_(u * k * .34 + 3.4 * e + .30 * np.sin(4 * u + 5 * e)) - .35) * (.50 + .50 * np.sin(6 * e + 2.3 * u)) + .42 * np.exp(-((u - 1.80) / .17) ** 2) * (cresta_(u * k * .52 - 2.8 * e + .22 * np.sin(9 * e)) - .35) * (.55 + .45 * np.sin(5 * e - 3 * u + 1)))
def stiro(X, Y, Z, a, b, c, A, w=.030): # la riga del ferro da stiro, davanti: dalla coscia allo stinco
    q = np.stack([X - b[0], Y - b[1], Z - b[2]], -1); i = -vN(vN(A3(*a) - A3(*b)) + vN(A3(*c) - A3(*b))); D = 0.
    for v, m in ((vN(A3(*a) - A3(*b)), np.clip(lungo(X, Y, Z, b, a) * 6, 0, 1)), (vN(A3(*c) - A3(*b)), np.clip(lungo(X, Y, Z, b, c) * 6, 0, 1))): f = vN(i - v * (i @ v)); p = q - (q @ v)[..., None] * v; D = np.maximum(D, m * np.exp(-(1 - (p @ f) / np.maximum(np.sqrt((p * p).sum(-1)), 1e-3)) / w))
    return A * D
def braccio(X, Y, Z):
    m = fus(cap_(X, Y, Z, SP, GO, .176, .138), cap_(X, Y, Z, GO, PO, .138, .112), .05) - frastaglio(X, Y, Z, SP, GO, PO, .030, 7.5); fi = lungo(X, Y, Z, GO, PO); m = tag(m, (fi - 1) * .515, .016); return m
def polsino(X, Y, Z): return tag(cap_(X, Y, Z, PO - AF * .08, PO + AF * .09, .100, .097), (lungo(X, Y, Z, GO, PO) - 1) * .515 - .030, .014)
MO = vN(A3(1, 0, 0) - AF * AF[0]); MU = np.cross(AF, MO) * -1.; MU = MU if MU[1] > 0 else -MU # la mano: in fuori, in su
mano_ = lambda a, o, u: PO + AF * a + MO * o + MU * u
BA = vN(AF * .94 - MO * .27 + MU * .10); BG = mano_(.165, .012, -.040) # la bacchetta: direzione, e dove la stringe
DITA = [[(a, .050, .040), (a + .012, .098, -.004), (a + .014, .078, -.074), (a + .006, .010, -.094), (a, -.030, -.074)] for a in (.075, .125, .175, .222)]; POLL = [(.055, -.055, .010), (.130, -.082, -.020), (.200, -.050, -.034), (.232, -.012, -.022)]
def mano(X, Y, Z):
    d = ell_(*[(X - (PO + AF * .125 + MU * .008)[0]) * e[0] + (Y - (PO + AF * .125 + MU * .008)[1]) * e[1] + (Z - (PO + AF * .125 + MU * .008)[2]) * e[2] for e in (MO, MU, AF)], (0, 0, 0), (.080, .066, .125)); d = fus(d, cap_(X, Y, Z, PO, PO + AF * .06, .090, .072), .03)
    for D in DITA + [POLL]:
        q = [mano_(*p) for p in D]; r = np.linspace(.030, .019, len(q)); c = np.minimum.reduce([cap_(X, Y, Z, a, b, r[i], r[i + 1]) for i, (a, b) in enumerate(zip(q, q[1:]))]); d = fus(d, c, .016)
    return d
def bacchetta(X, Y, Z): # noce americano: dritta, si stringe verso la testina a oliva
    a, b = BG - BA * .20, BG + BA * .80; d = cap_(X, Y, Z, a, b, .0345, .0330); d = np.minimum(d, cap_(X, Y, Z, b, b + BA * .13, .0330, .0180)); c = b + BA * .165; q = [(X - c[0]) * e[0] + (Y - c[1]) * e[1] + (Z - c[2]) * e[2] for e in (MO, MU, BA)]; return fus(d, ell_(*q, (0, 0, 0), (.034, .034, .054)), .008)
# ================= LE GAMBE E LE SCARPE a due colori =================
AN, GI, CA = A3(.215, .175, .12), A3(.375, .205, .86), A3(.415, -.60, .80)
def gamba(X, Y, Z): d = fus(cap_(X, Y, Z, AN, GI, .236, .176), cap_(X, Y, Z, GI, CA, .168, .126), .05) - frastaglio(X, Y, Z, AN, GI, CA, .032, 6.0, .34) - stiro(X, Y, Z, AN, GI, CA, .017); return tag(d, (lungo(X, Y, Z, GI, CA) - 1) * .807, .014)
def calzino(X, Y, Z): return cap_(X, Y, Z, CA + A3(0, .10, 0), CA + A3(0, -.09, .01), .088, .078)
PF = vN(A3(.13, -.13, .98)); PR = vN(A3(1, 0, 0) - PF * PF[0]); PN = vN(np.cross(PF, PR)); PN = PN if PN[1] > 0 else -PN; PO0 = CA + A3(0, -.115, .0) # la scarpa: in avanti, in fuori, in su; l'origine sotto la caviglia
loc_ = lambda X, Y, Z: [(X - PO0[0]) * e[0] + (Y - PO0[1]) * e[1] + (Z - PO0[2]) * e[2] for e in (PF, PR, PN)]
def tomaia(f, r, n): d = fus(ell_(f, r, n, (-.015, 0, -.030), (.112, .086, .100)), ell_(f, r, n, (.285, .006, -.058), (.175, .104, .072)), .17); d = fus(d, cap_(f, r, n, (.0, 0, .050), (.17, 0, -.010), .082, .068), .08); return tag(d, -.112 - n, .012)
def scarpa_(X, Y, Z):
    f, r, n = loc_(X, Y, Z); t = tomaia(f, r, n); p = tomaia(f, r, np.full_like(n, -.078)); suola = tag(p + .004, np.abs(n + .120) - .013, .008); tacco = tag(tag(p + .006, f - .050, .010), np.abs(n + .158) - .028, .006); lacci = np.minimum.reduce([cap_(f, np.abs(r), n, (.045 + .040 * i, 0, .078 - .0165 * i), (.052 + .040 * i, .048, .062 - .0165 * i), .0085, .0085) for i in range(4)]); return dict(tomaia=t, suola=np.minimum(suola, tacco), lacci=lacci)
def scarpa(X, Y, Z): return np.minimum.reduce(list(scarpa_(X, Y, Z).values()))
# ================= LA TESTA =================
CO, OC, OR = A3(0, 1.42, -.01), A3(.238, 1.945, .322), .130; OD = vN(A3(.33, .04, .94)); PJ = A3(0, 1.735, .355) # collo, occhio (centro, raggio, dove guarda), cerniera del becco
def cranio(X, Y, Z):
    x = np.abs(X); d = ell_(x, Y, Z, (0, 1.90, .02), (.455, .450, .440)); d = fus(d, ell_(x, Y, Z, (.160, 1.735, .115), (.275, .245, .270)), .14); d = fus(d, ell_(x, Y, Z, (0, 1.825, .345), (.205, .175, .150)), .12); d = fus(d, cap_(x, Y, Z, (0, 1.62, -.02), (0, 1.30, -.01), .270, .185), .13); o = np.sqrt((x - OC[0]) ** 2 + (Y - OC[1]) ** 2 + (Z - OC[2]) ** 2); return tag(d, OR + .010 - o, .030)
def anello(X, Y, Z): # la pelle nuda intorno all'occhio
    x = np.abs(X); q = [x - OC[0], Y - OC[1], Z - OC[2]]; r = np.sqrt(sum(a * a for a in q)); s = sum(a * b for a, b in zip(q, OD)); return tag(np.maximum(r - (OR + .0145), OR * .93 - r), s - math.cos(math.radians(66)) * r, .010)
BEC = [((0, 1.862, .400), .118), ((0, 1.842, .492), .108), ((0, 1.788, .558), .085), ((0, 1.716, .582), .053), ((0, 1.660, .574), .026), ((0, 1.630, .562), .010)]
def becco(X, Y, Z): # quello di sopra, a uncino
    x = np.abs(X) / 1.12; d = None
    for (a, r), (b, q) in zip(BEC, BEC[1:]): c = cap_(x, Y, Z, a, b, r, q); d = c if d is None else fus(d, c, .035)
    ce = ell_(x, Y, Z, (0, 1.950, .452), (.108, .050, .055)); d = fus(d, ce, .025); na = np.sqrt((x - .044) ** 2 + (Y - 1.957) ** 2 + (Z - .500) ** 2) - .0155; return tag(d, -na, .010)
def beccogiu(X, Y, Z): x = np.abs(X); g = 1.708 + .55 * x * x - .10 * (Z - .45); d = tag(ell_(x, Y, Z, (0, 1.708, .448), (.104, .088, .118)), Y - g, .010); return d
def lingua(X, Y, Z): return ell_(X, Y, Z, (0, 1.706, .455), (.040, .020, .085))
def palpebra(nu=20, nv=12): # quella dell'occhio con x > 0, con l'orlo a meta' dell'occhio: nel gioco gira intorno al centro dell'occhio
    su = vN(A3(0, 1, 0) - OD * OD[1]); la = np.cross(su, OD); th = np.radians(np.linspace(-84, 84, nu + 1))[None]; f = np.radians(np.r_[0, 0, 4, 12, 25, 40, 55, 70, 85, 100, 115, 130, 140])[:nv + 1][:, None]; r = OR + np.r_[.003, .012, .0145, .013, .012, .0115, .011, .011, .011, .011, .011, .011, .011][:nv + 1][:, None]; th, f, r = np.broadcast_arrays(th, f, r); return OC + r[..., None] * ((np.cos(th) * np.cos(f))[..., None] * OD + (np.cos(th) * np.sin(f))[..., None] * su + np.sin(th)[..., None] * la)
# ================= I COLORI: ogni punto dice il suo colore, quanto e' lucido (oltre .95 = oro) e di che stoffa e' fatto (lana, picche', velluto) =================
T_ = {k: al(esa(v)) for k, v in dict(lana='#1c1e2d', raso='#11121c', camicia='#eceef2', gile='#e6dfcf', colletto='#f6f3ec', velluto='#a3202b', nero='#0c0c13', perla='#eee6d6', oro='#dcb35c', legno='#cfa570', cuoio='#4a3225', crema='#ece4d2', vernice='#14141c', calza='#17171f', faccia='#edd466', chiara='#f4e59c', guancia='#e0632a', nuca='#8d9099', gola='#ece0a4', pelle='#b9a79c', corno='#a1978d', punta='#6f675f', cera='#c0a79d', bocca='#4a2c2a', lingua='#a8706a', piuma='#a6a9b2', orlo='#bcbec4').items()}
def mx(c, t, k): return c + ((T_[t] if isinstance(t, str) else t) - c) * np.broadcast_to(np.clip(k, 0, 1), (len(c),))[:, None]
def scelta(P, L, tab): # il capo piu' in fuori da' colore, lucido e stoffa
    n = list(L); k = np.argmin(np.stack([L[q] for q in n]), 0); return np.stack([T_[tab[q][0]] for q in n])[k], np.array([tab[q][1] for q in n])[k], np.array([tab[q][2] for q in n], float)[k], np.array(n)[k]
LANA, PICCHE, VELL, NUDO = (1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0)
def c_busto(P):
    c, l, s, n = scelta(P, strati(*P.T), dict(camicia=('camicia', .30, NUDO), gile=('gile', .22, PICCHE), revgile=('gile', .30, NUDO), giacca=('lana', .14, LANA), raso=('raso', .60, NUDO), colletto=('colletto', .40, NUDO), papillon=('velluto', .30, VELL), bottoni=('nero', .86, NUDO), perle=('perla', .84, NUDO), oro=('oro', 1., NUDO))); v = fr(P + 3, 5.); k = (n == 'camicia') & (P[:, 1] < .30); c = np.where(k[:, None], T_['lana'], c); return c * (.92 + .16 * v)[:, None], np.where(k, .14, l), np.where(k[:, None], LANA, s)
BOT = [PO - AF * (.050 + .050 * i) + MO * .110 + MU * .035 for i in range(3)]; GEM = PO + AF * .035 + MO * .100
def tuttobraccio(X, Y, Z): return dict(manica=braccio(X, Y, Z), polsino=polsino(X, Y, Z), bottoni=np.minimum.reduce([tondo_(X, Y, Z, b, .0145) for b in BOT]), oro=tondo_(X, Y, Z, GEM, .019))
def c_braccio(P): c, l, s, n = scelta(P, tuttobraccio(*P.T), dict(manica=('lana', .14, LANA), polsino=('colletto', .40, NUDO), bottoni=('nero', .86, NUDO), oro=('oro', 1., NUDO))); return c * (.92 + .16 * fr(P + 3, 5.))[:, None], l, s
def c_gamba(P):
    X, Y, Z = P.T; c, l, s, n = scelta(P, dict(g=gamba(X, Y, Z), c=calzino(X, Y, Z)), dict(g=('lana', .14, LANA), c=('calza', .2, LANA))); t = np.clip(lungo(X, Y, Z, AN, GI), 0, 1); w = np.clip(lungo(X, Y, Z, GI, CA), 0, 1); q = np.where((w > 0)[:, None], GI + (CA - GI) * w[:, None], AN + (GI - AN) * t[:, None]); d = P - q; d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); k = sm(.970, .984, d[:, 0]) * (n == 'g'); return mx(c, 'raso', k) * (.92 + .16 * fr(P + 3, 5.))[:, None], l + (.60 - l) * k, s * (1 - k)[:, None]
def c_scarpa(P):
    f, r, n = [a.astype(float) for a in loc_(*P.T)]; L = scarpa_(*P.T); c, l, s, k = scelta(P, L, dict(tomaia=('crema', .55, NUDO), suola=('cuoio', .35, NUDO), lacci=('nero', .3, NUDO))); t = k == 'tomaia'; a = np.abs(r); pu = f - (.262 - .060 * np.exp(-(a / .030) ** 2) + .020 * np.cos(a * 60)); ta = .012 - f + .35 * np.clip(n + .02, -.1, .05); la = np.maximum(np.maximum(a - .034, f - .205), .02 - f) # mascherina a W, tallone, allacciatura
    b = np.maximum.reduce([sm(-.004, .004, pu), sm(-.004, .004, ta), sm(.004, -.004, la) * (n > -.03)]) * t; c = mx(c, 'vernice', b); l = l + (.90 - l) * b; di = np.minimum(np.abs(pu + .012), np.abs(ta + .012)); bu = (di < .0045) & (cresta_((a + n * .6) / .018) > .35) & t; return mx(c, 'nero', .8 * bu), l * (1 - .4 * bu), s
def faccia_(P): # la maschera gialla, le guance arancioni, la nuca grigia
    X, Y, Z = P.T; x = np.abs(X); n1, n2 = fr(P + 5, 6.), fr(P + 9, 19.); c = np.repeat(T_['faccia'][None], len(P), 0); c = mx(c, 'chiara', .75 * sm(.10, .42, Z) * sm(2.05, 1.80, Y) + .25 * n1); c = mx(c, 'nuca', sm(.02, -.12, Z + .16 * (Y - 1.9) + .05 * (n1 - .5)) * sm(2.30, 2.15, Y + .3 * Z)); c = mx(c, 'gola', .8 * sm(1.62, 1.48, Y)); d = np.sqrt(((x - .385) / 1.) ** 2 + ((Y - 1.735) / 1.05) ** 2 + ((Z - .215) / 1.15) ** 2); return mx(c, 'guancia', sm(.150, .098, d + .018 * (n2 - .5))), n2
def c_testa(P):
    c, n2 = faccia_(P); a = anello(*P.T); k = sm(.006, .0, np.abs(a)); c = mx(c, 'bocca', sm(.115, .095, np.abs(P[:, 0])) * sm(1.745, 1.730, P[:, 1]) * sm(1.640, 1.660, P[:, 1]) * (P[:, 2] > .3)); return mx(c, 'pelle', k) * (.94 + .12 * n2)[:, None], .12 + .25 * k, np.zeros((len(P), 3))
def c_becco(P): X, Y, Z = P.T; n = fr(P + 2, 30.); c = np.repeat(T_['corno'][None], len(P), 0); c = mx(c, 'punta', .80 * sm(1.76, 1.62, Y)); c = mx(c, 'cera', sm(1.900, 1.930, Y)); na = np.sqrt((np.abs(X) - .044) ** 2 + (Y - 1.957) ** 2 + (Z - .500) ** 2); c = mx(c, 'bocca', .9 * sm(.026, .017, na)); return c * (.90 + .20 * n)[:, None], .55 - .25 * sm(1.900, 1.930, Y), np.zeros((len(P), 3))
def c_giu(P): c, l, s, k = scelta(P, dict(b=beccogiu(*P.T), l=lingua(*P.T)), dict(b=('corno', .5, NUDO), l=('lingua', .5, NUDO))); return mx(c, 'bocca', .7 * (k == 'b') * sm(-.010, .002, P[:, 1] - 1.700) * (np.hypot(P[:, 0] / .096, (P[:, 2] - .448) / .108) < .92)), l, s
def c_mano(P): n = fr(P + 7, 20.); c = np.repeat(T_['piuma'][None], len(P), 0); return c * (.88 + .24 * n)[:, None], np.full(len(P), .2), np.zeros((len(P), 3))
def c_palp(P): return np.repeat((T_['pelle'] * .45 + T_['faccia'] * .50)[None], len(P), 0) * (.95 + .10 * fr(P, 40.))[:, None], np.full(len(P), .3), np.zeros((len(P), 3))
def c_stecca(P): X, Y, Z = P.T; t = (P - BG) @ BA; n = fr(np.stack([(P @ MO) * 9, (P @ MU) * 9, t * .9], 1) + 4, 14.); return np.repeat(T_['legno'][None], len(P), 0) * (.78 + .40 * n)[:, None] * (1 - .25 * sm(.93, .97, t))[:, None], np.full(len(P), .55), np.zeros((len(P), 3))
# ================= LE PENNE, messe una per una sulla pelle dal fondo verso il becco =================
def grad_(f, P, e=.002): p = P.astype(float); g = np.stack([(f(*[(p[..., j] + (e if j == i else 0)).astype(f4) for j in range(3)]).astype(float) - f(*[(p[..., j] - (e if j == i else 0)).astype(f4) for j in range(3)])) for i in range(3)], -1); return vN(g)
def copri(f, c, n, colr, L0, W0, giu, rr, alz=(.035, .085), via=None, R=1.1, k=8, bordo=.16):
    i = np.arange(n); u = 1 - 2 * (i + .5 + .55 * rr.uniform(-1, 1, n) * math.sqrt(n) * .5) / n; u = np.clip(u, -.9999, .9999); a = i * 2.399963 + rr.uniform(-1, 1, n) * 1.1 / math.sqrt(n) / np.maximum(.25, np.sqrt(1 - u * u)); d = np.stack([np.cos(a) * np.sqrt(1 - u * u), u, np.sin(a) * np.sqrt(1 - u * u)], 1); t = np.full(n, float(R)); C0 = A3(*c)
    for _ in range(60): t -= .85 * f(*(C0 + d * t[:, None]).T.astype(f4)).astype(float)
    o = C0 + d * t[:, None]; ok = np.abs(f(*o.T.astype(f4))) < .004
    if via is not None: ok &= ~via(o)
    o = o[ok]; n = len(o); m = grad_(f, o); g = giu(o); g = vN(g - m * (g * m).sum(1, keepdims=True)); g = vN(g + np.cross(m, g) * rr.normal(0, .10, n)[:, None]); L = L0(o) * rr.uniform(.85, 1.15, n); W = W0(o) * rr.uniform(.9, 1.15, n); up = rr.uniform(*alz, n); tt = np.linspace(0, 1, k); A = -.004 + L[:, None] * up[:, None] * tt[None]; Q = o[:, None] + g[:, None] * (L[:, None] * tt[None])[..., None] + m[:, None] * A[..., None]
    for _ in range(3): G = grad_(f, Q); e = f(*np.moveaxis(Q, -1, 0).astype(f4)).astype(float) - A; Q = Q - G * e[..., None]
    G = grad_(f, Q); D = vN(np.gradient(Q, axis=1)); S_ = vN(np.cross(D, G)); w = W[:, None] * ((.40 + .60 * sm(0, .35, tt)) * np.where(tt > .62, np.sqrt(np.maximum(0, 1 - ((tt - .62) / .38) ** 2)), 1) + .03)[None]; e = np.array([-1, -.5, 0, .5, 1.]); st = rr.uniform(-.06, .06, n); fuori = Q[:, :, None] + S_[:, :, None] * (e[None, None] * w[..., None] / 2 + (st[:, None] * W[:, None] * tt[None])[..., None])[..., None] + G[:, :, None] * (.22 * W[:, None, None] * (1 - e * e)[None, None])[..., None] + D[:, :, None] * (rr.normal(0, .02, (n, k, 5)) * L[:, None, None] * np.abs(e)[None, None] * sm(.5, 1, tt)[None, :, None])[..., None]
    col = colr(np.repeat(Q[:, :, None], 5, 2).reshape(-1, 3)).reshape(n, k, 5, 3) * (rr.uniform(.92, 1.08, n)[:, None] * (.80 + .20 * sm(0, .5, tt))[None])[..., None, None]; E, TT_ = np.meshgrid(e, tt); col = col * (1 + bordo * sm(.55, 1, np.maximum(np.abs(E), TT_)) - .10 * (E == 0) * (TT_ < .9))[None, ..., None]; b = (np.arange(n)[:, None, None] * k * 5 + np.arange(k - 1)[None, :, None] * 5 + np.arange(4)[None, None]).ravel(); return fuori.reshape(-1, 3), np.stack([b, b + 1, b + 6, b + 5], 1), np.clip(col, 0, 1).reshape(-1, 3), np.tile(np.stack([E, TT_], -1).reshape(-1, 2), (n, 1))
BE = A3(0, 1.75, .56)
def piume_testa(rr):
    via = lambda o: (np.sqrt((np.abs(o[:, 0]) - OC[0]) ** 2 + (o[:, 1] - OC[1]) ** 2 + (o[:, 2] - OC[2]) ** 2) < OR + .030) | (becco(*o.T.astype(f4)) < .012) | (o[:, 1] < 1.36)
    return copri(cranio, (0, 1.86, .02), 2600 if PROVA else 5200, lambda p: faccia_(p)[0], lambda o: .080 + .085 * sm(.28, -.20, o[:, 2]), lambda o: .050 + .040 * sm(.28, -.20, o[:, 2]), lambda o: vN(o - BE) + A3(0, -.14, -.30), rr, (.03, .085), via)
def piume_mano(rr): f = mano; return copri(f, PO + AF * .125 + MU * .008, 1100, lambda p: c_mano(p)[0], lambda o: np.full(len(o), .062), lambda o: np.full(len(o), .036), lambda o: np.repeat((AF - MU * .25)[None], len(o), 0), rr, (.02, .07), lambda o: (o - PO) @ AF < .05, .6)
# il ciuffo: undici penne lunghe, ognuna curva all'indietro e poi in su; nastri a due facce con lo stelo
def ciuffo():
    rr = np.random.default_rng(6); F = []
    for i in range(13): # davanti tre penne alte, dietro si aprono a ventaglio e si accorciano
        s = i / 12; q = [0, -.55, .55, -.22, .30, -.85, .82, -.45, .50, -.10, .16, -.70, .66][i]; a = A3(.055 * q, 2.300 + .030 * math.sin(math.pi * s) - .06 * s * s, .190 - .34 * s); l = (.56 + .10 * math.sin(math.pi * min(1, s * 1.4))) * (1 - .34 * s) * (1 - .18 * abs(q)) * rr.uniform(.94, 1.06); d = vN(A3(.62 * q, 1., .16 - .95 * s)); t = np.linspace(0, 1, 15)[:, None]; P = a + d * l * t + A3(.10 * q, 0, -.46) * l * t ** 2 * (1 - .15 * t) + A3(.10 * q, .14, .10) * l * t ** 3; F.append((P, .054 * (1 - .20 * s) * rr.uniform(.9, 1.1), s))
    return F
# ================= IN BLENDER: le forme fini, con le loro stoffe =================
def materia_(nome, penna=False):
    m = bpy.data.materials.new(nome); m.use_nodes = True; T = m.node_tree; T.nodes.clear(); L = T.links.new; n = lambda t, **k: (lambda q: ([setattr(q, a, b) for a, b in k.items()], q)[1])(T.nodes.new('ShaderNode' + t)); at = lambda k: n('Attribute', attribute_name=k)
    def mt(op, *x): q = n('Math', operation=op); [L(v, q.inputs[i]) if not isinstance(v, (int, float)) else setattr(q.inputs[i], 'default_value', v) for i, v in enumerate(x)]; return q.outputs[0]
    co = n('TexCoord').outputs['Object']; ru = lambda s, d=3: (lambda q: ([setattr(q.inputs['Scale'], 'default_value', s), setattr(q.inputs['Detail'], 'default_value', d), L(co, q.inputs['Vector'])], q.outputs[0])[1])(n('TexNoise')); col, luc = at('Col').outputs['Color'], at('luc').outputs['Fac']
    if penna: s = n('SeparateXYZ'); L(at('EU').outputs['Vector'], s.inputs[0]); ab = mt('ABSOLUTE', s.outputs[0]); fase = mt('SUBTRACT', mt('MULTIPLY', s.outputs[1], 62.), mt('MULTIPLY', mt('POWER', ab, 1.3), 17.)); ba = mt('MULTIPLY_ADD', mt('SINE', fase), .5, .5); alto = mt('MULTIPLY', ba, .0030); tono = mt('MULTIPLY_ADD', ba, .24, .86)
    else:
        s = n('SeparateXYZ'); L(at('sto').outputs['Vector'], s.inputs[0]); p = n('SeparateXYZ'); L(co, p.inputs[0]); la, ve = ru(75.), ru(170.); on = lambda a, b: mt('SINE', mt('MULTIPLY', mt('ADD', p.outputs[a], b), 2 * math.pi / .024)); pi_ = mt('MULTIPLY', on('X', 0.), on('Z', 0.)); alto = mt('ADD', mt('ADD', mt('MULTIPLY', mt('MULTIPLY', la, s.outputs[0]), .0050), mt('MULTIPLY', mt('MULTIPLY', pi_, s.outputs[1]), .0020)), mt('MULTIPLY', mt('MULTIPLY', ve, s.outputs[2]), .0060)); tono = mt('ADD', mt('MULTIPLY', mt('SUBTRACT', la, .5), mt('MULTIPLY', s.outputs[0], .7)), mt('MULTIPLY_ADD', mt('MULTIPLY', pi_, s.outputs[1]), .035, 1.))
    bu = n('Bump'); bu.inputs['Strength'].default_value = 1; bu.inputs['Distance'].default_value = 1; L(alto, bu.inputs['Height']); vm = n('VectorMath', operation='SCALE'); L(col, vm.inputs[0]); L(tono, vm.inputs['Scale']); out = n('OutputMaterial'); e, g, d, v = n('Emission'), n('Emission'), n('BsdfDiffuse'), n('BsdfPrincipled'); L(vm.outputs[0], e.inputs['Color']); L(luc, g.inputs['Color']); d.inputs['Color'].default_value = (.8, .8, .8, 1); L(bu.outputs[0], d.inputs['Normal']); L(vm.outputs[0], v.inputs['Base Color']); L(bu.outputs[0], v.inputs['Normal']); L(mt('MULTIPLY_ADD', luc, -.86, .92), v.inputs['Roughness']); L(mt('GREATER_THAN', luc, .95), v.inputs['Metallic']); v.inputs['Specular IOR Level'].default_value = .35
    usa = lambda k: L({'colore': e, 'lucido': g, 'luce': d, 'vero': v}[k].outputs[0], out.inputs['Surface']); usa('vero'); return m, usa
def oggetto_(nome, P, F, C=None, luc=None, sto=None, EU=None, mat=None):
    P = np.asarray(P, float); me = bpy.data.meshes.new(nome); F = np.asarray(F); me.vertices.add(len(P)); me.vertices.foreach_set('co', np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1).astype(f4).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, F.shape[1], dtype=np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); me.update(calc_edges=True); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); n = len(P)
    if C is not None: me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.concatenate([np.clip(C, 0, 1), np.ones((n, 1))], 1).astype(f4).ravel()); me.attributes.new('luc', 'FLOAT', 'POINT').data.foreach_set('value', np.broadcast_to(np.asarray(luc, f4), (n,)).copy()); me.attributes.new('sto', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', np.broadcast_to(np.asarray(sto if sto is not None else (0, 0, 0), f4), (n, 3)).copy().ravel())
    if EU is not None: me.attributes.new('EU', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', np.c_[EU, np.zeros(len(EU))].astype(f4).ravel())
    if mat: me.materials.append(mat)
    return o
def griglia_f(nu, nv): k = np.arange(nv)[:, None] * (nu + 1) + np.arange(nu)[None]; k = k.ravel(); return np.stack([k, k + 1, k + nu + 2, k + nu + 1], 1)
def nastri(n=14): # le penne del ciuffo: punti, facce, colori, EU
    V, F, C, E, k0 = [], [], [], [], 0
    for P, w, s in ciuffo():
        t = np.linspace(0, 1, len(P)); T = vN(np.gradient(P, axis=0)); S_ = vN(np.cross(T, A3(0, .15, 1.)) + 1e-6); N_ = np.cross(S_, T); la = w * np.where(t < .25, .30 + .70 * sm(0, .25, t), np.where(t > .55, np.sqrt(np.maximum(0, 1 - ((t - .55) / .46) ** 2)), 1)); e = np.array([-1, -.5, 0, .5, 1, .5, 0, -.5, -1.]); z = np.array([0, .10, .16, .10, 0, -.10, -.16, -.10, 0.]); V.append((P[:, None] + S_[:, None] * (e[None] * la[:, None])[..., None] + N_[:, None] * (z[None] * la[:, None])[..., None]).reshape(-1, 3)); F.append(griglia_f(8, len(P) - 1) + k0); k0 += len(P) * 9; c = np.repeat(T_['faccia'][None], len(P) * 9, 0); tt = np.repeat(t, 9); c = mx(c, 'chiara', .7 * sm(.35, 1., tt)); c = mx(c, 'nuca', .85 * sm(.45, .9, s) * sm(.1, .5, tt)); C.append(c * (.70 + .30 * sm(0, .3, tt))[:, None]); E.append(np.stack([np.tile(e, len(P)), tt], 1))
    return np.concatenate(V), np.concatenate(F), np.concatenate(C), np.concatenate(E)
def sfera_(c, r, d, nu, nv): # un occhio: il polo guarda avanti
    d = vN(np.asarray(d, float)); a = vN(np.cross((0, 1, 0), d)); b = np.cross(d, a); U, V = np.meshgrid(np.linspace(0, math.tau, nu + 1), np.linspace(0, math.pi, nv + 1)); q = np.stack([np.sin(V) * np.cos(U), np.sin(V) * np.sin(U), np.cos(V)], -1); return A3(*c) + r * (q[..., :1] * a + q[..., 1:2] * b + q[..., 2:] * d), V, U
def c_occhio(V, U): # la pupilla larga, l'iride d'ambra bruna con i raggi, un filo scuro intorno, il bianco appena
    g = np.degrees(V); r = .5 + .5 * np.sin(U * 23 + 3 * np.sin(U * 5)); c = np.repeat(al(esa('#e9e1d2'))[None], g.size, 0).reshape(*g.shape, 3); k = lambda a, h, m: a + (al(esa(h)) - a) * np.clip(m, 0, 1)[..., None]; c = k(c, '#1c0f0b', sm(67, 63, g)); c = k(c, '#5a3014', sm(62, 58, g)); c = k(c, '#b06a26', sm(58, 42, g) * (.55 + .45 * r)); c = c * (1 + .55 * np.clip(-np.sin(U), -.55, 1) * sm(64, 56, g))[..., None]; return k(c, '#050303', sm(41, 38, g))
PARTI = {}
def parte(nome, f, lo, hi, colore, passo=None):
    if QUALI and nome not in QUALI: return
    P, F = rete_(f, lo, hi, passo or PASSO); assert np.isfinite(P).all(), nome; C, l, s = colore(P.astype(f4)); PARTI[nome] = (P, F, C, l, s, None); dice(nome, len(P), 'punti', round(time.time() - t0), 's')
sc = pulito(1.); STOFFA, usa1 = materia_('stoffa'); PENNA, usa2 = materia_('penna', True); usa = lambda k: (usa1(k), usa2(k)); fine = .010 if PROVA else .0055
parte('busto', busto, (-.72, -.12, -.62), (.72, 1.52, .72), c_busto); parte('braccio', lambda *q: np.minimum.reduce(list(tuttobraccio(*q).values())), (.24, .48, -.32), (1.04, 1.34, .74), c_braccio); parte('mano', mano, (.50, .66, .40), (.98, 1.12, .92), c_mano, fine); parte('gamba', lambda *q: np.minimum(gamba(*q), calzino(*q)), (-.10, -.76, -.20), (.68, .50, 1.14), c_gamba); parte('scarpa', scarpa, (.18, -1.02, .58), (.74, -.50, 1.38), c_scarpa, fine)
parte('testa', lambda *q: np.minimum(cranio(*q), anello(*q)), (-.58, 1.24, -.54), (.58, 2.44, .62), c_testa); parte('becco', becco, (-.22, 1.56, .20), (.22, 2.06, .74), c_becco, fine); parte('giu', lambda *q: np.minimum(beccogiu(*q), lingua(*q)), (-.16, 1.58, .28), (.16, 1.78, .62), c_giu, fine * .8)
def griglia_parte(nome, G, C, l): PARTI[nome] = (G.reshape(-1, 3), griglia_f(G.shape[1] - 1, G.shape[0] - 1)[:, ::-1], np.broadcast_to(C, G.shape).reshape(-1, 3), np.full(G.shape[0] * G.shape[1], l), np.zeros((G.shape[0] * G.shape[1], 3)), None)
G = palpebra(); C, l, s = c_palp(G.reshape(-1, 3).astype(f4)); griglia_parte('palpebra', G, C.reshape(G.shape), .3); G, V, U = sfera_(OC, OR, OD, 48, 36); griglia_parte('occhio', G, c_occhio(V, U), .93)
tt = np.r_[np.linspace(-.20, .80, 14), .84, .88, .92, .935, .952, .975, .996, 1.012, 1.020]; rr_ = np.r_[np.linspace(.0345, .0330, 14), .0280, .0230, .0190, .0220, .0300, .0345, .0290, .015, .001]; rr_[0] = .001; tt = np.r_[-.206, tt[0], tt[1:]]; rr_ = np.r_[.001, .0325, rr_[1:]]; tt = np.where(tt > 0, tt * .76, tt); rr_ = rr_ * 1.12; a = np.linspace(0, math.tau, 13); G = BG + tt[:, None, None] * BA + rr_[:, None, None] * (np.cos(a)[None, :, None] * MO + np.sin(a)[None, :, None] * MU); C, l, s = c_stecca(G.reshape(-1, 3).astype(f4)); griglia_parte('stecca', G, C.reshape(G.shape), .55)
rr = np.random.default_rng(3); V, F, C, E = nastri(); PARTI['ciuffo'] = (V, F, C, np.full(len(V), .16), None, E)
if not QUALI or 'testa' in QUALI: V, F, C, E = piume_testa(rr); PARTI['piume_testa'] = (V, F, C, np.full(len(V), .12), None, E); dice('penne della testa', len(F), round(time.time() - t0), 's')
if not QUALI or 'mano' in QUALI: V, F, C, E = piume_mano(rr); PARTI['piume_mano'] = (V, F, C, np.full(len(V), .16), None, E)
DOPPIE = ('braccio', 'mano', 'gamba', 'scarpa', 'palpebra', 'occhio', 'stecca', 'piume_mano')
def monta(): # tutto insieme, con gli specchi, per le foto
    for k, (P, F, C, l, s, E) in PARTI.items():
        if k == 'palpebra': su = vN(A3(0, 1, 0) - OD * OD[1]); la = np.cross(su, OD); w = math.radians(-34); q = P - OC; P = OC + q * math.cos(w) + np.cross(la, q) * math.sin(w) + la * (q @ la)[:, None] * (1 - math.cos(w))
        for lato in ((1, -1) if k in DOPPIE else (1,)): oggetto_(k + ('' if lato > 0 else '_s'), P * (lato, 1, 1), F if lato > 0 else F[:, ::-1], C, l, s, E, PENNA if E is not None else STOFFA)
def foto_(nome, da, a, lente=60, w=640, h=900, camp=20):
    from mathutils import Vector
    s = bpy.context.scene; c = s.camera or bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
    if not s.camera: s.collection.objects.link(c); s.camera = c
    c.location = (da[0], -da[2], da[1]); c.rotation_euler = Vector((a[0] - da[0], -(a[2] - da[2]), a[1] - da[1])).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = lente; s.cycles.samples = camp; s.cycles.use_denoising = True; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100; s.view_settings.view_transform = 'Standard'; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGB'; s.render.filepath = os.path.join(OUT, nome + '.png'); bpy.ops.render.render(write_still=True); dice('foto', nome, round(time.time() - t0), 's')
def luci(): # la sera del Jazz: cielo azzurro cupo, un sole caldo e basso, le lampadine dell'insegna da sotto
    s = bpy.context.scene; b = next(q for q in s.world.node_tree.nodes if q.type == 'BACKGROUND'); b.inputs[0].default_value = (.16, .24, .58, 1); b.inputs[1].default_value = 1.1
    for n, t, e, c, p, r, z in (('sole', 'SUN', 3.0, (1., .86, .70), (0, 0, 0), (-.9, .5, 0), .12), ('sotto', 'AREA', 130, (1., .62, .28), (0, -1.6, 2.4), None, 3.)):
        l = bpy.data.lights.new(n, t); l.energy = e; l.color = c; o = bpy.data.objects.new(n, l); s.collection.objects.link(o); o.location = (p[0], -p[2], p[1])
        from mathutils import Vector
        if t == 'SUN': l.angle = z; o.rotation_euler = Vector((.45, .85, -.55)).to_track_quat('-Z', 'Y').to_euler()
        else: l.size = z; o.rotation_euler = Vector((0, 2.0, 2.6)).to_track_quat('-Z', 'Y').to_euler()
if SOLO_FOTO:
    monta(); luci(); n = next((a[5:] for a in ARG if a.startswith('nome=')), 'f'); foto_(n + '_davanti', (0, -1.6, 9.5), (0, .98, .1), 78); foto_(n + '_fianco', (-5.2, -.9, 6.2), (0, .98, .15), 72); foto_(n + '_viso', (.7, 1.3, 4.2), (0, 1.86, .1), 88, 640, 640); foto_(n + '_petto', (1.2, .8, 3.6), (0, 1.0, .1), 100, 640, 640)
    dice('fatto', round(time.time() - t0), 's'); os._exit(0)
# ================= DALLA FORMA FINE A QUELLA DEL GIOCO: poche facce, un foglio solo =================
LATO = 768 if PROVA else 1536
OSSA = [('bacino', -1, (0, .15, 0)), ('busto', 0, (0, .24, 0)), ('testa', 1, CO), ('becco', 2, PJ), ('ciuffo', 2, (0, 2.27, .06)), ('punte', 4, (0, 2.56, .02))]; SX = ['occhio', 'palp', 'braccio', 'avamb', 'mano', 'tibia', 'piede']
for n, su, p in (('occhio', 'testa', OC), ('palp', 'testa', OC), ('braccio', 'busto', SP), ('avamb', 'braccio', GO), ('mano', 'avamb', PO), ('tibia', 'bacino', GI), ('piede', 'tibia', CA)):
    for l, m in (('S', 1), ('D', -1)): j = [q[0] for q in OSSA]; OSSA.append((n + l, j.index(su + l if su in SX else su), tuple(np.asarray(p, float) * (m, 1, 1))))
IO = {q[0]: i for i, q in enumerate(OSSA)}
def pesi_(nome, P): # quanto ogni punto segue ogni osso (per le parti doppie: quelle di sinistra)
    X, Y, Z = np.asarray(P, float).T; W_ = np.zeros((len(P), len(OSSA))); piega = lambda a, b, c, r: sm(-r, r, (np.asarray(P, float) - b) @ (vN(b - a) + vN(c - b)) / 2)
    if nome == 'busto': k = sm(.08, .52, Y); W_[:, 1], W_[:, 0] = k, 1 - k
    elif nome == 'testa': k = sm(1.33, 1.52, Y); W_[:, 2], W_[:, 1] = k, 1 - k
    elif nome == 'braccio': k = piega(SP, GO, PO, .10); W_[:, IO['avambS']], W_[:, IO['braccioS']] = k, 1 - k
    elif nome == 'gamba': k = piega(AN, GI, CA, .11); f = sm(.0, -.07, Y - CA[1]) * k; W_[:, IO['piedeS']], W_[:, IO['tibiaS']], W_[:, 0] = f, k - f, 1 - k
    elif nome == 'ciuffo': k = sm(2.40, 2.85, Y); W_[:, 5], W_[:, 4] = k, 1 - k
    else: W_[:, IO[dict(mano='manoS', stecca='manoS', scarpa='piedeS', becco='testa', giu='becco', occhio='occhioS', palpebra='palpS')[nome]]] = 1
    return W_
def nuda(o): # le facce (a triangoli) e i punti di un oggetto, nelle nostre coordinate
    me = o.data; me.calc_loop_triangles(); co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', co); no = np.empty(len(co)); me.vertices.foreach_get('normal', no); tr = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('loops', tr); vi = np.empty(len(me.loops), int); me.loops.foreach_get('vertex_index', vi); uv = np.empty(len(vi) * 2); me.uv_layers.active.data.foreach_get('uv', uv); g = lambda q: q.reshape(-1, 3)[:, [0, 2, 1]] * (1, 1, -1); return g(co), g(no), vi, uv.reshape(-1, 2), tr.reshape(-1, 3)
def bassa(nome, P, F, tri):
    o = oggetto_(nome + '_b', P, F)
    if tri: q = magra(o, tri); bpy.data.objects.remove(o); q.name = nome + '_b'; o = q
    return o
def nastri_b(apri=0.): # il ciuffo con poche facce; apri: le penne una lontana dall'altra, per il forno
    V, F, k0 = [], [], 0
    for i, (P, w, s) in enumerate(ciuffo()): t = np.linspace(0, 1, 7); P = np.stack([np.interp(t, np.linspace(0, 1, len(P)), P[:, j]) for j in range(3)], 1); T = vN(np.gradient(P, axis=0)); S_ = vN(np.cross(T, A3(0, .15, 1.)) + 1e-6); N_ = np.cross(S_, T); la = w * np.where(t < .25, .30 + .70 * sm(0, .25, t), np.where(t > .55, np.sqrt(np.maximum(.004, 1 - ((t - .55) / .46) ** 2)), 1)) * 1.03; e, z = np.array([-1, 0, 1, 0]), np.array([0, .17, 0, -.17]); V.append((P[:, None] + S_[:, None] * (e[None] * la[:, None])[..., None] + N_[:, None] * (z[None] * la[:, None])[..., None]).reshape(-1, 3) + A3(apri * (i + 1), 0, 0)); a = np.arange(6)[:, None] * 4 + np.arange(4)[None]; b = np.arange(6)[:, None] * 4 + (np.arange(4)[None] + 1) % 4; F.append(np.stack([a, b, b + 4, a + 4], -1).reshape(-1, 4) + k0); k0 += 28
    return np.concatenate(V), np.concatenate(F)
def isole(U, T): # quali punti del foglio stanno insieme
    L = np.arange(len(U))
    while True:
        m = L[T].min(1); N_ = L.copy(); np.minimum.at(N_, T.ravel(), np.repeat(m, 3)); N_ = N_[N_]
        if (N_ == L).all(): return L
        L = N_
for q in list(sc.objects): bpy.data.objects.remove(q)
ALTI = {}; vero_ = {k: v for k, v in PARTI.items()}
for k, (P, F, C, l, s, E) in PARTI.items():
    if k == 'ciuffo': j = np.repeat(np.arange(13), 15 * 9); P = P + np.c_[.5 * (j + 1), 0 * j, 0 * j]
    ALTI[k] = oggetto_(k, P, F, C, l, s, E, PENNA if E is not None else STOFFA)
BASSI = {}; P, F = rete_(lambda *q: np.minimum(cranio(*q), anello(*q) + .004) - .012, (-.62, 1.22, -.58), (.62, 2.48, .66), .018); BASSI['testa'] = (bassa('testa', P, F, 2900), 1.30)
for k, n, w in (('busto', 3000, 1.), ('braccio', 1500, .85), ('mano', 1000, .95), ('gamba', 1300, .8), ('scarpa', 900, 1.05), ('becco', 520, 1.5), ('giu', 260, 1.2)): BASSI[k] = (bassa(k, PARTI[k][0], PARTI[k][1], n), w)
G, _, _ = sfera_(OC, OR, OD, 18, 11); G = G[:9]; BASSI['occhio'] = (bassa('occhio', G.reshape(-1, 3), griglia_f(18, 8)[:, ::-1], 0), 1.6); G = palpebra(12, 9); BASSI['palpebra'] = (bassa('palpebra', G.reshape(-1, 3), griglia_f(12, 9)[:, ::-1], 0), .9); a = np.linspace(0, math.tau, 8); i = [0, 1, 7, 15, 16, 17, 18, 19, 20, 21, 22]; G = BG + tt[i][:, None, None] * BA + rr_[i][:, None, None] * 1.03 * (np.cos(a)[None, :, None] * MO + np.sin(a)[None, :, None] * MU); BASSI['stecca'] = (bassa('stecca', G.reshape(-1, 3), griglia_f(7, 10)[:, ::-1], 0), .75); V, F = nastri_b(.5); BASSI['ciuffo'] = (bassa('ciuffo', V, F, 0), .8)
for k, (o, w) in BASSI.items(): # ogni pezzo sul suo foglio, poi tutti alla stessa scala (le schiene meno), poi insieme
    for q in sc.objects: q.select_set(q is o)
    bpy.context.view_layer.objects.active = o; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(70), island_margin=.004, area_weight=.35); bpy.ops.object.mode_set(mode='OBJECT'); P, N_, vi, uv, tr = nuda(o); A = np.linalg.norm(np.cross(P[vi[tr[:, 1]]] - P[vi[tr[:, 0]]], P[vi[tr[:, 2]]] - P[vi[tr[:, 0]]]), axis=1).sum(); d1, d2 = uv[tr[:, 1]] - uv[tr[:, 0]], uv[tr[:, 2]] - uv[tr[:, 0]]; B = np.abs(d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]).sum(); uv = uv * math.sqrt(A / B) * w * .1
    ke, ix, inv = np.unique(np.concatenate([vi[:, None], np.round(uv * 1e5).astype(int)], 1), axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1); L = isole(ix, inv[tr])[inv]; nz = N_[vi]
    if k in ('busto', 'testa', 'gamba', 'braccio'):
        for i in np.unique(L): m = L == i; g = nz[m].mean(0); f = float(np.clip(.72 + .40 * g[2] - .10 * g[1], .42, 1.)); c = uv[m].mean(0); uv[m] = c + (uv[m] - c) * f
    o.data.uv_layers.active.data.foreach_set('uv', uv.astype(f4).ravel())
for q in sc.objects: q.select_set(False)
for o, _ in BASSI.values(): o.select_set(True)
bpy.context.view_layer.objects.active = BASSI['busto'][0]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(rotate=True, scale=True, margin_method='FRACTION', margin=5. / LATO, shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT'); dice('foglio', round(time.time() - t0), 's', {k: len(nuda(o)[4]) for k, (o, _) in BASSI.items()})
# ---------- ogni punto del foglio: su quale triangolo sta, dove, e com'e' girato ----------
def stendi_(uv, tr, n):
    I = np.full((n, n), -1); B0, B1 = np.zeros((n, n), f4), np.zeros((n, n), f4); Q = uv[tr] * n - .5
    for i, q in enumerate(Q):
        x0, y0 = np.maximum(np.ceil(q.min(0) - .35), 0).astype(int); x1, y1 = np.minimum(np.floor(q.max(0) + .35), n - 1).astype(int); d = (q[1, 0] - q[0, 0]) * (q[2, 1] - q[0, 1]) - (q[1, 1] - q[0, 1]) * (q[2, 0] - q[0, 0])
        if abs(d) < 1e-9 or x1 < x0 or y1 < y0: continue
        X, Y = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1)); b1 = ((X - q[0, 0]) * (q[2, 1] - q[0, 1]) - (Y - q[0, 1]) * (q[2, 0] - q[0, 0])) / d; b2 = ((q[1, 0] - q[0, 0]) * (Y - q[0, 1]) - (q[1, 1] - q[0, 1]) * (X - q[0, 0])) / d; e = .35 / math.sqrt(abs(d)) * 1.2; m = (b1 >= -e) & (b2 >= -e) & (b1 + b2 <= 1 + e); m &= (I[y0:y1 + 1, x0:x1 + 1] < 0) | ((b1 >= 0) & (b2 >= 0) & (b1 + b2 <= 1)); I[y0:y1 + 1, x0:x1 + 1][m] = i; B0[y0:y1 + 1, x0:x1 + 1][m] = b1[m]; B1[y0:y1 + 1, x0:x1 + 1][m] = b2[m]
    return I, B0, B1
RILI = lambda P, s: s[:, 0] * .0030 * (fr(P, 62.) + .5 * fr(P + 3, 131.)) + s[:, 1] * .0015 * np.sin(P[:, 0] * math.tau / .025) * np.sin((P[:, 1] + .3 * P[:, 2]) * math.tau / .025) + s[:, 2] * .0036 * fr(P, 105.)
FUN = dict(busto=(busto, c_busto), braccio=(lambda *q: np.minimum.reduce(list(tuttobraccio(*q).values())), c_braccio), gamba=(lambda *q: np.minimum(gamba(*q), calzino(*q)), c_gamba), scarpa=(scarpa, c_scarpa), becco=(becco, c_becco), giu=(lambda *q: np.minimum(beccogiu(*q), lingua(*q)), c_giu))
COL, LUC, NOR, PIENO = np.ones((LATO, LATO, 3)) * .4, np.zeros((LATO, LATO)), np.zeros((LATO, LATO, 3)), np.zeros((LATO, LATO), bool); NOR[..., 2] = 1; DOVE = {}
def pezzi_(q, f, passo=200000): return np.concatenate([f(q[i:i + passo]) for i in range(0, len(q), passo)])
for k, (o, _) in BASSI.items():
    P, N_, vi, uv, tr = nuda(o); I, b1, b2 = stendi_(uv, tr, LATO); m = I >= 0; t = tr[I[m]]; v = vi[t]; b = np.stack([1 - b1[m] - b2[m], b1[m], b2[m]], 1)[..., None]; p0 = (P[v] * b).sum(1); n0 = vN((N_[v] * b).sum(1)); du, dv = uv[t[:, 1]] - uv[t[:, 0]], uv[t[:, 2]] - uv[t[:, 0]]; e1, e2 = P[v[:, 1]] - P[v[:, 0]], P[v[:, 2]] - P[v[:, 0]]; de = du[:, 0] * dv[:, 1] - du[:, 1] * dv[:, 0]; de = np.where(np.abs(de) < 1e-12, 1e-12, de)[:, None]; T = (e1 * dv[:, 1:] - e2 * du[:, 1:]) / de; B = (e2 * du[:, :1] - e1 * dv[:, :1]) / de; T = vN(T - n0 * (T * n0).sum(1, keepdims=True)); B = vN(B - n0 * (B * n0).sum(1, keepdims=True)); DOVE[k] = (m, n0, T, B); PIENO |= m
    if k in FUN: # dalla pelle magra si scende (o si sale) fino alla forma vera, e li' si chiedono colore, lucido e rilievo
        f, c = FUN[k]; d_ = lambda p: f(*p.T.astype(f4)).astype(float); q = p0 + n0 * .030; h = np.full(len(q), .030)
        for _ in range(22): e = np.clip(pezzi_(q, d_), -.02, .02) * .9; h = np.maximum(h - e, -.055); q = p0 + n0 * h[:, None]
        q = q - 0; C, l, s = [np.concatenate(a) for a in zip(*[c(q[i:i + 200000].astype(f4)) for i in range(0, len(q), 200000)])]; s = np.asarray(s, float); G = np.zeros_like(q); ep = .0032
        for j in range(3): e = np.zeros(3); e[j] = ep; r = lambda z: pezzi_(z, d_) - (np.concatenate([RILI(z[i:i + 200000], s[i:i + 200000]) for i in range(0, len(z), 200000)]) if s.any() else 0); G[:, j] = r(q + e) - r(q - e)
        G = vN(G); COL[m], LUC[m] = C, l; NOR[m] = np.stack([(G * T).sum(1), (G * B).sum(1), np.maximum((G * n0).sum(1), .05)], 1); dice('fotografata', k, int(m.sum()), 'punti', round(time.time() - t0), 's')
def passa(tipo, quale, camp, lato, L, **kw): # il forno di Blender: dalla forma fine a quella magra
    im = bpy.data.images.new('p' + tipo + quale, lato, lato, alpha=False, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; usa(quale); sc.cycles.samples = camp; sc.render.engine = 'CYCLES'
    for i, (k, alti, vicini) in enumerate(L):
        o = BASSI[k][0]
        if not o.data.materials: z = bpy.data.materials.new('sotto'); z.use_nodes = True; z.node_tree.nodes.new('ShaderNodeTexImage'); o.data.materials.append(z)
        z = o.data.materials[0].node_tree; x = next(q for q in z.nodes if q.type == 'TEX_IMAGE'); x.image = im; z.nodes.active = x
        for q in sc.objects: q.select_set(False); q.hide_render = q is not o and q.name not in alti + vicini
        for a in alti: ALTI[a].select_set(True)
        o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.bake(type=tipo, use_selected_to_active=True, cage_extrusion=.028 if k in ('testa', 'busto') else .014, max_ray_distance=.07 if k in ('testa', 'busto') else .035, margin=4, use_clear=i == 0, **kw)
    return leggi(im)[..., :3]
PENN = [('testa', ['testa', 'piume_testa'], []), ('mano', ['mano', 'piume_mano'], []), ('ciuffo', ['ciuffo'], []), ('stecca', ['stecca'], []), ('occhio', ['occhio'], []), ('palpebra', ['palpebra'], [])]
c, l, n = passa('EMIT', 'colore', 10, LATO, PENN), passa('EMIT', 'lucido', 4, LATO, PENN), passa('NORMAL', 'luce', 10, LATO, PENN, normal_space='OBJECT'); n = vN((n * 2 - 1)[..., [0, 2, 1]] * (1, 1, -1)); dice('penne', round(time.time() - t0), 's')
for k, _, _ in PENN: m, n0, T, B = DOVE[k]; COL[m], LUC[m] = c[m], l[m][:, 0]; G = n[m]; NOR[m] = np.stack([(G * T).sum(1), (G * B).sum(1), np.maximum((G * n0).sum(1), .05)], 1)
usa('luce'); w = next(q for q in sc.world.node_tree.nodes if q.type == 'BACKGROUND'); w.inputs[0].default_value = (1, 1, 1, 1); w.inputs[1].default_value = 1.; sc.cycles.max_bounces = 3
VIC = dict(busto=['testa', 'piume_testa', 'gamba'], testa=['busto', 'becco', 'occhio'], braccio=['mano'], mano=['braccio', 'stecca'], gamba=['busto', 'scarpa'], scarpa=['gamba'], becco=['testa', 'giu'], giu=['becco'], stecca=['mano'], occhio=['testa'], palpebra=['testa'], ciuffo=[]); AL = dict(testa=['testa', 'piume_testa'], mano=['mano', 'piume_mano']); LU = LATO // 2; L_ = passa('DIFFUSE', 'luce', max(16, CAMP * 3), LU, [(k, AL.get(k, [k]), VIC[k]) for k in BASSI], pass_filter={'DIRECT', 'INDIRECT'}).mean(-1); a = np.linspace(-.25, LU - .75, LATO); i = np.clip(np.floor(a).astype(int), 0, LU - 2); f = np.clip(a - i, 0, 1); L_ = L_[i] * (1 - f)[:, None] + L_[i + 1] * f[:, None]; L_ = L_[:, i] * (1 - f) + L_[:, i + 1] * f; dice('ombre', np.quantile(L_[PIENO], (.05, .5, .95)).round(2), round(time.time() - t0), 's')
for k in ('stecca', 'occhio', 'palpebra', 'ciuffo'): L_[DOVE[k][0]] = np.maximum(L_[DOVE[k][0]], .62 if k != 'occhio' else .80) # si muovono: niente ombre dipinte di dove stavano
to = np.clip(L_ / np.quantile(L_[PIENO], .92), .12, 1.08) ** .80; CF = vista_(np.clip(COL * to[..., None] ** np.array((.92, 1., 1.05)), 0, 1)); NF = np.stack([NOR[..., 0] * .5 + .5, NOR[..., 1] * .5 + .5, np.clip(LUC, 0, 1)], -1)
def allarga_(A, m, giri=6): # i bordi delle isole si allungano sul vuoto
    A, m = A.copy(), m.copy()
    for _ in range(giri):
        s, k = np.zeros_like(A), np.zeros(m.shape)
        for ax in (0, 1):
            for d in (-1, 1): q = np.roll(m, d, ax); s += np.roll(A, d, ax) * q[..., None]; k += q
        v = ~m & (k > 0); A[v] = s[v] / k[v][:, None]; m |= v
    return A
CF, NF = allarga_(CF, PIENO, 14), allarga_(NF, PIENO, 14)
# ================= USCITA =================
def uscita(k):
    P, N_, vi, uv, tr = nuda(BASSI[k][0])
    if k == 'ciuffo': P = nastri_b()[0]
    q = np.concatenate([vi[:, None], np.round(uv * 8192).astype(int)], 1); _, ix, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); return P[vi[ix]], N_[vi[ix]], uv[ix], inv.reshape(-1)[tr], pesi_(k, P[vi[ix]])
FORME = {}
for nome, L in (('una', [k for k in BASSI if k not in DOPPIE]), ('doppia', [k for k in BASSI if k in DOPPIE])):
    Q = [uscita(k) for k in L]; n = np.cumsum([0] + [len(q[0]) for q in Q]); g = type('G', (), {})(); g.p, g.n, g.u = [np.concatenate([q[j] for q in Q]) for j in range(3)]; g.o, g.c = (0, 0, 0), np.full((n[-1], 3), .8); g.i = np.concatenate([q[3] + a for q, a in zip(Q, n)]).ravel(); W_ = np.concatenate([q[4] for q in Q]); j = np.argsort(-W_, 1, kind='stable')[:, :4]; w = np.take_along_axis(W_, j, 1); w /= w.sum(1, keepdims=True); w8 = np.round(w * 255).astype(int); w8[:, 0] += 255 - w8.sum(1); d = pacco(g); d['b'], d['w'] = b64(j.astype(np.uint8)), b64(w8.astype(np.uint8)); d.pop('c', None); FORME[nome] = d; dice(nome, n[-1], 'punti', len(g.i) // 3, 'triangoli')
json.dump(dict(ossa=[[n, p, [round(float(a), 4) for a in q]] for n, p, q in OSSA], sguardo=[round(float(a), 4) for a in OD], presa=[round(float(a), 4) for a in BG], stecca=[round(float(a), 4) for a in BA], forme=FORME), open(os.path.join(OUT, 'batterista.json'), 'w'), separators=(',', ':'))
def salva_(nome, a, lato, q): im = bpy.data.images.new('f' + nome, LATO, LATO, alpha=False); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(np.concatenate([np.clip(a, 0, 1), np.ones((LATO, LATO, 1))], -1).astype(f4).ravel()); im.update(); im.scale(lato, lato) if lato != LATO else None; r = sc.render.image_settings; sc.view_settings.view_transform = 'Raw'; r.file_format = 'WEBP'; r.color_mode = 'RGB'; r.quality = q; im.save_render(os.path.join(OUT, nome + '.webp'), scene=sc); r.file_format = 'PNG'; im.save_render(os.path.join(OUT, nome + '.png'), scene=sc)
salva_('batterista', CF, LATO, 84); salva_('batterista_n', NF, LATO * 2 // 3, 86); dice('fatto', os.path.getsize(os.path.join(OUT, 'batterista.json')) // 1024, 'KB', [os.path.getsize(os.path.join(OUT, n)) // 1024 for n in ('batterista.webp', 'batterista_n.webp')], round(time.time() - t0), 's')
