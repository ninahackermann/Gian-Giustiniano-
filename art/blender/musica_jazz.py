"""Il brano della pista Jazz: "Ciuffo in blu", swing originale a 152 battute al minuto. Sax tenore, sax contralto, pianoforte, contrabbasso, batteria.
Tutto suonato da questo programma (nessun campione, nessuna melodia altrui). blender --background --python musica_jazz.py -- cartella   -> jazz.wav, jazz.mp3
Forma: 64 battute che girano in tondo. Tema (AABA) ai sax, assolo di pianoforte (AA), scambi fra i due sax (B), tema a due voci (A)."""
import sys, os, math, wave
import numpy as np
W = sys.argv[sys.argv.index('--') + 1]; SR = 44100; BPM = 152.0; Q = 60 / BPM; BAR = 4 * Q; NB = 64; L = int(round(NB * BAR * SR)); SW = .625
rg = np.random.default_rng(11); mtof = lambda m: 440 * 2 ** ((np.asarray(m, float) - 69) / 12)
def beat(b): i = math.floor(b); f = b - i; return (i + (f / .5 * SW if f <= .5 else SW + (f - .5) / .5 * (1 - SW))) * Q # le crome "swingano"
class Pista:
    def __init__(s): s.x = np.zeros((2, L))
    def add(s, t, y, pan=0., g=1.): # t in secondi; quello che esce dalla fine rientra dall'inizio, cosi' il giro non si sente
        i = int(round(t * SR)) % L; n = len(y); l, r = math.cos((pan + 1) * math.pi / 4) * g, math.sin((pan + 1) * math.pi / 4) * g; k = 0
        while k < n: m = min(n - k, L - i); s.x[0, i:i + m] += y[k:k + m] * l; s.x[1, i:i + m] += y[k:k + m] * r; k += m; i = 0
def filtro(y, f0, f1, dolce=.35): # passa banda senza ritardo
    n = len(y); F = np.fft.rfft(y, 2 * n); f = np.fft.rfftfreq(2 * n, 1 / SR); lo = 1 / (1 + (np.maximum(f0, 1e-3) / np.maximum(f, 1e-3)) ** (2 / dolce)); hi = 1 / (1 + (f / f1) ** (2 / dolce)); return np.fft.irfft(F * lo * hi, 2 * n)[:n]
# ---------- armonia: (battute, fondamentale, tipo) ----------
FA = [(1, 5, 'maj'), (1, 2, 'm'), (1, 7, 'm'), (1, 0, '7'), (1, 9, 'm'), (1, 2, '7b'), (1, 7, 'm'), (1, 0, '7')]
FA2 = FA[:6] + [(.5, 7, 'm'), (.5, 0, '7'), (1, 5, 'maj')]
FB = [(1, 0, 'm'), (1, 5, '7'), (2, 10, 'maj'), (1, 10, 'm6'), (1, 3, '7'), (.5, 9, 'm'), (.5, 2, '7b'), (.5, 7, 'm'), (.5, 0, '7')]
GIRO = (FA + FA2 + FB + FA2) * 2; ACC = []; b = 0
for d, r, k in GIRO: ACC.append((b, d * 4, r, k)); b += d * 4
assert b == NB * 4
SC = dict(maj=[0, 2, 4, 5, 7, 9, 11], m=[0, 2, 3, 5, 7, 9, 10], m6=[0, 2, 3, 5, 7, 9, 11], **{'7': [0, 2, 4, 5, 7, 9, 10], '7b': [0, 1, 4, 5, 7, 8, 10]})
VOI = dict(maj=[4, 7, 9, 14], m=[3, 7, 10, 14], m6=[3, 7, 9, 14], **{'7': [4, 9, 10, 14], '7b': [4, 8, 10, 13]}) # accordi senza fondamentale: quella la fa il contrabbasso
acc = lambda b: next(a for a in ACC if a[0] <= b % (NB * 4) < a[0] + a[1])
# ---------- pianoforte: corde vere (parziali non armonici, tre corde quasi uguali, due decadimenti), martelletto e cassa ----------
_cassa = None
def cassa():
    global _cassa
    if _cassa is None:
        n = int(.16 * SR); t = np.arange(n) / SR; y = np.zeros(n)
        for f in 60 * (4200 / 60) ** np.sort(rg.random(150)): y += rg.normal() * np.exp(-t * (22 + f * .018)) * np.sin(2 * np.pi * f * t + rg.random() * 6.28)
        y /= np.abs(np.fft.rfft(y)).max(); _cassa = y
    return _cassa
