# What lives under the Desert (game/verme.js): the back that comes up under the road, the rings that ring like a lithophone of stone, the throw, the mouthful, the burp; the old machine that gathers the millet, the wings of the dragonflies.
# It is a far relation of the cockatiels: when it leaps it gives their whistle of admiration, three octaves lower.
from base import *
def _put(X, t, y, p=0., g=1.): l, r = pan(p); i = t * SR; somma(X[0], i, y * g * l); somma(X[1], i, y * g * r)
def _corpo(t, F, E, k2=.45, k3=.2): x, y = zip(*F); p = fase(np.interp(t, x, y)); return (np.sin(p) + k2 * np.sin(2 * p) + k3 * np.sin(3 * p)) * inv(t, E)
def _gola(t, P, V, F, arm=26, calo=.75, ruvido=0., seme=1): # a big throat: P (seconds, Hz), V (seconds, strength), F = [(tone, width, strength)]
    n = len(t); s, f = zip(*P); lf = np.interp(t, s, np.log2(f)); k = N_(.05) | 1; h = np.hanning(k); lf = np.convolve(np.pad(lf, k // 2, 'edge'), h / h.sum(), 'valid')[:n]; f = 2 ** lf * (1 + .006 * lento(n, 9, seme, 2) + ruvido * .03 * lento(n, 45, seme + 1, 12)); p = fase(f); x = np.zeros(n); a = inv(t, V)
    for h in range(1, arm + 1): q = f * h; x += np.sin(h * p + h * h * .5) * (.10 + sum(c / (1 + ((q - b) / w) ** 2) for b, w, c in F)) * h ** -calo * a ** (1 + .10 * h) * (q < 9000)
    return x / (np.abs(x).max() + 1e-9)
def _sabbia(n, seme, E, P=((180, -14), (420, -3), (900, 0), (2200, -3), (5000, -12), (11000, -28)), mosso=.4): return np.array([rumore(n, list(P), seme + c) * np.clip(1 + mosso * lento(n, 9, seme + 4 + c), .1, 2.3) for c in (0, 1)]) * E
def verme_sorge(): # the road swells: the rumble, the rings that come up one after the other towards the head, the sand that runs off, and a yawn
    sec = 3.1; n = N_(sec); t = np.arange(n) / SR; X = due(_corpo(t, [(0, 58), (.5, 84), (1.1, 96), (2.0, 74), (sec, 62)], [(0, 0), (.10, .7), (.7, 1), (1.5, .55), (2.4, .10), (sec, 0)], .75, .6)) * (1 + .30 * np.sin(2 * PI * 13 * t)) * .62
    X += _sabbia(n, 401, inv(t, [(0, 0), (.08, .35), (.6, 1), (1.1, .85), (2.0, .30), (2.8, .05), (sec, 0)])) * .55; G = grani(n, 620, (.003, .016), 500, 3600, 407, .9, 1.4, lambda k: np.interp(k, [0, .1, .3, .6, .9, 1], [0, .6, 1, .6, .1, 0])); X += G / (G.std() + 1e-9) * .10
    for k in range(11): q = .10 + .088 * k; f = 118 * 2 ** ([0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24][k] / 12); _put(X, q, modi([f, f * 2.76, f * 5.1, f * 8.3], [.34, .22, .12, .07], [1, .55, .32, .18], .6, 410 + k, .4)[:N_(.6)], -.5 + .1 * k, .46)
    y = _gola(t, [(0, 92), (.95, 96), (1.35, 150), (1.75, 172), (2.35, 104), (sec, 88)], [(0, 0), (.95, 0), (1.25, .7), (1.7, 1), (2.15, .6), (2.6, 0), (sec, 0)], [(330, 110, 1), (700, 160, .55), (1500, 350, .16)], 24, .8, .5, 421); X += coda(y, 1.6, .7, .03, .35, 41)[:, :n] * .40
    colpo('verme_sorge', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.35), -13, .004, .5)
def verme_scaglia(): # the wheels pass over a ring: one key of stone (A 220 at rate 1)
    sec = .72; n = N_(sec); x = modi([220, 220 * 2.01, 220 * 2.76, 220 * 5.4, 220 * 8.9], [.42, .30, .20, .10, .05], [1, .42, .55, .26, .14], sec, 431, .5)[:n]; t = np.arange(n) / SR; x += _corpo(t, [(0, 190), (.04, 118), (sec, 104)], [(0, 0), (.002, .55), (.07, .18), (.14, 0), (sec, 0)], .5, .3)
    X = coda(x, .8, .6, .012, .25, 42)[:, :n]; X += grani(n, 900, (.002, .008), 700, 3800, 432, .6, 1.2, lambda q: np.interp(q, [0, .03, .12, .25, 1], [.4, 1, .3, 0, 0])) * .18; colpo('verme_scaglia', satura(X / np.abs(X).max() * .8, 1.15), -17, .0008, .22)
def verme_lancio(): # «hop!»: the neck pushes, the air opens, a big cheerful grunt
    sec = 1.9; n = N_(sec); t = np.arange(n) / SR; g = rng(441); X = due(_corpo(t, [(0, 78), (.10, 120), (.26, 205), (.5, 170), (sec, 150)], [(0, 0), (.02, .7), (.18, 1), (.38, .25), (.6, 0), (sec, 0)], .6, .4)) * .8
    E = inv(t, [(0, 0), (.06, .30), (.24, 1), (.55, .55), (1.1, .15), (1.6, 0), (sec, 0)])
    for c in (0, 1): w = scivola(g.normal(size=n), np.interp(t, [0, .22, .6, 1.5, sec], [380, 1700 + 200 * c, 1150, 600, 600]), .8); X[c] += w / np.abs(w).max() * E * .62
    y = _gola(t, [(0, 128), (.05, 138), (.20, 262), (.34, 236), (sec, 200)], [(0, 0), (.03, .5), (.12, 1), (.24, .8), (.40, 0), (sec, 0)], [(480, 160, 1), (980, 230, .6), (2300, 500, .16)], 22, .7, .35, 443); X += coda(y, 1.3, .6, .03, .3, 43)[:, :n] * .50
    X += _sabbia(n, 445, inv(t, [(0, 0), (.15, .1), (.40, .5), (.9, .25), (1.6, 0), (sec, 0)])) * .28; colpo('verme_lancio', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.3), -14, .002, .35)
