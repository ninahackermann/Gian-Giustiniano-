// The Jazz course, the giant drum kit that takes the whole street before the finish (asked by the player: "one goes over the drums and bounces, a bit of
// drumming"). One drives through the bass drum, up onto the snare, which rolls under the wheels, then from tom to tom as up a staircase, and onto the big
// cymbal: a full bar in the air, and back on the road. Beside the last tom, now on the left and now on the right, stands a kettle drum of copper: its mallet falls on the
// beat, and whoever is on it flies over the roofs for two seconds (asked by the player). Nobody can miss it, because it is as wide as the street; every landing falls on a beat of the song
// that is playing. Who lands in the middle of the lights, which stand somewhere else in every race, plays the perfect solo.
// The true shapes (lacquer, chrome, hammered copper, turned wood, bronze) come from Blender (batteria_forme.js); the ramp, the skins and the lights are made here; the sounds are ours
// too (art/suoni/batteria.py).







// where: the bass drum, the ramp, the pieces one lands on (metre, height over the road, radius, sound), the cymbal






// ---------- passi.js ----------
// The Jazz course, the steps on the road. While the two of them dance in the sky, the street under the wheels is the floor of a dancing school: on every beat of the song a pair of soles made of light
// is drawn on the stones a little ahead, joined to the one before by a row of dots, and the row swings from one side to the other. Who drives over them dances too: a ring opens under the wheels, like
// the rings under their shoes, the piano climbs one step of the chord of that moment, and eight in a row make the kart leap forward. Who only wants to look at the sky is left in peace: the steps go out.
// Everything is one drawing. What happens (notes, points, the push) is in game.js, PASSI.
import * as THREE from 'three';
import { RUMORE, SCENE, camera, clamp, dipinta, isMobile, lerp, pathAt, rendi, roadY, rumoreU, scene, sstep, worldAt } from './core.js';
import { PI, V, mx, unisci } from './mattoni.js';
import { aggiungi } from './salti_pista.js';
import { nota, notaOro } from './note.js';
import { ferroM, forma, formePronte, lampadine, pezzo, uBt, uColpo } from './batteria_forme.js';
import { build, loadModel } from './modelli.js';
import { semeDi } from './lesto.js';
// ---------- fisarmonica.js ----------
// The Jazz course: a giant accordion laid across the boulevard, and the road goes over it. While nobody is near it breathes with the band; when a kart comes it fills its lungs, and under the
// wheels the bellows open wide: every fold that goes by sings a note of the chord that is being played. At the crest it throws you into the air, higher from the middle. The two cases and the
// leather strap come from Blender (art/blender/fisarmonica.py); the bellows are made here, fold by fold, because they never stand still.
export const { FISA, fisaLoad, fisaTick, fisaProva } = (() => {
const FISA = { s: 1660, cassa: 9, cima: 40, fine: 80 }; // where it begins; metres from there: the end of the first case, the crest of the open bellows, the end of the second case
const H0 = 1.5, LR = 7, W = 12.4, R = 1.1, CHIUSA = 26, APERTA = 62, NP = 30, NR = NP * 2, LATO = 1.16, CURVA = 0.17, PI2 = Math.PI * 2; // height of the cases and length of their slope; half the width of the bellows, their round corners; how long they are; folds; how wide is the side of a fold; how much they are rounder in the middle
const D = {}, tp = {}, uR = { value: -99 }, uG = { value: 0 }, uA = { value: 0 }; let chiesto = null, pronta = false, X = null;
const fisaLoad = () => chiesto ||= Promise.all(['a', 'b'].map(id => loadModel('jazz_fisa_' + id).then(d => { D[id] = d; }))).then(() => { pronta = true; }).catch(e => { chiesto = null; throw e; });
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
  { float z=vF.z-uR; float v=clamp(vF.y,0.,1.); totalEmissiveRadiance+=vec3(1.,.52,.15)*uG*exp(-z*z*.34)*(.05+.95*v*v)*.85*(1.-step(.5,vF.w)); }`); }; manticeM.customProgramCacheKey = () => 'mantice';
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
const perlaM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.3 }); perlaM.onBeforeCompile = sh => { sh.uniforms.tNz = rumoreU; sh.vertexShader = 'varying vec4 vPe;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vPe=vec4(position,normal.y);');
  sh.fragmentShader = RUMORE + 'varying vec4 vPe;\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  { vec2 p=vPe.xz*.34+vPe.y*vec2(.31,.22); float a=vn(p*1.3), b=vn(p*2.7+a*2.4), o=.5+.5*sin(6.283*(b*1.3+a)), nv=abs(dot(normalize(vNormal),normalize(vViewPosition)));
    vec3 c=mix(vec3(.43,.345,.25),vec3(.70,.60,.47),o); c+=.055*cos(6.283*(o*.8+nv*1.3+vec3(0.,.33,.67))); diffuseColor.rgb*=c*mix(vec3(1.),vec3(.44,.385,.32),smoothstep(.45,.95,vPe.w)); }`); }; perlaM.customProgramCacheKey = () => 'perla';
const bottoneM = new THREE.MeshStandardMaterial({ roughness: 0.24 }), NB = 18, spento = new THREE.Color(0.66, 0.60, 0.50), acceso = new THREE.Color(2.6, 1.55, 0.60), cB = new THREE.Color(), MB = new THREE.Matrix4();
function bottoni() { const g = new THREE.LatheGeometry([[0, .36], [.18, .345], [.30, .30], [.37, .22], [.385, .12], [.385, 0]].map(([x, y]) => new THREE.Vector2(x, y)).reverse(), 20); g.rotateX(-Math.PI / 2); const m = new THREE.InstancedMesh(g, bottoneM, NB); for (let i = 0; i < NB; i++) { m.setMatrixAt(i, MB); m.setColorAt(i, spento); } m.frustumCulled = false; m.userData.keep = m.userData.vivo = true; m.userData.mia = 1; return m; }
semeDi(91, () => [manticeM, perlaM, bottoneM]);

aggiungi('mantice', 80, function* (grp, items, s0, v, x) {
  const G = new THREE.Group(), p = worldAt(s0, 0); pathAt(s0, tp); G.position.set(p.x, roadY(s0), p.z); G.rotation.y = tp.h; G.userData.vivo = G.userData.keep = true;
  X = { G, a: 0, av: 0, k: 0, kv: 0, L: CHIUSA, H: 2.4, i: -1, m: 0, P: new Float32Array(NB), sol: -1, n: -1, f: -99 }; X.m = soffietto(); G.add(X.m); yield; monta(); piega(); grp.add(G); yield;
  const su = { kind: 'ramp', tipo: 'mantice', u: 0, H: 5, W: 24, viva: true, oltre: 330, vola: () => {} };
  items.push({ ...su, s: s0, L: FISA.cima, salto: 0.8, prof: (z, T, q = 0) => quota(z, q) }, { ...su, s: s0 + FISA.cima, L: FISA.fine - FISA.cima, used: true, salto: 0.01 /* (nobody is thrown by its end) */, prof: (z, T, q = 0) => quota(FISA.cima + z, q) }); // up to the crest, which throws; and down the other side, for whoever is too slow to fly over it
  for (const [f, h] of [[52, 11.2], [63, 11.6], [74, 10.6]]) { const q = worldAt(s0 + f, 0), m = x.makeMillet(); m.position.set(q.x, roadY(s0 + f) + h, q.z); grp.add(m); items.push({ kind: 'millet', m, s: s0 + f, u: 0, air: h }); } });
function monta() { if (X.c || !pronta) return; const c = X.c = build(D.a, { mats: { perla: perlaM } }), d = X.b = build(D.b, { mats: { perla: perlaM } }); for (const g of [c, d]) g.traverse(o => { o.userData.keep = o.userData.vivo = true; }); X.bo = bottoni(); X.G.add(c, d, X.bo); }

// fai: respiro(how loud), sospiro(how loud), piega(which fold, out of how many). Gives back how loud the band stays meanwhile (0: it is not our turn)
function fisaTick(dt, st, bots, corre, fai, b) { if (!X || !X.G.parent?.parent) return 0; const f = st.s - FISA.s; if (f < -520 || f > 200) return 0; if (!X.c) monta();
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
const fisaProva = () => X && { a: X.a, L: X.L, H: X.H, k: X.k, f: X.f, quota };
return { FISA, fisaLoad, fisaTick, fisaProva }; })();

