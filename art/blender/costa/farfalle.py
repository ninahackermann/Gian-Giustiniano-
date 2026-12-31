# The butterflies of the glass house on the Costa: eight kinds, painted from above and from below (real venation: the discal cell and the
# veins that leave it), in one sheet of 4 x 4 squares, the right wings only (the left ones are the same, mirrored).
#   <bl>/bin/python -W ignore art/blender/costa/farfalle.py <out.png> [side of a square]
import sys, numpy as np, cv2
OUT = sys.argv[1]; LATO = int(sys.argv[2]) if len(sys.argv) > 2 else 256; SS = 4; N = LATO * SS
rg = np.random.default_rng(7)
# a square: x 0..1 from the body outwards, y -1..1 back to front. px = pixel of the big square
def P(x, y): return np.stack([np.asarray(x) * (N - 1) * 0.97 + N * 0.012, (0.5 - np.asarray(y) * 0.485) * (N - 1)], -1)
def spezza(K, n=26, chiuso=True):  # a smooth line through the points (Catmull-Rom)
    K = np.array(K, float); m = len(K); o = []
    for i in range(m if chiuso else m - 1):
        a, b, c, d = (K[(i - 1) % m], K[i], K[(i + 1) % m], K[(i + 2) % m]) if chiuso else (K[max(i - 1, 0)], K[i], K[i + 1], K[min(i + 2, m - 1)])
        t = np.linspace(0, 1, n, endpoint=False)[:, None]; o.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.concatenate(o + ([] if chiuso else [K[-1:]]))
