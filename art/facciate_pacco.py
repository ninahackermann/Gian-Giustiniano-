# One sheet for all the houses of a course (the city that folds, the streets of Rome): from the photographs of Blender (facciate.py) to one light file, game/modelli/<name>.json:
# the sheet of the colours (with the shade already in it), the sheet of the data at half size (R, G which way the surface looks, B the glass that shines in the evening, A which window
# it is), and the few numbers the game needs to build the light houses (game/facciate.js).
#   python -I art/facciate_pacco.py <folder of the photographs> <game/modelli/name.json> [quality 84] [tinte]
# tinte: where there is plaster is written in the alpha of the sheet (1 = no, .5 = yes), so that every house can have a colour of its own and its stones stay stones; the plaster gets soft clouds
import sys, json, base64, os, zlib, numpy as np, OpenImageIO as oiio
D, OUT = sys.argv[1:3]; QU = int(sys.argv[3]) if len(sys.argv) > 3 else 84; TIN = len(sys.argv) > 4 and sys.argv[4] == 'tinte'; L, M = 2048, 36; SP = json.load(open(os.path.join(D, 'spec.json'))); G = 8
if os.path.exists(os.path.join(D, 'spec_arredi.json')): SP['toppe'].update(json.load(open(os.path.join(D, 'spec_arredi.json')))['toppe'])
cod = lambda l: np.where(l <= .0031308, l * 12.92, 1.055 * np.maximum(l, 1e-9) ** (1 / 2.4) - .055)
COL = np.zeros((L, L, 4), np.float32); COL[..., :3] = .5; COL[..., 3] = 1; DAT = np.zeros((L, L, 4), np.float32); DAT[..., :2] = .5
def liscia(a, n=1): # the grain of the shade goes away, the edges stay
    for _ in range(n): p = np.pad(a, 1, 'edge'); a = (p[1:-1, 1:-1] * 4 + p[:-2, 1:-1] * 2 + p[2:, 1:-1] * 2 + p[1:-1, :-2] * 2 + p[1:-1, 2:] * 2 + p[:-2, :-2] + p[2:, 2:] + p[:-2, 2:] + p[2:, :-2]) / 16
    return a
def metti(x, y, col, ao, n, luce, al=None, ids=None, giro=True, k=.80): # a picture in its place, with a margin all round (giro: it goes on by itself from right to left)
    c = np.clip(col * (1 - k + k * np.clip(liscia(ao, 2), 0, 1))[..., None], 0, 1); w, h = col.shape[1], col.shape[0]; d = np.zeros((h, w, 4), np.float32); nn = n / np.maximum(1e-6, np.linalg.norm(n, axis=-1, keepdims=True)); d[..., 0] = nn[..., 0] * .5 + .5; d[..., 1] = nn[..., 1] * .5 + .5; d[..., 2] = np.clip(luce, 0, 1); d[..., 3] = 0 if ids is None else ids
    if al is None: vuoto = ao < -1
    c = np.concatenate([c, np.ones((h, w, 1)) if al is None else al[..., None]], -1)
    P = lambda a: np.pad(np.pad(a, ((0, 0), (G, G), (0, 0)), 'wrap' if giro else 'edge'), ((G, G), (0, 0), (0, 0)), 'edge')
    assert x + w + 2 * G <= L and y + h + 2 * G <= L, (x, y, w, h); COL[y:y + h + 2 * G, x:x + w + 2 * G] = P(c); DAT[y:y + h + 2 * G, x:x + w + 2 * G] = P(d); return x + G, y + G
def intonaco(c, muro): # how much of each dot is the plaster of the wall: the same hue, more or less the same brightness
    w = np.array(muro, float); k = (c * w).sum(-1) / (w @ w); d = np.linalg.norm(c - k[..., None] * w, axis=-1) / np.maximum(1e-3, k * np.linalg.norm(w)); f = lambda a, b, x: np.clip((x - a) / (b - a), 0, 1); return (f(.14, .05, d) * f(.45, .62, k) * f(1.55, 1.3, k)).astype(np.float32)
def nuvole(h, w, seme=4): # clouds of old plaster, which go on by themselves from right to left
    y, x = np.mgrid[0:h, 0:w]; g = np.random.default_rng(seme); s = np.zeros((h, w))
    for a in (1, 1, 2, 2, 3, 4, 5, 7): s += np.sin(2 * np.pi * a * x / w + y * g.uniform(.3, 1.6) * a * 2 * np.pi / 288 + g.uniform(0, 6.3)) * np.cos(y * g.uniform(.5, 1.5) * a * 2 * np.pi / 288 + g.uniform(0, 6.3)) / a ** .6
    return s / s.std()
