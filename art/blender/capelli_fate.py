# Le acconciature del mondo fatato (gennaio 2027), eseguito dentro capelli.py: ciocche a foglia larghe e piatte, con le onde tutte nello stesso verso.
FS = (-1, 1); q_ = random.Random(11)
def cade(lo, y, rx, rz, z0): a = math.radians(lo); return V(rx * math.sin(a), y, z0 + rz * math.cos(a))      # un punto della chioma che scende dietro la schiena
def pun(*L): return [surf(*q) for q in L]
def lunga_(la0, lo, y1, r, w=1.85, su=0.0, fase=0.0, amp=6.5, passo=.43, sopra=.062, conv=None, rx=(.286, .330), rz=(.238, .238), z0=(-.040, -.118), ric=.12, punta=.18, fine=.52, picco=.20, n=20):
    """una ciocca lunga intera, dalla testa alla punta: l'onda comincia gia' sulla testa, cosi' la chioma non sembra una fila di tubi; conv = longitudine da cui parte (fermaglio, riga); passo = lunghezza di un'onda, contata dalla cima della testa: cosi' tutti gli strati ondeggiano insieme. Restituisce la ciocca e i suoi punti"""
    A = math.radians(la0 + 16) * .335; L = A + 1.178 - y1; P = []; e0 = surf(-16, lo, sopra); ry = e0.y
    for i in range(n + 1):
        s = i / n; q = s * L; f = 2 * math.pi * ((math.radians(90 - la0) * .335 + q) / passo + fase); k = smooth(s * 2.4); dl = amp * k * math.sin(f); dr = .012 * k * math.sin(f + 1.5)
        if q < A: l0 = lerp(lo, conv, 1 - smooth(q / (A * .85))) if conv is not None else lo; P.append(surf(la0 - (la0 + 16) * q / A, l0 + dl, lerp(.030, sopra + su, smooth(q / .085)) + dr))
        else:
            u = (q - A) / (L - A); g = smooth(u / .24); m = 1 + (su * .8 + dr) / .30 + ric * max(0.0, (u - .78) / .22) ** 1.5; P.append(cade(lo + dl, lerp(ry, y1, u), lerp(.318, lerp(*rx, u), g) * m, lerp(.269, lerp(*rz, u), g) * m, lerp(-.040, lerp(*z0, u), g)))
    return ciocca(P, r, w, punta, picco=picco, fine=fine, n=14, res=3), P
def tingi_(h, curve, col, raggio, forza=.8):
    """colora una ciocca intera: i punti della chioma vicini a una delle curve"""
    from mathutils import kdtree
    Q = [p for c in curve for p in catmull([tuple(q) for q in c], 10)]; K = kdtree.KDTree(len(Q)); [K.insert(G(p), i) for i, p in enumerate(Q)]; K.balance(); c3 = hexc(col)
    for v, d in zip(h.data.vertices, h.data.color_attributes[0].data):
        w = forza * (1 - smooth((K.find(v.co)[2] / raggio - .70) / .40))
        if w > 0: c = d.color; d.color = (*(lerp(c[j], c3[j], w) for j in range(3)), 1)
def treccia_(nome, P, a=.0115, b=.0052, r=.0074, passo=.054):
    """una treccina vera a tre capi lungo la curva P, schiacciata sulla testa"""
    Q = catmull([tuple(p) for p in P], 12); D = [0.0]
    for p, q in zip(Q, Q[1:]): D.append(D[-1] + (q - p).length)
    L = D[-1]; n = int(L / .0045); R = []; k = 0
    for i in range(n + 1):
        s = L * i / n
        while k < len(Q) - 2 and D[k + 1] < s: k += 1
        p = Q[k].lerp(Q[k + 1], (s - D[k]) / max(1e-9, D[k + 1] - D[k])); T_ = (Q[min(len(Q) - 1, k + 2)] - Q[max(0, k - 1)]).normalized(); n_ = out(p).normalized(); n_ = (n_ - T_ * n_.dot(T_)).normalized(); R.append((s, p, n_, T_.cross(n_)))
    D_ = [sweep('t', [p + e * (a * math.sin(2 * math.pi * (s / passo + j / 3))) + n_ * (b * math.sin(4 * math.pi * (s / passo + j / 3))) for s, p, n_, e in R], lambda t: r * min(1, .45 + t * 8, .45 + (1 - t) * 8), None, 1.15, out, 8, 1) for j in range(3)]
    o = fuse(nome, D_, .0026, 1, hairm); tinta_solchi(o, None, .0024, None, .8); o['conta'] = 1.3; return o
