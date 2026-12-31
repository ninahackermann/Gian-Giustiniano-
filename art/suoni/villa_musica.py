"""Il brano della villa «Cena con delitto»: "Il rinfresco del Conte", foxtrot in sol minore a 120 battute, un'orchestrina degli anni '20 che suona a una festa dove tutti hanno un segreto. Leggero, un po' misterioso, mai triste.
Il clarinetto in punta di piedi - la tromba con la ventosa che chiacchiera - il ritornello in maggiore con gli archi e i brindisi - tutti e due insieme sul basso che cammina - qualcuno che fischietta nel corridoio
(fagotto, pizzicati, l'orologio, tre colpi alla porta) - di nuovo il tema, con tutta l'orchestra. Melodia, armonia e arrangiamento nostri, suonati da orchestra.py senza campioni. python villa_musica.py cartella -> villa.wav, villa.mp3"""
from orchestra import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Studio(120., 48, .62); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, arco, metti = ST.colpi, ST.fiati, ST.arco, ST.metti; T = 'melodia'
gr = lambda x, a, b: (lambda k: k * k * (3 - 2 * k))(np.clip((x - a) / (b - a), 0, 1)); bar = lambda n: (n - 1) * 4.
FIATI['fischio'] = dict(pari=.10, pend=3.0, luce=5200, F=[(1500, 1300, .6)], aria=.030, att=.030, ril=.060, vib=(5.7, .20), N=4)
# ---------- strumenti che l'orchestra non aveva ----------
def piano(m, v, dur, i=0): # il pianoforte della sala, appena scordato
    c = ('pf', m, round(v, 1), round(dur * 8))
    if c in memo: return memo[c]
    n = int(min(2.2, dur + .30) * SR); t = np.arange(n) / SR; F = [(190, 130, .8), (430, 260, 1.), (1150, 620, .8), (2500, 1100, .55)]; TT = 2.2 * (60 / m) ** .55; y = corda(mt(m) * 2 ** (4 / 1200), TT, n, v, F, .125, .00035, 1.) + corda(mt(m) * 2 ** (-4 / 1200), TT * .9, n, v, F, .125, .00035, 1.); q = int(.03 * SR); y[:q] += banda(rumore(q), 200, 1800) * np.exp(-np.arange(q) / SR / .006) * .12 * v
    y *= np.minimum(1, np.exp(-(t - dur) / .06)); y = fine(y) * v / 3.; memo[c] = y; return y
def banjo(m, v, dur=0, i=0): # corde corte su una pelle tesa: «plin»
    c = ('bj', m, round(v, 1))
    if c in memo: return memo[c]
    n = int(.40 * SR); t = np.arange(n) / SR; y = corda(mt(m), .40, n, 1., [(620, 240, .9), (1350, 420, 1.), (2700, 800, .7)], .09, .00014, 1.7); q = int(.022 * SR); y[:q] += banda(rumore(q), 450, 2600) * np.exp(-np.arange(q) / SR / .0045) * .35; y = fine(y, .05) * v / 2.6; memo[c] = y; return y
pia = lambda m, v, d, i: piano(m, v, d); ban = lambda m, v, d, i: banjo(m, v)
def ventosa(chi, E, pan, g, eco, seme): # la tromba con la sordina e la ventosa davanti: «uà»
    N = [(bt(b), max(.07, (bt(b + d) - bt(b)) * (.42 if st else .93)), m, v) for b, d, m, v, st in E]
    for t0, y in fiato(N, 'sordina', seme):
        t = t0 + np.arange(len(y)) / SR; w = np.full(len(y), .15)
        for a, d, m, v in N: q = (t >= a - .01) & (t < a + d + .05); x = t[q] - a; w[q] = gr(x, .0, min(.15, d * .45)) * (1 - .55 * gr(x, d * .50, d * .98)) if d > .28 else .5
        w = passa(w, 14); b = passa(y, 820); metti(chi, t0, b * 1.10 + (y - b) * (.12 + 1.30 * w), pan, g, eco)
