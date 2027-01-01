# Tutti i costumi (eseguito dentro personaggi.py): design originali del progetto.
SS = (-1, 1); M_ = lambda n, c, r=0.32, k=0.6, **q: mat(n, c, r, k, **q)
PM = [(0.001, 0.545), (0.10, 0.545), (0.160, 0.553), (0.166, 0.60), (0.162, 0.70), (0.155, 0.82), (0.135, 0.92), (0.085, 0.965), (0.001, 0.975)]
PF = [(0.001, 0.55), (0.10, 0.552), (0.146, 0.60), (0.128, 0.69), (0.136, 0.78), (0.142, 0.86), (0.118, 0.93), (0.075, 0.965), (0.001, 0.975)]
PR = PM if ME else PF; TB = None
def grow(P, d, y0=0, y1=9): return [(r + d, y) for r, y in P if r > 0.02 and y0 <= y <= y1]
def armpts(e=1.0): P = catmull([(0.10, 0.90, 0), (0.13, 0.905, 0), (0.235, 0.80, -0.012), (0.31, 0.69, 0), (0.348, 0.585, 0.04)], 8); return P[:max(3, int(len(P) * e))]
def slv(s, r0, r1, e=1.0): return sweep('m', [V(s * p.x, p.y, p.z) for p in armpts(e)][::3] , (r0, r1))
def end(s, e=1.0):
    P = armpts(e)[::3]; a, b = P[-2], P[-1]; return V(s * b.x, b.y, b.z), V(s * (b.x - a.x), b.y - a.y, b.z - a.z)
def busto(name, m, r=None, e=1.0, prof=None, vox=0.0075, it=7):
    """busto con maniche fuse insieme; r = (raggio spalla, raggio fine) oppure None"""
    global TB
    o = fuse(name, [lathe('t', prof or PR, sz=0.84)] + ([slv(s, *r, e) for s in SS] if r else []), vox, it, m); TB = bvh(o); return o
def cuffs(name, r, th, m, e=1.0):
    for s in SS: c, d = end(s, e); cuff(name + sd(s), c, r, th, m, d)
def on(x, y, off=0.0, back=False):
    s = -1 if back else 1; h = TB.ray_cast(G((x, y, s)), G((0, 0, -s)))[0]
    return V(h.x, h.z, -h.y + s * off) if h else V(x, y, s * (0.05 + off))
def panel(name, rows, m, off=0.004, bulge=0.004, back=False, n=20, k=10):
    """pannello di stoffa che segue il busto: rows = [(y, x_sinistra, x_destra)]"""
    g = []
    for i in range(n + 1):
        t = i / n * (len(rows) - 1); j = min(int(t), len(rows) - 2); a, b = rows[j], rows[j + 1]; y, x0, x1 = (lerp(a[q], b[q], t - j) for q in range(3))
        g.append([on(lerp(x0, x1, u / k), y, off + bulge * math.sin(math.pi * u / k) ** 0.5 if 0 < u < k else -0.004, back) for u in range(k + 1)])
    return mesh(name, *grid(g, False), m)
def shell(name, prof, m, a0=0, a1=360, th=0.009, sz=0.84, wave=0.0, nw=8, soft=5, n=96):
    """stoffa di rotazione con spessore: gonne, gilet, mantelli. 90 gradi = davanti; wave = pieghe che crescono verso il fondo"""
    P = catmull([(r, y, 0) for r, y in prof], soft); full = a1 - a0 >= 360; L = len(P); rows = []
    for i in list(range(L)) + list(range(L - 1, -1, -1)) + [0]:
        inner = len(rows) >= L and len(rows) < 2 * L; row = []
        for j in range(n if full else n + 1):
            a = math.radians(lerp(a0, a1, j / n)); edge = 0.5 if not full and j in (0, n) else 0
            r = P[i].x + wave * smooth(i / (L - 1)) * math.sin(nw * a) - th * (edge if not inner else 1 - edge); row.append(V(r * math.cos(a), P[i].y, r * math.sin(a) * sz))
        rows.append(row)
    return mesh(name, *grid(rows, full), m)
def pants(m, y=0.15, r=(0.082, 0.07), cuffm=None):
    a = fuse('pantaloni', [ell('b', (0, 0.545, 0), (0.156 if ME else 0.138, 0.085, 0.13 if ME else 0.116))] + [sweep('g', [(s * 0.077, 0.53, 0), (s * 0.09, 0.36, 0.004), (s * 0.099, y, -0.026)], r) for s in SS], 0.0075, 6, m)
    if cuffm:
        for s in SS: cuff('risvolto' + sd(s), (s * 0.099, y + 0.004, -0.026), r[1] - 0.002, 0.011, cuffm, (s * 0.05, -1, -0.15))
def legs(m, y0=0.13):
    for s in SS: sweep('gamba' + sd(s), [(s * 0.088, 0.48, 0), (s * 0.095, 0.30, 0.008), (s * 0.1, y0, -0.032)], (0.063, 0.051), m)
def shoes(c, a, kind='boot', h=0.3, sole='#2b2230'):
    for s in SS: shoe(s, M_('scarpe', c, 0.22, 0.9), M_('scarpe_dettagli', a, 0.25, 0.8), kind, h, M_('suola', sole, 0.35, 0.5))
def chioma(d, off=0.0):
    global CHM
    if 'CHM' not in globals(): CHM = bvh(bpy.data.objects['capelli'])
    d = Vector(d).normalized(); a = C + d * 0.9; h = CHM.ray_cast(G(a), G(-d)); p, n = h[0], h[1]
    if p is None: return C + d * (R + 0.09 + off), d
    n = V(n.x, n.z, -n.y); return V(p.x, p.z, -p.y) + n * off, n
def place(o, p, d):
    q = Vector((0, -1, 0)).rotation_difference(G(d).normalized()); o.data.transform(Matrix.Translation(G(p)) @ q.to_matrix().to_4x4()); return o
def star(r, m, p, d=(0, 0, 1), th=0.55, name='stella'):
    st = [(math.cos(a) * k, math.sin(a) * k) for i in range(10) for a, k in ((math.pi / 2 + i * math.pi / 5, r * (0.5 if i % 2 else 1)),)]
    o = mesh(name, [(0, 0, r * th)] + [(x, y, 0) for x, y in st] + [(0, 0, -r * 0.3)], [(0, 1 + i, 1 + (i + 1) % 10) for i in range(10)] + [(11, 1 + (i + 1) % 10, 1 + i) for i in range(10)], m); o.data.shade_flat(); return place(o, p, d)
def flower(r, m, mid, p, d=(0, 0, 1), n=5, name='fiore'):
    for i in range(n): a = 2 * math.pi * i / n + 0.3; place(ell(name, (math.cos(a) * r * 0.62, math.sin(a) * r * 0.62, 0), (r * 0.5, r * 0.40, r * 0.16), m, (0, 0, a), 14), p, d)
    place(ell(name, (0, 0, r * 0.12), (r * 0.3, r * 0.3, r * 0.18), mid, seg=14), p, d)
def rose(r, m, m2, p, d):
    place(ell('rosa', (0, 0, r * 0.12), (r * 0.62, r * 0.62, r * 0.34), m2, seg=16), p, d)      # petali larghi e sovrapposti, piu' chiusi verso il centro
    for ring, (n, k, z, w, h, tilt) in enumerate(((5, 0.66, 0.10, 0.60, 0.50, 0.95), (5, 0.44, 0.30, 0.44, 0.44, 0.55), (3, 0.20, 0.46, 0.27, 0.36, 0.25))):
        for i in range(n): a = 2 * math.pi * (i + ring * 0.5) / n; place(ell('rosa', (math.cos(a) * r * k, math.sin(a) * r * k, r * z), (r * 0.115, r * w, r * h), (m, m2, m)[ring], (0, tilt, a), 16), p, d)
    place(ell('rosa', (0, 0, r * 0.52), (r * 0.14, r * 0.14, r * 0.26), m2, seg=12), p, d)
    for a in (2.4, 3.6): place(ell('foglia', (math.cos(a) * r * 1.05, math.sin(a) * r * 1.05, -r * 0.15), (r * 0.5, r * 0.22, r * 0.08), M_('foglia', '#1f9a4a'), (0, 0, a), 14), p, d)
def around(bv, a, y, off=0.0):
    a = math.radians(a); d = V(math.cos(a), 0, math.sin(a)); h, n, *_ = bv.ray_cast(G(d + V(0, y, 0)), G(-d)); p = V(h.x, h.z, -h.y); n = V(n.x, n.z, -n.y); n = n if n.dot(d) > 0 else -n; return p + n * off, n
def buttons(ys, m, x=0.0, r=0.0105):
    for y in ys: ell('bottone', on(x, y, 0.009), (r, r, r * 0.65), m, seg=18)
def belt(y, r, m, buckle=None, th=0.016, sz=0.84):
    torus('cintura', (0, y, 0), r, r * sz, th, m)
    if buckle: z = r * sz + th * 0.8; torus('fibbia', (0, y, z), 0.024, 0.02, 0.0065, buckle, (math.pi / 2, 0, 0), 24, 8)
def tail(pts, r, m, **k): return sweep('coda', pts, r, m, **k)
def ears(m, inn, H=0.13):
    for s in SS:
        b = surf(58, s * 42, 0.035); d = (out(b).normalized() + V(0, 0.55, 0)).normalized()
        sweep('orecchio_gatto' + sd(s), [b - d * 0.02, b + d * H * 0.5, b + d * H], lambda t: 0.075 * (1 - t) ** 0.8 + 0.008, m, 1.0, (0, 0, 1)).data.transform(Matrix.Identity(4))
        sweep('orecchio_interno' + sd(s), [b + V(0, 0, 0.042), b + d * H * 0.42 + V(0, 0, 0.034), b + d * H * 0.74 + V(0, 0, 0.012)], lambda t: 0.042 * (1 - t) ** 0.8 + 0.005, inn, 1.0, (0, 0, 1))
def hband(m, r=0.013, w=1.7): sweep('cerchietto', [surf(la, lo, 0.064) for la, lo in ((4, 88), (30, 86), (58, 80), (82, 60), (82, -60), (58, -80), (30, -86), (4, -88))], r, m, w, out)
def tie(m, y0=0.925, y1=0.69, w=0.026):
    panel('cravatta', [(y0, -0.013, 0.013), (y0 - 0.02, -0.011, 0.011), (y1 + 0.03, -w, w), (y1, -0.002, 0.002)], m, 0.012, 0.005); ell('nodo', on(0, y0 + 0.004, 0.014), (0.021, 0.016, 0.013), m)
def suit(col, lap, shirt, tiem, y=0.72):
    m = M_('giacca', col, 0.4, 0.35); busto('giacca', m, (0.066, 0.054), 0.97); cuffs('polsino', 0.047, 0.0125, M_('camicia', shirt, 0.4, 0.3), 0.98)
    panel('camicia', [(0.955, -0.062, 0.062), (0.88, -0.05, 0.05), (y + 0.02, -0.012, 0.012), (y, -0.001, 0.001)], M_('camicia', shirt, 0.4, 0.3), 0.003, 0.003); tiem and tie(tiem, 0.925, y + 0.03, 0.02)
    for s in SS:
        panel('risvolto_giacca' + sd(s), [(0.965, s * 0.052, s * 0.085), (0.90, s * 0.046, s * 0.108), (0.875, s * 0.042, s * 0.088), (0.80, s * 0.024, s * 0.062), (y, s * 0.0, s * 0.012)], M_('risvolti', lap, 0.35, 0.5), 0.010, 0.004)
        sweep('colletto' + sd(s), [V(s * 0.012, 0.948, 0.105), V(s * 0.05, 0.968, 0.085), V(s * 0.078, 0.985, 0.03), V(s * 0.06, 0.99, -0.045)], (0.012, 0.016), M_('camicia', shirt, 0.4, 0.3), 1.5, (0, 0.6, 1))
        panel('tasca' + sd(s), [(0.665, s * 0.055, s * 0.115), (0.64, s * 0.055, s * 0.115)], M_('risvolti', lap, 0.35, 0.5), 0.006, 0.003, n=6)
    panel('orlo', [(0.70, -0.0035, 0.0035), (0.57, -0.0035, 0.0035)], M_('risvolti', lap, 0.35, 0.5), 0.005, 0.001); return m
