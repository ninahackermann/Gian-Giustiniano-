# The finest pieces of the house: suits of armour, sheets thrown over the furniture (a real cloth that falls and settles), a rocking cockatiel, the side of a marble staircase.
from mobili import *
ACC, ACC2, ACC3 = (.60, .61, .64), (.42, .43, .47), (.80, .62, .30) # steel, darker steel for the joints, the gilded edges
def unito(L): # flat pieces that lie in one plane become one surface, so that the light runs across them without seams (their uv and light are in metres along the same axes)
    v = np.concatenate([p.v for p in L]); f = []; o = 0
    for p in L: f.append(p.f + o); o += len(p.v)
    a = L[0].v[L[0].f[0]]; x = a[1] - a[0]; x /= np.linalg.norm(x); n = np.cross(x, a[2] - a[0]); n /= np.linalg.norm(n); y = np.cross(n, x); u = np.stack([(v - v[0]) @ x, (v - v[0]) @ y], 1); u -= u.min(0); return Pz([Patch(v, np.concatenate(f), u, L[0].mat, np.concatenate([p.c for p in L]), u)])
# ---------- a suit of armour ----------
def guscio(R, y, n, mat, c, giro=(0, 2 * PI)): # a shell of plates: R(angle, height 0..1) -> x, z; y: its heights; angle 0 is the front
    a = np.linspace(*giro, n + 1); return pelle([[(*(lambda q: (q[0], h, q[1]))(R(t, k)),) for t in a] for k, h in zip(np.linspace(0, 1, len(y)), y)], mat, c)
def lama(r0, r1, h0, h1, c=ACC, n=14, da=-1.7, a=1.7, sx=1, sz=1, orlo=True): # one plate that overlaps the next: a strip of a cone, with its rim
    P = pelle([[(math.sin(t) * r * sx, h, math.cos(t) * r * sz) for t in np.linspace(da, a, n + 1)] for r, h in ((r0, h0), ((r0 + r1) / 2 + .10, (h0 + h1) / 2), (r1, h1))], 'acciaio', c); return P + (tubo([(math.sin(t) * (r0 + .02) * sx, h0, math.cos(t) * (r0 + .02) * sz) for t in np.linspace(da, a, n + 1)], .10, 5, 'acciaio', c, False) if orlo else Pz())
def armatura(c=ACC):
    with grosso(.62): return armatura_(c)
