"""Gli strumenti del mondo per le musiche delle piste (costa_musica.py, roma_musica.py, ...): chitarra, mandolino, oud, arpa, ukulele, steel pan, fisarmonica, ottoni, sax, violino di paese, zufolo, ney,
coro, piano elettrico, e le percussioni (conga, bongo, surdo, darbuka, taiko, bodhran, tamburello, nacchere, campanaccio...). Tutto fatto di somme di onde: nessun campione, nessuna melodia altrui.
Qui ci sono anche le sigle degli accordi («Bm7», «A7/C#»), i ritmi scritti come «X..x..x.» e il controllo delle note che urtano l'accordo."""
from orchestra import *
import orchestra as O
QUI = os.path.dirname(os.path.abspath(__file__))
def _m(c, f):
    if c not in memo: memo[c] = f()
    return memo[c]
_s = lambda sec: np.arange(int(sec * SR)) / SR
norm = lambda y: y / (np.abs(y).max() + 1e-9)
# ---------- corde ----------
CORDE = dict(chitarra=dict(T=2.5, corpo=[(100, 26, .7), (196, 45, 1.), (395, 120, .65), (900, 420, .42), (2300, 900, .20)], p=.29, B=.00004, scuro=.66, dito=(600, 3200, .07)),
    metallo=dict(T=2.8, corpo=[(112, 30, .6), (214, 60, .85), (480, 200, .62), (1600, 800, .55), (3600, 1400, .40)], p=.15, B=.00006, scuro=1.25, dito=(1500, 7000, .07)),
    mandolino=dict(T=.95, corpo=[(262, 60, .8), (520, 140, 1.), (1250, 500, .75), (3000, 1200, .5)], p=.13, B=.00005, scuro=1.25, dito=(1500, 7000, .09), doppia=1.0032),
    oud=dict(T=.95, corpo=[(118, 30, 1.), (238, 60, 1.), (480, 140, .75), (1250, 520, .42)], p=.21, B=.00003, scuro=.72, dito=(700, 3600, .10), doppia=1.0021),
    arpa=dict(T=3.0, corpo=[(180, 90, .7), (420, 200, .85), (1200, 700, .55), (2600, 1200, .3)], p=.40, B=.00002, scuro=.95, dito=(500, 2600, .03), smorza=.22),
    ukulele=dict(T=.85, corpo=[(300, 70, 1.), (620, 180, .85), (1500, 600, .45)], p=.27, B=.00004, scuro=.85, dito=(900, 4200, .06)),
    elettrica=dict(T=2.2, corpo=[(330, 200, .7), (900, 420, .7), (2400, 900, .8)], p=.12, B=.00005, scuro=1.0, dito=(1200, 5200, .05)))
def corde(tipo):
    D = CORDE[tipo]
    def suona(m, v, dur, i=0):
        v = round(v, 1); d = round(min(dur, 2.1) * 20) / 20
        def f():
            T = D['T'] * (57 / max(40, m)) ** .55; n = int(min(T, d + D.get('smorza', .05) * 5, 2.6) * SR); t = np.arange(n) / SR; y = corda(mt(m), T, n, v, D['corpo'], D['p'], D['B'], D['scuro'])
            if 'doppia' in D: y = y + .9 * corda(mt(m) * D['doppia'], T * .95, n, v, D['corpo'], D['p'] * 1.1, D['B'], D['scuro'])
            y = norm(y); a, b, g = D['dito']; q = int(.02 * SR); y[:q] += banda(rumore(q), a, b) * np.exp(-np.arange(q) / SR / .0028) * g * v * 2; return fine(y * np.minimum(1, np.exp(-(t - d) / D.get('smorza', .05)))) * v ** 1.15 * .6
        return _m((tipo, m, v, d, i % 2), f)
    return suona
chit, meta_, mand, oud, arpa, uke, ele = (corde(k) for k in ('chitarra', 'metallo', 'mandolino', 'oud', 'arpa', 'ukulele', 'elettrica'))
def pennata(ST, chi, L, f, pan=0., g=1., eco=.3, passo=.011): # accordi con la mano che passa sulle corde. L: (battito, durata, note, forza, giu)
    for b, d, N, v, giu in L:
        for j, m in enumerate(sorted(N, reverse=not giu)): ST.metti(chi, ST.bt(b) + j * passo * (1 if giu else .7) + ST.r.normal() * .002, f(m, max(.15, min(1, v * (1 - .04 * j))), d * ST.Q * .95, j), pan, g, eco)
