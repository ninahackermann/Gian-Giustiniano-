# Places and things: the town, trains, bells, wood, glass, stone, and the house of the dinner with a mystery.
from base import *
from animali import tiel, voce
def citta(): # the town at a distance: a low hum, cars that pass, somebody who sounds the horn two streets away
    n = N_(17); X = np.array([rumore(n, [(30, -6), (70, 0), (160, -2), (380, -8), (900, -15), (2500, -26), (8000, -46)], 11 + c) * np.clip(1 + .12 * lento(n, .5, 13), .5, 1.6) for c in (0, 1)]) * .5; r = rng(6)
    for i in range(7):
        s = 3.2 + 1.6 * r.random(); t = T_(s); k = 1 / (1 + ((t - s / 2) / .55) ** 2); w = rumore(len(t), [(80, -4), (240, 0), (700, -3), (1700, -8), (5000, -26)], 20 + i) * k; f = 92 * 2 ** (r.random() * .5) * (1 + .05 * np.tanh((s / 2 - t) / .4)); w += satura(np.sin(fase(f)) + .5 * np.sin(fase(f * 2)), 1.5) * k * .30; d = 1 if r.random() < .5 else -1; p = np.tanh((t - s / 2) / .7) * d; a = (i + r.random() * .6) / 7 * n; v = .18 + .22 * r.random(); w *= np.sin(PI * t / s) ** .5 * v; somma(X[0], a, w * np.cos((p + 1) * PI / 4)); somma(X[1], a, w * np.sin((p + 1) * PI / 4))
    for a, d, fs, p in ((.21, .16, (415, 523), -.6), (.24, .30, (415, 523), -.6), (.73, .42, (349, 440), .7)):
        t = T_(d); g = sum(np.sin(2 * PI * f * k * t) / k ** .9 for f in fs for k in range(1, 8)) * inv(t, [(0, 0), (.02, 1), (d - .04, .9), (d, 0)]); g = filtro(g, 'band', (380, 1500), 1); y = coda(g, 1.6, .8, .06, .8)
        for c in (0, 1): somma(X[c], a * n, y[c] / np.abs(y).max() * .085)
    giro('citta', X, -25, 80)
def folla(): # a hall full of cockatiels that chat, and the murmur under it
    n = N_(11); X = np.array([rumore(n, [(140, -16), (320, -2), (650, 0), (1300, -7), (3000, -18), (8000, -36)], 11 + c) * np.clip(1 + .22 * lento(n, 5, 13 + c) + .15 * lento(n, 1, 15), .3, 2) for c in (0, 1)]) * .30; r = rng(9)
    for _ in range(120):
        d = .07 + .16 * r.random(); f = 1700 * 2 ** (r.random() * .95); g = tiel([(0, f), (d * .4, f * (1 + .35 * r.random())), (d, f * (.75 + .3 * r.random()))], [(0, 0), (d * .15, 1), (d * .7, .7), (d, 0)], seme=int(r.integers(999))); l, e = pan(r.random() * 2 - 1); i = r.random() * n; k = .05 + .30 * r.random() ** 2.2; somma(X[0], i, g * l * k); somma(X[1], i, g * e * k)
    W = [np.fft.irfft(np.fft.rfft(X.mean(0)) * np.fft.rfft(filtro(rng(3 + c).normal(size=N_(1.3)), 'band', (250, 5000), 1) * np.exp(-np.arange(N_(1.3)) / SR * 5), n), n) for c in (0, 1)]; W = np.array(W); giro('folla', X + W / W.std() * X.std() * .7, -23, 80)
