// «Adesso la spingi tu»: the climb of the avalanche has an answer. At the foot of the next one three snowballs wait, as high as a kart: whoever touches one with the nose takes it along up the hill, and the ball grows
// with the snow it rolls over, until it is taller than a house door. It stays in front of whoever keeps steering with it, and is lost by whoever swerves. On the level summit there is a goal as wide as the road, a big penguin in it,
// his friends on the snow on both sides. A small ball he can hold; a big one takes him along: he runs on top of it, up the ski jump, and lands with it in the valley. Rivals may push one too, and a big ball sweeps away whoever is in front.
import * as THREE from 'three';
import { GFX, SCENE, SCI, clamp, forma, groundAt, heightAt, isMobile, lerp, libera, pathAt, project, roadY, scene, sstep, worldAt } from './core.js';
import { comp, gente, sciY, viva } from './ghiaccio.js';
import { neveForma, nevePallaM, nevePorta, pingui } from './neve_forme.js';
import { aggiungi } from './salti_pista.js';
import { oggetto, pezzo } from './oggetti.js';
import { cut } from './alberi.js';
import { anticipa } from './rete.js';
import { pappagalloMat, pappagalloVola } from './pappagalli.js';
import { FIORI } from './orto.js';
// ---------- stormo.js ----------
// The cockatiels that travel with the kart. They fly WITH it, they are not tied to it: each has a place of its own along the road, ahead and to the sides, that wanders slowly, and goes there with
// the strength of two wings. So they are left a little behind when the kart darts away and catch up later, they do not jump when it jumps, do not swing when it swings, and cut the bends as birds do.
// Two by two, as cockatiels go: one leads, the other stays by its wing. They lean into their turns, beat harder to climb or to catch up, and every now and then stop beating and glide.


// what they travel with: a point that goes along the road with the kart, calmly. s, v: its metre and its speed; u: a hint of the kart's side; alto: how high over the road they keep, when the kart flies





