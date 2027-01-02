# «Visita Roma» (game/pasta.js, mercato.js): what the pasta does when a kart meets it. Dough is soft and springs back, dry pasta is hollow and clacks, tomatoes burst; the market calls, the little three-wheeled van
# grumbles, Nonna's pot boils, and every good thing one does is one more note of a mandolin (it plays the chord of the music: see intona in game.js).
from base import *
from animali import voce, stanza
def _put(X, t, y, p=0., g=1.): l, r = pan(p); i = t * SR; somma(X[0], i, y * g * l); somma(X[1], i, y * g * r)
def _norm(X, k=99.6): return X / (np.percentile(np.abs(X), k) + 1e-9) * .80
def _tubo(f, forza, seme, lungo=1.): # a hollow piece of dry pasta that knocks: short, clear, a little of the air inside
    return modi([f, f * 2.62, f * 4.85, f * .52], [.060 * lungo, .034 * lungo, .020, .045], [1, .62, .30, .45], .13 * lungo + .05, seme, .55) * forza
def raviolo(): # a pillow of dough as big as a kart: it goes down, it pushes back, and a cloud of flour comes out
    sec = .78; n = N_(sec); t = np.arange(n) / SR
    f = np.interp(t, [0, .04, .11, .22, .34, .50, sec], [132, 92, 118, 232, 318, 296, 290]); a = inv(t, [(0, 0), (.005, 1), (.07, .85), (.13, .62), (.20, .95), (.31, .48), (.48, .12), (.66, 0), (sec, 0)]); wob = 1 + .045 * np.sin(2 * PI * 15 * t) * inv(t, [(0, 0), (.16, 0), (.22, 1), (sec, .3)])
    y = (np.sin(fase(f * wob)) + .55 * np.sin(2 * fase(f * wob) + .4) + .24 * np.sin(3 * fase(f * wob) + 1.1)) * a
    X = np.array([rumore(n, [(120, -14), (340, 0), (900, -3), (2000, -15), (6000, -38)], 5 + c) * inv(t, [(0, 0), (.004, 1), (.045, .42), (.16, .05), (.22, 0), (sec, 0)]) * .50 + rumore(n, [(700, -20), (2200, 0), (5200, -4), (9000, -15)], 9 + c) * inv(t, [(0, 0), (.03, 0), (.075, .5), (.20, .24), (.55, 0), (sec, 0)]) * .20 for c in (0, 1)])
    X += y * .74; colpo('raviolo', satura(_norm(X), 1.45), -13, .002, .2)
def fettuccine(): # a curtain of ribbons hung out to dry: one drives through it, they slap, they swing behind
    sec = .95; n = N_(sec); t = np.arange(n) / SR; X = grani(n, 300, (.010, .034), 620, 3800, 21, .9, 1.1, lambda q: np.interp(q * sec, [0, .03, .11, .24, .42, .8], [.1, 1, .9, .42, .16, 0])) * 1.05
    for c in (0, 1): X[c] += rumore(n, [(260, -16), (700, -3), (1900, 0), (4200, -5), (8000, -18)], 23 + c) * inv(t, [(0, 0), (.05, .8), (.14, 1), (.34, .30), (.70, .06), (sec, 0)]) * (1 + .62 * np.sin(2 * PI * np.cumsum(np.interp(t, [0, .3, sec], [24, 17, 11])) / SR + c * 1.3)) * .30
    colpo('fettuccine', satura(_norm(X), 1.2), -17, .004, .3)
def gnocco(): # a potato as big as a washing machine: no edge, only weight
    sec = .62; n = N_(sec); t = np.arange(n) / SR; f = np.interp(t, [0, .03, .13, .22, .36, sec], [205, 128, 78, 126, 104, 100]); y = (np.sin(fase(f)) + .55 * np.sin(2 * fase(f) + .5) + .22 * np.sin(3 * fase(f))) * inv(t, [(0, 0), (.006, 1), (.10, .78), (.17, .30), (.23, .46), (.42, .08), (sec, 0)])
    X = np.array([rumore(n, [(90, -12), (260, 0), (620, -2), (1300, -13), (3000, -30)], 31 + c) * inv(t, [(0, 0), (.005, 1), (.06, .5), (.16, .12), (.22, .24), (.38, 0), (sec, 0)]) for c in (0, 1)]) * .46 + y * .80
    colpo('gnocco', satura(_norm(X), 1.6), -13, .002, .15)
