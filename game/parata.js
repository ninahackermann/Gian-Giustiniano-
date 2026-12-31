// The Jazz course, the bridge of the traffic jam: two long queues of cars, and on every boot, roof and bonnet somebody dances. As soon as the player's
// kart comes alongside, the first dancer tips over onto the second, the second onto the third... and the wave of dominoes runs down the whole queue just
// ahead of the kart, one note of the xylophone for each. A few cars stand in the middle of the road: a slalom, and whoever passes (rivals too) knocks
// their dancers over. Nobody is hurt: a moment later they are up and dancing again. Models: art/blender/scena_jazz.py, ballo_jazz.py
import * as THREE from 'three';
import { rng, worldAt, pathAt, roadY, isMobile, BALLO } from './core.js';
import { loadModel, materialOf, cartoon } from './modelli.js';
import { semplifica } from './leggero.js';
import { schiera, danzatori, battitoU } from './attori.js';

const AUTO = ['berlina', 'gelati'], GENTE = ['tap_lei', 'tap_lui'], TINTE = [0xc8372d, 0x1f7f86, 0xe8a628, 0x2f5fa8, 0x4f9a5a, 0xe9dcc0, 0xd9668a, 0x6a4c9c].map(h => new THREE.Color(h));
const VESTI = [0xffc21a, 0x1f6fe0, 0xe02a2a, 0x17a35a, 0xff7ab0, 0x7a3fd0].map(h => new THREE.Color(h)); // plain bright colours, one for each car: that is what is seen from far away
const KA = 1.55, KB = 1.72, FILA = 10.35, PASSO = 10.6, MEZZO = 3.5, OGNI = 44, BPS = 152 / 60;
// where they stand on a car: metres along it, height, how far they can fall (they lean on the next one)
const POSTI = { berlina: [[-1.78, 1.03, 1.02], [-0.15, 1.62, 1.42], [1.42, 1.06, 1.30]], gelati: [[-1.95, 2.34, 1.30], [-0.45, 2.34, 1.42], [1.55, 1.17, 1.28]] };
const D = {}; let chiesto = null, pronta = false, scena = null, auto = [], gente = [], righe = [], file = [], varchi = [], A = 0, B = 0, T = 0, nota = 0, ultima = 0, conta = 0;

export const parataLoad = () => chiesto ||= Promise.all([...AUTO, ...GENTE].map(id => loadModel('jazz_' + id).then(d => { D[id] = d; }))).then(() => { pronta = true; }).catch(e => { chiesto = null; throw e; });
export const giu = () => gente.filter(o => o.a > 0.5).length; // how many are lying down now
export const parataPronta = () => pronta, inParata = s => scena && s > A - 60 && s < B + 20;
// where the way through is, for the rivals: the free side of the car they are about to reach
export function varco(s) { if (!scena || s < A - 55 || s > B) return null; for (const [q, u] of varchi) if (q > s - 6) return q - s < 48 ? u : null; return null; }

// the cars glow a little, so that they are well seen in the evening, and hop on their springs to the beat
const vivi = {}; const vivo = g => { const k = [g.k, g.r, g.m, g.c, g.u ? 1 : 0].join('_'); if (g.e > 0 || g.a < 0.98) return materialOf(g); return vivi[k] ||= (() => { const m = cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: Math.max(0.24, g.r), metalness: g.m > 0.5 ? 0.6 : 0 }), 0.36, 0.5), prima = m.onBeforeCompile; m.onBeforeCompile = sh => { prima(sh); sh.uniforms.uB = battitoU; sh.vertexShader = 'uniform float uB;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n#ifdef USE_INSTANCING\n transformed.y*=1.+.045*abs(sin(3.14159*(uB+instanceMatrix[3].x*.013)));\n#endif'); }; m.customProgramCacheKey = () => 'autoviva'; return m; })(); };
// one warm lamp for the scenes of this course; it is never switched off, only dimmed: a new light would make the game stutter
let chiama = null; export const accendi = (x, y, z, v) => { chiama = [x, y, z, v]; }; // another scene asks for the lamp
const luce = new THREE.PointLight(0xffc27a, 0, 60, 1.3), poche = new Map(), piccola = (g, c) => { const k = g.uuid + c; if (!poche.has(k)) poche.set(k, semplifica(g, c, false, 0.9)); return poche.get(k); };
const pezzi = (id, fine, rada) => D[id].groups.map(gr => ({ fine: piccola(gr.geo, fine), rada: gr.g.a < 0.98 ? null : piccola(gr.geo, rada), mat: vivo(gr.g), tinto: gr.k === 'vernice' || gr.k === 'veste' }));
const tp = {}, V = new THREE.Vector3(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), SU = new THREE.Vector3(0, 1, 0), ASSE = new THREE.Vector3(1, 0, 0), Q2 = new THREE.Quaternion();
function posa(s, u, y, giro, k) { const p = worldAt(s, u); pathAt(s, tp); const dy = Math.atan((roadY(s + 3) - roadY(s - 3)) / 6); Q.setFromAxisAngle(SU, tp.h + giro); Q.multiply(Q2.setFromAxisAngle(ASSE, giro > 1 ? dy : -dy)); return new THREE.Matrix4().compose(V.set(p.x, roadY(s) + y, p.z), Q, S.setScalar(k)); }

