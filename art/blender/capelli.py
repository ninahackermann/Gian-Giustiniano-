# Acconciature (eseguito dentro personaggi.py: usa surf, lock, cap, fuse...)
PAL = {'gabri': ('#83684a', '#b3946a', '#dcc398'), 'mirtilla': ('#c9486a', '#f27f98', '#ffb3c1'), 'elfo': ('#d9b765', '#f7e3a1', '#fff6d6'), 'stregone': ('#b9c6e6', '#eef3ff', '#ffffff'), 'impiegato': ('#c0954a', '#ddb563', '#f5dda0'), 'laguna': ('#bd9550', '#d9b468', '#f5dfa6')}.get(WHO, ('#e58a12', '#ffb92e', '#ffdf6e') if ME else ('#07060b', '#120f1a', '#332a5c'))
def finish(S, vox=0.006, it=4, tips=False):
    h = fuse('capelli', S, vox, it, hairm); a, b, c3 = (hexc(q) for q in PAL)
    if tips: paint(h, lambda x, y, z: mix(mix(a, b, smooth((out((x, y, z)).length - 0.31) / 0.05)), c3, 0.75 * smooth((0.80 - y) / 0.28)))
    else: paint(h, lambda x, y, z: mix(mix(a, b, smooth((out((x, y, z)).length - 0.30) / 0.05)), c3, (1 if ME else 0.3) * smooth((out((x, y, z)).length - 0.375) / 0.07)))
    return h
MHL = [(0, 40), (45, 33), (68, 10), (84, 0), (104, 6), (130, -22), (180, -30)]

if HAIR == 'spazzola':      # Gabri: lati corti, sopra lungo e mosso, pettinato in su, all'indietro e di lato
    S = [cap(hl([(0, 45), (22, 43), (40, 46), (54, 34), (66, 14), (80, 4), (104, 6), (130, -22), (180, -30)]), 0.018)]
    tuft = lambda pts, r, w=1.35: sweep('l', pts, lambda t: r * (0.60 + 0.52 * math.sin(math.pi * min(1, 0.08 + t))) * max(0.05, (1 - smooth((t - 0.55) / 0.45)) ** 0.8), None, w, out)
    for k in range(13):      # ciuffo: nasce dalla fronte, sale e si piega verso la sua sinistra, a onde
        lo = -57 + 9.4 * k; q = max(0.0, 1 - abs(k - 7) / 8.0); w = 0.011 * (1, -0.6, 0.3)[k % 3]; b = (46, 43, 48)[k % 3] - 7 * abs(k - 6) / 6
        S.append(tuft([surf(b, lo, 0.004), surf(b + 5, lo - 2, 0.034 + 0.030 * q + w), surf(b + 14, lo + 4, 0.062 + 0.062 * q - w), surf(b + 26, lo + 17, 0.066 + 0.066 * q + w), surf(80 - abs(k - 6), lo + 62, 0.074 + 0.044 * q - w), surf(62, lo + 116, 0.066 + 0.014 * q)], 0.021 + 0.004 * (k % 2), 1.25))
    for k in range(9):      # secondo giro: scende sulla nuca, lunghezze diverse
        lo = -80 + 20 * k; w = 0.010 * (1 if k % 2 else -1); j = (k * 7) % 5
        S.append(tuft([surf(60, lo, 0.03), surf(74, lo + 12, 0.076 + w), surf(84, lo + 60, 0.092 - w), surf(64, 180 + lo * 0.95, 0.078 + w), surf(38, 180 + lo * 1.0, 0.060 - w), surf(10 - 4 * j, 180 + lo * 1.02, 0.036)], 0.038, 1.45))
    for s in (-1, 1):       # lati corti, pettinati all'indietro
        for k in range(5): S.append(tuft([surf(46 - 9 * k, s * (58 + 5 * k), 0.006), surf(46 - 10 * k, s * (78 + 4 * k), 0.026), surf(38 - 11 * k, s * 108, 0.034), surf(26 - 11 * k, s * 140, 0.034), surf(16 - 10 * k, s * 168, 0.026)], 0.022, 1.5))
        for k in range(4): S.append(tuft([surf(40 - 3 * k, s * (176 - 15 * k), 0.022), surf(22 - 3 * k, s * (175 - 14 * k), 0.034), surf(2 - 3 * k, s * (174 - 13 * k), 0.032), surf(-20 - 3 * k, s * (172 - 12 * k), 0.016)], 0.026, 1.5))      # nuca
        S.append(tuft([surf(20, s * 72, 0.008), surf(6, s * 76, 0.010), surf(-9, s * 78, 0.002)], 0.016, 1.6))
    h = finish(S, 0.0048, 2); a, b, c3 = (hexc(q) for q in PAL); h.data.color_attributes.remove(h.data.color_attributes[0]); ash = hexc('#8f7655')
    paint(h, lambda x, y, z: (lambda r: mix(mix(ash, mix(a, b, smooth((r - 0.318) / 0.05)), smooth((r - 0.300) / 0.03)), c3, 0.95 * smooth((r - 0.372) / 0.055)))(out((x, y, z)).length))      # lati cenere, punte dorate
