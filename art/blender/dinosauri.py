"""I dinosauri che si muovono nella pista Origini: il gigante che attraversa la strada, il titanosauro che fa da ponte sul burrone, il tirannosauro che
rincorre il kart, i triceratopi a passeggio, i piccoli Sinosauropteryx; e poi le radici e i massi dei bordi. Zampe in due pezzi (coscia, stinco): le muove il gioco.
blender --background --python dinosauri.py -- cartella [subito]     misure in metri, gia' alla grandezza del gioco; davanti = -y"""
import sys, os
W = sys.argv[sys.argv.index('--') + 1]; T0_ = open(W + '/origini.py', encoding='utf-8').read(); exec(T0_[:T0_.index('# ================= I MICROBI')])
sc.render.threads_mode = 'FIXED'; sc.render.threads = 6
def lin(a, b, n): return [a + (b - a) * i / (n - 1) for i in range(n)]
def arto(P, r, m, n=4, lati=18): C = curva(P, n); k = len(C); xs = [i / (len(r) - 1) for i in range(len(r))]; return tubo(C, [float(np.interp(i / (k - 1), xs, r)) for i in range(k)], m, lati)
def pezzo(nome, p, L): perno(nome, p, [x for x in L if x])
def pelle(dorso, fianco, pancia, bande=0, fr=1., macchie=.25, s=.3, muschio=None): # colore secondo l'altezza e il verso: dorso scuro, pancia chiara, bande irregolari
    D_, F_, P_ = map(np.array, (dorso, fianco, pancia))
    def f(p, n, c):
        k = n.z * .5 + .5; q = D_ * max(0, k - .5) * 2 + F_ * (1 - abs(k - .5) * 2) + P_ * max(0, .5 - k) * 2; w = max(0, sin(p.y * fr + 1.8 * nz(p, s * 1.7) + .8 * abs(p.x) * s)); q = q * (1 - bande * w ** 2 * min(1, max(0, k + .15))); q = q * (1 + macchie * nz(p, s) + .16 * nz(p, s * 4.3) + .10 * nz(p, s * 11))
        if muschio is not None: t = max(0, min(1, (nz(p, s * .9) + .5 * nz(p, s * 3.1) - .12) * 3.2)) * max(0, min(1, (n.z - .72) * 6)); q = q * (1 - t) + np.array(muschio) * (1 + .4 * nz(p, 2.)) * t
        return q
    return f
corno, unghia = mat('corno', (.50, .41, .28), .5), mat('unghia', (.17, .14, .11), .45); dentro = mat('bocca_d', (.50, .13, .11), .45)
def unghie(c, r, z, n, k, da=-60, a=60): # attorno al davanti del piede
    return [palla((c[0] + r * sin(math.radians(t)), c[1] - r * cos(math.radians(t)), z), (k, k * .8, k * 1.05), unghia, 10) for t in (lin(da, a, n) if n > 1 else [0])]
def occhione(p, r, iride, verso): d = V(verso).normalized(); P = V(p); return [palla(P, (r,) * 3, iride, 14), palla(P + d * r * .62, (r * .52, r * .52, r * .60), nero, 12), palla(P + d * r * .98 + V((0, 0, r * .34)), (r * .16,) * 3, luce_, 6)]

