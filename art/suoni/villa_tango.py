"""(Il secondo brano della villa, adesso non usato: al suo posto c'e' villa_musica.py.) "Tango macabro", re minore, 112 battute al minuto, come l'avrebbe suonato l'orchestra di un cinema muto negli anni '20 a luci spente.
Mezzanotte (dodici rintocchi, l'orologio, il clarinetto basso che striscia) - il tango (tromba con la sordina a ventosa, pianoforte scordato) - il clarinetto - la sega musicale sulla celesta e l'organo da teatro -
la marcia funebre di Chopin (1839) e l'inizio della toccata in re minore di Bach (1704 circa), tutti e due liberi - di nuovo il tango, con tutta l'orchestra. Tema, armonia e arrangiamento nostri, suonati da
orchestra.py senza campioni. python villa_tango.py cartella -> villa.wav, villa.mp3"""
from orchestra import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Studio(112., 48, .5); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, arco, metti = ST.colpi, ST.fiati, ST.arco, ST.metti; T = 'melodia'
gr = lambda x, a, b: (lambda k: k * k * (3 - 2 * k))(np.clip((x - a) / (b - a), 0, 1))
FIATI['sega'] = dict(pari=.35, pend=3.1, luce=3400, F=[(1250, 700, .55)], aria=.0, att=.13, ril=.30, vib=(5.3, .42), N=5)
FIATI['coro'] = dict(pari=1., pend=1.25, luce=2300, F=[(330, 95, 1.7), (740, 140, .95), (2500, 320, .16)], aria=.018, att=.24, ril=.34, vib=(5.0, .20), N=22)
FIATI['basso'] = dict(FIATI['clarinetto'], F=[(260, 150, 1.), (700, 260, .9), (1650, 520, .45)], luce=1900, att=.022, ril=.05)
# ---------- strumenti che l'orchestra non aveva ----------
def piano(m, v, dur, i=0): # il pianoforte della sala, con le corde che non vanno piu' d'accordo
    c = ('pf', m, round(v, 1), round(dur * 8))
    if c in memo: return memo[c]
    n = int(min(2.6, dur + .30) * SR); t = np.arange(n) / SR; F = [(190, 130, .8), (430, 260, 1.), (1150, 620, .7), (2500, 1100, .45)]; TT = 2.4 * (60 / m) ** .55; y = corda(mt(m) * 2 ** (8 / 1200), TT, n, v, F, .125, .00035, .9) + corda(mt(m) * 2 ** (-7 / 1200), TT * .9, n, v, F, .125, .00035, .9); q = int(.03 * SR); y[:q] += banda(rumore(q), 160, 1400) * np.exp(-np.arange(q) / SR / .006) * .18 * v
    y *= np.minimum(1, np.exp(-(t - dur) / .07)); y = fine(y) * v / 3.; memo[c] = y; return y
def organo(m, v, dur, i=0): # l'organo del cinema: canne tonde, e il tremolo che non si ferma mai
    c = ('or', m, round(v, 1), round(dur * 8))
    if c in memo: return memo[c]
    n = int((dur + .30) * SR); t = np.arange(n) / SR; f = mt(m); fa = 2 * PI * f * (t + .0030 / (2 * PI * 6.1) * np.sin(2 * PI * 6.1 * t + m)); y = sum(a * np.exp(-f * h / 5200) * np.sin(fa * h + h) for h, a in [(.5, .30), (1, 1.), (1.4983, .10), (2, .70), (3, .42), (4, .34), (5, .12), (6, .20), (8, .15), (10, .05)] if f * h < 11000)
    y *= (1 - .17 * (.5 + .5 * np.sin(2 * PI * 6.1 * t + m))) * (1 - np.exp(-t / .035)) * np.minimum(1, np.exp(-(t - dur) / .06)); y = fine(y, .02) * v / 3.; memo[c] = y; return y
