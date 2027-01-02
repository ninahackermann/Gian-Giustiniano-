"""Prepara i personaggi per il gioco: pochi triangoli, ossa per braccia/gambe/testa, un modulo .js per personaggio.
blender --background --python gioco.py -- cartella_js personaggio_x.blend ...   (li legge game/personaggi.js)"""
import bpy, sys, os, json, base64, math, tempfile
import numpy as np
from mathutils import Vector
from mathutils.kdtree import KDTree
A = sys.argv[sys.argv.index('--') + 1:]; DST, FILES = A[0], A[1:]
BUDGET = 27000
BONES = ['corpo', 'testa', 'capelli', 'braccioL', 'avambraccioL', 'manoL', 'braccioR', 'avambraccioR', 'manoR', 'cosciaL', 'stincoL', 'piedeL', 'cosciaR', 'stincoR', 'piedeR', 'gonnaL', 'orloL', 'gonnaR', 'orloR', 'occhioL', 'occhioR', 'bocca']
BI = {n: i for i, n in enumerate(BONES)}
S, E, W = np.array([.13, .905, 0]), np.array([.262, .765, -.006]), np.array([.352, .575, .045])
BACK = ('mantello', 'coda', 'ala_', 'faretra', 'freccia', 'arco', 'corda', 'obi', 'sciarpa', 'zaino', 'tubo', 'cappuccio', 'frangia')
SKIRT = ('gonna', 'falda', 'balza', 'kimono_', 'tonaca_', 'stola_gonna', 'tunica_', 'sottogonna', 'orlo', 'bordo_gonna', 'tigratura', 'fascia_coda')
EYES = ('occhio_', 'iride', 'pupilla', 'riflesso', 'ciglia', 'ciglio'); MOUTH = ('bocca', 'denti', 'lingua', 'labb')
sm = lambda t: (lambda t: t * t * (3 - 2 * t))(np.clip(t, 0, 1))
unit = lambda v: v / np.linalg.norm(v)
srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-6) ** (1 / 2.4) - .055)

def weights(n, P):
    w = np.zeros((len(P), len(BONES))); c = (P.min(0) + P.max(0)) / 2; x, y, z = P.T
    if n.startswith(EYES) and c[1] > 1.1 and not n.startswith('occhiali') and not n.startswith('occhialoni'): w[:, BI['occhioL' if c[0] > 0 else 'occhioR']] = 1; return w
    if n.startswith(MOUTH) and c[1] > 1: w[:, BI['bocca']] = 1; return w
    if n.startswith(('bastone', 'cesto_', 'bavero', 'spilla')): w[:, BI['corpo']] = 1; return w      # quello che sta sulla schiena o intorno al collo non segue le braccia, il cestino al fianco non si piega
    if n.startswith('scudo'): w[:, BI['avambraccioL' if c[0] > 0 else 'avambraccioR']] = 1; return w
    if n.startswith('capelli'):
        b = sm((1.10 - y) / .16) * sm((.07 - z) / .10); w[:, BI['capelli']] = b; w[:, BI['testa']] = 1 - b; return w
    if c[1] >= 1.06: w[:, BI['testa']] = 1; return w
    if n.startswith('bacchetta'): w[:, BI['manoL']] = 1; return w
    if n.startswith(BACK): w[:, BI['corpo']] = 1; return w
    sk = n.startswith(SKIRT); L = sm((x + .035) / .07)
    if not sk and P[:, 1].max() > .5:                                  # braccia: spalla, gomito, polso
        q = np.abs(x); lim = np.interp(y, [.5, .6, .7, .8, .9, 1.0], [.265, .24, .20, .165, .13, .13]); a = sm((q - lim + .025) / .06) * (y > .40)
        if n.startswith(('braccio', 'guanto', 'polsino', 'manica_')): a = np.maximum(a, sm((q - .085) / .05))
        if n.startswith('custodia') or n.startswith('marsupio'): a *= 0
        Q = np.stack([q, y, z], 1); lo = sm(((Q - E) @ unit(unit(E - S) + unit(W - E)) + .04) / .08); ha = sm(((Q - W) @ unit(np.array([.16, -1, .25])) + .02) / .035)
        if n.startswith('manica'): ha *= 0
        for s, m in (('L', x > 0), ('R', x <= 0)):
            w[:, BI['mano' + s]] += a * lo * ha * m; w[:, BI['avambraccio' + s]] += a * lo * (1 - ha) * m; w[:, BI['braccio' + s]] += a * (1 - lo) * m
    r = 1 - w.sum(1); g = sm((.57 - y) / .11); k = sm((.335 - y) / .075); f = 0 if sk else sm((.165 - y) / .05)
    for s, m in (('L', L), ('R', 1 - L)):
        w[:, BI[('gonna' if sk else 'coscia') + s]] += r * g * m * (1 - k); w[:, BI[('orlo' if sk else 'stinco') + s]] += r * g * m * k * (1 - f)
        if not sk: w[:, BI['piede' + s]] += r * g * m * k * f
    w[:, 0] += r * (1 - g); return w

