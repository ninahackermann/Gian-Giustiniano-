# What the flying postwoman of the Gran Tour wears (game/postina.js): the cap of a postwoman and the leather bag with the letters sticking out. Measures and axes of the flying cockatiel (calopsitaVolo: +x her left,
# y up, the front on +z; in the game five times as big): the head is at (0, .022, .205), 4 cm of radius; the body round the line (0, -.002, z), 5.6 cm. Colours in the points, shade by rays, the bird included.
#   blender --background --python giro_posta.py -- <folder with uccello_volo.json> <folder out>      -> posta.npz (then art/giro_pacco.py)
import os, sys; AR = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; UC, FUORI = AR[0], AR[1]; sys.argv = ['x', os.path.join(FUORI, 'x.bin')]
_t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'villa_cose.py'), encoding='utf-8').read(); exec(_t[:_t.index('# ---------- the weapons of the crime')]); QQ = 1.
_a = _t.index('def griglia_('); exec(_t[_a:_t.index('def lamine(')])
BLU, BLU2, ROSSO, ORO_, NERO_, CUOIO, CUOIO2, CUOIO3, FILO, CARTA, CARTA2 = 0x2f4d9e, 0x24397c, 0xd8342c, 0xf2c14e, 0x141a2e, 0xb06a34, 0x8a4c22, 0x5f3117, 0xe3b277, 0xfff6e4, 0xf1dfc0

def cappello():
    o = Cosa(); n = 26; A = np.linspace(0, 2 * PI, n, endpoint=False); ov = lambda r, y, dz=0.: [(math.sin(a) * r, y, math.cos(a) * r * 1.06 + dz) for a in A]
    # the crown: it opens a little towards the top, which leans forward like a kepi; flat on top with a red cord round it
    prof = [(.0405, 0, 0, ROSSO), (.0412, .0015, 0, ROSSO), (.0414, .0150, 0, ROSSO), (.0402, .0156, 0, BLU2), (.0405, .030, .001, BLU), (.0438, .0480, .0035, BLU), (.0462, .0560, .005, BLU), (.0468, .0590, .0055, ROSSO), (.0450, .0618, .0055, ROSSO), (.0428, .0606, .0055, BLU2), (.030, .0618, .0055, BLU), (.012, .0628, .0055, BLU), (.0006, .0630, .0055, BLU)]
    dipinta(o, [ov(r, y, d) for r, y, d, c in prof], [[c] * n for *_, c in prof], None, True, 0, 62)
    t = np.linspace(0, 2 * PI, 49); o.piu(tubo([(math.sin(a) * .0422, .0165 + .0009 * math.sin(a * 24), math.cos(a) * .0422 * 1.06) for a in t], .0016, 6, False), None, ORO_, 2) # the golden cord over the band
    # the peak: a shiny black tongue, bent down at the sides
    U, W = np.linspace(-1.12, 1.12, 13), np.linspace(0, 1, 5); su = lambda u, v, d=0.: (math.sin(u) * (.0405 + .030 * v * math.cos(u * .80) ** .6), .0035 - .0135 * v * v - .010 * v * abs(u) ** 2 - d, math.cos(u) * .0405 * 1.06 + .034 * v * math.cos(u * .80) ** .6)
    dipinta(o, [[su(u, v) for u in U] for v in W], [[0x46557e if .30 < v < .70 and abs(u + .35) < .32 else NERO_ for u in U] for v in W], None, False, 1, 80); dipinta(o, [[su(u, v, .0022) for u in U[::-1]] for v in W], [[0x3c2a22] * len(U)] * len(W), None, False, 0, 80); o.piu(tubo([su(u, 1, .0011) for u in U], .0017, 5, False), None, ORO_, 2)
    # the badge: a golden disc with two little wings
    M = T(0, .034, .0455) @ RX(-.16); o.piu(giro([(.0005, .0030), (.0060, .0026), (.0084, .0010), (.0090, -.0010)], 16), M @ RX(PI / 2), ORO_, 2); o.piu(giro([(.0005, .0040), (.0032, .0036), (.0042, .0022)], 12), M @ RX(PI / 2), ROSSO, 1)
    for s in (-1, 1):
        for k, (an, lu) in enumerate(((.30, .0200), (.02, .0180), (-.26, .0140))): b = an; o.piu(sfera_(1, 1), M @ T(s * (.006 + lu * .5 * math.cos(b)), lu * .5 * math.sin(b) + .0035 - .0026 * k, -.0006 - .0045 * k * .3) @ RZ(s * b) @ S(lu * .5, .0026, .0016), ORO_, 2)
    return o

