// The cockatiels that travel with the kart. They fly WITH it, they are not tied to it: each has a place of its own along the road, ahead and to the sides, that wanders slowly, and goes there with
// the strength of two wings. So they are left a little behind when the kart darts away and catch up later, they do not jump when it jumps, do not swing when it swings, and cut the bends as birds do.
// Two by two, as cockatiels go: one leads, the other stays by its wing. They lean into their turns, beat harder to climb or to catch up, and every now and then stop beating and glide.


// what they travel with: a point that goes along the road with the kart, calmly. s, v: its metre and its speed; u: a hint of the kart's side; alto: how high over the road they keep, when the kart flies
import * as THREE from 'three';
import { GFX, clamp, forma, groundAt, isMobile, lerp, pathAt, project, roadY, scene, sstep, worldAt } from './core.js';
import { oggetto, pezzo } from './oggetti.js';
import { cut } from './alberi.js';
import { anticipa } from './rete.js';
// ---------- doni.js ----------
// A very few objects lying on the road (the row «doni» of forme.js: the stretches, one object in each, in a place drawn by lot at every race). Whoever passes over one takes it along: it stays tied to the tail of the kart
// with a ribbon and hops along behind it, in sight, until it is used, exactly like those of the boxes. Nothing opens on the screen. While one is carried the others stay where they are.
export const { doniVia, doniPronti, portato, doniUsa, doniTick, doniStato } = (() => {
const L = [], COSE = [['uovo', 'uovo', 0.40], ['rosso', 'rosso', 0.35], ['semi', 'seme', 0.25]], W = new THREE.Vector3(), H = new THREE.Vector3(), CORDA = 1.15; // CORDA: how long the ribbon is
let P = null, nastro = null; // P: the one tied to the kart { id, m, t, da: where it was, p: where it is, k, y0 }
const togli = o => { o?.m?.removeFromParent(); };
function fettuccia(m) { const g = new THREE.BoxGeometry(0.09, 0.03, 1).translate(0, 0, 0.5), n = g.attributes.position.count; g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 3).map((_, i) => [0.95, 0.80, 0.42][i % 3]), 3)); nastro = new THREE.Mesh(g, m); nastro.userData.keep = true; nastro.visible = false; nastro.frustumCulled = false; scene.add(nastro); }
function doniVia() { for (const d of L) togli(d); L.length = 0; togli(P); P = null; if (nastro) nastro.visible = false; } // a new race
function doniPronti() { doniVia(); for (const [a, b] of forma()?.doni || []) { let r = Math.random(); const k = COSE.find(q => (r -= q[2]) < 0) || COSE[0], m = pezzo(k[1]), B = m.geometry.boundingBox || (m.geometry.computeBoundingBox(), m.geometry.boundingBox);
  Object.assign(m.userData, { k: 1.05 / (B.max.y - B.min.y), y0: B.min.y }); m.visible = false; L.push({ id: k[0], m, s: lerp(a, b, Math.random()), u: (Math.random() - 0.5) * 11, preso: false }); scene.add(m); if (!nastro) fettuccia(m.material); } }
