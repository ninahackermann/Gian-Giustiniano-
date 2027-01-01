"""Il brano della Citta': "Notte al neon", fa maggiore e re minore, 120 battute: basso elettrico che cammina sulle ottave, piano elettrico, chitarra corta, cassa in quattro, battiti di mani, ottoni;
la melodia e' del sassofono e di una voce sintetica. Melodia e armonia nostre, suoni fatti tutti da qui. python citta_musica.py cartella -> citta_notte.wav, citta_notte.mp3"""
from mondo import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Banda(120., 48, .5); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia'; elettrici(globals())
A = ['BbM7', 'A7', 'Dm9', ('Cm9', 'F7'), 'BbM7', ('Eh', 'A7'), 'Dm9', 'D7']; B = ['Gm9', 'C13', 'FM9', 'Dm7', 'Gm9', 'A7', 'Dm9', ('Cm9', 'F7')]; C = ['Dm7', 'Dm7', 'G13', 'G13', 'Dm7', 'Dm7', 'Em7', 'A7b9']
MA = 'D5/e F5/e A5/e G5/q F5/e D5/q | E5/e* G5/s C#5/q* A4/e -/q | F5/e E5/e D5/e C5/q D5/e A4/q | -/e Eb5/e D5/e C5/e A4/q C5/q | D5/e F5/e A5/e Bb5/q A5/e F5/q | G5/e* F5/s E5/q C#5/e* E5/s G5/q | F5/h* E5/e D5/e | F#5/e A5/e C6/q -/h'
MB = 'Bb5/q* A5/e G5/q D5/q | E5/q* D5/e C5/q E5/q | A5/q* G5/e E5/q C5/q | F5/q A5/q D6/h | Bb5/q* C6/e D6/q Bb5/q | A5/q C#6/q E6/q G6/q | F6/q* E6/e D6/q A5/q | G5/e F5/e Eb5/e D5/e C5/q A4/q'
MC = '-/w | D5/s F5/s G5/e Ab5/s G5/s F5/e D5/q -/q | -/w | B4/s D5/s F5/e E5/s D5/s B4/e A4/q -/q | -/w | A5/e C6/e A5/s G5/s F5/e D5/q F5/q | G5/q E5/q B4/q D5/q | C#5/e E5/e G5/e Bb5/e A5/h'
RB = '-/q* D6/e. -/e D6/e.> -/q | -/q* C6/e. -/e C6/e.> -/q | -/q* C6/e. -/e E6/e.> -/q | -/h A5/e. C6/e. D6/q> | -/q* D6/e. -/e F6/e.> -/q | -/q* C#6/e. -/e E6/e.> -/q | -/q* D6/e. -/e F6/e.> -/q | -/h C6/s D6/s Eb6/e F6/q>'
for n, t, c in (('A', MA, A), ('B', MB, B), ('C', MC, C), ('risposte', RB, B)): giusta(n, t, c)
for k, (chi, v) in enumerate([(A, .72), (A, .78), (B, .84), (C, .74), (A, .80), (B, .90)]):
    o = k * 32; pieno = k in (2, 5)
    for b, d, n in righe(chi, o):
        r, c = fond(n, 41), quinta(n, 41); E = [(b, .45, r, v, False), (b + .75, .22, r, v * .7, False), (b + 1.5, .40, r + 12, v * .85, False)]
        if d == 4: E += [(b + 2, .45, r, v * .95, False), (b + 2.75, .22, c, v * .75, False), (b + 3.25, .22, r + 12, v * .7, False), (b + 3.5, .40, c, v * .8, False)]
        colpi('basso', E, basel, 0, 1., .05); N = stretto(n, 62, 5)
        for x, q, f in ((0, 1.3, .62), (1.75, .5, .5), (2.5, .9, .58)) if d == 4 else ((0, .9, .6), (1.5, .4, .5)): colpi('tasti', [(b + x, q, m, v * f, False) for m in N], rodes, -.25, .8, .4)
        H = stretto(n, 74, 4)[-2:] # la chitarra corta, che gratta
        for i, x in enumerate('x..x.xo.x..xo.x.'):
            if x != '.' and i * .25 < d: colpi('chitarra', [(b + i * .25, .11 if x == 'x' else .05, m, v * (.75 if x == 'x' else .4), False) for m in H], ele, .55, .6, .25)
        if k != 3: [metti('tastiere', bt(b), tastiera(m, .34 if not pieno else .46, d * Q * .98, i), -.5 + .5 * i, .5, .7) for i, m in enumerate(stretto(n, 66, 4)[:3])]
    batti(ST, 'cassa', 'X...X...X...X...', cassab, o, 32, 0, 1., .03); batti(ST, 'rullante', '....X.......X...' if k != 3 else '....X.......X..o', rulla_[0], o, 32, 0, .8, .25); batti(ST, 'mani', '....X.......X...', batt[0], o, 32, .1, .5, .35)
    batti(ST, 'piattini', 'x-X-x-X-x-X-x-Xo', lambda i: char_[i % 3], o, 32, .35, .34, .08)
    if pieno: batti(ST, 'piattini', '..x...x...x...x.', chara, o, 32, .35, .20, .1); batti(ST, 'tamburello', 'x.xXx.xXx.xXx.xX', tamburello, o, 32, -.4, .2, .2)
    if k in (3, 4): batti(ST, 'conga', 'o.-oX.-.o.-.X.x.', conga['m'], o, 32, -.35, .4, .2); batti(ST, 'conga', '............a.a.'.replace('a', 'X'), conga['a'], o, 32, -.35, .5, .2); batti(ST, 'conga', '....X...........', conga['c'], o, 32, -.35, .5, .2)
    if k in (0, 2, 5): metti('schianto', bt(o), schianto_, .25, .5, .4)
    for i, x in enumerate((2, 2.25, 2.5, 3, 3.25, 3.5, 3.75)): metti('giro', bt(o + 28 + x), rulla_[i % 2], -.1 + .05 * i, .30 + .06 * i, .25)
