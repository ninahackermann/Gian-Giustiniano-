# I due viaggiatori veri, in versione cartone: visi di Gabri e di Lei (eseguito dentro personaggi.py: usa surf, sweep, patch, paint...).
# Stessa grammatica per tutti e due (occhio, sopracciglio, labbra), misure diverse.
P_ = dict(EA=10.6, EB=4.7, low=0.50, tilt=-1.7, iris=5.3, iy=0.35, ix=-0.2, I=('#1d2726', '#566b62', '#9aaf9f'), lash='#6a4630', lid='#c97a62', brow='#a27a4c') if ME else \
     dict(EA=13.4, EB=7.0, low=0.60, tilt=3.6, iris=7.2, iy=0.25, ix=-0.4, I=('#120805', '#45240f', '#8f5a30'), lash='#0c080e', lid='#a4624d', brow='#120c0c')
EA, EB, EL, EO = P_['EA'], P_['EB'], (1.2 if ME else -3.0), (23.5 if ME else 24.5)
I0, I1, I2 = (hexc(h) for h in P_['I'])
wet = mat('iride', '#ffffff', 0.12, 1.0, vc=True); eyew = mat('occhio_bianco', '#fbf7f4', 0.12, 1.0); glint = mat('riflesso', '#ffffff', 0.2, 0, emit=1.0)
lash = mat('ciglia', P_['lash'], 0.35, 0.6); lid = mat('palpebra', P_['lid'], 0.45, 0.2); browm = mat('sopracciglia', P_['brow'], 0.5, 0.2)

def rim(ph, k=1.0):
    """contorno della mandorla: (dx verso l'esterno, dy)"""
    c, q = math.cos(math.radians(ph)), math.sin(math.radians(ph))
    return EA * k * c, EB * k * math.copysign(abs(q) ** 1.12, q) * (1.0 if q >= 0 else P_['low']) + P_['tilt'] * c * abs(c)
def clip(dx, dy, k=0.99):
    x = max(-0.985, min(0.985, dx / EA)); q = math.sqrt(1 - x * x) ** 1.12; b = P_['tilt'] * x * abs(x); return dx, max(b - EB * P_['low'] * q * k, min(b + EB * q * k, dy))
