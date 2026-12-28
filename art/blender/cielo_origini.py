"""Pista Origini, il Big Bang: le immagini calcolate punto per punto (niente foto prese in giro): due galassie a spirale e la Terra ancora fusa.
blender --background --python cielo_origini.py -- cartella"""
import bpy, sys, os, base64, numpy as np
W = sys.argv[sys.argv.index('--') + 1]; rg = np.random.default_rng(7)
def salva(a, nome, q=88): # a: alto x largo x 3 in 0..1 (gia' coi colori da schermo)
    h, w = a.shape[:2]; im = bpy.data.images.new(nome, w, h, alpha=False, float_buffer=False); b = np.ones((h, w, 4), np.float32); b[..., :3] = np.clip(a[::-1], 0, 1); im.colorspace_settings.name = 'sRGB'; im.pixels.foreach_set(b.ravel()); im.update()
    r = bpy.context.scene.render.image_settings; r.file_format = 'WEBP'; r.quality = q; r.color_mode = 'RGB'; bpy.context.scene.view_settings.view_transform = 'Standard'; p = os.path.join(W, nome + '.webp'); im.filepath_raw = p; im.file_format = 'WEBP'; im.save(filepath=p, quality=q); r.file_format = 'PNG'; im.file_format = 'PNG'; im.save(filepath=os.path.join(W, nome + '.png')); return p
# rumore a valori in 3D, liscio
TAB = rg.random((64, 64, 64), dtype=np.float32)
def rum(x, y, z):
    xi, yi, zi = np.floor(x).astype(int), np.floor(y).astype(int), np.floor(z).astype(int); fx, fy, fz = x - xi, y - yi, z - zi; fx, fy, fz = (f * f * f * (f * (f * 6 - 15) + 10) for f in (fx, fy, fz)); o = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): o = o + (fx if a else 1 - fx) * (fy if b else 1 - fy) * (fz if c else 1 - fz) * TAB[(xi + a) & 63, (yi + b) & 63, (zi + c) & 63]
    return o
def fbm(x, y, z, n=6, g=.5):
    s = 0; a = 1; t = 0
    for i in range(n): s = s + a * rum(x * 2 ** i + 7.3 * i, y * 2 ** i + 3.1 * i, z * 2 ** i + 5.7 * i); t += a; a *= g
    return s / t
