// Real stone for mountains, cliffs, boulders and the painted arch: one picture that repeats without seams (slope sideways, slope upwards, tone),
// laid on the model from three sides, so no unwrapping is needed. The picture is made by art/blender/roccia.py.
import * as THREE from 'three';
import { isMobile, renderer } from './core.js';
import { semeDi, primaDi } from './lesto.js';
import { anticipa } from './rete.js';

const uR = { value: new THREE.DataTexture(new Uint8Array([128, 128, 152, 255]), 1, 1) }; uR.value.needsUpdate = true; let chiesta = null; export const pietraU = uR;
export const pietraLoad = () => chiesta ||= Promise.resolve({ default: new URL('./foto/roccia_vera.webp', import.meta.url).href }).then(m => new Promise((ok, no) => { const i = new Image(); i.onerror = no; i.onload = async () => { try {
  const N = i.width, c = document.createElement('canvas'); c.width = N; c.height = N * 3; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(i, 0, 0); const d = g.getImageData(0, 0, N, N * 3).data, o = new Uint8Array(N * N * 4), W = N * 4;
  let t0 = performance.now(); for (let y = 0; y < N; y++) { if (performance.now() - t0 > 5) { await new Promise(poi => setTimeout(poi, 12)); t0 = performance.now(); } /* (a few rows at a time: all together they would stop the picture) */ const r = (N - 1 - y) * W; for (let x = 0, p = y * W; x < W; x += 4, p += 4) { o[p] = d[2 * N * W + r + x]; o[p + 1] = d[N * W + r + x]; o[p + 2] = d[r + x]; o[p + 3] = 255; } } // the three pictures are stacked, the first one at the bottom
  const t = new THREE.DataTexture(o, N, N); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = isMobile ? 3 : 6; t.needsUpdate = true; uR.value.dispose(); uR.value = t; try { renderer.initTexture(t); } catch { /* it will go when it is seen */ } ok(); } catch (e) { no(e); } }; i.src = m.default; })).catch(e => { chiesta = null; throw e; });
const mem = {};
export const pietra = (metri = 26, spigoli = 0) => mem[metri + '_' + spigoli] ||= (() => { // metri: how wide one repeat is; spigoli: how much the flat faces show
  const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.94, metalness: 0 }), uK = { value: 1 / metri }, uSp = { value: spigoli }; m.onBeforeCompile = sh => { sh.uniforms.tRo = uR; sh.uniforms.uK = uK; sh.uniforms.uSp = uSp; /* (its size is a number the program reads: one program for every size) */
    sh.vertexShader = 'varying vec3 vOb, vNo, vAx;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vOb=position; vNo=normal; { vec4 a_=vec4(1.,0.,0.,0.);\n#ifdef USE_INSTANCING\n a_=instanceMatrix*a_;\n#endif\n vAx=(modelViewMatrix*a_).xyz; }');
    sh.fragmentShader = 'varying vec3 vOb, vNo, vAx; uniform sampler2D tRo; uniform float uK,uSp; vec3 pS;\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
     { vec3 w=abs(normalize(vNo)); w*=w; w*=w; w/=w.x+w.y+w.z; vec3 q=vOb*uK; vec3 a=texture2D(tRo,q.zy).rgb, b=texture2D(tRo,q.xy+vec2(.37,.0)).rgb, c=texture2D(tRo,q.xz+.71).rgb, d=texture2D(tRo,q.zy*.19+.13).rgb, e=texture2D(tRo,q.xy*.19+.57).rgb;
       float t=a.b*w.x+b.b*w.z+c.b*w.y, t2=d.b*w.x+e.b*(1.-w.x), er=smoothstep(.005,.06,diffuseColor.g-diffuseColor.r); diffuseColor.rgb*=mix(pow(t,1.7)*2.45*(.50+.86*t2),.62+.62*t,er);
       a.xy=(a.xy-.5)*3.2; b.xy=(b.xy-.5)*3.2; c.xy=(c.xy-.5)*3.2; d.xy=(d.xy-.5)*3.2; e.xy=(e.xy-.5)*3.2; vec3 ay=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz), ax=normalize(vAx), az=cross(ax,ay);
       pS=(w.x*(az*(a.x+.7*d.x)+ay*(a.y+.7*d.y))+w.z*(ax*(b.x+.7*e.x)+ay*(b.y+.7*e.y))+w.y*(ax*c.x+az*c.y))*(1.-.6*er); }`)
     .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + (spigoli ? ` { vec3 fd=normalize(cross(dFdx(vViewPosition),dFdy(vViewPosition))); normal=normalize(mix(normal,dot(fd,normal)<0.?-fd:fd,uSp)); }\n` : '') + ' normal=normalize(normal+pS);'); };
  m.customProgramCacheKey = () => 'pietra' + (spigoli ? 1 : 0); Object.defineProperty(m, 'tRo', { enumerable: true, get: () => uR.value }); return m; })();
for (const k of [92, 93, 94, 95, 98, 99, 100]) { semeDi(k, () => [pietra(26), pietra(5, 0.2)]); primaDi(k, function* () { pietraLoad().catch(() => {}); }); anticipa(k, pietraLoad); }
