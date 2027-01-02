"""Il VULCANO (pista 98, game/terranera.js): quello che la montagna ha fatto da sola, scolpito con le distanze (attrezzi di scogli.py e giro_rocce.py). Disegno nostro.
  camino_a b c d   i camini di lava: torri fatte di gocce una sull'altra, come candele sciolte, con la bocca accesa e lo zolfo intorno (17, 13 + 8, 7, 4 metri)
  arso_a arso_b    gli alberi bruciati, con la brace nelle crepe
  solfa_a solfa_b  le guglie di zolfo e di sale che crescono nell'acqua del cratere (6.5 e 3 metri)
Misure in metri; y = su, 0 = il suolo; il fronte verso +z (chi guida arriva da li'). Ogni punto ha il suo colore, quanta luce del cielo vede, quanto e' acceso, a che punto della colata sta.
blender --background --python terranera_rocce.py -- cartella_uscita [only=camino_a,arso_b]      poi art/terranera_pacco.py
Scrive un file per forma, <nome>.npz: <nome>_p punti, _N verso, _u (acceso, metri di colata / 10), _c (colore, luce), _i triangoli; <nome>_l = la stessa da lontano."""
import sys, os
_g = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'giro_rocce.py'), encoding='utf-8').read(); exec(compile(_g.replace("__name__ == '__main__'", 'False'), 'giro_rocce.py', 'exec'))
LUCE98 = ([1.12, .92, .76], .67)
def giro_a(a): return (a + math.pi) % (2 * math.pi) - math.pi
class Candela: # one tower: an axis that leans a little, a radius that shrinks upwards, drops of lava that ran down from the lip and stopped each at its own height
    def __init__(s, c, H, R0, R1, n, seme, lean=(0., 0.), finestre=(), bocca=.62, gonna=1.5, lingua=None):
        g = np.random.default_rng(seme); s.c, s.H, s.R0, s.R1, s.seme, s.lean, s.fin, s.bo, s.go, s.li = c, H, R0, R1, seme, lean, finestre, bocca, gonna, lingua
        K = .44 + .030 * H; s.G = [(2 * math.pi * (k + .55 * g.random()) / n, H * (.05 + .78 * ((k * .618 + g.random() * .25) % 1) ** 1.1), K * (.42 + .22 * g.random()), g.random() * 6, g.random()) for k in range(n)]; s.G += [(2 * math.pi * g.random(), H * (.45 + .42 * g.random()), K * (.30 + .14 * g.random()), g.random() * 6, g.random()) for k in range(n // 2)]
        s.calde = sorted(range(n), key=lambda k: abs(giro_a(s.G[k][0] - math.pi / 2)))[1:5:3] # two of the drops that look at the road are still burning
    def asse(s, Y): y = np.clip(Y, 0, s.H); return s.c[0] + s.lean[0] * y * y / s.H + .24 * np.sin(y * .55 + s.seme), s.c[1] + s.lean[1] * y * y / s.H + .24 * np.cos(y * .47 + 2 * s.seme)
    def raggio(s, Y): t = np.clip(Y / s.H, -.2, 1); return s.R1 + (s.R0 - s.R1) * (1 - np.clip(t, 0, 1)) ** 1.75 + .20 * np.sin(Y * 1.15 + s.seme) * sm(0, .25, t) + .50 * np.exp(-((Y - s.H + .35) / .75) ** 2)
    def polo(s, X, Y, Z): ax, az = s.asse(Y); x, z = X - ax, Z - az; return np.sqrt(x * x + z * z), np.arctan2(z, x)
    def d(s, X, Y, Z):
        R, th = s.polo(X, Y, Z); r = s.raggio(Y); d = tag((R - r + .20 * (rum(X, Y * .6, Z, .8, s.seme) - .5)) * .86, Y - s.H, .9)
        for a, y1, rg, f, _ in s.G: # a drop: a cord on the skin, with a bulb where it stopped
            w = R * np.abs(giro_a(th - a - .07 * np.sin(Y * .9 + f))); q = rg * (.74 + .14 * np.sin(Y * 1.3 + f) + .50 * np.exp(-((Y - y1 - .15) / (1.5 * rg)) ** 2)); d = fus(d, np.maximum(np.sqrt(w * w + (R - r - .12) ** 2 + np.maximum(y1 - Y, 0) ** 2) - q, (Y - s.H - .05) * .9), .22)
        if s.go: d = fus(d, ell_(X, Y, Z, (s.c[0], -.5, s.c[1] + .3), (s.R0 + 2.2 * s.go, 1.45, s.R0 + 2.0 * s.go)) - .34 * np.abs(np.sin(R * 2.1 + 1.6 * np.sin(th * 3 + s.seme))) * sm(-.4, .6, Y), 1.3) # what came down and spread, in ropes
        ax, az = s.asse(np.full(1, s.H)); d = tag(d, -ell_(X, Y, Z, (float(ax[0]), s.H + .25, float(az[0])), (s.R1 * s.bo, 2.9, s.R1 * s.bo)), .35) # the mouth
        for c, q in s.fin: d = tag(d, -ell_(X, Y, Z, c, q), .45)
        return d
    def acceso(s, P, N): # how bright: the mouth, the windows, the two burning drops; and how far along the drop
        X, Y, Z = P.T; R, th = s.polo(X, Y, Z); L = lambda e: np.clip(.5 - e / 3.2, 0, 1); g = L(np.maximum(R - s.R1 * .80, np.maximum(s.H - 3.0 - Y, Y - s.H + .25))); u = np.zeros(len(P)) # (a ramp, .5 on the border: the game cuts it there, sharp even on large triangles)
        for c, q in s.fin: e = np.sqrt(sum(((a - b) / r) ** 2 for a, b, r in zip((X, Y, Z), c, q))); g = np.maximum(g, L((e - 1.10) * min(q)))
        for k in s.calde: a, y1, rg, f, _ = s.G[k]; w = R * np.abs(giro_a(th - a - .07 * np.sin(Y * .9 + f))); v = L(np.maximum(w - rg * .50, np.maximum(y1 - .2 - Y, s.raggio(Y) - R))); g = np.maximum(g, v); u = np.where(v > .2, s.H - Y, u)
        if s.li: # what runs out of the mouth of the oven, over the skirt, towards the road
            x0, z0, z1, w = s.li; e = np.abs(X - x0 - .55 * np.sin(Z * .8 + s.seme)) - w * (1 + .30 * np.sin(Z * 1.5 + 2 * s.seme)) * sm(z1 + .1, z1 - 2.2, Z); v = L(np.maximum(np.maximum(e, Y - 1.5), np.maximum(z0 - Z, Z - z1))); u = np.where(v > np.maximum(g, .2), Z + 4, u); g = np.maximum(g, v)
        return g, u
def insieme(*C, k=1.1):
    def f(X, Y, Z):
        d = C[0].d(X, Y, Z)
        for c in C[1:]: d = fus(d, c.d(X, Y, Z), k)
        return d
    f.C = C; return f
CA = insieme(Candela((0, 0), 17.4, 4.7, 1.75, 19, 3, (.085, -.05), [((.2, 1.7, 3.7), (1.35, 2.4, 2.4))], lingua=(.2, 2.6, 8.0, 1.05)))
CB = insieme(Candela((-2.6, 0), 13.2, 3.7, 1.5, 16, 11, (-.11, 0.), [((-2.5, 1.4, 2.8), (1.1, 1.9, 2.0))], lingua=(-2.5, 2.0, 6.6, .85)), Candela((3.3, .7), 8.3, 3.0, 1.35, 13, 12, (.16, .05)), k=1.4)
CC = insieme(Candela((0, 0), 7.4, 5.0, 2.3, 18, 21, (0., -.08), [((0, 1.5, 4.3), (1.9, 2.5, 2.6))], .70, 1.7, (0, 3.2, 8.2, 1.35)))
CD = insieme(Candela((-1.9, .3), 4.7, 1.9, .95, 10, 31, (-.10, 0), (), .66, .8), Candela((1.5, -.5), 3.5, 1.7, .85, 10, 32, (.12, 0), (), .66, .8), Candela((.5, 2.1), 2.3, 1.3, .75, 8, 33, (0, .1), (), .66, .7), k=.9)
def lavica(nome, P, N, ao): # black lava with its rust, sulphur round the mouths, ash on what lies flat
    X, Y, Z = P.T.astype(f4); ny = N[:, 1]; C = np.repeat(visto('#54474a')[None], len(P), 0); mx = lambda s, k: C + (visto(s) - C) * np.clip(np.broadcast_to(k, (len(P),)), 0, 1)[:, None]; n1, n2, n3 = fbm(X, Y, Z, .16, 2, 91), fbm(X, Y, Z, .55, 2, 92), fbm(X, Y, Z, 1.5, 2, 93)
    C = mx('#7b4a3c', .75 * sm(.44, .66, n1)); C = mx('#3d3438', .6 * sm(.54, .74, n2)); C = mx('#a86a4a', .5 * sm(.56, .72, n3) * sm(.42, .6, n1)); C = mx('#958a84', .55 * sm(.55, .9, ny) * sm(.35, .6, n2))
    for c in ROCCE[nome][0].C: # the sulphur
        R, th = c.polo(X, Y, Z); k = sm(c.H * .80 - 2.6 * n2, c.H - .3, Y) * sm(c.raggio(Y) + 1.2, c.raggio(Y) + .2, R); C = mx('#b0603f', .70 * k); C = mx('#cdb06a', .85 * k * sm(.44, .60, n2)); C = mx('#e9dfae', .75 * k * sm(.56, .70, n3) * sm(.42, .56, n2))
        for e, q in c.fin: r = np.sqrt(sum(((a - b) / g) ** 2 for a, b, g in zip((X, Y, Z), e, q))); k = sm(1.9, 1.05, r); C = mx('#a5563a', .65 * k); C = mx('#cba866', .55 * k * sm(.50, .64, n2))
    return C * (np.array([1., .97, .95]) * (.90 + .20 * n3)[:, None])
# ---------------- gli alberi bruciati
def ramo(a, b, r0, r1, seme, storto=.13, n=6): # a crooked line from a to b
    g = np.random.default_rng(seme); a, b = A3(*a), A3(*b); L = np.linalg.norm(b - a); o = []
    for i in range(n + 1): t = i / n; q = a + (b - a) * t + (g.normal(size=3) * storto * L * math.sin(math.pi * t) * (0 < i < n)) * .5; o.append((*q, r0 + (r1 - r0) * t ** .8))
    return o
def albero_(T, R):
    def f(X, Y, Z):
        d = filo(X, Y, Z, T, 1., .25); ny = .055 * np.sin(np.arctan2(Z, X) * 7 + Y * 1.3) + .05 * (rum(X, Y * .35, Z, 2.6, 5) - .5); d = d + ny
        for r in R: d = fus(d, filo(X, Y, Z, r, 1., .12), .16)
        return d
    f.C = (); f.T = T; return f
ARA = albero_([(-.1, -.8, 0, .95), (0, .2, 0, .66), (.25, 1.7, .05, .50), (-.05, 3.3, .1, .44), (.45, 4.9, -.05, .36), (.3, 6.2, .1, .26)], [ramo((.1, 2.9, .1), (-2.7, 5.5, .5), .25, .07, 1), ramo((.3, 4.3, 0), (3.0, 6.6, -.4), .24, .06, 2), ramo((.3, 6.0, .1), (-.9, 9.0, .3), .20, .05, 3), ramo((.35, 6.0, .1), (1.9, 8.8, .4), .17, .05, 4), ramo((-1.6, 4.6, .35), (-3.1, 7.3, -.2), .12, .05, 5), ramo((1.9, 5.7, -.25), (2.5, 8.0, -.7), .12, .05, 6), ramo((.0, 3.4, .1), (.5, 5.6, 2.2), .17, .05, 7), ramo((-.1, .1, 0), (-1.9, -.5, .7), .34, .16, 8), ramo((.1, .1, 0), (1.7, -.5, 1.0), .34, .16, 9)])
ARB = albero_([(.2, -.8, 0, 1.05), (0, .3, 0, .74), (-.5, 1.8, 0, .56), (-.3, 3.0, -.1, .50), (-1.1, 4.5, .1, .38)], [ramo((-.3, 2.5, 0), (2.5, 4.9, .4), .32, .08, 11), ramo((1.4, 4.0, .2), (1.5, 6.9, -.3), .17, .05, 12), ramo((2.2, 4.7, .35), (4.0, 5.6, .9), .13, .05, 13), ramo((-1.0, 4.3, .1), (-3.4, 5.8, -.3), .24, .06, 14), ramo((-1.0, 4.3, .1), (-1.0, 7.4, .5), .23, .05, 15), ramo((-2.3, 5.1, -.1), (-2.9, 7.0, .3), .12, .05, 16), ramo((0, .1, 0), (-1.8, -.5, .9), .36, .16, 17), ramo((.1, .1, 0), (1.9, -.5, .6), .36, .16, 18)])
def carbone(nome, P, N, ao): # charred wood: black, silver where the bark has gone
    X, Y, Z = P.T.astype(f4); C = np.repeat(visto('#3a3132')[None], len(P), 0); mx = lambda s, k: C + (visto(s) - C) * np.clip(np.broadcast_to(k, (len(P),)), 0, 1)[:, None]; n1, n2 = fbm(X, Y * .4, Z, .9, 2, 71), fbm(X, Y * .25, Z, 3.1, 2, 72); C = mx('#7f7470', .75 * sm(.50, .68, n1)); C = mx('#211b1d', .6 * sm(.55, .7, n2)); return C
def brace_(f, P, N): X, Y, Z = P.T.astype(f4); n = fbm(X, Y * .5, Z, 1.5, 2, 75); return np.clip(.62 - np.abs(n - .5) * 2.6 - .12 * Y, 0, 1), np.zeros(len(P))
# ---------------- lo zolfo che cresce nell'acqua: guglie a terrazze, e cappelli di sale
def guglia_(c, H, R, seme, cappello=0.):
    def f(X, Y, Z):
        x, z = X - c[0] - .05 * Y * math.sin(seme), Z - c[1] - .05 * Y * math.cos(seme); th = np.arctan2(z, x); t = np.clip(Y / H, 0, 1); n = rum(X, Y, Z, 1.1, seme)
        r = R * (.20 + .80 * (1 - t) ** 1.25) + R * .55 * sm(.9, -.1, Y) ** 2; p = H / (4 + seme % 3); q = (Y / p + .22 * np.sin(th * 2 + seme)) % 1; r = r + R * .24 * q ** 2 * sm(1., .84, q) * (1 - .5 * t) # terraces: each one sticks out, and below it steps back
        if cappello: r = R * .42 + cappello * np.exp(-((Y - H * .80) / (H * .15)) ** 2) + R * .5 * sm(.7, -.1, Y) ** 2
        r = r * (1 + .09 * np.sin(th * 5 + seme * 2) + .06 * np.sin(th * 9 + 3 * seme)) + .16 * (n - .5); return tag((np.sqrt(x * x + z * z) - r) * .78, Y - H - .12 * np.cos(th * 3), .32)
    f.q = (c, H, R); return f
def mucchio_(*G):
    def f(X, Y, Z):
        d = G[0](X, Y, Z)
        for g in G[1:]: d = fus(d, g(X, Y, Z), .45)
        return d
    f.C = (); f.solfa = G; return f
SA = mucchio_(guglia_((0, 0), 6.5, 1.75, 2), guglia_((2.0, .9), 3.9, 1.25, 7), guglia_((-1.7, 1.2), 2.5, 1.10, 4), guglia_((.6, 2.3), 1.3, .85, 9))
SB = mucchio_(guglia_((-.9, 0), 3.1, .95, 3, 1.15), guglia_((1.5, .5), 2.1, .80, 5, .95), guglia_((.2, 1.9), 1.2, .70, 8, .65))
def solfa_(nome, P, N, ao): # green at the water, rust, then yellow, white where it is newest
    X, Y, Z = P.T.astype(f4); ny = N[:, 1]; n1, n2, n3 = fbm(X, Y, Z, .55, 2, 61), fbm(X, Y * .5, Z, 1.6, 2, 62), fbm(X, Y, Z, 3.3, 2, 63); C = np.repeat(visto('#ecc122')[None], len(P), 0); mx = lambda s, k: C + (visto(s) - C) * np.clip(np.broadcast_to(k, (len(P),)), 0, 1)[:, None]
    C = mx('#f7e79a', .80 * sm(.25, .75, ny + .6 * (n2 - .5))); C = mx('#d9742a', .85 * sm(.05, -.45, ny + .5 * (n1 - .5)) * sm(.3, .9, Y)); C = mx('#cf6a24', .60 * sm(1.9, .5, Y + 1.5 * (n1 - .5))); C = mx('#fff6cc', .45 * sm(.60, .74, n3)); C = mx('#8fdcc0', .85 * sm(.62, .18, Y + .3 * (n2 - .5))); return C
ROCCE = {'solfa_a': (SA, (-4.2, -1.2, -3.0), (4.2, 7.2, 4.4), .09, 2600, 480, solfa_), 'solfa_b': (SB, (-3.6, -1.2, -2.4), (3.6, 3.9, 3.6), .07, 2000, 400, solfa_), 'camino_a': (CA, (-9.5, -1.6, -9.5), (9.5, 18.8, 9.5), .20, 3600, 760, lavica), 'camino_b': (CB, (-10.5, -1.6, -8.5), (10.5, 14.6, 8.5), .19, 3800, 800, lavica), 'camino_c': (CC, (-10.5, -1.6, -10), (10.5, 8.6, 10), .19, 2800, 620, lavica), 'camino_d': (CD, (-5.6, -1.4, -4.6), (5.6, 5.8, 5.4), .12, 1700, 380, lavica),
    'arso_a': (ARA, (-4.2, -1.2, -1.8), (3.9, 9.6, 3.0), .085, 1300, 340, carbone), 'arso_b': (ARB, (-4.4, -1.2, -1.5), (4.8, 7.9, 1.8), .085, 1250, 320, carbone)}
def rotto(P, N): return np.zeros(len(P)), np.zeros(len(P))
def fai(nome):
    f, lo, hi, h, tri, tril, colore = ROCCE[nome]; luce_(*LUCE98); P, Q = rete_(f, lo, hi, h); dice(nome, 'punti', len(P)); primo = None; F = {}
    for suf, t in (('', tri), ('_l', tril)):
        pulito(); o = magra(oggetto('o', P, Q), t); p, i = legge(o); g = np.cross(p[i[:, 1]] - p[i[:, 0]], p[i[:, 2]] - p[i[:, 0]]); n = pendio(f, p, h * (.9 if not suf else 2.0)); i = i if (g * n[i].mean(1)).sum(1).mean() > 0 else i[:, ::-1]; i = i[p[i][:, :, 1].max(1) > -.9]; us, inv = np.unique(i, return_inverse=True); p, n, i = p[us], n[us], inv.reshape(-1, 3)
        if primo is None:
            ao = ombra(p, n, i, 7., 72, suolo=-.1); c = colore(nome, p, n, ao); gl, me = np.zeros(len(p)), np.zeros(len(p))
            for q in (f.C or [None]): a, b = q.acceso(p, n) if q else rotto(p, n) if hasattr(f, 'solfa') else brace_(f, p, n); me = np.where(a > gl, b, me); gl = np.maximum(gl, a)
            V0 = np.hstack([c, ao[:, None], gl[:, None], me[:, None]]); primo = KDTree(len(p)); [primo.insert(Vector(q), k) for k, q in enumerate(p)]; primo.balance(); V = V0
        else: V = np.array([np.mean([V0[k] for _, k, _ in primo.find_n(Vector(q), 3)], 0) for q in p])
        F.update({f'{nome}{suf}_p': p.astype(f4), f'{nome}{suf}_N': n.astype(f4), f'{nome}{suf}_u': np.stack([np.clip(V[:, 4], 0, 1), np.clip(V[:, 5] / 10, 0, 7)], 1).astype(f4), f'{nome}{suf}_c': np.clip(V[:, :4], 0, 1).astype(f4), f'{nome}{suf}_i': i.astype(np.int32)}); dice('RISULTATO', nome + suf, len(p), 'punti', len(i), 'triangoli, da', np.round(p.min(0), 1), 'a', np.round(p.max(0), 1), 'acceso', round(float(V[:, 4].mean()), 3))
    for c in f.C: dice('BOCCA', nome, [round(float(c.asse(np.full(1, c.H))[0][0]), 2), c.H, round(float(c.asse(np.full(1, c.H))[1][0]), 2)])
    np.savez(OUT + '/' + nome + '.npz', **F)
if __name__ == '__main__':
    for nome in ROCCE:
        if not SOLO or nome in SOLO: fai(nome)
