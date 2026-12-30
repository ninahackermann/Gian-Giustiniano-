// The Origini course, the age of people: around the march of human evolution the Palaeolithic is alive. Furs, fire, flint, paintings on the rock and nothing else:
// hominids who roast a haunch right under uncle Vania's sign against fire, families around the fires, huts of mammoth bones, people who chip stones,
// paint, wave, stare or run away as the karts go by; at the end hunters and mammoths gallop beside the last sprint.
// Models: art/blender/paleolitico.py and uomini.py (the running mammoth). Every design is original.
import * as THREE from 'three';
import { rng, worldAt, pathAt, heightAt, isMobile, sstep, lerp } from './core.js';
import { build, materialOf, cartoon } from './modelli.js';
import { V3, tex } from './strade.js';
import { semplifica, snella } from './leggero.js';
import { dipinta, logora } from './valle.js';
import { vesti, ruvido, fuoco, brucia, pennelli, N3 } from './tempo.js';

export const IDS4 = 'mammut_corsa paleo_a paleo_b paleo_c paleo_d paleo_e omi_a zio parete vania cosciotto'.split(' ');
const tp = {}, hAt = s => { pathAt(s, tp); return tp.h; }, SU = V3(0, 1, 0), INIZIO = 3760; // from here on this part can be seen
const SPIEDO = [4230, -22.4], VANIA = [4243, -19.6], PARETI = [[4436, 26.5], [4574, 23.5]], verso = sd => -sd * (Math.PI / 2 + 0.55); // towards the road, and a little towards who is coming
const FUOCHI = [[...SPIEDO, 2.0], [4272, 26, 1.3], [4338, 26.5, 1.8], [4604, 25, 1.5], [4684, 28.5, 1.6]];
const CORSA = [[4672, -20.6, 2.35, 0], [4684, -24.2, 2.1, 2], [4693, -19.9, 1.2, 4], [4702, -22.6, 2.25, 1]], CACCIA = 4664, FUGA = [4806, 4878]; // the herd: where each one starts, how far from the middle, how big; where they turn away

const CAPANNE = [[4330, 44, 2.5], [4356, 50, 2.7], [4448, 46, 2.6], [4596, 44, 2.6], [4622, 50, 2.5], [4606, -42, 2.6]];
// where nothing must grow: fires, huts, painted rocks, mammoths, the time machine, the arch, the way of the herd
const PIENO = [...FUOCHI.map(([s, u]) => [s, u, 9]), ...CAPANNE.map(([s, u]) => [s, u, 13]), ...PARETI.map(([s, u]) => [s, u, 11]), [...VANIA, 9], [4292, -24, 9], [4446, -23.5, 9], [4319, -41, 13], [4466, -41, 13], [4225, -31, 13], [4251, -40, 13], [4561, -17, 7], [4578, -27, 11], [4640, 25, 15], [4640, -25, 15]];
export const occupato = (s, u) => Math.abs(u) < 21 || s > 4640 && s < 4890 && u < 0 && u > -36 || PIENO.some(([a, b, r]) => Math.hypot(s - a, u - b) < r);

