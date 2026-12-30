// The dolphins of the coast course. In the lagoon a pod waits for the karts: three swim ahead, leaping one after the other, and whoever stays behind
// one of them for a moment is carried along and gets a push; then the others leap across the road, from both sides, over the heads. Further along
// the shore small pods show themselves out at sea. The model is art/blender/costa/delfino.py, the way it bends and swims is code.
import * as THREE from 'three';
import { scene, worldAt, pathAt, roadY, shoreU, wadeK, clamp, lerp, sstep, isMobile, GFX } from './core.js';
import { timeU } from './strade.js'; import { sbuffo } from './balene.js'; import { splash } from './acqua.js'; import { bagnaSchermo } from './gocce.js'; import { semplifica } from './leggero.js';

const PI = Math.PI, V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), LOW = GFX === 'risparmio';
const DA = 1536, A = 1872; // the metres of the lagoon where they play
let G = null, chiesta = null, M = null, W = null; /* M: those near the road; W: the pods out at sea, small and far, with a light geometry */ const b64 = (s, T) => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new T(u.buffer); };
export const delfiniLoad = () => chiesta ||= import('./modelli/delfino.js').then(({ default: d }) => { const p = b64(d.p, Int16Array), n = b64(d.n, Int8Array), c = b64(d.c, Uint8Array), N = p.length / 3, P = new Float32Array(N * 3), Q = new Float32Array(N * 3), K = new Float32Array(N * 3); for (let i = 0; i < N; i++) for (let k = 0; k < 3; k++) { P[i * 3 + k] = p[i * 3 + k] / d.k; Q[i * 3 + k] = n[i * 4 + k] / 127; K[i * 3 + k] = Math.pow(c[i * 4 + k] / 255, 2.2); }
  G = new THREE.BufferGeometry(); for (const [k, a] of [['position', P], ['normal', Q], ['color', K]]) G.setAttribute(k, new THREE.BufferAttribute(a, 3)); G.setIndex(new THREE.BufferAttribute(b64(d.i, Uint16Array), 1)); }).catch(e => { console.error('delfini', e); chiesta = null; });