elif HAIR == 'lisci':       # Lei: neri, lisci e lunghissimi, riga in mezzo; davanti scendono sul petto
    S = [cap(hl([(0, 50), (24, 43), (48, 24), (68, -10), (95, -34), (180, -38)]), 0.04)]
    P_ = lambda a, rx, rz, y, z0: V(rx * math.sin(a), y, z0 + rz * math.cos(a)); str_ = lambda t: 1.0 if t < 0.8 else max(0.10, 1 - smooth((t - 0.8) / 0.2) * 0.9)
    for s in (-1, 1):
        for k, (pl, lo) in enumerate(((54, 57), (64, 73), (75, 92), (86, 114), (89, 136), (89, 158))):
            P0 = surf(pl, s * 2.0, 0.020); S.append(lock([P0, surf(52 - 3 * k, s * (24 + 13 * k), 0.050), surf(14, s * lo, 0.055), surf(-22, s * (lo + 2), 0.050), surf(-44, s * (lo + 4), 0.052)], 0.046, 1.6, 0.30))
        for k, (x, z, y1) in enumerate(((0.196, 0.150, 0.66), (0.236, 0.122, 0.62), (0.268, 0.078, 0.60))):      # davanti
            S.append(sweep('l', [surf(4, s * (58 + 11 * k), 0.046), surf(-26, s * (60 + 11 * k), 0.040), V(s * (x + 0.022), 1.03, z - 0.004), V(s * x, 0.90, z + 0.006), V(s * (x - 0.010), 0.78, z + 0.008), V(s * (x - 0.016), y1, z)], lambda t: 0.030 * (0.8 + 0.2 * smooth(t * 3)) * str_(t), None, 1.5, (s * 0.55, 0, 0.85)))
    for i in range(9):          # dietro: ciocche dritte, quasi pari in fondo
        lo = 104 + 19 * i; a = math.radians(lo); y1 = 0.43 + 0.022 * (i % 2) + 0.012 * abs(i - 4)
        S.append(sweep('l', [surf(40, lo, 0.03), surf(-18, lo, 0.056), P_(a, 0.305, 0.250, 0.92, -0.085), P_(a, 0.300, 0.225, 0.74, -0.105), P_(a, 0.292, 0.212, 0.58, -0.125), P_(a, 0.286, 0.205, y1, -0.140)], lambda t: 0.046 * (0.8 + 0.25 * smooth(t * 2)) * str_(t), None, 1.55, out))
    for i in range(7): lo = 122 + 19.3 * i; a = math.radians(lo); S.append(lock([surf(30, lo, 0.02), surf(-30, lo, 0.036), P_(a, 0.262, 0.19, 0.88, -0.08), P_(a, 0.255, 0.165, 0.70, -0.10), P_(a, 0.250, 0.160, 0.52, -0.12)], 0.05, 1.6, 0.3))
    for lo in range(126, 235, 18): S.append(lock([surf(88, lo, 0.034), surf(66, lo, 0.054), surf(30, lo, 0.058), surf(-8, lo, 0.056), surf(-40, lo, 0.048)], 0.050, 1.7, 0.3))
    finish(S, 0.0052, 2)
