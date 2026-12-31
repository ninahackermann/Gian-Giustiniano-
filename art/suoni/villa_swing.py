"""(Il primo brano della villa, adesso non usato: al suo posto c'e' villa_musica.py.) "Passi nel corridoio", swing in re minore a 144 battute, clarinetto che cammina in punta di piedi, contrabbasso, pizzicati, schiocchi di dita, vibrafono,
clavicembalo, e al centro l'orologio con il theremin. Melodia e armonia nostre, suonate da orchestra.py. python villa_musica.py cartella -> villa.wav, villa.mp3"""
from orchestra import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Studio(144., 48, .64); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, arco, metti = ST.colpi, ST.fiati, ST.arco, ST.metti
# ---------- il giro del tema ----------
ACC = dict(Dm6='F4+A4+B4', Bh='F4+A4+D5', Bb7='F4+Ab4+D5', A7='E4+G4+C#5', E7='D4+F4+G#4', Gm6='E4+G4+Bb4', Gm7='F4+A4+Bb4', C7='E4+G4+Bb4', Fj='E4+A4+C5', Bbj='F4+A4+D5', Eh='G4+Bb4+D5', Dm='F4+A4+D5', DmM='E4+A4+C#5', Dm7='F4+A4+C5')
A = ['Dm6', 'Bh', 'Bb7', 'A7', 'Dm6', 'E7', ('Gm6', 'A7'), 'Dm6']; B = ['Gm7', 'C7', 'Fj', 'Bbj', 'Eh', 'A7', 'Dm', ('Eh', 'A7')]; C = ['Dm', 'DmM', 'Dm7', 'Bh', 'Bbj', 'Gm6', 'Eh', 'A7']
BA = 'D2/q F2/q A2/q B2/q | B1/q D2/q F2/q A2/q | Bb1/q D2/q F2/q Ab2/q | A1/q C#2/q E2/q G2/q | D2/q A1/q D2/q F2/q | E2/q G#2/q B2/q D3/q | G2/q Bb2/q A2/q C#2/q | D2/q A2/q D2/q C#2/q'
BA2 = 'D2/q E2/q F2/q A2/q | B2/q A2/q F2/q D2/q | Bb1/q F2/q Bb2/q Ab2/q | A2/q G2/q E2/q C#2/q | D2/q F2/q A2/q D3/q | E3/q D3/q B2/q G#2/q | G2/q E2/q A2/q G2/q | D2/q A1/q B1/q C#2/q'
BB = 'G1/q Bb1/q D2/q F2/q | C2/q E2/q G2/q Bb2/q | F2/q E2/q D2/q C2/q | Bb1/q D2/q F2/q A2/q | E2/q G2/q Bb2/q D3/q | A2/q G2/q E2/q C#2/q | D2/q F2/q A2/q D3/q | E2/q Bb1/q A1/q C#2/q'
BC = 'D2/h A2/h | C#2/h A2/h | C2/h A2/h | B1/h F2/h | Bb1/h F2/h | G1/h E2/h | E2/h Bb1/h | A1/q C#2/q E2/q G2/q'
T1 = 'D4/e. -/e F4/e. -/e A4/e> Bb4/e A4/e. -/e | -/e G#4/e A4/e> F4/e D4/q -/q | D4/e. -/e F4/e. -/e Ab4/e> A4/e Ab4/e. -/e | -/e G4/e G#4/e> E4/e C#4/q* -/e | D4/e. -/e F4/e. -/e A4/e D5/e> C#5/e. -/e | -/e C5/e B4/e> G#4/e F4/q E4/q | Bb4/e> A4/e G4/e E4/e C#4/e E4/e G4/e A4/e | F4/e> D4/e. -/q -/h'
T2 = 'D4/e. -/e F4/e. -/e A4/e> Bb4/e A4/e F4/e | D4/e. G#4/e A4/e> F4/e D4/q -/e A4/e | Ab4/e> F4/e D4/e. -/e Ab4/e A4/e> Ab4/e F4/e | E4/e G4/e G#4/e> E4/e C#4/q -/q | D4/e. -/e F4/e. -/e A4/e D5/e F5/e> D5/e | C5/e B4/e> G#4/e F4/e E4/q -/e E4/e | G4/e Bb4/e D5/e E5/e> C#5/e Bb4/e G4/e E4/e | F4/e> D4/e. -/q -/h'
MB = 'D5/h* C5/q | Bb4/h E4/q G4/q | C5/h* Bb4/q | A4/h D4/q F4/q | Bb4/q* A4/e G4/q E4/q | C#5/h Bb4/q G4/q | A4/h* F4/q | E4/q G4/q Bb4/q C#5/q'
MC = 'A4/w | -/q A4/q C#5/q E5/q | D5/h* C5/q | B4/w | Bb4/h D5/q F5/q | E5/h* D5/q | D5/h Bb4/h | C#5/h* -/q'
OSSA = '-/h D5/e F5/e A5/e D6/e> | -/w | -/h -/q A5/e F5/e | D5/e F5/e> -/q B5/e A5/e F5/e D5/e | -/w | -/h -/e Bb5/e G5/e E5/e | -/h -/e G5/e Bb5/e> D6/e | C#6/e A5/e G5/e E5/e C#5/e. -/e -/q'
for t in (BA, BA2, BB, BC, T1, T2, MB, MC, OSSA): assert abs(lunga(t) - 32) < 1e-6, (lunga(t), t[:40])
def giro_(k, chi): return [(k * 32 + j * 4 + z * 2, 4 / (1 if isinstance(c, str) else 2), n) for j, c in enumerate(chi) for z, n in enumerate([c] if isinstance(c, str) else c)]
def note_(n): return [m for _, _, m, _, _ in leggi(ACC[n] + '/q')]
for k, (chi, ba, v) in enumerate([(A, BA, .80), (A, BA2, .84), (B, BB, .78), (A, BA2, .86), (C, BC, .74), (A, BA, .92)]):
    colpi('basso', leggi(ba, k * 32, v), cor, -.05, .74, .08); o = k * 32
    # accompagnamento: pizzicati corti sul 2 e sul levare del 3; nella B il clavicembalo in arpeggio; nell'orologio solo un tremolo piano
    for b, d, n in giro_(k, chi):
        N = note_(n)
        if k not in (2, 4):
            for q, w in ((1, .50), (2.5, .42)) if d == 4 else ((1, .50),):
                for i, m in enumerate(N): colpi('pizzicati', [(b + q, .4, m, w, True)], piz('viole' if i < 2 else 'violini'), -.45 + .12 * i, 1.0, .45)
        elif k == 2:
            S = [N[0] - 12, N[0], N[1], N[2], N[0] + 12, N[2], N[1], N[0]]
            for i in range(int(d * 2)): colpi('cembalo', [(b + i * .5, .5, S[i], .50 + .12 * (i % 4 == 0), False)], cem, .42, .46, .40)
        else:
            for i in range(int(d * 2)): colpi('pizzicati', [(b + i * .5, .3, N[i % 3], .26 + .10 * (i % 2 == 0), True)], piz('violini'), .38, 1.0, .6)
    # mano destra: schiocchi sul 2 e sul 4, spazzole, il piatto che va avanti
    for j in range(32):
        if k != 4 and j % 2: metti('schiocchi', bt(o + j) + rg.normal() * .002, schiocco(j), .22, .62, .5); metti('spazzole', bt(o + j), spazzola(j), -.15, .40, .3)
        if k in (1, 3, 5): metti('piatto', bt(o + j), piatto(j), .35, .23 if j % 2 == 0 else .30, .3); (metti('piatto', bt(o + j + .5), piatto(j + 1), .35, .15, .3) if j % 2 else None)
        if k in (0, 2) : metti('spazzole', bt(o + j), fruscio(round(Q * 1.02, 2)), -.3 + .2 * (j % 2), .42, .2)
        if k == 4: metti('orologio', bt(o + j), legno(j % 2 == 0), -.28 if j % 2 else .28, .34 if j % 2 else .42, .75)
        if k != 4 and j % 8 == 0: metti('cassa', bt(o + j), cassa(.5), 0, .30, .05)
