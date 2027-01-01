"""Il brano delle Fiabe di Carta: "C'era una volta un valzer", fa maggiore, in tre: carillon, arpa, flauto, archi pizzicati; l'ombra del bosco in minore, e il gran ballo con tutti gli archi.
Melodia e armonia nostre, suoni fatti tutti da qui. python libro_musica.py cartella -> libro.wav, libro.mp3"""
from mondo import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Banda(178., 60, .5); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia' # 80 battute di tre
A = ['F', 'F', 'Gm7', 'Gm7', 'C7', 'C7', 'F', 'C7', 'F', 'F7', 'Bb', 'Bbm6', 'F/C', 'C7', 'F', 'F']; B = ['Dm', 'Dm', 'A7', 'A7', 'A7', 'A7', 'Dm', 'Dm', 'Gm', 'Gm', 'Dm', 'Dm', 'Eh', 'A7', 'Dm', 'C7']; C = ['Bb', 'Bb', 'Am7', 'Am7', 'Gm7', 'C7', 'F', 'F7', 'Bb', 'Bb', 'Am7', 'D7', 'Gm7', 'C7', 'F', 'C7']
MA = 'C5/q F5/q A5/q | C6/h A5/q | Bb5/q G5/q D5/q | G5/h* | C5/q E5/q G5/q | Bb5/h G5/q | A5/q F5/q C5/q | E5/h G5/q | C5/q F5/q A5/q | Eb6/h C6/q | D6/q Bb5/q F5/q | Db6/h Bb5/q | C6/q A5/e G5/e F5/q | G5/q E5/q C5/q | F5/h* | -/h*'
MB = 'A5/h F5/e E5/e | D5/h* | C#5/e D5/e E5/q G5/q | A5/h* | G5/h E5/e D5/e | C#5/h* | D5/e E5/e F5/q A5/q | D6/h* | Bb5/h G5/e F#5/e | G5/h D6/q | A5/h F5/e E5/e | F5/h A5/q | G5/q Bb5/q D6/q | C#6/q A5/q G5/q | F5/q D5/q A4/q | Bb4/q E5/q G5/q'
MC = 'D6/h* | F6/h D6/q | C6/h* | E6/h C6/q | Bb5/q D6/q F6/q | E6/h C6/q | A5/q C6/q F6/q | Eb6/h C6/q | D6/h* | F6/h D6/q | C6/h* | F#5/q A5/q C6/q | Bb5/q A5/q G5/q | E5/q G5/q Bb5/q | A5/h* | G5/q E5/q C5/q'
CC = 'F5/h Bb5/q | D5/h* | E5/h A5/q | C5/h* | D5/h G5/q | Bb4/h E5/q | F5/h* | A5/h* | F5/h Bb5/q | D5/h* | E5/h A5/q | C5/h D5/q | D5/h* | Bb4/h* | C5/h* | C5/h*'
for n, t, c in (('A', MA, A), ('B', MB, B), ('C', MC, C), ('contro', CC, C)): giusta(n, t, c, 3.)
cel, glo, vib = lam('celesta'), lam('glocken'), lam('vibrafono')
for k, (chi, v) in enumerate([(A, .68), (A, .76), (B, .74), (C, .84), (A, .90)]):
    o = k * 48; ballo = k in (3, 4); bosco = k == 2
    for j, (b, d, n) in enumerate(righe(chi, o, 3.)):
        a, c = fond(n, 42), quinta(n, 42); N = stretto(n, 65, 4); colpi('basso', [(b, 2.6 if ballo else 1.3, a if j % 2 == 0 or n != chi[j - 1] else c, v, False)], cor, 0, 1.05, .15); colpi('celli', [(b, 1., (a if j % 2 == 0 or n != chi[j - 1] else c) + 12, v * .85, True)], piz('celli'), .2, .8, .4)
        colpi('pizzicato', [(b + i, .4, m, v * (.72 if i == 1 else .58), True) for i in (1, 2) for m in N[-3:]], piz('viole'), -.3, .8, .4)
        if not bosco: P = sorted({a + 24, c + 24, *stretto(n, 71, 3)}); colpi('arpa', [(b + i * .5, 1., P[(0, 1, 2, 3, 4, 3)[i] % len(P)], v * (.66 if i == 0 else .5), False) for i in range(6)], arpa, .40, .8, .55)
        else: fiati('tremito', [(b, 2.9, m, .5, False) for m in N[:1]], 'archi', .3, .8, .8, 40 + j); colpi('arpa', [(b + 2, 1., N[j % len(N)] + 12, .5, False), (b + 2.5, 1., N[(j + 1) % len(N)] + 12, .45, False)], arpa, .4, .8, .6)
        if ballo: sezione(ST, 'archi', [(b, 2.9, m, .62, False) for m in stretto(n, 66, 4)[:3]], 'archi', 0, 1., .9, 60 + j, .8)
    batti(ST, 'triangolo', 'x.....o.....', triangolo(1), o, 48, .55, .30, .5, .5); batti(ST, 'sonagli', '..o.-.' if not bosco else '......', lambda i: sonagli(i), o, 48, -.5, .4, .4, .5)
    if k in (1, 3, 4): batti(ST, 'rullante', '..o.o-', lambda i: bordo_, o, 48, .15, .3, .35, .5)
    if ballo: batti(ST, 'timpano', 'X...........', timpano(41, .8), o, 48, 0, .45, .4, .5); batti(ST, 'piatti', '..o.o.......', chara, o, 48, .3, .25, .4, .5); metti('schianto', bt(o), schianto_, .2, .5, .5)
    if bosco: batti(ST, 'legni', 'x..o..x.o...', lambda i: legno(i % 3), o, 48, -.45, .4, .6, .5)
