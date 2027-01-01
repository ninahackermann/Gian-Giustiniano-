// What happens in the rooms of the villa ("Cena con delitto"): a night train runs behind the windows of the dining room and everything shakes for three seconds; then, at the toast, a flash, and the candles go out.
// (Who does what while they are out, and everything that comes of it: villa_storia.js.) Here are also the things of each room that move: armours, wardrobe, bed, burners, chandeliers (vitaStanza, vitaTick).
import * as THREE from 'three';
import { CU } from './villa_casa.js';
import { Gente, genteLoad } from './villa_gente.js';
import { sstep, lerp, project } from './core.js';
import { rumore } from './rumori.js';
import { semeDi, segnaposto } from './lesto.js';
import { fornelli, saltiVia } from './villa_salti.js';
import { armature, biblioteca, indagine, indagineVia, FARE } from './villa_indagine.js';
import { letto, armadio, arredo, cielo, FARE_STORIA } from './villa_storia.js';
// the things of each room that move by themselves
const COSE = { passaggio: armature, biblioteca, soffitta: armadio, ballo: letto }, FA = { ...FARE, ...FARE_STORIA };
// ---------- what goes on: the train, the three seconds, the dark ----------
const E = { terr: -1, treno: -1, buio: -1, cadde: 0, luce: 1, T: 0, scossa: 0 }; export const scossa = () => E;
const S0 = { treno: 436, terr: 446, buio: 812 }; let G = {}, lamp = null, treno = null;
export const prova = () => lamp && [lamp.n, lamp.I.length, lamp.F.length, lamp.a.map(x => +x.toFixed(2)), lamp.fermo]; // (for the tests)
export const vitaLoad = () => Promise.all([genteLoad(), trenoFoto()]);
export function vitaVia() { saltiVia(); indagineVia(); G = {}; lamp = null; treno = null; daCapo(); CU.uW.value = 1; }
const daCapo = () => { Object.assign(E, { terr: -1, treno: -1, buio: -1, cadde: 0, luce: 1, scossa: 0 }); cielo.buio = -1; if (treno) for (const o of treno.L) o.visible = false; };
export function vitaStanza(id, giro, X) { try { const L = giro && id === 'salone' ? [] : COSE[id]?.(X) || []; if (L.length) { for (const p of L) { const q = p.m ? { s: p.m } : project(p.x, p.z, X.s); p.s = q ? q.s : X.s; } /* (m: what stands where the road goes round says at which metre it is) */ const g = new Gente(L); X.G.add(g.G); G[id] = g; } indagine(id, X); arredo(id, X); if (id === 'cucina') fornelli(X); if (id === 'sala') { lampadari(X); trenoDi(X).catch(e => console.warn('Villa treno', e)); } } catch (e) { console.warn('Villa vita', id, e); } }
export function vitaToglie(id, giro) { if (!(giro && id === 'salone')) delete G[id]; if (id === 'sala') lamp = treno = null; }
// the chandeliers of the dining room hang from the ceiling: when the house shakes each one swings on its hook, with the flames of its candles
const M = new THREE.Matrix4(), M2 = new THREE.Matrix4(), V = new THREE.Vector3(), R = new THREE.Euler();
function lampadari(X) { const I = X.rip.lampadario || [], D = X.h.dati?.lampadari || []; if (!I.length) return; const Y = X.h.box[4], n = I[0].count, base = I.map(m => Array.from({ length: n }, (_, i) => { const q = new THREE.Matrix4(); m.getMatrixAt(i, q); return q; })), perni = base[0].map(q => new THREE.Vector3().setFromMatrixPosition(q).setY(Y)); const al = X.al?.geometry.attributes.position, F = []; if (al) { const a = al.array.slice(); for (let i = 0; i < al.count; i++) for (let j = 0; j < n; j++) if (Math.hypot(a[i * 3] - perni[j].x, a[i * 3 + 2] - perni[j].z) < 17 && a[i * 3 + 1] > 112) F.push([i, j, a[i * 3], a[i * 3 + 1], a[i * 3 + 2]]); } lamp = { I, base, perni, n, al, F, a: Array(n).fill(0), b: Array(n).fill(0), w: Array(n).fill(0), u: Array(n).fill(0), fermo: true }; }
function dondola(dt, forza, T) { const L = lamp; if (!L) return; let moto = forza > 0; for (let j = 0; j < L.n; j++) { const f = 2.3 + 0.25 * ((j * 0.618) % 1); L.w[j] += (-f * f * L.a[j] - 0.26 * L.w[j] + forza * 0.95 * Math.sin(T * f * 1.02 + j * 1.9)) * dt; L.a[j] += L.w[j] * dt; L.u[j] += (-f * f * L.b[j] - 0.26 * L.u[j] + forza * 0.60 * Math.sin(T * f * 0.97 + j * 2.7 + 1)) * dt; L.b[j] += L.u[j] * dt; if (Math.abs(L.a[j]) + Math.abs(L.b[j]) + Math.abs(L.w[j]) > 0.004) moto = true; }
  if (!moto && L.fermo) return; L.fermo = !moto; const K = []; for (let j = 0; j < L.n; j++) { const p = L.perni[j]; M.makeRotationFromEuler(R.set(moto ? L.a[j] : 0, 0, moto ? L.b[j] : 0)); M.setPosition(p); M2.makeTranslation(-p.x, -p.y, -p.z); K.push(M.clone().multiply(M2)); } L.I.forEach((m, k) => { for (let j = 0; j < L.n; j++) m.setMatrixAt(j, M.copy(K[j]).multiply(L.base[k][j])); m.instanceMatrix.needsUpdate = true; }); if (L.al) { for (const [i, j, x, y, z] of L.F) { V.set(x, y, z).applyMatrix4(K[j]); L.al.setXYZ(i, V.x, V.y, V.z); } L.al.needsUpdate = true; } }
