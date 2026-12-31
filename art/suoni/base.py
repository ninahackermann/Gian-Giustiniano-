# The laboratory of the sounds of the game. Every noise is computed here from nothing, with the physics of the thing that makes it (bubbles that ring, wood that knocks, air that whistles): no recording,
# no sample, nobody else's work. python tutti.py [name ...] -> game/suoni/<file>.mp3 and the list game/suoni/elenco.js
import numpy as np, math, os, subprocess, sys
from scipy import signal as sg
SR = 44100; PI = math.pi; QUI = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('AUD_OUT') or os.path.join(QUI, '..', '..', 'game', 'suoni') + '/' # (AUD_OUT: a trial folder, with its slash)
N_ = lambda sec: int(round(sec * SR)); T_ = lambda sec: np.arange(N_(sec)) / SR; rng = np.random.default_rng
def norma(x): return x / (np.sqrt(np.mean(x ** 2)) + 1e-12)
def curva(n, P): # an equalizer drawn by points (frequency, dB)
    F = np.maximum(np.fft.rfftfreq(n, 1 / SR), 8); f, d = zip(*P); return 10 ** (np.interp(np.log(F), np.log(f), d) / 20)
def rumore(n, P, seme=0): # noise with the colour drawn by the points; its end joins its beginning
    r = rng(seme); A = curva(n, P); A[0] = 0; return norma(np.fft.irfft(A * np.exp(2j * PI * r.random(len(A))), n))
def tinta(x, P): return np.fft.irfft(np.fft.rfft(x) * curva(len(x), P), len(x)) # the same equalizer on a sound that goes round
def banda(n, f0, f1, seme=0, dolce=.35): w = dolce; return rumore(n, [(f0 * 2 ** -3, -60), (f0 * 2 ** -w, -14), (f0 * 2 ** (w / 2), 0), (f1 * 2 ** (-w / 2), 0), (f1 * 2 ** w, -14), (f1 * 2 ** 3, -60)], seme)
def lento(n, fmax, seme=0, fmin=0): # a slow random movement that comes back to its start: mean 0, spread 1
    r = rng(seme); k = np.arange(1, max(2, int(fmax * n / SR) + 1)); k = k[k >= fmin * n / SR]; t = np.arange(0, n, 64); x = np.zeros(len(t))
    for q in k: x += np.cos(2 * PI * q * t / n + 2 * PI * r.random()) * (r.normal() * .5 + 1) / max(1, q / (fmax * n / SR * .3)) ** .5
    x = np.interp(np.arange(n), np.append(t, n), np.append(x, x[0])); return (x - x.mean()) / (x.std() + 1e-9)
def somma(x, i, g): # adds a grain at sample i, going round at the end
    n = len(x); i = int(i) % n; m = min(len(g), n); g = g[:m]; e = min(n - i, m); x[i:i + e] += g[:e]
    if e < m: x[:m - e] += g[e:]
def pan(p): a = (p + 1) * PI / 4; return math.cos(a), math.sin(a)
def bolla(r, a=1, sale=.10, t0=0): # one air bubble of radius r (metres) that rings in water and rises to the surface (Minnaert; van den Doel)
    f = 3.26 / r; d = .13 / r + .0072 * r ** -1.5; n = int(min(.6, 6.0 / d) * SR); t = np.arange(n) / SR; s = sale * d; g = np.sin(2 * PI * f * (t + s * t * t / 2)) * np.exp(-d * t); m = min(n, 24); g[:m] *= np.linspace(0, 1, m); return a * g
def bolle(n, al_sec, r0, r1, seme=0, forza=1.4, sale=.10, prob=1.6, largo=.8, quando=None): # a crowd of bubbles, left and right; quando(t 0..1) = how thick they are along the loop
    g = rng(seme); X = np.zeros((2, n)); q = int(al_sec * n / SR)
    for _ in range(q):
        i = g.random() * n
        if quando is not None and g.random() > quando(i / n): continue
        r = r0 * (r1 / r0) ** (g.random() ** prob); b = bolla(r, (r / r1) ** forza * abs(g.normal(.6, .4)), sale * (g.random() < .5)); l, d = pan((g.random() * 2 - 1) * largo); somma(X[0], i, b * l); somma(X[1], i, b * d)
    return X
