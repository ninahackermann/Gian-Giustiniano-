#!/usr/bin/env python3
"""terreno.py [valle.js originale] [valle.js nuovo] [rotta.json]

The decimated mesh of the valley is right only near the river: far from it it was off by up to 130 m from the height map the pictures (normals,
materials) were baked from, so trees hung in the air and the crests were flat. This keeps the mesh where it is right and leaves the rest to a grid
that the game (planata.js, griglia) builds from the height map:
 h.d      the heights, with the rim brought onto the far mountains and, where the grid is coarse, exactly on its triangles
 g.salta  one bit for each cell of the map: the mesh is there, no grid
 g.fine   one bit for each block of 8 x 8 cells: cells of 5 m instead of 10
"""
import sys, json, base64, re
import numpy as np
SRC, DST, ROTTA = sys.argv[1], sys.argv[2], sys.argv[3]
t = open(SRC).read(); testa, corpo = t.split('export default ', 1); d = json.loads(corpo.strip().rstrip(';'))
u16 = lambda s: np.frombuffer(base64.b64decode(s), np.uint16)
def mesh(m):
    p = u16(m['p']).reshape(-1, 3) / 65535.0; lo, hi = np.array(m['min']), np.array(m['max']); I = np.frombuffer(base64.b64decode(m['i']), np.uint32 if m.get('w') else np.uint16)
    return lo + (hi - lo) * p, I.reshape(-1, 3).astype(int)
n, x0, z0, lato = d['h']['n'], d['x0'], d['z0'], d['lato']; st = lato / (n - 1)
Q = d['h']['lo'] + (d['h']['hi'] - d['h']['lo']) / 65535 * u16(d['h']['d']).reshape(n, n).astype(float)
def raster(P, I):
    R = np.full((n, n), np.nan); G = np.c_[(P[:, 0] - x0) / st, (P[:, 2] - z0) / st, P[:, 1]]
    for a, b, c in I:
        A, B, C = G[a], G[b], G[c]; D = (B[1] - C[1]) * (A[0] - C[0]) + (C[0] - B[0]) * (A[1] - C[1])
        if abs(D) < 1e-9: continue
        i0, i1 = int(np.ceil(max(0, min(A[0], B[0], C[0]) - 1e-3))), int(np.floor(min(n - 1, max(A[0], B[0], C[0]) + 1e-3))); j0, j1 = int(np.ceil(max(0, min(A[1], B[1], C[1]) - 1e-3))), int(np.floor(min(n - 1, max(A[1], B[1], C[1]) + 1e-3)))
        if i1 < i0 or j1 < j0: continue
        x, z = np.meshgrid(np.arange(i0, i1 + 1), np.arange(j0, j1 + 1)); u = ((B[1] - C[1]) * (x - C[0]) + (C[0] - B[0]) * (z - C[1])) / D; v = ((C[1] - A[1]) * (x - C[0]) + (A[0] - C[0]) * (z - C[1])) / D
        ok = (u >= -1e-3) & (v >= -1e-3) & (u + v <= 1.001); y = u * A[2] + v * B[2] + (1 - u - v) * C[2]; w = R[j0:j1 + 1, i0:i1 + 1]; w[ok] = np.fmax(w[ok], y[ok])
    return R
P, I = mesh(d['terra']); M, MI = mesh(d['monti']); R = raster(P, I)
# the rim of the valley meets the far mountains
RM = raster(M, MI); lati = [RM[0], RM[-1], RM[:, 0], RM[:, -1]]
for k in range(4):
    v = lati[k]; ok = ~np.isnan(v); lati[k] = np.interp(np.arange(n), np.arange(n)[ok], v[ok])
bordo = [Q[0], Q[-1], Q[:, 0], Q[:, -1]]; D = [lati[k] - bordo[k] for k in range(4)]; jj, ii = np.mgrid[0:n, 0:n]; dist = np.stack([jj, n - 1 - jj, ii, n - 1 - ii]) * st
q = np.clip(1 - dist / 110, 0, 1); q = q * q * (3 - 2 * q); w = q / (dist + 1); corr = np.stack([np.broadcast_to(D[0], (n, n)), np.broadcast_to(D[1], (n, n)), np.broadcast_to(D[2][:, None], (n, n)), np.broadcast_to(D[3][:, None], (n, n))])
tot = w.sum(0); Q = Q + np.where(tot > 0, (w * corr).sum(0) / np.where(tot > 0, tot, 1), 0) * q.max(0); print('bordo: correzione media %.1f m, massima %.1f' % (np.abs(np.concatenate(D)).mean(), np.abs(np.concatenate(D)).max()))
# where the mesh is right: one connected area along the river
def allarga(m, k):
    for _ in range(k): m = m | np.pad(m, 1)[2:, 1:-1] | np.pad(m, 1)[:-2, 1:-1] | np.pad(m, 1)[1:-1, 2:] | np.pad(m, 1)[1:-1, :-2]
    return m
