"""Il brano del Vulcano: "Cuore di lava", re minore, 138: tamburi grandi, ottoni, archi che martellano, coro; al centro il passo della lava, a tamburi soli, e poi tutti.
Melodia e armonia nostre, suoni fatti tutti da qui. python vulcano_musica.py cartella -> vulcano.wav, vulcano.mp3"""
from mondo import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Banda(138., 48, .5); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia'
A = ['Dm', 'Bb', 'F', 'C', 'Dm', 'Bb', 'Gm', 'A7']; B = ['Bb', 'C', 'Am', 'Dm', 'Bb', 'C', 'A', 'A7']; C = ['Dm', 'Dm', 'Eb', 'Dm', 'Dm', 'Gm', 'Eb', 'A7']
MA = 'D5/q* E5/e F5/q A5/q | D5/h* F5/e E5/e | C5/q* D5/e F5/q A5/q | G5/h E5/q C5/q | D5/q* E5/e F5/q A5/q | Bb5/h* A5/e F5/e | G5/q Bb5/q D6/q Bb5/q | A5/h* C#5/e E5/e'
MB = 'F6/h* E6/e D6/e | E6/h C6/h | C6/h* B5/e A5/e | D6/h A5/h | D6/q* F6/e Bb5/q D6/q | E6/q* G6/e C6/q E6/q | A5/q C#6/q E6/q A6/q | G6/q E6/q C#6/q A5/q'
MC = 'D5/e. D5/e. -/e D5/e. F5/e. E5/e. D5/q> | -/h A4/e. D5/e. F5/e. E5/e. | Eb5/e. Eb5/e. -/e Eb5/e. G5/e. F5/e. Eb5/q> | -/h D5/e. F5/e. A5/q> | D5/e. D5/e. -/e F5/e. A5/e. G5/e. F5/q> | G5/e. G5/e. -/e Bb5/e. D6/e. C6/e. Bb5/q> | G5/e. Bb5/e. Eb6/q> D6/e. Bb5/e. G5/q | A5/e. C#6/e. E6/e. C#6/e. A5/q> -/q'
CO = 'D5/h F5/h | E5/h G5/h | E5/h C5/h | F5/h D5/h | F5/h D5/h | G5/h E5/h | E5/h C#5/h | C#5/h E5/h'
for n, t, c in (('A', MA, A), ('B', MB, B), ('C', MC, C), ('coro', CO, B)): giusta(n, t, c)
arco = lambda m, v, d, i: piz('violini')(m, v, d, i)
def martella(chi, E, g, pan, seme): # gli archi corti, due file
    for j in (0, 1): fiati(chi, [(b, d, m + (.05 if j else -.05), v, s) for b, d, m, v, s in E], 'archi', pan + (.35 if j else -.35), g * .8, .45, seme + j)
