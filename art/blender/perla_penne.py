"""Le penne della calopsita perlata, dipinte una per una: un foglio di 11 tipi per 4 varianti, colore e rilievo. Le posa perla.py, che poi le fotografa.
I disegni vengono dal vero: sulla nuca un ovale crema con l'orlo grigio, sul dorso una mezzaluna larga, sulle copritrici dell'ala la punta gialla con un trattino
scuro alla base, dietro penne chiare con una fiamma grigia e scapolari a strisce, le terziarie a fasce, la fascia bianca, le remiganti scure con il filo chiaro, la coda gialla con le righe spezzate.
In ogni casella e va da -1 a 1 (da un bordo all'altro) e t da 0 (radice) a 1 (punta); il contorno della penna lo da' la forma, qui c'e' solo il disegno."""
import numpy as np
TIPI = ['petto', 'nuca', 'dorso', 'copritrice', 'mediana', 'scapolare', 'barrata', 'bianca', 'remigante', 'coda', 'velata']; VARIANTI = 4; CW, CH = 256, 512
esa = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def mesc(a, b, k): return a + (b - a) * np.asarray(k)[..., None]
def rumore(rr, w, h, cx, cy): # macchie morbide: cx per cy caselle, valori da -1 a 1
    L = rr.uniform(-1, 1, (cy + 2, cx + 2)); x = np.linspace(0, cx, w); y = np.linspace(0, cy, h); ix = np.minimum(x.astype(int), cx); iy = np.minimum(y.astype(int), cy); fx = x - ix; fy = y - iy; fx = fx * fx * (3 - 2 * fx); fy = (fy * fy * (3 - 2 * fy))[:, None]
    return (L[iy][:, ix] * (1 - fx) + L[iy][:, ix + 1] * fx) * (1 - fy) + (L[iy + 1][:, ix] * (1 - fx) + L[iy + 1][:, ix + 1] * fx) * fy