def campana(m, v, dur=0, i=0): # l'orologio grande dell'ingresso
    c = ('cp', m, round(v, 1))
    if c in memo: return memo[c]
    f = mt(m); t = np.arange(int(4.6 * SR)) / SR; y = sum(a * np.exp(-6.9 * t / d) * np.sin(2 * PI * f * r * t + r * 5) for r, a, d in [(.5, .42, 6.2), (1, .75, 4.6), (1.0045, .30, 4.2), (1.19, .52, 3.6), (1.5, .26, 2.8), (2, 1., 2.7), (2.512, .26, 1.7), (2.66, .20, 1.5), (3.01, .30, 1.2), (4.17, .20, .8), (5.43, .12, .5), (6.8, .06, .3)]); q = int(.02 * SR); y[:q] += banda(rumore(q), 900, 5000) * np.exp(-np.arange(q) / SR / .004) * .5
    y *= 1 - np.exp(-t / .0012); y = fine(y, .3) * v / 3.; memo[c] = y; return y
org = lambda m, v, d, i: organo(m, v, d); pia = lambda m, v, d, i: piano(m, v, d); cam = lambda m, v, d, i: campana(m, v)
def ventosa(chi, E, pan, g, eco, seme): # la tromba con la sordina e la ventosa davanti: «uà», e sulle note forti un ringhio
    N = [(bt(b), max(.07, (bt(b + d) - bt(b)) * (.42 if st else .95)), m, v) for b, d, m, v, st in E]
    for t0, y in fiato(N, 'sordina', seme):
        t = t0 + np.arange(len(y)) / SR; w = np.full(len(y), .15); r = np.zeros(len(y))
        for a, d, m, v in N:
            q = (t >= a - .01) & (t < a + d + .05); x = t[q] - a; w[q] = gr(x, .0, min(.17, d * .45)) * (1 - .62 * gr(x, d * .50, d * .98)) if d > .30 else .45; r[q] = gr(v, .72, .92) * gr(x, .03, .12)
        w = passa(w, 14); b = passa(y, 820); y = b * 1.15 + (y - b) * (.10 + 1.35 * w); y = np.tanh(y * (1 + .8 * r) * (1 + .38 * r * np.sin(2 * PI * 26.5 * t + 1.5 * np.sin(2 * PI * 3.1 * t)))); metti(chi, t0, y, pan, g, eco)
def tremolo(chi, E, pan, g, eco=.8, seme=3, voci=6, giri=10.6): # la fila degli archi che trema, piano
    for k, (t0, y, p) in enumerate(archi([(bt(b), (bt(b + d) - bt(b)) * .99, m, v) for b, d, m, v, st in E], voci, seme)): t = np.arange(len(y)) / SR; metti(chi, t0, y * (.30 + .85 * (.5 + .5 * np.sin(2 * PI * (giri + .23 * (k % voci)) * t + k * 2.1)) ** 1.4), pan + p * .6, g, eco)
def coro(chi, E, pan, g, eco=1.0, seme=5): # le voci di quelli dei ritratti: «uuh»
    r = np.random.default_rng(seme)
    for k in range(5):
        for t0, y in fiato([(bt(b) + r.normal() * .02, (bt(b + d) - bt(b)) * .99, m + r.normal() * .07, v) for b, d, m, v, st in E], 'coro', seme + k): metti(chi, t0, y / 2.6, pan + (k / 4 - .5) * 1.1, g, eco)
def vento(b0, b1, g, seme): # la corrente d'aria nel camino
    n = int((bt(b1) - bt(b0)) * SR); r = np.random.default_rng(seme); t = np.arange(n) / n; x = r.normal(size=n); y = np.zeros(n); f = 520 + 260 * np.sin(2 * PI * t * 1.0 + .4) + 90 * np.sin(2 * PI * t * 3.3); fa = 2 * PI * np.cumsum(f) / SR; a = passa(x, 26, o=1) * 9; q = passa(r.normal(size=n), 26, o=1) * 9; y = a * np.cos(fa) + q * np.sin(fa); metti('vento', bt(b0), fine(y * np.sin(PI * t) ** 1.2, .1), .3 * math.sin(seme), g, .6)
