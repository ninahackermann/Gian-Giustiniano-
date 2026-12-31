// The course "villa": a dinner with a mystery, all inside a house, with karts as small as toys. It starts in the rain before the gate; then the hall, the long table laid for the dinner, the kitchen,
// the trapdoor and the slide to the cellar, the secret passage, the library, the attic, and a flight through the hall down to the ball room, where the culprit is found out.
// This file: which rooms are in the world and when, their doors, their light. The rooms themselves: villa_casa.js; who lives there and what happens: villa_vita.js.
import * as THREE from 'three';
import { roadY, worldAt, pathAt, sstep, lerp, clamp, SCENE, isMobile, camera } from './core.js';
import { stanza, via, riflessi, luceQui, sguardo, CU } from './villa_casa.js';
import { rumore } from './rumori.js';
import { vitaLoad, vitaStanza, vitaToglie, vitaTick, vitaVia } from './villa_vita.js';
import { ARCHI, passo } from './villa_indagine.js';
// id, from which metre of the race to which one it is in sight, where its light is the one of the karts
const CASE = [['giardino', -200, 188, -200, 112], ['salone', -200, 530, 112, 500], ['sala', 330, 1072, 500, 1050], ['cucina', 985, 1606, 1050, 1574], ['cantina', 1536, 2064, 1574, 2036], ['passaggio', 1850, 2676, 2036, 2646], ['biblioteca', 2560, 3256, 2646, 3232], ['soffitta', 2940, 3736, 3232, 3706], ['salone', 3640, 4014, 3706, 3990], ['ballo', 3900, 1e5, 3990, 1e5]].map(([id, da, a, la, lb]) => ({ id, da, a, la, lb, X: null, p: null })); const casa = (id, dopo = -1e9) => CASE.find(c => c.id === id && c.a > dopo)?.X;
// the doors: room (after which metre, for the hall that is crossed twice), leaves, which way they swing, open when the first kart is there, shut again at, how far, how quick, sound
const PORTE = [['giardino', 0, 'porta_d', 'porta_s', 1, 52, 1e9, 1.75, 3.2, 'portone'], ['salone', 0, 'sala_d', 'sala_s', 1, 440, 1e9, 1.7, 3.6, 'porta'], ['sala', 0, 'anta_d', 'anta_s', 1, 1006, 1e9, 1.9, 6, 'porta'], ['cucina', 0, 'anta_d', 'anta_s', 1, 1006, 1e9, 1.9, 6, ''], ['cucina', 0, 'botola_d', 'botola_s', 1, 1556, 1e9, 1.75, 5, 'legno'], ['passaggio', 0, 'libreria', '', 1, 2572, 1e9, 1.72, 2.6, 'legno'], ['salone', 3000, 'alto_d', 'alto_s', -1, 3636, 1e9, 1.8, 5, 'porta'], ['salone', 3000, 'gala_d', 'gala_s', 1, 3880, 1e9, 1.8, 3.4, 'portone']].map(([id, dopo, d, s, v, m, f, q, k, suono]) => ({ id, dopo, d, s, v, m, f, q, k, suono, a: 0, w: 0, x: false }));
let G = null, chiesto = null, fine = -1; const PRIMA = 620, INIZIO = 200; // how many metres before it is needed a room is fetched; the rooms that must be there at the start
const pausa = () => new Promise(ok => setTimeout(ok, 0)), carica = c => c.p ||= Promise.all([stanza(c.id, (c.da + c.a) / 2), vitaLoad().catch(e => console.warn('Villa gente', e))]).then(async ([X]) => { X.G.visible = false; vitaStanza(c.id, c.da > 3000, X); await pausa(); if (!c.p) { via(X); return X; } /* (the course has been left meanwhile) */ c.X = X; if (G) metti(c); return X; }).catch(e => { console.warn('Villa', c.id, e); setTimeout(() => { c.p = null; }, 1500); });
const metti = c => { G.add(c.X.G); SCENE.scopri(c.X.s, c.X.G); };
export const villaLoad = () => chiesto ||= Promise.all(CASE.filter(c => c.da < INIZIO).map(carica));
export const villaPronta = () => CASE.every(c => c.da >= INIZIO || c.X);
export function villaPosa(sc) { G = new THREE.Group(); G.name = 'villa'; sc.add(G); for (const c of CASE) if (c.X) metti(c); return true; }
export function villaVia() { vitaVia(); for (const c of CASE) { if (c.X) via(c.X); c.X = c.p = null; } G?.removeFromParent(); G = null; chiesto = null; for (const p of PORTE) { p.a = p.w = 0; p.x = false; } T0 = null; }
const L = { h: new THREE.Color(), g: new THREE.Color(), sun: new THREE.Color(), dir: new THREE.Vector3(0, 1, 0), fog: new THREE.Color(0x0a0806), si: 1.7, hi: 1.9, exp: 0.95, env: null, envI: 1, d: 0.0006, chiusa: true }; export const villaLuce = () => L;
const gira = (o, a) => { if (o) o.rotation.y = a; }, segui = (a, b, k, dt) => lerp(a, b, 1 - Math.exp(-dt * k)); let T0 = null, lampo = 0, prossimo = 6, tuono = -1; const NOTTE = new THREE.Color(0.27, 0.38, 0.56), gobba = (x, m, l) => { const q = (x - m) / l; return Math.exp(-q * q); };
// the storm: now and then a flash of two or three beats comes in at the windows, and after it the thunder
function temporale(dt, T) { if (T0 === null) { T0 = T; prossimo = T + 5; } if (T > prossimo) { lampo = 1; prossimo = T + 9 + Math.random() * 9; tuono = T + 0.5 + Math.random() * 1.4; } if (tuono > 0 && T > tuono) { rumore('tuono_lontano', 0.5, 0.92 + Math.random() * 0.16); tuono = -1; } lampo = Math.max(0, lampo - dt / 0.9); const f = lampo > 0 ? Math.max(gobba(1 - lampo, 0.08, 0.07), 0.7 * gobba(1 - lampo, 0.42, 0.16)) : 0; CU.uM.value.copy(NOTTE).multiplyScalar(1 + 5.5 * f); return f; }
export function villaTick(dt, T, st, bots, corre) { if (!G) return; const s = st.s; CU.uT.value = T;
  for (const c of CASE) { if (!c.p && s > c.da - PRIMA && s < c.a) carica(c); if (c.X) { const v = s > c.da && s < c.a; c.X.G.visible = v; if (v) sguardo(c.X, camera, T); if (s > c.a + 160 && !window.__ts) { vitaToglie(c.id, c.da > 3000); via(c.X); c.X = c.p = null; } } }
  const primo = Math.max(s, ...bots.map(b => b.s < s + 60 ? b.s : -1e9)); // the first kart opens the doors
  for (const p of PORTE) { const X = casa(p.id, p.dopo), su = primo > p.m && primo < p.f; if (su && !p.x && s > p.m - 160 && s < p.m + 160) { p.x = true; if (p.suono) rumore(p.suono, 0.6 * clamp(1.3 - Math.abs(s - p.m) / 160, 0.2, 1)); } p.w += ((su ? p.q : 0) - p.a) * p.k * p.k * dt - p.w * p.k * 1.15 * dt; p.a += p.w * dt; if (X) { gira(X.nodi[p.d], p.v * p.a); if (p.s) gira(X.nodi[p.s], -p.v * p.a); } }
  { const a = casa('sala'), b = casa('cucina'), k = !!b && s > 1000; for (const n of ['anta_d', 'anta_s']) { if (a?.nodi[n]) a.nodi[n].visible = !k; if (b?.nodi[n]) b.nodi[n].visible = k; } } // the swing doors belong to both rooms: only one pair is drawn
  if (corre && s > ARCHI.da && s < ARCHI.a) { const g = passo(st.u), k = clamp((s - ARCHI.da) / 44, 0, 1); if (g !== st.u) { st.u += (g - st.u) * (1 - Math.exp(-dt * (2 + 9 * k))); if (k === 1) st.u = g; } } // nobody goes through a pillar: the kart slips into the nearest arch
  temporale(dt, T);
  vitaTick(dt, T, st, k => !!(k === 'salone2' ? casa('salone', 3000) : k === 'salone' ? CASE[1].X : casa(k))?.G.visible, primo);
  const q = CASE.find(c => c.X && s >= c.la && s < c.lb) || CASE.find(c => c.X); if (q?.X) { luceQui(q.X, s, L); L.env = riflessi(q.X); L.envI = 0.12 + 0.36 * CU.uW.value; } }