// ==================== the people ====================
// One mesh for each kind of people, drawn many times: legs, arms and back are turned in the shader by a few numbers for each person.
// What is held in the right hand (mano_d) goes where the hand goes but keeps its own tilt: a spear stays upright. Far away a lighter mesh is enough.
const PEZZI = ['', 'gamba_s', 'gamba_d', 'braccio_s', 'braccio_d', 'mano_d'], fatti = {}, VICINO = isMobile ? 20 : 46, LONTANO = isMobile ? 80 : 130, VUOTA = 99; // VUOTA as the tilt: nothing in the hand
function sagomaDi(D, chi, lontano) { // all the pieces of a person in one mesh, each point knows which limb it belongs to
  return fatti[chi + lontano] ||= (() => { const d = D[chi], p = [], n = [], c = [], q = [], pl = [], ix = [], pv = [], br = [], piv = { ...d.piv };
    const torcia = gr => gr.part === 'braccio_d' && (gr.g.e > 2 || gr.g.r < 0.3), asta = d.groups.find(gr => torcia(gr) && !(gr.g.e > 2)); // the torch of Homo erectus is a piece of the arm: here it becomes a thing in the hand
    if (asta && !piv.mano_d) { asta.geo.computeBoundingBox(); const b = asta.geo.boundingBox, a = piv.braccio_d; piv.mano_d = [a[0] + (b.min.x + b.max.x) / 2, a[1] + lerp(b.min.y, b.max.y, 0.34), a[2] + (b.min.z + b.max.z) / 2]; }
    for (const gr of d.groups) { const tenuto = torcia(gr) || gr.part === 'mano_d'; const g = lontano ? semplifica(gr.geo, (isMobile ? 0.056 : 0.040) * (lontano === '_ll' ? 2 : 1), false, 0.95) : gr.geo, A = g.attributes, v = piv[gr.part] || [0, 0, 0], b = p.length / 3, k = tenuto ? 5 : Math.max(0, PEZZI.indexOf(gr.part || '')), luce = gr.g.e > 0 ? 1.7 : 1, ruga = A.aRMC ? i => A.aRMC.getX(i) : () => gr.g.r; // the roughest parts are fur
      for (let i = 0; i < A.position.count; i++) { p.push(A.position.getX(i) + v[0], A.position.getY(i) + v[1], A.position.getZ(i) + v[2]); n.push(A.normal.getX(i), A.normal.getY(i), A.normal.getZ(i)); c.push(A.color.getX(i) * luce, A.color.getY(i) * luce, A.color.getZ(i) * luce); q.push(k); pl.push(!tenuto && ruga(i) > 0.93 ? 1 : 0); pv.push(...(piv[PEZZI[k]] || [0, 0, 0])); br.push(...(piv[PEZZI[4]] || [0, 0, 0])); } for (let i = 0; i < g.index.count; i++) ix.push(b + g.index.getX(i)); }
    const g = new THREE.BufferGeometry(), at = (k, a, n) => g.setAttribute(k, new THREE.Float32BufferAttribute(a, n)); at('position', p, 3); at('normal', n, 3); at('color', c, 3); at('aPart', q, 1); at('aPelo', pl, 1); at('aPv', pv, 3); at('aBr', br, 3); g.setIndex(ix); return { g, m: follaM() }; })(); }
let follaU = null; const follaM = () => { if (follaU) return follaU;
    const m = cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.84 }), 0.13, 0.32), f = m.onBeforeCompile;
    m.onBeforeCompile = (sh, r) => { f.call(m, sh, r); sh.vertexShader = `attribute float aPart, aPelo; attribute vec3 aPv, aBr; attribute vec4 aG, aB; varying vec3 vOb; varying float vPelo;
mat3 gX(float a){ float c=cos(a), s=sin(a); return mat3(1.,0.,0., 0.,c,s, 0.,-s,c); } mat3 gZ(float a){ float c=cos(a), s=sin(a); return mat3(c,s,0., -s,c,0., 0.,0.,1.); }\n` + sh.vertexShader
        .replace('#include <beginnormal_vertex>', `#include <beginnormal_vertex>
 int pz=int(aPart+.5); mat3 gR=mat3(1.); if(pz==1) gR=gX(aG.x); else if(pz==2) gR=gX(aG.y); else if(pz==3) gR=gX(aG.z)*gZ(aB.x); else if(pz==4) gR=gX(aG.w)*gZ(aB.y); else if(pz==5) gR=aB.w>50. ? mat3(0.) : gX(aB.w); mat3 gC=gX(aB.z); objectNormal=gC*(gR*objectNormal);`)
        .replace('#include <begin_vertex>', '#include <begin_vertex>\n vOb=position; vPelo=aPelo; vec3 gM=pz==5 ? gX(aG.w)*gZ(aB.y)*(aPv-aBr)+aBr : aPv; transformed=gC*(gR*(transformed-aPv)+gM);');
      sh.fragmentShader = 'varying vec3 vOb; varying float vPelo; float altH;\n' + N3 + sh.fragmentShader
        .replace('#include <color_fragment>', '#include <color_fragment>\n altH=0.; if(vPelo>.5){ vec3 q=vOb*vec3(44.,8.,44.); float l=1./(1.+1.4*length(fwidth(q))), H=n3(q)*.6+n3(q*2.2+4.)*.4; diffuseColor.rgb*=1.+(H-.5)*1.9*l; altH=H*l*.05; }')
        .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n if(vPelo>.5){ vec3 dx=dFdx(-vViewPosition), dy=dFdy(-vViewPosition), r1=cross(dy,normal), r2=cross(normal,dx); float de=dot(dx,r1); normal=normalize(abs(de)*normal-sign(de)*(dFdx(altH)*r1+dFdy(altH)*r2)); }'); }; // the hairs of the furs
    m.customProgramCacheKey = () => 'folla'; return follaU = m; };
