"""Le teste di Eva mitocondriale e Adamo cromosomico (pista Origini), fatte con lo stesso sistema dei visi dei piloti (personaggi.py, volti.py, ritratti.py):
carnagione scura, sorriso aperto, treccine con le perline per lei, ricci corti e barba curata per lui. Personaggi inventati.
blender --background --python teste_eden.py -- eva|adamo  uscita.blend      (poi origini_due.py le mette sui corpi)"""
import sys, os
CHI, FUORI = sys.argv[sys.argv.index('--') + 1:][:2]; QUI = os.path.dirname(os.path.abspath(__file__)); UOMO = CHI == 'adamo'
sys.argv = ['blender', '--', 'elfo' if UOMO else 'fata', FUORI, FUORI]      # la base: un ovale maschile e uno femminile; tutte le misure pero' sono qui sotto
os.environ['VISO'] = '2'; sys.path.insert(0, QUI); t = open(QUI + '/personaggi.py', encoding='utf-8').read().replace('\r', '')
EDEN = {'fata': dict(SK='#7d4a30', guance=.022, zig=.040, masc=.104, lato=.022, mento=.030, naso=.100, nw=.102, nla=-.262, ponte=.040, lar=.985, alt=1.065,
        EA=13.6, EB=9.0, low=.62, tilt=3.0, iris=8.7, iy=.5, ix=-.2, I=('#0b0402', '#38190a', '#8a5426'), lash='#0a0506', lid='#4f2918', brow='#0f0807',
        B=((13.0, 8.8), (14.8, 15), (16.8, 24), (16.2, 32), (12.4, 40.5)), bt=.0056, bw=1.7, coda=(5.0, 4.4), folte=1.0, ombra=('#4a2114', .45), gote=('#b04a34', .40, -22, 44, 8, 11), lent=0, neo=None,
        W=14.2, YB=-29.2, sor=5.0, sto=.4, su=3.9, giu=4.6, col='#8a3531', dentro='#3a0f12', luc=(.25, .8), aperta=3.4),
    'elfo': dict(SK='#5e3522', viso=None, lar=.975, occhiaia=0, naso=.116, nw=.124, nh=.080, nla=-.276, ponte=.052, pw=.066, fossetta=.004, barba=.0,
        EA=12.8, EB=8.8, low=.64, tilt=.6, iris=8.3, iy=.4, ix=-.3, EL=1.0, EO=24.0, I=('#080302', '#2c1408', '#74451f'), lash='#0a0506', lid='#371b10', palp='#6b3e29', brow='#0b0605',
        B=((14.6, 8.8), (16.0, 14.5), (17.4, 23), (17.0, 31.5), (13.4, 40)), bt=.0082, bw=2.0, W=17.0, YB=-33.4, sor=5.2, sto=.4, su=2.7, giu=3.5, spesse=1.0, col='#6d3527', dentro='#2c0d0c', luc=(.4, .4), aperta=3.4)}
