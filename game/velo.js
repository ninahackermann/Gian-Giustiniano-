// What enters the picture while one drives does not pop up: for about a second it is mixed with what is behind it, more and more, until it is there.
// No surface is changed and no program is added: whatever is on its way in is kept aside while the solid things are drawn, and drawn after the sky, the far mountains and the far sea. The card itself mixes it in, by a number of its own
import * as THREE from 'three';
import { renderer, scene, camera } from './core.js';

const V = new Map(), R = new Map(), Q = [], gl = renderer.getContext(), nero = new THREE.Color(0, 0, 0), sotto = renderer.renderBufferDirect;
let vivo = false, ora = 0, fermo = false; const dolce = x => x * x * (3 - 2 * x);
// the far sea, drawn before them as well: from three hundred metres on it hides everything under it, so drawing it twice changes nothing
const G = new THREE.Group(); G.name = 'veli'; let mare = null, segno = null, M = null; // segno: the place, in the order of the picture, where they are drawn: after the far mountains (-2)
export function veloMare(water) { M = water.material; const P = water.geometry.attributes.position, I = water.geometry.index.array, L = [], lontano = new THREE.BufferGeometry(); for (let i = 0; i < I.length; i += 3) if (Math.min(...[0, 1, 2].map(k => Math.hypot(P.getX(I[i + k]), P.getZ(I[i + k])))) > 335) L.push(I[i], I[i + 1], I[i + 2]); lontano.setAttribute('position', P); lontano.setIndex(L); lontano.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 9000);
  const pezzo = (dove, ordine) => { const m = new THREE.Mesh(lontano, M); m.frustumCulled = false; m.visible = false; m.renderOrder = ordine; dove.add(m); return m; };
  mare = pezzo(water, -1.5); mare.onBeforeRender = () => { M.depthWrite = true; }; mare.onAfterRender = () => { M.depthWrite = false; }; /* (the great sea asks again for itself) */ scene.add(G); segno = pezzo(G, -1); }
renderer.renderBufferDirect = function (cam, sc, g, m, o, gr) { if (o === segno && segno) { scarica(cam, sc); return; } if (cam === camera && V.size && !m.transparent && V.has(o)) { Q.push([g, m, o, gr]); return; } sotto.call(this, cam, sc, g, m, o, gr); };
// (three believes that a solid thing is not mixed at all, and does not touch the switch)
function scarica(cam, sc) { const S = renderer.state; for (const [g, m, o, gr] of Q) { o.onBeforeRender(renderer, sc, cam, g, m, gr); S.setBlending(THREE.CustomBlending, THREE.AddEquation, THREE.ConstantAlphaFactor, THREE.OneMinusConstantAlphaFactor, THREE.AddEquation, THREE.ZeroFactor, THREE.OneFactor, nero, V.get(o)?.k ?? 1, false); S.setBlending(THREE.NoBlending); gl.enable(gl.BLEND); sotto.call(renderer, cam, sc, g, m, o, gr); gl.disable(gl.BLEND); o.onAfterRender(renderer, sc, cam, g, m, gr); } Q.length = 0; }
const andato = (o, q) => { R.delete(o); o.matrixWorldAutoUpdate = q.a; o.matrixWorld.copy(q.m); q.via(); };

// this thing has just been let in (what is see-through by itself is small, a glow or a pane: it is simply there)
const piena = o => !!o.material && (o.isMesh || o.isPoints || o.isLine) && ![].concat(o.material).every(m => m.transparent), gira = (q, su, via) => { if (q.su !== su) { q.su = su; q.t = 1 - q.t; } q.via = via; };
export function sfuma(o, sec = 1.2) { const q = V.get(o); if (q) { gira(q, true); return; } if (!vivo || !piena(o)) return; V.set(o, { t: 0, d: sec, k: 0, su: true }); segno.visible = true; }
// and this one has to go: away(), when nothing of it is left
export function svanisce(o, sec, via) { const q = V.get(o); if (q) { gira(q, false, via); return; } if (!vivo || !piena(o)) { via(); return; } V.set(o, { t: 0, d: sec, k: 1, su: false, via }); segno.visible = true; }
// this one goes: it is still drawn for a while, exactly as big on the screen but a little farther away, so that whoever takes its place comes in over it. via(): when nobody sees it any more
export function resta(o, sec, via, piu = 0.02) { if (!vivo) { via(); return; } const q = R.get(o); if (q) { q.t = 0; return; } R.set(o, { t: 0, d: sec, via, e: 1 + piu, m: o.matrixWorld.clone(), a: o.matrixWorldAutoUpdate }); o.matrixWorldAutoUpdate = false; }
// the same thing with another shape: the new one comes in over the old one
export function scambia(o, g, sec = 0.7) { const g0 = o.geometry; if (g0 === g) return; o.geometry = g; if (!vivo || !o.visible || !(o.layers.mask & 1) || V.has(o) || !g0.attributes.position || [].concat(o.material).some(m => m.transparent)) return;
  const c = o.isInstancedMesh ? new THREE.InstancedMesh(g0, o.material, 0) : new THREE.Mesh(g0, o.material); if (o.isInstancedMesh) { c.instanceMatrix = o.instanceMatrix; c.instanceColor = o.instanceColor; c.count = o.count; c.boundingSphere = o.boundingSphere; } c.receiveShadow = o.receiveShadow; c.renderOrder = o.renderOrder; c.frustumCulled = o.frustumCulled; c.matrixAutoUpdate = false; c.matrixWorld.copy(o.matrixWorld); c.parent = G; G.children.push(c); /* (not given back at the end: its places are those of the thing) */
  sfuma(o, sec); resta(c, sec, () => { const i = G.children.indexOf(c); if (i >= 0) G.children.splice(i, 1); }, 0.004); }
