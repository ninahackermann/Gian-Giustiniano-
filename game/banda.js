// The Jazz course, things to play with: one winged club sign that swoops over the player at the start and flies away; two pairs of giant trumpets above
// the road, which blow golden hoops along the way ahead: whoever drives through them earns millet; and a stretch of road that is a piano, whose keys
// sink, light up and sound under the wheels (the rivals' too), with its inside and its soloists at the sides (orchestra.js).
// Models: art/blender/ballo_jazz.py (sign, trumpet), insegne_volanti.py (the face of the sign), orchestra_jazz.py (hoop)
import * as THREE from 'three';
import { worldAt, pathAt, roadY, heightAt, isMobile, lerp, clamp } from './core.js';
import { loadModel, build, cartoon } from './modelli.js';
import { TASTI, LT, NT, corda, orchestraLoad, orchestraPosa, orchestraVia, orchestraTick } from './orchestra.js';
import { noteLoad, notePosa, noteVia, noteTick } from './note.js';
import { chitarraLoad, chitarraPosa, chitarraVia, chitarraTick } from './chitarra.js';
import { gradino } from './strumenti.js';

const VOLO = [84, 4]; // the only sign that flies: from which metre, which face of the sheet
const ARRIVA = 0.75, RESTA = 1.25, PARTE = 2.6; // seconds: it swoops in, stays just long enough to be read, and flies far away
export const TROMBE = [1790, 4066]; const V = THREE.Vector3, morbido = x => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); };
const Eu = new THREE.Euler(0, 0, 0, 'YXZ'), Qa = new THREE.Quaternion(), Ma = new THREE.Matrix4(), va = new V(), vb = new V(), nulla = new THREE.Matrix4().makeScale(0, 0, 0), D = {}; let chiesto = null, pronta = false, G = null, X = null, T = 0, foglio = null;
export const bandaLoad = () => chiesto ||= Promise.all([...['insegna', 'tromba', 'cerchio'].map(id => loadModel('jazz_' + id).then(d => { D[id] = d; })), orchestraLoad(), noteLoad(), chitarraLoad(), import('./modelli/jazz_insegne_volanti.js').then(async m => { const im = new Image(); im.src = m.default; await im.decode(); foglio = new THREE.Texture(im); foglio.colorSpace = THREE.SRGBColorSpace; foglio.anisotropy = 8; foglio.needsUpdate = true; })]).then(() => { pronta = true; }).catch(e => { chiesto = null; throw e; });
export const bandaPronta = () => pronta;
export function bandaVia(sc) { if (!G) return; orchestraVia(sc); noteVia(sc); chitarraVia(sc); sc.remove(G); G.traverse(o => { if (o.isInstancedMesh) o.dispose(); }); G = X = null; }

