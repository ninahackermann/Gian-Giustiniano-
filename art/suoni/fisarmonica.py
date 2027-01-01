# The bridge in the shape of an accordion on the Jazz course (game/fisarmonica.js): its notes (one written pitch, A = 440: the game turns them into the chord that the band is playing), the breath of its bellows
from base import *
LA = 440.
def _canna(f, n, seme, giu=0.): # one reed: a tongue of steel that cuts the air; many harmonics, the box of wood round it
    t = np.arange(n) / SR; r = rng(seme); y = np.zeros(n); fa = 2 * np.pi * np.cumsum(f * (1 + giu * np.exp(-t / .03) + .0011 * lento(n, 5, seme))) / SR
    for k in range(1, 30):
        q = f * k
        if q > 11000: break
        a = k ** -.66 * (1 + .9 * np.exp(-((q - 720) / 420) ** 2) + 1.0 * np.exp(-((q - 1650) / 620) ** 2) + .7 * np.exp(-((q - 3000) / 900) ** 2)) * (1 if q < 4300 else (4300 / q) ** 1.6); y += a * np.sin(k * fa + r.random() * 6.28)
    return y
def _ance(n, seme, giu=0.): # three of them for every key: one in tune, one a hair higher, one an octave below: it is their beating that makes the French waltzes
    a, b, c = _canna(LA * .9985, n, seme, giu), _canna(LA * 1.0062, n, seme + 1, giu), _canna(LA / 2, n, seme + 2, giu); return np.array([a + .62 * b + .30 * c, .62 * a + b + .30 * c])
def _aria(n, P, seme): return np.array([rumore(n, P, seme + c) for c in (0, 1)])
def fisa_nota(): # a key touched and left: the little knock of the button, the reed that answers at once
    n = N_(.42); t = np.arange(n) / SR; X = _ance(n, 3, -.02) * inv(t, [(0, 0), (.010, .85), (.035, 1), (.11, .72), (.20, .34), (.30, .08), (.42, 0)]); X /= X.std(); X += _aria(n, [(900, -18), (2600, 0), (6000, -4), (12000, -18)], 11) * np.exp(-t / .006) * .9 * np.minimum(1, t / .0008); X += np.sin(2 * np.pi * 310 * t) * np.exp(-t / .012) * .8; colpo('fisa_nota', X, -15, .001, .05)
def fisa_lunga(): # the same key held while the bellows open: it swells, it trembles, it goes out with the air
    n = N_(1.9); t = np.arange(n) / SR; X = _ance(n, 23, -.006) * inv(t, [(0, 0), (.04, .30), (.35, .80), (.75, 1), (1.15, .72), (1.55, .25), (1.9, 0)]) * (1 + .10 * np.sin(2 * np.pi * 5.1 * t)); X /= X.std(); X += _aria(n, [(300, -14), (900, -3), (2400, 0), (6000, -8)], 31) * inv(t, [(0, 0), (.12, .9), (.6, .7), (1.5, .2), (1.9, 0)]) * .10; colpo('fisa_lunga', X, -16, .004, .2)
def fisa_apre(): # thirty folds of cloth that open one after the other, quicker and quicker, and the lungs that fill
    n = N_(1.15); t = np.arange(n) / SR; X = np.array([filtro(_aria(n, [(120, -10), (350, 0), (1100, -1), (3000, -8), (8000, -22)], 41)[c], 'low', 3800, 1) for c in (0, 1)]) * inv(t, [(0, 0), (.10, .35), (.55, 1), (.85, .8), (1.15, 0)]); X /= X.std()
    for i in range(22): q = .05 + .85 * (i / 22) ** .78; m = N_(.030); w = np.arange(m) / SR; y = banda(m, 500 + 30 * i, 2600 + 60 * i, 51 + i, .3) * np.exp(-w / .007) * np.minimum(1, w / .0015); l, r = pan((-1) ** i * .4); somma(X[0], q * SR, norma(y) * 1.5 * l); somma(X[1], q * SR, norma(y) * 1.5 * r)
    colpo('fisa_apre', X, -18, .01, .15)
def fisa_sospiro(): # it empties slowly, content: air through the valve, the wood that settles
    n = N_(1.5); t = np.arange(n) / SR; X = _aria(n, [(200, -12), (600, 0), (1500, 0), (3500, -6), (9000, -18)], 71) * inv(t, [(0, 0), (.06, 1), (.35, .62), (.9, .22), (1.5, 0)]) * np.clip(1 + .25 * lento(n, 14, 73), .2, 2); X /= X.std()
    for q, f, g in ((.04, 190, 1.6), (.13, 150, 1.1), (1.02, 120, .8)): m = N_(.14); w = np.arange(m) / SR; y = np.sin(2 * np.pi * f * w) * np.exp(-w / .03); somma(X[0], q * SR, y * g); somma(X[1], q * SR, y * g)
    colpo('fisa_sospiro', X, -20, .004, .3)
TUTTI = [fisa_nota, fisa_lunga, fisa_apre, fisa_sospiro]
