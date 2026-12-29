"""Pista Origini, la gente del paleolitico: il cacciatore Neanderthal con la lancia, la donna col piccolo sulla schiena, il vecchio col bastone,
il bimbo, il cacciatore sapiens, gli ominidi del falo' e zio Vania. Pellicce, ossa e pietra, niente altro. Gambe, braccia e quello che tengono in mano sono pezzi a parte (li muove uomini.js).
Usa gli attrezzi di origini.py. blender --background --python paleolitico.py -- cartella [subito]"""
import sys, os, bmesh, random
W = sys.argv[sys.argv.index('--') + 1]; T0_ = open(W + '/origini.py', encoding='utf-8').read(); exec(T0_[:T0_.index("# ================= I MICROBI")]); pi = math.pi
exec(T0_[T0_.index("def testa("):T0_.index("def viso(")]); exec(T0_[T0_.index("def doppio("):T0_.index("ominide('lucy'")])
def tinta_(o, c, f=9, k=.12): # un colore vivo, con chiazze leggere
    a = o.data.color_attributes.get('Col') or o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); g = c if callable(c) else (lambda p: c); a.data.foreach_set('color', [x for q in o.data.vertices for x in (*[max(.008, min(1, y * (1 + k * nz(q.co, f)))) for y in g(q.co)], 1)]); return o
def dritto(o): b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); return o
pelo_, stof, peli, ossi, legni = pitt('pelo_vivo', .95), pitt('pelle_abito', .9), pitt('piuma_viva', .7), pitt('osso_vivo', .5), pitt('legno_vivo', .85)
ROSSO, BIANCO, GIALLO, NERO, ARANCIO, LEGNO, OSSO = (.62, .07, .025), (.84, .78, .66), (.95, .60, .05), (.03, .022, .02), (.95, .28, .03), (.24, .13, .06), (.76, .66, .48)
peso = lambda o, q=30: (o.__setitem__('peso', q), o)[1]
def piuma(p, d, L, w, c0, c1, nn=(0, -1, 0)): # base c0, punta c1
    p, d = V(p), V(d).normalized(); l = d.cross(V(nn)).normalized(); q = l.cross(d).normalized(); t = w * .16; v = [p, p + d * L * .42 + l * w / 2, p + d * L * .42 - l * w / 2, p + d * L * .5 + q * t, p + d * L * .5 - q * t, p + d * L]
    return peso(tinta_(dritto(ogg(mesh(v, [(0, 1, 3), (0, 3, 2), (0, 4, 1), (0, 2, 4), (5, 3, 1), (5, 2, 3), (5, 1, 4), (5, 4, 2)]), peli)), lambda x: V(c0).lerp(V(c1), min(1, max(0, ((x - p).dot(d) / L - .2) / .6))), 40, .06))
def ciuffi(P, righe, n, c, sx=1.32, sy=.86, y0=0, m=None): # pelliccia: file di ciuffi a punta una sopra l'altra; righe: altezza, raggio, lunghezza, apertura davanti
    v, f, C = [], [], []
    for i, (z, r, l, ap) in enumerate(righe):
        for j in range(n):
            a = (j + (i % 2) * .5) / n * TAU; g = abs((a + pi / 2 + pi) % TAU - pi)
            if g < ap: continue
            R = lambda a, r, z: P(r * sx * cos(a), y0 + r * sy * sin(a), z); da = .62 * TAU / n; h = .5 + .5 * sin(j * 7.3 + i * 2.1); l2 = l * (.85 + .3 * h); k0 = len(v)
            v += [R(a - da, r, z), R(a + da, r, z), R(a, r + .028, z - l2 * .42), R(a + .05 * (h - .5), r + .018, z - l2), R(a, r - .012, z - l2 * .4)]; f += [tuple(k0 + x for x in q) for q in ((0, 2, 1), (0, 3, 2), (2, 3, 1), (0, 1, 4), (0, 4, 3), (1, 3, 4))]; b = V(c[(i + j) % len(c)]); C += [b * .62, b * .62, b * (.9 + .2 * h), b * 1.45, b * .5]
    o = ogg(mesh(v, f), m or pelo_); o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', [x for q in C for x in (*[min(1, y) for y in q], 1)]); return peso(dritto(o))
def abito(P, righe, n, punta=.035, sx=1.05, sy=.92, y0=.01): # veste di pelle a fasce dipinte; righe: altezza, raggio, colore; l'orlo e' a punte
    v = [P(r * sx * cos(j / n * TAU), y0 + r * sy * sin(j / n * TAU), z - (punta * (j % 2) if i == len(righe) - 1 else 0)) for i, (z, r, c) in enumerate(righe) for j in range(n)]; o = doppio(v, [(i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n) for i in range(len(righe) - 1) for j in range(n)], stof, .035)
    C = [V(c) * (.86 + .28 * nz((j * .7, i, 2), 1)) for i, (z, r, c) in enumerate(righe) for j in range(n)]; o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', [x for q in C + [c * .45 for c in C] for x in (*q, 1)]); return peso(o)
def anello(c, r, g, col, asse=(0, 0, 1), sy=1): # bracciali, cavigliere, fasce
    d = V(asse).normalized(); a = d.cross(V((0, 1, .01))).normalized(); b = d.cross(a); return peso(tinta_(tubo([V(c) + a * r * cos(t) + b * r * sy * sin(t) for t in [i / 12 * TAU for i in range(12)]], g, ossi, 5, True), col, 20, .05))
def occhio2(p, r): p = V(p); [peso(palla(p + V((0, -dy * r, dz * r)), (q * r,) * 3, m, n), 8) for q, dy, dz, m, n in ((1, 0, 0, mat('bulbo', (.93, .92, .90), .3), 12), (.74, .40, 0, bruno, 10), (.50, .74, 0, nero, 8))]; peso(palla(p + V((.20 * r, -1.10 * r, .28 * r)), (.17 * r,) * 3, luce_, 6))
def viso(y, z, k, c_cap, barba): # occhi grandi, sopracciglia, sorriso aperto
    for s in (-1, 1): occhio2((s * .035 * k, y - .108 * k, z + .006 * k), .0215 * k); peso(tinta_(tubo(curva([(s * .015 * k, y - .131 * k, z + .042 * k), (s * .036 * k, y - .130 * k, z + .049 * k), (s * .060 * k, y - .112 * k, z + .039 * k)], 3), .0055 * k, pelo_, 5), c_cap))
    peso(palla((0, y - .114 * k, z - .055 * k), (.027 * k, .013 * k, .0155 * k), mat('bocca_v', (.20, .028, .022), .5), 12)); peso(palla((0, y - .1215 * k, z - .0480 * k), (.0225 * k, .010 * k, .0068 * k), mat('denti', (.92, .90, .84), .4), 8))
