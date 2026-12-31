# The party in the villa: the hinge that has not been oiled for a century, somebody who whispers a secret, everybody who says «oh!», the Count who snores in his feather bed, his sneeze, the springs of the mattress;
# and the lost jewel (the nest): the precious egg that opens with its little music box, and the lockets that spring open one by one.
from base import *
from animali import voce, tiel
def cigolio(): # stick and slip: a train of little jerks, now slow now fast, that makes wood and iron ring
    sec = 1.75; n = N_(sec); t = np.arange(n) / SR; r = rng(8); f = inv(t, [(0, 24), (.25, 46), (.55, 33), (.85, 72), (1.15, 118), (1.35, 88), (1.7, 40)]) * (1 + .10 * lento(n, 9, 4)); fa = np.cumsum(f) / SR; k = np.flatnonzero(np.diff(np.floor(fa)) > 0); y = np.zeros(n); y[k] = (.7 + .5 * r.random(len(k))) * np.where(r.random(len(k)) < .1, 1.8, 1)
    m = f / f.mean(); x = 0
    for c, w, a in ((410, 14, .8), (690, 20, 1.), (1130, 24, .95), (1720, 26, .75), (2550, 30, .5), (3700, 30, .28)): x = x + a * norma(scivola(y, c * m ** .16, w))
    x = x * inv(t, [(0, 0), (.05, .7), (.5, .55), (.95, 1), (1.3, .9), (1.7, 0)]); colpo('cigolio', coda(satura(x / np.abs(x).max(), 1.7), 1.1, .5, .012, .26), -16, .004, .3)
def sussurro(): # psst: breath through the teeth, two or three syllables that nobody understands
    sec = 1.5; n = N_(sec); t = np.arange(n) / SR; r = rng(12); w = r.normal(size=n); X = np.zeros((2, n))
    for t0, d, f0, f1, f2, p in ((.02, .16, 5200, 6400, 0, -.7), (.24, .20, 900, 1500, 2600, -.5), (.46, .15, 1700, 1200, 3000, -.3), (.66, .17, 5600, 4600, 0, -.1), (.86, .26, 700, 1150, 2400, .2), (1.13, .30, 1400, 800, 2700, .5)):
        i, m = N_(t0), N_(d); q = np.arange(m) / m; e = np.sin(PI * q) ** .8; y = scivola(w[i:i + m], np.linspace(f0, f1, m), 3.) + (.7 * scivola(w[i:i + m], np.full(m, f2), 4.) if f2 else 0); g = pan(p); X[0, i:i + m] += y * e * g[0]; X[1, i:i + m] += y * e * g[1]
    z = coda(X.mean(0), .8, .4, .015, .26); z[:, :n] = z[:, :n] * .6 + X; colpo('sussurro', z, -21, .01, .4)
def gola(f, n, F, aria=.08, seme=1): # a small throat: a buzzing tone through its formants
    fa = fase(f); x = sum(np.sin(fa * h) * h ** -.8 for h in range(1, 24)) + aria * 6 * rng(seme).normal(size=n); return sum(a * norma(scivola(x, np.full(n, float(c)) if np.isscalar(c) else c, q)) for c, q, a in F)
def sussulto(): # oh! everybody together, breathing in
    sec = .95; n = N_(sec); X = np.zeros((2, n)); r = rng(5)
    for j in range(9):
        m = N_(r.uniform(.30, .44)); i = N_(r.uniform(0, .07)); q = np.arange(m) / m; f = r.choice([430, 510, 590, 680, 790]) * (1 + r.normal() * .04) * (1 + .16 * q); y = gola(f, m, ((720, 4, 1.), (1250, 6, .75), (2700, 8, .3)), .34, 20 + j) * np.sin(PI * q ** .7) ** .9; g = pan(r.uniform(-.8, .8)); X[0, i:i + m] += y * g[0]; X[1, i:i + m] += y * g[1]
    z = coda(X.mean(0) / np.abs(X).max(), .8, .5, .012, .24); z[:, :n] = z[:, :n] * .5 + X / np.abs(X).max() * .8; colpo('sussulto', z, -17, .004, .3)
