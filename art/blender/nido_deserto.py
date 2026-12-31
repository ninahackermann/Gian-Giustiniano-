"""Il nido del Deserto: una grande ciotola di terracotta traforata a stelle, come le lanterne del deserto. Dentro la parete c'e' una luce calda: esce dalle stelle e le disegna
lunghe sulla sabbia intorno; a ogni pulcino che nasce e' piu' forte (game/nidi_cotti.js). Un ottavo di giro, ripetuto otto volte. Il forno e le mani: nidi_forno.py."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nidi_forno.py'), encoding='utf-8').read())
SU, OTTO = np.array([0, 1., 0]), 45.
PROFILO = [(2.35, -.05), (2.92, .16), (3.34, .52), (3.64, .98), (3.80, 1.46), (3.79, 1.90), (3.68, 2.24), (3.60, 2.44)]; L_ = curva(np.c_[PROFILO, np.zeros(len(PROFILO))], 23)[:, :2]; V_L = np.concatenate([[0], np.linalg.norm(np.diff(L_, axis=0), axis=1).cumsum()]); ALTO = V_L[-1]; LARGO = 3.76 * math.radians(OTTO) # la parete stesa: larga LARGO, alta ALTO (metri)
# ================= LE STELLE: (x, y in metri dal basso, raggio, punte, quanto sono scavate, girata) =================
STELLE = [(0, 2.27, .37, 8, .50, 22.5), (-LARGO / 2, 2.27, .37, 8, .50, 22.5), (LARGO / 2, 2.27, .37, 8, .50, 22.5), (-LARGO / 4, 2.66, .15, 4, .40, 0), (LARGO / 4, 2.66, .15, 4, .40, 0), (-LARGO / 4, 1.93, .21, 6, .50, 0), (LARGO / 4, 1.93, .21, 6, .50, 0), (0, 1.58, .15, 4, .40, 0), (-LARGO / 2, 1.58, .15, 4, .40, 0), (LARGO / 2, 1.58, .15, 4, .40, 0)]
def stella(X, Y, x, y, r, n, k, g): # distanza dal bordo, positiva dentro
    dx, dy = X - x, Y - y; a = np.arctan2(dx, dy) - math.radians(g); s = math.pi / n; a = np.abs((a + s) % (2 * s) - s); R = np.hypot(dx, dy); px, py = R * np.cos(a), R * np.sin(a); ix, iy = r * k * math.cos(s), r * k * math.sin(s); ex, ey = ix - r, iy; l = math.hypot(ex, ey); return -(ex * py - ey * (px - r)) / l * -1.
def buchi(X, Y): # distanza dal bordo del buco piu' vicino, positiva dentro
    d = np.full(X.shape, -9.)
    for q in STELLE: d = np.maximum(d, stella(X, Y, *q))
    for i in range(-1, 14): d = np.maximum(d, .042 - np.hypot(X - (-LARGO / 2 + (i + .5) * LARGO / 12), Y - 2.98)) # una fila di forellini tondi sotto l'orlo
    return d
def griglia_px(w, h): return np.meshgrid((np.arange(w) + .5) / w * LARGO - LARGO / 2, (np.arange(h) + .5) / h * ALTO)
def creta(w=1024, h=1024): # terracotta tornita: righe del tornio, qualche macchia, due fili di ingobbio chiaro; dove c'e' il buco si vede lo spessore e poi la luce
    rr = np.random.default_rng(4); X, Y = griglia_px(w, h); q, g, t = rumore(rr, w, h, 6, 5), rumore(rr, w, h, 60, 60), rumore(rr, w, h, 3, 90); q = .5 * (q + q[:, ::-1]); g = np.where(np.abs(X) > LARGO * .42, .5 * (g + g[:, ::-1]), g); c = mesc(esa('#92705f'), esa('#b8947f'), np.clip(.5 + .45 * q + .16 * g + .22 * t, 0, 1)); c = mesc(c, esa('#6e4d41'), .45 * sm(1.7, .5, Y)); f = sm(.030, .018, np.abs(Y - 2.85 + .006 * g)) + sm(.022, .012, np.abs(Y - 1.33 + .006 * g)); c = mesc(c, esa('#e9dfd0'), .85 * np.clip(f, 0, 1) * (.86 + .14 * g)); d = buchi(X, Y); c = mesc(c, esa('#cba58c'), .50 * sm(-.040, -.004, d) * (d < 0)); c = mesc(c, esa('#63392a'), sm(-.004, .005, d)); giu_ = buchi(X, Y - .016); c = mesc(c, esa('#ffdca6'), sm(.004, .013, np.minimum(d, giu_))); return np.clip(c, 0, 1), np.clip(.62 + .07 * t + .03 * g - .5 * sm(-.012, .012, d), 0, 1)
def sabbia(n=512): rr = np.random.default_rng(8); f = fbm(rr, n, n, 6, 6, 5); Y = np.arange(n)[:, None] / n; on = .5 + .5 * np.sin((Y * 9 + .35 * rumore(rr, n, n, 5, 3)) * math.tau); g = rr.random((n, n)); c = mesc(esa('#a85442'), esa('#cb7c5f'), np.clip(.45 + .5 * f + .20 * (on - .5) + .22 * (g - .5), 0, 1)); return np.clip(c * (1 - .22 * (g > .985))[..., None], 0, 1), np.clip(.5 + .28 * f + .18 * on + .10 * (g - .5), 0, 1)
mate('creta', creta(), (LARGO, ALTO), ril=.055, grana=(26, .03, .0015), macchie=(.7, .04)); 
def corda(w=768, h=256): # l'orlo: una corda premuta nella creta fresca, giro giro
    rr = np.random.default_rng(6); X, Y = np.meshgrid((np.arange(w) + .5) / w, (np.arange(h) + .5) / h); k = (X * 24 - 1.5 * (Y - .40) / .22) % 1; b = sm(.13, .19, Y) * sm(.62, .56, Y); s = sm(.0, .20, np.minimum(k, 1 - k)); q = rumore(rr, w, h, 24, 6); q = .5 * (q + q[:, ::-1]); c = mesc(esa('#92705f'), esa('#bd9a85'), np.clip(.55 + .35 * q, 0, 1)); return np.clip(c * (1 - .42 * b * (1 - s))[..., None], 0, 1), np.clip(.80 - .55 * b * (1 - s) - .10 * b + .05 * q, 0, 1)
mate('argilla', corda(), (LARGO, 1), ril=.030, grana=(26, .03, .0015), macchie=(1.1, .05)); mate('sabbia', sabbia(), (1.6, 1.6), ril=.030, grana=(3, .05, 0)); rametti_()
N = Nido('deserto'); rr = N.rr
# ================= LA CIOTOLA =================
with N.gruppo('spicchio'):
    g_ = np.linspace(-OTTO / 2, OTTO / 2, 11); P = tondo(L_, 10, None, -OTTO / 2, OTTO / 2); k0 = 5; IW = N.pezza(P[k0:], 'creta', 2.1, da=(0, 1.4, 0), UM=np.stack(np.meshgrid((g_ / OTTO + .5) * LARGO, V_L[k0:]), -1), m=(0, .80, 0))
    N.pezza(tondo([(3.60, 2.44), (3.70, 2.50), (3.73, 2.58), (3.67, 2.66), (3.54, 2.68), (3.42, 2.63), (3.35, 2.50), (3.33, 2.34)], 10, None, -OTTO / 2, OTTO / 2), 'argilla', 1.9, verso=SU + DE * .2, UM=np.stack(np.meshgrid(np.linspace(0, LARGO, 11), np.linspace(0, 1, 8)), -1), m=(0, .74, 0)) # l'orlo, tondo
    IS = N.pezza(tondo([(6.9, -1.0), (6.45, -.12), (5.9, .08), (5.3, .20), (4.7, .30), (4.2, .39), (3.75, .49), (3.35, .56), (2.9, .57)], 8, None, -OTTO / 2, OTTO / 2), 'sabbia', 1.15, verso=SU, m=(0, .92, 0))
N.copia('spicchio', *[giraY(OTTO * k) for k in range(1, 8)])
PAGLIA = ['#ddc492', '#cdb07a', '#ead6aa', '#b89a68', '#e2cd9c']
fili_veri(N, rr, 15, [('vena', PAGLIA, (.022, .040), 1, 4), ('scorza', PAGLIA[1:4], (.012, .020), 0, 2)], r=(3.16, 3.36), y=(2.44, 2.62), lung=(1.2, 2.8), punta=.10)
def ilt(r): fondo('#a98f63'); paglia(r, 1100, PAGLIA, alto=(.01, .10), grosso=(.010, .020), storto=.16); paglia(r, 220, PAGLIA, (.9, 2.4), (.020, .034), (.05, .12), storto=.12); piumino(r, 70, ['#efe6cf', '#f1e2a0', '#8a745c'], ('petto', 'nuca'), (.36, .60), (.10, .16))
N.letto(ilt, 1., .95)
def lampade(sc): # il chiarore che la luce delle stelle lascia intorno: poca, dal basso
    for k in range(8): l = bpy.data.lights.new('l', 'POINT'); l.energy = 2.2; l.shadow_soft_size = .35; o = bpy.data.objects.new('l', l); o.location = B3(qui(45 * k, 4.5, 1.05)); sc.collection.objects.link(o)
N.impacca(); N.cuoci(lampade=lampade, caldo=(.94, 1., 1.06))
# ================= LA LUCE: nei buchi piena, sulla sabbia le stesse stelle, allungate dal basso della parete verso fuori =================
def scrivi(i, f): # f(U, V) da 0 a 1 sulla pezza i, sommata al foglio delle luci
    x, y, w, h, g = N.posti[i]; a, b = np.meshgrid((np.arange(w) + .5) / w, (np.arange(h) + .5) / h); u, v = (b, a) if g else (a, b); q = N.LAM[y:y + h, 1024 + x:1024 + x + w]; N.LAM[y:y + h, 1024 + x:1024 + x + w] = np.clip(np.maximum(q, f(u, v)), 0, 1); return u, v
v0 = V_L[5]; 
def luceP(u, v): X, Y = (u - .5) * LARGO, v0 + v * (ALTO - v0); d = buchi(X, Y); return np.maximum(sm(.000, .014, np.minimum(d, buchi(X, Y - .016))), .42 * np.exp(np.minimum(d, 0) / .055)) # nel buco piena, intorno il chiarore sulla creta
u, v = scrivi(IW, luceP)
def luceS(u, v): # u: di lato, v: dal largo (0) al piede (1); una stella a terra ogni 22,5 gradi, che si allunga
    d = np.full(u.shape, -9.); X = (u - .5) * OTTO
    for g, vv, r, n, k, gi, al_ in ((0, .60, 4.0, 8, .50, 22.5, .029), (-OTTO / 2, .60, 4.0, 8, .50, 22.5, .029), (OTTO / 2, .60, 4.0, 8, .50, 22.5, .029), (-OTTO / 4, .72, 2.4, 6, .50, 0, .029), (OTTO / 4, .72, 2.4, 6, .50, 0, .029), (-OTTO / 4, .50, 2.6, 4, .40, 0, .031), (OTTO / 4, .50, 2.6, 4, .40, 0, .031)): d = np.maximum(d, stella(X, (v - vv) / al_, 0 if g == 0 else g, 0, r, n, k, gi) / r)
    return sm(-.07, .16, d) * sm(.33, .46, v) * sm(.90, .78, v)
scrivi(IS, luceS); x, y, w, h, g = N.posti[IW]; q = N.LAM[y:y + h, 1024 + x:1024 + x + w]; print('RISULTATO luce', q.mean().round(3), N.posti[IW], N.posti[IS])
N.esporta((85, 88))
