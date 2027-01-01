# Acconciature (eseguito dentro personaggi.py: usa surf, lock, cap, fuse...)
PAL = {'comandante': ('#eba02a', '#fdb832', '#ffdf74'), 'gabri': ('#d8b28a', '#edcfa2', '#fdeccb'), 'lei': ('#07060b', '#0f0d14', '#1c1927'), 'mirtilla': ('#3d291f', '#6f4c38', '#a98465'), 'elfo': ('#c79f58', '#ebcd88', '#fbecc0'), 'stregone': ('#7f93c8', '#b9c8ee', '#eef3ff'), 'impiegato': ('#a98d5c', '#dcc897', '#ffffff'), 'laguna': ('#1c1411', '#43302a', '#7f6252')}.get(WHO, ('#e58a12', '#ffb92e', '#ffdf6e') if ME else ('#07060b', '#120f1a', '#332a5c'))
def finish(S, vox=0.006, it=4, tips=False):
    h = fuse('capelli', S, vox, it, hairm); a, b, c3 = (hexc(q) for q in PAL)
    if tips: paint(h, lambda x, y, z: mix(mix(a, b, smooth((out((x, y, z)).length - 0.31) / 0.05)), c3, 0.75 * smooth((0.80 - y) / 0.28)))
    else: paint(h, lambda x, y, z: mix(mix(a, b, smooth((out((x, y, z)).length - 0.30) / 0.05)), c3, (1 if ME else 0.3) * smooth((out((x, y, z)).length - 0.375) / 0.07)))
    return h
MHL = [(0, 40), (45, 33), (68, 10), (84, 0), (104, 6), (130, -22), (180, -30)]

if HAIR == 'spazzola':      # Gabri: ciocche separate e opache, pettinate in su, indietro e verso la sua sinistra; lati corti e sfumati
    exec(compile(open(os.path.join(HERE, 'ciuffo_gabri.py'), encoding='utf-8').read(), 'ciuffo_gabri.py', 'exec'))
