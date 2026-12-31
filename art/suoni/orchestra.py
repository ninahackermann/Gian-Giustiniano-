"""Una piccola orchestra suonata tutta da qui (nessun campione, nessuna melodia altrui): archi pizzicati e con l'arco, contrabbasso, clarinetto, fagotto, flauto, tromba con sordina, theremin,
vibrafono, celesta, glockenspiel, xilofono, clavicembalo, schiocchi di dita, spazzole, legnetti, triangolo, timpano. La usano villa_musica.py e dolci_musica.py.
Il brano gira in tondo: quello che esce dalla fine rientra dall'inizio, anche l'eco della sala."""
import math, os, re, subprocess, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt
SR = 44100; PI = math.pi; mt = lambda m: 440 * 2 ** ((m - 69) / 12); rg = np.random.default_rng(5)
def banda(y, f0, f1, o=2): return sosfilt(butter(o, [f0 / (SR / 2), min(.98, f1 / (SR / 2))], 'band', output='sos'), y)
def passa(y, f, t='low', o=2): return sosfilt(butter(o, f / (SR / 2), t, output='sos'), y)
rumore = lambda n: rg.normal(size=n)
class Traccia:
    def __init__(s, L): s.L = L; s.x = np.zeros((2, L))
    def metti(s, t, y, pan=0., g=1.):
        i = int(round(t * SR)) % s.L; n = len(y); l, r = math.cos((pan + 1) * PI / 4) * g * 1.414, math.sin((pan + 1) * PI / 4) * g * 1.414; k = 0
        while k < n: m = min(n - k, s.L - i); s.x[0, i:i + m] += y[k:k + m] * l; s.x[1, i:i + m] += y[k:k + m] * r; k += m; i = 0
form = lambda f, L: sum(a * np.exp(-.5 * ((f - c) / w) ** 2) for c, w, a in L)
fine = lambda y, s=.012: (y.__setitem__(slice(-int(s * SR), None), y[-int(s * SR):] * np.linspace(1, 0, int(s * SR))), y)[1]
# ---------- corde pizzicate ----------
CORPO = dict(violini=[(290, 70, 1.), (470, 110, .9), (1150, 380, .75), (2700, 900, .6)], viole=[(225, 60, 1.), (390, 90, .9), (900, 300, .7), (2100, 700, .5)], celli=[(105, 30, .8), (195, 50, 1.), (390, 110, .8), (720, 220, .55), (1600, 600, .35)])
memo = {}
def corda(f, T, n, v, corpo, p=.17, B=.00006, scuro=1.):
    t = np.arange(n) / SR; y = np.zeros(n); fase = 2 * PI * f * (t + .0045 * .02 * (1 - np.exp(-t / .02))); N = int(min(40, 9500 / f))
    for h in range(1, N + 1):
        fh = f * h * math.sqrt(1 + B * h * h); a = abs(math.sin(PI * h * p)) / h ** (.55 + .55 * (1 - v)) * (.22 + form(fh, corpo)) * math.exp(-fh / ((2000 + 3200 * v) * scuro)); d = 6.9 / T * (.42 + .58 * (fh / 700) ** .85); y += a * np.exp(-t * d) * np.sin(fase * (fh / f) + rg.random() * .9)
    return y * (1 - np.exp(-t / .0009))
def pizzico(m, v, tipo='violini', k=0): # una fila di strumenti: tre che non sono mai perfettamente insieme
    c = (m, round(v, 1), tipo, k % 3); f = mt(m)
    if c in memo: return memo[c]
    T = dict(violini=.62, viole=.80, celli=1.05)[tipo] * (62 / max(45, m)) ** .5; n = int(min(1.5, T * 1.15) * SR); y = np.zeros(n + 900)
    for _ in range(3):
        o = int(rg.random() * 520); g = f * 2 ** (rg.normal() * 4.5 / 1200); y[o:o + n] += corda(g, T * (.9 + .2 * rg.random()), n, v, CORPO[tipo]); q = int(.018 * SR); y[o:o + q] += banda(rumore(q), 500, 3800) * np.exp(-np.arange(q) / SR / .0035) * .10 * v
    y = fine(y) * v ** 1.2 / 2.2; memo[c] = y; return y
