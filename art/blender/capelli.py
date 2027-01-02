# Acconciature (eseguito dentro personaggi.py: usa surf, lock, cap, fuse...)
PAL = {'gabri': ('#d8b28a', '#edcfa2', '#fdeccb'), 'lei': ('#07060b', '#0f0d14', '#1c1927'), 'comandante': ('#36201a', '#70493a', '#b08a6c'), 'impiegato': ('#9fb4c8', '#dfe8ef', '#ffffff'), 'stregone': ('#10152e', '#25305c', '#7284c2'), 'guerriera': ('#17100f', '#35241f', '#8a5c45'), 'monaca': ('#74392a', '#ae6444', '#e6a880'), 'mirtilla': ('#3d291f', '#6f4c38', '#a98465'), 'elfo': ('#28120e', '#5a2c20', '#a4654a'), 'falena': ('#1e1026', '#43264e', '#8c6b9b'), 'rovi': ('#6c7186', '#c9ccd8', '#ffffff'), 'alba': ('#bd6647', '#f0a47b', '#ffd9b2'), 'laguna': ('#1c1411', '#43302a', '#7f6252')}.get(WHO, ('#e58a12', '#ffb92e', '#ffdf6e') if ME else ('#07060b', '#120f1a', '#332a5c'))
def finish(S, vox=0.006, it=4, tips=False):
    h = fuse('capelli', S, vox, it, hairm); a, b, c3 = (hexc(q) for q in PAL)
    if tips: paint(h, lambda x, y, z: mix(mix(a, b, smooth((out((x, y, z)).length - 0.31) / 0.05)), c3, 0.75 * smooth((0.80 - y) / 0.28)))
    else: paint(h, lambda x, y, z: mix(mix(a, b, smooth((out((x, y, z)).length - 0.30) / 0.05)), c3, (1 if ME else 0.3) * smooth((out((x, y, z)).length - 0.375) / 0.07)))
    return h
# ---- attrezzi per le ciocche scolpite (gennaio 2027)
import random
import numpy as np
def virgola(P0, n_, f0, mano, ro, rt, su=0.018, giri=1.05):      # una virgola di capelli: parte larga, gira su se stessa e si chiude nel centro
    n_ = n_.normalized(); e2 = V(0, -1, 0.15); e2 = e2 - n_ * e2.dot(n_); e2 = (e2 if e2.length > 0.2 else V(0, 0, 1) - n_ * n_.z).normalized(); e1 = n_.cross(e2).normalized(); f = lambda t: f0 + mano * 2 * math.pi * giri * t; ro_ = lambda t: ro * (1 - 0.82 * t ** 1.3)
    return sweep('l', [P0 + (e1 * math.cos(f(t)) + e2 * math.sin(f(t))) * ro_(t) + n_ * (su * smooth(t * 1.1) - 1.7 * ro_(t) ** 2 - 0.012 * (1 - smooth(t * 2.6))) for t in (i / 12 for i in range(13))], lambda t: rt * (0.50 + 0.52 * smooth(t * 2.8)) * (1 - 0.42 * smooth((t - 0.60) / 0.40)), None, 1.0, None, 14, 3)
def solchi(o, giri=18):      # quanto ogni punto sta in un solco (meno di zero) o su una ciocca (piu' di zero): distanza dalla stessa forma ammorbidita
    me = o.data; n = len(me.vertices); P = np.empty(n * 3); me.vertices.foreach_get('co', P); P = P.reshape(-1, 3); N_ = np.empty(n * 3); me.vertices.foreach_get('normal', N_); N_ = N_.reshape(-1, 3); E = np.empty(len(me.edges) * 2, int); me.edges.foreach_get('vertices', E); E = E.reshape(-1, 2); I = np.concatenate([E[:, 0], E[:, 1]]); J = np.concatenate([E[:, 1], E[:, 0]]); g = np.maximum(1, np.bincount(I, minlength=n)); Q = P.copy()
    for _ in range(giri): Q = np.stack([np.bincount(I, Q[J, k], n) / g for k in range(3)], 1)
    return ((P - Q) * N_).sum(1), P
def tinta_solchi(o, cols=None, s0=0.0040, punte=None, forza=0.62):      # solchi scuri, ciocche chiare; punte(P) -> (quanto 0..1, colore)
    a, b, c3 = (np.array(hexc(k) if isinstance(k, str) else k) for k in (cols or PAL)); v, P = solchi(o); ss = lambda t: (lambda t: t * t * (3 - 2 * t))(np.clip(t, 0, 1))[:, None]; K = a + (b - a) * ss((v + s0) / (1.15 * s0)); K = K + (c3 - K) * ss((v - 0.15 * s0) / (1.3 * s0)) * forza
    if punte: q, c_ = punte(P); K = K + (np.array(c_) - K) * q[:, None]
    me = o.data
    while me.color_attributes: me.color_attributes.remove(me.color_attributes[0])
    ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); ca.data.foreach_set('color', np.concatenate([K, np.ones((len(K), 1))], 1).astype('f4').ravel()); return o
def ang(ps, ph): a, b = math.radians(ps), math.radians(ph); return math.degrees(math.asin(max(-1, min(1, math.cos(a) * math.sin(b))))), math.degrees(math.atan2(math.sin(a), math.cos(a) * math.cos(b)))      # ps: di lato, ph: dalla fronte (0) alla nuca (180) passando per la cima
so = lambda ps, ph, off: surf(*ang(ps, ph), off)
vers = lambda la, lo: V(math.cos(math.radians(la)) * math.sin(math.radians(lo)), math.sin(math.radians(la)), math.cos(math.radians(la)) * math.cos(math.radians(lo)))
def via(la0, lo0, la1, lo1, t, off):      # la strada piu' corta sulla testa da un punto all'altro
    a, b = vers(la0, lo0), vers(la1, lo1); d = a.slerp(b, t) if a.dot(b) > -0.999 else a.lerp(b, t); d = d.normalized(); return surf(math.degrees(math.asin(max(-1, min(1, d.y)))), math.degrees(math.atan2(d.x, d.z)), off)
def ciocca(pts, r, w=1.35, punta=0.06, picco=0.30, fine=0.45, n=14, res=6, piatta=None):
    """una ciocca a foglia: parte stretta, si gonfia, resta piena e si chiude in punta solo alla fine (le punte lunghe e sottili diventano spine); punta = quanto e' tonda"""
    return sweep('l', pts, lambda t: r * lerp(0.50, 1.0, smooth(t / picco)) * max(0.015, 1 - max(0.0, (t - fine) / (1 - fine)) ** (1.75 + 4 * punta)), None, w, piatta or out, n, res)
def scorre(A, B, off, onda=0.0, fase=0.0, giri=1.2, n=9):
    """i punti di una ciocca che corre sulla testa da A a B (lat, lon), alta off(t), con un'onda di lato"""
    P = []
    for i in range(n + 1):
        t = i / n; p = via(*A, *B, t, off(t)); q = via(*A, *B, min(1, t + 0.03), off(t)) - via(*A, *B, max(0, t - 0.03), off(t)); l = q.cross(out(p)); l = l.normalized() if l.length > 1e-9 else V(0, 0, 0); P.append(p + l * (onda * math.sin(2 * math.pi * (giri * t + fase)) * smooth(t * 2.2)))
    return P
def gonfia(a, b, c):      # quanto sta alta una ciocca: radice, colmo, punta che si gira in fuori
    return lambda t: lerp(0.014, a, smooth(t / 0.26)) if t < 0.26 else lerp(a, b, smooth((t - 0.26) / 0.50)) if t < 0.76 else lerp(b, c, ((t - 0.76) / 0.24) ** 1.5)