const TINTE = [0xffffff, 0xf0e6de, 0xfff2e6, 0xe6d8ce, 0xfff8f0, 0xdccdc2];
function schiera(D, chi, max, lontano) { const { g, m } = sagomaDi(D, chi, lontano), o = new THREE.InstancedMesh(g.clone(), m, max); for (const k of ['aG', 'aB']) o.geometry.setAttribute(k, new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4).setUsage(THREE.DynamicDrawUsage)); o.instanceMatrix.setUsage(THREE.DynamicDrawUsage); o.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(max * 3).fill(1), 3); o.frustumCulled = false; o.receiveShadow = true; o.castShadow = !isMobile; o.count = 0; return o; }
// who is where, and what they are doing: the kinds follow the march of evolution on the left of the road
function popolo() {
  const L = [], r = rng(87), S = 'saluta', V = 'guarda', X = 'scappa', A = 'paleo_a', B = 'paleo_b', C = 'paleo_c', D = 'paleo_d', E = 'paleo_e', H = 'omi_a', R = 'erectus', MANTI = [[1, 1, 1], [1.45, 1.25, 1.1], [0.72, 0.70, 0.72], [1.6, 1.05, 0.75]];
  const uno = (modo, chi, s, u, o = {}) => L.push({ modo, chi, s, u, k: 3.05 + r() * 0.35, f: r() * 6.28, c: chi === H ? new THREE.Color(...MANTI[L.length % 4]) : new THREE.Color(TINTE[r() * TINTE.length | 0]).multiplyScalar(chi === R ? 0.72 : 1), v: r(), ...o });
  const fila = (chi, modi, s0, s1, sd, n) => { for (let i = 0; i < n; i++) uno(modi[i % modi.length], chi[i % chi.length], lerp(s0, s1, (i + 0.5 + (r() - 0.5) * 0.5) / n), sd * (18 + (i & 1) * 1.7 + r() * 0.5)); };
  const cerchio = (chi, [s, u], raggio, angoli, modo = 'siede') => angoli.forEach((a, i) => uno(modo, chi[i % chi.length], s + raggio * Math.cos(a), u + raggio * Math.sin(a), { giro: a }));
  fila([H, H, R], [V, S, X, S, V], 4188, 4218, -1, 6); cerchio([H], [4212, 26], 2.4, [0.3, 2.4, 4.5], 'scheggia');
  cerchio([H, R, H, H], SPIEDO, 4.5, [-0.95, -0.32, 0.30, 0.86]); uno('gira', H, SPIEDO[0], SPIEDO[1] + 4.35, { k: 3.5 }); uno('protesta', 'zio', VANIA[0] + 7.2, -17.9, { k: 3.7 }); // the haunch, and who does not agree
  fila([R, H, R], [S, V, S, X, V], 4254, 4284, -1, 6); cerchio([R, H, H], FUOCHI[1], 3.3, [0.2, 2.2, 4.4]);
  fila([A, B, D, A, C, B, D], [S, V, S, S, V, S, X], 4326, 4353, -1, 9); cerchio([C, B, D, A, B], FUOCHI[2], 4.0, [0.2, 1.4, 2.6, 4.0, 5.3]); cerchio([A], [4322, 24], 0, [2.4], 'scheggia');
  fila([E, B, D, E, C], [S, S, X, V, S], 4421, 4440, -1, 6); fila([E, B, E, D, A], [S, V, S, S, X], 4462, 4488, -1, 8); cerchio([E], [4474, -23.5], 2.0, [0.6, 3.4], 'scheggia');
  fila([E, B, D, E, A], [V, S, S, X, S], 4592, 4632, -1, 10); fila([B, E, C, D, E], [S, V, S, S], 4398, 4452, 1, 8); cerchio([C, B, D, E], FUOCHI[3], 3.6, [0.2, 1.7, 3.3, 4.9]);
  cerchio([C, B, D, E, A], FUOCHI[4], 3.8, [0.2, 1.4, 2.7, 4.0, 5.2]); fila([B, E, D, C], [S, S, V], 4732, 4778, 1, 8); // the sign "Oggi" stays in sight
  PARETI.forEach(([s, u], j) => { const v = verso(Math.sign(u)), q = (t, d) => [s + Math.cos(v) * d - Math.sin(v) * t, u + Math.sin(v) * d + Math.cos(v) * t]; uno('dipinge', E, ...q(-2.6, 1.5), { giro: v }); uno('dipinge', j ? D : B, ...q(1.9, 1.5), { giro: v }); uno('siede', C, ...q(4.6, 2.6), { giro: v + 0.5 }); });
  for (let i = 0; i < 7; i++) uno('corre', i % 3 === 1 ? A : E, CACCIA + i * 6.2, -(17.7 + (i % 2) * 0.5), { k: 3.2, f: i * 1.3 });
  return L; }

