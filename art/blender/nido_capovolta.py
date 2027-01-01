"""Il nido di Capovolta: una vasca di granito chiaro a baccelli, come le fontane della citta', con un filo di onde d'oro sotto l'orlo (una dritta e una capovolta); dentro, un nido vero di
rametti con qualche foglia d'edera. Sei faretti nascosti nel piede la illuminano dal basso, come i monumenti di sera; a ogni pulcino che nasce sono un poco piu' forti. Lo specchio d'oro dietro
la mamma, con dentro la citta' a testa in giu', lo fa il gioco con le forme della pista (game/nido_capovolta.js). Un ottavo di giro, ripetuto otto volte. Il forno e le mani: nidi_forno.py."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nidi_forno.py'), encoding='utf-8').read())
SU, OTTO = np.array([0, 1., 0]), 45.; ORO = '#c8a468'
def granito(n=512): # chiaro, con la grana del granito: cristalli bianchi, grigi e qualche puntino di mica
    rr = np.random.default_rng(3); f = fbm(rr, n, n, 5, 5, 5); g = rumore(rr, n, n, 90, 90); k = rumore(rr, n, n, 130, 130); c = mesc(esa('#c9c0b3'), esa('#e9e1d3'), np.clip(.55 + .30 * f + .22 * g, 0, 1)); m = sm(.62, .86, k); c = mesc(c, esa('#8d857d'), .55 * m); return np.clip(c, 0, 1), np.clip(.6 + .15 * f + .10 * g - .25 * m, 0, 1)
mate('granito', granito(), (1.1, 1.1), ril=.006, grana=(3, .03, .0), macchie=(.8, .07)); mate('oro', None, tinta=ORO, grana=(7, .03, .0008), macchie=(1.6, .05)); rametti_()
N = Nido('capovolta', 9); rr = N.rr
# ================= LA VASCA =================
def giro_(L, n, onda=None): return tondo(L, n, onda, 180 - OTTO / 2, 180 + OTTO / 2) # (the slice that is baked lies behind, where there is no ivy: its shadow would be repeated all round)
with N.gruppo('spicchio'):
    N.pezza(giro_([(2.98, -.05), (2.98, .20), (2.90, .27), (2.78, .30)], 6), 'granito', 1.0, da=(0, .1, 0), m=(0, .72, 0)) # il gradino
    N.pezza(giro_([(2.78, .30), (2.80, .36), (2.76, .43), (2.66, .46)], 8), 'oro', 1.0, da=(0, .36, 0), m=(1, .34, 0))
    N.pezza(giro_([(2.66, .46), (2.46, .52), (2.38, .62), (2.44, .72), (2.56, .76)], 6), 'granito', .9, da=(0, .6, 0), m=(0, .72, 0)) # la gola
    L_ = curva(np.c_[[(2.56, .76), (3.02, .92), (3.42, 1.24), (3.66, 1.64), (3.74, 1.98), (3.70, 2.10)], np.zeros(6)], 11)[:, :2]; PL = 3 # tre baccelli per spicchio
    def bacc(g, t): a = np.abs(np.sin(np.radians((g + OTTO / 2) * 180 / (OTTO / PL)))) ; return 1 + (.072 * (a ** .55) - .050) * min(1., 3.2 * t) * min(1., 5.0 * (1 - t))
    N.pezza(giro_(L_, 30, bacc), 'granito', 1.9, da=(0, 1.9, 0), m=(0, .66, 0))
    N.pezza(giro_([(3.735, 2.085), (3.68, 2.12), (3.62, 2.135), (3.60, 2.17), (3.60, 2.42), (3.63, 2.46)], 8), 'granito', 1.5, da=(0, 2.2, 0), m=(0, .70, 0)) # la fascia
    N.pezza(giro_([(3.63, 2.46), (3.74, 2.49), (3.81, 2.55), (3.80, 2.62), (3.71, 2.68), (3.56, 2.70), (3.43, 2.66), (3.35, 2.54), (3.33, 2.36)], 9), 'granito', 1.5, verso=SU + DE * .3, m=(0, .64, 0)) # l'orlo, tondo
    for i in range(3): # le onde d'oro: una dritta e una capovolta (sei nello spicchio)
        for s in (0, 1):
            g0 = 180 - OTTO / 2 + (i * 2 + s + .5) * OTTO / 6; t = np.linspace(0, 1, 15); a = t * 3.9 * math.pi / 2 - .4; r = .100 * (1 - .80 * t) + .008; x, y = -.040 + r * np.cos(a) * 1.05, r * np.sin(a) + .012; x = np.concatenate([[.245, .175, .105], x]); y = np.concatenate([[-.088, -.090, -.072], y]); sg = -1 if s else 1; P = np.stack([qui(g0 + sg * math.degrees(u / 3.62), 3.635, 2.295 + sg * v) for u, v in zip(x, y)]); N.pezza(tubo(P, np.concatenate([[.010, .020, .026], .028 * (1 - .35 * t)]), 5), 'oro', .85, tinta='#ffffff', m=(1, .28, 0), cu=True)
N.copia('spicchio', *[giraY(OTTO * k) for k in range(1, 8)])
# ================= I RAMETTI E L'EDERA =================
RAMO, CHIARI = ['#7d6a55', '#95806a', '#6a5948', '#a8947c', '#5d4f42'], ['#c9b58c', '#b7a079', '#d8c8a4']
fili_veri(N, rr, 13, [('scorza', RAMO, (.030, .058), 0, 5), ('vena', CHIARI, (.020, .036), .9, 2), ('scorza', RAMO, (.016, .026), 0, 3)], r=(3.18, 3.50), y=(2.56, 2.80), lung=(1.3, 3.0), punta=.24, dens=.75)
def foglia(o, su, giu, k): # una foglia d'edera, appena piegata: cinque punte
    y = vN(np.asarray(su, float)); z = vN(np.asarray(giu, float) - y * (np.asarray(giu, float) @ y)); x = np.cross(y, z); w = np.array([.02, .34, .50, .44, .68, .40, .34, .20, .0]); l = np.array([.0, -.10, .10, .22, .44, .52, .68, .86, 1.06]); c = np.array([0, .14, .08, .04, .12, .0, .0, .0, .0]); return np.stack([[np.asarray(o) + k * (x * (e * w[j]) + y * (l[j] + c[j] * (1 - abs(e)) * (1 if j != 4 else -1)) + z * (.12 * math.sin(l[j] * 3) - .10 * abs(e) ** 1.5)) for e in (-1, -.5, 0, .5, 1)] for j in range(9)])
with N.gruppo('edera'):
    L = curva([qui(-22, 3.36, 2.74), qui(-15, 3.58, 2.82), qui(-9, 3.84, 2.68), qui(-5, 3.90, 2.36), qui(-4, 3.90, 2.04), qui(0, 3.90, 1.76), qui(1, 3.84, 1.46)], 26); N.pezza(tubo(L, .016 * np.linspace(1.3, .5, 26), 4), 'scorza', .7, tinta='#6b5a44', m=(0, .9, 0), cu=True)
    for i in range(2, 26):
        for s in ((-1, 1) if i % 3 else (1,)): p = L[i]; t = vN(L[min(25, i + 1)] - L[i - 1]); f = vN(p * (1, 0, 1)); l = np.cross(f, t); N.pezza(foglia(p + f * rr.uniform(.01, .05) + l * s * .03, vN(l * s * rr.uniform(.5, 1.1) + t * rr.uniform(.4, .9) + f * .18), f + SU * .25 + l * rr.normal(0, .18), rr.uniform(.11, .19) * (1 - .012 * i)), 'vena', .9, tinta=rr.choice(['#5f7d4c', '#6f8c52', '#4e6b44', '#86a05f']), verso=f + SU * .4, m=(0, .62, 0))
N.copia('edera', *[giraY(a, d) for a, d in ((66, .01), (196, .0), (292, .015))])
PAGLIA = ['#d9c79a', '#c6b184', '#e7d8b2', '#b4a078', '#cfc0a0']
def ilt(r): fondo('#9d8a68'); paglia(r, 1050, PAGLIA, alto=(.01, .10), grosso=(.010, .020), storto=.20); paglia(r, 240, RAMO[1:4] + CHIARI, (.7, 2.0), (.014, .030), (.04, .12), storto=.24); piumino(r, 130, ['#f1ece0', '#e6e0d4', '#f3e6b4', '#b9b3ae'], ('petto', 'nuca'), (.34, .60), (.08, .16))
N.letto(ilt, 1., .95)
def lampade(sc): # i faretti nel piede: la luce sale lungo i baccelli
    for k in range(48): l = bpy.data.lights.new('l', 'POINT'); l.energy = 5.; l.shadow_soft_size = .10; o = bpy.data.objects.new('l', l); o.location = B3(qui(15 * k, 3.74, .30 + 30 * (k // 24))); sc.collection.objects.link(o)
# nel forno la vasca sta da sola: i rametti e l'edera si cuociono trenta metri piu' su, altrimenti la loro ombra si ripeterebbe su ogni spicchio
ALTI = [z for z in N.z if z['gr'] != 'spicchio']
for z in ALTI: z['P'] = z['P'] + SU * 30
N.impacca(); N.cuoci(lampade=lampade, caldo=(.96, 1., 1.04))
for z in ALTI: z['P'] = z['P'] - SU * 30
N.esporta((86, 88))
