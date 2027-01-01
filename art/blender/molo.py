# The pier of the island (course 94): what stands along the planks and in the lagoon. The edge with its posts and its thick rope, the bamboo pole with a hanging lantern, the hut on
# stilts under its great roof of straw, the canoe with its float and its striped sail, the flying fish. Same tools as the furniture of the city that folds (arredi.py): shapes with their own
# shade worked out by rays, and one small sheet of pictures modelled here: straw, bamboo mat, boards, rope, hibiscus.
#   blender --background --python molo.py -- <folder> [samples] [only=paglia,forme]        then art/molo_pacco.py
# axes of every piece: y = 0 the planks of the pier (the sea is 1.7 m lower), the front (+z) looks at the road
import os; _t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'arredi.py'), encoding='utf-8').read(); exec(_t[:_t.index('# ================= the shapes =================')].replace("'facciate.py'", "'facciate.py'"))
SOLE = V3(1.30, 1.20, 1.08); schermo.__defaults__ = (.58,); _V.clear(); h = visto # the colours as they must be seen in the sun of the island
TEK, TEK2, CHIA, CANNA, CORDA, ALGA = h('#b98d5e'), h('#8a623f'), h('#d8b98a'), h('#d9bd74'), h('#e6d3a8'), h('#5f6a45'); TURC, CORAL, GIAL, PANNA = h('#2fa7a0'), h('#e8674a'), h('#f3c14b'), h('#f4ead2'); g0 = lambda k: np.random.default_rng(k)

# ================= the pictures =================
def lama(p, d, l, w, su, cur, c, k=5): # one blade of straw: from p along d, l long, bent by its weight
    u = np.linspace(0, 1, k); d = d / np.linalg.norm(d); b = np.cross(su, d); b /= np.linalg.norm(b); m = np.cross(d, b); q = p + d * (u * l)[:, None] - m * (cur * l * u * u)[:, None]; ww = w * (1 - .75 * u ** 3); V = np.stack([q - b * ww[:, None], q + m * w * .6, q + b * ww[:, None]], 1).reshape(-1, 3); return V, c * (.80 + .28 * u)[:, None].repeat(3, 1).reshape(k, 3)[:, None].repeat(3, 1).reshape(-1, 3)
def paglia(): # 2 x 2 m of roof: four rows of bundles, one over the other; it goes on by itself on every side
    g = g0(41); V, F, C = [], [], []; fq = griglia(2, 4); cs = [h(x) for x in ('#dcbb78', '#cda662', '#e6cc90', '#b98f52', '#c9a86e', '#a98350')]
    for r in range(-1, 5):
        fa = g.random(20) * .14
        for i in range(430): x = (i + g.random()) / 430 * 2.2 - .1; kx = int((x + .1) / .11) % 20; y = r * .5 + .62 + .05 * g.normal(); v, c = lama(V3(x, y, .05 + .05 * g.random()), V3(.10 * g.normal(), -1, .16 + .10 * g.random()), .62 + fa[kx] + .10 * g.random(), .0065 + .005 * g.random(), V3(0, 0, 1), .05 + .1 * g.random(), cs[g.choice(6, p=[.26, .24, .18, .14, .10, .08])] * (.86 + .28 * g.random())); F.append(fq + len(V) * 15); V.append(v); C.append(c)
    return piano((-.2, -.2, -.02), (2.4, 0, 0), (0, 2.4, 0), 'm', h('#7c5c34')) + Pz([Patch(np.concatenate(V), np.concatenate(F), np.zeros((len(V) * 15, 2)), 'm', np.clip(np.concatenate(C), 0, 1), np.zeros((len(V) * 15, 2)))]), 2, 2
def stuoia(): # 1 x 1 m of woven bamboo, two over and two under
    g = g0(42); R = piano((-.1, -.1, -.03), (1.2, 0, 0), (0, 1.2, 0), 'm', h('#6a4c2c')); n = 12; p = 1 / n
    for i in range(-1, n + 1):
        for j in range(-1, n + 1):
            su = ((i + j) % 4) < 2; a, b = (i + .5) * p, (j + .5) * p; c = (CANNA if su else h('#c6a25c')) * (.90 + .2 * g0(900 + (i % n) * (1 if su else 0) + 50 * (j % n) * (0 if su else 1)).random()); t = np.linspace(-1, 1, 6)
            for lato in (1, 0): # the strip that passes over, and the one that goes under it
                sopra_ = lato == (1 if su else 0); z = (.016 * np.cos(t * 1.1) if sopra_ else -.006 * np.cos(t * 1.1)); q = np.array([[(a + e * p * .46, b + k * p * .62, zz + .004 * (1 - e * e)) if lato else (a + k * p * .62, b + e * p * .46, zz + .004 * (1 - e * e)) for k, zz in zip(t, z)] for e in (1, 0, -1)]); R += pelle(q if lato else q[::-1], 'm', (c if sopra_ else CANNA * .86))
    return R, 1, 1
