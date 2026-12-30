# The drum kit of the giant on the Jazz course: skins under tension (the tones of a round membrane, which start a little higher and come down), wires against the skin, bronze that rings in a thousand
# small voices. Computed here from nothing, like all the others.
from base import *
MEMB = [1, 1.594, 2.136, 2.296, 2.653, 2.918, 3.156, 3.501, 3.6, 4.06] # the tones of a drum skin
def pelle(f, sec, dur, salita=.34, colpo_=1., seme=0, giu=.030): # f: its note; dur: how long it sings; salita: how much higher the first instant is
    t = T_(sec); r = rng(seme); x = np.zeros(len(t)); g = 1 + salita * np.exp(-t / giu)
    for k, m in enumerate(MEMB): x += (1, .62, .46, .30, .24, .20, .15, .11, .09, .07)[k] * np.sin(fase(f * m * g) + r.random() * .5) * np.exp(-6.91 * t / (dur / (1 + .55 * k)))
    legno_ = filtro(r.normal(size=len(t)), 'band', (900, 4200), 1) * np.exp(-t / .0045) * 1.5 + filtro(r.normal(size=len(t)), 'band', (260, 900), 1) * np.exp(-t / .020) * .9 # the tip of the stick, and the slap
    m = 30; x[:m] *= np.linspace(0, 1, m); return x + legno_ * colpo_
def tom():
    for nome, f, sec, dur, sat in (('tom_a', 196, .85, .62, 1.7), ('tom_b', 147, 1.0, .80, 2.0), ('tom_c', 104, 1.3, 1.10, 2.6)):
        x = satura(pelle(f, sec, dur, seme=int(f)) * .62, sat); colpo(nome, coda(x, .75, .55, .012, .16, int(f)), -13, .0004, .25)
def fili(n, k, r): t = np.arange(n) / SR; return filtro(r.normal(size=n), 'band', (1700, 9000), 1) * (np.exp(-t / k) + .25 * np.exp(-t / (k * 2.6))) # the wires under the snare drum
def rullo_(forza, seme, k=.060): r = rng(seme); n = N_(.42); t = np.arange(n) / SR; return pelle(205, .42, .22, .22, 1.1 * forza, seme, .012) * .55 + fili(n, k, r) * 1.15 * np.minimum(1, t / .0012) * (.7 + .3 * forza)
def rullante():
    for i, (f, k) in enumerate(((1., .070), (.6, .050))): colpo(f'rullante{i + 1}', coda(satura(rullo_(f, 40 + i, k) * .6, 1.4), .55, .35, .008, .15, 21 + i), (-13, -17)[i], .0003, .15)
def rullata(): # a roll that grows: it says that something is about to happen
    n = N_(1.55); x = np.zeros(n); r = rng(77); t = 0.
    while t < 1.42: k = t / 1.42; g = rullo_(.5, int(r.integers(1e6)), .034)[:N_(.16)] * (.10 + .90 * k ** 1.7) * (.85 + .3 * r.random()); i = N_(t); m = min(len(g), n - i); x[i:i + m] += g[:m]; t += .044 - .010 * k + .004 * r.random()
    colpo('rullata', coda(satura(x * .55, 1.3), .6, .4, .01, .16), -17, .004, .12)
def cassa(): # the great bass drum: one goes through it
    n = N_(1.7); t = np.arange(n) / SR; r = rng(5); g = 1 + 1.5 * np.exp(-t / .022); x = np.sin(fase(62 * g)) * np.exp(-t / .34) + .55 * np.sin(fase(98 * g) + .4) * np.exp(-t / .22) + .42 * np.sin(fase(157 * g) + 1.) * np.exp(-t / .13) + .25 * np.sin(fase(246 * g)) * np.exp(-t / .07)
    x = satura(x * 1.1, 2.9) * .8 + filtro(r.normal(size=n), 'band', (180, 900), 1) * np.exp(-t / .028) * 1.0 + filtro(r.normal(size=n), 'band', (1400, 3800), 1) * np.exp(-t / .006) * .8; colpo('cassa_grande', coda(x, 1.5, .7, .02, .22), -12, .0005, .45)
def bronzo(sec, dur, seme, scuro=1.): # a cymbal: hundreds of tones that are not in tune with each other; the high ones come a moment later and go first
    n = N_(sec); t = np.arange(n) / SR; r = rng(seme); x = np.zeros(n)
    for _ in range(260): f = 340 * (13500 / 340) ** (r.random() ** .72); d = dur * (900 / max(900, f)) ** .42 * (.55 + .9 * r.random()); a = (1 if f > 900 else .55) * (.4 + r.random()) * (2600 / max(2600, f)) ** (.25 * scuro); x += a * np.sin(2 * PI * f * t + 6.28 * r.random()) * np.exp(-6.91 * t / d) * np.minimum(1, t / (.002 + .010 * r.random()))
    x = norma(x[:N_(.4)])[0] * 0 + x / (np.abs(x).max() + 1e-9); w = filtro(r.normal(size=n), 'band', (2600, 12500), 1) * (np.exp(-t / .09) * .9 + np.exp(-t / (dur * .22)) * .35) * np.minimum(1, t / .003)
    return x + w * .30
def piatto(): colpo('piatto_grande', coda(bronzo(3.2, 3.4, 11), 1.2, .25, .014, .18), -15, .0006, .9)
def badumtss(): # two strokes and the cymbal: the way a drummer says goodbye
    x = np.zeros(N_(2.6)); a = rullo_(.9, 61, .055) * .75; b = satura(pelle(120, 1.0, .8, seme=8) * .62, 2.3) * .95; c = bronzo(2.1, 2.0, 23) * 1.0; k = satura(pelle(66, .7, .5, 1.2, .5, 9, .02), 2.4) * .55
    for i, g in ((0, a), (.165, b), (.43, c), (.43, k)): q = N_(i); m = min(len(g), len(x) - q); x[q:q + m] += g[:m]
    colpo('badumtss', coda(x, .9, .35, .012, .16), -14, .0004, .6)
def bacchette(): colpo('bacchette', coda(modi([1480, 2230, 3350, 4700, 6100], [.045, .035, .022, .014, .010], [1, .8, .5, .3, .2], .12, 2, .5), .5, .3, .01, .14), -17, .0002, .05) # the sticks against each other: one, two, three, four
TUTTI = [tom, rullante, rullata, cassa, piatto, badumtss, bacchette]
NOMI = 'tom_a tom_b tom_c rullante1 rullante2 rullata cassa_grande piatto_grande badumtss bacchette'
if __name__ == '__main__': # alone: adds this collection to the list without computing the others again
    import base, re, json
    for f in TUTTI: f()
    raccolta('colpi_batteria', NOMI.split(), 96); x = np.abs(base.COLPI['tom_a']).max(0); ELENCO['colpi_batteria'] = dict(p=round(.1 + int(np.argmax(x > .05)) / SR, 5)); assert set(NOMI.split()) == set(base.COLPI)
    p = base.OUT + 'elenco.js'; s = open(p, encoding='utf-8').read(); i = s.index('ELENCO = ') + 9; j = s.rindex('}') + 1; D = json.loads(s[i:j].replace("'", '"')); D.update(ELENCO); open(p, 'w', encoding='utf-8').write(s[:i] + json.dumps(D, separators=(',', ':')).replace('"', "'") + s[j:]); print(len(D), 'suoni nell\'elenco')