const portato = () => P ? oggetto(P.id) : null;
function doniUsa() { if (!P) return null; const it = oggetto(P.id); togli(P); P = null; nastro.visible = false; return it; }
// car: the kart; K: { preso(pos): it has been taken }
function doniTick(dt, T, st, corre, car, K) {
  for (const d of L) { if (d.preso) continue; const q = d.s - st.s, m = d.m; m.visible = q > -14 && q < 300; if (!m.visible) continue; const k = m.userData.k * (1 + 0.04 * Math.sin(T * 3.1 + d.u)); worldAt(d.s, d.u, W); m.position.set(W.x, groundAt(d.s, d.u) + 0.42 - m.userData.y0 * k + 0.13 * Math.sin(T * 2.3 + d.s), W.z); m.rotation.set(0.12, T * 1.5 + d.s, 0.10); m.scale.setScalar(k);
    if (corre && !P && Math.abs(q) < 1.3 + st.v * dt * 0.6 && Math.abs(d.u - st.u) < 1.9 && st.hopY + st.rampY < 1.5 && !st.fly) { d.preso = true; P = { id: d.id, m, t: 0, da: m.position.clone(), p: m.position.clone(), salto: 0 }; K.preso(m.position); } }
  if (!P || !(dt > 0)) return; P.t += dt; const e = clamp(P.t / 0.45, 0, 1), f = e * e * (3 - 2 * e), k = P.m.userData.k * lerp(1, 0.72, f), p = P.p;
  // tied to the bumper: the ribbon pulls it, so it goes where the tail goes, a moment later
  car.updateMatrixWorld(); H.set(0, 0.42, -2.55); car.localToWorld(H); const dx = p.x - H.x, dz = p.z - H.z, d = Math.hypot(dx, dz) || 1; if (d > CORDA) { p.x = H.x + dx * CORDA / d; p.z = H.z + dz * CORDA / d; }
  const v = clamp(st.v / 38, 0, 1.4), passo = P.salto += dt * (4 + 9 * v), su = Math.abs(Math.sin(passo)) * 0.30 * Math.min(1, v * 1.5), st0 = 1 - 0.16 * Math.max(0, 1 - Math.abs(Math.sin(passo)) * 4) * Math.min(1, v * 1.5); // (little hops, a bit squashed at each landing)
  p.y = car.position.y + roadY(st.s - 3.5) - roadY(st.s) - P.m.userData.y0 * k * st0 + 0.03 + su; if (e < 1) P.m.position.lerpVectors(P.da, p, f).y += 1.7 * Math.sin(Math.PI * f); else P.m.position.copy(p);
  P.m.rotation.set(0.16 * Math.sin(passo * 2), Math.atan2(H.x - p.x, H.z - p.z), 0.13 * Math.sin(passo)); P.m.scale.set(k * (2 - st0), k * st0, k * (2 - st0));
  nastro.visible = e > 0.7; if (nastro.visible) { W.copy(P.m.position).y += P.m.userData.y0 * k + 0.62 * 1.05 * 0.72; nastro.position.copy(H); nastro.scale.z = Math.max(0.05, H.distanceTo(W)); nastro.lookAt(W); } }
const doniStato = () => ({ terra: L.filter(d => !d.preso).map(d => [d.id, Math.round(d.s), +d.u.toFixed(1)]), kart: P && P.id });
return { doniVia, doniPronti, portato, doniUsa, doniTick, doniStato }; })();

// ---------- lontani.js ----------
// The plants far down the road, as pictures. A jacaranda of two thousand triangles four hundred metres away is forty points tall on a telephone: there a flat picture of it
// that turns towards whoever looks is the same to the eye and costs two triangles, and all the plants of a stretch, whatever they are, become one single thing to draw.
// The pictures are portraits of the very plants of the game (foto/lontani.webp): art/lontani.js takes them, and writes MISURE. Without them the plants stay as they are.