def galassia(nome, bracci, stretta, sfas, cuore, blu, rosa, barra=0., seme=1):
    N = 1024; rg = np.random.default_rng(seme); y, x = np.mgrid[0:N, 0:N].astype(np.float32); x0 = (x + .5) / N * 2 - 1; y0 = (y + .5) / N * 2 - 1; z = x0 * 0 + seme * 3.7; x = x0 + .15 * (fbm(x0 * 2.1 + 9, y0 * 2.1, z, 4) - .5) + .07 * (fbm(x0 * 6.5 + 2, y0 * 6.5 + 8, z, 4) - .5); y = y0 + .15 * (fbm(x0 * 2.1, y0 * 2.1 + 5, z + 6, 4) - .5) + .07 * (fbm(x0 * 6.5 + 7, y0 * 6.5 + 1, z + 3, 4) - .5); r = np.hypot(x, y) + 1e-4; th = np.arctan2(y, x); R0 = np.hypot(x0, y0)
    f = th * bracci - np.log(r * 6 + .25) * stretta * bracci + sfas; k = .5 + .5 * np.cos(f); k2 = .5 + .5 * np.cos(f * 2 + 1.3 + 3 * r); n1 = fbm(x0 * 8 + 3, y0 * 8, z, 6, .60); n2 = fbm(x0 * 22, y0 * 22 + 4, z + 2, 5, .62); cr = 1 - np.abs(2 * fbm(x * 9 + 13, y * 9 + 2, z + 4, 5, .55) - 1); cr = np.clip((cr - .72) / .28, 0, 1) ** 1.6
    disco = np.exp(-r * 3.4) * np.clip((1.0 - R0) / .45, 0, 1) ** 1.5; b_ = np.exp(-(np.abs(x * np.cos(.5) + y * np.sin(.5)) / .20) ** 2.4 - (np.abs(-x * np.sin(.5) + y * np.cos(.5)) / .052) ** 2) * barra
    grumi = np.clip((n1 - .34) / .42, 0, 1) ** 1.5 * (.45 + 1.1 * np.clip((n2 - .30) / .5, 0, 1)); am = (k ** 2.6 + .28 * k2 ** 3 * np.clip(r / .25, 0, 1)) * (.10 + 2.3 * grumi) * np.clip(r / .13, 0, 1); nu = np.exp(-(r / .10) ** 1.1) * 2.3 + np.exp(-(r / .028) ** 1.5) * 3.4 + b_ * 1.5
    pol = np.clip((.5 + .5 * np.cos(f - .95)) ** 3 * .95 + .35 * k, 0, 1) * cr * np.clip((r - .035) / .10, 0, 1); I = disco * (am * 3.6 + .11 + .16 * grumi); w = np.clip(r / .50, 0, 1)[..., None] ** .8; c = I[..., None] * ((1 - w) * np.array(cuore) * 1.05 + w * np.array(blu)) + nu[..., None] * np.array(cuore) * .60; c *= 1 - pol[..., None] * np.array([.66, .78, .88])
    hii = np.clip((n2 - .60) / .16, 0, 1) ** 2 * k ** 3 * np.clip(r / .2, 0, 1) * disco * 7; c += hii[..., None] * np.array(rosa)
    M = 5200; rr = rg.random(M) ** .72 * .86 + .05; ab = rg.integers(0, bracci, M); a = (np.log(rr * 6 + .25) * stretta * bracci - sfas + 2 * np.pi * ab + rg.normal(0, .85, M)) / bracci; px = ((rr * np.cos(a) + 1) / 2 * N).astype(int); py = ((rr * np.sin(a) + 1) / 2 * N).astype(int); s = np.zeros((N, N, 3), np.float32); q = rg.random(M) ** 9
    for i in range(M):
        if 3 < px[i] < N - 4 and 3 < py[i] < N - 4: s[py[i], px[i]] += (np.array(rosa) if i % 13 == 0 else np.array(blu) * .55 + .45) * (.10 + 3.4 * q[i]) * (1.15 - rr[i]) * (.25 + 1.5 * grumi[py[i], px[i]])
    def sf(a, t): # sfocatura separabile
        k_ = np.exp(-np.arange(-int(3 * t) - 1, int(3 * t) + 2) ** 2 / (2 * t * t)); k_ /= k_.sum(); a = np.apply_along_axis(lambda v: np.convolve(v, k_, 'same'), 0, a); return np.apply_along_axis(lambda v: np.convolve(v, k_, 'same'), 1, a)
    c += sf(s, .62) * 2.4 + sf(s, 2.4) * 3.2; c = 1 - np.exp(-np.maximum(c, 0) * 1.7); c *= np.clip((1.0 - R0) / .30, 0, 1)[..., None]; return salva(c ** (1 / 2.05), nome, 88)
def terra(): # rosso = calore delle crepe, verde = rilievo della crosta, blu = macchie di magma largo
    A, L = 1024, 2048; la, lo = np.mgrid[0:A, 0:L].astype(np.float32); la = (.5 - (la + .5) / A) * np.pi; lo = (lo + .5) / L * 2 * np.pi; X, Y, Z = np.cos(la) * np.cos(lo), np.sin(la), np.cos(la) * np.sin(lo); wx, wy, wz = (fbm(X * 3 + 11 + i * 9, Y * 3 + i * 5, Z * 3 + 4, 5) - .5 for i in range(3)); P = np.stack([X + .30 * wx, Y + .30 * wy, Z + .30 * wz], -1).reshape(-1, 3).astype(np.float32); P /= np.linalg.norm(P, axis=1, keepdims=True) # sulla sfera: se no le piastre si rompono a chiazze
    def piastre(n, seme):
        q = np.random.default_rng(seme).normal(size=(n, 3)); q = (q / np.linalg.norm(q, axis=1, keepdims=True)).astype(np.float32); d1 = np.empty(len(P), np.float32); d2 = np.empty(len(P), np.float32)
        for i in range(0, len(P), 65536): d = np.partition(2 - 2 * P[i:i + 65536] @ q.T, 1, axis=1)[:, :2]; d1[i:i + 65536], d2[i:i + 65536] = np.sqrt(np.maximum(d[:, 0], 0)), np.sqrt(np.maximum(d[:, 1], 0))
        return (d2 - d1).reshape(A, L)
    e1, e2, e3 = piastre(46, 3), piastre(260, 5), piastre(1300, 9); n = fbm(X * 5 + 40, Y * 5 + 40, Z * 5 + 40, 7, .55); g = fbm(X * 1.7 + 20, Y * 1.7 + 20, Z * 1.7 + 20, 4)
    c1, c2, c3 = np.exp(-(e1 / .030) ** 1.15), np.exp(-(e2 / .013) ** 1.2), np.exp(-(e3 / .006) ** 1.3); mare = np.clip((g - .555) / .085, 0, 1); mare = mare * mare * (3 - 2 * mare)
    cal = np.clip(c1 * (.75 + .6 * n) + c2 * (.30 + .65 * mare) + c3 * (.10 + .5 * mare) + mare * (.42 + .75 * np.abs(n - .5) * 2), 0, 1); return salva(np.stack([cal, np.clip(.15 + .9 * n * np.clip(e2 / .03, .35, 1), 0, 1), mare], -1), 'terra_fusa', 86)
