// Less work for the processor of a phone, and the same picture: here three.js is spared what it would do twice
import * as THREE from 'three';

// 1) A see-through surface with two faces (a membrane, a drop, a glass) was drawn twice, first its back and then its front, and both times its program was looked for all over again.
// If it hides nothing behind itself, once is enough
// (and every surface made while the page opens is written down: semi.js looks here for those a course will need)
export const tutte = [], segnaposto = new THREE.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1); segnaposto.needsUpdate = true; // (a picture that will come later: the surface has this one until then, because with a picture and without it are two different programs)
// (a surface that a scene makes only when it is built has its maker written down instead, with the course it belongs to; and whatever else is better done before the start)
export const fatture = {}, prima = {}, semeDi = (k, f) => { (fatture[k] ||= []).push(f); }, primaDi = (k, f) => { (prima[k] ||= []).push(f); };
{ const M = THREE.Material.prototype, metti = M.setValues; M.setValues = function (v) { metti.call(this, v); if (!tutte.chiusa) tutte.push(this); if (v && v.forceSinglePass === undefined && this.transparent && this.side === THREE.DoubleSide && this.depthWrite === false) this.forceSinglePass = true; }; }

// 2) The same surface on a single thing, on a crowd and on a skin with bones is three programs: when they took turns, the right one was looked for again at every turn. Each kind has a double of the surface:
// it is the same one, seen through a window, so whoever changes its colour or its light changes them all
const genere = o => o.isInstancedMesh ? (o.instanceColor ? 2 : 1) : o.isSkinnedMesh ? 3 : 0, sosia = m => { const c = Object.create(m); Object.defineProperty(c, 'id', { value: new THREE.Material().id }); c._listeners = {}; m.addEventListener('dispose', () => c.dispose()); return c; };

// 3) Whatever is hidden keeps its old place in the world until it is seen again: of three thousand pieces, two thousand are waiting for their turn. (scene.updateMatrixWorld(true) still moves them all)
export function lesto(renderer, scene) {
  const di = new WeakMap(), disegna = renderer.renderBufferDirect;
  renderer.renderBufferDirect = function (cam, sc, geo, m, o, gr) { if (!m.isShaderMaterial) { const k = genere(o); let q = di.get(m); if (!q) di.set(m, q = { k, L: [] }); if (q.k !== k) m = q.L[k] ||= sosia(m); } disegna.call(this, cam, sc, geo, m, o, gr); };
  renderer.setOpaqueSort((a, b) => a.groupOrder - b.groupOrder || a.renderOrder - b.renderOrder || a.material.id - b.material.id || genere(a.object) - genere(b.object) || a.z - b.z || a.id - b.id);
  const O = THREE.Object3D.prototype, tutti = O.updateMatrixWorld; let vista = false;
  O.updateMatrixWorld = function (f) { if (!vista) { tutti.call(this, f); return; } if (this.matrixAutoUpdate) this.updateMatrix(); if (this.matrixWorldNeedsUpdate || f) { if (this.matrixWorldAutoUpdate) { if (this.parent) this.matrixWorld.multiplyMatrices(this.parent.matrixWorld, this.matrix); else this.matrixWorld.copy(this.matrix); } this.matrixWorldNeedsUpdate = false; f = true; } const C = this.children; for (let i = 0; i < C.length; i++) if (C[i].visible) C[i].updateMatrixWorld(f); };
  scene.updateMatrixWorld = function (f) { vista = !f; try { O.updateMatrixWorld.call(this, f); } finally { vista = false; } };
}

// 4) Two crowds with the same shape (the ferns of this stretch and those of the next) made the phone list their ingredients again at every picture, first for one and then for the other.
// The first one keeps the shape, the others get a twin of it, made of the same points: nothing is sent twice
export function gemella(g, o) { g = g.madre || g; if (!g.padrone) { g.padrone = o; return g; } const q = new THREE.BufferGeometry(); q.madre = g; q.uuid = g.uuid; q.name = g.name; q.index = g.index; q.attributes = { ...g.attributes }; q.morphAttributes = g.morphAttributes; q.groups = g.groups; q.drawRange = g.drawRange; q.userData = g.userData; if (!g.boundingSphere) g.computeBoundingSphere(); q.boundingSphere = g.boundingSphere; q.boundingBox = g.boundingBox;
  q.dispose = () => { if (g._listeners?.dispose?.length) { q.index = null; q.attributes = {}; } THREE.BufferGeometry.prototype.dispose.call(q); }; return q; }
// the crowd is gone: its shape is free for another one, its twin is given back
export function sciogli(g, o) { if (g.madre) g.dispose(); else if (g.padrone === o) g.padrone = null; }