def pieno(L): m = np.zeros((N, N), np.uint8); cv2.fillPoly(m, [np.round(P(L[:, 0], L[:, 1]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m.astype(np.float32) / 255
def tratto(L, w0, w1):  # a line that gets thinner
    m = np.zeros((N, N), np.uint8); q = P(L[:, 0], L[:, 1])
    for i in range(len(q) - 1): cv2.line(m, tuple(np.round(q[i] * 16).astype(int)), tuple(np.round(q[i + 1] * 16).astype(int)), 255, max(1, int(round(np.interp(i / (len(q) - 1), [0, 1], [w0, w1]) * SS))), cv2.LINE_AA, 4)
    return m.astype(np.float32) / 255
def dist(m): return cv2.distanceTransform((m > 0.5).astype(np.uint8), cv2.DIST_L2, 5) / N   # how far inside
def fuori(m): return cv2.distanceTransform((m < 0.5).astype(np.uint8), cv2.DIST_L2, 5) / N  # how far from the nearest painted point
YY, XX = np.mgrid[0:N, 0:N]; X = (XX - N * 0.012) / ((N - 1) * 0.97); Y = (0.5 - YY / (N - 1)) / 0.485
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, k): k = np.asarray(k)[..., None] if np.ndim(k) == 2 else k; return np.asarray(a) * (1 - k) + np.asarray(b) * k
def rumore(cella, seme):  # soft noise 0..1
    r = np.random.default_rng(seme); q = r.random((N // cella + 3, N // cella + 3)).astype(np.float32); return cv2.resize(q, None, fx=cella, fy=cella, interpolation=cv2.INTER_CUBIC)[:N, :N]
def C(h): return np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]) ** 2.2
FINE = np.clip(0.5 + (rumore(3 * SS // 2, 1) - 0.5) * 0.8, 0, 1); GROSSO = rumore(LATO * SS // 9, 2)

class Ala:
    """one wing: its outline, the point it grows from, where the cell ends and where every vein reaches the edge"""
    def __init__(s, orlo, base, cella, vene, spesso=(3.0, 1.0)):
        s.L = spezza(orlo); s.m = pieno(s.L); s.base = np.array(base, float); s.d = dist(s.m); s.fine = [np.array(v, float) for v in vene]; q = np.array(cella, float); s.q = q
        W = np.zeros((N, N), np.float32); s.vie = []
        for lato in (q[0], q[-1]): W = np.maximum(W, tratto(spezza([s.base, (s.base * 0.45 + lato * 0.55) + (0.012 if lato is q[0] else -0.012) * np.array([0, 1]), lato], 14, False), spesso[0], spesso[0] * 0.7))
        W = np.maximum(W, tratto(spezza(list(q), 14, False), spesso[0] * 0.6, spesso[0] * 0.6))
        for i, f in enumerate(s.fine):
            a = q[min(len(q) - 1, int(round(i / max(1, len(s.fine) - 1) * (len(q) - 1))))]; me = (a + f) / 2; n = np.array([-(f - a)[1], (f - a)[0]]) * 0.05 * (1 if i < len(s.fine) / 2 else -1); l = spezza([a, me + n, f], 16, False); s.vie.append(l); W = np.maximum(W, tratto(l, spesso[0] * 0.75, spesso[1]))
        s.v = W * s.m; s.dv = fuori(W); s.r = np.hypot(X - s.base[0], (Y - s.base[1]) * 0.5); s.r /= (s.r * (s.m > 0.5)).max(); s.cella = pieno(spezza([s.base, *q], 14)) * s.m
    def fra(s, i):  # the middle of the edge between two veins, and the way towards the inside
        a, b = s.fine[i], s.fine[i + 1]; m = (a + b) / 2; k = np.argmin(((s.L - m) ** 2).sum(1)); p = s.L[k]; d = s.q.mean(0) - p; return p, d / np.hypot(*d)
    def macchie(s, dentro, rx, ry=None, da=0, a=None, k=None):  # a row of spots between the veins, at that distance from the edge
        M = np.zeros((N, N), np.float32)
        for i in range(da, (a if a is not None else len(s.fine) - 1)):
            p, d = s.fra(i); c = p + d * dentro; w = np.hypot(*(s.fine[i] - s.fine[i + 1])) if k is None else 1; t = np.arctan2(d[1], d[0]); x, y = X - c[0], Y - c[1]; e = np.hypot((x * np.cos(t) + y * np.sin(t)) / ((ry or rx) * (w if k is None else 1)), (-x * np.sin(t) + y * np.cos(t)) / (rx * (w if k is None else 1))); M = np.maximum(M, ss(1.12, 0.88, e))
        return M * s.m
def posa(T, A, m, col): m = np.clip(m, 0, 1); a = m + A * (1 - m); T[:] = (np.asarray(col) * m[..., None] + T * (A * (1 - m))[..., None]) / np.maximum(a, 1e-6)[..., None]; A[:] = a
def occhio(T, m0, c, r, colori, sch=1.0):  # an eye spot: rings one inside the other
    e = np.hypot(X - c[0], (Y - c[1]) * sch * 0.97) / r
    for k, col in colori: T[:] = mix(T, col, ss(k * 1.06, k * 0.94, e) * m0)

# ---------- the outlines (x out, y forward) ----------
LARGA = dict(a=Ala([(.02, .10), (.20, .33), (.46, .60), (.74, .80), (.93, .86), (.975, .79), (.93, .60), (.875, .38), (.84, .16), (.80, .00), (.66, -.06), (.40, -.04), (.14, -.02)], (.03, .06), [(.40, .43), (.47, .36), (.48, .27), (.45, .17)], [(.72, .79), (.86, .86), (.965, .82), (.945, .66), (.90, .48), (.865, .32), (.84, .16), (.80, .01), (.62, -.06)]),
             p=Ala([(.02, .05), (.16, .06), (.40, .05), (.62, .02), (.745, -.08), (.79, -.24), (.775, -.42), (.70, -.58), (.58, -.71), (.44, -.80), (.31, -.83), (.21, -.76), (.12, -.52), (.05, -.22)], (.03, -.02), [(.30, -.07), (.35, -.15), (.34, -.24), (.27, -.31)], [(.60, .02), (.76, -.11), (.785, -.29), (.745, -.49), (.63, -.66), (.48, -.78), (.32, -.83), (.19, -.72)]))
MONA = dict(a=Ala([(.02, .09), (.22, .32), (.50, .60), (.78, .82), (.93, .88), (.965, .82), (.90, .66), (.80, .46), (.72, .26), (.68, .10), (.62, .02), (.42, -.02), (.16, -.01)], (.03, .05), [(.42, .46), (.49, .39), (.48, .28), (.42, .17)], [(.74, .80), (.88, .87), (.955, .81), (.885, .64), (.81, .48), (.75, .34), (.70, .18), (.65, .05), (.48, -.02)], (4.6, 2.6)),
            p=Ala([(.02, .04), (.18, .06), (.42, .04), (.58, -.02), (.66, -.14), (.68, -.30), (.64, -.47), (.55, -.61), (.42, -.70), (.29, -.72), (.17, -.62), (.09, -.40), (.04, -.18)], (.03, -.02), [(.30, -.08), (.36, -.17), (.35, -.28), (.27, -.35)], [(.55, .00), (.66, -.13), (.68, -.30), (.63, -.48), (.52, -.63), (.38, -.71), (.24, -.69), (.13, -.52)], (4.6, 2.4)))
CODA = dict(a=Ala([(.02, .10), (.22, .34), (.48, .62), (.72, .80), (.86, .86), (.905, .80), (.88, .60), (.85, .36), (.82, .16), (.78, .04), (.62, -.02), (.38, -.03), (.14, -.02)], (.03, .05), [(.42, .45), (.48, .37), (.47, .26), (.42, .15)], [(.70, .79), (.82, .86), (.90, .78), (.88, .60), (.86, .43), (.84, .28), (.81, .13), (.72, .01), (.50, -.03)], (3.6, 2.0)),
            p=Ala([(.02, .04), (.18, .05), (.40, .03), (.56, -.04), (.64, -.16), (.655, -.28), (.68, -.38), (.655, -.47), (.63, -.53), (.615, -.62), (.60, -.76), (.585, -.90), (.555, -.965), (.525, -.92), (.525, -.80), (.52, -.69), (.46, -.65), (.40, -.66), (.33, -.63), (.27, -.61), (.21, -.55), (.12, -.36), (.05, -.16)], (.03, -.02), [(.28, -.06), (.36, -.15), (.36, -.27), (.28, -.33)], [(.54, -.02), (.65, -.20), (.68, -.38), (.62, -.57), (.555, -.93), (.40, -.66), (.27, -.61), (.17, -.47)], (3.6, 2.0)))
LUNGA = dict(a=Ala([(.02, .08), (.24, .24), (.52, .44), (.80, .64), (.94, .72), (.985, .67), (.965, .54), (.90, .40), (.81, .26), (.70, .15), (.52, .06), (.30, .01), (.12, .0)], (.03, .05), [(.46, .32), (.52, .28), (.50, .20), (.42, .12)], [(.78, .62), (.92, .71), (.982, .66), (.955, .52), (.90, .40), (.83, .29), (.74, .18), (.62, .10), (.44, .03)]),
             p=Ala([(.02, .04), (.18, .05), (.42, .04), (.60, .02), (.70, -.06), (.72, -.17), (.67, -.30), (.57, -.42), (.44, -.50), (.31, -.53), (.19, -.47), (.10, -.30), (.04, -.13)], (.03, -.01), [(.30, -.05), (.36, -.12), (.34, -.21), (.26, -.26)], [(.58, .02), (.70, -.06), (.72, -.18), (.66, -.31), (.55, -.43), (.41, -.51), (.27, -.52), (.15, -.40)]))

def tela(): return np.zeros((N, N, 3)), np.zeros((N, N))
def fine(T, A, L):  # shadow of the front wing on the back one, scales, light along the veins
    T = T * (0.90 + 0.20 * FINE)[..., None] * (0.92 + 0.16 * GROSSO)[..., None]; return np.clip(T, 0, 1), np.clip(A, 0, 1)
def ala(T, A, w, col, ombra=None):
    if ombra is not None: k = np.clip(cv2.GaussianBlur(ombra, (0, 0), N * 0.018) - 0, 0, 1) * w.m; col = col * (1 - 0.42 * k)[..., None]
    posa(T, A, w.m, col)

def morpho(sotto):
    T, A = tela(); a, p = LARGA['a'], LARGA['p']; nero, blu, cielo, ciano = C('#0b0a10'), C('#0a3fc4'), C('#1f86f2'), C('#7fd6ff')
    if not sotto:
        for w, d in ((p, 0), (a, 1)):
            c = mix(blu, cielo, ss(.05, .55, w.r)); c = mix(c, ciano, 0.55 * ss(.35, .75, w.r) * ss(.02, .07, w.dv) + 0.10 * GROSSO); c = c * (0.80 + 0.35 * ss(0, .035, w.dv))[..., None]; c = mix(c, blu * 0.35, 0.55 * w.v)
            b = ss(.085, .045, w.d - 0.030 * GROSSO + (0.020 if d else 0.018) - (0.075 * ss(.70, .98, X) * ss(.45, .8, Y) if d else 0)) ; c = mix(c, nero, b)
            if not d: c = mix(c, C('#241c20'), ss(.16, .05, X))
            else: c = mix(c, nero, ss(.030, .008, w.d) + ss(.055, .0, np.abs((Y - .06) - (X - .03) * 1.12) + .0) * ss(.5, .2, X))
            c = mix(c, C('#f3f6ff'), 0.95 * w.macchie(.045 if d else .035, .16, .09, 0 if d else 1, 5 if d else 7) * (1 if d else 0.6)); ala(T, A, w, c, None if d else a.m)
    else:
        bruno, chiaro, crema = C('#5a3c22'), C('#8a6238'), C('#d8bd8c')
        for w, d in ((p, 0), (a, 1)):
            c = mix(bruno, chiaro, ss(.1, .9, w.r) * 0.7 + 0.3 * GROSSO); on = np.sin(w.r * 34 + 3 * GROSSO); c = mix(c, bruno * 0.55, 0.35 * ss(.2, .9, on)); c = mix(c, crema, 0.75 * ss(.022, .012, np.abs(w.d - .060))); c = mix(c, C('#3b2616'), 0.8 * ss(.020, .010, w.d)); c = mix(c, bruno * 0.6, 0.6 * w.v)
            r = [(C('#e4c26a'), 1.0)[::-1], (0.80, C('#21160f')), (0.46, C('#b04a22')), (0.20, C('#f6f1e0'))]
            for (x, y, z) in ([(.72, .52, .058), (.70, .30, .046), (.66, .12, .050)] if d else [(.60, -.22, .062), (.52, -.44, .066), (.36, -.60, .056), (.44, -.10, .040)]): occhio(T, w.m * 0, (x, y), z, r); occhio(c, w.m, (x, y), z, r)
            ala(T, A, w, c, None if d else a.m)
    return fine(T, A, a)
def danaide(sotto):
    T, A = tela(); a, p = MONA['a'], MONA['p']; nero = C('#120b08')
    for w, d in ((p, 0), (a, 1)):
        ar0, ar1 = (C('#d9570c'), C('#f59a1e')) if not sotto else ((C('#e9a24a'), C('#f3c983')) if not d else (C('#e07a22'), C('#f0aa58')))
        c = mix(ar0, ar1, ss(.15, .85, w.r) * ss(.0, .05, w.dv)); b = ss(.100, .072, w.d + 0.012 * np.sin(w.dv * 70) - (0.12 * ss(.55, .85, X) * ss(.42, .62, Y) if d else 0) + (0 if d else .026)); c = mix(c, nero, np.maximum(b, ss(.45, .7, w.v))); c = mix(c, nero, ss(.024, .012, w.d))
        c = mix(c, C('#fff8ee'), w.macchie(.030, .15) * 1.0); c = mix(c, C('#fff8ee'), w.macchie(.075, .13, None, 0, 4 if d else 7) * (1 if d else .85))
        if d: c = mix(c, C('#f8b050'), w.macchie(.17, .24, .32, 1, 4) * .95 * ss(.35, .55, Y))
        ala(T, A, w, c, None if d else a.m)
    return fine(T, A, a)
def coda(sotto):
    T, A = tela(); a, p = CODA['a'], CODA['p']; nero, g0, g1 = C('#15120f'), C('#f2c838') if not sotto else C('#f0d67a'), C('#ffe98e') if not sotto else C('#fbf0c0')
    for w, d in ((p, 0), (a, 1)):
        c = mix(g0, g1, ss(.2, .8, w.r)); c = mix(c, nero, ss(.35, .65, w.v)); b = ss(.105, .085, w.d) if d else ss(.120, .098, w.d + .012 * np.sin(X * 40)); c = mix(c, nero, b * (0.92 if not sotto else .72)); c = mix(c, g1, w.macchie(.040, .30, .20, 1 if d else 1, 8 if d else 7) * .98); c = mix(c, nero, ss(.012, .006, w.d))
        if d:
            q = pieno(spezza([(.10, .10), (.26, .30), (.20, .10)], 10)); c = mix(c, nero, ss(.16, .02, w.r) * .95)
            for t, z in ((.52, .030), (.80, .026)): e = np.abs((X - .03) * .72 + (Y - .05) * .5 * .9 - t * .42); c = mix(c, nero, ss(z, z * .6, e) * w.cella)
        else:
            c = mix(c, C('#3f7fd0'), w.macchie(.088, .26, .15, 0, 7) * (.9 if not sotto else .6)); occhio(c, w.m, (.235, -.50), .050, [(1.0, C('#15120f')), (.80, C('#d8361e')), (.34, C('#5a8ee0'))]); c = mix(c, nero, ss(.22, .04, X) * .55)
        ala(T, A, w, c, None if d else a.m)
    return fine(T, A, a)
def carta(sotto):  # the paper kite, white and black
    T, A = tela(); a, p = MONA['a'], MONA['p']; nero, b0, b1 = C('#17161a'), C('#f3f4ee'), C('#ffffff')
    for w, d in ((p, 0), (a, 1)):
        c = mix(b0, b1, ss(.1, .8, w.r)); c = mix(c, C('#f3e9a8'), .75 * ss(.42, .05, w.r)); c = mix(c, C('#c9d3dc'), .35 * ss(.05, .0, w.d)); c = mix(c, nero, ss(.25, .60, w.v)); c = mix(c, nero, ss(.016, .009, w.d)); c = mix(c, nero, w.macchie(.044, .30, .30)); c = mix(c, nero, w.macchie(.125, .20, .26, 0 if d else 1, 7))
        for x, y, r in ([(.30, .27, .030), (.36, .22, .022), (.21, .17, .020)] if d else [(.22, -.16, .024)]): c = mix(c, nero, ss(r * 1.1, r * .9, np.hypot(X - x, (Y - y) * .5)) * w.m)
        ala(T, A, w, c, (None if d else a.m * .5))
    return fine(T, A, a)
def smeraldo(sotto):  # the birdwing
    T, A = tela(); a, p = LARGA['a'], CODA['p'] if False else LARGA['p']; nero, v0, v1, oro = C('#0a100c'), C('#0e9a52'), C('#5fe07a'), C('#f0c93a')
    for w, d in ((p, 0), (a, 1)):
        c = mix(v0, v1, ss(.05, .85, w.r) * (.5 + .5 * GROSSO)); c = mix(c, C('#19c3b0'), .45 * ss(.4, .9, w.r) * GROSSO)
        if d: z = ss(.040, .085, w.dv) * 0 + ss(.05, .11, np.abs((Y - .05) - (X - .03) * .62)); c = mix(c, nero, np.maximum(z * ss(.92, .72, X * .2 + z), ss(.040, .024, w.d))); lam = ss(.12, .06, np.abs((Y - .10) - (X - .03) * .98)) * ss(.12, .3, X) * ss(.040, .06, w.d); c = mix(c, mix(v1, C('#c8f07a'), GROSSO), lam * .95)
        else: c = mix(c, oro, .85 * ss(.30, .10, X) * ss(-.2, -.55, Y)); c = mix(c, nero, ss(.030, .018, w.d)); c = mix(c, nero, w.macchie(.085, .30, .30, 1, 7))
        c = mix(c, nero, ss(.3, .7, w.v) * .85)
        if sotto: c = mix(c, C('#2d5a3a'), .35)
        ala(T, A, w, c, None if d else a.m)
    return fine(T, A, a)
def fuoco(sotto):  # black, a red ribbon on the long front wing and a cream line on the back one
    T, A = tela(); a, p = LUNGA['a'], LUNGA['p']; n0, n1 = C('#0d0b0f'), C('#2a2028') if not sotto else C('#4a3a34')
    for w, d in ((p, 0), (a, 1)):
        c = mix(n0, n1, ss(.1, .8, w.r) * GROSSO + .25 * ss(.0, .04, w.dv))
        if d: f = ss(.105, .075, np.abs((X - .62) + (Y - .34) * .52) + .03 * (GROSSO - .5)) * ss(.018, .034, w.d); c = mix(c, mix(C('#d6162a'), C('#ff5a34'), ss(.5, .8, X)) if not sotto else C('#e8807a'), f); c = mix(c, n0, ss(.4, .8, w.v) * .7)
        else: f = ss(.040, .026, np.abs((Y + .13) + (X - .1) * .10)) * ss(.06, .12, X) * ss(.030, .05, w.d); c = mix(c, C('#fbeeb0'), f); c = mix(c, C('#d6162a'), w.macchie(.05, .10, None, 3, 7) * .9)
        ala(T, A, w, c, None if d else a.m)
    return fine(T, A, a)
def viola(sotto):
    T, A = tela(); a, p = CODA['a'], LARGA['p']; n0, v0, v1 = C('#170c22'), C('#6a24c8') if not sotto else C('#9a6a9a'), C('#e07ae8') if not sotto else C('#e6c4d8')
    for w, d in ((p, 0), (a, 1)):
        c = mix(v0, v1, ss(.15, .85, w.r) * (.55 + .45 * GROSSO)); c = c * (.78 + .34 * ss(0, .03, w.dv))[..., None]; c = mix(c, n0, ss(.070, .040, w.d - .018 * GROSSO)); c = mix(c, C('#fff2fb'), w.macchie(.034, .17, .10) * .95); c = mix(c, C('#ffffff'), w.macchie(.135, .42, .15, 1 if d else 0, 6) * (.92 if not sotto else .7)); c = mix(c, n0, ss(.4, .8, w.v) * .75)
        if not d: occhio(c, w.m, (.52, -.52), .042, [(1.0, C('#f3a13a')), (.72, C('#170c22')), (.26, C('#b8e0ff'))])
        ala(T, A, w, c, None if d else a.m)
    return fine(T, A, a)
def dorata(sotto):  # the rare one
    T, A = tela(); a, p = CODA['a'], CODA['p']; o0, o1, o2, br = C('#e08a10'), C('#ffd23e'), C('#fff6c4'), C('#6a3606')
    for w, d in ((p, 0), (a, 1)):
        c = mix(o0, o1, ss(.05, .6, w.r)); c = mix(c, o2, .85 * ss(.012, .055, w.dv) * ss(.2, .9, w.r)); c = mix(c, br, ss(.3, .7, w.v) * .8); c = mix(c, br, ss(.030, .016, w.d) * .85); c = mix(c, o2, w.macchie(.040, .20, .14))
        ala(T, A, w, c, None if d else a.m)
    return fine(T, A, a)
if __name__ == '__main__':
    SPECIE = [morpho, danaide, coda, carta, smeraldo, fuoco, viola, dorata]; W = np.zeros((LATO * 4, LATO * 4, 4), np.float32)
    for i, f in enumerate(SPECIE):
        for z in (0, 1):
            T, A = f(z); m = A > .5; d, lab = cv2.distanceTransformWithLabels((~m).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); yx = np.zeros((lab.max() + 1, 2), int); ys, xs = np.nonzero(m); yx[lab[ys, xs]] = np.stack([ys, xs], 1); T = np.where(m[..., None], T, T[yx[lab][..., 0], yx[lab][..., 1]])  # the colour goes on beyond the edge: no dark fringe from afar
            t = cv2.resize(np.dstack([T, A]).astype(np.float32), (LATO, LATO), interpolation=cv2.INTER_AREA); r, c = (i // 4) * 2 + z, i % 4; W[r * LATO:(r + 1) * LATO, c * LATO:(c + 1) * LATO] = t
    rgb = np.clip(W[..., :3], 0, 1) ** (1 / 2.2); img = np.dstack([rgb[..., ::-1], W[..., 3]]); cv2.imwrite(OUT, np.round(img * 255).astype(np.uint8)); print(OUT, img.shape)