elif HAIR == 'lisci':       # Lei: neri, lisci e lunghissimi, riga in mezzo; davanti scendono sul petto
    elf = WHO in ('elfo', 'stregone')      # l'elfo (e lo stregone, coi capelli color luna): gli stessi capelli lisci, ma passano dietro le orecchie e scendono sulla schiena
    S = [cap(hl([(0, 50), (24, 44), (48, 27), (70, 15), (95, 8), (120, -30), (180, -38)] if elf else [(0, 50), (24, 43), (48, 24), (68, -10), (95, -34), (180, -38)]), 0.034 if elf else 0.04)]
    giu = lambda y: 0.79 + 0.21 * smooth((y - 0.48) / 0.52)      # verso le punte la chioma si raccoglie
    P_ = lambda a, rx, rz, y, z0: V(rx * giu(y) * math.sin(a), y, z0 + rz * giu(y) * math.cos(a)); str_ = lambda t: 1.0 if t < 0.96 else 0.86      # taglio pari, netto
    for s in (-1, 1):
        for k, (pl, lo) in enumerate(((54, 57), (64, 73), (75, 92), (86, 114), (89, 136), (89, 158))):
            P0 = surf(pl, s * 2.0, 0.020)
            if elf and k < 3: S.append(lock([P0, surf(54 - 2 * k, s * (26 + 13 * k), 0.040), surf(30, s * (62 + 14 * k), 0.040), surf(10, s * (102 + 11 * k), 0.046)], 0.040, 1.6, 0.12)); continue
            if k > 2:      # dietro l'orecchio: una ciocca sola fino in fondo
                a = math.radians(s * lo); S.append(sweep('l', [P0, surf(60, s * (31 + 12 * k), 0.048), surf(24, s * lo, 0.054), surf(-6, s * lo, 0.052), P_(a, 0.322, 0.268, 1.02, -0.070), P_(a, 0.312, 0.245, 0.86, -0.090), P_(a, 0.300, 0.222, 0.68, -0.115), P_(a, 0.292, 0.210, 0.50, -0.138)], lambda t: 0.040 * str_(t), None, 1.6, out)); continue
            x, z = ((0.206, 0.160), (0.246, 0.128), (0.278, 0.082))[k]; S.append(lock([P0, surf(52 - 3 * k, s * (24 + 13 * k), 0.050), surf(14, s * lo, 0.055), surf(-20, s * (lo + 2), 0.050), V(s * (x + 0.016), 1.05, z - 0.004)], 0.046, 1.6, 0.30))      # la punta entra nel ciuffo davanti
        for k in range(2 if elf else 0):      # l'elfo: due ciocche sottili scendono davanti all'orecchio e incorniciano il viso, fino al petto
            x, z = ((0.232, 0.142), (0.262, 0.104))[k]; S.append(sweep('l', [surf(58, s * 3.0, 0.026), surf(47 - 3 * k, s * (30 + 9 * k), 0.046), surf(22 - 2 * k, s * (57 + 9 * k), 0.046), surf(-8, s * (62 + 10 * k), 0.040), V(s * (x + 0.010), 1.05, z), V(s * x, 0.95, z + 0.008), V(s * (x - 0.012), 0.84, z + 0.012), V(s * (x - 0.020), 0.75 + 0.03 * k, z + 0.008)], lambda t: 0.027 * (0.75 + 0.25 * smooth(t * 3)) * max(0.12, (1 - smooth((t - 0.72) / 0.28)) ** 0.7), None, 1.6, (s * 0.55, 0, 0.85)))
        for k in range(0 if elf else 3):      # davanti: ciuffi corti e pari, poco sotto il mento
            x, z = ((0.206, 0.160), (0.246, 0.128), (0.278, 0.082))[k]; S.append(sweep('l', [surf(4, s * (58 + 11 * k), 0.046), surf(-26, s * (60 + 11 * k), 0.040), V(s * (x + 0.016), 1.04, z), V(s * x, 0.97, z + 0.006), V(s * (x - 0.004), 0.90, z + 0.006)], lambda t: 0.031 * (0.8 + 0.2 * smooth(t * 3)) * str_(t), None, 1.5, (s * 0.55, 0, 0.85)))
    for i in range(9):          # dietro: ciocche dritte, quasi pari in fondo
        lo = 104 + 19 * i; a = math.radians(lo); y1 = 0.50
        S.append(sweep('l', [surf(40, lo, 0.03), surf(-18, lo, 0.056), P_(a, 0.305, 0.250, 0.92, -0.085), P_(a, 0.300, 0.225, 0.74, -0.105), P_(a, 0.292, 0.212, 0.58, -0.125), P_(a, 0.286, 0.205, y1, -0.140)], lambda t: 0.046 * (0.8 + 0.25 * smooth(t * 2)) * str_(t), None, 1.55, out))
    for i in range(7): lo = 122 + 19.3 * i; a = math.radians(lo); S.append(lock([surf(30, lo, 0.02), surf(-30, lo, 0.036), P_(a, 0.262, 0.19, 0.88, -0.08), P_(a, 0.255, 0.165, 0.70, -0.10), P_(a, 0.250, 0.160, 0.52, -0.12)], 0.05, 1.6, 0.3))
    for lo in range(126, 235, 12):      # dalla cima fino in fondo senza scalino, taglio pari
        a = math.radians(lo); S.append(sweep('l', [surf(88, lo, 0.034), surf(66, lo, 0.050), surf(30, lo, 0.054), surf(-4, lo, 0.052), P_(a, 0.322, 0.268, 1.02, -0.070), P_(a, 0.312, 0.245, 0.86, -0.090), P_(a, 0.300, 0.222, 0.68, -0.115), P_(a, 0.292, 0.210, 0.50, -0.138)], lambda t: 0.036 * str_(t), None, 1.6, out))
    finish(S, 0.0052, 2)
