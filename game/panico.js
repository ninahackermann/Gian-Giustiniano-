// An ear of foxtail millet (panico), full of tiny seeds: the mother carries it in her beak and the chicks eat it. It hangs, swings and lies down by itself: four knots
// held together like a string that is a little stiff, and the whole ear bends along the curve that passes through them. The seeds go one by one, the stalk stays.
import * as THREE from 'three';
import { clamp, isMobile, rng } from './core.js';
import { conLuce } from './calopsite.js';

const P2 = Math.PI * 2, V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export const LUNGA = 2.65; const GAMBO = 0.13; // its length; how much of it is bare stalk
// uC: the curve · uSu: a direction that is never along it · uX: how much has come out of the wing, how much has been eaten
const PIEGA = `attribute vec4 aD; attribute vec2 aK; uniform vec3 uC0; uniform vec3 uC1; uniform vec3 uC2; uniform vec3 uC3; uniform vec3 uSu; uniform vec2 uX; varying vec3 vQ;
vec3 cur(float t){ float s = 1.0 - t; return s*s*s*uC0 + 3.0*s*s*t*uC1 + 3.0*s*t*t*uC2 + t*t*t*uC3; }
vec3 dir(float t){ float s = 1.0 - t; return normalize(3.0*s*s*(uC1-uC0) + 6.0*s*t*(uC2-uC1) + 3.0*t*t*(uC3-uC2)); }\n`;
// aD = place along the ear, side, side, when it is eaten (2 = never); aK = the size of the seed (0 = it is not a seed), 1 = the body under the seeds. A seed is a small square that always
// looks at the eye and is lit like a ball: a thousand of them cost less than one chick
const CORPO = `float vi = step(aD.x, uX.x) * (aK.y > 0.5 ? 1.0 - smoothstep(aD.w - 0.30, aD.w + 0.06, uX.y) : step(uX.y, aD.w)); vec3 tT = dir(aD.x), tN = normalize(cross(tT, uSu)), tB = cross(tN, tT); mat3 tM = mat3(tN, tT, tB);`,
  PUNTO = 'vec3 transformed = cur(aD.x) + tM * (vec3(aD.y, 0.0, aD.z) + position * (aK.x > 0.0 ? 0.0 : vi)); vQ = vec3(position.xy, aK.x > 0.0 ? 1.0 : 0.0);',
  FACCIA = `#include <project_vertex>
  if (aK.x > 0.0) { vec2 ax = (modelViewMatrix * vec4(tT, 0.0)).xy; ax = normalize(ax + vec2(1e-4, 2e-4)); mvPosition.xyz += vec3(ax * position.y * 1.22 + vec2(-ax.y, ax.x) * position.x, 0.0) * aK.x * vi; mvPosition.z += aK.x * vi * 0.4; gl_Position = projectionMatrix * mvPosition; vQ.xy = ax * position.y + vec2(-ax.y, ax.x) * position.x; }`;
