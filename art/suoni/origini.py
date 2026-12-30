# The sounds of «Da Zero a Noi»: the steps of the giants, the thread of DNA between their hands, the egg that opens, the little man who is born
from base import *
def passo_gigante(): # a foot as big as a house comes down on the savannah: the blow, the ground that answers, small stones that jump
    n = N_(1.7); t = np.arange(n) / SR; r = rng(41); p = fase(46 + 62 * np.exp(-t * 15)); x = np.sin(p) * np.exp(-t * 5.2) + .5 * np.sin(2 * p + .3) * np.exp(-t * 7.5) + .3 * np.sin(3 * p) * np.exp(-t * 10); x = satura(x, 2.6)
    x += filtro(r.normal(size=n), 'band', (90, 420), 1) * np.exp(-t * 7) * 1.1 + filtro(r.normal(size=n), 'band', (500, 1800), 1) * np.exp(-t * 32) * .5
    y = coda(x, 1.6, .75, .018, .24, 12); G = grani(n, 34, (.015, .05), 700, 3200, 5, .8, 2.2, lambda k: (k > .05) * math.exp(-(k - .05) * 6.5)); y[:, :n] += G / (np.abs(G).max() + 1e-9) * .16; colpo('passo_gigante', y, -13, .0008, .5)
def filo(): # the double thread is drawn from one hand to the other: a tone of light that climbs, and its steps that light up one by one
    n = N_(3.0); t = np.arange(n) / SR; k = t / 3.0; a = inv(t, [(0, 0), (.25, .5), (1.6, 1), (2.3, .7), (3.0, 0)]); L = np.zeros((2, n))
    for q, (m, g, d) in enumerate([(1, 1, .0), (1.5, .55, .9), (2, .5, 1.9), (3, .25, 2.6), (4.02, .14, .4)]): f = 246.9 * m * 2 ** (np.sin(np.minimum(1, k * 1.25) * PI / 2) * 7 / 12) * (1 + .003 * np.sin(2 * PI * (4.3 + q * .4) * t + d)); w = np.sin(fase(f) + d); c, s = pan(.7 * math.sin(q * 2.1)); L += np.array([c * w, s * w]) * g * (.8 + .2 * np.sin(2 * PI * (5.1 + q) * t + d))
    L *= a * .32; S = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24]
    for i, st in enumerate(S): f = 493.9 * 2 ** (st / 12); w = modi([f, f * 2.01, f * 3.98], [.9, .5, .25], [1, .3, .12], 1.0, i, .04); c, s = pan(-.65 + 1.3 * i / (len(S) - 1)); j = N_(.28 + i * .175); m = min(len(w), n - j); L[0, j:j + m] += w[:m] * c * .5; L[1, j:j + m] += w[:m] * s * .5
    y = np.array([coda(L[c], 1.8, .35, .02, .34, 20 + c)[c] for c in (0, 1)]); colpo('filo', y, -17, .01, .6)
def crepa(r, a=1): # one crack of the shell
    n = N_(.09); t = np.arange(n) / SR; x = filtro(r.normal(size=n), 'band', (1100, 7000), 1) * np.exp(-t * r.uniform(90, 170)) + modi([r.uniform(850, 1150), r.uniform(1700, 2300), r.uniform(3200, 4100)], [.05, .035, .02], [1, .8, .5], .09, 3, .3) * .8; return x * a
def guscio(): # somebody knocks from the inside: small cracks that become a long one
    n = N_(1.15); X = np.zeros((2, n)); r = rng(17)
    for i, (d, a) in enumerate([(0, .55), (.20, .42), (.42, .75), (.60, .5), (.66, .6), (.71, .7), (.755, .85), (.79, 1), (.82, .9)]): w = crepa(r, a); j = N_(d); c, s = pan(r.uniform(-.4, .4)); X[0, j:j + len(w)] += w * c; X[1, j:j + len(w)] += w * s
    colpo('guscio', np.array([coda(X[c], .5, .3, .008, .14, 31 + c)[c] for c in (0, 1)]), -15, .0004, .2)
def guscio_via(): # the shell opens: one clear crack, a breath of warm air, two halves that rock on the ground
    n = N_(1.5); X = np.zeros((2, n)); r = rng(23); t = np.arange(n) / SR
    for d, a in ((0, 1.2), (.014, 1), (.033, .8)): w = crepa(r, a); j = N_(d); X[:, j:j + len(w)] += w * .75
    q = N_(.22); p = fase(330 + 420 * np.exp(-np.arange(q) / SR * 26)); X[:, :q] += np.sin(p) * np.exp(-np.arange(q) / SR * 24) * .7
    X += rumore(n, [(150, -30), (500, -4), (1400, 0), (4000, -18)], 3) * inv(t, [(0, 0), (.05, .16), (.3, .07), (.8, 0), (1.5, 0)])
    for lato, d0, f in ((-.55, .30, 1), (.55, .36, 1.13)):
        d, g = d0, .5
        for i in range(8): w = modi([980 * f, 2110 * f, 3650 * f], [.07, .045, .025], [1, .6, .35], .12, 40 + i, .25) * g; j = N_(d); c, s = pan(lato); m = min(len(w), n - j); X[0, j:j + m] += w[:m] * c; X[1, j:j + m] += w[:m] * s; d += .13 * .84 ** i; g *= .78
    colpo('guscio_via', np.array([coda(X[c], .7, .35, .01, .18, 51 + c)[c] for c in (0, 1)]), -14, .0003, .3)
def nascita(): # a warm little welcome of our own: a soft chord that opens and five wooden notes that go up and look back
    n = N_(3.4); t = np.arange(n) / SR; L = np.zeros((2, n)); B = 261.63
    for q, st in enumerate((-12, -5, 0, 4, 9)): f = B * 2 ** (st / 12) * (1 + .0028 * np.sin(2 * PI * (4.6 + .3 * q) * t + q)); p = fase(f); w = (np.sin(p) + .42 * np.sin(2 * p + .6) + .18 * np.sin(3 * p)) * inv(t, [(0, 0), (.06 + .09 * q, .1), (.75 + .06 * q, 1), (2.1, .72), (3.4, 0)]); c, s = pan(-.6 + .3 * q); L += np.array([c * w, s * w]) * .15
    for d, st, a, s in ((.10, 0, .7, .8), (.30, 4, .75, .8), (.50, 9, .8, .9), (.70, 16, 1, 1.2), (1.06, 14, .85, 1.9)): f = B * 2 * 2 ** (st / 12); w = modi([f, f * 2, f * 3.93, f * 9.2], [s, s * .45, s * .22, .06], [1, .28, .14, .05], s, 2, .05) * a * .62; j = N_(d); m = min(len(w), n - j); L[:, j:j + m] += w[:m]
    y = np.array([coda(L[c], 1.7, .45, .025, .30, 61 + c)[c] for c in (0, 1)]); colpo('nascita', y, -15, .004, .7)
TUTTI = [passo_gigante, filo, guscio, guscio_via, nascita]