def principled(m): return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
def matinfo(m):
    p = principled(m); i = p.inputs; g = lambda k: i[k].default_value; ty = [n.type for n in m.node_tree.nodes]; img = next((n.image for n in m.node_tree.nodes if n.type == 'TEX_IMAGE'), None)
    kind = 'capelli' if m.name.startswith('capelli') else 'sopracciglia' if m.name.startswith('sopracciglia') else 'pelle' if m.name.startswith(('pelle', 'viso')) else ''
    al = round(g('Alpha'), 2)
    return dict(k=kind, r=round(float(g('Roughness')) * 10) / 10 if g('Roughness') > .25 else .2, m=1 if g('Metallic') > .5 else 0, c=1 if g('Coat Weight') > .45 else 0, e=1 if g('Emission Strength') > .1 else 0, a=al), list(g('Base Color'))[:3], ('VERTEX_COLOR' in ty or 'ATTRIBUTE' in ty), img

for F in FILES:
    bpy.ops.wm.open_mainfile(filepath=F); ID = os.path.splitext(os.path.basename(F))[0].split('_', 1)[1]
    col = next(c for c in bpy.data.collections if c.name.startswith('personaggio')); objs = [o for o in col.objects if o.type == 'MESH']; dg = bpy.context.evaluated_depsgraph_get()
    src = []; CONTA = []
    for o in objs:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world)
        # bocca aperta e denti sono foglietti senza spessore: se guardano indietro il gioco non li disegna (davanti e' -y)
        if o.name.startswith(('bocca', 'denti', 'lingua', 'narice')) and sum(p.normal.y * p.area for p in me.polygons) > 0.3 * sum(p.area for p in me.polygons): me.flip_normals()
        if o.name.startswith('lentiggini'):      # la testa semplificata e' appena piu' gonfia: le lentiggini stanno un pelo piu' su
            for v in me.vertices: v.co += (v.co - Vector((0, -.01, 1.27))).normalized() * .0026
        src.append((o.name.split('.')[0], me, sum(len(p.vertices) - 2 for p in me.polygons))); CONTA.append(float(o.get('conta', 1)))      # conta: quanto pesa un pezzo che si vede molto (occhiali, basco, righe)
    want = []; QN, SN = {}, {}      # i pezzi ripetuti (spine, petali, foglie, bottoni) valgono insieme come uno solo: se no i minimi di ognuno mangiano i capelli
    for n, me, t in src: QN[n] = QN.get(n, 0) + 1; SN[n] = SN.get(n, 0) + t
    MINI = lambda n: 4600 if n == 'testa' else 48 if QN[n] < 4 else max(12, min(48, 420 // QN[n]))
    for (n, me, t), cnt in zip(src, CONTA):
        a = SN[n] ** .62 / QN[n] * cnt * (2.6 if n.startswith('capelli') else 1.6 if n.startswith('testa') else 2.2 if n.startswith('braccio') else .8 if n.startswith(EYES + MOUTH) else .45 if n.startswith(('suola', 'riga_suola', 'scarpa', 'laccio')) else 1); want.append(a)
    # quota per oggetto: mai sotto 48 triangoli, poi in proporzione
    lo, hi = 0, 1e4; VISO = 6400 if ID == 'gabri' else 4600; TOT = BUDGET + (7000 if any(n == 'capelli_ciocche' for n, _, _ in src) else 0) + VISO - 4600      # il viso di lui ha piani e spigoli: qualche triangolo in piu'
    for _ in range(50):
        k = (lo + hi) / 2; tot = sum(min(t, t if n == 'capelli_ciocche' else max(VISO if n == 'testa' else MINI(n), a * k)) for a, (n, _, t) in zip(want, src)); lo, hi = (k, hi) if tot < TOT else (lo, k)
    G = {}; pts = {}; info = []; images = []
    for a, (n, me, t) in zip(want, src):
        r = 1 if n == 'capelli_ciocche' else min(1, max(VISO if n == 'testa' else MINI(n), a * lo) / t); N = len(me.vertices); smooth = np.zeros(len(me.polygons), bool); me.polygons.foreach_get('use_smooth', smooth); smooth = smooth.mean() > .5
        kd = None
        if smooth and r < .95:
            kd = KDTree(N); [kd.insert(v.co, i) for i, v in enumerate(me.vertices)]; kd.balance(); vn = np.empty(N * 3); me.vertex_normals.foreach_get('vector', vn); vn = vn.reshape(-1, 3)
        q = me
        if r < .95:
            o = bpy.data.objects.new('t', me); bpy.context.scene.collection.objects.link(o); d = o.modifiers.new('d', 'DECIMATE'); d.ratio = r
            bpy.context.view_layer.update(); q = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
        q.calc_loop_triangles(); m = me.materials[0]; key, base, vc, img = matinfo(m)
        if img: images.append(img) if img not in images else None; key['t'] = images.index(img)
        T = len(q.loop_triangles); lv = np.empty(T * 3, int); ll = np.empty(T * 3, int); q.loop_triangles.foreach_get('vertices', lv); q.loop_triangles.foreach_get('loops', ll)
        co = np.empty(len(q.vertices) * 3); q.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
        if kd: nr = vn[[kd.find(c)[1] for c in co]][lv]
        else: nr = np.empty(len(q.loops) * 3); q.corner_normals.foreach_get('vector', nr); nr = nr.reshape(-1, 3)[ll]
        cc = np.tile(base, (len(lv), 1))
        if vc and 'Col' in q.color_attributes:
            ca = q.color_attributes['Col']; b = np.empty(len(ca.data) * 4); ca.data.foreach_get('color', b); b = b.reshape(-1, 4)[:, :3]; cc = b[lv] if ca.domain == 'POINT' else b[ll]
        if img and n != 'capelli_ciocche': cc = np.ones((len(lv), 3))
        uv = np.zeros((len(lv), 2))
        if img and q.uv_layers: b = np.empty(len(q.loops) * 2); q.uv_layers[0].data.foreach_get('uv', b); uv = b.reshape(-1, 2)[ll]
        P = co[:, [0, 2, 1]] * [1, 1, -1]; nr = nr[:, [0, 2, 1]] * [1, 1, -1]; w = weights(n, P)[lv]
        o4 = np.argsort(-w, 1)[:, :4]; w4 = np.take_along_axis(w, o4, 1); w4 = np.round(w4 / w4.sum(1, keepdims=True) * 255); w4[:, 0] += 255 - w4.sum(1)
        for nm, pre in (('occhioL', EYES), ('occhioR', EYES), ('bocca', MOUTH)):
            if n.startswith(pre) and w[:, BI[nm]].any() and not n.startswith(('ciglia', 'ciglio')): pts.setdefault(nm, []).append(P)
        G.setdefault(json.dumps(key, sort_keys=True), []).append((P[lv], nr, srgb(np.clip(cc, 0, 1)), uv, o4, w4))
    allp = np.concatenate([p[0] for L in G.values() for p in L]); mn, mx = allp.min(0), allp.max(0); V = [[] for _ in range(6)]; idx = []; groups = []; nv = 0; ni = 0
    for k, L in G.items():
        p, nr, c, uv, b, w = (np.concatenate([q[i] for q in L]) for i in range(6))
        rec = np.concatenate([np.round((p - mn) / (mx - mn) * 65535), np.round(nr * 127), np.round(c * 255), np.round(np.clip(uv, 0, 1) * 65535), b, w], 1).astype(np.int32)
        # normali quasi uguali = stesso vertice
        kk = rec.copy(); kk[:, 3:6] //= 6; _, fi, inv = np.unique(kk, axis=0, return_index=True, return_inverse=True); u = rec[fi]; inv = inv.reshape(-1)
        tri = inv.reshape(-1, 3); tri = tri[(tri[:, 0] != tri[:, 1]) & (tri[:, 1] != tri[:, 2]) & (tri[:, 0] != tri[:, 2])]
        d = json.loads(k); d['s'] = ni; d['n'] = tri.size; d['v'] = [nv, len(u)]; groups.append(d); idx.append(tri.ravel() + nv); ni += tri.size; nv += len(u); V[0].append(u)
    u = np.concatenate(V[0]); ix = np.concatenate(idx); assert nv < 65536
    buf = b''.join([u[:, 0:3].astype('<u2').tobytes(), u[:, 9:11].astype('<u2').tobytes(), ix.astype('<u2').tobytes(), u[:, 3:6].astype('i1').tobytes(), u[:, 6:9].astype('u1').tobytes(), u[:, 11:15].astype('u1').tobytes(), u[:, 15:19].astype('u1').tobytes()])
    tx = []
    for im in images:
        f = os.path.join(tempfile.gettempdir(), 'pulli_tx.webp'); c = im.copy(); sc = bpy.context.scene; sc.render.image_settings.file_format = 'WEBP'; sc.render.image_settings.quality = 88; sc.view_settings.view_transform = 'Standard'; c.save_render(f, scene=sc); tx.append('data:image/webp;base64,' + base64.b64encode(open(f, 'rb').read()).decode()); os.remove(f)
    D = dict(id=ID, nv=int(nv), ni=int(ni), min=[round(float(v), 5) for v in mn], max=[round(float(v), 5) for v in mx], bones=BONES, groups=groups, tex=tx, pts={k: [round(float(v), 4) for v in (np.concatenate(p).min(0) + np.concatenate(p).max(0)) / 2] for k, p in pts.items()}, bin=base64.b64encode(buf).decode())
    te = bpy.data.objects.get('testa')
    if te and te.get('archi'): D['archi'] = json.loads(te['archi'])      # occhi chiusi e occhi che ridono
    os.makedirs(DST, exist_ok=True); path = os.path.join(DST, ID + '.js')
    open(path, 'w', encoding='utf-8', newline='\n').write('// generato da blend/script/gioco.py: non modificare a mano\nexport default ' + json.dumps(D, separators=(',', ':')) + ';\n')
    print('RISULTATO', ID, 'triangoli', ni // 3, 'vertici', nv, 'gruppi', len(groups), 'KB', os.path.getsize(path) // 1024, 'punti', D['pts'], flush=True)
