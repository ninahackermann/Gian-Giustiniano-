# Hansel and Gretel: two children who giggle, shout for joy and say a few words. A whole small throat is computed here: the folds that open and close, the breath between them, a mouth as long as a
# child's (its resonances a third higher than a man's) that moves from one letter to the next. Nobody's voice was recorded or copied. Then their little noises: a skip, a bite, a bush, the cream.
from base import *
SEDE = {'i': (400, 2950, 3650, 4700), 'e': (570, 2480, 3350, 4600), 'E': (770, 2230, 3300, 4550), 'a': (1000, 1680, 3050, 4500), 'o': (610, 1130, 3000, 4400), 'u': (440, 1050, 2900, 4300)} # where a child's mouth resonates
# the letters: where the mouth is (None: already where the next one wants it), voice, breath, noise and its place (Hz, width)
LETTERE = {**{k: (v, 1, .05, 0, 0, 0) for k, v in SEDE.items()}, 'j': (SEDE['i'], .75, .04, 0, 0, 0), 'w': (SEDE['u'], .7, .04, 0, 0, 0), 'v': ((340, 1400, 2720, 4300), .27, .02, .035, 3200, 4200), 'm': ((300, 1250, 2500, 4100), .30, 0, 0, 0, 0),
    'r': ((520, 1800, 2500, 4300), .22, .02, 0, 0, 0), 's': ((420, 2300, 3300, 4500), 0, .02, .55, 7600, 2600), 'z': ((420, 2300, 3300, 4500), 0, .02, .62, 6900, 2700), 'g': ((300, 2300, 3000, 4300), .14, 0, 0, 0, 0), 'G': (None, .30, .05, .55, 2500, 900), 'q': (None, 0, 0, 0, 0, 0), 'K': (None, 0, .25, .75, 1700, 800), 'h': (None, 0, .55, .05, 3400, 2600), '_': (None, 0, 0, 0, 0, 0)}
