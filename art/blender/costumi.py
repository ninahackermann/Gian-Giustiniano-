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
    """Rosa di Mezzanotte: la gonna e' una rosa di velluto blu notte, a petali orlati d'argento; corpetto pieno di stelle, guanti lunghi, falce di luna e rosa blu fra i capelli"""
    global TB
    k, k2, k3 = M_('velluto_notte', '#1a2358', 0.36, 0.55), M_('velluto_blu', '#2b3f94', 0.36, 0.55), M_('petalo_chiaro', '#5877d0', 0.36, 0.6); sv, r1, r2 = M_('argento', '#e3e9f6', 0.16, 0.5, metal=1.0), M_('rosa_blu', '#3f63d8', 0.3, 0.8), M_('rosa_scura', '#25388f', 0.3, 0.8); pearl = M_('perla', '#f6f4ff', 0.12, 1)
    o = lathe('busto_pelle', PF, skin, sz=0.84); TB = bvh(o)
    def edge(a): f = math.sin(a); x = math.cos(a); return 0.872 + 0.034 * math.exp(-((abs(x) - 0.42) / 0.24) ** 2) * max(0, f) - 0.026 * math.exp(-(x / 0.13) ** 2) * max(0, f) - 0.06 * max(0, -f)      # scollo a cuore
    pr = catmull([(r, y, 0) for r, y in PF], 6); rad = lambda y: next((lerp(a.x, b.x, (y - a.y) / max(1e-6, b.y - a.y)) for a, b in zip(pr, pr[1:]) if a.y <= y <= b.y and b.y > a.y), 0.1); cp = lambda a, y, d=0.009: V((rad(y) + d) * math.cos(a), y, (rad(y) + d) * math.sin(a) * 0.84)
    mesh('corpetto', *grid([[cp(a, lerp(0.565, edge(a), t), d) for a in (2 * math.pi * j / 96 for j in range(96))] for t, d in [(i / 20, 0.009) for i in range(21)] + [(1.004, 0.0), (0.97, -0.004)]]), k); sweep('corpetto_bordo', [cp(a, edge(a), 0.0085) for a in (2 * math.pi * j / 72 for j in range(73))], 0.0050, sv, res=2, cap=False)
    for i, (g_, y, r) in enumerate(((90, 0.800, 0.017), (62, 0.838, 0.012), (120, 0.826, 0.013), (74, 0.748, 0.011), (108, 0.756, 0.010), (44, 0.780, 0.010), (138, 0.774, 0.011))): a = math.radians(g_); stellina('corpetto_stella', r, 0.20, sv, cp(a, y, 0.011), (math.cos(a), 0, math.sin(a)), 0.25, 4)
    # la gonna: tre giri di petali di rosa, i piu' scuri sotto, ognuno col filo d'argento
    shell('gonna', [(0.126, 0.69), (0.185, 0.56), (0.235, 0.38), (0.262, 0.20)], k, wave=0.012, nw=12, sz=0.9); hem('gonna_orlo', 0.262, 0.202, 0.008, sv, 0.9, 0.012, 12)
    for tier, (n, L, y0, r0, w, m, sl) in enumerate(((8, 0.42, 0.66, 0.128, 0.124, k2, 0.42), (8, 0.30, 0.68, 0.132, 0.112, k3, 0.50), (7, 0.185, 0.695, 0.134, 0.100, k2, 0.66))):
        for i in range(n):
            q0 = 2 * math.pi * (i + 0.5 * tier) / n + math.pi / 2
            def P_(u, v, off=0.0):
                h = w * math.sin(math.pi * min(1, 0.20 + 0.68 * u) ** 1.15) ** 0.75 * (1 if u < 0.86 else math.sqrt(max(0, 1 - ((u - 0.86) / 0.14) ** 2)))
                r = r0 + sl * L * u ** 0.85 + 0.012 * tier + 0.030 * u * u * (1 - v * v) + 0.012 * u ** 6 + off; a = q0 + v * h / max(0.1, r); return V(r * math.cos(a), y0 - L * u - 0.004 * tier, r * math.sin(a) * 0.9)
            o = mesh('gonna_petalo_%d' % tier, *grid([[P_(e / 16, j / 8 - 1) for j in range(17)] for e in range(17)], False), m); s_ = o.modifiers.new('s', 'SOLIDIFY'); s_.thickness = 0.007; s_.offset = 0; bake(o)
            sweep('gonna_filo', [P_(e / 12, -1, 0.001) for e in range(2, 13)] + [P_(e / 12, 1, 0.001) for e in range(11, 1, -1)], 0.0040, sv, res=2, n=8)
    torus('fascia', (0, 0.70, 0), 0.134, 0.114, 0.015, sv); rose(0.046, r1, r2, (0.066, 0.706, 0.116), (0.45, 0.1, 1))
    for s in SS:      # spalline sottili e guanti lunghi col bordo d'argento
        sweep('bretella' + sd(s), [on(s * 0.062, 0.895, 0.005), on(s * 0.066, 0.935, 0.006), V(s * 0.074, 0.968, 0.030), V(s * 0.072, 0.955, -0.050), on(s * 0.060, 0.86, 0.006, True)], 0.0050, sv, 1.5, (0, 0.5, 1)); P = [V(s * p.x, p.y, p.z) for p in armpts()]; sweep('guanto' + sd(s), [P[14], P[21], P[27], P[32], P[32] + (P[32] - P[29]).normalized() * 0.045], (0.0530, 0.047), k2); cuff('guanto_bordo' + sd(s), P[14], 0.0515, 0.0070, sv, P[16] - P[13])
    sweep('collana', [on(x, 0.930 - 0.030 * math.cos(x / 0.066 * math.pi / 2), 0.003) for x in (-0.066, -0.05, -0.033, -0.016, 0, 0.016, 0.033, 0.05, 0.066)], 0.0030, sv); q = on(0, 0.886, 0.008); ell('goccia', q, (0.0105, 0.015, 0.008), pearl, seg=18)
    p = surf(38, 66, 0.092); rose(0.074, r1, r2, p, out(p) + V(0, 0, 0.14)); m, mn = chioma(out(surf(50, -44, 0.09)), 0.004); falce('luna', m, 0.040, 0.0125, sv, mn + V(0, 0, 0.35), 35)
    for la, lo, r in ((68, -22, 0.017), (40, -60, 0.018), (72, -62, 0.021), (74, 34, 0.018), (60, 60, 0.015), (52, -78, 0.014)): p, pn = chioma(out(surf(la - 6, lo, 0.09)), 0.009); stellina('stella', r, 0.22, sv, p, pn, 0.4, 4)
    for s in SS: e = surf(-30, s * 63, 0.03); sweep('orecchino' + sd(s), [e, e + V(0, -0.055, 0)], 0.003, sv, n=8); stellina('orecchino' + sd(s), 0.020, 0.22, sv, e + V(0, -0.068, 0.004), (0, 0, 1), 0.4, 4)
    legs(M_('calze_notte', '#8fa2dc', 0.4, 0.3)); shoes('#1a2358', '#e3e9f6', h=0.17, sole='#0f1538')
