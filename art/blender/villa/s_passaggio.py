# The secret passage: a narrow stone gallery that climbs behind the walls of the house (the backs of the portraits, with holes for the eyes), then a round tower with a ramp that winds round a well.
from mobili import *
from pezzi import *
from s_cantina import torcia, ragnatela, lanterna, PIE, MATT
CX, CZ, RT = 285, 708, 78
def galleria(s0, s1, pr, mat, c, passo=6): ss = np.linspace(s0, s1, max(2, int(round((s1 - s0) / passo)) + 1)); return pelle(np.array([[su(s, u, y) for u, y in pr] for s in ss])[::-1], mat, c) # a tunnel along the road, seen from inside: profile from its left foot over the vault to its right foot
def cil(r, a0, a1, y0, y1, mat, c, n=None): # the inside of a round wall, angles from +z towards +x
    n = n or max(2, int(abs(a1 - a0) * r / 7)); A = np.linspace(a1, a0, n + 1); return pelle([[(CX + math.sin(a) * r, y, CZ + math.cos(a) * r) for a in A] for y in (y0, y1)], mat, c)
def gradini(s0, s1, u0, u1, mat='pietra', c=PIE, passo=3.2, su_=.16): # steps at the side of a ramp
    R = Pz(); S = np.arange(s0, s1, passo)
    for a, b in zip(S, S[1:]):
        y = via(b)[1] + su_ - via(a)[1]; p, q = su(a, u0, y), su(a, u1, y); d = su(b, u0, su_), su(b, u1, su_); R += pelle([[p, q], [d[0], d[1]]], mat, c) + pelle([[su(a, u0, su_), su(a, u1, su_)], [p, q]], mat, c)
    return R.luce('v')
def retro_quadro(): # a portrait seen from behind: stretcher, canvas, and two holes full of light
    le = (.56, .42, .30); R = cubo(17, 22, .5, 'lino', (.50, .42, .32), 'Z').t(T(0, -11, .1)); R += Pz(q for x in (-8, 8) for q in cubo(1.6, 22, 1.2, 'legno', le, 'XxZ').t(T(x, -11, .5))) + Pz(q for y in (-11, -.8, 9.6) for q in cubo(17, 1.6, 1.2, 'legno', le, 'YyZ').t(T(0, y, .6)))
    return V_(R) + Pz(q for x in (-2.4, 2.4) for q in disco(.95, 12, 'liscio', y=0).t(T(x, 5.2, .75) @ RX(PI / 2)).luce(E_((1.0, .72, .36), 5.0)))
def forziere(): # a small chest, open, full of golden millet
    le = (.46, .30, .20); R = cubo(13, 6, 8, 'legno', le, 'XxZz', .2) + Pz(q for x in (-5.4, 0, 5.4) for q in cubo(1.0, 6.2, 8.3, 'metallo', (.20, .19, .18), 'XxZz').t(T(x, 0, 0))); t = np.linspace(0, PI, 9); L = pelle([[(x, math.sin(a) * 3.6, 4 * math.cos(a)) for a in t] for x in (-6.5, 6.5)], 'legno', le) + pelle([[(x, math.sin(a) * 3.4, 3.8 * math.cos(a)) for a in t[::-1]] for x in (-6.5, 6.5)], 'legno', tuple(np.array(le) * .7)); R += L.t(T(0, 6, -4) @ RX(-1.25) @ T(0, 0, 4))
    g = np.random.default_rng(2); P = [[(x, 5.2 + 1.9 * math.cos(x * .24) * math.cos(z * .36) + .25 * g.random(), z) for x in np.linspace(-6.1, 6.1, 9)] for z in np.linspace(3.6, -3.6, 6)]; return V_(R + pelle(P, 'metallo', (1.0, .74, .26)) + Pz(q for i in range(16) for q in sfera(.42, 6, 4, 'metallo', (1.0, .76, .30)).t(T(g.uniform(-5, 5), 6.7 + .3 * g.random(), g.uniform(-2.6, 2.8)))))
