// The island coast in Blender models (blend/script/ambiente.py + isola_gioco.py -> modelli/isola_*.js): palms, trees, bushes,
// daisies, umbrellas, boats, the village, the lighthouse, the ice cream kiosk, the stand, balloons and the great cockatiel.
// Each piece is one merged geometry with vertex colours, drawn with instancing. Until they arrive the old scenery stays.
import * as THREE from 'three';
import { rng, isMobile, pathAt, worldAt, heightAt, roadY, beachW, inTunnel, seaDip, chasmK, chasmChunk } from './core.js';
import { loadModel, cartoon } from './modelli.js';
import { PLANTS } from './alberi.js';
import { vero } from './vero.js';
import { calopsitaNelNido } from './calopsite.js';
import { MOLO, scene, sstep } from './core.js'; import { mantoDi, RWS } from './manto.js'; import { pietraU, pietraLoad } from './roccia.js';
import { colonne, indici, figura } from './batteria_forme.js'; import { testo, anticipa } from './rete.js'; import { allaScheda } from './mattoni.js'; import { segnaposto, semeDi } from './lesto.js';

const IDS = ['palma_0', 'palma_1', 'palma_2', 'albero_a', 'albero_b', 'limone', 'arancio_albero', 'cespuglio_rosa', 'cespuglio_bianco', 'ibisco', 'margherita_bianca', 'margherita_rosa', 'margherita_gialla', 'margherita_blu',
  'ombrellone_0', 'ombrellone_1', 'ombrellone_2', 'ombrellone_3', 'barca_a', 'barca_b', 'barca_c', 'casa_0', 'casa_1', 'casa_2', 'casa_3', 'casa_4', 'faro', 'chiosco_gelati', 'tribuna', 'mongolfiera_a', 'mongolfiera_b', 'mongolfiera_c', 'mongolfiera_d'];
const G = {}; let ready = false, asked = null;
const mat = cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.45 }), 0.13, 0.35); mat.userData.shared = true;
const casaMat = vero(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9 }), 'casa', 1); casaMat.userData.shared = true; const REAL = id => /^(casa|faro|tribuna|chiosco)/.test(id) ? casaMat : mat;
function merge(d) { let n = 0, k = 0; for (const g of d.groups) { n += g.geo.attributes.position.count; k += g.geo.index.count; }
  const P = new Float32Array(n * 3), N = new Float32Array(n * 3), K = new Float32Array(n * 3), I = new Uint16Array(k); let v = 0, i = 0;
  for (const { geo } of d.groups) { P.set(geo.attributes.position.array, v * 3); N.set(geo.attributes.normal.array, v * 3); K.set(geo.attributes.color.array, v * 3); for (const x of geo.index.array) I[i++] = x + v; v += geo.attributes.position.count; }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(N, 3)); g.setAttribute('color', new THREE.BufferAttribute(K, 3)); g.setIndex(new THREE.BufferAttribute(I, 1)); return g; }
export function isolaLoad() { return asked ||= Promise.all(IDS.map(id => loadModel('isola_' + id).then(d => { G[id] = merge(d); }))).then(() => { ready = true; }).catch(e => { asked = null; throw e; }); }
export const isolaReady = () => ready;

// what replaces the old plants (k: size compared with the scale used by the road builder)
const t = (k, ...ids) => ids.map(iso => ({ iso, k }));
export const VERDE = { palm: t(0.8, 'v_palma0', 'v_palma1', 'v_palma2'), tree: t(1.05, 'v_quercia0', 'v_quercia1', 'v_quercia2', 'v_olivo0', 'v_olivo1', 'v_agrume', 'v_pino0', 'v_pino1', 'v_quercia0'), bush: t(0.62, 'v_boug', 'v_cesp', 'v_mirto', 'v_mirto'), flower: t(1, 'v_fiori'), banana: t(0.9, 'v_agave', 'v_mirto'), fern: t(1.2, 'v_felce', 'v_erba'), tuft: t(0.75, 'v_erba', 'v_erba', 'v_secca'), dry: t(0.8, 'v_secca') };

// the finish with the nest stays open: nothing is planted within r metres
let goal = null; export const isolaGoal = (x, z, r) => { goal = [x, z, r]; };