elif HAIR == 'ciuffo':
    S = [cap(hl(MHL), 0.035)]
    for k in range(6):      # onda: ciocche che nascono dalla riga e scorrono di lato, con la punta all'insu'
        S.append(lock([surf(46 + 7 * k, 52 - 3 * k, 0.012), surf(55 + 6 * k, 26 - 4 * k, 0.062 + 0.008 * k), surf(53 + 7 * k, -6 - 8 * k, 0.098 + 0.012 * k), surf(44 + 8 * k, -38 - 9 * k, 0.082 + 0.014 * k), surf(42 + 9 * k, -62 - 9 * k, 0.10 + 0.018 * k)], 0.047 + 0.003 * (k < 4), 1.45))
    for lo in range(-150, 181, 25):
        if abs(lo) >= 100: S.append(lock([surf(80, lo, 0.03), surf(48, lo, 0.045), surf(14, lo + 4, 0.036), surf(-14, lo + 7, 0.028), surf(-34, lo + 10, 0.026)], 0.038, 1.7))
    for k, lo in enumerate((102, 124, 146, 168, 190, 212, 234, 257)):     # secondo strato, a onda
        w = 1 if k % 2 else -1; e = -24 - 10 * (k % 2)
        S.append(sweep('l', [surf(84, lo + 14, 0.045), surf(56, lo + 5, 0.078), surf(26, lo - 4 * w, 0.076), surf(0, lo + 3 * w, 0.064), surf(e, lo + 8 * w, 0.056), surf(e - 7, lo + 15 * w, 0.078)], lambda t: 0.043 * (0.6 + 0.55 * math.sin(math.pi * min(1, 0.1 + t))) * max(0.05, (1 - smooth((t - 0.6) / 0.4)) ** 0.75), None, 1.45, out))
    for s in (-1, 1):
        S += [lock([surf(62, s * 62, 0.03), surf(36, s * 72, 0.04), surf(14, s * 76, 0.026), surf(-6, s * 77, 0.012)], 0.032, 1.5), lock([surf(66, s * 92, 0.03), surf(38, s * 98, 0.045), surf(14, s * 104, 0.034), surf(-4, s * 112, 0.026)], 0.038, 1.6)]
    finish(S, 0.006, 3)
elif HAIR == 'riga':        # corti e ordinati, riga di lato e ciuffo sulla fronte
    S = [cap(hl(MHL), 0.04)]
    for k in range(7):
        la = 44 + 6 * k; S.append(lock([surf(la, 34 + 2 * k, 0.018), surf(min(86, la + 8), 6, 0.062), surf(la + 3, -30 - 6 * k, 0.062), surf(la - 16, -62 - 8 * k, 0.05), surf(la - 34, -78 - 8 * k, 0.03)], 0.043, 1.6, 0.08))
    for k in range(3): S.append(lock([surf(52 + 13 * k, 36 + 6 * k, 0.016), surf(40 + 8 * k, 60 + 9 * k, 0.05), surf(8 + 4 * k, 78 + 10 * k, 0.026)], 0.036, 1.5))
    S.append(lock([surf(58, 26, 0.04), surf(54, 4, 0.085), surf(38, -14, 0.075), surf(25, -24, 0.03)], 0.034, 1.4))
    for lo in range(-150, 181, 25):
        if abs(lo) >= 95: S.append(lock([surf(80, lo, 0.03), surf(48, lo, 0.045), surf(10, lo, 0.036), surf(-28, lo, 0.024)], 0.038, 1.7))
    finish(S)
