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
def molla_pala(): # the shovel of the baker lets go: the wood creaks tighter and tighter, a knock, the spring sings and something flies away
    sec = 1.25; n = N_(sec); t = np.arange(n) / SR; r = rng(41); x = np.zeros(n); put = lambda a, g: x.__setitem__(slice(N_(a), N_(a) + min(len(g), n - N_(a))), x[N_(a):N_(a) + min(len(g), n - N_(a))] + g[:n - N_(a)])
    for k, (a, f) in enumerate(((0, 430), (.052, 480), (.098, 545), (.138, 620), (.172, 710))): put(a, modi([f, f * 2.27, f * 3.61], [.06, .035, .02], [1, .55, .3], .08, k + 2, .5) * (.16 + .05 * k))
    put(.205, modi([262, 548, 905, 1530, 2380], [.20, .15, .10, .06, .04], [1, .85, .6, .35, .2], .35, 7, 1.1) * .62)
    m = n - N_(.215); q = np.arange(m) / SR; o = np.sin(2 * PI * 11.5 * q) * np.exp(-3.4 * q); f = 236 * (1 + .42 * np.exp(-11 * q)) * (1 + .26 * o) * (1 + .10 * q); fa = fase(f); c = 1150 * (1 + .6 * o) + 300 * np.exp(-6 * q); b = np.zeros(m)
    for h in range(1, 16): g = f * h; b += np.sin(fa * h + h) * (.14 + np.exp(-((g - c) / 380) ** 2) + .4 * np.exp(-((g - 2.4 * c) / 620) ** 2)) * h ** -.35
    put(.215, b / np.abs(b).max() * np.exp(-q * 4.6) * np.minimum(1, q / .003) * .9)
    w = scivola(r.normal(size=m), np.geomspace(520, 2900, m), 1.8); put(.215, w / np.abs(w).max() * np.minimum(1, q / .12) * np.exp(-np.maximum(0, q - .12) * 5.5) * .42)
    colpo('molla_pala', coda(satura(x / np.abs(x).max(), 1.5), .5, .35, .008, .16), -13, .001, .2)
def tonfo_panna(): # somebody heavy sits down in a tub of whipped cream: «flumf», a wet sigh, and three lumps that come down again
    sec = 1.55; n = N_(sec); t = np.arange(n) / SR; r = rng(43); x = np.zeros(n); f = 250 * np.exp(-t * 5.2) + 165; x += (np.sin(fase(f)) + .45 * np.sin(2 * fase(f) + .6)) * np.exp(-t * 9) * np.minimum(1, t / .004) * .85
    w = filtro(r.normal(size=n), 'band', (320, 1900), 1); x += w / np.abs(w).max() * np.minimum(1, t / .012) * np.exp(-t * 8) * 1.5
    a = inv(t, [(0, 0), (.10, 0), (.16, 1), (.30, .55), (.52, 0), (sec, 0)]); g = scivola(r.normal(size=n), np.interp(t, [0, .12, .26, .42, .55, sec], [420, 420, 1180, 620, 360, 360]), 5.0); x += g / np.abs(g).max() * a * (1 + .5 * np.sin(2 * PI * 31 * t)) * .95
    for k, (d, f0, l) in enumerate(((.62, 620, .36), (.83, 760, .28), (1.02, 520, .22))): m = N_(.16); q = np.arange(m) / SR; i = N_(d); b = np.sin(fase(f0 * (1 + .85 * (1 - np.exp(-q * 26))) * .62)) * np.exp(-q * 30) + filtro(r.normal(size=m), 'band', (500, 2600), 1) * np.exp(-q * 60) * .7; x[i:i + m] += b * l
    colpo('tonfo_panna', coda(satura(x / np.abs(x).max(), 1.7), .45, .6, .008, .14), -13, .001, .2)
