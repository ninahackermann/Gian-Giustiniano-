"""I petali, le foglie, il rametto di salice, la felce, il muschio e la piuma di pavone del nido della Costa: un foglio solo, disegnato pelo per pelo.
python nido_foto.py [uscita.webp]   -> game/foto/nido_costa.webp (1024 x 1024, con la trasparenza). Le caselle sono in CAS (le stesse di nido_costa.js)."""
import sys, os, math, numpy as np, cv2
from PIL import Image
Q = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else Q + '/../../../game/foto/nido_costa.webp'
S = 3; R = np.random.default_rng(5)
CAS = {'ibisco': (0, 0, 320, 320), 'frangi': (320, 0, 224, 320), 'bouga': (544, 0, 224, 256), 'cuore': (768, 0, 256, 320), 'salice': (0, 320, 96, 384), 'ramo': (96, 320, 256, 512), 'piuma': (352, 320, 256, 704), 'muschio': (608, 320, 256, 224), 'felce': (864, 320, 160, 512), 'ciuffo': (608, 544, 256, 256)}
F = np.zeros((1024, 1024, 4), np.float32)
hexc = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def rum(w, h, px, py, seme, ott=4):  # rumore morbido, px e py macchie sui lati
    g = np.random.default_rng(seme); o = np.zeros((h, w), np.float32); k = 1.0; t = 0
    for i in range(ott): a = g.random((max(2, int(py * 2 ** i) + 2), max(2, int(px * 2 ** i) + 2))).astype(np.float32); o += k * cv2.resize(a, (w, h), interpolation=cv2.INTER_CUBIC); t += k; k *= .55
    return np.clip(o / t, 0, 1)
mesc = lambda a, b, k: a * (1 - k[..., None]) + b * k[..., None]
def posa(nome, C, A):  # C, A a grandezza S: si rimpicciolisce e si mette nella sua casella; il colore esce un poco dal bordo, cosi' non resta l'orlo scuro
    x, y, w, h = CAS[nome]; A = np.clip(A, 0, 1).astype(np.float32); P = C.astype(np.float32) * A[..., None]; a = cv2.resize(A, (w, h), interpolation=cv2.INTER_AREA); p = cv2.resize(P, (w, h), interpolation=cv2.INTER_AREA); c = p / np.maximum(a, 1e-4)[..., None]
    q, m = p.copy(), a.copy()
    for k in (3, 7, 15, 31, 63): qb, mb = cv2.blur(q, (k, k)), cv2.blur(m, (k, k)); v = a < .02; c[v & (mb > 1e-4)] = (qb / np.maximum(mb, 1e-4)[..., None])[v & (mb > 1e-4)] if k == 3 else np.where((np.abs(c).sum(-1) < 1e-3)[..., None], qb / np.maximum(mb, 1e-4)[..., None], c)[v & (mb > 1e-4)]
    F[y:y + h, x:x + w, :3] = np.clip(c, 0, 1); F[y:y + h, x:x + w, 3] = a
def tela(nome): x, y, w, h = CAS[nome]; W, H = w * S, h * S; Y, X = np.mgrid[0:H, 0:W].astype(np.float32); return W, H, (X + .5) / W * 2 - 1, 1 - (Y + .5) / H  # u da -1 a 1, v dal basso (attaccatura) all'alto (punta)