t = t.replace("VO = dict(", "VOLTI.update(EDEN)\nVO = dict(", 1).replace("WHO != 'elfo'", "True")
for a, b in (("'#c98260'", "'#4d2414'"), ("'#ffd9b8'", "'#a9693f'"), ("'#ff9a86'", "'#83402c'"), ("'#ffe2cf'", "'#8a5636'"), ("'#d98f70'", "'#3a1b0e'"), ("'#cf8464'", "'#351709'")): t = t.replace(a, b)      # luci e ombre per la pelle scura
exec(compile(t[:t.index("# ------------------------------------------------------------ capelli")], 'personaggi.py', 'exec'))
if UOMO: bpy.data.materials['narice'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*hexc('#2a120a'), 1)
import random, numpy as np; from comune import _principled
D_ = random.Random(4); nero_c = mat('chioma', '#ffffff', .55, .15, vc=True); perla_c = mat('perline', '#ffffff', .3, .6, vc=True)
def dirz(ps, ph): a, b = math.radians(ps), math.radians(ph); return V(math.sin(a), math.cos(a) * math.sin(b), math.cos(a) * math.cos(b))      # ps di lato, ph dalla fronte (0) alla nuca (180) passando dalla cima
def sud(d, off=0.0): h = T.ray_cast(G(C), G(d.normalized()))[0]; return V(h.x, h.z, -h.y) + d.normalized() * off
if not UOMO:
    riga = lambda ps: 47 - .0022 * ps * ps      # l'attaccatura
    v = []; N, M = 80, 30      # la cute: una calotta scura e sottile, cosi' fra una treccia e l'altra non si vede il viso
    for j in range(M + 1): v.append([sud(dirz(-86 + 172 * i / N, lerp(riga(-86 + 172 * i / N), 204, j / M)), .0045) for i in range(N + 1)])
    o = mesh('chioma', *grid(v, False), nero_c); paint(o, lambda x, y, z: hexc('#1a0d09'))
    for k in range(17): # le treccine aderenti: dalla fronte alla nuca, poi giu' libere sulla schiena
        ps = -80 + k * 10; q = ps / 80; r0 = .0165 - .0030 * abs(q); P = [sud(dirz(ps * (1 - .10 * s_), lerp(riga(ps) - 1, 188, s_)), .012) for s_ in [i / 9 for i in range(10)]]
        e = P[-1]; L_ = .50 + .10 * D_.random(); P += [e + V(q * .02, -.10, -.020), e + V(q * .055 + .012 * D_.uniform(-1, 1), -.26, -.028), e + V(q * .070 + .02 * D_.uniform(-1, 1), -L_, -.012)]; n_ = 62
        o = sweep('chioma', P, lambda t: r0 * (1 + .20 * math.sin(t * n_ * 2 * math.pi)) * (1 if t < .94 else .75), nero_c, 1.15, out, 20, 7); paint(o, lambda x, y, z: mix(hexc('#160b08'), hexc('#4a2a1a'), .5 + .5 * math.sin((y + z) * 150)))
        for i, c_ in ((0, '#efe3c8'), (1, '#b1481c')): b = ell('perline', P[-1] + V(0, .012 - i * .034, 0), (.0205, .0165, .0205), perla_c, seg=12); paint(b, lambda x, y, z: hexc(c_))
    for s in (-1, 1): # due treccine davanti alle orecchie, che incorniciano il viso senza coprirlo
        for w in (0, 1):
            a = sud(dirz(s * (72 + w * 9), 44 + w * 4), .012); P = [a, sud(dirz(s * (88 + w * 5), 24 + w * 10), .026), C + V(s * (.292 + w * .010), -.12, .055 - w * .05), C + V(s * (.285 + w * .025), -.30, .080 - w * .05), C + V(s * (.265 + w * .030), -.47 - .05 * w, .105 - w * .05)]
            o = sweep('chioma', P, lambda t: .0150 * (1 + .20 * math.sin(t * 40 * 2 * math.pi)), nero_c, 1.1, out, 24, 7); paint(o, lambda x, y, z: mix(hexc('#160b08'), hexc('#4a2a1a'), .5 + .5 * math.sin(y * 150)))
            for i, c_ in ((0, '#efe3c8'), (1, '#b1481c'), (2, '#efe3c8')): b = ell('perline', P[-1] + V(0, .010 - i * .034, 0), (.0215, .0170, .0215), perla_c, seg=12); paint(b, lambda x, y, z: hexc(c_))
    arg = '#f2ead8'; segni = [(33, 0, 1.25), (28, 0, 1.0), (23.5, 0, .85)] + [(x, s * y, r) for s in (-1, 1) for x, y, r in ((-13, 40, 1.0), (-15.5, 46, 1.0), (-19, 51.5, 1.0))]      # puntini di argilla bianca
    for la, lo, r in segni: o = patch('perline', la, lo, r * 1.15, r * 1.15, .0012, perla_c, .0030, None, 4, 14); paint(o, lambda x, y, z: hexc(arg))
    for s in (-1, 1): o = ell('perline', surf(-20, s * 92, .030), (.017, .026, .017), perla_c, seg=12); paint(o, lambda x, y, z: hexc('#efe3c8'))