elif HAIR == 'corto':       # Gabri (e il comandante, con i lati piu' rasati): corti e aderenti ai lati e dietro, sopra un'onda piena pettinata indietro e verso la sua sinistra
    orlo_ = hl([(0, 47), (32, 44), (50, 34), (62, 20), (71, 0), (78, -2), (86, 9), (100, 11), (112, 0), (128, -16), (150, -26), (180, -29)]); orlo = lambda lo: orlo_(abs((lo + 180) % 360 - 180))      # attaccatura: basetta corta, orecchio scoperto, nuca sfumata
    ras = 0.45 if WHO == 'comandante' else 1.0      # lati e nuca: quanto restano della lunghezza di Gabri
    S = [cap(orlo, 0.012 * ras)]
    tuft = lambda pts, r, w=1.3: sweep('l', pts, lambda t: r * (0.60 + 0.5 * math.sin(math.pi * min(1, 0.10 + t))) * max(0.05, (1 - smooth((t - 0.6) / 0.4)) ** 0.8), None, w, out)
    spess = lambda la: (0.004 + 0.022 * smooth((la + 14) / 46)) * ras      # quanto stanno alti sulla testa: niente sul collo, pieni verso la cima
    for s in (-1, 1):      # lati: corti, con righe sottili all'indietro che si fermano sopra l'orecchio
        for r_ in range(7):
            for k in range(3):
                la = 42 - 6.0 * r_; lo = 60 + 4 * r_ + 34 * k
                if la - 5 < orlo(lo + 24) or lo > 112: continue
                S.append(tuft([surf(la + 2, s * lo, 0.006), surf(la, s * (lo + 15), spess(la)), surf(la - 4, s * (lo + 31), spess(la - 4)), surf(max(la - 9, orlo(lo + 45)), s * (lo + 45), 0.006)], 0.0115, 2.2))
    for k in range(31):      # nuca, strato corto: ciocche fini che si assottigliano fino a sparire sul collo
        lo = 101 + 5.27 * k; q = (k * 7) % 5; fondo = orlo(lo) - 1.5 + 1.3 * q; w = (1.2, -1.0, 0.5, -0.4, 0.9)[q]
        S.append(sweep('l', [surf(34, lo, 0.010), surf(22, lo + w, spess(22) - 0.004), surf(lerp(22, fondo, 0.5), lo - w, spess(lerp(22, fondo, 0.5))), surf(fondo, lo + 0.8, -0.001)], lambda t: 0.0125 * (1 - 0.62 * smooth((t - 0.35) / 0.65)), None, 1.4, out))
    for k in range(19):      # nuca, strato lungo: scende dalla cima e finisce a punte sfalsate a meta' testa
        lo = 100 + 8.9 * k; q = k % 3; w = (1.8, -1.4, 0.4)[q]; fine = (6, 13, -1)[q] + 0.10 * max(0, abs(lo - 180) - 30)
        S.append(sweep('l', [surf(66, lo, 0.012), surf(50, lo + w, 0.030 + 0.003 * q), surf(34, lo - w, 0.033 + 0.003 * q), surf(lerp(34, fine, 0.55), lo + w, 0.029 + 0.002 * q), surf(fine, lo + 2.5, 0.010)], lambda t: 0.0185 * (1 - 0.78 * smooth((t - 0.55) / 0.45)), None, 1.45, out))
    def so(ps, ph, off):      # ps: di lato, ph: dalla fronte (0) alla nuca (180) passando per la cima, cosi' le ciocche scorrono dritte all'indietro
        a, b = math.radians(ps), math.radians(ph); return surf(math.degrees(math.asin(math.cos(a) * math.sin(b))), math.degrees(math.atan2(math.sin(a), math.cos(a) * math.cos(b))), off)
    alto = lambda ps: 0.108 - 0.000036 * (ps - 5) ** 2
    for k in range(14):      # l'onda, strato di sotto: radici affondate nella fronte, piena e liscia
        ps = -40 + 6.1 * k; H = alto(ps) * 0.86; e = (0, 1.8, 0.8)[k % 3]
        S.append(sweep('l', [so(ps, 43 + e, -0.016), so(ps, 50 + e, 0.022), so(ps, 58, H * 0.72), so(ps + 3, 71, H), so(ps + 7, 88, H * 0.96), so(ps + 10, 107, H * 0.78), so(ps + 11, 126, H * 0.48), so(ps + 11, 144, 0.018)], lambda t: 0.0235 * (1 - 0.5 * smooth((t - 0.72) / 0.28)), None, 1.25, out))
    for k in range(12):      # strato di sopra: ciocche piu' fini che ondeggiano verso la sua sinistra e finiscono a lunghezze diverse
        ps = -36 + 6.3 * k; H = alto(ps) + 0.006 * (k % 2); q = k % 3; f = (128, 112, 142)[q]
        S.append(sweep('l', [so(ps - 1, 52 + 2 * q, 0.020), so(ps - 2, 60 + q, H * 0.80), so(ps + 2, 72, H * 1.05), so(ps + 9, 88, H * 1.06), so(ps + 12, (88 + f) / 2, H * 0.90), so(ps + 15 + q, f, 0.030 if q == 2 else H * 0.52)], lambda t: 0.0165 * (0.72 + 0.36 * math.sin(math.pi * min(1, 0.10 + t))) * (1 - 0.72 * smooth((t - 0.70) / 0.30)), None, 1.15, out))
    finish(S, 0.005, 2)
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
elif HAIR == 'trecce':      # Mirtilla: riga sotto il basco, ciuffo morbido sulla fronte, due trecce paffute che nascono dietro le orecchie e si aprono in fuori
    S = [cap(hl([(0, 46), (26, 40), (48, 27), (64, 14), (80, 9), (96, 4), (112, -22), (135, -34), (180, -36)]), 0.030)]; RG = 10.0
    onda = lambda pts, r, w=1.5, n=None, fine=0.0: sweep('l', pts, lambda t: r * (0.72 + 0.34 * math.sin(math.pi * min(1, 0.12 + t))) * lerp(1, fine, smooth((t - 0.55) / 0.45)), None, w, n or out)
    rad_ = lambda s: V(s * 0.196, 1.098, -0.128)      # dove nasce la treccia
    for s in (-1, 1):
        for k in range(9):      # davanti e di lato: passano sopra l'orecchio e vanno a raccogliersi dietro
            la = 49 + 4.4 * k; S.append(onda([surf(la, RG + s * 2, 0.014), surf(la - 1 - 1.2 * k, RG + s * (26 + 6.4 * k), 0.040 + 0.006 * (k % 2)), surf(29 - 0.8 * k, s * (64 + 7.0 * k), 0.040 + 0.007 * (k % 2)), surf(13 - 2.4 * k, s * (95 + 4 * k), 0.040 + 0.007 * (k % 2)), rad_(s)], 0.0255, 1.28, None, 0.70))
        for k in range(6):      # dietro: dalla riga in mezzo alla nuca verso le due trecce
            la = 78 - 19 * k; S.append(onda([surf(la, 180 - s * 1.2, 0.016), surf(la - 7, 180 - s * 17, 0.046), surf(la * 0.66 - 15, 180 - s * 38, 0.048), rad_(s)], 0.036, 1.5, None, 0.66))
    for k, (e, lo1) in enumerate(((25, -45), (19.5, -35), (22.5, -25.5), (17, -16), (20.5, -6.5), (17.5, 2.5), (23, 11))):      # ciuffo: sette ciocche morbide che scendono di lato, con la punta che gira
        h_ = 0.050 + 0.011 * (k % 2); S.append(sweep('l', [surf(67, RG + 4, 0.030), surf(54, RG - 2 - 4.6 * (6 - k), h_ + 0.006), surf(39, lerp(RG, lo1, 0.76), h_ + 0.006), surf(e + 7, lo1 + 1, h_ - 0.008), surf(e, lo1 - 6, 0.026)], lambda t: 0.0250 * (0.62 + 0.52 * math.sin(math.pi * min(1, 0.08 + t))) * max(0.06, (1 - smooth((t - 0.58) / 0.42)) ** 0.8), None, 1.16, out))
    S.append(sweep('l', [surf(60, RG + 6, 0.030), surf(47, 30, 0.058), surf(30, 46, 0.050), surf(12, 54, 0.034), surf(4, 50, 0.030)], lambda t: 0.026 * max(0.06, (1 - smooth((t - 0.5) / 0.5)) ** 0.8), None, 1.4, out))
    for s in (-1, 1): S.append(sweep('l', [surf(30, s * 62, 0.030), surf(13, s * 71, 0.030), surf(-4, s * 72, 0.022), surf(-17, s * 69, 0.026), surf(-23, s * 64, 0.040)], lambda t: 0.0135 * max(0.08, (1 - smooth((t - 0.55) / 0.45)) ** 0.8), None, 1.3, out))      # un ricciolo leggero davanti all'orecchio
    FT = []
    for s in (-1, 1):
        TR = catmull([rad_(s), (s * 0.246, 1.052, -0.122), (s * 0.300, 0.978, -0.092), (s * 0.338, 0.890, -0.050), (s * 0.356, 0.800, -0.010), (s * 0.360, 0.735, 0.012)], 16); L_ = len(TR) - 1
        for c_ in range(3):      # una treccia vera: tre capi che si scavalcano
            P = []
            for i in range(0, L_ + 1, 2):
                t = i / L_; d = (TR[min(L_, i + 1)] - TR[max(0, i - 1)]).normalized(); f_ = V(0, 0, 1); f_ = (f_ - d * f_.dot(d)).normalized(); w_ = d.cross(f_); g = (0.72 + 0.42 * smooth(t * 5)) * (1 - 0.34 * smooth((t - 0.45) / 0.55)); q_ = 2 * math.pi * (t * 2.35 + c_ / 3)
                P.append(TR[i] + w_ * (0.034 * g * math.sin(q_)) + f_ * (0.0185 * g * math.sin(2 * q_)))
            S.append(sweep('l', P, lambda t: 0.0315 * (0.72 + 0.42 * smooth(t * 5)) * (1 - 0.34 * smooth((t - 0.45) / 0.55)), None, 1.0, None, 12, 3))
        FT.append((s, TR[-1], (TR[-1] - TR[-6]).normalized()))
    h = finish(S, 0.0052, 2)
    for s, e, d in FT:      # elastico, fiocco giallo e il ciuffetto in fondo
        pc = fuse('capelli_punta' + ('_L' if s > 0 else '_R'), [sweep('l', [e - d * 0.006, e + d * 0.045 + V(s * (0.012 + 0.010 * k), 0, 0.012 * k), e + d * 0.088 + V(s * (0.030 + 0.014 * k), 0.004, 0.018 * k)], lambda t: 0.0235 * max(0.08, 1 - 0.95 * t ** 1.6), None, 1.15, (0, 0, 1)) for k in (-1, 0, 1)], 0.0045, 2, hairm); paint(pc, lambda x, y, z: mix(hexc(PAL[1]), hexc(PAL[2]), 0.45))
        gi = mat('nastro_giallo', '#ffc62e', 0.45, 0.35); cuff_ = torus('capelli_elastico' + ('_L' if s > 0 else '_R'), e, 0.0265, 0.0265, 0.0120, gi, V(0, 1, 0).rotation_difference(d).to_euler(), 28, 12)
        for v_ in (1, -1):      # il fiocco si vede da davanti e da dietro
            f0 = e + V(0, 0, 0.026 * v_)
            for k in (-1, 1): fuse('capelli_fiocco' + ('_L' if s > 0 else '_R'), [ell('f', f0 + V(k * 0.036, 0.008, 0.006 * v_), (0.034, 0.0225, 0.0125), rot=(0, 0, k * 0.30)), ell('f', f0 + V(k * 0.056, 0.014, 0.006 * v_), (0.0145, 0.0265, 0.0115), rot=(0, 0, k * 0.30))], 0.0045, 2, gi); sweep('capelli_fiocco' + ('_L' if s > 0 else '_R'), [f0 + V(k * 0.006, -0.004, 0.004 * v_), f0 + V(k * 0.022, -0.034, 0.010 * v_), f0 + V(k * 0.030, -0.066, 0.008 * v_)], (0.0070, 0.0125), gi, 1.5, (0, 0, 1), 12, 5)
            ell('capelli_fiocco' + ('_L' if s > 0 else '_R'), f0 + V(0, 0.004, 0.009 * v_), (0.0125, 0.0145, 0.0115), gi, seg=18)
