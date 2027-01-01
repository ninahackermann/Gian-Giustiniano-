# The ball, the goal and the penguins of the snow: the shapes that Blender wrote (neve_forme.json, pinguino.json) and their pictures in the one file the game reads, game/modelli/neve_forme.json.
#   python -I art/neve_pacco.py <folder> <game/modelli/neve_forme.json>
import sys, json, base64, os, zlib
A, OUT = sys.argv[1:3]; leggi = lambda n: json.load(open(os.path.join(A, n))); P = leggi('pinguino.json'); f = lambda n: base64.b64encode(open(os.path.join(A, n + '.webp'), 'rb').read()).decode()
T = dict(forme={**leggi('neve_forme.json'), **P['forme']}, perni=P['perni'], foto=dict(palla=f('palla'), betulla=f('betulla'), rete=f('rete'), pinguino=f('pinguino'), rilievo=f('pinguino_n')))
s = json.dumps(T, separators=(',', ':')).encode(); open(OUT, 'wb').write(s); print('neve_forme', len(s) // 1024, 'KB', len(zlib.compress(s, 6)) // 1024, 'squeezed; pictures', {k: len(v) * 3 // 4096 for k, v in T['foto'].items()})
