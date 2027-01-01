"""Il brano dell'Isola: "Barili d'argento", fa maggiore, calypso a 116: steel pan, ukulele, basso, conga, guiro, campanaccio, ottoni e voci; al centro i tamburi da soli con lo steel pan che chiama.
Melodia e armonia nostre, suoni fatti tutti da qui. python isola_musica.py cartella -> isola.wav, isola.mp3"""
from mondo import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Banda(116., 40, .54); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia'
A = ['F6', 'Dm7', 'Gm7', 'C7', 'F6', 'Bb6', ('Gm7', 'C7'), 'F6']; B = ['Bb', 'C7', 'Am7', 'Dm7', 'Gm7', 'C7', 'F', 'F7']; C = ['Dm7', 'G7', 'Dm7', 'G7', 'Gm7', 'C7', 'F', 'C7']
MA = 'C5/e F5/e -/e A5/e -/e G5/e F5/e A5/e | -/e G5/e F5/e D5/q F5/e D5/q | D5/e G5/e -/e Bb5/e -/e A5/e G5/e Bb5/e | -/e A5/e G5/e E5/q G5/e C5/q | C5/e F5/e -/e A5/e -/e C6/e A5/e C6/e | -/e D6/e C6/e Bb5/q A5/e G5/e F5/e | G5/e Bb5/e G5/e D5/e E5/e G5/e Bb5/e A5/e | F5/e. -/e C5/e F5/e.> -/h'
MB = 'D6/q* C6/e Bb5/q F5/q | E5/e G5/e Bb5/e C6/q* -/q | C6/q* Bb5/e A5/q E5/q | F5/e A5/e C6/e D6/q* -/q | Bb5/q* A5/e G5/q D5/q | G5/e A5/e Bb5/e E6/q* C6/q | A5/e. C6/e F6/q* C6/e A5/q | Eb6/e. C6/e A5/e F5/e -/h'
MC = 'D5/e F5/s G5/s A5/e F5/e -/h | -/h B5/e A5/e G5/e F5/e | D5/e F5/s G5/s A5/e C6/e -/h | -/h D6/e B5/e G5/e F5/e | Bb5/s Bb5/s Bb5/e. G5/e D5/e -/e G5/e Bb5/e A5/e | G5/s G5/s G5/e. E5/e C5/e -/e E5/e G5/e Bb5/e | A5/e C6/e F6/e. -/e C6/e A5/e F5/q | E5/e G5/e Bb5/e C6/e E6/q> -/q'
RA = '-/w | -/h -/e A5/e. C6/e. D6/e.> | -/w | -/h -/e E5/e. G5/e. Bb5/e.> | -/w | -/h -/e D6/e. Bb5/e. D6/e.> | -/w | -/h A5/e. C6/e. F6/q>'
RC = '-/h D6/e. C6/e. A5/q> | -/w | -/h D6/e. F6/e. D6/q> | -/w | -/w | -/w | -/w | -/h -/q G5/s A5/s Bb5/s B5/s'
CO = 'D5/h F5/h | E5/h G5/h | E5/h C5/h | D5/h F5/h | D5/h Bb4/h | E5/h Bb4/h | C5/h A4/h | A4/h C5/h'
for n, t, c in (('A', MA, A), ('B', MB, B), ('C', MC, C), ('ottoni A', RA, A), ('coro', CO, B)): giusta(n, t, c)
for k, (chi, v) in enumerate([(A, .72), (A, .80), (B, .78), (C, .80), (A, .90)]):
    o = k * 32; soli = k == 3
    for b, d, n in righe(chi, o):
        a, c, t3 = fond(n, 41), quinta(n, 41), terza(n, 41); E = [(b, .9, a, v, False), (b + 1.5, .45, c, v * .85, False)] + ([(b + 2.5, .45, a + 12 if a < 41 else a, v * .8, False), (b + 3, .8, c, v * .9, False)] if d == 4 else []); colpi('basso', E, basel if not soli else basel, 0, 1., .08); N = stretto(n, 65, 4)
        pennata(ST, 'ukulele', [(b + x + .5, .3, N, v * (.8 if x % 2 else .66), x % 2 == 0) for x in range(int(d))], uke, -.45, .7, .25, .007)
        if not soli: pennata(ST, 'ukulele', [(b + x + .25, .12, N, v * .35, False) for x in range(1, int(d), 2)], uke, -.45, .7, .25, .005); colpi('marimba', [(b + x, .4, N[(i * 2) % len(N)], v * .7, False) for i, x in enumerate((0, .75, 1.5, 2.25, 3, 3.5)) if x < d], lam('marimba'), .45, .7, .35)
    batti(ST, 'guiro', 'X..x..x.X..x..x.', guiro, o, 32, .5, .24, .2); batti(ST, 'shaker', 'XoxoXoxoXoxoXoxx', shaker, o, 32, .45, .34, .15); batti(ST, 'cassa', 'X.....x.X.......', cassab, o, 32, 0, .8, .05)
    batti(ST, 'conga', '..x...X...x.....', conga['c'], o, 32, -.3, .5, .25); batti(ST, 'conga', '.............X.X', conga['a'], o, 32, -.3, .55, .25); batti(ST, 'conga', 'o..-o..-o.....o.', conga['m'], o, 32, -.3, .4, .2)
    if k in (1, 4, 3): batti(ST, 'campanaccio', 'X...x.x.X...x.x.', campanaccio, o, 32, -.6, .2, .25)
    if k in (1, 2, 4): batti(ST, 'rullante', '......X.......X.', rulla_[0], o, 32, .1, .5, .25)
    if soli: batti(ST, 'bongo', 'X.xoX.xoXoxxX.xo', lambda i: bongo['a' if i % 4 != 2 else 'b'], o, 32, .35, .6, .3); batti(ST, 'agogo', 'X..x..x.........', agogo[1], o, 32, .6, .4, .3); batti(ST, 'agogo', '..........X.X...', agogo[0], o, 32, .6, .4, .3); batti(ST, 'mani', '....X.......X...', batt[0], o, 32, .15, .6, .35)
    for i, x in enumerate((2, 2.25, 2.5, 2.75, 3, 3.5)): metti('giro', bt(o + 28 + x), conga['a' if i % 2 else 'b'], -.1, .3 + .06 * i, .3)
    if k in (1, 2, 4): metti('piatti', bt(o), schianto_, .3, .4, .35)