let G = null, M = null, Mo = null;
function forma() { if (G) return G; const r = rng(17), p = [], n = [], c = [], d = [], k = [], ix = [], col = h => new THREE.Color(h).toArray(), SEMI = ['#d8b06a', '#c99c52', '#e3c283', '#b98a42', '#dcb873'].map(col), PELO = col('#d8b878'), VERDE = [col('#8d9a58'), col('#b7a468')];
  const metti = (P, N, C, D, K) => { p.push(...P); n.push(...N); c.push(...C); d.push(...D); k.push(...K); };
  const seme = (t, x, z, R, C, quando) => { const b = p.length / 3; for (const [u, v] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) metti([u, v, 0], [0, 0, 1], C, [t, x, z, quando], [R, 0]); ix.push(b, b + 1, b + 2, b, b + 2, b + 3); };
  const grosso = x => 0.205 * Math.pow(Math.sin(Math.PI * Math.pow(clamp(0.05 + 0.95 * x, 0, 1), 0.70)), 0.60) + 0.012, FILE = isMobile ? 29 : 31;
  // little bunches all round the stalk, each one a knob of tiny seeds: smaller and smaller towards the tip
  for (let j = 0; j < FILE; j++) { const x = j / (FILE - 1), R = grosso(x), m = Math.max(3, Math.round(R * 38)), t0 = GAMBO + (1 - GAMBO) * (0.01 + 0.98 * x); for (let i = 0; i < m; i++) { const a = i / m * P2 + j * 2.4 + 0.3 * r(), K = (0.060 + 0.022 * r()) * (1 - 0.35 * x), cx = Math.cos(a) * R * 0.74, cz = Math.sin(a) * R * 0.74, q0 = 0.05 + 0.80 * (0.70 * r() + 0.30 * (1 - x)), n1 = isMobile ? 13 : 14, to = SEMI[r() * 5 | 0];
      for (let q = 0; q < n1; q++) { const h = 1 - 2 * (q + 0.5) / n1, f = q * 2.4 + j + i, w = Math.sqrt(1 - h * h), dx = w * Math.cos(f), dz = w * Math.sin(f), o = (dx * Math.cos(a) + dz * Math.sin(a)), al = SEMI[r() * 5 | 0], lu = r(), C = to.map((v, z) => (v * 0.6 + al[z] * 0.4) * (0.50 + 0.40 * clamp(o * 0.6 + 0.6, 0, 1) + 0.16 * lu)); if (o < -0.45) continue; seme(clamp(t0 + h * K * 1.15 / LUNGA, 0, 1), cx + dx * K, cz + dz * K, (0.0245 + 0.0055 * r()) * (1 - 0.2 * x), C, q0 + 0.12 * r()); } } }
  // the body under the seeds: it is what makes the ear solid. It wastes away as they are eaten
  { const L = 8, N = 34, b = p.length / 3, B = col('#a58a5a'); for (let j = 0; j <= N; j++) { const x = j / N, R = grosso(x) * 0.80 * (j % 2 ? 1 : 0.88), t = GAMBO + (1 - GAMBO) * (0.01 + 0.98 * x), w = 0.10 + 0.74 * (0.5 + 0.30 * (1 - x) + 0.20 * Math.sin(j * 1.9)); for (let i = 0; i < L; i++) { const a = i / L * P2 + (j % 2) * 0.39, l = 0.62 + 0.30 * r(); metti([Math.cos(a) * R, 0, Math.sin(a) * R], [Math.cos(a), 0, Math.sin(a)], B.map(v => v * l), [t, 0, 0, w], [0, 1]); } } for (let j = 0; j < N; j++) for (let i = 0; i < L; i++) { const a = b + j * L + i, e = b + j * L + (i + 1) % L; ix.push(a, a + L, e, e, a + L, e + L); } }
  // the stalk, which stays when the seeds have gone
  const L = 5, N = 26; { const b = p.length / 3; for (let j = 0; j <= N; j++) { const t = j / N, R = 0.042 * (1 - 0.62 * t) * (1 + 0.22 * (j % 2) * (t > GAMBO ? 1 : 0)); for (let i = 0; i < L; i++) { const a = i / L * P2, l = 0.75 + 0.25 * Math.sin(j * 2.1 + i); metti([Math.cos(a) * R, 0, Math.sin(a) * R], [Math.cos(a), 0, Math.sin(a)], VERDE[t < GAMBO ? 0 : 1].map(v => v * l), [t, 0, 0, 2], [0, 0]); } } for (let j = 0; j < N; j++) for (let i = 0; i < L; i++) { const a = b + j * L + i, e = b + j * L + (i + 1) % L; ix.push(a, a + L, e, e, a + L, e + L); } }
  // thin golden bristles between the seeds
  for (let i = 0; i < (isMobile ? 170 : 260); i++) { const x = r(), t = GAMBO + (1 - GAMBO) * x, a = r() * P2, R = grosso(x), b = p.length / 3, l = 0.10 + 0.07 * r(), w = 0.0045, ca = Math.cos(a), sa = Math.sin(a), q = 0.6 + 0.5 * r(), D = [t, ca * R * 0.9, sa * R * 0.9, 0.12 + 0.8 * r()]; for (const [u, v] of [[-w, 0], [w, 0], [0, 1]]) metti([ca * v * l - sa * u, v * l * q, sa * v * l + ca * u], [ca, 0.3, sa], PELO, D, [0, 0]); ix.push(b, b + 1, b + 2); }
  G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); G.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); G.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); G.setAttribute('aD', new THREE.Float32BufferAttribute(d, 4)); G.setAttribute('aK', new THREE.Float32BufferAttribute(k, 2)); G.setIndex(ix); return G; }