elif HAIR == 'ricci':       # l'Agente Laguna: ciocche a virgola, grosse e morbide come i riccioli delle statue, piene in cima; corti ai lati e sulla nuca
    import random
    q_ = random.Random(11); orlo = hl([(0, 50), (26, 47), (46, 38), (60, 22), (70, 6), (79, -8), (88, -2), (98, 8), (116, -6), (148, -24), (180, -28)])
    cupola = lambda la, lo: 0.018 + 0.040 * smooth((la - 12) / 42) + 0.014 * max(0, math.cos(math.radians(lo))) * smooth((la - 28) / 30); N, M = 96, 30      # la massa dei capelli, sotto le ciocche
    rows = [[surf(lerp(orlo(lo), 89.5, (j / M) ** 0.9), lo, 0.006 + cupola(lerp(orlo(lo), 89.5, (j / M) ** 0.9), lo) * smooth(j / M * 5) if su_ else -0.02) for lo in (-180 + 360 * i / N for i in range(N))] for su_, J in ((1, range(M + 1)), (0, range(M, -1, -1))) for j in J]; S = [mesh('c', *grid(rows + [rows[0]]))]
    def ciocca(la, lo, f0, mano, ro, rt, su=0.018, giri=1.05):      # una virgola: parte larga, gira su se stessa e si chiude nel centro
        h = cupola(la, lo) + 0.004; P0 = surf(la, lo, h); n_ = out(P0).normalized(); e2 = (surf(la - 2, lo, h) - P0).normalized(); e1 = n_.cross(e2).normalized(); f = lambda t: f0 + mano * 2 * math.pi * giri * t; ro_ = lambda t: ro * (1 - 0.82 * t ** 1.3)
        return sweep('l', [P0 + (e1 * math.cos(f(t)) + e2 * math.sin(f(t))) * ro_(t) + n_ * (su * smooth(t * 1.1) - 1.7 * ro_(t) ** 2 - 0.012 * (1 - smooth(t * 2.6))) for t in (i / 12 for i in range(13))], lambda t: rt * (0.50 + 0.52 * smooth(t * 2.8)) * (1 - 0.42 * smooth((t - 0.60) / 0.40)), None, 1.0, None, 14, 3)
    for lo in range(54, 307, 9):      # i lati e la nuca: corti, pettinati in giu'
        b_ = orlo((lo + 180) % 360 - 180); S.append(sweep('l', [surf(36, lo, 0.034), surf(lerp(36, b_, 0.45), lo + 2, 0.026), surf(lerp(36, b_, 0.80), lo + 4, 0.015), surf(b_ + 1.0, lo + 5, 0.003)], lambda t: 0.0180 * (1 - 0.40 * t), None, 1.45, out))
    NR = 186; oro = math.degrees(math.pi * (3 - math.sqrt(5)))
    for k in range(NR):
        la = math.degrees(math.asin(1 - 2 * (k + 0.5) / NR)) + q_.uniform(-1.5, 1.5); lo = (k * oro) % 360 - 180
        if la < 19 + 6 * smooth((abs(lo) - 110) / 50) or la < orlo(lo) + 6: continue
        S.append(ciocca(la, lo, q_.uniform(0, 2 * math.pi), 1 if k % 2 else -1, q_.uniform(0.035, 0.041), q_.uniform(0.0230, 0.0265), q_.uniform(0.012, 0.028), q_.uniform(0.95, 1.2)))
    for lo, la, f0, m_ in ((-42, 42, 2.6, -1), (-25, 47, 3.3, 1), (-7, 48, 2.9, -1), (11, 49, 3.4, 1), (29, 47, 0.2, -1), (46, 39, 0.1, -1), (-55, 31, 3.0, 1), (58, 29, 0.3, -1)): S.append(ciocca(la, lo, f0, m_, 0.039, 0.0255, 0.020, 1.12))      # i ricci sulla fronte
    h = finish(S, 0.0048, 2); a, b, c3 = (hexc(k) for k in PAL); h.data.color_attributes.remove(h.data.color_attributes[0])
    def tinta_(x, y, z): d = (V(x, y, z) - C).normalized(); q = (T.find_nearest(G((x, y, z)))[3] or 0) - cupola(math.degrees(math.asin(max(-1, min(1, d.y)))), math.degrees(math.atan2(d.x, d.z))); return mix(mix(a, b, smooth((q + 0.014) / 0.028)), c3, 0.60 * smooth((q - 0.016) / 0.026))      # solchi scuri, ciocche chiare
    paint(h, tinta_)
