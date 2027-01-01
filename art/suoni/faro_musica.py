"""Il brano del Faro: "Vento di levante", re misolidio, danza di scogliera a 114: zufolo, violino di paese, chitarra di metallo, bodhran, bordone di cornamusa; al centro l'aria larga dei marinai, corno e coro.
Melodia e armonia nostre, suoni fatti tutti da qui. python faro_musica.py cartella -> faro.wav, faro.mp3"""
from mondo import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Banda(114., 40, .53); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia'
A = ['D5', 'D', 'C', 'G', 'D5', 'D', ('C', 'G'), 'D5']; B = ['Bm7', 'A', 'G', 'D', 'Bm7', 'A', ('G', 'A'), 'D5']; C = ['G', 'D/F#', 'Em7', 'Bm7', 'G', 'D/F#', ('Em7', 'A7s'), 'D']
MA = 'D5/s F#5/s A5/s F#5/s D6/e A5/e B5/s A5/s F#5/s A5/s D5/q | F#5/s G5/s A5/s F#5/s E5/e D5/e E5/s F#5/s E5/s D5/s B4/e A4/e | C5/s E5/s G5/s E5/s C6/e G5/e A5/s G5/s E5/s G5/s C5/q | D5/s E5/s G5/s B5/s A5/e G5/e B5/s A5/s G5/s E5/s D5/q | D5/s F#5/s A5/s F#5/s D6/e A5/e B5/s A5/s F#5/s A5/s D5/q | F#5/s A5/s D6/s E6/s F#6/e D6/e E6/s D6/s B5/s A5/s F#5/e A5/e | G5/s E5/s C5/s E5/s G5/e C6/e B5/s A5/s G5/s B5/s A5/e G5/e | F#5/s E5/s D5/s E5/s D5/e. A4/e D5/q. -/q'
MB = 'D6/e B5/s D6/s F#6/e D6/e B5/s C#6/s D6/s B5/s F#5/q | C#6/e A5/s C#6/s E6/e C#6/e A5/s B5/s C#6/s A5/s E5/q | B5/e G5/s B5/s D6/e B5/e G5/s A5/s B5/s G5/s D5/q | A5/s B5/s A5/s F#5/s D5/e F#5/e A5/h | D6/e B5/s D6/s F#6/e D6/e B5/s C#6/s D6/s B5/s F#5/q | C#6/e A5/s C#6/s E6/e C#6/e A5/s B5/s C#6/s A5/s E5/q | B5/s A5/s G5/s B5/s D6/e B5/e C#6/s B5/s A5/s C#6/s E6/q | D6/e. A5/e. F#5/e. A5/e. D6/q> -/q'
MC = 'B4/h* A4/e G4/e | A4/h F#4/q D4/q | E4/h* F#4/e G4/e | F#4/h* -/q | B4/h D5/q B4/q | A4/h* F#4/q | G4/q F#4/q E4/q A4/q | D4/h* -/q'
ZC = '-/w | -/h A5/s B5/s D6/e F#6/q | -/w | -/h B5/s C#6/s D6/e F#6/q | -/w | -/h A5/s D6/s E6/e F#6/q | -/w | -/q A5/s B5/s C#6/s D6/s E6/s F#6/s E6/s D6/s B5/s A5/s F#5/s E5/s'
for n, t, c in (('A', MA, A), ('B', MB, B), ('C', MC, C), ('zufolo', ZC, C)): giusta(n, t, c)
for k, (chi, v) in enumerate([(A, .70), (A, .80), (B, .84), (C, .72), (B, .92)]):
    o = k * 32; aria = k == 3
    for b, d, n in righe(chi, o):
        a, c = fond(n, 42), quinta(n, 42); N = sorted({a + 12, c + 12, *stretto(n, 64, 3)})
        colpi('basso', [(b, d * .5 * .95, a, v, False), (b + d / 2, d * .5 * .9, c if d == 4 else a, v * .85, False)] if aria else [(b + i, .8, a if i % 2 == 0 else c, v * (.95 if i % 2 == 0 else .8), False) for i in range(int(d))], cor, 0, 1.05, .12)
        if aria: colpi('arpeggio', [(b + i * .5, .8, N[(0, 2, 3, 4, 3, 2, 3, 1)[i % 8] % len(N)], .62, False) for i in range(int(d * 2))], chit, -.35, .7, .5); sezione(ST, 'archi', [(b, d, m, .6, False) for m in stretto(n, 66, 3)], 'archi', 0, 1., .8, 40 + int(b), .7)
        else: pennata(ST, 'chitarra', [(b + i * .5, .42 if i % 2 == 0 else .3, N, v * (.9, .45, .7, .55)[i % 4], i % 2 == 0) for i in range(int(d * 2))], meta_, -.42, .55, .25, .009)
    if not aria:
        batti(ST, 'bodhran', 'X.o.x.o.X.o.x.ox', bodhran['d'], o, 32, .05, .8, .15); batti(ST, 'bodhran', '..-x..-x..-x.x.-', bodhran['t'], o, 32, .15, .55, .2)
        [fiati('bordone', [(o + 8 * j, 7.9, m, .5, False) for j in range(4)], 'pive', p, .8, .4, 50 + k + m) for m, p in ((50, -.15), (57, .15)) if k != 2]
    if k in (1, 2, 4): batti(ST, 'tamburello', '..x...X...x...Xo', tamburello, o, 32, .5, .3, .25)
    if k in (2, 4): batti(ST, 'mani', '....X.......X...', batt[0], o, 32, -.25, .5, .35); batti(ST, 'grancassa', 'X.......X.......', taiko['p'], o, 32, 0, .5, .2)
    if aria: batti(ST, 'grancassa', 'X...............', taiko['g'], o, 32, 0, .6, .4); batti(ST, 'bodhran', 'o...-...x...-.-.', bodhran['d'], o, 32, .05, .6, .25)
    for i in range(8): metti('bodhran', bt(o + 30 + i * .25), bodhran['t' if i % 2 else 'd'], .1, .3 + .06 * i, .2)
    if k in (1, 2, 4): metti('piatti', bt(o), schianto_, .3, .35, .4)
