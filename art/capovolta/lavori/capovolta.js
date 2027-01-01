// The course «Capovolta»: an elegant town of stone that folds. At the start the avenue ahead rises like the page of a book and closes over the kart; one drives up the wall and along the
// ceiling, goes through a great mirror into the same town, the other way round and by evening. Seen from above the two halves of the course are each other's reflection, and the mirror stands
// exactly between them: what one sees in it is the true road beyond. The game drives on a level road; only the picture is bent (piega.js).
import * as THREE from 'three';
import { pathAt, roadY, clamp, sstep, lerp, rng, isMobile, GFX } from './core.js';
import { sun } from './world.js';
import { stradaRoad } from './strade.js';
import { PG, piegaAncora, piegaVia, piegaTick, piegaPunto } from './piega.js';
import { provaForme } from './capo_prova.js';
import { molla } from './moto.js'; const vista = { x: 0, v: 0 };

const PI = Math.PI, V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), META = 2176, FINE = 4352, t_ = {}, M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(0, 0, 0, 'YXZ'), P = V(), S = V();
let F = null; export const capoPronta = () => !!F; export const capoLoad = async () => { F ||= provaForme(); };
// a place of the town from the metre of the road and how far to its left; also behind the start, where the road goes straight on
const via = s => { if (s < 0) { t_.x = 0; t_.z = s; t_.h = 0; return t_; } return pathAt(s, t_); };
const posto = (s, u, o) => { const p = via(s); return o.set(p.x + Math.cos(p.h) * u, 0, p.z - Math.sin(p.h) * u); };
const curva = s => s < 4 ? 0 : (pathAt(s + 4, t_).h - pathAt(s - 4, t_).h) / 8; // (pathAt writes in t_: the first heading is read before the second)

// ---------- the plan of the town ----------
// rows of houses along the avenue: where their front is, which way it looks (1: towards the avenue, -1: away from it)
const FRONTE = 21, CORTE = 40, VICOLO = 14, FILE = [[FRONTE, 1], [FRONTE + CORTE, -1], [FRONTE + CORTE + VICOLO, 1], [FRONTE + 2 * CORTE + VICOLO, -1]];
const TRAVERSE = []; { let s = -468; while (s < META - 60) { TRAVERSE.push(s); s += 104 + 18 + (TRAVERSE.length % 3) * 9; } } // the cross streets of the first half; the second half is its reflection
let PIANTA = null; function pianta() { if (PIANTA) return PIANTA; const r = rng(4107), L = [], T = []; const tipi = F.case, K = s => { const a = via(s - 4).h, b = via(s + 4).h; return (b - a) / 8; };
  for (let i = 0; i < TRAVERSE.length; i++) { const a = TRAVERSE[i] + 8, b = (i + 1 < TRAVERSE.length ? TRAVERSE[i + 1] : META - 34) - 8; for (const l of [1, -1]) for (const [u0, v] of FILE) { const u = l * u0, um = l * (u0 + v * 7); // the middle of the house
      // along this row a metre of the avenue is worth this much
      const q = s => 1 - um * K(s); let ok = true; for (let s = a; s <= b; s += 8) if (q(s) < 0.45) ok = false; if (!ok) continue;
      let s = a; for (;;) { const t = tipi[(r() * tipi.length) | 0], w = t.largo, ds = w / q(s + w / 2); if (s + ds > b + 2) break; const c = s + ds / 2; L.push({ t: t.nome, s: c, u, v: l * v, h: 0.94 + r() * 0.12, c: (r() * 7) | 0 }); s += ds + 0.02; } } }
  PIANTA = L; return L; }

