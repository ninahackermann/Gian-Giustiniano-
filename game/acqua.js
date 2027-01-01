// Driving through the sea: spray from the wheels, the wake behind the karts, the buoys that mark the lane.
import * as THREE from 'three';
import { scene, pathAt, pathK, wadeK, roadY, clamp, lerp, isMobile, GFX } from './core.js';
import { waterU } from './world.js';

// ---------- spray: one cloud of soft drops, a single draw ----------
const N = GFX === 'risparmio' ? 20 : isMobile ? 30 : 90, FOLLA = N / 90, /* (few drops, and small: big ones one on top of the other were the heaviest thing of the lagoons) */ P = new Float32Array(N * 3), S = new Float32Array(N), A = new Float32Array(N), V = new Float32Array(N * 3), L = new Float32Array(N), M = new Float32Array(N).fill(1), Z = new Float32Array(N);
const c = document.createElement('canvas'); c.width = c.height = 128; { const g = c.getContext('2d'); let q = 11; const r = () => (q = (q * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 24; i++) { const a = r() * 6.28, d = r() * 28, x = 64 + Math.cos(a) * d, y = 64 + Math.sin(a) * d, R = 8 + r() * 20, k = g.createRadialGradient(x, y, 0, x, y, R); k.addColorStop(0, 'rgba(255,255,255,.26)'); k.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = k; g.fillRect(0, 0, 128, 128); }
  for (let i = 0; i < 90; i++) { const a = r() * 6.28, d = Math.pow(r(), 0.6) * 54, R = 0.7 + r() * 2.1; g.fillStyle = `rgba(255,255,255,${0.45 + r() * 0.5})`; g.beginPath(); g.arc(64 + Math.cos(a) * d, 64 + Math.sin(a) * d, R, 0, 7); g.fill(); } }
const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(P, 3)); geo.setAttribute('aS', new THREE.BufferAttribute(S, 1)); geo.setAttribute('aA', new THREE.BufferAttribute(A, 1));
const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { t: { value: new THREE.CanvasTexture(c) }, h: { value: 900 }, col: { value: new THREE.Color(1, 1, 1) } },
  vertexShader: 'attribute float aS,aA; uniform float h; varying float vA,vR; void main(){ vA=aA; vR=position.x*3.+position.z*5.; vec4 mv=modelViewMatrix*vec4(position,1.); gl_Position=projectionMatrix*mv; gl_PointSize=min(h*.085,aS*h*.87/max(.5,-mv.z)); }',
  fragmentShader: 'uniform sampler2D t; uniform vec3 col; varying float vA,vR; void main(){ vec2 q=gl_PointCoord-.5; float s=sin(vR),k=cos(vR); q=vec2(k*q.x-s*q.y,s*q.x+k*q.y); if(length(q)>.5) discard; vec4 x=texture2D(t,q+.5); gl_FragColor=vec4(col,x.a*vA);\n#include <colorspace_fragment>\n}' });
const pts = new THREE.Points(geo, mat); pts.frustumCulled = false; pts.renderOrder = 4; pts.visible = false; scene.add(pts);
let head = 0;
function drop(x, y, z, vx, vy, vz, size, life) { const i = head; head = (head + 1) % N; P[i * 3] = x; P[i * 3 + 1] = y; P[i * 3 + 2] = z; V[i * 3] = vx; V[i * 3 + 1] = vy; V[i * 3 + 2] = vz; Z[i] = size; L[i] = M[i] = life; }
const rn = () => Math.random() - 0.5;
export function splash(p, k = 1, dir = null, v = 0) { for (let i = 0, n = Math.round(34 * k * Math.max(0.4, FOLLA)); i < n; i++) { const a = Math.random() * 6.28, q = 1.5 + Math.random() * 3.5; drop(p.x + rn() * 2, 0.1, p.z + rn() * 2, Math.cos(a) * q + (dir ? dir.x * v * 0.45 : 0), 2.5 + Math.random() * 4.5 * k, Math.sin(a) * q + (dir ? dir.z * v * 0.45 : 0), 0.9 + Math.random() * 1.3, 0.55 + Math.random() * 0.5); } }
// one kart: x,z where it is, (fx,fz) where it goes
let lato = 0; function spray(x, z, fx, fz, v, side, n) { const q = clamp(v / 36, 0, 1.3); for (let i = 0; i < n; i++) { const sd = lato++ & 1 ? 1 : -1, back = Math.random() < 0.65 ? -1.1 : 1.1, lx = fz * sd, lz = -fx * sd, w = 1.0, out = (1.6 + Math.random() * 3.2 + Math.max(0, side * sd) * 4) * q;
  drop(x + lx * w + fx * back, 0.02 + Math.random() * 0.15, z + lz * w + fz * back, lx * out + fx * v * 0.42 + rn(), (1.7 + Math.random() * 2.6) * q, lz * out + fz * v * 0.42 + rn(), (0.4 + Math.random() * 0.7) * (0.6 + 0.4 * q), 0.26 + Math.random() * 0.3); } }

