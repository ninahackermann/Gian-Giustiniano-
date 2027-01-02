# What Blender sculpted with the distances, one sheet for all the shapes: from <folder>/<name>.npz and the two pictures beside it to the one file the game reads.
#   python -I art/cellula_pacco.py <folder> <name> <game/modelli/name.json>        (cellula: art/blender/cellula_forme.py; microbi: art/blender/microbi_forme.py)
# For each shape: how many points, how many corners, where it begins (lo), the size of a step (s), then points, normals, places on the sheet and, where there is one, the number of the part (c).
import sys, os, json, numpy as np
D, NOME, OUT = sys.argv[1:4]; QUI = os.path.dirname(os.path.abspath(__file__)); src = open(QUI + '/batteria_pacco.py', encoding='utf-8').read(); exec(src[src.index('b64 = lambda'):src.index('def leggi(')]); exec(src[src.index('def ordina('):src.index('def forma(')])
import base64, zlib
Z = np.load(f'{D}/{NOME}.npz'); F = {}
for nome in dict.fromkeys(k[:-2] for k in Z.files):
    P, N, U, I = (Z[f'{nome}_{a}'] for a in 'pNui'); o, I = ordina(I.astype(np.int64), len(P)); P, N, U = P[o], N[o], U[o]; lo = P.min(0); s = float((P.max(0) - lo).max() / 65000); assert U.min() >= 0 and U.max() <= 1.0001
    F[nome] = dict(n=len(P), t=int(I.size), lo=[round(float(x), 5) for x in lo], s=s, p=colonne(np.round((P - lo) / s), 16), N=colonne(np.round(N * 127), 8), u=colonne(np.round(U * 32768), 16), i=indici(I))
    if f'{nome}_t' in Z.files: F[nome]['c'] = colonne(np.round(Z[f'{nome}_t'][o]).astype(int).reshape(-1, 1), 8)
f = lambda p: b64(open(p, 'rb').read()); R = dict(foto=[f(f'{D}/{NOME}.webp'), f(f'{D}/{NOME}_n.webp')], forme=F); s = json.dumps(R, separators=(',', ':')).encode(); open(OUT, 'wb').write(s)
print(NOME, len(s) // 1024, 'KB; forme', {k: [q['n'], q['t'] // 3, len(json.dumps(q)) // 1024] for k, q in F.items()}, 'foto', [len(x) // 1024 for x in R['foto']])
