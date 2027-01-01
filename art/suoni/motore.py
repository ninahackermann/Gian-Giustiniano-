# The kart and what happens to it: the little engine, the tyres, the turbo, jumps, landings, boxes, eggs, ears of millet, buttons.
from base import *
def motore(nome, giri, corpo, tetto, seme, sec=2.4, db=-22): # a small twin: every explosion is a little different, the pipe rings, the valves tick
    n = int(round(sec * giri)); L = N_(sec); r = rng(seme); x = np.zeros(L); P = L / n; v = 1 + .10 * np.array([r.normal() for _ in range(n)]); w = .018 * np.array([r.normal() for _ in range(n)])
    m = int(P * 3); t = np.arange(m) / SR
    for i in range(n): g = np.exp(-t * giri * 3.2) * np.sin(2 * PI * giri * 1.5 * t + .3) + .30 * r.normal(size=m) * np.exp(-t * giri * 7); g[:12] *= np.linspace(0, 1, 12); somma(x, (i + w[i]) * P, g * v[i] * (1 if i % 2 else .86))
    y = np.zeros(L)
    for f, q, k in corpo: y += tinta(x, [(f / 6, -44), (f / 1.7, -15), (f / 1.1, -1), (f, 0), (f * 1.1, -1), (f * 1.7, -15), (f * 6, -50)]) * k
    y = satura(norma(y) * .8 + norma(x) * .25, 1.5); c = np.zeros(L)
    for i in range(2 * n): g = modi([2300, 3700, 5100], [.012, .008, .005], [1, .6, .4], .02, 1, .2); somma(c, i * P / 2, g * (.6 + .5 * r.random()))
    giro(nome, tinta(y + norma(c) * .055, [(60, -3), (120, 0), (tetto, 0), (tetto * 2, -14), (tetto * 5, -46)]), db, 64)
def motori(): motore('motore_basso', 46, ((150, 1, 1), (330, 1, .75), (720, 1, .32)), 1100, 1); motore('motore_alto', 104, ((210, 1, .9), (430, 1, 1), (980, 1, .5), (1900, 1, .16)), 2100, 2)
def gomme(): # rubber that slides on asphalt: it scrubs and sings a little, never shrill
    n = N_(3); X = rumore(n, [(180, -26), (500, -8), (1000, 0), (1900, -3), (3600, -14), (8000, -34)], 3) * np.clip(1 + .40 * lento(n, 34, 5, 12) + .18 * lento(n, 4, 6), .1, 2.4); f = 920 * 2 ** (.030 * lento(n, 9, 7) + .018 * lento(n, 40, 8, 15)); k = round(f.mean() * 3) / 3 / f.mean(); p = fase(f * k); q = np.sin(p) + .45 * np.sin(2 * p + .5) + .22 * np.sin(3 * p); giro('gomme', X + q * .30 * np.clip(.7 + .45 * lento(n, 12, 9), 0, 2), -22, 64)
def sterrato(): # wheels on sand, gravel, earth
    n = N_(3); X = rumore(n, [(70, -8), (170, 0), (420, -5), (1300, -10), (3500, -12), (8000, -22)], 3) * np.clip(1 + .30 * lento(n, 16, 5), .2, 2); G = grani(n, 260, (.002, .012), 500, 5200, 7, 0, 1.6); giro('sterrato', X + G[0] / G[0].std() * .75, -23, 64)
def ruote_acqua(): # wheels that cut the water
    n = N_(4); X = np.array([rumore(n, [(200, -16), (600, -4), (1500, 0), (3500, -4), (8000, -14), (14000, -28)], 3 + c) * np.clip(1 + .24 * lento(n, 9, 5 + c), .3, 2) for c in (0, 1)]); B = bolle(n, 420, .0012, .010, 7, 1, .2, 1.3); G = grani(n, 240, (.003, .014), 900, 6000, 9, .9, 1.6); giro('ruote_acqua', X * .7 + B / B.std() * .35 + G / G.std() * .5, -22, 80)
