"""Il nido del Marzapane: fili di caramello filato sopra un grande biscotto al burro, e dietro la mamma una gabbia di caramello come quelle dei pasticceri. A ogni pulcino che
nasce una luce corre dai fili del nido fino in cima alla gabbia (game/nidi_cotti.js). Il forno e le mani: nidi_forno.py."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nidi_forno.py'), encoding='utf-8').read())
SU = np.array([0, 1., 0]); FONDI, MEDI, CHIARI, ORO = ['#a4541a', '#b7651e', '#c67828'], ['#d58a32', '#e09b41', '#eaab53'], ['#f2bc68', '#f6c87c'], ['#ffdc98', '#fbcf80']
# ================= I DISEGNI =================
def caramello(w=64, h=512): # un filo di zucchero cotto: striato per il lungo, con qualche bollicina
    rr = np.random.default_rng(5); X, Y = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h)); f, g = rumore(rr, w, h, 6, 3), rumore(rr, w, h, 3, 16); bo = np.clip(sfoca((rr.random((h, w)) > .996).astype(float), 1) * 6, 0, 1); z = np.clip(.80 + .16 * f + .12 * g + .18 * np.cos((X - .25) * math.tau) + .2 * bo, 0, 1); return np.clip(np.stack([.10 + .90 * z ** .5, z, z ** 1.35], -1), 0, 1), np.clip(.5 + .3 * f, 0, 1)
def biscotto(w=192, h=768): # un dentello dell'orlo: x da una valle all'altra, y dal bordo verso il nido; il forellino in mezzo
    rr = np.random.default_rng(6); X, Y = np.meshgrid((np.arange(w) + .5) / w, (np.arange(h) + .5) / h); q = rumore(rr, w, h, 4, 9); q = .5 * (q + q[:, ::-1]); p = rumore(rr, w, h, 24, 60); p = .5 * (p + p[:, ::-1]); c = mesc(esa('#a9682b'), esa('#dca461'), sm(.10, .46, Y + .05 * q)); c = mesc(c, esa('#ecc084'), .8 * sm(.40, .62, Y + .10 * q)); d = np.hypot((X - .5) / .115, (Y - .60) / .034); c = mesc(c, esa('#84501f'), sm(1.05, .75, d)); c = mesc(c, esa('#c08444'), .5 * sm(1.7, 1.0, d) * (d > 1)); po = sm(.45, .75, p); c = mesc(c, c * .84, .6 * po); return np.clip(c, 0, 1), np.clip(.80 - .75 * sm(1.1, .7, d) - .22 * po + .10 * q, 0, 1)
mate('caramello', caramello(), (.30, 2.2), ril=.003, grana=(6, .03, 0), macchie=(1.4, .06)); mate('biscotto', biscotto(), (1, 1), ril=.030, grana=(16, .05, .004), macchie=(1.3, .06)); rametti_()
def lucida(sc, rr): # i fili della parete sono di vetro: il sole ci scivola sopra
    for m in bpy.data.materials:
        if m.name.startswith('fila'): b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = .24; b.inputs['Specular IOR Level'].default_value = .9; m.node_tree.links.new(b.inputs['Base Color'].links[0].from_socket, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .30 # lo zucchero cotto lascia passare la luce
V_ = (2.0, 14., .12, .0006)
muro([dict(n=170, lung=(3.0, 6.0), grosso=(.040, .062), tinte=FONDI, alto=(-.04, .03), pend=7, onda=.12, vena=V_, punti=27, lati=8), dict(n=150, lung=(3.0, 6.0), grosso=(.030, .050), tinte=FONDI[1:] + MEDI, alto=(.04, .11), pend=10, onda=.16, vena=V_, punti=27, lati=8), dict(n=110, lung=(2.6, 5.4), grosso=(.022, .040), tinte=MEDI + CHIARI, alto=(.12, .19), pend=12, onda=.20, vena=V_, punti=27, lati=8), dict(n=46, lung=(2.4, 5.0), grosso=(.013, .024), tinte=CHIARI + ORO, alto=(.20, .28), pend=15, onda=.24, vena=V_, punti=27, lati=6)], fondo_='#b0641f', altro=lucida)
N = Nido('dolci'); rr = N.rr; parete(N, 1.05, m=(0, .30, .55))
# ================= L'ORLO: anelli interi di zucchero filato, uno sull'altro, e fili che scendono a festone con la goccia =================
def filo_(P, r, tinta, dens): return N.pezza(tubo(P, r, 6), 'caramello', dens, tinta=al(esa(tinta)) * rr.uniform(.9, 1.08), m=(0, .16, .65), cu=True)
for i in range(13):
    R_, y0, r0 = rr.uniform(3.34, 3.64), 2.26 + .34 * i / 12 + rr.uniform(-.03, .03), rr.uniform(.026, .056); f = rr.uniform(0, 6.28, 5); ti = (MEDI + CHIARI + ORO)[rr.integers(0, 7)]
    for a_ in range(-45, 315, 90): # un quarto alla volta, cosi' sta nel foglio
        g = np.linspace(a_, a_ + 90, 19); w = np.radians(g); filo_(np.stack([qui(q, R_ + .06 * math.sin(3 * v + f[0]) + .03 * math.sin(8 * v + f[1]), y0 + .07 * math.sin(4 * v + f[2]) + .035 * math.sin(9 * v + f[3])) for q, v in zip(g, w)]), r0 * (1 + .16 * np.sin(5 * w + f[4])), ti, .72 if a_ == -45 else .34)
def festone(g0, largo, fondo_, r, dens): t = np.linspace(0, 1, 15); y = 2.42 - fondo_ * np.sin(math.pi * t) ** .8; g = g0 + largo * (t - .5); filo_(np.stack([qui(a, float(raggio(b)) + .10 + .05 * math.sin(math.pi * c), b) for a, b, c in zip(g, y, t)]), r * (1 + .15 * np.sin(t * 19 + g0)), (CHIARI + ORO + MEDI[1:])[rr.integers(0, 6)], dens); return qui(g0, float(raggio(2.42 - fondo_)) + .15, 2.42 - fondo_)
for g0 in np.arange(-66, 67, 9.5):
    p = festone(g0 + rr.uniform(-3, 3), rr.uniform(11, 20), rr.uniform(.45, 1.25), rr.uniform(.020, .034), .75)
    if rr.random() < .6: l = rr.uniform(.10, .26); N.pezza(tubo(np.stack([p - SU * l * k for k in (0, .35, .7, .9, 1)]), np.array([.022, .020, .040, .034, .004]), 7), 'caramello', 1., tinta=rr.choice(CHIARI), m=(0, .10, .65), cu=True)
for g0 in np.arange(80, 281, 20): festone(g0 + rr.uniform(-5, 5), rr.uniform(14, 24), rr.uniform(.5, 1.2), rr.uniform(.020, .034), .25)
# ================= LA GABBIA: archi di caramello che si incrociano dietro la mamma, tutti sulla stessa cupola =================
BASE, CIMA = 2.42, 6.7; cupola = lambda y: 3.50 + .62 * np.sin(math.pi * np.clip((y - BASE) / (CIMA * 1.35), 0, 1))
def filo(g, y, r, dens=.55): # g: gradi, y: altezza; il colore va dall'ambra scura in basso all'oro in alto
    P = np.stack([qui(a, cupola(b), b) for a, b in zip(g, y)]); k = sm(0, CIMA, y - BASE)[:, None, None]; c = al(esa('#b0651f')) * (1 - k) + al(esa('#f6c069')) * k; return N.pezza(tubo(P, r, 5), 'caramello', dens, tinta=np.broadcast_to(c, (len(P), 6, 3)) * rr.uniform(.9, 1.08), m=(0, .15, .75), cu=True)
def arco(c, w, alto, r): t = np.linspace(0, 1, 27); s = np.sin(math.pi * t) ** .72; f = rr.uniform(0, 6.28); y = BASE + alto * s; filo(c - w + 2 * w * t + 1.2 * np.sin(t * 7 + f) * np.sin(math.pi * t), y, r * (1 + .10 * np.sin(t * 23 + f))); return qui(c, float(cupola(BASE + alto)), BASE + alto)
cime = [arco(180 + d, 27, CIMA - 2.9 * (d / 46) ** 2, .058) for d in np.linspace(-46, 46, 9)]; [arco(180 + d, 12.5, 2.7 - .9 * (d / 66) ** 2, .044) for d in np.linspace(-66, 66, 13)]
for i in range(9): # lo zucchero versato a filo, avanti e indietro
    y0 = 3.0 + .52 * i; w = 58 * math.sqrt(max(.05, 1 - ((y0 - BASE) / (CIMA + .1)) ** 2)); t = np.linspace(-1, 1, 25); f1, f2 = rr.uniform(0, 6.28, 2); filo(180 + w * t, y0 + .26 * np.sin(t * 5 + f1) + .14 * np.sin(t * 11 + f2) - .5 * t * t, .026 * (1 + .25 * np.sin(t * 17 + f2)))
for p in cime: N.pezza(palla(p + SU * .02, (.115, .135, .115), 8, 6), 'caramello', 1., tinta='#f0b557', m=(0, .10, .75), cu=True)
# ================= IL BISCOTTO, E IL LETTO DI ZUCCHERO FILATO =================
DENTI = 40; PROF = [(4.86, -1.10), (5.02, .20), (5.04, .46), (4.94, .60), (4.66, .65), (4.25, .62), (3.8, .60), (2.9, .60)]; onda = lambda g, t: 1 + .026 * np.abs(np.cos(np.radians(g * DENTI / 2))) * (1 - np.minimum(1, t * 1.6)) - .013
for a, b, n, d in ((-63, 63, 14 * 6, .95), (63, 297, 26 * 4, .22)): P = tondo(PROF, n, onda, a, b); v = np.concatenate([[0], np.linalg.norm(np.diff(np.array(PROF), axis=0), axis=1).cumsum()]); v = v / v[-1]; N.pezza(P, 'biscotto', d, verso=(0, 1, 0), UM=np.stack(np.meshgrid(np.linspace(a, b, P.shape[1]) * DENTI / 360, v * .98 + .01), -1), m=(0, .85, 0))
def ilt(r): fondo('#cfa29b'); piumino(r, 1500, ['#e6beb5', '#dbaca4', '#efd0c5', '#cf9d95', '#eac8ba'], ('petto', 'nuca'), (.42, .78), (.0, .11), giro=.28); paglia(r, 120, CHIARI + ORO + MEDI[1:], (.9, 2.6), (.012, .022), (.10, .17), storto=.14) # zucchero filato rosa antico, steso in tondo, e qualche filo di caramello
N.letto(ilt, .5, 1.12)
def lampade(sc): # la luce che passa fra i fili e cade sul biscotto
    for k in range(10): l = bpy.data.lights.new('l', 'POINT'); l.energy = 3.4; l.shadow_soft_size = .4; o = bpy.data.objects.new('l', l); o.location = B3(qui(36 * k + 18, 4.05, .95)); sc.collection.objects.link(o)
N.impacca(); N.cuoci(lampade=lampade, caldo=(.84, 1., 1.14)); N.esporta((84, 86))
