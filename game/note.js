// Musical notes that leave the instruments when we go by and dance up into the sky: a quaver, two quavers holding hands, a treble clef. They swing left
// and right in time with the music, jump on the beat, fly along with the kart for a while and go out up there. Few at a time, so that the sky stays
// clear. Three draws for all of them. Model: art/blender/orchestra_jazz.py
import * as THREE from 'three';
import { worldAt, roadY, clamp } from './core.js';
import { loadModel, cartoon } from './modelli.js';

const FORME = ['croma', 'coppia', 'chiave'], N = 9, COLORI = [0xffcf20, 0xff5a50, 0x7cc4f8, 0xfff0c8].map(c => new THREE.Color(c)), V = THREE.Vector3; // at most nine of each shape
const notaM = cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.25 }), 0.62, 0.9);
let chiesto = null, dati = null, G = null, L = [], giro = 0, T = 0;
export const noteLoad = () => chiesto ||= loadModel('jazz_note').then(d => { dati = d; }).catch(e => { chiesto = null; throw e; });
export function noteVia(sc) { if (!G) return; sc.remove(G); for (const m of G.children) m.dispose(); G = null; L = []; }
export function notePosa(sc) { noteVia(sc); if (!dati) return false; G = new THREE.Group(); L = []; const zero = new THREE.Matrix4().makeScale(0, 0, 0);
  for (const f of FORME) { const geo = dati.groups.find(g => g.part === f).geo; if (!geo.attributes.position.version) geo.attributes.position.needsUpdate = true; /* (always near: without this vista.js gives them the coarse shape while none is in the air, and they are born as splinters) */ const m = new THREE.InstancedMesh(geo, notaM, N); m.frustumCulled = false; m.userData.keep = true; for (let i = 0; i < N; i++) { m.setMatrixAt(i, zero); m.setColorAt(i, COLORI[0]); L.push({ m, i, on: 0 }); } G.add(m); } G.visible = false; sc.add(G); return true; }
// n golden quavers that stay where they are put (the ones to catch in the air, tamburi.js); null as long as the shapes are on their way
export function notaOro(n) { if (!dati) return null; const geo = dati.groups.find(g => g.part === 'croma').geo, m = new THREE.InstancedMesh(geo, notaM, n), z = new THREE.Matrix4().makeScale(0, 0, 0); for (let i = 0; i < n; i++) { m.setMatrixAt(i, z); m.setColorAt(i, COLORI[0]); } m.frustumCulled = false; m.userData.keep = m.userData.vivo = true; return m; }
// a note leaves the point (s, u, y above the road). v: how fast it flies along the road; verso: where it goes, across; su: how high; k: how big
export function nota(s, u, y, { v = 18, verso = 0, su = 13, k = 1.5, dura = 3.6, oro = false } = {}) { if (!G) return; const f = giro++ * 5 % 3, o = L.slice(f * N, f * N + N).find(q => !q.on); if (!o) return; Object.assign(o, { on: 1, t: 0, s, u, y, v, verso, su, k, dura, f: (giro * 0.37) % 1 }); o.m.setColorAt(o.i, COLORI[oro ? 0 : (giro * 3 + (giro >> 2)) % 4]); o.m.instanceColor.needsUpdate = true; }

const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(0, 0, 0, 'YXZ'), S = new V(), P = new V(), dolce = x => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); };
export function noteTick(dt, b, camera) { if (!G) return; T += dt; let vive = 0; const e = camera.matrixWorld.elements, yaw = Math.atan2(e[8], e[10]);
  for (const o of L) { if (!o.on) { if (o.era) { o.era = 0; o.m.setMatrixAt(o.i, M.makeScale(0, 0, 0)); o.m.instanceMatrix.needsUpdate = true; } continue; } o.t += dt; const a = o.t / o.dura; if (a >= 1) { o.on = 0; o.era = 1; continue; } vive++; o.era = 1;
    const w = b + o.f * 0.5, dondola = Math.sin(Math.PI * w), hop = Math.abs(Math.cos(Math.PI * w)), nasce = Math.min(1, o.t / 0.45), apre = nasce < 1 ? 1 + 2.2 * (nasce - 1) ** 3 + 1.2 * (nasce - 1) ** 2 : 1, z = o.k * apre * (1 - dolce((a - 0.80) / 0.20)); // it pops out, dances, and at the end it becomes small
    const s = o.s + o.v * o.t, p = worldAt(s, o.u + (o.verso - o.u) * dolce(a * 1.35) + 1.5 * dolce(o.t) * Math.sin(Math.PI * w / 2 + o.f * 6.28)); P.set(p.x, roadY(s) + o.y + o.su * (1 - (1 - a) ** 1.7) + 0.55 * hop, p.z); const tira = 0.13 * (1 - 2 * hop);
    o.m.setMatrixAt(o.i, M.compose(P, Q.setFromEuler(E.set(0, yaw + 0.45 * Math.sin(Math.PI * w / 2 + o.f * 9), -0.36 * dondola)), S.set(z * (1 + tira), z * (1 - tira), z))); o.m.instanceMatrix.needsUpdate = true; }
  G.visible = vive > 0; }
export const noteProva = () => L.filter(o => o.on).length;