# ================= IL GIGANTE (un sauropode da sessanta metri) =================
nuova('gigante', 15000); ga, gb = mat('gig', (.25, .25, .19), .7), mat('gig_b', (.50, .44, .32), .7); f = pelle((.115, .125, .095), (.27, .25, .17), (.55, .48, .34), .55, .62, .3, .22)
fondi([palla((0, 0, 12.4), (3.7, 9.6, 3.9), ga, 36), palla((0, -6.4, 13.0), (3.5, 4.8, 3.9), ga, 30), palla((0, 6.6, 12.5), (3.6, 4.6, 3.7), ga, 30), palla((0, .5, 10.9), (3.2, 7.6, 3.1), gb, 30), arto([(0, -8.0, 13.4), (0, -11.0, 14.6), (0, -13.6, 16.6)], [2.9, 2.35, 1.85], ga), arto([(0, 8.4, 12.7), (0, 11.6, 12.2), (0, 14.4, 11.3)], [2.9, 2.0, 1.5], ga)] + [palla((s * 2.5, y, z), (1.7, 2.5, 3.0), ga, 20) for s in (-1, 1) for y, z in ((-6.9, 11.8), (7.0, 11.6))], .30, f, 6)
P1, P2 = (0, -13.0, 16.1), (0, -21.6, 24.6)
pezzo('collo', P1, [fondi([arto([(0, -11.6, 15.0), P1, (0, -17.0, 19.6), P2, (0, -22.6, 26.2)], [1.95, 1.88, 1.62, 1.34, 1.22], ga, 5)], .20, f, 4)])
pezzo('testa', P2, [fondi([arto([(0, -20.8, 23.2), P2, (0, -24.4, 28.0), (0, -26.4, 29.9), (0, -27.6, 30.2)], [1.36, 1.30, 1.08, .92, .86], ga, 5), palla((0, -28.3, 30.4), (.98, 1.35, .92), ga, 22), palla((0, -29.7, 30.02), (.80, 1.05, .58), ga, 20), palla((0, -28.2, 31.1), (.58, .75, .42), ga, 16)], .12, f, 4)] + [o for s in (-1, 1) for o in occhione((s * .84, -28.55, 30.72), .21, ambra, (s, -.35, .05)) + [palla((s * .26, -30.62, 30.22), (.09, .06, .07), nero, 8)]])
pezzo('mascella', (0, -28.3, 29.75), [fondi([palla((0, -29.35, 29.52), (.72, 1.22, .24), gb, 18), palla((0, -28.4, 29.70), (.78, .55, .36), gb, 14)], .10, f, 3), palla((0, -29.4, 29.70), (.56, 1.0, .10), dentro, 14)])
T1, T2 = (0, 13.8, 11.5), (0, 24.0, 7.9)
pezzo('coda', T1, [fondi([arto([(0, 12.6, 11.9), T1, (0, 19.0, 9.7), T2, (0, 25.0, 7.7)], [1.72, 1.55, 1.12, .80, .74], ga, 5)], .18, f, 4)]); pezzo('coda2', T2, [fondi([arto([(0, 23.0, 8.2), T2, (0, 29.0, 6.9), (0, 34.5, 6.9), (0, 40.0, 8.2)], [.86, .80, .50, .27, .06], ga, 5)], .12, f, 3)])
for s, l in ((-1, 'd'), (1, 's')):
    A0, A1, A2 = (s * 2.75, -7.0, 11.4), (s * 2.95, -7.0, 5.9), (s * 2.95, -7.0, .35); pezzo('coscia_a' + l, A0, [fondi([arto([(s * 2.6, -7.0, 13.4), A0, (s * 2.95, -7.0, 8.6), A1], [1.35, 1.95, 1.55, 1.20], ga), palla(A1, (1.26, 1.32, 1.35), ga, 18)], .20, f, 4)])
    pezzo('stinco_a' + l, A1, [fondi([palla(A1, (1.18, 1.22, 1.3), ga, 18), arto([A1, (s * 2.95, -7.0, 3.2), A2], [1.16, 1.00, 1.12], ga), palla((s * 2.95, -7.1, .52), (1.42, 1.50, .62), ga, 22)], .18, f, 4)] + unghie((s * 2.95, -7.1), 1.36, .34, 5, .30))
    B0, B1, B2 = (s * 2.75, 7.0, 11.2), (s * 3.0, 6.3, 5.9), (s * 3.0, 7.0, .35); pezzo('coscia_p' + l, B0, [fondi([arto([(s * 2.6, 7.4, 13.2), B0, (s * 2.98, 6.7, 8.4), B1], [1.5, 2.25, 1.80, 1.32], ga), palla(B1, (1.38, 1.42, 1.42), ga, 18)], .20, f, 4)])
    pezzo('stinco_p' + l, B1, [fondi([palla(B1, (1.28, 1.32, 1.36), ga, 18), arto([B1, (s * 3.0, 6.9, 3.2), B2], [1.26, 1.08, 1.18], ga), palla((s * 3.0, 6.85, .54), (1.52, 1.66, .64), ga, 22)], .18, f, 4)] + unghie((s * 3.0, 6.85), 1.50, .36, 4, .34))
print('RISULTATO gigante'); sys.stdout.flush()

