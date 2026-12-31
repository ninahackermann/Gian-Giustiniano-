// The nest at the finish of the jazz course: an old parade drum of New Orleans, where jazz was born: walnut and maple, cords and leather. Its skin gave way under the eggs and the mother has filled it
// with straw, twigs and strips of sheet music. Behind it leans a small saxophone of old brass: a note comes out of it for every chick that is born, and one of the drumsticks on the rim taps once.
// Few things, their own colours, few and low sounds. Pictures: art/nidi_foto.js. Light and shadow between the pieces: art/nidi_ombre.js.
import * as THREE from 'three';
import { isMobile, rng, project, roadY } from './core.js';
import { nota } from './note.js';
import { Corpo, roba, foglio, superficie, terra, curva, sta, letto, pos, su, add, sub, mul, nor, cross, mix, PI, P2, S, C } from './nidi_kit.js';

// ---------- substances ----------
const CAS = { carta: [0, 0, 1024, 150], carta2: [0, 150, 1024, 150], legno: [0, 300, 1024, 96], incisione: [0, 396, 640, 320], pelle: [640, 396, 320, 320], noce: [0, 716, 684, 252], corda: [0, 972, 684, 40], paglia: [684, 716, 340, 292] };
const TINTE = /*tinte*/{carta:[0.7254,0.6431,0.4686],carta2:[0.7213,0.6379,0.4628],legno:[0.5897,0.367,0.1575],incisione:[0.4429,0.3938,0.3139],pelle:[0.8606,0.7966,0.6702],noce:[0.1369,0.0598,0.0214],corda:[0.4892,0.366,0.1904],paglia:[0.3615,0.2986,0.1593]}/*fine*/, foto = (k, ro, me = 0) => roba(TINTE[k] || [0.6, 0.5, 0.4], me, ro, { cas: CAS[k] });
const ORO = roba([0.60, 0.415, 0.185], 1, 0.36), ORO_S = roba([0.46, 0.30, 0.13], 1, 0.46), CROMO = roba([0.42, 0.31, 0.17], 1, 0.44), NERO = roba([0.020, 0.016, 0.014], 0, 0.42), GOMMA = roba([0.03, 0.026, 0.024], 0, 0.85), PERLA = roba([0.66, 0.63, 0.60], 0, 0.28); // brass that has lost its varnish
const NOCE = foto('noce', 0.40), ACERO = { ...foto('noce', 0.44), c: [0.50, 0.285, 0.115] }, FILO = roba([0.62, 0.43, 0.22], 0, 0.5), CORDA = foto('corda', 0.92), CUOIO = roba([0.205, 0.092, 0.036], 0, 0.62), FORO = roba([0.018, 0.010, 0.006], 0, 0.9);
const PAGLIA = ['#d6b978', '#c2a261', '#e3cd92', '#b08f52', '#d2b06a'].map(c => roba(c, 0, 0.85)), RAMO = ['#7a5f45', '#6d5a48', '#8c7355'].map(c => roba(c, 0, 0.9));
const F = foglio('nido_jazz.webp');
// what the gold sees: the violet night above, the lights of the town on the horizon, the lit street below; two warm lights, tall and narrow
const STUDIO = `vec3 studio(vec3 r, float b){ float y = r.y, w = .04 + b * .9; vec2 h = r.xz / max(length(r.xz), .001);
  vec3 c = mix(mix(vec3(.66, .47, .31), vec3(.15, .090, .070), smoothstep(-.05, -1., y)), mix(vec3(.34, .24, .25), vec3(.075, .052, .125), smoothstep(-.02, .8, y)), smoothstep(-w, w * .5, y));
  c += vec3(1.5, .90, .48) * exp(-pow((y - .04) / (.06 + b * .35), 2.)) * (.6 + .4 * sin(h.x * 9. + h.y * 7.)) / (1. + b * 3.);
  float al = smoothstep(-.95, -.55, y) * smoothstep(.97, .75, y);
  c += vec3(3.3, 2.5, 1.6) * al * smoothstep(.17 + w * .7, .17 - w * .35, acos(clamp(dot(h, vec2(-.85, .53)), -1., 1.)));
  c += vec3(1.4, 1.0, .68) * al * smoothstep(.34 + w * .7, .34 - w * .35, acos(clamp(dot(h, vec2(.97, -.24)), -1., 1.)));
  return c; }`;