elif HAIR in ('mosso', 'indietro'):      # biondo cenere, corto: spettinato con la frangia aperta / pettinato all'indietro
    back = HAIR == 'indietro'; S = [cap(hl([(0, 40), (45, 34), (68, 10), (84, 0), (104, 4), (130, -16), (180, -22)] if back else [(0, 52), (30, 46), (52, 34), (70, 12), (84, 2), (104, 4), (130, -16), (180, -22)]), 0.045 if back else 0.062)]
    tuft = lambda pts, r, w=1.35: sweep('l', pts, lambda t: r * (0.62 + 0.5 * math.sin(math.pi * min(1, 0.08 + t))) * max(0.05, (1 - smooth((t - 0.5) / 0.5)) ** 0.8), None, w, out)
    for i in range(18):      # due strati che scendono dal vertice, con la punta mossa
        lo = -180 + 20 * i; f = abs(lo); w = 1 if i % 2 else -1
        if f < (105 if back else 70): continue
        e = -30 + 5 * (i % 3) if f > 100 else 2; S.append(tuft([surf(82, lo, 0.04), surf(54, lo, 0.066), surf(22, lo + 3 * w, 0.064), surf((e + 22) / 2, lo + 6 * w, 0.054), surf(e, lo + 11 * w, 0.050)], 0.040))
    for i in range(16):
        lo = -174 + 22.5 * i; f = abs(lo); w = -1 if i % 2 else 1
        if f < (112 if back else 60): continue
        e = 2 - 9 * (i % 3); S.append(tuft([surf(84, lo, 0.05), surf(60, lo - 3 * w, 0.092), surf(34, lo, 0.094), surf(e + 12, lo + 7 * w, 0.082), surf(e, lo + 15 * w, 0.100)], 0.036))
    if back:
        for k in range(11):      # dalla fronte all'indietro
            lo = -52 + 10.4 * k; h = 0.088 + 0.022 * (k % 2) - 0.0005 * abs(lo)
            S.append(tuft([surf(37 + 3 * (k % 2), lo, 0.010), surf(49, lo * 1.02 + 2, h * 0.86), surf(68, lo * 1.15 + 5, h + 0.022), surf(86, lo * 1.4, h + 0.012), surf(62, 180 - lo * 0.9, 0.100), surf(36, 180 - lo * 0.9, 0.112)], 0.031, 1.2))
        for lo, r in ((-20, 0.022), (6, 0.024), (24, 0.019)): S.append(tuft([surf(76, lo + 10, 0.09), surf(66, lo + 4, 0.150), surf(54, lo - 4, 0.158), surf(46, lo - 10, 0.128)], r, 1.2))
        for s in (-1, 1):
            for k in range(4): S.append(tuft([surf(40 - 11 * k, s * (57 + 7 * k), 0.010), surf(43 - 12 * k, s * (80 + 4 * k), 0.052), surf(34 - 13 * k, s * 112, 0.068), surf(24 - 14 * k, s * 142, 0.092)], 0.030, 1.25))
    else:
        for s, n in ((-1, 5), (1, 4)):      # frangia: nasce dalla riga, si alza e si apre ai lati della fronte
            for k in range(n): S.append(tuft([surf(80, 10, 0.045), surf(68, 10 + s * (12 + 9 * k), 0.118), surf(52 - 3 * k, 10 + s * (22 + 13 * k), 0.116), surf(38 - 6 * k, 10 + s * (30 + 15 * k), 0.074), surf(31 - 8 * k, 10 + s * (25 + 15.5 * k), 0.030)], 0.034, 1.25))
        for lo, e, r in ((-8, 23, 0.021), (-24, 20, 0.019)): S.append(tuft([surf(72, 8, 0.09), surf(58, lo + 10, 0.120), surf(38, lo + 3, 0.080), surf(e, lo - 4, 0.030)], r, 1.2))
        for lo, w in ((-30, 1), (20, -1), (62, 1), (-72, -1), (170, 1), (120, -1), (-125, 1)): S.append(tuft([surf(84, lo, 0.06), surf(78, lo + 10 * w, 0.120), surf(66, lo + 24 * w, 0.150), surf(60, lo + 40 * w, 0.170)], 0.026, 1.2))
    for s in (-1, 1): S.append(tuft([surf(48, s * 70, 0.03), surf(24, s * 77, 0.040), surf(6, s * 79, 0.022), surf(-7, s * 80, 0.010)], 0.028))
    finish(S, 0.005, 2)