# ================= IL PONTE: un titanosauro in piedi nel burrone (x = traverso alla strada, -y = metri dal primo ciglio, z = altezza sulla strada) =================
nuova('ponte', 26000); pa, pb = mat('ponte', (.20, .26, .31), .7), mat('ponte_b', (.60, .54, .42), .7); f = pelle((.115, .230, .205), (.200, .340, .300), (.66, .58, .40), .60, .33, .30, .13, (.105, .150, .045)); LU = 64.
def larga(t): return 10.7 + 2.3 * max(0, sin(math.pi * min(1, max(0, t)))) ** .7     # mezza larghezza e spessore del corpo: le stesse formule sono in game/core.js (dorso)
def alta(t): return 7.4 + 6.2 * max(0, sin(math.pi * min(1, max(0, t)))) ** .8
v, F_, n, m_ = [], [], 40, 45
for i in range(m_):
    q = -4.5 + (LU + 9) * i / (m_ - 1); t = q / LU; w, h = larga(t), alta(t); e = min(1, max(0, (q + 4.5) / 3.5), max(0, (LU + 4.5 - q) / 3.5)); e = .55 + .45 * math.sqrt(e)
    for j in range(n): a = TAU * j / n; c_, s_ = cos(a), sin(a); r = (abs(c_) ** 3 + abs(s_) ** 3) ** (-1 / 3); v.append((w * e * r * c_, -q, -h / 2 + h / 2 * r * s_ + .10 * max(0, 1 - abs(w * r * c_) / 1.1) * (1 if s_ > 0 else 0) * (.5 + .5 * cos(q * TAU / 3.2)) - .03))
F_ = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m_ - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple((m_ - 1) * n + j for j in range(n))]; busto = ogg(mesh(v, F_), pa); L = [busto]
L += [palla((0, -30, -9.6), (9.6, 19, 5.6), pb, 34)] + [palla((s * x, y, -8), (3.6, 6.4, 7.0), pa, 22) for s in (-1, 1) for x, y in ((8.6, -12.5), (8.4, -51))]
for s in (-1, 1): # quattro colonne fino al fiume
    for y, k in ((-12.5, 1), (-51, 0)): L += [arto([(s * 8.4, y, -7), (s * 9.3, y - 1.0 + k * 2.0, -16.5), (s * 9.0, y, -29.5)], [4.3, 3.3, 2.75, 3.0], pa), palla((s * 9.25, y - .8 + k * 1.6, -17.5), (3.35, 3.5, 3.0), pa, 20), palla((s * 9.0, y - .3, -28.6), (3.7, 4.1, 1.5), pa, 22)]
L += [arto([(-6.0, -4.5, -4.2), (-13.0, -7.5, -4.6), (-19.5, -4.0, -1.0), (-25.5, 3.5, 3.1), (-31.0, 8.6, 3.4)], [4.6, 3.9, 3.0, 2.35, 2.05], pa, 6), arto([(6.0, -LU + 4, -4.0), (12.0, -LU - 1.0, -1.6), (17.4, -LU - 5.0, 3.6), (20.2, -LU - 7.4, 9.0)], [5.0, 4.1, 3.05, 2.55], pa, 6)]
fondi(L, .42, f, 5); [unghie((s * 9.0, y - .3), 3.7, -29.0, 4, .85) for s in (-1, 1) for y in (-12.5, -51)]
R2 = random.Random(5) # le placche ossee dei titanosauri: una fila per lato, come un parapetto
for s in (-1, 1):
    for i in range(17):
        q = 2.0 + 3.75 * i; w, h = larga(q / LU), alta(q / LU); x = 9.9 if 2 < i < 14 else 9.55; z = -h / 2 + h / 2 * max(0, 1 - (x / w) ** 3) ** (1 / 3); g = (1.75 + .75 * R2.random()) * (1.0 if i % 2 else .72); b_ = V((s * x, -q, z - .25)); u = V((s * .34, R2.uniform(-.10, .22), 1)).normalized(); o = tubo([b_, b_ + u * g * .30, b_ + u * g * .68, b_ + u * g], [.86 * g / 2, .66 * g / 2, .33 * g / 2, .03], corno, 9); o.data.transform(Matrix.Translation(b_) @ Matrix.Diagonal((.55, 1.25, 1, 1)) @ Matrix.Translation(-b_))
        if i % 2: x2 = 11.2; z2 = -h / 2 + h / 2 * max(0, 1 - (min(x2, w * .995) / w) ** 3) ** (1 / 3); palla((s * (min(x2, w) + .1), -q - 1.8, z2 - .2), (.55, .75, .55), corno, 10)
