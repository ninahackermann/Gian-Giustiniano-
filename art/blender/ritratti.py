# I visi veri, in versione cartone (eseguito dentro personaggi.py: usa surf, sweep, patch, paint...).
# Stessa grammatica per tutti (occhio, sopracciglio, labbra), misure diverse per ognuno: stanno in volti.py.
P_ = VO; EA, EB, EL, EO = P_['EA'], P_['EB'], P_['EL'], P_['EO']; BE = P_.get('bello', 0)      # bello: giovani dal viso fine (occhi grandi, riga scura che finisce in una codina corta, nasino, niente pieghe accanto alla bocca)
I0, I1, I2 = (hexc(h) for h in P_['I'])
wet = mat('iride', '#ffffff', 0.12, 1.0, vc=True); eyew = mat('occhio_bianco', '#fbf7f4', 0.12, 1.0); glint = mat('riflesso', '#ffffff', 0.2, 0, emit=1.0)
lash = mat('ciglia', P_['lash'], 0.35, 0.6); lid = mat('palpebra', P_['lid'], 0.45, 0.2); browm = mat('sopracciglia', P_['brow'], 0.5, 0.2)

def rim(ph, k=1.0):
    """contorno della mandorla: (dx verso l'esterno, dy)"""
    c, q = math.cos(math.radians(ph)), math.sin(math.radians(ph))
    return EA * k * c, EB * k * math.copysign(abs(q) ** 1.12, q) * (1.0 if q >= 0 else P_['low']) + P_['tilt'] * c * abs(c)
def clip(dx, dy, k=0.99):
    x = max(-0.985, min(0.985, dx / EA)); q = math.sqrt(1 - x * x) ** 1.12; b = P_['tilt'] * x * abs(x); return dx, max(b - EB * P_['low'] * q * k, min(b + EB * q * k, dy))
