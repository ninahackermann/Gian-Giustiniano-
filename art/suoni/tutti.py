# All the sounds in one go: python tutti.py -> game/suoni/*.mp3 + game/suoni/elenco.js
import json, base
from base import *
import acqua, motore, animali, cose, origini, batteria, costa, citta, dolci, arena, deserto, villa_festa, draghetto
for m in (acqua, motore, animali, cose, origini, batteria, costa, citta, dolci, arena, deserto, villa_festa, draghetto):
    for f in m.TUTTI: f()
P = { 'colpi': (80, 'tasto1 tasto2 tasto3 spiga stellina cubo rulletta oggetto lancio uovo colpito carica conto via tocco conferma indietro turbo salto atterra tonfo legno vela tuffo spruzzo cip1 cip2 cip3 trillo richiamo chiacchiera gioia strido festa'),
      # by course, so that nobody downloads the whales to race among the dolphins
      'colpi_mare': (96, 'gabbiano1 gabbiano2 delfino1 delfino2 delfino_clic attraverso goccia1 goccia2 goccia3'),
      'colpi_faro': (96, 'balena1 balena2 pecora1 pecora2 pecora3 cane'),
      'colpi_tempo': (96, 'tuono_vicino tuono_lontano valanga_parte ghiaccio gufo'),
      'colpi_luoghi': (96, 'fischio sbuffo nave campana campanello clacson schianto pietra vetro ferro catena pagina'),
      'colpi_villa': (96, 'strillo rintocco brindisi1 brindisi2 brindisi3 stoviglie porta portone tostapane budino lenzuolo lente indizio'),
      'colpi_origini': (96, 'passo_gigante filo guscio guscio_via nascita'),
      'colpi_batteria': (96, batteria.NOMI),
      'colpi_costa': (96, costa.NOMI), 'colpi_citta': (96, citta.NOMI), 'colpi_dolci': (96, dolci.NOMI), 'colpi_arena': (96, arena.NOMI), 'colpi_deserto': (96, deserto.NOMI), 'colpi_festa': (72, villa_festa.NOMI), 'colpi_drago': (72, draghetto.NOMI) }
for k, (q, L) in P.items(): raccolta(k, L.split(), q)
manca = [k for k in base.COLPI if k not in ELENCO]; assert not manca, manca
# where the first loud sample of each collection is: decoders disagree by a few hundredths of a second
for k, (q, L) in P.items(): x = np.abs(base.COLPI[L.split()[0]]).max(0); ELENCO[k] = dict(p=round(.1 + int(np.argmax(x > .05)) / SR, 5))
open(base.OUT + 'elenco.js', 'w').write('// The list of our sounds, written by art/suoni/tutti.py (all of them are computed there: no recordings). g: it goes round every g seconds; f, a, l: in which collection, from where, how long; p: first sound of a collection\nexport const ELENCO = ' + json.dumps(ELENCO, separators=(',', ':')).replace('"', "'") + ';\n')
print(len(ELENCO), 'suoni,', sum(os.path.getsize(base.OUT + f) for f in os.listdir(base.OUT) if f.endswith('.mp3')) // 1024, 'KB in', sum(f.endswith('.mp3') for f in os.listdir(base.OUT)), 'file')
