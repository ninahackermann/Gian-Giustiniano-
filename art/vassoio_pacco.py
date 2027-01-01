# «Il vassoio» (course 203): everything in one file, game/modelli/vassoio.json
#   python -I art/vassoio_pacco.py <folder> <game/modelli/vassoio.json>
# In the folder: v1/*.npz the photographed pieces and v1/forme_case.npz the shapes (art/blender/vassoio.py), p/piuma.png and p/ghirlanda.png (art/vassoio_piume.py), caffe/fascia.png and caffe/giro.png (art/blender/caffe.py)
# foto: [the sheet of the sweets, its relief, the feather of the tray, the medal, the garland of the cup, the cafe' as one sees it, the whole cafe' small, for what reflects it]
import sys, os, json, base64, numpy as np, OpenImageIO as oiio
D, OUT = sys.argv[1:3]; QUI = os.path.dirname(os.path.abspath(__file__)); src = open(QUI + '/batteria_pacco.py', encoding='utf-8').read(); exec(src[src.index('b64 = lambda'):src.index('def leggi(')]); exec(src[src.index('def ordina('):src.index('def forma(')])
foto = []; PASSI = 6000; cod = lambda l: np.where(l <= .0031308, l * 12.92, 1.055 * np.maximum(l, 1e-9) ** (1 / 2.4) - .055)
def scrivi(nome, A, q): b = oiio.ImageBuf(oiio.ImageSpec(A.shape[1], A.shape[0], A.shape[2], oiio.UINT8)); b.set_pixels(oiio.ROI(0, A.shape[1], 0, A.shape[0], 0, 1, 0, A.shape[2]), np.ascontiguousarray(np.clip(A, 0, 1).astype(np.float32))); b.specmod().attribute('Compression', f'webp:{q}'); assert b.write(f'{D}/{nome}'), b.geterror(); foto.append(nome); print(nome, A.shape, os.path.getsize(f'{D}/{nome}') // 1024, 'KB')
leggi = lambda f: oiio.ImageBuf(f'{D}/{f}').get_pixels(oiio.FLOAT)[..., :3]
def largo(A, w, h): b = oiio.ImageBuf(oiio.ImageSpec(A.shape[1], A.shape[0], A.shape[2], oiio.FLOAT)); b.set_pixels(oiio.ROI(0, A.shape[1], 0, A.shape[0], 0, 1, 0, A.shape[2]), np.ascontiguousarray(A.astype(np.float32))); return oiio.ImageBufAlgo.resize(b, '', 0, oiio.ROI(0, w, 0, h, 0, 1, 0, A.shape[2])).get_pixels(oiio.FLOAT)
# the sheet of the sweets
SP = json.load(open(f'{D}/v1/spec_case.json'))['toppe']; G = 6; W = 1024; POS = {}; x = y = alto = 0; pezzi = []; med = None
for n, (w, h, d) in sorted(SP.items(), key=lambda q: -round(q[1][1] * q[1][2])):
    z = np.load(f'{D}/v1/{n}.npz'); al = z['al']; c = z['col'] * (.20 + .80 * np.clip(z['ao'], 0, 1))[..., None]; no = z['n'].copy(); hh, ww = al.shape
    if n == 'medaglia': l = z['col'][..., 0]; oro = (l > .70) | (l < .40); ombra = np.clip(1 - z['ao'] * np.where(oro, np.clip(l / .80, 0, 1), np.clip(l / .62, 0, 1.1)) ** .8, 0, 1); med = np.concatenate([np.clip(no[..., :2] * .5 + .5, 0, 1), np.where(oro, .55 + .45 * ombra, .45 * ombra)[..., None]], -1); med[al < .5] = (.5, .5, 0); continue # (the third number: how dark; over a half it is the bird, which is golden)
    if al.min() < .5: pieno = al > .5; c[~pieno] = c[pieno].mean(0); no[~pieno] = (0, 0, 1)
    if x + ww + 2 * G > W: x, y, alto = 0, y + alto, 0
    a = np.pad(np.concatenate([cod(np.clip(c, 0, 1)), np.clip(no[..., :2] * .5 + .5, 0, 1), np.clip(z['ao'], 0, 1)[..., None]], -1), ((G, G), (G, G), (0, 0)), 'wrap' if n == 'cialda_t' else 'edge'); pezzi.append((x, y, a)); POS[n] = (x + G, y + G, h, d); x += ww + 2 * G; alto = max(alto, hh + 2 * G)
H = int(np.ceil((y + alto) / 64) * 64); FO = np.zeros((H, W, 6), np.float32); FO[..., 3:5] = .5
for x, y, a in pezzi: FO[y:y + a.shape[0], x:x + a.shape[1]] = a
scrivi('dolci.webp', FO[..., :3], 88); scrivi('dolci_d.webp', FO[..., 3:], 88)
t = largo(leggi('p/piuma.png'), 512, 1024); scrivi('piuma.webp', np.concatenate([np.roll(t, 256, 1), t], 0), 86) # two rings, the second half a step aside (the first is the lower half)
scrivi('medaglia.webp', med, 88); scrivi('ghirlanda.webp', leggi('p/ghirlanda.png'), 90); scrivi('fascia.webp', leggi('caffe/fascia.png'), 94); scrivi('giro.webp', leggi('caffe/giro.png'), 88)
Z = np.load(f'{D}/v1/forme_case.npz', allow_pickle=True); CASE = {}
for n in sorted({k.rsplit('.', 1)[0] for k in Z.files}):
    P, N, UV, C, K, I, J, O, V = (Z[f'{n}.{k}'] for k in ('P', 'N', 'UV', 'C', 'K', 'I', 'J', 'O', 'W')); q = np.array([POS[k] for k in K], float); u = np.stack([(q[:, 0] + UV[:, 0] * q[:, 3]) / W, 1 - (q[:, 1] + (q[:, 2] - UV[:, 1]) * q[:, 3]) / H], 1); assert u.min() >= 0 and u.max() <= 1, (n, u.min(), u.max()); I = np.concatenate([I, O, J]); lo = P.min(0); s = float((P.max(0) - lo).max() / PASSI)
    riga = np.hstack([np.round((P - lo) / s), np.round(N * 127), np.round(u * 8192), np.round(np.sqrt(np.clip(C, 0, 1)) * 255) - 128, V[:, None].astype(float) - 128]).astype(np.int64); riga, inv = np.unique(riga, axis=0, return_inverse=True); o, I = ordina(inv.ravel()[I.astype(np.int64)], len(riga)); riga = riga[o]
    CASE[n] = dict(n=len(riga), t=len(I), lo=[round(float(x), 5) for x in lo], s=s, p=colonne(riga[:, :3], 16), N=colonne(riga[:, 3:6], 8), u=colonne(riga[:, 6:8], 16), c=colonne(riga[:, 8:12], 8), i=indici(I))
s = json.dumps(dict(foto=[b64(open(f'{D}/{f}', 'rb').read()) for f in foto], forme=CASE), separators=(',', ':')).encode(); open(OUT, 'wb').write(s); print('vassoio', len(s) // 1024, 'KB;', {k: (q['t'] // 3, '%d KB' % (len(json.dumps(q)) // 1024)) for k, q in CASE.items()})