const materia = superficie('jazz', F.u, STUDIO, { rilievo: 0.10 });
// ---------- the drum ----------
const NL = 11, GIRI = 3, uvN = (y0, y1) => (u, v, a, p) => { const t = a / P2 * GIRI * 2 % 2; return [0.004 + 0.992 * (t <= 1 ? t : 2 - t), 0.02 + 0.96 * Math.min(1, Math.max(0, (p[1] - y0) / (y1 - y0)))]; }; // the walnut goes six times round it, turned over each time
function tamburo(B, r) {
  B.tornio([[3.26, 0.36], [3.32, 0.52], [3.345, 1.30], [3.32, 2.06], [3.28, 2.20]], 72, NOCE, { uv: uvN(0.36, 2.20), spigolo: 0.1 });
  for (const y of [0.60, 2.00]) B.tornio([[3.322, y - 0.022], [3.336, y - 0.018], [3.336, y + 0.018], [3.322, y + 0.022]], 72, FILO, { spigolo: 0.2 }); // two threads of light wood let into the walnut
  // the two hoops of bent maple
  const cerchio = [[3.36, 2.10], [3.47, 2.075], [3.565, 2.095], [3.60, 2.15], [3.605, 2.38], [3.575, 2.475], [3.50, 2.515], [3.43, 2.49], [3.40, 2.40]]; B.tornio(cerchio, 72, ACERO, { uv: uvN(1.2, 3.4), spigolo: 0.15 }); B.tornio(cerchio.map(([a, y]) => [a, 2.60 - y]).reverse(), 60, ACERO, { uv: uvN(0, 2.2), spigolo: 0.15 });
  // one cord goes up and down through the holes of the hoops; where it turns, a tug of leather holds it tight
  for (let i = 0; i < NL; i++) { const d = 180 / NL, g = 0.5 * d + i * 360 / NL, vicino = g < 118 || g > 242, c = g + d; // (g: a hole of the upper hoop; c: the hole of the lower one)
    for (const e of [-1, 1]) { const q = g + e * d, o = x => q - e * d * x; B.corda(curva([su(g, 3.50, 2.31), su(g + e * 0.4, 3.665, 2.24), su(o(0.50), 3.52, 1.62), su(o(0.105), 3.475, 1.06), su(o(0.085), 3.475, 0.72), su(o(0.05), 3.665, 0.37), su(q, 3.50, 0.30)], vicino ? 5 : 3), 0.052, CORDA, vicino ? 7 : 4, { tile: 2.1, fitto: vicino ? 16 : 8 }); }
    for (const [q, y] of [[g, 2.30], [c, 0.30]]) B.con(sta(su(q, 3.602, y), su(q, 1, 0), [0, 1, 0]), () => B.tornio([[0.105, -0.01], [0.092, 0.016], [0.05, 0.006], [0, 0.004]], vicino ? 12 : 7, FORO, { spigolo: 0.2 }));
    B.velo(vicino ? 16 : 8, 3, (u, v) => { const m = 0.150 + 0.028 * v, a = -u * P2; return su(c + m * S(a) / 3.48 * 57.3, 3.475 + 0.092 * C(a), 0.74 + 0.34 * v); }, CUOIO, { k: (u, v) => 0.80 + 0.34 * Math.min(1, 7 * Math.min(v, 1 - v)) }); }
  // the skin, torn: here it curls up, there it hangs down; in front it stays low, so that the chicks can be seen
  const den = a => 3.06 + 0.15 * S(a * 5 + 1) + 0.10 * S(a * 11 + 2.2) + 0.07 * S(a * 23 + 0.7), alza = a => { const g = a - Math.atan2(-0.902, 0.432), f = 0.5 - 0.5 * C(g); return (0.20 * f + 0.02) * (0.5 + 0.5 * S(a * 7 + 0.6)) - 0.05; };
  B.velo(110, 4, (u, v) => { const a = u * P2, R = 3.44 + (den(a) - 3.44) * v, h = alza(a) * v * v * v; return [S(a) * (R + 0.10 * Math.max(0, h) * v * 4), 2.475 - 0.03 * v * v + h, C(a) * (R + 0.10 * Math.max(0, h) * v * 4)]; }, { ...foto('pelle', 0.70), c: [0.60, 0.44, 0.255] }, { uv: (u, v) => [0.5 + 0.48 * S(u * P2) * (1 - 0.16 * v), 0.5 + 0.48 * C(u * P2) * (1 - 0.16 * v)], k: (u, v) => 1 - 0.12 * Math.pow(v, 6) });
  // straw: the bed (a picture with its relief), some whole stalks on it, and what sticks out over the rim
  B.tornio([[0, 1.86], [1.6, 1.87], [2.3, 1.93], [2.8, 2.09], [3.2, 2.32], [3.42, 2.44]], 36, foto('paglia', 0.85), { uv: (u, v, a, p) => [0.5 + 0.5 * S(a) * p[0] / 3.5, 0.5 + 0.5 * C(a) * p[0] / 3.5], spigolo: 0.2 }); const uno = A => A[r() * A.length | 0], tra = (a, b) => a + (b - a) * r();
  for (let i = 0; i < 180; i++) { const a = r() * P2, m = 0.15 + 2.95 * Math.sqrt(r()), so = i / 180, l = tra(0.7, 1.8), d = a + PI / 2 + (r() - 0.5) * 1.6, o = [S(a) * m, 0, C(a) * m], e = [S(d) * l / 2, 0, C(d) * l / 2], P = [add(o, e, -1), o, add(o, e)].map((p, k) => { const w = Math.hypot(p[0], p[2]), f = w > 3.2 ? 3.2 / w : 1; return [p[0] * f, letto(Math.min(w, 3.2)) + (k === 1 ? 0.03 : -0.02) + 0.06 * so + r() * 0.03, p[2] * f]; }); B.tubo(P, t => 0.022 - 0.009 * t, uno(PAGLIA), 3, { tappa: false, k: () => 0.72 + 0.4 * so }); }
  for (let i = 0; i < 132; i++) { const g = r() * 360, l = tra(0.7, 1.7), v = r() < 0.5 ? 1 : -1, h = tra(0.02, 0.20), q = r() < 0.42 ? uno(RAMO) : uno(PAGLIA), w = v * l * 9, z = 0.35 + 0.9 * r(); B.tubo(curva([su(g - w * z, 2.95 + 0.2 * r(), 2.34 + h * 0.3), su(g, 3.44 + r() * 0.12, 2.575 + h * 0.35), su(g + w * (1.15 - z), 3.70 + r() * 0.26, 2.56 + h * 0.5 - 0.22 * r())], 4), t => (q.ro > 0.88 ? 0.032 : 0.022) * (1 - 0.55 * t), q, 3, { tappa: false }); }
}