def festa(): # everybody is happy: wings that clap, whistles
    n = N_(2.8); X = np.zeros((2, n)); r = rng(4); e = lambda t: float(np.interp(t, [0, .25, 1.5, 2.8], [.2, 1, .8, 0]))
    for _ in range(420): i = r.random() * 2.6; g = filtro(r.normal(size=N_(.02)), 'band', (700 + 900 * r.random(), 3400), 1) * np.exp(-np.arange(N_(.02)) / SR * 260) * e(i) * (.3 + r.random()); l, d = pan(r.random() * 2 - 1); somma(X[0], i * SR, g * l) if i < 2.7 else 0; somma(X[1], i * SR, g * d) if i < 2.7 else 0
    for _ in range(26): i = r.random() * 2.1; d = .16 + .3 * r.random(); f = 1700 + 1300 * r.random(); g = tiel([(0, f), (d * .5, f * 1.4), (d, f * 1.05)], [(0, 0), (.02, 1), (d * .7, .8), (d, 0)], seme=int(r.integers(99))) * e(i) * .30 * (.3 + r.random()); l, k = pan(r.random() * 1.8 - .9); somma(X[0], i * SR, g * l); somma(X[1], i * SR, g * k)
    y = np.array([coda(X[c], 1.0, .5, .02, .3, 5 + c)[c] for c in (0, 1)]); colpo('festa', y, -14, .002, .5)
def metro(): # the train of the underground: wheels on iron, the joints of the rails two by two, a motor that sings
    n = N_(4.8); r = rng(3); X = np.array([rumore(n, [(35, -4), (80, 0), (220, -1), (520, -5), (1200, -9), (3200, -20), (9000, -38)], 11 + c) * np.clip(1 + .20 * lento(n, 8, 13 + c), .4, 1.9) for c in (0, 1)]) * .55; t = np.arange(n) / SR; X += due(sum(np.sin(2 * PI * f * t + f) * a for f, a in ((580, .05), (585, .04), (1160, .03), (290, .05))))
    for i in range(4):
        for d in (0, .115): g = satura(modi([118, 262, 610, 1480, 2900], [.12, .10, .07, .05, .03], [1, .8, .5, .3, .16], .16, 5 + i, .5), 1.4) * 2.1; somma(X[0], (i * 1.2 + d) * SR, g); somma(X[1], (i * 1.2 + d + .0006) * SR, g)
    giro('metro', X, -20, 80)
def treno(): # four breaths of steam for every turn of the wheels, the first one stronger; rods that clank
    n = N_(1.2); X = np.zeros((2, n)); r = rng(5)
    for i in range(4):
        m = N_(.29); t = np.arange(m) / SR; k = (1, .72, .86, .70)[i]
        for c in (0, 1): g = scivola(r.normal(size=m), np.interp(t, [0, .04, .29], [520, 980, 420]), .7) * inv(t, [(0, 0), (.014, 1), (.09, .55), (.29, 0)]); g += filtro(r.normal(size=m), 'band', (90, 260), 1) * np.exp(-t * 14) * 1.2; somma(X[c], i / 4 * n, g / 1.2 * k)
        somma(X[0], (i / 4 + .11) * n, modi([830, 1650, 2700], [.07, .05, .03], [.3, .2, .1], .1, i) * .5); somma(X[1], (i / 4 + .13) * n, modi([760, 1490, 2500], [.07, .05, .03], [.3, .2, .1], .1, i + 5) * .5)
    giro('treno', satura(X * .6, 1.2), -18, 80)
def sbuffo(): # one breath of steam
    m = N_(.42); t = np.arange(m) / SR; r = rng(5); x = scivola(r.normal(size=m), np.interp(t, [0, .04, .42], [520, 980, 380]), .7) * inv(t, [(0, 0), (.014, 1), (.10, .5), (.42, 0)]) + filtro(r.normal(size=m), 'band', (90, 260), 1) * np.exp(-t * 14) * 1.2; colpo('sbuffo', coda(x, .5, .6, .01, .12), -17, .002, .15)
def fischio(): # the whistle of the engine: five pipes blown together
    n = N_(1.9); t = np.arange(n) / SR; b = inv(t, [(0, 0), (.09, .8), (.25, 1), (1.45, .92), (1.75, 0), (1.9, 0)]); g = 1 - .055 * np.exp(-t * 16) - .03 * np.clip(t - 1.45, 0, 1) * 3; x = np.zeros(n)
    for f, a in ((466, 1), (554, .9), (698, .8), (831, .55), (1109, .30)): p = fase(f * g * (1 + .0012 * lento(n, 7, int(f)))); x += a * (np.sin(p) + .28 * np.sin(2 * p) + .10 * np.sin(3 * p))
    x = x * b * (1 + .06 * lento(n, 24, 3)) + rumore(n, [(600, -14), (1800, 0), (5000, -4), (12000, -18)], 5) * b * .55; colpo('fischio', coda(x, 2.6, .6, .09, .36), -15, .004, .8)
