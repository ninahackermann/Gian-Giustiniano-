# The boulevard that folds: a street of stone that stands up, gravity that turns over, a mirror one goes through, pieces of town that find their place again, and a place where nothing has any weight.
from base import *
def _put(X, a, y, p=0., g=1.): l, d = pan(p); i = N_(a); m = min(y.shape[-1], X.shape[1] - i); X[0, i:i + m] += y[:m] * g * l; X[1, i:i + m] += y[:m] * g * d
def piega_pietra(): # half a kilometre of houses that rises all together: a deep grinding of stone, slabs that knock against each other, glasses that ring in the windows, and at the end everything sits down
    sec = 5.2; n = N_(sec); t = np.arange(n) / SR; a = inv(t, [(0, 0), (.5, .7), (1.6, 1), (3.4, .9), (4.5, .25), (sec, 0)]); X = np.array([rumore(n, [(90, -14), (190, -3), (340, 0), (620, -4), (1200, -14), (2600, -28), (7000, -44)], 11 + c) * np.clip(1 + .42 * lento(n, 9, 13 + c) + .25 * lento(n, 27, 15 + c), .1, 2.4) for c in (0, 1)]); X = np.array([satura(w * .6, 1.5) for w in X]) * a * .85
    X += grani(n, 46, (.006, .030), 240, 980, 21, .8, 1.5, lambda q: np.interp(q, [0, .1, .6, .86, 1], [.2, 1, .9, .3, 0])) * 1.15; r = rng(23)
    for k, (f0, f1, p, g) in enumerate(((188, 262, -.3, .30), (251, 371, .35, .24), (322, 447, 0, .16))): f = np.interp(t, [0, 1, 3.6, sec], [f0, f0 * 1.06, f1, f1 * .985]) * (1 + .006 * lento(n, 7, 31 + k)); q = fase(f); y = (np.sin(q) + .5 * np.sin(2 * q + 1) + .28 * np.sin(3 * q)) * inv(t, [(0, 0), (.9, 1), (3.5, .9), (4.6, 0), (sec, 0)]) * (1 + .3 * lento(n, 13, 41 + k)); _put(X, 0, y, p, g * .62)
    for _ in range(22): i = .5 + 3.4 * r.random(); f = 1500 * 2 ** (1.1 * r.random()); _put(X, i, modi([f, f * 2.63, f * 4.1], [.16, .09, .05], [1, .45, .2], .3), 1.6 * r.random() - .8, .05 * (.4 + r.random()))
    b = modi([168, 243, 381, 590, 905], [.50, .42, .30, .18, .10], [1, .9, .6, .35, .18], .8, 5, 1.2); _put(X, 4.28, b / np.abs(b).max(), 0, .95); _put(X, 4.47, b / np.abs(b).max(), .2, .30); colpo('piega_pietra', X, -14, .01, .4)
def gravita(): # the ground lets go: a wide breath that goes round the head, and a note that climbs without ever arriving
    sec = 3.9; n = N_(sec); t = np.arange(n) / SR; r = rng(51); a = inv(t, [(0, 0), (.25, .7), (1.5, 1), (2.9, .6), (sec, 0)]); w = scivola(r.normal(size=n), np.interp(t, [0, .8, 1.9, 3.0, sec], [380, 900, 1750, 760, 330]), 1.5); w = w / np.abs(w).max() * a; g = np.sin(2 * PI * (.28 * t + .07 * t * t)); X = np.array([w * np.sqrt(.5 - .42 * g), w * np.sqrt(.5 + .42 * g)]) * .85; S = np.zeros((2, n))
    for k in range(7): # octaves that come in from below and go out above
        q = (k / 7 + t / sec * .9) % 1; f = 130.8 * 2 ** (q * 4.2); e = np.sin(PI * q) ** 2; ph = fase(f); s = (np.sin(ph) + .22 * np.sin(2 * ph)) * e; S[0] += s * (.9 if k % 2 else .55); S[1] += s * (.55 if k % 2 else .9)
    X += S * a * .17; colpo('gravita', X, -15, .02, .5)