if HAIR == 'falena':      # Dama delle falene: riga in mezzo, tempie pettinate all'indietro fino al fermaglio, chioma lunga a onde, una ciocca larga davanti a ogni orecchio
    S = [cap(hl([(0, 50), (24, 45), (46, 31), (60, 16), (70, 4), (80, 0), (92, 5), (104, 2), (118, -14), (140, -30), (180, -38)]), 0.030)]; FA = lambda lo: .02 + .022 * (lo - 180) / 20
    for s in FS:
        for k, (p0, l9, r) in enumerate(((50, 30, .0215), (57, 41, .0225), (65, 52, .0225), (74, 63, .0225), (83, 75, .0220))):
            S.append(ciocca(pun((p0, s * 2.5, .022), (p0 + 2 - k, s * 17, .064 + .003 * k), (lerp(p0, l9, .42) + 1, s * 42, .076), (l9 + 3, s * 70, .078), (l9 - 1, s * 98, .078), (lerp(l9, 31, .48), s * 128, .080), (34 + 2.2 * k, s * 154, .082), (31 + 2.0 * k, s * 173, .080)), r, 1.75, 0.34, fine=0.70))
        # il ciuffo a tenda: una ciocca larga e una sottile che incorniciano la fronte
        S.append(ciocca(pun((51, s * 2, .020), (58, s * 13, .064), (52, s * 28, .084), (39, s * 42, .080), (24, s * 50, .066), (9, s * 54, .056), (-5, s * 54, .054), (-17, s * 58, .062), (-25, s * 68, .086)), .0225, 1.75, .15, fine=.40))
        S.append(ciocca(pun((50, s * 3, .020), (54, s * 9, .058), (46, s * 20, .072), (34, s * 30, .065), (24, s * 36, .053), (15, s * 39, .048), (8, s * 43, .053), (3, s * 51, .066)), .0165, 1.45, .17, fine=.34))
        # davanti all'orecchio, fino al petto: un'onda larga e una sottile sopra
        for dl, dx, dz, r, y1, of in ((0, 0, 0, .0195, .690, 0), (7, .022, -.014, .0165, .742, .008), (-5, -.016, .010, .0130, .800, .008), (3.5, .010, .008, .0105, .715, .018)):      # quattro fili larghi che scendono insieme come un boccolo
            S.append(ciocca(pun((46, s * (46 + dl), .040 + of), (30, s * (60 + dl), .068 + of), (11, s * (67 + dl), .064 + of), (-8, s * (64 + dl), .055 + of), (-24, s * (61 + dl), .050 + of)) + [V(s * (x + dx), lerp(1.066, y1, k / 5), z + dz) for k, (x, z) in enumerate(((.224, .136), (.206, .156), (.230, .174), (.210, .182), (.226, .186), (.258, .178)))], r, 1.85, .17, fine=.52, n=14))
    for lo in (0, 24, -24, 52, -52): S.append(ciocca(pun((86, lo, .030), (80, 180 - lo * .55, .066), (64, 180 - lo * .62, .080), (48, 180 - lo * .45, .084), (36, 180 - lo * .25, .082)), .0235, 1.70, .34, fine=.70))      # la cima, fino al fermaglio
    z_ = random.Random(3); LU = []
    for k in range(14): lo = 100 + 160 * k / 13; f = 1 - abs(k - 6.5) / 6.5; S.append(lunga_(46, lo, lerp(.700, .560, smooth(f)) + .026 * (k % 2), .0310, 1.95, 0, FA(lo) + z_.uniform(-.03, .03))[0])      # sotto, ciocche larghe
    for k in range(13): lo = 104 + 152 * k / 12; f = 1 - abs(k - 6) / 6; S.append(lunga_((40, 24, 33)[k % 3], lo, lerp(.800, .610, smooth(f)) + (.085, 0, .045)[k % 3], .0220, 1.95, .015, FA(lo) + .03 + z_.uniform(-.03, .03), 7.5, fine=.46, ric=.17)[0])      # sopra, di lunghezze diverse
    for k in range(9): lo = 180 + (k - 4) * 13.5; o, P = lunga_(35, lo, .770 - .050 * (1 - abs(k - 4) / 4) + (.070, 0, .035)[k % 3], .0205, 1.85, .034, FA(lo) + .03, 7.5, conv=180, fine=.44, ric=.20); S.append(o); LU += [P] if k in (1, 4, 6) else []      # il ciuffo raccolto ricade dal fermaglio
    h = pulisci(finish(S, 0.0045, 2)); tinta_solchi(h, None, 0.0046, lambda P: (np.clip((.98 - P[:, 2]) / .42, 0, 1) * .55, hexc('#8a62a8')), 0.80); h['conta'] = 1.45; tingi_(h, LU, '#c3b1dc', .0330, .78)      # tre ciocche color luna
