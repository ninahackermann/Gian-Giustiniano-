# The little paper dragon that hatches in the nest of the Fairy Tales: a tap from inside its paper egg, a curious «prrr?», a hiccup, paper confetti, a fan of paper that opens, a small flame, and how it purrs when it is happy.
from base import *
from animali import voce, tiel
def drago_toc(): # a knuckle as small as a pea, on stiff paper, from inside: a dry little box, then a crease that gives
    n = N_(.30); x = modi([415, 640, 905, 1330, 1880, 2650], [.085, .070, .055, .040, .030, .020], [.9, 1, .75, .5, .32, .18], .30); r = rng(4); c = N_(.010); x[:c] += .5 * filtro(r.normal(size=c), 'band', (900, 5200), 1) * np.exp(-np.arange(c) / N_(.0028))
    for t0, a in ((.062, .30), (.081, .20), (.108, .13)): m = N_(.012); q = filtro(r.normal(size=m), 'band', (1800, 7000), 1) * np.exp(-np.arange(m) / N_(.003)); somma(x, N_(t0), a * q)
    colpo('drago_toc', coda(x / np.abs(x).max(), .28, .5, .004, .10), -17, .0008, .06)
def erre(n, f0, f1, k=.75, seme=2): # the rolled R: the breath is cut 26-30 times a second, never quite the same
    f = np.linspace(f0, f1, n) * (1 + .05 * lento(n, 14, seme)); a = .5 + .5 * np.sin(fase(f)); return 1 - k + k * a ** 1.6
def drago_su(): # prrr? — half kitten, half chick: it goes up like a question
    sec = .52; n = N_(sec); t = np.arange(n) / SR; f = inv(t, [(0, 395), (.10, 430), (.30, 560), (.42, 800), (.52, 1010)]); amp = inv(t, [(0, 0), (.03, .75), (.28, .9), (.42, 1), (.49, .5), (.52, 0)])
    v = voce(f, sec, [(980, 330, 1.), (2150, 480, .62), (3700, 800, .22)], 22, .9, .25, None, .10, 7); v = norma(v) * (1 + (erre(n, 25, 31) - 1) * inv(t, [(0, 1), (.30, 1), (.42, .15), (.52, 0)])) * amp
    w = tiel([(0, 900), (.26, 1120), (.42, 1700), (.52, 2240)], [(0, 0), (.24, 0), (.36, .5), (.46, .65), (.52, 0)], (1, .10, .03), 0, 20, 5); colpo('drago_su', coda(satura(v / np.abs(v).max() + .55 * w, 1.2), .34, .5, .010, .14), -17, .004, .05)
def singhiozzo(): # hic! — the breath goes in, the throat shuts
    sec = .30; n = N_(sec); t = np.arange(n) / SR; f = inv(t, [(0, 520), (.030, 640), (.075, 1220), (.115, 1480), (.13, 1480)]); amp = inv(t, [(0, 0), (.012, .5), (.06, .9), (.110, 1), (.122, 0), (.30, 0)])
    v = norma(voce(f, sec, [(1150, 300, 1.), (2500, 500, .7), (4100, 900, .3)], 18, .95, .1, None, .16, 3)) * amp; r = rng(6); a = norma(filtro(r.normal(size=n), 'band', (1400, 4800), 1)) * inv(t, [(0, 0), (.010, .5), (.050, .30), (.10, .1), (.12, 0)]) * .32
    x = v / np.abs(v).max() + a; m = N_(.05); q = np.arange(m) / SR; somma(x, N_(.120), .42 * np.sin(fase(np.interp(q, [0, .05], [330, 150]))) * np.exp(-q * 95)); colpo('singhiozzo', coda(x, .42, .5, .008, .20), -16, .002, .06)
def foglietto(r, dur, f0, f1): # a scrap of paper that turns over in the air
    m = N_(dur); q = np.arange(m) / m; return filtro(r.normal(size=m), 'band', (f0, f1), 1) * np.sin(PI * q) ** .7 * (.55 + .45 * np.sin(2 * PI * r.uniform(2, 4) * q + r.uniform(0, 6)))
def coriandoli(): # a puff, and the paper that comes down
    sec = .95; n = N_(sec); r = rng(11); X = np.zeros((2, n)); m = N_(.20); q = np.arange(m) / SR; p = norma(scivola(r.normal(size=m), np.interp(q, [0, .05, .2], [700, 1500, 520]), 1.6)) * np.clip(q / .006, 0, 1) * np.exp(-q * 20); X[:, :m] += np.array([p, p]) * .34
    k = N_(.05); q = np.arange(k) / SR; b = np.sin(fase(np.interp(q, [0, .05], [420, 190]))) * np.exp(-q * 70); X[:, :k] += .5 * b
    for j in range(46):
        t0 = .05 + .80 * r.random() ** 1.5; d = r.uniform(.012, .038); g = foglietto(r, d, r.uniform(1700, 3200), r.uniform(5200, 9500)); i = N_(t0); g = g[:max(0, n - i)]; a = .42 * r.uniform(.4, 1) * (1 - .75 * t0 / .9); L, R = pan(r.uniform(-.85, .85)); X[0, i:i + len(g)] += a * L * g / (np.abs(g).max() + 1e-9); X[1, i:i + len(g)] += a * R * g / (np.abs(g).max() + 1e-9)
    colpo('coriandoli', X / np.abs(X).max(), -20, .002, .12)