// ---------- doni.js ----------
// A very few objects lying on the road (the row «doni» of forme.js: the stretches, one object in each, in a place drawn by lot at every race). Whoever passes over one takes it along: it stays tied to the tail of the kart
// with a ribbon and hops along behind it, in sight, until it is used, exactly like those of the boxes. Nothing opens on the screen. While one is carried the others stay where they are.
export const { doniVia, doniPronti, portato, doniUsa, doniTick, doniStato, LISTA, COLONNE, RIGHE, lontaniCarica, lontaniDi, stormoVia, stormoVola, stormo_ } = (() => {
const { doniVia, doniPronti, portato, doniUsa, doniTick, doniStato } = (() => {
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
const { LISTA, COLONNE, RIGHE, lontaniCarica, lontaniDi } = (() => {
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
function stormoVia() { R.ok = false; } // a new race: each one starts again from its place
const posto = (i, T, r, o) => { // where the i-th wants to be, along the road. r: 0 the kart stands still (they circle over it), 1 it races
  const [D, L, H, w, f] = COPPIE[(i >> 1) % COPPIE.length], a = T * w + f, lato = Math.sin(a + 1.3 * Math.sin(a * 0.7)), g = T * 0.42 + f * 3 + (i & 1) * 0.5;
  o.ds = lerp(4 + 9 * Math.cos(g), D + 4.5 * Math.sin(T * 0.31 + f * 2) + 2 * Math.sin(T * 0.73 + f), r);
  o.du = lerp(10 * Math.sin(g), Math.abs(L) * 1.25 * lato * Math.sign(L) + 1.1 * Math.sin(T * 0.9 + f * 5) + R.u, r);
  o.h = H + 0.9 * Math.sin(T * 0.57 + f * 4) + 1.6 * (1 - Math.abs(lato)) * r; // (higher when it crosses the road: the way ahead stays free)
  if (i & 1) { const b = T * 0.23 + f; o.ds -= 1.7 + 0.5 * Math.sin(b); o.du += 1.9 * Math.cos(b * 0.8); o.h += 0.5 * Math.sin(b * 1.7); } return o; };
// L: the birds. o: { s, u, alto: how high the kart is over the road, vola: the kart is on the wing (0..1: they open in a V), scena: 0..1 somebody is on stage ahead (they keep beside and behind), casa: the nest (Vector3) or null, quanto: 0..1 how much they have gone to the nest }
const D = { ds: 0, du: 0, h: 0 };
function stormoVola(dt, T, L, o) { if (!(dt > 0)) return;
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
const stormo_ = () => R; // (for the tests)
return { doniVia, doniPronti, portato, doniUsa, doniTick, doniStato, LISTA, COLONNE, RIGHE, lontaniCarica, lontaniDi, stormoVia, stormoVola, stormo_ }; })();

// ---------- ghirlande.js ----------
// The garlands of the macaws (coast course, on the beach between the glass house of the butterflies and the lagoon). Pairs of big macaws wait in the air over the sand, each pair with a long garland of
// bougainvillea hanging between the two beaks: it touches the height of a bonnet only in the middle. Whoever drives under the lowest point takes it along: the flowers wrap the kart and stay on it until the
// nest, and every garland takes one blow in the place of the kart (the petals fly away, the kart does not stop). For the rivals the macaws pull the garland up. Where the garlands hang changes every race.
export const { GHI, ghirlandeVia, ghirlandeStato, ghirlandePara, ghirlandeTick } = (() => {
const PI = Math.PI, LOW = GFX === 'risparmio', V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), caso = (a, b) => a + Math.random() * (b - a);
const GHI = { file: [1458, 1493, 1528] };
const N = LOW ? 26 : isMobile ? 38 : 46, NG = GHI.file.length, CURVA = 4.8, MEZZA = 6.55, BASSO = 1.0, ALTO = 3.32, LARGO = 5.36, GRANDE = 2.05; // flowers in a garland; its curve (a true hanging chain), half its length, how low it hangs, how high and how far from the middle the beaks are; size of the birds
const COPPIE = [['scarlatta', 'azzurra'], ['giacinto', 'scarlatta'], ['azzurra', 'giacinto']], TAGLIA = { scarlatta: 1.15, azzurra: 1.12, giacinto: 1.25 };

// ---------- a bunch of flowers: cards that cross each other, lit as if they were a ball ----------
let mazzo = null; function mazzetto() { if (mazzo) return mazzo; const p = [], n = [], u = [], o = [], ix = [], q = new THREE.Quaternion(), e = new THREE.Euler(), a = V(), K = LOW ? 3 : 4;
  for (let c = 0; c < K; c++) { q.setFromEuler(e.set(c / K * PI + 0.3, c * 2.1, c * 1.3)); const b = p.length / 3, r = 0.50; for (const [x, y, s, t] of [[-1, -1, 0.14, 0.24], [1, -1, 0.86, 0.24], [1, 1, 0.86, 0.96], [-1, 1, 0.14, 0.96]]) { a.set(x * r, y * r, 0).applyQuaternion(q); p.push(a.x, a.y, a.z); a.normalize(); n.push(a.x, a.y, a.z); u.push(s, t); o.push(0); } ix.push(b, b + 1, b + 2, b, b + 2, b + 3); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(u, 2)); g.setAttribute('omb', new THREE.Float32BufferAttribute(o, 1)); g.setIndex(ix); g.attributes.position.version = 1; return mazzo = g; }

// ---------- where the flowers lie on the kart: three rings along its outline, seen from above, each one farther in ----------
let corpo = null, anelli = null; function corone(g) { if (g && g === corpo) return anelli; corpo = g; anelli = []; const P = g?.attributes.position, L = []; if (P) for (let i = 0; i < P.count; i++) { const y = P.getY(i); if (y > 0.45 && y < 1.72) L.push([P.getX(i), y, P.getZ(i)]); } if (L.length < 30) for (let i = 0; i < 200; i++) { const f = i / 200 * 2 * PI; L.push([Math.sin(f) * 1.05, 0.95, Math.cos(f) * 2.3]); }
  let cx = 0, cz = 0, x0 = 9, x1 = -9, z0 = 9, z1 = -9; for (const [x, , z] of L) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); z0 = Math.min(z0, z); z1 = Math.max(z1, z); } const mezzo = Math.min(x1, -x0) + 0.05; if (mezzo > 0.5) for (let i = L.length - 1; i >= 0; i--) if (Math.abs(L[i][0]) > mezzo) L.splice(i, 1); /* (the sidecar stays out of it: who sits there has no flowers on the head) */ cz = (z0 + z1) / 2; const M = 48, R = new Float32Array(M);
  for (const [x, , z] of L) { const f = Math.atan2(x - cx, z - cz), d = Math.hypot(x - cx, z - cz), k = Math.round((f / (2 * PI) + 1) * M) % M; R[k] = Math.max(R[k], d); } for (let i = 0; i < M; i++) if (!R[i]) R[i] = Math.max(R[(i + 1) % M], R[(i + M - 1) % M], 0.9);
  const raggio = f => { const k = ((f / (2 * PI) + 2) % 1) * M, i = Math.floor(k), t = k - i; return lerp(R[i % M], R[(i + 1) % M], t); }, cima = (x, z, r) => { let y = -1; for (const q of L) if ((q[0] - x) ** 2 + (q[2] - z) ** 2 < r * r && q[1] > y) y = q[1]; return y; };
  for (let j = 0; j < NG; j++) { const C = []; for (let i = 0; i < N; i++) { const f = PI * (2 * (i + 0.5) / N - 1), d = raggio(f); const lungo = Math.cos(f) ** 2; /* (at the two ends there is more room than beside the seats) */ let t = Math.max(0.35, d - 0.06 - j * lerp(0.19, 0.42, lungo)), y = -1; for (let q = 0; q < 6; q++) { y = cima(cx + Math.sin(f) * t, cz + Math.cos(f) * t, 0.20); if (y < 0) t -= 0.12; else if (y > 1.32 && t < d - 0.08) t += 0.09; else break; } /* (never on the heads: who drives must be seen) */ y = Math.min(y, 1.40); C.push(V(cx + Math.sin(f) * t, (y < 0 ? 0.9 : y) + 0.05, cz + Math.cos(f) * t)); } for (let q = 0; q < 2; q++) { const Y = C.map(c => c.y); C.forEach((c, i) => { c.y = Math.max(Y[i] - 0.05, (Y[(i + N - 1) % N] + Y[i] * 2 + Y[(i + 1) % N]) / 4); }); } anelli.push(C); } return anelli; }

// ---------- the scene ----------
let G = null, X = null; const tp = {}, w = V(), a = V(), b = V(), up = V(0, 1, 0), m4 = new THREE.Matrix4(), q1 = new THREE.Quaternion(), q2 = new THREE.Quaternion(), e1 = new THREE.Euler(), k3 = V();
function crea() { G = new THREE.Group(); G.name = 'ghirlande'; X = { g: [], presi: [], via: 0, strilla: 0 }; let u = caso(-3.4, 3.4);
  for (let j = 0; j < NG; j++) { const s = GHI.file[j]; pathAt(s, tp); const h = tp.h, P = worldAt(s, u); P.y = roadY(s); const o = new THREE.InstancedMesh(mazzetto(), FIORI[j], N); o.instanceMatrix.setUsage(THREE.DynamicDrawUsage); o.frustumCulled = false; o.castShadow = !LOW; o.receiveShadow = false; o.userData.keep = true; o.userData.vivo = 1; G.add(o);
    const F = Array.from({ length: N }, (_, i) => { const t = lerp(-MEZZA, MEZZA, i / (N - 1)); return { x: CURVA * Math.asinh(t / CURVA), y: Math.hypot(CURVA, t) - CURVA, q: new THREE.Quaternion().setFromEuler(e1.set(caso(0, 6), caso(0, 6), caso(0, 6))), k: lerp(1.22, 0.78, Math.abs(t) / MEZZA) * caso(0.9, 1.12), p: V(), v: V(), g: caso(0, 6.28) }; });
    X.g.push({ s, u, h, P, L: V(Math.cos(h), 0, -Math.sin(h)), D: V(Math.sin(h), 0, Math.cos(h)), o, F, su: 0, st: 0, t: 0, f: caso(0, 6), uccelli: [1, -1].map((e, i) => ({ e, chi: COPPIE[j][i], p: V(), v: V(), giro: 0, via: 0, f: caso(0, 1) })) }); u = clamp(u + (Math.random() < 0.5 ? -1 : 1) * caso(1.8, 2.7), -4.6, 4.6); }
  X.stormo = {}; for (const id of Object.keys(TAGLIA)) { const n = X.g.reduce((q, g) => q + g.uccelli.filter(c => c.chi === id).length, 0), g = pappagalloVola(id).clone(), o = new THREE.InstancedMesh(g, pappagalloMat(id, true), n), ph = new Float32Array(n * 2); o.instanceMatrix.setUsage(THREE.DynamicDrawUsage); let i = 0; for (const r of X.g) for (const c of r.uccelli) if (c.chi === id) { c.i = i; ph[i * 2] = c.f; i++; } g.setAttribute('aPh', new THREE.InstancedBufferAttribute(ph, 2)); g.attributes.position.version = 1; o.frustumCulled = false; o.castShadow = !LOW; o.userData.keep = true; o.userData.vivo = 1; o.userData.mia = 1; G.add(o); X.stormo[id] = o; }
  scene.add(G); }
function ghirlandeVia() { if (!G) return; for (const id in X.stormo) X.stormo[id].geometry.dispose(); for (const r of X.g) r.o.dispose(); scene.remove(G); G = X = null; }
const ghirlandeStato = () => X && { prese: X.presi.length, g: X.g.map(r => ({ s: r.s, u: +r.u.toFixed(2), st: r.st, su: +r.su.toFixed(2) })) };

// one blow less: the last garland bursts and the kart goes on. false = there are no flowers on the kart
function ghirlandePara(car, v = 30) { if (!X || !X.presi.length) return false; const r = X.presi.pop(); car.updateWorldMatrix(true, false); a.set(0, 0, 1).transformDirection(car.matrixWorld); for (const f of r.F) { f.p.applyMatrix4(car.matrixWorld); f.v.set(caso(-1, 1), caso(0.3, 1.3), caso(-1, 1)).multiplyScalar(caso(3, 8)).addScaledVector(a, v * caso(0.35, 0.8)); } r.st = 3; r.t = 0; return true; }

const punto = (r, f, T, out) => { const q = f.y / ALTO, c = 1 - q, al = 0.22 * lerp(Math.sin(T * 2.1 + r.f), Math.sin(T * 1.9 + r.f + 2), (f.x / LARGO + 1) / 2); return out.copy(r.P).addScaledVector(r.L, f.x + 0.22 * c * Math.sin(T * 0.8 + r.f * 1.7)).addScaledVector(r.D, 0.30 * c * Math.sin(T * 1.15 + r.f)).addScaledVector(up, BASSO + f.y + r.su + al); };
function ghirlandeTick(dt, T, st, bots, car, attivo, corre, F) {
  if (!attivo || (st.s < GHI.file[0] - 360 || st.s > GHI.file[NG - 1] + 90) && !X?.presi.length && !X?.g.some(r => r.st === 3)) { if (G) ghirlandeVia(); return; } if (!G) { if (st.s > GHI.file[0] - 40) return; crea(); SCENE.scopri(GHI.file[0], G); }
  if (corre && !X.invito && st.s > GHI.file[0] - 105 && st.s < GHI.file[0] - 60) { X.invito = 1; F.invito(); }
  car.updateWorldMatrix(true, false); q2.setFromRotationMatrix(m4.extractRotation(car.matrixWorld)); const alto = st.hopY || 0;
  for (const r of X.g) { const d = r.s - st.s; r.t += dt;
    if (r.st === 0) { let su = d < -1.5 ? 1 : 0; if (d > 24 || d < -1.5) for (const c of bots) if (r.s - c.s > -4 && r.s - c.s < 17) su = 1; r.su += (su * 4.2 - r.su) * (1 - Math.exp(-dt * 7));
      if (corre && d < 2.5 && d > -2.2) { const x = Math.max(0, Math.abs(st.u - r.u) - 1.0), y = BASSO + r.su + CURVA * (Math.cosh(Math.min(x, 6) / CURVA) - 1); if (y < alto + 1.72 && y + 1.2 > alto) prendi(r, st, car, F); } if (r.st === 0 && d < -16) { r.st = 4; r.o.visible = false; for (const c of r.uccelli) c.via = 9; } }
    else if (r.st === 3) { const q = Math.max(0, 1 - r.t / 1.3); for (const f of r.F) { f.v.y -= 7 * dt; f.v.multiplyScalar(Math.exp(-dt * 1.6)); f.p.addScaledVector(f.v, dt); } if (!q) { r.st = 4; r.o.visible = false; } }
    // the flowers
    if (r.st < 4) { r.F.forEach((f, i) => { let k = f.k * 0.72, q = f.q; if (r.st === 0) { punto(r, f, T, w); } else if (r.st === 1) { const o = r.c[i], z = f.o; a.subVectors(f.p, o); f.v.addScaledVector(a, -z * z * dt).multiplyScalar(Math.exp(-2 * z * dt)); f.p.addScaledVector(f.v, dt); w.copy(f.p); w.y += 0.012 * Math.sin(T * 9 + f.g); w.applyMatrix4(car.matrixWorld); k *= lerp(1, 0.40, sstep(0, 0.5, r.t)); q = q1.copy(q2).multiply(f.q); } else { w.copy(f.p); k *= 0.40 * Math.sqrt(Math.max(0, 1 - r.t / 1.3)); e1.set(f.g + T * 5, f.g, T * 4); q = q1.setFromEuler(e1); } r.o.setMatrixAt(i, m4.compose(w, q, k3.setScalar(k + 1e-4))); }); r.o.instanceMatrix.needsUpdate = true; }
    // the two macaws: they hover with the garland in the beak, looking at who comes; without it they turn and fly along with the kart, then up and away
    for (const c of r.uccelli) { const H = TAGLIA[c.chi] * GRANDE; let y = r.h + PI - c.e * 0.55, x = -0.30, z = 0; if (!c.via) { f0.x = c.e * LARGO; punto(r, f0, T, c.p); e1.set(x, y, z, 'YXZ'); q1.setFromEuler(e1); c.p.sub(w.set(0, -0.05 * H, 0.60 * H).applyQuaternion(q1)); } else if (c.via < 9) { c.via += dt; const t = c.via, g = sstep(0.10, 0.62, t), su = sstep(1.3, 2.7, t); // (the kart pulls them along before they let go, then they turn round and keep it company)
        c.vv += (Math.max(st.v, 18) * lerp(1.0, 0.86, su) + 9 * sstep(0.2, 0.7, t) * (1 - su) - c.vv) * (1 - Math.exp(-dt * 15)); c.s += c.vv * dt; c.u += c.e * (2.6 * g * (1 - su) + 9 * su) * dt; c.y += (0.5 * g + 7.5 * su) * dt; pathAt(c.s, tp); const P = worldAt(c.s, c.u, w); c.p.set(P.x, roadY(c.s) + c.y, P.z).addScaledVector(c.v, 1 - sstep(0, 0.5, t));
        x = lerp(-0.30, -0.16, g) - 0.25 * su; y = tp.h + (PI - c.e * 0.55) * (1 - g) + c.e * 0.45 * su; z = c.e * (-0.7 * Math.sin(PI * g) - 0.35 * su); e1.set(x, y, z, 'YXZ'); q1.setFromEuler(e1); }
      const k = GRANDE * (c.via ? sstep(4.4, 3.6, c.via) : 1); X.stormo[c.chi].setMatrixAt(c.i, m4.compose(c.p, q1, k3.setScalar(k + 1e-4))); } e1.order = 'XYZ'; }
  for (const id in X.stormo) { const o = X.stormo[id]; o.visible = X.g.some(r => r.uccelli.some(c => c.chi === id && c.via < 4.4)); if (o.visible) o.instanceMatrix.needsUpdate = true; } }
const f0 = { x: 0, y: ALTO };
function prendi(r, st, car, F) { const P = corone(F.sagoma())[X.presi.length] || anelli[0], i4 = m4.copy(car.matrixWorld).invert(); r.c = P; r.F.forEach((f, i) => { const t = Math.abs(2 * (i + 0.5) / N - 1); punto(r, f, 0, f.p).applyMatrix4(i4); f.v.set(0, 0, -st.v * sstep(0.04, 0.6, t) * 0.8); f.o = lerp(17, 8.5, t); }); r.st = 1; r.t = 0; X.presi.push(r); for (const c of r.uccelli) { c.via = 0.01; c.vv = 0; c.s = r.s; c.u = r.u + c.e * LARGO; c.y = BASSO + ALTO; const P = worldAt(c.s, c.u, w); c.v.copy(c.p).sub(a.set(P.x, roadY(c.s) + c.y, P.z)); } F.presa(X.presi.length, Math.abs(st.u - r.u) < 1.3); }
return { GHI, ghirlandeVia, ghirlandeStato, ghirlandePara, ghirlandeTick }; })();

export const GOL = { palle: [1694, 1709, 1724], cima: 1958, porta: 2100, rampa: 2180 };
const PI = Math.PI, N = 3, R0 = 0.95, RMAX = 2.55, CRESCE = (RMAX - R0) / 330, GROSSA = 1.72, FILA = isMobile ? 26 : 34, PEZZI = 16, tp = {}, tq = {}, hAt = s => { pathAt(s, tp); return tp.h; }, W = new THREE.Vector3(), W2 = new THREE.Vector3(), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), A = new THREE.Vector3(), SC = new THREE.Vector3();
aggiungi('gol', 175, function* () { yield; }); // nothing of the usual things of a road between the balls and the hill (forme.js)
let X = null; const LANA = ['#c02a1c', '#17469c', '#1f8a86'].map(c => new THREE.Color(c)); // the three wools of the scarves

// the ball, the pieces it breaks into, the goal of birch and the penguins are made in Blender: neve_forme.js

const nuova = (i, u) => ({ i, s: GOL.palle[i], u, v: 0, vu: 0, y: 0, vy: 0, r: R0, q: new THREE.Quaternion().setFromEuler(new THREE.Euler(i * 2.1, i, 0)), chi: -1, tocco: -9, t: 0, stato: 0, gol: 0, colpiti: new Set() }); // stato: 0 on the road, 1 in the air off the ski jump, 2 gone
function daCapo() { const U = [-5.6, 0.2, 5.8]; for (let i = 2; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [U[i], U[j]] = [U[j], U[i]]; } X.L = U.map((u, i) => nuova(i, u)); X.P = { u: 0, s: GOL.porta + 0.6, y: 0, stato: 0, t: 0, v: 0, su: null, salta: 9 }; X.B = []; X.festa = X.oh = 9; X.primo = 0; X.k = 0; X.gol = 0; }

// when it lands in the valley it goes to pieces
const rompi = (x, y, z, r, h, v) => { X.B = Array.from({ length: PEZZI }, (_, i) => { const a = i * 2.4, l = 3 + 7 * ((i * 0.618) % 1), q = 0.18 * v; return { t: 0, r: r * (0.16 + 0.26 * ((i * 0.37) % 1)), x: x + Math.sin(a) * r * 0.5, y: y + r * (0.4 + 0.9 * ((i * 0.73) % 1)), z: z + Math.cos(a) * r * 0.5, vx: Math.sin(h) * q + Math.sin(a) * l, vy: 4 + 8 * ((i * 0.53) % 1), vz: Math.cos(h) * q + Math.cos(a) * l, y0: y }; }); };
// a kart against a ball: naso = how far ahead its nose is, a and b = how far its sides reach. A push along the line between the two
function urta(q, s, u, v, uv, naso, a, b, dt) {
  const c = Math.sqrt(1.6 * q.r - 0.64), ds = q.s - s - naso, x = clamp(q.u - u, a, b), du = q.u - u - x; if (ds > c || ds < -naso * 1.9 || Math.abs(du) > c) return 0; const dz = Math.max(0, ds), d = Math.hypot(dz, du); if (d > c) return 0;
  const nx = d > 0.05 ? dz / d : 0.9, ny = d > 0.05 ? du / d : 0.4 * Math.sign(q.u - u - (a + b) / 2), vr = (v - q.v) * nx + (uv - q.vu) * ny, e = Math.min(1, dt * 16); q.s += nx * (c - d) * e; q.u += ny * (c - d) * e; if (vr > 0) { q.v += 1.05 * vr * nx; q.vu += clamp(1.05 * vr * ny * 0.35, -2.2, 2.2); } return Math.max(0.01, vr); }

gente.push({
  posa(G, D) { X = { prima: 0, g: nevePorta(), pin: pingui(FILA, G), por: pingui(1, G, { grande: true }) }; { const w = worldAt(GOL.porta, 0); X.g.position.set(w.x, roadY(GOL.porta), w.z); X.g.rotation.y = hAt(GOL.porta); } G.add(X.g); X.m = new THREE.InstancedMesh(neveForma('palla'), nevePallaM, N); X.m.frustumCulled = false; X.m.castShadow = true; X.m.receiveShadow = true; X.m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); viva(X.m, G); X.n = new THREE.InstancedMesh(neveForma('pezzo'), nevePallaM, PEZZI); X.n.frustumCulled = false; X.n.instanceMatrix.setUsage(THREE.DynamicDrawUsage); X.n.visible = false; viva(X.n, G); daCapo();
    X.F = Array.from({ length: FILA }, (_, i) => { const e = i & 1 ? 1 : -1, j = i >> 1, f = j % 2, s = GOL.porta - 52 + j * (74 / (FILA / 2)), u = e * (14.2 + 2.9 * f + 0.7 * Math.sin(i * 2.3)); return { s, u, k: 1.75 + 0.35 * Math.sin(i * 5.1) + 0.25 * f, f: i * 1.7, c: LANA[i * 7 % 3], v: [1, 3, 1, 2, 1, 0, 3, 1][(i * 5 + j) % 8] }; }); },
  tick(dt, T, st, bots, corre, fai) {
    if (!X || !fai.gol) return; const s = st.s; if (s < X.prima - 200) daCapo(); X.prima = s; const qui = s > 1380 && s < 2700; X.m.visible = qui; X.g.visible = s > 1700 && s < GOL.porta + 60; X.k = 0; if (!qui) { X.n.visible = false; X.pin.chiudi(); X.por.chiudi(); return; } dt = Math.min(dt, 0.05); let n = 0, rot = 0;
    if (dt > 0) for (const b of [st, ...bots]) { const v = clamp((b.u - (b.golU ?? b.u)) / dt, -12, 12); b.golU = b.u; b.golV = (b.golV || 0) + (v - (b.golV || 0)) * Math.min(1, dt * 14); } // how fast each one is moving sideways
    for (const q of X.L) { if (q.stato === 2) continue; const mossa = q.v > 0.4 || q.chi >= 0; q.t += dt;
      if (corre && dt > 0 && q.stato === 0) {
        const terra = (st.hopY || 0) < 1.3 && !st.glide && !st.fly, c = terra ? urta(q, s, st.u, st.v, st.golV, 2.1, -1.9, 1.0, dt) : 0; if (c) { if (q.chi !== 0 || q.t - q.tocco > 0.6) fai.gol.tocca(Math.min(1, c / 9), q.r, q.chi < 0 && !X.primo); q.tocco = q.t; if (q.s > s + 2.2) { X.primo = 1; q.chi = 0; } }
        for (const b of bots) if (b.on && Math.abs(b.s - q.s) < 9 && !(b.hit > 0)) { if (urta(q, b.s, b.u, b.v, b.golV, 1.5, -0.85, 0.85, dt) && q.s > b.s + 1.4) { q.chi = b.k + 1; q.tocco = q.t; }
          if (q.r > 1.35 && q.chi !== b.k + 1 && !q.colpiti.has(b.k) && q.v > b.v + 0.5 && b.s > q.s && b.s - q.s < q.r * 0.8 + 1.5 && Math.abs(b.u - q.u) < q.r * 0.8 + 0.8) { q.colpiti.add(b.k); q.v *= 0.9; fai.gol.travolge(b, q.chi === 0); } }
        // it keeps to whoever pushes it, as in a groove of its own; bends carry it a little to the outside
        const io = q.chi === 0 ? { s, u: st.u - 0.3, v: st.v, golV: st.golV } : q.chi > 0 ? bots.find(b => b.k === q.chi - 1) : null, d = io ? q.s - io.s : 99, vic = d > 0 ? sstep(11, 5, d) : 0, e = io ? q.u - io.u : 0, pr = (roadY(q.s + 3) - roadY(q.s - 3)) / 6; pathAt(q.s + 4, tp); pathAt(q.s - 4, tq); let k = tp.h - tq.h; k = Math.atan2(Math.sin(k), Math.cos(k)) / 8;
        if (vic > 0 && Math.abs(e) < 4.6) q.vu += clamp(-7 * e - 3.6 * (q.vu - io.golV), -20, 20) * dt * vic; else if (vic > 0 && q.chi === 0 && q.t - q.tocco > 0.5) q.chi = -2; if (mossa) q.vu -= 0.08 * k * q.v * q.v * dt; q.vu *= Math.exp(-dt * (mossa ? 0.5 : 6));
        if (q.chi !== 0 && q.v > 1) { const d = q.s - s, e = q.u - st.u, l = q.r + 3.1; if (d > -34 && d < 5 && Math.abs(e) < l) { const p = Math.sign(Math.abs(e) > 0.4 ? e : -st.u || 1), v = Math.abs(st.u + p * l) > 9.9 - 0.25 * q.r ? -p : p; q.vu += clamp((st.u + v * l - q.u) * 9 - 4 * q.vu, -46, 46) * dt; if (d < 0 && Math.abs(e) < l - 1.2 && d > -19) q.v = Math.min(q.v, Math.max(0, st.v - 1)); } }
        // over the top of the hill it runs ahead, to where it was pointed
        if (q.s > GOL.cima && !q.tiro && io && q.t - q.tocco < 1.2) { q.tiro = 1; q.v = Math.max(q.v, io.v + 5.5); if (q.chi === 0) fai.gol.tira(); }
        q.v = Math.max(0, q.v - (q.tiro ? 0.6 : 1.3 + 27 * Math.max(0, pr)) * dt - (mossa ? 0 : 9 * dt)); q.r = Math.min(RMAX, q.r + q.v * dt * CRESCE); q.s += q.v * dt; q.u += q.vu * dt; const L = 9.9 - 0.25 * q.r; if (Math.abs(q.u) > L) { q.u = L * Math.sign(q.u); if (q.vu * q.u > 0) q.vu *= -0.4; }
        // the goal
        const P = X.P; if (!q.gol && q.s > GOL.porta - q.r) { q.gol = 1; const tocca = P.stato < 2 && Math.abs(q.u - P.u) < q.r + 1.5 && !(q.chi && X.L.some(o => o !== q && o.chi === 0 && !o.gol && o.stato === 0 && o.s > s && o.s > GOL.porta - 150)); /* a rival's ball goes past him when ours is on its way: he is there for us */ if (tocca && q.r < GROSSA) { P.stato = 4; P.t = 0; P.su = q; q.v = 0; q.vu = 0; q.stato = 3; X.oh = 0; fai.gol.para(q.chi === 0); } else { if (tocca) { P.stato = 2; P.t = 0; P.su = q; } X.festa = 0; if (q.chi === 0) X.gol = (X.gol || 0) + 1; fai.gol.segna(q.chi, q.r, X.gol, q.chi > 0 ? bots.find(b => b.k === q.chi - 1) : null); } }
        const z = q.s - GOL.rampa; q.y = z > 0 ? sciY(Math.min(z, SCI.L - 0.01)) : 0; if (z > SCI.L) { q.stato = 1; q.y = SCI.H; q.vy = clamp(q.v * 0.27, 2, 12.5); q.base = roadY(GOL.rampa + SCI.L); } }
      else if (q.stato === 1 && dt > 0) { q.vy -= 12 * dt; q.y += q.vy * dt; q.s += q.v * dt; q.u += q.vu * dt; if (q.base + q.y < roadY(q.s) + q.r * 0.2) { q.stato = 2; const w = worldAt(q.s, q.u, W); fai.gol.atterra(w.x, roadY(q.s), w.z, q.r, Math.abs(q.s - s)); rompi(w.x, roadY(q.s), w.z, q.r, hAt(q.s), q.v); if (X.P.su === q) { X.P.stato = 3; X.P.t = 0; X.P.s = q.s + 1; X.P.u = q.u; } continue; } }
      const w = worldAt(q.s, q.u, W), h = hAt(q.s), y = (q.stato === 1 ? q.base : roadY(q.s)) + q.y; if (dt > 0 && q.v > 0.05) { A.set(Math.sin(h) * q.v + Math.cos(h) * q.vu, 0, Math.cos(h) * q.v - Math.sin(h) * q.vu); const l = A.length(); A.set(A.z / l, 0, -A.x / l); q.q.premultiply(Q.setFromAxisAngle(A, l * dt / q.r)); }
      M.compose(W2.set(w.x, y + q.r * 0.93, w.z), q.q, SC.setScalar(q.r)); X.m.setMatrixAt(n++, M); const vic = sstep(70, 8, Math.abs(q.s - s)); if (q.v > 2 && q.stato === 0) rot = Math.max(rot, vic * Math.min(1, q.v / 30) * (0.45 + 0.55 * (q.r - R0) / (RMAX - R0))); if (q.stato === 0 && q.chi === 0 && q.s > s && q.s - s < 16) X.k = Math.max(X.k, sstep(R0, 2.1, q.r) * sstep(16, 9, q.s - s)); if (q.stato === 0 && q.v > 8 && dt > 0 && Math.random() < dt * 9 * vic) fai.gol.briciole(w.x, y, w.z, q.r, h); }
    let m = 0; for (const p of X.B) { if (p.t > 3) continue; p.t += dt; p.vy -= 13 * dt; p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt; const g = p.y0 + p.r * 0.5; if (p.y < g) { p.y = g; p.vy *= -0.25; p.vx *= Math.exp(-dt * 3); p.vz *= Math.exp(-dt * 3); } const k = p.r * sstep(3, 2.2, p.t); if (k < 0.02) continue; M.compose(W2.set(p.x, p.y, p.z), Q.setFromAxisAngle(A.set(p.vz, 0, -p.vx).normalize(), p.t * 7), SC.setScalar(k)); X.n.setMatrixAt(m++, M); } X.n.count = m; X.n.visible = m > 0; if (m) X.n.instanceMatrix.needsUpdate = true;
    X.m.count = n; X.m.instanceMatrix.needsUpdate = true; if (corre) fai.gol.rotola(rot); portiere(dt, T, st, corre, bots); X.festa += dt; X.oh += dt;
    // the friends of the goalkeeper
    if (s > 1830 && s < GOL.porta + 30) { const io = worldAt(s, st.u, W2), arr = X.L.reduce((m, q) => q.stato === 0 && q.v > 5 ? Math.max(m, q.s) : m, 0), fe = sstep(0, 0.15, X.festa) * sstep(4.5, 2.5, X.festa); for (const f of X.F) { const w = worldAt(f.s, f.u, W), y = heightAt(f.s, f.u), on = sstep(26, 6, Math.abs(f.s - arr)), e = Math.max(0.16, on * 0.7, fe), b = Math.abs(Math.sin(T * (5.5 + 3.5 * e) + f.f)), g = X.porta; comp(w.x, y + 0.02 + (0.16 + 1.15 * e) * f.k * 0.45 * b, w.z, 0, Math.atan2(io.x - w.x, io.z - w.z), 0.10 * Math.sin(T * 3 + f.f), f.k, f.k, f.k, M); const a = 0.2 + 1.9 * e * (0.72 + 0.28 * Math.sin(T * 15 + f.f)); X.pin.metti(M, { testa: [-0.25 * e, 0.3 * Math.sin(T * 1.3 + f.f) * (1 - e), 0], ala_s: [0, 0, a], ala_d: [0, 0, -a], zampa_s: [0.5 * e * Math.sin(T * 11 + f.f), 0, 0], zampa_d: [-0.5 * e * Math.sin(T * 11 + f.f), 0, 0] }, f.c, f.v); } }
    X.pin.chiudi(); X.por.chiudi(); } });

