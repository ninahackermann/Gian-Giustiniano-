"""Porta nel gioco kart, calopsite, deltaplani e Roma: un modulo .js per modello, pezzi mobili separati, un gruppo per materiale.
blender --background --python modelli.py -- cartella_js triangoli_max file.blend [file2.blend ...]   (li legge game/modelli.js)
Ogni raccolta "modello_<id>" del .blend diventa <id>.js. Proprieta' lette:
  oggetto  pezzo = nome del pezzo mobile (ruota, ala, pianeta...); il perno e' l'origine dell'oggetto vuoto "perno_<pezzo>" o dell'oggetto
  materiale tinta = '' | 'vernice' | 'muro' | 'luce' | 'finestra' | 'acqua' | 'brilla' (il gioco li tratta in modo speciale)
Colori: attributo 'Col' (piu' varianti: 'Col_<variante>')."""
import bpy, re, sys, os, json, base64, math
import numpy as np
from mathutils import Vector
A = sys.argv[sys.argv.index('--') + 1:]; DST, BUDGET, FILES = A[0], int(A[1]), A[2:]
srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-6) ** (1 / 2.4) - .055)
tris = lambda me: sum(len(p.vertices) - 2 for p in me.polygons)
def matinfo(m):
    p = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); g = lambda k: p.inputs[k].default_value
    return dict(k=m.get('tinta', ''), r=round(float(g('Roughness')), 2), m=round(float(g('Metallic')), 1), c=1 if g('Coat Weight') > .45 else 0, e=round(float(g('Emission Strength')), 1), a=round(float(g('Alpha')), 2)), list(g('Base Color'))[:3], any(n.type in ('VERTEX_COLOR', 'ATTRIBUTE') for n in m.node_tree.nodes)
