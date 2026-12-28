// The Desert course: hot-air balloons, many of them, in three places. A field where they wait on the sand and take off as the kart arrives; the first
// glide, flown right in the middle of them; the last straight, where they cross above the road and frame the finish.
// Models: art/blender/laboratorio_due.py (mongolfiera_a..d). One draw for each kind, near and far: a hundred balloons cost as much as nine objects.
import * as THREE from 'three';
import { rng, worldAt, roadY, heightAt, isMobile, lerp, clamp, sstep } from './core.js';
import { loadModel, build, cartoon } from './modelli.js';
import { sagoma } from './leggero.js';

const TIPI = ['a', 'b', 'c', 'd'], D = {}, V = THREE.Vector3; let chiesto = null, pronta = false, G = null, X = null, T = 0;
export const mongoLoad = () => chiesto ||= Promise.all(TIPI.map(k => loadModel('ori_mongolfiera_' + k).then(d => { D[k] = d; }))).then(() => { pronta = true; }).catch(e => { chiesto = null; throw e; });
export const mongoPronta = () => pronta;
export function mongoVia(sc) { if (!G) return; sc.remove(G); G.traverse(o => { if (o.isInstancedMesh) o.dispose(); }); G = X = null; }

const telaM = cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.62, side: THREE.DoubleSide }), 0.16, 0.42), fuocoM = new THREE.MeshBasicMaterial({ color: 0xffb45a, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false });
let forme = null; const formeDi = () => forme ||= TIPI.map(k => { const g = build(D[k], { shadow: false }), f = g.userData.parts.fiamma; f.visible = false; return [sagoma(g, isMobile ? 0.17 : 0.06), sagoma(g, 1.15)]; });

// where they are: [metre, sideways, height, what it does: 0 floats, 1 takes off, 2 crosses the road], size, kind
function dove() { const r = rng(4041), L = [], metti = (s, u, y, fa = 0, k = 0.85 + r() * 0.4, t = r() * 4 | 0) => L.push({ s, u, y, fa, k, t, f: r() * 6.28, p: 3.2 + r() * 3, giro: r() * 6.28 });
  // the field: three rows on each side, the near one keeps off the telegraph line
  for (let i = 0; i < 7; i++) for (const sd of [1, -1]) { const s = 1806 + i * 40; metti(s + r() * 8, sd * (sd > 0 ? 28 : 38) + r() * 4 * sd, 0, 1, 0.95 + r() * 0.2, (i + (sd > 0 ? 0 : 2)) % 4); metti(s + 20 + r() * 8, sd * (58 + r() * 8), 0, 1); if (!(i % 2)) metti(s + 10 + r() * 10, sd * (90 + r() * 16), i % 4 ? 0 : 14 + r() * 20, i % 4 ? 1 : 0); }
  // the glide: a cloud of balloons around the flight, near ones at the height of the eyes, others up and down in the valley
  for (let i = 0; i < 15; i++) { const s = 1172 + i * 21, sd = i & 1 ? 1 : -1; metti(s, sd * (21 + r() * 7), -9 + r() * 14, 0, 0.9 + r() * 0.25, i % 4); metti(s + 10, -sd * (44 + r() * 26), -14 + r() * 38); if (i % 3 === 0) metti(s + 5, sd * (100 + r() * 90), -20 + r() * 60, 0, 1.1 + r() * 0.5); }
  metti(1262, 1.5, 19, 0, 1.1, 3); metti(1385, -3, 17, 0, 1.05, 0);
  // the second glide, fewer and farther
  for (let i = 0; i < 9; i++) metti(2790 + i * 34, (i & 1 ? 1 : -1) * (24 + r() * 46), -10 + r() * 30);
  // the last straight: they cross above the road, the cockatiel one brings a present
  for (let i = 0; i < 7; i++) metti(3985 + i * 52, 0, 11.5 + (i % 3) * 2.2, 2, 0.95 + r() * 0.15, i % 3 === 1 ? 3 : i % 4 === 3 ? 0 : i % 4); for (let i = 0; i < 16; i++) metti(3890 + i * 46, (i & 1 ? 1 : -1) * (34 + r() * 60), 12 + r() * 34); metti(4440, -16, 30, 0, 1.5, 3); metti(4470, 20, 26, 0, 1.4, 0);
  return L; }