def tremola(ST, chi, E, f, pan=0., g=1., eco=.4, giri=12.5, corto=.34): # il mandolino che tiene le note lunghe con tanti colpi piccoli
    for b, d, m, v, st in E:
        t0 = ST.bt(b); du = ST.bt(b + d) - t0
        if du < corto or st: ST.metti(chi, t0, f(m, v, du, 0), pan, g, eco); continue
        n = max(2, int(round(du * giri)))
        for k in range(n): x = k / n; ST.metti(chi, t0 + du * x + ST.r.normal() * .0025, f(m, max(.2, v * (1. if k == 0 else (.62 if k % 2 else .74) * (.78 + .34 * math.sin(PI * min(1, x * 1.1))))), du / n * 1.5, k), pan, g, eco)
def basel(m, v, dur, i=0): # il basso elettrico, con le dita
    v = round(v, 1); d = round(dur * 20) / 20
    def f(): n = int(min(1.8, d + .16) * SR); t = np.arange(n) / SR; y = norm(corda(mt(m), 1.5, n, v, [(80, 40, 1.), (170, 60, .9), (420, 180, .8), (1100, 500, .55)], .24, .00008, .85)); y = np.tanh(1.7 * y) + .22 * np.sin(2 * PI * 2 * mt(m) * t) * np.exp(-t / .3); return fine(y * np.minimum(1, np.exp(-(t - d) / .025))) * v * .62
    return _m(('be', m, v, d), f)
def rodes(m, v, dur, i=0): # il piano elettrico: una linguetta che vibra davanti a una bobina
    v = round(v, 1); d = round(dur * 10) / 10
    def f(): n = int(min(3., d + .4) * SR); t = np.arange(n) / SR; w = 2 * PI * mt(m); I = (.35 + 1.5 * v ** 1.6) * (60 / max(45, m)) ** .7; y = np.sin(w * t + I * np.exp(-t / .5) * np.sin(w * t)) * np.exp(-t / (1.5 * (60 / m) ** .5)) + .16 * v * np.sin(w * 14.02 * t) * np.exp(-t / .035) * (mt(m) * 14 < 15000); return fine(y * (1 - np.exp(-t / .0015)) * np.minimum(1, np.exp(-(t - d) / .07))) * v * .5
    return _m(('ro', m, v, d), f)
def pan_(m, v, dur, i=0): # lo steel pan: l'ottava entra un attimo dopo la nota, e balla
    v = round(v, 1)
    def f():
        n = int(1.25 * (72 / max(55, m)) ** .5 * SR); t = np.arange(n) / SR; k = (72 / max(55, m)) ** .5; w = 2 * PI * mt(m) * (t + .0045 * .02 * (1 - np.exp(-t / .02)))
        y = np.sin(w) * np.exp(-t / (.42 * k)) + (.55 + .35 * v) * np.sin(2.002 * w + .6) * (1 - np.exp(-t / .012)) * np.exp(-t / (.30 * k)) * (1 + .10 * np.sin(2 * PI * 6.3 * t)) + (.16 + .22 * v) * np.sin(3.012 * w) * np.exp(-t / (.13 * k)) + .14 * v * np.sin(4.03 * w) * (1 - np.exp(-t / .006)) * np.exp(-t / .10) + .06 * v * np.sin(5.93 * w) * np.exp(-t / .05)
        q = int(.012 * SR); y[:q] += banda(rumore(q), 700, 3500) * np.exp(-np.arange(q) / SR / .002) * .10 * v; return fine(y * (1 - np.exp(-t / .0012))) * v ** 1.1 * .42
    return _m(('sp', m, v), f)
def kalimba(m, v, dur, i=0):
    v = round(v, 1); return _m(('kl', m, v), lambda: (lambda t, w: fine((np.sin(w * t) * np.exp(-t / .38) + .20 * np.sin(5.4 * w * t) * np.exp(-t / .07) + .10 * np.sin(2 * w * t) * np.exp(-t / .2) + banda(rumore(len(t)), 900, 4500) * np.exp(-t / .002) * .06) * (1 - np.exp(-t / .0012))) * v * .55)(_s(1.1), 2 * PI * mt(m)))
