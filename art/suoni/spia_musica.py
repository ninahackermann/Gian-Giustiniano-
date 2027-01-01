"""Il brano degli agenti segreti: "Agenti in ciabatte", do minore, 148 battute che dondolano: contrabbasso e sassofono baritono in punta di piedi, vibrafono, tromba con la sordina, flauto, spazzole, bongo;
al centro il sassofono sugli archi. Melodia, armonia e giro di basso nostri, suoni fatti tutti da qui. python spia_musica.py cartella -> spia.wav, spia.mp3"""
from mondo import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Banda(148., 56, .64); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia'; gr = lambda x, a, b: (lambda k: k * k * (3 - 2 * k))(np.clip((x - a) / (b - a), 0, 1)); salotto(globals()); pia = lambda m, v, d, i: piano(m, v, d)
A = ['Cm6', 'Cm7', 'Dh', 'G7b9', 'Cm7', 'Fm7', ('Dh', 'G7b9'), 'Cm6']; B = ['Fm9', 'Bb13', 'EbM9', 'AbM7', 'Dh', 'G7b9', 'Cm9', 'C7b9']; C = ['Cm6', 'Cm6', 'Cm6', 'Cm6', 'Fm7', 'Fm7', 'Cm6', 'G7b9']
MA = 'C5/e. -/e Eb5/e. -/e G5/e. F#5/e G5/q> | -/e Bb5/e G5/e. -/e Eb5/e. -/e C5/q | D5/e. -/e F5/e. -/e Ab5/e. G5/e F5/q> | -/e D5/e F5/e. -/e B4/e. -/e G4/q | C5/e. -/e Eb5/e. -/e G5/e. Bb5/e C6/q> | -/e Bb5/e Ab5/e F5/e -/e Ab5/e G5/e Eb5/e | D5/q F5/q Ab5/q* G5/e | C5/q. G4/e. C5/e.> -/h'
MB = 'C6/q* Ab5/e F5/h | D6/q* C6/e Bb5/h | G5/q Bb5/q D6/q F6/q | Eb6/h* C6/q | Ab5/q* F5/e D5/q F5/q | B5/q* Ab5/e G5/h | G5/q Eb5/q D5/q G5/q | E5/h* -/q'
MC = '-/w | -/e C6/e Bb5/e G5/e -/e F5/t G5/t F5/t Eb5/e C5/e | -/w | -/e Eb5/e F5/e G5/e -/e Bb5/e C6/q> | -/h Ab5/t Bb5/t Ab5/t F5/e Ab5/e | C6/q* Ab5/e F5/e Eb5/e C5/q | -/e G5/e Bb5/e C6/e Eb6/q> C6/e G5/e | B5/e Ab5/e F5/e D5/e B4/q G4/q'
GI = 'C3/e. Eb3/e. -/e F3/q G3/e. -/e Bb3/e | -/e G3/q F3/e Eb3/e F3/e Eb3/e C3/e' # il giro del basso, in punta di piedi
for t in MC.split('|'): pass
MC = MC.replace('-/e F5/t G5/t F5/t Eb5/e C5/e', 'F5/t G5/t F5/t Eb5/e C5/e').replace('-/h Ab5/t Bb5/t Ab5/t F5/e Ab5/e', '-/h Ab5/t Bb5/t Ab5/t F5/e Ab5/e')
for n, t, c in (('A', MA, A), ('B', MB, B), ('C', MC, C)): giusta(n, t, c)
for k, (chi, v) in enumerate([(A, .68), (A, .74), (B, .68), (A, .80), (C, .74), (B, .76), (A, .90)]):
    o = k * 32; R = righe(chi, o)
    for j, (b, d, n) in enumerate(R):
        a, c, z = fond(n, 41), quinta(n, 41), terza(n, 41); dopo = fond(R[(j + 1) % len(R)][2], 41) if j + 1 < len(R) else 36
        if k in (0, 4) and n in ('Cm6', 'Cm7'): colpi('basso', leggi(GI.split('|')[int(b / 4) % 2], b, v + .1), cor, 0, 1.1, .12); k and fiati('baritono', leggi(GI.split('|')[int(b / 4) % 2], b, v), 'basson', .2, .8, .3, 70 + j)
        else: P = [a, z, c, dopo + (1 if j % 2 else -1)] if d == 4 else [a, dopo + (1 if j % 2 else -1)]; colpi('basso', [(b + i, .92, m, v + .08, False) for i, m in enumerate(P)], cor, 0, 1.1, .12)
        N = stretto(n, 60, 5); E = [(1.5, .3, .7), (3.5, .35, .55)] if int(b / 4) % 2 == 0 else [(.5, .3, .6), (2.5, .3, .7)]
        if k != 4: [colpi('piano', [(b + x, q, m, v * f, True) for m in N], pia, -.35, .6, .35) for x, q, f in E if x < d]
        if k in (2, 5): sezione(ST, 'archi', [(b, d, m, .6, False) for m in stretto(n, 67, 5)[:4]], 'archi', 0, 1., .8, 100 + 7 * j + k, .7)
    for j in range(32):
        metti('piatto', bt(o + j), piatto(j), .35, .30 if j % 2 else .24, .15); j % 2 and metti('piatto', bt(o + j + .5), piatto(j + 1), .35, .17, .15); j % 2 and metti('piattini', bt(o + j), char_[j % 3], .3, .5, .1); metti('spazzole', bt(o + j), spazzola(j), -.1, .5 if j % 2 else .26, .2)
        if j % 2 and k in (0, 1, 3): metti('dita', bt(o + j), schiocco(j), -.45, .5, .45)
    if k in (4,): batti(ST, 'bongo', 'XoxoXxoX', lambda i: bongo['a' if i % 8 in (0, 2, 4, 5, 7) else 'b'], o, 32, -.3, .6, .3, .5)
    if k in (5, 6): batti(ST, 'bongo', 'x.oxX.ox', lambda i: bongo['a' if i % 8 in (0, 4, 7) else 'b'], o, 32, -.3, .5, .3, .5)
    for i in range(4): metti('rullante', bt(o + 30 + i * .5), rulla_[i % 2], 0, .3 + .12 * i, .25)
    k in (1, 3, 6) and metti('schianto', bt(o), schianto_, .2, .5, .3)
