// Models made in Blender (blend/script/modelli.py -> modelli/<id>.js): karts, cockatiels, hang gliders, Rome.
// A model is a handful of merged meshes, one per material, plus the parts that move (wheels, wings, planets) with their pivot.
import * as THREE from 'three';
import { isMobile } from './core.js';
import PACCHI from './modelli/pacchi.js'; import { segui, testo } from './rete.js';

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
function geoOf(gr, vi) { if (!vi) return gr.geo; if (!gr.byVar[vi]) { const G = gr.byVar[vi] = new THREE.BufferGeometry(); for (const k of ['position', 'normal', 'aRMC']) if (gr.geo.attributes[k]) G.setAttribute(k, gr.geo.attributes[k]); G.setAttribute('color', gr.cols[vi]); G.setIndex(gr.geo.index); G.boundingSphere = gr.geo.boundingSphere; } return gr.byVar[vi]; }

// ---------- materials: glossy cartoon, with a little light of their own in the shade and a soft bright rim ----------
export const sparkU = { value: 0 }; // time for the glitter
const cache = {};
export function cartoon(m, own = 0.12, rim = 0.4) {
  const u = { value: new THREE.Vector2(own, rim) }; // (numbers the program reads: one program for every model, however much light of its own it has)
  m.onBeforeCompile = sh => { sh.uniforms.uVer = u; sh.fragmentShader = 'uniform vec2 uVer;\n' + sh.fragmentShader.replace('#include <opaque_fragment>', `float rimK = pow(1.0 - clamp(dot(normal, normalize(vViewPosition)), 0.0, 1.0), 2.8);
  outgoingLight += diffuseColor.rgb * uVer.x + (diffuseColor.rgb * 0.75 + 0.1) * uVer.y * rimK;
#include <opaque_fragment>`); };
  m.customProgramCacheKey = () => 'cartoon'; return m;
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
  if (g.u) return unitoM();
  const key = [g.k, g.r, g.m, g.c, g.e, g.a].join('_'); if (cache[key]) return cache[key];
  const o = { vertexColors: true, roughness: Math.max(0.12, g.r), metalness: g.m > 0.5 ? 0.85 : g.m }; let m;
  if (g.a < 0.98) { m = new THREE.MeshPhysicalMaterial({ ...o, transparent: true, opacity: g.a, depthWrite: false, side: THREE.DoubleSide }); }
  else if (g.e > 0) m = new THREE.MeshStandardMaterial({ ...o, emissive: 0xffffff, emissiveIntensity: 0 });
  else m = g.c ? new THREE.MeshPhysicalMaterial({ ...o, clearcoat: 0.8, clearcoatRoughness: 0.08 }) : new THREE.MeshStandardMaterial(o);
  if (g.k === 'brilla') glitter(m); else cartoon(m, g.e > 0 ? 0.55 * g.e : g.m > 0.5 ? 0.08 : 0.13, g.a < 0.98 ? 0.2 : 0.4);
  m.userData.shared = true; return cache[key] = m;
}

// ---------- one piece instead of ten ----------
// Every surface of a model (rubber, chrome, feathers...) used to be a mesh of its own, drawn on its own: hundreds of them on the screen kept the
// processor of a phone busy. The plain surfaces of a part become one mesh: how rough, metallic and varnished each point is travels with the point.
const unitoM = (() => { let m = null; return () => { if (m) return m; const o = { vertexColors: true, roughness: 1, metalness: 1 }; m = isMobile ? new THREE.MeshStandardMaterial(o) : new THREE.MeshPhysicalMaterial({ ...o, clearcoat: 0.8, clearcoatRoughness: 0.08 }); m.onBeforeCompile = sh => unisci(sh); m.customProgramCacheKey = () => 'unito'; m.userData.shared = true; return m; }; })();
export function unisci(sh, own = '0.13', ownM = '0.08', rim = '(diffuseColor.rgb * 0.75 + 0.1) * 0.40', p = '2.8') {
  sh.vertexShader = 'attribute vec3 aRMC; varying vec3 vRMC;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vRMC = aRMC;');
  sh.fragmentShader = 'varying vec3 vRMC;\n' + sh.fragmentShader.replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n roughnessFactor *= vRMC.x;').replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\n metalnessFactor *= vRMC.y;')
    .replace('#include <lights_physical_fragment>', THREE.ShaderChunk.lights_physical_fragment.replace('material.clearcoat = clearcoat;', 'material.clearcoat = clearcoat * vRMC.z;'))
    .replace('#include <opaque_fragment>', `float rimK = pow(1.0 - clamp(dot(normal, normalize(vViewPosition)), 0.0, 1.0), ${p});
  outgoingLight += diffuseColor.rgb * mix(${own}, ${ownM}, step(0.5, vRMC.y)) + ${rim} * rimK;
#include <opaque_fragment>`);
}
const SPECIALI = new Set(['vernice', 'veste', 'brilla', 'tinta']); // pieces that other code recolours by name
export function compatta(d, pelle = false) { // pelle: the rough surfaces stay apart from the glossy ones, because they are dressed with hide or rock
  const M = new Map(), out = []; for (const gr of d.groups) { const g = gr.g; if (g.a < 0.98 || g.e > 0 || SPECIALI.has(g.k)) { out.push(gr); continue; } const id = (gr.part || '') + (pelle ? g.r > 0.55 ? '|r' : '|l' : ''); if (M.has(id)) M.get(id).push(gr); else { const L = [gr]; M.set(id, L); out.push(L); } }
  d.groups = out.map(L => { if (!Array.isArray(L)) return L; let n = 0, k = 0, r = 0; const ixDi = g => g.index ? g.index.array : Uint32Array.from({ length: g.attributes.position.count }, (_, i) => i); for (const { geo, g } of L) { const q = ixDi(geo).length; n += geo.attributes.position.count; k += q; r += g.r * q; }
    const P = new Float32Array(n * 3), N = new Float32Array(n * 3), S = new Uint8Array(n * 3), I = n > 65535 ? new Uint32Array(k) : new Uint16Array(k), cols = L[0].cols.map(() => new Float32Array(n * 3)); let v = 0, i = 0;
    for (const { geo, g, cols: K } of L) { const c = geo.attributes.position.count; P.set(geo.attributes.position.array, v * 3); N.set(geo.attributes.normal.array, v * 3); K.forEach((q, j) => cols[j].set(q.array, v * 3)); const a = [Math.max(0.12, isMobile && g.c ? Math.min(g.r, 0.24) : g.r) * 255, (g.m > 0.5 ? 0.85 : g.m) * 255, g.c ? 255 : 0]; for (let j = 0; j < c; j++) S.set(a, (v + j) * 3); for (const x of ixDi(geo)) I[i++] = x + v; v += c; }
    const G = new THREE.BufferGeometry(), C = cols.map(q => new THREE.BufferAttribute(q, 3)); G.setAttribute('position', new THREE.BufferAttribute(P, 3)); G.setAttribute('normal', new THREE.BufferAttribute(N, 3)); G.setAttribute('color', C[0]); G.setAttribute('aRMC', new THREE.BufferAttribute(S, 3, true)); G.setIndex(new THREE.BufferAttribute(I, 1)); G.computeBoundingSphere();
    return { part: L[0].part, k: '', g: { k: '', r: r / k, m: 0, c: 0, e: 0, a: 1, u: 1 }, geo: G, cols: C, byVar: {} }; }); return d;
}

