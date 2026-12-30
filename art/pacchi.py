"""The small models of a group in one file.

The page online can hold 512 files at most, and the models alone are more than 300. The small ones of a group (the little trees of the island, the vases of
Rome) are always asked for together: here they become one parcel, game/modelli/pacco_<group>.js, and game/modelli/pacchi.js says who is in which parcel.
modelli.js reads that list: whoever asks for a model changes nothing. To be run again after a model of these groups has been made again (the new loose
file takes the place of the old one inside the parcel):

    python art/pacchi.py            (from the root of the project)
"""
import json, os, re

MODELLI = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'game', 'modelli')
GRUPPI = ['isola', 'roma', 'pasta', 'gio']
MASSIMO = 70000  # a bigger model stays by itself
RIGA = re.compile(r'^"([\w]+)":(\{.*\}),?$')


def leggi(p): return open(p, encoding='utf-8', newline='').read().replace('\r\n', '\n')


def scrivi(p, t): open(p, 'w', encoding='utf-8', newline='').write(t)


def fai(g):
    pacco = os.path.join(MODELLI, 'pacco_%s.js' % g); dentro = {}
    if os.path.exists(pacco):
        for r in leggi(pacco).split('\n'):
            m = RIGA.match(r)
            if m: dentro[m.group(1)] = m.group(2)
    prima = len(dentro); sciolti = []
    for f in sorted(os.listdir(MODELLI)):
        if not f.startswith(g + '_') or not f.endswith('.js'): continue
        p = os.path.join(MODELLI, f); nome = f[:-3]; t = leggi(p); i = t.find('export default ')
        corpo = t[i + 15:].strip().rstrip(';') if i >= 0 else ''
        try: ok = json.loads(corpo)['id'] == nome
        except (ValueError, KeyError, TypeError): ok = False  # not a plain model: it stays where it is
        if ok and len(corpo) <= MASSIMO: dentro[nome] = corpo; sciolti.append(p)
        else: dentro.pop(nome, None)  # it has grown: out of the parcel
    if not dentro: return {}
    scrivi(pacco, '// generato da art/pacchi.py: non modificare a mano\nexport default {\n' + ',\n'.join('"%s":%s' % (k, dentro[k]) for k in sorted(dentro)) + '\n};\n')
    for p in sciolti: os.remove(p)
    print('%-8s %3d modelli in un file (%d prima, %d entrati ora), %d KB' % (g, len(dentro), prima, len(sciolti), os.path.getsize(pacco) // 1024))
    return {k: g for k in dentro}


if __name__ == '__main__':
    tutti = {}
    for g in GRUPPI: tutti.update(fai(g))
    scrivi(os.path.join(MODELLI, 'pacchi.js'), '// generato da art/pacchi.py: chi sta in quale pacco\nexport default {\n' + '\n'.join('  %s: [%s],' % (g, ', '.join("'%s'" % k[len(g) + 1:] for k in sorted(tutti) if tutti[k] == g)) for g in GRUPPI) + '\n};\n')