colpi(T, leggi(MA, 0, .84), cel, -.05, 1., .6); colpi(T, leggi(MA, 0, .55, 12), glo, .15, .35, .6)
fiati(T, leggi(MA, 48, .82), 'flauto', .05, 1., .65, 3); colpi(T, leggi(MA, 48, .7), cel, -.1, .6, .6)
fiati(T, leggi(MB, 96, .82), 'clarinetto', -.05, 1., .7, 5); fiati('risposte', leggi('-/h* | F5/e A5/e D6/q -/q | -/h* | C#6/e D6/e E6/q -/q | -/h* | E5/e G5/e Bb5/q -/q | -/h* | F6/e E6/e D6/q -/q | -/h* | D6/e C6/e Bb5/q -/q | -/h* | D6/e A5/e F5/q -/q | -/h* | -/h* | -/h* | -/h*', 96, .8), 'flauto', .35, 1., .8, 7)
ST.arco(T, leggi(MC, 144, .88), .0, 1., .8, 9); ST.arco(T, leggi(MC, 144, .74, -12), -.15, .7, .8, 11); fiati('contro', leggi(CC, 144, .8), 'corno', -.2, 1., .8, 13); colpi('scintille', leggi(MC, 144, .5, 12), glo, .3, .5, .6)
ST.arco(T, leggi(MA, 192, .92), .0, 1., .8, 15); fiati(T, leggi(MA, 192, .8, 12), 'flauto', .1, .5, .7, 17); colpi(T, leggi(MA, 192, .8), cel, -.1, .5, .6); fiati('contro', leggi('A4/h* | C5/h* | D5/h* | Bb4/h* | Bb4/h* | E5/h* | C5/h* | C5/h* | A4/h* | C5/h* | D5/h* | Db5/h* | C5/h* | Bb4/h* | A4/h C5/q | F5/h*', 192, .78), 'corno', -.2, 1., .8, 19)
if __name__ == '__main__': ST.esci(os.path.join(W, 'libro'), dict(melodia=-11, contro=-18, risposte=-17, basso=-19, celli=-20, pizzicato=-19, arpa=-18.5, archi=-18.5, tremito=-22, triangolo=-29, sonagli=-27, rullante=-28, timpano=-26, piatti=-30, schianto=-30, legni=-26, scintille=-23), [-1.8, -1.2, -1.4, -.2, 0], 2.0, 5600, 2.1)
