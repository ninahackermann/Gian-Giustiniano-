# The voices of the things that used to answer with an electronic beep: what every course shares (a push, a rubber bump, a bubble, a spring, the egg that is coming), then the animals and the objects
# of single courses. As everything here they are computed from nothing, with the physics of the thing that makes them
from base import *
from animali import voce
def _put(X, t, y, p=0, g=1): # a sound at second t, at place p
    l, r = pan(p); y = np.atleast_1d(y); i = N_(t); m = min(len(y), X.shape[1] - i)
    if m > 0: X[0, i:i + m] += y[:m] * l * g; X[1, i:i + m] += y[:m] * r * g
def _norm(X, k=.80): return X / (np.percentile(np.abs(X), 99.6) + 1e-9) * k
def _liscia(t, P, sec=.014): f = np.interp(t, *zip(*P)); k = N_(sec) | 1; h = np.hanning(k); return np.convolve(np.pad(f, k // 2, 'edge'), h / h.sum(), 'valid')[:len(t)]
def _aria(t, P, V, q=1.1, seme=1): return np.array([scivola(rng(seme + c).normal(size=len(t)), _liscia(t, P, .03), q) for c in (0, 1)]) * inv(t, V)

# ---------- shared by all
def slancio(): # something throws the kart up: the strap that is stretched lets go, and the air takes it away
    sec = 1.0; n = N_(sec); t = np.arange(n) / SR; X = _aria(t, [(0, 320), (.10, 620), (.30, 1750), (.55, 2700), (sec, 1500)], [(0, 0), (.05, .55), (.22, 1), (.42, .62), (.75, .16), (sec, 0)], 1.2, 301); X = X / X.std() * .30
    f = _liscia(t, [(0, 128), (.06, 165), (.20, 330), (.34, 470), (sec, 520)], .02); p = fase(f); a = inv(t, [(0, 0), (.006, 1), (.07, .75), (.20, .42), (.36, .10), (.5, 0), (sec, 0)]); X += (np.sin(p) + .42 * np.sin(2 * p + .6) + .20 * np.sin(3 * p + 1.1)) * a * .62
    _put(X, 0, modi([186, 342, 610, 1060], [.11, .09, .06, .04], [1, .8, .5, .25], .2, 302, .6), 0, .55); colpo('slancio', satura(_norm(X), 1.2), -15, .0012, .35)
def paraurti(): # rubber against rubber
    sec = .30; n = N_(sec); t = np.arange(n) / SR; p = fase(np.interp(t, [0, .03, .12, sec], [395, 275, 205, 180])); x = (np.sin(p) + .5 * np.sin(2.02 * p + .4) + .22 * np.sin(3.1 * p)) * inv(t, [(0, 0), (.003, 1), (.03, .72), (.10, .22), (.20, .03), (sec, 0)])
    x += modi([520, 910, 1480], [.05, .035, .02], [.5, .35, .2], sec, 311, .5); x += filtro(rng(312).normal(size=n), 'band', (500, 2600), 1) * np.exp(-t * 90) * .8; colpo('paraurti', satura(x / np.abs(x).max() * .8, 1.5), -16, .0006, .08)
def scatto(): colpo('scatto', satura(modi([1380, 2540, 3720, 5600], [.040, .028, .018, .010], [1, .62, .4, .2], .09, 321, .55), 1.1), -21, .0004, .03) # a small tooth of wood that gives way
def blop(): # one thick bubble that comes up and opens
    sec = .34; n = N_(sec); t = np.arange(n) / SR; f = _liscia(t, [(0, 170), (.05, 190), (.13, 300), (.20, 470), (sec, 560)], .012); p = fase(f); x = (np.sin(p) + .30 * np.sin(2 * p + .3)) * inv(t, [(0, 0), (.010, .55), (.06, .8), (.13, 1), (.19, .55), (.25, .08), (sec, 0)])
    X = due(x * .8); _put(X, .145, filtro(rng(331).normal(size=N_(.05)), 'band', (700, 3200), 1) * np.exp(-T_(.05) * 120), .1, .55); X += bolle(n, 60, .0025, .0075, 332, 1, .5, 1.2, .5, lambda q: math.exp(-((q - .55) / .16) ** 2)) * .30; colpo('blop', satura(X, 1.15), -16, .002, .08)
def allarme(): # an egg is rolling up behind: the knock of its shell, with a little ring in it
    sec = .24; x = modi([1174, 1762, 2950, 4390, 6100], [.15, .11, .07, .04, .025], [1, .5, .42, .22, .12], sec, 341, .35); x += modi([610, 1020], [.030, .022], [.9, .6], sec, 342, .5); colpo('allarme', satura(x / np.abs(x).max() * .8, 1.15), -18, .0004, .06)
def frenesia(): # a hand that runs up a row of small bells, a rising wind, a cymbal that opens
    sec = 1.75; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); r = rng(351)
    for i in range(30): q = i / 29; f = 820 * 2 ** (2.15 * q + .05 * r.normal()); _put(X, .02 + .72 * q ** .92 + .008 * r.random(), modi([f, f * 2.76, f * 5.40], [.95 - .4 * q, .5, .25], [1, .30, .12], .95, 352 + i, .05), -.75 + 1.5 * q, .30 + .28 * q)
    V = _aria(t, [(0, 380), (.45, 1700), (.85, 4200), (sec, 5200)], [(0, 0), (.25, .35), (.72, 1), (.86, .45), (1.3, .12), (sec, 0)], .9, 383); X += V / V.std() * .16; P = np.array([rumore(n, [(300, -40), (1500, -12), (4200, 0), (9000, -3), (14000, -14)], 386 + c) for c in (0, 1)]) * np.where(t < .74, .25 * (t / .74) ** 3, np.exp(-(t - .74) * 3.2)); X += P * .24
    _put(X, .74, modi([196, 392, 588, 785], [.35, .30, .2, .14], [1, .7, .35, .2], .5, 388, .5), 0, .55); colpo('frenesia', satura(_norm(X), 1.2), -15, .002, .5)
def boing(): # a spring that has been let go
    sec = .95; n = N_(sec); t = np.arange(n) / SR; m = np.exp(-t * 4.2); f = 172 * (1 + .22 * (1 - np.exp(-t * 7))) * (1 + .30 * m * np.sin(2 * PI * 13.5 * t - .6)); p = fase(f); a = inv(t, [(0, 0), (.003, 1), (.10, .8), (.35, .42), (.7, .10), (sec, 0)])
    x = sum(np.sin(k * p + k * .9) * w * (1 + .5 * m * np.sin(2 * PI * 13.5 * t + k)) for k, w in ((1, 1), (2, .62), (3, .55), (4, .34), (5, .26), (7, .14), (9, .08))) * a; x += modi([640, 1510, 2330], [.12, .08, .05], [.5, .35, .2], sec, 391, .5); colpo('boing', satura(coda(x / np.abs(x).max() * .8, .5, .6, .008, .14, 39)[:, :n], 1.2), -16, .0008, .25)
def sparge(): # a handful of seeds falls and bounces on the road
    sec = .75; n = N_(sec); X = np.zeros((2, n)); r = rng(395)
    for i in range(46):
        q = (i / 46) ** 1.25; f = 2100 * 2 ** (1.1 * r.random()); _put(X, .01 + .60 * q + .03 * r.random(), modi([f, f * 1.74, f * 2.9], [.020, .014, .008], [1, .5, .25], .04, 396 + i, .5), r.random() * 1.6 - .8, (.5 + .7 * r.random()) * (1 - .72 * q))
    X += grani(n, 300, (.002, .006), 2400, 6500, 398, .8, 1.4, lambda q: max(0, 1 - q * 1.4)) * .5; colpo('sparge', satura(_norm(X), 1.1), -18, .0006, .12)

# ---------- lighthouse
def fune(): # the pulley runs on the rope of steel: it sings, and every strand passes under it
    sec = 2.4; n = N_(sec); t = np.arange(n) / SR; u = 1 + .30 * np.sin(2 * PI * 20 * t) + .12 * np.sin(2 * PI * 40 * t + 1); X = np.array([rumore(n, [(200, -34), (520, -12), (980, 0), (1900, -2), (3600, -12), (8000, -28)], 401 + c) for c in (0, 1)]) * u * (1 + .15 * lento(n, 6, 403)) * .34
    for k, (f, a) in enumerate(((845, .30), (1262, .26), (1690, .16), (2535, .09))): X += np.sin(2 * PI * round(f * sec) / sec * t + 1.3 * np.sin(2 * PI * 5 / sec * t + k)) * a * (1 + .35 * lento(n, 9, 404 + k)) * .42
    for i in range(6): _put(X, i * .4, modi([430, 980, 1720], [.05, .035, .02], [1, .6, .35], .08, 410 + i, .7), .2 * (-1) ** i, .42)
    giro_dentro('fune', satura(_norm(X), 1.1), -22)
def campanaccio(): # the bell at the neck of a sheep: a folded sheet of iron
    sec = .8; x = modi([548, 836, 1274, 1716, 2490, 3380], [.46, .38, .24, .17, .11, .07], [.85, 1, .55, .42, .28, .14], sec, 421, .30); x[N_(.09):] += .22 * x[:len(x) - N_(.09)]; X = coda(x, 1.0, .6, .02, .18, 42)[:, :N_(sec)]; colpo('campanaccio', satura(X / np.abs(X).max() * .8, 1.1), -20, .0006, .3)

# ---------- city
def ala_grande(): # one beat of wings as wide as a street
    sec = .62; n = N_(sec); t = np.arange(n) / SR; X = _aria(t, [(0, 170), (.10, 420), (.22, 640), (.40, 300), (sec, 160)], [(0, 0), (.08, .55), (.19, 1), (.30, .55), (.48, .12), (sec, 0)], .8, 431); X = X / X.std() * .34
    G = grani(n, 260, (.004, .018), 1200, 4800, 433, .9, 1.6, lambda q: math.exp(-((q - .34) / .16) ** 2)); X += G / (G.std() + 1e-9) * .085; p = fase(np.interp(t, [0, .18, sec], [96, 128, 78])); X += np.sin(p) * inv(t, [(0, 0), (.14, .8), (.24, .5), (.5, 0), (sec, 0)]) * .45; colpo('ala_grande', satura(_norm(X), 1.25), -16, .004, .2)

# ---------- island
def biglia(): # two marbles of glass
    sec = .30; X = np.zeros((2, N_(sec)))
    for q, k, a, s in ((0, 1, 1, 441), (.052, 1.07, .50, 442), (.088, 1.03, .24, 443), (.112, 1.09, .12, 444)): _put(X, q, modi([2280 * k, 3850 * k, 5420 * k, 7600 * k], [.075, .050, .034, .022], [1, .66, .42, .2], .14, s, .5), -.2 + q * 4, a)
    colpo('biglia', satura(_norm(X), 1.1), -18, .0003, .08)
def cocco(): # a coconut as big as a barrel bounces on the stones
    sec = .42; n = N_(sec); t = np.arange(n) / SR; x = modi([236, 388, 655, 1080, 1740], [.17, .13, .09, .05, .03], [1, .95, .6, .34, .18], sec, 451, .6); p = fase(np.interp(t, [0, .05, sec], [205, 138, 110])); x += np.sin(p) * inv(t, [(0, 0), (.004, 1), (.06, .6), (.2, .05), (sec, 0)]) * .8; colpo('cocco', satura(x / np.abs(x).max() * .8, 1.45), -15, .0006, .12)
def sughero(): # the cork begins to turn in the neck of the bottle
    sec = .26; n = N_(sec); t = np.arange(n) / SR; f = _liscia(t, [(0, 330), (.08, 410), (.13, 385), (.22, 560), (sec, 600)], .01); p = fase(f * (1 + .05 * lento(n, 120, 461, 30))); w = (p / (2 * PI)) % 1; x = (w ** 3 - .25); x = scivola(x, np.full(n, 980.), 2.2) + .7 * scivola(x, np.full(n, 2250.), 3) + .25 * x; x *= inv(t, [(0, 0), (.02, .8), (.10, .5), (.16, 1), (.23, .7), (sec, 0)]); colpo('sughero', satura(x / np.abs(x).max() * .8, 1.2), -20, .002, .03)

# ---------- volcano, valley
def canna(): # a pipe of basalt as tall as a house: the breath finds the edge, then the stone sings (A 440 at rate 1)
    sec = 2.5; n = N_(sec); t = np.arange(n) / SR; f0 = 440.; a = inv(t, [(0, 0), (.05, .35), (.13, .9), (.30, 1), (1.05, .85), (1.5, .30), (2.1, .04), (sec, 0)]); d = 1 + .0016 * lento(n, 7, 471); p = fase(f0 * d); X = np.zeros((2, n))
    for h, w in ((1, 1), (2, .46), (3, .34), (4, .13), (5, .12), (6, .05), (8, .03)): X += np.array([np.sin(h * p + h * .8 + c * .5 * (h > 1)) for c in (0, 1)]) * w * a ** (1 + .22 * h)
    C = np.array([filtro(rng(472 + c).normal(size=n), 'band', (700, 3400), 1) for c in (0, 1)]) * inv(t, [(0, 0), (.015, 1), (.07, .55), (.16, .12), (1.1, .09), (1.6, .02), (sec, 0)]); X += C / C.std() * .05
    X = X * .5 + coda(X.mean(0) * .5, 2.0, .65, .03, .42, 47)[:, :n]; colpo('canna', satura(_norm(X), 1.1), -17, .004, .5)
def crepe(): # the rock that splits: some dry clicks one on the other, a chip that jumps away
    for nome, seme, L in (('crepa1', 481, ((0, 1, 1), (.021, .7, 1.25), (.034, .9, .86), (.085, .4, 1.5), (.16, .22, 1.9))), ('crepa2', 491, ((0, .7, 1.2), (.012, 1, .9), (.05, .6, 1.4), (.064, .5, 1.1), (.13, .3, 1.7), (.21, .15, 2.1)))):
        X = np.zeros((2, N_(.42))); r = rng(seme)
        for i, (q, a, k) in enumerate(L): y = modi([262 * k, 590 * k, 1130 * k, 2050 * k, 3300 * k], [.055, .04, .03, .018, .010], [.9, 1, .75, .5, .3], .09, seme + i, .9); _put(X, q, y, r.random() * .8 - .4, a)
        X += grani(N_(.42), 120, (.002, .008), 900, 4200, seme + 8, .7, 1.4, lambda q: math.exp(-q * 5)) * .5; colpo(nome, satura(_norm(X), 1.25), -18, .0004, .1)

# ---------- jazz
def proiettore(): # the projector of the open-air cinema: the claw that pulls the film down, twenty-four times a second
    sec = 2.0; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); r = rng(501)
    for i in range(48): k = 1 + .06 * r.normal(); _l = modi([640 * k, 1420 * k, 2750 * k, 4300 * k], [.016, .012, .008, .005], [.7, 1, .7, .35], .03, 502 + i % 7, .8); _put(X, (i + .05 * r.random()) / 24, _l, -.2, .55 if i % 2 else .8); _put(X, (i + .46) / 24, _l * .35, .3, .5)
    X += np.array([rumore(n, [(200, -18), (480, -4), (1100, 0), (2600, -6), (6000, -20)], 511 + c) for c in (0, 1)]) * .045; X += (np.sin(2 * PI * 120 * t) + .6 * np.sin(2 * PI * 240 * t + 1) + .25 * np.sin(2 * PI * 360 * t)) * .05; giro_dentro('proiettore', satura(_norm(X), 1.1), -25)