def nave(): n = N_(2.6); t = np.arange(n) / SR; b = inv(t, [(0, 0), (.16, .8), (.5, 1), (2.0, .95), (2.5, 0)]); p = fase(116.5 * (1 - .03 * np.exp(-t * 9)) * (1 + .002 * lento(n, 6, 3))); x = sum(np.sin(k * p + k) * a for k, a in enumerate((1, .9, .8, .55, .42, .3, .2, .14, .1), 1)) + .7 * sum(np.sin(k * p * 1.189 + k) * a for k, a in enumerate((.9, .8, .6, .4, .3, .2), 1)); colpo('nave', coda(satura(x * b * .3, 1.5), 3.2, .75, .12, .42), -15, .01, 1.0)
def campana(f, sec, seme=1, forza=.05): return modi([f * k for k in (.5, 1, 1.19, 1.5, 2.0, 2.52, 3.01, 4.1, 5.4)], [sec * k for k in (1, .85, .55, .45, .42, .28, .2, .12, .08)], [.5, .8, .55, .35, .8, .35, .22, .14, .08], sec, seme, forza)
def campane():
    colpo('campana', coda(campana(392, 3.4), 2.2, .6, .04, .22), -17, .0005, .8); colpo('rintocco', coda(campana(262, 4.6, 3, .03) + .12 * campana(131, 4.6, 4, 0), 1.8, .7, .03, .25), -16, .001, 1.4)
    x = np.zeros(N_(1.9)); [somma(x, i * .115 * SR, campana(1180 if i % 2 else 1245, .55, i, .08) * (1 if i < 12 else .5)) for i in range(13)]; colpo('campanello', coda(x, .9, .4, .02, .2), -18, .0005, .3)
def clacson(): t = T_(.42); x = sum(np.sin(2 * PI * f * k * t + k) / k ** .7 for f in (392, 494) for k in range(1, 12)) * inv(t, [(0, 0), (.012, 1), (.36, .9), (.42, 0)]); colpo('clacson', coda(filtro(satura(x * .2, 1.4), 'band', (260, 3600), 1), .8, .5, .02, .16), -17, .002, .2)
def ingranaggi(): # big iron wheels and a motor under the bridge
    n = N_(4); t = np.arange(n) / SR; X = np.array([rumore(n, [(40, -12), (100, -2), (260, 0), (800, -12), (3000, -30)], 11 + c) for c in (0, 1)]) * .22; m = sum(np.sin(2 * PI * f * t + f) * a for f, a in ((50, .35), (100, .3), (150, .2), (247, .16), (494, .08))); X += due(m * .30)
    for i in range(18): g = modi([190, 460, 980, 2100], [.13, .10, .06, .03], [1, .7, .4, .2], .16, 20 + i, .3) * (.9 if i % 3 else 1.5); l, d = pan(.4 if i % 2 else -.4); somma(X[0], i / 18 * n, g * l); somma(X[1], i / 18 * n, g * d)
    giro('ingranaggi', X, -21, 72)
# ---------- wood, stone, glass, metal
def tonfo(): # something heavy that lands: low, but with enough above 150 Hz to be heard from the loudspeaker of a phone
    n = N_(.8); t = np.arange(n) / SR; r = rng(9); p = fase(np.interp(t, [0, .05, .35, .8], [215, 128, 88, 76])); x = satura((np.sin(p) + .45 * np.sin(2 * p + .5)) * inv(t, [(0, 0), (.005, 1), (.09, .62), (.42, 0)]) * 1.5, 1.9) * .8; x += filtro(r.normal(size=n), 'band', (140, 700), 1) * np.exp(-t * 15) * .75; x += filtro(r.normal(size=n), 'band', (700, 2600), 1) * np.exp(-t * 42) * .4; colpo('tonfo', coda(x, .7, .8, .01, .12), -14, .0006, .15)
