// The ravines without a road (forme.js: balzi): the kart leaps from the edge onto the first block and bounces from one to the next, up to
// the other side. Whoever lands beside a block goes down, touches the bottom and is thrown up again, slower: nobody ever gets stuck.
// On the volcano they are blocks of basalt standing in the lava, among basalt columns, falls of lava and stone cockatiels. All drawn in code.
import * as THREE from 'three';
import { balzoDi, balziFra, chasmK, roadY, worldAt, pathAt, heightAt, lerp, clamp, sstep, rng, vnoise, isMobile, GFX, rumoreU } from './core.js';
import { NOISE, timeU, inst, M4, V3 } from './strade.js';
import { pietra, lagoM, cadeM, fuocoM, griglia, calaPietra } from './cuore.js';
import { semeDi } from './lesto.js';
import { rompi } from './colate.js';

const PI = Math.PI, LOW = GFX === 'risparmio', LAVA_GIU = 8.5;
// how one bounces on each kind of thing: k, max = how high a leap of d metres goes (k * d, never above max); cima = how long it lingers at the top (2 = a
// plain throw); sosta = metres while the kart sinks in before it leaves again, affonda = how deep; v = the speeds, slowest and fastest; tuffo = how deep
// one falls beside it, cade = in how many metres. A new kind without its own line gets the first one
export const MODO = { blocchi: { k: 0.112, max: 4.6, cima: 2, sosta: 0, affonda: 0, v: [27, 41], tuffo: 6.6, cade: 8 }, nuvole: { k: 0.17, max: 8.6, cima: 2.35, sosta: 11, affonda: 1.0, v: [27, 31], tuffo: 8, cade: 15 } };
export const modo = z => MODO[z.tipo] ||= MODO.blocchi;
// ---------- the leap ----------
const alto = (d, m) => Math.min(m.max, m.k * d), gobba = (x, n) => 1 - Math.pow(Math.abs(2 * x - 1), n), pende = (x, n) => -2 * n * Math.sign(2 * x - 1) * Math.pow(Math.abs(2 * x - 1), n - 1);
const arco = (n0, n1, s, m) => { const a = n0.s + (n0.p ? m.sosta : 0); if (s < a) return n0.h - m.affonda * Math.sin(PI * clamp((s - n0.s) / m.sosta, 0, 1)); const x = clamp((s - a) / (n1.s - a), 0, 1); return lerp(n0.h, n1.h, x) + alto(n1.s - a, m) * gobba(x, m.cima); };
// for the rivals: always on the blocks
export function balzoAlto(s) { const z = balzoDi(s, 5); if (!z) return null; const A = MODO[z.tipo]?.alto; if (A) return A(s, z); const N = z.nodi; for (let i = 1; i < N.length; i++) if (s < N[i].s) return s < N[0].s ? 0 : arco(N[i - 1], N[i], s, modo(z)); return 0; }
export const balzoPasso = (s, v) => { const z = balzoDi(s, 4); return z ? clamp(v, 27, modo(z).v[1]) : v; };
export function balzoVerso(s, u) { const z = balzoDi(s, 30); if (!z) return null; const V = MODO[z.tipo]?.verso; if (V) return V(s, u); const f = z.file.find(f => f.s > s - 1); if (!f) return null; let m = f.p[0]; for (const p of f.p) if (Math.abs(p.u - u) < Math.abs(m.u - u)) m = p; const l = m.w / 2 - 1.4; return clamp(u, m.u - l, m.u + l); }
// st: the player. true while it is leaping. sopra(p): it bounces on a block, sotto(z): it has touched the bottom, fine(q): on the road again
export function balza(dt, st, { via, sopra, sotto, fine }) {
  let q = st.bz; const z = balzoDi(st.s, 2), C = z && MODO[z.tipo]?.corri; if (C) return C(dt, st, z); // one that is not crossed by bouncing (the cableway: fune.js)
  if (!q) { if (!z || st.s > z.b - 4) return false; const N = z.nodi, m = modo(z); let i = 1; while (i < N.length - 1 && N[i].s < st.s + 9) i++; q = st.bz = { z, m, i, s0: st.s, h0: st.hopY + st.rampY, s1: N[i].s, h1: N[i].h, A: alto(N[i].s - st.s, m), giu: false, posa: 0, bene: 0, male: 0 }; st.rampY = 0; st.air = true; st.tricked = false; via(q); }
  const N = q.z.nodi, m = q.m, verso = (i, h, k = 1) => { while (i < N.length - 1 && N[i].s < st.s + 13) i++; const n = N[i]; q.i = i; q.s0 = st.s; q.h0 = h; q.s1 = n.s; q.h1 = n.h; q.A = k * alto(n.s - st.s, m) + Math.max(0, n.h - h) * 0.42; };
  if (q.posa) { const x = (st.s - q.s0) / m.sosta; if (x >= 1) { const c = q.posa; q.posa = 0; verso(q.i + 1, q.h0, c > 1 ? 1.22 : 1); } else { st.v = Math.max(m.v[0], lerp(st.v, m.v[0], 1 - Math.exp(-dt * 5))); st.hopY = q.h0 - m.affonda * Math.sin(PI * x); st.hopV = -m.affonda * PI * Math.cos(PI * x) / m.sosta * st.v; return true; } } // soft things: it sinks in, then it is lifted
  else if (st.s >= q.s1) {
    if (q.giu) { q.giu = false; const i = q.i + 1; verso(Math.min(i, N.length - 1), q.h1); sotto(q.z); }
    else if (q.i === N.length - 1) { st.bz = null; st.hopY = 0; st.hopV = 0; fine(q); return true; }
    else { const n = N[q.i], p = n.p.find(p => Math.abs(st.u - p.u) < p.w / 2 + 0.9);
      if (p) { const centro = Math.abs(st.u - p.u) < 1.9; p.k = 1; p.t = 0; p.v = st.v; q.bene++; sopra(p, q, centro); st.tricked = false; if (m.sosta) { q.posa = centro ? 2 : 1; q.s0 = st.s; q.h0 = n.h; return true; } verso(q.i + 1, n.h); }
      else { q.male++; q.giu = true; q.s0 = st.s; q.h0 = n.h; q.s1 = st.s + m.cade; q.h1 = -m.tuffo; q.A = 0.9; } } }
  st.v = m.v[1] > 40 ? clamp(st.v, m.v[0], q.male && q.h1 > q.h0 ? 34 : m.v[1]) : Math.max(m.v[0], st.v > m.v[1] ? lerp(st.v, m.v[1], 1 - Math.exp(-dt * 3)) : st.v);
  // in the air one is drawn a little towards the nearest block: nobody falls in for the width of a wheel, whoever is really off does
  if (!q.giu && N[q.i].p?.length) { let e = 1e9, d = 0; for (const p of N[q.i].p) { const k = Math.abs(st.u - p.u) - (p.w / 2 - 0.3); if (k < e) { e = k; d = Math.sign(p.u - st.u); } } if (e > 0 && e < 3.4) st.u += d * Math.min(e, 5.5 * dt); }
  const L = Math.max(0.5, q.s1 - q.s0), x = clamp((st.s - q.s0) / L, 0, 1); st.hopY = Math.max(-m.tuffo, lerp(q.h0, q.h1, x) + q.A * gobba(x, m.cima)); st.hopV = ((q.h1 - q.h0) / L + q.A * pende(x, m.cima) / L) * st.v; return true;
}

