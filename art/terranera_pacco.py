# The Volcano (course 98, game/terranera.js): from what Blender made to the one file the game reads, game/modelli/terranera.json. Same hands as the Gran Tour (art/giro_pacco.py)
#   python -I art/terranera_pacco.py <folder> <game/modelli/terranera.json>
# b/basalto_*.npz    the gorge of basalt pipes and its lava (art/blender/terranera_gola.py)
# s/<name>.npz      what has been sculpted: the chimneys of lava, the burnt trees (art/blender/terranera_rocce.py)
# c1/*.npz + spec_case.json, c2/forme_case.npz    the village of black stone: its photographed pieces and its shapes (art/blender/terranera.py)
import sys, os, json, glob, numpy as np, OpenImageIO as oiio
D, OUT = sys.argv[1:3]; QUI = os.path.dirname(os.path.abspath(__file__)); src = open(QUI + '/batteria_pacco.py', encoding='utf-8').read(); exec(src[src.index('b64 = lambda'):src.index('def leggi(')]); exec(src[src.index('def ordina('):src.index('def forma(')])
import base64, zlib
foto = []; PASSI = 8000; g = open(QUI + '/giro_pacco.py', encoding='utf-8').read(); exec(g[g.index('CASE, RETTI = {}, {}'):g.index("foglio('c1', 'c2', 'case')")].replace("'ardesia', 'doghe')", "'ardesia', 'doghe', 'lava', 'secco_n', 'calce_n', 'coppi_n', 'canne_n', 'maiolica')").replace("'erica_b', 'ginestra')", "'erica_b', 'ginestra', 'boug_a', 'boug_b')"))
if os.path.exists(D + '/c1/spec_case.json'): # (every shape has been made on its own: forme_<name>.npz)
    X = {}; [X.update(np.load(f, allow_pickle=True)) for f in sorted(glob.glob(D + '/c2/forme_*.npz')) if not f.endswith('forme_case.npz')]; np.savez(D + '/c2/forme_case.npz', **X); foglio('c1', 'c2', 'case')
exec(g[g.index("for f in sorted(glob.glob(D + '/b*/basalto_*.npz'))"):g.index('FRONDE = None')])
for f in sorted(glob.glob(D + '/s/*.npz')): # colours as square roots, then how much sky each point sees; aQ: how bright it burns, how far down the drop
    Z = np.load(f)
    for n in sorted({k.rsplit('_', 1)[0] for k in Z.files}):
        P, N, U, C, I = (Z[f'{n}_{a}'] for a in 'pNuci'); C = np.hstack([np.sqrt(np.clip(C[:, :3], 0, 1)), C[:, 3:]]); lo = P.min(0); s = float((P.max(0) - lo).max() / PASSI); assert U.min() >= 0 and U.max() < 7.95, (n, U.min(), U.max())
        riga = np.hstack([np.round((P - lo) / s), np.round(N / np.linalg.norm(N, axis=1, keepdims=True) * 127), np.round(U * (128, 64)) * (64, 128), np.round(np.clip(C, 0, 1) * 255) - 128]).astype(np.int64); riga, inv = np.unique(riga, axis=0, return_inverse=True); o, I = ordina(inv.ravel()[I.astype(np.int64)], len(riga)); riga = riga[o]
        CASE[n] = dict(n=len(riga), t=len(I), lo=[round(float(x), 5) for x in lo], s=s, p=colonne(riga[:, :3], 16), N=colonne(riga[:, 3:6], 8), u=colonne(riga[:, 6:8], 16), c=colonne(riga[:, 8:12], 8), i=indici(I))
s = json.dumps(dict(foto=[b64(open(D + '/' + f, 'rb').read()) for f in foto], case=CASE, retti=RETTI), separators=(',', ':')).encode(); open(OUT, 'wb').write(s); print('terranera', len(s) // 1024, 'KB, squeezed', len(zlib.compress(s, 6)) // 1024, ';', {k: (q['t'] // 3, '%d KB' % (len(json.dumps(q)) // 1024)) for k, q in CASE.items()})