def harness():
    l = M_('cuoio', '#7a4322', 0.35, 0.6); b = M_('argento', '#dfe4ee', 0.15, 0.4, metal=1.0)
    for s in SS:
        for back in (False, True): sweep('cinghia', [on(s * x, y, 0.006, back) for x, y in ((0.10, 0.925), (0.075, 0.86), (0.03, 0.78), (-0.03, 0.70))], 0.0065, l, 2.4, lambda p: (p[0], 0, p[2]))
        torus('fibbia', on(s * 0.075, 0.86, 0.014), 0.018, 0.015, 0.005, b, (math.pi / 2, 0, 0), 20, 8); torus('cinghia_gamba' + sd(s), (s * 0.086, 0.43, 0.003), 0.084, 0.084, 0.0125, l)
        o = ell('custodia' + sd(s), (s * 0.185, 0.50, 0.01), (0.032, 0.06, 0.055), b)
    belt(0.665, 0.166 if ME else 0.142, l, b)
def hem(name, o_r, y, th, m, sz=0.84, wave=0.0, nw=8): return sweep(name, [V(math.cos(a) * (o_r + wave * math.sin(nw * a)), y, math.sin(a) * (o_r + wave * math.sin(nw * a)) * sz) for a in (2 * math.pi * i / 72 for i in range(73))], th, m, cap=False, res=2)

# ============================================================ pezzi per i costumi nuovi (disegni originali)
def penna(name, p, d, L, w, m, nor=(0, 0, 1), curva=0.10, n=12, res=5):
    """una piuma piatta e morbida: p attacco, d verso la punta, L lunga, w larga, nor = dove guarda la faccia piatta; curva = quanto si piega verso nor"""
    d = V(*d).normalized(); u = V(*nor); u = (u - d * u.dot(d)).normalized(); p = V(*p)
    return sweep(name, [p, p + d * L * 0.35 + u * curva * L * 0.55, p + d * L * 0.72 + u * curva * L * 0.60, p + d * L], lambda t: max(0.0012, w * 0.5 / 2.6 * math.sin(math.pi * (0.13 + 0.80 * t)) ** 0.75), m, 2.6, u, n, res)
def stellina(name, r, k, m, p, d=(0, 0, 1), th=0.30, punte=8):
    """stella piatta a piu' punte, lunghe e corte (la rosa dei venti)"""
    f = lambda i: r * (1 if i % 4 == 0 else 0.62 if i % 4 == 2 else k); st = [(math.cos(a) * f(i), math.sin(a) * f(i)) for i in range(punte * 2) for a in (math.pi / 2 + i * math.pi / punte,)]; N = punte * 2
    o = mesh(name, [(0, 0, r * th)] + [(x, y, 0) for x, y in st] + [(0, 0, -r * 0.10)], [(0, 1 + i, 1 + (i + 1) % N) for i in range(N)] + [(N + 1, 1 + (i + 1) % N, 1 + i) for i in range(N)], m); o.data.shade_flat(); return place(o, p, d)
def falce(name, c, r, sp, m, d=(0, 0, 1), giro=0.0, arco=250):
    """falce di luna: grossa in mezzo e sottile alle punte"""
    o = sweep(name, [V(math.cos(a) * r, math.sin(a) * r, 0) for a in (math.radians(giro + 180 - arco / 2 + arco * i / 16) for i in range(17))], lambda t: 0.0008 + sp * math.sin(math.pi * t) ** 0.85, m, 1.25, (0, 0, 1), 12, 2); return place(o, c, d)
def sulprofilo(prof, sz=0.84, wave=0.0, nw=8, soft=5):
    """punto e normale su una stoffa fatta con shell(): serve per appoggiarci ricami e stelle"""
    P = catmull([(r, y, 0) for r, y in prof], soft); L = len(P)
    def f(a, y, off=0.0):
        a = math.radians(a); i = next((k for k in range(L - 1) if min(P[k].y, P[k + 1].y) <= y <= max(P[k].y, P[k + 1].y)), L - 2); t = (y - P[i].y) / ((P[i + 1].y - P[i].y) or 1e-6)
        r = lerp(P[i].x, P[i + 1].x, t) + wave * smooth((i + t) / (L - 1)) * math.sin(nw * a); s = (P[i + 1].x - P[i].x) / ((P[i].y - P[i + 1].y) or 1e-6); n = V(math.cos(a) * sz, s * sz, math.sin(a)).normalized(); return V(r * math.cos(a), y, r * math.sin(a) * sz) + n * off, n
    return f
def spalline(rows, d0=5, passo=4, n=7, r0=0.066, L=0.060, w=0.040, apre=0.42, alza=0.012):
    """spallacci fatti di piume sovrapposte: rows = i materiali, dal collo in giu'"""
    for s in SS:
        P = [V(s * p.x, p.y, p.z) for p in armpts()]
        for j in range(len(rows) - 1, -1, -1):
            i = d0 + passo * j; c = P[i]; d = (P[i + 2] - P[i - 2]).normalized(); su = V(s * 0.55, 0.85, 0); su = (su - d * su.dot(d)).normalized(); la = d.cross(su)
            for q in range(n):
                a = (q - (n - 1) / 2 + (0.25 if j % 2 else 0)) * apre; e = su * math.cos(a) + la * math.sin(a); penna('spallaccio' + sd(s), c + e * r0 - d * 0.012, d + e * 0.16, L, w, rows[j], e, 0.10, 10, 4)
def farfallino(m, pois=None, y=0.935, k=1.0):
    z = on(0, y, 0.020).z
    for s in SS:
        c = V(s * 0.040 * k, y, z); r = (0.040 * k, 0.027 * k, 0.015 * k); fuse('farfallino' + sd(s), [ell('f', c, r, rot=(0, 0, s * 0.28)), ell('f', c + V(s * 0.022 * k, 0.003, 0), (0.017 * k, 0.031 * k, 0.012 * k))], 0.0045, 2, m)
        if pois:
            for u, v in ((-0.35, 0.05), (0.22, 0.42), (0.22, -0.40), (0.75, 0.10)): ell('pois', c + V(s * r[0] * u, r[1] * v, r[2] * math.sqrt(max(0.05, 1 - u * u - v * v)) + 0.0005), (0.0058, 0.0058, 0.0028), pois, seg=12)
    ell('farfallino_nodo', (0, y, z + 0.004), (0.0135 * k, 0.017 * k, 0.014 * k), m, seg=18)

# ============================================================ LEI
def maga():
    ind, vio, lil = M_('stoffa_indaco', '#3d2bb8'), M_('stoffa_viola', '#6a3fe0'), M_('lilla', '#d9c4ff'); busto('abito', vio, (0.062, 0.058), 0.45);
    for s in SS:
        P = [V(s * p.x, p.y, p.z) for p in armpts()]; sweep('manica_larga' + sd(s), [P[9], P[17], P[25], P[31]], (0.056, 0.09), ind); c, d = P[31], P[31] - P[25]; cuff('bordo_manica' + sd(s), c, 0.085, 0.0125, gold, d)
    g = shell('gonna', [(0.122, 0.70), (0.165, 0.62), (0.225, 0.52), (0.262, 0.42)], ind, wave=0.014, nw=9); bv = bvh(g); hem('orlo_oro', 0.260, 0.421, 0.011, gold, wave=0.014, nw=9); shell('sottogonna', [(0.13, 0.62), (0.20, 0.48), (0.236, 0.385)], lil, wave=0.014, nw=12)
    for i in range(13): p, n = around(bv, i * 360 / 13 + 14, 0.60 - 0.055 * (i % 3), 0.003); star(0.017 + 0.006 * (i % 2), gold, p, n, 0.4)
    belt(0.70, 0.131, gold, gold, 0.013)
    for i in range(20): q = 2 * math.pi * i / 20; ell('colletto', (math.cos(q) * 0.108, 0.942 - 0.02 * max(0, math.sin(q)), 0.005 + math.sin(q) * 0.098), (0.026, 0.017, 0.026), lil, seg=16)
    star(0.034, gold, on(0, 0.89, 0.016)); ell('gemma', on(0, 0.89, 0.036), (0.011, 0.011, 0.007), M_('gemma', '#ff4fa8', 0.05, 1))
    legs(M_('calze', '#5a36c9'));
    for s in SS:
        for k in range(4): torus('riga_calza', (s * (0.092 + 0.002 * k), 0.395 - 0.045 * k, 0.004 - 0.003 * k), 0.0605 - 0.001 * k, 0.0605 - 0.001 * k, 0.0075, lil, n=32, k=8)
    shoes('#2a1a7a', '#ffc02e', h=0.22)
    H = [lathe('cappello_falda', [(0.30, 0.012), (0.42, 0.004), (0.50, -0.012), (0.525, -0.004), (0.50, 0.010), (0.42, 0.026), (0.30, 0.034)], ind)]     # cappello con la punta piegata
    H.append(sweep('cappello', [(0, -0.01, 0), (0, 0.16, -0.005), (0.02, 0.32, -0.03), (0.08, 0.45, -0.08), (0.17, 0.50, -0.10)], lambda t: 0.36 * (1 - t) ** 0.85 + 0.018, ind, res=10, n=40, normal=(0, 0, 1), cap=False))
    H.append(torus('cappello_fascia', (0, 0.055, -0.002), 0.337, 0.337, 0.026, gold)); H.append(ell('pompon', (0.185, 0.50, -0.10), (0.035,) * 3, gold)); H.append(star(0.085, gold, (0, 0.13, 0.318), (0, 0.45, 1), 0.35))
    for i, (a, h) in enumerate(((40, 0.2), (140, 0.24), (200, 0.17), (330, 0.27), (270, 0.22))): r = 0.355 * (1 - h * 1.35); H.append(star(0.03, M_('stelline', '#ffe58a', 0.2, 0.8), (math.cos(math.radians(a)) * r, h, math.sin(math.radians(a)) * r), (math.cos(math.radians(a)), 0.45, math.sin(math.radians(a))), 0.35))
    T_ = Matrix.Translation(G((0, C.y + 0.185, 0))) @ Matrix.Rotation(0.13, 4, 'X')
    for o in H: o.data.transform(T_)
    w = V(0.356, 0.53, 0.06); sweep('bacchetta', [w + V(0.0, -0.10, -0.03), w + V(0.03, 0.22, 0.10)], (0.010, 0.008), M_('legno', '#7a4322')); star(0.05, gold, w + V(0.034, 0.25, 0.112), (0.1, 0, 1))
