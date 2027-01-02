# All the sounds in one go: python tutti.py -> game/suoni/*.mp3 + game/suoni/elenco.js
import json, base
from base import *
import acqua, motore, animali, cose, origini, batteria, costa, citta, dolci, arena, deserto, villa_festa, draghetto, palla_neve, passaggi, ghirlande, capovolta, guardiani, geyser, postina, tubo, villa_cose, fenice, albero, fisarmonica, vassoio, fiume, disgelo, fuga, verme, roma, vivo, cambriano, lago, smeraldo, giganti, nidi, cellula
for m in (acqua, motore, animali, cose, origini, batteria, costa, citta, dolci, arena, deserto, villa_festa, draghetto, palla_neve, passaggi, ghirlande, capovolta, guardiani, geyser, postina, tubo, villa_cose, fenice, albero, fisarmonica, vassoio, fiume, disgelo, fuga, verme, roma, vivo, cambriano, lago, smeraldo, giganti, nidi, cellula):
    for f in m.TUTTI: f()
# the common ones: every course has them
raccolta('colpi', 'tasto1 tasto2 tasto3 spiga stellina cubo rulletta oggetto lancio uovo colpito carica conto via tocco conferma indietro turbo salto atterra varco tonfo legno vela tuffo spruzzo cip1 cip2 cip3 trillo richiamo chiacchiera gioia strido festa motore_basso motore_alto corsa gomme slancio paraurti scatto blop allarme frenesia boing sparge traguardo arrivati'.split(), 80)
import piste; piste.scrivi() # and those of each course, in a file of its own
print(sum(os.path.getsize(base.OUT + f) for f in os.listdir(base.OUT) if f.endswith('.mp3')) // 1024, 'KB in', sum(f.endswith('.mp3') for f in os.listdir(base.OUT)), 'file')