// wet skin; the body bends along the leap and the tail beats up and down
const pelle = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.24, metalness: 0, envMapIntensity: 1.35 }); pelle.onBeforeCompile = sh => { sh.uniforms.uT = timeU;
  const piega = 'float z_=position.z, c_=aB.x, t_=smoothstep(.35,-1.6,z_), o_=sin(uT*aB.z+aB.y+z_*2.1)*aB.w; float dy_=-c_*z_*z_+o_*t_*t_, sl_=-2.*c_*z_+o_*t_*1.1*-1.;';
  sh.vertexShader = 'uniform float uT; attribute vec4 aB;\n' + sh.vertexShader.replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\n' + piega + ' objectNormal=normalize(vec3(objectNormal.x,objectNormal.y,objectNormal.z-sl_*objectNormal.y));').replace('#include <begin_vertex>', '#include <begin_vertex>\n transformed.y+=dy_;'); }; pelle.customProgramCacheKey = () => 'delfino';
// three that go with you, six that cross, two pods out at sea
const NC = 3, NS = 9, NL = LOW ? 4 : 8, N = NC + NS + NL, D = Array.from({ length: N }, (_, i) => ({ i, ph: i * 1.7, s: 0, u: 0, on: false, aria: false, giro: 0 }));
// where they leap across: the metre, from which side, how high; close together, so that they make an arch
const SALTI = [[1632, 1, 5.6], [1642, -1, 6.2], [1652, 1, 5.8], [1716, -1, 5.8], [1726, 1, 6.6], [1736, -1, 6.0], [1806, 1, 7.4], [1808, -1, 6.6], [1818, 1, 6.2]], DUR = 1.75;
const m4 = new THREE.Matrix4(), q4 = new THREE.Quaternion(), e4 = new THREE.Euler(0, 0, 0, 'YXZ'), P = V3(), S = V3(), tp = {};
const posa = (d, x, y, z, yaw, pitch, roll, k, curva, batte, forza) => { const m = d.i < NC + NS ? M : W, i = m.count++; e4.set(-pitch, yaw, roll); m.setMatrixAt(i, m4.compose(P.set(x, y, z), q4.setFromEuler(e4), S.set(k, k, k))); m.geometry.attributes.aB.setXYZW(i, curva, d.ph, batte, forza); };
const via = d => { d.on = false; };
let dentro = false, dietro = 0, riposo = 0, canta = 0;
function acqua(d, x, z, k, suoni, vicino) { sbuffo(x, -0.1, z, 2.3 + 1.1 * k, 0.70 + 0.25 * k, 1.9); if (vicino) { splash({ x, z }, 0.35 * k); suoni.tuffo(k * 0.7); } }
export function delfiniTick(dt, T, st, attivo, suoni) {
  if (!attivo) { if (M) M.visible = W.visible = false; dentro = false; return; } if (!G) { delfiniLoad(); return; }
  if (!M) { [M, W] = [[G.clone(), NC + NS], [semplifica(G, 0.16).clone(), NL]].map(([g, n], j) => { const m = new THREE.InstancedMesh(g, pelle, n), b = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4); b.setUsage(THREE.DynamicDrawUsage); g.setAttribute('aB', b); m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); m.frustumCulled = false; m.castShadow = !isMobile && !j; m.visible = false; scene.add(m); return m; }); for (const d of D) via(d); }
  M.count = W.count = 0;
  const s0 = st.s, v0 = Math.max(16, st.v || 0), qui = s0 > DA - 90 && s0 < A + 60; riposo -= dt; canta -= dt;
  // ---- the three ahead ----
  if (qui && !dentro) { dentro = true; dietro = 0; for (let i = 0; i < NC; i++) { const d = D[i]; d.on = true; d.s = s0 + 62 + i * 9; d.v = v0; d.u = [15, -16, 14][i]; d.t = -0.35 * i; d.aria = false; d.giro = 0; d.meta = i; } } else if (!qui && dentro) { dentro = false; for (let i = 0; i < NC; i++) via(D[i]); }
  if (dentro) { const esce = sstep(A - 30, A + 40, s0), entra = sstep(DA - 80, DA + 10, s0); let segue = false;
    for (let i = 0; i < NC; i++) { const d = D[i], avanti = [19, 25, 33][i] + 3 * Math.sin(T * 0.6 + i * 2), P0 = 1.95, aria = 1.12; d.v += ((v0 + (s0 + avanti - d.s) * 1.1) - d.v) * (1 - Math.exp(-dt * 3)); d.s += Math.max(6, d.v) * dt; d.t += dt; const giro = Math.floor(d.t / P0), ph = d.t - giro * P0;
      const meta = [6.4, -6.8, 0][(i + Math.floor((s0 - DA) / 118)) % 3 < 0 ? 0 : (i + Math.max(0, Math.floor((s0 - DA) / 118))) % 3] + 1.6 * Math.sin(T * 0.7 + i * 2.1), u1 = lerp(lerp([17, -18, 15][i], meta, entra), [30, -30, 26][i], esce), u0 = d.u; d.u = lerp(d.u, u1, 1 - Math.exp(-dt * 1.7)); // now and then they change places
      const w = worldAt(d.s, d.u); pathAt(d.s, tp); const k = 1.85, H = 3.1, yaw = tp.h + Math.atan2((d.u - u0) / Math.max(dt, 1e-3), Math.max(d.v, 8)) * 0.8; let y, pit, cu, ro = 0;
      if (d.t > 0 && ph < aria) { const x = ph / aria; y = 4 * H * x * (1 - x) - 0.55; pit = Math.atan2(4 * H * (1 - 2 * x) / aria, 13); cu = 0.10; if (d.giro > 0) ro = 2 * PI * sstep(0.12, 0.88, x) * (d.u > st.u ? -1 : 1); if (!d.aria) { d.aria = true; acqua(d, w.x, w.z, 0.8, suoni, true); } }
      else { if (d.aria) { d.aria = false; d.giro = Math.max(0, d.giro - 1); acqua(d, w.x, w.z, 0.9, suoni, true); } const x = (ph - aria) / (P0 - aria); y = -0.62 - 0.22 * Math.sin(PI * clamp(x, 0, 1)); pit = lerp(-0.35, 0.35, clamp(x, 0, 1)); cu = 0.02; }
      posa(d, w.x, y, w.z, yaw, pit, ro, k, cu, 11, d.aria ? 0.10 : 0.17); if (Math.abs(st.u - d.u) < 2.7 && d.s - s0 < 50 && d.s > s0 && !st.air && s0 > DA + 20) { segue = true; d.scelto = true; } else d.scelto = false; }
    dietro = segue && riposo <= 0 ? dietro + dt : Math.max(0, dietro - dt * 2); if (dietro > 0.85) { dietro = 0; riposo = 2.6; for (let i = 0; i < NC; i++) if (D[i].scelto) D[i].giro = 2; suoni.insieme(); } if (canta <= 0) { canta = 1.6 + Math.random() * 1.8; suoni.fischia(0.6); } }
  // ---- those that cross, over the heads ----
  SALTI.forEach(([sm, lato, H], i) => { const d = D[NC + i], da = sm - s0; if (!d.on) { if (da > 6 && da < v0 * DUR * 0.52 + 17 && s0 > DA - 60) { d.on = true; d.t = 0; d.f = 0; } else return; } d.t += dt; const x = d.t / DUR; if (x > 1.1 || da < -90) { via(d); return; }
    const L = 17.5, u = lerp(-L, L, x) * lato, ds = lerp(-2, 5, x), y = 4 * (H + 1.0) * x * (1 - x) - 1.0, vy = 4 * (H + 1) * (1 - 2 * x) / DUR, w = worldAt(sm + ds, u), h = pathAt(sm, tp).h + lato * PI / 2 - lato * 0.2; posa(d, w.x, y, w.z, h, Math.atan2(vy, 2 * L / DUR) * 0.95, 0.25 * lato * Math.sin(PI * x), 2.15, 0.11, 9, 0.09);
    if (x > 0.04 && d.f < 1) { d.f = 1; acqua(d, w.x, w.z, 1.1, suoni, Math.abs(da) < 70); } if (x > 0.5 && d.f < 2) { d.f = 2; if (i % 3 === 1) suoni.fischia(1); } if (x > 0.92 && d.f < 3) { d.f = 3; acqua(d, w.x, w.z, 1.3, suoni, Math.abs(da) < 70); if (Math.abs(da) < 22 && i % 3 === 0) bagnaSchermo(0.30); } });
  // ---- out at sea ----
  for (let p = 0; p < NL / 4; p++) { const B = D[NC + NS + p * 4]; if (!B.on || B.s < s0 - 40 || B.s > s0 + 520) { const s = s0 + 190 + 110 * p + Math.random() * 120; if (!B.on || B.s < s0 - 40) { const ok = roadY(s) < 24 && !(s > DA - 160 && s < A + 60); for (let k = 0; k < 4; k++) { const d = D[NC + NS + p * 4 + k]; if (!ok) { via(d); d.s = s; d.on = k === 0; d.muto = true; continue; } d.on = true; d.muto = false; d.s = s + k * 4.5; d.u = shoreU(s, 1) + 20 + p * 16 + (k % 2) * 5 + Math.random() * 3; d.t = -k * 0.42 - Math.random() * 0.2; d.P = 2.5; d.aria = false; } } }
    for (let k = 0; k < 4; k++) { const d = D[NC + NS + p * 4 + k]; if (!d.on || d.muto) continue; d.s += 10 * dt; d.t += dt; const ph = d.t - Math.floor(d.t / d.P) * d.P, x = ph / 1.3, w = worldAt(d.s, d.u); pathAt(d.s, tp); if (d.t > 0 && x < 1) { if (!d.aria) { d.aria = true; sbuffo(w.x, 0, w.z, 2.4, 0.8, 1.6); } posa(d, w.x, 4 * 3.0 * x * (1 - x) - 0.6, w.z, tp.h, Math.atan2(12 * (1 - 2 * x) / 1.3, 10), 0, 2.1, 0.10, 9, 0.09); } else { if (d.aria) { d.aria = false; sbuffo(w.x, 0, w.z, 2.8, 0.9, 1.8); } posa(d, w.x, -0.75, w.z, tp.h, 0, 0, 2.1, 0, 9, 0.12); } } }
  for (const m of [M, W]) { m.visible = m.count > 0; if (m.visible) { m.instanceMatrix.needsUpdate = true; m.geometry.attributes.aB.needsUpdate = true; } } }