def assi(): # the planks of a pier under the wheels: the beams that answer one after the other, twice each (front wheels, back wheels), and the boards that hum
    n = N_(2.1); r = rng(61); X = np.array([rumore(n, [(120, -12), (210, 0), (380, -2), (760, -9), (1700, -22), (5000, -40)], 63 + c) * np.clip(1 + .35 * lento(n, 17, 65 + c), .2, 2) for c in (0, 1)]) * .55
    for k in range(20):
        g = .55 + .45 * r.random(); q = 1 + .16 * r.normal()
        for d, h in ((0, 1), (.062, .72)): b = modi([205 * q, 318 * q, 530 * q, 870 * q, 1420 * q], [.060, .048, .034, .022, .013], [1, .9, .6, .34, .16], .24, 67 + k, 1.1); b = b / np.abs(b).max() * g * h; i = ((k + .12 * r.random()) / 20 * 2.1 + d) * SR; l, e = pan(.5 * r.random() - .25); somma(X[0], i, b * l * 1.5); somma(X[1], i, b * e * 1.5)
    giro_dentro('assi', X + grani(n, 90, (.002, .009), 700, 2400, 69, .8, 1.5) * .5, -22)
def neve_ruote(): # packed snow that creaks under the wheels
    n = N_(3); r = rng(5); X = rumore(n, [(250, -14), (700, -3), (1700, 0), (4200, -8), (9000, -22)], 3) * np.clip(1 + .32 * lento(n, 22, 5), .2, 2.2) * .7
    for i in range(3 * 21): m = N_(.045 + .04 * r.random()); t = np.arange(m) / SR; f = 620 * 2 ** (r.random() * .9); g = np.sign(np.sin(2 * PI * (90 + 60 * r.random()) * t)) * np.sin(2 * PI * f * (t + 1.6 * t * t)) * np.sin(PI * t * SR / m); somma(X, r.random() * n, g * .55 * r.random())
    giro('neve_ruote', X, -23, 64)
def turbo(): # the burst: a thump, the flame that opens, the air that runs up and away
    n = N_(1.7); t = np.arange(n) / SR; b = np.sin(fase(np.interp(t, [0, .09, .4], [170, 74, 48]))) * inv(t, [(0, 0), (.006, 1), (.12, .5), (.42, 0)]); X = []
    for c in (0, 1): w = scivola(rumore(n, [(80, 0), (800, -3), (6000, -8), (15000, -20)], 3 + c), np.interp(t, [0, .10, .32, 1.1, 1.7], [320, 900, 2300, 1100, 500]), .9); fi = rumore(n, [(60, -6), (140, 0), (420, -2), (1200, -9), (4000, -24)], 13 + c) * np.clip(1 + .42 * lento(n, 26, 15 + c), 0, 2.4); X.append(w / w.std() * .55 * inv(t, [(0, 0), (.03, .9), (.26, 1), (.7, .45), (1.7, 0)]) + fi * .42 * inv(t, [(0, 0), (.02, 1), (.5, .5), (1.4, 0)]) + satura(b * 1.4, 2) * .8)
    colpo('turbo', satura(np.array(X) * .7, 1.3), -13, .001, .5)
def salto(): # the spring lets go, the kart takes the air
    n = N_(1.0); t = np.arange(n) / SR; w = scivola(rumore(n, [(100, 0), (2000, -4), (12000, -18)], 3), np.interp(t, [0, .22, 1.0], [260, 1500, 700]), 1.3); x = w / w.std() * .5 * inv(t, [(0, 0), (.05, .7), (.2, 1), (.6, .3), (1, 0)]); s = np.zeros(n)
    for k, (f, a) in enumerate(((172, 1), (346, .55), (610, .32), (940, .2))): s += a * np.sin(fase(f * (1 + .55 * np.minimum(1, t / .16) + .05 * np.sin(2 * PI * 17 * t) * np.exp(-t * 5)))) * np.exp(-t * (6 + 3 * k))
    x += s * .55 * np.minimum(1, t * 400); x[:N_(.03)] += rng(4).normal(size=N_(.03)) * np.exp(-np.arange(N_(.03)) / SR * 200) * .5; colpo('salto', coda(x, .5, .6, .01, .16), -14, .001, .2)
def atterra(): # back on the ground: a dull blow, the springs that sink, the tyres that touch
    n = N_(.75); t = np.arange(n) / SR; r = rng(5); x = satura(np.sin(fase(np.interp(t, [0, .05, .3], [265, 168, 118]))) * inv(t, [(0, 0), (.004, 1), (.06, .55), (.20, 0)]) * 1.2, 1.6) * .75; x += filtro(r.normal(size=n), 'band', (170, 1100)) * np.exp(-t * 24) * 1.3; x += filtro(r.normal(size=n), 'band', (900, 3200)) * inv(t, [(0, 0), (.02, .30), (.05, .5), (.16, 0)]) * .55
    for d, k in ((.03, 1), (.095, .5), (.15, .3)): somma(x, d * SR, modi([410, 760, 1330, 2250], [.10, .07, .05, .03], [.5, .4, .3, .2], .15, 3) * .34 * k)
    colpo('atterra', x, -14, .0005, .15)
