// The rivals, on every course but the battle of the eggs. They used to keep a place round the player that went up and down with the clock: whoever drove well and whoever drove badly had the same race.
// Now each of the four runs a race of her own, against everybody. She has her own speed on the straights, in the bends, at the start and in the last stretch; she drifts through the bends and comes out
// with a turbo, takes the boxes, keeps what she finds on the tail of the kart where everybody can see it, and uses it when it is worth it, on whoever is in front or behind: the player or another rival.
// What keeps the race open is mild: whoever is far ahead spares herself a little, whoever has fallen behind pushes harder, and the nearer the nest the less there is of it.
// How strong they are follows whoever is playing (livello): up after a race won, down after one that went badly. A race is always there to be won, and never won already.
import * as THREE from 'three';
import { pathAt, clamp, lerp, sstep, scene } from './core.js';
import { molla, giravolta } from './moto.js';
import { pezzo } from './oggetti.js';

const PI = Math.PI, dritto = a => Math.atan2(Math.sin(a), Math.cos(a)), caso = (a, b) => a + Math.random() * (b - a);
// who they are (metres a second more or less than the race): dr on the straights, cu in the bends, fine in the last stretch; via how good a start, og how clever with what is in the boxes
const CHI = [
  { dr: 0.3, cu: 0.4, via: 0.45, fine: 1.5, og: 0.6 }, // the Ancestral Cockatiel: the champion. She takes her time, and in the last stretch she comes
  { dr: 0.9, cu: -0.9, via: 1.0, fine: -0.3, og: 0.4 }, // Lutina: away like an arrow, fast where the road is straight, wide in the bends
  { dr: -0.2, cu: 1.3, via: 0.6, fine: 0.2, og: 0.4 }, // Perla: nobody drifts like her
  { dr: -0.4, cu: 0.0, via: 0.3, fine: 0.4, og: 1.0 }, // Faccia Bianca: the sly one, never without something on her tail
];
const R = { L: 3, tregua: 0, semi: 0, forte: 0 }; // L: how strong they are today (0-13); tregua: until when nobody may throw anything else at the player

// ---------- how strong ----------
let liv = null; const leggi = q => { if (liv) return liv; try { liv = JSON.parse(localStorage.getItem('pulli_livello')); } catch (e) { } if (!liv || !(liv.l >= 0)) liv = { l: clamp(1.5 + (q?.wins || 0) / 10 + (q?.five || 0) / 10, 1.5, 7), n: 0 }; return liv; };
// after a race: pos, and how many metres ahead of the best of the others (less than zero: behind her)
export function rivaliEsito(pos, metri, q) { const v = leggi(q); let d = [0, 0.7, 0, -0.45, -0.9, -1.3][pos] ?? 0; if (pos === 1) d += 0.6 * sstep(25, 90, metri); else if (pos > 3) d -= 0.5 * sstep(70, 170, -metri); v.l = clamp(v.l + d * (v.n < 6 ? 1.6 : 1), 0, 12); v.n++; try { localStorage.setItem('pulli_livello', JSON.stringify({ l: +v.l.toFixed(2), n: v.n })); } catch (e) { } }

export function rivaliVia(bots, o) {
  R.L = clamp(leggi(o.stats).l + (o.classe === 200 ? 0.8 : o.classe === 100 ? -0.8 : 0) - (o.scuola ? 2 : 0), 0, 13); R.tregua = 0; R.semi = 0;
  const f = [0.7, 0.2, -0.3, -0.8]; for (let i = 3; i > 0; i--) { const j = Math.random() * (i + 1) | 0; [f[i], f[j]] = [f[j], f[i]]; } // the form of the day: it is not always the same one that is the danger
  bots.forEach((b, i) => { const g = b.gara ||= { naso: { x: 0, v: 0 } }; Object.assign(g, { chi: CHI[b.k % 4], forma: f[i % 4] + caso(-0.2, 0.2), duello: f[i % 4] > 0.5 ? 1 : f[i % 4] > 0 ? 0.5 : 0, mom: caso(14, 40), tur: 0, der: 0, dt: 0, dritta: 0, cur: 0, n: i, ogg: null, oggT: 0, usa: 0, tiene: 0, acro: 0, su: false, bella: false, mira: null, partita: false, era: false, botte: 0, botta: -99 }); g.naso.x = g.naso.v = 0; });
}

