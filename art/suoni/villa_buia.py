# (The gloomy sounds of the first version of the villa: no longer used, villa_festa.py has taken their place.) The dark side of the villa: somebody who knocks inside a coffin, the hinge that has not been oiled for a century, the organ, a whisper, a gasp, a small wicked laugh, a crow, a heart, the wind in the chimney.
from base import *
def bussa(): # knuckles on a wooden box, heard from outside: a hollow body, little click
    n = N_(.42); q = np.arange(n) / SR; r = rng(3); x = modi([96, 151, 218, 337, 498, 731, 1080], [.26, .24, .20, .15, .10, .07, .04], [1, .95, .8, .6, .38, .22, .12], .42); c = N_(.02); x[:c] += .55 * filtro(r.normal(size=c), 'band', (500, 2600), 1) * np.exp(-q[:c] * 320); colpo('bussa', coda(satura(x / np.abs(x).max(), 2.2), .55, .7, .010, .22), -13, .0006, .12)
def cigolio(): # stick and slip: a train of little jerks, now slow now fast, that makes wood and iron ring
    sec = 1.75; n = N_(sec); t = np.arange(n) / SR; r = rng(8); f = inv(t, [(0, 24), (.25, 46), (.55, 33), (.85, 72), (1.15, 118), (1.35, 88), (1.7, 40)]) * (1 + .10 * lento(n, 9, 4)); fa = np.cumsum(f) / SR; k = np.flatnonzero(np.diff(np.floor(fa)) > 0); y = np.zeros(n); y[k] = (.7 + .5 * r.random(len(k))) * np.where(r.random(len(k)) < .1, 1.8, 1)
    m = f / f.mean(); x = 0
    for c, w, a in ((410, 14, .8), (690, 20, 1.), (1130, 24, .95), (1720, 26, .75), (2550, 30, .5), (3700, 30, .28)): x = x + a * norma(scivola(y, c * m ** .16, w))
    x = x * inv(t, [(0, 0), (.05, .7), (.5, .55), (.95, 1), (1.3, .9), (1.7, 0)]); colpo('cigolio', coda(satura(x / np.abs(x).max(), 1.7), 1.1, .5, .012, .26), -16, .004, .3)
def organo(): # the pipes, all together, on the wrong chord
    sec = 1.55; n = N_(sec); t = np.arange(n) / SR; x = np.zeros(n)
    for j, (f, a) in enumerate([(73.4, .8), (146.8, 1.), (174.6, .8), (207.7, .85), (246.9, .8), (293.7, .7), (349.2, .55), (415.3, .5), (493.9, .45), (587.3, .3)]):
        p = 2 * PI * f * (t + .0028 / (2 * PI * 6) * np.sin(2 * PI * 6 * t + j)); x += a * sum(b * np.sin(p * h + h * j) for h, b in ((1, 1), (2, .7), (3, .4), (4, .33), (6, .2), (8, .14)) if f * h < 9000) * (1 - np.exp(-np.maximum(t - .012 * (j % 4), 0) / .02))
    x *= (1 - .14 * np.sin(2 * PI * 6 * t)) * inv(t, [(0, 1), (.9, .85), (1.35, .7), (1.55, 0)]); colpo('organo', coda(satura(x / np.abs(x).max(), 1.5), 2.1, .55, .02, .42), -12, .002, .8)
def sussurro(): # psst: breath through the teeth, two or three syllables that nobody understands
    sec = 1.5; n = N_(sec); t = np.arange(n) / SR; r = rng(12); w = r.normal(size=n); X = np.zeros((2, n))
    for t0, d, f0, f1, f2, p in ((.02, .16, 5200, 6400, 0, -.7), (.24, .20, 900, 1500, 2600, -.5), (.46, .15, 1700, 1200, 3000, -.3), (.66, .17, 5600, 4600, 0, -.1), (.86, .26, 700, 1150, 2400, .2), (1.13, .30, 1400, 800, 2700, .5)):
        i, m = N_(t0), N_(d); q = np.arange(m) / m; e = np.sin(PI * q) ** .8; y = scivola(w[i:i + m], np.linspace(f0, f1, m), 3.) + (.7 * scivola(w[i:i + m], np.full(m, f2), 4.) if f2 else 0); g = pan(p); X[0, i:i + m] += y * e * g[0]; X[1, i:i + m] += y * e * g[1]
    z = coda(X.mean(0), 1.4, .4, .02, .4); z[:, :n] = z[:, :n] * .6 + X; colpo('sussurro', z, -21, .01, .4)
def gola(f, n, F, aria=.08, seme=1): # a small throat: a buzzing tone through its formants
    fa = fase(f); x = sum(np.sin(fa * h) * h ** -.8 for h in range(1, 24)) + aria * 6 * rng(seme).normal(size=n); return sum(a * norma(scivola(x, np.full(n, float(c)) if np.isscalar(c) else c, q)) for c, q, a in F)