// ---------- the ground ----------
// every strip follows the avenue: its columns (metres to the left, height) and its colours
const PASSI_ = 4, rampa = (a, b) => { const L = []; for (let s = a; s < b - 0.01; s += PASSI_) L.push(s); L.push(b); return L; };
function nastro(a, b, U, mat, extra) { const R = rampa(a, b), p = [], n = [], uv = [], c = [], ix = [], sk = [], rh = [], N = U.length, w = V(), y0 = roadY(60); R.forEach((s, i) => { U.forEach(([u, y, col, nx = 0]) => { posto(s, u, w); p.push(w.x, y0 + y, w.z); const h = t_.h; n.push(nx * Math.cos(h), nx ? 0 : 1, -nx * Math.sin(h)); if (extra) { uv.push(0.5 - u / 29.8, s / 16); sk.push(0); rh.push(h); } else { uv.push(u / 2, s / 2); c.push(col.r, col.g, col.b); } }); if (i) for (let j = 0; j < N - 1; j++) { const k = (i - 1) * N + j; ix.push(k, k + 1, k + N, k + 1, k + N + 1, k + N); } });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); if (extra) { g.setAttribute('sandK', new THREE.Float32BufferAttribute(sk, 1)); g.setAttribute('rh', new THREE.Float32BufferAttribute(rh, 1)); } else g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.setIndex(ix); const m = new THREE.Mesh(g, mat); m.receiveShadow = true; m.userData.keep = true; return m; }
const C = h => new THREE.Color(h), LASTRE = C(0xdccfba), CORDOLO = C(0xc9c0b2), PAVE = C(0xbdb8b4), PRATO = C(0x7c9c46);
const pietraM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9 });
// how far the avenue is from a place of the plain
let ASSE = null; const asse = () => { if (ASSE) return ASSE; ASSE = []; const w = V(); for (let s = -470; s <= META; s += 14) { posto(s, 0, w); ASSE.push([w.x, w.z]); } const xm = posto(META, 0, w).x; const n = ASSE.length; for (let i = 0; i < n; i++) ASSE.push([2 * xm - ASSE[i][0], ASSE[i][1]]); return ASSE; };
const lontano = (x, z) => { let m = 1e9; for (const [a, b] of asse()) { const d = (x - a) * (x - a) + (z - b) * (z - b); if (d < m) m = d; } return Math.sqrt(m); };
const LARGO = FILE[3][0] + 2; // as far as the rows go