N1, N2 = (19.9, -LU - 7.0, 8.4), (18.8, -LU - 7.6, 21.4)
pezzo('collo', N1, [fondi([arto([(18.6, -LU - 6.0, 6.0), N1, (21.4, -LU - 8.8, 14.5), N2, (17.6, -LU - 6.8, 23.2)], [2.75, 2.62, 2.25, 1.95, 1.85], pa, 6)], .26, f, 4)])
# la testa guarda indietro, verso chi arriva (+y), ed e' modellata dritta: il muso va verso +y e un po' verso la strada (-x)
H0 = V((16.0, -LU - 4.4, 24.4)); t_ = V((-.34, .94, -.10)).normalized(); lat = V((0, 0, 1)).cross(t_).normalized(); su = t_.cross(lat).normalized(); Q_ = lambda a, b, c: tuple(H0 + t_ * a + lat * b + su * c)
def pallo(a, b, c, r, m, n=20): o = palla((0, 0, 0), (1, 1, 1), m, n); o.data.transform(Matrix.Translation(Q_(a, b, c)) @ Matrix((t_, lat, su)).transposed().to_4x4() @ Matrix.Diagonal((*r, 1))); return o
pezzo('testa', N2, [fondi([arto([(19.2, -LU - 7.9, 20.2), N2, (17.6, -LU - 6.4, 23.6), tuple(H0)], [2.0, 1.92, 1.72, 1.60], pa, 5), pallo(.9, 0, .25, (2.2, 1.62, 1.55), pa, 24), pallo(3.2, 0, -.30, (1.9, 1.34, .98), pa, 22), pallo(4.5, 0, -.38, (.95, 1.16, .74), pa, 18), pallo(.9, 0, 1.45, (1.35, .95, .70), pa, 18)] + [pallo(1.7, s * 1.18, .98, (.72, .36, .34), pa, 14) for s in (-1, 1)], .17, f, 4)] + [o for s in (-1, 1) for o in occhione(Q_(1.75, s * 1.28, .55), .42, ambra, lat * s + t_ * .55 + su * .1)] + [pallo(5.18, s * .42, .02, (.10, .17, .13), nero, 8) for s in (-1, 1)])
pezzo('mascella', Q_(1.0, 0, -.85), [fondi([pallo(2.9, 0, -1.25, (2.35, 1.10, .40), pb, 20), pallo(1.0, 0, -.95, (1.0, 1.25, .62), pb, 16)], .15, f, 3), pallo(3.0, 0, -.98, (2.0, .86, .16), dentro, 14)] + [pallo(4.75 - .28 * i * i * .25, s * (.22 + .24 * i), -.92, (.07, .08, .17), osso, 6) for s in (-1, 1) for i in range(4)])
for s, l in ((-1, 'd'), (1, 's')): c_ = V(Q_(1.75, s * 1.28, .55)); pezzo('palpebra_' + l, c_, [fondi([palla(c_, (.50, .50, .50), pa, 16)], .09, f, 1)])
pezzo('coda', (-30.4, 8.2, 3.4), [fondi([arto([(-28.6, 6.6, 3.4), (-31.0, 8.6, 3.4), (-38.5, 13.0, 2.5), (-46.0, 15.0, 2.6), (-53.0, 13.0, 4.6), (-58.0, 9.5, 8.2)], [1.55, 1.98, 1.50, .98, .52, .08], pa, 6)], .22, f, 3)])
print('RISULTATO ponte'); sys.stdout.flush()

