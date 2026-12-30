# Water, snow, fire, air: the sounds that never stop.
from base import *
def cascata(): # a wall of water: a deep roar, masses that burst on the pool, and a mist of small bubbles
    n = N_(9); X = np.zeros((2, n)); F = [45, 90, 180, 340, 620, 1100, 1900, 3200, 5200, 8200, 12500]; DB = [-1, 1, 0, -2, -4, -6.5, -9.5, -13, -17.5, -23, -31]; com = [banda(n, a / 1.42, a * 1.42, 500 + i) for i, a in enumerate(F)]
    for c in (0, 1):
        for i, (f, d) in enumerate(zip(F, DB)): X[c] += (banda(n, f / 1.42, f * 1.42, 10 + i + 40 * c) * .86 + com[i] * .5) * 10 ** (d / 20) * np.clip(1 + (.10 + .012 * i) * lento(n, 2.5 + i, 100 + i + 20 * c) + .10 * lento(n, .6, 300 + i), .4, 1.9)
    X /= X.std(); G = grani(n, 110, (.03, .11), 260, 2400, 5, .9, 1.2); X += G / G.std() * .34; B = bolle(n, 1500, .0011, .009, 7, 1.2); X += B / B.std() * .26; giro('cascata', satura(X * .5, 1.2), -17, 112)
def valanga(): # the snow comes down: the ground shakes, blocks knock on one another, the powder hisses and turns from side to side
    n = N_(8); r = rng(3); X = np.zeros((2, n))
    for c in (0, 1): lo = rumore(n, [(18, -12), (32, 0), (70, 0), (130, -7), (260, -20), (600, -44)], 11 + c) * np.clip(1 + .36 * lento(n, 1.3, 19) + .42 * lento(n, 5, 20) + .18 * lento(n, 11, 21 + c), .15, 2.6); X[c] += satura(lo * 1.1, 1.6) * 1.15
    for _ in range(int(8 * 15)): # the blocks
        f = 55 * 2 ** (r.random() * 1.9); m = N_(.16 + .12 * r.random()); t = np.arange(m) / SR; g = np.sin(2 * PI * f * (t - .9 * t * t)) * np.exp(-t * (18 + f * .12)) + .35 * r.normal(size=m) * np.exp(-t * 90); g[:30] *= np.linspace(0, 1, 30); g = satura(g * 1.4, 1.5) * r.exponential() * .62; l, d = pan(r.random() * 1.6 - .8); i = r.random() * n; somma(X[0], i, g * l); somma(X[1], i, g * d)
    gira = .55 * lento(n, .7, 31)
    for c in (0, 1): neve = rumore(n, [(500, -26), (1200, -9), (2600, 0), (5200, -1), (9000, -8), (15000, -24)], 41 + c) * np.clip(.62 + .30 * lento(n, 7, 42 + c) + (.32 if c else -.32) * gira, .05, 1.8); X[c] += neve * .30; X[c] += rumore(n, [(160, -20), (300, -3), (700, 0), (1300, -8), (3000, -30)], 51 + c) * .30 * np.clip(1 + .5 * lento(n, 9, 52 + c), .1, 2.4)
    X += grani(n, 55, (.004, .016), 900, 3800, 61, .9, 1.3) * .55; giro('valanga', satura(X * .42, 1.25), -16, 112)
def valanga_parte(): # the crack in the snow, the boom, then the first rush
    n = N_(3.2); t = np.arange(n) / SR; r = rng(8); x = np.zeros(n)
    for i in range(26): d = .004 + .22 * r.random() ** 1.7; m = N_(.05); q = np.arange(m) / SR; g = filtro(r.normal(size=m), 'band', (700, 5200)) * np.exp(-q * 160); somma(x, d * SR, g * (1.4 if i < 3 else .5) * r.random())
    b = np.sin(fase(np.interp(t, [0, .12, 1.4], [118, 62, 36]))) * inv(t, [(0, 0), (.012, 1), (.5, .45), (1.8, 0)]); x += satura(b * 1.6, 2.2) * .9; w = scivola(rumore(n, [(100, 0), (6000, -6), (16000, -20)], 4), np.interp(t, [0, .3, 2.2, 3.2], [240, 420, 1700, 1200]), 1.1); x += w / w.std() * .22 * inv(t, [(0, 0), (.25, .3), (1.9, 1), (3.2, 0)]); colpo('valanga_parte', coda(x, 1.9, .6, .03, .32), -13, .001, .5)
