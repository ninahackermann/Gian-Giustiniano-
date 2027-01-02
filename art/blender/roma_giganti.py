"""I due giganti di Roma (pista 90, game/roma_vivo.js), scolpiti con le distanze (attrezzi di scogli.py). Disegno nostro, da due sculture antiche che sono di tutti:
la LUPA di bronzo a cavallo della strada davanti al Vittoriano, con due pulli al posto dei gemelli (in latino «pulli» vuol dire pulcini), e la BOCCA DELLA VERITA' in cima all'ultima salita: si entra dalla bocca.
Assi: x a destra di chi arriva, y in alto (0 = la strada), z verso chi arriva. Metri veri.
blender --background --python roma_giganti.py -- cartella_uscita [only=lupa,pullo,basi,bocca] [insieme]"""
import os, sys
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scogli.py'), encoding='utf-8').read(); exec(compile(_src.replace("__name__ == '__main__'", "False"), 'scogli.py', 'exec')) # its tools, without its stones
SOLE = np.array([1.36, 1.19, 1.04]); _V.clear(); _sch = schermo
def schermo(c, ex=.66): return _sch(c, ex)
MX = np.maximum; MN = np.minimum; TAU = 2 * math.pi
def svolge(o, asp=1., giri=16, minimo=.004, peso=None, zone=None): # opens the shape on a rectangle asp times as wide as high: few great pieces, cut where the shape (without its locks and wrinkles) turns away
    me = o.data; n = len(me.polygons); I = np.empty(n * 3, int); me.polygons.foreach_get('vertices', I); I = I.reshape(-1, 3); V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); q = np.cross(V[I[:, 1]] - V[I[:, 0]], V[I[:, 2]] - V[I[:, 0]]) / 2; ar = np.linalg.norm(q, axis=1)
    e = np.sort(np.concatenate([I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]]), 1); fa = np.tile(np.arange(n), 3); o_ = np.lexsort((e[:, 1], e[:, 0])); e, fa = e[o_], fa[o_]; k = np.flatnonzero((e[1:] == e[:-1]).all(1)); A, B_ = fa[k], fa[k + 1]; lung = np.linalg.norm(V[e[k, 0]] - V[e[k, 1]], axis=1); U = q.copy()
    for _ in range(giri): s = U.copy(); np.add.at(s, A, U[B_]); np.add.at(s, B_, U[A]); U = s / 3
    D_ = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float); lab = (vN(U) @ D_.T).argmax(1); zo = zone(V[I].mean(1)).astype(int) if zone else np.zeros(n, int) # (zone: where a great shape is cut in any case, or its largest piece would not fit)
    def pezzi_(): # the pieces: faces that touch and look the same way
        c = np.arange(n); ok = (lab[A] == lab[B_]) & (zo[A] == zo[B_])
        while True:
            m = np.minimum(c[A[ok]], c[B_[ok]]); d = c.copy(); np.minimum.at(d, A[ok], m); np.minimum.at(d, B_[ok], m); d = d[d]
            if (d == c).all(): return c
            c = d
    for _ in range(40): # small pieces go to the neighbour with whom they share most
        c = pezzi_(); S_ = np.bincount(c, ar, n); picc = S_[c] < minimo * ar.sum(); w = np.zeros((n, 6)); f = lab[A] != lab[B_]; np.add.at(w, (c[A[f]], lab[B_[f]]), lung[f]); np.add.at(w, (c[B_[f]], lab[A[f]]), lung[f]); cand = np.flatnonzero((S_ > 0) & (S_ < minimo * ar.sum()) & (w.sum(1) > 0))
        if not len(cand): break
        cand = cand[np.argsort(S_[cand])][:max(1, len(cand) // 3)]; nuovo = np.full(n, -1); nuovo[cand] = w[cand].argmax(1); m = nuovo[c] >= 0; lab[m] = nuovo[c][m]
    c = pezzi_(); no = vN(q)
    for giro_ in range(4): # what turns its back to its own piece, or lies behind another part of it, becomes a piece of its own
        d_ = D_[lab]; su = np.where(np.abs(d_[:, 1:2]) > .5, A3(0, 0, -1), A3(0, 1, 0)); de_ = np.cross(su, d_); x, y, z = ((V[I] * r_[:, None]).sum(2) for r_ in (de_, su, d_)); pa = math.sqrt(ar.sum()) / 420; L = np.ceil(np.maximum(np.ptp(x, 1), np.ptp(y, 1)) / pa * 1.5).astype(int) + 1; dove, chi_, prof = [], [], []
        for l in np.unique(L): i, j = np.meshgrid(np.arange(l + 1), np.arange(l + 1)); m = i + j <= l; w = np.stack([1 - i[m] / l - j[m] / l, i[m] / l, j[m] / l]); f = np.flatnonzero(L == l); X_, Y_, Z_ = x[f] @ w, y[f] @ w, z[f] @ w; dove.append(np.stack([np.repeat(c[f], w.shape[1]), np.floor(X_ / pa).ravel(), np.floor(Y_ / pa).ravel()], 1).astype(np.int64)); chi_.append(np.repeat(f, w.shape[1])); prof.append(Z_.ravel())
        dove, chi_, prof = np.concatenate(dove), np.concatenate(chi_), np.concatenate(prof); _, inv = np.unique(dove, axis=0, return_inverse=True); inv = inv.ravel(); zb = np.full(inv.max() + 1, -1e9); np.maximum.at(zb, inv, prof); die = np.bincount(chi_, prof < zb[inv] - 2.5 * pa, n) / np.bincount(chi_, minlength=n); F_ = ((no * d_).sum(1) < .24) | (die > .25); k2 = c * 2 + F_; g_ = np.arange(n); ok = k2[A] == k2[B_]
        while True:
            m = np.minimum(g_[A[ok]], g_[B_[ok]]); w = g_.copy(); np.minimum.at(w, A[ok], m); np.minimum.at(w, B_[ok], m); w = w[w]
            if (w == g_).all(): break
            g_ = w
        S_ = np.bincount(g_, ar, n); via = F_ & (S_[g_] > .00020 * ar.sum()); vers = np.stack([np.bincount(g_, q[:, i], n) for i in range(3)], 1); lab = np.where(via, (vers @ D_.T).argmax(1)[g_], lab); c = np.where(via, n + g_, c); g_ = np.arange(n); ok = c[A] == c[B_]
        while True: # (what is left of a piece may have fallen apart: each part on its own)
            m = np.minimum(g_[A[ok]], g_[B_[ok]]); w = g_.copy(); np.minimum.at(w, A[ok], m); np.minimum.at(w, B_[ok], m); w = w[w]
            if (w == g_).all(): break
            g_ = w
        u_, c = np.unique(g_, return_inverse=True); c = c.ravel()
    taglio = {tuple(x) for x in e[k][c[A] != c[B_]].tolist()}; EV = np.empty(len(me.edges) * 2, int); me.edges.foreach_get('vertices', EV); EV = np.sort(EV.reshape(-1, 2), 1); me.edges.foreach_set('use_seam', [tuple(x) in taglio for x in EV.tolist()])
    bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); me.uv_layers.active or me.uv_layers.new(); ce = V[I].mean(1); X1 = vN(V[I[:, 1]] - V[I[:, 0]]); X2 = np.cross(no, X1); w1, w2 = V[I[:, 1]] - V[I[:, 0]], V[I[:, 2]] - V[I[:, 0]]; G_ = np.linalg.pinv(np.stack([np.stack([(w1 * X1).sum(1), (w2 * X1).sum(1)], 1), np.stack([(w1 * X2).sum(1), (w2 * X2).sum(1)], 1)], 1)); prove = []
    def sforzo(T): # for each piece: how far its picture is from the true shape (1 = nothing is stretched), a triangle folded over costs fifty
        T = T.copy(); u = np.stack([T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]], 2); de = u[:, 0, 0] * u[:, 1, 1] - u[:, 0, 1] * u[:, 1, 0]; segno = np.sign(np.bincount(c, de, n))[c]; ka = np.sqrt(np.bincount(c, ar, n) / np.maximum(np.bincount(c, np.abs(de) / 2, n), 1e-12))[c]; J = u @ G_ * ka[:, None, None]; f2 = (J ** 2).sum((1, 2)); d2 = (J[:, 0, 0] * J[:, 1, 1] - J[:, 0, 1] * J[:, 1, 0]) * segno; e = np.where(d2 > 1e-3, np.minimum(f2 * (1 + 1 / np.maximum(d2, 1e-3) ** 2) / 4, 50), 50); return np.bincount(c, e * ar, n) / np.maximum(np.bincount(c, ar, n), 1e-12), T * np.where(segno < 0, -1, 1)[:, None, None] * np.array([1, 0]) + T * np.array([0, 1]), ka
    d_ = D_[lab]; su = np.where(np.abs(d_[:, 1:2]) > .5, A3(0, 0, -1), A3(0, 1, 0)); de_ = np.cross(su, d_); prove.append(('piana', np.stack([(V[I] * de_[:, None]).sum(2), (V[I] * su[:, None]).sum(2)], 2)))
    for me_, k_ in (('ANGLE_BASED', {}), ('MINIMUM_STRETCH', {'no_flip': True, 'iterations': 120})):
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.unwrap(method=me_, fill_holes=True, margin=.002, **k_); bpy.ops.object.mode_set(mode='OBJECT'); uv = np.empty(len(me.loops) * 2); me.uv_layers.active.data.foreach_get('uv', uv); prove.append((me_[:3], uv.reshape(-1, 3, 2)))
    if 'spia' in ARG:
        for m_, T_ in prove: e_ = sforzo(T_)[0]; u_ = np.unique(c); dice('prova', m_, 'finito', bool(np.isfinite(T_).all()), 'buoni', int((e_[u_] < 1.3).sum()), 'di', len(u_), 'pessimi', int((e_[u_] > 5).sum()), 'facce dei pezzi pessimi', np.bincount(c)[u_[e_[u_] > 5]][:8].tolist())
    vi = np.empty(len(me.loops), int); me.loops.foreach_get('vertex_index', vi); N = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('normal', N); R_ = [(m, *sforzo(T)) for m, T in prove]; E_ = np.stack([r[1] for r in R_]); E_[0] *= .93; sce = E_.argmin(0)[c]; T = np.stack([r[2] for r in R_])[sce, np.arange(n)].copy(); u = np.unique(c); dice('scelte', {r[0]: int((E_.argmin(0)[u] == i).sum()) for i, r in enumerate(R_)}, 'sforzo medio %.2f' % ((E_.min(0)[c] * ar).sum() / ar.sum()), 'il peggiore %.2f' % E_.min(0)[u].max())
    ar2 = np.abs(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])) / 2; vede = np.zeros(n, bool)
    for e_ in [(x, 5.6, z) for z in (150, 60, 32, 18, 9) for x in (-6, 0, 6)]: w = A3(*e_) - ce; vede |= (no * w).sum(1) > .06 * np.linalg.norm(w, axis=1)
    for h in np.unique(c): m = c == h; T[m] *= math.sqrt(ar[m].sum() / max(ar2[m].sum(), 1e-12)) * (.30 + .70 * min(1, 1.25 * (ar[m] * vede[m]).sum() / ar[m].sum())) * (peso(h, c, ce, no, ar) if peso else 1)
    T = impacca(T, c, asp); z = T * (asp, 1); x, y = z[:, 1] - z[:, 0], z[:, 2] - z[:, 0]; s = (x[:, 0] * y[:, 1] - x[:, 1] * y[:, 0]) / 2; dice('pezzi', len(np.unique(c)), 'foglio usato %.2f' % (np.abs(s).sum() / asp), 'rovesciati', int((s < 0).sum()), 'punti per metro su 1024 di altezza: %.1f' % (1024 * math.sqrt(np.abs(s).sum() / ar.sum()))); return V, N.reshape(-1, 3), T.reshape(-1, 2), vi, np.arange(n * 3).reshape(-1, 3)
