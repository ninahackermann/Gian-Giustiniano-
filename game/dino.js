// The dinosaurs that move on the Origini course: the giant that walks across the road (you pass under its belly), the tyrannosaur that chases the karts
// along the edge, the one that stands in the ravine and lends its back as a bridge, the family of triceratops out for a walk, the small feathered ones.
// Models: art/blender/dinosauri.py. Every design is original.
import * as THREE from 'three';
import { vnoise, fossoK, worldAt, pathAt, roadY, heightAt, groundAt, sstep, clamp, lerp, rng, isMobile, bordo, BURR, FONDO } from './core.js';
import { build, materialOf } from './modelli.js';
import { V3, tex, timeU, NOISE } from './strade.js';
import { ruvido, vesti } from './tempo.js';
import { semeDi } from './lesto.js';

export const IDS3 = 'gigante ponte rex trice compi radici radici_b masso masso_b'.split(' ');
const tp = {}, hAt = s => { pathAt(s, tp); return tp.h; }, SU = V3(0, 1, 0), QU = Math.PI / 2;
const PASSA = [[2662, 1], [3046, -1]], REX = [2700, BURR[0] - 13], TRICE = [[2962, -5.2, 1.55], [2978, 4.4, 1.7], [2990, 0.4, 0.85], [2958, 21.8, 1.6], [2967, 20.4, 0.9]], PICCOLI = [[2560, 2632, 15], [3072, 3130, 9]];
let X = null, T = 0, OST = [];
// a moving part that belongs to another one follows it
const lega = (P, figlio, padre) => { P[figlio].position.sub(P[padre].position); P[padre].add(P[figlio]); };

export function dinoVia() { X = null; OST = []; }
export function dinoPosa(G, D) {
  X = { t: 0 }; OST = []; const r = rng(77);
  { const g = X.gig = vesti(build(D.gigante), 'squamone'), P = g.userData.parts; g.scale.setScalar(1.15); for (const l of ['ad', 'as', 'pd', 'ps']) { const c = P['coscia_' + l], k = P['stinco_' + l], av = l[0] === 'a', z = av ? 7 : -7, A = c.position, B = k.position; g.userData[l] = { x: B.x, z, hip: [A.z, A.y], L1: Math.hypot(B.z - A.z, B.y - A.y), L2: Math.hypot(z - B.z, B.y - 0.35), r1: Math.atan2(B.z - A.z, A.y - B.y), r2: Math.atan2(z - B.z, B.y - 0.35), dir: av ? -1 : 1, su: 0 }; } for (const l of ['ad', 'as', 'pd', 'ps']) lega(P, 'stinco_' + l, 'coscia_' + l); lega(P, 'mascella', 'testa'); lega(P, 'testa', 'collo'); lega(P, 'coda2', 'coda'); G.add(g); }
  { const g = X.ponte = vesti(build(D.ponte), 'squamone'), P = g.userData.parts, a = worldAt(BURR[0], 0).clone(), b = worldAt(BURR[1], 0).clone(), y0 = roadY(BURR[0]), y1 = roadY(BURR[1]), L = Math.hypot(b.x - a.x, b.z - a.z); lega(P, 'mascella', 'testa'); for (const l of 'ds') lega(P, 'palpebra_' + l, 'testa'); lega(P, 'testa', 'collo'); g.position.set(a.x, y0, a.z); g.rotation.set(-Math.atan2(y1 - y0, L), Math.atan2(b.x - a.x, b.z - a.z), 0, 'YXZ'); g.scale.z = Math.hypot(L, y1 - y0) / 64; G.add(g); }
  { const g = X.rex = vesti(build(D.rex), 'squame'), P = g.userData.parts; lega(P, 'mandibola', 'testa'); lega(P, 'coda2', 'coda'); for (const l of 'ds') lega(P, 'stinco_' + l, 'coscia_' + l); G.add(g); g.userData.s = REX[0]; }
  X.trice = TRICE.map(([s, u, k]) => { const g = vesti(build(D.trice), 'squame'); g.scale.setScalar(k); g.userData = { ...g.userData, s0: s, s, u, k, f: r() * 6, urto: 0 }; G.add(g); return g; });
  X.pic = PICCOLI.flatMap(([a, b, n]) => Array.from({ length: isMobile ? Math.ceil(n * 0.7) : n }, () => ({ a, b, s0: a + r() * (b - a), u0: (r() - 0.5) * 17, k: 1.15 + r() * 0.6, f: r() * 6, h: 0, y: 0, vy: 0 }))); X.pic.forEach(azzera);
  X.serie = D.compi.groups.map(gr => { const v = D.compi.piv[gr.part], m = new THREE.InstancedMesh(gr.geo, materialOf(gr.g), X.pic.length); m.userData = { keep: true, v: v ? V3(...v) : null, l: gr.part ? (gr.part.endsWith('d') ? 1 : -1) : 0 }; m.frustumCulled = false; m.castShadow = !isMobile; G.add(m); return m; });
}
const azzera = p => { p.s = p.s0; p.u = p.u0; p.vu = 0; p.vs = 0; p.y = p.vy = 0; p.via = 0; p.colpo = 0; p.dir = p.f; };

