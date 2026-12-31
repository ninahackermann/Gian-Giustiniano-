# The battle of the eggs in the town of neon: an egg that pops, the golden one that lights up on top of the cake and the one who takes it, the new leader, who has been overtaken, the giant egg that closes, the horn of the end.
from base import *
lerp = lambda a, b, t: a + (b - a) * t
nota = lambda m: 440 * 2 ** ((m - 69) / 12)
def lama(m, sec, luce=(700, 5200, .10), dura=.25, voci=3, scorda=9): # an electric voice: harmonics under a filter that opens and closes
    n = N_(sec); t = np.arange(n) / SR; fc = luce[0] + luce[1] * np.exp(-t / luce[2]); x = np.zeros(n); r = rng(int(m))
    for k in range(voci):
        f = nota(m) * 2 ** ((k - (voci - 1) / 2) * scorda / 1200)
        for h in range(1, int(min(36, 13000 / f)) + 1): x += np.sin(2 * PI * f * h * t + r.random() * 6.28) / h / np.sqrt(1 + (f * h / fc) ** 5)
    return x / voci ** .5 * (1 - np.exp(-t / .004)) * np.exp(-t / dura)
def vetro(m, sec, forza=1.): # a drop of glass
    n = N_(sec); t = np.arange(n) / SR; f = nota(m); return (np.sin(2 * PI * f * t + 1.9 * forza * np.exp(-t / .09) * np.sin(2 * PI * f * 3.5 * t)) * np.exp(-t / .30) + .25 * np.sin(2 * PI * f * 2.76 * t) * np.exp(-t / .12)) * (1 - np.exp(-t / .001)) * forza
def scoppio(): # the shell that gives way all at once, like a balloon, and its pieces on the road
    n = N_(.62); t = np.arange(n) / SR; r = rng(3); w = r.normal(size=n); x = filtro(w, 'band', (380, 7600), 1) * np.exp(-t / .0065) * 1.7 + np.sin(2 * PI * (330 * t + 1.7 * (1 - np.exp(-t / .016)))) * np.exp(-t / .045) * 1.15 + np.sin(2 * PI * 742 * t) * np.exp(-t / .018) * .5
    for t0, a in ((.012, .8), (.024, .55), (.041, .45)): i = N_(t0); m = N_(.02); q = np.arange(m) / SR; x[i:i + m] += a * filtro(r.normal(size=m), 'band', (1700, 7000), 1) * np.exp(-q * 330) * 1.4
    for k in range(20): i = N_(.05 + .42 * r.random() ** 1.4); f = 1500 * 2 ** (1.7 * r.random()); g = modi([f, f * 1.83, f * 2.9], [.050, .035, .02], [1, .6, .35], .07, k, .6) * (.08 + .20 * r.random()) * (1 - i / n) ** .6; m = min(len(g), n - i); x[i:i + m] += g[:m]
    colpo('scoppio', coda(satura(x / np.abs(x).max(), 1.7), .5, .35, .010, .16), -13, .0004, .15)
def oro_su(): # up on the top something begins to shine
    n = N_(1.7); x = np.zeros((2, n))
    for k, (m, a) in enumerate(((74, .0), (77, .09), (81, .18), (86, .27), (89, .36), (93, .45))): g = vetro(m, .95, .55 + .09 * k); l, d = pan(-.6 + .24 * k); i = N_(a); q = min(len(g), n - i); x[0, i:i + q] += g[:q] * l; x[1, i:i + q] += g[:q] * d
    s = grani(n, 260, (.0008, .003), 5200, 12500, 6, .9, 1.4, lambda q: math.exp(-((q - .36) / .24) ** 2)); y = coda(x.mean(0), 1.6, .8, .02, .55); L = max(y.shape[-1], n); z = np.zeros((2, L)); z[:, :y.shape[-1]] += y * .8; z[:, :n] += x * .6 + s / np.abs(s).max() * .10; colpo('oro_su', z, -18, .001, .5)
