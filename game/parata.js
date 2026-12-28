// The Jazz course: a street parade stuck in the traffic. Rows of parked cars leave one winding way through; in it, and on the roofs,
// people dance to the band. Whoever is touched by a kart (the player's or a rival's) tips over onto the next one, and the whole line
// goes down like dominoes; nobody is hurt: a moment later they jump up and dance again. Models: art/blender/scena_jazz.py
import * as THREE from 'three';
import { rng, worldAt, pathAt, roadY, isMobile, BALLO } from './core.js';
import { loadModel, materialOf, cartoon } from './modelli.js';
import { points, haloMat } from './strade.js';

const AUTO = ['berlina', 'gelati'], GENTE = ['balla_a', 'balla_b', 'ombrellino', 'trombettista'];
const TINTE = [0xc8372d, 0x1f7f86, 0xe8a628, 0x2f5fa8, 0x4f9a5a, 0xe9dcc0, 0xd9668a, 0x6a4c9c].map(h => new THREE.Color(h));
const DIVISE = [0x5b3a94, 0x1f7f52, 0x8f2444, 0x27437f].map(h => new THREE.Color(h)); // the colours of the marching band
const CORSIE = [-9.2, -3.1, 3.1, 9.2], PASSO = 27, ALTO = { berlina: 1.6, gelati: 2.33 }, BATTITO = 152 / 60 * Math.PI;
const D = {}; let varchi = [], chiesto = null, pronta = false, scena = null, auto = [], gente = [], A = 0, B = 0, T = 0, catena = 0, detto = 0, fermaT = 0, qui = 0;
export const parataLoad = () => chiesto ||= Promise.all([...AUTO, ...GENTE].map(id => loadModel('jazz_' + id).then(d => { D[id] = d; }))).then(() => { pronta = true; }).catch(e => { chiesto = null; throw e; });
export const giu = () => gente.filter(o => o.a > 0.5).length; // how many are lying down now
export const parataPronta = () => pronta, inParata = s => scena && s > A - 60 && s < B + 20;
// where the way through is, for the rivals: the free lane of the row they are about to reach
export function varco(s) { if (!scena || s < A - 55 || s > B) return null; for (const [q, u] of varchi) if (q > s - 5) return q - s < 55 ? u : null; return null; }

// the parade is a feast of lights: paint, clothes and faces glow a little, so that everybody is well seen in the evening
const vivi = {}; const vivo = g => { if (g.e > 0 || g.a < 0.98) return materialOf(g); const k = [g.k, g.r, g.m, g.c].join('_'); return vivi[k] ||= cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: Math.max(0.2, g.r), metalness: g.m > 0.5 ? 0.6 : 0 }), 0.42, 0.55); };
// one warm lamp for the two scenes of this course; it is never switched off, only dimmed: a new light would make the game stutter
const luce = new THREE.PointLight(0xffc27a, 0, 60, 1.3), lampG = new THREE.SphereGeometry(0.17, 8, 6), lampM = new THREE.MeshBasicMaterial({ color: new THREE.Color(2.6, 1.8, 0.95), toneMapped: false }), filoM = new THREE.LineBasicMaterial({ color: 0x1a1620 });
function festoni() { const M4 = [], H = [], F = []; for (let s = A - 20; s < B + 20; s += 20) { const n = 15; let q = null; for (let i = 0; i <= n; i++) { const t = i / n, u = -15 + 30 * t, p = worldAt(s + 10 * Math.sin(Math.PI * t) * ((s / 20 | 0) & 1 ? 1 : -1), u), v = new THREE.Vector3(p.x, roadY(s) + 9.3 - 2.1 * 4 * t * (1 - t), p.z); if (q) F.push(q, v); q = v; if (i && i < n) { M4.push(new THREE.Matrix4().makeTranslation(v.x, v.y - 0.2, v.z)); if (i & 1) H.push([v, [0.62, 0.42, 0.20]]); } } }
  const m = new THREE.InstancedMesh(lampG, lampM, M4.length); M4.forEach((x, i) => m.setMatrixAt(i, x)); m.frustumCulled = false; const h = points(H, haloMat), l = new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(F), filoM); h.frustumCulled = l.frustumCulled = false; scena.add(m, h, l); }