def legno(): colpo('legno', modi([212, 418, 690, 1180, 1900], [.12, .09, .06, .04, .02], [1, .8, .5, .3, .15], .2, 3, .35), -15, .0004, .06)
def schianto(): # planks that break
    n = N_(.9); x = np.zeros(n); r = rng(5)
    for d, k in ((0, 1), (.03, .7), (.055, .8), (.10, .5), (.17, .45), (.24, .3), (.36, .2), (.5, .12)): f = 180 * 2 ** (r.random() * 1.3); somma(x, d * SR, modi([f, f * 2.2, f * 3.9, f * 7.1], [.10, .07, .04, .02], [1, .7, .5, .3], .16, int(d * 100), .9) * k); m = N_(.05); somma(x, d * SR, filtro(r.normal(size=m), 'band', (900, 5200), 1) * np.exp(-np.arange(m) / SR * 80) * k * 1.1)
    colpo('schianto', coda(x, .5, .5, .01, .14), -14, .0004, .2)
def pietra(): n = N_(.6); t = np.arange(n) / SR; x = modi([96, 205, 372, 810, 1500], [.24, .18, .10, .05, .03], [1, .7, .5, .3, .2], .6, 3, .7) + filtro(rng(2).normal(size=n), 'band', (240, 2400), 1) * np.exp(-t * 34) * .7; colpo('pietra', satura(x, 1.4), -15, .0004, .1)
def vetro(): # a glass falls to pieces
    n = N_(1.3); x = np.zeros(n); r = rng(7)
    for i in range(46): d = .55 * r.random() ** 2.4; f = 1900 * 2 ** (r.random() * 2.1); k = math.exp(-d * 4) * (.3 + r.random()) * (1.4 if i < 5 else .6); somma(x, d * SR, modi([f, f * 1.48, f * 2.31], [.20 * r.random() + .04, .08, .05], [1, .5, .3], .26, i, .12) * k)
    x[:N_(.02)] += r.normal(size=N_(.02)) * np.exp(-np.arange(N_(.02)) / SR * 260) * 1.6; colpo('vetro', coda(x, .8, .2, .01, .16), -15, .0003, .3)
def brindisi(): # crystal against crystal, three sizes
    for i, f in enumerate((1180, 1490, 940)): x = np.zeros(N_(1.6)); g = lambda h: modi([h, h * 1.004, h * 2.32, h * 4.25, h * 6.6], [1.4, 1.2, .7, .35, .2], [.7, .5, .45, .22, .1], 1.5, i, .10); somma(x, 0, g(f)[:N_(1.5)]); somma(x, N_(.006), g(f * 1.21)[:N_(1.5)] * .7); colpo(f'brindisi{i + 1}', coda(x, 1.0, .3, .01, .16), -20, .0004, .4)
def stoviglie(): # plates and spoons that jump when a kart lands on the table
    n = N_(1.1); x = np.zeros(n); r = rng(3)
    for i in range(15): d = .6 * r.random() ** 1.6; f = 1250 * 2 ** (r.random() * 1.8); s = r.random() < .4; somma(x, d * SR, modi([f, f * (2.76 if s else 1.62), f * (5.4 if s else 2.7)], [.30 if s else .09, .16 if s else .05, .06], [1, .5, .3], .34, i, .15) * math.exp(-d * 2.4) * (.3 + .7 * r.random()))
    colpo('stoviglie', coda(x, .6, .3, .01, .15), -16, .0004, .25)