def specchio_varco(): # through the glass: a ring of water that opens, and many small bells
    sec = 2.5; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); r = rng(61)
    for k, (m, d) in enumerate(((74, 0), (81, .03), (86, .065), (93, .10), (98, .15), (90, .24), (86, .36))): f = 440 * 2 ** ((m - 69) / 12); _put(X, d, modi([f, f * 2.01, f * 2.98, f * 4.4], [.85, .5, .3, .15], [1, .35, .18, .1], 1.7), (-.5, .5)[k % 2] * (.3 + .1 * k), .26 * .93 ** k)
    for k in range(3): m = N_(.34); q = np.arange(m) / SR; y = np.sin(fase(330 * 2 ** (1.35 * (1 - np.exp(-q * 13))) * (1 + .25 * k))) * np.exp(-q * 13) * np.minimum(1, q / .004); _put(X, .01 + .075 * k, y, (-.3, .3, 0)[k], .50 - .12 * k)
    w = filtro(r.normal(size=n), 'band', (1100, 5200), 1); X += np.array([w, np.roll(w, 260)]) / np.abs(w).max() * np.exp(-t * 3.6) * np.minimum(1, t / .03) * .30; X += grani(n, 130, (.0015, .006), 2200, 7000, 63, .8, 1.4, lambda q: math.exp(-((q - .12) / .22) ** 2)) * .35; colpo('specchio_varco', np.array([coda(X[0], .9, .25, .02, .22, 3)[0], coda(X[1], .9, .25, .02, .22, 4)[1]]), -15, .001, .5)
def aggancio(): # a piece of town as big as a square finds its place: stone against stone, and the street is one again
    sec = .95; n = N_(sec); t = np.arange(n) / SR; x = np.zeros(n); r = rng(71); b = modi([214, 327, 505, 790, 1260, 2050], [.20, .17, .12, .07, .045, .025], [1, .95, .8, .6, .4, .22], .6, 9, 1.4); b /= np.abs(b).max(); x[:len(b)] += b; i = N_(.062); m = min(len(b), n - i); x[i:i + m] += b[:m] * .42
    f = 245 * np.exp(-t * 9) + 150; x += np.sin(fase(f)) * np.exp(-t * 10) * np.minimum(1, t / .003) * .75; w = filtro(r.normal(size=n), 'band', (320, 2100), 1); x += w / np.abs(w).max() * np.exp(-t * 11) * np.minimum(1, t / .008) * .36; colpo('aggancio', coda(satura(x / np.abs(x).max(), 1.5), .7, .5, .010, .20), -13, .001, .3)
def acqua_anello(): # the two arms of a river that climb, lean towards each other and meet
    sec = 4.1; n = N_(sec); t = np.arange(n) / SR; q = lento(n, 8, 83); a = inv(t, [(0, 0), (.7, .35), (2.0, .85), (2.34, 1), (2.42, 1.35), (2.9, .55), (sec, 0)]); X = np.array([rumore(n, [(140, -14), (330, -3), (800, 0), (1900, -4), (4200, -12), (9000, -26)], 85 + c) * np.clip(1 + .4 * lento(n, 11, 87 + c), .15, 2) for c in (0, 1)]) * a * .55
    X += bolle(n, 60, .0030, .012, 89, 1.1, .3, 1.3, .9) * np.interp(t, [0, 1.8, 2.4, 3.4, sec], [.1, .5, 1.3, .6, 0]) * .8; w = filtro(rng(91).normal(size=n), 'band', (500, 4200), 1); k = np.maximum(t - 2.36, 0); X += np.array([w, np.roll(w, 410)]) / np.abs(w).max() * (t > 2.36) * np.minimum(1, k / .012) * np.exp(-k * 3.4) * .95
    for d, m, p in ((2.40, 76, -.3), (2.47, 83, .3), (2.56, 88, 0)): f = 440 * 2 ** ((m - 69) / 12); _put(X, d, modi([f, f * 2.0, f * 3.01], [.8, .4, .2], [1, .3, .12], 1.4), p, .16)
    colpo('acqua_anello', X, -15, .02, .6)