def impacca(T, c, asp, H=384, angoli=12): # the pieces as close together as they go: each tried in twelve directions, the largest first, by overlaps counted with waves
    W = round(H * asp); K = np.unique(c); A_ = {h: np.abs(np.cross(T[c == h][:, 1] - T[c == h][:, 0], T[c == h][:, 2] - T[c == h][:, 0])).sum() / 2 for h in K}; K = sorted(K, key=lambda h: -A_[h]); tot = sum(A_.values()); s = math.sqrt(.86 * H * W / tot)
    def ombra(t): # the cells a piece covers, with a margin of one
        L = np.ceil(np.linalg.norm(t - np.roll(t, 1, 1), axis=2).max(1) * 1.5).astype(int) + 1; w = (t.max((0, 1)) + 3).astype(int); m = np.zeros((w[1], w[0]), bool)
        for l in np.unique(L): i, j = np.meshgrid(np.arange(l + 1), np.arange(l + 1)); k = i + j <= l; i, j = i[k] / l, j[k] / l; q = t[L == l]; p = (q[:, None, 0] + i[None, :, None] * (q[:, None, 1] - q[:, None, 0]) + j[None, :, None] * (q[:, None, 2] - q[:, None, 0])).reshape(-1, 2).astype(int); m[p[:, 1], p[:, 0]] = True
        g = m.copy(); g[1:] |= m[:-1]; g[:-1] |= m[1:]; f = g.copy(); f[:, 1:] |= g[:, :-1]; f[:, :-1] |= g[:, 1:]; return f
    giro_ = 0
    while True:
        occ = np.zeros((H, W), f4); R = np.empty_like(T); ok = True; kx, ky = ((1, .35), (.35 * asp, 1), (1, 1), (1, .05))[giro_ % 4]
        for h in K:
            m = c == h; t0 = T[m] * s; best = None; fo = np.fft.rfft2(occ)
            for a in range(angoli):
                an = TAU * a / angoli; t = t0 @ np.array([[math.cos(an), math.sin(an)], [-math.sin(an), math.cos(an)]]); t = t - t.min((0, 1)) + 1.2
                if t[..., 0].max() + 3 > W or t[..., 1].max() + 3 > H: continue
                g = ombra(t); z = np.fft.irfft2(fo * np.conj(np.fft.rfft2(g.astype(f4), (H, W))), (H, W))[:H - g.shape[0] + 1, :W - g.shape[1] + 1]; li = np.argwhere(z < .5)
                if not len(li): continue
                co = (li[:, 1] + g.shape[1]) * kx + ky * (li[:, 0] + g.shape[0]); i = co.argmin()
                if best is None or co[i] < best[0]: best = (co[i], li[i], t, g)
            if best is None:
                if 'spia' in ARG: q_ = t0.reshape(-1, 2); dice('non entra', K.index(h), 'di', len(K), 'largo', np.ptp(q_, 0).round(1), 'scala %.3f' % s, 'foglio', (W, H), 'pieno %.2f' % (occ > 0).mean())
                ok = False; break
            _, (y, x), t, g = best; occ[y:y + g.shape[0], x:x + g.shape[1]] += g; R[m] = t + (x, y)
        if ok: return R / (W, H)
        giro_ += 1
        if giro_ % 4 == 0: s *= .965 # (four ways of filling the sheet, then a little smaller)
