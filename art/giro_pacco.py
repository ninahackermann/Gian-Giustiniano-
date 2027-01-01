# The Gran Tour: from the sheet of the letters (five pictures taken in the game, the address, the postmark, the numbers) and from what Blender made, to the one file the game reads, game/modelli/giro.json
#   python -I art/giro_pacco.py <folder> <game/modelli/giro.json> [quality]
# In the folder: lettere.png (2048 x 2048); if they are there, giro.npz, giro.webp and giro_n.webp (art/blender/giro.py)
import sys, os, json, base64, zlib, numpy as np, OpenImageIO as oiio
D, OUT = sys.argv[1:3]; Q = int(sys.argv[3]) if len(sys.argv) > 3 else 82; QUI = os.path.dirname(os.path.abspath(__file__)); src = open(QUI + '/batteria_pacco.py', encoding='utf-8').read(); exec(src[src.index('b64 = lambda'):src.index('def leggi(')]); exec(src[src.index('def ordina('):src.index('def forma(')])
b = oiio.ImageBufAlgo.channels(oiio.ImageBuf(D + '/lettere.png'), (0, 1, 2)); b.specmod().attribute('Compression', f'webp:{Q}'); b.write(D + '/lettere.webp'); print('lettere', os.path.getsize(D + '/lettere.webp') // 1024, 'KB')
F = {}; foto = ['lettere.webp']
if os.path.exists(D + '/giro.npz'):
    Z = np.load(D + '/giro.npz'); foto += ['giro.webp', 'giro_n.webp']
    for n in sorted({k.rsplit('_', 1)[0] for k in Z.files}):
        P, N, U, I = (Z[f'{n}_{a}'] for a in 'pNui'); o, I = ordina(I.astype(np.int64), len(P)); P, N, U = P[o], N[o], U[o]; lo = P.min(0); s = float((P.max(0) - lo).max() / 65000)
        F[n] = dict(n=len(P), t=len(I), lo=[round(float(x), 5) for x in lo], s=s, p=colonne(np.round((P - lo) / s), 16), N=colonne(np.round(N * 127), 8), u=colonne(np.round(U * 32768), 16), i=indici(I))
s = json.dumps(dict(foto=[b64(open(D + '/' + f, 'rb').read()) for f in foto], forme=F), separators=(',', ':')).encode(); open(OUT, 'wb').write(s); print('giro', len(s) // 1024, 'KB;', {k: q['t'] // 3 for k, q in F.items()})