// ---------- building ----------
// a THREE.Group with userData.parts = { name: Group }. mats: { tinta: material } replaces the special materials
export function build(data, { variant = '', mats = {}, shadow = true } = {}) {
  const g = new THREE.Group(), parts = {}, vi = variant ? data.var.indexOf(variant) + 1 : 0;
  for (const gr of data.groups) { let par = g; if (gr.part) { par = parts[gr.part]; if (!par) { par = parts[gr.part] = new THREE.Group(); par.position.set(...(data.piv[gr.part] || [0, 0, 0])); g.add(par); } }
    const m = new THREE.Mesh(geoOf(gr, vi), mats[gr.k] || materialOf(gr.g)); m.castShadow = shadow && gr.g.a > 0.98 && !(gr.g.e > 0); m.receiveShadow = true; if (gr.g.a < 0.98) m.renderOrder = 3; m.userData.keep = true; m.userData.k = gr.k; m.userData.g = gr.g; par.add(m); }
  g.userData.parts = parts; return g;
}
const loading = {}, dove = {}, aperti = {}; for (const k in PACCHI) for (const id of PACCHI[k].split(' ')) dove[id] = k;
// Most models travel in packs (art/pacchi.py), one per line. A line is read when its model is built, and the pack is forgotten when all of them have been.
const arriva = (k, prove = 2) => fetch(new URL('./modelli/pacco_' + k + '.json', import.meta.url)).then(r => { if (!r.ok) throw new Error('pacco ' + k + ' ' + r.status); return testo(r, 'modelli/pacco_' + k + '.json'); }).catch(e => { if (!prove) throw e; return new Promise(r => setTimeout(r, 700)).then(() => arriva(k, prove - 1)); }); // on a weak line it tries again
const pacco = k => aperti[k] ||= arriva(k).then(t => { const L = {}; for (const q of t.split(/\r?\n/)) { const i = q.indexOf('":'); if (i > 0) L[q.slice(1, i)] = q; } return L; }).catch(e => { delete aperti[k]; throw e; });
const leggi = id => { const k = dove[id]; return k ? pacco(k).then(L => () => { const q = L[id]; delete L[id]; if (!Object.keys(L).length) delete aperti[k]; return JSON.parse(q.slice(id.length + 3, q.endsWith(',') ? -1 : undefined)); }) : import('./modelli/' + id + '.js').then(m => () => m.default); };
// one model after the other, with a breath in between: forty of them that arrive together must not stop the picture
const respiro = () => new Promise(r => { const c = new MessageChannel(); c.port1.onmessage = () => { c.port1.close(); r(); }; c.port2.postMessage(0); });
let fila = Promise.resolve(); const inFila = f => { const p = fila.then(respiro).then(f); fila = p.catch(() => {}); return p; };
export const soloFile = id => dove[id] ? pacco(dove[id]) : import('./modelli/' + id + '.js'); // only the file, ahead of time (the workshop): nobody waits for it
// loads a model once; answers the decoded data (throws when the file is missing)
const PILOTI = /^(?:kart|deltaplano|vagone)_|^(?:mirtilla|biscotto)$/; // whoever drives, and what they drive: every start waits for them (rete.js)
export const loadModel = id => loading[id] ||= (p => PILOTI.test(id) ? segui(p) : p)(leggi(id).then(dati => inFila(() => { const d = decode(dati()); return /^(roma|isola|kart)_|^artico_berg|^camb_|^dune_(?:testa|lamina)|^gio_(?:fritto|padella)|^pasta_(?!nonna|sgabello|stendino|ortolano|fioraia)/.test(id) ? d : compatta(d, id.startsWith('ori_')); })).catch(e => { delete loading[id]; throw e; }));
