"""I fiati e le voci che rispondono a chi guida nella pista Jazz: il sax tenore della banda, una tromba e un coro di tre cantanti che dicono "du", "ba", "ua".
Tutto calcolato da questo programma (nessun campione, nessuna voce registrata): fiato continuo per gli ottoni, corde vocali e formanti per le voci.
blender --background --python fiati_jazz.py -- cartella [cartella_del_gioco]   -> fiati.wav, fiati.mp3, fiati.js (una nota ogni PASSO secondi)"""
import sys, os, wave, base64, json
A_ = sys.argv[sys.argv.index('--') + 1:]; QUI = os.path.dirname(os.path.abspath(__file__)); M_ = open(QUI + '/musica_jazz.py', encoding='utf-8').read()
exec(M_[:M_.index('# ---------- armonia')]); exec(M_[M_.index('# ---------- sassofoni'):M_.index('# ---------- contrabbasso e batteria')]); W = A_[0]
PASSO, PRIMA = 1.5, .06; NP, SP = int(PASSO * SR), int(PRIMA * SR); L = int(2.4 * SR); T_NOTA = PASSO - PRIMA - .10
NOTE = dict(sax=[50, 56, 62, 68, 74], tromba=[58, 64, 70, 76, 82], du=[62, 67, 72, 77], ba=[62, 67, 72, 77], ua=[62, 67, 72, 77])
def sassofono(m): y = sax([(.03, T_NOTA - .16, m, .95, False)], 'tenore', 100 + m); return y[int(.012 * SR):int(.012 * SR) + int(T_NOTA * SR)]
# ---------- tromba: piu' si soffia, piu' il suono si apre; l'attacco e' uno scatto della lingua ----------
def tromba(m, T=T_NOTA):
    r = np.random.default_rng(300 + m); passo = 64; nc = int(T * SR / passo) + 2; tc = np.arange(nc) * passo / SR; fin = T - .12
    P = m - .55 * np.exp(-tc / .022) + np.clip((tc - .26) / .30, 0, 1) * .20 * np.sin(2 * np.pi * 5.5 * tc) + np.convolve(r.normal(size=nc + 40), np.ones(41) / 41, 'valid')[:nc] * .07
    A = np.minimum(1, tc / .020) * (.80 + .30 * np.exp(-tc / .055)) * (1 + .10 * np.clip((tc - .25) / .4, 0, 1)) * np.exp(-np.maximum(0, tc - fin) / .030) * (1 + .04 * np.sin(2 * np.pi * 5.5 * tc) * (tc > .3))
    n = (nc - 1) * passo; ti = np.arange(n) / passo; tk = np.arange(nc); f = np.interp(ti, tk, mtof(P)); a = np.interp(ti, tk, A); ph = 2 * np.pi * np.cumsum(f) / SR; fc = mtof(P); y = np.zeros(n)
    for h in range(1, 31):
        fh = fc * h
        if fh.min() > 11000: break
        apre = np.clip(A, .05, 1.2) ** 1.3; g = (.55 + 1.25 * np.exp(-.5 * ((fh - 1350) / 620) ** 2) + .50 * np.exp(-.5 * ((fh - 2600) / 900) ** 2)) * np.exp(-fh / (700 + 2500 * apre)) * h ** -.10; y += np.interp(ti, tk, g) * np.sin(h * ph + .6 * math.sin(h * 2.1))
    y = np.tanh(y * a * .55) * .9; so = filtro(r.normal(size=n), 1200, 6500) * (.020 * a + .16 * np.exp(-np.arange(n) / SR / .012)); return filtro(y + so, 150, 9000)
# ---------- voci: corde vocali e cinque formanti che si muovono dalla consonante alla vocale; tre persone, mai perfettamente uguali ----------
U_, A__ = (350, 860, 2650, 3700, 4700), (840, 1320, 2850, 3850, 4800); LARGHE = (75, 95, 140, 210, 280)
def bocca(sil, t): # le formanti nel tempo e quanto e' aperta la bocca
    F = np.zeros((5, len(t)))
    if sil == 'du': k = np.exp(-t / .034); D_ = (270, 1750, 2900, 3800, 4800); F[:] = [u + (d - u) * k for u, d in zip(U_, D_)]; ap = np.minimum(1, t / .016)
    elif sil == 'ba': k = np.exp(-np.maximum(0, t - .022) / .020); D_ = (230, 780, 2300, 3500, 4600); F[:] = [u + (d - u) * k for u, d in zip(A__, D_)]; ap = np.where(t < .022, .16, np.minimum(1, .16 + (t - .022) / .014))
    else: k = 1 / (1 + np.exp(-(t - .17) / .040)); F[:] = [u + (a - u) * k for u, a in zip(U_, A__)]; ap = np.minimum(1, t / .035) * (.72 + .28 * k)
    return F, ap
