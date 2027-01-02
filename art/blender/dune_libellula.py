# =============================================================== LA LIBELLULA ===============================================================
# (read by macchine.py) nine metres of brass and enamel; the four wings are drawn by the game: here there are only their hinges
modello('dune_libellula', 5200); AF2 = Matrix.Rotation(-pi / 2, 4, 'X') # the lathe's axis pointing back
scocca([(f, 0, h, .92 * k, .86 * k, 2.3) for f, k, h in ((-1.75, .50, .02), (-1.6, .66, .02), (-1.2, .86, .02), (-.5, 1.0, .02), (.3, 1.04, .02), (.95, .98, .0), (1.5, .84, -.03), (1.9, .62, -.06))], 24, SMERALDO)
for f, k in ((-1.25, .86), (-.5, 1.0), (.3, 1.04), (1.0, .975)): scocca([(f - .05, 0, .02, .92 * k + .01, .86 * k + .01, 2.3), (f - .05, 0, .02, .92 * k + .05, .86 * k + .05, 2.3), (f + .05, 0, .02, .92 * k + .05, .86 * k + .05, 2.3), (f + .05, 0, .02, .92 * k + .01, .86 * k + .01, 2.3)], 24, OTTONE, False)
scocca([(f, 0, -.55, rx, ry, 2.2) for f, rx, ry in ((-1.3, .2, .1), (-1.0, .52, .34), (.2, .62, .42), (1.3, .50, .34), (1.6, .2, .1))], 16, PANNA)
# the face: two great eyes of glass, held by brass
for s in (1, -1):
    M = su(s * .74, 2.28, .20) @ Matrix.Rotation(s * radians(-24), 4, 'Z') @ Matrix.Rotation(radians(64), 4, 'X') @ Matrix.Rotation(s * radians(14), 4, 'Y'); R = .96; A_ = [radians(-8 + 98 * i / 8) for i in range(9)]
    giro([(R * cos(a), R * sin(a)) for a in A_[:-1]] + [(0, R)], 20, LENTE, M, chiudi=False, piega=80); giro([(R * .80, -.10), (R * .2, .22), (0, .26)], 16, SCURO, M, chiudi=False)
    giro([(R + .005, -.17), (R + .09, -.12), (R + .09, .05), (R + .01, .09)], 20, OTTONE, M, chiudi=False)
    for i in range(6):
        a = i / 6 * TAU; P = [M @ V(((R + .015) * cos(q) * cos(a), (R + .015) * cos(q) * sin(a), (R + .015) * sin(q))) for q in A_[1:-1]] + [M @ V((0, 0, R + .015))]; tubo([(p.x, -p.y, p.z) for p in P], .028, OTTONE, 4)
    tubo([(p.x, -p.y, p.z) for p in [M @ V((R * 1.012 * cos(radians(46)) * cos(a), R * 1.012 * cos(radians(46)) * sin(a), R * 1.012 * sin(radians(46)))) for a in [i / 18 * TAU for i in range(19)]]], .024, OTTONE, 4)
