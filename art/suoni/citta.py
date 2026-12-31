# The nest of the city: the whistle with the pea of the pigeon that directs the traffic (a long one and a short one) and its cooing. And the fireworks over the houses.
from base import *
from animali import stanza
def soffiata(nome, sec, db, seme): # two notes near each other that beat, the pea that chops them, the breath
    t = T_(sec); n = len(t); r = rng(seme); giri = 36 + 5 * np.sin(2 * PI * 1.7 * t + seme); pallina = fase(giri); su = 1 - .16 * np.exp(-t * 60); f = 2480 * su * (1 + .016 * np.sin(pallina) + .003 * np.sin(2 * PI * 7 * t))
    taglio = .30 + .70 * np.clip(.5 + .75 * np.sin(pallina + .6), 0, 1); x = (np.sin(fase(f)) + .55 * np.sin(fase(f * 1.118) + 1) + .16 * np.sin(fase(f * 2.01))) * taglio; y = filtro(r.normal(size=n), 'band', (1900, 6200), 2); x = satura(x * .55, 1.3) + .10 * y / y.std() * (.5 + .5 * taglio)
    colpo(nome, coda(x * inv(t, [(0, 0), (.012, 1), (sec * .55, .92), (sec * .86, .80), (sec, 0)]), .55, .45, .018, .16), db, .001, .2)
def fischietto(): soffiata('fischietto', .62, -21, 3)
def frulla(): soffiata('frulla', .19, -21, 8)
def tuba(): # "cu-cu, curruuu": closed beak, almost only the first note, and a roll in the throat
    n = N_(1.62); x = np.zeros(n); r = rng(5)
    for a, l, f0, f1, f2, ro, g in ((0, .24, 330, 420, 390, 0, .8), (.30, .20, 350, 440, 410, 0, .75), (.60, .86, 340, 475, 385, 1, 1)):
        m = N_(l); t = np.arange(m) / m; f = np.interp(t, [0, .22, .7, 1], [f0, f1, (f1 + f2) / 2, f2]) * (1 + .012 * np.sin(2 * PI * 6 * t * l)); p = fase(f); gola = 1 - ro * .62 * np.clip(.5 + .8 * np.sin(2 * PI * 25 * t * l), 0, 1); s = np.sin(p) + .26 * np.sin(2 * p + .7) + .12 * np.sin(3 * p + 1.3) + .05 * np.sin(4 * p); q = filtro(r.normal(size=m), 'band', (350, 1300), 2); x[N_(a):N_(a) + m] += (s + .10 * q / q.std()) * gola * inv(t, [(0, 0), (.14, .9), (.45, 1), (1, 0)]) * g
    colpo('tuba', stanza(satura(x * .7, 1.2), .6, .16), -17, .003, .2)
def fuoco_su(): # a rocket that climbs, far away: a thin whistle that rises, bends a little at the end and is lost in the air
    t = T_(1.5); n = len(t); r = rng(31); f = np.interp(t, [0, .25, .95, 1.5], [1180, 1620, 2220, 1960]) * (1 + .007 * np.sin(2 * PI * 11 * t) * np.interp(t, [0, 1.5], [.4, 1])); x = .6 * np.sin(fase(f)) + .10 * np.sin(fase(2 * f)) + .30 * filtro(r.normal(size=n), 'band', (1100, 4200), 2)
    colpo('fuoco_su', coda(filtro(x * inv(t, [(0, 0), (.06, .45), (.4, 1), (1.0, .62), (1.5, 0)]), 'low', 3600, 2), 1.1, .5, .03, .25), -25, .01, .3)
def scoppio_(nome, seme, f0, db): # it opens: a soft blow, its body, the snap that arrives with it, and the houses that send it back
    n = N_(1.9); t = np.arange(n) / SR; r = rng(seme); u = lambda x: x / (np.sqrt(np.mean(x[:N_(.25)] ** 2)) + 1e-9)
    x = u(filtro(r.normal(size=n), 'band', (80, 560), 2) * np.exp(-t * 7.5) * (1 - np.exp(-t * 700))) + .75 * u(np.sin(fase(f0 * (1 + 1.2 * np.exp(-t * 26)))) * np.exp(-t * 9)) + .40 * u(filtro(r.normal(size=n), 'band', (500, 2400), 2) * np.exp(-t * 34)); y = x.copy()
    for d, g, fc in ((.21, .34, 950), (.40, .25, 700), (.69, .16, 520)): y[N_(d):] += g * filtro(x, 'low', fc, 2)[:n - N_(d)]
    colpo(nome, coda(y * inv(t, [(0, 1), (1.3, 1), (1.9, 0)]), 1.9, .5, .03, .26), db, .001, .5)
def fuoco_1(): scoppio_('fuoco_1', 41, 128, -16)
def fuoco_2(): scoppio_('fuoco_2', 58, 164, -17)
def crepitio(): # the last sparks: many tiny snaps, thick at first, then fewer and fewer
    n = N_(1.9); r = rng(77); x = np.zeros(n)
    for a in np.sort(r.beta(1.2, 2.3, 170) * 1.6): m = N_(r.uniform(.002, .006)); i = N_(a); x[i:i + m] += (r.normal(size=m) * np.exp(-np.arange(m) / m * 5) * r.uniform(.3, 1) * (1 - a / 1.8))[:n - i]
    colpo('crepitio', coda(filtro(x, 'band', (1300, 6500), 2), 1.0, .5, .02, .3), -27, .002, .4)