elif HAIR == 'punte':       # ciocche bianche spettinate verso l'alto, sopra la benda
    import random
    q = random.Random(5); S = [cap(hl([(0, 26), (60, 20), (95, 6), (130, -20), (180, -28)]), 0.04)]
    for la, n, L in ((82, 4, 0.26), (64, 9, 0.25), (44, 13, 0.21), (24, 14, 0.15), (2, 14, 0.10)):
        for i in range(n):
            lo = ((i / n * 360 + la * 1.3 + q.uniform(-8, 8) + 180) % 360) - 180
            if la < 40 and abs(lo) < (42 if la > 10 else 100): continue
            P0 = surf(la, lo, 0.01); e = out(P0).normalized(); d = (e * (0.75 if la > 10 else 0.5) + V(0.12, 0.75 if la > 10 else -0.7, -0.05)).normalized(); l = L * q.uniform(0.85, 1.15)
            S.append(sweep('l', [P0, P0 + d * l * 0.5 + e * 0.02, P0 + d * l + V(0.03, 0, 0)], lambda t: 0.05 * (1 - t) ** 0.75 + 0.003, None, 1.25, out))
    for k in range(5): S.append(lock([surf(60, (k - 2) * 17, 0.03), surf(46, (k - 2) * 20, 0.075), surf(28, (k - 2) * 23 + 5, 0.07), surf(17 + 3 * (k % 2), (k - 2) * 25 + 9, 0.05)], 0.034, 1.4))
    finish(S)
elif HAIR == 'bimba':       # rosa, alle spalle: frangia a punte, ciocche che si aprono in fuori e un ciuffetto in cima
    S = [cap(hl([(0, 44), (30, 38), (54, 20), (72, -12), (95, -34), (180, -38)]), 0.05)]
    tuft = lambda pts, r, w=1.45: sweep('l', pts, lambda t: r * (0.62 + 0.5 * math.sin(math.pi * min(1, 0.08 + t))) * max(0.05, (1 - smooth((t - 0.55) / 0.45)) ** 0.8), None, w, out)
    for k, (lo, e) in enumerate(((-44, 19), (-29, 14), (-14, 18), (0, 13), (14, 18), (29, 14), (44, 19))): S.append(tuft([surf(84, lo * 0.5, 0.05), surf(62, lo * 0.85, 0.080), surf(40, lo, 0.078), surf(e + 8, lo * 1.02, 0.052), surf(e, lo * 0.98, 0.034)], 0.036, 1.5))
    ring = lambda a, rx, rz, y, z0=-0.03: V(rx * math.sin(math.radians(a)), y, z0 + rz * math.cos(math.radians(a)))
    for s in (-1, 1):      # davanti: due ciocche larghe che incorniciano il viso
        S.append(tuft([surf(80, s * 20, 0.05), surf(48, s * 58, 0.072), surf(12, s * 68, 0.066), surf(-20, s * 70, 0.060), V(s * 0.262, 1.045, 0.150), V(s * 0.215, 0.965, 0.185)], 0.047, 1.5))
        S.append(tuft([surf(82, s * 30, 0.05), surf(50, s * 78, 0.076), surf(10, s * 86, 0.078), V(s * 0.352, 1.110, 0.060), V(s * 0.372, 1.000, 0.075), V(s * 0.400, 0.925, 0.120)], 0.053, 1.5))
    for i in range(9):          # dietro, lunghe fino alle spalle con la punta in fuori
        a = 108 + 18 * i; w = 1 if i % 2 else -1; y1 = 0.850 + 0.035 * (i % 3)
        S.append(tuft([surf(84, a, 0.05), surf(48, a, 0.080), surf(8, a, 0.084), ring(a + 2 * w, 0.345, 0.290, 1.06), ring(a + 5 * w, 0.360, 0.300, 0.95), ring(a + 14 * w, 0.445, 0.385, y1)], 0.060, 1.5))
    for i in range(8):          # strato interno
        a = 117 + 18 * i; S.append(tuft([surf(30, a, 0.03), surf(-28, a, 0.045), ring(a, 0.285, 0.235, 0.98), ring(a, 0.290, 0.240, 0.88)], 0.056, 1.6))
    for lo, w, e, r_ in ((92, 1, -14, 0.040), (112, -1, -34, 0.050), (134, 1, -8, 0.038), (152, 1, -40, 0.052), (176, -1, -20, 0.044), (196, 1, -44, 0.050), (214, -1, -12, 0.038), (234, -1, -36, 0.052), (254, 1, -10, 0.038), (272, -1, -24, 0.042)):
        S.append(tuft([surf(86, lo, 0.05), surf(64, lo - 5 * w, 0.098), surf(36, lo + 5 * w, 0.112), surf((e + 30) / 2 - 6, lo + 2 * w, 0.112), surf(e + 8, lo - 7 * w, 0.118), surf(e, lo - 17 * w, 0.150)], r_, 1.35))
    t0 = surf(88, 0, 0.05); S.append(sweep('l', [t0, t0 + V(-0.012, 0.055, 0.004), t0 + V(-0.004, 0.115, 0.012), t0 + V(0.036, 0.140, 0.022), t0 + V(0.058, 0.118, 0.028)], lambda t: 0.024 * (1 - t) ** 0.6 + 0.006, None, 1.2, (0, 0, 1)))
    h = finish(S, 0.0055, 2); a, b, c3 = (hexc(q) for q in PAL); rr = lambda q: math.hypot(q.x, max(0, q.y), q.z)
    h.data.color_attributes.remove(h.data.color_attributes[0]); paint(h, lambda x, y, z: mix(mix(a, b, smooth((rr(out((x, y, z))) - 0.335) / 0.038)), c3, 0.85 * smooth((rr(out((x, y, z))) - 0.378) / 0.045)))      # solchi scuri, ciocche chiare
