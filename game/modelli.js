// Models made in Blender (blend/script/modelli.py -> modelli/<id>.js): karts, cockatiels, hang gliders, Rome.
// A model is a handful of merged meshes, one per material, plus the parts that move (wheels, wings, planets) with their pivot.
import * as THREE from 'three';

const lin = new Float32Array(256); for (let i = 0; i < 256; i++) { const c = i / 255; lin[i] = c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }
// unpacks the module into { groups: [{ part, k, geo, mat }], piv, variants }
export function decode(d) {
  const raw = atob(d.bin), u8 = new Uint8Array(raw.length); for (let i = 0; i < raw.length; i++) u8[i] = raw.charCodeAt(i);
  const n = d.nv, nc = 1 + d.var.length; let o = 0; const take = (T, k) => { const a = new T(u8.buffer, o, k); o += a.byteLength; return a; };
  const q = take(Uint16Array, n * 3), ix = take(Uint16Array, d.ni), nr = take(Int8Array, n * 3), co = take(Uint8Array, n * 3 * nc);
  const groups = d.groups.map(g => { const [v0, vn] = g.v, G = new THREE.BufferGeometry(), P = new Float32Array(vn * 3), cols = [];
    for (let i = 0; i < vn * 3; i++) { const a = i % 3; P[i] = d.min[a] + (d.max[a] - d.min[a]) * q[v0 * 3 + i] / 65535; }
    for (let v = 0; v < nc; v++) { const K = new Float32Array(vn * 3); for (let i = 0; i < vn; i++) for (let a = 0; a < 3; a++) K[i * 3 + a] = lin[co[(v0 + i) * 3 * nc + v * 3 + a]]; cols.push(new THREE.BufferAttribute(K, 3)); }
    const N = new Float32Array(vn * 3); for (let i = 0; i < vn * 3; i++) N[i] = nr[v0 * 3 + i] / 127;
    G.setAttribute('position', new THREE.BufferAttribute(P, 3)); G.setAttribute('normal', new THREE.BufferAttribute(N, 3)); G.setAttribute('color', cols[0]);
    G.setIndex(new THREE.BufferAttribute(ix.slice(g.s, g.s + g.n), 1)); G.computeBoundingSphere();
    return { part: g.p, k: g.k, g, geo: G, cols, byVar: {} }; });
  return { id: d.id, piv: d.piv, var: d.var, groups };
}
// geometry of a group in one of its colour variants (positions are shared)
function geoOf(gr, vi) { if (!vi) return gr.geo; if (!gr.byVar[vi]) { const G = gr.byVar[vi] = new THREE.BufferGeometry(); for (const k of ['position', 'normal']) G.setAttribute(k, gr.geo.attributes[k]); G.setAttribute('color', gr.cols[vi]); G.setIndex(gr.geo.index); G.boundingSphere = gr.geo.boundingSphere; } return gr.byVar[vi]; }