# ---------- i petali ----------
def petalo(nome, larga, base, mezzo, orlo, gola, nv, seme, arriccia=.03, punta=0.0, macchia=0.0):
    W, H, U, V_ = tela(nome); n = rum(W, H, 3, 3, seme); f = rum(W, H, 60, 3, seme + 1, 3); g = rum(W, H, 9, 9, seme + 2)
    v = np.clip((V_ - .02) / .95, 0, 1); w = larga(v) * .97 + arriccia * (rum(W, H, 1, 7, seme + 3, 2) - .5) * ss(.35, .8, v); u = U / np.maximum(w, 1e-3); bordo = (V_ - .02) / .95
    lim = 1 - punta * np.abs(U) ** 1.7 + arriccia * .95 * (rum(W, H, 6, 1, seme + 4, 2) - .5); A = ss(1.0, .975, np.abs(u)) * ss(lim, lim - .012, bordo) * ss(0, .012, bordo)
    C = mesc(np.broadcast_to(base, (H, W, 3)).copy(), mezzo, ss(.10, .55, v)); C = mesc(C, orlo, ss(.55, 1.0, v + .10 * (n - .5)) * .85); C = mesc(C, orlo, ss(.72, 1.0, np.abs(u)) * .45)
    ven = np.zeros((H, W), np.float32)  # le vene a ventaglio, che si dividono verso l'orlo
    for k in range(nv): c = -1 + (k + .5) * 2 / nv; c2 = u - c * (1 - .10 * (1 - v)) - .035 * np.sin(v * 7 + k * 1.7) * v; ven = np.maximum(ven, np.exp(-(c2 / (.020 * (1.15 - .75 * v))) ** 2) * ss(1.02, .62 + .3 * ((k * .618) % 1), v))
    for k in range(nv * 2): c = -1 + (k + .5) / nv; c2 = u - c - .05 * (v - .5) * (1 if k % 2 else -1); ven = np.maximum(ven, .55 * np.exp(-(c2 / .013) ** 2) * ss(.42, .60, v) * ss(1.0, .85, v))
    C = mesc(C, gola, ss(.34, .02, v - .10 * np.abs(u) + .10 * (n - .5)) * .95); C = mesc(C, gola * .9 + mezzo * .1, ven * (.50 * ss(.95, .2, v) + .10)); C *= (1 - .10 * ven * ss(.2, .9, v))[..., None]
    C *= (.90 + .10 * f + .16 * (g - .5) - .13 * np.exp(-(u / .10) ** 2) * ss(.9, .2, v) + .06 * np.abs(u))[..., None]
    if macchia: C *= (1 - macchia * ss(.55, .85, rum(W, H, 48, 48, seme + 9, 2)))[..., None]
    posa(nome, np.clip(C, 0, 1), A)
petalo('ibisco', lambda v: .17 + .80 * np.sin(np.clip(v, 0, 1) ** .80 * math.pi * .60) ** 1.05, hexc('#b3123f'), hexc('#f0457c'), hexc('#ff9fb8'), hexc('#7c0a2c'), 11, 3, .16, .16)
petalo('frangi', lambda v: .20 + .74 * np.sin(np.clip(v, 0, 1) ** .82 * math.pi * .70), hexc('#f3a81e'), hexc('#fff0c4'), hexc('#fffdf8'), hexc('#f0980f'), 7, 21, .03, .36)
petalo('bouga', lambda v: .16 + .80 * np.sin(np.clip(v, 0, 1) ** .62 * math.pi * .86) ** .9, hexc('#b01472'), hexc('#d9219a'), hexc('#ee58bb'), hexc('#8e1060'), 5, 33, .05, .62, .045)

