"""What goes by at speed. A pillar, a gate, the mouth of a cave: the air is squeezed between it and the kart, and one hears it even with the eyes closed. And the chimneys of lava of the volcano, which breathe and spit. All computed here, no recordings."""
from base import *

def varco(): # the air that opens and closes again: fast to come, slower to go, a little lower afterwards (who passes by always sounds lower)
    n = N_(.66); t = np.arange(n) / SR; c = .17; e = np.exp(-np.where(t < c, ((t - c) / .060) ** 2, ((t - c) / .135) ** 2)); f = np.interp(t, [0, .10, .17, .30, .66], [1250, 1180, 900, 560, 400])
    x = np.array([norma(scivola(rumore(n, [(90, -6), (300, 0), (1200, -3), (4000, -12), (12000, -30)], 31 + k), f * (1 + .05 * k), .9)) for k in (0, 1)]) * e * .22
    y = norma(np.sin(fase(np.interp(t, [0, .17, .45], [62, 104, 56]))) * np.exp(-np.where(t < c, ((t - c) / .07) ** 2, ((t - c) / .16) ** 2))) * .070; h = np.array([filtro(rumore(n, [(1500, -10), (4500, 0), (12000, -16)], 41 + k), 'high', 2200) for k in (0, 1)]); h = h / h.std() * np.exp(-np.where(t < c, ((t - c) / .045) ** 2, ((t - c) / .070) ** 2)) * .018
    colpo('varco', orli(x + due(y) + h, .004, .18), -16, .003, .2)

def camino(): # a low breath that swells in the chimney, then the lava that falls back: five heavy drops
    n = N_(2.5); t = np.arange(n) / SR; r = rng(17); a = inv(t, [(0, 0), (.22, .75), (.48, 1), (1.05, .62), (1.9, .18), (2.5, 0)])
    x = np.array([rumore(n, [(38, -7), (85, 0), (210, -2), (480, -9), (1200, -20), (4000, -40)], 3 + c) * np.clip(1 + .34 * lento(n, 11, 5 + c), .2, 2) for c in (0, 1)]) * a; x = x / np.abs(x).max() * .62
    for q, k in ((.46, .7), (.78, 1.), (1.02, .55), (1.30, .85), (1.66, .5)):
        m = N_(.30); u = np.arange(m) / SR; f0 = 92 + 46 * r.random(); g = np.sin(fase(f0 * (1 + .75 * np.exp(-u * 26)))) * np.exp(-u * 15) + .55 * filtro(r.normal(size=m), 'band', (260, 1300)) * np.exp(-u * 42); l, e = pan(r.random() * .9 - .45); somma(x[0], N_(q), satura(g * 1.2, 1.5) * k * .5 * l); somma(x[1], N_(q), satura(g * 1.2, 1.5) * k * .5 * e)
    x += grani(n, 46, (.002, .009), 800, 4200, 21, .8, 1.8, lambda k: float(np.interp(k * 2.5, [0, .3, .6, 1.6, 2.5], [0, .5, 1, .4, 0]))) * .34
    colpo('camino', np.array([coda(c, .8, .35, .02, .16, 7 + j)[j] for j, c in enumerate(orli(x, .01, .4))]), -17, .004, .4)

TUTTI = [varco, camino]
if __name__ == "__main__":
    for f in TUTTI: f()