def mano_(c_, s, k, sk, pel): # sinistra aperta per salutare, destra chiusa su quello che tiene
    q = V(c_) + V((0, -.012 * k, -.046 * k)); L = [palla(q, ((.040 if s > 0 else .034) * k, (.026 if s > 0 else .040) * k, .044 * k), sk, 14), tubo([V(c_) + V((0, 0, .02 * k)), q], [.028 * k, .029 * k], sk, 9)]
    if s > 0: L += [tubo(curva([q + V((x * .8 * k, 0, -.026 * k)), q + V((x * 1.12 * k, -.004 * k, -.060 * k)), q + V((x * 1.36 * k, -.002 * k, z * k))], 3), [.0135 * k, .0135 * k, .013 * k, .0125 * k, .012 * k, .011 * k, .009 * k], sk, 7) for x, z in ((-.036, -.088), (-.012, -.100), (.013, -.098), (.037, -.082))] + [tubo([q + V((-.030 * k, -.004 * k, .012 * k)), q + V((-.055 * k, -.014 * k, -.014 * k)), q + V((-.066 * k, -.018 * k, -.042 * k))], [.0155 * k, .0145 * k, .011 * k], sk, 7)]
    else: L += [palla(q + V((-s * .020 * k, (-.036 + i * .022) * k, -.026 * k)), (.024 * k, .0135 * k, .024 * k), sk, 9) for i in range(4)] + [tubo([q + V((-s * .012 * k, -.034 * k, .014 * k)), q + V((-s * .034 * k, -.052 * k, -.004 * k)), q + V((-s * .046 * k, -.046 * k, -.024 * k))], [.016 * k, .0145 * k, .012 * k], sk, 7)]
    return peso(fondi(L, .0085 * k, pel, 1), 4)
def abitante(id, H, tri, capelli, pelle_c, cranio, spalle, veste, mano=None, gambe=None, barba=None, fronte=.95, arcata=0, muso=0):
    nuova(id, tri); k = H / 1.72; pe, sk = mat('pelo_' + id, capelli, .85), mat('carne_' + id, pelle_c, .6); P = lambda x, y, z: (x * k, y * k, z * k); ys, zs = 0, 1.42; yt, zt = -.015, 1.655 + (cranio - 1) * .085; vx = .017 * k; q = k * cranio; ph = mat('gambe_' + id, gambe, .9) if gambe else sk
    pel = lambda p, n, c: c * (1 + .10 * nz(p, 6 / k)) * (.86 + .22 * (.5 - .5 * n.y))
    L = [tubo(curva([P(0, .02, .90), P(0, .015, 1.06), P(0, 0, 1.24), P(0, 0, zs), P(0, yt / 2, 1.53)], 4), [x * k for x in (.135, .134, .130, .127, .125, .128, .134, .140, .145, .146, .140, .125, .105, .080, .062, .055, .052)], sk, 18), palla(P(0, -.035, 1.27), (.130 * k * spalle, .100 * k, .15 * k), sk, 16), palla(P(0, .03, .93), (.15 * k, .125 * k, .125 * k), ph, 16)] + [palla(P(s * .155 * spalle, .01, zs - .02), (.062 * k,) * 3, sk, 14) for s in (-1, 1)]
    T = [tubo(curva([P(0, 0, zs + .01), P(0, yt / 2, 1.53), (0, yt * k + .012 * q, zt * k - .03 * q)], 3), [x * k for x in (.062, .056, .052, .052, .053, .054, .054)], sk, 14)]
    if barba: T += [palla((0, yt * k - .085 * q, zt * k - .088 * q), (.058 * q, .046 * q, .050 * q), mat('barba_' + id, barba, .9), 14), palla((0, yt * k - .075 * q, zt * k - .135 * q), (.040 * q, .035 * q, .055 * q), mat('barba_' + id, barba, .9), 12)] + [palla((s * .066 * q, yt * k - .055 * q, zt * k - .055 * q), (.026 * q, .040 * q, .055 * q), mat('barba_' + id, barba, .9), 10) for s in (-1, 1)]
    testa(T, H, yt * k, zt * k, q, pe, sk, muso, fronte, arcata); peso(fondi(L, vx, pel, 3), 1.2); peso(fondi(T, .0115 * k, pel, 3), 9); viso(yt * k, zt * k, q, capelli, barba)
    for s, n in ((-1, 'gamba_d'), (1, 'gamba_s')): a = P(s * .085, .02, .90); perno(n, a, [fondi([tubo(curva([a, P(s * .10, -.03, .50), P(s * .095, .03, .09)], 4), [x * k for x in (.092, .088, .080, .070, .058, .056, .052, .044, .038)], ph, 14), palla(P(s * .10, -.055, .035), (.046 * k, .118 * k, .038 * k), sk if not gambe else ph, 12)], vx, pel, 2)] + veste.get('gamba', lambda *a: [])(k, P, s))
    for s, n in ((-1, 'braccio_d'), (1, 'braccio_s')):
        a = P(s * .175 * spalle, .01, zs - .03); b = P(s * (.21 * spalle + .03), -.02, zs - .30); c_ = P(s * (.20 * spalle + .03), -.10, zs - .545); m = V(c_) + V((0, -.02 * k, -.05 * k)); perno(n, a, [fondi([tubo(curva([a, b, c_], 4), [x * k for x in (.062, .058, .052, .047, .044, .045, .042, .036, .030)], sk, 12)], vx, pel, 2), mano_(c_, s, k, sk, pel)] + [anello(V(b).lerp(V(c_ if z > 0 else a), abs(z)), r * k, .0105 * k, c, V(b) - V(c_ if z > 0 else a)) for z, r, c in veste.get('bracciali', ())] + (veste['mazze'](k, m) if 'mazze' in veste else []))
        if s < 0 and mano: perno('mano_d', m, mano(k, m))
    veste['corpo'](k, P, yt, zt, q)
