# Bakes the shade of the sweets (Cycles, point by point) and writes them all in one file. blender --background --python dolci.py -- <work folder> <game folder> [names...]
# Every shape is kept in the work folder (<name>.npz): only the ones named are made again; without names, all.
import bpy, sys, os, json, struct, time; A = sys.argv[sys.argv.index('--') + 1:]; LAV, GIOCO, NOMI = A[0], A[1], A[2:]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
from dolci_kit import *; import dolci_pezzi; CAT = dolci_pezzi.CAT; t0 = time.time()
try: import dolci_casa; CAT.update(dolci_casa.CAT)
except ImportError as e: print('senza casa:', e)
os.makedirs(LAV, exist_ok=True); IN_ARIA = {'gelatina', 'ciambella', 'chioma', 'cialdone', 'perla', 'gabbia_su'}; B2 = lambda v: np.stack([v[:, 0], -v[:, 2], v[:, 1]], 1)
def scena(): bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.render.threads_mode = 'FIXED'; sc.render.threads = 5; sc.render.bake.target = 'VERTEX_COLORS'; w = bpy.data.worlds.new('w'); sc.world = w; return sc, w
def mesh(n, V, F): me = bpy.data.meshes.new(n); me.from_pydata(B2(V).tolist(), [], F.tolist()); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); o = bpy.data.objects.new(n, me); bpy.context.scene.collection.objects.link(o); return o
def cuoci(o, tipo, **k): a = o.data.color_attributes.new('q', 'FLOAT_COLOR', 'POINT'); o.data.color_attributes.active_color = a; o.data.color_attributes.render_color_index = 0; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.bake(type=tipo, **k); b = np.empty(len(o.data.vertices) * 4, np.float32); o.data.color_attributes['q'].data.foreach_get('color', b); o.data.color_attributes.remove(o.data.color_attributes['q']); return b.reshape(-1, 4)[:, :3]
def riempi(V, F, C, buio=.13): # points that lie inside another piece see nothing at all: they take the light of their neighbours, or they would stain the skin around them
    q = np.round(V * 500).astype(np.int64); _, i = np.unique(q, axis=0, return_inverse=True); i = i.reshape(-1); n = i.max() + 1; s = np.zeros(n); k = np.zeros(n); np.add.at(s, i, C[:, 0]); np.add.at(k, i, 1); s /= k; noto = s > buio; E = np.unique(np.sort(np.concatenate([i[F[:, [0, 1]]], i[F[:, [1, 2]]], i[F[:, [2, 0]]]]), 1), axis=0)
    for _ in range(9):
        t = np.zeros(n); k = np.zeros(n)
        for a, b in ((0, 1), (1, 0)): w = noto[E[:, a]]; np.add.at(t, E[w, b], s[E[w, a]]); np.add.at(k, E[w, b], 1)
        nuovo = ~noto & (k > 0)
        if not nuovo.any(): break
        s[nuovo] = t[nuovo] / k[nuovo]; noto |= nuovo
    s[~noto] = .5; return s[i][:, None]
def appiana(V, F, C, giri): # the light is evened out between neighbours that share a place
    _, i = np.unique(np.round(V * 200).astype(np.int64), axis=0, return_inverse=True); i = i.reshape(-1); m = i.max() + 1; q = np.zeros((m, 3)); n = np.zeros(m); np.add.at(q, i, C); np.add.at(n, i, 1); q /= n[:, None]; E = np.unique(np.sort(np.concatenate([i[F[:, [0, 1]]], i[F[:, [1, 2]]], i[F[:, [2, 0]]]]), axis=1), axis=0); d = np.bincount(E.ravel(), minlength=m)[:, None] + 1.
    for _ in range(giri): s = q.copy(); np.add.at(s, E[:, 0], q[E[:, 1]]); np.add.at(s, E[:, 1], q[E[:, 0]]); q = .5 * q + .5 * s / d
    return q[i]