// the night train (foto/villa_treno.webp, made by art/blender/villa_treno.py): it is painted on the panes of the windows, each point where the eye sees it outside, in the garden. Three carriages, and in every compartment somebody
let fotoT = null; const trenoFoto = () => fotoT ||= new THREE.TextureLoader().loadAsync('foto/villa_treno.webp').then(t => { t.colorSpace = THREE.SRGBColorSpace; t.wrapS = THREE.RepeatWrapping; t.anisotropy = 2; return t; });
const LT = 600, HT = 120, YT = 66, XT = -396; // one carriage of the picture, in metres of the game; how high it starts; where the rails are
const trenoM = u => { const m = new THREE.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, vertexShader: 'varying vec3 vW; void main(){ vec4 p=vec4(position,1.);\n#ifdef USE_INSTANCING\n p=instanceMatrix*p;\n#endif\n p=modelMatrix*p; vW=p.xyz; gl_Position=projectionMatrix*viewMatrix*p; }',
    fragmentShader: `varying vec3 vW; uniform float uZ, uL, uT; uniform sampler2D tT;
void main(){ vec3 D=vW-cameraPosition; float t=(${XT.toFixed(1)}-cameraPosition.x)/min(-.001,D.x); vec2 p=(cameraPosition+D*t).zy; float q=uZ-p.x, y=(p.y-${YT.toFixed(1)}-.35*sin(uT*21.))/${HT.toFixed(1)}; if(q<0.||q>${(LT * 3).toFixed(1)}||y<0.||y>1.) discard;
 vec4 c=texture2D(tT,vec2(q/${LT.toFixed(1)},y)); float cal=smoothstep(.05,.30,c.r-c.b); c.rgb*=mix(1.5,2.7+.5*sin(uT*19.+floor(q/60.)*2.),cal); float a=mod(q,${LT.toFixed(1)}); c.rgb*=smoothstep(0.,7.,a)*smoothstep(${LT.toFixed(1)},${(LT - 7).toFixed(1)},a);
 gl_FragColor=vec4(c.rgb,c.a*uL);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
}` }); m.name = 'villa_treno'; return m; };
semeDi(102, () => [trenoM({ uZ: { value: -1e5 }, uL: { value: 0 }, uT: CU.uT, tT: { value: segnaposto } })]); // (made ready before the start, not when the train comes)
async function trenoDi(X) { const F = (X.rip.finestra || []).filter(m => /notte|luce/.test(m.material.name)); if (!F.length) return; const t = await trenoFoto(), u = { uZ: { value: -1e5 }, uL: { value: 0 }, uT: CU.uT, tT: { value: t } };
  const m = trenoM(u); const L = F.map(f => { const g = new THREE.BufferGeometry(); g.setAttribute('position', f.geometry.attributes.position); g.setIndex(f.geometry.index); const o = new THREE.InstancedMesh(g, m, f.count); o.instanceMatrix = f.instanceMatrix; o.frustumCulled = false; o.renderOrder = 2; o.userData.keep = o.userData.vivo = true; o.visible = true; X.G.add(o); return o; }); treno = { u, L }; }