clar = lambda t, k, v, tr=0: leggi(t, k * 32, v, tr)
T = 'melodia'
fiati(T, clar(T1, 0, .76), 'clarinetto', -.10, 1.05); fiati(T, clar(T2, 1, .80), 'clarinetto', -.10, 1.05, seme=2)
colpi('risposte', leggi('-/h D5/e. F5/e. A5/e. D6/e.', 28, .66), piz('violini'), .30, 1.1, .5); colpi('risposte', leggi('-/h A5/e G#5/e A5/e. -/e', 60, .7), lam('vibrafono'), .35, .62, .5)
for b, t in ((36, '-/h -/q D5/e. C5/e.'), (44, '-/h -/q E5/e. C#5/e.'), (52, '-/h -/q B5/e. G#5/e.')): colpi('risposte', leggi(t, b, .56), lam('vibrafono'), .35, .55, .5)
arco('archi', leggi(MB, 64, .55), .10, .95, seme=11); colpi(T, leggi(MB, 64, .66, 12), lam('vibrafono'), .20, .62, .6)
fiati('risposte', leggi('-/w | -/h -/e C5/e. D5/e. E5/e. | F5/q. -/h* | -/h -/e A4/e. C5/e. D5/e. | -/w | -/h -/e E5/e. G5/e. E5/e. | F5/q. -/h* | -/w', 64, .58), 'clarinetto', -.25, .85, seme=4)
fiati('fagotto', clar(T1, 3, .74, -12), 'fagotto', .18, .42, seme=5); fiati(T, clar(T1, 3, .72), 'clarinetto', -.18, .92, seme=6); fiati('risposte', leggi('-/w | -/h -/q F5/e. A5/e. | -/w | -/h -/q E5/e. G5/e. | -/w | -/h -/q D5/e. F5/e. | -/w | -/h A5/e. -/e A5/e.> -/e', 96, .60), 'sordina', .30, .30, .5, seme=7)
fiati(T, leggi(MC, 128, .66), 'theremin', .06, 1.10, 1.0, seme=8); colpi('risposte', leggi(OSSA, 128, .66), lam('xilofono'), -.35, .80, .55); arco('archi', [(128 + 4 * j, 4, m, .40, False) for j, m in enumerate([62, 61, 60, 59, 58, 55, 64, 57])], -.15, .55, seme=17)
metti('timpano', bt(128), timpano(38, .8), 0, .24, .8); metti('timpano', bt(144), timpano(34, .7), 0, .22, .8); metti('timpano', bt(156), rullo(4 * Q, .08, .55), .1, .20, .5); metti('timpano', bt(160), timpano(38, 1.), 0, .28, .8)
fiati(T, clar(T1, 5, .84, 12), 'clarinetto', -.18, .80, seme=9); fiati(T, clar(T1, 5, .74), 'sordina', .16, .30, .45, seme=10); fiati('fagotto', clar(T1, 5, .70, -12), 'fagotto', .30, .34, seme=12); colpi(T, clar(T1, 5, .46, 24), lam('glocken'), .40, .16, .6)
colpi('risposte', leggi('-/h A4/e. D5/e. F5/e. A5/e.', 188, .70), piz('violini'), .30, 1.1, .5); metti('timpano', bt(188), timpano(38, .9), 0, .24, .8)
if __name__ == '__main__': ST.esci(os.path.join(W, 'villa'), 1.25, 4000, 2.0)
