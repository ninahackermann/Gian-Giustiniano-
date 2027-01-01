# The stones of the island and its pier: from what Blender wrote (scogli.npz and the two pictures of art/blender/scogli.py; m1/ and m2/, the pictures and the shapes of art/blender/molo.py)
# (vivi/ holds what art/blender/cigno.py wrote, the living swans) to the one file the game reads, game/modelli/scogli.json.
#   python -I art/scogli_pacco.py <folder> <game/modelli/scogli.json>
import sys, os, json, base64, zlib, numpy as np
D, OUT = sys.argv[1:3]; QUI = os.path.dirname(os.path.abspath(__file__)); src = open(QUI + '/batteria_pacco.py', encoding='utf-8').read(); exec(src[src.index('b64 = lambda'):src.index('def leggi(')]); exec(src[src.index('def ordina('):src.index('def forma(')])
Z = np.load(D + '/scogli.npz'); F = {}
for n in sorted({k.rsplit('_', 1)[0] for k in Z.files}):
    P, N, U, I = (Z[f'{n}_{a}'] for a in 'pNui'); o, I = ordina(I.astype(np.int64), len(P)); P, N, U = P[o], N[o], U[o]; lo = P.min(0); s = float((P.max(0) - lo).max() / 65000)
    F[n] = dict(n=len(P), t=len(I), lo=[round(float(x), 5) for x in lo], s=s, p=colonne(np.round((P - lo) / s), 16), N=colonne(np.round(N * 127), 8), u=colonne(np.round(U * 32768), 16), i=indici(I))
f = lambda p: b64(open(p, 'rb').read()); R = dict(foto=[f(D + '/scogli.webp'), f(D + '/scogli_n.webp')], forme=F)
# ---------- the pier: its pictures side by side on a small sheet, the shade already in them; then the shapes, with their place on it
import OpenImageIO as oiio
SP = json.load(open(D + '/m1/spec_arredi.json'))['toppe']; G = 6; W, H = 1024, 512; FO = np.zeros((H, W, 4), np.float32); POS = {}; x = y = alto = 0; cod = lambda l: np.where(l <= .0031308, l * 12.92, 1.055 * np.maximum(l, 1e-9) ** (1 / 2.4) - .055)
for n, (w, h, d) in sorted(SP.items(), key=lambda q: -round(q[1][1] * q[1][2])):
    z = np.load(f'{D}/m1/{n}.npz'); al = z['al']; c = z['col'] * (.22 + .78 * np.clip(z['ao'], 0, 1))[..., None]; hh, ww = al.shape; buchi = al.min() < .5
    if buchi: pieno = al > .5; c[~pieno] = c[pieno].mean(0)
    if x + ww + 2 * G > W: x, y, alto = 0, y + alto, 0
    a = np.concatenate([np.clip(c, 0, 1), (al if buchi else np.ones_like(al))[..., None]], -1); a = np.pad(a, ((G, G), (G, G), (0, 0)), 'wrap' if n in ('paglia', 'stuoia', 'assi') else 'edge'); assert y + hh + 2 * G <= H, (n, x, y, hh); FO[y:y + hh + 2 * G, x:x + ww + 2 * G] = a; POS[n] = (x + G, y + G, h, d); x += ww + 2 * G; alto = max(alto, hh + 2 * G)
