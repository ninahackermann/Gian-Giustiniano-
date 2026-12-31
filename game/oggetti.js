// The objects of the boxes: which ones there are, who gets what, the three reels, the crystal boxes with the cockatiel, the line that shows where
// the white egg will go, the Speedfly wings with their wake. Pictures and models are made in Blender (art/blender/oggetti.py, cubo_calopsita.py).
// The rules (what each object does to whom) are in game.js.
import * as THREE from 'three';
import { decode, cartoon } from './modelli.js';
import { pathAt, worldAt, groundAt, ROAD_HW, clamp, lerp, sstep, scene, camera } from './core.js';
import { calopsitaVolo } from './calopsite.js';
import ICONE from './modelli/oggetti.js'; import CUBO from './modelli/cubo_vetro.js';
import mUovo from './modelli/ogg_uovo.js'; import mRosso from './modelli/ogg_rosso.js'; import mSeme from './modelli/ogg_seme.js'; import mAli from './modelli/ogg_ali.js';
import { anticipa, seguiFoto } from './rete.js';

// Every object has one job of its own, and only the magnet draws the millet to you.
// peso: how often an object comes out for whoever leads; piu: how much is added (or taken) for whoever is last.
// In front: things to defend yourself with. Behind: things to catch up with.
export const ITEMS = [
  { id: 'uovo', name: 'Uovo di calopsita!', aiuto: 'Tocca: tira dritto, e rimbalza sui bordi', peso: 20, piu: -4 },
  { id: 'rosso', name: 'Uovo rosso cercatore!', aiuto: 'Tocca: insegue chi hai davanti, e non sbaglia mai', peso: 5, piu: 17 },
  { id: 'speedfly', name: 'Speedfly!', aiuto: 'Tocca: 4 secondi in picchiata, nessun colpo ti prende', peso: 12, piu: 6 },
  { id: 'semi', name: 'Semi di girasole!', aiuto: 'Tocca: tre semi dietro di te, chi ci passa scivola', peso: 18, piu: -11 },
  { id: 'cocco', name: 'Cocco turbo!', aiuto: 'Tocca: un turbo lungo, e cocchi in testa agli altri', peso: 5, piu: 11 },
  { id: 'calamita', name: 'Calamita!', aiuto: 'Tocca: per 9 secondi tutte le spighe vengono da te', arena: 'Tocca: per 9 secondi rubi i pulcini a chi ti è vicino', peso: 11, piu: -4 },
  { id: 'ibisco', name: 'Scudo di petali!', aiuto: 'Tocca: per 9 secondi le uova tornano a chi le ha tirate', peso: 14, piu: -5 },
  { id: 'spiga', name: "Piuma d'oro!", aiuto: 'Tocca: 6 secondi invincibile, travolgi chi tocchi', peso: 2, piu: 10 },
  { id: 'stormo', name: 'Stormo!', aiuto: 'Tocca: le calopsite piombano su chi hai davanti', peso: 0, piu: 10 },
  { id: 'fischio', name: 'Fischio!', aiuto: 'Tocca: un fischio che spazza via tutto intorno a te', peso: 11, piu: -4 },
  { id: 'dieci', name: '+10 spighe di miglio!', aiuto: 'Tocca: dieci spighe in regalo', peso: 9, piu: -5 },
];
const PER = Object.fromEntries(ITEMS.map((x, i) => [x.id, i]));
export const oggetto = id => ITEMS[PER[id]];
// pos: 1 = first … di = how many are racing
// ab: what the hang glider is good at (abilita.js)
export function pesca(pos, di = 5, ab = null, pesi = null) { const k = clamp((pos - 1) / (di - 1), 0, 1), w = ITEMS.map(x => (pesi ? (pesi[x.id] || 0) * 8 : Math.max(0, x.peso + x.piu * k)) + (ab && ab.oggetto === x.id && (!pesi || pesi[x.id]) ? ab.piu : 0)); /* (pesi: a game with weights of its own, arena.js) */ let r = Math.random() * w.reduce((a, b) => a + b, 0); for (let i = 0; i < w.length; i++) if ((r -= w[i]) < 0) return ITEMS[i]; return ITEMS[0]; }

