# The nest of the city: the whistle with the pea of the pigeon that directs the traffic (a long one and a short one) and its cooing.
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
TUTTI = [fischietto, frulla, tuba]; NOMI = 'fischietto frulla tuba'
if __name__ == '__main__': # only these, added to the list that is already there
    import ast, base
    for f in TUTTI: f()
    raccolta('colpi_citta', NOMI.split(), 96); x = np.abs(base.COLPI[NOMI.split()[0]]).max(0); ELENCO['colpi_citta'] = dict(p=round(.1 + int(np.argmax(x > .05)) / SR, 5)); p = base.OUT + 'elenco.js'; s = open(p).read(); i = s.index('{', s.index('ELENCO =')); E = ast.literal_eval(s[i:s.rindex('}') + 1]); E.update(ELENCO); open(p, 'w').write(s[:i] + str(E).replace(' ', '') + s[s.rindex('}') + 1:])