for s in (-1, 1):
    n = '_L' if s > 0 else '_R'; lo0 = s * EO
    lift = lambda dx, dy, e: e + 0.0105 * math.sqrt(max(0, 1 - (dy / EB) ** 2 * 0.9 - (dx / EA) ** 2))
    at = lambda dx, dy, e: surf(EL + dy, lo0 + s * dx, lift(dx, dy, e))
    def disc(name, cx, cy, a, b, e, m, col=None, cl=True, nr=14, na=56):
        rows = []
        for i in range(nr + 1):
            r = max(1e-3, i / nr); rows.append([at(*(clip(cx + a * r * math.cos(t), cy + b * r * math.sin(t)) if cl else (cx + a * r * math.cos(t), cy + b * r * math.sin(t))), e) for t in (2 * math.pi * j / na for j in range(na))])
        o = mesh(name, *grid(rows), m)
        if col:
            ctr = at(cx, cy, e); ex = (surf(EL + cy + b, lo0 + s * cx) - surf(EL + cy, lo0 + s * cx)).length; paint(o, lambda x, y, z: col((V(x, y, z) - ctr).length / ex, (y - ctr.y) / ex))
        return o
    mesh('occhio' + n, *grid([[at(*(lambda p: (p[0] * r, p[1] * r))(rim(360 * j / 64)), 0.0004) for j in range(64)] for r in (max(1e-3, i / 14) for i in range(15))]), eyew)
    ir, ix, iy = P_['iris'], P_['ix'], P_['iy']
    disc('iride' + n, ix, iy, ir, ir * 1.04, 0.0018, wet, lambda r, h: mix(mix(I2, I1, (h + 0.75) / 0.9), I0, max(smooth((r - 0.76) / 0.2), smooth((h - 0.15) / 0.8) * 0.7)))
    disc('pupilla' + n, ix, iy, ir * 0.5, ir * 0.52, 0.003, dark)
    gx = -s * ir * 0.34; disc('riflesso_a' + n, ix + gx, iy + ir * 0.36, ir * 0.25, ir * 0.27, 0.0044, glint, cl=False); disc('riflesso_b' + n, ix - gx, iy - ir * 0.42, ir * 0.12, ir * 0.13, 0.0044, glint, cl=False)
    def edge(ph, k=1.0, off=0.004): dx, dy = rim(ph, k); return surf(EL + dy, lo0 + s * dx, off)
    fold = lambda ph, up, off: (lambda q: surf(EL + q[1] + up * math.sin(math.radians(ph)), lo0 + s * q[0] * 1.04, off))(rim(ph))
    if ME:      # palpebra che scende sull'esterno, ciglia chiare, occhiaia sorridente
        sweep('palpebra' + n, [fold(a, 2.5, 0.0008) for a in range(4, 176, 16)], lambda t: 0.0010 + 0.0074 * math.sin(math.pi * t) ** 0.7, mat('pelle_palpebra', '#f3b096', 0.42, 0.3), 1.5, out)
        sweep('ciglia' + n, [edge(a, 1.0, 0.0045) for a in range(2, 180, 13)], lambda t: 0.0012 + 0.0040 * math.sin(math.pi * min(1, 0.12 + t * 0.85)), lash)
        sweep('ciglia_sotto' + n, [edge(a, 1.0, 0.002) for a in range(-160, -10, 20)], lambda t: 0.0006 + 0.0012 * math.sin(math.pi * t), lid)
        sweep('ciglia_piega' + n, [surf(EL - EB * 0.66 - 3.0 - 0.6 * u * u * -2, lo0 + s * 9.0 * u, 0.0002) for u in (-0.7, -0.2, 0.3, 0.8, 1.05)], lambda t: 0.0004 + 0.0014 * math.sin(math.pi * t), lid)
        B = ((9.4, 8.0), (11.0, 14.5), (12.4, 23), (12.3, 31), (8.8, 41)); th = lambda t: 0.0014 + 0.0050 * max(0, math.sin(math.pi * (0.26 + 0.70 * t))) ** 0.8; w = 2.0
    else:       # riga di trucco con la codina in su, ciglia folte, sopracciglia scure e ben disegnate
        band = lambda ph, q: (lambda p, z: surf(EL + p[1] + 4.6 * q * z ** 0.8, lo0 + s * p[0] * (1 + 0.03 * q), 0.0010 + 0.0040 * z * math.sin(math.pi * min(1, 0.12 + q * 0.8))))(rim(ph), math.sin(math.radians(ph)))      # la palpebra truccata, un po' abbassata
        mesh('palpebra' + n, *grid([[band(ph, j / 6) for ph in range(6, 176, 7)] for j in range(7)], False), mat('palpebra_trucco', '#c4806a', 0.34, 0.5))
        sweep('ciglia_piega' + n, [fold(a, 4.8, 0.0006) for a in range(16, 168, 15)], lambda t: 0.0006 + 0.0020 * math.sin(math.pi * t), lid)
        sweep('ciglia' + n, [surf(EL + rim(0)[1] + 3.8, lo0 + s * (EA + 7.6), 0.004), surf(EL + rim(0)[1] + 1.6, lo0 + s * (EA + 2.8), 0.005), edge(8, 1.02, 0.006)] + [edge(a, 1.0, 0.005) for a in range(22, 180, 13)], lambda t: 0.0008 + 0.0082 * max(0, math.sin(math.pi * min(1, t * 0.84 + 0.05))) ** 0.8, lash)
        for a, l in ((24, 1.26), (40, 1.24), (56, 1.21)): sweep('ciglio' + n, [edge(a, 0.98), edge(a - 3, 1.13, 0.012), edge(a - 7, l, 0.022)], lambda t: 0.0050 * (1 - t) ** 0.8 + 0.0007, lash)
        sweep('ciglia_sotto' + n, [edge(a, 1.0, 0.002) for a in range(-150, -2, 18)], lambda t: 0.0006 + 0.0026 * t, lash)
        B = ((9.6, 7.6), (11.4, 13.5), (14.0, 23), (14.2, 31), (9.8, 43.5)); th = lambda t: 0.0012 + 0.0078 * min(1, 0.62 + 3.0 * t) * max(0, 1 - smooth((t - 0.46) / 0.54)) ** 0.85; w = 1.8
    sweep('sopracciglio' + n, [surf(la + (0.5 if ME and s < 0 else 0), s * lo, 0.003) for la, lo in B], th, browm, w, out)

# ---------- labbra: due superfici morbide sopra e sotto la linea della bocca; un angolo sale un po' di piu' ----------
W = 19.5 if ME else 15.2; YB = -33.2 if ME else -30.8
line = lambda u: YB + (4.6 if ME else 4.3) * abs(u) ** 1.9 + (0.8 if ME else 1.0) * u      # sorriso chiuso
ends = lambda u: max(0.0, 1 - abs(u) ** 2.2) ** 0.75
up = lambda u: (1.5 * ends(u) if ME else (3.7 - 0.9 * math.exp(-(u / 0.13) ** 2) + 0.35 * math.exp(-((abs(u) - 0.26) / 0.2) ** 2)) * ends(u))
dn = lambda u: (3.0 if ME else 5.2) * max(0.0, 1 - abs(u) ** 2.4) ** 0.85
def lip(name, f, sg, bul, m, N=40, M=8):
    return mesh(name, *grid([[surf(line(u) + sg * f(u) * j / M, W * u, 0.0008 + bul * math.sin(math.pi * min(1, 0.1 + 0.86 * j / M)) ** 0.8 * ends(u)) for u in (0.995 * (2 * i / N - 1) for i in range(N + 1))] for j in range(M + 1)], False), m)
lipm = mat('labbra', '#d2807a' if ME else '#cc4c62', 0.36 if ME else 0.2, 0.5 if ME else 0.9)
lip('labbro_sup', up, 1, 0.0042 if ME else 0.0078, lipm); lip('labbro_inf', dn, -1, 0.0052 if ME else 0.0105, lipm)
sweep('bocca', [surf(line(u), W * 1.03 * u, 0.0022 if ME else 0.0034) for u in (-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1)], lambda t: 0.0010 + 0.0017 * math.sin(math.pi * t) ** 0.6, mat('bocca', '#94493c' if ME else '#6a1526', 0.4, 0.4))
for s in (-1, 1): sweep('bocca_piega', [surf(line(s) + d, s * (W + e), 0.0006) for d, e in ((2.2, 0.7), (0.6, 1.8), (-1.6, 1.6))], lambda t: 0.0005 + 0.0016 * math.sin(math.pi * t), lid)
