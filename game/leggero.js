// Light stand-ins. A kart seen from behind while it runs is a couple of hundred pixels wide, but its model has three hundred thousand
// triangles, drawn again for its shadow and again for the ghost of the best time: that alone made phones stutter on every course.
// Here the points of a model are gathered on a fine grid: what is smaller than a pixel goes away, the rest looks the same.
import * as THREE from 'three';
import { cartoon } from './modelli.js';

const nuova = (nome, arr, n) => [nome, new THREE.BufferAttribute(new Float32Array(arr), n)];
// core: V = { p:[x,y,z..], n, c, uv, si, sw } plain arrays, I = indices → light geometry, or null if there is nothing to gain
function griglia(V, I, cella, conUv) {
  const n = V.p.length / 3; let x0 = 1e9, y0 = 1e9, z0 = 1e9, x1 = -1e9, y1 = -1e9; for (let i = 0; i < n; i++) { const x = V.p[i * 3], y = V.p[i * 3 + 1], z = V.p[i * 3 + 2]; if (x < x0) x0 = x; if (y < y0) y0 = y; if (z < z0) z0 = z; if (x > x1) x1 = x; if (y > y1) y1 = y; }
  const nx = Math.floor((x1 - x0) / cella) + 2, ny = Math.floor((y1 - y0) / cella) + 2, cel = new Map(), gr = new Map(), cp = [], cn = [], di = new Int32Array(n), dc = new Int32Array(n), an = [], ac = [], au = [], asi = [], asw = [], ak = [], ce = [], ax3 = [];
  for (let i = 0; i < n; i++) {
    const a = i * 3, k = Math.floor((V.p[a] - x0) / cella) + nx * (Math.floor((V.p[a + 1] - y0) / cella) + ny * Math.floor((V.p[a + 2] - z0) / cella)); let c = cel.get(k); if (c === undefined) { c = cn.length; cel.set(k, c); cn.push(0); cp.push(0, 0, 0); } dc[i] = c; cn[c]++; cp[c * 3] += V.p[a]; cp[c * 3 + 1] += V.p[a + 1]; cp[c * 3 + 2] += V.p[a + 2];
    // points of the same cell stay apart if they look different ways, or have another colour or another place on the picture
    const X = V.n[a], Y = V.n[a + 1], Z = V.n[a + 2], ax = Math.abs(X), ay = Math.abs(Y), az = Math.abs(Z); let q = ax > ay && ax > az ? (X > 0 ? 0 : 1) : ay > az ? (Y > 0 ? 2 : 3) : (Z > 0 ? 4 : 5);
    if (V.c) q = q * 64 + (Math.min(3, V.c[a] * 4 | 0) * 16 + Math.min(3, V.c[a + 1] * 4 | 0) * 4 + Math.min(3, V.c[a + 2] * 4 | 0)); if (V.x) q = q * 27 + Math.min(2, V.x[a] * 3 | 0) * 9 + Math.min(2, V.x[a + 1] * 3 | 0) * 3 + Math.min(2, V.x[a + 2] * 3 | 0); else if (conUv && V.uv) q = q * 1024 + ((V.uv[i * 2] * 24 | 0) & 31) * 32 + ((V.uv[i * 2 + 1] * 24 | 0) & 31);
    const kk = c * 400000 + q; let g = gr.get(kk); if (g === undefined) { g = ak.length; gr.set(kk, g); ak.push(0); ce.push(c); an.push(0, 0, 0); if (V.c) ac.push(0, 0, 0); if (V.uv) au.push(0, 0); if (V.x) ax3.push(V.x[a] * 255, V.x[a + 1] * 255, V.x[a + 2] * 255); if (V.si) { asi.push(V.si[i * 4], V.si[i * 4 + 1], V.si[i * 4 + 2], V.si[i * 4 + 3]); asw.push(V.sw[i * 4], V.sw[i * 4 + 1], V.sw[i * 4 + 2], V.sw[i * 4 + 3]); } }
    di[i] = g; ak[g]++; for (let j = 0; j < 3; j++) { an[g * 3 + j] += V.n[a + j]; if (V.c) ac[g * 3 + j] += V.c[a + j]; } if (V.uv) { au[g * 2] += V.uv[i * 2]; au[g * 2 + 1] += V.uv[i * 2 + 1]; }
  }
  const m = ak.length, ix = [], visti = new Set(); for (let t = 0; t < I.length; t += 3) { const a = I[t], b = I[t + 1], c = I[t + 2], A = dc[a], B = dc[b], D = dc[c]; if (A === B || B === D || A === D) continue; const s = A < B ? A < D ? A : D : B < D ? B : D, h = A > B ? A > D ? A : D : B > D ? B : D, k = (s * 262144 + (A + B + D - s - h)) * 262144 % 9007199254740881 + h; if (visti.has(k)) continue; visti.add(k); ix.push(di[a], di[b], di[c]); }
  const P = new Float32Array(m * 3); for (let g = 0; g < m; g++) { const c = ce[g], w = cn[c]; for (let j = 0; j < 3; j++) { P[g * 3 + j] = cp[c * 3 + j] / w; if (V.c) ac[g * 3 + j] /= ak[g]; } const l = Math.hypot(an[g * 3], an[g * 3 + 1], an[g * 3 + 2]) || 1; an[g * 3] /= l; an[g * 3 + 1] /= l; an[g * 3 + 2] /= l; if (V.uv) { au[g * 2] /= ak[g]; au[g * 2 + 1] /= ak[g]; } }
  const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.BufferAttribute(P, 3)); o.setAttribute(...nuova('normal', an, 3)); if (V.c) o.setAttribute(...nuova('color', ac, 3)); if (V.uv) o.setAttribute(...nuova('uv', au, 2)); if (V.x) o.setAttribute('aRMC', new THREE.BufferAttribute(new Uint8Array(ax3), 3, true)); if (V.si) { o.setAttribute('skinIndex', new THREE.BufferAttribute(new Uint16Array(asi), 4)); o.setAttribute(...nuova('skinWeight', asw, 4)); } o.setIndex(m > 65535 ? new THREE.BufferAttribute(new Uint32Array(ix), 1) : new THREE.BufferAttribute(new Uint16Array(ix), 1)); o.computeBoundingSphere(); return o;
}
const legge = (A, n) => { const o = new Float32Array(A.count * n), G = ['getX', 'getY', 'getZ', 'getW']; for (let i = 0; i < A.count; i++) for (let j = 0; j < n; j++) o[i * n + j] = A[G[j]](i); return o; };
const indici = g => g.index ? g.index.array : Uint32Array.from({ length: g.attributes.position.count }, (_, i) => i);
// the same mesh with fewer triangles: same materials, colours, pictures and bones
export function semplifica(g, cella, conUv = true, resta = 0.8) {
  const A = g.attributes; if (!A.position || !A.normal || g.morphAttributes.position) return g; const I = indici(g); if (I.length < 900) return g;
  const o = griglia({ p: legge(A.position, 3), n: legge(A.normal, 3), c: A.color && legge(A.color, 3), uv: A.uv && legge(A.uv, 2), x: A.aRMC && legge(A.aRMC, 3), si: A.skinIndex && legge(A.skinIndex, 4), sw: A.skinWeight && legge(A.skinWeight, 4) }, I, cella, conUv);
  if (o.index.count > I.length * resta) return g; for (const k in A) if (!o.attributes[k]) return g; return o; // an attribute it does not know: better leave it alone
}
// a picture as one colour
const medie = new Map(); function media(t) { if (medie.has(t)) return medie.get(t); let c = new THREE.Color(0.62, 0.62, 0.62); if (!t.image || t.image.data || !t.image.width) return c; try { const k = document.createElement('canvas'); k.width = k.height = 4; const x = k.getContext('2d'); x.drawImage(t.image, 0, 0, 4, 4); const d = x.getImageData(0, 0, 4, 4).data; let r = 0, g = 0, b = 0, a = 0; for (let i = 0; i < 64; i += 4) { r += d[i] * d[i + 3]; g += d[i + 1] * d[i + 3]; b += d[i + 2] * d[i + 3]; a += d[i + 3]; } if (a) c = new THREE.Color(r / a / 255, g / a / 255, b / a / 255).convertSRGBToLinear(); } catch (e) { } medie.set(t, c); return c; }
// everything that is visible in a group, in one single light mesh (in the coordinates of the group); salta(o): what to leave out
export function sagoma(root, cella, { colori = true, salta = null } = {}) {
  root.updateWorldMatrix(true, true); const inv = root.matrixWorld.clone().invert(), M = new THREE.Matrix4(), N3 = new THREE.Matrix3(), v = new THREE.Vector3(), V = { p: [], n: [], c: colori ? [] : null }, I = [];
  const giro = o => { if (!o.visible || salta && salta(o)) return; const m = Array.isArray(o.material) ? o.material[0] : o.material, g = o.geometry;
    if (o.isMesh && !o.isInstancedMesh && m && m.visible !== false && !(m.transparent && m.opacity < 0.7) && !(m.transmission > 0.3) && g.attributes.normal) {
      const A = g.attributes, b = V.p.length / 3, n = A.position.count; M.multiplyMatrices(inv, o.matrixWorld); N3.getNormalMatrix(M); const col = colori ? m.map ? media(m.map).clone().multiply(m.color || new THREE.Color(1, 1, 1)) : (m.color || new THREE.Color(0.8, 0.8, 0.8)).clone() : null; if (col && m.emissive && m.emissiveIntensity) col.add(m.emissive.clone().multiplyScalar(0.35 * Math.min(1.5, m.emissiveIntensity)));
      for (let i = 0; i < n; i++) { if (o.isSkinnedMesh) { o.getVertexPosition(i, v); v.applyMatrix4(M); } else v.fromBufferAttribute(A.position, i).applyMatrix4(M); V.p.push(v.x, v.y, v.z); v.fromBufferAttribute(A.normal, i).applyMatrix3(N3).normalize(); V.n.push(v.x, v.y, v.z); if (colori) { const k = m.vertexColors && A.color; V.c.push(Math.min(1, col.r * (k ? A.color.getX(i) : 1)), Math.min(1, col.g * (k ? A.color.getY(i) : 1)), Math.min(1, col.b * (k ? A.color.getZ(i) : 1))); } }
      const ii = indici(g), giu = M.determinant() < 0; for (let i = 0; i < ii.length; i += 3) I.push(b + ii[i], b + ii[i + (giu ? 2 : 1)], b + ii[i + (giu ? 1 : 2)]); }
    for (const f of o.children) giro(f); };
  const vis = root.visible; root.visible = true; for (const f of root.children) giro(f); root.visible = vis; return griglia(V, I, cella, false);
}
// every still mesh of a group that shares a material with another becomes one mesh with it (parts: the moving parts, left where they are)
export function fondi(root, parti = []) {
  root.updateWorldMatrix(true, true); const M = new Map(), inv = root.matrixWorld.clone().invert(), m4 = new THREE.Matrix4(); const giro = o => { for (const f of [...o.children]) { if (parti.includes(f)) continue; if (f.isMesh && !f.isInstancedMesh && !f.isSkinnedMesh && !f.children.length && !Array.isArray(f.material)) { const k = f.material.uuid + Object.keys(f.geometry.attributes).sort() + (f.castShadow ? 1 : 0) + f.renderOrder; (M.get(k) || M.set(k, []).get(k)).push(f); } giro(f); } }; giro(root);
  for (const L of M.values()) { if (L.length < 2) continue; let n = 0, k = 0; const G = new THREE.BufferGeometry(), A0 = L[0].geometry.attributes; for (const o of L) { n += o.geometry.attributes.position.count; k += indici(o.geometry).length; } const I = n > 65535 ? new Uint32Array(k) : new Uint16Array(k), O = {}; for (const a in A0) O[a] = new THREE.BufferAttribute(new A0[a].array.constructor(n * A0[a].itemSize), A0[a].itemSize, A0[a].normalized); let v = 0, i = 0;
    for (const o of L) { const g = o.geometry, ix = indici(g); m4.multiplyMatrices(inv, o.matrixWorld); for (const a in O) { const q = g.attributes[a], z = O[a].itemSize; if (a === 'position' || a === 'normal') { const w = q.clone(); if (a === 'position') w.applyMatrix4(m4); else w.applyNormalMatrix(new THREE.Matrix3().getNormalMatrix(m4)); O[a].array.set(w.array, v * z); } else O[a].array.set(q.array, v * z); } const giu = m4.determinant() < 0; for (let t = 0; t < ix.length; t += 3) { I[i++] = ix[t] + v; I[i++] = ix[t + (giu ? 2 : 1)] + v; I[i++] = ix[t + (giu ? 1 : 2)] + v; } v += g.attributes.position.count; }
    for (const a in O) G.setAttribute(a, O[a]); G.setIndex(new THREE.BufferAttribute(I, 1)); G.computeBoundingSphere(); const m = new THREE.Mesh(G, L[0].material); m.castShadow = L[0].castShadow; m.receiveShadow = L[0].receiveShadow; m.renderOrder = L[0].renderOrder; m.userData.keep = true; for (const o of L) o.removeFromParent(); root.add(m); } return root;
}
// the ghost: only its edges shine, like glass; close to the eye it fades, or it would cover the road
export const fantasmaM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, vertexShader: 'varying vec3 vN, vV; void main(){ vec4 m=modelViewMatrix*vec4(position,1.); vN=normalMatrix*normal; vV=-m.xyz; gl_Position=projectionMatrix*m; }', fragmentShader: 'varying vec3 vN, vV; void main(){ float r=1.-abs(dot(normalize(vN),normalize(vV))); gl_FragColor=vec4(.62,.90,1.,(.10+.55*r*r)*smoothstep(8.5,17.,length(vV)));\n#include <colorspace_fragment>\n}' });
// a mesh that is not seen but casts a shadow
export const ombraM = new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false, side: THREE.DoubleSide });
export const lontanoM = cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.45 }), 0.13, 0.4);
// a model with a few moving parts, in one light mesh for each of them. Answers the switch: f(true) light, f(false) as it was
const snelloM = cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.55, side: THREE.DoubleSide }), 0.13, 0.4);
export function snella(root, parti, cella, ombra = false, tieni = null) { // tieni(o): a piece that stays as it is (what shines)
  root.updateWorldMatrix(true, true); const P = [root, ...parti.filter(Boolean)], prima = [], dopo = [], v = new THREE.Vector3(); root.traverse(o => { if ((o.isMesh || o.isSprite) && o.visible && !(tieni && tieni(o))) prima.push(o); });
  for (const g of P) { const q = sagoma(g, cella / (g.getWorldScale(v).x || 1), { salta: o => P.includes(o) || tieni && o.isMesh && tieni(o) }); if (!q.index.count) { q.dispose(); continue; } const m = new THREE.Mesh(q, snelloM); m.visible = false; m.castShadow = ombra && g === root; m.userData.keep = true; dopo.push([g, m]); } for (const [g, m] of dopo) g.add(m);
  let su = false; return on => { if (on === su) return; su = on; for (const o of prima) o.visible = !on; for (const [, m] of dopo) m.visible = on; };
}
export const brilla = o => { const m = Array.isArray(o.material) ? o.material[0] : o.material; return m.transparent || m.isMeshBasicMaterial || m.isShaderMaterial || m.emissive && m.emissiveIntensity * Math.max(m.emissive.r, m.emissive.g, m.emissive.b) > 0.12; };
