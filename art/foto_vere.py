"""The pictures of the game as real picture files.

The Blender scripts write their pictures inside the .js modules, as very long text (data:image/...;base64,...). Such a script looks like hidden code to
an antivirus (on 30 December 2026 Windows Defender took modelli/facciate_jazz.js, five plain pictures, for a trojan), weighs a third more and has to be
read whole before the page can go on. This tool moves every big picture to game/foto/ and leaves its address in the module: whoever uses it changes
nothing, because an address and a data: text are the same thing for an <img>. To be run again after a module has been made again:

    python art/foto_vere.py            (from the root of the project)
"""
import base64, os, re, subprocess, sys

RADICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); GIOCO = os.path.join(RADICE, 'game'); FOTO = os.path.join(GIOCO, 'foto')
MINIMO = 60000  # shorter ones (icons, the drawing on a T-shirt) stay where they are
EST = {'jpeg': 'jpg', 'png': 'png', 'webp': 'webp'}
DATO = re.compile(r'(["\'])data:image/(jpeg|png|webp);base64,([A-Za-z0-9+/=]+)\1')
FOGLIO = re.compile(r"url\(data:image/(jpeg|png|webp);base64,([A-Za-z0-9+/=]+)\)")  # inside the text of a style sheet, between single quotes
CHIAVE = re.compile(r'["\']?(\w+)["\']?\s*:\s*$')


def testo(p):
    try: return open(p, encoding='utf-8', newline='').read()
    except OSError: return subprocess.run(['git', '-C', RADICE, 'show', 'HEAD:' + os.path.relpath(p, RADICE).replace('\\', '/')], capture_output=True, check=True).stdout.decode('utf-8')


def fai(p):
    t = testo(p); nome = os.path.splitext(os.path.basename(p))[0]; su = '../foto/' if os.path.basename(os.path.dirname(p)) != 'game' else './foto/'; fatti = []
    def cambia(m):
        if len(m.group(3)) < MINIMO: return m.group(0)
        k = CHIAVE.search(t[max(0, m.start() - 40):m.start()]); k = k.group(1) if k and k.group(1) not in ('src', 'img') else ''
        f = nome + ('_' + k if k else '') + '.' + EST[m.group(2)]; b = base64.b64decode(m.group(3)); assert f not in [x[0] for x in fatti], f
        open(os.path.join(FOTO, f), 'wb').write(b); fatti.append((f, len(b))); return "U('%s')" % f
    def stile(m):
        if len(m.group(2)) < MINIMO: return m.group(0)
        f = '%s_%d.%s' % (nome, len(fatti) + 1, EST[m.group(1)]); b = base64.b64decode(m.group(2)); open(os.path.join(FOTO, f), 'wb').write(b); fatti.append((f, len(b))); return "url(' + U('%s') + ')" % f
    n = FOGLIO.sub(stile, DATO.sub(cambia, t))
    if not fatti: return
    r = n.split('\n'); i = 0
    while r[i].startswith('//'): i += 1
    if 'const U = n => new URL(' not in n: r.insert(i, "const U = n => new URL('%s' + n, import.meta.url).href; // the pictures are real files (art/foto_vere.py)" % su)
    open(p, 'w', encoding='utf-8', newline='').write('\n'.join(r)); print('%-34s %3d immagini, %8d byte' % (os.path.relpath(p, GIOCO), len(fatti), sum(x[1] for x in fatti)))


if __name__ == '__main__':
    os.makedirs(FOTO, exist_ok=True); tutti = sys.argv[1:]
    if not tutti:
        e = subprocess.run(['git', '-C', RADICE, 'ls-files', '-z', 'game'], capture_output=True, check=True).stdout.decode('utf-8').split('\0'); tutti = [os.path.join(RADICE, x) for x in e if x.endswith('.js')]
    for p in tutti: fai(os.path.normpath(p))