const U = { uC0: { value: V() }, uC1: { value: V(0, 1, 0) }, uC2: { value: V(0, 2, 0) }, uC3: { value: V(0, 3, 0) }, uSu: { value: V(0, 0, 1) }, uX: { value: new THREE.Vector2(0, 0) } };
export const panicoM = () => M ||= (() => { const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.62, side: THREE.DoubleSide }); m.onBeforeCompile = sh => { Object.assign(sh.uniforms, U); sh.vertexShader = PIEGA + sh.vertexShader.replace('#include <beginnormal_vertex>', `${CORPO}\n vec3 objectNormal = tM * normal;`).replace('#include <begin_vertex>', PUNTO).replace('#include <project_vertex>', FACCIA);
  sh.fragmentShader = 'varying vec3 vQ;\n' + sh.fragmentShader.replace('#include <clipping_planes_fragment>', 'float rq = dot(vQ.xy, vQ.xy); if (vQ.z > 0.5 && rq > 1.0) discard;\n#include <clipping_planes_fragment>').replace('#include <normal_fragment_maps>', 'if (vQ.z > 0.5) { normal = vec3(vQ.xy, sqrt(max(0.0, 1.0 - rq))); diffuseColor.rgb *= 1.0 - 0.42 * rq * rq; }')
    .replace('#include <opaque_fragment>', `outgoingLight += diffuseColor.rgb * 0.12;\n#include <opaque_fragment>`); conLuce(sh); }; m.customProgramCacheKey = () => 'panico'; return m; })();
const ombraP = () => Mo ||= (() => { const m = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide }); m.onBeforeCompile = sh => { Object.assign(sh.uniforms, U); sh.vertexShader = PIEGA + sh.vertexShader.replace('#include <begin_vertex>', `${CORPO}\n ${PUNTO}`).replace('#include <project_vertex>', FACCIA); }; m.customProgramCacheKey = () => 'panico-ombra'; return m; })();

