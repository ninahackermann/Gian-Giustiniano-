// The mourning in the villa ("Cena con delitto"). After the murder the party is over, and the ball room is a wake: black cloths over the mirrors, candles on the floor, wreaths with ribbons on which everybody swears
// to be innocent, two rows of guests in black; and at the end, in the middle of the parquet, the coffin of the Count behind a slope of purple velvet. Somebody knocks from the inside; the lid flies open, he gets up as stiff
// as a plank, the candles turn blue, the mourners faint one after the other. Then he sees a kart coming at him, he is the one who takes fright, he falls back, and the kart jumps over him.
// Also here: his throne at the head of the table and the lady in black at the other end, the wine that spreads on the cloth, the drops that go through the kitchen up to the trapdoor, the skeleton in the wardrobe of the attic.
// The shapes: modelli/villa_lutto.json (art/blender/villa_lutto.py, whose k of each thing is the one used here).
import * as THREE from 'three';
import { aggiungi } from './salti_pista.js';
import { roadY, worldAt, pathAt, sstep, lerp, clamp } from './core.js';
import { CU } from './villa_casa.js';
import { guarda } from './villa_gente.js';
import { terraM, piatta } from './villa_indagine.js';
import { rumore } from './rumori.js';
import { semeDi, segnaposto } from './lesto.js';
const PI = Math.PI, P = (t, x, y, z, h, k, o = {}) => ({ t, x, y, z, h, k, ...o }), COSA = { cosa: 1, senza: true };
const vivo = o => { o.userData.keep = o.userData.vivo = true; o.frustumCulled = false; return o; };
// ---------- where the coffin is: metre of the race where the velvet begins, how long the slope is, how high and wide, how long the coffin behind it ----------
export const BARA = { s: 4262, L: 11, H: 4.4, W: 8.8, D: 18.7 }; const X0 = -1, ZB = BARA.s - 3539 + BARA.L, Y0 = 80;
export const cielo = { lampo: 0 }; // (asks the storm for a flash of lightning, villa.js)
const V = { su: false, giu: false, t: 0, tg: 0, a: 0, w: 0, bu: 0, q: 0, k: 0, blu: 0, n: 0 }, azzera = () => Object.assign(V, { su: false, giu: false, t: 0, tg: 0, a: 0, w: 0, bu: 0, q: 0, k: 0, blu: 0, n: 0 });
const NERO = [0.050, 0.047, 0.060], PRUGNA = [0.085, 0.040, 0.105], CARBONE = [0.075, 0.078, 0.090];
// ---------- the people and the things of the wake ----------
const CERI = [], LUMI = []; for (const z of [711, 727, 743, 759]) for (const e of [1, -1]) CERI.push([X0 + e * 13.4, z]); for (const z of [462, 486, 636, 682]) for (const e of [1, -1]) CERI.push([X0 + e * 13.4, z]);
for (let z = 470; z < 806; z += 8) for (const e of [1, -1]) if (!CERI.some(c => Math.abs(c[1] - z) < 4) && (z < 650 || z > 672)) LUMI.push([X0 + e * (12.9 + 0.35 * Math.sin(z * 1.7 + e)), z + 1.1 * Math.sin(z * 2.3 + e * 2)]);
export function veglia() { const L = [], verso = e => e > 0 ? -PI / 2 - 0.62 : PI / 2 + 0.62;
  L.push(P('bara', X0, Y0, ZB, 0, 60, COSA), P('coperchio', X0 + 4.55, Y0 + 4.42, ZB, 0, 60, { ...COSA, fa: 'coperchio' }), P('conte', X0, Y0 + 1.5, ZB + 1.5, PI, 33, { fa: 'risorge', senza: true }));
  // two rows of guests in black behind the rope, and the four who are nearest to him
  const T = ['dama', 'signore', 'mago', 'dama', 'signore', 'dama', 'giardiniera', 'signore', 'dama', 'signore', 'signore', 'dama'], T2 = ['signore', 'dama', 'dama', 'pittrice', 'dama', 'signore', 'signore', 'capitano', 'dama', 'signore', 'dama', 'cantante'];
  [494, 506, 532, 544, 570, 582, 608, 620, 684, 696, 722, 734].forEach((z, j) => { for (const e of [1, -1]) L.push(P((e > 0 ? T : T2)[j], X0 + e * (17.2 + 0.9 * ((j * 0.618) % 1)), Y0, z + e, verso(e), 32 + 5 * ((j * 0.618 + (e > 0 ? 0 : 0.5)) % 1), { c: [NERO, PRUGNA, CARBONE][(j + (e > 0 ? 0 : 1)) % 3], fa: 'china' })); });
  for (const [t, x, z] of [['nonna', 17.5, 766], ['dama', -19.5, 768]]) L.push(P(t, x, Y0, z, verso(x > 0 ? 1 : -1) , 36, { c: NERO, fa: 'china' }));
  L.push(P('maggiordomo', 17, Y0, 474, PI + 0.5, 40, { fa: 'inchino' }), P('maggiordomo', -19, Y0, 474, PI - 0.5, 40, { fa: 'inchino' }));
  // round the nest, in the background: the last ones, and the two investigators who have understood nothing. The Count comes too, when he has recovered
  const da = (x, z) => Math.atan2(X0 - x, 690 - z); for (const [t, x, z, c] of [['dama', -50, 876, NERO], ['signore', -38, 912, CARBONE], ['cantante', -26, 920, NERO], ['signore', -13, 928, NERO], ['dama', 0, 931, PRUGNA], ['signore', 14, 925, CARBONE], ['dama', 52, 862, NERO], ['maggiordomo', 41, 913, NERO]]) L.push(P(t, x, Y0, z, da(x, z), 38, { c, fa: 'attorno' }));
  L.push(P('conte', -17, Y0, 886, PI + 0.12, 42, { fa: 'tornato' }), P('detective', -30, Y0, 895, PI - 0.15, 41, { fa: 'attorno' }), P('baffi', -5, Y0, 904, PI + 0.05, 41, { fa: 'attorno' }));
  // the things: candles, cloths over the mirrors, crape across the hall, wreaths, and over the arches the ribbon one reads from the door
  for (const [x, z] of CERI) L.push(P('cero', x, Y0, z, x * 7.3 + z, 34, { cosa: 1 })); for (const [x, z] of LUMI) L.push(P('candela', x, Y0, z, x * 3.1 + z, 14, { ...COSA }));
  for (let k = 0; k < 6; k++) for (const e of [1, -1]) { const z = 518 + 94 * k; if (z < 1000) L.push(P('drappo', e * 65, Y0, z, -e * PI / 2, 135, COSA)); } for (const z of [552, 628, 704, 780]) L.push(P('festone', X0 + 1, 129, z, 0, 210, COSA));
  L.push(P('nastro3', X0, 81, 666, PI, 139, COSA)); [[15.6, 752, 4], [-17.6, 752, 1], [15.6, 519, 2], [-17.6, 519, 4], [15.6, 595, 1], [-17.6, 595, 2]].forEach(([x, z, n]) => { const h = PI + (x > 0 ? 0.34 : -0.34); L.push(P('corona', x, Y0, z, h, 40, { cosa: 1 }), P('nastro' + n, x, Y0, z, h, 40, COSA)); });
  return L; }
