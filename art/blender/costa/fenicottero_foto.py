# The flamingos of the lagoon (game/fenicotteri.js), the pictures: an open wing seen from above and two loose plumes of the back, on one sheet, foto/fenicotteri.webp
#   python fenicottero_foto.py [samples]        (needs bpy, numpy, cv2, pillow)
import bpy, math, sys, os, random
import numpy as np, cv2
from mathutils import Vector
from PIL import Image
QUI = os.path.dirname(os.path.abspath(__file__)); CAMP = int(sys.argv[1]) if len(sys.argv) > 1 else 96; TMP = os.environ.get('TMPDIR', '/tmp')
src = open(os.path.join(QUI, '..', 'faro', 'soffioni.py')).read(); exec(src[src.index('def scena('):src.index('PELO = lambda')]) # the studio of the dandelions: scena, materia, fili, tela, scatta
C, S, PI = math.cos, math.sin, math.pi; R = random.Random(7); rn = np.random.default_rng(3)

# ---- one feather, painted: how light each point is, and where it is open. u across (-1..1), v along (0 root, 1 tip) ----
def vana(nome, tagli, sfrangia, punta):
    H, W = 640, 128; v, u = np.meshgrid((np.arange(H) + .5) / H, (np.arange(W) + .5) / W * 2 - 1, indexing='ij'); a = np.abs(u); q = v * 6 - .55 * a - .0 # along the barbs
    def rumore(x, f, s): g = np.random.default_rng(s).normal(0, 1, 4096); i = np.floor(x * f).astype(int); t = x * f - i; t = t * t * (3 - 2 * t); return g[(i + 900) % 4096] * (1 - t) + g[(i + 901) % 4096] * t
    d = .93 + .045 * rumore(q, 34, 1) + .035 * rumore(q, 90, 2) + .05 * rumore(q, 7, 4) * (.3 + a); d = np.where(a < .030, 1.10, d) * (1 - .10 * np.exp(-((a - .05) / .03)**2))
    larg = np.clip(v / .10, 0, 1)**.55 * (1 - np.clip((v - punta) / (1 - punta), 0, 1)**2.1)**.55; bordo = larg * (1 - sfrangia * (.5 + .5 * rumore(q, 60, 5)).clip(0, 1)); al = np.clip((bordo - a) * W / 2.2, 0, 1); al = np.maximum(al, (a < .032) * (v < .97))
    for k in range(tagli): # little splits, open towards the edge
        q0 = rn.uniform(1.2, 5.6); lato = rn.choice((-1, 1)); fondo = rn.uniform(.25, .7); ap = rn.uniform(.02, .06); w = np.clip((a - fondo) / (1 - fondo), 0, 1) * ap; al *= 1 - ((np.abs(q - q0) < w) & (u * lato > 0) & (a > fondo))
    im = bpy.data.images.new(nome, W, H, alpha=True, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(np.dstack([d, d, d, al])[::-1].astype(np.float32).ravel()); im.pack(); return im

def piumaM(nome, c0, c1, im, passa=.18): # colour from the root (c0) to the tip (c1)
    m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; n, l = t.nodes, t.links; b = n['Principled BSDF']; b.inputs['Roughness'].default_value = .62; b.inputs['Specular IOR Level'].default_value = .22
    uv = n.new('ShaderNodeUVMap'); ti = n.new('ShaderNodeTexImage'); ti.image = im; ti.extension = 'EXTEND'; l.new(uv.outputs[0], ti.inputs[0]); se = n.new('ShaderNodeSeparateXYZ'); l.new(uv.outputs[0], se.inputs[0])
    ra = n.new('ShaderNodeMix'); ra.data_type = 'RGBA'; ra.inputs[6].default_value = (*c0, 1); ra.inputs[7].default_value = (*c1, 1); l.new(se.outputs[1], ra.inputs[0]); oi = n.new('ShaderNodeObjectInfo'); mu = n.new('ShaderNodeMix'); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs[0].default_value = 1; l.new(ra.outputs[2], mu.inputs[6]); l.new(ti.outputs[0], mu.inputs[7])
    hs = n.new('ShaderNodeHueSaturation'); mr = n.new('ShaderNodeMapRange'); l.new(oi.outputs['Random'], mr.inputs[0]); mr.inputs[3].default_value = .86; mr.inputs[4].default_value = 1.14; l.new(mr.outputs[0], hs.inputs['Value']); l.new(mu.outputs[2], hs.inputs['Color']); l.new(hs.outputs[0], b.inputs['Base Color'])
    bu = n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .30; bu.inputs['Distance'].default_value = .02; l.new(ti.outputs[0], bu.inputs['Height']); l.new(bu.outputs[0], b.inputs['Normal'])
    tr = n.new('ShaderNodeBsdfTranslucent'); l.new(hs.outputs[0], tr.inputs[0]); mi = n.new('ShaderNodeMixShader'); mi.inputs[0].default_value = passa; l.new(b.outputs[0], mi.inputs[1]); l.new(tr.outputs[0], mi.inputs[2]); tp = n.new('ShaderNodeBsdfTransparent'); m2 = n.new('ShaderNodeMixShader'); l.new(ti.outputs[1], m2.inputs[0]); l.new(tp.outputs[0], m2.inputs[1]); l.new(mi.outputs[0], m2.inputs[2]); l.new(m2.outputs[0], n['Material Output'].inputs[0]); return m

def penna(p, ang, L, w, z, mat, su=.03, curva=0., asim=0.): # laid on the plane: p its root, ang where it points
    V, F, U = [], [], []; n, m = 12, 4
    for j in range(n + 1):
        t = j / n; a = ang + curva * t * t; x = p[0] + C(ang + curva * t * .5) * L * t; y = p[1] + S(ang + curva * t * .5) * L * t
        for i in range(m + 1): e = i / m * 2 - 1; o = (e + asim * (1 - e * e)) * w / 2; V.append((x - S(a) * o, y + C(a) * o, z + su * t - .055 * w * e * e * 2 + .02 * t * t)); U.append((e * .5 + .5, t))
    for j in range(n):
        for i in range(m): b = j * (m + 1) + i; F.append((b, b + 1, b + m + 2, b + m + 1))
    o = tela(V, F, mat); l = o.data.uv_layers.new(name='UVMap'); [setattr(l.data[k], 'uv', U[o.data.loops[k].vertex_index]) for k in range(len(o.data.loops))]; return o

lin = lambda h: tuple(((h >> s & 255) / 255)**2.2 for s in (16, 8, 0)); mix = lambda a, b, t: tuple(x * (1 - t) + y * t for x, y in zip(a, b))
PX, LARGA = 1024, 8.0; ALTA = 3.75; HP = int(PX * ALTA / LARGA)
def ala():
    s = scena(PX, HP, LARGA, (LARGA / 2 - .04, 1.06 - ALTA / 2, 0), (LARGA / 2 - .04, 1.06 - ALTA / 2, 20), 2.3, .95); L = bpy.data.objects['sole']; L.rotation_euler = (math.radians(-34), math.radians(-14), 0); L.data.angle = .35 # light from the front of the wing: every row of feathers casts its little shadow on the next
    V1, V2, V3 = vana('remiganti', 3, .03, .80), vana('copritrici', 2, .05, .62), vana('piccole', 1, .08, .45)
    NERO = piumaM('nero', (.030, .026, .028), (.018, .015, .018), V1, .02); CORG = piumaM('corallo', lin(0xe8604c), lin(0xf08a74), V2); CORS = piumaM('corallo scuro', lin(0xdf5344), lin(0xf07a66), V2); ROSA = piumaM('rosa', lin(0xf0907e), lin(0xf7b4a4), V3); ROSC = piumaM('rosa chiaro', lin(0xf4a594), lin(0xfac6b8), V3); TERZ = piumaM('terziarie', lin(0xee8472), lin(0xf8b6a6), V2)
    gom, pol, man = (1.15, -.42), (3.45, .42), (5.05, .20); L2 = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t); rad = math.radians
    for i in range(11): t = i / 10; penna(L2(pol, man, t), rad(-74 + 62 * t**1.15), 2.55 + .55 * S(PI * (.25 + .55 * t)), .44 - .08 * t, -.60 + .012 * i, NERO, curva=.10 * (1 - t), asim=.12)
    for i in range(16): t = i / 15; penna(L2(gom, pol, t), rad(-97 + 22 * t), 2.05 + .10 * S(PI * t) + R.uniform(-.04, .04), .46, -.42 - .010 * i, NERO, curva=.05)
    for i in range(7): t = i / 6; penna(L2((.02, .05), gom, t), rad(-104 + 9 * t), 2.35 - .22 * t, .50, -.34 - .006 * i, TERZ)
    for i in range(12): t = i / 11; penna(L2((3.35, .45), man, t), rad(-72 + 56 * t), 1.02 - .22 * t, .34, -.24 + .006 * i, CORS) # over the primaries
    for i in range(22): t = i / 21; penna(L2((.05, .12), pol, t) if t > .3 else (L2((.02, .05), gom, t / .3 * .95)), rad(-98 + 22 * t), 1.18 + R.uniform(-.05, .05), .38, -.16 - .004 * i, CORG)
    for r, (n, l, w, dz, dy, M_) in enumerate(((26, .84, .33, -.02, .20, CORS), (30, .64, .30, .06, .38, CORG), (34, .50, .26, .13, .54, CORS), (38, .40, .23, .19, .67, CORG), (42, .33, .20, .24, .79, ROSA), (46, .27, .18, .28, .89, ROSA), (50, .22, .16, .31, .97, ROSC), (54, .18, .15, .33, 1.03, ROSC))):
        for i in range(n):
            t = (i + .5 * (r % 2)) / n; x = .0 + 3.62 * t; ya = (-.42 * S(PI * min(1, x / 2.3)) + .10 + .36 * max(0, (x - 2.3) / 1.2)); yb = .55 + .42 * S(PI * min(1, .22 + .62 * x / 3.6)); y = ya + (yb - ya) * min(1, dy + .06); penna((x + R.uniform(-.03, .03) * (r > 1), y + R.uniform(-.035, .035) * (r > 0)), rad(-98 + 30 * t + 2.4 * r + R.uniform(-5, 5) * (1 + .35 * r)), l * R.uniform(.88, 1.12), w * R.uniform(.92, 1.1), dz - .0016 * i + R.uniform(0, .012), M_ if R.random() < .72 or not r else R.choice((CORG, ROSA, ROSC)), su=-.05)
    for r, (n, l, dy, dz) in enumerate(((12, .62, .14, .02), (13, .46, .27, .10), (15, .34, .38, .17), (17, .26, .46, .22), (20, .19, .52, .26))): # the hand
        for i in range(n): t = i / (n - 1); p = L2((3.40, .44 + dy), (5.14, .20 + dy * .55), t); penna((p[0] + R.uniform(-.02, .02), p[1] + R.uniform(-.02, .02) * (r > 0)), rad(-68 + 52 * t + R.uniform(-6, 6)), l * R.uniform(.9, 1.1), .27 - .025 * r, dz + .003 * i, (CORS, CORG, CORS, ROSA, ROSC)[r], su=-.05)
    return scatta('ala')

