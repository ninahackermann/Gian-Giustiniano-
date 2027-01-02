// The Volcano has a country of its own, and the road crosses it: everything that stands beside it in the true course (98) is here, one strong thing at a time, made by hands in Blender (art/blender/terranera*.py, art/terranera_pacco.py).
//   the chimneys: towers that the lava has built drop by drop, like candles, with their mouths alight; between them the trees it has burnt
//   the gorge: two walls of basalt pipes, a bridge of broken columns across the road, the lava that falls between them. The pipes near the kart rise and glow: it is an organ, and it plays (basalto.js)
import * as THREE from 'three';
import { GIRO, scene, worldAt, pathAt, roadY, heightAt, lavaY, lerp, sstep, NERA, CAMINI, RUMORE, rumoreU } from './core.js';
import { Fila, pezzo, basaltoM, colaM, OMBRA_VIVA } from './giro.js';
import { vaporeM } from './basalto.js';
import { CALDO } from './lava.js';
import { pietraU } from './roccia.js';
import { timeU } from './strade.js';
import { golaR } from './manto.js';
import { testo, anticipa } from './rete.js';
import { semeDi } from './lesto.js';

const PI = Math.PI, CASE = {}, q = {}, _o = new THREE.Object3D(), _m = new THREE.Matrix4(), _h = new THREE.Matrix4(); let chiesto = null, pronto = false, N = null;
// the same shape seen in a mirror: a piece used on both sides of the road never shows twice the same face
const specchio = g => { const s = g.clone(), P = s.attributes.position.array, O = s.attributes.normal.array, U = s.attributes.aQ.array, I = s.index.array; for (let i = 0; i < P.length; i += 3) { P[i] = -P[i]; O[i] = -O[i]; } for (let i = 0; i < U.length; i += 2) U[i] = 1 - U[i]; for (let i = 0; i < I.length; i += 3) { const a = I[i]; I[i] = I[i + 1]; I[i + 1] = a; } s.attributes.position.version ||= 1; s.computeBoundingSphere(); return s; };
export const neraLoad = () => chiesto ||= fetch(new URL('./modelli/terranera.json', import.meta.url)).then(async r => { if (!r.ok) throw new Error('terranera'); const d = JSON.parse(await testo(r, 'modelli/terranera.json')); for (const k in d.case) { CASE[k] = pezzo(d.case[k]); await new Promise(poi => setTimeout(poi, 0)); } for (const [n, , , , , sp] of POSTI) if (sp) for (const k of [n, 'lava_' + n]) if (CASE[k]) CASE[k + '_s'] ||= specchio(CASE[k]); pronto = true; }).catch(e => { chiesto = null; throw e; }); anticipa(98, neraLoad);

