// The Jazz course: a giant accordion laid across the boulevard, and the road goes over it. While nobody is near it breathes with the band; when a kart comes it fills its lungs, and under the
// wheels the bellows open wide: every fold that goes by sings a note of the chord that is being played. At the crest it throws you into the air, higher from the middle. The two cases and the
// leather strap come from Blender (art/blender/fisarmonica.py); the bellows are made here, fold by fold, because they never stand still.
import * as THREE from 'three';
import { RUMORE, clamp, isMobile, lerp, pathAt, roadY, rumoreU, worldAt } from './core.js';
import { loadModel, build } from './modelli.js';
import { aggiungi } from './salti_pista.js';
import { nota } from './note.js';
import { semeDi } from './lesto.js';

export const FISA = { s: 1660, cassa: 9, cima: 40, fine: 80 }; // where it begins; metres from there: the end of the first case, the crest of the open bellows, the end of the second case
const H0 = 1.5, LR = 7, W = 12.4, R = 1.1, CHIUSA = 26, APERTA = 62, NP = 30, NR = NP * 2, LATO = 1.16, CURVA = 0.17, PI2 = Math.PI * 2; // height of the cases and length of their slope; half the width of the bellows, their round corners; how long they are; folds; how wide is the side of a fold; how much they are rounder in the middle
const D = {}, tp = {}, uR = { value: -99 }, uG = { value: 0 }, uA = { value: 0 }; let chiesto = null, pronta = false, X = null;
export const fisaLoad = () => chiesto ||= Promise.all(['a', 'b'].map(id => loadModel('jazz_fisa_' + id).then(d => { D[id] = d; }))).then(() => { pronta = true; }).catch(e => { chiesto = null; throw e; });
const lis = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
// how high is its back, f metres from the beginning, x from the middle
function quota(f, x = 0) { if (!X || f <= 0) return 0; if (f < FISA.cassa) return H0 * lis(f / LR); const z = f - FISA.cassa; if (z < X.L) return H0 + X.H * (0.5 - 0.5 * Math.cos(PI2 * z / X.L)) * (1 - CURVA * (x / W) ** 2); return H0 * lis((FISA.cassa - z + X.L) / LR); }

// ---------- the bellows ----------
// the line around a fold, from the ground on one side to the ground on the other: where (x), at what height (0 the ground, .5 half of the wall, 1 its top, 2 the round corner, 3 the back), which way it looks
const GIRO_ = [[-W, 0, -1, 0], [-W, .5, -1, 0], [-W, 1, -1, 0], [-W + R * .293, 2, -.707, .707], ...[-1, -.62, -.24, .24, .62, 1].map(q => [q * (W - R), 3, 0, 1]), [W - R * .293, 2, .707, .707], [W, 1, 1, 0], [W, .5, 1, 0], [W, 0, 1, 0]], K = GIRO_.length;
const manticeM = new THREE.MeshStandardMaterial({ roughness: 0.78 }); manticeM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uR, uG, uA }); sh.vertexShader = 'attribute vec4 aF; varying vec4 vF;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vF=aF;');
  sh.fragmentShader = 'uniform float uR, uG, uA; varying vec4 vF;\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  { float v=clamp(vF.y,0.,1.), su=1.-v, w=fwidth(vF.x)*1.3; vec3 c=mix(vec3(.016,.030,.105),vec3(.030,.066,.185),su);
    vec2 g=vec2(vF.x/.72,v*2.); g.x+=.5*mod(floor(g.y),2.); float d=length(vec2((fract(g.x)-.5)*.72,(1.-fract(g.y))*.60)), a=atan((fract(g.x)-.5)*.72,(1.-fract(g.y))*.60);
    float l=max(1.-smoothstep(.012,.012+w,abs(d-.345)),max(.8*(1.-smoothstep(.007,.007+w,abs(d-.235))),.55*(1.-smoothstep(.006,.006+w,abs(sin(a*4.))*d*.25))*step(d,.235)*step(.05,d)));
    c=mix(c,vec3(.52,.35,.12),l*.72*(1.-smoothstep(.05,.20,w))+.10*smoothstep(.05,.20,w)); c*=mix(mix(.12,.36,uA),1.,pow(su,.75));
    diffuseColor.rgb=mix(c,vec3(.78,.57,.24),step(.5,vF.w)); }`).replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n roughnessFactor=mix(roughnessFactor,.34,step(.5,vF.w));')
  .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
  { float z=vF.z-uR; totalEmissiveRadiance+=vec3(1.,.56,.17)*uG*exp(-z*z*.16)*(.12+.88*clamp(vF.y,0.,1.))*(1.-step(.5,vF.w)); }`); }; manticeM.customProgramCacheKey = () => 'mantice';
