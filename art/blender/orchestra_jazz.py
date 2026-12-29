"""Pista Jazz: l'orchestra attorno al pianoforte. Il cerchio d'ottone che esce dalle trombe, il metronomo gigante con una calopsita in altalena,
la batteria e il contrabbasso suonati da due calopsite, il martelletto di feltro e l'interno del pianoforte (tavola armonica, piastra dorata,
ponticello, caviglie) che si apre lungo la strada. Disegni originali. Usa gli attrezzi di scena_jazz.py e i colori di terrazza_jazz.py.
blender --background --python orchestra_jazz.py -- cartella [subito]      (poi modelli.py porta le raccolte modello_* nel gioco)"""
import os, sys
W = sys.argv[sys.argv.index('--') + 1]; T_ = open(W + '/scena_jazz.py', encoding='utf-8').read(); exec(T_[:T_.index("# ---------- auto d'epoca")])
U_ = open(W + '/terrazza_jazz.py', encoding='utf-8').read(); exec(U_[U_.index('piuma, chiaro'):U_.index('def calopsita(')])
from mathutils import Matrix
pi, TAU, sin, cos = math.pi, math.tau, math.sin, math.cos
lamp = mat('lampadina', (1, .74, .40), .4, em=4); acciaio = mat('acciaio', (.74, .76, .80), .24, .45); avorio = mat('avorio', (.94, .90, .79), .4, 0, .4); noce = mat('noce', (.20, .075, .028), .30, 0, .8); noce2 = mat('noce2', (.33, .135, .050), .32, 0, .8)
laccato = mat('laccato', (.012, .012, .016), .14, 0, .9); oro = mat('oro_piastra', (.80, .50, .15), .40, .35); feltro, feltro_r = mat('feltro', (.90, .86, .76), .95), mat('feltro_r', (.58, .035, .045), .9); acero = mat('acero', (.80, .56, .30), .45, 0, .3)
brilla = mat('tamburo', (.60, .035, .045), .22, .2, .8, tinta='brilla'); pellet = mat('pelle_tamburo', (.95, .92, .84), .55); piatti = mat('piatti', (.90, .62, .20), .26, .45); blu = mat('blu_notte', (.045, .075, .22), .75); occhiali = mat('occhiali', (.015, .015, .02), .08, 0, 1)
def da(k0, M): # porta altrove tutto quello che e' nato dopo k0, perni compresi
    bpy.context.view_layer.update()
    for o in list(CO.objects)[k0:]:
        if o.type == 'MESH': o.data.transform(M @ o.matrix_basis); o.matrix_basis = Matrix.Identity(4)
        else: o.location = M @ o.location
qui = lambda: len(CO.objects); nati = lambda k: list(CO.objects)[k:]
def tornio(P, m, seg=32): # gira il profilo (raggio, z) attorno all'asse z
    v = [(r * cos(a), r * sin(a), z) for r, z in P for a in [k / seg * TAU for k in range(seg)]]; n = len(P); f = [(i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k) for i in range(n - 1) for k in range(seg)]
    return ogg(mesh(v, [q[::-1] for q in f]), m)
def anello(c, r, t, m, asse='z', seg=40, s=8): return tubo([V(c) + {'z': V((r * cos(a), r * sin(a), 0)), 'y': V((r * cos(a), 0, r * sin(a)))}[asse] for a in [k / seg * TAU for k in range(seg)]], t, m, s, True)
def palco(r, y0, n=20): # la pedana rotonda con le lampadine; lo zoccolo scende sotto terra, perche' il marciapiede e' in salita
    disco((0, y0, -.12), r, .52, noce2, 'z', 44); disco((0, y0, .145), r * .93, .012, noce, 'z', 48); anello((0, y0, .13), r, .035, ottone, 'z', 56, 6); [palla((r * 1.015 * cos(a), y0 + r * 1.015 * sin(a), .055), (.042,) * 3, lamp, 8) for a in [(i + .5) / n * TAU for i in range(n)]]
