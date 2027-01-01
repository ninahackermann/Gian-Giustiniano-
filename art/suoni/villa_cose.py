# The things one runs into in the villa: the great fan of silver, the tins of the pantry, the potion that makes one small, the false ghosts and the one who laughs at them;
# and the two swans of the Isola, that take off with the kart.
from base import *
from animali import voce
def _metti(X, t, y, p):
    g = pan(p); i = N_(t); y = y[:X.shape[1] - i]; X[0, i:i + len(y)] += y * g[0]; X[1, i:i + len(y)] += y * g[1]
def posate(): # fourteen knives, forks and spoons shut like a fan: each rings on its own, from one side to the other, and at the end all of them together
    sec = 1.25; n = N_(sec); X = np.zeros((2, n)); r = rng(21)
    for i in range(14):
        q = i / 13; t = .30 * q ** .8 + .006 * r.random(); f = 1180 * 2 ** (r.random() * 1.15); _metti(X, t, modi([f * .5, f, f * 2.72, f * 5.2], [.16, .36, .20, .09], [.55, .8, .42, .22], .55, 30 + i, .10) * (.34 + .22 * q), -.8 + 1.6 * q)
    m = N_(.36); a = np.arange(m) / m; w = norma(scivola(r.normal(size=m), 1500 * 2 ** (1.7 * a), 3.2)) * np.sin(PI * a) ** 1.2; _metti(X, .02, w * .16, 0)
    _metti(X, .325, modi([318, 640, 1120, 1790, 2860, 4300], [.20, .24, .22, .16, .11, .07], [.6, 1, .8, .55, .35, .2], .7, 9, .35) * .62, 0)
    z = coda(X.mean(0), 1.0, .35, .014, .22); z[:, :n] = z[:, :n] * .7 + X; colpo('posate', z, -16, .0006, .3)
def latta(): # one tin that is hit: its thin wall, and the peas that jump inside
    sec = .42; n = N_(sec); x = np.zeros(n); r = rng(5); somma(x, 0, modi([392, 735, 1190, 1810, 2640, 3720], [.11, .095, .07, .05, .035, .022], [.75, 1, .8, .5, .32, .18], .26, 4, .55))
    for i in range(7): f = 1500 * 2 ** (r.random() * .9); somma(x, N_(.045 + .032 * i + .012 * r.random()), modi([f, f * 1.63, 760], [.018, .012, .03], [.5, .3, .35], .05, 40 + i, .3) * .34 * .78 ** i)
    colpo('latta', coda(x, .45, .45, .007, .14), -17, .0006, .12)
def rimpicciolisce(): # the big voice slides down with a wobble, bubbles come up, and at the end two tiny notes: somebody is very small now
    sec = 1.35; n = N_(sec); t = np.arange(n) / SR; f = np.interp(t, [0, .10, .78, 1.35], [620, 980, 250, 240]) * (1 + .055 * np.sin(2 * PI * 13 * t)); p = fase(f); x = (np.sin(p) + .42 * np.sin(2 * p) + .16 * np.sin(3 * p)) * inv(t, [(0, 0), (.04, .9), (.55, .8), (.84, 0), (1.35, 0)]) * .55
    r = rng(17)
    for i in range(11): somma(x, N_(.08 + .075 * i + .03 * r.random()), bolla(.0026 + .0045 * r.random(), .9, .35) * (.30 + .25 * r.random()))
    for d, k in ((.90, 1245), (1.03, 1661)): m = N_(.16); a = np.arange(m) / SR; somma(x, N_(d), np.sin(2 * PI * k * a * (1 + .25 * a)) * np.exp(-a * 26) * .5)
    colpo('rimpicciolisce', coda(x, .9, .4, .012, .20), -16, .003, .25)