// ---------- how fast she wants to go ----------
const P0 = {}, P1 = {}; let G = null;
export function rivalePasso(b, dt, gap, g0) {
  G = g0; const g = b.gara, C = g.chi, L = R.L;
  if ((g.n = (g.n + 1) % 6) === 0) g.cur = dritto(pathAt(b.s + 26, P1).h - pathAt(b.s - 2, P0).h); // how much the road turns, here and just ahead
  if (!g.partita) { g.partita = true; g.tur = C.via * (0.25 + 0.05 * L); } // the start
  const curva = sstep(0.18, 0.42, Math.abs(g.cur)), ferma = b.hit > 0 || b.stun > 0;
  let v = 34.6 + 0.80 * L + lerp(C.dr, C.cu, curva) + g.forma + 2.4 * clamp(b.s / G.goal, 0, 1) + C.fine * sstep(G.goal - 900, G.goal - 450, b.s);
  g.mom -= dt; if (g.mom < 0) { v += 1.6; if (g.mom < -11) g.mom = caso(20, 46); } // her moment: for ten seconds she is a little faster, and comes up from behind
  // the thread between her and the player: the one who is the danger of the day (duello) never goes far, the others may; at the start they all run together
  { const q = (1 - 0.5 * sstep(G.goal - 700, G.goal - 150, G.s)) * (1 + 0.7 * g.duello), gruppo = 1 - sstep(500, 1100, G.s); v += gap > 0 ? -q * (3.4 * sstep(8, 95, gap) + 3 * sstep(120, 230, gap)) - 6 * gruppo * sstep(24, 75, gap) : q * (4.6 * sstep(3, 60, -gap) + 4 * sstep(60, 140, -gap)); }
  // the bends: she drifts, the sparks fill, and out she comes with a turbo
  const terra = !b.hy && !b.ry && !G.volo && b.v > 24 && !ferma;
  if (!g.der) { if (terra && Math.abs(g.cur) > 0.36) { g.der = Math.sign(g.cur); g.dt = g.dritta = 0; g.brava = Math.random() < 0.45 + 0.05 * L + 0.2 * C.cu; } }
  else { g.dt += dt; g.dritta = Math.abs(g.cur) < 0.17 || Math.sign(g.cur) !== g.der ? g.dritta + dt : 0; if (ferma) g.der = 0; else if (g.dritta > 0.15 || g.dt > 6) { const c = g.brava ? g.dt : g.dt * 0.55; if (c > 0.8) turbo(b, c > 2.8 ? 1.25 : c > 1.7 ? 0.85 : 0.5); g.der = 0; } }
  // off a ramp: a turn in the air, if she is up to it, and the push when she lands
  if (b.hy > 0.9 && !b.ry && !g.su) { g.su = true; if (Math.random() < 0.35 + 0.05 * L) { g.acro = 0.62; g.bella = true; } } else if (!b.hy && g.su) { g.su = false; if (g.bella) { g.bella = false; turbo(b, 0.5); } }
  // hit: up again, and off in a huff. Hit again and again, she is on her feet sooner each time: one can stop her, not nail her to the road
  if (ferma && !g.era) { g.botte = G.T - (g.botta ?? -99) < 15 ? g.botte + 1 : 0; g.botta = G.T; const k = [1, 0.72, 0.5][Math.min(2, g.botte)]; b.hit *= k; b.stun *= k; } else if (g.era && !ferma) { b.slow = Math.min(b.slow || 0, 0.8); turbo(b, 0.7 + 0.4 * Math.min(2, g.botte)); } g.era = ferma;
  if (ferma) { g.tur = 0; if (g.ogg && g.oggT <= 0) g.ogg = null; } // whoever is hit loses what she had on her tail, too
  else if (g.oggT > 0) { g.oggT -= dt; if (g.oggT <= 0) { g.usa = caso(0.5, 3.4 - 0.2 * L - C.og); g.tiene = 0; } } else if (g.ogg) usa(b, g, dt);
  if (g.tur > 0) { g.tur -= dt; v = Math.max(v, 38) + 9.5; }
  return v;
}
export const rivaleScatta = b => b.gara && b.gara.tur > 0 ? 3 : 0.9; // how quickly she gets to that speed
function turbo(b, t) { const g = b.gara; if (g.tur <= 0 && G) G.spinta?.(b); g.tur = Math.max(g.tur, t); }
export const rivaleTurbo = (b, t) => { if (b.gara && !(b.hit > 0) && !(b.stun > 0)) turbo(b, t); };