def matterello(): # a rolling pin as long as the road goes to and fro on the dough: wood, a hollow rumble, and its handles that knock
    sec = 2.4; n = N_(sec); g = rng(41); X = np.array([rumore(n, [(55, -10), (110, 0), (230, -1), (480, -7), (1000, -18), (2600, -34)], 42 + c) * np.clip(1 + .42 * lento(n, 9, 44 + c), .2, 2.2) for c in (0, 1)]) * .30
    for k in range(13): f = g.uniform(.94, 1.07); _put(X, (k + g.uniform(-.16, .16)) * sec / 13, modi([212 * f, 388 * f, 655 * f, 1010 * f, 1560 * f], [.11, .085, .060, .040, .022], [1, .85, .6, .34, .16], .16, 50 + k, .35), g.uniform(-.4, .4), (.62 if k % 2 else .95) * g.uniform(.7, 1.1) * .55)
    X += grani(n, 46, (.018, .050), 380, 1100, 46, .5, 1.4) * .32; giro('matterello', satura(_norm(X, 99.8), 1.3), -20)
def sfoglia(): # and whoever is under it comes out as a sheet of lasagne
    sec = 1.05; n = N_(sec); t = np.arange(n) / SR; f = np.interp(t, [0, .05, .42, .55, sec], [320, 260, 74, 66, 66]); tr = .5 + .5 * np.sign(np.sin(2 * PI * np.cumsum(np.interp(t, [0, .45, sec], [34, 22, 20])) / SR)); k = np.ones(160) / 160; tr = np.convolve(tr, k, 'same')
    y = (np.sin(fase(f)) + .7 * np.sin(2 * fase(f) + .3) + .5 * np.sin(3 * fase(f)) + .3 * np.sin(5 * fase(f))) * inv(t, [(0, 0), (.006, 1), (.30, .8), (.46, .35), (.56, 0), (sec, 0)]) * (.35 + .65 * tr)
    X = np.array([rumore(n, [(150, -8), (420, 0), (1100, -3), (2600, -12), (7000, -30)], 51 + c) * inv(t, [(0, 0), (.005, 1), (.05, .55), (.38, .32), (.50, .05), (.58, 0), (sec, 0)]) * (.5 + .5 * tr) for c in (0, 1)]) * .48 + y * .62
    for q, a in ((.60, 1.), (.735, .62), (.845, .36)): m = N_(.10); s = np.arange(m) / SR; w = rumore(m, [(180, -8), (520, 0), (1500, -3), (4200, -14)], int(q * 99)) * np.minimum(1, s / .003) * np.exp(-s * 46); _put(X, q, w, .3 - .5 * a, .75 * a) # (the sheet flaps)
    colpo('sfoglia', satura(_norm(X), 1.5), -13, .002, .12)
def gonfia(): # ... until it pops back into shape
    sec = .60; n = N_(sec); t = np.arange(n) / SR; f = np.interp(t, [0, .17, .19, .26, .36, sec], [165, 690, 900, 620, 700, 660]); y = (np.sin(fase(f)) + .34 * np.sin(2 * fase(f))) * inv(t, [(0, 0), (.02, .45), (.165, .95), (.185, 1), (.24, .5), (.40, .14), (sec, 0)]); X = due(y * .62)
    X += np.array([rumore(n, [(500, -18), (1500, 0), (3600, -2), (8000, -14)], 61 + c) * inv(t, [(0, 0), (.02, .3), (.15, .55), (.18, 0), (sec, 0)]) for c in (0, 1)]) * .20; _put(X, .175, modi([410, 905, 1580, 2450], [.085, .060, .035, .020], [1, .8, .45, .2], .14, 63, 1.1), 0, 1.1)
    colpo('gonfia', satura(_norm(X), 1.3), -14, .002, .15)
def penne(): # skittles of dry pasta: hollow, light, many
    for nome, quanti, sec, seme, db in (('penne1', 7, .62, 71, -15), ('penne2', 7, .62, 72, -15), ('penne_tutte', 34, 1.9, 73, -13)):
        n = N_(sec); X = np.zeros((2, n)); g = rng(seme)
        for k in range(quanti): q = .004 + (g.exponential(.085) if k < quanti * .55 else g.uniform(.15, sec - .25)); q = min(q, sec - .2); _put(X, q, _tubo(g.uniform(560, 1380), 1., seme * 10 + k, g.uniform(.8, 1.5)), g.uniform(-.8, .8), g.uniform(.4, 1.) * (1 if q < .25 else .55) * math.exp(-q * 1.0))
        for p0, f, v in ((.34, 760, 11), (.52, 980, 9)) if quanti > 9 else ((.20, 840, 13),): # one of them rolls away, quicker and quicker
            q, d, a = p0, 1 / v, .62
            while q < sec - .12 and d > .022: _put(X, q, _tubo(f * g.uniform(.97, 1.03), 1., int(q * 1000), .7), .5 if f > 900 else -.5, a); q += d; d *= .84; a *= .84
        colpo(nome, satura(coda(X[0], .35, .6, .006, .16, seme)[:, :n] * .6 + _norm(X) * .8, 1.2), db, .0008, .12)