for s in (() if P_.get('cieco') else (-1, 1)):
    n = '_L' if s > 0 else '_R'; lo0 = s * EO
    lift = lambda dx, dy, e: e + 0.0105 * math.sqrt(max(0, 1 - (dy / EB) ** 2 * 0.9 - (dx / EA) ** 2))
    at = lambda dx, dy, e: surf(EL + dy, lo0 + s * dx, lift(dx, dy, e))
    def disc(name, cx, cy, a, b, e, m, col=None, cl=True, nr=14, na=56):
        def fin(t):      # fin dove si puo' andare in quella direzione restando dentro l'occhio: il disco si accorcia, i punti non si ammassano sul bordo
            p = lambda k: (cx + a * k * math.cos(t), cy + b * k * math.sin(t)); ok = lambda k: abs(clip(*p(k))[1] - p(k)[1]) < 1e-9
            if not cl or ok(1): return 1
            lo_, hi_ = 0.0, 1.0
            for _ in range(24): m_ = (lo_ + hi_) / 2; lo_, hi_ = (m_, hi_) if ok(m_) else (lo_, m_)
            return lo_
        an = [2 * math.pi * j / na for j in range(na)]; fi = [fin(t) for t in an]
        rows = [[at(cx + a * r * q * math.cos(t), cy + b * r * q * math.sin(t), e) for t, q in zip(an, fi)] for r in (max(1e-3, i / nr) for i in range(nr + 1))]
        o = mesh(name, *grid(rows), m)
        if col:
            ctr = at(cx, cy, e); ex = (surf(EL + cy + b, lo0 + s * cx) - surf(EL + cy, lo0 + s * cx)).length; paint(o, lambda x, y, z: col((V(x, y, z) - ctr).length / ex, (y - ctr.y) / ex))
        return o
    mesh('occhio' + n, *grid([[at(*(lambda p: (p[0] * r, p[1] * r))(rim(360 * j / 64)), 0.0004) for j in range(64)] for r in (max(1e-3, i / 14) for i in range(15))]), eyew)
    ir, ix, iy = P_['iris'], P_['ix'], P_['iy']
    disc('iride' + n, ix, iy, ir, ir * 1.04, 0.0030, wet, lambda r, h: mix(mix(I2, I1, (h + 0.75) / 0.9), I0, max(smooth((r - 0.76) / 0.2), smooth((h - 0.15) / 0.8) * 0.7)))
    disc('pupilla' + n, ix, iy, ir * 0.5, ir * 0.52, 0.0044, dark)
    gx = -s * ir * 0.34
    if P_.get('stella'):      # al posto della luce tonda, una stellina a quattro punte
        ro = lambda t: (abs(math.cos(t)) ** 0.62 + abs(math.sin(t)) ** 0.62) ** (-1 / 0.62); mesh('riflesso_a' + n, *grid([[at(ix + gx + ir * 0.44 * q * ro(t) * math.cos(t), iy + ir * 0.35 + ir * 0.48 * q * ro(t) * math.sin(t), 0.0062) for t in (2 * math.pi * j / 64 for j in range(64))] for q in (max(1e-3, i / 7) for i in range(8))]), glint)
    else: disc('riflesso_a' + n, ix + gx, iy + ir * 0.36, ir * 0.25, ir * 0.27, 0.0060, glint, cl=False)
    disc('riflesso_b' + n, ix - gx, iy - ir * 0.42, ir * 0.12, ir * 0.13, 0.0060, glint, cl=False)
    def edge(ph, k=1.0, off=0.004): dx, dy = rim(ph, k); return surf(EL + dy, lo0 + s * dx, off)
    fold = lambda ph, up, off: (lambda q: surf(EL + q[1] + up * math.sin(math.radians(ph)), lo0 + s * q[0] * 1.04, off))(rim(ph))
    if BE:
        cx_, cy_ = P_['coda']; sweep('ciglia_piega' + n, [fold(a, 3.5, 0.0005) for a in range(24, 160, 15)], lambda t: 0.0005 + 0.0017 * math.sin(math.pi * t), lid)
        sweep('ciglia' + n, [surf(EL + rim(0)[1] + cy_, lo0 + s * (EA + cx_), 0.004), surf(EL + rim(0)[1] + 0.42 * cy_, lo0 + s * (EA + 0.40 * cx_), 0.005), edge(9, 1.015, 0.0058)] + [edge(a, 1.0, 0.005) for a in range(23, 179, 13)], lambda t: 0.0008 + P_.get('riga', 0.0064) * max(0, math.sin(math.pi * min(1, t * 0.82 + 0.06))) ** 0.85, lash)
        for a, l in ((25, 1.20), (42, 1.16)): sweep('ciglio' + n, [edge(a, 0.98), edge(a - 3, 1.07, 0.010), edge(a - 7, l, 0.016)], lambda t: 0.0038 * (1 - t) ** 0.8 + 0.0006, lash)
        sweep('ciglia_sotto' + n, [edge(a, 1.0, 0.002) for a in range(-118, -3, 16)], lambda t: 0.0005 + 0.0020 * t, lash)
        th = lambda t: 0.0011 + P_['bt'] * max(0, math.sin(math.pi * (0.24 + 0.72 * t))) ** 0.8
    elif ME:      # palpebra che scende sull'esterno, ciglia chiare, occhiaia sorridente
        sweep('palpebra' + n, [fold(a, 1.9, 0.0008) for a in range(4, 176, 16)], lambda t: 0.0010 + 0.0052 * math.sin(math.pi * t) ** 0.7, mat('pelle_palpebra', P_['palp'], 0.42, 0.3), 1.5, out)
        sweep('ciglia' + n, [edge(a, 1.0, 0.0045) for a in range(2, 180, 13)], lambda t: 0.0012 + 0.0040 * math.sin(math.pi * min(1, 0.12 + t * 0.85)), lash)
        sweep('ciglia_sotto' + n, [edge(a, 1.0, 0.002) for a in range(-160, -10, 20)], lambda t: 0.0006 + 0.0012 * math.sin(math.pi * t), lid)
        if P_['occhiaia']: sweep('ciglia_piega' + n, [surf(EL - EB * 0.66 - 3.0 - 0.6 * u * u * -2, lo0 + s * 9.0 * u, 0.0002) for u in (-0.7, -0.2, 0.3, 0.8, 1.05)], lambda t: 0.0004 + 0.0014 * math.sin(math.pi * t), lid)
        th = lambda t: 0.0014 + P_['bt'] * max(0, math.sin(math.pi * (0.30 + 0.66 * t))) ** 0.8
    else:       # riga di trucco con la codina in su, ciglia folte, sopracciglia scure e ben disegnate
        sweep('ciglia_piega' + n, [fold(a, 3.6, 0.0005) for a in range(20, 164, 16)], lambda t: 0.0006 + 0.0022 * math.sin(math.pi * t), lid)
        sweep('ciglia' + n, [surf(EL + rim(0)[1] + P_['coda'][1], lo0 + s * (EA + P_['coda'][0]), 0.004), surf(EL + rim(0)[1] + 0.39 * P_['coda'][1], lo0 + s * (EA + 0.344 * P_['coda'][0]), 0.005), edge(8, 1.02, 0.006)] + [edge(a, 1.0, 0.005) for a in range(22, 180, 13)], lambda t: 0.0008 + 0.0074 * P_['folte'] ** 0.5 * max(0, math.sin(math.pi * min(1, t * 0.84 + 0.05))) ** 0.8, lash)
        for a, l in ((26, 1.34), (42, 1.30), (58, 1.25)): sweep('ciglio' + n, [edge(a, 0.98), edge(a - 3, 1 + 0.13 * P_['folte'], 0.012), edge(a - 7, 1 + (l - 1) * P_['folte'], 0.022)], lambda t: 0.0050 * P_['folte'] * (1 - t) ** 0.8 + 0.0007, lash)
        sweep('ciglia_sotto' + n, [edge(a, 1.0, 0.002) for a in range(-150, -2, 18)], lambda t: 0.0006 + 0.0026 * t, lash)
        th = lambda t: 0.0012 + P_['bt'] * max(0, math.sin(math.pi * (0.30 + 0.68 * t))) ** 0.75
    sweep('sopracciglio' + n, [surf(la + (0.5 if ME and s < 0 else 0), s * lo, 0.003) for la, lo in P_['B']], th, browm, P_['bw'], out)

