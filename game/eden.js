// The Origini course, the garden: just before the first people two very old trees lean over the road until their branches touch, and under them two snakes are
// twisted together like a strand of DNA. On the left mitochondrial Eve, on the right Y-chromosome Adam: she hands a glowing mitochondrion to who passes on her side,
// he a Y chromosome. (Every mitochondrion of today comes from one woman, every Y from one man: both lived in Africa, tens of thousands of years apart, and never met.)
// Then a family of mammoths crosses the road with its little one, and further on a cockatiel who explains science in front of her phone protests about the dinosaurs.
// Models: art/blender/origini_due.py, teste_eden.py, mammut_corsa.py. Every design is original; the cockatiel is nobody in particular.
import * as THREE from 'three';
import { worldAt, pathAt, roadY, heightAt, isMobile, sstep, lerp, clamp, rng } from './core.js';
import { build, cartoon } from './modelli.js';
import { V3, tex } from './strade.js';
import { snella } from './leggero.js';
import { vesti } from './tempo.js';
import { assi, scrivi, lungo, logora } from './valle.js';
import { nuvola } from './rianima.js'; import { crown, cut, spray } from './alberi.js';

export const IDS7 = 'eden eva adamo cromo divulga set boa boa_coda boa_testa'.split(' '), EDEN = 4104;
const PALCO = 11.6, K = 3.75, DIVULGA = [4357, -11.0]; // how far from the middle Eve and Adam stand; how big they are; where the cockatiel is
// the mammoths: metre, size, from where to where (left is +) while we come near, step
const FAMIGLIA = [[4160, 2.25, -8, 20, 0], [4172, 2.05, -18, 4.4, 1.7], [4176.6, 1.0, -22, -0.2, 3], [4185, 1.95, -26, -14.2, 4.5]], INIZIO = 172, ARRIVO = 6;
export const pienoEden = (s, u) => Math.abs(s - EDEN) < 14 && Math.abs(u) < 36 || s > 4152 && s < 4194 && Math.abs(u) < 34 || Math.abs(s - DIVULGA[0]) < 7 && u < 0 && u > -21;
const tp = {}, hAt = s => { pathAt(s, tp); return tp.h; };
// an old sign of painted planks
const cartello = (a, b, seme) => tex(1536, 528, (g, w, h) => { const r = rng(seme); assi(g, r, 6, 6, w - 12, h - 12, 4); g.fillStyle = 'rgba(40,20,8,.20)'; g.fillRect(24, 18, w - 48, h - 36); for (const [t, y, z0] of [[a, 40, 188], [b, 282, 176]]) { let z = z0; while (lungo(t, z) > w - 130) z--; const y1 = y + (z0 - z) / 2; scrivi(g, t, w / 2, y1, z, '#2a0f06', rng(seme + 7), 0.34); scrivi(g, t, w / 2, y1, z, '#f8e6b8', rng(seme + 7), 0.17); } logora(g, r, w, h, 1500); });
// what they hand over: it glows by itself
const lucente = (D, col) => { const g = build(D, { shadow: false }), m = cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.35 }), 0.95, 0.9), b = new THREE.Box3(), q = V3(), n = new THREE.Group(); g.traverse(o => { if (o.isMesh) o.material = m; }); b.setFromObject(g); b.getSize(q); const k = 1 / Math.max(q.x, q.y, q.z); b.getCenter(q); g.position.copy(q).multiplyScalar(-k); g.scale.setScalar(k); n.add(g);
  const a = new THREE.Sprite(new THREE.SpriteMaterial({ map: alone(), color: col, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false, fog: false })); a.scale.setScalar(2.3); a.renderOrder = 4; n.add(a); n.userData.alone = a; return n; };
let aloneT = null; const alone = () => aloneT ||= tex(128, 128, (g, w) => { const q = g.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); q.addColorStop(0, 'rgba(255,255,255,.75)'); q.addColorStop(0.35, 'rgba(255,255,255,.28)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, w, w); });
const PALMO = [[0.215, 1.20, 0.330], [-0.275, 1.30, 0.335]]; // where the hand is (Eve, Adam)

// skin and hair with a light of their own: the two stand in the shade of the trees
const pelleM = cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6 }), 0.42, 0.7);
// the crowns of the two trees: cards of leaves over soft clumps, along the whole arch
const CHIOME = [-1, 1].flatMap(s => [[s * 20.6, 9.6, 2.8, 2.5, 1.9, 13], [s * 19.4, 12.6, -2.2, 3.1, 2.1, 19], [s * 17.2, 14.6, 2.0, 3.3, 2.2, 21], [s * 14.2, 16.4, -2.4, 3.3, 2.1, 21], [s * 11.4, 17.7, 1.8, 3.3, 2.1, 21], [s * 8.2, 18.8, -1.8, 3.2, 2.0, 19], [s * 5.0, 19.5, 1.4, 3.1, 1.9, 18], [s * 1.6, 19.9, -1.0, 2.9, 1.8, 16]]);
let chiomaM = null;