# ---------- la calopsita dei musicisti: testa a parte, che segue il tempo ----------
def piumata(corpo, ventre, copricapo, seduta=False, lenti=False):
    palla((0, 0, .98), (.40, .36, .52), corpo, 30); palla((0, -.09, .95), (.325, .30, .455), ventre, 26); tubo([(0, 0, 1.25), (0, -.01, 1.52)], [.30, .23], chiaro, 22)
    for x in (-.09, 0, .09): tubo(curva([(x * .5, .26, .72), (x, .52, .46), (x * 1.5, .80, .26)], 5), [.10, .095, .09, .085, .08, .072, .064, .054, .044, .032, .015], corpo, 8)
    for s in (-1, 1):
        if seduta: tubo(curva([(s * .15, -.10, .62), (s * .19, -.42, .60), (s * .19, -.50, .34), (s * .19, -.48, .10)], 5), .040, guancia, 10); py = -.55
        else: tubo([(s * .15, 0, .58), (s * .16, -.01, .10)], .038, guancia, 10); py = -.07
        palla((s * (.19 if seduta else .16), py, .065), (.075, .155, .070), nero, 16); palla((s * (.19 if seduta else .16), py - .06, .115), (.055, .075, .035), bianco, 12)
    k = qui(); palla((0, -.02, 1.62), (.315, .305, .325), chiaro, 30)
    for s in (-1, 1):
        palla((s * .238, -.13, 1.55), (.085, .085, .095), guancia, 16)
        if lenti: disco((s * .125, -.300, 1.70), .098, .030, occhiali, 'y', 22); anello((s * .125, -.312, 1.70), .098, .014, ottone, 'y', 24, 6); tubo([(s * .215, -.295, 1.71), (s * .300, -.05, 1.73)], .011, ottone, 6)
        else: palla((s * .165, -.235, 1.70), (.050, .042, .062), nero, 16); palla((s * .150, -.274, 1.724), (.016, .011, .018), bianco, 8)
    if lenti: tubo(curva([(-.045, -.318, 1.715), (0, -.330, 1.735), (.045, -.318, 1.715)], 3), .012, ottone, 6)
    tubo(curva([(0, -.27, 1.66), (0, -.37, 1.62), (0, -.395, 1.54), (0, -.360, 1.475)], 4), [.075, .082, .080, .073, .065, .056, .046, .036, .028, .022, .016, .012, .006], becco, 14); palla((0, -.30, 1.50), (.045, .05, .035), becco, 12)
    ciuffo = [tubo(curva([(0, .03 + i * .05, 1.90 - i * .02), (0, .07 + i * .10, 2.13 - i * .04), (0, .21 + i * .13, 2.34 - i * .10)], 5), [.034, .038, .040, .040, .038, .035, .031, .026, .020, .013, .005], giallo, 8) for i in range(5)]; copricapo(ciuffo); pezzo('testa', (0, 0, 1.38), nati(k))
def braccio(s, P, corpo, r=.105): # l'ala che tiene lo strumento: spalla, gomito, polso; le penne pendono dall'avambraccio
    c = curva(P, 6); n = len(c); tubo(c, [r * (1.15 - .42 * i / (n - 1)) for i in range(n)], corpo, 12); palla(P[0], (r * 1.35, r * 1.35, r * 1.35), corpo, 14); a, b = V(P[1]), V(P[2])
    for i in range(6): t = i / 5; p = a.lerp(b, .05 + t * .80); g = .46 - .20 * t; tubo(curva([p, p + V((s * .10, .10, -.55 * g)), p + V((s * .13, .20 + .05 * (1 - t), -g))], 4), [.050, .058, .060, .058, .052, .042, .030, .018, .006], bianco if i in (1, 2, 3) else corpo, 7)
    palla(P[2], (r * .85, r * .85, r * .80), corpo, 12); [palla(V(P[2]) + V((s * -.02, -.045 + .045 * j, .055)), (.040, .032, .036), corpo, 8) for j in range(3)]
# ---------- la batteria ----------
nuova('batteria', 9800)
def pork_pie(ciuffo): # cappello basso a tesa corta, con il nastro
    tornio([(0, 1.905), (.40, 1.900), (.415, 1.915), (.40, 1.930), (.285, 1.932), (.280, 2.085), (.262, 2.100), (.235, 2.095), (.225, 2.062), (0, 2.060)][::-1], blu, 34); tornio([(.290, 1.930), (.292, 1.985), (.284, 1.990)][::-1], corallo, 34); palla((.285, -.05, 1.965), (.022, .055, .036), corallo, 8); [setattr(o, 'location', (0, .13, -.02)) for o in ciuffo]
k0 = qui(); piumata(piuma, chiaro, pork_pie, seduta=True)
for s in (-1, 1): sagoma([(0, 1.30), (s * .17, 1.38), (s * .17, 1.20)][::s], -.375, -.325, corallo, .01) # papillon
palla((0, -.36, 1.29), (.04, .035, .04), corallo, 12)
for s, n, P, q in ((1, 'ala_s', [(.34, -.04, 1.24), (.64, -.20, 1.02), (.50, -.56, 1.05)], (.46, -1.00, .80)), (-1, 'ala_d', [(-.34, -.04, 1.24), (-.70, -.18, 1.12), (-.62, -.56, 1.30)], (-.90, -1.12, 1.44))): # la bacchetta sinistra sul rullante, la destra sul piatto
    k = qui(); braccio(s, P, piuma); h, e = V(P[2]), V(q); d = (e - h).normalized(); tubo([h - d * .16, h + d * .25, e - d * .05], [.024, .021, .013], acero, 8); palla(e, (.026, .026, .026), acero, 8); pezzo(n, P[0], nati(k))