def spiga(): # an ear of millet: the grains rustle, a small wooden key answers
    n = N_(.42); x = np.zeros(n); r = rng(6)
    for i in range(16): m = N_(.006); somma(x, (.004 + .055 * r.random() ** 1.3) * SR, filtro(r.normal(size=m), 'band', (3200, 9500), 1) * np.exp(-np.arange(m) / SR * 700) * r.random() * .9)
    somma(x, N_(.004), modi([1046.5, 1046.5 * 3.93, 1046.5 * 9.2], [.36, .10, .03], [1, .20, .08], .40, None, .06) * .62); colpo('spiga', x, -17, .0005, .08)
def stellina(): colpo('stellina', coda(modi([1568, 1568 * 2.01, 1568 * 2.98, 2093, 2093 * 2.0, 2637], [.9, .5, .3, 1.0, .5, .8], [.7, .25, .12, .55, .2, .3], 1.0, 2, .05), 1.0, .3, .01, .28), -18, .001, .3)
def cubo(): # the box opens: a soft pop, feathers, a handful of glass notes that fall
    n = N_(1.15); x = np.zeros(n); t = np.arange(n) / SR; r = rng(8); x += np.sin(fase(np.interp(t, [0, .05, .1], [260, 620, 420]))) * np.exp(-t * 42) * .9; x += filtro(r.normal(size=n), 'band', (700, 5200), 1) * inv(t, [(0, 0), (.006, .7), (.06, .3), (.3, 0)]) * .55
    for i, k in enumerate((24, 21, 19, 16, 14, 12, 9, 7)): f = 523.25 * 2 ** (k / 12); somma(x, (.015 + .043 * i) * SR, modi([f, f * 2.76, f * 5.4], [.42, .16, .07], [1, .28, .10], .45, i, .05) * .26 * (1 - i * .06))
    colpo('cubo', coda(x, .9, .35, .01, .24), -15, .0005, .25)
def rulletta(): colpo('rulletta', modi([1420, 2310, 3900], [.030, .018, .010], [1, .5, .3], .05, 2, .35), -20, .0003, .01) # the wheel of the objects: one tick
def oggetto(): colpo('oggetto', coda(sum((np.pad(modi([f, f * 2.0, f * 3.01, f * 4.1], [.7, .35, .2, .1], [1, .35, .14, .06], .75, 3, .04), (N_(d), N_(.25 - d))) for f, d in ((784, 0), (1175, .075), (1568, .15)))), .9, .3, .01, .22), -16, .001, .25) # the object is yours
def lancio(): n = N_(.5); t = np.arange(n) / SR; w = scivola(rumore(n, [(150, 0), (3000, -3), (12000, -14)], 5), np.interp(t, [0, .12, .5], [500, 2100, 800]), 1.6); colpo('lancio', w * inv(t, [(0, 0), (.05, .8), (.12, 1), (.5, 0)]), -16, .002, .12)
def uovo(): # shell that cracks, then the soft part
    n = N_(.8); x = np.zeros(n); t = np.arange(n) / SR; r = rng(3)
    for d, k in ((.0, 1), (.012, .8), (.021, .5), (.038, .65), (.06, .3), (.085, .22)): m = N_(.022); q = np.arange(m) / SR; somma(x, d * SR, (filtro(r.normal(size=m), 'band', (1800, 7000), 1) * np.exp(-q * 300) * 1.6 + modi([2650, 4100, 6200], [.02, .013, .008], [.7, .5, .3], .022, 4)) * k)
    w = scivola(rumore(n, [(100, 0), (1500, -4), (8000, -20)], 7), np.interp(t, [0, .04, .3], [1500, 620, 240]), .8); x += w / w.std() * .42 * inv(t, [(0, 0), (.012, 0), (.03, 1), (.12, .5), (.4, 0)]); B = bolle(n, 90, .004, .013, 9, 1, .5, 1, 0, lambda k: math.exp(-((k - .22) / .16) ** 2)); x += B[0] / (B[0].std() + 1e-9) * .11; colpo('uovo', x, -14, .0003, .2)
