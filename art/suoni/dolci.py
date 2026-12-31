# The country of sweets: biscuit under the wheels, the river of chocolate, the jelly that throws the karts up, the witch who laughs, and the gingerbread men who run away.
from base import *
from animali import voce, stanza
import bimbi # Hansel and Gretel: their voices and their little noises live in the same file
lerp = lambda a, b, t: a + (b - a) * t
def biscotto(): # dry crust that breaks under the wheels: snaps in crowds, bigger pieces now and then, crumbs that rub
    n = N_(5); L = np.clip(.62 + .42 * lento(n, 9, 5), .08, 1.6); q = lambda k: min(1, L[int(k * n) % n] * .75)
    X = grani(n, 300, (.0012, .006), 1500, 6800, 21, .6, 1.5, q) * 1.2 + grani(n, 58, (.005, .018), 520, 1700, 23, .5, 1.6, q) * 1.5 + np.array([rumore(n, [(300, -30), (1200, -8), (3800, 0), (8000, -10), (14000, -26)], 31 + c) * L for c in (0, 1)]) * .10
    giro('biscotto', X, -21, 56)
def cioccolato(): # a thick river: slow round bubbles, the heavy ribbon that folds over itself, hardly any hiss
    n = N_(9); X = bolle(n, 26, .0075, .024, 4, 1.0, .16, 1.2, .8) * .55 + bolle(n, 60, .0036, .008, 8, 1.2, .12, 1.4, .8) * .20
    X += np.array([satura(rumore(n, [(60, -10), (150, 0), (420, -3), (900, -13), (2600, -30), (7000, -44)], 11 + c) * np.clip(1 + .34 * lento(n, 2.6, 13 + c), .25, 2), 1.2) for c in (0, 1)]) * .42; giro('cioccolato', X, -21, 56)
def gelatina(): # it is hit, it sinks, it throws back: a wobbling low note with a wet mouth
    sec = .95; n = N_(sec); t = np.arange(n) / SR; f = 215 * (1 + .30 * np.exp(-t * 3.4) * np.sin(2 * PI * 8.6 * t - 1.2)) * (1 + .16 * t); a = (1 + .55 * np.sin(2 * PI * 8.6 * t - 2.4) * np.exp(-t * 1.4)) * np.exp(-t * 3.6) * np.minimum(1, t * 160)
    x = voce(f, sec, [(430, 170, 1), (980, 230, .55), (2100, 500, .14)], 16, 1.0, 0, a, 0, 3); x /= np.abs(x).max(); m = N_(.09); w = rng(5).normal(size=m); x[:m] += scivola(w, np.geomspace(1900, 420, m), 1.6) * np.exp(-np.arange(m) / SR * 38) * .55; colpo('gelatina', coda(satura(x, 1.6), .3, .5, .006, .16), -14, .001, .25)
def caramello(): # a sheet of caramel that snaps: one dry crack, then glassy splinters that fall
    n = N_(.8); x = np.zeros(n); r = rng(7)
    for t0, a in ((0, 1), (.006, .6), (.019, .45), (.041, .22)): i = N_(t0); m = N_(.03); q = np.arange(m) / SR; x[i:i + m] += a * filtro(r.normal(size=m), 'band', (1400, 8200), 1) * np.exp(-q * 420) * 2.2
    for k in range(17): i = N_(.03 + .55 * r.random() ** 1.6); f = 2300 * 2 ** (1.5 * r.random()); g = modi([f, f * 2.31, f * 3.9], [.13, .08, .05], [1, .5, .25], .16) * (.10 + .20 * r.random()) * (1 - i / n) ** .7; m = min(len(g), n - i); x[i:i + m] += g[:m]
    colpo('caramello', coda(x, .5, .25, .008, .22), -15, .0005, .2)