da(k0, Matrix.Translation((0, .04, .34)))
disco((0, .06, .84), .30, .10, laccato, 'z', 28); tubo([(0, .06, .14), (0, .06, .80)], .05, acciaio, 10); [tubo([(0, .06, .36), (.34 * cos(a), .06 + .34 * sin(a), .16)], .026, acciaio, 7) for a in (0, TAU / 3, 2 * TAU / 3)]
def tamburo(c, r, h, asse, m=brilla, tiranti=8): # fusto, cerchi cromati, pelli, tiranti
    c = V(c); d = {'z': V((0, 0, 1)), 'y': V((0, -1, 0))}[asse]; disco(c, r, h, m, asse, 36); [disco(c + d * s * h * .5, r * .985, .012, pellet, asse, 32) for s in (-1, 1)]; [anello(c + d * s * h * .5, r * 1.02, .020 + .008 * (r > .5), acciaio, asse, 36, 6) for s in (-1, 1)]
    for i in range(tiranti): a = (i + .5) / tiranti * TAU; p = c + (V((cos(a), sin(a), 0)) if asse == 'z' else V((cos(a), 0, sin(a)))) * r * 1.045; tubo([p - d * h * .5, p + d * h * .5], .011, acciaio, 5); disco(p, .022, h * .22, acciaio, asse, 6)
tamburo((0, -1.44, .80), .63, .56, 'y', tiranti=10); [tubo([(s * .42, -1.56, .36), (s * .74, -1.72, .15)], .020, acciaio, 6) for s in (-1, 1)] # la grancassa ha la faccia di una calopsita
Yf = -1.735; [palla((s * .215, Yf, .93), (.062, .022, .078), nero, 16) for s in (-1, 1)]; [palla((s * .196, Yf - .018, .958), (.020, .010, .024), bianco, 8) for s in (-1, 1)]; [palla((s * .330, Yf + .004, .735), (.125, .022, .125), guancia, 22) for s in (-1, 1)]; palla((0, Yf - .012, .735), (.082, .045, .118), becco, 16); [tubo(curva([(-.10 + i * .09, Yf - .004, 1.10), (-.13 + i * .11, Yf - .012, 1.24), (-.06 + i * .13, Yf - .004, 1.36 - abs(i - .8) * .03)], 4), [.028, .036, .040, .040, .036, .030, .022, .014, .005], giallo, 7) for i in range(3)]
tamburo((.46, -.80, 1.00), .30, .17, 'z'); tubo([(.46, -.80, .14), (.46, -.80, .92)], .030, acciaio, 8); [tubo([(.46, -.80, .40), (.46 + .30 * cos(a), -.80 + .30 * sin(a), .16)], .022, acciaio, 6) for a in (.4, .4 + TAU / 3, .4 + 2 * TAU / 3)]
tamburo((-.74, -.78, .72), .36, .52, 'z'); [tubo([(-.74 + .39 * cos(a), -.78 + .39 * sin(a), .88), (-.74 + .42 * cos(a), -.78 + .42 * sin(a), .15)], .018, acciaio, 6) for a in (.5, .5 + TAU / 3, .5 + 2 * TAU / 3)]
for x, r in ((.36, .225), (-.38, .245)): k = qui(); tamburo((0, 0, 0), r, .20, 'z', tiranti=6); da(k, Matrix.Translation((x, -1.34, 1.50)) @ Matrix.Rotation(-.34, 4, 'X')); tubo([(x * .35, -1.44, 1.38), (x * .8, -1.36, 1.46)], .024, acciaio, 7)
def piatto(n, c, r, inc, giro): # sul suo stelo, che si apre in tre piedi
    k = qui(); P = [(.0, .075), (.045, .072), (.085, .050), (.115, .022), (r * .5, .004), (r, -.030), (r * .995, -.040), (r * .5, -.008), (.11, .010), (.0, .055)]; tornio(P[::-1], piatti, 40); [anello((0, 0, .022 - .052 * (q / r)), q, .0035, piatti, 'z', 36, 4) for q in (r * .55, r * .72, r * .88)]; da(k, Matrix.Translation(c) @ Matrix.Rotation(giro, 4, 'Z') @ Matrix.Rotation(inc, 4, 'X')); pezzo(n, c, nati(k))
    tubo([(c[0], c[1], .14), (c[0], c[1], c[2] + .10)], [.024, .014], acciaio, 8); palla((c[0], c[1], c[2] + .11), (.026, .026, .030), nero, 8); [tubo([(c[0], c[1], .46), (c[0] + .26 * cos(a), c[1] + .26 * sin(a), .16)], .018, acciaio, 6) for a in (.2, .2 + TAU / 3, .2 + 2 * TAU / 3)]
