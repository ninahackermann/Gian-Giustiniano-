# I capelli di Gabri (eseguito dentro capelli.py): tante ciocche piatte e appuntite, una sopra l'altra, con i capelli disegnati in una texture.
import random
import numpy as np
rnd = random.Random(11)
HL = [(0, 48), (14, 48), (30, 46), (44, 40), (54, 30), (61, 17), (67, 5), (76, -3), (100, 2), (128, -22), (180, -31)]; hb = hl(HL)
ll = lambda d: (math.degrees(math.asin(max(-1, min(1, d.y)))), math.degrees(math.atan2(d.x, d.z)))
dr = lambda la, lo: V(math.cos(math.radians(la)) * math.sin(math.radians(lo)), math.sin(math.radians(la)), math.cos(math.radians(la)) * math.cos(math.radians(lo)))
VS, FS, UVS, COL = [], [], [], []
def ciocca(pts, r, w, tones, seg=8, mezza=False, r0=0.45, tail=0.50, nrm=out):
    """pts dalla radice alla punta; r spessore, w larghezza/spessore; tones = (radice, mezzo, punta)"""
    P0 = catmull(pts, 8); L = seg; path = [P0[round(i * (len(P0) - 1) / L)] for i in range(L + 1)]; NR = 5 if mezza else 6; base = len(VS); var = rnd.randrange(4); c0, c1, c2 = (hexc(c) for c in tones)
    for i, p in enumerate(path):
        t = i / L; T = (path[min(i + 1, L)] - path[max(i - 1, 0)]).normalized(); N = Vector(nrm(p)); N = (N - T * N.dot(T)).normalized(); B = T.cross(N)
        q = (r0 + (1 - r0) * smooth(t / 0.30)) * max(0.03, 1 - smooth((t - tail) / (1 - tail)) ** 1.3 * 0.97); c = mix(mix(c0, c1, smooth(t / 0.45)), c2, smooth((t - 0.40) / 0.55))
        for j in range(NR):
            a = math.pi * j / 4 if mezza else 2 * math.pi * j / NR; VS.append(p + B * (math.cos(a) * r * w * q) + N * (math.sin(a) * r * (0.35 + 0.65 * q))); UVS.append(((var + 0.5 + 0.485 * math.cos(a)) / 4, t)); COL.append(c)
    for i in range(L):
        for j in range(NR - 1 if mezza else NR): k = (j + 1) % NR; FS.append((base + i * NR + j, base + i * NR + k, base + (i + 1) * NR + k, base + (i + 1) * NR + j))
def arco(d0, d1, prof, n=8, bow=(0, 0, 0), wave=0.0, ph=0.0):
    """da d0 a d1 girando intorno alla testa; prof(t) = altezza sulla pelle"""
    P = []
    for i in range(n):
        t = i / (n - 1); d = (d0 * (1 - t) + d1 * t + V(*bow) * math.sin(math.pi * t)).normalized(); sd = d.cross(d1 - d0).normalized(); d = (d + sd * wave * math.sin(2 * math.pi * (t + ph)) * smooth(t * 2.5)).normalized(); P.append(surf(*ll(d), prof(t)))
    return P
MED = [('#6e4d2c', '#b48a50', '#e6c48a'), ('#79552f', '#c2985c', '#f3d9a4'), ('#644526', '#a17840', '#d3ad70'), ('#7d5a34', '#cba267', '#f8e2b4')]; LATO = [('#6f5233', '#957046', '#b48c5c'), ('#674a2d', '#8a673f', '#a88254'), ('#755738', '#9f7a4e', '#bd9666')]
u_ = lambda x: rnd.uniform(-x, x)
# dietro e sopra: strati corti dalla cima alla nuca (prima quelli sotto)
for riga, (la0, la1, H, n_, r) in enumerate(((22, -30, 0.014, 15, 0.0105), (44, -14, 0.022, 15, 0.0115), (62, 6, 0.032, 14, 0.0125), (76, 26, 0.044, 12, 0.0135))):
    for k in range(n_):
        lo = 92 + (176 / (n_ - 1)) * k + u_(3); la2 = max(la1 + u_(5), hb(min(180, abs((lo + 180) % 360 - 180))) - 1); ciocca(arco(dr(la0, lo - 6), dr(la2, lo + 8 + u_(6)), lambda t: H * (0.55 + 0.6 * math.sin(math.pi * min(1, t * 0.9))) * (1 - 0.55 * t), wave=0.02, ph=rnd.random()), r, 3.0, rnd.choice(LATO if riga < 1 else LATO[1:] + MED[:3:2] if riga < 2 else MED[:3]), r0=0.8, tail=0.45, seg=6, mezza=True)
