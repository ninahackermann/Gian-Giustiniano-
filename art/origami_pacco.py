# Puts the print of the paper cockatiel inside its file of shapes: <folder of the bake> <game/modelli/origami.json>
import sys, os, json, base64, numpy as np, OpenImageIO as oiio
D, F = sys.argv[1:3]; i = oiio.ImageInput.open(os.path.join(D, 'stampa.png')); p = i.read_image(0, 0, 0, 3, oiio.UINT8); i.close(); h, w = p.shape[:2]; assert (p.reshape(-1, 3).max(1) < 8).sum() < 40, 'ci sono macchie nere'
t = os.path.join(D, 'stampa.webp'); s = oiio.ImageSpec(w, h, 3, oiio.UINT8); s.attribute('Compression', 'webp:84'); o = oiio.ImageOutput.create(t); o.open(t, s); o.write_image(np.ascontiguousarray(p)); o.close()
J = json.load(open(os.path.join(D, 'origami.json'))); J = dict(foto=base64.b64encode(open(t, 'rb').read()).decode(), **J); json.dump(J, open(F, 'w'), separators=(',', ':')); print('origami', w, h, 'foto', os.path.getsize(t) // 1024, 'KB, tutto', os.path.getsize(F) // 1024, 'KB')