const up = new THREE.Vector3(0, 1, 0), tmp = {};
export class Isola {
  constructor() { this.by = {}; this.keepOut = []; }
  add(id, x, y, z, rot, k) { (this.by[id] ||= []).push(new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromAxisAngle(up, rot), new THREE.Vector3(k, k, k))); }
  free(x, z) { return !(goal && (x - goal[0]) ** 2 + (z - goal[1]) ** 2 < goal[2] ** 2) && !this.keepOut.some(o => (x - o[0]) ** 2 + (z - o[1]) ** 2 < o[2] * o[2]); }
  // buildings and landmarks of one stretch of road, always the same for the same stretch
  places(ci, S0) {
    const r = rng(ci * 977 + 41), rs = (a = 12, b = 148) => S0 + a + r() * (b - a), bw = beachW(S0 + 80);
    const flat = (s, u, w) => { const h = [heightAt(s, u), heightAt(s, u - w), heightAt(s, u + w), heightAt(s - w, u), heightAt(s + w, u)]; return Math.max(...h) - Math.min(...h); };
    const put = (id, s, u, k, w, slope, turn = 0) => { if (chasmChunk(ci) || inTunnel(s, 22) || seaDip(s) || chasmK(s, 30) || heightAt(s, u) < 0.5 || flat(s, u, w) > slope) return false; const p = worldAt(s, u); if (!this.free(p.x, p.z)) return false; pathAt(s, tmp);
      this.add(id, p.x, Math.min(heightAt(s, u), heightAt(s, u + w * 0.6), heightAt(s, u - w * 0.6)) - 0.1, p.z, tmp.h + (u < 0 ? Math.PI / 2 : -Math.PI / 2) + turn, k); this.keepOut.push([p.x, p.z, w + 2.6]); return true; };
    if (ci % 5 === 0) put('tribuna', rs(50, 100), -25.5, 1, 4.5, 3.2);
    if (ci % 7 === 3) put('calopsita_nel_nido', rs(50, 110), -36, 1.25, 5, 5);
    if (ci % 3 !== 2) { const s0 = rs(30, 110); for (let i = 0; i < 4; i++) put('casa_' + ((ci * 2 + i + 50) % 5), s0 + (i - 1.5) * 10.5, -(27 + (i % 2) * 6 + r() * 2), 1.25, 3.4, 3.4, (r() - 0.5) * 0.3); }
    if (ci % 6 === 4) put('faro', rs(), bw - 9, 1.2, 4, 3);
    if (r() < 0.45) put('chiosco_gelati', rs(), bw - 13, 0.85, 2.8, 2);
    for (let i = 0; i < (isMobile ? 3 : 5); i++) put('ombrellone_' + (r() * 4 | 0), rs(2, 158), bw - 3 - r() * 12, 1.1, 1.6, 1.8, r() * 0.7);
    if (r() < 0.5) { const s = rs(), u = (r() < 0.5 ? -1 : 1) * (55 + r() * 60), p = worldAt(s, u); this.add('mongolfiera_' + 'abcd'[r() * 4 | 0], p.x, Math.max(roadY(s), heightAt(s, u)) + 30 + r() * 24, p.z, r() * 6, 1.4 + r() * 0.7); }
  }
  flush(grp) { for (const id in this.by) { const L = this.by[id];
      if (id === 'calopsita_nel_nido') { for (const x of L) { const g = calopsitaNelNido(); g.applyMatrix4(x); grp.add(g); } continue; }
      if (PLANTS[id]) { for (const [g, mt, cast] of PLANTS[id]) { const m = new THREE.InstancedMesh(g, mt, L.length), c = new THREE.Color(); L.forEach((x, i) => { m.setMatrixAt(i, x); const v = 0.82 + ((i * 0.618) % 1) * 0.36; m.setColorAt(i, c.setRGB(v * (0.95 + ((i * 0.37) % 1) * 0.16), v, v * 0.95)); }); m.userData.keep = true; m.castShadow = cast; m.receiveShadow = true; m.computeBoundingSphere(); grp.add(m); } continue; }
      const m = new THREE.InstancedMesh(G[id], REAL(id), L.length); L.forEach((x, i) => m.setMatrixAt(i, x)); m.userData.keep = true; m.castShadow = !id.startsWith('margherita') && !id.startsWith('mongolfiera') && !(isMobile && VERDE.bush.some(b => b.iso === id)); m.receiveShadow = !id.startsWith('mongolfiera'); m.computeBoundingSphere(); grp.add(m); } }
}
export function isolaBoat(r) { const m = new THREE.Mesh(G['barca_' + 'abc'[r() * 3 | 0]], mat); m.scale.setScalar(1.5); m.castShadow = true; m.userData.keep = true; m.userData.ph = r() * 6; return m; }