def sportello(): # the iron door of the oven: a hinge that complains, then the blow, and the room of bricks behind it
    n = N_(1.25); t = np.arange(n) / SR; x = np.zeros(n); f = np.interp(t, [0, .18, .34, .46], [610, 880, 720, 1010]) * (1 + .012 * lento(n, 50, 3, 12)); g = voce(f, 1.25, [(900, 260, 1), (2300, 420, .7), (4100, 800, .3)], 14, .7, 1.6, inv(t, [(0, 0), (.05, .8), (.20, .35), (.33, .9), (.45, 0)]), 0, 4); x += g / np.abs(g).max() * .32
    i = N_(.47); b = modi([176, 291, 437, 688, 1040, 1630, 2410], [.55, .50, .42, .30, .22, .14, .10], [1, .95, .8, .55, .4, .25, .16], .75, 5, 1.3); m = min(len(b), n - i); x[i:i + m] += b[:m] / np.abs(b).max(); j = N_(.60); x[j:j + m - N_(.13)] += b[:m - N_(.13)] / np.abs(b).max() * .28; colpo('sportello', coda(satura(x, 1.5), .9, .6, .014, .26), -14, .003, .3)
def strega(): # an old lady who finds everything very funny: "ih-ih-ih-ih-ihiii"
    note = [(.00, .115, 610, .9), (.135, .105, 640, 1), (.260, .100, 620, .95), (.378, .098, 585, .92), (.494, .096, 545, .88), (.608, .096, 500, .82), (.725, .43, 470, 1)]; n = N_(1.3); x = np.zeros(n)
    for k, (a, l, f0, g) in enumerate(note):
        m = N_(l); t = np.arange(m) / m; u = k == len(note) - 1; f = f0 * (np.interp(t, [0, .25, .75, 1], [.92, 1.45, 1.62, 1.2]) * (1 + .03 * np.sin(2 * PI * 7 * t * l)) if u else np.interp(t, [0, .3, 1], [.94, 1.10, .84])); F = [(430, 120, 1), (2250, 330, .85), (3150, 420, .55), (4300, 700, .2)]
        y = voce(f, l, F, 18, .62, 1.5, inv(t, [(0, 0), (.08, 1), (.6, .75), (1, 0)]), .10, 40 + k); x[N_(a):N_(a) + m] += y / (np.abs(y).max() + 1e-9) * g
    colpo('strega', stanza(satura(x, 1.4), 1.0, .30), -14, .002, .3)
def zucchero(): # sugar that rains on paper, and a few crystals that ring
    n = N_(1.5); X = grani(n, 900, (.0008, .0035), 3600, 11500, 6, .8, 1.3, lambda q: math.exp(-((q - .30) / .24) ** 2)) + grani(n, 120, (.002, .007), 1700, 4200, 8, .7, 1.4, lambda q: math.exp(-((q - .34) / .22) ** 2)) * .6; r = rng(9)
    for _ in range(10): i = N_(.10 + .9 * r.random()); f = 3100 * 2 ** r.random(); g = modi([f, f * 2.7], [.22, .1], [1, .4], .24) * .05 * (.5 + r.random()); l, d = pan(r.random() * 1.4 - .7); somma(X[0], i, g * l); somma(X[1], i, g * d)
    colpo('zucchero', X, -19, .01, .4)
def passetti(): # dozens of little biscuit feet that run on a biscuit road
    n = N_(3); X = np.zeros((2, n)); r = rng(12)
    for k in range(5): # five who run, each with his own pace; at the end of the loop everybody has made a whole number of steps
        N = 24 + 2 * k; p = (k - 2) * .34
        for i in range(N): f = (820 + 90 * k) * (1.12 if i % 2 else 1) * (1 + .05 * r.normal()); g = modi([f, f * 2.08, f * 3.3], [.045, .03, .02], [1, .55, .3], .06, None, .5) * (.65 + .35 * r.random()); l, d = pan(p + .1 * r.normal()); j = ((i + .12 * r.normal()) / N + k * .013) * n; somma(X[0], j, g * l); somma(X[1], j, g * d)
    giro_dentro('passetti', X + grani(n, 90, (.001, .004), 2400, 6500, 3, .7, 1.6) * .25, -22)
