// The objects of the boxes: which ones there are, who gets what, the three reels, the glass boxes, the line that shows where
// the white egg will go, the Speedfly wings with their wake. Pictures and models are made in Blender (art/blender/oggetti.py, cubo_vetro.py).
// The rules (what each object does to whom) are in game.js.
import * as THREE from 'three';
import { decode, cartoon } from './modelli.js';
import { pathAt, worldAt, groundAt, ROAD_HW, clamp, lerp, sstep } from './core.js';
import ICONE from './modelli/oggetti.js'; import CUBO from './modelli/cubo_vetro.js';
import mUovo from './modelli/ogg_uovo.js'; import mRosso from './modelli/ogg_rosso.js'; import mSeme from './modelli/ogg_seme.js'; import mAli from './modelli/ogg_ali.js';

// peso: how often an object comes out for whoever leads; piu: how much is added (or taken) for whoever is last.
// In front: things to defend yourself with. Behind: things to catch up with.
export const ITEMS = [
  { id: 'uovo', icon: '🥚', name: 'Uovo di calopsita!', aiuto: 'Punta con il muso del kart, poi tocca', peso: 20, piu: -4 },
  { id: 'rosso', icon: '🔴', name: 'Uovo rosso cercatore!', aiuto: 'Insegue chi hai davanti: tocca!', peso: 5, piu: 17 },
  { id: 'speedfly', icon: '🪽', name: 'Speedfly!', aiuto: 'Tocca: 4 secondi in picchiata, nessun colpo ti prende', peso: 12, piu: 6 },
  { id: 'semi', icon: '🌻', name: 'Semi di girasole!', aiuto: 'Tocca: semi dietro di te · scorri in su: davanti', peso: 18, piu: -11 },
  { id: 'cocco', icon: '🥥', name: 'Cocco turbo!', aiuto: 'Tocca: turbo, e cocchi in testa agli altri', peso: 5, piu: 11 },
  { id: 'calamita', icon: '🧲', name: 'Calamita!', aiuto: 'Tocca: tira a te il miglio, anche quello degli altri', peso: 13, piu: -5 },
  { id: 'ibisco', icon: '🌺', name: 'Scudo di petali!', aiuto: 'Tocca: per 9 secondi i colpi rimbalzano', peso: 14, piu: -5 },
  { id: 'spiga', icon: '🌟', name: "Piuma d'oro!", aiuto: 'Tocca: 6 secondi invincibile, travolgi chi tocchi', peso: 2, piu: 10 },
  { id: 'stormo', icon: '🐦', name: 'Stormo!', aiuto: 'Tocca: le calopsite piombano su chi hai davanti', peso: 0, piu: 10 },
  { id: 'dieci', icon: '🌾', name: '+10 spighe di miglio!', aiuto: 'Tocca: dieci spighe tutte tue', peso: 13, piu: -8 },
];
const PER = Object.fromEntries(ITEMS.map((x, i) => [x.id, i]));
export const oggetto = id => ITEMS[PER[id]];
// pos: 1 = first … di = how many are racing
export function pesca(pos, di = 5) { const k = clamp((pos - 1) / (di - 1), 0, 1), w = ITEMS.map(x => Math.max(0, x.peso + x.piu * k)); let r = Math.random() * w.reduce((a, b) => a + b, 0); for (let i = 0; i < w.length; i++) if ((r -= w[i]) < 0) return ITEMS[i]; return ITEMS[0]; }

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

// ---------- the boxes: real glass. Blender follows the light through the glass for a quarter of a turn (then a cube looks the same again);
// here each box is a card that always faces you and leafs through those pictures, a whole row in one draw ----------
const cuT = new THREE.Texture(); cuT.colorSpace = THREE.SRGBColorSpace; cuT.anisotropy = 4; { const im = new Image(); im.onload = () => { cuT.image = im; cuT.needsUpdate = true; }; im.src = CUBO.img; }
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

// ---------- eggs and seeds ----------
const G = m => decode(m).groups[0].geo, Q = new THREE.Quaternion(), E = new THREE.Euler(), P = new THREE.Vector3(), Z = new THREE.Vector3();
const lucM = cartoon(new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: 0.24, clearcoat: 0.8, clearcoatRoughness: 0.1 }), 0.4, 0.45); // enough light of their own: against the sun a red egg looked black
const pezzi = { uovo: G(mUovo), rosso: G(mRosso), seme: G(mSeme) };
export function pezzo(k) { const m = new THREE.Mesh(pezzi[k], lucM); m.castShadow = true; m.userData.keep = true; return m; }

// ---------- a thing that runs straight ahead on the ground and bounces off the edges: { s, u, a (its direction in the world), v } ----------
const pa = {}, pb = {};
export function corri(e, dt) { pathAt(e.s, pa); pathAt(e.s + 2, pb); const k = (pb.h - pa.h) / 2, r = e.a - pa.h; e.s += e.v * Math.cos(r) / clamp(1 - k * e.u, 0.6, 1.6) * dt; e.u += e.v * Math.sin(r) * dt;
  const lim = ROAD_HW - 0.6; if (Math.abs(e.u) > lim) { const era = Math.sin(r) * e.u > 0; e.u = Math.sign(e.u) * lim; if (era) { e.a = 2 * pa.h - e.a; return true; } } return false; }