piatto('piatto_a', (-1.04, -1.14, 1.70), .47, .30, .35); piatto('piatto_b', (.98, -1.30, 2.02), .41, .34, -.35)
k = qui(); tornio([(.0, .06), (.05, .055), (.09, .03), (.30, .0), (.09, .018), (0, .04)][::-1], piatti, 34); da(k, Matrix.Translation((1.00, -.86, 1.30))); pezzo('charleston', (1.00, -.86, 1.30), nati(k)); tornio([(.30, 1.262), (.09, 1.238), (0, 1.22), (0, 1.235), (.09, 1.25)][::-1], piatti, 34); [setattr(o, 'location', (1.00, -.86, 0)) for o in nati(qui() - 1)]
tubo([(1.00, -.86, .14), (1.00, -.86, 1.52)], [.026, .013], acciaio, 8); [tubo([(1.00, -.86, .44), (1.00 + .24 * cos(a), -.86 + .24 * sin(a), .16)], .018, acciaio, 6) for a in (.9, .9 + TAU / 3, .9 + 2 * TAU / 3)]; palco(1.66, -.80)
# ---------- il contrabbasso ----------
nuova('bassista', 8200)
def fianco(): # spalle cadenti, vita stretta, fondo largo: meta' destra, dal basso
    return [(p.x, p.z) for p in curva([(0, 0, .0), (.34, 0, .02), (.60, 0, .28), (.60, 0, .66), (.385, 0, .97), (.40, 0, 1.18), (.495, 0, 1.40), (.40, 0, 1.68), (.16, 0, 1.92), (.075, 0, 1.98)], 5)]
def tavola(F, y, bomba, m, s): # il piano bombato: anelli che si stringono verso l'asse
    B = F + [(-x, z) for x, z in F[::-1] if x > .005]; n = len(B); K = 6; v = []
    for i in range(K + 1): t = i / K; v += [(x * (1 - t), y + s * bomba * (1 - (1 - t) ** 2.2), z + (max(.30, min(1.60, z)) - z) * t) for x, z in B]
    f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(K) for j in range(n)]; return ogg(mesh(v, f if s < 0 else [q[::-1] for q in f]), m)