# ================= IL TIRANNOSAURO CHE CORRE =================
nuova('rex', 14000); ta, tb = mat('tirex', (.33, .17, .08), .65), mat('tirex_b', (.62, .45, .27), .65); f = pelle((.205, .095, .042), (.50, .255, .110), (.80, .62, .40), .62, 1.9, .32, .55); k = 2.1; E = lambda *p: tuple(k * q for q in p)
fondi([arto([E(0, 1.6, 3.22), E(0, .6, 3.26), E(0, -.6, 3.30), E(0, -1.7, 3.55), E(0, -2.2, 3.95)], [1.35, 1.80, 2.02, 1.72, 1.35], ta, 6, 22), palla(E(0, -.7, 2.86), E(.72, 1.15, .74), tb, 24), palla(E(0, .55, 3.05), E(.80, .85, .85), ta, 22)] + [palla(E(s * .52, .30, 2.95), E(.40, .72, .78), ta, 18) for s in (-1, 1)] + [arto([E(s * .56, -1.55, 3.10), E(s * .76, -1.78, 2.66), E(s * .64, -2.22, 2.62)], [.40, .28, .15], ta) for s in (-1, 1)], .15, f, 4)
[tubo([E(s * .64 + d * .05, -2.18, 2.62), E(s * .64 + d * .08, -2.40, 2.50)], [.07, .01], unghia, 6) for s in (-1, 1) for d in (-1, 1)]
G0 = E(0, -1.75, 3.62); teschio = fondi([arto([E(0, -1.5, 3.42), G0, E(0, -2.35, 4.35), E(0, -2.85, 4.88)], [1.36, 1.30, 1.10, .98], ta, 5, 20), palla(E(0, -3.05, 5.06), E(.52, .66, .52), ta, 22), palla(E(0, -3.70, 4.98), E(.43, .72, .37), ta, 22), palla(E(0, -4.22, 4.90), E(.36, .44, .31), ta, 18)] + [palla(E(s * .31, -3.32, 5.40), E(.13, .32, .13), ta, 12) for s in (-1, 1)] + [palla(E(s * .16, -4.0 + i * .24, 5.24 + .02 * i), E(.09, .10, .06), ta, 8) for s in (-1, 1) for i in range(3)] + [palla(E(s * .44, -2.95, 4.86), E(.20, .36, .34), ta, 14) for s in (-1, 1)], .10, f, 3); zx = [teschio, palla(E(0, -3.55, 4.70), E(.36, .98, .05), dentro, 16)]
for s in (-1, 1):
    zx += occhione(E(s * .43, -3.30, 5.16), .22, ambra, (s, -.55, .12)); zx.append(palla(E(s * .15, -4.60, 5.04), E(.05, .04, .04), nero, 8))
    for i in range(9): y = -3.18 - i * .17; w_ = .40 - .012 * i - .012 * max(0, i - 5) ** 2; l_ = (.20, .27, .24, .29, .23, .27, .22, .20, .15)[i]; zx.append(tubo([E(s * w_, y, 4.74), E(s * (w_ + .005), y - .02, 4.74 - l_ * .6), E(s * (w_ - .015), y + .02, 4.74 - l_)], [.095, .070, .008], osso, 6))
for i in range(30): t = i / 29; y, z = -2.7 + 1.35 * t, 5.40 - 1.42 * t; zx += [tubo([E(x, y, z - .10), E(x * 1.6, y + .20, z + .15 + .05 * (i % 3))], [.08, .008], mat('piume_t', (.62, .20, .06), .8), 4) for x in (-.16, 0, .16)]
pezzo('testa', G0, zx); lin_ = palla(E(0, -3.7, 4.40), E(.20, .58, .06), mat('lingua', (.75, .16, .16), .4), 14)
pezzo('mandibola', E(0, -2.92, 4.66), [fondi([arto([E(0, -2.85, 4.62), E(0, -3.55, 4.36), E(0, -4.10, 4.28)], [.78, .62, .36], tb, 5, 18), palla(E(0, -3.62, 4.38), E(.37, .86, .15), tb, 18), palla(E(0, -4.28, 4.33), E(.21, .26, .13), tb, 16)], .11, f, 3), lin_] + [tubo([E(s * (.31 - i * .022), -3.28 - i * .16, 4.38 - i * .012), E(s * (.31 - i * .022), -3.30 - i * .16, 4.58 - i * .012)], [.075, .008], osso, 6) for s in (-1, 1) for i in range(8)])
U0, U1 = E(0, 1.35, 3.22), E(0, 4.2, 3.35); pezzo('coda', U0, [fondi([arto([E(0, .9, 3.22), U0, E(0, 2.8, 3.20), U1, E(0, 4.45, 3.38)], [1.62, 1.46, 1.02, .66, .60], ta, 5)], .14, f, 3)]); pezzo('coda2', U1, [fondi([arto([E(0, 3.95, 3.32), U1, E(0, 5.8, 3.62), E(0, 7.6, 4.1)], [.72, .66, .36, .05], ta, 5)], .10, f, 3)])
for s, l in ((-1, 'd'), (1, 's')):
    A0, A1, A2 = E(s * .62, .20, 3.0), E(s * .74, -.35, 1.72), E(s * .74, .22, .10); pezzo('coscia_' + l, A0, [fondi([palla(E(s * .62, .24, 2.92), E(.40, .60, .66), ta, 20), arto([A0, E(s * .74, -.10, 2.30), A1], [1.10, .92, .60], ta), palla(A1, E(.29, .30, .30), ta, 14)], .12, f, 3)])
    Z = [palla(A1, E(.27, .28, .28), ta, 14), arto([A1, E(s * .74, .22, 1.10), E(s * .74, .42, .66)], [.56, .44, .28], ta), arto([E(s * .74, .42, .70), E(s * .74, .22, .16)], [.30, .32], ta)] + [arto([E(s * .74, .20, .14), E(s * .74 + d * .20, -.28, .13), E(s * .74 + d * .34, -.72, .07)], [.27, .23, .15], ta) for d in (-1, 0, 1)] + [arto([E(s * .74, .25, .16), E(s * .74, .55, .10)], [.20, .10], ta)]
    pezzo('stinco_' + l, A1, [fondi(Z, .10, f, 3)] + [tubo([E(s * .74 + d * .34, -.70, .08), E(s * .74 + d * .39, -.98, .02)], [.14, .012], unghia, 7) for d in (-1, 0, 1)])
