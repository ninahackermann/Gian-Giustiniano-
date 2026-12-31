# The small acrobats of the coast: the "high five", their voices, the liana that takes the weight of a kart, the leaves one flies through; the flamingos.
from base import *
from animali import voce, stanza
def cinque(): # two palms: a few impacts within some thousandths of a second, the air that escapes between them, the hollow of the hand
    n = N_(.42); x = np.zeros(n); r = rng(3)
    for t0, a in ((0, 1), (.0042, .75), (.0095, .55), (.0125, .28)): i = N_(t0); m = N_(.05); q = np.arange(m) / SR; w = r.normal(size=m); x[i:i + m] += a * (filtro(w, 'band', (900, 3400), 2) * np.exp(-q * 150) * 1.5 + filtro(w, 'band', (3200, 9000), 1) * np.exp(-q * 330) * .8)
    q = np.arange(n) / SR; x += .8 * np.sin(fase(420 - 900 * np.minimum(q, .12))) * np.exp(-q * 62) + .35 * np.sin(2 * PI * 1180 * q) * np.exp(-q * 95); colpo('cinque', coda(satura(x / np.abs(x).max(), 1.7), .34, .35, .006, .22), -12, .0005, .12)
def verso(nome, note, db, seme): # small round calls, one after the other: (start, length, pitch at the start, at the top, at the end, open mouth 0..1, strength)
    n = N_(max(a + l for a, l, *_ in note) + .06); x = np.zeros(n)
    for k, (a, l, f0, f1, f2, ap, g) in enumerate(note):
        m = N_(l); t = np.arange(m) / m; f = np.interp(t, [0, .32, .7, 1], [f0, f1, (f1 + f2) / 2, f2]); F = [(lerp(620, 1150, ap), 260, 1), (lerp(1250, 2100, ap), 420, .55), (3300, 700, .30), (5200, 1100, .12)]
        y = voce(f, l, F, 14, .7, .35 + .5 * ap, inv(t, [(0, 0), (.10, .95), (.55, 1), (1, 0)]), .05 + .05 * ap, seme + k); x[N_(a):N_(a) + m] += y / (np.abs(y).max() + 1e-9) * g
    colpo(nome, stanza(x, .6, .20), db, .002, .15)
lerp = lambda a, b, t: a + (b - a) * t
def scimmie():
    verso('scimmia1', [(0, .10, 620, 980, 760, .15, .7), (.13, .10, 660, 1060, 800, .25, .8), (.27, .30, 760, 1560, 1050, 1, 1)], -15, 11) # "u-u-aah!"
    verso('scimmia2', [(0, .085, 980, 1500, 1200, .7, .9), (.105, .085, 1040, 1620, 1260, .8, 1), (.21, .085, 1100, 1720, 1330, .8, 1), (.315, .085, 1040, 1600, 1250, .7, .9), (.42, .16, 1100, 1900, 1050, 1, 1)], -16, 23) # laughing
    verso('scimmia3', [(0, .17, 700, 1240, 900, .3, .85), (.20, .26, 900, 1880, 1500, .9, 1)], -15, 37) # "u-ih!"
def liana(): # fibres that stretch: many small slips, slower and slower, on a long hollow thing; and the leaves that shake
    sec = .95; n = N_(sec); x = np.zeros(n); r = rng(8); t = 0.0; dt = .0062
    while t < .62: i = N_(t); m = N_(.022); q = np.arange(m) / SR; f = 330 + 260 * t + 24 * r.normal(); k = min(m, n - i); x[i:i + k] += ((np.sin(2 * PI * f * q) + .6 * np.sin(2 * PI * f * 2.36 * q) + .35 * np.sin(2 * PI * f * 4.1 * q)) * np.exp(-q * 210) * (.6 + .5 * r.random()) * np.exp(-t * 2.4))[:k]; t += dt * (1 + .35 * r.normal() * .3); dt *= 1.022
    g = grani(N_(sec), 190, (.006, .03), 2600, 9000, 5, .5, 1.2, lambda q: max(0, 1 - q * 1.25)).mean(0); x = x / np.abs(x).max() + .55 * g / (np.abs(g).max() + 1e-9); colpo('liana', coda(x, .5, .5, .01, .18), -18, .003, .25)
def fruscio(): # through a curtain of leaves
    sec = .85; n = N_(sec); t = np.arange(n) / SR; E = lambda q: math.exp(-((q - .34) / .20) ** 2); g = grani(n, 900, (.004, .022), 2200, 10500, 6, .8, 1.0, E); w = np.array([scivola(rumore(n, [(150, -12), (900, 0), (7000, -8)], 7 + c), np.interp(t, [0, .3, .85], [700, 2300, 900]), 1.2) for c in (0, 1)]); w /= w.std(); g /= g.std(); e = np.exp(-((t - .30) / .19) ** 2); colpo('fruscio', (g * .8 + w * .55) * (e + .15 * np.exp(-t * 4)) * np.minimum(1, t * 60), -17, .01, .3)