// ---------- his place at the table ----------
export const TAVOLO = { x: -256.4, z: 804.5, x2: -287.8 };
export function capotavola() { const { x, z, x2 } = TAVOLO; return [P('trono', x, Y0, z + 3.2, PI, 86, COSA), P('conte', x, 93.0, z, PI, 45, { fa: 'conte', senza: true }), P('trono', x2, Y0, z + 3.2, PI, 86, COSA), P('dama', x2, 93.0, z, PI, 42, { c: NERO, fa: 'vedova', senza: true })]; }
// ---------- the skeleton in the wardrobe ----------
const AR = { x: 125, z: 79.5, h: PI - 0.35, s: 3514, y: 186, k: 80 }, A = { t: -1, a: 0, w: 0 };
export function armadio() { const { x, z, h, k, y } = AR, c = Math.cos(h), s = Math.sin(h), q = k / 90, L = (a, b) => [x + (a * c + b * s) * q, z + (-a * s + b * c) * q], [ax, az] = L(-10.4, 0.55), [bx, bz] = L(10.4, 0.55), [cx, cz] = L(1.2, -3.6); return [P('armadio', x, y, z, h, k, { cosa: 1 }), P('anta', ax, y, az, h, k, { ...COSA, fa: 'anta', e: -1 }), P('anta', bx, y, bz, h + PI, k, { ...COSA, fa: 'anta', e: 1 }), P('scheletro', cx, y + 2.6 * q, cz, h, 42, { fa: 'ossa', senza: true, cosa: 1 })]; }
// ---------- what each one does ----------
const S_ = { cadde: 0 };
export const FARE_LUTTO = {
  coperchio(p) { p.sway = -V.a; },
  // lying down, up like a plank, a look at the kart, wings high; then he is the one who takes fright
  risorge(p, C) { p.vivo = V.a > 0.6 && C.s < BARA.s + 60; const k = V.k, g = V.giu ? V.tg : -1, tr = Math.sin(C.T * 26); p.lean = -1.5 * (1 - k) + (g < 0 ? 0.05 * k * Math.sin(C.T * 2.2) : 0); p.hop = 1.9 * (1 - k) + (g >= 0 && g < 0.22 ? 2.6 * Math.sin(g / 0.22 * PI) : 0); p.sway = 0; const su = sstep(0.75, 1, k); p.ad = p.as = 0.10 + 1.25 * su * (g < 0 ? 0.86 + 0.14 * Math.sin(C.T * 3.4) : 1 + 0.2 * tr); p.sq = 1 + (g >= 0 ? 0.14 * sstep(0, 0.08, g) * sstep(0.5, 0.25, g) : 0.03 * su); p.yaw *= su; p.pit = lerp(0, clamp(p.pit, -0.1, 0.35), su); },
  // the mourners: heads down, one sobs; when a kart is near they raise their heads all together and look at it. When the Count gets up they go down like dominoes
  china(p, C) { const d = p.s - C.s, v = sstep(78, 46, d) * sstep(-34, -10, d), q = 1 - Math.exp(-C.dt * 3.2); p.pp = (p.pp ?? 0.5) + ((v > 0.5 ? p.pit : 0.52) - (p.pp ?? 0.5)) * q; p.yy = (p.yy ?? 0) + ((v > 0.5 ? p.yaw : 0) - (p.yy ?? 0)) * q; p.pit = p.pp; p.yaw = p.yy; const pi = p.f < 0.45 ? 1 - v : 0; p.hop = 0; p.ad = 0; p.as = 0.92 * pi; p.lean = 0.10 * (1 - v); p.sway = 0.018 * Math.sin(C.T * 0.7 + p.f * 9); p.sq = 1 - 0.030 * pi * Math.abs(Math.sin(C.T * 4.6 + p.f * 20));
    if (!V.su) return; const t = V.t - 0.62 - Math.abs(p.z - ZB) * 0.0092; if (t < -0.3) return; const n = sstep(-0.3, 0, t); p.pit = lerp(p.pit, -0.15, n); if (t < 0) { p.hop = 2.4 * Math.sin((t + 0.3) / 0.3 * PI); p.as = p.ad = 1.2 * n; return; } const a = Math.min(1, t / 0.66), c = a * a, b = t > 0.66 ? 0.11 * Math.exp(-(t - 0.66) * 5) * Math.abs(Math.sin((t - 0.66) * 9)) : 0; p.lean = -1.47 * c + b; p.hop = 1.7 * c; p.sway = 0; p.sq = 1; p.ad = p.as = 1.25 - 0.35 * c; p.yaw *= 1 - c; },
  attorno(p, C) { const q = 1 - Math.exp(-C.dt * 2.2), fine = C.s > 4344; if (fine) guarda(p, 24.8, 85, 873, C.dt, 3); p.pp = (p.pp ?? 0.5) + ((fine ? p.pit : 0.48) - (p.pp ?? 0.5)) * q; p.pit = p.pp; if (!fine) p.yaw *= 0.94; p.hop = 0; p.ad = 0; p.as = fine ? 0 : p.f < 0.4 ? 0.85 : 0; p.lean = fine ? 0.16 : 0.08; p.sq = 1 - 0.02 * Math.abs(Math.sin(C.T * 2.6 + p.f * 20)); },
  tornato(p, C) { p.vivo = C.s > BARA.s + 34; FARE_LUTTO.attorno(p, C); p.as = 0; p.lean = 0.10; },
  // the suspects in the hall: perfectly still; only their heads turn
  fissa(p) { p.ad = p.as = p.hop = p.sway = 0; p.sq = 1; p.lean = 0; p.pit = Math.max(p.pit, 0.10); },
  // his fall, on the table, beak first; then he does not move any more
  conte(p, C) { const k = S_.cadde = C.cadde; p.lean = 1.40 * k * k; p.yaw *= 1 - k; p.pit = lerp(p.pit, 0.10, k); p.hop = 4.4 * k; p.ad = p.as = 0.95 * k + 0.75 * C.barcolla * (0.9 + 0.1 * Math.sin(C.T * 15)); p.sq = 1; p.sway = 0.17 * C.barcolla * Math.sin(C.T * 5.2); if (C.barcolla > 0.1) { p.lean += 0.10 * Math.sin(C.T * 3.7 + 1); p.pit = -0.30; p.yaw = 0.3 * Math.sin(C.T * 6); } },
  // the lady in black at the other end does not jump, does not scream: she turns her head, and drinks
  vedova(p, C) { p.hop = p.ad = p.sway = 0; p.sq = 1; p.lean = 0; p.as = 0.62 * sstep(0.2, 1, C.cadde) * sstep(0.35, 0, C.paura); },
  anta(p) { p.h = AR.h + (p.e < 0 ? -A.a : PI + A.a * 0.94); },
  ossa(p, C) { const t = A.t; p.vivo = true; const k = t < 0 ? 0 : sstep(0.12, 0.62, t), o = t < 0 ? 0 : Math.exp(-t * 1.5); p.lean = 0.86 * k + 0.20 * o * k * Math.sin(t * 8.5); p.sway = 0.10 * o * k * Math.sin(t * 11 + 1); p.ad = k * (0.9 + 0.5 * o * Math.sin(t * 13)); p.as = k * (0.9 + 0.5 * o * Math.sin(t * 13 + 1.3)); p.yaw = 0.35 * k * Math.sin(C.T * 1.7) + 0.9 * o * k * Math.sin(t * 9); p.pit = -0.55 * k + 0.25 * o * k * Math.sin(t * 15); p.sq = 1; p.hop = 0; } };