def grani(n, al_sec, durata, f0, f1, seme=0, largo=.8, coda=1.5, quando=None): # short breaths of noise, each with its own colour and place
    g = rng(seme); X = np.zeros((2, n)); base = g.normal(size=SR * 2)
    for _ in range(int(al_sec * n / SR)):
        i = g.random() * n
        if quando is not None and g.random() > quando(i / n): continue
        d = durata[0] * (durata[1] / durata[0]) ** g.random(); m = max(16, int(d * SR)); k = g.integers(0, len(base) - m); f = f0 * (f1 / f0) ** g.random(); t = np.arange(m) / m; w = base[k:k + m] * np.minimum(1, t * 12) * np.exp(-t * 5)
        b, a = sg.butter(1, [f / 1.5 / (SR / 2), min(.95, f * 1.5 / (SR / 2))], 'band'); w = sg.lfilter(b, a, w) * g.exponential() ** coda; l, r = pan((g.random() * 2 - 1) * largo); somma(X[0], i, w * l); somma(X[1], i, w * r)
    return X
def modi(F, D, A, sec, seme=None, colpo=.0): # a struck thing: its tones F (Hz), how long each lasts D (s to fall by 60 dB), how loud A
    t = T_(sec); x = np.zeros(len(t)); g = rng(seme)
    for f, d, a in zip(F, D, A):
        if f < SR * .45: x += a * np.sin(2 * PI * f * t + (g.random() * .6 if seme is not None else 0)) * np.exp(-6.91 * t / d)
    if colpo: m = N_(.004); x[:m] += colpo * rng(seme).normal(size=m) * np.linspace(1, 0, m) ** 2
    m = 20; x[:m] *= np.linspace(0, 1, m); return x
def inv(t, P): x, y = zip(*P); return np.interp(t, x, y) # an envelope by points (second, level)
def filtro(x, tipo, f, ordine=2): return sg.sosfilt(sg.butter(ordine, np.array(f) / (SR / 2), tipo, output='sos'), x, axis=-1)
def scivola(x, f, q=2.0, passo=64): # a band filter whose place moves: f = one frequency per sample
    y = np.zeros_like(x); z = np.zeros(2); f = np.broadcast_to(f, x.shape)
    for i in range(0, len(x), passo): w = 2 * PI * min(f[i], SR * .42) / SR; al = math.sin(w) / (2 * q); b = np.array([al, 0, -al]) / (1 + al); a = np.array([1, -2 * math.cos(w) / (1 + al), (1 - al) / (1 + al)]); y[i:i + passo], z = sg.lfilter(b, a, x[i:i + passo], zi=z)
    return y
def fase(f): return 2 * PI * np.cumsum(f) / SR # the phase of a tone whose pitch moves
def coda(x, rt=1.2, buio=.6, pre=.012, umido=.3, seme=9): # the room, the wood, the valley around a sound (one channel in, two out)
    n = N_(rt * 1.2); t = np.arange(n) / SR; Y = []
    for c in (0, 1):
        g = rng(seme + c); ir = np.zeros(n)
        for f0, f1, k in ((90, 400, 1.15), (400, 1500, 1.0), (1500, 5000, 1 - buio * .5), (5000, 12000, 1 - buio * .85)): ir += filtro(g.normal(size=n), 'band', (f0, f1), 1) * np.exp(-6.91 * t / (rt * max(.12, k)))
        ir /= np.sqrt(np.sum(ir ** 2)); w = sg.fftconvolve(np.concatenate([np.zeros(N_(pre)), x]), ir); y = np.zeros(len(w)); y[:len(x)] += x; Y.append(y * (1 - umido * .4) + w * umido)
    return np.array(Y)
def satura(x, k): return np.tanh(x * k) / math.tanh(k) # warmth: low tones become audible on the small loudspeaker of a phone
def due(x): return np.array([x, x])
def ritmo(x, d): return sg.resample_poly(x, *d)
# ---------- loudness, as the ear hears it
def peso(x): # A-weighted level of the loudest 0.4 s, in dB below full scale
    x = np.atleast_2d(x); n = x.shape[1]; F = np.fft.rfftfreq(n, 1 / SR); f2 = F ** 2; A = 1.2588 * (12194 ** 2 * f2 ** 2) / ((f2 + 20.6 ** 2) * np.sqrt((f2 + 107.7 ** 2) * (f2 + 737.9 ** 2)) * (f2 + 12194 ** 2) + 1e-9); y = np.fft.irfft(np.fft.rfft(x) * A, n); m = max(1, min(n, N_(.4))); e = np.cumsum(np.concatenate([[0], (y ** 2).mean(0)])); return 10 * math.log10((e[m:] - e[:-m]).max() / m + 1e-12)
def livello(x, db=-20, tetto=.89): # the same loudness for all, without going over the top (a soft knee where it would)
    x = x * 10 ** ((db - peso(x)) / 20); p = np.abs(x).max()
    if p > tetto: y = np.abs(x); k = tetto * .7; x = np.where(y > k, np.sign(x) * (k + (tetto - k) * np.tanh((y - k) / (tetto - k))), x)
    return x
