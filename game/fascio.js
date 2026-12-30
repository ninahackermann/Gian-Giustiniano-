// The last stretch of the lighthouse: the great lamp at the end of the road stops turning and points at the ground in front of the karts. A pool of light waits
// on the road, then it runs along with the kart, swaying from side to side: who stays inside it goes faster, and every second in the light is worth points.
import * as THREE from 'three';
import { worldAt, roadY, clamp, lerp, sstep, GFX, rumoreU } from './core.js';
import { NOISE, timeU } from './strade.js'; import { aggiungi } from './salti_pista.js'; import { faroGrande } from './paesaggi.js';
import { SCENE } from './core.js';

const LOW = GFX === 'risparmio', DA = 3604, A = 4238, FINE = 4350, W = 4.7, L = 13, AVANTI = 7.5; // where it begins and ends; half width and half length of the pool, how far ahead of the kart its middle is
// where the light goes: two slow waves, never quicker than a finger can follow
export const luce = s => (5.1 * Math.sin((s - DA) / 45) + 1.5 * Math.sin((s - DA) / 21)) * sstep(DA, DA + 50, s) * sstep(FINE, A, s);
aggiungi('fascio', 72, function* (grp, items, s0, v, extras) { for (const d of [22, 58]) { const s = s0 + d, u = luce(s), m = extras.makeMillet(), p = worldAt(s, u); m.position.set(p.x, roadY(s) + 1, p.z); grp.add(m); items.push({ kind: 'millet', m, s, u }); } });

const U = { uT: timeU, tNz: rumoreU, uK: { value: 0 }, uD: { value: 0 }, uLen: { value: 800 }, uA: { value: new THREE.Vector3() }, uB: { value: new THREE.Vector3() }, uE1: { value: new THREE.Vector3() }, uE2: { value: new THREE.Vector3() } }, luminoso = o => new THREE.ShaderMaterial(Object.assign({ transparent: true, depthWrite: false, fog: false, uniforms: U, blending: THREE.AdditiveBlending }, o)), per = { side: THREE.DoubleSide, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.DstColorFactor, blendDst: THREE.OneFactor }; // per: what is below gets brighter, as if it were really lit
// the shaft of light, from the lamp to the road
const raggioM = luminoso({ side: THREE.DoubleSide, vertexShader: 'uniform vec3 uA,uB,uE1,uE2; varying vec3 vN,vP; varying float vT; void main(){ float t=position.z; vN=uE1*position.x+uE2*position.y; vP=mix(uA,uB,t)+vN*mix(2.8,4.5,t); vT=t; gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.); }',
  fragmentShader: 'uniform vec3 uA,uB; uniform float uK,uLen,uT; varying vec3 vN,vP; varying float vT;\n' + NOISE + `void main(){ vec3 ax=normalize(uB-uA), v=cameraPosition-vP; v-=ax*dot(v,ax); float e=abs(dot(normalize(v),normalize(vN))), m=(1.-vT)*uLen, n=vn(vec2(m*.055+uT*.45,dot(vN,vec3(1.7,2.3,1.1))+uT*.1))*.6+vn(vec2(m*.21+uT*.9,vN.y*3.))*.4;
  float a=pow(e,1.7)*smoothstep(1.,13.,m)*mix(.20,.85,smoothstep(20.,520.,m))*(.60+.80*n); gl_FragColor=vec4(vec3(1.,.88,.60),a*uK);\n#include <colorspace_fragment>\n}` });
// the pool on the road: first what is there gets brighter, then a veil of warm light with the rings of the lens
const VP = 'attribute vec2 aQ; varying vec2 vQ; void main(){ vQ=aQ; gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); }', FP = c => 'uniform float uK,uD,uT; varying vec2 vQ;\n' + NOISE + `void main(){ float r=length(vQ), a=smoothstep(1.,.86,r), bo=smoothstep(.55,.88,r)*a, n=vn(vQ*3.+vec2(uT*.4,0.)); ${c} }`;
const pozza1M = luminoso({ vertexShader: VP, fragmentShader: FP('gl_FragColor=vec4(vec3(1.,.93,.74)*(a*(.80+.20*bo)*uK),1.);'), ...per }), pozza2M = luminoso({ side: THREE.DoubleSide, vertexShader: VP, fragmentShader: FP('float an=.5+.5*cos(r*27.-uT*1.2); gl_FragColor=vec4(vec3(1.,.77,.42)*(a*(.13+.05*uD+.15*bo+.035*an+.09*n)*uK),1.);') });
// a glow on the kart that is in the light, and the dazzle of the lamp
const quadroV = 'uniform float uM; varying vec2 vQ; void main(){ vQ=position.xy*2.; vec4 q=modelViewMatrix*vec4(0.,0.,0.,1.); q.xy+=position.xy*vec2(length(modelMatrix[0].xyz),length(modelMatrix[1].xyz)); gl_Position=projectionMatrix*q; }';
const kartM = luminoso({ vertexShader: quadroV, fragmentShader: 'uniform float uK,uD; varying vec2 vQ; void main(){ float r=length(vQ); gl_FragColor=vec4(vec3(1.,.90,.66)*(.40*uD*uK*smoothstep(1.,.25,r)),1.); }', depthTest: false, ...per });
const lampoM = luminoso({ vertexShader: quadroV, fragmentShader: 'uniform float uK,uD,uT; varying vec2 vQ; void main(){ float r=length(vQ), an=atan(vQ.y,vQ.x), b=smoothstep(1.,.0,r), st=pow(.5+.5*cos(an*6.+.35),26.)*.5+pow(.5+.5*cos(an*14.+uT*.2),14.)*.22, l=exp(-r*7.5)*1.5+exp(-r*2.6)*.20+st*exp(-r*3.4)*b; gl_FragColor=vec4(vec3(1.,.93,.74)*(l*b*uK*(.45+.75*uD)),1.);\n#include <colorspace_fragment>\n}' });