def appesa(lo, r, y, z0=-0.015): a = math.radians(lo); return V(r * math.sin(a), y, z0 + r * math.cos(a))      # un punto sotto la testa, intorno al collo
def pulisci(o, quanti=400):      # butta via le briciole staccate che restano dove le punte sono troppo sottili
    import bmesh
    bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); visti = set(); via_ = []
    for v in bm.verts:
        if v.index in visti: continue
        g, coda = [], [v]; visti.add(v.index)
        while coda:
            q = coda.pop(); g.append(q)
            for e in q.link_edges:
                w = e.other_vert(q)
                if w.index not in visti: visti.add(w.index); coda.append(w)
        if len(g) < quanti: via_ += g
    bmesh.ops.delete(bm, geom=via_, context='VERTS'); bm.to_mesh(o.data); bm.free(); return o
MHL = [(0, 40), (45, 33), (68, 10), (84, 0), (104, 6), (130, -22), (180, -30)]

if HAIR in ('falena', 'rovi', 'alba', 'arciere'): exec(compile(open(os.path.join(HERE, 'capelli_fate.py'), encoding='utf-8').read(), 'capelli_fate.py', 'exec'))      # il mondo fatato
elif HAIR == 'spazzola':      # Gabri: ciocche separate e opache, pettinate in su, indietro e verso la sua sinistra; lati corti e sfumati
    exec(compile(open(os.path.join(HERE, 'ciuffo_gabri.py'), encoding='utf-8').read(), 'ciuffo_gabri.py', 'exec'))
elif HAIR == 'lisci':       # Lei: neri, lisci e lunghissimi, riga in mezzo; davanti scendono sul petto
    elf = WHO == 'elfo'      # l'elfo: gli stessi capelli lisci, ma passano dietro le orecchie e scendono sulla schiena
    S = [cap(hl([(0, 50), (24, 44), (48, 27), (70, 15), (95, 8), (120, -30), (180, -38)] if elf else [(0, 50), (24, 43), (48, 24), (68, -10), (95, -34), (180, -38)]), 0.034 if elf else 0.04)]
    giu = lambda y: 0.79 + 0.21 * smooth((y - 0.48) / 0.52)      # verso le punte la chioma si raccoglie
    P_ = lambda a, rx, rz, y, z0: V(rx * giu(y) * math.sin(a), y, z0 + rz * giu(y) * math.cos(a)); str_ = lambda t: 1.0 if t < 0.96 else 0.86      # taglio pari, netto
    for s in (-1, 1):
        for k, (pl, lo) in enumerate(((54, 57), (64, 73), (75, 92), (86, 114), (89, 136), (89, 158))):
            P0 = surf(pl, s * 2.0, 0.020)
            if elf and k < 3: S.append(lock([P0, surf(54 - 2 * k, s * (26 + 13 * k), 0.040), surf(30, s * (62 + 14 * k), 0.040), surf(10, s * (102 + 11 * k), 0.046)], 0.040, 1.6, 0.12)); continue
            if k > 2:      # dietro l'orecchio: una ciocca sola fino in fondo
                a = math.radians(s * lo); S.append(sweep('l', [P0, surf(60, s * (31 + 12 * k), 0.048), surf(24, s * lo, 0.054), surf(-6, s * lo, 0.052), P_(a, 0.322, 0.268, 1.02, -0.070), P_(a, 0.312, 0.245, 0.86, -0.090), P_(a, 0.300, 0.222, 0.68, -0.115), P_(a, 0.292, 0.210, 0.50, -0.138)], lambda t: 0.040 * str_(t), None, 1.6, out)); continue
            x, z = ((0.206, 0.160), (0.246, 0.128), (0.278, 0.082))[k]; S.append(lock([P0, surf(52 - 3 * k, s * (24 + 13 * k), 0.050), surf(14, s * lo, 0.055), surf(-20, s * (lo + 2), 0.050), V(s * (x + 0.016), 1.05, z - 0.004)], 0.046, 1.6, 0.30))      # la punta entra nel ciuffo davanti
        for k in range(2 if elf else 0):      # l'elfo: due ciocche sottili scendono davanti all'orecchio e incorniciano il viso, fino al petto
            x, z = ((0.232, 0.142), (0.262, 0.104))[k]; S.append(sweep('l', [surf(58, s * 3.0, 0.026), surf(47 - 3 * k, s * (30 + 9 * k), 0.046), surf(22 - 2 * k, s * (57 + 9 * k), 0.046), surf(-8, s * (62 + 10 * k), 0.040), V(s * (x + 0.010), 1.05, z), V(s * x, 0.95, z + 0.008), V(s * (x - 0.012), 0.84, z + 0.012), V(s * (x - 0.020), 0.75 + 0.03 * k, z + 0.008)], lambda t: 0.027 * (0.75 + 0.25 * smooth(t * 3)) * max(0.12, (1 - smooth((t - 0.72) / 0.28)) ** 0.7), None, 1.6, (s * 0.55, 0, 0.85)))
        for k in range(0 if elf else 3):      # davanti: ciuffi corti e pari, poco sotto il mento
            x, z = ((0.206, 0.160), (0.246, 0.128), (0.278, 0.082))[k]; S.append(sweep('l', [surf(4, s * (58 + 11 * k), 0.046), surf(-26, s * (60 + 11 * k), 0.040), V(s * (x + 0.016), 1.04, z), V(s * x, 0.97, z + 0.006), V(s * (x - 0.004), 0.90, z + 0.006)], lambda t: 0.031 * (0.8 + 0.2 * smooth(t * 3)) * str_(t), None, 1.5, (s * 0.55, 0, 0.85)))
    for i in range(9):          # dietro: ciocche dritte, quasi pari in fondo
        lo = 104 + 19 * i; a = math.radians(lo); y1 = 0.50
        S.append(sweep('l', [surf(40, lo, 0.03), surf(-18, lo, 0.056), P_(a, 0.305, 0.250, 0.92, -0.085), P_(a, 0.300, 0.225, 0.74, -0.105), P_(a, 0.292, 0.212, 0.58, -0.125), P_(a, 0.286, 0.205, y1, -0.140)], lambda t: 0.046 * (0.8 + 0.25 * smooth(t * 2)) * str_(t), None, 1.55, out))
    for i in range(7): lo = 122 + 19.3 * i; a = math.radians(lo); S.append(lock([surf(30, lo, 0.02), surf(-30, lo, 0.036), P_(a, 0.262, 0.19, 0.88, -0.08), P_(a, 0.255, 0.165, 0.70, -0.10), P_(a, 0.250, 0.160, 0.52, -0.12)], 0.05, 1.6, 0.3))
    for lo in range(126, 235, 12):      # dalla cima fino in fondo senza scalino, taglio pari
        a = math.radians(lo); S.append(sweep('l', [surf(88, lo, 0.034), surf(66, lo, 0.050), surf(30, lo, 0.054), surf(-4, lo, 0.052), P_(a, 0.322, 0.268, 1.02, -0.070), P_(a, 0.312, 0.245, 0.86, -0.090), P_(a, 0.300, 0.222, 0.68, -0.115), P_(a, 0.292, 0.210, 0.50, -0.138)], lambda t: 0.036 * str_(t), None, 1.6, out))
    finish(S, 0.0052, 2)