def passaggio():
    R = Stanza('passaggio', 3.2, 1024); sc = (.50, .46, .42); le = (.50, .37, .27); to = torcia(); la = lanterna(3)
    # ---- the gallery
    ar = [(11.8, -2.5), (11.8, 16), (10.8, 21), (7.4, 25.6), (3.6, 27.4), (0, 28), (-3.6, 27.4), (-7.4, 25.6), (-10.8, 21), (-11.8, 16), (-11.8, -2.5)]; S1 = 2240
    R.add(galleria(2022, S1, ar, 'pietra', sc).luce(1.0)); R.add(nastro(2022, 2280, [(9.2, 0), (-9.2, 0)], 'lastre', (.64, .62, .59)).luce(1.3))
    for sd in (1, -1): R.add(gradini(2034, 2280, *((11.9, 9.2) if sd > 0 else (-9.2, -11.9))))
    for i, s in enumerate(np.arange(2052, S1, 26)):
        sd = 1 if i % 2 else -1; h = via(s); p = su(s, sd * 11.7, 12.5); R.ripeti('torcia', to, T(*p) @ RY(h[3] - sd * PI / 2)); q = su(s, sd * 5.6, 19.4); R.luce('punto', q, 0xff8a3a, 7600, 1.5)
        for d in (-1.5, 1.5): R.add(V_(pelle(np.array([[su(s + 13 + d, u * k, y if y < 0 else y * (.955 if k < .95 else 1)) for u, y in ar] for k in (.93, 1.0)])[::(1 if d > 0 else -1)], 'pietra', MATT)))
        R.add(V_(galleria(s + 11.5, s + 14.5, [(u * .93, y if y < 0 else y * .955) for u, y in ar], 'pietra', MATT, 3)))
    rq = retro_quadro()
    for s, sd in ((2078, 1), (2104, -1), (2156, 1), (2182, -1), (2208, 1)): p = su(s, sd * 11.6, 13.5); M = T(*p) @ RY(via(s)[3] - sd * PI / 2); R.ripeti('retro', rq, M); q = (M @ np.array([0, 5.2, 3, 1]))[:3]; R.luce('punto', q, CALDO, 420, .6)
    for s, sd, r in ((2066, 1, 9), (2118, -1, 11), (2170, 1, 9), (2222, -1, 10)): h = via(s)[3]; p = su(s, sd * 8.6, 24.0); R.add(ragnatela(r, *((PI, 1.5 * PI) if sd < 0 else (1.5 * PI, 2 * PI)), seme=s), T(*p) @ RY(h + PI) @ S(-1, 1, 1) if 0 else T(*p) @ RY(h + PI))
    # ---- the tower: round wall (cut where the library stands), its door from the gallery, the floor of the well
    aL0, aL1 = 1.20, 2.975; Y0, YL, YC = 33, 78, 114; aP0, aP1 = .80, 1.30
    R.add(cil(RT, aL1, aP0 + 2 * PI, Y0, YC, 'pietra', sc).luce(.9)); R.add(cil(RT, aP1, aL1, Y0, YL, 'pietra', sc).luce(.9)); R.add(cil(RT, aP0, aL0, 66, YC, 'pietra', sc) + cil(RT, aL0, aP1, 66, YL, 'pietra', sc))
    R.add(piano((359.9, Y0 - 2, 728.2), (4.0, 0, 9.4), (0, 38, 0), 'pietra', sc, 2, 5).luce(.9)) # between the end of the gallery and the round wall, on the right: without it there was a black slit
    R.add(tornio([(RT, Y0), (.02, Y0 + .01)], 44, 'lastre', (.48, .43, .39)).t(T(CX, 0, CZ))) # floor
    xw, zw = CX + math.sin(aL1) * RT, CZ + math.cos(aL0) * RT; R.add(piano((xw, YL, CZ + math.cos(aL1) * RT), (0, 0, zw - (CZ + math.cos(aL1) * RT)), (0, YC - YL, 0), 'pietra', sc)) # its normal: -x
    xe = CX + math.sin(aL0) * RT; ap = (330.5, 358.6); R.add(muro((xe, zw), (xw, zw), YL, YC, [(max(0, xe - ap[1]), xe - ap[0], YL, 80 + 31)], 'pietra', sc, 3, 'legno', le))
    A = np.linspace(aL0, aL1, 26); sg = lambda y, a: [(CX + math.sin(q) * RT, y, CZ + math.cos(q) * RT) for q in a]; R.add(poligono([*sg(YL, A), (xw, YL, zw)], 'assi', (.56, .44, .34), False)); R.add(poligono([*sg(YC, np.linspace(aL1, 2 * PI + math.asin((xw - CX) / RT), 40))], 'assi', (.56, .44, .34), False)); R.add(poligono([(xw, YC, zw), *sg(YC, np.linspace(math.asin((xw - CX) / RT), aL0, 14))], 'assi', (.56, .44, .34), False))
    for z in np.arange(CZ - 60, CZ + 70, 26): w = math.sqrt(RT * RT - (z - CZ) ** 2); x1 = xw if z < zw else CX + w; R.add(cubo(x1 - (CX - w), 5, 4.6, 'legno', le, 'yZz').t(T((x1 + CX - w) / 2, YC - 5, z)))
    # ---- the ramp round the well
    sa, sb = 2262, 2652; R.add(nastro(2280, sb, [(8.4, 0), (-8.8, 0)], 'lastre', (.64, .62, .59)).luce(1.3)); R.add(gradini(2280, 2640, 11.2, 8.4)); R.add(gradini(2280, 2606, -8.8, -11.9)); R.add(nastro(2604, sb, [(-8.8, .1), (-12.6, .1)], 'lastre', (.60, .54, .48)))
    R.add(nastro(sa, sb - 6, [(12.9, -3.4), (12.9, 5.0), (13.2, 5.2), (13.2, 6.0), (11.0, 6.0), (11.0, 5.2), (11.2, 5.0), (11.2, 0)], 'pietra', (.56, .52, .47)).luce('v')); q = nastro(sa, 2590, [(12.9, -3.4), (-12.4, -3.4)], 'pietra', sc); [setattr(p, 'f', p.f[:, ::-1]) for p in q]; R.add(q)
    # ---- the big stone cockatiel in the well, the ring of candles over it, lanterns and torches along the ramp
    R.add(tornio([(17, 0), (17, 2), (14, 2.6), (13, 6), (11, 7), (9.6, 12), (10.6, 13.4), (10.6, 15), (.02, 15)], 32, 'marmo', (.80, .76, .70)).t(T(CX, Y0, CZ))); R.add(statua(15).t(S(2.5)), T(CX, Y0 + 14.6, CZ) @ RY(1.7))
    K, L = corona(17, 14, (.30, .27, .24)); q = T(CX, 92, CZ); R.add(K, q); R.luce('punto', (CX, 96, CZ), CALDO, 60000, 12); R.luce('punto', (CX, 74, CZ), CALDO, 22000, 9)
    for i, s in enumerate(np.arange(2292, 2620, 36)):
        h = via(s); p = su(s, -11.9, 15); R.ripeti('torcia', to, T(*p) @ RY(h[3] + PI / 2)); R.luce('punto', su(s, -6.4, 22), 0xff8a3a, 8200, 1.5)
    # ---- narrow windows with the moon
    for a, y in ((3.55, 74), (4.25, 82), (4.95, 88), (5.65, 96)):
        P = T(CX + math.sin(a) * (RT - .5), y, CZ + math.cos(a) * (RT - .5)) @ RY(a + PI); R.add(V_(finestra(7, 24, 1, 5, c=(.36, .34, .31))), P); d = (-math.sin(a), -.35, -math.cos(a)); q = (P @ np.array([0, 12, -2, 1]))[:3]; R.luce('area', q, (.8, .9, 1), 7000, g='m', dir=d, w=7, h=22)
    R.luce('sole', (-200, 400, 800), (1, 1, 1), 5.0, r=.03, g='m', dir=(1, -.55, -.15))
    # ---- a chest and two old armours by the way, cobwebs in the tower
    P = T(CX + math.sin(2.1) * 40, Y0, CZ + math.cos(2.1) * 40) @ RY(.4); R.add(forziere().t(S(1.5)), P); R.luce('punto', (P @ np.array([0, 16, 4, 1]))[:3], CALDO, 5200, 1.5)
    for a in (3.3, 5.1): R.ripeti('armatura', armatura((.46, .42, .38)), T(CX + math.sin(a) * 44, Y0, CZ + math.cos(a) * 44) @ RY(a + PI) @ S(1.4))
    # ---- the back of the bookcase that turns: it closes the way until the first kart comes
    b = cubo(27, 30, 1.0, 'assi', (.62, .52, .43), 'XxYyZz').t(T(13.5, 0, 0)) + Pz(q for y in (4, 15, 26) for q in cubo(26, 2, 1, 'legno', le, 'XxYyz', .15).t(T(13.5, y - 1, -.9))) + V_(cerchio(1.4, .3, 14, 'metallo', OTTONE, 6).t(T(23, 14, -1.8)))
    b += piano((1.2, 1.4, .7), (24.6, 0, 0), (0, 24, 0), 'libri', (1, 1, 1))
    b += Pz(q for x in (.8, 26.2) for q in cubo(1.6, 30, 3.8, 'legno', le, 'XxZ', .2).t(T(x, 0, 2.3))) + Pz(q for y in (.2, 6.5, 12.5, 18.5) for q in cubo(24, 1.0, 3.2, 'legno', le, 'YyZ', .15).t(T(13.5, y, 2.0))) + cubo(27, 4.4, 4.2, 'legno', le, 'yZ', .3).t(T(13.5, 25.6, 2.4)) + cubo(28, 1.2, 5, 'legno', le, 'XxYyZ', .3).t(T(13.5, 29, 2.6)); R.nodo('libreria', V_(b).t(RY(PI) @ T(-27, 0, 0)), T(ap[0] + .5, 80, zw + 1.2))
    R.luce('punto', (ap[0] + 12, 106, zw - 24), CALDO, 9000, 4) # (a lamp of the library, for the side with the books)
    R.box = [CX - RT, Y0, CZ - RT, CX + RT, YC, CZ + RT]; R.sa, R.sp = 2024, 12; R.sonde = [su(s, 0, 1.8) for s in range(2024, 2660, 12)]; R.pano = [(CX + 50, 62, CZ + 30)]; R.dati = dict(libreria=[ap[0] + .5, 80, zw + 1.2])
    R.viste = [(2046, 'tutto'), (2140, 'tutto'), (2250, 'tutto'), (2330, 'tutto'), (2430, 'tutto'), (2540, 'tutto'), (2612, 'tutto')]; R.k = .9; R.forza = 1.15; return R
