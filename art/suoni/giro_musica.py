"""Il brano del Gran Tour: "Pulli in viaggio", il tema del gioco, 132: fischio, ukulele, battiti di mani, fisarmonica, ottoni. Melodia e armonia nostre (pulli_tema.py), suoni fatti tutti da qui.
python giro_musica.py cartella -> giro.wav, giro.mp3"""
from mondo import *
from pulli_tema import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Banda(132., 48, .5); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia'; glo, mar = lam('glocken'), lam('marimba')
for n, t, c in CANTO: giusta(n, t, c)
for k, (chi, v) in enumerate([(A1, .70), (A2, .80), (B, .80), (A2, .84), (C, .80), (A2, .94)]):
    o = k * 32; batte = k == 4
    for b, d, n in righe(chi, o):
        a, c = fond(n, 42), quinta(n, 42); N = stretto(n, 64, 4); NU = sorted({*stretto(n, 69, 3), stretto(n, 69, 3)[0] + 12})
        E = [(b + i, .8, a if i % 2 == 0 else c, v * (.95 if i % 2 == 0 else .8), False) for i in range(int(d))] if k != 2 else [(b, 1.4, a, v, False), (b + 1.5, .45, a, v * .7, False)] + ([(b + 2, 1.4, c, v * .85, False), (b + 3.5, .45, a, v * .7, False)] if d == 4 else [])
        colpi('basso', E, cor if k in (0, 4) else basel, 0, 1., .1)
        pennata(ST, 'ukulele', [(b + i * .5, .3, NU, v * (.85, .4, .75, .55)[i % 4], i % 2 == 0) for i in range(int(d * 2))], uke, -.42, .6, .25, .007)
        if k in (1, 2, 3, 5): pennata(ST, 'chitarra', [(b + i * .5, .4, sorted({a + 12, c + 12, *N}), v * (.8, .35, .7, .5)[i % 4], i % 2 == 0) for i in range(int(d * 2))], meta_, .45, .45, .25, .009)
        if k in (2,): sezione(ST, 'archi', [(b, d, m, .6, False) for m in stretto(n, 66, 4)[:3]], 'archi', 0, 1., .8, 30 + int(b), .7)
        if k in (3, 5): fisa(ST, 'mantice', [(b + i + .5, .35, m, v * .6, True) for i in range(int(d)) for m in N[-3:]], .35, .6, .35, 40 + int(b) % 9)
    batti(ST, 'mani', '....X.......X...' if not batte else '....X..X....X.X.', lambda i: batt[i % 2], o, 32, .15, .6, .35); batti(ST, 'cassa', 'X.......X.......' if k == 0 else 'X...X...X...X...', cassab, o, 32, 0, .8, .08)
    if k: batti(ST, 'rullante', '..x...x...x...xo' if k != 2 else '....X.......X..o', lambda i: bordo_ if k != 2 else rulla_[0], o, 32, -.1, .5, .25); batti(ST, 'tamburello', 'x.o.X.o.x.o.X.oo', tamburello, o, 32, .5, .32, .25)
    batti(ST, 'shaker', 'XoxoXoxo', shaker, o, 32, -.5, .36, .15)
    if batte: batti(ST, 'tamburi', 'X..x..X.X..x..xx', taiko['p'], o, 32, 0, .6, .3); batti(ST, 'agogo', 'x..o..x.x..o..x.', agogo[1], o, 32, .55, .3, .35)
    for i, x in enumerate((2, 2.25, 2.5, 3, 3.25, 3.5, 3.75)): metti('giro', bt(o + 28 + x), rulla_[i % 2], -.1 + .04 * i, .22 + .06 * i, .25)
    if k in (1, 2, 3, 5): metti('piatti', bt(o), schianto_, .25, .5, .4)
coppia(ST, T, leggi(M1, 0, .82), 'fischio', .0, 1., .6, 1, .02, .05)
coppia(ST, T, leggi(M2, 32, .86), 'fischio', .0, 1., .6, 3, .02, .05); colpi(T, leggi(M2, 32, .6), glo, .2, .35, .55); colpi('risposte', leggi(RA, 32, .74), mar, -.35, .9, .45)
fisa(ST, T, leggi(MB, 64, .84), .05, 1., .5, 5); ST.arco(T, leggi(MB, 64, .6), .0, .5, .7, 9); fiati('contro', leggi(CB, 64, .7), 'corno', -.3, .9, .7, 11)
coppia(ST, T, leggi(M2, 96, .86), 'fischio', .0, 1., .6, 13, .02, .05); fiati(T, leggi(M2, 96, .76, -12), 'clarinetto', -.1, .7, .5, 15); sezione(ST, 'ottoni', [e for b, d, m, v, s in leggi(RA, 96, .8) for e in ((b, d, m, v, True), (b, d, m - 12, v * .8, True))], 'tromba', .3, 1., .5, 17, .3)
fisa(ST, T, leggi(MC, 128, .88), .05, 1., .45, 19); colpi(T, leggi(MC, 128, .8), mar, -.15, .6, .4); coppia(ST, 'risposte', leggi(RC, 128, .86), 'fischio', .25, 1., .7, 21, .02, .05); sezione(ST, 'voci', [(128 + 4 * j + x, .4, m, .85, True) for j in range(8) for x in (3.,) for m in (57, 61, 64, 69)], 'ah', 0, 1., .7, 23, .8)
coppia(ST, T, leggi(M2, 160, .92), 'fischio', .0, .9, .6, 25, .02, .05); sezione(ST, T, leggi(M2, 160, .84, -12), 'tromba', .0, .8, .5, 27, .2); colpi(T, leggi(M2, 160, .6), glo, .2, .3, .55); sezione(ST, 'ottoni', [e for b, d, m, v, s in leggi(RA, 160, .86) for e in ((b, d, m - 12, v, True), (b, d, m - 5, v * .8, True))], 'trombone', .3, 1., .5, 29, .3)
if __name__ == '__main__': ST.esci(os.path.join(W, 'giro'), dict(melodia=-11, basso=-17.5, ukulele=-19, chitarra=-21, archi=-19, mantice=-20, mani=-22, cassa=-23, rullante=-25, tamburello=-26, shaker=-28, tamburi=-22, agogo=-27, giro=-25, piatti=-30, risposte=-16.5, contro=-19, ottoni=-17.5, voci=-20), [-1.8, -1, -.8, -.5, -.8, 0], 1.5, 5600, 1.8)
