"""Il brano della Costa: "Sole sull'acqua", re maggiore, 126 battute: marimba e flauto, chitarra classica che sincopa, contrabbasso, conga, shaker, agogo e surdo; al centro il flauto largo sulle voci,
poi le trombe che rispondono alla marimba. Melodia e armonia nostre, suoni fatti tutti da qui. python costa_musica.py cartella -> costa.wav, costa.mp3"""
from mondo import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Banda(126., 48, .5); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia'
A = ['D6', 'Bm7', 'Em7', 'A7', 'D6', 'F#m7', ('Em7', 'A7'), ('D6', 'A7')]; B = ['G6', 'A7', 'F#m7', 'Bm7', 'G6', 'A7', 'D6', 'D7']; C = ['Em7', 'A7', 'Em7', 'A7', 'GM7', 'F#m7', 'Em7', 'A9s']
A1 = 'A4/e D5/e F#5/e A5/q F#5/e A5/e B5/e | -/e D6/e B5/e A5/q F#5/e A5/q | G5/e B5/e -/e A5/q G5/e E5/e G5/e | F#5/e E5/e C#5/e E5/q* -/q | A4/e D5/e F#5/e A5/q F#5/e A5/e D6/e | -/e E6/e C#6/e A5/q C#6/e E6/q | D6/e B5/e G5/e E5/q G5/e F#5/e E5/e | D5/q* F#5/e A5/h'
A2 = 'A4/e D5/e F#5/e A5/q F#5/e A5/e B5/e | -/e D6/e B5/e A5/q F#5/e A5/q | G5/e B5/e -/e D6/q B5/e G5/e B5/e | A5/e G5/e E5/e C#5/q E5/e F#5/e G5/e | A5/e F#5/e D5/e A5/q F#5/e A5/e D6/e | -/e E6/e C#6/e A5/q C#6/e E6/q | D6/e B5/e G5/e E5/q G5/e F#5/e E5/e | D5/e F#5/e A5/e D6/q* A5/q'
MB = 'B5/h D6/q B5/q | C#6/q* A5/e E5/h | A5/h C#6/q A5/q | B5/q* F#5/e D5/h | G5/q B5/q D6/q E6/q | C#6/q E6/q A6/q* G6/e | F#6/h* D6/q | C6/q B5/q A5/q F#5/q'
OS = 'E5/e B4/e G4/e B4/e D5/e B4/e G4/e B4/e | E5/e C#5/e A4/e C#5/e G4/e C#5/e A4/e C#5/e | E5/e B4/e G4/e B4/e D5/e B4/e G4/e B4/e | E5/e C#5/e A4/e C#5/e G5/e E5/e C#5/e A4/e | D5/e B4/e G4/e B4/e F#5/e D5/e B4/e G4/e | C#5/e A4/e F#4/e A4/e E5/e C#5/e A4/e F#4/e | E5/e B4/e G4/e B4/e D5/e B4/e G4/e B4/e | D5/e A4/e E4/e A4/e G5/e E5/e D5/e A4/e'
TR = '-/w | -/h -/e A5/e. B5/e. C#6/e.> | -/w | -/h -/e E6/e. C#6/e. A5/e.> | -/w | -/h C#6/e. -/e E6/e. -/e | -/e G5/e B5/e D6/e E6/q> D6/e B5/e | A5/q*> B5/e. C#6/e. E6/e. A6/q>'
RI = '-/w | -/w | -/w | -/h -/e E5/s F#5/s A5/q | -/w | -/w | -/w | -/h -/e A5/s G5/s E5/e C#5/e'
for n, t, c in (('A1', A1, A), ('A2', A2, A), ('B', MB, B), ('ostinato', OS, C), ('trombe', TR, C), ('risposte', RI, A)): giusta(n, t, c)
for k, (chi, v) in enumerate([(A, .70), (A, .76), (B, .66), (A, .80), (C, .72), (A, .88)]):
    o = k * 32
    for b, d, n in righe(chi, o): # il contrabbasso del samba: tonica, e la quinta che anticipa
        a, c = fond(n, 41), quinta(n, 41); E = [(b, 1.45, a, v, False), (b + 1.5, .45, c, v * .75, False)] + ([(b + 2, 1.45, c, v * .9, False), (b + 3.5, .45, a, v * .7, False)] if d == 4 else []); colpi('basso', E, cor, 0, 1.05, .12)
        N = stretto(n, 61, 4) # la chitarra: accordi piccoli, sempre un po' prima o un po' dopo il battere
        H = [(0, .7, .8), (1.5, .4, .62), (2.5, .4, .72), (3.5, .4, .55)] if int(b / 4) % 2 == 0 else [(.5, .45, .66), (1.5, .45, .62), (2.5, .4, .72), (3, .8, .8)]
        pennata(ST, 'chitarra', [(b + x, q, N, v * f, i % 2 == 0) for i, (x, q, f) in enumerate(H) if x < d], chit, -.38, .62, .35, .008)
    batti(ST, 'shaker', 'XoxoXoxo', shaker, o, 32, .45, .30 if k in (0, 2) else .36, .15); batti(ST, 'clave', 'X..x..x...x..x..' if k != 2 else '....', clave, o, 32, -.55, .15, .5)
    batti(ST, 'surdo', 'o.......X.......', surdo['a'], o, 32, 0, .55, .12); batti(ST, 'surdo', 'x...........o...', surdo['m'], o, 32, 0, .40, .1)
    if k != 2: batti(ST, 'conga', '....X.......x...', conga['c'], o, 32, .25, .40, .25); batti(ST, 'conga', '............X.x.', conga['a'], o, 32, .25, .50, .25); batti(ST, 'conga', 'o.-...-.o.-.....', conga['m'], o, 32, .25, .34, .2); batti(ST, 'conga', '......o.........', conga['b'], o, 32, .32, .46, .25)
    if k in (1, 3, 5): batti(ST, 'agogo', 'X.......x.x.....', agogo[0], o, 32, .62, .20, .35); batti(ST, 'agogo', '....X.x.......X.', agogo[1], o, 32, .62, .17, .35)
    if k in (3, 5): batti(ST, 'tamburello', '..o...X...o...X.', tamburello, o, 32, -.62, .22, .3)
    if k == 4: batti(ST, 'campanaccio', 'X...x.x.X...x...', campanaccio, o, 32, -.5, .16, .3); batti(ST, 'bongo', 'x.oox.o.x.oox.xx', bongo['a'], o, 32, -.3, .28, .25); batti(ST, 'bongo', '....x.......o...', bongo['b'], o, 32, -.3, .34, .25)
    for i, c in enumerate('abab' 'aabb'): metti('conga', bt(o + 30 + i * .25), conga[c], .1 + .05 * i, .30 + .03 * i, .3) # la rullata che porta alla parte dopo
    if k in (0, 2, 3, 5): metti('piatti', bt(o), schianto_, .3, .13 if k != 5 else .19, .3)
