"""La musica dei menu: il tema del gioco suonato piano, a 96: chitarra pizzicata, piano elettrico, campanellini, contrabbasso, spazzole, e il fischio. python menu_musica.py cartella -> menu.wav, menu.mp3"""
from mondo import *
from pulli_tema import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Banda(96., 24, .56); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia'; glo, vib = lam('glocken'), lam('vibrafono')
for k, (chi, v) in enumerate([(A1, .60), (B, .62), (A2, .66)]):
    o = k * 32
    for b, d, n in righe(chi, o):
        a, c = fond(n, 42), quinta(n, 42); N = stretto(n, 62, 4); P = [a + 12, N[1], N[2], N[-1], c + 12, N[2], N[1], N[-1]]; colpi('chitarra', [(b + i * .5, .9, P[i % 8], v * (.9 if i % 4 == 0 else .62), False) for i in range(int(d * 2))], chit, -.3, .9, .4)
        colpi('basso', [(b, 1.7 if d == 4 else 1.4, a, v, False)] + ([(b + 2, 1.3, c, v * .8, False), (b + 3.5, .45, a, v * .6, False)] if d == 4 else []), cor, 0, 1.1, .15); colpi('tasti', [(b + .02 * j, d * .95, m, v * .62, False) for j, m in enumerate(N)], rodes, .3, .8, .6)
        if k: sezione(ST, 'archi', [(b, d, m, .5, False) for m in stretto(n, 66, 4)[:3]], 'archi', 0, 1., .9, 30 + int(b), .8)
    for j in range(32): metti('spazzole', bt(o + j), spazzola(j), .15, .5 if j % 2 else .3, .3)
    batti(ST, 'shaker', 'xo-o', shaker, o, 32, -.45, .4, .25); batti(ST, 'dita', '....x.......x...', lambda i: schiocco(i), o, 32, .4, .5, .5)
fiati(T, leggi(M1, 0, .66), 'fischio', .0, 1., .8, 1); colpi('scintille', leggi(M1, 0, .5), glo, .2, .5, .7)
fiati(T, leggi(MB, 32, .66), 'clarinetto', -.05, 1., .7, 3); colpi('scintille', leggi('-/w | -/q E5/e G#5/e B5/e E6/q* | -/w | -/q E5/e A5/e C#6/e E6/q* | -/w | -/w | -/w | -/w', 32, .5), vib, .3, .8, .7)
fiati(T, leggi(M2, 64, .70), 'fischio', .0, 1., .8, 5); colpi(T, leggi(M2, 64, .55), vib, -.1, .5, .7); colpi('scintille', leggi(RA, 64, .5), glo, .3, .6, .7); fiati('contro', leggi('E5/h C#5/h | B4/h E5/h | C#5/h A4/h | F#4/h A4/h | C#5/h E5/h | E5/h B4/h | A4/h G#4/h | A4/h* -/q', 64, .6, -12), 'corno', -.3, .8, .8, 7)
if __name__ == '__main__': ST.esci(os.path.join(W, 'menu'), dict(melodia=-12, chitarra=-16.5, basso=-19, tasti=-19, archi=-20, spazzole=-26, shaker=-30, dita=-28, scintille=-20, contro=-20), [-1, -.4, 0], 1.8, 5000, 2.0, db=-13.5, kb=72)