def mare(): # three waves of different size, each one swells, breaks and slides back over the sand
    n = N_(17); t = np.arange(n) / SR; X = np.zeros((2, n)); lo = [rumore(n, [(28, -8), (60, 0), (150, -2), (320, -12), (900, -34)], 11 + c) for c in (0, 1)]; me = [rumore(n, [(120, -22), (300, -4), (700, 0), (1500, -4), (3200, -15), (8000, -34)], 21 + c) for c in (0, 1)]; hi = [rumore(n, [(700, -30), (1800, -9), (3600, 0), (7000, -3), (11000, -12), (16000, -28)], 31 + c) for c in (0, 1)]
    for t0, k, p in ((1.6, 1.0, -.25), (7.3, .72, .35), (12.7, .88, .05)):
        d = (t - t0 + 17) % 17; d = np.where(d > 14.4, d - 17, d) # seconds from the moment it breaks
        a = np.interp(d, [-2.4, -.5, 0, .5, 2.2, 4], [0, .75, 1, .8, .25, 0]); b = np.interp(d, [-.7, -.12, .22, .9, 2.4, 4.4], [0, .35, 1, .62, .18, 0]); c = np.interp(d, [-.25, .15, .6, 1.7, 3.2, 5.6], [0, .45, 1, .55, .30, 0])
        for ch in (0, 1): q = 1 + (p if ch else -p) * .5; X[ch] += k * q * (lo[ch] * a * .62 + me[ch] * b * .80 * (1 + .16 * lento(n, 14, 41 + ch)) + hi[ch] * c ** 1.2 * .40 * (1 + .14 * lento(n, 22, 43 + ch)))
    spuma = lambda k: max(max(0, 1 - abs(((k * 17 - q + 17) % 17) - 1.9) / 2.2) for q in (1.6, 7.3, 12.7)); B = bolle(n, 900, .0005, .0045, 5, .5, .1, 1.1, .9, spuma); X += B / B.std() * .16; X += .035 * np.array([rumore(n, [(100, -6), (400, 0), (2000, -10), (8000, -26)], 51 + c) for c in (0, 1)]); giro('mare', satura(X * .5, 1.1), -20, 96)
def riva(): # still water that laps on wood and stones
    n = N_(9); X = bolle(n, 26, .0035, .022, 3, 1.1, .22, 1.2, .8, lambda k: .35 + .65 * (.5 + .5 * math.sin(2 * PI * k * 5)) ** 3); X /= X.std() + 1e-9
    for c in (0, 1): X[c] = X[c] * .8 + rumore(n, [(90, -14), (240, 0), (600, -5), (1600, -18), (5000, -40)], 21 + c) * .55 * np.clip(.5 + .5 * lento(n, 1.1, 22 + c), 0, 2)
    giro('riva', X, -23, 80)
def pioggia(): # thousands of drops: on the ground, on the leaves, in the puddles
    n = N_(8); X = np.array([rumore(n, [(180, -30), (500, -17), (1300, -8), (3000, -2), (6000, 0), (9500, -4), (15000, -18)], 11 + c) * np.clip(1 + .10 * lento(n, 3, 13 + c), .6, 1.5) for c in (0, 1)]) * .42; G = grani(n, 620, (.0015, .006), 1500, 8500, 21, .95, 1.7); X += G / G.std() * .5; B = bolle(n, 85, .0009, .0026, 31, .8, .25, 1.0, .95); X += B / B.std() * .20; giro('pioggia', X, -21, 96)
