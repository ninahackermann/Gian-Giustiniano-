"""Il brano di Capovolta: "Il viale allo specchio", in sei ottavi: un tema semplice che cambia casa per terze maggiori (do, mi, la bemolle, e di nuovo do: come la gravita' che gira),
poi lo stesso tema guardato allo specchio (ogni nota che saliva scende, e l'armonia con lei), e alla fine tutti e due insieme, il tema e il suo riflesso. Celesta, pizzicati, archi, corno, e un orologio.
Melodia e armonia nostre, suoni fatti tutti da qui. python capovolta_musica.py cartella -> capovolta.wav, capovolta.mp3"""
from mondo import *
W = sys.argv[1] if len(sys.argv) > 1 else '.'; ST = Banda(384., 120, .5); Q, L, bt = ST.Q, ST.L, ST.bt; colpi, fiati, metti = ST.colpi, ST.fiati, ST.metti; T = 'melodia' # 80 battute di sei ottavi: qui un battito e' un ottavo
SCALA = [0, 2, 4, 5, 7, 9, 11]; DIA = ['C', 'D', 'E', 'F', 'G', 'A', 'B']
def specchio(testo, asse=('E', 5)): # la stessa melodia girata intorno a una nota: di quanto saliva, scende
    a = DIA.index(asse[0]) + 7 * asse[1]; return re.sub(r'([A-G])(\d)', lambda m: (lambda k: DIA[k % 7] + str(k // 7))(2 * a - (DIA.index(m[1]) + 7 * int(m[2]))), testo)
def tono(chi, t): # gli accordi un po' piu' su
    N = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']; f = lambda s: re.sub(r'([A-G][#b]?)', lambda m: N[(nome_(m[1]) + t) % 12], s, count=1) if '/' not in s else '/'.join(f(x) for x in s.split('/')); return [tuple(f(x) for x in c) if isinstance(c, tuple) else f(c) for c in chi]
#      1              2           3              4          5                 6             7               8      9               10               11               12          13                14             15                   16
MEL = 'G5/h* E5/q F5/q G5/q | C6/h* B5/h G5/q | A5/h* E5/q A5/q B5/q | C6/h* A5/h* | F5/h* A5/q G5/q F5/q | E5/h* C5/h* | D5/h* F5/q E5/q D5/q | G5/w* | G5/h* E5/q F5/q G5/q | E6/h* D6/h C6/q | D6/h* A5/q B5/q C6/q | B5/h* G5/h* | E5/q G5/q B5/q E6/h B5/q | C6/q A5/q E5/q C5/h* | D5/h F5/q E5/h D5/q | C5/w*'
ARM = ['C', 'C/E', 'Am7', 'Am7/G', 'Fmaj7', 'Am7', 'Dm7', 'G7', 'C', 'C/Bb', 'Dm7', 'G7', 'Em7', 'Am7', ('Dm7', 'G7'), 'C']
RIF = specchio(MEL); ARR = ['C', 'Am7', 'Em7', 'Em7/D', 'G7', 'Em7', 'Fmaj7', 'Dm7', 'C', 'Fmaj7', 'G7', 'Dm7', 'Am7', 'Em7', ('G7', 'Dm7'), 'C'] # nello specchio la dominante diventa la sottodominante
INS = ['C', 'C/E', 'Am7', 'Em7', 'Fmaj7', 'Am7', 'Dm7', 'Gsus', 'C', 'Fmaj7', 'Dm7', 'Gsus', 'Em7', 'Am7', ('Dm7', 'Gsus'), 'C'] # e questa li tiene insieme tutti e due
if 'sus' not in QUAL: QUAL['sus'] = (0, 5, 7, 10)
if 'maj7' not in QUAL: QUAL['maj7'] = (0, 4, 7, 11)
cel, glo, vib = lam('celesta'), lam('glocken'), lam('vibrafono'); giusta('tema', MEL, ARM, 6.); giusta('riflesso', RIF, ARR, 6.)
def fino(chi, ult): return chi[:-1] + [(chi[-1], ult)] # l'ultima battuta apre la porta alla casa dopo
CASE = [(fino(ARM, 'B7'), 0, .66), (fino(tono(ARM, 4), 'Eb7'), 4, .76), (fino(tono(ARM, -4), 'G7'), -4, .86), (fino(ARR, 'G7'), 0, .68), (fino(INS, 'G7'), 0, .95)]
for k, (chi, t, v) in enumerate(CASE):
    o = k * 96; pieno = k in (2, 4); aria = k == 3; R = righe(chi, o, 6.)
    for j, (b, d, n) in enumerate(R):
        a, c = fond(n, 41), quinta(n, 41); N = stretto(n, 64, 4); mezza = d < 5
        if not aria: colpi('basso', [(b, 2.6, a, v, False)] + ([] if mezza else [(b + 3, 1.7, c, v * .82, False), (b + 5, .9, a if j % 2 else c, v * .6, True)]), cor, 0, 1., .15); colpi('celli', [(b, 1.2, a + 12, v * .8, True)] + ([] if mezza else [(b + 3, 1.2, c + 12, v * .62, True)]), piz('celli'), .2, .8, .4)
        else: colpi('basso', [(b, 4.2, a + 12, v * .8, False)], cor, 0, .9, .35)
        # l'accompagnamento: una battuta sale e quella dopo scende
        P = sorted({a + 24, *stretto(n, 69, 4)}); P = (P * 2)[:4] if len(P) < 4 else P[:4]; S = [0, 1, 2, 3, 2, 1] if j % 2 == 0 else [3, 2, 1, 0, 1, 2]
        if aria: S = [3 - q for q in S]
        colpi('arpa', [(b + i, 1.3, P[S[i]] + (12 if aria else 0), v * (.70 if i in (0, 3) else .50), False) for i in range(3 if mezza else 6)], arpa, .38, .8, .6)
        colpi('pizzicato', [(b + i, .4, m, v * (.66 if i % 3 == 1 else .50), True) for i in ((1, 2) if mezza else (1, 2, 4, 5)) for m in N[-3:]], piz('viole'), -.3, .8, .4)
        if k in (1, 2, 4): sezione(ST, 'archi', [(b, d - .1, m, .60 if pieno else .44, False) for m in stretto(n, 66, 4)[:3]], 'archi', 0, 1., .9, 60 + j, .8)
        if aria and j % 2 == 0: fiati('tremito', [(b, 11.6, m, .42, False) for m in stretto(n, 76, 4)[:2]], 'archi', -.2, .7, .9, 40 + j)
    batti(ST, 'orologio', 'X.....o.....', lambda i: legno(i % 2), o, 96, -.25, .50, .55, .5); batti(ST, 'orologio', '...x...o', lambda i: legno(1), o, 96, .30, .16, .6, .75) # il battito, e un secondo orologio piu' lontano, che va per conto suo
    batti(ST, 'triangolo', 'x...........o...........', triangolo(1), o, 96, .5, .30, .6, .5)
    if k: batti(ST, 'sale', '-.o.-.o.' if not aria else 'o.......', shaker, o, 96, -.45, .34, .3, .75)
    if k in (1, 2, 4): batti(ST, 'cassa', 'X.....o.....', cassa(), o, 96, 0, .50, .12, .5); batti(ST, 'rullante', '......X...o.' if pieno else '......x.....', lambda i: bordo_, o, 96, .12, .32, .35, .5)
    if pieno: batti(ST, 'timpano', 'X...........o...........', timpano(41 if t == 0 else 44, .8), o, 96, 0, .42, .4, .5); batti(ST, 'piatti', '..o...o...o.', chara, o, 96, .3, .22, .4, .5); metti('schianto', bt(o), schianto_, .2, .45, .5)
# 1. in do: la celesta sola, e una risposta
colpi(T, leggi(MEL, 0, .86), cel, -.05, 1., .6); colpi(T, leggi(MEL, 0, .46, 12), glo, .15, .30, .7)
fiati('risposte', leggi('-/w* | -/w* | -/w* | -/h* C5/q E5/q G5/q | -/w* | -/h* E5/q G5/q A5/q | -/w* | -/q B4/q D5/q F5/q E5/q D5/q | -/w* | -/w* | -/w* | -/q G4/q B4/q D5/h F5/q | -/w* | -/w* | -/w* | -/q G4/q B4/q F#5/h* ', 0, .66), 'clarinetto', .3, 1., .8, 7)
# 2. in mi: il flauto, la celesta gli va dietro
fiati(T, leggi(MEL, 96, .84, 4), 'flauto', .05, 1., .7, 3); colpi(T, leggi(MEL, 96, .58, 4), cel, -.15, .7, .6); fiati('contro', leggi('E4/w* | G4/w* | C5/h* B4/h* | A4/w* | A4/w* | C5/h* A4/h* | F4/w* | B4/h* G4/h* | C5/w* | G4/h* Bb4/h* | A4/w* | D5/h* B4/h* | G4/w* | C5/h* A4/h* | F4/h* G4/h* | E4/w*', 96, .70, 4), 'corno', -.2, 1., .8, 13)
# 3. in la bemolle: i violini, caldi
ST.arco(T, leggi(MEL, 192, .92, -4), .0, 1., .8, 9); ST.arco(T, leggi(MEL, 192, .72, -16), -.15, .6, .8, 11); fiati('contro', leggi('E5/w* | E5/h* D5/h* | C5/h* E5/h* | E5/h* C5/h* | C5/h* A4/h* | C5/h* E5/h* | F5/h* D5/h* | D5/h* B4/h* | E5/w* | G5/h* E5/h* | F5/h* D5/h* | D5/h* F5/h* | G5/w* | E5/h* C5/h* | F5/h* F5/h* | E5/w*', 192, .74, -4), 'corno', .2, 1., .8, 15); colpi('scintille', leggi(MEL, 192, .46, 8), glo, .3, .5, .7)
# 4. lo specchio: la melodia girata, in alto, quasi senza peso
colpi(T, leggi(RIF, 288, .78, 12), vib, -.1, 1., .8); fiati(T, leggi(RIF, 288, .74, 12), 'flauto', .12, .8, .8, 17); colpi('scintille', leggi(RIF, 288, .50, 24), glo, .3, .5, .8)
# 5. il tema e il suo riflesso, insieme
ST.arco(T, leggi(MEL, 384, .95), .0, 1., .8, 19); fiati(T, leggi(MEL, 384, .66, 12), 'flauto', .1, .4, .7, 21); fiati('riflesso', leggi(RIF, 384, .84), 'corno', -.25, 1., .8, 23); colpi('riflesso', leggi(RIF, 384, .74, 12), cel, -.3, 1., .7)
if __name__ == '__main__':
    print('ACCORDI', ' '.join(''.join('0123456789ab'[(r + x) % 12] for x in q[:4]) for chi, t, v in CASE for c in chi for n in (c if isinstance(c, tuple) else (c, c)) for r, q, _ in [sigla(n)])) # per il gioco (music.js): le note di ogni mezza battuta
    ST.esci(os.path.join(W, 'capovolta'), dict(melodia=-11, contro=-18, riflesso=-15.5, risposte=-17, basso=-19, celli=-20, pizzicato=-19.5, arpa=-18, archi=-19, tremito=-23, orologio=-25, triangolo=-30, sale=-30, cassa=-25, rullante=-29, timpano=-27, piatti=-31, schianto=-31, scintille=-23), [-1.6, -1.1, -.3, -1.2, 0], 2.1, 5600, 2.1)