# ---------- armonia ----------
ACC = dict(Gm='Bb3+D4+G4', Gm6='Bb3+D4+E4', Eb7='Bb3+Db4+G4', D7='A3+C4+F#4', Cm6='A3+C4+Eb4', A7='G3+C#4+E4', Bb='Bb3+D4+F4', G7='B3+D4+F4', Cm7='Bb3+C4+Eb4', F7='A3+C4+Eb4', Eb6='Bb3+C4+G4', Ebm='Bb3+C4+Gb4', Gm7='Bb3+D4+F4', C7='Bb3+C4+E4', Eb='Bb3+Eb4+G4')
FON = dict(Gm=('G2', 'D2'), Gm6=('G2', 'E2'), Eb7=('Eb2', 'Bb2'), D7=('D2', 'A2'), Cm6=('C3', 'A2'), A7=('A2', 'E2'), Bb=('Bb2', 'F2'), G7=('G2', 'D2'), Cm7=('C3', 'G2'), F7=('F2', 'C3'), Eb6=('Eb2', 'Bb2'), Ebm=('Eb2', 'Gb2'), Gm7=('F2', 'D3'), C7=('E2', 'C3'), Eb=('Eb2', 'Bb2'))
note_ = lambda n: [m for _, _, m, _, _ in leggi(ACC[n] + '/q')]; una_ = lambda n: leggi(n + '/q')[0][2]
A = ['Gm', 'Gm6', 'Eb7', 'D7', 'Gm', 'Cm6', ('A7', 'D7'), ('Gm', 'D7')]; B = ['Bb', 'G7', 'Cm7', 'F7', 'Bb', ('Eb6', 'Ebm'), ('Cm7', 'F7'), ('Bb', 'D7')]; C = ['Gm', 'D7', 'Gm7', 'C7', 'Eb', 'Cm6', 'A7', 'D7']
PASSI = 'G2/q A2/q Bb2/q D3/q | G2/q F2/q E2/q D2/q | Eb2/q G2/q Bb2/q Db3/q | D3/q C3/q A2/q F#2/q | G2/q Bb2/q D3/q G2/q | C3/q Bb2/q A2/q Eb2/q | A2/q C#3/q D3/q F#2/q | G2/q D2/q '
PASSI1, PASSI2 = PASSI + 'E2/q F#2/q', PASSI + 'D3/e. -/e D2/e. -/e'
def mezze(chi): return [(j * 4 + z * 2, 4 / len(c), n) for j, c in enumerate((c,) if isinstance(c, str) else c for c in chi) for z, n in enumerate(c)]
def ritmo(n0, chi, v, basso_=None, pf=0., bj=0., pz=0., piat=0.): # il passo del foxtrot: basso sull'1 e sul 3, accordo sul 2 e sul 4
    o = bar(n0)
    if basso_: colpi('contrabbasso', leggi(basso_, o, v), cor, -.05, 1.02, .08)
    for b, d, n in mezze(chi):
        N = note_(n); F = FON[n]
        if not basso_:
            for q in range(0, int(d), 2): colpi('contrabbasso', [(o + b + q, 1.1, una_(F[(q // 2) % 2]), v * (1. if q == 0 else .86), False)], cor, -.05, 1.30, .08)
        for q in range(1, int(d), 2):
            if pf: colpi('pianoforte', [(o + b + q, .42, m, v * .62, False) for m in N] + [(o + b + q - 1, .7, una_(F[((q - 1) // 2) % 2]) + 12, v * .46, False)], pia, -.36, .92 * pf, .30)
            if bj:
                for i, m in enumerate([N[0], N[1], N[2], N[0] + 12]): metti('banjo', bt(o + b + q) + .010 * i + rg.normal() * .001, banjo(m, .74 - .05 * i), .40, 1.35 * bj, .22)
            if pz: colpi('pizzicati', [(o + b + q, .4, m + (12 if i == 0 else 0), v * .66, True) for i, m in enumerate(N)], piz('viole'), .28, 1.30 * pz, .45)
    for j in range(32):
        if j % 2: metti('spazzole', bt(o + j) + rg.normal() * .002, spazzola(j), -.14, .98, .3)
        else: metti('spazzole', bt(o + j), fruscio(round(Q * 1.02, 2)), -.24, .42, .2)
        if j % 4 == 0: metti('cassa', bt(o + j), cassa(.5), 0, .34, .06)
        if piat: metti('piatto', bt(o + j), piatto(j), .34, piat * (.22 if j % 2 == 0 else .30), .3); (metti('piatto', bt(o + j + .5), piatto(j + 1), .34, piat * .15, .3) if j % 2 else None)
# ---------- le melodie ----------
T1 = 'G3/q* A3/e Bb3/e. -/e D4/e. -/e | C#4/q* D4/e Bb3/q -/q | G3/q* A3/e Bb3/e. -/e Db4/e. -/e | C4/e> A3/e F#3/e> D3/e -/h | G3/q* A3/e Bb3/e. -/e D4/e. -/e | Eb4/q* D4/e C4/e A3/e G3/q | C#4/e. -/e E4/e. -/e C4/e A3/e F#3/e A3/e | G3/q> -/q -/h'
T1b = 'D4/q* F#4/e G4/e. -/e Bb4/e. -/e | G4/q* Bb4/e G4/q -/q | Db4/q* Eb4/e G4/e. -/e Bb4/e. -/e | A4/e> F#4/e D4/e> C4/e -/h | D4/q* F#4/e G4/e. -/e Bb4/e. -/e | C5/q* Bb4/e A4/e G4/e Eb4/q | G4/e. -/e C#5/e. -/e A4/e F#4/e D4/e F#4/e | D4/q> -/q -/h'
T2 = '-/e G4/e Bb4/e D5/q> D5/e Bb4/q | -/e C#5/e D5/e Bb4/q> G4/e -/q | -/e G4/e Bb4/e Db5/q> Db5/e Bb4/q | A4/e. -/e C5/e. -/e D5/h> | -/e G4/e Bb4/e D5/q> D5/e F5/q | Eb5/q* C5/e A4/q> G4/q | C#5/e D5/e E5/e C#5/e C5/e D5/e C5/e A4/e | G4/q> -/q -/h'
MB = 'F5/h* D5/q | B4/q* C5/e D5/h | Eb5/h* C5/q | A4/q* Bb4/e C5/h | D5/h* Bb4/q | G4/q* A4/e Bb4/h | C5/q Eb5/q D5/q A4/q | Bb4/h F#4/e A4/e C5/e D5/e'
MC = 'D6/q* C#6/e D6/e. -/e Bb5/e. -/e | A5/q* Bb5/e C6/h | Bb5/q* A5/e Bb5/e. -/e D6/e. -/e | G5/q* A5/e Bb5/h | G5/q* F#5/e G5/e. -/e Eb6/e. -/e | D6/q* C6/e A5/h | C#6/e. -/e A5/e. -/e G5/e. -/e E5/e. -/e | F#5/h> -/h'
for t in (T1, T1b, T2, MB, MC, PASSI1, PASSI2): assert abs(lunga(t) - 32) < 1e-6, (lunga(t), t[:40])
# ---------- 1. il clarinetto in punta di piedi (1-8) ----------
ritmo(1, A, .80, pz=1.); fiati(T, leggi(T1, bar(1), .84), 'clarinetto', -.12, 1.62, .35, seme=1)
colpi('risposte', leggi('-/w | -/h -/q D5/e. G5/e. | -/w | -/h F#5/e. A5/e. C6/e. D6/e. | -/w | -/w | -/w | -/q D5/e. Bb4/e. G4/e. -/e -/q', bar(1), .70), lam('celesta'), .36, 1.10, .6)
for b in (bar(4) + 3, bar(8) + 3): metti('legnetti', bt(b), legno(True), .30, .50, .5); metti('legnetti', bt(b + .5), legno(False), .30, .50, .5)
# ---------- 2. la tromba chiacchiera (9-16) ----------
ritmo(9, A, .84, pf=1., bj=1.); ventosa(T, leggi(T2, bar(9), .84), .06, .56, .35, 3)
fiati('risposte clar', leggi('-/w | -/h -/q G4/t Bb4/t D5/t | -/w | -/h F#4/s A4/s C5/s D5/s F#5/s D5/s C5/s A4/s | -/w | -/w | -/w | -/q G5/e. D5/e. Bb4/e. G4/e. -/q', bar(9), .72), 'clarinetto', -.34, .98, .35, seme=4)
# ---------- 3. il ritornello in maggiore: si brinda (17-24) ----------
ritmo(17, B, .80, pf=.8, bj=.55); arco('archi', leggi(MB, bar(17), .74), .10, .84, .5, seme=11); arco('archi', leggi(MB, bar(17), .52, -12), -.14, .46, .5, seme=12); colpi(T, leggi(MB, bar(17), .66, 12), lam('celesta'), .24, .98, .6); fiati(T, leggi(MB, bar(17), .62), 'flauto', .14, .88, .5, seme=5)
for b, d, n in mezze(B):
    N = note_(n); S = [N[0], N[1], N[2], N[0] + 12, N[1] + 12, N[0] + 12, N[2], N[1]]; fiati('risposte clar', [(bar(17) + b + i * .5, .5, S[i % 8], .50 + .08 * (i % 4 == 0), False) for i in range(int(d * 2))], 'clarinetto', -.36, .62, .35, seme=6 + int(b))
for b in (bar(18) + 2, bar(20) + 2, bar(22) + 2, bar(24)): metti('brindisi', bt(b), triangolo(), .30, .42, .6); metti('brindisi', bt(b + .5), triangolo(), -.10, .30, .6)
# ---------- 4. insieme, il basso cammina (25-32) ----------
ritmo(25, A, .86, PASSI1, pf=.9, bj=.9, piat=.8); fiati(T, leggi(T1, bar(25), .84, 12), 'clarinetto', -.16, 1.24, .35, seme=7); ventosa('seconda', leggi(T1b, bar(25), .70), .18, .36, .35, 8)
colpi('risposte', leggi('-/w | -/h -/q D6/t Bb5/t G5/t | -/w | -/h F#5/e D5/e A5/e. D6/e. | -/w | -/w | -/w | -/q G5/t A5/t Bb5/t D6/e. G6/e. -/q', bar(25), .74), lam('xilofono'), .38, 1.45, .45)
# ---------- 5. qualcuno fischietta nel corridoio (33-40) ----------
o = bar(33); fiati(T, leggi(MC, o, .74), 'fischio', .08, 1.20, .75, seme=9)
fiati('fagotto', leggi('G2/e. -/e -/q D3/e. -/e -/q | F#2/e. -/e -/q A2/e. -/e -/q | F2/e. -/e -/q D3/e. -/e -/q | E2/e. -/e -/q C3/e. -/e -/q | Eb2/e. -/e -/q Bb2/e. -/e -/q | C3/e. -/e -/q A2/e. -/e -/q | A2/e. -/e -/q C#3/e. -/e -/q | D3/e. C3/e. A2/e. F#2/e. -/h', o, .82), 'fagotto', -.22, .62, .35, seme=10)
for b, d, n in mezze(C):
    for q in (1, 3) if b < 28 else (1,): colpi('pizzicati', [(o + b + q, .4, m + 12, .60 if q == 1 else .52, True) for m in note_(n)], piz('violini'), .30, 1.15, .5)
    colpi('contrabbasso', [(o + b, .8, una_(FON[n][0]), .70, False)] + ([(o + b + 2, .8, una_(FON[n][1]), .58, False)] if b < 28 else []), cor, -.05, .80, .08)
for j in range(29): metti('orologio', bt(o + j), legno(j % 2 == 0), -.30 if j % 2 else .30, .34 if j % 2 else .40, .6)
for b in (bar(36), bar(38)):
    for i in range(3): metti('porta', bt(b + 2 + i / 3 * 1.0) + .02 * i, legno(False), -.45, 1.15, .8); metti('porta', bt(b + 2 + i / 3) + .02 * i, cassa(.5), -.3, .42, .5)
colpi('risposte', leggi('-/w | -/h D6/e. A5/e. F#5/e. -/e | -/w | -/w | -/w | -/w | -/w | -/w', o, .60), lam('celesta'), .36, .70, .7)
fiati('risposte clar', leggi('-/w | -/w | -/w | -/w | -/w | -/w | -/w | -/h D4/s F#4/s A4/s C5/s D5/s F#5/s A5/s C6/s', o, .82), 'clarinetto', -.30, 1.05, .35, seme=13); metti('tamburo', bt(bar(40) + 2), rullo(Q * 1.98, .10, .60), .12, .34, .4)
# ---------- 6. tutta l'orchestra (41-48) ----------
ritmo(41, A, .90, PASSI2, pf=1., bj=1., piat=1.); fiati(T, leggi(T1, bar(41), .88, 12), 'clarinetto', -.18, .98, .35, seme=14); ventosa(T, leggi(T1b, bar(41), .80), .16, .44, .35, 15); colpi(T, leggi(T1, bar(41), .50, 24), lam('glocken'), .40, .22, .6)
arco('archi', [(bar(41) + b + q, .45, m + 12, .58, True) for b, d, n in mezze(A) for q in range(int(d)) if q % 2 for m in note_(n)[1:]], .06, 1.02, .4, seme=16)
fiati('risposte clar', leggi('-/w | -/h -/q G5/t Bb5/t D6/t | -/w | -/h F#5/e. A5/e. D6/e. -/e | -/w | -/w | -/w | -/w', bar(41), .74), 'flauto', -.30, 1.05, .4, seme=17)
metti('piatto', bt(bar(41)), piatto(0), .1, .60, .5); metti('piatto', bt(bar(48)), piatto(1), .1, .60, .4); metti('cassa', bt(bar(48)), cassa(.9), 0, .5, .1)
if __name__ == '__main__': ST.esci(os.path.join(W, 'villa'), .95, 4800, 1.7)
