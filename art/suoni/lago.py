# «Lago ghiacciato» (game/lago.js): the tyres that slide on the ice, the snowball that bursts, the deep snow under the wheels, the hand bell of the last lap. And the bell of the two towers of the town of black stone (game/terranera.js).
from base import *
from fuga import _put, _corpo
def scia_ghiaccio(): # rubber and ice: a long breath, and inside it the thin song of the ice
    sec = 2.8; n = N_(sec); t = np.arange(n) / SR; g = rng(401); X = np.array([rumore(n, [(250, -24), (600, -11), (1150, -1), (1900, 0), (3200, -6), (6500, -17), (11000, -30)], 402 + c) * np.clip(1 + .30 * lento(n, 7, 404 + c) + .16 * lento(n, 31, 406 + c), .25, 1.9) for c in (0, 1)])
    for k, (f, a) in enumerate(((742, .55), (1118, .62), (1685, .46), (2390, .24))): y = scivola(g.normal(size=n), f * (1 + .022 * lento(n, 2.2, 410 + k)), 14); y = y / (y.std() + 1e-9) * np.clip(.6 + .55 * lento(n, 2.6, 420 + k), 0, 1.8) * a * .60; l, r = pan((-.5, .4, -.15, .6)[k]); X += np.array([y * l, y * r]) * X.std()
    X += grani(n, 300, (.001, .004), 1500, 6000, 430, .9, 1.2) * .22 * X.std() * 4; giro_dentro('scia_ghiaccio', satura(X / np.percentile(np.abs(X), 99.5) * .72, 1.15), -20)
def neve_scoppia(): # a snowball as big as a wheel, that comes down and bursts: a soft blow, the snow that flies apart, the crumbs that fall back
    sec = .95; n = N_(sec); t = np.arange(n) / SR; X = due(_corpo(t, [(0, 330), (.018, 214), (.09, 150), (sec, 128)], [(0, 0), (.0025, 1), (.045, .66), (.15, .10), (.26, 0), (sec, 0)], .5, .28)) * .95
    X += np.array([rumore(n, [(180, -12), (480, 0), (1100, -1), (2400, -7), (5200, -18), (9000, -34)], 441 + c) * np.clip(1 + .55 * lento(n, 34, 443 + c), .15, 2.1) for c in (0, 1)]) * inv(t, [(0, 0), (.0035, 1), (.03, .82), (.10, .30), (.24, .07), (.5, 0), (sec, 0)]) * .95
    G = grani(n, 1500, (.002, .011), 600, 4300, 445, .9, 1.3, lambda q: np.interp(q, [0, .02, .08, .2, .42, .75, 1], [.3, 1, .75, .55, .36, .06, 0])); X += G / (G.std() + 1e-9) * .085; colpo('neve_scoppia', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.35), -14, .0006, .2)
def neve_alta(): # into the deep snow: a long «frrrump» that holds the kart back, and the dry snow that squeaks
    sec = 1.25; n = N_(sec); t = np.arange(n) / SR; g = rng(451); E = inv(t, [(0, 0), (.035, .70), (.15, 1), (.40, .74), (.75, .30), (1.1, .05), (sec, 0)]); X = np.array([rumore(n, [(140, -10), (360, 0), (820, -2), (1900, -10), (4600, -23), (9000, -38)], 452 + c) * np.clip(1 + .62 * lento(n, 19, 454 + c), .1, 2.3) for c in (0, 1)]) * E
    X += due(_corpo(t, [(0, 205), (.06, 150), (.3, 118), (sec, 104)], [(0, 0), (.012, .8), (.10, .55), (.32, .12), (.6, 0), (sec, 0)], .5, .25)) * .55
    G = grani(n, 2100, (.0015, .007), 500, 3400, 456, .8, 1.2, lambda q: np.interp(q, [0, .04, .16, .45, .8, 1], [.2, 1, .9, .5, .12, 0])); X += G / (G.std() + 1e-9) * .10
    for k in range(6): q = .05 + k * .105 + g.uniform(-.02, .02); m = N_(.075); s = np.arange(m) / SR; f = g.uniform(560, 860); _put(X, q, np.sin(fase(f * (1 + 1.1 * s / .075) + 40 * np.sin(2 * PI * 95 * s))) * np.sin(PI * s / .075) ** 1.5, g.uniform(-.5, .5), .15 * .86 ** k)
    colpo('neve_alta', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.35), -15, .002, .3)
def campanella(): # the last lap: a hand bell shaken hard, five strokes
    sec = 1.75; n = N_(sec); X = np.zeros((2, n)); g = rng(461); f = 1174.66; F = [.5, 1, 1.19, 1.5, 2.0, 2.74, 3.02, 4.16, 5.4]; A = [.16, 1, .46, .22, .74, .40, .24, .18, .08]; D = [.95, 1.05, .8, .6, .7, .42, .34, .22, .14]
    for k in range(5): q = k * .158 + (.006 if k % 2 else 0); m = n - N_(q); y = modi([f * r * (1 + g.uniform(-.0012, .0012)) for r in F], D, A, sec - q, 462 + k, .30)[:m]; _put(X, q, y[:m], (-.22, .22)[k % 2], (1, .84, .95, .80, .90)[k])
    X = X + coda(X.mean(0), 1.1, .55, .018, .25, 46)[:, :n] * .30; colpo('campanella', satura(X / np.abs(X).max() * .8, 1.1), -16, .0006, .5)
def campana_nera(): # the bell of the black tower: bronze, warm and a little hoarse; one stroke, and the hills that send it back
    sec = 4.0; n = N_(sec); f = 311.13; F = [.5, 1, 1.2, 1.5, 2.0, 2.52, 3.0, 4.1, 5.3, 6.6]; A = [.42, .80, .62, .26, 1, .34, .36, .24, .13, .07]; D = [3.6, 2.5, 2.1, 1.6, 1.7, .95, .80, .46, .30, .20]
    y = modi([f * r for r in F], D, A, sec, 471, .45)[:n] + modi([f * r * 1.0031 for r in F[:6]], D[:6], [a * .55 for a in A[:6]], sec, 472)[:n]; X = np.zeros((2, n)); _put(X, 0, y, -.06, 1); t = np.arange(n) / SR; X += due(_corpo(t, [(0, 420), (.012, 260), (.06, 180), (sec, 170)], [(0, 0), (.0015, 1), (.03, .4), (.09, 0), (sec, 0)], .4, .2)) * .5 * np.abs(y).max()
    X = X + coda(X.mean(0), 2.6, .7, .05, .35, 47)[:, :n] * .42; colpo('campana_nera', satura(X / np.abs(X).max() * .85, 1.2), -15, .0008, .9)
TUTTI = [scia_ghiaccio, neve_scoppia, neve_alta, campanella, campana_nera]
