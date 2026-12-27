"""Prepara i pezzi dell'isola per il gioco: una raccolta "modello_isola_<nome>" per pezzo, con il suo limite di triangoli.
blender --background --python isola_gioco.py -- isola_dei_pulli.blend pezzi.blend     poi: modelli.py -- game/modelli 1000 pezzi.blend   (li usa game/isola.js)"""
import bpy, sys
SRC, OUT = sys.argv[sys.argv.index('--') + 1:]
BUD = {'palma': 760, 'albero': 620, 'limone': 760, 'arancio': 760, 'cespuglio': 300, 'ibisco': 300, 'margherita': 90, 'ombrellone': 420, 'barca': 900, 'casa': 2200, 'faro': 1800, 'chiosco': 2600, 'tribuna': 5200, 'mongolfiera': 1100, 'calopsita': 4200}
bpy.ops.wm.open_mainfile(filepath=SRC); done = {}
for o in list(bpy.data.objects):
    if o.type == 'MESH': done.setdefault(o.data.name.split('.')[0], o)
for n, o in done.items():
    k = next((k for k in BUD if n.startswith(k)), None)
    if not k: continue
    c = bpy.data.collections.new('modello_isola_' + n); bpy.context.scene.collection.children.link(c); c['triangoli'] = BUD[k]; q = bpy.data.objects.new('pezzo_' + n, o.data); c.objects.link(q); print('PEZZO', n)
bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True)
