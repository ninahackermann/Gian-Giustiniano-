// The Jazz course: the dance floor over the canyon, a giant vinyl record hanging in the air in front of the Calopsax club. Sincopina
// and Beccobasso, two cockatiels made up for this game, dance swing on it and answer each other in made-up scat syllables.
// Models: art/blender/terrazza_jazz.py
import * as THREE from 'three';
import { rng, worldAt, pathAt, roadY, heightAt, BALLO } from './core.js';
import { loadModel, build } from './modelli.js';
import { tex, points, haloMat } from './strade.js';

const BPS = 152 / 60, VERSI = [['Cip-ba-dù!', 'Dù-bi-cip!', 'Ciù-ciù-bà!'], ['Ciù-bi-dù-cip!', 'Bop-cip-bà!', 'Zù-bi-dù-bà!']], CANTO = [[[659, 784], [784, 659, 880], [587, 659, 784]], [[330, 392, 440, 494], [392, 330, 494], [294, 392, 330, 392]]];
const D = {}; let chiesto = null, pronto = false, G = null, lei, lui, fum = [], T = 0, ultimo = -1, tp = {}, valle = null;
export const balloLoad = () => chiesto ||= Promise.all(['terrazza', 'sincopina', 'beccobasso'].map(id => loadModel('jazz_' + id).then(d => { D[id] = d; }))).then(() => { pronto = true; }).catch(e => { chiesto = null; throw e; });
export const balloPronto = () => pronto;
export function balloVia(sc) { if (G) { sc.remove(G); G = null; } }
const nuvola = (t, c) => tex(512, 200, (g, w, h) => { g.fillStyle = '#fffdf4'; g.strokeStyle = '#2a1d3a'; g.lineWidth = 9; g.beginPath(); g.roundRect(14, 12, w - 28, 132, 62); g.fill(); g.stroke(); g.beginPath(); g.moveTo(216, 140); g.lineTo(256, 190); g.lineTo(290, 140); g.fill(); g.stroke(); g.fillRect(212, 126, 82, 15); g.fillStyle = c; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '800 70px "Trebuchet MS", Arial, sans-serif'; const m = g.measureText(t).width; if (m > 420) g.font = `800 ${70 * 420 / m}px "Trebuchet MS", Arial, sans-serif`; g.fillText(t, w / 2, 82); });
export function balloPosa(sc) {
  balloVia(sc); if (!pronto) return false; G = new THREE.Group(); const p = worldAt(BALLO.s, BALLO.u); pathAt(BALLO.s, tp); G.position.set(p.x, roadY(BALLO.s) - 0.15, p.z); G.rotation.y = tp.h - Math.PI / 2; G.scale.setScalar(BALLO.k); // the open side of the railing looks at the road
  G.add(build(D.terrazza)); lei = build(D.sincopina); lui = build(D.beccobasso); for (const b of [lei, lui]) { b.scale.setScalar(2.2); G.add(b); }
  fum = VERSI.map((L, i) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ transparent: true, depthWrite: false, toneMapped: false, fog: false })); s.userData.t = L.map(t => nuvola(t, i ? '#1f7a56' : '#d8402e')); s.scale.set(6.6, 2.58, 1); s.center.set(0.5, 0); s.renderOrder = 9; G.add(s); return s; });
  // the lights of the valley, street by street, down below: that is the view
  { const r = rng(77), L = [], v = new THREE.Vector3(); G.updateMatrixWorld(true); for (let u = 70; u < 420; u += 27) for (let s = -330; s < 330; s += 7 + r() * 9) { if (r() < 0.18) continue; const q = worldAt(BALLO.s + s, u + r() * 3), k = 0.8 + 1.4 * r(), c = r(); v.set(q.x, heightAt(BALLO.s + s, u) + 2, q.z); L.push([G.worldToLocal(v).clone(), c < 0.72 ? [k, 0.62 * k, 0.28 * k] : c < 0.92 ? [k, 0.92 * k, 0.8 * k] : [0.35 * k, 0.8 * k, k]]); } valle ||= new THREE.PointsMaterial({ map: haloMat.map, size: 11, sizeAttenuation: false, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false, fog: false }); const m = points(L, valle); m.frustumCulled = false; G.add(m); }
  sc.add(G); return true; // its light is the lamp of parata.js
}
const morbido = x => x * x * (3 - 2 * x);
// kicks on every beat: one leg swings while the other holds the weight; wings wide or up in the air
function passo(b, t, su, ali) { const q = b.userData.parts, k = Math.sin(t * Math.PI); q.gamba_s.rotation.x = -0.85 * Math.max(0, k) + su * 0.5; q.gamba_d.rotation.x = -0.85 * Math.max(0, -k) - su * 0.3; q.ala_s.rotation.z = ali + 0.30 * Math.sin(t * Math.PI * 2); q.ala_d.rotation.z = -ali + 0.30 * Math.sin(t * Math.PI * 2 + 0.6); b.rotation.z = 0.10 * k; }
export function balloTick(dt, st, corre, beep) {
  if (!G) return; const d = Math.abs(st.s - BALLO.s); G.visible = d < 420; if (!G.visible) return; T += dt;
  const t = T * BPS, bat = Math.floor(t), f = t / 8, fig = Math.floor(f) % 4, k = f - Math.floor(f); let r = 2.5, giroLei = 0, giroLui = 0, su = 0, ali = 0.05;
  if (fig === 1) { r = 2.5 + 2.0 * Math.sin(Math.PI * k); giroLei = Math.PI * 2 * morbido(k); } // she swings out and comes back
  else if (fig === 2) { giroLei = Math.PI * 6 * morbido(k); giroLui = -Math.PI * 2 * morbido(k); ali = 0.5; } // she spins, he turns around her
  else if (fig === 3) { su = Math.max(0, Math.sin(k * Math.PI * 4)); ali = 0.25 + 0.75 * su; } // together, up in the air
  const a = t * 0.16, z0 = -2.6, molla = 0.10 * Math.abs(Math.sin(t * Math.PI)); // near the road, where they are seen best
  for (const [b, s, g] of [[lei, 1, giroLei], [lui, -1, giroLui]]) { b.position.set(s * r, 0.33 + molla + 1.5 * su, -z0 + s * 0.35 * Math.sin(a * 6)); b.rotation.y = -s * 0.55 + g; passo(b, t + (s > 0 ? 0 : 1), su, ali); }
  // the scat: she sings four beats, he answers
  const turno = Math.floor(t / 4), chi = turno % 2, frase = Math.floor(turno / 2) % 3, e = (t / 4 - turno) * 4;
  fum.forEach((s, i) => { const on = i === chi && e < 3.3 && d < 150; s.visible = on; if (!on) return; const b = i ? lui : lei, w = Math.min(1, e * 5) * (1 + 0.05 * Math.sin(t * Math.PI * 2)); if (s.material.map !== s.userData.t[frase]) { s.material.map = s.userData.t[frase]; s.material.needsUpdate = true; } s.position.set(b.position.x * 1.25, b.position.y + 5.5, b.position.z); s.scale.set(6.6 * w, 2.58 * w, 1); });
  const mezzo = Math.floor(t * 2), nota = mezzo - turno * 8; if (mezzo !== ultimo) { ultimo = mezzo; const L = CANTO[chi][frase]; if (corre && d < 90 && nota < L.length) { const v = 0.075 * (1 - d / 90), h = L[nota]; beep(h * 0.94, h, 0.13, v, chi ? 'sawtooth' : 'triangle'); beep(h * 2, h * 2.02, 0.07, v * 0.35, 'sine'); } }
}
