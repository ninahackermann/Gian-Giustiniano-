// The Jazz course, around the road that is a piano. On the left the instrument is open and one sees its inside standing along the road, while it works:
// the golden plate, the strings, a felt hammer for each key. The hammer of every pressed key jumps, its strings shake and light up; and now and then,
// on the beat, a shiver of light runs ahead of the kart. On the right, on the pavement, three soloists far from each other, all in time with the music:
// a giant metronome with a cockatiel riding the pendulum, a drummer and a double bass player. From the instruments that we meet some notes come out and
// go dancing up into the sky (note.js). Models: art/blender/orchestra_jazz.py
import * as THREE from 'three';
import { worldAt, pathAt, roadY, clamp, lerp } from './core.js';
import { loadModel, build, cartoon } from './modelli.js';
import { nota } from './note.js';

export const TASTI = [1962, 2119], LT = 5.4, NT = Math.floor((TASTI[1] - TASTI[0]) / LT); // the piano: uphill, so the keys are seen from above
// who stands on the right: from which metre, how big, how much it is turned towards the road
export const PALCHI = [{ id: 'metronomo', s: 1979, k: 2.3, fi: 0.36 }, { id: 'batteria', s: 2020, k: 2.05, fi: 0.46 }, { id: 'bassista', s: 2060, k: 2.15, fi: 0.46 }]; const UP = -18.9;
// the giant instruments along the road: stretch -> which one, side, how big (jazz.js puts them there); the first ones give some notes too, where the sky is still empty
export const GIGANTI = { 2: ['sassofono', 1, 3.4], 5: ['pianoforte', -1, 3.6], 9: ['contrabbasso', 1, 3.6], 14: ['sassofono', -1, 3.6], 16: ['contrabbasso', -1, 3.4], 25: ['pianoforte', -1, 3.8] }; const SUONANO = [2, 5, 9].map(c => [c * 160 + 60, GIGANTI[c][1]]);
const UA = 19, LL = LT * NT, alto = x => 5 + 7.6 * (0.5 + 0.5 * Math.cos(Math.PI * clamp(x / LL, 0, 1) ** 0.85)), INCL = Math.atan((0.95 - 0.36) / 3.2), BPS = 152 / 60; // the same curve and the same slope as in the models
const D = {}, V = THREE.Vector3, tp = {}; let chiesto = null, pronta = false, G = null, X = null, T = 0;
export const orchestraLoad = () => chiesto ||= Promise.all(['arpa', 'martelletto', 'metronomo', 'batteria', 'bassista'].map(id => loadModel('jazz_' + id).then(d => { D[id] = d; }))).then(() => { pronta = true; }).catch(e => { chiesto = null; throw e; });
export function orchestraVia(sc) { if (!G) return; sc.remove(G); G.traverse(o => { if (o.isInstancedMesh) o.dispose(); if (o.userData.mia) o.geometry.dispose(); }); G = X = null; }

