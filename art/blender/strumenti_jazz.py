"""I suoni degli strumenti che si suonano guidando nella pista Jazz: il pianoforte (lo stesso della banda), una chitarra acustica e il contrabbasso
pizzicato. Tutto calcolato da questo programma (nessun campione): corde vere, con i parziali che si spengono uno alla volta, la cassa di legno, la stanza.
blender --background --python strumenti_jazz.py -- cartella [cartella_del_gioco]   -> strumenti.wav, strumenti.mp3, strumenti.js (una nota ogni PASSO secondi)"""
import sys, os, wave, base64, json
A_ = sys.argv[sys.argv.index('--') + 1:]; QUI = os.path.dirname(os.path.abspath(__file__)); M_ = open(QUI + '/musica_jazz.py', encoding='utf-8').read()
exec(M_[:M_.index('# ---------- sassofoni')]); exec(M_[M_.index('# ---------- contrabbasso e batteria'):M_.index('def _ride')]); W = A_[0]
PASSO, PRIMA = 2.2, .10; NP, SP = int(PASSO * SR), int(PRIMA * SR)
NOTE = dict(piano=[50, 55, 60, 65, 70, 75, 80, 85, 90], chitarra=[42, 48, 54, 60, 66, 72, 78], basso=[33, 40]) # le altre note si ottengono da queste, un poco piu' veloci o piu' lente
# ---------- chitarra: la corda pizzicata vicino alla buca, le due vibrazioni della corda, il polpastrello, la cassa che risponde ----------
n = int(.22 * SR); t = np.arange(n) / SR; CORPO = np.zeros(n)
for f, a, d in ((101, 1.0, 26), (196, .95, 30), (228, .55, 34), (304, .38, 38), (392, .50, 42), (467, .34, 46), (561, .36, 52), (690, .26, 60), (842, .24, 66), (1015, .18, 74), (1270, .15, 82), (1610, .12, 95), (2080, .09, 110), (2700, .06, 130)): CORPO += a * np.exp(-t * d) * np.sin(2 * np.pi * f * t + rg.random() * 6.28)
CORPO /= np.abs(np.fft.rfft(CORPO)).max()
def chitarra(m, v=.85, T=PASSO - PRIMA - .05):
    f0 = float(mtof(m)); n = int(T * SR); t = np.arange(n) / SR; y = np.zeros(n); B = 4e-5 * 2 ** ((m - 48) / 14)
    for h in range(1, int(min(42, 9500 / f0)) + 1):
        fh = f0 * h * math.sqrt(1 + B * h * h)
        if fh > 11000: break
        a = (abs(math.sin(math.pi * h * .205)) + .05) * h ** -.80 * math.exp(-fh / (1900 + 3400 * v)); d = (.75 + .62 * (fh / 1000) + .20 * (fh / 1000) ** 2) * (m / 58) ** 1.6
        for q, g, c in ((1.9, .58, -.7), (.62, .42, .6)): y += a * g * np.exp(-t * d * q) * np.sin(2 * np.pi * fh * 2 ** (c / 1200) * t + rg.random() * .5)
    y *= 1 - np.exp(-t / .0011); k = int(.030 * SR); tk = filtro(rg.normal(size=k), 500, 5200) * np.exp(-np.arange(k) / SR / .0042); y[:k] += tk * .16
    z = np.fft.irfft(np.fft.rfft(y, n + len(CORPO)) * np.fft.rfft(CORPO, n + len(CORPO)), n + len(CORPO))[:n]; y = .62 * y + 1.5 * z; y[-1200:] *= np.linspace(1, 0, 1200); return y
# ---------- la stanza ----------
n = int(.9 * SR); t = np.arange(n) / SR; IR = filtro(rg.normal(size=n), 220, 5200) * np.exp(-t / .17) * np.minimum(1, t / .010)
for d, g in ((.011, .5), (.019, .42), (.031, .30), (.044, .22)): IR[int(d * SR)] += g * 12
IR /= math.sqrt((IR ** 2).sum())
SUONA = dict(piano=lambda m: piano(m, .86, 1.65), chitarra=chitarra, basso=lambda m: basso(m, .95, 1.1)); VOL = dict(piano=.80, chitarra=.84, basso=.90); X = []; TAB = {}
for k, L_ in NOTE.items():
    TAB[k] = [[m, len(X) + i] for i, m in enumerate(L_)]
    for m in L_:
        y = np.asarray(SUONA[k](m)); s = np.zeros(NP); y = y[:NP - SP]; s[SP:SP + len(y)] = y; r = np.fft.irfft(np.fft.rfft(s, 2 * NP) * np.fft.rfft(IR, 2 * NP), 2 * NP)[:NP]; s = s + r * .20; s[-1500:] *= np.linspace(1, 0, 1500)
        c = s[SP:SP + int(.45 * SR)]; s *= .125 * VOL[k] / math.sqrt((c ** 2).mean()); s = np.tanh(s * 1.05); X.append(s); print('RISULTATO', k, m, 'picco %.2f medio %.3f' % (np.abs(s).max(), math.sqrt((s[SP:SP + int(.45 * SR)] ** 2).mean()))) # tutte forti uguali all'orecchio, non al picco
X = np.concatenate(X); X = X / max(1, np.abs(X).max() / .97); w = wave.open(W + '/strumenti.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((X * 32000).astype('<i2').tobytes()); w.close()
import aud; aud.Sound.file(W + '/strumenti.wav').write(W + '/strumenti.mp3', SR, aud.CHANNELS_MONO, aud.FORMAT_S16, aud.CONTAINER_MP3, aud.CODEC_MP3, 64000)
B_ = open(W + '/strumenti.mp3', 'rb').read(); T_ = '// the instruments that are played while driving on the Jazz course: piano, guitar, double bass. Computed by art/blender/strumenti_jazz.py (no samples).\n// passo = seconds from one note to the next, prima = silence before each; for each instrument: [note (midi), where it is]\nexport default ' + json.dumps(dict(passo=PASSO, prima=PRIMA, **TAB))[:-1] + ', "b": "' + base64.b64encode(B_).decode() + '" };\n'
for d in [W] + [a + '/suoni' for a in A_[1:2]]: open(d + '/strumenti.js', 'w', encoding='utf-8', newline='\n').write(T_)
print('RISULTATO mp3 KB', len(B_) // 1024, 'js KB', len(T_) // 1024, 'secondi', len(X) / SR)