// ================= course 94: the pier over the lagoon and the stones of the island =================
// The stones are sculpted and painted in Blender (art/blender/scogli.py): one picture with the colour and the shade, one that says which way the stone looks. Near the kart the grain of the real
// rock comes up on them. «Gli Innamorati»: two sea stacks in the shape of a cockatiel, one on each side, that kiss over the road; between them the sky is a heart.
const respiro = () => new Promise(ok => { const c = new MessageChannel(); c.port1.onmessage = () => { c.port1.close(); ok(); }; c.port2.postMessage(0); });
const uSa = { uCo: { value: segnaposto }, uNo: { value: segnaposto }, tRo: pietraU }, SA = {}; let sassiChiesti = null;
export const scogliM = new THREE.MeshStandardMaterial({ roughness: 0.94, metalness: 0 });
scogliM.onBeforeCompile = sh => { Object.assign(sh.uniforms, uSa); sh.vertexShader = 'attribute vec2 aQ; attribute float aS; varying vec2 vQ; varying vec3 vP, vX, vY, vZ;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
 vQ=aQ; vP=position; { mat3 g=mat3(1.);
 #ifdef USE_INSTANCING
  g=mat3(instanceMatrix);
 #endif
  vX=normalMatrix*g[0]*(1.-2.*aS); vY=normalMatrix*g[1]; vZ=normalMatrix*g[2]; }`); // (aS = 1: seen in a mirror)
  sh.fragmentShader = 'uniform sampler2D uCo, uNo, tRo; varying vec2 vQ; varying vec3 vP, vX, vY, vZ; vec3 nS;\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  { diffuseColor.rgb=texture2D(uCo,vQ).rgb; nS=normalize(texture2D(uNo,vQ).rgb*2.-1.); float vic=smoothstep(75.,30.,length(vViewPosition));
    if(vic>0.){ vec3 w=abs(nS); w*=w; w/=w.x+w.y+w.z; vec3 q=vP*.13, a=texture2D(tRo,q.zy).rgb, b=texture2D(tRo,q.xy+.37).rgb, c=texture2D(tRo,q.xz+.71).rgb; float t=a.b*w.x+b.b*w.z+c.b*w.y, er=smoothstep(.01,.07,diffuseColor.g-diffuseColor.r);
      diffuseColor.rgb*=mix(1.,pow(t,1.6)*2.28,vic*(.36-.16*er)); a.xy-=.5; b.xy-=.5; c.xy-=.5; nS+=vic*(1.-.5*er)*.85*(w.x*vec3(0.,a.y,a.x)+w.z*vec3(b.x,b.y,0.)+w.y*vec3(c.x,0.,c.y)); } }`)
   .replace('#include <normal_fragment_maps>', 'normal=normalize(vX*nS.x+vY*nS.y+vZ*nS.z);')
   .replace('#include <aomap_fragment>', `{ vec3 a=reflectedLight.indirectDiffuse/max(diffuseColor.rgb,vec3(.004)); float g=dot(a,vec3(.25,.60,.15)); a=mix(vec3(g),a,.22)*vec3(1.10,1.,.90); reflectedLight.indirectDiffuse=diffuseColor.rgb*a*(1.10+.55*max(normal.z,0.)); reflectedLight.indirectSpecular*=.35; } // the sea makes the shade green: warm stone sends back its own light, and a little comes from whoever looks`); }; scogliM.customProgramCacheKey = () => 'scogli isola';
