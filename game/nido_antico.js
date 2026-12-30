// The nest at the finish of "Da Zero a Noi": the same woven twigs as everywhere, without flowers, and what the first people have left behind: an arch of
// mammoth tusks, stone wheels, clubs, a flint axe, bones among the twigs and a hide with a painted cockatiel. Shapes: art/blender/nido_antico.py
import * as THREE from 'three';
import { conLuce, nido } from './calopsite.js';
import { build, loadModel, unisci } from './modelli.js';

// everything is one mesh: how rough a point is says what it is made of (stone, hide, wood, cord, ivory), and each gets a grain and a relief of its own
const GRANA = `varying vec3 vBp;
float hN(vec3 p) { p = fract(p * vec3(0.1031, 0.1030, 0.0973)); p += dot(p, p.yxz + 33.33); return fract((p.x + p.y) * p.z); }
float rN(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(mix(hN(i), hN(i + vec3(1, 0, 0)), f.x), mix(hN(i + vec3(0, 1, 0)), hN(i + vec3(1, 1, 0)), f.x), f.y), mix(mix(hN(i + vec3(0, 0, 1)), hN(i + vec3(1, 0, 1)), f.x), mix(hN(i + vec3(0, 1, 1)), hN(i + vec3(1, 1, 1)), f.x), f.y), f.z); }\n`;
const materiaDi = () => { const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 1, metalness: 1 }); m.onBeforeCompile = sh => { unisci(sh, '0.05', '0.05', '(diffuseColor.rgb * 0.8 + 0.03) * 0.26'); sh.vertexShader = 'varying vec3 vBp;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vBp = position;');
  sh.fragmentShader = GRANA + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
    float qR = vRMC.x, pietra = step(0.90, qR) * step(qR, 0.935), avorio = step(qR, 0.70), n1 = rN(vBp * 3.3), n2 = rN(vBp * 10.7), n3 = rN(vBp * 31.0), gr = n1 * 0.42 + n2 * 0.34 + n3 * 0.24, crepa = smoothstep(0.58, 0.86, rN(vBp * vec3(15.0, 0.55, 15.0))) * avorio;
    diffuseColor.rgb *= mix(0.72 + 0.56 * gr, 0.56 + 0.88 * gr, pietra) * mix(1.0, 1.10 - 0.10 * gr, avorio) * (1.0 - 0.26 * crepa);`)
    .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
    { float al = (n2 * 0.55 + n3 * 0.30) * mix(0.030, 0.085, pietra) * mix(1.0, 0.25, avorio) - crepa * 0.012; vec3 dx = dFdx(-vViewPosition), dy = dFdy(-vViewPosition), r1 = cross(dy, normal), r2 = cross(normal, dx); float de = dot(dx, r1); normal = normalize(abs(de) * normal - sign(de) * (dFdx(al) * r1 + dFdy(al) * r2)); }`); conLuce(sh); }; m.customProgramCacheKey = () => 'antico'; return m; };
let materia = null; const vesti = (d, ombra = true) => build(d, { mats: { '': materia ||= materiaDi() }, shadow: ombra });
// pronto: a promise, for who makes the light copies of the nest before the start
export function nidoAntico() { const g = new THREE.Group(); g.add(nido(false)); g.userData.pronto = loadModel('ori_nido').then(d => { g.add(vesti(d)); }).catch(e => console.warn('Nido antico', e)); return g; }

// what the mother wears: a string of teeth and beads, and a small bone tied at the foot of her crest
let D = null, arrivo = null; export const monileCarica = () => arrivo ||= Promise.all([loadModel('ori_collana'), loadModel('ori_ossicino')]).then(L => { D = L; }).catch(e => { arrivo = null; throw e; });
export const monile = () => D ? D.map(d => { const g = vesti(d, false); g.scale.setScalar(0.1); return g; }) : null;