print('RISULTATO rex'); sys.stdout.flush()

# ================= IL TRICERATOPO A PASSEGGIO =================
nuova('trice', 9500); ca, cb_, co_ = mat('trice', (.36, .24, .15), .7), mat('trice_b', (.60, .50, .34), .7), mat('collare', (.52, .20, .10), .7); f = pelle((.17, .115, .070), (.36, .245, .150), (.62, .51, .36), .30, 2.2, .3, .7); fc = lambda p, n, c: f(p, n, c) if c[0] < .42 or c[1] > .3 else np.array(c) * (1 + .45 * nz(p, 2.4)) * (1.35 if (abs(p.x) * 2.2 + p.z * 1.7) % 1 < .3 else .9)
fondi([palla((0, .8, 1.95), (1.18, 1.95, 1.15), ca, 28), palla((0, .7, 1.55), (1.05, 1.6, .95), cb_, 22), palla((0, -.95, 1.90), (.86, .95, .86), ca, 22)] + [palla((s * .72, y, 1.75), (.46, .62, .75), ca, 16) for s in (-1, 1) for y in (-.35, 1.85)], .10, f, 4)
G0 = (0, -1.25, 1.98); tz = [fondi([palla((0, -1.45, 1.95), (.70, .80, .70), ca, 22), palla((0, -2.15, 1.66), (.42, .66, .46), ca, 18), piega(palla((0, -1.0, 2.75), (1.36, .17, 1.12), co_, 28), 'X', 28, (0, -1.0, 2.0)), palla((0, -1.55, 1.42), (.46, .55, .34), cb_, 16)], .075, fc, 3), tubo(curva([(0, -2.55, 1.85), (0, -2.88, 1.62), (0, -2.80, 1.26), (0, -2.45, 1.22)], 4), [.25, .26, .25, .23, .21, .18, .15, .12, .10, .09, .08, .07, .05], osso, 12), tubo(curva([(0, -2.42, 2.0), (0, -2.58, 2.28), (0, -2.60, 2.52)], 3), [.15, .13, .10, .07, .05, .03, .005], osso, 10)]
for s in (-1, 1): tz += [tubo(curva([(s * .36, -1.75, 2.30), (s * .54, -2.40, 2.88), (s * .52, -3.18, 3.16)], 5), [.18, .175, .165, .15, .135, .115, .095, .072, .05, .03, .005], osso, 12), palla((s * .22, -2.66, 1.82), (.05, .07, .05), nero, 8)] + occhione((s * .53, -1.92, 2.04), .105, bruno, (s, -.5, .1))
for i in range(13): a = math.radians(-12 + i * 17); tz.append(piega(tubo([(1.28 * cos(a), -1.0, 2.75 + 1.05 * sin(a)), (1.50 * cos(a), -1.0, 2.75 + 1.27 * sin(a))], [.11, .01], osso, 6), 'X', 28, (0, -1.0, 2.0)))
pezzo('testa', G0, tz); pezzo('coda', (0, 2.5, 1.85), [fondi([arto([(0, 2.1, 1.95), (0, 2.5, 1.85), (0, 3.6, 1.30), (0, 4.8, .85)], [.74, .66, .36, .05], ca, 5)], .08, f, 3)])
for s, l in ((-1, 'd'), (1, 's')):
    for y, w_, r in ((-.35, 'a', .34), (1.85, 'p', .42)): pezzo('gamba_' + w_ + l, (s * .76, y, 1.55), [fondi([arto([(s * .74, y, 1.75), (s * .86, y - .08, .95), (s * .84, y, .22)], [r * 1.25, r * .92, r * .80], ca), palla((s * .84, y - .06, .17), (.33, .38, .19), ca, 14)], .07, f, 3)] + unghie((s * .84, y - .06), .33, .11, 3, .09))
