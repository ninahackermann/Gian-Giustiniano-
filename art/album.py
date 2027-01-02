"""Le figure che viaggiano sempre insieme stanno una dietro l'altra in un file solo, game/foto/album_<nome>_<n>.webp: la pagina puo' tenere al massimo 512 file.
Ogni figura resta com'era, byte per byte; dove comincia ognuna lo dice la tavola in game/album.js, che questo programma riscrive.
  python -I art/album.py            raccoglie le figure nuove o rifatte (foto/<gruppo>_*.webp) e toglie i file sciolti
  python -I art/album.py --apri     le rimette sciolte, per ritoccarle
Chi legge: daAlbum('villa_sala_l') -> un Blob."""
import sys, os, re, json
G = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'game'); F = os.path.join(G, 'foto'); JS = os.path.join(G, 'album.js'); LIM = 700_000
GRUPPI = [('verme', r'verme_'), ('villa', r'villa_(?!treno|quadri|indizi)'), ('origini', r'(bigbang_foto|fango|vulcano_origini)_', 745_000), ('jazz', r'(facciate_jazz_(?!giorno)|jazz_tetti_|jazz_insegne_volanti|nido_jazz)', 1_000_000), ('citta', r'nido_citta(_n)?\.'), ('prati', r'valle_(suoli_|alberi_foglie)', 1_100_000), ('guglie', r'valle_(mappe_|alberi_abete)', 1_000_000)]   # (villa_treno e villa_quadri le aprono anche altri file)
t = open(JS, encoding='utf-8', newline='').read(); m = re.search(r'/\*tavola\*/(.*?)/\*fine\*/', t, re.S); T = json.loads(m.group(1) or '{}'); D = {}
for n, (k, o, l) in T.items():
    with open(os.path.join(F, 'album_%s.webp' % k), 'rb') as f: f.seek(o); D[n] = f.read(l)
if '--apri' in sys.argv:
    for n, b in D.items(): open(os.path.join(F, n + '.webp'), 'wb').write(b)
    print('sciolte', len(D)); sys.exit()
nuovi = []
for f in sorted(os.listdir(F)):
    if f.endswith('.webp') and not f.startswith('album_') and any(re.match(q[1], f) for q in GRUPPI): D[f[:-5]] = open(os.path.join(F, f), 'rb').read(); nuovi.append(f)
Q = {}
for g, r, *lim in GRUPPI:
    # le piu' grandi per prime, ognuna nel primo album che ha posto
    A = []
    for n in sorted((n for n in D if re.match(r, n + '.webp')), key=lambda n: (-len(D[n]), n)):
        a = next((a for a in A if sum(len(D[x]) for x in a) + len(D[n]) <= (lim or [LIM])[0]), None)
        if a is None: a = []; A.append(a)
        a.append(n)
    for i, a in enumerate(A):
        k = '%s_%d' % (g, i + 1); o = 0
        with open(os.path.join(F, 'album_%s.webp' % k), 'wb') as f:
            for n in a: f.write(D[n]); Q[n] = [k, o, len(D[n])]; o += len(D[n])
        print(k, len(a), 'figure', o)
usati = {'album_%s.webp' % q[0] for q in Q.values()}
for f in os.listdir(F):
    if f.startswith('album_') and f not in usati: os.remove(os.path.join(F, f))
for f in nuovi: os.remove(os.path.join(F, f))
open(JS, 'w', encoding='utf-8', newline='').write(t[:m.start(1)] + json.dumps(dict(sorted(Q.items())), separators=(',', ':')) + t[m.end(1):]); print('raccolte', len(Q), 'nuove', len(nuovi))