def colata_ciocco(): # a fall of melted chocolate, as tall as a palace: no hiss, a thick curtain that folds and turns over, big round bubbles at its foot
    n = N_(8); R = [rumore(n, [(70, -12), (160, -2), (300, 0), (620, -3), (1100, -11), (2100, -23), (4200, -36), (9000, -52)], 51 + c) * np.clip(1 + .26 * lento(n, 3.4, 53 + c) + .20 * lento(n, 11, 57 + c), .3, 2) for c in (0, 1)]
    X = np.array([satura(w * .55, 1.3) for w in R]) * .62 + bolle(n, 44, .0070, .020, 61, 1.1, .18, 1.3, .9) * .42 + bolle(n, 95, .0032, .0075, 63, 1.2, .12, 1.4, .9) * .20
    F = rumore(n, [(150, -18), (330, 0), (760, -2), (1500, -16), (4000, -40)], 65); X += np.array([F * np.clip(lento(n, 2.2, 67 + c) - .5, 0, 2) ** 1.5 for c in (0, 1)]) * .34; giro('colata_ciocco', X, -19, 56)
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
def casa(): # inside the witch's house: the shelf that sinks into the floor, one jar that is touched, the slide of icing, the handful of sweets that jumps out of the chest
    def metti(x, sec, g): i = N_(sec); m = min(len(g), len(x) - i); x[i:i + m] += g[:m]
    n = N_(1.15); t = np.arange(n) / SR; r = rng(61); a = inv(t, [(0, 0), (.05, 1), (.5, .9), (.74, .75), (.81, 0)]); x = satura(rumore(n, [(80, -16), (190, -3), (340, 0), (640, -4), (1400, -17), (4500, -40)], 62) * (.18 + .8 * np.clip(np.abs(lento(n, 13, 63)), 0, 2) ** 1.7) * a, 1.4) * .34
    g = grani(n, 150, (.004, .016), 260, 1200, 64, 0, 1.3, lambda q: a[min(n - 1, int(q * n))]).sum(0); x += g / np.abs(g).max() * .45
    for _ in range(22): f = 2100 * 2 ** (.9 * r.random()); metti(x, .04 + .84 * r.random(), modi([f, f * 2.62, f * 4.7], [.16, .09, .05], [1, .4, .2], .22) * (.08 + .16 * r.random())) # the glasses tremble against each other
    b = modi([148, 233, 338, 476, 702], [.26, .24, .20, .14, .10], [1, .95, .8, .55, .3], .34, 5, 1.6); metti(x, .80, b / np.abs(b).max() * 1.7); colpo('scaffale', coda(x, .45, .45, .008, .18), -16, .004, .15)
    g = modi([1318.5, 2790, 3560, 5900], [.34, .21, .13, .06], [1, .42, .20, .14], .4, 7, .35) + modi([465, 730], [.06, .04], [.5, .3], .4); colpo('barattoli', coda(g, .3, .3, .005, .14), -19, .0005, .12)
    n = N_(1.05); t = np.arange(n) / SR; w = scivola(r.normal(size=n), np.interp(t, [0, .35, .95], [430, 980, 2100]), 1.0); e = inv(t, [(0, 0), (.08, .75), (.5, 1), (.8, .55), (1.05, 0)]); B = bolle(n, 90, .0022, .0075, 65, 1.2, .3, 1.3, .7, lambda k: 1 - k); c = rumore(n, [(140, -8), (300, 0), (720, -5), (1800, -22), (6000, -44)], 66) * (1 + .3 * lento(n, 7, 67))
    colpo('scivolo', due((w / w.std() * .8 + c * .55) * e) + B / B.std() * .16 * e, -17, .02, .2)
    n = N_(.8); x = np.zeros(n)
    for k in range(30): # pearls of sugar, and one in three a coin of chocolate in its gold paper
        s = .015 + .52 * r.random() ** 1.35; f = (3300 if k % 3 else 1120) * 2 ** (.7 * r.random()); metti(x, s, modi([f, f * 1.93, f * 3.1], [.055, .035, .02], [1, .5, .2], .08, k, .5) * (.18 + .42 * r.random()) if k % 3 else modi([f, f * 2.27, f * 3.7], [.07, .045, .03], [1, .6, .35], .1, k, .9) * (.5 + .4 * r.random()))
    g = grani(n, 420, (.0008, .0035), 4200, 11000, 68, 0, 1.4, lambda q: max(0, 1 - 1.25 * q)).sum(0); colpo('monete', coda(x + g / np.abs(g).max() * .22, .35, .3, .006, .16), -16, .0005, .15)
def soffice(): # through the hole of a doughnut, or a curtain of cream: a soft breath, and the sugar that falls
    n = N_(1.05); t = np.arange(n) / SR; w = scivola(rng(71).normal(size=n), np.interp(t, [0, .2, .5, 1], [330, 1200, 640, 300]), .9); g = np.sin(fase(np.interp(t, [0, .2, .5], [215, 340, 225]))) * inv(t, [(0, 0), (.17, .7), (.42, 0)])
    Z = grani(n, 520, (.0008, .003), 3800, 11000, 72, .8, 1.3, lambda q: math.exp(-((q - .36) / .2) ** 2)); colpo('soffice', due(satura(w / w.std() * .42 * inv(t, [(0, 0), (.14, .7), (.24, 1), (.5, .4), (1.05, 0)]) + g * .55, 1.2)) + Z / np.abs(Z).max() * .30, -14, .01, .3)
def civetta(): # the little owl of the wood of sugar canes
    x = np.zeros(N_(1.25))
    for d, s, f, k in ((0, .15, 640, .75), (.24, .11, 610, .5), (.39, .11, 625, .6), (.56, .40, 655, 1)): somma(x, d * SR, np.sin(fase(np.interp(T_(s), [0, s * .3, s], [f * .92, f * 1.05, f * .88]))) * np.sin(PI * T_(s) / s) ** .7 * k)
    colpo('civetta', coda(x + .14 * np.sign(x) * np.abs(x) ** 2, 1.0, .55, .04, .30), -19, .01, .35)
TUTTI = [biscotto, cioccolato, passetti, rotola, gelatina, caramello, sportello, strega, zucchero, omini, crac, casa, soffice, civetta, molla_pala, tonfo_panna, colata_ciocco] + bimbi.TUTTI; NOMI = 'caramello gelatina sportello strega zucchero omino1 omino2 omino3 crac passetti scaffale barattoli scivolo monete soffice civetta molla_pala tonfo_panna ' + bimbi.NOMI # (the first of the collection begins with a sharp edge: the game finds the start of the file by it)
if __name__ == '__main__': # only these: the files of the courses are packed again (piste.py; AUD_PROVE is the folder where tutti.py has kept all the others)
    for f in TUTTI: f()
    import piste; piste.scrivi()
