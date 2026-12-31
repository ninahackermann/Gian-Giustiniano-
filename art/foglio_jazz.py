# Mette insieme il foglio dei palazzi del Jazz: la foto di giorno e la maschera dell'intonaco (art/blender/parigi_jazz.py) in una sola immagine. La trasparenza va da
# meta' (qui il colore resta quello della foto: vetrine, porte, cornici) a piena (qui e' intonaco, e il colore lo da' il gioco: palazzi.js). Mai sotto la meta',
# perche' i colori sotto una trasparenza piena si perderebbero.
# python -I art/foglio_jazz.py CARTELLA(giorno.webp maschera.png notte.webp) game/foto [qualita']
import sys, os, shutil, numpy as np, OpenImageIO as oiio
W, FUORI = sys.argv[1:3]; Q = int(sys.argv[3]) if len(sys.argv) > 3 else 86
g = oiio.ImageBuf(W + '/giorno.webp'); s = g.spec(); a = g.get_pixels(oiio.FLOAT)[..., :3]; m = oiio.ImageBuf(W + '/maschera.png').get_pixels(oiio.FLOAT)[..., 0]
if m.shape != a.shape[:2]: raise SystemExit('le due foto non hanno la stessa misura')
k = 4; al = .5 + np.round(np.clip(m, 0, 1) * k) / k * .5; print('intonaco', round(float((m > .5).mean()), 3), 'luce media', [round(float(q), 3) for q in (a[m > .95] ** 2.2).mean(0)])
r = oiio.ImageSpec(s.width, s.height, 4, 'uint8'); r.alpha_channel = 3; r.attribute('oiio:UnassociatedAlpha', 1); r.attribute('Compression', 'webp:%d' % Q)
o = oiio.ImageOutput.create('x.webp'); f = FUORI + '/facciate_jazz_giorno.webp'; o.open(f, r) or sys.exit(o.geterror()); o.write_image(np.dstack([a, al]).astype(np.float32)) or sys.exit(o.geterror()); o.close()
shutil.copyfile(W + '/notte.webp', FUORI + '/facciate_jazz_notte.webp'); print('RISULTATO', {n: os.path.getsize(FUORI + '/' + n) // 1024 for n in ('facciate_jazz_giorno.webp', 'facciate_jazz_notte.webp')}, 'KB')
b = oiio.ImageBuf(f); q = b.get_pixels(oiio.FLOAT); print(b.spec().nchannels, 'trasparenza', q[..., 3].min(), q[..., 3].max())