# ---------- la foglia a cuore (filodendro) ----------
def cuore():
    W, H, U, V_ = tela('cuore'); y = V_; n = rum(W, H, 4, 4, 41); f = rum(W, H, 30, 30, 42, 3)
    q = np.clip((y - .02) / .96, 0, 1); lobo = np.sqrt(np.clip(1 - (np.clip(.20 - q, 0, 1) / .20) ** 2, 0, 1)); fuori = .50 + (.96 * np.sin(np.clip((1 - np.maximum(q, .20)) ** .86, 0, 1) * math.pi * .56) - .50) * lobo; dentro = np.where(q < .20, .50 - (.50 - .012) * np.sqrt(np.clip(1 - ((.20 - q) / .20) ** 2, 0, 1)) - .02, 0); au = np.abs(U)
    w = np.maximum(fuori, 1e-3); u = U / w; A = ss(1.0, .972, np.abs(u)) * ss(dentro - .012, dentro + .012, au + (q >= .20) * .1) * ss(0, .01, y - .02) * ss(1, .995, q)
    ven = np.exp(-(U / (.016 * (1.4 - q))) ** 2) * ss(.17, .21, q)  # la vena di mezzo, poi quelle che partono di lato e salgono verso la punta
    for k in range(9): v0 = .205 + k * .088; for_ = q - (v0 + .30 * np.abs(U) ** 1.35 - (.42 if k == 0 else .16 if k == 1 else 0) * np.abs(U)); ven = np.maximum(ven, .85 * np.exp(-(for_ / (.0075 * (1.35 - np.abs(u)))) ** 2) * ss(1.0, .80, np.abs(u)))
    for k in range(26): v0 = .10 + k * .036; for_ = q - (v0 + .33 * np.abs(U) ** 1.3); ven = np.maximum(ven, .22 * np.exp(-(for_ / .004) ** 2) * ss(1.0, .85, np.abs(u)))
    C = mesc(np.broadcast_to(hexc('#245c1c'), (H, W, 3)).copy(), hexc('#4f9a2e'), np.clip(.15 + .9 * n * (.5 + .6 * np.abs(u)), 0, 1)); C = mesc(C, hexc('#8bc34a'), ss(.86, 1.0, np.abs(u)) * .35); C = mesc(C, hexc('#b9d77c'), ven * .72); C *= (.86 + .22 * f)[..., None]
    posa('cuore', np.clip(C, 0, 1), A)
cuore()

# ---------- a tratti: foglie lunghe, rametto, felce, muschio, piuma ----------
class Tratti:
    def __init__(s, nome): s.nome = nome; s.W, s.H = CAS[nome][2] * S, CAS[nome][3] * S; s.C = np.zeros((s.H, s.W, 3), np.float32); s.A = np.zeros((s.H, s.W), np.float32)
    def _q(s, P): return np.round(np.array(P, np.float32) * 16).astype(np.int32).reshape(-1, 1, 2)
    def linea(s, P, col, w, a=1.0): m = np.zeros((s.H, s.W), np.uint8); cv2.polylines(m, [s._q(P)], False, 255, max(1, int(round(w))), cv2.LINE_AA, 4); s._su(m, col, a)
    def area(s, P, col, a=1.0): m = np.zeros((s.H, s.W), np.uint8); cv2.fillPoly(m, [s._q(P)], 255, cv2.LINE_AA, 4); s._su(m, col, a)
    def _su(s, m, col, a): y, x = np.nonzero(m); 
    def fine(s): posa(s.nome, s.C, s.A)
def _su(s, m, col, a):
    ys = np.flatnonzero(m.any(1)); xs = np.flatnonzero(m.any(0))
    if not len(ys): return
    b = (slice(ys[0], ys[-1] + 1), slice(xs[0], xs[-1] + 1)); k = m[b].astype(np.float32) / 255 * a; A0 = s.A[b]; A1 = k + A0 * (1 - k); s.C[b] = (np.asarray(col, np.float32) * k[..., None] + s.C[b] * (A0 * (1 - k))[..., None]) / np.maximum(A1, 1e-4)[..., None]; s.A[b] = A1
Tratti._su = _su
def foglia(T, p, d, L, w, c0, c1, curva=0.0):  # una foglia lunga: due meta' di verde diverso, la vena chiara
    p, d = np.array(p, float), np.array(d, float) / np.hypot(*d); n = np.array([-d[1], d[0]]); t = np.linspace(0, 1, 14); asse = [p + d * L * x + n * curva * L * x * x for x in t]; la = [w * math.sin(math.pi * x ** .72) ** .9 if 0 < x < 1 else 0 for x in t]
    a = [q + n * l for q, l in zip(asse, la)]; b = [q - n * l for q, l in zip(asse, la)]; T.area(a + asse[::-1], c0); T.area(b + asse[::-1], c1); T.linea(asse, np.clip(c1 * 1.25 + .10, 0, 1), max(1, w * .10), .8)
    for i in range(3, 12, 2):
        for l in (a, b): T.linea([asse[i], l[min(13, i + 1)] * .92 + asse[i] * .08], np.clip(c1 * 1.15 + .05, 0, 1), 1, .35)