print('RISULTATO trice'); sys.stdout.flush()

# ================= I PICCOLI: Sinosauropteryx, arancione con la coda a righe =================
nuova('compi', 3600); sa_, sb_ = mat('sino', (.62, .24, .07), .85), mat('sino_b', (.90, .78, .60), .85)
def fs(p, n, c): q = np.array((.60, .22, .06)) * (.8 + .5 * nz(p, 9)); t = max(0, min(1, (.12 - n.z) * 1.6)); q = q * (1 - t) + np.array((.88, .75, .56)) * t; return np.array((.90, .82, .70)) * (1 + .1 * nz(p, 9)) if p.y > .34 and (p.y * 5.6) % 1 < .5 else q
def ciuffi(P, L, r, n, seme): q = random.Random(seme); return [tubo([V(p), V(p) + V(d) * L * q.uniform(.7, 1.2)], [r, .002], sa_, 4) for p, d in [(P(q.random(), q.random() * TAU)) for _ in range(n)]]
corpo_ = fondi([palla((0, 0, .66), (.15, .33, .18), sa_, 20), arto([(0, -.22, .72), (0, -.42, .92), (0, -.50, 1.08)], [.12, .085, .07], sa_), palla((0, -.56, 1.13), (.075, .115, .080), sa_, 16), palla((0, -.67, 1.11), (.048, .095, .042), sa_, 14), arto([(0, .24, .70), (0, .70, .74), (0, 1.20, .88), (0, 1.62, 1.12)], [.12, .075, .055, .035], sa_, 5)] + [arto([(s * .11, -.24, .66), (s * .17, -.32, .52), (s * .14, -.44, .50)], [.040, .030, .016], sa_) for s in (-1, 1)], .032, fs, 2)
[palla((s * .066, -.585, 1.155), (.024,) * 3, nero, 8) for s in (-1, 1)]; [palla((s * .074, -.600, 1.166), (.007,) * 3, luce_, 5) for s in (-1, 1)]
for i in range(12): t = i / 11; tubo([(0, -.60 + .62 * t, 1.20 - .40 * min(1, t * 1.5)), (0, -.50 + .66 * t, 1.33 - .44 * min(1, t * 1.5))], [.020, .002], mat('cresta_s', (.75, .30, .05), .85), 4)
for i in range(9): t = i / 8; y = 1.0 + .62 * t; z = .82 + .30 * t ** 1.6; [tubo([(0, y, z), (s * .10, y + .13, z + .06)], [.018, .002], mat('sino_b', (.90, .78, .60)) if int(y * 5.6) % 2 else sa_, 4) for s in (-1, 1)]
for s, l in ((-1, 'd'), (1, 's')): pezzo('gamba_' + l, (s * .10, .04, .62), [fondi([arto([(s * .10, .04, .64), (s * .12, -.06, .42), (s * .12, .10, .22), (s * .12, .04, .04)], [.085, .060, .026, .024], sa_)] + [arto([(s * .12, .04, .04), (s * .12 + d * .05, -.12, .018)], [.020, .012], sa_) for d in (-1, 0, 1)], .020, fs, 1)])
print('RISULTATO compi'); sys.stdout.flush()