# lati: corti, sfumati, pettinati all'indietro
for s in (-1, 1):
    for j in range(13):
        la = 41 - 3.7 * j; l0 = next((l for l in range(20, 100) if hb(l) <= la), 76); ciocca(arco(dr(la, s * (l0 + 0.6)), dr(la - 9 + u_(3), s * (l0 + 44 + u_(5))), lambda t: 0.004 + (0.030 - 0.0012 * j) * smooth(t / 0.6), n=6, bow=(s * 0.04, 0.05, 0)), 0.0085, 2.3, rnd.choice(LATO), seg=5, mezza=True, r0=0.35)
        ciocca(arco(dr(la - 2, s * (l0 + 24)), dr(la - 14 + u_(3), s * min(172, l0 + 74 + u_(5))), lambda t: 0.018 + 0.008 * math.sin(math.pi * t), n=6), 0.0090, 2.5, rnd.choice(LATO), seg=5, mezza=True, r0=0.6)
    ciocca([surf(12, s * 70, 0.004), surf(0, s * 73.5, 0.006), surf(-11, s * 75, 0.002)], 0.0065, 2.2, LATO[0], r0=0.8, seg=4)
# tempie: riempiono fra i lati corti e il ciuffo, salendo all'indietro
for s in (-1, 1):
    for riga in range(3):
        for j in range(8):
            la = 47 - 4.6 * j - 2 * riga; l0 = next((l for l in range(10, 100) if hb(l) <= la), 76) + 15 * riga; ciocca(arco(dr(la, s * (l0 + 0.8)), dr(la + 13 - 1.5 * j + u_(3), s * (l0 + 52 + u_(5))), lambda t: 0.003 + (0.036 - 0.002 * j + 0.007 * riga) * smooth(t / 0.45), n=6, bow=(s * 0.03, 0.10, 0)), 0.0100, 2.5, rnd.choice(LATO if j > 3 else MED[:3]), seg=6, mezza=True, r0=0.35)
# ciuffo: tre file, dalla cima verso la fronte; ognuna sale, fa l'onda e ricade verso la sua sinistra
for riga, (dl, H, n_, r) in enumerate(((26, 0.124, 13, 0.0145), (12, 0.134, 15, 0.0132), (0.4, 0.114, 21, 0.0110))):
    for k in range(n_):
        x = 2 * k / (n_ - 1) - 1; lo = 59 * x + u_(1.5); q = max(0.0, math.cos(math.radians(lo * 1.18 - 4))) ** 0.8; la0 = hb(abs(lo)) + dl * (0.4 + 0.6 * q); h = H * (0.42 + 0.58 * q) * (1 + u_(0.10)); fall = 0.50 + 0.12 * riga
        d1 = V(0.44 + 0.42 * x + u_(0.05), 0.62 - 0.20 * abs(x) + u_(0.06), -0.42 + 0.10 * riga + u_(0.08)).normalized()
        ciocca(arco(dr(la0, lo), d1, lambda t: 0.002 + h * smooth(t / 0.40) * (1 - fall * smooth((t - 0.45) / 0.55)), n=8, bow=(0.00, 0.46, 0.20), wave=0.110, ph=0.05 + 0.03 * k), r, 2.4, MED[(k * 3 + riga) % 4], seg=11, mezza=riga == 0, r0=0.30, tail=0.52)
