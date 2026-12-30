// The shape of every course seen from above and its climbs, metre by metre. Nothing is drawn here: core.js reads the tables.
// via: the corners of the course on a map (x to the right, z ahead) with the radius of the bend that rounds each one; the whole
// drawing is scaled so that the finish (the last point) is FINE metres from the start. quote: [metre, height]: between two
// points the slope is steady (long climbs, long descents), rounded where it changes. volo: the stretches (160 m each) with the
// hang-glider ramp, on the brow of a hill. guado: where the road runs through the water. salti: the stretches of jumps, on level
// ground, and which kind (salto.js). No two climbs are alike: some rise steadily, some have a terrace half way, some end (or begin) with a wall.
// cubi: the rows of boxes; where two are far apart others are added in between (riempi), away from the jumps and the flights
export const FINE = 4350;
export const FORME = {
  // a figure of eight: the motorway climbs over itself
  citta: { alza: 1.2, via: [[0, 0], [0, 540, 110], [580, 540, 110], [600, 130, 110], [30, 150, 140], [-130, 90, 140], [-470, 100, 110], [-480, -420, 110], [90, -430, 110], [80, 0, 130], [150, 150, 130], [160, 690]],
    quote: [[0, 9], [390, 9], [860, 56], [1100, 56], [1390, 32], [1750, 32], [2160, 11], [2520, 11], [2770, 28], [3000, 62], [3230, 62], [3800, 13], [5400, 13]], salti: [[190, 'bisarca'], [3010, 'spettacolo'], [3322, 'acquario'], [3522, 'acquario2'], [3920, 'bisarche']], cubi: [560, 1180, 1800, 2520, 3232, 3730], balzi: [[893, 'bolla', '', 190], [1500, 'droni', 'LXBEA', 36]] },
  // a bolt of lightning: up onto the mesa, along the brink, down into the canyon
  deserto: { via: [[0, 0], [0, 290, 150], [90, 520, 150], [40, 860, 110], [330, 960, 110], [560, 640, 150], [480, 330, 130], [740, 60, 120], [1080, 170, 120], [1050, 540, 150], [1200, 820, 120], [1540, 780, 120], [1660, 430, 140], [1990, 330, 140], [2160, 20]],
    quote: [[0, 8], [330, 8], [920, 78], [1170, 78], [1640, 14], [2000, 14], [2250, 50], [2310, 52], [2540, 86], [2790, 86], [2960, 64], [3290, 64], [3740, 13], [5400, 12]], volo: [6], salti: [[164, 'cammello'], [3862, 'mano']], cubi: [560, 1500, 2440, 3580], quieto: [3080, 3300] },
  // hairpins up the mountain, then the long way down
  neve: { via: [[0, 0], [0, 270, 110], [370, 330, 100], [410, 560, 100], [10, 620, 100], [-30, 850, 100], [370, 910, 100], [410, 1140, 100], [10, 1200, 100], [-30, 1440, 110], [270, 1660, 140], [590, 1510, 140], [850, 1720, 130], [800, 2040, 140], [1090, 2230, 130], [1440, 2100]],
    quote: [[0, 8], [560, 8], [880, 62], [1290, 64], [1560, 104], [1640, 105], [1960, 148], [2220, 150], [2660, 94], [2920, 92], [3480, 20], [3700, 14], [5400, 14]], volo: [13], salti: [[1150, 'cunette'], [3010, 'spighe1'], [3214, 'spighe2']], cubi: [600, 1330, 2720, 3600, 4040], quieto: [2960, 3940], balzi: [[886, 'ghiaccio', 'LXBC', 46]] },
  // a snake towards the volcano: every bend brings it closer, then the road climbs a ridge, enters the mountain through a gate and ends on
  // an island in the heart of it (cuore.js). cono: where the volcano stands, porta: the gate, sala: where the great cavern begins
  vulcano: { cono: [73, 6], via: [[0, -3000], [0, -2710, 150], [330, -2530, 140], [430, -2180, 130], [70, -1970, 130], [-390, -2030, 130], [-600, -1700, 130], [-340, -1400, 130], [-560, -1090, 130], [-190, -910, 130], [210, -1000, 130], [470, -740, 130], [14.6, -23]],
    quote: [[0, 4], [420, 4], [960, 58], [1180, 58], [1590, 10], [1930, 10], [2150, 44], [2420, 66], [2660, 66], [2980, 26], [3330, 26], [3640, 38], [3990, 49], [4155, 47.5], [4275, 32], [5400, 32]], volo: [], salti: [[1092, 'basalto']], cubi: [440, 860, 1580, 2300, 3480], quieto: [3900, 4600], porta: 4000, sala: 4132, balzi: [[1788, 'blocchi', 'LCXL', 32], [3212, 'blocchi', 'LSDXCL', 32], [3696, 'blocchi', 'CDSL', 32]] },
  // a horseshoe round the bay: the lighthouse is always in sight on the other side
  faro: { via: [[0, 0], [0, 280, 150], [100, 530, 150], [-20, 800, 150], [90, 1100, 150], [-40, 1420, 140], [-330, 1640, 140], [-690, 1600, 140], [-900, 1330, 140], [-850, 770, 150], [-935, 430, 150], [-800, 120, 150], [-850, -330]],
    quote: [[0, 14], [310, 14], [880, 80], [1100, 80], [1580, 24], [1930, 24], [2160, 44], [2440, 88], [2745, 88], [3075, 2.8], [3500, 2.8], [3780, 17], [5400, 16]], salti: [[1400, 'treno'], [1700, 'gregge'], ...[0, 1, 2, 3, 4, 5, 6, 7].map(i => [3608 + i * 78, 'fascio'])], cubi: [226, 930, 1560, 2360, 3560], balzi: [[318, 'aquilone', '', 452], [2712, 'fune', '', 372], [3164, 'balene', 'LSCXDL', 36]] },
  // a ring round the lagoon, with a bite in it
  isola: { alza: 1.22, via: [[0, 0], [10, 430, 170], [-230, 740, 140], [-620, 690, 140], [-900, 930, 140], [-1270, 780, 140], [-1360, 400, 140], [-1110, 90, 130], [-1270, -260, 140], [-1040, -590, 130], [-650, -550, 130], [-420, -800, 130], [-60, -830, 140], [250, -620, 140], [400, -230]],
    quote: [[0, 4], [1020, 4], [1400, 50], [1540, 50], [1960, 4], [2790, 4], [2930, 4], [3084, 62], [3180, 64], [3300, 67], [3440, 62], [3476, 60], [3634, 4], [3990, 4], [4140, 7], [5400, 6]], salti: [[500, 'onda'], [812, 'onda'], [1250, 'granchio'], [1424, 'geyser'], [3770, 'surf']], cubi: [600, 1000, 1605, 2344, 2900, 3620], guado: [[330, 850], [1990, 2300], [3690, 3980]], giungla: { da: 1790, pool: [1990, 2300], fronte: 2440, fine: 2496 }, balzi: [[3170, 'nuvole', 'ABEA', 54]] },
  // a great S along the cliffs: first round the bay, then round the garden
  costa: { alza: 1.12, via: [[840, 1180], [770, 1510, 130], [430, 1590, 130], [290, 1790, 130], [-80, 1640, 130], [-200, 1260, 130], [-20, 940, 130], [330, 960, 130], [560, 690, 130], [880, 560, 130], [890, 170, 130], [650, -110, 130], [270, -60, 130], [30, -330, 130], [-330, -240]],
    quote: [[0, 8], [330, 8], [560, 38], [620, 39], [800, 70], [1140, 70], [1490, 4], [2150, 4], [2580, 76], [2764, 76], [3060, 9], [3190, 4], [3540, 4], [3840, 34], [5400, 32]], dirupo: [2728, 3040], balzi: [[876, 'ninfee', 'LXBDA', 34]], salti: [[1950, 'tartarughe'], [2436, 'camaleonte'], [3900, 'foglie'], [4100, 'pavone']], cubi: [560, 1420, 2300, 3700], guado: [[1500, 1900], [3200, 3530]] },
  // the history of jazz: from the old town by the river up to the ballrooms, down to the cellar clubs, over the bridge of the parade
  // and up again to the terrace above the lights of the city. parata: where the street parade is stuck in the traffic (parata.js)
  jazz: { alza: 1.15, via: [[0, 0], [0, 420, 140], [-330, 560, 140], [-380, 960, 140], [-40, 1180, 140], [330, 1080, 140], [620, 1300, 140], [960, 1120, 140], [900, 740, 140], [560, 620, 130], [600, 260, 130], [960, 120, 130], [1300, 200]],
    quote: [[0, 8], [400, 8], [515, 9], [655, 42], [770, 44], [1100, 44], [1500, 14], [1900, 14], [2380, 60], [2760, 60], [3150, 24], [3500, 24], [3820, 66], [4060, 66], [4200, 60], [5400, 58]], volo: [6, 17], salti: [[180, 'onde'], [1620, 'doppio'], [3860, 'pontile']], cubi: [440, 850, 1540, 1946, 3560], parata: [3210, 3440], quieto: [1700, 3190] },
  // the history of life (vita.js): it winds left and right like the strand of a double helix
  vita: { alza: 1.15, via: [[0, 0], [0, 400, 140], [420, 560, 140], [430, 940, 140], [20, 1080, 140], [-10, 1460, 140], [410, 1620, 140], [420, 2000, 140], [40, 2140, 140], [20, 2760]],
    quote: [[0, 6], [300, 6], [690, 50], [880, 50], [1290, 14], [1960, 10], [2180, 10], [2540, 50], [2690, 50], [3010, 34], [3130, 20], [3620, 20], [3780, 33], [3990, 20], [4070, 20], [4300, 46], [4480, 46], [4640, 40], [5400, 38]], volo: [], salti: [[752, 'vescicola']], cubi: [540, 1320, 2300, 2590, 3390, 4245], burrone: [2856, 2920], lungo: 4790 },
  // the course "Claudy" (libro.js): a story on a strip of paper; the choices and the turning page are on the straights
  libro: { alza: 1.2, via: [[0, 0], [0, 430, 150], [-120, 620, 140], [-120, 960, 130], [210, 1130, 130], [250, 1480, 130], [-30, 1690, 120], [-30, 2540, 120], [330, 2660, 120], [600, 2420, 130], [540, 2070, 130], [800, 1850, 130], [800, 1180, 150], [930, 900]],
    quote: [[0, 8], [400, 8], [680, 26], [760, 26], [905, 12], [1500, 12], [1760, 32], [2330, 32], [2800, 64], [2940, 64], [3400, 16], [5400, 16]], volo: [11], salti: [[925, 'piega']], cubi: [560, 1180, 1640, 2440, 3060, 3520], quieto: [1800, 2340] },
  // the Gran Tour: a snail, one great bend for each landscape
  giro: { alza: 1.15, via: [[800, -160], [810, 200, 160], [600, 480, 150], [430, 790, 140], [40, 720, 140], [-300, 850, 140], [-620, 610, 140], [-600, 230, 140], [-840, -80, 140], [-680, -470, 140], [-320, -500, 140], [-60, -790, 140], [310, -690, 140], [400, -330, 140], [280, 40, 150], [330, 330]],
    quote: [[0, 12], [320, 12], [600, 42], [900, 42], [1030, 60], [1160, 60], [1500, 3.6], [1900, 3.6], [2140, 30], [2220, 31], [2440, 58], [2720, 58], [3010, 12], [3340, 12], [3660, 58], [3800, 58], [4110, 26], [5400, 24]], volo: [6, 16], salti: [[180, 'onde'], [690, 'scala'], [3160, 'pontile']], cubi: [560, 1940, 2560, 3500], guado: [[1500, 1890]] },
};
// balzi: the ravines without a road, crossed by bouncing from one thing to the next (rimbalzi.js): [first metre, what one bounces on, the rows, metres
// between two rows]. The rows: L = one wide in the middle, C = one in the middle, S = one on the left, D = one on the right, X = two side by side;
// for the clouds, larger: A = a very wide one, B and E = a wide one and a smaller one with the prize, on the left or on the right
const FILE = { L: [[0, 13.5]], C: [[0, 9.5]], S: [[4.7, 9]], D: [[-4.7, 9]], X: [[5.6, 7.8], [-5.6, 7.8]], A: [[0, 17]], B: [[5.6, 9.5, 1], [-5.4, 12]], E: [[-5.6, 9.5, 1], [5.4, 12]] };
const ALTEZZA = { ninfee: () => -1.2, balene: i => 0.25 + 0.7 * ((i * 0.618 + 0.35) % 1) }; // how high over the road, for the kinds that lie lower than the blocks
const balzo = ([a, tipo, righe, passo]) => { if (tipo === 'fune' || tipo === 'bolla' || tipo === 'aquilone') return { a, b: a + passo, tipo, file: [], nodi: [{ s: a - 2, h: 0 }, { s: a + passo + 5, h: 0 }] }; const via = Math.round(passo * 0.75 / 4) * 4, file = [...righe].map((c, i) => ({ s: a + via + i * passo, h: ALTEZZA[tipo] ? ALTEZZA[tipo](i) : 0.2 + 1.5 * ((i * 0.618 + 0.35) % 1), p: FILE[c].map(([u, w, oro = 0]) => ({ u, w, oro, k: 0 })) })), b = a + 2 * via + (righe.length - 1) * passo; return { a, b, tipo, file, nodi: [{ s: a - 2, h: 0 }, ...file, { s: b + 5, h: 0 }] }; };
export const PASSO = 4, LUNGO = 5400; const N = LUNGO / PASSO + 1;
// from the corners to straights and arcs: [metres, curvature] one after the other, for a drawing k times as big
function tratti(via, k) { const o = [], P = via.map(([x, z, r]) => [-x * k, z * k, r]); let len = 0, da = 0; const di = (a, b) => [b[0] - a[0], b[1] - a[1]];
  for (let i = 1; i < P.length; i++) { const d = di(P[i - 1], P[i]), l = Math.hypot(...d); if (i === P.length - 1) { o.push([l - da, 0]); len += l - da; break; }
    const e = di(P[i], P[i + 1]), a = Math.atan2(e[0], e[1]) - Math.atan2(d[0], d[1]), g = Math.atan2(Math.sin(a), Math.cos(a)), t = P[i][2] * Math.tan(Math.abs(g) / 2), L = Math.abs(g) * P[i][2]; o.push([l - da - t, 0], [L, Math.sign(g) / P[i][2]]); len += l - da - t + L; da = t; }
  return { o, len }; }
