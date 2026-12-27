"""Calopsite di PULLI Grand Tour: quella che vola, quella appollaiata (mamma, rivali, rare), il pullo, il nido, i kart delle rivali.
blender --background --python calopsite.py -- volo|calopsita|pullo|nido|kart  file.blend  cartella_immagini
Ogni file ha la raccolta "modello_<nome>"; i colori delle varieta' stanno negli attributi Col_<varieta'>. Poi modelli.py porta tutto nel gioco."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comune import *
import random
ID, OUT, IMG = sys.argv[sys.argv.index('--') + 1:][:3]
start(); SS = (-1, 1)
# piume, pancia, ali, remiganti, testa, maschera, guance, ciuffo (base, punta), coda, becco
K = ('f', 'b', 'w', 'p', 'c', 'm', 'k', 'c1', 'c2', 't', 'be')
VAR = {'': ('#9a9ca6', '#c2c4cc', '#83858f', '#565963', '#a6a8b0', '#ffdf4d', '#ff7a2a', '#ffd93b', '#e2cf7a', '#62656f', '#b9a59c'),
       'lutino': ('#fff0c2', '#fffbea', '#ffe9a8', '#f7d982', '#fff0b8', '#ffdc3a', '#ff7a2a', '#ffcf1f', '#ffe98a', '#f9dd8c', '#f2b99a'),
       'perla': ('#a68a6c', '#e8d3a8', '#8f7356', '#6b533c', '#ab9072', '#ffdf5a', '#ff7f33', '#f7cd45', '#cdb27a', '#86694c', '#b89a86'),
       'bianco': ('#a3a7b2', '#e6e8ee', '#8b8f9b', '#5a5e6a', '#c9ccd4', '#ffffff', '', '#ffffff', '#cfd2da', '#666a76', '#c0aca6'),
       'cannella': ('#b78a62', '#e2bf98', '#a3764f', '#7c5636', '#bd9470', '#ffdc58', '#ff7a2e', '#ffd042', '#d9b070', '#8f6643', '#c9a08a'),
       'arlecchino': ('#fff3d2', '#fffcf0', '#8c8f9a', '#fff0c4', '#fff0c4', '#ffdf4a', '#ff7a2a', '#ffd22e', '#fff0b0', '#969aa4', '#e8b8a0'),
       'pastello': ('#b9bcc8', '#e6e4ea', '#a2a5b4', '#7b7f8f', '#c4c5d0', '#ffd6a0', '#ff9c70', '#ffdba6', '#d8cdbf', '#858998', '#c9b0a6'),
       'ancestrale': ('#c2925a', '#ecc98e', '#9a6a3a', '#6a4526', '#c99a62', '#ffc05a', '#ff5a24', '#ff5a24', '#ffab3a', '#74491f', '#8a6a52')}
PAL = {v: {k: (hexc(c) if c else None) for k, c in zip(K, t)} for v, t in VAR.items()}
if ID in ('pullo', 'nido', 'kart'): PAL = {'': PAL['']}
if ID == 'volo': PAL = {k: PAL[k] for k in ('', 'lutino', 'perla')}
penna = mat('piume', '#ffffff', 0.42, 0.35, vc=True); lucido = mat('lucido', '#ffffff', 0.18, 0.9, vc=True); occhio = mat('occhi', '#ffffff', 0.06, 1.0, vc=True); luce = mat('riflessi', '#ffffff', 0.2, 0, emit=1.6); setta = mat('ciuffo', '#ffffff', 0.38, 0.5, vc=True)
def dye(o, fn, m=penna, part=''):
    """fn(tavolozza, x, y, z) -> colore; un attributo per ogni varieta'"""
    me = o.data
    for v, P in PAL.items():
        ca = me.color_attributes.new('Col' + ('_' + v if v else ''), 'FLOAT_COLOR', 'POINT')
        for i, q in enumerate(me.vertices): ca.data[i].color = (*fn(P, q.co.x, q.co.z, -q.co.y), 1)
    me.materials.clear(); me.materials.append(m)
    if part: o['pezzo'] = part
    return o
flat = lambda k: (lambda P, x, y, z: P[k] if k in P else hexc(k))
def perno(n, c): e = bpy.data.objects.new('perno_' + n, None); e.empty_display_size = 0.02; e.location = G(c); bpy.context.scene.collection.objects.link(e)
def piuma(name, pts, w, th, nrm, k=0.62, n=10, res=5):
    """una penna sagomata: larga verso la punta, bordo morbido, un filo di spessore"""
    return sweep(name, pts, lambda t: th * (0.32 + 0.68 * math.sin(math.pi * min(1, (0.12 + 0.88 * t) ** k) * 0.5 + 0.0) if t < 0.72 else 1.0 * math.sqrt(max(0.02, 1 - ((t - 0.72) / 0.29) ** 2))), None, w / th, nrm, n, res)