elif HAIR == 'treccia':     # la guerriera: riga di lato, capelli tirati dietro e una grossa treccia che gira sulla spalla sinistra e scende sul petto
    S = [cap(hl([(0, 49), (28, 42), (52, 25), (70, 4), (92, -18), (125, -34), (180, -40)]), 0.036)]; RG = 13.0
    for s in (-1, 1):
        for k in range(7):      # dalla riga alla nuca, tesi, uno sotto l'altro
            la = 50 + 6.2 * k; S.append(sweep('l', [surf(la, RG + s * 1.5, 0.018), surf(min(86, la + 3) - 2.0 * k, RG + s * (24 + 7 * k), 0.050), surf(30 - 4.5 * k, s * (68 + 10 * k), 0.052), surf(-4 - 3.2 * k, s * (104 + 8.5 * k), 0.052), surf(-33, s * (146 + 4 * k), 0.040)], lambda t: 0.040 * (0.75 + 0.35 * math.sin(math.pi * min(1, 0.15 + t))) * (1 - 0.35 * t), None, 1.55, out))
    for lo in range(122, 239, 13): S.append(sweep('l', [surf(88, lo, 0.030), surf(62, lo, 0.052), surf(22, lo, 0.056), surf(-14, 180 + (lo - 180) * 0.8, 0.052), surf(-36, 180 + (lo - 180) * 0.45, 0.042)], lambda t: 0.036 * (1 - 0.25 * t), None, 1.6, out))
    for k in range(4):          # la frangia passa sulla fronte e si infila dietro la tempia destra
        S.append(lock([surf(56 + 5 * k, RG + 2, 0.020), surf(50 + 5 * k, -2 - 2 * k, 0.062 + 0.006 * k), surf(35 + 6 * k, -26 - 4 * k, 0.060 + 0.004 * k), surf(17 + 7 * k, -52 - 3 * k, 0.046), surf(4 + 6 * k, -78 - 3 * k, 0.040)], 0.034, 1.5, 0.12))
    S.append(lock([surf(54, RG + 3, 0.020), surf(43, 34, 0.056), surf(18, 55, 0.045), surf(-12, 62, 0.036), surf(-34, 60, 0.040)], 0.024, 1.4, 0.05))
    TR = catmull([(0.0, 1.035, -0.225), (0.10, 1.000, -0.225), (0.205, 0.965, -0.140), (0.240, 0.930, -0.010), (0.222, 0.880, 0.105), (0.196, 0.800, 0.160), (0.184, 0.700, 0.176), (0.180, 0.610, 0.178)], 12); NT = 15
    S.append(ell('b', (0.0, 1.050, -0.215), (0.070, 0.055, 0.052)))
    for i in range(NT):         # la treccia: ciocche a V, una a destra e una a sinistra, sempre piu' piccole
        f = i / (NT - 1) * (len(TR) - 2); j = int(f); p = TR[j].lerp(TR[j + 1], f - j); d = (TR[j + 1] - TR[max(0, j - 1)]).normalized(); fuori = V(p.x, 0, p.z + 0.02).normalized(); lato = d.cross(fuori).normalized(); g = 1.06 - 0.40 * i / NT; k = 1 if i % 2 else -1
        S.append(sweep('l', [p - d * 0.040 * g + lato * 0.034 * g * k, p - d * 0.004 + lato * 0.021 * g * k + fuori * 0.016 * g, p + d * 0.034 * g - lato * 0.012 * g * k + fuori * 0.004], lambda t: 0.0285 * g * math.sin(math.pi * (0.16 + 0.70 * t)) ** 0.7, None, 1.25, fuori))
    finish(S, 0.0052, 2)
    e = TR[-1]; torus('nastro_treccia', e + V(0, -0.010, 0), 0.026, 0.026, 0.0105, mat('nastro_rosso', '#d81e36', 0.35, 0.6))
    pc = fuse('capelli_punta', [sweep('l', [e + V(0, -0.010, 0), e + V(0.006 * k, -0.055, 0.004), e + V(0.016 * k, -0.100, 0.0)], lambda t: 0.017 * (1 - 0.8 * t), None, 1.3, (0, 0, 1)) for k in (-1, 0, 1)], 0.0045, 2, hairm); paint(pc, lambda x, y, z: hexc(PAL[1]))
