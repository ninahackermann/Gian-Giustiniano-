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
    panel('camicia', [(0.955, -0.062, 0.062), (0.88, -0.05, 0.05), (y + 0.02, -0.012, 0.012), (y, -0.001, 0.001)], M_('camicia', shirt, 0.4, 0.3), 0.003, 0.003); tie(tiem, 0.925, y + 0.03, 0.02)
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
    wh, jk, rd = M_('camicia', '#fffaf0', 0.4, 0.3), M_('giacca', '#b8763a', 0.35, 0.5), M_('sciarpa', '#e01f33', 0.42, 0.35); busto('camicia', wh, (0.060, 0.05), 0.9);
    for s in SS: P = [V(s * p.x, p.y, p.z) for p in armpts()]; sweep('manica_giacca' + sd(s), [V(s * 0.12, 0.90, 0), P[12], P[20], P[29]], (0.071, 0.056), jk)
    cuffs('polsino', 0.052, 0.0125, M_('risvolto', '#8f5424', 0.35, 0.5), 0.93); shell('giacca', grow(PF, 0.016, 0.76, 0.95)[::-1] + [(0.150, 0.745)], jk, 116, 424, 0.012); belt(0.675, 0.14, M_('cuoio', '#7a4322'), None, 0.02); pants(M_('pantaloni', '#fff4de', 0.4, 0.35), 0.32, (0.078, 0.063)); harness()
    for k, (y, r) in enumerate(((0.925, 0.118), (0.958, 0.108), (0.988, 0.098))): torus('sciarpa', (0, y, 0.006), r, r * 0.94, 0.036, rd, (0.10 - 0.1 * k, 0, 0.05 * (k - 1)))
    for i, (x, L, z) in enumerate(((0.055, 0.21, 0.15), (0.10, 0.15, 0.135))): sweep('sciarpa_coda', [(x, 0.945, 0.115), (x + 0.012, 0.93 - L * 0.45, z + 0.008), (x + 0.02, 0.93 - L, z)], (0.018, 0.024), rd, 2.0, (0, 0, 1)); [sweep('frangia', [(x + 0.02 + 0.014 * q, 0.922 - L, z), (x + 0.021 + 0.017 * q, 0.892 - L, z)], 0.0055, rd) for q in (-2, -1, 0, 1, 2)]
    sweep('sciarpa_dietro', [(-0.05, 0.95, -0.11), (-0.12, 0.88, -0.20), (-0.17, 0.74, -0.29), (-0.24, 0.66, -0.36)], (0.026, 0.034), rd, 2.2, (0, 0.6, -1)); shoes('#7a4322', '#a8622f', h=0.34)