// letto(x, z): the height of the bed it lies on. tieni: where the beak holds it (null = let go)
export function spiga(par, letto) {
  const m = new THREE.Mesh(forma(), panicoM()); m.customDepthMaterial = ombraP(); m.castShadow = true; m.receiveShadow = true; m.frustumCulled = false; m.userData.keep = m.userData.vivo = true; par.add(m);
  // crumbs: the seeds that jump away when somebody pecks
  const B = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.034, 0), new THREE.MeshStandardMaterial({ color: 0xe3ab45, roughness: 0.6 }), 26); B.frustumCulled = false; B.userData.keep = true; B.castShadow = false; par.add(B); const br = Array.from({ length: 26 }, () => ({ p: V(), v: V(), t: 9 })), M4 = new THREE.Matrix4(), Z = new THREE.Matrix4().makeScale(0, 0, 0); for (let i = 0; i < 26; i++) B.setMatrixAt(i, Z); B.visible = false; let ib = 0;
  const N = [V(), V(), V(), V()], Q = N.map(() => V()), T = LUNGA / 3, a = V(), b = V(), su = V(0, 0, 1);
  const S = { m, N, Q, tieni: null, fuori: 0, mangiata: 0, vista: false, fermo: false, // (fermo: somebody else is moving the knots)
    // it begins at the beak, hanging
    nasce(p, d) { N.forEach((q, i) => { q.copy(p).addScaledVector(d, T * i); Q[i].copy(q); }); S.vista = m.visible = true; S.mangiata = 0; S.fuori = 0; },
    via() { S.vista = B.visible = false; S.tieni = null; S.fermo = false; S.mangiata = S.fuori = 0; U.uX.value.set(0, 0); }, // (nothing of it is seen, but it stays among the things to draw: its surface is ready before the start)
    // a point along the ear: 0 the stalk, 1 the tip
    punto(t, o) { const s = 1 - t; return o.set(0, 0, 0).addScaledVector(U.uC0.value, s * s * s).addScaledVector(U.uC1.value, 3 * s * s * t).addScaledVector(U.uC2.value, 3 * s * t * t).addScaledVector(U.uC3.value, t * t * t); },
    becca(t, k = 2) { B.visible = true; S.punto(t, a); for (let i = 0; i < k; i++) { const q = br[ib = (ib + 1) % 26]; q.t = 0; q.p.copy(a).add(b.set((Math.random() - 0.5) * 0.2, 0.18, (Math.random() - 0.5) * 0.2)); q.v.set((Math.random() - 0.5) * 2.2, 1.4 + Math.random() * 1.3, (Math.random() - 0.5) * 2.2); } },
    tick(dt) { if (!S.vista) return; dt = Math.min(dt, 0.033);
      for (let i = 0; i < 4; i++) { if (!i && S.tieni) { Q[0].copy(N[0]); N[0].copy(S.tieni); continue; } const p = N[i], q = Q[i], terra = p.y < letto(p.x, p.z) + 0.24, f = Math.exp(-dt * (terra ? 9 : 1.1)); a.copy(p).sub(q).multiplyScalar(f); q.copy(p); p.add(a); p.y -= 13 * dt * dt; }
      for (let k = 0; k < 9; k++) { const lega = (i, j, l, w) => { a.copy(N[j]).sub(N[i]); const d = a.length() || 1, e = (d - l) / d * w, fi = !i && S.tieni ? 0 : 0.5, fj = 1 - fi; N[i].addScaledVector(a, e * fi); N[j].addScaledVector(a, -e * fj); }; for (let i = 0; i < 3; i++) lega(i, i + 1, T, 1); for (let i = 0; i < 2; i++) { a.copy(N[i + 2]).sub(N[i]); if (a.length() < T * 1.93) lega(i, i + 2, T * 1.93, 0.30); } /* (stiff: it bows, it does not fold) */
        for (let i = S.tieni ? 1 : 0; i < 4; i++) { const y = letto(N[i].x, N[i].z) + (i ? i === 3 ? 0.10 : 0.21 : 0.13); if (N[i].y < y) N[i].y = y; } }
      S.mostra(dt); },
    // the curve through the knots, and the crumbs
    mostra(dt) { if (!S.vista) return; const [p0, p1, p2, p3] = N; U.uC0.value.copy(p0); U.uC3.value.copy(p3); U.uC1.value.set(0, 0, 0).addScaledVector(p0, -5 / 6).addScaledVector(p1, 3).addScaledVector(p2, -1.5).addScaledVector(p3, 1 / 3); U.uC2.value.set(0, 0, 0).addScaledVector(p0, 1 / 3).addScaledVector(p1, -1.5).addScaledVector(p2, 3).addScaledVector(p3, -5 / 6);
      a.copy(p1).sub(p0); b.copy(p3).sub(p1); a.cross(b); if (a.length() > 0.12) { a.normalize(); if (a.dot(su) < 0) a.negate(); su.lerp(a, 0.2).normalize(); } else { b.copy(p3).sub(p0).normalize(); su.addScaledVector(b, -su.dot(b)).normalize(); } U.uSu.value.copy(su); const m = S.mangiata; U.uX.value.set(S.fuori * 1.05, m > 0 ? 0.10 + 0.62 * m + 0.32 * m ** 6 : 0); /* (so that it goes evenly: the last seeds with the last notes) */
      if (B.visible) { let vivi = 0; br.forEach((q, i) => { if (q.t > 1.6) { B.setMatrixAt(i, Z); return; } vivi++; q.t += dt; q.v.y -= 9 * dt; q.p.addScaledVector(q.v, dt); const y = letto(q.p.x, q.p.z) + 0.05; if (q.p.y < y) { q.p.y = y; q.v.y *= -0.35; q.v.x *= 0.5; q.v.z *= 0.5; } const k = clamp((1.6 - q.t) * 4, 0, 1); M4.makeScale(k, k, k).setPosition(q.p); B.setMatrixAt(i, M4); }); B.instanceMatrix.needsUpdate = true; if (!vivi) B.visible = false; } } };
  return S; }