AC = lambda t, b, d, v=.6: [(b, d, m, v, False) for _, _, m, _, _ in leggi(t + '/q')]
bar = lambda n: (n - 1) * 4.
# ---------- 1. mezzanotte (battute 1-8) ----------
PED = ['D3+A3+F4', 'D3+A3+C#4+F4', 'D3+Bb3+Eb4+G4', 'D3+A3+F4', 'D3+Ab3+B3+F4', 'D3+Bb3+E4+G4', 'Eb3+G3+Db4+A4', 'A2+G3+C#4+Bb4']
for i, c in enumerate(PED): tremolo('tremolo', AC(c, bar(1 + i), 4, .40 + .03 * i), .05, .84, seme=20 + i)
for i in range(12): colpi('campana', [(i * 2., 2, 62, .95 if i % 4 == 0 else .62, False)], cam, -.12, 1.15 - .03 * i, .9)
STRISCIA = '-/q D3/e. -/e F3/e. -/e E3/e. -/e | Eb3/e. -/e D3/q -/h | -/q D3/e. -/e G3/e. -/e F#3/e. -/e | F3/e. -/e D3/q -/q A2/e. C#3/e. | D3/e. -/e F3/e. -/e Ab3/e. -/e B3/e. -/e | Bb3/q* A3/e G3/e. -/e E3/e. -/e | Eb3/q* G3/e Db4/q A3/q | A2/e. -/e C#3/e. E3/e. G3/e. Bb3/e. C#4/e. E4/e.'
fiati('basso clar', leggi(STRISCIA, 0, .72), 'basso', -.22, 1.05, .5, seme=31)
colpi('contrabbasso', leggi('D2/h* A1/q | D2/h* C#2/q | D2/h* Eb2/q | D2/h* A1/q | D2/h* Ab1/q | D2/h* E2/q | Eb2/h* Bb1/q | A1/q* E2/e A2/q G2/q', 0, .74), cor, -.05, .72, .12)
colpi('celesta', leggi('-/w | -/h A5/e. -/e F5/e. -/e | -/w | -/h -/e A5/e. D6/e. F6/e. | -/w | -/h Bb5/e. -/e E6/e. -/e | -/w | -/h -/q Bb5/t A5/t G5/t', 0, .60), lam('celesta'), .38, .62, .8)
arco('violini soli', [(bar(7) + b, d, m, .62, False) for b, d in ((0, 1.4), (1.5, .45), (2, .9), (3, .9)) for m in (69, 75)] + [(bar(8) + b, d, m, .72, False) for b, d in ((0, 1.4), (1.5, .45)) for m in (69, 75)], .30, .92, .7, seme=41) # (la e mi bemolle insieme: l'intervallo che nel Medioevo non si poteva suonare)
vento(0, 16, .19, 1); vento(14, 32, .17, 2)
for i in range(31): metti('orologio', bt(i), legno(i % 2 == 0), -.42 if i % 2 else .20, .34 if i % 2 else .40, .8)
coro('coro', [(bar(3), 3.9, 67, .5, False), (bar(4), 3.9, 65, .5, False), (bar(5), 3.9, 68, .6, False), (bar(6), 3.9, 67, .6, False), (bar(7), 3.9, 70, .7, False), (bar(8), 2.4, 69, .7, False)], .15, .60, seme=90)
# ---------- 2. il tango (9-16) e 3. il clarinetto (17-24): basso, pianoforte e strappate degli archi ----------
ARM2 = ['Dm', 'Dm', 'Gm6', 'Dm', 'Eb', 'A7', 'Dm', 'A7']; ARM3 = ['Dm', 'DmM', 'Dm7', 'Bh', 'Bb7', 'A7', 'Eb7', 'A7']; ARM4 = ['Dm', 'Bbj', 'Gm6', 'A9', 'Dm', 'E7', 'Eb', 'A7']
ACC = dict(Dm='A3+D4+F4', DmM='A3+C#4+F4', Dm7='A3+C4+F4', Bh='A3+B3+F4', Gm6='Bb3+E4+G4', Eb='Bb3+Eb4+G4', Eb7='Bb3+Db4+G4', A7='G3+C#4+E4', A9='G3+Bb3+C#4+E4', Bb7='Ab3+D4+F4', Bbj='A3+D4+F4', E7='G#3+D4+E4')
FON = dict(Dm=('D2', 'A2', 'D3', 'A2'), DmM=('C#2', 'A2', 'C#3', 'A2'), Dm7=('C2', 'A2', 'C3', 'A2'), Bh=('B1', 'F2', 'B2', 'F2'), Gm6=('G1', 'D2', 'G2', 'E2'), Eb=('Eb2', 'Bb2', 'Eb3', 'Bb2'), Eb7=('Eb2', 'Bb2', 'Db3', 'Bb2'), A7=('A1', 'E2', 'A2', 'C#3'), A9=('A1', 'E2', 'G2', 'Bb2'), Bb7=('Bb1', 'F2', 'Ab2', 'F2'), Bbj=('Bb1', 'F2', 'A2', 'F2'), E7=('E2', 'B2', 'D3', 'G#2'))
def ritmo(n0, arm, v, tutto=False): # habanera: lungo, breve, due uguali
    for j, a in enumerate(arm):
        b = bar(n0 + j); f = FON[a]
        for q, d, m, w in ((0, 1.45, f[0], 1.), (1.5, .45, f[1], .72), (2, .92, f[2], .86), (3, .92, f[3], .80)): colpi('contrabbasso', leggi(m + '/q', b + q, v * w)[:1] and [(b + q, d, leggi(m + '/q')[0][2], v * w, False)], cor, -.05, .84, .10); colpi('pianoforte', [(b + q, d * .5, leggi(m + '/q')[0][2] + 12, v * w * .62, False)], pia, -.34, .74, .3)
        for q, w in ((1.5, .55), (2, .72), (3, .66)):
            colpi('pianoforte', [(b + q, .30, m, v * w, False) for m in [x[2] for x in leggi(ACC[a] + '/q')]], pia, -.34, .78, .35)
            colpi('strappate', [(b + q, .3, m + (12 if i == 0 else 0), v * w * .9, True) for i, m in enumerate(x[2] for x in leggi(ACC[a] + '/q'))], piz('viole'), .30, 1.16, .5)
        metti('cassa', bt(b), cassa(.75), 0, .42, .08); metti('cassa', bt(b + 2), cassa(.5), 0, .32, .08)
        for q, w in ((1.5, .8), (2, .55), (3, .9), (3.5, .5)): metti('spazzole', bt(b + q) + rg.normal() * .002, spazzola(int(q * 2)), -.12, .92 * w, .35)
        for q in (0, 1.5, 2, 3) if tutto else (1.5, 3): metti('nacchere', bt(b + q), legno(q != 3), .42, .50, .6)
        if j % 4 == 3: metti('tamburo', bt(b + 3), rullo(Q * .98, .10, .55 if tutto else .34), .12, .30, .5)
        metti('orologio', bt(b), legno(False), -.42, .16, .8); metti('orologio', bt(b + 1), legno(True), .20, .10, .8)
