// The same lamp post, the same pine, the same palace stand in every stretch of a road, and each stretch had them drawn on its own: twenty orders to the card for each one, and for a phone it is the orders that weigh.
// Here all the crowds with the same shape and the same surface are drawn together, whatever stretch they belong to, and of them only those in front of you (and, for the shadows, only those whose shadow
// can fall where you are looking). The picture is the same.
// Every stretch keeps its own crowds, and whoever shows, hides or changes them does not have to know anything: a crowd stays with the others as long as it is there, whole and still; as soon as it is
// coming in or going away softly (velo.js), or somebody moves it, it is drawn by itself again
import * as THREE from 'three';
import { renderer, scene, camera, isMobile, SOLO_OMBRA } from './core.js';
import { gemella, sciogli } from './lesto.js';
import { quieta } from './velo.js';

const NIENTE = new THREE.Sphere(new THREE.Vector3(0, -1e7, 0), 0); // whoever is drawn with the others is, for the eye, nowhere
const G = new THREE.Group(), DENTRO = new THREE.Group(); G.name = 'compagnie'; G.add(DENTRO); scene.add(G); // (two groups, one inside the other: velo.js looks at the first two floors for what switches itself on)
const C = new Map() /* the companies: by shape, surface and light */, E = [] /* the same, in a row */, S = new Map() /* stretch -> its crowds */, F = new Set() /* the crowds that belong to no stretch */;
const semplice = THREE.Object3D.prototype.onBeforeRender, VEDE = 1, SCURO = 2;
let giro = null, turno = 0, acceso = true, vista = null, sole = null;

// can this crowd go with others? Not if it is see-through (the order counts), if it moves, if its shape belongs to it alone, or if somebody wants to be told when it is drawn
const adatta = o => { const g = o.geometry, m = o.material; if (!o.isInstancedMesh || !o.count || !o.userData.keep || o.userData.mia || o.userData.vivo || Array.isArray(m) || m.transparent || !o.frustumCulled || o.onBeforeRender !== semplice || o.instanceMatrix.usage !== THREE.StaticDrawUsage || !g?.attributes.position || g.morphAttributes.position || o.morphTexture) return false; for (const k in g.attributes) if (g.attributes[k].isInstancedBufferAttribute || g.attributes[k].usage !== THREE.StaticDrawUsage) return false; return true; };
const madre = o => o.geometry.madre || o.geometry, unita = e => e[0] === 1 && e[5] === 1 && e[10] === 1 && !e[12] && !e[13] && !e[14] && !e[2];
// where each one stands, and how big it is
function posti(g, A, n) { if (!g.boundingSphere) g.computeBoundingSphere(); const { x, y, z } = g.boundingSphere.center, r = g.boundingSphere.radius, P = new Float32Array(n * 4); for (let i = 0, e = 0; i < n * 4; i += 4, e += 16) { for (let k = 0; k < 3; k++) P[i + k] = A[e + k] * x + A[e + 4 + k] * y + A[e + 8 + k] * z + A[e + 12 + k]; P[i + 3] = r * Math.sqrt(Math.max(A[e] ** 2 + A[e + 1] ** 2 + A[e + 2] ** 2, A[e + 4] ** 2 + A[e + 5] ** 2 + A[e + 6] ** 2, A[e + 8] ** 2 + A[e + 9] ** 2 + A[e + 10] ** 2)); } return P; }
function scheda(o, c) { o.updateWorldMatrix(true, false); return { o, c, n: o.count, v: o.instanceMatrix.version, A: o.instanceMatrix.array, K: o.instanceColor?.array, g: null, m: null, P: null, palla: null, con: null, R2: 0, mai: !unita(o.matrixWorld.elements), ombra: false }; }
// is it there, whole and still?
function presente(q) { const o = q.o; if (q.mai || !o.visible || !(o.layers.mask & 1) || !quieta(o)) return false; for (let p = o.parent; p !== scene; p = p.parent) if (!p || !p.visible) return false; if (o.instanceMatrix.version !== q.v || o.count !== q.n || !unita(o.matrixWorld.elements)) { q.mai = true; return false; } return true; }