def assi(): # 2 x 2 m of boards, .2 m each, along y
    g = g0(43); R = piano((-.1, -.1, -.05), (2.2, 0, 0), (0, 2.2, 0), 'm', h('#4a3624')); cs = [h(x) for x in ('#c9a273', '#b98f61', '#d3b084', '#bf9a6c')]
    for i in range(10):
        c = cs[g.integers(4)] * (.92 + .16 * g.random()); x0 = i * .2 + .004; t = np.array([0, .03, .5, .97, 1]); z = np.array([-.014, 0, .002, 0, -.014]); R += pelle([[(x0 + a * .192, y, zz) for a, zz in zip(t, z)] for y in np.linspace(-.1, 2.1, 12)], 'm', c)
        for k in range(7): x = x0 + .02 + .15 * g.random(); y = 2.2 * g.random() - .1; L = .3 + .7 * g.random(); R += pelle([[(x - .0016, yy, .004), (x + .0016, yy, .004)] for yy in (y, min(2.1, y + L))], 'm', c * .72)
        for y in (.25, 1.25): R += Pz(q for a in (.045, .147) for q in disco(.008, 8, 'm', h('#6e625a')).t(RX(PI / 2)).t(T(x0 + a, y, .006)))
    return R, 2, 2
def corda(): # 4 m of thick rope, opened out flat: .4 m round
    R = piano((-.1, -.1, -.02), (4.2, 0, 0), (0, .6, 0), 'm', h('#9a835a')); g = g0(44)
    for i in range(-3, 28): x = i * .16; c = CORDA * (.92 + .14 * g.random()); R += tubo([(x + .30 * t, -.1 + .6 * t, .014) for t in np.linspace(0, 1, 7)], .060, 8, 'm', c, False); R += Pz(q for k in (-.03, .0, .03) for q in tubo([(x + k + .30 * t, -.1 + .6 * t, .070 - abs(k) * .5) for t in np.linspace(0, 1, 4)], .0045, 4, 'm', c * .80, False))
    return R, 4, .4
def ibisco(): # a bunch of hibiscus among big leaves, seen from the front
    g = g0(45); R = Pz()
    def foglia(x, y, a, l, w, z, c): P = np.array([[(x + math.cos(a) * u * l - math.sin(a) * v * w * math.sin(PI * min(1, u ** .75)), y + math.sin(a) * u * l + math.cos(a) * v * w * math.sin(PI * min(1, u ** .75)), z + .10 * math.sin(PI * u) - .05 * v * v - .02 * (abs(v) < .1)) for u in np.linspace(0, 1, 9)] for v in np.linspace(-1, 1, 7)]); return pelle(P, 'm', c)
    for i in range(30): a = PI * (-.12 + 1.24 * (i + .5) / 30) + .15 * g.normal(); R += foglia(.8 + .10 * math.cos(a), .30 + .08 * math.sin(a), a, .42 + .22 * g.random(), .085 + .03 * g.random(), .01 * g.random() + .004 * (i * 7 % 30), verde(.05 + .55 * g.random()))
    for (x, y, r, c) in ((.78, .66, .22, '#ee5a4a'), (.42, .46, .19, '#f6b23e'), (1.17, .50, .20, '#f27d9a'), (.80, .33, .17, '#f6b23e'), (1.02, .84, .14, '#ee5a4a')):
        c = h(c)
        for j in range(5): a = j * 2 * PI / 5 + .3 * x; P = np.array([[(x + math.cos(a + v * .58 * (1 - .25 * u)) * r * u, y + math.sin(a + v * .58 * (1 - .25 * u)) * r * u, .20 + .10 * u - .05 * u * u + .02 * math.sin(v * 9 + j) * u) for u in np.linspace(.02, 1, 8)] for v in np.linspace(-1, 1, 7)]); R += pelle(P, 'm', c * (.9 + .1 * (j % 2)))
        R += disco(r * .30, 12, 'm', c * .45).t(RX(PI / 2)).t(T(x, y, .222)) + tubo([(x, y, .2), (x + .03, y - .03, .30), (x + .05, y - .06, .38)], .012, 6, 'm', GIAL) + sfera(.026, 8, 6, 'm', GIAL).t(T(x + .05, y - .06, .385))
    return R, 1.6, 1.1