larga = 8 * M + 2 * G; NC = len(SP['case']); col = [0] * NC + ([0] if L - NC * larga > 120 else []); cx = [i * larga for i in range(len(col))]; cw = [larga] * NC + [L - NC * larga] * (len(col) - NC); R = dict(case={}, toppe={}, M=M, L=L, **(dict(tinte=1) if TIN else {})); lon, alti = {0: 0}, {}
for i, (n, q) in enumerate(SP['case'].items()):
    z = np.load(os.path.join(D, n + '.npz')); y0, y1 = q.pop('foto'); H = z['A_col'].shape[0]; yy = y1 - (np.arange(H) + .5) / M; f = {k: z['A_' + k] for k in ('col', 'ao', 'n', 'luce')}; fb = {k: z['B_' + k] for k in ('col', 'ao', 'n', 'luce')}; va, vb = z['A_al'], z['B_al']
    for w_, a_ in ((f, va), (fb, vb)): buio = a_ < .5; w_['col'] = np.where(buio[..., None], np.array(q['chiaro']) * .30, w_['col']); w_['ao'] = np.where(buio, 1, w_['ao']); w_['n'] = np.where(buio[..., None], [0, 0, 1], w_['n']) # the dark between the blocks of a cornice: never black
    for k in ('col', 'ao', 'n', 'luce'): # where there is no wall behind what stands out, the picture of the whole is used
        m = va < .5; f[k] = np.where(m[..., None] if f[k].ndim == 3 else m, fb[k], f[k])
    ma = mb = None
    if TIN: nu = 1 + .035 * np.clip(nuvole(H, 8 * M, i + 3), -2, 2); ma, mb = (intonaco(w_['col'], q['muro']) for w_ in (f, fb)); [w_.__setitem__('col', w_['col'] * (1 + m_ * (nu - 1))[..., None]) for w_, m_ in ((f, ma), (fb, mb))]; ma, mb = 1 - .5 * ma, 1 - .5 * mb
    ids = np.zeros((H, 8 * M), np.float32); aperture = sorted({round((a + b) / 2, 2) for _, _, a, b, _, _ in q['F']} | {round((e[3] + e[4]) / 2, 2) for e in q['E'] if e[0] == 'd'} | {round((e[3] + e[4]) / 2, 2) for e in q['E'] if e[0] == 'v'}); tagli = [(a + b) / 2 for a, b in zip(aperture, aperture[1:])]; piano = np.searchsorted(tagli, yy) # which floor every row of dots belongs to
    for b in (0, 1): ids[:, b * 4 * M:(b + 1) * 4 * M] = ((piano * 2 + b + 1) / 255)[:, None]
    px, py = metti(cx[i], col[i], f['col'], f['ao'], f['n'], f['luce'], al=ma, ids=ids); col[i] += H + 2 * G; q.update(px=px, py=py, su=round(y1, 4)); rr = []
    for a, b in q['righe']:
        a, b = max(a, y0), min(b, y1); r0, r1 = int((y1 - b) * M), int(np.ceil((y1 - a) * M)); _, y_ = metti(cx[i], col[i] - G, *(fb[k][r0:r1] for k in ('col', 'ao', 'n', 'luce')), al=mb[r0:r1] if TIN else None, ids=ids[r0:r1]); col[i] += r1 - r0 + G; rr.append([round(a, 3), round(b, 3), y_, round(y1 - r0 / M, 4)])
    q['righe'] = rr
    if 'sotto' in q: s = {k: z['S_' + k] for k in ('col', 'ao', 'n', 'luce')}; _, y_ = metti(cx[i], col[i], *(s[k] for k in ('col', 'ao', 'n', 'luce'))); col[i] += s['ao'].shape[0] + 2 * G; q['sotto'] = [*q['sotto'], y_]
    if 'cantone' in q: pass
    R['case'][n] = q
    if len(col) > NC: # the whole front, small (12 dots a metre), for when the house is far: two of them side by side in the last column
        h3 = H // 3 * 3; r3 = lambda a: a[:h3].reshape(h3 // 3, 3, 8 * M // 3, 3, *a.shape[2:]).mean((1, 3)); px, py = metti(cx[NC] + 112 * (i % 2), lon[i // 2], *(r3(fb[k]) for k in ('col', 'ao', 'n', 'luce')), al=r3(mb) if TIN else None, ids=ids[1:h3:3, 1::3]); q['lontano'] = [px, py]; alti[i // 2] = max(alti.get(i // 2, 0), h3 // 3 + 2 * G); lon[i // 2 + 1] = lon[i // 2] + alti[i // 2]; col[NC] = lon[i // 2 + 1]