// two bones: puts the foot where it is wanted (dz forward, dy below the hip, in metres of the model)
function gamba(P, l, q, dz, dy) { const d = clamp(Math.hypot(dz, dy), Math.abs(q.L1 - q.L2) + 0.1, q.L1 + q.L2 - 0.02), th = Math.atan2(dz, dy), a = Math.acos(clamp((q.L1 * q.L1 + d * d - q.L2 * q.L2) / (2 * q.L1 * d), -1, 1)), t1 = th + q.dir * a, t2 = Math.atan2(d * Math.sin(th) - q.L1 * Math.sin(t1), d * Math.cos(th) - q.L1 * Math.cos(t1)), R = -(t1 - q.r1); P['coscia_' + l].rotation.x = R; P['stinco_' + l].rotation.x = -(t2 - q.r2) - R; }
const FASE = { ps: 0, as: 0.25, pd: 0.5, ad: 0.75 }, PASSO = 6.4;
function gigante(dt, s, corre, fai) {
  const g = X.gig, D = g.userData, i = PASSA.findIndex(([q]) => s < q + 45 && s > q - 330); g.visible = i >= 0; if (i < 0) { D.i = -1; return; }
  const [q, sd] = PASSA[i], k = 1.15, d = q - s; if (D.i !== i || d > 300) { D.i = i; D.uc = 23; D.x = 0; }
  const meta = clamp(d * 0.092, -6, 23), v = clamp((D.uc - meta) * 1.6, 0, 4.6) + (d < 260 ? 0.25 : 0); D.uc -= v * dt; D.x += v * dt / k; // it is halfway across when the kart arrives
  const h = hAt(q), ry = roadY(q), c = worldAt(q, sd * D.uc), P = D.parts, G0 = []; let su = 0;
  for (const l of ['ps', 'as', 'pd', 'ad']) { const L = D[l], p = (((D.x / PASSO + FASE[l]) % 1) + 1) % 1, a = 0.75 * PASSO / 2, fermo = p < 0.75, w = (p - 0.75) / 0.25, rel = fermo ? a - PASSO * p : -a + 2 * a * (w * w * (3 - 2 * w)), alz = fermo ? 0 : 1.7 * Math.sin(Math.PI * w), uf = D.uc - (L.z + rel) * k, sf = q + sd * L.x * k, y = heightAt(sf, sd * uf); su += y - ry; G0.push([l, L, L.z + rel, alz, y, sf, sd * uf, fermo]); if (fermo && !L.giu && corre && d > -20 && d < 150) fai.tonfo(d, V3(worldAt(sf, sd * uf).x, y, worldAt(sf, sd * uf).z)); L.giu = fermo; }
  const y0 = ry - 0.62 + 0.4 * Math.max(0, su / 4) + 0.10 * Math.sin(D.x / PASSO * 4 * Math.PI); D.y = D.y === undefined || Math.abs(D.y - y0) > 5 ? y0 : lerp(D.y, y0, 1 - Math.exp(-dt * 4));
  g.position.set(c.x, D.y, c.z); g.rotation.y = h - sd * QU; g.rotation.z = 0.012 * Math.sin(D.x / PASSO * 2 * Math.PI);
  for (const [l, L, z, alz, y, sf, uf, fermo] of G0) { gamba(P, l, L, z - L.hip[0], L.hip[1] - ((y - D.y) / k + 0.35 + alz)); if (Math.abs(uf) < 13) OST.push({ id: 'g' + l, s: sf, u: uf, r: 1.9, h: 9, tipo: 'gigante', molle: !fermo && alz > 1 }); }
  const w = sstep(90, 30, d); P.collo.rotation.set(-0.05 + 0.05 * Math.sin(T * 0.7) + 0.16 * w, 0.10 * Math.sin(T * 0.45), 0); P.testa.rotation.set(0.35 * w + 0.07 * Math.sin(T * 0.9), -sd * 0.55 * w + 0.12 * Math.sin(T * 0.6), 0); P.mascella.rotation.x = 0.05 + 0.10 * Math.max(0, Math.sin(T * 2.3)); P.coda.rotation.y = 0.14 * Math.sin(T * 0.8); P.coda2.rotation.y = 0.30 * Math.sin(T * 0.8 - 0.9);
}
function rex(dt, st, corre, fai) {
  const g = X.rex, D = g.userData, s = st.s, P = D.parts, d = D.s - s; g.visible = s > REX[0] - 330 && s < REX[1] + 60; if (!g.visible) { D.s = REX[0]; D.f = 0; D.v = 0; D.r1 = D.r2 = 0; return; }
  const parte = s > REX[0] - 40, fine = D.s >= REX[1] - 0.5, frena = sstep(0, 26, REX[1] - D.s), vv = parte && !fine ? clamp(st.v * (d < 6 ? 1.02 : 0.88), 15, 48) * (0.12 + 0.88 * frena) : 0; D.v = lerp(D.v || 0, vv, 1 - Math.exp(-dt * 5)); D.s = Math.min(REX[1], D.s + D.v * dt); D.f = (D.f || 0) + D.v * dt / 11 * 2 * Math.PI;
  if (corre && parte && !D.r1) { D.r1 = 1; fai.ruggito(); } if (corre && fine && !D.r2) { D.r2 = 1; D.t2 = 1.6; fai.ruggito(); } D.t2 = Math.max(0, (D.t2 || 0) - dt);
  const u = 19.2 - 1.2 * sstep(20, 0, Math.abs(d)), k = Math.min(1, D.v / 14), f = D.f, p = worldAt(D.s, u), rug = Math.max(sstep(0, 0.3, D.t2) * 1, parte && D.s < REX[0] + 22 ? 1 : 0), morso = k * Math.max(0, Math.sin(T * 5.2)), gira = clamp(Math.atan2(u - st.u, -d + 6), 0, 2.6) * sstep(60, 25, Math.abs(d));
  g.position.set(p.x, heightAt(D.s, u) - 0.12 - 0.25 * k + 0.42 * k * Math.abs(Math.sin(f)), p.z); g.rotation.set(0.10 * k - 0.05 * rug, hAt(D.s) - (1 - k) * 0.75, 0.05 * k * Math.sin(f), 'YXZ'); // when it stands, it is turned towards the road
  for (const [l, o] of [['d', 0], ['s', Math.PI]]) { const a = f + o; P['coscia_' + l].rotation.x = k * (-0.78 * Math.sin(a) - 0.12); P['stinco_' + l].rotation.x = k * (0.20 + 0.95 * Math.max(0, Math.cos(a))); if (k > 0.6 && Math.sin(a) > 0.97 && Math.abs(d) < 50 && corre) fai.zolle(g.position, 2); }
  P.testa.rotation.set(-0.12 * rug + 0.22 * morso + 0.05 * Math.sin(T * 2), -Math.min(0.95, gira) * 0.9, rug * 0.06 * Math.sin(T * 34)); P.mandibola.rotation.x = 0.06 + 0.42 * rug + 0.34 * morso; P.coda.rotation.set(-0.06 * k, 0.16 * Math.sin(f * 0.5 + T) * (0.5 + k * 0.5), 0); P.coda2.rotation.y = 0.26 * Math.sin(f * 0.5 + T - 0.8);
}
function ponte(st, dt, fai, corre) {
  const g = X.ponte, s = st.s, P = g.userData.parts; g.visible = s > BURR[0] - 460 && s < BURR[1] + 90; if (!g.visible) { X.detto = 0; return; }
  const su = s > BURR[0] - 6 && s < BURR[1] ? 1 : 0; X.peso = lerp(X.peso || 0, su, 1 - Math.exp(-dt * 3)); const batte = T % 4.3 < 0.16 || (T + 0.4) % 9.1 < 0.14 ? 1 : 0.001;
  P.collo.rotation.set(0.03 * Math.sin(T * 0.5), 0.05 * Math.sin(T * 0.37), 0.04 * Math.sin(T * 0.44)); const w = sstep(BURR[0] + 10, BURR[1] + 6, s); P.testa.rotation.set(0.06 * Math.sin(T * 0.6) + 0.10 * X.peso, 0.10 * Math.sin(T * 0.41) + 0.5 * w, 0.05 * Math.sin(T * 0.53)); P.mascella.rotation.x = 0; P.mascella.position.y ||= 0; P.mascella.rotation.x = -(0.03 + 0.10 * Math.max(0, Math.sin(T * 1.1)) + 0.16 * X.peso * Math.max(0, Math.sin(T * 3)));
  for (const l of 'ds') P['palpebra_' + l].scale.setScalar(batte); P.coda.rotation.set(0.05 * Math.sin(T * 0.7), 0.13 * Math.sin(T * 0.52), 0); if (corre && su && !X.detto) { X.detto = 1; fai.ponte(); }
}
function triceratopi(dt, s, corre) {
  for (const g of X.trice) { const D = g.userData, d = D.s - s; g.visible = D.s0 - s < 280 && d > -45; if (!g.visible) { D.s = D.s0; D.urto = 0; continue; } const v = 2.5 * (D.k < 1 ? 1.12 : 1) * (d < 230 ? 1 : 0); D.s += v * dt; D.f += v * dt / (1.5 * D.k * 0.36); D.urto = Math.max(0, D.urto - dt); const u = D.u + 0.8 * Math.sin(D.s * 0.07 + D.k * 9), p = worldAt(D.s, u), P = D.parts, k = 0.38, f = D.f, c = D.urto > 0 ? Math.sin(T * 22) * D.urto : 0;
    g.position.set(p.x, groundAt(D.s, u) + 0.03 + 0.05 * D.k * Math.abs(Math.sin(f)), p.z); g.rotation.set(0, hAt(D.s) + 0.05 * Math.cos(D.s * 0.07), 0.025 * Math.sin(f) + 0.06 * c, 'YXZ'); P.gamba_ad.rotation.x = k * Math.sin(f); P.gamba_ps.rotation.x = k * Math.sin(f + 0.5); P.gamba_as.rotation.x = -k * Math.sin(f); P.gamba_pd.rotation.x = -k * Math.sin(f + 0.5);
    const w = sstep(45, 15, d) * sstep(-8, 4, d); P.testa.rotation.set(0.07 * Math.sin(T * 1.1 + D.k * 7) - 0.35 * Math.max(0, D.urto - 0.3), 0.22 * Math.sin(T * 0.7 + D.k * 5) + (D.u < 0 ? 0.35 : -0.35) * w, 0.12 * c); P.coda.rotation.y = 0.28 * Math.sin(T * 1.7 + D.k); OST.push({ id: g, s: D.s, u, r: 1.25 * D.k, l: 2.3 * D.k, h: 3 * D.k, tipo: 'trice', ref: D }); }
}
const QQ = new THREE.Quaternion(), Q2 = new THREE.Quaternion(), EE = new THREE.Euler(0, 0, 0, 'YXZ'), M1 = new THREE.Matrix4(), M2 = new THREE.Matrix4(), PP = V3(), SS = V3(), UNO = V3(1, 1, 1), ORX = V3(1, 0, 0);
function piccoli(dt, st, bots, corre, fai) {
  const s = st.s, on = PICCOLI.some(([a, b]) => s > a - 300 && s < b + 90); if (!on) { for (const m of X.serie) m.visible = false; return; } let n = 0, q = 0; const alto = (st.hopY || 0) + (st.rampY || 0);
  X.pic.forEach(p => { const d = p.s - s, att = p.a - s < 300 && s < p.b + 90; if (!att || d > 280) { if (p.via || p.s !== p.s0) azzera(p); if (!att) return; }
    // they wander across the road, and when a kart comes they scatter
    if (corre && !p.via && d < 24 && d > -3) { p.via = Math.sign(p.u - st.u) || 1; if (Math.abs(p.u) > 8) p.via = Math.sign(p.u); } const fuga = p.via && Math.abs(p.u) < 21; p.dir += dt * (0.6 * Math.sin(T * 0.9 + p.f)); const vs = fuga ? 12 : p.via ? 0 : 3.4 * Math.cos(p.dir), vu = fuga ? p.via * 11 : p.via ? 0 : 3.4 * Math.sin(p.dir) - (Math.abs(p.u) > 8.5 ? Math.sign(p.u) * 4 : 0); p.vs = lerp(p.vs, vs, 1 - Math.exp(-dt * 6)); p.vu = lerp(p.vu, vu, 1 - Math.exp(-dt * 6)); p.s += p.vs * dt; p.u += p.vu * dt; if (!p.via) p.s = clamp(p.s, p.a - 6, p.b + 6);
    if (corre && !p.colpo && Math.abs(d) < 2.3 && Math.abs(p.u - st.u) < 1.6 && alto < 1.6) { p.colpo = 1; p.vy = 7.5; p.via = Math.sign(p.u - st.u) || 1; n++; } for (const b of bots) if (b.on && !p.colpo && Math.abs(p.s - b.s) < 2.2 && Math.abs(p.u - b.u) < 1.5) { p.colpo = 1; p.vy = 7; p.via = Math.sign(p.u - b.u) || 1; }
    p.vy -= 20 * dt; p.y = Math.max(0, p.y + p.vy * dt); const vedo = d > -14 && d < (isMobile ? 170 : 300), i = vedo ? q++ : 0; /* only those that can be seen from here are drawn */ if (!p.y) { p.vy = Math.max(0, p.vy); if (p.colpo && p.via && Math.abs(p.u) > 20) p.colpo = 0; } const v = Math.hypot(p.vs, p.vu); p.h += v * dt / 0.42; const w = worldAt(p.s, p.u), k = p.k, a = 0.85 * Math.min(1, v / 3), hh = hAt(p.s) + (v > 0.3 ? (p.gi = Math.atan2(p.vu, p.vs)) : p.gi || 0);
    if (!vedo) return; EE.set(p.y > 0.2 ? Math.sin(T * 16 + p.f) * 0.5 : 0.05, hh, 0.06 * Math.sin(p.h)); QQ.setFromEuler(EE); PP.set(w.x, groundAt(p.s, p.u) + p.y + 0.07 * Math.abs(Math.sin(p.h)) * Math.min(1, v / 3), w.z); M1.compose(PP, QQ, SS.setScalar(k));
    for (const m of X.serie) { const { v: q, l } = m.userData; if (!q) { m.setMatrixAt(i, M1); continue; } Q2.setFromAxisAngle(ORX, l * a * Math.sin(p.h)); m.setMatrixAt(i, M2.compose(q, Q2, UNO).premultiply(M1)); } });
  for (const m of X.serie) { m.visible = q > 0; m.count = q; if (q) m.instanceMatrix.needsUpdate = true; } if (n) fai.piccolo(n);
}
export function dinoTick(dt, st, bots, corre, fai) {
  if (!X) return; T += dt; OST = []; gigante(dt, st.s, corre, fai); rex(dt, st, corre, fai); ponte(st, dt, fai, corre); triceratopi(dt, st.s, corre); piccoli(dt, st, bots, corre, fai);
  X.t = Math.max(0, X.t - dt); const alto = (st.hopY || 0) + (st.rampY || 0); if (corre && !X.t) for (const o of OST) if (!o.molle && Math.abs(o.s - st.s) < (o.l || o.r) + 1.2 && Math.abs(o.u - st.u) < o.r + 0.85 && alto < o.h) { X.t = 0.9; const lato = Math.sign(st.u - o.u) || 1; if (o.ref) o.ref.urto = 1; fai.urto(o, lato); break; }
}
// for the rivals: the nearest lane clear of what walks on the road
const VIE = [-7.8, -5.2, -2.6, 0, 2.6, 5.2, 7.8];
export function schiva(s, u) { const L = OST.filter(o => o.s > s - 4 && o.s < s + 40); if (!L.length) return null; let b = null, bd = 1e9; for (const c of VIE) { let m = 9; for (const o of L) m = Math.min(m, Math.abs(c - o.u) - o.r); const q = Math.abs(c - u) + (m < 1.5 ? (1.5 - m) * 12 : 0); if (q < bd) { bd = q; b = c; } } return b; }