def monaca():
    k, gd = M_('tonaca', '#2a2734', 0.32, 0.6), gold; cr = M_('colletto', '#fff3dc'); busto('tonaca', k, (0.064, 0.066), 0.6); g = shell('tonaca_gonna', [(0.124, 0.69), (0.158, 0.55), (0.185, 0.35), (0.205, 0.15)], k, th=0.012, wave=0.008, nw=8, sz=0.88); hem('tonaca_orlo', 0.203, 0.152, 0.010, M_('arancio_scuro', '#e07a1f'), 0.88, 0.008)
    for s in SS:
        P = [V(s * p.x, p.y, p.z) for p in armpts()]; sweep('manica_larga' + sd(s), [P[9], P[17], P[25], P[31]], (0.062, 0.088), k); cuff('bordo_manica' + sd(s), P[31], 0.084, 0.010, M_('arancio_scuro', '#e07a1f'), P[31] - P[25]); panel('collo_tonaca', [(0.966, s * 0.046, s * 0.070), (0.88, s * 0.020, s * 0.044), (0.80, s * -0.014, s * 0.010)], cr, 0.006, 0.004)
    chk = lambda u, v: ('#ffd27a' if (u * 6) % 1 < 0.07 or (v * 6) % 1 < 0.07 else ('#e8791f' if (int(u * 6) + int(v * 6)) % 2 else '#8f97a8')); km = lambda x, y, z: ((math.atan2(z, x) / (2 * math.pi)) % 1 * 2, y * 2.2)
    st = [on(0.105, 0.93, 0.012), on(0.06, 0.86, 0.014), on(-0.02, 0.77, 0.014), on(-0.10, 0.69, 0.012)]; bk = [on(0.105, 0.93, 0.012, True), on(0.06, 0.86, 0.014, True), on(-0.02, 0.77, 0.014, True), on(-0.10, 0.69, 0.012, True)]
    a = sweep('stola', bk[::-1] + [V(0.108, 0.965, 0)] + st, 0.012, None, 4.2, lambda p: (p[0] * 0.4, max(0, p[1] - 0.9) * 12, p[2])); texmat('stola', 192, 192, chk, km, a, rough=0.35, coat=0.5)
    b = shell('stola_gonna', [(0.142, 0.70), (0.176, 0.55), (0.200, 0.40)], None, 100, 330, 0.010, 0.88); b.data.materials.append(None) if False else None; b.data.materials.append(bpy.data.materials['stola']); setuv(b, km); torus('stola_anello', on(0.065, 0.87, 0.032), 0.026, 0.026, 0.008, gd, (math.pi / 2, 0, 0), 28, 10)
    for i in range(26): q = 2 * math.pi * i / 26; p = V(math.cos(q) * 0.105, 0.915 - 0.055 * math.sin(q) if math.sin(q) > 0 else 0.93, 0); z = on(p.x, p.y, 0.014).z if math.sin(q) > 0 else -0.09 + 0.02 * math.sin(q); ell('rosario', (p.x, p.y, z), (0.0135,) * 3, M_('grani', '#8a3f1f', 0.12, 1) if i % 5 else gd, seg=16)
    for s in SS: ell('orecchino' + sd(s), surf(-22, s * 62, 0.055), (0.026, 0.026, 0.026), gd); c, d = end(s, 1.0);
    torus('elastico', surf(74, 180, 0.055), 0.068, 0.068, 0.018, gd, V(0, 1, 0).rotation_difference(out(surf(70, 180, 0.1)).normalized()).to_euler())
    legs(cr); shoes('#2a2734', '#e07a1f', 'scarpa', sole='#a8622f')