def ciocca(pts, r, nrm=None, wide=1.0, tip=0.1): return sweep('ciocca', pts, lambda t: r * (0.72 + 0.28 * math.sin(math.pi * min(1, t * 1.6 + 0.15))) * (1 - (1 - tip) * smooth((t - 0.25) / 0.75)), None, wide, nrm, 10, 6)
def occhi(H, d, r, part, tag=True):
    """occhio grande e lucido con iride calda, due riflessi e la palpebra morbida"""
    for s in SS:
        n = V(s * d[0], d[1], d[2]).normalized(); q = V(0, 0, 1).rotation_difference(n); c = V(*H(n)); nm = part + ('_L' if s > 0 else '_R'); perno(nm, c); R = q.to_matrix()
        def pt(x, y, z): return c + R @ V(x * r, y * r, z * r)
        def ball(p, rr, fn, m, part_=nm):
            o = ell('occhio', (0, 0, 0), rr, None, (0, 0, 0), 28)
            for v in o.data.vertices: g = V(v.co.x, v.co.z, -v.co.y); v.co = G(c + R @ (V(*p) * r + g * r))
            return dye(o, fn, m, part_)
        ball((0, 0, -0.30), (1.13, 1.20, 0.62), flat('#f7efe6'), penna, part.replace('occhio', 'testa'))         # anello chiaro
        def iris(P, x, y, z): g = R.inverted() @ (V(x, y, z) - c) / r; return mix(hexc('#0b0508'), hexc('#8a4320'), smooth((-g.y - 0.15) / 0.75) * smooth(g.z * 2) * 0.95)
        ball((0, 0, 0), (1, 1.08, 0.62), iris, occhio)
        for (x, y, k) in ((-0.30, 0.40, 0.30), (0.34, -0.34, 0.15)): ball((x, y, 0.62 * math.sqrt(max(0, 1 - x * x - (y / 1.08) ** 2)) - 0.04), (k, k, 0.16), flat('#ffffff'), luce)
def becco(c, r, part, k='be', fwd=1.0):
    B = lambda P, x, y, z: P[k] if k in P else hexc(k)
    shade = lambda P, x, y, z: mix(B(P, x, y, z), (1, 1, 1), 0.30 * smooth((y - c.y) / r))
    dye(sweep('becco', [c + V(0, r * 0.35, -r * 0.5), c + V(0, r * 0.30, r * 0.55 * fwd), c + V(0, -r * 0.25, r * 1.05 * fwd), c + V(0, -r * 0.95, r * 0.88 * fwd)], lambda t: r * (0.86 - 0.70 * t ** 1.4), None, 1.12, (0, 1, 0.2), 18, 8), shade, lucido, part)
    dye(ell('sotto', c + V(0, -r * 0.62, r * 0.18), (r * 0.56, r * 0.36, r * 0.48), None, (0.3, 0, 0), 18), lambda P, x, y, z: mix(B(P, x, y, z), (0.2, 0.1, 0.1), 0.25), lucido, part)
    for s in SS: dye(ell('narice', c + V(s * r * 0.40, r * 0.74, r * 0.28 * fwd), (r * 0.11, r * 0.09, r * 0.09), None, (0, 0, 0), 10), flat('#6d5650'), lucido, part)
def zampa(c, r, s, col='#f2a68e', part=''):
    """zampetta: tre dita davanti e una dietro, con le unghiette"""
    for a, L in ((-0.42, 1.0), (0.0, 1.15), (0.42, 1.0), (math.pi, 0.75)):
        d = V(math.sin(a + s * 0.12), 0, math.cos(a + s * 0.12)); dye(sweep('dito', [c + V(0, r * 0.5, 0), c + d * r * L * 1.1 + V(0, r * 0.42, 0), c + d * r * L * 2.0], (r * 0.44, r * 0.32), None, 1.0, None, 10, 4), flat(col), lucido, part)
        dye(sweep('unghia', [c + d * r * L * 2.05 + V(0, r * 0.05, 0), c + d * r * L * 2.55 - V(0, r * 0.2, 0)], (r * 0.2, r * 0.04), None, 1, None, 8, 3), flat('#6a4a48'), lucido, part)
    dye(sweep('gamba', [c + V(0, r * 2.6, -r * 0.4), c + V(0, r * 0.45, 0)], (r * 0.6, r * 0.42), None, 1, None, 10, 3), flat(col), lucido, part)
def capo(H, R, cheeks, voxel, part, mask):
    """testa tonda con guance piene; H centro, R raggi"""
    L = [ell('t', H, R, None, (0, 0, 0), 40)] + [ell('g', H + V(s * cheeks[0], cheeks[1], cheeks[2]), (cheeks[3],) * 3, None, (0, 0, 0), 24) for s in SS]
    return dye(fuse('testa', L, voxel, 10), mask, penna, part)
def scallop(y, a, n, k): q = y * k; r = math.floor(q); u = a * n / (2 * math.pi) + 0.5 * (r % 2); return q - r, abs((u % 1) - 0.5) * 2        # posizione nella squama

