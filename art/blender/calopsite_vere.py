"""Calopsite realistiche modellate penna per penna: seduta (vicina e media), in volo, pulcino.
blender --background --python calopsite_vere.py -- cartella_penne uscita.js uscita.blend cartella_render
I colori non sono fissi: ogni vertice dice quali tinte della varieta' usa e quanto, cosi' nel gioco restano tutte le varieta'."""
import bpy, sys, math, random, base64, json, os
import numpy as np
PEN, JS, BLEND, IMG = sys.argv[sys.argv.index('--') + 1:][:4]
# ---------- vettori ----------
def add(a, b, k=1.0): return (a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k)
def sub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def mul(a, k): return (a[0] * k, a[1] * k, a[2] * k)
def ln(a): return math.sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2])
def nor(a): l = ln(a) or 1; return (a[0] / l, a[1] / l, a[2] / l)
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def mix(a, b, t): return tuple(x + (y - x) * t for x, y in zip(a, b))
def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def ss(a, b, x): t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t)
def flow(n, d): return nor(add(d, n, -dot(d, n)))
# ---------- tinte: un colore e' un miscuglio di tinte con nome ----------
T = ['body', 'belly', 'back', 'face', 'nape', 'cheek', 'wing', 'fly', 'patch', 'tail', 'bar', 'c0', 'c1', 'beak', 'feet', 'bianco', 'scuro', 'cera', 'unghia', 'pY', 'pL', 'pG', 'pO', 'pB', 'pF', 'pK', 'pC']
IX = {n: i for i, n in enumerate(T)}
class P:
    pass
for n in T: v = np.zeros(len(T)); v[IX[n]] = 1; setattr(P, n, v)
cm = lambda a, b, t: a + (b - a) * t
# ---------- superfici ----------
def ell(c, r):
    cx, cy, cz = c; rx, ry, rz = r; m = -min(r)
    def f(p):
        x = (p[0] - cx) / rx; y = (p[1] - cy) / ry; z = (p[2] - cz) / rz; a = math.sqrt(x * x + y * y + z * z); b = math.sqrt((x / rx) ** 2 + (y / ry) ** 2 + (z / rz) ** 2); return m if b < 1e-6 else a * (a - 1) / b
    return f
def blend(k, *F):
    def f(p):
        d = F[0](p)
        for g in F[1:]:
            e = g(p); h = clamp(.5 + .5 * (e - d) / k); d = e + (d - e) * h - k * h * (1 - h)
        return d
    return f
def grad(f, p):
    e = 1e-3; x, y, z = p; return nor((f((x + e, y, z)) - f((x - e, y, z)), f((x, y + e, z)) - f((x, y - e, z)), f((x, y, z + e)) - f((x, y, z - e))))
def hit(f, c, d, R=1.0):
    t = R
    for _ in range(40):
        e = f((c[0] + d[0] * t, c[1] + d[1] * t, c[2] + d[2] * t)); t -= e * .9
        if abs(e) < 2e-5: break
    return add(c, d, t)
def fib(i, n):
    q = math.sin(i * 127.1) * 43758.5; w = math.sin(i * 311.7) * 24634.6; jx = q - math.floor(q) - .5; jy = w - math.floor(w) - .5; y = clamp(1 - 2 * (i + .5 + jy * math.sqrt(n) * .55) / n, -.9999, .9999); h = math.sqrt(1 - y * y); a = i * 2.399963 + jx * 2.2 / math.sqrt(n) / max(.25, h); return (math.cos(a) * h, y, math.sin(a) * h)
def noise3(p): return math.sin(p[0] * 61 + math.sin(p[1] * 47) * 1.7) * math.sin(p[2] * 53 + math.sin(p[0] * 39) * 1.3 + p[1] * 23)
def spline(Pt, t):
    n = len(Pt) - 1; k = clamp(t) * n; i = min(n - 1, int(k)); u = k - i; g = lambda j: Pt[max(0, min(n, j))]; a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
    return tuple(.5 * (2 * b[q] + (c[q] - a[q]) * u + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * u * u + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * u ** 3) for q in range(len(b)))