let gente = null; export const folla = (s, u) => (gente ||= popolo()).some(q => Math.abs(q.s - s) < 4.6 && Math.abs(q.u - u) < 4.6) || (s > 4640 && s < 4890 && u < 0) || PIENO.some(([a, b, r]) => Math.hypot(s - a, u - b) < r * 0.8);

// ==================== the things ====================
// uncle Vania's sign: no fire here. Big letters painted with a finger, a flame, a red cross over it
const cartaVania = () => tex(1200, 1000, (g, w, h) => { const r = rng(5); g.lineCap = g.lineJoin = 'round';
  g.fillStyle = '#f3e4c2'; g.globalAlpha = 0.88; g.beginPath(); for (let i = 0; i <= 90; i++) { const a = i / 90 * Math.PI * 2, c = Math.cos(a), s = Math.sin(a), k = 1 / Math.max(Math.abs(c), Math.abs(s)); g.lineTo(w / 2 + c * k * (w / 2 - 26 - r() * 16), h / 2 + s * k * (h / 2 - 24 - r() * 16)); } g.fill(); g.globalAlpha = 1; // whitewash, so that everything can be read from afar
  const tratto = (P, c, l) => { g.strokeStyle = c; for (let q = 0; q < 3; q++) { g.lineWidth = l * [1, 0.86, 0.7][q]; g.beginPath(); P.forEach(([x, y], i) => { const X = x + (r() - 0.5) * l * 0.16, Y = y + (r() - 0.5) * l * 0.16; i ? g.lineTo(X, Y) : g.moveTo(X, Y); }); g.stroke(); } };
  const T = { Z: [[[0, 0], [1, 0.02], [0, 1], [1.02, 0.98]]], I: [[[0.5, 0], [0.5, 1]]], O: [[...Array(25)].map((_, i) => [0.5 + 0.5 * Math.sin(i / 24 * 6.283), 0.5 - 0.5 * Math.cos(i / 24 * 6.283)])], V: [[[0, 0], [0.5, 1], [1, 0]]], A: [[[0, 1], [0.5, 0], [1, 1]], [[0.2, 0.66], [0.8, 0.66]]], N: [[[0, 1], [0.02, 0], [0.98, 1], [1, 0]]] };
  let x = 96; const H = 200, y = 64; for (const k of 'ZIO VANIA') { if (k === ' ') { x += 46; continue; } const l = k === 'I' ? 26 : k === 'O' ? 122 : 100, dy = (r() - 0.5) * 12; for (const P of T[k]) tratto(P.map(([a, b]) => [x + a * l, y + dy + b * H]), '#1c0c06', 40); x += l + 38; }
  const F = (k, c, dx = 0) => { const X = w / 2 + dx, Y = 916, q = (a, b) => [X + a * k * 1.62, Y + b * k * 1.06]; g.fillStyle = c; g.beginPath(); g.moveTo(...q(0, 0)); g.bezierCurveTo(...q(-190, 0), ...q(-230, -190), ...q(-120, -300)); g.bezierCurveTo(...q(-118, -230), ...q(-86, -214), ...q(-70, -236)); g.bezierCurveTo(...q(-52, -330), ...q(-70, -430), ...q(24, -540)); g.bezierCurveTo(...q(30, -430), ...q(96, -380), ...q(104, -276)); g.bezierCurveTo(...q(124, -290), ...q(136, -320), ...q(138, -352)); g.bezierCurveTo(...q(236, -210), ...q(200, 0), ...q(0, 0)); g.fill(); };
  F(1.06, '#3a160a'); F(1.0, '#f0560d'); F(0.68, '#ffa31a', 6); F(0.36, '#ffe676', 2); tratto([[250, 884], [952, 938]], '#4a2712', 42); tratto([[256, 940], [946, 880]], '#5d3318', 42); // the fire and its logs
  for (const P of [[[176, 342], [1026, 934]], [[1030, 344], [172, 930]]]) { tratto(P, '#fff3da', 82); tratto(P, '#5a0805', 68); tratto(P, '#e0140e', 54); } logora(g, r, w, h, 2200); });