ritmo(9, ARM2, .80); ritmo(17, ARM3, .82)
TEMA = 'A4/q* Bb4/e A4/q F4/q | E4/e F4/e E4/e Eb4/e D4/h | Bb4/q* C5/e Bb4/q G4/q | F4/e G4/e F4/e E4/e D4/h | G4/q* Bb4/e Eb5/q> D5/q | C#5/e D5/e C#5/e Bb4/e A4/q G4/q | F4/q* E4/e D4/q A3/q | A3/e C#4/e E4/e G4/e Bb4/q> A4/q'
CLAR = 'D5/q* C#5/e D5/q F5/q | E5/e F5/e E5/e C#5/e A4/h | C5/q* B4/e C5/q A5/q> | G#5/e A5/e G#5/e F5/e D5/h | Bb4/e D5/e F5/e Ab5/e> G5/q F5/q | E5/e. -/e C#5/e. -/e A4/e. -/e G4/e. -/e | G4/t Bb4/t Db5/t Eb5/q* Db5/e Bb4/q | A4/e Bb4/e A4/e G#4/e A4/h'
for t in (TEMA, CLAR, STRISCIA): assert abs(lunga(t) - 32) < 1e-6, lunga(t)
ventosa(T, leggi(TEMA, bar(9), .82), -.04, .54, .5, 51); fiati('basso clar', leggi('-/w | -/h -/e A3/e. Bb3/e. B3/e. | C4/e. -/e -/h* | -/h -/e D4/e. C#4/e. C4/e. | Bb3/e. -/e -/h* | -/w | -/h -/e A3/e. G#3/e. G3/e. | -/w', bar(9), .70), 'basso', -.30, .95, .5, seme=52)
colpi('ossa', leggi('-/w | -/h -/q A5/s D6/s F6/s D6/s | -/w | -/h -/q F5/s A5/s D6/s A5/s | -/w | -/h E6/e. C#6/e. A5/e. G5/e. | -/w | -/w', bar(9), .72), lam('xilofono'), .40, 1.20, .6)
fiati(T, leggi(CLAR, bar(17), .80), 'clarinetto', -.12, 1.66, .5, seme=53); colpi('celesta', leggi(CLAR, bar(17), .42, 12), lam('celesta'), .34, .42, .8)
tremolo('tremolo', sum([AC(c, bar(17 + i), 4, .40) for i, c in enumerate(['F4+A4', 'F4+A4', 'F4+C5', 'F4+B4', 'F4+Ab4', 'E4+G4', 'G4+Bb4', 'G4+C#5'])], []), .20, .46, seme=60); fiati('fagotto', leggi('D3/h* -/q | C#3/h* -/q | C3/h* -/q | B2/h* -/q | Bb2/h* -/q | A2/h -/h | Eb3/h -/h | A2/q -/q E3/e. G3/e. A3/e. C#4/e.', bar(17), .62), 'fagotto', .25, .40, .5, seme=54)
# ---------- 4. la sega musicale (25-32): il salone vuoto, una mano sulla celesta, l'organo lontano ----------
TRI = ['A4 D5 F5', 'Bb4 D5 F5', 'Bb4 E5 G5', 'A4 C#5 G5', 'A4 D5 F5', 'G#4 D5 E5', 'Bb4 Eb5 G5', 'G4 C#5 E5']
for j, t in enumerate(TRI):
    N = t.split()
    for q in range(4): colpi('celesta', leggi(' '.join(x + '/t' for x in N), bar(25 + j) + q, .50 if q else .62), lam('celesta'), .30 - .2 * (q % 2), .58, .9)
    colpi('organo', AC(ACC[ARM4[j]], bar(25 + j), 3.9, .50), org, -.10, .40, .8); colpi('contrabbasso', [(bar(25 + j), 2.9, leggi(FON[ARM4[j]][0] + '/q')[0][2], .66, False), (bar(25 + j) + 3, .9, leggi(FON[ARM4[j]][1] + '/q')[0][2], .5, False)], cor, -.05, .74, .12)
    for q in range(4): metti('orologio', bt(bar(25 + j) + q), legno(q % 2 == 0), -.30 if q % 2 else .30, .30 if q % 2 else .36, .8)