def felina(devil=False):
    k = mat('tuta_lucida', '#15131c', 0.16, 1.0); busto('tuta', k, (0.062, 0.053), 0.97); pants(k, 0.16, (0.077, 0.06)); acc_ = M_('rosso_lucido', '#ff1f45', 0.12, 1) if devil else gold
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
        ears(k, M_('viola_lucido', '#8a3cff', 0.12, 1), 0.15); L = mat('lente', '#9a4dff', 0.05, 1.0, emit=0.15)
        sweep('occhialoni_fascia', [surf(34 - 26 * (1 - math.cos(math.radians(lo))) / 2 , lo, 0.074) for lo in range(-180, 181, 12)], 0.013, k, 1.9, out, cap=False)
        for s in SS: p = surf(39, s * 17, 0.082); d = out(p); torus('occhialoni' + sd(s), p, 0.064, 0.054, 0.016, gold, V(0, 1, 0).rotation_difference(d.normalized()).to_euler()); place(ell('lente' + sd(s), (0, 0, 0), (0.06, 0.05, 0.022), L), p, d)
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
def mezzanotte():
    """Rosa di Mezzanotte: abito da gran sera color prugna, gonna a grandi petali orlati d'argento, mantellina corta con una falce di luna"""
    pl, p2, p3 = M_('prugna', '#6b1f5c', 0.26, 0.8), M_('prugna_chiaro', '#93357e', 0.28, 0.8), M_('malva', '#d9a3d6', 0.3, 0.7); sv = M_('argento', '#e3e8f4', 0.16, 0.5, metal=1.0); pearl = M_('perla', '#fdf4ff', 0.12, 1)
    busto('corpetto', pl, (0.060, 0.050), 0.95); cuffs('polsino', 0.050, 0.0105, sv, 0.95)
    for k in range(5): a = -0.052 + 0.026 * k; sweep('corpetto_piega', [on(a * 1.7, 0.86, 0.001), on(a * 1.2, 0.78, 0.002), on(a * 0.8, 0.705, 0.002)], lambda t: 0.002 + 0.0055 * math.sin(math.pi * t), p2, 1.6, (0, 0, 1))
    for y in (0.835, 0.795, 0.755): ell('bottone', on(0, y, 0.011), (0.0095, 0.0095, 0.007), pearl, seg=16)
    # gonna: sottogonna color malva e tre giri di petali sovrapposti, ognuno con il bordo d'argento
    g = shell('gonna', [(0.126, 0.69), (0.185, 0.56), (0.235, 0.38), (0.262, 0.20)], p3, wave=0.012, nw=12, sz=0.9); hem('gonna_orlo', 0.262, 0.202, 0.009, sv, 0.9, 0.012, 12)
    for tier, (n, L, y0, r0, w, m, sl) in enumerate(((8, 0.40, 0.66, 0.128, 0.118, pl, 0.40), (8, 0.29, 0.68, 0.132, 0.108, p2, 0.47), (7, 0.18, 0.695, 0.134, 0.098, pl, 0.62))):
        for i in range(n):
            q0 = 2 * math.pi * (i + 0.5 * tier) / n + math.pi / 2
            def P_(u, v, off=0.0):      # u = lungo il petalo, v = da un lato all'altro
                h = w * math.sin(math.pi * min(1, 0.20 + 0.68 * u) ** 1.15) ** 0.75 * (1 if u < 0.86 else math.sqrt(max(0, 1 - ((u - 0.86) / 0.14) ** 2)))
                r = r0 + sl * L * u ** 0.85 + 0.012 * tier + 0.022 * u * u * (1 - v * v) + off; a = q0 + v * h / max(0.1, r); return V(r * math.cos(a), y0 - L * u - 0.004 * tier, r * math.sin(a) * 0.9)
            rows = [[P_(k / 16, j / 8 - 1) for j in range(17)] for k in range(17)]; o = mesh('gonna_petalo_%d' % tier, *grid(rows, False), m); s_ = o.modifiers.new('s', 'SOLIDIFY'); s_.thickness = 0.007; s_.offset = 0; bake(o)
            sweep('gonna_filo', [P_(k / 12, -1, 0.001) for k in range(2, 13)] + [P_(k / 12, 1, 0.001) for k in range(11, 1, -1)], 0.0042, sv, res=2, n=8)
    torus('fascia', (0, 0.70, 0), 0.134, 0.114, 0.016, sv); star(0.030, sv, (0, 0.70, 0.132), (0, 0.1, 1), 0.4); ell('gemma', (0, 0.70, 0.147), (0.010, 0.010, 0.006), M_('ametista', '#b05cff', 0.05, 1))
    # mantellina corta con lo scollo morbido
    shell('mantellina', [(0.088, 0.972), (0.135, 0.935), (0.182, 0.865), (0.205, 0.795)], p2, 100, 440, 0.011, 0.88, 0.009, 11, n=110)
    sweep('mantellina_bordo', [V(math.cos(a) * (0.205 + 0.009 * math.sin(11 * a)), 0.796, math.sin(a) * (0.205 + 0.009 * math.sin(11 * a)) * 0.88) for a in (math.radians(100 + 340 * i / 90) for i in range(91))], 0.0075, sv, res=1)
    for i in range(18): q = 2 * math.pi * i / 18; ell('colletto', (math.cos(q) * 0.094, 0.968 - 0.012 * max(0, math.sin(q)), math.sin(q) * 0.086), (0.023, 0.015, 0.022), p3, seg=14)
    c = V(0, 0.905, 0.142); mo = [V(c.x + 0.034 * math.cos(a), c.y + 0.034 * math.sin(a), c.z) for a in (math.radians(50 + 260 * i / 16) for i in range(17))]; sweep('spilla_luna', mo, lambda t: 0.002 + 0.0125 * math.sin(math.pi * t), sv, res=2); star(0.014, sv, c + V(0.012, 0, 0.002), (0, 0, 1), 0.4)
    # capelli raccolti, cerchietto d'argento con luna, stelline e un fiore di notte
    hband(sv, 0.0105)
    for la, lo, r in ((80, 40, 0.021), (72, 62, 0.027), (54, 78, 0.021), (72, -62, 0.021)): p = surf(la, lo, 0.088); star(r, sv, p, out(p) + V(0, 0, 0.1), 0.4)
    p = surf(40, 66, 0.085); flower(0.064, p2, sv, p, out(p) + V(0, 0, 0.14), 6); flower(0.040, p3, pearl, p + out(p).normalized() * 0.016, out(p) + V(0, 0, 0.14), 5)
    for s in SS: e = surf(-30, s * 63, 0.03); sweep('orecchino' + sd(s), [e, e + V(0, -0.05, 0)], 0.003, sv, n=8); ell('orecchino' + sd(s), e + V(0, -0.062, 0), (0.0125, 0.017, 0.0125), pearl, seg=16)
    legs(p3); shoes('#6b1f5c', '#e3e8f4', h=0.17, sole='#3a1233')

