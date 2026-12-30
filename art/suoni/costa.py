# The small acrobats of the coast: the "high five", their voices, the liana that takes the weight of a kart, the leaves one flies through.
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
TUTTI = [cinque, scimmie, liana, fruscio]; NOMI = 'cinque scimmia1 scimmia2 scimmia3 liana fruscio'
if __name__ == '__main__': # only these, added to the list that is already there
    import ast, base
    for f in TUTTI: f()
    raccolta('colpi_costa', NOMI.split(), 96); x = np.abs(base.COLPI[NOMI.split()[0]]).max(0); ELENCO['colpi_costa'] = dict(p=round(.1 + int(np.argmax(x > .05)) / SR, 5)); p = base.OUT + 'elenco.js'; s = open(p).read(); i = s.index('{', s.index('ELENCO =')); E = ast.literal_eval(s[i:s.rindex('}') + 1]); E.update(ELENCO); open(p, 'w').write(s[:i] + str(E).replace(' ', '') + s[s.rindex('}') + 1:])
