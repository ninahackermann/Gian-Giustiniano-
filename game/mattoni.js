// Small tools shared by the things built out of simple shapes (the lorries, the crane and the platforms of the city): each piece is
// [geometry, matrix, colour, light], unisci() joins them in one geometry with the attribute aE (the light, or the kind of surface).
import * as THREE from 'three';
export const PI = Math.PI, V = (x, y, z) => new THREE.Vector3(x, y, z);
export const mx = (x, y, z, sx = 1, sy = 1, sz = 1, rx = 0, ry = 0, rz = 0) => new THREE.Matrix4().compose(V(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), V(sx, sy, sz));
export const cubo = new THREE.BoxGeometry(1, 1, 1), tubo = new THREE.CylinderGeometry(1, 1, 1, 14), filo = new THREE.CylinderGeometry(1, 1, 1, 5, 1, true), palla = new THREE.SphereGeometry(1, 12, 8), ruota = new THREE.CylinderGeometry(1, 1, 1, 22).rotateZ(PI / 2);
export function unisci(L) { const p = [], n = [], c = [], e = [], k = new THREE.Color(); for (const [g0, m, col, l = 0] of L) { const g = (g0.index ? g0.toNonIndexed() : g0.clone()).applyMatrix4(m), N = g.attributes.position.count; k.set(col); const P = g.attributes.position.array, Q = g.attributes.normal.array; for (let i = 0; i < P.length; i++) { p.push(P[i]); n.push(Q[i]); } for (let i = 0; i < N; i++) { c.push(k.r, k.g, k.b); e.push(l); } }
  const g = new THREE.BufferGeometry(); for (const [a, v, d] of [['position', p, 3], ['normal', n, 3], ['color', c, 3], ['aE', e, 1]]) g.setAttribute(a, new THREE.Float32BufferAttribute(v, d)); return g; }
// a bar from a to b
export const barra = (a, b, r, col, l = 0, geo = tubo) => { const d = b.clone().sub(a), q = new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), d.clone().normalize()); return [geo, new THREE.Matrix4().compose(a.clone().add(b).multiplyScalar(0.5), q, V(r, d.length(), r)), col, l]; };
// a lattice beam from a to b, as wide as w: four long bars and the crossed ones
export function traliccio(a, b, w, passo, r, col) { const L = [], d = b.clone().sub(a), l = d.length(), n = Math.max(1, Math.round(l / passo)), z = d.clone().normalize(), x = Math.abs(z.y) > 0.9 ? V(1, 0, 0) : V(0, 1, 0).cross(z).normalize(), y = z.clone().cross(x).normalize(), at = (t, i) => a.clone().addScaledVector(d, t).addScaledVector(x, (i === 0 || i === 3 ? -1 : 1) * w / 2).addScaledVector(y, (i < 2 ? -1 : 1) * w / 2);
  for (let i = 0; i < 4; i++) { L.push(barra(at(0, i), at(1, i), r, col, 0, filo)); for (let k = 0; k < n; k++) { const j = (i + 1) % 4; L.push(barra(at(k / n, k % 2 ? i : j), at((k + 1) / n, k % 2 ? j : i), r * 0.6, col, 0, filo)); } } return L; }