def armatura_(c): # legs, skirt of plates, a breast with its ridge, shoulders, gauntlets on a halberd; on the helmet the crest of a cockatiel and its two round cheeks
    m = 'acciaio'; R = cubo(10, 1.1, 9, 'legno', (.5, .42, .38), 'XxYZz', .25) + cubo(8.6, 1.0, 7.8, 'legno', (.5, .42, .38), 'XxYZz', .25).t(T(0, 1.1, 0)); B = 2.1
    for sx in (-1, 1):
        G = Pz()
        for i in range(5): r = .98 - .10 * i; G += lama(r, r * .90, 0, .95 - .10 * i, c if i % 2 else ACC2, 7, -1.75, 1.75, 1, 1.15, False).t(T(0, .1, .45 + i * .52)) # the foot: five plates and a toe
        G += sfera(.62, 9, 6, m, c, .8).t(T(0, .30, 3.1) @ S(1, 1, 1.5)) + tornio([(1.02, 0), (.98, .8), (.86, 1.7), (1.02, 3.4), (1.26, 5.0), (1.16, 6.3), (1.02, 7.0)], 14, m, c, 60).t(T(0, .7, 0) @ S(1, 1, 1.08))
        G += sfera(1.22, 12, 8, m, c, .95).t(T(0, 8.4, .15)) + tornio([(.02, -.35), (.95, -.1), (1.05, .15), (.5, .42), (.02, .5)], 12, m, c, 40).t(T(sx * 1.25, 8.4, -.1) @ RZ(-sx * PI / 2)) + tornio([(1.18, 0), (1.32, 1.6), (1.52, 3.8), (1.62, 6.4)], 14, m, c, 60).t(T(0, 9.1, 0)) # shin, knee with its wing, thigh
        for h, r in ((1.0, 1.06), (7.55, 1.16), (9.3, 1.30)): G += cerchio(r, .10, 12, m, ACC3, 4).t(T(0, h, 0) @ RX(PI / 2) @ S(1, 1.05, 1))
        R += G.t(T(sx * 1.95, B, 0) @ RY(sx * .10))
    for i in range(4): r = 3.95 - .22 * i; R += lama(r, r - .30, 16.6 + 1.0 * i, 17.9 + 1.0 * i, c if i % 2 else ACC2, 20, -PI, PI, 1.02, .82) # the skirt
    for sx in (-1, 1): R += pelle([[(sx * 1.9 + x * (1.5 - .35 * k), 17.2 - 3.6 * k, 3.05 + .35 * (1 - x * x) - .10 * k) for x in np.linspace(-1, 1, 7)] for k in (1, .5, 0)], m, c) + tubo([(sx * 1.9 + x * 1.15, 13.6, 2.95 + .35 * (1 - x * x)) for x in np.linspace(-1, 1, 7)], .10, 5, m, ACC3, False)
    def petto(t, k): # the breast: a full chest over a narrow waist, a ridge down its middle
        w = 2.75 + 1.25 * math.sin(PI * min(1, k * 1.02) * .56) ** 1.4 - .9 * max(0, k - .80) * 5 * .55; f = math.cos(t); z = w * (.80 + (.16 * math.sin(PI * min(1, k * 1.15)) if f > 0 else -.04)) * f + (.42 * math.exp(-(t if t < PI else t - 2 * PI) ** 2 / .045) * math.sin(PI * min(1, .12 + k * .95))); return math.sin(t) * w * 1.04, z
    R += guscio(petto, np.linspace(20.2, 28.6, 9), 26, m, c, (-PI, PI)) + cerchio(2.9, .20, 22, m, ACC3, 4).t(T(0, 20.2, 0) @ RX(PI / 2) @ S(1.04, .84, 1)); R += cubo(6.2, .75, 4.9, 'velluto', (.30, .05, .07), 'XxZz', .1).t(T(0, 19.7, .1)) + cubo(1.2, 1.2, .3, m, ACC3, 'XxYyZ', .1).t(T(0, 19.5, 2.62))
    for i in range(3): r = 1.95 - .20 * i; R += lama(r, r - .18, 28.3 + .55 * i, 29.1 + .55 * i, c if i % 2 else ACC2, 14, -PI, PI, 1, 1, False) # the neck
    for sx in (-1, 1): # shoulders of four plates, arms, elbows, gauntlets
        for i in range(4): r = 2.05 - .14 * i; R += lama(r, r * .82, 0, 1.15, c if i % 2 else ACC2, 10, -2.2, 2.2, 1, 1, False).t(T(sx * 4.05, 27.9, 0) @ RZ(-sx * (.42 + .30 * i)) @ RY(sx * PI / 2) @ T(0, -.1 - .62 * i, 0))
        R += sfera(1.85, 14, 8, m, c, .72).t(T(sx * 3.85, 27.9, 0)); go, po = ((sx * 5.35, 22.6, .5), (sx * 5.0, 19.6, 3.0)) if sx > 0 else ((sx * 5.35, 22.5, -.2), (sx * 4.95, 18.0, 1.5))
        R += tubo([(sx * 4.4, 27.2, 0), (sx * 5.0, 25.0, .1), go], [1.12, 1.12, .92], 12, m, c, False) + tubo([go, tuple((np.array(go) + po) / 2), po], [.95, 1.05, .78], 12, m, c, False) + sfera(1.18, 12, 8, m, c).t(T(*go)) + cerchio(1.14, .10, 11, m, ACC3, 4).t(T(sx * 4.95, 25.2, .1) @ RX(PI / 2))
        d = np.array(po) - go; d /= np.linalg.norm(d); R += tubo([tuple(np.array(po) - d * 1.5), tuple(np.array(po) - d * .4), tuple(np.array(po) + d * .2)], [1.35, .98, .82], 12, m, c, False) + sfera(.98, 10, 7, m, c, .85).t(T(*(np.array(po) + d * .9))) + Pz(q for k in range(4) for q in sfera(.36, 7, 5, m, c).t(T(*(np.array(po) + d * 1.3 + ((k - 1.5) * .42, .15, .55)))))
    def elmo(t, k): f = math.cos(t); w = 1.92 * math.sin(PI * (.30 + .70 * k)) ** .42 if k < .999 else .02; return math.sin(t) * w * .92, w * f * (1.12 if f > 0 else 1.02)
    R += guscio(elmo, [30.0, 31.0, 32.2, 33.3, 34.1, 34.6, 34.8], 20, m, c, (-PI, PI)); R += pelle([[(0 + x, 30.6 + 4.75 * math.sin(a) + .0, 2.25 * math.cos(a)) for x in (-.14, .14)] for a in np.linspace(.35, 2.7, 14)], m, ACC3) # the skull and its comb
    vi = [[(math.sin(t) * 1.98 * (1 - .10 * k), 31.0 + 2.0 * k, math.cos(t) * 2.2 * (1 + .05 * k) + .85 * math.exp(-(t / .42) ** 2) * (1 - abs(k - .35) * 1.1)) for t in np.linspace(-1.35, 1.35, 15)] for k in (0, .25, .5, .75, 1)]; R += pelle(vi, m, c) # the visor, with a beak
    R += Pz(q for sx in (-1, 1) for q in pelle([[(math.sin(t) * 1.86, y, math.cos(t) * 2.36 + .62 * math.exp(-(t / .42) ** 2) + .06) for t in np.linspace(sx * .16, sx * .98, 7)[::sx]] for y in (32.55, 32.95)], 'opaco', (.008, .008, .01))) + Pz(q for sx in (-1, 1) for i in range(3) for q in sfera(.12, 6, 4, 'opaco', (.008, .008, .01)).t(T(sx * (.55 + .32 * i), 31.6 - .05 * i, 2.92 - .24 * i)))
    R += Pz(q for sx in (-1, 1) for q in tornio([(.80, 0), (.72, .16), (.02, .24)], 16, 'liscio', (.80, .27, .05), 60).t(T(sx * 1.86, 31.5, .75) @ RY(sx * .30) @ RZ(-sx * PI / 2)) + cerchio(.82, .10, 14, m, ACC3, 4).t(T(sx * 1.88, 31.5, .75) @ RY(sx * .30) @ RY(PI / 2))) # the cheeks
    for i in range(7): k = i / 6; R += piuma(5.6 - 2.4 * k, .62, tuple(np.array((.86, .70, .24)) * (1 - .30 * k))).t(T(0, 34.9 - .5 * k, 1.1 - 2.6 * k) @ RX(-.30 - .85 * k)) # the crest
    asta = [(5.55, 1.8, 4.1), (5.35, 43, 3.5)]; A = T(5.37, 38.6, 3.56); R += tubo(asta, .30, 8, 'legno', (.6, .5, .4)) + tornio([(.44, 0), (.60, 1.0), (.42, 1.5), (.50, 2.0), (.24, 5.6), (.02, 7.6)], 8, m, c, 40).t(T(5.35, 42.6, 3.5))
    asc = [(.2, -2.2), (1.2, -2.6), (3.4, -3.8), (4.5, -1.6), (4.8, .6), (4.4, 2.6), (3.2, 4.4), (1.2, 2.4), (.2, 2.0)]; R += lastrina(asc, .22, m, c).t(A) + lastrina([(-.2, -.6), (-.2, 1.2), (-1.8, 1.0), (-3.6, -.4), (-1.8, -.2)], .18, m, c).t(A); return V_(R)