// ---------- the keys ----------
const uT = { value: 0 }; // aP = when it was pressed, which colour, where across: the light is born under the wheels and runs along the key
const tastoM = (c, r, id) => { const m = new THREE.MeshPhysicalMaterial({ color: c, roughness: r, clearcoat: isMobile ? 0 : 0.7, clearcoatRoughness: 0.15 }); m.onBeforeCompile = sh => { sh.uniforms.uT = uT; sh.vertexShader = 'attribute vec3 aP; uniform float uT; varying float vL; varying float vH; varying vec2 vQ;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n float e=uT-aP.x; vL=e<0.||aP.x<0.?0.:exp(-e*1.8); vH=aP.y; vQ=vec2(position.x-aP.z,1.7+max(e,0.)*7.); transformed.y-=.055*(e<0.||aP.x<0.?0.:exp(-e*5.));');
    sh.fragmentShader = 'varying float vL; varying float vH; varying vec2 vQ;\n' + sh.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n float q=fract(vH)*4.; vec3 cl=q<1.?vec3(1.,.66,.18):q<2.?vec3(1.,.38,.24):q<3.?vec3(.30,.68,1.):vec3(1.,.86,.55); totalEmissiveRadiance+=cl*vL*1.15*exp(-pow(vQ.x/vQ.y,2.));'); }; m.customProgramCacheKey = () => 'tasto' + id; return m; };
function pianoforte() { const n = NT, g = new THREE.Group(), o = {}, Q = new THREE.Quaternion(), E = new THREE.Euler(0, 0, 0, 'YXZ'), M = new THREE.Matrix4(), uno = new V(1, 1, 1), scala = (x, y, z) => { const q = new THREE.BoxGeometry(x, y, z, 1, 1, 1).toNonIndexed(); q.computeVertexNormals(); return q; };
  const metti = (m, i, s, u, y) => { const p = worldAt(s, u); pathAt(s, o); E.set(-Math.atan((roadY(s + 2) - roadY(s - 2)) / 4), o.h, 0); m.setMatrixAt(i, M.compose(new V(p.x, roadY(s) + y, p.z), Q.setFromEuler(E), uno)); };
  const fai = (geo, mat, k) => { const P = new THREE.InstancedBufferAttribute(new Float32Array(k * 3), 3); P.setUsage(THREE.DynamicDrawUsage); geo.setAttribute('aP', P); const m = new THREE.InstancedMesh(geo, mat, k); m.receiveShadow = true; m.userData.keep = true; m.userData.P = P; g.add(m); return m; };
  const neri = []; for (let i = 0; i < n - 1; i++) if (![2, 6].includes(i % 7)) neri.push(i); const b = fai(scala(21.6, 0.10, LT - 0.14), tastoM(0xf6f0e2, 0.24, 'b'), n), k = fai(scala(12.4, 0.12, 2.9), tastoM(0x15151b, 0.16, 'n'), neri.length); for (let i = 0; i < n; i++) { metti(b, i, TASTI[0] + (i + 0.5) * LT, 0, 0.005); b.userData.P.setXYZ(i, -9, (i % 4) / 4 + 0.05, 0); } neri.forEach((i, j) => { metti(k, j, TASTI[0] + (i + 1) * LT, 4.7, 0.045); k.userData.P.setXYZ(j, -9, (i % 4) / 4 + 0.05, 0); });
  b.computeBoundingSphere(); k.computeBoundingSphere(); return { g, n, b, k, neri }; }
// the right hand runs up and down the chord of the moment, one note for each key; on the black keys it slides in from half a tone below, as in the blues;
// the left hand puts a chord under it when the harmony changes
function suona(i, nera, fai) { const ac = fai.accordo(), p = i % 24 < 12 ? i % 24 : 24 - i % 24, m = gradino(p, 53, ac), k = ac.join(); if (nera) fai.piano(m - 1, 0.45, 0, 0.05); fai.piano(m, 0.88 + (i % 4 ? 0 : 0.1), nera ? 0.055 : 0); if (k !== X.ac) { X.ac = k; [gradino(0, 41, ac), gradino(2, 41, ac), gradino(1, 50, ac)].forEach((n, j) => fai.piano(n, 0.52, 0.014 * j)); } }

// ---------- the trumpets ----------
// a pair of them leans over the road, seen from behind; when the kart is coming they blow, and push it forward when it goes under them
const KT = 1.95, uno = new V(0, 0, 1); let ottoneM = null, cerchioM = null;
function trombe(s) { const g = new THREE.Group(), p = worldAt(s, 0), o = {}; pathAt(s, o); g.position.set(p.x, roadY(s), p.z); g.rotation.set(-Math.atan((roadY(s + 6) - roadY(s - 6)) / 12), o.h, 0, 'YXZ'); const palo = cartoon(new THREE.MeshStandardMaterial({ color: 0x2a2f34, roughness: 0.5, metalness: 0.5 }), 0.15, 0.4); ottoneM ||= cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.28, metalness: 0.55 }), 0.34, 0.9);
  const due = [1, -1].map(sd => { const a = new THREE.Group(), t = build(D.tromba, { shadow: false }), d = new V(-sd * 0.64, 0.30, 0.71).normalize(); t.traverse(m => { if (m.isMesh && !(m.userData.g.e > 0)) m.material = ottoneM; }); t.scale.setScalar(KT); a.add(t); a.position.set(sd * 10.4, 7.4, 0); const q = new THREE.Quaternion().setFromUnitVectors(uno, d); a.quaternion.copy(q); g.add(a);
    const y = heightAt(s, sd * 15.4) - roadY(s) - 0.4, h = 5.2 - y, c = new THREE.Mesh(new THREE.CylinderGeometry(0.24, 0.42, h, 14).translate(0, y + h / 2, 0), palo), b = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.4, 0.6, 20).translate(0, y + 0.5, 0), palo), f = new THREE.Mesh(new THREE.SphereGeometry(0.62, 18, 12).translate(0, 5.2, 0), palo); for (const m of [c, b, f]) { m.position.set(sd * 15.3, 0, -5.6); g.add(m); } return { a, t, d, q, sd, x: a.position.clone() }; });
  g.updateMatrixWorld(true); return { g, due, s, k: 9, fatto: 0, c: cerchi(s, g, due) }; }

