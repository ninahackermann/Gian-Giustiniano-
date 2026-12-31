// Four ways through the witch's house (Marzapane): straight on, towards her; up on the gallery, that runs over the hall and ends in a slide of icing; down into the cellar of the jams, where she
// keeps her treasure; and a secret one, behind a shelf of jars that sinks into the floor. Whoever keeps to the edge of the road in the right place is taken along.
// game.js asks here where a way runs, how high it is, how wide. The same numbers are in art/blender/dolci_casa.py (Usu, Ysu, Ugi, Ygi, Ula), that builds the floors under the wheels.
import * as THREE from 'three';
import { worldAt, pathAt, roadY, sstep, lerp, clamp, isMobile, DOLCI as D } from './core.js';
import { chunks } from './world.js';
import { materiePronte, pezzo, dolceM, casaM } from './dolci_materie.js';
import { SCENE } from './dolci.js'; import { makeMillet } from './actors.js'; import { molla } from './moto.js';

const CZ = D.casa[0], PI = Math.PI, sm = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); }, tra = (z, a, b, l) => sm((z - a) / l) - sm((z - b) / l);
const dolce = t => { t = clamp(t, 0, 1); return t < 0.25 ? 8 / 3 * t * t : t > 0.75 ? 1 - 8 / 3 * (1 - t) ** 2 : 4 / 3 * (t - 0.125); }, scala = z => 9.5 * (dolce((z - 54) / 40) - dolce((z - 172) / 40));
// a: where it begins, b: where it is back on the road, l: on which side, largo: how far from its middle one may go, alto: how high one may jump. U: how far across, Y: how high, A: how much it turns away from the road, P: its slope, K: metres of road for each metre driven
const via = (nome, a, b, l, largo, alto, u, y) => { const U = s => u(s - CZ), Y = s => y(s - CZ), A = s => Math.atan((U(s + 1) - U(s - 1)) / 2), P = s => (Y(s + 1) - Y(s - 1)) / 2; return { nome, a: CZ + a, b: CZ + b, l, largo, base: largo, alto, U, Y, A, P, K: s => Math.cos(A(s)) * Math.cos(Math.atan(P(s))) }; };
export const VIE = {
  su: via('su', 4, 254, 1, 2.5, 9, z => 8.5 + 12 * tra(z, 12, 206, 48) - 2.5 * sm((z - 212) / 40), scala),
  giu: via('giu', 4, 254, -1, 2.5, 3.2, z => -8.5 - 12 * tra(z, 12, 206, 48) + 3.6 * tra(z, 92, 148, 26) + 2.5 * sm((z - 212) / 40), z => -scala(z)),
  lato: via('lato', 68, 190, 1, 1.9, 4.4, z => 8.5 + 12.1 * (sm((z - 84) / 34) - sm((z - 150) / 40)) - 2.5 * sm((z - 154) / 34), () => 0) };
const TUTTE = [VIE.su, VIE.giu, VIE.lato], BOCCA = { su: [4, 34], giu: [4, 34], lato: [66, 99] };

let X = null; // what moves: the shelf, the chest
const giro = { x: 0, v: 0 }; // how much the kart is turned away from the road: on a spring
// is the kart on one of the ways? (0, or the way) — on the first metres one may still change one's mind
export function vieDentro(st, corre, dt) { const s = st.s, z = s - CZ; let w = st.tg || 0; if (!X || !corre || z < 0 || z > 256) w = 0;
  else if (w) { if (s > w.b || s < w.a - 4 || w !== VIE.lato && z < 28 && (st.steer || 0) * w.l < -0.35 && (st.u - w.U(s)) * w.l < -1.6) w = 0; }
  else if (!st.glide || st.fly && st.hopY < 5) for (const q of TUTTE) { const m = BOCCA[q.nome]; if (z > m[0] && z < m[1] && st.u * q.l > Math.max(7.2, Math.abs(q.U(s)) - 4.4) && (q !== VIE.lato || X.k > 0.6)) { w = q; X.marg = Math.max(0, Math.abs(st.u - q.U(s)) - q.base); if (X.scelta !== q) { X.scelta = q; X.nuova = true; } break; } }
  if (w) { X.marg = Math.max(0, X.marg - 6 * dt); w.largo = w.base + X.marg; } // (who comes in late is wider of the middle, and is drawn in without a jerk)
  st.tg = w; giro.x = st.tgA || 0; st.tgA = Math.abs(giro.x) < 1e-4 && !w ? giro.v = 0 : molla(giro, w ? w.A(s) : 0, 15, dt); return w; }