TOPPE = dict(bianco=tinta_(), globo=tinta_(1.), paglia=paglia, stuoia=stuoia, assi=assi, corda=corda, mazzo=ibisco); D_T = dict(bianco=16, globo=16, paglia=180, stuoia=128, assi=120, corda=96, mazzo=150)

# ================= the shapes =================
exec(_t[_t.index('# ================= the shapes ================='):_t.index('def lampione(')]) # forma(), carta()
def uvr(pz, du, dv, dens=1.): # the picture on a piece: the units of its own measures, moved and turned inside the patch
    for q in pz: q.uv = q.uv * dens + [du, dv]
    return pz
def canna_(P, r, n, c=CANNA, nodi=.55, l=False): # a cane of bamboo with its knots
    P = np.asarray(P, float); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); R = tubo(P, r, n, 'm', c)
    if not l:
        for s in np.arange(nodi * .7, d[-1], nodi): p = np.array([np.interp(s, d, P[:, k]) for k in range(3)]); q = np.array([np.interp(min(s + .05, d[-1]), d, P[:, k]) for k in range(3)]); k = float(np.interp(s, d, np.broadcast_to(np.asarray(r, float), (len(P),)))); R += tubo([p - (q - p) * .3, p, p + (q - p) * .6], [k * 1.02, k * 1.22, k * 1.02], n, 'm', c * .80, False)
    return R
def palo_(x, z, r, y0, y1, n, c=TEK, testa=True, l=False): # a round post with a white top; under the water it is green
    pr = [(r, y0), (r, -1.95), (r, -1.45), (r * .98, -.5), (r * .96, y1 - .22)]; R = Pz()
    if y0 < -1: R += tornio(pr[:2], n, 'm', ALGA * .7).t(T(x, 0, z)) + tornio(pr[1:3], n, 'm', ALGA).t(T(x, 0, z)) + tornio(pr[2:], n, 'm', c).t(T(x, 0, z))
    else: R += tornio([(r, y0), (r * .96, y1 - .22)], n, 'm', c).t(T(x, 0, z))
    return R + tornio([(r * .96, y1 - .22), (r * 1.08, y1 - .20), (r * 1.08, y1 - .05), (r * .85, y1 + .03), (.004, y1 + .06)] if not l else [(r * 1.05, y1 - .22), (r * 1.0, y1), (.004, y1 + .05)], n, 'm', PANNA if testa else c).t(T(x, 0, z))
def fune(a, b, giu, r, n, m, x0=0.): # a length of rope that hangs between two points
    t = np.linspace(0, 1, m + 1); P = np.asarray(a, float) + (np.asarray(b, float) - a) * t[:, None]; P[:, 1] -= giu * 4 * t * (1 - t); R = tubo(P, r, n, 'corda', (1, 1, 1), False); L = np.linalg.norm(np.diff(P, axis=0), axis=1).sum()
    for q in R: k = len(q.v) // (m + 1); q.uv = np.array([[min(3.98, .02 + x0 + L * i / m), .01 + .38 * j / (k - 1)] for i in range(m + 1) for j in range(k)])
    return R
def giri_(x, y, z, r, n, k, rr=.04): # k turns of rope round a post
    pr = [(r, y - rr)]; [pr.extend([(r + rr * .5, y + rr * (1.9 * i - .8)), (r + rr * 1.5, y + rr * 1.9 * i), (r + rr * .5, y + rr * (1.9 * i + .8))]) for i in range(k)]; return tornio(pr, n, 'm', CORDA, 180).t(T(x, 0, z))
