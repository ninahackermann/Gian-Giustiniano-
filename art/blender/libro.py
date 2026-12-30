"""Pista "Claudy", il libro che si scrive da solo: la penna stilografica e Claudy (la stellina di terracotta che scrive), gli origami (balena, volpe, gru, barchetta,
testa e anello del drago, razzo), la luna di carta con la berretta, la gomma dispettosa.
blender --background --python libro.py -- cartella   (vuole origini.py, scena_jazz.py, terrazza_jazz.py, ballo_jazz.py e pasta.py nella cartella; poi modelli.py)"""
import sys, os
W = sys.argv[sys.argv.index('--') + 1]; O_ = open(W + '/origini.py', encoding='utf-8').read(); exec(O_[:O_.index("# ================= I MICROBI")]); import bmesh
Q_ = open(W + '/pasta.py', encoding='utf-8').read(); exec(Q_[:Q_.index("# ================= IL RIGATONE")])
def nuova(n, tri=99999): global CO; CO = bpy.data.collections.new('modello_lib_' + n); CO['triangoli'] = tri; sc.collection.children.link(CO); TUTTE.append(CO)
pi = math.pi; dopo = lambda k: list(CO.objects)[k:]; G = random.Random(8); H = lambda h: np.array(lin(h))
carta = pitt('carta', .9)
palla_ = palla
def palla(p, r, m, n=16): return palla_(p, r if hasattr(r, '__len__') else (r, r, r), m, n)
def piegato(V_, F_, col, bev=.035, pezzo=None, sp=True, m=None):
    """Un foglio piegato: V_ punti (x >= 0; quelli con x > 0 si specchiano se sp), F_ facce per indice; col(centro, normale, i) -> colore. Le pieghe sono smussate e piu' chiare."""
    v = [tuple(p) for p in V_]; f = [list(q) for q in F_]
    if sp:
        mp = {}; n0 = len(v)
        for i in range(n0):
            if abs(v[i][0]) < 1e-6: mp[i] = i
            else: mp[i] = len(v); v.append((-v[i][0], v[i][1], v[i][2]))
        for q in list(f):
            r = [mp[i] for i in q][::-1]
            if sorted(r) != sorted(q): f.append(r)
    bm = bmesh.new(); vs = [bm.verts.new(p) for p in v]
    for q in f:
        try: bm.faces.new([vs[i] for i in q])
        except ValueError: pass
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); lay = bm.faces.layers.int.new('piega'); base = {}
    for i, q in enumerate(bm.faces): q[lay] = i + 1; base[i + 1] = np.array(col(q.calc_center_median(), q.normal, i)) * (1 + .07 * (G.random() - .5))
    if bev:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=1, affect='EDGES', profile=.5, clamp_overlap=True)
        cent = {}
        for q in bm.faces: q.normal_update()
    me = bpy.data.meshes.new('o'); C = []; P = []; T = []
    grandi = sorted(((q.calc_area(), q[lay], q) for q in bm.faces), key=lambda t: -t[0]); piu = {}
    for a, i, q in grandi: piu.setdefault(i, q)
    veri = {id(q) for q in piu.values()}
    for q in bm.faces:
        c = base.get(q[lay], np.array((.8, .8, .8))); c = c if id(q) in veri else np.minimum(1, c * 1.10 + .055); k = len(P)
        for w in q.verts: P.append(tuple(w.co)); C.append(c)
        T.append(list(range(k, k + len(q.verts))))
    bm.free(); me.from_pydata(P, [], T); me.update(); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([np.clip(np.array(C), 0, 1), np.ones((len(C), 1))], 1).ravel()); me.materials.append(m or carta); o = bpy.data.objects.new('o', me); CO.objects.link(o)
    if pezzo: o['pezzo'] = pezzo
    return o
def anelli(S, chiudi=(None, None), tri=True):
    """Pelle fra sezioni: S = [(y, [(x, z) dall'alto al basso])], chiudi = punte davanti e dietro. Ogni quadretto diviso a zig-zag come una piega."""
    V_, F_ = [], []; n = len(S[0][1])
    for y, L in S: V_ += [(x, y, z) for x, z in L]
    for i in range(len(S) - 1):
        for j in range(n - 1):
            a, b, c, d = i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j
            if not tri: F_.append([a, b, c, d])
            elif (i + j) % 2: F_ += [[a, b, c], [a, c, d]]
            else: F_ += [[a, b, d], [b, c, d]]
    for q, i in ((chiudi[0], 0), (chiudi[1], len(S) - 1)):
        if q is None: continue
        k = len(V_); V_.append(q); F_ += [[i * n + j, i * n + j + 1, k] for j in range(n - 1)]
    return V_, F_
