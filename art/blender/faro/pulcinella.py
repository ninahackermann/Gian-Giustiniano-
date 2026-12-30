# The puffins of the lighthouse course, one flying and one standing on its orange feet, each sculpted as a distance field and then made light.
#   python3 pulcinella.py <pulcinella.js> [preview.png]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from argilla import *
nero, bianco, grigio, piedi = np.array([.022, .022, .028]), np.array([.86, .84, .80]), np.array([.62, .62, .62]), np.array([.86, .20, .02])
def becco(D, y0, z0): # tall, flat, a quarter of an ellipse seen from the side
    t = (D.Z - z0) / .30; q = np.sqrt(((D.Y - y0) / np.where(D.Y > y0, .150, .115))**2 + t**2); return np.maximum((q - 1) * .10, D.AX - (.062 - .040 * np.clip(t, 0, 1) - .016 * np.clip(np.abs(D.Y - y0) / .15, 0, 1)))
def colori(P, N, y0, z0, corpo): # beak: slate, yellow line, red tip; white cheeks, black cap and collar
    x, y, z = P.T; ax = np.abs(x); c = corpo.copy(); t = (z - z0) / .30; q = np.sqrt(((y - y0) / np.where(y > y0, .150, .115))**2 + np.clip(t, 0, 2)**2); hx, hy, hz = 0, y0 + .035, z0 - .085
    r = np.sqrt((x / .165)**2 + ((y - hy) / .175)**2 + ((z - hz) / .185)**2); te = r < 1.12; c[te] = nero; gu = te & (y < hy + .070 + .05 * np.clip((z - hz) / .1, -1, 1)) & (y > hy - .135) & (z > hz - .125 - .10 * (y - hy)); c[gu] = grigio + (bianco - grigio) * np.clip((z[gu] - hz + .13) / .16, 0, 1)[:, None]
    b = (z > z0 + .030) & (ax < .066) & (q < 1.12); c[b] = (.80, .105, .018) # its stripes are painted by the game, point by point
    an = (np.abs(z - (z0 + .012)) < .022) & (ax < .085) & (np.abs(y - y0) < .13) & ~b; c[an] = (.80, .55, .16); ro = (np.sqrt((ax - .075)**2 + (y - y0 + .030)**2 + (z - z0 - .012)**2) < .034); c[ro] = (.92, .48, .06); return c
def finisci(D, d, facce, y0, z0, dipingi, occhio):
    v, f, N, ao = D.maglia(gaussian_filter(d, .5), facce); c = colori(v, N, y0, z0, dipingi(v, N)) * (.58 + .48 * ao)[:, None]; P_, N_, C_, F_ = [v], [N], [np.c_[c, np.zeros(len(v))]], [f]; tot = occhi(P_, N_, C_, F_, occhio, .024, (.010, .008, .008), len(v)); return [np.concatenate(q) for q in (P_, N_, C_, F_)]
# ---- flying: the wings are flat and the game beats them; the last number of the colour says how much a point is wing ----
D = Campo(.0115, (-.98, -.30, -.68), (.98, .36, .86)); y0, z0 = .045, .500
corpo = smin(D.ell((0, 0, -.06), (.170, .160, .400)), D.ell((0, -.02, .13), (.185, .180, .250)), .08); corpo = smin(corpo, D.ell((0, y0 + .035, z0 - .085), (.142, .150, .160)), .10); corpo = smin(corpo, D.ell((0, .012, -.475), (.105, .026, .115)), .05); corpo = smin(corpo, becco(D, y0, z0), .018)
pi = smin(D.ell((.070, -.112, -.40), (.026, .024, .10)), D.ell((.076, -.110, -.51), (.052, .013, .078)), .02); corpo = smin(corpo, pi, .02)
a = np.clip((D.AX - .10) / .80, 0, 1); zc = .115 - .20 * a**2.0 + .05 * np.sin(a * np.pi); ch = .150 * (1 - .80 * a**1.8) + .004; ala = (np.sqrt(((D.Z - zc) / ch)**2 + ((D.Y - .055 - .03 * np.sin(a * np.pi)) / (.034 - .017 * a))**2) - 1) * .022; ala = np.where(D.AX > .90, np.maximum(ala, D.AX - .90), ala); ala = np.maximum(ala, .06 - D.AX); tutto = smin(corpo, ala, .035)
def dip(v, N): x, y, z = v.T; c = np.where(((y < -.005 + .05 * np.clip((z - .1) / .3, 0, 1)) & (np.abs(x) < .24))[:, None], bianco, nero); c[(z > .27) & (z < .375)] = nero; c[(y < -.080) & (z < -.33)] = piedi; w = np.abs(x) > .24; c[w] = np.where((N[w, 1] < 0)[:, None], np.array([.19, .185, .19]), nero); return c
Pv, Nv, Cv, Fv = finisci(D, tutto, 1700, y0, z0, dip, (.128, y0 + .070, z0 - .045)); Cv[:, 3] = np.clip((np.abs(Pv[:, 0]) - .10) / .80, 0, 1)
# ---- standing ----
S = Campo(.0115, (-.36, -.02, -.44), (.36, 1.10, .62)); y1, z1 = .800, .170
co = smin(S.ell((0, .43, -.03), (.205, .285, .190), rx=.22), S.ell((0, .35, .02), (.190, .20, .185)), .08); co = smin(co, S.ell((0, y1 + .035, z1 - .085), (.142, .150, .160)), .12); co = smin(co, S.ell((.185, .43, -.085), (.045, .245, .135), rx=.25), .025); co = smin(co, S.ell((0, .205, -.185), (.085, .040, .125), rx=.45), .06); co = smin(co, becco(S, y1, z1), .018)
ga = smin(S.cap((.085, .20, .0), (.085, .03, .010), .034, .024), S.ell((.092, .016, .075), (.078, .017, .100)), .02); co = np.maximum(smin(co, ga, .025), -S.Y)
def dis(v, N): x, y, z = v.T; c = np.where(((z > -.02 + .35 * np.clip(.25 - y, 0, 1)) & (y < .655) & (np.abs(x) < .168))[:, None], bianco, nero); c[(y > .625) & (y < .70)] = nero; c[(y < .150) & (z > -.10)] = piedi; return c
Ps, Ns, Cs, Fs = finisci(S, co, 1500, y1, z1, dis, (.128, y1 + .070, z1 - .045))
scrivi(sys.argv[1] + '.a', 'puffin flying', Pv, Nv, Cv, Fv); scrivi(sys.argv[1] + '.b', 'puffin standing', Ps, Ns, Cs, Fs); A, B = [open(sys.argv[1] + q).read() for q in ('.a', '.b')]; [os.remove(sys.argv[1] + q) for q in ('.a', '.b')]
open(sys.argv[1], 'w').write('// puffins, flying and standing: made by art/blender/faro/pulcinella.py. Positions in 1/18000 m, normals, colours (the last one: how far along the wing)\nexport const volo = ' + A[A.index('{p:'):] + 'export const posato = ' + B[B.index('{p:'):])
if len(sys.argv) > 2:
    o = Image.new('RGB', (1500, 900))
    for i, (az, el) in enumerate(((np.pi / 2, .1), (.6, .3), (2.6, .5))): o.paste(guarda(Pv, Nv, Cv, Fv, 500, 450, 260, az, el, (0, 0, .05)), (i * 500, 0)); o.paste(guarda(Ps, Ns, Cs, Fs, 500, 450, 370, az, el, (0, .5, .05)), (i * 500, 450))
    o.save(sys.argv[2])