// the karts that fly must still go through the door, stay between the walls and under the beams; in the oven a little lower
export function casaVolo(st, dt) { const s = st.s, z = s - CZ, H = z > -170 && z < D.camino - CZ ? z < -16 ? lerp(46, 12, sstep(-170, -16, z)) : lerp(12, 9, sstep(236, 256, z)) : 99; if (st.hopY > H) { st.hopY = Math.max(H, st.hopY - 34 * dt); st.hopV = Math.min(st.hopV, 0); }
  const L = s > CZ - 96 && s < D.forno[1] + 34 ? lerp(46, 12.6, sstep(CZ - 96, CZ - 14, s)) : 99; if (Math.abs(st.u) > L) { st.u = clamp(st.u, -L, L); if (st.uv * st.u > 0) st.uv = 0; } }
// of the rivals one goes up and one goes down; the others keep to the road. The ways are narrow: whoever finds the player already there, just ahead, stays on the road, and if they are in it together she lets the player have some room (never between you and your own view)
let chiSu = 1, chiGiu = 3;
export function vieRivale(b, st, dt) { const z = b.s - CZ, d = b.s - st.s, w = z < -40 || z > 254 ? null : b.k === chiSu ? VIE.su : b.k === chiGiu ? VIE.giu : null, mia = st.tg === w; if (!w || !b.tg && (z > 26 || mia && d < 0)) { b.tg = 0; return null; } if (z > 3) b.tg = w;
  if (b.tg && mia && d > -17 && d < 9) b.v = lerp(b.v, d < 1 ? Math.max(16, Math.min(b.v, st.v - 0.7 * (17 + d))) : Math.max(b.v, st.v + 0.6 * (9 - d)), 1 - Math.exp(-dt * 3.5)); return z < 8 ? lerp(b.u, w.l * 8.3, sstep(-40, -4, z)) : w.U(b.s + 2.5); }

const wa = new THREE.Vector3(), wb = new THREE.Vector3(), tp = {}, caso = (a, b) => a + Math.random() * (b - a);
const FORZ = { x: -12.9, y: -9.5, z: 158 }, NOTE = [784, 988, 1175, 1319, 1568, 1760, 1976, 2349];
const punto = (x, y, z, o = wa) => { o.set(x, y, z); return X.g.localToWorld(o); };
// the millet of the ways: [metre in the house, how far from the middle of the way, the way]
const SPIGHE = [...Array.from({ length: 9 }, (_, i) => [100 + i * 8.4, 1.5 * Math.sin(i * 0.9), 'su']), ...Array.from({ length: 5 }, (_, i) => [98 + i * 9, 1.3 * Math.sin(i * 1.3 + 1), 'giu'])]; let posate = 0;
function semina() { if (posate >= SPIGHE.length) return; const [z, d, n] = SPIGHE[posate], s = CZ + z, g = chunks.get(Math.floor(s / 160)); if (!g || !g.userData.items) return; /* one at a time, as soon as its stretch of road is there */
  const w = VIE[n], u = w.U(s) + d, h = w.Y(s) + 1.15, m = makeMillet(true); worldAt(s, u, wa); m.position.set(wa.x, roadY(s) + h, wa.z); g.add(m); const it = { kind: 'millet', m, s, u, air: h }; g.userData.items.push(it); posate++; }

