// The course "villa": a dinner with a mystery, all inside a house, with karts as small as toys. It starts in the rain before the gate; then the hall, the long table laid for the dinner, the kitchen,
// the trapdoor and the slide to the cellar, the secret passage, the library, the attic, and a flight through the hall down to the ball room, where the culprit is found out.
// This file: which rooms are in the world and when, their doors, their light. The rooms themselves: villa_casa.js; the story: villa_storia.js.
import * as THREE from 'three';
import { roadY, worldAt, pathAt, sstep, lerp, clamp, SCENE, isMobile } from './core.js';
import { stanza, via, riflessi, luceQui, CU } from './villa_casa.js';
// id, from which metre of the race to which one it is in sight, where its light is the one of the karts
const CASE = [['sala', 330, 1072, 496, 1050]].map(([id, da, a, la, lb]) => ({ id, da, a, la, lb, X: null, p: null }));
let G = null, chiesto = null, fine = -1; const PRIMA = 620; // how many metres before it is needed a room is fetched
const carica = c => c.p ||= stanza(c.id, (c.da + c.a) / 2).then(X => { c.X = X; X.G.visible = false; if (G) metti(c); return X; }).catch(e => { console.warn('Villa', c.id, e); setTimeout(() => { c.p = null; }, 1500); });
const metti = c => { G.add(c.X.G); SCENE.scopri(c.X.s, c.X.G); };
export const villaLoad = () => chiesto ||= Promise.all(CASE.filter(c => c.da < PRIMA).map(carica));
export const villaPronta = () => CASE.every(c => c.da >= PRIMA || c.X);
export function villaPosa(sc) { G = new THREE.Group(); G.name = 'villa'; sc.add(G); for (const c of CASE) if (c.X) metti(c); return true; }
export function villaVia() { for (const c of CASE) { if (c.X) via(c.X); c.X = c.p = null; } G?.removeFromParent(); G = null; chiesto = null; }
const L = { h: new THREE.Color(), g: new THREE.Color(), sun: new THREE.Color(), dir: new THREE.Vector3(0, 1, 0), fog: new THREE.Color(0x0a0806), si: 1.7, hi: 1.9, exp: 0.95, env: null, envI: 1, d: 0.0006, chiusa: true }; export const villaLuce = () => L;
const gira = (o, a) => { if (o) o.rotation.y = a; }, segui = (a, b, k, dt) => lerp(a, b, 1 - Math.exp(-dt * k)); const porte = { cucina: 0 };
export function villaTick(dt, T, st, bots) { if (!G) return; const s = st.s; CU.uT.value = T;
  for (const c of CASE) { if (!c.p && s > c.da - PRIMA && s < c.a) carica(c); if (c.X) { const v = s > c.da && s < c.a; c.X.G.visible = v; if (s > c.a + 160 && !window.__ts) { via(c.X); c.X = c.p = null; } } }
  const primo = Math.max(s, ...bots.map(b => b.s < s + 60 ? b.s : -1e9)); // the first kart opens the doors
  porte.cucina = segui(porte.cucina, primo > 1008 && s < 1070 ? 1.9 : 0, 5, dt); const sala = CASE[0].X; if (sala) { gira(sala.nodi.anta_d, porte.cucina); gira(sala.nodi.anta_s, -porte.cucina); }
  const q = CASE.find(c => c.X && s >= c.la && s < c.lb) || CASE.find(c => c.X); if (q?.X) { luceQui(q.X, s, L); L.env = riflessi(q.X); L.envI = 0.12 + 0.36 * CU.uW.value; } }
