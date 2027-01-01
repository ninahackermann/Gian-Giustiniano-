# The climb of the guardians on the Island (game/isola.js): a head of stone that turns on its neck, the two great wings of the Colossus that open, and the bell of stone of the five medallions.
from base import *
def _put(X, t, y, p=0., g=1.): l, r = pan(p); i = t * SR; somma(X[0], i, y * g * l); somma(X[1], i, y * g * r)
def guardia_testa(): # a block that has not moved for a thousand years: a crack, the grinding that catches and lets go, and it sits down
    sec = 1.15; n = N_(sec); t = np.arange(n) / SR; a = inv(t, [(0, 0), (.05, .9), (.30, 1), (.62, .8), (.80, .12), (sec, 0)])
    X = np.array([rumore(n, [(140, -12), (260, -2), (430, 0), (760, -5), (1500, -15), (3200, -28), (8000, -46)], 5 + c) * np.clip(1 + .55 * lento(n, 24, 7 + c) + .30 * lento(n, 60, 9 + c), .05, 2.6) for c in (0, 1)]) * a * .62
    X += grani(n, 70, (.004, .018), 320, 1300, 12, .6, 1.6, lambda q: np.interp(q, [0, .25, .6, .75, 1], [.5, 1, .8, .1, 0])) * .9
    _put(X, .004, modi([610, 1180, 2050], [.05, .03, .02], [1, .6, .3], .2, 3, 1.2), .1, .55); _put(X, .72, modi([128, 246, 415, 690], [.16, .12, .07, .04], [1, .9, .5, .25], .42, 4, .9), 0, .95)
    colpo('guardia_testa', satura(X, 1.3), -17, .002, .08)
def guardia_ali(): # a door of stone feathers that opens like a fan: the joint that gives way, the feathers that come apart one after the other, the air that rushes into the passage, and the wings at rest
    sec = 3.3; n = N_(sec); t = np.arange(n) / SR; r = rng(8); a = inv(t, [(0, 0), (.12, .8), (.5, 1), (1.7, .8), (2.25, .2), (2.7, 0), (sec, 0)])
    X = np.array([rumore(n, [(110, -12), (210, -2), (360, 0), (640, -4), (1250, -15), (2700, -29), (7000, -46)], 15 + c) * np.clip(1 + .45 * lento(n, 12, 17 + c) + .25 * lento(n, 34, 19 + c), .1, 2.5) for c in (0, 1)]) * a * .62
    v = np.array([rumore(n, [(240, -14), (520, -3), (900, 0), (1700, -4), (3600, -14), (9000, -32)], 25 + c) * np.clip(1 + .3 * lento(n, 5, 27 + c), .3, 2) for c in (0, 1)]) * inv(t, [(0, 0), (.5, .05), (1.5, .85), (2.1, 1), (2.7, .30), (sec, 0)]); X += v * .48
    for d in (-1, 1): # fourteen feathers on each side, lower and lower the longer they are
        for k in range(14): i = .22 + 1.85 * (k / 13) ** .86 + .03 * r.random(); f = 980 * 2 ** (-1.25 * k / 13) * (1 + .05 * r.normal()); _put(X, i, modi([f, f * 1.83, f * 2.91], [.075, .045, .025], [1, .55, .28], .26, 40 + k, 1.1), d * (.25 + .6 * k / 13), .30 * (.7 + .5 * r.random()))
    _put(X, .01, modi([210, 395, 720, 1300], [.12, .09, .05, .03], [1, .8, .5, .3], .4, 3, 1.1), 0, .8); _put(X, 2.18, modi([104, 198, 322, 540], [.30, .22, .13, .07], [1, .95, .6, .3], .8, 4, .8), 0, 1.15)
    x = satura(X, 1.3); c = coda(x.mean(0), 1.5, 2600, .018, .30, 5); m = min(c.shape[1], n); x = x.copy(); x[:, :m] += c[:, :m] * .5; colpo('guardia_ali', x, -14, .003, .25)
def guardia_nota(): # a slab of hard stone struck with a soft mallet (written at 660 Hz: the game plays it at the note that is wanted)
    sec = 1.5; n = N_(sec); f = 660.; x = modi([f, f * 2.756, f * 5.404, f * 1.004], [.42, .15, .05, .36], [1, .34, .12, .35], sec, 2, .25); x += modi([f * .5], [.20], [.18], sec, 6, 0)
    c = coda(x, 1.2, 4200, .012, .5, 9); m = min(c.shape[1], n); X = np.array([x, x]); X[:, :m] += c[:, :m] * .42; colpo('guardia_nota', X, -16, .0008, .30)
TUTTI = [guardia_testa, guardia_ali, guardia_nota]