elif HAIR == 'corto':       # Gabri: corti e aderenti ai lati e dietro, sopra un'onda piena pettinata indietro e verso la sua sinistra
    orlo_ = hl([(0, 47), (32, 44), (50, 34), (62, 20), (71, 0), (78, -2), (86, 9), (100, 11), (112, 0), (128, -16), (150, -26), (180, -29)]); orlo = lambda lo: orlo_(abs((lo + 180) % 360 - 180))      # attaccatura: basetta corta, orecchio scoperto, nuca sfumata
    ras = 1.0      # lati e nuca: quanto sono lunghi
    S = [cap(orlo, 0.012 * ras)]
    tuft = lambda pts, r, w=1.3: sweep('l', pts, lambda t: r * (0.60 + 0.5 * math.sin(math.pi * min(1, 0.10 + t))) * max(0.05, (1 - smooth((t - 0.6) / 0.4)) ** 0.8), None, w, out)
    spess = lambda la: (0.004 + 0.022 * smooth((la + 14) / 46)) * ras      # quanto stanno alti sulla testa: niente sul collo, pieni verso la cima
    for s in (-1, 1):      # lati: corti, con righe sottili all'indietro che si fermano sopra l'orecchio
        for r_ in range(7):
            for k in range(3):
                la = 42 - 6.0 * r_; lo = 60 + 4 * r_ + 34 * k
                if la - 5 < orlo(lo + 24) or lo > 112: continue
                S.append(tuft([surf(la + 2, s * lo, 0.006), surf(la, s * (lo + 15), spess(la)), surf(la - 4, s * (lo + 31), spess(la - 4)), surf(max(la - 9, orlo(lo + 45)), s * (lo + 45), 0.006)], 0.0115, 2.2))
    for k in range(31):      # nuca, strato corto: ciocche fini che si assottigliano fino a sparire sul collo
        lo = 101 + 5.27 * k; q = (k * 7) % 5; fondo = orlo(lo) - 1.5 + 1.3 * q; w = (1.2, -1.0, 0.5, -0.4, 0.9)[q]
        S.append(sweep('l', [surf(34, lo, 0.010), surf(22, lo + w, spess(22) - 0.004), surf(lerp(22, fondo, 0.5), lo - w, spess(lerp(22, fondo, 0.5))), surf(fondo, lo + 0.8, -0.001)], lambda t: 0.0125 * (1 - 0.62 * smooth((t - 0.35) / 0.65)), None, 1.4, out))
    for k in range(19):      # nuca, strato lungo: scende dalla cima e finisce a punte sfalsate a meta' testa
        lo = 100 + 8.9 * k; q = k % 3; w = (1.8, -1.4, 0.4)[q]; fine = (6, 13, -1)[q] + 0.10 * max(0, abs(lo - 180) - 30)
        S.append(sweep('l', [surf(66, lo, 0.012), surf(50, lo + w, 0.030 + 0.003 * q), surf(34, lo - w, 0.033 + 0.003 * q), surf(lerp(34, fine, 0.55), lo + w, 0.029 + 0.002 * q), surf(fine, lo + 2.5, 0.010)], lambda t: 0.0185 * (1 - 0.78 * smooth((t - 0.55) / 0.45)), None, 1.45, out))
    def so(ps, ph, off):      # ps: di lato, ph: dalla fronte (0) alla nuca (180) passando per la cima, cosi' le ciocche scorrono dritte all'indietro
        a, b = math.radians(ps), math.radians(ph); return surf(math.degrees(math.asin(math.cos(a) * math.sin(b))), math.degrees(math.atan2(math.sin(a), math.cos(a) * math.cos(b))), off)
    alto = lambda ps: 0.108 - 0.000036 * (ps - 5) ** 2
    for k in range(14):      # l'onda, strato di sotto: radici affondate nella fronte, piena e liscia
        ps = -40 + 6.1 * k; H = alto(ps) * 0.86; e = (0, 1.8, 0.8)[k % 3]
        S.append(sweep('l', [so(ps, 43 + e, -0.016), so(ps, 50 + e, 0.022), so(ps, 58, H * 0.72), so(ps + 3, 71, H), so(ps + 7, 88, H * 0.96), so(ps + 10, 107, H * 0.78), so(ps + 11, 126, H * 0.48), so(ps + 11, 144, 0.018)], lambda t: 0.0235 * (1 - 0.5 * smooth((t - 0.72) / 0.28)), None, 1.25, out))
    for k in range(12):      # strato di sopra: ciocche piu' fini che ondeggiano verso la sua sinistra e finiscono a lunghezze diverse
        ps = -36 + 6.3 * k; H = alto(ps) + 0.006 * (k % 2); q = k % 3; f = (128, 112, 142)[q]
        S.append(sweep('l', [so(ps - 1, 52 + 2 * q, 0.020), so(ps - 2, 60 + q, H * 0.80), so(ps + 2, 72, H * 1.05), so(ps + 9, 88, H * 1.06), so(ps + 12, (88 + f) / 2, H * 0.90), so(ps + 15 + q, f, 0.030 if q == 2 else H * 0.52)], lambda t: 0.0165 * (0.72 + 0.36 * math.sin(math.pi * min(1, 0.10 + t))) * (1 - 0.72 * smooth((t - 0.70) / 0.30)), None, 1.15, out))
    finish(S, 0.005, 2)
elif HAIR == 'ciuffo':
    S = [cap(hl(MHL), 0.035)]
    for k in range(6):      # onda: ciocche che nascono dalla riga e scorrono di lato, con la punta all'insu'
        S.append(lock([surf(46 + 7 * k, 52 - 3 * k, 0.012), surf(55 + 6 * k, 26 - 4 * k, 0.062 + 0.008 * k), surf(53 + 7 * k, -6 - 8 * k, 0.098 + 0.012 * k), surf(44 + 8 * k, -38 - 9 * k, 0.082 + 0.014 * k), surf(42 + 9 * k, -62 - 9 * k, 0.10 + 0.018 * k)], 0.047 + 0.003 * (k < 4), 1.45))
    for lo in range(-150, 181, 25):
        if abs(lo) >= 100: S.append(lock([surf(80, lo, 0.03), surf(48, lo, 0.045), surf(14, lo + 4, 0.036), surf(-14, lo + 7, 0.028), surf(-34, lo + 10, 0.026)], 0.038, 1.7))
    for k, lo in enumerate((102, 124, 146, 168, 190, 212, 234, 257)):     # secondo strato, a onda
        w = 1 if k % 2 else -1; e = -24 - 10 * (k % 2)
        S.append(sweep('l', [surf(84, lo + 14, 0.045), surf(56, lo + 5, 0.078), surf(26, lo - 4 * w, 0.076), surf(0, lo + 3 * w, 0.064), surf(e, lo + 8 * w, 0.056), surf(e - 7, lo + 15 * w, 0.078)], lambda t: 0.043 * (0.6 + 0.55 * math.sin(math.pi * min(1, 0.1 + t))) * max(0.05, (1 - smooth((t - 0.6) / 0.4)) ** 0.75), None, 1.45, out))
    for s in (-1, 1):
        S += [lock([surf(62, s * 62, 0.03), surf(36, s * 72, 0.04), surf(14, s * 76, 0.026), surf(-6, s * 77, 0.012)], 0.032, 1.5), lock([surf(66, s * 92, 0.03), surf(38, s * 98, 0.045), surf(14, s * 104, 0.034), surf(-4, s * 112, 0.026)], 0.038, 1.6)]
    finish(S, 0.006, 3)
