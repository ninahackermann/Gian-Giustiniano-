# «Fuga sul ghiaccio» (game/fuga.js): the old steamer that breaks the pack, its horn that comes back from the icebergs, the slabs that knock, crack and go under, the deck of wood, the breath of the whale.
from base import *
def _put(X, t, y, p=0., g=1.): l, r = pan(p); i = t * SR; somma(X[0], i, y * g * l); somma(X[1], i, y * g * r)
def _corpo(t, F, E, k2=.45, k3=.2): x, y = zip(*F); p = fase(np.interp(t, x, y)); return (np.sin(p) + k2 * np.sin(2 * p) + k3 * np.sin(3 * p)) * inv(t, E)
def _fessura(f1, volte, sec, tau): # a crack heard through the ice: the high tones arrive first
    n = N_(sec); t = np.arange(n) / SR; p = fase(np.minimum(f1 * (1 + (volte - 1) * (1 + t / tau) ** -1.7), 9000)); return (np.sin(p) + .38 * np.sin(2 * p) * np.exp(-t * 7)) * np.minimum(1, t / .0012) * np.exp(-t * 4.4 / sec) * np.clip((sec - t) / .04, 0, 1)
def corno_nave(): # four pipes blown with steam (G, in tune with the music): it takes its breath, it speaks, and the ice walls answer twice
    sec = 4.2; n = N_(sec); t = np.arange(n) / SR; g = rng(301); a = inv(t, [(0, 0), (.05, .16), (.16, .75), (.34, 1), (1.45, .94), (1.68, .30), (1.86, 0), (sec, 0)]); x = np.zeros(n)
    for f, k, d in ((98., 1.0, .00), (146.83, .85, .02), (196., .80, .035), (246.94, .50, .06)):
        q = fase(f * np.interp(t, [0, .10 + d, .30 + d, 1.45, 1.86, sec], [.90, .955, 1, 1, .955, .955]) * (1 + .0016 * lento(n, 9, int(f)))); b = np.clip(a * 1.15 - d * 2.5 * (t < .5), 0, 1)
        for h in range(1, 15): z = f * h; x += np.sin(h * q + h * h * .6) * k * h ** -.62 * (.30 + np.exp(-((z - 420) / 260) ** 2) + .55 * np.exp(-((z - 980) / 420) ** 2)) * b ** (1 + .12 * h)
    x /= np.abs(x).max(); x = np.tanh(x * 1.5) / 1.1; r = scivola(g.normal(size=n), np.interp(t, [0, .2, 1.5, 1.9, sec], [900, 2300, 2300, 1200, 1200]), .8); x += r / (np.abs(r).max() + 1e-9) * (a * .13 + .10 * inv(t, [(0, 0), (.02, 1), (.12, .6), (.25, 0), (1.6, 0), (1.72, .8), (2.0, 0), (sec, 0)]))
    X = coda(x, 2.2, .7, .03, .30, 31)[:, :n]
    for dt, gg, p, lp in ((.62, .26, -.75, 1500), (1.13, .15, .8, 1000)): y = filtro(x, 'low', lp, 1); m = n - N_(dt); _put(X, dt, y[:m] * np.clip((m - np.arange(m)) / N_(.1), 0, 1), p, gg)
    colpo('corno_nave', satura(X / np.percentile(np.abs(X), 99.7) * .8, 1.25), -14, .004, .5)
def motore_nave(): # the engine: two pistons, a sigh of steam on every stroke, and the screw that churns the water behind (four strokes, then again)
    sec = 2.4; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); g = rng(311)
    for k in range(4):
        q = k * sec / 4; m = N_(.50); s = np.arange(m) / SR; w = [1, .82, .95, .78][k]; _put(X, q, _corpo(s, [(0, 205), (.03, 142), (.16, 104), (.5, 100)], [(0, 0), (.010, 1), (.11, .62), (.34, 0), (.5, 0)], .6, .42) * w, [-.25, .25][k % 2], .85)
        y = scivola(g.normal(size=m), np.interp(s, [0, .06, .5], [700, 1350, 620]), .8) * inv(s, [(0, 0), (.03, 1), (.12, .5), (.42, 0), (.5, 0)]); _put(X, q + .17, y / np.abs(y).max() * w, [.3, -.3][k % 2], .26); _put(X, q + .30, _corpo(s, [(0, 330), (.05, 250), (.5, 240)], [(0, 0), (.006, .8), (.09, 0), (.5, 0)], .3, .1), 0, .16)
    X += np.array([rumore(n, [(120, -16), (320, -3), (700, 0), (1500, -6), (4000, -20), (9000, -38)], 312 + c) * np.clip(1 + .42 * np.sin(2 * PI * t * 20 / sec + c * .8) + .35 * lento(n, 6, 314 + c), .1, 2.2) for c in (0, 1)]) * .16; X += bolle(n, 70, .0025, .010, 316, .9, .3, 1.3, .9) * .22
    giro('motore_nave', satura(X / np.percentile(np.abs(X), 99.5) * .8, 1.2), -19)