def omini(): # the gingerbread men: small, high, very pleased with themselves; and one who is surprised
    def r_(nome, note, db, seme):
        n = N_(max(a + l for a, l, *_ in note) + .05); x = np.zeros(n)
        for k, (a, l, f0, f1, f2, ap, g) in enumerate(note): m = N_(l); t = np.arange(m) / m; F = [(lerp(480, 980, ap), 220, 1), (lerp(2300, 1750, ap), 380, .7), (3500, 600, .4)]; y = voce(np.interp(t, [0, .3, 1], [f0, f1, f2]), l, F, 12, .75, .25, inv(t, [(0, 0), (.12, 1), (.6, .8), (1, 0)]), .06, seme + k); x[N_(a):N_(a) + m] += y / (np.abs(y).max() + 1e-9) * g
        colpo(nome, stanza(x, .4, .14), db, .002, .1)
    r_('omino1', [(0, .075, 880, 1080, 930, .1, .8), (.095, .075, 930, 1150, 980, .1, .9), (.19, .075, 980, 1220, 1030, .15, 1), (.285, .16, 1040, 1480, 1200, .5, 1)], -17, 11) # "ih-ih-ih-ii!"
    r_('omino2', [(0, .09, 1020, 1300, 1120, .7, .9), (.12, .19, 1080, 1560, 980, .9, 1)], -17, 31) # "ha-aah!"
    r_('omino3', [(0, .30, 900, 1750, 1500, .8, 1)], -16, 51) # "uuh!"
def crac(): # a biscuit that breaks in two, and its crumbs
    n = N_(.5); x = np.zeros(n); r = rng(15)
    for t0, a in ((0, 1), (.011, .7), (.026, .55), (.052, .3), (.085, .2)): i = N_(t0); m = N_(.045); q = np.arange(m) / SR; w = r.normal(size=m); x[i:i + m] += a * (filtro(w, 'band', (700, 2600), 1) * np.exp(-q * 190) * 1.6 + filtro(w, 'band', (2600, 7500), 1) * np.exp(-q * 380) * 1.1)
    g = grani(n, 240, (.0012, .006), 1500, 6500, 5, .5, 1.6, lambda q: max(0, 1 - q * 1.5)).mean(0); colpo('crac', coda(satura(x / np.abs(x).max(), 1.5) + g / np.abs(g).max() * .35, .35, .4, .006, .18), -14, .0005, .12)
def rotola(): # a doughnut as big as a house that rolls: soft and heavy, with the sugar that crackles underneath
    n = N_(3); t = np.arange(n) / SR; a = 1 + .75 * np.sin(2 * PI * 5 * t) + .25 * np.sin(2 * PI * 10 * t + 1); X = np.array([satura(rumore(n, [(70, -12), (150, -2), (300, 0), (620, -5), (1300, -20), (4000, -40)], 11 + c) * a, 1.5) for c in (0, 1)]) * .5; giro('rotola', X + grani(n, 150, (.001, .005), 1800, 5600, 21, .8, 1.6, lambda q: .35 + .65 * (math.sin(2 * PI * 15 * q) > 0)) * .5, -20, 48)
TUTTI = [biscotto, cioccolato, passetti, rotola, gelatina, caramello, sportello, strega, zucchero, omini, crac] + bimbi.TUTTI; NOMI = 'caramello gelatina sportello strega zucchero omino1 omino2 omino3 crac passetti ' + bimbi.NOMI # (the first of the collection begins with a sharp edge: the game finds the start of the file by it)
if __name__ == '__main__': # only these, added to the list that is already there
    import ast, base
    for f in TUTTI: f()
    raccolta('colpi_dolci', NOMI.split(), 80); x = np.abs(base.COLPI[NOMI.split()[0]]).max(0); ELENCO['colpi_dolci'] = dict(p=round(.1 + int(np.argmax(x > .05)) / SR, 5)); p = base.OUT + 'elenco.js'; s = open(p).read(); i = s.index('{', s.index('ELENCO =')); E = ast.literal_eval(s[i:s.rindex('}') + 1]); E.update(ELENCO); open(p, 'w').write(s[:i] + str(E).replace(' ', '') + s[s.rindex('}') + 1:])
