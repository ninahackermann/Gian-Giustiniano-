// The history of jazz, in one race from the golden afternoon to the neon night: the old town by the river, the ballrooms uptown, the
// street of the cellar clubs, the bridge where the parade is stuck, the hills of the west with the giant billboards.
// Houses, signs and billboards are photographs of Blender models (art/blender/facciate_jazz.py, locandine_jazz.py); the instruments
// and the Calopsax club are models (scena_jazz.py). Every name, poster and club is made up for this game.
import * as THREE from 'three';
import { rng, worldAt, pathAt, roadY, heightAt, padK, forma, ensure, BALLO, CHITARRA, suChitarra } from './core.js';
import { loadModel, build } from './modelli.js';
import { V3, C, nightU, timeU, haloMat, points, inst, merge, M4, plainMat, sweep, altrove } from './strade.js';

import { TERRAZZA } from './sogno.js'; import { TROMBE } from './banda.js'; import { TASTI, GIGANTI } from './orchestra.js';
const corde = (s, m) => s > TASTI[0] - m && s < TASTI[1] + m; // here the left side belongs to the open piano, on the whole stretch: no lamps, no houses in the first row
const STR = ['contrabbasso', 'sassofono', 'pianoforte', 'calopsax'], MOD = {}; let chiesto = null, pronto = false;
const U = { g: { value: null }, n: { value: null } }, vuota = new THREE.DataTexture(new Uint8Array([120, 90, 70, 255]), 1, 1); vuota.needsUpdate = true; U.g.value = U.n.value = vuota;
const insM = new THREE.MeshBasicMaterial({ toneMapped: false, side: THREE.DoubleSide }), locM = new THREE.MeshStandardMaterial({ roughness: 0.6, emissive: 0xffffff, emissiveIntensity: 0.5 });
async function foto(src) { const im = new Image(); im.src = src; await im.decode(); const t = new THREE.Texture(im); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.needsUpdate = true; return t; }
export const jazzLoad = () => chiesto ||= Promise.all([import('./modelli/facciate_jazz.js').then(async m => { const d = m.default; [U.g.value, U.n.value, insM.map, locM.map] = await Promise.all([d.giorno, d.notte, d.insegne, d.locandine].map(foto)); locM.emissiveMap = locM.map; insM.needsUpdate = locM.needsUpdate = true; }),
  ...STR.map(id => loadModel('jazz_' + id).then(d => { MOD[id] = d; }))]).then(() => { pronto = true; }).catch(e => { chiesto = null; throw e; });
export const jazzPronto = () => pronto;

// ---------- houses: one box each, its front turned to the road shows one of the twelve photographs; at night the lit windows come on ----------
const CASA = new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, 0), casaM = new THREE.MeshStandardMaterial({ roughness: 0.85 });
casaM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uG: U.g, uNt: U.n, uN: nightU });
  sh.vertexShader = 'varying vec3 vB, vBn, vId;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vB=position; vBn=normal; vId=instanceColor;');
  sh.fragmentShader = 'uniform sampler2D uG,uNt; uniform float uN; varying vec3 vB,vBn,vId; vec3 lucC;\n' + sh.fragmentShader.replace('#include <color_fragment>', `
    float id=floor(vId.x*12.+.5), co=mod(id,4.), ri=floor(id/4.); vec2 f=clamp(vec2(.5-vB.z,vB.y),.006,.994), t=vec2((co+f.x)/4.,(2.-ri+f.y)/3.); lucC=vec3(0.);
    if(vBn.x>.5){ diffuseColor.rgb=texture2D(uG,t).rgb*(.88+.24*vId.y); lucC=texture2D(uNt,t).rgb; }
    else { vec3 m=texture2D(uG,vec2((co+.985)/4.,(2.-ri+.52)/3.)).rgb; diffuseColor.rgb=vBn.y>.5?vec3(.10,.10,.115):m*(.55+.12*step(.5,fract(vB.y*18.))); }`)
    .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance += lucC*(.10+1.5*uN)+diffuseColor.rgb*vec3(1.,.62,.38)*uN*.22*exp(-vB.y*3.);'); };
const EPOCA = s => s < 1080 ? 0 : s < 2080 ? 1 : s < 3120 ? 2 : 3, CELLE = [[0, 1, 2, 1, 0, 2, 3], [4, 5, 6, 4, 5, 6, 3], [7, 8, 9, 7, 8, 5], [10, 10, 11, 9, 10]], VERT = [[0, 3, 5], [0, 1, 7], [2, 4, 0, 1], [5, 6, 7]];

