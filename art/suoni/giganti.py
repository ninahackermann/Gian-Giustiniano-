# The two giants of Rome (game/roma_vivo.js). The bronze she-wolf turns her head, the two golden chicks under her ask for their food; the marble mouth opens, breathes on whoever goes in, and shuts again behind.
from base import *
from fuga import _put, _corpo
from animali import voce
BRONZO = [(312, .9, .5), (548, .8, .7), (871, .7, 1), (1239, .55, .9), (1762, .42, .7), (2410, .30, .5), (3320, .22, .35)] # what the hollow gold of a chick as tall as a house answers
def pulli_oro(): # «pio, pio, pio»: a chick's call, as low as its size wants it, and the metal that rings with it
    sec = 1.55; n = N_(sec); x = np.zeros(n); g = rng(701)
    for q, f, d, a in ((.02, 1.00, .15, .72), (.27, 1.05, .15, .82), (.51, 1.12, .17, .95), (.80, 1.22, .24, 1.0)):
        m = N_(d); t = np.arange(m) / SR; u = t / d; p = 1180 * f * (1 + .34 * np.sin(PI * np.clip(u * 1.15, 0, 1)) - .22 * u) * (1 + .010 * np.sin(2 * PI * 31 * t)); h = fase(p); y = (np.sin(h) + .42 * np.sin(2 * h + .4) + .20 * np.sin(3 * h) + .09 * np.sin(4 * h)) * np.sin(PI * np.clip(u, 0, 1)) ** .55; y += filtro(g.normal(size=m), 'bandpass', (1400, 4200)) * .10 * np.sin(PI * u); i = N_(q); x[i:i + m] += y * a
    r = np.zeros(N_(.9)); t = np.arange(len(r)) / SR
    for f, d, a in BRONZO: r += a * np.sin(2 * PI * f * t) * np.exp(-6.91 * t / d)
    w = sg.fftconvolve(x, r)[:n]; w /= np.abs(w).max(); x = x / np.abs(x).max() * .62 + w * .60; X = due(x) + coda(x, 1.1, .5, .022, .35, 71)[:, :n] * .30; colpo('pulli_oro', satura(X / np.abs(X).max() * .85, 1.25), -17, .002, .35)
def lupa_gira(): # forty metres of bronze that turn their head: a bow drawn slowly on the rim of a bell, a shiver of the metal, two creaks
    sec = 2.1; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); e = inv(t, [(0, 0), (.25, .55), (.75, 1), (1.25, .8), (1.75, .2), (sec, 0)]); g = rng(711)
    for k, (f, a) in enumerate(((208, .6), (313, 1), (497, .95), (745, .7), (1056, .45), (1442, .24))): y = np.sin(fase(f * (1 + .012 * np.sin(2 * PI * .7 * t + k) + .05 * (e - .5)))) * (1 + .45 * np.sin(2 * PI * (5.2 + .6 * k) * t + k)) * a * e ** (1 + .25 * k); l, r = pan((-.4, .4, -.15, .25, -.3, .3)[k]); X += np.array([y * l, y * r])
    c = scivola(np.sign(np.sin(fase(np.interp(t, [0, .4, .9, 1.5, sec], [38, 62, 47, 70, 30])))) * (1 + .3 * g.normal(size=n)), np.interp(t, [0, .7, 1.4, sec], [420, 820, 560, 380]), 2.4); X += due(c / (np.abs(c).max() + 1e-9) * e ** 1.5) * .55
    X = X + coda(X.mean(0), 1.6, .6, .03, .35, 72)[:, :n] * .3; colpo('lupa_gira', satura(X / np.percentile(np.abs(X), 99.8) * .8, 1.35), -19, .02, .5)
