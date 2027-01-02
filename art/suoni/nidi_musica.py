"""Il brano di «Uova al nido» (209): "Due uova nello stesso nido", sol maggiore, 124 battute, passo leggero. Il motivo fa quello che fa il dito: tre note che salgono e tirano l'elastico, il salto in alto che lo lascia andare, i rimbalzi
in giu'; il fagotto risponde dal prato. Fischio, ukulele, contrabbasso e pizzicati; al centro il clarinetto largo, con lo xilofono che becca. Melodia e armonia nostre, suoni fatti tutti da qui. python nidi_musica.py cartella -> nidi.wav, nidi.mp3"""
from mondo import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Banda(124., 32, .56); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia'
A = ['G6', 'Em7', 'Am7', 'D7', 'G6', ('G7/B', 'C6'), ('C6', 'Cm6'), ('G6', 'D7')]; AZ = A[:7] + [('G6', 'G7')]; B = ['CM7', 'D7', 'Bm7', 'E7', 'Am7', 'D7', ('Bm7', 'E7'), ('Am7', 'D7')]
A1 = 'D5/q* G5/q* B5/q | E6/q> D6/e. B5/e. G5/q -/q | E5/q* A5/q* C6/q | D6/q> C6/e. A5/e. F#5/q -/q | D5/q* G5/q* B5/q | D6/e. B5/e. D6/e. F6/e. E6/h | E6/q C6/e. A5/e. Eb6/q C6/e. A5/e. | B5/q D6/e. B5/e. A5/q. -/q'
A2 = 'D5/q* G5/q* B5/q | E6/e. G6/e> E6/e. D6/e. B5/q -/q | E5/q* A5/q* C6/q | D6/e. F#6/e> D6/e. C6/e. A5/q -/q | D5/e. G5/e. B5/e. D6/e. B5/e. D6/e. G6/q> | F6/e. D6/e. B5/e. D6/e. E6/h | E6/q C6/e. E6/e. Eb6/q C6/e. Eb6/e. | D6/q B5/e. A5/e. G5/q> -/q'
S2 = 'B4/q* D5/q* G5/q | B5/e. D6/e> B5/e. B5/e. G5/q -/q | C5/q* E5/q* A5/q | A5/e. D6/e> A5/e. A5/e. F#5/q -/q | B4/e. D5/e. G5/e. B5/e. G5/e. B5/e. D6/q> | D6/e. B5/e. G5/e. B5/e. C6/h | C6/q A5/e. C6/e. C6/q A5/e. C6/e. | B5/q G5/e. F#5/e. D5/q> -/q'
MB = 'E5/h* G5/q | F#5/q* A5/e D5/h | D5/h* F#5/q | G#5/q* B5/e E5/h | C6/h* B5/q | A5/q F#5/q D5/q C6/q | B5/q* A5/e G#5/h | A5/q C6/q D6/h'
RB = '-/w | -/h -/e A5/e. F#5/e. A5/e. | -/w | -/h -/e B5/e. G#5/e. B5/e. | -/w | -/w | -/h -/e E5/e. G#5/e. B5/e. | -/h D5/e. F#5/e. A5/q>'
RI = '-/w | -/h* E3/e. G3/e. | A3/q. -/h* | -/h* D3/e. F#3/e. | G3/q. -/h* | -/w | -/w | -/h -/e D4/e. B3/e. G3/e.'
for n, t, c in (('A1', A1, A), ('A2', A2, AZ), ('seconda', S2, AZ), ('B', MB, B), ('becca', RB, B), ('fagotto', RI, A)): giusta(n, t, c)
for k, (chi, v) in enumerate([(A, .62), (AZ, .72), (B, .64), (AZ[:7] + ['G6'], .80)]):
    o = k * 32; R = righe(chi, o)
    for i, (b, d, n) in enumerate(R): # il contrabbasso cammina in due: tonica, quinta, e un passo verso l'accordo dopo
        a, c = fond(n, 43), quinta(n, 41); z = fond(R[(i + 1) % len(R)][2], 43); p = z + (2 if z < a else -1 if z - a > 2 else -2)
        E = [(b, 1.3, a, v, False), (b + 2, 1.2, c, v * .86, False), (b + 3.5, .42, p, v * .7, True)] if d == 4 else [(b, 1.1, a, v, False), (b + 1.5, .42, c, v * .72, True)]; colpi('basso', E, cor, 0, 1.05, .12)
        N = stretto(n, 66, 4); H = [(0, .55, .62, True), (1, .4, .84, True), (1.5, .34, .46, False), (2.5, .34, .56, False), (3, .4, .84, True), (3.5, .34, .46, False)] # l'ukulele: la mano va su e giu' e qualche volta passa senza toccare
        if k == 2: H = [(0, 1.4, .70, True), (1.5, .5, .48, False), (2.5, .5, .56, False), (3, .8, .66, True)]
        pennata(ST, 'ukulele', [(b + x, q, N, v * f * 1.15, g) for x, q, f, g in H if x < d], uke, -.30, .8, .30, .010)
        if k in (1, 3): M = stretto(n, 60, 4); colpi('pizzicati', [(b + x * .5, .42, M[q % len(M)] + 12 * (q // len(M)), v * (.82 if x % 4 == 0 else .58), True) for x, q in zip(range(int(d * 2)), (0, 2, 1, 3, 2, 1, 3, 2))], piz('viole'), .34, .85, .35)
        if k == 2: M = stretto(n, 72, 4); colpi('pizzicati', [(b + x, .42, M[q % len(M)], .56, True) for x, q in zip(np.arange(.5, d, 1), (1, 3, 2, 3))], piz('violini'), .36, .8, .4)
    batti(ST, 'shaker', 'x.o.X.o.' if k != 2 else '..o...o.', shaker, o, 32, .44, .28, .15); batti(ST, 'spazzola', '....X.......X...' if k != 2 else '............o...', spazzola, o, 32, -.2, .34, .2); batti(ST, 'cassa', 'x.......o.......', cassa(), o, 32, 0, .5, .08)
    batti(ST, 'legno', 'X.....x.....o...................' if k in (0, 2) else 'X.....x.....o.......x.....x.o...', legno(True), o, 32, -.5, .16, .35); batti(ST, 'legno', '....................x...........', legno(False), o, 32, -.5, .14, .35)
    metti('triangolo', bt(o), triangolo(True), .5, .15 if k != 3 else .2, .5)
    for i, m in enumerate((62, 64, 66, 67, 69, 71, 72, 74) if k != 1 else (67, 69, 71, 72, 74, 76, 77, 79)): metti('pizzicati', bt(o + 30 + i * .25), pizzico(m + (12 if k == 3 else 0), .30 + .05 * i, 'violini', i), .3, .55, .35) # la scaletta che porta alla parte dopo
fiati(T, leggi(A1, 0, .74), 'fischio', .06, 1.0, .5, seme=2); colpi('becca', leggi(A1, 0, .5), lam('xilofono'), -.24, .30, .3); fiati('fagotto', leggi(RI, 0, .74), 'fagotto', -.34, .9, .35, seme=4)
fiati(T, leggi(A2, 32, .80), 'fischio', .06, 1.0, .5, seme=5); fiati('seconda', leggi(S2, 32, .66), 'clarinetto', -.20, .8, .4, seme=6); fiati('fagotto', leggi(RI, 32, .78), 'fagotto', -.34, .9, .35, seme=7); colpi('becca', leggi(A2, 32, .5), lam('glocken'), .26, .16, .4)
fiati(T, leggi(MB, 64, .78), 'clarinetto', -.05, 1.0, .55, seme=8); colpi('becca', leggi(RB, 64, .74), lam('xilofono'), .30, .8, .4); fiati('seconda', leggi('-/w | -/w | -/w | -/w | E5/h* D5/q | C5/h* A5/q | F#5/h E5/h | E5/q G5/q F#5/h', 64, .6), 'flauto', .22, .7, .6, seme=9)
fiati(T, leggi(A2, 96, .84), 'fischio', .06, .9, .5, seme=10); fiati(T, leggi(A2, 96, .62, -12), 'clarinetto', -.12, .55, .4, seme=11); fiati('seconda', leggi(S2, 96, .66), 'flauto', .24, .7, .5, seme=12); colpi('becca', leggi(A2, 96, .66), lam('xilofono'), -.28, .5, .35); colpi('becca', leggi(A2, 96, .5), lam('glocken'), .28, .2, .45); fiati('fagotto', leggi(RI, 96, .82), 'fagotto', -.34, .9, .35, seme=13)
if __name__ == '__main__': ST.esci(os.path.join(W, 'nidi'), dict(melodia=-11, seconda=-16.5, basso=-19, ukulele=-16, pizzicati=-18, becca=-19, fagotto=-16.5, shaker=-28, spazzola=-27, cassa=-31, legno=-28, triangolo=-32), [-1.4, -.7, -1.2, 0], 1.1, 5200, 1.5)
