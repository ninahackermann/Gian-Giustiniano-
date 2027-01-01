import sys, re
xm, D = 410.0, float(sys.argv[1])
via = [[0,0],[0,372,102],[-404,372,102],[-404,862,110],[xm+388,862,110],[xm+388,862+D,110],[xm+858,862+D,110],[xm+858,862+D-490,102],[xm+454,862+D-490,102],[xm+454,-900]]
riga = "  // «Capovolta» (capovolta.js): a city that folds. Half way one leaps on to the avenue that hangs overhead, goes through a mirror and drives back through the same town by evening; real metres\n  capovolta: { vero: true, alza: 1, via: " + str(via).replace('.0', '') + ",\n    quote: [[0, 20], [5400, 20]], cubi: [470, 1130, 1810], pochi: true, salti: [], quieto: [0, 400], balzi: [[1620, 'gravita', '', 144]] },\n"
for f in ('capo_g/forme.js',):
    s = open(f).read(); i = s.index("  // «Capovolta» (capovolta.js)"); j = s.index("  arena: {}, // (its lap is in arena_via.js)"); open(f, 'w').write(s[:i] + riga + s[j:])
open('capo_forme_riga.txt', 'w').write(riga)