def basso(m, v, dur): # il contrabbasso, con il dito che si sente
    c = ('b', m, round(v, 1), round(dur * 10))
    if c in memo: return memo[c]
    f = mt(m); n = int(min(1.9, dur + .22) * SR); t = np.arange(n) / SR; y = corda(f, 1.9, n, v * .8, [(62, 22, .7), (98, 30, 1.), (180, 60, .85), (330, 120, .5), (700, 260, .30)], .21, .00012, .55); y += .30 * np.sin(2 * PI * f * 2 * t + .4) * np.exp(-t / .42) * (1 - np.exp(-t / .03)); q = int(.03 * SR); y[:q] += banda(rumore(q), 220, 1500) * np.exp(-np.arange(q) / SR / .006) * .16 * v
    y *= np.minimum(1, np.exp(-(t - dur) / .045)); y = np.tanh(fine(y) * .9) * v / 1.5; memo[c] = y; return y
def cembalo(m, v, dur):
    c = ('h', m, round(v, 1), round(dur * 10))
    if c in memo: return memo[c]
    n = int(min(2.2, dur + .16) * SR); t = np.arange(n) / SR; y = corda(mt(m), 1.8 * (60 / m) ** .6, n, 1., [(300, 200, .5), (1000, 500, .8), (2600, 1200, .9)], .11, .00003, 1.5) + .5 * corda(mt(m + 12) * 1.0006, 1.3 * (60 / m) ** .6, n, 1., [(1200, 600, .8), (3200, 1500, .8)], .13, .00003, 1.5); y *= np.minimum(1, np.exp(-(t - dur) / .018)); y = fine(y) * v / 3.4; memo[c] = y; return y