export function mongoPosa(sc) {
  mongoVia(sc); if (!pronta) return false; G = new THREE.Group(); const L = dove(), F = formeDi(), n = L.length; X = { L, prima: 0, regalo: 0 };
  const inst = (geo, mat, col) => { const m = new THREE.InstancedMesh(geo, mat, n); m.count = 0; m.frustumCulled = false; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); m.userData.keep = true; if (col) { m.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(n * 3).fill(1), 3); m.instanceColor.setUsage(THREE.DynamicDrawUsage); } G.add(m); return m; };
  X.v = F.map(f => inst(f[0], telaM, 1)); X.l = F.map(f => inst(f[1], telaM, 1)); const fg = D.a.groups.find(g => g.part === 'fiamma'); X.f = inst(fg.geo, fuocoM); X.f.renderOrder = 4; X.pf = D.a.piv.fiamma;
  for (const b of L) { b.terra = heightAt(b.s, b.u); b.base = b.fa === 1 ? b.terra : Math.max(roadY(b.s) + b.y, b.fa === 2 ? 0 : b.terra + 5); b.w = worldAt(b.s, b.u); b.t0 = null; b.su = 0; b.v = 0; } sc.add(G); return true; }

const M = new THREE.Matrix4(), P = new V(), S = new V(), Q = new THREE.Quaternion(), E = new THREE.Euler(0, 0, 0, 'YXZ');
export function mongoTick(dt, st, corre, fai) {
  if (!G) return; T += dt; const s = st.s, nv = [0, 0, 0, 0], nl = [0, 0, 0, 0]; let nf = 0; if (s < X.prima - 200) for (const b of X.L) { b.t0 = null; b.su = b.v = 0; b.dono = 0; } X.prima = s;
  for (const b of X.L) { const d = b.s - s; if (d < -45 || d > 760) continue; let y = b.base, x = b.w.x, z = b.w.z, fuoco = Math.max(0, Math.sin(T * 6.28 / b.p + b.f) - 0.72) * 3.4, ry = b.giro + T * 0.06 * (b.t & 1 ? 1 : -1), px = 0.030 * Math.sin(T * 0.9 + b.f), pz = 0.030 * Math.cos(T * 0.7 + b.f);
    if (b.fa === 1) { // on the sand, impatient; then up, faster and faster
      if (b.t0 === null && corre && d < 78 + 60 * ((b.f * 7.3) % 1)) { b.t0 = T; if (Math.abs(b.u) < 45) fai.brucia(1 - Math.abs(b.u) / 70); } if (b.t0 !== null) { b.v = Math.min(13, b.v + 5.2 * dt); b.su += b.v * dt; fuoco = Math.max(fuoco, 1.25 * (1 - sstep(2.4, 3.4, T - b.t0)) * (0.8 + 0.2 * Math.sin(T * 40))); } else { px *= 2.2; pz *= 2.2; fuoco *= 0.5; } y += b.su; }
    else y += 1.1 * Math.sin(T * 0.55 + b.f);
    if (b.fa === 2) { const l = b.t & 1 ? 1 : -1, u = l * lerp(-9, 64, clamp(d / 210, 0, 1)) + (d < 0 ? l * d * 0.35 : 0), p = worldAt(b.s, u); x = p.x; z = p.z; if (corre && b.t === 3 && !b.dono && d < 9 && d > -8) { b.dono = 1; fai.dono(); } }
    else { x += 1.3 * Math.sin(T * 0.31 + b.f); z += 1.3 * Math.cos(T * 0.27 + b.f * 1.7); }
    E.set(px, ry, pz); Q.setFromEuler(E); M.compose(P.set(x, y, z), Q, S.setScalar(b.k)); const vic = d < (isMobile ? 120 : 260) && Math.abs(b.u) < 80, m = vic ? X.v[b.t] : X.l[b.t], i = vic ? nv[b.t]++ : nl[b.t]++, c = 1 + 0.32 * Math.min(1.2, fuoco); m.setMatrixAt(i, M); m.instanceColor.setXYZ(i, c, c * 0.97, c * 0.90);
    if (fuoco > 0.08 && d < 420) { S.set(b.k * (0.9 + 0.4 * fuoco), b.k * (0.5 + 0.9 * fuoco), b.k * (0.9 + 0.4 * fuoco)); P.set(X.pf[0], X.pf[1], X.pf[2]).multiplyScalar(b.k).applyQuaternion(Q); P.x += x; P.y += y; P.z += z; M.compose(P, Q, S); X.f.setMatrixAt(nf++, M); } }
  const chiudi = (m, n) => { m.count = n; m.visible = n > 0; if (n) { m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; } }; X.v.forEach((m, i) => chiudi(m, nv[i])); X.l.forEach((m, i) => chiudi(m, nl[i])); chiudi(X.f, nf);
}