def tacchi(): # the iron of a dancing shoe on the boards: the toe, the heel
    for nome, F, s, corpo in (('tacco1', (980, 2340, 3650, 5200), 521, (268, 430)), ('tacco2', (760, 1840, 2900, 4400), 526, (196, 335))):
        x = modi(list(F), [.045, .034, .022, .014], [.75, 1, .7, .4], .20, s, .55); x += modi(list(corpo), [.085, .060], [1, .6], .20, s + 1, .4) * .9; X = coda(x, .35, .5, .006, .14, 52)[:, :N_(.2)]; colpo(nome, satura(X / np.abs(X).max() * .8, 1.2), -16, .0004, .06)
def metronomi(): # the arm of a metronome as tall as a house: tick on one side, tock on the other
    for nome, k, s in (('metro_tic', 1.0, 531), ('metro_toc', .74, 535)):
        x = modi([1120 * k, 1910 * k, 3050 * k], [.055, .035, .02], [1, .55, .3], .34, s, .4); x += modi([232 * k, 418 * k, 690 * k], [.16, .12, .08], [1, .7, .4], .34, s + 1, .3) * .85; X = coda(x, .6, .55, .008, .18, 53)[:, :N_(.34)]; colpo(nome, satura(X / np.abs(X).max() * .8, 1.2), -16, .0004, .12)

