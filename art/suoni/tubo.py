# The hollow wave of the Island (game/onde.js): it stands up out of the sea, one drives inside it with the water over the head, and it blows the kart out on to the beach.
from base import *
def _put(X, t, y, p=0., g=1.): l, r = pan(p); i = t * SR; somma(X[0], i, y * g * l); somma(X[1], i, y * g * r)
def tubo_sale(): # the sea draws itself up: a long breath in that climbs, the wall that stretches and hisses, and the lip that comes down with a crack
    sec = 3.9; n = N_(sec); t = np.arange(n) / SR; a = inv(t, [(0, 0), (.5, .16), (1.5, .48), (2.5, .92), (2.9, 1), (3.3, .62), (sec, 0)])
    X = np.array([rumore(n, [(110, -6), (220, 0), (440, -1), (900, -7), (1800, -14), (5000, -25)], 5 + c) * np.clip(1 + .40 * lento(n, 9, 7 + c) + .28 * lento(n, 34, 9 + c), .1, 2.3) for c in (0, 1)]) * a * .62
    s = np.array([rumore(n, [(700, -18), (1800, -3), (3600, 0), (7000, -5), (12000, -17)], 15 + c) * np.clip(1 + .35 * lento(n, 60, 17 + c), .1, 2.2) for c in (0, 1)]) * inv(t, [(0, 0), (1.1, .05), (2.3, .42), (2.75, .95), (3.1, .7), (sec, 0)]); X += s * .30 * np.array([[.8], [1.15]])
    f = np.interp(t, [0, 1.2, 2.6, 3.1, sec], [96, 150, 262, 232, 150]); X += np.sin(fase(f) + .9 * np.sin(fase(f * .5))) * inv(t, [(0, 0), (.6, .30), (2.3, .62), (2.8, .5), (3.3, 0), (sec, 0)]) * .20
    m = N_(1.1); q = np.arange(m) / SR; cr = np.array([rumore(m, [(140, -4), (320, 0), (900, -2), (2600, -8), (8000, -19)], 25 + c) for c in (0, 1)]) * np.exp(-q * 4.6) * np.minimum(1, q / .006); i = N_(2.70); X[0, i:i + m] += cr[0][:n - i] * .42; X[1, i:i + m] += cr[1][:n - i] * .72
    X += grani(n, 120, (.003, .012), 600, 3200, 12, .8, 1.2, lambda k: np.interp(k, [0, .62, .74, .92, 1], [0, .15, 1, .35, 0])) * .5; colpo('tubo_sale', satura(X, 1.25), -14, .02, .45)
def tubo(): # inside it (goes round): the roar that turns over one's head, hollow because the water is all round; on the right the lip falls and falls; the wind that runs through the hole
    sec = 5.2; n = N_(sec); X = np.array([rumore(n, [(120, -9), (240, -1), (420, 0), (760, -3), (1500, -10), (4000, -21), (9000, -32)], 35 + c) for c in (0, 1)]); cavo = np.zeros((2, n))
    for k, (f, g) in enumerate(((262, 1.), (405, .8), (612, .55), (934, .34))): cavo += np.array([filtro(np.tile(X[c], 3), 'band', (f * .93, f * 1.07), 2)[n:2 * n] * g * np.clip(1 + .55 * lento(n, 3.1, 40 + 7 * k + c), .1, 2.2) for c in (0, 1)])
    cavo /= np.sqrt((cavo ** 2).mean()) + 1e-9; X = X / (np.sqrt((X ** 2).mean()) + 1e-9) * .55 * np.array([np.clip(1 + .30 * lento(n, 2.4, 60 + c), .3, 2) for c in (0, 1)]) + cavo * .62
    s = np.array([rumore(n, [(900, -14), (2200, -1), (4200, 0), (8000, -7), (13000, -20)], 65 + c) * np.clip(1 + .42 * lento(n, 26, 67 + c) + .30 * lento(n, 5, 69 + c), .05, 2.5) for c in (0, 1)]); s /= np.sqrt((s ** 2).mean()) + 1e-9; X += s * np.array([[.15], [.40]])
    b = bolle(n, 34, .004, .018, 72, .8, .6, 1, 1.); X += b / (np.abs(b).max() + 1e-9) * .55; giro_dentro('tubo', satura(X * .30, 1.1), -19)
def tubo_esce(): # out: the wave breathes out behind, a burst of spray that overtakes the kart, then the drops that fall on the sand
    sec = 2.1; n = N_(sec); t = np.arange(n) / SR; a = inv(t, [(0, 0), (.05, .7), (.16, 1), (.42, .6), (1.0, .2), (sec, 0)]); X = np.array([rumore(n, [(200, -7), (420, 0), (900, -1), (2200, -3), (5200, -7), (11000, -18)], 75 + c) * np.clip(1 + .35 * lento(n, 40, 77 + c), .1, 2.2) for c in (0, 1)]) * a * .6
    f = np.interp(t, [0, .14, .6], [300, 210, 120]); X += np.sin(fase(f)) * np.exp(-t * 7.5) * np.minimum(1, t / .02) * .26; X += grani(n, 130, (.003, .013), 700, 3400, 82, .9, 1.4, lambda k: np.interp(k, [0, .1, .35, .8, 1], [.2, 1, .7, .2, 0])) * .85; colpo('tubo_esce', satura(X, 1.2), -14, .004, .35)
TUTTI = [tubo_sale, tubo, tubo_esce]