def verme_scia(): # something large swims by under the sand, from left to right
    sec = 2.9; n = N_(sec); t = np.arange(n) / SR; colpi = np.clip(.45 + .75 * np.sin(2 * PI * 2.1 * t - .8), .08, 1.3); E = inv(t, [(0, 0), (.35, .6), (1.1, 1), (1.9, .7), (2.6, .1), (sec, 0)]); p = np.interp(t, [0, sec], [-.85, .8]); S = _sabbia(n, 451, E * colpi, ((140, -10), (320, 0), (700, -1), (1500, -5), (3600, -14), (9000, -32)), .3)
    b = _corpo(t, [(0, 62), (1.1, 92), (2.0, 82), (sec, 60)], [(0, 0), (.4, .6), (1.1, 1), (1.9, .6), (2.7, 0), (sec, 0)], .8, .65) * colpi; X = np.array([(S[0] * .8 + b * .55) * np.sqrt((1 - p) / 2) * 1.3, (S[1] * .8 + b * .55) * np.sqrt((1 + p) / 2) * 1.3])
    G = grani(n, 300, (.004, .02), 400, 2400, 455, .7, 1.4, lambda k: np.interp(k, [0, .2, .45, .8, 1], [0, .5, 1, .3, 0])); X += G / (G.std() + 1e-9) * .06; colpo('verme_scia', satura(X / np.percentile(np.abs(X), 99.6) * .8, 1.35), -15, .01, .4)
def verme_sotto(): # the same, that goes on: two strokes, then again
    sec = 2.0; n = N_(sec); t = np.arange(n) / SR; c = np.clip(.62 + .42 * np.sin(2 * PI * t * 2 / sec) + .14 * np.sin(2 * PI * t * 5 / sec + 1), .1, 1.4); X = _sabbia(n, 461, c, ((120, -12), (300, -1), (620, 0), (1300, -5), (3200, -15), (8000, -34)), .25) * .6
    q = 2 * PI * 76 * t; X += due((np.sin(q) + .7 * np.sin(2 * q + .4) + .5 * np.sin(3 * q + 1.1) + .28 * np.sin(4 * q + 2)) * c * (1 + .22 * np.sin(2 * PI * 12 * t))) * .26; G = grani(n, 260, (.004, .018), 400, 2200, 465, .8, 1.3); X += G / (G.std() + 1e-9) * .05; giro('verme_sotto', satura(X / np.percentile(np.abs(X), 99.5) * .8, 1.3), -19)
