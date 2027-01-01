# The basalt of the volcano: the shapes that Blender wrote (canne.json) and the plate of the stone (canne.webp, from manto.py) in the one file the game reads, game/modelli/canne.json.
#   python -I art/canne_pacco.py <folder> <game/modelli/canne.json>
import sys, json, base64, os, zlib
A, OUT = sys.argv[1:3]; T = json.load(open(os.path.join(A, 'canne.json'))); T = dict(forme={k: q for k, q in T.items() if k not in ('tappeto', 'fuochi', 'pilastri')}, pilastri=T['pilastri'], tappeto=T['tappeto'], fuochi=T['fuochi'], foto=base64.b64encode(open(os.path.join(A, 'canne.webp'), 'rb').read()).decode())
s = json.dumps(T, separators=(',', ':')).encode(); open(OUT, 'wb').write(s); print('canne', len(s) // 1024, 'KB', len(zlib.compress(s, 6)) // 1024, 'squeezed')
