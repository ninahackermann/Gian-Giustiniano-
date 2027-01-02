# «Il lago che si rompe» (game/disgelo.js): the mammoth that gallops and trumpets, the lake that gives way, the slabs that dip under the wheels, the cannonball. A frozen lake sings when it cracks:
# in a sheet of ice the high tones run faster than the low ones, so that from far away every crack is a whistle that falls. That is the voice of the whole scene, and each slab has its note.
from base import *
def _put(X, t, y, p=0., g=1.): l, r = pan(p); i = t * SR; somma(X[0], i, y * g * l); somma(X[1], i, y * g * r)
def _piu(f1, volte, sec, tau): # one crack heard through the ice: it falls onto its tone f1 from "volte" times higher
    n = N_(sec); t = np.arange(n) / SR; f = f1 * (1 + (volte - 1) * (1 + t / tau) ** -1.7); p = fase(np.minimum(f, 9000)); return (np.sin(p) + .38 * np.sin(2 * p) * np.exp(-t * 7) + .16 * np.sin(3 * p) * np.exp(-t * 12)) * np.minimum(1, t / .0012) * np.exp(-t * 4.4 / sec) * np.clip((sec - t) / .04, 0, 1)
def _corpo(t, F, E, k2=.45, k3=.2): x, y = zip(*F); p = fase(np.interp(t, x, y)); return (np.sin(p) + k2 * np.sin(2 * p) + k3 * np.sin(3 * p)) * inv(t, E)
def lago_crepa(): # the whole lake gives way: one blow, then the cracks run off on every side, singing
    sec = 3.1; n = N_(sec); t = np.arange(n) / SR; g = rng(201)
    X = due(_corpo(t, [(0, 200), (.03, 118), (.25, 66), (1.2, 50), (sec, 48)], [(0, 0), (.002, 1), (.14, .85), (.5, .28), (1.3, 0), (sec, 0)], .5, .28)) * .95
    X += grani(n, 1500, (.0008, .006), 800, 7000, 202, .8, 1.1, lambda q: np.interp(q, [0, .012, .05, .18, .5, 1], [1, 1, .6, .26, .08, 0])) * .55
    for k, q in enumerate((0, .035, .09, .17, .25, .36, .47, .62, .78, .97, 1.20, 1.50, 1.85)): _put(X, q, _piu(g.uniform(190, 430), g.uniform(9, 17), g.uniform(.45, .95), g.uniform(.010, .026)), (-1) ** k * min(.95, .15 + .08 * k), .72 * .90 ** k)
    a = inv(t, [(0, 0), (.3, .5), (.9, 1), (1.9, .5), (sec, 0)]) * (1 + .25 * np.sin(2 * PI * 5.2 * t)); X[0] += np.sin(fase(np.interp(t, [0, sec], [372, 246]))) * a * .10; X[1] += np.sin(fase(np.interp(t, [0, sec], [556, 372]))) * a * .08
    X = X + coda(X.mean(0), 1.7, .5, .022, .5, 21)[:, :n] * .42; colpo('lago_crepa', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.35), -12.5, .0008, .6)
def lago_canto(): # the note of a slab (A 440 at rate 1)
    sec = 1.15; n = N_(sec); t = np.arange(n) / SR; p = fase(440 * (1 + 7 * np.exp(-t / .009) + .45 * np.exp(-t / .040))); x = (np.sin(p) + .48 * np.sin(2 * p) * np.exp(-t * 4) + .20 * np.sin(3 * p) * np.exp(-t * 7)) * np.minimum(1, t / .0012) * np.exp(-t * 4.4) + modi([1900, 3130, 4710], [.05, .035, .02], [.30, .22, .12], sec, 211)[:n]
    X = coda(x, 1.1, .5, .014, .32, 22)[:, :n]; colpo('lago_canto', satura(X / np.abs(X).max() * .8, 1.1), -16.5, .0008, .30)
def lago_tonfo(): # a slab dips: the knock of the ice, the hollow under it, the water that comes round its rim
    sec = 1.35; n = N_(sec); t = np.arange(n) / SR; X = due(_corpo(t, [(0, 185), (.04, 116), (.16, 76), (.30, 88), (.5, 102), (sec, 104)], [(0, 0), (.003, 1), (.10, .78), (.23, .22), (.38, .42), (.62, 0), (sec, 0)], .55, .30))
    X += due(modi([820, 1370, 2210, 3300], [.10, .07, .05, .03], [1, .6, .4, .25], sec, 221, .5)[:n]) * .30; m = np.clip(1 + .5 * lento(n, 11, 222), .1, 2.2)
    X += np.array([rumore(n, [(250, -14), (600, 0), (1400, -2), (3000, -12), (7000, -30)], 223 + c) for c in (0, 1)]) * inv(t, [(0, 0), (.02, .45), (.10, .30), (.34, .26), (.8, .06), (1.2, 0), (sec, 0)]) * m * .55
    B = bolle(n, 260, .0022, .013, 225, 1.1, .3, 1.3, .8, lambda k: math.exp(-((k - .28) / .20) ** 2)); X += B / (B.std() + 1e-9) * .12; colpo('lago_tonfo', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.45), -14, .0012, .35)