def orli(x, a=.003, b=.03): x = np.array(x, float); m, k = N_(a), min(N_(b), x.shape[-1] // 2); x[..., :m] *= np.linspace(0, 1, m); x[..., -k:] *= np.linspace(1, 0, k) ** 1.5; return x
PROVE = os.environ.get('AUD_PROVE') # a folder where every sound is also kept as numbers, to look at it (optional)
def prova(nome, x): PROVE and np.save(os.path.join(PROVE, nome + '.npy'), x.astype(np.float32))
CORSA = .25 # a loop is written with a quarter of a second more before and after: the game goes round inside, where the file has no seam
ELENCO = {}
def mp3(nome, x, kbps):
    x = np.atleast_2d(x); f = OUT + nome + '.mp3'; os.makedirs(OUT, exist_ok=True); p = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', str(len(x)), '-i', '-', '-c:a', 'libmp3lame', '-b:a', f'{kbps}k', '-map_metadata', '-1', '-write_xing', '1', f], input=x.T.astype('<f4').tobytes(), capture_output=True); assert p.returncode == 0, p.stderr.decode(); return os.path.getsize(f)
SOLITARI = 'mare vento bosco giungla citta folla fuoco'.split() # the loops that several courses share, each in a file of its own; every other loop travels with the sounds of its course (fewer files, fewer waits)
def giro(nome, x, db=-20, kbps=None): # a sound that goes round (never above 64: it is enough for noise on a phone, and whoever has a weak connection waits a third less)
    if nome not in SOLITARI: return giro_dentro(nome, x, db)
    x = livello(np.atleast_2d(x), db); n = x.shape[1]; k = N_(CORSA); y = np.concatenate([x[:, -k:], x, x[:, :k]], 1); b = mp3(nome, y, min(kbps or 64, 64)); ELENCO[nome] = dict(g=round(n / SR, 5)); print(f'{nome:14s} giro {n / SR:5.1f}s {len(x)}ch {b / 1024:5.0f} KB  picco {np.abs(x).max():.2f} forza {peso(x):.1f}'); prova(nome, x)
COLPI = {}
def colpo(nome, x, db=-14, a=.002, b=.03): # a sound that happens once
    x = np.atleast_2d(livello(x, db)); f = np.flatnonzero(np.abs(x).max(0) > np.abs(x).max() * .0022); x = x[:, :min(x.shape[1], f[-1] + N_(.02))]; x = np.atleast_2d(orli(x, a, min(b, x.shape[1] / SR * .5))); COLPI[nome] = x; print(f'{nome:14s} colpo {x.shape[1] / SR:5.2f}s {len(x)}ch picco {np.abs(x).max():.2f} forza {peso(x):.1f}'); prova(nome, x)
GIRI = {}
def segnagiro(nome): # kept next to the numbers, for piste.py
    import json; f = os.path.join(PROVE, 'giri.json'); G = json.load(open(f)) if os.path.exists(f) else {}; G[nome] = GIRI[nome]; json.dump(G, open(f, 'w'))
def giro_dentro(nome, x, db=-20): # a sound that goes round, kept inside a collection (no file of its own)
    x = livello(np.atleast_2d(x), db); n = x.shape[1]; COLPI[nome] = con_corsa(x); GIRI[nome] = round(n / SR, 5); PROVE and segnagiro(nome); print(f'{nome:14s} giro {n / SR:5.1f}s {len(x)}ch dentro la raccolta, forza {peso(x):.1f}'); prova(nome, x)
def con_corsa(x): k = N_(CORSA); return np.concatenate([x[:, -k:], x, x[:, :k + N_(.05)]], 1)
def raccolta(file, nomi, kbps=80): # many short sounds one after the other in a single file
    ch = max(len(COLPI[k]) for k in nomi); t = .1; L = [np.zeros((ch, N_(.1)))]
    for k in nomi: x = COLPI[k]; x = np.repeat(x, ch // len(x), 0) if len(x) < ch else x; ELENCO[k] = dict(f=file, a=round(t, 4), l=round(x.shape[1] / SR, 4), **({'g': GIRI[k]} if k in GIRI else {})); L += [x, np.zeros((ch, N_(.08)))]; t += (x.shape[1] + N_(.08)) / SR
    b = mp3(file, np.concatenate(L, 1), kbps); print(f'== {file}: {len(nomi)} suoni, {t:.1f}s, {b / 1024:.0f} KB')
