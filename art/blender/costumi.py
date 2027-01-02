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
def pants(m, y=0.15, r=(0.082, 0.07), cuffm=None, zf=-0.026):      # zf: quanto sta indietro l'orlo (dentro uno stivale: -0.006)
    a = fuse('pantaloni', [ell('b', (0, 0.545, 0), (0.156 if ME else 0.138, 0.085, 0.13 if ME else 0.116))] + [sweep('g', [(s * 0.077, 0.53, 0), (s * 0.09, 0.36, 0.004), (s * 0.099, y, zf)], r) for s in SS], 0.0075, 6, m)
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

# ============================================================ attrezzi per cappelli, pellicce e maglie (gennaio 2027)
def testiera(dy=0.170, dz=-0.030, dx=0.0, ax=-0.12, az=0.0):
    """gli assi di un cappello: dove poggia sulla testa e quanto e' inclinato. Rende: punto, punto al contrario, direzione"""
    from mathutils import Euler
    O_ = C + V(dx, dy, dz); Q_ = Euler((ax, 0.0, az)).to_matrix(); i_ = Q_.transposed(); return (lambda p: O_ + Q_ @ V(*p)), (lambda p: i_ @ (V(*p) - O_)), (lambda d: Q_ @ V(*d))
def tornito(nome, prof, w_, m, n=96, onda=None, soft=5, sz=0.985):
    """solido di rotazione negli assi di un cappello; onda(a, t, r, y) -> (dr, dy)"""
    P = catmull([(r, y, 0) for r, y in prof], soft) if soft else [V(r, y, 0) for r, y in prof]; rows = []
    for i, c_ in enumerate(P):
        row = []
        for j in range(n): a = 2 * math.pi * j / n; dr, dy = onda(a, i / (len(P) - 1), c_.x, c_.y) if onda else (0, 0); row.append(w_(((c_.x + dr) * math.cos(a), c_.y + dy, (c_.x + dr) * math.sin(a) * sz)))
        rows.append(row)
    return mesh(nome, *grid(rows), m)
def uv_giro(o, i_, v0, v1):
    """coordinate per un disegno che gira intorno a un cappello, senza la riga storta dove il giro si chiude"""
    me = o.data; L = me.uv_layers.new(name='UVMap') if not me.uv_layers else me.uv_layers[0]; an = lambda p: (math.atan2(p.z, p.x) / (2 * math.pi)) % 1.0; gv = lambda co: V(co.x, co.z, -co.y)
    for f in me.polygons:
        a0 = an(i_(gv(f.center)))
        for l in f.loop_indices:
            p = i_(gv(me.vertices[me.loops[l].vertex_index].co)); a = an(p); a += 1 if a0 - a > 0.5 else -1 if a - a0 > 0.5 else 0; L.data[l].uv = (min(0.9999, max(0.0001, a)), min(0.999, max(0.001, (p.y - v0) / (v1 - v0))))