# ---------- costruttore ----------
class Geo:
    def __init__(s, off=(0, 0, 0)): s.o = off; s.p = []; s.n = []; s.c = []; s.u = []; s.i = []; s.k = []; s.pied = 0; s.pearl = 0
    def v(s, p, n, c, u=0.0, w=0.0): s.p.append(sub(p, s.o)); s.n.append(n); s.c.append(c); s.u.append((u, w)); s.k.append((s.pied, s.pearl)); return len(s.p) - 1
    def feather(s, path, W, colr, seg=2, three=True, cup=.16, tile=0, soft=.3, wf=None):
        E = (-1, 0, 1) if three else (-1, 1); m = len(E); first = len(s.p); pts = [path(i / seg) for i in range(seg + 1)]
        for i in range(seg + 1):
            q, n = pts[i]; d = nor(sub(pts[min(seg, i + 1)][0], pts[max(0, i - 1)][0])); sd = nor(cross(d, n)); w = W * wf(i / seg) if wf else W
            for e in E: s.v(add(add(q, sd, e * w / 2), n, -abs(e) * cup * w / 2), nor(add(n, sd, e * soft)), colr(i / seg, e), (tile + .5 + e * .485) / 4, i / seg)
        for i in range(seg):
            for j in range(m - 1): a = first + i * m + j; s.i += [a, a + 1, a + m, a + 1, a + m + 1, a + m]
    def grid(s, first, nu, nv):
        for j in range(nv):
            for i in range(nu): a = first + j * (nu + 1) + i; b = a + nu + 1; s.i += [a, b, a + 1, a + 1, b, b + 1]
    def star(s, f, c, nu, nv, colr, ax=(0, 1, 0), ru=0, rv=1, pied=False):
        first = len(s.p); A = nor(cross((0, 0, 1) if abs(ax[1]) > .8 else (0, 1, 0), ax)); B = cross(A, ax)
        for j in range(nv + 1):
            for i in range(nu + 1):
                a = i / nu * math.tau; b = j / nv * math.pi; sb = math.sin(b); d = add(add(mul(ax, math.cos(b)), A, sb * math.sin(a)), B, sb * math.cos(a)); q = hit(f, c, d); s.pied = 1 if pied and noise3(q) > -.05 else 0
                s.v(q, grad(f, q), colr(q), i / nu * ru if ru else .77 + .22 * i / nu, -j / nv * rv if ru else 1 - j / nv)
        s.pied = 0; s.grid(first, nu, nv)
    def ball(s, c, r, colr, nu=12, nv=8):
        first = len(s.p)
        for j in range(nv + 1):
            for i in range(nu + 1): a = i / nu * math.tau; b = j / nv * math.pi; d = (math.sin(b) * math.sin(a), math.cos(b), math.sin(b) * math.cos(a)); s.v((c[0] + d[0] * r[0], c[1] + d[1] * r[1], c[2] + d[2] * r[2]), nor((d[0] / r[0], d[1] / r[1], d[2] / r[2])), colr(d) if callable(colr) else colr)
        s.grid(first, nu, nv)
    # tubo lungo Pt; R = mezze misure; 'cresta' stringe la parte alta (il becco ha un filo sul dorso)
    def tube(s, Pt, R, colr, up=(0, 1, 0), rad=8, sub1=3, cresta=0.0):
        N = (len(Pt) - 1) * sub1; first = len(s.p)
        for i in range(N + 1):
            t = i / N; q = spline(Pt, t); e = 1e-3; d = nor(sub(spline(Pt, min(1, t + e)), spline(Pt, max(0, t - e)))); w, h = (max(1e-4, x) for x in spline(R, t)); sd = nor(cross(d, up)); n = nor(cross(sd, d))
            for j in range(rad + 1):
                b = j / rad * math.tau; x = math.cos(b); y = math.sin(b); k = 1 - cresta * max(0, y) ** 1.5; s.v(add(add(q, sd, x * w * k), n, y * h), nor(add(mul(sd, x / w), n, y / h)), colr(t, y) if callable(colr) else colr)
        s.grid(first, rad, N)
    def mirror(s):
        g = Geo(); g.p = [(-a, b, c) for a, b, c in s.p]; g.n = [(-a, b, c) for a, b, c in s.n]; g.c, g.u, g.k = s.c, s.u, s.k; g.i = [x for t in range(0, len(s.i), 3) for x in (s.i[t], s.i[t + 2], s.i[t + 1])]; return g
    def unisci(s, h, off=(0, 0, 0)): b = len(s.p); s.p += [add(p, off) for p in h.p]; s.n += h.n; s.c += h.c; s.u += h.u; s.k += h.k; s.i += [x + b for x in h.i]
# piumini posati sulla superficie: alz = quanto si sollevano
def peluria(G, f, c, n, colr, L0, w, skip, fl, r, alz=(.03, .07), tile=0, seg=2, pied=False, kc=None):
    for i in range(n):
        o = hit(f, c, fib(i, n))
        if skip(o): continue
        m = grad(f, o); d = flow(m, fl(o)); d = nor(add(d, cross(m, d), r.gauss(0, .10))); Lf = L0(o) * r.uniform(.8, 1.2); up = r.uniform(*alz)
        if skip(add(o, d, Lf)) or skip(add(o, d, Lf / 2)): continue
        G.pied = 1 if pied and noise3(o) > -.05 else 0; j = r.uniform(.975, 1.03)
        def path(t):
            p = add(add(o, d, Lf * t), m, -.0012 + Lf * up * t); g = grad(f, p); e = f(p) - (-.0012 + Lf * up * t); return (add(p, g, -e), g) if t else (add(o, m, -.0012), m) # segue la curva del corpo
        G.feather(path, w(o) * r.uniform(.85, 1.2), lambda t, e: colr(add(o, d, Lf * t)) * (j * (1.0 + .04 * t)) * (kc(o) if kc else 1), seg=seg, three=False, tile=tile, cup=0, soft=0, wf=(lambda t: .55 + .45 * ss(0, .45, t)) if tile == 2 and seg > 1 else None)
    G.pied = 0
