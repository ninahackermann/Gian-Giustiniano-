"""Il brano della battaglia delle uova: "Neon e gusci", re minore, 132 battute: basso elettronico che rotola, arpeggi, tastiere larghe che respirano con la cassa, rullante con la coda tagliata
come negli anni '80, una voce sintetica che canta il motivo e, al centro, una calopsita che lo fischia. Melodia e armonia nostre, suoni fatti tutti da qui. python arena_musica.py cartella -> arena.wav, arena.mp3"""
from orchestra import *
import orchestra as O
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Studio(132., 48, .5); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia'
# ---------- gli strumenti elettrici: somma di armonici, con un filtro che si muove ----------
def sega(f, n, fc, voci=1, scorda=.0, pari=1., ris=.0, seme=0): # fc: fin dove arriva la luce, istante per istante (Hz)
    t = np.arange(n) / SR; r = np.random.default_rng(seme + int(f)); y = np.zeros(n); fm = fc.max()
    for k in range(voci):
        g = f * 2 ** (((k - (voci - 1) / 2) / max(1, (voci - 1) / 2) if voci > 1 else 0) * scorda / 1200)
        for h in range(1, int(min(44, 13500 / g, fm * 3.2 / g + 2)) + 1):
            z = g * h / fc; y += (pari if h % 2 == 0 else 1.) / h / np.sqrt(1 + z ** 5) * (1 + ris * np.exp(-((z - 1) / .22) ** 2)) * np.sin(2 * PI * g * h * t + r.random() * 6.28 * (voci > 1))
    return y / voci ** .5
def _m(c, f):
    if c not in memo: memo[c] = f()
    return memo[c]
def bassone(m, v, dur, i=0): # il basso che rotola: corto, rotondo, con il filtro che si chiude di colpo
    def f():
        n = int((dur + .05) * SR); t = np.arange(n) / SR; fc = 420 + (1500 + 2300 * v) * np.exp(-t / .070); y = sega(mt(m), n, fc, 1, 0, .85, .9) + .55 * np.sin(2 * PI * mt(m) * t); y *= (1 - np.exp(-t / .002)) * np.minimum(1, np.exp(-(t - dur) / .012)); return np.tanh(fine(y, .006) * 1.25) * v * .62
    return _m(('ba', m, round(v, 1), round(dur * 40)), f)
def goccia(m, v, dur, i=0): # l'arpeggio: una corda di luce
    def f():
        n = int(.34 * SR); t = np.arange(n) / SR; fc = 500 + (2600 + 3600 * v) * np.exp(-t / .060); y = sega(mt(m), n, fc, 2, 9, .35, .5, 3) * np.exp(-t / .105) * (1 - np.exp(-t / .0015)); return fine(y) * v * .55
    return _m(('go', m, round(v, 1)), f)
def tastiera(m, v, dur, i=0): # le tastiere larghe
    n = int((dur + .35) * SR); t = np.arange(n) / SR; fc = 700 + 2100 * v * (1 - np.exp(-t / .45)); y = sega(mt(m), n, fc, 5, 17, 1., .15, 11 + i); return fine(y * (1 - np.exp(-t / .05)) * np.minimum(1, np.exp(-(t - dur) / .11))) * v * .34
def botta(m, v, dur, i=0): # l'accordo corto
    def f():
        n = int((min(dur, .28) + .10) * SR); t = np.arange(n) / SR; fc = 900 + 4200 * v * np.exp(-t / .09); y = sega(mt(m), n, fc, 3, 14, 1., .2, 7) * (1 - np.exp(-t / .002)) * np.exp(-t / .16); return fine(y) * v * .5
    return _m(('bo', m, round(v, 1), round(dur * 20)), f)
def campana(m, v, dur, i=0): # campanella di vetro (una frequenza che ne scuote un'altra)
    def f():
        n = int(1.1 * SR); t = np.arange(n) / SR; g = mt(m); y = np.sin(2 * PI * g * t + 2.4 * v * np.exp(-t / .16) * np.sin(2 * PI * g * 3.5 * t)) * np.exp(-t / .30) + .3 * np.sin(2 * PI * g * 2.005 * t) * np.exp(-t / .18); return fine(y * (1 - np.exp(-t / .001))) * v * .5
    return _m(('ca', m, round(v, 1)), f)
