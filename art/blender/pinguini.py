"""Pista Neve, il lago dei pinguini: il pinguino (ali, testa e zampe si muovono) e il pesce che riporta su.
blender --background --python pinguini.py -- cartella   (vuole origini.py e pasta.py nella cartella; poi modelli.py)"""
import sys, os
W = sys.argv[sys.argv.index('--') + 1]; O_ = open(W + '/origini.py', encoding='utf-8').read(); exec(O_[:O_.index("# ================= I MICROBI")]); import bmesh
Q_ = open(W + '/pasta.py', encoding='utf-8').read(); exec(Q_[:Q_.index("# ================= IL RIGATONE")])
def nuova(n, tri=99999): global CO; CO = bpy.data.collections.new('modello_nev_' + n); CO['triangoli'] = tri; sc.collection.children.link(CO); TUTTE.append(CO)
pi = math.pi; dopo = lambda k: list(CO.objects)[k:]; H = lambda h: np.array(lin(h)); palla_ = palla
def palla(p, r, m, n=16): return palla_(p, r if hasattr(r, '__len__') else (r, r, r), m, n)
NERO, BLU, BIANCO, CREMA, ORO, ARA = H('#12151d'), H('#2b3548'), H('#fbfaf5'), H('#ffe9b8'), H('#f8b21c'), H('#e8691a')
pelo = pitt('pin_pelo', .62); becco = pitt('pin_becco', .38); zampa = pitt('pin_zampa', .7)
# ================= IL PINGUINO: alto 2, guarda verso -Y =================
nuova('pinguino', 2300)
# il petto e' bianco, la schiena blu notte con un riflesso; il bianco sfuma in crema sotto la gola
def livrea(p, n, c):
    a = math.atan2(p.x, -p.y); z = p.z; largo = 1.16 - .30 * S01(1.02, 1.42, z) - .25 * S01(.40, .12, z) + .05 * sin(z * 9)
    q = S01(largo + .07, largo - .07, abs(a)) * S01(1.50, 1.40, z); t = .5 + .5 * noise.noise(V((p.x * 9, p.y * 9, p.z * 3)))
    dietro = NERO * (1 - .45 * t) + BLU * (.45 * t + .25 * max(0, n.z)); davanti = BIANCO * (.90 + .10 * t); davanti = davanti * (1 - .55 * S01(1.08, 1.44, z)) + CREMA * (.55 * S01(1.08, 1.44, z))
    bordo = S01(.16, .0, abs(abs(a) - largo)) * S01(1.0, 1.3, z) * S01(1.55, 1.42, z)
    return (dietro * (1 - q) + davanti * q) * (1 - .30 * S01(.22, .05, z)) * (1 - .0 * bordo)
corpo = [palla((0, .02, .78), (.50, .46, .66), pelo, 30), palla((0, -.05, .60), (.53, .49, .48), pelo, 28), palla((0, .03, 1.28), (.35, .33, .42), pelo, 24), palla((0, .36, .24), (.13, .24, .085), pelo, 14)]
fondi(corpo, .045, livrea, 5, pelo, 5)
# la testa
k = len(CO.objects)
def cuffia(p, n, c):
    y, z, x = p.y, p.z, abs(p.x); g = S01(.17, .06, math.hypot((y - .02) * .9, (z - 1.60) * .75)) * S01(.15, .20, x); g = max(g, S01(1.52, 1.44, z) * S01(.02, -.16, y) * .8); t = .5 + .5 * noise.noise(V(p) * 11); b = NERO * (1 - .4 * t) + BLU * (.4 * t + .25 * max(0, n.z)); return b * (1 - g) + (ORO * (1 - .35 * S01(1.60, 1.46, z)) + CREMA * .35 * S01(1.60, 1.46, z)) * g
fondi([palla((0, -.03, 1.70), (.285, .30, .275), pelo, 26), palla((0, .02, 1.50), (.265, .26, .22), pelo, 20)], .036, cuffia, 5, pelo, 4)
def tinta_(o, f, m):
    me = o.data; me.materials.clear(); me.materials.append(m); a = me.color_attributes.get('Col') or me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); [setattr(a.data[i], 'color', (*[float(x) for x in f(v.co, v.normal, None)], 1)) for i, v in enumerate(me.vertices)]; return o
