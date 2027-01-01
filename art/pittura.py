"""Un pittore a olio: prende una fotografia e la ridipinge a pennellate, dalle grandi alle piccole, lungo le forme; in rilievo, con la vernice calda e qualche crepa. Due foto della stessa scena (serio, ride) ricevono
le stesse pennellate dove non cambia niente: cosi' nel gioco cambia solo la faccia.
python -I art/pittura.py <serio.png> <ride.png> <uscita.png>     -> un foglio solo, serio a sinistra e ride a destra (768 x 512)"""
import sys, math, numpy as np, OpenImageIO as oiio
A, B, OUT = sys.argv[1:4]; leggi = lambda f: oiio.ImageBuf(f).get_pixels(oiio.FLOAT)[..., :3].astype(np.float64); sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def sf(a, s): # sfoca (i bordi si specchiano)
    if s <= 0: return a
    p = int(s * 3) + 2; q = np.pad(a, ((p, p), (p, p)) + ((0, 0),) * (a.ndim - 2), 'reflect'); h, w = q.shape[:2]; fy, fx = np.fft.fftfreq(h)[:, None], np.fft.rfftfreq(w)[None]; g = np.exp(-2 * (math.pi * s) ** 2 * (fy ** 2 + fx ** 2)); g = g.reshape(g.shape + (1,) * (a.ndim - 2)); return np.fft.irfft2(np.fft.rfft2(q, axes=(0, 1)) * g, s=(h, w), axes=(0, 1))[p:-p, p:-p]