// ---------- the saxophone, in centimetres: the bell opens towards +z and up, the keys look towards +x ----------
const curvaR = (R, t) => { const x = t * (R.length - 1), i = Math.min(R.length - 2, x | 0), f = x - i, g = f * f * (3 - 2 * f); return R[i] + (R[i + 1] - R[i]) * g; };
const CORPO = [[0, 56, -8], [0, 45, -7.5], [0, 32, -6.8], [0, 18, -6.1], [0, 10.4, -5.6], [0, 5.6, -3.6], [0, 4.0, 0], [0, 5.6, 3.7], [0, 10.4, 5.9], [0, 17, 7.0], [0, 23.5, 8.4], [0, 28.5, 10.2], [0, 32.0, 12.3]], CORPO_R = [1.45, 1.9, 2.45, 2.95, 3.2, 3.35, 3.5, 3.6, 3.75, 4.1, 4.9, 6.4, 9.3];
const BOCCA = [0, 33.4, 13.2]; // where the music comes out
function sassofono(B) {
  const NC = 84, P = curva(CORPO, NC), R = t => curvaR(CORPO_R, t), k0 = 54; // the tube up to the bell, then the bell with its engraving
  const A = P.slice(0, k0 + 1).filter((_, i) => i % 2 === 0), Z = P.slice(k0).filter((_, i) => i % 2 === 0); B.tubo(A, t => R(t * k0 / NC), ORO, 16, { tappa: false });
  B.tubo(Z, t => R((k0 + (NC - k0) * t) / NC), { ...ORO, cas: CAS.incisione }, 26, { tappa: false, uv: (t, a) => [(a + 0.25) % 1.0001, t] }); const T = nor(sub(P[NC], P[NC - 1])), M = sta(P[NC], T, [1, 0, 0]);
  B.con(M, () => { B.tornio([[9.2, -0.25], [9.6, -0.12], [9.72, 0.25], [9.3, 0.52], [8.7, 0.25], [7.2, -0.9], [5.7, -3.0], [4.6, -6.5], [3.9, -11]], 32, ORO, { spigolo: 0.1 }); B.tornio([[0, -10.6], [4.2, -10.6]], 12, NERO); });
  // rings where the pieces join
  const anello = (t, h, d) => { const i = Math.min(NC - 1, Math.round(t * NC)), q = P[i], e = nor(sub(P[i + 1], P[Math.max(0, i - 1)])); B.con(sta(q, e, [1, 0, 0]), () => B.tornio([[R(t) - 0.05, -h], [R(t) + d, -h * 0.7], [R(t) + d, h * 0.7], [R(t) - 0.05, h]], 16, ORO_S, { spigolo: 0.4 })); }; anello(0.005, 1.0, 0.35); anello(0.31, 0.7, 0.30); anello(0.625, 0.7, 0.30);
  // the neck, its key, the mouthpiece with its ligature
  B.tubo(curva([[0, 56.5, -8], [0, 61.5, -8.5], [0, 66, -11], [0, 67.6, -15.5], [0, 66.4, -20], [0, 64.0, -23.5]], 16), t => 1.36 - 0.52 * t, ORO, 10, { tappa: false }); B.con(sta([0, 57.6, -8.05], [0, 1, -0.05]), () => B.tornio([[1.35, -0.9], [1.95, -0.8], [1.95, 0.5], [1.35, 0.8]], 14, ORO_S, { spigolo: 0.6 }));
  B.tubo(curva([[0, 60.5, -6.2], [0, 65.4, -8.2], [0, 68.7, -12.0], [0, 69.0, -16.0]], 8), 0.24, ORO_S, 5); B.con(sta([0, 69.0, -16.0], [0, 1, -0.25]), () => B.tornio([[0, 0.35], [0.7, 0.3], [0.85, 0], [0.7, -0.5]], 10, ORO));
  const d = nor(sub([0, 57.6, -31.4], [0, 64.0, -23.5])), b0 = add([0, 64.0, -23.5], d, -1.4), BM = Array.from({ length: 9 }, (_, i) => add(b0, d, i * 1.40)); B.tubo(BM, t => t < 0.12 ? 1.15 : t < 0.55 ? 1.42 - 0.1 * t : 1.42 - 0.1 * t - 1.05 * Math.pow((t - 0.55) / 0.45, 1.25), NERO, 10); for (const w of [3.2, 5.0]) B.con(sta(add(b0, d, w), d), () => B.tornio([[1.36, -0.35], [1.64, 0], [1.36, 0.35]], 12, ORO_S, { spigolo: 0.4 }));
  // a key cup: on its chimney, with its arm; perla: the touch of mother-of-pearl
  const suT = (y, giro) => { let i = 0; while (i < NC / 2 && P[i + 1][1] > y) i++; const f = (P[i][1] - y) / Math.max(1e-6, P[i][1] - P[i + 1][1]), q = mix(P[i], P[i + 1], f), e = nor(sub(P[i + 1], P[i])), n = nor(cross(e, [1, 0, 0])), o = nor(add(mul([1, 0, 0], C(giro)), n, -S(giro))); return [q, o, R((i + f) / NC)]; };
  const tazza = (q, o, r, alto = 1.0, perla = 0, n = 14) => B.con(sta(q, o, [0, 1, 0]), () => { B.tornio([[r * 0.93, -0.9], [r * 0.93, alto * 0.45]], n, ORO_S); B.tornio([[r * 0.90, alto * 0.42], [r * 1.06, alto * 0.50], [r * 1.04, alto * 0.84], [r * 0.78, alto * 1.06], [r * 0.42, alto * 1.16], [0, alto * 1.24]], n, ORO, { spigolo: 0.3 }); if (perla) { B.tornio([[perla * 1.12, alto * 1.1], [perla * 1.18, alto * 1.42], [perla * 1.02, alto * 1.52]], 10, ORO_S, { spigolo: 0.4 }); B.tornio([[perla * 1.03, alto * 1.47], [perla * 0.7, alto * 1.56], [0, alto * 1.60]], 10, PERLA, { spigolo: 0.1 }); } });
  const G0 = 0.10, PILE = [[14.4, 2.55, 0.95], [20.4, 2.45, 0.95], [26.2, 2.25, 0.95], [32.6, 1.95, 0.85], [37.2, 1.80, 0.85], [41.4, 1.65, 0.80], [45.2, 1.35, 0]]; for (const [y, r, p] of PILE) { const [q, o, R1] = suT(y, G0); tazza(add(q, o, R1 + 0.55), o, r, 1.0, p); }
  for (const [y, r] of [[48.6, 1.15], [51.6, 1.05]]) { const [q, o, R1] = suT(y, -0.75); tazza(add(q, o, R1 + 0.4), o, r, 0.8, 0, 10); }
  for (const [y, r] of [[17.2, 1.35], [23.4, 1.3], [29.6, 1.2]]) { const [q, o, R1] = suT(y, 1.25); tazza(add(q, o, R1 + 0.4), o, r, 0.8, 0, 10); }
  // on the bow and on the bell: the big low notes, each under its guard
  const grande = (i, r, giro) => { const q = P[i], e = nor(sub(P[i + 1], P[i - 1])), n = nor(cross(e, [1, 0, 0])), o = nor(add(mul([1, 0, 0], C(giro)), n, -S(giro))), c = add(q, o, R(i / NC) + 0.7); tazza(c, o, r, 1.25, 0, 16); B.con(sta(c, o, [0, 1, 0]), () => { for (let k = 0; k < 3; k++) { const a = k / 3 * P2 + 0.5, x = S(a), z = C(a); B.tubo(curva([[x * r * 1.32, -0.8, z * r * 1.32], [x * r * 1.30, 1.6, z * r * 1.30], [x * r * 0.85, 2.7, z * r * 0.85], [0, 2.95, 0]], 5), 0.20, ORO_S, 4, { tappa: false }); } B.tornio([[0, 3.25], [0.7, 3.15], [0.75, 2.8], [0, 2.7]], 8, ORO); }); }; grande(38, 2.75, 0.0); grande(54, 2.9, 0.15); grande(64, 3.0, 0.2);
  // rods that run along the body on their posts, and the arms of the cups
  for (const [g, y0, y1, d1] of [[0.95, 12, 47, 1.35], [-0.72, 11, 46, 1.35], [-1.15, 15, 53, 1.0]]) { const L = []; for (let y = y1; y >= y0; y -= 7) { const [q, o, R1] = suT(y, g); L.push(add(q, o, R1 + d1)); B.tubo([add(q, o, R1 - 0.1), add(q, o, R1 + d1)], 0.26, ORO_S, 4, { tappa: false }); B.palla(add(q, o, R1 + d1), 0.52, ORO, 6, 4); } B.tubo(L, 0.30, CROMO, 5); }
  for (const [y, r] of PILE) { const [q, o, R1] = suT(y, G0), [q2, o2, R2] = suT(y + 0.4, 0.95); B.tubo(curva([add(q2, o2, R2 + 1.35), add(mix(q, q2, 0.5), nor(add(o, o2)), (R1 + R2) / 2 + 2.0), add(q, o, R1 + 0.55 + 1.12)], 4), 0.26, ORO_S, 4, { tappa: false }); }
  // the brace between body and bell
  B.tubo([[0, 25.5, -6.0], [0, 24.6, 6.0]], 0.42, ORO_S, 6, { tappa: false }); B.con(sta([0, 25.1, 0.4], [1, 0, 0], [0, 1, 0]), () => B.tornio([[1.1, -0.3], [1.9, -0.3], [1.9, 0.3], [1.1, 0.3], [1.1, -0.3]], 12, ORO, { spigolo: 0.8 }));
}
// its stand: a black fork that holds the bow and the body
function cavalletto(B, y) { for (let i = 0; i < 3; i++) { const a = i / 3 * P2 + 0.6; B.tubo([[0, 11, -1], [S(a) * 11, y + 5, C(a) * 11 - 1], [S(a) * 17, y, C(a) * 17 - 1]], 0.55, NERO, 5, { tappa: false }); B.palla([S(a) * 17, y + 0.4, C(a) * 17 - 1], 0.95, GOMMA, 6, 4); } B.tubo(curva([[-4.5, 5, 1], [-4.2, 1.2, 0.6], [0, -0.6, 0], [4.2, 1.2, 0.6], [4.5, 5, 1]], 8), 0.6, GOMMA, 5); B.tubo([[0, -0.6, 0], [0, y + 6, -1]], 0.6, NERO, 5, { tappa: false }); B.tubo([[0, y + 6, -1], [0, 40, -12.2]], 0.5, NERO, 5, { tappa: false }); B.tubo(curva([[-3.2, 40, -6], [-3.4, 40, -10], [0, 40, -12.2], [3.4, 40, -10], [3.2, 40, -6]], 6), 0.55, GOMMA, 5); }

