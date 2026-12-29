// The Jazz course, things to play with: winged club signs that swoop over the player and lead the way for a while; a stretch of road that is a piano,
// whose keys sink, light up and sound under the wheels (the rivals' too); giant trumpets crossed above the road that blow the kart forward.
// Models: art/blender/ballo_jazz.py (sign, trumpet), insegne_volanti.py (the faces of the signs)
import * as THREE from 'three';
import { worldAt, pathAt, roadY, heightAt, isMobile, lerp, clamp, sstep } from './core.js';
import { loadModel, build, cartoon } from './modelli.js';
import { haloMat, tex } from './strade.js';

export const TASTI = [1962, 2119]; // the piano: uphill, so the keys are seen from above, and it ends where the dancers take off
const VOLI = [[84, 4], [405, 0]]; // from which metre, which face of the sheet: two, at the start; then the road is for the music
const ARRIVA = 0.75, RESTA = 1.25, PARTE = 2.6; // seconds: it swoops in, stays just long enough to be read, and flies far away
export const TROMBE = [1955, 4066]; const LT = 5.4, V = THREE.Vector3, TAU = Math.PI * 2, morbido = x => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); };
const Eu = new THREE.Euler(0, 0, 0, 'YXZ'), Qa = new THREE.Quaternion(), Ma = new THREE.Matrix4(), va = new V(), vb = new V(), D = {}; let chiesto = null, pronta = false, G = null, X = null, T = 0, foglio = null;
export const bandaLoad = () => chiesto ||= Promise.all([...['insegna', 'tromba'].map(id => loadModel('jazz_' + id).then(d => { D[id] = d; })), import('./modelli/jazz_insegne_volanti.js').then(async m => { const im = new Image(); im.src = m.default; await im.decode(); foglio = new THREE.Texture(im); foglio.colorSpace = THREE.SRGBColorSpace; foglio.anisotropy = 8; foglio.needsUpdate = true; })]).then(() => { pronta = true; }).catch(e => { chiesto = null; throw e; });
export const bandaPronta = () => pronta;
export function bandaVia(sc) { if (!G) return; sc.remove(G); G.traverse(o => { if (o.isInstancedMesh) o.dispose(); }); G = X = null; }