const cartaRoccia = seme => tex(1024, 512, (g, w, h) => { const r = rng(seme), { O, tr, bisonte, cervo, mano } = pennelli(g, r), mammut = (x, y, k, c) => { const q = L => L.map(([a, b]) => [x + a * k, y + b * k]); g.globalAlpha = 0.88; tr(q([[70, 40], [74, -6], [52, -34], [10, -40], [-22, -58], [-46, -64], [-62, -44], [-66, -14], [-70, 22], [-62, 40], [-56, 10], [-44, 6], [-40, 24], [30, 26], [70, 40]]), c, 5 * k, true); for (const a of [-36, -20, 44, 60]) tr(q([[a, 10], [a + 2, 40], [a, 62]]), c, 13 * k); tr(q([[-58, -8], [-84, 16], [-96, -6], [-90, -22]]), c, 4 * k); };
  const omino = (x, y, k) => { g.globalAlpha = 0.95; tr([[x, y - 26 * k], [x, y + 10 * k]], O[3], 6 * k); tr([[x, y + 10 * k], [x - 12 * k, y + 38 * k]], O[3], 5 * k); tr([[x, y + 10 * k], [x + 13 * k, y + 36 * k]], O[3], 5 * k); tr([[x - 18 * k, y - 4 * k], [x, y - 15 * k], [x + 24 * k, y - 22 * k]], O[3], 5 * k); tr([[x - 14 * k, y - 30 * k], [x + 58 * k, y - 16 * k]], O[3], 3.4 * k); g.fillStyle = O[3]; g.beginPath(); g.arc(x, y - 35 * k, 8.5 * k, 0, 7); g.fill(); };
  if (seme & 1) { mammut(610, 190, 1.75, O[0]); bisonte(300, 170, 1.55, O[2]); cervo(860, 330, 1.35, O[2]); omino(420, 350, 1.25); omino(500, 372, 1.15); omino(590, 350, 1.2); mano(120, 330, 1.35, -0.2, O[0]); mano(226, 372, 1.2, 0.2, O[3]); mano(930, 130, 1.2, 0.1, O[0]); }
  else { bisonte(560, 170, 2.0, O[0]); cervo(270, 200, 1.7, O[2]); cervo(800, 330, 1.45, O[0]); mammut(420, 360, 1.15, O[2]); mano(110, 340, 1.3, -0.25, O[3]); mano(920, 150, 1.3, 0.2, O[0]); mano(640, 380, 1.25, 0.05, O[2]); omino(160, 150, 1.1); omino(720, 180, 1.1); }
  g.globalAlpha = 0.8; for (let i = 0; i < 22; i++) { g.fillStyle = O[0]; g.beginPath(); g.arc(250 + i * 24, 458 + 8 * Math.sin(i * 0.7), 7, 0, 7); g.fill(); } logora(g, r, w, h, 5200); });
const carte = {}, carta = (k, f) => carte[k] ||= f();

