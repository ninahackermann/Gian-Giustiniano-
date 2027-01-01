// The soft light and shadow between the pieces of a nest (game/nido_<name>.js), worked out once: for every point of its "fermo" (what never moves; "fuori": what does not move either, but stands on the ground beside it) Blender throws rays all
// round and counts how many meet something near. If the nest has lamps ("lampade": [x, y, z, the direction they shine, whose lamp it is, how wide]), it works out their light too: how much of it reaches
// every point and from whose lamp most of it comes ("luce"), so that the game can switch them on one part at a time. Writes the line `const OMBRE = ...` of game/nido_<name>.js: one byte for each point. To be run again when the shape of the nest changes.
// BPY=<python with bpy> node art/nidi_ombre.js <jazz|citta|faro> <folder with the package of three 0.170> [port]
const { chromium } = require('playwright'), fs = require('fs'), os = require('os'), path = require('path'), http = require('http'), { execFileSync } = require('child_process');
const [,, NOME, TRE, PORTA = 8794] = process.argv, GIOCO = path.join(__dirname, '..', 'game'), TIPI = { '.js': 'application/javascript', '.html': 'text/html', '.json': 'application/json', '.css': 'text/css' };
const RAGGI = `
import sys, base64, json, math, random
import bpy # (it brings mathutils with it)
from mathutils import Vector
from mathutils.bvhtree import BVHTree
D = json.load(open(sys.argv[1])); FAR, N = 2.4, 44; random.seed(5)
V, T = [], []
for k, q in D.items():
    b = len(V); V += [Vector(q['p'][i:i + 3]) for i in range(0, len(q['p']), 3)]; T += [(b + q['i'][i], b + q['i'][i + 1], b + q['i'][i + 2]) for i in range(0, len(q['i']), 3)]
tree = BVHTree.FromPolygons(V, T, epsilon=0.0)
R = []
for i in range(N): # more rays where the light counts more (towards the normal), evenly spread
    u, a = (i + 0.5) / N, i * 2.399963; r = math.sqrt(u); R.append((r * math.cos(a), r * math.sin(a), math.sqrt(1 - u)))
def luce(p, n):
    t = Vector((0, 1, 0)) if abs(n.y) < 0.9 else Vector((1, 0, 0)); x = n.cross(t).normalized(); y = n.cross(x); o = p + n * 0.012; s = 0.0
    g = random.random() * 6.283; cg, sg = math.cos(g), math.sin(g)
    for a, b, c in R:
        d = x * (a * cg - b * sg) + y * (a * sg + b * cg) + n * c; h = tree.ray_cast(o, d, FAR); l = h[3]
        k = 1.0 if l is None else 0.75 * (l / FAR) ** 0.7
        if d.y < -0.05 and l is None: # the ground: it gives back some light, less where it is near
            q = -p.y / d.y; k = 0.55 + 0.35 * min(1.0, max(0.0, q) / 3.0) if q > 0.3 else 0.35
        s += k
    return s / N
S = {}
for nome in ('fermo', 'fuori'):
  if nome not in D: continue
  q = D[nome]; P, M = q['p'], q['n']; out = bytearray(); media = 0
  for i in range(0, len(P), 3):
    p = Vector(P[i:i + 3]); n = Vector(M[i:i + 3]); n = n.normalized() if n.length > 1e-6 else Vector((0, 1, 0)); a = max(luce(p, n), luce(p, -n)); a = max(0.0, min(1.0, (a - 0.06) / 0.88)); media += a; out.append(int(round(a * 255)))
  S[nome] = base64.b64encode(bytes(out)).decode(); print(nome, len(out), 'points, middle', round(media / len(out), 3))
LA = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else []
if LA: # the light of the lamps: from each of them to every point near it, if nothing stands between
  q = D['fermo']; P, M = q['p'], q['n']; q1, q2 = bytearray(), bytearray(); L = [(Vector(l[:3]) + Vector(l[3:6]) * 0.03, Vector(l[3:6]), int(l[6]), l[7]) for l in LA]; tanti = 0
  for i in range(0, len(P), 3):
    p = Vector(P[i:i + 3]); n = Vector(M[i:i + 3]); n = n.normalized() if n.length > 1e-6 else Vector((0, 1, 0)); o = p + n * 0.015; s = {}
    for c, d, k, w in L:
      v = c - o; l = v.length
      if l > 1.7 or l < 1e-4: continue
      v = v / l; a = max(0.0, -v.dot(d)); b = max(0.0, 0.25 + 0.75 * v.dot(n))
      if a * b < 0.01: continue
      h = tree.ray_cast(o, v, l - 0.05)
      if h[3] is not None: continue
      s[k] = s.get(k, 0.0) + w * w * 1.35 * a * b / (l * l + 0.035) * (1 - (l / 1.7) ** 2)
    if s: k = max(s, key=s.get); t = s[k] + 0.6 * (sum(s.values()) - s[k]); q1.append(int(round(255 * (1 - math.exp(-t * 0.9))))); q2.append(k); tanti += t > 0.05
    else: q1.append(0); q2.append(0)
  R3, z = bytearray(), 0 # only the points that get some: how many points further on, how much, from whom
  for i, t in enumerate(q1):
    if t < 4: continue
    while i - z > 255: R3 += bytes((255, 0, 0)); z += 255
    R3 += bytes((i - z, t, q2[i])); z = i
  S['luce'] = base64.b64encode(bytes(R3)).decode(); print('luce', len(L), 'lamps,', tanti, 'points lit')
open(sys.argv[2], 'w').write('export default { ' + ', '.join(k + ': ' + json.dumps(v) for k, v in S.items()) + ' };\\n')
`;
(async () => { const S = http.createServer((q, r) => { const f = path.join(GIOCO, decodeURIComponent(new URL(q.url, 'http://x').pathname)); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TIPI[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); }).listen(+PORTA);
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await (await b.newContext()).newPage(); await p.route(/cdn\.jsdelivr\.net/, r => r.fulfill({ body: fs.readFileSync(path.join(TRE, new URL(r.request().url()).pathname.replace('/npm/three@0.170.0/', ''))), contentType: 'application/javascript' })); p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('http://localhost:' + PORTA + '/index.html'); await p.waitForFunction(() => window.__game, null, { timeout: 120000, polling: 100 });
  const D = await p.evaluate(async nome => { const q = (await import('./nido_' + nome + '.js')).pezzi(), o = {}, f = a => Array.from(a, x => +x.toFixed(4)); for (const k of ['fermo', 'fuori', 'intorno']) if (q[k]) o[k] = { p: f(q[k].p), n: f(q[k].n), i: q[k].i }; if (q.lampade) o.lampade = q.lampade; return o; }, NOME); await b.close(); S.close();
  const T = fs.mkdtempSync(path.join(os.tmpdir(), 'nidi-')), j = path.join(T, 'n.json'), y = path.join(T, 'raggi.py'), out = path.join(T, 'ombre.js'), casa = path.join(GIOCO, `nido_${NOME}.js`); const l = path.join(T, 'l.json'), LA = D.lampade; delete D.lampade; if (LA) fs.writeFileSync(l, JSON.stringify(LA)); fs.writeFileSync(j, JSON.stringify(D)); fs.writeFileSync(y, RAGGI); console.log(execFileSync(process.env.BPY || 'python3', ['-W', 'ignore', y, j, out, ...(LA ? [l] : [])], { encoding: 'utf8' }).trim(), Math.round(fs.statSync(out).size / 1024) + ' KB'); const nuova = fs.readFileSync(out, 'utf8').trim().replace(/^export default /, '').replace(/;$/, ''); fs.writeFileSync(casa, fs.readFileSync(casa, 'utf8').replace(/^const OMBRE = .*$/m, () => `const OMBRE = ${nuova}; // the light and the shade between the pieces, one byte for each point (art/nidi_ombre.js)`)); fs.rmSync(T, { recursive: true }); })();
