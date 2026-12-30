# The pictures of the game made lighter to download, for whoever has a weak connection: python art/magro.py
# Each one is written again as webp, from the file it had before (never twice from the same light copy: look at the commit where it was born).
# name before, name after, quality, size (None: the same)
import os, sys, io
from PIL import Image
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'game', 'foto')
L = [('cubo_calopsita.webp', 'cubo_calopsita.webp', 72, None), ('roccia_vera.jpg', 'roccia_vera.webp', 72, None),
     ('famiglia_nor.webp', 'famiglia_nor.webp', 74, (1536, 768)), ('famiglia_col.webp', 'famiglia_col.webp', 78, None)] + \
    [('calopsite_penne_%s.jpg' % n, 'calopsite_penne_%s.webp' % n, 80, None) for n in ('atlante', 'petto', 'petto_n', 'capo', 'capo_n')]
if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else F; tot = [0, 0]
    for a, b, q, s in L:
        p = os.path.join(F, a)
        if not os.path.exists(p): print('manca', a); continue
        im = Image.open(p); im.load(); k0 = os.path.getsize(p); im = im.resize(s, Image.LANCZOS) if s else im
        if im.mode == 'L': im = im.convert('RGB')
        m = io.BytesIO(); im.save(m, 'WEBP', quality=q, method=6, **({'alpha_quality': 80} if im.mode == 'RGBA' else {})); open(os.path.join(out, b), 'wb').write(m.getvalue())
        tot[0] += k0; tot[1] += len(m.getvalue()); print('%-32s %5d K -> %4d K' % (b, k0 // 1024, len(m.getvalue()) // 1024))
    print('in tutto %d K -> %d K' % (tot[0] // 1024, tot[1] // 1024))