O.FIATI['guida'] = dict(pari=.92, pend=.86, luce=5600, F=[(700, 500, .55), (1900, 900, .65), (3600, 1200, .40)], aria=.0, att=.006, ril=.045, vib=(5.7, .17), N=40)
O.FIATI['fischio'] = dict(pari=.34, pend=2.2, luce=9000, F=[(1500, 1400, .8)], aria=.030, att=.018, ril=.055, vib=(6.6, .30), N=5)
def guida(chi, E, pan=0., g=1., eco=.4, seme=1): # la voce sintetica: due uguali, appena scordate, larghe
    for k in (0, 1): fiati(chi, [(b, d, m + (.055 if k else -.055), v, st) for b, d, m, v, st in E], 'guida', pan + (.28 if k else -.28), g * .72, eco, seme + k)
    for k, (d, q) in enumerate(((.75, .26), (1.5, .11))): fiati('eco', [(b + d, dd, m, v, st) for b, dd, m, v, st in E], 'guida', .7 if k else -.7, g * q, .5, seme + 7 + k)
# ---------- i colpi ----------
def _colpo(nome, sec, f): return _m(nome, lambda: (lambda t: fine(f(t)))(np.arange(int(sec * SR)) / SR))
gran = _colpo('gran', .30, lambda t: np.tanh((np.sin(2 * PI * (47 * t + 3.6 * (1 - np.exp(-t / .020)) + .9 * (1 - np.exp(-t / .055)))) * np.exp(-t / .105) + .62 * np.sin(2 * PI * (225 * t + .5 * (1 - np.exp(-t / .010)))) * np.exp(-t / .030) + banda(rumore(len(t)), 1500, 6500) * np.exp(-t / .0032) * .60) * 1.6))
rulla = _colpo('rulla', .30, lambda t: (np.sin(2 * PI * (188 * t + .55 * (1 - np.exp(-t / .012)))) * np.exp(-t / .060) * .85 + banda(rumore(len(t)), 1100, 9000) * (np.exp(-t / .040) + .34 * (t < .165) * np.exp(-np.maximum(t - .15, 0) / .004))) * .8)
mani = _colpo('mani', .20, lambda t: sum(banda(rumore(len(t)), 900, 5200) * (t >= d) * np.exp(-np.maximum(t - d, 0) / q) for d, q in ((0, .006), (.011, .006), (.023, .055))) * .55)
chiuso = [_colpo('ch%d' % k, .06, lambda t: passa(rumore(len(t)), 7200, 'high') * np.exp(-t / .014) * .5) for k in range(3)]; aperto = _colpo('ap', .26, lambda t: passa(rumore(len(t)), 6400, 'high') * np.exp(-t / .085) * .45)
tam = lambda f: _colpo('tam%d' % f, .34, lambda t: np.sin(2 * PI * (f * t + f * .012 * (1 - np.exp(-t / .03)))) * np.exp(-t / .12) + banda(rumore(len(t)), 500, 3000) * np.exp(-t / .006) * .3)
schianto = _colpo('schianto', 2.2, lambda t: passa(rumore(len(t)), 3800, 'high') * (np.exp(-t / .5) * .30 + np.exp(-t / .05) * .35))
def sale(bat, su=1.): # il soffio che sale prima di una parte nuova
    n = int(bat * Q * SR); t = np.arange(n) / n; r = rumore(n); y = np.zeros(n); k = 24
    for i in range(k): f = 500 * 14 ** (i / k); w = np.exp(-.5 * ((t * k - i) / 1.6) ** 2); y += passa(banda(r, f, f * 1.7), 11000) * w
    f = np.cumsum(180 * 9 ** t) / SR; return (y * .9 + .25 * np.sin(2 * PI * f)) * t ** 2 * su