memo = {}
def piano(m, v, dur):
    k = (m, round(v, 1), round(dur * 8)); 
    if k in memo: return memo[k]
    f0 = float(mtof(m)); T = min(5.2, 1.0 + 4.6 * (60 / m) ** 2.2); n = int(min(T, dur + .45) * SR); t = np.arange(n) / SR; B = .00018 * 2 ** ((m - 48) / 9.5); y = np.zeros(n); N = int(min(34, 11500 / f0)); sm = np.minimum(1, np.exp(-(t - dur) / .085))
    for h in range(1, N + 1):
        fh = f0 * h * math.sqrt(1 + B * h * h)
        if fh > 13000: break
        a = abs(math.sin(math.pi * h * .122)) + .06; a *= h ** (-.72 - .55 * (1 - v)) * math.exp(-fh / (1500 + 4200 * v * v)); d1 = .55 + 1.15 * (fh / 1000) + .22 * (fh / 1000) ** 2 + 2.6 * max(0, m - 72) / 12; d1 *= (m / 60) ** 1.5
        e = .72 * np.exp(-t * d1 * 2.1) + .28 * np.exp(-t * d1 * .42)
        for c in (-.55, 0, .62): y += a / 3 * e * np.sin(2 * np.pi * fh * 2 ** (c * (1 + .3 * h ** .3) / 1200) * t + rg.random() * .7)
    y *= (1 - np.exp(-t / (.0012 + .0016 * (1 - v)))) * sm; tk = filtro(rg.normal(size=min(n, int(.05 * SR))), 160, 2600) * np.exp(-np.arange(min(n, int(.05 * SR))) / SR / .010); y[:len(tk)] += tk * .05 * (.4 + v)
    c = cassa(); z = np.fft.irfft(np.fft.rfft(y, n + len(c)) * np.fft.rfft(c, n + len(c)), n + len(c))[:n]; y = .72 * y + 1.0 * z; y *= v ** 1.25 / 1.6; y[-200:] *= np.linspace(1, 0, 200); memo[k] = y; return y