elif HAIR == 'riga':        # corti e ordinati, riga di lato e ciuffo sulla fronte
    S = [cap(hl(MHL), 0.04)]
    for k in range(7):
        la = 44 + 6 * k; S.append(lock([surf(la, 34 + 2 * k, 0.018), surf(min(86, la + 8), 6, 0.062), surf(la + 3, -30 - 6 * k, 0.062), surf(la - 16, -62 - 8 * k, 0.05), surf(la - 34, -78 - 8 * k, 0.03)], 0.043, 1.6, 0.08))
    for k in range(3): S.append(lock([surf(52 + 13 * k, 36 + 6 * k, 0.016), surf(40 + 8 * k, 60 + 9 * k, 0.05), surf(8 + 4 * k, 78 + 10 * k, 0.026)], 0.036, 1.5))
    S.append(lock([surf(58, 26, 0.04), surf(54, 4, 0.085), surf(38, -14, 0.075), surf(25, -24, 0.03)], 0.034, 1.4))
    for lo in range(-150, 181, 25):
        if abs(lo) >= 95: S.append(lock([surf(80, lo, 0.03), surf(48, lo, 0.045), surf(10, lo, 0.036), surf(-28, lo, 0.024)], 0.038, 1.7))
    finish(S)
elif HAIR == 'trecce':      # Mirtilla: riga sotto il basco, ciuffo morbido sulla fronte, due trecce paffute che nascono dietro le orecchie e si aprono in fuori
    S = [cap(hl([(0, 46), (26, 40), (48, 27), (64, 14), (80, 9), (96, 4), (112, -22), (135, -34), (180, -36)]), 0.030)]; RG = 10.0
    onda = lambda pts, r, w=1.5, n=None, fine=0.0: sweep('l', pts, lambda t: r * (0.72 + 0.34 * math.sin(math.pi * min(1, 0.12 + t))) * lerp(1, fine, smooth((t - 0.55) / 0.45)), None, w, n or out)
    rad_ = lambda s: V(s * 0.196, 1.098, -0.128)      # dove nasce la treccia
    for s in (-1, 1):
        for k in range(9):      # davanti e di lato: passano sopra l'orecchio e vanno a raccogliersi dietro
            la = 49 + 4.4 * k; S.append(onda([surf(la, RG + s * 2, 0.014), surf(la - 1 - 1.2 * k, RG + s * (26 + 6.4 * k), 0.040 + 0.006 * (k % 2)), surf(29 - 0.8 * k, s * (64 + 7.0 * k), 0.040 + 0.007 * (k % 2)), surf(13 - 2.4 * k, s * (95 + 4 * k), 0.040 + 0.007 * (k % 2)), rad_(s)], 0.0255, 1.28, None, 0.70))
        for k in range(6):      # dietro: dalla riga in mezzo alla nuca verso le due trecce
            la = 78 - 19 * k; S.append(onda([surf(la, 180 - s * 1.2, 0.016), surf(la - 7, 180 - s * 17, 0.046), surf(la * 0.66 - 15, 180 - s * 38, 0.048), rad_(s)], 0.036, 1.5, None, 0.66))
    for k, (e, lo1) in enumerate(((25, -45), (19.5, -35), (22.5, -25.5), (17, -16), (20.5, -6.5), (17.5, 2.5), (23, 11))):      # ciuffo: sette ciocche morbide che scendono di lato, con la punta che gira
        h_ = 0.050 + 0.011 * (k % 2); S.append(sweep('l', [surf(67, RG + 4, 0.030), surf(54, RG - 2 - 4.6 * (6 - k), h_ + 0.006), surf(39, lerp(RG, lo1, 0.76), h_ + 0.006), surf(e + 7, lo1 + 1, h_ - 0.008), surf(e, lo1 - 6, 0.026)], lambda t: 0.0250 * (0.62 + 0.52 * math.sin(math.pi * min(1, 0.08 + t))) * max(0.06, (1 - smooth((t - 0.58) / 0.42)) ** 0.8), None, 1.16, out))
    S.append(sweep('l', [surf(60, RG + 6, 0.030), surf(47, 30, 0.058), surf(30, 46, 0.050), surf(12, 54, 0.034), surf(4, 50, 0.030)], lambda t: 0.026 * max(0.06, (1 - smooth((t - 0.5) / 0.5)) ** 0.8), None, 1.4, out))
    for s in (-1, 1): S.append(sweep('l', [surf(30, s * 62, 0.030), surf(13, s * 71, 0.030), surf(-4, s * 72, 0.022), surf(-17, s * 69, 0.026), surf(-23, s * 64, 0.040)], lambda t: 0.0135 * max(0.08, (1 - smooth((t - 0.55) / 0.45)) ** 0.8), None, 1.3, out))      # un ricciolo leggero davanti all'orecchio
    FT = []
    for s in (-1, 1):
        TR = catmull([rad_(s), (s * 0.246, 1.052, -0.122), (s * 0.300, 0.978, -0.092), (s * 0.338, 0.890, -0.050), (s * 0.356, 0.800, -0.010), (s * 0.360, 0.735, 0.012)], 16); L_ = len(TR) - 1
        for c_ in range(3):      # una treccia vera: tre capi che si scavalcano
            P = []
            for i in range(0, L_ + 1, 2):
                t = i / L_; d = (TR[min(L_, i + 1)] - TR[max(0, i - 1)]).normalized(); f_ = V(0, 0, 1); f_ = (f_ - d * f_.dot(d)).normalized(); w_ = d.cross(f_); g = (0.72 + 0.42 * smooth(t * 5)) * (1 - 0.34 * smooth((t - 0.45) / 0.55)); q_ = 2 * math.pi * (t * 2.35 + c_ / 3)
                P.append(TR[i] + w_ * (0.034 * g * math.sin(q_)) + f_ * (0.0185 * g * math.sin(2 * q_)))
            S.append(sweep('l', P, lambda t: 0.0315 * (0.72 + 0.42 * smooth(t * 5)) * (1 - 0.34 * smooth((t - 0.45) / 0.55)), None, 1.0, None, 12, 3))
        FT.append((s, TR[-1], (TR[-1] - TR[-6]).normalized()))
    h = finish(S, 0.0052, 2)
    for s, e, d in FT:      # elastico, fiocco giallo e il ciuffetto in fondo
        pc = fuse('capelli_punta' + ('_L' if s > 0 else '_R'), [sweep('l', [e - d * 0.006, e + d * 0.045 + V(s * (0.012 + 0.010 * k), 0, 0.012 * k), e + d * 0.088 + V(s * (0.030 + 0.014 * k), 0.004, 0.018 * k)], lambda t: 0.0235 * max(0.08, 1 - 0.95 * t ** 1.6), None, 1.15, (0, 0, 1)) for k in (-1, 0, 1)], 0.0045, 2, hairm); paint(pc, lambda x, y, z: mix(hexc(PAL[1]), hexc(PAL[2]), 0.45))
        gi = mat('nastro_giallo', '#ffc62e', 0.45, 0.35); cuff_ = torus('capelli_elastico' + ('_L' if s > 0 else '_R'), e, 0.0265, 0.0265, 0.0120, gi, V(0, 1, 0).rotation_difference(d).to_euler(), 28, 12)
        for v_ in (1, -1):      # il fiocco si vede da davanti e da dietro
            f0 = e + V(0, 0, 0.026 * v_)
            for k in (-1, 1): fuse('capelli_fiocco' + ('_L' if s > 0 else '_R'), [ell('f', f0 + V(k * 0.036, 0.008, 0.006 * v_), (0.034, 0.0225, 0.0125), rot=(0, 0, k * 0.30)), ell('f', f0 + V(k * 0.056, 0.014, 0.006 * v_), (0.0145, 0.0265, 0.0115), rot=(0, 0, k * 0.30))], 0.0045, 2, gi); sweep('capelli_fiocco' + ('_L' if s > 0 else '_R'), [f0 + V(k * 0.006, -0.004, 0.004 * v_), f0 + V(k * 0.022, -0.034, 0.010 * v_), f0 + V(k * 0.030, -0.066, 0.008 * v_)], (0.0070, 0.0125), gi, 1.5, (0, 0, 1), 12, 5)
            ell('capelli_fiocco' + ('_L' if s > 0 else '_R'), f0 + V(0, 0.004, 0.009 * v_), (0.0125, 0.0145, 0.0115), gi, seg=18)
