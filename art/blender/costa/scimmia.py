# The little acrobat monkeys of the coast (a capuchin: cream face and shoulders, dark cap), sculpted as one distance field with the arms wide open and the legs
# down: game/scimmie.js bends them where it likes, reading which limb a point belongs to from where it is here. The tail is made there.
#   python scimmia.py <out.js> [preview.png]
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'faro')); from argilla import *
D = Campo(.0082, (-.97, -.06, -.26), (.97, 1.44, .40)); TK, TC = 1.13, (0., .945, .0) # the head is a little larger than life
def testa(f): X, Y, Z = D.AX, D.Y, D.Z; D.AX, D.Y, D.Z = X / TK, TC[1] + (Y - TC[1]) / TK, Z / TK; r = f() * TK; D.AX, D.Y, D.Z = X, Y, Z; return r
giu = lambda P: np.c_[P[:, 0] / TK, TC[1] + (P[:, 1] - TC[1]) / TK, P[:, 2] / TK]
# ---- trunk ----
d = smin(D.ell((0, .455, -.015), (.134, .122, .124)), D.ell((0, .595, .012), (.156, .176, .146)), .07); d = smin(d, D.ell((0, .755, -.005), (.140, .115, .108)), .07)
d = smin(d, D.cap((0, .82, -.01), (0, .96, .01), .080, .085), .05)
# ---- head: a round skull, a short muzzle, cheeks and a soft brow ----
def capo():
    h = D.ell((0, 1.085, .015), (.205, .195, .196)); h = smin(h, D.ell((.085, 1.035, .115), (.085, .080, .080)), .05); h = smin(h, D.ell((0, .998, .188), (.100, .070, .080)), .055)
    h = smin(h, D.ell((.060, 1.165, .150), (.070, .030, .050), -.18), .035); h = smin(h, D.ell((0, 1.030, .245), (.026, .017, .022)), .022) # brow, nose
    h = smin(h, D.ell((0, 1.280, -.02), (.046, .036, .070)), .050) # the tuft
    o = np.maximum(D.ell((.222, 1.095, -.015), (.062, .080, .030), .22), -D.ell((.232, 1.095, .024), (.040, .056, .030), .22)); return smin(h, o, .020)
d = smin(d, testa(capo), .040)
# ---- arms (along x), hands with their fingers ----
b = smin(D.cap((.110, .800, 0), (.420, .800, 0), .058, .044), D.cap((.420, .800, 0), (.700, .800, 0), .045, .031), .02); b = smin(b, D.ell((.752, .800, .004), (.066, .029, .058)), .024)
for z, L in ((-.044, .872), (-.015, .900), (.015, .898), (.044, .868)): b = smin(b, D.cap((.785, .800, z), (L, .794, z * 1.32), .0205, .0165), .010)
b = smin(b, D.cap((.735, .800, .042), (.800, .788, .108), .0205, .0170), .014); d = smin(d, b, .050)
# ---- legs, long feet that hold like hands ----
g = smin(D.cap((.082, .420, -.005), (.108, .230, .010), .072, .050), D.cap((.108, .230, .010), (.112, .040, -.005), .049, .032), .02); g = smin(g, D.cap((.112, .015, -.020), (.118, .006, .080), .030, .026), .022)
for x, L in ((-.026, .128), (-.009, .142), (.009, .140), (.026, .124)): g = smin(g, D.cap((.118 + x * .8, .004, .085), (.118 + x * 1.2, .000, L), .0125, .0105), .009)
g = smin(g, D.cap((.095, .010, .030), (.060, .002, .075), .0135, .0115), .012); d = smin(d, g, .045)
# ---- the coat: locks that run down the limbs, only where there is hair ----
def pelle(x, y, z): # 1 = bare skin
    x = np.abs(x); mano = ss(.690, .730, x) * (y > .6); piede = ss(.050, .025, y); su = y > .93; x, y, z = np.where(su, x / TK, x), np.where(su, TC[1] + (y - TC[1]) / TK, y), np.where(su, z / TK, z); viso = ss(1.02, .90, np.sqrt(((x - .000) / .150)**2 + ((y - 1.055) / .128)**2)) * ss(.060, .110, z); viso = np.maximum(viso, ss(1.05, .92, np.sqrt((x / .108)**2 + ((y - .990) / .062)**2)) * ss(.06, .12, z))
    orec = ss(.185, .215, x) * ss(.12, .10, np.abs(y - 1.095)) * ss(-.03, .0, z) * ss(.40, .36, x) * su; viso = viso * su; return np.clip(viso + orec + mano + piede, 0, 1)