ORSO, RENNA, GRIGIA, FULVA = ((.20, .11, .055), (.27, .155, .08), (.13, .07, .036)), ((.46, .33, .20), (.55, .41, .26), (.36, .245, .14)), ((.36, .33, .30), (.45, .42, .38), (.25, .23, .21)), ((.48, .25, .09), (.58, .33, .125), (.35, .175, .065))
def pelliccia(P, righe, n, col, sx=1.06, sy=1.0, y0=0, l=.15, storta=0, seme=1): # una pelle vera: un foglio gonfio a ciocche, l'orlo sfrangiato, il collo arrotolato; storta: copre una spalla sola
    D_ = random.Random(seme); z0, z1 = righe[0][0], righe[-1][0]; n = n * (3 if righe[0][1] > .1 else 2); m = max(3, int((z0 - z1) / .05)); F = [D_.random() for _ in range(n)]; giu = lambda a, z: z - storta * cos(a) * max(0, (z - 1.0) / max(.05, z0 - 1.0))
    ra = lambda z: next((r1 + (r2 - r1) * (h1 - z) / (h1 - h2) for (h1, r1), (h2, r2) in zip(righe, righe[1:]) if h1 >= z >= h2), righe[-1][1]); v, C = [], []; g_ = min(1, righe[0][1] / .15)
    for i in range(m + 1):
        z = z0 + (z1 - z0) * i / m
        for b in range(n):
            a = b / n * TAU; c_ = nz((cos(a) * 4.2 + seme, sin(a) * 4.2, z * 2.4), 1.0); g = nz((cos(a) * 1.3, sin(a) * 1.3 + seme, z * 2.2), 1.0); r = ra(z) + g_ * (.012 + .022 * c_ + (.010 if i else -.012)); y = z
            if i == m: y = z - l * (.12 + .80 * F[b] ** 1.6) * (1 if b % 2 else .30); r += .014 * F[b] * g_
            v.append(P(r * sx * cos(a), y0 + r * sy * sin(a), giu(a, y))); q = V(col[0]).lerp(V(col[1]), .5 + .5 * g).lerp(V(col[2]), max(0, min(.85, -1.6 * c_))); C.append(q * (.86 + .42 * max(0, c_)) * (1.20 if i == m and b % 2 else 1))
    o = doppio(v, [(q * n + b, (q + 1) * n + b, (q + 1) * n + (b + 1) % n, q * n + (b + 1) % n) for q in range(m) for b in range(n)], pelo_, .03); o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', [x for c in C + [c * .42 for c in C] for x in (*[max(.008, min(1, y)) for y in c], 1)]); [p_.__setattr__('use_smooth', True) for p_ in o.data.polygons]; peso(o, 22)
    if g_ == 1: k_ = 24; r = ra(z0); an = [P((r + .006) * sx * cos(a), y0 + (r + .006) * sy * sin(a), giu(a, z0 - .004)) for a in [i / k_ * TAU for i in range(k_)]]; peso(tinta_(tubo(an, [.016 + .012 * D_.random() for _ in an], pelo_, 6, True), lambda x: V(col[1]) * (1.0 + .35 * nz(x, 14)), 9, .1), 20)
    return o
def tracolla(P, k, col, s=1): # la pelle passa sopra una spalla sola
    c = curva([P(s * .085, -.118, 1.33), P(s * .125, -.035, 1.495), P(s * .085, .098, 1.35)], 4); peso(tinta_(tubo(c, [(.036 + .012 * (.5 + .5 * sin(i * 2.4))) * k for i in range(len(c))], pelo_, 8), lambda x: V(col[0]) * (1.05 + .5 * nz(x, 12))), 20)
cinta = lambda P, k, z=1.0, r=.166: anello(P(0, 0, z), r * k, .013 * k, (.12, .065, .03), sy=.96)
def ciocche(H_, q, col, L, n=13, dav=True, seme=1): # capelli lunghi e spettinati
    D_ = random.Random(seme)
    for i in range(n):
        a = -.30 + i / (n - 1) * (pi + .60) + .12 * (D_.random() - .5); l = L * (.75 + .5 * D_.random()); c = V(col) * (.75 + .5 * D_.random()); g = .10 * (D_.random() - .5)
        peso(tinta_(tubo(curva([H_(.070 * cos(a), .015 + .080 * sin(a), .105), H_(.106 * cos(a), .015 + .124 * sin(a), .035), H_(.122 * cos(a + g), .025 + .136 * sin(a + g), -.045 - l * .3), H_((.112 + .03 * D_.random()) * cos(a + 2 * g), .035 + .128 * sin(a + 2 * g), -.05 - l)], 3), [x * q * (.8 + .4 * D_.random()) for x in (.022, .027, .030, .031, .030, .028, .024, .018, .012, .004)], pelo_, 6), c), 6)
    if dav: # la frangia arruffata
        for x in (-.062, -.032, -.004, .026, .058): d = .018 * (D_.random() - .5); peso(tinta_(tubo(curva([H_(x * .4, -.045, .118), H_(x, -.112 + abs(x) * .35, .092), H_(x * 1.25 + d, -.124 + abs(x) * .55, .054 - .016 * D_.random())], 3), [y * q for y in (.018, .021, .020, .018, .014, .009, .003)], pelo_, 6), V(col) * (.8 + .4 * D_.random())))