def salice():
    T = Tratti('salice'); foglia(T, (T.W * .5, T.H * .985), (0.02, -1), T.H * .965, T.W * .44, hexc('#6f9a35'), hexc('#8fb84a'), .015); T.fine()
def ramo():
    T = Tratti('ramo'); W, H = T.W, T.H; st = [np.array([W * (.5 + .16 * math.sin(t * 3.0) - .02), H * (.01 + .93 * t)]) for t in np.linspace(0, 1, 40)]; T.linea(st, hexc('#8a8440'), 7); T.linea([q + [-2, 0] for q in st], hexc('#b7b060'), 2)
    for i in range(2, 39):
        for l in ((1, -1) if i % 2 else (-1, 1)):
            k = i / 39; g = R.random(); a = 1.02 - .38 * k + .25 * (R.random() - .5); foglia(T, st[i], (l * math.sin(a), math.cos(a)), W * (.36 - .06 * k + .06 * g), W * .033, hexc('#5f8c2e') * (.85 + .3 * g), hexc('#93b94c') * (.85 + .3 * g), -l * .14)
    foglia(T, st[-1], (.1, 1), H * .06, W * .03, hexc('#7da23c'), hexc('#a9c860')); T.fine()
def felce():
    T = Tratti('felce'); W, H = T.W, T.H; st = [np.array([W * (.5 + .05 * math.sin(t * 2.4)), H * (.99 - .96 * t)]) for t in np.linspace(0, 1, 60)]
    for i in range(3, 59):
        k = i / 59; L = W * .47 * math.sin(math.pi * min(1, .16 + .86 * k)) ** .75
        for l in (1, -1): a = 1.18 - .35 * k; g = R.random(); foglia(T, st[i], (l * math.sin(a), -math.cos(a)), L, max(4, W * .022), hexc('#2f7a2c') * (.85 + .3 * g), hexc('#5fae3f') * (.85 + .3 * g), l * .16)
    T.linea(st, hexc('#5a4a26'), 5); T.fine()
def muschio():
    T = Tratti('muschio'); W, H = T.W, T.H
    for i in range(1500):
        k = i / 1500; x = R.normal(.5, .20); alto = math.exp(-((x - .5) / .30) ** 2) * .82; y = R.random() ** 1.3 * alto; L = H * (.05 + .06 * R.random()); a = R.normal((x - .5) * 1.6, .5); p = np.array([x * W, H * (.985 - y)]); c = hexc('#3d5a1c') * (1 - k) + hexc('#9ab63e') * k
        T.linea([p, p + np.array([math.sin(a) * L * .5, -L * .6]), p + np.array([math.sin(a * 1.4) * L, -L])], np.clip(c * (.75 + .5 * R.random()), 0, 1), 3 + 2 * R.random())
    T.fine()
def ciuffo():  # paglia fine e filamenti di salice, per l'orlo del nido
    T = Tratti('ciuffo'); W, H = T.W, T.H
    for i in range(150):
        k = i / 150; x = .5 + .16 * R.normal(); a = R.normal((x - .5) * 2.6, .42); L = H * (.45 + .5 * R.random()); p = np.array([W * (.5 + (x - .5) * .5), H * .985]); c = hexc(['#c9a75c', '#a98c48', '#d9c07c', '#8f9a45', '#b8b45e'][i % 5]); q = [p + np.array([math.sin(a * t) * L * t, -L * t * (1 - .22 * abs(a) * t)]) for t in np.linspace(0, 1, 9)]
        T.linea(q, np.clip(c * (.62 + .45 * k), 0, 1), 3.4 - 1.2 * R.random())
    T.fine()