vib = lam('vibrafono'); colpi(T, leggi(MA, 0, .82), vib, -.08, 1., .5); fiati('flauto', leggi(MA, 0, .5), 'flauto', .25, .6, .5, 2)
fiati(T, leggi(MA, 32, .82), 'sordina', .08, 1., .5, 3); colpi(T, leggi(MA, 32, .68), vib, -.15, .5, .5); coppia(ST, T, leggi(MB, 64, .80), 'sax', .05, 1., .6, 5, .02, .08)
colpi('risposte', [e for e in leggi('-/h -/e C6/e Ab5/q | -/h -/e D6/e Bb5/q | -/w | -/h G5/e C6/e Eb6/q | -/h Ab5/e D6/e F6/q | -/h F5/e Ab5/e B5/q | -/h -/e G5/e Bb5/q | G5/e Bb5/e Db6/e E6/e G6/h', 64, .6)], vib, -.4, .8, .6)
sezione(ST, T, [x for b, d, m, v, s in leggi(MA, 96, .84) for x in ((b, d, m, v, s), (b, d, m - 12, v * .8, s))], 'tromba', .0, 1., .5, 7, .25); fiati(T, leggi(MA, 96, .6), 'flauto', .2, .4, .5, 8); colpi('risposte', leggi('-/w | -/w | -/w | -/h C6/e. B5/e. Ab5/e. F5/e. | -/w | -/w | -/w | -/h G5/e. C6/e. Eb6/q>', 96, .7), vib, -.4, .8, .6)
fiati(T, leggi(MC, 128, .84), 'flauto', .1, 1., .6, 9); colpi(T, leggi(MC, 128, .6), vib, -.2, .45, .6); sezione(ST, 'ottoni', leggi('-/h* -/e G4+Bb4+Eb5/e.> | -/w | -/h* -/e A4+C5+Eb5/e.> | -/w | Ab4+C5+Eb5/e.> -/e -/h* | -/w | G4+A4+Eb5/e.> -/e -/h* | F4+Ab4+B4/q. -/h*', 128, .8), 'tromba', .3, 1., .5, 11, .3)
coppia(ST, T, leggi(MB, 160, .84), 'sax', .05, 1., .6, 13, .02, .08); fiati(T, leggi(MB, 160, .55, 12), 'flauto', .2, .35, .6, 14)
sezione(ST, T, [x for b, d, m, v, s in leggi(MA, 192, .92) for x in ((b, d, m, v, s), (b, d, m - 12, v * .85, s))], 'tromba', .0, 1., .5, 15, .25); fiati('baritono', leggi(MA, 192, .8, -24), 'basson', -.2, .8, .3, 16); colpi(T, leggi(MA, 192, .7, 12), vib, -.15, .4, .5)
if __name__ == '__main__': ST.esci(os.path.join(W, 'spia'), dict(melodia=-11, flauto=-20, basso=-16.5, baritono=-17, piano=-19.5, archi=-19, piatto=-25, piattini=-29, spazzole=-25, dita=-26, bongo=-21, rullante=-25, schianto=-28, risposte=-17, ottoni=-16), [-1.6, -1, -1, -.4, -1.2, -.6, 0], 1.3, 5200, 1.7)