def ferro(): colpo('ferro', coda(modi([310, 642, 1105, 1690, 2480, 3900, 5600], [1.1, .9, .7, .5, .4, .25, .15], [.7, 1, .8, .6, .45, .3, .2], 1.2, 4, .4), 1.0, .3, .02, .2), -16, .0004, .4)
def catena(): x = np.zeros(N_(1.0)); r = rng(6); [somma(x, .8 * r.random() ** .9 * SR, modi([f := 1500 * 2 ** (r.random() * 1.3), f * 1.57, f * 2.4], [.06, .04, .03], [1, .7, .4], .08, i, .2) * (.3 + .7 * r.random())) for i in range(26)]; colpo('catena', coda(x, .5, .3, .01, .14), -18, .0004, .2)
# ---------- the house
def porta(): # an old door turns on its hinges: it sticks and slips, faster and slower
    n = N_(1.7); t = np.arange(n) / SR; r = rng(8); f = np.interp(t, [0, .15, .55, .8, 1.15, 1.5, 1.7], [44, 95, 168, 120, 205, 90, 40]) * (1 + .10 * lento(n, 14, 3)); p = np.cumsum(f) / SR; k = np.flatnonzero(np.diff(np.floor(p))); s = np.zeros(n); s[k] = .5 + r.random(len(k)) * .8; ir = modi([262, 548, 905, 1420, 2130, 3050], [.05, .045, .04, .03, .02, .015], [.6, 1, .9, .7, .4, .25], .07, 2); x = np.convolve(s, ir)[:n] * inv(t, [(0, 0), (.08, .7), (.5, 1), (.75, .45), (1.1, .95), (1.7, 0)]); colpo('porta', coda(x, 1.5, .6, .03, .30), -17, .003, .4)
def portone(): # the two wings of a door thrown open: a blow, the air, the wall
    n = N_(1.3); t = np.arange(n) / SR; x = satura(modi([84, 172, 305, 560, 1050], [.32, .24, .15, .09, .05], [1, .9, .6, .4, .2], 1.3, 3, .8) * 1.2, 1.5); w = scivola(rumore(n, [(100, 0), (4000, -12)], 5), np.interp(t, [0, .2, 1.3], [520, 260, 160]), 1.0); x += w / w.std() * .20 * inv(t, [(0, 0), (.04, 1), (.5, 0)]); somma(x, N_(.21), modi([140, 330, 720], [.18, .10, .05], [.5, .35, .2], .3, 4, .3)); colpo('portone', coda(x, 1.9, .65, .03, .34), -13, .0008, .5)
def orologio(): # the tall clock: tick and tock, in its case of wood
    n = N_(2); X = np.zeros(n)
    for i, k in enumerate((1, .86)): g = modi([3150 * k, 4680 * k, 6900 * k], [.016, .011, .007], [1, .7, .4], .03, 2 + i, .3) * .6; b = modi([236 * k, 410 * k, 735 * k], [.10, .07, .04], [1, .6, .35], .16, 5, .0) * .55; somma(X, i * SR + 60, g); somma(X, i * SR + 90, b); somma(X, i * SR + N_(.055), g * .22)
    ir = filtro(rng(4).normal(size=N_(.9)), 'band', (200, 3500), 1) * np.exp(-np.arange(N_(.9)) / SR * 7); W = np.fft.irfft(np.fft.rfft(X) * np.fft.rfft(ir, n), n); giro('orologio', X + W / W.std() * X.std() * .22, -27, 48)
def padella(): # something fries
    n = N_(6); X = np.array([rumore(n, [(900, -26), (2400, -7), (5200, 0), (9500, -4), (15000, -16)], 11 + c) * np.clip(1 + .22 * lento(n, 9, 13 + c), .3, 2) for c in (0, 1)]) * .40; X += grani(n, 330, (.0008, .004), 1800, 9000, 5, .7, 2.0) * 1.3; X += grani(n, 26, (.004, .016), 600, 2400, 7, .5, 1.6) * .8; giro('padella', X, -25, 72)
def tostapane(): # the lever, the springs, the little bell
    n = N_(1.3); x = np.zeros(n); t = T_(.5); somma(x, 0, modi([520, 1240, 2600], [.05, .04, .02], [1, .7, .4], .08, 2, .7)); s = np.zeros(len(t))
    for k, (f, a) in enumerate(((236, 1), (505, .6), (980, .4), (1730, .22))): s += a * np.sin(fase(f * (1 + .9 * np.exp(-t * 22)))) * np.exp(-t * (7 + 2 * k)) * (1 + .5 * np.sin(2 * PI * 31 * t)) * np.minimum(1, (.5 - t) * 12)
    somma(x, N_(.02), s * .55); somma(x, N_(.10), modi([2093, 4190, 5870], [1.0, .5, .25], [.9, .3, .15], 1.1, 5, .1) * .7); colpo('tostapane', coda(x, .7, .4, .01, .16), -14, .0004, .3)