// ---------- the flames: a drop of light with its glow, and a warm pool on the floor. They go low and blue when somebody who should not gets up ----------
const uB = { value: 0 }, uV = { value: 1 };
const fiammaM = () => { const m = new THREE.ShaderMaterial({ uniforms: { uT: CU.uT, uB, uV }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, side: THREE.DoubleSide,
  vertexShader: 'attribute vec4 aP, aS; uniform float uT; varying vec2 v; varying vec4 k; void main(){ v=position.xy; float f=aP.w; k=vec4(aS.z,.84+.16*sin(uT*(9.+5.*f)+f*40.)*sin(uT*(5.3+2.*f)+f*17.),f,aS.x/aS.y); vec4 q; if(aS.z>.5) q=modelViewMatrix*vec4(aP.xyz+vec3(position.x,0.,position.y)*aS.y,1.); else { q=modelViewMatrix*vec4(aP.xyz,1.); q.xy+=position.xy*aS.y; q.z+=aS.y*.2; } gl_Position=projectionMatrix*q; }',
  fragmentShader: 'varying vec2 v; varying vec4 k; uniform float uT, uB, uV; void main(){ float r=length(v); if(r>1.) discard; vec3 cal=mix(vec3(1.,.50,.15),vec3(.05,.62,.72),uB), cuo=mix(vec3(1.,.80,.42),vec3(.50,1.,1.),uB); vec3 c; if(k.x>.5) c=cal*exp(-r*r*3.6)*smoothstep(1.,.5,r)*.17; else { float h=k.w*mix(1.,.62,uB), y=(v.y+h*.10)/h, x=v.x+.11*h*sin(uT*7.+k.z*50.+y*3.)*max(0.,y); float w=.34*h*sqrt(max(0.,y))*max(0.,1.-y)*1.6; float fl=y>0.&&y<1.?smoothstep(w,w*.30,abs(x)):0.; c=cal*(exp(-r*r*6.)*.20+exp(-r*r*46.)*.45)*smoothstep(1.,.55,r)+cuo*fl*(1.15-.45*y); } gl_FragColor=vec4(c*k.y*uV,1.);\n#include <colorspace_fragment>\n }' }); m.name = 'villa_ceri'; return m; };