def fenicotteri(): # the flamingos: a short rough call like that of a goose, and the flock that runs on the water and takes off
    def voc(f0, sec, seme): t = T_(sec); f = np.interp(t, [0, sec * .16, sec * .6, sec], [f0 * .84, f0 * 1.10, f0 * 1.03, f0 * .78]); return voce(f, sec, [(760, 240, 1), (1580, 380, .8), (2850, 650, .32)], 24, .7, .85, inv(t, [(0, 0), (.016, 1), (sec * .6, .8), (sec, 0)]), .05, seme)
    for i, L in enumerate((((0, .17, 318), (.20, .24, 345)), ((0, .12, 398), (.15, .12, 420), (.30, .24, 372)))):
        x = np.zeros(N_(L[-1][0] + L[-1][1] + .05))
        for j, (a, l, f) in enumerate(L): y = voc(f, l, 40 + 7 * i + j); somma(x, a * SR, y / np.abs(y).max() * (.8 + .1 * j))
        colpo(f'fenicottero{i + 1}', coda(x, 1.0, .45, .02, .28), -20, .003, .3)
    sec = 3.6; n = N_(sec); r = rng(21); X = np.zeros((2, n + SR)); E = lambda t: math.exp(-((t - .85) / .62) ** 2)
    def posa(t, y, p, g): i = N_(t); k = min(len(y), X.shape[1] - i); X[0, i:i + k] += y[:k] * g * math.cos((p + 1) * PI / 4); X[1, i:i + k] += y[:k] * g * math.sin((p + 1) * PI / 4)
    for _ in range(210): # feet on the water
        t = r.uniform(0, 2.5)
        if r.random() > E(t): continue
        m = N_(.075); q = np.arange(m) / SR; y = filtro(r.normal(size=m), 'band', (1100, r.uniform(4200, 8200)), 2) * np.exp(-q * r.uniform(55, 95)) * np.clip(q / .004, 0, 1); y = y / np.abs(y).max() + .5 * np.sin(fase(np.interp(q, [0, .05], [r.uniform(380, 620), r.uniform(800, 1250)]))) * np.exp(-q * 70); posa(t, y, r.uniform(-.8, .8), r.uniform(.35, 1))
    for _ in range(150): # wings
        t = r.uniform(.15, 3.3)
        if r.random() > math.exp(-((t - 1.5) / .95) ** 2): continue
        m = N_(.13); q = np.arange(m) / SR; y = filtro(r.normal(size=m), 'band', (240, r.uniform(700, 1300)), 1) * np.sin(PI * np.clip(q / .13, 0, 1)) ** 2; posa(t, y / np.abs(y).max(), r.uniform(-.7, .7), r.uniform(.25, .62))
    for k in range(17): t = .25 + 2.7 * (k + r.random()) / 17; y = voc(r.uniform(270, 430), r.uniform(.13, .25), 60 + k); posa(t, filtro(y / np.abs(y).max(), 'low', 2600, 1), r.uniform(-.9, .9), r.uniform(.10, .30)) # far calls
    X = orli(X[:, :n], .01, .5); w = coda(X.mean(0), 1.2, .45, .02, .5); w[:, :n] = w[:, :n] * .45 + X * .8; w[:, n:] *= .45; colpo('stormo', w, -19, .004, .6)
def farfalle(): # a crowd of paper wings that opens all at once: every beat is a very short breath, soft, each wing at its own pace
    sec = 2.1; n = N_(sec); X = np.zeros((2, n)); r = rng(77)
    for k in range(30):
        f = r.uniform(8, 13); t0 = .95 * r.random() ** 1.4; dur = r.uniform(.5, 1.1); g = pan(r.uniform(-.85, .85)); c = 1300 * 2 ** r.uniform(0, 1.5); A = r.uniform(.4, 1); t = t0 + r.random() / f
        while t < min(t0 + dur, sec - .05):
            for e, a in ((0, 1), (.42 / f, .45)): # down, then up, more lightly
                m = N_(r.uniform(.022, .036)); i = N_(t + e); y = filtro(r.normal(size=m), 'band', (c * .55, c * 1.8), 1) * np.hanning(m); h = min(m, n - i); b = A * a * math.sin(PI * (t - t0) / dur) ** .7 * r.uniform(.7, 1) / (np.abs(y).max() + 1e-9)
                if h > 0: X[0, i:i + h] += b * g[0] * y[:h]; X[1, i:i + h] += b * g[1] * y[:h]
            t += r.uniform(.92, 1.08) / f
    t = T_(sec); X += .16 * banda(n, 500, 1500, 5) * inv(t, [(0, 0), (.25, 1), (1.0, .5), (2.0, 0)]); w = coda(X.mean(0), 1.1, .5, .02, .35); w[:, :n] = w[:, :n] * .5 + X * .75; w[:, n:] *= .5; colpo('farfalle', w, -22, .01, .5)
TUTTI = [cinque, scimmie, liana, fruscio, fenicotteri, farfalle]; NOMI = 'cinque scimmia1 scimmia2 scimmia3 liana fruscio fenicottero1 fenicottero2 stormo farfalle'
if __name__ == '__main__': # only these, added to the list that is already there
    import ast, base
    for f in TUTTI: f()
    raccolta('colpi_costa', NOMI.split(), 96); x = np.abs(base.COLPI[NOMI.split()[0]]).max(0); ELENCO['colpi_costa'] = dict(p=round(.1 + int(np.argmax(x > .05)) / SR, 5)); p = base.OUT + 'elenco.js'; s = open(p).read(); i = s.index('{', s.index('ELENCO =')); E = ast.literal_eval(s[i:s.rindex('}') + 1]); E.update(ELENCO); open(p, 'w').write(s[:i] + str(E).replace(' ', '') + s[s.rindex('}') + 1:])