def mammut_voce(): # «pa-PAAA!»: a big cheerful trumpet, a little hoarse, and the valley that answers
    sec = 2.3; n = N_(sec); t = np.arange(n) / SR; f = np.interp(t, [0, .05, .15, .20, .30, .52, .90, 1.25, 1.55, sec], [255, 318, 312, 350, 452, 566, 590, 540, 400, 300]) * (1 + .013 * np.sin(2 * PI * 5.6 * t) * np.clip((t - .5) * 3, 0, 1) + .006 * lento(n, 30, 231))
    a = inv(t, [(0, 0), (.02, .55), (.11, .62), (.165, .05), (.20, .30), (.28, .80), (.55, 1), (1.05, .92), (1.35, .55), (1.62, .10), (1.75, 0), (sec, 0)]); p = fase(f); x = np.zeros(n)
    for h in range(1, 19): q = f * h; fo = .16 + np.exp(-((q - 720) / 330) ** 2) + .85 * np.exp(-((q - 1480) / 460) ** 2) + .42 * np.exp(-((q - 2900) / 800) ** 2); x += np.sin(h * p + h * .7) * fo * h ** -.45 * a ** (1 + h * .10) * (q < 9000)
    x *= 1 + .30 * np.sin(p / 3) * np.clip(a * 1.6 - .5, 0, 1) + .10 * lento(n, 42, 232); x /= np.abs(x).max(); x += filtro(rng(233).normal(size=n), 'band', (900, 5200), 1) * a * .045
    X = coda(x, 2.0, .6, .035, .42, 23)[:, :n]; colpo('mammut_voce', satura(X / np.percentile(np.abs(X), 99.7) * .8, 1.3), -14, .003, .5)
def mammut_passo(): # one step of five tons on hard snow
    sec = .62; n = N_(sec); t = np.arange(n) / SR; X = due(_corpo(t, [(0, 138), (.03, 92), (.12, 64), (.3, 56), (sec, 55)], [(0, 0), (.004, 1), (.08, .7), (.26, 0), (sec, 0)], .7, .5)); X += due(_corpo(t, [(0, 560), (.03, 372), (.12, 262), (sec, 224)], [(0, 0), (.003, .5), (.06, .3), (.17, 0), (sec, 0)]))
    X += grani(n, 1900, (.002, .010), 480, 3600, 241, .6, 1.2, lambda q: np.interp(q, [0, .03, .22, .5, 1], [.3, 1, .5, .10, 0])) * 1.25; colpo('mammut_passo', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.6), -14, .0015, .18)
def mammut_bomba(): # the cannonball: the slap, the hole that opens and shuts, the crown that goes up, and a long rain that comes down again on water and ice
    sec = 3.7; n = N_(sec); t = np.arange(n) / SR; X = due(_corpo(t, [(0, 165), (.06, 98), (.25, 50), (.42, 56), (.62, 112), (.95, 124), (sec, 124)], [(0, 0), (.003, 1), (.22, .78), (.42, .34), (.60, .85), (.95, 0), (sec, 0)], .55, .30)) * 1.0
    X += np.array([rumore(n, [(120, -8), (400, 0), (1500, -3), (5000, -10), (12000, -24)], 251 + c) for c in (0, 1)]) * inv(t, [(0, 0), (.004, 1), (.06, .6), (.3, .22), (.9, .04), (1.5, 0), (sec, 0)]) * .62
    X += np.array([rumore(n, [(400, -12), (900, -1), (2500, 0), (6000, -8), (12000, -22)], 253 + c) * np.clip(1 + .35 * lento(n, 12, 255 + c), .2, 2) for c in (0, 1)]) * inv(t, [(0, 0), (.05, .18), (.28, .34), (.65, .16), (1.15, .36), (1.6, .30), (2.3, .10), (3.3, .01), (sec, 0)]) * .62
    B = bolle(n, 620, .0010, .012, 257, 1.1, .25, 1.3, .9, lambda k: math.exp(-((k - .36) / .17) ** 2)); X += B / (B.std() + 1e-9) * .17; G = grani(n, 460, (.002, .010), 900, 6000, 258, .95, 1.5, lambda k: math.exp(-((k - .38) / .18) ** 2)); X += G / (G.std() + 1e-9) * .15
    X = X + coda(X.mean(0), 1.3, .6, .02, .25, 24)[:, :n] * .28; colpo('mammut_bomba', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.45), -12, .001, .7)
def mammut_getto(): # the fountain from its trunk: a wide hose, and the drops that patter all round
    sec = 1.9; n = N_(sec); t = np.arange(n) / SR; a = inv(t, [(0, 0), (.07, .85), (.9, .75), (1.3, .25), (1.6, 0), (sec, 0)]); X = np.array([rumore(n, [(300, -22), (700, -4), (1500, 0), (3600, -2), (7500, -11), (13000, -26)], 261 + c) * np.clip(1 + .5 * lento(n, 20, 263 + c), .15, 2.2) for c in (0, 1)]) * a * .42
    G = grani(n, 520, (.002, .012), 800, 5200, 265, .95, 1.5, lambda k: np.interp(k, [0, .15, .35, .75, 1], [0, .5, 1, .7, 0])); X += G / (G.std() + 1e-9) * .17; B = bolle(n, 380, .0011, .008, 266, 1.1, .25, 1.3, .9, lambda k: np.interp(k, [0, .2, .4, .8, 1], [0, .4, 1, .6, 0])); X += B / (B.std() + 1e-9) * .12
    colpo('mammut_getto', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.2), -17, .004, .4)
TUTTI = [lago_crepa, lago_canto, lago_tonfo, mammut_voce, mammut_passo, mammut_bomba, mammut_getto]