def loc(X, Y, Z, C, E): x, y, z = X - C[0], Y - C[1], Z - C[2]; return [x * e[0] + y * e[1] + z * e[2] for e in E] # the same place, seen from a piece that is turned
def fus_(k, *L):
    d = L[0]
    for q in L[1:]: d = fus(d, q, k)
    return d
# ---------------- LA LUPA. She stands across the road, the head to the left of who arrives, turned towards them; the legs on two plinths, 28 m apart
KH = 1.16; HC = A3(-23.8, 34.0, 2.6); HF = vN(A3(.16, -.26, .95)); HU = vN(A3(.05, 1., .0) - HF * (A3(.05, 1., .0) @ HF)); HR = np.cross(HU, HF); HE = (HR, HU, HF) # the head: where it is, and its own axes (right, up, forwards)
COLLO_ = [A3(-16.2, 23.0, 0), A3(-19.6, 26.9, .25), A3(-22.0, 30.2, 1.0), A3(-23.4, 32.8, 2.0)] # the neck, from the shoulders to the head
def lungo_collo(X, Y, Z): # 0..1 along the neck, and the angle round it
    best = None; L = [np.linalg.norm(b - a) for a, b in zip(COLLO_, COLLO_[1:])]; tot = sum(L); s0 = 0
    for a, b, l in zip(COLLO_, COLLO_[1:], L):
        d = (b - a) / l; t = np.clip((X - a[0]) * d[0] + (Y - a[1]) * d[1] + (Z - a[2]) * d[2], 0, l); q = np.sqrt((X - a[0] - t * d[0]) ** 2 + (Y - a[1] - t * d[1]) ** 2 + (Z - a[2] - t * d[2]) ** 2); u = vN(A3(d[1], -d[0], 0)); w = np.cross(d, u); an = np.arctan2((X - a[0]) * w[0] + (Y - a[1]) * w[1] + (Z - a[2]) * w[2], (X - a[0]) * u[0] + (Y - a[1]) * u[1] + (Z - a[2]) * u[2])
        if best is None: best = [q, (s0 + t) / tot, an]
        else: m = q < best[0]; best = [np.where(m, q, best[0]), np.where(m, (s0 + t) / tot, best[1]), np.where(m, an, best[2])]
        s0 += l
    return best
def ciuffi(a, b, curva=.34): # rows of locks like little flames, the point of each over the roots of the next row: 0..1 how high; a = how many rows along, b = how many locks across
    k = np.floor(a); h = np.zeros(np.broadcast(a, b).shape, f4)
    for j in (0, 1): # this row; the points of the row before
        q = a - k + j; u = b + .5 * ((k - j) % 2) - curva * np.sin(np.clip(q, 0, 1.4) * 2.2) * (.35 + .5 * q); v = (u - np.floor(u) - .5) * 2; w = .98 * np.sqrt(MX(1 - (q / 1.36) ** 2.6, 0)) + 1e-4; e = np.sqrt(MX(1 - (v / w) ** 2, 0)); h = MX(h, e ** .75 * (.30 + .70 * sm(.0, .95, q)) * (1 - .20 * sm(.20, .0, np.abs(v / w - .12)) * sm(.15, .5, q)))
    return h
def occhio_l(x, b): ob = (b - .70) - .05 * (x - 1.60); return MX(ob - .56 + .44 * (x - 1.58) ** 2, -ob - .46 + .36 * (x - 1.62) ** 2) # the almond of the eye: below 0 the eye is open
def pupilla(x, b): return np.sqrt((x - 1.54) ** 2 + ((b - .74) - .05 * (x - 1.60)) ** 2)
def testa_(a, b, c, fine=False): a, b, c = a / KH, b / KH, c / KH; return KH * testa1(a, b, c, fine)
NASO, NASR = (0, -.40, 8.02), (.70, .50, .56)
def testa1(a, b, c, fine=False): # the head, in its own axes: a to the right, b up, c forwards
    x = np.abs(a); d = ell_(x, b, c, (0, .80, -.45), (3.20, 2.95, 3.55)); d = fus(d, ell_(x, b, c, (1.95, -.95, .75), (1.62, 1.90, 2.35)), 1.3)
    mu = cap_(x, b, c, (.62, -.85, 2.2), (.36, -1.22, 7.15), 1.30, .70); mu = fus(mu, cap_(x, b, c, (0, .30, 2.5), (0, -.62, 7.45), .84, .50), .6); d = fus(d, mu, .9) # the muzzle: long, with a flat bridge
    d = fus(d, cap_(x, b, c, (.46, -2.30, 1.3), (.20, -2.36, 6.35), 1.05, .50), .26) # the lower jaw
    d = fus(d, cap_(x, b, c, (.86, 2.34, 2.22), (2.86, 1.80, 1.12), .38, .30), .80) # the brow: high on the inside, she is a mother
    d = tag(d, -ell_(x, b, c, (1.66, .66, 3.55), (1.20, .86, 1.00)), .50); d = fus(d, ell_(x, b, c, (1.62, .70, 2.42), (1.04, .88, .98)), .08) # where the eye lies, and the eye
    d = fus(d, ell_(a, b, c, NASO, NASR), .26) # the nose
    # ears: pricked, hollow in front
    ea, eb = A3(2.00, 2.75, -.55), A3(3.15, 7.05, -.05); ax = vN(eb - ea); al = (x - ea[0]) * ax[0] + (b - ea[1]) * ax[1] + (c - ea[2]) * ax[2]; t = np.clip(al / np.linalg.norm(eb - ea), 0, 1); w = 1.56 * (1 - t ** 1.8) * (.80 + .55 * np.minimum(t * 3, 1) * (1 - t)) + .24; px, py, pz = x - ea[0] - al * ax[0], b - ea[1] - al * ax[1], c - ea[2] - al * ax[2]; side = vN(A3(ax[1], -ax[0], 0)); ps = px * side[0] + py * side[1] + pz * side[2]; pf = pz
    L_ = np.linalg.norm(eb - ea); o = tag(np.sqrt((ps / w) ** 2 + (pf / (.40 * w + .22)) ** 2) * .62 * w - .62 * w, al - L_, .55); o = MX(o, -al - 1.2); cavo = (np.sqrt((ps / (w * .66)) ** 2 + ((pf - .62 * w - .12) / (.50 * w)) ** 2) - 1) * .5 * w + .5 * sm(.72, .95, t); o = tag(o, -cavo, .12); d = fus(d, o, .42)
    # the ruff of the cheeks: three great locks a side, one over the other
    for i, (p, q, r0, r1) in enumerate((((2.5, .4, .1), (4.5, -.9, -2.0), 1.15, .16), ((2.45, -1.0, .2), (4.5, -2.7, -1.5), 1.15, .16), ((2.0, -2.3, .4), (3.5, -4.5, -.7), 1.05, .16))): d = fus(d, cap_(x, b, c, p, q, r0, r1), .30)
    if fine:
        oc = ell_(x, b, c, (1.62, .70, 2.42), (1.04, .88, .98)); palp = occhio_l(x, b); vi = sm(.55, .25, oc) * sm(2.0, 2.3, c); d = d - .17 * vi * sm(-.01, .07, palp) * sm(.44, .18, palp); pup = pupilla(x, b); d = d + .10 * sm(.36, .28, pup) * vi + .05 * sm(.05, .015, np.abs(pup - .58)) * vi * sm(.05, -.02, palp) # the lids, the ring and the pupil cut in the bronze
        bo = -1.90 - .085 * (c - 3.) + .13 * np.sin((c - 1.6) * .8) + .60 * sm(2.6, 1.1, c); d = d + .24 * sm(.17, .03, np.abs(b - bo)) * sm(1.0, 1.7, c) * sm(-.9, -.1, d) # the mouth
        na = np.sqrt(((x - .37) / .24) ** 2 + ((b + .52) / .20) ** 2); d = d + .16 * sm(1.1, .5, na) * sm(7.8, 8.1, c) + .06 * sm(.09, .02, x) * sm(7.4, 7.9, c) * sm(-.3, -.7, b) # nostrils, and the line under the nose
        for k in range(3): d = d + .03 * sm(.075, .02, np.sqrt((c - 5.3 - .55 * k) ** 2 + (b + 1.05 + .10 * k + .32 * (k % 2)) ** 2)) * (x > .6) # where the whiskers grow
        pe = sm(3.6, 1.2, c) * sm(.6, 1.0, oc) * sm(-.4, .6, np.sqrt((x - 2.3) ** 2 + (b - 4.2) ** 2) - 2.0); d = d - .10 * pe * (ciuffi((3.9 - c) * .62 + .3 * x, np.arctan2(x * np.sign(a + 1e-6), b + .8) * 18 / TAU) - .45) # short hair
    return d
