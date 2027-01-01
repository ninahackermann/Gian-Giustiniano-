# The great fig tree on the island of the Gran Tour (game/giro.js): the cockatiels that leave it all together, their passage under the arches, and the crown that rustles over whoever goes in.
from base import *
from animali import voce
def _put(X, t, y, p=0., g=1.): l, r = pan(p); i = t * SR; somma(X[0], i, y * g * l); somma(X[1], i, y * g * r)
def _giusto(X, k): return satura(X / np.percentile(np.abs(X), 99.6) * .80, k)
def _ala(r, grave): # one stroke of a wing as big as a hand: a soft puff, with the edge of the feathers in it
    n = N_(.075 + .03 * r.random()); t = np.arange(n) / n; return banda(n, 260 * grave, 1500 * grave, int(r.integers(1e6)), .3) * np.sin(np.pi * np.clip(t, 0, 1)) ** 2.4 + .30 * banda(n, 2600, 6800, int(r.integers(1e6)), .2) * np.sin(np.pi * np.clip(t * 1.5, 0, 1)) ** 2
def _ali(X, r, quante, t0, t1, forza, largo=.9): # many of them, every one with its own rhythm
    for i in range(quante):
        a = t0 + .42 * r.random() ** 1.4; v = 9.5 + 3.5 * r.random(); p0 = largo * (2 * r.random() - 1); gr = .8 + .5 * r.random(); g = (1.9 if i < 5 else .55) * (.7 + .3 * r.random()); t = a
        while t < t1: k = float(forza(t)); k > .02 and _put(X, t, _ala(r, gr), np.clip(p0 * (1 + .3 * (t - a)), -1, 1), g * k); t += (1 + .10 * r.normal()) / v
def _pio(r, X, t, p, g, f0=2300): # a short call, surprised
    d = .09 + .07 * r.random(); m = N_(d); q = np.arange(m) / m; f = f0 * (1 + .18 * r.normal()) * (1 + .16 * np.sin(np.pi * q) - .10 * q); y = norma(voce(f, d, [(2400, 1100, 1.), (4300, 1500, .5)], 6, 1.4, .25, np.sin(np.pi * q) ** .7, .06, int(r.integers(1e6)))); _put(X, t, y, p, g)
def albero_volo(): # from nothing to forty pairs of wings in a fifth of a second; the twigs that spring back, a few calls; they come down towards the road
    sec = 2.4; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); r = rng(81); _ali(X, r, 26, .0, 2.1, lambda q: np.interp(q, [0, .10, .32, .9, 1.6, 2.1], [0, .5, 1, .62, .26, 0]))
    X += np.array([rumore(n, [(300, -18), (900, -6), (2400, 0), (5200, -2), (10000, -12)], 83 + c) * np.clip(1 + .55 * lento(n, 26, 85 + c), 0, 2.6) for c in (0, 1)]) * inv(t, [(0, 0), (.05, .9), (.18, 1), (.55, .30), (1.3, .06), (sec, 0)]) * .55 * X.std() / .5
    for q, p, g in ((.07, -.5, .5), (.19, .45, .42), (.34, -.1, .34), (.52, .7, .30), (.83, -.65, .22)): _pio(r, X, q, p, g * X.std() * 7)
    X += np.array([rumore(n, [(90, -8), (200, 0), (420, -3), (1100, -16)], 91 + c) for c in (0, 1)]) * inv(t, [(0, 0), (.16, 1), (.6, .5), (1.5, .1), (sec, 0)]) * X.std() * .55
    colpo('albero_volo', _giusto(X, 1.15), -15, .004, .35)
def albero_passa(): # the flock goes by, low under the arches and then up into the light: the air it pushes, the wings closed for a moment, then open all together
    sec = 2.2; n = N_(sec); t = np.arange(n) / SR; r = rng(93); X = np.zeros((2, n)); _ali(X, r, 20, .30, 2.0, lambda q: np.interp(q, [0, .35, .62, 1.1, 2.0], [0, .2, 1, .55, 0]), .7); s = X.std()
    for c in (0, 1): f = 520 * np.exp(np.interp(t, [0, .42, .75, 1.4, sec], np.log([.55, 1.5, 1.7, .9, .6]))) * (1 + .05 * c); X[c] += filtro(rumore(n, [(100, -12), (300, -2), (900, 0), (2600, -5), (7000, -16)], 95 + c), 'low', 5200, 1) * inv(t, [(0, 0), (.30, .55), (.55, 1), (.95, .52), (1.7, .10), (sec, 0)]) * np.clip(1 + .30 * lento(n, 16, 97 + c), .2, 2) * s * 1.5
    for q, p, g in ((.62, .3, .5), (.80, -.4, .42), (1.05, .1, .30), (1.36, .5, .18)): _pio(r, X, q, p, g * s * 7, 2500)
    colpo('albero_passa', _giusto(X, 1.1), -15, .01, .5)
def albero_foglie(): # under the crown: a sea of leaves that the wind turns over, slow, and it closes behind
    sec = 3.6; n = N_(sec); t = np.arange(n) / SR; g = [np.clip(.62 + .42 * lento(n, 1.5, 101 + c) + .22 * lento(n, 7, 103 + c), .08, 1.9) for c in (0, 1)]; X = np.array([rumore(n, [(250, -20), (800, -8), (2100, -1), (4200, 0), (8000, -5), (13000, -16)], 105 + c) * g[c] for c in (0, 1)])
    X += grani(n, 240, (.008, .026), 1900, 6200, 107, .9, 1.3, lambda q: np.interp(q, [0, .25, .5, .8, 1], [.1, .9, 1, .6, .1])) * X.std() * 1.1; X *= inv(t, [(0, 0), (.55, .8), (1.3, 1), (2.3, .72), (sec, 0)])
    colpo('albero_foglie', _giusto(X, 1.0), -19, .05, .9)
TUTTI = [albero_volo, albero_passa, albero_foglie]
