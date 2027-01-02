// The two travellers and all their costumes as full models made in Blender (blend/script/gioco.py -> personaggi/<id>.js).
// Each model is one skinned mesh per material: head, long hair, arms, legs and skirt follow the game's own poses, the eyes
// blink, the mouth talks, and the hair (with the eyebrows) can take any colour. If a file cannot be loaded, actors.js keeps
// the built-in shapes.
import * as THREE from 'three';
import { isMobile } from './core.js'; import { unisci } from './modelli.js'; import { fondi } from './leggero.js';
import { C } from './core.js';
import { segui } from './rete.js';

const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V3(0, 1, 0);
// which model each choice of the garage uses
export const MODEL_OF = { calopsita: 'lei', base: 'gabri' };
// rest pose of the models (metres, y up, facing +z)
const HEAD = V3(0, 1.27, 0.01), K = 0.95, HY = 0.725, HZ = 0.03;
const REST = { S: [0.13, 0.905, 0], E: [0.262, 0.765, -0.006], W: [0.352, 0.575, 0.045], D: [0.16, -1, 0.25], hip: [0.09, 0.5, 0], knee: [0.095, 0.3, 0.008], ank: [0.1, 0.13, -0.032] };
const rv = (k, s) => V3(REST[k][0] * s, REST[k][1], REST[k][2]);
export const SHOULDER = [0.135, 0.378];