// ---------- the blocks of the volcano ----------
// a carved block: square, bevelled, with a groove under the edge; below it goes rough and hot, down into the lava. Its top is at y = 0
const bloccoG = {}; const blocco = w => bloccoG[w] ||= (() => { const n = 5, P = [[0, 0, 0.1, 0], [0.5, 0, 0.1, 0], [0.93, 0, 0.12, 0], [0.985, -0.10, 0.15, 0.1], [1, -0.34, 0.15, 0.1], [1, -1.25, 0.06, 0.1], [0.93, -1.36, 0.8, 0.1], [0.93, -1.78, 0.9, 0.1], [0.99, -1.9, 0.05, 0.15], [0.98, -3.6, 0.08, 0.35], [1.0, -5.4, 0.26, 0.7], [1.05, -7.2, 0.8, 1], [1.16, -9.6, 1.8, 1]];
  return griglia(36, P.length - 1, (a, v, i, j) => { const t = a * 2 * PI, c = Math.cos(t), s = Math.sin(t), q = Math.pow(Math.pow(Math.abs(c), 2 * n) + Math.pow(Math.abs(s), 2 * n), -1 / (2 * n)), [r, y, l, k] = P[j], d = j > 7 ? 1 + 0.045 * vnoise(c * 3 + w, y * 0.7 + s * 3) * (j - 6) : 1; return [c * q * r * w / 2 * d, y, s * q * r * Math.min(w, 10.5) / 2 * d, l, k]; }, true); })();
