"""Il ciuffo della mamma calopsita, penna per penna: davanti corte e quasi dritte, in mezzo lunghe, dietro coricate; ogni penna e' stretta, si assottiglia fino a un filo, si piega
indietro e la punta risale. Gialla alla base, oliva e grigia verso la punta, con le barbe del foglio delle penne (calopsite_penne_atlante). Alla radice un ciuffetto di piumino la
fonde con la testa. Riscrive soltanto la forma "crest" della mamma in game/modelli/famiglia.js, nelle stesse misure di art/blender/famiglia.py.
python -I ciuffo.py <cartella del gioco>"""
import sys, re, json, base64, math, numpy as np
G_ = sys.argv[1]; F_ = G_ + '/modelli/famiglia.js'; r = np.random.default_rng(21)
C, K = np.array([0, .166, .040]), .945; O = C + np.array([0, .055, .026]) * K # centro e misura della testa, punto da cui parte il ciuffo
nor = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12); ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
lin = lambda h: np.array([(lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4)(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5)]); su = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 1e-9) ** (1 / 2.4) - .055)
# la testa vera del modello, per appoggiare le radici sulla pelle
t = open(F_, encoding='utf-8').read(); m = re.search(r'"head":(\{[^{}]*\})', t); h = json.loads(m.group(1)); P = np.frombuffer(base64.b64decode(h['p']), np.uint16).reshape(-1, 3) / 65535; P = np.array(h['lo']) + (np.array(h['hi']) - np.array(h['lo'])) * P + np.array(h['o']); T = P[np.frombuffer(base64.b64decode(h['i']), np.uint16).reshape(-1, 3)]
def pelle(d): # dove il raggio dal centro della testa esce dalla pelle, e la sua normale
    a, e1, e2 = T[:, 0], T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]; q = np.cross(d, e2); det = (e1 * q).sum(1); det = np.where(np.abs(det) < 1e-14, 1e-14, det); s = C - a; u = (s * q).sum(1) / det; w = np.cross(s, e1); v = (w @ d) / det; k = (e2 * w).sum(1) / det; ok = (u >= -1e-6) & (v >= -1e-6) & (u + v <= 1 + 1e-6) & (k > 1e-6); i = np.argmax(np.where(ok, k, -1)); n = nor(np.cross(e1[i], e2[i])); return C + d * k[i], n if n @ d > 0 else -n
V, N, U, Co, I = [], [], [], [], []; GIALLO, MEZZO, PUNTA, RADICE = lin('#efdc7e'), lin('#cfc383'), lin('#8f8c80'), lin('#f3e6a2'); R0, R1 = (.262, .488), (.516, .738) # riquadri del foglio: penna stretta, piumino a ciuffi
def lama(pts, n0, w, prof, col, riq, coppa, v1=.94): # una penna: tre punti di traverso, appena a cucchiaio
    k = len(pts); d = nor(np.gradient(pts, axis=0)); n = nor(n0 - (n0 * d).sum(1, keepdims=True) * d); s = np.cross(d, n); b = len(V); tt = np.linspace(0, 1, k)
    for i in range(k):
        for e in (-1, 0, 1): V.append(pts[i] + s[i] * e * w * prof[i] / 2 + n[i] * coppa * w * prof[i] * (1 - e * e) * .5); N.append(nor(n[i] + s[i] * e * .30 + np.array([0, .25, 0]))); U.append((riq[0] + (riq[1] - riq[0]) * (.5 + .5 * e), .02 + (v1 - .02) * tt[i])); Co.append(col[i] * (1.03 if e == 0 else .97))
    for i in range(k - 1):
        for j in (0, 1): a = b + i * 3 + j; I.extend([a, a + 1, a + 3, a + 1, a + 4, a + 3])
def filo(o, sx, a0, L, curva, risale, storta, k): # la linea di una penna: an = angolo dalla verticale verso dietro
    p = [o]; u = np.linspace(0, 1, k)
    for q in u[1:]: an = a0 + curva * math.sin(math.pi * min(1, q * 1.10)) - risale * float(ss(.50, 1, q)); p.append(p[-1] + np.array([sx * .10 * (.2 + q) + storta * q * q, math.cos(an), -math.sin(an)]) * L / (k - 1))
    return np.array(p), u