// a running average: turns corners into easy curves without changing where they lead
function liscia(a, w) { const n = a.length, h = Math.round(w / PASSO / 2), o = new Float64Array(n); let t = 0; const at = i => a[Math.max(0, Math.min(n - 1, i))]; for (let i = -h; i <= h; i++) t += at(i); for (let i = 0; i < n; i++) { o[i] = t / (2 * h + 1); t += at(i + h + 1) - at(i - h); } return o; }
// quieto: a stretch where there is so much to look at that nothing else lies on the road
// more rows of boxes: one every twelve seconds or so, on the first free stretch around the even division
function riempi(F) { const c = [...(F.cubi || [])]; if (!c.length) return c; const libero = x => !(F.salti || []).some(([s]) => x > s - 60 && x < s + 175) && !(F.volo || []).some(v => x > v * 160 - 60 && x < v * 160 + 480) && !(F.guado || []).some(([a, b]) => x > a - 20 && x < b + 20) && !(F.parata && x > F.parata[0] - 40 && x < F.parata[1] + 40) && !(F.quieto && x > F.quieto[0] && x < F.quieto[1]) && !(F.balzi || []).map(balzo).some(z => x > z.a - 60 && x < z.b + 50) && !(F.dirupo && x > F.dirupo[0] - 170 && x < F.dirupo[1] + 80) && !(F.burrone && x > F.burrone[0] - 230 && x < F.burrone[1] + 40), o = [...c], P = [...c, (F.lungo || FINE) - 120];
  for (let i = 0; i < P.length - 1; i++) { const a = P[i], b = P[i + 1], n = Math.floor((b - a) / 380); for (let k = 1; k < n; k++) { const m = a + (b - a) * k / n; for (let d = 0; d <= 140; d += 10) { const x = [m + d, m - d].find(x => libero(x) && o.every(q => Math.abs(q - x) > 300)); if (x) { o.push(Math.round(x)); break; } } } } return o.sort((a, b) => a - b); }