def voce(m, sil, chi, T): # una persona
    r = np.random.default_rng(900 + m * 7 + chi * 131 + len(sil) + ord(sil[0])); passo = 64; nc = int(T * SR / passo) + 2; tc = np.arange(nc) * passo / SR; t = np.maximum(0, tc - (0, .009, .016)[chi]); gola = (1.0, 1.045, .965)[chi]; fin = T - .16
    P = m + (.05, -.07, .02)[chi] - .50 * np.exp(-t / .030) + np.clip((t - .20) / .30, 0, 1) * (.24, .19, .27)[chi] * np.sin(2 * np.pi * (5.5, 5.9, 5.2)[chi] * t + chi * 1.7) + np.convolve(r.normal(size=nc + 60), np.ones(61) / 61, 'valid')[:nc] * .16
    F, ap = bocca(sil, t); F = F * gola; A = ap * (.86 + .22 * np.exp(-t / .10)) * np.exp(-np.maximum(0, t - fin) / .045); fc = mtof(P); n = (nc - 1) * passo; ti = np.arange(n) / passo; tk = np.arange(nc); f = np.interp(ti, tk, fc); ph = 2 * np.pi * np.cumsum(f) / SR; y = np.zeros(n)
    for h in range(1, 41):
        fh = fc * h
        if fh.min() > 9000: break
        g = np.ones(nc)
        for k in range(5): b = LARGHE[k] * (1.0 + .10 * chi); g = g * F[k] ** 2 / np.sqrt((F[k] ** 2 - fh ** 2) ** 2 + (b * fh) ** 2) * (1 if k else 1) # ogni formante risuona e poi lascia passare sempre meno
        src = h ** -1.35 * (fh / 400) ** .62; y += np.interp(ti, tk, np.minimum(g, 14) * src) * np.sin(h * ph + .35 * h ** .5 + chi)
    a = np.interp(ti, tk, A); fi = filtro(r.normal(size=n), 1800, 6000) * .018 * a * (1 + .6 * np.cos(ph)); y = y * a; y /= max(1e-9, np.sqrt((y[int(.2 * SR):int(.6 * SR)] ** 2).mean())); y = y * .22 + fi
    if sil == 'du': k = int(.020 * SR); y[:k] += filtro(r.normal(size=k), 2600, 5600) * np.exp(-np.arange(k) / SR / .005) * .10
    return y
def coro(sil): return lambda m: filtro(sum(voce(m, sil, c, T_NOTA) for c in range(3)), 170, 8800)
# ---------- la stanza ----------
n = int(1.1 * SR); t = np.arange(n) / SR; IR = filtro(rg.normal(size=n), 240, 5600) * np.exp(-t / .20) * np.minimum(1, t / .010)
for d, g in ((.013, .5), (.021, .42), (.033, .30), (.047, .22)): IR[int(d * SR)] += g * 12
IR /= math.sqrt((IR ** 2).sum()); SUONA = dict(sax=sassofono, tromba=tromba, du=coro('du'), ba=coro('ba'), ua=coro('ua')); VOL = dict(sax=.95, tromba=.80, du=.86, ba=.86, ua=.90); X = []; TAB = {}
for k, L_ in NOTE.items():
    TAB[k] = [[m, len(X) + i] for i, m in enumerate(L_)]
    for m in L_:
        y = np.asarray(SUONA[k](m)); s = np.zeros(NP); y = y[:NP - SP]; y[-600:] *= np.linspace(1, 0, 600); s[SP:SP + len(y)] = y; r = np.fft.irfft(np.fft.rfft(s, 2 * NP) * np.fft.rfft(IR, 2 * NP), 2 * NP)[:NP]; s = s + r * .26; s[-1500:] *= np.linspace(1, 0, 1500)
        c = s[SP:SP + int(.45 * SR)]; s *= .125 * VOL[k] / math.sqrt((c ** 2).mean()); s = np.tanh(s * 1.05); X.append(s); print('RISULTATO', k, m, 'picco %.2f' % np.abs(s).max())
X = np.concatenate(X); X = X / max(1, np.abs(X).max() / .97); w = wave.open(W + '/fiati.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((X * 32000).astype('<i2').tobytes()); w.close()
import aud; aud.Sound.file(W + '/fiati.wav').write(W + '/fiati.mp3', SR, aud.CHANNELS_MONO, aud.FORMAT_S16, aud.CONTAINER_MP3, aud.CODEC_MP3, 64000)
B_ = open(W + '/fiati.mp3', 'rb').read(); T_ = '// saxophone, trumpet and a small choir ("du", "ba", "ua") that answer who drives on the Jazz course. Computed by art/blender/fiati_jazz.py (no samples, nobody was recorded).\n// passo = seconds from one note to the next, prima = silence before each; for each voice: [note (midi), where it is]\nexport default ' + json.dumps(dict(passo=PASSO, prima=PRIMA, **TAB))[:-1] + ', "b": "' + base64.b64encode(B_).decode() + '" };\n'
for d in [W] + [a + '/suoni' for a in A_[1:2]]: open(d + '/fiati.js', 'w', encoding='utf-8', newline='\n').write(T_)
print('RISULTATO mp3 KB', len(B_) // 1024, 'js KB', len(T_) // 1024, 'secondi', len(X) / SR)