def lamina(P, sp, col, pezzo=None, m=None): # un pezzo di carta piano (o piegato) con il suo spessore: P poligoni di punti nello spazio
    bm = bmesh.new(); C = {}
    for i, q in enumerate(P):
        n = sum(((V(q[k]) - V(q[0])).cross(V(q[k + 1]) - V(q[0])) for k in range(1, len(q) - 1)), V((0, 0, 0))).normalized() * sp / 2; a = [bm.verts.new(V(p) + n) for p in q]; b = [bm.verts.new(V(p) - n) for p in q]
        L = [bm.faces.new(a), bm.faces.new(b[::-1])] + [bm.faces.new((a[k], b[k], b[(k + 1) % len(q)], a[(k + 1) % len(q)])) for k in range(len(q))]
        for j, f in enumerate(L): C[f] = np.array(col(i)) if j < 2 else np.minimum(1, np.array(col(i)) * .5 + .5)
    P_, T, K = [], [], []
    for f in bm.faces:
        k = len(P_); P_ += [tuple(v.co) for v in f.verts]; K += [C[f]] * len(f.verts); T.append(list(range(k, k + len(f.verts))))
    bm.free(); me = bpy.data.meshes.new('o'); me.from_pydata(P_, [], T); me.update(); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([np.clip(np.array(K), 0, 1), np.ones((len(K), 1))], 1).ravel()); me.materials.append(m or carta); o = bpy.data.objects.new('o', me); CO.objects.link(o)
    if pezzo: o['pezzo'] = pezzo
    return o
nero = mat('nero_l', (.015, .013, .014), .35); lucido = mat('lucido_l', (.01, .01, .012), .08, 0, 1); bianco = mat('bianco_l', (.93, .92, .88), .5); oro = mat('oro_l', (.95, .62, .16), .22, 1)
# ================= LA PENNA STILOGRAFICA: la punta tocca l'origine, il corpo sale lungo z =================
nuova('penna', 5200); TER, TES, AV = H('#c8562f'), H('#8e3418'), H('#f3e8d2')
smalto = tinto('smalto_p', None, .16, 1) if False else pitt('smalto_p', .16, 1); resina = pitt('resina_p', .12, 1); metallo = mat('oro_p', (1.0, .66, .20), .16, 1)
tornio([(.20, 1.55), (.27, 1.70), (.33, 2.1), (.35, 2.6), (.40, 3.0), (.41, 3.05)], resina, lambda r, z, a: np.array((.02, .016, .018)) * np.ones_like(np.asarray(r))[..., None] if np.ndim(r) else np.array((.02, .016, .018)), n=30)
for z0, z1, r in ((3.02, 3.16, .46), (6.15, 6.30, .55), (9.25, 9.42, .40)): tubo([(0, 0, z0), (0, 0, z1)], r, metallo, 30)
def marmo(r, z, a): t = S01(.30, .75, .5 + .5 * np.sin(np.asarray(z) * 2.3 + 2.2 * np.sin(np.asarray(a) * 2 + np.asarray(z) * .8) + 1.1 * np.sin(np.asarray(a) * 5 - np.asarray(z) * 1.7))); return mesc(H('#123a7a'), H('#2f7fd0'), t) + np.asarray(.10 * S01(.86, 1, t))[..., None]
tornio([(.44, 3.16), (.52, 3.5), (.56, 4.6), (.56, 6.15)], smalto, marmo, n=34); tornio([(.55, 6.30), (.54, 7.4), (.48, 8.6), (.40, 9.25)], smalto, marmo, n=34); tornio([(.39, 9.42), (.33, 9.75), (.18, 9.98), (.02, 10.06)], resina, lambda r, z, a: np.array((.02, .016, .018)) * np.ones_like(np.asarray(r))[..., None] if np.ndim(r) else np.array((.02, .016, .018)), n=26)
U, T_ = np.meshgrid(np.linspace(-1, 1, 17), np.linspace(0, 1, 15), indexing='ij'); Wd = .012 + .30 * np.sin(np.clip(T_ * 1.02, 0, 1) * pi * .60) ** 1.05 * (1 - .28 * S01(.72, 1, T_)); Pn = np.stack([U * Wd, -.13 * (1 - U ** 2) * T_ ** .8 - .02, T_ * 1.75], -1)
pen_ = foglio(Pn, .022, mesc(H('#ffcf5e'), H('#fff0c0'), S01(.55, .9, np.abs(U)) * .4), pitt('oro_n', .2)); pen_.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = 1
tubo([(0, -.165, .10), (0, -.175, .55), (0, -.165, .92)], .010, nero, 5); palla((0, -.158, .98), (.050, .02, .050), nero, 12)
# ================= CLAUDY: una stellina di terracotta con il basco da scrittore =================
nuova('claudy', 5200); creta = pitt('creta', .62, .15); base_c = mat('creta_b', tuple(H('#d9704a')), .62)
def argilla(p, n, c): t = .5 + .5 * noise.noise(V(p) * 2.2); q = abs(sin(p.x * 26 + 5 * noise.noise(V(p) * 3)) * sin(p.z * 24 + 4 * noise.noise(V(p) * 2.4))); g = H('#c65a36') * (1 - t) + H('#e98a60') * t; g = g * (.90 + .16 * max(0, n.z) + .05 * q); gu = max(math.exp(-((p.x - s * .30) ** 2 + (p.z - .98) ** 2) * 40) for s in (-1, 1)) * (1 if p.y < 0 else 0); return g * (1 - .5 * gu) + H('#f0503c') * .5 * gu
punte = [(sin(i / 5 * 2 * pi), cos(i / 5 * 2 * pi)) for i in range(5)]; fondi([palla((0, 0, 1.0), (.50, .36, .50), base_c, 26)] + [tubo(curva([(x * .25, 0, 1.0 + z * .25), (x * .60, 0, 1.0 + z * .60), (x * .86, -.02, 1.0 + z * .86)], 5), [.34, .32, .30, .28, .255, .23, .205, .18, .155, .13, .10], base_c, 16) for x, z in punte if z > -.5 and abs(x) > .1 or z > .9], .045, argilla, 4, creta)
[palla((s * .165, -.335, 1.10), (.085, .045, .115), lucido, 18) for s in (-1, 1)]; [palla((s * .165 + .026, -.374, 1.150), (.028, .012, .034), luce_ if 'luce_' in globals() else mat('luce_l', (1, 1, 1), .2, 0, 1, .6), 8) for s in (-1, 1)]; tubo(curva([(-.085, -.352, .93), (0, -.368, .885), (.085, -.352, .93)], 6), .014, mat('bocca_l', (.22, .04, .03), .5), 6)
k = len(CO.objects); fondi([palla((.05, .02, 1.70), (.40, .36, .13), mat('basco_b', tuple(H('#22304a')), .9), 24), palla((.02, 0, 1.63), (.27, .24, .08), mat('basco_b', tuple(H('#22304a')), .9), 18), tubo([(.10, .02, 1.80), (.13, .02, 1.92)], .025, mat('basco_b', tuple(H('#22304a')), .9), 8)], .03, lambda p, n, c: H('#22304a') * (.8 + .5 * abs(noise.noise(V(p) * 9)) + .25 * max(0, n.z)), 3, pitt('feltro', .95)); [o.data.transform(Matrix.Translation((0, 0, 1.6)) @ Matrix.Rotation(-.24, 4, 'Y') @ Matrix.Translation((0, 0, -1.6))) for o in dopo(k)]
for s, n in ((1, 's'), (-1, 'd')):
    k = len(CO.objects); fondi([tubo(curva([(s * .22, 0, .66), (s * .27, -.02, .40), (s * .28, -.04, .16)], 5), .105, base_c, 12), palla((s * .28, -.10, .09), (.13, .18, .09), base_c, 14)], .035, argilla, 3, creta); perno('gamba_' + n, (s * .22, 0, .62), dopo(k))
    k = len(CO.objects); fondi([tubo(curva([(s * .66, -.02, 1.22), (s * .86, -.12, 1.12), (s * .98, -.26, 1.02)], 5), .085, base_c, 12), palla((s * 1.0, -.30, 1.0), .115, base_c, 14)], .035, argilla, 3, creta); perno('braccio_' + n, (s * .64, -.02, 1.22), dopo(k))