// ---------- the hoops ----------
// they come out of the two bells in turn, fly in an arc and stop upright on the road, one after the other along a gentle wave
const NC = 8, PRIMO = 20, PASSO = 17, OGNI = 0.17, RC = 3.3, LARGO = 2.9, onda = i => 3.4 * Math.sin((i + 0.6) * 0.82), uL = { value: 0 };
const luceC = new THREE.ShaderMaterial({ uniforms: { uT: uL }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, vertexShader: 'attribute float aA; varying vec2 vP; varying float vA; void main(){ vP=position.xy; vA=aA; gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.); float w=gl_Position.w,e=max(w-5.,.5); gl_Position.z=(projectionMatrix[3][2]-projectionMatrix[2][2]*e)/e*w; }', // the light is drawn as if it were a little nearer: the road does not cut it
  fragmentShader: 'varying vec2 vP; varying float vA; void main(){ float r=length(vP), d=r-1.; if(r>1.5) discard; float al=(exp(-d*d*70.)*.13+exp(-abs(d)*7.)*.035)*mix(smoothstep(.04,.085,abs(d)),1.,smoothstep(1.02,1.8,vA)); gl_FragColor=vec4(vec3(1.,.74,.30)*al*vA*smoothstep(1.5,1.3,r),1.);\n#include <colorspace_fragment>\n}' });
function cerchi(s, g, due) { cerchioM ||= [cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.24, metalness: 0.45 }), 0.42, 1.0), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.3, 1.7, 0.95), toneMapped: false })];
  const fai = (geo, mat) => { const m = new THREE.InstancedMesh(geo, mat, NC); m.frustumCulled = false; m.visible = false; m.userData.keep = true; for (let i = 0; i < NC; i++) m.setMatrixAt(i, nulla); return m; }, A = new THREE.InstancedBufferAttribute(new Float32Array(NC), 1), pg = new THREE.PlaneGeometry(3, 3); A.setUsage(THREE.DynamicDrawUsage); pg.setAttribute('aA', A);
  const m = [...D.cerchio.groups.map(q => fai(q.geo, cerchioM[q.g.e > 0 ? 1 : 0])), fai(pg, luceC)]; m[m.length - 1].renderOrder = 4; const o = {};
  return { m, A, L: Array.from({ length: NC }, (_, i) => { const q = s + PRIMO + i * PASSO, u = onda(i), p = worldAt(q, u), b = due[i & 1]; pathAt(q, o); return { i, s: q, u, on: 0, t: 0, vola: 0.78 + 0.0035 * (q - s), p0: b.a.localToWorld(new V(0, 0.06 * KT, 4.2 * KT)), q0: b.a.getWorldQuaternion(new THREE.Quaternion()), p1: new V(p.x, roadY(q) + RC * 0.87, p.z), q1: new THREE.Quaternion().setFromEuler(new THREE.Euler(-Math.atan((roadY(q + 3) - roadY(q - 3)) / 6), o.h, 0, 'YXZ')) }; }) }; }