def sponda(l=False): # 8 m of the edge: x from -4 to 4
    n = 5 if l else 10; R = Pz(); R += tubo([(-4, .15, 0), (0, .16, 0), (4, .15, 0)], .17, 5 if l else 9, 'm', TEK, False) # the log that stops the wheels
    R += cubo(8, .42, .16, 'm', TEK2, 'YZz').t(T(0, -.44, -.22)) + cubo(8, .10, .5, 'm', CHIA * .95, 'YZz').t(T(0, -.06, .02))
    for x in (-2, 2): R += palo_(x, -.24, .17, -4.2, 1.18, n, l=l) + (Pz() if l else giri_(x, .80, -.24, .165, 9, 3) + tubo([(x + .26 * math.cos(b) * 0, .16 + .23 * math.sin(b), -.02 + .25 * math.cos(b)) for b in np.linspace(0, 2 * PI, 9)], .035, 4, 'm', CORDA, False))
    r, m = (.055, 2) if l else (.055, 7); k = 4 if l else 6; R += fune((-2, .86, -.24), (2, .86, -.24), .34, r, k, m) + fune((-4, .52, -.24), (-2, .86, -.24), .0, r, k, 1 if l else 3, .2) + fune((2, .86, -.24), (4, .52, -.24), .0, r, k, 1 if l else 3, 1.)
    return R
def lume(l=False): # a bamboo pole that bends over the road, its lantern of woven cane, a bunch of hibiscus at its foot
    t = np.linspace(0, 1, 4 if l else 9); P = np.array([(0, 5.3 * u - .95 * max(0, u - .62) ** 2 * 2, -.30 + 1.75 * max(0, (u - .35) / .65) ** 2.2) for u in t]); P = np.concatenate([[(0, -.5, -.30)], P]); R = canna_(P, np.linspace(.105, .055, len(P)), 4 if l else 8, l=l); q = P[-1]; c = q + [0, -.95, 0]
    R += tubo([q, c + [0, .34, 0]], .018, 3 if l else 5, 'm', CORDA, False) + sfera(.36, 6 if l else 12, 4 if l else 8, 'globo', (1, .86, .58), 1.05).t(T(*c))
    if not l: # the cage of cane round the light, and its little roof
        for a in np.arange(4) * PI / 4: R += tubo([(c[0] + .385 * math.sin(b) * math.cos(a), c[1] + .405 * math.cos(b), c[2] + .385 * math.sin(b) * math.sin(a)) for b in np.linspace(.2, PI * 2 - .2, 13)], .017, 3, 'm', TEK2, False)
        for y in (-.15, .15): r = .385 * math.sqrt(1 - (y / .405) ** 2); R += tubo([(c[0] + r * math.cos(a), c[1] + y, c[2] + r * math.sin(a)) for a in np.linspace(0, 2 * PI, 11)], .017, 3, 'm', TEK2, False)
    R += uvr(tornio([(.56, .24), (.50, .33), (.20, .50), (.02, .58)] if not l else [(.54, .26), (.02, .58)], 6 if l else 12, 'paglia', (1, 1, 1)), .1, .1).t(T(*c))
    for x, a, k in ((-.42, .35, 1.0), (.42, -.35, .92), (0, 0, 1.12)): R += carta(V3(x, .46 * k, -.22 + .12 * (x == 0)), V3(math.sin(a), .10, math.cos(a)), V3(0, 1, 0), 1.5 * k, 1.03 * k, 'mazzo', 1.6, 1.1, nor=V3(.3 * math.sin(a), .75, .6))
    return R
