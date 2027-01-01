"""Il brano della Neve: "Cioccolata calda", sol maggiore, 130: celesta, campanellini, archi pizzicati, flauto, sonagli da slitta; la parte larga del paesaggio bianco con gli archi e il corno;
la marcetta dei pinguini, clarinetto e fagotto. Melodia e armonia nostre, suoni fatti tutti da qui. python neve_musica.py cartella -> neve.wav, neve.mp3"""
from mondo import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Banda(130., 48, .54); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia'
A = ['G6', 'Em7', 'Am7', 'D7', 'G6', 'Bm7', ('CM7', 'D7'), 'G6']; B = ['CM7', 'D7', 'Bm7', 'Em7', 'CM7', 'D7', 'GM7', 'G7']; C = ['G6', 'G6', 'Am7', 'D7', 'G6', 'E7', 'Am7', 'D7']
MA = 'D5/e. G5/e. B5/q A5/s B5/s A5/e G5/e E5/e | D5/e. E5/e. G5/q* B4/e D5/q | E5/e. A5/e. C6/q B5/s C6/s B5/e A5/e G5/e | F#5/e. G5/e. A5/q* D5/e F#5/q | D5/e. G5/e. B5/q A5/s B5/s A5/e G5/e B5/e | D6/e. E6/e. D6/q* B5/e F#5/q | E5/s G5/s C6/e B5/e A5/e F#5/s A5/s C6/e A5/e F#5/e | G5/e. D5/e. G5/e.> -/e -/h'
MB = 'E6/h* D6/e C6/e | D6/h A5/h | D6/h* B5/e A5/e | B5/h G5/h | C6/q* D6/e E6/q G6/q | F#6/q* E6/e D6/q C6/q | B5/h D6/q B5/q | F6/q* D6/e B5/q G5/q'
MC = 'G4/e. B4/e. D5/e. E5/e. D5/e B4/e G4/q | -/w | A4/e. C5/e. E5/e. F#5/e. E5/e C5/e A4/q | -/w | B4/e. D5/e. G5/e. B5/e. A5/e G5/e E5/q | -/w | A5/e. C6/e. A5/e. E5/e. C5/e E5/e A5/q | F#5/s G5/s A5/s B5/s C6/e A5/e D6/q> -/q'
RC = '-/w | -/h D6/s E6/s D6/e B5/q | -/w | -/h F#6/s G6/s F#6/e D6/q | -/w | -/h G#5/s A5/s G#5/e E5/q | -/w | -/w'
CA = 'B4/h G4/h | B4/h G4/h | C5/h E5/h | D5/h C5/h | B4/h D5/h | D5/h B4/h | E5/h C5/h | B4/h* -/q'
CB = 'G4/q B4/q E5/h | F#5/q E5/q D5/h | F#4/q A4/q D5/h | G4/q B4/q E5/h | E4/q G4/q C5/h | A4/q C5/q F#5/h | G4/q B4/q D5/h | F4/q G4/q B4/h'
for n, t, c in (('A', MA, A), ('B', MB, B), ('C', MC, C), ('risposte', RC, C), ('contro A', CA, A), ('corno B', CB, B)): giusta(n, t, c)
cel, glo, xil = lam('celesta'), lam('glocken'), lam('xilofono')
for k, (chi, v) in enumerate([(A, .68), (A, .76), (B, .76), (C, .72), (A, .80), (B, .88)]):
    o = k * 32; largo = k in (2, 5); marcia = k == 3
    for b, d, n in righe(chi, o):
        a, c = fond(n, 42), quinta(n, 42); N = stretto(n, 64, 4)
        colpi('basso', [(b + i * 2, .85 if not largo else 1.6, a if i % 2 == 0 else c, v, False) for i in range(int(d / 2))], cor, 0, 1.05, .15); colpi('celli', [(b + i * 2, .8, (a if i % 2 == 0 else c) + 12, v * .9, True) for i in range(int(d / 2))], piz('celli'), .2, .8, .4)
        colpi('pizzicato', [(b + i + .5, .4, m, v * .75, True) for i in range(int(d)) for m in N[-3:]], piz('viole'), -.3, .7, .4)
        if largo: sezione(ST, 'archi', [(b, d, m, .66, False) for m in stretto(n, 67, 4)], 'archi', 0, 1., .9, 30 + int(b), .8); colpi('scintille', [(b + i * .5, .5, stretto(n, 81, 4)[(i * 3) % 4], .5 + .2 * (i % 4 == 0), False) for i in range(int(d * 2))], cel, .45, .6, .7)
        elif not marcia: colpi('scintille', [(b + i * .5 + .25, .3, stretto(n, 79, 4)[(i * 2 + 1) % 4], .42, False) for i in range(int(d * 2)) if i % 4 in (1, 3)], glo, .5, .4, .6)
    for j in range(64): metti('sonagli', bt(o + j * .5), sonagli(j), .4, (.5, .22, .36, .22)[j % 4], .35)
    batti(ST, 'legno', 'x...o...x...o.o.' if not marcia else 'X.o.x.o.X.o.x.ox', lambda i: legno(i // 2), o, 32, -.5, .4, .35); batti(ST, 'rullante', '....o.......o..-' if not marcia else 'x.--x.--x.--xoxo', lambda i: bordo_ if not marcia else rulla_[i % 2], o, 32, .1, .4, .3); batti(ST, 'cassa', 'X.......X.......', cassab, o, 32, 0, .6, .1)
    if k in (1, 4, 5): batti(ST, 'triangolo', '........x.......', triangolo(1), o, 32, .6, .4, .5)
    if largo: metti('piatti', bt(o), schianto_, .2, .4, .5); metti('piatti', bt(o + 16), schianto_, -.2, .25, .5); batti(ST, 'timpano', 'X.......o.......', timpano(43, .8), o, 32, 0, .5, .4)
    if k in (1, 4): [metti('rullo', bt(o + 28 + i * .25), rulla_[i % 2], .05, .08 + .018 * i, .35) for i in range(16)]
colpi(T, leggi(MA, 0, .82), cel, -.05, 1., .55); colpi(T, leggi(MA, 0, .55), glo, .1, .4, .6)
colpi(T, leggi(MA, 32, .80), cel, -.10, .8, .55); fiati(T, leggi(MA, 32, .82), 'flauto', .12, 1., .55, 3); fiati('contro', leggi(CA, 32, .6), 'clarinetto', -.35, .8, .55, 5)
ST.arco(T, leggi(MB, 64, .80), .05, 1., .8, 7); fiati(T, leggi(MB, 64, .62), 'flauto', .1, .5, .8, 9); fiati('contro', leggi(CB, 64, .76), 'corno', -.25, 1., .8, 11)
fiati(T, leggi(MC, 96, .86), 'clarinetto', .05, 1., .45, 13); fiati(T, leggi(MC, 96, .80, -12), 'fagotto', -.15, .9, .45, 15); colpi(T, leggi(RC, 96, .84), cel, .3, 1., .6); colpi('scintille', leggi(MC, 96, .5, 12), xil, .2, .5, .4)
colpi(T, leggi(MA, 128, .82), cel, -.10, .8, .55); fiati(T, leggi(MA, 128, .84), 'flauto', .12, .9, .55, 17); ST.arco(T, leggi(MA, 128, .6), .0, .5, .6, 19); fiati('contro', leggi(CA, 128, .7), 'corno', -.35, .9, .6, 21)
ST.arco(T, leggi(MB, 160, .90), .05, 1., .8, 23); ST.arco(T, leggi(MB, 160, .74, -12), -.15, .7, .8, 25); fiati(T, leggi(MB, 160, .7), 'flauto', .1, .5, .8, 27); fiati('contro', leggi(CB, 160, .84), 'corno', -.25, 1., .8, 29); fiati('contro', leggi(CB, 160, .7, 12), 'tromba', .3, .5, .7, 31)
if __name__ == '__main__': ST.esci(os.path.join(W, 'neve'), dict(melodia=-11, contro=-18, basso=-19, celli=-20, pizzicato=-19, archi=-18, scintille=-21, sonagli=-25, legno=-27, rullante=-27, cassa=-27, triangolo=-29, piatti=-30, timpano=-26, rullo=-28), [-1.6, -1, -.4, -1.4, -.8, 0], 1.8, 5600, 2.0)