# ---------- labbra: due superfici morbide sopra e sotto la linea della bocca; un angolo sale un po' di piu' ----------
W, YB, APE = P_['W'], P_['YB'], P_['aperta']
line = lambda u: YB + P_['sor'] * abs(u) ** 1.9 + P_['sto'] * u      # sorriso chiuso (sto: un angolo sale di piu')
ends = lambda u: max(0.0, 1 - abs(u) ** 2.2) ** 0.75
up = lambda u: ((P_['su'] - 0.60 * math.exp(-(u / 0.10) ** 2) + 0.30 * math.exp(-((abs(u) - 0.22) / 0.16) ** 2)) * ends(u) if ME else (P_['su'] - 0.9 * math.exp(-(u / 0.13) ** 2) + 0.35 * math.exp(-((abs(u) - 0.26) / 0.2) ** 2)) * ends(u))
gap = lambda u: APE * max(0.0, 1 - abs(u) ** 2.6) ** 0.9      # quanto si apre la bocca
dn = lambda u: P_['giu'] * max(0.0, 1 - abs(u) ** 2.4) ** 0.85
def lip(name, f, sg, bul, m, N=40, M=8):
    return mesh(name, *grid([[surf(line(u) - (gap(u) if sg < 0 else 0) + sg * f(u) * j / M, W * u, 0.0008 + bul * math.sin(math.pi * min(1, 0.1 + 0.86 * j / M)) ** 0.8 * ends(u)) for u in (0.995 * (2 * i / N - 1) for i in range(N + 1))] for j in range(M + 1)], False), m)
lipm = mat('labbra', P_['col'], *P_['luc'])
lip('labbro_sup', up, 1, (0.0042 if ME else 0.0078) * P_['spesse'], lipm); lip('labbro_inf', dn, -1, (0.0052 if ME else 0.0105) * P_['spesse'], lipm)
if APE:      # sorriso appena aperto: i denti di sopra e, sotto, l'interno della bocca
    foglio = lambda name, a, b, off, m, k_: mesh(name, *grid([[surf(line(u) + 0.3 - (gap(u) + 0.6) * lerp(a, b, j / 5), W * u, off) for u in (k_ * (2 * i / 28 - 1) for i in range(29))] for j in range(6)], False), m)
    foglio('bocca', 0, 1, 0.0010, mat('bocca_dentro', '#5a1220', 0.4, 0.4), 0.97); foglio('denti', 0.0, 0.78, 0.0022, white, 0.86)