def mirtilla():
    """Mirtilla: vestitino color mirtillo a pois col colletto tondo e il grembiule bianco, e fra i capelli due mirtilli con la fogliolina"""
    bl, b2, wh, go = M_('vestito_mirtillo', '#3f57b8', 0.45, 0.3), M_('mirtillo_scuro', '#2a3a86', 0.42, 0.35), M_('bianco_stoffa', '#fbf8f2', 0.45, 0.25), M_('biscotto', '#dba262', 0.6, 0.1); be, bo, fo = M_('mirtillo', '#35479e', 0.34, 0.45), M_('mirtillo_corona', '#1c2656', 0.5, 0.3), M_('foglia', '#4fa845', 0.4, 0.4); busto('vestito', bl)
    for s in SS: ell('manica' + sd(s), (s * 0.176, 0.868, -0.002), (0.080, 0.072, 0.078), wh, (0, 0, s * 0.75)); cuff('manica_polso' + sd(s), (s * 0.223, 0.812, -0.008), 0.0505, 0.0105, bl, (s * 0.7, -0.72, 0))
    GP = [(0.140, 0.665), (0.180, 0.570), (0.226, 0.440), (0.252, 0.350)]; shell('gonna', GP, bl, th=0.014, wave=0.012, nw=9, sz=0.88); hem('gonna_bordo', 0.250, 0.352, 0.0115, wh, 0.88, 0.012, 9); f = sulprofilo(GP, 0.88, 0.012, 9)
    for j, y in enumerate((0.600, 0.535, 0.470, 0.405)):      # pois
        for i in range(16 + 2 * j):
            a = 360 * (i + 0.5 * (j % 2)) / (16 + 2 * j)
            if 52 < a < 128: continue
            p, n = f(a, y, 0.0006); place(ell('gonna_pois', (0, 0, 0), (0.0105, 0.0105, 0.0035), wh, seg=12), p, n)
    shell('gonna_grembiule', [(0.146, 0.668), (0.188, 0.570), (0.234, 0.450), (0.248, 0.400)], wh, 54, 126, 0.008, 0.88, 0.006, 9, n=30); sweep('gonna_merletto', [V(math.cos(a) * 0.250, 0.398 + 0.008 * abs(math.sin(9 * a)), math.sin(a) * 0.250 * 0.88) for a in (math.radians(54 + 72 * i / 40) for i in range(41))], 0.0085, wh, res=1); panel('pettorina', [(0.880, -0.050, 0.050), (0.78, -0.062, 0.062), (0.67, -0.072, 0.072)], wh, 0.007, 0.004); belt(0.668, 0.151, b2, None, 0.0115)
    p, n = sulprofilo([(0.150, 0.668), (0.192, 0.570), (0.238, 0.450)], 0.88)(90, 0.545, 0.006); place(ell('gonna_tasca', (0, 0, 0), (0.046, 0.036, 0.010), bl), p, n); place(ell('gonna_biscotto', (0.004, 0.028, 0.002), (0.028, 0.028, 0.009), go), p, n); [place(ell('gonna_goccia', (0.004 + x, 0.030 + y, 0.010), (0.0045, 0.0045, 0.003), M_('cioccolato', '#4a2614'), seg=10), p, n) for x, y in ((-0.012, 0.004), (0.010, 0.010), (0.000, 0.018), (0.016, -0.002))]
    for s in SS:
        rows = []      # colletto tondo
        for i in range(9): u = i / 8; rows.append([on(s * (0.012 + 0.092 * math.sin(math.pi * 0.5 * v) * (0.42 + 0.58 * u)), 0.958 - 0.080 * u * math.cos(math.pi * 0.5 * v) - 0.022 * u * v, 0.014 + 0.004 * math.sin(math.pi * u)) for v in (j / 10 for j in range(11))])
        o = mesh('colletto' + sd(s), *grid(rows, False), wh); s_ = o.modifiers.new('s', 'SOLIDIFY'); s_.thickness = 0.007; s_.offset = 1; bake(o)
    torus('colletto_giro', (0, 0.964, 0.004), 0.082, 0.074, 0.0125, wh, (0.14, 0, 0)); farfallino(b2, None, 0.930, 0.72)
    legs(skin)
    for s in SS: sweep('calza' + sd(s), [(s * 0.0985, 0.225, -0.012), (s * 0.1, 0.12, -0.034)], 0.0665, wh); cuff('calza_bordo' + sd(s), (s * 0.0985, 0.228, -0.010), 0.062, 0.011, bl, (0, 1, 0))
    shoes('#2a3a86', '#2a3a86', 'bassa', sole='#fbf8f2'); hband(M_('cerchietto_verde', '#4fa845', 0.4, 0.4), 0.011)
    for s in SS:          # due mirtilli maturi con la coroncina a stella, e una foglia ciascuno
        b = surf(56, s * 50, 0.150); d = (out(b).normalized() + V(0, 0.15, 0.25)).normalized(); place(ell('mirtillo' + sd(s), (0, 0, 0), (0.082, 0.082, 0.076), be), b, d); R_ = [[V(math.cos(a) * r * (1 + q * math.cos(5 * a)), math.sin(a) * r * (1 + q * math.cos(5 * a)), z) for a in (2 * math.pi * j / 50 for j in range(50))] for r, q, z in ((0.001, 0, 0.066), (0.018, 0.0, 0.066), (0.028, 0.12, 0.078), (0.036, 0.22, 0.082), (0.030, 0.20, 0.068))]; place(mesh('mirtillo_corona' + sd(s), *grid(R_), bo), b, d)
        for q, L in ((0.55, 0.105), (-0.35, 0.085)): penna('mirtillo_foglia' + sd(s), b - d * 0.035 + V(0, -0.02, 0), (s * (0.9 - 0.3 * abs(q)), 0.10 + q * 0.5, 0.25 - q), L, 0.062, fo, d, 0.22)