def gamba(X, Y, Z, L, kz=1.): return filo(X, Y, Z, L, kz, .9)
def zampa(X, Y, Z, c, fine, s=1.16): # a paw: four toes forwards (towards -x), the claws
    return s * zampa1((X - c[0]) / s, (Y - c[1]) / s, (Z - c[2]) / s)
def zampa1(x, y, z):
    d = ell_(x, y, z, (0, .95, 0), (2.05, 1.10, 1.62)); d = tag(d, y + .02, .2)
    for i, q in enumerate((-1.12, -.38, .38, 1.12)): d = fus(d, ell_(x, y, z, (-1.55 + .30 * abs(q) ** 1.5, .62, q), (.98, .66, .44)), .16); d = fus(d, cap_(x, y, z, (-2.30 + .30 * abs(q) ** 1.5, .46, q), (-2.95 + .30 * abs(q) ** 1.5, .14, q), .20, .05), .08)
    return MX(d, -y)
PL = 2.3 # how high the plinths are
ZAMPE = [(-18.2, PL, 3.5), (-21.4, PL, -3.7), (17.0, PL, 3.7), (20.2, PL, -3.9)]
MAMME = [(-8.6, 1.5), (-4.0, 1.7), (.6, 1.8), (5.0, 1.8)]
def lupa0(X, Y, Z, fine=False):
    az = np.abs(Z); d = filo(X, Y, Z, [(-19.2, 22.2, 0, 4.2), (-14.8, 21.0, 0, 6.5), (-7.6, 21.5, 0, 6.15), (.6, 22.9, 0, 4.85), (7.2, 24.0, 0, 3.95), (11.6, 24.0, 0, 4.1), (16.0, 23.2, 0, 4.7)], 1.17, 2.0) # the trunk: deep in the chest, drawn in at the loins
    d = fus(d, ellr(X, Y, az, (-15.3, 21.0, 3.75), (vN(A3(.93, .36, 0)), vN(A3(-.36, .93, 0)), A3(0, 0, 1)), (3.5, 6.3, 2.35)), .9); d = fus(d, ellr(X, Y, az, (-13.9, 17.6, 4.15), (vN(A3(.75, -.66, 0)), vN(A3(.66, .75, 0)), A3(0, 0, 1)), (2.4, 3.9, 1.7)), .8) # shoulder blade, upper arm
    d = fus(d, cap_(X, Y, az, (15.9, 22.6, 2.3), (13.6, 17.2, 3.1), 3.9, 2.55), 1.1); d = fus(d, cap_(X, Y, az, (16.6, 21.0, 2.5), (16.9, 15.2, 3.3), 3.1, 1.75), 1.2); d = fus(d, ell_(X, Y, az, (14.0, 26.9, 2.1), (2.4, 1.3, 1.5)), 1.2) # thigh, the long muscle behind it, and the bone of the hip
    d = fus(d, filo(X, Y, Z, [(-17.0, 23.4, 0, 5.0), (-19.8, 27.0, .25, 4.35), (-22.2, 30.4, 1.0, 3.7), (-23.5, 32.8, 1.9, 3.25)], 1.06, 1.6), 1.8) # the neck
    for z, L in ((3.7, [(-15.6, 18.6, 3.6, 2.3), (-14.9, 15.4, 3.9, 1.85), (-16.2, 11.6, 3.8, 1.50), (-17.0, 8.3, 3.7, 1.42), (-17.3, 6.0, 3.6, 1.14), (-17.6, 3.9, 3.5, 1.34)]), (-3.7, [(-16.2, 18.6, -3.6, 2.3), (-16.8, 15.4, -3.9, 1.85), (-18.6, 11.6, -3.85, 1.50), (-20.0, 8.3, -3.8, 1.42), (-20.5, 6.0, -3.75, 1.14), (-20.8, 3.9, -3.7, 1.34)]),
        (3.9, [(13.4, 17.6, 3.4, 2.5), (13.0, 15.8, 3.7, 2.1), (16.4, 12.4, 3.9, 1.62), (18.9, 9.9, 3.8, 1.30), (18.4, 6.8, 3.75, 1.08), (17.6, 3.9, 3.7, 1.30)]), (-3.9, [(14.8, 18.0, -3.4, 2.5), (15.2, 15.8, -3.8, 2.1), (19.2, 12.4, -4.0, 1.62), (22.0, 9.9, -4.0, 1.30), (21.6, 6.8, -3.95, 1.08), (20.8, 3.9, -3.9, 1.30)])): d = fus(d, gamba(X, Y, Z, L), 1.1)
    d = fus(d, filo(X, Y, Z, [(18.6, 9.6, 3.8, 1.05), (20.2, 11.1, 3.7, .74), (18.9, 15.2, 3.3, .95)], 1., .5), .7); d = fus(d, filo(X, Y, Z, [(21.7, 9.6, -4.0, 1.05), (23.3, 11.1, -3.9, .74), (20.6, 15.2, -3.4, .95)], 1., .5), .7) # the heel of the hind legs
    for c in ZAMPE: d = fus(d, zampa(X, Y, Z, c, fine), .5)
    d = fus(d, filo(X, Y, Z, [(18.6, 25.2, 0, 1.9), (21.9, 24.0, .2, 1.75), (24.0, 20.4, .5, 1.75), (24.7, 15.8, .7, 1.85), (24.5, 11.6, .8, 1.55), (23.9, 8.6, .8, .55)], 1., .9), 1.0) # the tail
    for x, r in MAMME: u = .13 * (x + 8.6); d = fus(d, ell_(X, Y, az, (x, 16.9 + u, 1.95), (r * 1.02, 2.0, 1.42)), .95); d = fus(d, cap_(X, Y, az, (x, 15.0 + u, 2.0), (x, 14.52 + u, 2.05), .42, .36), .26)
    return fus(d, testa_(*loc(X, Y, Z, HC, HE), fine), .9)
def criniera(X, Y, Z): # where the mane is: neck and breast, and a strip along the back; and how its locks lie
    q, t, an = lungo_collo(X, Y, Z); a, b, c = loc(X, Y, Z, HC, HE); k = sm(7.4, 6.0, q) * sm(-.04, .10, t) * MX(sm(1.2, -.2, c), sm(-2.9, -4.1, b)) * sm(3.2, 1.6, b - 1.4 * sm(0, 3, -c))
    petto = sm(-15.8, -18.0, X) * sm(26.5, 24.5, Y) * sm(15.5, 17.5, Y) * sm(2.6, .8, np.abs(Z) - 2.2); cu = ciuffi((1 - t) * 7.4 + .18 * np.cos(an * 3), an * 17 / TAU); cp = ciuffi((27.5 - Y) * .46, Z * .46 + .25); dorso = sm(1.9, 1.1, np.abs(Z)) * sm(25.6, 26.8, Y) * sm(-19, -15, X) * sm(17.5, 14.5, X); cd = ciuffi((X + 20) * .42, Z * .62 + .5)
    return k, cu, petto * (1 - k), cp, dorso * (1 - k), cd