# ---------- lamine ----------
MODI = dict(vibrafono=([(1, 1, 3.2), (3.98, .16, .9), (9.9, .05, .25)], 260, .10), celesta=([(1, 1, 1.5), (2.0, .10, .8), (2.76, .20, .32), (5.4, .11, .12)], 900, .12), glocken=([(1, 1, 2.2), (2.756, .42, .9), (5.40, .20, .4), (8.93, .08, .2)], 2600, .10), xilofono=([(1, 1, .32), (3.01, .34, .13), (6.1, .15, .06)], 1500, .22), marimba=([(1, 1, .55), (3.93, .18, .14), (9.2, .05, .05)], 420, .12))
def lamina(m, v, tipo, k=0):
    c = (tipo, m, round(v, 1), k % 2)
    if c in memo: return memo[c]
    f = mt(m); L, dura, col = MODI[tipo]; T = L[0][2] * (72 / max(40, m)) ** .8; n = int(min(3.4, T * 1.1) * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for r, a, d in L:
        if f * r < 15000: d *= (72 / max(40, m)) ** .8; y += a * (.45 + .55 * v if r > 1 else 1) * np.exp(-6.9 * t / d) * np.sin(2 * PI * f * r * t + rg.random() * .6)
    if tipo == 'vibrafono': y *= 1 - .22 * (.5 + .5 * np.sin(2 * PI * 5.4 * t + k * 1.7)) * (1 - np.exp(-t / .1))
    q = int(.014 * SR); y[:q] += banda(rumore(q), dura, dura * 3.5) * np.exp(-np.arange(q) / SR / .0022) * col * v; y *= 1 - np.exp(-t / .0008); y = fine(y) * v / 1.5; memo[c] = y; return y
# ---------- fiati: un soffio solo per ogni frase, note legate, formanti, aria, vibrato che arriva dopo ----------
FIATI = dict(clarinetto=dict(pari=.16, pend=.82, luce=2300, F=[(420, 260, .5), (1500, 520, .55), (3100, 900, .28)], aria=.010, att=.028, ril=.045, vib=(4.9, .05), N=24), fagotto=dict(pari=1., pend=.55, luce=1900, F=[(470, 150, 2.0), (1150, 280, .75), (2100, 420, .35)], aria=.012, att=.022, ril=.050, vib=(5.2, .07), N=34), flauto=dict(pari=.8, pend=2.0, luce=4200, F=[(800, 700, .7)], aria=.045, att=.040, ril=.060, vib=(5.3, .16), N=10),
    sordina=dict(pari=1., pend=.30, luce=4600, F=[(1150, 330, 1.5), (2700, 700, .9)], aria=.010, att=.020, ril=.050, vib=(5.5, .12), N=26), theremin=dict(pari=.7, pend=2.6, luce=2600, F=[(700, 600, .5)], aria=.0, att=.09, ril=.16, vib=(6.1, .38), N=7), archi=dict(pari=1., pend=.95, luce=3000, F=[(290, 90, .6), (480, 140, .7), (1100, 420, .7), (2600, 900, .5)], aria=.012, att=.10, ril=.20, vib=(5.6, .13), N=22))
def fiato(note, tipo, seme=1, stacco=.05): # note: (inizio s, durata s, midi, forza)
    Q = FIATI[tipo]; r = np.random.default_rng(seme); fr = [[]]; note = sorted(note); passo = 32
    for n in note:
        if fr[-1] and n[0] - (fr[-1][-1][0] + fr[-1][-1][1]) > stacco: fr.append([])
        fr[-1].append(n)
    for F in fr:
        t0 = F[0][0] - .01; t1 = F[-1][0] + F[-1][1] + Q['ril'] * 4; nc = int((t1 - t0) * SR / passo) + 2; tc = np.arange(nc) * passo / SR + t0; P = np.full(nc, float(F[0][2])); A = np.zeros(nc); B = np.zeros(nc)
        for j, (a, d, m, v) in enumerate(F):
            q = tc >= a; x = tc[q] - a; pr = F[j - 1][2] if j else m - .35; scivolo = (.055 if tipo == 'theremin' else .009) if j else .018; P[q] = m + (pr - m) * np.exp(-x / scivolo); vib = np.clip((x - .16) / .30, 0, 1) * Q['vib'][1] * min(1, d / .45); P[q] += vib * np.sin(2 * PI * Q['vib'][0] * (1 + .02 * math.sin(j * 1.7)) * x + r.random()); e = 1 - np.exp(-x / Q['att']); s = v * (1 + .16 * np.exp(-x / .07)) * (1 - .10 * np.clip(x / max(d, .3), 0, 1)); prima = A[q][0] if j else 0.; A[q] = (prima * np.exp(-x / .022) * (.45 if j else 1) + s * e * (1 if j == 0 else 1 - .28 * np.exp(-x / .02))); f = tc >= a + d; A[f] *= np.exp(-(tc[f] - a - d) / Q['ril']) if j + 1 == len(F) or F[j + 1][0] - a - d > .012 else 1.
        n = nc * passo; t = np.arange(n) / SR; ic = np.arange(nc) * passo; Pn = np.interp(np.arange(n), ic, P) + .03 * passa(np.interp(np.arange(n), ic, r.normal(size=nc)), 9) ; An = np.interp(np.arange(n), ic, A); f = 440 * 2 ** ((Pn - 69) / 12); fase = 2 * PI * np.cumsum(f) / SR; y = np.zeros(n); fm = f.max()
        for h in range(1, Q['N'] + 1):
            if fm * h > 12500: break
            fh = f * h; w = (Q['pari'] if h % 2 == 0 else 1.) * h ** -Q['pend']; w *= min(1., .35 + .65 * (np.median(f) / 700)) if h % 2 == 0 and tipo == 'clarinetto' else 1.; y += w * (.30 + form(fh, Q['F'])) * np.exp(-fh / (Q['luce'] * (.55 + .75 * An))) * np.sin(fase * h + (h * h * .7) % 6.28)
        ar = banda(r.normal(size=n), 900, 6000) * Q['aria'] * (.6 + .4 * np.sin(fase)); y = (y + ar * 6) * An; yield t0, y * .55
def archi(note, voci=5, seme=3): # una fila con l'arco: la stessa frase suonata da piu' mani
    r = np.random.default_rng(seme)
    for k in range(voci):
        s = [(a + r.normal() * .010, d, m + r.normal() * .055, v) for a, d, m, v in note]
        for t0, y in fiato(s, 'archi', seme + k): yield t0, y / voci ** .6, (k / max(1, voci - 1) - .5) * .9
# ---------- colpi ----------
def _c(nome, f):
    if nome not in memo: memo[nome] = f()
    return memo[nome]
def _t(s): return np.arange(int(s * SR)) / SR
def schiocco(k=0): return _c('sc%d' % (k % 4), lambda: (lambda t: fine(banda(rumore(len(t)), 1500, 4200) * (.30 * np.exp(-t / .004) + 1.25 * (t > .013) * np.exp(-np.maximum(t - .013, 0) / .0075)) + .5 * (t > .013) * np.sin(2 * PI * (1950 + 130 * (k % 4)) * t) * np.exp(-np.maximum(t - .013, 0) / .009)))(_t(.09)))
def spazzola(k=0): return _c('sp%d' % (k % 3), lambda: (lambda t: fine(banda(rumore(len(t)), 1800, 9500) * (1 - np.exp(-t / .004)) * np.exp(-t / .055) * .5 + .25 * np.sin(2 * PI * 190 * t) * np.exp(-t / .03)))(_t(.24)))
def fruscio(sec): return _c('fr%.2f' % sec, lambda: (lambda t: fine(banda(rumore(len(t)), 2600, 9000) * np.sin(PI * np.clip(t / sec, 0, 1)) ** 1.5 * .30))(_t(sec)))
def piatto(k=0): # il piatto che va avanti: tante righe acute che non sono armoniche
    def f():
        t = _t(.8); y = np.zeros(len(t))
        for g in 2900 * (12500 / 2900) ** np.sort(rg.random(46)): y += rg.normal() * np.exp(-t * (5 + g / 1500)) * np.sin(2 * PI * g * t + rg.random() * 6.28)
        y = y / 9 + banda(rumore(len(t)), 5000, 14000) * np.exp(-t / .05) * .55 + .35 * np.sin(2 * PI * 3650 * t) * np.exp(-t / .012); return fine(y) * .5
    return _c('pt%d' % (k % 3), f)
def legno(alto=True): return _c('lg%d' % alto, lambda: (lambda t, f: fine((np.sin(2 * PI * f * t) * np.exp(-t / .022) + .5 * np.sin(2 * PI * f * 1.52 * t) * np.exp(-t / .012) + banda(rumore(len(t)), 800, 5000) * np.exp(-t / .002) * .4) * (1 - np.exp(-t / .0006))))(_t(.16), 1220 if alto else 905))
def triangolo(aperto=True): return _c('tr%d' % aperto, lambda: (lambda t: fine(sum(a * np.sin(2 * PI * f * t + f) * np.exp(-t / (d if aperto else .05)) for f, a, d in [(3130, .35, .9), (4210, .5, .7), (5480, .8, .8), (7350, .7, .5), (9120, .45, .4), (11300, .3, .25)]) * .30 * (1 - np.exp(-t / .0008))))(_t(1.8 if aperto else .2)))
def sonagli(k=0): return _c('sn%d' % (k % 3), lambda: (lambda t: fine(sum(banda(rumore(len(t)), 6500, 13000) * np.exp(-np.maximum(t - d, 0) / .016) * (t >= d) * g for d, g in [(0, .7), (.017, .4), (.034, .25)])))(_t(.14)))
def cassa(v=1.): return _c('ca', lambda: (lambda t: fine(np.sin(2 * PI * (52 * t + 1.35 * (1 - np.exp(-t / .028)))) * np.exp(-t / .11) + banda(rumore(len(t)), 900, 3000) * np.exp(-t / .003) * .08))(_t(.34))) * v
def timpano(m, v): return _c(('ti', m), lambda: (lambda t, f: fine(sum(a * np.sin(2 * PI * f * r * t) * np.exp(-t / d) for r, a, d in [(1, 1, .75), (1.5, .55, .5), (1.98, .35, .35), (2.44, .2, .22)]) * (1 - np.exp(-t / .003)) + banda(rumore(len(t)), 90, 700) * np.exp(-t / .02) * .35))(_t(1.9), mt(m))) * v
def rullo(sec, v0=.2, v1=1.): # tamburo piccolo, colpi fitti che crescono
    t = _t(sec + .1); y = np.zeros(len(t)); n = int(sec * 24); c = _c('ru', lambda: (lambda t: banda(rumore(len(t)), 1300, 8000) * np.exp(-t / .028) + .5 * np.sin(2 * PI * 210 * t) * np.exp(-t / .025))(_t(.09)))
    for i in range(n): a = int((i / 24 + rg.random() * .004) * SR); q = min(len(c), len(y) - a); y[a:a + q] += c[:q] * (v0 + (v1 - v0) * i / n) * (.8 + .2 * (i % 2))
    return fine(y)
# ---------- sala, somma, volume ----------
def sala(L, T=1.2, buio=4200, pre=.016, seme=9):
    r = np.random.default_rng(seme); n = min(L, int(T * 1.4 * SR)); t = np.arange(n) / SR; o = []
    for c in range(2):
        y = r.normal(size=n); y = passa(y, 420) * np.exp(-6.9 * t / (T * 1.15)) * 1.5 + banda(y, 420, 2400) * np.exp(-6.9 * t / T) + banda(y, 2400, min(15000, buio * 2.4)) * np.exp(-6.9 * t / (T * .55)) * .8; y *= 1 - np.exp(-t / .012)
        for d, g in ((.011, .9), (.019, -.7), (.027, .6), (.041, .5)): i = int((d + r.random() * .004) * SR); y[i] += g * 6
        z = np.zeros(L); p = int(pre * SR); m = min(n, L - p); z[p:p + m] = y[:m]; o.append(z / math.sqrt((z ** 2).sum()))
    return np.array(o)
def giro(x, ir): return np.fft.irfft(np.fft.rfft(x, axis=1) * np.fft.rfft(ir, axis=1), x.shape[1], axis=1) # l'eco della fine arriva all'inizio
def forte(x): # quanto suona forte, come lo sente un orecchio (dB, senza i momenti di silenzio)
    y = sosfilt(butter(2, 100 / (SR / 2), 'high', output='sos'), x, axis=1); y = y + .58 * sosfilt(butter(1, 1700 / (SR / 2), 'high', output='sos'), y, axis=1); w = int(.4 * SR); e = [(y[:, i:i + w] ** 2).mean(1).sum() for i in range(0, y.shape[1] - w, w // 2)]; e = np.array(e); e = e[e > e.max() * .01]; return -.691 + 10 * math.log10(e.mean())
def chiudi(x, db=-14.5): # volume finale: prima si schiacciano dolcemente i picchi, poi si porta tutto al livello delle altre musiche
    y = np.concatenate([x, x, x], 1); y = sosfiltfilt(butter(2, 38 / (SR / 2), 'high', output='sos'), y, axis=1); y = y + .45 * sosfiltfilt(butter(1, 1500 / (SR / 2), 'high', output='sos'), y, axis=1); x = y[:, x.shape[1]:2 * x.shape[1]] # (un po' piu' chiaro: si ascolta dal telefono)
    for _ in range(4): x = x * 10 ** ((db - forte(x)) / 20); x = np.tanh(x * .92) / .92
    return x * min(1, .94 / np.abs(x).max())
def scrivi(x, nome, kb=80): # il lettore del gioco: un quarto di secondo prima, il giro, un pezzo dopo
    n = int(.25 * SR); y = np.concatenate([x[:, -n:], x, x[:, :int(.5 * SR)]], 1); w = wave.open(nome + '.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y.T, -1, 1) * 32767).astype('<i2').tobytes()); w.close(); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', nome + '.wav', '-ar', '32000', '-b:a', '%dk' % kb, nome + '.mp3'], check=True); print(nome, '%.4f s' % (x.shape[1] / SR), '%.1f dB' % forte(x), os.path.getsize(nome + '.mp3') // 1000, 'KB')
# ---------- lo studio: chi suona, dove, quanto forte; alla fine dice quanto si sente ognuno su un telefono ----------
class Studio:
    def __init__(s, bpm, battute, swing=.5): s.Q = 60 / bpm; s.L = int(round(battute * 4 * s.Q * SR)); s.sw = swing; s.f = {}; s.eco = Traccia(s.L); s.r = np.random.default_rng(21)
    def bt(s, b): i = math.floor(b); f = b - i; return (i + (f / .5 * s.sw if f <= .5 else s.sw + (f - .5) / .5 * (1 - s.sw))) * s.Q
    def metti(s, chi, t, y, pan=0., g=1., eco=.35): s.f.setdefault(chi, Traccia(s.L)).metti(t, y, pan, g); s.eco.metti(t, y, pan * .6, g * eco)
    def colpi(s, chi, E, f, pan=0., g=1., eco=.35, um=.0025):
        for i, (b, d, m, v, st) in enumerate(E): s.metti(chi, s.bt(b) + s.r.normal() * um, f(m, max(.15, min(1, v + s.r.normal() * .03)), d * s.Q * (.45 if st else .95), i), pan, g, eco)
    def fiati(s, chi, E, tipo, pan=0., g=1., eco=.4, seme=1):
        for t0, y in fiato([(s.bt(b), max(.07, (s.bt(b + d) - s.bt(b)) * (.42 if st else .93)), m, v) for b, d, m, v, st in E], tipo, seme): s.metti(chi, t0, y, pan, g, eco)
    def arco(s, chi, E, pan=0., g=1., eco=.6, seme=3):
        for t0, y, p in archi([(s.bt(b), (s.bt(b + d) - s.bt(b)) * .97, m, v) for b, d, m, v, st in E], 5, seme): s.metti(chi, t0, y, pan + p * .5, g, eco)
    def esci(s, nome, T=1.2, buio=4200, eco=2.0, db=-11.2, kb=80, sezioni=6):
        for k, t in s.f.items(): y = sosfilt(butter(2, [220 / (SR / 2), 9000 / (SR / 2)], 'band', output='sos'), t.x, axis=1); print('%-12s %6.1f dB sul telefono, %6.1f in tutto' % (k, forte(y) if y.any() else -99, forte(t.x)))
        x = sum(t.x for t in s.f.values()) + giro(s.eco.x, sala(s.L, T, buio)) * eco; x = chiudi(x, db); scrivi(x, nome, kb); S = np.abs(np.fft.rfft(x.mean(0))) ** 2; f = np.fft.rfftfreq(s.L, 1 / SR); B = [40, 80, 160, 320, 640, 1280, 2560, 5120, 10240, 16000]
        print('bande %', [round(float(100 * S[(f >= a) & (f < b)].sum() / S.sum()), 1) for a, b in zip(B, B[1:])], 'picco %.2f' % abs(x).max(), 'sezioni', [round(forte(x[:, int(i * s.L / sezioni):int((i + 1) * s.L / sezioni)]), 1) for i in range(sezioni)]); return x
piz = lambda tipo: lambda m, v, d, i: pizzico(m, v, tipo, i)
lam = lambda tipo: lambda m, v, d, i: lamina(m, v, tipo, i)
cor = lambda m, v, d, i: basso(m, v, d)
cem = lambda m, v, d, i: cembalo(m, v, d)
# ---------- come si scrive la musica: «D4/q F4/e. -/h»  (nota/durata; . staccato; > forte; - pausa) ----------
NOTE = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11); DUR = dict(w=4, h=2, q=1, e=.5, s=.25, t=1 / 3, T=2 / 3)
def leggi(testo, b0=0., v=.7, tr=0): # -> [(battito, durata, midi, forza, staccato)]
    o = []; b = b0
    for p in testo.replace('|', ' ').split():
        n, d = p.split('/'); st = '.' in d; ac = '>' in d; pn = '<' in d; pt = '*' in d; d = re.sub('[.><*]', '', d); q = sum(DUR[c] for c in d) * (1.5 if pt else 1)
        if n != '-':
            for z in n.split('+'): m = re.match(r'([A-G])([#b]*)(-?\d)', z); o.append((b, q, 12 * (int(m[3]) + 1) + NOTE[m[1]] + m[2].count('#') - m[2].count('b') + tr, min(1., v * (1.25 if ac else .72 if pn else 1)), st))
        b += q
    return o
def lunga(testo): return sum(q for q in (sum(DUR[c] for c in re.sub('[.><*]', '', p.split('/')[1])) * (1.5 if '*' in p.split('/')[1] else 1) for p in testo.replace('|', ' ').split()))
