// What lives in Rome besides the pasta: the little white car with the cockatiel dressed in white who greets everybody on her way to the Pantheon,
// the two striped guards who wait for her, and the houses that close the view wherever the street has no front of its own.
// Models: art/blender/roma_due.py
import * as THREE from 'three';
import { worldAt, pathAt, roadY, heightAt, sstep, lerp, clamp, rng, isMobile, GFX, camera, scene, SOLO_OMBRA } from './core.js';
import { build } from './modelli.js';
import { vivi, PAPPA } from './pasta.js';
import { foglioLoad, palazzo, ornamento } from './facciate.js';

const PI = Math.PI, tp = {}, SC = 2.25, DA = 3500, A = 3596, U = -10.6, MEZZO = -5.4, GUARDIE = [[3588, -13.6], [3588, 13.6]];
const intere = g => { g.traverse(o => { if (o.isMesh) { o.geometry.attributes.position.version ||= 1; o.castShadow = true; } }); return g; };

export function pappamobile(K, mats, alza) {
  const g = new THREE.Group(), m = intere(build(K.pappamobile, { mats })), saluta = m.userData.parts.saluta, G = GUARDIE.map(([s, u]) => { const q = intere(build(K.guardia, { mats })), p = worldAt(s, u); pathAt(s, tp); q.position.set(p.x, heightAt(s, u) + 0.02 + alza(s, u), p.z); q.rotation.y = tp.h + PI - Math.sign(u) * 0.35; q.scale.setScalar(1.75); q.userData.y = q.position.y; g.add(q); return q; });
  m.scale.setScalar(SC); g.add(m); PAPPA.s = DA; let v = 0, urto = -9, ult = 0;
  return vivi(g, (T, st, dt, corre, fai) => {
    const d = PAPPA.s - st.s; if (st.s < DA - 700) { PAPPA.s = DA; v = 0; }
    PAPPA.on = Math.abs(d) < 400; const vuole = st.s > DA - 132 && PAPPA.s < A - 1 ? 8 * sstep(A, A - 26, PAPPA.s) + 0.5 : 0; v += (vuole - v) * Math.min(1, dt * 1.6); PAPPA.s += v * dt;
    /* in the middle of her lane while you are far, then she draws aside to let you pass */ const u0 = PAPPA.u; PAPPA.u = lerp(U, MEZZO, sstep(44, 104, d)); const gira = Math.max(-0.35, Math.min(0.35, (PAPPA.u - u0) / Math.max(dt, 0.004) / 16));
    const s = PAPPA.s, p = worldAt(s, PAPPA.u); pathAt(s, tp); m.position.set(p.x, roadY(s) + 0.03 + 0.02 * Math.sin(T * 17) * Math.min(1, v), p.z); m.rotation.set(-Math.atan((roadY(s + 3) - roadY(s - 3)) / 6), tp.h + gira, 0.018 * Math.sin(T * 2.1) * Math.min(1, v), 'YXZ');
    if (saluta) saluta.rotation.set(0, 0.10 * Math.sin(T * 2.3), 0.30 * Math.sin(T * 5.2) - 0.05);
    for (const [i, q] of G.entries()) { const k = sstep(70, 30, GUARDIE[i][0] - st.s) * sstep(-8, 4, GUARDIE[i][0] - st.s); q.position.y = q.userData.y + 0.35 * k * Math.abs(Math.sin(T * 6 + i)); q.rotation.z = 0.03 * Math.sin(T * 1.3 + i * 2); }
    // she is never driven through: whoever touches her is sent gently aside, with a little toot
    if (corre && Math.abs(d) < 7.4 && Math.abs(st.u - PAPPA.u) < 3.9 && (st.hopY || 0) < 3 && T - urto > 0.9) { urto = T; fai.pappamobile(Math.sign(st.u - PAPPA.u) || 1); }
    if (corre && d < 46 && d > 0 && T - ult > 20) { ult = T; fai.campane(); } });
}

