"""Il VULCANO (pista 98, game/terranera.js): «la Sciara», la scogliera nera fuori dalla curva della salita (500-716 m), da cui la lava trabocca in tre colate. Disegno nostro.
Costruita sulla strada vera (strada98.json) con le mani del cratere (terranera_cratere.py). Assi: origine sulla strada a S0 = 600, y = 0 il mare, z verso chi arriva, x a destra.
I banchi neri e le scorie rosse li scolpisce questo file (banco, piega) e li colora il gioco con le stesse misure (sciaraM).
blender --background --python terranera_sciara.py -- cartella_uscita strada98.json only=sciara      poi art/terranera_pacco.py
Scrive sciara.npz: _p punti, _N verso, _u (acceso: .5 sull'orlo della colata; metri di discesa / 10), _c (chiaro, ruggine, calore della lava vicina; luce del cielo), _i triangoli; sciara_l = la stessa da lontano."""
import sys, os
_t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'terranera_cratere.py'), encoding='utf-8').read(); exec(compile(_t[:_t.index('LO_D, HI_D =')].replace('S0, L0 = 1020., 57.6', 'S0, L0 = 600., 0.'), 'terranera_cratere.py', 'exec'))
def piega(X, Z): return .050 * X - .035 * Z + 1.5 * np.sin(.083 * X + .05 * Z) + .9 * np.sin(.131 * Z - .06 * X + 1.7) # the benches climb with the road, and wave
def banco(s): # one bench of 14 m: hard black lava, red scoria that has crumbled away, brown lava, ochre ash (and no two as thick)
    s = s + 2.2 * np.sin(s * .19) + .8 * np.sin(s * .43 + 2); m = (s + 4) % 14.; b = .35; return 1.0 - 1.9 * sm(3.2 - b, 3.2 + b, m) + 1.25 * sm(5.2 - b, 5.2 + b, m) - .95 * sm(9.4 - b, 9.4 + b, m) + 1.6 * sm(10.8 - b, 10.8 + b, m)
L_ = [(500, -70, 20, 5, 8), (516, -63, 38, 6, 8), (534, -58, 52, 7, 8), (556, -56, 61, 7, 9), (580, -55, 66, 7, 9), (604, -55, 74, 7, 9), (628, -55, 78, 7, 9), (650, -55, 84, 7, 9), (670, -56, 82, 7, 9), (686, -58, 70, 7, 9), (700, -62, 55, 6, 8), (712, -70, 38, 5, 7)]
_p = np.array([qui_(a, b) for a, b, *_ in L_]); LO, HI = (float(_p[:, 0].min() - 20), -2, float(_p[:, 1].min() - 20)), (float(_p[:, 0].max() + 20), 94, float(_p[:, 1].max() + 20)); M = Muro(L_, LO, HI, 3.)
COLATE = [] # where the lava comes over the crest: metres along the wall, half a width, its own way of wandering
for s, w, k in ((574, 3.0, .6), (615, 4.4, 2.1), (655, 3.2, 4.0)): q = qui_(s, -55); COLATE.append((float(M.T[np.argmin(np.hypot(M.Q[:, 0] - q[0], M.Q[:, 1] - q[1]))]), w, k))
dice('lunga', M.L, 'colate', COLATE, 'scatola', LO, HI)
def colata_(T, Y, H): # metres from the border of the nearest river of lava (negative: inside), with an island of rock that splits it half way down
    o = np.full(np.shape(T), 99., f4)
    for t, w, k in COLATE: g = np.maximum(H - Y, 0); c = t + 1.7 * np.sin(.105 * Y + k) * sm(2, 12, g) + .7 * np.sin(.29 * Y + 2 * k) * sm(1, 6, g); a = w * (1 + .20 * np.sin(.16 * Y + 3 * k)) * (1 + .45 * sm(6, 44, g)); e = np.abs(T - c) - a; i = (1 - np.sqrt(((T - c - .25 * w * math.sin(k * 5)) / (w * .46)) ** 2 + ((g - 21 - 3 * math.sin(k)) / 8.) ** 2)) * w * .46; o = np.minimum(o, np.maximum(e, i))
    return o
def orlo(T, X, Z): # the crest: big shapes broken off in steps, and a gate for each river
    gr = rum(X, 0 * X, Z, .10, 34); return 1.6 * (np.sin(T * .085 + 1) * 1.3 + np.sin(T * .27 + 4.1) * .6) + 6.0 * (gr - .5) - sum(5.2 * np.exp(-((T - t) / (w * 1.25)) ** 4) for t, w, _ in COLATE)