export const { TRATTI, passiVia, passiTick, passiStato } = (() => {
const P0 = 60 / 152, AVANTI = 5, N = 12, PUNTI = 4, TOCCA = 2.6, LARGO = 10, LUNGO = 17.5; // a beat; how many beats ahead they light up; how many pairs at once; dots between two; how near is near enough; the square a pair is drawn in (long, like every sign that is read from a car)
const TRATTI = [{ da: 2106, a: 2560, tinta: 0 }, { da: 2570, a: 2796, tinta: 1 }]; // under the tap number (gold), under the waltz (the colour of the stars)
const passiM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, premultipliedAlpha: true, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4, uniforms: { uT: { value: 0 }, uB: { value: 0 } },
  // aS: when it was born, when the wheels touched it (0 not yet), when it was missed (0 not), 0-1 the colour + 2 if it is a dot; aK: how the two feet stand (-1, 1), how many in a row so far
  vertexShader: 'attribute vec4 aS; attribute vec2 aK; varying vec2 vP; varying vec4 vS; varying vec2 vK; varying float vD; void main(){ vP=position.xy*vec2(10.,12.5); vS=aS; vK=aK; vec4 p=modelViewMatrix*instanceMatrix*vec4(position,1.); vD=-p.z; gl_Position=projectionMatrix*p; }',
  fragmentShader: `uniform float uT,uB; varying vec2 vP; varying vec4 vS; varying vec2 vK; varying float vD;
  float ell(vec2 p,vec2 r){ return (length(p/r)-1.)*min(r.x,r.y); }
  float suola(vec2 p,float e){ p.x-=.96*e; p.y-=.42*e*vK.x; float a=.13*e; p=mat2(cos(a),-sin(a),sin(a),cos(a))*p; p.x*=e; float punta=ell(p-vec2(-.03,.86+.10*p.x),vec2(.70-.10*smoothstep(.6,2.2,p.y),1.42)); vec2 q=abs(p-vec2(.02,-1.46))-vec2(.34,.28); float tacco=length(max(q,0.))+min(max(q.x,q.y),0.)-.20; return min(punta,tacco); }
  void main(){ float punto=step(1.5,vS.w), k=vS.w-2.*punto, nato=clamp((uT-vS.x)/.22,0.,1.), preso=vS.y>0.?(uT-vS.y):-1., perso=vS.z>0.?clamp((uT-vS.z)/.45,0.,1.):0., lon=smoothstep(92.,58.,vD), a=0., c=0.;
    vec3 col=mix(vec3(1.,.70,.26),vec3(.62,.74,1.),k); col=mix(col,vec3(1.,.86,.50),clamp(vK.y/8.,0.,1.)*.55);
    if(punto>.5){ float d=ell(vP/vec2(10.,12.5),vec2(.42)); float w=fwidth(d); a=smoothstep(w,-w,d)*(preso>0.?exp(-preso*3.):1.); c=.62*a; a*=.34; }
    else { float d=min(suola(vP,1.),suola(vP,-1.)), w=fwidth(d)+.012, pieno=smoothstep(w,-w,d), bordo=smoothstep(w*1.2+.05,.02,abs(d+.10)), alone=exp(-max(d,0.)*2.4)*step(-.02,d);
      float su=1.+.22*uB, giu=preso>0.?1.5*exp(-preso*3.4):1.; c=(pieno*.40+bordo*.42+alone*.13)*su*giu; a=(pieno*.46+alone*.06)*min(1.,giu);
      if(preso>0.&&preso<.95){ float e=preso/.95, r=length(vP*vec2(1.,.86)), q=.8+4.0*sqrt(e), z=1.-e, x=(r-q)/.20, y=(r-q*.62)/.22; c+=(exp(-x*x)*.62+exp(-y*y)*.24+.22*exp(-r*r*.5)*z)*z*z; } }
    float v=nato*(1.-perso)*lon; if(c*v<.004) discard; gl_FragColor=vec4(col*c,a)*v; /* (the colours are already those of the screen: light is laid over the picture as it is) */ }` }); passiM.name = 'passi';
let G = null, S, K, X = null; const M = new THREE.Matrix4(), O = new THREE.Vector3(), A = new THREE.Vector3(), B = new THREE.Vector3(), C = new THREE.Vector3(), tp = {}, QUANTI = N * (1 + PUNTI);
function passiVia() { if (!G) return; G.removeFromParent(); G.geometry.dispose(); G.dispose(); G = X = null; }
function crea() { const g = new THREE.PlaneGeometry(1, 1), at = n => { const a = new THREE.InstancedBufferAttribute(new Float32Array(QUANTI * n), n); a.setUsage(THREE.DynamicDrawUsage); return a; }; g.attributes.position.needsUpdate = true; /* (vista.js leaves it alone) */ g.setAttribute('aS', S = at(4)); g.setAttribute('aK', K = at(2)); for (let i = 0; i < QUANTI; i++) S.setX(i, 1e6);
  G = new THREE.InstancedMesh(g, passiM, QUANTI); G.instanceMatrix.setUsage(THREE.DynamicDrawUsage); G.frustumCulled = false; G.renderOrder = 2; G.userData = { keep: true, vivo: true, mia: 1 }; G.name = 'passi'; for (let i = 0; i < QUANTI; i++) G.setMatrixAt(i, M.makeScale(0, 0, 0)); scene.add(G); SCENE.scopri?.(TRATTI[0].da, G);
  X = { L: [], j: 0, tr: null, i: 0, n0: null, serie: 0, presi: 0, detto: false, prima: 0 }; }
// lays one of the squares on the road: s, u, how wide, how long
function posa(i, s, u, w, l) { const p = worldAt(s, u, O), dy = (roadY(s + 4) - roadY(s - 4)) / 8; pathAt(s, tp); A.set(-Math.cos(tp.h), 0, Math.sin(tp.h)); B.set(Math.sin(tp.h), dy, Math.cos(tp.h)).normalize(); C.crossVectors(A, B); M.makeBasis(A, B, C).scale(A.set(w, l, 1)).setPosition(p.x, roadY(s) + 0.05, p.z); G.setMatrixAt(i, M); }
// where the i-th one is, across the road: it starts from under the wheels, and the swings are slow (a whole one in six seconds: a finger that sways one centimetre) and get a little wider
const dove = i => { const t = X.tr, a = lerp(2.0, t.tinta ? 2.8 : 3.8, sstep(4, 20, i)); return clamp(X.verso * a * Math.sin(i * Math.PI * 2 / X.giro) + X.u0 * Math.exp(-i / 3), -6.2, 6.2); };
function passiTick(dt, T, st, corre, fai) {
  const s = st.s; if (!corre || s < TRATTI[0].da - 420 || s > TRATTI[1].a + 60) { if (G) passiVia(); return; } if (!G) crea();
  const b = fai.battito?.() ?? T / P0, n = Math.floor(b), P = P0 * (fai.battito?.() == null ? 1 : fai.passo()), e = b - n; passiM.uniforms.uT.value = T; passiM.uniforms.uB.value = Math.exp(-e * 4.5);
  const tr = TRATTI.find(t => s > t.da && s < t.a) || null; if (tr !== X.tr) { X.tr = tr; X.i = 0; X.L.length = 0; X.verso = Math.random() < 0.5 ? 1 : -1; X.giro = 14 + 3 * Math.random(); X.u0 = clamp(st.u, -4, 4); X.n = n; }
  // on every beat one more lights up
  if (tr && n !== X.n) { X.n = n; const z = X.L[X.L.length - 1], q = Math.max(s + Math.max(st.v, 24) * P * (AVANTI - e), z ? z.s + 8 : 0);
    if (q < tr.a) { const j = X.j = (X.j + 1) % N, o = { s: q, u: dove(X.i), j, k: X.i, fatto: false }; posa(j, o.s, o.u, LARGO, LUNGO); S.setXYZW(j, T, 0, 0, tr.tinta); K.setXY(j, X.i % 2 ? 1 : -1, X.serie);
      for (let d = 0; d < PUNTI; d++) { const c = N + j * PUNTI + d, f = (d + 1) / (PUNTI + 1); if (z && q - z.s < 40) { const m = 2.6 / (q - z.s), g = lerp(m, 1 - m, f); posa(c, lerp(z.s, q, g), lerp(z.u, o.u, g * g * (3 - 2 * g)), 0.62, 1.15); S.setXYZW(c, T, 0, 0, tr.tinta + 2); } else S.setX(c, 1e6); }
      X.L.push(o); X.i++; if (X.L.length > N) X.L.shift(); if (!X.detto && X.i > 4) { X.detto = true; fai.scritta('Segui i passi!', '#ffcf5a', 1500); } } }
  // the wheels
  for (const o of X.L) { if (o.fatto || s < o.s) continue; o.fatto = true; const si = Math.abs(st.u - o.u) < TOCCA && !st.fly && !st.glide && !(st.hopY > 0.9) && !(st.spin > 0) && s - o.s < 12;
    if (si) { X.serie++; X.presi++; S.setY(o.j, T); fai.preso(X.serie, (Math.ceil(b * 3 - 0.15) / 3 - b) * P0, tr ? tr.tinta : 0); if (X.serie % 8 === 0) fai.frase(X.serie / 8); } else { X.serie = 0; S.setZ(o.j, T); }
    for (const q of X.L) if (!q.fatto) K.setY(q.j, X.serie); for (let d = 0; d < PUNTI; d++) { const c = N + o.j * PUNTI + d; if (S.getX(c) < 1e5) S.setZ(c, T); } }
  G.instanceMatrix.needsUpdate = S.needsUpdate = K.needsUpdate = true; }
const passiStato = () => X && { serie: X.serie, presi: X.presi, i: X.i, L: X.L.map(o => ({ s: o.s, u: o.u, fatto: o.fatto })) }; // (for the tests)
return { TRATTI, passiVia, passiTick, passiStato }; })();

