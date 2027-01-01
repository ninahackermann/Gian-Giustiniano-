# The flying postwoman of the Gran Tour (game/postina.js): the bell of her bicycle, which she has kept although she flies, and the rubber stamp that cancels the postage stamp.
from base import *
def _put(X, t, y, p=0., g=1.): l, r = pan(p); i = t * SR; somma(X[0], i, y * g * l); somma(X[1], i, y * g * r)
def post_drin(): # drin-drin: a little steel cup that two small wheels strike very fast, twice; each blow a bit different, the cup goes on singing between one and the other
    sec = 1.9; n = N_(sec); R = rng(41); X = np.zeros((2, n)); f = 1410.
    for a, colpi, forza in ((0., 11, 1.), (.40, 15, .92)):
        for i in range(colpi):
            t = a + i * .0235 + R.uniform(-.0016, .0016); k = forza * (.55 + .45 * math.sin(math.pi * (i + .8) / (colpi + .6))) * R.uniform(.8, 1.1); d = f * R.uniform(.9985, 1.0015)
            y = modi([d, d * 1.006, d * 2.71, d * 4.18, d * 5.36], [.72, .60, .34, .20, .12], [1, .55, .42 * R.uniform(.7, 1.3), .20 * R.uniform(.6, 1.4), .10], .95, 50 + i, .25); _put(X, t, y, .22 * (1 if i % 2 else -1), k * .40)
            _put(X, t, rumore(N_(.012), [(1800, -10), (4200, 0), (9000, -6)], 90 + i) * np.linspace(1, 0, N_(.012)) ** 2, 0, k * .10)
    colpo('post_drin', satura(X, 1.1), -17, .0006, .35)
def post_timbro(): # a wooden handle, a rubber plate, a pile of paper on a wooden table: first the click of the ink pad, then the blow
    sec = .62; n = N_(sec); X = np.zeros((2, n)); m = N_(.05); t = np.arange(m) / SR
    _put(X, .012, rumore(m, [(300, -8), (900, 0), (2400, -5), (7000, -16)], 3) * np.exp(-t * 130), -.2, .34)
    m = N_(.16); t = np.arange(m) / SR; _put(X, .105, rumore(m, [(180, -2), (420, 0), (900, -4), (2200, -11), (6000, -22)], 5) * np.exp(-t * 46) * np.minimum(1, t / .0012), 0, .95)
    _put(X, .105, modi([236, 395, 640, 1015, 1630], [.16, .12, .085, .05, .03], [1, .85, .6, .34, .2], .3, 8, .8), .05, .62); f = np.interp(np.arange(N_(.12)) / SR, [0, .05, .12], [190, 120, 100]); _put(X, .105, np.sin(fase(f)) * np.exp(-np.arange(N_(.12)) / SR * 34), 0, .5)
    m = N_(.13); t = np.arange(m) / SR; _put(X, .235, rumore(m, [(900, -12), (2600, 0), (6000, -3), (12000, -16)], 11) * np.sin(np.pi * t / .13) ** 2, .15, .07); colpo('post_timbro', satura(X, 1.3), -13, .0006, .12)
TUTTI = [post_drin, post_timbro]