# ---------- testa: cranio tondo, fronte che scende nel becco, guance piene; c centro, k misura ----------
def testa(c, k, L, seed, pivot, volo=False):
    r = random.Random(seed); q = lambda x, y, z: (c[0] + x * k, c[1] + y * k, c[2] + z * k); s3 = lambda a: tuple(x * k for x in a)
    f = blend(.024 * k, ell(q(0, .004, -.008), s3((.0460, .0520, .0600))), ell(q(.020, -.018, .010), s3((.0300, .0330, .0400))), ell(q(-.020, -.018, .010), s3((.0300, .0330, .0400))), ell(q(0, .014, .024), s3((.0290, .0310, .0320))), ell(q(0, -.010, .036), s3((.0230, .0240, .0270))), ell(q(0, -.050, -.010), s3((.0400, .0360, .0400))))
    def colr(p, guancia=1):
        x, y, z = (p[0] - c[0]) / k, (p[1] - c[1]) / k, (p[2] - c[2]) / k; m = ss(-.026, .014, z + .34 * y + .005 * math.sin(y * 300 + x * 200)) * ss(-.062, -.026, y + .22 * z - .002); a = cm(P.nape, P.face, m); a = cm(a, P.face * 1.07, ss(.03, .06, z) * .5 * m)
        dx = (abs(x) - .046) * .5; dy = y + .017; dz = z + .001; dd = math.sqrt(dx * dx + dy * dy + dz * dz) + .0012 * math.sin(y * 900 + z * 700); return cm(a, P.cheek, ss(.0215, .0125, dd) * .95 * guancia)
    G, G2, S = Geo(pivot), Geo(pivot), Geo(pivot); G.star(f, c, L['hu'], L['hv'], colr, ax=nor((0, -.16, 1)), ru=5, rv=2.6)
    ed = [nor((s * .88, .20, .52)) for s in (1, -1)]; ea = [hit(f, c, d) for d in ed]; er = .0106 * k; bocca = q(0, -.012, .062)
    if L['fz']:
        vi = lambda o: any(ln(sub(e, o)) < .0128 * k for e in ea) or ln(sub(o, bocca)) < .0125 * k
        peluria(G2, f, c, L['fz'], colr, lambda o: (.012 + .012 * ss(.03, -.05, o[2] - c[2])) * k, lambda o: .0085 * k * L['lar'], vi, lambda o: add(nor(sub(o, q(0, .004, .064))), (0, -.10, -.30)), r, alz=(.02, .09), tile=2, seg=L['ps'])
        for sx in (1, -1): # le piume delle guance coprono i lati del becco
            for i in range(L['ba']):
                u = i / max(1, L['ba'] - 1); o = hit(f, c, nor((sx * (.20 + .16 * u), -.02 - .42 * u, .90))); m = grad(f, o); d = flow(m, (-sx * .35, -.75, .55 - .5 * u)); G2.feather(lambda t: (add(add(o, d, .015 * k * t), m, .0010 * k + .0016 * k * t), m), .0085 * k * L['lar'], lambda t, e: colr(o) * (.95 + .07 * t), seg=2, three=False, tile=2, cup=0, soft=0)
    # ciuffo: penne strette in fila sulla fronte, si piegano indietro e la punta risale
    C = Geo(q(0, .055, .026)); n = L['cr']
    for i in range(n):
        t = i / (n - 1); sx = (1 if i % 2 else -1) * r.uniform(.1, 1); a = .80 - t * .92; o = hit(f, c, nor((sx * .085, math.cos(a), math.sin(a)))); o = add(o, grad(f, o), -.002 * k)
        Lc = (.040 + .112 * math.sin(math.pi * clamp(.10 + t * .62)) ** 1.15) * k * r.uniform(.92, 1.08); a0 = (.42 + .62 * t) if not volo else (1.02 + .28 * t); w = .0165 * k * r.uniform(.9, 1.2) * L['cw']; pts = [o]; N = L['cs']
        for s in range(1, N + 1): u = s / N; an = a0 + (.62 if not volo else .16) * math.sin(math.pi * min(1, u * 1.15)) - (.40 if not volo else .16) * ss(.55, 1, u); pts.append(add(pts[-1], (sx * .045 * (.15 + u), math.cos(an), -math.sin(an)), Lc / N))
        tw = r.uniform(-.45, .45) + sx * .35; j = r.uniform(.93, 1.07)
        def path(u): s = round(u * N); d = nor(sub(pts[min(N, s + 1)], pts[max(0, s - 1)])); return pts[s], flow(d, (math.sin(tw), .30, math.cos(tw)))
        C.feather(path, w, lambda u, e: cm(cm(P.c0, P.face, .25), P.c1, ss(.45, 1, u) * (.25 + .75 * t)) * (j * (.84 + .18 * u) * (1 if e else .95)), seg=N, cup=.55, tile=1, soft=.45, wf=lambda u: (.62 + .62 * math.sin(math.pi * min(1, u * 1.15))) * (1 - .62 * ss(.50, 1, u)))
    # becco corto e curvo, incassato fra le piume: mandibola superiore, filo sul dorso, inferiore a cucchiaio, cera con narici
    B = P.beak; S.tube([q(0, .0070, .0470), q(0, .0064, .0590), q(0, .0000, .0672), q(0, -.0095, .0694), q(0, -.0175, .0662), q(0, -.0222, .0616)], [s3(x) for x in ((.0128, .0104), (.0128, .0104), (.0106, .0090), (.0074, .0066), (.0040, .0038), (.0007, .0008))], lambda t, y: cm(B * 1.12, B * .62, ss(.40, 1, t)) * (.86 + .16 * max(0, y)), up=(0, 1, .3), rad=L['br'], sub1=L['bs'], cresta=.34)
    S.ball(q(0, -.0168, .0560), s3((.0078, .0064, .0080)), B * .70, 12, 8); S.ball(q(0, .0098, .0545), s3((.0122, .0060, .0076)), cm(B, P.cera, .45), 16, 9)
    for s in (1, -1): S.ball(q(s * .0050, .0126, .0598), s3((.0014, .0011, .0011)), P.scuro, 8, 6)
    return dict(G=G, G2=G2, S=S, C=C, f=f, colr=colr, crestAt=C.o, eyes=[dict(p=[round(x, 5) for x in add(e, d, -er * .50)], d=[round(x, 4) for x in nor(add(d, (0, -.02, .08)))], r=round(er, 5)) for e, d in zip(ea, ed)])