if ID == 'calopsita':
    H = V(0, 0.178, 0.046); RH = (0.083, 0.079, 0.080)
    body = fuse('corpo', [ell('a', (0, -0.012, -0.006), (0.106, 0.128, 0.104), None, (0.28, 0, 0), 40), ell('b', (0, -0.030, 0.034), (0.094, 0.100, 0.084), None, (0, 0, 0), 36), ell('c', (0, 0.092, 0.026), (0.066, 0.075, 0.064), None, (0, 0, 0), 28), ell('d', (0, -0.075, -0.075), (0.06, 0.05, 0.07), None, (0.6, 0, 0), 24)], 0.0055, 14)
    def corpo(P, x, y, z):
        a = math.atan2(x, z); v, u = scallop(y, a, 15, 30); c = mix(P['f'], P['b'], smooth((z - 0.01) / 0.07) * smooth((0.13 - y) / 0.09)); e = smooth((v - 0.55 + 0.35 * u * u) / 0.3) * (1 - smooth((v - 0.93) / 0.07)) if y < 0.10 else 0
        c = mix(c, (1, 1, 1), 0.10 * e); c = mix(c, tuple(q * 0.72 for q in c), 0.7 * smooth((-0.05 - y) / 0.1)); return mix(c, P['m'], 0.0)
    dye(body, corpo)
    def testa(P, x, y, z):
        p = V(x, y, z) - H; fr = smooth((p.z - 0.30 * p.y + 0.012) / 0.040); c = mix(P['c'], P['m'], fr); c = mix(c, P['c'], smooth((-p.y - 0.060) / 0.02) * 0.6)
        if P['k']: d = min((V(x - s * 0.076, y - H.y + 0.020, z - H.z - 0.030)).length for s in SS); c = mix(c, P['k'], 1 - smooth((d - 0.022) / 0.012))
        return c
    capo(H, RH, (0.040, -0.024, 0.034, 0.044), 0.005, 'testa', testa); perno('testa', (0, 0.125, 0.03)); T = bvh(bpy.data.objects['testa'])
    hit = lambda n: (lambda h: V(h.x, h.z, -h.y))(T.ray_cast(G(H + n * 0.5), G(-n))[0]) - n * 0.004
    occhi(hit, (0.66, 0.08, 0.76), 0.0235, 'occhio'); becco(hit(V(0, -0.20, 1).normalized()) + V(0, 0.004, -0.002), 0.020, 'testa')
    perno('ciuffo', H + V(0, 0.066, 0.022))
    for i, (dx, L, bk) in enumerate(((0, 1.0, 0.0), (0.013, 0.90, -0.004), (-0.013, 0.90, -0.004), (0.006, 0.78, -0.026), (-0.006, 0.78, -0.026), (0.021, 0.66, -0.014), (-0.021, 0.66, -0.014))):
        b = H + V(dx * 0.7, 0.064, 0.026 + bk); o = ciocca([b, b + V(dx * 0.5, 0.055 * L, 0.012), b + V(dx * 1.2, 0.118 * L, -0.014 * L), b + V(dx * 1.7, 0.150 * L, -0.062 * L), b + V(dx * 1.9, 0.140 * L, -0.100 * L)], 0.0135, (1, 0, 0), 1.0, 0.14)
        dye(o, lambda P, x, y, z: mix(P['c1'], P['c2'], smooth((y - H.y - 0.13) / 0.08)), setta, 'ciuffo')
    for s in SS:         # ali chiuse: scapolari, copritrici bianche, remiganti lunghe
        S_ = V(s * 0.082, 0.088, 0.010); nm = 'ala_L' if s > 0 else 'ala_R'; perno(nm, S_); nr = (s, 0.12, 0.05)
        for i in range(5): t = i / 4; dye(piuma('remigante', [S_ + V(s * 0.020, -0.045 - 0.012 * i, -0.010 - 0.004 * i), S_ + V(s * (0.026 - 0.004 * i), -0.120 - 0.006 * i, -0.066 - 0.012 * i), S_ + V(s * (-0.004 - 0.010 * i), -0.178 + 0.004 * i, -0.140 - 0.020 * i)], 0.024, 0.0065, nr), lambda P, x, y, z: mix(P['p'], P['w'], smooth((y + 0.06) / 0.10)), penna, nm)
        for i in range(5): t = i / 4; dye(piuma('copritrice', [S_ + V(s * 0.022, -0.012 - 0.010 * i, 0.030 - 0.018 * i), S_ + V(s * 0.034, -0.060 - 0.008 * i, 0.012 - 0.022 * i), S_ + V(s * 0.027, -0.106 - 0.006 * i, -0.018 - 0.026 * i)], 0.022, 0.0075, nr), lambda P, x, y, z: mix((0.97, 0.95, 0.90), P['w'], smooth((0.045 - z - 0.6 * (y + 0.02)) / 0.05) * 0.9), penna, nm)
        dye(ell('spalla', S_ + V(s * 0.010, -0.026, 0.004), (0.030, 0.056, 0.050), None, (0.35, 0, s * -0.10), 26), lambda P, x, y, z: mix(P['w'], P['f'], 0.35 + 0.3 * smooth(y * 9)), penna, nm)
        for i in range(3): dye(piuma('scapolare', [S_ + V(s * 0.024, 0.020 - 0.018 * i, 0.026 - 0.020 * i), S_ + V(s * 0.041, -0.022 - 0.016 * i, 0.012 - 0.020 * i), S_ + V(s * 0.038, -0.060 - 0.014 * i, -0.006 - 0.022 * i)], 0.021, 0.0065, nr), lambda P, x, y, z: mix(P['w'], P['f'], 0.6), penna, nm)
        zampa(V(s * 0.042, -0.142, 0.052), 0.0125, s); dye(ell('coscia', (s * 0.044, -0.106, 0.040), (0.034, 0.038, 0.034), None, (0, 0, 0), 22), lambda P, x, y, z: mix(P['b'], P['f'], 0.35))
        for i in range(2): dye(ciocca([V(s * (0.018 + 0.020 * i), 0.058 - 0.014 * i, 0.086 - 0.006 * i), V(s * (0.022 + 0.022 * i), 0.030 - 0.014 * i, 0.106 - 0.008 * i), V(s * (0.018 + 0.022 * i), 0.000 - 0.014 * i, 0.114 - 0.010 * i)], 0.013, None, 1.3), lambda P, x, y, z: mix(P['b'], (1, 1, 1), 0.12))
    for i, a in enumerate((-0.34, 0.34, -0.17, 0.17, 0)): dye(piuma('coda', [V(a * 0.05, -0.084, -0.074), V(a * 0.16, -0.132, -0.150), V(a * 0.30, -0.186 + 0.05 * abs(a), -0.262 + 0.12 * abs(a))], 0.024, 0.0065, (0, 1, -0.5)), lambda P, x, y, z: mix(P['f'], P['t'], smooth((-z - 0.07) / 0.08)))