// ---------- what she finds in the boxes ----------
const TROVA = [[['semi', 0.40], ['uovo', 0.36], ['turbo', 0.24]], [['rosso', 0.34], ['uovo', 0.26], ['turbo', 0.24], ['semi', 0.16]], [['turbo', 0.50], ['rosso', 0.34], ['uovo', 0.16]]]; // first; second and third; last
export function rivaleCubo(b, posto) { const g = b.gara; if (!g || g.ogg) return; let q = Math.random(); for (const [id, p] of TROVA[posto === 1 ? 0 : posto < 4 ? 1 : 2]) { g.ogg = id; if ((q -= p) < 0) break; } g.oggT = caso(2.2, 3.2); g.tiene = 0; }
function usa(b, g, dt) {
  g.usa -= dt; g.tiene += dt; if (g.usa > 0 || b.hy > 0.4 || G.zitti) return; // (zitti: the moments when nobody shoots)
  const via = () => { g.ogg = null; };
  if (g.ogg === 'turbo') { if (Math.abs(g.cur) < 0.30 || g.tiene > 6) { via(); turbo(b, 1.6); } return; }
  // who is just in front of her, and who is just behind
  let A = null, da = 1e9, D = null, dd = 1e9; const vedi = (q, s) => { const x = s - b.s; if (x > 0 && x < da) { da = x; A = q; } else if (x < 0 && -x < dd) { dd = -x; D = q; } }; vedi(null, G.s); let io = A === null && da < 1e9, dopo = D === null && dd < 1e9;
  for (const c of G.bots) if (c !== b && c.on && !(c.hit > 0)) { const a = da, e = dd; vedi(c, c.s); if (da < a) io = false; if (dd < e) dopo = false; }
  if (g.ogg === 'semi') { if (dd < 34 && dd > 5 && (!dopo || G.T > R.semi && G.libero) || g.tiene > 12) { if (dopo) R.semi = G.T + lerp(13, 7, Math.min(1, R.L / 10)); via(); G.semi(b); } return; }
  const rosso = g.ogg === 'rosso', u = A ? A.u : G.u; if (!(da > 8 && da < (rosso ? 52 : 40) && (rosso || Math.abs(u - b.u) < 4))) { if (g.tiene > 16) via(); return; }
  if (io) { if (G.T < R.tregua || !G.libero) return; R.tregua = G.T + lerp(18, 9, Math.min(1, R.L / 10)); }
  via(); G.uovo(b, A, rosso);
}

// ---------- where she wants to be across the road ----------
export function rivaleCorsia(b, tu) { const g = b.gara; if (!g) return tu; const m = g.mira; if (m && (b.s > m.s || m.s - b.s > 70)) g.mira = null; if (g.mira && !g.der) return g.mira.u; return tu + 3.2 * Math.sign(g.cur) * sstep(0.15, 0.5, Math.abs(g.cur)); } // the inside of the bends, and the pads on the way
export function rivalePiastra(b, it) { const g = b.gara; if (!g) return; const d = it.s - b.s; if (d > 0 && d < 62 && !g.mira && Math.abs(it.u - b.u) < 5 && (b.k + Math.round(it.s)) % 3) g.mira = it; if (b.fs != null && b.fs < it.s && b.s >= it.s && b.s - b.fs < 8 && Math.abs(it.u - b.u) < 2.3 && !b.hy) turbo(b, 0.8); }