def liscia(x, sec): k = max(3, N_(sec) | 1); h = np.hanning(k + 2)[1:-1]; return np.convolve(np.pad(x, k // 2, 'edge'), h / h.sum(), 'valid')
def pieghe(f, r, aperte=.62): # the folds of the throat: one breath of air at each turn, that closes sharply (computed four times finer, so that nothing false gets in)
    q = 4; F = np.repeat(f, q); p = np.cumsum(F) / (SR * q); g = p % 1; a = g / aperte; d = np.where(g < aperte, 2 * a - 3 * a * a, 0); K = np.floor(p).astype(int); d *= (1 + .05 * r.normal(size=K[-1] + 2))[K]; u = np.where(g < aperte, 6.75 * (a * a - a ** 3), 0); return sg.resample_poly(d, 1, q)[:len(f)], u[::q][:len(f)]
def bocca(x, F, B, passo=32): # the mouth: one resonance after the other, all of them moving
    for i in range(len(F)):
        f = F[i]; b = B[i]; z = np.zeros(2); y = np.zeros_like(x)
        for k in range(0, len(x), passo): w = min(f[k], SR * .44); C = -math.exp(-2 * PI * b[k] / SR); D = 2 * math.exp(-PI * b[k] / SR) * math.cos(2 * PI * w / SR); y[k:k + passo], z = sg.lfilter([1 - D - C], [1, -D, -C], x[k:k + passo], zi=z)
        x = y
    return x
def parla(frase, tono, chi=1., voce=1., fiato=1., seme=1, mano=0, fine=.16): # frase: [(letter, seconds)...], tono: [(second, Hz)...]; chi: how small the mouth is (1 = she, .94 = he)
    d = [s for _, s in frase]; n = N_(sum(d)); r = rng(seme); t = np.arange(n) / SR; f = 2 ** np.interp(t, [a for a, _ in tono], np.log2([b for _, b in tono])); f = liscia(f, .03) * (1 + .007 * lento(n, 9, seme) + .004 * lento(n, 45, seme + 1, 15))
    T = np.zeros((4, n)); V, H, R, C, W = (np.zeros(n) for _ in range(5)); i = 0; L = [q for q, _ in frase]
    for k, (q, s) in enumerate(frase):
        P, v, h, rr, c, w = LETTERE[q]
        if P is None: P = next((LETTERE[z][0] for z in L[k + 1:] if LETTERE[z][0]), None) or next(LETTERE[z][0] for z in L[k::-1] if LETTERE[z][0])
        j = min(n, i + N_(s)); T[:, i:j] = np.array(P)[:, None] * chi; V[i:j], H[i:j], R[i:j], C[i:j], W[i:j] = v, h, rr, c or 5000, w or 2500; i = j
    T[:, i:] = T[:, max(0, i - 1)][:, None]; T = np.array([liscia(x, .050) for x in T]); T[0] = np.maximum(T[0], f * 1.04); V, H = liscia(V, .020), liscia(H, .018); e = np.clip((n / SR - t) / fine, 0, 1); e = e * e * (3 - 2 * e); V *= e * (.80 + .20 * np.clip(t / .05, 0, 1)); H = H * e + .10 * np.clip((.24 - (n / SR - t)) / .2, 0, 1) * e * (V > .02); R = liscia(R, .009); C = np.where(C > 0, C, 5000)
    g, u = pieghe(f, r); g = filtro(g, 'low', 3600, 1); w = r.normal(size=n); x = g * V * voce + (w * .22 * (.25 + u) * V * .16 + w * .16 * H) * fiato # (the breath comes when the folds are open)
    B = [70 + .10 * T[0], 90 + .045 * T[1], 150 + .04 * T[2], np.full(n, 330.)]; x = bocca(x, [*T, np.full(n, 6100. * chi)], [*B, np.full(n, 700.)]); x = np.diff(x, prepend=0) * 3.2 + x * .5 # (the lips let the high notes out)
    if R.max() > 0:
        s = np.zeros(n)
        for c in sorted(set(C[R > .004])): w0 = float(W[C == c][0]); s += filtro(r.normal(size=n), 'band', (max(300, c - w0 / 2), min(15500, c + w0 / 2)), 1) * np.where(C == c, R, 0)
        x += s * .34
    if mano: x = filtro(x, 'low', mano, 2) # a hand on the mouth
    return x / (np.abs(x).max() + 1e-9)
def insieme(sec, *P): # several voices, each from its own moment and its own side: (second, how loud, side, sound)
    X = np.zeros((2, N_(sec)))
    for t0, a, p, x in P: l, d = pan(p); i = N_(t0); m = min(len(x), X.shape[1] - i); X[0, i:i + m] += x[:m] * a * l; X[1, i:i + m] += x[:m] * a * d
    return X
def aria(X, rt=.45, u=.16, buio=.5): Y = [coda(x, rt, buio, .010, u, 9 + 5 * i) for i, x in enumerate(X)]; return np.array([Y[0][0] * .8 + Y[1][0] * .2, Y[0][1] * .2 + Y[1][1] * .8]) if False else np.array([Y[0][0], Y[1][1]])
EVVIVA = [('e', .11), ('v', .10), ('i', .27), ('v', .07), ('a', .38)]; GRAZIE = [('g', .04), ('G', .014), ('r', .030), ('a', .22), ('q', .06), ('z', .095), ('j', .06), ('e', .32)]; QUI = [('E', .14), ('i', .14), ('_', .06), ('s', .10), ('j', .06), ('a', .17), ('m', .08), ('o', .13), ('q', .06), ('K', .024), ('w', .06), ('i', .34)]
def a_voce(): # their words: she a little higher, he a little lower and a moment later
    e = lambda k: [(0, 300 * k), (.11, 340 * k), (.21, 400 * k), (.34, 455 * k), (.48, 420 * k), (.58, 370 * k), (.72, 330 * k), (.93, 255 * k)]
    colpo('evviva', aria(insieme(1.05, (0, 1, -.28, parla(EVVIVA, e(1), seme=3)), (.040, .88, .30, parla(EVVIVA, e(.84), .94, seme=8)))), -14, .002, .15)
    g = lambda k: [(0, 300 * k), (.08, 340 * k), (.20, 380 * k), (.34, 345 * k), (.50, 360 * k), (.64, 410 * k), (.84, 285 * k)]
    colpo('grazie', aria(insieme(.95, (0, 1, -.25, parla(GRAZIE, g(1), seme=13)), (.018, .85, .28, parla(GRAZIE, g(.82), .94, seme=18)))), -15, .002, .15)
    q = lambda k: [(0, 320 * k), (.11, 420 * k), (.28, 340 * k), (.44, 330 * k), (.60, 345 * k), (.80, 325 * k), (.98, 350 * k), (1.14, 440 * k), (1.36, 320 * k)]
    X = insieme(1.5, (0, 1, -.2, parla(QUI, q(1), seme=23)), (.022, .62, .25, parla(QUI, q(.84), .94, seme=28))); X = filtro(X, 'low', 5200, 1); colpo('ehi_qui', np.array([coda(x, .65, .45, .030, .22, 31 + 7 * i)[i] for i, x in enumerate(X)]), -15, .002, .3) # from inside the oven: a room of bricks around them
def risatine(): # two who try not to laugh, with a hand on the mouth
    def ride(colpi, passo, f0, chi, seme, mano, L='i'):
        r = rng(seme); x = np.zeros(N_(passo * colpi + .25))
        for k in range(colpi):
            q = k / max(1, colpi - 1); a = (.72 + .5 * math.sin(PI * min(1, q * 1.25))) * (1 - .45 * q); f = f0 * (1.10 - .20 * q) * (1 + .03 * r.normal()); d = .062 + .016 * r.random(); y = parla([('h', .040), (L, d), ('h', .022)], [(0, f * .96), (.055, f * 1.09), (.13, f * .86)], chi, seme=seme + k * 3, fiato=1.5, mano=mano); y *= inv(np.arange(len(y)) / SR, [(0, .15), (.030, .55), (.055, 1), (.085, .8), (.128, 0)]); somma(x, (k * passo * (1 + .06 * q) + .006 * r.normal() * (k > 0)) * SR, y * a)
        return x
    X = insieme(1.32, (0, 1, -.3, ride(7, .118, 560, 1, 5, 3300)), (.21, .85, .32, ride(6, .136, 455, .94, 60, 2700, 'e')), (.92, .55, -.3, ride(3, .112, 600, 1, 90, 3300))); w = rng(2).normal(size=N_(.09)); s = filtro(w, 'band', (900, 3400), 1) * np.sin(PI * np.arange(len(w)) / len(w)) ** 2 * .16; X[0, :len(s)] += s; X[1, :len(s)] += s * .5; colpo('risatine', aria(X, .35, .12), -17, .002, .12)
def passi(): # a skip on stone (the toe, then the sole), and the bite of somebody who has found out what the door is made of
    n = N_(.13); x = np.zeros(n); r = rng(4)
    for t0, a, f, k in ((0, .55, (1300, 3200), 260), (.017, 1, (520, 1700), 150)): i = N_(t0); m = N_(.07); q = np.arange(m) / SR; x[i:i + m] += a * filtro(r.normal(size=m), 'band', f, 1) * np.exp(-q * k)
    b = modi([210, 335], [.07, .05], [1, .6], .10); x[N_(.017):N_(.017) + len(b)] += b * .55; colpo('saltello', coda(x, .3, .5, .006, .12), -20, .0008, .05)
    n = N_(.24); x = np.zeros(n)
    for t0, a in ((0, 1), (.013, .7), (.030, .8), (.052, .4), (.078, .25)): i = N_(t0); m = N_(.030); q = np.arange(m) / SR; w = r.normal(size=m); x[i:i + m] += a * (filtro(w, 'band', (1500, 4200), 1) * np.exp(-q * 330) * 1.5 + filtro(w, 'band', (600, 1500), 1) * np.exp(-q * 200))
    y = parla([('m', .05), ('a', .05), ('m', .05)], [(0, 420), (.07, 480), (.15, 380)], .97, seme=6, mano=1500); x[N_(.03):N_(.03) + len(y)] += y * inv(np.arange(len(y)) / SR, [(0, 0), (.05, 1), (.15, 0)]) * .30; colpo('gnam', coda(x, .25, .5, .005, .10), -17, .0005, .05)
def cose(): # the bush that is shaken, the little cloud, the cream, the napkin that opens
    n = N_(.75); q = np.arange(n) / n; a = np.clip(np.interp(q, [0, .05, .22, .34, .46, .62, 1], [0, 1, .35, .75, .25, .35, 0]), 0, 1); X = grani(n, 520, (.004, .020), 1700, 6800, 14, .7, 1.2, lambda k: float(np.interp(k, q[::200], a[::200]))) + np.array([rumore(n, [(500, -26), (1500, -8), (3400, 0), (7000, -8), (13000, -26)], 41 + c) * a ** 1.4 for c in (0, 1)]) * .10; colpo('cespuglio', X, -18, .004, .2)
    n = N_(.75); t = np.arange(n) / SR; w = rng(8).normal(size=n); x = scivola(w, np.interp(t, [0, .10, .45, .75], [480, 2300, 1500, 900]), .8) * inv(t, [(0, 0), (.018, 1), (.10, .55), (.32, .16), (.55, 0)]); x /= np.abs(x).max(); b = np.sin(fase(np.interp(t, [0, .16], [190, 95]))) * np.exp(-t * 20) * .55; r = rng(11); y = x * .8 + b
    for k in range(9): i = N_(.05 + .034 * k + .02 * r.random()); f = [1568, 1976, 2349, 2637, 3136, 3520, 3951, 4699, 5274][k]; g = modi([f, f * 2.76], [.22, .08], [1, .25], .3) * .075; m = min(len(g), n - i); y[i:i + m] += g[:m]
    colpo('puff', coda(y, .6, .4, .01, .22), -17, .002, .2)
    n = N_(.62); t = np.arange(n) / SR; w = rng(17).normal(size=n); x = np.sin(fase(np.interp(t, [0, .05, .2], [230, 130, 82]))) * np.exp(-t * 15) * 1.1 + scivola(w, np.interp(t, [0, .06, .35], [1300, 620, 340]), 1.1) * inv(t, [(0, 0), (.006, 1), (.07, .6), (.30, .12), (.5, 0)]) * 1.7; X = due(satura(x / np.abs(x).max(), 1.6)) * .8 + bolle(n, 90, .003, .010, 5, 1.1, .2, 1.3, .7, lambda q: math.exp(-((q - .22) / .16) ** 2)) * .5 + grani(n, 260, (.003, .012), 700, 2600, 6, .6, 1.3, lambda q: math.exp(-q * 5)) * .25; colpo('splat', X, -15, .001, .15)
    n = N_(.55); t = np.arange(n) / SR; w = rng(21).normal(size=n); fl = 1 + .85 * np.sin(2 * PI * 33 * t * (1 - .35 * t)) * inv(t, [(0, 0), (.07, 1), (.4, .5)]); x = filtro(w, 'band', (350, 1500), 1) * inv(t, [(0, 0), (.05, .8), (.085, 1), (.13, .45), (.45, 0)]) * fl + filtro(rng(22).normal(size=n), 'band', (1800, 5200), 1) * inv(t, [(0, 0), (.055, .15), (.075, 1), (.095, .3), (.3, 0)]) * .9; b = np.sin(fase(np.interp(t, [0, .07, .25], [120, 190, 105]))) * inv(t, [(0, 0), (.07, 0), (.082, 1), (.28, 0)]) * .8; colpo('paracadute', coda(satura(x / np.abs(x).max() + b, 1.3), .4, .5, .01, .14), -17, .003, .12)
TUTTI = [passi, cose, risatine, a_voce]; NOMI = 'saltello gnam cespuglio puff splat paracadute risatine evviva ehi_qui grazie'
if __name__ == '__main__':
    for f in TUTTI: f()