// ---------- the inside of the piano ----------
const uT = { value: 0 }; // aP = when it is struck; it can also be a moment that has yet to come
const conT = (m, vert, frag, id) => { const prima = m.onBeforeCompile; m.onBeforeCompile = (sh, r) => { prima?.call(m, sh, r); sh.uniforms.uT = uT; sh.vertexShader = 'attribute float aP; uniform float uT; varying float vL;\n' + vert(sh.vertexShader); sh.fragmentShader = 'varying float vL;\n' + frag(sh.fragmentShader); }; m.customProgramCacheKey = () => id; return m; };
const cordaM = conT(new THREE.MeshStandardMaterial({ roughness: 0.32, metalness: 0.35 }), v => v.replace('#include <begin_vertex>', `#include <begin_vertex>
  float e=uT-aP, on=step(0.,e); vL=on*exp(-e*2.4); transformed.x+=on*.16*exp(-e*3.)*sin(e*57.+aP*9.)*sin(3.14159*position.y)/length(instanceMatrix[0].xyz);`), f => f.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=diffuseColor.rgb*.24+vec3(1.,.78,.38)*vL*1.5;'), 'corda');
const GIRA = 'float e0=uT-aP; vL=e0<0.?0.:exp(-e0*3.); float an=-.52+.57*(e0<0.?smoothstep(-.07,0.,e0):exp(-e0*5.5)*abs(cos(e0*9.))), ca=cos(an), sa=sin(an);'; // from its rest towards the strings, and a couple of rebounds
const martM = conT(cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.7 }), 0.20, 0.45), v => v.replace('#include <beginnormal_vertex>', `#include <beginnormal_vertex>\n ${GIRA} objectNormal=vec3(objectNormal.x,ca*objectNormal.y-sa*objectNormal.z,sa*objectNormal.y+ca*objectNormal.z);`).replace('#include <begin_vertex>', '#include <begin_vertex>\n transformed=vec3(position.x,ca*position.y-sa*position.z,sa*position.y+ca*position.z);'), f => f.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.,.8,.5)*vL*.5;'), 'martelletto');
// the model is 157 m long and straight: here every point of it is laid along the road, with its bends and its slope
function stesa(geo) { const g = new THREE.BufferGeometry(), P = geo.attributes.position, N = geo.attributes.normal, n = P.count, p = new Float32Array(n * 3), q = new Float32Array(n * 3), v = new V(); for (const k in geo.attributes) if (k !== 'position' && k !== 'normal') g.setAttribute(k, geo.attributes[k]); g.setIndex(geo.index);
  for (let i = 0; i < n; i++) { const s = TASTI[0] + P.getX(i), w = worldAt(s, UA - P.getZ(i)); pathAt(s, tp); p.set([w.x, roadY(s) + 0.17 + P.getY(i), w.z], i * 3); const pe = (roadY(s + 3) - roadY(s - 3)) / 6, a = N.getX(i) - N.getY(i) * pe, b = N.getZ(i), sh = Math.sin(tp.h), ch = Math.cos(tp.h); v.set(sh * a - ch * b, N.getY(i), ch * a + sh * b).normalize(); q.set([v.x, v.y, v.z], i * 3); }
  g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.BufferAttribute(q, 3)); g.computeBoundingSphere(); return g; }
function arpa(g) {
  const base = build(D.arpa, { shadow: false }); for (const m of [...base.children]) { m.geometry = stesa(m.geometry); m.userData.mia = 1; g.add(m); }
  const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(0, 0, 0, 'YXZ'), S = new V(), A = n => { const a = new THREE.InstancedBufferAttribute(new Float32Array(n).fill(-99), 1); a.setUsage(THREE.DynamicDrawUsage); return a; };
  const di = []; for (let i = 0; i < NT; i++) for (const q of i < 10 ? [-1.1, 1.1] : [-1.5, 0, 1.5]) di.push([i, LT * (i + 0.5) + q]); // two strings of copper for the low notes, three of steel for the others
  const cg = new THREE.CylinderGeometry(1, 1, 1, 5, 9, true).translate(0, 0.5, 0), ca = A(di.length); cg.setAttribute('aP', ca); const c = new THREE.InstancedMesh(cg, cordaM, di.length), rame = new THREE.Color(0xd08a4a), ferro = new THREE.Color(0xe4e6ec);
  di.forEach(([i, x], j) => { const s = TASTI[0] + x, w = worldAt(s, UA - 0.40), r = i < 10 ? 0.075 - i * 0.002 : 0.045; pathAt(s, tp); c.setMatrixAt(j, M.compose(S.set(w.x, roadY(s) + 1.05, w.z), Q.setFromEuler(E.set(0, tp.h - Math.PI / 2, 0)), new V(r, alto(x) - 1.35, r))); c.setColorAt(j, i < 10 ? rame : ferro); }); c.computeBoundingSphere();
  const mg = new THREE.BufferGeometry(), og = D.martelletto.groups[0].geo, ma = A(NT); for (const k of ['position', 'normal', 'color']) mg.setAttribute(k, og.attributes[k]); mg.setIndex(og.index); mg.setAttribute('aP', ma); const m = new THREE.InstancedMesh(mg, martM, NT);
  for (let i = 0; i < NT; i++) { const s = TASTI[0] + LT * (i + 0.5), w = worldAt(s, UA - 1.62); pathAt(s, tp); m.setMatrixAt(i, M.compose(S.set(w.x, roadY(s) + 0.42, w.z), Q.setFromEuler(E.set(0, tp.h + Math.PI / 2, 0)), new V(1.12, 1.12, 1.12))); } m.computeBoundingSphere(); m.boundingSphere.radius += 3;
  for (const o of [c, m]) { o.userData.keep = true; g.add(o); } return { c, m, ca, ma, di, q: new Float32Array(NT).fill(-99) }; }
