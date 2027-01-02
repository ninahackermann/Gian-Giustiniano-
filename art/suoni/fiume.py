# «Il fiume di lava» (game/fiume.js): a slab of basalt that comes up out of the lava, falls back into it, scrapes along the stacks and goes to pieces on the shore. Lava is heavy and slow: no hiss of water, no high spray;
# basalt is hard and dry: every column has a note of its own, like the bars of a stone marimba.
from base import *
def _put(X, t, y, p=0., g=1.): l, r = pan(p); i = t * SR; somma(X[0], i, y * g * l); somma(X[1], i, y * g * r)
def _pietra(f, sec, seme, secco=1.): # one column that is struck: three tones that die at once, and a grain of dust
    x = modi([f, f * 2.76, f * 5.40, f * 8.1], [.16 * secco, .085 * secco, .045 * secco, .022], [1, .62, .34, .16], sec, seme, .5); return x / (np.abs(x).max() + 1e-9)
def _magma(n, seme, forma): # the thick body of the lava that moves, left and right
    return np.array([rumore(n, [(60, -10), (120, 0), (260, 0), (520, -5), (1100, -14), (2400, -27), (8000, -50)], seme + c) * np.clip(1 + .55 * lento(n, 14, seme + 5 + c), .1, 2.3) for c in (0, 1)]) * forma
def fiume_lava(): # the river under the raft: a low rush that swells and falls, bubbles as big as barrels that open, and the skin that cracks
    sec = 7.0; n = N_(sec); t = np.arange(n) / SR; X = _magma(n, 61, np.clip(1 + .35 * np.cos(2 * PI * t / 3.5) + .3 * lento(n, 2.5, 67), .25, 2)) * .42
    X += np.array([rumore(n, [(200, -24), (420, -4), (760, 0), (1300, -6), (2600, -18), (7000, -40)], 71 + c) * np.clip(1 + .6 * lento(n, 9, 73 + c), .05, 2.4) for c in (0, 1)]) * .16
    g = rng(75)
    for k in range(26): # the barrels
        d = g.uniform(.09, .22); m = N_(d + .03); s = np.arange(m) / SR; u = np.clip(s / d, 0, 1); f0 = g.uniform(88, 210); f = f0 * (2.0 + g.uniform(0, 1.3)) ** (u ** 1.6)
        _put(X, (k + g.uniform(0, .9)) * sec / 26, (np.sin(fase(f)) + .32 * np.sin(2 * fase(f))) * inv(s, [(0, 0), (.02, .5), (d * .85, 1), (d, .7), (d + .025, 0)]), g.uniform(-.8, .8), g.uniform(.18, .55))
    X += bolle(n, 26, .006, .022, 76, .9, .5, 1.3, .9) * .30; X += grani(n, 15, (.002, .009), 900, 4200, 77, .9, 1.6) * .16; giro('fiume_lava', X, -19)
def zattera_su(): # the slab comes up: the deep swells, stone grinds on stone, then it breaks the skin and the lava runs off it
    sec = 1.9; n = N_(sec); t = np.arange(n) / SR; f = np.interp(t, [0, .45, .62, 1.0, sec], [46, 92, 118, 74, 66])
    X = due((np.sin(fase(f)) + .45 * np.sin(2 * fase(f)) + .2 * np.sin(3 * fase(f))) * inv(t, [(0, 0), (.30, .8), (.50, 1), (.75, .35), (1.3, .08), (sec, 0)]) * .75)
    X += _magma(n, 81, inv(t, [(0, 0), (.35, .55), (.50, 1), (.72, .6), (1.3, .16), (sec, 0)])) * .62; g = rng(83)
    for k in range(34): q = .05 + .75 * g.random() ** .8; _put(X, q, _pietra(g.uniform(150, 420), .22, 84 + k, .8), g.uniform(-.8, .8), g.uniform(.05, .20) * math.sin(PI * min(1, q / .9)))
    X += bolle(n, 70, .005, .020, 85, .9, .5, 1.2, .9, lambda q: np.interp(q, [0, .25, .42, .8, 1], [0, .4, 1, .3, 0])) * .5; colpo('zattera_su', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.5), -14, .004, .35)