def colpito(): # bonk on the head: hollow wood, a wobble, feathers in the air
    n = N_(1.0); t = np.arange(n) / SR; x = np.zeros(n); somma(x, 0, modi([318, 742, 1290, 2050], [.16, .10, .06, .04], [1, .6, .35, .2], .3, 3, .4)); x += np.sin(fase(430 * (1 + .30 * np.sin(2 * PI * 9.5 * t)) * np.exp(-t * .7))) * inv(t, [(0, 0), (.04, .42), (.22, .30), (.6, 0)]) * .5; x += filtro(rng(5).normal(size=n), 'band', (500, 2600), 1) * inv(t, [(0, 0), (.05, .28), (.5, .06), (1, 0)]) * .4; colpo('colpito', x, -14, .0005, .2)
def carica(): # the sparks of the drift reach a new colour: three heights are made by the game
    n = N_(.8); t = np.arange(n) / SR; x = np.zeros(n)
    for i, k in enumerate((0, 7, 12, 16)): f = 659.3 * 2 ** (k / 12); somma(x, (.010 + .034 * i) * SR, modi([f, f * 2, f * 3], [.5, .3, .15], [1, .3, .12], .6, i, .03) * .5)
    w = scivola(rumore(n, [(1500, 0), (12000, -4)], 5), np.interp(t, [0, .3, .8], [2600, 6800, 5000]), 2); x += w / w.std() * .12 * inv(t, [(0, 0), (.1, 1), (.3, .5), (.7, 0)]); colpo('carica', coda(x, .7, .2, .01, .2), -17, .001, .25)
def via(): # the start: two notes of a small horn
    for nm, f, d in (('conto', 440, .34), ('via', 880, .9)): t = T_(d); p = 2 * PI * f * t; x = (np.sin(p) + .42 * np.sin(2 * p) + .24 * np.sin(3 * p) + .12 * np.sin(4 * p) + .05 * np.sin(5 * p)) * inv(t, [(0, 0), (.012, 1), (.06, .78), (d * .6, .6), (d, 0)]); colpo(nm, coda(satura(x, 1.2), .7, .4, .01, .2), -15, .002, .2)
def tocchi(): # the buttons: a fingertip on wood, one that agrees, one that goes back
    colpo('tocco', modi([540, 1180, 2400], [.07, .035, .015], [1, .4, .2], .1, 2, .18), -19, .0004, .03); colpo('conferma', np.pad(modi([740, 1480, 2960], [.22, .10, .05], [1, .3, .12], .3, 2, .08), (0, N_(.1))) + np.pad(modi([1109, 2218, 4400], [.30, .12, .05], [1, .3, .1], .32, 3, .05), (N_(.075), N_(.005))), -18, .0005, .08); colpo('indietro', modi([420, 860, 1500], [.10, .05, .02], [1, .35, .2], .14, 2, .15), -20, .0004, .03)
def vela(): # cloth that opens in the wind
    n = N_(1.1); t = np.arange(n) / SR; x = np.zeros(n); r = rng(5)
    for d, k in ((.0, .7), (.13, 1), (.30, .6), (.42, .75), (.60, .45), (.71, .38), (.88, .2)): m = N_(.12); q = np.arange(m) / SR; somma(x, d * SR, filtro(r.normal(size=m), 'band', (110, 1500), 1) * np.minimum(1, q * 260) * np.exp(-q * 38) * k * 1.6)
    w = scivola(rumore(n, [(100, 0), (5000, -10)], 7), np.interp(t, [0, .3, 1.1], [300, 760, 420]), 1.2); colpo('vela', x + w / w.std() * .22 * inv(t, [(0, 0), (.1, 1), (.6, .6), (1.1, 0)]), -16, .002, .2)
def tasti(): # the keys of the little tunes of the game: small bars of wood, three heights (the game slides them to every note)
    for i, (f, d) in enumerate(((261.63, 1.0), (783.99, .62), (2093.0, .30))): colpo(f'tasto{i + 1}', modi([f, f * 1.002, f * 3.97, f * 9.4], [d, d * .8, d * .28, d * .10], [1, .22, .26 - .06 * i, .09], d * 1.02, None, .10 - .02 * i), -14, .0006, .05)
TUTTI = [tasti, motori, gomme, sterrato, ruote_acqua, assi, neve_ruote, turbo, salto, atterra, spiga, stellina, cubo, rulletta, oggetto, lancio, uovo, colpito, carica, via, tocchi, vela]
if __name__ == '__main__':
    for f in TUTTI:
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
