"""Small models travel together.

The page of the game may hold 512 files at most, and one file for every single model had nearly filled it. The models of the families below, written one
by one by the Blender scripts as game/modelli/<id>.js, are gathered here in packs: game/modelli/pacco_<name>_<n>.json, one model per line, and the list of
who is where in game/modelli/pacchi.js. loadModel(id) looks there first, so nobody has to know. A pack is plain data and is thrown away once it has been
read, while a module stays in memory for ever.

A model that has just been made (again) in Blender is a file of its own: run

    python art/pacchi.py            (from the root of the project)

and it enters its pack, in the place of the old one. In a pack there are only models that are needed together, or somebody would download things that he
does not see: those asked for one at a time (wagons, karts, gliders) or by more than one course stay on their own.
"""
import json, os, re

M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'game', 'modelli'); PIENO = 1_000_000  # (720 thousand until there was room for more files)
# name of the pack: beginning of the ids, or their list
GRUPPI = [
    ('mongolfiere', r'ori_mongolfiera_'), ('mercato', r'pasta_(banco_[abc]|fioraia|ortolano|pomodoro|treruote)$'), ('pasta', r'pasta_'),
    ('gio_fritto', r'gio_fritto_'), ('gio_rete', r'gio_'),
    ('ori', r'ori_'), ('jazz', r'jazz_'), ('roma', r'roma_'), ('lib', r'lib_'), ('sab', r'sab_'), ('nev', r'nev_'), ('isola', r'isola_'), ('artico', r'artico_'), ('dune', r'dune_'), ('camb', r'camb_')]
SOLI = {'ori_mammut', 'jazz_insegne_volanti', 'jazz_palazzi', 'jazz_tetti'}  # asked for by two courses, or by the name of the file

leggi = lambda p: open(p, encoding='utf-8').read()
corto = lambda x: json.dumps(x, separators=(',', ':'), ensure_ascii=False)
via = lambda n: os.path.join(M, n)
elenco = json.loads(leggi(via('pacchi.js')).split('export default')[1].strip().rstrip(';')) if os.path.exists(via('pacchi.js')) else {}
P = {k: json.loads(leggi(via('pacco_%s.json' % k))) for k in elenco}; casa = {i: k for k, d in P.items() for i in d}; peso = {k: {i: len(corto(x)) for i, x in d.items()} for k, d in P.items()}
nuovi = []
for f in sorted(os.listdir(M)):
    i = f[:-3]; g = next((n for n, r in GRUPPI if re.match(r, i)), None)
    if not f.endswith('.js') or i in SOLI or not g: continue
    s = leggi(via(f)); d = json.loads(s[s.index('export default') + 14:].strip().rstrip(';')); assert d['id'] == i, i; nuovi.append((g, -len(corto(d)), i, d))
for g, n, i, d in sorted(nuovi, key=lambda x: x[:3]):  # the big ones first: they fill the packs better
    k = casa.get(i) or next((k for k in P if k.rsplit('_', 1)[0] == g and sum(peso[k].values()) - n <= PIENO), None)
    if not k: k = '%s_%d' % (g, 1 + sum(q.rsplit('_', 1)[0] == g for q in P)); P[k] = {}; peso[k] = {}
    P[k][i] = d; peso[k][i] = -n
for k, d in P.items(): open(via('pacco_%s.json' % k), 'w', encoding='utf-8', newline='\n').write('{\n' + ',\n'.join('"%s":%s' % (i, corto(x)) for i, x in d.items()) + '\n}\n')
open(via('pacchi.js'), 'w', encoding='utf-8', newline='\n').write('// who travels in which pack (written by art/pacchi.py): do not edit by hand\nexport default {\n' + ',\n'.join('  "%s": "%s"' % (k, ' '.join(d)) for k, d in P.items()) + '\n};\n')
for _, _, i, _ in nuovi: os.remove(via(i + '.js'))
print(len(nuovi), 'modelli messi nei pacchi;', len(P), 'pacchi:', ' '.join('%s %d' % (k, sum(peso[k].values()) // 1000) for k in P))