export function parataVia(sc) { if (!scena) return; sc.remove(scena); sc.remove(luce); scena.traverse(m => m.dispose?.()); scena = null; auto = []; gente = []; righe = []; file = []; varchi = []; }
// lays the queues out between metre a and metre b: always the same for the same course
export function parataPosa(sc, a, b) {
  parataVia(sc); if (!pronta) return false; A = a; B = b; scena = new THREE.Group(); const r = rng(4177); let ct = 0;
  const macchina = (s, u, riga) => { const id = r() < 0.24 ? 'gelati' : 'berlina', c = TINTE[ct = (ct + 1 + (r() * 3 | 0)) % TINTE.length], ve = VESTI[(auto.length * 5 + (u > 0 ? 2 : 0)) % VESTI.length]; const o = { id, s, u, c, m: posa(s, u, 0.03, 0, KA), urto: 0, fila: Math.abs(u) > 8, riga }; auto.push(o);
    POSTI[id].forEach(([z, y, mx], i) => { const p = { id: GENTE[(auto.length + i) % 2], s: s + z * KA, u: u + (r() - 0.5) * 0.35, c: ve, m: posa(s + z * KA, u, 0.03 + y * KA, Math.PI, KB), f: i * 0.5 + (auto.length % 2) * 0.25, mx, a: 0, w: 0, giu: 0, su: 0 }; p.rel = o.m.clone().invert().multiply(p.m); (o.sopra ||= []).push(p); gente.push(p); riga.L.push(p); }); };
  for (const u of [FILA, -FILA]) { const riga = { u, L: [], on: false, fronte: 0, n: 0 }; righe.push(riga); for (let s = a; s < b; s += PASSO) macchina(s + (u < 0 ? PASSO / 2 : 0) + (r() - 0.5) * 0.8, u, riga); riga.L.sort((x, y) => x.s - y.s); }
  for (let s = a + 24, k = 0; s < b - 12; s += OGNI, k++) { const u = k & 1 ? -MEZZO : MEZZO, riga = { u, L: [], on: false, fronte: 0, n: 0, sola: true }; righe.push(riga); macchina(s, u, riga); varchi.push([s, u > 0 ? -3.7 : 3.7]); }
  for (const id of AUTO) { const f = schiera(scena, auto.filter(o => o.id === id), pezzi(id, isMobile ? 0.075 : 0.035, 0.17), { ombra: !isMobile }); for (const o of f.L) { o.F = f; o.x = o.z = o.r = o.vx = o.vz = o.vr = 0; } file.push(f); }
  for (const id of GENTE) { const f = schiera(scena, gente.filter(o => o.id === id), danzatori(D[id], isMobile ? 0.05 : 0.026, 0.11), { balla: true, vicino: isMobile ? 46 : 62 }); for (const o of f.L) o.F = f; file.push(f); }
  sc.add(scena); sc.add(luce); return true;
}
// A kart never goes through a car: it pushes it aside. The car slides, turns a little, stops against the queue, and goes back to its place when nobody sees it (those of
// the queue at once, on their springs). x, z, r: how far from its place, to the side, ahead, turned
const LARGO = 2.5, LUNGO = 4.4, M = new THREE.Matrix4();
function spinge(o, s, u, v) { const ds = s - o.s - o.z, du = u - o.u - o.x; if (Math.abs(ds) > LUNGO || Math.abs(du) > LARGO) return 0; const l = Math.sign(du) || 1, k = LARGO - Math.abs(du); o.x -= l * k * 0.55; o.vx = -l * Math.max(Math.abs(o.vx), 5 + 5 * k); o.vz = Math.max(o.vz, o.fila ? 0 : v * 0.30); o.vr = Math.max(-2.6, Math.min(2.6, o.vr + l * (ds > 0 ? -1 : 1) * (0.7 + k))); o.mossa = true; return l; }
function scivola(o, dt, st) { if (!o.mossa) return; const via = st.s - o.s; if (o.fila) { o.vx += (-60 * o.x - 9 * o.vx) * dt * (Math.abs(via) < 5 ? 0.15 : 1); o.vr += (-60 * o.r - 9 * o.vr) * dt; } else { const f = Math.exp(-dt * 3.4); o.vx *= f; o.vz *= f; o.vr *= f; if (via > 45 || via < -60) o.x = o.z = o.r = o.vx = o.vz = o.vr = 0; }
  o.x += o.vx * dt; o.z += o.vz * dt; o.r += o.vr * dt; const mx = o.fila ? 1.7 : 7.3 - Math.abs(o.u), a = o.fila ? (o.u > 0 ? [-0.4, mx] : [-mx, 0.4]) : [-7.3 - o.u, 7.3 - o.u]; if (o.x < a[0] || o.x > a[1]) { o.x = Math.max(a[0], Math.min(a[1], o.x)); o.vx *= -0.35; }
  if (Math.abs(o.vx) + Math.abs(o.vz) + Math.abs(o.vr) < 0.02 && Math.abs(o.x) + Math.abs(o.z) + Math.abs(o.r) < 0.02) { o.mossa = false; o.x = o.z = o.r = 0; } o.m = posa(o.s + o.z, o.u + o.x, 0.03, o.r, KA); o.F.sposta(o.i, o.m); for (const p of o.sopra) p.F.sposta(p.i, M.multiplyMatrices(o.m, p.rel)); }