// ---------- hair colours ----------
// three tones each: shadow, base, light. 'originale' keeps the colours of the model
export const HAIR = [
  { id: 'originale', name: 'Originale' },
  { id: 'biondo', name: 'Biondo', c: ['#d98a12', '#ffc02e', '#ffe680'] },
  { id: 'miele', name: 'Miele', c: ['#8a4a12', '#cf8528', '#ffc46a'] },
  { id: 'castano', name: 'Castano', c: ['#3a1a0c', '#7a3d1a', '#c47a3c'] },
  { id: 'cioccolato', name: 'Cioccolato', c: ['#1c0d08', '#40210f', '#8a5230'] },
  { id: 'nero', name: 'Nero corvino', c: ['#07070d', '#15151f', '#4a5a8a'] },
  { id: 'rame', name: 'Rosso rame', c: ['#8a2408', '#e0521a', '#ff9a4a'] },
  { id: 'ciliegia', name: 'Ciliegia', c: ['#5a0618', '#c2123c', '#ff5a7a'] },
  { id: 'platino', name: 'Platino', c: ['#c2b8a6', '#f3ead6', '#ffffff'] },
  { id: 'argento', name: 'Argento', c: ['#6d7a94', '#b4c0d6', '#f4f8ff'] },
  { id: 'rosa', name: 'Rosa confetto', c: ['#d63c88', '#ff7cb8', '#ffc4e0'] },
  { id: 'lilla', name: 'Lilla', c: ['#6a3cc0', '#a878f0', '#dcc4ff'] },
  { id: 'blu', name: 'Blu oceano', c: ['#0c2a8a', '#1f62e8', '#6ac0ff'] },
  { id: 'azzurro', name: 'Azzurro laguna', c: ['#0a86a8', '#22c8e0', '#a4f6ff'] },
  { id: 'menta', name: 'Verde menta', c: ['#0c8a62', '#2ed69a', '#b0ffd8'] },
  { id: 'unicorno', name: 'Unicorno', c: ['#ff6cb4', '#a878f0', '#3cc8f0'], fade: true },
];
const mixHex = (a, b, t) => '#' + C(a).lerp(C(b), t).getHexString();
// the three tones of a choice: an id of the list or any '#rrggbb'
export function hairTones(v) { if (/^#[0-9a-f]{6}$/i.test(v || '')) return { c: [mixHex(v, '#000000', 0.55), v, mixHex(v, '#ffffff', 0.42)] }; const h = HAIR.find(x => x.id === v); return h && h.c ? h : null; }
// recolours a colour attribute between three tones, following the light and dark strands of the original
export function tintHair(geo, tones) {
  const a = geo.attributes.color, p = geo.attributes.position; if (!a) return; const u = geo.userData;
  if (!u.hair0) { u.hair0 = a.array.slice(); let lo = 9, hi = 0, y0 = 1e9, y1 = -1e9; const L = u.hairL = new Float32Array(a.count);
    for (let i = 0; i < a.count; i++) { const l = L[i] = Math.sqrt(0.3 * a.getX(i) + 0.6 * a.getY(i) + 0.1 * a.getZ(i)); lo = Math.min(lo, l); hi = Math.max(hi, l); y0 = Math.min(y0, p.getY(i)); y1 = Math.max(y1, p.getY(i)); }
    // the middle tone of the original becomes the chosen colour, whatever its own brightness
    const med = L.slice().sort()[L.length >> 1]; for (let i = 0; i < L.length; i++) L[i] = L[i] < med ? 0.5 * (L[i] - lo) / Math.max(1e-4, med - lo) : 0.5 + 0.5 * (L[i] - med) / Math.max(1e-4, hi - med); u.hairY = [y0, y1]; }
  if (!tones) { a.array.set(u.hair0); a.needsUpdate = true; return; }
  const [d, b, l] = tones.c.map(C), c = new THREE.Color(), [y0, y1] = u.hairY;
  for (let i = 0; i < a.count; i++) { let t = u.hairL[i];
    if (tones.fade) { const y = 1 - (p.getY(i) - y0) / (y1 - y0); c.copy(y < 0.5 ? d : b).lerp(y < 0.5 ? b : l, y < 0.5 ? y * 2 : y * 2 - 1).multiplyScalar(0.62 + 0.5 * t); }
    else { if (t < 0.5) c.copy(d).lerp(b, t * 2); else c.copy(b).lerp(l, Math.min(1, (t - 0.5) * 1.5)); }
    a.setXYZ(i, c.r, c.g, c.b); }
  a.needsUpdate = true;
}

// ---------- loading ----------
const cache = {};
// a hiccup of the network: try again a few times before giving up (the simple figures of actors.js take the place)
const scarica = (id, n = 0) => (n > 1 ? import('./personaggi/' + id + '.js?' + n) : import('./personaggi/' + id + '.js')).catch(e => { if (n > 2) throw e; return new Promise(r => setTimeout(r, 500 * (n + 1))).then(() => scarica(id, n + 1)); });
export const inArrivoModello = id => scarica(MODEL_OF[id] || id); // only the file, ahead of time: it is unpacked when somebody wears it, and no start waits for it
const load = id => cache[id] ||= segui(scarica(id).then(m => decode(m.default)).catch(e => { delete cache[id]; throw e; }));
const lin = new Float32Array(256); for (let i = 0; i < 256; i++) { const c = i / 255; lin[i] = c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }
function decode(d) {
  const raw = atob(d.bin), u8 = new Uint8Array(raw.length); for (let i = 0; i < raw.length; i++) u8[i] = raw.charCodeAt(i);
  let o = 0; const n = d.nv, take = (T, k) => { const a = new T(u8.buffer, o, k); o += a.byteLength; return a; };
  const q = take(Uint16Array, n * 3), uv = take(Uint16Array, n * 2), ix = take(Uint16Array, d.ni), nr = take(Int8Array, n * 3), co = take(Uint8Array, n * 3), si = take(Uint8Array, n * 4), sw = take(Uint8Array, n * 4);
  const parts = d.groups.map(g => { const [v0, vn] = g.v, G = new THREE.BufferGeometry(), P = new Float32Array(vn * 3), K3 = new Float32Array(vn * 3), I = new Uint16Array(g.n);
    for (let i = 0; i < vn * 3; i++) { const j = v0 * 3 + i, a = i % 3; P[i] = d.min[a] + (d.max[a] - d.min[a]) * q[j] / 65535; K3[i] = lin[co[j]]; }
    for (let i = 0; i < g.n; i++) I[i] = ix[g.s + i] - v0;
    const A = (nm, arr, k, norm) => G.setAttribute(nm, new THREE.BufferAttribute(arr, k, norm));
    A('position', P, 3); A('normal', nr.slice(v0 * 3, (v0 + vn) * 3), 3, true); A('color', K3, 3); A('skinIndex', si.slice(v0 * 4, (v0 + vn) * 4), 4); A('skinWeight', sw.slice(v0 * 4, (v0 + vn) * 4), 4, true);
    if (g.t !== undefined) A('uv', uv.slice(v0 * 2, (v0 + vn) * 2), 2, true);
    G.setIndex(new THREE.BufferAttribute(I, 1)); return { g, G }; });
  // long hair bends in three stretches (nape, middle, tips) instead of turning all in one piece like a board: the points of the hair are shared by height among the head and three bones
  { const h = d.bones.indexOf('capelli'), T = d.bones.indexOf('testa'), n = d.bones.length, C = h < 0 ? [] : parts.filter(({ G }) => G.attributes.skinIndex.array.some((b, i) => b === h && G.attributes.skinWeight.array[i] > 127)); let yb = 9;
    for (const { G } of C) { const S = G.attributes.skinIndex.array, W = G.attributes.skinWeight.array, P = G.attributes.position.array; for (let i = 0; i < S.length; i++) if (S[i] === h && W[i] > 127) yb = Math.min(yb, P[(i >> 2) * 3 + 1]); }
    const l = 1.08 - yb; if (C.length && l > 0.16) { d.chioma = l; d.bones = [...d.bones, 'capelli2', 'capelli3'];
      for (const { G } of C) { const S = G.attributes.skinIndex.array, W = G.attributes.skinWeight.array, P = G.attributes.position.array; for (let i = 0; i < S.length / 4; i++) { const y = P[i * 3 + 1], u = (1.08 - y) / l, B = Math.round(255 * smo((1.30 - y) / 0.62) * smo((0.07 - P[i * 3 + 2]) / 0.10)), a = smo((u - 0.16) / 0.36), b = smo((u - 0.50) / 0.36), w2 = Math.round(B * a * (1 - b)), w3 = Math.round(B * a * b); S.set([T, h, n, n + 1], i * 4); W.set([255 - B, B - w2 - w3, w2, w3], i * 4); } } } }
  { const L = parts.filter(({ g }) => !g.e && g.a > 0.98 && g.t === undefined && !['pelle', 'capelli', 'sopracciglia'].includes(g.k)); if (L.length > 1) { // the plain surfaces (cloth, leather, metal) become one mesh: how rough and shiny each point is travels with the point
    let nv = 0, ni = 0; for (const { G } of L) { nv += G.attributes.position.count; ni += G.index.count; } const Z = new THREE.BufferGeometry(), I = nv > 65535 ? new Uint32Array(ni) : new Uint16Array(ni), S = new Uint8Array(nv * 3); for (const k in L[0].G.attributes) { const a = L[0].G.attributes[k], q = new a.array.constructor(nv * a.itemSize); let v = 0; for (const { G } of L) { q.set(G.attributes[k].array, v * a.itemSize); v += G.attributes.position.count; } Z.setAttribute(k, new THREE.BufferAttribute(q, a.itemSize, a.normalized)); }
    let v = 0, i = 0; for (const { g, G } of L) { const c = G.attributes.position.count, a = [(isMobile && g.c && !g.m ? Math.min(g.r, 0.26) : g.r) * 255, g.m ? 217 : 0, g.c && !g.m ? 255 : 0]; for (let j = 0; j < c; j++) S.set(a, (v + j) * 3); for (const x of G.index.array) I[i++] = x + v; v += c; } Z.setAttribute('aRMC', new THREE.BufferAttribute(S, 3, true)); Z.setIndex(new THREE.BufferAttribute(I, 1));
    // eyes and mouth stay in a piece of their own: white, iris and pupil are a millimetre apart, and semplifica() of leggero.js would crush them together (it leaves alone what has an attribute it does not know)
    const F = ['occhioL', 'occhioR', 'bocca'].map(n => d.bones.indexOf(n)), si = Z.attributes.skinIndex, vis = [], res = []; for (let t = 0; t < ni; t += 3) (F.includes(si.getX(I[t])) ? vis : res).push(I[t], I[t + 1], I[t + 2]);
    const pezzo = ix => { const m = new Map(), o = []; for (const x of ix) if (!m.has(x)) { m.set(x, o.length); o.push(x); } const q = new THREE.BufferGeometry(); for (const k in Z.attributes) { const a = Z.attributes[k], n = a.itemSize, b = new a.array.constructor(o.length * n); o.forEach((x, j) => { for (let c = 0; c < n; c++) b[j * n + c] = a.array[x * n + c]; }); q.setAttribute(k, new THREE.BufferAttribute(b, n, a.normalized)); } q.setIndex(ix.map(x => m.get(x))); return q; };
    const p0 = parts.indexOf(L[0]), U = { k: '', r: 1, m: 0, c: 0, e: 0, a: 1, u: 1 }; parts[p0] = { g: U, G: vis.length && res.length ? pezzo(res) : Z }; for (const q of L.slice(1)) parts.splice(parts.indexOf(q), 1);
    if (vis.length && res.length) { const G = pezzo(vis); G.setAttribute('intero', new THREE.BufferAttribute(new Uint8Array(G.attributes.position.count), 1)); parts.push({ g: { ...U, k: 'volto' }, G }); } } }
  const tex = d.tex.map(u => { const t = new THREE.TextureLoader().load(u); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; });
  return { d, parts, tex };
}
const BIONDI = new Set(['gabri', 'elfo']), LISCE = new Set(['maga', 'gattina', 'piratessa', 'kimono', 'fata', 'astronauta', 'felina', 'diavoletta', 'dama', 'abito_nero']); // her other looks: the same clean hair as the first one
// glossy cartoon materials: warm light of their own in the shade, a soft bright rim, a clear coat on what shines
function material(g, tex, id) {
  if (g.u) { const o = { vertexColors: true, roughness: 1, metalness: 1 }, m = isMobile ? new THREE.MeshStandardMaterial(o) : new THREE.MeshPhysicalMaterial({ ...o, clearcoat: 0.7, clearcoatRoughness: 0.12 }); m.onBeforeCompile = sh => unisci(sh, '0.17', '0.10', '(diffuseColor.rgb * 0.75 + 0.12) * 0.5', '2.6'); m.customProgramCacheKey = () => 'pulliunito'; return m; }
  const o = { vertexColors: true, roughness: g.r, metalness: g.m ? 0.85 : 0, map: g.t !== undefined ? tex[g.t] : null }, coat = g.c && !g.m && g.k !== 'pelle';
  if (g.a < 0.98) { o.transparent = true; o.opacity = g.a; o.depthWrite = false; o.side = THREE.DoubleSide; }
  if (g.k === 'capelli') o.roughness = g.c ? 0.34 : 0.62; if (g.k === 'pelle') o.roughness = 0.5;
  const m = coat ? new THREE.MeshPhysicalMaterial({ ...o, clearcoat: g.k === 'capelli' ? 0.35 : 0.7, clearcoatRoughness: 0.12 }) : new THREE.MeshStandardMaterial(o);
  const own = g.e ? '1.0' : g.k === 'pelle' ? '0.26' : g.m ? '0.10' : '0.17', rim = g.k === 'pelle' ? 'vec3(1.0, 0.72, 0.55) * 0.26' : '(diffuseColor.rgb * 0.75 + 0.12) * 0.5';
  const av = m.userData.avanti = { value: 0 }, chioma = g.k === 'capelli'; // hair: how much nearer to the camera it counts, so that the headrest behind it does not come through
  // the two real travellers: a band of light that runs across the strands, as on clean straight hair. It follows the light of the place, so at night it stays low
  const filo = chioma && (BIONDI.has(id) ? ['vec3(1.0, 0.95, 0.82)', '0.30', '0.10'] : id === 'lei' || LISCE.has(id) ? ['vec3(0.80, 0.84, 1.0)', '0.34', '0.16'] : null), luce = filo ? `{ vec3 su = normalize((viewMatrix * vec4(0.0, 1.0, 0.0, 0.0)).xyz), vista = normalize(vViewPosition), meta = normalize(normalize(su + vista * 0.35) + vista); float lum = dot(vColor.rgb, vec3(0.333)), onda = fract(sin(floor(vFilo * 46.0) * 12.9898) * 43758.5453) - 0.5; vec3 tg = normalize(su - normal * dot(normal, su) + normal * onda * 0.16);
  float c1 = dot(tg, meta), c2 = dot(normalize(tg + normal * 0.22), meta), amb = clamp(dot(reflectedLight.indirectDiffuse + reflectedLight.directDiffuse * 0.5, vec3(0.333)) / max(0.004, dot(diffuseColor.rgb, vec3(0.333))), 0.0, 1.0); outgoingLight += ${filo[0]} * amb * (${filo[1]} * pow(max(0.0, 1.0 - c1 * c1), 70.0) + ${filo[2]} * pow(max(0.0, 1.0 - c2 * c2), 14.0)); }` : '';
  m.onBeforeCompile = sh => { if (filo) { sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying float vFilo;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvFilo = atan(position.x, -position.z) + position.y * 0.05;'); sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vFilo;'); }
    if (chioma) { sh.uniforms.avanti = av; sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nuniform float avanti;').replace('#include <project_vertex>', '#include <project_vertex>\nif (avanti > 0.0) { vec4 qa = projectionMatrix * vec4(mvPosition.xyz + vec3(0.0, 0.0, avanti), 1.0); gl_Position.z = qa.z / qa.w * gl_Position.w; }'); }
    sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>', `float rimK = pow(1.0 - clamp(dot(normal, normalize(vViewPosition)), 0.0, 1.0), 2.6);
  outgoingLight += diffuseColor.rgb * ${own} + ${rim} * rimK; ${luce}
#include <opaque_fragment>`); };
  m.customProgramCacheKey = () => 'pulli' + own + g.k + (filo ? BIONDI.has(id) ? 'gabri' : 'lei' : ''); return m;
}

// ---------- face: closed and happy eyes are little curves drawn on the head ----------
const g2 = (x, a, w) => Math.exp(-Math.pow((x - a) / w, 2));
// (the same shape as head_shape in blend/script/personaggi.py)
const smo = t => { t = Math.min(1, Math.max(0, t)); return t * t * (3 - 2 * t); };
// his face is cut by planes with soft edges: side, jaw, front of the chin, bottom (VISO in art/blender/personaggi.py)
const piano = (x1, y1, x2, y2) => { const n = Math.hypot(y1 - y2, x1 - x2), a = (y1 - y2) / n, b = (x2 - x1) / n; return [a, b, x1 * a + y1 * b]; };
const VISO = { m: 7, q: 22, fianco: piano(0.257, -0.010, 0.234, -0.190), mascella: piano(0.234, -0.190, 0.140, -0.296), davanti: piano(0.262, -0.120, 0.238, -0.292), fondo: 0.296, mento: 0.016, zigomi: 0.022, guance: 0.042 };
function spigoli(a, b, al) { if (a >= 0) return 0; const V = VISO, F = 1 - smo((al - 1.15) / 0.75), X = 0.2598 * Math.cos(a) * Math.sin(al), Y = 0.2883 * Math.sin(a), Z = 0.2611 * Math.cos(a) * Math.cos(b), m = 2 + V.m * F;
  let G = Math.pow(Math.pow(Math.abs(Math.cos(a)), m) + Math.pow(-Math.sin(a), m), V.q / m) + Math.pow(-Y / V.fondo, V.q); for (const [P, v, f] of [[V.fianco, X, 1], [V.mascella, X, 1], [V.davanti, Z, F]]) G += Math.pow(Math.max(0, P[0] * v + P[1] * Y) / P[2] * f, V.q); return (Math.pow(G, -1 / V.q) - 1) * smo(-a / 0.50); }
// the two real travellers have their own heads (ritratto in art/blender/personaggi.py)
function ritratto(id, la, lo, off) { const a = la * Math.PI / 180, b = lo * Math.PI / 180, f = Math.max(0, Math.cos(b)), s = Math.abs(Math.sin(b)), al = Math.abs(b), G = id === 'gabri';
  let k = 1 + 0.022 * g2(a, 0.62, 0.35) * f - 0.02 * g2(a, 0.12, 0.3) * g2(al, 1.25, 0.3);
  if (G) k += spigoli(a, b, al) + VISO.mento * smo((0.60 - al) / 0.36) * smo((a + 1.10) / 0.30) * smo((-0.68 - a) / 0.14) - 0.012 * g2(a, -0.665, 0.060) * g2(al, 0, 0.26) + VISO.zigomi * g2(a, -0.17, 0.13) * g2(al, 0.86, 0.25) - VISO.guance * g2(a, -0.50, 0.17) * g2(al, 0.82, 0.22) + 0.012 * g2(a, 0.21, 0.09) * g2(al, 0.38, 0.28) - 0.020 * g2(a, 0, 0.12) * g2(al, 0.42, 0.18) + 0.118 * g2(a, -0.282, 0.080) * g2(al, 0, 0.098) + 0.074 * g2(a, -0.09, 0.15) * g2(al, 0, 0.060) + 0.040 * g2(a, -0.318, 0.050) * g2(al, 0.150, 0.052);
  else k += 0.034 * g2(a, -0.24, 0.20) * g2(al, 0.78, 0.34) - 0.108 * smo((-a - 0.5) / 0.62) * smo(s * 1.25) - 0.014 * g2(a, -0.03, 0.10) * g2(al, 0.40, 0.17) + 0.112 * g2(a, -0.265, 0.078) * g2(al, 0, 0.074) + 0.064 * g2(a, -0.11, 0.13) * g2(al, 0, 0.050);
  const r = 0.272 * k + off; return V3(Math.cos(a) * Math.sin(b) * (G ? 0.955 : 0.975) * r, Math.sin(a) * (G ? a > 0 ? 1.12 : 1.06 : 1.07) * r, Math.cos(a) * Math.cos(b) * 0.96 * r); }
function face(la, lo, off, id) { if (id === 'gabri' || id === 'lei') return ritratto(id, la, lo, off);
  const a = la * Math.PI / 180, b = lo * Math.PI / 180, f = Math.max(0, Math.cos(b)), s = Math.abs(Math.sin(b)), al = Math.abs(b);
  let k = 1 + 0.062 * g2(a, -0.40, 0.27) * g2(al, 0.74, 0.42) - 0.115 * smo((-a - 0.55) / 0.62) * smo(s * 1.25) + 0.034 * g2(a, -1.0, 0.3) * f * f + 0.022 * g2(a, 0.62, 0.35) * f - 0.02 * g2(a, 0.12, 0.3) * g2(al, 1.25, 0.3);
  k += 0.095 * g2(a, -0.235, 0.075) * g2(al, 0, 0.085) + 0.028 * g2(a, -0.09, 0.13) * g2(al, 0, 0.07); const r = 0.272 * k + off;
  return V3(Math.cos(a) * Math.sin(b) * 1.03 * r, Math.sin(a) * 1.07 * r, Math.cos(a) * Math.cos(b) * 0.96 * r); }
// (the newer heads bring these curves with them, drawn on their own face in Blender: `archi` = [which, thickness, points...])
function arcs(me, mat, id, archi) { const G = [new THREE.Group(), new THREE.Group()];
  if (archi) { for (const [k, r, ...p] of archi) G[k].add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p.map(q => V3(...q))), p.length > 3 ? 14 : 6, r, 7), mat)); for (const g of G) fondi(g); return G; }
  for (const s of [-1, 1]) for (const k of [0, 1]) { const pts = []; for (let i = 0; i <= 8; i++) { const u = i / 4 - 1; pts.push(id === 'gabri' ? face(k ? 5 - 6.5 * u * u : -2.6 + 3.2 * u * u, s * 23.5 + u * 11, 0.006, id) : face(k ? 3 - 11 * u * u : -9 + 6 * u * u, s * 25 + u * 13.5, 0.008, id)); }
    const add = (p, r) => { const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p), 14, r, 7), mat); G[k].add(m); };
    add(pts, id === 'gabri' ? 0.0045 : me ? 0.0062 : 0.0078);
    if (!me) for (const e of [0, 1]) { const la = (k ? -7 : -4) + e * 0.5, l0 = s * (38 - e * 5); add([face(la - (k ? -e * 6 : e * 3), l0, 0.008, id), face(la + (k ? 2 + e * 5 : -3 - e * 3), l0 + s * 3, 0.016, id), face(la + (k ? 5 + e * 5 : -4 - e * 5), l0 + s * 6, 0.024, id)], 0.0042); } }
  for (const g of G) fondi(g); return G; }

