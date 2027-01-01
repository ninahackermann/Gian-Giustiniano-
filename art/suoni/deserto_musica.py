"""Il brano del Deserto: "Dune d'oro", re hijaz, 116: oud, darbuka, riq, ney, clarinetto, archi all'unisono; al centro i tamburi e le mani che si rispondono.
Melodia e armonia nostre, suoni fatti tutti da qui. python deserto_musica.py cartella -> deserto.wav, deserto.mp3"""
from mondo import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Banda(116., 40, .5); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia'
A = ['D5', 'D5', 'Gm', 'D', 'Cm', 'Gm', 'Eb', 'D5']; B = ['Gm', 'Cm', 'F', 'Bb', 'Gm', 'Cm', 'Eb', 'D5']; C = ['D5', 'D5', 'D5', 'D5', 'Cm', 'Cm', 'Eb', 'D5']
MA = 'D5/e F#5/s G5/s A5/e G5/s F#5/s G5/e F#5/e Eb5/q | D5/e Eb5/s F#5/s Eb5/e D5/e C5/s D5/s Eb5/e D5/q | G5/e Bb5/s A5/s G5/e F#5/s G5/s A5/e G5/e D5/q | F#5/e A5/s G5/s F#5/e Eb5/e D5/s Eb5/s F#5/e D5/q | C6/e Bb5/s A5/s G5/e Eb5/e G5/s A5/s Bb5/e G5/q | Bb5/e A5/s G5/s F#5/e G5/e A5/s Bb5/s A5/e G5/q | Bb5/s A5/s G5/s A5/s Bb5/e G5/e Eb5/s F#5/s G5/s F#5/s Eb5/q | D5/s Eb5/s F#5/s Eb5/s D5/e. A4/e. D5/q.> -/q'
MB = 'D6/q* C6/e Bb5/q A5/q | C6/h* Bb5/e A5/e | C6/q* Bb5/e A5/q G5/q | Bb5/h* A5/e G5/e | Bb5/q* A5/e G5/q D6/q | Eb6/q* D6/e C6/q G5/q | Bb5/q G5/q A5/e Bb5/e G5/q | F#5/q* G5/e A5/q -/q'
MC = 'D5/s D5/s D5/e. F#5/e Eb5/e D5/q> -/q | -/w | F#5/s F#5/s F#5/e. A5/e G5/e F#5/q> -/q | -/w | G5/s G5/s G5/e. C6/e Bb5/e G5/q> -/q | -/w | Bb5/e G5/e Eb5/e G5/e Bb5/s A5/s G5/s F#5/s Eb5/q | D5/s Eb5/s F#5/s G5/s A5/e F#5/e D5/q> -/q'
NE = '-/w | A5/q* Bb5/s A5/s G5/e F#5/e Eb5/e D5/e | -/w | D6/q* Eb6/s D6/s C6/e Bb5/e A5/q | -/w | C6/q* D6/s C6/s Bb5/e G5/e C6/q | -/w | -/w'
CB = 'D5/h G4/h | Eb5/h G4/h | C5/h A4/h | D5/h F5/h | D5/h Bb4/h | C5/h Eb5/h | G4/h Bb4/h | A4/h* -/q'
for n, t, c in (('A', MA, A), ('B', MB, B), ('C', MC, C), ('ney', NE, C), ('contro', CB, B)): giusta(n, t, c)
def insieme(chi, E, g, seme, tr=0): # gli archi all'unisono, come nelle orchestre d'oriente: tre file appena scordate
    for j, p in enumerate((-.45, 0, .45)): fiati(chi, [(b, d, m + tr + (-.06, 0, .06)[j], v, s) for b, d, m, v, s in E], 'violino', p, g * .6, .55, seme + j)