function cade(o, w) { if (o.a > 0 || o.su > 0) return false; o.a = 0.03; o.w = w; o.giu = 0; return true; }
const sveglia = riga => { riga.on = false; riga.n = 0; };

// st: the player; bots: the rivals; fai: { auto, striscio, nota, fila, polvere, battito } what the game does with a bump, a fall, a finished queue
export function parataTick(dt, st, bots, corre, fai) {
  if (!scena) return; if (chiama) { luce.position.set(chiama[0], chiama[1], chiama[2]); luce.intensity += (chiama[3] - luce.intensity) * Math.min(1, dt * 4); chiama = null; } else { const q = st.s > A - 90 && st.s < B + 15, s = q ? st.s + 15 : BALLO.s, u = q ? 0 : BALLO.u, p = worldAt(s, u), v = q ? 300 : Math.abs(st.s - BALLO.s) < 170 ? 340 : 0; luce.position.set(p.x, roadY(s) + (q ? 9.5 : 8.2), p.z); luce.intensity += (v - luce.intensity) * Math.min(1, dt * 3); }
  T += dt; const bt = fai.battito?.(); battitoU.value = bt ?? T * BPS;
  scena.visible = st.s > A - 420 && st.s < B + 60; if (!scena.visible) return; const alto = (st.hopY || 0) + (st.rampY || 0);
  for (const f of file) f.vedi(st.s);
  if (corre && inParata(st.s) && !st.glide) for (const o of auto) { o.urto = Math.max(0, o.urto - dt / 0.9); if (Math.abs(o.s - st.s) > 40) continue; if (!o.fila) for (const b of bots) if (b.on && !(b.hy > 1.6)) spinge(o, b.s, b.u, b.v); if (alto > 2.2) continue; const lato = spinge(o, st.s, st.u, st.v); if (!lato || o.urto > 0) continue; o.urto = 1; if (o.fila) fai.striscio(o, lato); else fai.auto(o, lato); for (const p of o.sopra) cade(p, 3); }
  for (const o of auto) scivola(o, dt, st);
  // the waves
  for (const w of righe) { const s0 = w.L[0].s, s1 = w.L[w.L.length - 1].s;
    if (!w.on && corre && st.s > s0 - 11 && st.s < s1 && w.L[0].a === 0) { w.on = true; w.fronte = s0 - 1; w.n = 0; }
    if (w.on) { w.fronte = Math.min(Math.max(w.fronte + Math.max(st.v * 1.32, 30) * dt, st.s + 2), Math.max(st.s + 40, s0 + 1)); for (const o of w.L) if (o.a === 0 && !o.su && o.s <= w.fronte) { if (cade(o, 2.4)) { w.n++; conta++; const t = performance.now(); if (t - ultima > 42) { ultima = t; fai.nota(nota++); } } } if (w.fronte >= s1) { if (!w.sola) fai.fila(conta); if (!w.sola) conta = 0; sveglia(w); } }
    if (w.sola && corre) for (const b of bots) if (b.on && !(b.hy > 1.6) && Math.abs(b.s - w.L[1].s) < 4 && Math.abs(b.s - st.s) > 14) { for (const o of w.L) cade(o, 2.2); break; } }
  // each one falls, bounces a little on the next, and gets up again when the danger is over
  for (const o of gente) { if (!(o.a > 0) && !o.su) continue; let br = 1, en = 0; if (!o.su) { if (o.a < o.mx || o.w !== 0) { o.w += 9.5 * Math.sin(o.a + 0.15) * dt; o.a += o.w * dt; if (o.a >= o.mx) { if (!o.polv) { o.polv = true; fai.polvere?.(o); } o.a = o.mx; o.w = o.w > 1.2 ? -o.w * 0.26 : 0; } if (o.a < 0.03) o.a = 0.03; } o.giu += dt; if (o.giu > 2.6 && st.s > o.s + 7 || o.giu > 7 || st.s < A - 100) o.su = 0.001; }
    else { o.su = Math.min(1, o.su + dt / 0.5); const k = o.su, e = k * k * (3 - 2 * k); o.a = o.mx * (1 - e); br = 1 - e; en = e; if (k >= 1) { o.a = 0; o.su = 0; o.w = 0; o.polv = false; br = 0; en = 1; } }
    o.F.stato(o.i, o.f, en, o.a, br); }
}