def budino(): # the jelly: a deep wobble that takes the kart and gives it back
    n = N_(1.25); t = np.arange(n) / SR; f = 128 * (1 + .55 * np.minimum(1, t / .22)) * (1 + .22 * np.sin(2 * PI * 8.5 * t) * np.exp(-t * 2.4)); p = fase(f); x = (np.sin(p) + .5 * np.sin(2 * p + .4) + .22 * np.sin(3 * p)) * inv(t, [(0, 0), (.02, 1), (.35, .65), (1.25, 0)]); B = bolle(n, 40, .006, .016, 3, 1, .6, 1, 0, lambda k: math.exp(-k * 9)); x += B[0] / (B[0].std() + 1e-9) * .16; x[:N_(.05)] += filtro(rng(2).normal(size=N_(.05)), 'low', 900, 1) * np.exp(-np.arange(N_(.05)) / SR * 90) * .9; colpo('budino', satura(x, 1.4), -14, .0008, .2)
def lenzuolo(): # a sheet that rises by itself, and somebody under it who says "ooh"
    n = N_(2.2); t = np.arange(n) / SR; f = np.interp(t, [0, .5, 1.3, 2.2], [262, 392, 370, 247]) * (1 + .020 * np.sin(2 * PI * 5.3 * t)); x = voce(f, 2.2, [(380, 130, 1), (800, 200, .55), (2300, 500, .10)], 14, .8, .25, inv(t, [(0, 0), (.35, .9), (1.4, 1), (2.2, 0)]), .05) * .8; w = scivola(rumore(n, [(100, 0), (6000, -12)], 6), np.interp(t, [0, .7, 2.2], [360, 900, 420]), 1.3); x += w / w.std() * .10 * inv(t, [(0, 0), (.15, 1), (1.2, .5), (2.2, 0)]); colpo('lenzuolo', coda(x, 2.0, .6, .04, .42), -17, .01, .6)
def lente(): # everything becomes bigger: a chord that opens like a fan
    n = N_(1.5); t = np.arange(n) / SR; x = np.zeros(n)
    for i, k in enumerate((0, 4, 7, 11, 14)): p = fase(196 * 2 ** (k / 12) * 2 ** (np.minimum(1, t / .55) * 1.0 - 1) * (1 + .003 * np.sin(2 * PI * (4 + i) * t))); x += (np.sin(p) + .4 * np.sin(2 * p) + .18 * np.sin(3 * p)) * inv(t, [(0, 0), (.08 + .05 * i, .7), (.6, 1), (1.5, 0)]) * .3
    x += filtro(rng(3).normal(size=n), 'band', (2500, 9000), 1) * inv(t, [(0, 0), (.5, .10), (1.3, 0)]); colpo('lente', coda(x, 1.2, .3, .02, .28), -16, .004, .4)
def indizio(): # a clue is found: two dark notes and one that asks
    n = N_(1.7); x = np.zeros(n); [somma(x, d * SR, modi([f, f * 2, f * 3.01, f * 4.2], [s, s * .5, s * .3, s * .15], [1, .34, .16, .08], s, 3, .06) * k) for d, f, s, k in ((0, 293.7, .8, .8), (.13, 349.2, .8, .85), (.29, 493.9, 1.3, 1))]; colpo('indizio', coda(x, 1.5, .5, .03, .30), -16, .001, .5)
def pagina(): n = N_(.55); t = np.arange(n) / SR; w = scivola(rng(5).normal(size=n), np.interp(t, [0, .2, .55], [2100, 4300, 1700]), .9) * inv(t, [(0, 0), (.05, .5), (.18, 1), (.25, .35), (.34, .8), (.42, .25), (.55, 0)]) * np.clip(1 + .5 * lento(n, 40, 6), .1, 2.4); colpo('pagina', w, -19, .002, .1)
TUTTI = [citta, folla, festa, metro, treno, sbuffo, fischio, nave, campane, clacson, ingranaggi, tonfo, legno, schianto, pietra, vetro, brindisi, stoviglie, ferro, catena, porta, portone, orologio, padella, tostapane, budino, lenzuolo, lente, indizio, pagina]
if __name__ == '__main__':
    for f in TUTTI:
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
