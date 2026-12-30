// The nest in the crater: columns of basalt that fit together as in a real lava flow, embers in the gaps between them, burnt twigs woven round the rim, splinters of obsidian,
// a drop of amber with a feather shut inside and broom of the Etna; in the middle a bed of ash, soft down and moulted pearly feathers. The eggs of this nest are kept warm by the
// embers: whoever is about to come out makes the shell glow first. Shapes and pictures: art/blender/nido_vulcano.py
import * as THREE from 'three';
import { RUMORE, renderer, rumoreU, sstep } from './core.js';
import { conLuce } from './calopsite.js';
import { geo } from './famiglia.js';
import { segnaposto } from './lesto.js';
import { timeU } from './strade.js';

const uCo = { value: segnaposto }, uNo = { value: segnaposto }; let F = null, viaggio = null, media = null; // colour and relief, the shapes, what the pictures look like from afar
const foto = (nome, colore) => new Promise((ok, no) => { const im = new Image(); im.onload = () => { const t = new THREE.Texture(im); if (colore) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = Math.min(4, renderer.capabilities.getMaxAnisotropy()); t.needsUpdate = true; ok(t); }; im.onerror = () => no(new Error(nome)); im.src = './foto/' + nome; });
export const carica = () => viaggio ||= Promise.all([foto('nido_vulcano.webp', true), foto('nido_vulcano_n.webp'), fetch('./modelli/nido_vulcano.json').then(r => { if (!r.ok) throw new Error('nido_vulcano.json'); return r.json(); })]).then(([a, b, d]) => { uCo.value = a; uNo.value = b; F = d; const k = document.createElement('canvas'); k.width = 256; k.height = 128; const x = k.getContext('2d', { willReadFrequently: true }); x.drawImage(a.image, 0, 0, 256, 128); media = x.getImageData(0, 0, 256, 128).data; }).catch(e => { viaggio = null; throw e; });

// aL: how much sky a point sees, how much light the embers give it, what it is (0 rough, 0.85 amber, 1 glass). The blue of the relief says where it burns
const BRACE = 'vec3 brace(float t) { return vec3(1.0, 0.0, 0.0) * smoothstep(0.02, 0.55, t) * 1.25 + vec3(0.30, 0.34, 0.012) * smoothstep(0.22, 0.95, t) + vec3(0.10, 0.34, 0.16) * smoothstep(0.72, 1.25, t); }\n';
const materia = (verde = false) => { const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.92, ...(verde ? { side: THREE.DoubleSide, alphaTest: 0.5 } : {}) }); m.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uCo, uNo, uT: timeU, tNz: rumoreU });
  sh.vertexShader = 'attribute vec3 aL; attribute vec2 aQ; varying vec3 vL; varying vec2 vQ; varying vec3 vP;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vL = aL; vQ = aQ; vP = position;');
  sh.fragmentShader = `uniform sampler2D uCo, uNo; uniform float uT; varying vec3 vL; varying vec2 vQ; varying vec3 vP;\n${RUMORE}${BRACE}` + sh.fragmentShader.replace('#include <color_fragment>', `vec4 fo = texture2D(uCo, vQ); ${verde ? 'diffuseColor.a = fo.a;' : 'vec3 ri = texture2D(uNo, vQ).rgb; float vetro = step(0.95, vL.z), ambra = step(0.6, vL.z) - vetro;'}
    float buio = vL.x * (0.35 + 0.65 * vL.x); diffuseColor.rgb = fo.rgb * mix(0.16, 1.0, buio);`)
    .replace('#include <roughnessmap_fragment>', `float roughnessFactor = roughness${verde ? '' : ' * (1.0 - 0.86 * vetro - 0.80 * ambra)'};`)
    .replace('#include <normal_fragment_maps>', verde ? '' : `{ vec3 q0 = dFdx(-vViewPosition), q1 = dFdy(-vViewPosition); vec2 s0 = dFdx(vQ), s1 = dFdy(vQ); vec3 N = normal, a = cross(q1, N), b = cross(N, q0), T = a * s0.x + b * s1.x, B = a * s0.y + b * s1.y; float de = max(dot(T, T), dot(B, B)), sc = de == 0.0 ? 0.0 : inversesqrt(de); vec2 n2 = ri.rg * 2.0 - 1.0; normal = normalize(T * sc * n2.x + B * sc * n2.y + N * sqrt(max(0.05, 1.0 - dot(n2, n2)))); }`)
    .replace('#include <opaque_fragment>', `{ float re = 0.74 + 0.52 * vn(vP.xz * 1.9 + vec2(uT * 0.31, vP.y - uT * 0.23)); outgoingLight += fo.rgb * vec3(1.0, 0.30, 0.055) * (vL.y * vL.y * 2.5 + vL.y * 0.8) * re;
      ${verde ? '' : 'float ar = max(0.0, ri.b - 0.17) * 1.2 * (1.0 - ambra); outgoingLight += brace(ar * (0.80 + 0.62 * (re - 0.5))) * 1.05 * step(0.01, ar) + fo.rgb * ambra * (0.05 + 0.80 * ri.b) * (0.70 + 0.50 * re);'} }\n#include <opaque_fragment>`); conLuce(sh); }; m.customProgramCacheKey = () => verde ? 'nido-vulcano-verde' : 'nido-vulcano'; return m; };