k = len(CO.objects); sciar = [.33 + .02 * sin(i * 1.7) for i in range(25)]; tubo([(.40 * cos(a), .33 * sin(a), .66 + .03 * sin(3 * a)) for a in [i / 24 * TAU for i in range(24)]], .075, mat('sciarpa_l', tuple(H('#f1c04a')), .85), 10, True); sagoma([(-.10, .62), (.10, .62), (.13, .22), (-.05, .20)], -.42, -.37, mat('sciarpa_l', tuple(H('#f1c04a')), .85), .01); perno('sciarpa', (0, 0, .66), dopo(k))
# ================= LA BALENA =================
nuova('balena', 3400); BL, BL2, BI = H('#2f6fa8'), H('#1c4a7c'), H('#f3efe2')
S_ = [(-4.3, [(0, 1.35), (.95, 1.15), (1.45, .25), (.95, -.85), (0, -1.15)]), (-2.0, [(0, 2.45), (1.8, 1.95), (2.6, .35), (1.75, -1.45), (0, -1.95)]), (1.0, [(0, 2.35), (1.55, 1.85), (2.1, .45), (1.35, -1.10), (0, -1.50)]), (3.6, [(0, 1.55), (.72, 1.28), (.95, .65), (.58, .08), (0, -.12)]), (5.4, [(0, 1.95), (.26, 1.80), (.34, 1.52), (.22, 1.28), (0, 1.18)])]
tinta_b = lambda c, n, i: BI * (.93 + .1 * (i % 2)) if c.z < -.12 * abs(c.y) + .10 and n.z < .25 and c.y < 3.4 else BL * (1.0 + .22 * (i % 3 - 1)) if i % 2 else BL2 * 1.35
piegato(*anelli(S_, ((0, -5.5, .15), None)), tinta_b, .045); [palla((s * 1.78, -3.55, .52), (.10, .26, .26), bianco, 16) for s in (-1, 1)]; [palla((s * 1.86, -3.62, .50), (.08, .16, .18), lucido, 14) for s in (-1, 1)]; [palla((s * 1.93, -3.70, .58), (.03, .05, .05), bianco, 8) for s in (-1, 1)]
[tubo([(s * (1.05 + .05 * j), -4.2 + .3 * j, -.75 - .10 * j), (s * (1.45 - .02 * j), -1.9, -1.35 - .12 * j), (s * 1.0, .8, -1.2 - .1 * j)], .022, mat('piega_b', tuple(H('#b8c4cc')), .9), 4) for s in (-1, 1) for j in range(3)]
k = len(CO.objects); piegato([(0, 5.1, 1.62), (0, 6.5, 2.05), (1.5, 6.1, 2.35), (2.9, 7.3, 2.75), (1.25, 7.25, 2.35), (0, 5.3, 1.32)], [[0, 2, 1], [2, 3, 4], [2, 4, 1], [5, 1, 4], [5, 4, 3], [5, 3, 2], [5, 2, 0]], lambda c, n, i: BL * (1.05 if i % 2 else .8), .03); perno('coda', (0, 5.1, 1.55), dopo(k))
for s, n in ((1, 's'), (-1, 'd')): k = len(CO.objects); piegato([(s * x, y, z) for x, y, z in ((1.75, -2.4, -.65), (1.9, -.7, -.60), (3.6, -.7, -1.35), (4.6, .9, -1.75), (3.0, .5, -1.30), (1.8, -1.6, -.95))], [[0, 1, 2], [1, 4, 2], [2, 4, 3], [5, 2, 1], [5, 0, 2], [5, 1, 4], [5, 4, 3], [5, 3, 2]], lambda c, n, i: BL2 * 1.3 if i % 2 else BL, .03, None, False); perno('pinna_' + n, (s * 1.75, -1.6, -.65), dopo(k))
k = len(CO.objects); [lamina([[(cos(a) * r0 - sin(a) * w, -2.6 + sin(a) * r0 + cos(a) * w, z0), (cos(a) * r0 + sin(a) * w, -2.6 + sin(a) * r0 - cos(a) * w, z0), (cos(a) * r1 + sin(a) * w, -2.6 + sin(a) * r1 - cos(a) * w, z1), (cos(a) * r1 - sin(a) * w, -2.6 + sin(a) * r1 + cos(a) * w, z1)] for (r0, z0), (r1, z1) in zip(Ar[:-1], Ar[1:])], .05, lambda i: H('#dff0f8') if G.random() < .6 else H('#9fd0ea')) for j in range(9) for a, w, h in [(j / 9 * TAU + .2, .13, 3.0 + .7 * (j % 3))] for Ar in [[(.08 + .95 * t + .45 * max(0, t - .7) * 2, 2.3 + h * sin(min(1, t * 1.12) * pi * .62) - 1.6 * max(0, t - .62)) for t in [q / 8 for q in range(9)]]]]; perno('spruzzo', (0, -2.6, 2.3), dopo(k))
# ================= LA VOLPE che corre =================
nuova('volpe', 2600); VO, VS, VB, VN = H('#e2752a'), H('#b9501a'), H('#f6efe0'), H('#3a2320')
vt = lambda c, n, i: VB if c.z < 1.12 and n.z < -.2 or (c.y < -1.0 and c.z < 1.35) else VO * (1.08 if i % 2 else .86)
piegato(*anelli([(-1.35, [(0, 1.95), (.30, 1.72), (.34, 1.25), (0, .92)]), (-.1, [(0, 1.72), (.30, 1.52), (.30, 1.15), (0, .98)]), (1.05, [(0, 1.82), (.37, 1.55), (.34, 1.10), (0, .96)]), (1.6, [(0, 1.62), (.18, 1.45), (.16, 1.25), (0, 1.15)])], ((0, -1.75, 1.75), (0, 1.8, 1.45))), vt, .022)
k = len(CO.objects); piegato([(0, -2.95, 1.92), (0, -2.05, 2.62), (.52, -1.95, 2.15), (0, -2.05, 1.72), (0, -1.45, 2.45), (.34, -1.42, 2.05), (0, -1.45, 1.75), (.20, -2.45, 2.12)], [[0, 1, 7], [7, 1, 2], [0, 7, 3], [7, 2, 3], [1, 4, 2], [4, 5, 2], [2, 5, 6], [2, 6, 3], [4, 6, 5]], lambda c, n, i: VB if c.z < 2.02 else VO * (1.1 if i % 2 else .92), .016)
for s in (-1, 1): piegato([(s * .10, -1.88, 2.50), (s * .47, -1.80, 2.22), (s * .40, -1.52, 2.32), (s * .50, -1.72, 3.10)], [[0, 1, 3], [1, 2, 3], [2, 0, 3], [0, 2, 1]], lambda c, n, i: VO if i % 2 else VS, .012, None, False); palla((s * .30, -2.24, 2.20), (.05, .06, .085), lucido, 12); palla((s * .33, -2.29, 2.235), (.016, .016, .02), bianco, 6)
palla((0, -2.96, 1.93), (.075, .07, .06), lucido, 12); perno('testa', (0, -1.4, 1.95), dopo(k))
k = len(CO.objects); piegato(*anelli([(2.2, [(0, 1.80), (.26, 1.62), (.22, 1.32), (0, 1.18)]), (3.2, [(0, 2.35), (.36, 2.05), (.30, 1.62), (0, 1.42)]), (3.75, [(0, 2.42), (.27, 2.18), (.22, 1.88), (0, 1.76)])], ((0, 1.6, 1.45), (0, 4.5, 2.30))), lambda c, n, i: VB if c.y > 3.45 else VO * (1.08 if i % 2 else .88), .022); perno('coda', (0, 1.65, 1.45), dopo(k))
for s, y, n in ((1, -1.05, 'as'), (-1, -1.05, 'ad'), (1, 1.10, 'ps'), (-1, 1.10, 'pd')):
    k = len(CO.objects); d = .16 if y > 0 else 0; piegato([(s * .12, y - .20, 1.35), (s * .36, y - .20, 1.35), (s * .36, y + .26, 1.35), (s * .12, y + .26, 1.35), (s * .18, y - .06 + d, .62), (s * .30, y - .06 + d, .62), (s * .30, y + .12 + d, .62), (s * .18, y + .12 + d, .62), (s * .19, y - .20, .02), (s * .31, y - .20, .02), (s * .31, y + .06, .02), (s * .19, y + .06, .02)], [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [4, 5, 9, 8], [5, 6, 10, 9], [6, 7, 11, 10], [7, 4, 8, 11], [8, 9, 10, 11], [3, 2, 1, 0]], lambda c, n, i: VN if c.z < .62 else VO * (1 if i % 2 else .85), .014, None, False); perno('zampa_' + n, (s * .24, y, 1.28), dopo(k))
