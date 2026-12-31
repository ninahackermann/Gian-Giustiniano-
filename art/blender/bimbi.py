"""Hansel e Gretel per la pista «Marzapane»: lui col cappello di feltro, le bretelle rosse e la pagnotta da sbriciolare; lei con le trecce, il grembiule e il cestino.
La fiaba e' dei Grimm (libera); il disegno e' nostro. Viso fatto con lo stesso sistema dei piloti (personaggi.py, volti.py, ritratti.py) ma da bambini: guance piene, occhi grandi, nasino.
Esce una pelle sola con le ossa per ognuno: nel gioco li muove game/bimbi.js.
blender --background --python bimbi.py -- hansel|gretel cartella   (scrive cartella/<chi>.npz e le foto; quando ci sono tutti e due scrive cartella/bimbi.bin)"""
import sys, os
QUI = os.path.dirname(os.path.abspath(__file__)); CHI, FUORI = sys.argv[sys.argv.index('--') + 1:][:2]; LUI_ = CHI == 'hansel'
sys.argv = ['blender', '--', 'maga', FUORI, FUORI]; sys.path.insert(0, QUI); t = open(QUI + '/personaggi.py', encoding='utf-8').read().replace('\r', '')
COM = dict(zig=.006, masc=.052, lato=.036, mento=.012, naso=.082, nw=.074, nla=-.250, ponte=.006, lar=1.02, alt=1.01, guance=.060, EL=-6.2, EO=25.4, low=.82, ombra=('#e39a80', .08), coda=(.9, .5), lent=0, sto=0)
MIO = {'maga': dict(COM, SK='#f2b991', EA=12.4, EB=11.6, tilt=.2, iris=10.2, iy=.2, ix=-.3, I=('#2a1a08', '#7c5a24', '#d9b45e'), lash='#4a2c18', lid='#c9805c', brow='#7a4a26',
        B=((15.0, 10.5), (17.6, 16), (19.2, 24), (18.2, 32), (15.4, 38)), bt=.0058, bw=1.8, folte=.02, gote=('#ff7a62', .58, -26, 41, 8.5, 12), W=14.6, YB=-31.4, sor=5.4, su=1.5, giu=2.2, col='#d06a58', luc=(.35, .5), aperta=7.4, spesse=.8) if LUI_ else
       dict(COM, SK='#fbcdb0', EA=13.2, EB=12.2, tilt=.9, iris=10.9, iy=.2, ix=-.3, I=('#0f2c4a', '#3f8fd0', '#b4e4fb'), lash='#5a3420', lid='#d98c74', brow='#c08a3a',
        B=((16.6, 11.5), (19.0, 17), (20.0, 24), (18.6, 31), (15.8, 37)), bt=.0042, bw=1.6, folte=.42, gote=('#ff6f74', .62, -26, 41, 8.5, 12), W=13.2, YB=-31.2, sor=5.0, su=1.8, giu=2.5, col='#e0606a', luc=(.28, .7), aperta=6.4)}
t = t.replace("VO = dict(", "VOLTI.update(MIO)\nVO = dict(", 1); __file__ = QUI + '/personaggi.py'; exec(compile(t[:t.index("# ------------------------------------------------------------ capelli")], 'personaggi.py', 'exec'))
import json, numpy as np, bmesh
from comune import _principled
from mathutils import noise
PZ = {}      # nome oggetto -> (a quali ossa va, quanto brilla)
tinta = lambda o, f: (o.data.color_attributes.get('Col') and o.data.color_attributes.remove(o.data.color_attributes['Col']), paint(o, f), o)[2]
num = lambda x, y, z, k: noise.noise(V(x, y, z) * k)
sc = bpy.context.scene; sd = lambda s: '_L' if s > 0 else '_R'
def togli(o): bpy.data.objects.remove(o)
def spesso(o, th, off=0): mo = o.modifiers.new('s', 'SOLIDIFY'); mo.thickness = th; mo.offset = off; bake(o); return o
vm = lambda n, r, c=.1: mat(n, '#ffffff', r, c, vc=True)
stoffa, cuoiom, feltro, pelo, lana, crosta = vm('stoffa', .8), vm('cuoio_', .5, .3), vm('feltro', .92, .0), vm('capelli', .36, .5), vm('lana', .9, .0), vm('crosta', .7, .1)
hl_ = lambda T_, a: next(lerp(p[1], q[1], smooth((a - p[0]) / (q[0] - p[0]))) for p, q in zip(T_, T_[1:]) if a <= q[0] + 1e-6)
def cap(tab, off, m):      # la calotta: fin dove arrivano i capelli, da davanti (0) a dietro (180)
    N, M = 72, 20; rows = []
    for j in range(M + 1): rows.append([surf(lerp(hl_(tab, abs(lo)), 89.5, (j / M) ** .9), lo, off * smooth(j / M * 4) + .008) for lo in (-180 + 360 * i / N for i in range(N))])
    for j in range(M, -1, -1): rows.append([surf(lerp(hl_(tab, abs(lo)), 89.5, (j / M) ** .9), lo, -.02) for lo in (-180 + 360 * i / N for i in range(N))])
    return mesh('c', *grid(rows + [rows[0]]), m)
def lock(P, r, wide=1.5, tip=.05): return sweep('l', P, lambda t: r * (.7 + .45 * math.sin(math.pi * min(1, t * 1.25))) * max(tip, (1 - smooth((t - .5) / .5)) ** .8), None, wide, out)
import random
for o in list(sc.objects):
    if o.name.startswith(('labbro', 'bocca', 'denti')): togli(o)