def vetri(): # the rain outside, heard from a room: a dull hiss, taps on the panes, a gutter
    n = N_(9); r = rng(5); X = np.array([rumore(n, [(90, -16), (240, -4), (520, 0), (1100, -9), (2400, -22), (6000, -44)], 11 + c) * np.clip(1 + .16 * lento(n, 2, 13 + c), .5, 1.6) for c in (0, 1)]) * .5
    for _ in range(9 * 34): f = 1500 * 2 ** (r.random() * 1.2); g = modi([f, f * 1.72, f * 2.9], [.020, .012, .008], [1, .5, .35], .035, 1, .5) * r.exponential() * .5; l, d = pan(r.random() * 1.8 - .9); i = r.random() * n; somma(X[0], i, g * l); somma(X[1], i, g * d)
    B = bolle(n, 30, .003, .010, 33, 1, .3, 1, .4); X += B / B.std() * .10; giro('vetri', X, -23, 80)
def aria_(n, F, larg, forza, seme, base=.05): # wind: a bank of narrow breaths, loud where the pitch of the gust is now
    C = 90 * 2 ** (np.arange(26) * .22); X = np.zeros((2, n))
    for c in (0, 1):
        for i, f in enumerate(C): a = np.exp(-((np.log2(f) - np.log2(F[c])) / larg) ** 2) * forza + base * (300 / f) ** .4; X[c] += banda(n, f / 1.08, f * 1.08, seme + i + 60 * c, .2) * a
    return X
def vento(): # gusts over the open land
    n = N_(12); g = .62 * lento(n, .34, 3) + .55 * lento(n, 1.0, 4, .3); F = [400 * 2 ** (.30 * g + .13 * lento(n, 2.2, 5 + c)) for c in (0, 1)]; X = aria_(n, F, .80, np.clip(.80 + .26 * g + .10 * lento(n, 5, 7), .30, 1.7), 10, .10); giro('vento', X, -23, 80)
def bufera(): # a snowstorm: higher, it whistles round the corners
    n = N_(11); g = .60 * lento(n, .5, 13) + .55 * lento(n, 1.6, 14, .5); F = [640 * 2 ** (.36 * g + .18 * lento(n, 3, 15 + c)) for c in (0, 1)]; X = aria_(n, F, .74, np.clip(.82 + .28 * g + .12 * lento(n, 7, 17), .30, 1.8), 200, .14); X /= X.std()
    f2 = 1050 * 2 ** (.42 * g + .06 * lento(n, 3, 18)); w = aria_(n, [f2, f2 * 1.03], .10, np.clip(g * .5 + .1, 0, 1.4) ** 1.6, 400, 0); X += w / w.std() * .20; X += np.array([rumore(n, [(1500, -22), (4000, -2), (8000, 0), (14000, -14)], 31 + c) * np.clip(.4 + .4 * g + .2 * lento(n, 6, 33 + c), 0, 2) for c in (0, 1)]) * .10; giro('bufera', X, -21, 96)
def corsa(): # the air that rushes past the ears at full speed, or under a sail
    n = N_(6); X = np.array([rumore(n, [(60, -10), (160, 0), (420, -1), (1000, -5), (2600, -11), (6500, -20), (14000, -36)], 11 + c) * np.clip(1 + .20 * lento(n, 9, 13 + c) + .14 * lento(n, 1.2, 15), .35, 1.9) for c in (0, 1)]); giro('corsa', X, -21, 80)
def lava(): # thick bubbles that swell and burst, with fire underneath
    n = N_(10); r = rng(4); X = np.array([satura(rumore(n, [(22, -4), (45, 0), (110, -3), (240, -14), (700, -36)], 11 + c) * np.clip(1 + .30 * lento(n, 2.4, 13 + c), .3, 2), 1.3) for c in (0, 1)]) * .55
    for _ in range(46): # blub
        f0 = 58 * 2 ** (r.random() * 1.5); d = .13 + .16 * r.random(); m = N_(d + .12); t = np.arange(m) / SR; f = f0 * (1 + .55 * (t / d) ** 3); g = np.sin(fase(np.minimum(f, f0 * 1.8))) * np.interp(t, [0, d * .3, d * .9, d, d + .1], [0, .55, 1, .8, 0]); q = N_(d); g[q:q + N_(.03)] += r.normal(size=N_(.03)) * np.exp(-np.arange(N_(.03)) / SR * 90) * 1.1; g = satura(g * 1.4, 1.8) * (.35 + .8 * r.random()); l, e = pan(r.random() * 1.6 - .8); i = r.random() * n; somma(X[0], i, g * l); somma(X[1], i, g * e)
    X += grani(n, 26, (.002, .010), 700, 4200, 21, .9, 1.8) * .7 + grani(n, 7, (.10, .30), 300, 1300, 22, .8, 1) * .30; giro('lava', X, -20, 96)