def gattina():
    o1, o2, cr, pk = M_('pelo_arancio', '#ff8a1f'), M_('pelo_chiaro', '#ffbf6b'), M_('crema', '#fff3df'), M_('rosa', '#ff7fa8', 0.25, 0.9); busto('felpa', o1, (0.064, 0.060), 0.95); cuffs('polsino', 0.052, 0.017, cr, 0.95)
    panel('pancia', [(0.89, -0.03, 0.03), (0.86, -0.062, 0.062), (0.78, -0.078, 0.078), (0.70, -0.066, 0.066), (0.67, -0.03, 0.03)], cr, 0.003, 0.005)
    ell('zampa', on(0, 0.76, 0.010), (0.026, 0.021, 0.008), pk)
    for k in range(4): a = math.radians(35 + 37 * k); ell('zampa_dita', on(math.cos(a) * 0.037, 0.765 + math.sin(a) * 0.034, 0.010), (0.0105, 0.012, 0.006), pk, seg=16)
    shell('gonna', [(0.124, 0.69), (0.17, 0.60), (0.215, 0.50)], o1, wave=0.013, nw=10); hem('bordo_gonna', 0.214, 0.500, 0.017, cr, wave=0.013, nw=10)
    for a in (20, 90, 160, 215, 270, 325):
        r = lambda y: lerp(0.212, 0.150, (y - 0.5) / 0.14) + 0.004; q = math.radians(a); sweep('tigratura', [V(math.cos(q + d) * r(y), y, math.sin(q + d) * r(y) * 0.84) for d, y in ((-0.12, 0.575), (0, 0.555), (0.12, 0.575))], lambda t: 0.002 + 0.008 * math.sin(math.pi * t), o2, 1.5, lambda p: (p[0], 0.3, p[2]))
    ears(o1, pk, 0.14); torus('collare', (0, 0.963, 0.006), 0.079, 0.073, 0.0165, M_('collare', '#e8263c', 0.2, 1), (0.16, 0, 0)); ell('campanella', (0, 0.925, 0.108), (0.029, 0.029, 0.026), gold); sweep('campanella_taglio', [(-0.015, 0.914, 0.131), (0.015, 0.914, 0.131)], 0.0035, dark)
    t = tail([(0, 0.60, -0.10), (0.03, 0.50, -0.27), (0.16, 0.52, -0.38), (0.27, 0.70, -0.36), (0.25, 0.88, -0.30)], lambda t: 0.034 + 0.008 * t, mat('coda_tigrata', '#ffffff', 0.32, 0.6, vc=True), res=22, n=22); L = [hexc(h) for h in ('#ff8a1f', '#ffc77d', '#fff3df')]
    paint(t, lambda x, y, z: L[2] if y > 0.83 else mix(L[0], L[1], smooth((math.sin((x * 1.0 + y - z * 0.6) * 62) - 0.1) * 3)))
    legs(cr); shoes('#ff8a1f', '#fff3df', h=0.2, sole='#fff3df')
    for s in SS:
        for k in (-1, 0, 1): sweep('ditina', [(s * 0.118 + k * 0.024, 0.075, 0.150), (s * 0.12 + k * 0.026, 0.045, 0.176)], 0.004, dark)
def piratessa():
    sh = busto('camicia_righe', M_('righe', '#ffffff', 0.4, 0.3), (0.058, 0.05), 0.3); texmat('righe', 4, 256, lambda u, v: '#e8263c' if (v * 11) % 1 < 0.5 else '#fffaf0', lambda x, y, z: (0.5, (y - 0.5) / 0.5), sh)
    br, wh, red = M_('cuoio', '#8a4a22', 0.3, 0.7), M_('camicia', '#fffaf0', 0.4, 0.3), M_('rosso', '#e8263c', 0.28, 0.8)
    for s in SS: fuse('manica_sbuffo' + sd(s), [ell('p', (s * 0.175, 0.865, 0), (0.082, 0.075, 0.08), rot=(0, 0, s * 0.75))], 0.007, 2, wh); cuff('polsino' + sd(s), (s * 0.225, 0.812, -0.01), 0.053, 0.0125, red, (s * 0.7, -0.72, 0))
    shell('gilet', grow(PF, 0.013, 0.6, 0.94)[::-1] + [(0.185, 0.555)], br, 118, 422, 0.012);
    for y in (0.86, 0.78, 0.70):
        for s in SS: p, n = around(TB, 90 - s * 36, y, 0.019); ell('bottone', p, (0.0115,) * 3, gold, seg=16)
    shell('gonna', [(0.13, 0.665), (0.18, 0.58), (0.225, 0.47)], M_('blu_notte', '#232a5c'), wave=0.012, nw=9); hem('bordo_gonna', 0.224, 0.472, 0.011, gold, wave=0.012, nw=9)
    torus('fascia', (0, 0.675, 0), 0.138, 0.117, 0.024, red); torus('fascia2', (0, 0.648, 0), 0.146, 0.124, 0.02, red); belt(0.66, 0.158, br, gold, 0.011)
    for k in (0, 1): sweep('fascia_coda', [(-0.12, 0.66, 0.09), (-0.16 - 0.02 * k, 0.58, 0.13 - 0.03 * k), (-0.165 - 0.045 * k, 0.48, 0.14 - 0.04 * k)], (0.014, 0.022), red, 1.7, (0, 0, 1))
    b = cap(lambda lo: 30 + 6 * math.cos(math.radians(lo)) if abs(lo) < 90 else lerp(30, -2, (abs(lo) - 90) / 90), 0.106, True); b.name = 'bandana'; b.data.materials.append(red); BB = bvh(b)
    sweep('bandana_bordo', [surf(30.5 + 6 * math.cos(math.radians(lo)) if abs(lo) < 90 else lerp(30.5, -1.5, (abs(lo) - 90) / 90), lo, 0.103) for lo in range(-180, 181, 12)], 0.013, M_('rosso_scuro', '#b8142c', 0.28, 0.8), 1.4, out, cap=False)
    for la, lo in ((48, 0), (52, 48), (52, -48), (66, 100), (66, -100), (74, 10), (40, 78), (40, -78)): p = surf(la, lo, 0.117); place(ell('pois', (0, 0, 0), (0.016, 0.016, 0.006), wh, seg=18), p, out(p))
    k0 = surf(6, 146, 0.115); ell('nodo', k0, (0.036,) * 3, red)
    for d in (V(0.10, -0.12, -0.05), V(0.05, -0.17, -0.06)): sweep('nodo_coda', [k0, k0 + d * 0.5 + V(0.03, 0.02, 0), k0 + d], (0.016, 0.03), red, 1.7, (0, 0, 1))
    legs(skin); shoes('#8a4a22', '#c9803f', h=0.27); ell('ciondolo', on(0, 0.885, 0.012), (0.021, 0.021, 0.007), gold); torus('collana', (0, 0.945, 0.012), 0.086, 0.085, 0.005, gold, (0.38, 0, 0))
def kimono():
    r1 = M_('seta_rossa', '#e01f3d', 0.25, 0.8); wh, pk, ob = M_('seta_bianca', '#fff6ec'), M_('petali_rosa', '#ffb3cd'), M_('obi', '#ffc62e', 0.25, 0.8); o = busto('kimono', r1, (0.062, 0.062), 0.6)
    g = shell('kimono_gonna', [(0.126, 0.68), (0.150, 0.58), (0.158, 0.40), (0.164, 0.20), (0.172, 0.115)], r1, th=0.012, sz=0.88); gb = bvh(g); hem('kimono_orlo', 0.170, 0.117, 0.014, wh, 0.88)
    sweep('kimono_lembo', [around(gb, 90 + d, y, 0.004)[0] for d, y in ((-26, 0.62), (-20, 0.45), (-10, 0.28), (4, 0.125))], 0.009, wh, 1.6, lambda p: (p[0], 0, p[2]))
    for s in SS:      # maniche ampie che pendono dall'avambraccio
        P = [V(s * p.x, p.y, p.z) for p in armpts()]; fuse('manica_ampia' + sd(s), [sweep('q', [P[8], P[16], P[24], P[30]], (0.062, 0.066)), sweep('q', [P[14] + V(0, -0.03, 0), P[22] + V(-s * 0.012, -0.10, 0), P[30] + V(-s * 0.02, -0.12, 0)], (0.05, 0.075), wide=0.75, normal=(0, 0, 1))], 0.007, 6, r1)
        cuff('bordo_manica' + sd(s), P[30] + (P[30] - P[27]).normalized() * 0.05, 0.05, 0.012, wh, P[30] - P[27])
    for k, (m, w, f) in enumerate(((wh, 0.022, 0.0), (pk, 0.012, 0.018), (r1, 0.026, 0.026))):   # colletto incrociato
        for s in (1, -1): panel('collo_kimono', [(0.968, s * (0.050 + f), s * (0.050 + f + w)), (0.89, s * (0.026 + f), s * (0.026 + f + w)), (0.80, s * (-0.018 + f), s * (-0.018 + f + w)), (0.75, s * (-0.044 + f), s * (-0.044 + f + w))], m, 0.004 + 0.003 * k + (0.002 if s > 0 else 0), 0.004)
    shell('obi', [(0.133, 0.775), (0.141, 0.74), (0.143, 0.69), (0.139, 0.64)], ob, th=0.02); torus('obi_cordone', (0, 0.708, 0), 0.146, 0.123, 0.0085, r1); flower(0.026, wh, r1, (0, 0.708, 0.135))
    for s in SS: fuse('obi_fiocco' + sd(s), [ell('f', (s * 0.085, 0.745, -0.165), (0.085, 0.052, 0.034), rot=(0, 0, s * 0.35))], 0.007, 1, ob); sweep('obi_nastro' + sd(s), [(s * 0.02, 0.72, -0.17), (s * 0.05, 0.60, -0.185), (s * 0.06, 0.48, -0.195)], (0.02, 0.032), ob, 1.6, (0, 0, 1))
    ell('obi_nodo', (0, 0.738, -0.175), (0.036, 0.042, 0.034), r1)
    for i in range(20): p, n = around(gb, i * 137.5, 0.17 + 0.42 * ((i * 0.7549) % 1), 0.003); flower(0.020 + 0.009 * (i % 3), (wh, pk, wh)[i % 3], ob, p, n)
    for x, y in ((0.10, 0.86), (-0.105, 0.83)): flower(0.022, pk, ob, on(x, y, 0.003), (x * 5, 0.2, 1))
    for (la, lo), r, m in zip(((50, 58), (30, 68), (62, 82)), (0.062, 0.05, 0.046), (pk, wh, M_('petali_rossi', '#ff4d6d'))): p = surf(la, lo, 0.075); flower(r, m, ob, p, out(p) + V(0, 0, 0.12))
    p = surf(36, 60, 0.08)
    for k in range(3): sweep('pendente', [p + V(0.02 * k, 0, -0.01), p + V(0.03 + 0.02 * k, -0.09, 0)], 0.003, gold); ell('pendente', p + V(0.03 + 0.02 * k, -0.10 , 0), (0.012,) * 3, pk, seg=14)
    for s in SS:      # tabi bianchi e sandali di legno
        B = V(s * 0.095, 0, 0); fuse('tabi' + sd(s), [ell('a', B + V(0, 0.105, -0.04), (0.056, 0.06, 0.06)), ell('b', B + V(0, 0.09, 0.05), (0.062, 0.042, 0.10)), sweep('c', [B + V(0, 0.1, -0.03), B + V(0, 0.2, -0.02)], 0.052)], 0.006, 4, wh)
        ell('geta' + sd(s), B + V(0, 0.047, 0.02), (0.08, 0.016, 0.15), M_('legno', '#a8622f'));
        for z in (-0.05, 0.075): ell('geta_tacco' + sd(s), B + V(0, 0.022, z), (0.068, 0.024, 0.022), M_('legno', '#a8622f'))
        for q in SS: sweep('geta_laccio', [B + V(0, 0.105, 0.115), B + V(q * 0.034, 0.128, 0.07), B + V(q * 0.066, 0.07, 0.015)], 0.0095, r1)