def tetto_(l, X=4.5, Z0=-4.9, Z1=4.5, y0=2.55, y1=7.9, giri=4): # the great roof of straw: four rows, each one over the next, with a thick soft edge; rounded corners, sides that curve inwards
    zc, B = (Z0 + Z1) / 2, (Z1 - Z0) / 2; n = 12 if l else 28; a = np.linspace(0, 2 * PI, n + 1) + PI / 4; ex = .42; cx, cz = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** ex, np.sign(np.sin(a)) * np.abs(np.sin(a)) ** ex; R = Pz(); T_ = np.linspace(0, 1, giri + 1); cresta = 1.25
    def anello(t, su=0., fuori=0.): t = min(t, 1.); k = (1 - t) ** 1.28; rx, rz = (X - cresta) * k + cresta * (1 - t ** 6 * .25) + fuori, B * k + .16 + fuori; y = y0 + (y1 - y0) * (t ** .92) + su; onda = .035 * np.sin(a * 9 + t * 11) + .03 * np.sin(a * 17 + t * 5); return np.stack([-(rx + onda) * cx, np.full(n + 1, y) + onda * .8, zc + (rz + onda) * cz], 1)
    for i in range(giri):
        t0, t1 = T_[i], T_[i + 1]; L = [anello(t0, -.10, -.34), anello(t0, -.16, .02), anello(t0, .06, .17)] + [anello(t0 + (t1 - t0) * u, .10 * (1 - u), .17 * (1 - u) ** 1.5) for u in ((1.03,) if l else (.34, .68, 1.03))]; P = np.array(L); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=2).mean(1))]); per = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P[2], axis=0), axis=1))])
        for j in range(n): # the picture is 2 m wide: every strip has its own piece of it
            u0 = (per[j] * .97) % 1.0; w = min(.98, per[j + 1] - per[j]); q = P[:, [j, j + 1]]; vv = np.minimum(1.97, .03 + d * 1.0); R += pelle(q, 'paglia', (1, 1, 1), uv=[[(u0, v_), (min(1.98, u0 + w), v_)] for v_ in vv])
    for q in R: q.n = None
    # the ridge: a roll of straw tied with rope, and at its two ends a crest of carved feathers
    zr = zc; R += uvr(tubo([(-cresta - .55, y1 + .02, zr), (0, y1 + .10, zr), (cresta + .55, y1 + .02, zr)], .30, 6 if l else 10, 'paglia', (.94, .94, .94)), .02, .02, .50)
    for s in (-1, 1):
        for j, (an, lu) in enumerate(((.10, 1.55), (.50, 1.40), (.92, 1.1))):
            p = V3(s * (cresta + .30), y1 + .15, zr); L = []
            for u in np.linspace(0, 1, 3 if l else 6): b = an + .55 * u - .75 * u * u; L.append(p); p = p + V3(s * math.sin(b), math.cos(b), 0) * lu / (2 if l else 5)
            R += Pz(q for q in tubo(L, np.array([.10, .15, .02]) if l else np.array([.09, .135, .15, .125, .08, .015]), 4 if l else 7, 'm', GIAL * (1 - .08 * j), False))
        if not l: R += giri_(0, 0, 0, .31, 10, 3, .045).t(RX(PI / 2)).t(RY(PI / 2)).t(T(s * (cresta - .1), y1 + .04, zr))
    return R
