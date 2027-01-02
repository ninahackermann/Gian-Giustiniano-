# The sea of five hundred million years ago: the wall of water one drives through, the way up and out, jellyfish as large as a room that throw the kart back, trilobites that
# snap shut, the great hunter that passes overhead and falls back in. Computed from nothing, like all the others: bubbles that ring, water that closes, shells, a throat
from base import *
from animali import voce
def _put(X, t, y, p=0, g=1): # a sound at second t, at place p (one channel or two)
    i = N_(t); y = np.atleast_2d(y); m = min(y.shape[1], X.shape[1] - i)
    if m > 0: l, r = (1, 1) if len(y) > 1 else pan(p); X[0, i:i + m] += y[0, :m] * l * g; X[1, i:i + m] += y[-1, :m] * r * g
def _norm(X, k=.80): return X / (np.percentile(np.abs(X), 99.6) + 1e-9) * k
def _liscia(t, P, sec=.014): f = np.interp(t, *zip(*P)); k = N_(sec) | 1; h = np.hanning(k); return np.convolve(np.pad(f, k // 2, 'edge'), h / h.sum(), 'valid')[:len(t)]
def _acqua(t, P, V, q=.9, seme=1): X = np.array([scivola(rng(seme + c).normal(size=len(t)), _liscia(t, P, .03), q) for c in (0, 1)]) * inv(t, V); return X / (X.std() + 1e-9) # a rush of water: where its colour goes, how strong it is
def _vuoto(f0, f1, sec, su=.55): # the hollow that closes under a thing that has gone in: a thick round note that climbs
    n = N_(sec); t = np.arange(n) / SR; p = fase(_liscia(t, [(0, f0), (sec * su, f0 * 1.12), (sec, f1)], .012)); return (np.sin(p) + .34 * np.sin(2 * p + .4) + .12 * np.sin(3 * p)) * inv(t, [(0, 0), (sec * .12, .8), (sec * .55, 1), (sec * .9, .15), (sec, 0)])

def tuffo(): # the kart goes through the wall: a slap as wide as a house, the deep blow, then everything is soft and full of bubbles
    sec = 2.2; n = N_(sec); t = np.arange(n) / SR; X = _acqua(t, [(0, 2600), (.07, 1500), (.25, 620), (.8, 380), (sec, 300)], [(0, 0), (.004, 1), (.05, .75), (.18, .34), (.5, .13), (1.3, .04), (sec, 0)], .7, 11) * .42
    p = fase(_liscia(t, [(0, 205), (.06, 150), (.26, 92), (.6, 78), (sec, 76)], .02)); X += (np.sin(p) + .62 * np.sin(2 * p + .5) + .36 * np.sin(3 * p + 1) + .18 * np.sin(5 * p)) * inv(t, [(0, 0), (.006, 1), (.10, .85), (.34, .36), (.7, .08), (1.1, 0), (sec, 0)]) * .95
    _put(X, .20, _vuoto(232, 470, .30), -.15, .62); _put(X, .47, _vuoto(310, 640, .20), .3, .34); _put(X, .66, _vuoto(270, 560, .22), -.4, .24)
    X += bolle(n, 210, .0035, .020, 12, 1.1, .6, 1.3, .9, lambda q: 0 if q < .05 else math.exp(-((q - .05) / .30) ** 1.2)) * .42; X += bolle(n, 46, .010, .026, 13, 1, .8, 1.1, .7, lambda q: 0 if q < .1 else math.exp(-(q - .1) / .34)) * .55
    colpo('mare_tuffo', satura(_norm(X), 1.3), -13, .0015, .5)
def esce(): # the nose breaks the skin of the sea: the water is dragged up, lets go, rains down again
    sec = 1.7; n = N_(sec); t = np.arange(n) / SR; X = _acqua(t, [(0, 420), (.09, 900), (.20, 2500), (.42, 3600), (sec, 4300)], [(0, 0), (.05, .30), (.17, 1), (.26, .62), (.5, .22), (1.0, .07), (sec, 0)], .8, 21) * .36
    p = fase(_liscia(t, [(0, 150), (.08, 205), (.22, 385), (sec, 420)], .02)); X += (np.sin(p) + .4 * np.sin(2 * p + .3)) * inv(t, [(0, 0), (.02, .7), (.10, .9), (.20, .35), (.30, 0), (sec, 0)]) * .55
    X += grani(n, 520, (.003, .016), 1400, 7000, 22, .9, 1.5, lambda q: 0 if q < .08 else math.exp(-((q - .20) / .26) ** 2)) * .42; X += bolle(n, 150, .0016, .0075, 23, 1, .5, 1.2, .9, lambda q: 0 if q < .22 else math.exp(-((q - .34) / .26) ** 2)) * .40
    colpo('mare_esce', satura(_norm(X), 1.15), -16, .002, .4)
def entra(): # and back in: a crown of water, the hollow, the bubbles that come up
    sec = 1.8; n = N_(sec); t = np.arange(n) / SR; X = _acqua(t, [(0, 3200), (.05, 1900), (.22, 1100), (.7, 700), (sec, 500)], [(0, 0), (.003, 1), (.06, .6), (.20, .30), (.55, .10), (1.2, .02), (sec, 0)], .7, 31) * .40
    p = fase(_liscia(t, [(0, 250), (.05, 165), (.20, 118), (sec, 104)], .015)); X += (np.sin(p) + .55 * np.sin(2 * p + .4) + .28 * np.sin(3 * p)) * inv(t, [(0, 0), (.004, 1), (.09, .55), (.24, .10), (.4, 0), (sec, 0)]) * .8
    _put(X, .13, _vuoto(285, 660, .22), .1, .70); _put(X, .36, _vuoto(380, 820, .15), -.35, .30); X += grani(n, 260, (.003, .012), 1800, 6500, 32, .9, 1.5, lambda q: math.exp(-((q - .16) / .16) ** 2)) * .36
    X += bolle(n, 190, .0022, .014, 33, 1.1, .6, 1.3, .8, lambda q: 0 if q < .10 else math.exp(-((q - .10) / .32) ** 1.2)) * .44; colpo('mare_entra', satura(_norm(X), 1.2), -15, .0015, .4)
def medusa(): # a bell of jelly three metres across takes the kart and gives it back: one soft round note, out of tune as long as it is squeezed (middle C at rate 1)
    sec = 1.5; n = N_(sec); t = np.arange(n) / SR; f0 = 261.63; x = np.zeros(n); tre = np.exp(-t * 3.4)
    for h, w, d in ((1, 1, 1.25), (2.0, .72, .90), (2.99, .46, .66), (4.02, .13, .40), (5.4, .07, .26)): p = fase(f0 * h * (1 - .30 * np.exp(-t * 17)) * (1 + .030 * tre * np.sin(2 * PI * 7.2 * t - 1.2))); x += np.sin(p + h) * w * np.exp(-6.91 * t / d * .62)
    x *= inv(t, [(0, 0), (.012, .55), (.05, .9), (.10, 1), (sec, 1)]) * (1 + .22 * tre * np.sin(2 * PI * 7.2 * t)); x += modi([416, 560, 745], [.20, .14, .10], [.34, .24, .14], sec, 41, .12)
    X = coda(x, 1.1, .55, .015, .24, 42)[:, :n]; _put(X, .01, filtro(rng(43).normal(size=N_(.10)), 'band', (380, 1700), 1) * np.exp(-T_(.10) * 46), 0, .55); X += bolle(n, 70, .003, .009, 44, 1, .6, 1.2, .8, lambda q: math.exp(-((q - .16) / .12) ** 2)) * .26
    colpo('medusa', satura(_norm(X), 1.15), -14, .002, .5)
def trilobite(): # its back shuts, plate after plate, faster and faster; then the shell on the stone, and on the walls
    sec = .50; n = N_(sec); X = np.zeros((2, n)); T, q, d = [], .0, .046
    for i in range(11): T.append(q); q += d; d *= .86
    for i, q in enumerate(T): k = 1 + .050 * i; _put(X, q, modi([980 * k, 1690 * k, 2740 * k, 4100 * k], [.030, .024, .016, .010], [.8, 1, .6, .3], .06, 51 + i, .7), -.3 + .06 * i, .40 + .05 * i)
    _put(X, T[-1] + .045, modi([402, 760, 1290, 2120, 3350], [.12, .09, .06, .035, .02], [1, .85, .6, .35, .2], .22, 63, .7), 0, 1.15); colpo('trilo_chiude', satura(_norm(X), 1.2), -16, .0005, .1)
    sec = .46; n = N_(sec); t = np.arange(n) / SR; x = modi([286, 492, 830, 1370, 2240], [.19, .15, .10, .06, .03], [1, .9, .6, .35, .2], sec, 65, .7); p = fase(np.interp(t, [0, .05, sec], [232, 158, 130])); x += np.sin(p) * inv(t, [(0, 0), (.004, .9), (.06, .5), (.16, 0), (sec, 0)])
    X = coda(x, .5, .5, .01, .16, 66)[:, :n]; X += grani(n, 160, (.002, .006), 1600, 5200, 67, .7, 1.4, lambda q: math.exp(-q * 9)) * .4; colpo('trilo_botta', satura(_norm(X), 1.25), -16, .0005, .12)
def gigante(): # twelve metres of it. It passes over one's head; it breaks the surface; it falls back
    sec = 3.6; n = N_(sec); t = np.arange(n) / SR; gonfia = inv(t, [(0, 0), (.5, .28), (1.25, .9), (1.65, 1), (2.2, .62), (3.0, .16), (sec, 0)]); ali = 1 + .42 * np.sin(2 * PI * 2.7 * t - 1)
    f = _liscia(t, [(0, 104), (.7, 122), (1.5, 156), (2.1, 131), (2.8, 98), (sec, 88)], .12) * (1 + .010 * np.sin(2 * PI * 4.6 * t)); x = voce(f, sec, [(290, 110, 1), (560, 150, .8), (980, 240, .34), (1700, 400, .10)], 26, .85, .5, gonfia ** 1.5, .010, 71)
    X = coda(x / np.abs(x).max(), 2.4, .7, .04, .46, 72)[:, :n] * .72; X += _acqua(t, [(0, 210), (.9, 360), (1.6, 700), (2.3, 380), (sec, 200)], [(0, 0), (.6, .2), (1.55, 1), (2.3, .42), (3.1, .08), (sec, 0)], .8, 73) * ali * .20
    X += bolle(n, 60, .006, .022, 74, 1.1, .7, 1.2, .9, lambda q: math.exp(-((q - .5) / .2) ** 2)) * .30; colpo('gigante_passa', satura(_norm(X), 1.25), -14, .02, .5)
    sec = 2.8; n = N_(sec); t = np.arange(n) / SR; X = _acqua(t, [(0, 260), (.16, 620), (.36, 1300), (.9, 1900), (sec, 2600)], [(0, 0), (.10, .35), (.26, 1), (.5, .72), (1.0, .30), (1.9, .08), (sec, 0)], .55, 81) * .50
    p = fase(_liscia(t, [(0, 84), (.2, 122), (.5, 92), (1.0, 70), (sec, 66)], .05)); X += (np.sin(p) + .75 * np.sin(2 * p + .6) + .5 * np.sin(3 * p + 1) + .28 * np.sin(4 * p + 2)) * inv(t, [(0, 0), (.06, .7), (.22, 1), (.5, .5), (1.0, .08), (1.5, 0), (sec, 0)]) * .62
    X += grani(n, 620, (.004, .022), 900, 6500, 82, 1, 1.6, lambda q: 0 if q < .1 else math.exp(-((q - .34) / .28) ** 2)) * .50; X += bolle(n, 170, .0018, .011, 83, 1.1, .5, 1.2, 1, lambda q: 0 if q < .25 else math.exp(-((q - .5) / .24) ** 2)) * .42
    colpo('gigante_salta', satura(_norm(X), 1.3), -13, .004, .6)
    sec = 3.4; n = N_(sec); t = np.arange(n) / SR; X = _acqua(t, [(0, 1900), (.08, 1200), (.4, 800), (1.2, 620), (2.0, 900), (sec, 700)], [(0, 0), (.006, 1), (.12, .85), (.45, .46), (1.0, .17), (1.5, .24), (2.2, .10), (sec, 0)], .5, 91) * .52
    p = fase(_liscia(t, [(0, 150), (.06, 96), (.3, 66), (sec, 60)], .02)); X += (np.sin(p) + .8 * np.sin(2 * p + .5) + .6 * np.sin(3 * p + 1) + .34 * np.sin(4 * p) + .16 * np.sin(6 * p)) * inv(t, [(0, 0), (.006, 1), (.16, .8), (.5, .22), (.9, 0), (sec, 0)]) * .8
    _put(X, .30, _vuoto(150, 330, .46), 0, .75); _put(X, .72, _vuoto(215, 450, .30), .35, .40); X += grani(n, 520, (.004, .020), 1100, 6200, 92, 1, 1.6, lambda q: math.exp(-((q - .22) / .22) ** 2)) * .42
    X += bolle(n, 190, .0025, .018, 93, 1.1, .5, 1.3, 1, lambda q: 0 if q < .08 else math.exp(-((q - .16) / .34) ** 2)) * .46; colpo('gigante_cade', satura(_norm(X), 1.35), -13, .0015, .8)
def pesce(): # the first one that walks: a wet slap of its fins, and what it thinks of whoever drives on its beach
    sec = .42; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); s = filtro(rng(101).normal(size=N_(.07)), 'band', (500, 2600), 1) * np.exp(-T_(.07) * 70); _put(X, 0, s, -.2, .5); _put(X, .07, s[::1] * .8, .2, .5)
    f = _liscia(t, [(0, 150), (.10, 172), (.20, 236), (.30, 205), (sec, 160)], .015); x = voce(f, sec, [(520, 130, 1), (1180, 200, .7), (2300, 350, .25)], 30, .7, 1.6, inv(t, [(0, 0), (.09, 0), (.11, 1), (.19, .7), (.21, .25), (.23, 1), (.33, .5), (.38, 0), (sec, 0)]), .01, 102); _put(X, 0, x / np.abs(x).max() * .8)
    colpo('pesce_verso', satura(_norm(X), 1.2), -17, .001, .06)
def fondo(): # under the sea: the weight of the water, slow; bubbles here and there; far away something answers something else. Goes round
    sec = 7.2; n = N_(sec); X = np.array([rumore(n, [(60, -18), (140, -4), (260, 0), (520, -7), (1100, -22), (2600, -44)], 111 + c) for c in (0, 1)]) * (1 + .30 * lento(n, .5, 113)) * .30
    X += bolle(n, 9, .006, .020, 114, 1, .7, 1.1, .9) * .40; X += bolle(n, 26, .0025, .006, 115, 1, .5, 1.2, .9, lambda q: .5 + .5 * math.sin(6.283 * (2 * q + .2))) * .16
    for q, f, g, k, s in ((.7, (392, 440, 415), 1.5, -.5, 116), (3.7, (330, 370, 494), 1.9, .55, 117), (5.7, (588, 524, 440), 1.1, -.1, 118)): # the answer, lost in the distance
        m = N_(g); u = np.arange(m) / SR; p = fase(_liscia(u, [(0, f[0]), (g * .5, f[1]), (g, f[2])], .2) * (1 + .006 * np.sin(2 * PI * 4.3 * u))); y = (np.sin(p) + .22 * np.sin(2 * p)) * np.sin(PI * u / g) ** 1.6; y = coda(y, 2.6, .8, .08, .9, s); y *= np.array(pan(k))[:, None] * 1.2
        for c in (0, 1): somma(X[c], N_(q), y[c][:n] * .085)
    giro_dentro('sotto_mare', satura(_norm(X), 1.15), -22)
def muro(): # the sea that stands up: it does not fall, it holds its breath, and threads of water run down its face. Goes round
    sec = 4.5; n = N_(sec); X = np.array([rumore(n, [(70, -14), (160, -3), (330, 0), (800, -3), (1800, -8), (4200, -17), (9000, -32)], 121 + c) for c in (0, 1)]) * (1 + .22 * lento(n, .8, 123)) * .30
    X += grani(n, 210, (.006, .030), 700, 4600, 124, 1, 1.5) * .26; X += bolle(n, 120, .002, .010, 125, 1.1, .5, 1.3, 1) * .20; giro_dentro('muro_mare', satura(_norm(X), 1.15), -20)
TUTTI = [tuffo, esce, entra, medusa, trilobite, gigante, pesce, fondo, muro]