# ============================================================ LUI
def comandante():
    """Comandante col mantello: alta uniforme avorio con la pettorina blu notte e due file di bottoni, spalline di piume, mantello blu foderato di rosso con la rosa dei venti ricamata sulla schiena"""
    av, bn, ro = M_('giubba', '#f4ecd9', 0.42, 0.35), M_('blu_notte', '#1c2d6b', 0.38, 0.45), M_('fodera', '#a8263c', 0.4, 0.4); gr, wh = M_('piuma_grigia', '#a3abc2', 0.4, 0.4), M_('piuma_bianca', '#f7f5f0', 0.4, 0.4); busto('giubba', av, (0.066, 0.056), 0.97)
    panel('plastron', [(0.945, -0.050, 0.050), (0.885, -0.088, 0.088), (0.78, -0.082, 0.082), (0.69, -0.050, 0.050)], bn, 0.006, 0.005)
    for s in SS:
        sweep('plastron_filo' + sd(s), [on(s * x, y, 0.009) for x, y in ((0.050, 0.945), (0.074, 0.915), (0.088, 0.885), (0.086, 0.83), (0.081, 0.775), (0.050, 0.69))], 0.0050, gold); [ell('bottone', on(s * x, y, 0.017), (0.0125, 0.0125, 0.0080), gold, seg=18) for y, x in ((0.888, 0.056), (0.835, 0.056), (0.782, 0.051), (0.730, 0.041))]
        P = [V(s * p.x, p.y, p.z) for p in armpts()]; sweep('paramano' + sd(s), [P[23], P[27], P[31]], (0.0610, 0.0590), bn); [cuff('paramano_filo' + sd(s), P[i], 0.0605, r, gold, P[i] - P[i - 2]) for i, r in ((23, 0.0075), (26, 0.0042))]
        c = V(s * 0.166, 0.934, 0.0); ell('spallina' + sd(s), c, (0.064, 0.017, 0.060), gold, (0, 0, -s * 0.42)); ell('spallina_bottone' + sd(s), c + V(-s * 0.030, 0.026, 0), (0.0125, 0.008, 0.0125), bn, (0, 0, -s * 0.42), 16)
        for q in range(9):      # frange di piume, coi colori della cresta
            a = lerp(-1.75, 1.75, q / 8); e = V(s * math.cos(a), 0, math.sin(a)); penna('spallina_piuma' + sd(s), c + V(e.x * 0.050, -0.010 - 0.024 * max(0, math.cos(a)), e.z * 0.050), (e.x * 0.75, -0.62, e.z * 0.75), 0.088, 0.036, (yellow, orange)[q % 2], e + V(0, 0.9, 0), 0.16, 10, 4)
    shell('colletto_alto', [(0.110, 1.024), (0.102, 0.985), (0.101, 0.94)], bn, th=0.012, sz=0.95); hem('colletto_bordo', 0.1095, 1.023, 0.0062, gold, 0.95)
    for k in (0, 1): sweep('cordone', [on(-0.118 + 0.01 * k, 0.905 - 0.01 * k, 0.012), on(-0.095, 0.850 - 0.022 * k, 0.030), on(-0.050, 0.822 - 0.030 * k, 0.034), on(-0.006, 0.862 - 0.012 * k, 0.020)], 0.0052, gold)
    belt(0.668, 0.169, M_('cinturone', '#f8f3e6', 0.35, 0.6), None, 0.019); stellina('fibbia_stella', 0.036, 0.22, gold, V(0, 0.668, 0.163), (0, 0.05, 1), 0.35)
    pants(bn, 0.15, (0.083, 0.066)); [sweep('pantaloni_riga' + sd(s), [(s * 0.160, 0.52, 0), (s * 0.172, 0.36, 0.004), (s * 0.166, 0.22, -0.018)], 0.0065, gold, 1.7, (s, 0, 0)) for s in SS]; shoes('#17151d', '#ffc02e', h=0.33)
    # mantello: blu fuori, rosso dentro, orlo d'oro; sulla schiena la rosa dei venti con le stelline intorno, tutte appoggiate alla stoffa
    MP = [(0.150, 0.945), (0.215, 0.82), (0.255, 0.55), (0.300, 0.22)]; shell('mantello', MP, bn, 152, 388, 0.010, 0.86, 0.020, 9)['liscio'] = 1; shell('mantello_fodera', [(r - 0.0095, y) for r, y in MP], ro, 153.5, 386.5, 0.004, 0.86, 0.020, 9)['liscio'] = 1; f = sulprofilo(MP, 0.86, 0.020, 9)
    for off, th in ((0.0, 0.0105),): sweep('mantello_bordo', [V(math.cos(a) * (0.30 + 0.02 * math.sin(9 * a)), 0.222, math.sin(a) * (0.30 + 0.02 * math.sin(9 * a)) * 0.86) for a in (math.radians(152 + 236 * i / 60) for i in range(61))], th, gold, res=2)
    def ricamo(name, y0, r, k, punte, a0=270.0, sp=0.007, lunghe=4):      # stella ricamata che segue la curva del mantello
        N = punte * 2; q = lambda x, y, o: f(a0 + math.degrees(x / 0.235), y0 + y, o)[0]; g = lambda i: r * (1 if (i // 2) % (punte // 4 or 1) == 0 or punte == 4 else 0.60) if i % 2 == 0 else r * k; pt = [(math.cos(a) * g(i), math.sin(a) * g(i)) for i in range(N) for a in (math.pi / 2 + i * math.pi / punte,)]
        me = [q(0, 0, sp + 0.004)] + [q(x * 0.5, y * 0.5, sp * 0.8 + 0.002) for x, y in pt] + [q(x, y, 0.0022) for x, y in pt]; o = mesh(name, me, [(0, 1 + i, 1 + (i + 1) % N) for i in range(N)] + [(1 + i, 1 + N + i, 1 + N + (i + 1) % N, 1 + (i + 1) % N) for i in range(N)], gold); o.data.shade_flat()
    ricamo('mantello_rosa', 0.640, 0.105, 0.20, 8); sweep('mantello_giro', [f(270 + math.degrees(0.070 * math.cos(a) / 0.235), 0.640 + 0.070 * math.sin(a), 0.0045)[0] for a in (2 * math.pi * i / 40 for i in range(41))], 0.0036, gold, res=1, n=8, cap=False)
    for a, y, r in ((222, 0.70, 0.020), (318, 0.70, 0.020), (236, 0.52, 0.016), (304, 0.52, 0.016), (252, 0.42, 0.020), (288, 0.42, 0.020), (270, 0.34, 0.017), (206, 0.58, 0.014), (334, 0.58, 0.014), (220, 0.38, 0.015), (320, 0.38, 0.015)): ricamo('mantello_stella', y, r, 0.22, 4, a, 0.003)
    for j, (m, L, y, r, d0) in enumerate(((gr, 0.125, 0.952, 0.112, 0.0), (wh, 0.090, 0.968, 0.104, 0.5))):      # collare di piume
        for i in range(21 + j): a = math.radians(146 + 248 * (i + d0) / 21.5); e = V(math.cos(a), 0, math.sin(a) * 0.9); penna('mantello_piuma', e * r + V(0, y, 0), (e.x, -0.40 - 0.12 * j, e.z), L, 0.052, m, (e.x * 0.35, 1, e.z * 0.35), 0.14, 10, 4)
    for s in SS: ell('fermaglio' + sd(s), (s * 0.084, 0.925, 0.108), (0.021, 0.021, 0.012), gold, seg=20)
    sweep('catenella', [(-0.084, 0.922, 0.116), (-0.04, 0.895, 0.146), (0, 0.886, 0.152), (0.04, 0.895, 0.146), (0.084, 0.922, 0.116)], 0.0052, gold)
def impiegato():
    """Capitan Brina: giaccone blu da capitano coi bottoni a fiocco di neve, sciarpa di lana, visiera da ghiacciaio, orologio per gli straordinari e un raschietto da ghiaccio gigante sulla schiena"""
    nv, nd, si = M_('giaccone', '#2a4078', 0.62, 0.12), M_('giaccone_scuro', '#1b2a55', 0.55, 0.2), M_('metallo', '#cdd6e4', 0.18, 0.5, metal=1.0); ic, wo, wa = mat('ghiaccio', '#bfeaff', 0.08, 1.0, emit=0.06), M_('lana', '#f3f7fc', 0.8, 0.05), M_('lana_azzurra', '#6fb2e6', 0.8, 0.05)
    busto('giaccone', nv, (0.084, 0.068), 0.96, [(r * (1.02 if y < 0.62 else 1.07 if y < 0.75 else 1.13), y) for r, y in PM]); shell('giaccone_falda', [(0.170, 0.67), (0.186, 0.58), (0.200, 0.47)], nv, 98, 442, 0.016, 0.86, 0.004, 7); sweep('giaccone_bordo', [on(0.030, y, 0.004) for y in (0.93, 0.86, 0.78, 0.70, 0.60)], 0.0062, nd, 1.6, (0, 0, 1))
    for s in SS:
        for y in (0.850, 0.775, 0.700): p = on(s * 0.062, y, 0.012); place(ell('bottone', (0, 0, 0), (0.0185, 0.0185, 0.0062), si, seg=24), p, (s * 0.25, 0, 1)); [place(sweep('fiocco', [(-0.0135 * math.cos(q), -0.0135 * math.sin(q), 0.0062), (0.0135 * math.cos(q), 0.0135 * math.sin(q), 0.0062)], 0.0022, wo, n=8, res=1), p, (s * 0.25, 0, 1)) for q in (0, math.pi / 3, 2 * math.pi / 3)]
        P = [V(s * p.x, p.y, p.z) for p in armpts()]; [cuff('gradi' + sd(s), P[i], 0.0735 - 0.0009 * (i - 20), 0.0056, si, P[i + 1] - P[i - 1]) for i in (22, 24, 26)]; cuff('polsino' + sd(s), P[29], 0.0640, 0.0165, nd, P[30] - P[28])
        for j, (x, y, z, h, r) in enumerate(((0.150, 0.955, 0.020, 0.075, 0.019), (0.182, 0.935, -0.020, 0.095, 0.022), (0.176, 0.940, 0.040, 0.060, 0.016), (0.206, 0.905, 0.012, 0.070, 0.017), (0.150, 0.950, -0.050, 0.062, 0.016))):      # cristalli di brina sulle spalle
            d = V(s * (0.35 + 0.22 * j % 0.5), 1, 0.35 * (z - 0.0) / 0.05).normalized(); o = mesh('brina' + sd(s), *grid([[V(math.cos(a) * r * k, math.sin(a) * r * k, t * h) for a in (math.pi / 3 * i for i in range(6))] for t, k in ((-0.25, 0.75), (0.0, 1.0), (0.62, 0.86), (1.0, 0.03))]), ic); o.data.shade_flat(); place(o, V(s * x, y, z), d)
        sweep('tasca' + sd(s), [on(s * 0.070, 0.632, 0.010), on(s * 0.118, 0.640, 0.010)], 0.0105, nd, 1.6, (0, 0, 1), res=3)
    P = armpts(); a, b = P[26], P[28]; w = a + V(0.0715, 0.012, 0.014); d = V(1, 0.25, 0.25); cuff('polsino_orologio', a, 0.071, 0.0105, M_('cinturino', '#7a4524', 0.35, 0.5), b - a); place(ell('polsino_cassa', (0, 0, 0), (0.036, 0.036, 0.015), si, seg=26), w, d); place(ell('polsino_quadrante', (0, 0, 0.008), (0.027, 0.027, 0.0095), M_('quadrante', '#f8fbff', 0.08, 1), seg=22), w, d); [place(sweep('polsino_lancetta', [(0, 0, 0.0185), (x, y, 0.0185)], 0.0024, dark, n=8, res=1), w, d) for x, y in ((0.0, 0.019), (0.012, -0.006))]
    for k, (y, r, m) in enumerate(((0.935, 0.128, wo), (0.968, 0.117, wa), (0.999, 0.106, wo))): torus('sciarpa', (0, y, 0.006), r, r * 0.94, 0.036, m, (0.10 - 0.1 * k, 0, 0.05 * (k - 1)))
    for x, L, z in ((0.050, 0.24, 0.168), (-0.020, 0.17, 0.172)):
        q = [V(x, 0.945, 0.120), V(x + 0.006, 0.935 - L * 0.40, z), V(x + 0.012, 0.935 - L, z + 0.004)]; sweep('sciarpa_coda', q, (0.021, 0.025), wo, 1.9, (0, 0, 1)); PQ = catmull(q, 10); [sweep('sciarpa_riga', [PQ[i], PQ[i + 2]], 0.0238 + 0.0004 * i / 5, wa, 1.92, (0, 0, 1), res=2) for i in (9, 13, 17)]; ell('sciarpa_pompon', q[2] + V(0, -0.030, 0), (0.032, 0.030, 0.030), wa, seg=20)
    pants(M_('pantaloni', '#3d4662', 0.55, 0.2), 0.15); shoes('#5a3a24', '#f6f8fc', h=0.25, sole='#2a1c14')
    # visiera: una lente sola color ghiaccio, bordo bianco e fascia larga intorno alla testa; il naso resta fuori
    def vis(r, t, off):
        c, q = math.cos(t), math.sin(t); sg = lambda v, e: math.copysign(abs(v) ** e, v); lo = 47 * r * sg(c, 0.62); la = 2.5 + 14.0 * r * sg(q, 0.72); la += 8.0 * r * math.exp(-(lo / 11.0) ** 2) * (1 if q < 0 else 0.0); return surf(la, lo, off)
    TT = [2 * math.pi * j / 64 for j in range(64)]; le = mat('lente_ghiaccio', '#ffffff', 0.06, 1.0, vc=True); TL = [math.pi * (0.004 + 0.992 * j / 56) for j in range(57)]; EDG = lambda t: tuple(47 * math.copysign(abs(math.cos(t)) ** 0.62, math.cos(t)) if k == 0 else 2.5 + 14.0 * k * abs(math.sin(t)) ** 0.72 + (8.0 * math.exp(-(47 * abs(math.cos(t)) ** 0.62 / 11.0) ** 2) if k < 0 else 0) for k in (0, -1, 1)); o = mesh('visiera_lente', *grid([[surf(lerp(EDG(t)[1], EDG(t)[2], i / 14), EDG(t)[0], 0.046 + 0.011 * (1 - (EDG(t)[0] / 47) ** 2) * (1 - (2 * i / 14 - 1) ** 2)) for t in TL] for i in range(15)], False), le); [bpy.data.objects.remove(b_) for b_ in list(bpy.data.objects) if b_.name.startswith('sopracciglio')]; c0, c1, c2 = hexc('#d6f7ff'), hexc('#4fb0ee'), hexc('#3b4fc4'); paint(o, lambda x, y, z: mix(mix(c2, c1, smooth((y - C.y + 0.065) / 0.075)), c0, smooth((y - C.y - 0.005) / 0.075)))
    mesh('visiera_lato', *grid([[vis(1.03, t, off) for t in TT] for off in (0.050, 0.030, 0.010, -0.004)]), wo); sweep('visiera_bordo', [vis(1.02, t, 0.048) for t in TT + TT[:1]], 0.0125, wo, 1.0, out, 12, 2, False)
    for x0, L in ((-20, 9), (-9, 6)): sweep('visiera_luce', [surf(11, x0 + 4, 0.0585), surf(2.5 + (9 - L), x0 - 2, 0.0585)], lambda t: 0.0010 + 0.0050 * math.sin(math.pi * t), glint, 2.2, out, 10, 4)
    sweep('occhialoni_fascia', [surf(3 + 5 * (1 - math.cos(math.radians(lo - 180))) / 2, lo, 0.050 + 0.060 * smooth((abs(lo - 180) < 118) * (118 - abs(lo - 180)) / 50)) for lo in range(46, 315, 12)], 0.0125, wa, 2.4, out)
    sweep('segno', [surf(-20, 51, 0.0005), surf(-29, 44, 0.0005), surf(-35, 41, 0.0005)], lambda t: 0.0008 + 0.0022 * math.sin(math.pi * t), M_('segno', '#c9764f', 0.5, 0.2))
    # il raschietto da ghiaccio: manico, spazzola e lama trasparente
    q0, q1 = V(-0.17, 0.46, -0.255), V(0.17, 0.98, -0.265); d = (q1 - q0).normalized(); u = V(-d.y, d.x, 0); bi = V(0, 0, 1); gi = M_('manico', '#f0b429', 0.35, 0.6); sweep('zaino_manico', [q0, q0 + d * 0.18], (0.026, 0.023), dark); sweep('zaino_asta', [q0 + d * 0.16, q1], 0.0185, gi); [cuff('zaino_anello', q0 + d * t, 0.0265, 0.0050, gi, d) for t in (0.05, 0.09, 0.13)]
    T0 = q1 + d * 0.02; pt = lambda x, y, z: T0 + u * x + d * y + bi * z; o = mesh('zaino_lama', *grid([[pt(lerp(-0.105, 0.105, j / 14) * (0.62 + 0.38 * smooth(t * 1.4)), 0.125 * t + 0.006 * (1 if j % 2 else 0) * (t > 0.97), z * (1 - 0.72 * t)) for j in range(15)] for t, z in ((0.0, 0.017), (0.35, 0.015), (0.7, 0.011), (1.0, 0.006), (1.0, -0.006), (0.7, -0.011), (0.35, -0.015), (0.0, -0.017), (0.0, 0.017))], False), ic); sweep('zaino_attacco', [pt(-0.070, 0.0, 0), pt(0.070, 0.0, 0)], 0.0235, si)
    H = q0.lerp(q1, 0.60); sweep('zaino_spazzola', [H - d * 0.075 + u * 0.024, H + d * 0.075 + u * 0.024], 0.0165, dark); [sweep('zaino_setole', [H + d * t + u * 0.030 + bi * z, H + d * t + u * 0.082 + bi * z * 1.6], (0.0085, 0.0070), (wo, wa)[i % 2], n=8, res=2) for i, t in enumerate(-0.066 + 0.0165 * k for k in range(9)) for z in (-0.008, 0.008)]
    sweep('zaino_cinghia', [on(-0.13, 0.72, 0.010, True), q0.lerp(q1, 0.42) + V(0, 0, 0.004), on(0.13, 0.86, 0.010, True)], 0.0070, M_('cuoio', '#8a5228', 0.35, 0.6), 2.2, (0, 0, -1))
def stregone():
    """Stregone bendato: lunghi capelli color luna, benda di seta con le fasi della luna ricamate, veste chiara dalle maniche larghe, stola indaco e bastone con la falce"""
    ve, in_, i2 = M_('veste', '#dcd8f6', 0.45, 0.3), M_('indaco', '#2f3c8f', 0.36, 0.5), M_('indaco_scuro', '#1f2966', 0.36, 0.5); busto('veste', ve, (0.068, 0.066), 0.6); GP = [(0.160, 0.69), (0.180, 0.55), (0.208, 0.34), (0.228, 0.15)]; shell('tunica_veste', GP, ve, th=0.012, wave=0.009, nw=9, sz=0.88); hem('tunica_orlo', 0.227, 0.152, 0.0125, in_, 0.88, 0.009, 9); f = sulprofilo(GP, 0.88, 0.009, 9)
    for i in range(14): p, n = f(12 + 360 / 14 * i, 0.215 + 0.040 * (i % 2), 0.002); stellina('tunica_stella', 0.019 if i % 2 else 0.014, 0.22, gold, p, n, 0.25, 4)
    for s in SS:
        P = [V(s * p.x, p.y, p.z) for p in armpts()]; sweep('manica_larga' + sd(s), [P[9], P[17], P[25], P[31]], (0.066, 0.096), ve); cuff('bordo_manica' + sd(s), P[31], 0.091, 0.0125, in_, P[31] - P[25]); cuff('bordo_manica_filo' + sd(s), P[29], 0.0920, 0.0042, gold, P[31] - P[25])
        panel('stola' + sd(s), [(0.962, s * 0.040, s * 0.084), (0.88, s * 0.030, s * 0.082), (0.78, s * 0.026, s * 0.082), (0.69, s * 0.026, s * 0.082)], in_, 0.010, 0.004); a0, a1 = (64, 81) if s > 0 else (99, 116); shell('tunica_stola' + sd(s), [(r + 0.012, y) for r, y in GP[:-1]] + [(0.236, 0.250)], in_, a0, a1, 0.008, 0.88, 0.0, 9, n=10); g = sulprofilo([(r + 0.012, y) for r, y in GP], 0.88)
        for i, (y, gi) in enumerate(((0.905, 0), (0.835, 0), (0.765, 0))): q = on(s * 0.056, y, 0.0175); falce('stola_luna', q, 0.0150 - 0.001 * i, 0.0052, gold, (s * 0.2, 0, 1), 0 if s > 0 else 180)
        for i, y in enumerate((0.600, 0.500, 0.400)): q, n = g((a0 + a1) / 2, y, 0.002); (falce('tunica_luna', q, 0.0165, 0.0056, gold, n, 0 if s > 0 else 180) if i != 1 else stellina('tunica_luna', 0.024, 0.22, gold, q, n, 0.25, 4))
        q, n = g((a0 + a1) / 2, 0.256, 0.004); [sweep('tunica_frangia', [q + V(x, 0, 0), q + V(x, -0.045, 0.004)], 0.0048, gold, n=8, res=1) for x in (-0.026, -0.013, 0, 0.013, 0.026)]
    shell('colletto_alto', [(0.118, 1.030), (0.107, 0.99), (0.104, 0.94)], i2, 100, 440, 0.013, 0.95); torus('fermaglio', on(0, 0.918, 0.018), 0.020, 0.020, 0.0050, gold, (math.pi / 2, 0, 0), 28, 8); falce('fermaglio_luna', on(0, 0.918, 0.020), 0.0125, 0.0050, gold, (0, 0, 1), 20)
    belt(0.680, 0.169, i2, gold, 0.0165); pants(M_('pantaloni', '#4a4f86'), 0.14); shoes('#1f2966', '#ffc02e', 'scarpa', sole='#141a44')
    rows = [[surf(la, lo, d) for lo in range(-180, 180, 5)] for la, d in ((-17, -0.004), (-16.5, 0.012), (-8, 0.017), (4, 0.018), (13, 0.015), (18.5, 0.012), (19, -0.004))]; bm_ = M_('benda', '#2b3f9e', 0.30, 0.6); mesh('benda', *grid(rows), bm_)
    for la in (-16.0, 18.0): sweep('benda_filo', [surf(la, lo, 0.0125) for lo in range(-96, 97, 8)], 0.0036, gold, 1.5, out)
    for lo0, r, gi in ((-29, 6.2, 0), (0, 0, 0), (29, 6.2, 180)):      # luna crescente, piena, calante
        if r: sweep('benda_luna', [surf(1 + r * math.sin(a), lo0 + r * math.cos(a), 0.0185) for a in (math.radians(gi + 180 - 118 + 236 * i / 14) for i in range(15))], lambda t: 0.0006 + 0.0050 * math.sin(math.pi * t) ** 0.85, gold, 2.4, out, 10, 2)
        else: patch('benda_luna', 1, 0, 6.6, 6.6, 0.0178, gold, 0.004, None, 8, 32)
    for lo0 in (-52, -14.5, 14.5, 52): q = surf(1, lo0, 0.0180); stellina('benda_stella', 0.013, 0.22, gold, q, out(q), 0.3, 4)
    giro = [chioma((math.sin(math.radians(lo)), -0.02 + 0.03 * abs(math.sin(math.radians(lo))), math.cos(math.radians(lo))), 0.006)[0] for lo in range(96, 266, 10)]; sweep('benda_dietro', giro, 0.030, bm_, 0.28, (0, 1, 0), 12, 3)
    for k_ in SS:
        L_ = [chioma((k_ * a, b, -1), 0.012 + 0.004 * i)[0] for i, (a, b) in enumerate(((0.00, -0.02), (0.10, -0.14), (0.17, -0.38), (0.21, -0.62)))]; sweep('benda_nodo', L_, (0.014, 0.025), bm_, 0.38, (1, 0, 0)); sweep('benda_punta', [L_[2].lerp(L_[3], 0.82), L_[3]], 0.0262, gold, 0.40, (1, 0, 0), res=2)
        c_ = chioma((k_ * 0.10, -0.01, -1), 0.020)[0]; sweep('benda_fiocco', [chioma((0, -0.02, -1), 0.018)[0], c_ + V(0, 0.030, -0.010), c_ + V(k_ * 0.055, 0.004, 0.0), c_ + V(0, -0.024, -0.006), chioma((0, -0.02, -1), 0.018)[0]], 0.0165, bm_, 0.55, (0, 0, 1), 12, 5)
    ell('benda_cuore', chioma((0, -0.02, -1), 0.026)[0], (0.022, 0.026, 0.018), gold, seg=18)
    q = surf(33, 0, 0.004); falce('fronte_luna', q, 0.0165, 0.0050, gold, out(q), 90)
    q0, q1 = V(0.05, 0.42, -0.415), V(-0.27, 1.13, -0.395); d = (q1 - q0).normalized(); wd = M_('legno_chiaro', '#a87b52', 0.45, 0.3); sweep('zaino_bastone', [q0, q0.lerp(q1, 0.35) + V(0.012, 0, 0), q0.lerp(q1, 0.7) - V(0.010, 0, 0), q1], (0.0145, 0.0185), wd); [cuff('zaino_ghiera', q0.lerp(q1, t), 0.0205, 0.0052, gold, d) for t in (0.55, 0.60, 0.985)]
    mc = q1 + d * 0.085; falce('zaino_luna', mc, 0.078, 0.0175, gold, (0, 0.05, 1), 90 + math.degrees(math.atan2(d.x, d.y)) * -1 + 180, 262); ell('zaino_cristallo', mc + d * 0.012, (0.034, 0.046, 0.034), mat('cristallo', '#8fd8ff', 0.05, 1.0, emit=0.25), (0, 0, math.atan2(-d.x, d.y)), 20)
def elfo():
    g, g2, le = M_('tunica', '#3f9a3f', 0.35, 0.5), M_('tunica_scura', '#256b33', 0.35, 0.5), M_('cuoio', '#8a5228', 0.3, 0.7); busto('tunica', g, (0.064, 0.058), 0.5); cr = M_('lino', '#fff0cf', 0.45, 0.3)
    for s in SS: P = [V(s * p.x, p.y, p.z) for p in armpts()]; sweep('manica_lino' + sd(s), [P[12], P[20], P[28]], (0.055, 0.05), cr); sweep('bracciale' + sd(s), [P[20], P[26], P[30]], (0.056, 0.0505), le); cuff('manica_bordo' + sd(s), P[16], 0.060, 0.0105, gold, P[17] - P[14]); [cuff('bracciale_laccio', P[i], 0.0565 - 0.0006 * (i - 20), 0.0045, gold, P[i + 1] - P[i - 1]) for i in (22, 25, 28)]
    shell('tunica_falda', [(0.155, 0.68), (0.180, 0.58), (0.215, 0.44)], g, wave=0.010, nw=8); hem('tunica_orlo', 0.214, 0.441, 0.0105, gold, wave=0.010, nw=8); panel('scollo', [(0.955, -0.045, 0.045), (0.87, -0.016, 0.016), (0.84, -0.001, 0.001)], cr, 0.003, 0.002); [[sweep('laccio', [on(-s * w, y + 0.012, 0.009), on(s * w, y - 0.012, 0.009)], 0.004, le) for s in SS] for y, w in ((0.925, 0.034), (0.895, 0.026))]
    belt(0.675, 0.168, le, gold, 0.019); sweep('tracolla', [on(-0.12, 0.90, 0.010), on(-0.05, 0.82, 0.010), on(0.04, 0.75, 0.010), on(0.11, 0.69, 0.010)], 0.0075, le, 2.4, (0, 0, 1)); ell('spilla', on(0.075, 0.905, 0.014), (0.022, 0.022, 0.010), M_('smeraldo', '#19d27a', 0.05, 1)); torus('spilla_bordo', on(0.075, 0.905, 0.011), 0.024, 0.024, 0.0055, gold, (math.pi / 2, 0, 0), 24, 8)
    for s in SS: b = surf(-3, s * 88, 0.004); fuse('orecchio_elfo' + sd(s), [sweep('e', [b, b + V(s * 0.055, 0.035, -0.02), b + V(s * 0.115, 0.095, -0.05), b + V(s * 0.15, 0.15, -0.075)], lambda t: 0.040 * (1 - t) ** 0.75 + 0.004, None, 0.62, (0, 0, 1))], 0.005, 2, skin); sweep('orecchio_interno' + sd(s), [b + V(s * 0.025, 0.012, 0.012), b + V(s * 0.062, 0.042, -0.004), b + V(s * 0.108, 0.09, -0.034)], (0.012, 0.004), M_('rosa_orecchio', '#ff9a80', 0.4, 0.3), 1.0, (0, 0, 1))
    sweep('diadema', [surf(27 - 5 * math.cos(math.radians(lo * 1.0)) + 5 , lo, 0.052 if abs(lo) > 40 else 0.026) for lo in range(-96, 97, 12)], 0.006, gold); ell('diadema_gemma', surf(24, 0, 0.028), (0.0125, 0.018, 0.009), M_('smeraldo', '#19d27a', 0.05, 1))
    q0, q1 = V(-0.09, 0.62, -0.42), V(0.10, 0.98, -0.47); d = (q1 - q0).normalized(); sweep('faretra', [q0, q1], (0.044, 0.053), le); cuff('faretra_bordo', q1, 0.051, 0.0095, gold, d)
    for i in range(5): o_ = V(0.024 * math.cos(i * 1.26), 0, 0.024 * math.sin(i * 1.26)); sweep('freccia', [q1 + o_, q1 + o_ + d * 0.13], 0.0045, M_('legno', '#c98a45')); [sweep('freccia_piuma', [q1 + o_ + d * 0.08, q1 + o_ + d * 0.135], 0.0035, M_('piume', '#ff5a4d') if i % 2 else cr, 4.0, (math.cos(z), 0, math.sin(z))) for z in (0, 1.57)]
    A = lambda a: V(0.40 + 0.115 * math.cos(a), 0.60 + 0.46 * math.sin(a), 0.07); sweep('arco', [A(-1.5) + V(0.0, 0, 0)] + [A(x / 10) for x in range(-12, 13, 3)] + [A(1.5)], lambda t: 0.008 + 0.009 * math.sin(math.pi * t), M_('legno', '#c98a45')).data.transform(Matrix.Translation(G((-0.135, -0.06, -0.005)))); sweep('corda', [A(-1.5), A(1.5)], 0.0026, white).data.transform(Matrix.Translation(G((-0.135, -0.06, -0.005))))
    pants(M_('pantaloni', '#7a5a38', 0.4, 0.35), 0.31, (0.082, 0.062)); shoes('#8a5228', '#256b33', h=0.33)
def laguna():
    """Agente Laguna: completo color laguna, farfallino a pois, maschera da sub sulla fronte col boccaglio, conchiglia-telefono all'orecchio e pinne ai piedi"""
    c, lap = '#1f98a3', '#14707c'; co, wh = M_('corallo', '#ff6f59', 0.28, 0.8), M_('camicia', '#fffdf6', 0.4, 0.3); suit(c, lap, '#fffdf6', None, 0.72); farfallino(co, wh, 0.930, 1.0); pants(M_('giacca', c), 0.14, cuffm=M_('risvolti', lap)); gi = M_('gilet_sabbia', '#f0d9a6', 0.42, 0.35)
    for s in SS: panel('gilet' + sd(s), [(0.865, s * 0.022, s * 0.056), (0.80, s * 0.004, s * 0.042), (0.76, s * 0.001, s * 0.028), (0.725, s * 0.0005, s * 0.013)], gi, 0.0150, 0.003)
    buttons((0.67, 0.615), M_('bottoni_perla', '#fdf4ff', 0.12, 1)); p = on(0.098, 0.862, 0.024); o = mesh('stella_marina', *grid([[V(math.cos(a) * q * 0.031 * (0.52 + 0.48 * (0.5 + 0.5 * math.cos(5 * (a - math.pi / 2))) ** 1.4), math.sin(a) * q * 0.031 * (0.52 + 0.48 * (0.5 + 0.5 * math.cos(5 * (a - math.pi / 2))) ** 1.4), h * 0.0095) for a in (2 * math.pi * j / 50 for j in range(50))] for q, h in ((0.001, 1), (0.5, 0.9), (0.85, 0.55), (1, 0), (0.85, -0.5), (0.001, -0.9))]), co); place(o, p, (0.35, 0, 1))
    p = on(-0.088, 0.900, 0.020)      # spilla: una piuma di calopsita
    for k in (-1, 0, 1): sweep('spilla', [p + V(k * 0.002, -0.014, 0), p + V(k * 0.009, 0.004, 0.004), p + V(k * 0.012, 0.020 - 0.004 * abs(k), 0.002)], lambda t: 0.002 + 0.0052 * math.sin(math.pi * (0.1 + 0.85 * t)), gold, 1.3, (0, 0, 1), 10, 4)
    # maschera da sub sulla fronte, sopra il ciuffo
    MC = surf(45, 0, 0.158); md = (out(MC).normalized() + V(0, -0.30, 0.40)).normalized(); sq = lambda a, e: (math.copysign(abs(math.cos(a)) ** e, math.cos(a)), math.copysign(abs(math.sin(a)) ** e, math.sin(a)))
    def mk(k, a, z): x, y = sq(a, 0.62); x, y = x * 0.158 * k, y * 0.070 * k; y += 0.030 * k * math.exp(-(x / 0.030) ** 2) * (1 if y < 0 else 0); return V(x, y, z - 2.1 * x * x)
    AA = [2 * math.pi * j / 60 for j in range(60)]; vt = mat('vetro_maschera', '#a9ecf2', 0.05, 1.0, emit=0.05); place(mesh('maschera_vetro', *grid([[mk(max(1e-3, i / 8), a, 0.014 + 0.012 * math.sqrt(max(0, 1 - (i / 8) ** 2))) for a in AA] for i in range(9)]), vt), MC, md); place(sweep('maschera_bordo', [mk(1.02, a, 0.014) for a in AA + AA[:1]], 0.0145, co, 1.25, (0, 0, 1), 12, 1, False), MC, md); place(mesh('maschera_lato', *grid([[mk(1.0, a, z) for a in AA] for z in (0.012, -0.012, -0.045)]), M_('gomma_scura', '#24313f', 0.45, 0.3)), MC, md); [place(sweep('maschera_luce', [(x, 0.036, 0.0285 - 2.1 * x * x), (x - 0.018, -0.006, 0.0285 - 2.1 * x * x)], lambda t: 0.0008 + 0.0042 * math.sin(math.pi * t), glint, 2.0, (0, 0, 1), 10, 3), MC, md) for x in (-0.066, 0.076)]
    sweep('maschera_fascia', [surf(40 - 22 * (1 - math.cos(math.radians(lo))) / 2, lo, 0.136 - 0.026 * (abs(lo - 180) < 90)) for lo in range(34, 327, 12)], 0.0115, M_('gomma_scura', '#24313f', 0.45, 0.3), 2.2, out)
    b = surf(24, -84, 0.142); sweep('boccaglio', [b + V(0.010, -0.150, 0.110), b + V(0.000, -0.135, 0.035), b + V(-0.004, -0.060, 0.0), b + V(0, 0.060, -0.010), b + V(0.004, 0.170, -0.018), b + V(0.022, 0.235, -0.022)], 0.0185, co); sweep('boccaglio_riga', [b + V(0.0015, 0.095, -0.013), b + V(0.0035, 0.150, -0.017)], 0.0200, wh, res=3); sweep('boccaglio_tappo', [b + V(0.020, 0.226, -0.022), b + V(0.030, 0.256, -0.023)], 0.0225, M_('gomma_scura', '#24313f'), res=3)
    e = surf(-6, 84, 0.026); r_ = lambda t: 0.030 * (1 - t) + 0.003; sweep('conchiglia_telefono', [e + V(0.006 + 0.030 * t, math.cos(t * 13.5) * r_(t), math.sin(t * 13.5) * r_(t)) for t in (i / 26 for i in range(27))], lambda t: 0.0155 * (1 - t) + 0.0032, M_('conchiglia', '#ffd9c2', 0.2, 1), res=2, n=12); sweep('conchiglia_antenna', [e + V(0.004, 0.026, -0.010), e + V(0.016, 0.105, -0.030)], 0.0040, gold, res=3, n=8); ell('conchiglia_perla', e + V(0.017, 0.112, -0.032), (0.0095,) * 3, M_('bottoni_perla', '#fdf4ff', 0.12, 1), seg=16)
    shoes('#14707c', '#ff6f59', 'bassa', sole='#24313f')
    for s in SS:      # pinne corte
        rows = [[V(lerp(-1, 1, j / 12) * w + s * 0.022 * t, y + 0.006 * math.cos(3 * math.pi * (j / 6 - 1)) * t, z) for j in range(13)] for t, z, w, y in ((0.0, -0.02, 0.060, 0.030), (0.3, 0.09, 0.085, 0.034), (0.7, 0.19, 0.108, 0.030), (1.0, 0.262, 0.122, 0.036))]; o = mesh('scarpa_pinna', *grid(rows, False), co); m_ = o.modifiers.new('s', 'SOLIDIFY'); m_.thickness = 0.014; m_.offset = 0; bake(o); turn([o], s, math.cos(s * 0.16), math.sin(s * 0.16), V(s * 0.102, 0, 0.0))
globals()[WHO]()
