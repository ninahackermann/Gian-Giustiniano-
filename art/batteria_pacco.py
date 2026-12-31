# The giant drum kit of the Jazz: from what Blender wrote (batteria.json, batterista.json and the three pictures) to the one light file the game reads, game/modelli/batteria.json.
# Every column of numbers is written as differences from the point before, low bytes and high bytes apart: the network squeezes it to a third.
#   python -I art/batteria_pacco.py <folder of the drums> <folder of the drummer> <picture of the city> <game/modelli/batteria.json>
import sys, json, base64, os, zlib, numpy as np
A, B, CITTA, OUT = sys.argv[1:5]
b64 = lambda b: base64.b64encode(b).decode()
def vuoti(b): # the zeros in a row are counted: 0, how many
    a = np.frombuffer(b, np.uint8); z = a == 0; bordo = np.flatnonzero(np.diff(np.concatenate([[False], z, [False]]).astype(np.int8))); O, k = [], 0
    for x, y in zip(bordo[::2], bordo[1::2]):
        O.append(a[k:x].tobytes()); n = y - x; O.append(bytes([0, 255]) * int(n // 255) + (bytes([0, int(n % 255)]) if n % 255 else b'')); k = y
    return b64(b''.join(O) + a[k:].tobytes())
def colonne(a, bits): # a: (n, c) of integers
    a = np.asarray(a, np.int64); d = np.diff(a, axis=0, prepend=np.zeros((1, a.shape[1]), np.int64)); m = 1 << bits; d = (d + m // 2) % m - m // 2; z = np.where(d >= 0, d * 2, -d * 2 - 1); O = []
    for k in range(a.shape[1]): O.append((z[:, k] & 255).astype(np.uint8).tobytes()); O += [(z[:, k] >> 8).astype(np.uint8).tobytes()] if bits == 16 else []
    return vuoti(b''.join(O))
def leggi(s, t, c): return np.frombuffer(base64.b64decode(s), t).reshape(-1, c)
def ordina(I, n): # the points in the order in which the triangles ask for them
    I = I.reshape(-1); _, primo = np.unique(I, return_index=True); ordine = I[np.sort(primo)]; nuovo = np.full(n, -1); nuovo[ordine] = np.arange(len(ordine)); return ordine, nuovo[I]
def indici(I): # how far back from the newest point
    alto = np.maximum.accumulate(np.concatenate([[-1], I[:-1]])) + 1; z = alto - I; assert z.min() >= 0 and z.max() < 65536; return vuoti((z & 255).astype(np.uint8).tobytes() + (z >> 8).astype(np.uint8).tobytes())
def forma(q, passo, pelle=False):
    n = q['n']; I = leggi(q['i'], np.uint16 if n < 65536 else np.uint32, 1).astype(np.int64); o, I = ordina(I, n); lo, hi = np.array(q['lo']), np.array(q['hi']); P = lo + (hi - lo) * leggi(q['p'], np.uint16, 3)[o] / 65535; d = dict(n=len(o), t=len(I), lo=[round(float(x), 4) for x in lo], s=passo, p=colonne(np.round((P - lo) / passo), 16), i=indici(I)); fini = q.get('fini')
    N = leggi(q['N'], np.int16 if fini else np.int8, 3)[o]; d['N'] = colonne(np.round(N / 16), 16) if fini else colonne(N, 8)
    if fini: d['f'] = 1
    if pelle: ul, uh = np.array(q['ul']), np.array(q['uh']); U = ul + (uh - ul) * leggi(q['u'], np.uint16, 2)[o] / 65535; d['u'] = colonne(np.round(U * 16384), 16); d['b'] = colonne(leggi(q['b'], np.uint8, 4)[o], 8); d['w'] = colonne(leggi(q['w'], np.uint8, 4)[o], 8)
    else: d['m'] = colonne(leggi(q['m'], np.uint8, 4)[o], 8); d['l'] = q['luci']
    return d
T = json.load(open(os.path.join(A, 'batteria.json'))); U = json.load(open(os.path.join(B, 'batterista.json'))); f = lambda p: b64(open(p, 'rb').read())
mate = T.pop('mate'); R = dict(mate=mate, forme={k: forma(q, .002) for k, q in T.items()}, uomo=dict(ossa=U['ossa'], sguardo=U['sguardo'], presa=U['presa'], stecca=U['stecca'], forme={k: forma(q, .00015, True) for k, q in U['forme'].items()}), foto=dict(citta=f(CITTA), pelle=f(os.path.join(B, 'batterista.webp')), rilievo=f(os.path.join(B, 'batterista_n.webp'))))
s = json.dumps(R, separators=(',', ':')).encode(); open(OUT, 'wb').write(s); print('batteria', len(s) // 1024, 'KB', len(zlib.compress(s, 6)) // 1024, 'squeezed; shapes', len(zlib.compress(json.dumps(R['forme']).encode(), 6)) // 1024, 'drummer', len(zlib.compress(json.dumps(R['uomo']).encode(), 6)) // 1024)
