"""Il brano di Marzapane: "Il forno che ride", una filastrocca in do maggiore a 138 battute: celesta e flauto, pizzicati che fanno um-pa, triangolo; al centro la strega (fagotto in punta di scarpe, clarinetto che ridacchia, xilofono).
Melodia e armonia nostre, suonate da orchestra.py. python dolci_musica.py cartella -> dolci.wav, dolci.mp3"""
from orchestra import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Studio(138., 48, .5); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, arco, metti = ST.colpi, ST.fiati, ST.arco, ST.metti; T = 'melodia'
ACC = dict(C='G4+C5+E5', Am='A4+C5+E5', F='A4+C5+F5', G7='G4+B4+F5', Cd='G4+Bb4+E5', Dm='F4+A4+D5', Fm6='Ab4+C5+D5', A7='G4+A4+C#5', D7='F#4+A4+C5', F7='A4+C5+Eb5', Dm6='F4+A4+B4', E7='E4+G#4+D5', Bb7='F4+Ab4+D5'); BAS = dict(C=(36, 43), Am=(33, 40), F=(41, 36), G7=(43, 38), Cd=(37, 43), Dm=(38, 33), Fm6=(41, 36), A7=(33, 37), D7=(38, 42), F7=(41, 45), Dm6=(38, 41), E7=(40, 35), Bb7=(34, 41))
A = ['C', 'Am', 'F', 'G7', 'C', ('Cd', 'Dm'), ('Dm', 'G7'), 'C']; B = ['F', 'Fm6', 'C', 'A7', 'D7', 'G7', ('C', 'Am'), ('Dm', 'G7')]; S = ['Am', 'F7', 'Dm6', 'E7', 'Am', 'Bb7', ('Dm6', 'E7'), ('Am', 'G7')]
T1 = 'E5/e. G5/e. C6/q> B5/e G5/e A5/q. | E5/e. A5/e. C6/q> B5/e A5/e F#5/q. | F5/e. A5/e. C6/q> D6/e C6/e A5/q. | G5/e. B5/e. D6/q> F6/e D6/e B5/q. | E5/e. G5/e. C6/q> E6/e D6/e C6/q. | C#6/e Bb5/e G5/q. A5/e F5/e D5/q. | F5/e A5/e D6/e> C6/e B5/e G5/e A5/e B5/e | C6/q.> G5/e. E5/e. C5/q. -/q'
T2 = 'E5/e G5/e C6/e> G5/e B5/e G5/e A5/q. | E5/e A5/e C6/e> A5/e B5/e A5/e F#5/q. | F5/e A5/e C6/e> F6/e D6/e C6/e A5/q. | G5/e B5/e D6/e> B5/e F6/e D6/e B5/q. | E5/e G5/e C6/e> E6/e G6/e E6/e C6/q. | C#6/e Bb5/e G5/e E5/e F5/e A5/e D6/q. | F5/e A5/e D6/e> C6/e B5/e G5/e A5/e B5/e | C6/q.> E6/e. G6/e. C6/q. -/q'
MB = 'A5/h* G5/q | F5/q Ab5/q D6/h | C6/q* B5/e C6/q G5/q | C#6/h E5/q A5/q | F#5/q* G5/e A5/q D6/q | B5/h* G5/q | E6/q D6/q C6/q A5/q | F5/q A5/q G5/q B5/q'
FA = 'A2/e. C3/e. E3/e. C3/e. A2/e. E3/e. A3/q. | A2/e. C3/e. Eb3/e. F3/e. A3/e. F3/e. Eb3/q. | D3/e. F3/e. B3/e. A3/e. F3/e. D3/e. B2/q. | E3/e. G#3/e. B3/e. D4/e. C4/e. B3/e. G#3/q. | A2/e. C3/e. E3/e. C3/e. A2/e. E3/e. A3/q. | Bb2/e. D3/e. F3/e. Ab3/e. Bb3/e. Ab3/e. F3/q. | D3/e. F3/e. A3/e. B3/e. G#3/e. E3/e. D3/e. B2/e. | A2/q.> -/q G3/e. F3/e. D3/e. B2/e.'
RISA = '-/h* E5/t. D#5/t. E5/t. | -/h* F5/t. E5/t. Eb5/t. | -/h* B5/t. A5/t. F5/t. | -/h -/e D5/e. E5/e.> -/e | -/h* E5/t. D#5/t. E5/t. | -/h* Ab5/t. F5/t. D5/t. | -/h -/e G#5/e. B5/e.> -/e | -/q C6/t. B5/t. A5/t. -/h'
XIL = '-/w | -/e C5/e -/e Eb5/e -/h | -/w | -/w | A4/e. -/e C5/e. -/e E5/e. -/e -/q | -/e D5/e -/e F5/e -/h | F5/e -/e A5/e -/e G#5/e -/e E5/e -/e | A5/q. -/h*'
for t in (T1, T2, MB, FA, RISA, XIL): assert abs(lunga(t) - 32) < 1e-6, (lunga(t), t[:50])
note_ = lambda n: [e[2] for e in leggi(ACC[n] + '/q')]
def cala(chi): return [(j * 4 + z * 2, 4 / (1 if isinstance(c, str) else 2), n) for j, c in enumerate(chi) for z, n in enumerate([c] if isinstance(c, str) else c)]
for k, (chi, v) in enumerate([(A, .70), (A, .74), (B, .66), (A, .78), (S, .70), (A, .86)]):
    o = k * 32
    for b, d, n in cala(chi): # um-pa: celli e contrabbasso sul battere, violini sul levare
        a, c = BAS[n]
        for i in range(int(d / 2)): m = a if i % 2 == 0 else c; colpi('basso', [(o + b + i * 2, 1., m, v, True)], cor, 0, .72, .12); colpi('celli', [(o + b + i * 2, .5, m + 12, v, True)], piz('celli'), .25, .92, .4)
        for i in range(int(d)):
            for z, m in enumerate(note_(n)): colpi('um-pa', [(o + b + i + (.5 if k != 4 else 0) , .3, m, (.46 if i % 2 else .38) * v / .7, True)], piz('viole' if z == 0 else 'violini'), -.40 + .18 * z, 1.25, .5) if k != 4 or i % 2 else None
    for j in range(32):
        if j % 8 == 7 and k != 4: metti('triangolo', bt(o + j), triangolo(True), .45, .22, .5)
        elif j % 2 and k in (1, 3, 5): metti('triangolo', bt(o + j), triangolo(False), .45, .24, .4)
        if k in (1, 3, 5): metti('sonagli', bt(o + j + .5), sonagli(j), -.35, .24, .3); (metti('sonagli', bt(o + j), sonagli(j + 1), -.35, .17, .3))
        if k != 2 and j % 2: metti('spazzole', bt(o + j), spazzola(j), -.1, .38, .3)
        if k != 4 and j % 4 == 0: metti('cassa', bt(o + j), cassa(.5), 0, .26, .05)
        if k == 4 and j % 4 == 2: metti('legno', bt(o + j), legno(j % 8 == 2), -.3 if j % 8 == 2 else .3, .36, .8)