// ---------- the great houses ----------
// Six fronts four and five floors high, modelled in Blender (art/blender/roma_case.py, facciate.js). They stand shoulder to shoulder along both sides of the road, corner against corner, and
// with the same shapes they close the view all round. One crowd for the whole lap: whole near you, light from a hundred metres on, and only those in front of you
const TIPI = [['nobile', 20], ['trastevere', 16], ['rosso', 20], ['umbertino', 20], ['aria', 16], ['torre', 12]], VIA = 17, VICINO = GFX === 'risparmio' ? 78 : 108, LONTANO = isMobile ? 440 : 600, sera = { value: 0 }, GEO = {}, M4 = THREE.Matrix4;
let foglio = null, chiesto = null; export const caseLoad = () => chiesto ||= foglioLoad('roma_case', sera).then(f => { foglio = f; }).catch(e => { chiesto = null; throw e; });
export const caseSera = n => { sera.value = n; }, caseTipi = TIPI.length, caseVesti = () => foglio ? foglio.mat : [];
const forma = (n, l) => GEO[n + (l ? '_l' : '')] ||= TIPI.some(t => t[0] === n) ? palazzo(foglio, n, { lontana: l }) : ornamento(foglio, n), TUTTE = [...TIPI.flatMap(([n]) => [[n, 0], [n, 1]]), ['altana', 0], ['rampicante', 0]];
export function* casePronte() { for (const [n, l] of TUTTE) { if (foglio) forma(n, l); yield; } }
// the plan: tipo(s, side) says how far from the middle of the road the front stands at a metre (0: no houses there). Each: { s, side, u, y, w, i (which front), k (how wide), h (how tall), x, z, a, c }
export function pianta(lungo, tipo, scale, alza) { const L = [], r = rng(907), p = new THREE.Vector3(), q = new THREE.Vector3();
  const fila = (a, b, u, side) => { const P = (s, o) => worldAt(s, side * u, o), salita = s => scale(s, 6); let len = 0; P(a, p); for (let s = a; s < b;) { s = Math.min(b, s + 3); P(s, q); len += Math.hypot(q.x - p.x, q.z - p.z); p.copy(q); } if (len < 11) return;
    // which houses, one after the other: among many draws the one that fills the front best, never two alike in a row
    let meglio = null; for (let t = 0; t < 60; t++) { const T = []; let w = 0; while (w < len - 6) { let i = r() * 6 | 0; while (i === T[T.length - 1] || i === T[T.length - 2] || len < 40 && len - w < 17 && TIPI[i][1] > 16) i = (i + 1) % 6; T.push(i); w += TIPI[i][1]; } const e = Math.abs(len / w - 1); if (!meglio || e < meglio.e) meglio = { e, T, k: len / w }; if (e < 0.012) break; }
    const k = clamp(meglio.k, 0.88, 1.14); let s0 = a; P(s0, p); for (let n = 0; n < meglio.T.length; n++) { let i = meglio.T[n]; const w = TIPI[i][1] * k; let lo = s0, hi = s0 + w * 1.9; for (let j = 0; j < 16; j++) { const m = (lo + hi) / 2; P(m, q); if (Math.hypot(q.x - p.x, q.z - p.z) < w) lo = m; else hi = m; } const s1 = (lo + hi) / 2; P(s1, q); if (s1 > b + 4) break;
      const y0 = heightAt(s0, side * (u - 0.6)) + alza(s0, u - 0.6), y1 = heightAt(s1, side * (u - 0.6)) + alza(s1, u - 0.6), dx = (q.x - p.x) / w, dz = (q.z - p.z) / w; L.push({ s: (s0 + s1) / 2, side, u, y: (y0 + y1) / 2 + Math.abs(y1 - y0) * 0.12, pende: Math.abs(y1 - y0), w, i, k, h: 0.95 + 0.12 * r(), x: (p.x + q.x) / 2, z: (p.z + q.z) / 2, a: Math.atan2(-side * dz, side * dx), c: r() * 12 | 0, capo: +(n === 0), coda: +(n === meglio.T.length - 1), scala: salita((s0 + s1) / 2), d: r() }); s0 = s1; p.copy(q); } };
  for (const side of [-1, 1]) { let a = 0, c = tipo(0, side); for (let s = 2; s <= lungo; s += 2) { const q = s >= lungo ? -1 : tipo(s, side); if (q === c) continue; if (c > 0) fila(a, s, c, side); a = s; c = q; } }
  return L; }