// ---------- street furniture ----------
const ferro = 0x1d2624, lampione = merge([[new THREE.CylinderGeometry(0.24, 0.32, 0.9, 8), M4(0, 0.45, 0), ferro], [new THREE.CylinderGeometry(0.085, 0.13, 8.7, 8), M4(0, 5.0, 0), ferro], [new THREE.TorusGeometry(1.15, 0.06, 6, 14, Math.PI), M4(1.15, 9.2, 0), ferro], [new THREE.SphereGeometry(0.17, 8, 6), M4(0, 9.45, 0), ferro], [new THREE.CylinderGeometry(0.10, 0.34, 0.3, 10), M4(2.3, 9.12, 0), ferro]]);
const palla = new THREE.SphereGeometry(0.27, 12, 9).translate(2.3, 8.82, 0), luceM = new THREE.MeshBasicMaterial({ color: new THREE.Color(2.6, 1.9, 1.15), toneMapped: false });
const marcM = new THREE.MeshStandardMaterial({ color: 0x9a9084, roughness: 0.88 }), tastoG = new THREE.BoxGeometry(0.5, 1.15, 0.94).translate(0, 0.57, 0), neroG = new THREE.BoxGeometry(0.42, 0.72, 0.5).translate(0, 0.79, 0);
const avorio = new THREE.MeshPhysicalMaterial({ color: 0xf4eedd, roughness: 0.28, clearcoat: 0.6 }), ebano = new THREE.MeshPhysicalMaterial({ color: 0x121216, roughness: 0.22, clearcoat: 0.8 });
const palma = (() => { const L = [[new THREE.CylinderGeometry(0.16, 0.28, 11, 7), M4(0, 5.5, 0), 0x7a6048]]; for (let i = 0; i < 11; i++) { const a = i / 11 * 6.283, g = new THREE.PlaneGeometry(0.8, 3.6, 2, 5).translate(0, 1.8, 0), p = g.attributes.position; for (let k = 0; k < p.count; k++) { const y = p.getY(k), t = y / 3.6; p.setX(k, p.getX(k) * (1 - 0.75 * t)); p.setZ(k, 0.5 * y - 0.42 * y * y * 0.9 / 1.6 - Math.abs(p.getX(k)) * 0.5); } g.rotateX(Math.PI / 2); g.computeVertexNormals(); L.push([g, M4(0, 11, 0, 0, a, 0), i & 1 ? 0x3f7a3c : 0x54904a]); } return merge(L); })();
const fogliaM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.75, side: THREE.DoubleSide }), tp = {};
// flat pictures (neon signs, billboards) gathered in one mesh: a rectangle of the sheet on a rectangle in the world
class Quadri { constructor() { this.p = []; this.uv = []; this.ix = []; }
  add(c, rx, w, h, [u0, v0, u1, v1]) { const o = this.p.length / 3; for (const [i, j] of [[-1, 0], [1, 0], [1, 1], [-1, 1]]) { this.p.push(c.x + rx.x * w / 2 * i, c.y + h * j, c.z + rx.z * w / 2 * i); this.uv.push(i < 0 ? u0 : u1, j ? v1 : v0); } this.ix.push(o, o + 1, o + 2, o, o + 2, o + 3); }
  mesh(m) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(this.uv, 2)); g.setIndex(this.ix); g.computeVertexNormals(); return new THREE.Mesh(g, m); } }
const CART = { 3: [1, 2], 9: [-1, 0], 19: [-1, 1], 20: [1, 0], 21: [-1, 2], 22: [1, 3], 24: [-1, 0], 26: [1, 1] }; // billboards: stretch -> side of the road, which poster
const CLUB = 23, tratti = (a, b) => { const g0 = Math.ceil(CHITARRA.s / 4), g1 = Math.floor((CHITARRA.s + CHITARRA.l) / 4); return b <= g0 || a >= g1 ? [[a, b]] : [[a, g0], [g1, b]].filter(([x, y]) => y > x); }; // where the guitar is there are no pavements