n = 34
for i in range(n):
    f = i / (n - 1); sx = (1 if i % 2 else -1) * r.uniform(.05, 1) * (.55 + .45 * math.sin(math.pi * f)); a = .86 - 1.02 * f + r.normal(0, .02); o, m_ = pelle(nor(np.array([sx * .105, math.cos(a), math.sin(a)]))); o = o - m_ * .0022 * K
    L = (.026 + .118 * math.sin(math.pi * min(1, .06 + .66 * f)) ** 1.25) * K * r.uniform(.86, 1.10); a0 = .30 + .74 * f + r.normal(0, .035); pts, u = filo(o, sx, a0, L, .56 + .10 * r.normal(), .52 + .12 * r.normal(), r.normal(0, .05), 9)
    w = (.0082 + .0034 * math.sin(math.pi * f)) * K * r.uniform(.85, 1.15); prof = (.55 + .45 * np.sin(math.pi * np.minimum(1, u * 1.30))) * (1 - .90 * ss(.42, 1, u)); tw = r.uniform(-.75, .75) + sx * .45; n0 = nor(np.stack([np.full(9, math.sin(tw)), np.full(9, .30), np.full(9, math.cos(tw))], 1)); j = r.uniform(.92, 1.07); g = ss(.20, .95, u * (.62 + .55 * f) + r.normal(0, .04)); col = (GIALLO * (1 - ss(0, .45, g))[:, None] + MEZZO * (ss(0, .45, g) * (1 - ss(.45, 1, g)))[:, None] + PUNTA * ss(.45, 1, g)[:, None]) * j; col = col * (.88 + .14 * ss(0, .3, u))[:, None]; lama(pts, n0, w, prof, col, R0, .40, .90)
    if i % 2 == 0: # una barba sottile che si stacca dalla penna
        p2, u2 = filo(o + np.array([sx * .002, 0, -.001]), sx * 1.6 + r.normal(0, .5), a0 + r.normal(0, .12), L * r.uniform(.55, .85), .50, .46, r.normal(0, .12), 7); lama(p2, n0[:7], w * .42, (1 - .85 * ss(.3, 1, u2)), np.stack([np.interp(u2, u, col[:, c]) for c in range(3)], 1), R0, .30, .90)
for i in range(22): # il piumino alla radice
    f = (i + .5) / 22; sx = (1 if i % 2 else -1) * r.uniform(.3, 1); a = .92 - 1.12 * f; o, m_ = pelle(nor(np.array([sx * .16, math.cos(a), math.sin(a)]))); o = o - m_ * .0012; pts, u = filo(o, sx * 1.2, .55 + .62 * f, .020 * K * r.uniform(.8, 1.25), .30, .10, 0, 4); n0 = nor(m_ + np.array([sx * .5, .1, .2]))[None].repeat(4, 0); lama(pts, n0, .0150 * K * r.uniform(.8, 1.2), np.array([.8, 1, 1, .8]), np.repeat((RADICE * r.uniform(.86, 1.0))[None], 4, 0) * np.array([.90, .96, 1, 1])[:, None], R1, .25, .86)
V, N, U, Co, I = np.array(V) - O, nor(np.array(N)), np.array(U), np.clip(su(np.array(Co)), 0, 1), np.array(I, np.uint16); lo, hi, ul, uh = V.min(0), V.max(0), U.min(0), U.max(0); b = lambda a: base64.b64encode(a.tobytes()).decode(); R = lambda a: [round(float(x), 6) for x in a]
q = dict(n=len(V), o=R(O), lo=R(lo), hi=R(hi), ul=R(ul), uh=R(uh), p=b(np.round((V - lo) / (hi - lo) * 65535).astype(np.uint16)), N=b(np.clip(np.round(N * 127), -127, 127).astype(np.int8)), u=b(np.round((U - ul) / (uh - ul) * 65535).astype(np.uint16)), c=b(np.round(Co * 255).astype(np.uint8)), i=b(I))
k = t.index('"mamma"'); a = t.index('"crest":{', k); z = t.index('}', a) + 1; vecchio = json.loads(t[a + 8:z]); assert set(vecchio) == set(q), (set(vecchio), set(q)); assert np.allclose(vecchio['o'], q['o'], atol=1e-4), (vecchio['o'], q['o']); open(F_, 'w', encoding='utf-8', newline='').write(t[:a] + '"crest":' + json.dumps(q, separators=(',', ':')) + t[z:]); print('ciuffo: punti', len(V), 'triangoli', len(I) // 3, 'misure', lo.round(3), hi.round(3), 'prima', vecchio['n'])