def lastrina(P, s, mat, c): # a flat blade: thick in the middle, sharp at its edge
    P = np.array(P, float); m = P.mean(0); n = len(P); R = Pz()
    for sd in (1, -1): R += pelle([[(*P[i % n], 0) for i in range(n + 1)][::sd], [(*(m + (P[i % n] - m) * .72), sd * s) for i in range(n + 1)][::sd]], mat, c) + pelle([[(*(m + (P[i % n] - m) * .72), sd * s) for i in range(n + 1)][::sd], [(*m, sd * s)] * (n + 1)], mat, c)
    return R
def piuma(l, w, c): t = np.linspace(0, 1, 7); return pelle([[(x * w * math.sin(PI * min(1, .10 + k * .88)) ** .6, k * l * (1 - .10 * k), -.42 * l * k * k + abs(x) * .16 * w) for x in (-1, 0, 1)] for k in t], 'opaco', c) # a feather that stands up and bends back
# ---------- the sheets thrown over the furniture: Blender let them fall (teli.py) ----------
def telo_(k, c): z = np.load(QUI + f'/telo_{k}.npz'); return V_(Pz([Patch(z['v'], z['f'], z['uv'], 'lino', c, z['uv'])]))
# ---------- a rocking cockatiel of painted wood ----------
def dondolo():
    GR, GI, AR, LE_, RO = (.40, .41, .44), (.84, .70, .28), (.80, .30, .07), (.50, .33, .20), (.36, .06, .08); R = sfera(3.5, 22, 14, 'liscio', GR, 1).t(T(0, 11.0, -.6) @ RX(-.42) @ S(.86, .92, 1.55)); R += sfera(3.0, 18, 11, 'liscio', (.60, .60, .60), 1).t(T(0, 11.6, 1.6) @ RX(-.55) @ S(.82, .95, 1.15))
    R += sfera(2.45, 20, 13, 'liscio', GI, 1.02).t(T(0, 16.7, 4.6)) + tornio([(.02, 0), (.62, .15), (.74, .7), (.56, 1.5), (.26, 2.2), (.02, 2.6)], 12, 'liscio', (.36, .33, .31), 60).t(T(0, 17.0, 6.35) @ RX(2.62) @ S(.78, .86, 1.15))
    for sx in (-1, 1):
        R += sfera(.78, 14, 8, 'liscio', AR, 1).t(T(sx * 1.98, 15.9, 5.2) @ S(.55, 1, 1)) + sfera(.40, 12, 8, 'liscio', (.02, .02, .02)).t(T(sx * 1.86, 17.4, 5.9)) + sfera(.12, 6, 5, 'liscio', (.95, .95, .92)).t(T(sx * 2.08, 17.6, 6.2)) + cerchio(.46, .09, 14, 'liscio', (.92, .90, .84), 5).t(T(sx * 1.92, 17.4, 5.94) @ RY(sx * 1.05))
        for i, (l, k) in enumerate(((1.0, 1.0), (.84, 1.25), (.66, 1.5))): R += sfera(2.7 * l, 16, 9, 'liscio', tuple(np.array((.32, .33, .36)) * k) if i < 2 else (.88, .87, .82), 1).t(T(sx * (2.62 + .30 * i), 11.3 + .42 * i, -1.3 + .75 * i) @ RX(-.62) @ RY(sx * .08) @ S(.26, .72, 1.75)) # wings painted in three bands
        for z in (3.2, -3.0): R += tornio([(.62, 0), (.50, .5), (.78, 1.4), (.55, 2.2), (.60, 5.0), (.85, 7.0), (.80, 9.2)], 10, 'legno_c', (.50, .34, .21), 50).t(T(sx * 1.95, 2.3, z) @ RZ(sx * .05) @ S(.80, 1, .80)) # turned legs
        t = np.linspace(-.98, .98, 17); P = [(sx * 2.35, 15.6 - 14.2 * math.cos(a), 14.2 * math.sin(a) * .98) for a in t]; R += pelle([[(x + dx, y + dy, z) for x, y, z in P] for dx, dy in ((-.45, .55), (.45, .55), (.45, -.55), (-.45, -.55), (-.45, .55))], 'legno_c', RO) + Pz(q for e in (0, -1) for q in sfera(.8, 9, 6, 'legno_c', RO).t(T(*P[e])))
    for z in (-8.4, -3.0, 3.2, 8.4): R += tubo([(-2.4, 15.6 - 14.2 * math.cos(math.asin(z / 14)), z), (2.4, 15.6 - 14.2 * math.cos(math.asin(z / 14)), z)], .42, 7, 'legno_c', LE_)
    for i in range(5): k = i / 4; R += piuma(4.8 - 1.8 * k, .55, tuple(np.array(GI) * (1 - .15 * k))).t(T(0, 18.8 - .5 * k, 5.0 - 1.9 * k) @ RX(-.25 - .75 * k)) # its crest
    for i in (-1, 0, 1): R += cubo(1.15, .34, 9.5, 'liscio', tuple(np.array(GR) * (.75 + .1 * abs(i))), 'XxYyZz', .1).t(T(i * .72, 9.4 + .12 * abs(i), -8.8) @ RY(i * .06) @ RX(.36)) # the tail
    R += tubo([(-3.6, 15.2, 2.0), (3.6, 15.2, 2.0)], .36, 9, 'legno_c', LE_) + Pz(q for sx in (-1, 1) for q in sfera(.52, 9, 6, 'legno_c', RO).t(T(sx * 3.7, 15.2, 2.0))); R += cuscino(4.6, 1.5, 4.8, RO).t(T(0, 13.4, -2.4) @ RX(-.16)) + cubo(4.4, 3.2, .7, 'legno_c', LE_, 'XxYyZz', .25).t(T(0, 13.6, -5.0) @ RX(-.25)); return V_(R)