def mirtilla():
    """Mirtilla (dall'immagine dell'autore): capelli rosa con due cornetti neri e oro, vestitino nero con colletto e polsini bianchi"""
    bk, wh, go = M_('vestito_nero', '#201d26', 0.42, 0.35), M_('bianco_stoffa', '#fbf8f2', 0.42, 0.3), M_('oro_caldo', '#f0b43a', 0.24, 0.7, metal=0.35); busto('vestito', bk)
    for s in SS: fuse('manica' + sd(s), [slv(s, 0.066, 0.060, 0.90)], 0.006, 3, bk)
    cuffs('manica_polso', 0.054, 0.0175, wh, 0.92)
    shell('gonna', [(0.140, 0.665), (0.178, 0.570), (0.222, 0.440), (0.246, 0.350)], bk, th=0.014, wave=0.012, nw=9, sz=0.88); hem('gonna_bordo', 0.244, 0.352, 0.0085, go, 0.88, 0.012); belt(0.668, 0.150, go, None, 0.0085)
    panel('scollo', [(0.950, -0.045, 0.045), (0.900, -0.040, 0.040), (0.845, -0.004, 0.004)], wh, 0.006, 0.003)
    for s in SS: panel('colletto' + sd(s), [(0.962, s * 0.030, s * 0.088), (0.915, s * 0.034, s * 0.112), (0.870, s * 0.012, s * 0.080), (0.838, s * 0.000, s * 0.012)], bk, 0.013, 0.006); sweep('colletto_riga' + sd(s), [on(s * 0.112, 0.912, 0.020), on(s * 0.078, 0.866, 0.022), on(s * 0.010, 0.834, 0.022)], 0.0048, go)
    torus('colletto_bianco', (0, 0.962, 0.004), 0.082, 0.074, 0.0150, wh, (0.14, 0, 0))
    for s in SS: ell('spilla', on(s * 0.0135, 0.806 + 0.009 * s, 0.014), (0.0175, 0.0165, 0.010), M_('arachide', '#e2b169', 0.4, 0.4), (0, 0, 0.5), 18)
    legs(skin)
    for s in SS: sweep('calza' + sd(s), [(s * 0.0985, 0.225, -0.012), (s * 0.1, 0.12, -0.034)], 0.0665, wh); cuff('calza_bordo' + sd(s), (s * 0.0985, 0.228, -0.010), 0.062, 0.011, wh, (0, 1, 0))
    shoes('#1b1920', '#1b1920', 'bassa', sole='#121016')
    for s in SS:          # cornetti neri con il merletto d'oro
        d = (out(surf(46, s * 74)).normalized() + V(s * 0.12, 0.22, 0)).normalized(); b = surf(46, s * 74, 0.092); M = Matrix.Translation(G(b)) @ Vector((0, 0, 1)).rotation_difference(G(d)).to_matrix().to_4x4()
        def at_(o): o.data.transform(M); return o
        at_(lathe('cornetto' + sd(s), [(0.001, -0.030), (0.080, -0.026), (0.092, 0.000), (0.080, 0.030), (0.050, 0.085), (0.021, 0.138), (0.001, 0.152)], M_('cornetto_nero', '#1c1a21', 0.25, 0.9), n=44, soft=5))
        rows = [[V(math.cos(a) * r, y + (0.010 * abs(math.sin(5.5 * a)) if k in (2, 3) else 0), math.sin(a) * r) for a in (2 * math.pi * j / 110 for j in range(110))] for k, (r, y) in enumerate(((0.086, 0.002), (0.095, 0.004), (0.0800, 0.036), (0.0720, 0.038), (0.086, 0.002)))]
        at_(mesh('cornetto_oro' + sd(s), *grid(rows), go)); at_(torus('cornetto_giro' + sd(s), (0, 0.002, 0), 0.091, 0.091, 0.0065, go))