// strikes the strings of key i, now or in a moment. Strings that are already about to be struck are left alone
export function corda(i, tra = 0.05) { if (!X || i < 0 || i >= NT || X.a.q[i] > T) return; const a = X.a, t = T + tra; a.q[i] = t; a.ma.setX(i, t); a.di.forEach(([k], j) => { if (k === i) a.ca.setX(j, t); }); a.ma.needsUpdate = a.ca.needsUpdate = true; }

export function orchestraPosa(sc) {
  orchestraVia(sc); if (!pronta) return false; G = new THREE.Group(); X = { prima: 0, k: -1, piatti: -9, dum: -9 }; X.a = arpa(G);
  X.p = PALCHI.map(o => { const g = build(D[o.id], { shadow: false }), p = worldAt(o.s, UP); pathAt(o.s, tp); g.position.set(p.x, roadY(o.s) + 0.17 + (o.id === 'metronomo' ? 0.34 : 0.26), p.z); g.rotation.y = tp.h + Math.PI - o.fi; g.scale.setScalar(o.k); G.add(g); const P = g.userData.parts, y0 = {}; for (const k in P) y0[k] = P[k].position.clone(); return { ...o, g, P, y0, h: g.rotation.y, testa: 0 }; });
  G.visible = false; sc.add(G); return true; }

