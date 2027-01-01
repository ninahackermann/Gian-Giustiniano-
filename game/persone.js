// The people of the dinner with a mystery (course "villa"): the Count (on his feet, and asleep with his cheek on the pudding), the butler, the cook, the singer, the magician, the captain, the painter
// and the detective. Our own figures, sculpted and photographed in Blender (art/blender/persone.py, art/persone_pacco.py). All on one sheet, so they share one surface; each of them is one body with five
// bones and costs one drawing. Their measures are metres: feet at y = 0, they look towards +z, each with its own height (1,75 on average).
//   personeLoad() → a promise · personePronte()
//   persona(name) → { G, muovi({ yaw, pit, ad, as, piega, giro }) }: radians; head to its left, head down, right arm up, left arm up, chest forward, chest turned to its left. G.userData: alto, capo (the middle of the head)
//   ritratto(name) → a canvas 384 x 480 · ritrattiT() → the same eight photographs on one texture, ritrattoUV(name) → [u0, v0, u1, v1]
import * as THREE from 'three';
import { colonne, figura, indici } from './batteria_forme.js';
import { anticipa, testo } from './rete.js';
import { allaScheda } from './mattoni.js';

export const PERSONE = ['conte', 'conte_giu', 'maggiordomo', 'cuoca', 'diva', 'mago', 'capitano', 'pittrice', 'investigatore'];
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), SU = [-1, 0, 1, 1, 1], NOMI = ['bacino', 'busto', 'testa', 'bracciod', 'braccios']; let D = null, MT = null, chiesto = null; const GE = {}, TELE = {};
const respiro = () => new Promise(r => { const c = new MessageChannel(); c.port1.onmessage = () => { c.port1.close(); r(); }; c.port2.postMessage(0); });
export const personeLoad = () => chiesto ||= fetch(new URL('./modelli/villa_persone.json', import.meta.url)).then(async r => { if (!r.ok) throw new Error('persone'); const d = JSON.parse(await testo(r, 'modelli/villa_persone.json')); const [a, b, c] = await Promise.all([figura(d.foto[0], true), figura(d.foto[1]), figura(d.foto[2], true)]); d.foto = null; allaScheda(a); await respiro(); allaScheda(b); await respiro(); for (const n in d.chi) { GE[n] = corpo(d.chi[n]); await respiro(); } MT = veste(a, b); d.ritrattiT = c; D = d; }).catch(e => { chiesto = null; throw e; });
export const personePronte = () => !!D; anticipa(102, personeLoad);

function corpo(q) { const n = q.n, p = colonne(q.p, n, 3, Uint16Array), P = new Float32Array(n * 3), u = colonne(q.u, n, 2, Uint16Array), U = new Float32Array(n * 2), w = colonne(q.w, n, 5, Uint8Array), B = new Uint8Array(n * 4), W = new Uint8Array(n * 4); for (let i = 0; i < p.length; i++) P[i] = q.lo[i % 3] + p[i] * q.s; for (let i = 0; i < u.length; i++) U[i] = u[i] / 8192;
  for (let i = 0; i < n; i++) for (let k = 0, j = 0; k < 5 && j < 4; k++) if (w[i * 5 + k]) { B[i * 4 + j] = k; W[i * 4 + j++] = w[i * 5 + k]; }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(colonne(q.N, n, 3, Int8Array), 3, true)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2)); g.setAttribute('skinIndex', new THREE.BufferAttribute(B, 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(W, 4, true)); g.setIndex(new THREE.BufferAttribute(indici(q.i, q.t), 1)); g.attributes.position.version ||= 1; /* (eyes and moustaches: no coarse shape from afar) */ g.computeBoundingSphere(); g.boundingSphere.radius *= 1.12; return g; }