const T = {}, prev = { x: 0, z: 0 }; let was = 0, acc = 0, dx = 0, dz = 1;
// me: {x,y,z}, st: the player, bots: the others. Returns how much the player is in the water (0..1)
export function acquaTick(dt, me, st, bots, h) { const k = wadeK(st.s) > 0.5 && !st.air && !st.glide && me.y < 0.25 ? 1 : 0, any = wadeK(st.s) > 0 || wadeK(st.s + 60) > 0 || wadeK(st.s - 40) > 0;
  mat.uniforms.h.value = h; { const mx = me.x - prev.x, mz = me.z - prev.z, n = Math.hypot(mx, mz); if (n > 0.02 && n < 8) { const e = 1 - Math.exp(-dt * 14); dx = lerp(dx, mx / n, e); dz = lerp(dz, mz / n, e); const m = Math.hypot(dx, dz) || 1; dx /= m; dz /= m; } prev.x = me.x; prev.z = me.z; }
  waterU.uCar.value[0].set(me.x, me.z, dx, dz); waterU.uCb.value = pathK(st.s); waterU.uCw.value[0] = lerp(waterU.uCw.value[0], k * clamp(st.v / 22, 0, 1), 1 - Math.exp(-dt * (k ? 7 : 3)));
  if (k && !was) splash(me, 1, { x: dx, z: dz }, st.v); else if (!k && was && !st.air) splash(me, 0.4, { x: dx, z: dz }, st.v); was = k;
  acc += dt * (isMobile ? 30 : 60); const go = acc >= 1; if (go) acc %= 1;
  if (k && go && st.v > 4) spray(me.x, me.z, dx, dz, st.v, st.drift ? -(st.dDir || 0) : -(st.steer || 0), isMobile ? 2 : 4);
  let j = 1; for (const b of bots) { if (j > 2) break; if (!b.on || Math.abs(b.s - st.s) > 60 || wadeK(b.s) < 0.5 || b.mesh.position.y > 0.3) continue; pathAt(b.s, T); const sx = Math.sin(T.h), sz = Math.cos(T.h), p = b.mesh.position; waterU.uCar.value[j].set(p.x, p.z, sx, sz); waterU.uCw.value[j++] = clamp(b.v / 22, 0, 1); if (go) spray(p.x, p.z, sx, sz, b.v, 0, isMobile ? 1 : 2); }
  for (; j < 3; j++) waterU.uCw.value[j] = 0;
  let live = 0; for (let i = 0; i < N; i++) { if (L[i] <= 0) { A[i] = 0; continue; } live++; L[i] -= dt; const t = clamp(L[i] / M[i], 0, 1); V[i * 3 + 1] -= 9.5 * dt; const dr = 1 - 1.7 * dt; V[i * 3] *= dr; V[i * 3 + 2] *= dr; for (let a = 0; a < 3; a++) P[i * 3 + a] += V[i * 3 + a] * dt; if (P[i * 3 + 1] < -0.1) { L[i] = Math.min(L[i], 0.05); } A[i] = Math.min(1, t * 1.8) * 0.62; S[i] = Z[i] * (0.65 + 1.1 * (1 - t)); }
  pts.visible = live > 0; if (live) geo.attributes.position.needsUpdate = geo.attributes.aS.needsUpdate = geo.attributes.aA.needsUpdate = true;
  return k; }