function soffietto() { const A = [], ix = [], n = (NR + NP - 1) * 2 * K; let o = 0; const giro = [0]; for (let k = 1; k < K; k++) giro.push(giro[k - 1] + (k < 3 || k > K - 3 ? 1.3 : k === 3 || k === 4 || k === K - 4 || k === K - 3 ? 0.84 : Math.abs(GIRO_[k][0] - GIRO_[k - 1][0]))); // metres along that line: the pattern is not stretched
  const fascia = (a, b) => { for (const r of [a, b]) for (let k = 0; k < K; k++) A.push(giro[k], ...r); for (let k = 0; k < K - 1; k++) { const p = o + k, q = p + K; ix.push(p, q, p + 1, p + 1, q, q + 1); } o += 2 * K; };
  for (let j = 0; j < NR; j++) fascia([j & 1, j / 2, 0], [(j + 1) & 1, (j + 1) / 2, 0]); for (let i = 1; i < NP; i++) fascia([0, i, 1], [0, i, 1]); // the two sides of every fold, and the gilded tape along its edge
  const g = new THREE.BufferGeometry(), p = new THREE.BufferAttribute(new Float32Array(n * 3), 3), m = new THREE.BufferAttribute(new Float32Array(n * 3), 3); p.setUsage(THREE.DynamicDrawUsage); m.setUsage(THREE.DynamicDrawUsage); g.setAttribute('position', p); g.setAttribute('normal', m); g.setAttribute('aF', new THREE.Float32BufferAttribute(A, 4)); g.setIndex(ix); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(0, 3, 40), 46);
  const o_ = new THREE.Mesh(g, manticeM); o_.castShadow = o_.receiveShadow = true; o_.frustumCulled = false; o_.userData.keep = o_.userData.vivo = true; o_.userData.mia = 1; return o_; }
const cF = Float32Array.from({ length: NR + 1 }, (_, j) => 0.5 - 0.5 * Math.cos(PI2 * j / NR)), cX = GIRO_.map(g => 1 - CURVA * (g[0] / W) ** 2);
function piega() { const G = X.m.geometry, p = G.attributes.position.array, n = G.attributes.normal.array, pa = X.L / NR, d = Math.sqrt(Math.max(0.03, LATO * LATO - pa * pa)); let i = 0;
  const riga = (c, z, e, nz, ny) => { for (let k = 0; k < K; k++) { const [x, t, mx, my] = GIRO_[k], h = H0 + X.H * c * cX[k], y = t === 3 ? h : t === 2 ? h - R * 0.293 : t * (h - R); p[i] = x + e * mx; p[i + 1] = Math.max(0.04, y + e * my); p[i + 2] = z; const q = -(ny + nz * cX[k] * my), l = 1 / Math.hypot(mx * pa, my * pa, q); n[i] = mx * pa * l; n[i + 1] = my * pa * l; n[i + 2] = q * l; i += 3; } };
  for (let j = 0; j < NR; j++) { const a = j & 1 ? -d : 0, b = j & 1 ? 0 : -d, dh = X.H * (cF[j + 1] - cF[j]); riga(cF[j], FISA.cassa + pa * j, a, dh, b - a); riga(cF[j + 1], FISA.cassa + pa * (j + 1), b, dh, b - a); }
  const t = Math.min(0.10, pa * 0.3); for (let j = 2; j < NR; j += 2) { const dh = X.H * (cF[Math.min(NR, j + 1)] - cF[j - 1]) / 2; riga(cF[j], FISA.cassa + pa * j - t, 0.05, dh, 0); riga(cF[j], FISA.cassa + pa * j + t, 0.05, dh, 0); }
  G.attributes.position.needsUpdate = G.attributes.normal.needsUpdate = true; uA.value = X.a; if (X.b) X.b.position.z = FISA.cassa + X.L; }