elif HAIR in ('caschetto', 'codini'):
    S = [cap(hl([(0, 46), (28, 38), (52, 18), (72, -12), (95, -34), (180, -38)]), 0.04)]
    for s in (-1, 1):
        for k, (pl, lo) in enumerate(((50, 58), (60, 74), (72, 92), (84, 112), (89, 134), (89, 156), (89, 176))):
            S.append(lock([surf(pl, s * 2.5, 0.022), surf(50 - 3 * k, s * (26 + 12 * k), 0.052), surf(12, s * lo, 0.06), surf(-22, s * lo, 0.062), surf(-44, s * (lo - 3), 0.035)], 0.047, 1.55, 0.1))
        S.append(lock([surf(62, s * 3, 0.03), surf(46, s * 14, 0.06), surf(28, s * 34, 0.045), surf(17, s * 47, 0.02)], 0.033, 1.5))
    for lo in (() if WHO == 'piratessa' else range(130, 231, 20)): S.append(lock([surf(88, lo, 0.034), surf(66, lo, 0.056), surf(30, lo, 0.062), surf(-8, lo, 0.058), surf(-40, lo, 0.045)], 0.052, 1.7, 0.1))
    finish(S)
    if HAIR == 'codini':
        for s in (-1, 1):
            c = surf(48, s * 52, 0.085); b = ell('codino' + ('_L' if s > 0 else '_R'), c, (0.098, 0.09, 0.098), hairm); paint(b, lambda x, y, z: mix(hexc(PAL[1]), hexc(PAL[2]), 0.45 * smooth((y - c.y) / 0.08)))
            torus('elastico', surf(48, s * 52, 0.03), 0.07, 0.07, 0.016, orange, V(0, 1, 0).rotation_difference(out(c).normalized()).to_euler())