BY, BW, BD = (-26.5, 14.2, 11.6) if LUI_ else (-26.0, 12.4, 13.4); top = lambda u: BY + 3.4 * u * u; dep = lambda u: BD * math.sqrt(max(0, 1 - abs(u) ** 2.3))
def bocca_(n, a, b, off, m, k=1.0, u0=-1, u1=1, N=26, J_=6): return mesh(n, *grid([[surf(top(u) - dep(u) * lerp(a, b, j / J_), BW * u, off) for u in (k * lerp(u0, u1, i / N) for i in range(N + 1))] for j in range(J_ + 1)], False), m)
SOPRA = .0062      # la testa nel gioco ha meno punti: bocca e lentiggini stanno un pelo piu' su
bocca_('bocca', 0, 1, SOPRA, mat('bocca_dentro', '#8a1c2c', .35, .5)); LB = mat('labbra_', '#cf6f58' if LUI_ else '#e07a72', .4, .4)
if LUI_: bocca_('denti', 0, .34, SOPRA + .0016, white, .90, -1, -.02, 12, 3); bocca_('denti', 0, .34, SOPRA + .0016, white, .90, .20, 1, 10, 3)      # gli manca un dentino
else: bocca_('denti', 0, .24, SOPRA + .0016, white, .88, -1, 1, 20, 3)
patch('lingua', BY - BD * .80, 0, BW * .54, BD * .25, SOPRA + .0012, mat('lingua', '#ff7d86', .3, .7), .003)
ln = [surf(top(u), BW * u, SOPRA) for u in (i / 7 - 1 for i in range(15))]; bt_ = [surf(top(u) - dep(u), BW * u, SOPRA) for u in (1 - i / 7 for i in range(1, 14))]; sweep('labbra', ln + bt_ + [ln[0]], .0048, LB, n=8, res=2)
LN = random.Random(4); L_ = [patch('lentiggini', -20.5 + LN.uniform(-1.8, 1.8) - .04 * lo, s * (lo + LN.uniform(-1.4, 1.4)), r, r, .0052, mat('lentiggini_', '#c07a50', .5, .2), 0, None, 2, 7) for s in (-1, 1) for lo, r in (((13, .55), (17, .72), (21, .5), (25, .75), (29, .6)) if LUI_ else ((17, .5), (21, .6), (25, .5)))]
for s in (-1, 1): sweep('bocca_piega', [surf(top(1) + d, s * (BW + e), .0006) for d, e in ((2.6, .4), (.6, 1.7), (-1.6, 1.5))], lambda t: .0005 + .0020 * math.sin(math.pi * t), lid)
# ================= LE ORECCHIE (di lui; quelle di lei stanno sotto i capelli) =================
if LUI_:
    for s in (-1, 1):
        c0 = surf(-9, s * 91, .008); su, ind, fu = V(0, 1, 0), V(-s * .30, 0, -1).normalized(), V(s, 0, -.30).normalized(); q = lambda a, b, f: c0 + (ind * a + su * b + fu * f) * 1.05
        orlo = [q(.004, -.046, .012), q(-.016, -.010, .012), q(-.012, .034, .016), q(.010, .058, .020), q(.036, .048, .026), q(.047, .016, .028), q(.040, -.020, .026), q(.020, -.046, .020)]
        o = fuse('orecchio' + sd(s), [ell('e', q(.014, .004, .004), (.014, .058, .037), rot=(0, s * .30, 0)), ell('e', q(.012, -.048, .014), (.013, .017, .016)), sweep('e', orlo, lambda t: .010, None, 1.0, None, 10, 5)], .0042, 2, skin)
        tinta(o, lambda x, y, z: mix(sk, hexc('#d0603f'), .70 * math.exp(-((V(x, y, z) - q(.012, .010, .014)).length / .022) ** 2))); PZ[o.name] = ('testa', .25)
# ================= I CAPELLI =================
def dipingi(o, a, b, c3, r0): a, b, c3 = hexc(a), hexc(b), hexc(c3); return tinta(o, lambda x, y, z: mix(mix(a, b, smooth((out((x, y, z)).length - r0) / .045)), c3, .75 * smooth((out((x, y, z)).length - r0 - .055) / .045) + .10 * num(x, y * .3, z, 34)))
if LUI_:      # castano chiaro, arruffati: spuntano sotto il cappello
    S = [cap([(0, 40), (40, 34), (66, 14), (86, 4), (104, -8), (130, -24), (180, -28)], .030, pelo)]
    for k, (l0, l1, e) in enumerate(((30, 38, 17), (20, 24, 10), (8, 8, 15), (-4, -10, 8), (-16, -27, 13), (-28, -42, 9))): S.append(lock([surf(72, l0 * .6, .035), surf(52, l0, .058), surf(e + 17, lerp(l0, l1, .6), .058), surf(e, l1 - 5, .030)], .034, 1.5))
    for s in (-1, 1):
        S += [lock([surf(60, s * 44, .034), surf(36, s * 58, .056), surf(10, s * 66, .046), surf(-7 - 3 * (s > 0), s * 69, .026)], .032, 1.5), lock([surf(56, s * 66, .034), surf(30, s * 78, .054), surf(4, s * 77, .040), surf(-13, s * 75, .022)], .030, 1.5)]
        for a, e in ((104, -6), (120, -26), (138, -22)): S.append(lock([surf(50, s * a, .034), surf(18, s * a, .058), surf(e + 10, s * (a + 2), .058), surf(e, s * (a + 7), .050)], .043, 1.5))
    for a, e in ((156, -33), (172, -27), (188, -35), (204, -29)): S.append(lock([surf(46, a, .034), surf(14, a, .058), surf(e + 12, a + 3, .056), surf(e, a + 9, .050)], .043, 1.5))
    # il cappello di feltro verde: la cupola con la piega, la tesa che si alza dietro, il cordone e la penna
    HC, HR = C + V(0, .118, -.030), Vector((math.radians(-13), 0, math.radians(5))).copy(); import mathutils; RH = mathutils.Euler(HR, 'XYZ').to_matrix(); dove = lambda x, y, z: HC + RH @ V(x, y, z)
    def tesa(a, r): su = .030 + .060 * smooth((-math.cos(a) - .1) / .9) + .022 * abs(math.sin(a)) ** 3 - .014 * smooth((math.cos(a) - .3) / .7); e = smooth((r - .30) / .12); return dove(r * math.sin(a) * .99, .008 + su * e, r * math.cos(a) * 1.06)
    an = [2 * math.pi * i / 64 for i in range(64)]; R_ = [[tesa(a, r) + V(0, dy, 0) for a in an] for r, dy in ((.268, .012), (.300, .012), (.335, .011), (.372, .009), (.392, .004), (.394, -.002), (.386, -.007), (.350, -.006), (.305, -.004), (.262, -.004))]
    o = mesh('tesa', *grid(R_), feltro); vd = lambda x, y, z: mix(hexc('#2f6b45'), hexc('#4f9563'), .45 + .5 * num(x, y, z, 26)); tinta(o, vd); PZ['tesa'] = ('testa', .04)
    pr = [(.296, .0), (.295, .05), (.287, .10), (.268, .155), (.235, .205), (.178, .236), (.104, .246), (.001, .242)]
    o = fuse('capelli', S, .0060, 2, pelo); RI = RH.transposed()      # quello che finirebbe nel cappello si accuccia dentro
    for v in o.data.vertices:
        q = RI @ (V(v.co.x, v.co.z, -v.co.y) - HC); r = math.hypot(q.x, q.z)
        if q.y > -.004: k = smooth((q.y + .004) / .020); lim = next((lerp(a[0], b[0], (q.y - a[1]) / (b[1] - a[1])) for a, b in zip(pr, pr[1:]) if a[1] <= q.y <= b[1]), .02) * .93 if q.y < .24 else .02; f = min(1, lim / max(r, 1e-6)); f = lerp(1, f, k); q = V(q.x * f, min(q.y, .150), q.z * f); p = HC + RH @ q; v.co = G(p)
    dipingi(o, '#6a3f1c', '#a8703a', '#dba25c', .300); PZ['capelli'] = ('testa', .55)
    R_ = [[dove(r * math.sin(a) * .97 * (1 - .10 * smooth((y - .10) / .12) * abs(math.sin(a)) ** 2), y - .060 * smooth((y - .15) / .08) * math.exp(-(r * math.sin(a) / .050) ** 2) * (1 if r > .001 else 1), r * math.cos(a) * 1.04) for a in an] for r, y in pr]
    o = mesh('cupola', *grid(R_), feltro); tinta(o, vd); PZ['cupola'] = ('testa', .04)
    for k, (h, c) in enumerate(((.018, '#e8b84a'), (.036, '#b8322c'))): o = sweep('cordone', [dove(.303 * math.sin(a) * .97, h + .003 * math.sin(a * 24 + k), .303 * math.cos(a) * 1.04) for a in an[::2]] + [dove(0, h, .303 * 1.04)], .0105, stoffa, 1, None, 8, 2, False); tinta(o, lambda x, y, z, c=c: mix(hexc(c), hexc('#5a2a12'), .25 + .5 * num(x, y, z, 60))); PZ[o.name] = ('testa', .25)
    NP = V(.42, .05, .90).normalized(); P0 = dove(.297, .030, .060); A_ = [P0, P0 + V(.030, .085, -.030), P0 + V(.052, .180, -.085), P0 + V(.050, .270, -.165), P0 + V(.022, .330, -.250)]; CM = catmull(A_, 8); lar = lambda t: .004 + .058 * math.sin(math.pi * min(1, .06 + t * .97)) ** .7 * (1 - .35 * t)
    def piuma(i, j): t = i / (len(CM) - 1); p = CM[i]; d = (CM[min(len(CM) - 1, i + 1)] - CM[max(0, i - 1)]).normalized(); lat = d.cross(NP).normalized(); w = lar(t) * (1 + .10 * math.sin(i * 2.1 + j)); return p + lat * w * j / 3 + NP * (.008 * (1 - abs(j) / 3))
    o = spesso(mesh('penna', *grid([[piuma(i, j) for j in range(-3, 4)] for i in range(len(CM))], False), stoffa), .005); y0 = CM[0].y; tinta(o, lambda x, y, z: mix(hexc('#d8322c'), hexc('#fff0d8'), smooth((y - y0 - .200) / .055) * .95)); PZ['penna'] = ('testa', .3)
    o = sweep('rachide', [p + NP * .009 for p in CM[::3]], lambda t: .0046 * (1 - .7 * t), stoffa, 1, None, 6, 3); tinta(o, lambda *a: hexc('#fff4e0')); PZ[o.name] = ('testa', .3)