for k, (chi, v) in enumerate([(A, .72), (A, .80), (B, .80), (C, .82), (A, .92)]):
    o = k * 32; soli = k == 3
    for b, d, n in righe(chi, o):
        a, c = fond(n, 42), quinta(n, 42); colpi('basso', [(b, 1.3, a, v, False), (b + 1.5, .45, a, v * .7, False), (b + 2, .9, c, v * .85, False), (b + 3, .45, a, v * .8, False), (b + 3.5, .45, c, v * .6, False)], basel, 0, 1., .1)
        N = sorted({a + 12, c + 12, a + 24}) if n.endswith('5') else stretto(n, 60, 3); colpi('oud basso', [(b + x, .4, N[i % len(N)], v * (.85 if i % 3 == 0 else .6), False) for i, x in enumerate((0, .75, 1.5, 2, 2.75, 3.5))], oud, -.4, .8, .3)
        if k in (2, 4): sezione(ST, 'archi bassi', [(b, d, m, .6, False) for m in (stretto(n, 62, 3) if not n.endswith('5') else [50, 57, 62])], 'archi', 0, 1., .7, 40 + int(b), .6)
    batti(ST, 'darbuka', 'X.......X.......' if k == 0 else 'X.......X....-..', darbuka['d'], o, 32, .05, 1., .25); batti(ST, 'darbuka', '..X...X.....X...' if k == 0 else '..X-.-X-.-.-X-.-', darbuka['t'], o, 32, .2, .7, .3); batti(ST, 'darbuka', '....-.......-.-.' if k == 0 else '-..-o..-.o-...o.', darbuka['k'], o, 32, .1, .6, .3)
    batti(ST, 'riq', 'x.o.X.o.x.o.X.oo', tamburello, o, 32, .55, .34, .25); batti(ST, 'grancassa', 'X.......o.......', taiko['p'], o, 32, 0, .4, .25)
    if k in (1, 3, 4): batti(ST, 'mani', '....X..X....X.X.' if soli else '....X.......X...', lambda i: batt[i % 2], o, 32, -.3, .6, .35)
    if soli: batti(ST, 'nacchere', 'x..x..x.x..x.xxx', lambda i: nacchera[i % 2], o, 32, -.55, .5, .35); batti(ST, 'darbuka', '................' * 2 + 'X.xxX.xxX.X.xxxx' + '................', darbuka['t'], o, 32, .2, .5, .3)
    for i in range(8): metti('darbuka', bt(o + 30 + i * .25), darbuka['tkttdtdt'[i]], .15, .3 + .06 * i, .3)
    k in (1, 2, 4) and metti('piatti', bt(o), schianto_, -.3, .4, .5)
colpi(T, leggi(MA, 0, .86), oud, -.05, 1., .45); colpi(T, leggi(MA, 0, .6, -12), oud, .15, .5, .4)
colpi(T, leggi(MA, 32, .84), oud, -.15, .8, .45); fiati(T, leggi(MA, 32, .80), 'clarinetto', .12, .9, .5, 3); insieme('archi', leggi(MA, 32, .6), .8, 5)
insieme(T, leggi(MB, 64, .84), 1., 9); fiati(T, leggi(MB, 64, .78), 'ney', .1, .8, .8, 13); fiati('contro', leggi(CB, 64, .6), 'clarinetto', -.35, .8, .6, 15)
colpi(T, leggi(MC, 96, .90), oud, -.1, 1., .45); insieme(T, leggi(MC, 96, .7), .7, 17); fiati(T, leggi(NE, 96, .86), 'ney', .25, 1., .8, 21)
insieme(T, leggi(MA, 128, .88), 1., 23); colpi(T, leggi(MA, 128, .88), oud, -.15, .8, .45); fiati(T, leggi(MA, 128, .6, 12), 'ney', .15, .45, .7, 27); fiati('contro', leggi('D4/w | D4/w | G4/w | F#4/w | Eb4/w | G4/w | G4/w | D4/w', 128, .7), 'corno', -.2, .8, .7, 29)
if __name__ == '__main__': ST.esci(os.path.join(W, 'deserto'), {'melodia': -11, 'archi': -18, 'archi bassi': -19, 'contro': -19, 'basso': -18, 'oud basso': -19, 'darbuka': -17, 'riq': -25, 'grancassa': -27, 'mani': -24, 'nacchere': -26, 'piatti': -30}, [-1.4, -.8, -.6, -1, 0], 1.7, 5400, 1.8)