elif HAIR == 'ricci':       # l'Agente Laguna: ciocche a virgola, grosse e morbide come i riccioli delle statue, piene in cima; corti ai lati e sulla nuca
    import random
    q_ = random.Random(11); orlo = hl([(0, 50), (26, 47), (46, 38), (60, 22), (70, 6), (79, -8), (88, -2), (98, 8), (116, -6), (148, -24), (180, -28)])
    cupola = lambda la, lo: 0.018 + 0.040 * smooth((la - 12) / 42) + 0.014 * max(0, math.cos(math.radians(lo))) * smooth((la - 28) / 30); N, M = 96, 30      # la massa dei capelli, sotto le ciocche
    rows = [[surf(lerp(orlo(lo), 89.5, (j / M) ** 0.9), lo, 0.006 + cupola(lerp(orlo(lo), 89.5, (j / M) ** 0.9), lo) * smooth(j / M * 5) if su_ else -0.02) for lo in (-180 + 360 * i / N for i in range(N))] for su_, J in ((1, range(M + 1)), (0, range(M, -1, -1))) for j in J]; S = [mesh('c', *grid(rows + [rows[0]]))]
    def ciocca(la, lo, f0, mano, ro, rt, su=0.018, giri=1.05):      # una virgola: parte larga, gira su se stessa e si chiude nel centro
        h = cupola(la, lo) + 0.004; P0 = surf(la, lo, h); n_ = out(P0).normalized(); e2 = (surf(la - 2, lo, h) - P0).normalized(); e1 = n_.cross(e2).normalized(); f = lambda t: f0 + mano * 2 * math.pi * giri * t; ro_ = lambda t: ro * (1 - 0.82 * t ** 1.3)
        return sweep('l', [P0 + (e1 * math.cos(f(t)) + e2 * math.sin(f(t))) * ro_(t) + n_ * (su * smooth(t * 1.1) - 1.7 * ro_(t) ** 2 - 0.012 * (1 - smooth(t * 2.6))) for t in (i / 12 for i in range(13))], lambda t: rt * (0.50 + 0.52 * smooth(t * 2.8)) * (1 - 0.42 * smooth((t - 0.60) / 0.40)), None, 1.0, None, 14, 3)
    for lo in range(54, 307, 9):      # i lati e la nuca: corti, pettinati in giu'
        b_ = orlo((lo + 180) % 360 - 180); S.append(sweep('l', [surf(36, lo, 0.034), surf(lerp(36, b_, 0.45), lo + 2, 0.026), surf(lerp(36, b_, 0.80), lo + 4, 0.015), surf(b_ + 1.0, lo + 5, 0.003)], lambda t: 0.0180 * (1 - 0.40 * t), None, 1.45, out))
    NR = 186; oro = math.degrees(math.pi * (3 - math.sqrt(5)))
    for k in range(NR):
        la = math.degrees(math.asin(1 - 2 * (k + 0.5) / NR)) + q_.uniform(-1.5, 1.5); lo = (k * oro) % 360 - 180
        if la < 19 + 6 * smooth((abs(lo) - 110) / 50) or la < orlo(lo) + 6: continue
        S.append(ciocca(la, lo, q_.uniform(0, 2 * math.pi), 1 if k % 2 else -1, q_.uniform(0.035, 0.041), q_.uniform(0.0230, 0.0265), q_.uniform(0.012, 0.028), q_.uniform(0.95, 1.2)))
    for lo, la, f0, m_ in ((-42, 42, 2.6, -1), (-25, 47, 3.3, 1), (-7, 48, 2.9, -1), (11, 49, 3.4, 1), (29, 47, 0.2, -1), (46, 39, 0.1, -1), (-55, 31, 3.0, 1), (58, 29, 0.3, -1)): S.append(ciocca(la, lo, f0, m_, 0.039, 0.0255, 0.020, 1.12))      # i ricci sulla fronte
    h = finish(S, 0.0048, 2); a, b, c3 = (hexc(k) for k in PAL); h.data.color_attributes.remove(h.data.color_attributes[0])
    def tinta_(x, y, z): d = (V(x, y, z) - C).normalized(); q = (T.find_nearest(G((x, y, z)))[3] or 0) - cupola(math.degrees(math.asin(max(-1, min(1, d.y)))), math.degrees(math.atan2(d.x, d.z))); return mix(mix(a, b, smooth((q + 0.014) / 0.028)), c3, 0.60 * smooth((q - 0.016) / 0.026))      # solchi scuri, ciocche chiare
    paint(h, tinta_)