def verme_esce(): # out of the dune: the blow, the fountain of sand that goes up and rains down, and the whistle of admiration of all cockatiels, three octaves lower
    sec = 3.7; n = N_(sec); t = np.arange(n) / SR; X = due(_corpo(t, [(0, 150), (.05, 92), (.3, 58), (1.2, 66), (sec, 60)], [(0, 0), (.004, 1), (.25, .85), (.9, .30), (1.9, .05), (sec, 0)], .7, .5)) * .85
    X += _sabbia(n, 471, inv(t, [(0, 0), (.01, 1), (.14, .85), (.5, .55), (1.2, .30), (1.9, .34), (2.7, .12), (3.4, 0), (sec, 0)]), ((160, -12), (380, -2), (1000, 0), (2600, -3), (6000, -12), (12000, -26))) * .62; G = grani(n, 760, (.002, .014), 600, 4800, 475, .95, 1.4, lambda k: np.interp(k, [0, .03, .2, .5, .8, 1], [.6, 1, .6, .7, .15, 0])); X += G / (G.std() + 1e-9) * .10
    y = _gola(t, [(0, 150), (.42, 150), (.80, 345), (.98, 372), (1.10, 205), (1.30, 232), (1.56, 300), (1.80, 262), (2.25, 128), (sec, 118)], [(0, 0), (.40, 0), (.55, .75), (.86, 1), (1.00, .22), (1.12, .30), (1.36, .95), (1.70, 1), (2.05, .6), (2.42, 0), (sec, 0)], [(360, 130, 1), (760, 200, .60), (1650, 400, .20)], 24, .8, .28, 477)
    X += coda(y, 2.3, .6, .05, .48, 44)[:, :n] * .92; colpo('verme_esce', satura(X / np.percentile(np.abs(X), 99.7) * .8, 1.3), -12.5, .001, .6)
def verme_gnam(): # the twelve leaves of its mouth shut one after the other, the old iron crunches, the horn goes down the throat, and then «glup»
    sec = 2.1; n = N_(sec); t = np.arange(n) / SR; g = rng(481); X = due(_corpo(t, [(0, 210), (.04, 120), (.18, 70), (sec, 62)], [(0, 0), (.003, 1), (.14, .7), (.38, 0), (sec, 0)], .65, .45))
    for k in range(12): _put(X, .004 + k * .011, modi([330 + 26 * k, 905 + 40 * k, 1720, 2900], [.12, .08, .05, .03], [1, .7, .4, .25], .25, 482 + k, .6)[:N_(.25)], (-1) ** k * .5, .38)
    for q, a in ((.20, 1), (.33, .8), (.47, .62)): _put(X, q, modi([g.uniform(260, 330), g.uniform(430, 560), g.uniform(690, 930), g.uniform(1150, 1500), g.uniform(1900, 2600)], [.16, .13, .10, .07, .05], [1, .9, .8, .55, .4], .4, int(490 + q * 100), .7)[:N_(.4)], g.uniform(-.3, .3), .52 * a); _put(X, q, filtro(g.normal(size=N_(.14)), 'band', (500, 3000), 1) * np.exp(-np.arange(N_(.14)) / SR * 30), 0, .16 * a)
    m = N_(.62); s = np.arange(m) / SR; c = np.zeros(m); q = fase(np.interp(s, [0, .2, .62], [392, 360, 175]))
    for h in range(1, 9): c += np.sin(h * q) * h ** -.9 * np.exp(-((h * 392 - 700) / 800) ** 2)
    _put(X, .42, filtro(c * inv(s, [(0, 0), (.03, 1), (.3, .6), (.58, 0), (.62, 0)]), 'low', 1100, 1), 0, .34)
    m = N_(.55); s = np.arange(m) / SR; q = fase(np.interp(s, [0, .07, .16, .24, .55], [170, 420, 150, 96, 90])); _put(X, 1.10, (np.sin(q) + .45 * np.sin(2 * q) + .2 * np.sin(3 * q)) * inv(s, [(0, 0), (.02, .8), (.08, 1), (.18, .8), (.32, 0), (.55, 0)]), 0, 1.0)
    for k in range(5): b = bolla(.0055 + .0016 * k, 1, .2); _put(X, 1.26 + .055 * k, b / np.abs(b).max(), (-1) ** k * .25, .26)
    X = X + coda(X.mean(0), 1.1, .6, .02, .25, 45)[:, :n] * .3; colpo('verme_gnam', satura(X / np.abs(X).max() * .9, 1.15), -15, .0008, .35)