# ---------- the history of life
def ruggito(): # lungs as big as a car: it opens low, tears in the middle, and the valley keeps it for a while
    sec = 2.6; n = N_(sec); t = np.arange(n) / SR; f = _liscia(t, [(0, 74), (.12, 92), (.45, 118), (.85, 126), (1.3, 104), (1.7, 78), (sec, 60)], .05); a = inv(t, [(0, 0), (.05, .45), (.18, .85), (.5, 1), (1.0, .95), (1.45, .55), (1.85, .12), (2.1, 0), (sec, 0)])
    x = voce(f, sec, [(420, 190, 1), (880, 260, .85), (1560, 420, .5), (2700, 700, .22)], 48, .55, 2.0, a, .05, 541); x /= np.abs(x).max(); s = voce(f / 2, sec, [(330, 180, 1), (760, 260, .5)], 40, .6, 2.4, a, 0, 543); x += s / np.abs(s).max() * .5
    x += filtro(rng(545).normal(size=n), 'band', (380, 2400), 1) * a * np.clip(1 + .8 * lento(n, 48, 546, 12), 0, 2.6) * .16; X = coda(x, 2.1, .7, .04, .36, 54)[:, :n]; colpo('ruggito', satura(_norm(X), 1.7), -13, .004, .6)
def scintilla(): # the first spark of life: an electric arc that jumps and jumps again
    sec = .95; n = N_(sec); t = np.arange(n) / SR; r = rng(551); X = np.zeros((2, n)); q = 0
    while q < .78: d = .006 + .030 * r.random(); m = N_(d); w = filtro(r.normal(size=m), 'band', (900, 6500), 1) * np.exp(-np.arange(m) / m * 3) * (np.sin(2 * PI * 100 * (q + np.arange(m) / SR)) ** 2 * .7 + .3); _put(X, q, w, r.random() * 1.2 - .6, .5 + .9 * r.random()); q += d + .035 * r.random() ** 2
    X += np.array([rumore(n, [(300, -20), (900, -4), (2600, 0), (7000, -8)], 552 + c) for c in (0, 1)]) * np.abs(np.sin(2 * PI * 50 * t)) ** 6 * inv(t, [(0, 0), (.02, 1), (.7, .6), (sec, 0)]) * .30; colpo('scintilla', satura(_norm(X), 1.2), -18, .001, .12)