def zattera_tuffo(): # it falls flat on the lava: a heavy slap, the hollow under it that closes, lumps that rain down again
    sec = 2.0; n = N_(sec); t = np.arange(n) / SR; f = np.interp(t, [0, .05, .22, .34, .5, sec], [170, 104, 58, 62, 96, 100])
    X = due((np.sin(fase(f)) + .5 * np.sin(2 * fase(f)) + .22 * np.sin(3 * fase(f))) * inv(t, [(0, 0), (.004, 1), (.14, .8), (.27, .2), (.42, .55), (.62, 0), (sec, 0)]))
    X += _magma(n, 91, inv(t, [(0, 0), (.008, 1.1), (.10, .8), (.34, .34), (.9, .09), (sec, 0)])) * .85
    X += np.array([rumore(n, [(300, -20), (700, -2), (1300, 0), (2300, -7), (4600, -22), (9000, -42)], 95 + c) for c in (0, 1)]) * inv(t, [(0, 0), (.004, .9), (.05, .5), (.2, .16), (.7, .03), (sec, 0)]) * .5; g = rng(97)
    for k, q in enumerate((0, .012, .03, .055)): _put(X, q, _pietra(g.uniform(170, 330), .3, 98 + k), g.uniform(-.6, .6), .42 * .8 ** k)
    for k, q in enumerate((.55, .68, .76, .90, .98, 1.14, 1.30, 1.47)): m = N_(.15); s = np.arange(m) / SR; f0 = g.uniform(130, 300); _put(X, q + g.uniform(-.03, .03), np.sin(fase(f0 * (1 + .9 * (s / .15) ** 1.5))) * np.minimum(1, s / .006) * np.exp(-s * 30), g.uniform(-.8, .8), .5 * .87 ** k)
    colpo('zattera_tuffo', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.6), -13, .0015, .35)
def zattera_urto(): # a corner of it against a stack: one dry crack, three or four columns that fall off like bars of a marimba
    sec = 1.5; n = N_(sec); t = np.arange(n) / SR; X = due(np.sin(fase(np.interp(t, [0, .03, .2, sec], [210, 120, 70, 64]))) * inv(t, [(0, 0), (.002, 1), (.06, .7), (.25, 0), (sec, 0)])) * .9; g = rng(103)
    X += grani(n, 900, (.001, .006), 700, 6500, 104, .7, 1.2, lambda q: np.interp(q, [0, .02, .06, .2, 1], [1, .9, .35, .08, 0])) * .55
    for k, (q, f) in enumerate(((0, 196), (.004, 311), (.10, 262), (.17, 392), (.25, 220), (.37, 330), (.46, 247), (.62, 294), (.80, 208))): _put(X, q + g.uniform(0, .02), _pietra(f * g.uniform(.97, 1.03), .35, 105 + k, 1.15), g.uniform(-.8, .8), .75 * .84 ** k)
    X = X + coda(X.mean(0), .5, .7, .010, .18, 11)[:, :n] * .35; colpo('zattera_urto', satura(X / np.percentile(np.abs(X), 99.7) * .8, 1.3), -13, .0008, .30)
def zattera_rompe(): # the end: it runs aground, and all its columns go off together over the stones of the shore, and roll
    sec = 2.9; n = N_(sec); t = np.arange(n) / SR; X = due((np.sin(fase(np.interp(t, [0, .04, .3, .9, sec], [150, 84, 50, 44, 42]))) + .4 * np.sin(fase(np.interp(t, [0, .04, .3, sec], [300, 168, 100, 90])))) * inv(t, [(0, 0), (.004, 1), (.25, .75), (.7, .12), (1.2, 0), (sec, 0)])) * 1.0
    X += grani(n, 700, (.002, .012), 350, 4200, 111, .9, 1.3, lambda q: np.interp(q, [0, .03, .15, .45, 1], [1, .9, .5, .14, 0])) * .55; g = rng(113)
    for k in range(64): q = 2.3 * g.random() ** 1.9; a = .62 * math.exp(-q * 1.25) * g.uniform(.5, 1.1); _put(X, q, _pietra(g.choice([147, 165, 196, 220, 262, 294, 330, 392]) * g.uniform(.96, 1.04), .32, 114 + k, 1.0), g.uniform(-.95, .95), a)
    X += _magma(n, 119, inv(t, [(0, 0), (.01, .8), (.2, .5), (.7, .12), (sec, 0)])) * .4; X = X + coda(X.mean(0), .7, .7, .014, .2, 12)[:, :n] * .35; colpo('zattera_rompe', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.5), -12.5, .0012, .45)
def litofono(): # a bar of basalt, tuned (A 440 at rate 1): the vein of open lava plays a scale on it
    sec = 1.1; n = N_(sec); f = 440.; x = modi([f, f * 1.003, f * 3.0, f * 5.98, f * 9.6], [.62, .55, .17, .07, .03], [1, .45, .34, .16, .08], sec, 121, .12); X = coda(x[:n], .8, .6, .012, .25, 13)[:, :n]; colpo('litofono', satura(X / np.abs(X).max() * .8, 1.1), -17, .0008, .25)
TUTTI = [fiume_lava, zattera_su, zattera_tuffo, zattera_urto, zattera_rompe, litofono]