const T = {};
export function tavole(id) { if (T[id]) return T[id]; const F = FORME[id]; let K = new Float64Array(N), Y = new Float64Array(N), a = 0.5, b = 2; for (let i = 0; i < 40; i++) { const m = (a + b) / 2; if (tratti(F.via, m).len < (F.lungo || FINE)) a = m; else b = m; }
  let s = 0; const { o } = tratti(F.via, a); for (const [L, k] of o) { for (let i = Math.max(0, Math.ceil(s / PASSO)); i * PASSO < s + L && i < N; i++) K[i] = k; s += L; }
  K = liscia(liscia(K, 56), 40);
  for (let i = 0; i < N; i++) { const q = i * PASSO; let j = 1; while (j < F.quote.length - 1 && q > F.quote[j][0]) j++; const [a, ya] = F.quote[j - 1], [c, yc] = F.quote[j]; Y[i] = ya + (yc - ya) * Math.min(1, Math.max(0, (q - a) / (c - a))); }
  { let m = 1e9; for (const y of Y) m = Math.min(m, y); const k = F.alza || 1.3; for (let i = 0; i < N; i++) Y[i] = m + (Y[i] - m) * k; } // how much the climbs are stressed
  Y = liscia(liscia(Y, 110), 70);
  return T[id] = { K, Y, volo: F.volo || [], salti: F.salti || [], cubi: riempi(F), balzi: (F.balzi || []).map(balzo), giungla: F.giungla || null, guado: F.guado || [], parata: F.parata || null, quieto: F.quieto || null, burrone: F.burrone || null, dirupo: F.dirupo || null, porta: F.porta || null, sala: F.sala || null, fine: s, scala: a, corto: Math.min(...o.map(q => q[0])), cono: F.cono && [(F.via[0][0] - F.cono[0]) * a, (F.cono[1] - F.via[0][1]) * a] }; }
export function leggi(t, s) { const f = Math.max(0, s) / PASSO, i = Math.min(t.length - 2, f | 0); return t[i] + (t[i + 1] - t[i]) * Math.min(1, f - i); }