# ---------- fiati e archi in piu' (il motore e' `fiato` di orchestra.py) ----------
O.FIATI.update(tromba=dict(pari=1., pend=.30, luce=5000, F=[(1200, 450, 1.1), (2500, 800, .7)], aria=.007, att=.016, ril=.05, vib=(5.3, .10), N=26), trombone=dict(pari=1., pend=.42, luce=2800, F=[(560, 220, 1.2), (1500, 500, .7)], aria=.006, att=.022, ril=.06, vib=(5., .06), N=30),
    corno=dict(pari=1., pend=.85, luce=1700, F=[(350, 160, 1.4), (760, 260, .85), (1500, 500, .3)], aria=.006, att=.034, ril=.09, vib=(4.8, .05), N=22), sax=dict(pari=.85, pend=.42, luce=3500, F=[(560, 190, 1.5), (1400, 380, .95), (2700, 700, .55)], aria=.030, att=.018, ril=.06, vib=(5.1, .20), N=28),
    violino=dict(pari=1., pend=.70, luce=3900, F=[(300, 90, .7), (520, 150, .8), (1150, 420, .85), (2700, 850, .75)], aria=.014, att=.020, ril=.07, vib=(5.8, .13), N=30), zufolo=dict(pari=.50, pend=2.3, luce=7000, F=[(1800, 1200, .7)], aria=.034, att=.013, ril=.04, vib=(5.2, .10), N=6),
    ney=dict(pari=.55, pend=1.7, luce=3600, F=[(900, 500, .9)], aria=.085, att=.045, ril=.09, vib=(5.0, .26), N=9), mantice=dict(pari=.92, pend=.58, luce=4300, F=[(650, 350, .5), (1500, 600, .65), (2900, 900, .45)], aria=.0, att=.022, ril=.05, vib=(5., .0), N=32), pive=dict(pari=1., pend=.30, luce=5200, F=[(900, 400, .7), (2100, 700, .6)], aria=.0, att=.03, ril=.05, vib=(5., .0), N=36),
    ah=dict(pari=1., pend=1.05, luce=3000, F=[(690, 110, 1.7), (1120, 140, 1.1), (2700, 300, .30)], aria=.016, att=.10, ril=.22, vib=(5.1, .20), N=24), uh=dict(pari=1., pend=1.25, luce=2300, F=[(330, 95, 1.7), (740, 140, .95), (2500, 320, .16)], aria=.018, att=.16, ril=.30, vib=(5.0, .18), N=22),
    fischio=dict(pari=.12, pend=2.9, luce=6000, F=[(1500, 1300, .6)], aria=.030, att=.022, ril=.055, vib=(5.9, .24), N=4), basson=dict(pari=1., pend=.40, luce=2400, F=[(300, 110, 1.3), (620, 200, 1.1), (1300, 420, .6)], aria=.02, att=.016, ril=.05, vib=(5., .06), N=34))
def voci(E): # accordi -> una linea per ogni voce (un fiato suona una nota sola)
    T = {}; [T.setdefault((b, d, st), []).append((m, v)) for b, d, m, v, st in E]; n = max(len(x) for x in T.values()); L = [[] for _ in range(n)]
    for (b, d, st), x in sorted(T.items()): x = sorted(x, reverse=True); [L[k].append((b, d, *(x[k] if k < len(x) else (x[-1][0], x[-1][1] * .5)), st)) for k in range(n)]
    return L
def sezione(ST, chi, E, tipo, pan=0., g=1., eco=.4, seme=1, largo=.35): # una fila di ottoni (o di cantanti): ogni voce al suo posto
    L = voci(E); n = len(L)
    for k, V in enumerate(L): ST.fiati(chi, V, tipo, pan + largo * ((k / (n - 1) - .5) * 2 if n > 1 else 0), g / n ** .5, eco, seme + 3 * k)
def coppia(ST, chi, E, tipo, pan=0., g=1., eco=.4, seme=1, scorda=.05, largo=.22, tr=0): # due che suonano la stessa frase, appena scordati
    for k in (0, 1): ST.fiati(chi, [(b, d, m + tr + (scorda if k else -scorda), v, st) for b, d, m, v, st in E], tipo, pan + (largo if k else -largo), g * .72, eco, seme + k)
def fisa(ST, chi, E, pan=0., g=1., eco=.35, seme=1): # la fisarmonica: due ance che battono; anche accordi
    for j, V in enumerate(voci(E)): coppia(ST, chi, V, 'mantice', pan, g / len(voci(E)) ** .5, eco, seme + 5 * j, .075, .16)
