"""Il nido della Neve: rametti brinati con la neve appoggiata sull'orlo, i ghiaccioli che pendono, e dietro la mamma cinque grandi cristalli di ghiaccio: a ogni pulcino che
nasce se ne accende uno da dentro (game/nidi_cotti.js: la terza cifra del materiale dice quale). Il forno e le mani: nidi_forno.py."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nidi_forno.py'), encoding='utf-8').read())
SU = np.array([0, 1., 0])
# ================= I DISEGNI =================
def ghiaccio(w=1152, h=768): # sei facce affiancate: spigoli chiari, un cuore piu' chiaro, crepe sottili e bollicine verso il piede
    rr = np.random.default_rng(12); X, Y = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h)); k = (X * 6) % 1; e = np.minimum(k, 1 - k); a, b, d, f = rumore(rr, w, h, 30, 9), rumore(rr, w, h, 14, 5), rumore(rr, w, h, 40, 14), rumore(rr, w, h, 9, 3); c = mesc(esa('#1f5686'), esa('#3f86b4'), sm(.02, .55, Y + .10 * b)); c = mesc(c, esa('#86bfdc'), sm(.55, 1.02, Y + .06 * b)); c = mesc(c, esa('#7fbcdc'), .60 * sm(.42, .05, np.abs(k - .5 + .16 * f)) * (.35 + .65 * sm(-.4, .5, b))); c = c * (1 + .30 * f + .12 * d)[..., None]
    cr = np.maximum(sm(.055, .0, np.abs(a)) * sm(-.1, .4, b), .8 * sm(.04, .0, np.abs(d + .25)) * sm(.0, .5, -f)); c = mesc(c, esa('#d8f0fb'), .62 * cr); bo = sfoca((rr.random((h, w)) > .9965).astype(float), 1) * 9; c = mesc(c, esa('#cfe9f6'), .8 * np.clip(bo, 0, 1) * sm(.60, .05, Y)); c = mesc(c, esa('#dff3fc'), .80 * np.exp(-(e / .026) ** 2)); return np.clip(c, 0, 1), np.clip(.5 + .22 * a + .20 * cr, 0, 1)
def neve(n=512): rr = np.random.default_rng(8); f = fbm(rr, n, n, 5, 5, 5); g = rr.random((n, n)); c = mesc(esa('#cfdced'), esa('#fbfdff'), np.clip(.62 + .55 * f, 0, 1)); return np.clip(c + .10 * (g > .992)[..., None], 0, 1), np.clip(.5 + .40 * f + .05 * (g - .5), 0, 1)
mate('ghiaccio', ghiaccio(), (1, 1), ril=.006, grana=(5, .015, 0), macchie=(.9, .04)); mate('neve', neve(), (1.9, 1.9), ril=.045, grana=(22, .02, .002), macchie=(1.2, .03)); rametti_()
BRINA, LEGNO = ['#b9bec6', '#cdd3da', '#a9adb4', '#dfe4ea'], ['#9a8370', '#ad967f', '#84705e', '#bba58c', '#7a6757']
def nevica(sc, rr): # la neve ferma fra un rametto e l'altro, prima della fotografia della parete
    V, F, k = [], [], 0
    for i in range(int(46 * (.6 if PROVA else 1))):
        x, y = rr.uniform(0, QUARTO), rr.uniform(.05, ALTA) ** 1.0; a, b, c = rr.uniform(.18, .62), rr.uniform(.020, .042), rr.uniform(.05, .10); nu, nv = 12, 6; A, B = np.meshgrid(np.linspace(0, math.tau, nu, endpoint=False), np.linspace(0, math.pi, nv)); p = np.stack([x + a * np.sin(B) * np.cos(A) * (1 + .2 * np.sin(3 * A + i)), y - b * np.cos(B) + .035 * np.sin(A * 2 + i) + .03 * np.sin(np.sin(B) * np.cos(A) * 5 + i), rr.uniform(.12, .30) + c * np.sin(B) * np.sin(A)], -1).reshape(-1, 3)
        for s_ in (0, QUARTO, -QUARTO): V.append(p + (s_, 0, 0)); q = (np.arange(nv - 1)[:, None] * nu + np.arange(nu)[None]).ravel(); r_ = (np.arange(nv - 1)[:, None] * nu + (np.arange(nu)[None] + 1) % nu).ravel(); F.append(np.stack([q, r_, r_ + nu, q + nu], 1) + k); k += len(p)
    V = np.concatenate(V); maglia('fiocchi', V, np.concatenate(F), liscia('fiocchi'), np.repeat(al(esa('#f4f8fc'))[None], len(V), 0))
muro([dict(n=230, lung=(1.4, 3.4), grosso=(.030, .050), tinte=LEGNO, alto=(-.04, .04), pend=9, onda=.04, vena=(4., 40., .5, .004)), dict(n=210, lung=(1.0, 2.8), grosso=(.022, .044), tinte=LEGNO + BRINA[:1], alto=(.04, .12), pend=12, onda=.05, vena=(4., 40., .5, .004)), dict(n=170, lung=(.8, 2.4), grosso=(.020, .040), tinte=LEGNO[:4] + LEGNO[:4] + BRINA[:2], alto=(.12, .20), pend=15, onda=.05, vena=(4., 40., .45, .004)), dict(n=34, lung=(.6, 1.8), grosso=(.016, .028), tinte=BRINA, alto=(.18, .26), pend=14, onda=.05, vena=(5., 60., .4, .003))], fondo_='#55473c', polvere=('#eaf1f8', 1.75), altro=nevica)
N = Nido('neve'); rr = N.rr; parete(N, 1.05)
# ================= LA NEVE SULL'ORLO: cuscini tondi, piu' gonfi davanti a sinistra; dove manca si vedono i rami =================
gonfia = lambda g: np.clip(.52 + .34 * np.sin(np.radians(g * 3 + 118)) + .30 * np.sin(np.radians(g * 7 + 20)) + .17 * np.sin(np.radians(g * 16 + 60)) + .10 * np.sin(np.radians(g * 29 + 10)), 0, 1.2)
g_, f_ = np.meshgrid(np.linspace(-180, 180, 121), np.linspace(-1, 1, 9)); w_ = sm(.10, .65, gonfia(g_)) * (.52 + .52 * gonfia(g_)); a_ = np.radians(90 + 128 * f_); lu = .045 * np.sin(np.radians(g_ * 23)) * (np.abs(f_) > .4)
P = np.stack([np.stack([qui(g, 3.52 - .33 * w * math.cos(a) , 2.60 - .17 * (1 - w) + .235 * w * math.sin(a) + l * w) for g, a, w, l in zip(*R)]) for R in zip(g_, a_, w_, lu)]); N.pezza(P[:, :41], 'neve', .55, verso=SU, m=(0, .62, 0)); N.pezza(P[:, 40:81], 'neve', 1.15, verso=SU, m=(0, .62, 0)); N.pezza(P[:, 80:], 'neve', .55, verso=SU, m=(0, .62, 0))
k_ = 0
while k_ < 52: # i rami dell'orlo stanno solo dove la neve non li copre: li' si vedono
    g0 = rr.uniform(-180, 180)
    if gonfia(g0) > .34 and rr.random() > .10: continue
    k_ += 1; l = rr.uniform(1.0, 2.4); t = np.linspace(-.5, .5, 8); f1, f2 = rr.uniform(0, 6.28, 2); R0_, y0 = rr.uniform(3.32, 3.64), rr.uniform(2.34, 2.60); e = np.clip((np.abs(t) - .30) / .20, 0, 1) ** 1.5 * rr.uniform(.1, 1); gg = g0 + np.degrees(t * l / R0_); q = rr.random(); N.pezza(tubo(np.stack([qui(a, b, c) for a, b, c in zip(gg, R0_ + .035 * np.sin(t * l * 4 + f2) + .10 * e, y0 + .05 * rr.normal() * t * l + .03 * np.sin(t * l * 3 + f1) + .10 * e)]), (.050 if q < .5 else .036) * np.interp(t, (-.5, -.35, .3, .5), (.6, 1, .8, .25)), 6), 'scorza', .8 if abs(g0) < 75 else .4, tinta=(LEGNO if q < .55 else BRINA)[rr.integers(0, 4)], m=(0, .8, 0))
def ghiacciolo(g, l, r0): # scende dal bordo del cuscino, con due o tre rigonfi
    w = float(sm(.10, .65, gonfia(g)) * (.52 + .52 * gonfia(g))); o = qui(g, 3.52 + .33 * w * .62, 2.60 - .17 * (1 - w) - .10 * w); t = np.linspace(0, 1, 7); N.pezza(tubo(np.stack([o + SU * .05 - SU * l * k + qui(g, .02 * math.sin(k * 5), 0) for k in t]), r0 * (1 - t) ** .72 * (1 + .10 * np.sin(t * 17 + g)) + .003, 6), 'ghiaccio', 1.6, UM=np.stack(np.meshgrid(np.linspace(0, .4, 7), np.linspace(.95, .55, 7)), -1), m=(0, .10, .03))
for g, l, r0 in ((-47, .34, .040), (-39, .62, .052), (-34, .30, .036), (-27, .46, .046), (-21, .26, .034), (12, .30, .036), (17, .58, .052), (22, .38, .042), (29, .24, .032), (52, .44, .046), (58, .28, .034), (-62, .50, .048), (-70, .30, .036)): ghiacciolo(g, l, r0)
# ================= I CINQUE CRISTALLI =================
def cristallo(o, su, alto, r, codice, dens, punta=.22, giro=0., lato=None):
    M = assi(o, su, lato); a = np.radians(np.arange(7) * 60. + giro); q = r * (1 + .13 * rr.uniform(-1, 1, 6)); q = np.append(q, q[0]); sp = alto * (1 - punta) * (1 + .07 * rr.uniform(-1, 1, 6)); sp = np.append(sp, sp[0]); ap = np.array([r * rr.uniform(-.35, .35), alto, r * rr.uniform(-.35, .35)]); du = rr.integers(0, 6)
    pt = lambda j, y, k: np.array([q[j] * k * math.cos(a[j]), y, q[j] * k * math.sin(a[j])])
    for i in range(6):
        F = np.stack([np.stack([pt(i, 0, .80), pt(i + 1, 0, .80)]), np.stack([pt(i, alto * .36, .95), pt(i + 1, alto * .36, .95)]), np.stack([pt(i, sp[i], 1), pt(i + 1, sp[i + 1], 1)])]); T = np.stack([F[2], np.stack([ap, ap])]); me = (a[i] + a[i + 1]) / 2; fu = M[:3, :3] @ np.array([math.cos(me), .15, math.sin(me)]); uu = np.array([(i + du) / 6 + .002, (i + 1 + du) / 6 - .002])
        for G in (F, T): v = G[..., 1] / alto; N.pezza(sposta(G, M), 'ghiaccio', dens, verso=fu, UM=np.stack([np.broadcast_to(uu, v.shape), np.clip(v, .01, .99)], -1), m=(0, .09, codice))
for k, (x, y, d, alto, r, gi) in enumerate(((-3.55, .3, 3.55, 6.3, .60, 12), (-2.05, .2, 4.05, 7.8, .80, 40), (-.45, .2, 4.35, 8.9, .95, 22), (1.20, .2, 4.10, 7.4, .76, 5), (2.65, .3, 3.60, 5.9, .58, 33))): cristallo(-DE * d + LA * x + SU * y, SU + LA * (x + .45) * .125 - DE * .17, alto, r, .55 + .1 * k, .62, giro=gi)
with N.gruppo('scheggia'): O_ = -DE * 3.72 - LA * 2.80 + SU * .9; S_ = SU - LA * .62 - DE * .12; cristallo(O_, S_, 2.5, .24, .04, 1.1, .26, 17)
M0 = np.linalg.inv(assi(O_, S_)); N.copia('scheggia', *[assi(-DE * d + LA * x + SU * y, SU + LA * i - DE * b, None, k) @ M0 for x, y, d, i, b, k in ((-1.25, 1.0, 3.72, -.34, .02, 1.05), (.40, .9, 3.80, .22, .05, 1.20), (1.95, .9, 3.66, .52, .10, 1.00), (3.25, .8, 3.10, .80, .10, .85), (-4.0, .7, 2.95, -.85, .05, .9), (-2.6, .8, 4.3, -.20, .3, 1.5), (2.0, .8, 4.4, .20, .3, 1.35))])
# ================= LA NEVE AI PIEDI, E IL LETTO =================
duna = lambda g, t: 1 + (.070 * np.sin(np.radians(g * 2 + 40)) + .045 * np.sin(np.radians(g * 5 + 10)) + .020 * np.sin(np.radians(g * 11))) * (1 - .8 * t); DUNA = [(6.7, -1.1), (6.15, -.25), (5.5, .10), (4.9, .42), (4.4, .78), (4.0, 1.06), (3.66, 1.20), (3.30, 1.16)]
K_ = sm(0, 1, np.linspace(0, 1, len(DUNA)))[:, None]; blu = lambda n: np.broadcast_to((np.array([.50, .70, 1.])[None] * (1 - K_) + K_)[:, None], (len(DUNA), n + 1, 3)) # al largo ha il colore della neve di notte, vicino al nido e' piu' chiara
N.pezza(tondo(DUNA, 22, duna, -60, 60), 'neve', .85, verso=(0, 1, 0), tinta=blu(22), m=(0, .70, 0)); N.pezza(tondo(DUNA, 34, duna, 60, 300), 'neve', .22, verso=(0, 1, 0), tinta=blu(34), m=(0, .70, 0))
def ilt(r): fondo('#b3a494'); piumino(r, 1500, ['#d9cdbf', '#cdbfb0', '#e2d8cc', '#c4b6a6', '#d3c6b6'], ('petto', 'nuca'), (.42, .78), (.0, .11), giro=.28); piumino(r, 90, ['#f4f1ec', '#e3e6ea'], ('petto', 'nuca'), (.34, .60), (.10, .17), giro=.5) # un piumino caldo, steso in tondo: i pulcini bianchi si vedono bene
N.letto(ilt, .55, 1.)
def lampade(sc): # la luce dei cristalli sulla neve e sui rami
    for x, y, d, e in ((-2.6, 3.6, 2.9, 60), (-.5, 3.4, 3.1, 70), (1.7, 3.4, 2.9, 60), (-.5, 6.0, 3.0, 50)): l = bpy.data.lights.new('l', 'POINT'); l.energy = e; l.shadow_soft_size = .6; o = bpy.data.objects.new('l', l); o.location = B3(-DE * d + LA * x + SU * y); sc.collection.objects.link(o)
N.impacca(); N.cuoci(lampade=lampade, caldo=(1.06, 1., .92)); N.esporta((84, 86))