for n in NOMI or list(CAT):
    q = CAT[n](); parti = q if isinstance(q, dict) else {'': (q, (0, 0, 0))}; luci = parti.pop('luci', None); D = {}; V, F, U, C, M, K = [], [], [], [], [], []; o = 0
    for i, (p, (pz, piv)) in enumerate(parti.items()): v, f, u, c, m = unisci(pz); N = normali(v, f, pz); D[p] = (len(V), piv); V.append(v + np.array(piv)); F.append(f + o); U.append(u); C.append(c); M.append(m); K.append((N, o, len(v), f)); o += len(v)
    v, f, c, m = np.concatenate(V), np.concatenate(F), np.concatenate(C), np.concatenate(M); sc, w = scena(); alto = np.ptp(v, axis=0).max()
    if not luci:
        ob = mesh('d', v, f); w.light_settings.distance = max(1.2, alto * .30); sc.cycles.samples = 48
        if n not in IN_ARIA: y = max(0., v[:, 1].min()); r = alto * 3; mesh('t', np.array([[-r, y - .01, -r], [r, y - .01, -r], [r, y - .01, r], [-r, y - .01, r]]), np.array([[0, 2, 1], [0, 3, 2]]))
        s = np.clip(riempi(v, f, cuoci(ob, 'AO')[:, :1]) * 1.12, .06, 1); molle = m[:, 1:2]; e = np.array([.62, .86, 1.04]) * (1 - .35 * molle); k = appiana(v, f, np.repeat(s, 3, 1), 1) ** e; k = np.where(m[:, 2:3] > .5, 1, k); c = c * k
    else: c = luci(bpy, sc, w, mesh, cuoci, appiana, v, f, c, m)
    for p, (i, piv) in D.items(): N, o, l, f_ = K[i]; np.savez_compressed(f'{LAV}/{n}{"." + p if p else ""}.npz', v=V[i] - np.array(piv), n=N, u=U[i], c=c[o:o + l], m=m[o:o + l], f=f_, piv=np.array(piv, float))
    print('%5.0fs' % (time.time() - t0), n, 'triangoli', len(f), 'punti', len(v), 'parti', list(D), 'misure', np.ptp(v, axis=0).round(1), flush=True)
# ---- all of them in one file
srgb8 = lambda c: (np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055).clip(0, 1) * 255 + .5).astype('u1'); TAV, buf, o = [], [], 0
def metti(a): # each table starts at a multiple of four
    global o; b = a.tobytes(); b += b'\0' * (-len(b) % 4); buf.append(b); p = o; o += len(b); return p
for fn in sorted(os.listdir(LAV)):
    if not fn.endswith('.npz'): continue
    z = np.load(f'{LAV}/{fn}'); n, _, p = fn[:-4].partition('.'); v, u = z['v'], z['u']; key = np.concatenate([np.round(v * 2000), np.round(z['n'] * 60), np.round(u * 500), np.round(z['c'] * 120), z['m'] * 200], 1).astype(np.int64); _, fi, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); f = inv.reshape(-1)[z['f']]; f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]; assert len(fi) < 65536, n
    v, u = v[fi], u[fi]; a, b, ua, ub = v.min(0), v.max(0), u.min(0), u.max(0); q = lambda x, a, b: np.round((x - a) / np.maximum(b - a, 1e-6) * 65535).astype('<u2'); mm = z['m'][fi]
    TAV.append(dict(n=n, p=p, nv=len(v), ni=int(f.size), a=a.round(4).tolist(), b=b.round(4).tolist(), ua=ua.round(4).tolist(), ub=ub.round(4).tolist(), piv=z['piv'].round(4).tolist(), P=metti(q(v, a, b)), U=metti(q(u, ua, ub)), N=metti(np.concatenate([np.round(z['n'][fi] * 127), np.zeros((len(v), 1))], 1).astype('i1')), C=metti(np.concatenate([srgb8(z['c'][fi]), np.full((len(v), 1), 255, 'u1')], 1)), M=metti(np.concatenate([mm[:, :1], np.round(mm[:, 1:] * 255)], 1).astype('u1')), I=metti(f.astype('<u2'))))
h = json.dumps(TAV, separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4); open(GIOCO + '/modelli/dolci.bin', 'wb').write(struct.pack('<I', len(h)) + h + b''.join(buf)); print('SCRITTO', len(TAV), 'forme', (o + len(h)) // 1024, 'KB', 'triangoli', sum(t['ni'] for t in TAV) // 3)