# ============================================================ LUI
def comandante():
    wh, jk, gn = M_('camicia', '#fffaf0', 0.4, 0.3), M_('giacca', '#c08a4a', 0.35, 0.5), M_('mantello', '#1f8a55', 0.4, 0.4); busto('camicia', wh, (0.062, 0.05), 0.9)
    for s in SS: P = [V(s * p.x, p.y, p.z) for p in armpts()]; sweep('manica_giacca' + sd(s), [V(s * 0.12, 0.90, 0), P[12], P[20], P[29]], (0.075, 0.057), jk)
    cuffs('polsino', 0.053, 0.0125, M_('risvolto', '#9a6428', 0.35, 0.5), 0.93); shell('giacca', grow(PM, 0.016, 0.70, 0.95)[::-1] + [(0.178, 0.715)], jk, 116, 424, 0.012); pants(M_('pantaloni', '#fff4de', 0.4, 0.35), 0.32, (0.082, 0.063)); harness()
    panel('cordino', [(0.94, -0.006, 0.006), (0.80, -0.004, 0.004)], dark, 0.006, 0.002); ell('gemma', on(0, 0.915, 0.016), (0.022, 0.026, 0.012), M_('smeraldo', '#19d27a', 0.05, 1)); torus('gemma_bordo', on(0, 0.915, 0.012), 0.023, 0.027, 0.006, gold, (math.pi / 2, 0, 0), 28, 8)
    shell('mantello', [(0.15, 0.94), (0.215, 0.82), (0.255, 0.55), (0.30, 0.22)], gn, 152, 388, 0.012, 0.86, 0.020, 9); hemP = [V(math.cos(a) * (0.30 + 0.02 * math.sin(9 * a)), 0.222, math.sin(a) * (0.30 + 0.02 * math.sin(9 * a)) * 0.86) for a in (math.radians(152 + 236 * i / 60) for i in range(61))]; sweep('mantello_bordo', hemP, 0.0105, gold, res=2)
    torus('cappuccio', (0, 0.948, -0.012), 0.125, 0.115, 0.034, gn, (-0.1, 0, 0)); fuse('cappuccio_dietro', [ell('c', (0, 0.915, -0.145), (0.125, 0.075, 0.062))], 0.008, 2, gn)
    for s in SS: ell('fermaglio' + sd(s), (s * 0.075, 0.915, 0.115), (0.021, 0.021, 0.011), gold)
    sweep('catenella', [(-0.075, 0.915, 0.122), (0, 0.885, 0.150), (0.075, 0.915, 0.122)], 0.0055, gold); shoes('#7a4322', '#a8622f', h=0.34)