S, R = leggi(A), leggi(B); H, W = S.shape[:2]; d = sf(np.abs(S - R).max(-1), 4.); k = sm(.012, .035, sf((d > .016) * 1., 7.) + d)[..., None]; R = S * (1 - k) + R * k; K = H / 1024 # la faccia che ride sul quadro serio
def dipingi(F, semi=11):
    F = np.clip(F, 0, 1); lu = sf(F @ np.array([.3, .59, .11]), 2.2 * K); gy, gx = np.gradient(lu); xx, yy, xy = (sf(q, 7. * K) for q in (gx * gx, gy * gy, gx * gy)); an = .5 * np.arctan2(2 * xy, xx - yy) + math.pi / 2; fo = np.sqrt((xx - yy) ** 2 + 4 * xy * xy); Y, X = np.mgrid[:H, :W]; giro = np.arctan2(Y - H * .42, X - W * .5) + math.pi / 2 + .5; p = sm(2e-7, 3e-6, fo) # lungo le forme; sul fondo, intorno alla testa
    c2, s2 = np.cos(2 * an) * p + np.cos(2 * giro) * (1 - p), np.sin(2 * an) * p + np.sin(2 * giro) * (1 - p); an = .5 * np.arctan2(s2, c2); T = sf(F, 16 * K) * .6 + np.array([.24, .145, .08]) * .4; alto = np.zeros((H, W)); rn = np.random.default_rng(semi); tot = 0
    for r, sp, soglia, lung, op in ((15, 1.15, 0, 5.5, .92), (9, 1.1, 0, 5.5, .92), (5.4, 1.1, .020, 5.5, .90), (3.3, 1.15, .024, 5., .90), (2.1, 1.25, .030, 4.5, .88), (1.35, 1.5, .040, 4., .85)):
        r, q = r * K, sf(F, r * .55 * K); ny, nx = int(H / (r * sp)), int(W / (r * sp)); gy_, gx_ = np.mgrid[:ny, :nx]; n = ny * nx; Py = np.clip((gy_.ravel() + .5 + rn.uniform(-.5, .5, n)) * H / ny, 0, H - 1); Px = np.clip((gx_.ravel() + .5 + rn.uniform(-.5, .5, n)) * W / nx, 0, W - 1); ja, jl, jv, jw, js = rn.normal(0, .16, n), rn.uniform(.65, 1.25, n), rn.normal(0, .020, n), rn.uniform(.8, 1.2, n), rn.uniform(0, 99, n); iy, ix = Py.astype(int), Px.astype(int); ok = np.ones(n, bool)
        if soglia: er = sf(np.abs(T - q).max(-1), r * .8); ok = er[iy, ix] > soglia
        for i in rn.permutation(n):
            if not ok[i]: continue
            y, x = Py[i], Px[i]; c = q[iy[i], ix[i]]; a = an[iy[i], ix[i]] + ja[i]; ca, sa = math.cos(a), math.sin(a); L = [0, 0]; mz = lung * r * jl[i]
            for s, g in ((0, 1), (1, -1)): # si ferma dove il colore cambia
                t = r
                while t < mz:
                    yy_, xx_ = int(y + g * sa * t), int(x + g * ca * t)
                    if not (0 <= yy_ < H and 0 <= xx_ < W) or np.abs(q[yy_, xx_] - c).max() > .075: break
                    t += r
                L[s] = max(t - r, r * .6)
            w = r * jw[i]; l0, l1 = -L[1], L[0]; ex = abs(ca) * max(-l0, l1) + w + 1.5; ey = abs(sa) * max(-l0, l1) + w + 1.5; y0, y1, x0, x1 = max(0, int(y - ey)), min(H, int(y + ey) + 1), max(0, int(x - ex)), min(W, int(x + ex) + 1); dy, dx = np.arange(y0, y1)[:, None] - y, np.arange(x0, x1)[None] - x; u, v = dx * ca + dy * sa, -dx * sa + dy * ca; e = np.sqrt(np.maximum(np.maximum(l0 - u, u - l1), 0) ** 2 + v * v); se = .5 + .5 * np.sin(v * (5.2 / max(w, 1.6)) * 2.2 + js[i] + .6 * np.sin(v * 1.9 + js[i] * 3)); fi = sm(l1 - 1.6 * w, l1 + w, u); m = np.clip((w - e) + .5, 0, 1) * op * (1 - .55 * fi * se) # le setole, e la pennellata che finisce
            if m.size: cc = np.clip(c * (1 + jv[i]) + jv[i] * .25, 0, 1); z = m[..., None]; T[y0:y1, x0:x1] = T[y0:y1, x0:x1] * (1 - z) + z * (cc * (1 + (se - .5)[..., None] * .085)); alto[y0:y1, x0:x1] = alto[y0:y1, x0:x1] * (1 - m * .9) + m * (.45 + .55 * se * np.clip(1 - e / w, 0, 1) ** .5) * min(r, 6 * K) * .18
        tot += int(ok.sum())
    print('pennellate', tot); hh = sf(alto, .7 * K); gy, gx = np.gradient(hh); T = T * (1 + np.clip((-gx * .75 - gy) * 1.15, -.22, .30))[..., None]; yy, xx = np.mgrid[:H, :W] # il rilievo del colore, con la luce da sopra a sinistra
    rn = np.random.default_rng(5); pt = rn.uniform(0, 1, (520, 2)) * (H + 80, W + 80) - 40; d1, d2 = np.full((H, W), 1e9), np.full((H, W), 1e9) # le crepe: dove due pezzi di vernice si toccano
    for a, b in pt: q = (yy + 6 * np.sin(xx * .05 + a) - a) ** 2 + (xx + 6 * np.sin(yy * .06 + b) - b) ** 2; d2 = np.where(q < d1, d1, np.minimum(d2, q)); d1 = np.minimum(d1, q)
    cr = np.clip(1 - (np.sqrt(d2) - np.sqrt(d1)) / (1.5 * K), 0, 1); mac = sf(rn.uniform(0, 1, (H, W)), 46 * K); mac = sm(.495, .512, mac); T = T * (1 - .30 * cr * mac)[..., None]
    T = np.clip(T, 0, 1); g = T @ np.array([.3, .59, .11]); T = g[..., None] + (T - g[..., None]) * 1.06; T = np.clip(T, 0, 1) ** .93 * np.array([1.05, .985, .86]); vi = 1 - .30 * sm(.62, 1.05, np.hypot((xx / W - .5) * 1.25, (yy / H - .46) * 1.15) * 1.5); return np.clip(T * vi[..., None] + np.array([.020, .012, .006]), 0, 1)
def piccola(a, w, h): b = oiio.ImageBuf(oiio.ImageSpec(a.shape[1], a.shape[0], 3, oiio.FLOAT)); b.set_pixels(oiio.ROI(0, a.shape[1], 0, a.shape[0], 0, 1, 0, 3), np.ascontiguousarray(a.astype(np.float32))); return np.clip(oiio.ImageBufAlgo.resize(b, filtername='lanczos3', roi=oiio.ROI(0, w, 0, h, 0, 1, 0, 3)).get_pixels(oiio.FLOAT).reshape(h, w, 3), 0, 1)
Q = np.concatenate([piccola(dipingi(x), 384, 512) for x in (S, R)], 1); M = np.ascontiguousarray(np.round(Q * 255).astype(np.uint8)); s = oiio.ImageSpec(M.shape[1], M.shape[0], 3, 'uint8'); f = oiio.ImageOutput.create(OUT); f.open(OUT, s); f.write_image(M); f.close(); print('FATTO', M.shape)