// [the piece there is one of for every plant, its other pieces, from how many stretches ahead, 1 = it is not the same from every side (a fan, a willow leaning over the road): it keeps its own direction, 1 = twice as wide on the sheet]
export const { LISTA, COLONNE, RIGHE, lontaniCarica, lontaniDi } = (() => {
const LISTA = [['o_ban', ['o_bans'], 2], ['o_rav', ['o_ravs'], 2, 1], ['o_fel', ['o_fels'], 2], ['o_eli', [], 2], ['o_mon0', [], 2], ['o_mon1', [], 2], ['o_hib', [], 2], ['o_ces', [], 2], ['o_ste', [], 2],
  ['o_jac0', ['o_jacw0'], 3], ['o_jac1', ['o_jacw1'], 3], ['o_fla0', ['o_jacw1'], 3], ['o_giu0', ['o_giuw0'], 3], ['o_giu1', ['o_giuw1'], 3], ['pl0', ['pt0'], 3], ['pl1', ['pt1'], 3], ['pl2', ['pt2'], 3], ['sal_c', ['sal_t', 'sal_l'], 3, 1, 1]];
const COLONNE = 8, RIGHE = 4; // of the sheet; the first portrait is at the top on the left
// of every portrait, in metres: middle, width, bottom, top
const MISURE = /*misure*/[[0,5.26,-0.3,3.526],[0,10.586,-0.3,7.6],[0,5.054,-0.4,3.325],[0,3.43,0.016,1.868],[0,4.147,-0.523,2.027],[0,4.713,-0.377,1.907],[0,3.076,-0.256,1.945],[0,8.977,-0.6,4.07],[0,1.9,-0.05,1.85],[0,9.946,-0.6,7.533],[0,10.245,-0.6,7.622],[0,10.245,-0.6,7.622],[0,13.321,-0.6,12.378],[0,12.881,-0.6,12.211],[0,9.569,-0.419,7.488],[0,10.907,-0.428,8.985],[0,13.016,-0.434,10.488],[5.13,56.377,-0.6,27.4]]/*fine*/;

let M = null, chiesta = null;
const lontaniCarica = () => chiesta ||= new Promise((ok, no) => { const im = new Image(); im.onload = () => { const c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight; c.getContext('2d', { willReadFrequently: true }).drawImage(im, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 1; M = materia(t); ok(); }; im.onerror = () => { chiesta = null; no(new Error('lontani.webp')); }; im.src = './foto/lontani.webp'; });
function materia(t) { const m = cut(t, {}, 0), foglia = m.onBeforeCompile; m.onBeforeCompile = sh => { foglia(sh); sh.vertexShader = 'attribute vec3 aC; vec2 cVer, cLar;\n' + sh.vertexShader.replace('#include <uv_vertex>', `#include <uv_vertex>
 { float n=floor(aC.x); vMapUv=(vec2(mod(n,${COLONNE}.),${RIGHE - 1}.-floor(n/${COLONNE}.+.001))+vec2((aC.y>0.?uv.x:1.-uv.x)*(aC.x>n+.2?2.:1.),uv.y))/vec2(${COLONNE}.,${RIGHE}.); }`).replace('#include <defaultnormal_vertex>', `#include <defaultnormal_vertex>
 /* towards whoever looks, on the ground, and across; the light falls on it as on something round */
 cVer=normalize(cameraPosition.xz-instanceMatrix[3].xz); cLar=aC.z>8.?vec2(cVer.y,-cVer.x):vec2(cos(aC.z),-sin(aC.z));
 transformedNormal=normalMatrix*normalize(vec3(cLar.x,0.,cLar.y)*position.x*1.5+vec3(cVer.x,0.,cVer.y)*.5+vec3(0.,.25+.75*position.y,0.));`).replace('#include <begin_vertex>', `#include <begin_vertex>
 transformed=vec3(cLar.x*position.x,position.y,cLar.y*position.x);`); }; m.customProgramCacheKey = () => 'lontani'; return m; }
const PX = [-0.5, 0, 0, 0.5, 0, 0, 0.5, 1, 0, -0.5, 1, 0], PU = [0, 0, 1, 0, 1, 1, 0, 1], PN = [0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0], PI_ = [0, 1, 2, 0, 2, 3];

// for a stretch just built: its pictures, each with the pieces it stands for. [picture, from how many stretches ahead, pieces]
function lontaniDi(g) { if (!M || GFX === 'hd' || g.userData.carte) return; const N = new Map(), carte = []; for (const o of g.children) if (o.isInstancedMesh && o.name) if (N.has(o.name)) N.get(o.name).push(o); else N.set(o.name, [o]);
  for (const da of [2, 3]) { const L = [], C = [], pezzi = new Set(); LISTA.forEach(([k, altri, d, fermo, doppio], i) => { if (d !== da || !N.has(k)) return; const [cx, w, y0, y1] = MISURE[i]; for (const n of [k, ...altri]) for (const o of N.get(n) || []) pezzi.add(o);
      for (const o of N.get(k)) for (let e = o.instanceMatrix.array, j = 0; j < o.count; j++) { const a = j * 16, sx = Math.hypot(e[a], e[a + 1], e[a + 2]), sy = Math.hypot(e[a + 4], e[a + 5], e[a + 6]), ry = Math.atan2(-e[a + 2], e[a]), W = w * sx; L.push(new THREE.Matrix4().set(W, 0, 0, e[a + 12] + Math.cos(ry) * cx * sx, 0, (y1 - y0) * sy, 0, e[a + 13] + y0 * sy, 0, 0, W, e[a + 14] - Math.sin(ry) * cx * sx, 0, 0, 0, 1)); C.push(i + (doppio ? 0.5 : 0), fermo || (j * 7 + i) % 5 % 2 ? 1 : -1, fermo ? ry : 9); } });
    if (!L.length) continue; const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.Float32BufferAttribute(PX, 3)); q.setAttribute('normal', new THREE.Float32BufferAttribute(PN, 3)); q.setAttribute('uv', new THREE.Float32BufferAttribute(PU, 2)); q.setIndex(PI_); q.setAttribute('aC', new THREE.InstancedBufferAttribute(new Float32Array(C), 3));
    const m = new THREE.InstancedMesh(q, M, L.length); L.forEach((x, j) => m.setMatrixAt(j, x)); m.name = 'lontani' + da; Object.assign(m.userData, { keep: true, mia: true, carta: true }); for (const o of pezzi) o.userData.carta = true; m.layers.disable(0); g.add(m); carte.push([m, isMobile ? GFX === 'risparmio' ? 2 : da : da + 2, [...pezzi]]); }
  if (carte.length) g.userData.carte = carte; }
for (const k of [100, 92]) anticipa(k, lontaniCarica);
return { LISTA, COLONNE, RIGHE, lontaniCarica, lontaniDi }; })();