elif ID == 'volo':        # corpo lungo z, ali aperte lungo x
    H = V(0, 0.016, 0.178); body = fuse('corpo', [ell('a', (0, -0.004, 0.0), (0.066, 0.064, 0.125), None, (0, 0, 0), 32), ell('b', (0, -0.012, 0.050), (0.062, 0.060, 0.07), None, (0, 0, 0), 28), ell('c', (0, 0.004, 0.115), (0.048, 0.048, 0.06), None, (0, 0, 0), 24), ell('d', (0, 0.004, -0.115), (0.036, 0.026, 0.07), None, (0, 0, 0), 20)], 0.005, 12)
    dye(body, lambda P, x, y, z: mix(P['f'], P['b'], smooth((-y + 0.004) / 0.03)))
    def testa(P, x, y, z):
        p = V(x, y, z) - H; c = mix(P['c'], P['m'], smooth((p.z - 0.35 * p.y + 0.016) / 0.035))
        if P['k']: d = min((V(x - s * 0.064, y - H.y + 0.014, z - H.z - 0.020)).length for s in SS); c = mix(c, P['k'], 1 - smooth((d - 0.018) / 0.010))
        return c
    t_ = capo(H, (0.069, 0.066, 0.066), (0.032, -0.018, 0.030, 0.036), 0.0048, '', testa); T = bvh(t_); hit = lambda n: (lambda h: V(h.x, h.z, -h.y))(T.ray_cast(G(H + n * 0.5), G(-n))[0]) - n * 0.003
    occhi(hit, (0.68, 0.12, 0.74), 0.0195, ''); becco(hit(V(0, -0.16, 1).normalized()) + V(0, 0.003, -0.002), 0.0165, '')
    for dx, L in ((0, 1.0), (0.012, 0.84), (-0.012, 0.84), (0.006, 0.66), (-0.006, 0.66)):
        b = H + V(dx * 0.7, 0.054, 0.018 - 0.02 * (1 - L)); dye(ciocca([b, b + V(dx * 0.5, 0.045 * L, -0.002), b + V(dx * 1.2, 0.080 * L, -0.040 * L), b + V(dx * 1.6, 0.090 * L, -0.096 * L)], 0.0115, (1, 0, 0), 1.0, 0.14), lambda P, x, y, z: mix(P['c1'], P['c2'], smooth((0.15 - z) / 0.07)), setta)
    for s in SS:
        S_ = V(s * 0.045, 0.022, 0.050); nm = 'ala_L' if s > 0 else 'ala_R'; perno(nm, S_); up = (0, 1, 0); w1 = S_ + V(s * 0.150, 0.010, 0.030)
        for i in range(6): a = 0.12 + 0.24 * i; b = w1 + V(s * (0.012 - 0.018 * i), 0.0015 * i, -0.004 * i); L = 0.215 - 0.012 * abs(i - 1); d = V(s * math.cos(a), 0, -math.sin(a)); dye(piuma('remigante', [b, b + d * L * 0.55 + V(0, 0.010, 0), b + d * L + V(0, -0.004, -0.012)], 0.024, 0.0048, up), lambda P, x, y, z, b=b, L=L: mix(P['w'], P['p'], smooth(((V(x, y, z) - b).length / L - 0.25) / 0.5)), penna, nm)
        for i in range(5): b = S_ + V(s * (0.120 - 0.027 * i), 0.004, 0.012 - 0.002 * i); d = V(s * (0.20 - 0.10 * i), 0, -1).normalized(); dye(piuma('secondaria', [b, b + d * 0.085 + V(0, 0.006, 0), b + d * 0.158], 0.024, 0.005, up), lambda P, x, y, z: mix(P['w'], P['p'], smooth((-z - 0.01) / 0.09) * 0.75), penna, nm)
        for i in range(6): b = S_ + V(s * (0.170 - 0.030 * i), 0.013, 0.034 - 0.003 * i); d = V(s * (0.55 - 0.13 * i), 0, -1).normalized(); dye(piuma('copritrice', [b, b + d * 0.045 + V(0, 0.005, 0), b + d * 0.084], 0.021, 0.0055, up), lambda P, x, y, z, s=s: mix((0.98, 0.96, 0.92), P['w'], smooth((abs(x) - 0.175) / 0.03) + smooth((0.085 - abs(x)) / 0.02)), penna, nm)
        dye(sweep('braccio', [S_ + V(s * -0.02, 0, 0.0), S_ + V(s * 0.06, 0.010, 0.024), w1, w1 + V(s * 0.060, 0.0, -0.006)], lambda t: 0.021 * (1 - 0.72 * t), None, 1.5, up, 14, 6), lambda P, x, y, z: mix(P['f'], P['w'], 0.4), penna, nm)
        dye(ell('zampina', (s * 0.022, -0.062, -0.030), (0.012, 0.011, 0.022), None, (0, 0, 0), 14), flat('#f2a68e'), lucido)
    for i, a in enumerate((-0.5, 0.5, -0.25, 0.25, 0)): d = V(math.sin(a * 0.55), 0.02, -math.cos(a * 0.55)); b = V(a * 0.03, 0.006 + 0.002 * i, -0.135); L = 0.255 - 0.09 * abs(a); dye(piuma('coda', [b, b + d * L * 0.5, b + d * L], 0.021, 0.0048, (0, 1, 0)), lambda P, x, y, z: mix(P['f'], P['t'], smooth((-z - 0.14) / 0.10)))

