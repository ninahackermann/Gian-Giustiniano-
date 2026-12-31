// What lives in Rome besides the pasta: the little white car with the cockatiel dressed in white who greets everybody on her way to the Pantheon,
// the two striped guards who wait for her, and the houses that close the view wherever the street has no front of its own.
// Models: art/blender/roma_due.py
import * as THREE from 'three';
import { worldAt, pathAt, roadY, heightAt, sstep, lerp, isMobile } from './core.js';
import { build } from './modelli.js';
import { vivi, PAPPA } from './pasta.js';
import { gemella } from './lesto.js';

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

// The houses that close the view: hundreds of them, all around. Only those in front of you are drawn, and which ones they are is looked at
// again a few times a second, so that the town is full wherever you look and light all the same
const DOVE = new THREE.Vector3();
export function lontane(K, PAL, mats) {
  const g = new THREE.Group(), H = PAL.map(() => []), Q = [], R = isMobile ? 440 : 600; let t0 = -9, px = 1e9, pz = 1e9, ph = 9;
  return { g, add(i, m, c) { H[i].push([m, c, m.elements[12], m.elements[14]]); },
    monta() { PAL.forEach(([id], i) => { const L = H[i], q = { L, me: [], im: null, ic: null }; if (!L.length) return;
        for (const x of K[id + '_l'].groups) { if (x.k === 'foglia') continue; const me = new THREE.InstancedMesh(x.geo, mats[x.k] || mats.pietra, L.length); me.geometry = gemella(x.geo, me); if (q.im) me.instanceMatrix = q.im; else { q.im = me.instanceMatrix; q.im.setUsage(THREE.DynamicDrawUsage); } if (x.k === 'muro') { if (q.ic) me.instanceColor = q.ic; else { me.setColorAt(0, L[0][1]); q.ic = me.instanceColor; q.ic.setUsage(THREE.DynamicDrawUsage); } } me.setMatrixAt(0, L[0][0]); me.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e5); me.frustumCulled = false; me.userData.keep = true; g.add(me); q.me.push(me); } Q.push(q); }); return g; },
    tick(t, cam) { cam.getWorldDirection(DOVE); const p = cam.position, l = Math.hypot(DOVE.x, DOVE.z) || 1, fx = DOVE.x / l, fz = DOVE.z / l, h = Math.atan2(fx, fz);
      if (Math.abs(t - t0) < 0.3 && Math.hypot(p.x - px, p.z - pz) < 14 && Math.abs(Math.sin((h - ph) / 2)) < 0.05) return; t0 = t; px = p.x; pz = p.z; ph = h;
      const lato = Math.tan(Math.min(1.35, Math.atan(Math.tan(cam.fov * PI / 360) * cam.aspect) + 0.24));
      for (const q of Q) { let n = 0; const A = q.im.array, C = q.ic?.array; for (const [m, c, x, z] of q.L) { const vx = x - p.x, vz = z - p.z, d = vx * vx + vz * vz; if (d > R * R) continue; if (d > 1200) { const f = vx * fx + vz * fz; if (f < -16 || Math.abs(vx * fz - vz * fx) > Math.max(0, f) * lato + 22) continue; } m.toArray(A, n * 16); if (C) c.toArray(C, n * 3); n++; }
        for (const a of [q.im, q.ic]) if (a && n) { a.clearUpdateRanges(); a.addUpdateRange(0, n * a.itemSize); a.needsUpdate = true; } for (const me of q.me) { me.count = n; me.visible = n > 0; } } },
    quante: () => Q.reduce((a, q) => a + q.me[0].count, 0) + '/' + Q.reduce((a, q) => a + q.L.length, 0) };
}

// two rows of houses, the second one taller, as if it stood on its hill: [x, z, turn, height, which palazzo]
export function corona({ lungo, cleared, parco, dentro, vicino }) {
  const F = [], r = i => (i * 0.61803) % 1; let n = 0;
  for (let s = 6; s < lungo; s += isMobile ? 21 : 18) for (const sd of [-1, 1]) {
    if (!cleared(s, sd) || sd > 0 && s < 215) continue; const pk = parco(s);
    for (const [d0, k] of pk ? [[113, 1.35], [142, 1.8]] : [[49, 1.05], [79, 1.5]]) { n++; const d = d0 + 9 * r(n), q = s + 7 * r(n * 3 + 1), p = worldAt(q, sd * d); if (vicino(p.x, p.z) < d0 - 3 || dentro(p.x, p.z) || F.some(o => Math.hypot(o[0] - p.x, o[1] - p.z) < 17)) continue; pathAt(q, tp); F.push([p.x, p.z, Math.atan2(Math.sin(tp.h) * sd, Math.cos(tp.h) * sd) + (r(n * 7) - 0.5) * 0.3, k * (0.92 + 0.3 * r(n * 5)), n % 5]); } }
  return F;
}