let G = null, M = null, T = 0;
const a4 = (g, i, x, y, z, w) => { const a = g.array; a[i * 4] = x; a[i * 4 + 1] = y; a[i * 4 + 2] = z; a[i * 4 + 3] = w; };
export function uominiPosa(radice, D) {
  G = new THREE.Group(); M = { corsa: [], fuochi: [], tratti: [] }; radice.add(G);
  const metti = (o, s, u, ry, k = 1, giu = 0) => { const p = worldAt(s, u); o.position.set(p.x, heightAt(s, u) - giu, p.z); o.rotation.y = hAt(s) + ry; o.scale.setScalar(k); o.userData.s = s; G.add(o); return o; };
  const serie = (id, L, veste, cella) => { const d = D[id]; for (const gr of d.groups) { const g = isMobile && gr.g.r < 0.8 ? gr.legU ||= semplifica(gr.geo, cella, false, 0.9) : gr.geo, m = new THREE.InstancedMesh(g, veste(gr.g) || materialOf(gr.g), L.length); L.forEach(([s, u, ry, k], i) => { const p = worldAt(s, u); m.setMatrixAt(i, new THREE.Matrix4().compose(V3(p.x, heightAt(s, u) - 0.15, p.z), new THREE.Quaternion().setFromAxisAngle(SU, hAt(s) + ry), V3(k, k, k))); }); m.castShadow = !isMobile; m.receiveShadow = true; m.computeBoundingSphere(); G.add(m); M.tratti.push({ m, S: L.map(q => q[0]), tutte: m.instanceMatrix.array.slice(), k: '' }); } };
  serie('capanna', [...CAPANNE].sort((a, b) => a[0] - b[0]).map(([s, u, k]) => [s, u, verso(Math.sign(u)), k]), g => g.r > 0.52 && !(g.e > 0) ? ruvido(g, 'cuoio') : null, 0.17);
  for (const [s, u, k] of FUOCHI) { const b = metti(build(D.falo), s, u, 0, k), f = fuoco(b, k); G.add(f.g); M.fuochi.push([b, f]); }
  M.spiedo = metti(build(D.cosciotto), ...SPIEDO, Math.PI, 1.0, 0.1); M.vania = metti(build(D.vania), ...VANIA, Math.PI - 0.20, 1.06, -1.5); M.vania.rotation.z = 0.035;
  M.vania.traverse(o => { if (o.isMesh && o.userData.g?.r === 0.9 || o.isMesh && o.userData.g?.r > 0.87 && o.userData.g?.r < 0.93) o.material = dipinta(o.material, carta('vania', cartaVania), 'vec2(vDis.x/8.4+.5,(vDis.y-3.)/7.)', '.42*step(0.,vDis.z)', 'v'); });
  PARETI.forEach(([s, u], i) => { const g = metti(build(D.parete), s, u, verso(Math.sign(u)), 1.12, 0.5); g.traverse(o => { if (o.isMesh) o.material = dipinta(ruvido(o.userData.g, 'parete'), carta('roccia' + i, () => cartaRoccia(41 + i)), 'vec2(vDis.x/10.4+.5,(vDis.y-.55)/5.1)', '.06', 'r'); }); });
  for (const [s, u, k, f] of CORSA) { const g = vesti(build(D.mammut_corsa), 'pelo'); g.scale.setScalar(k); if (isMobile) snella(g, ['proboscide', 'coda', 'gamba_as', 'gamba_ad', 'gamba_ps', 'gamba_pd'].map(n => g.userData.parts[n]), 0.07)(true); G.add(g); M.corsa.push({ g, s0: s, u, k, f, x: 0, v: 0 }); }
  M.gente = popolo(); M.specie = {}; for (const chi of new Set(M.gente.map(p => p.chi))) for (const l of ['', '_l', '_ll']) { const o = schiera(D, chi, M.gente.filter(p => p.chi === chi).length, l); M.specie[chi + l] = o; G.add(o); }
  for (const p of M.gente) p.gamba = D[p.chi].piv.gamba_s[1]; G.traverse(o => { if (o.isMesh) o.userData.keep = true; });
}
export function uominiVia() { if (G) G.traverse(o => { if (o.isInstancedMesh) { o.dispose(); if (o.geometry.attributes.aG) o.geometry.dispose(); } }); G = M = null; }
const Q = new THREE.Quaternion(), Mm = new THREE.Matrix4(), va = V3(), vb = V3();
export function uominiTick(dt, st, corre, fai) {
  if (!M) return; T += dt; const s = st.s, qui = s > INIZIO; G.visible = qui; if (!qui) { for (const c of M.corsa) c.x = c.v = 0; M.partita = 0; return; }
  const vic = (q, d = 330) => q > s - 40 && q < s + d;
  for (const q of M.tratti) { let a = 0, b = 0; for (const x of q.S) { if (x < s - 30) a++; if (x < s + 270) b++; } const k = a + '-' + b; if (k === q.k) continue; q.k = k; q.m.count = b - a; q.m.visible = b > a; if (b > a) { q.m.instanceMatrix.array.set(q.tutte.subarray(a * 16, b * 16)); q.m.instanceMatrix.needsUpdate = true; } } // of a row of equal things only those from here on
  for (const [b, f] of M.fuochi) { b.visible = f.g.visible = vic(b.userData.s, 260); if (f.g.visible) brucia(f); }
  M.vania.visible = vic(VANIA[0], 420); M.spiedo.visible = vic(SPIEDO[0], 300); M.spiedo.userData.parts.spiedo.rotation.x = -T * 1.5;
  // the herd: it starts as we come to the arch, gallops ahead of us to the finish and then turns away; it goes nearly as fast as we do, so it stays in sight
  if (s < CORSA[0][0] - 84) { M.partita = 0; for (const c of M.corsa) c.x = c.v = 0; } else if (!M.partita) { M.partita = 1; if (corre) { fai.barrito(); fai.mandria?.(); } } if (M.partita) M.partita += dt;
  for (const c of M.corsa) { const { g } = c, P = g.userData.parts, via = M.partita > c.f * 0.09; c.v = lerp(c.v, via ? Math.min(46, Math.max(15, st.v * 0.92)) : 0, 1 - Math.exp(-dt * 2.8)); c.x += c.v * dt; const q = c.s0 + c.x, svolta = sstep(...FUGA, q), u = c.u - 60 * svolta * svolta, w = Math.min(1, c.v / 14), F = (c.passo = (c.passo || c.f) + Math.min(c.v, 19) * dt * 0.60 / Math.sqrt(c.k / 2.3)); g.visible = vic(q, 300) && svolta < 0.999; if (!g.visible) continue;
    const p = worldAt(q, u), salto = Math.abs(Math.sin(F)) * 0.42 * w * c.k * 0.5; g.position.set(p.x, heightAt(q, u) - 0.1 + salto, p.z); g.rotation.set(0.075 * w * Math.sin(F * 2), hAt(q) - 1.0 * svolta + (1 - w) * 0.5 * Math.sin(T * 0.5 + c.f), 0.03 * w * Math.sin(F), 'YXZ');
    const z = 0.62 * w; P.gamba_as.rotation.x = z * Math.sin(F); P.gamba_ad.rotation.x = z * Math.sin(F + 2.4); P.gamba_ps.rotation.x = z * Math.sin(F + 3.4); P.gamba_pd.rotation.x = z * Math.sin(F + 5.8); P.coda.rotation.set(0.7 * w + 0.15 * Math.sin(T * 3), 0, 0.3 * Math.sin(T * 5 + c.f)); P.proboscide.rotation.set(lerp(0.12 + 0.2 * Math.sin(T + c.f), -1.15 + 0.35 * Math.sin(F), w), 0.2 * Math.sin(T * 1.3 + c.f), 0); }
  // the people: gs gd bs bd = legs and arms forwards and backwards, zs zd = arms sideways, curva = back, asta = tilt of what is in the hand, su = height
  const n = {}; for (const id in M.specie) n[id] = 0;
  for (const p of M.gente) { let q = p.s, u = p.u, ry, gs = 0, gd = 0, bs = 0.04 * Math.sin(T * 1.7 + p.f), bd = -bs, zs = 0.12, zd = -0.12, curva = 0, su = 0, asta = 0; if (p.modo !== 'corre' && (!vic(q, 230) || corre && q < s - 14)) continue; const d = q - s, a = sstep(125, 78, d), sd = Math.sign(u) || 1, f = p.f, seduto = -(p.gamba - 0.15) * p.k;
    if (p.modo === 'saluta') { const w = T * (4.2 + p.v) + f, x = Math.max(0, Math.sin(w)); su = a * 0.95 * Math.pow(x, 0.8); ry = Math.PI + sd * lerp(0.9, 0.4, a); gs = -0.5 * a * x; gd = 0.35 * a * x; zs = 0.12 + a * (2.72 + 0.36 * Math.sin(T * 9 + f)); if (p.v > 0.3) zd = -0.12 - a * (2.68 + 0.36 * Math.sin(T * 9 + f + 1.5)); asta = 0.12 * a * Math.sin(w); curva = 0.05 * Math.sin(T * 1.6 + f); }
    else if (p.modo === 'guarda' || p.modo === 'scappa') { const v = p.modo === 'scappa' ? sstep(64, 14, d) : 0; ry = Math.atan2(st.u - u, s - q); if (v > 0) { const m = v < 1 ? 1 : 0, F = T * 13 + f; u += sd * 15 * v; ry = m ? sd * 1.75 : ry; gs = 0.9 * m * Math.sin(F); gd = -gs; zs = 0.12 + 2.3 * m; zd = -0.12 - 2.3 * m; su = 0.35 * m * Math.abs(Math.sin(F)); curva = 0.14 * m; } else { bs = -a * (p.v > 0.5 ? 1.05 + 0.16 * Math.sin(T * 5 + f) : 0); zd -= a * (p.v > 0.5 ? 0 : 0.35); curva = 0.10 * a * Math.sin(T * 2.3 + f); } } // points at the kart; or takes to its heels
    else if (p.modo === 'siede' || p.modo === 'scheggia') { ry = Math.atan2(-Math.sin(p.giro), -Math.cos(p.giro)); su = seduto; gs = -1.42; gd = -1.50; const w = Math.max(0, Math.sin(T * (p.modo === 'siede' ? 2.2 : 7) + f)); bs = -0.95; bd = p.modo === 'siede' ? -0.85 - 0.35 * w : -1.35 + 0.65 * w; zs = -0.10; zd = 0.10; curva = 0.12 + 0.05 * Math.sin(T * 1.3 + f); asta = VUOTA; }
    else if (p.modo === 'dipinge') { ry = p.giro + Math.PI; bd = -1.95 + 0.30 * Math.sin(T * 2.6 + f); zd = -0.15 + 0.35 * Math.sin(T * 1.7 + f); bs = -0.3; curva = 0.06 * Math.sin(T * 1.1 + f); gs = -0.12; asta = VUOTA; }
    else if (p.modo === 'gira') { const w = T * 1.5; ry = -Math.PI / 2; bd = -1.30 - 0.32 * Math.sin(w); bs = -0.9 - 0.2 * Math.sin(w); zd = 0.18 * Math.cos(w); curva = 0.10 + 0.06 * Math.sin(w); gs = -0.15; gd = 0.15; asta = VUOTA; }
    else if (p.modo === 'protesta') { const w = T * 6.4, x = Math.abs(Math.sin(w)); ry = Math.PI + 0.35 + 0.35 * Math.sin(T * 0.9); su = 0.55 * x; zd = -2.45 - 0.42 * Math.sin(T * 12); zs = 0.5 + 0.4 * Math.sin(T * 5); bs = -0.8; curva = 0.16 + 0.08 * Math.sin(w); gs = 0.4 * Math.sin(w); gd = -gs; asta = 0.45 * Math.sin(T * 12 + 1); } // shakes his fist at the fire
    else { const c = M.corsa[0], w = Math.min(1, c.v / 8), F = T * 14 + f; q += c.x; const sv = sstep(...FUGA, q); u -= 56 * sv * sv; if (!vic(q, 250) || sv > 0.999) continue; ry = -1.0 * sv; gs = 1.0 * w * Math.sin(F); gd = -gs; bs = -gs * 0.8; zd = -0.12 - 0.35 * w; bd = -2.0 * w + 0.18 * w * Math.sin(F); asta = 1.32 * w; curva = 0.16 * w; su = 0.45 * w * Math.abs(Math.sin(F)); }
    const w = worldAt(q, u), chi = p.chi + (Math.abs(q - s) < VICINO ? '' : Math.abs(q - s) < LONTANO ? '_l' : '_ll'), o = M.specie[chi], j = n[chi]++; Q.setFromAxisAngle(SU, hAt(q) + ry); Mm.compose(va.set(w.x, heightAt(q, u) + su, w.z), Q, vb.set(p.k, p.k, p.k)); o.setMatrixAt(j, Mm); a4(o.geometry.attributes.aG, j, gs, gd, bs, bd); a4(o.geometry.attributes.aB, j, zs, zd, curva, asta); o.instanceColor.array.set([p.c.r, p.c.g, p.c.b], j * 3); }
  for (const id in M.specie) { const o = M.specie[id]; o.count = n[id]; o.visible = n[id] > 0; o.instanceMatrix.needsUpdate = o.instanceColor.needsUpdate = o.geometry.attributes.aG.needsUpdate = o.geometry.attributes.aB.needsUpdate = true; }
}