def glop(): # something very big and soft closes around the kart
    sec = 1.0; n = N_(sec); t = np.arange(n) / SR; f = _liscia(t, [(0, 330), (.09, 150), (.20, 118), (.34, 210), (.52, 380), (sec, 420)], .02); p = fase(f); x = (np.sin(p) + .45 * np.sin(2 * p + .5) + .2 * np.sin(3 * p)) * inv(t, [(0, 0), (.006, .9), (.10, 1), (.20, .55), (.34, .8), (.52, .32), (.75, .05), (sec, 0)]); X = due(x * .7)
    X += bolle(n, 130, .0028, .012, 561, 1, .6, 1.2, .8, lambda q: np.interp(q, [0, .1, .3, .6, 1], [.2, 1, .8, .5, 0])) * .42; A = _aria(t, [(0, 900), (.15, 420), (.5, 800), (sec, 500)], [(0, 0), (.02, .8), (.18, .35), (.5, .3), (.8, 0), (sec, 0)], 1, 563); X += A / A.std() * .10; colpo('glop', satura(_norm(X), 1.35), -15, .001, .25)

# ---------- desert
VOCALI = {'i': ((290, 90, 1), (1950, 220, .42), (2750, 300, .30)), 'o': ((440, 110, 1), (820, 150, .70), (2450, 300, .16)), 'a': ((720, 150, 1), (1180, 180, .72), (2500, 320, .22)), 'u': ((320, 90, 1), (760, 140, .50), (2250, 300, .10)), 'e': ((480, 110, 1), (1720, 220, .48), (2450, 300, .26))}
def voce_sabbia(): # the cave that speaks with its mouth full of sand: «Chi osa disturbare il mio riposo?»
    SIL = [('k', 'i', .17), ('', 'o', .17), ('s', 'a', .20), ('d', 'i', .15), ('st', 'u', .17), ('b', 'a', .19), ('r', 'e', .15), ('', 'i', .13), ('m', 'i', .14), ('', 'o', .15), ('r', 'i', .16), ('p', 'o', .24), ('s', 'o', .46)]; sec = sum(d for *_, d in SIL) + .75; n = N_(sec); t = np.arange(n) / SR; B = []; F0 = []; q = 0
    for i, (c, v, d) in enumerate(SIL): F0 += [(q, 86 - 1.6 * i + (7 if i in (2, 5, 11) else 0)), (q + d * .6, 82 - 1.8 * i + (9 if i in (2, 5, 11) else 0))]; B.append((q, d, c, v)); q += d
    f = _liscia(t, F0 + [(q, 50), (sec, 46)], .03); x = np.zeros(n)
    for v in VOCALI:
        a = np.zeros(n)
        for q, d, c, w in B:
            if w == v: a = np.maximum(a, np.interp(t, [q + (.035 if c else 0), q + .065, q + d * .78, q + d + .02], [0, 1, .85, 0]))
        x += voce(f, sec, VOCALI[v], 44, .62, 1.6, a, .05, 571)
    x /= np.abs(x).max()
    for q, d, c, v in B:
        for s in c:
            if s == 's': m = N_(.085); x[N_(q):N_(q) + m] += filtro(rng(573).normal(size=m), 'band', (2200, 5200), 1) * np.hanning(m) * .32
            elif s in 'kptdb': m = N_(.03); x[N_(q + .015):N_(q + .015) + m] += filtro(rng(574).normal(size=m), 'band', (300, 1800) if s in 'pbd' else (900, 2600), 1) * np.exp(-T_(.03)[:m] * 130) * .6
    X = due(x); G = grani(n, 420, (.004, .02), 260, 1500, 575, .9, 1.5, lambda q: np.interp(q, [0, .05, .7, 1], [.2, 1, .9, 0])); X += G / (G.std() + 1e-9) * .05; X = X * .8 + coda(x, 2.4, .7, .05, .40, 57)[:, :n] * .6; colpo('voce_sabbia', satura(_norm(X), 1.6), -14, .003, .5)
