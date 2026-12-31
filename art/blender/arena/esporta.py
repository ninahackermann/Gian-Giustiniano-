# (run by arena.py) writes the arena for the game: pieces cut like slices round the middle, so that only what is in view is drawn; then the kinds of towers and where they stand
def leviga(L, d): # the noise of the light goes: every point looks at its neighbours on the same sheet
    F = d[5]; n = len(L); 
    for _ in range(2):
        S = L * 2.; W_ = np.full(n, 2.)
        for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)): np.add.at(S, F[:, a], L[F[:, b]]); np.add.at(S, F[:, b], L[F[:, a]]); np.add.at(W_, F[:, a], 1); np.add.at(W_, F[:, b], 1)
        L = S / W_[:, None]
    return L
LMAX = 9.; testa = {'pezzi': [], 'torri': [], 'aloni': [], 'ist': IST, 'fiamme': [[round(float(q), 2) for q in f] for f in FIAMME], 'lmax': LMAX}; dati = bytearray()
def pari():
    while len(dati) % 4: dati.append(0)
# F: the little squares to write. For each point: place (3 x int16) and seed, normal (3 x int8) and material, picture place (2 x int16, 1/16 m), light and colour (4 x uint8 each)
UVK = np.ones((11, 2)); UVK[MURO] = (16, 16); UVK[ARCATA] = (16, 64); UVK[CERA] = (32, 8) # finer places where the pictures need them (the game divides again)
def scrivi(d, L, F, nome):
    V, N, U, M, C, _ = d; U = U * UVK[M]; q = np.unique(F); r = np.full(len(V), -1); r[q] = np.arange(len(q)); f = r[F]; ix = np.concatenate([f[:, [0, 1, 2]], f[:, [0, 2, 3]]]); a = V[q]; e = np.linalg.norm(np.cross(a[ix[:, 1]] - a[ix[:, 0]], a[ix[:, 2]] - a[ix[:, 0]]), axis=1); ix = ix[e > 1e-7]; c = (a.min(0) + a.max(0)) / 2; k = max(np.abs(a - c).max(), 1e-3); assert len(q) < 65536, (nome, len(q))
    pari(); da = len(dati); dati.extend(np.concatenate([np.round((a - c) / k * 32767), np.zeros((len(q), 1))], 1).astype('<i2').tobytes()); dati.extend(np.concatenate([np.round(N[q] * 127), M[q][:, None]], 1).astype('i1').tobytes()); dati.extend(np.clip(np.round(U[q] * 16), -32767, 32767).astype('<i2').tobytes())
    l = np.sqrt(np.clip(L[q] / LMAX, 0, 1)); dati.extend(np.concatenate([np.round(l * 255), np.zeros((len(q), 1))], 1).astype('u1').tobytes()); dati.extend(np.concatenate([np.round(np.clip(C[q], 0, 1) * 255), np.zeros((len(q), 1))], 1).astype('u1').tobytes()); dati.extend(ix.astype('<u2').tobytes())
    return {'nome': nome, 'n': int(len(q)), 'i': int(ix.size), 'c': [round(float(x), 3) for x in c], 'k': round(float(k), 4), 'da': da}
def fetta_(V, F): ce = V[F].mean(1); an = np.arctan2(ce[:, 2] - CZ, ce[:, 0] - CX); return np.floor((an + math.pi) / (2 * math.pi) * 10).astype(int) % 10, np.hypot(ce[:, 0] - CX, ce[:, 2] - CZ)
La = leviga(La, da); F_ = da[5]; asf = da[3] == ASF; mx_ = La[asf].max(1); La[asf] *= (np.where(mx_ < .55, mx_, .55 + .75 * (1 - np.exp(-(mx_ - .55) / 1.6))) / np.maximum(mx_, 1e-4))[:, None] # (the road stays dark and readable under the arches of light)
fe, ra = fetta_(da[0], F_); str_ = da[3][F_[:, 0]] == ASF; gr = np.where(ra < R2 + 1.6, 0, np.where(ra < R1 + 1.6, 100, 200) + fe) + 1000 * str_
for g in np.unique(gr): testa['pezzi'].append(scrivi(da, La, F_[gr == g], ('s' if g >= 1000 else 'a') + str(g % 1000)))
for (o, d), l in zip(obT, LT): testa['torri'].append(scrivi(d, leviga(l, d), d[5], 't'))
dh = H.fine(); fe, ra = fetta_(dh[0], dh[5])
for g in range(10): testa['aloni'].append(scrivi(dh, np.zeros((len(dh[0]), 3)), dh[5][fe == g], f'h{g}'))
h = json.dumps(testa, separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4); open(OUT, 'wb').write(struct.pack('<I', len(h)) + h + bytes(dati)); print('scritto', OUT, round((len(h) + len(dati)) / 1024), 'KB', 'pezzi', len(testa['pezzi']), sum(p['n'] for p in testa['pezzi']), 'aloni', sum(p['n'] for p in testa['aloni']), 'torri', [p['n'] for p in testa['torri']])