TESTA = lambda yt, zt, k, q: (lambda x, y, z: (x * q, yt * k + y * q, zt * k + z * q))
def denti_(P, k, n=7): [peso(tinta_(tubo([P(.092 * cos(a), -.112 * sin(a) - .026, 1.43 - .060 * sin(a)), P(.098 * cos(a), -.128 * sin(a) - .030, 1.385 - .068 * sin(a))], [.0105 * k, .003 * k], ossi, 6), OSSO)) for a in [(i + 1) / (n + 1) * pi for i in range(n)]]; peso(tinta_(tubo(curva([P(-.098, .0, 1.46), P(-.070, -.100, 1.405), P(0, -.140, 1.375), P(.070, -.100, 1.405), P(.098, .0, 1.46)], 4), .0055 * k, stof, 5), (.16, .085, .04)))
def lancia(k, p, L=1.12): # asta storta, punta di selce legata
    a = [p + V((.012 * sin(i * 1.7) * k, -.02 * k * (i / 8 * 2 - 1), (-1.0 + (L + 1.0) * i / 8) * k)) for i in range(9)]; return [peso(tinta_(tubo(a, .0185 * k, legni, 7), LEGNO, 5, .3)), peso(tinta_(tubo([p + V((0, -.02 * k, (L - .07) * k)), p + V((0, -.02 * k, (L + .03) * k))], .027 * k, stof, 7), (.42, .31, .19))), peso(tinta_(dritto(ogg(mesh([p + V((x * k, y * k, (L + z) * k)) for x, y, z in ((-.047, -.02, .06), (.040, -.02, .08), (.004, -.044, .07), (-.004, .004, .07), (.004, -.02, .29), (0, -.02, -.02), (-.030, -.026, .17), (.028, -.014, .19))], [(0, 2, 6), (2, 4, 6), (2, 7, 4), (2, 1, 7), (1, 3, 7), (3, 4, 7), (3, 6, 4), (3, 0, 6), (0, 5, 2), (2, 5, 1), (1, 5, 3), (3, 5, 0)]), ossi)), (.36, .35, .36), 30, .3))]
fasce_ = lambda col: (lambda k, P, s: [pelliccia(lambda x, y, z: P(x + s * .098, y + .012, z), [(.44, .060), (.34, .062), (.22, .057), (.13, .062)], 9, col, 1, 1, 0, .05, 0, 3 + s)] + [peso(tinta_(tubo([P(s * .098 + .070 * cos(a), .010 + .070 * sin(a), z + .03 * sin(a)) for a in [i / 9 * TAU for i in range(9)]], .008 * k, stof, 4, True), (.30, .20, .11))) for z in (.20, .31, .41)])
# ---------- il cacciatore Neanderthal: tarchiato, arcata forte, capelli e barba rossi, pelle d'orso ----------
def v_nea(k, P, yt, zt, q):
    pelliccia(P, [(1.30, .172), (1.20, .170), (1.08, .164), (.98, .166), (.88, .188), (.76, .206), (.70, .212)], 20, ORSO, 1.12, 1.04, -.004, .15, .15, 3); cinta(P, k); H_ = TESTA(yt, zt, k, q); ciocche(H_, q, (.40, .125, .032), .06, 13, True, 2); D_ = random.Random(8)
    for i in range(9): x = -.064 + i * .016; peso(tinta_(tubo(curva([H_(x, -.098 + abs(x) * .55, -.070), H_(x * 1.25, -.132 + abs(x) * .5, -.115), H_(x * 1.05, -.122 + abs(x) * .4, -.165 - .035 * D_.random())], 3), [.017 * q, .020 * q, .020 * q, .018 * q, .015 * q, .010 * q, .003 * q], pelo_, 6), V((.42, .135, .035)) * (.8 + .4 * D_.random())), 5)
    peso(tinta_(palla(H_(0, -.132, .000), (.019 * q, .026 * q, .024 * q), stof, 10), (.74, .42, .30)))
abitante('paleo_a', 1.68, 4600, (.40, .125, .032), (.74, .46, .33), 1.18, 1.30, dict(corpo=v_nea, gamba=fasce_(ORSO)), lancia, barba=(.42, .135, .035), fronte=.55, arcata=.8)
# ---------- la donna: pelliccia fulva, capelli lunghi scuri, il piccolo che spunta da dietro la spalla ----------
def v_donna(k, P, yt, zt, q):
    pelliccia(P, [(1.37, .152), (1.25, .158), (1.13, .154), (1.01, .154), (.89, .186), (.77, .206), (.65, .220), (.57, .228)], 20, FULVA, 1.05, 1.0, -.004, .14, .05, 5); tracolla(P, k, FULVA, -1); cinta(P, k, 1.0, .162); ciocche(TESTA(yt, zt, k, q), q, (.085, .042, .02), .27, 14, True, 5); denti_(P, k, 5)
    c = V(P(.150, .115, 1.545)); r = .070 * k; peso(tinta_(palla(c, (r, r * .98, r), stof, 14), (.72, .45, .32)), 6); peso(tinta_(palla(c + V((0, .018 * k, .020 * k)), (r * 1.03, r * .98, r * .92), pelo_, 14), (.20, .095, .04)), 6); [peso(palla(c + V((s * .026 * k, -r * .90, .006 * k)), (.0135 * k,) * 3, m, 8)) for s in (-1, 1) for m in (nero,)]; [peso(palla(c + V((s * .026 * k - .003 * k, -r * .90 - .012 * k, .011 * k)), (.004 * k,) * 3, luce_, 5)) for s in (-1, 1)]; peso(palla(c + V((0, -r * .97, -.026 * k)), (.012 * k, .006 * k, .008 * k), mat('bocca_v', (.30, .03, .03), .5), 7)); [peso(tinta_(tubo([c + V((x * k, 0, r)), c + V((x * 2 * k, -.012 * k, r + .035 * k))], [.009 * k, .002 * k], pelo_, 5), (.20, .095, .04))) for x in (-.012, .004, .018)]
    ciuffi(lambda x, y, z: (c.x + x * k, c.y + y * k, c.z + z * k), [(-.045, .070, .14, 0), (-.12, .082, .15, 0), (-.20, .078, .15, 0)], 10, GRIGIA, 1.0, 1.0); peso(tinta_(palla(c + V((0, .01 * k, -.17 * k)), (.070 * k, .070 * k, .13 * k), pelo_, 10), GRIGIA[2]))