function compagnia(o) { const g = madre(o), k = [g.uuid, o.material.uuid, +o.receiveShadow, o.renderOrder, +!!o.instanceColor, o.customDepthMaterial?.uuid || ''].join('|'); let c = C.get(k); if (!c) { c = { M: [], me: null, om: null, tetto: 0, tettoO: 0, nuova: true, v: null, o: null, g, mat: o.material, luce: o.receiveShadow, ordine: o.renderOrder, tinta: !!o.instanceColor, buia: o.customDepthMaterial }; C.set(k, c); E.push(c); } return c; }
const via = q => { const c = q.con; if (!c) return; c.M.splice(c.M.indexOf(q), 1); c.nuova = true; q.con = null; if (!q.fissa) { q.o.boundingSphere = q.palla; q.o.userData.palla = null; } };
const entra = (q, c) => { const o = q.o; if (!q.fissa) { const g = madre(o); if (!o.boundingSphere) o.computeBoundingSphere(); q.palla = o.boundingSphere; if (q.g !== g) { q.g = g; q.P = posti(g, q.A, q.n); } q.m = o.material; } q.con = c; c.M.push(q); c.nuova = true; };
// a crowd big enough for all of them (it grows by leaps, so it does not have to be made again at every stretch)
function banda(c, n, ombra) { const T = ombra ? 'tettoO' : 'tetto', K = ombra ? 'om' : 'me', prima = c[K]; if (c[T] >= n) return prima; const cap = c[T] = Math.max(24, Math.ceil(n * 1.5)); if (prima) { DENTRO.children.splice(DENTRO.children.indexOf(prima), 1); sciogli(prima.geometry, prima); prima.dispose(); }
  const m = new THREE.InstancedMesh(c.g, c.mat, cap); m.geometry = gemella(c.g, m); m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); if (c.tinta && !ombra) m.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(cap * 3), 3).setUsage(THREE.DynamicDrawUsage); m.receiveShadow = c.luce; m.castShadow = ombra; m.renderOrder = c.ordine; if (c.buia) m.customDepthMaterial = c.buia; m.frustumCulled = false; m.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e5); m.matrixAutoUpdate = false; m.userData.keep = true; if (ombra) m.layers.set(SOLO_OMBRA); m.parent = DENTRO; DENTRO.children.push(m); return c[K] = m; }
const manda = (a, n) => { a.clearUpdateRanges(); a.addUpdateRange(0, n * a.itemSize); a.needsUpdate = true; };

// where one is looking from and to, and where the light comes from
const X = new THREE.Vector3(), D = new THREE.Vector3(), L = new THREE.Vector3();
function guarda() { sole ||= scene.children.find(o => o.isDirectionalLight); camera.getWorldDirection(D); X.setFromMatrixColumn(camera.matrixWorld, 0); const p = camera.position, a = Math.min(1.35, Math.atan(Math.tan(camera.fov * Math.PI / 360) * camera.aspect) + 0.24); L.copy(sole.target.position).sub(sole.position).normalize();
  return { x: p.x, y: p.y, z: p.z, fx: D.x, fy: D.y, fz: D.z, xx: X.x, xy: X.y, xz: X.z, a, sa: Math.sin(a), ca: Math.cos(a), lx: sole.position.x, ly: sole.position.y, lz: sole.position.z, dx: L.x, dy: L.y, dz: L.z, largo: sole.shadow.camera.right * Math.SQRT2 + 14, fondo: sole.shadow.camera.far }; }
const mosso = (a, b, m) => (a.x - b.x) ** 2 + (a.y - b.y) ** 2 + (a.z - b.z) ** 2 > m * m, girato = (a, b, k) => a.fx * b.fx + a.fy * b.fy + a.fz * b.fz < k || a.a - b.a > 0.08;
// who is in front of you, and whose shadow can fall where you are looking, is written down, the nearest stretch first
function scrivi(c, v, cosa) { if (c.nuova) { c.nuova = false; cosa = VEDE | SCURO; let tutti = 0, scuri = 0; c.insieme = c.M.length > 1 || c.M.length === 1 && c.M[0].fissa; for (const q of c.M) { if (!q.fissa) { q.o.boundingSphere = c.insieme ? NIENTE : q.palla; q.o.userData.palla = c.insieme ? q.palla : null; } tutti += q.n; if (q.ombra = !!q.o.castShadow) scuri += q.n; } c.scuri = scuri; if (c.insieme) { banda(c, tutti, false); if (scuri) banda(c, scuri, true); } }
  if (!c.insieme) { if (c.me) c.me.visible = false; if (c.om) c.om.visible = false; return; }
  if (cosa & VEDE) { c.v = v; const me = c.me, A = me.instanceMatrix.array, K = me.instanceColor?.array; let n = 0; for (const { P, A: B, K: H, R2, n: N } of c.M) for (let i = 0, t = 0; i < N; i++, t += 4) { const x = P[t] - v.x, y = P[t + 1] - v.y, z = P[t + 2] - v.z, r = P[t + 3], d = x * x + y * y + z * z; if (R2 && d > R2) continue;
      if (d > (35 + r) ** 2) { const f = x * v.fx + y * v.fy + z * v.fz; if (f < -r - 16 || Math.abs(x * v.xx + y * v.xy + z * v.xz) * v.ca > Math.max(0, f) * v.sa + r + 22) continue; } const w = n * 16, e = i * 16; for (let j = 0; j < 16; j++) A[w + j] = B[e + j]; if (K) { const k = n * 3, h = i * 3; K[k] = H[h]; K[k + 1] = H[h + 1]; K[k + 2] = H[h + 2]; } n++; }
    me.count = n; me.visible = n > 0; if (n) { manda(me.instanceMatrix, n); if (K) manda(me.instanceColor, n); } }
  if (cosa & SCURO && c.om) { c.o = v; const om = c.om, O = om.instanceMatrix.array; let n = 0; if (c.scuri) for (const { P, A: B, n: N, ombra } of c.M) if (ombra) for (let i = 0, t = 0; i < N; i++, t += 4) { const x = P[t] - v.lx, y = P[t + 1] - v.ly, z = P[t + 2] - v.lz, r = P[t + 3], l = x * v.dx + y * v.dy + z * v.dz; if (l < -r - 14 || l > v.fondo + r || x * x + y * y + z * z - l * l > (v.largo + r) ** 2) continue; const w = n++ * 16, e = i * 16; for (let j = 0; j < 16; j++) O[w + j] = B[e + j]; } om.count = n; om.visible = n > 0; if (n) manda(om.instanceMatrix, n); } }