# ---------- la musica ----------
ACC = dict(Dm='A3+D4+F4', Bb='Bb3+D4+F4', F='A3+C4+F4', C='G3+C4+E4', Gm='Bb3+D4+G4', A7='A3+C#4+G4', Am='A3+C4+E4', Eb='Bb3+Eb4+G4'); BAS = dict(Dm=38, Bb=34, F=41, C=36, Gm=43 - 12, A7=33, Am=33, Eb=39 - 12)
A = ['Dm', 'Bb', 'F', 'C', 'Gm', 'Dm', ('Bb', 'C'), 'A7']; B = ['Bb', 'C', 'Am', 'Dm', 'Bb', 'C', 'F', 'A7']; C = ['Gm', 'Dm', 'Eb', 'Bb', 'Gm', 'Dm', 'Eb', 'A7']
MA = 'D5/e A4/s D5/s F5/e A5/q> G5/e F5/e E5/e | F5/e D5/s F5/s Bb5/e A5/q> F5/e D5/q | C5/e A4/s C5/s F5/e A5/q> G5/e F5/e G5/e | E5/e C5/s E5/s G5/e C6/q> Bb5/e G5/e E5/e | D5/e Bb4/s D5/s G5/e Bb5/q> A5/e G5/e F5/e | A5/e F5/s A5/s D6/e C6/q> A5/e F5/e D5/e | F5/e. G5/e. A5/e Bb5/e> A5/e G5/e. E5/e. G5/e | A5/q*> E5/e C#5/e E5/e A5/q'
MB = 'D6/h> C6/q Bb5/q | C6/q* G5/e E5/q G5/q | A5/q* C6/e E6/q> C6/q | D6/h* A5/q | Bb5/q D6/q F6/q*> E6/e | E6/h C6/q G5/q | A5/q C6/q F6/q> E6/q | E6/q C#6/q A5/h'
MC = 'G5/s A5/s Bb5/q* D6/h> | D6/s C6/s A5/q* F5/h | G5/e Bb5/e Eb6/q> D6/q Bb5/q | F6/q*> D6/e Bb5/h | Bb5/s C6/s D6/q* G6/h> | F6/e E6/e D6/q A5/h | G6/q*> F6/e Eb6/e D6/e C6/e Bb5/e | A5/e C#6/e E6/e G6/e A6/h>'
RB = '-/h -/e F5/s G5/s Bb5/q | -/h -/e G5/s C6/s E6/q | -/h -/e E5/s A5/s C6/q | -/e F5/e A5/e D6/e F6/e D6/e A5/e F5/e | -/h -/e Bb5/s D6/s F6/q | -/h -/e C6/s E6/s G6/q | -/h -/e C6/s F6/s A6/q | -/e A5/e C#6/e E6/e G6/e E6/e C#6/e A5/e'
for t in (MA, MB, MC, RB): assert abs(lunga(t) - 32) < 1e-6, (lunga(t), t[:60])
note_ = lambda n: [e[2] for e in leggi(ACC[n] + '/q')]
cala = lambda chi: [(j * 4 + z * 2, 4 / (1 if isinstance(c, str) else 2), n) for j, c in enumerate(chi) for z, n in enumerate([c] if isinstance(c, str) else c)]
ROTOLA = [(0, 0, 1.), (.5, 0, .62), (.75, 0, .72), (1, 12, .92), (1.5, 0, .66), (2, 0, .9), (2.25, 0, .6), (2.75, 0, .74), (3, 12, .92), (3.5, 7, .74), (3.75, 0, .66)]; GIRO = [0, 1, 2, 3, 2, 1, 4, 3, 0, 2, 1, 3, 2, 4, 3, 1]; cassa_ = []
def grancassa(b, g=1.): metti('cassa', bt(b), gran, 0, .95 * g, .02); cassa_.append((b, g))
for k, (chi, forza) in enumerate([(A, .80), (A, .88), (B, .84), (C, .60), (A, .95), (B, 1.)]):
    o = k * 32; largo = k in (2, 5); calma = k == 3
    for b, d, n in cala(chi):
        N = note_(n); r = BAS[n]; r = r + 12 if r < 33 else r
        for p, q, v in ROTOLA:
            if p < d and not (calma and b < 16 and p not in (0, 1.5, 2, 3.5)): colpi('basso', [(o + b + p, .42 if calma else .22, r + q, v * (.75 if calma else 1), False)], bassone, 0, .92, .05, 0)
        for z, m in enumerate(N): colpi('tastiere', [(o + b, d * .98, m + (12 if z == 0 and largo else 0), .62 + .2 * largo, False)], tastiera, -.55 + .55 * z, .62 if largo else .46, .5, 0)
        G = N + [N[0] + 12, N[1] + 12]
        for i in range(int(d * 4)):
            if k == 0 and i % 4 == 3: continue
            x = o + b + i / 4; m = G[GIRO[i % 16]] + 12; v = (.52 if i % 4 else .72) * (.9 if k in (0, 2) else 1.); colpi('arpeggio', [(x, .2, m, v, False)], goccia, -.35 if i % 2 else .35, .60, .25, 0); colpi('eco', [(x + .75, .2, m, v * .5, False)], goccia, .7 if i % 2 else -.7, .32, .3, 0)
        if not calma and not largo:
            for p in ((.5, 1.5, 2.75) if d > 2 else (.5, 1.5)): [colpi('accordi', [(o + b + p, .25, m + 12, .62 * forza, False)], botta, -.3 + .3 * z, .42, .5, 0) for z, m in enumerate(N)]
    for j in range(32):
        x = o + j; ult = j >= 30
        if not calma: grancassa(x, forza)
        elif j < 16 and j % 4 in (0,) or 16 <= j < 28 and j % 2 == 0: grancassa(x, .8)
        if j % 2 and not calma or calma and j % 4 == 2 and j < 28: metti('rullante', bt(x), rulla, 0, .72 * forza ** .5, .38); (metti('mani', bt(x), mani, .1, .5, .4) if k >= 1 else None)
        if calma and j < 16: metti('piatti', bt(x + .5), chiuso[j % 3], .3, .46, .1); continue
        for z in range(4):
            if z == 2: metti('piatti', bt(x + .5), aperto, .25, .52 * forza, .1)
            else: metti('piatti', bt(x + z / 4), chiuso[(j + z) % 3], .25 if z % 2 else -.2, (.44 if z == 0 else .30) * forza, .06)
    metti('schianto', bt(o), schianto, -.2, .62 if k else .5, .3)
    for i in range(8 if k in (1, 3, 5) else 4): z = 32 - (8 if k in (1, 3, 5) else 4) / 4 + i / 4; metti('tamburi', bt(o + z), tam([310, 310, 250, 250, 200, 200, 155, 155][i if k in (1, 3, 5) else i * 2]), -.5 + i * .14, .42, .35)
    if k in (1, 3, 5): metti('sale', bt(o + 28), sale(4), 0, .20 if k != 3 else .28, .4)
