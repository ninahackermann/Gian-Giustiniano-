# The desert: vases that break (three sizes), the inside of the great jar, the flying carpet, the ribs of the whale that ring like a marimba.
from base import *
def coccio(nome, k, seme, n_sc, db): # terracotta: a dry crack, a body that rings for a moment, then the shards that hop on the ground
    r = rng(seme); sec = .95; n = N_(sec); x = np.zeros(n); q = np.arange(N_(.05)) / SR
    for t0, a in ((0, 1), (.0035, .7), (.009, .5)): i = N_(t0); w = r.normal(size=len(q)); x[i:i + len(q)] += a * (filtro(w, 'band', (900 * k, 3600 * k), 2) * np.exp(-q * 190) * 1.5 + filtro(w, 'band', (4200, 9500), 1) * np.exp(-q * 420) * .7)
    F = np.array([410, 742, 1130, 1615, 2290, 3080]) * k * (1 + .02 * r.normal(size=6)); m = N_(.30); q = np.arange(m) / SR
    for f, d, a in zip(F, (.085, .070, .055, .042, .030, .022), (1, .85, .7, .5, .34, .2)): x[:m] += .62 * a * np.sin(2 * PI * f * q + r.uniform(0, 6)) * np.exp(-q / d * 1.6)
    x[:m] += .55 * np.sin(fase(np.interp(q, [0, .06], [250 * k ** .5, 150 * k ** .5]))) * np.exp(-q * 34) # the full one that gives way
    for j in range(n_sc):
        t = .035 + .62 * r.random() ** 1.7; f = r.uniform(1300, 4300) * k ** .6; m = N_(.06); i = N_(t); q = np.arange(m) / SR; g = (.50 - .52 * t) * r.uniform(.4, 1); y = sum(a * np.sin(2 * PI * f * c * q + r.uniform(0, 6)) * np.exp(-q * (60 + 45 * p)) for p, (c, a) in enumerate(((1, 1), (1.53, .6), (2.31, .4)))) + .7 * filtro(r.normal(size=m), 'band', (2200, 7800), 1) * np.exp(-q * 330)
        k2 = min(m, n - i); x[i:i + k2] += g * .55 * y[:k2]
        for h, (dt, b) in enumerate(((.052, .42), (.083, .20))): # it hops
            i2 = i + N_(dt * r.uniform(.8, 1.25)); k3 = min(m, n - i2)
            if k3 > 0: x[i2:i2 + k3] += g * .55 * b * y[:k3]
    colpo(nome, coda(satura(x / np.abs(x).max(), 1.5), .40, .5, .007, .16, seme), db, .0004, .2)
def giara(): # inside the great jar: the air of the belly that answers, warm and round, with the kart that passes; it goes round
    n = N_(4.0); y = []
    for c in (0, 1):
        x = 0
        for j, (f, w, a) in enumerate(((112, 9, 1.0), (178, 12, .95), (243, 13, 1.0), (352, 18, .80), (468, 24, .50), (640, 40, .26))): x = x + a * norma(rumore(n, [(f - w * 5, -60), (f - w, -8), (f, 0), (f + w, -8), (f + w * 5, -60)], 11 + j + 50 * c)) * (1 + .38 * lento(n, 2.2, 31 + j + 9 * c))
        x = x + .30 * norma(rumore(n, [(200, -30), (500, -4), (1100, 0), (2200, -14), (5000, -34)], 77 + c)) * (1 + .3 * lento(n, 3, 5 + c)); y.append(x)
    giro_dentro('giara', satura(np.array(y) / np.abs(y).max(), 1.6), -21)
def tappeto(): # a great cloth: it stretches, snaps, flaps twice
    sec = 1.15; n = N_(sec); r = rng(4); X = np.zeros((2, n)); t = np.arange(n) / SR
    for t0, a, p, l in ((.10, 1, 0, .16), (.34, .62, -.4, .13), (.53, .48, .4, .12), (.70, .30, -.2, .11)):
        m = N_(l * 2.2); q = np.arange(m) / SR; e = np.clip(q / .010, 0, 1) * np.exp(-q / l * 3.4); w = r.normal(size=m); y = scivola(w, np.interp(q, [0, .02, l, l * 2], [420, 760, 300, 190]), 1.1); y = y / np.abs(y).max() * e + .42 * filtro(w, 'band', (1500, 5200), 1) * np.exp(-q * 85) + .55 * np.sin(fase(np.interp(q, [0, l], [210, 118]))) * e
        i = N_(t0); k = min(m, n - i); g = pan(p); X[0, i:i + k] += a * g[0] * y[:k]; X[1, i:i + k] += a * g[1] * y[:k]
    tira = scivola(rumore(n, [(200, -6), (900, 0), (5000, -8)], 3), np.interp(t, [0, .12, .5, 1.1], [500, 2400, 1500, 700]), 1.3); E = inv(t, [(0, 0), (.09, 1), (.16, .25), (.45, .16), (1.0, 0)]); X += .55 * tira / np.abs(tira).max() * E
    w = coda(X.mean(0), .5, .5, .01, .14); w[:, :n] = w[:, :n] * .5 + X * .8; colpo('tappeto', w, -16, .003, .25)
def ossa(): # one rib, struck with a soft mallet: G4 (392 Hz) when it is played as it is
    f = 392.; x = modi([f, f * 3.02, f * 6.1, f * 9.9], [.95, .36, .15, .08], [1, .34, .15, .07], 1.1); q = np.arange(len(x)) / SR; r = rng(6); c = N_(.03); x[:c] += .30 * filtro(r.normal(size=c), 'band', (700, 2600), 2) * np.exp(-q[:c] * 260); x += .10 * np.sin(2 * PI * f * .5 * q) * np.exp(-q * 16); colpo('ossa', coda(x, .8, .45, .012, .20), -15, .0008, .3)
def tutti(): coccio('coccio1', .62, 3, 22, -13); coccio('coccio2', 1.0, 14, 18, -14); coccio('coccio3', 1.55, 25, 13, -15); giara(); tappeto(); ossa()
TUTTI = [tutti]; NOMI = 'coccio1 coccio2 coccio3 giara tappeto ossa'
if __name__ == '__main__': # only these, added to the list that is already there
    import ast, base
    for f in TUTTI: f()
    raccolta('colpi_deserto', NOMI.split(), 96); x = np.abs(base.COLPI[NOMI.split()[0]]).max(0); ELENCO['colpi_deserto'] = dict(p=round(.1 + int(np.argmax(x > .05)) / SR, 5)); p = base.OUT + 'elenco.js'; s = open(p).read(); i = s.index('{', s.index('ELENCO =')); E = ast.literal_eval(s[i:s.rindex('}') + 1]); E.update(ELENCO); open(p, 'w').write(s[:i] + str(E).replace(' ', '') + ';\n'); print('elenco:', len(E))