const sasso = (q, specchio) => { const p = colonne(q.p, q.n, 3, Uint16Array), N = colonne(q.N, q.n, 3, Int8Array), u = colonne(q.u, q.n, 2, Uint16Array), I = indici(q.i, q.t), k = specchio === 2 ? 2 : 1, P = new Float32Array(q.n * 3 * k), M = new Int8Array(q.n * 3 * k), U = new Float32Array(q.n * 2 * k), S = new Float32Array(q.n * k), J = new (q.n * k > 65535 ? Uint32Array : Uint16Array)(q.t * k);
  for (let j = 0; j < k; j++) { const o = j * q.n, e = j ? -1 : 1; for (let i = 0; i < q.n; i++) { for (let c = 0; c < 3; c++) { const s = c ? 1 : e; P[(o + i) * 3 + c] = s * (q.lo[c] + p[i * 3 + c] * q.s); M[(o + i) * 3 + c] = s * N[i * 3 + c]; } U[(o + i) * 2] = u[i * 2] / 32768; U[(o + i) * 2 + 1] = u[i * 2 + 1] / 32768; S[o + i] = j; } for (let i = 0; i < q.t; i += 3) { J[j * q.t + i] = I[i] + o; J[j * q.t + i + 1] = I[i + (j ? 2 : 1)] + o; J[j * q.t + i + 2] = I[i + (j ? 1 : 2)] + o; } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(M, 3, true)); g.setAttribute('aQ', new THREE.BufferAttribute(U, 2)); if (k > 1) g.setAttribute('aS', new THREE.BufferAttribute(S, 1)); g.setIndex(new THREE.BufferAttribute(J, 1)); g.attributes.position.version ||= 1; g.computeBoundingSphere(); return g; };
export const sassiLoad = () => sassiChiesti ||= fetch(new URL('./modelli/scogli.json', import.meta.url)).then(async r => { if (!r.ok) throw new Error('scogli'); const d = JSON.parse(await testo(r, 'modelli/scogli.json')), [a, b] = await Promise.all([figura(d.foto[0], true), figura(d.foto[1])]); uSa.uCo.value = a; uSa.uNo.value = b; allaScheda(a); allaScheda(b); for (const k in d.forme) { SA[k] = sasso(d.forme[k], k === 'amante' ? 2 : 1); await respiro(); } uMo.value = await figura(d.molo.foto, true); allaScheda(uMo.value); for (const k in d.molo.forme) { MO[k] = pezzoMolo(d.molo.forme[k]); await respiro(); } for (const [ci, grp] of inAttesa.splice(0)) if (grp.parent) posaSassi(ci, grp); }).catch(e => { sassiChiesti = null; throw e; });
export const sassiPronti = () => !!SA.testa; const inAttesa = []; // (the stretches that were built before the stones arrived)
anticipa(94, sassiLoad); anticipa(94, pietraLoad);
// ---------- the pier: its edge, the lanterns, the huts, the canoes, the fish that fly over whoever passes (art/blender/molo.py) ----------
// One small sheet of pictures, two surfaces (full, and with holes for the flowers). The pieces near the kart are the full ones, the far ones have a tenth of the triangles.
const MO = {}, uMo = { value: segnaposto }, molM = (buchi => { const m = new THREE.MeshStandardMaterial({ roughness: 0.84, side: buchi ? THREE.DoubleSide : THREE.FrontSide }); m.onBeforeCompile = sh => { sh.uniforms.uMo = uMo; sh.vertexShader = 'attribute vec2 aQ; attribute vec4 aC; varying vec2 vQ; varying vec4 vC;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vQ=aQ; vC=aC;');
  sh.fragmentShader = 'uniform sampler2D uMo; varying vec2 vQ; varying vec4 vC;\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>\n { vec4 q=texture2D(uMo,vQ); ${buchi ? 'if(q.a<.5) discard;' : ''} diffuseColor.rgb=q.rgb*vC.rgb*vC.rgb; }`).replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=diffuseColor.rgb*vC.a*.55;').replace('#include <aomap_fragment>', `{ vec3 a=reflectedLight.indirectDiffuse/max(diffuseColor.rgb,vec3(.004)); float g=dot(a,vec3(.25,.60,.15)); a=mix(vec3(g),a,.22)*vec3(1.10,1.,.90); reflectedLight.indirectDiffuse=diffuseColor.rgb*a*(1.10+.55*max(normal.z,0.)); reflectedLight.indirectSpecular*=.35; } // the sea makes the shade green: warm stone sends back its own light, and a little comes from whoever looks`); }; m.customProgramCacheKey = () => 'molo isola' + (buchi ? 1 : 0); return m; }), legnoM = molM(false), fioriM = molM(true);