if P_['canino']: q_ = lambda u, d: surf(line(u) - d, W * u, 0.0066); sweep('denti', [q_(0.52, -0.3), q_(0.515, 1.1), q_(0.51, 2.3)], lambda t: 0.0052 * (1 - t) ** 0.8 + 0.0004, white)
sweep('bocca', [surf(line(u), W * 1.03 * u, 0.0022 if ME else 0.0034) for u in (-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1)], lambda t: 0.0010 + 0.0017 * math.sin(math.pi * t) ** 0.6, mat('bocca', P_['dentro'], 0.4, 0.4))
for s in (() if BE else (-1, 1)): sweep('bocca_piega', [surf(line(s) + d, s * (W + e), 0.0006) for d, e in ((2.2, 0.7), (0.6, 1.8), (-1.6, 1.6))], lambda t: 0.0005 + 0.0016 * math.sin(math.pi * t), lid)
if ME:      # narici: due ombre piccole sotto la punta del naso
    for s in (-1, 1):
        o = patch('narice', math.degrees(P_['nla']) - 4.04, s * (4.6 + 57 * (P_['nw'] - 0.098)), 1.5 if BE else 1.9, 0.75 if BE else 1.0, 0.0030, mat('narice', '#%02x%02x%02x' % tuple(int(c * 0.80 + k) for c, k in zip((int(SK[1:3], 16), int(SK[3:5], 16), int(SK[5:7], 16)), (4, -14, -16))) if BE else '#b0705a', 0.45, 0.2), 0, None, 3, 16); fuori = G(surf(math.degrees(P_['nla']) - 4.04, s * 4.6)) - G(C)
        if sum(p.normal.dot(fuori) for p in o.data.polygons) < 0: o.data.flip_normals()      # sotto il naso la pelle rientra: il verso va controllato
# ---------- segni particolari: lentiggini e neo ----------
if P_['lent']:
    import random
    q_ = random.Random(len(WHO) * 7 + 3); L_ = [patch('lentiggini', -14.5 + q_.uniform(-3.4, 2.6) - 0.05 * lo, s * (lo + q_.uniform(-1.6, 1.6)), r, r, 0.0007, mat('lentiggini', '#b9744c', 0.5, 0.2), 0, None, 2, 9) for s in (-1, 1) for lo, r in ((13, .55), (17, .75), (20.5, .5), (24, .8), (28, .6), (32, .7), (36, .5))]
    L_ += [patch('lentiggini', -11.5, q_.uniform(-3, 3), .55, .55, 0.0007, mat('lentiggini', '#b9744c', 0.5, 0.2), 0, None, 2, 9)]; bpy.ops.object.select_all(action='DESELECT')
    for o in L_: o.select_set(True)
    bpy.context.view_layer.objects.active = L_[0]; bpy.ops.object.join()
if P_['neo']: patch('neo', *P_['neo'], .85, .85, 0.0012, mat('neo', '#3a1c14', 0.4, 0.4), 0.0008, None, 3, 14)
# ---------- occhi chiusi e occhi che ridono: linee sul viso, le disegna il gioco (Model.face in game/personaggi.js) ----------
AR = []
for s in (() if P_.get('cieco') else (-1, 1)):
    for k in (0, 1):
        u_ = [i / 4 - 1 for i in range(9)]; inc = lambda u: P_['tilt'] * 0.55 * (u * s) * abs(u); pt = lambda la, lo, off: [round(v, 4) for v in surf(la, lo, off) - C]
        if ME: AR.append([k, 0.0045] + [pt(EL + (3.8 - 6.5 * u * u if k else -3.8 + 3.2 * u * u) + inc(u), s * EO + u * 11, 0.006) for u in u_]); continue
        AR.append([k, 0.0072] + [pt(EL + (6 - 11 * u * u if k else -6 + 6 * u * u) * EB / 9.4 + inc(u), s * (EO + 0.5) + u * 13.5, 0.008) for u in u_])
        for e in (0, 1):
            la, l0 = EL + (-4 if k else -1) + e * 0.5 + P_['tilt'] * 0.5, s * (EO + 13.5 - e * 5); AR.append([k, 0.0040, pt(la - (-e * 6 if k else e * 3), l0, 0.008), pt(la + (2 + e * 5 if k else -3 - e * 3), l0 + s * 3, 0.016), pt(la + (5 + e * 5 if k else -4 - e * 5), l0 + s * 6, 0.024)])
import json; head['archi'] = json.dumps(AR)
