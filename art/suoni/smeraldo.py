# The flight over the emerald lake of the Volcano (game/smeraldo.js): the falls that one hears from the middle of the crater, the wheels that skim the water, the little bars of the rainbow.
# And what the landscape of the Volcano sounds like: the braziers that light one after the other ahead of the kart, the cicadas among the prickly pears.
from base import *
from fuga import _put, _corpo
def cascate_verdi(): # four falls in a round of walls: no blow near by, a broad soft roar that sways, the spray, and a few drops that ring
    n = N_(4.3); X = np.zeros((2, n)); com = rumore(n, [(120, -16), (260, -5), (480, 0), (900, -1), (1700, -6), (3400, -15), (7000, -30)], 601)
    for c in (0, 1): X[c] = (rumore(n, [(120, -15), (260, -4), (480, 0), (900, -2), (1700, -7), (3400, -15), (7000, -29)], 602 + c) * .8 + com * .55) * np.clip(1 + .20 * lento(n, 1.1, 604 + c) + .13 * lento(n, 6, 606 + c), .4, 1.8)
    X /= X.std(); X += np.array([rumore(n, [(1600, -30), (3000, -5), (5200, 0), (8000, -7), (13000, -26)], 608 + c) * np.clip(.7 + .5 * lento(n, .8, 610 + c), .05, 1.9) for c in (0, 1)]) * .16
    G = grani(n, 70, (.03, .12), 300, 1500, 612, .9, 1.2); X += G / G.std() * .28; B = bolle(n, 420, .0016, .0075, 613, 1.2); X += B / B.std() * .20; giro_dentro('cascate_verdi', satura(X * .5, 1.15), -20)
def pelo_acqua(): # four wheels on the skin of the water at a hundred and fifty an hour: a tearing hiss, a quick flutter, the drops thrown aside
    n = N_(2.6); t = np.arange(n) / SR; fr = 23 / 1.0; fl = .5 + .5 * np.sin(2 * PI * round(fr * 2.6) / 2.6 * t + .8 * np.sin(2 * PI * 3 / 2.6 * t)); X = np.zeros((2, n))
    for c in (0, 1): X[c] = rumore(n, [(260, -22), (520, -7), (1000, 0), (1900, -1), (3600, -6), (7000, -15), (12000, -30)], 621 + c) * np.clip(.62 + .42 * fl + .28 * lento(n, 9, 623 + c), .1, 1.9)
    X /= X.std(); X += due(rumore(n, [(150, -14), (300, 0), (520, -2), (900, -14), (2000, -40)], 625) * (.35 + .9 * fl ** 2)) * .42
    B = bolle(n, 900, .0009, .0042, 626, 1.0); X += B / B.std() * .34; G = grani(n, 260, (.002, .010), 1400, 6200, 628, .95, 1.3); X += G / G.std() * .30; giro_dentro('pelo_acqua', satura(X * .5, 1.25), -18)
def arcobaleno(): # a hand that runs along a row of little bars of brass, from the lowest to the highest; they go on ringing
    sec = 2.9; n = N_(sec); X = np.zeros((2, n)); g = rng(631); scala = [0, 2, 4, 7, 9]; L = [1046.5 * 2 ** ((12 * (i // 5) + scala[i % 5]) / 12) for i in range(13)]; q = .02
    for i, f in enumerate(L): m = N_(min(1.7, sec - q)); d = 1.5 * (1046.5 / f) ** .35; y = modi([f * (1 + g.uniform(-.0015, .0015)), f * 1.0045, f * 2.76, f * 5.40], [d, d * .9, d * .42, d * .16], [1, .55, .26, .07], m / SR, 632 + i, .10)[:m]; _put(X, q, y * np.minimum(1, np.arange(m) / 40), -.62 + 1.24 * i / 12, (.95 - .035 * i) * g.uniform(.82, 1.05)); q += .058 + .010 * math.sin(i * 1.3) + .0016 * i
    X = X + coda(X.mean(0), 2.0, .35, .03, .35, 64)[:, :n] * .42; X = filtro(X, 'highpass', 420); colpo('arcobaleno', satura(X / np.abs(X).max() * .8, 1.1), -17, .001, .7)
def vampa(): # a brazier that catches fire, some way ahead: the gas that takes, one soft blow, the flame that stands up and shakes
    sec = 1.15; n = N_(sec); t = np.arange(n) / SR; g = rng(641); X = due(_corpo(t, [(0, 150), (.05, 235), (.16, 165), (sec, 118)], [(0, 0), (.035, .9), (.09, 1), (.24, .22), (.5, 0), (sec, 0)], .55, .3)) * .75
    f = np.interp(t, [0, .05, .14, .38, sec], [300, 620, 1150, 560, 380])
    for c in (0, 1): y = scivola(g.normal(size=n), f, 1.1); X[c] += y / (np.abs(y).max() + 1e-9) * 1.9 * inv(t, [(0, 0), (.045, .8), (.11, 1), (.26, .46), (.6, .16), (1.0, .02), (sec, 0)]) * np.clip(1 + .42 * lento(n, 17, 642 + c), .2, 1.9)
    G = grani(n, 60, (.0015, .006), 900, 3600, 644, .8, 1.2, lambda q: np.interp(q, [0, .1, .3, .7, 1], [0, .5, 1, .7, 0])); X += G / (G.std() + 1e-9) * .035; X = X + coda(X.mean(0), .8, .7, .03, .25, 65)[:, :n] * .25; colpo('vampa', satura(X / np.percentile(np.abs(X), 99.7) * .8, 1.3), -17, .004, .3)
def cicale(): # noon among the prickly pears: one near, two farther off, each with its own pace; the wing that clicks, never a whistle
    sec = 4.4; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n))
    for k, (f, passo, p, a) in enumerate(((3950, 22, -.55, 1.0), (3450, 19, .60, .62), (4500, 27, .1, .40))): # (strokes in the whole loop: a whole number, so that it goes round)
        u = (t * passo / sec + .31 * k + .05 * lento(n, .8, 651 + k)) % 1; e = np.where(u < .62, np.sin(PI * np.clip(u / .62, 0, 1)) ** .7, 0) * np.clip(.75 + .35 * lento(n, .5, 654 + k), .05, 1.4); m = .55 + .45 * np.sign(np.sin(2 * PI * round(172 * sec) / sec * t + k)) * .8
        y = rumore(n, [(f * .45, -40), (f * .78, -12), (f, 0), (f * 1.22, -5), (f * 1.9, -20), (f * 3, -44)], 657 + k); y = y / y.std() * e * m * a; l, r = pan(p); X += np.array([y * l, y * r])
    giro_dentro('cicale', satura(X / np.percentile(np.abs(X), 99.5) * .6, 1.05), -27)
TUTTI = [cascate_verdi, pelo_acqua, arcobaleno, vampa, cicale]