def _striscia(t, e, seme, f=1.): # stone that drags on stone: it catches and lets go, a hundred times a second, never the same
    n = len(t); g = rng(seme); s = np.zeros(n); q = 0.
    while q < t[-1]: i = int(q * SR); m = min(N_(g.uniform(.006, .020)), n - i); s[i:i + m] += g.normal(size=m) * np.exp(-np.arange(m) / (m * .3)) * g.uniform(.5, 1.3); q += g.uniform(.006, .021)
    x = np.zeros((2, n))
    for c in (0, 1): y = rumore(n, [(90 * f, -14), (170 * f, -3), (330 * f, 0), (620 * f, -2), (1200 * f, -8), (2600 * f, -17), (6000, -34)], seme + 1 + c) * (.55 + .45 * np.clip(1 + lento(n, 24, seme + 3 + c), 0, 3)); x[c] = y / y.std() * .5
    z = filtro(s, 'bandpass', (240 * f, 1900 * f)); return (x + due(z / (z.std() + 1e-9)) * .55) * e
def _masso(t, q, forza, seme): # a block of marble as big as a house that comes to rest
    u = np.maximum(t - q, 0); k = (t >= q) * forza; g = rng(seme); b = sum(a * np.sin(2 * PI * f * u + p) * np.exp(-u * d) for f, a, d, p in ((62, .9, 9, 0), (118, 1, 11, .4), (207, .75, 15, 1), (331, .5, 20, .2), (520, .28, 30, .7))); r = filtro(g.normal(size=len(t)), 'bandpass', (260, 1900)) * np.exp(-u * 26); return k * (b * np.minimum(1, u * 900) * .62 + r * .85)
def bocca_apre(): # the upper lip goes up: it grinds, it takes speed, it stops with a knock, and the crumbs come down
    sec = 1.5; n = N_(sec); t = np.arange(n) / SR; X = _striscia(t, inv(t, [(0, 0), (.06, .8), (.35, 1), (.78, .7), (.90, 0), (sec, 0)]), 721, 1.05) * .55; X += due(_masso(t, .86, .9, 722)) * .8
    G = grani(n, 46, (.004, .022), 500, 3200, 724, .8, 1.5, lambda q: float(.58 < q < .97) * (1 - q)); X += G / (G.std() + 1e-9) * .05; X = X + coda(X.mean(0), 1.5, .6, .025, .35, 73)[:, :n] * .32; colpo('bocca_apre', satura(X / np.percentile(np.abs(X), 99.7) * .8, 1.3), -16, .006, .35)
def bocca_fiato(): # inside the mouth: a breath two thousand years old, warm, with a low «ahh» in it that means no harm
    sec = 1.9; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); e = inv(t, [(0, 0), (.22, .55), (.60, 1), (1.05, .72), (1.55, .18), (sec, 0)]); f0 = np.interp(t, [0, .5, 1.1, sec], [88, 104, 92, 74]); h = fase(f0 * (1 + .012 * lento(n, 8, 731))); v = sum(np.sin(k * h + k) / k ** .8 for k in range(1, 22))
    FO = ((430, 5, 1.0), (760, 6, .75), (1650, 7, .30), (2500, 8, .12))
    for c in (0, 1): w = rng(733 + c).normal(size=n); X[c] = sum(filtro(w, 'bandpass', (f * (1 - 1 / q), f * (1 + 1 / q))) * a * 2.1 for f, q, a in FO) * (1 + .22 * lento(n, 7, 735 + c)) * e + sum(filtro(v, 'bandpass', (f * (1 - .8 / q), f * (1 + .8 / q))) * a for f, q, a in FO) * .55 * e ** 1.4
    X = X + coda(X.mean(0), 2.0, .7, .02, .4, 74)[:, :n] * .42; colpo('bocca_fiato', satura(X / np.percentile(np.abs(X), 99.7) * .8, 1.25), -17, .02, .5)
def bocca_chiude(): # and behind one's back it shuts
    sec = 1.5; n = N_(sec); t = np.arange(n) / SR; X = _striscia(t, inv(t, [(0, 0), (.05, .5), (.40, 1), (.55, .9), (.60, 0), (sec, 0)]), 741, .9) * .5; X += due(_masso(t, .58, 1.25, 742) + _masso(t, .735, .30, 743)); X = X + coda(X.mean(0), 1.7, .65, .03, .4, 75)[:, :n] * .40; colpo('bocca_chiude', satura(X / np.percentile(np.abs(X), 99.8) * .8, 1.3), -16, .006, .45)
TUTTI = [pulli_oro, lupa_gira, bocca_apre, bocca_fiato, bocca_chiude]
