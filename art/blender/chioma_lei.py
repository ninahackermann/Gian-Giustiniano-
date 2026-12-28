# I capelli di Lei (eseguito dentro capelli.py): neri, lisci e lunghi, a ciocche sottili; riga appena di lato, fronte libera, davanti scendono sul petto.
_f = open(os.path.join(HERE, 'ciuffo_gabri.py'), encoding='utf-8').read()
exec(compile(_f[:_f.index('MED = [')], 'ciocche', 'exec'))      # le stesse ciocche di Gabri
u_ = lambda x: rnd.uniform(-x, x); RIGA = -7
NER = [('#08060a', '#131017', '#241e2b'), ('#0b090d', '#19141e', '#312a3a'), ('#070508', '#0f0c12', '#1c1722')]
radice = lambda a: surf(a, RIGA, 0.030) if a <= 90 else surf(180 - a, 180 + RIGA, 0.034)
def chioma(s, q, H, r, w, x_=0.0, seg=13, rag=1.0):
    lo = 60 + 113 * q ** 0.92 + u_(1.5); an = math.radians(lo); sn, cs = math.sin(an), math.cos(an)
    P = [radice(56 + 60 * q + u_(1.5)), surf(lerp(58, 42, q), s * lo * lerp(0.50, 1, q) + RIGA * 0.5 * (1 - q), H), surf(lerp(33, 18, q), s * lo * lerp(0.88, 1, q), H + 0.004), surf(lerp(5, -4, q), s * lo, H - 0.006), surf(-26, s * (lo + 1), H - 0.012)]
    if lo < 100: w_ = smooth((lo - 60) / 40); x = lerp(0.205, 0.285, w_) + x_; z = lerp(0.150, 0.060, w_); y1 = lerp(0.63, 0.55, w_) + u_(0.035); P += [V(s * (x + 0.018), 1.03, z - 0.006), V(s * x, 0.90, z + 0.006), V(s * (x - 0.008), 0.77, z + 0.008), V(s * (x - 0.014), y1, z)]
    else: P += [V(s * 0.300 * sn, 0.93, -0.085 + 0.235 * cs), V(s * 0.296 * sn, 0.75, -0.100 + 0.222 * cs), V(s * 0.290 * sn, 0.59, -0.120 + 0.210 * cs), V(s * 0.284 * sn, 0.46 + u_(0.03), -0.135 + 0.200 * cs)]
    ciocca(P, r, w, rnd.choice(NER), seg=seg, mezza=True, r0=0.6 * rag, tail=0.80)
for strato, (n_, r, H) in enumerate(((17, 0.0130, 0.050), (17, 0.0118, 0.060))):
    for s in (-1, 1):
        for k in range(n_): chioma(s, min(1, (k + 0.5 * strato) / (n_ - 1)), H, r, 3.3)
for s in (-1, 1):
    for k in range(8): chioma(s, 0.04 + 0.075 * k + u_(0.02), 0.070 + u_(0.006), 0.0022, 1.3, x_=0.030 + u_(0.012), rag=0.8)      # capelli leggeri che scappano
_b = _f[_f.index('# texture: righe sottili'):_f.index('# fondo scuro')]; exec(compile(_b, 'ciocche', 'exec')); bs.inputs['Roughness'].default_value = 0.36; bs.inputs['Coat Weight'].default_value = 0.5
S = [cap(hl([(0, 56), (22, 52), (42, 38), (57, 14), (70, -12), (96, -34), (180, -38)]), 0.030)]
for i in range(9):
    lo = 104 + 19 * i; a = math.radians(lo); S.append(sweep('l', [surf(40, lo, 0.02), surf(-18, lo, 0.036)] + [V(rx * math.sin(a), y, z0 + rz * math.cos(a)) for rx, rz, y, z0 in ((0.272, 0.215, 0.92, -0.085), (0.268, 0.198, 0.74, -0.100), (0.262, 0.188, 0.58, -0.120), (0.256, 0.180, 0.49, -0.135))], lambda t: 0.036 * (0.85 + 0.2 * smooth(t * 2)) * max(0.2, 1 - smooth((t - 0.82) / 0.18) * 0.7), None, 1.7, out))
h = fuse('capelli', S, 0.0058, 2, mat('capelli_fondo', '#0c090e', 0.45, 0.3)); print('CIOCCHE triangoli', len(FS) * 2)