def impiegato():
    """Capitan Brina (dal disegno dell'autore): camicia blu notte con le maniche arrotolate, bretelle di cuoio, orologio, occhiali metallici con lenti verdi, lama fasciata sulla schiena"""
    nv, nd, le, si = M_('camicia', '#2c3b6b', 0.42, 0.3), M_('camicia_scura', '#1f2b52', 0.42, 0.3), M_('cuoio', '#9a5a2a', 0.32, 0.7), M_('metallo', '#b9bec8', 0.2, 0.4, metal=1.0)
    busto('camicia', nv, (0.084, 0.074), 0.68, [(r * (1.0 if y < 0.62 else 1.07 if y < 0.75 else 1.13), y) for r, y in PM]); cuffs('manica_risvolto', 0.071, 0.017, nd, 0.68)
    for s in SS:
        P = [V(s * p.x, p.y, p.z) for p in armpts()]; sweep('braccio_forte' + sd(s), [P[17], P[21], P[26], P[31]], lambda t: 0.050 + 0.009 * math.sin(math.pi * min(1, t * 1.2)), skin)
        for back in (False, True): sweep('bretella' + sd(s), [on(s * x, y, 0.006, back) for x, y in ((0.090, 0.935), (0.095, 0.87), (0.092, 0.78), (0.085, 0.685))], 0.0065, le, 2.6, lambda p: (p[0] * 0.6, 0, p[2]))
        ell('bretella_fibbia' + sd(s), on(s * 0.094, 0.80, 0.013), (0.021, 0.013, 0.006), si, seg=16)
        sweep('colletto' + sd(s), [V(s * 0.020, 0.915, 0.128), V(s * 0.062, 0.962, 0.098), V(s * 0.088, 0.985, 0.03), V(s * 0.062, 0.992, -0.055)], (0.013, 0.018), nd, 1.7, (0, 0.6, 1))
    panel('scollo', [(0.965, -0.045, 0.045), (0.92, -0.026, 0.026), (0.875, -0.001, 0.001)], skin, 0.004, 0.002); panel('abbottonatura', [(0.875, -0.012, 0.012), (0.70, -0.012, 0.012)], nd, 0.004, 0.002); buttons((0.84, 0.785, 0.73), si, r=0.008)
    P = armpts(); a, b = P[28], P[30]; cuff('polsino_orologio', a, 0.050, 0.010, M_('cinturino', '#1c1a20', 0.35, 0.5), b - a); w = a + V(0.050, 0.012, 0.012); d = V(1, 0.25, 0.25)
    place(ell('polsino_cassa', (0, 0, 0), (0.030, 0.030, 0.014), si, seg=24), w, d); place(ell('polsino_quadrante', (0, 0, 0.007), (0.022, 0.022, 0.0095), M_('quadrante', '#3f7fd0', 0.08, 1), seg=20), w, d)
    pt = M_('pantaloni', '#c4a273', 0.42, 0.3); pants(pt, 0.14, cuffm=M_('pantaloni_risvolto', '#a38152')); belt(0.668, 0.168, M_('cintura', '#5a3318', 0.3, 0.7), si); shoes('#5f351b', '#3a2010', 'scarpa', sole='#22150d')
    L = mat('lenti_verdi', '#7f9420', 0.15, 0.8)
    for s in SS:      # occhiali: due coppe metalliche con lenti tonde
        p = surf(EL + 1, s * 21, 0.004); d = V(s * 0.24, 0.0, 1).normalized(); sweep('occhiali_coppa' + sd(s), [p - d * 0.03, p + d * 0.030], (0.070, 0.061), si, n=32, cap=False); place(torus('occhiali_bordo' + sd(s), (0, 0, 0), 0.056, 0.056, 0.0085, M_('metallo_scuro', '#6f7683', 0.2, 0.4, metal=1.0), (math.pi / 2, 0, 0), 36, 10), p + d * 0.050, d)
        place(ell('occhiali_vetro' + sd(s), (0, 0, 0), (0.053, 0.053, 0.020), L), p + d * 0.048, d); place(ell('occhiali_luce' + sd(s), (-0.018, 0.020, 0.0155), (0.013, 0.008, 0.004), glint, (0, 0, 0.6), 14), p + d * 0.048, d)
        sweep('stanghetta' + sd(s), [surf(-1, s * 38, 0.020), surf(0, s * 58, 0.022), surf(0, s * 88, 0.016)], (0.017, 0.007), si, 0.6, out)
    sweep('ponte', [surf(0, -7, 0.038), surf(3, 0, 0.040), surf(0, 7, 0.038)], 0.0085, si)
    sweep('segno', [surf(-20, 51, 0.0005), surf(-29, 44, 0.0005), surf(-35, 41, 0.0005)], lambda t: 0.0008 + 0.0022 * math.sin(math.pi * t), M_('segno', '#c9764f', 0.5, 0.2))
    q0, q1 = V(-0.20, 0.55, -0.205), V(0.13, 0.80, -0.215); d = (q1 - q0).normalized(); cl, sp = M_('fascia', '#efe6d0', 0.55, 0.2), M_('macchie', '#2a2420', 0.5, 0.3); u = V(-d.y, d.x, 0)      # lama corta e smussata, fasciata
    sweep('zaino_lama', [q0, q1], 0.0165, cl, 3.6, (0, 0, 1), res=12); sweep('zaino_manico', [q1, q1 + d * 0.15], 0.0165, M_('manico', '#2b2a33', 0.35, 0.6)); cuff('zaino_guardia', q1 + d * 0.022, 0.022, 0.009, si, d); sweep('zaino_cinghia', [on(-0.13, 0.72, 0.010, True), q0.lerp(q1, 0.5) + V(0, 0, 0.004), on(0.13, 0.82, 0.010, True)], 0.0065, le, 2.2, (0, 0, -1))
    for i in range(12): t = (i + 0.5) / 12; k = (0.030, -0.026, 0.004)[i % 3]; ell('zaino_macchia', q0.lerp(q1, t) + u * k + V(0, 0, -0.0155), (0.0135, 0.0095, 0.0035), sp, (0, 0, i * 1.1), 12)