// ---------- a model worn by a traveller ----------
const M4 = () => new THREE.Matrix4(), one = V3(1, 1, 1), tq = new THREE.Quaternion(), ta = V3(), tb = V3();
class Model {
  constructor(p, data, me) {
    const { d, parts, tex } = data; this.p = p; this.id = d.id; this.me = me; this.chiusa = !me || d.id === 'gabri' || !!d.archi; /* a closed mouth opens when it talks, an open one closes */ const bones = this.b = {}, inv = [];
    this.limbs = {};
    const headG = this.headG = new THREE.Group(), k = K / p.head.scale.x; p.head.add(headG);
    const list = d.bones.map(n => { const b = bones[n] = new THREE.Bone(); let par = p.P, I = M4();
      const s = n.endsWith('L') ? 1 : -1, limb = (A, B) => { const a = rv(A, s), e = B === 'D' ? a.clone().add(rv('D', s)) : rv(B, s), dir = e.clone().sub(a), L = B === 'D' ? 0.1 : dir.length(); dir.normalize(); const q = new THREE.Quaternion().setFromUnitVectors(UP, dir); this.limbs[n] = { dir, q, L }; I.compose(a, q, one).invert(); };
      if (n === 'corpo') { par = p.torso; b.position.set(0, HY, HZ); b.scale.setScalar(K); I.makeTranslation(-HEAD.x, -HEAD.y, -HEAD.z); }
      else if (d.chioma && n.startsWith('capelli')) { const j = +n.slice(7) || 1, l = d.chioma, c = q => V3(0, q > 1 ? 1.08 - l * (q === 2 ? 0.34 : 0.68) : 1.13, -0.22); par = j > 1 ? bones[j > 2 ? 'capelli2' : 'capelli'] : p.head; b.position.copy(c(j)).sub(j > 1 ? c(j - 1) : HEAD); if (j === 1) { b.position.multiplyScalar(k); b.scale.setScalar(k); } I.makeTranslation(...c(j).negate().toArray()); }
      else if (n === 'testa' || n === 'capelli') { par = n === 'capelli' && p.head.userData.back ? p.head.userData.back : p.head; b.scale.setScalar(k); I.makeTranslation(-HEAD.x, -HEAD.y, -HEAD.z); }
      else if (n.startsWith('occhio') || n === 'bocca') { par = p.head; const c = V3(...(d.pts[n] || [0, 1.27, 0.2])); b.position.copy(c).sub(HEAD).multiplyScalar(k); b.scale.setScalar(k); I.makeTranslation(-c.x, -c.y, -c.z); }
      else if (n.startsWith('braccio')) limb('S', 'E'); else if (n.startsWith('avambraccio')) limb('E', 'W'); else if (n.startsWith('mano')) limb('W', 'D');
      else if (n.startsWith('coscia') || n.startsWith('gonna')) limb('hip', 'knee'); else if (n.startsWith('stinco') || n.startsWith('orlo')) limb('knee', 'ank');
      else { const a = rv('ank', s); I.makeTranslation(-a.x, -a.y, -a.z); b.scale.setScalar(K); }
      par.add(b); inv.push(I); return b; });
    this.k = k; const sk = this.sk = new THREE.Skeleton(list, inv);
    this.meshes = parts.map(({ g, G }) => { const m = new THREE.SkinnedMesh(G, material(g, tex, d.id)); m.userData.k = g.k; m.frustumCulled = false; m.castShadow = g.a > 0.98 && !g.e && g.k !== 'volto'; m.receiveShadow = true; p.P.add(m); m.bind(sk, new THREE.Matrix4()); if (g.a < 0.98) m.renderOrder = 2; return m; });
    this.hasEyes = !!d.pts.occhioL; if (this.hasEyes) { this.lash = new THREE.MeshStandardMaterial({ color: me ? 0x5a2f14 : 0x140c18, roughness: 0.4 }); this.arcs = arcs(me, this.lash, d.id, d.archi); for (const a of this.arcs) { a.scale.setScalar(k); a.visible = false; headG.add(a); } }
    this.ch = d.chioma ? Math.min(1, d.chioma / 0.45) : 0; if (this.ch) { this.c0 = this.b.capelli.position.clone(); for (const m of this.meshes) if (m.userData.k === 'capelli' && m.material.userData.avanti) m.onBeforeRender = (r, s, cam) => { m.material.userData.avanti.value = this.copre(cam); }; }
    this.legs(0, null); this.pettina(0); this.mouth = 0;
  }
  // one bone from a to b (in the traveller's space), stretched along its length
  limb(n, a, b, w = 1, flat = 1) { const l = this.limbs[n], o = this.b[n], L = ta.subVectors(b, a).length() || 1e-4; tb.copy(ta).divideScalar(L); tq.setFromUnitVectors(l.dir, tb); o.position.copy(a); o.quaternion.copy(tq).multiply(l.q); o.scale.set(K * w, L / l.L, K * w * flat); }
  arm(i, s, e, h) { const S = i ? 'R' : 'L', d = V3().subVectors(h, e).normalize(), w = h.clone().addScaledVector(d, -0.055);
    this.limb('braccio' + S, s, e, 1.04); this.limb('avambraccio' + S, e, w, 1.04);
    const l = this.limbs['mano' + S], o = this.b['mano' + S]; tq.setFromUnitVectors(l.dir, d); o.position.copy(w); o.quaternion.copy(tq).multiply(l.q); o.scale.setScalar(K); }
  // k: 0 sitting in the kart, 1 standing; leg(i) gives hip, knee and ankle of the walking pose
  legs(k, leg) { this.su = k; if (!this.ch) this.b.capelli.rotation.x = 0.34 * (1 - k); // sitting, the hair falls behind the seat
    for (let i = 0; i < 2; i++) { const S = i ? 'L' : 'R', x = i ? 0.088 : -0.088, sit = [V3(x, 0.0, 0.03), V3(x * 1.05, 0.05, 0.31), V3(x * 1.05, -0.16, 0.42)];
    const st = leg ? leg(i) : sit, [h, n, a] = sit.map((v, j) => v.clone().lerp(st[j], k)), f = 0.5 + 0.5 * k;
    this.limb('coscia' + S, h, n); this.limb('stinco' + S, n, a); this.limb('gonna' + S, h, n, 1, f); this.limb('orlo' + S, n, a, 1, f);
    const o = this.b['piede' + S]; o.position.copy(a); o.scale.setScalar(k > 0.5 ? K : 0.001); } }
  // long hair: sitting it goes over the seat and falls behind it, with the speed it stretches back and a wave runs down to the tips; who turns round has it straight down the back
  pettina(t) { if (!this.ch) return; const p = this.p, r = p.head.userData.back ? p.head.userData.back.rotation : { x: 0, z: 0 }, q = Math.max(0, Math.cos(p.yaw || 0)), x = r.x * q, z = r.z * q, v = Math.min(1, Math.max(0, (x - 0.15) / 0.5)), s = (1 - this.su) * this.ch * (0.3 + 0.7 * q), o = (f, a) => Math.sin(t * 7.4 - f) * a * v, { capelli: a, capelli2: b, capelli3: c } = this.b;
    a.position.copy(this.c0); a.position.y += 0.03 * s * this.k; a.position.z -= 0.06 * s * this.k; a.rotation.set(0.85 * s + 0.2 * x, 0, z * 0.5); b.rotation.set(-0.35 * s + 0.2 * x + o(0.9, 0.05), 0, z * 0.6 + o(1.4, 0.03)); c.rotation.set(-0.40 * s + 0.2 * x + o(2.0, 0.10), 0, z * 0.7 + o(2.6, 0.05)); b.scale.x = 1 - 0.05 * v; c.scale.x = 1 - 0.09 * v; }
  // seen from behind, sitting: the hair covers the headrest
  copre(cam) { const h = this.p.head.matrixWorld.elements, x = cam.matrixWorld.elements, d = ta.set(x[12] - h[12], x[13] - h[13], x[14] - h[14]).normalize(), f = -(d.x * h[8] + d.y * h[9] + d.z * h[10]) / (Math.hypot(h[8], h[9], h[10]) || 1); return 0.26 * smo((f + 0.05) / 0.4) * (1 - this.su); }
  face(t, mode, blink) { this.pettina(t); const m = this.b.bocca, k = this.k, sad = mode === 'sad', talk = mode === 'talk';
    if (this.arcs) { const shut = blink || sad, joy = mode === 'happy'; this.arcs[0].visible = shut; this.arcs[1].visible = joy && !shut; const e = shut || joy ? 0.0001 : k; this.b.occhioL.scale.setScalar(e); this.b.occhioR.scale.setScalar(e); }
    const T = talk ? 1 : 0, y = !this.chiusa ? 1 - 0.45 * T * (0.5 + 0.5 * Math.sin(t * 19)) : 1 + 1.1 * T * (0.5 + 0.5 * Math.sin(t * 19)), j = mode === 'happy' ? 1.18 : 1;
    m.scale.set(k * j * (1 - 0.12 * T), k * y * j, k); m.rotation.z = sad ? Math.PI : 0; }
  hair(tones) { for (const m of this.meshes) { if (m.userData.k === 'capelli') tintHair(m.geometry, tones); else if (m.userData.k === 'sopracciglia') tintBrow(m.geometry, tones); } }
  remove() { for (const m of this.meshes) { m.parent.remove(m); m.material.dispose(); } for (const n in this.b) this.b[n].removeFromParent(); this.headG.removeFromParent(); this.headG.traverse(o => o.geometry && o.geometry.dispose()); this.sk.dispose(); if (this.lash) this.lash.dispose(); }
}
function tintBrow(geo, tones) { const a = geo.attributes.color, u = geo.userData; u.c0 ||= a.array.slice(); if (!tones) a.array.set(u.c0); else { const c = C(tones.c[0]).lerp(C(tones.c[1]), 0.3); for (let i = 0; i < a.count; i++) a.setXYZ(i, c.r, c.g, c.b); } a.needsUpdate = true; }

// puts a model on; answers the model, or null when another one was chosen meanwhile. Throws if the file is missing
export async function wearModel(p, id, me) {
  const want = p.wantModel = MODEL_OF[id] || id; const data = await load(want); if (p.wantModel !== want) return null;
  if (p.model) { if (p.model.id === want) return p.model; p.model.remove(); p.model = null; }
  p.model = new Model(p, data, me); p.model.hair(p.hairTones || null); return p.model;
}