// ---------- materials: glossy cartoon, with a little light of their own in the shade and a soft bright rim ----------
export const sparkU = { value: 0 }; // time for the glitter
const cache = {};
export function cartoon(m, own = 0.12, rim = 0.4) {
  m.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>', `float rimK = pow(1.0 - clamp(dot(normal, normalize(vViewPosition)), 0.0, 1.0), 2.8);
  outgoingLight += diffuseColor.rgb * ${own.toFixed(2)} + (diffuseColor.rgb * 0.75 + 0.1) * ${rim.toFixed(2)} * rimK;
#include <opaque_fragment>`); };
  m.customProgramCacheKey = () => 'cartoon' + own + rim; return m;
}
// glitter: every tiny cell of the surface is a flake with its own tilt; it flashes when it catches the light, and the flashes
// travel over the body as the kart turns and as time passes
export function glitter(m) {
  m.onBeforeCompile = sh => { sh.uniforms.sparkT = sparkU;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vFl;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvFl = position;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vFl; uniform float sparkT;
vec3 flakeH(vec3 p) { p = fract(p * vec3(0.1031, 0.1030, 0.0973)); p += dot(p, p.yxz + 33.33); return fract((p.xxy + p.yxx) * p.zyx); }
vec3 flakes(vec3 pos, float size, vec3 nrm, vec3 view, float lim) { vec3 c = floor(pos * size), h = flakeH(c + 31.0), f = fract(pos * size) - 0.5 - (h - 0.5) * 0.5;
  float d = smoothstep(0.42, 0.18, length(f)); vec3 fn = normalize(nrm + (h - 0.5) * 1.1);
  float tw = sin(sparkT * (2.0 + 5.0 * h.x) + h.y * 40.0 + dot(view, h * 30.0)); float s = pow(max(0.0, tw), 14.0) * smoothstep(0.15, 0.75, dot(fn, view));
  vec3 hue = 0.62 + 0.38 * cos(6.2831 * (h.z + vec3(0.0, 0.33, 0.67))); return hue * d * (0.16 * h.y + s * lim); }`)
      .replace('#include <opaque_fragment>', `vec3 vv = normalize(vViewPosition); float farK = smoothstep(26.0, 6.0, length(vViewPosition));
  outgoingLight += diffuseColor.rgb * 0.14 + (flakes(vFl, 34.0, normal, vv, 2.6) + flakes(vFl + 7.3, 62.0, normal, vv, 1.7) * 0.8) * farK + diffuseColor.rgb * 0.5 * pow(1.0 - clamp(dot(normal, vv), 0.0, 1.0), 2.5);
#include <opaque_fragment>`); };
  m.customProgramCacheKey = () => 'glitter'; return m;
}
export function materialOf(g) {
  const key = [g.k, g.r, g.m, g.c, g.e, g.a].join('_'); if (cache[key]) return cache[key];
  const o = { vertexColors: true, roughness: Math.max(0.12, g.r), metalness: g.m > 0.5 ? 0.85 : g.m }; let m;
  if (g.a < 0.98) { m = new THREE.MeshPhysicalMaterial({ ...o, transparent: true, opacity: g.a, depthWrite: false, side: THREE.DoubleSide }); }
  else if (g.e > 0) m = new THREE.MeshStandardMaterial({ ...o, emissive: 0xffffff, emissiveIntensity: 0 });
  else m = g.c ? new THREE.MeshPhysicalMaterial({ ...o, clearcoat: 0.8, clearcoatRoughness: 0.08 }) : new THREE.MeshStandardMaterial(o);
  if (g.k === 'brilla') glitter(m); else cartoon(m, g.e > 0 ? 0.55 * g.e : g.m > 0.5 ? 0.08 : 0.13, g.a < 0.98 ? 0.2 : 0.4);
  m.userData.shared = true; return cache[key] = m;
}

// ---------- building ----------
// a THREE.Group with userData.parts = { name: Group }. mats: { tinta: material } replaces the special materials
export function build(data, { variant = '', mats = {}, shadow = true } = {}) {
  const g = new THREE.Group(), parts = {}, vi = variant ? data.var.indexOf(variant) + 1 : 0;
  for (const gr of data.groups) { let par = g; if (gr.part) { par = parts[gr.part]; if (!par) { par = parts[gr.part] = new THREE.Group(); par.position.set(...(data.piv[gr.part] || [0, 0, 0])); g.add(par); } }
    const m = new THREE.Mesh(geoOf(gr, vi), mats[gr.k] || materialOf(gr.g)); m.castShadow = shadow && gr.g.a > 0.98 && !(gr.g.e > 0); m.receiveShadow = true; if (gr.g.a < 0.98) m.renderOrder = 3; m.userData.keep = true; m.userData.k = gr.k; m.userData.g = gr.g; par.add(m); }
  g.userData.parts = parts; return g;
}
const loading = {};
// loads modelli/<id>.js once; answers the decoded data (throws when the file is missing)
export const loadModel = id => loading[id] ||= import('./modelli/' + id + '.js').then(m => decode(m.default)).catch(e => { delete loading[id]; throw e; });