function daCapo(quanti = 4) { X.k = X.v = X.marg = 0; X.apri = 0; X.scelta = null; X.nuova = false; X.f = -1; X.dato = X.slitta = X.visto = false; X.nota = -1; X.rombo = false; X.dono = Math.random(); chiSu = (Math.random() * quanti) | 0; chiGiu = (chiSu + 1 + ((Math.random() * (quanti - 1)) | 0)) % quanti; }
SCENE.push({
  posa(G) { if (!materiePronte() || !pezzo('casa_cantina')) return; const g = new THREE.Group(), m = (n, mat, p = '') => { const e = pezzo(n, p), o = new THREE.Mesh(e, mat); e.attributes.position.version ||= 1; o.receiveShadow = true; o.userData.keep = true; g.add(o); return o; }; worldAt(CZ, 0, wa); pathAt(CZ + 60, tp); g.position.set(wa.x, roadY(CZ + 60), wa.z); g.rotation.y = tp.h; g.userData.nome = 'vie';
    X = { g, sc: m('casa_dentro', casaM(), 'scaffale'), ca: m('casa_cantina', casaM()), fo: m('forziere', dolceM()), co: m('forziere', dolceM(), 'coperchio'), sv: 1e9 }; X.fo.position.set(FORZ.x, FORZ.y, FORZ.z); X.fo.rotation.y = -0.42; const p = pezzo('forziere', 'coperchio').userData.piv; X.fo.add(X.co); X.co.position.fromArray(p); G.add(g); posate = 0; daCapo(); },
  via() { X = null; posate = 0; },
  tick(dt, T, st, bots, fase, car, cam, H) { if (!X) return; const s = st.s, z = s - CZ, corre = fase === 'race'; if (s < X.sv - 400) { daCapo(Math.max(2, bots.length)); posate = SPIGHE.length; for (const [zz] of SPIGHE) if (!chunks.get(Math.floor((CZ + zz) / 160))) posate = 0; } X.sv = s; if (z < -700) { posate = 0; } else if (z < 90) semina();
    X.g.visible = z > -170 && z < 262; if (!X.g.visible) return; const w = st.tg; X.sc.visible = z < 170; X.ca.visible = z > -30 && z < 222 && (w === VIE.giu || z < 84 || z > 150); X.fo.visible = X.ca.visible && z < 172;
    if (X.nuova) { X.nuova = false; H.suona(w === VIE.lato ? 'attraverso' : 'legno', 0.5) || H.beep(330, 660, 0.14, 0.05, 'triangle'); H.buzz(12); }
    // the shelf: it sinks for whoever keeps to the left edge, and comes up again behind them
    const vuole = corre && !w && z > 50 && z < 108 && st.u > 6.4 || w === VIE.lato && z < 122 || X.apri > 0 && z < 118; if (vuole && !X.rombo) { X.rombo = true; H.suona('scaffale', 0.8) || (H.beep(74, 46, 0.8, 0.10, 'sawtooth'), H.soffio(0.16, 0.7, 260, 120)); }
    X.apri = vuole ? 0.4 : Math.max(0, X.apri - dt); if (!vuole && X.k < 0.02) X.rombo = false; X.k = clamp(X.k + dt * (vuole ? 1.9 : -0.9), 0, 1); { const q = X.k * X.k * (3 - 2 * X.k); X.sc.position.set(q > 0 && q < 1 ? 0.05 * Math.sin(T * 47) : 0, -8.75 * q, 0); }
    if (X.k > 0.05 && X.k < 0.95 && Math.random() < dt * 26) H.emit(punto(caso(15, 17), 0.2, caso(92, 110)), wb.set(caso(-1.5, 1.5), caso(0.6, 1.8), caso(-1.5, 1.5)), 0xe8d2b0, caso(0.7, 1.2), 0.8, false, 0.4);
    if (w === VIE.lato && z > 116 && z < 160) { const n = Math.floor((z - 116) / 5.5); if (n !== X.nota) { X.nota = n; H.suona('barattoli', 0.35, 0.9 + 0.06 * n) || H.nota(NOTE[n % 8], 0.22, 0.045); } if (!X.visto) { X.visto = true; H.segna('segreto', 400); H.evento('segreto'); } }
    // up: once on the gallery, and down the slide
    if (w === VIE.su) { if (z > 98 && !X.visto) { X.visto = true; H.segna('ballatoio', 200); } if (z > 175 && !X.slitta) { X.slitta = true; H.turbo(1.15, 44); H.suona('scivolo', 0.7) || H.soffio(0.3, 0.9, 900, 3200); } }
    // down: the treasure. It opens as one comes near, and gives something by lot
    if (w === VIE.giu && z > 122 && X.f < 0) { X.f = 0; H.suona('sportello', 0.5) || H.beep(180, 320, 0.3, 0.05, 'triangle'); } if (X.f >= 0) X.f += dt; { const a = X.f < 0 ? 0 : sstep(0, 0.45, X.f) + 0.10 * Math.exp(-X.f * 4) * Math.sin(X.f * 16); X.co.rotation.x = -1.95 * a; }
    if (X.f > 0.2 && X.f < 1.1 && Math.random() < dt * 40) H.emit(punto(FORZ.x + caso(-1.4, 1.4), FORZ.y + 2.3, FORZ.z + caso(-0.8, 0.8)), wb.set(caso(-3, 1), caso(5, 9), caso(-7, 0)), Math.random() < 0.6 ? 0xffd060 : 0xffd2e6, caso(0.4, 0.8), 0.9, true, 11, true);
    if (w === VIE.giu && z > 150 && !X.dato) { X.dato = true; H.segna('tesoro', 250); H.evento('tesoro'); H.suona('monete', 0.8) || [1568, 2093, 2637, 3136].forEach((f, i) => H.nota(f, 0.16, 0.05, i * 70)); if (X.dono < 0.5 && H.dono()) H.spighe(2); else { H.spighe(X.dono > 0.88 ? 10 : 6); H.turbo(1.1); } } },
});