def piuma_lunga(seme, storta): # a loose plume of the back: thin barbs that part towards the tip
    r = random.Random(seme); scena(800, 176, 8.0, (3.98, 0, 0), (3.98, 0, 20), 2.6, 1.0); a_, b_ = lin(0xf08d7a), lin(0xfbd2c6); O = []
    asse = lambda t: Vector((7.55 * t, storta * (S(PI * t * .9) * .30 - .14), .15 * S(PI * t)))
    ma = [materia('b%d_%d' % (seme, k), mix(a_, b_, k / 5), .55, .35, mix(a_, b_, min(1, k / 5 + .25))) for k in range(6)]; L = [[] for _ in ma]
    for i in range(330):
        t = .02 + .97 * (i // 2) / 165 + r.uniform(-.003, .003); lato = 1 if i % 2 else -1; w = .56 * min(1, (t / .16)**.7) * (1 - max(0, (t - .45) / .55)**1.7)**.8 * r.uniform(.72, 1.04) + .05; p = asse(t); d = (asse(min(1, t + .01)) - asse(t - .01)).normalized(); la = Vector((-d.y, d.x, 0)) * lato; P = []; bu = r.uniform(-.10, .10); ln = w * r.uniform(1.5, 1.75)
        for j in range(6): q = j / 5; e = .95 - .45 * q + bu * q; P.append(p + (d * C(e) * -1 * -1 + la * S(e)) * ln * q * (1 - .12 * q) + Vector((0, 0, .06 * q + r.uniform(-.01, .01))))
        L[min(5, int(t * 6 + r.uniform(-.4, .4)) if t * 6 > .5 else 0)].append((P, [1, 1, .95, .85, .7, .35]))
    for m, l in zip(ma, L): fili(l, m, .034, 3) if l else None
    fili([([asse(j / 24) for j in range(25)], [1.6 - 1.2 * j / 24 for j in range(25)])], materia('rachide%d' % seme, lin(0xfde3da), .45, .2), .035); return scatta('piuma%d' % seme)

if __name__ == '__main__':
    F = np.zeros((1024, 1024, 4), np.float32); F[..., :3] = (.93, .55, .48); A = ala(); F[0:HP, 0:PX] = A
    for k, (seme, st) in enumerate(((5, 1), (9, -1))): F[500 + k * 186:500 + k * 186 + 176, 8:808] = piuma_lunga(seme, st)
    F[900:1024, 900:1024] = 1.; F = cv2.resize(F, (512, 512), interpolation=cv2.INTER_AREA); al = F[..., 3]; F[..., 3] = np.clip(al, 0, 1); Image.fromarray((np.clip(F, 0, 1) * 255 + .5).astype(np.uint8)).save(os.path.join(TMP, 'fenicotteri.png'))
    f = os.path.join(QUI, '..', '..', '..', 'game', 'foto', 'fenicotteri.webp'); Image.fromarray((np.clip(F, 0, 1) * 255 + .5).astype(np.uint8)).save(f, quality=88, alpha_quality=92, method=6, exact=True); print(os.path.getsize(f) // 1024, 'KB')