def gong(): # a plate of bronze, far inside the cave
    sec = 2.9; n = N_(sec); t = np.arange(n) / SR; f = 196.; x = np.zeros(n)
    for k, d, a, s in ((1, 2.6, 1, .0), (1.48, 2.1, .62, .02), (2.02, 1.8, .66, .03), (2.46, 1.5, .40, .05), (2.98, 1.3, .44, .07), (3.63, 1.0, .28, .09), (4.72, .7, .2, .11), (6.1, .5, .12, .12)): x += np.sin(2 * PI * f * k * (1 + .004 * np.exp(-t * 3)) * t + k) * a * np.exp(-6.91 * t / d) * (1 - np.exp(-t / (.004 + s)))
    X = coda(x, 1.8, .6, .03, .30, 58)[:, :n]; colpo('gong', satura(_norm(X), 1.15), -18, .002, .6)
def mostrini(): # the little sand creatures, when somebody drives over their heads: «uè!»
    for nome, P, seme in (('mostrino1', [(0, 520), (.05, 760), (.12, 900), (.20, 640), (.26, 560)], 581), ('mostrino2', [(0, 610), (.04, 830), (.09, 790), (.13, 980), (.21, 760), (.27, 620)], 584)):
        sec = P[-1][0]; n = N_(sec); t = np.arange(n) / SR; x = voce(_liscia(t, P), sec, [(900, 380, 1), (1850, 520, .7), (3200, 900, .3)], 14, .7, 1.3, inv(t, [(0, 0), (.015, .9), (.12, 1), (.20, .7), (sec, 0)]), .06, seme); colpo(nome, coda(x / np.abs(x).max() * .8, .4, .5, .01, .16, 59), -17, .002, .1)