// ---------- the things of the town, one drawing for each shape ----------
class Folla { constructor(q, L, colori) { this.L = L; this.m = new THREE.InstancedMesh(q.geo, q.mat, L.length); this.m.userData.keep = this.m.userData.mia = true; this.m.frustumCulled = false; this.m.castShadow = this.m.receiveShadow = true; q.geo.attributes.position.version = 1; L.forEach((o, i) => { this.m.setMatrixAt(i, o.m); if (colori) this.m.setColorAt(i, colori[o.c % colori.length]); }); } }
let G = null;
export function capoPosa(scene) { if (!F) return false; G = { g: new THREE.Group(), T: 0 }; const y0 = roadY(60), w = V(), Y = y0 + 0.16; sun.shadow.getFrustum().piatto = true; G.g.userData.capo = 1;
  const strada = stradaRoad('capovolta'); for (let a = -468; a < FINE + 460; a += 480) { const b = Math.min(a + 480, FINE + 468); G.g.add(nastro(a, b, [14.9, 10, 5, 0, -5, -10, -14.9].map(u => [u, 0.02]), strada, true)); for (const l of [1, -1]) { const U = [[15, 0, CORDOLO, -l], [15, 0.17, CORDOLO, -l], [15, 0.17, CORDOLO], [15.4, 0.17, CORDOLO], [15.4, 0.165, LASTRE], [18, 0.165, LASTRE], [21.6, 0.165, LASTRE]].map(([u, ...q]) => [l * u, ...q]); G.g.add(nastro(a, b, l > 0 ? U.reverse() : U, pietraM)); } }
  // the houses along the avenue, and their reflections in the second half
  const L = pianta(), di = {}, metti = (n, s, u, v, h, c, k = 1) => { posto(s, u, w); (di[n] ||= []).push({ m: M.clone().compose(P.set(w.x, Y, w.z), Q.setFromEuler(E.set(0, t_.h - v * PI / 2, 0)), S.set(k, k * h, k)), s, c }); };
  for (const q of L) { const n = Math.abs(q.u) < 24 ? q.t : q.t.replace('casa', 'retro'); metti(n, q.s, q.u, q.v, q.h, q.c); metti(n, FINE - q.s, q.u, q.v, q.h, q.c); }
  for (const q of [...F.case, ...F.semplici]) if (di[q.nome]) G.g.add(new Folla(q, di[q.nome], F.colori).m);
  // lamps and trees on the pavements
  { const A = [], B = []; for (let s = -460; s < FINE + 460; s += 7) for (const l of [1, -1]) { const k = Math.round((s + 460) / 7); if (k % 4 === 0) { posto(s, l * 16.3, w); A.push({ m: M.clone().compose(P.set(w.x, Y, w.z), Q.setFromEuler(E.set(0, t_.h, 0)), S.set(1, 1, 1)) }); } if (k % 2) { posto(s, l * 18.4, w); const a = 0.85 + (k * 37 % 10) * 0.03; B.push({ m: M.clone().compose(P.set(w.x, Y, w.z), Q.setFromEuler(E.set(0, k, 0)), S.set(a, a, a)) }); } } G.g.add(new Folla(F.lampione, A).m, new Folla(F.albero, B).m); }
  // the rest of the town: blocks on a grid, as far as one can see; and gardens where nothing else stands
  { const I = [], xm = posto(META, 0, w).x, r = rng(77), D = 430; for (let i = 0; i < 16; i++) for (let j = -7; j < 22; j++) { const x = xm + 46 + i * 92 - (i < 0 ? 0 : 0), z = j * 60; const X = xm + (i * 92 + 46), dist = Math.min(lontano(X, z), 1e9); if (dist < LARGO + 44 || dist > D) continue; const c = (r() * 7) | 0, h = 0.9 + r() * 0.2; for (const q of [X, 2 * xm - X]) I.push({ m: M.clone().compose(P.set(q, Y, z), Q.identity(), S.set(1, h, 1)), c }); }
    if (I.length) G.g.add(new Folla(F.isolato, I, F.colori).m); G.isolati = I.length;
    const c = 15, x0 = xm - 1260, x1 = xm + 1260, z0 = -520, z1 = 1260, nx = Math.round((x1 - x0) / c), nz = Math.round((z1 - z0) / c), p = [], n = [], col = [], ix = [], id = new Int32Array((nx + 1) * (nz + 1)).fill(-1), K = C(0); for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++) { const x = x0 + i * c, z = z0 + j * c, d = lontano(x, z); if (d > D + 40) continue; id[j * (nx + 1) + i] = p.length / 3; p.push(x, y0 + 0.10 - 0.16 * sstep(30, 16, d), z); n.push(0, 1, 0); K.copy(PAVE).lerp(PRATO, sstep(LARGO + 6, LARGO + 16, d) * sstep(LARGO + 60, LARGO + 40, d)); col.push(K.r, K.g, K.b); }
    for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const a = id[j * (nx + 1) + i], b = id[j * (nx + 1) + i + 1], e = id[(j + 1) * (nx + 1) + i], f = id[(j + 1) * (nx + 1) + i + 1]; if (a < 0 || b < 0 || e < 0 || f < 0) continue; ix.push(a, e, b, b, e, f); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setIndex(ix); const m = new THREE.Mesh(g, pietraM); m.frustumCulled = false; m.receiveShadow = true; m.userData.keep = true; G.g.add(m); }
  for (const o of G.g.children) o.geometry.attributes.position.version = Math.max(1, o.geometry.attributes.position.version); scene.add(G.g); return true; }
export function capoVia(scene) { if (!G) return; piegaVia(); scene.remove(G.g); G.g.traverse(o => { if (o.isInstancedMesh) o.dispose(); else if (o.isMesh) o.geometry.dispose(); }); G = null; }

// ---------- what bends, and when ----------
export const PIEGHE = { su: { a: 120, R: 130, via: -0.4, T: 4.8 } }; let guarda = 0; export const capoVista = () => guarda; /* how much the eye looks up */ const w_ = V();
export function capoTick(dt, T, st, bots, fase, car, cam, H, o) { if (!G) return; if (F.seraU) F.seraU.value = sstep(META - 1, META + 1, st.s);
  const Z = PIEGHE.su, L = PI * Z.R, corre = fase === 'race' || fase === 'finish'; let k = 0;
  if (corre && st.s < 1200) { k = sstep(Z.via, Z.via + Z.T, o.raceT + (window.__capoT || 0)); if (st.s > 840) k *= 1 - sstep(850, 1030, st.s); }
  guarda = molla(vista, corre && st.s < 1030 ? sstep(0, 0.5, k) : 0, 2.2, dt);
  if (k > 0) { posto(Z.a, 0, w_); piegaAncora(w_.x, w_.z, t_.h, roadY(60)); PG.on = true; PG.L = L; PG.e = k / Z.R; } else PG.on = false;
  posto(st.s, st.u, w_); w_.y = roadY(60); piegaTick(w_, t_.h); }