def coda(X, Y, Z): return sm(20.6, 22.3, X) * sm(8.2, 9.2, Y) * sm(25.5, 23.8, Y) * sm(2.6, 2.1, np.sqrt((X - 24.3) ** 2 + (Z - .6) ** 2))
def lupa(X, Y, Z, fine=False):
    d = lupa0(X, Y, Z, fine); k, cu, p, cp, s, cd = criniera(X, Y, Z); co = coda(X, Y, Z); ct = ciuffi((26 - Y) * .31, np.arctan2(Z - .6, X - 24.3) * 7 / TAU, .5); d = d - .62 * k * (cu - .35) - .50 * p * (cp - .35) - .40 * s * (cd - .3) - .46 * co * (ct - .35)
    if fine:
        az = np.abs(Z); ri = sm(-13.5, -11.5, X) * sm(4.5, 2.5, X) * sm(17.0, 18.6, Y) * sm(25.6, 24.0, Y) * (az > 3); d = d - .15 * ri * np.sin((X + .34 * (Y - 21)) * 2.55) # the ribs under the skin
        gi = sm(-12.6, -14.2, X) * sm(-20, -18, X) * sm(15.5, 17.5, Y); d = d + .10 * sm(.34, .06, np.abs(np.sqrt((X + 15.2) ** 2 + ((Y - 20.5) * .62) ** 2) - 3.55)) * (1 - k) * (1 - p) * sm(14, 16, Y) * (az > 2.2) # the line of the shoulder
        ga = sm(3.6, 5.4, Y) * sm(14.5, 11.5, Y) * (X < 21.6); d = d + .075 * ga * np.cos(5 * np.arctan2(Z - np.where(np.abs(X) < 19.2, 3.6, -3.8), X - np.where(X < 0, np.where(Z > 0, -17.6, -20.8), np.where(Z > 0, 17.4, 20.6)) ) + Y * .16) # the tendons of the legs
        d = d - .055 * (fbm(X, Y, Z, 1.1, 3, 41) - .5) - .030 * (rum(X, Y, Z, 4.4, 45) - .5) # the hand of who modelled the wax
    return d
lupa.g = lupa0
# ---------------- I PULLI, al posto dei gemelli: two chicks that ask for food, the beak wide open, the little wings in the air. Feet at y 0, they look at +z
PE = A3(0, 5.72, .28); PK = 1.36; PF = vN(A3(0, .80, .60)); PU = vN(A3(0, .60, -.80)); PR = A3(1, 0, 0); OCP = (.85, .26, .50); OCR = (.34, .48, .48) # the head thrown back (and how much larger than life): where it looks, where its top is
def pullo0(X, Y, Z, fine=False):
    x = np.abs(X); d = ell_(x, Y, Z, (0, 2.35, 0), (1.95, 2.10, 1.80)); d = fus(d, ell_(x, Y, Z, (0, 3.05, .95), (1.20, 1.10, .95)), .7); d = fus(d, cap_(x, Y, Z, (0, 3.5, .08), (0, 5.0, .2), 1.20, 1.10), .7) # the body, the full crop, the neck
    a, b, c = [q / PK for q in loc(X, Y, Z, PE, (PR, PU, PF))]; xa = np.abs(a); corpo = d; d = ell_(xa, b, c, (0, .10, 0), (1.22, 1.13, 1.20))
    for s, l in ((1, .98), (-1, .74)): an = math.radians(37 * s); q = A3(0, .30 * s + math.sin(an) * .50, .62 + math.cos(an) * .32); e = A3(0, .30 * s + math.sin(an) * (.50 + l) - (.10 if s > 0 else 0), .62 + math.cos(an) * (.32 + l) + (.10 if s > 0 else 0)); d = fus(d, cap_(xa * .80, b, c, q, e, .62 if s > 0 else .55, .20), .16) # the beak, open: short and broad
    d = tag(d, -ell_(xa, b, c, (0, .0, 1.22), (.62, .50, .86)), .10); d = fus(d, cap_(xa, b, c, (0, -.20, .7), (0, -.22, 1.42), .24, .17), .08) # the throat, the tongue
    d = fus(d, ell_(xa, b, c, OCP, OCR), .05) # the eyes
    for i in range(3): u = i - 1; p = A3(.24 * u, .98, .08); d = fus(d, cap_(a, b, c, p, p + A3(.34 * u, .98 - .22 * u * u, .34 - .16 * u * u), .20, .11), .12) # the first feathers of the crest
    d = fus(corpo, d * PK, .55)
    w = [(1.45, 3.15, .0, .72), (2.45, 3.85, .10, .86), (3.20, 4.90, .20, .62)]; d = fus(d, filo(x, Y, Z * 1.55, w, 1., .6), .40) # the little wings, up: round as mittens
    for p, q in (((2.95, 4.6, .15), (3.55, 5.75, .25)), ((2.75, 4.1, .12), (3.95, 4.80, .20)), ((2.35, 3.5, .08), (3.60, 3.85, .12))): d = fus(d, cap_(x, Y, Z * 1.4, p, q, .44, .32), .22)
    d = fus(d, cap_(x, Y, Z, (0, 1.3, -1.4), (0, .75, -2.45), .70, .34), .4); d = fus(d, cap_(x, Y, Z, (.88, 1.25, .25), (.95, .42, .45), .62, .40), .35)
    for q in ((.55, .20, 1.75), (1.35, .20, 1.65), (.60, .20, -.75), (1.45, .20, -.55)): d = fus(d, cap_(x, Y, Z, (.95, .30, .45), q, .30, .20), .12)
    return MX(d, -Y)
def pullo(X, Y, Z, fine=False):
    d = pullo0(X, Y, Z, fine)
    if fine:
        a, b, c = [q / PK for q in loc(X, Y, Z, PE, (PR, PU, PF))]; xa = np.abs(a); co = sm(5.0, 4.0, Y) * sm(.5, 1.0, Y); an = np.arctan2(X, Z); d = d - .075 * co * (ciuffi((6.6 - Y) * 2.9 + .25 * np.cos(3 * an), an * 25 / TAU) - .4) # down, in little tufts
        oc = ell_(xa, b, c, OCP, OCR); q = np.sqrt((b - OCP[1]) ** 2 + (c - OCP[2]) ** 2); d = d - .05 * sm(.09, .0, np.abs(q - .54)) * sm(.35, .1, oc); d = d - .025 * (fbm(X, Y, Z, 2.1, 2, 47) - .5) - .035 * sm(.25, .55, oc) * sm(1.5, .8, c) * (np.abs(np.sin(7 * b + 9 * xa + 2.2 * np.sin(5 * c))) - .5)
    return d