# ---- gennaio 2027: cresta di ricci, capelli sotto un cappello, capelli raccolti
elif HAIR in ('cresta', 'sotto', 'raccolti'):
    import random
    import numpy as np
    q_ = random.Random(len(WHO) * 5 + 2)
    if HAIR == 'cresta':      # la guerriera: ai lati treccine sottili e aderenti, in mezzo una cresta alta di ricci morbidi, come il ciuffo di una calopsita
        orlo = hl([(0, 46), (26, 43), (46, 34), (60, 20), (70, 5), (80, -7), (92, -16), (120, -32), (180, -38)]); S = [cap(orlo, 0.0095)]
        for s in (-1, 1):
            for k, ps in enumerate((25, 35, 45, 55, 65, 75)):
                ph0 = next(p for p in range(8, 130, 2) if ang(s * ps, p)[0] > orlo(ang(s * ps, p)[1]) + 1.5); ph1 = (212, 206, 199, 191, 183, 174)[k]; m_ = int((ph1 - ph0) / 9.5); n_ = m_ * 5
                S.append(sweep('l', [so(s * ps, lerp(ph0, ph1, i / n_), 0.0085) for i in range(n_ + 1)], lambda t, m_=m_: 0.0168 * (0.62 + 0.42 * abs(math.sin(math.pi * m_ * t)) ** 0.8) * min(1, 0.35 + t * 12), None, 1.30, out, 12, 1))
        Hc, Wc = hl([(0, 0.0), (38, 0.030), (52, 0.096), (72, 0.136), (94, 0.144), (120, 0.128), (146, 0.102), (174, 0.072), (200, 0.040), (214, 0.012), (360, 0)]), hl([(0, 0.05), (40, 0.070), (62, 0.108), (96, 0.124), (150, 0.108), (214, 0.056), (360, 0.05)])
        def arco(ph, b, k=1.0):      # la sezione della cresta: una cupola larga 2W e alta H sopra la testa
            B0 = so(0, ph, -0.004); n_ = out(B0); n_ = V(0, n_.y, n_.z).normalized(); h, w = Hc(ph), Wc(ph); b = math.radians(b); return B0 + n_ * (h * k * math.cos(b)) + V(w * k * math.sin(b), 0, 0), (n_ * (math.cos(b) / max(h, 0.03)) + V(math.sin(b) / w, 0, 0)).normalized()
        rows = [[arco(ph, b, 0.80)[0] for b in range(-105, 106, 15)] + [so(7, ph, -0.03), so(0, ph, -0.035), so(-7, ph, -0.03)] for ph in range(40, 213, 6)]; S.append(mesh('c', *grid([[so(0, 38, -0.02)] * len(rows[0])] + rows + [[so(0, 214, -0.02)] * len(rows[0])])))
        for i in range(27):
            for j, b in enumerate(range(-88, 89, 22)):
                ph = 44 + 6.3 * i; b = b + 11 * (i % 2)
                if b > 92: continue
                p, n_ = arco(ph + q_.uniform(-1.8, 1.8), b + q_.uniform(-4, 4)); g = V(q_.uniform(-0.30, 0.30), q_.uniform(-0.25, 0.25), q_.uniform(-0.30, 0.30)); S.append(virgola(p + n_ * q_.uniform(-0.004, 0.014), n_ + g, q_.uniform(0, 2 * math.pi), 1 if (i + j) % 2 else -1, q_.uniform(0.0300, 0.0355), q_.uniform(0.0180, 0.0210), q_.uniform(0.016, 0.034), q_.uniform(1.0, 1.3)))
        for lo, la, f0, m_ in ((-19, 46, 2.9, -1), (-7, 43, 0.6, 1), (5, 42, 3.3, -1), (16, 46, 0.3, 1)): S.append(virgola(surf(la, lo, 0.038), out(surf(la, lo, 0.038)), f0, m_, 0.0330, 0.0205, 0.020, 1.15))      # tre ricci che scendono sulla fronte
        h = finish(S, 0.0048, 2); tinta_solchi(h, None, 0.0045, None, 0.75)
    elif HAIR == 'sotto':       # chi porta il cappello: corti e aderenti dove il cappello li copre, ciocche morbide sulle tempie e sulla nuca
        orlo = hl([(0, 60), (30, 56), (50, 42), (62, 22), (71, 2), (78, -4), (86, 9), (100, 11), (112, 0), (128, -16), (150, -26), (180, -29)]); S = [cap(orlo, 0.012)]
        tuft = lambda pts, r, w=1.3: sweep('l', pts, lambda t: r * (0.60 + 0.5 * math.sin(math.pi * min(1, 0.10 + t))) * max(0.05, (1 - smooth((t - 0.6) / 0.4)) ** 0.8), None, w, out)
        for s in (-1, 1):
            for r_ in range(6):      # i lati: pettinati all'indietro, sopra l'orecchio
                for k in range(3):
                    la = 34 - 5.6 * r_; lo = 60 + 4 * r_ + 32 * k
                    if la - 5 < orlo(lo + 24) or lo > 112: continue
                    S.append(tuft([surf(la + 2, s * lo, 0.008), surf(la, s * (lo + 15), 0.026), surf(la - 4, s * (lo + 31), 0.026), surf(max(la - 9, orlo(lo + 45)), s * (lo + 45), 0.010)], 0.0135, 2.0))
            for k in range(4): S.append(tuft([surf(20, s * (67 + 3.2 * k), 0.010), surf(4, s * (68 + 3.4 * k), 0.022), surf(-13, s * (68 + 3.2 * k), 0.022), surf(-27 + 3 * k, s * (66 + 3.0 * k), 0.012)], 0.0150, 1.5))      # le basette
        for k in range(30):      # la nuca: ciocche morbide con la punta che gira in fuori
            lo = 104 + 5.25 * k; q = (k * 7) % 5; w = (1.4, -1.2, 0.6, -0.5, 1.0)[q]; fondo = orlo((lo + 180) % 360 - 180) - 4 - 1.4 * q
            S.append(sweep('l', [surf(32, lo, 0.012), surf(14, lo + 2 * w, 0.030), surf(lerp(14, fondo, 0.5), lo - 2 * w, 0.032), surf(fondo + 5, lo + w, 0.026), surf(fondo, lo + 4 * w, 0.036)], lambda t: 0.0175 * (0.8 + 0.3 * math.sin(math.pi * min(1, t * 1.2))) * (1 - 0.80 * smooth((t - 0.55) / 0.45)), None, 1.4, out))
        h = finish(S, 0.0048, 2); tinta_solchi(h)
    else:                       # raccolti: la strega delle erbe, un nodo grande e morbido sulla nuca, ciocche ondulate intorno al viso
        orlo = hl([(0, 47), (26, 41), (48, 28), (64, 14), (80, 7), (96, 1), (112, -20), (135, -33), (180, -37)]); S = [cap(orlo, 0.026)]; RG = 9.0
        NL, NO = 47, 180; B0 = surf(NL, NO, 0.030); AX = vers(NL, NO); BU = B0 + AX * 0.088; u_ = V(1, 0, 0); v_ = AX.cross(u_).normalized()
        for s in (-1, 1):
            for k in range(13):      # dall'attaccatura al nodo, morbidi e un po' gonfi
                lo0 = 4 + 13.5 * k; la0 = orlo(lo0) + 1.0; gonfio = (0.016 * max(0, 1 - lo0 / 80)) if k else -0.016; w = (0.006, -0.004, 0.002)[k % 3]
                S.append(sweep('l', [via(la0, RG * (1 - lo0 / 176) + s * lo0, NL, NO, t, o_ + w) for t, o_ in ((0, 0.004), (0.14, 0.036 + gonfio), (0.34, 0.052 + gonfio), (0.58, 0.050 + 0.5 * gonfio), (0.80, 0.044), (0.96, 0.050))], lambda t: 0.0345 * (0.62 + 0.45 * math.sin(math.pi * min(1, 0.12 + t))) * lerp(0.42, 1.0, smooth(t / 0.16)), None, 1.35, out, 14, 6))
        palla = lambda la, fi, r: BU + AX * (r * math.sin(la)) + (u_ * math.cos(fi) + v_ * math.sin(fi)) * (r * math.cos(la)); S.append(ell('b', BU, (0.100, 0.100, 0.100)))
        for i in range(9):       # il nodo: nove ciocche che girano verso il centro, come una rosa
            a0 = 2 * math.pi * i / 9; S.append(sweep('l', [palla(lerp(-1.0, 1.42, t), a0 + 2.3 * t, 0.128 + 0.010 * math.sin(math.pi * t)) for t in (j / 9 for j in range(10))], lambda t: 0.0440 * (0.72 + 0.34 * math.sin(math.pi * min(1, 0.1 + t))) * (1 - 0.55 * smooth((t - 0.55) / 0.45)), None, 1.25, lambda p: V(*p) - BU, 14, 4))
        for c_ in (0, 1): S.append(sweep('l', [BU + AX * (-0.062 + 0.020 * math.sin(t * 22 * math.pi + c_ * math.pi)) + (u_ * math.cos(2 * math.pi * t) + v_ * math.sin(2 * math.pi * t)) * (0.122 + 0.020 * math.cos(t * 22 * math.pi + c_ * math.pi)) for t in (j / 88 for j in range(89))], 0.0215, None, 1.0, None, 12, 1))      # un cordoncino ritorto intorno
        for s in (-1, 1):        # la frangia si apre in due, morbida
            for k in range(6):
                q = 0.007 * (k % 2); S.append(sweep('l', [surf(66 + 2.6 * k, RG + s * 0.4, 0.040), surf(56 + 1.6 * k, RG + s * (11 + 3.6 * k), 0.062 + q), surf(40 + 1.6 * k, RG * 0.5 + s * (29 + 4.2 * k), 0.056 + q), surf(26 - 1.0 * k, s * (44 + 4.4 * k), 0.042 + q), surf(13 - 4.6 * k, s * (55 + 3.6 * k), 0.034 + q), surf(5 - 7 * k, s * (53 + 3.8 * k), 0.046)], lambda t: 0.0200 * (0.66 + 0.46 * math.sin(math.pi * min(1, 0.10 + t))) * max(0.06, (1 - smooth((t - 0.60) / 0.40)) ** 0.8), None, 1.22, out))
            S.append(sweep('l', [surf(20, s * 62, 0.040), surf(-2, s * 67, 0.044), surf(-20, s * 62, 0.040), surf(-36, s * 64, 0.050), surf(-47, s * 58, 0.060), surf(-56, s * 64, 0.086)], lambda t: 0.0200 * (0.7 + 0.4 * math.sin(math.pi * min(1, 0.1 + t))) * max(0.08, (1 - smooth((t - 0.6) / 0.4)) ** 0.8), None, 1.25, out))      # una ciocca ondulata accanto alla guancia
            S.append(sweep('l', [surf(-20, s * 118, 0.030), surf(-36, s * 122, 0.040), surf(-50, s * 114, 0.052), surf(-60, s * 122, 0.080)], lambda t: 0.0150 * max(0.08, (1 - smooth((t - 0.5) / 0.5)) ** 0.8), None, 1.2, out))
        h = finish(S, 0.0050, 2); tinta_solchi(h, None, 0.0050)
