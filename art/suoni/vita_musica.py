"""Il brano di Evoluzione: "Quattro miliardi di anni", do maggiore, 124: comincia con una marimba sola, come una cellula; poi i legni, il flauto d'osso e i tamburi, l'orchestra, il coro.
Melodia e armonia nostre, suoni fatti tutti da qui. python vita_musica.py cartella -> vita.wav, vita.mp3"""
from mondo import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Banda(124., 48, .5); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia'
A = ['C', 'Em7', 'F', 'G', 'Am7', 'Em7', 'FM7', 'G7s']; B = ['F', 'G', 'Em7', 'Am7', 'Dm7', 'G', 'C', 'C7']; C = ['Am', 'Am', 'F', 'F', 'Dm', 'Dm', 'E7', 'G7']
MA = 'E5/e G5/e C6/q B5/e G5/e E5/q | D5/e E5/e G5/q* B4/e D5/q | C5/e F5/e A5/q G5/e F5/e C5/q | D5/e G5/e B5/q* A5/e G5/q | C6/e B5/e A5/q E6/e D6/e C6/q | B5/e A5/e G5/q* E5/e G5/q | A5/e C6/e F6/q E6/e D6/e C6/q | D6/h* -/q'
MB = 'A5/q* G5/e F5/q C6/q | B5/q* A5/e G5/q D6/q | G5/q* A5/e B5/q E6/q | C6/h* B5/e A5/e | F5/q A5/q D6/q F6/q | D6/q* C6/e B5/q G5/q | E6/q G6/q E6/q C6/q | Bb5/q* A5/e G5/q E5/q'
MC = 'A4/e. C5/e. E5/q D5/e C5/e A4/q | -/w | F4/e. A4/e. C5/q A4/e C5/e F5/q | -/w | D5/e. F5/e. A5/q G5/e F5/e D5/q | -/w | E5/e. G#5/e. B5/q D6/e B5/e G#5/q | G5/e A5/e B5/e D6/e F6/q> -/q'
RC = '-/w | -/q E5/e G5/e A5/q* G5/e | -/w | -/q C5/e E5/e F5/q* E5/e | -/w | -/q A5/e C6/e D6/q* C6/e | -/w | -/w'
CB = 'C5/h A4/h | D5/h B4/h | E5/h G5/h | E5/h C5/h | D5/h F5/h | G5/h D5/h | G5/h E5/h | E5/h C5/h'
for n, t, c in (('A', MA, A), ('B', MB, B), ('C', MC, C), ('risposte', RC, C), ('coro', CB, B)): giusta(n, t, c)
mar, glo, vib = lam('marimba'), lam('glocken'), lam('vibrafono')
for k, (chi, v) in enumerate([(A, .68), (A, .76), (C, .78), (B, .82), (A, .84), (B, .94)]):
    o = k * 32; tribu = k == 2
    for b, d, n in righe(chi, o):
        a, c = fond(n, 42), quinta(n, 42); N = stretto(n, 67, 3); N4 = sorted({*N, N[0] + 12})
        if not tribu: colpi('cellule', [(b + i * .5, .4, N4[(0, 2, 1, 3, 1, 2, 0, 2)[i % 8] % len(N4)], v * (.8 if i % 4 == 0 else .55), False) for i in range(int(d * 2))], mar, -.45, .8, .35); k and colpi('cellule', [(b + i * .5 + .25, .3, N4[(3, 1, 2, 0)[i % 4] % len(N4)] + 12, v * .42, False) for i in range(int(d * 2))], mar, .45, .6, .35)
        E = [(b, 1.4, a, v, False), (b + 1.5, .45, a, v * .7, False), (b + 2, 1.4, c, v * .85, False), (b + 3.5, .45, a, v * .7, False)] if k else [(b, 3.8, a, v, False)]; colpi('basso', E, cor, 0, 1.05, .15)
        if k in (3, 5): colpi('basso', [(x, y, m + 12, f * .7, s) for x, y, m, f, s in E], basel, 0, .6, .1); sezione(ST, 'archi', [(b, d, m, .66, False) for m in stretto(n, 66, 4)], 'archi', 0, 1., .9, 30 + int(b), .8)
        if k == 4: sezione(ST, 'archi', [(b, d, m, .56, False) for m in stretto(n, 64, 3)], 'archi', 0, 1., .9, 30 + int(b), .8)
        if k in (1, 4): colpi('pizzicato', [(b + i + .5, .4, m, v * .7, True) for i in range(int(d)) for m in N], piz('viole'), .3, .7, .4)
    if k == 0: batti(ST, 'legni', 'x.......o.......', lambda i: legno(1), o, 32, .5, .35, .5); batti(ST, 'shaker', '........x.-.x.-.', shaker, o + 16, 16, -.4, .5, .3)
    if k in (1, 2, 4): batti(ST, 'legni', 'X..x..x.o..x.x..', lambda i: legno(i % 3), o, 32, .5, .45, .4); batti(ST, 'shaker', 'XoxoXoxoXoxoXoxo', shaker, o, 32, -.45, .4, .2)
    if k in (1, 2, 3, 4, 5): batti(ST, 'tamburi', 'X.....x.X...x...' if k != 2 else 'X..x..X...x.X.x.', taiko['p'], o, 32, 0, .6 if k != 2 else .8, .3); batti(ST, 'tamburi', '..o.x..o..o.x.oo', conga['b'], o, 32, .3, .5, .3)
    if tribu: batti(ST, 'tamburi', 'X.......X.......', taiko['g'], o, 32, 0, .6, .35); batti(ST, 'tamburi', 'o.xoX.xoo.xoX.xx', conga['a'], o, 32, -.35, .5, .3); batti(ST, 'mani', '....X.......X.X.', lambda i: batt[i % 2], o, 32, .2, .6, .4)
    if k in (3, 5): batti(ST, 'rullante', '....X.......X..o', lambda i: rulla_[i % 2], o, 32, .1, .6, .3); batti(ST, 'piattini', 'x.o.x.o.x.o.x.o.', lambda i: char_[i % 3], o, 32, .4, .5, .1); batti(ST, 'tamburello', '..x...X...x...X.', tamburello, o, 32, -.5, .3, .3)
    for i in range(8): k not in (5,) and metti('tamburi', bt(o + 30 + i * .25), conga['b' if i % 2 else 'a'], -.2 + .05 * i, .16 + .05 * i, .3)
    if k in (1, 3, 4, 5): metti('piatti', bt(o), schianto_, .25, .5, .5)
