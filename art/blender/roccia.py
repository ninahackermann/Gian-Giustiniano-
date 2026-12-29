"""Pietra vera, da ripetere senza giunte: strati, blocchi spaccati, crepe e colature. Tre quadri in uno: pendenza di lato, pendenza in su, tono.
Il gioco la stende su montagna, rupi, massi e arco delle Origini. blender --background --python roccia.py -- cartella"""
import sys, os, base64, numpy as np, bpy
W = sys.argv[sys.argv.index('--') + 1]; N = 1024; yy, xx = np.mgrid[0:N, 0:N] / N
def liscio(t): return t * t * t * (t * (t * 6 - 15) + 10)
def perlin(X, Y, px, py, seme): # rumore che si ripete ai bordi
    r = np.random.default_rng(seme); a = r.random((py, px)) * 2 * np.pi; gx, gy = np.cos(a), np.sin(a); x, y = X * px, Y * py; i, j = np.floor(x).astype(int), np.floor(y).astype(int); u, v = x - i, y - j
    def d(a_, b_): I, J = (i + a_) % px, (j + b_) % py; return gx[J, I] * (u - a_) + gy[J, I] * (v - b_)
    U, V_ = liscio(u), liscio(v); return ((d(0, 0) * (1 - U) + d(1, 0) * U) * (1 - V_) + (d(0, 1) * (1 - U) + d(1, 1) * U) * V_) * 1.5
def fbm(X, Y, px, py, seme, n=5, k=.5): return sum(perlin(X, Y, px * 2 ** i, py * 2 ** i, seme + i) * k ** i for i in range(n))
def creste(X, Y, px, py, seme, n=5, k=.55): return sum((1 - 2.2 * np.abs(perlin(X, Y, px * 2 ** i, py * 2 ** i, seme + i))) * k ** i for i in range(n)) / sum(k ** i for i in range(n))
def blocchi(X, Y, px, py, seme, pend): # ogni blocco ha la sua sporgenza e la sua inclinazione; ritorna quota e distanza dalla crepa
    r = np.random.default_rng(seme); cx, cy = r.random((py, px)) * .84 + .08, r.random((py, px)) * .74 + .13; off, tx, ty = r.random((py, px)), r.normal(0, pend, (py, px)), r.normal(-.25 * pend, pend, (py, px)); x, y = X * px, Y * py; i, j = np.floor(x).astype(int), np.floor(y).astype(int)
    F = np.full(X.shape, 9.); P = [np.zeros(X.shape) for _ in range(5)]; L = []
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            I, J = (i + a) % px, (j + b) % py; qx, qy = i + a + cx[J, I], j + b + cy[J, I]; d = (qx - x) ** 2 + (qy - y) ** 2; L.append((qx, qy)); m = d < F; F = np.where(m, d, F)
            for k, v in enumerate((qx, qy, off[J, I], tx[J, I], ty[J, I])): P[k] = np.where(m, v, P[k])
    E = np.full(X.shape, 9.)
    for qx, qy in L: ex, ey = qx - P[0], qy - P[1]; l = np.hypot(ex, ey); m = l > 1e-6; e = np.where(m, (((qx + P[0]) / 2 - x) * ex + ((qy + P[1]) / 2 - y) * ey) / np.maximum(l, 1e-6), 9.); E = np.minimum(E, e)
    return P[2] + (x - P[0]) * P[3] + (y - P[1]) * P[4], E, P[2]