def fuoco(): # wood that burns: snaps in small crowds, the flame that flaps
    n = N_(8); L = np.clip(.5 + .8 * lento(n, 1.4, 5), .05, 2)[::1]; q = lambda k: min(1, L[int(k * n) % n] * .6); X = np.array([rumore(n, [(40, -10), (90, -1), (220, 0), (480, -7), (1300, -22)], 11 + c) * np.clip(1 + .42 * lento(n, 10, 13 + c), .2, 2.4) for c in (0, 1)]) * .22; X += grani(n, 190, (.0012, .008), 900, 5200, 21, .7, 1.9, q) * 1.5; X += grani(n, 24, (.006, .022), 380, 1500, 23, .5, 1.5, q) * 1.4; X += np.array([rumore(n, [(1500, -20), (4500, 0), (9000, -5), (15000, -20)], 31 + c) for c in (0, 1)]) * .035; giro('fuoco', X, -23, 80)
def ghiaccio_scatta(): # a long crack runs through the ice: the high tones arrive first
    n = N_(1.7); x = np.zeros(n); r = rng(6)
    for d0, k in ((.01, 1), (.13, .45), (.31, .6), (.52, .25)): m = N_(.55); t = np.arange(m) / SR + .004; g = np.sin(2 * PI * 150 * np.sqrt(np.maximum(0, .085 / t)) * t * 9) * np.exp(-t * 9) * np.minimum(1, t * 300); somma(x, d0 * SR, g * k); w = r.normal(size=N_(.012)) * np.linspace(1, 0, N_(.012)) ** 2; somma(x, d0 * SR, w * k * .7)
    colpo('ghiaccio', coda(filtro(x, 'high', 110), 1.6, .4, .02, .34), -15, .001, .4)
def tuono(nome, lontano, sec, seme): # a real lightning is a crooked line of thousands of small explosions: the near ones arrive first
    r = rng(seme); n = N_(sec); x = np.zeros((2, n)); p = np.array([lontano, 0, 0.]); d = np.array([.15, 0, 1.]); L = []
    for i in range(900):
        d += r.normal(size=3) * (.42, .42, .10); d /= np.linalg.norm(d); d[2] = abs(d[2]) if p[2] < 1500 else d[2] * .2; p = p + d * 5.5 * (.15 + 1.7 * r.random()); L.append(p.copy())
        if i % 90 == 60: q = p.copy(); e = d + r.normal(size=3) * .9; L += [q + e * 6 * (k + r.random()) for k in range(30)]
    L = np.array(L); D = np.linalg.norm(L, axis=1); D0 = D.min()
    for c, orecchio in enumerate(((0, -.4, 0), (0, .4, 0))):
        D_ = np.linalg.norm(L - orecchio, axis=1); a = (D0 / D_) * (.25 + r.random(len(L)) ** 2 * 1.6); i = ((D_ - D0) / 340 * SR).astype(int); k = i < n - 400; np.add.at(x[c], i[k], a[k])
    t = np.arange(-N_(.012), N_(.012)) / SR; N = sum(-t / s_ * np.exp(-(t / s_) ** 2 / 2) * k for s_, k in ((.0004, .5), (.0011, .8), (.0027, 1))); s = np.array([sg.fftconvolve(q, N)[:n] for q in x]); t = np.arange(n) / SR; chiaro = filtro(s, 'band', (300, 5200), 1) * np.exp(-t * (2.6 if lontano < 300 else 5)); buio = filtro(s, 'band', (28, 210 if lontano < 300 else 130), 1); s = buio / buio.std() * .7 + chiaro / chiaro.std() * (.55 if lontano < 300 else .22); y = np.array([coda(q, 2.6, .75, .05, .45, 7 + 3 * c)[c][:n] for c, q in enumerate(s)]); y *= inv(t, [(0, 1), (sec * .45, .8), (sec, 0)]); colpo(nome, satura(y / np.abs(y).max() * 1.1, 1.3), -12, .0005, 1.2)