// one instanced mesh for each material of a model; only paint and clothes take the colour of the single car or dancer
function serie(id, L) { return D[id].groups.map(gr => { const m = new THREE.InstancedMesh(gr.geo, vivo(gr.g), L.length), tinto = gr.k === 'vernice' || gr.k === 'veste';
  L.forEach((o, i) => { o.i = i; if (tinto) m.setColorAt(i, o.c); }); m.castShadow = !isMobile; m.receiveShadow = true; m.frustumCulled = false; m.userData.keep = true; scena.add(m); return m; }); }
const serieDi = {}, V = new THREE.Vector3(), Q = new THREE.Quaternion(), Q2 = new THREE.Quaternion(), S = new THREE.Vector3(1, 1, 1), M = new THREE.Matrix4(), SU = new THREE.Vector3(0, 1, 0), ASSE = new THREE.Vector3(), tp = {};
function posto(s, u) { const p = worldAt(s, u); pathAt(s, tp); return { s, u, x: p.x, y: roadY(s) + 0.03, z: p.z, h: tp.h }; }

export function parataVia(sc) { if (!scena) return; sc.remove(scena); sc.remove(luce); for (const m of scena.children) m.dispose?.(); scena = null; auto = []; gente = []; varchi = []; }
// lays the parade out between metre a and metre b: always the same for the same course
export function parataPosa(sc, a, b) {
  parataVia(sc); if (!pronta) return false; A = a; B = b; scena = new THREE.Group(); const r = rng(4177); let via = 1, verso = 1;
  for (let s = a, k = 0; s < b; s += PASSO, k++) {
    // the free lane moves by one at every row, so the way through is a slalom that can always be driven
    const prima = via; if (k) { if (via + verso < 0 || via + verso > 3) verso = -verso; via += verso; if (r() < 0.25) verso = -verso; } varchi.push([s, CORSIE[via]]);
    CORSIE.forEach((u, c) => { if (c === via || k < 2 && c === prima || r() < 0.16) return; const id = r() < 0.3 ? 'gelati' : 'berlina', o = { id, ...posto(s + (r() - 0.5) * 5, u + (r() - 0.5) * 0.7), c: TINTE[r() * TINTE.length | 0], giro: Math.PI + (r() - 0.5) * 0.16, urto: 0 }; auto.push(o);
      if (r() < 0.45) gente.push({ ...o, id: GENTE[r() * 4 | 0], c: DIVISE[r() * 4 | 0], y: o.y + ALTO[id], tetto: o, giro: r() * 6.28, fase: r() * 0.8, a: 0, w: 0, su: 0, dx: 0, dz: 1 }); });
    // a line of dancers in the free lane, close enough to knock each other down; every other line leaves room on one side
    const n = isMobile ? 5 : 7, lato = (k & 1 ? 1 : -1) * 0.9; for (let i = 0; i < n; i++) { const s1 = s + 6.5 + i * 1.45, u1 = CORSIE[via] + lato + Math.sin(i * 0.9 + k) * 0.35; gente.push({ id: GENTE[i === 0 ? 3 : r() * 3 | 0], ...posto(s1, u1), c: DIVISE[k % 4], giro: Math.PI + (r() - 0.5) * 1.1, fase: i * 0.22, a: 0, w: 0, su: 0, dx: 0, dz: 1 }); }
  }
  for (const id of [...AUTO, ...GENTE]) { const L = (AUTO.includes(id) ? auto : gente).filter(o => o.id === id); serieDi[id] = L.length ? serie(id, L) : []; }
  festoni(); sc.add(scena); sc.add(luce); for (const o of auto) metti(o, 0, 0); for (const o of gente) metti(o, 0, 0); aggiorna([...AUTO, ...GENTE]); return true;
}
function metti(o, su, giro) { Q.setFromAxisAngle(SU, o.h + o.giro + giro); if (o.a) { ASSE.set(o.dz, 0, -o.dx); Q.premultiply(Q2.setFromAxisAngle(ASSE, o.a)); } M.compose(V.set(o.x, o.y + su, o.z), Q, S); for (const m of serieDi[o.id]) m.setMatrixAt(o.i, M); }
const aggiorna = L => { for (const id of L) for (const m of serieDi[id]) { m.instanceMatrix.needsUpdate = true; if (m.instanceColor && !m.userData.tinta) { m.instanceColor.needsUpdate = true; m.userData.tinta = true; } } };
// down they go: away from the kart, a little to the side it did not come from
function cade(o, dx, dz, spinta) { if (o.a > 0 || o.su > 0 || o.tetto) return false; const l = Math.hypot(dx, dz) || 1; o.dx = dx / l; o.dz = dz / l; o.a = 0.02; o.w = spinta; o.giu = 0; fermaT = 0.9; if (Math.abs(o.s - qui) < 45) catena++; return true; }
function urta(q, v) { let n = 0; for (const o of gente) if (!o.tetto && Math.abs(o.s - q.s) < 1.5 && Math.abs(o.u - q.u) < 1.35) { const sx = Math.sin(o.h), sz = Math.cos(o.h), l = Math.sign(o.u - q.u || 1) * 0.28; if (cade(o, sx + sz * l, sz - sx * l, 1.6 + Math.min(3, v * 0.05))) n++; } return n; }