export function* jazzChunk(ci, grp, schiuma, albero) {
  const r = rng(ci * 6311 + 57), i0 = ci * 40, i1 = i0 + 40, S0 = ci * 160, F = forma(), P = F && F.parata, sulPonte = s => P && s > P[0] - 55 && s < P[1] + 45, mio = (s, u, m) => altrove(worldAt(s, u), s).d > Math.abs(u) + m; ensure(i1 + 1);
  const gira = s => { pathAt(s, tp); return tp.h; }, Mt = (s, u, y, ry, sx, sy, sz) => { const p = worldAt(s, u); return new THREE.Matrix4().compose(V3(p.x, y, p.z), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, gira(s) + ry, 0)), V3(sx, sy, sz)); };
  for (const sd of [1, -1]) for (const [ia, ib] of tratti(i0, i1)) { const m = sweep([[14.95, -0.1], [15.02, 0.15], [15.12, 0.17], ...(sd > 0 && ci === Math.floor(BALLO.s / 160) ? [[17.3, 0.17], [17.4, -4]] : [[22.4, 0.17], [22.5, -1.2]])], ia, ib, sd, marcM); m.receiveShadow = true; if (!sulPonte(S0 + 80)) grp.add(m); }
  yield;
  // lamps, where the wet road expects their reflection: one every 40 m on both sides
  const L = [], H = []; for (let s = S0; s < S0 + 160; s += 40) for (const sd of [1, -1]) { if (suChitarra(s, 3) || sd > 0 && (Math.abs(s - BALLO.s) < 20 || corde(s, 4))) { H.push([V3(0, -99, 0), [0, 0, 0]]); continue; } L.push(Mt(s, sd * 15.7, roadY(s) + 0.05, sd > 0 ? Math.PI : 0, 1, 1, 1)); const q = worldAt(s, sd * 13.4); H.push([V3(q.x, roadY(s) + 8.9, q.z), [1, 0.74, 0.46]]); }
  const lm = inst(lampione, plainMat, L); lm.castShadow = true; grp.add(lm, inst(palla, luceM, L), points(H, haloMat));
  // the bridge of the parade: its walls are a keyboard
  if (P) { const W = [], N = []; let k = Math.ceil(S0 / 1); for (let s = Math.ceil(S0); s < S0 + 160; s += 1, k++) { if (!sulPonte(s)) continue; for (const sd of [1, -1]) { W.push(Mt(s, sd * 15.25, roadY(s) - 0.05, 0, 1, 1, 1)); if (![2, 6].includes(k % 7)) N.push(Mt(s + 0.5, sd * 15.25, roadY(s + 0.5) + 0.04, 0, 1.3, 1, 1)); } }
    if (W.length) { const a = inst(tastoG, avorio, W), b = inst(neroG, ebano, N); a.castShadow = a.receiveShadow = true; grp.add(a, b); for (const sd of [1, -1]) grp.add(sweep([[15.6, 0.1], [15.7, -1.6], [11, -2.6], [0, -2.8]], i0, i1, sd, marcM)); } }
  yield;
  const case_ = [], col = [], neon = new Quadri(), cart = new Quadri(), telai = [], occupato = [], libero = (s, sd, m) => !occupato.some(o => o[1] === sd && Math.abs(o[0] - s) < o[2] + m), solido = (s, u, w, h, d) => (grp.userData.blocks ||= []).push({ s0: s - d / 2, s1: s + d / 2, u0: Math.abs(u) - w / 2, sd: Math.sign(u), top: h });
  const gigante = (id, s, u, k, y, ry) => { const g = build(MOD[id]), p = worldAt(s, u); g.position.set(p.x, y, p.z); g.rotation.y = gira(s) + ry; g.scale.setScalar(k); grp.add(g); };
  for (const s of TROMBE) if (ci === Math.floor(s / 160)) occupato.push([s, 1, 4], [s, -1, 4]); // the trumpets of banda.js
  if (ci === Math.floor(TERRAZZA.s / 160)) occupato.push([TERRAZZA.s, Math.sign(TERRAZZA.u), 17]);
  if (pronto) {
    // giant billboards, a little turned towards who is coming; floodlit posters of musicals that exist only here
    if (CART[ci]) { const [sd, n] = CART[ci], s = S0 + 96, u = sd * 33, y = roadY(s) + (sulPonte(s) ? 4 : 7.5), p = worldAt(s, u), a = gira(s) + Math.PI - sd * 0.42, rx = V3(Math.cos(a), 0, -Math.sin(a)), nx = V3(Math.sin(a), 0, Math.cos(a)); occupato.push([s, sd, 15]);
      cart.add(V3(p.x + nx.x * 0.3, y, p.z + nx.z * 0.3), rx, 27, 13.5, [(n % 2) / 2 + 0.002, n < 2 ? 0.502 : 0.002, (n % 2) / 2 + 0.498, n < 2 ? 0.998 : 0.498]);
      const base = heightAt(s, u) - 1, q = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, a, 0)); for (const e of [-9, 0, 9]) telai.push(new THREE.Matrix4().compose(V3(p.x + rx.x * e - nx.x * 0.4, base, p.z + rx.z * e - nx.z * 0.4), q, V3(0.6, y + 13 - base, 0.6))); telai.push(new THREE.Matrix4().compose(V3(p.x - nx.x * 0.1, y - 0.5, p.z - nx.z * 0.1), q, V3(28, 14.5, 0.5)));
      for (let i = 0; i < 15; i++) { const e = -13 + i * 26 / 14; for (const dy of [-0.2, 13.7]) H.push([V3(p.x + rx.x * e + nx.x * 0.6, y + dy, p.z + rx.z * e + nx.z * 0.6), [0.34, 0.25, 0.13]]); } }
    if (GIGANTI[ci]) { const [id, sd, k] = GIGANTI[ci], s = S0 + 60; if (mio(s, sd * 31, -4)) { occupato.push([s, sd, 11]); gigante(id, s, sd * 31, k, heightAt(s, sd * 31) + 0.1, Math.PI + (id === 'pianoforte' ? -sd * 0.9 : -sd * 0.35)); } }
    if (ci === CLUB) { const s = S0 + 60, u = -25.5; occupato.push([s, -1, 13]); gigante('calopsax', s, u, 2.1, heightAt(s, u) + 0.9, Math.PI / 2 - 0.22); H.push([V3(worldAt(s, -21).x, roadY(s) + 3, worldAt(s, -21).z), [1.6, 0.85, 0.35]]); }
  }
  yield;
  // two rows of houses on each side; the hills of the west leave more room to the palms
  for (const sd of [1, -1]) for (const [u0, k, dietro] of [[22.6, 1.5, 0], [41, 2.3, 1]]) { const w = 8 * k + 0.25; for (let s = S0 + w / 2 + r() * 2; s < S0 + 160 - w / 2 + 1; s += w) { const e = EPOCA(s), u = sd * (u0 + 5.5); if (suChitarra(s, 9) || sd > 0 && (s > BALLO.s - 125 && s < BALLO.s + 78 || !dietro && corde(s, 9))) continue; if (sulPonte(s) || padK(s, 12) && sd > 0 || !mio(s, u, 9) || !dietro && !libero(s, sd, w / 2) || r() < (e === 3 ? 0.42 : dietro ? 0.2 : 0.05)) { if (e === 3 && !sulPonte(s) && !dietro && !(padK(s, 12) && sd > 0) && libero(s, sd, 3)) for (const d of [-3, 3]) telai.palme = [...(telai.palme || []), Mt(s + d, sd * (19 + r() * 6), heightAt(s + d, sd * 20) - 0.1, r() * 6, 1, 0.8 + r() * 0.5, 1)]; continue; }
      const id = CELLE[e][r() * CELLE[e].length | 0], y = Math.min(heightAt(s - w / 2, u), heightAt(s + w / 2, u)) - 0.6, h = 10 * k + 0.6; case_.push(Mt(s, u, y, sd > 0 ? Math.PI : 0, 11, h, w - 0.25)); col.push([id / 12, r()]); if (!dietro) solido(s, u, 11, y + h, w);
      if (pronto && !dietro && r() < 0.5) { const q = VERT[e][r() * VERT[e].length | 0], a = gira(s) + Math.PI, p = worldAt(s - w / 2 + 0.6, sd * (u0 - 1.35)); neon.add(V3(p.x, y + 6.2, p.z), V3(Math.cos(a), 0, -Math.sin(a)), 2, 8, [q / 8, 1 / 3, (q + 1) / 8, 1]); H.push([V3(p.x, y + 10, p.z), [0.30, 0.16, 0.20]]); }
      else if (pronto && !dietro && r() < 0.35) { const q = r() * 4 | 0, a = gira(s) + Math.PI, p = worldAt(s + w / 2 - 0.6, sd * (u0 - 1.7)); neon.add(V3(p.x, y + 5.4, p.z), V3(Math.cos(a), 0, -Math.sin(a)), 3, 3, [q / 4, 0, (q + 1) / 4, 1 / 3]); } } yield; }
  if (suChitarra(S0 + 80, 80) && albero) for (const sd of [1, -1]) for (let s = S0 + 8; s < S0 + 160; s += 17) { if (!suChitarra(s, -14)) continue; const u = sd * (54 + r() * 34); if (mio(s, u, 6)) albero(s + r() * 9, u, 0.9 + r() * 0.5); } // a few trees in the little valley of the guitar
  if (case_.length) { const m = new THREE.InstancedMesh(CASA, casaM, case_.length), c = new THREE.Color(); case_.forEach((x, i) => { m.setMatrixAt(i, x); m.setColorAt(i, c.setRGB(col[i][0], col[i][1], 0, THREE.LinearSRGBColorSpace)); }); m.castShadow = m.receiveShadow = true; m.userData.keep = true; m.computeBoundingSphere(); grp.add(m); }
  if (telai.length) grp.add(inst(CASA, plainFerro, telai)); if (telai.palme) { const m = inst(palma, fogliaM, telai.palme); m.castShadow = true; grp.add(m); }
  if (neon.p.length) grp.add(neon.mesh(insM)); if (cart.p.length) grp.add(cart.mesh(locM)); if (H.length > 8) grp.add(points(H.slice(8), haloMat));
}
const plainFerro = new THREE.MeshStandardMaterial({ color: 0x23282c, roughness: 0.55, metalness: 0.5 });