# ---------- the side of a staircase: one wall of marble under the steps, with a panel of darker stone, a moulding that climbs, a skirting ----------
def fianco_scala(cx, n, y0, h, z, sd, chiaro, scuro=(.27, .10, .11), da=.0): # cx(i): x of the i-th riser (it goes up towards the middle), its front towards -z
    L = [q for i in range(n) for q in piano((max(cx(i), cx(i + 1)), y0, z), (-abs(cx(i + 1) - cx(i)), 0, 0), (0, (i + 1) * h, 0), 'marmo', chiaro)]; R = unito(L); a, b = np.array([cx(0), y0]), np.array([cx(n), y0 + n * h]); d = (b - a) / np.linalg.norm(b - a); w = abs(cx(1) - cx(0))
    for i in range(n): x0, x1 = sorted((cx(i), cx(i + 1))); R += V_(cubo(w + .5, .75, 1.5, 'marmo', chiaro, 'XxYyz', .12).t(T((x0 + x1) / 2, y0 + (i + 1) * h - .75, z - .5))) # the noses of the steps
    giu = lambda k, q: a + d * k + np.array([0, -q]); l = np.linalg.norm(b - a); via_ = [(*giu(k, 4.4), z) for k in np.linspace(9, l - .5, 7)]; R += V_(tubo(via_, .55, 7, 'marmo', chiaro, False)); f = da if da else 0 # f: what stays free towards the middle (a small door)
    p0, p1 = giu(17, 9.2), giu(l - (f + 5) / abs(d[0]), 9.2); y = y0 + 6.4; pt = [(p0[0], y), (p1[0], y), tuple(p1), (p0[0], max(y + .4, p0[1]))]; q = np.array(pt); m = q.mean(0); est = [(*c, z - .02) for c in q]; int_ = [(*(m + (c - m) * .955), z - .50) for c in q]
    for i in range(4): j = (i + 1) % 4; R += V_(pelle([[est[i], est[j]], [int_[i], int_[j]]], 'marmo', chiaro))
    k = [np.array(c) for c in int_]; R += pelle([[k[0], k[1]], [k[3], k[2]]], 'marmo', scuro); return R