def stregone():
    k, nv = M_('divisa', '#1c2350', 0.3, 0.6), M_('divisa_bordo', '#3f4fb0', 0.25, 0.8); busto('divisa', k, (0.066, 0.056), 0.98); pants(k, 0.14); cuffs('polsino', 0.052, 0.010, nv, 0.98); shell('colletto_alto', [(0.122, 1.045), (0.110, 1.0), (0.106, 0.94)], k, th=0.014, sz=0.95); hem('colletto_bordo', 0.121, 1.044, 0.0095, nv, 0.95)
    sweep('chiusura', [on(0.022, y, 0.003) for y in (0.94, 0.85, 0.75, 0.65, 0.58)], 0.0055, nv); buttons((0.88, 0.80, 0.72), M_('argento', '#dfe4ee', 0.12, 0.4, metal=1.0), 0.046, 0.012); shoes('#15131c', '#3f4fb0', 'scarpa', sole='#0f0d14')
    rows = [[surf(la, lo, d) for lo in range(-180, 180, 5)] for la, d in ((-17, -0.004), (-16.5, 0.012), (-8, 0.017), (4, 0.018), (13, 0.015), (18.5, 0.012), (19, -0.004))]; bm_ = M_('benda', '#17141f', 0.35, 0.5); mesh('benda', *grid(rows), bm_)
    for la in (-5, 6): sweep('benda_piega', [surf(la + 1.5 * math.sin(lo * 0.05), lo, 0.0165) for lo in range(-90, 91, 12)], 0.0032, M_('benda_piega', '#3a3450'), 1.6, out)
    for k_ in SS: sweep('benda_nodo', [surf(-4, 178, 0.045), surf(-16, 174 + 14 * k_, 0.09), surf(-34, 172 + 22 * k_, 0.10)], (0.012, 0.022), bm_, 1.8, (0, 0, 1))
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
    """Agente Laguna (dal disegno dell'autore): completo verde salvia con gilet, cravatta rossa, guanti neri, auricolare e spilla a piuma dorata"""
    c, lap = '#7d9a80', '#5f7c65'; suit(c, lap, '#fffdf6', M_('cravatta', '#c93226', 0.28, 0.7), 0.72); pants(M_('giacca', c), 0.14, cuffm=M_('risvolti', lap)); gi = M_('gilet_verde', '#56725c', 0.4, 0.4)
    for s in SS: panel('gilet' + sd(s), [(0.850, s * 0.020, s * 0.052), (0.80, s * 0.004, s * 0.040), (0.76, s * 0.001, s * 0.026), (0.725, s * 0.0005, s * 0.012)], gi, 0.0150, 0.003)
    buttons((0.67, 0.615), M_('bottoni', '#2f3f35', 0.15, 1)); shoes('#3a241a', '#22150f', 'scarpa', sole='#17100c')
    panel('fazzoletto', [(0.868, 0.082, 0.112), (0.846, 0.078, 0.116)], white, 0.017, 0.004, n=6); panel('taschino', [(0.848, 0.074, 0.120), (0.836, 0.074, 0.120)], M_('risvolti', lap, 0.35, 0.5), 0.016, 0.003, n=6)
    p = on(0.082, 0.905, 0.020)      # spilla: una piuma di calopsita
    for k in (-1, 0, 1): sweep('spilla', [p + V(k * 0.002, -0.014, 0), p + V(k * 0.009, 0.004, 0.004), p + V(k * 0.012, 0.020 - 0.004 * abs(k), 0.002)], lambda t: 0.002 + 0.0052 * math.sin(math.pi * (0.1 + 0.85 * t)), gold, 1.3, (0, 0, 1), 10, 4)
    cuffs('guanto_bordo', 0.043, 0.010, M_('guanti_neri', '#1b1a20', 0.35, 0.6), 1.0)
    bk = M_('auricolare', '#17161c', 0.15, 1); e = surf(-6, 84, 0.026); ell('auricolare', e, (0.020, 0.024, 0.022), bk, seg=20); sweep('auricolare_asta', [e + V(0, -0.008, 0.012), e + V(-0.004, -0.060, 0.026)], (0.0105, 0.0085), bk)
globals()[WHO]()