elif HAIR == 'rovi':      # Principe dei rovi: argento, riga a destra, ciocche a lama che si aprono a ventaglio sotto la corona e girano in fuori sul collo; le orecchie restano libere
    S = [cap(hl([(0, 50), (26, 45), (48, 32), (62, 17), (72, 4), (82, 0), (92, 5), (104, 2), (118, -12), (136, -28), (180, -37)]), 0.028)]; riga = lambda p: ang(lerp(-12, -2, p), lerp(50, 124, p)); lama = lambda P, r, w=1.80, fine=.32: S.append(ciocca(P, r, w, .03, picco=.22, fine=fine))
    for k in range(13):      # la nuca: corte, aperte a ventaglio
        lo = 112 + 136 * k / 12; g = 1 if k % 2 else -1; lama(pun((24, lo - 3 * g, .034), (6, lo + 2 * g, .054), (-12, lo - 2 * g, .052), (-27, lo + 2 * g, .048)) + [appesa(lo + 3 * g, .268, 1.120 - .018 * (k % 3)), appesa(lo + 8 * g, .300, 1.082 - .022 * (k % 3))], .0235)
    for p, lo, la, w in ((.05, 67, 10, -.020), (.14, 82, 15, .018), (.24, 97, 11, -.020), (.35, 112, -15, .024), (.46, 125, -3, -.024), (.57, 138, -25, .026), (.68, 152, -9, -.024), (.79, 166, -28, .024), (.90, 180, -12, -.026), (.06, -78, 12, .020), (.18, -94, 12, -.018), (.31, -109, -12, .022), (.45, -122, -24, -.024), (.59, -136, -8, .026), (.74, -150, -28, -.024), (.88, -165, -12, .024)):
        lama(scorre(riga(p), (la, lo), gonfia(.096, .066, .108), w, .06, 1.2, 12), .0300, 1.55, .36)
    for p, lo, la, w in ((.10, 74, 27, .018), (.27, 103, 24, -.020), (.45, 131, 12, .024), (.63, 159, 7, -.024), (.84, -176, 11, .024), (.66, -142, 9, -.024), (.38, -114, 20, .020), (.16, -86, 26, -.018)):
        lama(scorre(riga(p), (la, lo), gonfia(.112, .088, .122), w, .30, 1.05, 11), .0215, 1.60, .32)
    for p, lo, la, off in ((.02, 52, 58, .158), (.20, 92, 60, .164), (.45, 140, 58, .160), (.70, -165, 60, .160), (.50, -118, 60, .158), (.20, -74, 60, .158), (.05, -42, 60, .150)):      # sopra la corona: ciuffi alzati
        lama(scorre(riga(p), (la, lo), (lambda o: lambda t: lerp(.014, .112, smooth(t / .36)) if t < .36 else lerp(.112, o, smooth((t - .36) / .64)))(off), .012, .1, .8, 10), .0225, 1.65, .34)
    for P, r, w in (([(50, -12, .020), (57, 0, .066), (49, 19, .078), (36, 34, .070), (23, 44, .060), (11, 49, .054), (1, 50, .054), (-9, 55, .066)], .0290, 1.75), ([(51, -11, .020), (57, 4, .066), (47, 16, .078), (34, 27, .069), (22, 33, .058), (12, 35, .051), (4, 40, .058)], .0265, 1.75), ([(50, -11, .020), (55, 0, .062), (45, 9, .074), (33, 17, .065), (23, 21, .055), (14, 22, .049), (8, 26, .054)], .0225, 1.70), ([(50, -12, .020), (53, -4, .058), (43, 1, .068), (32, 5, .060), (23, 7, .052), (16, 8, .048), (11, 11, .051)], .0170, 1.60), \
        ([(50, -15, .020), (55, -25, .060), (47, -39, .074), (35, -50, .069), (21, -56, .059), (8, -57, .053), (-3, -56, .053), (-14, -61, .066)], .0275, 1.75), ([(49, -15, .020), (52, -22, .056), (43, -32, .067), (31, -40, .060), (20, -43, .052), (11, -43, .049), (4, -48, .057)], .0215, 1.70), ([(48, -14, .020), (48, -18, .050), (39, -24, .058), (29, -28, .053), (20, -29, .048), (13, -32, .050)], .0140, 1.55), \
        ([(36, 56, .030), (24, 66, .060), (9, 70, .060), (-5, 68, .054), (-17, 66, .053), (-29, 72, .070)], .0215, 1.60), ([(24, -66, .036), (8, -71, .058), (-8, -68, .054), (-19, -66, .053), (-31, -74, .072)], .0205, 1.60)): lama(pun(*P), r, w, .34)
    h = pulisci(finish(S, 0.0042, 2)); tinta_solchi(h, None, 0.0040, None, 0.90); h['conta'] = 1.6