// where the big pieces stand: [middle, height], how big a centimetre is
const SAX = { p: pos(-2.95, -3.55, 0.46), k: 0.090, g: 0.62 };
const baseSax = new THREE.Matrix4().makeBasis(...[pos(-S(SAX.g), C(SAX.g), 0), [0, 1, 0], pos(C(SAX.g), S(SAX.g), 0)].map(a => new THREE.Vector3(...a))).multiply(new THREE.Matrix4().makeScale(SAX.k, SAX.k, SAX.k)).setPosition(...SAX.p);
const bocca = new THREE.Vector3(...BOCCA).applyMatrix4(baseSax);

// a drumstick, from its butt (0, 0, 0) along y
const LB = 3.35; const bacchetta = B => B.tornio([[0, 0], [0.075, 0.010], [0.102, 0.05], [0.105, LB * 0.70], [0.092, LB * 0.80], [0.056, LB * 0.925], [0.050, LB * 0.945], [0.068, LB * 0.957], [0.080, LB * 0.975], [0.068, LB * 0.992], [0, LB]], 12, foto('legno', 0.42), { uv: (u, v, a, p) => [p[1] / LB, u], spigolo: 0.1 });

// ---------- the strips of sheet music she has woven in ----------
const coda = (u, v, l) => u * (1 - l * (1 - Math.abs(2 * v - 1))); // (its end is cut like a swallow's tail)
function striscia(B, P, W, q, da, aa) { const c = curva(P, 24); B.velo(20, 2, (u, v) => { const x = coda(u, v, 0.08) * 24, i = Math.min(23, x | 0), p = mix(c[i], c[i + 1], x - i), T = nor(sub(c[Math.min(24, i + 1)], c[Math.max(0, i)])), o = nor([p[0], 0.5, p[2]]), X = nor(cross(T, o)); return add(p, X, (v - 0.5) * W); }, q, { uv: (u, v) => [da + (aa - da) * u, 1 - v] }); }