def lieve_su(): # the weight goes away: the roots let go of the earth, and everything breathes in
    sec = 2.9; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); a = inv(t, [(0, 0), (.55, .8), (1.3, 1), (2.1, .6), (sec, 0)])
    for k, m in enumerate((60, 67, 72, 76, 79, 84)): f = 440 * 2 ** ((m - 69) / 12) * (1 + .03 * (1 - np.exp(-t * 1.6))) * .972; y = np.sin(fase(f) + k) * (1 + .22 * np.sin(2 * PI * (4.1 + .5 * k) * t + k)) * inv(t, [(0, 0), (.16 * k + .02, 0), (.16 * k + .5, 1), (2.0, .7), (sec, 0)]); _put(X, 0, y, (-.6, .6, -.3, .3, -.1, .1)[k], .17 * .92 ** k)
    X += np.array([scivola(rng(93 + c).normal(size=n), np.geomspace(340, 1900, n), 1.4) for c in (0, 1)]) * a * .06; X += grani(n, 70, (.004, .018), 260, 1100, 95, .7, 1.5, lambda q: math.exp(-((q - .12) / .12) ** 2)) * .9; colpo('lieve_su', X, -16, .01, .5)
def lieve_giu(): # everything remembers its weight: a slide down, trees, benches and stones that land one after the other, and the leaves that shake
    sec = 2.3; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n)); r = rng(97); f = np.interp(t, [0, .5, .62, sec], [520, 205, 190, 190]); y = (np.sin(fase(f)) + .4 * np.sin(2 * fase(f))) * inv(t, [(0, 0), (.06, 1), (.42, .8), (.56, 0), (sec, 0)]); _put(X, 0, y, 0, .34)
    for k, (d, g, p) in enumerate(((.46, 1, 0), (.58, .6, -.6), (.66, .55, .55), (.79, .45, -.3), (.88, .5, .7), (1.02, .35, -.7), (1.16, .28, .25), (1.36, .2, -.1))): q = 1 + .35 * r.random(); b = modi([158 * q, 236 * q, 372 * q, 610 * q, 1040 * q], [.24, .19, .13, .07, .04], [1, .9, .65, .4, .2], .5, 101 + k, 1.3); _put(X, d, b / np.abs(b).max(), p, .8 * g)
    X += grani(n, 420, (.002, .009), 1900, 6800, 103, .8, 1.4, lambda q: np.interp(q, [0, .19, .24, .45, 1], [0, 0, 1, .4, 0])) * .8; colpo('lieve_giu', X, -14, .005, .5)
def case_cric(): # whole rows of houses that lean like reeds: beams, hinges and stone, slowly
    sec = 3.3; n = N_(sec); t = np.arange(n) / SR; X = np.zeros((2, n))
    for k, (d, l, f0, f1, p, g) in enumerate(((0, 1.25, 236, 318, -.6, 1), (.55, 1.1, 352, 268, .6, .7), (1.15, 1.35, 204, 287, .2, .95), (1.95, 1.2, 306, 222, -.35, .75))):
        m = N_(l); q = np.arange(m) / SR; f = np.linspace(f0, f1, m) * (1 + .03 * lento(m, 16, 111 + k)); tr = np.sin(fase(f * .5)); y = np.sign(tr) * np.abs(tr) ** .25; y = filtro(np.diff(y, prepend=0.), 'band', (260, 2300), 1); y = scivola(y, np.linspace(620, 900, m) * (1 + .1 * k), 2.2); _put(X, d, y / (np.abs(y).max() + 1e-9) * np.sin(PI * q / l) ** .8 * (1 + .5 * lento(m, 9, 121 + k)), p, .55 * g)
    X += np.array([rumore(n, [(150, -6), (320, 0), (700, -8), (1800, -24), (6000, -44)], 125 + c) for c in (0, 1)]) * inv(t, [(0, 0), (.8, 1), (2.5, .8), (sec, 0)]) * .20; colpo('case_cric', np.array([coda(X[0], .8, .45, .014, .18, 5)[0], coda(X[1], .8, .45, .014, .18, 6)[1]]), -16, .01, .4)
