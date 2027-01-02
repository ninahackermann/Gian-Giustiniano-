# «Uova al nido» (game/fionda.js): the rubber of the sling that is stretched and lets go, the egg that lands in the straw, on the rim or among the leaves, the shell that cracks and opens, the gold that comes into the eggs, the bell that closes the minute.
from base import *
from fuga import _put, _corpo
def elastico_tira(): # thick rubber that stretches against the wood: small slips, one after the other, and the note of the band that goes up
    sec = .34; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); g = rng(601); q = .0
    while q < .27: f = 430 * (1 + 1.5 * q / .3) * g.uniform(.95, 1.06); m = N_(.030); s = np.arange(m) / SR; y = np.sin(fase(f * (1 + .25 * np.exp(-s * 150)) * np.ones(m))) * np.exp(-s * 130) + .5 * np.sin(2.7 * fase(f * np.ones(m))) * np.exp(-s * 210); _put(X, q, y, g.uniform(-.25, .25), .5 + 1.2 * q); q += g.uniform(.012, .022) * (1 - 1.1 * q)
    p = fase(np.interp(t, [0, .30, sec], [330, 520, 540])); X += due((np.sin(p) + .5 * np.sin(2 * p + .5) + .28 * np.sin(3 * p)) * inv(t, [(0, 0), (.05, .30), (.24, .55), (.30, .2), (sec, 0)])) * .42
    X += np.array([rumore(n, [(300, -24), (900, -4), (1800, 0), (3600, -10), (8000, -30)], 603 + c) for c in (0, 1)]) * inv(t, [(0, 0), (.04, .5), (.25, .7), (sec, 0)]) * .10; colpo('elastico_tira', satura(X / np.abs(X).max() * .8, 1.2), -19, .002, .05)
def fionda_via(): # the band lets go: the slap of the rubber, its note that trembles and dies, the egg that takes the air with it
    sec = .95; n = N_(sec); t = np.arange(n) / SR; m = np.exp(-t * 7.5); p = fase(196 * (1 + .42 * np.exp(-t * 26)) * (1 + .030 * m * np.sin(2 * PI * 21 * t))); a = inv(t, [(0, 0), (.0022, 1), (.05, .72), (.18, .34), (.42, .08), (.7, 0), (sec, 0)])
    x = sum(np.sin(k * p + k * .7) * w * np.exp(-t * (k - 1) * 3.2) for k, w in ((1, .8), (2, 1), (3, .72), (4, .42), (5, .30), (7, .16), (9, .08))) * a * .50; x += modi([412, 760, 1290, 2140], [.085, .06, .04, .022], [1, .8, .5, .3], sec, 611, .7)[:n] * .62; X = due(x)
    V = np.array([scivola(rng(612 + c).normal(size=n), np.interp(t, [0, .05, .22, .50, sec], [500, 900, 2300, 1500, 800]), 1.3) for c in (0, 1)]) * inv(t, [(0, 0), (.02, .55), (.12, 1), (.28, .52), (.6, .10), (sec, 0)]); X += V / V.std() * .15
    colpo('fionda_via', satura(X / np.percentile(np.abs(X), 99.7) * .85, 1.25), -14, .0008, .25)
def paglia(): # an egg as big as a football falls into dry straw: a soft blow, the stalks that bend and crack, one that springs back
    sec = .70; n = N_(sec); t = np.arange(n) / SR; X = due(_corpo(t, [(0, 380), (.016, 262), (.08, 196), (sec, 170)], [(0, 0), (.003, 1), (.045, .60), (.13, .14), (.24, 0), (sec, 0)], .5, .25)) * .95
    X += np.array([rumore(n, [(350, -18), (900, -4), (2100, 0), (4300, -5), (9000, -20)], 621 + c) * np.clip(1 + .7 * lento(n, 55, 623 + c), .05, 2.4) for c in (0, 1)]) * inv(t, [(0, 0), (.005, 1), (.05, .62), (.16, .26), (.36, .07), (sec, 0)]) * .55
    G = grani(n, 620, (.0012, .006), 900, 5200, 625, .9, 1.6, lambda q: np.interp(q, [0, .03, .15, .45, .8, 1], [.3, 1, .6, .25, .06, 0])); X += G / (G.std() + 1e-9) * .12; g = rng(626)
    for q in (.05, .085, .15, .23, .31): _put(X, q + g.uniform(-.008, .008), modi([g.uniform(950, 1500), g.uniform(2100, 3100), 4300], [.022, .014, .008], [1, .6, .3], .05, int(q * 1e4), .6), g.uniform(-.6, .6), .34 * (1 - 1.9 * q))
    colpo('paglia', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.3), -15, .0006, .15)
def orlo(): # shell against a twig: it knocks, rings a little, and jumps off
    sec = .36; n = N_(sec); x = modi([905, 1385, 2240, 3560, 5200], [.085, .060, .042, .024, .014], [1, .75, .5, .28, .14], sec, 631, .5) + modi([318, 540, 830], [.055, .040, .028], [.95, .7, .45], sec, 632, .7); X = due(x[:n]); y = modi([980, 1490, 2400], [.05, .035, .02], [1, .6, .35], .12, 633, .4); _put(X, .088, y, .2, .36); _put(X, .150, y, -.1, .16)
    G = grani(n, 260, (.002, .007), 1400, 5200, 634, .8, 1.5, lambda q: max(0, 1 - q * 1.5)); X += G / (G.std() + 1e-9) * .05; colpo('orlo', satura(X / np.abs(X).max() * .8, 1.2), -17, .0004, .08)
