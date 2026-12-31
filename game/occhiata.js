// The first time the graphics card draws a thing it has to finish its work on it (its points, its program, the way the two go together): ten or twenty thousandths of a second for some, and the picture stops.
// So everything is drawn once as soon as it exists, on a single point of the screen and a few things at a time, just before the real picture covers that point:
// also what still waits hidden, like a scene further on or somebody who comes out only at the end
import * as THREE from 'three';
import { renderer, scene } from './core.js';
import { provaMista } from './velo.js';

const STRATO = 29, coda = [], note = new Set(), occhio = new THREE.PerspectiveCamera(), disegnabile = o => o.isMesh || o.isPoints || o.isLine || o.isSprite;
export const nuova = g => !(g.madre || g)._listeners?.dispose?.length; // its points have never been sent to the card
const forme = new WeakMap(), forma = g => { let k = forme.get(g); if (k === undefined) { const A = g.attributes; k = ''; for (const n in A) { const a = A[n]; k += n + a.itemSize + (a.array ? a.array.constructor.name[0] + a.array.BYTES_PER_ELEMENT : '') + (a.normalized ? 'n' : ''); } forme.set(g, k); } return k; };
// how a thing is drawn: its program and the kind of its points; null: the program is not ready yet
const modi = o => [].concat(o.material).map(m => { const p = m && renderer.properties.get(m).currentProgram; return p && p.isReady() ? p.id + forma(o.geometry) + (o.isInstancedMesh ? 'i' : '') + (o.castShadow ? 'o' : '') : null; });

// everything drawable in this group waits for its turn (what the card already knows is skipped when its turn comes)
export function daVedere(radice) { radice.traverse(o => { if (disegnabile(o)) coda.push(o); }); }
export const daVedereUno = o => { coda.push(o); };
// these have just been drawn
export function giaVisti(radice) { const giro = o => { if (!o.visible) return; if (disegnabile(o)) for (const k of modi(o)) if (k) note.add(k); for (const f of o.children) giro(f); }; giro(radice); }
export const occhiateVia = () => { coda.length = 0; };
export const occhiateQuante = () => coda.length;

// one glance: a handful of things, with one new program at most
function una(camera, quante, punti) {
  const G = []; let p = 0, n = 0; while (coda.length && G.length < quante && p < punti && n < 1) {
    const o = coda.pop(); let r = o; while (r.parent) r = r.parent; if (r !== scene || o.layers.mask === 1 << 30 || !o.layers.mask || !o.geometry?.attributes.position) continue; /* (it has gone, or the guard is still looking after it, or somebody else is drawn in its place) */
    const K = modi(o); if (K.some(k => !k)) continue; const nu = K.filter(k => !note.has(k)); if (!nu.length && !nuova(o.geometry)) continue; for (const k of nu) note.add(k); n += nu.length; p += o.geometry.attributes.position.count; G.push(o); }
  if (!G.length) return false;
  const O = G.map(o => [o, o.frustumCulled, o.layers.mask, o.count]), V = [], R = new Set(), L = []; for (const o of G) { o.frustumCulled = false; o.layers.enable(STRATO); if (o.isInstancedMesh && !o.count && o.instanceMatrix.count) o.count = 1; for (let q = o; q !== scene; q = q.parent) { if (!q.visible && !V.includes(q)) V.push(q); if (q.parent === scene) R.add(q); } }
  const luci = o => { if (!o.visible) return; if (o.isLight && o.layers.test(camera.layers)) { L.push([o, o.layers.mask]); let q = o; while (q.parent !== scene) q = q.parent; R.add(q); } for (const f of o.children) luci(f); }; for (const o of scene.children) luci(o); /* the same lamps as in the real picture, wherever they are: with one less every program would have to be made again */
  occhio.copy(camera, false); occhio.layers.set(STRATO); const tutti = scene.children, ac = renderer.autoClear; for (const q of V) q.visible = true; for (const [o] of L) o.layers.enable(STRATO); scene.children = tutti.filter(o => R.has(o)); renderer.setScissor(0, 0, 1, 1); renderer.setScissorTest(true); renderer.autoClear = false;
  try { provaMista(true); /* (also as it is drawn while it comes in: velo.js) */ renderer.render(scene, occhio); } catch (e) { console.warn('Occhiata', e); } finally { provaMista(false); scene.children = tutti; renderer.setScissorTest(false); renderer.autoClear = ac; for (const [o, f, m, c] of O) { o.frustumCulled = f; o.layers.mask = m; if (o.isInstancedMesh) o.count = c; } for (const q of V) q.visible = false; for (const [o, m] of L) o.layers.mask = m; }
  return true;
}
// in every frame: ms = how long it may take (0: one glance at most); true: something is still waiting
export function occhiata(camera, ms = 0, quante = 8, punti = 24000) { if (!coda.length) return false; const t0 = performance.now(); do if (!una(camera, quante, punti)) break; while (performance.now() - t0 < ms); return coda.length > 0; }
// behind the words of a start: all of it, in short steps, as long as there is time
export async function occhiate(camera, tempo) { const t0 = performance.now(); while (occhiata(camera, 12) && performance.now() - t0 < tempo) await new Promise(ok => setTimeout(ok, 0)); }