stringi = lambda m, k: ~allarga(~m, k)
buono = np.abs(np.nan_to_num(R, nan=1e9) - Q) < 1.6; buono = stringi(allarga(buono, 1), 1); aperto = allarga(stringi(buono, 4), 4) & buono
V = np.array(json.load(open(ROTTA))); vi = np.clip(((V - [x0, z0]) / st).round().astype(int), 0, n - 1); seme = np.zeros((n, n), bool); seme[vi[:, 1], vi[:, 0]] = True; area = seme & aperto
while True:
    a = allarga(area, 1) & aperto
    if (a == area).all(): break
    area = a
print('area dove il modello è giusto: %.2f km2 su %.2f' % (area.sum() * st * st / 1e6, lato * lato / 1e6))
g = np.clip(((P[:, [0, 2]] - [x0, z0]) / st).round().astype(int), 0, n - 1); dentro = area[g[:, 1], g[:, 0]]; T = I[dentro[I].all(1)]; usati = np.unique(T); mappa = np.zeros(len(P), int); mappa[usati] = np.arange(len(usati)); P2, T2 = P[usati], mappa[T]
print('modello: triangoli', len(I), '->', len(T2), 'vertici', len(P2)); assert len(P2) < 65536
# no grid only where the triangles that are left really cover the ground, three cells inside their edge
salta = stringi(area & ~np.isnan(raster(P2, T2)), 3); cella = salta[:-1, :-1] & salta[1:, :-1] & salta[:-1, 1:] & salta[1:, 1:]
# fine blocks near the course and along the seam
nb = (n - 1 + 7) // 8; lon = np.full((n, n), 1e9)
for x, z in V: lon = np.minimum(lon, np.hypot(ii * st + x0 - x, jj * st + z0 - z))
bordino = area & ~salta; fine = np.zeros((nb, nb), bool)
for b in range(nb):
    for a in range(nb): s = np.s_[b * 8:min(n, b * 8 + 9), a * 8:min(n, a * 8 + 9)]; fine[b, a] = (lon[s].min() < 130) or bordino[s].any() or area[s].any()
fine[-1, :] = True; fine[:, -1] = True # the last blocks are shorter: always whole
# on the coarse blocks the odd nodes lie on the triangles that are drawn
for b in range(nb):
    for a in range(nb):
        if fine[b, a]: continue
        j0, i0 = b * 8, a * 8
        for j in range(j0, j0 + 9):
            for i in range(i0, i0 + 9):
                if (i - i0) % 2 and not (j - j0) % 2: Q[j, i] = (Q[j, i - 1] + Q[j, i + 1]) / 2
                elif (j - j0) % 2 and not (i - i0) % 2: Q[j, i] = (Q[j - 1, i] + Q[j + 1, i]) / 2
        for j in range(j0 + 1, j0 + 9, 2):
            for i in range(i0 + 1, i0 + 9, 2):
                p, q2, r, s2 = Q[j - 1, i - 1], Q[j + 1, i + 1], Q[j - 1, i + 1], Q[j + 1, i - 1]; Q[j, i] = (p + q2) / 2 if abs(p - q2) <= abs(r - s2) else (r + s2) / 2
celle = (fine.repeat(8, 0).repeat(8, 1)[:n - 1, :n - 1] & ~cella).sum() + (~fine).sum() * 16; print('griglia: triangoli', celle * 2, 'blocchi fini', fine.sum(), 'su', nb * nb)
b64 = lambda a: base64.b64encode(a.tobytes()).decode(); bit = lambda m: base64.b64encode(np.packbits(m.ravel(), bitorder='little').tobytes()).decode()
lo, hi = P2.min(0), P2.max(0); d['terra'] = dict(min=[round(float(v), 3) for v in lo], max=[round(float(v), 3) for v in hi], nv=len(P2), p=b64(np.round((P2 - lo) / (hi - lo) * 65535).astype(np.uint16)), i=b64(T2.astype(np.uint16)), w=0)
lo, hi = float(Q.min()), float(Q.max()); d['h'] = dict(n=n, lo=lo, hi=hi, d=b64(np.round((Q - lo) / (hi - lo) * 65535).astype(np.uint16))); d['g'] = dict(salta=bit(cella), fine=bit(fine))
testa = '// generato in Blender (art/blender/planata/valle.py), poi passato da art/blender/planata/terreno.py: non modificare a mano\n'
open(DST, 'w').write(testa + 'export default ' + json.dumps(d, separators=(',', ':')) + ';\n'); print('scritto', DST, len(open(DST).read()))