abitante('paleo_b', 1.64, 4800, (.085, .042, .02), (.60, .355, .235), 1.17, .95, dict(corpo=v_donna, gamba=fasce_(RENNA)), fronte=.85, arcata=.15)
# ---------- il vecchio: barba lunga grigia, pelliccia di lupo fino ai piedi, bastone ----------
def bastone(k, p): c = curva([p + V((.01 * k, 0, -.80 * k)), p + V((-.02 * k, 0, -.1 * k)), p + V((.02 * k, -.01 * k, .42 * k)), p + V((-.02 * k, -.02 * k, .62 * k)), p + V((-.10 * k, -.02 * k, .66 * k))], 4); return [peso(tinta_(tubo(c, [(.019 + .010 * i / 16) * k for i in range(17)], legni, 7), LEGNO, 5, .3)), peso(tinta_(palla(p + V((-.105 * k, -.02 * k, .655 * k)), (.040 * k,) * 3, legni, 8), LEGNO, 5, .3))]
def v_vecchio(k, P, yt, zt, q):
    pelliccia(P, [(1.42, .172), (1.30, .172), (1.17, .166), (1.04, .164), (.90, .186), (.76, .206), (.62, .222), (.48, .236), (.38, .244)], 20, GRIGIA, 1.18, 1.04, -.002, .16, 0, 7); cinta(P, k, 1.0, .176); H_ = TESTA(yt, zt, k, q); ciocche(H_, q, (.56, .54, .50), .22, 13, False, 8); D_ = random.Random(4)
    for i in range(7): x = -.045 + i * .015; peso(tinta_(tubo(curva([H_(x, -.110 + abs(x) * .6, -.085), H_(x * 1.15, -.140 + abs(x) * .5, -.16), H_(x * .7, -.125, -.25 - .05 * D_.random())], 3), [.017 * q, .019 * q, .019 * q, .017 * q, .014 * q, .009 * q, .003 * q], pelo_, 6), V((.60, .58, .54)) * (.85 + .3 * D_.random())), 5)
abitante('paleo_c', 1.66, 4700, (.56, .54, .50), (.66, .42, .30), 1.15, 1.04, dict(corpo=v_vecchio), bastone, barba=(.60, .58, .54), fronte=.75, arcata=.45)
# ---------- il bimbo: testa grande, capelli arruffati, pelliccia di renna, un osso in mano ----------
def osso_(k, p): return [peso(tinta_(tubo([p + V((0, .06 * k, -.03 * k)), p + V((0, -.26 * k, .10 * k))], .022 * k, ossi, 7), BIANCO))] + [peso(tinta_(palla(p + V((s * .024 * k, y * k, z * k)), (.030 * k,) * 3, ossi, 8), BIANCO)) for s in (-1, 1) for y, z in ((.07, -.035), (-.27, .105))]
def v_bimbo(k, P, yt, zt, q):
    pelliccia(P, [(1.36, .152), (1.22, .158), (1.08, .156), (.94, .172), (.80, .196), (.70, .210)], 16, RENNA, 1.05, 1.0, -.004, .16, .06, 9); tracolla(P, k, RENNA, -1); cinta(P, k, 1.0, .166); H_ = TESTA(yt, zt, k, q); ciocche(H_, q, (.20, .095, .035), .045, 13, True, 11); D_ = random.Random(6)
    for i in range(9): a = i * 2.4; r = .02 + .055 * ((i * .37) % 1); peso(tinta_(tubo(curva([H_(r * cos(a), .015 + r * sin(a), .110), H_(1.5 * r * cos(a), .015 + 1.5 * r * sin(a), .150), H_(2.2 * r * cos(a) + .02, .015 + 2.2 * r * sin(a), .172 + .03 * D_.random())], 3), [.018 * q, .019 * q, .018 * q, .015 * q, .011 * q, .007 * q, .002 * q], pelo_, 6), V((.20, .095, .035)) * (.8 + .5 * D_.random())))
abitante('paleo_d', 1.10, 3900, (.20, .095, .035), (.68, .42, .29), 1.52, .92, dict(corpo=v_bimbo), osso_, fronte=.8, arcata=.1)
# ---------- il cacciatore sapiens: alto, pelle scura, riccioli neri, pelle di renna su una spalla, lancia ----------
def v_sap(k, P, yt, zt, q):
    pelliccia(P, [(1.00, .162), (.90, .188), (.80, .202), (.72, .212)], 20, RENNA, 1.06, .98, .004, .15, 0, 11); cinta(P, k, 1.02, .160); denti_(P, k, 7); c = curva([P(.13, -.095, 1.02), P(.02, -.150, 1.22), P(-.125, -.075, 1.43), P(-.150, .03, 1.475), P(-.09, .125, 1.36), P(.04, .150, 1.18), P(.14, .085, 1.02)], 4); peso(tinta_(tubo(c, [(.040 + .014 * (.5 + .5 * sin(i * 2.7))) * k for i in range(len(c))], pelo_, 8), lambda x: V(RENNA[0]) * (1.05 + .55 * nz(x, 12))), 20); H_ = TESTA(yt, zt, k, q); D_ = random.Random(9)
    for i in range(46): # i riccioli
        z = .125 - .150 * (i + .5) / 46 * 1.05; a = i * 2.399963; r = math.sqrt(max(0, 1 - ((z - .03) / .108) ** 2)); y = .018 + .118 * r * sin(a)
        if y < -.070 and z < .070: continue
        peso(tinta_(palla(H_(.100 * r * cos(a), y, z), ((.021 + .006 * D_.random()) * q,) * 3, pelo_, 7), V((.040, .025, .020)) * (.8 + .7 * D_.random())), 4)