const pietraM = materia(), verdeM = materia(true);

// how a point looks from afar (for the light copy of the nest): the picture where the point is, its shade and the embers
const veste = (q, m) => { const g = geo(q), n = g.attributes.position.count, L = g.attributes.color, U = g.attributes.uv, C = new Float32Array(n * 3), lin = v => (v / 255) ** 2.2; for (let i = 0; i < n; i++) { const x = Math.min(255, U.getX(i) * 256 | 0), y = Math.min(127, (1 - U.getY(i)) * 128 | 0), k = (y * 256 + x) * 4, o = 0.16 + 0.84 * L.getX(i), b = L.getY(i), z = [1, 0.30, 0.055]; for (let j = 0; j < 3; j++) { const v = lin(media[k + j]); C[i * 3 + j] = v * o + v * z[j] * (b * b * 3.4 + b * 0.9); } }
  g.setAttribute('aL', L); g.setAttribute('aQ', U); g.setAttribute('color', new THREE.BufferAttribute(C, 3)); g.deleteAttribute('uv'); const o = new THREE.Mesh(g, m); o.castShadow = o.receiveShadow = true; return o; };
let CASA = null; export function casa() { CASA ||= [veste(F.pietra, pietraM), veste(F.verde, verdeM)]; const g = new THREE.Group(); for (const q of CASA) { const o = q.clone(); o.userData = { keep: true, vivo: true }; g.add(o); } return g; }

// ---------- the eggs: the warmth of the embers from below, and a light inside when somebody stirs ----------
const uCaldo = { value: new Float32Array(5) }; let uovoM = null;
export function guscio(g, pz) { for (const m of pz) { const q = m.geometry; if (!q.attributes.aE) { const p = q.attributes.position, o = q.userData.o, A = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) { A[i * 3] = p.getX(i) + o[0]; A[i * 3 + 1] = p.getY(i) + o[1]; A[i * 3 + 2] = p.getZ(i) + o[2]; } q.setAttribute('aE', new THREE.BufferAttribute(A, 3)); } }
  uovoM ||= (() => { const m = g.clone(); m.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uCaldo, uT: timeU, tNz: rumoreU }); sh.vertexShader = 'attribute vec3 aE; uniform float uCaldo[5]; varying vec4 vE;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vE = vec4(aE, uCaldo[gl_InstanceID]);');
    g.onBeforeCompile(sh); /* (first the light of the nest, then ours: it is the shell itself that shines) */ sh.fragmentShader = `uniform float uT; varying vec4 vE;\n${RUMORE}` + sh.fragmentShader.replace('#include <opaque_fragment>', `{ float a = atan(vE.z, vE.x) * 2.55, n = vn(vec2(a + 3.0, vE.y * 7.0)), v = 1.0 - smoothstep(0.0, 0.085, abs(vn(vec2(a * 1.7, vE.y * 9.0 - 4.0)) - 0.5)), giu = smoothstep(0.02, -0.42, vE.y), c = smoothstep(0.03, 0.66, vE.w) * (0.90 + 0.10 * sin(uT * 7.0 + a)), k = smoothstep(0.42, -0.30, vE.y);
      outgoingLight += diffuseColor.rgb * vec3(1.0, 0.34, 0.07) * giu * (0.16 + 0.10 * n); outgoingLight = mix(outgoingLight, vec3(1.55, 0.50, 0.075) * (0.42 + 0.62 * k) * (0.62 + 0.62 * n) * (1.0 - 0.45 * v), 0.94 * c); }\n#include <opaque_fragment>`); }; m.customProgramCacheKey = () => 'guscio-caldo'; return m; })(); for (const m of pz) m.material = uovoM; uCaldo.value.fill(0); }
// egg i: how cracked it is, whether it is open (once open the shells cool down)
export const caldo = (i, e, dt) => { if (e.rotto) e.k = undefined; const v = uCaldo.value, a = e.rotto ? 0 : Math.max(e.crepa, e.k === undefined ? 0 : 0.85 * sstep(-0.7, 0.15, e.k)); v[i] += (a - v[i]) * (1 - Math.exp(-dt * (a > v[i] ? 9 : 1.6))); };