// the goalkeeper: to and fro on his line, he sees the ball coming, throws himself; or he runs on top of it
function portiere(dt, T, st, corre, bots) { const P = X.P, K = 3.1, s = st.s; P.t += dt; if (s < 1780 || P.stato === 3 && s > P.s + 12) return; let x, y, z, ry, px = 0, rz = 0, a = 1.0 + 0.18 * Math.sin(T * 6), za = 0, te = 0; const q = P.stato < 2 ? X.L.filter(b => b.stato === 0 && !b.gol && b.v > 4 && b.s > GOL.porta - 75).sort((m, n) => n.s - m.s)[0] : P.su;
  if (P.stato < 2) { const d = q ? GOL.porta - q.s : 99, chi = q ? null : [st, ...bots].filter(b => b.on !== false && b.s < GOL.porta && b.s > GOL.porta - 60).sort((m, n) => n.s - m.s)[0], va = q ? clamp(q.u + q.vu * d / Math.max(12, q.v), -6.5, 6.5) : chi ? 13.4 * (chi.u > 0 ? -1 : 1) : 3.4 * Math.sin(T * 0.75); /* no ball, a kart: he makes room */ if (P.stato === 0 && d < 15) { P.stato = 1; P.t = 0; P.da = P.u; P.a = P.u + clamp(va - P.u, -4.2, 4.2); } if (P.stato === 1) { const t = clamp(P.t / 0.42, 0, 1), l = Math.sign(P.a - P.da) || 1; P.u = lerp(P.da, P.a, t * (2 - t)); rz = -l * 1.25 * sstep(0, 0.8, t); P.y = 2.2 * t * (1 - t); a = 2.5; if (P.t > 2.2) { P.stato = 0; P.t = 0; } } else { const v = clamp((va - P.u) * 3, chi ? -13 : -4.2, chi ? 13 : 4.2); P.v += (v - P.v) * Math.min(1, dt * 6); P.u += P.v * dt; P.y = 0.30 * Math.abs(Math.sin(T * 6)); za = 0.5 * Math.sin(T * 6); rz = -0.05 * P.v; } P.salta += dt; if (P.salta > 1 && [st, ...bots].some(b => b.on !== false && Math.abs(b.u - P.u) < 2.7 && b.s < GOL.porta + 1 && GOL.porta - b.s < 13)) P.salta = 0; const su = clamp(P.salta / 0.85, 0, 1), w = worldAt(GOL.porta + 0.6, P.u, W); x = w.x; z = w.z; y = roadY(GOL.porta) + P.y + 17 * su * (1 - su); if (su < 1) a = 1.6 + 0.9 * Math.sin(T * 26); ry = hAt(GOL.porta) + PI; }
  else if (P.stato === 2) { const w = worldAt(q.s, q.u, W), su = sstep(0, 0.3, P.t); x = w.x; z = w.z; y = (q.stato === 1 ? q.base : roadY(q.s)) + q.y + lerp(0.6, q.r * 1.9, su) + 0.14 * Math.abs(Math.sin(T * 24)); ry = hAt(q.s) + PI; za = (q.stato === 1 ? 0.5 : 1.05) * Math.sin(T * 24); rz = 0.16 * Math.sin(T * 9); px = -0.14 + 0.12 * Math.sin(T * 7); a = 1.5 + 0.9 * Math.sin(T * 27); te = -0.2; } // he runs for his life
  else if (P.stato === 3) { const su = sstep(0.5, 1.1, P.t), b = Math.max(0, Math.sin(P.t * 7)) * sstep(1.2, 1.6, P.t), w = worldAt(P.s, P.u, W); x = w.x; z = w.z; y = roadY(P.s) + lerp(-5.5, 0, su) + 1.3 * b; ry = hAt(P.s) + PI; a = 0.5 + 1.9 * sstep(1.0, 1.4, P.t) * (0.7 + 0.3 * Math.sin(T * 16)); te = -0.3 * su; } // out of the heap of snow, very proud
  else { const e = q.u > 0 ? 1 : -1, g = sstep(0, 0.4, P.t); if (corre) q.u += (e * 14.2 - q.u) * Math.min(1, dt * 5.5); q.y = 2.4 * Math.sin(PI * clamp(P.t / 0.7, 0, 1)); const w = worldAt(GOL.porta + 0.2, q.u, W); P.u = q.u; x = w.x + Math.sin(hAt(GOL.porta)) * (q.r + 0.9); z = w.z + Math.cos(tp.h) * (q.r + 0.9); y = Math.max(roadY(GOL.porta), heightAt(GOL.porta, clamp(q.u, -14, 14))) + q.y + 0.12 * Math.abs(Math.sin(T * 9)) * g; ry = tp.h + PI; a = 1.35 + 0.1 * Math.sin(T * 12); te = -0.15 + 0.15 * Math.sin(T * 9); } // it is his
  if (Math.abs(GOL.porta - s) > 360) return; comp(x, y, z, px, ry, rz, K, K, K, M); X.por.metti(M, { testa: [te, 0.25 * Math.sin(T * 2.1) * (P.stato ? 0 : 1), 0], ala_s: [0, 0, a], ala_d: [0, 0, -a], zampa_s: [za, 0, 0], zampa_d: [-za, 0, 0] }, LANA[1], 6); }

