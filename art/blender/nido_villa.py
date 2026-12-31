"""Il nido della villa: il gioiello scomparso del Conte. Un grande uovo prezioso coricato sul cuscino di velluto: smalto a piume verde petrolio con i bordi d'oro, una cintura
d'avorio con cinque medaglioni, perle lungo l'orlo; dentro, raso imbottito e un letto di piumino e paglia d'oro. Le due ante si aprono dall'alto, scorrono giu' e spariscono nel
guscio di sotto (game/nido_villa.js); a ogni pulcino che nasce si apre un medaglione, e dentro c'e' il cammeo di un invitato alla cena. Il forno e le mani: nidi_forno.py.
Oltre a 'solido' il file delle forme ha 'anta' (quella davanti, negli assi dell'uovo: x lungo l'uovo, y in su, z verso chi guarda; quella dietro e' la stessa allo specchio) e
'sportello' (uno solo, con il cardine nell'origine). Nel blu di nido_villa_n.webp c'e' dove lo smalto e' d'oro."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nidi_forno.py'), encoding='utf-8').read())
from scipy.ndimage import map_coordinates
SU = np.array([0, 1., 0]); ORO, AVORIO = '#bda37a', '#efe6d1'; PASSO_P = 11.25 # gradi di giro per ogni piuma di smalto: otto ogni quarto
# ================= LA FORMA: un uovo coricato, la punta tonda a sinistra di chi guarda =================
YA, RG, GU, LG, LS, ORLO = 2.80, 3.72, 3.85, 4.62, 4.72, 4.5 # altezza dell'asse; raggio delle ante e del guscio di sotto; mezza lunghezza; l'orlo sta tanti gradi sotto l'asse
er = lambda x: np.sqrt(np.clip(1 - x * x, 0, 1)) * (1 - .15 * x); ER = er(np.linspace(-1, 1, 4001)).max()
def uovo(x, g, R=RG, L=LG): x, g = np.broadcast_arrays(np.asarray(x, float), np.radians(np.asarray(g, float))); r = R * er(x) / ER; return (L * x)[..., None] * LA + (r * np.cos(g))[..., None] * DE + (YA + r * np.sin(g))[..., None] * SU # g: 0 davanti, 90 in cima, 180 dietro
_x = -np.cos(np.linspace(.12, math.pi - .12, 6001)); _s = np.hypot(np.diff(_x) * LG, np.diff(er(_x)) * RG / ER) / ((er(_x)[1:] + er(_x)[:-1]) / 2 * RG / ER); _v = np.concatenate([[0], _s.cumsum()]); _v -= np.interp(0, _x, _v)
lungo = lambda x: np.interp(x, _x, _v) # quanto si e' avanti lungo l'uovo, in raggi di quel punto: con questa misura le piume rimpiccioliscono verso le punte senza storcersi
FI = np.linspace(.20, math.pi - .28, 35); XS = -np.cos(FI)
FR = np.eye(4); FR[:3, 0], FR[:3, 1], FR[:3, 2], FR[:3, 3] = LA, SU, DE, (0, YA, 0); FI_ = np.linalg.inv(FR)
def giraA(g, k=(1, 1, 1)): a = math.radians(-g); R = np.eye(4); R[1, 1] = R[2, 2] = math.cos(a); R[1, 2], R[2, 1] = -math.sin(a), math.sin(a); return FR @ R @ np.diag([*k, 1.]) @ FI_ # gira intorno all'asse dell'uovo
def va(*o): M = np.eye(4); M[:3, 3] = o; return M
ALTO = np.array([0, 60., 0]) # le cose che poi si muovono si cuociono lontano, all'aria aperta: chiuse farebbero buio
# ================= LO SMALTO: piume sovrapposte, ognuna con il suo filo d'oro =================
def piume(X, Y, a=.5): # which feather of enamel covers each point (the higher row lies on the lower one): its centre, and how far from its edge and from the edges above
    cx, cy = np.full(X.shape, np.nan), np.full(X.shape, np.nan); su = np.full(X.shape, 9.)
    for j in range(int(math.floor((Y.min() - a) / a)) - 1, int(math.ceil((Y.max() + a) / a)) + 2):
        y = j * a; x = np.round(X - (j % 2) * a) + (j % 2) * a; d = np.hypot(X - x, Y - y); m = d <= a; cx[m], cy[m] = x[m], y; f = ~m; su[m] = 9.; su[f] = np.minimum(su[f], d[f] - a)
    return cx, cy, su # su: distance from the nearest edge of the feathers that came after (= above)
def smalto(n=1024): # 4 feathers across, 8 rows (each half a feather high): colour, relief, where it is gold
    g = (np.arange(n) + .5) / n * 4; X, Y = np.meshgrid(g, g); cx, cy, su = piume(X, Y); x, y = X - cx, Y - cy; d = np.hypot(x, y); bx, by = x, .5 - y; r, w = np.hypot(bx, by), np.arctan2(bx, by) # r, w: from the point where the feather is born
    px = 4 / n; bordo = np.abs(d - .474); q = np.abs(d - .405); L = lambda k, s: sm(s + px, s - px, k)
    oro = L(bordo, .021); filo = L(q, .0055) * sm(.02, .06, su); stelo = L(np.abs(x), .011 * np.clip((by - .02) / .55, .35, 1)) * (by < .70) * (by > .02); goccia = L(np.hypot(x, y + .205), .036); o = np.clip(np.maximum.reduce([oro, .85 * filo, stelo, goccia]), 0, 1)
    rng = np.random.default_rng(12); T = rng.uniform(-1, 1, (4, 8)); t = T[np.floor(cx + .01).astype(int) % 4, np.round(cy * 2).astype(int) % 8]
    raggi = .5 + .5 * np.cos(w * 34); onde = .5 + .5 * np.cos((r - .02 * np.cos(w * 34)) * 74); luce = .60 * raggi + .40 * onde
    prof = sm(.10, .98, r + .16 * np.cos(w * 2) - .16); c = mesc(esa('#123f47'), esa('#2f7f80'), prof); c = mesc(c, esa('#7fc0b4'), .42 * prof * luce * sm(.0, .5, r)); c = c * (1 + .055 * t)[..., None]
    ombra = 1 - .55 * np.exp(-np.maximum(su, 0) / .045); c = c * ombra[..., None]
    co = mesc(esa('#94784c'), esa('#d4bd92'), sm(.0, 1., .5 + .5 * np.cos(np.clip((d - .474) / .021, -1, 1) * 2.2) * (oro > .3) + .25 * goccia)); co = co * (.93 + .07 * ombra)[..., None]; c = mesc(c, co, o)
    h = .30 + .16 * (1 - (d / .5) ** 2) + .035 * luce * (1 - o); h = np.maximum(h, .30 + .42 * np.sqrt(np.clip(1 - (bordo / .024) ** 2, 0, 1)) * (bordo < .024)); h = np.maximum(h, (h * 0 + .52) * (stelo > .5)); h = np.maximum(h, .34 + .34 * np.sqrt(np.clip(1 - (np.hypot(x, y + .205) / .038) ** 2, 0, 1)) * (np.hypot(x, y + .205) < .038)); h = h - .10 * np.exp(-np.maximum(su, 0) / .03)
    return np.clip(c, 0, 1), np.clip(h, 0, 1), o
# ================= I CAMMEI: il profilo degli invitati, avorio su pietra colorata =================
OVALE = .42 / .55 # largo / alto
def pol(X, Y, P): # distanza da un poligono: negativa dentro
    P = np.asarray(P, float); d = np.full(X.shape, 1e9); s = np.ones(X.shape)
    for i in range(len(P)):
        a, b = P[i], P[i - 1]; ex, ey, wx, wy = b[0] - a[0], b[1] - a[1], X - a[0], Y - a[1]; t = np.clip((wx * ex + wy * ey) / (ex * ex + ey * ey), 0, 1); d = np.minimum(d, (wx - ex * t) ** 2 + (wy - ey * t) ** 2); c1, c2, c3 = Y >= a[1], Y < b[1], ex * wy > ey * wx; s = np.where((c1 & c2 & c3) | (~c1 & ~c2 & ~c3), -s, s)
    return s * np.sqrt(d)
def ell(X, Y, cx, cy, rx, ry, g=0.): a = math.radians(g); x, y = X - cx, Y - cy; u, v = x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a); k = np.hypot(u / rx, v / ry); return (k - 1) * np.hypot(u, v) / np.maximum(k, 1e-6)
def cap(X, Y, a, b, r0, r1=None): r1 = r0 if r1 is None else r1; ex, ey = b[0] - a[0], b[1] - a[1]; t = np.clip(((X - a[0]) * ex + (Y - a[1]) * ey) / (ex * ex + ey * ey), 0, 1); return np.hypot(X - a[0] - ex * t, Y - a[1] - ey * t) - (r0 + (r1 - r0) * t)
def filo2(X, Y, P, r0, r1): # una linea curva che si assottiglia
    P = np.asarray(P, float); q = np.linspace(0, len(P) - 1, 26); C = np.stack([np.interp(q, range(len(P)), P[:, i]) for i in (0, 1)], 1)
    for _ in range(6): C[1:-1] = .25 * C[:-2] + .5 * C[1:-1] + .25 * C[2:]
    d = np.full(X.shape, 9.)
    for i in range(25): d = np.minimum(d, cap(X, Y, C[i], C[i + 1], r0 + (r1 - r0) * i / 25, r0 + (r1 - r0) * (i + 1) / 25))
    return d
def lisc(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def cammeo(chi, pietra, n=440): # colore e rilievo, dal basso in alto; il profilo guarda a destra
    w = round(n * OVALE); X, Y = np.meshgrid(((np.arange(w) + .5) / w * 2 - 1) * OVALE, (np.arange(n) + .5) / n * 2 - 1); H = np.zeros(X.shape); px = 2 / n
    def metti(d, base, alto, tondo_): # una parte sopra le altre: d negativo dentro
        nonlocal H; k = np.clip(-d / tondo_, 0, 1); h = base + alto * np.sqrt(np.clip(1 - (1 - k) ** 2, 0, 1)); H = np.where(d < 0, np.maximum(H * (d > -px) + h * (d <= -px), h), H)
    def incidi(d, quanto, r=.008): nonlocal H; H = H - quanto * sm(r + px, r - px, np.abs(d)) * (H > .05)
    # il ciuffo, dietro la testa
    ciuffo = dict(cuoco=0, capitano=.35, detective=0, mago=0, dama=1.)[chi]
    if ciuffo:
        for i, (a, l) in enumerate(((150, .52), (138, .60), (126, .64), (114, .60), (103, .50))): u = math.radians(a); o = (.10 - .03 * i, .40 - .02 * i); e = (o[0] + l * math.cos(u), o[1] + l * math.sin(u)); m = (o[0] + .55 * l * math.cos(u + .30), o[1] + .55 * l * math.sin(u + .30)); (metti(filo2(X, Y, [o, m, e], .055, .010), .22 + .05 * i, .16, .05), incidi(filo2(X, Y, [o, m, e], .0, .0), .06, .006)) if ciuffo == 1 else (metti(filo2(X, Y, [(-.22, .30), (-.40, .34 + .05 * i), (-.54 - .02 * i, .40 + .07 * i)], .045, .008), .22 + .04 * i, .14, .04) if i < 3 else None)
    # collo e petto, poi la testa e il becco
    corpo = lisc(ell(X, Y, -.10, -1.02, .58, .66), ell(X, Y, -.045, -.30, .30, .52, 6), .22); testa = ell(X, Y, .02, .13, .335, .315, -8); becco = lisc(ell(X, Y, .318, .085, .105, .150, 20), cap(X, Y, (.385, .02), (.345, -.115), .056, .012), .06)
    metti(corpo, .30, .42, .34); rr = np.random.default_rng(3)
    for j in range(9): # le piume del petto, incise
        for i in range(-5, 6): x0, y0 = .125 * (i + .5 * (j % 2)) - .08, -1.02 + .115 * j; d = np.abs(np.hypot(X - x0, (Y - y0) * 1.15) - .070); H = H - .05 * sm(.010, .002, d) * (Y < y0) * (corpo < -.03) * (testa > .02) * (H > .1)
    metti(becco, .46, .22, .07); metti(testa, .42, .50, .26); incidi(np.where(X > .285, testa, 9.), .06, .007); guancia = ell(X, Y, -.055, .025, .098, .098); H = H + .05 * sm(.004, -.03, guancia); incidi(guancia, .07, .007)
    occhio = np.hypot(X - .155, Y - .195); H = np.where(occhio < .050, .78 + .12 * np.sqrt(np.clip(1 - (occhio / .050) ** 2, 0, 1)), H); incidi(occhio - .050, .22, .011); H = H - .26 * sm(.022, .010, np.hypot(X - .162, Y - .195)); incidi(filo2(X, Y, [(.085, .235), (.150, .272), (.215, .240)], .0, .0), .08, .007); incidi(cap(X, Y, (.350, .125), (.362, .140), .0), .20, .011)
    if chi == 'detective':
        cupola = pol(X, Y, [(-.34, .30), (-.36, .50), (-.24, .68), (0, .75), (.22, .69), (.33, .53), (.34, .36), (.10, .33)]) - .03; metti(cupola, .66, .26, .22)
        metti(cap(X, Y, (.26, .355), (.545, .245), .050, .022), .84, .12, .04); metti(cap(X, Y, (-.30, .33), (-.52, .20), .050, .022), .74, .12, .04)
        for k in range(-4, 5): incidi(np.where(cupola < -.02, X - .09 * k * (1.25 - Y) - .0, 9.), .045, .005); incidi(np.where(cupola < -.02, Y - .36 - .085 * (k + 4) + .10 * X * X, 9.), .045, .005)
        for s in (-1, 1): metti(ell(X, Y, .115 * s - .01, .815, .115, .062, 24 * s), .80, .14, .05)
        metti(ell(X, Y, -.01, .80, .040, .042), .90, .10, .03); metti(filo2(X, Y, [(.345, -.05), (.44, -.12), (.50, -.25)], .024, .024), .70, .14, .02); metti(ell(X, Y, .555, -.245, .072, .105, -8), .72, .22, .06); incidi(cap(X, Y, (.49, -.165), (.62, -.155), .0), .10, .008)
        metti(pol(X, Y, [(-.62, -.86), (-.40, -.42), (-.16, -.30), (-.02, -.46), (-.12, -1.1), (-.62, -1.1)]) - .02, .60, .22, .12)
    if chi == 'mago': # il cilindro, il monocolo con la catenella, il papillon
        tub = pol(X, Y, [(-.245, .36), (-.285, .90), (.255, .90), (.225, .36)]) - .02; metti(tub, .62, .30, .22); metti(ell(X, Y, -.005, .365, .46, .062, -3), .84, .14, .04); incidi(np.where(tub < 0, Y - .515, 9.), .10, .010); incidi(np.where(tub < 0, Y - .435, 9.), .06, .006)
        metti(np.abs(np.hypot(X - .155, Y - .195) - .108) - .016, .90, .12, .014); metti(filo2(X, Y, [(.08, .10), (.02, -.10), (.06, -.30), (.02, -.50)], .010, .010), .84, .08, .01)
        for s in (-1, 1): metti(pol(X, Y, [(.20, -.47), (.20 + .20 * s, -.37), (.20 + .20 * s, -.59)]) - .02, .80, .16, .06)
        metti(ell(X, Y, .20, -.48, .045, .05), .92, .08, .03); metti(pol(X, Y, [(-.62, -.95), (-.40, -.50), (-.18, -.38), (.10, -.62), (.16, -1.1), (-.62, -1.1)]) - .02, .56, .22, .14)
    if chi == 'cuoco':
        for x0, y0, r in ((-.22, .74, .185), (.20, .76, .180), (-.01, .83, .20), (-.12, .62, .16), (.12, .62, .16)): metti(np.hypot(X - x0, Y - y0) - r, .56, .34, .17)
        fas = pol(X, Y, [(-.275, .33), (-.285, .56), (.275, .56), (.265, .36), (0, .325)]) - .015; metti(fas, .80, .14, .06)
        for k in range(-5, 6): incidi(np.where((Y > .575) & (H > .5), X - .055 * k * (1 + .7 * (Y - .56)), 9.), .06, .006)
        for s in (0, 1): metti(cap(X, Y, (.12, -.46), (.20 - .18 * s, -.68 - .04 * s), .035, .062), .80, .16, .05)
        metti(filo2(X, Y, [(-.40, -.36), (-.14, -.44), (.13, -.45)], .055, .060), .78, .16, .05); metti(ell(X, Y, .13, -.455, .058, .058), .92, .08, .04)
        for k in (0, 1): metti(np.hypot(X - .20 + .02 * k, Y + .80 + .13 * k) - .026, .84, .10, .02)
    if chi == 'capitano':
        metti(pol(X, Y, [(-.40, .46), (-.44, .62), (-.24, .74), (.12, .74), (.40, .60), (.33, .46), (0, .42)]) - .03, .66, .26, .15); metti(pol(X, Y, [(-.335, .32), (-.345, .475), (.32, .475), (.325, .34), (0, .31)]) - .012, .80, .13, .05)
        metti(cap(X, Y, (.26, .355), (.52, .262), .046, .018), .88, .10, .03); [incidi(np.where((X > -.33) & (X < .32), Y - .40 - .03 * s, 9.), .06, .006) for s in (-1, 1)]
        for d in (cap(X, Y, (.10, .53), (.10, .66), .014), np.where(Y < .56, np.abs(np.hypot(X - .10, Y - .575) - .052) - .013, 9.), np.abs(np.hypot(X - .10, Y - .678) - .020) - .009, cap(X, Y, (.06, .635), (.14, .635), .011)): metti(d, .98, .08, .012)
        metti(pol(X, Y, [(-.62, -.90), (-.44, -.46), (-.20, -.34), (.12, -.62), (.16, -1.1), (-.62, -1.1)]) - .02, .56, .22, .14); metti(ell(X, Y, -.36, -.50, .16, .060, 24), .82, .14, .05); [metti(cap(X, Y, (-.46 + .055 * k, -.60 + .03 * k), (-.47 + .055 * k, -.72 + .03 * k), .018), .78, .10, .016) for k in range(5)]; [metti(np.hypot(X - .02 - .01 * k, Y + .72 + .14 * k) - .030, .84, .10, .02) for k in (0, 1)]
    if chi == 'dama':
        metti(filo2(X, Y, [(-.32, .27), (-.10, .365), (.16, .375), (.31, .30)], .036, .036), .90, .10, .03); metti(ell(X, Y, .02, .39, .055, .055), .98, .12, .04)
        for j in range(3): # il collo di pizzo, a ventagli
            for i in range(-5, 7): x0, y0 = .150 * (i + .5 * (j % 2)) - .05, -.90 + .085 * j - .10 * (.150 * i) ** 2; d = np.hypot(X - x0, Y - y0) - .105; metti(np.maximum(d, y0 - .16 - Y), .56 + .07 * (2 - j), .10, .05); incidi(np.abs(np.hypot(X - x0, Y - y0) - .072), .07, .006)
        for rx, ry, n_, r_ in ((.285, .150, 13, .036), (.335, .300, 17, .036)): [metti(np.hypot(X + .035 - rx * math.cos(a), Y + .36 - ry * math.sin(a)) - r_, .84, .18, r_) for a in np.radians(np.linspace(196, 344, n_))]
        metti(ell(X, Y, -.03, -.735, .044, .070), .92, .14, .04)
    # luce dall'alto a sinistra, ombra negli incavi, e la pietra che traspare dove l'avorio e' sottile
    H = np.clip(H, 0, 1.25); L = sfoca(H, 1); gy, gx = np.gradient(L * .20 / px); N = np.stack([-gx, -gy, np.ones_like(L)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); l = np.array([-.50, .52, .70]); l = l / np.linalg.norm(l); luce = np.clip(N @ l, 0, 1) / l[2]; occ = np.clip(1 - 1.5 * np.clip(sfoca(H, 9) - H, 0, 1), .45, 1); avorio = mesc(esa('#f4e8d2'), esa('#fffaf0'), sm(.5, 1.1, H)); base = esa(pietra)
    r = np.hypot(X / OVALE, Y); fondo_ = base * (1.06 - .22 * sm(.35, 1.0, r))[..., None] * (1 - .55 * np.clip(sfoca((H > .05).astype(float), 7) * (H < .05), 0, 1))[..., None]; a = np.clip(H / .50, 0, 1) ** .7; c = mesc(fondo_, mesc(base * 1.25, avorio, .30 + .70 * a) * (np.clip(.42 + .60 * luce, 0, 1.12) * occ)[..., None], sm(.02, .07, H)); return np.clip(c, 0, 1), np.clip(H / 1.25, 0, 1)
INVITATI = [('detective', '#2f6468'), ('dama', '#9c5b50'), ('cuoco', '#49637f'), ('capitano', '#8a6a3c'), ('mago', '#6a4a66')]
# ================= I DISEGNI =================
def raso(n=256): # raso imbottito: due bottoni ogni quadretto
    g = (np.arange(n) + .5) / n; X, Y = np.meshgrid(g, g); d = np.full(X.shape, 9.)
    for a, b in ((0, 0), (1, 0), (0, 1), (1, 1), (.5, .5)): d = np.minimum(d, np.hypot(X - a, Y - b))
    pi = np.minimum(np.abs(((X - Y + .5) % 1) - .5), np.abs(((X + Y + .5) % 1) - .5)); z = np.clip(1 - np.exp(-d / .11), 0, 1) * (.72 + .28 * sm(0, .16, pi)); bo = sm(.050, .038, d); z = np.maximum(z * (1 - bo), bo * (.20 + .25 * np.sqrt(np.clip(1 - (d / .05) ** 2, 0, 1)))); c = mesc(esa('#b79e78'), esa('#f0e5cf'), sm(.0, .75, z)); return mesc(c, esa('#caa25a'), bo * .85), z
def fune(n=64): g = (np.arange(n) + .5) / n; X, Y = np.meshgrid(g, g); z = np.abs(np.sin(math.pi * (X + Y))) ** .7; return mesc(esa('#6f5836'), esa('#c8ae82'), z), z # un cordone d'oro: x lungo il filo, y intorno
def baccelli(w=96, h=128): # la fascia dell'orlo: baccellature oblique fra due filetti (x: lungo l'orlo, y: intorno)
    X, Y = np.meshgrid((np.arange(w) + .5) / w, (np.arange(h) + .5) / h); z = np.abs(np.sin(math.pi * (X + 1. * Y))) ** .6; return mesc(esa('#765f3c'), esa('#c2a87c'), z), z
def coperchio_(n=256): # il di dentro di uno sportello: raggi incisi intorno a una piccola conchiglia di piume
    w = round(n * OVALE); X, Y = np.meshgrid(((np.arange(w) + .5) / w * 2 - 1) * OVALE, (np.arange(n) + .5) / n * 2 - 1); r = np.hypot(X / OVALE, Y); a = np.arctan2(X, Y + .55); d = np.hypot(X, Y + .55); f = np.abs(np.sin(a * 11)); z = .55 - .22 * sm(.35, .0, f) * (r < .80); z = np.where((np.abs(r - .84) < .03), .30, z); z = z - .16 * sm(.02, .0, np.abs(np.abs(((d * 4.2) % 1) - .5) - .5) * .24) * (r < .80); c = mesc(esa('#66543a'), esa('#b59c70'), sm(.18, .55, z)); return c * (1.04 - .20 * r ** 2)[..., None], z
def cintura(ramo, w=512, h=320): # smalto d'avorio inciso; ramo: con il tralcio di piume d'oro
    X, Y = np.meshgrid((np.arange(w) + .5) / w * 1.6, (np.arange(h) + .5) / h); f = .5 + .5 * np.cos((Y + .030 * np.cos(X * math.tau / .1)) * math.tau / .05); c = mesc(esa('#ddcfb2'), esa(AVORIO), .35 + .65 * f); z = .40 + .05 * f; o = np.zeros(X.shape); px = 1.6 / w
    if ramo:
        for s in (-1.6, 0, 1.6): # un'onda ogni 1.6
            t = np.linspace(0, 1.6, 41); y = .5 + .15 * np.sin(t / 1.6 * math.tau); d = np.full(X.shape, 9.)
            for i in range(40): ex, ey = t[i + 1] - t[i], y[i + 1] - y[i]; k = np.clip(((X - s - t[i]) * ex + (Y - y[i]) * ey) / (ex * ex + ey * ey), 0, 1); d = np.minimum(d, np.hypot(X - s - t[i] - ex * k, Y - y[i] - ey * k))
            o = np.maximum(o, sm(.014 + px, .014 - px, d)); z = np.maximum(z, .5 + .3 * sm(.016, .0, d) * (d < .02))
            for i in range(8): # le piumette, una di qua e una di la'
                a = .1 + .2 * i; b = .5 + .15 * math.sin(a / 1.6 * math.tau); g = math.atan(.15 * math.tau / 1.6 * math.cos(a / 1.6 * math.tau)) + (.95 if i % 2 else -.95); u, v = (X - s - a) * math.cos(g) + (Y - b) * math.sin(g), -(X - s - a) * math.sin(g) + (Y - b) * math.cos(g); k = np.clip(u / .235, 0, 1); lar = .046 * np.sin(math.pi * k ** .62) ** .8; d = np.abs(v) - lar; m = (u > 0) & (u < .235); p = sm(px, -px, d) * m; o = np.maximum(o, p); z = np.maximum(z, np.where(m & (d < 0), .55 + .30 * np.sqrt(np.clip(1 - (v / np.maximum(lar, 1e-3)) ** 2, 0, 1)) - .12 * sm(.006, .0, np.abs(v)), 0))
        c = mesc(c, mesc(esa('#94784c'), esa('#cdb488'), sm(.5, .85, z)), o)
    return np.clip(c, 0, 1), np.clip(z, 0, 1), o
def sigillo(n=256): # lo sportello di un medaglione: smalto petrolio a raggi, una piuma d'oro in piedi, il filetto
    w = round(n * OVALE); X, Y = np.meshgrid(((np.arange(w) + .5) / w * 2 - 1) * OVALE, (np.arange(n) + .5) / n * 2 - 1); px = 2 / n; r = np.hypot(X / OVALE, Y); a = np.arctan2(X, Y + 1.15); c = mesc(esa('#2f7f80'), esa('#123f47'), sm(.1, 1.0, r)); f = .5 + .5 * np.cos(a * 74); c = mesc(c, esa('#7fc0b4'), .30 * f * sm(1., .3, r)); z = .35 + .05 * f; o = sm(.045 + px, .045 - px, np.abs(r - .90)); z = np.maximum(z, .35 + .35 * np.sqrt(np.clip(1 - ((r - .90) / .05) ** 2, 0, 1)) * (np.abs(r - .90) < .05))
    ax_ = .10 * np.sin((Y + .62) * 1.5); x = X - ax_; k = np.clip((Y + .40) / 1.06, 0, 1); lar = .25 * np.sin(math.pi * k ** .75) ** .75 * (Y > -.40) * (Y < .66); ta = sm(.012, .03, np.abs(((Y * 5.5 - np.abs(x) * 6.5) % 1) - .5) * .18); p = sm(px * 2, -px * 2, np.abs(x) - lar) * (.25 + .75 * ta); s = sm(.020 + px, .020 - px, np.abs(x)) * (Y > -.66) * (Y < .60); o = np.maximum.reduce([o, p, s]); z = np.maximum(z, .35 + .28 * p + .15 * s); return np.clip(mesc(c, mesc(esa('#94784c'), esa('#d4bd92'), sm(.4, .75, z)), np.clip(o, 0, 1)), 0, 1), np.clip(z, 0, 1), np.clip(o, 0, 1)
SM = smalto(1024); CI, C0, SI = cintura(True), cintura(False), sigillo(); mate('smalto', SM[:2], (4, 4), ril=.030, grana=(30, .03, 0), macchie=(.8, .05)); mate('cintura', CI[:2], (1.6, 1), ril=.026, grana=(30, .03, 0), macchie=(1., .04)); mate('avorio', C0[:2], (1.6, 1), ril=.012, grana=(30, .03, 0), macchie=(1., .04)); mate('sigillo', SI[:2], (1, 1), ril=.020, grana=(30, .02, 0), macchie=(1., .03))
mate('raso', raso(), (.62, .62), ril=.085, grana=(26, .03, 0), macchie=(.9, .05)); mate('fune', fune(), (.075, .20), ril=.016, grana=(20, .06, 0), macchie=(1.2, .08)); mate('baccelli', baccelli(), (.225, .62), ril=.022, grana=(20, .05, 0), macchie=(1.2, .08)); mate('coperchio', coperchio_(), (1, 1), ril=.016, grana=(20, .05, 0), macchie=(2., .06)); mate('oro', None, tinta=ORO, grana=(7., .05, .0015), macchie=(1.1, .10)); mate('perla', None, tinta='#e2d5bf', grana=(3., .03, 0), macchie=(1., .02)); rametti_()
for i, (chi, p) in enumerate(INVITATI): mate(f'cammeo{i}', cammeo(chi, p), (1, 1), ril=.012, grana=(30, .02, 0), macchie=(1., .0))
# ================= LE PEZZE =================
N = Nido('villa', 9); rr = N.rr; DORATE, ANTA, FUORI = [], [], ('spicchio', 'dentro', 'anta', 'sportello', 'perla'); CE = np.array([0, YA, 0])
def dora_(i, O, passo): DORATE.append((i, O, passo)); return i
g = np.linspace(0, 45, 6); X, G = np.meshgrid(XS, g, indexing='ij'); P = uovo(X, G); piu = lambda x, g_: np.stack([g_ / PASSO_P, -lungo(x) / math.radians(PASSO_P)], -1) # le punte delle piume verso la punta stretta dell'uovo
FO1 = np.linspace(1.00, 1.22, len(XS)); ti = lambda X: np.stack([np.interp(X, (-1, 1), (.86, 1.20)), np.interp(X, (-1, 1), (.92, 1.08)), np.interp(X, (-1, 1), (.96, 1.04))], -1) # da una punta all'altra lo smalto si schiarisce appena
with N.gruppo('spicchio'): dora_(N.pezza(P + ALTO, 'smalto', 1.0, da=CE + ALTO, UM=piu(X, G), tinta=ti(X), m=(0, .20, .0)), SM[2], (4, 4))
G2, X2 = np.linspace(0, 45, 5), XS[::2]; Xd, Gd = np.meshgrid(X2, G2, indexing='ij'); Pd = uovo(Xd, Gd, RG - .07, LG - .07)
with N.gruppo('dentro'): N.pezza(Pd + ALTO + (0, 0, 14), 'oro', .34, verso=-(Pd - CE), m=(.72, .46, 0))
for k in (0, 1): ANTA += [('spicchio', giraA(45 * k) @ va(*-ALTO)), ('dentro', giraA(45 * k) @ va(0, -60, -14))]
def barra(g, R, L, r, lati=8, sch=(1, 1), mat='oro', dens=.16, sposta_=0, m=(.90, .38, 0), xs=XS): P = uovo(xs, g, R, L) + np.asarray(sposta_, float); return N.pezza(tubo(P, r, lati, su0=SU if abs(math.sin(math.radians(g))) < .7 else DE, schiaccia=sch), mat, dens, m=m, cu=True, UM=None)
def fila(g, R, L, passo, x0=-.955, x1=.925): # i posti delle perle, a distanza uguale
    x = -np.cos(np.linspace(0, math.pi, 4000)); x = x[(x > x0) & (x < x1)]; Q = uovo(x, g, R, L); s = np.concatenate([[0], np.linalg.norm(np.diff(Q, axis=0), axis=1).cumsum()]); n = round(s[-1] / passo); return np.stack([np.interp(np.linspace(0, s[-1], n + 1), s, Q[:, j]) for j in range(3)], 1)
PE_ = np.array([9., 60, 0])
with N.gruppo('perla'): N.pezza(palla(PE_, .072, 7, 4), 'perla', 2.2, m=(0, .20, .0), cu=True)
def perle(P, dove): dove += [('perla', va(*p) @ va(*-PE_)) for p in P]
with N.gruppo('anta'): barra(89.6, RG + .005, LG + .005, .060, sposta_=ALTO + (0, 0, 28)); X3, G3 = np.meshgrid(XS, (-6.6, -4.4, -2.2, 0), indexing='ij'); P3 = uovo(X3, G3, RG + .012, LG + .012); N.pezza(P3 + ALTO + (0, 0, 42), 'oro', .16, verso=P3 - CE, m=(.90, .42, 0)); barra(.4, RG + .012, LG + .012, .040, 6, mat='fune', dens=.30, sposta_=ALTO + (0, 0, 42))
ANTA += [('anta', None)]; perle(fila(88.3, RG + .075, LG + .06, .24), ANTA)
# il guscio di sotto
KG = (LS / LG, GU / RG, GU / RG)
for k in range(3): N.copia('spicchio', giraA(-85 - 45 * k, KG) @ va(*-ALTO))
def striscia(g0, g1, xs, mat, dens, um, nn=3, **kw): X, G = np.meshgrid(xs, np.linspace(g0, g1, nn + 1), indexing='ij'); return N.pezza(uovo(X, G, GU, LS), mat, dens, da=CE, UM=um(X, G), **kw)
G0, G1, G2_, G3_ = -ORLO, -6.2, -24.6, -40.; HB = math.radians(G1 - G2_); XC = 1.52 / LS; tra = lambda a, b, n: -np.cos(np.linspace(math.acos(-a), math.acos(-b), n)); xa, xb = XS[0], XS[-1]
ci = lambda X, G: np.stack([lungo(X) / HB, (G - G2_) / (G1 - G2_)], -1)
dora_(striscia(G3_, G2_ + .3, XS, 'smalto', .62, lambda X, G: piu(X, G - G3_), 2, tinta=ti(np.meshgrid(XS, range(3), indexing='ij')[0]), m=(0, .20, 0)), SM[2], (4, 4))
for a, b in ((xa, -XC), (XC, xb)): dora_(striscia(G2_, G1, tra(a, b, 16), 'cintura', .85, ci, 2, m=(0, .24, 0)), CI[2], (1.6, 1))
striscia(G2_, G1, tra(-XC, XC, 9), 'avorio', 1.0, ci, 3, m=(0, .24, 0))
for a, d_ in ((-ORLO - 1.1, .62), (-180 + ORLO + 1.1, .16)): barra(a, GU - .015, LS - .015, .115, 8, (1, .74), mat='baccelli', dens=d_, m=(.90, .42, 0))
perle(fila(-ORLO - 1.1, GU + .085, LS + .07, .225), N.cop)
barra(G2_, GU + .012, LS + .012, .042, 6, mat='fune', dens=.40)
for s_ in (-1, 1): N.pezza(tubo(uovo(s_ * XC, np.linspace(G2_, G1, 6), GU + .010, LS + .010), .036, 6, su0=LA), 'fune', .55, m=(.90, .38, 0), cu=True) # un filetto dove il tralcio lascia il posto ai medaglioni
def borchia(lato): # la rosetta d'oro sulle punte, con la perla: e' il perno su cui girano le ante
    a = np.linspace(0, math.tau, 49); q = np.array([.0, .22, .45, .68, .86, .97, 1.0]); pe = np.abs(np.cos(6 * a)); R = .98 * q[:, None] * (1 - .085 * (1 - pe[None]) * q[:, None] ** 2); z = .13 * (1 - q[:, None] ** 2) + .075 * np.sin(math.pi * q[:, None] ** .8) * pe[None] ** .7 - .05 * (q[:, None] > .99); return np.stack([R * np.sin(a)[None], R * np.cos(a)[None], z], -1)
def polo(s, dz): M = np.eye(4); z = LA * s; M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = np.cross(SU, z), SU, z, CE + z * (LS + dz); return M
MS, MD = polo(-1, -.02), polo(1, -.09)
with N.gruppo('borchia'): N.pezza(sposta(borchia(-1), MS), 'oro', .70, verso=-LA, m=(.90, .40, 0), cu=True); N.pezza(sposta(borchia(-1) * (.985, .985, 1) - (0, 0, .035), MS), 'oro', .22, verso=LA, m=(.88, .46, 0), cu=True) # il davanti e, sottile, il rovescio: a uovo aperto si vede anche quello
N.copia('borchia', MD @ np.linalg.inv(MS)); [N.copia('perla', M @ va(0, 0, .16) @ np.diag([2.5, 2.5, 2.5, 1]) @ va(*-PE_)) for M in (MS, MD)]
# i medaglioni: cornice, cammeo, e lo sportello che si apre in avanti, verso il basso
AX, AY, GM = .213, .279, -15.6; MED = []
def ovale(ax, ay, n, m): u, v = np.meshgrid(np.linspace(-1, 1, n + 1), np.linspace(-1, 1, m + 1)); x, y = u * np.sqrt(1 - v * v / 2), v * np.sqrt(1 - u * u / 2); return x * ax, y * ay, x * x + y * y, np.stack([x * .5 + .5, y * .5 + .5], -1)
def posto(t): x = t / LS; o = uovo(x, GM, GU, LS); e = 1e-4; lo = uovo(x + e, GM, GU, LS) - o; su_ = uovo(x, GM + .01, GU, LS) - o; return assi(o, su_, lo)
a = np.linspace(math.pi, 3 * math.pi, 27)
for i in range(5):
    M = posto((i - 2) * .53); MED.append(M); x, y, r2, um = ovale(AX, AY, 8, 10); N.pezza(sposta(np.stack([x, y, .012 + .035 * (1 - r2)], -1), M), f'cammeo{i}', 2.0, verso=M[:3, 2], UM=um, m=(0, .30, .04))
    if i == 2: Mm = M
with N.gruppo('cornice'): N.pezza(sposta(tubo(np.stack([(AX + .022) * np.sin(a), (AY + .022) * np.cos(a), 0 * a + .020], 1), .034, 6, su0=(0, 0, 1)), Mm), 'fune', .95, m=(.90, .38, 0), cu=True, cv=True)
N.copia('cornice', *[M @ np.linalg.inv(Mm) for i, M in enumerate(MED) if i != 2])
SP_ = np.array([12., 60, 0])
with N.gruppo('sportello'):
    x, y, r2, um = ovale(AX + .014, AY + .014, 8, 10); y = y + AY + .014; dora_(N.pezza(np.stack([x, y, .054 + .040 * (1 - r2)], -1) + SP_, 'sigillo', 2.0, verso=(0, 0, 1), UM=um, m=(0, .20, 0)), SI[2], (1, 1)); N.pezza(np.stack([x, y, .040 + .020 * (1 - r2)], -1) + SP_, 'coperchio', 1.6, verso=(0, 0, -1), UM=um, m=(.86, .46, 0))
    q = np.stack([(AX + .014) * np.sin(a), (AY + .014) * np.cos(a) + AY + .014], 1); N.pezza(np.stack([np.c_[q * (1, 1), 0 * a + z] for z in (.040, .054)]) + SP_, 'oro', .5, da=SP_ + (0, AY, .047), m=(.92, .30, 0), cu=True); N.pezza(tubo(np.array([(-.075, .0, .036), (-.03, .0, .036), (.03, .0, .036), (.075, .0, .036)]) + SP_, .020, 6), 'oro', .5, m=(.92, .30, 0), cu=True)
# dentro: il raso fra l'orlo e il letto, e una corona di paglia d'oro
w_ = np.linspace(-1, 1, 3001); ou = lambda s: np.stack([LG * w_, (RG - .125) * er(w_) / ER * math.cos(math.radians(ORLO)) * s], 1); O_ = np.concatenate([ou(1), ou(-1)]); A_ = np.degrees(np.arctan2(O_[:, 0], O_[:, 1])); k = np.argsort(A_); A_, D_ = np.concatenate([A_[k] - 360, A_[k], A_[k] + 360]), np.tile(np.hypot(*O_.T)[k], 3); gg = np.linspace(-180, 180, 61); fuori = np.interp(gg, A_, D_) - .02; q = np.linspace(0, 1, 6)
P = np.stack([np.stack([qui(a_, 3.30 + (f - 3.30) * t, float(letto(3.30)) - .03 + (YA - .36 - float(letto(3.30))) * t + .16 * min(1, (f - 3.3) / .8) * math.sin(math.pi * min(1, t * 1.02)) ** .8) for a_, f in zip(gg, fuori)]) for t in q]); arc = np.radians(gg) * 3.9
N.pezza(P, 'raso', .50, verso=SU, UM=np.stack([np.broadcast_to(arc, P.shape[:2]), np.stack([(fuori - 3.3) * t for t in q])], -1), m=(0, .50, .05), cu=True)
PAGLIA = ['#e6cb8c', '#d6b56c', '#f0dca8', '#c49c55', '#ead09a']
fili_veri(N, rr, 15, [('vena', PAGLIA, (.022, .040), 1, 4), ('scorza', PAGLIA[1:4], (.012, .020), 0, 2)], r=(3.06, 3.34), y=(2.42, 2.62), lung=(1.2, 2.8), punta=.10); fili_veri(N, rr, 4, [('oro', ['#d9bd84', '#e6cf9c'], (.012, .018), 0, 1)], r=(3.10, 3.34), y=(2.52, 2.66), lung=(1.6, 3.0), punta=.12, gruppo='filo', copie=((96, .01), (188, 0), (278, .01)), dens=.35, m=(.10, .48, 0))
def ilt(r): fondo('#e6d8bb'); piumino(r, 1500, ['#f6eedd', '#f1e7d0', '#fbf6ea', '#eee0c2', '#f5ebd2'], ('petto', 'nuca'), (.42, .80), (.0, .10), giro=.26); paglia(r, 110, PAGLIA, (.9, 2.4), (.010, .020), (.10, .16), storto=.14)
N.letto(ilt, .80, .93)
def cuscino(sc): # il velluto su cui poggia: fa ombra e un poco di rosso sotto l'uovo
    R_ = np.array([.01, 2, 4, 5.5, 6.5, 7.5, 8, 8.1]); Y_ = np.array([.42, .42, .42, .30, .18, .02, -.4, -1.2]); k = 41; w = np.linspace(0, math.tau, k); V = np.stack([R_[:, None] * np.cos(w), np.repeat(Y_[:, None], k, 1), R_[:, None] * np.sin(w)], -1); T = griglia_(k - 1, len(R_) - 1); q = V.reshape(-1, 3); n = np.cross(q[T[60][1]] - q[T[60][0]], q[T[60][2]] - q[T[60][0]]); maglia('cuscino', q, T if n[1] > 0 else T[:, ::-1], liscia('cuscino_'), np.repeat(al(esa('#7a1420'))[None], len(q), 0))
N.impacca(); dice('posti', {i: N.posti[i][2:4] for i in range(12)}); N.cuoci(altri=cuscino, terra=False, scuro=.85, caldo=(.94, 1., 1.05))
# ================= L'ORO DELLO SMALTO, punto per punto, dove ogni pezza sta nel foglio =================
for i, O, passo in DORATE:
    z = N.z[i]; x, y, w, h, gi = N.posti[i]; e = 3; a, b = np.meshgrid(np.clip((np.arange(-e, w + e) + .0) / (w - 1), 0, 1), np.clip((np.arange(-e, h + e) + .0) / (h - 1), 0, 1)); u, v = (b, a) if gi else (a, b); nr, nc = z['UM'].shape[:2]; ri = np.interp(v, z['V'][:, 0], np.arange(nr)); co = np.interp(u, z['U'][0], np.arange(nc)); m = [map_coordinates(z['UM'][..., j], [ri, co], order=1) / passo[j] for j in (0, 1)]; Ob = sfoca(np.asarray(O, float), max(1, O.shape[0] // 512)); H_, W_ = O.shape; k = map_coordinates(Ob, [(m[1] % 1) * H_ - .5, (m[0] % 1) * W_ - .5], order=1, mode='grid-wrap'); y0, x0 = max(0, y - e), max(1024, 1024 + x - e); q = k[y0 - (y - e):, x0 - (1024 + x - e):]; q = q[:H - y0, :W - x0]; N.LAM[y0:y0 + q.shape[0], x0:x0 + q.shape[1]] = q
# ================= FUORI DAL FORNO: come N.esporta, ma l'anta e lo sportello sono forme a parte =================
def esporta_(qual=(82, 84), orlo=3.38):
    s = N; nu, nv = 44, 8; th = np.linspace(0, math.tau, nu + 1); R_ = np.array([.001, .7, 1.4, 2.0, 2.4, 2.75, 3.0, 3.2, orlo]); y = letto(R_) + .045; y[-1] -= .10; X = np.stack([np.cos(th)[None] * R_[:, None], np.repeat(y[:, None], nu + 1, 1), np.sin(th)[None] * R_[:, None]], -1); s_ = np.gradient(letto(R_), R_); NN_ = np.stack([-np.cos(th)[None] * s_[:, None], np.ones((nv + 1, nu + 1)), -np.sin(th)[None] * s_[:, None]], -1); T = griglia_(nu, nv); q = X.reshape(-1, 3); w = np.cross(q[T[60][1]] - q[T[60][0]], q[T[60][2]] - q[T[60][0]]); T = T if w[1] > 0 else T[:, ::-1]
    per = {}; [per.setdefault(z['gr'], []).append(z) for z in s.z]; LETTO_ = (X.reshape(-1, 3), vN(NN_.reshape(-1, 3)), np.stack([(.5 + X[..., 0] / 7) * .5, .5 - X[..., 2] / 7], -1).reshape(-1, 2), np.tile((0, .92, 0), (X.shape[0] * X.shape[1], 1)), T)
    def unisci(L, prima=None, B=None): # L = [(pezza, matrice)]; B: in quali assi scrivere
        q = [[x] for x in prima] if prima else [[], [], [], [], []]; k = len(prima[0]) if prima else 0
        for z, A in L:
            A = np.eye(4) if A is None else A; A = A if B is None else B @ A; p, n = sposta(z['P'].reshape(-1, 3), A), vN(z['N'].reshape(-1, 3) @ np.linalg.inv(A[:3, :3])); f = z['F'].reshape(-1, 2); t = z['T'][:, ::-1] if np.linalg.det(A[:3, :3]) < 0 else z['T']
            for a_, b_ in zip(q, (p, n, np.stack([.5 + f[:, 0] / 2, f[:, 1]], 1), np.tile(np.asarray(z['m'], float), (len(p), 1)), t + k)): a_.append(b_)
            k += len(p)
        return tuple(map(np.concatenate, q))
    out = {'solido': unisci([(z, None) for z in s.z if z['gr'] not in FUORI] + [(z, m) for g, m in s.cop for z in per[g]], LETTO_)}
    giu = {0: 28, 1: 42, 2: 42}; an = [(z, va(0, -60, -giu[i])) for i, z in enumerate(per['anta'])] + [(z, m) for g, m in ANTA if g != 'anta' for z in per[g]]; out['anta'] = unisci(an, B=FI_); out['sportello'] = unisci([(z, va(*-SP_)) for z in per['sportello']])
    J = {}
    for k, (p, n, u, c, i) in out.items(): g = type('G', (), {})(); g.p, g.n, g.u, g.o, g.c, g.i = p, n, u, (0, 0, 0), al(np.clip(c, 0, 1)), i.ravel(); J[k] = pacco(g)
    f = os.path.join(OUT, f'nido_{s.nome}.json'); json.dump(J, open(f, 'w'), separators=(',', ':')); sc = pulito(1.); r = sc.render.image_settings
    for n, a, q in (('', np.concatenate([s.COL, s.ALFA[..., None]], -1), qual[0]), ('_n', np.concatenate([s.NOR[..., :2] * .5 + .5, s.LAM[..., None], np.ones((H, W, 1))], -1), qual[1])): im = bpy.data.images.new('f' + n, W, H, alpha=True); im.colorspace_settings.name = 'Non-Color'; im.alpha_mode = 'CHANNEL_PACKED'; im.pixels.foreach_set(np.clip(a, 0, 1).astype(np.float32).ravel()); im.update(); im.filepath_raw = os.path.join(OUT, f'nido_{s.nome}{n}.png'); im.file_format = 'PNG'; im.save(); im.scale(W // 2, H // 2) if n else None; sc.view_settings.view_transform = 'Raw'; r.file_format = 'WEBP'; r.color_mode = 'RGB' if n else 'RGBA'; r.quality = q; im.save_render(os.path.join(OUT, f'nido_{s.nome}{n}.webp'), scene=sc)
    dice('fatto', s.nome, {k: (len(v[0]), len(v[4])) for k, v in out.items()}, os.path.getsize(f) // 1024, 'KB', [os.path.getsize(os.path.join(OUT, f'nido_{s.nome}{n}.webp')) // 1024 for n in ('', '_n')], round(time.time() - t0), 's')
esporta_(); [dice('medaglione', i, (FI_ @ M)[:3].round(4).tolist()) for i, M in enumerate(MED)]