elif HAIR == 'alba':      # Fata dell'alba: lunghissimi e mossi, color pesca con le punte dorate; riga di lato, da una parte un'onda grande davanti alla spalla, dall'altra dietro l'orecchio sotto i fiori
    S = [cap(hl([(0, 50), (24, 45), (46, 31), (60, 16), (70, 4), (80, 0), (92, 5), (104, 2), (118, -14), (140, -30), (180, -38)]), 0.032)]; FA = lambda lo: .10 + .026 * (lo - 180) / 20
    for dl, dx, dz, r, y1, of in ((0, 0, 0, .0225, .668, 0), (6, -.022, -.012, .0185, .720, .008), (-5, .016, .010, .0150, .775, .008), (3, -.008, .010, .0115, .690, .020)):      # l'onda grande, alla sua destra
        S.append(ciocca(pun((51, 11, .020), (60, -3 - dl, .070 + of), (53, -24 - dl, .096 + of), (39, -42 - dl, .092 + of), (23, -52 - dl, .074 + of), (7, -57 - dl, .061 + of), (-8, -57 - dl, .054 + of), (-22, -58 - dl, .052 + of)) + [V(x + dx, lerp(1.055, y1, k / 5), z + dz) for k, (x, z) in enumerate(((-.212, .146), (-.190, .172), (-.220, .190), (-.196, .196), (-.220, .194), (-.266, .178)))], r, 1.85, .17, fine=.55, n=14))
    for P, r in (([(50, 10, .020), (57, -8, .066), (47, -27, .084), (33, -38, .074), (20, -43, .060), (9, -44, .053), (0, -47, .056), (-6, -55, .072)], .0180), ([(50, 9, .020), (54, -2, .058), (44, -12, .070), (32, -19, .062), (22, -21, .053), (14, -19, .049), (9, -23, .054), (5, -32, .068)], .0155), \
        ([(51, 13, .020), (57, 24, .062), (49, 38, .080), (35, 50, .074), (20, 57, .062), (6, 60, .054), (-6, 59, .053), (-16, 62, .062), (-23, 71, .084)], .0205), ([(50, 13, .020), (54, 20, .058), (45, 30, .070), (32, 39, .062), (21, 42, .052), (13, 41, .048), (7, 45, .054), (3, 53, .068)], .0165)): S.append(ciocca(pun(*P), r, 1.55, .17, fine=.38))
    z_ = random.Random(5); ax = dict(rx=(.292, .350), rz=(.240, .248))
    for s, c0 in ((1, 14), (-1, 10)):      # le tempie: indietro sopra l'orecchio, poi giu' nella chioma
        for k, (p0, l9) in enumerate(((52, 30), (60, 41), (69, 52), (78, 63))):
            lo = 122 + 9 * k; lz = s * lo; f = lambda s_: 2 * math.pi * ((.596 + s_ * .52) / .40 + FA(lz % 360)); P = pun((p0, c0 + s * 2, .024), (p0 + 1 - k, c0 + s * 20, .070), (lerp(p0, l9, .45) + 2, s * 46 + c0 * .3, .084), (l9 + 2, s * 74, .086), (l9 - 7, s * 98, .086), (l9 - 24, s * (113 + 4 * k), .086), (-12, lz + 4 * math.sin(f(0)), .076)); y1 = .650 - .020 * k
            for j in range(10): u = (j + 1) / 10; P.append(cade(lz + 6.5 * math.sin(f(u)), lerp(1.17, y1, u), lerp(.318, lerp(.292, .350, u), smooth(u / .3)) * (1.04 + .2 * max(0, u - .8) + .04 * math.sin(f(u) + 1.5)), lerp(.269, .246, smooth(u / .3)) * 1.04, lerp(-.040, lerp(-.040, -.118, u), smooth(u / .3))))
            S.append(ciocca(P, .0225, 1.80, .18, fine=.58, n=14, res=4))
    for k in range(15): lo = 100 + 160 * k / 14; f = 1 - abs(k - 7) / 7; S.append(lunga_(50, lo, lerp(.650, .500, smooth(f)) + .026 * (k % 2), .0320, 1.95, 0, FA(lo) + z_.uniform(-.02, .02), 7.5, .40, ric=.14, fine=.60, punta=.22, **ax)[0])
    for k in range(11): lo = 106 + 148 * k / 10; f = 1 - abs(k - 5) / 5; S.append(lunga_((46, 27, 37)[k % 3], lo, lerp(.770, .570, smooth(f)) + (.085, 0, .045)[k % 3], .0250, 2.00, .015, FA(lo) + .02 + z_.uniform(-.02, .02), 8.0, .40, fine=.56, punta=.24, ric=.16, **ax)[0])
    for k in range(7): lo = 180 + (k - 3) * 17; S.append(lunga_((74, 64, 80)[k % 3], lo, .690 - .070 * (1 - abs(k - 3) / 3) + (.075, 0, .040)[k % 3], .0240, 1.95, .032, FA(lo) + .02, 8.0, .40, conv=180 + (k - 3) * 11, fine=.56, punta=.24, ric=.16, **ax)[0])
    h = pulisci(finish(S, 0.0046, 2)); tinta_solchi(h, None, 0.0048, lambda P: (np.clip((1.20 - P[:, 2]) / .62, 0, 1) ** 1.1 * .80, hexc('#ffdc9c')), 0.74); h['conta'] = 1.50
