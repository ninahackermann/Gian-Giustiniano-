// What stands beside the road in a scene of its own (a flock, a castle, a herd, a crab as big as a house) is drawn with as many triangles as can be told apart from where you are:
// from far away a coarser shape takes the place of the full one, and it casts no shadow, because the shadows are only worked out around the kart.
// The stretches of road, the karts and the nest already have their own way of doing it (game.js)
import * as THREE from 'three';
import { isMobile, GFX } from './core.js';
import { semplificaPassi } from './leggero.js';
import { cura } from './fluido.js';

const PUNTO = isMobile ? 0.0017 : 0.0009, PRIMA = 0.02, LIV = 6, OMBRE = isMobile ? 50 : 75; // how many metres one point and a half of the screen are, for each metre of distance; the finest coarse shape; how many; how far a thing can cast a shadow that is seen
const L = [], visti = new WeakSet(), forme = new Map(), V = new THREE.Vector3(), W = new THREE.Vector3(); let giro = 0, gruppo = 0;
const quanti = g => (g.index || g.attributes.position).count / 3;
// can this shape be made coarser? Not if it moves by itself, nor if it carries something that would be lost
const adatta = o => { const g = o.geometry, m = o.material; if (!o.isMesh || Array.isArray(m) || !g?.attributes.normal || m.alphaTest > 0 || m.transparent || !m.isMeshStandardMaterial && !m.isMeshLambertMaterial || quanti(g) < 420 || g.attributes.position.version > 0 || g.morphAttributes.position) return false; return true; };
function guarda(root) { root.traverse(o => { if (visti.has(o) || !o.isMesh || !o.geometry?.attributes.position) return; const si = adatta(o); if (!si && !o.castShadow) return; visti.add(o); const g = o.geometry; if (!g.boundingSphere) g.computeBoundingSphere(); L.push({ o, si, piena: g, liv: -1, r: g.boundingSphere.radius, c: g.boundingSphere.center, ombra: o.castShadow, buia: false }); }); }
// the shape number i: made once, a little in every frame, one after the other; undefined: not yet
let opera = null; const incude = ms => { const t0 = performance.now(); while (opera && performance.now() - t0 < ms) { const r = opera.p.next(); if (r.done) { opera.fine(r.value); opera = null; } } };
function forma(q, i, s) { const g = q.piena, e = Math.round(Math.log2(PRIMA * 2 ** i / s)), id = g.uuid + '|' + e; if (forme.has(id)) return forme.get(id); if (!opera) opera = { p: semplificaPassi(g, 2 ** e, !!q.o.material.map, 0.82), fine: r => { if (r) { for (const k in g.attributes) if (g.attributes[k].isInstancedBufferAttribute) r.setAttribute(k, g.attributes[k]); r.boundingSphere = g.boundingSphere.clone(); } forme.set(id, r); } }; return undefined; }
const lontano = (o, q, cam) => { const e = o.matrixWorld.elements, s = Math.hypot(e[0], e[1], e[2]); let d = 1e9, sm = s, som = 0, nv = 0; if (o.isInstancedMesh) { const a = o.instanceMatrix.array; sm = 0; for (let i = 0; i < o.count; i++) { const j = i * 16, k = Math.hypot(a[j], a[j + 1], a[j + 2]) * s; if (k < 1e-3) continue; W.set(a[j + 12], a[j + 13], a[j + 14]).applyMatrix4(o.matrixWorld); const z = W.distanceTo(cam) - (q.r + q.c.length()) * k; d = Math.min(d, z); som += z; nv++; sm = Math.max(sm, k); } if (nv > 3) d = Math.max(d, som / nv * 0.3); } else d = V.copy(q.c).applyMatrix4(o.matrixWorld).distanceTo(cam) - q.r * s; return [d, sm || 1]; };
const rimetti = q => { if (q.liv >= 0) { q.o.geometry = q.piena; q.liv = -1; } if (q.buia) { q.o.castShadow = true; q.buia = false; } };
// salta(o): what is not looked after here
export function vistaTick(scene, camera, salta, ms = 1.2) { if (GFX === 'hd') return; incude(ms); const F = scene.children; for (let k = 0; k < 2 && F.length; k++) { const g = F[gruppo = (gruppo + 1) % F.length]; if (!g.isLight && !salta(g)) guarda(g); }
  for (let n = Math.min(14, L.length); n > 0 && L.length; n--) { giro = (giro + 1) % L.length; const q = L[giro], o = q.o; let p = o; while (p.parent) p = p.parent; if (p !== scene) { rimetti(q); visti.delete(o); L.splice(giro, 1); continue; }
    if (q.si && o.geometry !== q.piena && (q.liv < 0 || o.geometry !== q.ora)) { q.piena = o.geometry; q.liv = -1; if (!adatta(o)) q.si = false; } if (q.si && q.piena.attributes.position.version > 0) { rimetti(q); q.si = false; }
    const [d, s] = lontano(o, q, camera.position), voglio = Math.max(0, d) * PUNTO * [1, 1.5, 2.1][cura.lontano]; if (q.ombra) { const b = d > OMBRE + (q.buia ? -6 : 0); if (b !== q.buia && (q.buia || o.castShadow)) { o.castShadow = !b; q.buia = b; } } if (!q.si) continue;
    let i = Math.min(LIV - 1, Math.floor(Math.log2(voglio / PRIMA))); if (!opera && i > 0 && d < 500) forma(q, i - 1, s); /* the next one, while there is time */ if (i > q.liv && Math.log2(voglio / PRIMA) < i + 0.15) i = Math.max(q.liv, i - 1); if (i === q.liv) continue; const g = i < 0 ? null : forma(q, i, s); if (g === undefined) continue; q.liv = i; q.ora = o.geometry = g || q.piena; } }
// before a start: the coarse shapes of what is near the start, a few milliseconds at a time and not for long; the others are made on the way, long before they are needed
export async function vistaPronta(scene, salta, camera, tempo = 450) { if (GFX === 'hd') return; const fine = performance.now() + tempo; for (const g of scene.children) if (!g.isLight && !salta(g)) guarda(g); scene.updateMatrixWorld(); const vive = new Set(L.map(q => q.piena.uuid)); for (const [k, g] of forme) if (!vive.has(k.split('|')[0])) { g?.dispose(); forme.delete(k); }
  let t0 = performance.now(); for (const [d, s, q] of L.filter(q => q.si).map(q => [...lontano(q.o, q, camera.position), q]).filter(x => x[0] < 900).sort((a, b) => a[0] - b[0])) { const i = Math.min(LIV - 1, Math.floor(Math.log2(Math.max(0, d) * PUNTO / PRIMA))); for (const k of [i, i - 1]) if (k >= 0) { forma(q, k, s); incude(1e4); if (performance.now() > fine) return; if (performance.now() - t0 > 12) { await new Promise(ok => setTimeout(ok, 0)); t0 = performance.now(); } } } }
// another race: every shape as it was; the coarse ones are good for the next race too
export function vistaVia() { for (const q of L) { rimetti(q); visti.delete(q.o); } L.length = 0; opera = null; }
// another course: they are given back
export function vistaScorda() { for (const g of forme.values()) g?.dispose(); forme.clear(); }
export const vistaConta = () => { let p = 0, a = 0; for (const q of L) if (q.si) { const k = q.o.isInstancedMesh ? q.o.count : 1; p += quanti(q.piena) * k; a += quanti(q.o.geometry) * k; } return [L.length, Math.round(p / 1000), Math.round(a / 1000), forme.size]; };