# the car wash (lavaggio.js): the bell of the entrance, the guns of foam, a brush that rolls along the side, the water, the blowers
def bancone(): # two strokes on a counter bell, small and round
    x = np.zeros(N_(1.5))
    for a, g in ((0, .8), (.17, 1)): y = modi([1568, 1571.5, 4230, 6940, 9900], [1.15, 1.0, .42, .20, .09], [1, .5, .30, .13, .05], 1.3, 4, .05); i = N_(a); x[i:i + len(y)] += (g * y)[:len(x) - i]
    colpo('bancone', coda(x, .7, .5, .012, .15), -21, .001, .25)
def schiuma(): # a breath that opens and closes, soft, and thousands of tiny bubbles that burst after it
    n = N_(1.35); t = np.arange(n) / SR; r = rng(12); s = np.array([scivola(filtro(r.normal(size=n), 'band', (700, 9000), 1), np.interp(t, [0, .16, .55, 1.35], [1300, 3600, 2500, 1500]), .55) for _ in (0, 1)]) * inv(t, [(0, 0), (.05, .8), (.18, 1), (.50, .62), (.80, .16), (1.35, 0)])
    f = grani(n, 900, (.0012, .005), 2600, 9500, 21, .9, 1.3, lambda k: inv(k, [(0, .1), (.2, 1), (.55, .8), (1, 0)])); b = bolle(n, 90, .0008, .0032, 22, 1.2, .1, 1.6, .8, lambda k: inv(k, [(0, 0), (.25, 1), (.7, .6), (1, 0)]))
    x = norma(s) + .55 * norma(f) + .40 * norma(b); colpo('schiuma', x * inv(t, [(0, 1), (1.1, 1), (1.35, 0)]), -19, .004, .2)
def spazzola(): # bristles that go by: a soft rustle in strokes, quicker and louder when it is close, that crosses from one ear to the other
    n = N_(.86); t = np.arange(n) / SR; r = rng(33); giro_ = fase(np.interp(t, [0, .3, .86], [9, 15, 10])); st = .30 + .70 * np.clip(.5 + .62 * np.sin(giro_), 0, 1) ** 1.4; q = np.interp(t, [0, .30, .86], [900, 2100, 1050]) * (1 + .25 * np.sin(giro_ + .8)); w = r.normal(size=n)
    x = scivola(filtro(w, 'band', (260, 7000), 1), q, .60) * st; g = grani(n, 420, (.002, .010), 1200, 5200, 34, .7, 1.4); c = filtro(r.normal(size=n), 'band', (110, 420), 2) * st; e = inv(t, [(0, 0), (.10, .5), (.30, 1), (.48, .72), (.86, 0)]); l = np.interp(t, [0, .86], [.72, .34])
    colpo('spazzola', np.array([(norma(x) + .5 * norma(c)) * l * 1.4, (norma(x) + .5 * norma(c)) * (1 - l) * 1.4]) * e + .42 * norma(g) * e, -17, .004, .12)
def risciacquo(): # one goes through a wall of fine jets: bright, close, over at once, and the drops that fall off
    n = N_(1.25); t = np.arange(n) / SR; r = rng(44); e = inv(t, [(0, 0), (.05, .55), (.14, 1), (.30, .60), (.55, .14), (1.25, 0)]); s = np.array([filtro(r.normal(size=n), 'band', (1100, 9500), 1) + .5 * filtro(r.normal(size=n), 'band', (280, 1100), 1) for _ in (0, 1)]) * e
    d = bolle(n, 150, .0012, .0060, 45, 1.3, .12, 1.7, .85, lambda k: inv(k, [(0, .2), (.12, 1), (.5, .7), (1, .05)])); p = grani(n, 260, (.002, .009), 1800, 7000, 46, .9, 1.6, lambda k: inv(k, [(0, .3), (.12, 1), (.6, .3), (1, 0)]))
    colpo('risciacquo', norma(s) + .55 * norma(d) + .35 * norma(p), -18, .003, .2)
def soffiante(): # a fan that throws one out: warm air that swells and a note that climbs with it, the ribbons that flap
    n = N_(1.3); t = np.arange(n) / SR; r = rng(55); f0 = np.interp(t, [0, .35, 1.3], [150, 330, 260]); nota = sum(a * np.sin(fase(f0 * k)) for k, a in ((1, 1), (2, .55), (3, .28), (5, .10))); w = scivola(filtro(r.normal(size=n), 'band', (180, 6500), 1), np.interp(t, [0, .32, 1.3], [420, 1750, 700]), .6); v = 1 - .35 * np.clip(np.sin(fase(np.interp(t, [0, .3, 1.3], [16, 27, 14]))), 0, 1) ** 3
    x = (norma(w) + .30 * satura(norma(nota) * .6, 1.4)) * v * inv(t, [(0, 0), (.08, .5), (.24, 1), (.55, .72), (1.3, 0)]); colpo('soffiante', coda(x, .5, .5, .01, .14), -18, .004, .25)
TUTTI = [fischietto, frulla, tuba, fuoco_su, fuoco_1, fuoco_2, crepitio, bancone, schiuma, spazzola, risciacquo, soffiante]; NOMI = 'fischietto frulla tuba fuoco_su fuoco_1 fuoco_2 crepitio bancone schiuma spazzola risciacquo soffiante'
if __name__ == '__main__': # only these: the files of the courses are packed again (piste.py; AUD_PROVE is the folder where tutti.py has kept all the others)
    for f in TUTTI: f()
    import piste; piste.scrivi()
