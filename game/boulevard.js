// The Jazz course, the boulevard: between the last lane and the pavement there are the tables of the cafes with their customers, who sway to the beat, the
// column of the posters, the flower cart, the stall of the records, little trees with their lights; and strings of bulbs from lamp to lamp over the start,
// the night and the finish. Everything of one kind in a stretch is drawn at once. Models: art/blender/boulevard_jazz.py
import * as THREE from 'three'; import { CINEMA } from './film.js';
import { rng, worldAt, pathAt, roadY, isMobile, suChitarra, BALLO } from './core.js';
import { loadModel, materialOf, unisci } from './modelli.js';
import { points, haloMat } from './strade.js';
import { TASTI } from './orchestra.js'; import { TROMBE } from './banda.js'; import { TERRAZZA } from './sogno.js'; import { BRACCIO } from './ritmo.js'; import { suBatteria } from './tamburi.js'; import { FISA } from './tamburi.js';
import { semeDi } from './lesto.js';

const NOMI = ['dehors', 'cliente', 'colonna', 'fiori', 'dischi', 'alberello'], D = {}, V = THREE.Vector3, Q = new THREE.Quaternion(), E = new THREE.Euler(), tp = {}, uB = { value: 0 }; let chiesto = null, pronto = false;
export const boulevardLoad = () => chiesto ||= Promise.all(NOMI.map(id => loadModel('jazz_' + id).then(d => { D[id] = d; }))).then(() => { pronto = true; }).catch(e => { chiesto = null; throw e; });
export const battuta = b => { uB.value = b % 1024; };
const luceM = new THREE.MeshBasicMaterial({ color: new THREE.Color(2.5, 1.75, 0.95), toneMapped: false }), filoM = new THREE.LineBasicMaterial({ color: 0x1b1714 }), lampG = new THREE.IcosahedronGeometry(0.13, 1);
let clienteM = null; const cliente = () => { if (clienteM) return clienteM; clienteM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 1, metalness: 1 }); clienteM.onBeforeCompile = sh => { unisci(sh); sh.uniforms.uB = uB;
  sh.vertexShader = 'uniform float uB;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n { float f=uB*3.14159+float(gl_InstanceID)*1.7, k=smoothstep(.55,1.9,transformed.y); transformed.x+=k*.11*sin(f); transformed.z+=k*.05*cos(f*.5); transformed.y+=.04*k*abs(sin(f)); }'); }; clienteM.customProgramCacheKey = () => 'cliente'; return clienteM; };
// where the side of the road belongs to something else
const vietato = (s, sd) => s < 16 || suBatteria(s, 3) || s > FISA.s - 6 && s < FISA.s + FISA.fine + 6 /* the accordion */ || sd < 0 && Math.abs(s - CINEMA.s) < 9 /* the van of the cinema */ || suChitarra(s, 7) || s > TASTI[0] - 9 && s < TASTI[1] + 9 || TROMBE.some(t => Math.abs(s - t) < 10) || sd > 0 && (Math.abs(s - BRACCIO.s) < 8 || Math.abs(s - TERRAZZA.s) < 22 || s > BALLO.s - 128 && s < BALLO.s + 80);
const LUCI = [[36, 330], [2470, 2700], [4090, 4290]];

export function* boulevard(ci, grp, sulPonte) {
  if (!pronto) return; const r = rng(ci * 977 + 13), S0 = ci * 160, P = {}, H = [];
  const metti = (id, s, u, ry, k = 1) => { const p = worldAt(s, u); pathAt(s, tp); (P[id] ||= []).push(new THREE.Matrix4().compose(new V(p.x, roadY(s) + (Math.abs(u) > 15 ? 0.17 : 0.03), p.z), Q.setFromEuler(E.set(0, tp.h + ry, 0)), new V(k, k, k))); };
  let ultimo = ''; for (const sd of [1, -1]) for (let c = 0; c < 4; c++) for (const d of [13.5, 27]) { const s = S0 + c * 40 + d + (r() - 0.5) * 2, q = r(); if (vietato(s, sd) || sulPonte(s)) continue; const verso = -sd * (Math.PI / 2 + 0.55);
    let che = q < 0.40 ? 'alberello' : q < 0.72 ? 'dehors' : q < 0.82 ? 'colonna' : q < 0.91 ? 'fiori' : 'dischi'; if (che === ultimo && che !== 'alberello') che = 'alberello'; ultimo = che;
    if (che === 'dehors') for (const e of [-2.7, 2.7]) { metti('dehors', s + e, sd * 14.1, r() * 6.28, 1.22); for (const f of [-1, 1]) if (r() < 0.8) metti('cliente', s + e + f * 1.02, sd * 14.75, Math.atan2(-sd * 0.9, -f * 0.75), 1.28); }
    else metti(che, s, sd * (che === 'alberello' ? 13.75 : 13.9), che === 'colonna' ? Math.PI + (r() - 0.5) : verso, che === 'alberello' ? 1.15 + 0.2 * r() : che === 'colonna' ? 1.12 : 1.3); }
  for (const id in P) for (const gr of D[id].groups) { const L = P[id], m = new THREE.InstancedMesh(gr.geo, gr.g.e > 0 ? luceM : id === 'cliente' ? cliente() : materialOf(gr.g), L.length); L.forEach((x, i) => m.setMatrixAt(i, x)); m.castShadow = !isMobile && !(gr.g.e > 0); m.receiveShadow = true; m.userData.keep = true; m.computeBoundingSphere(); grp.add(m); }
  yield;
  // the strings of bulbs, from the head of a lamp to the one across the road and on to the next
  const L = [], F = [], Ma = new THREE.Matrix4(), t = new V(); for (let s = S0; s < S0 + 160; s += 40) if (LUCI.some(([a, b]) => s >= a && s < b) && !sulPonte(s)) for (const [s1, u0, u1] of [[s, 15.7, -15.7], [s + 40, 15.7, -15.7]]) { const a = worldAt(s, u0), b = worldAt(s1, u1), ya = roadY(s) + 9.4, yb = roadY(s1) + 9.4, n = s1 === s ? 17 : 26; let prima = null;
    for (let i = 0; i <= n; i++) { const k = i / n, y = ya + (yb - ya) * k - 4 * 1.5 * k * (1 - k); t.set(a.x + (b.x - a.x) * k, y, a.z + (b.z - a.z) * k); if (prima) F.push(...prima, t.x, t.y, t.z); prima = [t.x, t.y, t.z]; if (i && i < n) { L.push(new THREE.Matrix4().makeTranslation(t.x, t.y - 0.16, t.z)); if (i % 2) H.push([new V(t.x, t.y - 0.16, t.z), [0.15, 0.095, 0.045]]); } } }
  if (L.length) { const m = new THREE.InstancedMesh(lampG, luceM, L.length); L.forEach((x, i) => m.setMatrixAt(i, x)); m.userData.keep = true; m.computeBoundingSphere(); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(F, 3)); grp.add(m, new THREE.LineSegments(g, filoM), points(H, haloMat)); }
}
semeDi(91, cliente);
