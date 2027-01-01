# The Gran Tour: from the sheet of the letters (five pictures taken in the game, the address, the postmark, the numbers) and from what Blender made, to the one file the game reads, game/modelli/giro.json
#   python -I art/giro_pacco.py <folder> <game/modelli/giro.json> [quality]
# what has been built by hands (art/blender/giro_case.py): c1/*.npz the photographed pieces, c2/forme_case.npz the shapes; they share one sheet of colours and one of relief (R, G how each dot is turned, B its own light)
# f1/*.npz, f2/forme_case.npz the same for the lighthouse, on a sheet of its own (giro_faro.py).
# b1/basalto_*.npz the gorge of the volcano (giro_basalto.py); a1/albero.npz the giant fig tree of the island (giro_albero.py).
# In the folder: lettere.png (2048 x 2048) and the shapes: posta.npz (art/blender/giro_posta.py), r1/rocce.npz, r2/... (giro_rocce.py): <name>_p points, _N normals, _i triangles, and if there are _c colours with their shade
import sys, os, json, base64, zlib, numpy as np, OpenImageIO as oiio
D, OUT = sys.argv[1:3]; Q = int(sys.argv[3]) if len(sys.argv) > 3 else 82; QUI = os.path.dirname(os.path.abspath(__file__)); src = open(QUI + '/batteria_pacco.py', encoding='utf-8').read(); exec(src[src.index('b64 = lambda'):src.index('def leggi(')]); exec(src[src.index('def ordina('):src.index('def forma(')])
b = oiio.ImageBufAlgo.channels(oiio.ImageBuf(D + '/lettere.png'), (0, 1, 2)); b.specmod().attribute('Compression', f'webp:{Q}'); b.write(D + '/lettere.webp'); print('lettere', os.path.getsize(D + '/lettere.webp') // 1024, 'KB')
F = {}; foto = ['lettere.webp']; PASSI = 8000
import glob
for f in sorted(glob.glob(D + '/posta.npz') + glob.glob(D + '/r*/rocce.npz')):
    Z = np.load(f)
    for n in sorted({k.rsplit('_', 1)[0] for k in Z.files}):
        P, N, C, I = (Z[f'{n}_{a}'] for a in 'pNci'); lo = P.min(0); s = float((P.max(0) - lo).max() / PASSI); riga = np.hstack([np.round((P - lo) / s), np.round(N * 127), np.round(np.sqrt(np.clip(C, 0, 1)) * 255) - 128]).astype(np.int64); riga, inv = np.unique(riga, axis=0, return_inverse=True); o, I = ordina(inv.ravel()[I.astype(np.int64)], len(riga)); riga = riga[o]
        F[n] = dict(n=len(riga), t=len(I), lo=[round(float(x), 5) for x in lo], s=s, p=colonne(riga[:, :3], 16), N=colonne(riga[:, 3:6], 8), c=colonne(riga[:, 6:9], 8), i=indici(I))
CASE, RETTI = {}, {}
def foglio(c1, c2, nome): # the photographed pieces of the folder c1 on a sheet of their own, the shapes of c2 that wear them
    SP = json.load(open(f'{D}/{c1}/spec_case.json'))['toppe']; G = 6; W = 1024; POS = {}; x = y = alto = 0; cod = lambda l: np.where(l <= .0031308, l * 12.92, 1.055 * np.maximum(l, 1e-9) ** (1 / 2.4) - .055); RIPETE = ('assi', 'pietre', 'scandole', 'intonaco', 'granito', 'secco', 'calce', 'ardesia', 'doghe'); pezzi = []
    for n, (w, h, d) in sorted(SP.items(), key=lambda q: -round(q[1][1] * q[1][2])):
        z = np.load(f'{D}/{c1}/{n}.npz'); al = z['al']; c = z['col'] * (.20 + .80 * np.clip(z['ao'], 0, 1))[..., None]; no = z['n'].copy(); lu = z['luce'].copy(); hh, ww = al.shape; buchi = al.min() < .5
        if buchi: pieno = al > .5; c[~pieno] = c[pieno].mean(0); no[~pieno] = (0, 0, 1); lu[~pieno] = 0
        if x + ww + 2 * G > W: x, y, alto = 0, y + alto, 0
        a = np.concatenate([cod(np.clip(c, 0, 1)), (al if buchi else np.ones_like(al))[..., None], np.clip(no[..., :2] * .5 + .5, 0, 1), np.clip(lu, 0, 1)[..., None]], -1); a = np.pad(a, ((G, G), (G, G), (0, 0)), 'wrap' if n in RIPETE else 'edge'); pezzi.append((x, y, a)); POS[n] = (x + G, y + G, h, d); x += ww + 2 * G; alto = max(alto, hh + 2 * G)
    H = int(np.ceil((y + alto) / 64) * 64); FO = np.zeros((H, W, 7), np.float32); FO[..., 4:6] = .5; FO[..., 3] = 1
    for x, y, a in pezzi: FO[y:y + a.shape[0], x:x + a.shape[1]] = a
    def scrivi(nome, A, q): b = oiio.ImageBuf(oiio.ImageSpec(W, H, A.shape[2], oiio.UINT8)); b.set_pixels(oiio.ROI(0, W, 0, H, 0, 1, 0, A.shape[2]), np.ascontiguousarray(A)); (setattr(b.specmod(), 'alpha_channel', 3), b.specmod().attribute('oiio:UnassociatedAlpha', 1)) if A.shape[2] == 4 else None; b.specmod().attribute('Compression', f'webp:{q}'); assert b.write(D + '/' + nome), b.geterror(); foto.append(nome); print(nome, W, H, os.path.getsize(D + '/' + nome) // 1024, 'KB')
    scrivi(nome + '.webp', FO[..., :4], 86); scrivi(nome + '_d.webp', FO[..., 4:7], 84); Z = np.load(f'{D}/{c2}/forme_case.npz', allow_pickle=True)
    for n in sorted({k.rsplit('.', 1)[0] for k in Z.files}):
        P, N, UV, C, K, I, J, O, V = (Z[f'{n}.{k}'] for k in ('P', 'N', 'UV', 'C', 'K', 'I', 'J', 'O', 'W')); q = np.array([POS[k] for k in K], float); u = np.stack([(q[:, 0] + UV[:, 0] * q[:, 3]) / W, 1 - (q[:, 1] + (q[:, 2] - UV[:, 1]) * q[:, 3]) / H], 1); assert u.min() >= 0 and u.max() <= 1, (n, u.min(), u.max()); I = np.concatenate([I, O, J]); lo = P.min(0); s = float((P.max(0) - lo).max() / PASSI)
        riga = np.hstack([np.round((P - lo) / s), np.round(N * 127), np.round(u * 8192), np.round(np.sqrt(np.clip(C, 0, 1)) * 255) - 128, V[:, None].astype(float) - 128]).astype(np.int64); riga, inv = np.unique(riga, axis=0, return_inverse=True); o, I = ordina(inv.ravel()[I.astype(np.int64)], len(riga)); riga = riga[o]
        CASE[n] = dict(n=len(riga), t=len(I), lo=[round(float(x), 5) for x in lo], s=s, p=colonne(riga[:, :3], 16), N=colonne(riga[:, 3:6], 8), u=colonne(riga[:, 6:8], 16), c=colonne(riga[:, 8:12], 8), i=indici(I))
    for k in ('fronda_a', 'fronda_b', 'erica_a', 'erica_b', 'ginestra'):
        if k in POS: RETTI[k] = [round(POS[k][0] / W, 6), round(1 - (POS[k][1] + SP[k][1] * SP[k][2]) / H, 6), round((POS[k][0] + SP[k][0] * SP[k][2]) / W, 6), round(1 - POS[k][1] / H, 6)]
foglio('c1', 'c2', 'case')
if os.path.exists(D + '/f1/spec_case.json'): foglio('f1', 'f2', 'faro') # the lighthouse (art/blender/giro_faro.py)
b = oiio.ImageBufAlgo.channels(oiio.ImageBuf(D + '/ricordi.png'), (0, 1, 2)); b.specmod().attribute('Compression', 'webp:84'); b.write(D + '/ricordi.webp'); foto.append('ricordi.webp'); print('ricordi', os.path.getsize(D + '/ricordi.webp') // 1024, 'KB') # the six memories in the ice, 3 x 2 pictures of 320 x 480 taken in the game: city, lighthouse, island, volcano, desert, snow
for f in sorted(glob.glob(D + '/b*/basalto_*.npz')): # the pipes of basalt and the lava (art/blender/giro_basalto.py): no picture, the game draws the stone
    Z = np.load(f)
    for n in sorted({k.rsplit('_', 1)[0] for k in Z.files}):
        P, N, U, C, I = (Z[f'{n}_{a}'] for a in 'pNuci'); lo = P.min(0); s = float((P.max(0) - lo).max() / PASSI); assert U.min() >= 0 and U.max() < 7.9, (n, U.min(), U.max())
        riga = np.hstack([np.round((P - lo) / s), np.round(N / np.linalg.norm(N, axis=1, keepdims=True) * 127), np.round(U * (1024, 8192)) * (8, 1), np.round(np.clip(C, 0, 1) * 255) - 128]).astype(np.int64); riga, inv = np.unique(riga, axis=0, return_inverse=True); o, I = ordina(inv.ravel()[I.astype(np.int64)], len(riga)); riga = riga[o]
        CASE[n] = dict(n=len(riga), t=len(I), lo=[round(float(x), 5) for x in lo], s=s, p=colonne(riga[:, :3], 16), N=colonne(riga[:, 3:6], 8), u=colonne(riga[:, 6:8], 16), c=colonne(riga[:, 8:12], 8), i=indici(I))
FRONDE = None
for f in sorted(glob.glob(D + '/a*/albero.npz')): # the giant tree: the wood and the dark green inside the crown written like the basalt (colours as square roots), and the places of the cards with the leaves
    Z = np.load(f)
    for n in ('legno', 'cupola', 'cupola_l'):
        P, N, U, C, I = (Z[f'{n}_{a}'] for a in 'pNuci'); C = np.hstack([np.sqrt(np.clip(C[:, :3], 0, 1)), C[:, 3:]]); lo = P.min(0); s = float((P.max(0) - lo).max() / PASSI); assert U.min() >= 0 and U.max() < 7.95, (n, U.min(), U.max())
        riga = np.hstack([np.round((P - lo) / s), np.round(N / np.linalg.norm(N, axis=1, keepdims=True) * 127), np.round(U * (256, 512)) * (32, 16), np.round(np.clip(C, 0, 1) * 255) - 128]).astype(np.int64); riga, inv = np.unique(riga, axis=0, return_inverse=True); o, I = ordina(inv.ravel()[I.astype(np.int64)], len(riga)); riga = riga[o]
        CASE[n] = dict(n=len(riga), t=len(I), lo=[round(float(x), 5) for x in lo], s=s, p=colonne(riga[:, :3], 16), N=colonne(riga[:, 3:6], 8), u=colonne(riga[:, 6:8], 16), c=colonne(riga[:, 8:12], 8), i=indici(I))
    P, N, M, A = (Z[f'fronde_{a}'] for a in 'pnma'); lo = P.min(0); s = float((P.max(0) - lo).max() / PASSI); FRONDE = dict(fili=[round(float(x), 2) for x in Z['fili'].ravel()], posati=[round(float(x), 2) for x in Z['posati'].ravel()], terra=dict(g=[round(float(x), 2) for x in Z['terra_g']], c=colonne(np.round(Z['terra'] * 255).astype(np.int64) - 128, 8)), n=len(P), lo=[round(float(x), 5) for x in lo], s=s, p=colonne(np.round((P - lo) / s).astype(np.int64), 16), a=colonne(np.hstack([np.round(N * 127), np.round(M / np.linalg.norm(M, axis=1, keepdims=True) * 127), np.round(np.clip(A, 0, 1) * 255) - 128]).astype(np.int64), 8))
s = json.dumps(dict(foto=[b64(open(D + '/' + f, 'rb').read()) for f in foto], forme=F, case=CASE, fronde=FRONDE, retti=RETTI), separators=(',', ':')).encode(); open(OUT, 'wb').write(s); print('giro', len(s) // 1024, 'KB;', {k: (q['t'] // 3, '%d KB' % (len(json.dumps(q)) // 1024)) for k, q in {**F, **CASE}.items()})