// what throws the shadows: the same things in a few triangles, a little thinner than the true ones
function ombre(B) { const q = ORO, P = curva(CORPO, 16); B.tornio([[3.26, 0.02], [3.26, 2.30], [3.55, 2.42], [3.38, 2.46]], 24, q); B.con(baseSax, () => { B.tubo(P, t => curvaR(CORPO_R, t) * 0.90, q, 7); B.tubo(curva([[0, 56, -8], [0, 66, -11], [0, 67.6, -15.5], [0, 57.6, -31.4]], 6), 1.0, q, 4); }); }

export function pezzi() { const r = rng(29), A = new Corpo(), K = new Corpo(), O = new Corpo(); tamburo(A, r); A.con(baseSax, () => { sassofono(A); cavalletto(A, -SAX.p[1] / SAX.k); }); const C1 = { ...foto('carta', 0.80) }, C2 = { ...foto('carta2', 0.80) };
  // over the rim, in front on the left and on the right; two more run round the bed, half hidden by the straw
  striscia(A, [su(-14, 2.75, 2.36), su(-21, 3.30, 2.60), su(-26, 3.70, 2.55), su(-29, 3.80, 2.12), su(-30, 3.78, 1.66), su(-27, 3.92, 1.34), su(-22, 3.90, 1.44)], 0.42, C2, 0.05, 0.55); striscia(A, [su(-74, 2.9, 2.42), su(-69, 3.4, 2.63), su(-63, 3.74, 2.54), su(-58, 3.80, 1.98), su(-55, 3.78, 1.42)], 0.40, C1, 0.34, 0.80);
  striscia(A, [su(38, 2.70, 2.34), su(45, 3.28, 2.60), su(51, 3.70, 2.56), su(55, 3.82, 2.16), su(57, 3.86, 1.78)], 0.38, C1, 0.05, 0.42); striscia(A, [su(150, 2.80, 2.40), su(164, 3.20, 2.62), su(180, 3.42, 2.74), su(196, 3.30, 2.66), su(212, 2.95, 2.46)], 0.40, C2, 0.40, 0.92); striscia(A, [su(-128, 2.6, 2.30), su(-114, 3.02, 2.54), su(-100, 3.30, 2.66), su(-88, 3.24, 2.58)], 0.36, C1, 0.50, 0.95);
  bacchetta(K); ombre(O); return { fermo: A, bacchetta: K, ombra: O }; }

