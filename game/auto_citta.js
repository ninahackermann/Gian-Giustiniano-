// The cars of the city: one smooth body made by joining sections, everything else (windows, lights, wheel arches, doors, the band of the taxis) painted
// by the material from the position, so that it stays sharp and costs one draw call for all of them.
import * as THREE from 'three';
import { NOISE, timeU } from './strade.js';
const PI = Math.PI, pot = (x, k) => Math.sign(x) * Math.pow(Math.abs(x), k);
// sections: [z, half width, bottom, top, how much narrower at the top]; between one and the next it is rounded off
function pelle(S, n, giro, e, parte, out) { const N = S.length, base = out.p.length / 3, cr = (a, b, c, d, t) => 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t), rows = (N - 1) * n + 1;
  for (let i = 0; i < rows; i++) { const q = Math.min(N - 2, Math.floor(i / n)), t = i / n - q, A = S[Math.max(0, q - 1)], B = S[q], C = S[q + 1], D = S[Math.min(N - 1, q + 2)], [z, w, y0, y1, st] = B.map((_, k) => cr(A[k], B[k], C[k], D[k], t)), m = (y0 + y1) / 2, h = (y1 - y0) / 2;
    for (let j = 0; j <= giro; j++) { const a = j / giro * 2 * PI, y = pot(Math.sin(a), 2 / e), x = pot(Math.cos(a), 2 / e) * w * (1 - st * Math.max(0, y)); out.p.push(x, m + y * h, z); out.k.push(parte); } }
  const r = giro + 1; for (let i = 0; i < rows - 1; i++) for (let j = 0; j < giro; j++) { const a = base + i * r + j, b = a + 1, c = a + r, d = c + 1; out.i.push(a, b, c, b, d, c); }
  for (const [i, s] of [[0, 1], [rows - 1, -1]]) { const c = out.p.length / 3, z = out.p[(base + i * r) * 3 + 2]; let y = 0; for (let j = 0; j < giro; j++) y += out.p[(base + i * r + j) * 3 + 1] / giro; out.p.push(0, y, z); out.k.push(parte); for (let j = 0; j < giro; j++) { const a = base + i * r + j; s > 0 ? out.i.push(c, a + 1, a) : out.i.push(c, a, a + 1); } } }
const RZ = 1.36, RY = 0.345; // where the wheels are, and their radius
export const autoG = (() => { const o = { p: [], k: [], i: [] };
  pelle([[-2.27, 0.60, 0.44, 0.78, 0], [-2.22, 0.80, 0.33, 0.90, 0.02], [-1.95, 0.90, 0.26, 0.985, 0.05], [-1.1, 0.925, 0.22, 0.99, 0.06], [0, 0.925, 0.21, 0.965, 0.06], [1.05, 0.915, 0.22, 0.925, 0.07], [1.75, 0.89, 0.24, 0.83, 0.08], [2.14, 0.80, 0.27, 0.72, 0.06], [2.26, 0.58, 0.36, 0.58, 0]], 3, 28, 4.6, 0, o);
  pelle([[-1.82, 0.62, 0.80, 0.965, 0.02], [-1.42, 0.735, 0.80, 1.205, 0.12], [-0.85, 0.765, 0.80, 1.395, 0.17], [-0.2, 0.77, 0.80, 1.435, 0.18], [0.35, 0.765, 0.80, 1.365, 0.17], [0.82, 0.755, 0.80, 1.13, 0.11], [1.20, 0.70, 0.80, 0.93, 0.02]], 3, 24, 4.2, 1, o);
  const add = (g, x, y, z, parte, rz = 0) => { g.rotateZ(rz); g.translate(x, y, z); const b = o.p.length / 3, P = g.attributes.position; for (let i = 0; i < P.count; i++) { o.p.push(P.getX(i), P.getY(i), P.getZ(i)); o.k.push(parte); } const ix = g.index; for (let i = 0; i < ix.count; i++) o.i.push(b + ix.getX(i)); };
  for (const z of [-RZ, RZ]) for (const s of [-1, 1]) add(new THREE.CylinderGeometry(RY, RY, 0.24, 18, 1), s * 0.835, RY, z, 2, PI / 2);
  add(new THREE.BoxGeometry(0.62, 0.17, 0.24), 0, 1.50, -0.2, 3); for (const s of [-1, 1]) add(new THREE.BoxGeometry(0.17, 0.12, 0.10), s * 0.97, 0.99, 0.72, 4);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(o.p, 3)); g.setAttribute('aP', new THREE.Float32BufferAttribute(o.k, 1)); g.setIndex(o.i); g.computeVertexNormals(); return g; })();