function cerchiTick(dt, t, st, corre, b, fai) { const C = t.c, lu = C.m[C.m.length - 1]; let vivi = 0; const s = st.s, alto = (st.hopY || 0) + (st.rampY || 0);
  for (const c of C.L) { let z = 0, a = 0, ln = 1; if (c.on) { c.t += dt; if (!corre) c.on = 0;
      if (c.on < 3 && c.t > 0) { const e = morbido(c.t / c.vola), giu = Math.max(0, c.t - c.vola); if (e >= 1) c.on = 2; va.lerpVectors(c.p0, c.p1, e); va.y += 4.2 * Math.sin(Math.PI * e); Qa.slerpQuaternions(c.q0, c.q1, e); z = lerp(0.62, 1, clamp(c.t / 0.35, 0, 1)) * (1 + 0.13 * Math.exp(-giu * 6) * Math.sin(giu * 20) + 0.028 * Math.exp(-4 * (((b % 1) + 1) % 1)) * e); a = 0.55 + 0.45 * e;
        if (corre && X.prima < c.s && s >= c.s && s - X.prima < 40) { if (Math.abs(st.u - c.u) < LARGO && alto < 5) { c.on = 3; c.t = 0; t.presi++; fai.cerchio(c.p1, t.presi, t.presi === NC); } else { c.on = 4; c.t = 0; } } else if (s > c.s + 12) c.on = 0; }
      else if (c.on === 3) { const k = c.t; va.copy(c.p1); Qa.copy(c.q1); z = k < 0.14 ? 1 + 2.2 * k : 0; ln = 1 + 1.5 * k; a = 3.6 * (1 - k / 0.42) ** 2; if (k > 0.42) c.on = 0; } // taken: it opens and goes out like a ring of light
      else if (c.on === 4) { va.copy(c.p1); Qa.copy(c.q1); z = Math.max(0, 1 - c.t / 0.18); if (c.t > 0.18) c.on = 0; } }
    if (c.on || c.era) { vivi++; c.era = c.on; const gira = T * 0.5 + c.i * 0.9; if (z > 0) Ma.compose(va, Qa.multiply(Qb.setFromAxisAngle(uno, gira)), vb.setScalar(z)); for (let j = 0; j < C.m.length - 1; j++) C.m[j].setMatrixAt(c.i, z > 0 ? Ma : nulla); lu.setMatrixAt(c.i, c.on ? Ma.compose(va, Qa, vb.setScalar(RC * (z > 0 ? z : 1) * ln)) : nulla); C.A.setX(c.i, a); } }
  for (const m of C.m) { m.visible = vivi > 0; if (vivi) m.instanceMatrix.needsUpdate = true; } if (vivi) C.A.needsUpdate = true; }
const Qb = new THREE.Quaternion();

export function bandaPosa(sc) {
  bandaVia(sc); if (!pronta) return false; G = new THREE.Group(); X = { prima: 0, tasto: -1 }; X.p = pianoforte(); G.add(X.p.g); X.tr = TROMBE.map(trombe); for (const t of X.tr) G.add(t.g, ...t.c.m); orchestraPosa(sc); notePosa(sc); chitarraPosa(sc);
  { const g = build(D.insegna, { shadow: false }), m = new THREE.MeshBasicMaterial({ map: foglio, toneMapped: false }), q = new THREE.PlaneGeometry(8.42, 2.58), a = q.attributes.uv, k = VOLO[1], c = k % 2, r = 3 - (k >> 1); for (let i = 0; i < 4; i++) a.setXY(i, (c + 0.004 + a.getX(i) * 0.992) / 2, (r + 0.012 + a.getY(i) * 0.976) / 4); const f = new THREE.Mesh(q, m), d = new THREE.Mesh(q, m); f.position.z = 0.375; d.position.z = -0.375; d.rotation.y = Math.PI; g.add(f, d); g.scale.setScalar(1.12); g.rotation.order = 'YXZ'; g.visible = false; G.add(g); X.ins = { g, t: 99 }; }
  sc.add(G); return true; }

