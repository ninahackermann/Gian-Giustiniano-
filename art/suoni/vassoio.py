# «Il vassoio» (game/vassoio.js): a tray of silver that floats on hot chocolate. What falls on it makes it ring, but with whipped cream under it, so never for long; the chocolate is thick: no hiss, no spray, big slow bubbles.
from base import *
def _put(X, t, y, p=0., g=1.): l, r = pan(p); i = t * SR; somma(X[0], i, y * g * l); somma(X[1], i, y * g * r)
PIATTO = [1, 1.73, 2.33, 3.06, 3.91, 4.11, 5.24, 6.30, 6.71, 9.0, 11.8] # the tones of a round plate that nobody holds
def argento(): # a lump of sugar as big as a car lands on the tray
    sec = 1.9; n = N_(sec); t = np.arange(n) / SR; f = 204.; A = [1, .92, .80, .62, .52, .40, .34, .24, .19, .10, .05]; D = [1.15, 1.0, .92, .74, .62, .55, .42, .33, .27, .18, .12]
    x = modi([f * q for q in PIATTO], D, A, sec, 3, .5) + modi([f * q * 1.0045 for q in PIATTO[:6]], [d * .9 for d in D[:6]], [a * .55 for a in A[:6]], sec, 8)
    b = np.sin(fase(np.interp(t, [0, .03, .16, sec], [165, 120, 66, 60]))) * inv(t, [(0, 0), (.004, 1), (.05, .8), (.22, 0), (sec, 0)]) * 1.5
    X = coda(x[:n], .8, .7, .010, .22, 5)[:, :n] * 1.0; X += b; X += grani(n, 260, (.002, .010), 900, 5200, 4, .6, 1.4, lambda q: np.interp(q, [0, .03, .09, 1], [1, .8, 0, 0])) * .5
    colpo('argento', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.3), -14, .0008, .45)
def tintinno(): # two karts meet on silver: the tray answers with a small clear ring
    sec = .85; n = N_(sec); f = 560.; x = modi([f * q for q in (1, 1.94, 2.73, 3.95, 5.57, 7.7)], [.46, .36, .28, .20, .13, .08], [1, .7, .5, .32, .18, .08], sec, 12, .35) + modi([f * 1.006, f * 1.95], [.40, .30], [.5, .3], sec, 13)
    X = coda(x[:n], .6, .7, .008, .2, 6)[:, :n]; colpo('tintinno', satura(X / np.abs(X).max() * .8, 1.15), -17, .0006, .25)
def pluf_denso(): # a kart goes into the chocolate: it opens, it closes over it, and it gives back a few heavy drops
    sec = 2.0; n = N_(sec); t = np.arange(n) / SR
    f = np.interp(t, [0, .05, .20, .30, .50, .62, sec], [250, 190, 92, 88, 170, 205, 205]); y = (np.sin(fase(f)) + .34 * np.sin(2 * fase(f)) + .12 * np.sin(3 * fase(f))) * inv(t, [(0, 0), (.008, 1), (.16, .85), (.27, .28), (.40, .9), (.52, .55), (.68, 0), (sec, 0)])
    X = np.array([rumore(n, [(90, -14), (220, -2), (480, 0), (950, -4), (1800, -13), (4000, -28), (9000, -45)], 5 + c) * np.clip(1 + .5 * lento(n, 26, 7 + c), .1, 2.4) for c in (0, 1)]) * inv(t, [(0, 0), (.010, 1), (.09, .75), (.30, .30), (.75, .09), (sec, 0)]) * .55
    X += y * .78; g = rng(21)
    for k, q in enumerate((.66, .80, .97, 1.09, 1.31, 1.50)): # drops as big as buckets that fall back one by one
        m = N_(.16); s = np.arange(m) / SR; f0 = g.uniform(170, 330); _put(X, q + g.uniform(-.02, .02), np.sin(fase(f0 * (1 + 1.1 * (s / .16) ** 1.4))) * np.minimum(1, s / .006) * np.exp(-s * 30), g.uniform(-.7, .7), .62 * .86 ** k)
    X += bolle(n, 34, .007, .020, 12, .9, .5, 1.2, .8, lambda q: np.interp(q, [0, .08, .25, .6, 1], [0, .8, 1, .25, 0])) * .5
    colpo('pluf_denso', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.5), -13, .002, .30)