# ---------- sassofoni: un fiato continuo, note legate, formanti dello strumento, soffio, vibrato che arriva dopo ----------
def sax(note, tipo, seme): # note: (inizio s, durata s, midi, forza, legata)
    r = np.random.default_rng(seme); out = np.zeros(L + SR); passo = 64; i = 0
    FO = dict(tenore=[(330, 160, 1.0), (640, 260, 1.05), (1250, 420, .62), (2500, 700, .27), (3900, 1000, .10)], contralto=[(480, 220, 1.0), (980, 340, .95), (1750, 520, .55), (3100, 800, .26), (4700, 1200, .10)])[tipo]
    fras = [[]]; 
    for n in note:
        if fras[-1] and n[0] - (fras[-1][-1][0] + fras[-1][-1][1]) > .055: fras.append([])
        fras[-1].append(n)
    for F in fras:
        t0 = F[0][0] - .02; t1 = F[-1][0] + F[-1][1] + .16; nc = int((t1 - t0) * SR / passo) + 2; tc = np.arange(nc) * passo / SR + t0; P = np.zeros(nc); A = np.zeros(nc); S = np.zeros(nc)
        for j, (a, d, m, v, leg) in enumerate(F):
            fin = F[j + 1][0] if j + 1 < len(F) else a + d; q = (tc >= a - (.02 if j == 0 else 0)) & (tc < fin + (.2 if j + 1 == len(F) else 0)); x = tc[q] - a; pr = F[j - 1][2] if j else m - 1.6 * (d > .3) - .5
            P[q] = m + (pr - m) * np.exp(-np.maximum(x, 0) / (.013 if j else .028)); vib = np.clip((x - .20) / .28, 0, 1) * (.17 + .10 * v) * min(1, d / .5); P[q] += vib * np.sin(2 * np.pi * 5.3 * x + .4) - .06 * np.exp(-np.maximum(x, 0) / .05)
            st = d if d < .22 else d - .015; e = np.minimum(1, np.maximum(0, x + .012) / (.018 if leg and j else .030)); e = e * (.86 + .14 * np.exp(-np.maximum(x, 0) / .09)); e *= 1 + .10 * np.clip((x - .2) / .5, 0, 1) * (d > .6)
            if j and not leg: e *= 1 - .62 * np.exp(-np.maximum(x, 0) / .014)
            rel = np.maximum(0, x - st) if (j + 1 == len(F) or not F[j + 1][4]) else 0; e = e * np.exp(-rel / (.030 if d > .22 else .020)); e *= 1 + .05 * np.sin(2 * np.pi * 5.3 * x) * (vib > .02); A[q] = v * e; S[q] = np.exp(-np.maximum(x, 0) / .030) * (1 if not leg else .35)
        jit = np.convolve(r.normal(size=nc + 40), np.ones(41) / 41, 'valid')[:nc]; P += jit * .10; A = np.convolve(np.pad(A, 3, mode='edge'), np.ones(7) / 7, 'valid') * (1 + jit * .22); n = (nc - 1) * passo; ti = np.arange(n) / passo; tk = np.arange(nc); f = np.interp(ti, tk, mtof(P)); a = np.interp(ti, tk, A); ph = 2 * np.pi * np.cumsum(f) / SR; y = np.zeros(n); fc = mtof(P)
        for h in range(1, 27):
            fh = fc * h
            if fh.min() > 9500: break
            g = sum(w * np.exp(-.5 * ((fh - c) / s_) ** 2) for c, s_, w in FO) + .045 / (1 + (fh / 2600) ** 2); br = np.clip(.30 + .75 * A, .2, 1.1); g = g * np.exp(-np.maximum(0, fh - 700) / (900 + 2600 * br)) * h ** -.18 * np.where(fh > 9500, 0, 1); y += np.interp(ti, tk, g) * np.sin(h * ph + .9 * math.sin(h * 1.7))
        soff = r.normal(size=n); soff = filtro(soff, 900, 5200) * .9 + filtro(soff, 380, 900) * .4; y = np.tanh(y * a * 1.25) * .62 + soff * (.035 * a + .11 * a * np.interp(ti, tk, S)) * (1 + .55 * np.cos(ph)) + .02 * a * np.sin(ph * .5) * (a > .8)
        z = filtro(y, 95, 7600); i = int(round(t0 * SR)); 
        for k in range(0, n, L): pass
        i %= L; m = min(n, L - i); out[i:i + m] += z[:m]
        if m < n: out[:n - m] += z[m:]
    return out[:L]
# ---------- contrabbasso e batteria ----------
def basso(m, v, dur):
    f = float(mtof(m)); n = int((dur + .16) * SR); t = np.arange(n) / SR; y = np.zeros(n); gl = f * (1 - .018 * np.exp(-t / .022)); ph = 2 * np.pi * np.cumsum(gl) / SR
    for h in range(1, 15): y += (abs(math.sin(math.pi * h * .23)) + .08) * h ** -.95 * np.exp(-t * (1.7 + .95 * h + .10 * h * h)) * np.sin(h * ph + h * .3)
    y *= np.minimum(1, t / .006) * np.minimum(1, np.exp(-(t - dur) / .040)); k = int(.05 * SR); tk = filtro(rg.normal(size=k), 260, 1500) * np.exp(-np.arange(k) / SR / .011); y[:k] += tk * .24; b = 2 * np.pi * 88 * t; return (y + .22 * np.exp(-t / .055) * np.sin(b)) * v * .9