// ---------- the keys ----------
const uT = { value: 0 }; // aP = when it was pressed, which colour
const tastoM = (c, r, id) => { const m = new THREE.MeshPhysicalMaterial({ color: c, roughness: r, clearcoat: isMobile ? 0 : 0.7, clearcoatRoughness: 0.15 }); m.onBeforeCompile = sh => { sh.uniforms.uT = uT; sh.vertexShader = 'attribute vec2 aP; uniform float uT; varying float vL; varying float vH; varying vec2 vQ;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n float e=uT-aP.x; vL=e<0.||aP.x<0.?0.:exp(-e*1.9); vH=aP.y; vQ=position.xz; transformed.y-=.055*(e<0.||aP.x<0.?0.:exp(-e*5.));');
    sh.fragmentShader = 'varying float vL; varying float vH; varying vec2 vQ;\n' + sh.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n vec3 cl=.5+.5*cos(6.2832*(vH+vec3(0.,.33,.67))); totalEmissiveRadiance+=mix(cl,vec3(1.,.82,.45),.35)*vL*1.15;'); }; m.customProgramCacheKey = () => 'tasto' + id; return m; };
function pianoforte() { const n = Math.floor((TASTI[1] - TASTI[0]) / LT), g = new THREE.Group(), o = {}, Q = new THREE.Quaternion(), E = new THREE.Euler(0, 0, 0, 'YXZ'), M = new THREE.Matrix4(), uno = new V(1, 1, 1), scala = (x, y, z, r) => { const q = new THREE.BoxGeometry(x, y, z, 1, 1, 1).toNonIndexed(); q.computeVertexNormals(); return q; };
  const metti = (m, i, s, u, y) => { const p = worldAt(s, u); pathAt(s, o); E.set(-Math.atan((roadY(s + 2) - roadY(s - 2)) / 4), o.h, 0); m.setMatrixAt(i, M.compose(new V(p.x, roadY(s) + y, p.z), Q.setFromEuler(E), uno)); };
  const fai = (geo, mat, k) => { const P = new THREE.InstancedBufferAttribute(new Float32Array(k * 2), 2); P.setUsage(THREE.DynamicDrawUsage); geo.setAttribute('aP', P); const m = new THREE.InstancedMesh(geo, mat, k); m.receiveShadow = true; m.userData.keep = true; m.userData.P = P; g.add(m); return m; };
  const neri = []; for (let i = 0; i < n - 1; i++) if (![2, 6].includes(i % 7)) neri.push(i); const b = fai(scala(21.6, 0.10, LT - 0.14), tastoM(0xf6f0e2, 0.24, 'b'), n), k = fai(scala(12.4, 0.12, 2.9), tastoM(0x15151b, 0.16, 'n'), neri.length); for (let i = 0; i < n; i++) { metti(b, i, TASTI[0] + (i + 0.5) * LT, 0, 0.005); b.userData.P.setXY(i, -9, (i % 14) / 14); } neri.forEach((i, j) => { metti(k, j, TASTI[0] + (i + 1) * LT, 4.7, 0.045); k.userData.P.setXY(j, -9, (i % 14) / 14 + 0.04); });
  b.computeBoundingSphere(); k.computeBoundingSphere(); return { g, n, b, k, neri }; }
const SCALA = [262, 294, 330, 392, 440, 523, 587, 659, 784, 880, 1047, 1175, 1319, 1568]; // no wrong notes: whatever the speed, it is a tune

// ---------- the trumpets ----------
// a pair of them crosses above the road, seen from behind; when the kart arrives they blow, and rings of golden air run ahead of it along the road
const KT = 1.95, uno = new V(0, 0, 1); let ottoneM = null;
function trombe(s) { const g = new THREE.Group(), p = worldAt(s, 0), o = {}; pathAt(s, o); g.position.set(p.x, roadY(s), p.z); g.rotation.set(-Math.atan((roadY(s + 6) - roadY(s - 6)) / 12), o.h, 0, 'YXZ'); const palo = cartoon(new THREE.MeshStandardMaterial({ color: 0x2a2f34, roughness: 0.5, metalness: 0.5 }), 0.15, 0.4); ottoneM ||= cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.28, metalness: 0.55 }), 0.34, 0.9);
  const due = [1, -1].map(sd => { const a = new THREE.Group(), t = build(D.tromba, { shadow: false }), d = new V(-sd * 0.64, 0.30, 0.71).normalize(); t.traverse(m => { if (m.isMesh && !(m.userData.g.e > 0)) m.material = ottoneM; }); t.scale.setScalar(KT); a.add(t); a.position.set(sd * 10.4, 7.4, 0); const q = new THREE.Quaternion().setFromUnitVectors(uno, d); a.quaternion.copy(q); g.add(a);
    const y = heightAt(s, sd * 15.4) - roadY(s) - 0.4, h = 5.2 - y, c = new THREE.Mesh(new THREE.CylinderGeometry(0.24, 0.42, h, 14).translate(0, y + h / 2, 0), palo), b = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.4, 0.6, 20).translate(0, y + 0.5, 0), palo), f = new THREE.Mesh(new THREE.SphereGeometry(0.62, 18, 12).translate(0, 5.2, 0), palo); for (const m of [c, b, f]) { m.position.set(sd * 15.3, 0, -5.6); g.add(m); } return { a, t, d, q, sd, x: a.position.clone() }; });
  const an = new THREE.InstancedMesh(new THREE.TorusGeometry(1, 0.036, 8, 44), new THREE.MeshBasicMaterial({ color: 0xffd98a, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }), 6); an.frustumCulled = false; an.visible = false; an.renderOrder = 4; return { g, due, an, s, k: 9, fatto: 0 }; }