elif HAIR == 'velo':        # la monaca: sotto il cappuccio si vedono la riga in mezzo e due ciocche lunghe che scendono sul petto
    S = [cap(hl([(0, 50), (24, 43), (48, 24), (66, -8), (92, -30), (180, -36)]), 0.028)]
    for s in (-1, 1):
        for k, (pl, lo) in enumerate(((54, 54), (64, 68), (75, 84), (85, 104))):
            S.append(lock([surf(pl, s * 2.0, 0.016), surf(52 - 3 * k, s * (23 + 12 * k), 0.042), surf(15, s * lo, 0.046), surf(-24, s * (lo + 3), 0.040)], 0.040, 1.6, 0.35))
        for k in range(3):
            x, z = ((0.196, 0.168), (0.226, 0.146), (0.250, 0.112))[k]; S.append(sweep('l', [surf(6, s * (54 + 10 * k), 0.036), surf(-24, s * (57 + 10 * k), 0.036), V(s * (x + 0.006), 1.02, z), V(s * (x - 0.012), 0.92, z + 0.014), V(s * (x - 0.026), 0.82, z + 0.020), V(s * (x - 0.030), 0.735 + 0.025 * k, z + 0.012)], lambda t: 0.028 * (0.8 + 0.2 * smooth(t * 3)) * max(0.10, (1 - smooth((t - 0.70) / 0.30)) ** 0.8), None, 1.5, (s * 0.45, 0, 0.9)))
    finish(S, 0.0052, 2)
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
    sweep('cerchietto', [surf(la, s * lo, off) for s, giro in ((1, 1), (-1, -1)) for la, lo, off in ((12, 88, 0.030), (24, 87, 0.078), (40, 84, 0.091), (60, 79, 0.091), (82, 60, 0.090))[::giro]], 0.013, yellow, 1.7, out)
    top = surf(86, 0, 0.07); fm = mat('cresta', '#ffffff', 0.28, 0.8, vc=True); ya, yb = hexc('#ffd21a'), hexc('#ff8a14')
    for i in range(5):
        d = (i - 2); f = abs(d) / 2; H = 0.23 - 0.07 * f
        o = sweep('piuma_cresta', [top + V(d * 0.02, -0.02, 0.03), top + V(d * 0.034, H * 0.55, 0.055), top + V(d * 0.05, H, 0.0), top + V(d * 0.06, H * 1.08, -0.085)], lambda t: 0.004 + 0.021 * math.sin(math.pi * (0.16 + 0.8 * t)) ** 0.9, fm, 1.0, (0, 0.3, 1))
        paint(o, lambda x, y, z: mix(ya, yb, smooth((y - top.y - 0.10) / 0.13)))
if WHO in ('lei', 'piratessa'):
    for s in (-1, 1): torus('orecchino', surf(-32, s * 63, 0.03) + V(0, -0.02, 0), 0.028, 0.028, 0.0065, gold, (math.pi / 2, 0.6 * s, 0), k=10)