def capanna(l=False): # the hut on stilts; its little bridge (z from 4 to 8.5) comes from the pier
    n = 5 if l else 9; R = Pz(); a_ = lambda w, d, x, z, y=0.: uvr(piano((x - w / 2, y, z + d / 2), (w, 0, 0), (0, 0, -d), 'assi', (1, 1, 1), max(1, int(np.ceil(w / 1.9))), max(1, int(np.ceil(d / 1.9)))), 0, 0)
    def piastra_(w, d, x, z, y=0.): # boards: every square of the grid takes the whole picture
        nx, nz = max(1, round(w / 2)), max(1, round(d / 2)); q = Pz()
        for i in range(nx):
            for j in range(nz): q += pelle([[(x - w / 2 + w * (i + e) / nx, y, z + d / 2 - d * (j + f) / nz) for e in (0, 1)] for f in (0, 1)], 'assi', (1, 1, 1), uv=[[(.01 + 1.98 * e, .01 + 1.98 * f) for e in (0, 1)] for f in (0, 1)])
        return q
    R += piastra_(8.4, 8.0, 0, 0) + cubo(8.5, .26, 8.1, 'm', TEK, 'XxZz', b=0).t(T(0, -.27, 0)) + cubo(8.4, .02, 8.0, 'm', TEK2 * .6, 'y').t(T(0, -.27, 0)) + piastra_(2.0, 4.6, 0, 6.3, .0) + cubo(2.1, .2, 4.6, 'm', TEK, 'Xx').t(T(0, -.21, 6.3))
    for x in (-3.9, 3.9):
        for z in (-3.7, 0, 3.7): R += palo_(x, z, .19, -4.4, 1.05 if z > -1 else .2, n, l=l)
    if not l:
        for z in (-3.7, 3.7): R += tubo([(-3.9, -1.5, z), (3.9, -.4, z)], .07, 5, 'm', TEK2, False)
        for s in (-1, 1): R += fune((s * 3.9, .78, 0), (s * 3.9, .78, 3.7), .22, .045, 5, 5) + palo_(s * 1.15, 4.0, .14, -.2, 1.0, 8) + fune((s * 1.15, .74, 4.0), (s * 1.05, .74, 8.3), .26, .045, 5, 5, .4) + palo_(s * 1.05, 8.3, .13, -.4, 1.0, 8) + fune((s * 1.15, .78, 4.0), (s * 3.9, .78, 3.7), .2, .045, 5, 4, .8)
    # the room: bamboo mats between posts, a door with its curtain, windows with turquoise shutters
    W, z0, z1, H = 3.1, -3.5, 1.1, 2.75; M_ = lambda x0, x1, y0, y1, z: uvr(Pz(q for i in range(max(1, round((x1 - x0) / 1))) for j in range(max(1, round((y1 - y0) / 1))) for q in pelle([[(x0 + (x1 - x0) * (i + e) / max(1, round((x1 - x0))), y0 + (y1 - y0) * (j + f) / max(1, round((y1 - y0))), z) for e in (0, 1)] for f in (0, 1)], 'stuoia', (1, 1, 1), uv=[[(.01 + .98 * e, .01 + .98 * f) for e in (0, 1)] for f in (0, 1)])), 0, 0)
    def finestra(w=1.5, hh=1.15): # facing +z, its foot at the origin
        q = faccia_([(-w / 2, 0, .02), (w / 2, 0, .02), (w / 2, hh, .02), (-w / 2, hh, .02)], 'm', h('#6b4a30')) + faccia_([(-w / 2 + .1, .05, .03), (w / 2 - .1, .05, .03), (w / 2 - .1, hh * .8, .03), (-w / 2 + .1, hh * .8, .03)], 'm', h('#f2c98a'))
        for s in (-1, 1): q += cubo(.10, hh + .1, .12, 'm', CHIA).t(T(s * w / 2, -.05, .06))
        q += cubo(w + .3, .11, .22, 'm', CHIA).t(T(0, -.12, .09)); k = cubo(w * .98, .06, hh * .92, 'm', TURC, b=0).t(T(0, 0, hh * .46)) # the shutter, hinged at the top and held open by a stick
        if not l: k += Pz(p for i in range(5) for p in cubo(w * .84, .025, .09, 'm', TURC * 1.15).t(T(0, .06, .14 + i * .185)))
        return q + k.t(RX(.72)).t(T(0, hh + .10, .10)) + (Pz() if l else tubo([(w * .36, .05, .12), (w * .36, hh * .50, .80)], .022, 4, 'm', CANNA, False))
    lato = lambda: M_(-2.3, 2.3, .0, H, 0) + finestra().t(T(-.1, 1.05, 0))
    R += lato().t(RY(PI / 2)).t(T(W, 0, (z0 + z1) / 2)) + lato().t(RY(-PI / 2)).t(T(-W, 0, (z0 + z1) / 2)) + M_(-W, W, 0, H, 0).t(RY(PI)).t(T(0, 0, z0)) + M_(-W, -.1, 0, H, z1) + M_(1.3, W, 0, H, z1) + M_(-.1, 1.3, 2.15, H, z1) + finestra(1.5, 1.1).t(T(-1.6, 1.0, z1))
    R += faccia_([(-.1, 0, z1 - .5), (1.3, 0, z1 - .5), (1.3, 2.2, z1 - .5), (-.1, 2.2, z1 - .5)], 'm', h('#8a5d38')) # inside, in the shade
    for s, x in ((1, .02), (-1, 1.18)): # the curtain, drawn to the two sides
        m = 3 if l else 9; t = np.linspace(0, 1, m); R += pelle([[(x + s * (w_ * u) , y, z1 - .03 + .05 * math.sin(u * 15)) for u in t] for y, w_ in ((.08, .30), (.9, .18), (2.12, .58))][::1], 'm', PANNA).t(T(0, 0, 0)) if s > 0 else pelle([[(x + s * (w_ * (1 - u)), y, z1 - .03 + .05 * math.sin(u * 15)) for u in t] for y, w_ in ((.08, .30), (.9, .18), (2.12, .58))], 'm', PANNA)
    for x, z in ((-W, z0), (W, z0), (-W, z1), (W, z1), (-.16, z1), (1.36, z1), (-W - .2, 3.5), (W + .2, 3.5)): R += canna_([(x, 0, z), (x, 2.9, z)], .115, 4 if l else 7, CANNA, .7, l)
    R += canna_([(-W - .5, 2.72, 3.5), (W + .5, 2.72, 3.5)], .10, 4 if l else 7, CANNA, .7, l)
    if not l: # the hammock, the surfboard, the lantern, the flowers on the rail
        t = np.linspace(0, 1, 9); R += pelle([[(-3.1 + 3.0 * u, 1.75 - .95 * math.sin(PI * u) - .16 * (1 - v * v) * math.sin(PI * u), 3.15 + v * .42 * math.sin(PI * u) ** .7) for u in t] for v in (1, .5, 0, -.5, -1)], 'm', CORAL); q = R[-1]; q.c[:] = np.where((np.arange(len(q.c)) % 9 % 2 == 0)[:, None], PANNA, CORAL); R += pelle([[(-3.1 + 3.0 * u, 1.72 - .95 * math.sin(PI * u) - .16 * (1 - v * v) * math.sin(PI * u), 3.15 + v * .42 * math.sin(PI * u) ** .7) for u in t] for v in (-1, 0, 1)], 'm', CORAL * .7)
        a = np.linspace(0, 2 * PI, 17); tav = lambda k, z, c: poligono([(.30 * k * math.cos(b) * (1 - .18 * math.sin(b)), 1.18 + 1.18 * k * math.sin(b), z) for b in a[:-1]], 'm', c); R += (tav(1, .03, TURC * 1.2) + tav(.80, .035, PANNA) + cubo(.07, 1.95, .01, 'm', CORAL).t(T(0, .2, .037))).t(RX(-.14)).t(T(2.35, 0, z1 + .42))
        R += sfera(.24, 10, 7, 'globo', (1, .86, .58), 1.1).t(T(.6, 2.15, 2.7)) + tubo([(.6, 2.4, 2.7), (.6, 2.8, 2.9)], .015, 4, 'm', CORDA, False)
        for s, z, k in ((-1, 3.9, 1.), (1, 3.9, 1.05), (-1, 1.3, .9), (1, -1.4, .9)): R += carta(V3(s * 3.55, .48 * k, z + .1), V3(s * .25, .1, 1), V3(0, 1, 0), 1.5 * k, 1.03 * k, 'mazzo', 1.6, 1.1, nor=V3(.2 * s, .75, .6)) + carta(V3(s * 3.9, .46 * k, z - .3), V3(s, .1, .2), V3(0, 1, 0), 1.3 * k, .9 * k, 'mazzo', 1.6, 1.1, nor=V3(.6 * s, .75, .2))
        for s in (-.28, .28): R += tubo([(-4.35, -2.3, -2.2 + s), (-4.25, .55, -2.2 + s)], .05, 5, 'm', TEK, True)
        R += Pz(q for i in range(7) for q in tubo([(-4.34 + .014 * i, -1.95 + i * .36, -2.5), (-4.34 + .014 * i, -1.95 + i * .36, -1.9)], .035, 5, 'm', CHIA, False))
    return R + tetto_(l)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'canale.py'), encoding='utf-8').read().split('def battello(')[0].replace("PIE, PIE2, LEGNO", "PIE, PIE2, LEGNO", 1)) # faccia_, trave, scafo, ponte_
