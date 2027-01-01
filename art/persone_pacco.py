# The people of the villa: from what Blender wrote (art/blender/persone.py: one .npz and one portrait each) to the one file the game reads, game/modelli/villa_persone.json:
# nine people on one sheet of three by three (colours; relief and gloss), their light shapes with the weights of the five bones, and the eight photographs on a sheet of four by two.
# A second sheet of the same eight photographs (<name>_lame.png: the silver cutlery behind the head) and the painted Count (quadro_conte.png: two cells, serious and laughing).
# Then the things of the mystery (art/blender/indizi.py: a clue for every person; art/posate.py: the silver cutlery), if <folder>/cose holds them: one sheet of 2048 x 1024, six cells of 512 and one of 1024 x 512.
#   python -I art/persone_pacco.py <folder> <game/modelli/villa_persone.json> [quality of the colours = 76]
import sys, os, json, base64, zlib, numpy as np, OpenImageIO as oiio
D, OUT = sys.argv[1:3]; QC = int(sys.argv[3]) if len(sys.argv) > 3 else 76; QUI = os.path.dirname(os.path.abspath(__file__)); src = open(QUI + '/batteria_pacco.py', encoding='utf-8').read(); exec(src[src.index('b64 = lambda'):src.index('def leggi(')]); exec(src[src.index('def ordina('):src.index('def forma(')])
CHI = ['conte', 'conte_giu', 'maggiordomo', 'cuoca', 'diva', 'mago', 'capitano', 'pittrice', 'investigatore']; FOTO = ['maggiordomo', 'cuoca', 'diva', 'conte', 'investigatore', 'mago', 'capitano', 'pittrice']  # (the board in the library takes its six photographs from the places 0, 1, 2, 5, 6, 7: villa_casa.js)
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
if all(os.path.exists(f'{D}/{n}_lame.png') for n in FOTO): # the same eight with the silver behind their heads
    fl = np.zeros_like(fr)
    for k, n in enumerate(FOTO): a = oiio.ImageBuf(f'{D}/{n}_lame.png').get_pixels(oiio.FLOAT)[..., :3]; x, y = k % 4, k // 4; fl[y * FH:y * FH + FH, x * FW:x * FW + FW] = piccola(a, FW, FH)
    LAME = webp(D + '/lame.webp', fl, 82)
else: LAME = None
ALTRO, CO = {}, {}; K_ = f'{D}/cose'
if os.path.exists(K_ + '/posate.npz'):
    def forma(P, N, U, I, passi=6000): o, I = ordina(np.asarray(I, np.int64), len(P)); P, N, U = P[o], N[o], U[o]; lo = P.min(0); s = float((P.max(0) - lo).max() / passi); return dict(n=len(P), t=int(np.size(I)), lo=[round(float(a), 5) for a in lo], s=s, p=colonne(np.round((P - lo) / s), 16), N=colonne(np.round(N * 127), 8), u=colonne(np.round(U * 8192), 16), i=indici(I))
    CW, CH, Q = 2048, 1024, 512; cc, cn = np.full((CH, CW, 3), .4, np.float32), np.full((CH // 2, CW // 2, 3), .5, np.float32)
    for k, n in enumerate(['torta', 'vassoio', 'cilindro', 'microfono', 'timone', 'tavolozza']):
        z = np.load(f'{K_}/{n}.npz'); x, y = k % 4, k // 4; cc[y * Q:y * Q + Q, x * Q:x * Q + Q] = piccola(z['C'][::-1] / 255., Q, Q); cn[y * Q // 2:(y + 1) * Q // 2, x * Q // 2:(x + 1) * Q // 2] = piccola(z['N'][::-1] / 255., Q // 2, Q // 2); U = z['u']; CO[n] = forma(z['p'], z['n'], np.stack([(x + U[:, 0]) * Q / CW, 1 - (y + 1 - U[:, 1]) * Q / CH], 1), z['i'])
    z = np.load(K_ + '/posate.npz'); cc[Q:, 2 * Q:] = z['C'] / 255.; cn[Q // 2:, Q:] = piccola(z['N'] / 255., Q, Q // 2)
    for n in ('coltello', 'forchetta', 'cucchiaio'): U = z[n + '_u']; CO[n] = forma(z[n + '_p'], z[n + '_n'], np.stack([.5 + U[:, 0] * .5, U[:, 1] * .5], 1), z[n + '_i'])
    ALTRO = dict(cose=webp(D + '/cose.webp', cc, 82), cose_n=webp(D + '/cose_n.webp', cn, 82)); print('cose', {n: q['t'] // 3 for n, q in CO.items()}, {n: len(a) // 1024 for n, a in ALTRO.items()}, 'KB')
if LAME: ALTRO['lame'] = LAME; print('ritratti con le posate', len(LAME) // 1024, 'KB')
if os.path.exists(D + '/quadro_conte.png'): a = oiio.ImageBuf(D + '/quadro_conte.png').get_pixels(oiio.FLOAT)[..., :3]; ALTRO['quadro'] = webp(D + '/quadro.webp', a, 88); print('quadro', a.shape, len(ALTRO['quadro']) // 1024, 'KB')
d = dict(altro=ALTRO, cose=CO, foto=[webp(D + '/persone.webp', fc, QC), webp(D + '/persone_n.webp', fn, 78), webp(D + '/ritratti.webp', fr, 80)], ritratti=FOTO, chi=R); s = json.dumps(d, separators=(',', ':')).encode(); open(OUT, 'wb').write(s); print('persone', len(s) // 1024, 'KB; pictures', [len(f) // 1024 for f in d['foto']], 'KB; shapes', {n: (q['t'] // 3, q['alto']) for n, q in R.items()})