// ---------- the pictures: one tall strip, so that a reel is a single element whose background slides ----------
export function icone(el) { const N = ITEMS.length, L = 128, c = document.createElement('canvas'); c.width = L; c.height = L * N; const g = c.getContext('2d');
  return Promise.all(ITEMS.map(async (it, i) => { const im = new Image(); im.src = ICONE[it.id]; await im.decode(); g.drawImage(im, 3, L * i + 3, L - 6, L - 6); })).then(() => { el.style.setProperty('--ogg', `url(${c.toDataURL('image/webp', 0.92)})`); el.classList.add('icone'); }); }
const M4 = new THREE.Matrix4();
const scorri = (ic, k) => { ic.style.backgroundPositionY = (k / (ITEMS.length - 1) * 100).toFixed(2) + '%'; };
export const mostra = (ic, it) => scorri(ic, PER[it.id]);

// ---------- the reels: they start together, slow down and stop one after the other ----------
// passo() tells what happened: 'tic' a picture went by, { ferma: i } reel i has stopped
export function rulli(ics) {
  let R = [];
  return { gira: i => R.some(r => r.i === i && !r.ok), attivi: () => R.length,
    avvia(l) { R = l.map(({ i, it, T, lento }) => ({ i, k: PER[it.id], T, t: 0, e: lento ? 2.7 : 2, D: Math.round(13 * T / (lento ? 2.7 : 2)) + Math.random() * 0.01, ok: false, last: -1 })); },
    via() { R = []; },
    passo(dt) { const out = []; for (const r of R) { r.t += dt; const x = Math.max(0, 1 - r.t / r.T);
      if (!r.ok) { const p = r.D * Math.pow(x, r.e), n = Math.floor(p + 0.5); if (n !== r.last) { if (r.last >= 0) out.push('tic'); r.last = n; } scorri(ics[r.i], r.k + p); if (r.t >= r.T) { r.ok = true; out.push({ ferma: r.i }); } }
      else { const q = r.t - r.T; scorri(ics[r.i], r.k - 0.16 * Math.exp(-11 * q) * Math.sin(26 * q)); } } return out; } }; // the little bounce of a reel that locks
}

// ---------- the boxes: crystal with brass edges and, inside, a cockatiel in its nest that looks at you, tilts its head and lifts its crest.
// Blender follows the light through the crystal for a quarter of a turn (then a box looks the same again);
// here each box is a card that always faces you and leafs through those pictures, a whole row in one draw ----------
const cuT = new THREE.Texture(); cuT.colorSpace = THREE.SRGBColorSpace; cuT.anisotropy = 4; { const im = new Image(); im.onload = () => { cuT.image = im; cuT.needsUpdate = true; }; let p; anticipa('sempre', () => { if (!p) { p = seguiFoto(im); im.src = CUBO.img; } return p; }); }
const cuU = { value: 0 }, cuG = new THREE.PlaneGeometry(CUBO.lato, CUBO.lato), cuM = new THREE.MeshBasicMaterial({ map: cuT, transparent: true, depthWrite: false, toneMapped: false });
cuM.onBeforeCompile = sh => { sh.uniforms.cuT = cuU; const nx = CUBO.nx.toFixed(1), ny = CUBO.ny.toFixed(1), n = (CUBO.nx * CUBO.ny).toFixed(1);
  sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vCu; varying float vFa;').replace('#include <project_vertex>', `vCu = uv; vFa = float(gl_InstanceID) * 5.7; vec4 mvPosition = modelViewMatrix * instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0);
  mvPosition.xy += position.xy * length(instanceMatrix[0].xyz); gl_Position = projectionMatrix * mvPosition;`);
  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
varying vec2 vCu; varying float vFa; uniform float cuT; vec2 cel(float f) { return vec2((mod(f, ${nx}) + vCu.x) / ${nx}, 1.0 - (floor(f / ${nx}) + 1.0 - vCu.y) / ${ny}); }`)
    .replace('#include <map_fragment>', `float fo = mod(cuT * 20.0 + vFa, ${n}), f0 = min(floor(fo), ${n} - 1.0), f1 = mod(f0 + 1.0, ${n}); diffuseColor *= mix(texture2D(map, cel(f0)), texture2D(map, cel(f1)), fo - f0);`); };
cuM.customProgramCacheKey = () => 'cubo di vetro';
export const cubiTick = t => { cuU.value = t; };
export function filaCubi(n) { const m = new THREE.InstancedMesh(cuG, cuM, n); m.userData.keep = true; m.frustumCulled = false; m.renderOrder = 3; m.userData.metti = (i, x, y, z, k) => { M4.makeScale(Math.max(1e-4, k), Math.max(1e-4, k), Math.max(1e-4, k)).setPosition(x, y, z); m.setMatrixAt(i, M4); }; return m; }

