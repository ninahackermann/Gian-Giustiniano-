# What every course takes from the network, for the counter on the start button ("Scarico la pista... 43%", game/rete.js).
#   python -I art/rete.py FOLDER     reads the rete_<course>.json recorded by whole races (one for each course: what arrived after the menu was ready) and writes game/rete_tavola.js
# The weights are those of the files as they are now, so after changing a picture or a model it is enough to run this again.
import sys, os, json, glob, re
F, G = sys.argv[1], os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'game')
# not waited for: what depends on who is driving, what the menu needs, the sounds
FUORI = re.compile(r'^(personaggi/|suoni/|modelli/(kart_|vagone_|deltaplano_|mirtilla\.|biscotto\.|calopsite_|oggetti\.|ogg_|cubo_vetro\.|pacchi\.)|foto/(tessere_|calopsite_penne_))')
R = {}
for p in glob.glob(os.path.join(F, 'rete_*.json')):
    d = json.load(open(p, encoding='utf-8')); sec = re.search(r'rete_(\d+)', p).group(1)
    if d.get('fase') not in ('finish', 'gioco'): print('  salto', sec, d.get('fase')); continue
    R[int(sec)] = sorted({x['n'].split('?')[0] for x in d['L'] if x['f'] == 'scelta' and '/' in x['n'] and not x['n'].startswith('http') and not FUORI.match(x['n'])} - {''})
def kb(n): return max(1, round(os.path.getsize(os.path.join(G, n)) / 1024))
def oggi(n):  # a picture that has become a webp since the recording
    w = n.rsplit('.', 1)[0] + '.webp'; return n if os.path.isfile(os.path.join(G, n)) else w if os.path.isfile(os.path.join(G, w)) else None
R = {k: {q: kb(q) for q in map(oggi, L) if q} for k, L in R.items()}
comuni = set.intersection(*[set(v) for v in R.values()]) if len(R) > 1 else set()
riga = lambda D: ' '.join(f'{n} {k}' for n, k in D.items())
with open(os.path.join(G, 'rete_tavola.js'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('// Made by art/rete.py: do not edit. The files that every course takes from the network, and their KB\n')
    f.write("const T = {\n" + ''.join(f"  {k}: '{riga({n: w for n, w in v.items() if n not in comuni})}',\n" for k, v in sorted(R.items())) + '};\n')
    first = next(iter(R.values())) if R else {}
    f.write(f"const TUTTE = '{riga({n: first[n] for n in sorted(comuni)})}'; // the same for all of them\n")
    f.write("export const RETE = {}; for (const k in T) { const q = (T[k] + ' ' + TUTTE).trim().split(' '), o = RETE[k] = {}; for (let i = 0; i + 1 < q.length; i += 2) o[q[i]] = +q[i + 1]; }\n")
for k, v in sorted(R.items()): print(k, len(v), 'file', round(sum(v.values()) / 1024, 1), 'MB')
print('comuni', len(comuni), round(sum(first[n] for n in comuni) / 1024, 1), 'MB')