fiati(T, leggi(MA, 0, .82), 'zufolo', -.05, 1., .5, 1)
fiati(T, leggi(MA, 32, .80), 'zufolo', -.12, .8, .5, 2); coppia(ST, T, leggi(MA, 32, .80), 'violino', .15, .9, .45, 3, .03, .10)
coppia(ST, T, leggi(MB, 64, .84), 'violino', .10, 1., .45, 5, .03, .10); fiati(T, leggi(MB, 64, .7), 'zufolo', -.15, .6, .5, 7); coppia(ST, 'seconda', [(b, d, m - (3 if m % 12 in (2, 9, 6) else 4 if m % 12 in (1, 11, 4) else 5), v, s) for b, d, m, v, s in leggi(MB, 64, .7)], 'violino', -.35, 1., .45, 9, .02, .08)
fiati(T, leggi(MC, 96, .80, 12), 'corno', .0, .9, .8, 11); sezione(ST, T, [e for b, d, m, v, s in leggi(MC, 96, .72) for e in ((b, d, m, v, s), (b, d, m + 12, v * .7, s))], 'ah', 0, .9, .8, 13, .5); fiati('zufolo', leggi(ZC, 96, .7), 'zufolo', .25, .8, .8, 17)
coppia(ST, T, leggi(MB, 128, .88), 'violino', .10, 1., .45, 19, .03, .10); fiati(T, leggi(MB, 128, .84), 'zufolo', -.15, .8, .5, 21); coppia(ST, 'seconda', [(b, d, m - (3 if m % 12 in (2, 9, 6) else 4 if m % 12 in (1, 11, 4) else 5), v, s) for b, d, m, v, s in leggi(MB, 128, .74)], 'violino', -.35, 1., .45, 23, .02, .08); fiati('bordone', leggi(MB, 128, .6, -12), 'pive', .3, .5, .4, 25)
if __name__ == '__main__': ST.esci(os.path.join(W, 'faro'), dict(melodia=-11, seconda=-19, zufolo=-18, basso=-18, chitarra=-17, arpeggio=-18, archi=-18, bordone=-25, bodhran=-20, tamburello=-26, mani=-26, grancassa=-25, piatti=-30), [-1.4, -.6, -.6, -1.4, 0], 1.6, 5600, 1.9)