const pezzoMolo = q => { const g = new THREE.BufferGeometry(), p = colonne(q.p, q.n, 3, Uint16Array), P = new Float32Array(p.length), u = colonne(q.u, q.n, 2, Uint16Array), U = new Float32Array(u.length), c = colonne(q.c, q.n, 4, Int8Array), C = new Uint8Array(c.length); for (let i = 0; i < p.length; i++) P[i] = q.lo[i % 3] + p[i] * q.s; for (let i = 0; i < u.length; i++) U[i] = u[i] / 32768; for (let i = 0; i < c.length; i++) C[i] = c[i] + 128; g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(colonne(q.N, q.n, 3, Int8Array), 3, true)); g.setAttribute('aQ', new THREE.BufferAttribute(U, 2)); g.setAttribute('aC', new THREE.BufferAttribute(C, 4, true)); g.setIndex(new THREE.BufferAttribute(indici(q.i, q.t), 1)); if (q.g < q.t) { g.addGroup(0, q.g, 0); g.addGroup(q.g, q.t - q.g, 1); } g.attributes.position.version ||= 1; g.computeBoundingSphere(); return g; };
// many of a kind: near ones and far ones in two drawings; the shade only from the near ones
class Schiera { constructor(nome, L, vede, dove) { this.L = L; this.vede = vede; this.chi = ''; const fa = (g, om) => { const m = new THREE.InstancedMesh(g, g.groups.length ? [legnoM, fioriM] : legnoM, L.length); m.count = 0; m.frustumCulled = false; m.castShadow = om; m.receiveShadow = true; m.userData.keep = true; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); dove.add(m); return m; }; this.V = fa(MO[nome], true); this.F = fa(MO[nome + '_l'], false); }
  tick(s, sempre) { const v = [], f = []; let k = ''; for (const o of this.L) { const d = o.s - s; if (d < -26 || d > 430) continue; const qui = d < this.vede; (qui ? v : f).push(o); k += (qui ? 'v' : 'f') + o.i; } if (!sempre && k === this.chi) return; this.chi = k; for (const [m, l] of [[this.V, v], [this.F, f]]) { l.forEach((o, i) => m.setMatrixAt(i, o.m)); m.count = l.length; m.visible = l.length > 0; if (l.length) { m.instanceMatrix.clearUpdateRanges(); m.instanceMatrix.addUpdateRange(0, l.length * 16); m.instanceMatrix.needsUpdate = true; } } } }