export const golVista = () => X ? X.k : 0; // 0…1: how much of the road the ball hides from who pushes it
// the rivals: two of them like to push, the others drive round
export function golVerso(b, tu) { if (!X || b.s < GOL.palle[0] - 90 || b.s > GOL.porta + 5) return null; const mia = X.L.find(q => q.chi === b.k + 1 && q.stato === 0 && q.s > b.s && q.s - b.s < 14); if (mia) return lerp(mia.u, tu * 0.5, 0.25);
  if (b.k % 2 === 0) { const q = X.L.find(q => q.i === (b.k >> 1) % N && q.chi < 0 && q.stato === 0 && q.s > b.s + 1 && q.s - b.s < 85); if (q) return q.u; }
  for (const q of X.L) if (q.stato === 0 && q.s > b.s && q.s - b.s < 32 && Math.abs(q.u - b.u) < q.r + 1.7) return q.u + (b.u >= q.u && q.u < 5 || q.u < -5 ? 1 : -1) * (q.r + 2.3); return null; }
export const golStato = () => X && { L: X.L.map(q => ({ s: +q.s.toFixed(1), u: +q.u.toFixed(2), v: +q.v.toFixed(1), r: +q.r.toFixed(2), chi: q.chi, stato: q.stato, gol: q.gol })), P: { u: +X.P.u.toFixed(1), stato: X.P.stato }, k: +X.k.toFixed(2) };