elif ID == 'pullo':
    H = V(0, 0.70, 0.06); Y, YD, PK = hexc('#ffe98a'), hexc('#f5c955'), hexc('#ffd3bd')
    down = lambda P, x, y, z: mix(mix(YD, Y, smooth((y - 0.02) / 0.45)), PK, 0.75 * smooth((z - 0.12) / 0.2) * smooth((0.52 - y) / 0.2))
    dye(fuse('corpo', [ell('a', (0, 0.30, 0), (0.33, 0.29, 0.33), None, (0, 0, 0), 40), ell('b', (0, 0.26, 0.10), (0.26, 0.23, 0.25), None, (0, 0, 0), 32), ell('c', (0, 0.52, 0.02), (0.20, 0.16, 0.20), None, (0, 0, 0), 28)], 0.015, 14), down)
    def testa(P, x, y, z):
        c = mix(Y, hexc('#fff3b8'), smooth((y - H.y) / 0.25)); d = min((V(x - s * 0.225, y - H.y + 0.085, z - H.z - 0.165)).length for s in SS); return mix(c, hexc('#ff9a5c'), 0.9 * (1 - smooth((d - 0.040) / 0.055)))
    capo(H, (0.285, 0.262, 0.270), (0.135, -0.075, 0.125, 0.145), 0.015, 'testa', testa); perno('testa', (0, 0.56, 0.04)); T = bvh(bpy.data.objects['testa']); hit = lambda n: (lambda h: V(h.x, h.z, -h.y))(T.ray_cast(G(H + n * 1.5), G(-n))[0]) - n * 0.014
    occhi(hit, (0.52, 0.06, 0.84), 0.078, 'testa'); becco(hit(V(0, -0.17, 1).normalized()) + V(0, 0.004, -0.008), 0.056, 'testa', '#ffb48e', 0.85)
    for dx, L, bk in ((0, 1.0, 0), (0.05, 0.85, -0.02), (-0.05, 0.85, -0.02), (0.022, 0.72, -0.07), (-0.022, 0.72, -0.07)):
        b = H + V(dx, 0.235, 0.03 + bk); dye(ciocca([b, b + V(dx * 0.4, 0.075 * L, 0.028), b + V(dx * 1.1, 0.145 * L, -0.005), b + V(dx * 1.7, 0.165 * L, -0.075 * L)], 0.036, (1, 0, 0), 1.0, 0.2), lambda P, x, y, z: mix(hexc('#ffd84a'), hexc('#fff1a6'), smooth((y - 0.98) / 0.12)), setta, 'testa')
    R_ = random.Random(3)
    for s in SS:
        S_ = V(s * 0.285, 0.455, -0.01); nm = 'ala_L' if s > 0 else 'ala_R'; perno(nm, S_)
        dye(ell('ala', S_ + V(s * 0.030, -0.105, 0), (0.052, 0.140, 0.108), None, (0.15, 0, 0), 26), lambda P, x, y, z: mix(YD, Y, smooth((y - 0.30) / 0.14)), penna, nm)
        for i in range(3): dye(ciocca([S_ + V(s * 0.055, -0.12, 0.055 - 0.055 * i), S_ + V(s * 0.060, -0.20, 0.050 - 0.062 * i), S_ + V(s * 0.040, -0.275 + 0.015 * i, 0.030 - 0.070 * i)], 0.040, (s, 0, 0), 1.2, 0.2), flat('#fff0a4'), penna, nm)
        zampa(V(s * 0.115, 0.0, 0.10), 0.036, s, '#ff9f84')