// ---------- mother-of-pearl, and the buttons that play by themselves ----------
const perlaM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.3 }); perlaM.onBeforeCompile = sh => { sh.uniforms.tNz = rumoreU; sh.vertexShader = 'varying vec3 vPe;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vPe=position;');
  sh.fragmentShader = RUMORE + 'varying vec3 vPe;\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  { vec2 p=vPe.xz*.34+vPe.y*vec2(.31,.22); float a=vn(p*1.3), b=vn(p*2.7+a*2.4), o=.5+.5*sin(6.283*(b*1.3+a)), nv=abs(dot(normalize(vNormal),normalize(vViewPosition)));
    vec3 c=mix(vec3(.66,.56,.42),vec3(.84,.76,.62),o); c+=.045*cos(6.283*(o*.8+nv*1.3+vec3(0.,.33,.67))); diffuseColor.rgb*=c; }`); }; perlaM.customProgramCacheKey = () => 'perla';
const bottoneM = new THREE.MeshStandardMaterial({ roughness: 0.24 }), NB = 18, spento = new THREE.Color(0.66, 0.60, 0.50), acceso = new THREE.Color(2.6, 1.55, 0.60), cB = new THREE.Color(), MB = new THREE.Matrix4();
function bottoni() { const g = new THREE.LatheGeometry([[0, .36], [.18, .345], [.30, .30], [.37, .22], [.385, .12], [.385, 0]].map(([x, y]) => new THREE.Vector2(x, y)).reverse(), 20); g.rotateX(-Math.PI / 2); const m = new THREE.InstancedMesh(g, bottoneM, NB); for (let i = 0; i < NB; i++) { m.setMatrixAt(i, MB); m.setColorAt(i, spento); } m.frustumCulled = false; m.userData.keep = m.userData.vivo = true; m.userData.mia = 1; return m; }
semeDi(91, () => [manticeM, perlaM, bottoneM]);

aggiungi('mantice', 80, function* (grp, items, s0, v, x) {
  const G = new THREE.Group(), p = worldAt(s0, 0); pathAt(s0, tp); G.position.set(p.x, roadY(s0), p.z); G.rotation.y = tp.h; G.userData.vivo = G.userData.keep = true;
  X = { G, a: 0, av: 0, k: 0, kv: 0, L: CHIUSA, H: 2.4, i: -1, m: 0, P: new Float32Array(NB), sol: -1, n: -1, f: -99 }; X.m = soffietto(); G.add(X.m); yield; monta(); piega(); grp.add(G); yield;
  const su = { kind: 'ramp', tipo: 'mantice', u: 0, H: 5, W: 24, viva: true, vola: () => {} };
  items.push({ ...su, s: s0, L: FISA.cima, salto: 0.8, prof: (z, T, q = 0) => quota(z, q) }, { ...su, s: s0 + FISA.cima, L: FISA.fine - FISA.cima, used: true, prof: (z, T, q = 0) => quota(FISA.cima + z, q) }); // up to the crest, which throws; and down the other side, for whoever is too slow to fly over it
  for (const [f, h] of [[52, 11.2], [63, 11.6], [74, 10.6]]) { const q = worldAt(s0 + f, 0), m = x.makeMillet(); m.position.set(q.x, roadY(s0 + f) + h, q.z); grp.add(m); items.push({ kind: 'millet', m, s: s0 + f, u: 0, air: h }); } });
function monta() { if (X.c || !pronta) return; const c = X.c = build(D.a, { mats: { perla: perlaM } }), d = X.b = build(D.b, { mats: { perla: perlaM } }); for (const g of [c, d]) g.traverse(o => { o.userData.keep = o.userData.vivo = true; }); X.bo = bottoni(); X.G.add(c, d, X.bo); }

// fai: respiro(how loud), sospiro(how loud), piega(which fold, out of how many). Gives back how loud the band stays meanwhile (0: it is not our turn)
export function fisaTick(dt, st, bots, corre, fai, b) { if (!X || !X.G.parent?.parent) return 0; const f = st.s - FISA.s; if (f < -520 || f > 200) return 0; if (!X.c) monta();
  let m = 0; const vede = (q, v) => { if (q > -Math.max(24, v * 0.95) && q < FISA.fine - 6) m = Math.max(m, q > 2 ? 1 : 0.45); }; if (corre) { vede(f, st.v); for (const o of bots) if (o.on) { const q = o.s - FISA.s; vede(q, o.v); if (q > 33 && q < 37 && X.k < 0.3 && X.kv < 1) X.kv = 9; } }
  const forte = clamp(1.1 - Math.abs(f - 20) / 130, 0, 1); if (m && !X.m0 && forte) fai.respiro(forte); if (!m && X.m0 && forte) fai.sospiro(forte * 0.8); X.m0 = m;
  const w = m > X.a ? 8.5 : 3.4; X.av += ((m - X.a) * w * w - 2 * w * X.av) * dt; X.a = clamp(X.a + X.av * dt, 0, 1.06); X.kv -= (170 * X.k + 11 * X.kv) * dt; X.k += X.kv * dt;
  const r = (1 - X.a) * Math.sin(b * Math.PI / 4); X.L = lerp(CHIUSA, APERTA, X.a) + 1.8 * r; X.H = lerp(2.5, 7, X.a) + 0.55 * r + X.k; piega();
  const su = corre && !st.air && f > 0 && f < FISA.cima + 2, z = (f - FISA.cassa) / X.L * NP; if (su && X.f < FISA.cima - 6 && f >= FISA.cima - 6) X.kv = 9; X.f = f; // at the crest it swells under the wheels
  if (su && z >= 0) { const i = Math.floor(z); if (i !== X.i) { X.i = i; fai.piega(i); } uR.value = z; } uG.value += ((su && z > -1 ? 1 : 0) - uG.value) * (1 - Math.exp(-dt * (su ? 14 : 3))); if (!su) uR.value += dt * 26; // the light goes on along the folds by itself
  if (f > -16 && f < FISA.fine + 2 && !st.air && Math.abs(st.u) > 9.6) st.u += (Math.sign(st.u) * 9.6 - st.u) * (1 - Math.exp(-dt * 6)); // between its two towers, not through them
  if (X.bo && f < 12) { const q = Math.floor(b * 2), P = X.P; if (q !== X.sol) { X.sol = q; for (let i = 0; i < NB; i++) if ((Math.imul(q * 31 + i * 7 + 5, 2654435761) >>> 28) < 3) P[i] = 1; } for (let i = 0; i < NB; i++) { P[i] = Math.max(0, P[i] - dt * 3.4); const e = Math.min(1, P[i] * 1.6), sd = i < 9 ? 1 : -1, j = i % 9; X.bo.setMatrixAt(i, MB.makeTranslation(sd * 14.1 + (j % 3 - 1) * 1.3, 1.62 + Math.floor(j / 3) * 1.02, 1.22 + 0.17 * e)); X.bo.setColorAt(i, cB.copy(spento).lerp(acceso, e)); } X.bo.instanceMatrix.needsUpdate = X.bo.instanceColor.needsUpdate = true; }
  const n = Math.floor(b); if (corre && n !== X.n && f > -190 && f < 30) { X.n = n; if (n % 2) nota(FISA.s + FISA.cassa + X.L * 0.5, (n & 2 ? 1 : -1) * 6, X.H + 2.5, { v: 7, verso: n & 2 ? 6 : -6, su: 7, k: 1.35, dura: 3 }); }
  return f > -12 && f < FISA.fine + 10 ? 0.6 : 0; }
export const fisaProva = () => X && { a: X.a, L: X.L, H: X.H, k: X.k, f: X.f, quota };