// and a whole group in the place of another (the palaces with all their shutters in the place of the plain ones): who comes in, and who goes when it is no longer seen
export function cambioDi(entra, esce, sec = 0.8) { for (const o of entra) { o.userData.fuori = false; if (!o.visible) { o.visible = true; if (o.layers.mask & 1) sfuma(o, sec); } } for (const o of esce) { o.userData.fuori = true; if (!o.visible) continue; if (o.layers.mask & 1) resta(o, sec, () => { if (o.userData.fuori) o.visible = false; }); else o.visible = false; } }
// a scene that switches itself on when the kart comes near (a flock, a row of balloons, a crowd) comes in softly too: who was hidden in the last picture, and is here now, big and not under one's nose
const acceso = new WeakMap(), pos = new THREE.Vector3(), Bx = new THREE.Box3(), SF = new THREE.Sphere();
function entrata(o) { const c = camera.position; o.traverseVisible(m => { const g = m.geometry; if (!(m.isMesh || m.isPoints || m.isLine) || !(m.layers.mask & 1) || !g?.attributes.position || V.has(m) || !piena(m)) return; if (!g.boundingSphere) g.computeBoundingSphere(); m.updateWorldMatrix(true, false); let r = g.boundingSphere.radius;
  if (m.isInstancedMesh) { const e = m.instanceMatrix.array; let k = 0; Bx.makeEmpty(); for (let i = 0; i < m.count * 16; i += 16) { const q = Math.hypot(e[i], e[i + 1], e[i + 2]); if (q < 1e-3) continue; k = Math.max(k, q); Bx.expandByPoint(pos.set(e[i + 12], e[i + 13], e[i + 14])); } if (!k) return; Bx.getBoundingSphere(SF); SF.radius += r * k; r *= k; } else SF.copy(g.boundingSphere); SF.applyMatrix4(m.matrixWorld); if (r * m.matrixWorld.getMaxScaleOnAxis() > 1 && SF.center.distanceTo(c) - SF.radius > 14) sfuma(m, 0.6); }); }
const visto = o => { const v = o.visible, p = acceso.get(o); if (p !== v) { acceso.set(o, v); if (v && p === false && vivo) entrata(o); } return v; };
function chiAppare() { for (const o of scene.children) if (o !== G && !o.isLight && visto(o) && o.children.length && o.children.length < 200) for (const q of o.children) visto(q); }
// in every frame, just before the picture
export function veloTick(si) { const t = performance.now(), dt = fermo ? 0 : Math.min(0.05, Math.max(0, (t - ora) / 1000)); ora = t; if (!segno) return; if (vivo && !si) { for (const [o, q] of V) { V.delete(o); q.via?.(); } for (const [o, q] of R) andato(o, q); } vivo = si; chiAppare();
  for (const [o, q] of V) { q.t += dt / q.d; if (q.t >= 1) { V.delete(o); q.via?.(); } else q.k = dolce(q.su ? q.t : 1 - q.t); } segno.visible = V.size > 0; mare.visible = V.size > 0 && M.uniforms.uAl.value > 0.98;
  const c = camera.position; for (const [o, q] of R) { q.t += dt / q.d; if (q.t >= 1) { andato(o, q); continue; } const e = o.matrixWorld.elements, m = q.m.elements, k = q.e; for (let i = 0; i < 12; i++) e[i] = m[i] * k; e[12] = c.x + (m[12] - c.x) * k; e[13] = c.y + (m[13] - c.y) * k; e[14] = c.z + (m[14] - c.z) * k; } }
export const veloStato = si => { if (si !== undefined) fermo = si; return [V.size, R.size]; };