// how high a stick is, between one blow and the next: colpi = the moments of the blows inside a bar of n beats
const alza = (b, colpi, n) => { const t = ((b % n) + n) % n; let a = colpi[colpi.length - 1] - n, z = colpi[0] + n; for (const c of colpi) { if (c <= t) a = c; else { z = c; break; } } const k = (t - a) / (z - a); return { su: Math.sin(Math.PI * k) * Math.min(1, z - a), da: (t - a) / BPS }; };
// when we go by, a handful of notes runs ahead of us
const sbuffo = (st, o) => { for (let j = 0; j < 3; j++) nota(o.s + 9 + j * 3, UP + 3, 3.5, { v: st.v * (1.15 + 0.12 * j), verso: [-8, 6, -1][j], su: 8 + 2 * (j & 1), k: 1.05, dura: 3 }); };
const RIDE = [0, 1, 1.66], DUE4 = [1], smorza = (e, k, w) => Math.exp(-e * k) * Math.sin(e * w);
// fai: { battito, tic(right or left, how loud), piatti(), dum() }
export function orchestraTick(dt, st, corre, fai) {
  if (!G) return; T += dt; uT.value = T; const s = st.s, b = fai.battito?.() ?? T * BPS, k = Math.floor(b), nuovo = k !== X.k; X.k = k; G.visible = s > TASTI[0] - 420 && s < TASTI[1] + 60;
  if (nuovo && corre) for (const [q, sd] of SUONANO) if (q - s > 10 && q - s < 85) nota(q, sd * 26, 8, { v: st.v * 0.72, verso: sd * [9, 3, 12, -2][k & 3], su: 7 + 2.5 * (k % 3), k: 1.3, dura: 3.4 });
  if (!G.visible) { X.prima = s; return; }
  if (nuovo) { const chi = corre && X.p.find(o => o.id !== 'metronomo' && o.s - s > 6 && o.s - s < 84); if (chi) nota(chi.s, UP + 1.5, 4.2, { v: st.v * 0.80, verso: [-10, 2, -5, 7][k & 3], su: 7.5 + 2.2 * (k % 3), k: 1.1, dura: 3.2 }); const i = Math.floor((s - TASTI[0]) / LT); if (k % 2 === 0 && s > TASTI[0] - 260 && i < NT) for (let a = Math.max(0, i + 3), j = a; j < Math.min(NT, a + 17); j++) corda(j, 0.08 + (j - a) * 0.042); const d = Math.abs(PALCHI[0].s - s); if (corre && d < 75) fai.tic(k & 1, 1 - d / 75); }
  for (const o of X.p) { const P = o.P, d = o.s - s, passa = corre && X.prima < o.s - 4 && s >= o.s - 4 && s - X.prima < 40;
    if (o.testa !== undefined && P.testa) { const e = worldAt(s + 4, st.u || 0), a = Math.atan2(e.x - o.g.position.x, e.z - o.g.position.z) - o.h, q = clamp(Math.atan2(Math.sin(a), Math.cos(a)), -1.15, 1.15); o.testa += ((d > -30 && d < 70 ? q : 0) - o.testa) * (1 - Math.exp(-dt * 7)); P.testa.rotation.set(0.10 * Math.cos(2 * Math.PI * b), o.testa, 0.09 * Math.sin(Math.PI * b)); } // they follow with their eyes who goes by
    if (o.id === 'metronomo') { P.pendolo.rotation.set(-INCL, 0, 0.36 * Math.cos(Math.PI * b)); continue; }
    if (o.id === 'batteria') { if (passa) { X.piatti = T; fai.piatti(); sbuffo(st, o); } const r = alza(b, RIDE, 2), u = alza(b, DUE4, 2), e = T - X.piatti, giu = Math.max(0, 1 - e * 3); P.ala_d.rotation.set(-0.62 * r.su - 0.5 * giu, 0, -0.10 * r.su); P.ala_s.rotation.set(-0.50 * u.su - 0.7 * giu, 0, 0.12 * u.su);
      P.piatto_a.rotation.set(0.07 * smorza(r.da, 4, 24), 0, 0.05 * smorza(r.da, 4, 19)); P.piatto_b.rotation.set(0.30 * smorza(e, 1.6, 15), 0, 0.22 * smorza(e, 1.6, 12)); P.charleston.position.y = o.y0.charleston.y + 0.055 * u.su; o.g.scale.y = o.k * (1 + 0.012 * Math.cos(2 * Math.PI * b)); }
    else { if (passa) { X.dum = T; fai.dum(); sbuffo(st, o); } const e = ((b % 1) + 1) % 1, n = Math.floor(b), pos = i => [0.02, -0.16, -0.08, 0.10, -0.12, 0.05][((i % 6) + 6) % 6], q = clamp(e * 4, 0, 1), salto = Math.max(0, Math.sin(Math.PI * clamp((T - X.dum) / 0.45, 0, 1))); // a note for each beat: the right wing plucks, the left one looks for the next place on the neck
      P.ala_d.rotation.set(0.05 * Math.sin(Math.PI * e), 0.13 * Math.exp(-e * 5) - 0.05, 0); P.ala_s.rotation.x = lerp(pos(n - 1), pos(n), q * q * (3 - 2 * q)); P.corde.position.x = o.y0.corde.x + 0.022 * smorza(e / BPS, 7, 75); o.g.rotation.z = 0.045 * Math.sin(Math.PI * b / 2); o.g.position.y = roadY(o.s) + 0.43 + 0.7 * salto; } }
  X.prima = s; }
