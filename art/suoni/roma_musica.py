"""Il brano di Roma: "Serenata ai sampietrini", sol maggiore, saltarello a 126 (ogni battito tre note): mandolino, chitarra, fisarmonica, contrabbasso, tamburello, clarinetto;
al centro la canzone larga con il mandolino che trema sugli archi. Melodia e armonia nostre, suoni fatti tutti da qui. python roma_musica.py cartella -> roma.wav, roma.mp3"""
from mondo import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Banda(126., 48, .5); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia'; z = 1 / 3
A = ['G', 'G', 'Am7', 'D7', 'D7', 'D7/F#', ('G', 'D7'), 'G']; B = ['Em', 'Em', 'B7', 'B7', 'Am', 'Em', 'B7', ('Em', 'D7')]; C = ['C', 'Cm6', 'G/B', 'E7', 'Am7', 'D7', 'G', ('Am7', 'D7')]
MA = 'D5/T B4/t D5/T G5/t B5/T A5/t G5/q | F#5/t G5/t A5/t G5/T E5/t D5/h | C5/T A4/t C5/T E5/t A5/T G5/t E5/q | F#5/t E5/t D5/t C5/T B4/t A4/h | A4/T D5/t F#5/T A5/t C6/T B5/t A5/q | B5/t A5/t G5/t F#5/T G5/t A5/h | B5/T G5/t D5/T B4/t C5/t D5/t E5/t F#5/t E5/t D5/t | G5/T D5/t B4/T D5/t G4/q -/q'
MA2 = MA.rsplit(' | ', 2)[0] + ' | B5/T A5/t G5/T E5/t D5/T E5/t F#5/q | G5/T B5/t D6/T B5/t G5/q> -/q'
MB = 'E5/q B5/T A5/t G5/T F#5/t E5/q | G5/t F#5/t E5/t F#5/T G5/t B4/h | D#5/q A5/T G5/t F#5/T E5/t D#5/q | F#5/t E5/t D#5/t E5/T F#5/t B4/h | C5/T E5/t A5/q C6/T B5/t A5/q | B5/T G5/t E5/q G5/T F#5/t E5/q | D#5/T F#5/t B5/T A5/t G5/t F#5/t E5/t D#5/t E5/t F#5/t | E5/h D5/T C5/t A4/q'
MC = 'E5/h* G5/T E5/t | D5/T C5/t Eb5/h D5/T C5/t | D5/h* B4/T D5/t | E5/T G#5/t B5/h D6/T B5/t | C6/h* A5/T C6/t | B5/T A5/t F#5/h E5/T F#5/t | G5/h* D5/T G5/t | A5/q C6/q B5/T A5/t F#5/q'
CL = '-/w | -/h D5/t E5/t F#5/t G5/T B5/t | -/w | -/h A4/t B4/t C5/t D5/T F#5/t | -/w | -/h F#5/t G5/t A5/t B5/T C6/t | -/w | -/h -/t B5/t A5/t G5/q.' # il clarinetto risponde quando la melodia si ferma
CC = 'G4/q E5/q C5/q G4/q | G4/q Eb5/q C5/q A4/q | G4/q B4/q D5/q B4/q | G#4/q B4/q E5/q D5/q | C5/q E5/q A4/q E5/q | C5/q A4/q D5/q C5/q | B4/q D5/q G5/q D5/q | C5/q E5/q D5/q C5/q'
for n, t, c in (('A', MA, A), ('A2', MA2, A), ('B', MB, B), ('C', MC, C), ('clarinetto', CL, A), ('contro', CC, C)): giusta(n, t, c)
for k, (chi, v) in enumerate([(A, .70), (A, .78), (B, .74), (A, .82), (C, .70), (A, .90)]):
    o = k * 32; canto = k == 4
    for b, d, n in righe(chi, o):
        a, c = fond(n, 42), quinta(n, 42); N = stretto(n, 62, 4)
        for i in range(int(d)):
            m = a if i % 2 == 0 else c; colpi('basso', [(b + i, .62 if not canto else .9, m, v * (.95 if i % 2 == 0 else .8), False)], cor, 0, 1.05, .12)
            pennata(ST, 'chitarra', [(b + i + z, .25, N, v * .62, True), (b + i + 2 * z, .25, N, v * .78, False)] if not canto else [(b + i + 2 * z, .3, N, v * .6, False)], chit, -.40, .62, .3, .006)
        if not canto: fisa(ST, 'mantice', [(b + i + 2 * z, .22, m, v * .6, True) for i in range(int(d)) for m in N[-3:]], .42, .6, .35, 20 + int(b) % 7)
        else: sezione(ST, 'archi', [(b, d, m, .62, False) for m in stretto(n, 66, 4)], 'archi', 0, 1., .8, 30 + int(b), .7); fisa(ST, 'mantice', [(b, d * .97, m, .5, False) for m in N[-3:]], .35, .6, .5, 60 + int(b) % 7)
        if canto: colpi('arpeggio', [(b + i * z, .5, (P := [a + 12, c + 12, a + 24, terza(n, 64), c + 24, terza(n, 64)])[i % 6], v * .7, False) for i in range(int(d * 3))], chit, -.35, .6, .4)
    batti(ST, 'tamburello', 'X-oXoxX-oXox' if not canto else 'o--x--o--x-x', tamburello, o, 32, .45, .32, .2, z); batti(ST, 'pelle', 'X..o..x..o.x' if not canto else '............', tambpelle, o, 32, .35, .5, .2, z)
    if k in (1, 3, 5): batti(ST, 'mani', '...X.....X..', batt[0], o, 32, -.2, .5, .35, z)
    if k in (2,): batti(ST, 'nacchere', 'x.xX..x.xXxx', lambda i: nacchera[i % 2], o, 32, -.5, .5, .35, z)
    for i in range(6): metti('pelle', bt(o + 30 + i * z), tambpelle, .3, .25 + .08 * i, .2)