def cammello(): # it complains, as camels do
    sec = 1.35; n = N_(sec); t = np.arange(n) / SR; f = _liscia(t, [(0, 128), (.18, 118), (.42, 92), (.52, 100), (.80, 152), (1.05, 112), (sec, 84)], .03); a = inv(t, [(0, 0), (.06, .8), (.30, .9), (.47, .30), (.60, .9), (.9, 1), (1.18, .4), (sec, 0)]); x = voce(f, sec, [(360, 130, 1), (760, 190, .85), (1450, 300, .55), (2500, 500, .22)], 44, .55, 1.8, a, .05, 591); X = coda(x / np.abs(x).max() * .8, .9, .6, .02, .18, 60)[:, :n]; colpo('cammello', satura(_norm(X), 1.5), -16, .004, .2)

# ---------- coast
def pavone(): # «pa-ôn!», heard all over the garden
    sec = .78; n = N_(sec); t = np.arange(n) / SR; f = _liscia(t, [(0, 560), (.10, 700), (.20, 1040), (.30, 1085), (.44, 880), (.66, 500), (sec, 455)], .02); a = inv(t, [(0, 0), (.02, .55), (.12, .5), (.17, .35), (.22, 1), (.42, .95), (.62, .45), (sec, 0)]); x = voce(f, sec, [(1050, 360, 1), (1900, 480, .85), (3300, 800, .42)], 16, .45, .8, a, .03, 601); X = coda(x / np.abs(x).max() * .8, 1.4, .55, .03, .28, 61)[:, :N_(1.3)]; colpo('pavone', satura(_norm(X), 1.3), -16, .003, .4)