// where they stand: [shape, metre, sideways, turned by, size]
export const BACIO = 215; const LAGUNA = [['scoglio_c', 102, 27, 0.6, 1], ['scoglio_b', 150, -47, 2.1, 1.1], ['scoglio_a', 172, 74, 0.4, 1.1], ['scoglio_c', 182, -25, 3.6, 1.15], ['scoglio_c', 246, 25.5, 1.9, 0.9], ['scoglio_b', 262, 46, 4.0, 1], ['scoglio_a', 288, -58, 2.6, 1.05], ['scoglio_c', 318, -33, 5.1, 1], ['scoglio_b', 352, -64, 1.2, 1.2], ['scoglio_a', 384, 70, 5.0, 1.2], ['scoglio_b', 440, 58, 0.3, 1]];
const assiM = mantoDi('pontile'); semeDi(94, () => [assiM, scogliM, legnoM, fioriM]);
const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _p = new THREE.Vector3(), _k = new THREE.Vector3(), _t = {};
export function* moloChunk(ci, grp) { const S0 = ci * 160, S1 = S0 + 160, a = Math.max(S0, MOLO.a), b = Math.min(S1, MOLO.b);
  if (a < b) { const P = [], U = [], K = [], I = [], n = Math.round((b - a) / 4); for (let i = 0; i <= n; i++) { const s = a + (b - a) * i / n, h = pathAt(s, _t).h, x = _t.x, z = _t.z, y = roadY(s) + 0.02, k = Math.max(sstep(MOLO.a + 9, MOLO.a, s), sstep(MOLO.b - 9, MOLO.b, s)); for (const u of [RWS, 0, -RWS]) { P.push(x + Math.cos(h) * u, y, z - Math.sin(h) * u); U.push(0.5 - u / (2 * RWS), s / 16); K.push(k); } if (i < n) for (const j of [0, 1]) { const q = i * 3 + j; I.push(q, q + 1, q + 3, q + 1, q + 4, q + 3); } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setAttribute('sandK', new THREE.Float32BufferAttribute(K, 1)); g.setIndex(I); g.computeVertexNormals(); if (g.attributes.normal.getY(0) < 0) { const x = g.index.array; for (let i = 0; i < x.length; i += 3) { const t = x[i + 1]; x[i + 1] = x[i + 2]; x[i + 2] = t; } g.computeVertexNormals(); } const o = new THREE.Mesh(g, assiM); o.receiveShadow = true; o.userData.keep = true; grp.add(o); }
  yield; if (sassiPronti()) posaSassi(ci, grp); else { inAttesa.push([ci, grp]); if (inAttesa.length > 12) inAttesa.shift(); } }
function posaSassi(ci, grp) { const S0 = ci * 160, S1 = S0 + 160, metti = (L, geo) => { const o = new THREE.InstancedMesh(geo, scogliM, L.length); L.forEach((m, i) => o.setMatrixAt(i, m)); o.castShadow = o.receiveShadow = true; o.userData.keep = true; o.computeBoundingSphere(); grp.add(o); };
  if (BACIO >= S0 && BACIO < S1) { const h = pathAt(BACIO, _t).h, o = new THREE.Mesh(SA.amante, scogliM); o.position.set(_t.x, 0, _t.z); o.rotation.y = h; o.castShadow = o.receiveShadow = true; o.userData.keep = true; grp.add(o); }
  const C = {}; for (const [n, s, u, r, k] of LAGUNA) if (s >= S0 && s < S1) { const p = worldAt(s, u); (C[n] ||= []).push(new THREE.Matrix4().compose(_p.set(p.x, 0, p.z), _q.setFromAxisAngle(up, r), _k.setScalar(k))); } for (const n in C) metti(C[n], SA[n]); }
const verso = (s, u, su, gira = 0, k = 1) => { const p = worldAt(s, u), h = pathAt(s, _t).h; return new THREE.Matrix4().compose(_p.set(p.x, su, p.z), _q.setFromAxisAngle(up, h - Math.sign(u) * Math.PI / 2 + gira), _k.setScalar(k)); };
const CAPANNE = [[130, 23.8, 0, 1], [119, -23.8, 0, 1], [276, 23.8, 0, 1], [297, -23.8, 0, 1], [176, 76, 0.5, 1.1], [190, 92, -0.3, 1], [166, -78, -0.4, 1.1], [236, 70, 0.3, 1], [254, -72, -0.2, 1.1]], CANOE = [[112, 40, 0.9], [176, 47, 2.4], [188, -54, -2.2], [244, -36, -0.7], [262, 44, 1.2], [352, 52, 2.9], [372, -46, 0.4]], PESCI = [{ s: 152, v: 1 }, { s: 262, v: -1 }];
let M0 = null; const _e = new THREE.Euler(), _v = new THREE.Vector3(), N_P = 6, VOLO_P = 1.75;
function moloPosa() { const g = new THREE.Group(), y = roadY(200) + 0.02, S = [], L = [], ci = i => 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'[i % 62]; g.name = 'molo'; M0 = { g, fila: [], canoe: null, pesci: null };
  const n = Math.round((MOLO.b - MOLO.a + 2) / 8), l = (MOLO.b - MOLO.a + 2) / n; for (const d of [1, -1]) for (let k = 0; k < n; k++) { const s = MOLO.a - 1 + k * l, a = worldAt(s, d * 15.1).clone(), b = worldAt(s + l, d * 15.1).clone(), h = pathAt(s + 4, _t).h; a.y = roadY(s) + 0.02; b.y = roadY(s + l) + 0.02; const X = b.clone().sub(a).multiplyScalar(d / 8), Z = new THREE.Vector3(-d * Math.cos(h), 0, d * Math.sin(h)), Y = new THREE.Vector3().crossVectors(Z, X).normalize(); S.push({ s: s + 4, m: new THREE.Matrix4().makeBasis(X, Y, Z).setPosition(a.add(b).multiplyScalar(0.5)) }); }
  for (let s = MOLO.a + 22, k = 0; s < MOLO.b - 6; s += 18, k++) if (Math.abs(s - BACIO) > 12) { const u = (k % 2 ? -1 : 1) * 15.5; L.push({ s, m: verso(s, u, roadY(s) + 0.02) }); }
  const C = CAPANNE.map(([s, u, r, k]) => ({ s, m: verso(s, u, y, r, k) })), N = CANOE.map(([s, u, r], i) => ({ s, m: new THREE.Matrix4(), p: worldAt(s, u).clone(), r: pathAt(s, _t).h + r, f: i * 1.7 })); for (const l of [S, L, C, N]) l.forEach((o, i) => { o.i = ci(i); });
  M0.fila.push(new Schiera('sponda', S, 92, g), new Schiera('lume', L, 120, g), new Schiera('capanna', C, 150, g)); M0.canoe = new Schiera('canoa', N, 130, g);
  const m = M0.pesci = new THREE.InstancedMesh(MO.pesce, legnoM, N_P); m.count = 0; m.visible = false; m.frustumCulled = false; m.castShadow = true; m.userData.keep = true; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); g.add(m); for (const q of PESCI) { q.t = -1; q.fatto = false; } scene.add(g); }