def campana_nave(): # two quick strokes on a brass bell, the way sailors do
    sec = 2.3; n = N_(sec); X = np.zeros((2, n)); f = 783.99; F = [.5, 1, 1.26, 1.5, 2.0, 2.52, 3.01, 4.1, 5.4]; A = [.34, .80, .42, .26, 1, .30, .36, .20, .10]; D = [1.9, 1.35, 1.0, .80, .95, .50, .42, .26, .15]
    for q, w, p in ((0, .82, -.12), (.23, 1, .12)): y = modi([f * r for r in F], D, A, sec - q, 321, .35)[:n - N_(q)] + modi([f * r * 1.0028 for r in F[:5]], D[:5], [a * .5 for a in A[:5]], sec - q, 322)[:n - N_(q)]; _put(X, q, y, p, w)
    X = X + coda(X.mean(0), 1.5, .6, .02, .25, 32)[:, :n] * .35; colpo('campana_nave', satura(X / np.abs(X).max() * .8, 1.1), -17, .0006, .5)
def lastra_tocco(): # four wheels on a slab that floats: the knock, the hollow under it, the crunch of the snow, one lap of water round the rim
    sec = .95; n = N_(sec); t = np.arange(n) / SR; X = due(_corpo(t, [(0, 262), (.03, 176), (.14, 124), (.30, 138), (sec, 150)], [(0, 0), (.003, 1), (.07, .72), (.20, .10), (.34, .20), (.52, 0), (sec, 0)], .55, .32))
    X += due(modi([612, 1015, 1590, 2410], [.13, .09, .06, .04], [1, .55, .36, .2], sec, 331, .5)[:n]) * .42; X += grani(n, 1500, (.002, .009), 600, 4200, 332, .6, 1.3, lambda q: np.interp(q, [0, .02, .10, .22, 1], [.5, 1, .5, 0, 0])) * .85
    X += np.array([rumore(n, [(250, -12), (650, 0), (1500, -2), (3200, -11), (7000, -28)], 333 + c) for c in (0, 1)]) * inv(t, [(0, 0), (.16, 0), (.27, .30), (.45, .10), (.75, 0), (sec, 0)]) * np.clip(1 + .5 * lento(n, 13, 335), .1, 2.2) * .5
    B = bolle(n, 190, .0022, .010, 336, 1.1, .3, 1.3, .8, lambda k: math.exp(-((k - .36) / .15) ** 2)); X += B / (B.std() + 1e-9) * .07; colpo('lastra_tocco', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.4), -15, .0008, .25)
def lastra_rotta(): # it gives way: one blow, the cracks that run through it, the pieces that roll over, the sea that closes
    sec = 2.3; n = N_(sec); t = np.arange(n) / SR; g = rng(341); X = due(_corpo(t, [(0, 310), (.03, 170), (.20, 98), (.7, 78), (sec, 76)], [(0, 0), (.002, 1), (.11, .75), (.34, .22), (.7, 0), (sec, 0)], .55, .32)) * .95
    X += grani(n, 1700, (.0008, .006), 900, 7500, 342, .8, 1.1, lambda q: np.interp(q, [0, .012, .06, .16, .4, 1], [1, 1, .6, .26, .05, 0])) * .62
    for k, q in enumerate((0, .022, .05, .085, .13, .19, .27, .37)): _put(X, q, _fessura(g.uniform(260, 620), g.uniform(7, 14), g.uniform(.25, .55), g.uniform(.006, .016)), (-1) ** k * min(.9, .15 + .12 * k), .62 * .87 ** k)
    X += np.array([rumore(n, [(180, -10), (480, 0), (1300, -1), (3200, -9), (8000, -24)], 343 + c) * np.clip(1 + .45 * lento(n, 12, 345 + c), .15, 2.1) for c in (0, 1)]) * inv(t, [(0, 0), (.12, .05), (.36, .62), (.62, .40), (1.1, .14), (1.8, .02), (sec, 0)]) * .62
    _put(X, .34, _corpo(np.arange(N_(.7)) / SR, [(0, 190), (.10, 116), (.24, 104), (.42, 178), (.7, 190)], [(0, 0), (.02, .8), (.18, .45), (.30, .75), (.5, 0), (.7, 0)], .4, .15), .1, .55)
    B = bolle(n, 420, .0016, .012, 347, 1.1, .3, 1.3, .9, lambda k: math.exp(-((k - .34) / .20) ** 2)); X += B / (B.std() + 1e-9) * .11; X = X + coda(X.mean(0), 1.1, .5, .02, .25, 33)[:, :n] * .28; colpo('lastra_rotta', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.4), -13, .0008, .5)