def viale(): # a boulevard far enough to hear it all together: voices at the tables, cups, steps, a bicycle, the leaves
    n = N_(11); X = np.array([rumore(n, [(160, -18), (300, -4), (520, 0), (950, -5), (1900, -15), (4000, -28), (9000, -42)], 131 + c) * np.clip(1 + .5 * lento(n, 5.5, 133 + c) + .25 * lento(n, 1.2, 135 + c), .1, 2.4) for c in (0, 1)]) * .33; r = rng(137)
    for k in range(64): # somebody says something: three, four syllables that cannot be understood
        d = n / SR * r.random(); p = 1.5 * r.random() - .75; f0 = (118, 205, 232, 148)[k % 4] * (1 + .12 * r.normal()); g = .5 + .5 * r.random()
        for j in range(3 + int(3 * r.random())):
            m = N_(.11 + .05 * r.random()); q = np.arange(m) / m; f = f0 * (1 + .10 * np.sin(PI * q) - .03 * j); ph = fase(f); F1 = 420 + 330 * r.random(); F2 = 1000 + 900 * r.random(); y = sum(np.sin(h * ph + h) * (math.exp(-((h * f0 - F1) / 170) ** 2) + .4 * math.exp(-((h * f0 - F2) / 260) ** 2)) for h in range(1, 15)) * np.sin(PI * q) ** .7; i = int((d + j * .15) * SR); l, e = pan(p)
            somma(X[0], i, y * g * l * .060); somma(X[1], i, y * g * e * .060)
    for _ in range(26): f = 1900 * 2 ** (.9 * r.random()); i = int(r.random() * n); y = modi([f, f * 2.4, f * 3.9], [.09, .05, .03], [1, .5, .3], .18) * (.3 + .7 * r.random()) * .055; l, e = pan(1.4 * r.random() - .7); somma(X[0], i, y * l); somma(X[1], i, y * e)
    for d in (3.1, 3.34, 8.2): y = modi([2093, 4210, 5630], [.35, .2, .1], [1, .4, .2], .6) * .035; somma(X[0], int(d * SR), y * .5); somma(X[1], int(d * SR), y)
    X += np.array([rumore(n, [(900, -20), (2400, -4), (4200, 0), (8000, -8), (13000, -22)], 141 + c) * np.clip(lento(n, .8, 143 + c) * .8 + .3, 0, 2) for c in (0, 1)]) * .05; giro('viale', X, -24, 56)
# The mirrors of the seasons: where the kart touches it the glass goes away in what that season is made of. Only air, petals, leaves and ice: the notes are played by the game, on the chord of the music
def _aria(n, bande, punti, seme, k=.3, f=12): t = np.arange(n) / SR; return np.array([rumore(n, bande, seme + c) * np.clip(1 + k * lento(n, f, seme + 3 + c), .1, 2) for c in (0, 1)]) * inv(t, punti)
def _fruscii(X, q, da, a, seme, f0, f1, l0, l1, trem, g): # light things that turn over in the air, one by one
    r = rng(seme)
    for _ in range(q):
        l = l0 + (l1 - l0) * r.random(); m = N_(l); u = np.arange(m) / SR; c = f0 * (f1 / f0) ** r.random(); w = filtro(r.normal(size=m + 600), 'band', (c * .72, min(c * 1.45, 15000)), 1)[300:300 + m]; y = w / (np.abs(w).max() + 1e-9) * np.sin(PI * u / l) ** .8 * (.45 + .55 * np.sin(2 * PI * (trem[0] + (trem[1] - trem[0]) * r.random()) * u + 6 * r.random()) ** 2); d = da + (a - da) * r.random() ** 1.5
        _put(X, d, y, 1.7 * r.random() - .85, g * (.35 + .65 * r.random()) * (1 - .55 * (d - da) / (a - da)))
def st_primavera(): # a breath of warm air, and the petals
    n = N_(2.1); X = _aria(n, [(200, -30), (620, -5), (1500, 0), (3000, -7), (8000, -26)], [(0, 0), (.10, 1), (.45, .5), (1.2, .2), (2.1, 0)], 211) * .34; _fruscii(X, 46, .02, 1.55, 217, 900, 3600, .09, .22, (9, 16), .30); colpo('st_primavera', X, -17, .004, .5)
