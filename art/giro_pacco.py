# The Gran Tour: from the sheet of the letters (five pictures taken in the game, the address, the postmark, the numbers) and from what Blender made, to the one file the game reads, game/modelli/giro.json
#   python -I art/giro_pacco.py <folder> <game/modelli/giro.json> [quality]
# In the folder: lettere.png (2048 x 2048) and the shapes: posta.npz (art/blender/giro_posta.py), rocce.npz (giro_rocce.py): <name>_p points, _N normals, _i triangles, and if there are _c colours with their shade
import sys, os, json, base64, zlib, numpy as np, OpenImageIO as oiio
D, OUT = sys.argv[1:3]; Q = int(sys.argv[3]) if len(sys.argv) > 3 else 82; QUI = os.path.dirname(os.path.abspath(__file__)); src = open(QUI + '/batteria_pacco.py', encoding='utf-8').read(); exec(src[src.index('b64 = lambda'):src.index('def leggi(')]); exec(src[src.index('def ordina('):src.index('def forma(')])
b = oiio.ImageBufAlgo.channels(oiio.ImageBuf(D + '/lettere.png'), (0, 1, 2)); b.specmod().attribute('Compression', f'webp:{Q}'); b.write(D + '/lettere.webp'); print('lettere', os.path.getsize(D + '/lettere.webp') // 1024, 'KB')
F = {}; foto = ['lettere.webp']; PASSI = 8000
for f in ('posta', 'rocce'):
    if not os.path.exists(f'{D}/{f}.npz'): continue
    Z = np.load(f'{D}/{f}.npz')
    for n in sorted({k.rsplit('_', 1)[0] for k in Z.files}):
        P, N, C, I = (Z[f'{n}_{a}'] for a in 'pNci'); lo = P.min(0); s = float((P.max(0) - lo).max() / PASSI); riga = np.hstack([np.round((P - lo) / s), np.round(N * 127), np.round(np.sqrt(np.clip(C, 0, 1)) * 255) - 128]).astype(np.int64); riga, inv = np.unique(riga, axis=0, return_inverse=True); o, I = ordina(inv.ravel()[I.astype(np.int64)], len(riga)); riga = riga[o]
        F[n] = dict(n=len(riga), t=len(I), lo=[round(float(x), 5) for x in lo], s=s, p=colonne(riga[:, :3], 16), N=colonne(riga[:, 3:6], 8), c=colonne(riga[:, 6:9], 8), i=indici(I))
s = json.dumps(dict(foto=[b64(open(D + '/' + f, 'rb').read()) for f in foto], forme=F), separators=(',', ':')).encode(); open(OUT, 'wb').write(s); print('giro', len(s) // 1024, 'KB;', {k: (q['t'] // 3, '%d KB' % (len(json.dumps(q)) // 1024)) for k, q in F.items()})