elif ID == 'nido':        # stessi ingombri di prima: bordo a 2.6 - 4 di raggio, alto 2.6; il gioco lo ingrandisce
    R_ = random.Random(5); COL = ['#c08a4c', '#a06a34', '#d9ab68', '#8a5628', '#e6c284', '#b57a3e']; PAL = {'': {}}
    base = lathe('conca', [(0.01, 0.25), (1.6, 0.28), (2.75, 0.62), (3.45, 1.35), (3.62, 2.05), (3.38, 2.42), (2.92, 2.30), (2.45, 1.95), (1.4, 1.78), (0.01, 1.76)], n=64, soft=5); dye(base, lambda P, x, y, z: mix(hexc('#7d4f28'), hexc('#caa062'), smooth((y - 0.6) / 1.2)))
    for i in range(170):         # rametti curvi intrecciati attorno
        lay = i / 170; h = 0.42 + 2.0 * lay + R_.uniform(-0.12, 0.12); r = (2.75 + 0.95 * smooth((h - 0.45) / 1.35) - 0.20 * smooth((h - 2.1) / 0.4)) + R_.uniform(0.0, 0.16); a = R_.uniform(0, 6.283); L = R_.uniform(0.5, 1.05); tilt = R_.uniform(-0.32, 0.32); c = hexc(COL[i % 6])
        pts = [V(math.cos(a + L * (t - 0.5)) * (r + 0.09 * math.sin(3 * t + i)), h + tilt * (t - 0.5) + 0.07 * math.sin(5 * t + i), math.sin(a + L * (t - 0.5)) * (r + 0.09 * math.sin(3 * t + i))) for t in (0, 0.25, 0.5, 0.75, 1)]
        dye(sweep('rametto', pts, (R_.uniform(0.075, 0.12), 0.045), None, 1, None, 7, 4), lambda P, x, y, z, c=c: mix(c, (1, 0.9, 0.7), 0.10 + 0.12 * smooth(y - 1.2)), lucido if i % 5 == 0 else penna)
    for i in range(46): a = 2 * math.pi * i / 46; r = 3.36 + 0.10 * math.sin(i * 2.4); b = V(math.cos(a) * r, 2.36, math.sin(a) * r); t_ = V(-math.sin(a), 0, math.cos(a)); dye(sweep('orlo', [b - t_ * 0.42 - V(0, 0.05, 0), b + V(0, 0.09, 0), b + t_ * 0.42 + V(0, 0.03 * math.sin(i), 0)], (0.11, 0.07), None, 1, None, 8, 4), flat(COL[(i * 5) % 6]))
    for i in range(40): a, r = R_.uniform(0, 6.283), 2.3 * R_.random() ** 0.5; b = V(math.cos(a) * r, 1.84 + 0.05 * R_.random(), math.sin(a) * r); d = V(math.cos(a * 7), 0, math.sin(a * 7)) * 0.34; dye(sweep('paglia', [b - d, b + V(0, 0.09, 0), b + d], 0.032, None, 1, None, 6, 4), flat(('#f3d894', '#ffe9b0', '#e2bd70')[i % 3]))
    for i in range(16):         # piume morbide che fanno da cuscino
        a = 2 * math.pi * i / 16 + 0.2; r = 2.35 + 0.3 * (i % 2); b = V(math.cos(a) * r, 2.02 + 0.10 * (i % 2), math.sin(a) * r); d = V(math.cos(a + 0.9), 0.10, math.sin(a + 0.9)); dye(piuma('piuma', [b - d * 0.4, b + V(0, 0.12, 0), b + d * 0.42 + V(0, 0.05, 0)], 0.17, 0.040, (0, 1, 0)), flat(('#ffffff', '#ffe27a', '#e8ecf5')[i % 3]))
    for i, a in enumerate((0.7, 2.2, 3.6, 5.2)):         # fiorellini e foglie sul fianco
        c = V(math.cos(a) * 3.86, 1.75 + 0.2 * (i % 2), math.sin(a) * 3.86); n = V(math.cos(a), 0.25, math.sin(a)).normalized(); u = V(-math.sin(a), 0, math.cos(a)); w = n.cross(u)
        for k in range(5): q = 2 * math.pi * k / 5; e = u * math.cos(q) + w * math.sin(q); dye(sweep('petalo', [c, c + e * 0.20 + n * 0.05, c + e * 0.40], lambda t: 0.04 + 0.05 * math.sin(math.pi * min(1, t * 0.8 + 0.12)), None, 2.0, n, 10, 4), flat(('#ff7fae', '#ffffff', '#ffb03a', '#b79cff')[i]))
        dye(ell('cuore', c + n * 0.06, (0.11, 0.11, 0.11), None, (0, 0, 0), 14), flat('#ffd23f'))
        for s in SS: dye(sweep('foglia', [c - n * 0.05, c + u * s * 0.38 - w * 0.12 + n * 0.05, c + u * s * 0.70 - w * 0.30], lambda t: 0.02 + 0.07 * math.sin(math.pi * min(1, t * 0.9 + 0.05)), None, 2.6, n, 10, 5), flat('#4cb85a'))