export function moloTick(dt, T, st, on, suoni) { if (!on || !MO.pesce_l) { if (M0) { scene.remove(M0.g); for (const q of [...M0.fila, M0.canoe]) { q.V.dispose(); q.F.dispose(); } M0.pesci.dispose(); M0 = null; } return; } if (!M0) moloPosa(); const vicino = st.s < 460; M0.g.visible = vicino; if (!vicino) return; for (const q of M0.fila) q.tick(st.s);
  for (const o of M0.canoe.L) o.m.compose(_p.set(o.p.x, 0.05 + 0.10 * Math.sin(T * 1.1 + o.f), o.p.z), _q.setFromEuler(_e.set(0.045 * Math.sin(T * 0.9 + o.f * 2), o.r + 0.05 * Math.sin(T * 0.3 + o.f), 0.05 * Math.sin(T * 1.3 + o.f), 'YXZ')), _k.setScalar(1.35)); M0.canoe.tick(st.s, true);
  // the flying fish: out of the water on one side, high over the planks, into the water on the other
  let m = M0.pesci, viva = false; for (const q of PESCI) { const d = q.s - st.s; if (d > 120 || d < -90) { q.fatto = false; q.t = -1; continue; } if (!q.fatto && d < 14 + Math.max(18, st.v || 0) * 0.95 && d > 0) { q.fatto = true; q.t = 0; suoni?.tuffo?.(0); } if (q.t < 0) continue; const prima = q.t; q.t += dt; if (q.t > VOLO_P + 1.1) { q.t = -1; continue; } viva = true; const h = pathAt(q.s, _t).h; m.count = N_P;
    for (let i = 0; i < N_P; i++) { const t0 = i * 0.15, x = (q.t - t0) / VOLO_P, da = x0 => (prima - t0) / VOLO_P < x0 && x >= x0, k = Math.min(1, Math.max(0, x)), u = q.v * (21 - 42 * k), s = q.s + (i % 3 - 1) * 3.4 + 2.5 * k, y = -0.7 + 7.6 * 4 * k * (1 - k) * (0.88 + 0.06 * (i % 3)), p = worldAt(s, u, _v); if (da(0) || da(1)) { suoni?.sbuffo?.(p.x, 0.1, p.z, 2.3, 0.7, 1.5); if (x >= 1) suoni?.tuffo?.(1); }
      const vy = 7.6 * 4 * (1 - 2 * k) / VOLO_P, vu = 42 / VOLO_P; m.setMatrixAt(i, _m.compose(_p.set(p.x, y, p.z), _q.setFromEuler(_e.set(-Math.atan2(vy, vu) * 0.8, h - q.v * Math.PI / 2, 0.20 * Math.sin(T * 9 + i * 2), 'YXZ')), _k.setScalar(x > 0 && x < 1 ? 1.15 : 0.0001))); } m.instanceMatrix.needsUpdate = true; } m.visible = viva; }
