# The two giants that stand astride the road in Rome: from what Blender wrote (giganti.npz and the two pictures of art/blender/roma_giganti.py) to the one file the game reads, game/modelli/roma_giganti.json.
#   python -I art/giganti_pacco.py <folder> <game/modelli/roma_giganti.json>
# The wolf, the two chicks under her and the two plinths are one shape, drawn in one go; every point carries a number that says which part it is: 0 what stands still, 0…100 from the shoulders to the head,
# 0…-100 down the tail, 120 and 121 the two chicks (roma_vivo.js bends them).
import sys, os, json, math, numpy as np
D, OUT = sys.argv[1:3]; QUI = os.path.dirname(os.path.abspath(__file__)); src = open(QUI + '/batteria_pacco.py', encoding='utf-8').read(); exec(src[src.index('b64 = lambda'):src.index('def leggi(')]); exec(src[src.index('def ordina('):src.index('def forma(')])
import base64, zlib
Z = np.load(D + '/giganti.npz'); G = lambda n: [Z[f'{n}_{a}'] for a in 'pNuit']; PULLI = [(-14.3, 2.3, 2.3, -.35, .9, 120), (14.0, 2.3, 2.3, .40, .9, 121)] # where the chicks stand: x, y, z, turned by, size, number (the same in roma_vivo.js)
def unisci(L): P, N, U, I, T, n = [], [], [], [], [], 0; [(P.append(p), N.append(m), U.append(u), I.append(i + n), T.append(t), n := n + len(p)) for p, m, u, i, t in L]; return [np.concatenate(x) for x in (P, N, U, I, T)]
def pullo(x, y, z, a, k, t): p, m, u, i, _ = G('pullo'); R = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); return p @ R.T * k + (x, y, z), m @ R.T, u, i, np.full(len(p), t)
F = {}
for nome, L in (('lupa', [G('lupa'), *[pullo(*q) for q in PULLI], G('basi')]), ('bocca', [G('bocca')])):
    P, N, U, I, T = unisci(L); o, I = ordina(I.astype(np.int64), len(P)); P, N, U, T = P[o], N[o], U[o], T[o]; lo = P.min(0); s = float((P.max(0) - lo).max() / 65000); assert U.min() >= 0 and U.max() <= 1.0001
    F[nome] = dict(n=len(P), t=int(I.size), lo=[round(float(x), 5) for x in lo], s=s, p=colonne(np.round((P - lo) / s), 16), N=colonne(np.round(N * 127), 8), u=colonne(np.round(U * 32768), 16), i=indici(I))
    if nome == 'lupa': F[nome]['c'] = colonne(np.round(T).astype(int).reshape(-1, 1), 8)
f = lambda p: b64(open(p, 'rb').read()); R = dict(foto=[f(D + '/giganti.webp'), f(D + '/giganti_n.webp')], forme=F); s = json.dumps(R, separators=(',', ':')).encode(); open(OUT, 'wb').write(s)
print('giganti', len(s) // 1024, 'KB; forme', {k: [q['n'], q['t'] // 3, len(json.dumps(q)) // 1024] for k, q in F.items()}, 'foto', [len(x) // 1024 for x in R['foto']])
