// A very few objects lying on the road (the row «doni» of forme.js: the stretches, one object in each, in a place drawn by lot at every race). Whoever passes over one takes it along: it stays tied to the tail of the kart
// with a ribbon and hops along behind it, in sight, until it is used, exactly like those of the boxes. Nothing opens on the screen. While one is carried the others stay where they are.
import * as THREE from 'three';
import { scene, worldAt, groundAt, roadY, forma, clamp, lerp } from './core.js';
import { pezzo, oggetto } from './oggetti.js';
const L = [], COSE = [['uovo', 'uovo', 0.40], ['rosso', 'rosso', 0.35], ['semi', 'seme', 0.25]], W = new THREE.Vector3(), H = new THREE.Vector3(), CORDA = 1.15; // CORDA: how long the ribbon is
let P = null, nastro = null; // P: the one tied to the kart { id, m, t, da: where it was, p: where it is, k, y0 }
const togli = o => { o?.m?.removeFromParent(); };
function fettuccia(m) { const g = new THREE.BoxGeometry(0.09, 0.03, 1).translate(0, 0, 0.5), n = g.attributes.position.count; g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 3).map((_, i) => [0.95, 0.80, 0.42][i % 3]), 3)); nastro = new THREE.Mesh(g, m); nastro.userData.keep = true; nastro.visible = false; nastro.frustumCulled = false; scene.add(nastro); }
export function doniVia() { for (const d of L) togli(d); L.length = 0; togli(P); P = null; if (nastro) nastro.visible = false; } // a new race
export function doniPronti() { doniVia(); for (const [a, b] of forma()?.doni || []) { let r = Math.random(); const k = COSE.find(q => (r -= q[2]) < 0) || COSE[0], m = pezzo(k[1]), B = m.geometry.boundingBox || (m.geometry.computeBoundingBox(), m.geometry.boundingBox);
  Object.assign(m.userData, { k: 1.05 / (B.max.y - B.min.y), y0: B.min.y }); m.visible = false; L.push({ id: k[0], m, s: lerp(a, b, Math.random()), u: (Math.random() - 0.5) * 11, preso: false }); scene.add(m); if (!nastro) fettuccia(m.material); } }
export const portato = () => P ? oggetto(P.id) : null;
export function doniUsa() { if (!P) return null; const it = oggetto(P.id); togli(P); P = null; nastro.visible = false; return it; }
// car: the kart; K: { preso(pos): it has been taken }
export function doniTick(dt, T, st, corre, car, K) {
  for (const d of L) { if (d.preso) continue; const q = d.s - st.s, m = d.m; m.visible = q > -14 && q < 300; if (!m.visible) continue; const k = m.userData.k * (1 + 0.04 * Math.sin(T * 3.1 + d.u)); worldAt(d.s, d.u, W); m.position.set(W.x, groundAt(d.s, d.u) + 0.42 - m.userData.y0 * k + 0.13 * Math.sin(T * 2.3 + d.s), W.z); m.rotation.set(0.12, T * 1.5 + d.s, 0.10); m.scale.setScalar(k);
    if (corre && !P && Math.abs(q) < 1.3 + st.v * dt * 0.6 && Math.abs(d.u - st.u) < 1.9 && st.hopY + st.rampY < 1.5 && !st.fly) { d.preso = true; P = { id: d.id, m, t: 0, da: m.position.clone(), p: m.position.clone(), salto: 0 }; K.preso(m.position); } }
  if (!P || !(dt > 0)) return; P.t += dt; const e = clamp(P.t / 0.45, 0, 1), f = e * e * (3 - 2 * e), k = P.m.userData.k * lerp(1, 0.72, f), p = P.p;
  // tied to the bumper: the ribbon pulls it, so it goes where the tail goes, a moment later
  car.updateMatrixWorld(); H.set(0, 0.42, -2.55); car.localToWorld(H); const dx = p.x - H.x, dz = p.z - H.z, d = Math.hypot(dx, dz) || 1; if (d > CORDA) { p.x = H.x + dx * CORDA / d; p.z = H.z + dz * CORDA / d; }
  const v = clamp(st.v / 38, 0, 1.4), passo = P.salto += dt * (4 + 9 * v), su = Math.abs(Math.sin(passo)) * 0.30 * Math.min(1, v * 1.5), st0 = 1 - 0.16 * Math.max(0, 1 - Math.abs(Math.sin(passo)) * 4) * Math.min(1, v * 1.5); // (little hops, a bit squashed at each landing)
  p.y = car.position.y + roadY(st.s - 3.5) - roadY(st.s) - P.m.userData.y0 * k * st0 + 0.03 + su; if (e < 1) P.m.position.lerpVectors(P.da, p, f).y += 1.7 * Math.sin(Math.PI * f); else P.m.position.copy(p);
  P.m.rotation.set(0.16 * Math.sin(passo * 2), Math.atan2(H.x - p.x, H.z - p.z), 0.13 * Math.sin(passo)); P.m.scale.set(k * (2 - st0), k * st0, k * (2 - st0));
  nastro.visible = e > 0.7; if (nastro.visible) { W.copy(P.m.position).y += P.m.userData.y0 * k + 0.62 * 1.05 * 0.72; nastro.position.copy(H); nastro.scale.z = Math.max(0.05, H.distanceTo(W)); nastro.lookAt(W); } }
export const doniStato = () => ({ terra: L.filter(d => !d.preso).map(d => [d.id, Math.round(d.s), +d.u.toFixed(1)]), kart: P && P.id });