else:         # biondo oro: riga in mezzo, frangetta aperta, due trecce coi fiocchi rossi
    S = [cap([(0, 44), (30, 38), (54, 20), (74, -6), (96, -28), (130, -36), (180, -38)], .022, pelo)]
    for s in (-1, 1):
        for k, (l1, e) in enumerate(((9, 23), (20, 16), (32, 12), (44, 8))): S.append(lock([surf(80 - 5 * k, s * 4, .022), surf(58 - 2 * k, s * (10 + 7 * k), .046), surf(e + 17, s * (l1 - 3), .050), surf(e, s * (l1 + 6), .030)], .031, 1.4))
        for k in range(11):      # dalla riga in mezzo giu' verso l'attaccatura della treccia, una ciocca accanto all'altra
            pl = 50 + 11.5 * k; q0 = surf(pl, s * 2.0, .012) if pl < 90 else surf(180 - pl, 180 - s * 2.0, .012); w = k / 10; md = [surf(lerp(40, 62, w) - 26 * w * w, s * lerp(34, 128, w), .036), surf(lerp(12, 20, w) - 6 * w, s * lerp(66, 140, w), .043), surf(lerp(-10, -8, w), s * lerp(86, 126, w), .044), surf(-25, s * lerp(94, 106, w), .036)]
            S.append(sweep('l', [q0] + md, lambda t: .0300 * (.62 + .50 * math.sin(math.pi * min(1, .10 + t * .92))) * (1 - .22 * t), None, 1.35, out))
    for s in (-1, 1):
        for k in range(5): S.append(sweep('l', [surf(30 - 13 * k, s * 178, .014), surf(24 - 13 * k, s * (160 - 2 * k), .036), surf(4 - 8 * k, s * (134 - 3 * k), .040), surf(-24 - 2 * k, s * (108 - k), .034)], lambda t: .0290 * (.66 + .46 * math.sin(math.pi * min(1, .10 + t * .92))) * (1 - .18 * t), None, 1.35, out))
    ORO = ('#b87a28', '#edba55', '#ffdf90'); o = dipingi(fuse('capelli', S, .0052, 1, pelo), *ORO, .286); PZ['capelli'] = ('testa', .55)
    for s in (-1, 1):
        TR = catmull([surf(-24, s * 99, .050), V(s * .318, 1.090, -.012), V(s * .330, 1.010, .020), V(s * .318, .925, .046), V(s * .302, .845, .056)], 12); NT = 11; L_ = [ell('b', TR[0] + V(0, -.005, 0), (.046, .044, .046))]
        for i in range(NT):
            f = i / (NT - 1) * (len(TR) - 2); j = int(f); p = TR[j].lerp(TR[j + 1], f - j); d = (TR[j + 1] - TR[max(0, j - 1)]).normalized(); fuori = V(p.x * .6, 0, p.z + .20).normalized(); lato = d.cross(fuori).normalized(); g = 1.16 - .34 * i / NT; k = 1 if i % 2 else -1
            L_.append(sweep('l', [p - d * .040 * g + lato * .034 * g * k, p - d * .004 + lato * .021 * g * k + fuori * .016 * g, p + d * .034 * g - lato * .012 * g * k + fuori * .004], lambda t: .0290 * g * math.sin(math.pi * (.16 + .70 * t)) ** .7, None, 1.25, fuori))
        n = 'treccia' + sd(s); o = fuse(n, L_, .0056, 2, pelo); a_, b_, c_ = (hexc(q) for q in ORO); ax = [(q.x, q.y, q.z) for q in TR]
        def tr(x, y, z): q = V(x, y, z); dd = min((q - V(*w)).length for w in ax[::2]); return mix(mix(a_, b_, smooth((dd - .016) / .016)), c_, .38 * smooth((dd - .036) / .014))
        tinta(o, tr); PZ[n] = ('coda' + sd(s), .5); e = TR[-1]
        o = fuse('punta' + sd(s), [sweep('l', [e + V(0, .004, 0), e + V(.008 * k, -.040, .006), e + V(.022 * k, -.086, .004)], lambda t: .021 * (1 - .8 * t), None, 1.3, (0, 0, 1)) for k in (-1, 0, 1)], .0048, 2, pelo); tinta(o, lambda x, y, z: mix(b_, c_, .2 + .4 * num(x, y, z, 40))); PZ[o.name] = ('coda' + sd(s), .5)
        ros = lambda x, y, z: mix(hexc('#cf2a34'), hexc('#ff6a62'), .35 + .5 * num(x, y, z, 30)); o = torus('elastico' + sd(s), e, .027, .027, .0115, stoffa); tinta(o, ros); PZ[o.name] = ('coda' + sd(s), .35); av = V(s * .45, 0, 1).normalized(); la = V(1, 0, -s * .45).normalized()
        for k in (-1, 1): # il fiocco
            c = e + av * .030; o = sweep('fiocco', [c, c + la * .036 * k + V(0, .024, 0) + av * .010, c + la * .074 * k + V(0, .020, 0) + av * .004, c + la * .070 * k + V(0, -.018, 0), c + la * .030 * k + V(0, -.012, 0) + av * .006, c], lambda t: .0085 + .006 * math.sin(math.pi * t), stoffa, 2.1, av, 10, 5); tinta(o, ros); PZ[o.name] = ('coda' + sd(s), .35)
            o = sweep('nastro', [c, c + la * .020 * k + V(0, -.036, 0) + av * .006, c + la * .040 * k + V(0, -.080, 0)], lambda t: .0065 + .0055 * t, stoffa, 2.4, av, 8, 4); tinta(o, ros); PZ[o.name] = ('coda' + sd(s), .35)
        o = ell('nodo', e + av * .034, (.016, .015, .013), stoffa, seg=14); tinta(o, ros); PZ[o.name] = ('coda' + sd(s), .35)