def ponte_legno(): # two axles on the planks of the deck, and the tyres that roll on them
    sec = 1.0; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); g = rng(351)
    for q, w, p in ((0, 1, -.15), (.085, .8, .15), (.27, .28, .1)): _put(X, q, modi([168, 322, 486, 742, 1130, 1710], [.20, .16, .11, .08, .05, .035], [1, .85, .6, .42, .24, .14], .5, 352 + int(q * 100), .6)[:N_(.5)], p, w)
    for k in range(9): m = N_(.07); s = np.arange(m) / SR; _put(X, .16 + k * .062 + g.uniform(-.004, .004), (np.sin(2 * PI * g.uniform(300, 380) * s) + .4 * np.sin(2 * PI * g.uniform(640, 820) * s)) * np.exp(-s * 75) * np.minimum(1, s / .002), (-1) ** k * .3, .26 * .84 ** k)
    X += np.array([rumore(n, [(140, -8), (330, 0), (800, -3), (2000, -14), (6000, -30)], 353 + c) for c in (0, 1)]) * inv(t, [(0, 0), (.05, .35), (.3, .25), (.8, 0), (sec, 0)]) * .30; X = X + coda(X.mean(0), .6, .7, .012, .25, 34)[:, :n] * .3; colpo('ponte_legno', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.3), -15, .0008, .25)
def balena_sbuffo(): # she surfaces under the kart and breathes out: «PFFFuuuh», warm and deep, then the spray that falls again
    sec = 2.4; n = N_(sec); t = np.arange(n) / SR; g = rng(361); E = inv(t, [(0, 0), (.035, .8), (.12, 1), (.42, .72), (.80, .22), (1.15, .04), (1.5, 0), (sec, 0)]); X = np.zeros((2, n))
    for c in (0, 1): y = scivola(g.normal(size=n), np.interp(t, [0, .07, .25, .7, 1.3, sec], [620, 1250, 980, 560, 380, 380]), .75); w = scivola(g.normal(size=n), np.interp(t, [0, .1, .5, 1.3, sec], [260, 410, 300, 210, 210]), 2.2); X[c] += (y / np.abs(y).max() * .95 + w / np.abs(w).max() * .85) * E * np.clip(1 + .22 * lento(n, 24, 362 + c), .3, 1.8)
    X += due(_corpo(t, [(0, 120), (.10, 175), (.5, 138), (1.2, 104), (sec, 100)], [(0, 0), (.05, .7), (.2, .6), (.7, .2), (1.2, 0), (sec, 0)], .55, .35)) * .42
    G = grani(n, 620, (.002, .011), 800, 5600, 364, .95, 1.5, lambda k: np.interp(k, [0, .12, .36, .62, .9, 1], [0, .1, 1, .6, .05, 0])); X += G / (G.std() + 1e-9) * .070; B = bolle(n, 330, .0012, .008, 365, 1.1, .25, 1.3, .9, lambda k: np.interp(k, [0, .2, .42, .8, 1], [0, .2, 1, .4, 0])); X += B / (B.std() + 1e-9) * .055
    X = X + coda(X.mean(0), 1.5, .6, .025, .25, 35)[:, :n] * .25; colpo('balena_sbuffo', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.25), -13, .004, .5)
TUTTI = [corno_nave, motore_nave, campana_nave, lastra_tocco, lastra_rotta, ponte_legno, balena_sbuffo]