def verme_rutto(): # «burp!», and the canyon that answers politely
    sec = 2.0; n = N_(sec); t = np.arange(n) / SR; y = _gola(t, [(0, 88), (.08, 112), (.30, 102), (.55, 84), (.70, 66), (sec, 62)], [(0, 0), (.025, .9), (.12, 1), (.42, .85), (.62, .45), (.74, 0), (sec, 0)], [(430, 120, 1), (820, 180, .75), (1900, 420, .22)], 30, .62, 1.6, 501) * np.clip(1 + .55 * np.sin(2 * PI * 27 * t + 1.5 * lento(n, 6, 502)) + .3 * lento(n, 60, 503, 20), .05, 2)
    b = np.zeros((2, n))
    for k in range(7): z = bolla(.006 + .0012 * k, 1, .15); _put(b, .05 + .075 * k, z / np.abs(z).max(), (-1) ** k * .3, .16)
    X = coda(y / np.abs(y).max(), 1.9, .55, .06, .40, 46)[:, :n] + b; m = n - N_(.48); e = filtro(y / np.abs(y).max(), 'low', 900, 1)[:m]; _put(X, .48, e, .7, .22); X[:, -N_(.2):] *= np.linspace(1, 0, N_(.2)); colpo('verme_rutto', satura(X / np.percentile(np.abs(X), 99.7) * .8, 1.35), -14, .003, .4)
def mietitrice(): # the machine at work: three strokes of steam, the chains, the reel that beats the millet, and the fourth stroke that is always a little late
    sec = 2.4; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); g = rng(511)
    for k in range(8):
        q = k * sec / 8 + (.028 if k % 4 == 3 else 0); m = N_(.34); s = np.arange(m) / SR; w = [1, .72, .88, .66][k % 4]; _put(X, q, _corpo(s, [(0, 230), (.03, 158), (.34, 128)], [(0, 0), (.006, 1), (.09, .45), (.22, 0), (.34, 0)], .6, .4) * w, [-.2, .2][k % 2], .62); y = scivola(g.normal(size=m), np.interp(s, [0, .05, .34], [820, 1700, 700]), .8) * inv(s, [(0, 0), (.02, 1), (.09, .45), (.28, 0), (.34, 0)]); _put(X, q + .045, y / np.abs(y).max() * w, [.35, -.35][k % 2], .34)
        _put(X, q + .15, modi([640 + 50 * (k % 3), 1120, 1830], [.10, .07, .05], [1, .6, .4], .2, 515 + k, .5)[:N_(.2)], [.5, -.4, .1][k % 3], .16)
    for k in range(24): _put(X, k * sec / 24, modi([980 + 60 * (k % 4), 1650, 2700], [.05, .035, .025], [1, .6, .3], .1, 530 + k, .4)[:N_(.1)], -.6 + .05 * k, .07)
    X += _sabbia(n, 540, 1, ((200, -12), (600, 0), (1600, -3), (4000, -14), (9000, -32)), .3) * .09; giro('mietitrice', satura(X / np.percentile(np.abs(X), 99.5) * .8, 1.2), -19)
def mietitrice_corno(): # its whistle: two short blows, rather worried
    sec = 1.35; n = N_(sec); t = np.arange(n) / SR; g = rng(551); x = np.zeros(n)
    for q, d, a in ((0, .24, .9), (.33, .52, 1)):
        s = t - q; e = np.interp(s, [0, .025, d * .8, d, d + .05], [0, 1, .9, .5, 0], left=0, right=0) * a
        for f, k in ((466.2, 1), (587.3, .85), (698.5, .7)): p = fase(f * np.interp(s, [0, .05, d, d + .06], [.93, 1, 1.004, .95])); x += (np.sin(p) + .42 * np.sin(2 * p) + .20 * np.sin(3 * p) + .1 * np.sin(4 * p)) * k * e
        w = filtro(g.normal(size=n), 'band', (900, 3600), 1); x += w / np.abs(w).max() * e * .5
    X = coda(x / np.abs(x).max(), 1.7, .6, .05, .35, 47)[:, :n]; colpo('mietitrice_corno', satura(X / np.percentile(np.abs(X), 99.7) * .8, 1.2), -16, .003, .35)
def libellula(): # four wings of glass, nine beats a second
    sec = 2.0; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n))
    for c, d in ((0, 0.), (1, .9)):
        b = 2 * PI * 18 * t / sec * 1.0 + d; a = np.clip(.5 + .5 * np.sin(b), 0, 1) ** 2.2 + .55 * np.clip(.5 + .5 * np.sin(b + 2.1), 0, 1) ** 2.2; q = 2 * PI * 118 * t
        X[c] = rumore(n, [(150, -14), (340, -2), (760, 0), (1700, -5), (4200, -16), (9000, -34)], 561 + c) * a * .55 + sum(np.sin(h * q + h * d) * h ** -.55 * (.35 + np.exp(-((h * 118 - 520) / 260) ** 2)) for h in range(1, 12)) * (.25 + .75 * a) * .16
    giro('libellula', satura(X / np.percentile(np.abs(X), 99.5) * .8, 1.15), -20)
TUTTI = [verme_sorge, verme_scaglia, verme_lancio, verme_scia, verme_sotto, verme_esce, verme_gnam, verme_rutto, mietitrice, mietitrice_corno, libellula]
