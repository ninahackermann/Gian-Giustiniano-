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
TUTTI = [fischietto, frulla, tuba, fuoco_su, fuoco_1, fuoco_2, crepitio]; NOMI = 'fischietto frulla tuba fuoco_su fuoco_1 fuoco_2 crepitio'
if __name__ == '__main__': # only these: the files of the courses are packed again (piste.py; AUD_PROVE is the folder where tutti.py has kept all the others)
    for f in TUTTI: f()
    import piste; piste.scrivi()