coppia(ST, T, leggi(MA, 0, .78), 'sax', .0, 1., .5, 1, .03, .10); coppia(ST, T, leggi(MA, 32, .84), 'sax', .0, 1., .5, 5, .03, .10); guida('alto', leggi(MA, 32, .55, 12), .1, .5, .6, 9)
guida(T, leggi(MB, 64, .82), 0, .9, .5, 13); coppia(ST, T, leggi(MB, 64, .72, -12), 'sax', .0, .7, .5, 17, .03, .15); coppia(ST, T, leggi(MC, 96, .86), 'sax', .0, 1., .5, 21, .03, .10); colpi('gocce', leggi(MC, 98, .7, 12), goccia, .5, .7, .6)
coppia(ST, T, leggi(MA, 128, .84), 'sax', .0, .9, .5, 25, .03, .10); guida(T, leggi(MA, 128, .6, 12), .0, .45, .6, 29); guida(T, leggi(MB, 160, .88), 0, .9, .5, 33); coppia(ST, T, leggi(MB, 160, .84), 'sax', .0, .7, .5, 37, .03, .15)
for o, v in ((64, .74), (160, .84)): R = leggi(RB, o, v); sezione(ST, 'ottoni', R + [(b, d, m - (3 if (m % 12) in (2, 5, 0) else 4), f * .8, s) for b, d, m, f, s in R], 'tromba', .25, 1., .5, 41 + o, .3); sezione(ST, 'ottoni', [(b, d, m - 12, f * .8, s) for b, d, m, f, s in R], 'trombone', -.3, .8, .5, 51 + o, .1)
for i, (b, d, n) in enumerate(righe(C, 96)): colpi('gocce', [(b + x * .25, .2, (N := stretto(n, 79, 4))[(x * 3) % len(N)], .5 + .2 * (x % 4 == 0), False) for x in range(int(d * 4))], goccia, .5 if i % 2 else -.5, .5, .5)
metti('sale', bt(60), sale(4), 0, .5, .3); metti('sale', bt(156), sale(4), 0, .6, .3)
if __name__ == '__main__': ST.esci(os.path.join(W, 'citta_notte'), dict(melodia=-11, alto=-22, basso=-15.5, tasti=-18, chitarra=-22, tastiere=-22, cassa=-20, rullante=-20, mani=-24, piattini=-26, tamburello=-27, conga=-24, schianto=-26, giro=-24, gocce=-22, ottoni=-16.5, sale=-28), [-1.4, -1, -.2, -1.2, -.8, 0], 1.3, 6000, 1.5)