// fai: { battito, accordo(), piano, chitarra, basso (note, how loud, in how long, for how long), abbassa(how loud the band is), squillo(k), cerchio(where, how many so far, all of them?), insegna(), tic, piatti, dum } sounds, pushes and prizes
export function bandaTick(dt, st, bots, camera, corre, fai) {
  if (!G) return; T += dt; const s = st.s, terra = (st.hopY || 0) + (st.rampY || 0) < 0.6, b = fai.battito?.() ?? T * 152 / 60;
  // the sign
  { const o = X.ins; if (corre && X.prima < VOLO[0] && s >= VOLO[0] && s - X.prima < 60) { o.t = 0; fai.insegna(); } if (!corre) o.t = 99; o.g.visible = o.t < ARRIVA + RESTA + PARTE; if (o.g.visible) { o.t += dt; const t = o.t, a = morbido(t / ARRIVA), v = Math.max(0, (t - ARRIVA - RESTA) / 1.6), e = camera.matrixWorld.elements, l = Math.hypot(e[8], e[10]) || 1, h = Math.atan2(-e[8], -e[10]), d = lerp(-7, 31, a) + v * v * 105, u = -lerp(8, 0, a) + 0.35 * Math.sin(T * 1.2) - v * v * 17, y = camera.position.y + lerp(7.5, 8.2, a) + 0.25 * Math.sin(T * 2.3) + v * v * 34 - 2.4 * Math.sin(Math.PI * a);
      o.g.position.set(camera.position.x - e[8] / l * d + Math.cos(h) * u, y, camera.position.z - e[10] / l * d - Math.sin(h) * u); o.g.rotation.set(-0.10 + 0.5 * (1 - a) - v * 0.5, h + Math.PI + 0.10 * Math.sin(T * 1.2) - 0.5 * (1 - a), 0.07 * Math.sin(T * 1.7) - 0.4 * (1 - a)); const q = Math.sin(T * (8 + 5 * (1 - a) + 5 * Math.min(1, v))), P = o.g.userData.parts; P.ala_s.rotation.z = 0.10 + 0.55 * q; P.ala_d.rotation.z = -0.10 - 0.55 * q; } }
  // the piano
  const p = X.p; p.g.visible = s > TASTI[0] - 420 && s < TASTI[1] + 40; uT.value = T; if (p.g.visible) { const premi = (i, u) => { if (i < 0 || i >= p.n) return; const P = p.b.userData.P; P.setX(i, T); P.setZ(i, u); P.needsUpdate = true; corda(i); }, nero = (i, u) => { if (u < -1.2) return false; const j = p.neri.indexOf(i); if (j >= 0) { const P = p.k.userData.P; P.setX(j, T); P.setZ(j, u - 4.7); P.needsUpdate = true; } return j >= 0; };
    if (corre && terra) { const i = Math.floor((s + 1.2 - TASTI[0]) / LT); if (i !== X.tasto && i >= 0 && i < p.n) { premi(i, st.u); suona(i, nero(i, st.u), fai); X.tasto = i; } }
    for (const b of bots) if (b.on && !(b.hy > 0.6)) { const i = Math.floor((b.s + 1.2 - TASTI[0]) / LT); if (i !== b.tasto && i >= 0 && i < p.n) { premi(i, b.u); nero(i, b.u); } b.tasto = i; } }
  // the trumpets sway with the music; they blow two seconds and a half before the kart arrives, so that the hoops are already there
  for (const t of X.tr) { const d = t.s - s; t.g.visible = d < 330 && d > -14; if (d > Math.max(210, st.v * 3.8)) t.fatto = 0; t.k += dt; const k = t.k, soffia = k < 1.7 ? Math.sin(Math.PI * Math.min(1, k / 1.7)) ** 0.5 : 0;
    if (corre && !t.fatto && d < Math.max(85, st.v * 2.6) && d > 0) { t.fatto = 1; t.k = 0; t.presi = 0; fai.squillo(0); for (const c of t.c.L) { c.on = 1; c.t = -0.10 - c.i * OGNI; } } if (corre && t.fatto === 1 && d <= 2) { t.fatto = 2; if (terra) fai.squillo(1); } uL.value = T; cerchiTick(dt, t, st, corre, b, fai);
    if (t.g.visible) for (const o of t.due) { const w = Math.sin(T * 4.2 + (o.sd > 0 ? 0 : 0.6)), z = KT * (1 + 0.09 * soffia), colpo = k < 1.7 ? Math.max(0, Math.cos((k - 0.10) / OGNI * Math.PI + (o.sd > 0 ? 0 : Math.PI))) : 0; o.t.scale.set(z + 0.12 * colpo, z + 0.12 * colpo, KT * (1 - 0.04 * soffia - 0.05 * colpo)); o.a.position.copy(o.x).addScaledVector(o.d, -0.5 * colpo); o.a.position.y += 0.16 * w; Eu.set(0.05 * w - 0.10 * soffia, 0.05 * Math.sin(T * 2.1) * o.sd, 0.09 * w * o.sd); o.a.quaternion.copy(o.q).premultiply(Qa.setFromEuler(Eu)); const P = o.t.userData.parts.pistoni; if (P) P.position.y = (D.tromba.piv.pistoni?.[1] || 0) - 0.13 * Math.abs(Math.sin(T * (soffia ? 13 : 4.2))); } }
  orchestraTick(dt, st, corre, fai); const chit = chitarraTick(dt, st, bots, corre, fai); noteTick(dt, b, camera); X.prima = s;
  fai.abbassa(chit || corre && terra && s > TASTI[0] - 6 && s < TASTI[1] + 4 ? 0.5 : 1); // the band plays softly while it is our turn
}