elif ID == 'kart':        # i kart delle rivali: carrozzeria tonda (vernice) e tronco con ruote di pietra
    PAL = {'': {}}; K_ = os.path.join(os.path.dirname(os.path.abspath(__file__)))
    vern = mat('vernice', '#ff5a7a', 0.2, 1.0, metal=0.1); vern['tinta'] = 'vernice'; crom = mat('cromo', '#e6eaf2', 0.12, 1.0, metal=1.0); fari = mat('fari', '#fff3c4', 0.2, 0, emit=1.2); fari['tinta'] = 'luce'; stop = mat('stop', '#ff2f4e', 0.2, 0.6, emit=0.8); stop['tinta'] = 'luce'
    def loft(S, m, NC=36, xc=0.0):
        rows = []
        for i, (z, yc, hw, hh, n) in enumerate(S): rows.append([V(xc + hw * math.copysign(abs(math.cos(a)) ** (2 / n), math.cos(a)), yc + hh * math.copysign(abs(math.sin(a)) ** (2 / n), math.sin(a)), z) for a in (2 * math.pi * j / NC for j in range(NC))])
        P = [catmull([r[j] for r in rows], 4) for j in range(NC)]; o = mesh('scocca', *grid([[P[j][i] for j in range(NC)] for i in range(len(P[0]))]), m); return o
    loft([(2.06, 0.50, 0.02, 0.02, 2.2), (1.98, 0.51, 0.34, 0.15, 2.2), (1.55, 0.58, 0.56, 0.26, 2.3), (0.95, 0.66, 0.66, 0.31, 2.4), (0.45, 0.66, 0.74, 0.28, 2.6), (-0.6, 0.66, 0.78, 0.29, 2.6), (-1.2, 0.74, 0.72, 0.34, 2.4), (-1.75, 0.76, 0.48, 0.27, 2.2), (-1.98, 0.76, 0.02, 0.02, 2.2)], vern)
    for s in SS:
        for wz in (1.25, -1.2): loft([(wz + 0.62, 0.62, 0.02, 0.02, 2.1), (wz + 0.42, 0.78, 0.19, 0.13, 2.1), (wz, 0.90, 0.25, 0.16, 2.1), (wz - 0.42, 0.79, 0.19, 0.13, 2.1), (wz - 0.62, 0.64, 0.02, 0.02, 2.1)], vern, 24, s * 0.94)
        ell('faro', (s * 0.36, 0.64, 1.86), (0.13, 0.13, 0.09), fari); torus('ghiera', (s * 0.36, 0.64, 1.83), 0.14, 0.14, 0.03, crom, (math.pi / 2, 0, 0), 28, 8); ell('stop', (s * 0.36, 0.82, -1.80), (0.13, 0.08, 0.07), stop)
        sweep('scarico', [(s * 0.24, 0.46, -1.6), (s * 0.24, 0.46, -2.10)], 0.075, crom); sweep('montante', [(s * 0.52, 0.95, -1.45), (s * 0.56, 1.28, -1.72)], 0.05, crom)
    dye(sweep('alettone', [(-0.98, 1.36, -1.74), (-0.5, 1.33, -1.78), (0, 1.32, -1.80), (0.5, 1.33, -1.78), (0.98, 1.36, -1.74)], 0.055, None, 3.6, (0, 1, 0)), flat('#fff4dc'), lucido); dye(sweep('paraurti', [(-0.86, 0.36, 1.72), (-0.45, 0.33, 2.06), (0, 0.32, 2.14), (0.45, 0.33, 2.06), (0.86, 0.36, 1.72)], 0.085), flat('#fff4dc'), lucido)
    dye(torus('sedile', (0, 0.92, -0.34), 0.56, 0.62, 0.13, None, (0, 0, 0), 40, 12), flat('#3b2f4a'), lucido); dye(lathe('cuscino', [(0.01, 0.0), (0.4, 0.0), (0.5, 0.04), (0.4, 0.09), (0.01, 0.1)], c=(0, 0.88, -0.34), n=32), flat('#6a5684'), penna)
    for i in range(3): dye(sweep('piuma', [(0.0, 0.94 - 0.01 * i, 1.10 + 0.02 * i), (0.10 * (i - 1), 0.98, 0.85), (0.22 * (i - 1), 0.955, 0.55)], lambda t: 0.012 + 0.020 * math.sin(math.pi * min(1, t + 0.05)), None, 2.6, (0, 1, 0), 8, 4), flat('#ffffff'), lucido)
    def ruota(part, R, W, col, rim, c, stone=False):
        perno(part, c); A = lathe('gomma', [(R * 0.45, -W * 0.36), (R * 0.72, -W * 0.5), (R * 0.93, -W * 0.44), (R, -W * 0.2), (R, W * 0.2), (R * 0.93, W * 0.44), (R * 0.72, W * 0.5), (R * 0.45, W * 0.36)], c=c, axis='x', n=40)
        if stone:
            for v in A.data.vertices: p = v.co - G(c); a = math.atan2(p.z, p.y); v.co = G(c) + Vector((p.x, p.y * (1 + 0.035 * math.sin(5 * a) + 0.02 * math.sin(9 * a + 1)), p.z * (1 + 0.035 * math.sin(5 * a) + 0.02 * math.sin(9 * a + 1))))
        dye(A, flat(col), lucido if not stone else penna, part)
        for s in SS:
            dye(lathe('cerchio', [(0.001, s * W * 0.40), (R * 0.34, s * W * 0.40), (R * 0.56, s * W * 0.47), (R * 0.50, s * W * 0.30)], c=c, axis='x', n=30), flat(rim), lucido, part); dye(ell('mozzo', c + V(s * W * 0.42, 0, 0), (W * 0.14, R * 0.17, R * 0.17), None, (0, 0, 0), 16), flat('#ffd23f' if not stone else '#7a4a26'), lucido, part)
            for i in range(5): a = 2 * math.pi * i / 5; dye(ell('raggio', c + V(s * W * 0.44, math.cos(a) * R * 0.33, math.sin(a) * R * 0.33), (W * 0.08, R * 0.13, R * 0.08), None, (a, 0, 0), 12), flat('#ffffff' if not stone else '#b9b2a4'), lucido, part)
    ruota('ruota', 0.44, 0.40, '#2a2636', '#ff9ac0', V(0.98, 0.44, 1.25))
    # il tronco dell'ancestrale: raccolta a parte
    bot, *_ = gather('modello_kart_rivale');
    leg = lambda P, x, y, z: mix(mix(hexc('#8a5226'), hexc('#b8763c'), 0.5 + 0.5 * math.sin(9 * math.atan2(y - 0.86, x) + 2.2 * math.sin(z * 2.6))), hexc('#e8b978'), smooth((abs(z) - 1.70) / 0.05))
    o = lathe('tronco', [(0.001, -1.80), (0.60, -1.78), (0.74, -1.66), (0.76, -1.1), (0.72, 0), (0.77, 1.1), (0.75, 1.62), (0.62, 1.78), (0.001, 1.80)], n=72, soft=7)
    for v in o.data.vertices: x, y, z = v.co.x, v.co.z, -v.co.y; a = math.atan2(z, x); k = 1 + 0.030 * math.sin(9 * a + 2.2 * math.sin(y * 2.6)); v.co = G((x * k, 0.86 + z * k, y))
    dye(o, leg)
    for zz in SS:
        for r in (0.20, 0.38, 0.55): dye(torus('anello', (0, 0.86, zz * 1.795), r, r, 0.022, None, (math.pi / 2, 0, 0), 32, 6), flat('#a56a34'))
    dye(torus('posto', (0, 1.50, -0.2), 0.52, 0.72, 0.13, None, (0, 0, 0), 40, 10), flat('#c98a4c')); dye(ell('incavo', (0, 1.47, -0.2), (0.50, 0.10, 0.70)), flat('#5a3418'))
    def osso(a, b, r, m='#fff3dc'):
        a, b = V(*a), V(*b); d = (b - a).normalized(); u = d.cross(V(0, 0, 1)); u = u.normalized() if u.length > 0.1 else V(1, 0, 0); dye(sweep('osso', [a, a.lerp(b, 0.5), b], lambda t: r * (0.8 + 0.5 * abs(2 * t - 1) ** 2)), flat(m), lucido); [dye(ell('capo', p + u * s * r * 1.05 + e * r * 0.3, (r * 1.45,) * 3, None, (0, 0, 0), 16), flat(m), lucido) for p, e in ((a, -d), (b, d)) for s in SS]
    osso((-0.72, 1.82, -1.52), (0.72, 1.82, -1.52), 0.085); [osso((s * 0.38, 1.40, -1.45), (s * 0.40, 1.74, -1.52), 0.05) for s in SS]; osso((-0.62, 0.72, 2.0), (0.62, 0.72, 2.0), 0.08)
    for z in (1.15, -1.15): dye(sweep('asse', [(-1.0, 0.55, z), (1.0, 0.55, z)], 0.075), flat('#7a4a26'))
    dye(sweep('asta', [(0.58, 1.3, -1.2), (0.62, 2.0, -1.28), (0.60, 2.72, -1.30)], 0.035), flat('#a56a34')); dye(sweep('foglia', [(0.60, 2.66, -1.30), (0.72, 2.86, -1.62), (0.66, 2.70, -2.10)], lambda t: 0.02 + 0.10 * math.sin(math.pi * min(1, 0.95 * t + 0.03)), None, 2.4, (1, 0.2, 0), 12, 8), lambda P, x, y, z: mix(hexc('#2f9a48'), hexc('#8fe060'), smooth((-1.3 - z) / 0.8)), lucido)
    for i, (x, y, z) in enumerate(((0.66, 1.18, 0.9), (-0.68, 1.12, 0.2), (0.70, 1.02, -0.7), (-0.6, 1.24, 1.2))): dye(ell('muschio', (x, y, z), (0.15, 0.10, 0.24)), flat(('#6cc24a', '#8ad65a')[i % 2]))
    ruota('ruota', 0.55, 0.44, '#b4ab9c', '#d8d0c0', V(1.05, 0.55, 1.15), True)
    for e in bpy.data.objects:        # il secondo perno prende il nome giusto
        if e.name.startswith('perno_ruota.'): e.name = 'perno_ruota#2'

