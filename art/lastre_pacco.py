# The slabs of ice: one file, game/modelli/lastre.json
#   python -I art/lastre_pacco.py <folder with lastre.npz and vene.png> <game/modelli/lastre.json>
# foto: [the veins inside the ice]; per size (14, 20, 28): orlo = the outline (x, z), centri = the middle and the half width of the six pieces, spessa = how thick; forme: the whole slab, then the six pieces, all on the same
# grid of steps (lo, s), so that they fit together: p points, N normals, a how far along the rim (the sides only), g light, break, kind of face, rim
import sys, os, json, base64, numpy as np, OpenImageIO as oiio
D, OUT = sys.argv[1:3]; QUI = os.path.dirname(os.path.abspath(__file__)); src = open(QUI + '/batteria_pacco.py', encoding='utf-8').read(); exec(src[src.index('b64 = lambda'):src.index('def leggi(')]); exec(src[src.index('def ordina('):src.index('def forma(')])
b = oiio.ImageBufAlgo.channels(oiio.ImageBuf(D + '/vene.png'), (0, 1, 2)); b.specmod().attribute('Compression', 'webp:80'); b.write(D + '/vene.webp'); print('vene', os.path.getsize(D + '/vene.webp') // 1024, 'KB')
Z = np.load(D + '/lastre.npz'); M = {}
for n in ('14', '20', '28'):
    P = Z[n + '_p']; lo = P.min(0) - .5; s = float((P.max(0) + .5 - lo).max() / 5000); F = []
    for k in [n] + [f'{n}_{i}' for i in range(6)]:
        P, N, U, G, I = (Z[f'{k}_{a}'] for a in 'pnugi'); a = np.where(G[:, 2] % 3 > 0, U[:, 0], 0); riga = np.hstack([np.round((P - lo) / s), np.round(N * 127), np.round(a * 200)[:, None], np.round(np.clip(G * (1, 1, 1 / 3, 1), 0, 1) * 255) - 128]).astype(np.int64); riga, inv = np.unique(riga, axis=0, return_inverse=True); o, I = ordina(inv.ravel()[I.ravel().astype(np.int64)], len(riga)); riga = riga[o]; assert riga.min() >= -128 and riga.max() < 65536
        F.append(dict(n=len(riga), t=len(I), p=colonne(riga[:, :3], 16), N=colonne(riga[:, 3:6], 8), a=colonne(riga[:, 6:7], 16), g=colonne(riga[:, 7:11], 8), i=indici(I)))
    M[n] = dict(lo=[round(float(x), 5) for x in lo], s=s, spessa=float(Z[n + '_spessa'][0]), orlo=[round(float(x), 2) for x in Z[n + '_orlo'].ravel()], centri=[[round(float(x), 2) for x in q] for q in Z[n + '_centri']], forme=F)
s = json.dumps(dict(foto=[b64(open(D + '/vene.webp', 'rb').read())], misure=M), separators=(',', ':')).encode(); open(OUT, 'wb').write(s); print('lastre', len(s) // 1024, 'KB', {k: [q['t'] // 3 for q in m['forme']] for k, m in M.items()})