def busta(w, h, seme): # an envelope for abroad: front on +z, its foot at the origin; red and blue dashes all round
    o = Cosa(); g = np.random.default_rng(seme); o.piu(scatola(w, h, .0030, .0006, 1), T(0, h / 2, 0), CARTA, 7); b = .0062
    for z, s in ((.00172, 1), (-.00172, -1)):
        q = []; p = .0098; L = [((-w / 2 + .001, h - .001), (1, 0), (0, -1), w - .002), ((w / 2 - .001, h - .001), (0, -1), (-1, 0), h - .002), ((-w / 2 + .001, .001), (0, 1), (1, 0), h - .002)]
        for (x, y), d, e, l in L:
            m = max(2, round(l / p)); f = l / m
            for i in range(m):
                a0, a1 = i * f + f * .06, i * f + f * .58; Q = [(x + d[0] * a + e[0] * v + d[0] * v * .5, y + d[1] * a + e[1] * v + d[1] * v * .5, z) for a, v in ((a0, 0), (a1, 0), (a1, b), (a0, b))]; Q = [(min(w / 2 - .001, max(-w / 2 + .001, X)), min(h - .001, max(.001, Y)), Z) for X, Y, Z in Q]; V = np.array(Q); nz = np.cross(V[1] - V[0], V[3] - V[0])[2]; o.piu((V, np.array([[0, 1, 2], [0, 2, 3]] if nz * s > 0 else [[0, 2, 1], [0, 3, 2]])), None, ROSSO if i % 2 else 0x2f5fb4, 7)
        if s > 0: V = np.array([(w / 2 - .0195, h - .0230, z), (w / 2 - .0090, h - .0230, z), (w / 2 - .0090, h - .0090, z), (w / 2 - .0195, h - .0090, z)]); o.piu((V, np.array([[0, 1, 2], [0, 2, 3]])), None, 0xe8a12f, 7)
        else: V = np.array([(-w / 2 + .008, h - .008, z), (w / 2 - .008, h - .008, z), (0, h * .42, z * 1.25)]); o.piu((V, np.array([[0, 1, 2]])), None, CARTA2, 7) # the closed flap, on the back
    return o

def borsa(): # its own axes: x out from her side, y up, z ahead; the middle of the bag at the origin
    o = Cosa(); W, H, L = .046, .076, .112; bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(W, H, L), verts=bm.verts); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.011, segments=3, profile=.5, affect='EDGES'); V, F = dal(bm); V[:, 0] += .006 * np.cos(np.clip(V[:, 2] / L, -.5, .5) * PI) * (V[:, 0] > 0) * np.cos(np.clip(V[:, 1] / H, -.5, .5) * PI * .8); o.piu((V, F), None, CUOIO, 0, 50, colore=lambda p, n: srgb(CUOIO) * (1. + .12 * p[1] / H) * (1 - .30 * max(0., abs(n[2]) - .6)))
    # the flap: from the back edge over the top and down the front, with a round hem and a light seam
    U = np.linspace(-1, 1, 15); gi = lambda u: -H * .5 + H * (.40 - .17 * (1 - abs(u) ** 2.6)); q = [(-W / 2 + .003, H / 2 + .0015), (W / 2 - .006, H / 2 + .0035), (W / 2 + .0035, H / 2 - .005)]
    def lembo(u, k, d=0.):
        if k < 3: return (q[k][0], q[k][1], u * (L / 2 + .002))
        t = (k - 2) / 4; y1, y0 = H / 2 - .005, gi(u); y = y1 + (y0 - y1) * t; return (W / 2 + .0050 + .0062 * math.cos(u * PI / 2) * math.cos(np.clip(y / H, -.5, .5) * PI * .8) + d, y, u * (L / 2 + .002))
    dipinta(o, [[lembo(u, k) for u in U[::-1]] for k in range(7)][::-1], [[CUOIO2] * len(U)] * 7, None, False, 0, 60); o.piu(tubo([lembo(u, 6, .0006) for u in U], .0021, 5, False), None, CUOIO3, 0)
    cu = [lembo(u * .90, 6, .0010) for u in U]; o.piu(tubo([(x, y + .0062, z) for x, y, z in cu], .0011, 4, False), None, FILO, 0)
    for s in (-1, 1): # the two straps with their buckles
        z = s * .030; u = z / (L / 2); S_ = [(-W / 2 + .004, H / 2 + .003), (W / 2 - .005, H / 2 + .0052), (W / 2 + .0062, H / 2 - .006)] + [(lembo(u, 2 + 4 * t)[0] + .0017, H / 2 - .005 + (gi(u) - .010 - H / 2 + .005) * t) for t in (.35, .7, 1)]; Z = [-.0068, .0068]
        dipinta(o, [[(x, y, z + d) for d in Z[::-1]] for x, y in S_][::-1], [[CUOIO3] * 2] * len(S_), None, False, 0, 60); x, y = S_[-2]; x += .0022
        for a, b, c, d in ((0, .0085, .0024, .0200), (0, -.0085, .0024, .0200), (.0092, 0, .0190, .0024), (-.0092, 0, .0190, .0024)): o.piu(scatola(.0030, c, d, .0008, 1), T(x, y + b, z + a), ORO_, 2)
        o.piu(tubo([(x + .001, y, z - .0006), (x + .0014, y + .0085, z)], .0012, 4), None, ORO_, 2)
    # the letters that do not fit in
    for w, h, x, y, z, a, b, k in ((.082, .060, -.0095, .030, .016, .14, .10, 3), (.084, .062, -.0015, .024, -.022, -.34, -.04, 4), (.062, .052, .0060, .030, .026, .42, .02, 5)): o.con(busta(w, h, k), T(x, y, z) @ RX(a) @ RZ(b * .5) @ RY(PI / 2))
    return o