// the surface: the picture, its relief, how much it shines (third number of the relief: over .95 it is metal)
export const uLume = { value: 0.22 }; // a soft light from who looks at them, like a candle held up, and a thread of light on their edges: faces are read also in a dark room
function veste(map, normalMap) { const m = new THREE.MeshStandardMaterial({ map, normalMap, roughness: 1, metalness: 0 }); m.name = 'persone'; m.onBeforeCompile = sh => { sh.uniforms.uLume = uLume; sh.fragmentShader = 'uniform float uLume; vec4 tn;\n' + sh.fragmentShader.replace('#include <roughnessmap_fragment>', 'tn=texture2D(normalMap,vNormalMapUv); float roughnessFactor=mix(.96,.16,tn.z);').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=smoothstep(.95,.98,tn.z);')
  .replace('#include <map_fragment>', '#include <map_fragment>\n diffuseColor.rgb=mix(vec3(dot(diffuseColor.rgb,vec3(.30,.59,.11))),diffuseColor.rgb,.84)*1.10;')
  .replace('#include <normal_fragment_maps>', '{ vec2 q=(tn.xy*2.-1.)*1.05; normal=normalize(tbn*vec3(q,sqrt(max(.06,1.-dot(q,q))))); }')
  .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n { vec3 v=normalize(vViewPosition); float f=clamp(dot(normal,v)*.62+.38,0.,1.), r=pow(1.-max(0.,dot(normal,v)),3.); totalEmissiveRadiance+=diffuseColor.rgb*(1.-metalnessFactor)*(vec3(1.,.90,.76)*f*f*uLume+vec3(.95,.85,1.)*r*uLume*.7); }'); }; m.customProgramCacheKey = () => 'persone'; return m; }

const ASSE = [V(-0.75, 0, -0.65).normalize(), V(-0.75, 0, 0.65).normalize()];
export function persona(nome) { const q = D?.chi[nome]; if (!q) return null; const G = new THREE.Group(), m = new THREE.SkinnedMesh(GE[nome], MT), O = q.perni.map((p, i) => { const b = new THREE.Bone(), a = SU[i] < 0 ? [0, 0, 0] : q.perni[SU[i]]; b.name = NOMI[i]; b.position.set(p[0] - a[0], p[1] - a[1], p[2] - a[2]); return b; }); O.forEach((b, i) => (SU[i] < 0 ? m : O[SU[i]]).add(b)); m.updateMatrixWorld(true); m.bind(new THREE.Skeleton(O), new THREE.Matrix4()); m.boundingSphere = GE[nome].boundingSphere.clone(); m.castShadow = m.receiveShadow = true; m.userData.keep = m.userData.vivo = true; O[1].rotation.order = O[2].rotation.order = 'YXZ'; G.name = nome; G.add(m); G.userData.alto = q.alto; G.userData.capo = V(...q.capo);
  return { G, muovi({ yaw = 0, pit = 0, ad = 0, as = 0, piega = 0, giro = 0 } = {}) { O[1].rotation.set(piega, giro, 0); O[2].rotation.set(pit, yaw, 0); O[3].quaternion.setFromAxisAngle(ASSE[0], ad); O[4].quaternion.setFromAxisAngle(ASSE[1], as); }, via() { m.skeleton.dispose(); G.removeFromParent(); } }; }

// ---------- the photographs ----------
export const ritrattiT = () => D?.ritrattiT || null, ritrattoUV = n => { const k = D?.ritratti.indexOf(n) ?? -1; return k < 0 ? null : [k % 4 / 4, 1 - ((k >> 2) + 1) / 2, (k % 4 + 1) / 4, 1 - (k >> 2) / 2]; };
export function ritratto(n) { const k = D?.ritratti.indexOf(n) ?? -1; if (k < 0) return null; return TELE[n] ||= (() => { const c = document.createElement('canvas'), W = 384, H = 480; c.width = W; c.height = H; c.getContext('2d').drawImage(D.ritrattiT.image, k % 4 * W, (k >> 2) * H, W, H, 0, 0, W, H); return c; })(); }