export const CASSA = 3697, SALITA = 3706, KIT = [{ s: 3738, h: 1.5, R: 13 }, { s: 3767.5, h: 3.2, R: 12.4, n: 'tom_a' }, { s: 3794.5, h: 4.9, R: 12.4, n: 'tom_b' }, { s: 3821.5, h: 6.6, R: 7.3, n: 'tom_c' }], PIATTO = { s: 3862, h: 8.2, R: 11, tocca: 3858, rolla: 0.075 }, FINE = 3925,
  TIMPANO = { s: 3826, u: 7.7, h: 6.6, R: 7.3, pende: 0.12, accanto: 7.3, L: 94, alto: 17.5 }; // the kettle drum: where, how much its skin leans towards the middle of the street, how far to the other side the last tom stands; how long and how high one flies
const YC = 9, RI = 17.9, LUNGA = 9, AP = [12.6, 4.4, 10.7], ACCENTO = 3740.5, V3 = THREE.Vector3; // the bass drum: height of its middle, inside, how deep; the opening: half of its width, where the arch begins, its top
export const suBatteria = (s, m = 0) => s > CASSA - 8 - m && s < PIATTO.s + 14 + m;
const orlo = u => KIT[0].s - Math.sqrt(Math.max(0, (KIT[0].R + 0.3) ** 2 - Math.min(Math.abs(u), KIT[0].R) ** 2)); // where the ramp meets the rim of the snare
const salitaH = (s, u) => { const k = clamp((s - SALITA) / (orlo(u) - SALITA), 0, 1); return (KIT[0].h + 0.22) * (0.35 * k + 0.65 * k * k * (3 - 2 * k)); };
aggiungi('batteria', FINE - SALITA, function* (grp, items) { items.push({ kind: 'ramp', tipo: 'batteria', s: SALITA, u: 0, L: 26, H: KIT[0].h, W: 31, salto: 0.5, viva: true, prof: (d, T, x) => d < orlo(x) - SALITA ? salitaH(SALITA + d, x) : KIT[0].h }); yield; });