def penna(tipo, var, w=CW, h=CH):
    rr = np.random.default_rng(100 * TIPI.index(tipo) + var); q = rr.random(4); e = np.linspace(-1, 1, w)[None, :].repeat(h, 0); t = np.linspace(1, 0, h)[:, None].repeat(w, 1); a = np.abs(e) # (la prima riga del foglio e' la punta)
    # le barbe: partono dal calamo e salgono verso la punta; ogni barba porta il colore un poco piu' avanti o piu' indietro della vicina
    lato = np.where(e > 0, 1, 0); fase = (t - .30 * a ** 1.15) * 46 + lato * .5; barba = np.floor(fase).astype(int); sfr = rr.normal(0, 1, (2, 120))[lato, np.clip(barba + 30, 0, 119)]; ciocca = rr.normal(0, 1, (2, 40))[lato, np.clip(barba // 4 + 10, 0, 39)]; fr = .55 * sfr + .75 * ciocca # la frangia
    luce = .5 + .5 * np.sin(fase * 2 * np.pi); giro = np.sqrt(e * e + (np.maximum(0, (t - .62) / .38)) ** 2); nub = rumore(rr, w, h, 3, 5); fino = rumore(rr, w, h, 40, 60)
    rachide = np.exp(-(e / .028) ** 2) * ss(.97, .80, t); alt = .55 + .10 * (luce - .5) * ss(1.05, .7, giro) + .16 * rachide - .10 * a ** 2; tb = t - .06 * a + .012 * fr; ab = a + .030 * fr
    crema, giallo, bianco = esa('#f6f0dc'), esa('#efe6a4'), esa('#f5f1e6'); grigio, scuro, nero = esa('#8d847b'), esa('#6e655e'), esa('#4b4440')
    if tipo == 'petto': c = np.ones((h, w, 3)) * (.93 + .07 * ss(.2, .9, t) + .035 * (luce - .5) + .030 * nub - .05 * rachide + .05 * ss(.80, 1., giro))[..., None]
    elif tipo == 'nuca': # ovale crema, sotto e intorno il grigio
        m = ss(1.12, .84, np.sqrt((ab / (.90 + .08 * q[0])) ** 2 + ((tb - .725) / (.275 + .03 * q[1])) ** 2)); f = mesc(esa('#9a9081'), esa('#83796d'), .50 + .40 * nub); c = mesc(f, mesc(crema, giallo, np.clip(.30 + .45 * q[2] + .25 * nub, 0, 1)), m); c = mesc(c, grigio, .16 * rachide * m)
    elif tipo == 'dorso': # mezzaluna larga con il filo scuro del calamo e l'orlo grigio
        m = ss(.42, .55, tb + .12 * a - .06 * q[0]) * ss(.985, .905, giro + .02 * fr); m *= 1 - .70 * np.exp(-(e / (.035 + .05 * ss(.80, .45, t))) ** 2) * ss(.88, .66, t); f = mesc(esa('#968c7e'), esa('#7a7166'), .55 + .40 * nub); c = mesc(f, mesc(crema, giallo, np.clip(.16 + .40 * q[2] + .20 * nub, 0, 1)), m)
    elif tipo == 'velata': c = mesc(mesc(bianco, crema, .5 + .4 * nub), esa('#b3a998'), np.clip(.50 * ss(.74, 1.0, giro + .03 * fr) + .30 * ss(.62, .40, tb) + .10 * rachide, 0, 1)) # fra la faccia liscia e le perle: chiara, con l'orlo appena velato
    elif tipo == 'copritrice': # quasi tutta gialla: alla base un trattino scuro, l'orlo appena segnato
        y0 = .55 + .05 * q[0]; s = ss(y0 + .04, y0 - .05, tb + .16 * a ** 2) * ss(.80 - .15 * q[1], .52 - .15 * q[1], ab); s = np.maximum(s, .85 * ss(.50, .36, tb)); f = mesc(scuro, nero, .35 + .3 * nub); c = mesc(mesc(crema, giallo, np.clip(.42 + .40 * q[2] + .25 * nub, 0, 1)), f, s * (.92 + .08 * fino)); c = mesc(c, grigio, .34 * ss(.90, 1.0, giro + .015 * fr))
        if var == 3: c = mesc(c, f, .70 * ss(1.1, .6, np.sqrt((e / .10) ** 2 + ((tb - .74) / .10) ** 2))) # qualcuna ha un occhiello
    elif tipo == 'mediana': # chiara, con una fiamma grigia sfumata lungo il calamo
        g = ss(.86, .30, tb + .30 * a - .10 * q[0]) * ss(.95, .25, ab) * (.75 + .30 * nub); g = np.maximum(g, .75 * ss(.40, .22, tb)); g = np.maximum(g, .30 * ss(.10, .03, np.abs(tb - .80 + .10 * a)) * ss(.9, .5, a) * (var % 2)); c = mesc(mesc(crema, bianco, .45 + .4 * nub), mesc(grigio, scuro, .45), np.clip(g, 0, 1) * .88); c = mesc(c, grigio, .30 * ss(.92, 1.0, giro + .015 * fr))
    elif tipo == 'scapolare': # lunga, a strisce: calamo scuro, due bande crema, i bordi grigi; ogni tanto una fascia le interrompe
        b = ss(.20, .34, ab) * ss(.94, .80, ab); k = tb * 5 + q[0] - .5 * a; b *= 1 - .55 * ss(.20, .08, np.abs(k - np.floor(k) - .5)) * ss(.8, .6, tb); b = np.maximum(b, ss(.86, .93, tb) * ss(1., .93, giro)); c = mesc(mesc(scuro, nero, .15 + .3 * nub), mesc(crema, bianco, .4 + .3 * nub), b * .94)
    elif tipo == 'barrata': # fasce tonde crema e grigio scuro, il bordo di fuori tutto chiaro
        k = tb * 3.9 + q[0] * .9 - .34 * a + .22 * a ** 2 + .12 * nub; b = ss(.38, .54, np.abs(k - np.floor(k) - .5) * 2 + .06 * fr); f = mesc(scuro, nero, .30 + .3 * nub); c = mesc(f, mesc(crema, bianco, .5 + .3 * nub), b * .95); c = mesc(c, crema, ss(.60, .78, e + .03 * fr)); c = mesc(c, crema, ss(.88, .94, t)); c = mesc(c, f, .65 * ss(.955, .985, giro) * ss(.85, .92, t)); c = mesc(c, nero, .45 * rachide)
    elif tipo == 'bianca': c = mesc(bianco, esa('#cfc6b6'), np.clip(.18 + .26 * nub + .30 * ss(.7, 0, t) + .20 * rachide + .22 * (luce - .5) + .10 * fino + .55 * ss(.80, 1.0, giro + .02 * fr), 0, 1)); c = mesc(c, esa('#efe7c0'), .35 * q[1])
    elif tipo == 'remigante': c = mesc(nero, scuro, np.clip(.40 + .30 * nub + .35 * (luce - .5) + .25 * ss(.3, 1, a), 0, 1)); c = mesc(c, esa('#d9d2bb'), .85 * ss(.86, .95, e + .02 * fr) * ss(1.0, .55, t)); c = mesc(c, esa('#2c2624'), .6 * rachide)
    elif tipo == 'coda': # gialla, con righe sottili a freccia che si interrompono
        gi = mesc(esa('#f3eab2'), esa('#e9dfb6'), np.clip(.5 + .5 * nub, 0, 1)) if var < 2 else mesc(esa('#ded8c2'), esa('#c9c1ab'), np.clip(.5 + .5 * nub, 0, 1)); k = t * 15 + q[0] - 1.15 * a + .25 * np.sin(e * 7 + q[1] * 6); d = np.abs(k - np.floor(k) - .5); pz = rr.random((40, 9))[np.clip(np.floor(k).astype(int) + 3, 0, 39), np.clip(((e + 1) * 4.4).astype(int), 0, 8)]
        r = ss(.13, .05, d + .012 * fr) * ss(.42, .55, pz) * ss(.98, .80, a); c = mesc(gi, grigio, r * .85); c = mesc(c, esa('#a79f86') if var < 2 else grigio, .55 * rachide + (.30 * ss(.55, .0, a) if var > 1 else .06)); c = mesc(c, esa('#cfc59a'), .30 * ss(.80, 1, a))
    if tipo != 'petto': c = c * (.955 + .055 * luce + .030 * fino + .045 * ss(.25, .95, t))[..., None]
    return np.clip(c, 0, 1), np.clip(alt + .02 * fino, 0, 1)
def foglio(): # tutto il foglio, dal basso in alto come lo vuole Blender: colore (sRGB) e rilievo
    C = np.zeros((VARIANTI * CH, len(TIPI) * CW, 3), np.float32); A = np.zeros((VARIANTI * CH, len(TIPI) * CW), np.float32)
    for i, k in enumerate(TIPI):
        for v in range(VARIANTI): c, a = penna(k, v); y = v * CH; C[y:y + CH, i * CW:(i + 1) * CW] = c[::-1]; A[y:y + CH, i * CW:(i + 1) * CW] = a[::-1]
    return C, A
def ciuffo(w, h, seme=0): # una penna del ciuffo: gialla in basso, oliva e grigia verso la punta
    rr = np.random.default_rng(900 + seme); e = np.linspace(-1, 1, w)[None, :].repeat(h, 0); t = np.linspace(1, 0, h)[:, None].repeat(w, 1); f = rumore(rr, w, h, 10, 26); k = ss(.18, .92, t + .10 * f + .10 * np.abs(e)); c = mesc(esa('#f1e2a0'), esa('#b3ab8e'), k * .88); return np.clip(c * (.94 + .10 * f + .05 * np.sin((t - .2 * np.abs(e)) * 190))[..., None], 0, 1)