// the crowd. F: the plan; fuori: the houses that close the view [x, y, z, turn, how tall, which front, colour]
export function strade(F, fuori) {
  const fuoriG = new THREE.Group(), G = new THREE.Group(), C = new THREE.Color(), m4 = new M4(), q = new THREE.Quaternion(), e = new THREE.Euler(), V = (x, y, z) => new THREE.Vector3(x, y, z), D = TUTTE.map(() => []); fuoriG.add(G); // (two groups, one inside the other: velo.js looks at the first two floors for what switches itself on)
  const posa = (x, y, z, a, kx, ky, kz = 1) => m4.compose(V(x, y, z), q.setFromEuler(e.set(0, a, 0)), V(kx, ky, kz)).toArray(), colore = (i, c) => { const T = foglio.case[TIPI[i][0]].tinte || [[1, 1, 1]], t = T[c % T.length], l = 0.97 + 0.06 * ((c * 0.618) % 1); return [t[0] * l, t[1] * l, t[2] * l]; }, metti = (n, m, x, z, R, c, vero) => D[n].push({ m, x, z, R, c, vero });
  const ombre = []; for (const f of F) { const n = TIPI[f.i][0], Q = foglio.case[n], m = posa(f.x, f.y, f.z, f.a, f.k, f.h), c = colore(f.i, f.c), sa = Math.sin(f.a), ca = Math.cos(f.a), dove = (x, z) => [f.x + ca * x + sa * z, f.z - sa * x + ca * z]; metti(f.i * 2, m, f.x, f.z, 15, c, true); metti(f.i * 2 + 1, m, f.x, f.z, 15, c, true); ombre.push({ x: f.x, z: f.z, h: Q.tetto.y * f.h, m: posa(f.x, f.y - 2, f.z, f.a, f.w, Q.tetto.y * f.h + 2, Q.fondo) });
    if (Q.tetto.tipo === 'falde' && f.w > 15 && f.d < 0.42) { const [x, z] = dove((f.d < 0.21 ? -1 : 1) * (f.w / 2 - 5.2), -0.15); metti(TIPI.length * 2, posa(x, f.y + (Q.tetto.y + 0.1) * f.h, z, f.a, 0.94, 0.95 + 0.25 * f.d), x, z, 8, [1, 1, 1], false); }
    const su = (x, z, a, kx, ky) => { const [X, Z] = dove(x, z); metti(TIPI.length * 2 + 1, posa(X, f.y - 0.3, Z, a, kx, ky), X, Z, 8, [1, 1, 1], false); }; if (!f.coda && !f.scala && (f.d * 7.3) % 1 < 0.24) su(f.side * f.w / 2, 0.05, f.a, 0.42, 1.25 + (f.d * 3.1) % 1); if (f.capo || f.coda) for (const [si, l] of [[f.capo, -1], [f.coda, 1]]) if (si) { const l2 = l * f.side; su(l2 * (f.w / 2 + 0.05), -2.6, f.a + l2 * Math.PI / 2, 0.95, 1.5 + (f.d * 5.7) % 1 * 0.9); } }
  for (const [x, y, z, a, h, i, c] of fuori) metti(i * 2 + 1, posa(x, y, z, a, 1, h), x, z, 15, colore(i, c), false);
  const K = TUTTE.map(([n, l], j) => { const d = D[j], N = Math.max(1, j < TIPI.length * 2 && !l ? Math.min(d.length, 40) : d.length), g = forma(n, l), me = new THREE.InstancedMesh(g, foglio.mat, N); me.instanceMatrix.setUsage(THREE.DynamicDrawUsage); me.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(N * 3), 3).setUsage(THREE.DynamicDrawUsage); me.frustumCulled = false; me.receiveShadow = !l && j < TIPI.length * 2; me.castShadow = false; me.userData.keep = true; me.userData.vivo = 1; G.add(me); return { me, d, N, l, casa: j < TIPI.length * 2 }; });
  // for the shadows a house is a box: one order for all of them
  const B = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, -0.5), new THREE.MeshStandardMaterial(), 48); B.castShadow = true; B.frustumCulled = false; B.layers.set(SOLO_OMBRA); B.instanceMatrix.setUsage(THREE.DynamicDrawUsage); B.userData.keep = true; B.userData.vivo = 1; G.add(B);
  let ultimo = null; const dir = new THREE.Vector3(), X = new THREE.Vector3(); let sole = null;
  const guarda = forte => { const p = camera.position; camera.getWorldDirection(dir); const l = Math.hypot(dir.x, dir.z) || 1, fx = dir.x / l, fz = dir.z / l; if (!forte && ultimo && (p.x - ultimo[0]) ** 2 + (p.z - ultimo[1]) ** 2 < 16 && fx * ultimo[2] + fz * ultimo[3] > 0.9985 && ultimo[4] === camera.aspect) return; ultimo = [p.x, p.z, fx, fz, camera.aspect]; X.set(-fz, 0, fx);
    const a = Math.min(1.35, Math.atan(Math.tan(camera.fov * Math.PI / 360) * camera.aspect) + 0.16), sa = Math.sin(a), ca = Math.cos(a), V2 = VICINO * VICINO, L2 = LONTANO * LONTANO;
    for (const { me, d, N, l, casa } of K) { const A = me.instanceMatrix.array, T = me.instanceColor.array; let n = 0; for (const o of d) { const x = o.x - p.x, z = o.z - p.z, r2 = x * x + z * z; if (r2 > L2 || casa && o.vero && (l ? r2 < V2 : r2 >= V2) || !casa && r2 > 78400) continue; if (r2 > 1600) { const f = x * fx + z * fz; if (f < -o.R || Math.abs(x * X.x + z * X.z) * ca > Math.max(0, f) * sa + o.R + 6) continue; } if (n >= N) break; A.set(o.m, n * 16); T.set(o.c, n * 3); n++; }
      me.count = n; me.visible = n > 0; if (n) for (const [b, k] of [[me.instanceMatrix, 16], [me.instanceColor, 3]]) { b.clearUpdateRanges(); b.addUpdateRange(0, n * k); b.needsUpdate = true; } }
    sole ||= scene.children.find(o => o.isDirectionalLight); { const t = sole.target.position, s = sole.position, sx = s.x - t.x, sz = s.z - t.z, sl = Math.hypot(sx, sz) || 1, ux = sx / sl, uz = sz / sl, al = Math.max(0.12, (s.y - t.y) / sl), A = B.instanceMatrix.array; let n = 0; for (const o of ombre) { const x = o.x - t.x, z = o.z - t.z, su = x * ux + z * uz; if (su < -62 || su > 62 + o.h / al || Math.abs(x * uz - z * ux) > 66 || n >= 48) continue; A.set(o.m, n++ * 16); } B.count = n; B.visible = n > 0; B.instanceMatrix.needsUpdate = true; } };
  guarda(true); return { g: fuoriG, guarda, conta: () => K.map(k => k.me.visible ? k.me.count : 0).concat(B.count) };
}

// two rows of houses, the second one taller, as if it stood on its hill: [x, z, turn, height, which palazzo]
export function corona({ lungo, cleared, parco, dentro, vicino }) {
  const F = [], r = i => (i * 0.61803) % 1; let n = 0;
  for (let s = 6; s < lungo; s += isMobile ? 21 : 18) for (const sd of [-1, 1]) {
    if (!cleared(s, sd) || sd > 0 && s < 215) continue; const pk = parco(s);
    for (const [d0, k] of pk ? [[113, 0.95], [142, 1.25]] : [[49, 0.86], [79, 1.12]]) { n++; const d = d0 + 9 * r(n), q = s + 7 * r(n * 3 + 1), p = worldAt(q, sd * d); if (vicino(p.x, p.z) < d0 - 3 || dentro(p.x, p.z) || F.some(o => Math.hypot(o[0] - p.x, o[1] - p.z) < 19)) continue; pathAt(q, tp); F.push([p.x, p.z, Math.atan2(Math.sin(tp.h) * sd, Math.cos(tp.h) * sd) + (r(n * 7) - 0.5) * 0.3, k * (0.92 + 0.22 * r(n * 5)), n % 6]); } }
  return F;
}