def ali_carta(): # a fan of paper that opens: its folds one after the other, quicker and quicker, then the air under it
    sec = .50; n = N_(sec); r = rng(13); x = np.zeros(n); t0 = .012
    for j in range(15):
        d = .015; m = N_(d); q = np.arange(m) / SR; f = 1500 + 190 * j; g = filtro(r.normal(size=m), 'band', (f, f * 2.6), 1) * np.exp(-q * 330); g = g / np.abs(g).max() + .35 * np.sin(2 * PI * (560 + 26 * j) * q) * np.exp(-q * 260); somma(x, N_(t0), g * (.45 + .55 * np.sin(PI * (j + 1) / 16))); t0 += .031 * .93 ** j * r.uniform(.85, 1.15)
    m = N_(.17); q = np.arange(m) / m; g = norma(scivola(r.normal(size=m), 950 - 500 * q, 1.4)) * np.sin(PI * q ** .6) ** 1.3; somma(x, N_(.27), .26 * g); colpo('ali_carta', coda(x / np.abs(x).max(), .30, .45, .004, .12), -19, .001, .06)
def fiammella(): # fff: a breath that catches fire, with three or four sparks
    sec = .46; n = N_(sec); t = np.arange(n) / SR; r = rng(17); w = r.normal(size=n); a = norma(scivola(w, inv(t, [(0, 500), (.07, 1500), (.18, 900), (.46, 430)]), 1.3)) * inv(t, [(0, 0), (.035, .75), (.09, 1), (.20, .5), (.46, 0)]) * (1 + .28 * lento(n, 34, 5)); b = norma(filtro(w, 'band', (120, 380), 1)) * inv(t, [(0, 0), (.05, .8), (.16, .5), (.40, 0), (.46, 0)]) * .7; x = a + b
    for t0 in (.055, .098, .127, .176, .214, .268, .331): m = N_(.009); g = filtro(r.normal(size=m), 'band', (2200, 8200), 1) * np.exp(-np.arange(m) / N_(.0019)); somma(x, N_(t0), 2.0 * r.uniform(.5, 1) * g / np.abs(g).max())
    colpo('fiammella', coda(x / np.abs(x).max(), .35, .5, .006, .14), -19, .004, .08)
def drago_felice(): # it purrs, and over the purr it sings to itself
    sec = .95; n = N_(sec); t = np.arange(n) / SR; f = 128 * (1 + .05 * np.sin(2 * PI * 1.5 * t)); p = norma(voce(f, sec, [(330, 150, 1.), (760, 220, .8), (1500, 420, .35)], 26, .8, .5, None, .12, 21)) * erre(n, 25, 27, .85, 4) * inv(t, [(0, 0), (.07, .8), (.70, .9), (.95, 0)])
    w = tiel([(0, 1150), (.16, 1180), (.25, 1660), (.33, 1390), (.43, 1880), (.52, 1520), (.64, 2140), (.74, 1840), (.90, 2050), (.95, 2010)], [(0, 0), (.14, 0), (.20, .8), (.31, .45), (.41, .9), (.50, .45), (.61, 1), (.74, .6), (.86, .35), (.95, 0)], (1, .13, .04), .018, 24, 8); colpo('drago_felice', coda(.95 * p / np.abs(p).max() + .42 * w, .5, .5, .012, .18), -17, .01, .1)
TUTTI = [drago_toc, drago_su, singhiozzo, coriandoli, ali_carta, fiammella, drago_felice]; NOMI = 'drago_toc drago_su singhiozzo coriandoli ali_carta fiammella drago_felice'
if __name__ == '__main__': # only these, added to the list that is already there
    import ast, base
    for f in TUTTI: f()
    raccolta('colpi_drago', NOMI.split(), 72); x = np.abs(base.COLPI[NOMI.split()[0]]).max(0); ELENCO['colpi_drago'] = dict(p=round(.1 + int(np.argmax(x > .05)) / SR, 5)); p = base.OUT + 'elenco.js'; s = open(p).read(); i = s.index('{', s.index('ELENCO =')); E = ast.literal_eval(s[i:s.rindex('}') + 1]); E.update(ELENCO); open(p, 'w').write(s[:i] + str(E).replace(' ', '') + ';\n'); print('elenco:', len(E))