# ================= LE PALPEBRE =================
for s in (-1, 1):
    n = sd(s); lo0 = s * EO; K_ = 1.07; bordo_ = lambda ph, k: (lambda q: surf(EL + q[1], lo0 + s * q[0], .0125 + .0075 * math.sqrt(max(0, 1 - min(1, abs(q[0]) / (EA * K_)) ** 2))))(rim(ph, k))
    o = mesh('palp' + n, *grid([[bordo_(ph, K_ * r) for ph in range(0, 360, 15)] for r in (1e-3, .3, .6, .85, 1)]), skin); tinta(o, lambda x, y, z: mix(sk, hexc('#d98f66'), .40)); PZ[o.name] = ('palp' + n, .2)
    o = sweep('cil' + n, [bordo_(ph, K_) + V(0, 0, .002) for ph in range(188, 353, 18)], lambda t: .0010 + .0034 * math.sin(math.pi * t), lash, 1, None, 6, 2); PZ[o.name] = ('palp' + n, .3)
# ---- la testa scende sul corpo da bambino
kk, BT, GIU_ = .80, V(0, .985, -.004), .018
for o in sc.objects:
    if o.type == 'MESH':
        for v in o.data.vertices: v.co = v.co + Vector((0, 0, BT.y * (kk - 1) - GIU_))
        PZ.setdefault(o.name, ('testa', {'occhio': .9, 'iride': .95, 'pupill': .95, 'rifles': 2, 'denti': .8, 'labbro': .45, 'testa': .30, 'lentig': .3}.get(o.name[:6], .30)))
giu = V(0, BT.y * (kk - 1) - GIU_, 0); PALP = {n: surf(EL + EB * 1.02, s * EO, .010) + giu for n, s in (('palp_L', 1), ('palp_R', -1))}; CODA = {n: (surf(-24, s * 99, .050) if not LUI_ else surf(-20, s * 95, .02)) + giu for n, s in (('coda_L', 1), ('coda_R', -1))}
# ================= IL CORPO (alla misura dei piloti; alla fine si rimpicciolisce) =================
k0 = set(sc.objects); t2 = t[t.index("# ------------------------------------------------------------ corpo"):t.index("def shoe(s, upper")]; t2 = t2[:t2.index("for s in (-1, 1): arm(s,")] + t2[t2.index("def cuff("):]; exec(compile(t2, 'corpo', 'exec'))
exec(compile(t[t.index("def shoe(s, upper"):t.index("for s in ((-1, 1) if BASE else ()):")], 'scarpe', 'exec'))
PZ['collo'] = ('collo', .30); tinta(bpy.data.objects['collo'], lambda x, y, z: mix(sk, hexc('#c98a62'), .35))
torso = [(.001, .520), (.10, .520), (.164, .532), (.176, .60), (.178, .70), (.174, .80), (.154, .890), (.096, .955), (.001, .970)] if LUI_ else [(.001, .520), (.10, .520), (.150, .532), (.140, .60), (.143, .66), (.158, .74), (.163, .81), (.148, .890), (.094, .955), (.001, .970)]
prof = lambda y, T_=torso: next(lerp(a[0], b[0], (y - a[1]) / (b[1] - a[1])) for a, b in zip(T_[2:], T_[3:]) if y <= b[1] + 1e-9)
busto = lambda a, y, d=0: (lambda r: V(math.sin(a) * r, y, math.cos(a) * r * .88))(prof(max(.533, min(.954, y))) + d)
bianco = lambda x, y, z: mix(hexc('#fff8ec'), hexc('#d9cdbb'), .10 + .35 * max(0, num(x, y, z, 16))); o = lathe('camicia', torso, stoffa, sz=.88, n=56, soft=5); folds(o, .0045, 2.0); tinta(o, bianco); PZ['camicia'] = ('busto', .06)
def braccio_(s, taglio):
    o = arm(s, skin); bm = bmesh.new(); bm.from_mesh(o.data); S_ = Vector((s * .13, 0, .905)); d_ = Vector((s * .105, .012, -.105)).normalized(); bmesh.ops.delete(bm, geom=[v for v in bm.verts if (v.co - S_).dot(d_) < taglio], context='VERTS'); bm.to_mesh(o.data); bm.free()
    tinta(o, lambda x, y, z: mix(sk, hexc('#d08f68'), .30 * max(0, num(x, y, z, 40)))); PZ[o.name] = ('braccio', .25)
for s in (-1, 1): # gambe, calzettoni, scarpe
    n = sd(s); o = sweep('gamba' + n, [(s * .086, .50, 0), (s * .093, .34, .008), (s * .098, .20, -.010)], (.066, .055), skin, n=14, res=6); tinta(o, lambda x, y, z: mix(sk, hexc('#ff8a70'), .32 * math.exp(-((y - .33) / .035) ** 2 - ((z - .06) / .05) ** 2))); PZ[o.name] = ('gambe', .25)
    cz = (lambda x, y, z: mix(hexc('#f3e9d4'), hexc('#cdbb98'), .30 + .30 * math.sin(math.atan2(x - s * .098, z) * 14))) if LUI_ else (lambda x, y, z: mix(hexc('#fffdf6'), hexc('#d8d2c8'), .20 + .20 * math.sin(math.atan2(x - s * .098, z) * 12)))
    o = sweep('calza' + n, [(s * .096, .272, -.004), (s * .099, .19, -.014), (s * .100, .11, -.034)], (.0645, .0555), lana, cap=False, n=20, res=5); tinta(o, cz); PZ[o.name] = ('gambe', .04)
    o = torus('risvolto' + n, (s * .096, .272, -.004), .0600, .0600, .0150, lana, n=26, k=8); tinta(o, (lambda x, y, z: hexc('#4f8a5c')) if LUI_ else (lambda x, y, z: hexc('#ffffff'))); PZ[o.name] = ('gambe', .04)
ks = set(sc.objects)
for s in (-1, 1): shoe(s, mat('cuoio', '#7a4524' if LUI_ else '#c42c36', .35, .6), mat('cuoio_2', '#4a2814' if LUI_ else '#8e1c28', .4, .5), sole=mat('suola_', '#e8d3ae' if LUI_ else '#4a2a1c', .6, .1), kind='sneaker' if LUI_ else 'bassa', h=.1)
if not LUI_:
    for s in (-1, 1): o = sweep('cinturino' + sd(s), [(s * .102 - .058, .092, .030), (s * .102 - .030, .134, .036), (s * .102 + .004, .146, .036), (s * .102 + .036, .134, .034), (s * .102 + .062, .092, .026)], .0085, mat('cuoio_2', '#8e1c28'), 2.0, (0, 0, 1), 8, 4); o = ell('fibbia' + sd(s), (s * .102 + s * .040, .128, .048), (.012, .012, .006), gold, seg=12)