def sciara(X, Y, Z):
    V, T, H, wf, wb = M.leggi(X, Z); H = H + orlo(T, X, Z); r = M.costola(T); gola = (1 - np.minimum(r, 1)) ** 1.5; n = rum(X, Y * .35, Z, .11, 14); e = colata_(T, Y, H); h = banco(Y + piega(X, Z))
    f = V - (wf + 3.5 - .115 * np.minimum(Y, H) + 1.25 * h * (.55 + .9 * n) - gola * (2.2 + .045 * np.clip(Y, 0, 60)) + 2.6 * (n - .5) + .95 * sm(.8, -.8, e)); d = tag(tag(f * .86, (-V - wb - .30 * np.maximum(H - Y, 0)) * .85, 2.), Y - H - .12 * np.clip(V, -20, 8), 1.1)
    return tag(tag(d, (T - M.L + .10 * Y) * .92, 4.5), (-T + .10 * Y) * .92, 4.5)
def fatti(p, n): # what the game needs to know of every point
    X, Y, Z = p.T.astype(f4); V, T, H, *_ = M.leggi(X, Z); H = H + orlo(T, X, Z); e = colata_(T, Y, H) + 2.6 * sm(-2, -7, V); n1, n2, n3 = fbm(X, Y, Z, .06, 2, 91), fbm(X, Y * .3, Z, .24, 2, 92), fbm(X, Y, Z, .9, 2, 93); c = np.clip(.42 + .30 * n2 + .14 * n3 - .22 * (sm(.6, .05, M.costola(T))), 0, 1); return np.stack([c, sm(.42, .75, n1), np.exp(-np.maximum(e, 0) / 3.6)], 1), np.clip(.5 - e / 3.2, 0, 1), np.clip((H - Y) / 10, 0, 7.9)
if __name__ == '__main__':
    P, Q = rete_(sciara, LO, HI, .95); dice('sciara punti', len(P)); primo = None; F = {}
    for suf, t in (('', 12500), ('_l', 3600)):
        pulito(); o = magra(oggetto('o', P, Q), t); p, i = legge(o); g = np.cross(p[i[:, 1]] - p[i[:, 0]], p[i[:, 2]] - p[i[:, 0]]); n = pendio(sciara, p, .8 if not suf else 1.7); i = i if (g * n[i].mean(1)).sum(1).mean() > 0 else i[:, ::-1]
        c = p[i].mean(1); V, T, H, *_ = M.leggi(c[:, 0], c[:, 2]); base = np.interp(T, [0, M.L], [2., 30.]); porta = np.any([np.abs(T - t_) < 2.8 * w_ for t_, w_, _ in COLATE], axis=0) & (c[:, 1] > H - 13) & (V > -10.5); i = i[(~((V < -3) & (n[i].mean(1)[:, 1] < .5)) | porta) & (c[:, 1] > base)] # nobody sees it from behind, nor its foot; but one looks through the gates of the rivers
        us, inv = np.unique(i, return_inverse=True); p, n, i = p[us], n[us], inv.reshape(-1, 3)
        if primo is None: ao = ombra(p, n, i, 24., 80, suolo=-4.); col, g, u = fatti(p, n); A = ao; primo = KDTree(len(p)); [primo.insert(Vector(q), k) for k, q in enumerate(p)]; primo.balance(); A0 = ao
        else: col, g, u = fatti(p, n); A = np.array([np.mean([A0[k] for _, k, _ in primo.find_n(Vector(q), 3)]) for q in p])
        F.update({f'sciara{suf}_p': p.astype(f4), f'sciara{suf}_N': n.astype(f4), f'sciara{suf}_u': np.stack([g, u], 1).astype(f4), f'sciara{suf}_c': np.clip(np.hstack([col ** 2, A[:, None]]), 0, 1).astype(f4), f'sciara{suf}_i': i.astype(np.int32)}); dice('RISULTATO', 'sciara' + suf, len(p), 'punti', len(i), 'triangoli, da', np.round(p.min(0), 1), 'a', np.round(p.max(0), 1), 'luce', round(float(A.mean()), 2), 'acceso', round(float((g > .5).mean()), 2))
    np.savez(OUT + '/sciara.npz', **F)