if __name__ == '__main__':
    o = Cosa(); o.con(cappello(), T(0, .0560, .1900) @ RX(-.30)); AB = T(.0790, -.0500, .0120) @ RZ(.10) @ RX(-.06); o.con(borsa(), AB)
    # the belt over the shoulder: a flat strip of leather round the body, from one end of the bag to the other
    n = 30; f = lambda a, d, e: np.array([math.sin(a) * (.0590 + d), math.cos(a) * (.0580 + d) - .001, .036 + .030 * math.cos(a) + e]); R = []
    for a in np.linspace(.42 * PI, 2.36 * PI, n): R.append([f(a, .0006, .0068), f(a, .0026, .0060), f(a, .0026, -.0060), f(a, .0006, -.0068)])
    dipinta(o, [r for r in R], [[CUOIO3, 0x7c4420, 0x7c4420, CUOIO3]] * n, None, False, 0, 70); o.piu(tubo([(f(a, .0034, 0)) for a in np.linspace(1.0 * PI, 1.9 * PI, 16)], .0009, 4, False), None, FILO, 0)
    for z in (-.046, .050): p = (AB @ np.array([-.012, .036, z, 1]))[:3]; q = f(2.36 * PI if z > 0 else .42 * PI, .002, 0); o.piu(tubo(curva([p, (p + q) / 2 + np.array([.006, .004, 0]), q], 5), .0042, 6, False), None, CUOIO3, 0)
    U = json.load(open(os.path.join(UC, 'uccello_volo.json'))); PU, IU = np.array(U['P'], float).reshape(-1, 3), np.array(U['I']).reshape(-1, 3); P, N, C, F, I = map(np.concatenate, (o.P, o.N, o.C, o.F, o.I)); petto = np.abs(PU[IU][:, :, 0]).max(1) < .075 # (the wings move: they give no shade)
    B = BVHTree.FromPolygons([tuple(x) for x in np.vstack([P, PU])], [tuple(int(k) for k in t) for t in np.vstack([I, IU[petto] + len(P)])]); *_, ao = ombre(B, P, N, C, F, I); ao = .46 + .54 * np.clip((ao - .30) / .58, 0, 1)
    np.savez(os.path.join(FUORI, 'posta.npz'), posta_p=P, posta_N=N, posta_c=np.clip(C * ao[:, None], 0, 1), posta_i=I); print('posta', len(I), 'triangles', len(P), 'points', P.min(0).round(3), P.max(0).round(3), 'ao %.2f' % ao.mean())