# ---------- percussioni ----------
def colpo_(nome, sec, f): return _m(nome, lambda: (lambda t: fine(norm(f(t))))(_s(sec)))
def pelle(f, d, giu=.05, tg=.018, rum=(900, 4200, .005, .35), arm=((1.59, .38, .6), (2.14, .22, .45), (2.65, .12, .35))):
    return lambda t: np.sin(2 * PI * f * (t + giu * tg * (1 - np.exp(-t / tg)))) * np.exp(-t / d) + sum(a * np.sin(2 * PI * f * r * t + .5) * np.exp(-t / (d * k)) for r, a, k in arm) + banda(rumore(len(t)), rum[0], rum[1]) * np.exp(-t / rum[2]) * rum[3]
conga = dict(a=colpo_('co_a', .40, pelle(322, .105)), b=colpo_('co_b', .50, pelle(216, .15)), c=colpo_('co_c', .20, lambda t: pelle(345, .022, .02, .01, (1700, 6800, .009, .75))(t)), m=colpo_('co_m', .16, pelle(250, .030, .03, .01, (500, 2400, .008, .30))))
bongo = dict(a=colpo_('bo_a', .22, pelle(545, .045)), b=colpo_('bo_b', .26, pelle(402, .062)))
surdo = dict(a=colpo_('su_a', .80, pelle(78, .24, .25, .03, (180, 1100, .016, .45), ((1.6, .5, .6), (2.3, .4, .5), (3.2, .25, .35)))), m=colpo_('su_m', .28, pelle(84, .06, .2, .02, (180, 1100, .012, .45), ((1.6, .5, .6), (2.3, .4, .5)))))
darbuka = dict(d=colpo_('da_d', .45, pelle(98, .13, .22, .02, (300, 2200, .008, .45), ((1.7, .5, .7), (2.6, .4, .5), (3.9, .2, .3)))), t=colpo_('da_t', .18, lambda t: banda(rumore(len(t)), 2300, 7800) * np.exp(-t / .010) * .8 + np.sin(2 * PI * 760 * t) * np.exp(-t / .035) * .5 + np.sin(2 * PI * 1230 * t) * np.exp(-t / .022) * .35), k=colpo_('da_k', .14, lambda t: banda(rumore(len(t)), 1800, 5600) * np.exp(-t / .008) * .7 + np.sin(2 * PI * 610 * t) * np.exp(-t / .025) * .4))
taiko = dict(g=colpo_('ta_g', 1.3, lambda t: sum(np.where(t >= q, pelle(66 * r, .34, .45, .035, (160, 1300, .022, .7), ((1.52, .55, .7), (2.2, .42, .5), (3.1, .28, .35)))(np.maximum(t - q, 0)), 0) * a for q, r, a in ((0, 1, 1), (.009, 1.03, .7), (.017, .97, .6)))), p=colpo_('ta_p', .5, pelle(148, .13, .2, .02, (300, 2600, .010, .6))), b=colpo_('ta_b', .12, lambda t: banda(rumore(len(t)), 1200, 6000) * np.exp(-t / .006) + np.sin(2 * PI * 1150 * t) * np.exp(-t / .018) * .7))
bodhran = dict(d=colpo_('bh_d', .40, pelle(104, .12, .18, .02, (500, 2600, .006, .4))), t=colpo_('bh_t', .20, pelle(182, .045, .10, .012, (900, 4200, .005, .55))))
cassab = colpo_('ka', .34, lambda t: np.tanh((np.sin(2 * PI * (50 * t + 2.6 * (1 - np.exp(-t / .020)))) * np.exp(-t / .12) + .55 * np.sin(2 * PI * (190 * t + .5 * (1 - np.exp(-t / .010)))) * np.exp(-t / .028) + banda(rumore(len(t)), 1500, 6000) * np.exp(-t / .003) * .45) * 1.5))
rulla_ = [colpo_('rl%d' % k, .26, lambda t: np.sin(2 * PI * (196 * t + .45 * (1 - np.exp(-t / .012)))) * np.exp(-t / .050) * .8 + .35 * np.sin(2 * PI * 331 * t) * np.exp(-t / .035) + banda(rumore(len(t)), 1300, 9500) * np.exp(-t / .055) * .75) for k in range(2)]
bordo_ = colpo_('bordo', .10, lambda t: np.sin(2 * PI * 1720 * t) * np.exp(-t / .012) + .5 * np.sin(2 * PI * 480 * t) * np.exp(-t / .018) + banda(rumore(len(t)), 1500, 7000) * np.exp(-t / .003) * .6)
char_ = [colpo_('hh%d' % k, .07, lambda t: passa(rumore(len(t)), 7000, 'high') * np.exp(-t / .016)) for k in range(3)]; chara = colpo_('hha', .34, lambda t: passa(rumore(len(t)), 6200, 'high') * np.exp(-t / .10)); schianto_ = colpo_('cr', 2.2, lambda t: passa(rumore(len(t)), 3600, 'high') * (np.exp(-t / .55) * .55 + np.exp(-t / .06) * .45))
def shaker(i=0): return colpo_('sh%d' % (i % 4), .10, lambda t: banda(rumore(len(t)), 4300, 12500) * np.clip(t / (.022 if i % 2 else .012), 0, 1) ** 1.5 * np.exp(-np.maximum(t - (.022 if i % 2 else .012), 0) / .016))
campanaccio = colpo_('cb', .34, lambda t: sum(np.sin(2 * PI * f * h * t) / h for f in (562, 845) for h in (1, 3, 5)) * (np.exp(-t / .045) + .35 * np.exp(-t / .16))); clave = colpo_('cl', .12, lambda t: np.sin(2 * PI * 2480 * t) * np.exp(-t / .024) + .25 * np.sin(2 * PI * 5200 * t) * np.exp(-t / .008))
agogo = [colpo_('ag%d' % k, .42, lambda t, f=f: sum(a * np.sin(2 * PI * f * r * t) * np.exp(-t / d) for r, a, d in ((1, 1, .13), (2.42, .5, .07), (3.9, .3, .04)))) for k, f in enumerate((905, 1360))]
def tamburello(i=0): return colpo_('tb%d' % (i % 3), .22, lambda t: sum((t >= q) * g * sum(np.sin(2 * PI * f * t + f) for f in (4700 + 31 * i, 6100, 7450 - 17 * i, 9050, 10900)) * np.exp(-np.maximum(t - q, 0) / .032) for q, g in ((0, .6), (.014, .4), (.031, .3))) * .3 + banda(rumore(len(t)), 5000, 13000) * np.exp(-t / .030) * .5)
tambpelle = colpo_('tbp', .24, lambda t: pelle(238, .05, .08, .012, (700, 3500, .005, .4))(t) + tamburello(1)[:len(t)] * .55 if len(tamburello(1)) >= len(t) else pelle(238, .05)(t) + np.pad(tamburello(1), (0, len(t) - len(tamburello(1)))) * .55)
nacchera = [colpo_('na%d' % k, .07, lambda t, f=f: np.sin(2 * PI * f * t) * np.exp(-t / .008) + .6 * np.sin(2 * PI * f * 1.63 * t) * np.exp(-t / .005) + banda(rumore(len(t)), 1800, 7000) * np.exp(-t / .002) * .4) for k, f in enumerate((2150, 2480))]
guiro = colpo_('gu', .26, lambda t: sum((t >= q) * np.exp(-np.maximum(t - q, 0) / .0035) * g for q, g in [(k * .0088, .5 + .5 * (k / 20)) for k in range(22)]) * banda(rumore(len(t)), 2000, 7200) * np.minimum(1, (.215 - np.minimum(t, .215)) / .03))
batt = [colpo_('ma%d' % k, .18, lambda t: sum(banda(rumore(len(t)), 900, 5400) * (t >= d) * np.exp(-np.maximum(t - d, 0) / q) for d, q in ((0, .006), (.010 + .003 * k, .006), (.022, .045)))) for k in range(2)]
FORZE = {'X': 1., 'x': .72, 'o': .46, '-': .24}
def batti(ST, chi, riga, f, o, n, pan=0., g=1., eco=.2, passo=.25, um=.003): # «X..x..x.»: un segno ogni `passo` battiti, per n battiti; f = il suono, o una funzione del numero
    riga = riga.replace(' ', '')
    for i in range(int(round(n / passo))):
        c = riga[i % len(riga)]
        if c in FORZE: ST.metti(chi, max(0, ST.bt(o + i * passo) + ST.r.normal() * um), f(i) if callable(f) else f, pan, g * FORZE[c] * (1 + ST.r.normal() * .05), eco)
