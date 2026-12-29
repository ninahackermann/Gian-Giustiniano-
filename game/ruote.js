// Real wheel wells: the body of a kart never passes through its wheels, not even while they steer or the body leans.
// The design is not touched elsewhere: only the skin inside the space of a wheel is folded back around it.
// Below the hub it is cut level: pushed along the circle, the belly of a wide car would hang under it as thin threads.
import * as THREE from 'three';
export const STEER_MAX = 0.3, LEAN_MAX = 0.035;
export const wheelPos = (piv, front) => [piv[0], piv[1] * 1.08 + 0.03, front ? 1.4 : -1.38];
export function carveWells(d) {
  if (d.wells) return d; d.wells = true; const W = [];
  for (const [n, front] of [['ruota_ant_L', true], ['ruota_post_L', false]]) { const piv = d.piv[n]; if (!piv) continue; let R = 0, hw = 0;
    for (const g of d.groups) if (g.part === n) { const p = g.geo.attributes.position; for (let i = 0; i < p.count; i++) { R = Math.max(R, Math.hypot(p.getY(i), p.getZ(i))); hw = Math.max(hw, -p.getX(i)); } }
    const [x, y, z] = wheelPos(piv, front); W.push({ y, z, R: R + 0.072, x: x - hw - (front ? R * Math.sin(STEER_MAX) * 0.95 : 0) - 0.055 }); }
  const open = ['kart_freccia', 'kart_cocco'].includes(d.id); // open wheels: their suspension arms do reach the hubs
  if (open) return d;
  for (const gr of d.groups) { if (gr.part) continue; const G = gr.geo, P = G.attributes.position, N = G.attributes.normal, K = G.attributes.color, ix = G.index; let touched = false;
    const near = (a, b, c) => W.some(w => { const M = (f, x) => Math[f](x(a), x(b), x(c)); return M('max', v => Math.abs(v[0])) > w.x && M('max', v => v[1]) > w.y - w.R && M('min', v => v[1]) < w.y + w.R && M('max', v => v[2]) > w.z - w.R && M('min', v => v[2]) < w.z + w.R; });
    const p = [], n = [], c = [], get = i => [P.getX(i), P.getY(i), P.getZ(i), N.getX(i), N.getY(i), N.getZ(i), K.getX(i), K.getY(i), K.getZ(i)], mid = (a, b) => a.map((v, i) => (v + b[i]) / 2), len = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
    const fold = v => { for (const w of W) { const dy = v[1] - w.y, dz = v[2] - w.z, q = Math.hypot(dy, dz), ax = Math.abs(v[0]); if (q >= w.R || ax <= w.x) continue; const o = v.slice(); if (w.R - q < (ax - w.x) * 1.15 && q > 0.02) { if (dy < 0) o[2] = w.z + (dz < 0 ? -1 : 1) * Math.sqrt(w.R * w.R - dy * dy); else { o[1] = w.y + dy / q * w.R; o[2] = w.z + dz / q * w.R; } } else o[0] = Math.sign(v[0]) * w.x; return o; } return v; };
    const inside = (a, b, e) => W.some(w => { const x = (Math.abs(a[0]) + Math.abs(b[0]) + Math.abs(e[0])) / 3, y = (a[1] + b[1] + e[1]) / 3, z = (a[2] + b[2] + e[2]) / 3; return x > w.x + 0.012 && Math.hypot(y - w.y, z - w.z) < w.R - 0.012; });
    const out = (a, b, e) => { for (const v of [a, b, e]) { p.push(v[0], v[1], v[2]); n.push(v[3], v[4], v[5]); c.push(v[6], v[7], v[8]); } };
    const cut = (a, b, e, k) => { if (!near(a, b, e)) return out(a, b, e); const l0 = len(a, b), l1 = len(b, e), l2 = len(e, a), m = Math.max(l0, l1, l2); touched = true;
      if (m > 0.035 && k < 12) { if (m === l0) { const q = mid(a, b); cut(a, q, e, k + 1); cut(q, b, e, k + 1); } else if (m === l1) { const q = mid(b, e); cut(a, b, q, k + 1); cut(a, q, e, k + 1); } else { const q = mid(e, a); cut(a, b, q, k + 1); cut(q, b, e, k + 1); } return; }
      const A = fold(a), B = fold(b), E = fold(e); if (!inside(A, B, E)) out(A, B, E); };
    for (let i = 0; i < ix.count; i += 3) cut(get(ix.getX(i)), get(ix.getX(i + 1)), get(ix.getX(i + 2)), 0);
    if (!touched) continue; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); const col = new THREE.Float32BufferAttribute(c, 3); g.setAttribute('color', col); g.computeBoundingSphere(); gr.geo = g; gr.cols = [col]; gr.byVar = {}; }
  // a dark lining behind each wheel, so nothing can be seen through the well
  { const p = [], n = [], c = [], N = 22; for (const w of W) for (const sd of [1, -1]) for (let i = 0; i < N; i++) { const a0 = -0.35 + i / N * (Math.PI + 0.7), a1 = -0.35 + (i + 1) / N * (Math.PI + 0.7), q = w.R + 0.004, V = (x, a, r) => [sd * x, w.y + Math.sin(a) * r, w.z + Math.cos(a) * r], A = V(w.x - 0.004, a0, q), B = V(w.x - 0.004, a1, q), A2 = V(w.x + 0.1, a0, q), B2 = V(w.x + 0.1, a1, q), O = [sd * (w.x - 0.004), w.y, w.z];
      for (const t of [[O, A, B], [A, A2, B], [B, A2, B2]]) for (const T of [t, [t[0], t[2], t[1]]]) for (const v of T) { p.push(...v); n.push(sd, 0, 0); c.push(0.008, 0.008, 0.01); } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); const col = new THREE.Float32BufferAttribute(c, 3); g.setAttribute('color', col); g.computeBoundingSphere(); d.groups.push({ part: '', k: '', g: { k: '', r: 0.9, m: 0, c: 0, e: 0, a: 1, p: '' }, geo: g, cols: [col], byVar: {} }); }
  return d;
}
// how much of the skin is still inside a wheel at a given steering angle (used by the checks): number of vertices
export function clash(d, steer, lean = 0) { let k = 0; const L = {}; for (const [n, front] of [['ruota_ant_L', true], ['ruota_post_L', false]]) { const [wx, wy, wz] = wheelPos(d.piv[n], front), a = front ? steer : 0; let R = 0, lo = 9, hi = -9; for (const g of d.groups) if (g.part === n) { const p = g.geo.attributes.position; for (let i = 0; i < p.count; i++) { R = Math.max(R, Math.hypot(p.getY(i), p.getZ(i))); lo = Math.min(lo, p.getX(i)); hi = Math.max(hi, p.getX(i)); } }
    for (const g of d.groups) if (!g.part) { const p = g.geo.attributes.position; for (let i = 0; i < p.count; i++) { const X = p.getX(i) * Math.cos(lean) - p.getY(i) * Math.sin(lean), Y = p.getX(i) * Math.sin(lean) + p.getY(i) * Math.cos(lean), s = Math.sign(X), x = X * s - wx, z = p.getZ(i) - wz, sa = a * s, lx = x * Math.cos(sa) - z * Math.sin(sa), lz = x * Math.sin(sa) + z * Math.cos(sa); if (lx > lo + 0.005 && lx < hi - 0.005 && Math.hypot(Y - wy, lz) < R - 0.01) k++; } } } return k; }