// ---------- the ravine: the river at the bottom and the mist that rises from it ----------
let parete = null; const fiumeM = new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, color: 0x4a5a3a, roughness: 0.12, metalness: 0 }); fiumeM.onBeforeCompile = sh => { sh.uniforms.uT = timeU; sh.vertexShader = 'varying vec3 vWp;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vWp=vec3(uv.x,uv.y,0.);'); sh.fragmentShader = 'uniform float uT; varying vec3 vWp;\n' + NOISE + sh.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\n vec2 q=vec2(vWp.x*.55,vWp.y*.16-uT*.9); float o1=vn(q), o2=vn(q*2.7+vec2(3.,-uT*.8)), sch=smoothstep(.60,.80,o1*.55+o2*.45)*smoothstep(.30,.60,vn(vWp.xy*.07+2.)); diffuseColor.rgb=mix(diffuseColor.rgb*(.7+.6*o1),vec3(.85,.88,.80),sch*.8);').replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n normal=normalize(normal+vec3(o1-.5,0.,o2-.5)*.35);'); };
const nebbiaT = tex(128, 128, g => { const q = g.createRadialGradient(64, 64, 0, 64, 64, 64); q.addColorStop(0, 'rgba(255,255,255,.55)'); q.addColorStop(0.5, 'rgba(255,255,255,.18)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, 128, 128); }), nebbiaM = new THREE.PointsMaterial({ map: nebbiaT, size: 26, transparent: true, depthWrite: false, opacity: 0.30, color: 0xe6efe4 });
export function burroneChunk(S0, grp) {
  const a = Math.max(S0, BURR[0] - 16), b = Math.min(S0 + 160, BURR[1] + 16); if (b <= a) return; const y = roadY((BURR[0] + BURR[1]) / 2) - FONDO + 1.1, p = [], uv = [], ix = [], U = [-140, -90, -50, -20, 0, 20, 50, 90, 140], n = U.length; let m = 0;
  for (let s = a; s <= b + 0.01; s += 8) { for (const u of U) { const q = worldAt(Math.min(s, b), u); p.push(q.x, y, q.z); uv.push(s, u); } if (m++) for (let j = 0; j < n - 1; j++) { const c = (m - 2) * n + j; ix.push(c, c + n, c + 1, c + 1, c + n, c + n + 1); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setAttribute('normal', new THREE.Float32BufferAttribute(p.map((_, i) => i % 3 === 1 ? 1 : 0), 3)); g.setIndex(ix); const w = new THREE.Mesh(g, fiumeM); fiumeM.side = THREE.DoubleSide; w.userData.keep = true; w.receiveShadow = true; grp.add(w);
  // the two walls: layers of rock with ledges, in front of the coarse ground
  for (const [r0, v] of [[BURR[0], 1], [BURR[1], -1]]) if (r0 >= S0 && r0 < S0 + 160 || r0 === S0 + 160 && v < 0) { const P = [], C = [], I = [], NH = 15, us = []; for (let u = -138; u <= 138; u += Math.abs(u) < 40 ? 2 : 4) us.push(u);
    us.forEach((u, i) => { const k = sstep(11, 20, Math.abs(u)), rim = r0 - v * k * (5 + 7 * vnoise(u * 0.07, v > 0 ? 3 : 8)), top = heightAt(rim - v * 0.6, u) + 0.12; for (let j = 0; j <= NH; j++) { const t = j / NH, q = top + (y - 1.5 - top) * t, fascia = q * 0.62 + 0.5 * vnoise(u * 0.05, 4), sp = (fascia - Math.floor(fascia)), o = j ? 3.3 + 2.6 * t + 1.5 * vnoise(u * 0.16, q * 0.10 + 7) + 0.9 * vnoise(u * 0.5, q * 0.4) + 0.8 * (sp > 0.55 ? 1 : 0) : -0.4, w = worldAt(rim + v * o, u); P.push(w.x, q, w.z);
        const b = 0.5 + 0.5 * Math.sin(Math.floor(fascia) * 2.4), n = 0.8 + 0.35 * vnoise(u * 0.3, q * 0.5), um = 1 - 0.45 * sstep(0.7, 1, t), c = j ? [lerp(0.30, 0.52, b), lerp(0.19, 0.38, b), lerp(0.12, 0.25, b)] : [0.17, 0.17, 0.06]; C.push(c[0] * n * um, c[1] * n * um, c[2] * n * um); if (i && j) { const a1 = (i - 1) * (NH + 1) + j - 1, b1 = i * (NH + 1) + j - 1; I.push(...(v > 0 ? [a1, a1 + 1, b1, b1, a1 + 1, b1 + 1] : [a1, b1, a1 + 1, b1, b1 + 1, a1 + 1])); } } });
    const c = new THREE.BufferGeometry(); c.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); c.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); c.setIndex(I); c.computeVertexNormals(); const M = parete ||= Object.assign(ruvido({ k: 'parete', r: 0.92, a: 1 }, 'roccia'), { side: THREE.DoubleSide }), z = new THREE.Mesh(c, M); grp.add(z); }
  const r = rng(S0 + 9), L = []; for (let i = 0; i < (isMobile ? 8 : 16); i++) { const q = worldAt(lerp(a, b, r()), (r() - 0.5) * 150); L.push(q.x, y + 2 + r() * 7, q.z); } const h = new THREE.BufferGeometry(); h.setAttribute('position', new THREE.Float32BufferAttribute(L, 3)); const v = new THREE.Points(h, nebbiaM); v.userData.keep = true; v.renderOrder = 4; grp.add(v);
}
semeDi(99, () => Object.assign(ruvido({ k: 'parete', r: 0.92, a: 1 }, 'roccia'), { side: THREE.DoubleSide }));
