# Voices: cockatiels first of all, then sheep, gulls, dolphins, whales, the dog, the birds of the woods and of the jungle, crickets.
from base import *
def voce(f0, sec, F, arm=36, calo=1.1, ruvido=0, amp=None, soffio=0, seme=1): # a throat: harmonics of f0 (one value per sample) shaped by the mouth F = [(tone, width, strength)]
    n = N_(sec); f0 = np.broadcast_to(f0, n).astype(float); r = rng(seme); f = f0 * (1 + ruvido * .012 * lento(n, 60, seme + 1, 15)); p = fase(f); x = np.zeros(n)
    for k in range(1, arm + 1):
        g = k * f; ok = g < 16000
        if not ok.any(): break
        A = sum(a / (1 + ((g - c) / w) ** 2) for c, w, a in F) if F else 1; x += np.sin(k * p + (k * 1.7) % 6.28) * A * ok / k ** calo
    if ruvido: x *= np.clip(1 + ruvido * .30 * lento(n, 90, seme + 2, 25), 0, 2)
    if soffio: w = r.normal(size=n); x += sum(filtro(w, 'band', (max(60, c - l), c + l), 1) * a for c, l, a in (F or [(3000, 1500, 1)])) * soffio
    return x * (amp if amp is not None else 1)
def tiel(P, V, arm=(1, .16, .06), vib=0, fv=26, seme=1): # the whistle of a cockatiel: a nearly pure tone that slides (P: seconds and Hz, V: seconds and strength)
    n = N_(P[-1][0]); t = np.arange(n) / SR; s, f = zip(*P); lf = np.interp(t, s, np.log2(f)); k = N_(.012) | 1; h = np.hanning(k); lf = np.convolve(np.pad(lf, k // 2, 'edge'), h / h.sum(), 'valid')[:n]; f = 2 ** lf * (1 + vib * np.sin(2 * PI * fv * t) + .003 * lento(n, 45, seme, 10)); p = fase(f); x = sum(a * np.sin((i + 1) * p + i) for i, a in enumerate(arm)); return x * inv(t, V)
stanza = lambda x, rt=.5, u=.20: coda(x, rt, .5, .012, u)
def calopsite():
    colpo('cip1', stanza(tiel([(0, 1950), (.12, 2900), (.22, 2700), (.38, 2050)], [(0, 0), (.02, .8), (.14, 1), (.30, .7), (.38, 0)])), -17, .002, .2)
    colpo('cip2', stanza(tiel([(0, 2300), (.10, 2520), (.13, 2520), (.17, 3150), (.28, 2850), (.42, 2350)], [(0, 0), (.02, .9), (.10, .8), (.125, 0), (.16, 0), (.18, 1), (.32, .7), (.42, 0)])), -17, .002, .2)
    colpo('cip3', stanza(tiel([(0, 3300), (.09, 2550)], [(0, 0), (.012, 1), (.06, .6), (.09, 0)], (1, .22, .08))), -18, .002, .2)
    x = np.zeros(N_(.62))
    for i in range(7): somma(x, .078 * i * SR, tiel([(0, 2500 + 90 * i), (.03, 3150 + 70 * i), (.062, 2650 + 60 * i)], [(0, 0), (.01, .6 + .06 * i), (.045, .5), (.062, 0)], seme=i + 1))
    colpo('trillo', stanza(x), -18, .002, .2)
    n = N_(.46); t = np.arange(n) / SR; f = np.interp(t, [0, .07, .30, .46], [1450, 2150, 2050, 1500]); colpo('richiamo', stanza(voce(f, .46, [(2300, 1100, 1), (4600, 1500, .7), (7000, 1800, .3)], 6, .5, .9, inv(t, [(0, 0), (.02, 1), (.30, .85), (.46, 0)]), .05), .7, .26), -15, .002, .25)
    x = np.zeros(N_(1.1)); r = rng(4); q = 0
    for i in range(11): d = .05 + .05 * r.random(); f = 1900 + 900 * r.random(); somma(x, q * SR, tiel([(0, f), (d * .5, f * (1.1 + .25 * r.random())), (d, f * (.85 + .2 * r.random()))], [(0, 0), (.008, .5 + .4 * r.random()), (d * .7, .4), (d, 0)], seme=i + 1)); q += d + .012 + .03 * r.random()
    colpo('chiacchiera', stanza(orli(x[:N_(1.05)], .002, .09)), -19, .002, .2)
    colpo('gioia', stanza(tiel([(0, 1700), (.16, 2300), (.20, 2300), (.36, 3000), (.40, 2800), (.62, 3700), (.78, 3500), (1.0, 2500)], [(0, 0), (.03, .8), (.15, .8), (.18, 0), (.21, 0), (.24, .9), (.35, .9), (.38, 0), (.41, 0), (.45, 1), (.78, .9), (1, 0)], vib=.012), .8, .26), -16, .002, .3)
    n = N_(1.5); t = np.arange(n) / SR; f = np.interp(t, [0, .10, .30, .95, 1.5], [1300, 2300, 3050, 2900, 1150]) * (1 + .055 * np.sin(2 * PI * 11.5 * t) * inv(t, [(0, 0), (.25, 1), (1.1, 1), (1.5, .3)])); colpo('strillo', coda(voce(f, 1.5, [(2900, 1300, 1), (5600, 1700, .6)], 5, .4, .5, inv(t, [(0, 0), (.03, .9), (.4, 1), (1.1, .75), (1.5, 0)]), .04), 1.3, .4, .02, .36), -13, .002, .4) # the fright in the dining room
def pecore():
    for i, (f, s) in enumerate(((208, .95), (164, 1.15), (262, .70))): n = N_(s); t = np.arange(n) / SR; tr = np.sin(2 * PI * (8.4 + i) * t); fo = np.interp(t, [0, .10, s * .7, s], [.86, 1.06, 1.0, .84]) * f * (1 + .055 * tr); colpo(f'pecora{i + 1}', stanza(voce(fo, s, [(620, 170, 1), (1420, 260, .85), (2500, 420, .45), (3600, 600, .2)], 40, .75, .5, inv(t, [(0, 0), (.06, 1), (s * .72, .8), (s, 0)]) * (1 + .36 * tr), .03, 3 + i), .6, .18), -17, .004, .15)
def gabbiani():
    for i, L in enumerate(([.34, .30, .27, .24], [.62, .40])):
        x = np.zeros(N_(sum(L) + .10 * len(L) + .1)); q = 0
        for j, d in enumerate(L): t = T_(d); f = np.interp(t, [0, d * .22, d], [820, 1130 - 30 * j, 700 - 20 * j]); somma(x, q * SR, voce(f, d, [(1500, 520, 1), (3100, 800, .8), (5200, 1200, .3)], 12, .45, .55, inv(t, [(0, 0), (.02, 1), (d * .6, .7), (d, 0)]), .05, 5 + j) * (1 - .1 * j)); q += d + .07
        colpo(f'gabbiano{i + 1}', coda(x, 1.6, .5, .05, .30), -18, .003, .4)
def delfini():
    for i, P in enumerate(([(0, 5200), (.18, 8900), (.36, 7000), (.52, 9800)], [(0, 9200), (.14, 6100), (.30, 8200), (.44, 6500)])): colpo(f'delfino{i + 1}', coda(tiel(P, [(0, 0), (.04, 1), (P[-1][0] * .8, .8), (P[-1][0], 0)], (1, .12)), 1.0, .3, .02, .32), -19, .003, .3)
    x = np.zeros(N_(.9)); [somma(x, sum(.010 + .034 * (1 - k / 34) for k in range(j)) * SR, filtro(np.concatenate([[1.0], np.zeros(200)]), 'band', (3200, 9000), 1) * (.5 + .5 * math.sin(PI * j / 34))) for j in range(34)]; colpo('delfino_clic', coda(x, .5, .3, .01, .2), -21, .0005, .2)
def balene():
    for i, (P, s) in enumerate((([(0, 130), (.7, 210), (1.9, 172), (2.8, 96)], 2.8), ([(0, 340), (.5, 270), (1.1, 420), (1.7, 610), (2.1, 560)], 2.1))): t = T_(s); a, b = zip(*P); f = 2 ** np.interp(t, a, np.log2(b)); colpo(f'balena{i + 1}', coda(voce(f, s, [(260, 200, 1), (620, 300, .8), (1300, 500, .35)], 22, .9, .6, inv(t, [(0, 0), (.35, .9), (s * .7, 1), (s, 0)]), .03, 8 + i), 3.0, .7, .06, .5), -16, .02, .9)
def strido(): # a cockatiel that has had enough: two rough shouts, one over the other
    x = np.zeros(N_(.62))
    for d, s, a, b, c in ((0, .20, 1350, 2250, 1500), (.235, .30, 1450, 2500, 1250)):
        t = T_(s); g = voce(np.interp(t, [0, s * .28, s], [a, b, c]), s, [(2700, 1100, 1), (4600, 1500, .6), (7600, 2200, .22)], 9, .55, 1.7, inv(t, [(0, 0), (.012, 1), (s * .7, .85), (s, 0)]), .10, int(a)); somma(x, d * SR, g / np.abs(g).max())
    colpo('strido', stanza(x), -16, .002, .15)
def cane():
    x = np.zeros(N_(.62))
    for d, k in ((0, 1), (.27, .85)): t = T_(.17); f = np.interp(t, [0, .035, .17], [330, 520, 260]); somma(x, d * SR, voce(f, .17, [(720, 260, 1), (1500, 380, .7), (2700, 600, .3)], 26, .5, 1.6, inv(t, [(0, 0), (.012, 1), (.07, .7), (.17, 0)]), .22, 11) * k)
    colpo('cane', stanza(x, .5, .2), -15, .001, .15)
def cinguettio(r, x, i, forza, f0): # one phrase of a small bird of the woods: a syllable repeated, then another
    q = 0
    for _ in range(r.integers(1, 4)):
        d = .045 + .09 * r.random(); f = f0 * 2 ** (r.random() * 1.1 - .4); a, b = 2 ** (r.normal() * .22), 2 ** (r.normal() * .22); m = r.integers(2, 7); L, D = pan(r.random() * 1.8 - .9)
        for j in range(m): g = tiel([(0, f), (d * .5, f * a), (d, f * b)], [(0, 0), (d * .2, 1), (d * .7, .7), (d, 0)], (1, .08), seme=j + 1) * forza * (.7 + .3 * math.sin(PI * (j + .5) / m)); somma(x[0], i + q * SR, g * L); somma(x[1], i + q * SR, g * D); q += d + .02 + .025 * r.random()
        q += .10
def bosco(): # the birds of a garden in the morning, near and far
    n = N_(17); X = np.zeros((2, n)); r = rng(12)
    for i in range(22): cinguettio(r, X, (i + .8 * r.random()) / 22 * n, .10 + .5 * r.random() ** 2, 3300)
    ir = [filtro(rng(3 + c).normal(size=N_(.9)), 'band', (700, 6500), 1) * np.exp(-np.arange(N_(.9)) / SR * 6.5) for c in (0, 1)]; W = np.array([np.fft.irfft(np.fft.rfft(X.mean(0)) * np.fft.rfft(q, n), n) for q in ir]); X = X + W / W.std() * X.std() * .5; X += np.array([rumore(n, [(200, -16), (700, -5), (1800, 0), (4200, -5), (10000, -17)], 51 + c) * np.clip(.55 + .40 * lento(n, .4, 53 + c), 0, 2) for c in (0, 1)]) * X.std() * .42; giro('bosco', X, -24, 80)
def giungla(): # a tropical forest: insects like a veil, frogs like small bells, calls far away among the trees
    n = N_(18); X = np.zeros((2, n)); r = rng(5); t = np.arange(n) / SR
    for f, v, k, p in ((4700, 104, .8, -.6), (6300, 78, 1, .5), (7900, 131, .7, 0)): v = round(v * 18) / 18; g = banda(n, f * .93, f * 1.07, int(f), .15) * (.35 + .65 * np.clip(np.sin(2 * PI * v * t), 0, 1) ** 2) * np.clip(.6 + .45 * lento(n, .35, int(v)), 0, 1.8) * k; l, d = pan(p); X += np.array([g * l, g * d]) * .16
    for _ in range(9): # frogs
        f = 1050 * 2 ** (r.random() * .7); i = r.random() * n; l, d = pan(r.random() * 1.6 - .8); k = .15 + .3 * r.random()
        for j in range(r.integers(2, 6)): g = modi([f, f * 2.01], [.13, .06], [1, .25], .16) * k; somma(X[0], i + j * .21 * SR, g * l); somma(X[1], i + j * .21 * SR, g * d)
    lont = np.zeros(n)
    for _ in range(5): s = .5 + .5 * r.random(); q = T_(s); f = np.interp(q, [0, s * .3, s], [900, 1500 + 500 * r.random(), 950]); somma(lont, r.random() * n, voce(f, s, [(1700, 600, 1), (3300, 900, .6)], 9, .6, .9, inv(q, [(0, 0), (.05, 1), (s * .7, .7), (s, 0)]), .05, r.integers(99)) * .5)
    for _ in range(3): i = r.random() * n; [somma(lont, i + j * .30 * SR, np.sin(fase(np.interp(T_(.2), [0, .1, .2], [470, 520, 430]))) * np.sin(PI * T_(.2) / .2) * .24) for j in range(4)]
    for _ in range(6): cinguettio(r, X, r.random() * n, .06 + .16 * r.random(), 2300)
    for c in (0, 1): ir = filtro(rng(31 + c).normal(size=N_(1.4)), 'band', (300, 5000), 1) * np.exp(-np.arange(N_(1.4)) / SR * 4.6); W = np.fft.irfft(np.fft.rfft(lont + X.mean(0) * .4) * np.fft.rfft(ir, n), n); X[c] += W / W.std() * .075
    X += np.array([rumore(n, [(150, -18), (500, -6), (1400, 0), (3500, -6), (9000, -18)], 41 + c) * np.clip(.5 + .35 * lento(n, .5, 43 + c), 0, 2) for c in (0, 1)]) * .022; giro('giungla', X, -24, 88)
def grilli(): # a summer night
    n = N_(9); X = np.zeros((2, n)); r = rng(7)
    for f, ps, k, p in ((4350, 2.67, 1, -.7), (4720, 2.22, .7, .6), (4100, 3.0, .45, .1), (5050, 1.78, .35, -.2)):
        m = int(round(ps * 9)); l, d = pan(p)
        for i in range(m):
            for j in range(3): q = T_(.019); g = np.sin(2 * PI * f * (1 + .012 * r.normal() * .3) * q) * np.sin(PI * q / .019) ** .8 * k * (.7 + .15 * j); somma(X[0], (i / m) * n + j * .031 * SR, g * l); somma(X[1], (i / m) * n + j * .031 * SR, g * d)
    X += np.array([rumore(n, [(120, -10), (300, 0), (900, -10), (4000, -26)], 3 + c) for c in (0, 1)]) * .012; giro('grilli', X, -26, 80)
def gufo(): x = np.zeros(N_(2.0)); [somma(x, d * SR, np.sin(fase(np.interp(T_(s), [0, s * .3, s], [f * .94, f * 1.04, f * .90]))) * np.sin(PI * T_(s) / s) ** .7 * k) for d, s, f, k in ((0, .34, 392, .9), (.52, .13, 372, .5), (.70, .15, 378, .6), (.98, .52, 386, 1))]; colpo('gufo', coda(x + .16 * np.sign(x) * np.abs(x) ** 2, 1.8, .6, .05, .36), -19, .01, .5)
TUTTI = [calopsite, pecore, gabbiani, delfini, balene, strido, cane, bosco, giungla, grilli, gufo]
if __name__ == '__main__':
    for f in TUTTI:
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