// st: the player; bots: the rivals; fai: { auto(o, side), gente(n), fila(n) } what the game does with a bump, a touch, a finished chain
export function parataTick(dt, st, bots, corre, fai) {
  if (!scena) return; { const q = st.s > A - 90 && st.s < B + 15, s = q ? st.s + 13 : BALLO.s, u = q ? 0 : BALLO.u, p = worldAt(s, u), v = q ? 260 : Math.abs(st.s - BALLO.s) < 170 ? 340 : 0; luce.position.set(p.x, roadY(s) + (q ? 8.5 : 8.2), p.z); luce.intensity += (v - luce.intensity) * Math.min(1, dt * 3); }
  scena.visible = st.s > A - 520 && st.s < B + 120; if (!scena.visible) return; T += dt;
  const alto = (st.hopY || 0) + (st.rampY || 0); qui = st.s;
  if (corre && inParata(st.s) && !st.glide) {
    if (alto < 1.2) { const n = urta(st, st.v); if (n) fai.gente(n); }
    for (const o of auto) { if (o.urto > 0 || alto > 1.5 || Math.abs(o.s - st.s) > 3.2 || Math.abs(o.u - st.u) > 1.95) continue; o.urto = 1; fai.auto(o, Math.sign(st.u - o.u) || 1); }
  }
  if (corre) for (const b of bots) if (b.on && inParata(b.s) && !(b.hy > 1.2)) urta(b, b.v);
  // the dominoes: each one that leans far enough takes the next with it
  for (const o of gente) {
    if (o.a > 0 && !o.su) { if (o.a < 1.48) { o.w += 7.5 * Math.sin(o.a + 0.12) * dt; o.a = Math.min(1.48, o.a + o.w * dt); if (o.a > 0.5 && !o.preso) { o.preso = true; for (const p of gente) { if (p === o || p.tetto || p.a > 0) continue; const x = p.x - o.x, z = p.z - o.z, d = Math.hypot(x, z); if (d < 2.1 && (x * o.dx + z * o.dz) > d * 0.45) cade(p, x * 0.6 + o.dx * d, z * 0.6 + o.dz * d, 1.5); } } if (o.a >= 1.48) fai.polvere?.(o); } else if ((o.giu += dt) > 2.4 + o.fase) { o.su = 0.0001; } }
    else if (o.su) { o.su += dt / 0.55; const k = Math.min(1, o.su); o.a = 1.48 * (1 - k * k * (3 - 2 * k)); if (k >= 1) { o.a = 0; o.su = 0; o.preso = false; o.w = 0; } }
    // two steps to the left, two to the right, on the beat of the band; a little leap when they get up
    const t = T * BATTITO - o.fase * 3, giu = o.a > 0, salto = giu ? (o.su ? 0.55 * Math.sin(Math.PI * Math.min(1, o.su)) : 0.10 * Math.sin(Math.min(1.57, o.a))) : 0.13 * Math.abs(Math.sin(t)) + (o.tetto && o.tetto.urto > 0 ? 0.5 * Math.sin(Math.PI * o.tetto.urto) : 0); metti(o, salto, giu ? 0 : 0.42 * Math.sin(t * 0.5));
  }
  let mosse = false; for (const o of auto) if (o.urto > 0) { o.urto = Math.max(0, o.urto - dt / 0.9); metti(o, 0.10 * Math.abs(Math.sin(o.urto * 15)) * o.urto, 0.10 * Math.sin(o.urto * 20) * o.urto); mosse = true; }
  aggiorna(mosse ? [...AUTO, ...GENTE] : GENTE);
  // the count runs live: with the bots around, a chain of dominoes hardly ever stops
  if (corre && catena >= detto + 5) { detto = catena; fai.fila(catena); }
  if (catena && (fermaT -= dt) < 0) catena = detto = 0;
}