colpi(T, leggi(A1, 0, .76), lam('marimba'), -.10, 1.05, .35); fiati(T, leggi(A1, 0, .55), 'flauto', .16, .44, .5, seme=2)
colpi(T, leggi(A2, 32, .80), lam('marimba'), -.10, .95, .35); fiati(T, leggi(A2, 32, .74), 'flauto', .14, .66, .5, seme=3); colpi('risposte', leggi(RI, 32, .7), pan_, .45, .55, .5)
fiati(T, leggi(MB, 64, .78), 'flauto', .08, .90, .65, seme=4); colpi('risposte', [(64 + b + x, .45, (N := stretto(n, 74, 4))[i % len(N)], .55, False) for b, d, n in righe(B) for i, x in enumerate(np.arange(0, d, .5))], lam('marimba'), -.45, .40, .5)
for i, (b, d, n) in enumerate(righe(B, 64)): sezione(ST, 'voci', [(b, d, m, .62, False) for m in stretto(n, 64, 4)[:3]], 'uh', 0, .55, .8, 40 + i, .6)
colpi(T, leggi(A1, 96, .82), lam('marimba'), -.12, 1.05, .35); fiati(T, leggi(A1, 96, .66, -12), 'corno', .15, .55, .5, seme=5); colpi(T, leggi(A1, 96, .62, 12), pan_, .10, .30, .5); colpi('risposte', leggi(RI, 96, .7), pan_, .45, .55, .5)
colpi('ostinato', leggi(OS, 128, .72), lam('marimba'), -.25, .80, .35); sezione(ST, T, [(b, d, m - q, v * w, st) for b, d, m, v, st in leggi(TR, 128, .80) for q, w in ((0, 1), (5 if m % 12 in (4, 9) else 4, .8))], 'tromba', .20, .80, .55, 11, .3); fiati(T, leggi('-/w | E5/h* C#5/q | -/w | A4/h* -/q | B4/h D5/h | C#5/h -/h | -/w | -/w', 128, .6), 'flauto', .1, .55, .6, seme=12)
colpi(T, leggi(A2, 160, .86), lam('marimba'), -.12, .95, .35); fiati(T, leggi(A2, 160, .80), 'flauto', .14, .62, .5, seme=6); colpi(T, leggi(A2, 160, .72), pan_, .08, .34, .5)
sezione(ST, 'ottoni', leggi('-/w | F#5+D5/e. -/e -/h* | -/w | -/h E5+C#5/e. G5+E5/e. A5+E5/q> | -/w | A5+E5/e. -/e -/h* | -/w | F#5+D5/e. A5+F#5/e. -/e D6+A5/q*> -/q', 160, .72), 'tromba', .3, .55, .55, 21, .25)
for k in (3, 5):
    for i, (b, d, n) in enumerate(righe(A, k * 32)): sezione(ST, 'voci', [(b, d, m, .55, False) for m in stretto(n, 62, 4)[:3]], 'uh', 0, .34, .8, 60 + 9 * k + i, .6)
if __name__ == '__main__': ST.esci(os.path.join(W, 'costa'), dict(melodia=-11, basso=-19, chitarra=-16.5, ostinato=-15, risposte=-16.5, voci=-20, ottoni=-16, conga=-20, bongo=-23, shaker=-27, clave=-29, agogo=-26, tamburello=-28, campanaccio=-28, surdo=-29, piatti=-32), [-1.6, -1, -1.4, -.6, -1, 0], 1.3, 5200, 1.7)