colpi(T, leggi(MA, 0, .80), mar, -.05, 1., .45); colpi(T, leggi(MA, 0, .5), kalimba, .1, .6, .5)
fiati(T, leggi(MA, 32, .84), 'flauto', .05, 1., .6, 3); colpi(T, leggi(MA, 32, .66), mar, -.1, .6, .45)
fiati(T, leggi(MC, 64, .86), 'ney', -.1, 1., .7, 5); colpi(T, leggi(MC, 64, .7), mar, .1, .6, .45); fiati('risposte', leggi(RC, 64, .84), 'flauto', .4, 1., .8, 7); sezione(ST, 'voci', [e for b, d, m, v, s in leggi('A4/w | -/w | A4/w | -/w | A4/w | -/w | B4/w | B4/h* -/q', 64, .7) for e in ((b, d, m, v, s), (b, d, m - 12, v, s), (b, d, m - 5, v * .8, s))], 'ah', 0, 1., .9, 9, .7)
ST.arco(T, leggi(MB, 96, .86), .0, 1., .8, 11); sezione(ST, T, leggi(MB, 96, .66, -12), 'corno', -.1, .8, .7, 13, .2); fiati('risposte', leggi(CB, 96, .64, 12), 'flauto', .35, .8, .8, 15)
ST.arco(T, leggi(MA, 128, .84), .0, .9, .7, 17); fiati(T, leggi(MA, 128, .7), 'flauto', .1, .6, .6, 19); colpi(T, leggi(MA, 128, .66), vib, -.1, .6, .6); colpi('scintille', leggi(MA, 128, .45, 12), glo, .3, .5, .6)
ST.arco(T, leggi(MB, 160, .94), .0, 1., .8, 21); sezione(ST, T, leggi(MB, 160, .78, -12), 'tromba', .0, .8, .6, 23, .2); sezione(ST, 'voci', [e for b, d, m, v, s in leggi(CB, 160, .86) for e in ((b, d, m, v, s), (b, d, m - 12, v, s))], 'ah', 0, 1., .9, 25, .7); colpi('scintille', leggi(MB, 160, .5, 12), glo, .3, .5, .6)
if __name__ == '__main__': ST.esci(os.path.join(W, 'vita'), dict(melodia=-11, cellule=-18.5, basso=-18.5, archi=-18, pizzicato=-22, legni=-25, shaker=-27, tamburi=-20, mani=-25, rullante=-24, piattini=-28, tamburello=-27, piatti=-30, risposte=-16.5, voci=-17, scintille=-23), [-2.4, -1.2, -1, -.4, -.8, 0], 1.9, 5600, 1.9)
