# Two pictures and a shape that always travel together become one file: the artifact page holds 512 files at most. The colour and the relief of every thing baked in the
# oven (nests, old books, paper castle, little dragon) go inside modelli/<name>.json as text (key «foto»: [colour, relief]); nido_cotto.js `cotta(name)` opens them.
#   "$PY" -I art/unisci_foto.py [names...]      puts inside what lies loose in game/foto (<name>.webp, <name>_n.webp) and deletes it there
#   "$PY" -I art/unisci_foto.py --apri names... takes them out again
# After a new bake: copy the two pictures and the JSON into game/ as always, then run it again. It also corrects the weights in rete_tavola.js.
import base64, json, os, re, sys
QUI = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'game')
NOMI = 'nido_capovolta nido_deserto nido_dolci nido_isola nido_libro nido_neve nido_roma nido_villa nido_vulcano castello draghetto scrivania tavolo'.split()
apri = '--apri' in sys.argv; nomi = [a for a in sys.argv[1:] if not a.startswith('--')] or NOMI
pesi = {}
for n in nomi:
    pj = f'{QUI}/modelli/{n}.json'; t = open(pj, encoding='utf-8').read(); P = [f'{QUI}/foto/{n}.webp', f'{QUI}/foto/{n}_n.webp']; m = re.match(r'\{"foto":\["([^"]*)","([^"]*)"\],', t)
    if apri:
        if not m: print(n, 'gia sciolto'); continue
        for p, s in zip(P, m.groups()): open(p, 'wb').write(base64.b64decode(s))
        open(pj, 'w', encoding='utf-8', newline='').write('{' + t[m.end():]); print(n, 'sciolto'); continue
    if not all(os.path.exists(p) for p in P): print(n, 'niente da unire' if m else 'MANCANO LE FOTO'); continue
    if m: t = '{' + t[m.end():]
    F = [base64.b64encode(open(p, 'rb').read()).decode() for p in P]; assert t[0] == '{' and '"foto"' not in t[:200]
    t = '{"foto":["%s","%s"],%s' % (*F, t[1:]); json.loads(t); open(pj, 'w', encoding='utf-8', newline='').write(t)
    for p in P: os.remove(p)
    pesi[n] = round(os.path.getsize(pj) / 1024); print(n, 'unito', pesi[n], 'KB')
# the rows of the net: the two pictures away, the new weight of the shape
p = f'{QUI}/rete_tavola.js'; t = open(p, encoding='utf-8', newline='').read()
for n, kb in pesi.items():
    t = re.sub(rf'foto/{n}(_n)?\.webp \d+ ?', '', t); t, q = re.subn(rf'(modelli/{n}\.json) \d+', rf'\1 {kb}', t); print(n, 'righe', q)
t = re.sub(r"(?m)^(  \d+: '.*\S) +'(,?)(\r?)$", r"\1'\2\3", t) # only inside the rows of the table: the code under it has spaces of its own
if pesi: open(p, 'w', encoding='utf-8', newline='').write(t)