pe = pelle(D.X, D.Y, D.Z); rn = np.random.default_rng(4); ru = gaussian_filter(rn.normal(0, 1, d.shape), (1.5, 3.2, 1.5)); ru2 = gaussian_filter(rn.normal(0, 1, d.shape), (3.2, 1.5, 1.5)); br = ss(.17, .24, D.AX) * (D.Y > .6); ru = (ru * (1 - br) + ru2 * br); ru /= ru.std()
d = gaussian_filter(d + .0032 * ru * (1 - pe), .55)
def colori(P, N):
    Q = np.where(P[:, 1:2] > .93, giu(P), P); x, y, z = np.abs(Q[:, 0]), Q[:, 1], Q[:, 2]; mix = lambda a, b, t: a * (1 - t[:, None]) + b * t[:, None]; K = lambda h: ((np.array([h >> 16 & 255, h >> 8 & 255, h & 255]) / 255)**2.2)[None]
    n = np.interp(rn.normal(0, 1, len(P)), (-2, 2), (.90, 1.10)); c = np.repeat(K(0x6b452a), len(P), 0); c = mix(c, K(0x4a2e1d), ss(.0, -.10, z) * (y > .4)) # brown, darker on the back
    c = mix(c, K(0xe3c391), np.clip(ss(.66, .78, y) * ss(.98, .90, y) * ss(.34, .20, x) * ss(-.10, .02, z), 0, 1)); c = mix(c, K(0xcfa874), ss(.0, .09, z) * ss(.40, .52, y) * ss(.13, .05, x) * ss(.9, .8, y) * .75) # shoulders, chest and belly
    te = ss(.93, .97, y); chiaro = ss(1.15, .98, np.sqrt((x / .190)**2 + ((y - 1.055) / .170)**2)) * ss(.02, .07, z); c = mix(c, K(0x3a2618), te); c = mix(c, K(0xf0d5a6), te * chiaro); c = mix(c, K(0xe3c391), ss(.90, .94, y) * ss(1.06, .98, y) * ss(.09, .13, x) * (x < .25)) # dark cap, cream round the face
    c = mix(c, K(0x3f281a), ss(.44, .62, x) * (y > .6)); c = mix(c, K(0x3f281a), ss(.24, .10, y)); c = c * n[:, None]; p = pelle(P[:, 0], P[:, 1], P[:, 2]); s = np.repeat(K(0xe9b592), len(P), 0); s = mix(s, K(0xd98f78), ss(.05, .0, np.abs(z - .255)) * ss(.03, .015, x) * (y > .95)) # skin, the nose a little pinker
    s = mix(s, K(0xcf8f74), ss(.18, .21, x) * (y > .98)); s = mix(s, K(0x5a3a2a), ((x > .6) | (y < .1)).astype(float)); return mix(c, s, p), 1 - p
def pezzo(facce, giri):
    v, f, N, ao = D.maglia(d, facce); c, w = colori(v, N); C = np.c_[c * (.45 + .55 * ao)[:, None], w]; ex, ey, R = .086 * 1.0, TC[1] + (1.108 - TC[1]) * TK, .050; z = np.linspace(.05, .38, 400); ez = z[np.argmax(D.campo(d, np.c_[np.full(400, ex), np.full(400, ey), z]) > 0)] - R * .56 # the eyes: glossy balls set in the face (hair = .5: that is how the game knows them)
    P_, N_, C_, F_ = [v], [N], [C], [f]; tot = len(v)
    for s in (-1, 1):
        n, m = giri; t_, ph = np.meshgrid(np.linspace(0, np.pi * .62, n), np.linspace(0, 2 * np.pi, m + 1)[:-1], indexing='ij'); q = np.stack([np.sin(t_) * np.cos(ph), np.sin(t_) * np.sin(ph), np.cos(t_)], 2).reshape(-1, 3); a = s * .22; q = np.c_[q[:, 0] * np.cos(a) + q[:, 2] * np.sin(a), q[:, 1], q[:, 2] * np.cos(a) - q[:, 0] * np.sin(a)]
        i, j = np.arange(n - 1)[:, None] * m + np.arange(m), np.arange(n - 1)[:, None] * m + (np.arange(m) + 1) % m; fa = np.concatenate([np.stack([i, i + m, j], 2).reshape(-1, 3), np.stack([j, i + m, j + m], 2).reshape(-1, 3)]); P_.append(q * R + [s * ex, ey, ez]); N_.append(q); C_.append(np.tile([[.02, .012, .008, .5]], (len(q), 1))); F_.append(fa + tot); tot += len(q)
    print('eye at', ex, round(ey, 4), round(float(ez), 4), 'r', R); return np.concatenate(P_), np.concatenate(N_), np.concatenate(C_), np.concatenate(F_)
V_, L_ = pezzo(4400, (6, 12)), pezzo(1100, (3, 7))
out = open(sys.argv[1], 'w'); out.write('// the little acrobat monkey, near and far: made by art/blender/costa/scimmia.py. Positions in 1/18000 of its size, normals, colours (the last one: how much it is hair)\n')
for n, q in (('vicina', V_), ('lontana', L_)): scrivi(sys.argv[1] + '.t', n, *q); s = open(sys.argv[1] + '.t').read(); out.write('export const %s = ' % n + s[s.index('{p:'):]); os.remove(sys.argv[1] + '.t')
out.close()
if len(sys.argv) > 2:
    o = Image.new('RGB', (1800, 1400)); v, N, C, f = V_
    for i, (az, el) in enumerate(((0., .05), (.7, .1), (np.pi, .1))): o.paste(guarda(v, N, C, f, 600, 560, 330, az, el, (0, .66, 0)), (i * 600, 0))
    for i, (az, el) in enumerate(((0., .0), (.6, .1), (1.45, .0))): o.paste(guarda(v, N, C, f, 600, 560, 1150, az, el, (0, 1.10, .06)), (i * 600, 560))
    v, N, C, f = L_
    for i, (az, el) in enumerate(((0., .05), (.7, .1), (np.pi, .1))): o.paste(guarda(v, N, C, f, 600, 280, 170, az, el, (0, .66, 0)), (i * 600, 1120))
    o.save(sys.argv[2])