def fusillo(): # a screw of pasta that turns and takes the kart round with it
    sec = .95; n = N_(sec); t = np.arange(n) / SR; giri_ = np.cumsum(np.interp(t, [0, .25, .7, sec], [9, 17, 15, 9])) / SR; w = 2 * PI * giri_; a = inv(t, [(0, 0), (.05, .7), (.22, 1), (.62, .6), (sec, 0)]); f = np.interp(t, [0, .3, .7, sec], [286, 560, 690, 600]); y = (np.sin(fase(f)) + .42 * np.sin(2 * fase(f) + .7) + .16 * np.sin(3 * fase(f))) * a; b = scivola(rumore(n, [(300, -10), (900, 0), (3200, -2), (8000, -16)], 81), np.interp(t, [0, .3, .7, sec], [800, 2100, 2500, 1500]), 1.6); b = b / (np.std(b) + 1e-9) * a
    X = np.array([(y * .42 + b * .30) * (.28 + .72 * (.5 + .5 * np.sin(w + c * PI * .8)) ** 1.6) for c in (0, 1)]); colpo('fusillo', satura(_norm(X), 1.25), -16, .004, .25)
def rigatone(): # inside a rigatone as long as a gallery: the tyres run over its ridges, and it hums like a pipe
    sec = 1.8; k = 76; n = N_(sec); g = rng(91); X = np.array([rumore(n, [(70, -12), (165, 0), (330, -2), (495, -4), (900, -12), (2200, -26)], 92 + c) * np.clip(1 + .25 * lento(n, 6, 94 + c), .3, 2) for c in (0, 1)]) * .20
    for i in range(k): _put(X, (i + g.uniform(-.06, .06)) * sec / k, modi([166, 334, 500, 838, 1340, 2150], [.10, .085, .070, .045, .028, .016], [.8, 1, .85, .6, .36, .18], .12, 95 + i, .55), (.35 if i % 2 else -.35), g.uniform(.75, 1.05) * .30)
    giro('rigatone', satura(_norm(X, 99.8), 1.25), -20)
def pomodoro(): # a tomato under the wheels
    for nome, f0, seme in (('pomodoro1', 300, 101), ('pomodoro2', 255, 105)):
        sec = .52; n = N_(sec); t = np.arange(n) / SR; f = np.interp(t, [0, .05, .11, sec], [f0, f0 * .42, f0 * .55, f0 * .5]); y = (np.sin(fase(f)) + .5 * np.sin(2 * fase(f))) * inv(t, [(0, 0), (.004, 1), (.05, .55), (.12, .1), (.2, 0), (sec, 0)])
        X = np.array([rumore(n, [(200, -9), (620, 0), (1500, -1), (3400, -8), (8000, -24)], seme + c) * np.clip(1 + .8 * lento(n, 70, seme + 2 + c), 0, 2.6) * inv(t, [(0, 0), (.004, 1), (.045, .52), (.15, .20), (.34, .04), (sec, 0)]) for c in (0, 1)]) * .55 + y * .70
        X += bolle(n, 90, .0018, .0065, seme, .9, .5, 1.1, .8, lambda q: np.interp(q, [0, .05, .2, .7, 1], [0, 1, .7, .15, 0])) * .55; colpo(nome, satura(_norm(X), 1.35), -14, .001, .14)
def ape(): # the little van with three wheels: a two-stroke engine no bigger than a coffee pot
    sec = 1.5; k = 60; n = N_(sec); g = rng(111); X = np.zeros((2, n))
    for i in range(k): _put(X, (i + g.uniform(-.05, .05)) * sec / k, modi([148, 296, 612, 1120, 1980, 2900], [.045, .038, .026, .016, .010, .007], [.8, 1, .9, .7, .42, .2], .07, 112 + i, .8), g.uniform(-.2, .2), (1. if i % 2 else .66) * g.uniform(.8, 1.1))
    X += grani(n, 60, (.004, .011), 1600, 4200, 113, .5, 1.3) * .22; X += np.array([rumore(n, [(200, -6), (700, 0), (1800, -8), (5000, -26)], 114 + c) for c in (0, 1)]) * .05; giro('ape', satura(_norm(X, 99.8), 1.3), -20)