// ---------- whoever opens a box sets its cockatiel free: it flies up to the three windows at the top and brings you what it has found ----------
const LI = { g: null, t: 0, da: new THREE.Vector3(), p: new THREE.Vector3(), q: new THREE.Quaternion(), e: new THREE.Euler(0, 0, 0, 'YXZ'), arriva: null }, VIA = 1.15;
export function apriCubo(p, arriva) { if (!LI.g) { LI.g = calopsitaVolo('lutino'); LI.g.traverse(o => { o.castShadow = false; o.frustumCulled = false; }); scene.add(LI.g); }
  camera.updateMatrixWorld(); camera.worldToLocal(LI.da.copy(p)); LI.da.z = Math.min(LI.da.z, -6.5); LI.t = 0; LI.g.visible = true; LI.arriva = arriva; }
export function apertoTick(dt, T, corre) { const { g, p, da } = LI; if (!g?.visible) return; LI.t += dt; const x = LI.t / VIA; if (x >= 1 || !corre) { g.visible = false; if (corre) LI.arriva?.(); return; }
  const D = 10, H = Math.tan(camera.fov * Math.PI / 360) * D, k = 1 - (1 - x) * (1 - x), lato = da.x > 0 ? 1 : -1; p.set(lerp(da.x, 0, k * k) + lato * 1.3 * Math.sin(Math.PI * x), lerp(da.y + 0.4, H * 0.66, k), lerp(da.z, -D, k)); camera.updateMatrixWorld(); g.position.copy(camera.localToWorld(p));
  g.quaternion.copy(camera.quaternion).multiply(LI.q.setFromEuler(LI.e.set(-0.55 * (1 - x), Math.PI + lato * 0.7 * Math.cos(Math.PI * x), lato * 0.35 * Math.sin(Math.PI * x)))); g.scale.setScalar(3.3 * sstep(0, 0.10, x) * sstep(1, 0.80, x) + 0.001);
  for (const w of g.userData.wings) w.piv.rotation.z = w.sx * (Math.sin(T * 27) * 0.95 + 0.1); }

// ---------- eggs and seeds ----------
const G = m => decode(m).groups[0].geo, Q = new THREE.Quaternion(), E = new THREE.Euler(), P = new THREE.Vector3(), Z = new THREE.Vector3();
const lucM = cartoon(new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: 0.24, clearcoat: 0.8, clearcoatRoughness: 0.1 }), 0.4, 0.45); // enough light of their own: against the sun a red egg looked black
const pezzi = { uovo: G(mUovo), rosso: G(mRosso), seme: G(mSeme) };
export function pezzo(k) { const m = new THREE.Mesh(pezzi[k], lucM); m.castShadow = true; m.userData.keep = true; return m; }

// ---------- the sight: only for the red egg, small, for the moment in which it goes off, on whoever it is going to get ----------
const mirT = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); g.translate(64, 64); g.lineCap = 'round'; for (const [w, s] of [[15, 'rgba(60,10,10,.55)'], [8, '#fff']]) { g.lineWidth = w; g.strokeStyle = s; for (let k = 0; k < 4; k++) { g.beginPath(); g.arc(0, 0, 44, k * Math.PI / 2 + 0.28, (k + 1) * Math.PI / 2 - 0.28); g.stroke(); g.beginPath(); g.moveTo(Math.cos(k * Math.PI / 2) * 52, Math.sin(k * Math.PI / 2) * 52); g.lineTo(Math.cos(k * Math.PI / 2) * 30, Math.sin(k * Math.PI / 2) * 30); g.stroke(); } } const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const mir = new THREE.Sprite(new THREE.SpriteMaterial({ map: mirT, color: 0xff3b30, transparent: true, depthTest: false, depthWrite: false, toneMapped: false })); mir.visible = false; mir.renderOrder = 11;
export const miraG = new THREE.Group(); miraG.add(mir);
// b: the racer (null: nothing to show), t: seconds since the egg left
export function mira(b, t) { mir.visible = !!b && t < 0.8; if (!mir.visible) return; mir.position.copy(b.mesh.position).y += 1.3; mir.scale.setScalar(2.1 + 2.2 * Math.exp(-t * 9)); mir.material.rotation = t * 1.8; mir.material.opacity = 0.85 * sstep(0.8, 0.5, t); }

