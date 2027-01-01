# The hill of the geysers on the Island (game/geyser.js): the jet that pushes the great egg of stone up, the water that falls back, and the egg that rings when somebody touches it in flight.
from base import *
def _put(X, t, y, p=0., g=1.): l, r = pan(p); i = t * SR; somma(X[0], i, y * g * l); somma(X[1], i, y * g * r)
def uovo_campana(): # a hollow egg of stone, ten metres high, struck with the palm of the hand: not metal, short partials and a body that hums (written at 330 Hz: the game plays it at the note that is wanted)
    sec = 2.3; n = N_(sec); f = 330.; x = modi([f, f * 2.02, f * 2.98, f * 4.16, f * 5.43, f * 1.006], [.95, .52, .30, .15, .09, .80], [1, .46, .30, .16, .08, .5], sec, 2, .5); x += modi([f * .5, f * .503], [.70, .62], [.42, .3], sec, 6, 0)
    t = np.arange(n) / SR; x = x[:n] * (1 + .10 * np.sin(2 * np.pi * 5.1 * t)); c = coda(x, 1.9, 3600, .016, .5, 9); m = min(c.shape[1], n); X = np.array([x, x]); X[:, :m] += c[:, :m] * .5
    _put(X, 0, modi([820, 1490, 2310], [.022, .014, .010], [1, .6, .35], .12, 3, 1.4), 0, .5); colpo('uovo_campana', satura(X, 1.15), -14, .0008, .40)
def geyser_colpo(): # the whole spring that pushes: the ground that swallows, then the column that opens above us
    sec = 1.9; n = N_(sec); t = np.arange(n) / SR; a = inv(t, [(0, 0), (.10, .25), (.26, 1), (.55, .92), (1.1, .5), (sec, 0)])
    X = np.array([rumore(n, [(120, -10), (240, -1), (480, 0), (950, -3), (1900, -8), (4200, -15), (9500, -27)], 5 + c) * np.clip(1 + .38 * lento(n, 22, 7 + c) + .25 * lento(n, 70, 9 + c), .1, 2.4) for c in (0, 1)]) * a * .62
    s = np.array([rumore(n, [(900, -18), (2400, -3), (4800, 0), (9000, -7), (14000, -20)], 15 + c) for c in (0, 1)]) * inv(t, [(0, 0), (.16, .05), (.40, .9), (.9, .6), (sec, 0)]); X += s * .30
    X += bolle(n, 46, .004, .016, 12, .9, .8, 1, 1., lambda q: np.interp(q, [0, .12, .35, 1], [1, .8, .25, 0])) * .5
    f = np.interp(t, [0, .10, .30, .7], [70, 150, 235, 190]); y = np.sin(fase(f)) * inv(t, [(0, 0), (.04, .8), (.18, 1), (.6, 0), (sec, 0)]); X += y * .42
    colpo('geyser_colpo', satura(X, 1.25), -14, .003, .30)
def geyser_ricade(): # what went up comes down again: heavy drops first, then lighter and lighter, on wet stone
    sec = 2.2; n = N_(sec); t = np.arange(n) / SR; a = inv(t, [(0, 0), (.10, .8), (.32, 1), (.9, .55), (1.6, .16), (sec, 0)])
    X = np.array([rumore(n, [(260, -14), (600, -4), (1300, 0), (2800, -2), (6000, -8), (12000, -22)], 25 + c) * np.clip(1 + .55 * lento(n, 30, 27 + c) + .45 * lento(n, 110, 29 + c), .05, 2.6) for c in (0, 1)]) * a * .46
    X += grani(n, 150, (.003, .014), 500, 2600, 12, .8, 1.5, lambda q: np.interp(q, [0, .12, .4, .75, 1], [.6, 1, .6, .18, 0])) * .8
    X += bolle(n, 60, .003, .010, 32, .8, .5, 1, 1., lambda q: np.interp(q, [0, .15, .5, 1], [.4, 1, .5, 0])) * .55
    colpo('geyser_ricade', satura(X, 1.15), -17, .004, .35)
TUTTI = [uovo_campana, geyser_colpo, geyser_ricade]
