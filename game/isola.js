// The island coast in Blender models (blend/script/ambiente.py + isola_gioco.py -> modelli/isola_*.js): palms, trees, bushes,
// daisies, umbrellas, boats, the village, the lighthouse, the ice cream kiosk, the stand, balloons and the great cockatiel.
// Each piece is one merged geometry with vertex colours, drawn with instancing. Until they arrive the old scenery stays.
import * as THREE from 'three';
import { rng, isMobile, pathAt, worldAt, heightAt, roadY, beachW, inTunnel, seaDip, chasmK, chasmChunk } from './core.js';
import { loadModel, cartoon } from './modelli.js';
import { PLANTS } from './alberi.js';
import { vero } from './vero.js';
import { calopsitaNelNido } from './calopsite.js';

const IDS = ['palma_0', 'palma_1', 'palma_2', 'albero_a', 'albero_b', 'limone', 'arancio_albero', 'cespuglio_rosa', 'cespuglio_bianco', 'ibisco', 'margherita_bianca', 'margherita_rosa', 'margherita_gialla', 'margherita_blu',
  'ombrellone_0', 'ombrellone_1', 'ombrellone_2', 'ombrellone_3', 'barca_a', 'barca_b', 'barca_c', 'casa_0', 'casa_1', 'casa_2', 'casa_3', 'casa_4', 'faro', 'chiosco_gelati', 'tribuna', 'mongolfiera_a', 'mongolfiera_b', 'mongolfiera_c', 'mongolfiera_d'];
const G = {}; let ready = false, asked = null;
const mat = cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.45 }), 0.13, 0.35); mat.userData.shared = true;
const casaMat = vero(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9 }), 'casa', 1); casaMat.userData.shared = true; const REAL = id => /^(casa|faro|tribuna|chiosco)/.test(id) ? casaMat : mat;
function merge(d) { let n = 0, k = 0; for (const g of d.groups) { n += g.geo.attributes.position.count; k += g.geo.index.count; }
  const P = new Float32Array(n * 3), N = new Float32Array(n * 3), K = new Float32Array(n * 3), I = new Uint16Array(k); let v = 0, i = 0;
  for (const { geo } of d.groups) { P.set(geo.attributes.position.array, v * 3); N.set(geo.attributes.normal.array, v * 3); K.set(geo.attributes.color.array, v * 3); for (const x of geo.index.array) I[i++] = x + v; v += geo.attributes.position.count; }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(N, 3)); g.setAttribute('color', new THREE.BufferAttribute(K, 3)); g.setIndex(new THREE.BufferAttribute(I, 1)); return g; }
export function isolaLoad() { return asked ||= Promise.all(IDS.map(id => loadModel('isola_' + id).then(d => { G[id] = merge(d); }))).then(() => { ready = true; }).catch(e => { asked = null; throw e; }); }
export const isolaReady = () => ready;

// what replaces the old plants (k: size compared with the scale used by the road builder)
const t = (k, ...ids) => ids.map(iso => ({ iso, k }));
export const VERDE = { palm: t(0.8, 'v_palma0', 'v_palma1', 'v_palma2'), tree: t(1.05, 'v_quercia0', 'v_quercia1', 'v_quercia2', 'v_olivo0', 'v_olivo1', 'v_agrume', 'v_pino0', 'v_pino1', 'v_quercia0'), bush: t(0.62, 'v_boug', 'v_cesp', 'v_mirto', 'v_mirto'), flower: t(1, 'v_fiori'), banana: t(0.9, 'v_agave', 'v_mirto'), fern: t(1.2, 'v_felce', 'v_erba'), tuft: t(0.75, 'v_erba', 'v_erba', 'v_secca'), dry: t(0.8, 'v_secca') };

// the finish with the nest stays open: nothing is planted within r metres
let goal = null; export const isolaGoal = (x, z, r) => { goal = [x, z, r]; };