giro([(.30, 0), (.42, .25), (.40, .55), (.22, .78), (0, .84)], 14, OTTONE, su(0, 2.15, -.42) @ AV, chiudi=False); giro([(.12, 0), (.18, .1), (.17, .2), (0, .24)], 10, LUCE, su(0, 2.96, -.40) @ AV, chiudi=False)
for s in (1, -1): tubo([(s * .22, 2.8, -.72), (s * .30, 3.15, -.86), (s * .12, 3.34, -.92)], lambda t: .075 * (1 - .6 * t), OTTONE, 5); tubo([(s * .30, 2.55, .92), (s * .42, 2.95, 1.32), (s * .62, 3.35, 1.42)], lambda t: .035 * (1 - .5 * t), OTTONE, 4)
# the open place of the pilot, with its little windscreen
tubo([(.60 * cos(a), .95 + .62 * sin(a), .86 + .05 * sin(a) ** 2) for a in [i / 20 * TAU for i in range(21)]], .085, LEGNO[2], 6, False); giro([(.56, .0), (.50, -.3), (0, -.34)], 16, SCURO, su(0, .95, .86), chiudi=False)
bm = bmesh.new(); T = [[bm.verts.new((.60 * sin(a) * (1 - .18 * k), -(1.42 + .24 * cos(a) + .0 - .22 * k), .86 + .52 * k * cos(a * .8))) for k in (0, .5, 1)] for a in [radians(-66 + 132 * i / 8) for i in range(9)]]; [bm.faces.new((T[i][j], T[i + 1][j], T[i + 1][j + 1], T[i][j + 1])) for i in range(8) for j in range(2)]; ogg(bm, VETRO, piega=80)
tubo([(.60 * sin(a) * .82, 1.42 + .24 * cos(a) - .22, .86 + .52 * cos(a * .8)) for a in [radians(-66 + 132 * i / 8) for i in range(9)]], .03, OTTONE, 4)
# the long tail, a little raised, ring after ring, with a lantern at its end
def coda(t): return V((0, 1.70 + 5.5 * t, .02 + .55 * t ** 2.2)) # Blender's own axes: back is +y
N = 9
for i in range(N):
    a, b = coda(i / N), coda((i + 1) / N); d = (b - a); L = d.length; M = Matrix.Translation(a) @ d.normalized().to_track_quat('Z', 'X').to_matrix().to_4x4(); r0, r1 = .46 - .27 * (i / N) ** .8, .46 - .27 * ((i + 1) / N) ** .8
    giro([(r0 * .86, 0), (r0, .07), (r0 * 1.02, L * .5), (r1 * 1.04, L - .10), (r1 * .9, L - .02)], 14, SMERALDO if i % 2 == 0 else TURCO, M, chiudi=False, piega=50); giro([(r0 * .9, -.05), (r0 * 1.10, -.03), (r0 * 1.10, .06), (r0 * .95, .09)], 14, OTTONE, M, chiudi=False)
e = coda(1); giro([(.13, 0), (.24, .12), (.25, .32), (.12, .46)], 10, LUCE, Matrix.Translation(e) @ Matrix.Rotation(-pi / 2, 4, 'X')); giro([(.20, -.04), (.27, .02), (.22, .1)], 10, OTTONE, Matrix.Translation(e) @ Matrix.Rotation(-pi / 2, 4, 'X'), chiudi=False)
for s in (1, -1):
    bm = bmesh.new(); P = [(0, 0), (.25, .55), (.95, 1.05), (.80, .42), (.55, -.05)]; bm.faces.new([bm.verts.new((s * (.08 + x), e.y - .25 + y, e.z + .10 + .18 * x)) for x, y in P]); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.04); ogg(bm, OTTONE, piega=30)
# legs folded under her, and the hinges of the wings
for s in (1, -1):
    for f, d in ((1.0, .7), (.2, .25), (-.7, -.35)): tubo([(s * .48, f, -.62), (s * 1.12, f + d * .5, -.98), (s * .98, f + d, -1.72), (s * .80, f + d * 1.25, -1.98)], lambda t: .075 - .035 * t, FERRO, 5); giro([(.0, -.11), (.11, 0), (0, .11)], 6, OTTONE, su(s * 1.12, f + d * .5, -.98), piega=80)
    for f in (.50, -.55): giro([(.0, -.26), (.19, -.18), (.26, 0), (.19, .18), (0, .26)], 10, OTTONE, su(s * .66, f, .70), piega=80); tubo([(s * .66, f, .70), (s * 1.25, f + .05, .82)], lambda t: .15 - .07 * t, OTTONE, 7)
# the hook and its winch, for who needs a lift
giro([(.16, -.20), (.22, -.16), (.22, .16), (.16, .20)], 10, LEGNO[1], su(0, -.35, -.98) @ ASSE); [box(s * .24, s * .30, -.5, -.2, -1.12, -.70, OTTONE, .02) for s in (1, -1)]