def nebulosa(): # lo sfondo: gas che brilla (rosso e azzurro) e polvere scura, con dettagli fini
    N = 1280; y, x = np.mgrid[0:N, 0:N].astype(np.float32); x = x / N * 2 - 1; y = y / N * 2 - 1; z = x * 0; a = fbm(x * 1.7 + 3, y * 1.7 + 8, z + 1.1, 6, .52) - .5; b = fbm(x * 1.7 + 12, y * 1.7 + 1, z + 6.3, 6, .52) - .5; X, Y = x + .85 * a, y + .85 * b; c = fbm(X * 2.4 + 5, Y * 2.4 + 9, z + 2.7, 7, .55); d = fbm(X * 2.0 + 21, Y * 2.0 + 2, z + 9.4, 7, .55); e = fbm(X * 5.2 + 1, Y * 5.2 + 7, z + 4.4, 6, .60)
    fil = np.clip(1 - np.abs(2 * fbm(X * 3.1 + 8, Y * 3.1 + 3, z + 7.7, 6, .56) - 1) * 1.9, 0, 1) ** 3; buio = np.clip((fbm(X * 2.9 + 30, Y * 2.9 + 11, z + 5.2, 7, .60) - .40) / .22, 0, 1); buio = .12 + .88 * buio * buio * (3 - 2 * buio); s = lambda v, lo, hi: (lambda q: q * q * (3 - 2 * q))(np.clip((v - lo) / (hi - lo), 0, 1))
    ros = s(c, .46, .80) * (.35 + 1.5 * e) + .55 * fil * s(c, .40, .62); blu = s(d, .47, .82) * (.35 + 1.4 * e) + .35 * fil * s(d, .42, .64); I = (ros * buio)[..., None] * np.array([1.0, .26, .20]) * .62 + (blu * buio)[..., None] * np.array([.12, .42, .95]) * .60 + (ros * blu * buio)[..., None] * np.array([1.0, .82, .75]) * 1.1 + np.array([.0022, .0030, .0085]); return salva((1 - np.exp(-I * 1.5)) ** (1 / 2.2), 'nebulosa', 84)
F = {'nebulosa': nebulosa(), 'spirale': galassia('galassia_a', 2, 2.35, .4, (1, .80, .50), (.42, .62, 1.05), (1, .30, .50), seme=2), 'barrata': galassia('galassia_b', 4, 1.75, 1.9, (1, .70, .42), (.80, .50, 1.0), (1, .40, .62), 1., 5), 'terra': terra()}
open(os.path.join(W, 'bigbang_foto.js'), 'w', encoding='utf-8', newline='\n').write('// generato in Blender (art/blender/cielo_origini.py): non modificare a mano\nexport default {' + ', '.join('"%s": "data:image/webp;base64,%s"' % (k, base64.b64encode(open(p, 'rb').read()).decode()) for k, p in F.items()) + '};\n'); print('RISULTATO', {k: os.path.getsize(p) // 1024 for k, p in F.items()})