def risata(): # hi hi hi hi: high up, going down, in an empty room
    sec = 1.35; n = N_(sec); x = np.zeros(n)
    for j in range(8):
        t0 = .02 + .118 * j + .006 * j * (j % 2); m = N_(.095); q = np.arange(m) / m; f = (1010 - 62 * j) * (1.10 - .22 * q); y = gola(f, m, ((1150, 5, 1.), (2050, 7, .7), (3300, 8, .35)), .10, j) * np.sin(PI * q) ** .6 * (1 - .055 * j); i = N_(t0); x[i:i + m] += y
    colpo('risata', coda(x / np.abs(x).max(), 1.7, .45, .03, .42), -19, .004, .5)
def sussulto(): # oh! everybody together, breathing in; and one that faints
    sec = .95; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); r = rng(5)
    for j in range(9):
        m = N_(r.uniform(.30, .44)); i = N_(r.uniform(0, .07)); q = np.arange(m) / m; f = r.choice([430, 510, 590, 680, 790]) * (1 + r.normal() * .04) * (1 + .16 * q); y = gola(f, m, ((720, 4, 1.), (1250, 6, .75), (2700, 8, .3)), .34, 20 + j) * np.sin(PI * q ** .7) ** .9; g = pan(r.uniform(-.8, .8)); X[0, i:i + m] += y * g[0]; X[1, i:i + m] += y * g[1]
    z = coda(X.mean(0) / np.abs(X).max(), 1.2, .5, .015, .30); z[:, :n] = z[:, :n] * .5 + X / np.abs(X).max() * .8; colpo('sussulto', z, -17, .004, .3)
def corvo(): # kraa, kraa
    sec = 1.0; n = N_(sec); x = np.zeros(n)
    for t0, d, k in ((.02, .34, 1.), (.50, .40, .93)):
        m = N_(d); q = np.arange(m) / m; f = k * np.interp(q, [0, .15, .6, 1], [330, 400, 360, 260]) * (1 + .05 * lento(m, 90, 7)); y = gola(f, m, ((980 * k, 4, 1.), (1550 * k, 5, .9), (2700 * k, 6, .5)), .30, 31) * (1 + .75 * np.sin(fase(np.full(m, 62.) * (1 + .2 * q)))) * np.interp(q, [0, .06, .7, 1], [0, 1, .8, 0]); i = N_(t0); x[i:i + m] += y
    colpo('corvo', coda(satura(x / np.abs(x).max(), 1.6), 1.0, .5, .02, .25), -18, .004, .3)
def cuore(): # tum tum: low, but with enough edge for a small loudspeaker; it goes round
    n = N_(1.62); x = np.zeros(n)
    for t0, a, f in ((.02, 1., 74), (.30, .72, 88)): m = N_(.48); q = np.arange(m) / SR; y = np.sin(fase(np.interp(q, [0, .04, .26], [f * 1.9, f, f * .8]))) * np.exp(-q * 14) * np.clip(q / .006, 0, 1) * np.clip((.48 - q) / .22, 0, 1); somma(x, N_(t0), a * y)
    x = satura(x, 3.2); x = x + .35 * filtro(np.tile(x, 3), 'band', (180, 620), 1)[n:2 * n]; giro_dentro('cuore', due(x), -20)
def ululo(): # the wind in the chimney: two voices that go up and down and never meet; it goes round
    n = N_(6.4); t = np.arange(n) / n; X = []
    for c in (0, 1):
        x = 0
        for j, (f, d, g) in enumerate(((430, .34, 1.), (655, .28, .62))): p = 2 * PI * (t + .11 * j + .02 * c); v = f * (1 + d * (.6 * np.sin(p) + .4 * np.sin(2 * p + 1 + j))); a = 1 + .55 * np.sin(p * 2 + 2.2 * j) + .25 * np.sin(3 * p + c); fa = 2 * PI * np.cumsum(v) / SR; fa = fa / fa[-1] * 2 * PI * round(fa[-1] / (2 * PI)); x = x + g * a * (lento(n, 17, 41 + j + 7 * c) * np.cos(fa) + lento(n, 17, 61 + j + 7 * c) * np.sin(fa))
        x = x + .5 * norma(rumore(n, [(150, -24), (400, -4), (900, 0), (2400, -16), (6000, -40)], 81 + c)) * (1 + .4 * lento(n, 1.2, 91 + c)) * .5; X.append(x)
    giro_dentro('ululo', np.array(X), -24)
def tutti(): bussa(); cigolio(); organo(); sussurro(); risata(); sussulto(); corvo(); cuore(); ululo()
TUTTI = [tutti]; NOMI = 'bussa cigolio organo sussurro risata sussulto corvo cuore ululo'
if __name__ == '__main__': # only these, added to the list that is already there
    import ast, base
    for f in TUTTI: f()
    raccolta('colpi_lutto', NOMI.split(), 72); x = np.abs(base.COLPI[NOMI.split()[0]]).max(0); ELENCO['colpi_lutto'] = dict(p=round(.1 + int(np.argmax(x > .05)) / SR, 5)); p = base.OUT + 'elenco.js'; s = open(p).read(); i = s.index('{', s.index('ELENCO =')); E = ast.literal_eval(s[i:s.rindex('}') + 1]); E.update(ELENCO); open(p, 'w').write(s[:i] + str(E).replace(' ', '') + ';\n'); print('elenco:', len(E))
