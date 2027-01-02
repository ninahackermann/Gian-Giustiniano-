"""Gabri e Lei in stile cartone 3D lucido.
blender --background --python personaggi.py -- gabri|lei  file.blend  cartella_render  [personaggio_gabri.blend v1, per la stampa della maglia]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comune import *
WHO, OUT, RD = sys.argv[sys.argv.index('--') + 1:][:3]; V1 = sys.argv[-1]
HERE = os.path.dirname(os.path.abspath(__file__)); HIS = ('gabri', 'comandante', 'impiegato', 'stregone', 'elfo', 'laguna', 'rovi'); KID = WHO == 'mirtilla'; BASE = WHO in ('gabri', 'lei')
HAIR = {'gabri': 'corto', 'lei': 'lisci', 'comandante': 'sotto', 'laguna': 'ricci', 'mezzanotte': 'chignon', 'mirtilla': 'trecce', 'impiegato': 'sotto', 'stregone': 'onda', 'elfo': 'arciere', 'falena': 'falena', 'rovi': 'rovi', 'alba': 'alba', 'guerriera': 'cresta', 'monaca': 'raccolti', 'astronauta': 'codini'}.get(WHO, 'lunghi')
PILOTA = os.environ.get('PILOTA') == '1'      # Mirtilla: PILOTA=1 -> modello intero che guida (personaggio_mirtilla), altrimenti la bimba del vagoncino
exec(compile(open(os.path.join(HERE, 'volti.py'), encoding='utf-8').read(), 'volti.py', 'exec'))      # la scheda del viso di ognuno
VO = dict(LUI if WHO in HIS else LEI, **VOLTI.get(WHO, {})) if BASE or WHO in VOLTI else None; VERO = VO is not None
start(); ME = WHO in HIS or KID; UOMO = WHO in HIS; STERN = False      # viso severo (nessuno, adesso)
C = V(0, 1.27, 0.01); R = 0.272

SK = VO['SK'] if VERO else '#ffd3b8' if KID else '#ffb58a' if ME else '#ffc9a6'
skin = mat('pelle', SK, 0.38, 0.35, sss=0.12); white = mat('bianco', '#fffdf8', 0.3, 0.6); dark = mat('scuro', '#17121c', 0.2, 1)
gold = mat('oro', '#ffc02e', 0.18, 0.5, metal=1.0); yellow = mat('giallo', '#ffcf1f', 0.28, 0.8); orange = mat('arancio', '#ff7417', 0.28, 0.8)

# ------------------------------------------------------------ testa
VISO = {'1': (5, 12, piano(.260, -.010, .228, -.165), piano(.228, -.165, .114, -.288), piano(.262, -.120, .230, -.285), .290, .010, .012, .020),
        '2': (6, 16, piano(.259, -.010, .231, -.178), piano(.231, -.178, .126, -.291), piano(.262, -.120, .234, -.287), .292, .014, .018, .032),
        '3': (7, 22, piano(.257, -.010, .234, -.190), piano(.234, -.190, .140, -.296), piano(.262, -.120, .238, -.292), .296, .016, .022, .042)}[os.environ.get('VISO', '3')]
if VERO and UOMO: VISO = VO['viso'] or VISO
def ritratto(lat, lon):
    """i visi veri, con le misure di volti.py: lui fatto di piani, mandibola e naso dritto; lei zigomi alti, viso affilato e naso sottile"""
    f, s = max(0, math.cos(lon)), abs(math.sin(lon)); g = lambda x, a, w: math.exp(-((x - a) / w) ** 2); al = abs((lon + math.pi) % (2 * math.pi) - math.pi)
    k = 1 + 0.022 * g(lat, 0.62, 0.35) * f - 0.02 * g(lat, 0.12, 0.3) * g(al, 1.25, 0.3)
    if UOMO:      # viso giovane fatto di piani con gli spigoli morbidi: zigomi alti, guance asciutte, mascella dritta, mento quadrato
        m0, q, fianco, masc, davanti, fondo, mento, zig, inc = VISO; F = 1 - smooth((al - 1.15) / 0.75); giu = max(0, -math.sin(lat))
        if lat < 0:
            X, Y, Z = 0.2598 * math.cos(lat) * math.sin(al), 0.2883 * math.sin(lat), 0.2611 * math.cos(lat) * math.cos(lon); m = 2 + m0 * F
            G = (abs(math.cos(lat)) ** m + giu ** m) ** (q / m) + (-Y / fondo) ** q
            for (n1, n2, h), asse, forza in ((fianco, X, 1), (masc, X, 1), (davanti, Z, F)): G += (max(0, n1 * asse + n2 * Y) / h * forza) ** q
            k += (G ** (-1 / q) - 1) * smooth(-lat / 0.50)
        k += mento * smooth((0.60 - al) / 0.36) * smooth((lat + 1.10) / 0.30) * smooth((-0.68 - lat) / 0.14) - 0.012 * g(lat, -0.665, 0.060) * g(al, 0, 0.26)
        k += zig * g(lat, -0.17, 0.13) * g(al, 0.86, 0.25) - inc * g(lat, -0.50, 0.17) * g(al, 0.82, 0.22) + 0.012 * g(lat, 0.21, 0.09) * g(al, 0.38, 0.28) - 0.020 * g(lat, 0.0, 0.12) * g(al, 0.42, 0.18)
        k += VO['naso'] * g(lat, VO['nla'], VO['nh']) * g(al, 0, VO['nw']) + VO['ponte'] * g(lat, -0.09, 0.15) * g(al, 0, VO['pw']) + 0.040 * g(lat, VO['nla'] - 0.036, 0.050) * g(al, 0.052 + VO['nw'], 0.052) - VO['fossetta'] * g(lat, -0.98, 0.10) * g(al, 0, 0.075)
    else:
        k += VO['zig'] * g(lat, -0.24, 0.20) * g(al, 0.78, 0.34) - VO['masc'] * smooth((-lat - 0.5) / 0.62) * smooth(s * 1.25) + VO['lato'] * g(lat, -0.80, 0.22) * g(al, 0.50, 0.26) + VO['mento'] * g(lat, -0.98, 0.25) * f ** 1.8 + VO['guance'] * g(lat, -0.42, 0.24) * g(al, 0.66, 0.36)
        k += - 0.014 * g(lat, -0.03, 0.10) * g(al, 0.40, 0.17)
        k += VO['naso'] * g(lat, VO['nla'], 0.078) * g(al, 0, VO['nw']) + VO['ponte'] * g(lat, -0.11, 0.13) * g(al, 0, 0.050) + 0.024 * g(lat, VO['nla'] - 0.040, 0.045) * g(al, 0.031 + VO['nw'], 0.045)
    return Vector((math.cos(lat) * math.sin(lon) * VO['lar'], math.sin(lat) * ((1.12 if lat > 0 else 1.06) if UOMO else VO['alt']), math.cos(lat) * math.cos(lon) * 0.96)) * (R * k)
def head_shape(lat, lon):
    """ovale: guance piene, mandibola morbida, mento appena appuntito, fronte alta, nasino (stessa formula in game/personaggi.js)"""
    if VERO: return ritratto(lat, lon)
    f, s = max(0, math.cos(lon)), abs(math.sin(lon)); g = lambda x, a, w: math.exp(-((x - a) / w) ** 2); al = abs((lon + math.pi) % (2 * math.pi) - math.pi)
    k = 1 + 0.062 * g(lat, -0.40, 0.27) * g(al, 0.74, 0.42) - (0.060 if KID else 0.115) * smooth((-lat - 0.55) / 0.62) * smooth(s * 1.25) + 0.034 * g(lat, -1.0, 0.3) * f ** 2 + 0.022 * g(lat, 0.62, 0.35) * f - 0.02 * g(lat, 0.12, 0.3) * g(al, 1.25, 0.3)
    k += (0.045 if KID else 0.095) * g(lat, -0.235, 0.075) * g(al, 0, 0.085) + 0.028 * g(lat, -0.09, 0.13) * g(al, 0, 0.07)
    return Vector((math.cos(lat) * math.sin(lon) * 1.03, math.sin(lat) * 1.07, math.cos(lat) * math.cos(lon) * 0.96)) * (R * k)
fitto = lambda t: t - 0.5 * math.sin(t) if VERO and UOMO else t      # lui ha piu' punti davanti, dove servono
rows = [[C + head_shape(math.pi / 2 - math.pi * i / 110, fitto(2 * math.pi * j / 176)) for j in range(176)] for i in range(111)]
head = mesh('testa', *grid(rows), mat('viso', SK, 0.5 if VERO and ME or WHO == 'guerriera' else 0.38, 0.12 if VERO and ME or WHO == 'guerriera' else 0.35, sss=0.12, vc=True))
T = bvh(head)
def surf(lat, lon, off=0.0):
    a, b = math.radians(lat), math.radians(lon); d = V(math.cos(a) * math.sin(b), math.sin(a), math.cos(a) * math.cos(b))
    h = T.ray_cast(G(C), G(d))[0]; return V(h.x, h.z, -h.y) + d * off
def out(p): return Vector(p) - C
sk, bl = hexc(SK), hexc('#ff6f6f' if ME else '#ff8a2b')
CHI = smooth((0.21 * sk[0] + 0.72 * sk[1] + 0.07 * sk[2] - 0.20) / 0.22)      # 1 = pelle chiara, 0 = pelle scura: luci e ombre del viso partono dalla pelle, non da un colore fisso
om_ = lambda h: mix(tuple(c * 0.60 for c in sk), hexc(h), CHI)
lu_ = lambda h: mix(mix(sk, hexc('#ffd0a0'), 0.34), hexc(h), CHI)
def face_col(x, y, z):
    if VERO:
        d = (V(x, y, z) - C).normalized(); la, lo = math.degrees(math.asin(d.y)), math.degrees(math.atan2(d.x, d.z)); al = abs(lo); e = lambda a, b, p, q: math.exp(-((la - a) / p) ** 2 - ((al - b) / q) ** 2)
        if UOMO:      # colorito fresco in alto sugli zigomi, ombra sotto gli zigomi, sotto il labbro e accanto al naso, un'ombra di barba bionda
            alto = -16 - 0.16 * (al - 45); c = mix(sk, hexc('#ff9a86'), 0.30 * e(alto, 46, 5.5, 13) + 0.20 * e(-16, 0, 4, 6)); c = mix(c, lu_('#ffe2cf'), 0.45 * e(-1, 0, 11, 2.2) + 0.35 * e(-9, 44, 3.5, 10) + 0.30 * e(-47, 0, 4, 9))
            c = mix(c, om_('#d98f70'), 0.42 * e(-29 + 0.22 * (al - 50), 52, 4.5, 14) + 0.38 * e(-38.5, 0, 2.2, 10) + 0.30 * e(-14, 9.5, 6, 2.2) + 0.55 * e(-20.5, 5.5, 1.6, 2.4))
            if VO.get('bello'): c = mix(c, mix(sk, hexc('#ff9a86'), 0.22 * e(-20, 42, 7, 13)), 0.62)      # i giovani belli: niente ombre scavate sotto gli zigomi, solo un po' di rosa
            if y < C.y - 0.05:
                q = V(x, y, z) - C; _, _, fi, ma, da, fo, *_ = VISO; Q = lambda n, u: (n[0] * u + n[1] * q.y) / n[2]; m = Q(ma, abs(q.x)); alt = max(Q(fi, abs(q.x)), Q(da, q.z))
                c = mix(c, om_('#cf8464'), 0.46 * smooth((m - alt + 0.03) / 0.10) * smooth((m - 0.86) / 0.12) + 0.50 * smooth((-q.y / fo - max(m, alt) + 0.01) / 0.06))
            return mix(c, hexc('#dca878'), VO['barba'] * smooth((-40 - la) / 10) * smooth((60 - al) / 18))
        gc, gf, *gp = VO['gote']; c = mix(sk, hexc(gc), gf * e(*gp)); c = mix(c, om_('#c98260'), (0.0 if KID else 0.42) * e(-36, 52, 7, 15) + 0.30 * e(-2, 10, 7, 3.5)); c = mix(c, lu_('#ffd9b8'), 0.35 * e(-15, 46, 4, 9) + 0.35 * e(-13, 0, 9, 2.6))      # gote arancio da calopsita ma sfumate, zigomi in luce
        return mix(c, hexc(VO['ombra'][0]), VO['ombra'][1] * e(VO['EL'] + 7.5, 27, 4.2, 13))      # ombretto
    c = mix(sk, bl, (0.08 if KID else 0.22) * math.exp(-((V(x, y, z) - surf(-13, 0)).length / 0.03) ** 2))
    for s in (-1, 1):
        d = (V(x, y, z) - surf(-24, s * 40)).length
        c = mix(c, bl, (0.16 if STERN else 0.42 if KID else 0.6) * math.exp(-(d / 0.045) ** 2) if ME else 0.95 * smooth((0.052 - d) / 0.016))
    return c
paint(head, face_col)
if (ME and WHO != 'elfo' and WHO != 'rovi') or WHO in ('guerriera', 'monaca'):
    for s in (-1, 1): fuse('orecchio' + ('_L' if s > 0 else '_R'), [ell('e', surf(-6, s * (93 if VERO else 92), 0.016 if VERO else 0.012), (0.027, 0.058, 0.042) if VERO else (0.026, 0.056, 0.042), rot=(0, 0, -s * 0.15))], 0.005, 2, skin)

def patch(name, la, lo, a, b, off, m, bulge=0.0, col=None, nr=14, na=48):
    """disco morbido appoggiato sul viso"""
    rows = [[(la + b * r * math.sin(t), lo + a * r * math.cos(t), off(la + b * r * math.sin(t), lo + a * r * math.cos(t)) if callable(off) else off + bulge * math.sqrt(max(0, 1 - r * r))) for t in (2 * math.pi * j / na for j in range(na))] for r in (max(1e-3, i / nr) for i in range(nr + 1))]
    vs, fs = grid([[surf(*q) for q in r] for r in rows]); o = mesh(name, vs, fs, m)
    if col:
        ctr = surf(la, lo); ex = (surf(la + b, lo) - ctr).length
        paint(o, lambda x, y, z: col((V(x, y, z) - ctr).length / ex, (y - ctr.y) / ex))
    return o
# ------------------------------------------------------------ occhi a mandorla, lucidi
EA, EB, EL, EO = 15.8 if KID else 14.6, 9.6 if STERN else 18.6 if KID else 15.8 if ME else 16.6, -3.0, 26.0 if KID else 25.0
I0, I1, I2 = (hexc(h) for h in (('#0f2f3a', '#2f7f8c', '#a6dfe0') if WHO == 'laguna' else ('#18222e', '#4a6072', '#a9c0cf') if STERN else ('#241f5e', '#5a54bd', '#bdb8f6') if KID else ('#0b2f86', '#1f86ff', '#8ff0ff') if ME else ('#4a1a08', '#b85c1a', '#ffc46a')))
wet = mat('iride', '#ffffff', 0.12, 1.0, vc=True); eyew = mat('occhio_bianco', '#ffffff', 0.12, 1.0); glint = mat('riflesso', '#ffffff', 0.2, 0, emit=1.0)
TILT = 3.0 if STERN else 1.6 if ME else 3.4
def almond(ph, k=1.0):
    """contorno della mandorla (dx verso l'esterno, dy): punta morbida agli angoli, quello esterno piu' alto"""
    c, q = math.cos(math.radians(ph)), math.sin(math.radians(ph)); up = q >= 0
    return EA * k * c, EB * k * (math.copysign(abs(q) ** (1.18 if up else 1.3), q) * (1.0 if up else 0.86)) + TILT * c * abs(c)
def inside(dx, dy, k=0.985):
    """riporta un punto dentro la mandorla (l'iride resta coperta dalle palpebre)"""
    x = max(-0.98, min(0.98, dx / EA)); q = math.sqrt(1 - x * x); b = TILT * x * abs(x); return dx, max(b - EB * 0.86 * q ** 1.3 * k, min(b + EB * q ** 1.18 * k, dy))
for s in (() if VERO else (-1, 1)):
    n = '_L' if s > 0 else '_R'; lo0 = s * EO
    lift = lambda dx, dy, e: e + 0.0125 * math.sqrt(max(0, 1 - (dy / EB) ** 2 * 0.9 - (dx / EA) ** 2))
    at = lambda dx, dy, e: surf(EL + dy, lo0 + s * dx, lift(dx, dy, e))
    def disc(name, cx, cy, a, b, e, m, col=None, clip=True, nr=14, na=56):
        rows = []
        for i in range(nr + 1):
            r = max(1e-3, i / nr); rows.append([at(*(inside(cx + a * r * math.cos(t), cy + b * r * math.sin(t)) if clip else (cx + a * r * math.cos(t), cy + b * r * math.sin(t))), e) for t in (2 * math.pi * j / na for j in range(na))])
        o = mesh(name, *grid(rows), m)
        if col:
            ctr = at(cx, cy, e); ex = (surf(EL + cy + b, lo0 + s * cx) - surf(EL + cy, lo0 + s * cx)).length; paint(o, lambda x, y, z: col((V(x, y, z) - ctr).length / ex, (y - ctr.y) / ex))
        return o
    rows = [[at(*(lambda p: (p[0] * r, p[1] * r))(almond(360 * j / 64)), 0.0004) for j in range(64)] for r in (max(1e-3, i / 14) for i in range(15))]; mesh('occhio' + n, *grid(rows), eyew)
    ix, iy = (-0.6 + s * 3.4, 0.6) if STERN else (-1.4, -0.4)      # sguardo di lato
    disc('iride' + n, ix, iy, 9.8, 13.8 if KID else 12.4, 0.0018, wet, lambda r, h: mix(mix(I2, I1, (h + 0.8) / 0.95), I0, max(smooth((r - 0.80) / 0.17), smooth((h - 0.05) / 0.85) * 0.8)))
    disc('pupilla' + n, ix, iy + 0.5, 5.0, 6.7, 0.003, dark)
    gx = -s * 3.6      # luce dalla stessa parte nei due occhi
    disc('riflesso_a' + n, ix + gx, iy + (3.4 if STERN else 5.2), 2.0 if STERN else 3.0, 2.3 if STERN else 3.7, 0.0044, glint, clip=False); disc('riflesso_b' + n, ix - gx, iy - (4.2 if STERN else 5.4), 1.1 if STERN else 1.5, 1.2 if STERN else 1.8, 0.0044, glint, clip=False)
    def edge(ph, k=1.0, off=0.004): dx, dy = almond(ph, k); return surf(EL + dy, lo0 + s * dx, off)
    lash = mat('ciglia', '#2a161c' if KID else '#5a2f14' if ME else '#140c18', 0.3, 0.8); lid = mat('palpebra', '#e88f68' if ME else '#e8956e', 0.4, 0.3)
    sweep('ciglia_piega' + n, [edge(a, 1.17, 0.0005) for a in range(34, 150, 16)], lambda t: 0.0006 + 0.0022 * math.sin(math.pi * t), lid)
    if ME:
        sweep('ciglia' + n, [edge(4, 1.03, 0.006)] + [edge(a) for a in range(16, 172, 14)], lambda t: 0.002 + 0.0068 * math.sin(math.pi * min(1, 0.12 + t * 0.85)), lash)
        sweep('ciglia_sotto' + n, [edge(a, 1.0, 0.002) for a in range(-150, -20, 20)], lambda t: 0.0008 + 0.0018 * math.sin(math.pi * t), lash)
    else:
        sweep('ciglia' + n, [edge(12, 1.42, 0.022), edge(9, 1.2, 0.013), edge(10, 1.04, 0.007)] + [edge(a) for a in range(22, 176, 13)], lambda t: 0.0008 + 0.0098 * max(0, math.sin(math.pi * min(1, t * 0.86 + 0.06))) ** 0.9, lash)
        for a, l in ((30, 1.40), (47, 1.34), (64, 1.27)): sweep('ciglio' + n, [edge(a, 0.98), edge(a - 3, 1.16, 0.013), edge(a - 7, l, 0.026)], lambda t: 0.0068 * (1 - t) ** 0.8 + 0.0008, lash)
        sweep('ciglia_sotto' + n, [edge(a, 1.0, 0.002) for a in range(-140, -4, 17)], lambda t: 0.0006 + 0.0028 * t, lash)
    by = 22.5 if ME else 23.5
    if not STERN: sweep('sopracciglio' + n, [surf(by + d_, s * l_, 0.005) for d_, l_ in (((0.0, 17), (2.6, 23), (3.2, 30), (0.6, 38)) if KID else ((-2.0, 12), (2.4, 21), (3.2, 29), (-1.0, 39)))], lambda t: 0.0028 + (0.0040 if KID else 0.0098 if ME else 0.0066) * max(0, math.sin(math.pi * (0.2 + 0.78 * t))) ** 0.8, mat('sopracciglia', ('#c2566e' if os.environ.get('MIR') == 'rosa' else '#6a55b8') if KID else '#c57a1d' if ME else '#1d1224', 0.4, 0.5), wide=0.75, normal=out)
if STERN:
    for s in (-1, 1): sweep('sopracciglio' + ('_L' if s > 0 else '_R'), [surf(11.5, s * 8, 0.006), surf(15.0, s * 18, 0.009), surf(19.5, s * 30, 0.009), surf(19.0, s * 41, 0.004)], lambda t: 0.003 + 0.0085 * max(0, math.sin(math.pi * (0.22 + 0.76 * t))) ** 0.8, mat('sopracciglia', '#e9e4d4' if WHO == 'impiegato' else '#4a2f1c', 0.4, 0.5), wide=0.75, normal=out)
# ------------------------------------------------------------ bocca
if VERO: exec(compile(open(os.path.join(HERE, 'ritratti.py'), encoding='utf-8').read(), 'ritratti.py', 'exec'))
elif STERN:   # bocca chiusa e seria
    w = 9.5 if WHO == 'impiegato' else 7.0; sweep('bocca', [surf(-30.5 - 0.9 * u * u, w * u, 0.0012) for u in (-1, -0.6, -0.2, 0.2, 0.6, 1)], lambda t: 0.0018 + 0.0034 * math.sin(math.pi * t), mat('bocca', '#8f4030', 0.4, 0.4))
elif ME:   # sorriso aperto
    top = lambda u: -25.5 + 3.2 * u * u; dep = lambda u: (15.5 if KID else 10.5) * math.sqrt(max(0, 1 - abs(u) ** 2.4))
    def mouth(name, a, b, off, m, k=1.0, N=36): return mesh(name, *grid([[surf(top(u) - dep(u) * lerp(a, b, j / 8), 13.5 * u, off) for u in (k * (2 * i / N - 1) for i in range(N + 1))] for j in range(9)], False), m)
    mouth('bocca', 0, 1, 0.0012, mat('bocca', '#8c1428', 0.35, 0.6)); mouth('denti', 0.0, 0.14 if KID else 0.3, 0.0026, white, 0.86 if KID else 0.9)
    patch('lingua', -36.8 if KID else -33.2, 0, 7.6 if KID else 6.2, 4.0 if KID else 2.6, 0.0024, mat('lingua', '#ff6b7c', 0.3, 0.8), 0.003)
    ln = [surf(top(u), 13.5 * u, 0.0015) for u in (i / 6 - 1 for i in range(13))]; bt = [surf(top(u) - dep(u), 13.5 * u, 0.0015) for u in (1 - i / 6 for i in range(1, 12))]
    sweep('labbra', ln + bt + [ln[0]], 0.0032, mat('labbra', '#d9654f', 0.35, 0.6), res=4)
else:    # labbra rosse sorridenti
    lip = mat('labbra', '#e3122f', 0.14, 1.0); y = lambda u: -28 + 3.4 * u * u
    for s in (-1, 1): sweep('labbro_sup', [surf(y(u) + 1.6 * math.sin(math.pi * min(1, abs(u) * 1.15 + 0.22)), s * 9.5 * u, 0.002) for u in (1, 0.75, 0.5, 0.25, 0.0)], lambda t: 0.0022 + 0.0062 * math.sin(math.pi * (0.05 + 0.62 * t)), lip)
    sweep('labbro_inf', [surf(y(u) - 2.3 * (1 - u * u), 8.6 * u, 0.002) for u in (-1, -0.6, -0.3, 0, 0.3, 0.6, 1)], lambda t: 0.002 + 0.0085 * math.sin(math.pi * t), lip)

# ------------------------------------------------------------ capelli
def cap(line, off, full=False):
    N, M = 96, 28; rows = []
    for j in range(M + 1): rows.append([surf(lerp(line(lo), 89.5, (j / M) ** 0.9), lo, off if full else off * smooth(j / M * 4) + 0.010) for lo in (-180 + 360 * i / N for i in range(N))])
    for j in range(M, -1, -1): rows.append([surf(lerp(line(lo), 89.5, (j / M) ** 0.9), lo, -0.02) for lo in (-180 + 360 * i / N for i in range(N))])
    return mesh('c', *grid(rows + [rows[0]]))
def lock(pts, r, wide=1.5, tip=0.03): return sweep('l', pts, lambda t: r * (0.7 + 0.45 * math.sin(math.pi * min(1, t * 1.25))) * max(tip, (1 - smooth((t - 0.5) / 0.5)) ** 0.8), None, wide, out)
hairm = mat('capelli', '#ffffff', 0.50 if HAIR in ('ricci', 'cresta') else 0.42 if HAIR == 'corto' else 0.38 if HAIR in ('trecce', 'sotto', 'raccolti') else 0.33 if HAIR in ('onda', 'falena', 'rovi', 'alba', 'arciere') else 0.27, 0.12 if HAIR in ('ricci', 'cresta') else 0.25 if HAIR == 'corto' else 0.35 if HAIR in ('trecce', 'sotto', 'raccolti') else 0.50 if HAIR in ('onda', 'falena', 'rovi', 'alba', 'arciere') else 0.75, vc=True)
def hl(tab): return lambda lo: next(lerp(a[1], b[1], smooth((abs(lo) - a[0]) / (b[0] - a[0]))) for a, b in zip(tab, tab[1:]) if abs(lo) <= b[0])
exec(compile(open(os.path.join(HERE, 'capelli.py'), encoding='utf-8').read(), 'capelli.py', 'exec'))

# ------------------------------------------------------------ corpo
sd = lambda s: '_L' if s > 0 else '_R'
sweep('collo', [(0, 0.90, -0.01), (0, 1.02, -0.005)], 0.068, skin)
def arm(s, m=skin):
    A = [sweep('a', [(s * 0.13, 0.905, 0), (s * 0.235, 0.80, -0.012), (s * 0.31, 0.69, 0.0), (s * 0.348, 0.585, 0.04)], (0.048, 0.039))]
    W = V(s * 0.352, 0.575, 0.045); D = V(s * 0.16, -1, 0.25).normalized(); F = V(0, 0.25, 1).normalized(); I = V(-s, 0, 0)
    A.append(ell('p', W + D * 0.036, (0.034, 0.05, 0.046), rot=(-0.25, 0, s * 0.16)))
    for j in range(4):
        f = (j - 1.5) * 0.0225; L = (0.05, 0.057, 0.054, 0.043)[j]; b = W + D * 0.07 - F * f
        A.append(sweep('d', [b, b + D * L * 0.6, b + D * L * 0.95 + I * 0.018, b + D * L * 0.9 + I * 0.034], (0.0165, 0.0145), n=12))
    b = W + D * 0.02 + F * 0.036; A.append(sweep('d', [b, b + F * 0.026 + D * 0.02 + I * 0.006, b + F * 0.03 + D * 0.05 + I * 0.014], (0.0185, 0.0155), n=12))
    return fuse('braccio' + sd(s), A, 0.005, 9, m)
for s in (-1, 1): arm(s, mat('tuta_lucida', '#2f2560' if WHO == 'felina' else '#15131c', 0.16, 1.0) if WHO in ('felina', 'diavoletta') else mat('tuta_bianca', '#f7f9ff', 0.25, 0.8) if WHO == 'astronauta' else mat('guanti_lana', '#dca03e', 0.75, 0.05) if WHO == 'impiegato' else skin)
def cuff(name, c, r, th, m, d): # anello orientato lungo la direzione d
    q = V(0, 1, 0).rotation_difference(V(*d).normalized()).to_euler(); return torus(name, c, r, r, th, m, q)

def shoe(s, upper, accent, kind='sneaker', h=0.3, sole=None):
    c, sn = math.cos(s * 0.16), math.sin(s * 0.16); B = V(s * 0.102, 0, 0.0)
    P = [fuse('scarpa', [ell('a', (0, 0.092, -0.05), (0.064, 0.068, 0.062)), ell('b', (0, 0.08, 0.02), (0.066, 0.056, 0.09)), ell('c', (0, 0.075, 0.09), (0.079, 0.055, 0.072)), sweep('d', [(0, 0.10, -0.035), (0, 0.15, -0.035)], 0.056)], 0.006, 6, upper)]
    ol = lambda k, y: [V(math.cos(a) * lerp(0.069, 0.088, smooth((math.sin(a) + 1) / 2)) * k, y, 0.028 + math.sin(a) * 0.148 * k) for a in (2 * math.pi * j / 56 for j in range(56))]
    P.append(mesh('suola', *grid([ol(k, y) for k, y in ((0.001, 0), (0.9, 0), (0.97, 0.006), (1, 0.016), (1, 0.034), (0.97, 0.044), (0.9, 0.049), (0.001, 0.05))]), sole or white))
    if kind == 'boot': P += [sweep('gambale', [(0, 0.09, -0.035), (0, h * 0.6, -0.022), (-s * 0.004, h - 0.013, -0.004)], (0.062, 0.069), upper), torus('risvolto_stivale', (-s * 0.004, h, -0.004), 0.066, 0.066, 0.0165, accent)]
    if kind != 'sneaker': return turn(P, s, c, sn, B)
    P.append(mesh('riga_suola', *grid([ol(k, y) for k, y in ((0.98, 0.019), (1.012, 0.021), (1.012, 0.029), (0.98, 0.031))]), accent))
    P.append(ell('puntale', (0, 0.058, 0.122), (0.073, 0.042, 0.049), white)); P.append(torus('collarino', (0, 0.156, -0.035), 0.053, 0.053, 0.014, accent))
    for k in range(3): z = 0.018 + 0.026 * k; y = 0.139 - 0.0085 * k * k * 0.8 - 0.003 * k; P.append(sweep('laccio', [(-0.034, y - 0.012, z), (0, y, z), (0.034, y - 0.012, z)], 0.0072, white))
    for x in (-1, 1): P.append(sweep('fascia', [(x * 0.052, 0.12, 0.012), (x * 0.069, 0.088, -0.012), (x * 0.068, 0.058, -0.045)], 0.0085, accent, 1.8, (x, 0, 0)))
    turn(P, s, c, sn, B)
def turn(P, s, c, sn, B):
    for o in P:
        o.name += sd(s)
        for v in o.data.vertices: x, z = v.co.x, -v.co.y; v.co.x, v.co.y = x * c + z * sn + B.x, -(z * c - x * sn + B.z)
for s in ((-1, 1) if BASE else ()):
    shoe(s, mat('scarpa', '#1e6fff' if ME else '#ff3f7f', 0.25, 0.9), mat('scarpa_dettagli', '#ffc21c' if ME else '#ffffff', 0.25, 0.9))
    sweep('gamba' + sd(s), [(s * 0.088, 0.45, 0), (s * 0.095, 0.30, 0.008), (s * 0.1, 0.13, -0.032)], (0.062, 0.05), skin)
    sweep('calza' + sd(s), [(s * 0.099, 0.205, -0.014), (s * 0.1, 0.14, -0.032)], (0.0595, 0.0535), white, cap=False); cuff('calza_bordo' + sd(s), (s * 0.099, 0.206, -0.0145), 0.0555, 0.0085, white, (s * 0.005, -0.165, -0.04))

if not BASE: exec(compile(open(os.path.join(HERE, 'costumi.py'), encoding='utf-8').read(), 'costumi.py', 'exec'))
elif ME:
    tee = mat('maglia', '#fffdf6', 0.42, 0.25)
    A = [lathe('t', [(0.001, 0.545), (0.10, 0.545), (0.163, 0.553), (0.17, 0.60), (0.166, 0.70), (0.157, 0.82), (0.135, 0.92), (0.085, 0.965), (0.001, 0.975)], sz=0.84)]
    for s in (-1, 1): A.append(sweep('m', [(s * 0.09, 0.90, 0), (s * 0.155, 0.872, -0.004), (s * 0.204, 0.823, -0.008)], (0.066, 0.075)))      # la manica finisce prima del gomito: cosi' non si strappa quando lo piega
    t = fuse('maglia', A, 0.0075, 7, tee); TB = bvh(t);
    import bmesh
    for s in (-1, 1):      # la pelle sotto la manica non si vede: tolta, cosi' non buca la maglietta quando il braccio si muove
        o_ = bpy.data.objects['braccio' + sd(s)]; bm = bmesh.new(); bm.from_mesh(o_.data); S_ = Vector((s * 0.13, 0, 0.905)); d_ = Vector((s * 0.105, 0.012, -0.105)).normalized()
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if (v.co - S_).dot(d_) < 0.084], context='VERTS'); bm.to_mesh(o_.data); bm.free()
    hem = mat('bordi_maglia', '#1e6fff', 0.35, 0.5)
    for s in (-1, 1): cuff('bordo_manica' + sd(s), (s * 0.223, 0.803, -0.010), 0.069, 0.0125, hem, (s * 0.7, -0.72, 0))
    torus('colletto', (0, 0.957, 0.008), 0.083, 0.076, 0.0135, hem, (0.16, 0, 0))
    if V1.endswith('.blend'):
        with bpy.data.libraries.load(V1) as (src, dst): dst.materials = [n for n in src.materials if n.startswith('maglia')][:1]   # stampa originale: cane bernese e calopsita
        img = next(n.image for n in dst.materials[0].node_tree.nodes if n.type == 'TEX_IMAGE'); bpy.data.materials.remove(dst.materials[0])
    else: img = bpy.data.images.load(os.path.abspath(V1)); img.pack()      # la stessa stampa come immagine
    img.name = 'stampa_maglia'
    nt = tee.node_tree; ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = img; ti.location = (-400, 200); nt.links.new(ti.outputs[0], next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'])
    ti.extension = 'EXTEND'; uv = t.data.uv_layers.new(name='UVMap'); q_ = lambda x: min(0.997, max(0.003, x)); LS = 0.270      # la stampa e' larga 27 cm
    for p in t.data.polygons:
        front = p.center.y < -0.02
        for l in p.loop_indices: v = t.data.vertices[t.data.loops[l].vertex_index].co; uv.data[l].uv = (q_(0.5 + v.x / LS), q_(0.5 + (v.z - 0.772) / LS)) if front else (0.012, 0.988)
    jeans = mat('pantaloncini', '#2450c8', 0.4, 0.35)
    B = [ell('b', (0, 0.535, 0), (0.158, 0.085, 0.132))] + [sweep('g', [(s * 0.077, 0.53, 0), (s * 0.09, 0.375, 0.004)], (0.08, 0.09)) for s in (-1, 1)]; fuse('pantaloncini', B, 0.0075, 6, jeans)
    for s in (-1, 1): cuff('risvolto' + sd(s), (s * 0.0915, 0.318, 0.005), 0.077, 0.0165, mat('risvolto', '#5b8cff', 0.4, 0.35), (s * 0.08, -1, 0))
    def chest(x, y, off=0.0): h = TB.ray_cast(G((x, y, 1)), G((0, 0, -1)))[0]; return V(h.x, h.z, -h.y + off)
    for i in range(17):
        q = math.pi * (0.04 + 0.92 * i / 16); p = V(math.cos(q) * 0.098, 0, 0); y = 0.955 - 0.042 * math.sin(q)
        ell('conchiglia', chest(p.x, y, 0.006), (0.0125, 0.0105, 0.0105), mat('perla_%d' % (i % 3), ('#fff3dc', '#ff9d5c', '#5fd9d2')[i % 3], 0.18, 1), seg=16)
else:
    grey = mat('abito', '#8d93b8', 0.32, 0.7); cream = mat('crema', '#fff4dc', 0.35, 0.5); lil = mat('piuma_lilla', '#b9bfe6', 0.32, 0.7)
    d = lathe('abito', [(0.001, 0.55), (0.12, 0.555), (0.148, 0.60), (0.128, 0.69), (0.136, 0.78), (0.142, 0.86), (0.118, 0.93), (0.075, 0.965), (0.001, 0.975)], grey, sz=0.84); TB = bvh(d)
    def chest(x, y, off=0.0): h = TB.ray_cast(G((x, y, 1)), G((0, 0, -1)))[0]; return V(h.x, h.z, -h.y + off)
    mesh('pettorina', *grid([[chest(r * 0.078 * math.cos(q), 0.79 + r * 0.10 * math.sin(q), 0.0005 + 0.006 * math.sqrt(max(0, 1 - r * r))) for q in (2 * math.pi * j / 40 for j in range(40))] for r in (max(0.001, i / 10) for i in range(11))]), cream)
    for y in (0.845, 0.80, 0.755): ell('bottone', chest(0, y, 0.008), (0.0105, 0.0105, 0.007), gold, seg=20)
    for s in (-1, 1):
        ell('manica' + sd(s), (s * 0.172, 0.875, -0.002), (0.078, 0.07, 0.076), mat('manica', '#f6f4ff', 0.3, 0.7), (0, 0, s * 0.75)); cuff('polsino' + sd(s), (s * 0.217, 0.822, -0.008), 0.05, 0.0105, gold, (s * 0.7, -0.72, 0))
        for k in range(4): sweep('ala' + sd(s), [(s * 0.03, 0.87 - 0.02 * k, -0.115), (s * (0.12 + 0.01 * k), 0.90 - 0.045 * k, -0.17), (s * (0.235 - 0.03 * k), 0.90 - 0.085 * k, -0.20)], lambda t: 0.006 + 0.02 * math.sin(math.pi * (0.1 + 0.75 * t)), (cream, lil, grey, lil)[k], 1.7, (0, 0, 1))
    for i in range(22): q = 2 * math.pi * i / 22; ell('ruches', (math.cos(q) * 0.108, 0.94 + (0.008 if i % 2 else -0.006) - 0.022 * max(0, math.sin(q)), 0.005 + math.sin(q) * 0.098), (0.023, 0.017, 0.023), yellow, seg=18)
    bz = 0.125
    for s in (-1, 1):
        fuse('fiocco' + sd(s), [ell('f', (s * 0.042, 0.905, bz), (0.041, 0.028, 0.018), rot=(0, 0, s * 0.35))], 0.005, 1, orange); sweep('nastro' + sd(s), [(s * 0.008, 0.895, bz), (s * 0.026, 0.865, bz + 0.004), (s * 0.034, 0.832, bz + 0.008)], (0.007, 0.0125), orange, 1.5, (0, 0, 1))
    st = [(math.cos(q) * r, 0.905 + math.sin(q) * r) for i in range(10) for q, r in ((math.pi / 2 + i * math.pi / 5, 0.0115 if i % 2 else 0.024),)]; z0 = bz + 0.02
    mesh('stella', [(0, 0.905, z0 + 0.014)] + [(x, y, z0) for x, y in st] + [(0, 0.905, z0 - 0.01)], [(0, 1 + i, 1 + (i + 1) % 10) for i in range(10)] + [(11, 1 + (i + 1) % 10, 1 + i) for i in range(10)], gold).data.shade_flat()
    torus('fascia_vita', (0, 0.68, 0), 0.129, 0.109, 0.016, orange); torus('cintura', (0, 0.702, 0), 0.13, 0.11, 0.0075, gold)
    for tier, (n, L, y0, r0, m, w) in enumerate(((16, 0.165, 0.665, 0.10, cream, 1.9), (15, 0.125, 0.672, 0.108, lil, 1.9), (14, 0.085, 0.678, 0.114, yellow, 1.9))):   # gonna di piume a tre strati
        for i in range(n):
            q = 2 * math.pi * (i + 0.5 * tier) / n; e = V(math.cos(q), 0, math.sin(q) * 0.88); P0 = e * r0 + V(0, y0, 0)
            sweep('gonna_%d' % tier, [P0, P0 + e * L * 0.5 + V(0, -L * 0.42, 0), P0 + e * L * 0.78 + V(0, -L * 0.95, 0)], lambda t: 0.007 + 0.0125 * math.sin(math.pi * (0.12 + 0.62 * t)), m, w, e + V(0, 0.7, 0), n=12, res=5)
    B = [ell('b', (0, 0.555, 0), (0.135, 0.08, 0.115))] + [sweep('g', [(s * 0.072, 0.54, 0), (s * 0.085, 0.42, 0.004)], (0.074, 0.08)) for s in (-1, 1)]; fuse('culotte', B, 0.0075, 6, cream)
    for s in (-1, 1): cuff('bordo_culotte' + sd(s), (s * 0.087, 0.368, 0.004), 0.066, 0.0125, yellow, (s * 0.1, -1, 0))

CLOTH = ('maglia', 'pantaloncini', 'pantaloni', 'abito', 'culotte', 'giacca', 'busto', 'camicia', 'tunica', 'vestito', 'kimono', 'tonaca', 'casacca', 'corpetto', 'gilet', 'mantello', 'tuta', 'manica', 'gonna')
for o in list(bpy.context.scene.objects):
    if o.type == 'MESH' and o.name.startswith(CLOTH) and not o.name.startswith('gonna_') and not o.get('liscio') and len(o.data.vertices) > 2500: folds(o, 0.006, len(o.name))
if KID and not PILOTA:        # bimba: corpo piu' piccolo sotto una testa grande; i pezzi che si muovono nel gioco hanno il loro perno
    kk = 0.74; mid = lambda o: sum((v.co.z for v in o.data.vertices), 0) / len(o.data.vertices)
    for o in list(bpy.context.scene.objects):
        if o.type != 'MESH': continue
        n = o.name; hd = (mid(o) > 1.03 or n.startswith('capelli')) and n != 'collo'; eye = n.startswith(('occhio_', 'iride', 'pupilla', 'riflesso', 'ciglia', 'ciglio'))
        o['pezzo'] = 'occhi' if eye else 'testa' if hd else 'braccio' + n.split('.')[0][-2:] if n.startswith(('braccio', 'manica')) else 'gambe' if n.startswith(('gamba', 'calza', 'scarpa', 'suola')) else ''
        o['peso'] = o.get('peso') or (2.2 if n.startswith(('testa', 'capelli', 'basco')) else 1.0)
        for v in o.data.vertices: v.co = v.co + Vector((0, 0, 0.985 * kk - 0.985)) if hd else v.co * kk
    dy = 0.985 * (kk - 1)
    for n, p in (('testa', (0, 0.985 + dy, 0)), ('occhi', (0, C.y + dy - 0.012, 0.2)), ('braccio_L', (0.135 * kk, 0.89 * kk, 0)), ('braccio_R', (-0.135 * kk, 0.89 * kk, 0)), ('gambe', (0, 0.5 * kk, 0))): e = bpy.data.objects.new('perno_' + n, None); e.empty_display_size = 0.02; e.location = G(p); bpy.context.scene.collection.objects.link(e)
col, lo, hi = gather('modello_mirtilla' if KID and not PILOTA else 'personaggio_' + WHO)
c, r, cam = studio(lo, hi, {'maga': '#ffc84a', 'gattina': '#5fd3e8', 'piratessa': '#3fc9d6', 'kimono': '#8fd6a8', 'fata': '#ffa6cf', 'astronauta': '#5a6cf0', 'guerriera': '#f7d9bb', 'monaca': '#dfeccb', 'felina': '#ffb43a', 'diavoletta': '#ffc0a0', 'dama': '#d8a0e0', 'mezzanotte': '#b9b4ec', 'mirtilla': '#ffdcb4', 'comandante': '#c9e4ee', 'impiegato': '#c6dff0', 'stregone': '#c3cdf0', 'elfo': '#f0dcba', 'falena': '#d9cdea', 'rovi': '#cfe2d3', 'alba': '#ffe2d2', 'laguna': '#b9e2e8'}.get(WHO, '#35b6f2' if ME else '#ff8fb8'))
bpy.context.scene.render.resolution_percentage = int(os.environ.get('PERC', '100'))
if os.environ.get('RENDER') != '0':
    if os.environ.get('RENDER') != 'volto':      # RENDER=volto: solo il viso, per provare in fretta
        ST_ = [o for o in bpy.data.collections['Studio'].objects if o != cam]; giro_ = lambda: [(setattr(o, 'location', Vector((2 * c.x - o.location.x, 2 * c.y - o.location.y, o.location.z)) if o.type == 'LIGHT' else o.location), setattr(o.rotation_euler, 'z', o.rotation_euler.z + math.pi)) for o in ST_]
        giro_(); shot(cam, c, (0.42, 1, 0.14), r * 4.5, os.path.join(RD, WHO + '_retro.png'), (1400, 1960)); giro_()      # da dietro: fondale e luci girano insieme a noi
        shot(cam, c, (-0.42, -1, 0.12), r * 4.5, os.path.join(RD, WHO + '_fronte.png'), (1400, 1960))
    if os.environ.get('VOLTO'): c2 = Vector(c); c2.z = lo[2] + (hi[2] - lo[2]) * (0.79 if ME else 0.735); shot(cam, c2, (-0.16, -1, 0.03), r * 2.05, os.path.join(RD, WHO + '_volto.png'), (1000, 1000)); ME and shot(cam, c2, (-0.80, -1, 0.04), r * 2.05, os.path.join(RD, WHO + '_trequarti.png'), (1000, 1000))
save(OUT); print('RISULTATO', WHO, 'mesh', len(col.objects), 'facce', sum(len(o.data.polygons) for o in col.objects if o.type == 'MESH'), 'minZ', round(lo.z, 3), 'alt', round(hi.z, 2))