else:                       # lunghi, con riga centrale e punte arricciate
    elf = WHO == 'elfo'; S = [cap(hl([(0, 48), (28, 40), (52, 22), (72, 14), (95, 8), (120, -30), (180, -38)] if elf else [(0, 48), (28, 40), (52, 20), (72, -14), (95, -34), (180, -38)]), 0.04)]
    for s in (-1, 1):
        for k, (pl, lo) in enumerate(((52, 60), (62, 76), (74, 94), (86, 114), (89, 136), (89, 158))):
            P0 = surf(pl, s * 2.5, 0.022)
            if elf and k < 3: S.append(lock([P0, surf(52, s * (28 + 13 * k), 0.05), surf(26, s * (66 + 14 * k), 0.045), surf(14, s * (102 + 12 * k), 0.05)], 0.044, 1.5, 0.12)); continue
            S.append(lock([P0, surf(50 - 3 * k, s * (26 + 13 * k), 0.052), surf(12, s * lo, 0.056), surf(-24, s * (lo + 3), 0.05), surf(-46, s * (lo + 4), 0.052)] + ([V(s * 0.262, 0.965, 0.115), V(s * 0.225, 0.90, 0.15)] if k == 0 else []), 0.046, 1.55, 0.12 if k else 0.03))
    P_ = lambda a, rx, rz, y, z0: V(rx * math.sin(a), y, z0 + rz * math.cos(a))
    for i in range(8):          # strato interno: riempie, piu' corto
        lo = 118 + 17.7 * i; a = math.radians(lo); S.append(lock([surf(30, lo, 0.02), surf(-30, lo, 0.036), P_(a, 0.27, 0.20, 0.88, -0.09), P_(a, 0.265, 0.17, 0.72, -0.10), P_(a, 0.27, 0.17, 0.60, -0.12)], 0.05, 1.5, 0.05))
    for i, (lo, y1, w) in enumerate(((112, 0.60, 1), (132, 0.50, -1), (153, 0.56, 1), (173, 0.45, -1), (194, 0.52, 1), (214, 0.47, -1), (232, 0.55, 1), (249, 0.60, -1))):   # strato esterno: ciocche a S
        a = math.radians(lo); u = 0.13 * w
        S.append(sweep('l', [surf(40, lo, 0.03), surf(-22, lo + 3 * w, 0.064), P_(a + u * 0.4, 0.315, 0.262, 0.92, -0.10), P_(a - u, 0.315, 0.235, 0.77, -0.125), P_(a + u * 0.6, 0.335, 0.24, y1 + 0.09, -0.15), P_(a + u * 1.9, 0.365, 0.272, y1, -0.185), P_(a + u * 2.9, 0.38, 0.30, y1 + 0.045, -0.205)],
                       lambda t: 0.056 * (0.55 + 0.6 * math.sin(math.pi * min(1, 0.1 + t * 0.95)) ** 0.8) * max(0.05, (1 - smooth((t - 0.62) / 0.38)) ** 0.75), None, 1.35, out))
    for lo in (() if WHO == 'piratessa' else range(130, 231, 20)): S.append(lock([surf(88, lo, 0.034), surf(66, lo, 0.056), surf(30, lo, 0.062), surf(-8, lo, 0.058), surf(-40, lo, 0.045)], 0.052, 1.7, 0.1))
    if HAIR == 'chignon':
        S += [ell('b', surf(70, 180, 0.13), (0.105, 0.095, 0.105)), sweep('b', [surf(74, 180, 0.03), surf(70, 180, 0.13)], 0.06), lock([surf(64, 4, 0.03), surf(48, 22, 0.075), surf(22, 40, 0.06), surf(-8, 47, 0.05), surf(-30, 46, 0.03)], 0.03, 1.4)]
    finish(S, 0.006, 3, not elf)

if WHO == 'lei':            # cerchietto con la cresta da calopsita e orecchini
    sweep('cerchietto', [surf(la, lo, 0.074) for la, lo in ((4, 88), (30, 86), (58, 80), (82, 60), (82, -60), (58, -80), (30, -86), (4, -88))], 0.013, yellow, 1.7, out)
    top = surf(86, 0, 0.07); fm = mat('cresta', '#ffffff', 0.28, 0.8, vc=True); ya, yb = hexc('#ffd21a'), hexc('#ff8a14')
    for i in range(5):
        d = (i - 2); f = abs(d) / 2; H = 0.23 - 0.07 * f
        o = sweep('piuma_cresta', [top + V(d * 0.02, -0.02, 0.03), top + V(d * 0.034, H * 0.55, 0.055), top + V(d * 0.05, H, 0.0), top + V(d * 0.06, H * 1.08, -0.085)], lambda t: 0.004 + 0.021 * math.sin(math.pi * (0.16 + 0.8 * t)) ** 0.9, fm, 1.0, (0, 0.3, 1))
        paint(o, lambda x, y, z: mix(ya, yb, smooth((y - top.y - 0.10) / 0.13)))
if WHO in ('lei', 'piratessa'):
    for s in (-1, 1): torus('orecchino', surf(-32, s * 63, 0.03) + V(0, -0.02, 0), 0.028, 0.028, 0.0065, gold, (math.pi / 2, 0.6 * s, 0), k=10)