else:
    from mathutils import noise
    riga = lambda ps: 50 + (6 if abs(ps) > 40 else 6 * (abs(ps) / 40) ** 2) - (18 * smooth((abs(ps) - 58) / 16))
    v = []; N, M = 170, 90      # ricci cortissimi: una calotta con tanti riccioli piccoli
    for j in range(M + 1):
        r_ = []
        for i in range(N + 1): ps = -89 + 178 * i / N; ph = lerp(riga(ps), 206 - 14 * smooth((abs(ps) - 40) / 40), j / M); d = dirz(ps, ph); n1 = noise.noise(G(d) * 30); n2 = noise.noise(G(d) * 13); b = min(1, j / 5, (M - j) / 7, (N - i) / 6, i / 6); r_.append(sud(d, .004 + b * (.024 + .011 * abs(n1) * 1.8 + .006 * n2)))
        v.append(r_)
    o = mesh('chioma', *grid(v, False), nero_c); paint(o, lambda x, y, z: mix(hexc('#0c0605'), hexc('#3d2418'), .9 * abs(noise.noise(G(V(x, y, z) - C).normalized() * 30)) * 1.8))
    def cinta_b(u, w): # la barba: dall'orecchio al mento all'altro orecchio, corta e ordinata
        lo = 93 * u; a = abs(lo); f = lambda T_: hl_(T_, a); su_, giu_ = f(((0, -45.5), (13, -45.5), (24, -37), (45, -33), (70, -18), (93, 2))), f(((0, -84), (24, -80), (45, -68), (70, -48), (93, -12))); return lerp(su_, giu_, w), lo
    hl_ = lambda T_, a: next(lerp(p[1], q[1], smooth((a - p[0]) / (q[0] - p[0]))) for p, q in zip(T_, T_[1:]) if a <= q[0] + 1e-6)
    ric = lambda la, lo: abs(noise.noise(Vector((la * .16, lo * .16, 3.3)))) * 1.7
    v = [[(lambda q: surf(q[0], q[1], .0015 + min(1, w * 6, (1 - w) * 6, (1 - abs(u)) * 9) * (.0105 + .0085 * ric(*q))))(cinta_b(u, w)) for u in [i / 60 - 1 for i in range(121)]] for w in [j / 20 for j in range(21)]]; o = mesh('chioma', *grid(v, False), nero_c); paint(o, lambda x, y, z: mix(hexc('#0c0605'), hexc('#3a2217'), .8 * abs(noise.noise(V(x, y, z) * 95)) * 1.7))
    baffi = lambda u, w: (lerp(-23.6, -27.6, w) - 5.0 * abs(u) ** 2.2, 19.5 * u)      # baffi sottili che scendono verso la barba
    v = [[surf(*baffi(u, w), .0012 + min(1, w * 3, (1 - w) * 3, (1 - abs(u)) * 5) * (.0056 + .0045 * ric(w * 20, u * 90))) for u in [i / 40 - 1 for i in range(81)]] for w in [j / 6 for j in range(7)]]; o = mesh('chioma', *grid(v, False), nero_c); paint(o, lambda x, y, z: hexc('#140a07'))
    for s in (-1, 1):
        for la0, c_ in ((-11, '#f2ead8'), (-15.5, '#b1481c')): o = sweep('perline', [surf(la0 - .05 * (lo - 34), s * lo, .0016) for lo in (31, 37, 43, 49, 55)], lambda t: .0014 + .0034 * math.sin(math.pi * t) ** .5, perla_c, 1.7, out); paint(o, lambda x, y, z: hexc(c_))
sweep('collo', [C + V(0, -.16, -.03), C + V(0, -.36, -.03)], lambda t: .098 if UOMO else .078, skin)
# ---------- tutto in una lista di oggetti con il colore nei vertici; il nome del materiale dice quanto brilla ----------
for o in [o for o in bpy.context.scene.objects if o.type == 'MESH']:
    me = o.data; m = me.materials[0]; p = _principled(m).inputs; a = me.color_attributes.get('Col')
    if not (a and any(n.type == 'VERTEX_COLOR' for n in m.node_tree.nodes)):
        if a: me.color_attributes.remove(a)
        a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', [x for _ in me.vertices for x in tuple(p['Base Color'].default_value)])
    o['lucido'] = 2 if p['Emission Strength'].default_value > 0 else 1 if p['Roughness'].default_value < .31 else 0; o['peso'] = {'testa': 6, 'chioma': 2.2, 'perline': .7}.get(o.name.split('.')[0].split('_')[0], 1.6)
bpy.ops.wm.save_as_mainfile(filepath=FUORI); print('RISULTATO', CHI, len(bpy.context.scene.objects))
