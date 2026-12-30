// The plants far down the road, as pictures. A jacaranda of two thousand triangles four hundred metres away is forty points tall on a telephone: there a flat picture of it
// that turns towards whoever looks is the same to the eye and costs two triangles, and all the plants of a stretch, whatever they are, become one single thing to draw.
// The pictures are portraits of the very plants of the game (foto/lontani.webp): art/lontani.js takes them, and writes MISURE. Without them the plants stay as they are.
import * as THREE from 'three';
import { isMobile, GFX } from './core.js';
import { cut } from './alberi.js';
import { anticipa } from './rete.js';

// [the piece there is one of for every plant, its other pieces, from how many stretches ahead, 1 = it is not the same from every side (a fan, a willow leaning over the road): it keeps its own direction, 1 = twice as wide on the sheet]
export const LISTA = [['o_ban', ['o_bans'], 2], ['o_rav', ['o_ravs'], 2, 1], ['o_fel', ['o_fels'], 2], ['o_eli', [], 2], ['o_mon0', [], 2], ['o_mon1', [], 2], ['o_hib', [], 2], ['o_ces', [], 2], ['o_ste', [], 2],
  ['o_jac0', ['o_jacw0'], 3], ['o_jac1', ['o_jacw1'], 3], ['o_fla0', ['o_jacw1'], 3], ['o_giu0', ['o_giuw0'], 3], ['o_giu1', ['o_giuw1'], 3], ['pl0', ['pt0'], 3], ['pl1', ['pt1'], 3], ['pl2', ['pt2'], 3], ['sal_c', ['sal_t', 'sal_l'], 3, 1, 1]];
export const COLONNE = 8, RIGHE = 4; // of the sheet; the first portrait is at the top on the left
// of every portrait, in metres: middle, width, bottom, top
const MISURE = /*misure*/[[0,5.26,-0.3,3.526],[0,10.586,-0.3,7.6],[0,5.054,-0.4,3.325],[0,3.43,0.016,1.868],[0,4.147,-0.523,2.027],[0,4.713,-0.377,1.907],[0,3.076,-0.256,1.945],[0,8.977,-0.6,4.07],[0,1.9,-0.05,1.85],[0,9.946,-0.6,7.533],[0,10.245,-0.6,7.622],[0,10.245,-0.6,7.622],[0,13.321,-0.6,12.378],[0,12.881,-0.6,12.211],[0,9.569,-0.419,7.488],[0,10.907,-0.428,8.985],[0,13.016,-0.434,10.488],[5.13,56.377,-0.6,27.4]]/*fine*/;

let M = null, chiesta = null;
export const lontaniCarica = () => chiesta ||= new Promise((ok, no) => { const im = new Image(); im.onload = () => { const c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight; c.getContext('2d', { willReadFrequently: true }).drawImage(im, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 1; M = materia(t); ok(); }; im.onerror = () => { chiesta = null; no(new Error('lontani.webp')); }; im.src = './foto/lontani.webp'; });
function materia(t) { const m = cut(t, {}, 0), foglia = m.onBeforeCompile; m.onBeforeCompile = sh => { foglia(sh); sh.vertexShader = 'attribute vec3 aC; vec2 cVer, cLar;\n' + sh.vertexShader.replace('#include <uv_vertex>', `#include <uv_vertex>
 { float n=floor(aC.x); vMapUv=(vec2(mod(n,${COLONNE}.),${RIGHE - 1}.-floor(n/${COLONNE}.+.001))+vec2((aC.y>0.?uv.x:1.-uv.x)*(aC.x>n+.2?2.:1.),uv.y))/vec2(${COLONNE}.,${RIGHE}.); }`).replace('#include <defaultnormal_vertex>', `#include <defaultnormal_vertex>
 /* towards whoever looks, on the ground, and across; the light falls on it as on something round */
 cVer=normalize(cameraPosition.xz-instanceMatrix[3].xz); cLar=aC.z>8.?vec2(cVer.y,-cVer.x):vec2(cos(aC.z),-sin(aC.z));
 transformedNormal=normalMatrix*normalize(vec3(cLar.x,0.,cLar.y)*position.x*1.5+vec3(cVer.x,0.,cVer.y)*.5+vec3(0.,.25+.75*position.y,0.));`).replace('#include <begin_vertex>', `#include <begin_vertex>
 transformed=vec3(cLar.x*position.x,position.y,cLar.y*position.x);`); }; m.customProgramCacheKey = () => 'lontani'; return m; }
const PX = [-0.5, 0, 0, 0.5, 0, 0, 0.5, 1, 0, -0.5, 1, 0], PU = [0, 0, 1, 0, 1, 1, 0, 1], PN = [0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0], PI_ = [0, 1, 2, 0, 2, 3];

// for a stretch just built: its pictures, each with the pieces it stands for. [picture, from how many stretches ahead, pieces]
export function lontaniDi(g) { if (!M || GFX === 'hd' || g.userData.carte) return; const N = new Map(), carte = []; for (const o of g.children) if (o.isInstancedMesh && o.name) if (N.has(o.name)) N.get(o.name).push(o); else N.set(o.name, [o]);
  for (const da of [2, 3]) { const L = [], C = [], pezzi = new Set(); LISTA.forEach(([k, altri, d, fermo, doppio], i) => { if (d !== da || !N.has(k)) return; const [cx, w, y0, y1] = MISURE[i]; for (const n of [k, ...altri]) for (const o of N.get(n) || []) pezzi.add(o);
      for (const o of N.get(k)) for (let e = o.instanceMatrix.array, j = 0; j < o.count; j++) { const a = j * 16, sx = Math.hypot(e[a], e[a + 1], e[a + 2]), sy = Math.hypot(e[a + 4], e[a + 5], e[a + 6]), ry = Math.atan2(-e[a + 2], e[a]), W = w * sx; L.push(new THREE.Matrix4().set(W, 0, 0, e[a + 12] + Math.cos(ry) * cx * sx, 0, (y1 - y0) * sy, 0, e[a + 13] + y0 * sy, 0, 0, W, e[a + 14] - Math.sin(ry) * cx * sx, 0, 0, 0, 1)); C.push(i + (doppio ? 0.5 : 0), fermo || (j * 7 + i) % 5 % 2 ? 1 : -1, fermo ? ry : 9); } });
    if (!L.length) continue; const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.Float32BufferAttribute(PX, 3)); q.setAttribute('normal', new THREE.Float32BufferAttribute(PN, 3)); q.setAttribute('uv', new THREE.Float32BufferAttribute(PU, 2)); q.setIndex(PI_); q.setAttribute('aC', new THREE.InstancedBufferAttribute(new Float32Array(C), 3));
    const m = new THREE.InstancedMesh(q, M, L.length); L.forEach((x, j) => m.setMatrixAt(j, x)); m.name = 'lontani' + da; Object.assign(m.userData, { keep: true, mia: true, carta: true }); for (const o of pezzi) o.userData.carta = true; m.layers.disable(0); g.add(m); carte.push([m, isMobile ? GFX === 'risparmio' ? 2 : da : da + 2, [...pezzi]]); }
  if (carte.length) g.userData.carte = carte; }
for (const k of [100, 92]) anticipa(k, lontaniCarica);