// ---------- what one sees: the nose in the bend, the turn in the air, the thing on the tail, the sparks and the flames (one order for all of them) ----------
const fiammaG = (() => { const p = [], c = [], ix = [], N = 7, V = (x, y, z, k, a) => (p.push(x, y, z), c.push(k, k, k, a), p.length / 3 - 1), ring = (z, r, k, o) => Array.from({ length: N }, (_, i) => V(Math.cos(i / N * 2 * PI) * r, Math.sin(i / N * 2 * PI) * r, z, k, o));
  const a = V(0, 0, 0.04, 1, 0.95), A = ring(-0.08, 0.40, 1.1, 0.95), B = ring(-0.34, 0.48, 1, 0.9), e = V(0, 0, -1, 0.8, 0), D = ring(-0.30, 0.27, 2.6, 1), f = V(0, 0, -0.80, 2.2, 0.15); for (let i = 0; i < N; i++) { const j = (i + 1) % N; ix.push(a, A[i], A[j], A[i], B[i], B[j], A[i], B[j], A[j], B[i], e, B[j]); } for (let i = 0; i < N; i++) ix.push(D[i], f, D[(i + 1) % N]); /* (a yellow heart inside the flame, drawn last) */
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 4)); g.setIndex(ix); g.attributes.position.version = 1; return g; })();
const NF = 16, F = new THREE.InstancedMesh(fiammaG, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, side: THREE.DoubleSide, toneMapped: false, fog: false }), NF); F.name = 'fiamme_rivali'; F.count = 0; F.frustumCulled = false; F.renderOrder = 6; F.instanceMatrix.setUsage(THREE.DynamicDrawUsage); F.setColorAt(0, new THREE.Color(1, 1, 1)); F.instanceColor.setUsage(THREE.DynamicDrawUsage); scene.add(F);
const O = new THREE.Object3D(), Q = new THREE.Matrix4(), col = new THREE.Color(), SCINT = [0x000000, 0x1e90ff, 0xff7a10, 0xd040ff], CODA = { uovo: 0.92, rosso: 0.92, semi: 1.0 }; let nf = 0;
const metti = (b, x, y, z, rx, ry, sx, sz, hex, k) => { if (nf >= NF) return; O.position.set(x, y, z); O.rotation.set(rx, ry, Math.random() * 6.28); O.scale.set(sx, sx, sz); O.updateMatrix(); F.setMatrixAt(nf, Q.multiplyMatrices(b.mesh.matrix, O.matrix)); F.setColorAt(nf++, col.set(hex).multiplyScalar(k)); };
export const rivaliPrima = () => { nf = 0; };
export function rivalePosa(b, dt, gap, T) { // returns how much further her nose is turned than the road
  const g = b.gara; if (!g) return 0; const ferma = b.hit > 0 || b.stun > 0; molla(g.naso, ferma ? 0 : g.der * 0.56 * sstep(0, 0.25, g.dt), 9, dt); let y = g.naso.x; if (g.acro > 0) { g.acro -= dt; y += giravolta(1 - Math.max(0, g.acro) / 0.62) * 2 * PI; } return y; }
export function rivaleVeste(b, dt, gap, T) { // after her place is settled
  const g = b.gara, M = b.mesh; if (!g) return; const C = g.coda, si = g.ogg && g.oggT <= 0 && CODA[g.ogg] && M.visible && Math.abs(gap) < 120;
  if (si) { const c = (g.coda ||= {})[g.ogg] ||= (() => { const m = pezzo(g.ogg === 'semi' ? 'seme' : g.ogg); m.visible = false; M.add(m); return m; })(); for (const k in g.coda) g.coda[k].visible = g.coda[k] === c; c.position.set(0, 1.05 + 0.05 * Math.sin(T * 9 + b.k), -2.75); c.rotation.set(0.12 * Math.sin(T * 7 + b.k), T * 1.3, 0.12 * Math.cos(T * 8)); c.scale.setScalar(CODA[g.ogg] * sstep(0, 0.25, g.tiene + 0.02) * 1.25); } else if (C) for (const k in C) C[k].visible = false;
  if (!M.visible || Math.abs(gap) > 85 || !(g.der || g.tur > 0)) return; M.updateMatrix();
  if (g.tur > 0) { const k = Math.min(1, g.tur * 4), f = 0.85 + 0.3 * Math.random(); for (const e of [-0.52, 0.52]) metti(b, e, 0.74, -2.10, 0.42, 0, 0.58 * k, 2.7 * k * f, 0xff7a14, 1.1); }
  else if (g.dt > 0.35 && !b.hy) { const l = g.dt > 2.8 ? 3 : g.dt > 1.7 ? 2 : g.dt > 0.8 ? 1 : 0; if (l) for (const e of [-1, 1]) metti(b, e * 1.02, 0.22, -1.55, -0.42 - 0.3 * Math.random(), e * 0.7 * Math.random(), 0.32 + 0.20 * Math.random(), 1.0 + 0.9 * Math.random(), SCINT[l], 1.1); } }
export const rivaliDopo = () => { F.count = nf; if (nf) { F.instanceMatrix.needsUpdate = true; F.instanceColor.needsUpdate = true; } };
export const rivaliNiente = bots => { nf = 0; F.count = 0; for (const b of bots) { const g = b.gara; if (g) { g.ogg = null; g.tur = 0; g.der = 0; if (g.coda) for (const k in g.coda) g.coda[k].visible = false; } } };
export const rivaliStato = () => ({ L: R.L, liv, tregua: R.tregua });