// ---------- the whistle: rings of sound that run away over the road from where the kart was ----------
export const FISCHIO = { R: 24, dura: 0.7 }; // how far it is heard (m), and in how many seconds it gets there
const fiU = { value: 9 }, fiM = new THREE.ShaderMaterial({ uniforms: { t: fiU }, transparent: true, depthWrite: false, side: THREE.DoubleSide, vertexShader: 'varying vec2 vP; void main() { vP = position.xz; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
  fragmentShader: 'varying vec2 vP; uniform float t; void main() { float r = length(vP), a = 0.0; for (int i = 0; i < 4; i++) { float q = t * 1.06 - float(i) * 0.11, k = clamp(q, 0.0, 1.0); float d = abs(r - q); a += (smoothstep(0.030, 0.0, d) + 0.16 * smoothstep(0.10, 0.0, d)) * smoothstep(0.02, 0.20, q) * (1.0 - k * k) * (1.0 - 0.17 * float(i)); } gl_FragColor = vec4(mix(vec3(1.0, 0.70, 0.16), vec3(1.0, 0.92, 0.58), clamp(a, 0.0, 1.0)), min(a * 0.85, 0.85)); }' }); /* (golden also over snow and pale sand: no additive light) */
export const fischioG = new THREE.Mesh(new THREE.CircleGeometry(1, 40).rotateX(-Math.PI / 2), fiM); fischioG.visible = false; fischioG.frustumCulled = false; fischioG.renderOrder = 4; fischioG.userData.keep = true;
export function fischioVia(p, q) { fiU.value = 0; fischioG.visible = true; fischioG.position.copy(p).y += 0.55; fischioG.quaternion.copy(q); fischioG.scale.setScalar(FISCHIO.R); }
// how far the sound has got by now (0: nothing in the air)
export function fischioCorre(dt) { if (!fischioG.visible) return 0; fiU.value += dt / FISCHIO.dura; if (fiU.value > 1.35) { fischioG.visible = false; return 0; } return Math.min(1, fiU.value * 1.06) * FISCHIO.R; }

// ---------- the frenzy: the object goes round and round the kart ----------
export function giostra(n = 5) { const g = new THREE.Group(), tx = new THREE.Texture(), M = new THREE.SpriteMaterial({ map: tx, transparent: true, depthWrite: false, toneMapped: false }), S = Array.from({ length: n }, () => { const s = new THREE.Sprite(M); g.add(s); return s; }); tx.colorSpace = THREE.SRGBColorSpace; g.visible = false; let k = 0;
  return { g, via(id) { const im = new Image(); im.onload = () => { tx.image = im; tx.needsUpdate = true; g.visible = true; k = 0; }; im.src = ICONE[id]; }, spegni() { g.visible = false; },
    tick(dt, t, pos, resta) { if (!g.visible) return; k = lerp(k, resta > 0.35 ? 1 : 0, 1 - Math.exp(-dt * 7)); g.position.copy(pos); S.forEach((s, i) => { const a = t * 3.4 + i * 6.2832 / n; s.position.set(Math.cos(a) * 2.35 * k, 1.15 + 0.22 * Math.sin(t * 6 + i * 2), Math.sin(a) * 2.35 * k); s.scale.setScalar(Math.max(0.01, k)); }); } }; }

