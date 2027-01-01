# The phoenix in the volcano of the Gran Tour (game/giro.js): a cockatiel of fire that sleeps in the lake of lava. How it comes out, its call while the wings open, and the mountain that answers when it goes back in.
from base import *
from animali import voce
def _put(X, t, y, p=0., g=1.): l, r = pan(p); i = t * SR; somma(X[0], i, y * g * l); somma(X[1], i, y * g * r)
def _giusto(X, k): return satura(X / np.percentile(np.abs(X), 99.6) * .80, k) # the same room for every sound: the blow stays a blow, what follows stays below it
def _blop(f0, f1, sec, k=9.): n = N_(sec); t = np.arange(n) / SR; return np.sin(fase(np.interp(t, [0, sec * .35, sec], [f0, f1, f1 * 1.12]))) * np.exp(-t * k) * np.minimum(1, t / .006) # a slow bubble that opens in something thick
def fenice_esce(): # the skin of the lava swells and breaks: one great swallow, the roar of the fire that comes up with the wings, then heavy drops that fall back (thick: few, low, no patter of water)
    sec = 2.3; n = N_(sec); t = np.arange(n) / SR; R = rng(71)
    a = inv(t, [(0, 0), (.10, .12), (.18, 1), (.32, .92), (.7, .44), (1.4, .15), (sec, 0)]); X = np.array([rumore(n, [(90, -12), (200, -4), (480, 0), (1000, -2), (2300, -9), (5200, -17), (11000, -30)], 3 + c) * np.clip(1 + .42 * lento(n, 13, 5 + c) + .22 * lento(n, 48, 8 + c), .1, 2.4) for c in (0, 1)]) * a * .55
    f = np.interp(t, [0, .16, .34, .8], [62, 96, 190, 120]); X += np.sin(fase(f)) * inv(t, [(0, 0), (.06, .5), (.20, 1), (.42, .55), (.9, 0), (sec, 0)]) * .62
    for q, f0, f1, d, p, g in ((.13, 150, 285, .42, 0., 1.), (.30, 215, 395, .30, -.45, .60), (.47, 185, 330, .34, .50, .52), (.74, 260, 470, .22, -.2, .36), (1.06, 235, 430, .24, .35, .28), (1.42, 290, 520, .20, -.5, .20)): _put(X, q, _blop(f0, f1, d), p, g)
    X += grani(n, 34, (.018, .070), 260, 1250, 12, .9, 1.4, lambda q: np.interp(q, [0, .18, .34, .62, .85, 1], [0, .2, 1, .75, .2, 0])) * .95
    X += np.array([rumore(n, [(1600, -20), (3600, -4), (6500, 0), (11000, -8)], 31 + c) * np.clip(1 + .5 * lento(n, 30, 33 + c), 0, 2.5) for c in (0, 1)]) * inv(t, [(0, 0), (.15, .1), (.30, 1), (.8, .45), (1.7, .05), (sec, 0)]) * .075
    colpo('fenice_esce', _giusto(X, 1.25), -13, .004, .40)
def fenice_grido(): # the throat of a cockatiel made ten times bigger: a short note that climbs, then a long one that opens, holds and comes down like a great bird's; under it the same a fifth lower. Around it the wings that beat, and every beat feeds the flames
    sec = 3.0; n = N_(sec); m = N_(1.95); t = np.arange(m) / SR; P = [(0, 430), (.09, 690), (.20, 655), (.27, 520), (.33, 560), (.50, 905), (.72, 930), (1.05, 880), (1.45, 655), (1.80, 500), (1.95, 470)]; f = np.exp(np.interp(t, [p[0] for p in P], np.log([p[1] for p in P])))
    w = np.hanning(N_(.05) | 1); f = np.convolve(np.pad(f, len(w) // 2, 'edge'), w / w.sum(), 'valid')[:m] * (1 + .013 * np.sin(2 * np.pi * 6.2 * t) * inv(t, [(0, 0), (.6, 0), (.85, 1), (1.95, 1)]))
    g = inv(t, [(0, 0), (.03, .7), (.10, .9), (.20, .62), (.265, .10), (.34, .55), (.48, 1), (.80, .96), (1.15, .72), (1.55, .34), (1.85, .06), (1.95, 0)]); F = [(900, 520, 1.), (1750, 620, .62), (2900, 900, .30)]
    y = voce(f, 1.95, F, 18, .9, .34, g, .05, 5) + .42 * voce(f * 2 / 3, 1.95, [(620, 380, 1.), (1300, 500, .5)], 20, 1., .5, g, .03, 9); y = norma(y) * .5; c = coda(y, 2.2, .55, .05, .52, 21); X = np.zeros((2, n)); k = min(c.shape[1], n); X[:, :k] += c[:, :k]
    u = np.arange(n) / SR; b = sum(np.exp(-((u - q) / s) ** 2) * h for q, s, h in ((.20, .17, 1.), (.90, .15, .72), (1.62, .16, .50), (2.30, .17, .28))) # the wings: one great opening, then the beats
    X += np.array([rumore(n, [(80, -14), (180, -3), (420, 0), (900, -4), (2200, -12), (6000, -24)], 41 + c) * np.clip(1 + .35 * lento(n, 24, 43 + c), .1, 2.2) for c in (0, 1)]) * b * .40
    X += grani(n, 60, (.002, .009), 900, 4200, 47, .9, 2.0, lambda q: float(np.interp(q * sec, u[::400], b[::400]))) * .55
    colpo('fenice_grido', _giusto(X, 1.1), -14, .003, .55)
def fenice_botto(): # the crater, far away: the air that pushes, the boom that goes round among the hills and comes back twice, then the stones
    sec = 3.9; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); m = N_(1.5); q = np.arange(m) / SR
    s = rumore(m, [(50, -5), (110, 0), (260, 0), (600, -5), (1300, -13), (3500, -28)], 61) * np.exp(-q * 3.6) * np.minimum(1, q / .010) + 1.15 * np.sin(fase(np.interp(q, [0, .12, .7], [118, 74, 46]))) * np.exp(-q * 3.0) * np.minimum(1, q / .004)
    for d, p, g, lp in ((0., 0., 1., 2600), (.52, -.6, .46, 900), (1.06, .6, .28, 620)): _put(X, d, filtro(s, 'low', lp, 1), p, g)
    X += np.array([rumore(n, [(60, -6), (130, 0), (300, -1), (620, -7), (1500, -20)], 63 + c) * np.clip(1 + .34 * lento(n, 5, 65 + c) + .20 * lento(n, 17, 67 + c), .25, 2.2) for c in (0, 1)]) * inv(t, [(0, 0), (.10, .5), (.5, .58), (1.4, .30), (2.6, .10), (sec, 0)]) * .30
    X += grani(n, 26, (.012, .050), 320, 1700, 69, .9, 1.6, lambda v: np.interp(v, [0, .10, .24, .55, .8, 1], [0, .15, 1, .6, .12, 0])) * .62
    colpo('fenice_botto', _giusto(X, 1.5), -12, .002, .8)
TUTTI = [fenice_esce, fenice_grido, fenice_botto]