def doppio(E, tr): return [(b, d, m - tr[(m - 5) % 12], v * .8, s) for b, d, m, v, s in E] # la seconda voce sotto, in terze e quarte della scala di fa
SOTTO = {0: 5, 2: 4, 4: 4, 5: 3, 7: 3, 9: 4, 11: 3, 10: 3, 1: 3, 3: 3, 6: 3, 8: 3}
colpi(T, leggi(MA, 0, .82), pan_, -.05, 1., .45); colpi(T, leggi(MA, 32, .86), pan_, -.10, 1., .45); colpi(T, doppio(leggi(MA, 32, .8), SOTTO), pan_, .25, .6, .45); sezione(ST, 'ottoni', [e for b, d, m, v, s in leggi(RA, 32, .78) for e in ((b, d, m, v, s), (b, d, m - 12, v * .8, s))], 'tromba', .3, 1., .5, 11, .3)
colpi(T, leggi(MB, 64, .84), pan_, -.05, .8, .5); coppia(ST, T, leggi(MB, 64, .74), 'flauto', .05, .8, .55, 13, .03, .12); sezione(ST, 'voci', [e for b, d, m, v, s in leggi(CO, 64, .7) for e in ((b, d, m, v, s), (b, d, m - 12, v, s))], 'ah', 0, 1., .7, 17, .6)
colpi(T, leggi(MC, 96, .88), pan_, -.05, 1., .5); sezione(ST, 'ottoni', [e for b, d, m, v, s in leggi(RC, 96, .8) for e in ((b, d, m, v, s), (b, d, m - 12, v * .8, s))], 'tromba', .3, 1., .5, 19, .3)
colpi(T, leggi(MA, 128, .90), pan_, -.05, 1., .45); colpi(T, doppio(leggi(MA, 128, .84), SOTTO), pan_, .25, .6, .45); sezione(ST, T, leggi(MA, 128, .6, -12), 'trombone', .1, .5, .5, 23, .2); sezione(ST, 'ottoni', [e for b, d, m, v, s in leggi(RA, 128, .84) for e in ((b, d, m, v, s), (b, d, m - 12, v * .8, s))], 'tromba', .3, 1., .5, 29, .3); fiati('ottavino', leggi(MA, 128, .5, 12), 'flauto', .2, .6, .5, 31)
if __name__ == '__main__': ST.esci(os.path.join(W, 'isola'), dict(melodia=-11, ottavino=-22, basso=-16.5, ukulele=-18.5, marimba=-20, ottoni=-16.5, voci=-18, guiro=-27, shaker=-27, cassa=-24, conga=-20, campanaccio=-28, rullante=-26, bongo=-20, agogo=-24, mani=-25, giro=-23, piatti=-30), [-1.4, -.6, -1, -.8, 0], 1.3, 5600, 1.7)