colpi(T, leggi(T1, 0, .72), lam('celesta'), -.12, .92, .5); fiati('flauto', leggi(T1, 0, .46), 'flauto', .14, .50, .6, seme=2)
fiati(T, leggi(T2, 32, .74), 'flauto', .12, .82, .55, seme=3); colpi('celesta', leggi(T2, 32, .60, 12), lam('glocken'), -.25, .22, .6); colpi('celesta', leggi(T2, 32, .60), lam('celesta'), -.15, .60, .5); fiati('risposte', leggi('-/w | -/w | -/w | -/h -/q G4/e. B4/e. | C5/q. -/h* | -/w | -/w | -/h E4/e. G4/e. C5/e. -/e', 32, .60), 'clarinetto', -.30, .85, seme=4)
arco(T, leggi(MB, 64, .60), .05, 1.0, .7, seme=5); fiati('flauto', leggi(MB, 64, .52, 12), 'flauto', .25, .55, .7, seme=6)
for b, d, n in cala(B): N = note_(n); [colpi('celesta', [(64 + b + i * .5, .5, (N + [N[0] + 12])[[0, 1, 2, 3, 2, 1][i % 6]] + 12, .36, False)], lam('celesta'), -.40, .46, .6) for i in range(int(d * 2))]
colpi(T, leggi(T1, 96, .76), lam('celesta'), -.12, .85, .5); fiati(T, leggi(T1, 96, .66, -12), 'clarinetto', .15, .80, .5, seme=7); fiati('fagotto', leggi('C3/q. -/q E3/q. -/q | A2/q. -/q C3/q. -/q | F2/q. -/q A2/q. -/q | G2/q. -/q B2/q. -/q | C3/q. -/q E3/q. -/q | C#3/q. -/q D3/q. -/q | D3/q. F3/q. G3/q. B2/q. | C3/q. G2/q. C3/q. -/q', 96, .62), 'fagotto', .30, .34, .4, seme=8)
fiati(T, leggi(FA, 128, .78), 'fagotto', -.05, .56, .5, seme=9); fiati('risate', leggi(RISA, 128, .66), 'clarinetto', .35, .95, .6, seme=10); colpi('risate', leggi(XIL, 128, .62), lam('xilofono'), -.35, .75, .6); metti('timpano', bt(156), rullo(4 * Q, .06, .5), .1, .20, .5); metti('timpano', bt(160), timpano(36, .9), 0, .22, .7); metti('triangolo', bt(160), triangolo(True), .4, .22, .6)
colpi(T, leggi(T2, 160, .72, 12), lam('glocken'), -.20, .30, .6); colpi(T, leggi(T2, 160, .78), lam('celesta'), -.12, .72, .5); fiati(T, leggi(T2, 160, .76), 'flauto', .15, .66, .5, seme=11); fiati('risposte', leggi(T1, 160, .60, -12), 'clarinetto', .30, .62, .5, seme=12); fiati('fagotto', leggi('C3/q. G2/q. E3/q. G2/q. | A2/q. E3/q. C3/q. E3/q. | F2/q. C3/q. A2/q. C3/q. | G2/q. D3/q. B2/q. D3/q. | C3/q. G2/q. E3/q. G2/q. | C#3/q. G3/q. D3/q. A2/q. | D3/q. F3/q. G3/q. B2/q. | C3/q. G2/q. C3/q. -/q', 160, .64), 'fagotto', .30, .30, .4, seme=13); metti('timpano', bt(188), timpano(36, .8), 0, .20, .7)
if __name__ == '__main__': ST.esci(os.path.join(W, 'dolci'), 1.5, 5200, 2.0)