# ---------- accordi scritti con la sigla ----------
QUAL = {'': [0, 4, 7], 'm': [0, 3, 7], '7': [0, 4, 7, 10], 'm7': [0, 3, 7, 10], 'M7': [0, 4, 7, 11], '6': [0, 4, 7, 9], 'm6': [0, 3, 7, 9], '9': [0, 4, 10, 14, 7], 'M9': [0, 4, 11, 14, 7], 'm9': [0, 3, 10, 14, 7], '69': [0, 4, 9, 14, 7], 'sus': [0, 5, 7], '7s': [0, 5, 7, 10], '9s': [0, 5, 10, 14, 7], 'd': [0, 3, 6], 'd7': [0, 3, 6, 9], 'h': [0, 3, 6, 10], '+': [0, 4, 8], '7b9': [0, 4, 10, 13, 7], '13': [0, 4, 10, 21, 14], 'add': [0, 4, 7, 14], 'madd': [0, 3, 7, 14], '5': [0, 7], 'L': [0, 4, 6, 11]}
def nome_(s): return (NOTE[s[0]] + s.count('#') - s[1:].count('b')) % 12
def sigla(s): m = re.match(r'([A-G][#b]?)([^/]*)(?:/([A-G][#b]?))?$', s); r = nome_(m[1]); return r, QUAL[m[2]], nome_(m[3]) if m[3] else r
def vicino(pc, c): return c - 6 + (pc - (c - 6)) % 12 # quella nota, nell'altezza piu' vicina a c
def stretto(s, c, n=4): r, q, _ = sigla(s); return sorted({vicino((r + x) % 12, c) for x in (q[:n] if len(q) > n else q)})
def fond(s, c): return vicino(sigla(s)[2], c)
def quinta(s, c): r, q, _ = sigla(s); return vicino((r + next((x for x in q if x in (6, 7, 8)), 7)) % 12, c)
def terza(s, c): r, q, _ = sigla(s); return vicino((r + next((x for x in q if x in (3, 4, 5)), 4)) % 12, c)
def righe(chi, o=0., per=4.): # ['D6', ('Em7', 'A7')] -> [(battito, durata, sigla)]
    return [(o + j * per + z * per / len(c), per / len(c), n) for j, c in enumerate((c,) if isinstance(c, str) else c for c in chi) for z, n in enumerate(c)]