def russo(): # rrronf… fiuuu: the breath goes in over a throat that flaps, and comes out through the beak like a small whistle
    sec = 1.72; n = N_(sec); t = np.arange(n) / SR; r = rng(14); x = np.zeros(n)
    m = N_(.74); q = np.arange(m) / m; f = np.interp(q, [0, .25, .8, 1], [150, 172, 208, 236]); y = norma(voce(f, .74, [(420, 170, 1.), (980, 260, .9), (2100, 520, .45)], 30, .75, .6, None, .30, 5)); p = fase(np.interp(q, [0, .5, 1], [21, 27, 34]) * (1 + .10 * lento(m, 22, 3))); y = y * (.22 + .78 * np.clip(.5 + .75 * np.sin(p), 0, 1) ** 1.5) * np.interp(q, [0, .10, .72, .93, 1], [0, .55, 1, .75, 0]); x[:m] += y / np.abs(y).max()
    i = N_(.86); m = N_(.80); q = np.arange(m) / m; g = tiel([(0, 1420), (.10, 1560), (.38, 1330), (.80, 960)], [(0, 0), (.09, .8), (.30, 1), (.60, .5), (.80, 0)], (1, .08, .02), .010, 6, 6)[:m]; w = norma(scivola(r.normal(size=m), np.interp(q, [0, .12, .5, 1], [1500, 1700, 1400, 1000]), 2.2)) * np.sin(PI * q ** .7) * .16; x[i:i + m] += .46 * g + w
    colpo('russo', coda(x / np.abs(x).max(), .55, .55, .012, .20), -18, .006, .15)
def etciu(): # eh… TCIÙ! a sneeze three times bigger than who does it
    sec = .82; n = N_(sec); x = np.zeros(n); r = rng(19)
    m = N_(.15); q = np.arange(m) / m; y = voce(np.interp(q, [0, 1], [620, 940]), .15, [(1150, 380, 1.), (2300, 520, .5)], 14, .9, .15, None, .35, 3); x[:m] += .50 * y / np.abs(y).max() * np.sin(PI * q ** 1.3)
    i = N_(.19); m = N_(.17); q = np.arange(m) / m; w = norma(scivola(r.normal(size=m), np.interp(q, [0, .18, 1], [6800, 5200, 2600]), 1.1)) * np.minimum(1, q * 26) * np.exp(-q * 3.6); x[i:i + m] += .42 * w
    g = tiel([(0, 2550), (.05, 3350), (.16, 2350), (.34, 1450), (.42, 1330)], [(0, 0), (.012, 1), (.12, .85), (.30, .4), (.42, 0)], (1, .30, .14, .06), .03, 30, 11); somma(x, i + N_(.035), .85 * g); m = N_(.20); q = np.arange(m) / m; y = voce(np.interp(q, [0, 1], [980, 430]), .20, [(900, 360, 1.), (1900, 520, .7), (3300, 800, .4)], 18, .8, .4, None, .30, 8); somma(x, i + N_(.03), .60 * y / np.abs(y).max() * np.exp(-q * 3.2) * np.minimum(1, q * 20))
    colpo('etciu', coda(x / np.abs(x).max(), .75, .4, .012, .24), -14, .002, .2)
def molle(): # boi-oi-oing: the old springs take the kart and give it back, and the feathers go «puff»
    sec = 1.05; n = N_(sec); t = np.arange(n) / SR; r = rng(23); o = np.sin(2 * PI * 7.4 * t) * np.exp(-2.6 * t); f = 176 * (1 + .30 * np.exp(-9 * t)) * (1 + .20 * o); fa = fase(f); c = 880 * (1 + .55 * o) + 260 * np.exp(-6 * t); x = 0
    for h in range(1, 20): g = f * h; x = x + np.sin(fa * h + h) * (.16 + np.exp(-((g - c) / 330) ** 2) + .45 * np.exp(-((g - 2.5 * c) / 520) ** 2)) * h ** -.35
    x = norma(x) * np.exp(-t * 3.7) * np.minimum(1, t / .004)
    for k, (a, d) in enumerate(((640, .9), (1010, .7), (1530, .5), (2240, .35))): x = x + .30 / (k + 1) * np.sin(fase(a * (1 + .035 * np.sin(2 * PI * 7.4 * t + k)))) * np.exp(-6.9 * t / d)
    m = N_(.30); q = np.arange(m) / m; b = norma(filtro(r.normal(size=m), 'band', (180, 1500), 1)) * np.minimum(1, q * 14) * np.exp(-q * 5.5); x[:m] += .9 * b; m = N_(.16); q = np.arange(m) / SR; x[:m] += 1.1 * np.sin(fase(np.interp(q, [0, .05, .16], [190, 105, 82]))) * np.exp(-q * 20)
    colpo('molle', coda(satura(x / np.abs(x).max(), 1.5), .55, .5, .008, .16), -14, .002, .15)