let G = null, X = null, T = 0;
export function edenPosa(radice, D) {
  G = new THREE.Group(); radice.add(G); X = { doni: [], fam: [], detto: 0 };
  const sta = (o, s, u, y, ry, k = 1) => { const p = worldAt(s, u); o.position.set(p.x, y, p.z); o.rotation.y = hAt(s) + ry; o.scale.setScalar(k); G.add(o); return o; }, y0 = Math.min(heightAt(EDEN, 20.5), heightAt(EDEN, -20.5)) - 0.35;
  X.arco = sta(vesti(build(D.eden), 'corteccia'), EDEN, 0, y0, Math.PI); chiomaM ||= cut(spray(41, 92, 44, 31, 26, 8, 380, ['#d8302a', 0.02]), {}, 0.7); { const m = new THREE.Mesh(crown(61, CHIOME, 3.5), chiomaM); m.castShadow = true; X.arco.add(m); }
  // the two signs hang from the branches
  X.cart = new THREE.Group(); [['Eva', 'mitocondriale', 1, 5], ['Adamo', 'cromosomico', -1, 23]].forEach(([a, b, sd, seme]) => { const t = cartello(a, b, seme), m = new THREE.Mesh(new THREE.PlaneGeometry(11.6, 3.99), new THREE.MeshStandardMaterial({ map: t, alphaTest: 0.5, roughness: 0.9, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: 0.42 })), g = new THREE.Group(), c = new THREE.MeshStandardMaterial({ color: 0x8a6a42, roughness: 0.95 }); g.position.set(-sd * 6.75, 12.4, 0.9); m.position.y = -2.9; m.castShadow = !isMobile; g.add(m); for (const x of [-4.6, 4.6]) { const f = new THREE.Mesh(new THREE.CylinderGeometry(0.075, 0.075, 3.4, 6), c); f.position.set(x, 0.55, -0.05); g.add(f); } g.userData.f = sd; X.cart.add(g); }); sta(X.cart, EDEN, 0, roadY(EDEN), Math.PI);
  X.eva = sta(build(D.eva, { mats: { '': pelleM } }), EDEN - 1, PALCO, roadY(EDEN - 1) - 0.12, Math.PI + 0.42, K); X.adamo = sta(build(D.adamo, { mats: { '': pelleM } }), EDEN - 1, -PALCO, roadY(EDEN - 1) - 0.12, Math.PI - 0.42, K * 1.04);
  X.doni = [[lucente(D.mitocondrio, 0xffa04a), X.eva, 1.35], [lucente(D.cromo, 0x4aa8ff), X.adamo, 1.45]].map(([o, chi, k], i) => { G.add(o); return { o, chi, k, i, t: -1 }; });
  // the family of mammoths
  for (const [s, k, a, b, f] of FAMIGLIA) { const g = vesti(build(D.mammut_corsa), 'pelo'); g.scale.setScalar(k); const x = new THREE.Box3().setFromObject(g), lod = snella(g, ['proboscide', 'coda', 'gamba_as', 'gamba_ad', 'gamba_ps', 'gamba_pd'].map(n => g.userData.parts[n]), 0.07); G.add(g); X.fam.push({ g, lod, s, k, a, b, f, u: a, y: null, l: (x.max.z - x.min.z) / 2, c: (x.max.z + x.min.z) / 2, tocco: 0 }); }
  // the one who explains science
  X.div = sta(build(D.divulga), ...DIVULGA, roadY(DIVULGA[0]) - 0.1, Math.PI - 0.25, 3.3); X.set = sta(build(D.set), DIVULGA[0] - 2.6, DIVULGA[1] - 1.7, roadY(DIVULGA[0] - 2.6) - 0.25, 0.6, 2.9); X.dice = [nuvola('Dinosauri', 'QUI?!'), nuvola('L’entropia', 'non perdona!', '#a8321a')]; for (const o of X.dice) G.add(o);
  G.traverse(o => { if (o.isMesh) o.userData.keep = true; });
}
export function edenVia() { G = X = null; }
const va = V3(), vb = V3();
export function edenTick(dt, st, bots, corre, fai) {
  if (!X) return; T += dt; const s = st.s, qui = s > EDEN - 480 && s < DIVULGA[0] + 30; G.visible = qui; if (!qui) { if (s < EDEN - 480) { X.detto = 0; for (const d of X.doni) d.t = -1; for (const m of X.fam) m.tocco = 0; } return; }
  const giardino = s < EDEN + 26; for (const o of [X.arco, X.cart, X.eva, X.adamo]) o.visible = giardino;
  if (giardino) { const A = X.arco.userData.parts, lin = (n, f) => { const l = A['lingua_' + n], w = Math.sin(T * 1.9 + f) > 0.35; l.scale.z = w ? 0.75 + 0.35 * Math.sin(T * 38) : 0.05; };
    A.testa_a.rotation.set(0.14 * Math.sin(T * 1.1), 0.30 * Math.sin(T * 0.7), 0.10 * Math.sin(T * 0.9)); A.testa_b.rotation.set(0.14 * Math.sin(T * 1.0 + 2), 0.30 * Math.sin(T * 0.63 + 1), 0.10 * Math.sin(T * 1.05 + 1)); lin('a', 0); lin('b', 2.2);
    for (const g of X.cart.children) { g.rotation.x = 0.045 * Math.sin(T * 1.25 + g.userData.f); g.rotation.z = 0.018 * Math.sin(T * 0.9 + g.userData.f * 2); }
    // they breathe, wave with one hand, hold out the other, and look at who is coming
    [[X.eva, 1, 'd', 's'], [X.adamo, -1, 's', 'd']].forEach(([g, sd, alza, porge], i) => { const P = g.userData.parts, d = EDEN - s, chi = Math.atan2(sd * PALCO - st.u, Math.max(d + 6, 5)) * sd, w = Math.sin(T * 7.2 + i * 1.3), r = Math.sin(T * 1.9 + i), z = alza === 'd' ? 1 : -1; P.testa.rotation.set(0.05 * r, clamp(chi - 0.42, -0.5, 0.6) * sd + 0.08 * Math.sin(T * 0.8 + i), 0.07 * Math.sin(T * 1.4 + i)); P['avambraccio_' + alza].rotation.z = z * 0.34 * w; P['braccio_' + alza].rotation.z = z * 0.07 * Math.sin(T * 3.6 + i); P['braccio_' + porge].rotation.x = 0.07 * r; g.position.y = roadY(EDEN - 1) - 0.12 + 0.05 * r; g.rotation.z = 0.018 * Math.sin(T * 1.15 + i); g.rotation.y = hAt(EDEN - 1) + Math.PI + sd * (0.42 + 0.25 * sstep(20, 2, d)); });
    if (corre && Math.abs(EDEN - 1 - s) < 2.2 && Math.abs(st.u) > PALCO - 1.6) { st.u = Math.sign(st.u) * (PALCO - 1.6); st.uv = 0; } }
  // the gifts: they float above the palm; when the kart comes by they jump into it
  X.doni.forEach(d => { const o = d.o, p = PALMO[d.i], sd = d.i ? -1 : 1, da = EDEN - s; o.visible = giardino && d.t < 1; if (!o.visible) return; va.set(...p); va.y += 0.03 * Math.sin(T * 2.4 + d.i); d.chi.updateMatrixWorld(); d.chi.localToWorld(va); if (corre && d.t < 0 && da < 13 && da > -3 && !st.fly && st.u * sd > -2.4) d.t = 0;
    if (d.t >= 0) { d.t = Math.min(1, d.t + dt / 0.34); const e = d.t * d.t * (3 - 2 * d.t), q = worldAt(s + 0.6, st.u); vb.set(q.x, roadY(s) + 2.4 + (st.hopY || 0), q.z); va.lerp(vb, e); va.y += 2.2 * Math.sin(Math.PI * d.t); if (d.t >= 1) { X.presi = (X.presi || 0) + 1; fai.dono(d.i); } }
    o.position.copy(va); o.rotation.set(0.25 * Math.sin(T * 1.3 + d.i), T * 1.5, 0.2 * Math.sin(T * 1.7)); const k = d.k * (1 + 0.06 * Math.sin(T * 5 + d.i)) * (d.t > 0 ? 1 - 0.45 * d.t : 1); o.scale.setScalar(k); });
  // the mammoths: the leader is already on the road when they come into sight, the mother and the little one are in the middle when we get there, the last one waits and trumpets
  const vede = s > FAMIGLIA[0][0] - 330 && s < FAMIGLIA[3][0] + 24; X.fam.forEach((m, i) => { const g = m.g; g.visible = vede; if (!vede) return; const d = m.s - s; m.lod(d > (isMobile ? 62 : 110)); const k = clamp((INIZIO - d) / (INIZIO - ARRIVO), 0, 1.25), u1 = lerp(m.a, m.b, k), v = dt > 0 ? (u1 - m.u) / dt : 0; m.v = lerp(m.v || 0, clamp(v, 0, 9), 1 - Math.exp(-dt * 5)); m.u = Math.abs(u1 - m.u) > 12 ? u1 : lerp(m.u, u1, 1 - Math.exp(-dt * 9)); const w = clamp(m.v / 3.5, 0, 1), F = m.passo = (m.passo || m.f) + m.v * dt * 1.15 / Math.sqrt(m.k), u = m.u, y = (heightAt(m.s, u - m.l * 0.6) + heightAt(m.s, u + m.l * 0.6)) / 2; m.y = m.y == null ? y : lerp(m.y, y, 1 - Math.exp(-dt * 6)); const p = worldAt(m.s, u), P = g.userData.parts, z = 0.42 * w;
    g.position.set(p.x, m.y - 0.08 + 0.10 * m.k * w * Math.abs(Math.sin(F)), p.z); g.rotation.set(0.03 * w * Math.sin(F * 2), hAt(m.s) + Math.PI / 2 + (i === 3 ? 0.35 * sstep(70, 25, d) : 0), 0.035 * w * Math.sin(F), 'YXZ'); P.gamba_as.rotation.x = z * Math.sin(F); P.gamba_ad.rotation.x = z * Math.sin(F + Math.PI); P.gamba_ps.rotation.x = z * Math.sin(F + 4.2); P.gamba_pd.rotation.x = z * Math.sin(F + 1.06); P.coda.rotation.set(0.15 + 0.15 * Math.sin(T * 3 + i), 0, 0.35 * Math.sin(T * 4 + i)); const su = i === 3 ? sstep(60, 34, d) : i === 2 ? 0.75 : 0.12; P.proboscide.rotation.set(lerp(0.10 + 0.14 * Math.sin(T * 1.6 + i), -1.25 + 0.16 * Math.sin(T * 9), su), 0.18 * Math.sin(T * 1.2 + i * 2), 0);
    if (corre && i > 0 && i < 3 && !m.tocco && !st.air && !st.fly && Math.abs(d) < 1.4 + 0.55 * m.k && Math.abs(st.u - (u + m.c)) < m.l + 0.9) { m.tocco = 1; const lato = i === 1 && st.u > u + m.c ? 1 : -1; fai.mammut(u + m.c + lato * (m.l + 1.3)); } });
  if (corre && X.detto < 1 && s > FAMIGLIA[3][0] - 58) { X.detto = 1; fai.barrito(); }
  // the cockatiel in front of her phone
  const c = s > DIVULGA[0] - 260, v = X.div, dd = DIVULGA[0] - s, P = v.userData.parts, ar = sstep(120, 90, dd), h = Math.abs(Math.sin(T * 6.5)); v.visible = X.set.visible = c; const fase = Math.floor(T / 1.5) % 2; X.dice.forEach((o, i) => { o.visible = c && dd < 118 && dd > 3 && i === fase; if (o.visible) { const q = 0.96 * (1 + 0.03 * Math.sin(T * 11)); o.position.set(v.position.x, v.position.y + 6.9, v.position.z); o.scale.set(8.4 * q, 3.03 * q, 1); } });
  if (c) { v.position.y = roadY(DIVULGA[0]) - 0.1 + 0.55 * h * ar; v.rotation.y = hAt(DIVULGA[0]) + Math.PI - 0.25 + 0.25 * Math.sin(T * 2.1); P.ala_s.rotation.z = 0.25 + (0.25 + 0.5 * ar) * Math.sin(T * 8.5); P.ala_d.rotation.z = -0.25 - (0.25 + 0.5 * ar) * Math.sin(T * 8.5 + 0.9); P.gamba_s.rotation.x = -0.35 * h * ar; P.gamba_d.rotation.x = 0.25 * h * ar; }
}
// for the rivals: the free way nearest to where they want to go, round the mammoths on the road
export function edenVarco(s, u) { if (!X || s < FAMIGLIA[0][0] - 46 || s > FAMIGLIA[2][0] + 3) return null; const L = X.fam.filter(m => m.s > s - 3 && m.s < s + 50 && Math.abs(m.u) < 15); if (!L.length) return null; let b = null; for (let x = -8.6; x < 8.7; x += 1.72) { const libero = Math.min(...L.map(m => Math.abs(x - m.u - m.c) - m.l - 1.3)); if (libero > 0 && (b == null || Math.abs(x - u) < Math.abs(b - u))) b = x; } return b ?? -8.4; }