const R = { s: 0, v: 0, u: 0, alto: 0, kart: 0, ok: false }, W = new THREE.Vector3(), N = new THREE.Vector3(), Q = {};
const COPPIE = [[15, 7.5, 5.2, 0.13, 0.4], [7, -7.0, 4.4, 0.10, 2.1], [23, 5.5, 6.8, 0.09, 4.0], [11, -6.0, 6.0, 0.15, 5.3], [4, 8.0, 5.0, 0.11, 1.2], [19, -8.0, 5.6, 0.12, 3.1], [9, 6.5, 6.5, 0.14, 0.9]]; // where each pair flies: metres ahead, to the side, over the road; how slowly it changes side, and when
export function stormoVia() { R.ok = false; } // a new race: each one starts again from its place
const posto = (i, T, r, o) => { // where the i-th wants to be, along the road. r: 0 the kart stands still (they circle over it), 1 it races
  const [D, L, H, w, f] = COPPIE[(i >> 1) % COPPIE.length], a = T * w + f, lato = Math.sin(a + 1.3 * Math.sin(a * 0.7)), g = T * 0.42 + f * 3 + (i & 1) * 0.5;
  o.ds = lerp(4 + 9 * Math.cos(g), D + 4.5 * Math.sin(T * 0.31 + f * 2) + 2 * Math.sin(T * 0.73 + f), r);
  o.du = lerp(10 * Math.sin(g), Math.abs(L) * 1.25 * lato * Math.sign(L) + 1.1 * Math.sin(T * 0.9 + f * 5) + R.u, r);
  o.h = H + 0.9 * Math.sin(T * 0.57 + f * 4) + 1.6 * (1 - Math.abs(lato)) * r; // (higher when it crosses the road: the way ahead stays free)
  if (i & 1) { const b = T * 0.23 + f; o.ds -= 1.7 + 0.5 * Math.sin(b); o.du += 1.9 * Math.cos(b * 0.8); o.h += 0.5 * Math.sin(b * 1.7); } return o; };