function fiamme(X) { const L = []; const una = (x, y, z, h, a, p) => { const f = Math.abs(Math.sin(x * 12.9 + z * 78.2) * 43758.5) % 1; L.push([x, y, z, f, h, a, 0, 0]); if (p) L.push([x, Y0 + 0.09, z, f, h, p, 1, 0]); }; for (const [x, z] of CERI) una(x, Y0 + 10.55, z, 2.3, 7.5, 9); for (const [x, z] of LUMI) una(x, Y0 + 2.85, z, 1.45, 4.2, 5.2);
  const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); const q = new THREE.InstancedInterleavedBuffer(new Float32Array(L.flat()), 8); g.setAttribute('aP', new THREE.InterleavedBufferAttribute(q, 4, 0)); g.setAttribute('aS', new THREE.InterleavedBufferAttribute(q, 4, 4)); g.instanceCount = L.length; const m = vivo(new THREE.Mesh(g, fiammaM())); m.renderOrder = 5; X.G.add(m); }
// ---------- wine on the cloth, and drops of something on the floors ----------
let macchia_ = null; const macchiaT = () => macchia_ ||= (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d'); let s = 5; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; x.fillStyle = '#fff'; x.beginPath(); for (let i = 0; i <= 80; i++) { const a = i / 80 * PI * 2, k = 78 + 13 * Math.sin(a * 3 + 1) + 9 * Math.sin(a * 5 + 2) + 6 * Math.sin(a * 9) + 3 * Math.sin(a * 17 + 1); x.lineTo(128 + Math.cos(a) * k, 128 + Math.sin(a) * k); } x.fill(); for (let i = 0; i < 26; i++) { const a = r() * PI * 2, d = 88 + r() * 34, q = 1.5 + 6.5 * r() * r(); x.beginPath(); x.ellipse(128 + Math.cos(a) * d, 128 + Math.sin(a) * d, q * (1 + r() * 0.9), q, a, 0, 7); x.fill(); } const t = new THREE.CanvasTexture(c); t.anisotropy = 4; return t; })();
let pozza = null; function vino(X) { const m = vivo(new THREE.Mesh(piatta(), terraM(macchiaT(), 0x4a0410, 0.93))); m.position.set(TAVOLO.x - 1.4, 95.12, TAVOLO.z - 21); m.renderOrder = 1; m.scale.set(0.01, 1, 0.01); X.G.add(m); pozza = m; }
function gocce(X) { const S = []; for (let s = 996, i = 0; s < 1552; s += 7.5 + 3.5 * Math.abs(Math.sin(i * 2.7)), i++) S.push([s, 2.7 * Math.sin(s * 0.019 + 1) + 1.3 * Math.sin(s * 0.057), 0.55 + 0.9 * Math.abs(Math.sin(i * 1.9)), i]); const m = vivo(new THREE.InstancedMesh(piatta(), terraM(macchiaT(), 0x3f0614, 0.90), S.length)), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(0, 0, 0, 'YXZ'), K = new THREE.Vector3(), p = new THREE.Vector3(), t = {}; S.forEach(([s, u, k, i], j) => { const w = worldAt(s, u), pe = Math.atan2(roadY(s + 3) - roadY(s - 3), 6); pathAt(s, t); Q.setFromEuler(E.set(-pe, t.h, 0)); m.setMatrixAt(j, M.compose(p.set(w.x, roadY(s) + 0.11, w.z), Q, K.set(1.35 * k, 1, 2.0 * k))); }); m.renderOrder = 1; X.G.add(m); }
// takes away one of the things that a room repeats, with its flames
function togli(X, nome, qui) { const f = X.file?.find(q => q.im === X.rip?.[nome]?.[0]?.instanceMatrix); if (!f) return; let k = 0; for (let i = 0; i < f.n; i++) { if (qui(f.c[i * 4], f.c[i * 4 + 2])) continue; if (k !== i) { f.c.copyWithin(k * 4, i * 4, i * 4 + 4); f.M0.copyWithin(k * 16, i * 16, i * 16 + 16); f.L0.copyWithin(k * 4, i * 4, i * 4 + 4); } k++; } f.n = k; f.sporca = true; const p = X.al?.geometry.attributes.position; if (p) { for (let i = 0; i < p.count; i++) if (qui(p.getX(i), p.getZ(i))) p.setY(i, -900); p.needsUpdate = true; } }
// ---------- which room gets what ----------
export function lutto(id, giro, X) { if (id === 'ballo') { for (const n of ['pianta', 'divano', 'paletto', 'cordone', 'specchio']) /* (no lemon trees, no red ropes: the road is between the candles) */ for (const m of X.rip?.[n] || []) m.visible = false; fiamme(X); azzera(); } if (id === 'sala') { vino(X); togli(X, 'candelabro', (x, z) => Math.hypot(x + 261.6, z - 766.6) < 5); } /* (nothing in front of him when he falls) */ if (id === 'cucina') gocce(X); if (id === 'soffitta') Object.assign(A, { t: -1, a: 0, w: 0 }); }
export function luttoVia() { azzera(); Object.assign(A, { t: -1, a: 0, w: 0, sotto: false }); S_.cadde = 0; pozza = null; macchia_?.dispose(); macchia_ = null; uB.value = 0; }
// ---------- the slope of velvet: what the karts jump from ----------
aggiungi('bara', BARA.L + BARA.D + 30, function* (grp, items, s0) { items.push({ kind: 'ramp', tipo: 'bara', s: s0, u: 0, L: BARA.L, H: BARA.H, W: BARA.W, salto: 0.95, muro: BARA.D, prof: z => BARA.H * Math.pow(clamp(z / BARA.L, 0, 1), 1.25), sopra: () => {}, vola: () => {} }); yield; });
// the coffin is as wide as two karts: up the slope, or well round it
export const giro_ = u => { const l = -6.9, h = 7.9, c = 3.4; return Math.abs(u) <= c || u <= l || u >= h ? u : u < 0 ? (u > -5 ? -c : l) : (u < 5.4 ? c : h); };
export const luttoVerso = (s, k) => s > 4030 && s < BARA.s + BARA.L + BARA.D + 6 ? (k % 2 ? 1 : -1) * 8.6 : null; // (the rivals go round it, through the arches at the sides)
export const blu = () => V.blu; export const occhi = s => Math.max(0.42 * sstep(120, 170, s) * sstep(500, 450, s), 0.55 * V.blu * sstep(3990, 4030, s)); // how much the eyes shine in the dark
// ---------- every frame. K: what the game does (sounds, points) ----------
export function luttoTick(dt, T, st, attivo, corre, K) { if (!attivo || !dt) return; const s = st.s;
  if (pozza && s > 600 && s < 1100) { const k = S_.cadde > 0.5 ? pozza.userData.k = Math.min(1, (pozza.userData.k || 0) + dt / 3.4) : pozza.userData.k = 0, q = 0.02 + Math.sqrt(k); pozza.scale.set(11.5 * q, 1, 17 * q); }
  // the wardrobe
  if (s > 3180 && s < 3760) { const d = AR.s - s; if (A.t < 0 && corre && d < 92 && d > 10) { A.t = 0; K.armadio(); } if (A.t >= 0) { A.t += dt; A.w += ((2.0 - A.a) * 60 - A.w * 6.5) * dt; A.a = Math.min(2.5, A.a + A.w * dt); if (!A.sotto && d < -1 && corre) { A.sotto = true; K.scheletro(); } } } else if (s < 3180 && A.t >= 0) Object.assign(A, { t: -1, a: 0, w: 0, sotto: false });
  // the coffin
  const d = BARA.s - s; if (d > 330) { if (V.su || V.a || V.n) azzera(); uB.value = 0; return; } if (d < -190) return;
  if (corre && !V.su && d < 232 && d > 124) { V.q -= dt; if (V.q <= 0) { V.n++; V.q = V.n % 4 === 0 ? 0.62 : 0.24; V.bu = 1; K.bussa(clamp(1.25 - d / 260, 0.3, 1)); } } V.bu = Math.max(0, V.bu - dt * 5.5);
  if (corre && !V.su && d <= 124 && d > 0) { V.su = true; V.t = 0; V.w = 9; cielo.lampo = 1; K.apre(); } if (V.su) V.t += dt;
  if (V.su) { V.w += ((1.95 - V.a) * 62 - V.w * 6) * dt; V.a = Math.min(2.35, V.a + V.w * dt); } else V.a = 0.055 * V.bu * Math.abs(Math.sin(V.bu * 9));
  if (corre && V.su && !V.giu && d < 45) { V.giu = true; V.tg = 0; K.spavento(); } if (V.giu) V.tg += dt; const k = V.su ? clamp((V.t - 0.22) / 1.0, 0, 1) : 0, e = k * k * (3 - 2 * k), g = V.giu ? clamp((V.tg - 0.18) / 0.42, 0, 1) : 0; V.k = e * (1 - g * g);
  V.blu = lerp(V.blu, V.su && !(V.giu && V.tg > 0.5) ? 1 : 0, 1 - Math.exp(-dt * (V.su ? 6 : 2))); uB.value = V.blu; uV.value = 1 - 0.25 * V.blu;
  if (corre && !(st.hopY > 0.4) && !(st.rampY > 0.1) && d < 24 && d > -(BARA.L + BARA.D + 2)) { const v = giro_(st.u), q = clamp((24 - d) / 22, 0, 1); if (v !== st.u) { st.u += (v - st.u) * (1 - Math.exp(-dt * (2 + 9 * q))); if (q === 1) st.u = v; } } }
export const lutto_ = () => ({ V, A, AR }); // (for the tests)
semeDi(102, () => [fiammaM(), terraM(segnaposto, 0xffffff, 0.9)]); // made ready before the start