def contrabbasso():
    F = fianco(); G = [(x * 1.035, .99 + (z - .99) * 1.02) for x, z in F]; sagoma(F + [(-x, z) for x, z in F[::-1] if x > .005], -.17, .17, noce2, .03); mc = mat('abete', (.70, .32, .085), .24, 0, .9); tavola(G, -.175, .085, mc, -1); tavola(G, .175, .075, noce2, 1)
    for s in (-1, 1): tubo(curva([(s * .215, -.250, 1.16), (s * .262, -.247, 1.115), (s * .235, -.262, .98), (s * .265, -.255, .84), (s * .215, -.262, .80)], 5), .019, nero, 7); palla((s * .215, -.252, 1.15), (.032, .012, .032), nero, 10); palla((s * .218, -.264, .81), (.034, .012, .034), nero, 10); tubo([(x * 1.0, -.195, z) for x, z in [(s * a, b) for a, b in G[2:-2]]], .010, nero, 5)
    box(-.050, .050, -.30, -.16, 1.80, 2.62, noce2, .02); sagoma([(-.058, 1.30), (.058, 1.30), (.044, 2.62), (-.044, 2.62)], -.355, -.300, laccato, .008); box(-.052, .052, -.355, -.28, 2.62, 2.66, avorio, .006)
    box(-.062, .062, -.300, -.160, 2.64, 2.90, noce2, .015); tubo(curva([(0, -.24, 2.88), (0, -.22, 3.00), (0, -.12, 3.05), (0, -.05, 2.98), (0, -.10, 2.91), (0, -.15, 2.95)], 6), [.060 - .0008 * i for i in range(31)], noce2, 10)
    for i in range(4): s = 1 if i % 2 else -1; z = 2.71 + (i // 2) * .11; tubo([(0, -.23, z), (s * .135, -.23, z)], .014, ottone, 7); disco((s * .155, -.23, z), .036, .018, ottone, 'x', 12)
    sagoma([(-.115, .86), (-.050, .905), (.050, .905), (.115, .86), (.075, .735), (-.075, .735)][::-1], -.385, -.350, acero, .006); [box(*sorted((s * .055, s * .095)), -.375, -.245, .73, .78, acero, .006) for s in (-1, 1)]; sagoma([(-.050, .14), (.050, .14), (.072, .52), (-.072, .52)], -.330, -.290, laccato, .010); tubo([(0, 0, -.30), (0, 0, .02)], [.012, .030], acciaio, 8); palla((0, 0, -.28), (.03, .03, .03), nero, 8)
    k = qui(); [tubo([(x * .80, -.330, .50), (x, -.392, .900), (x * .52, -.362, 2.64)], .0075, acciaio, 6) for x in (-.060, -.020, .020, .060)]; pezzo('corde', (0, -.365, 1.55), nati(k))
k0 = qui(); contrabbasso(); da(k0, Matrix.Translation((.56, -.34, .44)) @ Matrix.Rotation(-.16, 4, 'Y') @ Matrix.Rotation(.08, 4, 'X') @ Matrix.Rotation(.10, 4, 'Z') @ Matrix.Scale(.94, 4))
def basco(ciuffo): palla((.05, .03, 1.925), (.355, .345, .105), blu, 28); anello((0, -.01, 1.862), .272, .030, blu, 'z', 30, 7); tubo([(.05, .03, 2.02), (.055, .035, 2.075)], [.022, .012], blu, 7); [setattr(o, 'location', (0, .16, -.06)) for o in ciuffo]
k0 = qui(); piumata(chiaro, bianco, basco, lenti=True); anello((0, -.02, 1.36), .285, .055, corallo, 'z', 30, 9); tubo(curva([(.10, -.30, 1.35), (.16, -.40, 1.22), (.13, -.42, 1.02)], 4), [.05, .06, .065, .068, .070, .070, .068, .064, .058], corallo, 8) # basco, occhiali tondi, sciarpa
k = qui(); braccio(1, [(.34, -.02, 1.26), (.62, -.14, 1.36), (.76, -.42, 1.86)], chiaro); pezzo('ala_s', (.34, -.02, 1.26), nati(k)); k = qui(); braccio(-1, [(-.34, -.04, 1.24), (-.34, -.70, .96), (.62, -.92, .98)], chiaro); pezzo('ala_d', (-.34, -.04, 1.24), nati(k)); da(k0, Matrix.Translation((-.50, .10, .14)) @ Matrix.Rotation(.12, 4, 'Z')); palco(1.50, -.14, 18)
# ---------- il metronomo, con una calopsita sul pendolo ----------
nuova('metronomo', 5200); incl = math.atan((.95 - .36) / 3.2)
def tronco(w0, w1, z0, z1, m, y=1, bev=.04): v = [(sx * w, sy * w * y, z) for w, z in ((w0, z0), (w1, z1)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; return ogg(mesh(v, [(0, 3, 2, 1), (4, 5, 6, 7)] + [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)]), m, False, bev)
tronco(1.16, 1.16, -.42, .02, noce, 1, .03); tronco(1.22, 1.20, .10, .22, noce, 1, .03); tronco(1.12, 1.02, .22, .36, noce2, 1, .03); tronco(.95, .36, .36, 3.56, noce2); tronco(.42, .40, 3.56, 3.66, noce, 1, .02); tronco(.34, .10, 3.66, 3.86, noce2, 1, .03); palla((0, 0, 3.94), (.10, .10, .11), ottone, 16); [palla((sx * 1.02, sy * 1.02, .06), (.12, .12, .08), ottone, 12) for sx in (-1, 1) for sy in (-1, 1)]
Mf = Matrix.Translation((0, -.95, .36)) @ Matrix.Rotation(-incl, 4, 'X') # la faccia davanti e' inclinata: qui y = 0 e' il legno, z sale lungo la faccia
k = qui(); ogg(mesh([(-.70, -.012, .22), (.70, -.012, .22), (.26, -.012, 2.95), (-.26, -.012, 2.95)], [(0, 1, 2, 3)]), laccato, False); ogg(mesh([(-.20, -.022, .30), (.20, -.022, .30), (.15, -.022, 2.86), (-.15, -.022, 2.86)], [(0, 1, 2, 3)]), avorio, False)
for i in range(17): z = .50 + i * .142; box(-.125 if i % 2 else -.17, .125 if i % 2 else .17, -.030, -.024, z, z + (.022 if i % 2 else .036), nero if i % 4 else corallo, 0)
tubo([(-.72, -.02, .20), (.72, -.02, .20), (.27, -.02, 2.98), (-.27, -.02, 2.98)], .030, ottone, 7, True); box(-.60, .60, -.09, -.02, .74, .84, ottone, .02); da(k, Mf)
disco((1.06, .1, .95), .06, .34, ottone, 'x', 14); palla((1.30, .1, 1.02), (.05, .16, .10), ottone, 12); palla((1.30, .1, .88), (.05, .16, .10), ottone, 12)
# il pendolo: asta, peso, e chi ci sta seduto; il gioco lo inclina come la faccia e lo fa oscillare
PZ = .62; k = qui(); tubo([(0, 0, -.10), (0, 0, 3.02)], .028, acciaio, 10); disco((0, 0, 0), .10, .10, ottone, 'y', 18); sagoma([(-.20, 2.10), (.20, 2.10), (.30, 2.62), (-.30, 2.62)], -.13, .09, ottone, .025); disco((0, -.14, 2.36), .085, .03, noce, 'y', 18)
kb = qui(); palla((0, 0, .40), (.27, .25, .34), chiaro, 22); palla((0, -.07, .38), (.21, .20, .29), bianco, 18); palla((0, -.03, .83), (.22, .215, .225), chiaro, 22); tubo(curva([(0, .16, .24), (0, .32, .10), (0, .46, -.04)], 4), [.08, .078, .074, .068, .060, .050, .038, .026, .010], chiaro, 8)
for s in (-1, 1):
    palla((s * .165, -.12, .78), (.060, .058, .066), guancia, 12); palla((s * .112, -.180, .885), (.042, .034, .052), nero, 12); palla((s * .102, -.212, .902), (.014, .009, .016), bianco, 8); palla((s * .13, -.20, .10), (.055, .10, .045), guancia, 10); tubo([(s * .12, -.12, .22), (s * .13, -.20, .12)], .026, guancia, 7)
    [tubo(curva([(s * .22, 0, .54 - i * .02), (s * (.44 - i * .02), -.02, .62 - i * .10), (s * (.66 - i * .06), -.02, .70 - i * .17)], 4), [.060, .064, .064, .060, .052, .044, .034, .022, .008], (chiaro, giallo, chiaro, giallo)[i], 7) for i in range(4)] # ali aperte per stare in equilibrio
tubo(curva([(0, -.20, .86), (0, -.265, .83), (0, -.280, .77), (0, -.255, .725)], 3), [.052, .056, .054, .048, .040, .032, .024, .016, .010, .005], becco, 10); [tubo(curva([(0, .02 + i * .04, 1.02 - i * .015), (0, .05 + i * .08, 1.18 - i * .03), (0, .14 + i * .10, 1.32 - i * .07)], 4), [.024, .028, .029, .028, .025, .021, .016, .010, .004], giallo, 7) for i in range(4)]
da(kb, Matrix.Translation((0, -.02, 2.64)) @ Matrix.Scale(.98, 4)); da(k, Matrix.Translation((0, -1.02, PZ))); pezzo('pendolo', (0, -1.02, PZ), nati(k))
# ---------- il martelletto: gambo, testa di faggio, feltro (a grandezza vera nel gioco; perno in basso, colpisce verso -y) ----------
nuova('martelletto', 700); tubo([(0, 0, .10), (0, 0, 3.05)], [.075, .060], acero, 8); disco((0, 0, 0), .20, .34, noce2, 'x', 14); box(-.15, .15, -.18, .18, -.02, .34, feltro_r, .03)
def testa_m(r, l, sp, m, y0=0): P = [(y0 - l * max(0, cos(a)) ** 1.35 * 1.0 if cos(a) > 0 else y0 - l * .34 * cos(a), 3.12 + r * sin(a)) for a in [i / 26 * TAU for i in range(26)]]; n = len(P); return ogg(mesh([(-sp, y, z) for y, z in P] + [(sp, y, z) for y, z in P], [tuple(range(n))[::-1], tuple(range(n, 2 * n)), *[(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]]), m, True, .03)
testa_m(.44, .98, .24, feltro); testa_m(.30, .74, .245, feltro_r); testa_m(.20, .60, .25, acero); box(-.20, .20, .10, .46, 2.98, 3.26, acero, .03)
# ---------- l'interno del pianoforte, steso per tutta la lunghezza della tastiera: x lungo la strada, -y verso la strada ----------
nuova('arpa', 16000); LT, NT = 5.4, 29; LL = LT * NT; alto = lambda x: 5.0 + 7.6 * (.5 + .5 * cos(pi * max(0, min(1, x / LL)) ** .85)); XX = [LL * i / 58 for i in range(59)] # il gioco usa la stessa curva per le corde
def lungo(prof, zf, m, X=XX, liscio=False): # un profilo chiuso (dz, y) che segue zf(x)
    n = len(prof); v = [(x, y, zf(x) + dz) for x in X for dz, y in prof]; f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(X) - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple((len(X) - 1) * n + j for j in range(n))]; return ogg(mesh(v, f), m, liscio)
legni = [mat('abete%d' % i, c, .42, 0, .2) for i, c in enumerate(((.66, .40, .165), (.60, .345, .135), (.70, .44, .19)))]
for i in range(58): # la tavola armonica: doghe di abete appena bombate
    x0, x1 = XX[i], XX[i + 1]; R = 6; ogg(mesh([(x, .42 - .42 * sin(pi * r / R), .25 + (alto(x) - .5) * r / R) for r in range(R + 1) for x in (x0, x1)], [(r * 2, r * 2 + 1, r * 2 + 3, r * 2 + 2) for r in range(R)]), legni[(i * 2) % 3], True)
bordo = [(-.10, -.52), (.50, -.60), (.72, -.44), (.72, .60), (.50, .78), (-.10, .74)]; lungo(bordo, alto, laccato); lungo([(-.55, -.80), (.22, -.80), (.38, -.66), (.38, .70), (-.55, .70)], lambda x: 0, laccato)
lungo([(-1.30, -.16), (-1.24, -.27), (-.16, -.27), (-.10, -.16), (-.10, .10), (-1.30, .10)], alto, oro); lungo([(.38, -.18), (.42, -.32), (1.62, -.32), (1.72, -.20), (1.72, .16), (.38, .16)], lambda x: 0, oro); lungo([(-1.62, -.14), (-1.58, -.22), (-1.34, -.22), (-1.34, .10), (-1.62, .10)], alto, feltro_r); lungo([(1.76, -.14), (1.78, -.24), (2.02, -.24), (2.04, -.14), (2.04, .16), (1.76, .16)], lambda x: 0, feltro_r)
tubo([(x, -.06, 1.6 + (alto(x) - 2.4) * (.34 + .10 * sin(pi * x / LL))) for x in XX], .20, noce2, 8) # il ponticello
for i in range(7): x = min(LL - .5, .5 + i * 26); tubo([(x, -.10, 1.5), (min(LL - .3, x + .7), -.10, alto(x) - .9)], .23, oro, 8); palla((x, -.24, 1.42), (.38, .16, .38), oro, 14); palla((min(LL - .3, x + .7), -.24, alto(x) - .85), (.34, .15, .34), oro, 14)
for x in (-.42, LL + .42): a = alto(x); box(x - .42, x + .42, -.66, .80, -.55, a + .72, laccato, .08)
CORDE = [(LT * (i + .5) + q, i < 10) for i in range(NT) for q in ((-1.1, 1.1) if i < 10 else (-1.5, 0, 1.5))]
for x, g in CORDE: disco((x, -.42, .84), .085, .26, acciaio, 'y', 6) # le caviglie
def nome(t, x, z, h, m, y, inc): # lettere di fusione, girate verso la strada
    cu = bpy.data.curves.new('s', 'FONT'); cu.body = t; cu.size = h; cu.align_x = cu.align_y = 'CENTER'; cu.extrude = .05; cu.resolution_u = 2; f = 'C:/Windows/Fonts/BRITANIC.TTF'
    if os.path.exists(f): cu.font = bpy.data.fonts.load(f, check_existing=True)
    o = bpy.data.objects.new('s', cu); sc.collection.objects.link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.transform(Matrix.Translation((x, y, z)) @ Matrix.Rotation(inc, 4, 'Y') @ Matrix.Rotation(pi / 2, 4, 'X')); me.materials.clear(); ogg(me, m, False)
nome('PIUMINI & FIGLI', 10.5, alto(10.5) - .72, 1.02, laccato, -.31, math.atan((alto(5) - alto(16)) / 11))
# ---------- il cerchio che esce dalle trombe: tubo d'ottone, manicotti d'argento, lampadine ----------
nuova('cerchio', 2600); RC = 3.3; anello((0, 0, 0), RC, .155, ottone, 'y', 72, 10); anello((0, -.10, 0), RC - .17, .045, acciaio, 'y', 64, 6)
for i in range(8):
    a = (i + .5) / 8 * TAU; P = [V((RC * cos(a + t), 0, RC * sin(a + t))) for t in (-.085, -.0425, 0, .0425, .085)]; tubo(P, .205, acciaio, 12); [tubo([P[j] + (P[j + 1] - P[j]) * .0, P[j] + (P[j + 1] - P[j]) * .55], .240, ottone, 12) for j in (0, 3)]
[palla((RC * cos(a), -.175, RC * sin(a)), (.085, .070, .085), lamp, 8) for a in [i / 24 * TAU for i in range(24)] if abs(((a / TAU * 8) % 1) - .5) > .2]
# ---------- le note che escono dagli strumenti e ballano nel cielo: una croma, due crome legate, una chiave di violino (bianche: il colore lo da' il gioco) ----------
nuova('note', 2300); nota_m = mat('nota', (1, 1, 1), .22, 0, .8)
def testa_n(x): k = qui(); palla((0, 0, 0), (.335, .185, .235), nota_m, 22); da(k, Matrix.Translation((x, 0, .24)) @ Matrix.Rotation(-.38, 4, 'Y'))
k = qui(); testa_n(-.16); tubo([(.13, 0, .30), (.13, 0, 1.62)], [.062, .058], nota_m, 10); tubo(curva([(.13, 0, 1.62), (.22, 0, 1.36), (.50, 0, 1.12), (.62, 0, .86), (.50, 0, .56)], 6), [.075 + .045 * sin(pi * min(1, i / 14)) - .0035 * max(0, i - 8) for i in range(25)], nota_m, 10); pezzo('croma', (.10, 0, .84), nati(k))
k = qui(); [(testa_n(x), tubo([(x + .29, 0, .30), (x + .29, 0, 1.50 + (x + .46) * .17)], .058, nota_m, 10)) for x in (-.62, .30)]; sagoma([(-.385, 1.34), (.645, 1.52), (.645, 1.78), (-.385, 1.60)], -.075, .075, nota_m, .04); pezzo('coppia', (0, 0, .92), nati(k))
k = qui(); C_ = curva([(-.24, 0, .05), (-.12, 0, -.13), (.10, 0, -.13), (.21, 0, .06), (.16, 0, .45), (.04, 0, 1.10), (-.07, 0, 1.62), (-.02, 0, 1.98), (.14, 0, 2.13), (.24, 0, 1.94), (.15, 0, 1.62), (-.12, 0, 1.32), (-.38, 0, 1.03), (-.45, 0, .70), (-.27, 0, .43), (.06, 0, .34), (.36, 0, .47), (.45, 0, .75), (.31, 0, 1.00), (.05, 0, 1.02), (-.12, 0, .85), (-.07, 0, .66), (.06, 0, .60)], 4); n_ = len(C_)
tubo(C_, [.050 + .036 * abs(sin(pi * 3.5 * i / n_)) for i in range(n_)], nota_m, 9); palla((-.20, 0, .06), (.115, .095, .115), nota_m, 14); pezzo('chiave', (0, 0, 1.0), nati(k))
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/orchestra_jazz.blend', compress=True); print('RISULTATO modelli', len(TUTTE)); sys.stdout.flush()
if 'subito' in sys.argv: sys.exit()
# ---------- provino ----------
X = dict(batteria=(-1.8, 0, 0, 1, 0), bassista=(1.75, -.6, 0, 1, 0), metronomo=(4.9, .6, 0, .70, .10), cerchio=(7.9, 0, 1.45, .40, .25), martelletto=(-4.6, 0, 0, .8, .6), arpa=(-5.5, 5.5, 0, .11, 0), note=(0, 0, -9, 1, 0))
bpy.context.view_layer.update()
for c in TUTTE:
    x, y, z, k, g = X[c.name[13:]]; M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(g, 4, 'Z') @ Matrix.Scale(k, 4)
    for o in c.objects:
        if o.get('pezzo') == 'pendolo': o.matrix_world = Matrix.Translation((0, -1.02, PZ)) @ Matrix.Rotation(-incl, 4, 'X') @ Matrix.Rotation(.28, 4, 'Y') @ Matrix.Translation((0, 1.02, -PZ)) @ o.matrix_world
        o.matrix_world = M @ o.matrix_world
CO = sc.collection; ca = bpy.data.objects.new('c', bpy.data.cameras.new('c')); CO.objects.link(ca); sc.camera = ca; ca.data.lens = 56; ca.location = (1.8, -17.5, 1.9); ca.rotation_euler = (V((1.8, 0, 1.45)) - ca.location).to_track_quat('-Z', 'Y').to_euler()
s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 2.8; s.data.color = (1, .92, .82); s.data.angle = .3; s.rotation_euler = (.85, .30, .2); CO.objects.link(s); wo = bpy.data.worlds.new('w'); sc.world = wo; wo.use_nodes = True; wo.node_tree.nodes['Background'].inputs[0].default_value = (.36, .42, .62, 1); wo.node_tree.nodes['Background'].inputs[1].default_value = 1.0
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 12; sc.cycles.use_denoising = True; sc.render.threads_mode = 'FIXED'; sc.render.threads = 6; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x, sc.render.resolution_y = 1500, 560; sc.render.filepath = W + '/provino_orchestra.png'; bpy.ops.render.render(write_still=True); print('RISULTATO provino')