# baffi e pizzetto: peli corti e biondi, uno per uno
BIO = [('#8a5f35', '#b98a52', '#dcb57c'), ('#7d542f', '#a97a46', '#cfa56b'), ('#94683b', '#c79a60', '#e8c68e')]
def pelo(la0, lo0, la1, lo1, r=0.0030, w=1.9): ciocca([surf(lerp(la0, la1, t), lerp(lo0, lo1, t), 0.0012 + 0.0052 * math.sin(math.pi * min(1, 0.15 + 0.7 * t))) for t in (0, 0.35, 0.7, 1)], r, w, rnd.choice(BIO), seg=2, mezza=True, r0=0.7, tail=0.40)
sopra = lambda lo: YB + 4.6 * min(1.3, abs(lo) / W) ** 1.9 + 1.7
for s in (-1, 1):
    for riga in range(3):
        for i in range(15): x = (i + 0.5 * (riga % 2)) / 14; lo = s * (0.8 + 17.5 * x); la = -25.4 - 1.5 * riga - 0.9 * x + u_(0.4); pelo(la, lo, min(la - 1.5, max(la - 5.5, sopra(lo + s * 3))), lo + s * (2.4 + 5.0 * x + u_(1.0)))
    for i in range(10): pelo(-28.2 - 1.2 * i, s * (20.5 + 0.30 * i + u_(0.5)), -31.8 - 1.4 * i, s * (22.8 + u_(1.0)))
for i in range(9): pelo(-38.6 + u_(0.5), (i - 4) * 1.1, -42.6, (i - 4) * 1.4 + u_(0.6))
for riga in range(6):
    for i in range(17): x = 2 * (i + 0.5 * (riga % 2)) / 16.5 - 1; lo = x * (20 + 1.6 * riga); la = -43.4 - 3.4 * riga + 3.0 * x * x + u_(0.6); pelo(la, lo, la - 5.6, lo * 1.06 + u_(1.4), 0.0034, 2.1)
# texture: righe sottili lungo la ciocca, bordi scuri
R_ = np.random.default_rng(5); X, Y = 512, 128; im = np.zeros((Y, X)); v = np.linspace(0, 1, Y)[:, None]; W4 = X // 4; xx = np.arange(W4) / W4
for q in range(4):
    a = np.zeros((Y, W4))
    for f, amp in ((5, 0.10), (11, 0.11), (24, 0.10), (47, 0.07)):
        n0 = R_.random(f + 3); g = (xx[None, :] + 0.03 * np.sin(v * 5 + q + f)) * f; g = np.clip(g, 0, f + 1.99); i = g.astype(int); t = g - i; t = t * t * (3 - 2 * t); a += amp * ((n0[i] * (1 - t) + n0[i + 1] * t) * 2 - 1)
    e = np.clip(np.minimum(xx, 1 - xx) / 0.16, 0, 1); im[:, q * W4:(q + 1) * W4] = (0.90 + a * 0.85) * (0.66 + 0.34 * e * (2 - e))
im = np.clip(im, 0.2, 1); px = np.ones((Y, X, 4)); px[..., :3] = im[..., None]; img = bpy.data.images.new('capelli_righe', X, Y); img.pixels.foreach_set(px.astype('f').ravel()); img.pack()
cm = mat('capelli_righe', '#ffffff', 0.6, 0.0, vc=True); nt = cm.node_tree; ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = img; bs = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); vcn = next(n for n in nt.nodes if n.type == 'VERTEX_COLOR'); mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1
nt.links.new(vcn.outputs['Color'], mx.inputs[6]); nt.links.new(ti.outputs['Color'], mx.inputs[7]); nt.links.new(mx.outputs[2], bs.inputs['Base Color'])
me = bpy.data.meshes.new('capelli_ciocche'); me.from_pydata([G(p) for p in VS], [], FS); me.shade_smooth(); me.materials.append(cm); o = bpy.data.objects.new('capelli_ciocche', me); bpy.context.scene.collection.objects.link(o)
ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); [setattr(ca.data[i], 'color', (*c, 1)) for i, c in enumerate(COL)]; uvl = me.uv_layers.new(name='UVMap'); [setattr(uvl.data[l.index], 'uv', UVS[l.vertex_index]) for l in me.loops]
import bmesh as _bm
bm = _bm.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table()
if bm.faces[0].normal.dot(G(out(sum((VS[i] for i in FS[0]), V(0, 0, 0)) / 4))) < 0: _bm.ops.reverse_faces(bm, faces=bm.faces)      # tutte girate verso fuori
bm.to_mesh(me); bm.free()
# fondo scuro sotto le ciocche
h = fuse('capelli', [cap(hb, 0.012)], 0.006, 2, mat('capelli_fondo', '#ffffff', 0.7, 0.0, vc=True)); paint(h, lambda x, y, z: mix(hexc('#7c5c38'), hexc('#5f452a'), smooth((y - 1.28) / 0.12)))
print('CIOCCHE triangoli', len(FS) * 2)
