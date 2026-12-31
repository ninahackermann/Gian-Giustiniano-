"""Il foglio dei materiali del nido della Citta' (game/nido_citta.js): corteccia, legno sbucciato, paglia, scandole, cappucci di ghianda, muschio, betulla, finestre accese,
la targa di marmo, l'orologio, il biglietto. Ogni riquadro e' una piccola scena vera di Blender fotografata dall'alto (Cycles): prima il colore con le ombre, poi il rilievo.
python nido_citta.py -- cartella_uscita [campioni] [solo:nome,nome]   scrive nido_citta.webp, nido_citta_n.webp, tinte.json (le mani e il forno: nidi_forno.py)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nidi_forno.py'), encoding='utf-8').read())
from PIL import Image, ImageDraw, ImageFont, ImageFilter
QUALI = next((a[5:].split(',') for a in ARG if a.startswith('solo:')), None); L_ = 1024; FO, RI, TI = np.ones((L_, L_, 3)) * .5, np.zeros((L_, L_, 3)), {}; RI[..., 2] = 1; lin = lambda h: al(esa(h)); Fnt = lambda n, k: ImageFont.truetype(f'/usr/share/fonts/truetype/liberation/Liberation{n}.ttf', k)
bordi = lambda a: np.where(np.isfinite(a), a, 0)
def tavolo(w, h, largo, fai, camp=None, cielo=1.): # fai(sc) mette le cose sul piano (x a destra, -z in alto nella foto, y verso chi guarda); torna colore e rilievo, dal basso in alto
    sc = pulito(cielo); fai(sc); a = scatta(sc, w, h, (0, 20, 0), (0, 0, 0), largo if w >= h else largo, camp or max(24, CAMP), 'cella.png', su='giu'); bpy.context.view_layer.material_override = emette('norma', normale_); b = scatta(sc, w, h, (0, 20, 0), (0, 0, 0), largo, 12, 'cella_n.png', True, 'giu'); n = b[..., :3] * 2 - 1; n[..., 2] = np.maximum(n[..., 2], .2); return a[..., :3], n / np.linalg.norm(n, axis=-1, keepdims=True)
def piastra(w, h, largo, col, alto, camp=None, cielo=1.): # un piano fitto come i punti della foto, alzato secondo `alto` (metri), col = colore lineare h x w x 3
    def fai(sc): p = largo / w; X, Z = np.meshgrid((np.arange(w + 8) - 4 + .5) * p - largo / 2, (np.arange(h + 8) - 4 + .5) * p - h * p / 2); q = lambda A: np.pad(A, ((4, 4), (4, 4)) + ((0, 0),) * (A.ndim - 2), mode='edge'); W_ = w + 8; a = (np.arange(h + 7)[:, None] * W_ + np.arange(w + 7)[None]).ravel(); maglia('piastra', np.stack([X, q(alto), -Z], -1).reshape(-1, 3), np.stack([a, a + 1, a + W_ + 1, a + W_], 1), liscia(), q(col).reshape(-1, 3))
    return tavolo(w, h, largo, fai, camp, cielo)
def posa_(nome, x, y, w, h, C, N, taglio=.985, forza=1., pieno=True): # la cella nel foglio, con y dall'alto; il colore e' scritto rispetto alla sua media: 0.5 = uguale
    c = al(np.clip(C, 0, 1)); m = c.reshape(-1, 3).mean(0); M = np.maximum(m, np.quantile(c.reshape(-1, 3), taglio, axis=0) / 2); TI[nome] = [round(float(v), 4) for v in M]; s = slice(L_ - y - h, L_ - y), slice(x, x + w); FO[s] = vista_(np.clip(c / (2 * M), 0, 1)); n = N.copy(); n[..., :2] *= forza; RI[s] = n / np.linalg.norm(n, axis=-1, keepdims=True); dice(nome, TI[nome], round(time.time() - t0), 's')
fare = lambda n: QUALI is None or n in QUALI
def testo(w, h, righe, sf=6): # righe = [(scritta, carattere, corpo, centro x, centro y dall'alto, spazio fra le lettere)]; torna 0..1 dal basso in alto
    im = Image.new('L', (w * 4, h * 4), 0); d = ImageDraw.Draw(im)
    for t, f, k, x, y, sp in righe:
        F = Fnt(f, k * 4); l = sum(F.getlength(c) for c in t) + sp * 4 * (len(t) - 1); a = x * 4 - l / 2
        for c in t: d.text((a, y * 4), c, font=F, fill=255, anchor='lm'); a += F.getlength(c) + sp * 4
    return np.asarray(im.resize((w, h), Image.LANCZOS), float)[::-1] / 255

# ---------- corteccia (sotto: nocciolo scuro; sopra: legno sbucciato, piu' chiaro): u lungo il rametto, 3.3 metri ----------
def corteccia(w=1024, h=128):
    rr = np.random.default_rng(3); X, Y = np.meshgrid(np.arange(w) / w, np.arange(h) / h); r = (Y >= .5).astype(int); y = (Y * 2) % 1; y2 = Y * 2
    fibre = .5 * rumore(rr, w, h, 26, 40) + .5 * rumore(rr, w, h, 60, 64); grana = rumore(rr, w, h, 512, 64); macchie_ = fbm(rr, w, h, 14, 2, 4)
    A = np.full((h, w), .012); c0 = mesc(lin('#8a7a66'), lin('#c2b299'), np.clip(.45 + .55 * macchie_ + .22 * fibre + .08 * grana, 0, 1)); c1 = mesc(lin('#a2947e'), lin('#d9ccb4'), np.clip(.5 + .28 * macchie_ + .40 * fibre + .06 * grana, 0, 1)); A = A + .0022 * fibre + .0016 * macchie_ + .0006 * grana
    cre = np.abs(rumore(rr, w, h, 34, 22) + .35 * rumore(rr, w, h, 90, 40)); q = sm(.075, .012, cre) * (r == 0); A -= .0034 * q; c0 = c0 * (1 - .52 * q)[..., None] # le crepe lunghe
    for _ in range(330): # lenticelle: trattini chiari di traverso
        x0, k = rr.random(), rr.uniform(.02, .47); a, b = rr.uniform(.0010, .0022), rr.uniform(.02, .07); d = ((X - x0) / a) ** 2 + ((Y - k) / (b * .5)) ** 2; g = np.exp(-d) * (Y < .5); A += .0024 * g; c0 = mesc(c0, lin('#e4d9c2'), .62 * g)
    for _ in range(26): # licheni e muffe chiare
        x0, k, R = rr.random(), rr.uniform(.03, .47), rr.uniform(.006, .020); d = np.hypot((X - x0) * 3.3, (Y - k) * .41) / (R * 3.3); g = sm(1, .55, d + .5 * rumore(rr, w, h, 220, 40)) * (Y < .5); A += .0012 * g; c0 = mesc(c0, lin(rr.choice(['#b9c0a4', '#c9cbbb', '#a8a77f'])), .60 * g)
    for riga in (0, 1):
        for _ in range(12 if riga == 0 else 9): # i nodi: un bozzo con le grinze intorno
            x0, k = rr.random(), .25 + .5 * riga + rr.uniform(-.14, .14); d = np.hypot((X - x0) * 3.3 / .050, (Y - k) * .41 / .030); g = np.exp(-d ** 2 * 1.2); an = np.sin(d * 9) * np.exp(-((d - 1.4) / .9) ** 2); s = r == riga; A += (.0060 * g + .0012 * an) * s
            if riga == 0: c0 = c0 * (1 - .30 * np.exp(-((d - .95) / .30) ** 2) * s)[..., None]
            else: c1 = mesc(c1, lin('#6d563c'), .72 * np.exp(-d ** 2 * 1.6) * s); c1 = c1 * (1 - .18 * np.exp(-((d - 1.1) / .3) ** 2) * s)[..., None]
    p = sm(.40, .62, fbm(rr, w, h, 18, 3, 3) + .25 * fibre) * (r == 1); c1 = mesc(c1, lin('#7a6750'), .70 * p); A += .0020 * p # sul legno chiaro resta qualche lembo di corteccia
    return np.where((r == 0)[..., None], c0, c1), A
if fare('corteccia'): c, a = corteccia(); posa_('corteccia', 0, 0, 1024, 128, *piastra(1024, 128, 3.3, c, a), .97, 1.1)

# ---------- paglia: fili veri, uno sopra l'altro, con qualche strisciolina di giornale ----------
def paglia_(sc):
    rr = np.random.default_rng(11); maglia('sotto', [(-3, -.02, -3), (3, -.02, -3), (3, -.02, 3), (-3, -.02, 3)], [(0, 3, 2, 1)], liscia('sotto'), np.repeat(lin('#5a4128')[None], 4, 0)); L = []
    for i in range(2300): x, z = rr.uniform(-1.15, 1.15, 2); a = rr.normal(.35, .62) + (math.pi / 2 if rr.random() < .22 else 0); l = rr.uniform(.18, .85); t = np.linspace(-.5, .5, 7); b = rr.normal(0, .5); d = a + b * t; k = i / 2300; L.append((np.stack([x + np.cumsum(np.cos(d)) * l / 7 - np.cos(a) * l / 2, .012 + .085 * k + rr.uniform(-.008, .008) + rr.normal(0, .02) * t + .012 * np.cos(t * 3), z - np.cumsum(np.sin(d)) * l / 7 + np.sin(a) * l / 2], 1), rr.uniform(.0045, .0125), lin(rr.choice(['#b88f52', '#cfa968', '#a57d45', '#dcbd80', '#9a7748', '#c79b58', '#86683f'])) * rr.uniform(.8, 1.12)))
    V, F, C = fili(L, 6); maglia('paglia', V, F, liscia('paglia'), C); S = []
    for i in range(16): x, z = rr.uniform(-.95, .95, 2); a, l, w = rr.random() * math.tau, rr.uniform(.22, .5), rr.uniform(.020, .032); t = np.linspace(-.5, .5, 12); b = rr.normal(0, .7); d = a + b * t; P = np.stack([x + np.cumsum(np.cos(d)) * l / 12, .100 + .02 * np.sin(t * 5 + i), z - np.cumsum(np.sin(d)) * l / 12], 1); S.append((nastro(P, w, m=2, gobba=.10), lin(rr.choice(['#d6cfbf', '#c9c1ae', '#b99a6c', '#e0d9c8'])) * rr.uniform(.85, 1)))
    for k, (P, c) in enumerate(S): nv, nu = P.shape[0] - 1, P.shape[1] - 1; C = np.repeat(np.repeat(c[None, None], nv + 1, 0), nu + 1, 1); maglia(f's{k}', P.reshape(-1, 3), griglia_(nu, nv), liscia(f's{k}'), C.reshape(-1, 3))
if fare('paglia'): posa_('paglia', 0, 128, 512, 512, *tavolo(512, 512, 2.0, paglia_, CAMP * 2), .93, .9)

# ---------- scandole: tegoline di corteccia una sull'altra ----------
def scandole(sc):
    rr = np.random.default_rng(17); V, F, C, n = [], [], [], 0; maglia('sotto', [(-1, -.02, -1), (1, -.02, -1), (1, -.02, 1), (-1, -.02, 1)], [(0, 3, 2, 1)], liscia('sotto'), np.repeat(lin('#2a221b')[None], 4, 0))
    for j in range(-1, 11):
        y0 = -.40 + j * .080; x = -.46 - rr.uniform(0, .06)
        while x < .46: # ogni tegola: una lastra un po' curva, col bordo di sotto consumato
            w = rr.uniform(.060, .105); y1 = y0 + .125; nu, nv = 6, 5; u, v = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1)); og = .010 * rr.normal(0, 1, nu + 1) * (1 - v) ** 3; X = x + .004 + u * (w - .008); Y = y0 + v * (y1 - y0) + og; H = .030 * (1 - v) + .004 + .004 * np.sin(u * math.pi) + rr.uniform(-.003, .004) + rr.normal(0, .005) * (u - .5); P = np.stack([X, H, -Y], -1).reshape(-1, 3); c = lin(rr.choice(['#9d9080', '#857868', '#b0a28d', '#74695b', '#948a80', '#a4937a'])) * rr.uniform(.8, 1.15); f = 1 + .16 * np.sin(u * 23 + rr.random() * 9) + .10 * np.sin(u * 51 + v * 3); V.append(P); F.append(griglia_(nu, nv) + n); C.append((c * f[..., None]).reshape(-1, 3)); n += len(P)
            e = np.stack([X[0], H[0] - .016, -Y[0]], -1); V.append(np.concatenate([P[:nu + 1], e])); F.append(griglia_(nu, 1)[:, ::-1] + n); C.append(np.repeat((c * .55)[None], 2 * nu + 2, 0)); n += 2 * nu + 2; x += w
    maglia('tegole', np.concatenate(V), np.concatenate(F), liscia('tegole'), np.concatenate(C))
if fare('scandole'): posa_('scandole', 512, 288, 256, 256, *tavolo(256, 256, .78, scandole, CAMP * 2))

# ---------- cappuccio di ghianda: squame a punta, sfalsate; si chiude in tondo ----------
def ghianda(sc):
    rr = np.random.default_rng(19); V, F, C, n = [], [], [], 0; nx, ny = 16, 9; maglia('sotto', [(-1, -.03, -1), (1, -.03, -1), (1, -.03, 1), (-1, -.03, 1)], [(0, 3, 2, 1)], liscia('sotto'), np.repeat(lin('#3a2a1a')[None], 4, 0)); q = [(rr.normal(0, .06, 2), rr.uniform(.8, 1.15), rr.choice(['#a98a5e', '#94744b', '#bb9d70', '#866642'])) for _ in range(nx * (ny + 2))]
    for j in range(ny + 1, -1, -1):
        for i in range(-1, nx + 1): o, k, h_ = q[(i % nx) + nx * j]; cx, cy = -.5 + (i + .5 * (j % 2) + .25 + o[0]) / nx, -.27 + (j + o[1]) * .54 / ny; u, v = np.meshgrid(np.linspace(-1, 1, 7), np.linspace(0, 1, 6)); w = .040 * np.sin(math.pi * np.clip(v * .80 + .12, 0, 1)) ** .8; X = cx + u * w; Y = cy + .070 * (1 - v) - .012; H = .004 + .024 * v * (1 - .55 * u * u) + .010 * np.sin(v * math.pi); P = np.stack([X, H, -Y], -1).reshape(-1, 3); V.append(P); F.append(griglia_(6, 5)[:, ::-1] + n); C.append(((lin(h_) * k) * (1 + .22 * (v - .4) - .12 * np.abs(u))[..., None]).reshape(-1, 3)); n += len(P)
    maglia('squame', np.concatenate(V), np.concatenate(F), liscia('squame'), np.concatenate(C))
if fare('ghianda'): posa_('ghianda', 768, 288, 256, 128, *tavolo(256, 128, 1.0, ghianda, CAMP * 2))

# ---------- muschio: migliaia di steli corti ----------
def muschio(sc):
    rr = np.random.default_rng(23); maglia('sotto', [(-1, -.01, -1), (1, -.01, -1), (1, -.01, 1), (-1, -.01, 1)], [(0, 3, 2, 1)], liscia('sotto'), np.repeat(lin('#2c3319')[None], 4, 0)); L = []
    for i in range(5200): x, z = rr.uniform(-.44, .44), rr.uniform(-.24, .24); g = .5 + .5 * math.sin(x * 14 + 1.4 * math.sin(z * 17)) * math.cos(z * 15 + x * 6); a, l = rr.random() * math.tau, rr.uniform(.018, .040); t = np.linspace(0, 1, 4); L.append((np.stack([x + math.cos(a) * l * t ** 1.5, .004 + (.018 + .030 * g) * t, z + math.sin(a) * l * t ** 1.5], 1), .0022, lin(rr.choice(['#6d7f3a', '#849649', '#586a31', '#9aa558', '#74813f'])) * rr.uniform(.8, 1.15)))
    V, F, C = fili(L, 4); maglia('steli', V, F, liscia('steli'), C)
if fare('muschio'): posa_('muschio', 768, 416, 256, 128, *tavolo(256, 128, .80, muschio, CAMP * 2), .97, .8)

# ---------- betulla: bianca, con i trattini scuri; il lungo del vagone e' il giro del tronco ----------
def betulla(w=384, h=96):
    rr = np.random.default_rng(29); X, Y = np.meshgrid(np.arange(w) / w, np.arange(h) / h); f = fbm(rr, w, h, 7, 5, 4); s = rumore(rr, w, h, 9, 40); c = mesc(lin('#cfc5b4'), lin('#f1eadc'), np.clip(.55 + .5 * f + .25 * s, 0, 1)); c = mesc(c, lin('#d9b795'), .35 * sm(.2, .7, rumore(rr, w, h, 5, 3))); A = .010 + .0010 * f + .0007 * s
    for _ in range(120): x0, y0, a, b = rr.random(), rr.random(), rr.uniform(.012, .055) * (1.8 if rr.random() < .15 else 1), rr.uniform(.006, .014); g = np.exp(-((X - x0) / a) ** 4 - ((Y - y0) / b) ** 2); c = mesc(c, lin('#4a4038'), .85 * g); A += .0014 * g
    for _ in range(3): x0, y0 = rr.random(), rr.uniform(.2, .8); g = sm(1, .4, np.hypot((X - x0) / .030, (Y - y0) / .085) + .3 * f); c = mesc(c, lin('#2f2822'), .9 * g); A -= .002 * g
    return c, A
if fare('betulla'): c, a = betulla(); posa_('betulla', 512, 544, 384, 96, *piastra(384, 96, 1.2, c, a))

# ---------- fette di ramo: una liscia (ruote, tagli), una che fa da orologio ----------
def fetta(n, orologio=False):
    rr = np.random.default_rng(31); X, Y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n)); r = np.hypot(X * 1.03, Y) ; a = np.arctan2(Y, X); q = r + .030 * np.sin(a * 3 + 1) + .018 * np.sin(a * 7); an = .5 + .5 * np.sin(q ** .85 * 52); c = mesc(lin('#b8925f'), lin('#dfc498'), np.clip(.30 + .65 * an, 0, 1)); c = mesc(c, lin('#94703f'), .5 * sm(.35, .0, r)); A = .010 + .0008 * an
    for _ in range(3 if not orologio else 1): t = rr.uniform(0, math.tau); d = np.abs(np.angle(np.exp(1j * (a - t)))) * r; g = sm(.028, .004, d) * sm(.10, .3, r); c = c * (1 - .55 * g)[..., None]; A -= .003 * g
    b = sm(.84, .90, q); c = mesc(c, lin('#6a563f') , b); A += .003 * b; c = np.where((q > 1.0)[..., None], lin('#6a563f'), c)
    if orologio:
        c = mesc(c, lin('#efe3c8'), .62 * (1 - b)); ink = np.zeros((n, n)); seg = lambda x0, y0, x1, y1, w: sm(w * 1.25, w * .8, np.hypot(X - (x0 + (x1 - x0) * (t_ := np.clip(((X - x0) * (x1 - x0) + (Y - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1))), Y - (y0 + (y1 - y0) * t_)))
        for i in range(12): e = i * math.tau / 12; k0 = .60 if i % 3 == 0 else .68; ink = np.maximum(ink, seg(math.sin(e) * k0, math.cos(e) * k0, math.sin(e) * .77, math.cos(e) * .77, .040 if i % 3 == 0 else .026))
        for e, l, w in ((math.radians(-58), .40, .050), (math.radians(48), .60, .036)): ink = np.maximum(ink, seg(-math.sin(e) * .10, -math.cos(e) * .10, math.sin(e) * l, math.cos(e) * l, w)) # le dieci e otto, come nelle vetrine
        ink = np.maximum(ink, sm(.09, .06, np.hypot(X, Y))); c = mesc(c, lin('#2b2420'), ink); A += .002 * ink
    return c, A
if fare('fetta'): posa_('fetta', 896, 544, 96, 96, *piastra(96, 96, .3, *fetta(96)))
if fare('orologio'): posa_('orologio', 768, 640, 128, 128, *piastra(128, 128, .4, *fetta(128, True)))

# ---------- la targa: marmo inciso, con il colore scuro in fondo alle lettere ----------
def targa(w=512, h=208):
    rr = np.random.default_rng(37); X, Y = np.meshgrid(np.arange(w) / w, np.arange(h) / h); f = fbm(rr, w, h, 5, 3, 5); c = mesc(lin('#b7afa1'), lin('#dcd5c7'), np.clip(.55 + .7 * f, 0, 1))
    for _ in range(7): a, b, k = rr.uniform(-.9, .9), rr.random(), rr.uniform(.6, 1.6); d = np.abs(Y - b - a * (X - .5) - .10 * fbm(rr, w, h, 4, 3, 4)); c = mesc(c, lin('#8f8a86'), .42 * np.exp(-(d / (.006 * k)) ** 2))
    T = testo(w, h, [('VIA DEL NIDO', 'Serif-Bold', 66, 256, 84, 3), ("GIÀ VICOLO DELL'UOVO", 'Serif-Regular', 23, 256, 146, 3.2)]); s = np.asarray(Image.fromarray((T * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.3)), float) / 255; c = mesc(c, lin('#2e2a28'), .90 * T); A = .012 + .0006 * f - .0052 * s
    m = np.minimum(np.minimum(X, 1 - X) * w, np.minimum(Y, 1 - Y) * h); g = np.exp(-((m - 11) / 1.6) ** 2); A -= .0016 * g; c = c * (1 - .16 * g)[..., None]; c = mesc(c, lin('#8d8576'), .35 * sm(12, 0, m + 9 * f)); return c, A
if fare('targa'): c, a = targa(); posa_('targa', 0, 640, 512, 208, *piastra(512, 208, 1.0, c, a))

# ---------- il biglietto della metropolitana ----------
def biglietto(w=240, h=104):
    rr = np.random.default_rng(41); X, Y = np.meshgrid(np.arange(w) / w, np.arange(h) / h); f = fbm(rr, w, h, 6, 3, 4); c = mesc(lin('#d8cdb2'), lin('#ece3cb'), np.clip(.6 + .5 * f, 0, 1)); b = sm(.70, .71, Y) * sm(.955, .945, Y) * sm(.03, .036, X) * sm(.97, .964, X); c = mesc(c, lin('#7f4a3c'), .85 * b)
    T = testo(w, h, [('METRO DEL NIDO', 'Sans-Bold', 17, 120, 18.5, 1.6)]); U = testo(w, h, [('CORSA SEMPLICE', 'Sans-Bold', 15, 92, 47, .8), ('vale un volo in giornata', 'Sans-Regular', 11.5, 92, 66, .2)]); c = mesc(c, lin('#efe6d0'), .95 * T); c = mesc(c, lin('#4a4440'), .86 * U)
    for x in range(14, 228, 3): c = mesc(c, lin('#4a4440'), .75 * ((np.abs(X * w - x) < (1.1 if (x * 7) % 5 < 2 else .5)) & (Y * h > 8) & (Y * h < 22))) # il codice a righe
    pi = sm(.115, .10, np.hypot((X - .86) * w / h, Y - .42)); c = mesc(c, lin('#7f4a3c'), .55 * (pi - sm(.085, .07, np.hypot((X - .86) * w / h, Y - .42)))); return c, .006 + .0012 * f + .002 * np.sin(X * 5)
if fare('biglietto'): c, a = biglietto(); posa_('biglietto', 512, 640, 240, 104, *piastra(240, 104, .5, c, a))

# ---------- cinque finestre accese, viste da fuori: stanze vere con la lampada, le tende, chi passa ----------
def finestre(sc):
    rr = np.random.default_rng(43); st = lambda c, k: (lambda m: m)(emette('lamp%d' % rr.integers(1e9), lambda t, e: (setattr(e.inputs['Color'], 'default_value', (*lin(c), 1)), setattr(e.inputs['Strength'], 'default_value', k)))); Q = lambda P, c, m=None: maglia('q%d' % rr.integers(1e9), P, [(0, 1, 2, 3)], m or liscia('l%d' % rr.integers(1e9)), np.repeat(lin(c)[None], 4, 0)); W_, H_, D_ = .32, .50, .34
    def scatola(x0, x1, z0, z1, y0, y1, c): V = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]; maglia('s%d' % rr.integers(1e9), V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], liscia('l%d' % rr.integers(1e9)), np.repeat(lin(c)[None], 8, 0)).data.polygons.foreach_set('use_smooth', np.zeros(6, bool))
    def sagoma(P, x, z, k, y): from_ = np.array(P, float); V = [(x + a * k, y, z - b * k) for a, b in from_]; me = bpy.data.meshes.new('sag'); me.from_pydata([B3(v) for v in V], [], [list(range(len(V)))]); me.materials.append(emette('buio%d' % rr.integers(1e9), lambda t, e: setattr(e.inputs['Color'], 'default_value', (*lin('#4a2a14'), 1)))); o = bpy.data.objects.new('sag', me); sc.collection.objects.link(o)
    CAL = [(-.42, 0), (-.46, .30), (-.40, .62), (-.30, .80), (-.42, .74), (-.40, .86), (-.24, .98), (-.10, 1.05), (.06, 1.26), (.22, 1.42), (.16, 1.22), (.30, 1.32), (.18, 1.08), (.24, .96), (.27, .84), (.24, .72), (.34, .52), (.42, .26), (.44, 0)]; VASO = [(-.22, 0), (-.28, .30), (-.05, .30), (-.10, .55), (-.34, .72), (-.12, .66), (-.16, .92), (.0, .70), (.08, .98), (.10, .66), (.34, .76), (.12, .54), (.05, .30), (.28, .30), (.22, 0)]
    for i in range(5):
        x = (i - 2) * W_; muro = ['#e8c48a', '#dfb277', '#ecd09c', '#d8a86a', '#e6bd84'][i]; a, b = W_ / 2 - .004, H_ / 2; Q([(x - a, -D_, b), (x + a, -D_, b), (x + a, -D_, -b), (x - a, -D_, -b)], muro)
        for s in (-1, 1): Q([(x + s * a, -D_, b), (x + s * a, .0, b), (x + s * a, .0, -b), (x + s * a, -D_, -b)], muro)
        for s in (-1, 1): Q([(x - a, -D_, s * b), (x + a, -D_, s * b), (x + a, 0, s * b), (x - a, 0, s * b)], '#a8794a' if s > 0 else muro)
        lx, lz = x + [0, .06, -.05, .0, .05][i], [-.10, -.05, -.12, -.02, -.08][i]; P = palla((lx, -.20, lz), .034, 12, 8); maglia(f'lamp{i}', P.reshape(-1, 3), griglia_(12, 8), st('#ffc06a', 26)); 
        if i in (0, 3, 4): Q([(lx - .004, -.20, lz), (lx + .004, -.20, lz), (lx + .004, -.20, -b), (lx - .004, -.20, -b)], '#5a3a20')
        if i in (0, 2, 4): # le tende
            for s in (-1, 1): u, v = np.meshgrid(np.linspace(0, 1, 26), np.linspace(0, 1, 12)); l = .105 - (.050 * np.sin(v * math.pi) if i == 2 else 0) + .012 * v; X = x + s * (a - u * l); Z = b - v * 2 * b; Y_ = -.045 + .010 * np.sin(u * 22 + v); m = bpy.data.materials.new(f't{i}{s}'); m.use_nodes = True; t = m.node_tree; o = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'); d, tr, mx = t.nodes.new('ShaderNodeBsdfDiffuse'), t.nodes.new('ShaderNodeBsdfTranslucent'), t.nodes.new('ShaderNodeMixShader'); k = (*lin(['#e9dcc0', '#fff', '#d9a58a', '#fff', '#c9cfae'][i] if i != 1 else '#fff'), 1); d.inputs['Color'].default_value = k; tr.inputs['Color'].default_value = k; mx.inputs[0].default_value = .62; t.links.new(d.outputs[0], mx.inputs[1]); t.links.new(tr.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], o.inputs['Surface']); maglia(f'tenda{i}{s}', np.stack([X, Y_, Z], -1).reshape(-1, 3), griglia_(25, 11), m)
        if i == 1: sagoma(CAL, x - .02, .25, .27, -.09)
        if i == 3: sagoma(VASO, x + .01, .25, .25, -.06); scatola(x - a, x + a, -.25, -.12, -.05, -.035, '#cbb288') # (la tapparella a meta')
        if i == 4: sagoma(CAL, x + .05, .25, .16, -.10)
        scatola(x - .0085, x + .0085, -b, b, -.012, .012, '#7a6248'); scatola(x - a, x + a, -.055, -.040, -.012, .010, '#7a6248')
        for s in (-1, 1): scatola(x + s * a - .012, x + s * a + .012, -b, b, -.012, .016, '#86705a'); scatola(x - a, x + a, s * b - .012, s * b + .012, -.012, .016, '#86705a')
if fare('finestre'): c, n = tavolo(510, 160, 1.6, finestre, max(160, CAMP * 6), .10); im = Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(3)); posa_('finestre', 512, 128, 510, 160, np.asarray(im, float) / 255, n, .90, .5)

# ---------- fuori ----------
FO[0:24, -24:] = vista_(np.array(.5)); RI[0:24, -24:] = (0, 0, 1); f = os.path.join(OUT, 'foglio.npz')
if QUALI and os.path.exists(f): # solo qualche cella: il resto resta com'era
    d = np.load(f, allow_pickle=True); fo, ri, ti = d['fo'], d['ri'], d['ti'].item(); R_ = dict(corteccia=(0, 0, 1024, 128), paglia=(0, 128, 512, 512), scandole=(512, 288, 256, 256), ghianda=(768, 288, 256, 128), muschio=(768, 416, 256, 128), betulla=(512, 544, 384, 96), fetta=(896, 544, 96, 96), orologio=(768, 640, 128, 128), targa=(0, 640, 512, 208), biglietto=(512, 640, 240, 104), finestre=(512, 128, 510, 160))
    for n in QUALI: x, y, w, h = R_[n]; s = slice(L_ - y - h, L_ - y), slice(x, x + w); fo[s], ri[s] = FO[s], RI[s]
    ti.update(TI); FO, RI, TI = fo, ri, ti
np.savez_compressed(f, fo=FO, ri=RI, ti=np.array(TI, dtype=object)); b8 = lambda A: Image.fromarray((np.clip(A[::-1], 0, 1) * 255 + .5).astype(np.uint8)); b8(FO).save(os.path.join(OUT, 'nido_citta.webp'), quality=82, method=6); b8(np.concatenate([RI[..., :2] * .5 + .5, np.full((L_, L_, 1), .5)], -1)).save(os.path.join(OUT, 'nido_citta_n.webp'), quality=80, method=6); b8(FO).save(os.path.join(OUT, 'vedi.png')); json.dump(TI, open(os.path.join(OUT, 'tinte.json'), 'w')); dice('foglio', [os.path.getsize(os.path.join(OUT, n)) // 1024 for n in ('nido_citta.webp', 'nido_citta_n.webp')], 'KB', round(time.time() - t0), 's')
