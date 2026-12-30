// The traffic of the city: cars and taxis on the low avenue, slower than the karts, one lane at a time, some of them changing lane with the indicator on. Where each
// one is met is written down here, so that there is always a way through. Whoever shaves past them is paid; whoever runs into them is slowed down and pushed aside.
import * as THREE from 'three';
import { worldAt, pathAt, roadY, clamp, lerp, sstep, scene } from './core.js';
import { flotta, TINTE } from './auto_citta.js';

const VIA = 1712, FINE = 2720, K = 1.36, RHO = 0.42, LUNGA = 4.3, LARGA = 2.42; // where they set off; their size; how fast they are, against the kart; how near is a crash
// m: where the kart catches it; u: its lane; va: the lane it moves to when the kart is q metres behind it
const AUTO = [{ m: 2146, u: 7, c: 0 }, { m: 2190, u: 0, taxi: 1, va: 7, q: 33 }, { m: 2234, u: -7, c: 3 }, { m: 2272, u: 7, c: 5 }, { m: 2278, u: 0, c: 2, va: -7, q: 60 }, { m: 2322, u: -7, taxi: 1, va: 0, q: 34 }, { m: 2364, u: 0, c: 6, va: 7, q: 31 }, { m: 2406, u: -7, c: 1 }, { m: 2412, u: 0, taxi: 1 }, { m: 2452, u: 7, c: 7, va: 0, q: 35 }, { m: 2492, u: -7, c: 4 }, { m: 2498, u: 7, taxi: 1 }];
let F = null, L = null, on = false; const A = AUTO.map((a, i) => ({ ...a, i, s: 0, x: a.u, v: 0, urto: 0, freno: 0, passata: false, toccata: -9, y: 0, vy: 0, giro: 0, via: 0 })), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(0, 0, 0, 'YXZ'), W = new THREE.Vector3(), S = new THREE.Vector3(K, K, K), tp = {}; let fila = 0;
// the light each one throws on the wet road: red behind, white in front
const luceM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -8, vertexShader: 'attribute vec3 color; varying vec2 vU; varying vec3 vC; void main(){ vU=uv; vC=color; gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.); }', fragmentShader: 'varying vec2 vU; varying vec3 vC; void main(){ vec2 p=vU*2.-1.; float d=max(0.,1.-dot(p,p)); gl_FragColor=vec4(vC*d*d,1.); }' });
const luceG = (() => { const p = [], u = [], c = [], ix = [], q = (x, z, w, l, col) => { const o = p.length / 3; for (const [a, b] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { p.push(x + a * w, 0.04, z + b * l); u.push((a + 1) / 2, (b + 1) / 2); c.push(...col); } ix.push(o, o + 2, o + 1, o, o + 3, o + 2); }; for (const s of [-1, 1]) { q(s * 0.75, -4.6, 1.15, 3.4, [0.50, 0.025, 0.015]); q(s * 0.7, 7.6, 1.5, 5.6, [0.46, 0.42, 0.34]); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(u, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.setIndex(ix); return g; })();

// f: sounds and points (game.js); forte: the kart is golden, and what it hits flies away
export function trafficoTick(dt, T, st, attivo, corre, forte, f) { const qui = attivo && st.s > VIA && st.s < FINE; if (!qui) { if (on) { on = false; F.m.visible = L.visible = false; } return; }
  if (!F) { F = flotta(AUTO.map(a => ({ c: TINTE[a.c || 0], taxi: a.taxi }))); L = new THREE.InstancedMesh(luceG, luceM, A.length); L.frustumCulled = false; L.renderOrder = 2; L.userData.keep = true; F.m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); L.instanceMatrix.setUsage(THREE.DynamicDrawUsage); F.k.setUsage(THREE.DynamicDrawUsage); scene.add(F.m, L); }
  if (!on) { on = true; fila = 0; F.m.visible = L.visible = true; for (const a of A) Object.assign(a, { s: a.m - RHO * (a.m - st.s), x: a.u, v: 15, urto: 0, freno: 0, passata: a.m < st.s, toccata: -9, y: 0, vy: 0, giro: 0, via: 0 }); }
  for (const a of A) { const d = a.s - st.s, bersaglio = a.va !== undefined && d < a.q ? a.va : a.u, x0 = a.x; // the lane is changed gently, with the indicator on from a little before
    a.v = lerp(a.v, a.via ? 6 : a.passata ? 15 : Math.max(9, RHO * st.v), 1 - Math.exp(-dt * 2.4)); a.s += a.v * dt; a.x += clamp((bersaglio - a.x) * 1.6, -4.2, 4.2) * dt; a.urto = Math.max(0, a.urto - dt * 1.4); a.freno = Math.max(0, a.freno - dt * 1.2);
    const freccia = a.va !== undefined && d < 74 && Math.abs(a.va - a.x) > 0.5 ? Math.sign(a.va - a.u) : 0, du = st.u - a.x, e = Math.sign(du) || 1, ds = a.s - st.s;
    if (corre && !a.via && st.hopY < 1.5 && !st.fly) { if (Math.abs(ds) < LUNGA && Math.abs(du) < LARGA) {
        if (forte) { a.via = e; a.vy = 10; a.toccata = T; f.lancia(); }
        else { if (T - a.toccata > 0.9) { fila = 0; f.urta(ds > LUNGA * 0.45, a.taxi); if (ds > LUNGA * 0.45) { a.v += 7; st.v = Math.min(st.v, Math.max(16, a.v * 0.95)); } } a.toccata = T; a.urto = 1; a.freno = 1; const lato = Math.abs(a.x + e * (LARGA + 0.6)) > 9.6 ? -e : e; if (ds > LUNGA * 0.45) st.v = Math.min(st.v, a.v + 3); st.u += lato * 9 * dt; st.uv = lato * Math.max(4, Math.abs(st.uv)); } }
      if (!a.passata && ds < 0) { a.passata = true; if (T - a.toccata > 1.2 && Math.abs(du) < 3.45 && st.v > a.v + 6) { fila++; f.sfiora(fila, a.taxi, e); } } }
    if (!a.passata && ds < -LUNGA) a.passata = true;
    if (a.via) { a.vy -= 20 * dt; a.y = Math.max(-30, a.y + a.vy * dt); a.x -= a.via * 13 * dt; a.giro += dt * 7; }
    const w = worldAt(a.s, a.x); pathAt(a.s, tp); const y = roadY(a.s), pe = Math.atan2(roadY(a.s + 2) - roadY(a.s - 2), 4), st2 = Math.atan2(a.x - x0, Math.max(0.05, a.v * dt)), visto = d < 300 && d > -60;
    E.set(-pe + a.giro * 0.6, tp.h + st2 * 0.8, a.urto * 0.10 * Math.sin(T * 22) + a.giro * a.via, 'YXZ'); M.compose(W.set(w.x, y + 0.02 + a.y + (a.giro ? 0.6 : 0), w.z), Q.setFromEuler(E), visto ? S : S.clone().set(0, 0, 0)); F.m.setMatrixAt(a.i, M); if (a.via) M.makeScale(0, 0, 0); L.setMatrixAt(a.i, M); F.k.setXYZ(a.i, a.taxi ? 1 : 0, Math.max(a.freno, 0.35 * sstep(40, 12, Math.abs(d - 10))), freccia); }
  F.m.instanceMatrix.needsUpdate = L.instanceMatrix.needsUpdate = F.k.needsUpdate = true; }

// the rivals steer round them: the side nearer to where they were going, if nobody else is there
export function trafficoVerso(s, tu) { if (!on) return null; for (const a of A) { const d = a.s - s; if (a.via || d < -6 || d > 36 || Math.abs(a.x - tu) > 3.7) continue; const libero = u => Math.abs(u) < 9.3 && !A.some(b => b !== a && !b.via && Math.abs(b.s - a.s) < 13 && Math.abs(b.x - u) < 3.5); const p = [a.x + 4.4, a.x - 4.4].filter(libero).sort((x, y) => Math.abs(x - tu) - Math.abs(y - tu)); return p.length ? p[0] : clamp(tu + (tu >= a.x ? 1 : -1) * 4, -9, 9); } return null; }