abitante('paleo_e', 1.80, 4600, (.032, .020, .016), (.33, .17, .095), 1.12, 1.06, dict(corpo=v_sap, gamba=fasce_(RENNA)), lambda k, p: lancia(k, p, 1.0), barba=(.034, .022, .018))
# ---------- gli ominidi del falo': pelosi, un po' curvi, arcata forte e faccia simpatica ----------
def irsuto(id, H, tri, col, carne_c, curvo, braccio, muso, fronte, arcata, cranio, spalle, mano, extra): # col: tre toni di pelo
    nuova(id, tri); k = H / 1.72; pe, sk, pt = mat('pelo_' + id, col[0], .95), mat('carne_' + id, carne_c, .6), mat('petto_' + id, tuple(.45 * a + .55 * b for a, b in zip(col[1], carne_c)), .95); P = lambda x, y, z: (x * k, y * k, z * k); ys, zs = -.34 * curvo, 1.42 - .15 * curvo; yt, zt = ys - .16 * curvo - .015, zs + .215 - .06 * curvo; q = k * cranio; vx = .016 * k; D_ = random.Random(len(id) + tri)
    pel = lambda p, n, c: c * (1 + .34 * nz(p, 4 / k) + .34 * nz((p.x * 30 / k, p.y * 30 / k, p.z * 6 / k), 1)) * (.80 + .26 * (.5 - .5 * n.y))
    def arruffa(o, g=.017):
        for v in o.data.vertices: p = v.co; v.co = p + v.normal * g * k * (.4 + nz((p.x * 24 / k, p.y * 24 / k, p.z * 5 / k), 1))
        return peso(o, 1.7)
    arruffa(fondi([tubo(curva([P(0, .02, .90), P(0, .015 - .03 * curvo, 1.06), P(0, ys * .55, 1.24 - .07 * curvo), P(0, ys, zs), P(0, (ys + yt) / 2, (zs + zt) / 2)], 4), [x * k for x in (.140, .142, .142, .140, .138, .140, .146, .152, .157, .158, .152, .138, .118, .095, .078, .070, .066)], pe, 18), palla(P(0, ys * .8 - .040, 1.27 - .09 * curvo), (.140 * k * spalle, .105 * k, .15 * k), pe, 16), palla(P(0, ys * .8 - .085, 1.25 - .09 * curvo), (.092 * k * spalle, .075 * k, .115 * k), pt, 14), palla(P(0, .03, .93), (.158 * k, .135 * k, .130 * k), pe, 16), palla(P(0, -.075, 1.04), (.135 * k, .115 * k, .135 * k), pe, 14)] + [palla(P(s * .150 * spalle, ys + .01, zs - .01), (.088 * k, .080 * k, .080 * k), pe, 14) for s in (-1, 1)], vx, pel, 2, pelo_))
    L = [tubo([P(0, ys * .9 + yt * .1, zs + .02), P(0, yt, zt - .05)], .058 * k, sk, 12)]; testa(L, H, yt * k, zt * k, q, pe, sk, muso, fronte, arcata); peso(fondi(L, .0115 * k, pel, 2), 8); y, z = yt * k, zt * k
    for s in (-1, 1): occhio2((s * .036 * q, y - .110 * q, z + .006 * q), .0205 * q); [palla((s * .011 * q, y - (.128 + .02 * muso) * q, z - (.008 + .01 * muso) * q), (.0052 * q,) * 3, nero, 5)]
    w = .034 + .012 * muso; yb = y - (.112 + .092 * muso) * q; peso(palla((0, yb + .004 * q, z - .060 * q), (w * q, .016 * q, .0165 * q), mat('bocca_s', (.075, .018, .014), .5), 12)); peso(palla((0, yb - .006 * q, z - .0535 * q), (w * .86 * q, .013 * q, .0085 * q), mat('denti', (.92, .90, .84), .4), 10)); H_ = TESTA(yt, zt, k, q)
    for i in range(20): # la criniera corta sulla testa e i basettoni
        a = i * 2.4; r = .018 + .060 * ((i * .37) % 1); peso(tinta_(tubo(curva([H_(r * cos(a), .020 + r * sin(a), .100), H_(1.5 * r * cos(a), .024 + 1.55 * r * sin(a), .128 + .03 * D_.random()), H_(2.0 * r * cos(a), .045 + 2.0 * r * sin(a), .124 + .05 * D_.random())], 3), [.022 * q, .023 * q, .021 * q, .018 * q, .013 * q, .008 * q, .002 * q], pelo_, 6), V(col[0]) * (.8 + .7 * D_.random())))
    for s in (-1, 1): [peso(tinta_(tubo(curva([H_(s * .088, .010 - i * .022, .030 - i * .014), H_(s * .104, -.004 - i * .026, -.035 - i * .012), H_(s * .084, -.020 - i * .026, -.105 - .03 * D_.random())], 3), [.017 * q, .020 * q, .020 * q, .017 * q, .013 * q, .008 * q, .002 * q], pelo_, 6), V(col[1]) * (.75 + .5 * D_.random()))) for i in range(3)]
    for s, n in ((-1, 'gamba_d'), (1, 'gamba_s')): a = P(s * .088, .02, .90); g = .07 * curvo; o = fondi([tubo(curva([a, P(s * .105, -.03 - g, .50), P(s * .095, .03, .10)], 4), [x * k for x in (.108, .106, .098, .086, .072, .072, .070, .064, .054)], pe, 14)], vx, pel, 1, pelo_); arruffa(o, .014); f = fondi([palla(P(s * .10, -.055, .035), (.046 * k, .112 * k, .036 * k), sk, 14)] + [palla(P(s * .10 + (i - 2) * .019, -.158 + .006 * abs(i - 1.5 + s), .026), (.0125 * k, .020 * k, .016 * k), sk, 8) for i in range(5)], .008 * k, pel, 1); perno(n, a, [o, f])
    for s, n in ((-1, 'braccio_d'), (1, 'braccio_s')):
        a = P(s * .178 * spalle, ys + .01, zs - .03); b = P(s * (.215 * spalle + .03), ys - .02, zs - .30 * braccio); c_ = P(s * (.20 * spalle + .03), ys - .13, zs - .56 * braccio); m = V(c_) + V((0, -.02 * k, -.05 * k)); o = fondi([tubo(curva([a, b, c_], 4), [x * k for x in (.074, .070, .062, .056, .053, .057, .055, .047, .035)], pe, 12)], vx, pel, 1, pelo_); arruffa(o, .014)
        h = mano_(c_, s, k * 1.12, sk, pel); perno(n, a, [o, h])
        if s < 0: perno('mano_d', m, mano(k, m))
    extra(k, P, H_, q, D_, col)
def omi_x(k, P, H_, q, D_, col): # il pizzetto arruffato
    for i in range(7): x = -.045 + i * .015; peso(tinta_(tubo(curva([H_(x, -.098 + abs(x) * .7, -.096), H_(x * 1.2, -.112 + abs(x) * .6, -.130), H_(x, -.098 + abs(x) * .4, -.160 - .025 * D_.random())], 3), [y * q for y in (.013, .016, .016, .014, .011, .007, .002)], pelo_, 6), V(col[0]) * (.8 + .6 * D_.random())))