tremola(ST, T, leggi(MA, 0, .80), mand, -.05, 1., .4); tremola(ST, T, leggi(MA2, 32, .84), mand, -.08, 1., .4); tremola(ST, T, [(b, d, m - (3 if (m % 12) in (2, 9, 4, 11) else 4), v * .62, s) for b, d, m, v, s in leggi(MA2, 32, .84)], mand, -.45, .55, .4); fiati('clarinetto', leggi(CL, 32, .72), 'clarinetto', .4, .8, .5, 3)
fisa(ST, T, leggi(MB, 64, .82), .05, 1., .45, 5); tremola(ST, 'contro', [(b + i * z, .3, stretto(n, 74, 4)[i % 3], .6, True) for b, d, n in righe(B, 64) for i in range(int(d * 3)) if i % 3], mand, -.45, .6, .4)
tremola(ST, T, leggi(MA, 96, .84), mand, -.05, 1., .4); fiati(T, leggi(MA, 96, .62), 'flauto', .15, .45, .5, 7); fisa(ST, 'mantice', leggi(CL, 96, .7), .4, .7, .4, 8)
tremola(ST, T, leggi(MC, 128, .86), mand, -.05, 1., .6); ST.arco(T, leggi(MC, 128, .62), .1, .6, .7, 9); fiati('clarinetto', leggi(CC, 128, .55), 'clarinetto', .4, .7, .6, 11)
tremola(ST, T, leggi(MA2, 160, .90), mand, -.08, 1., .4); fisa(ST, T, leggi(MA2, 160, .62), .12, .55, .4, 13); colpi('campanelli', leggi(MA2, 160, .45, 12), lam('glocken'), .3, .4, .5); fiati('clarinetto', leggi(CL, 160, .78, 12), 'clarinetto', .4, .8, .5, 14)
if __name__ == '__main__': ST.esci(os.path.join(W, 'roma'), dict(melodia=-11, contro=-20, basso=-19, chitarra=-18, mantice=-19, clarinetto=-17, archi=-18, arpeggio=-20, tamburello=-25, pelle=-24, mani=-26, nacchere=-24, campanelli=-24), [-1.4, -.8, -1, -.6, -1.4, 0], 1.4, 5200, 1.8)
