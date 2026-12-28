"""Mette le immagini delle penne in un modulo per il gioco. blender --background --python impacca.py -- cartella uscita.js"""
import bpy, sys, base64, json, os
D, OUT = sys.argv[sys.argv.index('--') + 1:][:2]; sc = bpy.context.scene; sc.view_settings.view_transform = 'Raw'; s = sc.render.image_settings; s.file_format = 'JPEG'; o = {}
for n, m, q in (('atlante', 'BW', 90), ('petto', 'BW', 86), ('petto_n', 'RGB', 90), ('capo', 'BW', 86), ('capo_n', 'RGB', 90)):
    im = bpy.data.images.load(os.path.join(D, n + '.png')); im.colorspace_settings.name = 'Non-Color'; s.color_mode = m; s.quality = q; p = os.path.join(D, n + '.jpg'); im.save_render(p, scene=sc); o[n] = 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
open(OUT, 'w', newline='\n').write('// generato da blend/script/penne.py e impacca.py: non modificare a mano\nexport default ' + json.dumps(o) + ';\n'); print('RISULTATO', os.path.getsize(OUT) // 1024, 'KB')