// in every frame, after velo.js and just before the picture. pezzi: number of the stretch -> its group; c0: where you are
export function compagnieTick(pezzi, c0) { for (const [g, l] of S) if (pezzi.get(l.c) !== g) { for (const q of l) via(q); S.delete(g); giro = null; }
  let nuovi = 0; if (acceso) for (const [c, g] of pezzi) { if (S.has(g) || nuovi > 1) continue; nuovi++; const l = []; l.c = c; g.traverse(o => { if (adatta(o)) l.push(scheda(o, c)); }); S.set(g, l); }
  // a third of the stretches in each frame: whoever is late is still drawn, or drawn twice in the same place, and nobody can tell
  for (let k = Math.ceil(S.size / 3); k > 0; k--) { giro ||= S.values(); const r = giro.next(); if (r.done) { giro = null; break; } for (const q of r.value) { const c = !presente(q) ? null : q.con && madre(q.o) === q.g && q.o.material === q.m ? q.con : compagnia(q.o); if (c === q.con) { if (c && q.ombra !== q.o.castShadow) c.nuova = true; } else { via(q); if (c) entra(q, c); } } }
  for (const q of F) { let p = q.gruppo; while (p && p !== scene && p.visible) p = p.parent; if ((p === scene) !== !!q.con) { if (q.con) via(q); else entra(q, compagnia(q.o)); } }
  if (!E.length) return; const v = guarda(), salto = !vista || mosso(v, vista, 30) || girato(v, vista, 0.992); vista = v;
  // those who have changed, all of them now; those whose view is old, a few at a time
  for (const c of E) if (c.nuova || salto && c.insieme) { if (c.nuova && c.M.length > 1) c.M.sort((a, b) => Math.abs(a.c - c0) - Math.abs(b.c - c0)); scrivi(c, v, VEDE | SCURO); }
  for (let k = E.length, n = 6; k > 0 && n > 0; k--) { const c = E[turno = (turno + 1) % E.length]; if (!c.insieme) continue; const cosa = (mosso(v, c.v, 28) || girato(v, c.v, 0.9955) ? VEDE : 0) | (c.om && c.scuri && (!c.o || mosso(v, c.o, 11)) ? SCURO : 0); if (cosa) { n--; scrivi(c, v, cosa); } } }

// a crowd that belongs to no stretch (the houses that close the view): L = [[matrix, colour]...], R: from how far on it is not seen. It is there as long as its group is
export function fissa(gruppo, geo, mat, L, R = 0) { const o = new THREE.InstancedMesh(geo, mat, L.length); L.forEach(([m, c], i) => { o.setMatrixAt(i, m); if (c) o.setColorAt(i, c); }); const A = o.instanceMatrix.array, q = { o, c: 1e6, n: L.length, A, K: o.instanceColor?.array, g: geo, m: mat, P: posti(geo, A, L.length), con: null, R2: R * R, ombra: false, fissa: true, gruppo }; F.add(q); return q; }
// everybody by himself again (another race, another course)
export function compagnieVia() { for (const l of S.values()) for (const q of l) via(q); S.clear(); for (const q of F) via(q); for (const c of E) for (const m of [c.me, c.om]) if (m) { sciogli(m.geometry, m); m.dispose(); } C.clear(); E.length = 0; DENTRO.children.length = 0; giro = null; vista = null; turno = 0; }
export const compagnieAccese = si => { if (si !== undefined && si !== acceso) { acceso = si; compagnieVia(); } return acceso; };
export const compagnieConta = () => { const r = { compagnie: 0, folle: 0, davanti: 0, tutti: 0, ombre: 0, scuri: 0, tratti: S.size, righe: E.length }; for (const c of E) { if (c.me?.visible) { r.compagnie++; r.folle += c.M.length; r.davanti += c.me.count; for (const x of c.M) r.tutti += x.n; } if (c.om?.visible) { r.ombre++; r.scuri += c.om.count; } } return r; };
// whoever looks at the scene from somewhere else (the camera of a speed trap) sees every stretch with its own crowds
{ const disegna = renderer.render; renderer.render = function (s, c) { if (s !== scene || c === camera || !E.length) return disegna.call(this, s, c); const l = []; for (const k of E) for (const q of k.M) if (!q.fissa && q.o.boundingSphere === NIENTE) { q.o.boundingSphere = q.palla; l.push(q.o); } G.visible = false; try { return disegna.call(this, s, c); } finally { G.visible = true; for (const o of l) o.boundingSphere = NIENTE; } }; }