def schiocco(): # a tongue as long as a bus: the lips that part, the whip, the wet slap at its end
    sec = .46; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); _put(X, 0, modi([420, 980, 1700], [.05, .03, .02], [1, .6, .3], .08, 611, .6), 0, .55); A = _aria(t, [(0, 700), (.06, 3800), (.11, 5200), (.2, 1500), (sec, 700)], [(0, 0), (.05, .55), (.10, 1), (.13, .15), (.3, .03), (sec, 0)], 1.1, 612); X += A / A.std() * .17
    _put(X, .105, filtro(rng(614).normal(size=N_(.16)), 'band', (500, 3600), 1) * np.exp(-T_(.16) * 42), 0, .9); _put(X, .105, modi([196, 318, 560], [.14, .10, .06], [1, .8, .4], .2, 615, .4), 0, .8); X += bolle(n, 90, .002, .007, 616, 1, .5, 1.2, .6, lambda q: math.exp(-((q - .36) / .12) ** 2)) * .28; colpo('schiocco', satura(_norm(X), 1.3), -15, .0006, .12)
TUTTI = [slancio, paraurti, scatto, blop, allarme, frenesia, boing, sparge, fune, campanaccio, ala_grande, biglia, cocco, sughero, canna, crepe, proiettore, tacchi, metronomi, ruggito, scintilla, glop, voce_sabbia, gong, mostrini, cammello, pavone, schiocco]
# ---------- the finish: a small brass band on the rim of the nest. First place: three quick steps up and a long open chord; the others: two warm horns that say well done
def _ottoni(X, tipo, L, p, g, s): # L: (second, how long, midi, strength)
    import mondo; from orchestra import fiato
    for t0, y in fiato(L, tipo, s): a = max(0, t0); _put(X, a, y[int((a - t0) * SR):], p, g)