for o in sc.objects:
    if o not in ks: PZ[o.name] = ('caviglia' + ('_L' if sum(v.co.x for v in o.data.vertices) > 0 else '_R'), .55) # (dal posto, non dal nome: i lacci si chiamano tutti uguali)
if LUI_:      # bretelle rosse, calzoncini di cuoio col risvolto, fazzoletto al collo, maniche arrotolate, la pagnotta
    for s in (-1, 1):
        braccio_(s, .118); n = sd(s); o = sweep('manica' + n, [(s * .096, .896, -.002), (s * .158, .872, -.004), (s * .214, .818, -.008), (s * .248, .782, -.010)], lambda t: lerp(.072, .066, t) + .0035 * math.sin(t * 17), stoffa, 1.0, None, 22, 7); folds(o, .006, 3 + s); tinta(o, bianco); PZ[o.name] = ('manica', .06)
        for k, (q, r_, th) in enumerate((((.236, .795, -.010), .0655, .0140), ((.252, .779, -.010), .0640, .0150))): o = torus('risvolto_m%d' % k + n, (s * q[0], q[1], q[2]), r_, r_, th, stoffa, V(0, 1, 0).rotation_difference(V(s * .7, -.72, 0).normalized()).to_euler(), 26, 8); tinta(o, bianco); PZ[o.name] = ('manica', .06)
    cu = lambda x, y, z, k=0: mix(hexc('#7d4b26'), hexc('#a86f3e'), .30 + .55 * num(x, y, z, 15) + k); B_ = [ell('b', (0, .535, 0), (.176, .100, .152))] + [sweep('g', [(s * .078, .53, 0), (s * .094, .375, .004)], (.088, .092)) for s in (-1, 1)]; o = fuse('calzoni', B_, .0076, 5, cuoiom); folds(o, .0045, 5); tinta(o, cu); PZ['calzoni'] = ('gambe', .28)
    for s in (-1, 1): o = torus('orlo' + sd(s), (s * .095, .352, .005), .0820, .0820, .0170, cuoiom, (0, 0, s * .05), 30, 9); tinta(o, lambda x, y, z: cu(x, y, z, .45)); PZ[o.name] = ('gambe', .28)
    o = torus('cintura', (0, .612, 0), .176, .155, .0165, cuoiom, (0, 0, 0), 44, 8); tinta(o, lambda x, y, z: hexc('#5a3218')); PZ[o.name] = ('busto', .35)
    ro = lambda x, y, z: mix(hexc('#c4302b'), hexc('#f0604c'), .30 + .5 * num(x, y, z, 24))
    for s in (-1, 1):
        P = [busto(s * .46, .610, .006), busto(s * .45, .70, .007), busto(s * .45, .80, .008), busto(s * .56, .875, .010), V(s * .098, .934, .046), V(s * .104, .948, -.004), V(s * .092, .932, -.058), busto(math.pi - s * .46, .86, .010), busto(math.pi - s * .30, .74, .008), busto(math.pi - s * .30, .612, .006)]
        o = sweep('bretella' + sd(s), P, .0098, stoffa, 2.5, lambda q: V(q.x, max(0, (q.y - .86) * 6) * .3, q.z), 10, 5); tinta(o, ro); PZ[o.name] = ('busto', .12)
        for y in (.628,): p = busto(s * .46, y, .022); o = ell('bottone', p, (.016, .016, .008), gold, (0, s * .46, 0), 14); PZ[o.name] = ('busto', .8)
    o = sweep('traversa', [busto(a, .775 - .010 * math.cos(a * 3), .011) for a in (-.45, -.22, 0, .22, .45)], .0098, stoffa, 2.6, out, 10, 4); tinta(o, ro); PZ[o.name] = ('busto', .12); o = ell('cuore', busto(0, .766, .024), (.022, .020, .009), stoffa, seg=16); tinta(o, lambda *a: hexc('#fff0d8')); PZ[o.name] = ('busto', .2)
    fz = lambda x, y, z: mix(hexc('#2f7f8f'), hexc('#6fc0c4'), .35 + .5 * num(x, y, z, 30)); o = torus('fazzoletto', (0, .948, .006), .092, .086, .0225, stoffa, (.16, 0, 0), 36, 10); folds(o, .004, 4); tinta(o, fz); PZ[o.name] = ('busto', .08)
    o = ell('nodo_f', (0, .914, .128), (.026, .021, .019), stoffa, seg=16); tinta(o, fz); PZ[o.name] = ('busto', .08)
    for s in (-1, 1): o = sweep('cocca' + sd(s), [(0, .912, .128), (s * .030, .880, .152), (s * .058, .828, .168)], lambda t: .007 + .019 * t ** .8, stoffa, 2.2, (0, .2, 1), 10, 4); tinta(o, fz); PZ[o.name] = ('busto', .08)
    W0 = V(.372, .478, .075); o = ell('pane', W0, (.062, .052, .096), crosta, (.25, .2, 0), 24); dor = lambda x, y, z: mix(mix(hexc('#a85f24'), hexc('#e2a255'), .45 + .6 * num(x, y, z, 22)), hexc('#fff0cf'), .85 * smooth((math.sin((z - W0.z) * 95) - .72) / .2) * smooth((y - W0.y - .012) / .02)); tinta(o, dor); PZ['pane'] = ('polso_L', .12)