// ---------- every frame ----------
let prima = 0; export function vitaTick(dt, T, st, visibile) { const s = st.s, e = E; e.T = T; if (!dt) return; if (s < prima - 250) daCapo(); prima = s; // («Gioca ancora»: everything from the start)
  // the train and the three seconds
  if (e.treno < 0 && s > S0.treno && s < 640) { e.treno = 0; rumore('treno', 0.55, 0.9); } if (e.treno >= 0) { e.treno += dt; if (treno) { const t = e.treno, z = 260 + t * 190, k = sstep(12.5, 11.8, t), v = k * sstep(330, 420, z) * sstep(2700, 2200, z); treno.u.uZ.value = z; treno.u.uL.value = k; for (const o of treno.L) o.visible = k > 0.001 && t < 12.5; CU.uM.value.r += v * (0.75 + 0.55 * Math.sin(t * 19.9)); CU.uM.value.g += v * (0.42 + 0.30 * Math.sin(t * 19.9)); CU.uM.value.b += v * 0.10; } }
  if (e.terr < 0 && s > S0.terr && s < 700) { e.terr = 0; rumore('vetri', 0.6); rumore('stoviglie', 0.5); } let sc = 0; if (e.terr >= 0 && e.terr < 3.2) { e.terr += dt; sc = sstep(0, 0.4, e.terr) * sstep(3.2, 2.3, e.terr); } e.scossa = sc; dondola(dt, sc, T); if (sc > 0) st.shake = Math.max(st.shake || 0, 0.13 * sc);
  // the dark: a flash, and all the candles go out while the glasses are in the air. Two seconds; and when they burn again the Count is asleep on his pudding
  if (e.buio < 0 && s > S0.buio && s < 900) { e.buio = 0; cielo.lampo = 1; rumore('tuono_vicino', 0.6); } let w = 1; if (e.buio >= 0) { const t0 = e.buio, t = e.buio += dt; w = t < 0.28 ? 1 : t < 0.40 ? lerp(1, NERO, (t - 0.28) / 0.12) : t < 2.05 ? NERO : lerp(NERO, 1, sstep(2.05, 2.45, t)); if (t0 < 0.70 && t >= 0.70) rumore('sussulto', 0.7); e.cadde = t > 2.2 ? 1 : 0; } cielo.buio = e.buio;
  if (sc) w *= 1 - 0.38 * sc * (0.5 + 0.5 * Math.sin(T * 27) * Math.sin(T * 11.3)); e.luce = w; CU.uW.value = w;
  const C = { dt, T, s }; for (const k in G) if (visibile(k)) { const g = G[k]; for (const p of g.L) if (p.fa) FA[p.fa](p, C); g.tick(dt, T, s - 24, s + (k === 'ballo' ? 480 : 300)); } }
const NERO = 0.06; // (how much of the candles is left in the dark)