elif HAIR == 'onda':       # l'astronomo delle comete: mossi e pieni, riga di lato, punte che girano in fuori; da una stellina d'oro parte la ciocca d'argento, come la coda di una cometa
    orlo = hl([(0, 50), (26, 46), (48, 33), (62, 17), (72, 2), (80, -2), (92, 4), (104, 2), (116, -12), (135, -28), (160, -35), (180, -37)]); S = [cap(orlo, 0.030)]; riga = lambda p: ang(lerp(13, 2, p), lerp(49, 124, p)); q_ = random.Random(4)
    for k in range(19):      # la nuca: ciocche che si aprono a ventaglio sul collo, lunghezze diverse
        lo = 96 + 9.3 * k; g = 1 if k % 2 else -1; e = (k * 7) % 5; y1, r1 = (1.094, 1.040, 1.070, 1.026, 1.056)[e], (0.312, 0.300, 0.322, 0.288, 0.306)[e]
        S.append(ciocca([surf(46, lo, 0.030), surf(26, lo + 4 * g, 0.056), surf(5, lo - 3 * g, 0.062), surf(-14, lo + 3 * g, 0.054), appesa(lo + 2 * g, 0.258, 1.135), appesa(lo - 2 * g, 0.264, lerp(1.135, y1, 0.62)), appesa(lo + 5 * g, r1, y1)], 0.0250, 1.35, 0.17, fine=0.36))
    for p, lo, la, w in ((0.05, -66, -9, 0.022), (0.15, -81, -20, -0.020), (0.25, -95, -6, 0.022), (0.36, -109, -26, -0.022), (0.47, -123, -10, 0.024), (0.58, -137, -29, -0.022), (0.69, -151, -13, 0.024), (0.80, -165, -31, -0.022), (0.91, -179, -15, 0.024), (0.06, 78, -13, -0.020), (0.18, 92, -24, 0.020), (0.31, 106, -9, -0.022), (0.45, 120, -27, 0.022), (0.59, 134, -12, -0.024), (0.74, 148, -30, 0.022), (0.88, 163, -14, -0.024)):
        S.append(ciocca(scorre(riga(p), (la, lo), gonfia(0.084, 0.066, 0.104), w, 0.06, 1.25, 11), 0.0310, 1.30, 0.14, fine=0.38))
    for p, lo, la, w in ((0.10, -74, 12, -0.020), (0.28, -101, 9, 0.022), (0.46, -130, 13, -0.022), (0.64, -158, 8, 0.022), (0.84, 176, 12, -0.022), (0.66, 141, 10, 0.022), (0.38, 113, 13, -0.020), (0.16, 86, 10, 0.020)):      # lo strato di sopra: ciocche piu' sottili e piu' corte, con la punta alzata
        S.append(ciocca(scorre(riga(p), (la, lo), gonfia(0.102, 0.090, 0.114), w, 0.30, 1.10, 10), 0.0210, 1.30, 0.19, fine=0.34))
    F = ([(50, 12, .020), (58, 0, .068), (50, -20, .090), (36, -36, .084), (22, -46, .066), (10, -49, .056), (0, -47, .055), (-9, -52, .068), (-13, -61, .088)], 0.0290), ([(51, 11, .020), (58, -4, .072), (48, -16, .092), (34, -27, .082), (22, -31, .064), (13, -29, .055), (6, -33, .058), (2, -41, .072)], 0.0250), ([(50, 11, .020), (55, 1, .066), (45, -7, .080), (33, -14, .070), (23, -15, .057), (16, -12, .050), (11, -15, .052), (8, -21, .062)], 0.0195), ([(49, 12, .020), (52, 7, .058), (42, 2, .068), (31, 0, .060), (22, 3, .051), (16, 5, .048), (11, 2, .050)], 0.0130), \
        ([(50, 15, .020), (56, 25, .062), (48, 40, .080), (35, 51, .076), (20, 56, .062), (6, 56, .053), (-6, 53, .052), (-16, 57, .063), (-21, 66, .084)], 0.0280), ([(49, 15, .020), (52, 22, .058), (43, 31, .070), (31, 38, .064), (21, 39, .053), (14, 36, .048), (8, 39, .052), (5, 46, .063)], 0.0190), ([(40, -53, .030), (27, -64, .066), (10, -70, .066), (-6, -66, .054), (-20, -63, .052), (-31, -68, .067), (-36, -78, .094)], 0.0245), ([(24, 66, .036), (8, 72, .062), (-8, 68, .054), (-21, 65, .052), (-32, 70, .068), (-37, 80, .096)], 0.0230)
    for P, r in F: S.append(ciocca([surf(*q) for q in P], r, 1.28, 0.15, fine=0.36))      # la frangia, pettinata di lato e mossa, e le ciocche davanti alle orecchie
    h = pulisci(finish(S, 0.0042, 2)); tinta_solchi(h, None, 0.0044); h['conta'] = 1.35
    co_ = lambda da, a_: [(43 + da, 29 + 0.2 * a_, 0.072), (41 + da, 45 + a_, 0.096), (32 + da, 62 + a_, 0.102), (20 + da, 78 + a_, 0.096), (8 + da, 93 + a_, 0.090), (-4 + da, 108 + a_, 0.090), (-15 + da, 123 + a_, 0.086)]; S = []
    for da, a_, r, (lo1, r1, y1), f_ in ((0, 0, 0.0250, (161, 0.376, 1.058), 0.42), (7.5, 2, 0.0185, (152, 0.392, 1.108), 0.38), (-7.5, -2, 0.0190, (147, 0.330, 1.022), 0.38), (3.5, 1, 0.0165, (172, 0.360, 1.086), 0.40)):      # quattro ciocche vicine che si aprono in quattro punte
        S.append(ciocca([surf(*q) for q in co_(da, a_)] + [appesa(lerp(123 + a_, lo1, 0.45), 0.296 + 0.0006 * da, 1.130 + 0.0030 * da), appesa(lerp(123 + a_, lo1, 0.78), lerp(0.300, r1, 0.45), lerp(1.128 + 0.003 * da, y1, 0.55)), appesa(lo1, r1, y1)], r, 1.12, 0.16, fine=f_, picco=0.16))
    co = pulisci(fuse('capelli_cometa', S, 0.0036, 1, hairm)); tinta_solchi(co, ('#7f88b8', '#dde2f3', '#ffffff'), 0.0032); co['conta'] = 1.5