else:         # camicetta a sbuffo, corpetto azzurro coi lacci, gonna a pieghe, grembiule col pizzo, il cestino
    for s in (-1, 1):
        braccio_(s, .110); n = sd(s); o = ell('manica' + n, (s * .186, .862, -.004), (.090, .078, .088), stoffa, (0, 0, s * .75), 26); folds(o, .008, 3 + s); tinta(o, bianco); PZ[o.name] = ('manica', .06); cuff('polsino' + n, (s * .236, .806, -.010), .0560, .0125, stoffa, (s * .7, -.72, 0)); tinta(bpy.data.objects['polsino' + n], lambda *a: hexc('#ffffff')); PZ['polsino' + n] = ('manica', .1)
    az, az2 = hexc('#4f9fe0'), hexc('#8cc8f6'); blu = lambda x, y, z, k=0: mix(az, az2, .20 + .5 * num(x, y, z, 12) + k)
    sco = lambda a: .846 + .052 * smooth((abs(math.sin(a / 2)) - .22) / .5) - .010 * math.cos(a * 2)      # la scollatura del corpetto
    o = spesso(mesh('corpetto', *grid([[busto(a, lerp(.600, sco(a), h), .009) for a in (2 * math.pi * i / 48 for i in range(48))] for h in (0, .15, .35, .55, .75, .9, 1)]), stoffa), .010); tinta(o, blu); PZ['corpetto'] = ('busto', .10)
    o = sweep('bordo_c', [busto(a, sco(a), .014) for a in (2 * math.pi * i / 40 for i in range(41))], .0072, stoffa, 1.4, out, 8, 2, False); tinta(o, lambda *a: hexc('#ffffff')); PZ[o.name] = ('busto', .12)
    ros = lambda x, y, z: mix(hexc('#cf2a34'), hexc('#ff6a62'), .30 + .5 * num(x, y, z, 30))
    for k in range(4):
        for d in (-1, 1): y = .655 + .048 * k; o = sweep('laccio', [busto(-d * .23, y, .018), busto(0, y + .024, .024), busto(d * .23, y + .048, .018)], .0056, stoffa, 1.2, out, 6, 3); tinta(o, ros); PZ[o.name] = ('busto', .2)
    for s in (-1, 1): o = sweep('gala', [V(s * .006, .846, .172), V(s * .036, .866, .176), V(s * .060, .850, .164), V(s * .034, .834, .172), V(s * .006, .846, .172)], .0078, stoffa, 1.8, (0, .2, 1), 8, 4); tinta(o, ros); PZ[o.name] = ('busto', .2)
    o = spesso(mesh('colletto', *grid([[V(math.sin(a) * r, .958 - .15 * (r - .078) - .30 * max(0, r - .105) + (.010 * math.cos(14 * a)) * (r - .078) / .06 - .018 * math.cos(a) * 1.0, .010 + math.cos(a) * r * .93) for a in (2 * math.pi * i / 84 for i in range(84))] for r in (.078, .092, .110, .128, .142)]), stoffa), .006); tinta(o, lambda *a: hexc('#ffffff')); PZ['colletto'] = ('busto', .08)
    # la gonna: campana a sedici pieghe, il bordo bianco, sotto si vede il pizzo
    def gonna_(a, h, d=0): r = lerp(.146, .290, smooth(h) * .50 + h * .50) + d; p = 1 + .062 * h * math.cos(16 * a) + .012 * h * math.sin(5 * a + 1); return V(math.sin(a) * r * p, .618 - .312 * h, math.cos(a) * r * p * .94)
    AN = [2 * math.pi * i / 96 for i in range(96)]; HH = (0, .10, .28, .48, .68, .840, .848, .935, .943, 1); o = mesh('gonna', *grid([[gonna_(a, h) for a in AN] for h in HH] + [[gonna_(a, h, -.010) for a in AN] for h in (1, .60)]), stoffa)
    def cg(x, y, z): h = (.618 - y) / .312; a = math.atan2(x, z / .94); c = mix(blu(x, y, z), hexc('#2f6fb8'), .55 * smooth((-math.cos(16 * a) + .1) / 1.1) * min(1, h * 2)); return mix(c, hexc('#fffaf0'), 1 if .844 < h < .939 else 0)
    tinta(o, cg); PZ['gonna'] = ('gonna', .08)
    o = sweep('pizzo', [gonna_(a, 1.03, -.012) + V(0, -.006 * math.cos(a * 32), 0) for a in AN[::2]] + [gonna_(0, 1.03, -.012)], .0105, stoffa, 1.8, (0, 1, .01), 6, 1, False); tinta(o, lambda *a: hexc('#ffffff')); PZ['pizzo'] = ('gonna', .06)
    o = torus('cintura', (0, .612, 0), .152, .138, .0175, stoffa, (0, 0, 0), 40, 8); tinta(o, lambda *a: hexc('#ffffff')); PZ[o.name] = ('busto', .1)
    LG = .74; gre = lambda u, h: gonna_(u * LG * (1 - .12 * h * h), h * .80, .016 + .004 * math.cos(u * 9)); o = spesso(mesh('grembiule', *grid([[gre(i / 12 - 1, j / 10) for i in range(25)] for j in range(11)], False), stoffa), .007); tinta(o, lambda x, y, z: mix(hexc('#ffffff'), hexc('#d8d0c4'), .25 * max(0, num(x, y, z, 18)))); PZ['grembiule'] = ('gonna', .06)
    CB = [gre(-1, j / 6) for j in range(1, 7)] + [gre(i / 4.5 - 1, 1) for i in range(1, 9)] + [gre(1, 1 - j / 6) for j in range(6)]
    for i in range(len(CB)): o = ell('smerlo', CB[i] + V(0, 0, .003), (.0165, .0165, .007), stoffa, seg=8); tinta(o, lambda *a: hexc('#ffffff')); PZ[o.name] = ('gonna', .1)
    o = ell('cuore', gre(.45, .52) + V(.002, 0, .012), (.026, .024, .008), stoffa, (0, .3, 0), 14); tinta(o, ros); PZ[o.name] = ('gonna', .2)
    for s in (-1, 1): # il fiocco dietro
        c = V(0, .612, -.156); o = sweep('fioccone', [c, c + V(s * .060, .040, -.020), c + V(s * .122, .026, -.014), c + V(s * .116, -.034, -.006), c + V(s * .050, -.022, -.014), c], lambda t: .013 + .008 * math.sin(math.pi * t), stoffa, 2.0, (0, 0, -1), 10, 5); tinta(o, lambda *a: hexc('#ffffff')); PZ[o.name] = ('bacino', .1)
        o = sweep('coda_f', [c, c + V(s * .034, -.070, -.030), c + V(s * .060, -.165, -.062)], lambda t: .010 + .010 * t, stoffa, 2.2, (0, 0, -1), 8, 4); tinta(o, lambda *a: hexc('#ffffff')); PZ[o.name] = ('gonna', .1)
    # il cestino di vimini, appeso all'avambraccio, col tovagliolo a quadretti rossi e due panini
    K0 = V(.312, .668, .018); cb = K0 + V(.006, -.175, .006); vim = lambda x, y, z: mix(hexc('#8a5a2a'), hexc('#d9a861'), .5 + .5 * math.sin(math.atan2(x - cb.x, z - cb.z) * 15 + (1 if int((y - cb.y) * 95) % 2 else 0) * math.pi))
    o = lathe('cesto', [(.001, -.052), (.058, -.052), (.072, -.030), (.080, 0), (.086, .032), (.092, .036), (.086, .042), (.076, .034), (.001, .020)], crosta, c=tuple(cb), n=40, soft=4); tinta(o, vim); PZ['cesto'] = ('cesto', .15)
    o = sweep('manico', [cb + V(-.084, .034, 0), cb + V(-.074, .110, 0), cb + V(-.030, .168, 0), K0 + V(.004, .006, 0) + V(0, -.004, 0), cb + V(.042, .164, 0), cb + V(.078, .108, 0), cb + V(.084, .034, 0)], .0092, crosta, 1.3, (0, 0, 1), 8, 4); tinta(o, vim); PZ['manico'] = ('cesto', .15)
    R_ = [[cb + V(math.sin(a) * r * (1 + .10 * math.sin(4 * a)), y + .010 * math.sin(4 * a + 1) * r * 10, math.cos(a) * r * (1 + .10 * math.sin(4 * a))) for a in (2 * math.pi * i / 40 for i in range(40))] for r, y in ((.001, .064), (.034, .060), (.066, .050), (.094, .040), (.104, .016))]; o = mesh('tovagliolo', *grid(R_), stoffa); tinta(o, lambda x, y, z: mix(hexc('#fffaf0'), hexc('#d8343a'), 1 if (int((x + 9) * 42) + int((z + 9) * 42)) % 2 else 0)); PZ['tovagliolo'] = ('cesto', .06)
    for a, dy in ((.6, 0), (3.4, .004)): o = ell('panino', cb + V(.032 * math.sin(a), .078 + dy, .032 * math.cos(a)), (.040, .028, .036), crosta, seg=16); tinta(o, lambda x, y, z: mix(hexc('#a85f24'), hexc('#ecb468'), .5 + .6 * num(x, y, z, 24))); PZ[o.name] = ('cesto', .15)