def trombetta(): # and its horn, that wants to be a big horn
    sec = .62; n = N_(sec); X = np.zeros((2, n))
    for q, d in ((0, .15), (.215, .26)):
        m = N_(d); s = np.arange(m) / SR; f = np.interp(s, [0, .03, d], [404, 430, 424]); y = sum(np.sin(h * fase(f) + h) * (1 / (1 + ((h * 428 - 1250) / 620) ** 2) + .7 / (1 + ((h * 428 - 2700) / 700) ** 2) + .10) for h in range(1, 13)) * np.minimum(1, s / .012) * np.clip((d - s) / .035, 0, 1); _put(X, q, y, .1)
    colpo('trombetta', satura(coda(X[0], .4, .6, .010, .2, 12)[:, :n] * 1., 1.2), -17, .002, .08)
def venditori(): # the sellers of the market are cockatiels: each one has her own cry
    F = [(1500, 800, 1), (2900, 1000, .75), (5200, 1600, .28)]
    for nome, P, A, seme in (('venditore1', [(0, 760), (.10, 1060), (.17, 1030), (.20, 860), (.33, 880), (.37, 1120), (.62, 980), (.70, 760)], [(0, 0), (.02, .9), (.15, .8), (.185, .05), (.215, .8), (.34, .7), (.36, .1), (.39, 1), (.60, .8), (.70, 0)], 121),
                             ('venditore2', [(0, 980), (.16, 1180), (.20, 1060), (.24, 1040), (.50, 1420), (.64, 1180)], [(0, 0), (.02, .85), (.17, .75), (.205, .04), (.25, .9), (.52, 1), (.64, 0)], 122),
                             ('venditore3', [(0, 640), (.12, 820), (.15, 800), (.18, 820), (.30, 1040), (.34, 1020), (.37, 1060), (.60, 820), (.74, 620)], [(0, 0), (.02, .9), (.12, .8), (.145, .05), (.19, .9), (.30, .8), (.33, .06), (.38, 1), (.58, .75), (.74, 0)], 123)):
        sec = P[-1][0]; n = N_(sec); t = np.arange(n) / SR; f = np.interp(t, *zip(*P)); k = N_(.014) | 1; h = np.hanning(k); f = np.convolve(np.pad(f, k // 2, 'edge'), h / h.sum(), 'valid')[:n]
        colpo(nome, stanza(voce(f * (1 + .008 * np.sin(2 * PI * 6 * t)), sec, F, 9, .75, .8, inv(t, A), .05, seme), .8, .28), -18, .002, .25)
def nonna(): # Nonna Calopsita from the door of her kitchen: three notes, the last one is an invitation
    P = [(0, 1020), (.14, 1290), (.20, 1250), (.24, 1260), (.44, 980), (.50, 960), (.54, 980), (.78, 1330), (1.02, 1260)]; A = [(0, 0), (.03, .85), (.17, .75), (.215, .03), (.26, .9), (.44, .75), (.50, .04), (.57, .9), (.82, 1), (1.02, 0)]; sec = P[-1][0]; n = N_(sec); t = np.arange(n) / SR; f = np.interp(t, *zip(*P)); k = N_(.02) | 1; h = np.hanning(k); f = np.convolve(np.pad(f, k // 2, 'edge'), h / h.sum(), 'valid')[:n]
    colpo('nonna', stanza(voce(f * (1 + .020 * np.sin(2 * PI * 6.4 * t) * inv(t, [(0, .2), (.3, 1), (sec, 1)])), sec, [(1250, 700, 1), (2500, 900, .6), (4300, 1400, .22)], 9, .85, .5, inv(t, A), .05, 131), .7, .24), -15, .003, .25)
def mestolo(): # the ladle on the rim of the pot, twice, and the sauce that drops back
    sec = 1.15; n = N_(sec); X = np.zeros((2, n))
    for q, k, a in ((0, 1, 1), (.17, 1.035, .8)): _put(X, q, modi([318 * k, 541 * k, 872 * k, 1305 * k, 1930 * k, 2780 * k], [.62, .55, .42, .28, .17, .10], [.7, 1, .8, .5, .3, .15], .9, int(140 + q * 50), .35), -.15 + q, a * .8)
    X += bolle(n, 26, .005, .014, 143, .9, .5, 1.2, .5, lambda q: np.interp(q, [0, .25, .35, .5, 1], [0, 0, 1, .3, 0])) * .8; colpo('mestolo', satura(coda(X[0], .5, .6, .008, .2, 14)[:, :n] * .7 + X * .4, 1.2), -15, .0008, .3)
def sugo(): # the sauce is ready: it boils over, the lid dances
    sec = 1.9; n = N_(sec); t = np.arange(n) / SR; X = bolle(n, 105, .0035, .0125, 151, .9, .55, 1.2, .8, lambda q: np.interp(q, [0, .25, .6, .85, 1], [.15, .8, 1, .4, 0])) * .9
    X += np.array([rumore(n, [(500, -16), (1600, -3), (3600, 0), (7000, -6)], 152 + c) * inv(t, [(0, 0), (.5, .15), (.95, .8), (1.3, .5), (sec, 0)]) for c in (0, 1)]) * .10; g = rng(154); q = .30
    while q < 1.5: k = g.uniform(.97, 1.03); _put(X, q, modi([690 * k, 1180 * k, 1890 * k, 2960 * k], [.10, .085, .060, .035], [1, .8, .5, .25], .16, int(q * 300), .5), g.uniform(-.3, .3), .42 * math.sin(PI * min(1, q / 1.5)) * g.uniform(.5, 1)); q += g.uniform(.05, .13)
    colpo('sugo', satura(_norm(X), 1.25), -16, .004, .3)
def mandolino(): # one note of a mandolin, G above middle C: two strings nearly equal, a small round box of wood
    sec = 1.5; n = N_(sec); f = 391.995; X = np.zeros((2, n)); g = rng(161)
    for c, (df, a) in enumerate(((1.0, 1), (1.0032, .9))):
        L = SR / (f * df); N = int(L - .5); w = L - .5 - N; x = np.zeros(n); b = filtro(g.uniform(-1, 1, N + 2), 'low', 6500, 1); b -= np.interp(np.arange(N + 2), [0, N + 1], [b[0], b[-1]]); r = .9968
        k = np.concatenate([b, np.zeros(n)]); y = np.zeros(n); buf = list(b[:N + 1]); # Karplus and Strong: a handful of noise that goes round the string and loses its edges
        for i in range(n): v = buf[i % (N + 1)]; u = buf[(i + 1) % (N + 1)]; y[i] = v; buf[i % (N + 1)] = r * ((1 - .42 - .16 * w) * v + (.42 + .16 * w) * u)
        x = y; _put(X, .0022 * c, x / (np.abs(x).max() + 1e-9), -.25 + .5 * c, a)
    corpo = modi([212, 297, 468, 655, 1120], [.055, .050, .040, .030, .018], [.5, 1, .8, .5, .35], .09, 162, 1.); X = np.array([X[c] * .55 + sg.fftconvolve(X[c], corpo)[:n] * .060 for c in (0, 1)]); t = np.arange(n) / SR
    colpo('mandolino', satura(_norm(X, 99.9) * inv(t, [(0, 1), (.9, .75), (sec, 0)]), 1.1), -15, .0006, .45)
def grattugia(): # cheese on the grater, three times
    sec = 1.15; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); g = rng(171)
    for j, (q, d) in enumerate(((.0, .26), (.36, .24), (.70, .30))):
        k = int(d * 105)
        for i in range(k): u = i / k; _put(X, q + d * u + g.uniform(-.001, .001), modi([980, 1830, 3050, 4700], [.018, .014, .010, .006], [.7, 1, .7, .35], .03, 172 + i, .9), .25 - .5 * u, math.sin(PI * (u * .92 + .06)) * g.uniform(.6, 1.1) * .7)
        X += np.array([rumore(n, [(600, -14), (1800, -2), (3600, 0), (7500, -8)], 175 + c + 3 * j) * np.clip(np.sin(PI * (t - q) / d), 0, 1) * ((t > q) & (t < q + d)) for c in (0, 1)]) * .26
    colpo('grattugia', satura(_norm(X), 1.1), -19, .002, .12)
def macinapepe(): # and the pepper mill, a few turns
    sec = 1.35; n = N_(sec); X = np.zeros((2, n)); g = rng(181)
    for i in range(11): q = .02 + i * .112 + g.uniform(-.01, .01); _put(X, q, modi([430, 760, 1240, 2100], [.045, .036, .024, .014], [.9, 1, .6, .3], .07, 182 + i, .6), .12 * (-1) ** i, .75); [_put(X, q + g.uniform(.01, .09), modi([g.uniform(1500, 2600), g.uniform(3000, 4600)], [.008, .005], [1, .6], .016, 190 + i * 5 + j, 1.), g.uniform(-.5, .5), g.uniform(.2, .6)) for j in range(4)]
    colpo('macinapepe', satura(_norm(X), 1.15), -20, .001, .1)
TUTTI = [raviolo, fettuccine, gnocco, matterello, sfoglia, gonfia, penne, fusillo, rigatone, pomodoro, ape, trombetta, venditori, nonna, mestolo, sugo, mandolino, grattugia, macinapepe]