// ---------- the aim: little arrows on the road, along the way the egg would take if you let it go now ----------
const NF = 13, freG = (() => { const g = new THREE.BufferGeometry(), p = [], c = [], ix = []; // one long arrowhead, and the same a little larger and dark under it
  for (const [e, y, k] of [[0.17, 0, 0.12], [0, 0.02, 1]]) { const w = 0.86 + e, l = 1.7 + e * 2.2, t = 1.25 + e * 2.6, o = p.length / 3; for (const [x, z] of [[0, l], [-w, l - 2.1], [-w, l - 2.1 - t], [0, l - t], [w, l - 2.1], [w, l - 2.1 - t]]) { p.push(x, y, z); c.push(k, k, k); } ix.push(o, o + 3, o + 1, o + 1, o + 3, o + 2, o, o + 4, o + 3, o + 3, o + 4, o + 5); }
  g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.setIndex(ix); return g; })();
const fre = new THREE.InstancedMesh(freG, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, opacity: 0.88, depthWrite: false, side: THREE.DoubleSide, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 }), NF);
fre.frustumCulled = false; fre.visible = false; fre.renderOrder = 4; for (let i = 0; i < NF; i++) fre.setColorAt(i, new THREE.Color(1, 1, 1));
const mirT = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); g.translate(64, 64); g.lineCap = 'round'; for (const [w, s] of [[15, 'rgba(60,10,10,.55)'], [8, '#fff']]) { g.lineWidth = w; g.strokeStyle = s; for (let k = 0; k < 4; k++) { g.beginPath(); g.arc(0, 0, 44, k * Math.PI / 2 + 0.28, (k + 1) * Math.PI / 2 - 0.28); g.stroke(); g.beginPath(); g.moveTo(Math.cos(k * Math.PI / 2) * 52, Math.sin(k * Math.PI / 2) * 52); g.lineTo(Math.cos(k * Math.PI / 2) * 30, Math.sin(k * Math.PI / 2) * 30); g.stroke(); } } const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const mir = new THREE.Sprite(new THREE.SpriteMaterial({ map: mirT, color: 0xff3b30, transparent: true, depthTest: false, depthWrite: false, toneMapped: false })); mir.visible = false; mir.renderOrder = 11;
export const miraG = new THREE.Group(); miraG.add(fre, mir);
const oro = new THREE.Color(0xffd23f), chiaro = new THREE.Color(0xffffff), rosso = new THREE.Color(0xff4a2e), cc = new THREE.Color(), sim = {}, pp = new THREE.Vector3();
// tipo: 'uovo' (arrows, and a golden sight where they lead: it jumps on the rival on the line and turns red), 'rosso' (the sight is always on
// who is about to be hit) or '' (nothing). Answers the rival on the line of fire
const LONTANO = 46, dove = new THREE.Vector3(); // how far ahead the sight waits, in metres
export function mira(tipo, { st, a, v, bots, preda, T, dt, s0, alt }) { const suolo = alt || groundAt; // alt: how high the egg flies, in the courses in the air
  fre.visible = tipo === 'uovo'; let colto = tipo === 'rosso' ? preda : null;
  let libero = false; if (tipo === 'uovo') { Object.assign(sim, { s: s0, u: st.u, a, v }); const passo = 5.6, q = (T * 9) % passo; let d = 0, i = 0; const h = 1.4 / v;
    let sotto = 1e9; for (let k = 0; k < 60 && i < NF; k++) { corri(sim, h); d += 1.4; if (!libero && d >= LONTANO) { libero = true; worldAt(sim.s, sim.u, dove); dove.y = suolo(sim.s, sim.u) + 1.5; } const t = d / v; for (const b of bots) if (b.on && !colto && Math.abs(b.s + b.v * t - sim.s) < 1.6 && Math.abs(b.u - sim.u) < 2.3) { colto = b; sotto = i; }
      if (d >= i * passo + q + 2) { worldAt(sim.s, sim.u, pp); P.set(pp.x, suolo(sim.s, sim.u) + (alt ? 0.7 : 0.12), pp.z); Q.setFromEuler(E.set(-Math.atan2(suolo(sim.s + 1.5, sim.u) - suolo(sim.s - 1.5, sim.u), 3) * Math.cos(sim.a - pathAt(sim.s, pa).h), sim.a, 0, 'YXZ')); Z.setScalar((1 + i * 0.11) * sstep(0, 3, d - 2) * sstep(NF * passo + 2, NF * passo - 8, d)); M4.compose(P, Q, Z); fre.setMatrixAt(i, M4); i++; } }
    for (let j = 0; j < NF; j++) { if (j >= i) { M4.makeScale(0, 0, 0); fre.setMatrixAt(j, M4); } fre.setColorAt(j, cc.copy(colto ? rosso : chiaro).lerp(oro, colto ? 0 : j / NF)); } fre.instanceMatrix.needsUpdate = true; fre.instanceColor.needsUpdate = true; }
  mir.visible = !!colto || libero; if (mir.visible) { const k = 1 - Math.exp(-dt * (colto ? 16 : 11)); if (colto) dove.copy(colto.mesh.position).setY(colto.mesh.position.y + 1.3); if (mir.userData.b === undefined) mir.position.copy(dove); else mir.position.lerp(dove, colto && mir.userData.t > 0.25 ? 1 : k);
    if (mir.userData.b !== colto) { mir.userData.b = colto; mir.userData.t = 0; } const t = mir.userData.t += dt; mir.scale.setScalar((colto ? 3.1 + 0.25 * Math.sin(T * 9) : 3.3) * (1 + (colto ? 1.5 : 0.4) * Math.exp(-t * 9))); mir.material.rotation = colto ? T * 1.6 : 0; mir.material.color.set(colto ? 0xff3b30 : 0xffd23f); mir.material.opacity = colto ? 1 : 0.92; } else mir.userData.b = undefined;
  return colto; }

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
