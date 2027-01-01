# The people of the villa: from what Blender wrote (art/blender/persone.py: one .npz and one portrait each) to the one file the game reads, game/modelli/villa_persone.json:
# nine people on one sheet of three by three (colours; relief and gloss), their light shapes with the weights of the five bones, and the eight photographs on a sheet of four by two.
#   python -I art/persone_pacco.py <folder> <game/modelli/villa_persone.json> [quality of the colours = 76]
import sys, os, json, base64, zlib, numpy as np, OpenImageIO as oiio
D, OUT = sys.argv[1:3]; QC = int(sys.argv[3]) if len(sys.argv) > 3 else 76; QUI = os.path.dirname(os.path.abspath(__file__)); src = open(QUI + '/batteria_pacco.py', encoding='utf-8').read(); exec(src[src.index('b64 = lambda'):src.index('def leggi(')]); exec(src[src.index('def ordina('):src.index('def forma(')])
CHI = ['conte', 'conte_giu', 'maggiordomo', 'cuoca', 'diva', 'mago', 'capitano', 'pittrice', 'investigatore']; FOTO = [n for n in CHI if n != 'conte_giu']
CHI = [n for n in CHI if os.path.exists(f'{D}/{n}.npz') or print('MANCA', n)]; FOTO = [n for n in FOTO if n in CHI]
def pic(a): a = np.ascontiguousarray(a); b = oiio.ImageBuf(oiio.ImageSpec(a.shape[1], a.shape[0], 3, oiio.FLOAT)); b.set_pixels(oiio.ROI(0, a.shape[1], 0, a.shape[0], 0, 1, 0, 3), a.astype(np.float32)); return b
def piccola(a, w, h): r = oiio.ImageBufAlgo.resize(pic(a), filtername='lanczos3', roi=oiio.ROI(0, w, 0, h, 0, 1, 0, 3)); return np.clip(r.get_pixels(oiio.FLOAT).reshape(h, w, 3), 0, 1)
def webp(nome, a, q): b = pic(a); o = oiio.ImageBuf(oiio.ImageSpec(a.shape[1], a.shape[0], 3, oiio.UINT8)); o.set_pixels(oiio.ROI(0, a.shape[1], 0, a.shape[0], 0, 1, 0, 3), np.ascontiguousarray(np.clip(a, 0, 1).astype(np.float32))); o.specmod().attribute('Compression', f'webp:{q}'); assert o.write(nome), o.geterror(); return b64(open(nome, 'rb').read())
W, WN = 2048, 1024; C, CN = W // 3, WN // 3; fc, fn = np.full((W, W, 3), .4, np.float32), np.full((WN, WN, 3), .5, np.float32); R = {}
for k, n in enumerate(CHI):
    z = np.load(f'{D}/{n}.npz'); x, y = k % 3, k // 3; fc[y * C:y * C + C, x * C:x * C + C] = piccola(z['C'][::-1] / 255., C, C); fn[y * CN:y * CN + CN, x * CN:x * CN + CN] = piccola(z['N'][::-1] / 255., CN, CN)
    P, N, U, I, w = z['p'], z['n'], z['u'], z['i'].astype(np.int64), z['w']; o, I = ordina(I, len(P)); P, N, U, w = P[o], N[o], U[o], w[o]; U = np.stack([(x + U[:, 0]) * C / W, 1 - (y + 1 - U[:, 1]) * C / W], 1); lo = P.min(0); s = float((P.max(0) - lo).max() / 8000); w8 = np.round(w * 255).astype(int); w8[np.arange(len(w8)), w8.argmax(1)] += 255 - w8.sum(1)
    R[n] = dict(n=len(P), t=len(I), alto=round(float(P[:, 1].max()), 3), perni=[[round(float(a), 4) for a in q] for q in z['perni']], capo=[round(float(a), 4) for a in z['capo']], lo=[round(float(a), 5) for a in lo], s=s, p=colonne(np.round((P - lo) / s), 16), N=colonne(np.round(N * 127), 8), u=colonne(np.round(U * 8192), 16), w=colonne(w8, 8), i=indici(I))
FW, FH = 384, 480; fr = np.zeros((FH * 2, FW * 4, 3), np.float32)
for k, n in enumerate(FOTO): a = oiio.ImageBuf(f'{D}/{n}_ritratto.png').get_pixels(oiio.FLOAT)[..., :3]; x, y = k % 4, k // 4; fr[y * FH:y * FH + FH, x * FW:x * FW + FW] = piccola(a, FW, FH)
d = dict(foto=[webp(D + '/persone.webp', fc, QC), webp(D + '/persone_n.webp', fn, 78), webp(D + '/ritratti.webp', fr, 80)], ritratti=FOTO, chi=R); s = json.dumps(d, separators=(',', ':')).encode(); open(OUT, 'wb').write(s); print('persone', len(s) // 1024, 'KB; pictures', [len(f) // 1024 for f in d['foto']], 'KB; shapes', {n: (q['t'] // 3, q['alto']) for n, q in R.items()})