pullo.g = pullo0
# ---------------- I BASAMENTI: travertine, with letters of bronze
LET = {'S': (.66, [[(.53, .84), (.44, .95), (.29, 1.0), (.14, .95), (.06, .82), (.09, .67), (.22, .57), (.38, .48), (.50, .36), (.53, .20), (.44, .06), (.28, .0), (.13, .03), (.03, .14)]]), 'P': (.68, [[(.13, 0), (.13, 1)], [(.13, .98), (.34, .97), (.50, .88), (.55, .73), (.49, .58), (.34, .49), (.14, .48)], [(0, 0), (.27, 0)], [(0, 1), (.15, 1)]]),
    'Q': (.98, [[(.42 + .40 * math.cos(t), .50 + .50 * math.sin(t)) for t in np.linspace(0, TAU, 21)], [(.46, .08), (.64, -.07), (.92, -.16)]]), 'R': (.80, [[(.13, 0), (.13, 1)], [(.13, .98), (.34, .97), (.49, .89), (.53, .75), (.47, .61), (.33, .53), (.14, .52)], [(.33, .52), (.60, .03), (.76, .0)], [(0, 0), (.27, 0)], [(0, 1), (.15, 1)]]),
    'V': (.80, [[(.06, 1), (.38, 0)], [(.38, 0), (.70, 1)], [(-.05, 1), (.18, 1)], [(.58, 1), (.81, 1)]]), 'L': (.66, [[(.13, 0), (.13, 1)], [(0, 0), (.56, 0), (.60, .17)], [(0, 1), (.27, 1)]]), 'I': (.36, [[(.13, 0), (.13, 1)], [(0, 0), (.27, 0)], [(0, 1), (.27, 1)]]), '.': (.34, [[(.12, .5), (.13, .5)]])}
def scrive(t, u, v, al, mezzo): # how far the nearest stroke is (below 0: on the letter); t centred on mezzo, al high
    tot = sum(LET[c][0] + .12 for c in t) - .12; x = 0; best = np.full(np.shape(u), 9., f4); u = (u - mezzo) / al + tot / 2; v = v / al
    for c in t:
        for L in LET[c][1]:
            for p, q in zip(L, L[1:]): dx, dy = q[0] - p[0], q[1] - p[1]; h = np.clip(((u - x - p[0]) * dx + (v - p[1]) * dy) / (dx * dx + dy * dy), 0, 1); forte = .085 if c == '.' else .066 if abs(dy) > .8 * abs(dx) else .046; best = MN(best, np.sqrt((u - x - p[0] - h * dx) ** 2 + (v - p[1] - h * dy) ** 2) - forte)
        x += LET[c][0] + .12
    return best * al
BX, BZ = (18.55, 7.05), 6.6
def lettere(X, Y, Z): x = np.abs(X); return np.where(Z > BZ - .5, np.where(X < 0, scrive('S.P.Q.R', X, Y - .62, 1.12, -BX[0]), scrive('PVLLI', X, Y - .62, 1.12, BX[0])), 9.)
def basi0(X, Y, Z, fine=False):
    x, z = np.abs(X) - BX[0], np.abs(Z); e = .42 * sm(.50, .40, Y) + .16 * sm(.66, .50, Y) + .34 * sm(1.94, 2.06, Y) + .14 * sm(1.80, 1.92, Y); a, b, c = np.abs(x) - (BX[1] - .48 + e), z - (BZ - .48 + e), np.abs(Y - PL / 2 + .5) - (PL / 2 + .5); r = .10; q = np.sqrt(MX(a + r, 0) ** 2 + MX(b + r, 0) ** 2 + MX(c + r, 0) ** 2) + MN(MX(MX(a, b), c) + r, 0) - r; return q
def basi(X, Y, Z, fine=False):
    d = basi0(X, Y, Z)
    if fine: l = lettere(X, Y, Z); d = d - .11 * sm(.05, -.03, l); d = d + .05 * sm(.62, .80, rum(X * .8, Y * 3.2, Z * .8, 1.1, 51)) * sm(.3, .0, np.abs(d)) * sm(.0, .1, l) - .02 * (fbm(X, Y, Z, 2.2, 2, 52) - .5) + .07 * sm(.05, .015, np.abs(np.abs(np.abs(X) - BX[0]) - 2.6)) * sm(.0, .12, l)
    return d
basi.g = basi0
# ---------------- LA BOCCA DELLA VERITA': a disc of marble 54 m across, half sunk in the road; the road goes in at the mouth
YC, RD = 12.4, 27.0; BAFFI = curva_([(.9, 13.9, 6.7, 1.0), (4.6, 14.9, 6.7, 1.55), (9.6, 14.0, 5.9, 1.95), (14.4, 10.6, 4.9, 2.0), (17.6, 5.4, 3.9, 1.85), (19.6, -2.0, 2.9, 1.6)], 3)
def bocca_(X, Y): return (MX(np.abs(X) / 13.7, 1e-4) ** 2.5 + (MX(Y, 0) / 11.4) ** 2.3) ** (1 / 2.4) - 1 # below 0: inside the mouth
def onde(X, Y): # hair and beard: locks that run from the face to the edge, like waves and flames. How high, 0..1; and where they are
    x, y = X, Y - 17.0; r = np.sqrt((x / 1.02) ** 2 + y ** 2); an = np.arctan2(x, y); n = 26; w = an * n / TAU + .34 * np.sin(r * .55 - .6) * np.sign(x) + .10 * np.sin(r * .9 + an * 5); k = np.floor(w); v = np.abs(w - k - .5) * 2; h = np.sqrt(MX(1 - v ** 2.2, 0)) * (1 - .22 * sm(.16, .0, np.abs(v - .38))); dove = sm(13.4, 16.6, r + 1.5 * np.sin(w * TAU) * .25 + 2.6 * sm(.25, .9, -y / MX(r, 1))) ; return h, dove
def bocca0(X, Y, Z, fine=False):
    x = np.abs(X); r = np.sqrt(X ** 2 + (Y - YC) ** 2); d = MX(r - RD, np.abs(Z + 3.0) - 3.0); q0, q1 = r - RD + .9, np.abs(Z + 3.0) - 2.1; d = np.sqrt(MX(q0, 0) ** 2 + MX(q1, 0) ** 2) + MN(MX(q0, q1), 0) - .9 # the disc, with a rounded edge
    d = fus(d, np.sqrt((r - RD + 1.25) ** 2 + (Z - .15) ** 2) - 1.05, .8) # its rim
    h, do = onde(X, Y); dz = Z - (.35 + 1.55 * h) * do; d = fus(d, np.where(r < RD - 1.2, MX(dz * .82, r - RD + 1.6), 9.), .5) # the waves
    d = fus(d, ell_(x, Y, Z, (0, 18.0, -4.0), (17.0, 18.5, 7.6)), 1.6); d = fus(d, ell_(x, Y, Z, (0, 30.0, -2.2), (11.5, 5.8, 5.4)), 2.0) # the face, the forehead
    d = fus(d, ell_(x, Y, Z, (11.6, 16.8, 1.2), (5.6, 5.4, 4.2)), 1.8) # the cheeks
    d = tag(d, -ell_(x, Y, Z, (8.1, 23.4, 5.9), (5.3, 3.7, 3.8)), 1.3) # where the eyes lie
    d = fus(d, filo(x, Y, Z, [(1.5, 27.0, 4.2, 1.35), (5.6, 29.1, 4.3, 1.55), (10.2, 28.6, 3.0, 1.35), (14.2, 25.6, .9, .85)], 1., 1.), 1.1) # the brows, raised: who sees you lie is amazed
    d = fus(d, filo(x, Y, Z, [(0, 28.2, 3.6, 1.7), (0, 23.6, 5.6, 1.9), (0, 18.6, 7.6, 2.3), (0, 16.3, 8.2, 2.75)], 1., 1.2), 1.0); d = fus(d, ell_(x, Y, Z, (3.05, 15.9, 6.2), (1.95, 1.85, 2.4)), .7) # the nose
    d = tag(d, -ell_(x, Y, Z, (1.75, 14.2, 7.6), (1.05, 1.1, 1.5)), .3)
    o_ = occhio_b(x, Y); zl = 4.35 - .030 * (x - 6.6) ** 2; d = fus(d, np.sqrt(MX(np.abs(o_ - .62) - .25, 0) ** 2 + (Z - zl) ** 2) - (.52 + .16 * sm(22.6, 24.4, Y)), .5) # the lids
    d = tag(d, -MX(o_, -Z - 4.6), .25) # the eyes, two holes
    b = bocca_(X, Y) * 9.; d = fus(d, np.sqrt((b - .95) ** 2 + (Z - 4.9) ** 2) - 1.30, .6) # the lips
    d = fus(d, filo(x, Y, Z, BAFFI, 1., .9), .45) # the moustache, as far as the road
    return tag(d, -b * .9, .9)
