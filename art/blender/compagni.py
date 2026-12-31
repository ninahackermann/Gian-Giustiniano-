"""I compagni di Mirtilla: il cagnolone Biscotto e un vagoncino per ogni kart. Design originali.
blender --background --python compagni.py -- biscotto|vagone_<kart>  file.blend  cartella_render
Raccolta "modello_<nome>", poi modelli.py li porta nel gioco. Pezzi mobili: testa, orecchio_L/R, coda (Biscotto), ruote (vagoncini)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comune import *
ID, OUT, IMG = sys.argv[sys.argv.index('--') + 1:][:3]
start(); SS = (-1, 1); PI = math.pi
trim = mat('finiture', '#ffffff', 0.27, 0.9, vc=True)
def dye(o, f, m=trim, part=''):
    o.data.materials.clear(); o.data.materials.append(m); c0 = None if callable(f) else hexc(f)
    paint(o, (lambda x, y, z: (lambda q: hexc(q) if isinstance(q, str) else q)(f(x, y, z))) if callable(f) else (lambda x, y, z: c0)); o['pezzo'] = part; return o
def put(o, m, part=''): o.data.materials.clear(); o.data.materials.append(m); o['pezzo'] = part; return o
def perno(n, c): e = bpy.data.objects.new('perno_' + n, None); e.empty_display_size = 0.02; e.location = G(c); bpy.context.scene.collection.objects.link(e)
def aim(o, p, d): o.data.transform(Matrix.Translation(G(p)) @ Vector((0, -1, 0)).rotation_difference(G(d).normalized()).to_matrix().to_4x4()); return o
def E(c, r, col, part='', rot=(0, 0, 0), seg=20): return dye(ell('e', c, r, None, rot, seg), col, trim, part)
def star(c, r, col, d=(0, 0, 1), th=0.35, m=None):
    f = lambda a: r * (0.52 + 0.48 * (0.5 + 0.5 * math.cos(5 * (a - PI / 2))) ** 1.5); rows = [[V(math.cos(a) * f(a) * q, math.sin(a) * f(a) * q, h * r * th) for a in (2 * PI * i / 50 for i in range(50))] for q, h in ((0.001, 1), (0.5, 0.9), (0.85, 0.55), (1, 0), (0.85, -0.55), (0.001, -1))]
    o = aim(mesh('stella', *grid(rows)), c, d); return put(o, m) if m else dye(o, col)
def flower(c, r, col, mid, d):
    for i in range(5): a = 2 * PI * i / 5 + 0.3; dye(aim(ell('petalo', (math.cos(a) * r * 0.62, math.sin(a) * r * 0.62, 0), (r * 0.5, r * 0.4, r * 0.18), None, (0, 0, a), 14), c, d), col)
    dye(aim(ell('centro', (0, 0, r * 0.14), (r * 0.3, r * 0.3, r * 0.2), None, seg=12), c, d), mid)

def biscotto():
    """Biscotto (dall'immagine dell'autore): cagnolone soffice color biscotto con le gocce di cioccolato, muso grande, occhi piccoli, zampe panna e fazzoletto a pois"""
    WH, SH, CR, CC = hexc('#f0bd7c'), hexc('#c98a4c'), hexc('#ffeed2'), hexc('#5e3521'); fur = mat('pelo', '#ffffff', 0.55, 0.15, vc=True); ink = mat('scuro', '#2a1712', 0.14, 1); H = V(0, 0.500, 0.020)
    tuft = lambda p, d, L, r: sweep('t', [p, p + d * L * 0.55 + V(0, 0.004, 0), p + d * L], lambda t: r * (1 - t) ** 0.7 + 0.004, None, 1.7, (p[0], 0.2, p[2]), 12, 4)
    B = [ell('b', (0, 0.150, -0.030), (0.180, 0.165, 0.172)), ell('b', (0, 0.300, -0.005), (0.142, 0.130, 0.128))]
    for s in SS: B += [ell('c', (s * 0.125, 0.085, 0.030), (0.080, 0.085, 0.115)), sweep('z', [(s * 0.090, 0.275, 0.070), (s * 0.108, 0.200, 0.150), (s * 0.112, 0.165, 0.205)], (0.060, 0.054)), ell('p', (s * 0.112, 0.155, 0.225), (0.060, 0.045, 0.055)), ell('p', (s * 0.135, 0.030, 0.130), (0.055, 0.034, 0.070))]
    for y, r, n, L in ((0.345, 0.128, 15, 0.066), (0.285, 0.146, 16, 0.070), (0.215, 0.172, 16, 0.066), (0.140, 0.184, 15, 0.058)):       # ciocche di pelo
        for i in range(n):
            a = 2 * PI * (i + 0.5 * (y > 0.25)) / n; q = V(math.cos(a), 0, math.sin(a)); p = V(q.x * r * 0.97, y + 0.03, q.z * r * 0.92 - 0.010)
            if q.z > 0.55 and y < 0.30: continue
            B.append(tuft(p, (q * 0.42 + V(0, -1, 0)).normalized(), L, 0.030))
    panna = lambda x, y, z: max(max(smooth((1.12 - ((x - s * 0.112) / 0.066) ** 2 - ((y - 0.142) / 0.052) ** 2) / 0.30) * smooth((z - 0.216) / 0.016) for s in SS), smooth((z - 0.140) / 0.018) * smooth((0.071 - y) / 0.017), smooth((z - 0.054) / 0.012) * smooth((1.15 - (x / 0.085) ** 2 - ((y - 0.235) / 0.115) ** 2) / 0.30))      # zampe e petto color panna, col bordo morbido
    base = lambda x, y, z: mix(mix(SH, WH, smooth((math.hypot(x, z + 0.02) - 0.11) / 0.07) * 0.6 + 0.4 * smooth((y - 0.02) / 0.10)), CR, panna(x, y, z))
    b = fuse('corpo', B, 0.007, 2); GOC = [(0.120, 0.300, -0.110, 0.030), (-0.105, 0.330, -0.100, 0.026), (0.020, 0.355, -0.150, 0.028), (-0.150, 0.225, -0.130, 0.034), (0.165, 0.200, -0.060, 0.030), (0.060, 0.235, -0.205, 0.034), (-0.060, 0.190, -0.215, 0.027), (0.110, 0.130, -0.190, 0.030), (-0.175, 0.120, -0.060, 0.029), (-0.120, 0.075, -0.170, 0.026), (0.190, 0.110, 0.010, 0.026), (-0.165, 0.270, 0.000, 0.025), (0.150, 0.290, 0.020, 0.024)]
    mk = lambda x, y, z, L, k=1.0: max(1 - smooth((math.dist((x, y, z), q[:3]) - q[3] * k + 0.0055) / 0.011) for q in L); dye(b, lambda x, y, z: mix(base(x, y, z), CC, mk(x, y, z, GOC, 1.25)), fur)
    HE = [(0.060, H.y + 0.195, 0.060, 0.026), (-0.078, H.y + 0.176, 0.040, 0.030), (0.010, H.y + 0.212, -0.040, 0.030), (-0.120, H.y + 0.120, -0.070, 0.032), (0.125, H.y + 0.060, -0.080, 0.032), (0.030, H.y + 0.080, -0.165, 0.036), (-0.050, H.y + 0.010, -0.160, 0.032)]
    A = [ell('h', H + V(0, 0.040, -0.010), (0.150, 0.170, 0.150)), ell('h', H + V(0, -0.050, 0.000), (0.158, 0.120, 0.140)), ell('m', H + V(0, 0.022, 0.110), (0.100, 0.085, 0.112)), ell('m', H + V(0, -0.045, 0.085), (0.135, 0.090, 0.105)), ell('l', H + V(0, -0.128, 0.090), (0.070, 0.036, 0.075))]
    for s in SS: A += [ell('g', H + V(s * 0.050, -0.036, 0.122), (0.076, 0.088, 0.082))]
    h = fuse('testa', A, 0.0065, 12); dye(h, lambda x, y, z: mix(mix(WH, CR, smooth((z - 0.055 - 0.55 * max(0, y - H.y - 0.060) - 0.35 * max(0, abs(x) - 0.085)) / 0.040)), CC, mk(x, y, z, HE)), fur, 'testa'); T = bvh(h)
    def on(x, y, off=0.0): p = T.ray_cast(G((H.x + x, H.y + y, 2)), G((0, 0, -1)))[0]; return V(p.x, p.z, -p.y + off)
    put(ell('naso', on(0, 0.070, 0.000), (0.052, 0.034, 0.032), seg=26), ink, 'testa'); E(on(-0.014, 0.086, 0.026), (0.011, 0.006, 0.005), '#8c8794', 'testa', seg=12)
    for s in SS:
        put(ell('occhio', on(s * 0.088, 0.112, 0.002), (0.0135, 0.0165, 0.010), seg=20), ink, 'testa'); put(ell('r', on(s * 0.088 - 0.004, 0.118, 0.0115), (0.004, 0.0045, 0.002), seg=10), mat('riflesso', '#ffffff', 0.2, 0, emit=1.0), 'testa')
        e0 = H + V(s * 0.125, 0.115, -0.020); o = sweep('orecchio', [e0, e0 + V(s * 0.045, 0.002, 0.002), e0 + V(s * 0.074, -0.050, 0.010), e0 + V(s * 0.070, -0.118, 0.020)], lambda t: 0.019 + 0.019 * math.sin(PI * min(1, 0.1 + 0.7 * t)) * (1 if t < 0.75 else 1 - (t - 0.75) * 1.6), None, 1.8, (s, 0.4, 0), 18); n = 'orecchio_' + ('L' if s > 0 else 'R'); dye(o, lambda x, y, z: mix(hexc('#8a5230'), SH, smooth((y - e0.y + 0.12) / 0.13)), fur, n); perno(n, e0)
    # bocca aperta e contenta, sotto il muso
    put(ell('bocca', on(0, -0.112, -0.014), (0.056, 0.032, 0.026), seg=22), mat('bocca_cane', '#5a1c2a', 0.4, 0.4), 'testa'); dye(ell('lingua', on(0, -0.124, -0.002), (0.036, 0.016, 0.022), None, seg=18), '#ff8a9a', trim, 'testa')
    for s in SS: put(sweep('muso', [on(0, 0.030, 0.001), on(s * 0.004, -0.030, 0.001), on(s * 0.040, -0.092, 0.001), on(s * 0.092, -0.080, 0.000)], 0.0032, None, n=8), ink, 'testa')
    C = []      # coda
    dye(fuse('coda', [sweep('c', [(0, 0.110, -0.170), (0.010, 0.170, -0.235), (0.020, 0.250, -0.245), (0.020, 0.310, -0.205)], lambda t: 0.032 + 0.026 * math.sin(PI * min(1, t * 1.05)), None)], 0.007, 2), lambda x, y, z: mix(WH, CR, smooth((y - 0.235) / 0.04)), fur, 'coda'); perno('coda', (0, 0.110, -0.170)); perno('testa', (0, 0.380, 0.000))
    PO = [((i + 0.5 * (j % 2)) * 0.036, 0.386 - 0.031 * j) for j in range(6) for i in range(-6, 7)]; BL = lambda x, y, z: mix(hexc('#fff6e6'), hexc('#e8483f'), smooth((min(math.hypot(x - a, y - b) for a, b in PO) - 0.0062) / 0.0035)); dye(torus('fazzoletto', (0, 0.362, 0.012), 0.146, 0.138, 0.0195, None, (0.10, 0, 0), 160, 24), BL)      # fazzoletto rosso a pois, annodato dietro
    o = mesh('fazzoletto_punta', *grid([[V(q * w, 0.362 - 0.150 * t, 0.158 + 0.052 * math.sin(math.pi * 0.62 * t) - 1.35 * (q * w) ** 2) for q in (-1 + 2 * j / 64 for j in range(65))] for t, w in ((i / 48, 0.118 * (1 - (i / 48) ** 1.15) + 0.003) for i in range(49))], False)); m_ = o.modifiers.new('s', 'SOLIDIFY'); m_.thickness = 0.008; m_.offset = 0; bake(o); dye(o, BL)
    for s in SS: dye(sweep('fazzoletto_coda', [(s * 0.010, 0.362, -0.135), (s * 0.050, 0.350, -0.190), (s * 0.075, 0.300, -0.225)], lambda t: 0.012 + 0.020 * t, None, 0.4, (0, 0.6, -1), 12, 6), '#e8483f')
    dye(ell('fazzoletto_nodo', (0, 0.364, -0.142), (0.020, 0.018, 0.016), None, seg=18), '#e8483f')

# ------------------------------------------------------------ vagoncini: x = 0 e' il centro, il kart e' verso +x
SX, SZ, Y0, Y1 = 0.42, 0.68, 0.24, 0.66
def plan(a, n=2.7): return math.copysign(abs(math.cos(a)) ** (2 / n), math.cos(a)), math.copysign(abs(math.sin(a)) ** (2 / n), math.sin(a))
def turnt(name, prof, sx=SX, sz=SZ, n=2.7, wave=None, k=80):
    P = catmull([(r, y, 0) for r, y in prof], 5); return mesh(name, *grid([[V(plan(a, n)[0] * p.x * sx * (wave(a, p.y) if wave else 1), p.y, plan(a, n)[1] * p.x * sz * (wave(a, p.y) if wave else 1)) for a in (2 * PI * j / k for j in range(k))] for p in P]))
OUTER = [(0.001, Y0), (0.55, Y0 + 0.005), (0.84, Y0 + 0.08), (0.97, Y0 + 0.22), (1.0, Y1 - 0.06), (0.985, Y1)]
INNER = [(0.985, Y1), (0.91, Y1 - 0.03), (0.86, Y0 + 0.20), (0.76, Y0 + 0.12), (0.001, Y0 + 0.11)]
def rim(col, r=0.034, sx=SX, sz=SZ, n=2.7, m=None, y=Y1):
    o = sweep('bordo', [V(plan(a, n)[0] * sx * 0.965, y, plan(a, n)[1] * sz * 0.965) for a in (2 * PI * i / 60 for i in range(61))], r, None, 1, (0, 1, 0), 12, 2, False); return put(o, m) if m else dye(o, col)
def seat(col):      # cuscini per Mirtilla (dietro) e Biscotto (davanti)
    for z, y, w, d in ((-0.27, 0.47, 0.27, 0.23), (0.27, 0.36, 0.25, 0.23)): dye(ell('cuscino', (0, y, z), (w, 0.075, d)), col)
def wheels(tyre, rimc, hub, R=0.215, face=None):
    x0, z0 = 0.435, -0.04
    for s in SS:
        c = V(s * x0, R, z0); h = 0.062
        dye(lathe('gomma', [(R * 0.5, -h * 0.8), (R * 0.8, -h), (R * 0.97, -h * 0.7), (R, 0), (R * 0.97, h * 0.7), (R * 0.8, h), (R * 0.5, h * 0.8)], None, c, axis='x', soft=4, n=40), tyre, trim, 'ruote'); dye(lathe('cerchio', [(0.001, s * h * 0.95), (R * 0.45, s * h * 0.9), (R * 0.66, s * h * 0.72), (R * 0.66, -s * h * 0.5)], None, c, axis='x', soft=3, n=36), rimc, trim, 'ruote')
        f = s * h * 1.02
        if face == 'stella': o = star(c + V(f, 0, 0), R * 0.50, hub, (s, 0, 0), 0.25); o['pezzo'] = 'ruote'
        elif face == 'anello': dye(torus('a', c + V(f, 0, 0), R * 0.62, R * 0.62, 0.012, None, (0, 0, PI / 2), 36, 8), hub, trim, 'ruote'); E(c + V(f, 0, 0), (0.030, R * 0.36, R * 0.36), hub, 'ruote')
        else:
            for k in range(5): a = 2 * PI * k / 5 + 0.3; d = V(0, math.cos(a), math.sin(a)); dye(sweep('razza', [c + V(f * 0.95, 0, 0) + d * 0.02, c + V(f * 0.85, 0, 0) + d * R * 0.56], (0.015, 0.020), None, 1.2, (1, 0, 0), 10, 2), hub, trim, 'ruote')
            E(c + V(f, 0, 0), (0.022, 0.034, 0.034), '#ffffff', 'ruote', seg=16)
    put(sweep('assale', [(-x0, R, z0), (x0, R, z0)], 0.022, n=10), chrome, 'ruote'); perno('ruote', (0, R, z0))
    for z in (-0.16, 0.10): put(sweep('gancio', [(0.28, 0.36, z), (0.50, 0.40, z * 0.7), (0.74, 0.43, z * 0.4)], 0.024, n=12), chrome)      # aggancio al kart
    put(ell('snodo', (0.74, 0.43, 0), (0.045, 0.045, 0.080), seg=18), chrome)
def cream(c, r, col='#fffaf0', h=1.3): return dye(sweep('panna', [V(c[0] + math.cos(a) * r * 0.55 * (1 - t), c[1] + r * h * t, c[2] + math.sin(a) * r * 0.55 * (1 - t)) for t, a in ((i / 18, i / 18 * 2 * PI * 2.4) for i in range(19))], lambda t: r * (0.52 * (1 - t) ** 0.8 + 0.05), None, 1, None, 8, 2), col)
def berry(c, r):
    c = V(*c); dye(lathe('fragola', [(0.001, -r * 0.95), (r * 0.5, -r * 0.7), (r * 0.9, 0), (r * 0.85, r * 0.6), (0.001, r * 0.9)], None, c, n=20, soft=4), '#ff2b45')
    for i in range(5): a = 2 * PI * i / 5; dye(sweep('f', [c + V(0, r * 0.9, 0), c + V(math.cos(a) * r * 0.8, r * 0.85, math.sin(a) * r * 0.8)], lambda t: r * 0.05 + r * 0.2 * math.sin(PI * (0.15 + 0.8 * t)), None, 1, (0, 1, 0), 8, 3), '#35b54a')
    for i in range(9): a = i * 2.4; h = -0.4 + 0.1 * i; E(c + V(math.cos(a) * r * 0.86 * math.sqrt(1 - h * h * 0.5), h * r, math.sin(a) * r * 0.86 * math.sqrt(1 - h * h * 0.5)), (r * 0.06, r * 0.10, r * 0.06), '#ffe27a', seg=8)
def drips(col, sx=SX, sz=SZ, n=2.7, drop=0.13, m=None, taper=None):      # glassa che cola dal bordo
    k = 120; W = [0.5 + 0.5 * math.sin(2 * PI * i / k * 15 + 1.4 * math.sin(2 * PI * i / k * 3)) for i in range(k)]; rows = []
    for t, off in ((-0.25, -0.06), (-0.12, 0.0), (0.05, 0.035), (0.4, 0.045), (0.8, 0.036), (1.0, 0.004)):
        rows.append([V(plan(2 * PI * i / k, n)[0] * (sx + off), Y1 + 0.020 - (0.05 + drop * W[i] ** 1.5) * max(0, t) + (0.02 if t == -0.12 else 0), plan(2 * PI * i / k, n)[1] * (sz + off)) for i in range(k)])
    o = mesh('glassa', *grid(rows)); return put(o, m) if m else dye(o, col)
def vern(c): m = mat('vernice', c, 0.24, 1.0, metal=0.12); m['tinta'] = 'vernice'; return m
def light(c, r, col='#fff3c4', nm='luce_calda'): m = mat(nm, col, 0.2, 0, emit=1.2); m['tinta'] = 'luce'; return put(ell('luce', c, r, seg=20), m)

def v_spider():
    P = vern('#f0142f'); put(turnt('scocca', OUTER), P); dye(turnt('interno', INNER), '#ffb347'); rim('', 0.030, m=chrome); seat('#ff9d2e')
    for s in SS:         # striscia crema e parafanghini
        put(ell('parafango', (s * 0.415, 0.40, -0.04), (0.080, 0.095, 0.290)), P); dye(sweep('striscia', [V(s * 0.418, 0.55, z) if abs(z) < 0.4 else V(s * 0.395, 0.55, z) for z in (-0.48, -0.25, 0, 0.25, 0.48)], 0.012, None, 2.6, (1, 0, 0), 10), '#fff3dc')
    put(ell('ghiera', (0, 0.50, 0.665), (0.105, 0.105, 0.045)), chrome); light((0, 0.50, 0.690), (0.082, 0.082, 0.038)); dye(sweep('paraurti', [(-0.30, 0.32, 0.56), (0, 0.30, 0.70), (0.30, 0.32, 0.56)], 0.038, None), '#fff3dc'); wheels('#1d1c26', '#ffc21c', '#fff3dc')
def v_freccia():
    P = vern('#0a8dff')
    for nm, pr, c in (('scocca', OUTER, None), ('interno', INNER, '#19e0cf')):
        o = turnt(nm, pr, SX, SZ, 2.3)
        for v in o.data.vertices: z = -v.co.y; q = smooth((z - 0.25) / 0.5); v.co.x *= 1 - 0.35 * q; v.co.y = -(z + (0.22 * q if nm == 'scocca' else 0)); v.co.z -= 0.09 * q * (1 if nm == 'scocca' else 0.6)
        put(o, P) if not c else dye(o, c)
    seat('#ff7a1a')
    for i in range(3): x = (i - 1) * 0.05; dye(sweep('pinna', [(x, 0.62, -0.60), (x * 1.6, 0.86 - 0.05 * abs(i - 1), -0.74), (x * 2.2, 0.98 - 0.07 * abs(i - 1), -0.92)], lambda t: 0.012 + 0.036 * math.sin(PI * (0.2 + 0.75 * t)), None, 1.3, (1, 0, 0)), ('#ff9a3a', '#ffd23f', '#ff9a3a')[i])
    for s in SS: dye(sweep('alettina', [(s * 0.20, 0.34, 0.74), (s * 0.36, 0.33, 0.70), (s * 0.44, 0.36, 0.64)], (0.030, 0.018), None, 2.2, (0, 1, 0)), '#ff7a1a'); dye(sweep('fascia', [(s * 0.420, 0.52, -0.42), (s * 0.432, 0.50, 0.0), (s * 0.405, 0.48, 0.30)], lambda t: 0.004 + 0.012 * (1 - t), None, 2.4, (1, 0, 0)), '#ffffff')
    wheels('#1d1c26', '#ff7a1a', '#19e0cf')
def v_cocco():
    o = turnt('guscio', [(0.001, 0.19), (0.45, 0.20), (0.80, 0.30), (0.98, 0.48), (1.0, Y1 - 0.03), (0.97, Y1)], 0.45, 0.68, 2.1); dye(o, lambda x, y, z: mix(hexc('#6e3f1f'), hexc('#a5693a'), 0.5 + 0.5 * math.sin(math.atan2(z, x) * 34 + 5 * math.sin(y * 24))))
    dye(turnt('polpa', INNER, 0.45, 0.68, 2.1), '#fffaf0'); rim('#fff6e4', 0.040, 0.45, 0.68, 2.1); seat('#c98a45')
    for s in SS:
        dye(sweep('bambu', [(s * 0.30, 0.52, -0.62), (s * 0.30, 0.95, -0.66)], 0.028, None, n=12), '#e0b255'); [dye(torus('nodo', (s * 0.30, y, -0.632 - 0.03 * (y - 0.6)), 0.029, 0.029, 0.009, None, n=20, k=8), '#b98a34') for y in (0.66, 0.82)]
    dye(sweep('bambu', [(-0.34, 0.95, -0.66), (0.34, 0.95, -0.66)], 0.030, None, n=12), '#e0b255'); P = vern('#ff4f6d')
    put(sweep('nastro', [V(math.cos(a) * 0.462, 0.555, math.sin(a) * 0.692) for a in (2 * PI * i / 40 for i in range(41))], 0.011, None, 2.6, lambda p: (p[0], 0, p[2]), 10, 2, False), P)
    flower((-0.42, 0.62, 0.32), 0.115, '#ff5f8f', '#ffd23f', (-0.8, 0.5, 0.5)); flower((0.0, 0.60, 0.72), 0.095, '#ffffff', '#ffd23f', (0, 0.4, 1)); dye(sweep('foglia', [(-0.40, 0.62, 0.22), (-0.47, 0.70, 0.08), (-0.49, 0.62, -0.08)], lambda t: 0.006 + 0.022 * math.sin(PI * t), None, 2.4, (-1, 0.5, 0)), '#3fbf5a'); wheels('#1d1c26', '#ffb347', '#ff4f6d')
def v_gelato():
    dye(turnt('cialda', OUTER), lambda x, y, z: (lambda a: '#c98434' if min((a * 9 + y * 11) % 1, (a * 9 - y * 11) % 1) < 0.17 else '#eebb6c')(math.atan2(z / SZ, x / SX) / PI)); dye(turnt('interno', INNER), '#ffe9f2'); P = vern('#ff7fb6'); drips('', m=P); seat('#6ff0cf')
    c = V(-0.20, 0.72, -0.70)          # coppetta con tre palline dietro
    dye(lathe('cono', [(0.001, -0.22), (0.045, -0.12), (0.090, 0.03), (0.098, 0.05), (0.001, 0.06)], None, c, n=28, soft=3), lambda x, y, z: '#c98434' if (y * 28 + math.atan2(z - c.z, x - c.x) * 1.9) % 1 < 0.22 else '#eebb6c')
    for d, k in ((V(-0.055, 0.105, 0), '#fff3c8'), (V(0.055, 0.105, 0), '#ff9cc6'), (V(0, 0.195, 0), '#8fecd0')): E(c + d, (0.078, 0.072, 0.078), k)
    E(c + V(0, 0.280, 0), (0.030,) * 3, '#ff2b45'); rr = __import__('random').Random(3)
    for i in range(26): a = rr.uniform(0, 2 * PI); u, w = plan(a); p = V(u * (SX + 0.045), rr.uniform(0.60, 0.645), w * (SZ + 0.045)); dye(sweep('z', [p - V(0.014, 0.004, 0), p + V(0.014, 0.004, 0)], 0.0075, None, 1, (0, 1, 0), 6, 1), ('#ffd23f', '#5fd9d2', '#ffffff', '#8f7bff')[i % 4])
    wheels('#5a3a4a', '#6ff0cf', '#fffaf0')
def v_banana():
    for nm, pr, c in (('buccia', OUTER, None), ('polpa', INNER, '#fff6cf')):
        o = turnt(nm, pr, 0.41, 0.70, 2.2)
        for v in o.data.vertices: z = -v.co.y; q = max(0, abs(z) - 0.30); v.co.z += 0.55 * q * q * (1 if z > 0 else 0.7); v.co.x *= 1 - 0.5 * q * q
        dye(o, c) if c else dye(o, lambda x, y, z: mix(hexc('#ffd72e'), hexc('#b57a1c'), 0.75 * smooth((math.sin(x * 21 + 2) * math.sin(z * 17 + y * 9) - 0.86) / 0.08)))
    P = vern('#2fc552'); put(sweep('picciolo', [(0, 0.60, 0.70), (0, 0.72, 0.82), (0.01, 0.86, 0.86)], (0.060, 0.036), None), P); E((0.012, 0.885, 0.862), (0.042, 0.020, 0.042), '#5a3a12')
    for s in SS:
        for z in (-0.34, 0.20): dye(sweep('lembo', [(s * 0.35, 0.65, z), (s * 0.45, 0.72, z - 0.02), (s * 0.53, 0.63, z - 0.04), (s * 0.545, 0.50, z - 0.05)], lambda t: 0.008 + 0.018 * (1 - t) ** 0.6, None, 5.0, lambda q, s=s: (q[0] * 0.9, 0.7, 0), 16), '#ffe357')
    seat('#8fe08a'); wheels('#1d1c26', '#fff0b8', '#2fc552')
def v_torta():          # una fetta di torta con la punta davanti
    SP, CR, JM = '#f2bd72', '#fff6e2', '#ff5470'; fn = lambda x, y, z: (lambda t: CR if 0.42 < t < 0.58 else JM if 0.58 <= t < 0.70 else SP)(((y - Y0) / 0.21) % 1)
    P = vern('#ff86b4'); L = [dye(turnt('strati', [(0.001, Y0), (0.88, Y0 + 0.004), (0.985, Y0 + 0.03), (1.0, Y0 + 0.10), (1.0, 0.45), (1.0, 0.60), (0.985, Y1)], 0.46, 0.70, 3.6), fn), dye(turnt('interno', INNER, 0.46, 0.70, 3.6), '#ffe3ee'), drips('', 0.46, 0.70, 3.6, 0.12, P)]
    tp = lambda z: lerp(1.0, 0.52, smooth((z + 0.55) / 1.25) if z < 0.7 else 1)
    for o in L:
        for v in o.data.vertices: v.co.x *= tp(-v.co.y)
    for s in SS:
        for z in (-0.55, -0.30, -0.05, 0.20, 0.44): cream((s * 0.455 * tp(z), 0.665, z), 0.060)
    for x in (-0.26, 0, 0.26): cream((x, 0.67, -0.69), 0.066);
    berry((-0.40, 0.79, -0.66), 0.070); berry((0.0, 0.76, 0.685), 0.078)
    for x, c in ((0.14, '#6fd3ff'), (-0.13, '#ffd23f')): dye(sweep('candela', [(x, 0.72, -0.70), (x, 1.02, -0.70)], 0.022, None, n=12, res=18), lambda X, Y, Z, x=x, c=c: '#ffffff' if math.sin(Y * 70 + math.atan2(Z + 0.7, X - x)) > 0.1 else c); m = mat('fiamma', '#ffb52e', 0.5, 0, emit=1.6); m['tinta'] = 'luce'; put(lathe('fiamma', [(0.001, 0), (0.024, 0.03), (0.020, 0.06), (0.001, 0.11)], None, (x, 1.035, -0.70), n=14, soft=4), m)
    seat('#ff9cc2'); wheels('#a9682c', '#e2a65a', '#ff5470')
def v_luna():           # un piccolo pianeta con l'anello
    dye(turnt('pianeta', [(0.001, 0.14), (0.42, 0.16), (0.78, 0.27), (0.97, 0.46), (0.99, 0.58), (0.95, Y1)], 0.45, 0.66, 2.05), lambda x, y, z: ('#8f6bff', '#b79cff', '#7a55ec', '#cdb8ff', '#8f6bff')[int(max(0, min(0.99, (y - 0.14) / 0.54 + 0.05 * math.sin(math.atan2(z, x) * 3))) * 5)])
    dye(turnt('interno', INNER, 0.45, 0.66, 2.05), '#f4ecd2'); rim('#ffd86a', 0.032, 0.445, 0.655, 2.05)
    for r, w, c in ((1.0, 0.030, '#ffe08a'), (1.12, 0.020, '#9ff0e0')): dye(sweep('anello', [V(math.cos(a) * 0.52 * r, 0.46 + 0.050 * math.sin(a), math.sin(a) * 0.76 * r) for a in (2 * PI * i / 56 for i in range(57))], w * 0.45, None, 2.6, (0, 1, 0), 10, 1, False), c)
    P = vern('#3a2fb0'); seat('#5a48c0')
    for a, h, r in ((2.4, 0.40, 0.060), (3.5, 0.33, 0.045), (4.4, 0.42, 0.055), (1.2, 0.36, 0.05)): put(ell('cratere', (math.cos(a) * 0.435, h, math.sin(a) * 0.64), (r, r, r), seg=18), P)
    put(sweep('antenna', [(-0.16, 0.62, -0.62), (-0.18, 0.86, -0.70), (-0.17, 1.02, -0.74)], 0.012, n=10), chrome); star((-0.17, 1.10, -0.75), 0.085, '#ffe27a', (0, 0.1, -1)); light((0, 0.52, 0.665), (0.075, 0.075, 0.05)); wheels('#1b1740', '#ff9f5a', '#ffe08a', face='anello')
def v_glitter():
    g = mat('brillantini', '#ffffff', 0.22, 1.0, metal=0.55, vc=True); g['tinta'] = 'brilla'; cs = [hexc(c) for c in ('#23c8ff', '#7a5cff', '#d03cf0', '#ff3f9e')]
    def grad(x, y, z): q = max(0, min(2.999, (z + 0.70) / 1.4 * 3)); i = int(q); return mix(cs[i], cs[i + 1], q - i)
    dye(turnt('scocca', OUTER), grad, g); dye(turnt('interno', INNER), '#ffd3ee'); P = vern('#ff8fd8'); rim('', 0.032, m=P); seat('#ff8fd0')
    for s in SS:
        dye(sweep('pinna', [(s * 0.34, 0.62, -0.48), (s * 0.40, 0.76, -0.66), (s * 0.44, 0.90, -0.84)], lambda t: 0.014 + 0.026 * (1 - t), None, 2.6, (1, 0, 0)), grad, g)
        for z, r, c in ((0.30, 0.060, '#ffffff'), (0.08, 0.085, '#ffe27a'), (-0.18, 0.062, '#ffffff')): star((s * 0.424, 0.52, z), r, c, (s, 0.05, 0), 0.22)
    m = mat('luce_rosa', '#ffe6f4', 0.15, 0, emit=1.3); m['tinta'] = 'luce'; star((0, 0.50, 0.680), 0.110, '', (0, 0.15, 1), 0.35, m); wheels('#26182e', '#a03ce0', '#ffe9ff', face='stella')
def v_ombra():          # una piccola manta
    P = vern('#0f7f86'); put(turnt('scocca', OUTER, n=2.3), P); dye(turnt('interno', INNER, n=2.3), '#f6ead0'); rim('#ffc93c', 0.028, n=2.3); seat('#1f6f78')
    put(sweep('ala', [(-0.38, 0.52, 0.10), (-0.52, 0.58, -0.16), (-0.60, 0.70, -0.46)], lambda t: 0.012 + 0.034 * (1 - t), None, 4.6, (0.3, 1, 0), 16), P); E((-0.602, 0.705, -0.475), (0.028, 0.022, 0.030), '#ffc93c')
    for s in SS: light((s * 0.17, 0.50, 0.655), (0.095, 0.036, 0.045)); dye(sweep('palpebra', [(s * 0.07, 0.525, 0.675), (s * 0.17, 0.550, 0.655), (s * 0.27, 0.580, 0.590)], 0.018, None, 1.5, (0, 1, 0)), '#123238'); dye(sweep('corno', [(s * 0.15, 0.36, 0.60), (s * 0.19, 0.34, 0.74), (s * 0.13, 0.32, 0.82)], lambda t: 0.042 - 0.018 * t, None, 0.8, (0, 1, 0)), '#f6ead0')
    dye(sweep('coda', [(0, 0.44, -0.64), (0, 0.52, -0.80), (0, 0.70, -0.88), (0.03, 0.82, -0.84)], lambda t: 0.034 - 0.017 * t, None), '#f6ead0'); E((0.032, 0.835, -0.835), (0.038,) * 3, '#ffc93c'); wheels('#14262b', '#0f8f96', '#f6ead0')
def v_ufficio():        # un cassetto della scrivania con le ruote
    wood = lambda x, y, z: mix(hexc('#c98a4a'), hexc('#e6b070'), 0.5 + 0.5 * math.sin(y * 46 + 2.2 * math.sin(z * 4 + x * 5)))
    dye(turnt('cassetto', OUTER, n=5.5), wood); dye(turnt('interno', INNER, n=5.5), '#fff6e4'); P = vern('#2f5fc4'); rim('', 0.036, n=5.5, m=P); seat('#9a5a2c')
    dye(ell('targhetta', (0, 0.47, 0.672), (0.22, 0.085, 0.022), None, (0, 0, 0), 28), '#fff6e4'); put(sweep('maniglia', [(-0.10, 0.47, 0.68), (-0.08, 0.45, 0.745), (0.08, 0.45, 0.745), (0.10, 0.47, 0.68)], 0.018), chrome)
    for i, (x, z, c, h) in enumerate(((-0.33, -0.63, '#ff7a3d', 0.98), (-0.26, -0.66, '#ffd23f', 0.92), (0.30, -0.64, '#3fc0a8', 0.95))):         # matite infilate dietro
        dye(sweep('matita', [(x, 0.50, z), (x, h, z - 0.02)], 0.028, None, 1, None, 6, 8), c); dye(lathe('punta', [(0.028, 0), (0.010, 0.062), (0.001, 0.088)], None, (x, h, z - 0.02), n=14, soft=2), lambda X, Y, Z, h=h: '#2a2f42' if Y > h + 0.055 else '#f2d2a0')
    for z, c in ((0.36, '#ffe45a'), (0.02, '#ff9cc2'), (-0.32, '#8fe8d8')): dye(ell('foglietto', (-0.418, 0.52, z), (0.014, 0.070, 0.075), None, (0, 0, 0.05), 20), c)
    wheels('#262a3a', '#fff6e4', '#2f5fc4')

def zampa(T_, c, r, d, col):          # impronta
    for x, y, k in ((0, -0.30, 0.56), (-0.66, 0.24, 0.23), (-0.25, 0.62, 0.25), (0.25, 0.62, 0.25), (0.66, 0.24, 0.23)): dye(aim(ell('z', (x * r, y * r, 0), (k * r * (1 if k > 0.5 else 0.82), k * r * (0.82 if k > 0.5 else 1.1), r * 0.11), None, seg=18), c, d), col)
def v_nocciolina():     # la carrozzina color mirtillo del cagnolone
    P = vern('#4a45b8'); GO, PK = '#fff0d2', '#b9a6ff'; put(turnt('scocca', OUTER, n=5.0), P); dye(turnt('interno', INNER, n=5.0), '#6a63c8'); rim(GO, 0.036, n=5.0); seat(PK)
    dye(sweep('fascia', [V(plan(a, 5.0)[0] * SX * 0.93, 0.335, plan(a, 5.0)[1] * SZ * 0.93) for a in (2 * PI * i / 60 for i in range(61))], 0.020, None, 1.8, lambda p: (p[0], 0, p[2]), 12, 2, False), GO)
    for s in SS:
        zampa(None, V(s * 0.420, 0.510, 0.30), 0.135, (s, 0, 0), PK); dye(sweep('parafango', [V(s * 0.455, 0.215 + 0.262 * math.sin(a), -0.04 + 0.275 * math.cos(a)) for a in (PI * (0.08 + 0.84 * i / 12) for i in range(13))], 0.026, None, 2.6, lambda p: (0, p[1] - 0.215, p[2] + 0.04)), GO)
    zampa(None, V(0, 0.520, -0.685), 0.110, (0, 0, -1), PK); light((0, 0.50, 0.690), (0.075, 0.075, 0.035)); dye(torus('ghiera', (0, 0.50, 0.680), 0.080, 0.080, 0.018, None, (PI / 2, 0, 0)), GO); wheels('#26244a', GO, '#57b35a')

chrome = mat('cromature', '#e6ebf5', 0.09, 0.3, metal=1.0)
if ID == 'biscotto': biscotto(); BG = '#8fdcf0'
else: globals()['v_' + ID[7:]](); BG = {'spider': '#ffb92e', 'freccia': '#ff9a4d', 'cocco': '#33cfc4', 'gelato': '#7fdcc4', 'banana': '#8f7bff', 'torta': '#8fdcf0', 'luna': '#8f94e8', 'glitter': '#ffb3e0', 'ombra': '#ffc58a', 'ufficio': '#8fd8e8', 'nocciolina': '#ffc2d0'}[ID[7:]]
col, lo, hi = gather('modello_' + ID); c, r, cam = studio(lo, hi, BG)
shot(cam, c, (-0.75, -1, 0.42), r * 4.6, os.path.join(IMG, ID + '_1.png'), (640, 520)); shot(cam, c, (-0.8, 1, 0.42), r * 4.6, os.path.join(IMG, ID + '_2.png'), (640, 520))
save(OUT); print('RISULTATO', ID, 'mesh', len(col.objects), 'facce', sum(len(o.data.polygons) for o in col.objects if o.type == 'MESH'), 'min', [round(x, 2) for x in lo], 'max', [round(x, 2) for x in hi])