# ================= LA GRU =================
nuova('gru', 700); C1, C2 = H('#fbf7ec'), H('#dcd6c6')
piegato([(0, 0, .62), (0, -.75, .22), (0, .75, .22), (.34, 0, .18), (0, 0, -.12)], [[0, 1, 3], [0, 3, 2], [4, 3, 1], [4, 2, 3]], lambda c, n, i: C1 if i % 2 else C2, .018); piegato([(0, -.45, .34), (.11, -.38, .10), (0, -1.55, 1.42), (0, -.30, .05)], [[0, 2, 1], [1, 2, 3]], lambda c, n, i: C1 if i % 2 else C2, .012); piegato([(0, -1.60, 1.46), (.07, -1.50, 1.30), (0, -2.05, 1.08), (0, -1.46, 1.24)], [[0, 2, 1], [1, 2, 3], [0, 1, 3]], lambda c, n, i: H('#d8402c'), .010); piegato([(0, .45, .34), (.11, .38, .10), (0, 1.95, 1.40), (0, .30, .05)], [[0, 1, 2], [1, 3, 2]], lambda c, n, i: C1 if i % 2 else C2, .012)
for s, n in ((1, 's'), (-1, 'd')): k = len(CO.objects); lamina([[(s * .06, -.52, .42), (s * 1.15, -.30, .62), (s * 1.15, .26, .60), (s * .06, .52, .42)], [(s * 1.15, -.30, .62), (s * 2.35, .30, .52), (s * 1.15, .26, .60)]], .03, lambda i: C1 if i else C1 * .96); perno('ala_' + n, (s * .06, 0, .42), dopo(k))
# ================= LA BARCHETTA =================
nuova('barca', 700); b1, b2 = H('#f7f2e4'), H('#d9d2c0'); piegato([(0, -2.5, 1.45), (0, 2.5, 1.45), (.95, 0, .95), (0, -1.25, 0), (0, 1.25, 0), (.30, 0, .55)], [[0, 2, 3], [3, 2, 4], [4, 2, 1], [0, 5, 2], [5, 1, 2], [0, 3, 4]], lambda c, n, i: b1 if i % 3 else b2, .028); piegato([(0, -1.25, .62), (0, 1.25, .62), (.26, 0, .55), (0, 0, 2.55)], [[0, 2, 3], [2, 1, 3]], lambda c, n, i: b1 if i % 2 else b2, .024); lamina([[(0, -.02, 2.4), (0, -.02, 3.15), (0, .72, 3.05), (0, .72, 2.62)]], .03, lambda i: H('#d8402c')); [tubo([(s * (.985 - .30 * abs(y) / 1.9), y - .5, 1.02 + .08 * abs(y)), (s * (.985 - .30 * abs(y) / 1.9), y + .5, 1.02 + .08 * abs(y))], .012, mat('riga_l', tuple(H('#4a7fb5')), .9), 4) for s in (-1, 1) for y in (-.6, .6)]
# ================= IL DRAGO: testa, e un anello del corpo a fisarmonica =================
nuova('drago', 6500); RO, RS_, OR, TE = H('#c8261c'), H('#8c1410'), H('#f2b632'), H('#1f8a7e')
piegato(*anelli([(-3.4, [(0, 1.05), (.75, .95), (1.05, .45), (.95, .0), (0, .05)]), (-2.0, [(0, 1.25), (.80, 1.05), (1.15, .45), (1.05, -.05), (0, .0)]), (-.5, [(0, 2.15), (1.05, 1.85), (1.55, .75), (1.30, -.15), (0, -.1)]), (1.2, [(0, 2.35), (1.15, 1.95), (1.70, .60), (1.25, -.75), (0, -1.0)])], ((0, -3.95, .55), (0, 1.9, .5))), lambda c, n, i: OR if n.z < -.6 else RO * (1.1 if i % 2 else .82) if c.z > .35 else RS_ * 1.2, .030)
[palla((s * .52, -3.62, .98), (.24, .30, .20), mat('nari_l', tuple(OR), .8), 12) for s in (-1, 1)]; [palla((s * .54, -3.88, 1.00), (.09, .06, .07), nero, 8) for s in (-1, 1)]
for s in (-1, 1):
    palla((s * 1.02, -.95, 1.62), (.40, .44, .46), mat('occhio_l', tuple(H('#ffe9a0')), .25, 0, 1), 22); palla((s * 1.12, -1.30, 1.66), (.15, .12, .26), lucido, 14); palla((s * 1.20, -1.40, 1.80), (.05, .04, .07), bianco, 8)
    [lamina([[(s * (.62 + .10 * j), -1.15 + .22 * j, 2.02 + .03 * j), (s * (.86 + .10 * j), -1.05 + .22 * j, 2.02), (s * (1.25 + .22 * j), -.75 + .42 * j, 2.95 + .20 * sin(j))]], .035, lambda i: OR if j % 2 else TE * 1.4) for j in range(5)]
    tubo(curva([(s * .62, .55, 2.05), (s * .85, 1.4, 3.0), (s * 1.45, 2.4, 3.5), (s * 1.55, 3.2, 4.3)], 5), [.26, .25, .24, .23, .21, .20, .19, .17, .15, .14, .12, .10, .08, .06, .03, .01], oro, 6); tubo(curva([(s * 1.05, 1.9, 3.28), (s * 1.75, 1.9, 3.6), (s * 2.1, 2.2, 4.2)], 4), [.15, .14, .13, .12, .10, .08, .06, .04, .01], oro, 6)
    tubo(curva([(s * .85, -3.35, .72), (s * 1.9, -3.7, .95), (s * 2.9, -2.8, .6), (s * 3.9, -2.2, 1.2), (s * 4.7, -1.2, .9)], 6), [.09 - .085 * i / 24 for i in range(25)], oro, 6)
    [tubo([(s * x, y, -.02), (s * x * 1.02, y - .05, -.55 if j else -.85)], [.13, .015], bianco, 6) for j, (x, y) in enumerate(((.72, -3.35), (.95, -2.8), (1.02, -2.2), (1.08, -1.6)))]