def canoa(l=False): # 6 m, its float on the left; the sail is the claw of a crab, in three colours; the line of the water is y = 0
    n = 8 if l else 16; bordo = lambda z: .48 + .42 * np.abs(z) ** 3.2; K = lambda v: (lambda Y: Y * 0 + v); M = lambda v: (lambda Y: Y + v); R, riga, Y, z, hb = scafo(6.2, .46, bordo, [((.62, K(-.28)), (.94, K(.08)), TEK2), ((.94, K(.08)), (1.0, M(-.16)), CORAL), ((1.0, M(-.16)), (1.04, M(0)), PANNA)], n, .25, .85); R += ponte_(riga, Y, .16, .97, TEK, n)
    R += tubo([(-2.0, .16 + .22 * abs(u) ** 3, u * 2.1) for u in np.linspace(-1, 1, 4 if l else 9)], np.array([.03, .15, .15, .03]) if l else .15 * np.sqrt(1.02 - np.linspace(-1, 1, 9) ** 2), 5 if l else 8, 'm', PANNA)
    for zz in (-1.0, 1.0): R += tubo([(.4, .58, zz), (-.6, .74, zz), (-1.5, .62, zz), (-2.0, .28, zz)], .05, 4 if l else 6, 'm', CANNA, False)
    k = 4 if l else 10; u = np.linspace(0, 1, k + 1); piede = V3(0, .62, .9); A = np.stack([.25 * u * 0, .62 + 4.9 * u - .5 * u * (1 - u), .9 + .9 * u - 1.7 * np.sin(PI * u * .9) * .35 - .25 * u], 1); B_ = np.stack([-.9 * u ** 1.3, .62 + 2.5 * u + 1.1 * u * u, .9 - 3.3 * u + .55 * np.sin(PI * u)], 1); R += tubo(A, np.linspace(.06, .03, k + 1), 4 if l else 6, 'm', CANNA, False) + tubo(B_, np.linspace(.06, .03, k + 1), 4 if l else 6, 'm', CANNA, False)
    v = np.linspace(0, 1, 7); cs = [PANNA, CORAL, PANNA, GIAL, PANNA, TURC]
    for i in range(6): # stripes from one spar to the other, swollen by the wind
        P = np.array([[A[j] * (1 - w) + B_[j] * w + V3(-.55 * math.sin(PI * w) * u[j], .12 * math.sin(PI * w) * u[j], 0) for j in range(k + 1)] for w in (v[i], v[i + 1])]); R += pelle(P, 'm', cs[i]) + pelle(P[::-1], 'm', cs[i] * .92)
    return R