// what is carved on it: a frame and the head of a cockatiel in its circle; it lights up when a kart lands
const segnoT = (() => { let t = null; return () => t ||= (() => { const N = 256, c = document.createElement('canvas'); c.width = c.height = N; const g = c.getContext('2d'); g.fillStyle = '#000'; g.fillRect(0, 0, N, N); g.translate(N / 2, N / 2); g.strokeStyle = g.fillStyle = '#fff'; g.lineCap = g.lineJoin = 'round';
  g.lineWidth = 7; g.beginPath(); g.roundRect(-108, -108, 216, 216, 26); g.stroke(); g.lineWidth = 3; g.beginPath(); g.roundRect(-94, -94, 188, 188, 18); g.stroke(); for (const [x, y] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { g.beginPath(); g.arc(x * 78, y * 78, 6, 0, 7); g.fill(); }
  g.lineWidth = 6; g.beginPath(); g.arc(0, 0, 66, 0, 7); g.stroke();
  g.beginPath(); g.ellipse(0, 14, 34, 36, 0, 0, 7); g.fill(); for (const [a, l] of [[-0.62, 40], [-0.28, 52], [0.06, 56], [0.40, 46]]) { g.save(); g.translate(0, -14); g.rotate(a); g.beginPath(); g.moveTo(-7, 0); g.quadraticCurveTo(-9, -l * 0.6, 3, -l); g.quadraticCurveTo(10, -l * 0.5, 7, 0); g.fill(); g.restore(); }
  g.fillStyle = '#000'; for (const x of [-15, 15]) { g.beginPath(); g.arc(x, 6, 5.5, 0, 7); g.fill(); g.beginPath(); g.arc(x * 1.35, 24, 7.5, 0, 7); g.fill(); } g.beginPath(); g.moveTo(-8, 14); g.quadraticCurveTo(0, 8, 8, 14); g.quadraticCurveTo(5, 30, 0, 34); g.quadraticCurveTo(-5, 30, -8, 14); g.fill();
  const x = new THREE.CanvasTexture(c); x.anisotropy = 4; return x; })(); })();
const segnoM = () => new THREE.ShaderMaterial({ fog: true, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, uniforms: Object.assign(THREE.UniformsUtils.merge([THREE.UniformsLib.fog, { uK: { value: 0 } }]), { tS: { value: segnoT() }, tNz: rumoreU, uT: timeU }), vertexShader: 'varying vec2 vU; varying vec3 vP;\n#include <fog_pars_vertex>\nvoid main(){ vU=uv; vP=(modelMatrix*vec4(position,1.)).xyz; vec4 mvPosition=modelViewMatrix*vec4(position,1.); gl_Position=projectionMatrix*mvPosition;\n#include <fog_vertex>\n}',
  fragmentShader: 'uniform sampler2D tS; uniform float uK,uT; varying vec2 vU; varying vec3 vP;\n#include <fog_pars_fragment>\n' + NOISE + `void main(){ float m=texture2D(tS,vU).r, n=vn(vP.xz*.9)*.6+vn(vP.xz*3.7)*.4, g=smoothstep(.25,.75,n); vec3 st=vec3(.23,.17,.18)*(.62+.75*n); float lu=(.62+.20*sin(uT*2.2+vP.x*.2))*(.55+.45*g)+uK*1.6; vec3 c=mix(st,mix(vec3(1.,.30,.04),vec3(1.,.80,.40),min(1.,uK+.25*g)),m*min(1.,lu)); c+=vec3(1.,.34,.06)*uK*.35;
    gl_FragColor=vec4(c,1.);\n#include <colorspace_fragment>\n#include <fog_fragment>\n}` });
const piatto = new THREE.PlaneGeometry(1, 1).rotateX(-PI / 2);
const prismaG = griglia(6, 4, (a, v) => { const t = a * 2 * PI, r = v < 0.02 ? 0 : v < 0.3 ? 0.9 : 1, y = [1, 1, 0.985, 0.5, 0][Math.round(v * 4)]; return [Math.cos(t) * r, y, Math.sin(t) * r, 0, 0]; }, true).toNonIndexed(); prismaG.computeVertexNormals(); { const P = prismaG.attributes.position, d = new Float32Array(P.count * 2); for (let i = 0; i < P.count; i++) { d[i * 2] = 0.04 + 0.95 * Math.pow(1 - P.getY(i), 3); d[i * 2 + 1] = 0.7 * Math.pow(1 - P.getY(i), 1.5); } prismaG.setAttribute('dat', new THREE.BufferAttribute(d, 2)); }
let pM = null, pM2 = null; const vivi = []; // the blocks now in the scene
// a spout of lava that rises and falls by itself
const gettoM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { uT: timeU, tNz: rumoreU }, vertexShader: 'uniform float uT; attribute float seme; varying vec2 vU; varying float vK; void main(){ vU=uv; float f=fract(uT*.27+seme), k=smoothstep(0.,.16,f)*smoothstep(.62,.34,f); vK=k; vec3 p=position; p.y*=.12+.88*k; gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.); }',
  fragmentShader: 'uniform float uT; varying vec2 vU; varying float vK;\n' + NOISE + 'void main(){ float x=vU.x*2.-1.,y=vU.y; float n=vn(vec2(x*3.,y*3.-uT*2.4))*.6+vn(vec2(x*8.,y*7.-uT*4.2))*.4, w=.30+.55*y*y; float m=smoothstep(w,w-.26,abs(x)+(n-.5)*.7)*smoothstep(1.,.72,y+(n-.5)*.5)*smoothstep(.02,.2,vK); vec3 c=mix(vec3(.9,.16,.01),vec3(1.,.72,.24),smoothstep(.30,.95,n+.30*(1.-abs(x)*2.))); gl_FragColor=vec4(c*1.15,m);\n#include <colorspace_fragment>\n}' });
