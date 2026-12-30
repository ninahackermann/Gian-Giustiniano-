# Writes game/semi_tavola.js: which surfaces each course uses, from the start to the nest (game/semi.js makes them ready while the course is being chosen).
# It reads the recordings of a drive through every course, one made as a phone and one as a computer: semi_<course>_t.json, semi_<course>_p.json = { sec, fase, L: [[surface, on what kind of thing, kind of points], ...], fuori: [...], err }
# python art/semi.py <folder of the recordings>          (after a change to a course its drive has to be recorded again; a line that is out of date is simply skipped by the game)
import sys, os, json, glob, collections
D = sys.argv[1]; QUI = os.path.dirname(os.path.abspath(__file__)); R = {}; male = []; fuori = collections.Counter()
b36 = lambda n: (b36(n // 36) if n >= 36 else '') + '0123456789abcdefghijklmnopqrstuvwxyz'[n % 36]
for f in sorted(glob.glob(os.path.join(D, 'semi_*_[tp].json'))):
    d = json.load(open(f, encoding='utf-8')); n = os.path.basename(f)
    if d.get('errore') or d.get('err') or d.get('fase') != 'finish': male.append((n, d.get('fase'), d.get('errore') or d.get('err'))); continue
    R.setdefault(d['sec'], set()).update(tuple(x) for x in d['L'] if len(x) > 2 and '.' in x[2]) # (a thing born without points has nothing to be drawn on)
    for q in d['fuori']: fuori[(d['sec'], q[1].split('<')[0], q[3][:30], q[5])] += 1
if male: print('NON VALIDE:', *male, sep='\n  '); sys.exit(1)
conta = collections.Counter(r[2] for L in R.values() for r in L); FORME = [f for f, _ in conta.most_common()]; F = {f: i for i, f in enumerate(FORME)}
usi = collections.Counter(r for L in R.values() for r in L); ELENCO = sorted(usi, key=lambda r: (-usi[r], r)); E = {r: i for i, r in enumerate(ELENCO)}
j = lambda x: json.dumps(x, separators=(',', ':'), ensure_ascii=False).replace('"', "'")
t = "// written by art/semi.py: which surfaces each course uses, from the start to the nest (surface, on what kind of thing, kind of points)\n"
t += 'export const FORME = ' + j(FORME) + ';\nexport const ELENCO = ' + j([f'{a} {b} {F[c]}' for a, b, c in ELENCO]) + ';\n'
t += 'export const TAVOLA = {\n' + ',\n'.join(f"  {s}: '{' '.join(b36(E[r]) for r in sorted(R[s], key=lambda r: E[r]))}'" for s in sorted(R)) + '\n};\n'
open(os.path.join(QUI, '..', 'game', 'semi_tavola.js'), 'w', encoding='utf-8', newline='\n').write(t)
print('scritto:', len(t) // 1024, 'KB', len(FORME), 'forme', len(ELENCO), 'righe;', ', '.join(f'{s}: {len(R[s])}' for s in sorted(R)))
if fuori: print('fuori dall\'elenco:'); [print('  ', *k) for k in sorted(fuori, key=str)]