def tuoni(): tuono('tuono_vicino', 160, 5.0, 3); tuono('tuono_lontano', 1300, 5.6, 5)
def tuffo(): # a big splash: the slap, the hole that closes, the drops that fall back
    n = N_(1.8); t = np.arange(n) / SR; r = rng(2); a = rumore(n, [(120, -6), (400, 0), (1500, -3), (5000, -9), (12000, -22)], 3) * inv(t, [(0, 0), (.008, 1), (.07, .55), (.35, .18), (1.1, 0)]); X = due(a) * .8; g = np.sin(fase(np.interp(t, [0, .10, .26], [150, 78, 170]))) * inv(t, [(0, 0), (.03, 1), (.18, .5), (.32, 0)]); X += due(satura(g * 1.5, 1.6)) * .55
    B = bolle(n, 900, .0009, .012, 5, 1.2, .2, 1.3, .8, lambda k: math.exp(-((k - .22) / .22) ** 2)); X += B / B.std() * .30; G = grani(n, 420, (.002, .010), 900, 6000, 7, .9, 1.5, lambda k: math.exp(-((k - .30) / .24) ** 2)); X += G / G.std() * .26; colpo('tuffo', X, -12, .001, .4)
def spruzzo(): n = N_(.75); t = np.arange(n) / SR; X = due(rumore(n, [(300, -10), (900, 0), (3000, -2), (8000, -10), (14000, -24)], 3) * inv(t, [(0, 0), (.012, 1), (.09, .4), (.4, 0)])) * .8; B = bolle(n, 900, .0008, .006, 5, 1.1, .2, 1.3, .8, lambda k: math.exp(-((k - .25) / .22) ** 2)); colpo('spruzzo', X + B / B.std() * .4, -14, .001, .25)
def attraverso(): # through the curtain of the waterfall: the roar on the head, then the ears full of water
    n = N_(1.9); t = np.arange(n) / SR; a = np.array([rumore(n, [(40, -2), (120, 0), (500, -3), (2000, -7), (7000, -15), (14000, -30)], 3 + c) for c in (0, 1)]) * inv(t, [(0, .15), (.22, .6), (.36, 1), (.62, .75), (1.0, .22), (1.9, 0)]); g = np.sin(fase(np.interp(t, [0, .3, .6, 1.2], [60, 95, 60, 45]))) * inv(t, [(0, 0), (.3, .9), (.8, .3), (1.4, 0)]); B = bolle(n, 700, .0015, .014, 9, 1.2, .25, 1.2, .8, lambda k: math.exp(-((k - .5) / .22) ** 2)); colpo('attraverso', satura(a + due(satura(g, 2)) * .5 + B / B.std() * .35, 1.1), -11, .02, .5)
def gocce(): # three drops in a cave
    for i, r in enumerate((.0034, .0027, .0042)): x = np.zeros(N_(1.3)); somma(x, 40, modi([5200, 7400], [.006, .004], [.35, .2], .02, 1, .25)); somma(x, N_(.018), bolla(r, 1, .42)); somma(x, N_(.062), bolla(r * .7, .35, .5)); colpo(f'goccia{i + 1}', coda(x, 1.3, .45, .03, .5, 11 + i), -20, .0005, .4)
TUTTI = [cascata, valanga, valanga_parte, mare, riva, pioggia, vetri, vento, bufera, corsa, lava, fuoco, ghiaccio_scatta, tuoni, tuffo, spruzzo, attraverso, gocce]
if __name__ == '__main__':
    for f in TUTTI:
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