const NS = LOW ? 14 : 22, NU = 8, F = { g: null, k: 0, sc: 0, t: 0, tot: 0, passo: 0, n: 0, via: 0, on: false, fatto: false };
function crea(scene) { const g = F.g = new THREE.Group(), tieni = (geo, m, ord) => { const o = new THREE.Mesh(geo, m); o.frustumCulled = false; o.renderOrder = ord; o.userData.keep = true; g.add(o); return o; };
  const c = new THREE.CylinderGeometry(1, 1, 1, 26, 1, true).rotateX(-Math.PI / 2).translate(0, 0, 0.5); { const p = c.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, p.getZ(i) < 0.5 ? 0 : 1); } F.raggio = tieni(c, raggioM, 7);
  const q = new THREE.BufferGeometry(), P = new Float32Array((NS + 1) * (NU + 1) * 3), Q = [], I = []; for (let i = 0; i <= NS; i++) for (let j = 0; j <= NU; j++) { Q.push(j / NU * 2 - 1, i / NS * 2 - 1); if (i < NS && j < NU) { const a = i * (NU + 1) + j; I.push(a, a + 1, a + NU + 1, a + 1, a + NU + 2, a + NU + 1); } } q.setAttribute('position', new THREE.BufferAttribute(P, 3).setUsage(THREE.DynamicDrawUsage)); q.setAttribute('aQ', new THREE.Float32BufferAttribute(Q, 2)); q.setIndex(I); F.q = q;
  for (const m of [pozza1M, pozza2M]) { m.side = THREE.DoubleSide; m.polygonOffset = true; m.polygonOffsetFactor = -4; m.polygonOffsetUnits = -4; } tieni(q, pozza1M, 3); tieni(q, pozza2M, 3.1); const r = new THREE.PlaneGeometry(1, 1); F.kart = tieni(r, kartM, 8); F.kart.scale.set(10.5, 7.5, 1); F.lampo = tieni(r, lampoM, 7.5); F.lampo.scale.set(230, 230, 1); scene.add(g); }

const Z = new THREE.Vector3(), Y = new THREE.Vector3(0, 1, 0);
export const spinta = () => F.on ? 5.5 * F.d : 0; // metres a second more, in the light
export function fascioTick(dt, T, scene, st, car, attivo, corre, fai) { const G = faroGrande(), s = st.s, qui = attivo && s > DA - 260 && s < FINE + 60 && G; if (attivo && !F.g && s > DA - 800) { crea(scene); F.g.visible = false; SCENE.scopri(DA, F.g); } if (!qui) { if (F.on) { F.on = false; F.g.visible = false; if (G) G.children[2].visible = true; } return; }
  if (!F.g) crea(scene); if (!F.on) { F.on = true; F.g.visible = true; F.k = 0; F.d = 0; F.t = F.tot = F.passo = F.n = F.via = 0; F.sc = DA + AVANTI; F.fatto = F.detto = false; }
  // the pool waits at its place, runs with the kart, and at the end it flies ahead to the nest
  if (s > A) F.via = Math.min(1, F.via + dt / 1.5); const accesa = corre && s > DA - 235 && s < FINE - 4; F.k = lerp(F.k, accesa ? 1 : 0, 1 - Math.exp(-dt * (accesa ? 2.2 : 5))); F.g.visible = F.k > 0.01; G.children[2].visible = F.k < 0.5;
  F.sc = Math.max(DA + AVANTI, s + AVANTI) + (FINE - A - 24) * F.via * F.via * (3 - 2 * F.via); if (F.sc > FINE - 6) F.sc = Math.max(FINE - 6, s + AVANTI); const larga = 1 + 0.05 * Math.sin(T * 1.7);
  const P = F.q.attributes.position; for (let i = 0, k = 0; i <= NS; i++) { const z = F.sc + (i / NS * 2 - 1) * L, c = luce(z), y = roadY(z) + 0.075; for (let j = 0; j <= NU; j++, k++) { const w = worldAt(z, c + (j / NU * 2 - 1) * W * larga); P.setXYZ(k, w.x, y, w.z); } } P.needsUpdate = true;
  const m = worldAt(F.sc, luce(F.sc)); U.uB.value.set(m.x, roadY(F.sc) + 0.2, m.z); G.updateWorldMatrix(true, false); U.uA.value.set(0, 24.3, 0).applyMatrix4(G.matrixWorld); Z.subVectors(U.uB.value, U.uA.value); U.uLen.value = Z.length(); Z.normalize(); U.uE1.value.crossVectors(Z, Y).normalize(); U.uE2.value.crossVectors(U.uE1.value, Z); F.lampo.position.copy(U.uA.value);
  const d = Math.abs(st.u - luce(s + 2)), dentro = corre && s > DA - 4 && s < A && d < W - 0.5; F.d = lerp(F.d, dentro ? 1 : 0, 1 - Math.exp(-dt * (dentro ? 7 : 4))); U.uK.value = F.k; U.uD.value = F.d; F.kart.position.copy(car.position); F.kart.position.y += 1.2; F.kart.visible = F.d > 0.02;
  if (!corre) return; if (!F.detto && s > DA - 95) { F.detto = true; fai.chiama(); }
  if (s > DA && s < A) { F.tot += dt; if (dentro) { F.t += dt; if ((F.passo -= dt) < 0) { F.passo = 0.5; fai.nota(F.n++); } } else if (F.d < 0.3) { F.n = 0; F.passo = 0.12; } } else if (s >= A && !F.fatto) { F.fatto = true; fai.fine(F.t / Math.max(1, F.tot)); } }