const up = new THREE.Vector3(0, 1, 0), tmp = {};
export class Isola {
  constructor() { this.by = {}; this.keepOut = []; }
  add(id, x, y, z, rot, k) { (this.by[id] ||= []).push(new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromAxisAngle(up, rot), new THREE.Vector3(k, k, k))); }
  free(x, z) { return !(goal && (x - goal[0]) ** 2 + (z - goal[1]) ** 2 < goal[2] ** 2) && !this.keepOut.some(o => (x - o[0]) ** 2 + (z - o[1]) ** 2 < o[2] * o[2]); }
  // buildings and landmarks of one stretch of road, always the same for the same stretch
  places(ci, S0) {
    const r = rng(ci * 977 + 41), rs = (a = 12, b = 148) => S0 + a + r() * (b - a), bw = beachW(S0 + 80);
    const flat = (s, u, w) => { const h = [heightAt(s, u), heightAt(s, u - w), heightAt(s, u + w), heightAt(s - w, u), heightAt(s + w, u)]; return Math.max(...h) - Math.min(...h); };
    const put = (id, s, u, k, w, slope, turn = 0) => { if (chasmChunk(ci) || inTunnel(s, 22) || seaDip(s) || chasmK(s, 30) || heightAt(s, u) < 0.5 || flat(s, u, w) > slope) return false; const p = worldAt(s, u); if (!this.free(p.x, p.z)) return false; pathAt(s, tmp);
      this.add(id, p.x, Math.min(heightAt(s, u), heightAt(s, u + w * 0.6), heightAt(s, u - w * 0.6)) - 0.1, p.z, tmp.h + (u < 0 ? Math.PI / 2 : -Math.PI / 2) + turn, k); this.keepOut.push([p.x, p.z, w + 2.6]); return true; };
    if (ci % 5 === 0) put('tribuna', rs(50, 100), -25.5, 1, 4.5, 3.2);
    if (ci % 7 === 3) put('calopsita_nel_nido', rs(50, 110), -36, 1.25, 5, 5);
    if (ci % 3 !== 2) { const s0 = rs(30, 110); for (let i = 0; i < 4; i++) put('casa_' + ((ci * 2 + i + 50) % 5), s0 + (i - 1.5) * 10.5, -(27 + (i % 2) * 6 + r() * 2), 1.25, 3.4, 3.4, (r() - 0.5) * 0.3); }
    if (ci % 6 === 4) put('faro', rs(), bw - 9, 1.2, 4, 3);
    if (r() < 0.45) put('chiosco_gelati', rs(), bw - 13, 0.85, 2.8, 2);
    for (let i = 0; i < (isMobile ? 3 : 5); i++) put('ombrellone_' + (r() * 4 | 0), rs(2, 158), bw - 3 - r() * 12, 1.1, 1.6, 1.8, r() * 0.7);
    if (r() < 0.5) { const s = rs(), u = (r() < 0.5 ? -1 : 1) * (55 + r() * 60), p = worldAt(s, u); this.add('mongolfiera_' + 'abcd'[r() * 4 | 0], p.x, Math.max(roadY(s), heightAt(s, u)) + 30 + r() * 24, p.z, r() * 6, 1.4 + r() * 0.7); }
  }
  flush(grp) { for (const id in this.by) { const L = this.by[id];
      if (id === 'calopsita_nel_nido') { for (const x of L) { const g = calopsitaNelNido(); g.applyMatrix4(x); grp.add(g); } continue; }
      if (PLANTS[id]) { for (const [g, mt, cast] of PLANTS[id]) { const m = new THREE.InstancedMesh(g, mt, L.length), c = new THREE.Color(); L.forEach((x, i) => { m.setMatrixAt(i, x); const v = 0.82 + ((i * 0.618) % 1) * 0.36; m.setColorAt(i, c.setRGB(v * (0.95 + ((i * 0.37) % 1) * 0.16), v, v * 0.95)); }); m.userData.keep = true; m.castShadow = cast; m.receiveShadow = true; m.computeBoundingSphere(); grp.add(m); } continue; }
      const m = new THREE.InstancedMesh(G[id], REAL(id), L.length); L.forEach((x, i) => m.setMatrixAt(i, x)); m.userData.keep = true; m.castShadow = !id.startsWith('margherita') && !id.startsWith('mongolfiera') && !(isMobile && VERDE.bush.some(b => b.iso === id)); m.receiveShadow = !id.startsWith('mongolfiera'); m.computeBoundingSphere(); grp.add(m); } }
}
export function isolaBoat(r) { const m = new THREE.Mesh(G['barca_' + 'abc'[r() * 3 | 0]], mat); m.scale.setScalar(1.5); m.castShadow = true; m.userData.keep = true; m.userData.ph = r() * 6; return m; }