def foglie(): # an egg goes through the blossom: leaves that whip one another, petals that come loose
    sec = .95; n = N_(sec); t = np.arange(n) / SR; X = np.array([rumore(n, [(250, -26), (700, -9), (1600, -1), (3200, 0), (6000, -7), (11000, -24)], 641 + c) * np.clip(1 + .8 * lento(n, 26, 643 + c), .03, 2.6) for c in (0, 1)]) * inv(t, [(0, 0), (.02, .75), (.07, 1), (.22, .48), (.45, .20), (.75, .05), (sec, 0)]) * .8
    G = grani(n, 900, (.002, .012), 900, 6500, 645, .95, 1.4, lambda q: np.interp(q, [0, .04, .2, .5, .85, 1], [.3, 1, .7, .34, .08, 0])); X += G / (G.std() + 1e-9) * .16; X += due(_corpo(t, [(0, 300), (.03, 210), (sec, 170)], [(0, 0), (.01, .5), (.06, .2), (.14, 0), (sec, 0)], .5, .25)) * .5; colpo('foglie', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.2), -17, .002, .25)
def guscio_crepa(): # somebody knocks from inside, and the crack runs round the shell
    sec = .42; n = N_(sec); X = np.zeros((2, n)); g = rng(651)
    for q, a in ((0, .75), (.085, .9), (.155, 1)): _put(X, q, modi([720, 1180, 1960, 3100], [.045, .034, .022, .012], [1, .7, .45, .25], .10, int(652 + q * 100), .6), g.uniform(-.2, .2), a)
    for i in range(17): q = .165 + .20 * (i / 17) ** .8; f = g.uniform(1900, 4600); _put(X, q + g.uniform(0, .006), modi([f, f * 1.63, f * 2.4], [.011, .007, .004], [1, .55, .3], .03, 660 + i, .8), g.uniform(-.7, .7), g.uniform(.25, .62))
    colpo('guscio_crepa', satura(X / np.abs(X).max() * .8, 1.25), -17, .0004, .05)
def guscio_apre(): # the shell flies in two: a dry pop, a small bell of joy inside it, the pieces that fall in the straw
    sec = 1.15; n = N_(sec); t = np.arange(n) / SR; X = due(_corpo(t, [(0, 300), (.03, 470), (.075, 690), (sec, 700)], [(0, 0), (.004, .9), (.04, 1), (.085, .35), (.13, 0), (sec, 0)], .5, .22)) * .85; _put(X, 0, modi([860, 1420, 2350, 3900], [.050, .036, .022, .012], [1, .75, .5, .3], .14, 671, .8), 0, .9)
    for k, (q, f) in enumerate(((.045, 1046.5), (.105, 1318.5), (.165, 1568.0), (.235, 2093.0))): _put(X, q, modi([f, f * 2.76, f * 5.4], [.62, .30, .14], [1, .26, .10], .8, 672 + k, .05), (-.4, .3, -.15, .45)[k], .34)
    g = rng(677)
    for i in range(9): q = .22 + .42 * g.random(); f = g.uniform(1500, 3600); _put(X, q, modi([f, f * 1.7], [.018, .010], [1, .5], .04, 680 + i, .7), g.uniform(-.8, .8), .20)
    X = X + coda(X.mean(0), .7, .6, .014, .22, 67)[:, :n] * .25; colpo('guscio_apre', satura(X / np.abs(X).max() * .82, 1.2), -15, .0006, .35)
def oro(): # the eggs turn to gold: a warm chord that opens, and a shower of sparks that climbs
    sec = 1.7; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); g = rng(691); A = inv(t, [(0, 0), (.10, .55), (.32, 1), (.75, .62), (1.25, .16), (sec, 0)])
    for k, f in enumerate((392.0, 493.88, 587.33, 783.99)): p = 2 * PI * f * t * (1 + .0008 * (k - 1.5)); _put(X, 0, (np.sin(p) + .45 * np.sin(2 * p + k) + .18 * np.sin(3 * p)) * A * (1 + .08 * np.sin(2 * PI * 5.2 * t + k)), (-.5, .35, -.2, .5)[k], .20)
    for i in range(26): q = i / 25; f = 783.99 * 2 ** ((0, 4, 7, 12, 16, 19, 24)[int(q * 6.99)] / 12) * (1 + .002 * g.normal()); _put(X, .05 + .78 * q + g.uniform(-.012, .012), modi([f, f * 2.76, f * 5.1], [.50, .24, .12], [1, .28, .12], .6, 692 + i, .05), g.uniform(-.8, .8), .10 + .10 * q)
    X = X + coda(X.mean(0), 1.2, .55, .02, .3, 69)[:, :n] * .35; colpo('oro', satura(X / np.abs(X).max() * .82, 1.15), -15, .004, .5)
def tempo_scade(): # the minute is over: the bell in the farmyard, three strokes that run one into the other
    sec = 1.9; n = N_(sec); X = np.zeros((2, n)); f = 587.33; F = [.5, 1, 1.2, 1.5, 2.0, 2.66, 3.0, 4.1, 5.4]; A = [.34, 1, .55, .22, .72, .34, .22, .14, .07]; D = [1.5, 1.35, 1.1, .8, .8, .5, .4, .24, .14]
    for k, (q, a) in enumerate(((0, 1), (.20, .82), (.40, .95))): y = modi([f * r for r in F], D, A, sec - q, 701 + k, .4); _put(X, q, y, (-.15, .2, 0)[k], a)
    X = X + coda(X.mean(0), 1.4, .6, .02, .3, 70)[:, :n] * .32; colpo('tempo_scade', satura(X / np.abs(X).max() * .82, 1.15), -15, .0006, .6)
TUTTI = [elastico_tira, fionda_via, paglia, orlo, foglie, guscio_crepa, guscio_apre, oro, tempo_scade]