// ---------- the pipes that wake up ----------
const uKa = { value: new THREE.Vector3(0, 0, 0) }, neraM = new THREE.MeshStandardMaterial({ roughness: 0.92 }); neraM.customProgramCacheKey = () => 'nera canne'; neraM.onBeforeCompile = sh => { basaltoM.onBeforeCompile(sh); sh.uniforms.uKa = uKa; // uKa: where the kart is (x, z), how awake they are
  sh.vertexShader = 'uniform vec3 uKa; varying float vE;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
 { vec4 w_=vec4(position,1.);
#ifdef USE_INSTANCING
 w_=instanceMatrix*w_;
#endif
 vec2 d_=(modelMatrix*w_).xz-uKa.xy; vE=exp(-max(dot(d_,d_)-300.,0.)/170.)*uKa.z*smoothstep(20.,11.,position.y); transformed.y+=vE*(.95+.30*aC.b); }`);
  sh.fragmentShader = 'varying float vE;\n' + sh.fragmentShader.replace('*smoothstep(7.,1.2,y);', '*max(smoothstep(7.,1.2,y),vE);').replace('bK*smoothstep(.40,.85,q)*.95;', 'bK*max(smoothstep(.40,.85,q),vE*.8)*.95;'); };
// ---------- the lava that has set: what the sculptures are made of (aQ: where it still burns, .5 on the border; how far down the drop) ----------
const lavicaM = new THREE.MeshStandardMaterial({ roughness: 0.95 }); lavicaM.customProgramCacheKey = () => 'nera lavica'; lavicaM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { tRo: pietraU, uT: timeU, tNz: rumoreU, uKa });
  sh.vertexShader = 'attribute vec2 aQ; attribute vec4 aC; uniform vec3 uKa; varying vec2 vQ; varying vec4 vC; varying vec3 vO, vNo, vAx; varying float vE;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
 vO=position; vNo=normal; vQ=aQ; vC=aC; { vec4 a_=vec4(1.,0.,0.,0.), o_=vec4(0.,0.,0.,1.);
#ifdef USE_INSTANCING
 a_=instanceMatrix*a_; o_=instanceMatrix*o_;
#endif
 vAx=(modelViewMatrix*a_).xyz; vec2 d_=(modelMatrix*o_).xz-uKa.xy; vE=exp(-max(dot(d_,d_)-900.,0.)/1400.); }`);
  sh.fragmentShader = 'varying vec2 vQ; varying vec4 vC; varying vec3 vO, vNo, vAx; varying float vE; uniform sampler2D tRo; uniform float uT; vec3 pS; float gL;\n' + RUMORE + CALDO + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
 { vec3 w=abs(normalize(vNo)); w*=w; w*=w; w/=w.x+w.y+w.z; vec3 q=vO*.12; vec3 a=texture2D(tRo,q.zy).rgb, b=texture2D(tRo,q.xy+vec2(.37,.0)).rgb, c=texture2D(tRo,q.xz+.71).rgb; float gr=a.b*w.x+b.b*w.z+c.b*w.y, n=vn(vO.xy*.9+vO.zy*.7)*.6+vn(vO.xz*2.3+vO.yy*1.9)*.4;
   gL=smoothstep(.45,.55,vQ.x+(n-.5)*.10+(gr-.55)*.12); diffuseColor.rgb*=vC.rgb*vC.rgb*(.56+.76*gr)*(1.-.85*gL);
   vec3 ay=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz), ax=normalize(vAx), az=cross(ax,ay); a.xy=(a.xy-.5)*1.9; b.xy=(b.xy-.5)*1.9; c.xy=(c.xy-.5)*1.9; pS=(w.x*(az*a.x+ay*a.y)+w.z*(ax*b.x+ay*b.y)+w.y*(ax*c.x+az*c.y))*(1.-gL); }`)
    .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
 normal=normalize(normal+pS);`).replace('#include <aomap_fragment>', OMBRA_VIVA('1.15', '.30', '1.10,1.,.94') + `
 reflectedLight.indirectDiffuse*=.26+.74*vC.w; reflectedLight.directDiffuse*=.55+.45*vC.w;`).replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
 { float l=vQ.y*10., f=l>.3?vn(vec2(vO.x*1.1+vO.z*1.1,l*.62-uT*.80))*.65+vn(vec2(vO.x*2.9-vO.z*2.3,l*1.5-uT*1.6))*.35:vn(vO.xy*.55+vec2(uT*.13,-uT*.22)+vO.zz*.4)*.65+vn(vO.xy*1.6-vec2(uT*.21,uT*.4))*.35, k=1.+.45*vE;
   totalEmissiveRadiance+=caldo(.40+.66*f+.20*smoothstep(.5,.8,vQ.x))*gL*k+vec3(.80,.15,.022)*pow(smoothstep(.03,.5,vQ.x),2.)*(1.-gL)*.36*(.6+.8*f)*k; }`); };
// a thread of smoke from every mouth
const fumoM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uT: timeU, tNz: rumoreU }, vertexShader: vaporeM.vertexShader, fragmentShader: vaporeM.fragmentShader.replace('*.95;', '*.62;') }), BOCCHE = { camino_a: [[1.48, 17.0, -0.88, 1]], camino_b: [[-4.19, 12.8, -0.24, 0.85], [4.45, 7.9, 0.89, 0.6]], camino_c: [[0, 7.0, -0.57, 1.15]] };
semeDi(98, () => [neraM, colaM, lavicaM, fumoM]);

// ---------- where everything stands: name, metre, to the side (0: across the road), how much it turns towards who arrives, size, seen in a mirror ----------
const POSTI = [['c2', 2733, 19.6, 0, 1, 0], ['c1', 2769, 19.6, 0, 1, 0], ['c3', 2805, 19.6, 0, 1, 1], ['c4', 2841, 19.6, 0, 1, 0], ['c1', 2733, -19.6, 0, 1, 1], ['c4', 2769, -19.6, 0, 1, 0], ['c2', 2805, -19.6, 0, 1, 0], ['c3', 2841, -19.6, 0, 1, 0], ['c1', 2893, -19.8, 0, 1, 0], ['c2', 2928, -19.8, 0, 1, 1], ['ponte', 2872, 0, 0, 1, 0], ['organo', 2936, 0, 0, 1, 0]];
const RIVI = [[-1, 2716, 2946], [1, 2716, 3003]]; // the streams of lava at the foot of the walls: side, from, to

function posa() { const g = new THREE.Group(), D = {}, C = {}; g.name = 'terranera';
  for (const [n, s, u, gira, k, sp] of POSTI) { const p = worldAt(s, u), h = pathAt(s, q).h, sd = Math.sign(u); _o.position.set(p.x, roadY(s), p.z); _o.rotation.set(0, u ? h - sd * (PI / 2 + gira) : h + PI, 0); _o.scale.setScalar(k); _o.updateMatrix();
    if (n !== 'organo') { const pe = (roadY(s + 12) - roadY(s - 12)) / 24; _h.identity(); if (u) _h.elements[1] = -sd * pe; else _h.elements[9] = -pe; _o.matrix.multiply(_h); } /* the foot of the wall follows the slope of the road; the columns stay upright */
    const o = { s, u, r: n === 'organo' ? 78 : u ? 30 : 24, m: _o.matrix.clone() }, nn = sp ? n + '_s' : n; (D[nn] ||= []).push(o); if (CASE['lava_' + nn]) (C['lava_' + nn] ||= []).push(o); }
  const P = [], Q = [], A = [], I = []; for (const [l, da, a] of RIVI) { const z = P.length / 3; let k = 0; for (let s = da; s <= a; s += 4, k++) { const t = sstep(da, da + 14, s) * sstep(a, a - 14, s); for (let j = 0; j < 4; j++) { const w = worldAt(s, l * (15.1 + 4.4 * t * j / 3)); P.push(w.x, roadY(s) - 0.06, w.z); Q.push(j / 3, s / 8.5 + 400); A.push(0.72, 0, 0.5, 1); } if (k) for (let j = 0; j < 3; j++) { const e = z + k * 4 + j - 4; I.push(e, e + 1, e + 4, e + 1, e + 5, e + 4); } } }
  const S_ = {}, a_ = [], b_ = [], v = new THREE.Vector3(); let i_ = 0; for (const [n, s, u, gira, k] of CAMINI) { const p = worldAt(s, u), h = pathAt(s, q).h, pe = (roadY(s + 12) - roadY(s - 12)) / 24, x0 = p.x, z0 = p.z, y = Math.max(heightAt(s, u), lavaY(s) - 0.3); _o.position.set(0, 0, 0); _o.rotation.set(0, h - Math.sign(u) * (PI / 2 + gira), 0); _o.scale.setScalar(k); _o.updateMatrix(); _h.identity(); _h.elements[1] = pe * Math.sin(h); _h.elements[9] = pe * Math.cos(h); _h.setPosition(x0, y, z0); /* its foot lies on the slope, the tower stays upright */ const m = _h.clone().multiply(_o.matrix); (S_[n] ||= []).push({ s, u, r: 30, m });
    for (const [x, y1, z, g1] of BOCCHE[n] || []) { v.set(x, y1, z).applyMatrix4(m); for (let j = 0; j < 4; j++, i_++) { a_.push(v.x, v.y, v.z, j / 4 + (i_ * 0.618) % 0.2); b_.push((15 + 5 * ((i_ * 0.37) % 1)) * g1, 3.1 * g1 * k, 0.085, 3 + 4 * ((i_ * 0.71) % 1)); } } }
  const f0 = new THREE.PlaneGeometry(2, 2), fg = new THREE.InstancedBufferGeometry(); fg.setIndex(f0.index); fg.setAttribute('position', f0.attributes.position); fg.setAttribute('uv', f0.attributes.uv); fg.setAttribute('aP', new THREE.InstancedBufferAttribute(new Float32Array(a_), 4)); fg.setAttribute('aQ', new THREE.InstancedBufferAttribute(new Float32Array(b_), 4)); fg.instanceCount = i_; const U = new THREE.Mesh(fg, fumoM); U.frustumCulled = false; U.renderOrder = 5; U.visible = false; U.userData.keep = U.userData.vivo = U.userData.subito = true; g.add(U);
  const r = new THREE.BufferGeometry(); r.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); r.setAttribute('aQ', new THREE.Float32BufferAttribute(Q, 2)); r.setAttribute('aC', new THREE.Float32BufferAttribute(A, 4)); r.setIndex(I); const R = new THREE.Mesh(r, colaM); R.userData.keep = R.userData.vivo = true; g.add(R);
  N = { g, R, U, file: [...Object.entries(S_).map(([n, L]) => new Fila(n, L, 92, g, lavicaM, CASE, 400)), ...Object.entries(D).map(([n, L]) => new Fila(n, L, 1e9, g, neraM, CASE)), ...Object.entries(C).map(([n, L]) => { const f = new Fila(n, L, 1e9, g, colaM, CASE); f.V.castShadow = f.V.receiveShadow = false; return f; })] }; golaR.value.set(RIVI[0][1], RIVI[0][2], RIVI[1][2]); scene.add(g); }
export function neraVia() { if (!N) return; scene.remove(N.g); for (const f of N.file) f.via(); N.R.geometry.dispose(); N.U.geometry.dispose(); golaR.value.setScalar(1e9); N = null; }
export function neraTick(dt, st, attivo) { if (!attivo || !pronto || GIRO) { if (N) neraVia(); return; } if (!N) posa(); const s = st.s, p = worldAt(s + 4, st.u || 0), v = sstep(NERA[0][0] - 24, NERA[0][0], s) * sstep(NERA[0][1] + 10, NERA[0][1] - 16, s); uKa.value.set(p.x, p.z, lerp(uKa.value.z, v, 1 - Math.exp(-dt * 3))); for (const f of N.file) f.tick(s); N.R.visible = s > 2300 && s < 3040; N.U.visible = s > 1980 && s < 2700; }