def st_notte(): # the dark opens without a noise, and the fireflies light up
    n = N_(2.3); X = _aria(n, [(130, -16), (260, -2), (480, 0), (900, -9), (2400, -30)], [(0, 0), (.25, 1), (.9, .6), (2.3, 0)], 221, .25, 6) * .42; r = rng(223)
    for _ in range(15): f = 1250 * 2 ** (1.05 * r.random()); b = modi([f, f * 2.01, f * 3.9], [.26, .12, .05], [1, .25, .08], .55); m = len(b); b = b * np.minimum(1, np.arange(m) / SR / .014); d = .08 + 1.5 * r.random() ** 1.3; _put(X, d, b / np.abs(b).max(), 1.6 * r.random() - .8, .17 * (.4 + .6 * r.random()))
    colpo('st_notte', X, -18, .006, .6)
def st_autunno(): # a whirl of wind that takes the dry leaves away
    n = N_(2.1); t = np.arange(n) / SR; X = _aria(n, [(160, -18), (340, -2), (720, 0), (1500, -8), (5000, -28)], [(0, 0), (.16, 1), (.6, .7), (1.3, .25), (2.1, 0)], 231, .5, 7) * .40; X += grani(n, 260, (.0012, .007), 700, 4600, 233, .9, 1.5, lambda q: float(np.interp(q, [0, .05, .25, .6, 1], [.3, 1, .7, .25, 0]))) * .55; _fruscii(X, 30, .02, 1.5, 237, 520, 2300, .07, .19, (14, 26), .36); colpo('st_autunno', X, -16, .004, .5)
def _ghiaccio(X, q, da, a, seme, g):
    r = rng(seme)
    for _ in range(q): f = 2300 * 2 ** (1.15 * r.random()); b = modi([f, f * 2.32, f * 4.25], [.17, .08, .03], [1, .4, .15], .42); d = da + (a - da) * r.random() ** 1.6; _put(X, d, b / np.abs(b).max(), 1.7 * r.random() - .85, g * (.3 + .7 * r.random()) * (1 - .6 * (d - da) / (a - da)))
def st_inverno(): # snow that gives way softly, cold air, and the smallest pieces of ice
    n = N_(2.2); t = np.arange(n) / SR; p = np.array([rumore(n, [(120, -6), (230, 0), (460, -2), (900, -10), (3000, -30)], 241 + c) for c in (0, 1)]) * np.minimum(1, t / .012) * np.exp(-t * 7.5) * .80; X = p + _aria(n, [(400, -26), (1400, -4), (2900, 0), (5200, -8), (11000, -26)], [(0, 0), (.14, 1), (.6, .45), (2.2, 0)], 243, .35, 5) * .16; _ghiaccio(X, 26, .03, 1.5, 247, .20); colpo('st_inverno', np.array([coda(X[c], .8, .3, .015, .14, 7 + c)[c] for c in (0, 1)]), -17, .003, .5)
def st_fruscio(): n = N_(1.0); X = grani(n, 190, (.0012, .008), 600, 3800, 251, .7, 1.5, lambda q: math.sin(math.pi * min(1, q * 1.15)) ** 1.4 if q < .87 else 0) * .5; _fruscii(X, 12, .05, .75, 253, 520, 2100, .07, .16, (14, 26), .32); colpo('st_fruscio', X, -20, .01, .25) # a few leaves that run along the pavement
def st_grillo(): # a single cricket, once: the game lets three of them answer each other
    n = N_(.34); x = np.zeros(n)
    for j in range(3): q = T_(.019); somma(x, (.006 + j * .031) * SR, np.sin(2 * PI * 4350 * q) * np.sin(PI * q / .019) ** .8 * (.7 + .15 * j))
    colpo('st_grillo', coda(x, .45, .2, .008, .12, 12), -24, .002, .12)
def st_gelo(): n = N_(1.0); X = np.zeros((2, n)); _ghiaccio(X, 5, .02, .5, 257, .30); colpo('st_gelo', np.array([coda(X[c], .7, .3, .012, .18, 9 + c)[c] for c in (0, 1)]), -22, .003, .3) # ice that settles on a branch
TUTTI = [piega_pietra, gravita, specchio_varco, aggancio, acqua_anello, lieve_su, lieve_giu, case_cric, viale, st_primavera, st_notte, st_autunno, st_inverno, st_fruscio, st_grillo, st_gelo]
if __name__ == '__main__': # only these: the files of the courses are packed again (piste.py; AUD_PROVE is the folder where tutti.py has kept all the others)
    for f in TUTTI: f()
    import piste; piste.scrivi()