def pesce(l=False): # a flying fish, 1.4 m: it looks at +z, its long wings open
    n, m = (6, 5) if l else (12, 12); t = np.linspace(0, 1, m + 1); pr = np.array([(.005 if u in (0, 1) else .165 * math.sin(PI * u ** .62) ** .8 + .012) for u in t]); R = Pz(); a = np.linspace(0, 2 * PI, n + 1); P = np.array([[(pr[i] * .74 * math.sin(b), pr[i] * math.cos(b) + .02 * math.sin(t[i] * 3), .66 - 1.25 * t[i]) for b in a] for i in range(m + 1)]); R += pelle(P, 'm', PANNA); c = P.reshape(-1, 3); q = R[-1]; k = np.clip((c[:, 1] - .005) / .09, 0, 1)[:, None]; q.c[:] = V3(1.0, .99, .95) * (1 - k) + h('#6fc3e8') * k
    f = lambda P, c: pelle(P, 'm', c) + pelle(np.asarray(P)[:, ::-1], 'm', c * .96); w = 3 if l else 8; AL, CO = h('#c8eefb'), h('#58b4e2')
    for s in (-1, 1): # the great wings, with a darker edge; the small ones; the two halves of the tail
        for (z0, lu, la, su_, ind) in ((.34, 1.06, .36, .30, .46), (-.22, .42, .18, .08, .2)):
            u = np.linspace(0, 1, w); W_ = lambda x, v: (s * (.08 + lu * x), .05 + su_ * x - .12 * x * x, z0 - ind * x - v * la * (.40 + .60 * math.sin(PI * min(1, .25 + .7 * x))) * (1 - .55 * x ** 3)); G_ = lambda va, vb: [[W_(x, v) for x in u] for v in (va, vb)][::s]
            R += f(G_(0, .16), CO) + f(G_(.16, 1), AL)
        R += f([[(.0, .02 + s * .34 * x, -.54 - .26 * x - v * (.17 - .10 * x)) for x in (0, .5, 1)] for v in (0, 1)], CO)
        if not l: R += sfera(.040, 7, 5, 'm', h('#22303a')).t(T(s * .094, .045, .47)) + sfera(.014, 5, 4, 'm', V3(1, 1, 1)).t(T(s * .127, .062, .482))
    return R
FORME = dict(sponda=sponda, lume=lume, capanna=capanna, canoa=canoa, pesce=pesce)
if __name__ == '__main__':
    lavora({}, TOPPE, D_T, 'spec_arredi')
    if not SOLO or 'forme' in SOLO:
        X = {}
        for n, f in FORME.items():
            if os.environ.get('QUALI') and n not in os.environ['QUALI'].split(','): continue
            for l in (False, True): q = forma(f(l), 0. if n == 'pesce' else .35, 1.6); k = n + ('_l' if l else ''); X.update({f'{k}.{a}': b for a, b in q.items()}); dice(k, len(q['I']) + len(q['J']) + len(q['O']), 'triangles', len(q['P']), 'points', q['P'].min(0).round(2), q['P'].max(0).round(2))
        np.savez(os.path.join(OUT, 'forme_arredi.npz'), **X)
