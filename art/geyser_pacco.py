# The hill of the geysers of the island: from what Blender wrote (geyser.npz and the two pictures of art/blender/geyser.py) to the one file the game reads, game/modelli/geyser.json.
# With them goes the foam of the great wave (art/onda.py).
#   python -I art/geyser_pacco.py <folder> <game/modelli/geyser.json>
import sys, os, json, base64, zlib, numpy as np
D, OUT = sys.argv[1:3]; QUI = os.path.dirname(os.path.abspath(__file__)); src = open(QUI + '/batteria_pacco.py', encoding='utf-8').read(); exec(src[src.index('b64 = lambda'):src.index('def leggi(')]); exec(src[src.index('def ordina('):src.index('def forma(')])
Z = np.load(D + '/geyser.npz'); F = {}
for n in sorted({k.rsplit('_', 1)[0] for k in Z.files}):
    P, N, U, I = (Z[f'{n}_{a}'] for a in 'pNui'); o, I = ordina(I.astype(np.int64), len(P)); P, N, U = P[o], N[o], U[o]; lo = P.min(0); s = float((P.max(0) - lo).max() / 65000)
    F[n] = dict(n=len(P), t=len(I), lo=[round(float(x), 5) for x in lo], s=s, p=colonne(np.round((P - lo) / s), 16), N=colonne(np.round(N * 127), 8), u=colonne(np.round(U * 32768), 16), i=indici(I))
f = lambda p: b64(open(p, 'rb').read()); s = json.dumps(dict(foto=[f(D + '/geyser.webp'), f(D + '/geyser_n.webp'), f(D + '/schiuma.webp')], forme=F), separators=(',', ':')).encode(); open(OUT, 'wb').write(s); print('geyser', len(s) // 1024, 'KB;', {k: q['t'] // 3 for k, q in F.items()})