print('columns used', col)
for n, (w, h, d) in sorted(SP['toppe'].items(), key=lambda t: -t[1][1] * t[1][2]):
    z = np.load(os.path.join(D, n + '.npz')); H, W = z['ao'].shape; j = min((j for j in range(len(col)) if cw[j] >= W + 2 * G and col[j] + H + 2 * G <= L), key=lambda j: (cw[j], col[j])); al = z['al']; buchi = al.min() < .5; c = z['col'].copy()
    if n == 'globo': z = {**z, 'luce': np.ones_like(z['ao'])}
    if buchi: pieno = al > .5; c[~pieno] = c[pieno].mean(0)
    if TIN and n == 'fianco': al = 1 - .5 * intonaco(c, [.84, .82, .80]); buchi = True
    px, py = metti(cx[j], col[j], c, np.where(al > (.45 if TIN else .5), z['ao'], 1), np.where((al > (.45 if TIN else .5))[..., None], z['n'], [0, 0, 1]), z['luce'], al if buchi else None, giro=not buchi); col[j] += H + 2 * G; R['toppe'][n] = [px, py, w, h, d]
print('with the patches', col)
# the shapes of the furniture: their places on the sheet are known only now
if os.path.exists(os.path.join(D, 'forme_arredi.npz')):
    Z = np.load(os.path.join(D, 'forme_arredi.npz')); R['forme'] = {}; b64 = lambda a: base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
    for n in sorted({k.rsplit('.', 1)[0] for k in Z.files}):
        P, N, UV, C, K, I, J, O = (Z[f'{n}.{k}'] for k in ('P', 'N', 'UV', 'C', 'K', 'I', 'J', 'O')); T = np.array([R['toppe'][k] for k in K], float); u = (T[:, 0] + UV[:, 0] * T[:, 4]) / L; v = 1 - (T[:, 1] + (T[:, 3] - UV[:, 1]) * T[:, 4]) / L; s = np.abs(P).max() / 32767; n4 = np.hstack([np.round(N * 127), np.zeros((len(N), 1))]).astype(np.int8); k = np.isin(K, ('globo', 'foglie', 'fregio')).astype(float)
        riga = np.hstack([np.round(P / s), n4[:, :3], np.round(np.stack([u, v], 1) * 65535), np.round(C * 255), k[:, None] * 255]).astype(np.int64); q, inv = np.unique(riga, axis=0, return_inverse=True); inv = inv.ravel(); idx = np.concatenate([inv[x].ravel() for x in (I, J, O)]); assert len(q) < 65536
        R['forme'][n] = dict(s=float(s), n=len(q), g=[3 * len(I), 3 * len(J), 3 * len(O)], p=b64(q[:, :3].astype(np.int16)), q=b64(np.hstack([q[:, 3:6], q[:, :1] * 0]).astype(np.int8)), u=b64(q[:, 6:8].astype(np.uint16)), c=b64(q[:, 8:12].astype(np.uint8)), i=b64(idx.astype(np.uint16)))
def scrivi(a, p, q): b = oiio.ImageBuf(oiio.ImageSpec(a.shape[1], a.shape[0], 4, oiio.UINT8)); b.set_pixels(oiio.ROI(0, a.shape[1], 0, a.shape[0], 0, 1, 0, 4), np.ascontiguousarray(a.astype(np.float32))); b.specmod().alpha_channel = 3; b.specmod().attribute('oiio:UnassociatedAlpha', 1); b.specmod().attribute('Compression', f'webp:{q}'); assert b.write(p), b.geterror(); return os.path.getsize(p)
COL[..., :3] = cod(COL[..., :3]); d2 = DAT.reshape(L // 2, 2, L // 2, 2, 4); da = d2.mean((1, 3)); da[..., 3] = DAT[::2, ::2, 3]; da[..., 3] = np.maximum(da[..., 3], 0) + 0; a, b = os.path.join(D, 'foglio.webp'), os.path.join(D, 'dati.webp')
da[..., 3] = (da[..., 3] * 255 + 128) / 255 # (never transparent, or the colours under it would be thrown away)
print('colour', scrivi(COL, a, QU) // 1024, 'KB, data', scrivi(da, b, 88) // 1024, 'KB'); f = lambda p: base64.b64encode(open(p, 'rb').read()).decode(); R['foto'] = dict(colore=f(a), dati=f(b)); s = json.dumps(R, separators=(',', ':')); open(OUT, 'w').write(s); print(os.path.basename(OUT), len(s) // 1024, 'KB; the numbers', (len(s) - len(R['foto']['colore']) - len(R['foto']['dati'])) // 1024)