for F in FILES:
    bpy.ops.wm.open_mainfile(filepath=F); dg = bpy.context.evaluated_depsgraph_get()
    for col in [c for c in bpy.data.collections if c.name.startswith(('modello_', 'kart_'))]:
        ID = col.name[8:] if col.name.startswith('modello_') else col.name; ZK, YK = col.get('zk', 1), col.get('yk', 1); objs = [o for o in col.all_objects if o.type == 'MESH' and o.get('pezzo') != 'scarta']; bud = int(col.get('triangoli', BUDGET)); src = []
        rad = next((o for o in col.all_objects if o.name.endswith('_radice')), None); RI = rad.matrix_world.inverted() if rad else None; W = lambda o: RI @ o.matrix_world if RI else o.matrix_world
        pivots = {re.sub(r'\.\d+$', '', o.name[6:]): W(o).translation.copy() for o in col.all_objects if o.type == 'EMPTY' and o.name.startswith('perno_')}
        for o in objs:
            me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(W(o)); part = o.get('pezzo', '')
            if part and part not in pivots: pivots[part] = W(o).translation.copy()
            src.append((part, me, tris(me), float(o.get('peso', 1))))
        T = sum(s[2] for s in src); lo, hi = 0, 1e5
        for _ in range(50):
            k = (lo + hi) / 2; tot = sum(min(t, max(24, w * t ** .72 * k)) for _, _, t, w in src); lo, hi = (k, hi) if tot < bud else (lo, k)
        VAR = sorted({a.name[4:] for _, me, _, _ in src for a in me.color_attributes if a.name.startswith('Col_')}); G = {}
        for part, me, t, w in src:
            r = min(1, max(24, w * t ** .72 * lo) / max(1, t)); q = me
            if r < .97:
                o = bpy.data.objects.new('t', me); bpy.context.scene.collection.objects.link(o); d = o.modifiers.new('d', 'DECIMATE'); d.ratio = r
                bpy.context.view_layer.update(); q = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
            q.calc_loop_triangles(); n = len(q.loop_triangles); lv = np.empty(n * 3, int); ll = np.empty(n * 3, int); q.loop_triangles.foreach_get('vertices', lv); q.loop_triangles.foreach_get('loops', ll)
            mi = np.empty(n, int); q.loop_triangles.foreach_get('material_index', mi); co = np.empty(len(q.vertices) * 3); q.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
            nr = np.empty(len(q.loops) * 3); q.corner_normals.foreach_get('vector', nr); nr = nr.reshape(-1, 3)[ll]; piv = np.array(pivots.get(part, (0, 0, 0)))
            P = (co - piv)[:, [0, 2, 1]] * [1, 1, -1]; nr = nr[:, [0, 2, 1]] * [1, 1, -1]
            if ZK != 1 and not part: P = (P - [0, .03, 0]) / [1, YK, ZK]; nr = nr * [1, YK, ZK]; nr /= np.maximum(np.linalg.norm(nr, axis=1, keepdims=True), 1e-6)      # i kart nel .blend sono accorciati
            for j, m in enumerate(q.materials):
                s = np.repeat(mi == j, 3)
                if not s.any(): continue
                key, base, vc = matinfo(m); cs = []
                for nm in ['Col'] + ['Col_' + v for v in VAR]:
                    ca = q.color_attributes.get(nm) or (q.color_attributes.get('Col') if vc else None)
                    if vc and ca: b = np.empty(len(ca.data) * 4); ca.data.foreach_get('color', b); b = b.reshape(-1, 4)[:, :3]; cs.append((b[lv] if ca.domain == 'POINT' else b[ll])[s])
                    else: cs.append(np.tile(base, (s.sum(), 1)))
                G.setdefault((part, json.dumps(key, sort_keys=True)), []).append((P[lv][s], nr[s], srgb(np.clip(np.concatenate(cs, 1), 0, 1))))
        allp = np.concatenate([p[0] for L in G.values() for p in L]); mn, mx = allp.min(0), allp.max(0); U = []; IX = []; groups = []; nv = ni = 0
        for (part, k), L in sorted(G.items()):
            p, nr, c = (np.concatenate([q[i] for q in L]) for i in range(3))
            rec = np.concatenate([np.round((p - mn) / np.maximum(mx - mn, 1e-6) * 65535), np.round(nr * 127), np.round(c * 255)], 1).astype(np.int32)
            kk = rec.copy(); kk[:, 3:6] //= 5; _, fi, inv = np.unique(kk, axis=0, return_index=True, return_inverse=True); u = rec[fi]; tri = inv.reshape(-1).reshape(-1, 3)
            tri = tri[(tri[:, 0] != tri[:, 1]) & (tri[:, 1] != tri[:, 2]) & (tri[:, 0] != tri[:, 2])]
            assert len(u) < 65536, (ID, part, len(u)); d = json.loads(k); d.update(p=part, s=ni, n=int(tri.size), v=[nv, len(u)]); groups.append(d); U.append(u); IX.append(tri.ravel()); ni += tri.size; nv += len(u)
        u = np.concatenate(U); buf = u[:, 0:3].astype('<u2').tobytes() + np.concatenate(IX).astype('<u2').tobytes() + u[:, 3:6].astype('i1').tobytes() + u[:, 6:].astype('u1').tobytes()
        piv = {k: [round(float(v), 4) for v in (p.x, p.z if ZK == 1 else (p.z - .03) / YK, -p.y / ZK)] for k, p in pivots.items()}
        D = dict(id=ID, nv=int(nv), ni=int(ni), min=[round(float(v), 5) for v in mn], max=[round(float(v), 5) for v in mx], var=VAR, piv=piv, groups=groups, bin=base64.b64encode(buf).decode())
        os.makedirs(DST, exist_ok=True); path = os.path.join(DST, ID + '.js')
        open(path, 'w', encoding='utf-8', newline='\n').write('// generato da blend/script/modelli.py: non modificare a mano\nexport default ' + json.dumps(D, separators=(',', ':')) + ';\n')
        print('RISULTATO', ID, 'da', T, 'a', ni // 3, 'triangoli, vertici', nv, 'gruppi', len(groups), 'KB', os.path.getsize(path) // 1024, flush=True)