fiati(T, leggi('F5/h* E5/q | D5/h* F5/q | Bb5/h G5/h | C#5/h* D5/e E5/e | A5/h* G#5/q | E5/h Bb5/q G#5/q | G5/h* Eb5/q | A4/h C#5/h', bar(25), .74), 'sega', .10, 1.36, 1.1, seme=61); vento(96, 114, .17, 4); vento(112, 128, .15, 5)
coro('coro', [(bar(25), 7.8, 65, .5, False), (bar(27), 3.9, 64, .5, False), (bar(28), 3.9, 61, .5, False), (bar(29), 3.9, 62, .55, False), (bar(30), 3.9, 62, .55, False), (bar(31), 3.9, 63, .6, False), (bar(32), 3.8, 61, .6, False)], -.10, .52, seme=95)
# ---------- 5. la marcia funebre (33-36), l'organo da solo (37-39), la rincorsa (40) ----------
MARCIA = 'D3/h D3/q* D3/e | D3/h F3/q* E3/e | E3/q* D3/e D3/q* C#3/e | D3/h* -/q'
for tr, chi, tipo, g, p in ((0, 'fagotto', 'fagotto', .42, .2), (0, 'basso clar', 'basso', .80, -.25), (12, 'marcia', 'sordina', .27, .05)): fiati(chi, leggi(MARCIA, bar(33), .86, tr), tipo, p, g, .7, seme=70 + tr)
for j, c in enumerate(['D3+F3+A3+D4', 'D3+F3+A3+D4', 'Bb2+D3+G3', 'D3+F3+A3+D4']): colpi('organo', AC(c, bar(33 + j), 1.7, .72) + AC('A2+D3+F3' if j != 2 else 'A2+C#3+G3', bar(33 + j) + 2, 1.7, .66), org, -.08, .50, .8)
for j in range(4): metti('timpano', bt(bar(33 + j)), timpano(38, .9), 0, .34, .8); metti('timpano', bt(bar(33 + j) + 2), timpano(33, .8), 0, .30, .8); metti('tamburo', bt(bar(33 + j) + 1.5), rullo(Q * .46, .2, .42), .12, .26, .6); metti('tamburo', bt(bar(33 + j) + 3.5), rullo(Q * .46, .2, .42), .12, .26, .6)
colpi('campana', [(bar(33) + 8 * i, 2, 57, .8, False) for i in range(2)], cam, -.15, .62, .9)
colpi('ossa', leggi('-/w | -/h -/e A5/e. F5/e. D5/e. | -/w | -/q D6/e. C#6/e. D6/e. F6/e. A6/e.> -/e', bar(33), .74), lam('xilofono'), .40, 1.45, .6); ventosa('risposte', leggi('-/w | -/w | -/w | -/q A4/q*> G#4/e A4/q>', bar(33), .84), .20, .42, .5, 75)
TOC = 'A5/e> G5/s A5/s* -/s* -/q G5/s F5/s E5/s D5/s | C#5/q* D5/h* -/h -/t*'
for o in (0, -12, -24): colpi('organo', leggi('A5/s G5/s A5/h', bar(37), .92, o) + leggi('G5/s F5/s E5/s D5/s C#5/q', bar(37) + 2.75, .88, o) + [(bar(38) + 1.25, 1.5, 74 + o, .92, False)], org, -.05, .50 if o else .42, 1.1)
colpi('organo', AC('D3+C#4+E4+G4+Bb4', bar(38) + 3, 2.6, .86) + AC('D3+D4+F4+A4', bar(39) + 1.75, 2.1, .80), org, -.05, .43, 1.1); metti('timpano', bt(bar(38) + 3), timpano(38, 1.), 0, .40, .9); metti('timpano', bt(bar(39) + 1.75), timpano(38, .9), 0, .34, .9)
fiati('risposte', leggi('A3/s Bb3/s B3/s C4/s C#4/s D4/s Eb4/s E4/s F4/s F#4/s G4/s G#4/s A4/s Bb4/s B4/s C#5/s', bar(40), .80), 'clarinetto', -.15, .85, .6, seme=77); metti('tamburo', bt(bar(40)), rullo(4 * Q * .97, .08, .80), .12, .36, .6); metti('timpano', bt(bar(40)), timpano(33, .8), 0, .34, .8); tremolo('tremolo', AC('A3+C#4+G4+Bb4', bar(40), 3.9, .66), .10, .60, seme=78)
# ---------- 6. il tango con tutta l'orchestra (41-48); alla fine si ferma tutto, resta l'orologio ----------
ritmo(41, ARM2, .92, True); arco('archi', leggi(TEMA, bar(41), .74, 12), .12, .74, .7, seme=81); arco('archi', leggi(TEMA, bar(41), .66), -.10, .52, .7, seme=82); ventosa(T, leggi(TEMA, bar(41), .86), .02, .46, .45, 83); fiati(T, leggi(TEMA, bar(41), .70, 12), 'clarinetto', -.22, .52, .5, seme=84)
for j, a in enumerate(ARM2[:7]): colpi('organo', AC(ACC[a], bar(41 + j), 3.8, .60), org, -.10, .34, .8); metti('timpano', bt(bar(41 + j)), timpano({'Eb': 39, 'A7': 33, 'Gm6': 31}.get(a, 38), .8), 0, .24, .7)
colpi('ossa', leggi('D6/e. -/e A5/e. -/e F5/e. A5/e. D6/e. -/e | -/h A5/s D6/s F6/s D6/s A5/q | G5/e. -/e Bb5/e. -/e D6/e. Bb5/e. G5/e. -/e | -/h F5/s A5/s D6/s A5/s F5/q | Eb6/e. -/e Bb5/e. -/e G5/e. Bb5/e. Eb6/e. -/e | -/h E6/e. C#6/e. A5/e. G5/e. | F5/e. -/e A5/e. -/e D6/e. A5/e. F5/e. -/e | -/w', bar(41), .72), lam('xilofono'), .42, 1.10, .6)
coro('coro', [(bar(41 + j), 3.9, m, .6, False) for j, m in enumerate([74, 74, 76, 74, 75, 76, 77, 76])], 0, .42, seme=99)
fiati('risposte', leggi('E5/h Bb4/q* C#4/e', bar(48), .62), 'sega', .15, .70, 1.0, seme=86)
if __name__ == '__main__': ST.esci(os.path.join(W, 'villa'), 2.1, 3300, 2.3)