col, lo, hi = gather('modello_kart_roccia' if ID == 'kart' else 'modello_' + ({'volo': 'calopsita_volo'}.get(ID, ID)))
if ID == 'kart':
    for o in col.objects:
        if o.type == 'MESH' and o.get('pezzo'): o['pezzo'] = 'ruota#2'
    lo.x, hi.x = -1.4, 1.4
c, r, cam = studio(lo, hi, {'volo': '#8fd8f5', 'calopsita': '#9ad9c2', 'pullo': '#ffc7d8', 'nido': '#a8dcf5', 'kart': '#b6a4f0'}[ID]); bpy.data.objects['Fondale'].location.z = min(0, lo.z); view = {'volo': (0.8, -1.1, 0.75), 'nido': (0.5, -1, 0.75)}.get(ID, (0.62, -1, 0.28))
S = bpy.context.scene; S.eevee.taa_render_samples = 24
others = [x for x in bpy.data.collections if x.name == 'modello_kart_rivale']
for x in others:
    for o in x.objects: o.hide_render = True
shot(cam, c, view, r * 3.6, os.path.join(IMG, ID + '_1.png'), (600, 600))
if others:
    for o in col.objects: o.hide_render = True
    for o in others[0].objects: o.hide_render = False
    shot(cam, c + Vector((0, 0, .3)), view, r * 4.6, os.path.join(IMG, ID + '_2.png'), (600, 600))
    for o in col.objects: o.hide_render = False
    for o in others[0].objects: o.location.x += 4 if not o.parent else 0
elif PAL and len(PAL) > 1:         # la prova colore di una varieta'
    for m in bpy.data.materials:
        if m.node_tree:
            for n in m.node_tree.nodes:
                if n.type == 'VERTEX_COLOR': n.layer_name = 'Col_lutino'
    shot(cam, c, (-view[0], view[1], view[2]), r * 4.6, os.path.join(IMG, ID + '_2.png'), (600, 600))
    for m in bpy.data.materials:
        if m.node_tree:
            for n in m.node_tree.nodes:
                if n.type == 'VERTEX_COLOR': n.layer_name = 'Col'
else: shot(cam, c, (-0.9, 0.9, 0.5), r * 4.6, os.path.join(IMG, ID + '_2.png'), (600, 600))
save(OUT); print('RISULTATO', ID, sum(len(o.data.polygons) for o in bpy.data.objects if o.type == 'MESH'))