export function bandaPosa(sc) {
  bandaVia(sc); if (!pronta) return false; G = new THREE.Group(); X = { prima: 0, tasto: -1, dir: 1 }; X.p = pianoforte(); G.add(X.p.g); X.tr = TROMBE.map(trombe); for (const t of X.tr) G.add(t.g, t.an);
  // two signs, so that one can still be leaving while the next arrives
  X.ins = [0, 1].map(() => { const g = build(D.insegna, { shadow: false }), m = new THREE.MeshBasicMaterial({ map: foglio, toneMapped: false }), q = new THREE.PlaneGeometry(8.42, 2.58), f = new THREE.Mesh(q, m); f.position.z = 0.375; f.userData.uv = q.attributes.uv.array.slice(); const d = new THREE.Mesh(q, m); d.position.z = -0.375; d.rotation.y = Math.PI; g.add(f, d); g.scale.setScalar(1.28); g.rotation.order = 'YXZ'; g.visible = false; G.add(g); return { g, f, t: 99, fase: 0 }; });
  G.visible = true; sc.add(G); return true; }
// the same sign without wings, to hang somewhere: k = which face
export function targa(k) { if (!pronta) return null; const g = build(D.insegna, { shadow: false }), f = new THREE.Mesh(new THREE.PlaneGeometry(8.42, 2.58), new THREE.MeshBasicMaterial({ map: foglio, toneMapped: false })); f.userData.uv = f.geometry.attributes.uv.array.slice(); f.position.z = 0.375; g.userData.parts.ala_s.visible = g.userData.parts.ala_d.visible = false; faccia({ f }, k); g.add(f); return g; }
function faccia(o, k) { const a = o.f.geometry.attributes.uv, U = o.f.userData.uv, c = k % 2, r = 3 - (k >> 1); for (let i = 0; i < 4; i++) a.setXY(i, (c + 0.004 + U[i * 2] * 0.992) / 2, (r + 0.012 + U[i * 2 + 1] * 0.976) / 4); a.needsUpdate = true; }

