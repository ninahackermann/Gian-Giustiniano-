# The sounds of every course in a file of their own: whoever races in Rome does not have to download the whole villa for the sake of its dishes.
# tutti.py ends here. Alone (python piste.py) it packs again game/suoni/pista_<course>.mp3 and elenco.js with the sounds kept as numbers in the folder AUD_PROVE: first tutti.py with that folder
# (about five minutes), then, after a change, a single script (python costa.py, always with AUD_PROVE). Which sounds a course needs is written in game/rumori.js, and both the game and this file read it there
import json, re, glob, base
from base import *
GIOCO = os.path.join(QUI, '..', '..', 'game')
Q = 80 # kbit/s. (Written at 32000 samples a second, like the game opens them, 64 would be enough for the notes, but every sharp blow gets a little ghost in front of it: measured, 16 dB louder)
TOUR = 'citta faro isola vulcano deserto neve'.split() # the Gran Tour crosses six of them: one file for all, without repeating anything
SOLI = {'fuoco_su', 'fuoco_1', 'fuoco_2', 'crepitio', 'bancone', 'schiuma', 'spazzola', 'risciacquo', 'soffiante', 'neve_tump', 'boato_pinguini', 'oh_pinguini', 'camino', 'assi', 'guardia_testa', 'guardia_ali', 'guardia_nota', 'uovo_campana', 'geyser_colpo', 'geyser_ricade', 'tubo_sale', 'tubo', 'tubo_esce', 'cigno_coppia', 'cigno_ali', 'fiume_lava', 'zattera_su', 'zattera_tuffo', 'zattera_urto', 'zattera_rompe', 'lago_crepa', 'lago_canto', 'lago_tonfo', 'mammut_voce', 'mammut_passo', 'mammut_bomba', 'mammut_getto', 'verme_sorge', 'verme_scaglia', 'verme_lancio', 'verme_scia', 'verme_sotto', 'verme_esce', 'verme_gnam', 'verme_rutto', 'mietitrice', 'mietitrice_corno', 'libellula', 'voce_sabbia', 'gong', 'mostrino1', 'mostrino2', 'cammello', 'etciu', 'biglia', 'cocco', 'sughero', 'canna', 'crepa1', 'crepa2', 'fune', 'ala_grande', 'campana_nera', 'cascate_verdi', 'pelo_acqua', 'arcobaleno', 'vampa', 'cicale'} # the fireworks are only over the city itself

def servono():
    t = open(os.path.join(GIOCO, 'rumori.js'), encoding='utf-8').read(); B = re.search(r"BASE = '([^']+)'", t)[1].split(); d = t[t.index('const DI = {'):]; d = d[:d.index('\n};')]
    D = {k: v.split() for k, v in re.findall(r"^  (\w+): '([^']+)'", d, re.M)}; D['giro'] = list(dict.fromkeys([n for k in TOUR for n in D[k] if n not in SOLI] + D.get('giro', []))); return B, D

# decoders disagree by a few hundredths of a second on where a file begins: the game finds the first sample louder than half of the loudest of the first 0.4 s, and here is where it should be (rumori.js, ritardo)
def sale(nome, k): x = np.abs(base.COLPI[nome]).max(0)[:N_(.3)]; return int(np.argmax(x > k * x.max()))
def primo(nome): return round(.1 + sale(nome, .5) / SR, 5)
def netto(nome): return sale(nome, .75) - sale(nome, .2) # how sharply a sound begins: the sharpest one goes first in the file, to be found without mistakes

def scrivi():
    p = base.OUT + 'elenco.js'; B, D = servono(); E = dict(ELENCO); mio = lambda k, v: ('g' in v and 'f' not in v and k in SOLITARI) or v.get('f') == 'colpi' or k == 'colpi' # the loops shared by several courses, each in a file of its own, and the common sounds
    if PROVE: # what this run has not made is taken from the folder of the numbers
        g = os.path.join(PROVE, 'giri.json'); G = json.load(open(g)) if os.path.exists(g) else {}; base.GIRI.update({k: v for k, v in G.items() if k not in base.GIRI})
        for f in glob.glob(os.path.join(PROVE, '*.npy')):
            n = os.path.basename(f)[:-4]
            if n not in base.COLPI: x = np.atleast_2d(np.load(f)).astype(float); base.COLPI[n] = con_corsa(x) if n in G else x
    if os.path.exists(p): # (they stay as they are when nobody has made them again)
        s = open(p, encoding='utf-8').read(); i = s.index('ELENCO = ') + 9; V = json.loads(s[i:s.index(';', i)].replace("'", '"')); E = {**{k: v for k, v in V.items() if mio(k, v)}, **E}
    E = {k: v for k, v in E.items() if mio(k, v)}; E['colpi'] = {'p': primo(next(k for k, v in E.items() if v.get('f') == 'colpi'))}; lunghi = {k for k, v in E.items() if 'f' not in v and 'g' in v}; piste = {}; manca = set()
    for k, L in D.items():
        L = [n for n in dict.fromkeys(L) if n not in B and n not in lunghi]; manca |= {n for n in L if n not in base.COLPI}; L = [n for n in L if n in base.COLPI]
        if not L: continue
        capo = min(L, key=netto); L.sort(key=lambda n: n != capo); ELENCO.clear(); raccolta('pista_' + k, L, Q); piste[k] = {'p': primo(L[0]), **{n: [ELENCO[n]['a'], ELENCO[n]['l']] + ([base.GIRI[n]] if n in base.GIRI else []) for n in L}}
    ELENCO.clear(); ELENCO.update(E); assert not manca, 'suoni che nessuno ha fatto: ' + ' '.join(sorted(manca)); T = lambda d: json.dumps(d, separators=(',', ':')).replace('"', "'")
    open(p, 'w', encoding='utf-8').write('// The list of our sounds, written by art/suoni/piste.py (all of them are computed there: no recordings). g: it goes round every g seconds (without f: in a file of its own); f, a, l: in which file, from where, how long; p: first sound of a file\nexport const ELENCO = ' + T(E) + ';\n// the sounds that belong to a course, in suoni/pista_<course>.mp3: from where, how long, and every how many seconds it goes round if it does\nexport const PISTE = {\n' + ',\n'.join(f"  {k}: {T(v)}" for k, v in piste.items()) + ' };\n')
    print(len(E), 'suoni comuni e giri,', sum(len(v) - 1 for v in piste.values()), 'nei file di', len(piste), 'piste')

if __name__ == '__main__': assert PROVE, 'AUD_PROVE: la cartella dei suoni fatti da tutti.py'; scrivi()
