"""Il nido dell'Isola: una conchiglia grandissima, aperta. La valva di sotto tiene un nido di strisce di palma e di piume; quella di sopra sta in piedi dietro la mamma come un
ventaglio di madreperla, e si accende piano ogni volta che nasce un pulcino (game/nido_isola.js). Nient'altro: un poco di sabbia intorno. Il forno e le mani: nidi_forno.py."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nidi_forno.py'), encoding='utf-8').read())
NC, RC, FI, YC, SU = 17, 4.02, 64., 2.52, np.array([0, 1., 0]) # quante coste, il raggio della valva, mezza apertura del ventaglio, a che altezza sta l'orlo
GI = math.radians(9.); AV, DS_ = DE * math.cos(GI) + LA * math.sin(GI), LA * math.cos(GI) - DE * math.sin(GI) # la conchiglia guarda un poco di lato: avanti, a destra
costa = lambda f: .5 + .5 * np.cos(math.pi * NC * f); tonda = lambda f: costa(f) ** .75
# ================= I DISEGNI: u attraverso il ventaglio, v dal cardine all'orlo =================
def fuori(w=2048, h=1024): # crema, con le fasce di crescita color albicocca e rosa antico; in altezza solo l'ultima parte (t da .4 a 1), quella che esce dalla sabbia
    rr = np.random.default_rng(3); X, Y = np.meshgrid(np.linspace(-1, 1, w), np.linspace(0, 1, h)); r = costa(X); q = rumore(rr, w, h, 5, 3); v = Y + .010 * q - .010 * (1 - r); on = np.interp(v, np.linspace(-.1, 1.1, 44), rr.random(44)); g2 = rumore(rr, w, h, 120, 24); li = np.abs(np.sin((v * 74 + .4 * rumore(rr, w, h, 12, 6)) * math.pi)) ** 5; st = .5 + .5 * np.cos(X * NC * math.pi * 5)
    c = mesc(esa('#f3e7d6'), esa('#e0ab92'), .72 * sm(.38, .80, on) * (.66 + .34 * r)); c = mesc(c, esa('#c98c84'), .50 * sm(.66, .97, on)); c = mesc(c, esa('#fbf4e8'), .45 * sm(.70, 1., r) * (.6 + .4 * q)); c = c * (.80 + .22 * r ** .8 + .03 * g2 + .035 * (st - .5))[..., None]; c = mesc(c, c * np.array([.97, .84, .79]), .75 * li); return np.clip(c * np.array([1.06, .985, .95]), 0, 1), np.clip(.45 + .16 * g2 + .30 * (1 - li) + .14 * st, 0, 1)
def dentro(w=1024, h=512): # madreperla: rosa di conchiglia al cardine, avorio all'orlo, e un velo verde acqua e lilla
    rr = np.random.default_rng(9); X, Y = np.meshgrid(np.linspace(-1, 1, w), np.linspace(0, 1, h)); r = costa(X); q, q2 = rumore(rr, w, h, 4, 3), rumore(rr, w, h, 7, 6); y = Y + .05 * q; c = mesc(esa('#b58070'), esa('#d8b0a0'), sm(.02, .42, y)); c = mesc(c, esa('#efdfce'), sm(.36, .88, y)); c = mesc(c, esa('#c99a86'), .50 * sm(.045, .015, np.abs(y - .925)))
    i = .5 + .5 * np.sin((y * 3.1 + .55 * q2 + .16 * X * X * 4) * math.tau); c = mesc(c, esa('#b9d3cb'), .34 * sm(.62, 1., i) * sm(.15, .5, y)); c = mesc(c, esa('#d3bcdc'), .38 * sm(.62, 1., 1 - i) * sm(.10, .4, y)); c = c * (.80 + .22 * r ** .7)[..., None]; return np.clip(c, 0, 1), np.clip(.5 + .10 * q2, 0, 1)
def sabbia(n=512): rr = np.random.default_rng(8); f = fbm(rr, n, n, 6, 6, 5); Y = np.arange(n)[:, None] / n; on = .5 + .5 * np.sin((Y * 9 + .35 * rumore(rr, n, n, 5, 3)) * math.tau); g = rr.random((n, n)); c = mesc(esa('#d9c092'), esa('#f3e5c6'), np.clip(.45 + .5 * f + .20 * (on - .5) + .22 * (g - .5), 0, 1)); return np.clip(c * (1 - .24 * (g > .985))[..., None], 0, 1), np.clip(.5 + .28 * f + .18 * on + .10 * (g - .5), 0, 1)
def palma(w=256, h=512): # tre fili di foglia affiancati, lisci, con le venature sottili per il lungo
    rr = np.random.default_rng(5); X, Y = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h)); k = X * 3; i = np.minimum(k.astype(int), 2); b = np.minimum(k - i, 1 - (k - i)); f = rumore(rr, w, h, 60, 2); f2 = rumore(rr, w, h, 14, 5); c = mesc(esa('#cfb27c'), esa('#eedfb8'), np.clip(.55 + .30 * f + .25 * f2 + np.array([.10, -.12, .04])[i], 0, 1)); s = sm(.0, .11, b); return np.clip(c * (.62 + .38 * s)[..., None], 0, 1), np.clip(.15 + .60 * s ** .6 + .22 * f, 0, 1)
mate('fuori', fuori(), (1, 1), ril=.010, grana=(10, .02, .0005), macchie=(1.6, .04)); mate('palma', palma(), (1, 1.3), ril=.010, grana=(14, .03, 0), macchie=(1.2, .07)); mate('dentro', dentro(), (1, 1), ril=.004, grana=(6, .012, 0), macchie=(1.1, .04)); mate('labbro', tinta='#f3e6d3', grana=(14, .04, .002), macchie=(2., .06)); mate('sabbia', sabbia(), (1.6, 1.6), ril=.030, grana=(3, .05, 0)); rametti_()
N = Nido('isola'); rr = N.rr; PALMA = ['#cdb27e', '#dcc698', '#b99a66', '#e6d5ae', '#a98a58', '#c3b283']
# ================= LE DUE VALVE: un ventaglio di coste che nasce dal cardine, dietro =================
def pianta(f, t): # (di lato, avanti dal cardine) e quanto si e' vicini all'orlo
    p = np.radians(f * FI); L = 2 * RC * np.cos(p) * (1 - .055 * np.abs(f) ** 7) * (1 + .020 * (tonda(f) - .5) * t ** 4); x, d = L * t * np.sin(p), L * t * np.cos(p); return x, d, np.hypot(x, d - RC) / RC
def spinge(P, h, su): n = normali(P, False, False); n = n * np.sign((n * su).sum(-1, keepdims=True)); return P + n * h[..., None]
def sotto(f, t, off=0.): # la valva che tiene il nido; off > 0: verso fuori
    x, d, r = pianta(f, t); y = .10 + (YC - .10) * np.clip(r, 0, 1.2) ** 3.1; k = sm(.80, 1., np.abs(f)) * sm(.0, .3, t); y = y + (YC - y) * .85 * k; P = x[..., None] * DS_ + (d - RC)[..., None] * AV + y[..., None] * SU; w = x[..., None] * DS_ * .5 + (d - RC)[..., None] * AV * .5 - SU * 1.2; return spinge(P, off + (.105 * tonda(f) - .045) * np.clip(t, 0, 1) ** .9 + .016 * ((t * 8.3) % 1) * sm(.3, .6, t), w)
PENDE = math.radians(25.); SU2, NV = SU * math.cos(PENDE) - AV * math.sin(PENDE), AV * math.cos(PENDE) + SU * math.sin(PENDE)
def sopra(f, t, off=0.): # quella aperta: concava verso chi guarda; off > 0: verso chi guarda
    x, d, r = pianta(f, t); P = (x * .99)[..., None] * DS_ + (YC + .02) * SU - AV * RC * .985 + (d * .94)[..., None] * SU2 - (1.15 * np.clip(1 - r * r, 0, 1) ** .85)[..., None] * NV; return spinge(P, off - (.085 * tonda(f) - .040) * np.clip(t, 0, 1) ** .9, NV)
F_, F8 = np.linspace(-1, 1, NC * 4 + 1), np.linspace(-1, 1, NC * 8 + 1); BO = 5 / NC # il pezzo davanti, che si guarda da vicino, finisce in una valle fra due coste
def rete_(fn, T, F=F_, off=0.): f, t = np.meshgrid(F, T); return fn(f, t, off), np.stack([(f + 1) / 2, t], -1)
giu = lambda U: np.stack([U[..., 0], np.clip((U[..., 1] - .4) / .6, 0, 1)], -1)
P, U = rete_(sotto, np.array([.835, .865, .895, .925, .955, .98, 1.]), np.linspace(-BO, BO, 5 * 8 + 1)); N.pezza(P, 'fuori', 2.6, da=(0, 3.4, 0), UM=giu(U), m=(0, .46, 0))
for a, b in ((-1, -BO), (BO, 1)): P, U = rete_(sotto, np.array([.55, .68, .80, .88, .95, 1.]), np.linspace(a, b, 6 * 6 + 1)); N.pezza(P, 'fuori', .9, da=(0, 3.4, 0), UM=giu(U), m=(0, .46, 0))
P, U = rete_(sopra, np.concatenate([[.03, .10], np.linspace(.18, .92, 12), [.965, 1.]])); N.pezza(P, 'dentro', .95, verso=NV, UM=U, m=(0, .30, 0))
P, U = rete_(sopra, np.linspace(.03, 1, 8), np.linspace(-1, 1, NC * 2 + 1), -.10); N.pezza(P, 'fuori', .35, verso=-NV, UM=giu(U), m=(0, .55, 0)) # il dorso, che si vede solo arrivando
def labbro(fn, passi, su, m, F): # l'orlo: sottile e tondo, che va dal fuori al dentro
    R = np.stack([fn(np.stack([F, F]), np.array([[t - .03], [t]]), o)[1] for t, o in passi]); k = (len(F) - 1) // 2
    for a, b in ((0, k), (k, 2 * k)): N.pezza(R[:, a:b + 1], 'labbro', .9, verso=su, m=m)
labbro(sotto, ((1.0, .0), (1.008, -.020), (1.003, -.052), (.972, -.070), (.86, -.075)), SU - AV * .1, (0, .34, .02), F8); labbro(sopra, ((1.0, .0), (1.012, -.05), (1.0, -.10)), SU2, (0, .40, .02), F_)
for e in (-1, 1): # il cardine: due orecchie basse, una per parte
    u, v = np.meshgrid(np.linspace(0, 1, 6), np.linspace(-1, 1, 5)); P = -AV * RC * .97 + SU * YC + DS_ * (e * (-.03 + 1.45 * u))[..., None] + SU * ((.34 - .20 * u) * v + .04 * np.sin(u * 9))[..., None] + AV * ((.30 * np.sqrt(np.clip(1 - v * v, 0, 1)) - .20) * (1 - .35 * u) + .50 * u)[..., None]; N.pezza(P, 'labbro', .8, verso=AV + SU * .3, tinta='#e6c6b4', m=(0, .5, 0))
# ================= DENTRO: un anello di strisce di palma, morbide, che riempie lo spazio fra la conchiglia e il letto =================
P = tondo([(3.12, 2.28), (3.32, 2.48), (3.58, 2.50), (3.78, 2.40), (3.80, 2.30)], 48, lambda g, t: 1 + .012 * np.sin(np.radians(g * 7)) + .010 * np.sin(np.radians(g * 13))); N.pezza(P, 'vena', .5, verso=(0, 1, 0), tinta='#8d734a', cu=True, m=(0, .95, 0))
PER, COP, A_, B_, IN = 24, 12, .185, .060, math.radians(30.) # la treccia: quanti giri in tutto, quante copie, quanto va di lato e quanto sale, quanto e' inclinata verso fuori
with N.gruppo('treccia'):
    for i in range(3):
        s = np.linspace(-1, 1, 25) * PER / COP / 2; th = math.tau * (s + i / 3); g = s * 360 / PER; a, b = A_ * np.sin(th), B_ * np.sin(2 * th); P = np.stack([qui(x, 3.53 + l * math.cos(IN) + h * math.sin(IN), 2.56 - l * math.sin(IN) + h * math.cos(IN)) for x, l, h in zip(g, a, b)]); q = nastro(P, .215, qui(0, math.sin(IN), math.cos(IN)), 3, .16); L = np.linalg.norm(np.diff(P, axis=0), axis=1); v = np.concatenate([[0], L.cumsum()]) + i * .41; UM = np.stack([np.broadcast_to(np.linspace(.01, .99, 4), q.shape[:2]), np.broadcast_to(v[:, None], q.shape[:2])], -1); N.pezza(q, 'palma', 3., verso=qui(0, .4, 1.), UM=UM, m=(0, .72, 0))
N.copia('treccia', *[giraY(360 / COP * k) for k in range(1, COP)])
def ilt(r): # il letto: una stuoia di palma arrotolata, cucita giro dopo giro, e un poco di piume chiare dove stanno le uova
    fondo('#a88a58'); n = 1300; w = np.linspace(0, math.tau * 18.4, n); R_ = .05 + .19 * w / math.tau; P = np.stack([R_ * np.cos(w), letto(R_) + .03 + .006 * np.sin(w * 5.3), R_ * np.sin(w)], 1); C = np.array([al(esa(c)) for c in ('#cbb07c', '#d6bf8e', '#c3a670')])[(w / math.tau * 3 + .6 * np.sin(w * .31)).astype(int) % 3] * (1 + .05 * np.sin(w * 2.7))[:, None]; V, F, C, U = filari(P[None], np.array([.092]), 0, C[None], 8, pari=True); maglia('stuoia', V, F, fibrosa('stuoia', 2.2, 60., .40, .003), np.clip(C, 0, 1), U)
    Q, K = [], []
    for k in range(1, 18):
        q = .05 + .19 * k; m = max(6, round(math.tau * q / .33)); a = (np.arange(m) + .5 * (k % 2)) / m * math.tau + r.normal(0, .02, m); s = np.linspace(-1, 1, 7)[None]; rad = q + .19 * (a / math.tau)[:, None] + .112 * s; g = a[:, None] + .055 * s / max(q, .4); Q.append(np.stack([rad * np.cos(g), letto(rad) + .03 + .108 * np.sqrt(np.clip(1.06 - s * s, 0, 1)), rad * np.sin(g)], -1)); K.append(np.array([al(esa(c)) for c in ('#e4d2a6', '#dcc696', '#ecdcb6')])[r.integers(0, 3, m)] * r.normal(1, .05, (m, 1)))
    Q, K = np.concatenate(Q), np.concatenate(K); V, F, C, U = filari(Q, np.full(len(Q), .040), .75, np.clip(K, 0, 1), 6, pari=True); maglia('punti', V, F, fibrosa('punti', 3., 70., .35, .002), C, U); piumino(r, 330, ['#f3ede0', '#f9f4e8', '#f4ebcb', '#e6e0d2'], ('petto', 'nuca'), (.30, .56), (.11, .20), r0=2.7)
N.letto(ilt, 1., .97)
# ================= LA SABBIA: la conchiglia ci e' mezza affondata =================
duna = lambda g, t: 1 + (.075 * np.sin(np.radians(g * 2 + 40)) + .045 * np.sin(np.radians(g * 5 + 10)) + .020 * np.sin(np.radians(g * 11))) * (1 - .8 * t); DUNA = [(5.80, -.10), (5.30, .12), (4.80, .42), (4.35, .76), (3.92, 1.04), (3.50, 1.17), (3.05, 1.12), (2.40, .95)]
N.pezza(tondo(DUNA, 22, duna, -60, 60), 'sabbia', .95, verso=(0, 1, 0), m=(0, .92, 0)); N.pezza(tondo(DUNA, 34, duna, 60, 300), 'sabbia', .22, verso=(0, 1, 0), m=(0, .92, 0))
def lampade(sc): # la luce che nasce in fondo alla valva di sopra, dietro la mamma
    for x, y, d, e in ((0, 2.0, 1.25, 52), (-1.7, 3.4, 1.2, 44), (1.7, 3.4, 1.2, 44), (0, 4.9, 1.3, 50)): l = bpy.data.lights.new('l', 'POINT'); l.energy = e; l.shadow_soft_size = .55; o = bpy.data.objects.new('l', l); o.location = B3(DS_ * x + SU * YC - AV * RC + SU2 * y + NV * (d - .55)); sc.collection.objects.link(o)
N.impacca(); N.cuoci(lampade=lampade, caldo=(.84, .98, 1.12)); N.esporta((84, 86))