def occhio_b(x, Y): y = Y - 23.15 - .06 * (x - 8); return MX(np.sqrt(((x - 8.0) / 3.5) ** 2 + (MX(y, 0) / 1.95) ** 2 + (MN(y, 0) / 1.65) ** 2) - 1, -9) * 1.8
CREPA = [(9.6, 25.6), (12.4, 28.4), (13.1, 31.0), (16.4, 33.0), (17.5, 36.2)]
def crepa(X, Y): # the old crack, from the right eye to the edge: how far
    d = None
    for p, q in zip(CREPA, CREPA[1:]): dx, dy = q[0] - p[0], q[1] - p[1]; h = np.clip(((X - p[0]) * dx + (Y - p[1]) * dy) / (dx * dx + dy * dy), 0, 1); e = np.sqrt((X - p[0] - h * dx) ** 2 + (Y - p[1] - h * dy) ** 2); d = e if d is None else MN(d, e)
    return d + .22 * np.sin(X * 2.1 + Y * 1.3) * .5
def bocca(X, Y, Z, fine=False):
    d = bocca0(X, Y, Z, fine); x = np.abs(X); d = d + .95 * sm(.55, .05, crepa(X, Y)) * (Z > -2) - .30 * (fbm(X, Y, Z, .16, 2, 61) - .5) + .24 * sm(.64, .74, fbm(X, Y, Z, .34, 3, 62)); m, v = mustacchi(x, Y); d = d - .30 * m * np.cos(v * TAU / 1.30 + .5 * np.sin(x * .45)) # chips of irregular shape; three great locks in the moustache
    if fine:
        d = d - .13 * m * (np.sqrt(np.abs(np.sin(v * TAU / .87 + .9 * np.sin(x * .45)))) - .6) # and the finer hair in them
        ci = sm(2.0, .8, np.abs(Y - (26.9 + 2.4 * np.sin(np.clip((x - 1.5) / 12.7, 0, 1) * 3.0)))) * (x > 1.2) * (x < 15) * sm(1.0, 2.0, Z); d = d - .15 * ci * (np.abs(np.sin((Y * .9 - x * 1.1) * 2.3)) - .5) # the hair of the brows
        d = d - .09 * (fbm(X, Y, Z, .9, 3, 63) - .5) + .07 * sm(.62, .74, fbm(X, Y, Z, 1.3, 2, 64)) + .12 * sm(.045, .0, np.abs(rum(X, Y * .8, Z, .30, 65) - .5)) * sm(.45, .62, rum(X, Y, Z, .11, 66)) - .035 * (rum(X, Y, Z, 5.2, 67) - .5)
    return d
def mustacchi(x, Y): L = [q[:2] for q in BAFFI]; d = MN.reduce([np.sqrt((x - p[0] - h * (q[0] - p[0])) ** 2 + (Y - p[1] - h * (q[1] - p[1])) ** 2) for p, q in zip(L, L[1:]) for h in [np.clip(((x - p[0]) * (q[0] - p[0]) + (Y - p[1]) * (q[1] - p[1])) / ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2), 0, 1)]]); return sm(2.2, 1.3, d), d * np.where(bocca_(x, Y) > bocca_(L[0][0] + 0 * x, L[0][1] + 0 * Y) * 0 + .33, 1, -1)
bocca.g = bocca0
# ---------------- the colours. Bronze and gold are written as what they give back of the light (the game knows a metal by how much redder than green it is); stone as it must be seen
def tinte(nome, P, N, d):
    X, Y, Z = P.T.astype(f4); n = len(P); g = FORME[nome][0].g; G = lambda e: g(*(P + N * e).T.astype(f4)); n1, n2, n3 = fbm(X, Y, Z, .20, 2, 91), fbm(X, Y, Z, .75, 2, 92), fbm(X, Y, Z, 2.8, 2, 93); C = None
    def su(c, k): nonlocal C; c = visto(c) if isinstance(c, str) else A3(*c); C = np.repeat(c[None], n, 0) if C is None else C + (c - C) * np.clip(np.broadcast_to(k, (n,)), 0, 1)[:, None]
    if nome in ('lupa', 'pullo'):
        e = .42 if nome == 'lupa' else .16; spigolo = np.clip(1 + G(-e) / e, 0, 1); aperto = np.clip(G(1.9 * e) / (1.9 * e), 0, 1) # how sharp an edge is, how open the place
        if nome == 'lupa':
            su((.190, .138, .090), 1); su((.285, .212, .140), .8 * sm(.45, .72, n1)); su((.110, .082, .058), .75 * sm(.50, .72, n2)); su((.52, .39, .25), .85 * sm(.12, .46, spigolo)); su((.66, .51, .34), .55 * sm(.45, .75, N[:, 1] + .6 * (n2 - .5)) * sm(.1, .4, spigolo))
            a, b, c = loc(X, Y, Z, HC, HE); viso = sm(2.2, .9, ell_(np.abs(a) / KH, b / KH, c / KH, (1.62, .70, 2.42), (1.04, .88, .98))) + sm(3.2, 4.4, c / KH) * (X < -14)
            pat = (1 - .85 * np.clip(viso, 0, 1)) * MX(sm(.84, .48, aperto + .16 * (n3 - .5)), .70 * sm(.64, .76, rum(X * 1.1, Y * .13, Z * 1.1, .8, 95) + .10 * (n3 - .5)) * sm(.55, .0, np.abs(N[:, 1])) * sm(.48, .64, n1)); su((.085, .150, .120), .85 * pat); su((.19, .33, .26), .62 * pat * sm(.48, .66, n3))
            a, b, c = loc(X, Y, Z, HC, HE); x, b, c = np.abs(a) / KH, b / KH, c / KH; oc = ell_(x, b, c, (1.62, .70, 2.42), (1.04, .88, .98)); oo = sm(.10, -.03, occhio_l(x, b)) * sm(.5, .2, oc) * (c > 2.); pu = pupilla(x, b); su((.90, .60, .20), .95 * oo); su((.50, .28, .08), .8 * oo * sm(.10, .02, np.abs(pu - .58))); su((.05, .03, .02), .95 * oo * sm(.40, .33, pu)); su((1., .93, .80), .95 * oo * sm(.14, .09, np.sqrt((x - 1.38) ** 2 + (b - .94) ** 2))); su((.085, .056, .036), .9 * sm(.14, .02, ell_(a / KH, b, c, NASO, NASR))) # golden eyes, dark nose
        else:
            su((.93, .655, .275), 1); su((.66, .41, .145), .8 * sm(.95, .6, aperto)); su((1., .80, .42), .7 * sm(.1, .45, spigolo)); su((.50, .30, .11), .5 * sm(.52, .74, n2)); a, b, c = [q / PK for q in loc(X, Y, Z, PE, (PR, PU, PF))]; xa = np.abs(a); oc = sm(.06, .0, ell_(xa, b, c, OCP, OCR)); su((.06, .035, .02), .95 * oc * sm(.46, .37, np.sqrt((b - OCP[1]) ** 2 + (c - OCP[2]) ** 2))); su((1., .95, .85), .95 * oc * sm(.15, .10, np.sqrt((b - OCP[1] + .12) ** 2 + (c - OCP[2] - .16) ** 2))); go = sm(.9, .55, np.sqrt((xa / .9) ** 2 + (b / .62) ** 2 + ((c - .95) / .75) ** 2)); su((.42, .14, .06), .8 * go) # gold, as what everybody touches for luck; dark eyes
    elif nome == 'basi':
        su('#ead9b6', 1); su('#dfcaa2', .5 * sm(.40, .74, fbm(X * .22, Y * 2.2, Z * .22, .8, 2, 96))); su('#f1e5ca', .4 * sm(.45, .75, n2)); su('#cdb98f', .35 * sm(.66, .84, rum(X * .5, Y * 3.2, Z * .5, 1.1, 51))); su('#a99a80', .5 * sm(.55, .0, Y) * sm(.35, .65, n2)); l = lettere(X, Y, Z); su((.62, .40, .17), .96 * sm(.03, -.03, l)); su('#8a7a62', .5 * sm(.16, .02, l) * sm(-.03, .03, l))
    else:
        su('#ddd0b8', 1); su('#c7b59b', .75 * sm(.40, .70, n1)); su('#ece2cf', .6 * sm(.46, .72, n2)); ve = np.abs(fbm(X + .5 * Y, Y * .8, Z, .085, 3, 97) - .5); su('#b3a39b', .60 * sm(.040, .008, ve)); su('#94847f', .5 * sm(.018, .002, ve)); ve = np.abs(fbm(X - .7 * Y, Y, Z, .21, 2, 98) - .5); su('#b6a49d', .5 * sm(.030, .004, ve)) # grey and violet veins
        sotto = sm(.15, -.55, N[:, 1]); su('#9a8a74', .55 * sotto * sm(.35, .6, n2)); su('#8d8070', .50 * sm(.56, .76, rum(X * 1.2, Y * .11, Z * 1.2, .55, 95)) * sm(.6, .2, np.abs(N[:, 1])) * sm(.35, .6, n1)); su('#83725e', .7 * sm(.9, .55, np.clip(G(.9) / .9, 0, 1))); su('#6f6356', .8 * sm(.5, .1, crepa(X, Y)) * (Z > -2)) # where the rain runs, in the hollows, in the crack
        r = np.sqrt(X ** 2 + (Y - YC) ** 2); mu = sm(.25, .75, N[:, 1] + .7 * (n2 - .5)) * sm(18, 24, r) * sm(.42, .6, n1 + .2 * (n3 - .5)); su('#7c8a45', .85 * mu); su('#a0ad5c', .6 * mu * sm(.5, .7, n3)); su('#8b7c68', .7 * sm(1.6, .1, Y + .8 * (n2 - .5)))
    return C