def risatina(): # the ghost who laughs under the sheet: «hi hi hi hi», light, and a breath at the end
    sec = 1.15; n = N_(sec); t = np.arange(n) / SR; f = np.full(n, 470.); e = np.zeros(n)
    for i, (d, k, v) in enumerate(((.02, 640, .8), (.17, 700, 1), (.32, 655, .95), (.47, 600, .85), (.62, 560, .7), (.78, 500, .5))):
        a, b = N_(d), N_(d + .125); q = np.linspace(0, 1, b - a); f[a:b] = k * (1.10 - .22 * q); e[a:b] = np.sin(PI * np.minimum(1, q * 1.05)) ** .7 * v
    x = voce(f, sec, [(330, 130, 1), (900, 260, .40), (2250, 420, .22), (3100, 500, .10)], 12, .9, .3, e, .10, 6); w = scivola(rng(8).normal(size=n), np.interp(t, [0, .9, 1.15], [1500, 1500, 800]), 1.6); x += w / w.std() * .05 * inv(t, [(0, 0), (.86, 0), (.95, 1), (1.15, 0)]); colpo('risatina', coda(x, 1.5, .4, .02, .30), -18, .004, .4)
def smascherato(): # the sheet is pulled away: a gust of cloth, and the whole room that claps its hands once
    sec = .9; n = N_(sec); t = np.arange(n) / SR; w = scivola(rng(3).normal(size=n), np.interp(t, [0, .16, .5, .9], [420, 1700, 900, 380]), 1.1) * inv(t, [(0, 0), (.05, .6), (.15, 1), (.28, .35), (.38, .7), (.9, 0)]) * np.clip(1 + .6 * lento(n, 34, 6), .1, 2.2); colpo('smascherato', coda(norma(w) * .5, .8, .5, .015, .2), -17, .003, .25)
def cigno_coppia(): # two swans call each other: a soft low trumpet, and the other one answers higher
    sec = 2.4; n = N_(sec); X = np.zeros((2, n))
    for d, dur, P, v, p, s in ((.02, .46, [(0, 395), (.10, 470), (.34, 452), (.46, 372)], 1, -.45, 3), (.62, .34, [(0, 410), (.08, 500), (.26, 470), (.34, 400)], .8, -.45, 4), (1.10, .50, [(0, 480), (.12, 590), (.38, 560), (.50, 455)], .95, .45, 5), (1.72, .32, [(0, 470), (.08, 575), (.24, 540), (.32, 460)], .7, .45, 6)):
        m = N_(dur); t = np.arange(m) / SR; f = inv(t, P); e = np.sin(PI * np.linspace(0, 1, m)) ** .55; _metti(X, d, voce(f, dur, [(560, 190, 1), (1150, 300, .62), (2300, 520, .22)], 16, .85, .75, e, .05, s) * v * .5, p)
    z = coda(X.mean(0), 1.8, .5, .04, .26); z[:, :n] = z[:, :n] * .8 + X; colpo('cigno_coppia', z, -19, .006, .5)
def cigno_ali(): # four strokes of great wings, close: the air that sings in the feathers
    sec = 1.9; n = N_(sec); X = np.zeros((2, n)); r = rng(12)
    for i in range(4):
        d = .04 + i * .43; m = N_(.36); q = np.arange(m) / m; w = norma(scivola(r.normal(size=m), 360 + 420 * np.sin(PI * q) ** 1.5, 2.2)) * np.sin(PI * q) ** 2 * .6; t = np.arange(m) / SR; w += np.sin(2 * PI * np.cumsum(520 + 90 * np.sin(PI * q)) / SR) * np.sin(PI * q) ** 3 * .16; _metti(X, d, w * (1 - .1 * i), .25 * (-1) ** i)
        _metti(X, d + .05, modi([150, 262, 420], [.07, .05, .035], [.8, .6, .35], .12, 50 + i, .5) * .30, 0)
    z = coda(X.mean(0), .7, .5, .015, .14); z[:, :n] = z[:, :n] * .8 + X; colpo('cigno_ali', z, -20, .006, .25)
TUTTI = [posate, latta, rimpicciolisce, risatina, smascherato, cigno_coppia, cigno_ali]
if __name__ == '__main__':
    for f in TUTTI: f()
    import piste; piste.scrivi()