irsuto('omi_a', 1.42, 4900, ((.115, .058, .028), (.185, .098, .048), (.066, .034, .018)), (.40, .225, .145), .30, 1.12, .55, .40, .8, 1.16, 1.12, osso_, omi_x)
# ---------- zio Vania in persona: vecchio, pelo d'argento, barbone bianco, sopracciglia folte e un ramo con le foglie in mano ----------
def ramo(k, p): L = [peso(tinta_(tubo(curva([p + V((.01 * k, .02 * k, -.42 * k)), p, p + V((.03 * k, -.03 * k, .40 * k)), p + V((-.02 * k, -.02 * k, .78 * k))], 4), [x * k for x in (.024, .024, .023, .022, .021, .020, .019, .018, .017, .015, .013, .010, .006)], legni, 7), LEGNO, 5, .3))]; D_ = random.Random(12); return L + [piuma(p + V((.03 * k * D_.random(), -.03 * k, (.26 + .035 * i) * k)), (cos(i * 2.1), .5 * sin(i * 2.1), .75), (.17 + .06 * D_.random()) * k, .105 * k, (.06, .19, .03), (.22, .44, .07), (.3, -1, .2)) for i in range(17)]
def zio_x(k, P, H_, q, D_, col):
    B = V((.74, .71, .64))
    for i in range(13): x = -.072 + i * .012; peso(tinta_(tubo(curva([H_(x, -.104 + abs(x) * .75, -.084), H_(x * 1.35, -.150 + abs(x) * .6, -.165), H_(x * 1.05, -.135 + abs(x) * .3, -.275 - .07 * D_.random() + abs(x) * .7)], 3), [y * q for y in (.015, .020, .022, .021, .018, .012, .003)], pelo_, 6), B * (.82 + .36 * D_.random())), 8)
    for s in (-1, 1): [peso(tinta_(tubo(curva([H_(s * (.014 + .015 * i), -.128 + .004 * i, .036 + .004 * i), H_(s * (.022 + .018 * i), -.150 + .008 * i, .054 + .004 * i), H_(s * (.034 + .022 * i), -.146 + .012 * i, .046 + .010 * i)], 3), [y * q for y in (.008, .010, .011, .010, .008, .005, .002)], pelo_, 5), B * (.85 + .3 * D_.random())), 8) for i in range(4)]
irsuto('zio', 1.46, 5400, ((.27, .245, .215), (.40, .375, .335), (.17, .15, .135)), (.34, .185, .13), .36, 1.14, .50, .35, .75, 1.18, 1.08, ramo, zio_x)
# ---------- la parete da dipingere: un lastrone di roccia ----------
nuova('parete', 1600); ro = mat('roccia_p', (.56, .45, .33), .95); D_ = random.Random(3)
def masso_(x, y, z, a, b, c, g, h): o = box(-a, a, -b, b, -c, c, ro, .25); o.data.transform(Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(g), 4, 'Y') @ Matrix.Rotation(math.radians(h), 4, 'Z')); return o
L = [masso_(-3.6, 1.55, 1.9, 2.0, 1.2, 2.9, 6, 7), masso_(-1.1, 1.45, 2.6, 2.1, 1.3, 3.5, -3, -3), masso_(1.7, 1.55, 2.4, 1.9, 1.3, 3.4, 4, 5), masso_(4.0, 1.75, 1.6, 1.7, 1.3, 2.7, -8, -8), masso_(.4, 2.3, 4.6, 2.6, 1.1, 1.5, 5, 2), masso_(-5.6, 1.6, .4, .9, 1.0, 1.4, 14, 20), masso_(5.9, 1.5, .3, .9, .9, 1.2, -16, -15), masso_(-2.4, -.1, -.1, .8, .6, .7, 12, 30), masso_(3.0, -.2, -.15, .7, .6, .6, -10, 50)]
def strati_(p, n, c): return c * (1 + .20 * nz(p, .8) + .10 * sin(p.z * 5.2 + 2.2 * nz(p, .5)) + .14 * nz(p, 3.0)) * (.70 + .30 * min(1, max(0, p.z) / 1.2))
o = fondi(L, .15, strati_, 2)
for v in o.data.vertices: p = v.co; q = .20 * nz((p.x * .55, p.y * .55, p.z * .9), 1) + .085 * nz(p, 1.9) + .03 * nz(p, 5); d = v.normal; p.x += d.x * q * 1.5; p.y += d.y * q; p.z += d.z * q * 1.5
# ---------- il cartello di Zio Vania: due pali storti e sei assi legate; il disegno lo mette il gioco ----------
nuova('vania', 1900); D_ = random.Random(21); chiaro = pitt('asse_chiara', .9)
for i in range(6): # le assi: larghe 8.4, tutte insieme alte 7.0, dal basso in alto da z 3.0 a 10
    z0, z1 = 3.0 + i * 1.17, 3.0 + i * 1.17 + 1.12; e = [.22 * (D_.random() - .5) for _ in range(4)]; n = 12; v = []
    for y in (-.13, .13):
        for h in (0, 1):
            for x in range(n + 1): X = -4.2 + e[h * 2] + (8.4 - e[h * 2] + e[h * 2 + 1]) * x / n; v.append((X, y + .03 * nz((X, i, h), .8), (z0, z1)[h] + .055 * nz((X * .8, i * 3, h * 5), 1)))
    N = n + 1; f = [(x, x + 1, N + x + 1, N + x) for x in range(n)] + [(2 * N + x + 1, 2 * N + x, 3 * N + x, 3 * N + x + 1) for x in range(n)] + [(N + x, N + x + 1, 3 * N + x + 1, 3 * N + x) for x in range(n)] + [(x + 1, x, 2 * N + x, 2 * N + x + 1) for x in range(n)] + [(0, N, 3 * N, 2 * N), (N - 1, 3 * N - 1, 4 * N - 1, 2 * N - 1)]
    o = dritto(ogg(mesh(v, f), chiaro)); peso(tinta_(o, lambda p, s=.88 + .20 * D_.random(): V((.74, .57, .36)) * s * (1 + .10 * sin(p.z * 40 + 6 * nz((p.x * .35, p.z, i), 1.2))), 1.5, .10), 40)