CR = [(a, 1.0) for a in np.linspace(-.35, pi + .35, 15)]
for giro, (r1, y, c1, c2) in enumerate(((3.1, 1.6, RO, OR), (2.6, 1.35, OR, TE * 1.5))): [lamina([[(cos(a - .10) * 1.25, y, .55 + sin(a - .10) * 1.25), (cos(a + .10) * 1.25, y, .55 + sin(a + .10) * 1.25), (cos(a + .13) * r1 * .75, y + .35, .55 + sin(a + .13) * r1 * .75), (cos(a) * r1, y + 1.1, .55 + sin(a) * r1), (cos(a - .13) * r1 * .75, y + .35, .55 + sin(a - .13) * r1 * .75)]], .03, lambda i: c1 if j % 2 else c2) for j, (a, _) in enumerate(CR)]
k = len(CO.objects); piegato(*anelli([(-3.1, [(0, -.32), (.70, -.32), (.80, -.62), (0, -.75)]), (-1.6, [(0, -.42), (.90, -.38), (1.05, -.82), (0, -1.02)]), (.4, [(0, -.55), (1.05, -.45), (1.15, -1.05), (0, -1.35)])], ((0, -3.55, -.38), (0, .9, -.8))), lambda c, n, i: H('#e0605a') if n.z > .6 else OR * (1.0 if i % 2 else .85), .024); [tubo([(s * x, y, -.36), (s * x, y - .06, .10)], [.11, .012], bianco, 6) for s in (-1, 1) for x, y in ((.60, -3.05), (.78, -2.4), (.86, -1.8))]; lamina([[(-.38, -.6, -.36), (.38, -.6, -.36), (.42, -2.4, -.22), (0, -3.3, .02), (-.42, -2.4, -.22)]], .05, lambda i: H('#ff7a6a')); [tubo(curva([(x, -3.35, -.62), (x * 1.2, -3.6, -1.4), (x * 1.5, -3.2, -2.2)], 4), [.09, .085, .08, .07, .06, .045, .03, .02, .006], mat('barba_l', tuple(TE * 1.4), .9), 5) for x in (-.3, 0, .3)]; perno('mascella', (0, .3, -.45), dopo(k))
nuova('anello', 560); n = 14; A_, F_ = [], []
for i, (y, r) in enumerate(((-.85, 1.42), (-.42, 1.72), (0, 1.36), (.42, 1.72), (.85, 1.42))): A_ += [(cos(j / n * TAU) * r, y, sin(j / n * TAU) * r) for j in range(n)]
for i in range(4): F_ += [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for j in range(n)]
piegato(A_, F_, lambda c, n_, i: OR * (1 if c.y > 0 else .9) if c.z < -.75 else (RO if (c.y > -.42 and c.y < 0) or c.y > .42 else RS_ * 1.5), .02, None, False); lamina([[(0, -.75, 1.35), (0, .75, 1.35), (0, 1.05, 2.75)]], .05, lambda i: TE * 1.5); lamina([[(0, -.2, 1.35), (0, .7, 1.35), (0, .8, 2.2)]], .09, lambda i: OR)
# ================= LA LUNA con la berretta: strati di carta =================
nuova('luna', 3600); LU, LU2 = H('#ffe7a6'), H('#f0c25e'); ar = lambda cx, r, a0, a1, m: [(cx + r * cos(a), r * sin(a)) for a in np.linspace(a0, a1, m)]
def falce(R, k): a0 = 2.05; e = ar(0, R, a0 * .5 + .0, TAU - a0 * .5, 40); x0, z0 = e[0]; cx = k; r2 = math.hypot(x0 - cx, z0); b0 = math.atan2(z0, x0 - cx); return e + ar(cx, r2, TAU - b0, b0, 30)[1:-1]
for i, (R, k, y0, y1, c) in enumerate(((5.2, 2.9, 0, .35, LU2), (4.85, 2.95, -.30, 0, LU))): sagoma(falce(R, k), y0, y1, mat('luna_%d' % i, tuple(c), .9), .05)
sagoma([(-1.9, .9), (-1.0, .55), (-.55, -.2), (-1.05, -.55), (-1.9, -.5)], -.62, -.30, mat('naso_l', tuple(H('#ffd98a')), .9), .05); tubo(curva([(-3.0, -1.55, 0), (-2.3, -2.05, 0), (-1.55, -1.75, 0)], 6), .10, mat('bocca_n', (.35, .13, .08), .8), 8); CO.objects[-1].data.transform(Matrix(((1, 0, 0, 0), (0, 0, 1, -.42), (0, 1, 0, 0), (0, 0, 0, 1)))); palla((-3.5, -.36, -.85), (.55, .06, .42), mat('guancia_l', tuple(H('#f29a72')), .9), 16)
palla((-2.75, -.36, 1.05), (.58, .10, .72), bianco, 20); palla((-2.60, -.46, 1.0), (.28, .06, .40), lucido, 16); palla((-2.50, -.52, 1.16), (.08, .03, .11), bianco, 8); k = len(CO.objects); sagoma([(-3.45, 1.05)] + [(-2.75 + .70 * cos(a), 1.05 + .84 * sin(a)) for a in np.linspace(pi, 0, 14)] + [(-2.05, 1.05)], -.60, -.50, mat('palpebra_l', tuple(H('#f4cf7a')), .9), .02); perno('palpebra', (-2.75, -.5, 1.9), dopo(k))
k = len(CO.objects); sagoma([(-4.6, 2.3), (-1.2, 4.9), (.4, 6.6), (2.2, 6.9), (3.6, 5.4), (2.5, 5.9), (1.4, 5.2), (2.3, 4.0), (-3.3, .9 + 1.0)], -.72, .50, mat('berretta_l', tuple(H('#3f5fa8')), .9), .06); tubo([(-4.75, -.1, 2.2), (-3.4, -.1, 3.4), (-1.6, -.1, 4.55), (.9, -.1, 4.95), (2.35, -.1, 4.25)], .42, bianco, 12); palla((3.75, -.1, 5.2), .62, bianco, 16); [palla((x, -.76, z), (.17, .03, .17), oro, 8) for x, z in ((-.6, 5.3), (.9, 5.9), (2.2, 6.3), (-1.9, 4.6))]; perno('berretta', (-1, 0, 4.2), dopo(k))
# ================= IL RAZZO =================
nuova('razzo', 1500); r1, r2 = H('#f4efe2'), H('#d8402c'); piegato(*anelli([(y, [(r * sin(a), r * cos(a)) for a in np.linspace(0, pi, 6)]) for y, r in ((-2.2, .95), (.2, 1.10), (2.2, .95))], ((0, -4.3, 0), (0, 2.3, 0)), False), lambda c, n, i: r2 if c.y < -2.2 else r1 * (1 if i % 2 else .93), .025); [lamina([[(cos(a) * .9, .9, sin(a) * .9), (cos(a) * 2.0, 2.6, sin(a) * 2.0), (cos(a) * 1.9, 3.3, sin(a) * 1.9), (cos(a) * .85, 2.3, sin(a) * .85)]], .08, lambda i: r2) for a in (pi / 2, pi / 2 + TAU / 3, pi / 2 - TAU / 3)]; [disco((s * 1.02, -.6, .1), .42, .12, oro, 'x', 20) for s in (-1, 1)]; [disco((s * 1.09, -.6, .1), .30, .10, mat('vetro_l', tuple(H('#9fdcff')), .1, 0, 1, .4), 'x', 18) for s in (-1, 1)]
k = len(CO.objects); [lamina([[(cos(a) * .3 - sin(a) * .28, 2.3, sin(a) * .3 + cos(a) * .28), (cos(a) * .3 + sin(a) * .28, 2.3, sin(a) * .3 - cos(a) * .28), (cos(a) * .55, 4.2 + .5 * (j % 2), sin(a) * .55)]], .03, lambda i: H('#ffb62e') if j % 2 else H('#ff6a2a')) for j, a in enumerate([q / 8 * TAU for q in range(8)])]; perno('fiamma', (0, 2.3, 0), dopo(k))
# ================= LA GOMMA dispettosa =================
nuova('gomma', 4200); GR, GB, GC = H('#e8705e'), H('#4a78b0'), H('#f4ecd8')
def logora(p, n, c): t = .5 + .5 * noise.noise(V(p) * 1.4); g = (GR if p.z < 3.05 else GB) * (.90 + .16 * t); u = S01(.5, .0, p.z) * S01(.35, .7, .5 + .5 * noise.noise(V(p) * 2.6)); return g * (1 - .55 * u) + np.array((.20, .19, .20)) * .55 * u
gb = mat('gomma_b', tuple(GR), .8); fondi([box(-1.55, 1.55, -.80, .80, .05, 4.9, gb, .28)], .085, logora, 4, pitt('gomma_m', .78), 2); box(-1.62, 1.62, -.87, .87, 2.35, 3.75, mat('fascia_l', tuple(GC), .85), .05); [box(-1.63, 1.63, -.88, .88, z, z + .10, mat('riga_g', tuple(H('#22304a')), .8), .01) for z in (2.45, 3.55)]
k = len(CO.objects); [palla((s * .52, -.92, 3.02), (.34, .14, .40), bianco, 20) for s in (-1, 1)]; [palla((s * .46, -1.04, 2.96), (.15, .06, .20), lucido, 14) for s in (-1, 1)]; [palla((s * .42, -1.09, 3.05), (.045, .02, .06), bianco, 8) for s in (-1, 1)]; perno('occhi', (0, -.9, 3.0), dopo(k))
for s, n in ((1, 's'), (-1, 'd')): k = len(CO.objects); box(-.42, .42, -1.10, -.92, 3.40, 3.56, mat('riga_g', tuple(H('#22304a')), .8), .04); [o.data.transform(Matrix.Translation((s * .54, 0, 0)) @ Matrix.Translation((0, 0, 3.48)) @ Matrix.Rotation(s * .42, 4, 'Y') @ Matrix.Translation((0, 0, -3.48))) for o in dopo(k)]; perno('ciglio_' + n, (s * .54, -1, 3.48), dopo(k))
k = len(CO.objects); palla((0, -.80, 1.55), (.62, .14, .34), mat('gola_g', (.28, .03, .03), .6), 20); [box(x - .10, x + .10, -.95, -.88, 1.66, 1.86, bianco, .02) for x in (-.33, -.11, .11, .33)]; perno('bocca', (0, -.8, 1.7), dopo(k))
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/libro.blend', compress=True); print('RISULTATO modelli', len(TUTTE)); sys.stdout.flush()