FO[..., :3] = cod(FO[..., :3]); b = oiio.ImageBuf(oiio.ImageSpec(W, H, 4, oiio.UINT8)); b.set_pixels(oiio.ROI(0, W, 0, H, 0, 1, 0, 4), np.ascontiguousarray(FO)); b.specmod().alpha_channel = 3; b.specmod().attribute('oiio:UnassociatedAlpha', 1); b.specmod().attribute('Compression', 'webp:88'); assert b.write(D + '/molo.webp'), b.geterror()
Z = np.load(D + '/m2/forme_arredi.npz', allow_pickle=True); E = {}
for n in sorted({k.rsplit('.', 1)[0] for k in Z.files}):
    P, N, UV, C, K, I, J, O = (Z[f'{n}.{k}'] for k in ('P', 'N', 'UV', 'C', 'K', 'I', 'J', 'O')); q = np.array([POS[k] for k in K], float); u = np.stack([(q[:, 0] + UV[:, 0] * q[:, 3]) / W, 1 - (q[:, 1] + (q[:, 2] - UV[:, 1]) * q[:, 3]) / H], 1); assert u.min() >= 0 and u.max() <= 1, (n, u.min(), u.max()); luce = (K == 'globo').astype(float)
    riga = np.hstack([P, N, u, np.sqrt(np.clip(C, 0, 1)), luce[:, None]]); riga = np.round(riga * ([1000] * 3 + [127] * 3 + [32768] * 2 + [255] * 4)).astype(np.int64); un, inv = np.unique(riga, axis=0, return_inverse=True); inv = inv.ravel(); a, b_ = inv[np.concatenate([I, O])], inv[J] if len(J) else np.zeros((0, 3), np.int64); idx = np.concatenate([a, b_]); o, idx2 = ordina(idx, len(un)); un = un[o]; p = un[:, :3] / 1000; lo = p.min(0); s = float((p.max(0) - lo).max() / 65000)
    E[n] = dict(n=len(un), t=3 * len(idx), g=3 * len(a), lo=[round(float(v), 5) for v in lo], s=s, p=colonne(np.round((p - lo) / s), 16), N=colonne(un[:, 3:6], 8), u=colonne(un[:, 6:8], 16), c=colonne(un[:, 8:12] - 128, 8), i=indici(idx2))
# ---------- the living swans (art/blender/cigno.py): with every point a number, which part it is: -120 open wing, -100 folded wing, -50 body, 0…100 along the neck, 100 head
Z = np.load(D + '/vivi/cigni.npz'); G_ = lambda n: [Z[f'{n}.{a}'] for a in 'pNuit']; C = {}
def cigno(n, P, N, U, I, t): o, I = ordina(I.astype(np.int64), len(P)); P, N, U, t = P[o], N[o], U[o], t[o]; lo = P.min(0); s = float((P.max(0) - lo).max() / 16000); C[n] = dict(n=len(P), t=I.size, lo=[round(float(x), 5) for x in lo], s=s, p=colonne(np.round((P - lo) / s), 16), N=colonne(np.round(N * 127), 8), u=colonne(np.round(U * 8192), 16), c=colonne(t.reshape(-1, 1), 8), i=indici(I))
P, N, U, I, t = G_('cigno'); cigno('cigno', P, N, U, I, np.where(t < -1.5, -100, np.where(t < -.5, -50, np.round(np.clip(t, 0, 1) * 100))).astype(int))
P, N, U, I, t = G_('cigno_ala'); q = len(P); cigno('ali', np.concatenate([P, P * (-1, 1, 1)]), np.concatenate([N, N * (-1, 1, 1)]), np.concatenate([U, U]), np.concatenate([I, I[:, [0, 2, 1]] + q]), np.concatenate([np.where(t < -2.5, -127, -120)] * 2).astype(int)) # the two wings together, and the two feet
P, N, U, I, t = G_('cignetto'); cigno('cignetto', P, N, U, I, np.full(len(P), -50)); R['cigni'] = dict(foto=[f(D + '/vivi/cigni.webp'), f(D + '/vivi/cigni_n.webp')], forme=C); print('cigni', len(json.dumps(R['cigni'])) // 1024, 'KB', {k: q['t'] // 3 for k, q in C.items()})
R['molo'] = dict(foto=f(D + '/molo.webp'), forme=E); print('molo', len(R['molo']['foto']) // 1024, 'KB the sheet,', len(json.dumps(E)) // 1024, 'KB the shapes'); s = json.dumps(R, separators=(',', ':')).encode(); open(OUT, 'wb').write(s); print('scogli', len(s) // 1024, 'KB; stones', len(json.dumps(F)) // 1024, {k: q['t'] // 3 if q['t'] > 9000 else q['t'] for k, q in F.items()})