// ---------- drawings ----------
const tela = (n, f) => { const t = dipinta(n, n, g => f(g, n)); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const cuoio = (g, n, seme) => { const f = g.createRadialGradient(n / 2, n / 2, n * 0.05, n / 2, n / 2, n * 0.52); f.addColorStop(0, '#fff6e0'); f.addColorStop(0.7, '#f3e2bd'); f.addColorStop(1, '#d9bd88'); g.fillStyle = f; g.fillRect(0, 0, n, n); let r = seme; const q = () => (r = r * 16807 % 2147483647) / 2147483647; for (let i = 0; i < 260; i++) { const x = q() * n, y = q() * n, a = n * (0.02 + 0.07 * q()), h = g.createRadialGradient(x, y, 0, x, y, a); h.addColorStop(0, q() < 0.5 ? 'rgba(150,112,62,.07)' : 'rgba(255,255,245,.10)'); h.addColorStop(1, 'rgba(255,240,210,0)'); g.fillStyle = h; g.fillRect(x - a, y - a, 2 * a, 2 * a); } };
// the mark of the band: a cockatiel seen from the side, with its crest up. (x, y): the middle of the medal, k: its radius
function marchio(g, x, y, k) { g.save(); g.translate(x, y); g.scale(k, k); g.lineJoin = g.lineCap = 'round'; const giro = (a, b, r, c) => { g.fillStyle = c; g.beginPath(); g.arc(a, b, r, 0, 7); g.fill(); };
  giro(0, 0, 1, '#c8963a'); giro(0, 0, 0.955, '#7d0f1b'); giro(0, 0, 0.90, '#e9c877'); giro(0, 0, 0.875, '#12333f'); g.save(); g.beginPath(); g.arc(0, 0, 0.875, 0, 7); g.clip();
  g.strokeStyle = 'rgba(233,200,119,.13)'; g.lineWidth = 0.035; for (let i = 0; i < 24; i++) { const a = i / 24 * 2 * PI; g.beginPath(); g.moveTo(0.2 * Math.cos(a), 0.2 * Math.sin(a)); g.lineTo(Math.cos(a), Math.sin(a)); g.stroke(); }
  // the crest: long feathers that bend backwards
  for (const [a, b, c, d, w, t] of [[0.20, -0.86, 0.52, -0.74, 0.085, '#e9bf3f'], [0.06, -0.92, 0.34, -0.90, 0.09, '#f3cf55'], [-0.08, -0.90, 0.14, -0.93, 0.09, '#f7da6c'], [-0.17, -0.78, -0.04, -0.86, 0.075, '#f3cf55']]) { g.fillStyle = t; g.beginPath(); g.moveTo(-0.13, -0.27); g.quadraticCurveTo(a - w, b * 0.72, c, d); g.quadraticCurveTo(a + w * 1.5, b * 0.62, 0.10, -0.25); g.closePath(); g.fill(); }
  // body, head, beak
  g.fillStyle = '#8f979c'; g.beginPath(); g.moveTo(-0.30, 0.95); g.bezierCurveTo(-0.40, 0.55, -0.30, 0.42, -0.22, 0.24); g.lineTo(0.38, 0.10); g.bezierCurveTo(0.62, 0.42, 0.74, 0.66, 0.78, 1); g.closePath(); g.fill();
  g.fillStyle = '#f7e39a'; g.beginPath(); g.moveTo(-0.36, 0.52); g.bezierCurveTo(-0.44, 0.36, -0.46, 0.22, -0.45, 0.04); g.bezierCurveTo(-0.45, -0.24, -0.22, -0.40, 0.04, -0.38); g.bezierCurveTo(0.34, -0.36, 0.46, -0.10, 0.42, 0.14); g.bezierCurveTo(0.40, 0.34, 0.30, 0.44, 0.16, 0.52); g.bezierCurveTo(0.0, 0.42, -0.2, 0.42, -0.36, 0.52); g.fill();
  g.fillStyle = '#cbb7a2'; g.beginPath(); g.moveTo(-0.40, -0.10); g.bezierCurveTo(-0.62, -0.12, -0.72, 0.06, -0.62, 0.28); g.bezierCurveTo(-0.58, 0.18, -0.50, 0.16, -0.43, 0.15); g.closePath(); g.fill(); g.fillStyle = '#a8927c'; g.beginPath(); g.moveTo(-0.44, 0.13); g.quadraticCurveTo(-0.54, 0.18, -0.53, 0.27); g.quadraticCurveTo(-0.46, 0.27, -0.42, 0.20); g.fill();
  giro(0.05, 0.10, 0.165, '#ee7a2a'); giro(0.02, 0.07, 0.11, '#f79a45'); giro(-0.19, -0.08, 0.085, '#fff3c8'); giro(-0.19, -0.08, 0.068, '#1c1210'); giro(-0.215, -0.105, 0.022, '#fff');
  // the bow tie of the band
  g.fillStyle = '#c21d2e'; for (const e of [-1, 1]) { g.beginPath(); g.moveTo(-0.08, 0.60); g.quadraticCurveTo(-0.08 + e * 0.16, 0.44, -0.08 + e * 0.27, 0.47); g.quadraticCurveTo(-0.08 + e * 0.32, 0.62, -0.08 + e * 0.27, 0.77); g.quadraticCurveTo(-0.08 + e * 0.14, 0.74, -0.08, 0.60); g.fill(); } giro(-0.08, 0.61, 0.06, '#8d1220'); g.restore(); g.restore(); }
const cerchio = (g, n, r, w, c) => { g.strokeStyle = c; g.lineWidth = w * n; g.beginPath(); g.arc(n / 2, n / 2, r * n / 2, 0, 7); g.stroke(); };
const cassaT = tela(isMobile ? 1024 : 2048, (g, n) => { cuoio(g, n, 77); cerchio(g, n, 0.93, 0.030, '#7d0f1b'); cerchio(g, n, 0.965, 0.006, '#b8862f'); cerchio(g, n, 0.895, 0.006, '#b8862f'); marchio(g, n / 2, n * 0.302, n * 0.124);
    const T = 'PULLI BIG BAND', R = 0.396 * n; g.font = `900 ${Math.round(n * 0.076)}px Georgia, serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; const L = [...T].map(c => g.measureText(c).width + n * 0.006), tot = L.reduce((a, b) => a + b); for (const [dy, c] of [[0.004, '#c99a45'], [0, '#7d0f1b']]) { let x = -tot / 2; [...T].forEach((c0, i) => { const a = (x + L[i] / 2) / R; x += L[i]; if (Math.abs(a) < 2) { g.save(); g.translate(n / 2, n / 2 + dy * n); g.rotate(a); g.fillStyle = c; g.fillText(c0, 0, -R); g.restore(); } }); } }),
  tomT = tela(isMobile ? 1024 : 2048, (g, n) => { cuoio(g, n, 31); let r = 4711; const q = () => (r = r * 16807 % 2147483647) / 2147483647; g.lineCap = 'round'; for (let i = 0; i < 170; i++) { const a = q() * 7, d = n * 0.30 * Math.pow(q(), 0.8), x = n / 2 + d * Math.sin(a), y = n / 2 + d * Math.cos(a), t = q() * 7, l = n * (0.004 + 0.018 * q()); g.strokeStyle = `rgba(${q() < 0.6 ? '122,92,58' : '255,250,236'},${(0.05 + 0.13 * q()).toFixed(2)})`; g.lineWidth = n * (0.002 + 0.004 * q()); g.beginPath(); g.moveTo(x, y); g.lineTo(x + l * Math.sin(t), y + l * Math.cos(t)); g.stroke(); }
    cerchio(g, n, 0.90, 0.011, '#8d1220'); cerchio(g, n, 0.868, 0.004, '#b8862f'); cerchio(g, n, 0.40, 0.003, 'rgba(141,18,32,.35)'); g.translate(n / 2, n / 2); g.font = `900 ${Math.round(n * 0.040)}px Georgia, serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#7d0f1b'; const T = 'PULLI BIG BAND', R = n * 0.375, L = [...T].map(c => g.measureText(c).width + n * 0.004), tot = L.reduce((a, b) => a + b); for (const a0 of [0, PI / 2, PI, PI * 1.5]) { g.save(); g.rotate(a0); marchio(g, 0, R, n * 0.043); g.rotate(PI / 4); let x = -tot / 2; [...T].forEach((c0, i) => { const a = (x + L[i] / 2) / R; x += L[i]; g.save(); g.rotate(-a); g.fillText(c0, 0, R); g.restore(); }); g.restore(); } });

// ---------- materials ----------
const uB = { value: 0 };
// metal, wood, bulbs, lacquer and carpet in one: aE = 0 metal, 1 wood (the picture runs in metres, boards 1.225 wide), 2 and 2.5 bulbs that take turns on the beat, 3 lacquer, 4 carpet
const mistoM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.3, metalness: 1, envMapIntensity: 1.25 });
mistoM.onBeforeCompile = sh => { sh.uniforms.uB = uB; sh.vertexShader = 'attribute float aE; varying float vE; varying vec2 vS;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vE=aE; vS=uv;');
  sh.fragmentShader = `uniform float uB; varying float vE; varying vec2 vS; float h2(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); } float vn(vec2 p){ vec2 i=floor(p), f=fract(p); f*=f*(3.-2.*f); return mix(mix(h2(i),h2(i+vec2(1.,0.)),f.x),mix(h2(i+vec2(0.,1.)),h2(i+vec2(1.,1.)),f.x),f.y); }\n` + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  { float w=max(fwidth(vS.x),.0005), v=1.-smoothstep(.03,.12,w); if(vE>.5&&vE<1.5){ float d=.6125-abs(fract(vS.x/1.225)-.5)*1.225, n=vn(vec2(vS.x*13.,vS.y*.9))*.6+vn(vec2(vS.x*31.+7.,vS.y*2.3))*.4; diffuseColor.rgb*=mix(1.,.68+.62*n,v)*(1.-.82*smoothstep(.030+w,.012,d)*(1.-smoothstep(.10,.5,w))); }
    else if(vE>3.5) diffuseColor.rgb*=mix(1.,.80+.40*vn(vS*vec2(46.,38.)),1.-smoothstep(.006,.03,w))*(.90+.20*vn(vS*.7)); }`).replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n roughnessFactor=vE<.5?.19:vE<1.5?.58:vE<2.8?.5:vE<3.5?.24:.95;').replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\n metalnessFactor=vE<.5?1.:0.;')
    .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n if(vE>1.5&&vE<2.8) totalEmissiveRadiance+=vColor.rgb*(.9+1.9*step(.5,fract(uB*.5+(vE-2.)))); else if(vE>.5&&vE<1.5) totalEmissiveRadiance+=diffuseColor.rgb*.10;'); }; mistoM.customProgramCacheKey = () => 'batteria_misto';
// the skins: calf, lit from inside like paper lanterns. uC: where the last stroke fell and how long ago; uL: how much light there is inside
const pelle = map => { const u = { uC: { value: new THREE.Vector4(0, 0, 9, 0) }, uP: { value: new THREE.Vector3(0, 0, 0) }, uL: { value: 0.5 }, uT: { value: new THREE.Color(1, 0.72, 0.30) } }, m = new THREE.MeshStandardMaterial({ map, roughness: 0.6, metalness: 0 }); m.userData.u = u;
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, u); sh.vertexShader = 'uniform vec4 uC; uniform vec3 uP; varying vec2 vQ;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
  vQ=position.xz; { vec2 d=position.xz-uC.xy; float o=1.-smoothstep(.72,1.,length(uv-.5)*2.); transformed.y-=uC.w*o*exp(-dot(d,d)*.045)*sin(uC.z*24.)*exp(-uC.z*5.); d=position.xz-uP.xy; transformed.y-=uP.z*o*exp(-dot(d,d)*.055); }`);
    sh.fragmentShader = 'uniform vec4 uC; uniform float uL; uniform vec3 uT; varying vec2 vQ; float hp(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); } float vp(vec2 p){ vec2 i=floor(p), f=fract(p); f*=f*(3.-2.*f); return mix(mix(hp(i),hp(i+vec2(1.,0.)),f.x),mix(hp(i+vec2(0.,1.)),hp(i+vec2(1.,1.)),f.x),f.y); }\n' + sh.fragmentShader.replace('#include <map_fragment>', `#include <map_fragment>
  { float w=max(fwidth(vQ.x),fwidth(vQ.y)); diffuseColor.rgb*=1.+(vp(vQ*17.)-.5)*.13*(1.-smoothstep(.02,.07,w))+(vp(vQ*1.3+5.)-.5)*.16; }\n  float onda; { float d=length(vQ-uC.xy), r=uC.z*21., k=min(1.,uC.w*1.25)*exp(-uC.z*2.6); onda=k*clamp(exp(-pow((d-r)*.85,2.))+.75*exp(-pow((d-r+3.2)*1.1,2.))*step(3.2,r)+.55*exp(-d*d*.09),0.,1.); diffuseColor.rgb=mix(diffuseColor.rgb,uT,onda*.9); }`).replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
  totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.,.70,.40)*uL+uT*onda*.55;`); }; m.customProgramCacheKey = () => 'pelle_tamburo'; return m; };
const PELLI = KIT.map(() => pelle(tomT)), pelleCassaM = pelle(cassaT), pelleTimpanoM = pelle(tomT);
// the lights that say where to land: a beam from the roofs and a ring on the skin
const luceM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendEquation: THREE.AddEquation, side: THREE.DoubleSide, fog: false, vertexShader: `attribute float aY; varying float vY; varying vec2 vR; varying vec3 vN, vW, vTi; void main(){ vY=aY; vR=position.xz; vec4 w=modelMatrix*instanceMatrix*vec4(position,1.); vW=w.xyz; vN=normalize(mat3(modelMatrix)*mat3(instanceMatrix)*vec3(position.x+.0001,0.,position.z)); vTi=vec3(1.);
  #ifdef USE_INSTANCING_COLOR
   vTi=instanceColor;
  #endif
  gl_Position=projectionMatrix*viewMatrix*w; }`,
  fragmentShader: `varying float vY; varying vec2 vR; varying vec3 vN, vW, vTi; void main(){ float a, o=0., d=distance(cameraPosition,vW); vec3 c=vTi; if(vY<-.5){ float r=length(vR), w=fwidth(r), g=max(smoothstep(.095+w,.045,abs(r-.88)),.8*smoothstep(.07+w,.03,abs(r-.40)))/(1.+3.*w); o=clamp(.93*g+.24*smoothstep(1.,.75,r),0.,1.); a=o*1.05; c=mix(vTi*vec3(1.,.96,.80),vTi*vec3(1.,.66,.40),g); } else { vec3 v=normalize(cameraPosition-vW); float f=abs(dot(normalize(vN),v)); a=f*f*mix(.085,.010,sqrt(vY))*smoothstep(0.,.06,vY)*smoothstep(9.,24.,d)*mix(1.,.4,smoothstep(30.,90.,d)); o=.55*pow(a,.4545); c=mix(vTi,vTi.rrr*vec3(1.,.95,.80),.5); /* (it also covers a little what is behind it: many beams together keep their colour instead of burning to white) */ }
  gl_FragColor=vec4(c*a,o);
  #include <colorspace_fragment>
  }` });

// ---------- shapes ----------
const tp = {}, E = new THREE.Euler(0, 0, 0, 'YXZ'), base = (s, u = 0, y = 0, pende = true) => { const p = worldAt(s, u); pathAt(s, tp); E.set(pende ? -Math.atan((roadY(s + 4) - roadY(s - 4)) / 8) : 0, tp.h, 0); return new THREE.Matrix4().compose(new V3(p.x, roadY(s) + y, p.z), new THREE.Quaternion().setFromEuler(E), new V3(1, 1, 1)); };
const lampadina = new THREE.IcosahedronGeometry(1, 1), X4 = (a, b) => new THREE.Matrix4().multiplyMatrices(a, b), LAMPADA = 0xffc46a;
function disco(R, nr = 9, na = 40) { const p = [], uv = [], ix = []; for (let i = 0; i <= nr; i++) for (let j = 0; j <= na; j++) { const r = R * Math.pow(i / nr, 0.85), a = j / na * PI * 2, x = r * Math.sin(a), z = r * Math.cos(a); p.push(x, 0, z); uv.push(0.5 - x / R / 2, 0.5 + z / R / 2); if (i < nr && j < na) { const o = i * (na + 1) + j; ix.push(o, o + na + 1, o + 1, o + 1, o + na + 1, o + na + 2); } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); g.computeVertexNormals(); return g; }
let G = null, X = null;
export function tamburiVia() { if (!G) return; G.traverse(o => { if (o.isMesh && !o.userData.comune) o.geometry.dispose(); if (o.isInstancedMesh) o.dispose(); }); rendi(cassaT); rendi(tomT); G = X = null; }
export function tamburiPosa(dove) { tamburiVia(); G = new THREE.Group(); X = { q: null, b: 0, era: -1, luci: [0, 0, 0], sorte: false, centri: 0, clic: 9, rulla: false, bum: false, giu: false, sul: 9, alto: 0, st: [9, 9] };
  const M = [], posa = (n, m, dove = G) => { const o = formePronte() ? pezzo(n) : new THREE.Object3D(); o.userData.comune = true; if (m) m.decompose(o.position, o.quaternion, o.scale); dove.add(o); return o; }; X.fisse = []; const fissa = (n, m) => X.fisse.push([n, posa(n, m)]);
  // the bass drum, standing across the street: shell, hoops with their claws, the opening with its bulbs
  { const B = base(CASSA), A = X4(B, new THREE.Matrix4().makeTranslation(0, YC, 0)), d = LUNGA / 2; fissa('cassa', B);
    // the skin with the mark of the band, cut away where one goes through
    const [aw, ah, at] = AP, P = [], t0 = Math.asin((-0.4 - YC) / RI), nn = 60; for (let i = 0; i <= nn; i++) { const a = t0 + (PI - 2 * t0) * i / nn; P.push([RI * Math.cos(a), RI * Math.sin(a)]); } const O = [[-aw, -0.4 - YC]]; for (let i = 0; i <= 40; i++) { const a = PI - PI * i / 40; O.push([aw * Math.cos(a), ah + (at - ah) * Math.sin(a) - YC]); } O.push([aw, -0.4 - YC]);
    const f = new THREE.Shape(); [...P, ...O].forEach(([x, y], i) => i ? f.lineTo(x, y) : f.moveTo(x, y)); const g = new THREE.ShapeGeometry(f), q = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < q.count; i++) uv.setXY(i, 0.5 + q.getX(i) / RI / 2, 0.5 + q.getY(i) / RI / 2);
    const m = new THREE.Mesh(g, pelleCassaM); X4(A, new THREE.Matrix4().makeRotationY(PI).setPosition(0, 0, -d + 0.15)).decompose(m.position, m.quaternion, m.scale); G.add(m); X.cassa = m;
  }
  // the ramp: the boards of a stage, a red carpet with a golden edge, footlights along the sides
  { const W = 14.7, k = 9, bordi = [-4.55, -4.2, -3.9, 0, 3.9, 4.2, 4.55]; for (let u = 1.225 * 4; u < W + 0.1; u += 1.225) bordi.push(Math.min(u, W)), bordi.unshift(-Math.min(u, W)); const n = bordi.length - 1, P = (u, t, y = 0) => { const s = SALITA + (orlo(u) - SALITA) * t, p = worldAt(s, u); return V(p.x, roadY(s) + 0.05 + salitaH(s, u) + y, p.z); };
    for (let i = 0; i < n; i++) { const a = bordi[i], b = bordi[i + 1], m = Math.abs((a + b) / 2), p = [], ix = []; for (let j = 0; j <= k; j++) { p.push(...P(a, j / k).toArray(), ...P(b, j / k).toArray()); if (j) { const o = j * 2 - 2; ix.push(o, o + 2, o + 1, o + 1, o + 2, o + 3); } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute([...Array(k + 1)].flatMap((_, j) => [a, j / k * 18, b, j / k * 18]), 2)); g.setIndex(ix); g.computeVertexNormals(); if (g.attributes.normal.getY(0) < 0) { g.setIndex(ix.map((_, q) => ix[q - q % 3 + 2 - q % 3])); g.computeVertexNormals(); }
      M.push([g, new THREE.Matrix4(), m < 3.9 ? 0x9a1522 : m < 4.2 ? 0xe0ae4c : m < 4.6 ? 0x9a1522 : [0x8a5630, 0x9b6338, 0x7c4c2a][i * 7 % 3], m < 3.9 || m > 4.2 && m < 4.6 ? 4 : m < 4.2 ? 3 : 1]); }
    for (const sd of [1, -1]) { const p = [], ix = []; for (let j = 0; j <= k; j++) { p.push(...P(sd * W, j / k).toArray(), ...P(sd * W, j / k, -2.4).toArray()); if (j) { const o = j * 2 - 2; ix.push(...(sd > 0 ? [o, o + 1, o + 2, o + 2, o + 1, o + 3] : [o, o + 2, o + 1, o + 1, o + 2, o + 3])); } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute([...Array(k + 1)].flatMap((_, j) => [0.6, j * 2, 3, j * 2]), 2)); g.setIndex(ix); g.computeVertexNormals(); M.push([g, new THREE.Matrix4(), 0x6b4226, 1]); for (let j = 0; j < 12; j++) { const q = P(sd * (W - 0.35), (j + 0.6) / 12, 0.14); M.push([lampadina, new THREE.Matrix4().makeScale(0.2, 0.2, 0.2).setPosition(q), LAMPADA, j & 1 ? 2.5 : 2]); } } }
  // the drums: the last one is a thing of its own, it changes side
  X.pelli = KIT.map((k, i) => { const suo = i === 3, B = suo ? new THREE.Matrix4() : base(k.s), { h, R } = k; if (!suo) fissa(k.n || 'rullante', B);
    const m = new THREE.Mesh(disco(R - 0.24), PELLI[i]); X4(B, new THREE.Matrix4().makeTranslation(0, h, 0)).decompose(m.position, m.quaternion, m.scale); m.receiveShadow = true; if (suo) (X.tomC = new THREE.Group()).add(m); else G.add(m); return m; });
  timpano();
  // the cymbals: the big one over the road, on a stand that steps over it, and four small ones on the pavements
  const P = PIATTO, CY = X.cy = [{ s: P.s, u: 0, h: P.h, k: 1, ry: 0, rz: P.rolla }, { s: 3779, u: 17.9, h: 9.2, k: 0.40, ry: 0, rz: 0.34 }, { s: 3809, u: -18.0, h: 10.6, k: 0.46, ry: 0, rz: -0.32 }, { s: 3752, u: 18.0, h: 6.0, k: 0.30, ry: 0, rz: 0, charl: 1 }, { s: 3752, u: 18.0, h: 5.66, k: 0.30, ry: 0, rz: 0, sotto: 1 }];
  for (const c of CY) { c.B = base(c.s, c.u, 0, c.k === 1); c.k0 = 9; c.f = 0; } posa('regge', CY[0].B); [1, 2, 3].forEach(i => posa('asta_' + 'abc'[i - 1], CY[i].B));
  X.piatti = new THREE.InstancedMesh(formePronte() ? forma('piatto') : new THREE.BufferGeometry(), ferroM, CY.length); X.piatti.receiveShadow = X.piatti.userData.comune = true;
  // the two sticks that count us in, over the bass drum
  X.bac = [1, -1].map(sd => { const g = new THREE.Group(), m = posa('bacchetta', null, g); X4(base(CASSA, 0, 0, false), mx(sd * 6.4, 25.6, -3.4 + sd * 0.5)).decompose(g.position, g.quaternion, g.scale); G.add(g); return { m, sd }; });
  // the lights
  { const n = 28, p = [], y = [], ix = []; for (let j = 0; j <= n; j++) { const a = j / n * PI * 2, c = Math.cos(a), q = Math.sin(a); p.push(c, 0, q, c * 0.10, 1, q * 0.10); y.push(0, 1); if (j < n) ix.push(j * 2, j * 2 + 1, j * 2 + 2, j * 2 + 1, j * 2 + 3, j * 2 + 2); } const o = p.length / 3; for (const [x, z] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { p.push(x, 0, z); y.push(-1); } ix.push(o, o + 2, o + 1, o, o + 3, o + 2);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('aY', new THREE.Float32BufferAttribute(y, 1)); g.setIndex(ix); const m = X.fari = new THREE.InstancedMesh(g, luceM, 4); for (let i = 0; i < 4; i++) m.setColorAt(i, new THREE.Color(1, 1, 1)); m.renderOrder = 3; m.userData.keep = true; G.add(m); X.B = KIT.map(k => base(k.s)); }
  const m = new THREE.Mesh(unisci(M, true), mistoM); m.receiveShadow = true; posa('tom_c', null, X.tomC); G.add(m, X.piatti, X.tomC, X.timp, X.maz); { const p = worldAt(3800, 0); for (const o of [X.piatti, X.fari]) o.boundingSphere = new THREE.Sphere(new V3(p.x, roadY(3800) + 12, p.z), 100); } G.traverse(o => { o.userData.keep = o.userData.vivo = true; }); dove.add(G); X.lato = 1; sorteggia(); return G; }
// the kettle drum: a bowl of beaten copper with its screws and its legs, a skin that leans towards the street, and beside it, on a stand, the mallet with the head of felt.
// Origin on the road under the middle of the skin; the mallet stands beyond it, turns round its own pin and falls towards who is coming (and round its foot, so that the head of felt comes down beside the kart)
const PERNO = 11.8, ALTA = TIMPANO.h + 1.7, MANICO = 6.6;
function timpano() { const { h, R } = TIMPANO, metti = (n, g) => { const o = formePronte() ? pezzo(n) : new THREE.Object3D(); o.userData.comune = true; g.add(o); return o; }, p = X.pelleT = new THREE.Mesh(disco(R - 0.24), pelleTimpanoM); p.position.y = h; p.receiveShadow = true; X.timp = new THREE.Group(); X.timp.add(p); metti('caldaia', X.timp);
  X.maz = new THREE.Group(); metti('sostegno', X.maz); X.arm = metti('mazzuolo', X.maz); X.arm.position.y = ALTA; X.arm.rotation.order = 'YXZ'; X.mira = 0; X.cala = 0; }
// on which side they stand, and the five golden notes that hang in the sky along the flight
const NOTE5 = [[0.17, 6.6], [0.33, 4.6], [0.50, 1.6], [0.67, -1.6], [0.83, -4.2]], VIA = TIMPANO.s + 5.5, quota = k => TIMPANO.h * (1 - k) + 4 * TIMPANO.alto * k * (1 - k);
function disponi() { const l = X.lato, q = TIMPANO, in_ = (m, g) => m.decompose(g.position, g.quaternion, g.scale); in_(base(KIT[3].s, -l * q.accanto), X.tomC); in_(X4(X4(base(q.s, l * q.u), mx(0, q.h, 0, 1, 1, 1, 0, 0, l * q.pende)), mx(0, -q.h, 0)), X.timp); in_(base(q.s + PERNO, l * q.u), X.maz); if (X.lu) { X.lu.geometry.dispose(); X.lu.removeFromParent(); X.lu = null; } if (formePronte()) G.add(X.lu = lampadine([...X.fisse, ['tom_c', X.tomC], ['caldaia', X.timp], ['sostegno', X.maz]])); /* all the bulbs in one drawing */
  X.BT = base(q.s); X.arco = NOTE5.map(([k, u]) => { const s = VIA + q.L * k, p = worldAt(s, l * u); return { s, u: l * u, p: V(p.x, roadY(s) + quota(k) + 1.3, p.z), t: 9, preso: false }; }); }

// ---------- the game ----------
// where the lights stand, another way in every race
const GIOCHI = [[4.6, -1.2, -6], [-4.6, 1.2, 6], [0, 5, 0], [0, -5, 0], [5.4, 0, -5.4], [-5.4, 0, 5.4], [-3, -6, 0], [3, 6, 0]]; let ultimo = -1, prima = true;
function sorteggia() { let i; do i = Math.floor(Math.random() * GIOCHI.length); while (i === ultimo); ultimo = i; X.luci = GIOCHI[i].slice(); X.luci[2] = clamp(-X.lato * TIMPANO.accanto + X.luci[2] * 0.3, -7.6, 7.6); X.centri = 0; X.preso = [0, 0, 0]; X.z = null; X.colpo = 9; X.fondo = 0; disponi(); }
const piano = s => { for (let i = 0; i < KIT.length; i++) { const k = KIT[i], n = KIT[i + 1]; if (!n || s < k.s) return k.h; if (s < n.s) { const a = (s - k.s - k.R) / (n.s - n.R - k.s - k.R); return a <= 0 ? k.h : a >= 1 ? n.h : k.h + (n.h - k.h) * a; } } return KIT[3].h; }; // how high what is under the wheels is
export const tamburiVista = s => sstep(CASSA + 6, KIT[0].s, s) * sstep(FINE + 12, PIATTO.s + 22, s); // the view draws back a little and follows calmly
const SOGLIA = 2.75, U = new THREE.Vector3(), Qt = new THREE.Quaternion(), Sc = new THREE.Vector3(), Mt = new THREE.Matrix4(), Mr = new THREE.Matrix4(), Co = new THREE.Color();
// fai: batti(sound, how loud, how high, where), salta(height, push), centro(how many, all of them), passo() seconds of the game in a second of the clock, battito(). Gives back how loud the band stays while the drums play
export function tamburiTick(dt, T, st, bots, corre, fai, b0) { if (!G) return 0; const s = st.s, vivo = s > CASSA - 430 && s < FINE + 40; G.visible = vivo || !corre && s < 3000; /* (before the start it is shown too, though nobody sees it: so the card has its shaders ready) */ if (s < 3000 && !X.sorte) { X.sorte = true; X.lato = prima || Math.random() < 0.5 ? 1 : -1; prima = false; sorteggia(); X.rulla = X.bum = X.giu = false; X.clic = -1; X.q = null; } if (!vivo) return 0; if (s > 3200) X.sorte = false;
  const P = 60 / 152 * (fai.battito?.() == null ? 1 : fai.passo()), aria = st.fly || st.glide; if (X.q || X.z) X.b += dt / P; else X.b = b0; let b = X.b; uB.value = uBt.value = ((b % 64) + 64) % 64;
  const colpo = (i, u, z, f, oro) => { const c = PELLI[i].userData.u; c.uC.value.set(u, z - KIT[i].s, 0, f); c.uT.value.setRGB(...(oro ? [1, 0.62, 0.05] : [0.93, 0.30, 0.10])); };
  // four clicks of the sticks, then the roll that grows, then through the big drum
  const lontano = (KIT[0].s - 11 - s) / Math.max(st.v, 20) / P; if (corre && s < KIT[0].s - 11 && lontano < 8.6) { if (lontano > 3.9) { const n = Math.floor(b + 0.02); if (n !== X.clic) { if (X.clic >= 0) { X.st = [0, 0]; fai.batti('bacchette', 0.75); } X.clic = n; } } else if (!X.rulla) { X.rulla = true; fai.batti('rullata', 0.85); } }
  if (corre && !X.bum && s > CASSA - 5) { X.bum = true; pelleCassaM.userData.u.uC.value.set(st.u, 6, 0, 1.4); fai.batti('cassa_grande', 0.95); }
  X.st[0] += dt; for (const o of X.bac) { const q = X.st[0], a = q < 0.5 ? Math.exp(-q * 9) : 0; o.m.rotation.z = o.sd * (0.86 + 0.10 * Math.sin(b * PI) - 0.13 * a); }
  // ---- the kart: from beat to beat. X.q = the flight under way (from which beat to which, from where to where)
  const n0 = KIT[0];
  if (corre && !aria && !X.q && !X.z && !X.giu && s > n0.s - n0.R + 1.2 && s < PIATTO.s + 8 && (!st.air || st.hopV <= 0 && st.hopY <= (s > KIT[3].s + 14 ? PIATTO.h : piano(s)) + 0.12)) { X.v = clamp(st.v, 37, 52); X.pezzo = 0; for (let i = 1; i < 4; i++) if (s > KIT[i].s - 9) X.pezzo = i; if (X.pezzo === 3 && X.lato * st.u > 0 && s < TIMPANO.s + 6) affonda(); else tocca(s > KIT[3].s + 14 ? 4 : X.pezzo, true); }
  if (X.q && (aria || !corre)) X.q = null; if (X.z && (aria || !corre)) X.z = null; if (X.z) lancia();
  if (X.q) { const q = X.q, k = clamp((b - q.b0) / (q.b1 - q.b0), 0, 1), D = (q.b1 - q.b0) * P; if (q.i === 3) { const l = X.lato * st.u; q.y1 = KIT[3].h + sstep(-1, 1, l) * (l - TIMPANO.u) * TIMPANO.pende; if (k > 0.3 && Math.abs(st.u) < 2.2) st.u += (st.u < 0 ? -1 : 1) * 5.5 * dt * (1 - Math.abs(st.u) / 2.2); } /* two skins side by side: nobody comes down between them */ st.air = true; st.rampY = 0; st.hopY = q.y0 + (q.y1 - q.y0) * k + 10 * D * D * k * (1 - k); st.hopV = (q.y1 - q.y0) / D + 10 * D * (1 - 2 * k); if (D * (1 - k) > 0.045 || !q.v) q.v = clamp((q.s1 - s) / Math.max(D * (1 - k), 0.05), X.v * 0.6, X.v * 1.6); st.v = q.v; if (k >= 1) { X.q = null; let d = b0 - b; d -= Math.round(d); b = X.b = q.b1 + clamp(d, -0.09, 0.09); if (Math.abs(s - q.s1) < 5) { if (q.i === 3 && X.lato * st.u > 0) affonda(); else tocca(q.i); } else st.hopV = Math.min(st.hopV, 0); } }
  // who flies: under the arch of the big drum, and the skins push up whoever comes down too low
  if (corre && st.fly) { if (s < CASSA + 6) { const z = Math.max(0, CASSA - 10 - s), y = 7.2 + z * 0.3, w = 8 + z * 0.5; if (st.hopY > y) { st.hopY = y; st.hopV = Math.min(st.hopV, 0); } st.u = clamp(st.u, -w, w); }
    else if (Math.abs(st.u) < 13 && s > n0.s - 13 && s < PIATTO.s + 11) { const f = lerp(piano(s), PIATTO.h + 0.8, sstep(KIT[3].s + 12, PIATTO.s - 9, s)) + 0.2; if (st.hopY < f) { st.hopY = f; st.hopV = 9; const i = KIT.findIndex(k => Math.abs(s - k.s) < k.R + 1); if (i >= 0) { colpo(i, st.u, s, 0.9, false); fai.batti(KIT[i].n || 'rullante1', 0.9, 1, st.u / 14); } else { X.cy[0].k0 = 0; X.cy[0].f = clamp(-st.u / 9, -1, 1); uColpo.value = 1; fai.batti('piatto_grande', 0.8); } } } }
  // one stroke: the sound, the skin that gives, the light, and off to the next. i: which piece (0 snare, 1-3 toms, 4 cymbal)
  function tocca(i, primo) { const u = st.u, S1 = st.s;
    if (i === 0) { colpo(0, u, S1, 0.35, false); if (primo || X.N === undefined) { const t = (ACCENTO - S1) / (X.v * P); X.N = Math.round(b + t); if (X.N < b + 0.35) X.N++; X.sa = clamp(S1 + (X.N - b) * X.v * P, S1 + 2, KIT[0].s + 9.5); } const resta = X.sa - S1; if (b < X.N - 0.12) { fai.batti('rullante2', 0.62 + 0.2 * Math.random(), 0.96 + 0.1 * Math.random(), u / 14); const p = Math.min(X.N, (Math.floor(b * 3 + 0.6) + 1) / 3), k = (p - b) / Math.max(0.05, X.N - b); vola(0, S1 + resta * k, KIT[0].h, p); return; }
      X.N = undefined; colpo(0, u, S1, 0.8, false); fai.batti('rullante1', 0.95, 1, u / 14); prossimo(1, KIT[1].s, KIT[1].h); return; }
    if (i < 4) { const c = Math.abs(u - X.luci[i - 1]) < SOGLIA, oro = c && !X.preso[i - 1]; colpo(i, u, S1, 1, c); fai.batti(KIT[i].n, 1, 1, u / 14); for (const e of [-1, 1]) nota(S1 + 3, u + e * 3.4, KIT[i].h + 0.6, { v: Math.max(18, st.v * 0.92), verso: u + e * 9, su: 6.5 + (e > 0), k: 1.1, dura: 2.2 }); if (oro) { X.preso[i - 1] = 1; X.centri++; fai.centro(X.centri, X.centri === 3); }
      if (i < 3) prossimo(i + 1, KIT[i + 1].s, KIT[i + 1].h); else prossimo(4, PIATTO.tocca, PIATTO.h + Math.tan(PIATTO.rolla) * u + 0.1); return; }
    // the cymbal: a whole bar in the air, down to the road
    X.cy[0].k0 = 0; X.cy[0].f = clamp(-u / 9, -1, 1); uColpo.value = 1; fai.batti('piatto_grande', 1); const h = PIATTO.h + Math.tan(PIATTO.rolla) * u, D = Math.round(1.4 / P) * P; st.v = Math.max(X.v, 44); fai.salta(h, 10 * D - h / D); X.giu = true; X.voce = false; for (let k = 0; k < 4; k++) nota(S1 + 4, u + (k - 1.5) * 3, h, { v: st.v * 0.9, verso: u + (k - 1.5) * 8, su: 9 + k, k: 1.35, dura: 3 }); }
  // ---- the kettle drum. First the wheels sink into the skin while the mallet comes down, and on the next beat up one goes: over the roofs, two seconds, and down on a strong beat
  function affonda() { const u = st.u, S1 = st.s; let n = b + 1, m = 9; for (let k = Math.floor(b); k < b + 3; k++) for (const h of [0, 0.64]) { const c = Math.abs(k + h - b - 1); if (c < m && k + h - b > 0.6) { m = c; n = k + h; } }
    let f = n + 6; m = 9; for (let k = Math.ceil(n + 4); k < n + 8; k++) { const c = Math.abs((k - n) * 60 / 152 - 2.25) + (k & 1 ? 0.16 : 0); if (c < m) { m = c; f = k; } }
    X.z = { f: 0, b0: b, b1: n, bf: f, y0: st.hopY, vy: clamp(st.hopV, -9, -3), v: Math.max(st.v, 34), su: (4 * TIMPANO.alto - TIMPANO.h) / ((f - n) * P), prese: 0 }; { const c = X.lato * TIMPANO.u; X.z.du = clamp(u < c - 0.1 ? u + 3.1 - c : u - 3.7 - c, -3, 3); } /* (the sidecar is on the right: it needs more room there) */ X.fondo = 0; X.batte = false; fai.lancio(0, u / 14); for (const e of [-1, 1]) nota(S1 + 2, u + e * 3, KIT[3].h + 0.6, { v: 20, verso: u + e * 8, su: 5, k: 1.0, dura: 1.8 }); }
  function lancia() { const z = X.z, D = (z.b1 - z.b0) * P, k = clamp((b - z.b0) / (z.b1 - z.b0), 0, 1); st.air = true; st.rampY = 0;
    if (!z.f) { const a = k * (1 - k) * (1 - k), c = k * k * (k - 1), va = (1 - k) * (1 - 3 * k), vc = k * (3 * k - 2); st.hopY = z.y0 + D * (a * z.vy + c * z.su); st.hopV = va * z.vy + vc * z.su; st.v = k < 0.5 ? lerp(z.v, 23, sstep(0, 0.45, k)) : lerp(23, TIMPANO.L / ((z.bf - z.b1) * P), sstep(0.5, 1, k)); X.fondo = Math.max(0, z.y0 - st.hopY);
      const U0 = pelleTimpanoM.userData.u.uP.value; U0.set(X.lato * (st.u - X.lato * TIMPANO.u) * (X.lato > 0 ? 1 : -1), s - TIMPANO.s, X.fondo);
      if (!X.batte && k > 0.60) { X.batte = true; X.colpo = 0; fai.lancio(1, st.u / 14); pelleTimpanoM.userData.u.uC.value.set(z.du, PERNO - MANICO, 0, 1.3); pelleTimpanoM.userData.u.uT.value.setRGB(1, 0.66, 0.12); }
      if (k >= 1) { let d = b0 - b; d -= Math.round(d); b = X.b = z.b1 + clamp(d, -0.09, 0.09); z.f = 1; z.b0 = z.b1; z.b1 = z.bf; z.y0 = Math.max(st.hopY, 0); z.s1 = s + TIMPANO.L; fai.lancio(2); }
      return; }
    const y = z.y0 * (1 - k) + 4 * TIMPANO.alto * k * (1 - k); st.hopY = y; st.hopV = (4 * TIMPANO.alto * (1 - 2 * k) - z.y0) / D; st.v = D * (1 - k) > 0.05 ? clamp((z.s1 - s) / (D * (1 - k)), 28, 62) : st.v; z.k = k;
    X.arco.forEach((o, i) => { if (!o.preso && Math.abs(o.s - st.s) < 3.4 && Math.abs(o.u - st.u) < 3.1) { o.preso = true; o.t = 0; z.prese++; fai.oro(i, z.prese, z.prese === 5); } });
    if (st.tricked && !z.due && k > 0.42 && st.trick <= 0) { z.due = true; st.tricked = false; } /* there is time for two turns */
    if (k >= 1) { if (z.due) st.tricked = true; X.z = null; X.giu = true; X.voce = false; st.hopY = 0.02; st.hopV = -12; fai.lancio(3); } }
  // the flight to the next piece: it lasts as many beats (or a swung half) as suit the pace of the kart
  function prossimo(i, s1, y1) { const d = s1 - st.s; let m = 9, n = b + 2; for (let k = Math.floor(b + 0.35); k < b + 7; k++) for (const h of [0, 0.64]) { const q = k + h, D = (q - b) * P; if (D < 0.42) continue; const c = Math.abs(Math.log(d / D / X.v)) + (h ? 0.13 : 0) + (D > 1.25 ? 1 : 0); if (c < m) { m = c; n = q; } } vola(i, s1, y1, n); }
  function vola(i, s1, y1, b1) { if (i) s1 = clamp(st.s + X.v * (b1 - b) * P, s1 - 1.5, s1 + 1.5); const y0 = i ? KIT[Math.min(3, i - 1)].h : KIT[0].h, D = Math.max(0.05, (b1 - b) * P); X.q = { i, b0: b, b1, y0, y1, s1 }; if (i) fai.salta(y0, (y1 - y0) / D + 10 * D); else { st.air = true; st.rampY = 0; st.hopY = y0; } }
  if (X.giu && !X.voce && !st.air && s > PIATTO.s + 14) { X.voce = true; fai.batti('badumtss', 0.9); }
  // ---- the rivals bounce too
  for (const o of bots) { if (!o.on || o.s < n0.s - n0.R + 1 || o.s > PIATTO.s + 10) continue; const sul = o.s > KIT[3].s + 15; if (sul && Math.abs(o.s - PIATTO.s) > 9) continue; const h = sul ? PIATTO.h : piano(o.s); if (o.hy > h + 0.12 || o.hv > 0.5 && o.hy > h - 0.4) continue; if (!sul && o.s > KIT[3].s - 8 && X.lato * o.u > 0) { const d = TIMPANO.s - 5 - o.s; if (d > 0 && d < 11 && !X.cala && !X.z && X.colpo > 1.1) X.cala = 1e-3; if (Math.abs(o.s - TIMPANO.s) > 6.5) continue; o.ry = h; o.rv = 19; if (o.s > TIMPANO.s - 5 && !(o.tuono > T - 2)) { o.tuono = T; fai.lancio(4, o.u / 14); pelleTimpanoM.userData.u.uC.value.set(o.u - X.lato * TIMPANO.u, o.s - TIMPANO.s, 0, 1); } continue; } const i = sul ? 4 : KIT.findIndex(k => Math.abs(o.s - k.s) < k.R + 1.4), v = Math.max(o.v || 30, 24); o.ry = h;
    if (sul) { o.rv = 9; X.cy[0].k0 = 0; X.cy[0].f = clamp(-o.u / 9, -1, 1); uColpo.value = Math.max(uColpo.value, 0.5); } else if (o.s < ACCENTO - 2) o.rv = 1.9; else { const t = KIT.find(k => k.s > o.s + 9), S1 = t ? t.s : PIATTO.tocca, H1 = t ? t.h : PIATTO.h, D = clamp((S1 - o.s) / v, 0.3, 1.2); o.rv = (H1 - h) / D + 10 * D; }
    if (i >= 0 && i < 4) { const c = PELLI[i].userData.u.uC.value; if (c.z > 0.2) colpo(i, o.u, o.s, i ? 0.75 : 0.3, false); } }
  // ---- what moves
  const bat = Math.exp(-3.2 * (((b % 1) + 1) % 1)); mazzuolo(dt, b, bat, st); for (const m of [...PELLI, pelleCassaM, pelleTimpanoM]) { m.userData.u.uC.value.z += dt; m.userData.u.uL.value = m === pelleCassaM ? 0.50 + 0.16 * bat : 0.34 + 0.05 * bat; } uColpo.value *= Math.exp(-dt * 1.7);
  for (let i = 0; i < 3; i++) { const k = KIT[i + 1], u = X.luci[i], B = X.B[i + 1], sd = i % 2 ? 1 : -1, r = SOGLIA * (1 + 0.05 * bat); U.set(sd * 20 - u, 30 - k.h, 9); Mt.set(r, U.x, 0, u, 0, U.y, 0, k.h + 0.09, 0, U.z, r, 0, 0, 0, 0, 1); X.fari.setMatrixAt(i, Mr.multiplyMatrices(B, Mt)); const p = X.preso[i], l = (p ? 1 : 0.74 + 0.26 * bat) * sstep(k.s + 30, k.s + 4, s); X.fari.setColorAt(i, Co.setRGB(l * 1.1, l * (p ? 0.98 : 0.74), l * (p ? 0.62 : 0.22))); }
  { const q = TIMPANO, u = X.lato * q.u, r = 4.3 * (1 + 0.07 * bat) * (X.z ? sstep(0.40, 0.03, X.z.f ? 1 : X.fondo) : 1) + 1e-4, l = (0.8 + 0.35 * bat) * sstep(q.s + 22, q.s + 2, s); U.set(-X.lato * 14 - u, 34 - q.h, 9); Mt.set(r, U.x, 0, u, X.lato * q.pende * r, U.y, 0, q.h + 0.10, 0, U.z, r, 0, 0, 0, 0, 1); X.fari.setMatrixAt(3, Mr.multiplyMatrices(X.BT, Mt)); X.fari.setColorAt(3, Co.setRGB(l * 1.15, l * 0.86, l * 0.40)); } X.fari.instanceMatrix.needsUpdate = X.fari.instanceColor.needsUpdate = true;
  X.cy.forEach((c, i) => { c.k0 += dt; const a = Math.exp(-c.k0 * 1.5), batte = i === 1 ? ((b + 1) % 4 + 4) % 4 : i === 2 ? ((b + 3) % 4 + 4) % 4 : 9, w = c.k === 1 ? 0.17 * a * Math.sin(c.k0 * 6.5) : c.charl || c.sotto ? 0 : 0.13 * Math.exp(-batte * 0.9) * Math.sin(batte * 7), su = c.charl ? 0.32 * sstep(0, 0.5, ((b % 1) + 1) % 1) * sstep(1, 0.8, ((b % 1) + 1) % 1) : 0; E.set((c.sotto ? PI : 0) - w * (c.k === 1 ? 1 : 0.4), 0, c.rz + (c.k === 1 ? 0.10 * a * c.f * Math.cos(c.k0 * 6.5) : w)); Mt.compose(U.set(0, c.h + su, 0), Qt.setFromEuler(E), Sc.setScalar(c.k)); X.piatti.setMatrixAt(i, Mr.multiplyMatrices(c.B, Mt)); }); X.piatti.instanceMatrix.needsUpdate = true;
  return s > KIT[0].s - 60 && s < FINE + 12 ? 0.62 : 0; }
// the mallet nods on every beat; when somebody is on the skin it draws back and comes down; then it climbs again, slowly. And the golden notes, that sway where they hang
function mazzuolo(dt, b, bat, st) { X.colpo += dt; if (X.cala) { X.cala += dt / 0.30; if (X.cala >= 1 || X.z) { X.cala = 0; if (!X.z) X.colpo = 0; } } { const p = worldAt(st.s, st.u); X.qui = V(p.x, roadY(st.s) + st.hopY, p.z); } const z = X.z, giu = PI / 2 + 0.05; let a; if (z && !z.f && !X.batte) { const k = clamp((b - z.b0) / (z.b1 - z.b0) / 0.60, 0, 1); a = k < 0.45 ? lerp(X.da, -0.62, sstep(0, 0.45, k)) : lerp(-0.62, giu, ((k - 0.45) / 0.55) ** 2.4); X.mira = lerp(X.mira, z.du, Math.min(1, dt * 14)); } else if (X.cala) a = lerp(-0.12, giu, X.cala ** 2.2); else { const t = X.colpo; a = t < 0.55 ? giu - 0.42 * Math.abs(Math.sin(t * 11)) * Math.exp(-t * 6) : lerp(giu, -0.16 + 0.10 * bat, sstep(0.55, 1.9, t)); X.da = a; if (t > 0.5) X.mira *= Math.exp(-dt * 2); } X.arm.rotation.x = -a; X.arm.rotation.y = -Math.asin(clamp(X.mira / MANICO, -0.5, 0.5));
  const p = pelleTimpanoM.userData.u.uP.value; if (!(z && !z.f)) p.z = X.fondo > 0.01 ? (X.fondo *= Math.exp(-dt * 4.5)) * Math.cos(X.colpo * 30) : 0;
  X.oro ||= (() => { const m = notaOro(5); if (m) G.add(m); return m; })(); if (!X.oro) return; const e = camera.matrixWorld.elements, yaw = Math.atan2(e[8], e[10]);
  X.arco.forEach((o, i) => { o.t += dt; const w = b * PI + i * 0.9, dove = o.preso ? U.set(X.qui.x, X.qui.y + 2.6 + 5 * o.t, X.qui.z) : U.set(o.p.x, o.p.y + 0.35 * Math.sin(w), o.p.z), k = o.preso ? 1.5 * sstep(0.42, 0.06, o.t) : 2.1 * (1 + 0.06 * bat) * sstep(6, 15, dove.distanceTo(camera.position)); if (o.preso && o.t > 0.45 && o.spenta) return; o.spenta = o.preso && o.t > 0.45; Sc.set(k, k, k); if (k < 1e-3) Sc.set(0, 0, 0); X.oro.setMatrixAt(i, Mt.compose(dove, Qt.setFromEuler(E.set(0, yaw + (o.preso ? 9 * o.t : 0.5 * Math.sin(w / 2)), -0.22 * Math.sin(w))), Sc)); }); X.oro.instanceMatrix.needsUpdate = true; }
export const tamburiLancio = () => X && X.z && X.z.f ? sstep(0, 0.18, X.z.k || 0) * sstep(1, 0.82, X.z.k || 0) : 0; // over the roofs the view stays lower and farther: one sees the kart against the sky
export const tamburiProva = l => (X && l && (X.lato = l, X.sorte = true, sorteggia()), X) && { z: X.z, lato: X.lato, colpo: X.colpo, fondo: X.fondo, arco: X.arco, q: X.q, b: X.b, luci: X.luci, centri: X.centri, preso: X.preso, giu: X.giu };