def traguardo():
    from orchestra import timpano, rullo, triangolo
    sec = 3.1; X = np.zeros((2, N_(sec))); q = .135; lunga = 1.25
    S = [(0, q * .86, 67), (q, q * .86, 72), (2 * q, q * .86, 76), (3 * q, q * 1.55, 79), (5 * q, q * .80, 76), (6 * q, lunga, 84)]; A = [(0, q * .86, 60), (q, q * .86, 67), (2 * q, q * .86, 72), (3 * q, q * 1.55, 74), (5 * q, q * .80, 71), (6 * q, lunga, 79)]
    B = [(3 * q, q * 1.55, 67), (5 * q, q * .80, 67), (6 * q, lunga, 76)]; C = [(3 * q, q * 1.55, 59), (5 * q, q * .80, 55), (6 * q, lunga, 60)]
    for k, (L, tipo, p, g) in enumerate([(S, 'tromba', -.30, 1.0), (S, 'tromba', .34, .62), (A, 'tromba', .12, .72), (B, 'trombone', -.45, .74), (C, 'trombone', .42, .86), ([(a, d, m - 12) for a, d, m in C], 'trombone', 0, .55)]):
        _ottoni(X, tipo, [(a + .004 * k, d, m + (.05 if k == 1 else 0), .78 if d < .2 else .95) for a, d, m in L], p, g, 701 + 7 * k)
    X = X / np.abs(X).max() * .62; r = rullo(3 * q, .15, .7); _put(X, 3 * q, r / np.abs(r).max(), .2, .15)
    for t0, m, g in ((0, 48, .30), (3 * q, 43, .26), (6 * q, 48, .52)): y = timpano(m, 1); _put(X, t0, y / np.abs(y).max(), -.15, g)
    n = N_(1.9); P = rumore(n, [(300, -38), (1500, -12), (4200, 0), (9000, -3), (14000, -12)], 741) * np.exp(-T_(1.9) * 2.3) * np.clip(T_(1.9) / .003, 0, 1); _put(X, 6 * q, P / P.std() * .13, .25, .62); y = triangolo(); _put(X, 6 * q, y / np.abs(y).max(), .5, .07)
    Y = np.array([coda(X[c], 1.1, .45, .014, .20, 751 + c)[c] for c in (0, 1)])[:, :N_(3.4)]; colpo('traguardo', satura(_norm(Y), 1.15), -14, .002, .55)
def arrivati():
    from orchestra import timpano
    sec = 2.2; X = np.zeros((2, N_(sec))); q = .15
    for k, (L, tipo, p, g) in enumerate([([(0, q * .9, 67), (q, q * .9, 72), (2 * q, 1.0, 76)], 'corno', -.28, 1.0), ([(0, q * .9, 64), (q, q * .9, 67), (2 * q, 1.0, 72)], 'corno', .28, .85), ([(2 * q, 1.0, 60)], 'trombone', .1, .62)]):
        _ottoni(X, tipo, [(a + .004 * k, d, m, .7 if d < .2 else .85) for a, d, m in L], p, g, 761 + 7 * k)
    X = X / np.abs(X).max() * .62; y = timpano(48, 1); _put(X, 2 * q, y / np.abs(y).max(), 0, .28)
    Y = np.array([coda(X[c], 1.0, .5, .014, .22, 781 + c)[c] for c in (0, 1)])[:, :N_(2.5)]; colpo('arrivati', satura(_norm(Y), 1.1), -16, .002, .5)
TUTTI += [traguardo, arrivati]