def piuma():  # la piuma di pavone: barbe sottili, e l'occhio ad anelli
    T = Tratti('piuma'); W, H = T.W, T.H; EY = .775; cx = W * .5; ey = H * (1 - EY); rw = W * .47
    st = lambda t: np.array([cx + W * .03 * math.sin(t * 2.2) * (1 - t), H * (.995 - .985 * t)])
    for i in range(520):
        t = i / 520 * EY; u = t / EY
        for l in (-1, 1):
            L = rw * (.30 + .60 * u ** 1.5) * (.80 + .28 * R.random()); su = H * (.095 * (1 - .35 * u))
            if t < .10: L *= .25 + 7.5 * t
            p = st(t); q = [p + np.array([l * L * x, -su * (x * .55 + .45 * x * x)]) for x in np.linspace(0, 1, 7)]; g = R.random(); c = (hexc('#1f6b2a') * (1 - g) + hexc('#7f9d2c') * g) * (.75 + .5 * u ** 2 * .8); c = hexc('#a8652a') * (.8 + .4 * g) if g > .90 else c
            T.linea(q, np.clip(c, 0, 1), 3.2)
    for i in range(420):
        a = (i / 420 * 2 - 1) * 2.35; g = R.random(); d = np.array([math.sin(a), -math.cos(a) * 1.10]); r1 = rw * (.985 + .07 * R.random() - .05 * abs(a) / 2.35); p = np.array([cx, ey]); c = (hexc('#2f7f2a') * (1 - g) + hexc('#93ab33') * g) * (.8 + .35 * R.random()); T.linea([p + d * r1 * x + np.array([0, -rw * .05 * x * x]) for x in np.linspace(.6, 1, 5)], np.clip(hexc('#a8652a') if g > .92 else c, 0, 1), 4.2)
    T.linea([st(t) for t in np.linspace(0, EY - .06, 30)], hexc('#d8cfa0'), 7); Y, X = np.mgrid[0:H, 0:W].astype(np.float32); dx, dy = (X - cx) / rw, (Y - ey) / (rw * 1.12); a = np.arctan2(dx, -dy); gr = rum(W, H, 5, 5, 77); peli = .5 + .5 * np.sin(a * 95 + 6 * rum(W, H, 6, 6, 78)); r = np.hypot(dx, dy) * (1 + .012 * np.sin(a * 60))
    for R0, c0, c1 in ((.90, '#c4b43c', '#5e8a22'), (.775, '#e08a30', '#8c4712'), (.565, '#2fe0cb', '#0f93a4'), (.43, '#1bbbe0', '#1457b8')): k = ss(R0 + .035, R0 - .035, r); C1 = mesc(np.broadcast_to(hexc(c0), (H, W, 3)).copy(), hexc(c1), ss(R0 * .55, R0, r)) * (.86 + .22 * peli * .8 + .1 * gr)[..., None]; T.C = T.C * (1 - k[..., None]) + C1 * k[..., None]; T.A = np.maximum(T.A, k)
    h = np.hypot(dx * 1.05, dy + .03); cu = ss(.315, .275, h * (1 + .30 * np.exp(-(a / .30) ** 2) * ss(0, .3, h))); T.C = T.C * (1 - cu[..., None]) + (hexc('#160f58') * (.9 + .5 * peli)[..., None]) * cu[..., None]; T.C = np.clip(T.C + (.16 * ss(.20, .0, np.hypot(dx + .16, dy + .18)))[..., None] * np.array([.5, .8, 1]), 0, 1); T.fine()
salice(); ramo(); felce(); muschio(); ciuffo(); piuma()
F[952:, 952:] = 1  # una pezza bianca e piena: pistilli e stami, tinti dal colore dei vertici
im = Image.fromarray((np.clip(F, 0, 1) * 255 + .5).astype(np.uint8), 'RGBA'); im.save(OUT, quality=int(os.environ.get('Q', 72)), method=6, alpha_quality=70, exact=True); print(OUT, os.path.getsize(OUT) // 1024, 'KB')
if len(sys.argv) > 2: b = Image.new('RGBA', (1024, 1024), (150, 176, 190, 255)); b.alpha_composite(im); b.convert('RGB').save(sys.argv[2])