elif HAIR == 'arciere':      # l'Arciere d'autunno: color mogano, tirati indietro in una coda alta e mossa, due treccine sulle tempie, due ciocche libere sulla fronte
    S = [cap(hl([(0, 53), (26, 48), (48, 36), (62, 21), (72, 8), (82, 5), (92, 9), (104, 6), (118, -8), (136, -23), (180, -31)]), 0.024)]; N_ = (55, 180)
    for lo0, la0 in ((8, 49.3), (-8, 49.3), (15, 48.3), (-15, 48.3), (22, 46.5), (-22, 46.5), (33, 42), (-33, 42), (44, 35.5), (-44, 35.5), (54, 27), (-54, 27), (63, 17.5), (-63, 17.5), (71, 9), (-71, 9), (81, 4), (-81, 4)):      # dalla fronte al nodo
        S.append(ciocca(scorre((la0 - 2, lo0), (N_[0] - 2, 180 - lo0 * .10), lambda t: lerp(-.021, .062, smooth(t / .30)) if t < .30 else lerp(.062, .066, (t - .30) / .52) if t < .82 else lerp(.066, .080, (t - .82) / .18), .005, .0, .9, 14), .0265, 1.95, .40, picco=.16, fine=.80))
    for lo0, la0 in ((100, 2), (-100, 2), (118, -12), (-118, -12), (136, -27), (-136, -27), (154, -34), (-154, -34), (171, -36), (-171, -36)):      # dalla nuca in su
        S.append(ciocca(scorre((la0 - 2, lo0), (N_[0] - 4, 180 - (180 - abs(lo0)) * (1 if lo0 > 0 else -1) * .08), lambda t: lerp(-.004, .064, smooth(t / .22)) if t < .22 else lerp(.064, .066, (t - .22) / .6) if t < .82 else lerp(.066, .080, (t - .82) / .18), .007, .0, .9, 12), .0285, 1.90, .40, picco=.16, fine=.80))
    for P, r in (([(49, 5, .024), (57, 3, .070), (52, -9, .096), (40, -20, .094), (28, -28, .078), (17, -32, .064), (8, -31, .057), (1, -34, .062), (-4, -41, .078)], .0180), ([(49, 7, .024), (56, 9, .066), (50, 18, .088), (39, 27, .082), (28, 32, .067), (19, 33, .056), (12, 36, .058), (7, 43, .072)], .0155), ([(50, 4, .024), (55, 1, .060), (47, -6, .078), (36, -12, .070), (27, -14, .058), (20, -12, .052), (15, -15, .054), (11, -22, .066)], .0130), \
        ([(34, 58, .034), (20, 66, .062), (4, 68, .060), (-11, 64, .054), (-23, 63, .055), (-32, 68, .070), (-37, 77, .094)], .0165), ([(34, -58, .034), (20, -66, .062), (4, -68, .060), (-11, -64, .054), (-23, -63, .055), (-32, -68, .070), (-37, -77, .094)], .0165)): S.append(ciocca(pun(*P), r, 1.55, .17, fine=.38))
    NO = surf(N_[0], 180, .085); AX = V(0, .42, -1).normalized(); S.append(ell('l', NO - AX * .012, (.050, .044, .046))); CO_ = catmull([tuple(p) for p in (NO - AX * .030, NO + AX * .030, NO + AX * .085 + V(0, .010, 0), V(0, 1.604, -.335), V(0, 1.556, -.402), V(0, 1.455, -.438), V(0, 1.330, -.446), V(0, 1.195, -.438), V(0, 1.060, -.424), V(0, .925, -.412), V(0, .790, -.405))], 6); M_C = len(CO_) - 1
    lar = lambda t: lerp(.030, .034, t / .12) if t < .12 else lerp(.034, .078, smooth((t - .12) / .26)) if t < .38 else lerp(.078, .046, smooth((t - .38) / .62))      # stretta nell'anello, poi piena
    for k in range(17):      # la coda: passa nell'anello, si alza un poco e ricade a onde
        a = 2 * math.pi * k / 12 if k < 12 else 2 * math.pi * (k - 12) / 5 + .3; q = 1.0 if k < 12 else .50; fine_ = (.93, .84, .99, .88, .96, .80)[k % 6]; P = []
        for i in range(19):
            t = fine_ * i / 18; j = min(M_C - 1, int(t * M_C)); p = CO_[j].lerp(CO_[j + 1], t * M_C - j); T_ = (CO_[min(M_C, j + 2)] - CO_[max(0, j - 1)]).normalized(); e2 = T_.cross(V(1, 0, 0)).normalized(); w_ = .034 * smooth((t - .25) / .35) * math.sin(2 * math.pi * (1.75 * t + .035 * math.cos(a)) + .6); ap = lar(t) * q * (1 + .55 * max(0, t / fine_ - .84) / .16); P.append(p + V(1, 0, 0) * (ap * math.cos(a) * 1.12 + w_) + e2 * (ap * math.sin(a) * .74 + .010 * math.cos(2 * math.pi * 1.75 * t)))
        S.append(ciocca(P, .0270, 1.70, .18, picco=.30, fine=.58, n=14, res=3))
    h = pulisci(finish(S, 0.0044, 2)); tinta_solchi(h, None, 0.0046, None, 0.78); h['conta'] = 1.35
    for s in FS: treccia_('capelli_treccia' + ('_L' if s > 0 else '_R'), pun((31, s * 51, .070), (29, s * 62, .092), (26, s * 78, .100), (27, s * 96, .101), (33, s * 118, .101), (41, s * 140, .101), (48, s * 160, .102), (53, s * 173, .104)))      # dalla tempia, sopra l'orecchio, fino al nodo
