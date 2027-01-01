// The nest of «Cena con delitto»: the lost jewel of the Count. A great precious egg lies on the velvet cushion at the end of the ball room (baked in Blender: art/blender/nido_villa.py). While the kart
// stops, its two leaves part at the top, slide down and disappear inside the shell: the family was there all the time. At every chick that is born a locket opens on the ivory belt, with the cameo
// of one of the guests of the dinner.
import * as THREE from 'three';
import { cosaCotta } from './nido_cotto.js';
import { rumore } from './rumori.js';
import { SCENE } from './core.js';

const { sin, cos, PI, min, max, sqrt, atan2, hypot } = Math, UOVO = cosaCotta('nido_villa', { oro: 1 });
export const carica = UOVO.carica;
// the shape, as in nido_villa.py: LA along the egg (to the right of whoever looks), DE towards whoever looks; height of the axis, radius and half length of the shell; the axes of the five lockets
const LA = new THREE.Vector3(0.432, 0, 0.902), SU = new THREE.Vector3(0, 1, 0), DE = new THREE.Vector3(-0.902, 0, 0.432), YA = 2.80, GU = 3.85, LS = 4.72, CUSCINO = 0.42, er = x => sqrt(max(0, 1 - x * x)) * (1 - 0.15 * x) / 1.0112;
const MED = [
  [0.9971, 0, -0.074, -1.06, -0.0199, 0.9632, -0.2681, -1.0316, 0.0713, 0.2688, 0.9604, 3.6947],
  [0.9995, 0, 0.0276, -0.53, 0.0074, 0.9632, -0.2688, -1.0348, -0.0266, 0.2688, 0.9627, 3.7062],
  [0.9926, 0, 0.1202, 0, 0.0323, 0.9632, -0.2669, -1.0241, -0.1157, 0.2688, 0.9561, 3.668],
  [0.9786, 0, 0.2054, 0.53, 0.0552, 0.9632, -0.2631, -1.0005, -0.1979, 0.2688, 0.9425, 3.5834],
  [0.9583, 0, 0.2853, 1.06, 0.0767, 0.9632, -0.2577, -0.9643, -0.2747, 0.2688, 0.923, 3.4539]], CARDINE = -0.293;

// the shade on the velvet where the egg sinks in it: a soft ring along the line where they touch
let ombraM = null;
function ombra() { ombraM ||= new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -4 }); const N = 56, F = [[-0.35, 0.80], [0.0, 0.80], [0.30, 0.42], [0.80, 0.14], [1.60, 0]], p = [], c = [], I = [], d = YA - CUSCINO, giu = r => CUSCINO + 0.02 - 0.24 * min(1, max(0, (r - 4) / 2.5)) ** 1.5;
  for (const [f, a] of F) for (let i = 0; i <= N; i++) { const w = i / N * PI * 2; let x = sin(w) * 0.80 - 0.07, z = sqrt(max(0, (GU * er(x)) ** 2 - d * d)) * Math.sign(cos(w)) || 0; const l = x * LS, n = hypot(l * 0.8, z) || 1, X = l + f * l * 0.8 / n, Z = z + f * z / n, wx = X * LA.x + Z * DE.x, wz = X * LA.z + Z * DE.z; p.push(wx, giu(hypot(wx, wz)), wz); c.push(0.035, 0.0, 0.005, a); }
  for (let j = 0; j < F.length - 1; j++) for (let i = 0; i < N; i++) { const a = j * (N + 1) + i, b = a + N + 1; I.push(a, a + 1, b, a + 1, b + 1, b); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 4)); g.setIndex(I); const m = new THREE.Mesh(g, ombraM); m.material.side = THREE.DoubleSide; m.renderOrder = 1; return m; }

export function casa() { const g = new THREE.Group(), u = new THREE.Group(), segna = (o, n) => { o.userData = { keep: true, vivo: true }; o.name = 'villa_' + n; return o; }, uno = (o, k, n) => { const m = segna(UOVO.forma(k), n); o.add(m); return m; }; uno(g, 'solido', 'uovo'); g.add(segna(ombra(), 'ombra'));
  u.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(LA, SU, DE)); u.position.set(0, YA, 0); g.add(segna(u, 'assi')); uno(u, 'anta', 'anta0'); uno(u, 'anta', 'anta1').scale.z = -1;
  MED.forEach((q, i) => { const s = new THREE.Group(), M = new THREE.Matrix4().set(...q, 0, 0, 0, 1); M.decompose(s.position, s.quaternion, s.scale); u.add(segna(s, 'medaglione')); uno(s, 'sportello', 'sportello' + i).position.y = CARDINE; }); return g; }

// ---------- what happens (vivo: see famiglia.js) ----------
const dolce = x => (x = min(1, max(0, x)), x * x * x * (x * (x * 6 - 15) + 10)), APRE = 1.95, DURA = 2.05, GIU = 95.2 * PI / 180, SPORT = 2.45;
export function vivo({ par }) { const Q = {}; par.traverse(q => { if (q.name.startsWith('villa_')) Q[q.name.slice(6)] ||= q; }); if (!Q.anta1) return null; const eta = [-1, -1, -1, -1, -1]; let t = 0, k = 0, suona = 0, detto = 0, nati = 0;
  return {
    via() { SCENE.nati = nati = 0; eta.fill(-1); },
    suono(id) { if (id === 'nato' && nati < 5) { eta[nati++] = 0; SCENE.nati = nati; } },
    tick(_, dt, T, begun) { t += dt; if (t > APRE || begun) { if (!suona++) rumore('gioiello', 0.8); k = min(1, k + dt / DURA * (begun && k < 1 ? 2.4 : 1)); if (k > 0.4 && !begun && !detto++) SCENE.dici?.('Il gioiello scomparso!', '#b8142b', 1700); } const a = GIU * dolce(k); Q.anta0.rotation.x = a; Q.anta1.rotation.x = -a;
      for (let i = 0; i < 5; i++) { let q = eta[i]; if (q < 0) { Q['sportello' + i].rotation.x = 0; continue; } if (q === 0) rumore('scatto', 0.5, 1 + 0.05 * i); eta[i] = q += dt; const c = min(1, q / 0.55); Q['sportello' + i].rotation.x = SPORT * (q < 0.55 ? c * c * (1.6 - 0.6 * c) : 1 - 0.10 * Math.exp(-(q - 0.55) * 5) * Math.abs(sin((q - 0.55) * 13))); } } }; }