S2 = [(0, -.26, 1.695), (0, -.40, 1.690), (0, -.53, 1.672), (0, -.63, 1.630), (0, -.665, 1.598)]; tinta_(tubo(S2, [.100, .078, .054, .030, .008], becco, 12), lambda p, n, c: NERO * 1.4 if p.z > 1.672 - .10 * (-p.y - .40) else ORO * .92, becco)
S3 = [(0, -.25, 1.645), (0, -.39, 1.630), (0, -.52, 1.618), (0, -.595, 1.608)]; tinta_(tubo(S3, [.082, .058, .034, .007], becco, 10), lambda p, n, c: ARA * .95, becco)
for s in (-1, 1): palla((s * .215, -.185, 1.775), (.050, .046, .058), mat('pin_occhio', (.012, .010, .012), .06, 0, 1), 12); palla((s * .238, -.222, 1.795), .0135, mat('pin_luce', (1, 1, 1), .2), 6)
perno('testa', (0, .02, 1.44), dopo(k))
# le ali: due pale lisce, blu notte fuori e bianche dentro
for s, n in ((-1, 'ala_d'), (1, 'ala_s')):
    k = len(CO.objects); w, t = np.meshgrid(np.linspace(-1, 1, 7), np.linspace(0, 1, 12), indexing='ij'); lar = .150 * (1 - .45 * t ** 2.2) * (1 - .75 * np.clip((t - .90) / .10, 0, 1) ** 2); X = s * (.43 + .22 * t + .06 * np.sin(t * pi)); Y = .03 + w * lar + .05 * t; Z = 1.18 - .80 * t - .02 * w ** 2; P = np.stack([X, Y, Z], -1)
    fuori_ = np.broadcast_to(BLU * .55 + NERO * .5, P.shape); dentro_ = np.broadcast_to(BIANCO * .82, P.shape); foglio(P, .060, dentro_ if s > 0 else fuori_, pelo, fuori_ if s > 0 else dentro_); perno(n, (s * .44, .03, 1.17), dopo(k))
# le zampe
for s, n in ((-1, 'zampa_d'), (1, 'zampa_s')):
    k = len(CO.objects); L = [palla((s * .20, -.02, .075), (.12, .15, .075), zampa, 12)] + [palla((s * .20 + d * .085, -.17 - (.02 if d == 0 else 0), .045), (.050, .130, .045), zampa, 10) for d in (-1, 0, 1)]; fondi(L, .026, lambda p, n_, c: ARA * (.72 + .4 * max(0, n_.z)), 3, zampa, 2); perno(n, (s * .20, .02, .16), dopo(k))
# ================= IL PESCE: lungo 1, guarda verso -Y =================
nuova('pesce', 420); arg = pitt('pesce', .28)
u, v = np.meshgrid(np.linspace(0, 1, 15), np.arange(14) / 14 * TAU, indexing='ij'); rr = np.sin(np.clip(u, 0, 1) ** .72 * pi) ** .8 * (1 - .32 * u) + .035; P = np.stack([rr * np.cos(v) * .105, -.46 + u * .80, rr * np.sin(v) * .165], -1)
al = np.sin(v)[..., None]; sq = (.5 + .5 * np.sin(u * 60) * np.sin(v * 9))[..., None]; C = np.where(al > .15, H('#3f6f8c') * (.8 + .35 * sq), H('#e9f3f6') * (.82 + .2 * sq)); maglia(P.reshape(-1, 3), rete(P, False, True), C.reshape(-1, 3), arg, True)
w, t = np.meshgrid(np.linspace(-1, 1, 7), np.linspace(0, 1, 5), indexing='ij'); P = np.stack([w * 0 + .001, .30 + .26 * t - .10 * (1 - np.abs(w)) * t, w * (.05 + .20 * t)], -1); foglio(P, .022, np.broadcast_to(H('#5f8aa2'), P.shape), arg)
w, t = np.meshgrid(np.linspace(-1, 1, 6), np.linspace(0, 1, 4), indexing='ij'); P = np.stack([w * 0 + .001, w * .13 + .05 * t, .13 + .12 * t * (1 - .5 * np.abs(w))], -1); foglio(P, .018, np.broadcast_to(H('#5f8aa2'), P.shape), arg)
for s in (-1, 1): palla((s * .058, -.34, .045), (.016, .030, .030), mat('pesce_o', (.01, .01, .012), .1, 0, 1), 8)
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=W + '/pinguini.blend', compress=True); print('RISULTATO modelli', len(TUTTE)); sys.stdout.flush()