def oro_preso(): # and somebody has it
    n = N_(1.35); x = np.zeros(n)
    for m, a, g in ((77, 0, .8), (81, .055, .85), (84, .11, .9), (89, .165, 1), (93, .24, .8), (96, .30, .6)): v = vetro(m, .9, g); i = N_(a); q = min(len(v), n - i); x[i:i + q] += v[:q]
    for m in (65, 69, 72): v = lama(m, .9, (600, 3800, .16), .26); x[N_(.16):N_(.16) + len(v)] += v[:n - N_(.16)] * .24
    colpo('oro_preso', coda(x, 1.2, .8, .014, .30), -15, .001, .4)
def in_testa(): # two notes of electric brass, the second one held
    n = N_(1.0); x = np.zeros(n)
    for ms, a, d, g in (((60, 65), 0, .07, .8), ((65, 69, 72, 77), .13, .24, 1)):
        for m in ms: v = lama(m, .8, (900, 4200, .13), d); i = N_(a); q = min(len(v), n - i); x[i:i + q] += v[:q] * g / len(ms) ** .5
    colpo('in_testa', coda(satura(x / np.abs(x).max(), 1.3), .8, .7, .012, .22), -16, .001, .3)
def superato(): # somebody has gone by: two notes that sit down
    n = N_(.8); x = np.zeros(n)
    for m, a, d in ((69, 0, .10), (64, .13, .20)): v = lama(m, .6, (500, 1800, .10), d); i = N_(a); q = min(len(v), n - i); x[i:i + q] += v[:q]
    colpo('superato', coda(x / np.abs(x).max(), .7, .4, .012, .20), -20, .001, .25)
def uovone(): # the giant egg that closes all round, rubber and shell, and swings
    n = N_(.75); t = np.arange(n) / SR; f = 235 * (1 + .55 * (1 - np.exp(-t / .07))) * (1 + .13 * np.exp(-t * 4.2) * np.sin(2 * PI * 9.5 * t)); p = fase(f); a = np.exp(-t * 5.2) * np.minimum(1, t * 200) * (1 + .4 * np.sin(2 * PI * 9.5 * t - 1) * np.exp(-t * 3)); x = (np.sin(p) + .42 * np.sin(2 * p + .6) + .20 * np.sin(3 * p + 1.1)) * a
    m = N_(.05); x[:m] += filtro(rng(4).normal(size=m), 'band', (500, 3200), 1) * np.exp(-np.arange(m) / SR * 95) * .8; colpo('uovone', coda(satura(x, 1.4), .45, .5, .008, .18), -15, .001, .2)
def sirena(): # the horn of the end: a big chord that slides down a little and leaves the town ringing
    n = N_(1.5); t = np.arange(n) / SR; x = np.zeros(n); r = rng(8)
    for m, g in ((50, .8), (57, .8), (62, 1), (65, .7), (69, .6)):
        for k in (-1, 0, 1):
            f = nota(m) * 2 ** (k * 11 / 1200) * (1 - .018 * np.clip((t - .85) / .5, 0, 1)); p = fase(f); fc = 900 + 3600 * np.exp(-((t - .10) / .55) ** 2)
            for h in range(1, int(min(30, 9000 / nota(m))) + 1): x += g * np.sin(p * h + r.random() * 6.28) / h / np.sqrt(1 + (nota(m) * h / fc) ** 5)
    x *= inv(t, [(0, 0), (.012, 1), (.35, .85), (.90, .75), (1.32, 0)]); colpo('sirena', coda(satura(x / np.abs(x).max(), 1.8), 1.8, .6, .02, .34), -14, .003, .6)
TUTTI = [scoppio, oro_su, oro_preso, in_testa, superato, uovone, sirena]; NOMI = 'scoppio oro_su oro_preso in_testa superato uovone sirena' # (the first of the collection begins with a sharp edge: the game finds the start of the file by it)
if __name__ == '__main__': # only these, added to the list that is already there
    import ast, base
    for f in TUTTI: f()
    raccolta('colpi_arena', NOMI.split(), 96); x = np.abs(base.COLPI[NOMI.split()[0]]).max(0); ELENCO['colpi_arena'] = dict(p=round(.1 + int(np.argmax(x > .05)) / SR, 5)); p = base.OUT + 'elenco.js'; s = open(p).read(); i = s.index('{', s.index('ELENCO =')); E = ast.literal_eval(s[i:s.rindex('}') + 1]); E.update(ELENCO); open(p, 'w').write(s[:i] + str(E).replace(' ', '') + s[s.rindex('}') + 1:])