LOD = {'alta': dict(bu=60, bv=44, hu=56, hv=42, cr=22, cs=8, cw=1, fine=True, seg=3, fz=1000, bz=1500, lar=1.0, ps=2, ba=0, br=14, bs=4),
       'media': dict(bu=34, bv=26, hu=34, hv=26, cr=13, cs=5, cw=1.3, fine=False, seg=2, fz=300, bz=420, lar=1.75, ps=1, ba=0, br=10, bs=3),
       'volo': dict(bu=22, bv=18, hu=22, hv=18, cr=6, cs=3, cw=1.7, fine=False, seg=2, fz=0, bz=0, lar=1, ps=1, ba=0, br=8, bs=2)}
HEAD = (0, .125, .03); WING = (.078, .088, .01)
# ---------- seduta ----------
bodyF = blend(.055, ell((0, -.050, -.006), (.084, .108, .088)), ell((0, .022, .020), (.071, .086, .071)), ell((0, .094, .026), (.0440, .066, .0480)), ell((0, .124, .029), (.0465, .038, .0505)), ell((0, -.092, -.084), (.050, .043, .072)), ell((.041, -.128, .036), (.029, .034, .031)), ell((-.041, -.128, .036), (.029, .034, .031)))
def seduta(lod):
    L = LOD[lod]; r = random.Random(41); G, S, D = Geo(), Geo(), Geo(); H = testa((0, .163, .035), .945, L, 77, HEAD); fine = L['fine']
    def bodyC(p):
        back = ss(.02, -.06, p[2] - .15 * p[1]); low = ss(.05, -.10, p[1]) * ss(-.02, .05, p[2]); c = cm(cm(P.body, P.back, back), P.belly, low * .85); return cm(c, H['colr'](p, 0), ss(.082, .118, p[1]))
    D.star(bodyF, (0, -.02, 0), L['bu'], L['bv'], bodyC, ax=nor((0, 1, .28)), ru=4, rv=3, pied=True)
    giu = lambda o: (0, -1 + .75 * ss(.02, -.12, o[1]), -.15 - .9 * ss(.02, -.12, o[1])); cosce = lambda o: ss(-.07, -.13, o[1])
    peluria(G, bodyF, (0, -.02, 0), L['bz'], bodyC, lambda o: .026 + .012 * cosce(o) - .008 * ss(.05, .11, o[1]), lambda o: (.0165 - .004 * ss(.05, .11, o[1])) * L['lar'], lambda o: o[1] > .134 or (abs(o[0]) > .062 and -.09 < o[1] < .07 and o[2] < .045), giu, r, alz=(.015, .075), tile=0, seg=L['ps'], pied=True)
    peluria(G, bodyF, (0, -.02, 0), L['bz'] // 2, bodyC, lambda o: .024, lambda o: .013 * L['lar'], lambda o: o[1] > -.095 or o[2] < -.05, giu, r, alz=(.03, .10), tile=2, seg=L['ps'], pied=True) # calzoni di piumino
    # coda lunga: due penne centrali su un ventaglio graduato, barrate di giallo le esterne
    T0 = (0, -.096, -.120)
    for i in range(5, -1, -1):
        for s in ((-1, 1) if i else (1,)):
            a = s * i * .046; Lt = .232 - i * .021; d = nor((math.sin(a), -.36, -math.cos(a))); n = nor((s * i * .05, 1, -.36)); o = add(T0, (s * i * .0032, .004 - i * .0016, .02)); out = i > 2
            def ct(t, e, out=out): b = (ss(-.2, .3, math.sin(t * 52 + abs(e) * 1.2)) * .60 if fine else .3) if out else 0; return cm(P.tail, P.bar, b) * ((.82 + .22 * t) * (1 if e else .93))
            G.feather(lambda t: (add(add(o, d, Lt * t), (0, -1, 0), .026 * t * t), n), .0225, ct, seg=(16 if out else 5) if fine else 3, cup=.14, tile=1, wf=lambda t: (.80 + .3 * math.sin(math.pi * min(1, t * 1.3))) * (1 - .55 * ss(.72, 1, t)))
    for k in range(3 if fine else 2): # copritrici della coda, sopra e sotto
        for i in range(9):
            a = (i - 4) * .15; o = add(T0, (math.sin(a) * (.030 + .006 * k), .015 - .010 * abs(a) + .008 * k, .012 + .020 * k)); d = nor((math.sin(a) * .5, -.34 - .10 * k, -1)); n = nor((math.sin(a) * .7, 1, -.25)); G.feather(lambda t: (add(add(o, d, .060 * t), n, .003 + .001 * t), n), .023, lambda t, e: P.back * (.82 + .22 * t), seg=2, three=fine)
    for i in range(7): a = (i - 3) * .2; o = add(T0, (math.sin(a) * .034, -.018 + .004 * abs(a), .026)); d = nor((math.sin(a) * .35, -.30, -1)); n = nor((math.sin(a) * .6, -1, .1)); G.feather(lambda t: (add(add(o, d, .070 * t), n, .003), n), .026, lambda t, e: cm(P.belly, P.body, .4) * (.80 + .2 * t), seg=2, three=False)
    # zampe da pappagallo: due dita avanti e due dietro, pelle ad anelli, unghie curve
    F = P.feet
    for s in (-1, 1):
        h = (s * .046, -.1735, .049); sk = lambda t, y: F * ((.84 + .20 * abs(math.sin(t * 26)) ** .6) * (.90 + .12 * y)); S.tube([(s * .044, -.140, .036), (s * .045, -.160, .043), h], [(.0080, .0080), (.0068, .0068), (.0074, .0070)], sk, up=(0, 0, 1), rad=10, sub1=4); S.ball(h, (.0088, .0068, .0088), F * .94, 12, 8)
        for ax, L1 in ((-.30, .036), (.24, .043), (2.72, .025), (3.50, .033)):
            dx, dz = math.sin(ax) * s * L1, math.cos(ax) * L1; e = add(h, (dx, -.0105, dz)); kn = [1 + .13 * (i % 2) for i in range(6)]
            S.tube([add(h, (dx * t, -.0105 * t + .0040 * math.sin(t * 3.1), dz * t)) for t in (0, .2, .4, .6, .8, 1)], [((.0064 - .0004 * i) * k, (.0058 - .0004 * i) * k) for i, k in enumerate(kn)], sk, rad=10 if fine else 6, sub1=2 if fine else 1); S.ball(add(e, (0, .0004, 0)), (.0052, .0044, .0052), F * .98, 10, 7)
            S.tube([add(e, (-dx * .04, .0018, -dz * .04)), add(e, (dx * .17, .0026, dz * .17)), add(e, (dx * .33, -.0048, dz * .33))], [(.0032, .0031), (.0024, .0023), (.0004, .0004)], P.unghia, rad=8, sub1=4 if fine else 2)
    # ala chiusa: d dalla spalla alle punte incrociate sul groppone, q dal bordo di dietro a quello davanti
    Sh, Ti = (.074, .080, .024), (.014, -.116, -.216); ax = nor(sub(Ti, Sh)); pe = nor(cross((1, .15, .1), ax)); W = Geo(WING); down = -1 if pe[1] > 0 else 1
    def on(d, q, off):
        w = .054 * (.34 + .66 * ss(-.05, .26, d)) * (1 - .80 * ss(.42, 1, d)); p = add(add(add(Sh, sub(Ti, Sh), d), pe, down * q * w), (1, 0, 0), .028 * math.sin(math.pi * clamp(d)) - .012 * q * q * (1 - d)); want = .0085 * (1 - .8 * min(1, abs(q)) ** 4); pull = 1 - ss(.34, .72, d)
        for _ in range(6): e = bodyF(p) - want; p = add(p, grad(bodyF, p), -e * (1 if e < 0 else pull))
        n = nor(add(grad(bodyF, p), (.9, .12, 0), .35 + d * .8)); return add(p, n, off * (1 - .55 * min(1, abs(q)) ** 4) - .013 * ss(.10, -.05, d) - .006 * ss(.7, 1.05, q) * (1 - d)), n
    for j in range(10):
        for i in range(8): p, n = on(j / 9 * .74, (i / 7 * 2 - 1) * .92, 0); W.v(p, n, cm(P.wing, P.fly, j / 9) * .72, .77 + .22 * i / 7, j / 9)
    W.grid(0, 7, 9)
    def lay(d0, q0, d1, q1, off, rise, w, c, seg=None, tile=0, edge=0, pearl=False, wf=None):
        j = r.uniform(.94, 1.06); seg = seg or L['seg']; W.pied = 1 if noise3(mul(on(d0, q0, 0)[0], 1.3)) > 0 else 0
        def cc(t, e): W.pearl = .8 * ss(.1, .7, t) if pearl and not e else 0; return (cm(c, P.bianco, edge * ss(.2, .9, t)) if e else c) * (j * (.80 + .24 * t))
        W.feather(lambda t: on(d0 + (d1 - d0) * t, q0 + (q1 - q0) * (t * (1.35 - .35 * t)), off + rise * t), w, cc, seg=seg, three=fine or edge > 0 or pearl, cup=.14, tile=tile, soft=.25, wf=wf); W.pied = W.pearl = 0
    lama = lambda t: (.72 + .36 * math.sin(math.pi * min(1, t * 1.35))) * (1 - .42 * ss(.80, 1, t)); n = 8 if fine else 5
    for i in range(n): t = i / (n - 1); lay(.40, .75 - .9 * t, .88 + .22 * t, .55 - 1.0 * t, .0016 + .0008 * i, .001, .0200, P.fly, tile=1, edge=.18, seg=6 if fine else 3, wf=lama)
    n = 10 if fine else 5
    for i in range(n): t = i / (n - 1); lay(.28, .95 - 1.75 * t, .62 + .11 * t, .98 - 1.65 * t, .0046 + .0005 * i, .001, .023 * (1 if fine else 1.5), cm(P.fly, P.wing, .45 + .4 * t), tile=1, edge=.26, seg=5 if fine else 2, pearl=True, wf=lama)
    n = 11 if fine else 5
    for i in range(n): t = i / (n - 1); lay(.12 + .02 * (i % 2), 1.0 - .95 * t, .50 - .06 * t, 1.04 - .90 * t, .0072 + .0004 * i, .0016, .0195 * (1 if fine else 1.7), P.patch, seg=4 if fine else 2)
    rows, per = (8, 11) if fine else (3, 5)
    for j in range(rows - 1, -1, -1):
        for i in range(per):
            d = j / rows * .30 - .06; q = 1.0 - 2.0 * (i + (j % 2) * .5) / per + r.gauss(0, .02)
            if q > .12 and j >= rows - (2 if fine else 1): continue
            lay(d, q, d + (.105 if fine else .22), q * .98, .0095 + .0005 * (rows - j) * (1 if fine else 2), .0010, .0170 * (1 if fine else 2.0), cm(P.wing, P.back, .35 * r.random()), pearl=True, edge=.10, seg=2 if fine else 1)
    return dict(petto=D, body=G, skin=S, wingL=W, wingR=W.mirror(), head=H['G'], fuzz=H['G2'], beak=H['S'], crest=H['C']), dict(eyes=H['eyes'], crestAt=H['crestAt'])
# ---------- in volo ----------
FW = (.043, .022, .05); volF = blend(.034, ell((0, .000, .082), (.051, .050, .080)), ell((0, -.004, 0), (.046, .042, .100)), ell((0, .004, -.095), (.024, .020, .072)), ell((0, .014, .150), (.036, .037, .046)))
def volo():
    L = LOD['volo']; r = random.Random(17); G, W, D = Geo(), Geo(FW), Geo(); up = (0, 1, 0)
    H = testa((0, .032, .192), .735, L, 78, (0, 0, 0), volo=True); bc = lambda p: cm(cm(P.back, P.belly, ss(.012, -.022, p[1])), H['colr'](p, 0), ss(.140, .172, p[2]))
    D.star(volF, (0, 0, .02), L['bu'], L['bv'], bc, ax=(0, 0, 1), ru=3, rv=3, pied=True)
    for i in range(5, -1, -1):
        for s in ((-1, 1) if i else (1,)): a = s * i * .070; Lt = .262 - i * .026; d = nor((math.sin(a), -.03, -math.cos(a))); G.feather(lambda t: (add((s * i * .003, .004 - i * .0012, -.130), d, Lt * t), up), .0250, lambda t, e: cm(P.tail, P.bar, .38 if i > 2 else 0) * (.82 + .22 * t), seg=3, three=False, tile=1, wf=lambda t: (.85 + .25 * math.sin(math.pi * min(1, t * 1.3))) * (1 - .5 * ss(.75, 1, t)))
    for i in range(7): a = (i - 3) * .22; G.feather(lambda t: (add((math.sin(a) * .024, .016 - .008 * abs(a), -.098), nor((math.sin(a) * .4, -.06, -1)), .070 * t), nor((math.sin(a), 1, 0))), .026, lambda t, e: P.back * (.84 + .2 * t), seg=1, three=False)
    arm = [(.024, .020, .064), (.092, .032, .074), (.168, .035, .098), (.236, .029, .088)]; at = lambda t: spline(arm, t)
    # un solo profilo alare liscio: bordo d'attacco tondo, chiuso sopra e sotto, senza bracci scoperti
    n, pr = 12, [(-.030, -.0030), (-.016, .0042), (-.002, .0074), (.008, .0058), (.0125, .0004), (.007, -.0036), (-.006, -.0052), (-.022, -.0046)]; first = len(W.p)
    for i in range(n + 1):
        t = i / n; a = at(t); k = 1 - .55 * t
        for j, (z, y) in enumerate(pr + pr[:1]): nz = (0, y + (.0005 if y > 0 else -.0005), z * .25); W.v(add(a, (0, y * k, z * (1 - .25 * t))), nor(nz), cm(P.wing, P.back, .3) * (.98 if y > 0 else .86), .77 + .2 * j / 8, t * 1.0)
    W.grid(first, 8, n)
    def F(t0, dx, dz, Lf, w, c, y, seg=2, three=False, tile=0, edge=0, drop=.10, dav=0.0, sotto=False, wf=None):
        a = add(at(t0), (0, 0, dav)); d = nor((dx, 0, dz)); j = r.uniform(.94, 1.06); W.pied = 1 if noise3(mul(a, 2)) > .1 else 0; W.feather(lambda t: (add(add(a, d, Lf * t), up, y - drop * Lf * t * t), nor((.12 * t, -1 if sotto else 1, 0))), w, lambda t, e: (cm(c, P.bianco, edge * t) if e else c) * (j * (.80 + .24 * t)), seg=seg, three=three, cup=.08, tile=tile, wf=wf); W.pied = 0
    dito = lambda t: (.80 + .30 * math.sin(math.pi * min(1, t * 1.2))) * (1 - .50 * ss(.70, 1, t))
    for i in range(10): t = i / 9; F(.66 + .34 * t, .24 + .92 * t, -.97 + .80 * t, .148 + .050 * math.sin(t * 2.3), .0300 - .005 * t, P.fly, -.0035 + .0011 * i, tile=1, edge=.16, seg=3, three=True, wf=dito)
    for i in range(10): t = i / 9; F(.02 + .66 * t, .0 + .22 * t, -1, .122 + .016 * t, .0335, cm(P.wing, P.fly, .25 + .5 * t), -.0030 + .0005 * i, tile=1, edge=.2)
    for i in range(12): t = i / 11; F(.03 + .72 * t, .02 + .30 * t, -1, .076, .0290, P.patch if .10 < t else P.wing, .0030 + .0004 * i, dav=-.002)
    for k in range(3):
        m = 13 - k
        for i in range(m): t = (i + (k % 2) * .5) / m; F(.02 + .97 * t, .04 + .40 * t, -1, .044 - .010 * k, .0265, cm(P.wing, P.back, .4 * r.random()), .0052 + .0014 * k, drop=.02, seg=1, dav=.0005 + .0045 * k)
    for k in range(2):
        for i in range(11): t = i / 10; F(.02 + .92 * t, .04 + .36 * t, -1, .070 - .026 * k, .032, cm(P.body, P.belly, .6 - .4 * k), -.0050 - .0010 * k, drop=.03, seg=1, dav=.002 + .005 * k, sotto=True)
    D.unisci(H['G']); G.unisci(H['C'], H['C'].o); S = Geo(); S.unisci(H['S'])
    for e in H['eyes']: S.ball(e['p'], (e['r'],) * 3, P.scuro, 10, 7)
    for s in (-1, 1): S.tube([(s * .017, -.034, -.030), (s * .017, -.040, -.052), (s * .016, -.036, -.072)], [(.0060, .0055), (.0055, .0050), (.0030, .0030)], P.feet * .92, rad=6, sub1=2) # zampe raccolte
    return dict(petto=D, body=G, skin=S, wingL=W, wingR=W.mirror()), {}
# ---------- pulcino ----------
PH, PW = (0, .56, .04), (.215, .42, -.01)
pullF = blend(.11, ell((0, .30, -.01), (.225, .235, .220)), ell((0, .24, .05), (.200, .180, .185)), ell((0, .47, .03), (.140, .130, .135))); pullH = blend(.055, ell((0, .700, .040), (.170, .165, .175)), ell((.066, .655, .092), (.110, .098, .108)), ell((-.066, .655, .092), (.110, .098, .108)), ell((0, .672, .130), (.090, .085, .085)))
def pulcino():
    r = random.Random(9); G, D, H, S, SH, W, V = Geo(), Geo(), Geo(PH), Geo(), Geo(PH), Geo(PW), Geo(PH); hc0 = (0, .69, .05)
    bc = lambda p: cm(cm(P.pY, P.pG, ss(-.02, -.20, p[2]) * .40), P.pL, ss(0, .2, p[2]) * .75)
    hc = lambda p: cm(cm(cm(P.pY, P.pG, ss(0, -.14, p[2]) * .30), P.pL, ss(.10, .22, p[2]) * .4), P.pO, ss(.072, .028, math.hypot((abs(p[0]) - .150) * .6, p[1] - .640, p[2] - .105)) * .72)
    D.star(pullF, (0, .31, 0), 30, 22, bc, ax=nor((0, 1, .2)), ru=5, rv=3); zo = lambda o: o[1] > .61 or o[1] < .075
    peluria(G, pullF, (0, .31, 0), 1000, bc, lambda o: .085, lambda o: .060, zo, lambda o: (0, -1, -.20), r, alz=(.05, .22), tile=2, seg=2)
    peluria(G, pullF, (0, .31, 0), 420, bc, lambda o: .115, lambda o: .050, zo, lambda o: (0, -1, -.10), r, alz=(.22, .50), tile=2, seg=2, kc=lambda o: 1.05) # ciuffetti che escono dal profilo
    V.star(pullH, hc0, 40, 30, hc, ax=nor((0, -.12, 1)), ru=5, rv=2.5); ed = [nor((s * .84, .10, .60)) for s in (1, -1)]; ea = [hit(pullH, hc0, d) for d in ed]; bo = (0, .660, .225)
    vi = lambda o: any(ln(sub(e, o)) < .056 for e in ea) or ln(sub(o, bo)) < .050
    peluria(H, pullH, hc0, 820, hc, lambda o: .046, lambda o: .032, vi, lambda o: add(nor(sub(o, (0, .665, .24))), (0, 0, -.5)), r, alz=(.10, .34), tile=2, seg=2)
    for i in range(11): # prime penne del ciuffo, ancora corte
        t = i / 10; sx = r.uniform(-1, 1); o = hit(pullH, hc0, nor((sx * .10, 1, .62 - t * .95))); o = add(o, grad(pullH, o), -.006); Lc = .075 + .075 * math.sin(t * 2.8); a = .10 + t * .65; H.feather(lambda u: (add(o, nor((sx * .16, math.cos(a + u * .55), -math.sin(a + u * .55))), Lc * u), nor((sx * .4, .3, 1))), .026, lambda u, e: P.pY * (.86 + .22 * u), seg=3, cup=.5, tile=1, wf=lambda u: 1 - .6 * ss(.4, 1, u))
    for k in range(2): # ali in crescita: cannucce grigie e piumino
        for i in range(9): t = i / 8; o = (.214 + .014 * math.sin(t * 3) + .006 * k, .455 - .03 * t + .03 * k, .078 - .155 * t); d = nor((.08, -.88, -.48)); Lw = (.175 - .06 * k) + .03 * t; W.feather(lambda u: (add(o, d, Lw * u), nor((1, .15, .05))), .046, lambda u, e: cm(P.pY, P.pG, (.60 - .3 * k) * u) * (.84 + .2 * u), seg=3, tile=1, cup=.2, wf=lambda u: 1 - .45 * ss(.7, 1, u))
    for i in range(46): o = (.222 + .012 * r.random(), .485 - .12 * r.random(), .095 - .18 * r.random()); d = nor((.25, -.92, -.25)); W.feather(lambda u: (add(o, d, .075 * u), nor((1, .2, 0))), .050, lambda u, e: P.pY * (.86 + .2 * u), seg=1, three=False, tile=2)
    B = P.pB; SH.tube([(0, .698, .185), (0, .697, .222), (0, .676, .250), (0, .646, .255), (0, .622, .243), (0, .608, .228)], [(.040, .033), (.040, .033), (.032, .028), (.021, .019), (.010, .010), (.002, .002)], lambda t, y: cm(B * 1.1, B * .74, ss(.45, 1, t)) * (.88 + .14 * max(0, y)), up=(0, 1, .3), rad=14, sub1=4, cresta=.3); SH.ball((0, .628, .212), (.024, .019, .025), B * .82); SH.ball((0, .708, .205), (.040, .020, .024), P.pC, 16, 9)
    for s in (1, -1): SH.ball((s * .016, .716, .2235), (.0040, .0032, .0032), P.pK, 8, 6)
    for s in (-1, 1):
        h = (s * .088, .030, .075); S.tube([(s * .084, .12, .05), h], [(.026, .026), (.023, .023)], P.pF, up=(0, 0, 1), rad=8, sub1=3)
        for a, L1 in ((-.3, .110), (.32, .122), (2.7, .072), (3.6, .082)): dx, dz = math.sin(a * s) * L1, math.cos(a) * L1; e = add(h, (dx, -.026, dz)); S.tube([h, add(h, (dx * .5, -.006, dz * .5)), e], [(.021, .019), (.019, .017), (.015, .013)], lambda t, y: P.pF * (.86 + .18 * abs(math.sin(t * 24)) ** .6), rad=8, sub1=5); S.tube([add(e, (-dx * .04, .002, -dz * .04)), add(e, (dx * .14, .002, dz * .14)), add(e, (dx * .24, -.012, dz * .24))], [(.010, .010), (.007, .007), (.0015, .0015)], P.pK, rad=6, sub1=3)
    return dict(petto=D, viso=V, body=G, head=H, skin=S, beak=SH, wingL=W, wingR=W.mirror()), dict(eyes=[dict(p=[round(x, 5) for x in add(e, d, -.019)], d=[round(x, 4) for x in nor(add(d, (0, 0, .12)))], r=.041) for e, d in zip(ea, ed)])
# ---------- uscita per il gioco ----------
def b64(a): return base64.b64encode(a.tobytes()).decode()
def pacco(g):
    p = np.array(g.p, np.float32); lo, hi = p.min(0), p.max(0); q = np.round((p - lo) / np.maximum(hi - lo, 1e-9) * 65535).astype(np.uint16); n = np.array(g.n, np.float32); n = np.clip(np.round(n * 127), -127, 127).astype(np.int8); u = np.array(g.u, np.float32); c = np.array(g.c); k = np.argsort(-c, 1)[:, :4].astype(np.uint8); w = np.clip(np.round(np.take_along_axis(c, k.astype(int), 1) * 160), 0, 255).astype(np.uint8); w[w == 0] = 0
    ul, uh = u.min(0), u.max(0); uq = np.round((u - ul) / np.maximum(uh - ul, 1e-9) * 65535).astype(np.uint16); fl = np.array([(round(a * 255), round(b * 255)) for a, b in g.k], np.uint8); i = np.array(g.i, np.uint32 if len(p) > 65535 else np.uint16)
    return dict(n=len(p), lo=[round(float(x), 6) for x in lo], hi=[round(float(x), 6) for x in hi], ul=[round(float(x), 5) for x in ul], uh=[round(float(x), 5) for x in uh], p=b64(q), N=b64(n), u=b64(uq), k=b64(k), w=b64(w), f=b64(fl) if fl.any() else '', i=b64(i))
MOD = {'alta': seduta('alta'), 'media': seduta('media'), 'volo': volo(), 'pullo': pulcino()}; out = dict(tinte=T, off=dict(HEAD=HEAD, WING=WING, FW=FW, PH=PH, PW=PW), m={})
for k, (parti, info) in MOD.items(): out['m'][k] = dict(info, g={n: pacco(g) for n, g in parti.items() if g.p}); print('RISULTATO', k, 'triangoli', sum(len(g.i) for g in parti.values()) // 3, 'vertici', sum(len(g.p) for g in parti.values()))
open(JS, 'w', newline='\n').write('// generato da blend/script/calopsite_vere.py: non modificare a mano\nexport default ' + json.dumps(out, separators=(',', ':')) + ';\n'); print('RISULTATO js', os.path.getsize(JS) // 1024, 'KB')
# ---------- scena Blender con gli stessi modelli ----------
if BLEND != '-':
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scena_calopsite.py'), encoding='utf-8').read())