// ---------- Speedfly: a cockatiel's wings folded back as in a dive, and the wake that runs off their tips ----------
const sciaT = (() => { const c = document.createElement('canvas'); c.width = 64; c.height = 256; const g = c.getContext('2d'), d = g.createImageData(64, 256); for (let y = 0; y < 256; y++) for (let x = 0; x < 64; x++) { const u = Math.abs(x - 31.5) / 32, a = Math.exp(-u * u * 5.5) * (1 - u) + 0.75 * Math.exp(-u * u * 60), s = 0.72 + 0.28 * Math.sin(y / 256 * Math.PI * 6 + 3 * Math.sin(x * 0.4)), i = (y * 64 + x) * 4; d.data[i] = d.data[i + 1] = d.data[i + 2] = Math.min(255, a * s * 235); d.data[i + 3] = 255; } g.putImageData(d, 0, 0); const t = new THREE.CanvasTexture(c); t.wrapT = THREE.RepeatWrapping; return t; })();
const NS = 34, DU = 0.6, aliD = decode(mAli), aliM = cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.5, side: THREE.DoubleSide }), 0.3, 0.55);
export function speedfly() {
  const g = new THREE.Group(), lati = ['L', 'R'].map(n => { const p = new THREE.Group(), gr = aliD.groups.find(q => q.part === n), m = new THREE.Mesh(gr.geo, aliM); m.castShadow = true; m.userData.keep = true; p.add(m); g.add(p); return p; }); g.visible = false; let k = 0, t = 0;
  const scie = [1, -1, 0.42, -0.42].map((sx, j) => { const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.BufferAttribute(new Float32Array(NS * 6), 3)); ge.setAttribute('color', new THREE.BufferAttribute(new Float32Array(NS * 8), 4)); ge.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(NS * 4), 2)); const ix = []; for (let i = 0; i < NS - 1; i++) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); ge.setIndex(ix);
    const m = new THREE.Mesh(ge, new THREE.MeshBasicMaterial({ vertexColors: true, alphaMap: sciaT, transparent: true, depthWrite: false, side: THREE.DoubleSide, toneMapped: false, blending: THREE.AdditiveBlending })); m.frustumCulled = false; m.visible = false; m.renderOrder = 4; return { m, sx, w: j < 2 ? 0.34 : 0.15, pts: [], d: 0 }; });
  const tip = new THREE.Vector3(), d = new THREE.Vector3(), si = new THREE.Vector3(), vi = new THREE.Vector3();
  return { g, scie: scie.map(q => q.m), aperte: () => k,
    // resta: seconds left (0 = off)
    tick(dt, resta, cam) { t += dt; k = lerp(k, resta > 0.25 ? 1 : 0, 1 - Math.exp(-dt * 11)); g.visible = k > 0.03; const tr = Math.sin(t * 46) * 0.018 + Math.sin(t * 9) * 0.035;
      if (g.visible) lati.forEach((p, i) => { const sx = i ? -1 : 1; p.scale.setScalar(0.35 + 0.65 * k); p.rotation.set(-0.40 + tr * 0.6, -sx * 0.16 + sx * (0.5 * (1 - k)), sx * (0.10 + tr - 0.9 * (1 - k)), 'YXZ'); });
      for (const q of scie) { if (resta > 0 && k > 0.4) { const L = lati[q.sx > 0 ? 0 : 1]; L.updateWorldMatrix(true, false); tip.set(Math.abs(q.sx) === 1 ? q.sx * 1.92 : q.sx * 1.2, 0.3, Math.abs(q.sx) === 1 ? -2.05 : -1.35).applyMatrix4(L.matrixWorld); const u = q.pts[0]; if (!u || u.p.distanceTo(tip) > 0.7) { q.pts.unshift({ p: tip.clone(), t: 0, d: u ? u.d + u.p.distanceTo(tip) : 0 }); if (q.pts.length > NS) q.pts.pop(); } else u.p.copy(tip); }
        for (const o of q.pts) o.t += dt; while (q.pts.length && q.pts[q.pts.length - 1].t > DU) q.pts.pop(); q.m.visible = q.pts.length > 2; if (!q.m.visible) continue;
        const A = q.m.geometry.attributes.position, C = q.m.geometry.attributes.color, U = q.m.geometry.attributes.uv, n = q.pts.length; for (let i = 0; i < NS; i++) { const o = q.pts[Math.min(i, n - 1)], z = q.pts[Math.min(i + 1, n - 1)], y = q.pts[Math.max(0, Math.min(i, n - 1) - 1)]; d.copy(y.p).sub(z.p); vi.copy(cam).sub(o.p); si.crossVectors(d, vi).normalize(); const f = 1 - o.t / DU, w = q.w * (0.4 + 0.9 * (1 - f)), al = i >= n - 1 ? 0 : f * f * (i ? 1 : 0.4); U.setXY(i * 2, 0, o.d * 0.09); U.setXY(i * 2 + 1, 1, o.d * 0.09);
          A.setXYZ(i * 2, o.p.x + si.x * w, o.p.y + si.y * w, o.p.z + si.z * w); A.setXYZ(i * 2 + 1, o.p.x - si.x * w, o.p.y - si.y * w, o.p.z - si.z * w); for (const j of [0, 1]) C.setXYZW(i * 2 + j, lerp(0.18, 0.72, f), lerp(0.62, 0.95, f), 1, al); }
        A.needsUpdate = C.needsUpdate = U.needsUpdate = true; } } };
}