// L: the birds. o: { s, u, alto: how high the kart is over the road, vola: the kart is on the wing (0..1: they open in a V), scena: 0..1 somebody is on stage ahead (they keep beside and behind), casa: the nest (Vector3) or null, quanto: 0..1 how much they have gone to the nest }
const D = { ds: 0, du: 0, h: 0 };
export function stormoVola(dt, T, L, o) { if (!(dt > 0)) return;
  if (!R.ok || Math.abs(o.s - R.s) > 45) { Object.assign(R, { s: o.s, v: 0, u: 0, alto: o.alto, kart: o.s, ok: true }); for (const b of L) b.userData.volo = null; }
  const vk = clamp((o.s - R.kart) / dt, 0, 90); R.kart = o.s; { const k = 1.5, a = k * k * (o.s - R.s) + 2 * k * (vk - R.v); R.v += a * dt; R.s += R.v * dt; } R.u += (0.35 * o.u - R.u) * (1 - Math.exp(-dt / 1.6)); R.alto += (0.8 * o.alto - R.alto) * (1 - Math.exp(-dt / 1.3));
  const r = sstep(6, 20, R.v); let i = 0;
  for (const b of L) { if (b.userData.caccia) { b.userData.volo = null; continue; } if (!b.visible) continue; const n = i++, p = b.userData.p; posto(n, T, r, D);
    if (o.vola > 0.01) { const e = n & 1 ? 1 : -1, g = (n + 1) >> 1; D.ds = lerp(D.ds, 13 - g * 2.1 + 0.5 * Math.sin(T * 0.7 + n * 2) + o.s - R.s, o.vola); D.du = lerp(D.du, o.u + e * (g ? 1.8 + g * 2.3 : 0) + 0.35 * Math.sin(T * 0.9 + n), o.vola); D.h = lerp(D.h, o.alto - R.alto + 4.2 + g * 0.35 + 0.4 * Math.sin(T * 1.6 + n), o.vola); }
    if (o.scena > 0.01) { const e = n & 1 ? 1 : -1, g = n >> 1; D.ds = lerp(D.ds, -3.6 - g * 1.3 + 0.8 * Math.sin(T * 0.6 + n), o.scena); D.du = lerp(D.du, o.u + e * (5.4 + g * 0.9) + 0.5 * Math.sin(T * 0.8 + n * 2), o.scena); D.h = lerp(D.h, 3.0 + 0.5 * Math.sin(T * 1.1 + n), o.scena); }
    let V = b.userData.volo; if (!V) { V = b.userData.volo = { ds: D.ds, du: D.du, h: D.h, a: 0, b: 0, c: 0, x: 0, y: 0, z: 0, dir: 0, giro: 0, forza: 0.7, fa: p.ph, plana: 1 + 3 * Math.random() + n * 0.7, primo: true };
      if (b.userData.arriva) { b.userData.arriva = false; const q = project(b.position.x, b.position.z, o.s); V.ds = clamp(q.s - R.s, -40, 60); V.du = clamp(q.u, -40, 40); V.h = b.position.y - roadY(q.s) - R.alto; } } // (one that comes from somewhere else flies in from there)
    // it goes there by itself: never faster than its wings
    const k = 1.55 + 0.9 * Math.max(o.vola, o.scena), F = (e, v, m) => clamp(k * k * e - 1.8 * k * v, -m, m); V.a += F(D.ds - V.ds, V.a, 13) * dt; V.b += F(D.du - V.du, V.b, 9) * dt; const su = F(D.h - V.h, V.c, 8); V.c += su * dt; V.ds += V.a * dt; V.du += V.b * dt; V.h += V.c * dt;
    const s = R.s + V.ds; worldAt(s, V.du, W); W.y = roadY(s) + R.alto + V.h; if (o.sopra) W.y = Math.max(W.y, o.sopra + 2.6 + 0.5 * V.h); /* (the kart is under water: they wait above the sea) */ if (o.casa && o.quanto > 0) { const a = T * 0.5 * (0.7 + 0.4 * (p.fl % 1)) + p.ph; W.lerp(N.set(o.casa.x + Math.cos(a) * (9 + p.R * 0.5), o.casa.y + 6 + p.hy * 0.6 + Math.sin(T * 1.6 + p.ph), o.casa.z + Math.sin(a) * (9 + p.R * 0.5)), o.quanto); }
    // the way it goes: the nose there, and it leans into the turn
    if (V.primo) { V.primo = false; pathAt(s, Q); V.dir = Q.h; V.x = W.x; V.y = W.y; V.z = W.z; } const vx = (W.x - V.x) / dt, vy = (W.y - V.y) / dt, vz = (W.z - V.z) / dt, vo = Math.hypot(vx, vz); V.x = W.x; V.y = W.y; V.z = W.z; b.position.copy(W);
    if (vo > 1) { let g = Math.atan2(vx, vz) - V.dir; g = Math.atan2(Math.sin(g), Math.cos(g)); const d = g * (1 - Math.exp(-dt * 7)); V.dir += d; V.giro += (Math.atan(clamp(d / dt * vo / 9.8, -2.2, 2.2)) - V.giro) * (1 - Math.exp(-dt * 4)); }
    b.rotation.set(-clamp(Math.atan2(vy, Math.max(6, vo)), -0.5, 0.5) * 0.8, V.dir, -0.75 * V.giro, 'YXZ');
    // the wings: harder to climb, to catch up, to turn; then a rest, on the glide
    V.plana -= dt; if (V.plana < -0.9) V.plana = 2.2 + 3.5 * Math.random(); const serve = clamp(0.5 + 0.16 * su + 0.05 * F(D.ds - V.ds, V.a, 13) + 0.05 * vy + 0.3 * Math.abs(V.giro), 0.25, 1), ora = V.plana < 0 && serve < 0.75 ? 0 : serve; V.forza += (ora - V.forza) * (1 - Math.exp(-dt * 9)); V.fa += dt * (p.fl * 0.75 + 9 * V.forza);
    const z = Math.sin(V.fa) * 0.98 * sstep(0, 0.5, V.forza) + lerp(0.26, 0.16, V.forza); for (const w of b.userData.wings) w.piv.rotation.z = w.sx * z; } }
export const stormo_ = () => R; // (for the tests)