# ================= I BORDI: radici che pendono, massi a strati =================
leg = mat('radice', (.16, .10, .055), .85)
for id, seme in (('radici', 3), ('radici_b', 8)):
    nuova(id, 900); q = random.Random(seme)
    for i in range(15): # nascono in alto (z = 0), escono dalla terra e pendono; davanti = -y
        x = q.uniform(-2.2, 2.2); l_ = q.uniform(.7, 2.3); r = q.uniform(.025, .085); P = [V((x, .35, .06)), V((x + q.uniform(-.2, .2), -.10, -.05))]
        while (P[-1] - P[1]).length < l_: d = P[-1] - P[-2]; d.normalize(); P.append(P[-1] + V((d.x * .10 + q.uniform(-.10, .10), -.02 + q.uniform(-.09, .05), -.20)))
        tubo(curva([tuple(p) for p in P], 2), [r * (1 - .85 * j / (2 * (len(P) - 1))) for j in range(2 * (len(P) - 1) + 1)], leg, 6)
def rocce(p, n, c): t = .5 + .5 * sin(p.z * 5.5 + 1.6 * nz(p, .5)); q = np.array((.34, .245, .165)) * (1 - t) + np.array((.52, .40, .27)) * t; q = q * (1 + .35 * nz(p, 1.3) + .2 * nz(p, 5)); g = max(0, min(1, (n.z - .62) * 4)) * max(0, min(1, .6 + 1.5 * nz(p, .9))); return q * (1 - g) + np.array((.13, .17, .055)) * (1 + .4 * nz(p, 4)) * g
for id, seme in (('masso', 4), ('masso_b', 9)):
    nuova(id, 1500); q = random.Random(seme); L = []
    for i in range(9): z = i * .36; r = 1.5 - .09 * i + q.uniform(-.28, .22); o = palla((q.uniform(-.25, .25), q.uniform(-.25, .25), z), (r * q.uniform(.95, 1.3), r * q.uniform(.75, 1.0), .30), leg, 18); L.append(o)
    o = fondi(L, .11, None, 2, pitt('roccia_s', .85), 0); me = o.data
    for v_ in me.vertices: v_.co += v_.normal * (.16 * nz(v_.co, 1.4) + .07 * nz(v_.co, 4.))
    me.update(); C_ = np.array([[*np.clip(rocce(v_.co, v_.normal, None), 0, 1), 1] for v_ in me.vertices]); me.color_attributes['Col'].data.foreach_set('color', C_.ravel())
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/dinosauri.blend', compress=True); print('RISULTATO modelli', len(TUTTE)); sys.stdout.flush()
# ---------- provini ----------
if 'subito' in sys.argv: sys.exit()
CO = sc.collection; ca_ = bpy.data.objects.new('c', bpy.data.cameras.new('c')); CO.objects.link(ca_); sc.camera = ca_; ca_.data.clip_end = 900; so = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); so.data.energy = 3.4; so.data.angle = .15; so.rotation_euler = (.80, .40, .3); CO.objects.link(so); wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (.62, .72, .85, 1); wo.node_tree.nodes['Background'].inputs[1].default_value = .8
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 14; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x, sc.render.resolution_y = 1100, 640; sc.render.image_settings.file_format = 'PNG'
for nome, da, a_, fo in (('gigante', (-62, -34, 14), (0, 3, 13), 34), ('ponte', (3, 62, 13), (0, -42, 2), 26), ('ponte_b', (-105, 30, 4), (0, -36, -6), 34), ('rex', (-17, -19, 6), (0, -1, 6.2), 40), ('trice', (-6.5, -8, 3.4), (0, .3, 1.8), 40), ('compi', (-2.6, -1.9, 1.1), (0, .4, .75), 40), ('masso', (-5, -8, 3), (0, 0, 1.2), 40), ('radici', (-1.5, -6, .2), (0, 0, -.8), 40)):
    for c in TUTTE: c.hide_render = c.name != 'modello_ori_' + nome.replace('ponte_b', 'ponte')
    ca_.location = da; ca_.rotation_euler = (V(a_) - V(da)).to_track_quat('-Z', 'Y').to_euler(); ca_.data.lens = fo; sc.render.filepath = W + '/prova_%s.png' % nome; bpy.ops.render.render(write_still=True); print('RISULTATO foto', nome); sys.stdout.flush()