for o in sc.objects:
    if o not in k0 and o.type == 'MESH':
        for v in o.data.vertices: v.co = v.co * kk
# ================= OSSA E PESI =================
GI = {'bacino': (0, .530, 0), 'schiena': (0, .655, -.006), 'petto': (0, .785, -.008), 'collo': (0, .925, -.010), 'testa': (0, .985, -.004)}
for s, n in ((1, '_L'), (-1, '_R')): GI.update({'spalla' + n: (s * .140, .888, -.004), 'gomito' + n: (s * .258, .768, -.010), 'polso' + n: (s * .350, .585, .042), 'anca' + n: (s * .080, .510, 0), 'ginocchio' + n: (s * .094, .310, .006), 'caviglia' + n: (s * .100, .100, -.016)})
GI['cesto'] = (.312, .668, .018); GI = {n: tuple(a * kk for a in p) for n, p in GI.items()}; GI.update({n: tuple(p) for n, p in {**PALP, **CODA}.items()})
GENI = {'bacino': None, 'schiena': 'bacino', 'petto': 'schiena', 'collo': 'petto', 'testa': 'collo'}
for n in ('_L', '_R'): GENI.update({'spalla' + n: 'petto', 'gomito' + n: 'spalla' + n, 'polso' + n: 'gomito' + n, 'anca' + n: 'bacino', 'ginocchio' + n: 'anca' + n, 'caviglia' + n: 'ginocchio' + n, 'palp' + n: 'testa', 'coda' + n: 'testa'})
GENI['cesto'] = 'gomito_L'; OSSA = list(GENI); IO = {n: i for i, n in enumerate(OSSA)}; J = {n: np.array(p) for n, p in GI.items()}
S_ = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def pesi(P, che):
    n = len(P); W_ = np.zeros((n, len(OSSA))); x, y = P[:, 0] / kk, P[:, 1] / kk; lato = x >= 0
    def put(b, v): W_[:, IO[b]] += v
    if che in ('busto', 'manica'):
        a, b = S_(.560, .690, y), S_(.700, .840, y); tor = [('bacino', 1 - a), ('schiena', a * (1 - b)), ('petto', a * b)]
        if che == 'busto': c = S_(.118, .185, abs(x)) * S_(.770, .850, y) * .80
        for s, m in ((1, '_L'), (-1, '_R')):
            A, B = J['spalla' + m], J['gomito' + m]; L = np.linalg.norm(B - A); tt = ((P - A) @ (B - A)) / L / L; meta = lato == (s > 0)
            if che == 'manica': c = S_(-.35, .30, tt); g = S_(.72, 1.25, tt) * .75; put('spalla' + m, meta * c * (1 - g)); put('gomito' + m, meta * c * g)
            else: put('spalla' + m, meta * c)
        for b_, v in tor: put(b_, v * (1 - c))
    elif che == 'braccio':
        for s, m in ((1, '_L'), (-1, '_R')):
            A, B, D = J['spalla' + m], J['gomito' + m], J['polso' + m]; tt = ((P - A) @ (B - A)) / np.dot(B - A, B - A); u = ((P - B) @ (D - B)) / np.dot(D - B, D - B); meta = lato == (s > 0); g = S_(.78, 1.22, tt); h = S_(.84, 1.06, u); put('spalla' + m, meta * (1 - g)); put('gomito' + m, meta * g * (1 - h)); put('polso' + m, meta * g * h)
    elif che == 'gambe':
        mz = np.clip(.5 + x / .05, 0, 1) * S_(.44, .47, y) + (x >= 0) * (1 - S_(.44, .47, y)); a, b, c = 1 - S_(.455, .560, y), 1 - S_(.250, .365, y), 1 - S_(.085, .150, y); put('bacino', 1 - a)
        for m, q in (('_L', mz), ('_R', 1 - mz)): put('anca' + m, q * a * (1 - b)); put('ginocchio' + m, q * a * b * (1 - c * .7)); put('caviglia' + m, q * a * b * c * .7)
    elif che == 'gonna': # la stoffa segue un po' le cosce, sempre di piu' verso l'orlo
        g = .46 * S_(.60, .34, y); mz = S_(-.13, .13, x); put('bacino', 1 - g); put('anca_L', g * mz); put('anca_R', g * (1 - mz))
    elif che == 'collo': a = S_(.90, .985, y); put('petto', (1 - a) * .7); put('collo', .3 + .2 * a); put('testa', .5 * a)
    else: put(che, 1.0)
    return W_ / W_.sum(1, keepdims=True)
# ================= USCITA: una pelle, colori con le ombre degli angoli =================
TRI = {'testa': 1500, 'capelli': 2100, 'treccia': 520, 'punta': 70, 'orecchio': 170, 'occhio': 90, 'iride': 120, 'pupilla': 40, 'riflesso_a': 20, 'riflesso_b': 12, 'sopracciglio': 70, 'palp': 130, 'labbra': 130, 'lingua': 50, 'ciglia': 80, 'ciglio': 18, 'ciglia_sotto': 26, 'ciglia_piega': 24, 'cil': 40, 'labbro': 120, 'denti': 60, 'bocca': 90, 'bocca_piega': 14, 'lentiggini': 10, 'narice': 20,
    'tesa': 620, 'cupola': 460, 'cordone': 200, 'penna': 140, 'rachide': 36, 'fiocco': 90, 'nastro': 36, 'nodo': 40, 'elastico': 80, 'camicia': 520, 'braccio': 460, 'manica': 240, 'polsino': 100, 'collo': 50, 'calzoni': 480, 'orlo': 130, 'cintura': 140, 'bretella': 190, 'traversa': 80, 'bottone': 40, 'cuore': 70, 'fazzoletto': 260, 'nodo_f': 70, 'cocca': 60, 'pane': 260,
    'gamba': 90, 'calza': 120, 'risvolto': 100, 'risvolto_m': 100, 'scarpa': 240, 'suola': 100, 'riga_suola': 80, 'puntale': 80, 'collarino': 90, 'laccio': 34, 'fascia': 36, 'cinturino': 60, 'fibbia': 30, 'corpetto': 420, 'bordo_c': 130, 'gala': 60, 'colletto': 420, 'gonna': 1900, 'pizzo': 260, 'grembiule': 360, 'smerlo': 24, 'fioccone': 100, 'coda_f': 40, 'cesto': 220, 'manico': 80, 'tovagliolo': 200, 'panino': 80}
quali = [o for o in sc.objects if o.type == 'MESH' and o.name in PZ]; print('OGGETTI senza posto', [o.name for o in sc.objects if o.type == 'MESH' and o.name not in PZ])
def base_col(o):
    me = o.data; m = me.materials[0]; p = _principled(m).inputs; a = me.color_attributes.get('Col'); usa = a and (any(n.type == 'VERTEX_COLOR' for n in m.node_tree.nodes) or m is skin or m == skin); n = len(me.vertices)
    if usa: c = np.empty(n * 4, np.float32); a.data.foreach_get('color', c); return c.reshape(-1, 4)[:, :3]
    return np.tile(np.array(p['Base Color'].default_value[:3], np.float32), (n, 1))