def fata():
    g1, g2, g3 = M_('foglia_chiara', '#7be04f'), M_('foglia', '#2fb457'), M_('foglia_scura', '#1b8f4c'); wh, ye, pk = M_('petali_bianchi', '#fffdf5'), yellow, M_('petali_rosa', '#ff8fbf'); o = busto('corpetto', g2)
    for i in range(12): a = 2 * math.pi * i / 12; e = V(math.cos(a), 0, math.sin(a) * 0.84); sweep('corpetto_foglia', [e * 0.132 + V(0, 0.75, 0), e * 0.150 + V(0, 0.84, 0), e * 0.146 + V(0, 0.925, 0)], lambda t: 0.003 + 0.0125 * math.sin(math.pi * (0.15 + 0.85 * t)), (g1, g2)[i % 2], 2.6, e)
    for s in SS:
        for k in range(3): a = -0.6 + 0.6 * k; sweep('spallina' + sd(s), [V(s * 0.125, 0.92, 0), V(s * 0.19, 0.915, a * 0.09), V(s * 0.245, 0.845, a * 0.15)], lambda t: 0.004 + 0.012 * math.sin(math.pi * (0.1 + 0.88 * t)), (g2, g1, g2)[k], 2.8, (s * 0.5, 1, 0))
    for t, (n, L, y0, r0, m) in enumerate(((13, 0.27, 0.70, 0.10, g3), (12, 0.22, 0.705, 0.108, g2), (11, 0.16, 0.71, 0.114, g1))):    # gonna di foglie
        for i in range(n): a = 2 * math.pi * (i + t * 0.5) / n; e = V(math.cos(a), 0, math.sin(a) * 0.86); P0 = e * r0 + V(0, y0, 0); sweep('gonna_foglie', [P0, P0 + e * L * 0.42 + V(0, -L * 0.45, 0), P0 + e * L * 0.62 + V(0, -L, 0)], lambda t: 0.003 + 0.0155 * math.sin(math.pi * (0.1 + 0.89 * t)) ** 0.9, m, 2.7, e + V(0, 0.6, 0), n=12, res=6)
    for i in range(10): a = 2 * math.pi * i / 10; flower(0.026, (wh, pk)[i % 2], ye, (math.cos(a) * 0.132, 0.708, math.sin(a) * 0.112), (math.cos(a), 0.2, math.sin(a)))
    wm = mat('ali', '#bff4ff', 0.08, 1.0, glass=True); _p = next(n for n in wm.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); _p.inputs['Alpha'].default_value = 0.5; vn = M_('venature', '#ff9be8', 0.2, 1)
    for s in SS:
        for k, (L, W, a) in enumerate(((0.66, 0.19, 0.60), (0.46, 0.145, -0.40))):
            f = lambda u, v: V(s * (0.03 + (u * L) * math.cos(a) - v * W * math.sin(a)), 0.82 + u * L * math.sin(a) + v * W * math.cos(a), -0.20 - 0.10 * u); w = lambda u: math.sin(math.pi * u ** 0.75) ** 0.7 * (0.55 + 0.6 * u)
            mesh('ala' + sd(s), *grid([[f(i / 24, w(i / 24) * (j / 6 - 1)) for j in range(13)] for i in range(25)], False), wm)
            sweep('ala_bordo' + sd(s), [f(i / 20, w(i / 20)) for i in range(21)] + [f(i / 20, -w(i / 20)) for i in range(19, 0, -1)], 0.0052, vn, res=2)
            for v in (-0.45, 0, 0.45): sweep('ala_vena' + sd(s), [f(0.02, 0), f(0.4, v * w(0.4)), f(0.82, v * w(0.82))], (0.0045, 0.002), vn)
    ring = [surf(33 + 13 * (1 - math.cos(math.radians(lo))) / 2, lo, 0.07 + 0.05 * (1 - math.cos(math.radians(lo))) / 2) for lo in range(-180, 181, 15)]; sweep('corona', ring, 0.014, g3, cap=False)
    for i, p in enumerate(ring[:-1]):
        if i % 2: flower(0.042, (pk, wh, M_('petali_gialli', '#ffd84a'))[i // 2 % 3], ye if i // 2 % 3 != 2 else orange, p + out(p).normalized() * 0.012, out(p))
        else: ell('corona_foglia', p + out(p).normalized() * 0.01, (0.034, 0.016, 0.016), (g1, g2)[i // 2 % 2], (0, math.radians(i * 15), 0.5), 14)
    legs(skin); shoes('#2fb457', '#7be04f', 'scarpetta', sole='#1b8f4c')
    for s in SS:
        ell('ponpon' + sd(s), (s * 0.117, 0.125, 0.125), (0.026,) * 3, wh)
        for k in range(5): a = 2 * math.pi * k / 5; sweep('caviglia_foglia', [V(s * 0.1 + math.cos(a) * 0.05, 0.14, -0.03 + math.sin(a) * 0.05), V(s * 0.1 + math.cos(a) * 0.082, 0.185, -0.03 + math.sin(a) * 0.082)], lambda t: 0.004 + 0.009 * math.sin(math.pi * (0.2 + 0.78 * t)), g1, 2.2, (math.cos(a), 0, math.sin(a)))
def astronauta():
    w, gr, og, bl = M_('tuta_bianca', '#f7f9ff', 0.25, 0.8), M_('grigio', '#aab4cc', 0.2, 0.7, metal=0.6), M_('arancio_tuta', '#ff7a1a', 0.25, 0.9), M_('blu', '#2468ff', 0.2, 1); busto('tuta', w, (0.078, 0.070), 0.92, [(r * 1.12, y) for r, y in PF]); pants(w, 0.17, (0.096, 0.086))
    for e in (0.5, 0.74): cuffs('anello_braccio', 0.069, 0.0125, og if e == 0.5 else gr, e)
    cuffs('polsino', 0.062, 0.019, og, 0.92)
    for s in SS:
        for y in (0.41, 0.30): torus('anello_gamba' + sd(s), (s * 0.093, y, 0.0), 0.088, 0.088, 0.0125, gr if y > 0.35 else og)
        c = V(s * 0.352, 0.532, 0.052); fuse('guanto' + sd(s), [ell('g', c + V(0, 0, 0), (0.050, 0.062, 0.058)), ell('g', c + V(s * 0.004, -0.052, 0.012), (0.045, 0.045, 0.056)), sweep('g', [c + V(-s * 0.01, 0.0, 0.04), c + V(-s * 0.022, -0.035, 0.068)], 0.022)], 0.006, 5, w)
    torus('collo_anello', (0, 0.968, 0.0), 0.112, 0.108, 0.030, gr); torus('collo_riga', (0, 0.985, 0.0), 0.118, 0.114, 0.011, og); belt(0.665, 0.156, og, gr, 0.019)
    panel('pannello', [(0.865, -0.066, 0.066), (0.75, -0.066, 0.066)], bl, 0.016, 0.008)
    for k, c in enumerate(('#ff3b52', '#38e07b', '#ffd21a')): ell('spia', on(-0.036 + 0.036 * k, 0.785, 0.028), (0.0125, 0.0125, 0.008), M_('spia%d' % k, c, 0.1, 1, emit=0.6), seg=18)
    panel('schermo', [(0.850, -0.048, 0.048), (0.812, -0.048, 0.048)], M_('schermo', '#7ff0ff', 0.08, 1, emit=0.4), 0.026, 0.002)
    for s in SS: panel('spallina' + sd(s), [(0.935, s * 0.075, s * 0.10), (0.89, s * 0.082, s * 0.108)], og, 0.004, 0.003)
    p, n = around(TB, 28, 0.82, 0.004) if False else (on(0.105, 0.70, 0.004), V(0.4, 0, 1)); place(ell('stemma', (0, 0, 0), (0.026, 0.026, 0.006), bl), p, n); star(0.018, white, p + n.normalized() * 0.006, n, 0.4)
    fuse('zaino', [ell('z', (0, 0.80, -0.185), (0.115, 0.135, 0.062)), ell('z', (0.05, 0.80, -0.19), (0.07, 0.15, 0.06)), ell('z', (-0.05, 0.80, -0.19), (0.07, 0.15, 0.06))], 0.009, 6, w); ell('zaino_riga', (0, 0.84, -0.232), (0.09, 0.018, 0.024), og)
    for s in SS: sweep('tubo' + sd(s), [(s * 0.07, 0.74, -0.24), (s * 0.17, 0.72, -0.16), (s * 0.165, 0.70, 0.02), (s * 0.075, 0.74, 0.135)], 0.0125, gr)
    hband(gr, 0.016);
    for s in SS: ell('cuffia' + sd(s), surf(-4, s * 90, 0.075), (0.034, 0.062, 0.062), og); ell('cuffia_int' + sd(s), surf(-4, s * 90, 0.10), (0.018, 0.036, 0.036), w)
    a = surf(-10, 88, 0.09); sweep('microfono', [a, surf(-30, 62, 0.075), surf(-36, 34, 0.055)], 0.006, gr); ell('microfono', surf(-36, 32, 0.052), (0.017, 0.013, 0.013), dark)
    q = surf(84, 0, 0.07); sweep('antenna', [q, q + V(0.0, 0.10, 0.01), q + V(0.02, 0.19, 0.0)], (0.008, 0.005), gr); ell('antenna_luce', q + V(0.021, 0.205, 0), (0.026,) * 3, og); shoes('#f7f9ff', '#ff7a1a', h=0.19, sole='#aab4cc')
def guerriera():
    """Guerriera delle Piume, con la sciarpa zafferano: giubba blu trapuntata d'oro, spallacci di piume d'argento, diadema con le piume della cresta e una grossa treccia"""
    global TB
    bl, b2, cu = M_('manica_blu', '#27488c', 0.55, 0.2), M_('falda_blu', '#1b3268', 0.5, 0.3), M_('cuoio', '#6d4326', 0.4, 0.5); ag, a2, a3 = M_('argento', '#dfe6f4', 0.24, 0.45, metal=1.0), M_('piuma_argento', '#b9c5de', 0.3, 0.6), M_('piuma_blu', '#5f7fc6', 0.35, 0.6); ro, cr = M_('sciarpa', '#f6a11f', 0.5, 0.2), M_('panna', '#fff1d8', 0.5, 0.2)
    def losanga(u, v):      # trapunta: rombi gonfi, con la cucitura dorata
        p, q = (u * 14 + v * 5.5) % 1, (u * 14 - v * 5.5) % 1; e = min(p, 1 - p, q, 1 - q)
        if e < 0.045: return '#e3b552'
        t = min(1.0, (e - 0.045) / 0.32); return '#%02x%02x%02x' % tuple(int(lerp(a, b, t)) for a, b in ((24, 48), (44, 86), (92, 158)))
    o = lathe('giubba', [(r + (0.014 if r > 0.05 else 0), y) for r, y in PF], None, sz=0.84, n=72); texmat('trapunta', 512, 256, losanga, lambda x, y, z: ((math.atan2(z, x) / (2 * math.pi)) % 1, (y - 0.50) * 2.0), o, rough=0.5, coat=0.2); TB = bvh(o)
    for s in SS:
        P = [V(s * p.x, p.y, p.z) for p in armpts()]; sweep('manica_giubba' + sd(s), [V(s * 0.10, 0.895, 0), P[12], P[20], P[29]], (0.072, 0.058), bl); sweep('bracciale' + sd(s), [P[19], P[24], P[29]], (0.0755, 0.0670), cu); [cuff('bracciale_bordo' + sd(s), P[i], 0.0745 - 0.0008 * (i - 19), 0.0080, gold, P[min(32, i + 1)] - P[i - 1]) for i in (19, 29)]
    spalline((ag, a2, a3), 4, 4, 7, 0.074, 0.072, 0.046)
    sweep('abbottonatura', [on(0, y, 0.004) for y in (0.93, 0.86, 0.78, 0.71)], 0.0075, b2, 1.8, (0, 0, 1)); buttons((0.885, 0.825, 0.765), gold, r=0.0125); belt(0.672, 0.150, cu, None, 0.021); stellina('fibbia_stella', 0.036, 0.22, gold, V(0, 0.672, 0.146), (0, 0.05, 1), 0.35)
    for a0 in (64, 124, 184, 244, 304, 4): shell('gonna_falda', [(0.146, 0.665), (0.176, 0.58), (0.206, 0.46)], b2, a0, a0 + 52, 0.012, soft=4, n=16); sweep('gonna_orlo', [V(math.cos(a) * 0.202, 0.462, math.sin(a) * 0.202 * 0.84) for a in (math.radians(a0 + 52 * i / 10) for i in range(11))], 0.0085, gold, res=1)
    pants(M_('calzamaglia', '#39415f', 0.45, 0.3), 0.30, (0.078, 0.062)); shoes('#6d4326', '#fbf1df', h=0.31)
    for k, (y, r) in enumerate(((0.932, 0.122), (0.966, 0.111), (0.996, 0.100))): torus('sciarpa', (0, y, 0.006), r, r * 0.94, 0.035, ro, (0.10 - 0.1 * k, 0, 0.05 * (k - 1)))
    for x, L, z in ((-0.055, 0.23, 0.155), (-0.105, 0.16, 0.140)):
        q = [V(x, 0.950, 0.118), V(x - 0.010, 0.935 - L * 0.45, z + 0.010), V(x - 0.016, 0.935 - L, z + 0.004)]; sweep('sciarpa_coda', q, (0.019, 0.024), ro, 2.0, (0, 0, 1)); f = q[1].lerp(q[2], 0.55); sweep('sciarpa_riga', [f, f.lerp(q[2], 0.15), f.lerp(q[2], 0.30)], 0.0290, cr, 2.0, (0, 0, 1), res=3); [sweep('frangia', [q[2] + V(0.015 * j, -0.012, 0), q[2] + V(0.018 * j, -0.044, 0)], 0.0055, ro) for j in (-2, -1, 0, 1, 2)]
    D = [V(-0.05, 0.955, -0.115), V(-0.12, 0.885, -0.215), V(-0.17, 0.745, -0.315), V(-0.25, 0.655, -0.395), V(-0.30, 0.600, -0.470)]; sweep('sciarpa_dietro', D, (0.026, 0.036), ro, 2.3, (0, 0.6, -1)); sweep('sciarpa_dietro', [D[3].lerp(D[4], 0.25), D[3].lerp(D[4], 0.60)], 0.0355, cr, 2.3, (0, 0.6, -1), res=2)
    sweep('diadema', [surf(31 + 4 * math.cos(math.radians(lo)), lo, 0.066) for lo in range(-104, 105, 13)], 0.0085, gold, 1.7, out); ell('diadema_gemma', surf(35.5, 0, 0.074), (0.017, 0.022, 0.010), M_('zaffiro', '#2f6bff', 0.05, 1), seg=22)
    for s in SS:
        b = surf(28, s * 82, 0.070)
        for k, (m, L) in enumerate(((yellow, 0.20), (orange, 0.165), (yellow, 0.125))): penna('diadema_piuma' + sd(s), b + V(0, -0.012 * k, -0.018 * k), (s * (0.42 + 0.10 * k), 0.95 - 0.28 * k, -0.62 - 0.10 * k), L, 0.050, m, (s, 0.1, 0.5), 0.12)
def monaca():
    """Monaca stregona: cappa lilla col cappuccio, le fasi della luna d'argento sul petto, maniche larghe viola e una lanternina alla cintura"""
    li, vi, v2 = M_('cappa_lilla', '#b9a3e6', 0.45, 0.35), M_('tonaca', '#6a4bb0', 0.42, 0.4), M_('viola_scuro', '#43307c', 0.4, 0.45); ag, pe = M_('argento', '#e6ebf6', 0.18, 0.5, metal=1.0), M_('perla', '#fbf6ff', 0.12, 1); lu = mat('luce_lanterna', '#ffd879', 0.3, 0.4, emit=1.2)
    busto('tonaca', vi, (0.064, 0.066), 0.6); GP = [(0.124, 0.69), (0.158, 0.55), (0.185, 0.35), (0.205, 0.15)]; shell('tonaca_gonna', GP, vi, th=0.012, wave=0.008, nw=8, sz=0.88); hem('tonaca_orlo', 0.203, 0.152, 0.011, li, 0.88, 0.008); f = sulprofilo(GP, 0.88, 0.008, 8)
    for i in range(12): p, n = f(15 + 30 * i, 0.215 + 0.035 * (i % 2), 0.002); star(0.016, ag, p, n, 0.35, 'tonaca_stella')
    for s in SS:
        P = [V(s * p.x, p.y, p.z) for p in armpts()]; sweep('manica_larga' + sd(s), [P[9], P[17], P[25], P[31]], (0.062, 0.092), vi); cuff('bordo_manica' + sd(s), P[31], 0.087, 0.0115, li, P[31] - P[25]); cuff('bordo_manica_filo' + sd(s), P[29], 0.088, 0.0045, ag, P[31] - P[25])
    # cappuccio: gira intorno al viso, scende sulle spalle e finisce a punta morbida sulla nuca
    bordo = hl([(0, 60), (22, 55), (42, 40), (58, 16), (70, -14), (84, -44), (120, -58), (180, -60)]); c = cap(bordo, 0.104, True); sp = shell('s', [(0.150, 1.055), (0.182, 0.985), (0.220, 0.910), (0.242, 0.835)], li, 122, 418, 0.020, 0.90)
    fuse('cappuccio', [c, sp, sweep('p', [surf(66, 180, 0.05), surf(52, 180, 0.12), surf(34, 180, 0.17), surf(20, 180, 0.185)], (0.105, 0.030))], 0.0075, 5, li)
    giro = [surf(bordo(lo) - 1.0, lo, 0.096) for lo in range(-88, 89, 8)]; sweep('cappuccio_bordo', giro, 0.0145, v2, 1.3, out); sweep('cappuccio_filo', [surf(bordo(lo) + 4.0, lo, 0.116) for lo in range(-86, 87, 8)], 0.0045, ag, 1.4, out)
    falce('cappuccio_luna', V(0, 1.612, 0.226), 0.030, 0.0095, ag, V(0, 0.42, 1), 90)
    # le fasi della luna, in fila sul petto lungo una catenella
    kt = [V(x, 0.900 - 0.052 * math.cos(x / 0.088 * math.pi / 2), 0) for x in (-0.088, -0.066, -0.044, -0.022, 0, 0.022, 0.044, 0.066, 0.088)]; sweep('catena', [on(p.x, p.y, 0.012) for p in kt], 0.0035, ag)
    for i, r, g_ in ((1, 0.0125, 180), (2, 0.0150, 180), (6, 0.0150, 0), (7, 0.0125, 0)): falce('luna', on(kt[i].x, kt[i].y - 0.012, 0.016), r, 0.0050 + 0.0012 * (i in (2, 6)), ag, giro=g_)
    q = on(0, kt[4].y - 0.022, 0.017); ell('luna_piena', q, (0.024, 0.024, 0.009), pe, seg=24); torus('luna_giro', q, 0.0245, 0.0245, 0.0042, ag, (math.pi / 2, 0, 0), 28, 8)
    torus('cordone', (0, 0.690, 0), 0.137, 0.117, 0.0115, ag)
    for x, L in ((0.030, 0.20), (0.052, 0.155)): sweep('cordone_capo', [(x, 0.690, 0.122), (x + 0.004, 0.690 - L * 0.5, 0.150), (x + 0.006, 0.690 - L, 0.166)], 0.0068, ag); ell('cordone_nappa', (x + 0.006, 0.675 - L, 0.168), (0.012, 0.022, 0.012), li, seg=14)
    l = V(-0.165, 0.560, 0.085); sweep('lanterna_gancio', [(-0.125, 0.690, 0.075), (-0.160, 0.668, 0.086), l + V(0, 0.055, 0)], 0.0045, gold); lathe('lanterna', [(0.001, 0.058), (0.016, 0.050), (0.034, 0.030), (0.036, 0.026), (0.030, 0.022)], gold, l, n=24, soft=0); ell('lanterna_luce', l + V(0, -0.005, 0), (0.0235, 0.029, 0.0235), lu, seg=18); lathe('lanterna', [(0.001, -0.046), (0.030, -0.044), (0.035, -0.034), (0.029, -0.028), (0.001, -0.028)], gold, l, n=24, soft=0)
    for i in range(5): a = 2 * math.pi * i / 5; sweep('lanterna_asta', [l + V(math.cos(a) * 0.029, 0.026, math.sin(a) * 0.029), l + V(math.cos(a) * 0.029, -0.032, math.sin(a) * 0.029)], 0.0030, gold, n=8, res=1)
    legs(M_('calze', '#efe6ff')); shoes('#43307c', '#b9a3e6', 'scarpa', sole='#2a1d52')
def felina(devil=False):
    k = mat('tuta_lucida', '#15131c' if devil else '#2f2560', 0.16, 1.0); busto('tuta', k, (0.062, 0.053), 0.97); pants(k, 0.16, (0.077, 0.06)); acc_ = M_('rosso_lucido', '#ff1f45', 0.12, 1) if devil else gold
    belt(0.69, 0.134, acc_, None if devil else gold, 0.014); cuffs('polsino', 0.045, 0.0125, acc_, 0.97); shoes('#15131c', '#ff1f45' if devil else '#ffc02e', h=0.33)
    if devil:
        shell('colletto_alto', [(0.112, 1.03), (0.094, 0.985), (0.084, 0.95)], k, 128, 412, 0.012); hem_ = None; panel('scollo', [(0.93, -0.05, 0.05), (0.87, -0.028, 0.028), (0.82, -0.002, 0.002)], acc_, 0.004, 0.004)
        def heart(p, r, d=(0, 0, 1)):
            q = lambda t: (0.062 * r * 16 * math.sin(t) ** 3, 0.062 * r * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))); R_ = [[V(q(t)[0] * f, q(t)[1] * f, z * r) for t in (2 * math.pi * i / 48 for i in range(48))] for f, z in ((0.001, 0.34), (0.45, 0.31), (0.8, 0.2), (1, 0), (0.8, -0.2), (0.45, -0.31), (0.001, -0.34))]; return place(mesh('cuore', *grid(R_), acc_), p, d)
        heart(on(0, 0.785, 0.014), 0.034)
        for s in SS:
            sweep('spallina_punta' + sd(s), [(s * 0.12, 0.915, 0), (s * 0.20, 0.935, 0), (s * 0.29, 1.0, -0.01)], lambda t: 0.062 * (1 - t) ** 0.8 + 0.006, k); b = surf(60, s * 34, 0.05); sweep('corno' + sd(s), [b - V(0, 0.03, 0), b + V(s * 0.045, 0.06, 0.01), b + V(s * 0.055, 0.13, 0.015), b + V(s * 0.03, 0.185, 0.02)], lambda t: 0.042 * (1 - t) ** 0.7 + 0.004, acc_)
            for j, (x, y) in enumerate(((0.36, 0.98), (0.40, 0.84), (0.31, 0.74))): sweep('ala_osso' + sd(s), [(s * 0.03, 0.85, -0.17), (s * x * 0.6, 0.90 - 0.04 * j, -0.25), (s * x, y, -0.29)], (0.011, 0.005), k)
            F = [V(s * 0.03, 0.85, -0.17), V(s * 0.20, 0.965, -0.24), V(s * 0.36, 0.98, -0.29), V(s * 0.345, 0.89, -0.28), V(s * 0.40, 0.84, -0.29), V(s * 0.32, 0.80, -0.275), V(s * 0.31, 0.74, -0.29), V(s * 0.18, 0.76, -0.235)]; o = mesh('ala' + sd(s), [sum(F, V(0, 0, 0)) / 8] + F, [(0, 1 + i, 1 + (i + 1) % 8) for i in range(8)], acc_); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = 0.008; bake(o)
        tail([(0, 0.60, -0.09), (-0.05, 0.47, -0.25), (-0.20, 0.44, -0.33), (-0.31, 0.58, -0.32), (-0.30, 0.72, -0.28)], (0.018, 0.010), k); heart((-0.30, 0.755, -0.275), 0.052)
        for y in (0.42, 0.34):
            for s in SS: torus('fascia_gamba' + sd(s), (s * 0.09, y + 0.03, 0.003), 0.077, 0.077, 0.0075, acc_)
    else:
        ears(k, M_('viola_lucido', '#8a3cff', 0.12, 1), 0.15)
        torus('collare', (0, 0.968, 0.004), 0.079, 0.073, 0.015, gold, (0.12, 0, 0)); ell('campanella', (0, 0.932, 0.104), (0.026,) * 3, gold); tail([(0, 0.60, -0.09), (-0.04, 0.48, -0.26), (-0.19, 0.48, -0.36), (-0.29, 0.66, -0.35), (-0.24, 0.84, -0.30)], lambda t: 0.028 + 0.006 * t, k, res=14)
        sweep('zip', [on(0, y, 0.004) for y in (0.93, 0.86, 0.78, 0.71)], 0.0055, gold); ell('zip_tiretto', on(0, 0.90, 0.014), (0.0125, 0.017, 0.006), gold)
        for s in SS: sweep('cucitura' + sd(s), [on(s * x, y, 0.002) for x, y in ((0.088, 0.92), (0.068, 0.82), (0.07, 0.72))], 0.0045, M_('viola_lucido', '#8a3cff', 0.12, 1)); fuse('marsupio' + sd(s), [ell('q', (s * 0.142, 0.665, 0.03), (0.03, 0.042, 0.045))], 0.006, 1, M_('viola_lucido', '#8a3cff', 0.12, 1))
def diavoletta(): felina(True)
def rosehair(rr, rd):
    for (la, lo), r in (((56, 58), 0.066), ((36, 72), 0.052)): p = surf(la, lo, 0.085); rose(r, rr, rd, p, out(p) + V(0, 0, 0.14))
def dama():
    k, rd, rr = M_('velluto_nero', '#1b1722', 0.28, 0.7), M_('rosso_scuro', '#a3122e', 0.22, 0.9), M_('rosa_rossa', '#e81a3c', 0.22, 0.9); busto('corpetto', k, (0.06, 0.05), 0.95); cuffs('polsino', 0.050, 0.017, rd, 0.95)
    for s in SS: fuse('manica_sbuffo' + sd(s), [ell('p', (s * 0.172, 0.872, 0), (0.084, 0.076, 0.08), rot=(0, 0, s * 0.75))], 0.007, 2, k); cuff('fascia_manica' + sd(s), (s * 0.225, 0.812, -0.01), 0.057, 0.0125, rd, (s * 0.7, -0.72, 0))
    for (P, w), m in zip((([(0.13, 0.62), (0.235, 0.32), (0.285, 0.10)], 0.018), ([(0.126, 0.66), (0.20, 0.47), (0.250, 0.30)], 0.016), ([(0.122, 0.70), (0.170, 0.59), (0.212, 0.48)], 0.014)), (k, k, k)): shell('gonna', P, m, wave=w, nw=10); hem('balza', P[-1][0] - 0.001, P[-1][1] + 0.002, 0.016, rd, wave=w, nw=10)
    panel('pettorina', [(0.90, -0.052, 0.052), (0.80, -0.036, 0.036), (0.71, -0.02, 0.02)], rd, 0.004, 0.004)
    for y in (0.875, 0.835, 0.795, 0.755): w = lerp(0.028, 0.05, (y - 0.75) / 0.15); [sweep('laccetto', [on(-s * w, y + 0.014, 0.012), on(0, y, 0.014), on(s * w, y - 0.014, 0.012)], 0.0038, gold) for s in SS]
    torus('fascia', (0, 0.70, 0), 0.131, 0.111, 0.017, rd); rose(0.036, rr, rd, (0.0, 0.705, 0.128), (0, 0.1, 1)); shell('colletto', [(0.104, 1.01), (0.094, 0.985), (0.088, 0.95)], k, 120, 420, 0.010); ell('cammeo', (0, 0.948, 0.098), (0.019, 0.023, 0.009), rr); torus('cammeo_bordo', (0, 0.948, 0.097), 0.021, 0.025, 0.0055, gold, (math.pi / 2, 0, 0), 28, 8)
    hband(gold, 0.012); rosehair(rr, rd); legs(k); shoes('#1b1722', '#a3122e', h=0.24)
def abito_nero():
    """abito nero da sera: corpetto a cuore senza spalline, girocollo dorato con spine, gonna lunga dietro e aperta davanti con fodera rossa, guanti e stivali alti neri, rose dorate"""
    k = mat('abito_nero', '#16131b', 0.24, 0.85); rd = M_('fodera_rossa', '#d0122f', 0.25, 0.8); rr = M_('rosa_rossa', '#e81a3c', 0.2, 1); go = M_('oro_rosa', '#ffbf4d', 0.15, 0.5, metal=1.0)
    global TB
    o = lathe('busto_pelle', PF, skin, sz=0.84); TB = bvh(o);
    # corpetto: il bordo superiore disegna un cuore davanti e scende dietro
    def edge(a):
        f = math.sin(a); x = math.cos(a); return 0.872 + 0.034 * math.exp(-((abs(x) - 0.42) / 0.24) ** 2) * max(0, f) - 0.026 * math.exp(-(x / 0.13) ** 2) * max(0, f) - 0.06 * max(0, -f)
    pr = catmull([(r, y, 0) for r, y in PF], 6); rad = lambda y: next((lerp(a.x, b.x, (y - a.y) / max(1e-6, b.y - a.y)) for a, b in zip(pr, pr[1:]) if a.y <= y <= b.y and b.y > a.y), 0.1)
    g = [[V((rad(y) + d) * math.cos(a), y, (rad(y) + d) * math.sin(a) * 0.84) for a in (2 * math.pi * j / 96 for j in range(96)) for y in (lerp(0.565, edge(a), t),)] for t, d in [(i / 20, 0.009) for i in range(21)] + [(1.004, 0.0), (0.97, -0.004)]]; mesh('corpetto', *grid(g), k)
    sweep('corpetto_bordo', [V((rad(edge(a)) + 0.0085) * math.cos(a), edge(a), (rad(edge(a)) + 0.0085) * math.sin(a) * 0.84) for a in (2 * math.pi * j / 72 for j in range(73))], 0.0052, go, res=2, cap=False)
    # gonna asimmetrica: davanti aperta e corta, dietro lunga fino a terra; fodera rossa all'interno
    def skirt(name, d, m, th):
        A0, A1, N_, L_ = 98, 442, 120, 22; rows = []
        def pt(i, j, dd):
            a = math.radians(lerp(A0, A1, j / N_)); u = abs(2 * j / N_ - 1); t = i / L_; yb = lerp(0.085, 0.40, u ** 2.6); y = lerp(0.70, yb, t); f = 0.125 + 0.165 * ((0.70 - y) / 0.6) ** 0.85 + 0.016 * t * math.sin(9 * a) + 0.012 * smooth((t - 0.8) / 0.2)
            return V((f + dd) * math.cos(a), y, (f + dd) * math.sin(a) * 0.86 - 0.05 * t * (1 - u))
        for i, dd in [(i, d) for i in range(L_ + 1)] + [(i, d - th) for i in range(L_, -1, -1)] + [(0, d)]: rows.append([pt(i, j, d - th / 2 if j in (0, N_) else dd) for j in range(N_ + 1)])
        mesh(name, *grid(rows, False), m); return pt
    pt = skirt('gonna_nera', 0.010, k, 0.007); skirt('gonna_fodera', 0.0025, rd, 0.006)
    sweep('gonna_bordo', [pt(22, j, 0.004) for j in range(0, 121)], 0.0085, go, res=1);
    for j in (0, 120): sweep('gonna_apertura', [pt(i, j, 0.004) for i in range(0, 23, 2)], 0.0055, go, res=2)
    fuse('pantaloncini', [ell('b', (0, 0.56, 0), (0.128, 0.085, 0.108))] + [sweep('g', [(s * 0.07, 0.55, 0), (s * 0.084, 0.45, 0.004)], (0.072, 0.074)) for s in SS], 0.0075, 6, k)
    torus('cintura', (0, 0.70, 0), 0.136, 0.115, 0.011, go); rose(0.040, go, M_('oro_scuro', '#e08a1f', 0.18, 0.5, metal=1.0), (0.078, 0.70, 0.108), (0.55, 0.1, 1))
    for s in SS:      # bretelle verso il girocollo, guanti lunghi senza dita, stivali alti
        sweep('bretella' + sd(s), [on(s * 0.062, 0.895, 0.006), on(s * 0.052, 0.93, 0.007), V(s * 0.048, 0.968, 0.068)], (0.0085, 0.006), k, 1.8, (0, 0.3, 1)); P = [V(s * p.x, p.y, p.z) for p in armpts()]; sweep('guanto' + sd(s), [P[15], P[21], P[27], P[32], P[32] + (P[32] - P[29]).normalized() * 0.045], (0.0525, 0.047), k); cuff('guanto_bordo' + sd(s), P[15], 0.051, 0.0065, go, P[17] - P[14])
        sweep('stivale_alto' + sd(s), [(s * 0.088, 0.415, 0.003), (s * 0.095, 0.28, 0.006), (s * 0.1, 0.12, -0.033)], (0.0665, 0.055), k); torus('stivale_bordo' + sd(s), (s * 0.088, 0.415, 0.003), 0.066, 0.066, 0.0075, go)
    torus('girocollo', (0, 0.975, -0.003), 0.071, 0.071, 0.0135, k); torus('girocollo_oro', (0, 0.960, -0.002), 0.075, 0.075, 0.0052, go)
    for i in range(9): a = math.radians(30 + 15 * i); e = V(math.cos(a), 0, math.sin(a)); sweep('spina', [e * 0.074 + V(0, 0.958, -0.002), e * 0.092 + V(0, 0.944 - 0.012 * math.sin(a) ** 6, -0.002), e * 0.100 + V(0, 0.924 - 0.018 * math.sin(a) ** 6, 0)], lambda t: 0.0078 * (1 - t) + 0.001, go)
    legs(skin); shoes('#16131b', '#ffbf4d', 'scarpa', sole='#16131b'); hband(go, 0.0125); rosehair(rr, rd)
    p = surf(34, 72, 0.10); [sweep('spillone', [p + V(0.0, 0.0, 0.01), p + V(0.05 + 0.03 * q, -0.07 - 0.03 * q, 0.02)], lambda t: 0.0068 * (1 - t) + 0.001, go) for q in (0, 1)]
def mirtilla():
    """Mirtilla: la piccola raccoglitrice di mirtilli. Basco di feltro fatto come un mirtillo (con la coroncina a stella e la fogliolina), maglietta a righe blu, salopette di jeans con la toppa a calopsita, stivali di gomma gialli"""
    global TB
    je, jc, cu = M_('jeans', '#5480c9', 0.62, 0.10), M_('jeans_chiaro', '#a9c6ee', 0.62, 0.10), M_('cucitura', '#ffcf6e', 0.5, 0.2); wh, st = M_('maglia', '#fffaf1', 0.62, 0.10), M_('maglia_righe', '#33449c', 0.62, 0.10); ot = M_('bottone_ottone', '#ffcb52', 0.22, 0.5, metal=1.0)
    # ---- maglietta a fasce: ogni riga e' un anello suo, attaccato al vicino (niente strati sovrapposti: cosi' non si rompe quando il gioco alleggerisce il modello)
    o = fuse('sagoma', [lathe('t', PR, sz=0.84)] + [ell('s', (s * 0.118, 0.892, -0.002), (0.062, 0.050, 0.064)) for s in SS], 0.0075, 7, wh); TB = bvh(o); bpy.data.objects.remove(o)
    def fasce(nome, righe, tagli):      # righe = anelli di punti; tagli = [(da, a, materiale)]
        for a, b, m in tagli: q = mesh(nome, *grid(righe[a:b + 1]), m); q['liscio'] = 1; q['conta'] = 6.0; q['peso'] = 6.0
    anello = lambda y: [(lambda h: V(h.x, h.z, -h.y))(TB.ray_cast(G(V(0, y, 0) + V(math.cos(a), 0, math.sin(a)) * 0.6), G(V(-math.cos(a), 0, -math.sin(a))))[0]) for a in (2 * math.pi * j / 32 for j in range(32))]
    Y_ = [0.966, 0.955, 0.946, 0.939, 0.930, 0.919]; TG = [(0, 5, wh)]
    for c_ in (0.906, 0.859, 0.812, 0.765, 0.718): Y_ += [c_ + 0.012, c_ - 0.012]; n_ = len(Y_); TG += [(n_ - 3, n_ - 2, wh), (n_ - 2, n_ - 1, st)]
    Y_ += [0.660, 0.600]; n_ = len(Y_); TG += [(n_ - 3, n_ - 1, wh)]; fasce('maglia', [anello(y) for y in Y_], TG); o = lathe('maglia_sotto', [(max(0.02, r - 0.011), y) for r, y in PR], wh, sz=0.84); o['liscio'] = 1; o['conta'] = 0.6      # sotto, perche' dalle ascelle non si veda attraverso
    for s in SS:
        P = [V(s * p.x, p.y, p.z) for p in catmull([(0.10, 0.90, 0), (0.13, 0.905, 0), (0.235, 0.80, -0.012), (0.31, 0.69, 0), (0.348, 0.585, 0.04)], 16)]; n_ = int(len(P) * 0.60); R_ = lambda i: lerp(0.0690, 0.0585, i / n_); righe = []; I_ = [8, 13, 18, 22, 25, 29, 32, n_]
        for i in I_: d_ = (P[i + 1] - P[i - 1]).normalized(); f_ = V(0, 0, 1); f_ = (f_ - d_ * f_.dot(d_)).normalized(); u_ = d_.cross(f_); righe.append([P[i] + (u_ * math.cos(a) + f_ * math.sin(a)) * R_(i) for a in (2 * math.pi * j / 22 for j in range(22))])
        fasce('manica' + sd(s), righe, [(0, 3, wh), (3, 4, st), (4, 5, wh), (5, 6, st), (6, 7, wh)]); cuff('manica_bordo' + sd(s), P[n_], R_(n_) - 0.004, 0.0085, st, P[n_] - P[n_ - 3])
    torus('colletto', (0, 0.960, 0.004), 0.082, 0.074, 0.0125, st, (0.14, 0, 0))
    # ---- salopette
    if PILOTA: pants(je, 0.205, (0.088, 0.083), jc)
    else:      # la bimba del vagoncino: le gambe sono un pezzo a parte
        fuse('pantaloni', [ell('b', (0, 0.545, 0), (0.156, 0.085, 0.13))] + [sweep('g', [(s * 0.077, 0.53, 0), (s * 0.084, 0.45, 0.003)], 0.088) for s in SS], 0.0075, 6, je)
        for s in SS: sweep('gamba_jeans' + sd(s), [(s * 0.083, 0.47, 0.002), (s * 0.090, 0.35, 0.004), (s * 0.098, 0.205, -0.018)], (0.088, 0.082), je); cuff('gamba_risvolto' + sd(s), (s * 0.098, 0.209, -0.018), 0.081, 0.0125, jc, (s * 0.05, -1, -0.15))
    shell('salopette_vita', [(0.1660, 0.690), (0.1730, 0.655), (0.1750, 0.610), (0.1715, 0.565), (0.1610, 0.530)], je, th=0.008, n=80)
    BP = [(0.872, -0.068, 0.068), (0.80, -0.080, 0.080), (0.72, -0.102, 0.102), (0.660, -0.128, 0.128)]; panel('pettorina', BP, je, 0.0085, 0.004, n=24, k=14); panel('pettorina_dietro', [(0.800, -0.034, 0.034), (0.74, -0.068, 0.068), (0.660, -0.128, 0.128)], je, 0.0085, 0.004, True, n=20, k=14)
    def bordo(y):
        for a, b in zip(BP, BP[1:]):
            if b[0] <= y <= a[0]: return lerp(a[2], b[2], (a[0] - y) / (a[0] - b[0]))
        return BP[-1][2]
    sweep('cucitura', [on(-(bordo(y) - 0.0085), y, 0.0135) for y in (0.67, 0.72, 0.78, 0.83, 0.860)] + [on(x, 0.8625, 0.0140) for x in (-0.030, 0.0, 0.030)] + [on(bordo(y) - 0.0085, y, 0.0135) for y in (0.860, 0.83, 0.78, 0.72, 0.67)], 0.0019, cu, res=3, n=8)
    nb = lambda p: V(p[0] * 0.45, max(0.0, p[1] - 0.905) * 7, p[2])      # le bretelle: piatte, sopra le spalle e incrociate dietro
    for s in SS:
        sweep('bretella' + sd(s), [on(s * 0.050, 0.852, 0.0150), on(s * 0.060, 0.895, 0.0125), on(s * 0.070, 0.930, 0.0110), V(s * 0.080, 0.968, 0.018), V(s * 0.078, 0.966, -0.030), on(s * 0.062, 0.920, 0.0110, True), on(s * 0.030, 0.855, 0.0125, True), on(-s * 0.012, 0.785, 0.0150 + 0.003 * (s > 0), True)], 0.0060, je, 2.9, nb, 14, 6)
        ell('bottone', on(s * 0.050, 0.853, 0.0225), (0.0145, 0.0145, 0.0065), ot, seg=20); panel('tasca' + sd(s), [(0.628, s * 0.060, s * 0.118), (0.570, s * 0.064, s * 0.122), (0.556, s * 0.080, s * 0.108)], jc, 0.030, 0.003, n=8) if False else None
    panel('taschino', [(0.786, -0.046, 0.046), (0.735, -0.046, 0.046), (0.712, -0.040, 0.040), (0.704, -0.020, 0.020)], jc, 0.0150, 0.0035, n=14, k=10); sweep('cucitura', [on(x, y, 0.0200) for x, y in ((-0.039, 0.778), (0.0, 0.778), (0.039, 0.778))], 0.0017, cu, res=4, n=8)
    # toppa: il musetto di una calopsita
    p = on(0, 0.747, 0.0215); ya, ar, gr, ne = M_('toppa_gialla', '#ffd84a', 0.6, 0.1), M_('toppa_arancio', '#ff8a2e', 0.6, 0.1), M_('toppa_grigia', '#8d90a6', 0.6, 0.1), M_('toppa_nera', '#1c1620', 0.3, 0.6)
    ell('toppa', p, (0.0215, 0.0200, 0.0050), ya, seg=24); [ell('toppa', p + V(k * 0.0125, -0.0055, 0.0038), (0.0060, 0.0058, 0.0026), ar, seg=14) for k in SS]; [ell('toppa', p + V(k * 0.0088, 0.0050, 0.0044), (0.0030, 0.0032, 0.0020), ne, seg=12) for k in SS]; ell('toppa', p + V(0, -0.0045, 0.0050), (0.0045, 0.0058, 0.0032), gr, seg=12)
    for k in (-1, 0, 1): penna('toppa', p + V(k * 0.004, 0.016, 0.0015), (k * 0.30, 1, 0), 0.0240 - 0.004 * abs(k), 0.0100, ya, (0, 0, 1), 0.05, 8, 3)
    shoes('#ffc626', '#ffe48a', 'boot', 0.190, '#e39b12')
    # ---- basco: un mirtillo di feltro, appoggiato un po' indietro e di lato
    from mathutils import Euler
    be, cs, fo, f2 = mat('basco', '#ffffff', 0.82, 0.0, vc=True), mat('basco_corona', '#ffffff', 0.75, 0.0, vc=True), M_('foglia', '#56b347', 0.5, 0.2), M_('foglia_vena', '#2f8a3a', 0.5, 0.2)
    O_ = C + V(-0.012, 0.194, -0.040); Q_ = Euler((-0.19, 0.0, 0.17)).to_matrix(); w_ = lambda p: O_ + Q_ @ V(*p); i_ = Q_.transposed()
    PB = catmull([(0.226, 0.016, 0), (0.232, -0.012, 0), (0.256, -0.022, 0), (0.290, 0.000, 0), (0.322, 0.046, 0), (0.332, 0.100, 0), (0.312, 0.156, 0), (0.262, 0.200, 0), (0.185, 0.228, 0), (0.100, 0.240, 0), (0.060, 0.236, 0), (0.001, 0.232, 0)], 5); rows = []
    for i, c_ in enumerate(PB):
        k = smooth((c_.x - 0.20) / 0.12) * smooth(c_.y / 0.03 + 0.4); rows.append([w_(((c_.x + k * (0.007 * math.sin(3 * a + 0.6) + 0.003 * math.sin(7 * a + 2.0))) * math.cos(a), c_.y - 0.020 * k * max(0, math.cos(a - 2.6)) + 0.004 * k * math.sin(5 * a), (c_.x + k * 0.007 * math.sin(3 * a + 0.6)) * math.sin(a) * 0.985)) for a in (2 * math.pi * j / 108 for j in range(108))])
    b = mesh('basco', *grid(rows), be); b['conta'] = 2.4; sc, me_, ch = hexc('#1f2563'), hexc('#3a449e'), hexc('#a3b2ea')
    def tinta(x, y, z):      # la pruina: il velo chiaro che hanno i mirtilli, piu' forte in alto e a chiazze larghe
        p = i_ @ (V(x, y, z) - O_); r = math.hypot(p.x, p.z); a = math.atan2(p.z, p.x); v_ = 0.60 + 0.26 * math.sin(2 * a + 1.3 + 7 * r) + 0.18 * math.sin(5 * a - 16 * r + 9 * p.y); c = mix(sc, me_, smooth((p.y + 0.016) / 0.075)); return mix(mix(c, ch, 0.74 * max(0, v_) * smooth((p.y - 0.050) / 0.120)), sc, 0.60 * smooth((0.110 - r) / 0.040) * smooth((p.y - 0.15) / 0.05))
    paint(b, tinta); sweep('basco_bordo', [w_((math.cos(a) * 0.248, -0.010, math.sin(a) * 0.248 * 0.985)) for a in (2 * math.pi * j / 48 for j in range(49))], 0.0165, M_('basco_fascia', '#2c378c', 0.7, 0.08), 1.0, None, 12, 1, False)
    p5 = lambda a: ((1 + math.cos(5 * a + 0.5)) / 2) ** 0.72; RC = []      # la coroncina: cinque punte che si aprono, come in cima ai mirtilli veri
    for r0, r1, y0, y1 in ((0.001, 0, 0.229, 0), (0.038, 0, 0.231, 0), (0.049, 0.004, 0.238, 0.010), (0.055, 0.030, 0.247, 0.048), (0.061, 0.034, 0.249, 0.050), (0.067, 0.032, 0.245, 0.044), (0.069, 0.010, 0.232, 0.010)): RC.append([w_((math.cos(a) * (r0 + r1 * p5(a)), y0 + y1 * p5(a), math.sin(a) * (r0 + r1 * p5(a)))) for a in (2 * math.pi * j / 90 for j in range(90))])
    o = mesh('basco_corona', *grid(RC), cs); paint(o, lambda x, y, z: (lambda p: mix(mix(hexc('#141a48'), hexc('#333f92'), smooth((math.hypot(p.x, p.z) - 0.036) / 0.030)), hexc('#93a3e2'), 0.75 * smooth((p.y - 0.262) / 0.034)))(i_ @ (V(x, y, z) - O_)))
    for a, L, W_ in ((0.62, 0.185, 0.104), (2.75, 0.130, 0.078)):      # due foglioline con la vena
        d = V(math.cos(a), 0.34, math.sin(a)); q0 = V(math.cos(a) * 0.066, 0.238, math.sin(a) * 0.066); nn = Q_ @ V(-math.cos(a) * 0.34, 1, -math.sin(a) * 0.34); penna('basco_foglia', w_(q0), Q_ @ d, L, W_, fo, nn, -0.10, 12, 6); u_ = (Q_ @ d).normalized(); k_ = (nn - u_ * nn.dot(u_)).normalized()
        sweep('basco_vena', [(lambda f: V(f.x, f.z, -f.y))(bpy.data.objects['basco_foglia' if a < 1 else 'basco_foglia.001'].matrix_world @ bvh(bpy.data.objects['basco_foglia' if a < 1 else 'basco_foglia.001']).ray_cast(G(w_(q0) + u_ * L * t + k_ * 0.2), G(-k_))[0]) + k_ * 0.0006 for t in (0.06, 0.20, 0.36, 0.54, 0.72, 0.88)], lambda t: 0.0040 * (1 - 0.7 * t), f2, 1.0, None, 8, 4)
def laguna():
    """Agente Laguna: l'investigatore della laguna. Trench blu petrolio col bavero alzato e la mantellina, cravatta corallo a pois, lente nel taschino, barchetta di carta sul risvolto, stivali corallo da acqua alta, occhiali tondi, barba corta"""
    import random
    pe, pc, ps = M_('trench', '#1d6f7d', 0.55, 0.18), M_('trench_chiaro', '#2f93a0', 0.55, 0.18), M_('trench_scuro', '#0f4450', 0.55, 0.18); co, cr, ot = M_('corallo', '#f4694e', 0.42, 0.35), M_('camicia', '#fff8ea', 0.5, 0.2), M_('ottone', '#e2b04a', 0.24, 0.5, metal=1.0)
    busto('giacca', pe, (0.0720, 0.0600), 0.94)
    for s in SS:      # il polso col cinturino e il bottone, e la camicia che spunta
        c_, d_ = end(s, 0.94); d_ = d_.normalized(); sweep('polsino_camicia' + sd(s), [c_ - d_ * 0.012, c_ + d_ * 0.006, c_ + d_ * 0.019], (0.0520, 0.0520), cr, res=2, cap=False)['conta'] = 2.0; cuff('polsino_cinturino' + sd(s), c_ - d_ * 0.030, 0.0565, 0.0085, ps, d_); ell('bottone', c_ - d_ * 0.030 + V(s * 0.052, 0.030, 0.030), (0.0095, 0.0095, 0.0095), ot, seg=14)
    panel('camicia', [(0.958, -0.060, 0.060), (0.89, -0.050, 0.050), (0.80, -0.020, 0.020), (0.765, -0.001, 0.001)], cr, 0.0035, 0.003)
    tie(co, 0.925, 0.795, 0.0235)
    for x, y in ((0.0, 0.905), (-0.008, 0.886), (0.008, 0.868), (-0.009, 0.850), (0.009, 0.834), (-0.002, 0.817)): ell('pois', on(x, y, 0.0175), (0.0040, 0.0040, 0.0020), cr, seg=10)
    for s in SS:
        panel('risvolto_giacca' + sd(s), [(0.968, s * 0.050, s * 0.096), (0.930, s * 0.049, s * 0.136), (0.902, s * 0.047, s * 0.112), (0.840, s * 0.028, s * 0.080), (0.752, s * 0.000, s * 0.018)], pc, 0.0120, 0.0050, n=22, k=10)
        sweep('colletto' + sd(s), [V(s * 0.012, 0.948, 0.107), V(s * 0.050, 0.970, 0.088), V(s * 0.078, 0.986, 0.032), V(s * 0.060, 0.990, -0.045)], (0.0120, 0.0160), cr, 1.5, (0, 0.6, 1))
        for y in (0.748,): ell('bottone', on(s * 0.058, y, 0.0110), (0.0125, 0.0125, 0.0070), ot, seg=18)
        sweep('spallina' + sd(s), [V(s * 0.088, 0.957, 0.0), V(s * 0.130, 0.948, 0.0), V(s * 0.176, 0.912, -0.004)], 0.0062, ps, 3.4, (s * 0.35, 1, 0), 12, 6); ell('bottone', V(s * 0.106, 0.9645, 0.0), (0.0090, 0.0065, 0.0090), ot, seg=14)
        panel('tasca' + sd(s), [(0.640, s * 0.070, s * 0.130), (0.612, s * 0.072, s * 0.134)], ps, 0.0300, 0.003, n=6) if False else None
    # bavero alzato, mantellina sulle spalle, cintura, falda con la fodera corallo
    shell('bavero', [(0.096, 0.945), (0.122, 0.968), (0.158, 0.998), (0.184, 1.030)], pe, 138, 402, 0.010, 0.88, n=80); shell('bavero_dentro', [(0.088, 0.952), (0.113, 0.972), (0.148, 1.001), (0.174, 1.029)], co, 142, 398, 0.004, 0.88, n=80)
    shell('mantello_corto', [(0.120, 0.946), (0.172, 0.905), (0.196, 0.850), (0.208, 0.786)], pe, 186, 354, 0.0095, 0.86, 0.006, 6, n=64); sweep('mantello_bordo', [V((0.208 + 0.006 * math.sin(6 * a)) * math.cos(a), 0.787, (0.208 + 0.006 * math.sin(6 * a)) * math.sin(a) * 0.86) for a in (math.radians(186 + 168 * i / 30) for i in range(31))], 0.0062, ps, 1.0, None, 10, 1)
    shell('cintura', [(0.1700, 0.706), (0.1755, 0.684), (0.1700, 0.662)], ps, th=0.010, n=80); z_ = 0.1755 * 0.84 + 0.008; fb = sweep('fibbia', [(-0.030, 0.704, z_), (0.018, 0.704, z_ + 0.001), (0.018, 0.664, z_ + 0.001), (-0.030, 0.664, z_), (-0.030, 0.704, z_)], 0.0052, ot, 1.0, None, 10, 4, False); sweep('cintura_coda', [V(0.020, 0.684, z_ + 0.002), V(0.060, 0.674, z_ - 0.006), V(0.084, 0.628, z_ + 0.006), V(0.092, 0.566, z_ + 0.030)], 0.0058, ps, 2.8, (0.25, 0, 1), 12, 6)
    FA = [(0.166, 0.690), (0.184, 0.580), (0.214, 0.460), (0.240, 0.345)]; shell('gonna_trench', FA, pe, 95, 449, 0.0095, 0.86, 0.012, 7, n=110); shell('gonna_fodera', [(r - 0.0105, y + 0.006) for r, y in FA], ps, 97, 447, 0.004, 0.86, 0.012, 7, n=90); f = sulprofilo(FA, 0.86, 0.012, 7)
    for s in SS: p, n = f(90 - s * 21, 0.606, 0.006); place(ell('gonna_bottone', (0, 0, 0), (0.0125, 0.0125, 0.0070), ot, seg=18), p, n); p, n = f(90 - s * 45, 0.555, 0.005); q = f(90 - s * 45, 0.515, 0.005)[0]; sweep('gonna_tasca' + sd(s), [f(90 - s * 32, 0.570, 0.006)[0], p + V(0, 0.005, 0), f(90 - s * 58, 0.548, 0.006)[0]], 0.0095, ps, 1.7, n, 12, 5)
    # lente d'ingrandimento nel taschino
    panel('taschino', [(0.832, 0.066, 0.124), (0.808, 0.066, 0.124)], ps, 0.0100, 0.0035, n=6); c_ = on(0.098, 0.884, 0.030); d_ = V(0.22, 0.05, 1); place(torus('lente', (0, 0, 0), 0.0365, 0.0365, 0.0062, ot, (math.pi / 2, 0, 0), 26, 7), c_, d_)['conta'] = 3.0; place(ell('lente_vetro', (0, 0, 0), (0.0335, 0.0335, 0.0050), mat('vetro_lente', '#d9f6fb', 0.05, 1.0, emit=0.06), seg=24), c_, d_); sweep('lente_manico', [c_ + V(-0.002, -0.034, -0.002), c_ + V(-0.004, -0.060, -0.010)], 0.0072, M_('legno', '#8a4c28', 0.4, 0.5)); place(sweep('lente_luce', [(-0.014, 0.010, 0.0052), (-0.008, 0.016, 0.0052), (0.002, 0.018, 0.0052)], 0.0022, glint, 1.0, None, 8, 3), c_, d_)
    # barchetta di carta appuntata sul risvolto
    p = on(-0.092, 0.905, 0.0240); ca = M_('carta', '#ffffff', 0.6, 0.1); bo = mesh('barchetta', [(-0.027, 0.004, 0.003), (0.027, 0.004, 0.003), (0.016, -0.012, 0.007), (-0.016, -0.012, 0.007), (-0.027, 0.004, -0.003), (0.027, 0.004, -0.003), (0.016, -0.012, -0.004), (-0.016, -0.012, -0.004), (0, 0.000, 0.010), (-0.012, 0.004, 0.001), (0.012, 0.004, 0.001), (0, 0.026, 0.001), (0, 0.004, 0.005)], [(0, 3, 8), (3, 2, 8), (2, 1, 8), (0, 8, 1), (4, 5, 6, 7), (0, 4, 7, 3), (1, 2, 6, 5), (3, 7, 6, 2), (9, 12, 11), (12, 10, 11), (10, 9, 11)], ca); bo.data.shade_flat(); place(bo, p, (-0.25, 0.1, 1))
    # ---- occhiali tondi corallo
    oc = M_('occhiali', '#ef5f45', 0.28, 0.7)
    for s in SS: c_ = surf(0.6, s * (EO + 0.6), 0.031); d_ = V(s * 0.24, -0.02, 1); place(torus('occhiali' + sd(s), (0, 0, 0), 0.0665, 0.0645, 0.0060, oc, (math.pi / 2, 0, 0), 34, 7), c_, d_)['conta'] = 5.0; sweep('occhiali_stanga' + sd(s), [surf(4, s * 37.6, 0.040), surf(4.3, s * 43, 0.037), surf(4.5, s * 58, 0.034), surf(3, s * 80, 0.028), surf(-1, s * 96, 0.022)], 0.0050, oc, 1.0, None, 10, 5)
    sweep('occhiali_ponte', [surf(3.0, 10.4, 0.040), surf(6.0, 4.5, 0.037), surf(6.0, -4.5, 0.037), surf(3.0, -10.4, 0.040)], 0.0056, oc, 1.0, None, 10, 5)
    # ---- barba corta, sfumata ai bordi, e baffi morbidi che seguono il sorriso
    su = hl([(0, -41.0), (8, -40.8), (14, -39.0), (19, -34.0), (24, -30.6), (34, -28.6), (50, -25.0), (66, -14.0), (78, -2.0), (85, 7.0), (90, 9)]); gi = hl([(0, -78), (30, -74), (52, -64), (70, -46), (82, -20), (90, -8)]); rows = []
    for i in range(27):
        v = i / 26; rows.append([(lambda a, b_: surf(lerp(a, b_, v), lo, -0.0035 + (0.0150 + 0.0085 * math.exp(-(lo / 24) ** 2) * smooth((v - 0.25) / 0.5)) * smooth(v / 0.24) ** 0.8 * smooth((1 - v) / 0.16) * smooth((90 - abs(lo)) / 10) + 0.0011 * math.sin(lo * 0.95 + 2.2 * math.sin(7 * v + lo * 0.05)) * smooth(v / 0.3) * smooth((1 - v) / 0.2)))(su(lo), gi(lo)) for lo in (-90 + 180 * j / 120 for j in range(121))])
    a_, b2, c3 = (hexc(k) for k in PAL); bm_ = mat('barba', '#ffffff', 0.58, 0.06, vc=True); sf = mix(hexc(SK), hexc('#6b4230'), 0.62); dist = lambda x, y, z: T.find_nearest(G((x, y, z)))[3] or 0
    o = mesh('barba', *grid(rows, False), bm_); paint(o, lambda x, y, z: mix(mix(sf, a_, smooth((dist(x, y, z) - 0.0008) / 0.0065)), b2, 0.85 * smooth((dist(x, y, z) - 0.006) / 0.008)))
    B_ = []
    for s in SS: B_.append(sweep('l', [surf(-24.4, s * 0.3, 0.0030), surf(-25.3, s * 5.0, 0.0120), surf(-27.0, s * 10.5, 0.0125), surf(-29.2, s * 16.0, 0.0100), surf(-29.0, s * 21.5, 0.0060)], lambda t: 0.0122 * (0.45 + 0.66 * math.sin(math.pi * min(1, 0.12 + 0.80 * t)) ** 0.9), None, 1.32, out, 14, 6))
    b = fuse('barba_baffi', B_, 0.0040, 2, bm_); paint(b, lambda x, y, z: mix(mix(a_, b2, smooth((dist(x, y, z) - 0.004) / 0.010)), c3, 0.40 * smooth((dist(x, y, z) - 0.012) / 0.010)))
    pants(M_('pantaloni', '#2c3f54', 0.55, 0.15), 0.235, (0.081, 0.064)); shoes('#f4694e', '#c9432d', 'boot', 0.245, '#a83a27')
globals()[WHO]()