// the drumsticks, crossed on the rim: where the butt and the tip are
const RIPOSO = [[su(66, 2.62, 2.44), su(88, 5.35, 2.98)], [su(96, 2.62, 2.50), su(78, 5.45, 3.06)]], vA = new THREE.Vector3(), vB = new THREE.Vector3(), SU = new THREE.Vector3(0, 1, 0);
const metti = (m, a, b) => { m.position.set(...a); vA.set(...a); vB.set(...b).sub(vA).normalize(); m.quaternion.setFromUnitVectors(SU, vB); };

let CASA = null, OMBRE = {}; export const carica = () => Promise.all([F.carica(), import('./modelli/nido_jazz_ombre.js').then(m => { OMBRE = m.default; }).catch(() => {})]);
export function casa() { if (!CASA) { const q = pezzi(); CASA = { fermo: q.fermo.mesh(materia, OMBRE.fermo), bacchetta: q.bacchetta.mesh(materia), ombra: q.ombra.ombra(), terra: terra([[0, 0, 3.40, 4.6, 0.62], [SAX.p[0], SAX.p[2], 0.5, 1.9, 0.42]]) }; }
  const g = new THREE.Group(), uno = (k, nome = k) => { const m = CASA[k].clone(); m.userData = { keep: true, vivo: true }; m.name = 'jazz_' + nome; g.add(m); return m; }; uno('fermo'); uno('ombra'); uno('terra').renderOrder = 1; for (const i of [0, 1]) metti(uno('bacchetta', 'bacchetta' + i), ...RIPOSO[i]); return g; }