parti = []
for o in quali:
    chi = o.name.split('.')[0]; chiave = next((k for k in sorted(TRI, key=len, reverse=True) if chi.startswith(k)), None); c = base_col(o); a = o.data.color_attributes.get('Col'); a and o.data.color_attributes.remove(a); a = o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([c, np.ones((len(c), 1), np.float32)], 1).ravel())
    nt_ = sum(len(p.vertices) - 2 for p in o.data.polygons); lim = TRI.get(chiave, 120) or nt_
    if nt_ > lim * 1.1: d = o.modifiers.new('d', 'DECIMATE'); d.ratio = lim / nt_; bake(o)
    me = o.data; me.calc_loop_triangles(); n = len(me.vertices); P = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', P); P = P.reshape(-1, 3); N = np.empty(n * 3, np.float32); me.vertices.foreach_get('normal', N); N = N.reshape(-1, 3); I = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', I)
    c = np.empty(n * 4, np.float32); me.color_attributes['Col'].data.foreach_get('color', c); c = c.reshape(-1, 4)[:, :3]; g = lambda q: np.stack([q[:, 0], q[:, 2], -q[:, 1]], 1); P, N = g(P), g(N); parti.append((o.name, P, N, c, I.reshape(-1, 3), PZ[o.name]))
ii, k = [], 0; ombra = [p for p in parti if not p[0].startswith(('palp', 'cil_'))]
for p in ombra: ii.append(p[4] + k); k += len(p[1])
TT = BVHTree.FromPolygons([tuple(p) for p in np.concatenate([p[1] for p in ombra])], [tuple(int(a) for a in f) for f in np.concatenate(ii)]); GG = np.random.default_rng(3); D40 = GG.normal(size=(40, 3)); D40 /= np.linalg.norm(D40, axis=1, keepdims=True)
def ao(P, N):
    r = np.ones(len(P), np.float32)
    for i, (p, n) in enumerate(zip(P, N)):
        D = D40 * np.sign(D40 @ n)[:, None] + n * .35; o_ = Vector(p + n * .004); h = 0.0
        for d in D:
            q = TT.ray_cast(o_, Vector(d), .15)[3]
            if q is not None: h += 1 - q / .15
        r[i] = 1 - h / len(D)
    return r
P = np.concatenate([p[1] for p in parti]); N = np.concatenate([p[2] for p in parti]); C_ = np.concatenate([p[3] for p in parti]); W_ = np.concatenate([pesi(p[1], p[5][0]) for p in parti]); GL = np.concatenate([np.full(len(p[1]), p[5][1], np.float32) for p in parti]); I, k = [], 0
for p in parti: I.append(p[4] + k); k += len(p[1])
I = np.concatenate(I); occ = np.concatenate([np.ones(len(p[1]), np.float32) if p[0].startswith(('occhio', 'iride', 'pupilla', 'riflesso', 'palp', 'cil', 'denti', 'lingua', 'bocca')) else np.maximum(ao(p[1], p[2]), .74 if p[0].startswith('braccio') else 0) for p in parti]); occ = np.clip(.34 + .74 * occ, 0, 1)[:, None]; C_ = C_ * (occ ** np.array([.80, 1.0, 1.06]))
s_ = np.where(C_ <= .0031308, C_ * 12.92, 1.055 * np.maximum(C_, 1e-6) ** (1 / 2.4) - .055); j = np.argsort(-W_, 1)[:, :4]; w = np.take_along_axis(W_, j, 1); w /= w.sum(1, keepdims=True); w8 = np.round(w * 255).astype(int); w8[:, 0] += 255 - w8.sum(1)
np.savez(FUORI + '/' + CHI + '.npz', P=P, N=N, C=np.clip(s_, 0, 1), G=np.clip(GL / 2, 0, 1), B=j, W=w8, I=I, ossa=json.dumps([[n, OSSA.index(GENI[n]) if GENI[n] else -1, [round(float(x), 4) for x in GI[n]]] for n in OSSA]))
print('PER PARTE', sorted(((sum(len(p[4]) for p in parti if p[0].split('.')[0].rstrip('_LR') == k), k) for k in {p[0].split('.')[0].rstrip('_LR') for p in parti}), reverse=True)[:26]); print('RISULTATO', CHI, 'vertici', len(P), 'triangoli', len(I), 'alto', round(float(P[:, 1].max()), 3))
# i due insieme in un file solo (poi lo piega art/sacchi.py): per ognuno P u16x4, N i8x4 (il quarto: quanto brilla), C u8x4, ossa u8x4, pesi u8x4, indici u16
if all(os.path.exists(FUORI + '/' + n + '.npz') for n in ('hansel', 'gretel')):
    L, Z_, o = [], [], 0
    for n in ('hansel', 'gretel'):
        q = np.load(FUORI + '/' + n + '.npz'); P, nv = q['P'], len(q['P']); lo, hi = P.min(0), P.max(0); a = [np.concatenate([np.round((P - lo) / (hi - lo) * 65535), np.zeros((nv, 1))], 1).astype('<u2'), np.concatenate([np.round(q['N'] * 127), np.round(q['G'][:, None] * 127)], 1).astype('i1'), np.concatenate([np.round(q['C'] * 255), np.full((nv, 1), 255)], 1).astype('u1'), q['B'].astype('u1'), q['W'].astype('u1'), q['I'].astype('<u2').ravel()]
        b = b''.join(x.tobytes() for x in a); b += b'\0' * (-len(b) % 4); L.append(dict(nome=n, da=o, nv=nv, ni=int(q['I'].size), lo=[round(float(x), 5) for x in lo], hi=[round(float(x), 5) for x in hi], ossa=json.loads(str(q['ossa'])))); Z_.append(b); o += len(b)
    h = json.dumps(dict(pelli=L), separators=(',', ':')).encode(); h += b' ' * (-(len(h)) % 4); open(FUORI + '/bimbi.bin', 'wb').write(len(h).to_bytes(4, 'little') + h + b''.join(Z_)); print('BIMBI', os.path.getsize(FUORI + '/bimbi.bin'))
# ================= FOTO =================
for o in list(sc.objects):
    if o.type == 'MESH' and o.name.startswith(('palp_', 'cil_')): togli(o)
for o in sc.objects:
    if o.type == 'MESH':
        m = o.data.materials[0]
        if o.data.color_attributes.get('Col') and not any(n.type == 'VERTEX_COLOR' for n in m.node_tree.nodes): nt = m.node_tree; a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; nt.links.new(a.outputs['Color'], _principled(m).inputs['Base Color'])
col, lo, hi = gather(CHI); c, r, cam_ = studio(lo, hi, '#8fc7a2' if LUI_ else '#f4b9a0'); F_ = FUORI + '/' + CHI
shot(cam_, c, (-.35, -1, .10), r * 4.3, F_ + '_fronte.png', (560, 760)); shot(cam_, c, (.9, .7, .15), r * 4.3, F_ + '_retro.png', (560, 760)); c2 = Vector((0, 0, 1.06)); shot(cam_, c2, (-.22, -1, .03), r * 1.95, F_ + '_volto.png', (760, 760)); shot(cam_, c2, (-1, -.45, .05), r * 1.95, F_ + '_lato.png', (760, 760))