guida(T, leggi(MA, 0, .76), 0, .60, .35, 2)
guida(T, leggi(MA, 32, .78), 0, .56, .35, 21); fiati('fischio', leggi(MA, 32, .55, 12), 'fischio', .20, .50, .6, 31); colpi('campane', leggi('A5/q* F5/q* D5/q | D6/q* Bb5/q* F5/q | A5/q* F5/q* C5/q | C6/q* G5/q* E5/q | Bb5/q* G5/q* D5/q | A5/q* F5/q* D5/q | D6/q* C6/q* Bb5/q | C#6/q* A5/q* E5/q', 32, .60, 12), campana, -.35, .34, .7, 0)
guida(T, leggi(MB, 64, .80), 0, .54, .5, 41); colpi('campane', leggi(RB, 64, .66), campana, .40, .46, .7, 0)
fiati(T, leggi(MC, 96, .84), 'fischio', -.05, .56, .75, 51); fiati('eco', leggi(MC, 96.75, .50), 'fischio', .65, .20, .6, 52); fiati('eco', leggi(MC, 97.5, .40), 'fischio', -.65, .12, .6, 53)
guida(T, leggi(MA, 128, .84), 0, .56, .35, 61); guida('sopra', leggi(MA, 128, .60, 12), 0, .34, .5, 71); guida('sotto', [(b, d, m - (3 if (m % 12) in (5, 7, 0, 10) else 4), v, st) for b, d, m, v, st in leggi(MA, 128, .56)], .1, .30, .3, 81); fiati('fischio', leggi('-/w | -/h* D6/s F6/s A6/e | -/w | -/h* E6/s G6/s C7/e | -/w | -/h* A6/s F6/s D6/e | -/w | -/h E6/s G6/s A6/q*', 128, .60), 'fischio', .35, .60, .8, 91)
guida(T, leggi(MB, 160, .86), 0, .52, .5, 101); fiati('fischio', leggi(MB, 160, .56, 12), 'fischio', .22, .50, .7, 111); colpi('campane', leggi(RB, 160, .72), campana, .40, .50, .7, 0)
# le tastiere, il basso e gli echi si fanno piccoli a ogni colpo di cassa: e' quello che fa muovere la testa
d_ = np.ones(L); r_ = int(.30 * SR); c_ = np.arange(r_) / SR; f_ = 1 - .62 * np.exp(-c_ / .012) * 0 - .60 * (np.exp(-c_ / .085))
for b, g in cassa_:
    i = int(bt(b) * SR) % L; m = min(r_, L - i); d_[i:i + m] = np.minimum(d_[i:i + m], 1 - (1 - f_[:m]) * g); (d_.__setitem__(slice(0, r_ - m), np.minimum(d_[:r_ - m], 1 - (1 - f_[m:]) * g)) if m < r_ else None)
for k_, q_ in (('tastiere', 1.), ('basso', .75), ('arpeggio', .45), ('accordi', .6), ('eco', .6)): ST.f[k_].x *= 1 - (1 - d_) * q_
ST.eco.x *= 1 - (1 - d_) * .5
if __name__ == '__main__': ST.esci(os.path.join(W, 'arena'), 1.6, 5600, 1.5, sezioni=6)