// ---------- what lives in it ----------
export function vivo({ par, M, o }) { let buio = null, parte = 1e9; const K = []; par.traverse(q => { if (q.name === 'jazz_terra') buio ||= q; if (q.name === 'jazz_bacchetta0') K[0] ||= q; if (q.name === 'jazz_bacchetta1') K[1] ||= q; }); if (!K[1]) return null; const w = new THREE.Vector3(), colpo = [1e9, 1e9]; let prossima = 0, n = 0, nati = 0, volate = 0; const rumore = (...a) => o()?.rumore?.(...a);
  const vola = () => { w.copy(bocca); par.localToWorld(w); const q = project(w.x, w.z, 4412); const x = (volate++ % 2 ? 1 : -1.25) * (0.5 + 0.5 * Math.random()); nota(q.s, q.u, w.y - roadY(q.s) + 0.1, { v: -0.30 + 0.30 * x, verso: q.u - 0.9 - 0.55 * x, su: 2.3, k: 0.52, dura: 3.2, oro: true }); }; /* (0.87, -0.49 along and across the road = to the right in the picture) */
  return { via(stelle, S) { n = stelle; parte = S.parte; /* (with one star the nest flies away: its dark on the ground does not) */ nati = 0; prossima = 0; },
    suono(id) { if (id !== 'nato' || n < 3) return; nati++; colpo[nati % 2] = 0; rumore('bacchette', 0.16, 0.92 + 0.04 * nati); vola(); }, // a tap on the hoop and a note for every chick
    tick(t, dt, T, corre) { if (buio) buio.visible = !corre || t < parte; if (!corre) return;
      for (const i of [0, 1]) { if (colpo[i] > 2) continue; const a = colpo[i] += dt, su = a < 0.10 ? a / 0.10 * 0.16 : 0.62 * S(Math.min(1, (a - 0.10) / 0.62) * PI) + 0.16 * Math.max(0, 1 - (a - 0.10) / 0.2); metti(K[i], add(RIPOSO[i][0], [0, 1, 0], 0.12 * su), add(RIPOSO[i][1], [0, 1, 0], su)); if (a > 0.9) { colpo[i] = 1e9; metti(K[i], ...RIPOSO[i]); } }
      // she sings, and now and then the saxophone answers
      if (M.canta > 0 && t > 2) { prossima -= dt; if (prossima < 0) { prossima = 1.35; vola(); } } } }; }
