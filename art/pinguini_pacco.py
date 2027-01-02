"""The penguins alone, for the game on the ice (course 208): out of modelli/neve_forme.json (1.1 MB) only what neve_forme.js needs to draw them, with the two pictures at half size. Run from the root: python art/pinguini_pacco.py -> game/modelli/pinguini.json"""
import json, base64, io, os, sys
from PIL import Image
M = os.path.join(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'game'), 'modelli'); d = json.load(open(os.path.join(M, 'neve_forme.json'), encoding='utf-8'))
def meta(s, q): i = Image.open(io.BytesIO(base64.b64decode(s))); i = i.resize((i.width // 2, i.height // 2), Image.LANCZOS); b = io.BytesIO(); i.save(b, 'WEBP', quality=q, method=6); return base64.b64encode(b.getvalue()).decode(), i.size
a, s1 = meta(d['foto']['pinguino'], 86); b, s2 = meta(d['foto']['rilievo'], 90)
o = {'forme': {k: d['forme'][k] for k in ('grande', 'piccola')}, 'perni': d['perni'], 'foto': {'pinguino': a, 'rilievo': b}}; t = json.dumps(o, separators=(',', ':')); open(os.path.join(M, 'pinguini.json'), 'w', encoding='utf-8', newline='\n').write(t); print('pinguini.json', len(t) // 1000, 'KB', s1, s2)