def disegno(nome, w, h, fn, rough=0.5, coat=0.2):
    """materiale con una figura disegnata da fn(u, v) -> (r, g, b) fra 0 e 1, calcolata in blocco"""
    import numpy as np
    m = mat(nome, '#ffffff', rough, coat); im = bpy.data.images.new(nome, w, h); u, v = np.meshgrid((np.arange(w) + 0.5) / w, (np.arange(h) + 0.5) / h); c = fn(u, v); im.pixels.foreach_set(np.concatenate([np.clip(c, 0, 1), np.ones((h, w, 1))], 2).astype('f4').ravel()); im.update(); im.pack(); nt = m.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; nt.links.new(t.outputs[0], next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color']); return m
def tinte_(*c): import numpy as np; return [np.array(srgb(k)) for k in c]
def sopra_(K, c, q): return K + (c - K) * q[..., None]      # mette un colore sopra il disegno, dove q vale 1
def pelliccia(nome, punti, r, m, passo=0.030, n=9, lungo=1.55, seme=3, chiuso=False, vox=0.0060, verso=1):
    """un bordo di pelo folto: un tubo morbido con tanti ciuffetti che vanno un po' di qua e un po' di la'"""
    import random
    z = random.Random(seme); P = catmull([tuple(p) for p in punti], 10); L = [0.0]; D_ = [sweep('p', punti, r * 0.80, None, 1.0, None, 12, 8, not chiuso)]
    for a, b in zip(P, P[1:]): L.append(L[-1] + (b - a).length)
    k = 0; s_ = 0.0
    while s_ < L[-1]:
        i = next((j for j in range(len(L) - 1) if L[j + 1] >= s_), len(L) - 2); t = (s_ - L[i]) / max(1e-6, L[i + 1] - L[i]); c = P[i].lerp(P[i + 1], t); T_ = (P[min(len(P) - 1, i + 1)] - P[max(0, i - 1)]).normalized(); a_ = V(0, 1, 0) if abs(T_.y) < 0.9 else V(1, 0, 0); e1 = (a_ - T_ * a_.dot(T_)).normalized(); e2 = T_.cross(e1)
        for j in range(n):
            f = 2 * math.pi * (j + 0.5 * (k % 2)) / n + z.uniform(-0.25, 0.25); e = e1 * math.cos(f) + e2 * math.sin(f); g = T_ * (0.75 + z.uniform(-0.25, 0.25)) * verso + V(0, -0.45, 0); g = g - e * g.dot(e); l = r * lungo * z.uniform(0.60, 0.95); q = c + e * r * 0.52
            D_.append(sweep('p', [q, q + e * l * 0.46 + g * l * 0.10, q + e * l * 0.70 + g * l * 0.42, q + e * l * 0.66 + g * l * 0.80], lambda t: r * (0.40 + 0.06 * math.sin(math.pi * t)) * (1 - 0.66 * t ** 1.5), None, 1.0, None, 9, 3))
        k += 1; s_ += passo
    return fuse(nome, D_, vox, 1, m)
def piumaggio(nome, b_, d_, nor, piega, L, W, asta, cols=('#ffffff', '#d5dbfa', '#a3addf'), curva=0.42, rough=0.5):
    """una piuma di struzzo: l'asta parte verso d_ e ricade verso piega, le barbe salgono inclinate, il bordo ha qualche taglio; la faccia piatta guarda nor"""
    import numpy as np
    d = V(*d_).normalized(); z_ = V(*nor); z_ = (z_ - d * z_.dot(d)).normalized(); l = V(*piega); l = (l - d * l.dot(d) - z_ * l.dot(z_)).normalized(); N, M = 48, 9; b_ = V(*b_)
    asse = lambda t: b_ + d * (L * (t - 0.34 * t ** 3.2)) + l * (L * curva * t ** 2.4) + z_ * (L * 0.05 * math.sin(math.pi * t)); tg = lambda t: (asse(min(1, t + 0.012)) - asse(max(0, t - 0.012))).normalized()
    TA = {1: (0.30, 0.52, 0.71, 0.87), -1: (0.40, 0.62, 0.80)}; W_ = lambda t: W * 0.5 * math.sin(math.pi * (0.06 + 0.86 * t ** 0.92)) ** 0.62
    def largo(t, s): k = max([max(0.0, 1 - abs(t - c) / 0.050) for c in TA[s]]); return W_(t) * (1 - 0.42 * k ** 1.5) * (1 + 0.05 * math.sin(95 * t + s))
    su, gi, U1, U2 = [], [], [], []
    for i in range(N + 1):
        t = i / N; T_ = tg(t); e = T_.cross(z_).normalized(); e = e if e.dot(l) > 0 else -e; c = asse(t); a, b, ua, ub = [], [], [], []
        for j in range(M):
            u = 2 * j / (M - 1) - 1; s = 1 if u >= 0 else -1; w = largo(t, s) * abs(u); p = c + e * (s * w) + T_ * (w * 0.62 * (1 - 0.35 * t)) + z_ * (0.010 * u * u * math.sin(19 * t + 1.5 * s) - 0.016 * u * u); q = 0.0040 * (1 - u * u) + 0.0006; a.append(p + z_ * q); b.append(p - z_ * q); ua.append((t, 0.5 + 0.5 * u)); ub.append((t, 0.5 + 0.5 * u))
        su.append(a); gi.append(b); U1.append(ua); U2.append(ub)
    righe = [a + b[::-1] for a, b in zip(su, gi)]; UV = [q for a, b in zip(U1, U2) for q in a + b[::-1]]
    def barbe(u, v): a, b, c = tinte_(*cols); k = np.abs(v - 0.5) * 2; x = (u * 62 - k * 7.5) % 1; f = np.clip(1 - np.abs(x - 0.5) * 3.2, 0, 1); K = b + (a - b) * np.clip(k * 1.25, 0, 1)[..., None]; K = sopra_(K, c, f * 0.42); return sopra_(K, a, np.clip((u - 0.80) / 0.2, 0, 1) * 0.6)
    o = mesh(nome, *grid(righe), disegno('barbe_' + nome, 384, 96, barbe, rough, 0.1)); me = o.data; uv = me.uv_layers.new(name='UVMap') if not me.uv_layers else me.uv_layers[0]
    for f in me.polygons:
        for k in f.loop_indices: q = UV[me.loops[k].vertex_index]; uv.data[k].uv = (min(0.998, max(0.002, q[0])), min(0.995, max(0.005, q[1])))
    for g in (1, -1): sweep(nome + '_asta', [asse(t) + z_ * g * 0.0042 for t in (0, 0.2, 0.4, 0.6, 0.8, 0.94)], lambda t: 0.0036 * (1 - 0.78 * t), asta, 1.0, None, 6, 3)
    o['conta'] = 2.0; return o
def stoffa(nome, f, m, N=96, M=22, th=0.009, dentro=0.0, uvf=None):
    """un telo qualunque, con lo spessore e le coordinate per il disegno: f(u, v) -> punto; u da una parte all'altra (0..1), v dall'alto in basso (0..1). dentro = quanto sta sotto la superficie (per le fodere)"""
    P = [[V(*f(j / N, i / M)) for j in range(N + 1)] for i in range(M + 1)]; n_ = [[(P[i][min(N, j + 1)] - P[i][max(0, j - 1)]).cross(P[min(M, i + 1)][j] - P[max(0, i - 1)][j]) for j in range(N + 1)] for i in range(M + 1)]
    s = 1 if sum(n_[i][j].normalized().dot(V(P[i][j].x, 0, P[i][j].z)) for i in range(M + 1) for j in range(N + 1)) > 0 else -1; n_ = [[(q * s).normalized() for q in r] for r in n_]; righe, D_ = [], {}
    for i, a, b in [(0, 0.35, 0.65)] + [(i, 0.0, 1.0) for i in range(M + 1)] + [(M, 0.35, 0.65)]:
        su = [P[i][j] - n_[i][j] * (dentro + th * a) for j in range(N + 1)]; gi = [P[i][j] - n_[i][j] * (dentro + th * b) for j in range(N + 1)]; righe.append(su + gi[::-1])
        for r in (su, gi):
            for j, p in enumerate(r): D_[tuple(round(c, 5) for c in G(p))] = tuple(min(0.999, max(0.001, k)) for k in (uvf(j / N, i / M) if uvf else (j / N, 1 - i / M)))
    o = mesh(nome, *grid(righe), m); me = o.data; uv = me.uv_layers.new(name='UVMap') if not me.uv_layers else me.uv_layers[0]; U = [D_.get(tuple(round(c, 5) for c in v.co), (0.5, 0.5)) for v in me.vertices]
    for l in me.loops: uv.data[l.index].uv = U[l.vertex_index]
    o['liscio'] = 1; return o
def lungo_profilo(prof, soft=6):
    """t (0..1) -> (raggio, altezza) lungo un profilo, a passi uguali di lunghezza"""
    P = catmull([(r, y, 0) for r, y in prof], soft); L = [0.0]
    for a, b in zip(P, P[1:]): L.append(L[-1] + (b - a).length)
    def q(t):
        s = max(0.0, min(1.0, t)) * L[-1]; i = next((k for k in range(len(L) - 2) if L[k + 1] >= s), len(L) - 2); w = (s - L[i]) / max(1e-9, L[i + 1] - L[i]); p = P[i].lerp(P[i + 1], w); return p.x, p.y
    return q
def canna(nome, A, B, prof, m, n=28):
    """un solido di rotazione lungo l'asse A -> B: prof = [(raggio, dove 0..1)]"""
    A, B = V(*A), V(*B); d = (B - A).normalized(); e1 = d.cross(V(0, 0, 1) if abs(d.z) < 0.9 else V(1, 0, 0)).normalized(); e2 = d.cross(e1); return mesh(nome, *grid([[A.lerp(B, t) + (e1 * math.cos(a) + e2 * math.sin(a)) * max(1e-4, r) for a in (2 * math.pi * j / n for j in range(n))] for r, t in prof]), m)
def raggi_(X, Y, R, lunghi=4, corti=4, largo=0.17, k=0.58, giro=0.0):
    """una stella a raggi sottili disegnata: X, Y in metri dal suo centro; rende 0..1 (1 dentro)"""
    import numpy as np
    q = np.zeros_like(X); n = lunghi + corti
    for i in range(n):
        a = math.pi / 2 + giro + 2 * math.pi * i / n; L = R * (1 if i % 2 == 0 or not corti else k); u, w = X * math.cos(a) + Y * math.sin(a), np.abs(-X * math.sin(a) + Y * math.cos(a)); q = np.maximum(q, np.clip((R * largo * (1 - u / L) - w) / (R * 0.030) + 0.5, 0, 1) * (u > -R * 0.05))
    return q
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
    """Guerriera delle piume: corazza leggera di scaglie fatte come piume, verde acqua e rame, gonna di piume, diadema con tre piume di rame per lato, piccolo scudo di legno con la piuma dipinta; la cresta di ricci e' il suo ciuffo"""
    global TB
    te, tm, ac = M_('piuma_petrolio', '#1b6268', 0.42, 0.35), M_('piuma_verdeacqua', '#36988f', 0.40, 0.40), M_('piuma_acqua', '#9adccb', 0.42, 0.35); ra, rs = M_('rame', '#d9946a', 0.27, 0.4, metal=1.0), M_('rame_scuro', '#a8684a', 0.34, 0.3, metal=1.0); cu, cr, sc = M_('cuoio', '#6c4a39', 0.5, 0.3), M_('panna', '#fdeed6', 0.55, 0.2), M_('calzamaglia', '#1d3b43', 0.55, 0.15)
    busto('busto', sc, (0.0590, 0.0520), 0.56); cuffs('manica_bordo', 0.0505, 0.0085, ra, 0.56)
    for j, (y, m) in enumerate(((0.726, te), (0.764, tm), (0.802, te), (0.840, tm), (0.878, te), (0.912, ac))):      # le scaglie, dal basso: ogni fila copre l'attacco di quella sotto
        n = 15 if j < 5 else 13
        for i in range(n):
            a = 360 * (i + 0.25 + 0.5 * (j % 2)) / n; p, nn = around(TB, a, y, 0.0055)
            if abs(p.x) > 0.112 and y > 0.83: continue
            penna('scaglia', p + V(0, 0.014, 0), V(nn.x * 0.20, -1, nn.z * 0.20), 0.070 - 0.010 * (j == 5), 0.064, m, nn, 0.13, 8, 3)
    torus('gorgiera', (0, 0.944, 0.003), 0.099, 0.088, 0.0150, ra, (0.10, 0, 0)); torus('gorgiera_filo', (0, 0.962, 0.002), 0.088, 0.078, 0.0070, rs, (0.10, 0, 0))
    c_ = on(0, 0.872, 0.0200); place(ell('medaglione', (0, 0, 0), (0.0330, 0.0330, 0.0090), ra, seg=26), c_, (0, 0.08, 1)).__setitem__('conta', 2.5); place(torus('medaglione_giro', (0, 0, 0.003), 0.0325, 0.0325, 0.0050, rs, (math.pi / 2, 0, 0), 28, 8), c_, (0, 0.08, 1)).__setitem__('conta', 3.0); penna('medaglione_piuma', c_ + V(-0.010, -0.020, 0.0100), (0.42, 1, 0.08), 0.050, 0.0230, ac, (0, 0.05, 1), 0.04, 10, 4)
    shell('cintura', [(0.1440, 0.702), (0.1530, 0.682), (0.1440, 0.660)], cu, th=0.010, n=72); [hem('cintura_filo', 0.1500, y, 0.0045, ra) for y in (0.699, 0.663)]; star(0.030, ra, V(0, 0.681, 0.1400), (0, 0, 1), 0.38, 'fibbia_stella')
    for tier, (n, L, y0, r0, m, w) in enumerate(((13, 0.235, 0.668, 0.112, cr, 2.4), (13, 0.190, 0.672, 0.124, te, 2.4), (13, 0.135, 0.676, 0.136, ra, 2.4))):      # la gonna: tre giri di piume lunghe
        for i in range(n):
            q = 2 * math.pi * (i + 0.5 * (tier % 2) + 0.25) / n; e = V(math.cos(q), 0, math.sin(q) * 0.88); P0 = e * r0 + V(0, y0, 0); sweep('gonna_%d' % tier, [P0, P0 + e * L * (0.34, 0.40, 0.50)[tier] + V(0, -L * 0.44, 0), P0 + e * L * (0.52, 0.60, 0.74)[tier] + V(0, -L * 0.96, 0)], lambda t: max(0.0016, 0.0212 * math.sin(math.pi * (0.10 + 0.875 * t ** 1.15)) ** 0.66), m, w, e + V(0, 0.5, 0), n=12, res=6)
    spalline((ra, tm, te), 4, 4, 6, 0.0700, 0.0740, 0.0520, 0.48)
    for s in SS:      # bracciali di cuoio col bordo di rame
        P = [V(s * p.x, p.y, p.z) for p in armpts()]; sweep('polsino_bracciale' + sd(s), [P[20], P[24], P[29]], (0.0555, 0.0530), cu, res=4); [cuff('polsino_filo' + sd(s), P[i], 0.0545, 0.0068, ra, P[min(32, i + 1)] - P[i - 1]) for i in (20, 29)]
    # lo scudo piccolo, sull'avambraccio sinistro: assi di legno, cerchio e borchia di rame, una piuma dipinta
    P = armpts(); c_ = V(P[24].x, P[24].y, P[24].z) + V(0.072, 0.018, 0.010); d_ = V(1, 0.24, 0.10); import random
    z = random.Random(4); le = [hexc(k) for k in ('#a5724a', '#96633e', '#b58257', '#8a5a39')]; o = mesh('scudo', *grid([[(r * math.cos(a), r * math.sin(a), h) for a in (2 * math.pi * j / 48 for j in range(48))] for r, h in ((0.001, 0.016), (0.030, 0.0155), (0.060, 0.013), (0.085, 0.0095), (0.101, 0.006), (0.101, -0.006), (0.060, -0.004), (0.001, -0.002))]), mat('scudo_legno', '#ffffff', 0.55, 0.2, vc=True)); paint(o, lambda x, y, zz: mix(le[int((x + 0.2) / 0.034) % 4], hexc('#5c3a25'), 0.75 * smooth((abs(((x + 0.2) / 0.034) % 1 - 0.5) - 0.40) / 0.08))); place(o, c_, d_); o['conta'] = 4.0
    place(torus('scudo_cerchio', (0, 0, 0.002), 0.1010, 0.1010, 0.0095, ra, (math.pi / 2, 0, 0), 40, 9), c_, d_)['conta'] = 4.5; place(ell('scudo_borchia', (0, 0, 0.015), (0.0190, 0.0190, 0.0120), ra, seg=20), c_, d_); place(penna('scudo_piuma', (-0.034, -0.066, 0.0165), (0.42, 1, 0), 0.150, 0.0560, ac, (0, 0, 1), 0.0, 12, 5), c_, d_); place(sweep('scudo_piuma_asta', [(-0.042, -0.084, 0.0160), (-0.010, -0.010, 0.0240), (0.016, 0.052, 0.0180)], lambda t: 0.0030 * (1 - 0.7 * t), cr, 1.0, None, 8, 4), c_, d_)
    pants(sc, 0.235, (0.0760, 0.0600)); shoes('#6c4a39', '#d9946a', 'boot', 0.245, '#3a251b')
    # diadema: fascia di rame con la goccia, e tre piume per lato che vanno indietro come il ciuffo di una calopsita
    sweep('diadema', [surf(37 - 0.0019 * lo * lo, lo, 0.0050 + 0.0240 * smooth((abs(lo) - 24) / 30)) for lo in range(-84, 85, 12)], 0.0078, ra, 2.0, out)['conta'] = 2.0; ell('diadema_goccia', surf(33.5, 0, 0.0110), (0.0135, 0.0200, 0.0090), M_('goccia', '#58d6c8', 0.06, 1), seg=20)
    for s in SS:
        b = surf(23, s * 74, 0.034)
        for k, (m, L, la, lo) in enumerate(((ra, 0.190, 56, 138), (tm, 0.168, 36, 136), (ac, 0.142, 17, 132))): d = surf(la, s * lo, 0.110) - b; penna('diadema_piuma' + sd(s), b + V(0, -0.010 * k, -0.006 * k), d, L, 0.056, m, (s, 0.25, 0.10), 0.10, 12, 6)
        place(ell('diadema_borchia' + sd(s), (0, 0, 0), (0.0200, 0.0200, 0.0090), ra, seg=18), b + V(s * 0.008, -0.006, 0.004), (s, 0.1, 0.35)); e = surf(-17, s * 92, 0.040); torus('orecchino', e + V(0, -0.016, 0), 0.0190, 0.0190, 0.0046, ra, (math.pi / 2, 0.5 * s, 0), 24, 8)['conta'] = 3.0; penna('orecchino_piuma', e + V(0, -0.032, 0), (s * 0.10, -1, 0), 0.066, 0.0230, tm, (s * 0.5, 0, 1), 0.02, 8, 4)
        for k in range(3): sweep('segno_viso' + sd(s), [surf(-16.0 - 4.6 * k, s * (38.5 + 1.0 * k), 0.0016), surf(-17.4 - 4.6 * k, s * (43.5 + 0.6 * k), 0.0020), surf(-16.8 - 4.6 * k, s * (49.0 - 1.2 * k), 0.0016)], lambda t: 0.0008 + 0.0034 * math.sin(math.pi * (0.10 + 0.82 * t)), ac, 1.5, out, 10, 4)      # tre pennellate verde acqua sulle guance
def monaca():
    """Strega delle erbe: un'erborista dei boschi. Mantella verde col cappuccio abbassato e il fermaglio a foglia, camicetta panna con le maniche a sbuffo, corpetto di cuoio allacciato, grembiule di lino con la tasca piena di lavanda, cestino di erbe; capelli rossi raccolti con margherite, foglie e rametti"""
    global TB
    import random
    ve, v2, v3, v4 = M_('mantella', '#4a8052', 0.62, 0.12), M_('mantella_scura', '#2c573b', 0.62, 0.10), M_('foglia', '#6ea84c', 0.50, 0.2), M_('foglia_chiara', '#a5c96b', 0.50, 0.2); pa, li, l2 = M_('camicetta', '#fff4e0', 0.62, 0.10), M_('lino', '#ecdcb8', 0.70, 0.05), M_('lino_scuro', '#d0b98c', 0.70, 0.05); cu, la, lc, st = M_('corpetto_cuoio', '#87593e', 0.50, 0.25), M_('lavanda', '#8f6fd0', 0.55, 0.15), M_('lavanda_chiara', '#bfa4ee', 0.55, 0.15), M_('gambo', '#5f8a48', 0.55, 0.15); pr, ot, bi, gi = M_('gonna_prugna', '#77567f', 0.62, 0.10), M_('ottone', '#dfae4e', 0.24, 0.5, metal=1.0), M_('petalo', '#fffaf0', 0.5, 0.2), M_('cuore_margherita', '#ffc02e', 0.45, 0.3); z = random.Random(8)
    o = lathe('camicetta', PF, pa, sz=0.84, n=64); TB = bvh(o)
    for s in SS:      # maniche a sbuffo, strette al gomito, poi morbide fino al polso
        P = [V(s * p.x, p.y, p.z) for p in armpts()]; sweep('manica_sbuffo' + sd(s), [V(s * 0.085, 0.905, 0), P[9], P[13], P[17]], lambda t: 0.058 + 0.034 * math.sin(math.pi * min(1, 0.10 + 0.85 * t)) ** 0.8, pa); cuff('manica_nastro' + sd(s), P[17], 0.0640, 0.0110, v3, P[18] - P[16]); sweep('manica_sotto' + sd(s), [P[16], P[21], P[26], P[29]], lambda t: 0.052 + 0.014 * math.sin(math.pi * t), pa); cuff('manica_polso' + sd(s), P[29], 0.0505, 0.0085, l2, P[30] - P[28])
    for i in range(26): q = 2 * math.pi * i / 26; ell('colletto_arricciato', (math.cos(q) * 0.098, 0.948 + 0.006 * (i % 2), 0.004 + math.sin(q) * 0.088), (0.0185, 0.0130, 0.0185), pa, seg=12)
    CO = [(0.1400, 0.838), (0.1425, 0.790), (0.1360, 0.730), (0.1350, 0.690), (0.1440, 0.655)]; shell('corpetto', CO, cu, th=0.010, n=80); c_ = sulprofilo(CO); hem('corpetto_filo', 0.1410, 0.838, 0.0055, ot)
    # grembiule: pettorina con la tasca piena di lavanda, e la falda davanti
    BP = [(0.868, -0.054, 0.054), (0.800, -0.062, 0.062), (0.730, -0.070, 0.070), (0.680, -0.080, 0.080)]; panel('grembiule', BP, li, 0.0200, 0.004, n=18, k=12); sweep('grembiule_bordo', [on(-0.054, 0.866, 0.0235), on(0, 0.870, 0.0260), on(0.054, 0.866, 0.0235)], 0.0062, l2, 1.3, (0, 0, 1), 10, 5)
    for s in SS: sweep('grembiule_laccio' + sd(s), [on(s * 0.048, 0.862, 0.0230), on(s * 0.060, 0.905, 0.0130), V(s * 0.072, 0.962, 0.030), V(s * 0.066, 0.968, -0.030)], 0.0055, l2, 2.6, lambda p: V(p[0] * 0.4, max(0, p[1] - 0.91) * 8, p[2]), 12, 5)
    panel('grembiule_tasca', [(0.784, -0.046, 0.046), (0.745, -0.048, 0.048), (0.706, -0.044, 0.044)], l2, 0.0300, 0.006, n=12, k=10); sweep('grembiule_tasca_bordo', [on(-0.046, 0.784, 0.0330), on(0, 0.782, 0.0420), on(0.046, 0.784, 0.0330)], 0.0060, li, 1.4, (0, 0, 1), 10, 5)
    def lavanda(p0, d, L, g=1.0, nome='lavanda'):      # un rametto: gambo sottile e spighetta di chicchi
        d = V(*d).normalized(); p0 = V(*p0); sweep(nome + '_gambo', [p0, p0 + d * L * 0.5, p0 + d * L], 0.0023 * g, st, 1.0, None, 6, 3); a_ = V(0, 0, 1) if abs(d.z) < 0.9 else V(1, 0, 0); e1 = (a_ - d * a_.dot(d)).normalized(); e2 = d.cross(e1); D_ = []
        for i in range(6):
            t = 0.50 + 0.095 * i; r = 0.0098 * g * (1 - 0.095 * i)
            for j in range(3): f = 2 * math.pi * j / 3 + i * 1.05; D_.append(ell('l', p0 + d * L * t + (e1 * math.cos(f) + e2 * math.sin(f)) * r * 0.62, (r * 0.86, r * 0.86, r * 0.86), seg=8))
        D_.append(ell('l', p0 + d * L * 1.06, (0.0052 * g,) * 3, seg=8)); o = fuse(nome, D_, 0.0028 * g, 1, (la, lc)[z.random() < 0.4]); return o
    for i, x in enumerate((-0.034, -0.021, -0.008, 0.006, 0.020, 0.033)): lavanda(on(x, 0.772, 0.0330), (x * 4.6, 1, 0.24 - 0.10 * (i % 2)), 0.092 + 0.013 * ((i * 2) % 3), 1.05)
    for x, a in ((-0.040, -0.55), (0.041, 0.50)): penna('tasca_foglia', on(x, 0.776, 0.0340), (a, 1, 0.20), 0.066, 0.030, v3, (0, 0, 1), 0.10, 10, 4)
    GP = [(0.140, 0.676), (0.178, 0.560), (0.209, 0.420), (0.225, 0.300)]; o = shell('gonna', GP, pr, th=0.011, wave=0.013, nw=9, sz=0.88, n=126); hem('gonna_orlo', 0.2245, 0.302, 0.0095, lc, 0.88, 0.013, 9)
    import numpy as np
    def stoffa(u, v):      # u gira intorno (davanti 0.25), v sale dall'orlo alla vita
        pr_, p2, li_, l2_, ve_, bi_, gi_, la_ = tinte_('#77567f', '#654670', '#ecdcb8', '#cdb486', '#6ea84c', '#fffaf0', '#ffc02e', '#a68ae0'); K = pr_ + (p2 - pr_) * (0.5 + 0.5 * np.cos(u * 2 * np.pi * 9 + 1.57))[..., None] * 0.55
        x = (u * 18) % 1; k_ = np.floor(u * 18).astype(int); X = (x - 0.5) * 1.30; Y = (v - 0.17) * 6.6; r = np.hypot(X, Y); an = np.arctan2(Y, X); fi = (k_ % 2 == 0); pet = r < 0.235 + 0.075 * np.cos(an * 6); K = sopra_(K, bi_, (fi & pet) * 1.0); K = sopra_(K, gi_, (fi & (r < 0.095)) * 1.0)      # margherite
        for s_ in (-1, 1): a_ = X * 0.80 * s_ + Y * 0.60; b_ = -X * 0.60 * s_ + Y * 0.80; K = sopra_(K, ve_, ((~fi) & (((a_ - 0.20) / 0.20) ** 2 + (b_ / 0.085) ** 2 < 1)) * 1.0)      # foglie a coppie
        K = sopra_(K, la_, (np.abs(v - 0.30) < 0.010) * 1.0); q = np.abs(u - 0.25); L = 0.108 + 0.012 * (1 - v); dentro = (q < L) & (v > 0.115 + 0.20 * np.clip((q - L + 0.022) / 0.022, 0, 1) ** 2 * 0.35); K = sopra_(K, li_ * (0.97 + 0.03 * np.cos(u * 2 * np.pi * 26))[..., None], dentro * 1.0); bordo = (q < L) & ((q > L - 0.0060) | (v < 0.145)) & dentro; K = sopra_(K, l2_, bordo * 1.0); return K
    o.data.materials.clear(); o.data.materials.append(disegno('gonna_stoffa', 768, 192, stoffa, 0.62, 0.10)); uv_giro(o, lambda p: V(p.x, p.y, p.z / 0.88), 0.296, 0.682); o['conta'] = 1.6
    sweep('gonna_cintura', [V(math.cos(a) * 0.149, 0.676, math.sin(a) * 0.149 * 0.86) for a in (2 * math.pi * i / 40 for i in range(41))], 0.0105, l2, 1.5, out, 10, 1, False)
    for s in SS: ell('gonna_fiocco', V(s * 0.026, 0.672, -0.142), (0.030, 0.019, 0.012), l2, (0, 0, s * 0.3), 16)
    # mantella sulle spalle e dietro, cappuccio abbassato, fermaglio con due foglie
    MP = [(0.112, 0.962), (0.182, 0.920), (0.216, 0.850), (0.238, 0.720), (0.258, 0.560), (0.270, 0.460)]; shell('mantello', MP, ve, 172, 368, 0.011, 0.88, 0.012, 9, n=90); m_ = sulprofilo(MP, 0.88, 0.012, 9); sweep('mantello_bordo', [m_(172, y, 0.002)[0] for y in (0.93, 0.86, 0.76, 0.66, 0.56)] + [m_(a, 0.463, 0.002)[0] for a in range(174, 368, 8)] + [m_(368, y, 0.002)[0] for y in (0.56, 0.66, 0.76, 0.86, 0.93)], 0.0070, v2, 1.0, None, 8, 2)
    fuse('cappuccio', [sweep('c', [V(-0.040, 0.915, 0.140), V(-0.112, 0.948, 0.112), V(-0.172, 0.978, 0.018), V(-0.150, 0.992, -0.118), V(0, 1.000, -0.186), V(0.150, 0.992, -0.118), V(0.172, 0.978, 0.018), V(0.112, 0.948, 0.112), V(0.040, 0.915, 0.140)], lambda t: 0.026 + 0.028 * math.sin(math.pi * t), None, 1.0, None, 14, 8), ell('c', (0, 0.930, -0.185), (0.140, 0.085, 0.062)), sweep('c', [(0, 0.930, -0.205), (0, 0.850, -0.235), (0.004, 0.775, -0.240)], (0.085, 0.022), None, 1.3, (0, 0, 1))], 0.0070, 5, ve)
    sweep('cappuccio_bordo', [V(-0.046, 0.932, 0.152), V(-0.112, 0.974, 0.124), V(-0.170, 1.015, 0.024), V(-0.150, 1.042, -0.108), V(0, 1.054, -0.176), V(0.150, 1.042, -0.108), V(0.170, 1.015, 0.024), V(0.112, 0.974, 0.124), V(0.046, 0.932, 0.152)], 0.0085, v2, 1.2, None, 10, 7)
    p = V(0, 0.912, 0.168); [penna('fermaglio_foglia', p + V(s * 0.004, 0, 0), (s, 0.16, 0.05), 0.058, 0.034, v3 if s > 0 else v4, (0, 0, 1), 0.10, 12, 5) for s in SS]; ell('fermaglio', p + V(0, 0, 0.007), (0.0140, 0.0140, 0.0090), ot, seg=18)
    # cestino di vimini al fianco, con le erbe
    b = V(-0.222, 0.545, 0.060); im = M_('vimini', '#b98a54', 0.55, 0.15); i2 = M_('vimini_scuro', '#8c6238', 0.55, 0.15); [torus('cesto_cestino', b + V(0, 0.018 * k - 0.044, 0), 0.046 + 0.0042 * k, 0.038 + 0.0036 * k, 0.0105, (im, i2)[k % 2], n=26, k=8) for k in range(6)]; ell('cesto_fondo', b + V(0, -0.040, 0), (0.050, 0.014, 0.042), i2, seg=18); sweep('cesto_manico', [b + V(0, 0.050, 0.058), b + V(0.004, 0.120, 0.040), b + V(0.010, 0.142, 0), b + V(0.004, 0.120, -0.040), b + V(0, 0.050, -0.058)], 0.0066, i2, 1.0, None, 8, 6)
    for i in range(7): a = 2 * math.pi * i / 7; penna('cesto_foglia', b + V(math.cos(a) * 0.022, 0.030, math.sin(a) * 0.018), (math.cos(a) * 0.9, 1.1, math.sin(a) * 0.8), 0.066, 0.034, (v3, v4, v2)[i % 3], (math.cos(a), -0.3, math.sin(a)), 0.16, 10, 4)
    flower(0.0210, bi, gi, b + V(-0.012, 0.072, 0.026), (-0.3, 0.7, 0.6), 7, 'cesto_fiore'); flower(0.0180, bi, gi, b + V(0.016, 0.070, -0.014), (0.2, 0.8, -0.3), 7, 'cesto_fiore')
    legs(M_('calze', '#fff0d8', 0.62, 0.08)); shoes('#87593e', '#ecdcb8', 'boot', 0.225, '#4a2f20')
    # il nodo dei capelli: margherite, foglie, lavanda e uno spillone di legno
    hb = bvh(bpy.data.objects['capelli']); vers = lambda la, lo: V(math.cos(math.radians(la)) * math.sin(math.radians(lo)), math.sin(math.radians(la)), math.cos(math.radians(la)) * math.cos(math.radians(lo)))
    AX = vers(47, 180); BU = surf(47, 180, 0.030) + AX * 0.088; u_ = V(1, 0, 0); v_ = AX.cross(u_).normalized()
    def nodo(fi, h_, off=0.0): e = (u_ * math.cos(fi) + v_ * math.sin(fi)); d = (e * math.cos(h_) + AX * math.sin(h_)).normalized(); q = hb.ray_cast(G(BU + d * 0.5), G(-d)); p_ = V(q[0].x, q[0].z, -q[0].y) if q[0] else BU + d * 0.16; return p_ + d * off, d
    for i in range(11):      # la ghirlanda intorno al nodo (davanti si vede sopra la testa)
        fi = 2 * math.pi * i / 11 + 0.2; p, d = nodo(fi, -0.34, 0.012); t_ = (-u_ * math.sin(fi) + v_ * math.cos(fi))
        if i % 3 == 0: flower(0.0400, bi, gi, p, d, 8, 'ghirlanda_fiore')
        elif i % 3 == 1: [penna('ghirlanda_foglia', p, t_ * k + d * 0.55, 0.092, 0.042, m, d, 0.14, 10, 4) for k, m in ((1, v3), (-0.8, v4))]
        else: lavanda(p - t_ * 0.02, t_ * 0.75 + d * 0.75, 0.105, 1.25, 'ghirlanda_lavanda'); penna('ghirlanda_foglia', p, -t_ + d * 0.35, 0.076, 0.034, v2, d, 0.12, 10, 4)
    p, d = nodo(0.45, 0.55); q, e = nodo(0.45 + math.pi, -0.05); sweep('spillone', [q + e * 0.060, q.lerp(p, 0.5), p + d * 0.075], (0.0062, 0.0085), M_('legno', '#9a6840', 0.5, 0.3), 1.0, None, 10, 4); ell('spillone_testa', p + d * 0.082, (0.0165, 0.0165, 0.0165), ot, seg=16)
    for lt, ln, r in ((33, 58, 0.0400), (46, 47, 0.0320), (21, 66, 0.0300)):      # il mazzetto sulla tempia sinistra
        p, n = chioma(vers(lt, ln), 0.010); flower(r, bi, gi, p, n, 8, 'fiore_tempia')
    for lt, ln, a, b_, m in ((40, 53, 0.1, 1, v3), (27, 62, 1, 0.1, v4), (15, 69, 0.3, -1, v3), (53, 40, -0.5, 1, v4)): p, n = chioma(vers(lt, ln), 0.006); penna('foglia_tempia', p, V(a, b_, -0.1) + n * 0.45, 0.074, 0.036, m, n, 0.12, 10, 4)
    for lt, ln, a, b_ in ((44, 56, 0.25, 1), (30, 68, 0.8, 0.7)): p, n = chioma(vers(lt, ln), 0.006); lavanda(p, V(a, b_, 0) + n * 0.55, 0.100, 1.2, 'lavanda_tempia')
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
# ============================================================ LUI
def comandante():
    """Comandante delle mongolfiere, Ottocento: cappotto bordeaux a doppio petto coi bottoni d'ottone, mantellina color crema trapuntata, foulard verde mare, cappello a spicchi come un pallone che sale, occhialoni da aeronauta, baffi castani arricciati"""
    global TB
    import numpy as np
    bo, b2, b3 = M_('cappotto', '#8a3446', 0.58, 0.16), M_('cappotto_scuro', '#5b2130', 0.58, 0.16), M_('fodera', '#3b1721', 0.6, 0.1); cr, ca, fo = M_('panna', '#f3e0bd', 0.6, 0.15), M_('camicia', '#fffaf0', 0.5, 0.2), M_('foulard', '#2f8a90', 0.5, 0.25); ot, cu, c2 = M_('ottone', '#e0ad4a', 0.24, 0.5, metal=1.0), M_('cuoio', '#7a4e37', 0.5, 0.3), M_('cuoio_scuro', '#4b2f23', 0.5, 0.3)
    busto('giacca', bo, (0.0710, 0.0600), 0.88)
    for s in SS: c_, d_ = end(s, 0.94); d_ = d_.normalized(); sweep('polsino_paramano' + sd(s), [c_ - d_ * 0.040, c_ - d_ * 0.020, c_ + d_ * 0.003], (0.0690, 0.0735), cr, res=3, cap=False); cuff('polsino_orlo' + sd(s), c_ + d_ * 0.002, 0.0685, 0.0085, cr, d_); place(ell('polsino_fondo' + sd(s), (0, 0, 0), (0.0690, 0.0690, 0.0060), cr, seg=24), c_ + d_ * 0.001, d_); cuff('polsino_filo' + sd(s), c_ - d_ * 0.0470, 0.0700, 0.0125, ot, d_)['conta'] = 2.0; [ell('bottone', c_ - d_ * (0.014 + 0.024 * k) + V(s * 0.052, 0.030, 0.034), (0.0100, 0.0100, 0.0100), ot, seg=14) for k in (0, 1)]
    panel('camicia', [(0.958, -0.058, 0.058), (0.90, -0.050, 0.050), (0.850, -0.026, 0.026), (0.825, -0.002, 0.002)], ca, 0.0035, 0.003)
    fuse('foulard', [ell('f', on(0, 0.926, 0.012), (0.0270, 0.0190, 0.0170)), sweep('f', [on(-0.050, 0.950, 0.004), on(-0.022, 0.936, 0.012), on(0, 0.928, 0.014), on(0.022, 0.936, 0.012), on(0.050, 0.950, 0.004)], 0.0130, None, 1.3, (0, 0, 1))] + [sweep('f', [on(x * 0.30, 0.918, 0.016), on(x * 0.72, 0.886, 0.021), on(x, 0.850 + 9.0 * x * x, 0.017)], (0.0075, 0.0112), None, 1.0, None, 10, 5) for x in (-0.031, -0.0155, 0, 0.0155, 0.031)], 0.0036, 2, fo); ell('foulard_spilla', on(0, 0.926, 0.0300), (0.0120, 0.0120, 0.0090), ot, seg=18)
    PT = [(0.872, -0.040, 0.060), (0.830, -0.060, 0.082), (0.760, -0.064, 0.086), (0.690, -0.060, 0.082)]; panel('petto', PT, bo, 0.0075, 0.0045, n=22, k=12)
    for q in (1, 2): sweep('petto_filo', [on(r[q], r[0], 0.0100) for r in PT], 0.0040, b2, 1.4, (0, 0, 1), 10, 4)
    for s in SS:
        panel('risvolto_giacca' + sd(s), [(0.968, s * 0.050, s * 0.094), (0.930, s * 0.050, s * 0.128), (0.898, s * 0.046, s * 0.106), (0.846, s * 0.026, s * 0.072), (0.806, s * 0.008, s * 0.030)], cr, 0.0135, 0.0045, n=20, k=9)
        for y in (0.796, 0.752, 0.710): place(ell('bottone', (0, 0, 0), (0.0155, 0.0155, 0.0085), ot, seg=20), on(s * 0.050 + 0.010, y, 0.0160), (s * 0.28, 0.05, 1))
    # mantellina trapuntata: rombi gonfi con la cucitura color miele
    MA = [(0.098, 0.984), (0.158, 0.986), (0.214, 0.954), (0.264, 0.890), (0.292, 0.806)]; o = shell('mantellina', MA, cr, 120, 420, 0.0130, 0.70, 0.004, 9, n=100)
    def rombi(u, v): a, b, c = tinte_('#fdf0d2', '#e6cd9d', '#c39a58'); p, q = (u * 30 + v * 3.5) % 1, (u * 30 - v * 3.5) % 1; e = np.minimum(np.minimum(p, 1 - p), np.minimum(q, 1 - q)); K = b + (a - b) * np.clip((e - 0.05) / 0.26, 0, 1)[..., None]; return sopra_(K, c, (e < 0.055) * 1.0)
    o.data.materials.clear(); o.data.materials.append(disegno('trapunta_crema', 768, 144, rombi, 0.6, 0.12)); setuv(o, lambda x, y, z: (min(0.999, max(0.001, ((math.degrees(math.atan2(z / 0.70, x)) - 120) % 360) / 300)), min(0.999, max(0.001, (y - 0.800) / 0.200)))); f = sulprofilo(MA, 0.70, 0.004, 9)
    sweep('mantellina_bordo', [f(120, y, 0.002)[0] for y in (0.975, 0.940, 0.890, 0.840)] + [f(a, 0.807, 0.002)[0] for a in range(122, 420, 8)] + [f(420, y, 0.002)[0] for y in (0.840, 0.890, 0.940, 0.975)], 0.0078, bo, 1.0, None, 10, 2)['conta'] = 1.6
    for s in SS: ell('fermaglio', f(90 - s * 32, 0.925, 0.010)[0], (0.0165, 0.0165, 0.0100), ot, seg=18)
    sweep('fermaglio_catena', [f(58, 0.925, 0.012)[0], on(0.042, 0.862, 0.040), on(0, 0.842, 0.044), on(-0.042, 0.862, 0.040), f(122, 0.925, 0.012)[0]], 0.0046, ot, 1.0, None, 8, 6)
    shell('cintura', [(0.1705, 0.702), (0.1765, 0.682), (0.1705, 0.660)], cu, th=0.010, n=80); z_ = 0.1765 * 0.84 + 0.009; sweep('fibbia', [(-0.026, 0.702, z_), (0.026, 0.702, z_), (0.026, 0.662, z_), (-0.026, 0.662, z_), (-0.026, 0.702, z_)], 0.0055, ot, 1.0, None, 10, 4, False)
    FA = [(0.166, 0.690), (0.188, 0.580), (0.220, 0.470), (0.244, 0.368)]; shell('gonna_cappotto', FA, bo, 100, 440, 0.0095, 0.86, 0.010, 7, n=100); shell('gonna_fodera', [(r - 0.0105, y + 0.006) for r, y in FA], b3, 102, 438, 0.004, 0.86, 0.010, 7, n=80); g = sulprofilo(FA, 0.86, 0.010, 7); sweep('gonna_filo', [g(100, y, 0.001)[0] for y in (0.66, 0.56, 0.46)] + [g(a, 0.371, 0.001)[0] for a in range(102, 440, 8)] + [g(440, y, 0.001)[0] for y in (0.46, 0.56, 0.66)], 0.0058, cr, 1.0, None, 8, 2)
    pants(M_('pantaloni', '#e6d4ae', 0.62, 0.1), 0.232, (0.081, 0.058), None, -0.006); shoes('#5d3a29', '#8a3446', 'boot', 0.245, '#2e1c14')
    # cappello: dodici spicchi gonfi come la tela di un pallone aerostatico, fascia di cuoio, valvola d'ottone in cima
    w_, i_, v_ = testiera(0.150, -0.030, 0.0, -0.15, 0.05); N = 16; PR_ = catmull([(0.266, 0.014, 0), (0.281, 0.060, 0), (0.298, 0.125, 0), (0.300, 0.190, 0), (0.276, 0.255, 0), (0.216, 0.312, 0), (0.128, 0.350, 0), (0.046, 0.362, 0)], 4); sp = (M_('spicchio_bordeaux', '#8f3044', 0.45, 0.25), M_('spicchio_crema', '#f6e4c0', 0.45, 0.25), M_('spicchio_mare', '#2f8288', 0.45, 0.25), M_('spicchio_crema', '#f6e4c0', 0.45, 0.25))
    for g_ in range(N):
        o = mesh('cappello_spicchio', *grid([[w_(((c_.x * (1 + 0.034 * math.sin(math.pi * j / 8) ** 0.7)) * math.cos(a), c_.y + 0.010 * math.sin(math.pi * j / 8) ** 0.7 * smooth((c_.y - 0.10) / 0.1), (c_.x * (1 + 0.034 * math.sin(math.pi * j / 8) ** 0.7)) * math.sin(a) * 0.985)) for j in range(9) for a in (2 * math.pi * (g_ + j / 8) / N,)] for c_ in PR_], False), sp[g_ % 4]); o['conta'] = 2.6; o['liscio'] = 1
    tornito('cappello_valvola', [(0.050, 0.352), (0.060, 0.362), (0.054, 0.374), (0.030, 0.379), (0.001, 0.380)], w_, cu, 26)
    tornito('cappello_fascia', [(0.262, -0.026), (0.286, -0.026), (0.294, -0.004), (0.293, 0.026), (0.280, 0.044), (0.264, 0.040)], w_, cu, 64)['conta'] = 2.0; sweep('cappello_cinghia', [w_((math.cos(a) * 0.2975, 0.010, math.sin(a) * 0.2975 * 0.985)) for a in (2 * math.pi * j / 48 for j in range(49))], 0.0070, c2, 2.5, lambda p: V(*p) - w_((0, 0.010, 0)), 10, 1, False)
    ve = M_('lente_verde', '#2c8f95', 0.04, 1.0)
    for s in SS:
        a = math.radians(90 - s * 19.5); p = w_((0.306 * math.cos(a), 0.034, 0.306 * math.sin(a) * 0.985)); d = v_((math.cos(a) * 0.9, 0.10, math.sin(a))); place(torus('occhialoni_cuoio', (0, 0, 0), 0.0520, 0.0490, 0.0165, c2, (math.pi / 2, 0, 0), 30, 9), p, d)['conta'] = 3.0; place(torus('occhialoni', (0, 0, 0.0155), 0.0480, 0.0450, 0.0105, ot, (math.pi / 2, 0, 0), 34, 9), p, d)['conta'] = 6.0; place(ell('occhialoni_vetro', (0, 0, 0.0130), (0.0440, 0.0410, 0.0110), ve, seg=26), p, d)['conta'] = 2.5; place(sweep('occhialoni_luce', [(-0.026, 0.010, 0.0235), (-0.016, 0.024, 0.0230), (0.002, 0.030, 0.0225)], 0.0038, glint, 1.0, None, 8, 3), p, d)
    sweep('occhialoni_ponte', [w_((0.046, 0.036, 0.318)), w_((0, 0.042, 0.324)), w_((-0.046, 0.036, 0.318))], 0.0070, ot, 1.0, None, 10, 4)
    # baffi: due virgole folte che si arricciano in punta
    B_ = []
    for s in SS: B_.append(sweep('l', [surf(-24.2, s * 0.2, 0.0060), surf(-25.8, s * 6.0, 0.0180), surf(-28.2, s * 13.5, 0.0200), surf(-29.2, s * 21.5, 0.0190), surf(-25.6, s * 29.6, 0.0225), surf(-19.6, s * 33.6, 0.0270), surf(-14.6, s * 31.6, 0.0310), surf(-14.0, s * 27.2, 0.0330)], lambda t: 0.0188 * (0.52 + 0.56 * math.sin(math.pi * min(1, 0.10 + 1.25 * t)) ** 0.9) * max(0.27, 1 - 0.80 * smooth((t - 0.36) / 0.62)), None, 1.22, out, 14, 7))
    for s in SS: [B_.append(sweep('l', [surf(-23.6 - 0.8 * k, s * 0.8, 0.0120), surf(-25.2 - 1.3 * k, s * 8, 0.0265 - 0.003 * k), surf(-27.0 - 1.5 * k, s * 17, 0.0270 - 0.003 * k), surf(-27.0 - 0.6 * k, s * 25, 0.0250)], lambda t: 0.0062 * math.sin(math.pi * (0.12 + 0.80 * t)), None, 1.2, out, 10, 5)) for k in range(3)]
    b = fuse('barba_baffi', B_, 0.0038, 2, mat('barba', '#ffffff', 0.50, 0.18, vc=True)); tinta_solchi(b, None, 0.0030)
def impiegato():
    """Capitan Brina, esploratore dei ghiacci: giaccone azzurro ghiaccio col cappuccio di pelo e gli alamari di legno, maglione nordico, bussola al collo, berretto di lana blu a coste, muffole color senape, barba bianca con un velo di brina"""
    global TB
    import numpy as np, random
    gh, g2, bl, cr = M_('giacca_ghiaccio', '#9cc9dc', 0.58, 0.16), M_('giacca_ghiaccio_scuro', '#5b8fae', 0.58, 0.16), M_('blu_notte', '#2c3f6b', 0.68, 0.08), M_('pelo', '#f8f2e6', 0.78, 0.03); le, ot, co, cu = M_('legno', '#8e5d3b', 0.45, 0.4), M_('ottone', '#dfae4e', 0.24, 0.5, metal=1.0), M_('corda', '#efe1c2', 0.7, 0.05), M_('cuoio', '#744a33', 0.5, 0.3); gl = mat('brina', '#e6f9ff', 0.12, 0.9, emit=0.22)
    busto('giacca', gh, (0.0780, 0.0690), 0.90); z = random.Random(6)
    for s in SS:      # cuciture del piumino sulle maniche, e il polso di pelo
        P = [V(s * p.x, p.y, p.z) for p in armpts()]; [cuff('manica_cucitura' + sd(s), P[i], 0.0792 - 0.0010 * (i - 12), 0.0034, g2, P[i + 1] - P[i - 1]) for i in (14, 19, 24)]
        c_, d_ = end(s, 0.90); d_ = d_.normalized(); a_ = V(0, 0, 1); e1 = (a_ - d_ * a_.dot(d_)).normalized(); e2 = d_.cross(e1); pelliccia('polsino_pelo' + sd(s), [c_ + d_ * 0.004 + (e1 * math.cos(a) + e2 * math.sin(a)) * 0.0560 for a in (2 * math.pi * j / 10 for j in range(11))], 0.0215, cr, 0.0160, 10, 1.30, 5 + s, True, 0.0050)
    # maglione nordico nell'apertura del giaccone
    def nordico(u, v):
        n_, c, se, az = tinte_('#2a3c68', '#fbf3e2', '#e2a63c', '#7fb4d2'); K = np.broadcast_to(n_, (*u.shape, 3)).copy(); x = (u * 7) % 1; t = np.abs(x - 0.5) * 2
        K = sopra_(K, c, (np.abs(v - 0.80 - 0.05 * (t - 0.5)) < 0.018) * 1.0); K = sopra_(K, c, (np.abs(v - 0.30 - 0.05 * (0.5 - t)) < 0.018) * 1.0); d = np.abs(x - 0.5) * 0.9 + np.abs(v - 0.55) * 4.2; K = sopra_(K, c, (d < 0.42) * 1.0); K = sopra_(K, se, (d < 0.24) * 1.0); d2 = ((((u * 7 + 0.5) % 1) - 0.5) * 0.9) ** 2 + ((v - 0.55) * 3.4) ** 2; K = sopra_(K, az, (d2 < 0.010) * 1.0)
        m = ((v * 46) % 1 - 0.5) + 0.9 * np.abs((u * 46) % 1 - 0.5); return K * (0.93 + 0.10 * np.clip(np.cos(m * 2 * np.pi), -1, 1))[..., None]      # la maglia rasata: tante piccole V
    o = panel('maglione', [(0.958, -0.064, 0.064), (0.900, -0.062, 0.062), (0.840, -0.052, 0.052), (0.795, -0.036, 0.036), (0.770, -0.016, 0.016)], bl, 0.0045, 0.004, n=22, k=14); o.data.materials.clear(); o.data.materials.append(disegno('maglia_nordica', 384, 384, nordico, 0.7, 0.05)); setuv(o, lambda x, y, zz: (min(0.999, max(0.001, (x + 0.066) / 0.132)), min(0.999, max(0.001, (y - 0.765) / 0.195))))
    torus('collo_maglione', (0, 0.962, 0.010), 0.090, 0.082, 0.0250, bl, (0.10, 0, 0))
    for s in SS: sweep('bordo_apertura' + sd(s), [on(s * 0.070, 0.935, 0.0100), on(s * 0.067, 0.885, 0.0100), on(s * 0.052, 0.830, 0.0110), on(s * 0.024, 0.780, 0.0120), on(0.001, 0.748, 0.0120)], 0.0100, g2, 1.3, (0, 0, 1), 10, 5)
    sweep('bordo_apertura', [on(0, y, 0.0100) for y in (0.752, 0.700, 0.650, 0.600)], 0.0100, g2, 1.9, (0, 0, 1), 10, 4)
    for y in (0.728, 0.626): sweep('alamaro_corda', [on(-0.066, y, 0.0100), on(-0.040, y + 0.010, 0.0160), on(0, y + 0.002, 0.0230), on(0.040, y + 0.010, 0.0160), on(0.066, y, 0.0100), on(0.040, y - 0.010, 0.0160), on(0, y - 0.004, 0.0230), on(-0.040, y - 0.010, 0.0160), on(-0.066, y, 0.0100)], 0.0048, co, 1.0, None, 8, 3); p = on(0, y, 0.0310); sweep('alamaro', [p + V(-0.030, 0.003, -0.004), p + V(-0.012, 0, 0), p + V(0.012, 0, 0), p + V(0.030, 0.003, -0.004)], lambda t: 0.0060 + 0.0050 * math.sin(math.pi * t) ** 0.6, le, 1.0, None, 12, 4); [ell('alamaro_attacco', on(x, y, 0.0110), (0.0150, 0.0130, 0.0055), cu, seg=14) for x in (-0.070, 0.070)]
    belt(0.682, 0.1690, cu, None, 0.0165); z_ = 0.1690 * 0.84 + 0.020; sweep('fibbia', [(-0.025, 0.702, z_), (0.025, 0.702, z_), (0.025, 0.662, z_), (-0.025, 0.662, z_), (-0.025, 0.702, z_)], 0.0055, ot, 1.0, None, 10, 4, False)
    FA = [(0.170, 0.690), (0.190, 0.590), (0.206, 0.500)]; shell('gonna_giacca', FA, gh, th=0.012, sz=0.86, n=80); pelliccia('gonna_pelo', [(math.cos(a) * 0.206, 0.500, math.sin(a) * 0.206 * 0.86) for a in (2 * math.pi * j / 20 for j in range(21))], 0.0250, cr, 0.0185, 10, 1.30, 9, True, 0.0056)
    # cappuccio di pelo, aperto dietro la testa
    K_ = [V(-0.082, 0.915, 0.128), V(-0.148, 0.968, 0.088), V(-0.212, 1.022, -0.020), V(-0.190, 1.062, -0.165), V(0, 1.085, -0.262), V(0.190, 1.062, -0.165), V(0.212, 1.022, -0.020), V(0.148, 0.968, 0.088), V(0.082, 0.915, 0.128)]; pelliccia('cappuccio_pelo', K_, 0.0430, cr, 0.021, 12, 1.25, 21, False, 0.0062)
    shell('cappuccio', [(0.105, 0.955), (0.185, 0.975), (0.222, 1.010), (0.232, 1.050)], gh, 178, 362, 0.012, 1.08, n=60); fuse('cappuccio_sacco', [ell('c', (0, 0.945, -0.190), (0.155, 0.105, 0.070)), ell('c', (0, 0.870, -0.200), (0.090, 0.075, 0.050))], 0.0080, 6, gh)
    # bussola appesa al collo
    sweep('bussola_cordino', [V(-0.088, 0.965, 0.078), on(-0.052, 0.900, 0.0200), on(-0.014, 0.858, 0.0230), on(0.014, 0.858, 0.0230), on(0.052, 0.900, 0.0200), V(0.088, 0.965, 0.078)], 0.0042, cu, 1.0, None, 8, 5); c_ = on(0, 0.826, 0.0280); d_ = (0, 0.16, 1)
    place(ell('bussola', (0, 0, 0), (0.0330, 0.0330, 0.0110), ot, seg=28), c_, d_); place(torus('bussola_giro', (0, 0, 0.0070), 0.0300, 0.0300, 0.0052, ot, (math.pi / 2, 0, 0), 30, 8), c_, d_)['conta'] = 2.0; place(ell('bussola_quadrante', (0, 0, 0.0085), (0.0270, 0.0270, 0.0040), M_('quadrante', '#fffaf0', 0.2, 0.9), seg=24), c_, d_); torus('bussola_anello', c_ + V(0, 0.040, -0.002), 0.0085, 0.0085, 0.0032, ot, (math.pi / 2, 0, 0), 16, 6)
    for a, m in ((0.55, '#e2483a'), (0.55 + math.pi, '#33507f')): place(sweep('bussola_ago', [(0, 0, 0.0135), (math.cos(a) * 0.020, math.sin(a) * 0.020, 0.0130)], lambda t: 0.0044 * (1 - t) + 0.0004, M_('ago_' + m[1:3], m, 0.3, 0.6), 1.0, None, 8, 3), c_, d_)
    pants(bl, 0.232, (0.0850, 0.0580), None, -0.006); shoes('#744a33', '#f8f2e6', 'boot', 0.245, '#3d281c')
    # berretto di lana a coste, col risvolto alto e una fascia nordica
    w_, i_, v_ = testiera(0.136, -0.028, 0.0, -0.17, -0.05); P_ = [(0.266, 0.030), (0.290, 0.060), (0.300, 0.112), (0.288, 0.170), (0.250, 0.222), (0.185, 0.262), (0.100, 0.286), (0.040, 0.292), (0.001, 0.292)]
    def lana(u, v):
        n_, l_, c, se, sc = tinte_('#2f4478', '#4b69a8', '#fbf3e2', '#e2a63c', '#1f2f56'); x = np.cos(u * 2 * np.pi * 46); K = n_ + (l_ - n_) * np.clip(0.5 + 0.6 * x, 0, 1)[..., None]; K = sopra_(K, sc, np.clip(-x - 0.35, 0, 1) * 1.2)
        q = (v > 0.20) & (v < 0.47); K[q] = n_; t = np.abs(((u * 23) % 1) - 0.5) * 2; K = sopra_(K, c, ((np.abs(v - 0.225) < 0.014) | (np.abs(v - 0.445) < 0.014)) * 1.0); d = t * 1.0 + np.abs(v - 0.335) * 11; K = sopra_(K, c, (d < 0.95) * 1.0); K = sopra_(K, se, (d < 0.50) * 1.0); K = sopra_(K, c, (((1 - t) ** 2 * 0.16 + ((v - 0.335) * 3.2) ** 2) < 0.006) * 1.0); return K
    o = tornito('berretto', P_, w_, bl, 110); o.data.materials.clear(); o.data.materials.append(disegno('lana_berretto', 1024, 192, lana, 0.72, 0.04)); uv_giro(o, i_, 0.028, 0.296); o['conta'] = 1.6
    def coste(u, v): a, b, c = tinte_('#5f83c2', '#3c5796', '#2a3f74'); x = np.cos(u * 2 * np.pi * 46); return sopra_(b + (a - b) * np.clip(x, 0, 1)[..., None], c, np.clip(-x, 0, 1))
    o = tornito('berretto_risvolto', [(0.262, -0.034), (0.288, -0.040), (0.308, -0.022), (0.313, 0.010), (0.309, 0.042), (0.296, 0.060), (0.276, 0.056), (0.266, 0.030)], w_, bl, 110); o.data.materials.clear(); o.data.materials.append(disegno('lana_risvolto', 1024, 64, coste, 0.72, 0.04)); uv_giro(o, i_, -0.042, 0.062); o['conta'] = 1.5
    # barba piena, baffi e sopracciglia con la brina
    su = hl([(0, -41.5), (8, -41.0), (15, -38.5), (20, -33.0), (28, -29.0), (42, -24.0), (58, -16.0), (72, -5.0), (84, 6.0), (92, 8)]); B_ = []; rows = []
    fondo = lambda lo: V(0.172 * math.sin(math.radians(lo * 1.08)), 0.942 + 0.150 * (abs(lo) / 84) ** 1.7, 0.020 + 0.196 * math.cos(math.radians(lo * 0.92)))
    for i in range(13): v = i / 12; rows.append([(lambda a_, b_: a_.lerp(b_, v) + out(a_.lerp(b_, v)).normalized() * 0.030 * math.sin(math.pi * v))(surf(su(lo), lo, -0.004), fondo(lo) + V(0, 0.030, -0.020)) for lo in range(-84, 85, 6)])
    for i in range(1, 7): rows.append([(lambda a_: a_.lerp(C + V(0, -0.20, 0), 0.16 * i))(fondo(lo) + V(0, 0.030, -0.020)) for lo in range(-84, 85, 6)])
    B_.append(mesh('b', *grid(rows + [[surf(su(lo), lo, -0.030) for lo in range(-84, 85, 6)], rows[0]], False)))
    for k in range(33):      # ciocche fini che nascono basse sulla guancia, scendono e si chiudono in punta
        lo = -82 + 5.125 * k; w = (4, -3, 2, -4)[k % 4]; f_ = fondo(lo + 1.2 * w) + V(0, (-0.040, -0.004, -0.026, 0.010, -0.016)[k % 5], 0.010 * (k % 2) - 0.004); a_ = surf(su(lo) + 1.0, lo, -0.002); a2 = surf(su(lo) - 5, lo + 0.4 * w, 0.013); m_ = surf(su(lo) - 13, lo + w, 0.031 + 0.006 * (k % 2)); B_.append(sweep('b', [a_, a2, m_, m_.lerp(f_, 0.55) + out(f_).normalized() * (0.020 + 0.006 * (k % 2)), f_], lambda t: 0.0180 * (0.30 + 0.75 * math.sin(math.pi * min(1, 0.06 + 0.9 * t)) ** 0.8) * max(0.10, (1 - smooth((t - 0.64) / 0.36)) ** 0.8), None, 1.30, out, 12, 6))
    for k in range(15):
        lo = -56 + 8 * k; w = (5, -4, 3)[k % 3]; a_ = surf(su(lo) - 9, lo - 0.5 * w, 0.030); f2 = fondo(lo) + V(0, 0.046 + 0.012 * (k % 3), 0.012); B_.append(sweep('b', [a_, a_.lerp(f2, 0.5) + out(f2).normalized() * 0.030 + V(0.004 * w, 0, 0), f2 + out(f2).normalized() * 0.012], lambda t: 0.0160 * (0.45 + 0.6 * math.sin(math.pi * min(1, 0.08 + t))) * max(0.10, (1 - smooth((t - 0.55) / 0.45)) ** 0.8), None, 1.30, out, 12, 6))
    gel = lambda P: (np.clip((1.000 - P[:, 2]) / 0.070, 0, 1) * 0.55, hexc('#bfe4f4')); bm_ = mat('barba', '#ffffff', 0.55, 0.08, vc=True); b = fuse('barba', B_, 0.0050, 2, bm_); tinta_solchi(b, None, 0.0045, gel)
    M2 = []
    for s in SS: [M2.append(sweep('l', [surf(-23.8 + 0.2 * k, s * 0.4, 0.008 + 0.004 * k), surf(-25.4 - 1.5 * k, s * 7.0, 0.0230 - 0.002 * k), surf(-28.5 - 2.2 * k, s * 14.5, 0.0260 - 0.002 * k), surf(-34.0 - 2.0 * k, s * 20.5, 0.0300), surf(-41.0 - 2.5 * k, s * (23.0 - 2 * k), 0.0380)], lambda t: (0.0165 - 0.0035 * k) * (0.60 + 0.50 * math.sin(math.pi * min(1, 0.10 + t))) * max(0.10, (1 - smooth((t - 0.62) / 0.38)) ** 0.8), None, 1.30, out, 12, 6)) for k in range(3)]
    b2 = fuse('barba_baffi', M2, 0.0040, 2, bm_); tinta_solchi(b2, None, 0.0035)
    bb = bvh(b)
    for k in range(13):      # cristalli di ghiaccio, piccoli, sulla barba e sul berretto
        if k < 8: lo = -56 + 16 * k + z.uniform(-4, 4); d = (fondo(lo) + V(0, z.uniform(0.01, 0.09), 0.02) - (C + V(0, -0.12, 0))).normalized(); h_ = bb.ray_cast(G(C + V(0, -0.12, 0) + d * 0.6), G(-d)); p, n = (V(h_[0].x, h_[0].z, -h_[0].y), d) if h_[0] else (None, d)
        else: a = z.uniform(0.3, 2.84); p, n = w_((0.311 * math.cos(a), z.uniform(-0.01, 0.04), 0.311 * math.sin(a) * 0.985)), v_((math.cos(a), 0.2, math.sin(a)))
        if p: r = z.uniform(0.0075, 0.0115); place(mesh('brina', [(r * 0.5 * math.cos(q), r * 0.5 * math.sin(q), 0) for q in (math.pi / 3 * i for i in range(6))] + [(0, 0, r * 1.3), (0, 0, -r * 0.5)], [(i, (i + 1) % 6, 6) for i in range(6)] + [((i + 1) % 6, i, 7) for i in range(6)], gl), p, n).data.shade_flat()
def stregone():
    """Astronomo delle comete: cappotto lungo blu notte che verso l'orlo diventa cielo, mantellina color perla a punte di stella con una cometa d'oro sulla schiena, colletto alto, foulard viola, una spilla a forma di pianeta con l'anello, astrolabio alla cintura, cannocchiale d'ottone e smalto blu sulle spalle, una stellina fra i capelli"""
    global TB
    import numpy as np, random
    no, n2, vi = M_('cappotto_notte', '#2a3366', 0.56, 0.16), M_('cappotto_scuro', '#171c3d', 0.56, 0.12), M_('seta_viola', '#7b64c0', 0.36, 0.35); pe, ca = M_('perla', '#e7e1f4', 0.52, 0.20), M_('camicia', '#fffaf2', 0.5, 0.2); orr, og = M_('oro_cometa', '#e6b04c', 0.24, 0.5, metal=1.0), M_('smalto_blu', '#3450a8', 0.20, 0.8); z = random.Random(5)
    busto('giacca', no, (0.0710, 0.0600), 0.94)
    for s in SS:      # polsi larghi color perla col filo d'oro, e la camicia che spunta
        c_, d_ = end(s, 0.94); d_ = d_.normalized(); sweep('polsino_paramano' + sd(s), [c_ - d_ * 0.052, c_ - d_ * 0.026, c_ + d_ * 0.000], (0.0655, 0.0735), pe, res=3, cap=False); cuff('polsino_orlo' + sd(s), c_ - d_ * 0.001, 0.0690, 0.0078, orr, d_)['conta'] = 1.6; cuff('polsino_filo' + sd(s), c_ - d_ * 0.0540, 0.0655, 0.0062, orr, d_)['conta'] = 1.6; place(ell('polsino_fondo' + sd(s), (0, 0, 0), (0.0690, 0.0690, 0.0060), ca, seg=24), c_ + d_ * 0.000, d_); sweep('polsino_camicia' + sd(s), [c_ - d_ * 0.004, c_ + d_ * 0.010, c_ + d_ * 0.022], (0.0520, 0.0500), ca, res=2, cap=False)
    # davanti: camicia, foulard di seta viola, chiusura di lato con quattro stelle d'oro
    panel('camicia', [(0.958, -0.058, 0.058), (0.90, -0.048, 0.048), (0.850, -0.026, 0.026), (0.825, -0.002, 0.002)], ca, 0.0035, 0.003)
    fuse('foulard', [ell('f', on(0, 0.918, 0.012), (0.0290, 0.0200, 0.0180))] + [sweep('f', [on(x * 0.26, 0.908, 0.015), on(x * 0.75, 0.872, 0.023), on(x, 0.826 + 7.0 * x * x, 0.018)], (0.0078, 0.0128), None, 1.0, None, 10, 5) for x in (-0.036, -0.018, 0, 0.018, 0.036)], 0.0036, 2, vi)
    PT = [(0.880, -0.034, 0.066), (0.820, -0.040, 0.088), (0.740, -0.030, 0.088), (0.690, -0.022, 0.082)]; panel('petto', PT, no, 0.0070, 0.0040, n=22, k=12); sweep('petto_filo', [on(r[2], r[0], 0.0100) for r in PT], 0.0048, orr, 1.3, (0, 0, 1), 10, 5)['conta'] = 1.5
    for y, x in ((0.852, 0.052), (0.800, 0.066), (0.748, 0.066), (0.700, 0.062)): stellina('bottone_stella', 0.0185, 0.40, orr, on(x, y, 0.0125), (x * 2.2, 0.05, 1), 0.42, 4)['conta'] = 1.5
    for s in SS: panel('risvolto_giacca' + sd(s), [(0.966, s * 0.050, s * 0.090), (0.930, s * 0.049, s * 0.118), (0.895, s * 0.044, s * 0.096), (0.845, s * 0.026, s * 0.064), (0.806, s * 0.008, s * 0.028)], vi, 0.0120, 0.0045, n=20, k=9)
    # colletto alto: fuori perla, dentro seta viola, bordo d'oro
    CO = lungo_profilo([(0.184, 1.040), (0.156, 1.004), (0.122, 0.972), (0.098, 0.948)])
    def bav(u, v): r, y = CO(v); a = lerp(132, 408, u); e = max(0.0, 1 - min(u, 1 - u) / 0.16); return (r + 0.012 * e * e * (1 - v)) * math.cos(math.radians(a)), y + 0.020 * e * e * (1 - v), (r + 0.012 * e * e * (1 - v)) * math.sin(math.radians(a)) * 0.88
    stoffa('bavero', bav, pe, 80, 12, 0.0085); stoffa('bavero_seta', bav, vi, 80, 12, 0.0040, 0.0105); sweep('bavero_filo', [V(*bav(0, v)) for v in (0.9, 0.6, 0.3)] + [V(*bav(k / 40, 0)) for k in range(41)] + [V(*bav(1, v)) for v in (0.3, 0.6, 0.9)], 0.0058, orr, 1.0, None, 8, 2)['conta'] = 1.5
    # mantellina: perla che sfuma nel lilla, l'orlo a punte di stella, la cometa ricamata dietro
    MA = lungo_profilo([(0.116, 0.980), (0.164, 0.980), (0.226, 0.952), (0.276, 0.886), (0.304, 0.792), (0.314, 0.668)]); NP = 9; LM = 0.372
    def orlo_(u, v=None): d = abs(2 * ((u * NP) % 1) - 1); return (0.820 + 0.180 * (1 - d) ** 1.20) * lerp(0.70, 1.0, smooth(min(u, 1 - u) / 0.22))
    def piatto_(u, v): b_ = 0.740 * lerp(0.70, 1.0, smooth(min(u, 1 - u) / 0.22)); return v / 0.72 * b_ if v < 0.72 else lerp(b_, orlo_(u), (v - 0.72) / 0.28)      # in alto righe diritte, le punte solo in fondo: cosi' il ricamo non si storce
    def man(u, v):
        t = piatto_(u, v); r, y = MA(t); a0 = lerp(101, 134, t ** 0.8); a = lerp(a0, 540 - a0, u); r += 0.010 * smooth(t * 1.3) * math.cos(2 * math.pi * NP * u + math.pi); a = math.radians(a); return r * math.cos(a), y, r * math.sin(a) * lerp(0.86, 0.72, smooth(t * 2))
    def cielo_perla(u, v):
        a, b, g1, g2 = tinte_('#f1edfa', '#c6bbea', '#d4953a', '#f7df9f'); K = b + (a - b) * np.clip((v - 0.10) * 1.7, 0, 1)[..., None]; X, Y = (u - 0.5) * 1.18, v * LM; oro = np.zeros_like(u); luc = np.zeros_like(u); S_ = lambda q, w=0.0012: np.clip(q / w + 0.5, 0, 1); ss = lambda t: (lambda t: t * t * (3 - 2 * t))(np.clip(t, 0, 1))
        hem_ = (1 - (0.820 + 0.180 * (1 - np.abs(2 * ((u * NP) % 1) - 1)) ** 1.20) * (0.70 + 0.30 * ss(np.minimum(u, 1 - u) / 0.22))) * LM; D = (Y - hem_) * 0.80; oro = np.maximum(oro, S_(0.0105 - D)); oro = np.maximum(oro, S_(0.0017 - np.abs(D - 0.0205))); xs, ys = -0.040, 0.168; x, y = X - xs, Y - ys
        for dy, L, w in ((0.0, 0.390, 0.0165), (0.62, 0.290, 0.0110), (-0.62, 0.310, 0.0110)): c_ = -0.10 * x + 0.62 * x * x + dy * (0.046 * ss(x / 0.17) + 0.12 * x); q = S_(w * np.clip(1 - x / L, 0, 1) ** 0.8 - np.abs(y - c_)) * (x > 0.0) * (x < L); oro = np.maximum(oro, q); luc = np.maximum(luc, q * np.clip(1 - np.abs(y - c_) / 0.006, 0, 1))
        st = raggi_(x, y, 0.1060, 4, 4, 0.150, 0.60); oro = np.maximum(oro, st); luc = np.maximum(luc, raggi_(x, y, 0.0760, 4, 4, 0.075, 0.60)); z_ = random.Random(9); P_ = []
        while len(P_) < 22:
            q = (z_.uniform(-0.56, 0.56), z_.uniform(0.120, 0.300)); dx = q[0] - xs
            if all(math.hypot(q[0] - p[0], q[1] - p[1]) > 0.066 for p in P_) and math.hypot(dx, q[1] - ys) > 0.128 and not (0 < dx < 0.40 and abs(q[1] - ys + 0.10 * dx - 0.62 * dx * dx) < 0.070): P_.append(q)
        for k, (px, py) in enumerate(P_): oro = np.maximum(oro, raggi_(X - px, Y - py, (0.0165, 0.0115, 0.0090)[k % 3], 4, 0, 0.20))
        return sopra_(sopra_(K, g1, oro), g2, luc * 0.85)
    stoffa('mantellina', man, disegno('cielo_perla', 1280, 404, cielo_perla, 0.50, 0.22), 144, 26, 0.0110, 0.0, lambda u, v: (u, 1 - piatto_(u, v)))['conta'] = 2.8; stoffa('mantellina_seta', man, vi, 96, 16, 0.0040, 0.0130)
    for k in range(NP):      # una goccia d'oro in cima a ogni punta
        p = V(*man((k + 0.5) / NP, 1.0)); ell('mantellina_goccia', p + V(0, -0.008, 0), (0.0095, 0.0125, 0.0095), orr, seg=14)
    # la spilla: un pianeta di pietra di luna col suo anello, e due catenelle
    B_ = on(0, 0.936, 0.046); pl = mat('pietra_luna', '#cfe0ff', 0.10, 1.0, emit=0.22); ell('spilla', B_, (0.0230, 0.0230, 0.0210), pl, seg=26)['conta'] = 2.0; an = torus('spilla_anello', (0, 0, 0), 0.0390, 0.0390, 0.0046, orr, (0.50, 0.0, 0.42), 36, 8); an.data.transform(Matrix.Translation(G(B_))); an['conta'] = 3.0
    for s in SS: p = V(*man(0.5 + s * 0.455, 0.42)); stellina('spilla_stella', 0.0215, 0.40, orr, p + V(0, 0, 0.006), (s * 0.5, 0.25, 1), 0.40, 4)['conta'] = 1.4; [sweep('spilla_catena', [B_ + V(s * 0.020, -0.004, -0.004), B_.lerp(p, 0.5) + V(0, -g, 0.018), p + V(0, 0, 0.006)], 0.0032, orr, 1.0, None, 7, 6) for g in (0.016, 0.036)]
    # cappotto: la falda si apre davanti, dal blu notte al viola, con le stelle sempre piu' fitte verso l'orlo; la fodera ha le costellazioni
    FA = lungo_profilo([(0.164, 0.694), (0.184, 0.590), (0.214, 0.460), (0.250, 0.300)])
    def fal(u, v): r, y = FA(v); a0 = lerp(91, 117, v ** 1.3); a = lerp(a0, 540 - a0, u); r += 0.013 * smooth(v * 1.2) * math.sin(8 * math.radians(a)); a = math.radians(a); return r * math.cos(a), y, r * math.sin(a) * 0.86
    def cielo_notte(u, v, viola=False):
        a, b, s1, s2, g1 = tinte_('#2a3366', '#54479c', '#f4e3ae', '#cfc6f4', '#e0a848') if not viola else tinte_('#7b64c0', '#6450ad', '#fff3cf', '#d8cdf6', '#e0a848'); K = a + (b - a) * np.clip((0.78 - v) / 0.66, 0, 1)[..., None] ** 1.2; X, Y = (u - 0.5) * 1.34, v * 0.405; z_ = random.Random(31 if viola else 17); S_ = lambda q, w=0.0014: np.clip(q / w + 0.5, 0, 1); P_ = []
        while len(P_) < (34 if viola else 74):
            q = (z_.uniform(-0.655, 0.655), 0.030 + 0.330 * z_.random() ** (1.0 if viola else 1.9))
            if all(math.hypot(q[0] - p[0], q[1] - p[1]) > (0.068 if viola else 0.036) for p in P_): P_.append(q)
        if viola:      # le costellazioni: ogni stella e' legata alla piu' vicina che sta alla sua destra
            for p in P_:
                v_ = sorted((math.hypot(q[0] - p[0], q[1] - p[1]), q) for q in P_ if q[0] > p[0] + 0.01)[:1]
                for l_, q in v_:
                    if l_ < 0.125: dx, dy = (q[0] - p[0]) / l_, (q[1] - p[1]) / l_; t = np.clip((X - p[0]) * dx + (Y - p[1]) * dy, 0, l_); K = sopra_(K, s2, 0.55 * S_(0.0011 - np.hypot(X - p[0] - t * dx, Y - p[1] - t * dy)))
        for k, (px, py) in enumerate(P_): K = sopra_(K, s1 if k % 3 else s2, raggi_(X - px, Y - py, (0.0165, 0.0110, 0.0085, 0.0070)[k % 4], 4, 0, 0.19))
        if not viola: bo = np.maximum(S_(0.0095 - Y), np.maximum(S_(0.0085 - (0.670 - np.abs(X))), 0)); K = sopra_(K, g1, bo)
        return K
    stoffa('falda', fal, disegno('cielo_notte', 1280, 388, cielo_notte, 0.55, 0.16), 128, 24, 0.0095)['conta'] = 1.5; stoffa('falda_fodera', fal, disegno('cielo_viola', 896, 272, lambda u, v: cielo_notte(u, v, True), 0.42, 0.25), 96, 16, 0.0040, 0.0118)
    shell('cintura', [(0.1690, 0.708), (0.1755, 0.688), (0.1700, 0.666)], vi, th=0.010, n=80); z_ = 0.1755 * 0.84 + 0.010; hem('cintura_filo', 0.1735, 0.709, 0.0042, orr); hem('cintura_filo', 0.1735, 0.666, 0.0042, orr); stellina('fibbia', 0.0300, 0.40, orr, V(0.0, 0.688, z_), (0, 0, 1), 0.40, 8)['conta'] = 1.6
    # l'astrolabio appeso alla cintura, sul fianco sinistro
    p = V(*fal(0.085, 0.30)); q = V(*fal(0.085, 0.02)); n_ = V(p.x, 0.02, p.z / 0.74).normalized(); K_ = p + n_ * 0.014; sweep('falda_catena', [q + n_ * 0.010, q.lerp(K_, 0.5) + n_ * 0.008, K_ + V(0, 0.050, 0)], 0.0042, orr, 1.0, None, 8, 5)
    place(ell('falda_astrolabio', (0, 0, 0), (0.0440, 0.0440, 0.0062), og, seg=30), K_, n_); place(torus('falda_astrolabio_bordo', (0, 0, 0), 0.0440, 0.0440, 0.0062, orr, (math.pi / 2, 0, 0), 34, 8), K_, n_)['conta'] = 2.5; place(torus('falda_astrolabio_giro', (0.007, 0.009, 0.006), 0.0230, 0.0230, 0.0028, orr, (math.pi / 2, 0, 0), 26, 6), K_, n_)['conta'] = 2.0; stellina('falda_astrolabio_stella', 0.0270, 0.30, orr, K_ + n_ * 0.0070, n_, 0.25, 4); place(torus('falda_astrolabio_anello', (0, 0.0540, 0), 0.0095, 0.0095, 0.0032, orr, (math.pi / 2, 0, 0), 16, 6), K_, n_)
    pants(M_('pantaloni', '#efe8dc', 0.62, 0.1), 0.232, (0.081, 0.058), None, -0.006); shoes('#3a3068', '#e6b04c', 'boot', 0.245, '#1b1735')
    # il cannocchiale: smalto blu, anelli d'ottone, lente chiara in cima; una tracolla lo tiene sul lato destro della schiena e lascia libera la cometa
    A_, E_ = V(-0.120, 0.590, -0.262), V(-0.318, 1.118, -0.244); ax = (E_ - A_).normalized()
    canna('bastone_cannocchiale', A_, E_, [(0.001, 0.100), (0.0262, 0.100), (0.0275, 0.300), (0.0292, 0.560), (0.0300, 0.640), (0.001, 0.640)], og)['conta'] = 1.4; canna('bastone_cannocchiale_ottone', A_, E_, [(0.001, 0.0), (0.0200, 0.0), (0.0225, 0.010), (0.0190, 0.030), (0.0180, 0.100), (0.001, 0.100)], orr); canna('bastone_cannocchiale_ottone', A_, E_, [(0.001, 0.640), (0.0320, 0.640), (0.0345, 0.700), (0.0355, 0.920), (0.0415, 0.965), (0.0415, 1.0), (0.0365, 1.0), (0.0350, 0.975), (0.001, 0.975)], orr)['conta'] = 1.5
    for t, r in ((0.110, 0.0268), (0.630, 0.0312), (0.790, 0.0360)): cuff('bastone_cannocchiale_anello', A_.lerp(E_, t), r, 0.0058, orr, ax)['conta'] = 1.5
    place(ell('bastone_cannocchiale_lente', (0, 0, 0), (0.0345, 0.0345, 0.0080), mat('lente_cielo', '#bfe2ff', 0.06, 1.0, emit=0.35), seg=24), A_.lerp(E_, 0.982), ax)
    cu = M_('cuoio_blu', '#232750', 0.46, 0.30)
    def sm_(a, t, k=0.0):      # un punto sulla mantellina senza onde, e la sua direzione verso fuori
        f = lambda a, t: (lambda q: V(q[0] * math.cos(math.radians(a)), q[1], q[0] * math.sin(math.radians(a)) * lerp(0.86, 0.72, smooth(t * 2))))(MA(t)); p = f(a, t); n_ = (f(a + 1, t) - f(a - 1, t)).cross(f(a, t + 0.01) - f(a, t - 0.01)).normalized(); n_ = n_ if n_.dot(V(p.x, 0.02, p.z)) > 0 else -n_; return p + n_ * k, n_
    for t in (0.240, 0.520): canna('bastone_cannocchiale_cinghia', A_.lerp(E_, t - 0.022), A_.lerp(E_, t + 0.022), [(0.026, 0.0), (0.0325, 0.0), (0.0335, 0.5), (0.0325, 1.0), (0.026, 1.0)], cu)
    TR = [(226, 0.60), (214, 0.47), (202, 0.35), (190, 0.265), (178, 0.225), (166, 0.235), (154, 0.285), (143, 0.365), (133, 0.465), (126, 0.55)]; P_ = [A_.lerp(E_, 0.520) + V(0.006, 0.0, 0.020)] + [sm_(a, t, 0.0165)[0] for a, t in TR]; N_ = [V(0, 0, -1)] + [sm_(a, t)[1] for a, t in TR]
    tr = sweep('tracolla', P_, 0.0048, cu, 3.4, lambda p: min(zip(P_, N_), key=lambda q: (q[0] - V(*p)).length)[1].lerp(sorted(zip(P_, N_), key=lambda q: (q[0] - V(*p)).length)[1][1], 0.5 if False else (lambda d0, d1: d0 / (d0 + d1))(*[(q[0] - V(*p)).length for q in sorted(zip(P_, N_), key=lambda q: (q[0] - V(*p)).length)[:2]])), 12, 6); tr['conta'] = 1.6
    q, n_ = sm_(160, 0.258, 0.0235); place(torus('tracolla_fibbia', (0, 0, 0), 0.0210, 0.0210, 0.0042, orr, (math.pi / 2, 0, 0), 24, 7), q, n_)['conta'] = 2.0
    sweep('tracolla_sotto', [A_.lerp(E_, 0.240) + V(0.008, 0, 0.024), V(-0.080, 0.706, -0.196), V(0.030, 0.694, -0.172), V(0.112, 0.690, -0.126)], 0.0050, cu, 3.2, (0, 0, -1), 12, 5)
    # la stella della cometa: in testa alla ciocca d'argento
    h_ = bvh(bpy.data.objects['capelli_cometa']); d = vers(42, 27); a_ = C + d * 0.9; hit = [q for q in (h_.ray_cast(G(a_), G(-d))[0], bvh(bpy.data.objects['capelli']).ray_cast(G(a_), G(-d))[0]) if q]; p = V(hit[0].x, hit[0].z, -hit[0].y) if hit else C + d * 0.36
    o = stellina('capelli_stella', 0.0660, 0.36, orr, p + d * 0.016, (d + V(0.0, -0.20, 0.45)).normalized(), 0.34, 8); o['conta'] = 1.6; place(ell('capelli_stella_gemma', (0, 0, 0.0220), (0.0150, 0.0150, 0.0100), pl, seg=18), p + d * 0.016, (d + V(0.0, -0.20, 0.45)).normalized())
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