for k, (chi, v) in enumerate([(A, .74), (A, .82), (B, .84), (C, .80), (A, .90), (B, .94)]):
    o = k * 32; lava = k == 3; O = []
    for b, d, n in righe(chi, o):
        r, q, _ = sigla(n); a, c, t3 = fond(n, 42), quinta(n, 42), terza(n, 66); up = vicino(r, 62); P = [up, up + 7 if 7 in q else up + 6, up + 12, up + 7 if 7 in q else up + 6]
        O += [(b + i * .5, .24, P[i % 4] if not lava else up, v * (.85 if i % 4 == 0 else .6), True) for i in range(int(d * 2))]
        E = [(b, .9, a, v, False), (b + 1.5, .45, a, v * .8, False), (b + 2, .9, a, v * .9, False), (b + 3, .45, c, v * .8, False), (b + 3.5, .45, a, v * .8, False)]; colpi('basso', E, cor, 0, 1., .12); colpi('basso', [(x, y, m + 12, f * .8, s) for x, y, m, f, s in E], basel, 0, .6, .1)
        sezione(ST, 'bassi', [(b, d * .95, a + 12, v * .9, False), (b, d * .95, c + 12, v * .8, False)], 'trombone', 0, 1., .6, 40 + int(b), .4)
        if k in (2, 5): sezione(ST, 'accordi', [(b, d, m, .66, False) for m in stretto(n, 64, 3)], 'corno', -.1, 1., .7, 60 + int(b), .5)
    martella('martello', O, 1., 0, 20 + k)
    batti(ST, 'tamburi', 'X.....x.X...x...' if k != 0 else 'X.......x.......', taiko['g'], o, 32, 0, .9, .35); batti(ST, 'tamburi', '..o.x.o...x.o.xx' if k != 0 else '............x.xx', taiko['p'], o, 32, .3, .7, .35); batti(ST, 'tamburi', 'x.x.x.x.x.x.x.xx' if k in (3, 4, 5) else '................', taiko['b'], o, 32, -.4, .5, .3)
    if k in (1, 2, 4, 5): batti(ST, 'rullante', '....X..-....X.-o', lambda i: rulla_[i % 2], o, 32, .05, .8, .3); batti(ST, 'piattini', 'x.o.x.o.x.o.x.oo', lambda i: char_[i % 3], o, 32, .4, .5, .1)
    if lava: batti(ST, 'incudine', '....X.......X.x.', agogo[1], o, 32, .5, .5, .6); batti(ST, 'tamburi', 'X..x..x.X..x..xx', taiko['p'], o, 32, -.25, .8, .35)
    for i in range(8): metti('tamburi', bt(o + 30 + i * .25), taiko['p'], -.2 + .05 * i, .3 + .07 * i, .3)
    metti('piatti', bt(o), schianto_, .25 * (-1) ** k, .6 if k else .35, .5); k in (2, 5) and metti('piatti', bt(o + 16), schianto_, -.25, .4, .5)
sezione(ST, T, [e for b, d, m, v, s in leggi(MA, 0, .80) for e in ((b, d, m, v, s), (b, d, m - 12, v * .8, s))], 'corno', .0, 1., .7, 1, .3)
sezione(ST, T, [e for b, d, m, v, s in leggi(MA, 32, .84) for e in ((b, d, m, v, s), (b, d, m - 12, v * .8, s))], 'tromba', .0, 1., .6, 3, .25); ST.arco('alto', leggi(MA, 32, .6, 12), .1, .8, .7, 5)
ST.arco(T, leggi(MB, 64, .88), .0, 1., .7, 7); ST.arco(T, leggi(MB, 64, .78, -12), .0, .8, .7, 9); sezione(ST, 'coro', [e for b, d, m, v, s in leggi(CO, 64, .8) for e in ((b, d, m, v, s), (b, d, m - 12, v, s))], 'ah', 0, 1., .9, 11, .7)
sezione(ST, T, [e for b, d, m, v, s in leggi(MC, 96, .88) for e in ((b, d, m, v, s), (b, d, m - 12, v * .9, s))], 'tromba', .0, 1., .5, 13, .3); sezione(ST, T, leggi(MC, 96, .8, -12), 'trombone', .1, .6, .5, 15, .2)
sezione(ST, T, [e for b, d, m, v, s in leggi(MA, 128, .90) for e in ((b, d, m, v, s), (b, d, m - 12, v * .9, s))], 'tromba', .0, 1., .6, 17, .25); ST.arco('alto', leggi(MA, 128, .7, 12), .1, .8, .7, 19); sezione(ST, 'coro', [(b, d, m, .7, False) for b, d, n in righe(A, 128) for m in stretto(n, 65, 3)], 'ah', 0, .8, .9, 21, .7)
ST.arco(T, leggi(MB, 160, .94), .0, 1., .7, 23); ST.arco(T, leggi(MB, 160, .84, -12), .0, .8, .7, 25); sezione(ST, T, leggi(MB, 160, .74, -12), 'tromba', .1, .6, .6, 27, .2); sezione(ST, 'coro', [e for b, d, m, v, s in leggi(CO, 160, .9) for e in ((b, d, m, v, s), (b, d, m - 12, v, s))], 'ah', 0, 1., .9, 29, .7)
if __name__ == '__main__': ST.esci(os.path.join(W, 'vulcano'), dict(melodia=-11, alto=-21, martello=-17.5, basso=-18.5, bassi=-18, accordi=-20, coro=-17.5, tamburi=-16, rullante=-22, piattini=-28, incudine=-26, piatti=-27), [-2, -1, -.4, -1, -.6, 0], 2.0, 5600, 1.8)