const fogli = (L, l, h, mat) => { const p = [], uv = [], se = [], ix = []; L.forEach(([x, y, z], i) => { for (let k = 0; k < 2; k++) { const a = k * PI / 2 + 0.6 + i, c = Math.cos(a) * l, s = Math.sin(a) * l, b = p.length / 3; p.push(x - c, y, z - s, x + c, y, z + s, x + c, y + h, z + s, x - c, y + h, z - s); uv.push(0, 0, 1, 0, 1, 1, 0, 1); se.push(...Array(4).fill((i * 0.41 + 0.13) % 1 + (mat === fuocoM ? i * 3.1 : 0))); ix.push(b, b + 1, b + 2, b, b + 2, b + 3); } }); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setAttribute('seme', new THREE.Float32BufferAttribute(se, 1)); g.setIndex(ix); g.computeBoundingSphere(); const m = new THREE.Mesh(g, mat); m.renderOrder = 4; return m; };

function* burrone(grp, z, S0) {
  const dentro = s => s >= S0 && s < S0 + 160, r = rng(z.a * 7 + S0), t = {}; pM ||= pietra(true, { base: 2.5, crepe: 0.75, prismi: 0 }); pM2 ||= pietra(true, { base: 2.1, crepe: 0.8, prismi: 0 });
  // the lava on the bottom
  { const p = [], ix = [], U = [48, 24, 0, -24, -48], da = Math.max(S0, z.a - 3), a = Math.min(S0 + 160, z.b + 3); let n = 0; if (a > da) { for (let s = da; ; s = Math.min(a, s + 8)) { for (const u of U) { const w = worldAt(s, u); p.push(w.x, roadY(s) - LAVA_GIU + 0.05, w.z); } if (n++) for (let j = 0; j < 4; j++) { const b = (n - 2) * 5 + j; ix.push(b, b + 5, b + 1, b + 1, b + 5, b + 6); } if (s >= a) break; }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); const m = new THREE.Mesh(g, lagoM); lagoM.side = THREE.DoubleSide; grp.add(m); } }
  // the blocks
  for (const f of z.file) if (dentro(f.s)) for (const p of f.p) { const w = worldAt(f.s, p.u), g = new THREE.Group(), l = Math.min(p.w, 10.5); pathAt(f.s, t); g.position.set(w.x, roadY(f.s) + f.h, w.z); g.rotation.y = t.h; const m = new THREE.Mesh(blocco(p.w), pM); m.userData.keep = true; const d = new THREE.Mesh(piatto, segnoM()); d.userData.keep = true; d.scale.set(p.w * 0.94, 1, l * 0.94); d.position.y = 0.03; d.rotation.y = PI; d.scale.x *= 1; g.add(m, d); grp.add(g); p.k = 0; vivi.push({ p, g, d, grp, y: g.position.y, f: r() * 6 }); } yield;
  // columns of basalt: under the two edges of the road, and standing in the lava on both sides
  const ms = [], col = (s, u, R, su, giu = LAVA_GIU + 3) => { const w = worldAt(s, u); ms.push(M4(w.x, roadY(s) - giu, w.z, 0, r() * 6.28, 0, R, giu + su, R)); };
  for (const [e, k] of [[z.a, -1], [z.b, 1]]) if (dentro(e)) for (let u = -30; u <= 30; u += 2.5) for (const d of [0.6, 2.9]) { const a = Math.abs(u); col(e + k * d + (r() - 0.5) * 0.7, u + (r() - 0.5) * 0.8, 1.55 + r() * 0.25, a < 11.5 ? -0.10 : a < 15 ? 0.1 + r() * 0.5 : (d > 1 ? 0.8 : -0.8) + r() * 2.2 + (a - 15) * 0.10); }
  for (let i = 0; i < (isMobile ? 20 : 30); i++) { const s = z.a + 6 + r() * (z.b - z.a - 12), sd = r() < 0.5 ? -1 : 1, u = sd * (15.5 + Math.pow(r(), 1.3) * 26); if (!dentro(s)) { r(); continue; } const h = -4 + r() * 5 + (Math.abs(u) - 15) * 0.42 * r(), n = 2 + r() * 3 | 0; for (let k = 0; k < n; k++) col(s + (r() - 0.5) * 4.2, u + (r() - 0.5) * 4.2, 1.1 + r() * 0.9, h - k * 1.3); }
  if (ms.length) { const q = inst(prismaG, pM2, ms); q.userData.keep = true; grp.add(q); } yield;
  // falls of lava from under the far edge, beside the road, and spouts on the sides
  { const L = []; for (const [s, us, w, k] of [[z.b - 0.9, [15.5, -16.5], 5.5, 1], [z.a + 0.9, [21, -20], 4.5, -1]]) if (dentro(s)) for (const u of us) { const g = new THREE.PlaneGeometry(2, 1, 6, 5), P = g.attributes.position, V = g.attributes.uv; pathAt(s, t); for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = 0.5 - P.getY(i), q = worldAt(s - k * (0.5 + 1.5 * Math.sqrt(y)), u + x * w / 2 * (1 + 0.2 * y)); V.setXY(i, x, y * LAVA_GIU + 6); P.setXYZ(i, q.x, roadY(s) + 0.4 - y * (LAVA_GIU + 0.6), q.z); } g.computeBoundingSphere(); const m = new THREE.Mesh(g, cadeM); m.renderOrder = 3; grp.add(m); }
    for (let i = 0; i < z.file.length - 1; i++) { const s = (z.file[i].s + z.file[i + 1].s) / 2, u = (i & 1 ? -1 : 1) * (13.4 + 2 * r()); if (dentro(s)) { const w = worldAt(s, u); L.push([w.x, roadY(s) - LAVA_GIU, w.z]); } } if (L.length) { const m = fogli(L, 2.6, 13, gettoM); m.frustumCulled = false; grp.add(m); } }
  // at the entrance and at the exit two pillars, each with its stone cockatiel and its fire
  for (const [s, k] of [[z.a - 5, -1], [z.b + 6, 1]]) if (dentro(s)) { const F = [], pl = [], st = []; pathAt(s, t); for (const sd of [-1, 1]) { const w = worldAt(s, sd * 14.2), y = roadY(s) - 0.4; for (const [x, zz, h] of [[0, 0, 4.2], [1.5, 1.2, 2.6], [-1.4, 1.3, 2.0], [1.1, -1.5, 1.7], [-1.3, -1.2, 3.0]]) pl.push(M4(w.x + x, y - 1.5, w.z + zz, 0, sd + x, 0, 1.25, h + 1.5, 1.25)); st.push(M4(w.x, y + 4.1, w.z, 0, t.h + PI - sd * 0.5, 0, 5.4, 5.4, 5.4)); const f = worldAt(s - 2.4, sd * 13.2); pl.push(M4(f.x, y - 1, f.z, 0, 0.4, 0, 0.75, 2.6, 0.75)); F.push([f.x, y + 1.5, f.z]); }
    const q = inst(prismaG, pM2, pl); q.userData.keep = true; grp.add(q); const G = calaPietra(); if (G && k < 0) { if (!G.attributes.dat) { const P = G.attributes.position, d = new Float32Array(P.count * 2); for (let i = 0; i < P.count; i++) { d[i * 2] = 0.9 * Math.exp(-P.getY(i) * 2.2) + 0.25; d[i * 2 + 1] = 0.25; } G.setAttribute('dat', new THREE.BufferAttribute(d, 2)); } const c = inst(G, pM2, st); c.userData.keep = true; grp.add(c); } grp.add(fogli(F, 0.9, 2.6, fuocoM)); }
}
// what the road builder asks for: everything of the ravines that falls in this stretch of road, and the millet above the blocks
export function* balzi(grp, items, S0, millet) {
  for (const z of balziFra(S0 - 8, S0 + 168)) { if (z.tipo === 'blocchi') yield* burrone(grp, z, S0); else yield* ALTRI[z.tipo](grp, z, S0, vivi, items);
  const N = z.nodi, m = modo(z), metti = (a, b, s, u) => { if (s < S0 || s >= S0 + 160) return; const h = arco(a, b, s, m) + 1.1, g = millet(), w = worldAt(s, u); g.position.set(w.x, roadY(s) + h, w.z); grp.add(g); items.push({ kind: 'millet', m: g, s, u, air: h }); }, scelto = n => n.p ? n.p.find(p => p.oro) || n.p[0] : { u: 0 };
  if (m.sosta) { for (let i = 1; i < N.length; i++) { const a = N[i - 1], b = N[i], d = b.p && b.p.some(p => p.oro); for (const x of d ? [0.34, 0.50, 0.66, 0.82] : [0.5]) metti(a, b, lerp(a.s, b.s, x), lerp(scelto(a).u, scelto(b).u, sstep(0.05, 0.8, x))); } } // the millet shows the way to the smaller one, which pays more
  else for (let i = 1; i < N.length - 1; i += 2) { const a = N[i], b = N[i + 1]; metti(a, b, (a.s + b.s) / 2, b.p ? (a.p[0].u + b.p[0].u) / 2 : a.p[0].u); } }
}
export const ALTRI = {};
// the blocks give way under the wheels, and they are never quite still. Those of the volcano flash and go to pieces: the kart takes some of them along; a new one comes up out of the lava when nobody looks
const SP = new THREE.Vector3(), VE = new THREE.Vector3();
function frantuma(q, p, dt) { if (!q.rotto) { if (p.k > 0 && p.t > 0.07 && !p.fatto) { p.fatto = 1; q.rotto = 0.001; q.g.visible = false; const h = q.g.rotation.y, v = Math.max(p.v || 34, 30); rompi(SP.set(q.g.position.x, q.y - 0.9, q.g.position.z), VE.set(Math.sin(h) * v, 0, Math.cos(h) * v), { n: 12, k: 1.6, r: p.w * 0.36, giu: q.y - LAVA_GIU, forza: 1.7, su: 0.6, avanti: 0.25, pietra: 1 }); } return 0; } q.rotto += dt; if (q.rotto < 1.5) return 0; q.g.visible = true; const k = clamp((q.rotto - 1.5) / 1.1, 0, 1); if (k >= 1) { q.rotto = 0; p.fatto = 0; } return -9 * (1 - k) * (1 - k); }
export function balziTick(dt, T) { for (let i = vivi.length - 1; i >= 0; i--) { const q = vivi[i]; if (!q.grp.parent) { vivi.splice(i, 1); continue; } const p = q.p; if (p.k > 0) { p.t += dt; p.k = Math.max(0, p.k - dt * 0.9); } const g = p.k > 0 ? -1.05 * Math.exp(-p.t * 3.2) * Math.sin(Math.min(PI * 0.5, p.t * 16)) * Math.cos(p.t * 9) : 0; q.g.position.y = q.y + g + (q.d ? frantuma(q, p, dt) : 0) + 0.16 * Math.sin(T * 1.1 + q.f); if (q.d) q.d.material.uniforms.uK.value = p.k; q.vola?.(T, p); } }
semeDi(98, segnoM);
