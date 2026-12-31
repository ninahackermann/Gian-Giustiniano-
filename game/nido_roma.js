// The nest of Rome: spaghetti alla carbonara twirled on a plate, with crisp guanciale, pepper and grated pecorino. The eggs are meatballs in tomato sauce: the minced meat,
// browned and lumpy, and the sauce that runs down over it are modelled and baked together with the nest (art/blender/nido_roma.py); here they are wrapped round the eggs, which
// become round; when they open, whoever is inside comes out of the meat.
import * as THREE from 'three';
import { RUMORE, rumoreU } from './core.js';
import { nidoCotto } from './nido_cotto.js';

const N = nidoCotto('roma', { vento: 0 }); export const { carica, casa } = N;

let polpettaM = null; const uPe = { value: new THREE.Vector4(0, 0, 1, 1) }; export const cappello = () => polpettaM;
export function guscio(g, pz) { if (N.U.pelle) uPe.value.fromArray(N.U.pelle);
  for (const m of pz) { const q = m.geometry; if (!q.attributes.aE) { const p = q.attributes.position, o = q.userData.o, A = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) { A[i * 3] = p.getX(i) + o[0]; A[i * 3 + 1] = p.getY(i) + o[1]; A[i * 3 + 2] = p.getZ(i) + o[2]; } q.setAttribute('aE', new THREE.BufferAttribute(A, 3)); } }
  polpettaM ||= (() => { const m = g.clone(); m.onBeforeCompile = sh => { Object.assign(sh.uniforms, { tNz: rumoreU, uCo: N.U.uCo, uNo: N.U.uNo, uPe }); g.onBeforeCompile(sh);
    // an egg is taller than it is wide, a meatball is not, and no two sides of it are alike
    sh.vertexShader = 'attribute vec3 aE; varying vec3 vE; varying float vFu;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vE = aE; vFu = dot(normalize(aE), normal); transformed += aE * (vec3(0.15, -0.13, 0.15) + 0.055 * sin(aE.x * 9.0 + 1.0) * sin(aE.z * 8.0 + aE.y * 5.0) + 0.030 * sin(aE.y * 15.0 + aE.x * 6.0) * sin(aE.z * 14.0));');
    sh.fragmentShader = `uniform sampler2D uCo, uNo; uniform vec4 uPe; varying vec3 vE; varying float vFu;\n${RUMORE}` + sh.fragmentShader.replace('#include <color_fragment>', `vec3 dE = normalize(vE - vec3(0.0, 0.04, 0.0)); float fuori = smoothstep(-0.05, 0.25, vFu), u1 = atan(dE.z, dE.x) / 6.28318 + 0.5, u2 = fract(u1 + 0.5) - 0.5, uu = fwidth(u1) < fwidth(u2) + 1e-5 ? u1 : u2 + (u2 < 0.0 ? 1.0 : 0.0), w0 = asin(clamp(dE.y, -1.0, 1.0)) / 3.14159 + 0.5;
      vec2 gx = vec2(min(fwidth(u1), fwidth(u2)), fwidth(w0)) * uPe.zw, uq = uPe.xy + vec2(clamp(uu, 0.004, 0.996), clamp(w0, 0.01, 0.99)) * uPe.zw; vec4 pe = textureGrad(uCo, uq, vec2(gx.x, 0.0), vec2(0.0, gx.y)); vec3 pn = textureGrad(uNo, uq, vec2(gx.x, 0.0), vec2(0.0, gx.y)).rgb;
      float g2 = vn(vE.zy * 19.0 + vE.x * 11.0); vec3 dentro = mix(vec3(0.33, 0.150, 0.085), vec3(0.52, 0.29, 0.17), g2); float sugo = fuori * smoothstep(1.9, 3.4, pe.r / (pe.g + 0.01)); diffuseColor.rgb = mix(dentro, pe.rgb, fuori);`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = mix(0.84, 0.44, sugo);')
      .replace('#include <normal_fragment_maps>', `{ vec3 su = normalize((viewMatrix * vec4(0.0, 1.0, 0.0, 0.0)).xyz), T = cross(su, normal); T = normalize(T + 1e-4); vec3 B = cross(normal, T); vec2 n2 = (pn.rg * 2.0 - 1.0) * 1.25 * fuori; normal = normalize(T * n2.x + B * n2.y + normal * sqrt(max(0.10, 1.0 - dot(n2, n2)))); }`)
      .replace('#include <opaque_fragment>', `{ vec3 rR = reflect(-normalize(vViewPosition), normal); outgoingLight += sugo * vec3(1.0, 0.92, 0.82) * (0.13 * smoothstep(0.90, 0.985, dot(rR, vec3(-0.45, 0.72, 0.528))) + 0.05 * smoothstep(0.55, 0.95, dot(rR, vec3(0.62, 0.45, 0.643)))); }\n#include <opaque_fragment>`); }; m.customProgramCacheKey = () => 'polpetta'; return m; })(); for (const m of pz) m.material = polpettaM; }