// aK (one for each car): x = 0 car, 1 taxi; y = how strongly it is braking; z = the indicator, 1 on the left, -1 on the right; the colour is the colour of the instance
export const autoM = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.3, metalness: 0.0, envMapIntensity: 1.35 });
autoM.onBeforeCompile = sh => { sh.uniforms.uT = timeU;
  sh.vertexShader = 'attribute float aP; attribute vec3 aK; varying vec3 vOb,vOn; varying float vP; varying vec3 vK;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vOb=position; vOn=normal; vP=aP; vK=aK; if(aP>2.5&&aP<3.5&&aK.x<.5) transformed=vec3(0.,1.2,0.);');
  sh.fragmentShader = 'uniform float uT; varying vec3 vOb,vOn; varying float vP; varying vec3 vK;\n' + NOISE + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
   vec3 em=vec3(0.); float vetro=0., nero=0.; { vec3 p=vOb, n=normalize(vOn); float ax=abs(p.x), aa=.012;
    if(vP<.5){ // the body: doors, sills, lights, plate, wheel arches
      float r=min(length(vec2(p.z-${RZ},p.y-${RY})),length(vec2(p.z+${RZ},p.y-${RY}))); float lato=step(.62,ax);
      if(vK.x>.5) diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(.02),vec3(.95),step(.5,fract(p.z*2.6+.5*step(.60,p.y)))),lato*step(.52,p.y)*step(p.y,.68)*step(abs(p.z),1.0+.0));
      nero=max(nero,lato*smoothstep(${(RY + 0.09).toFixed(3)},${(RY + 0.07).toFixed(3)},r)); nero=max(nero,smoothstep(.345,.325,p.y)); float riga=min(min(abs(p.z-.92),abs(p.z+.10)),abs(p.z+1.02)); diffuseColor.rgb*=1.-.55*lato*smoothstep(.016,.006,riga)*step(.36,p.y); diffuseColor.rgb*=1.-.25*smoothstep(.02,.0,abs(p.y-.60))*lato;
      float coda=step(p.z,-2.02)*smoothstep(.68,.69,p.y)*smoothstep(.835,.825,p.y), fuori=smoothstep(.40,.42,ax); em+=vec3(1.0,.035,.02)*coda*(fuori*(1.5+2.6*vK.y)+(1.-fuori)*.75*smoothstep(.030,.018,abs(p.y-.775))); nero=max(nero,coda*(1.-fuori)*.9); em+=vec3(1.,.36,.03)*step(.5,vK.z*sign(p.x))*step(.45,fract(uT*1.7))*3.4*(step(abs(p.z),2.4)*step(1.75,abs(p.z))*smoothstep(.66,.70,ax)*smoothstep(.62,.63,p.y)*smoothstep(.85,.84,p.y));
      float muso=step(1.93,p.z)*smoothstep(.535,.545,p.y)*smoothstep(.665,.655,p.y)*smoothstep(.36,.38,ax); em+=vec3(1.,.95,.86)*muso*3.4; nero=max(nero,step(2.05,p.z)*step(ax,.52)*smoothstep(.33,.34,p.y)*smoothstep(.50,.49,p.y));
      float targa=step(p.z,-2.1)*step(ax,.27)*step(.47,p.y)*step(p.y,.60); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.85,.85,.80),targa); em+=vec3(.20,.19,.16)*targa; em+=vec3(.9,.08,.05)*step(p.z,-2.05)*step(.60,ax)*smoothstep(.385,.39,p.y)*smoothstep(.43,.425,p.y)*.35; }
    else if(vP<1.5){ // the cabin: glass all round, pillars, roof
      float su=smoothstep(.985,.995,p.y), tetto=smoothstep(.60,.80,n.y)*step(-1.05,p.z)*step(p.z,.42), fr=abs(n.x), mont=smoothstep(.30,.36,fr)*smoothstep(.72,.66,fr)*step(1.0,p.y), centro=smoothstep(.045,.030,abs(p.z+.22))*step(.6,fr); vetro=su*(1.-tetto)*(1.-mont)*(1.-centro); vetro*=smoothstep(1.385,1.365,p.y+.0*fr); em+=vec3(.9,.04,.02)*step(p.z,-1.2)*smoothstep(.026,.014,abs(p.y-1.255))*step(ax,.30)*vK.y*2.; }
    else if(vP<2.5){ float r=length(vec2(mod(p.z+${2 * RZ},${2 * RZ})-(p.z<0.?${RZ}:${RZ}),p.y-${RY})); float a=atan(p.y-${RY},p.z-(p.z<0.?-${RZ}:${RZ})); float raggi=smoothstep(-.35,.25,cos(a*5.)); vec3 c=mix(vec3(.018),mix(vec3(.05),vec3(.62,.64,.68),max(raggi,step(r,.07))),step(r,.235)*step(.5,abs(n.x))); diffuseColor.rgb=c; }
    else if(vP<3.5){ diffuseColor.rgb=vec3(1.,.86,.45); em+=vec3(1.,.72,.24)*1.5*step(abs(n.y),.5); }
    diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.012,.013,.016),max(nero,vetro)); }`)
   .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n roughnessFactor=mix(mix(.26,.62,nero),.07,vetro); if(vP>1.5&&vP<2.5) roughnessFactor=.6;')
   .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=em;'); };
autoM.customProgramCacheKey = () => 'auto-citta';
export const TINTE = [0xd8dce2, 0x15181d, 0x9b1420, 0x1d3f8a, 0x5c6570, 0xe9e4d6, 0x0e5a5e, 0xd0561a].map(h => new THREE.Color(h)), TAXI = new THREE.Color(0xf3b01c);
// cars: [{ c: colour, taxi }]; the matrices are set by whoever moves them
export function flotta(L) { const g = autoG.clone(), k = new THREE.InstancedBufferAttribute(new Float32Array(L.length * 3), 3); L.forEach((o, i) => k.setX(i, o.taxi ? 1 : 0)); g.setAttribute('aK', k); const m = new THREE.InstancedMesh(g, autoM, L.length), z = new THREE.Matrix4().makeScale(0, 0, 0); L.forEach((o, i) => { m.setColorAt(i, o.taxi ? TAXI : o.c); m.setMatrixAt(i, z); }); m.frustumCulled = false; m.userData.keep = true; m.castShadow = true; return { m, k }; }