// fai: { tasto(i), squillo(k), insegna(k) } sounds and pushes
export function bandaTick(dt, st, bots, camera, corre, fai) {
  if (!G) return; T += dt; const s = st.s, terra = (st.hopY || 0) + (st.rampY || 0) < 0.6;
  // the signs
  if (corre && s > X.prima && s - X.prima < 60) VOLI.forEach(([q, k], i) => { if (X.prima < q && s >= q) { const o = X.ins[i & 1]; o.t = 0; o.lato = i & 1 ? 1 : -1; faccia(o, k); fai.insegna(k); } }); X.prima = s;
  for (const o of X.ins) { if (!corre) o.t = 99; o.g.visible = o.t < ARRIVA + RESTA + PARTE; if (!o.g.visible) continue; o.t += dt; const t = o.t, a = morbido(t / ARRIVA), v = Math.max(0, (t - ARRIVA - RESTA) / 1.6), e = camera.matrixWorld.elements, l = Math.hypot(e[8], e[10]) || 1, h = Math.atan2(-e[8], -e[10]), d = lerp(-7, 27, a) + v * v * 105, u = o.lato * lerp(8, 0, a) + 0.35 * Math.sin(T * 1.2) + o.lato * v * v * 17, y = camera.position.y + lerp(7.5, 6.3, a) + 0.25 * Math.sin(T * 2.3) + v * v * 34 - 2.4 * Math.sin(Math.PI * a);
    o.g.position.set(camera.position.x - e[8] / l * d + Math.cos(h) * u, y, camera.position.z - e[10] / l * d - Math.sin(h) * u); o.g.rotation.set(-0.10 + 0.5 * (1 - a) - v * 0.5, h + Math.PI + 0.10 * Math.sin(T * 1.2) + o.lato * 0.5 * (1 - a), 0.07 * Math.sin(T * 1.7) + o.lato * 0.4 * (1 - a)); const b = Math.sin(T * (8 + 5 * (1 - a) + 5 * Math.min(1, v))), P = o.g.userData.parts; P.ala_s.rotation.z = 0.10 + 0.55 * b; P.ala_d.rotation.z = -0.10 - 0.55 * b; }
  // the piano
  const p = X.p; p.g.visible = s > TASTI[0] - 420 && s < TASTI[1] + 40; uT.value = T; if (p.g.visible) { const premi = (i, suono) => { if (i < 0 || i >= p.n) return; const P = p.b.userData.P; P.setX(i, T); P.needsUpdate = true; if (suono) fai.tasto(SCALA[(i % 26 < 14 ? i % 26 : 26 - i % 26)]); }, nero = (i, u) => { if (u < -1.2) return; const j = p.neri.indexOf(i); if (j >= 0) { const P = p.k.userData.P; P.setX(j, T); P.needsUpdate = true; } };
    if (corre && terra) { const i = Math.floor((s + 1.2 - TASTI[0]) / LT); if (i !== X.tasto && i >= 0 && i < p.n) { premi(i, true); nero(i, st.u); X.tasto = i; } }
    for (const b of bots) if (b.on && !(b.hy > 0.6)) { const i = Math.floor((b.s + 1.2 - TASTI[0]) / LT); if (i !== b.tasto && i >= 0 && i < p.n) { premi(i, false); nero(i, b.u); } b.tasto = i; } }
  // the trumpets sway with the music, and blow when the kart is 46 m away
  for (const t of X.tr) { const d = t.s - s; t.g.visible = d < 330 && d > -14; if (d > 120) t.fatto = 0; t.k += dt; const k = t.k, soffia = k < 1.1 ? Math.sin(Math.PI * Math.min(1, k / 1.1)) : 0;
    if (corre && !t.fatto && d < 46 && d > 0) { t.fatto = 1; t.k = 0; fai.squillo(0); } if (corre && t.fatto === 1 && d <= 2) { t.fatto = 2; if (terra) fai.squillo(1); }
    if (t.g.visible) for (const o of t.due) { const b = Math.sin(T * 4.2 + (o.sd > 0 ? 0 : 0.6)), z = KT * (1 + 0.10 * soffia); o.t.scale.set(z, z, KT * (1 - 0.05 * soffia + 0.03 * soffia * Math.sin(T * 60))); o.a.position.copy(o.x).addScaledVector(o.d, -0.9 * Math.exp(-k * 5) * (k < 2 ? 1 : 0)); o.a.position.y += 0.16 * b; Eu.set(0.05 * b - 0.10 * soffia, 0.05 * Math.sin(T * 2.1) * o.sd, 0.09 * b * o.sd); o.a.quaternion.copy(o.q).premultiply(Qa.setFromEuler(Eu)); const P = o.t.userData.parts.pistoni; if (P) P.position.y = (D.tromba.piv.pistoni?.[1] || 0) - 0.13 * Math.abs(Math.sin(T * (soffia ? 13 : 4.2))); }
    t.an.visible = k < 1.9; if (t.an.visible) { const o = {}; for (let i = 0; i < 6; i++) { const e = clamp((k - i * 0.13) / 1.2, 0, 1), q = t.s + 6 + e * 128, p = worldAt(q, 0), r = e > 0 && e < 1 ? 2.6 + 6.2 * e : 0.001; pathAt(q, o); Eu.set(0, o.h, 0); Ma.compose(va.set(p.x, roadY(q) + 5.6 - 1.2 * e, p.z), Qa.setFromEuler(Eu), vb.set(r, r * (1 + 0.05 * Math.sin(T * 30 + i)), r)); t.an.setMatrixAt(i, Ma); } t.an.instanceMatrix.needsUpdate = true; t.an.material.opacity = 0.85 * clamp((1.9 - k) / 0.8, 0, 1); } }
}