def sst(a, b, t): t = np.clip((t - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
fx, fy = np.meshgrid(np.fft.fftfreq(N), np.fft.fftfreq(N))
def sfuma(h, s): return np.real(np.fft.ifft2(np.fft.fft2(h) * np.exp(-2 * (np.pi * s) ** 2 * (fx ** 2 + fy ** 2))))
X = xx + .045 * perlin(xx, yy, 3, 3, 1) + .022 * perlin(xx, yy, 9, 9, 2) + .009 * perlin(xx, yy, 23, 23, 3) + .004 * perlin(xx, yy, 61, 61, 8); Y = yy + .030 * perlin(xx, yy, 2, 3, 4) + .016 * perlin(xx, yy, 8, 9, 5) + .007 * perlin(xx, yy, 25, 23, 6) + .0035 * perlin(xx, yy, 61, 61, 9)
# banchi di roccia: ognuno sporge a modo suo, spigolo sopra e rientro sotto, piu' o meno marcati da zona a zona
r = np.random.default_rng(12); sp = r.random(13) ** 1.6 * 1.3 + .30; bordi = np.concatenate([[0], np.cumsum(sp / sp.sum())]); sporge = r.random(13); Yw = Y % 1; k = np.clip(np.searchsorted(bordi, Yw, side='right') - 1, 0, 12); t = (Yw - bordi[k]) / (bordi[k + 1] - bordi[k]); dove = .35 + .65 * sst(-.25, .30, perlin(xx, yy, 4, 5, 32)); H1 = (sporge[k] * .60 + .50 * sst(0, .35, t) * (1 - .5 * sst(.75, 1, t))) * dove; T1 = r.random(13)[k]
B1, E1, R1 = blocchi(X, Y, 5, 4, 21, .62); B2, E2, R2 = blocchi(X + .02 * perlin(xx, yy, 7, 7, 7), Y + .02 * perlin(xx, yy, 7, 7, 17), 13, 9, 22, .70); B3, E3, R3 = blocchi(X, Y, 31, 24, 23, .70); rotta = sst(-.20, .35, fbm(xx, yy, 5, 5, 31, 3))
def spacca(px, py, seme, w): return 1 - sst(0, w, np.abs(perlin(X, Y, px, py, seme))) # fratture che nascono e muoiono, non celle chiuse
vert = spacca(9, 2, 101, .050) * sst(-.05, .30, perlin(xx, yy, 6, 5, 102)); vert2 = spacca(21, 5, 103, .075) * sst(0, .35, perlin(xx, yy, 9, 8, 104)); orizz = spacca(3, 14, 105, .070) * sst(0, .3, perlin(xx, yy, 5, 7, 106)); obl = 1 - sst(0, .05, np.abs(perlin(X + Y, Y, 7, 4, 107))); obl = obl * sst(.1, .4, perlin(xx, yy, 5, 5, 108))
H = .80 * H1 + .62 * B1 + rotta * .30 * B2 + (.4 + .6 * rotta) * .105 * B3 - .42 * vert - .17 * vert2 - .20 * orizz - .18 * obl + .42 * creste(X, Y * 1.0, 6, 4, 41) + .13 * fbm(X, Y, 24, 24, 51, 4, .55) + .012 * fbm(xx, yy, 130, 130, 61, 2, .6)
H = sfuma(H, 1.5); A = 1.05 / 26 * N # la mattonella e' larga 26 metri, il rilievo circa un metro
sx = -(np.roll(H, -1, 1) - np.roll(H, 1, 1)) / 2 * A; sy = -(np.roll(H, -1, 0) - np.roll(H, 1, 0)) / 2 * A; sx, sy = 1.55 * np.tanh(sx / 1.55), 1.55 * np.tanh(sy / 1.55)
cav = sum(k * np.tanh((H - sfuma(H, s)) * f) for s, k, f in ((3, .22, 7), (10, .34, 3.4), (34, .30, 2.0)))
colata = sst(.05, .55, perlin(xx + .01 * perlin(xx, yy, 6, 9, 71), yy, 46, 3, 72) + .4 * perlin(xx, yy, 110, 5, 73)) * sst(-.2, .4, perlin(xx, yy, 4, 5, 74))
T = .60 + .52 * cav + .085 * (T1 - .5) * 2 * .8 + .10 * (R1 - .5) + .07 * rotta * (R2 - .5) + .10 * np.clip(sy, -1, 1) - .16 * colata + .10 * fbm(xx, yy, 7, 7, 81, 4) + .035 * fbm(xx, yy, 160, 160, 91, 2)
def b8(a): return np.clip(a, 0, 1)
q = np.vstack([b8(sx / 3.2 + .5), b8(sy / 3.2 + .5), b8(T)]); print('RISULTATO pendenze', np.abs(sx).mean().round(3), np.abs(sy).mean().round(3), 'fuori', (np.abs(sx) > 1.6).mean().round(4), (np.abs(sy) > 1.6).mean().round(4), 'tono', T.mean().round(3), T.std().round(3))
im = bpy.data.images.new('roccia', N, 3 * N); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(np.dstack([q, q, q, np.ones_like(q)]).astype('f4').ravel()); sc = bpy.context.scene; sc.view_settings.view_transform = 'Raw'; f = sc.render.image_settings; f.file_format = 'JPEG'; f.color_mode = 'BW'; f.quality = 80; p = W + '/roccia.jpg'; im.save_render(p, scene=sc)
d = open(p, 'rb').read(); open(W + '/roccia_vera.js', 'w', encoding='utf-8', newline='\n').write("// real stone that repeats without seams: slope sideways, slope upwards, tone. Made by art/blender/roccia.py\nexport default 'data:image/jpeg;base64," + base64.b64encode(d).decode() + "';\n"); print('RISULTATO KB', len(d) // 1024)
# provino: la pietra illuminata di lato
n = np.dstack([sx, sy, np.ones_like(sx)]); n /= np.linalg.norm(n, axis=2, keepdims=True); l = np.array([.62, .52, .58]); s = np.clip(n @ (l / np.linalg.norm(l)), 0, 1) * 1.25 + .25; c = np.array([.50, .40, .30])[None, None] * (T[..., None] * 1.6) * s[..., None]; c = np.tile(np.clip(c, 0, 1) ** (1 / 2.2), (1, 2, 1))
v = bpy.data.images.new('v', 2 * N, N); v.colorspace_settings.name = 'Non-Color'; v.pixels.foreach_set(np.dstack([c, np.ones(c.shape[:2])]).astype('f4').ravel()); f.color_mode = 'RGB'; v.save_render(W + '/provino_roccia.jpg', scene=sc)