def _ride(seme, dur, taglio, coda):
    r = np.random.default_rng(seme); n = int(dur * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for f in 420 * (14000 / 420) ** r.random(150): y += r.normal() * (f / 3000) ** .25 * np.exp(-t * (1.2 + (f / 5200) ** 1.2 * 2.0) / coda) * np.sin(2 * np.pi * f * t + r.random() * 6.28)
    y /= np.abs(y).max(); z = filtro(r.normal(size=n), 5200, 13500) * np.exp(-t / (.18 * coda)); z /= np.abs(z).max(); k = int(.006 * SR); y = filtro(y * .62 + z * .40, taglio, 13000); y[:k] += filtro(r.normal(size=k), 2500, 8000) * .5 * np.linspace(1, 0, k); y[-900:] *= np.linspace(1, 0, 900); return y / np.abs(y).max()
RIDE = [_ride(s, 1.5, 900, 1.0) for s in range(4)]; CRASH = _ride(9, 3.2, 420, 2.4); BELL = _ride(21, 1.3, 1400, .8)
def soffio(dur, f0, f1, dec, att=.001): n = int(dur * SR); t = np.arange(n) / SR; y = filtro(rg.normal(size=n), f0, f1) * np.exp(-t / dec) * np.minimum(1, t / att); return y / np.abs(y).max()
CHIC = [soffio(.12, 4200, 12500, .020) for _ in range(3)]; SPAZ = [soffio(.34, 1300, 6800, .10, .050) for _ in range(4)]
def rull(v): n = int(.22 * SR); t = np.arange(n) / SR; return v * (soffio(.22, 700, 8200, .060) * .75 + .5 * np.exp(-t / .045) * np.sin(2 * np.pi * (188 + 40 * np.exp(-t / .02)) * t))
def cassa_(v): n = int(.26 * SR); t = np.arange(n) / SR; return v * np.exp(-t / .075) * np.sin(2 * np.pi * np.cumsum(56 + 60 * np.exp(-t / .016)) / SR)
def tacco(v, f=2100): n = int(.05 * SR); t = np.arange(n) / SR; return v * (np.exp(-t / .006) * np.sin(2 * np.pi * f * t) * .7 + np.exp(-t / .010) * np.sin(2 * np.pi * f * .43 * t) * .6 + soffio(.05, 1800, 9000, .004) * .8) # la punta di ferro della scarpa da tip tap
# ---------- il tema: (battito dentro la frase di 8 battute, durata, nota) ----------
A1 = [(.5, .5, 60), (1, .5, 65), (1.5, .8, 69), (2.5, .5, 67), (3, .5, 65), (3.5, 1.4, 64), (5.5, .5, 60), (6, .5, 62), (6.5, 1.3, 65),
      (8.5, .5, 58), (9, .5, 62), (9.5, .8, 65), (10.5, .5, 69), (11, .5, 67), (11.5, 1.4, 64), (13.5, .5, 60), (14, .5, 64), (14.5, 1.3, 69),
      (16.5, .5, 67), (17, .5, 72), (17.5, .8, 71), (18.5, .5, 67), (19, .5, 64), (19.5, 1.2, 66), (21, .5, 69), (21.5, .5, 72), (22, .5, 75), (22.5, 1.3, 74),
      (24, .5, 70), (24.5, .5, 69), (25, .5, 67), (25.5, .5, 65), (26, .5, 62), (26.5, .5, 65), (27, .4, 67), (28, .8, 64), (29.5, .5, 60), (30, .5, 62), (30.5, .8, 64)]
A2 = A1[:28] + [(24, .5, 70), (24.5, .5, 69), (25, .5, 67), (25.5, .5, 65), (26, .5, 64), (26.5, .5, 62), (27, .5, 58), (27.5, 2.2, 65), (30.5, .4, 65), (31, .4, 69)]
B1 = [(0, 1.4, 70), (1.5, .5, 67), (2, .5, 63), (2.5, .5, 67), (3, .5, 70), (3.5, 1.9, 69), (6, .5, 65), (6.5, .5, 63), (7, .5, 65), (7.5, 2.8, 62), (11, .5, 65), (11.5, .5, 70), (12, .5, 74), (12.5, .5, 72), (13, .5, 70), (13.5, 1.6, 69), (15.5, .5, 65),
      (16, 1.4, 70), (17.5, .5, 67), (18, .5, 65), (18.5, .5, 67), (19, .5, 70), (19.5, 1.9, 67), (22, .5, 65), (22.5, .5, 63), (23, .5, 61), (23.5, 1.0, 60), (25, .5, 64), (25.5, .5, 67), (26, .5, 66), (26.5, .5, 69), (27, .5, 72), (27.5, 1.0, 70), (29, .5, 67), (29.5, .5, 69), (30, .5, 67), (30.5, .5, 64), (31, .8, 60)]
def frase(N, inizio, forza=.8, rit=.016, pr=None): # dalle note scritte ai tempi suonati: accenti in levare, un soffio di ritardo, legato fra crome vicine
    o = []
    for j, (b, d, m) in enumerate(N):
        a = beat(inizio + b) + rit + rg.normal() * .004; z = beat(inizio + b + d) + rit; pr = N[j - 1] if j else None; leg = bool(pr and b - (pr[0] + pr[1]) < .02 and pr[1] <= .5 and (j % 4)); lev = b % 1 > .4; o.append((a, max(.07, (z - a) * (1.0 if d >= .5 else .62)), m, min(1, forza * (1.06 if lev else .90) * (1.08 if d > 1 else 1) * (1 + rg.normal() * .03)), leg))
    return o
def seconda(N, inizio): # la seconda voce: la nota dell'accordo subito sotto il tema
    o = []
    for b, d, m in N:
        _, _, r, k = acc(inizio + b + (.5 if b % 1 > .4 else 0)); T = [x for x in range(m - 9, m - 2) if (x - r) % 12 in [q % 12 for q in VOI[k]] or (x - r) % 12 == 0]; o.append((b, d, T[-1] if T else m - 4))
    return o
CEL = dict(m=[[3, 7, 10, 14, 12, 10, 9, 7], [12, 10, 9, 7, 5, 3, 2, 0], [7, 5, 3, 2, 0, 3, 7, 10], [0, 3, 7, 10, 9, 7, 5, 3], [14, 12, 10, 9, 10, 7, 5, 3]], m6=[[3, 7, 9, 14, 12, 9, 7, 3], [14, 11, 9, 7, 5, 3, 2, 0]], maj=[[4, 7, 11, 14, 12, 11, 9, 7], [7, 9, 11, 14, 11, 7, 6, 7], [2, 3, 4, 7, 9, 11, 12, 7], [14, 11, 7, 4, 5, 6, 7, 4], [12, 11, 9, 7, 4, 2, 0, 2]],
           **{'7': [[10, 9, 7, 5, 4, 2, 0, 1], [4, 7, 10, 14, 13, 12, 10, 9], [12, 11, 10, 9, 7, 5, 4, 2], [2, 4, 5, 7, 9, 10, 12, 14], [14, 13, 12, 10, 9, 7, 5, 4]], '7b': [[4, 7, 10, 13, 12, 10, 8, 7], [13, 12, 10, 8, 7, 5, 4, 1], [7, 8, 10, 13, 10, 8, 7, 4], [16, 13, 10, 7, 8, 10, 12, 13]]}) # cellule di otto crome per ogni accordo
def assolo(b0, battute, lo, hi, seme, resp=(3, 7)): # le cellule si legano: ognuna parte vicino a dove e' finita l'altra; ogni quattro battute si respira
    r = np.random.default_rng(seme); o = []; ult = (lo + hi) // 2
    for ba in range(battute):
        b = b0 + ba * 4
        for h in (0, 2):
            _, dd, ro, k = acc(b + h); C = CEL[k]
            if h and dd >= 4 and acc(b)[0] == acc(b + h)[0]: N = N0[4:]
            else:
                best = sorted(((abs(ott + ro + c[0] - ult) + 2.2 * r.random() + 5 * (max(c) + ott + ro > hi) + 5 * (min(c) + ott + ro < lo) + (3 if ott + ro + c[0] == ult else 0), i, ott) for i, c in enumerate(C) for ott in range(24, 84, 12)))[0]; N0 = [x + best[2] + ro for x in C[best[1]]]; N = N0[:4]
            tace = ba % 4 == 3 and h == 2 or ba % 8 == 4 and h == 0 and ba
            for i, m in enumerate(N):
                if tace and i > 0: continue
                if r.random() < .10 and i in (1, 3): continue
                p = b + h + i * .5
                if i == 2 and r.random() < .16 and not tace: o += [(p + q, .17, x) for q, x in ((0, m), (.17, m + 2 if (m + 2 - ro) % 12 in SC[k] else m + 1), (.34, m))]; continue
                o.append((p, 1.3 if tace else .5, m))
            ult = N[-1]
    return o
# ---------- si suona ----------
PI, SA, CO, BA, BT = Pista(), Pista(), Pista(), Pista(), Pista(); T1, T2 = [], []
for c, N in ((0, A1), (8, A2), (16, B1), (24, A2)): T1 += frase(N, c * 4, .84)
for c, N in ((16, B1), (24, A2)): T2 += frase(seconda(N, c * 4), c * 4, .60, .022)
T1 += frase([(b, d, m) for b, d, m in assolo(48 * 4, 2, 55, 76, 5)] + [(b, d, m) for b, d, m in assolo(52 * 4, 2, 55, 76, 8)], 0, .88); T2 += frase(assolo(50 * 4, 2, 60, 81, 6) + assolo(54 * 4, 2, 60, 81, 14), 0, .80) # scambi di due battute
T1 += frase(A2, 56 * 4, .90); T2 += frase(seconda(A2, 56 * 4), 56 * 4, .70, .022)
SA.add(0, sax(sorted(T1), 'tenore', 3), .16, .92); CO.add(0, sax(sorted(T2), 'contralto', 4), -.30, .80); print('RISULTATO sax'); sys.stdout.flush()
solo = assolo(32 * 4, 16, 62, 88, 31); PN = lambda b, d, m, v, rit=0: PI.add(beat(b) + rit + rg.normal() * .004, piano(m, float(np.clip(v, .2, 1)), max(.06, beat(b + d) - beat(b))), (m - 62) / 46 * .75)
for j, (b, d, m) in enumerate(solo): PN(b, d * 1.05, m, .74 + .14 * (b % 1 > .4) + rg.normal() * .05 + .10 * (d > 1))
RIT = [[(0, 1.2), (1.5, .6)], [(.5, .5), (2.5, 1.2)], [(1.5, 1.2)], [(0, .5), (2.5, .5), (3.5, 1.4)], [(1, .4), (2.5, 1.2)], [(0, 2.4)]]; pre = 60 # l'accompagnamento: pochi accordi, spostati
for ba in range(NB):
    ass = 32 <= ba < 48; fo = .40 if ass else .52; P = RIT[int(rg.integers(len(RIT)))] if not ass else RIT[int(rg.choice([1, 2, 4]))]
    for p, d in P:
        b = ba * 4 + p; _, _, r, k = acc(b + (.5 if p == 3.5 else 0)); V_ = [r + x for x in VOI[k]]; V_ = min(([v + o for v in V_] for o in range(36, 72, 12)), key=lambda q: abs(np.mean(q) - pre)); V_ = sorted(V_[i] - 12 * (V_[i] > 72) + 12 * (V_[i] < 50) for i in range(4)); pre = .5 * pre + .5 * float(np.clip(np.mean(V_), 57, 63))
        for i, m in enumerate(V_): PN(b, d, m, fo + rg.normal() * .04 + .05 * (i == 3), .003 * i)
for b, N in ((7 * 4 + 1, (84, 81, 77, 76)), (15 * 4 + 1.5, (77, 81, 84, 89)), (31 * 4 + 1, (72, 76, 79, 81, 84, 86)), (63 * 4 + 1, (84, 82, 79, 76, 72))): [PN(b + i * .5, .6, m, .62) for i, m in enumerate(N)] # risposte del piano fra una frase e l'altra
print('RISULTATO piano'); sys.stdout.flush(); lin = 41
for i, (b, d, r, k) in enumerate(ACC): # contrabbasso che cammina: fondamentale, passaggio, e una nota che porta alla prossima
    pr = ACC[(i + 1) % len(ACC)][2]; R0 = min((r + o for o in (24, 36, 48)), key=lambda x: abs(x - lin) + 8 * (x > 50) + 8 * (x < 29)); pross = min((pr + o for o in (24, 36, 48)), key=lambda x: abs(x - R0) + 8 * (x > 50) + 8 * (x < 29)); n = int(d); S_ = SC[k]; su = 1 if pross >= R0 else -1; N = [R0]
    for j in range(1, n):
        if j == n - 1: N.append(pross + int(rg.choice([-1, 1, -1, 2 if (pross + 2 - r) % 12 in S_ else 1])))
        else: c = [x for x in range(N[-1] - 5, N[-1] + 6) if (x - r) % 12 in ([S_[2], S_[4], S_[0]] if j % 2 == 0 else S_) and x != N[-1] and 28 <= x <= 52]; N.append(min(c, key=lambda x: abs(x - (N[-1] + su * 3)) + rg.random() * 2))
    for j, m in enumerate(N): t = beat(b + j); BA.add(t - .004 + rg.normal() * .003, basso(m, .80 + .10 * (j % 2) + rg.normal() * .04, Q * .90), 0); lin = m
    if rg.random() < .30 and n >= 4: BA.add(beat(b + 2.5), basso(N[2], .38, Q * .25), 0)
for ba in range(NB):
    b = ba * 4
    for p, v in ((0, .74), (1, .92), (1.5, .52), (2, .72), (3, .94), (3.5, .54)): BT.add(beat(b + p) - .003 + rg.normal() * .003, (BELL if ba % 16 == 15 and p in (1, 3) else RIDE[int(rg.integers(4))]) * v * (1 + rg.normal() * .07), .34, .105)
    for p in (1, 3): BT.add(beat(b + p), CHIC[int(rg.integers(3))], -.28, .085)
    for p in range(4): BT.add(beat(b + p), cassa_(.10 + .04 * (p == 0)), 0); BT.add(beat(b + p) - .05, SPAZ[int(rg.integers(4))] * (1 if p % 2 else .7), -.12, .050)
    for p in (1.5, 2.5, 3.5):
        if rg.random() < .30: BT.add(beat(b + p), rull(.07 + .08 * rg.random()), -.10)
    if ba % 8 == 7: [BT.add(beat(b + 2 + i * .5), rull(.10 + .06 * i) if i % 2 == 0 else cassa_(.42), -.1 + .15 * i) for i in range(4)]
    if ba % 16 == 0: BT.add(beat(b), CRASH, .42, .12); BT.add(beat(b), cassa_(.42), 0)
    if ba in (30, 31, 46, 47): [BT.add(beat(b + p), tacco(v, f), .5 * (1 if i % 2 else -1), .30) for i, (p, v, f) in enumerate(((0, 1, 2100), (.5, .6, 2500), (1, .8, 1900), (1.33, .5, 2500), (1.66, .5, 2300), (2, 1, 2100), (2.5, .7, 2500), (3, .8, 1900), (3.25, .5, 2600), (3.5, .7, 2300), (3.75, .5, 2600)))] # scarpette da tip tap in fondo alle frasi
print('RISULTATO batteria'); sys.stdout.flush()
# ---------- la sala: riverbero, bilanciamento, nastro ----------
n = int(1.5 * SR); t = np.arange(n) / SR; IR = np.stack([filtro(rg.normal(size=n), 180, 6200) * np.exp(-t / .24) * np.minimum(1, t / .012) for _ in range(2)])
for c in range(2):
    for d, g in ((.013, .5), (.021, .42), (.034, .33), (.047, .26)): IR[c, int((d + c * .0031) * SR)] += g * 14
IR /= np.sqrt((IR ** 2).sum(1, keepdims=True)); rms = lambda x: float(np.sqrt((x ** 2).mean()))
G = [(PI, .115, .20), (SA, .125, .24), (CO, .082, .26), (BA, .110, .05), (BT, .050, .14)]; M = np.zeros((2, L)); att = lambda x: float(np.sqrt(np.sort((x.reshape(2, -1, 4096 // 4 * 0 + L // 512)[:, :, :] ** 2).mean((0, 2)))[-256:].mean())) if L % 512 == 0 else rms(x) / max(.25, float((np.abs(x).max(0) > .01).mean())) ** .5
for p, lv, rv in G: x = p.x * (lv / max(1e-9, att(p.x))); F = np.fft.rfft(x, axis=1) * np.fft.rfft(IR, L, axis=1); M += x + rv * np.fft.irfft(F, L, axis=1); print('RISULTATO livello %.3f picco %.2f' % (rms(x), np.abs(x).max()))
f = np.fft.rfftfreq(L, 1 / SR); eq = (1 - .30 * np.exp(-.5 * (np.log2(np.maximum(f, 1) / 290) / .6) ** 2)) * (1 + .16 / (1 + (3800 / np.maximum(f, 1)) ** 2)) / (1 + (np.maximum(1, 32) / np.maximum(f, .5)) ** 4) / (1 + (f / 15500) ** 8); M = np.fft.irfft(np.fft.rfft(M, axis=1) * eq, L, axis=1); M = np.tanh(M / rms(M) * .20 * 1.15) ; M *= .94 / np.abs(M).max(); print('RISULTATO medio %.3f durata %.3f' % (rms(M), L / SR))
C = int(.5 * SR); X = np.concatenate([M[:, -C:], M, M[:, :C]], 1); w = wave.open(W + '/jazz.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((X.T * 32000).astype('<i2').tobytes()); w.close(); np.save(W + '/pezzi.npy', np.stack([p.x.mean(0)[::4] for p, _, _ in G]).astype('f4'))
import aud; aud.Sound.file(W + '/jazz.wav').write(W + '/jazz.mp3', SR, aud.CHANNELS_STEREO, aud.FORMAT_S16, aud.CONTAINER_MP3, aud.CODEC_MP3, 112000); print('RISULTATO mp3', os.path.getsize(W + '/jazz.mp3'), 'giro', L / SR)