elif HAIR in ('caschetto', 'codini'):
    S = [cap(hl([(0, 46), (28, 38), (52, 18), (72, -12), (95, -34), (180, -38)]), 0.04)]
    for s in (-1, 1):
        for k, (pl, lo) in enumerate(((50, 58), (60, 74), (72, 92), (84, 112), (89, 134), (89, 156), (89, 176))):
            S.append(lock([surf(pl, s * 2.5, 0.022), surf(50 - 3 * k, s * (26 + 12 * k), 0.052), surf(12, s * lo, 0.06), surf(-22, s * lo, 0.062), surf(-44, s * (lo - 3), 0.035)], 0.047, 1.55, 0.1))
        S.append(lock([surf(62, s * 3, 0.03), surf(46, s * 14, 0.06), surf(28, s * 34, 0.045), surf(17, s * 47, 0.02)], 0.033, 1.5))
    for lo in (() if WHO == 'piratessa' else range(130, 231, 20)): S.append(lock([surf(88, lo, 0.034), surf(66, lo, 0.056), surf(30, lo, 0.062), surf(-8, lo, 0.058), surf(-40, lo, 0.045)], 0.052, 1.7, 0.1))
    finish(S)
    if HAIR == 'codini':
        for s in (-1, 1):
            c = surf(48, s * 52, 0.085); b = ell('codino' + ('_L' if s > 0 else '_R'), c, (0.098, 0.09, 0.098), hairm); paint(b, lambda x, y, z: mix(hexc(PAL[1]), hexc(PAL[2]), 0.45 * smooth((y - c.y) / 0.08)))
            torus('elastico', surf(48, s * 52, 0.03), 0.07, 0.07, 0.016, orange, V(0, 1, 0).rotation_difference(out(c).normalized()).to_euler())
else:                       # lunghi, con riga centrale e punte arricciate
    elf = WHO == 'elfo'; S = [cap(hl([(0, 48), (28, 40), (52, 22), (72, 14), (95, 8), (120, -30), (180, -38)] if elf else [(0, 48), (28, 40), (52, 20), (72, -14), (95, -34), (180, -38)]), 0.04)]
    for s in (-1, 1):
        for k, (pl, lo) in enumerate(((52, 60), (62, 76), (74, 94), (86, 114), (89, 136), (89, 158))):
            P0 = surf(pl, s * 2.5, 0.022)
            if elf and k < 3: S.append(lock([P0, surf(52, s * (28 + 13 * k), 0.05), surf(26, s * (66 + 14 * k), 0.045), surf(14, s * (102 + 12 * k), 0.05)], 0.044, 1.5, 0.12)); continue
            S.append(lock([P0, surf(50 - 3 * k, s * (26 + 13 * k), 0.052), surf(12, s * lo, 0.056), surf(-24, s * (lo + 3), 0.05), surf(-46, s * (lo + 4), 0.052)] + ([V(s * 0.262, 0.965, 0.115), V(s * 0.225, 0.90, 0.15)] if k == 0 else []), 0.046, 1.55, 0.12 if k else 0.03))
    P_ = lambda a, rx, rz, y, z0: V(rx * math.sin(a), y, z0 + rz * math.cos(a))
    for i in range(8):          # strato interno: riempie, piu' corto
        lo = 118 + 17.7 * i; a = math.radians(lo); S.append(lock([surf(30, lo, 0.02), surf(-30, lo, 0.036), P_(a, 0.27, 0.20, 0.88, -0.09), P_(a, 0.265, 0.17, 0.72, -0.10), P_(a, 0.27, 0.17, 0.60, -0.12)], 0.05, 1.5, 0.05))
    for i, (lo, y1, w) in enumerate(((112, 0.60, 1), (132, 0.50, -1), (153, 0.56, 1), (173, 0.45, -1), (194, 0.52, 1), (214, 0.47, -1), (232, 0.55, 1), (249, 0.60, -1))):   # strato esterno: ciocche a S
        a = math.radians(lo); u = 0.13 * w
        S.append(sweep('l', [surf(40, lo, 0.03), surf(-22, lo + 3 * w, 0.064), P_(a + u * 0.4, 0.315, 0.262, 0.92, -0.10), P_(a - u, 0.315, 0.235, 0.77, -0.125), P_(a + u * 0.6, 0.335, 0.24, y1 + 0.09, -0.15), P_(a + u * 1.9, 0.365, 0.272, y1, -0.185), P_(a + u * 2.9, 0.38, 0.30, y1 + 0.045, -0.205)],
                       lambda t: 0.056 * (0.55 + 0.6 * math.sin(math.pi * min(1, 0.1 + t * 0.95)) ** 0.8) * max(0.05, (1 - smooth((t - 0.62) / 0.38)) ** 0.75), None, 1.35, out))
    for lo in (() if WHO == 'piratessa' else range(130, 231, 20)): S.append(lock([surf(88, lo, 0.034), surf(66, lo, 0.056), surf(30, lo, 0.062), surf(-8, lo, 0.058), surf(-40, lo, 0.045)], 0.052, 1.7, 0.1))
    if HAIR == 'chignon':
        S += [ell('b', surf(70, 180, 0.13), (0.105, 0.095, 0.105)), sweep('b', [surf(74, 180, 0.03), surf(70, 180, 0.13)], 0.06), lock([surf(64, 4, 0.03), surf(48, 22, 0.075), surf(22, 40, 0.06), surf(-8, 47, 0.05), surf(-30, 46, 0.03)], 0.03, 1.4)]
    finish(S, 0.006, 3, not elf)

if WHO == 'lei':            # cerchietto con la cresta da calopsita e orecchini
    sweep('cerchietto', [surf(la, s * lo, off) for s, giro in ((1, 1), (-1, -1)) for la, lo, off in ((12, 88, 0.030), (24, 87, 0.078), (40, 84, 0.091), (60, 79, 0.091), (82, 60, 0.090))[::giro]], 0.013, yellow, 1.7, out)
    top = surf(86, 0, 0.07); fm = mat('cresta', '#ffffff', 0.28, 0.8, vc=True); ya, yb = hexc('#ffd21a'), hexc('#ff8a14')
    for i in range(5):
        d = (i - 2); f = abs(d) / 2; H = 0.23 - 0.07 * f
        o = sweep('piuma_cresta', [top + V(d * 0.02, -0.02, 0.03), top + V(d * 0.034, H * 0.55, 0.055), top + V(d * 0.05, H, 0.0), top + V(d * 0.06, H * 1.08, -0.085)], lambda t: 0.004 + 0.021 * math.sin(math.pi * (0.16 + 0.8 * t)) ** 0.9, fm, 1.0, (0, 0.3, 1))
        paint(o, lambda x, y, z: mix(ya, yb, smooth((y - top.y - 0.10) / 0.13)))
if WHO in ('lei', 'piratessa'):
    for s in (-1, 1): torus('orecchino', surf(-32, s * 63, 0.03) + V(0, -0.02, 0), 0.028, 0.028, 0.0065, gold, (math.pi / 2, 0.6 * s, 0), k=10)