def giusta(nome, testo, chi, per=4.): # lunghezza della melodia, e note lunghe o sul battere che stanno un semitono sopra una nota dell'accordo
    R = righe(chi, 0., per); n = len(chi) * per; l = lunga(testo); battute = testo.split('|')
    if abs(l - n) > 1e-6: print('!! LUNGHEZZA', nome, l, 'invece di', n, [(i + 1, round(lunga(x), 3)) for i, x in enumerate(battute) if abs(lunga(x) - per) > 1e-6]); raise SystemExit(1)
    for b, d, m, v, st in leggi(testo):
        a, q, c = next(x for x in reversed(R) if x[0] <= b + 1e-6); r, Q_, _ = sigla(c); P = {(r + x) % 12 for x in Q_}
        if (d >= 1 or (b % 2 < 1e-6 and d >= .5)) and m % 12 not in P and (m - 1) % 12 in P: print('   urta:', nome, 'battuta', int(b // per) + 1, 'tempo', round(b % per + 1, 2), 'nota', m, 'su', c)
def elettrici(G): # gli strumenti elettrici dell'arena, cosi' come sono (sega, bassone, goccia, tastiera, botta, campana, guida, gran, rulla, mani, chiuso, aperto, tam, schianto, sale)
    s = open(os.path.join(QUI, 'arena_musica.py')).read(); s = s[s.index('def sega('):s.index('# ---------- la musica')]; exec(s, G)
def salotto(G): # il pianoforte e il banjo del rinfresco del Conte
    s = open(os.path.join(QUI, 'villa_musica.py')).read(); s = s[s.index('def piano('):s.index('def ventosa(')]; exec(s, G)
# ---------- il banco: ogni strumento va al volume scritto in `liv` (dB, come si sente da un telefono), ogni parte del brano al suo posto (`mira`, dB l'una rispetto all'altra) ----------
def tel(x): return sosfilt(butter(2, [220 / (SR / 2), 9000 / (SR / 2)], 'band', output='sos'), x, axis=1)
class Banda(Studio):
    def __init__(s, bpm, battute, swing=.5): super().__init__(bpm, battute, swing); s.E = {}; s.eco = None
    def metti(s, chi, t, y, pan=0., g=1., eco=.35): s.E.setdefault(chi, []).append((t, y, pan, g, eco))
    def esci(s, nome, liv, mira, T=1.2, buio=4200, eco=1.8, db=-11.2, kb=80, tono=.6):
        n = len(mira); w = s.L / n; X = np.zeros((2, s.L)); R = np.zeros((2, s.L)); dove = lambda x, i: x[:, int(i * w):int((i + 1) * w)]; mi = np.array(mira, float)
        def quanto(x): return forte(x) if len(x[0]) and (x ** 2).mean() > 1e-9 else -99.
        for k, L in s.E.items():
            P = [Traccia(s.L) for _ in range(n)]; G = np.ones(n); parte = [int(((t * SR + 200) % s.L) // w) % n for t, *_ in L] # quanto suona questo strumento in ognuna delle parti del brano
            for (t, y, pan, g, e), i in zip(L, parte): P[i].metti(t, y, pan, g)
            l = quanto(tel(sum(p.x for p in P))); q = 10 ** ((liv[k] - l) / 20) if k in liv else 1.; li = np.array([quanto(dove(tel(p.x), i)) for i, p in enumerate(P)])
            if k in liv: # la melodia sta allo stesso volume qualunque strumento la suoni; gli altri si avvicinano a meta' strada
                v = li + 20 * math.log10(q); c = (v > -60) & (v > v.max() - 22); G = np.where(c, 10 ** (np.clip((liv[k] + (mi * .6 if k == 'melodia' else mi * .4) - v) * (1. if k == 'melodia' else .55), -12, 12) / 20), 1.)
            b = Traccia(s.L)
            for (t, y, pan, g, e), i in zip(L, parte): b.metti(t, y, pan * .6, g * e * G[i])
            X += sum(p.x * G[i] for i, p in enumerate(P)) * q; R += b.x * q; print('%-12s %5.1f  x%4.2f ' % (k, l, q), ' '.join('%5.1f' % (v + 20 * math.log10(q * g)) if v > -90 else '    .' for v, g in zip(li, G)), '' if k in liv else '  (senza livello)')
        x = X + giro(R, sala(s.L, T, buio)) * eco; lv = np.array([quanto(dove(tel(x), i)) for i in range(n)]); d = mi - lv; d -= d.mean(); d = np.clip(d, -7, 7); print('parti prima', lv.round(1), 'ritocco', d.round(1))
        g = np.zeros(s.L); m = int(s.Q * 2 * SR) # il ritocco cambia in due battiti, a cavallo della stanghetta
        for i in range(n): g[int(i * w):int((i + 1) * w)] = d[i]
        o = np.ones(m) / m; g = np.fft.irfft(np.fft.rfft(g) * np.fft.rfft(np.roll(np.concatenate([o, np.zeros(s.L - m)]), -m // 2)), s.L); x = x * 10 ** (g / 20)
        Bn = [40, 80, 160, 320, 640, 1280, 2560, 5120, 10240, 16000]; f = np.fft.rfftfreq(s.L, 1 / SR)
        def bande(x): S = np.abs(np.fft.rfft(x.mean(0))) ** 2; return np.array([100 * S[(f >= a) & (f < b)].sum() / S.sum() for a, b in zip(Bn, Bn[1:])])
        u = np.clip(tono * 10 * np.log10(np.array([7, 16.5, 17, 18, 27, 10.5, 2.4, 1.6, .35]) / np.maximum(bande(x), .02)), -6, 4); c = np.log2([(a * b) ** .5 for a, b in zip(Bn, Bn[1:])]) # il colore di tutte le musiche del gioco: quello del jazz, della villa e del marzapane
        x = np.fft.irfft(np.fft.rfft(x, axis=1) * 10 ** (np.interp(np.log2(np.maximum(f, 20)), c, u) / 20), s.L, axis=1); x = chiudi(x, db); scrivi(x, nome, kb)
        print('tono', u.round(1), 'bande %', bande(x).round(1), 'picco %.2f' % abs(x).max(), 'parti', [round(float(forte(dove(x, i))), 1) for i in range(n)]); return x
