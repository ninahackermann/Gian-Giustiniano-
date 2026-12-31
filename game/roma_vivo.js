// What lives in Rome besides the pasta: the little white car with the cockatiel dressed in white who greets everybody on her way to the Pantheon,
// the two striped guards who wait for her, and the houses that close the view wherever the street has no front of its own.
// Models: art/blender/roma_due.py
import * as THREE from 'three';
import { worldAt, pathAt, roadY, heightAt, sstep, lerp, isMobile } from './core.js';
import { build } from './modelli.js';
import { vivi, PAPPA } from './pasta.js';
import { fissa } from './compagnie.js';

const PI = Math.PI, tp = {}, SC = 2.25, DA = 3500, A = 3596, U = -10.6, MEZZO = -5.4, GUARDIE = [[3588, -13.6], [3588, 13.6]];
const intere = g => { g.traverse(o => { if (o.isMesh) { o.geometry.attributes.position.version ||= 1; o.castShadow = true; } }); return g; };

export function pappamobile(K, mats) {
  const g = new THREE.Group(), m = intere(build(K.pappamobile, { mats })), saluta = m.userData.parts.saluta, G = GUARDIE.map(([s, u]) => { const q = intere(build(K.guardia, { mats })), p = worldAt(s, u); pathAt(s, tp); q.position.set(p.x, heightAt(s, u) + 0.02, p.z); q.rotation.y = tp.h + PI - Math.sign(u) * 0.35; q.scale.setScalar(1.75); q.userData.y = q.position.y; g.add(q); return q; });
  m.scale.setScalar(SC); g.add(m); PAPPA.s = DA; let v = 0, urto = -9, ult = 0;
  return vivi(g, (T, st, dt, corre, fai) => {
    const d = PAPPA.s - st.s; if (st.s < DA - 700) { PAPPA.s = DA; v = 0; }
    PAPPA.on = Math.abs(d) < 400; const vuole = st.s > DA - 132 && PAPPA.s < A - 1 ? 8 * sstep(A, A - 26, PAPPA.s) + 0.5 : 0; v += (vuole - v) * Math.min(1, dt * 1.6); PAPPA.s += v * dt;
    /* in the middle of her lane while you are far, then she draws aside to let you pass */ const u0 = PAPPA.u; PAPPA.u = lerp(U, MEZZO, sstep(44, 104, d)); const gira = Math.max(-0.35, Math.min(0.35, (PAPPA.u - u0) / Math.max(dt, 0.004) / 16));
    const s = PAPPA.s, p = worldAt(s, PAPPA.u); pathAt(s, tp); m.position.set(p.x, roadY(s) + 0.03 + 0.02 * Math.sin(T * 17) * Math.min(1, v), p.z); m.rotation.set(-Math.atan((roadY(s + 3) - roadY(s - 3)) / 6), tp.h + gira, 0.018 * Math.sin(T * 2.1) * Math.min(1, v), 'YXZ');
    if (saluta) saluta.rotation.set(0, 0.10 * Math.sin(T * 2.3), 0.30 * Math.sin(T * 5.2) - 0.05);
    for (const [i, q] of G.entries()) { const k = sstep(70, 30, GUARDIE[i][0] - st.s) * sstep(-8, 4, GUARDIE[i][0] - st.s); q.position.y = q.userData.y + 0.35 * k * Math.abs(Math.sin(T * 6 + i)); q.rotation.z = 0.03 * Math.sin(T * 1.3 + i * 2); }
    // she is never driven through: whoever touches her is sent gently aside, with a little toot
    if (corre && Math.abs(d) < 7.4 && Math.abs(st.u - PAPPA.u) < 3.9 && (st.hopY || 0) < 3 && T - urto > 0.9) { urto = T; fai.pappamobile(Math.sign(st.u - PAPPA.u) || 1); }
    if (corre && d < 46 && d > 0 && T - ult > 20) { ult = T; fai.campane(); } });
}

// The houses that close the view: hundreds of them, all around. Only those in front of you are drawn, together with the far palaces of the road, which have the same shape (compagnie.js),
// so that the town is full wherever you look and light all the same
export function lontane(K, PAL, mats) {
  const g = new THREE.Group(), H = PAL.map(() => []), R = isMobile ? 440 : 600;
  return { g, add(i, m, c) { H[i].push([m, c]); }, monta() { PAL.forEach(([id], i) => { if (H[i].length) for (const x of K[id + '_l'].groups) if (x.k !== 'foglia') fissa(g, x.geo, mats[x.k] || mats.pietra, H[i].map(([m, c]) => [m, x.k === 'muro' ? c : null]), R); }); return g; } };
}

// two rows of houses, the second one taller, as if it stood on its hill: [x, z, turn, height, which palazzo]
export function corona({ lungo, cleared, parco, dentro, vicino }) {
  const F = [], r = i => (i * 0.61803) % 1; let n = 0;
  for (let s = 6; s < lungo; s += isMobile ? 21 : 18) for (const sd of [-1, 1]) {
    if (!cleared(s, sd) || sd > 0 && s < 215) continue; const pk = parco(s);
    for (const [d0, k] of pk ? [[113, 1.35], [142, 1.8]] : [[49, 1.05], [79, 1.5]]) { n++; const d = d0 + 9 * r(n), q = s + 7 * r(n * 3 + 1), p = worldAt(q, sd * d); if (vicino(p.x, p.z) < d0 - 3 || dentro(p.x, p.z) || F.some(o => Math.hypot(o[0] - p.x, o[1] - p.z) < 17)) continue; pathAt(q, tp); F.push([p.x, p.z, Math.atan2(Math.sin(tp.h) * sd, Math.cos(tp.h) * sd) + (r(n * 7) - 0.5) * 0.3, k * (0.92 + 0.3 * r(n * 5)), n % 5]); } }
  return F;
}