def blup(): # and spits it out again: one big bubble that bursts, two small ones behind it
    sec = 1.0; n = N_(sec); X = np.zeros((2, n))
    for q, f0, f1, d, g, p in ((0, 96, 360, .19, 1, 0), (.20, 190, 560, .11, .5, -.4), (.31, 240, 700, .09, .38, .45), (.47, 300, 820, .07, .2, .1)):
        m = N_(d + .03); s = np.arange(m) / SR; u = np.clip(s / d, 0, 1); f = f0 * (f1 / f0) ** (u ** 1.5); _put(X, q, (np.sin(fase(f)) + .3 * np.sin(2 * fase(f))) * inv(s, [(0, 0), (.012, .55), (d * .8, 1), (d, .8), (d + .025, 0)]), p, g)
    t = np.arange(n) / SR; X += np.array([rumore(n, [(150, -12), (500, 0), (1300, -3), (2800, -14), (7000, -34)], 15 + c) for c in (0, 1)]) * inv(t, [(0, 0), (.17, .05), (.20, .9), (.30, .25), (.6, .05), (sec, 0)]) * .34
    colpo('blup', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.4), -14, .003, .2)
def cricchio(): # the tray leans, and the silver of its handles complains a little
    sec = 1.25; n = N_(sec); g = rng(31); x = np.zeros(n); q = .05
    while q < sec - .12: a = math.sin(PI * q / sec) ** 1.3; k = int(q * SR); x[k] += a * g.uniform(.6, 1.1); q += 1 / (26 + 26 * a) * g.uniform(.8, 1.25)
    r = modi([390, 655, 1010, 1480, 2230, 3050], [.055, .050, .042, .032, .022, .014], [1, .9, .8, .5, .28, .12], .12, 32); x = sg.fftconvolve(x, r)[:n]; X = coda(x, .5, .7, .008, .22, 7)[:, :n]
    colpo('cricchio', satura(X / np.percentile(np.abs(X), 99.8) * .8, 1.1), -20, .004, .20)
def cucchiaino(): # the spoon goes round: the chocolate turns with it, and the silver touches the china now and then (one turn every six seconds, like the one on the screen)
    sec = 6.0; n = N_(sec); t = np.arange(n) / SR; X = np.array([rumore(n, [(120, -12), (300, 0), (620, -1), (1200, -9), (2600, -24), (8000, -44)], 41 + c) * np.clip(1 + .45 * np.cos(2 * PI * t / 3 + c * .9) + .25 * lento(n, 5, 43 + c), .15, 2.2) for c in (0, 1)]) * .18; g = rng(44)
    for q, a in ((.35, .9), (1.30, .5), (1.52, .35), (2.75, 1.), (3.70, .45), (4.62, .8), (4.80, .3), (5.55, .5)):
        f = g.uniform(1180, 1420); _put(X, q, modi([f, f * 1.62, f * 2.71, f * 3.9], [.20, .16, .10, .06], [1, .55, .3, .12], .3, int(q * 100), .25), .7 * math.sin(2 * PI * q / 6), a * .95)
    X += bolle(n, 5, .006, .016, 45, .9, .5, 1.2, .8) * .45; giro('cucchiaino', X, -21)
def sciolto(): # a lump of sugar that melts: it fizzes, it sinks, two notes that go down
    sec = 1.5; n = N_(sec); t = np.arange(n) / SR; X = bolle(n, 210, .0012, .0042, 51, .6, .6, 1, .9, lambda q: np.interp(q, [0, .1, .35, .8, 1], [.2, 1, .7, .15, 0])) * .75
    for q, f0, f1, d, g in ((.02, 784, 740, .5, 1), (.30, 587, 494, .9, 1.05)): m = N_(d); s = np.arange(m) / SR; w = f0 * (f1 / f0) ** (s / d) * (1 + .006 * np.sin(2 * PI * 5.5 * s)); _put(X, q, (np.sin(fase(w)) + .22 * np.sin(2 * fase(w))) * np.minimum(1, s / .02) * np.exp(-s * 4.2) * np.clip((d - s) / .05, 0, 1), 0, .42 * g)
    colpo('sciolto', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.15), -16, .003, .25)
TUTTI = [argento, tintinno, pluf_denso, blup, cricchio, cucchiaino, sciolto]