# ---------------- shapes: (function, from, to, step, triangles, place on the sheet)
PESI = {'basi': lambda h, c, ce, no, ar: 1.7 if (no[c == h] * ar[c == h][:, None]).sum(0)[2] > .7 * ar[c == h].sum() else .8 if (no[c == h] * ar[c == h][:, None]).sum(0)[1] > -.5 * ar[c == h].sum() else .1} # the letters large, what lies on the ground almost nothing
ZONE = {'lupa': lambda ce: (ce[:, 0] > -12.5) * 1 + (ce[:, 0] > 10.5)}
FORME = {'lupa': (lupa, (-31.5, .5, -7.5), (28, 42.5, 12.5), .30, 17500, (0, .5, 1, .5)), 'pullo': (pullo, (-4.7, -.3, -3.5), (4.7, 9.6, 4.2), .115, 2000, (.75, .25, .25, .25)), 'basi': (basi, (-26.4, -1.3, -7.5), (26.4, 2.8, 7.5), .14, 1100, (.75, 0, .25, .25)), 'bocca': (bocca, (-29, -2.4, -7.5), (29, 41, 12.5), .34, 11000, (0, 0, .75, .5))}
if 'prova' not in ARG and 'insieme' not in ARG and 'attrezzi' not in ARG:
    LA = AL = LATO
    for nome, (f, lo, hi, passo, tri, (rx, ry, rw, rh)) in FORME.items():
        if SOLO and nome not in SOLO: continue
        sc = pulito(); P, Q = rete_(f, lo, hi, passo); dice(nome, 'rete', len(P))
        if nome == 'bocca': Q = Q[~((P[Q][:, :, 2] < -5.5).all(1))]; u, i = np.unique(Q, return_inverse=True); P, Q = P[u], i.reshape(-1, 4) # its back is never seen
        o = magra(oggetto(nome, P, Q), tri); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); P, N, uv, vi, tr = svolge(o, rw / rh, peso=PESI.get(nome), zone=ZONE.get(nome)); W, H = round(rw * LA), round(rh * AL); c, n, m, ao = cuoce(nome, f, P, N, uv, vi, tr, W, H); c, n = allarga((c, n), m, 10)
        nn = pendio(lambda *q: f(*q), P, e=passo * .5); K, inv = np.unique(np.concatenate([vi[:, None], np.round(uv * 8192).astype(int)], 1), axis=0, return_inverse=True); inv = inv.ravel(); p = P[K[:, 0]]; parte = np.zeros(len(p))
        if nome == 'lupa': # what moves: 0…100 along the neck to the head, 0…-100 along the tail
            X, Y, Z = p.T; q, t, an = lungo_collo(X, Y, Z); a, b, c_ = loc(X, Y, Z, HC, HE); nt = np.sqrt((a / 5.2) ** 2 + (b / 9.) ** 2 + (c_ / 10.) ** 2) < 1; t = np.where(nt & (c_ > -3.0), 1, t) * sm(8.5, 6.0, np.where(nt, 0, q)); tc = np.clip((25.2 - Y) / 16.5, 0, 1) * (X > 20.4) * sm(4.2, 2.6, np.sqrt((X - 24.0) ** 2 + (Z - .6) ** 2)) * (Y > 8.0) * (np.abs(Z) < 2.9); parte = np.where(X < -10, 100 * sm(.04, .96, t), -100 * tc)
        np.savez(f'{OUT}/pezzo_{nome}.npz', c=c, n=n, p=p, N=nn[K[:, 0]], u=K[:, 1:] / 8192 * (rw, rh) + (rx, ry), i=inv[tr], t=parte); dice(nome, 'triangoli', len(tr), 'punti', len(K), 'foglio pieno %.2f' % m.mean(), 'ombra media %.2f' % ao)
if 'insieme' in ARG: # the pieces on the one sheet
    LA = AL = LATO; col, nor, J = np.zeros((AL, LA, 3), f4), np.full((AL, LA, 3), .5, f4), {}
    for nome, q in FORME.items(): z = np.load(f'{OUT}/pezzo_{nome}.npz'); H, W = z['c'].shape[:2]; y0, x0 = round(q[5][1] * AL), round(q[5][0] * LA); col[y0:y0 + H, x0:x0 + W] = z['c']; nor[y0:y0 + H, x0:x0 + W] = z['n']; J[nome] = {a: z[a] for a in 'pNuit'}
    g = np.where(col <= .0031308, col * 12.92, 1.055 * np.maximum(col, 1e-9) ** (1 / 2.4) - .055); dice('colore', webp(f'{OUT}/giganti.webp', g, 84), 'KB; rilievo', webp(f'{OUT}/giganti_n.webp', nor.reshape(AL // 2, 2, LA // 2, 2, 3).mean((1, 3)), 88), 'KB'); np.savez_compressed(f'{OUT}/giganti.npz', **{f'{k}_{a}': v for k, q in J.items() for a, v in q.items()})