def gioiello(): # the egg: a small latch, a clockwork that runs quietly, seven notes of a music box (ours) that slows down, the two leaves that come to rest
    sec = 3.6; n = N_(sec); X = np.zeros((2, n)); r = rng(31)
    def metti(t, y, p): g = pan(p); i = N_(t); y = y[:n - i]; X[0, i:i + len(y)] += y * g[0]; X[1, i:i + len(y)] += y * g[1]
    metti(.0, modi([1740, 2930, 4410, 6800], [.05, .04, .03, .02], [.8, .7, .4, .2], .09, 3, .5) * .55, -.1); metti(.055, modi([1180, 2210, 3650], [.07, .05, .03], [.8, .5, .3], .10, 4, .3) * .45, .1)
    t = .12
    while t < 2.02: q = (t - .12) / 1.9; metti(t, modi([2350 * (1 + .05 * r.normal()), 3900, 6100], [.022, .016, .010], [.7, .5, .3], .035, int(t * 1000), .45) * (.10 + .05 * r.random()) * min(1, (1 - q) * 5 + .2), .25 * math.sin(t * 9)); t += .046 + .034 * abs(2 * q - 1) ** 2
    s = N_(1.95); q = np.arange(s) / s; w = norma(scivola(r.normal(size=s), 620 + 520 * np.sin(PI * q), 4.5)) * np.sin(PI * q) ** 1.4; metti(.08, w * .045, 0)
    for k, (t, m, v) in enumerate(((.16, 79, .55), (.38, 84, .6), (.60, 88, .72), (.83, 86, .62), (1.08, 83, .55), (1.36, 86, .62), (1.80, 88, .75), (1.83, 79, .5), (1.86, 72, .5))): # a comb of steel: the note, a fast glassy tone above it, the pin that lets it go
        f = 440 * 2 ** ((m - 69) / 12); d = 1.25 * (72 / m) ** 1.2; metti(t, modi([f, f * 2.003, f * 6.27], [d, d * .45, .10], [1, .13, .16], d * 1.05, 40 + k, .05) * v * .62, -.35 + .09 * k)
    for t, a in ((2.03, 1.), (2.10, .55)): metti(t, modi([236, 415, 780, 1490], [.13, .10, .06, .04], [1, .7, .35, .2], .18, 60, .12) * .42 * a, .12)
    z = coda(X.mean(0), 1.1, .45, .012, .16); z[:, :n] = z[:, :n] * .7 + X; colpo('gioiello', z, -19, .001, .4)
def scatto(): # a locket: the little spring, and the gold that rings for a moment
    sec = .62; n = N_(sec); x = np.zeros(n); somma(x, 0, modi([1960, 3320, 5150], [.030, .024, .016], [.9, .7, .4], .06, 7, .6) * .7); somma(x, N_(.045), modi([2093, 3136, 5588, 8300], [.42, .30, .14, .06], [.55, .34, .22, .10], .52, 8, .10) * .55); colpo('scatto', coda(x, .6, .4, .008, .14), -20, .0008, .2)
TUTTI = [cigolio, sussurro, sussulto, russo, etciu, molle, gioiello, scatto]; NOMI = 'cigolio sussurro sussulto russo etciu molle gioiello scatto'
if __name__ == '__main__': # only these: the files of the courses are packed again (piste.py; AUD_PROVE is the folder where tutti.py has kept all the others)
    for f in TUTTI: f()
    import piste; piste.scrivi()