for x, d in ((-2.7, .12), (2.8, -.15)): peso(tinta_(tubo(curva([(x - d, .36, -4.5), (x, .33, 1.5), (x + d, .34, 6.0), (x + d * .5, .33, 10.9)], 4), [.27, .27, .26, .25, .25, .24, .24, .23, .23, .22, .21, .20, .18], legni, 9), LEGNO, 2, .35)); [peso(tinta_(tubo([(x + d * .6 + .34 * cos(a), .10 + .44 * sin(a), z + .10 * sin(a * 2)) for a in [i / 10 * TAU for i in range(10)]], .060, stof, 5, True), (.36, .26, .15))) for z in (3.55, 5.9, 8.2, 9.4)]
# ---------- il cosciotto sullo spiedo: due rami a forcella, il bastone con la manovella, la coscia che gira (pezzo: spiedo) ----------
nuova('cosciotto', 4200); D_ = random.Random(31); ZS = 2.75; carne = mat('carne_c', (.50, .19, .065), .45); taglio = mat('taglio_c', (.74, .30, .19), .5); grasso = mat('grasso_c', (.86, .66, .42), .45)
for s in (-1, 1): # le forcelle
    peso(tinta_(tubo(curva([(s * 2.55, .05, -.9), (s * 2.50, -.03, .8), (s * 2.52, 0, ZS - .28)], 4), [.15, .145, .14, .135, .13, .13, .125, .12, .115], legni, 9), LEGNO, 3, .35)); [peso(tinta_(tubo(curva([(s * 2.52, 0, ZS - .36), (s * 2.52, q * .16, ZS - .10), (s * 2.52, q * .30, ZS + .42)], 3), [.105, .10, .09, .085, .075, .065, .05], legni, 8), LEGNO, 3, .35)) for q in (-1, 1)]
def arrosto(p, n, c): # crosta dorata con le parti piu' scure e il grasso che luccica
    f = .5 + .5 * nz((p.x * 1.6, p.y * 2.2, (p.z - ZS) * 2.2), 1); g = nz((p.x * 5, p.y * 6, p.z * 6), 1); return c * (.62 + .85 * f) * (1 + .30 * g) if c[0] < .6 or p.x > -1.0 else c * (1 + .12 * g)
co = fondi([palla((-.42, 0, ZS), (1.02, .82, .80), carne, 24), palla((.42, .03, ZS + .02), (.86, .62, .60), carne, 22), palla((-.10, -.10, ZS + .22), (.80, .58, .52), carne, 18), tubo(curva([(.7, 0, ZS), (1.25, .02, ZS), (1.72, 0, ZS)], 4), [.46, .42, .37, .32, .28, .25, .23, .22, .20], carne, 14)], .055, arrosto, 4)
for v in co.data.vertices: # il taglio in fondo e' piatto
    if v.co.x < -1.20: v.co.x = -1.20 - (v.co.x + 1.20) * -.12
sp = [peso(co, 3), peso(tinta_(palla((-1.235, 0, ZS), (.07, .60, .58), pitt('taglio_v', .5), 18), lambda p: V((.88, .70, .50)) if math.hypot(p.y, p.z - ZS) > .47 else V((.76, .30, .19)) * (1 + .35 * nz((p.y * 6, p.z * 6, 1), 1)), 6, .05), 8), peso(palla((-1.29, .02, ZS - .02), (.06, .17, .16), osso, 12)), peso(tubo([(1.62, 0, ZS), (2.02, 0, ZS)], .115, osso, 9))] + [peso(palla((2.08, q * .085, ZS + q * .04), (.135, .125, .125), osso, 10)) for q in (-1, 1)] + [peso(tinta_(tubo([(-3.25, 0, ZS), (3.0, 0, ZS)], .062, legni, 8), LEGNO, 3, .3)), peso(tinta_(tubo(curva([(-3.22, 0, ZS), (-3.24, .02, ZS + .30), (-3.26, 0, ZS + .52), (-3.52, 0, ZS + .54)], 3), .052, legni, 7), LEGNO, 3, .3))] + [peso(tinta_(tubo([(x + .03 * sin(a * 2), .83 * h * cos(a), ZS + .80 * h * sin(a)) for a in [i / 14 * TAU for i in range(14)]], .035, stof, 5, True), (.30, .20, .11))) for x, h in ((-.62, 1.02), (.45, .80))]
perno('spiedo', (0, 0, ZS), sp)
bpy.ops.wm.save_as_mainfile(filepath=W + '/paleolitico.blend'); print('RISULTATO modelli', len(TUTTE)); sys.stdout.flush()
# ---------- provino (si salta aggiungendo la parola: subito) ----------
if 'subito' in sys.argv: sys.exit()
ids = 'paleo_a paleo_b paleo_c paleo_d paleo_e omi_a zio'.split()
for i, id in enumerate(ids):
    for v_, (g, z) in enumerate(((-18, 0), (150, -2.35))):
        for o in list(bpy.data.collections['modello_ori_' + id].objects):
            c = o.copy(); sc.collection.objects.link(c); c.matrix_world = Matrix.Translation((i * 1.35, 0, z)) @ Matrix.Rotation(math.radians(g), 4, 'Z') @ o.matrix_world
for id in ids + ['parete', 'vania', 'cosciotto']: bpy.data.collections['modello_ori_' + id].hide_render = True
CO = sc.collection; ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); CO.objects.link(ca); sc.camera = ca; ca.data.type = 'ORTHO'
s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 3.0; s.data.angle = .2; s.rotation_euler = (.85, .35, .2); CO.objects.link(s); wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (.42, .52, .68, 1)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 16; sc.cycles.use_denoising = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 8; sc.view_settings.view_transform = 'Standard'
sc.render.resolution_x, sc.render.resolution_y = 1900, 960; ca.data.ortho_scale = 9.6; ca.rotation_euler = (math.radians(86), 0, 0); ca.location = (4.0, -40, 2.75)
sc.render.filepath = W + '/provino_paleolitico.png'; bpy.ops.render.render(write_still=True); print('RISULTATO provino'); sys.stdout.flush()

for o in list(sc.collection.objects):
    if o.type == 'MESH': bpy.data.objects.remove(o)
for id, x, k_, g in (('cosciotto', 0, .62, 22), ('vania', 4.6, .34, -14), ('parete', 9.0, .36, -14)):
    for o in list(bpy.data.collections['modello_ori_' + id].objects):
        if o.type == 'MESH': c = o.copy(); sc.collection.objects.link(c); c.hide_render = False; c.matrix_world = Matrix.Translation((x, 0, 0)) @ Matrix.Rotation(math.radians(g), 4, 'Z') @ Matrix.Scale(k_, 4) @ o.matrix_world
sc.render.resolution_x, sc.render.resolution_y = 1500, 560; ca.data.ortho_scale = 13.4; ca.location = (4.7, -40, 4.4); sc.render.filepath = W + '/provino_cose.png'; bpy.ops.render.render(write_still=True); print('RISULTATO provino cose'); sys.stdout.flush()
