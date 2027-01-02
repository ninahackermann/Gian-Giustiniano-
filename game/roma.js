// Visita Roma: palazzi along the road, umbrella pines and cypresses in the parks, staircases on the road and the great
// monuments. Everything is modelled in Blender (blend/script/roma.py -> modelli/roma_*.js) and loaded when the course is chosen.
import * as THREE from 'three';
import { makePerson, facingRoad } from './people.js';
import { rng, clamp, lerp, sstep, worldAt, pathAt, roadY, heightAt, ROAD_HW, STAIRS, STEP_H, isMobile, inStairs, ROMA_BENDS, bendLen, project, RQ, ROMA_L, rs, camera } from './core.js';
import { loadModel, build, cartoon } from './modelli.js';
import { vero, grana } from './vero.js';
import { timeU } from './strade.js';
import { seraU, mantoDi } from './manto.js';
import { PLANTS } from './alberi.js';
import { Botteghe, insegneNotte } from './botteghe.js';
import { MP, sopraCarbonara, vivi } from './pasta.js';
import { alMercato } from './mercato.js';
import { monumento, campata, busto, panchina, mongolfiera, orizzonte, luceAcqua, altare, luceBandiere } from './monumenti.js';
import { semeDi, primaDi } from './lesto.js';
import { sfuma } from './velo.js';
import { pappamobile, corona, strade, pianta, caseLoad, caseSera, casePronte, caseVesti, terra, VIALE, GIGANTI, gigantiLoad, gigantiVesti, gigante } from './roma_vivo.js';

const V3 = (x, y, z) => new THREE.Vector3(x, y, z), C = h => new THREE.Color(h);
const q0 = new THREE.Quaternion(), e0 = new THREE.Euler();
const mtx = (x, y, z, ry = 0, sx = 1, sy = 1, sz = 1, rx = 0, rz = 0) => new THREE.Matrix4().compose(V3(x, y, z), q0.clone().setFromEuler(e0.set(rx, ry, rz, 'YXZ')), V3(sx, sy, sz));

// ---------- materials, one per kind of surface ----------
const mat = (o, own = 0.13, rim = 0.3) => cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, ...o }), own, rim);
const real = (kind, o, scale) => vero(new THREE.MeshStandardMaterial({ vertexColors: true, ...o }), kind, scale);
const MATS = { pietra: real('pietra', { roughness: 0.84 }), muro: real('muro', { roughness: 0.93 }), lucido: real('liscio', { roughness: 0.3 }), foglia: real('verde', { roughness: 0.8 }),
  finestra: real('liscio', { roughness: 0.08, metalness: 0.25, emissive: 0xffb347, emissiveIntensity: 0 }), luce: mat({ roughness: 0.3, emissive: 0xffc860, emissiveIntensity: 0.4 }), acqua: mat({ roughness: 0.05, metalness: 0.05, emissive: 0x1a8ca4, emissiveIntensity: 0.06 }, 0.05, 0.1),
  marmo: real('marmo', { roughness: 0.8 }), mattone: real('mattone', { roughness: 0.92 }), liscia: real('liscio', { roughness: 0.55 }), tetto: real('casa', { roughness: 0.9 }) };
// the Vittoriano is of Botticino marble, much whiter than travertine: it must stand out against the warm sky
const BIANCO = { ...MATS, pietra: real('marmo', { roughness: 0.62, color: new THREE.Color(0.98, 1.02, 1.11), emissive: 0xf2f4ff, emissiveIntensity: 0.05 }) };
const vittoriano = () => { const g = build(K.vittoriano, { mats: BIANCO }); g.traverse(o => { if (!o.isMesh || o.material !== BIANCO.pietra || o.geometry.userData.tinto) return; const G = o.geometry, P = G.attributes.position, N = G.attributes.normal, K0 = G.attributes.color; G.userData.tinto = true;
    for (let i = 0; i < P.count; i++) { const R = K0.getX(i), g0 = K0.getY(i), b = K0.getZ(i), x = P.getX(i), y = P.getY(i), z = Math.abs(P.getZ(i)); if (g0 > R * 1.5) K0.setXYZ(i, 0.030, 0.062, 0.050); // dark bronze: horses, chariots, the king
      else if (b < R * 0.42 && y > 19) K0.setXYZ(i, 0.13, 0.065, 0.032); else { let k = 1; if (x > 29 && z < 37 && y > 19 && y < 37.6) k = 0.42 + 0.25 * (y - 19) / 18; else if (y < 1) k = 0.86; if (N.getY(i) < -0.5) k *= 0.7; K0.setXYZ(i, R * k, g0 * k, b * k); } } K0.needsUpdate = true; }); return g; }; // the portico behind the columns is in the shade
// the giant carbonara keeps its appetizing, glossy look
const TEMPIO = real('marmo', { roughness: 0.7, color: new THREE.Color(1.08, 1.10, 1.14), emissive: 0xfff4e2, emissiveIntensity: 0.06 });
const CIBO = Object.fromEntries(['pietra', 'muro', 'lucido', 'foglia', 'finestra', 'luce', 'acqua'].map(k => [k, mat({ roughness: k === 'lucido' ? 0.16 : 0.42 }, 0.16, 0.22)]));
const glowTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'), gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,236,170,1)'); gr.addColorStop(0.22, 'rgba(255,196,96,.55)'); gr.addColorStop(1, 'rgba(255,150,40,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
const glowMat = new THREE.PointsMaterial({ map: glowTex, size: 5, sizeAttenuation: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0, toneMapped: false });
// the evening falls during the race: windows light up, lamps glow, the monuments are softly floodlit
const C0 = new THREE.Color();
export function romaNight(n) {
  MATS.finestra.emissiveIntensity = n * 0.95; MATS.luce.emissiveIntensity = 0.4 + n * 2.2; glowMat.opacity = n; glowMat.visible = n > 0.02;
  luceAcqua.value = 1 - 0.42 * n; insegneNotte(n); caseSera(n); seraU.value = n;
  for (const k of ['pietra', 'muro', 'marmo', 'mattone', 'liscia', 'tetto']) { MATS[k].emissive.setHex(0xffa860); MATS[k].emissiveIntensity = n * 0.09; }
  MATS.acqua.emissiveIntensity = 0.12 + n * 0.5; BIANCO.pietra.emissive.setHex(0xf2f4ff).lerp(C0.set(0xffe2b8), n); BIANCO.pietra.emissiveIntensity = 0.05 + n * 0.45; luceBandiere(n);
}

// ---------- the models ----------
const PROPS = ['lampione', 'nasone', 'vaso', 'limone', 'vespa', 'tavolino', 'bancarella'];
const NUOVI = ['cesare', 'pappamobile', 'guardia', 'rovina_a', 'rovina_b', 'rovina_c', 'rovina_d'];
const K = {}; let ready = false, asked = null; // decoded models by id
// loads all of Rome once; the course can be driven meanwhile, and the caller rebuilds the road when it answers
export function romaLoad() {
  return asked ||= Promise.all([...new Set([...MON.filter(m => !m.mio).map(m => m.id), ...PROPS, ...NUOVI, 'pino', 'pino_l', 'cipresso'])].map(id => loadModel('roma_' + id).then(d => { K[id] = d; })).concat(caseLoad(), gigantiLoad()))
    .then(() => { ready = true; }).catch(e => { asked = null; throw e; });
}
export const romaReady = () => ready;
// many copies of a model in one chunk: one instanced mesh per material
class Copies {
  constructor() { this.by = {}; }
  add(id, m, tint) { (this.by[id] ||= { m: [], c: [] }).m.push(m); this.by[id].c.push(tint || WHITE); }
  group(grp, sfx = '', only = null, cast = null) { const out = [];
    for (const [id, { m }] of Object.entries(this.by)) { if (!PLANTS[id] || only && !only(id)) continue; const c = new THREE.Color(); for (const [g, mt, sh] of PLANTS[id]) { const me = new THREE.InstancedMesh(g, mt, m.length); m.forEach((x, i) => { me.setMatrixAt(i, x); const v = 0.8 + ((i * 0.618) % 1) * 0.36; me.setColorAt(i, c.setRGB(v, v, v * 0.95)); }); me.castShadow = sh; me.receiveShadow = true; me.userData.keep = true; grp.add(me); out.push(me); } }
    for (const [id, { m, c }] of Object.entries(this.by)) { if (PLANTS[id] || only && !only(id)) continue; const d = K[id + sfx] || K[id]; let im = null, ic = null;
      for (const gr of d.groups) { const me = new THREE.InstancedMesh(gr.geo, MATS[gr.k] || MATS.pietra, m.length);
        if (!im) { m.forEach((x, i) => me.setMatrixAt(i, x)); im = me.instanceMatrix; } else me.instanceMatrix = im;
        if (gr.k === 'muro') { if (!ic) { c.forEach((x, i) => me.setColorAt(i, x)); ic = me.instanceColor; } else me.instanceColor = ic; }
        me.castShadow = !!cast && cast(id, gr.k); me.receiveShadow = !sfx; me.userData.keep = true; grp.add(me); out.push(me); } }
    return out; }
}
const WHITE = C(0xffffff);

// ---------- merged geometry builder (stairs, washing lines) ----------
const BOX = new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, 0).toNonIndexed();
const BALL = new THREE.IcosahedronGeometry(1, 2).toNonIndexed();
class M {
  constructor() { this.p = []; this.n = []; this.c = []; }
  add(geo, m, c) { const P = geo.attributes.position, N = geo.attributes.normal, nm = new THREE.Matrix3().getNormalMatrix(m), v = V3(0, 0, 0), n = V3(0, 0, 0);
    for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i).applyMatrix4(m); n.fromBufferAttribute(N, i).applyMatrix3(nm).normalize(); this.p.push(v.x, v.y, v.z); this.n.push(n.x, n.y, n.z); this.c.push(c.r, c.g, c.b); } }
  mesh(mt) { if (!this.p.length) return null; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(this.n, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(this.c, 3));
    const me = new THREE.Mesh(g, mt); me.castShadow = me.receiveShadow = true; return me; }
}

// where each monument goes. VISTA monuments stand dead ahead at the end of a straight (bend = index in ROMA_BENDS,
// L = metres beyond the start of the bend, z = sideways shift), so you see them coming while you drive, then the road
// turns around them. The others stand beside the road (s, u: + = left).
export const MON = [
  { s: 170, u: 0, fisso: true, id: 'arco', span: true, name: 'Arco di Costantino', fact: 'Del 315 d.C.: ci passi sotto!', h: 30 },
  { bend: 0, L: 168, id: 'colosseo', big: true, name: 'Colosseo', fact: "L'Anfiteatro Flavio, dell'80 d.C.", h: 52 },
  { s: 446, u: -21, id: 'fori', name: 'Foro Romano', fact: 'Templi, colonne e la Colonna Traiana', h: 26, clear: [369, 524, -1] },
  { s: 426, u: 13, id: 'foro', mio: true, name: 'Fori Imperiali', fact: 'Templi, archi e la Basilica di Massenzio', h: 30, dopo: 60, clear: [336, 513, 1] },
  { bend: 1, L: 121, id: 'vittoriano', dopo: 90, name: 'Il Vittoriano', fact: "L'Altare della Patria, tutto di marmo bianco", h: 80 },
  { bend: 2, L: 108, sc: 3.5, id: 'carbonara', big: true, name: 'Carbonara Gigante', fact: 'Guanciale, uovo, pecorino e pepe!', h: 76 },
  { s: 1192, u: 25, id: 'tritone', mio: true, small: true, clear: [1174, 1210, 1] },
  { s: 1204, u: -77, id: 'castello', mio: true, name: "Castel Sant'Angelo", fact: "Il ponte degli angeli e l'angelo in cima", h: 58, clear: [1156, 1246, -1] },
  { bend: 3, L: 97, sc: 3.1, id: 'barcaccia', dopo: 105, mio: true, small: true, spazio: 48, name: 'La Barcaccia', fact: 'La barca di pietra di Bernini, ai piedi della scalinata', h: 9 },
  { bend: 3, L: 134, id: 'trinita', name: 'Trinità dei Monti', fact: 'In cima alla Scalinata di piazza di Spagna', h: 40 },
  { s: 1706, u: 26, id: 'borghese', dopo: 40, small: true, name: 'Villa Borghese', fact: 'Il parco dei pini: plana!', h: 14 },
  { s: 1652, u: -38, id: 'esculapio', mio: true, small: true, spazio: 24, name: 'Laghetto di Villa Borghese', fact: 'Il tempio di Esculapio sull\'acqua', h: 15 },
  { s: 1948, u: 0, id: 'porta', mio: true, span: true, name: 'Porta del Popolo', fact: 'Le mura di Roma: ci passi sotto!', h: 24 },
  { bend: 4, L: 126, id: 'popolo', dopo: 110, name: 'Piazza del Popolo', fact: "L'obelisco e le chiese gemelle", h: 36 },
  { bend: 4, L: 160, z: -24, id: 'gemella' }, { bend: 4, L: 160, z: 24, id: 'gemella' },
  { s: 2229, u: -22, id: 'navona', name: 'Piazza Navona', fact: 'La Fontana dei Quattro Fiumi', h: 28, clear: [2143, 2324, -1] },
  { s: 2300, u: 27, id: 'colonna', mio: true, small: true, spazio: 11, name: 'Colonna di Marco Aurelio', fact: 'Un racconto scolpito a spirale', h: 40, clear: [2283, 2320, 1] },
  { bend: 5, L: 122, id: 'pantheon', dopo: 80, name: 'Pantheon', fact: "La cupola con l'oculo, di 2000 anni fa", h: 44 },
  { s: 2546, u: 23, id: 'elefante', mio: true, small: true },
  { s: 2612, u: -27, id: 'marcello', mio: true, small: true, spazio: 48, name: 'Teatro di Marcello', fact: 'Più antico del Colosseo', h: 28, clear: [2578, 2646, -1] },
  { s: 2662, u: 29, id: 'ercole', mio: true, small: true, clear: [2644, 2680, 1] },
  { bend: 6, L: 142, id: 'trevi', dopo: 90, name: 'Fontana di Trevi', fact: 'Plana sopra e lancia una moneta!', h: 32 },
  { s: 612, u: 36, id: 'piramide', mio: true, small: true, spazio: 36, name: 'Piramide Cestia', fact: 'Una piramide a Roma, da più di 2000 anni', h: 27, clear: [574, 650, 1] },
  { s: GIGANTI.lupa.s, u: 0, fisso: true, id: 'lupa', mio: true, span: true, name: 'La Lupa', fact: 'Allatta due pulli: in latino vuol dire pulcini', h: 46 },
  { s: GIGANTI.bocca.s, u: 0, fisso: true, id: 'bocca', mio: true, span: true, name: 'Bocca della Verità', fact: 'Morde la mano ai bugiardi!', h: 42 },
  { s: 95, u: 268, fisso: true, id: 'sanPietro', mio: true, lontano: true },
];
// the cockatiels' nest sits just after the start/finish line on the left (s ≈ 92, u = 26): keep that corner open so it is always in view
// the monuments along the straights are placed on the plan (rs takes them to the road); the space around them keeps its size
for (const m of MON) if (m.bend === undefined && !m.fisso) { const d = rs(m.s) - m.s; m.s += d; if (m.clear) m.clear = [m.clear[0] + d, m.clear[1] + d, m.clear[2]]; }
const CLEAR = [[130, 210, 0], [2236, rs(2170 * RQ), 0], [18, 168, 1]];
const nearNest = (s, u) => s > 20 && s < 165 && u > 8;
const PARKS = [[2236, rs(2170 * RQ)]];
const GIG = Object.values(GIGANTI), largo = s => GIG.some(g => s > g.da && s < g.a), sotto = (s, m = 0) => GIG.some(g => Math.abs(s - g.s) < 9 + m), sgombro = s => GIG.some(g => s > g.s - 47 && s < g.s + 18); // (where the houses stand back for the two giants astride the road; where their feet are; where nothing stands in front of them)
// the ruins of the forums are everywhere in Rome: [metre of road, metres to the side (+ = left), model, size, turn]
const FORI = [[438, 33, 'rovina_a', 1.25, 0.2], [492, 30, 'rovina_d', 1.1, -0.2], [1572, -27, 'rovina_d', 1.1, 0], [1690, 25, 'rovina_c', 1.15, 0.1], [2262, 31, 'rovina_a', 1.3, 0.1], [2296, -27, 'rovina_b', 1.2, 0], [2352, 29, 'rovina_d', 1.25, 0], [2398, -30, 'rovina_c', 1.35, -0.1], [2452, 30, 'rovina_b', 1.25, 0.1], [2560, 28, 'rovina_c', 1.3, 0], [2598, -29, 'rovina_a', 1.35, 0], [2662, 31, 'rovina_b', 1.3, 0], [2716, -28, 'rovina_d', 1.2, 0], [2768, 28, 'rovina_a', 1.2, 0], [3092, 31, 'rovina_a', 1.2, 0], [3186, 29, 'rovina_d', 1.1, 0], [3236, -34, 'rovina_b', 1.3, 0.15], [3662, -28, 'rovina_a', 1.2, 0], [3752, 30, 'rovina_b', 1.2, 0], [4100, 27, 'rovina_c', 1.2, 0], [4182, 26, 'rovina_a', 1.15, 0]];
const accanto = (s, u, m) => FORI.some(f => Math.sign(f[1]) === Math.sign(u) && Math.abs(f[0] - s) < m * f[3]);
export const romaPark = s => PARKS.some(([a, b]) => s > a && s < b);
const cleared = (s, side) => CLEAR.some(([a, b, sd]) => s > a && s < b && (sd === 0 || sd === side));
// place everything once the Roman road exists (it is laid when the course is chosen)
const VIT = 1.5, VIT_H = 4; // the Vittoriano: how much larger, how high its terrace
// nothing tall in front of the Vittoriano: the view from the street stays open
const davanti = (x, z) => { const m = MON.find(q => q.id === 'vittoriano'), dx = x - m.pos.x, dz = z - m.pos.z, a = Math.cos(m.rot) * dx - Math.sin(m.rot) * dz, b = Math.abs(Math.sin(m.rot) * dx + Math.cos(m.rot) * dz); return a > -175 && a < 75 && b < 84 * Math.min(1, (a + 200) / 190) + 4; };
let laid = false; export const TOUR = [];
function layout() {
  if (laid) return; laid = true; const t = {};
  for (const m of MON) {
    if (m.bend !== undefined) {
      const [b, a, R] = ROMA_BENDS[m.bend], d = Math.sign(a), BL = bendLen(m.bend); pathAt(b, t);
      // the monuments were placed for 90 m bends: keep the same gap to the curve whatever its radius
      const L = Math.sqrt((Math.hypot(m.L, 90) - 90 + R) ** 2 - R * R); const f = V3(Math.sin(t.h), 0, Math.cos(t.h)), l = V3(Math.cos(t.h), 0, -Math.sin(t.h));
      m.pos = V3(t.x, 0, t.z).addScaledVector(f, L).addScaledVector(l, m.z || 0); m.rot = t.h - Math.PI / 2;
      const pr = project(m.pos.x, m.pos.z, b + BL * 0.6); m.s = pr.s; m.u = pr.u; m.pos.y = heightAt(pr.s, pr.u) - 0.1;
      CLEAR.push([b - 40, b + BL + 70, -d]); m.show = b - 190 + (m.dopo || 0);
    } else {
      pathAt(m.s, t); const right = m.u < 0; m.pos = worldAt(m.s, m.u); m.pos.y = m.span ? roadY(m.s) : m.lontano ? 21 : heightAt(m.s, m.u + (right ? -6 : 6)) - 0.1;
      m.rot = t.h + (!m.span && right ? Math.PI : 0); if (m.clear) CLEAR.push(m.clear); m.show = m.s - 110 + (m.dopo || 0);
    }
    if (m.name) TOUR.push({ name: m.name, fact: m.fact, s: m.show, anchor: m.pos.clone().add(V3(0, m.h, 0)).addScaledVector(V3(Math.cos(m.rot), 0, -Math.sin(m.rot)), m.bend !== undefined ? 25 : 12) });
  }
  TOUR.sort((a, b) => a.s - b.s);
}
export function romaLayout() { layout(); return TOUR; }
// how far from the middle of the road the great houses stand, at every metre: nowhere near a monument; close to the road; further back around a ruin and at the market, where they make a square
// (the two rigatoni you drive through, pasta.js, are as wide as the street: there the houses make room, and nothing stands on the pavement)
const tubo = (s, m = 0) => s > 1222 - m && s < 1384 + m, VIA = 17, chiude = (s, side, u) => { const p = worldAt(s, side * u); return davanti(p.x, p.z); }, fronte = (s, side) => largo(s) || chiude(s, side, VIA) ? chiude(s, side, 47) ? 0 : 47 : cleared(s, side) || nearNest(s, side * 20) || romaPark(s) || MON.some(m => m.span && Math.abs(m.s - s) < 15) ? 0 : tubo(s) ? 23 : accanto(s, side, 13) ? 47 : s > 1936 && s < 2268 ? 25 : VIA;
// the pavements: a kerb of travertine and pale slabs (manto.js) from the gutter to the foot of the houses; at the market they lie level with the road and fill the square; none on the stairs nor under the rigatoni. marciapiede: how high they stand above the ground at a place
const CORDOLO = 11.72, marciM = mantoDi('marciapiede'), senza = s => inStairs(s, 3) || tubo(s, 1), mercato_ = s => sstep(1930, 1944, s) * sstep(2274, 2260, s), fuoriM = (s, side) => romaPark(s) ? 14.2 : lerp(17.95, 25.6, mercato_(s)); marciM.envMapIntensity = 0.6;
export const marciapiede = (s, u) => { s = ((s % ROMA_L) + ROMA_L) % ROMA_L; const a = Math.abs(u); return a < CORDOLO || a > fuoriM(s, u) || senza(s) || nearNest(s, u) ? 0 : 0.15 * (1 - mercato_(s)) + 0.02; };
function marciapiedi(S0) { const P = [], N = [], U = [], K = [], I = [], q = {}, n = ROMA_L, giro = s => ((s % n) + n) % n, c = (s, side) => { const m = giro(s + 2); return !senza(m) && !nearNest(m, side * 20); };
  const pt = (s, u, y, nx, ny, nz, k) => { const p = worldAt(s, u); P.push(p.x, y, p.z); N.push(nx, ny, nz); U.push(0.5 - u / 52, s / 16); K.push(k); }, quad = (a, b, side) => { if (side > 0) I.push(a, b, a + 1, a + 1, b, b + 1); else I.push(a, a + 1, b, a + 1, b + 1, b); };
  for (const side of [-1, 1]) for (let i = 0; i < 40; i++) { const s = S0 + i * 4; if (!c(s, side)) continue; const o = K.length;
    for (const t of [s, s + 4]) { const m = giro(t), h = 0.15 * (1 - mercato_(m)) + 0.02, e = fuoriM(m, side), y = heightAt(t, side * CORDOLO), casa = fronte(m, side) === VIA ? 1 : 0; pathAt(t, q); const nx = -side * Math.cos(q.h), nz = side * Math.sin(q.h);
      pt(t, side * 10.44, roadY(t) + 0.012, 0, 1, 0, 0); pt(t, side * CORDOLO, y + 0.02, 0, 1, 0, 0); pt(t, side * (CORDOLO - 0.02), y - 0.02, nx, 0.1, nz, 0); pt(t, side * (CORDOLO + 0.05), y + h, nx, 0.5, nz, 0); pt(t, side * (CORDOLO + 0.05), y + h, 0, 1, 0, casa); pt(t, side * e, heightAt(t, side * e) + h, 0, 1, 0, casa); }
    for (const j of [0, 2, 4]) quad(o + j, o + 6 + j, side);
    for (const [t, b, d] of [[s, !c(s - 4, side), -1], [s + 4, !c(s + 4, side), 1]]) if (b) { const m = giro(t), e = fuoriM(m, side), y = heightAt(t, side * CORDOLO), a = K.length; pathAt(t, q); for (const [u, h] of [[CORDOLO, -0.3], [CORDOLO, 0.17], [e, 0.17], [e, -0.3]]) pt(t, side * u, y + h, Math.sin(q.h) * d, 0, Math.cos(q.h) * d, 0); if (d * side > 0) I.push(a, a + 2, a + 1, a, a + 3, a + 2); else I.push(a, a + 1, a + 2, a, a + 2, a + 3); } } // (where a run ends, the head of it)
  if (!I.length) return null; const g = new THREE.BufferGeometry(); for (const [k, a, z] of [['position', P, 3], ['normal', N, 3], ['uv', U, 2], ['sandK', K, 1]]) g.setAttribute(k, new THREE.Float32BufferAttribute(a, z)); g.setIndex(I); g.normalizeNormals(); const o = new THREE.Mesh(g, marciM); o.receiveShadow = true; o.userData.keep = true; return o; }
let CASE = null; const case_ = () => { if (!CASE) { layout(); CASE = pianta(ROMA_L, fronte, inStairs, marciapiede); } return CASE; }; export const romaCase = () => case_();

// the name, in bronze letters along the frieze of the temple
const scritta = () => { const c = document.createElement('canvas'); c.width = 2048; c.height = 144; const g = c.getContext('2d'); g.font = '700 104px Georgia, "Times New Roman", serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; const T = 'C A R B O N A R A   M A X I M A'; g.fillStyle = 'rgba(255,248,230,.9)'; g.fillText(T, 1026, 78); g.fillStyle = '#5a3f1c'; g.fillText(T, 1023, 74); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  const R = 13.02, W = 1.30, G = new THREE.CylinderGeometry(R, R, 0.90, 40, 1, true, -W / 2 - Math.PI / 2, W).translate(16, 7.31, 0); return new THREE.Mesh(G, new THREE.MeshStandardMaterial({ map: t, transparent: true, alphaTest: 0.3, roughness: 0.5, metalness: 0.3, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 })); };
let plaque = null;
// steam rising from the giant plate and two warm searchlights crossing above it, so that it can be seen from far away
let show = null; const carbShow = () => { if (!show) { show = new THREE.Group(); const n = 14, p = new Float32Array(n * 3); for (let i = 0; i < n; i++) { p[i * 3] = i / n; p[i * 3 + 1] = (i * 0.618) % 1; p[i * 3 + 2] = (i * 0.377) % 1; }
    const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.BufferAttribute(p, 3)); const st = new THREE.Points(q, new THREE.ShaderMaterial({ uniforms: { uT: timeU, uGr: { value: grana } }, transparent: true, depthWrite: false, vertexShader: 'uniform float uT; varying float vK,vS; void main(){ float t=fract(position.x+uT*.07); vK=t; vS=position.y; float a=position.y*6.28; vec3 q=vec3(cos(a)*(3.+3.*position.z)+sin(uT*.5+a)*t*1.6,18.+t*17.,sin(a)*(3.+3.*position.z)+t*2.); vec4 mv=modelViewMatrix*vec4(q,1.); gl_Position=projectionMatrix*mv; gl_PointSize=min(420.,projectionMatrix[1][1]*(7.+13.*t)*900./-mv.z); }', fragmentShader: 'uniform sampler2D uGr; varying float vK,vS; void main(){ vec2 c=gl_PointCoord-.5; float d=texture2D(uGr,gl_PointCoord*.35+vS*7.).r; gl_FragColor=vec4(1.,.97,.92,smoothstep(.5,.05,length(c)+(d-.5)*.35)*sin(3.14*vK)*.42); }' })); st.frustumCulled = false; st.renderOrder = 4; show.add(st);
    const cone = new THREE.CylinderGeometry(3.4, 0.5, 60, 20, 1, true).translate(0, 30, 0), bm = new THREE.ShaderMaterial({ uniforms: { uT: timeU, uSe: seraU }, transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, vertexShader: 'uniform float uT; varying float vK, vB; void main(){ vec3 p=position; vK=p.y/60.; float s=modelMatrix[3].x>-1e9?1.:0.; float a=.42*sin(uT*.6+instanceMatrix[3].z), b=.3*sin(uT*.43+instanceMatrix[3].z*2.); p.x+=p.y*b; p.z+=p.y*(a-sign(instanceMatrix[3].z)*.12); vec4 q=modelViewMatrix*instanceMatrix*vec4(p,1.); vec3 n=normalize(normalMatrix*mat3(instanceMatrix)*vec3(normal.x,0.,normal.z)); vB=abs(dot(n,normalize(q.xyz))); gl_Position=projectionMatrix*q; }', fragmentShader: 'uniform float uSe; varying float vK, vB; void main(){ gl_FragColor=vec4(1.,.80,.42,.15*uSe*pow(1.-vK,1.6)*vB*vB); }' }), be = new THREE.InstancedMesh(cone, bm, 2); be.setMatrixAt(0, mtx(-2, 1, 12)); be.setMatrixAt(1, mtx(-2, 1, -12)); be.frustumCulled = false; be.renderOrder = 4; show.add(be); for (const m of show.children) m.userData.keep = true; }
  return show.clone(); };
function placeMon(m) {
  if (GIGANTI[m.id]) { const g = gigante(m); g.position.copy(m.pos); g.rotation.y = m.rot; return g; }
  if (m.id === 'vittoriano') { const g = new THREE.Group(), v = vittoriano(); v.scale.setScalar(VIT); v.position.y = VIT_H; g.add(v, altare(MATS, VIT_H)); g.position.copy(m.pos); g.rotation.y = m.rot; return g; }
  const g = m.mio ? monumento(m.id, MATS) : build(K[m.id], { mats: m.id === 'carbonara' ? { ...MATS, ...MP, marmo: TEMPIO } : MATS }); if (m.lontano) g.traverse(o => { o.castShadow = false; }); g.position.copy(m.pos); g.rotation.y = m.rot; if (m.sc) g.scale.setScalar(m.sc);
  if (m.id === 'carbonara') { plaque ||= scritta(); const p = plaque.clone(); p.userData.keep = true; g.add(p); g.add(carbShow(), sopraCarbonara(K.cesare, { ...MATS, ...MP })); }
  return g;
}

function stairsInChunk(B, S0, S1) {
  for (const [a, b] of STAIRS) {
    if (b < S0 || a > S1) continue;
    const y0 = roadY(a); let sPrev = a, kPrev = 0;
    for (let s = a + 0.05; s <= b + 0.05; s += 0.05) {
      const k = s >= b ? 1e9 : Math.ceil((roadY(s) - y0) / STEP_H - 1e-4);
      if (k !== kPrev || s >= b) {
        const mid = (sPrev + s) / 2;
        if (mid >= S0 && mid < S1 && s - sPrev > 0.2) {
          const top = y0 + kPrev * STEP_H, bot = roadY(sPrev) - 0.8, p = worldAt(mid, 0); pathAt(mid, B.tmp);
          const col = (kPrev % 2) ? 0xeee5d2 : 0xe5dbc6;
          B.st.add(BOX, mtx(p.x, bot, p.z, B.tmp.h, ROAD_HW * 2 + 1.2, Math.max(0.2, top - bot), s - sPrev + 0.02), C(col));
          for (const sd of [-1, 1]) { const w = worldAt(mid, sd * (ROAD_HW + 0.9)); B.st.add(BOX, mtx(w.x, bot, w.z, B.tmp.h, 0.9, top - bot + 1.1, s - sPrev + 0.02), C(0xf2ebdc)); if (kPrev % 6 === 0) B.lf.add(BALL, mtx(w.x, top + 1.3, w.z, 0, 0.7, 0.5, 0.7), C(0xff6fae)); }
        }
        sPrev = s; kPrev = k;
      }
    }
  }
}

// Villa Borghese: marble busts and benches along the avenue, clipped hedges, and the arches of an aqueduct behind the pines
let vG = null; function viale(S0, S1) {
  vG ||= { b0: busto(MATS, 0), b1: busto(MATS, 1), p: panchina(MATS), a: campata(MATS), h: [[new THREE.BoxGeometry(1.1, 1.0, 7.6, 3, 2, 12).translate(0, 0.5, 0), MATS.foglia]] }; { const g = vG.h[0][0]; if (!g.attributes.color) { const c = []; for (let i = 0; i < g.attributes.position.count; i++) { const v = 0.75 + 0.35 * ((i * 0.618) % 1); c.push(0.30 * v, 0.46 * v, 0.20 * v); } g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); } }
  const t = {}, L = { b0: [], b1: [], p: [], a: [], h: [] }, put = (k, s, u, ry = 0, y = null) => { const p = worldAt(s, u); pathAt(s, t); L[k].push(mtx(p.x, y ?? heightAt(s, u) - 0.05, p.z, t.h + (u > 0 ? 0 : Math.PI) + ry)); };
  for (let s = Math.max(S0, rs(1552)); s < Math.min(S1, rs(1846)); s += 12) for (const sd of [-1, 1]) { const i = Math.round((s - S0) / 12); if (inStairs(s, 4) || MON.some(m => m.small && !m.span && Math.abs(m.s - s) < 21 && Math.sign(m.u) === sd)) continue; if (i % 2) put(i % 4 === 1 ? 'b0' : 'b1', s, sd * 15.6); else put('p', s, sd * 15.4); put('h', s, sd * 18.2); }
  for (let s = rs(1392); s < rs(1852); s += 8.2) { const a = worldAt(s, 74), b = worldAt(s + 8.2, 74); if (s < S0 || s >= S1) continue; L.a.push(mtx((a.x + b.x) / 2, 31, (a.z + b.z) / 2, Math.atan2(b.x - a.x, b.z - a.z), 1, 1, Math.hypot(b.x - a.x, b.z - a.z) / 8.2 + 0.01)); }
  return Object.entries(L).filter(([, m]) => m.length).flatMap(([k, m]) => vG[k].map(a => [a, m, k !== 'a' && k !== 'h']));
}
// what stays around the whole lap: the skyline of roofs, towers and domes, and three hot-air balloons
const COLLE = [[72, -58, 1], [92, -66, 0], [99, -60, 0], [118, -74, 1], [140, -62, 0], [158, -78, 1], [181, -66, 0], [188, -73, 0], [208, -82, 1], [232, -64, 1], [256, -78, 0], [263, -70, 0], [284, -84, 1], [312, -66, 1], [84, -92, 0], [134, -96, 0], [196, -98, 1], [246, -100, 0]]; // x, z, umbrella pine or cypress
let cielo = null, quotaT = null; export function romaIntorno() {
  if (cielo) return cielo; layout(); cielo = new THREE.Group(); const P = [], t = {}; for (let s = 0; s < ROMA_L; s += 12) { pathAt(s, t); P.push([t.x, t.z, t.h, s]); }
  const near = (x, z) => { let d = 1e9, b = null; for (const p of P) { const q = (p[0] - x) ** 2 + (p[1] - z) ** 2; if (q < d) { d = q; b = p; } } return [Math.sqrt(d), b]; }, X = P.map(p => p[0]), Z = P.map(p => p[1]);
  const BIG = { foro: 128, castello: 60, sanPietro: 0, colosseo: 75, fori: 80, navona: 75, vittoriano: 122, carbonara: 60, pantheon: 75, popolo: 40, gemella: 32, trevi: 50, trinita: 50, marcello: 60 };
  const dist = (x, z) => { if (x > -20 && x < 480 && z > -45 && z < 350) return 0; if (MON.some(m => BIG[m.id] && Math.hypot(m.pos.x - x, m.pos.z - z) < BIG[m.id])) return 0; const [d, p] = near(x, z); if (p[3] > rs(1380) && p[3] < rs(1870) && d < 105) return 0; return d; };
  const yAt = (x, z) => { const [d, p] = near(x, z), l = (x - p[0]) * Math.cos(p[2]) - (z - p[1]) * Math.sin(p[2]); return d < 215 ? heightAt(p[3], Math.sign(l) * d) : 20; };
  // the houses of the skyline are the same great houses, in their light version, with the front towards the road
  const fuori = [], casa = (B, i, x, y, z, a, k) => fuori.push([x - 6 * Math.cos(a), y - 0.3, z + 6 * Math.sin(a), a - Math.PI / 2, k, i, fuori.length * 7]);
  const x0 = Math.min(...X) - 260, x1 = Math.max(...X) + 260, z0 = Math.min(...Z) - 260, z1 = Math.max(...Z) + 260, xm = (x0 + x1) / 2, zm = (z0 + z1) / 2;
  // where a monument stands: the box of its model (or its clear space), with some air around
  const BB = MON.filter(m => !m.lontano && !m.span).map(m => { const d = K[m.id], k = m.sc || (m.id === 'vittoriano' ? VIT : 1); if (!d || m.mio) { const r0 = m.spazio || (m.small ? 15 : 50); return [m, -r0, r0, -r0, r0]; } const b = new THREE.Box3(); for (const q of d.groups) { if (!q.geo.boundingBox) q.geo.computeBoundingBox(); b.union(q.geo.boundingBox); } return [m, b.min.x * k - 10, b.max.x * k + (m.id === 'carbonara' ? 24 : 10), b.min.z * k - 10, b.max.z * k + 10]; });
  const dentro = (x, z) => davanti(x, z) || BB.some(([m, a0, a1, c0, c1]) => { const dx = x - m.pos.x, dz = z - m.pos.z, a = Math.cos(m.rot) * dx - Math.sin(m.rot) * dz, c = Math.sin(m.rot) * dx + Math.cos(m.rot) * dz; return a > a0 && a < a1 && c > c0 && c < c1; });
  const fissi = corona({ lungo: ROMA_L, cleared, parco: romaPark, dentro, vicino: (x, z) => near(x, z)[0] });
  for (const b of [[x0, xm, z0, zm], [xm, x1, z0, zm], [x0, xm, zm, z1], [xm, x1, zm, z1]]) { const g = orizzonte(MATS, dist, b, yAt, casa, fissi); g.traverse(o => { o.castShadow = o.receiveShadow = false; }); cielo.add(g); }
  const grandi = strade(case_(), fuori); cielo.add(grandi.g); cielo.userData.case = grandi; const suolo = terra(P, [x0, x1, z0, z1]); cielo.add(suolo.g); quotaT = suolo.quota;
  cielo.userData.palloni = [[150, 90, 48, 0xd8323c, 0xffd9a0], [1010, -90, 62, 0xf2a71b, 0xb3202e], [1690, 60, 58, 0x3f8fd0, 0xfff3d8], [2330, 95, 60, 0x3fa58a, 0xfff0c8]].map(([s, u, h, a, b], i) => { s = rs(s); const m = mongolfiera(MATS, a, b), p = worldAt(s, u); m.position.set(p.x, roadY(s) + h, p.z); m.userData = { y: m.position.y, k: i * 1.7 }; m.traverse(o => { o.castShadow = false; }); cielo.add(m); return m; });
  cielo.userData.tick = T => { for (const m of cielo.userData.palloni) { m.position.y = m.userData.y + Math.sin(T * 0.35 + m.userData.k) * 2.2; m.rotation.y = T * 0.06 + m.userData.k; } grandi.guarda(); suolo.guarda(T); };
  return cielo;
}

// everything Roman in one chunk (yields between the heavy parts so streaming stays smooth)
export function* romaChunk(ci, grp, extras) {
  layout(); const r = rng(ci * 131 + 7), S0 = ci * 160, S1 = S0 + 160; grp.userData.ciR = ci; // (roma_vivo.js, terra: here is the real ground)
  const B = { st: new M(), lf: new M(), tmp: {} }, glow = [], T = new Copies(), P = new Copies();
  stairsInChunk(B, S0, S1);
  // a model beside the road: side +1 = left, its front (-x) towards the road
  const at = (s, side, u, y, k = [1, 1, 1], turn = 0) => { const p = worldAt(s, side * u); pathAt(s, B.tmp); return mtx(p.x, y ?? heightAt(s, side * u) - 0.05 + marciapiede(s, u), p.z, B.tmp.h + (side > 0 ? 0 : Math.PI) + turn, ...k); };
  { const m = marciapiedi(S0); if (m) grp.add(m); } yield;
  let occupato = [];
  if (ready) {
    if (ci === 22) grp.add(pappamobile(K, { ...MATS, ...MP }, marciapiede));
    for (const [s, u, id, k, giro] of FORI) if (s >= S0 && s < S1) P.add(id, at(s, Math.sign(u), Math.abs(u), null, [k, k, k], giro));
    // the great houses are one crowd for the whole lap (roma_vivo.js); here are the shops at their feet
    const fronti = case_().filter(f => f.s >= S0 && f.s < S1 && f.u < 20).map(f => [f.s, f.side, f.u, f.y, f.w, f.pende < 0.5 && !f.scala]);
    // street lamps on both sides, a warm glow after sunset
    for (const side of [-1, 1]) for (let s = S0 + (side > 0 ? 6 : 26); s < S1; s += 40) { // (the road, manto.js NOTTE.roma, knows where they are)
      if (inStairs(s, 3) || (s > 140 && s < 200) || nearNest(s, side * 20) || tubo(s, 6) || sgombro(s) || alMercato(s, side * (ROAD_HW + 2.5), 0.6)) continue;
      const u = ROAD_HW + 2.5; P.add('lampione', at(s, side, u)); const g = worldAt(s, side * (u - 2.1)); glow.push(g.x, heightAt(s, side * u) + 5.9, g.z);
    }
    // behind the nest, the avenue that leads to Saint Peter's: lamps on both sides, and cypresses between one and the next
    if (ci === 0) for (let i = 0; i < VIALE.n; i++) for (const l of [1, -1]) { const x = VIALE.da + VIALE.passo * i, z = VIALE.z + l * 13.9; P.add('lampione', mtx(x, 20, z, -l * Math.PI / 2)); glow.push(x, 25.9, z - l * 2.1); if (i < VIALE.n - 1) T.add('v_cipresso', mtx(x + 7, 19.9, VIALE.z + l * 19.5, i, 1.05, 1.25 + 0.12 * (i % 3), 1.05)); }
    // and the hill under the houses: umbrella pines and cypresses on the grass
    if (ci === 0 && quotaT) COLLE.forEach(([x, z, k], i) => T.add(k ? 'v_pino' + (i & 1) : 'v_cipresso', mtx(x, quotaT(x, z) - 0.15, z, i * 1.7, k ? 1 + 0.12 * (i % 3) : 1.15, k ? 1 + 0.10 * (i % 4) : 1.35 + 0.15 * (i % 3), k ? 1 + 0.12 * (i % 3) : 1.15)));
    // street life on the pavement: a little drinking fountain, flower pots and lemon trees, scooters, café tables, market stalls
    const free = (s, side, m = 8) => !cleared(s, side) && !inStairs(s, m) && !romaPark(s) && !tubo(s, m + 2) && !sgombro(s), used = [];
    // the houses are shops: trattorie, gelaterie, fresh pasta. Two or three in each stretch have their tables and people outside
    { const F = new Botteghe(ci * 53 + 11), T3 = ['trattoria', 'gelateria', 'trattoria', 'pasta']; let k = ci, n = 0; for (const [sm, side, u0, y0, w, piano] of fronti) { const pieno = piano && n < (isMobile ? 2 : 3) && !alMercato(sm, side * 17, w / 2 + 2) && !tubo(sm, 12) && !nearNest(sm, side * u0) && (n === 0 || side !== used[used.length - 1][1] || Math.abs(sm - used[used.length - 1][0]) > 40); yield* F.bottega(at(sm, side, u0, y0), w, T3[k++ % 4], pieno); if (pieno) { n++; used.push([sm, side, w]); yield; } } const [folla, ins] = F.meshes(); yield; if (ins) grp.add(ins); if (folla) { grp.add(folla); grp.userData.folla = folla; } if (folla && !ins) grp.userData.folla = null; }
    const spot = L => { for (let k = 0; k < 6; k++) { const s = S0 + 6 + r() * 146, side = r() < 0.5 ? -1 : 1; if (free(s, side) && !used.some(q => q[1] === side && Math.abs(q[0] - s) < (L + q[2]) / 2 + 1.5)) { used.push([s, side, L]); return [s, side]; } } return null; };
    const VC = [0x7fe0c6, 0xff6a5a, 0xfff0c8, 0x7ec8f0, 0xffd23f].map(C); let q;
    occupato = used.slice();
    if (q = spot(2)) P.add('nasone', at(q[0], q[1], 16));
    for (let i = 0; i < 2; i++) if (r() < 0.7 && (q = spot(4))) P.add('bancarella', at(q[0], q[1], 15.4));
    for (let i = 0; i < 2; i++) if (q = spot(5)) for (let j = 0; j < 3; j++) P.add('vespa', at(q[0] - 1.6 + j * 1.6, q[1], 15.6, null, [1, 1, 1], -Math.PI / 2 + 0.25), VC[(r() * 5) | 0]);
    for (let i = 0; i < 2; i++) if (q = spot(7)) for (let j = 0; j < 2; j++) P.add('tavolino', at(q[0] - 1.9 + j * 3.8, q[1], 15, null, [1, 1, 1], r() * 0.6));
    for (let i = 0; i < 4; i++) if (q = spot(4)) for (let j = 0; j < 2; j++) P.add((i + j) % 2 ? 'limone' : 'vaso', at(q[0] - 1.1 + j * 2.2, q[1], 16));
  }
  // Romans and tourists on the pavement, waving at the car
  grp.userData.people ||= [];
  for (let i = 0; i < (isMobile ? 4 : 7); i++) { const s = S0 + r() * 160, side = r() < 0.5 ? -1 : 1, u = side * (13.5 + r() * 1.7);
    if (inStairs(s, 4) || tubo(s, 12) || sotto(s, 2) || nearNest(s, u) || alMercato(s, u, 0.8) || (s > 160 && s < 180) || romaPark(s) && r() < 0.35 || MON.some(m => m.id === 'barcaccia' && s > m.s - 26 && s < m.s + 26 && side < 0) || occupato.some(q => q[1] === side && Math.abs(q[0] - s) < q[2] / 2 + 1)) continue;
    const pp = makePerson(r), q = worldAt(s, u); pathAt(s, B.tmp); pp.position.set(q.x, heightAt(s, u) - 0.05 + marciapiede(s, u), q.z); pp.rotation.y = facingRoad(B.tmp.h, side) + (r() - 0.5) * 0.6; pp.userData.s = s; grp.add(pp); grp.userData.people.push(pp); if (i % 2) yield; }
  // washing lines strung across the street
  for (let s = Math.max(S0, rs(1010 * RQ)) + 4; s < Math.min(S1, rs(1130 * RQ)); s += 27) {
    if (cleared(s, 1) || cleared(s, -1) || s < 1410) continue; // not in front of the two rigatoni
    pathAt(s, B.tmp); const y = roadY(s) + 11 + r() * 1.5, pm = worldAt(s, 0); B.st.add(BOX, mtx(pm.x, y, pm.z, B.tmp.h, 34, 0.06, 0.06), C(0x8a6a5a));
    for (let u = -14; u < 13; u += 2.6 + r() * 2) { const w = 1.2 + r() * 0.8, hh = 1.3 + r() * 1.0, q = worldAt(s, u + w / 2); B.lf.add(BOX, mtx(q.x, y - hh, q.z, B.tmp.h + (r() - 0.5) * 0.2, w, hh, 0.08), C([0xffffff, 0xff6a5a, 0x5a9af0, 0xffcf3a, 0xff9ac0, 0x6fd3b0][(r() * 6) | 0])); }
  }
  yield;
  if (ready) {
    if (romaPark(S0 + 80)) for (const [a, m, sh] of viale(S0, S1)) { const me = new THREE.InstancedMesh(a[0], a[1], m.length); m.forEach((x, i) => me.setMatrixAt(i, x)); me.castShadow = sh; me.receiveShadow = true; me.userData.keep = true; grp.add(me); }
    // trees: the park gets umbrella pines and cypresses; streets get a few in the open corners
    const park = romaPark(S0 + 80) || romaPark(S0 + 20) || romaPark(S0 + 140), n = Math.round((park ? 64 : 14) * (isMobile ? 0.6 : 1));
    const tree = (s, u, k) => { const p = worldAt(s, u), y = heightAt(s, u) - 0.1, a = r() * 6.28, q = r(); if (q < 0.55) { const h = k * 2 * (0.9 + r() * 0.3); T.add('v_pino' + (r() * 2 | 0), mtx(p.x, y, p.z, a, h, h * 1.08, h)); } else if (q < 0.8) { const h = k * (1 + r() * 0.35); T.add('v_cipresso', mtx(p.x, y, p.z, a, k * 1.1, h * 1.1, k * 1.1)); } else { const h = k * 1.5; T.add('v_quercia' + (r() * 3 | 0), mtx(p.x, y, p.z, a, h, h, h)); } };
    for (let i = 0; i < n; i++) {
      const s = S0 + r() * 160, side = r() < 0.5 ? -1 : 1, u = side * (ROAD_HW + 6.5 + r() * (park ? 70 : 30));
      if (!park && !cleared(s, side) || GIG.some(g => Math.abs(s - g.s) < 30 && Math.abs(u) < 42) || Math.abs(u) < 52 && accanto(s, u, 13) || nearNest(s, u) || alMercato(s, u, 3) || inStairs(s, 3) && Math.abs(u) < 16 || Math.abs(u) < 26 && tubo(s, 8)) continue;
      const p = worldAt(s, u); if (davanti(p.x, p.z) || MON.some(m => !m.span && Math.hypot(p.x - m.pos.x, p.z - m.pos.z) < (m.spazio || (m.small ? 14 : m.big ? 120 : 72)))) continue;
      tree(s, u, 0.8 + r() * 0.45); if (i % 12 === 11) yield;
    }
    if (ci >= 2 && ci <= 5) { const m = MON.find(q => q.id === 'foro'), cs = Math.cos(m.rot), sn = Math.sin(m.rot); for (const [x, z, k] of [[45, -4, 1], [60, -4, 1.15], [70, -66, 1.2], [46, 52, 0.9], [58, 76, 1.2], [24, 66, 0.8], [40, -70, 0.9], [72, -34, 1.1], [82, -8, 1.2], [9, 24, 0.6], [25, 40, 0.55], [24, -76, 0.8]]) { const X = m.pos.x + cs * x + sn * z, Z = m.pos.z - sn * x + cs * z, p = project(X, Z, m.s); if (Math.floor(p.s / 160) === ci) tree(p.s, p.u, k); } }
    if (ci === 0) for (let i = 0; i < 7; i++) tree([38, 52, 66, 160, 148, 124, 137][i], 58 + (i % 3) * 7, 0.9 + (i % 2) * 0.2); // a green backdrop far behind the nest
    // near the car the full models, further away the light ones
    const G = new THREE.Group(); grp.add(G);
    yield; const prop = P.group(G, '', null, (id, k) => id !== 'lampione' && k !== 'acqua');
    yield;
    T.group(G);
    const vis = (l, v) => { for (const o of l) { if (v && !o.visible) sfuma(o, 0.8); o.visible = v; } }; let shown = null;
    grp.userData.lod = d => { const k = d >= -1 && d <= 1 ? 0 : d >= -1 && d <= 2 ? 1 : 2; if (k === shown) return; shown = k; /* (the stretch just left stays whole: with this low sun its shadows still lie on the road ahead) */ vis(prop, k < 2); if (grp.userData.folla) grp.userData.folla.visible = k < (isMobile ? 1 : 2); }; grp.userData.lod(9);
  }
  for (const [b, m] of [[B.st, MATS.pietra], [B.lf, MATS.foglia]]) { const me = b.mesh(m); if (me) grp.add(me); }
  if (glow.length) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(glow, 3)); grp.add(new THREE.Points(g, glowMat)); }
  yield;
  if (ready) for (const m of MON) if (m.s >= S0 && m.s < S1) { grp.add(placeMon(m)); yield; }
}
// the monuments are put together before the start, one at a time (the marble of the Vittoriano is tinted point by point): on the road each of them held the picture still for ten to forty thousandths of a second
primaDi(90, function* () { for (let i = 0; !ready && i < 900; i++) yield; if (!ready) return; layout(); yield; case_(); yield; yield* casePronte(); for (const m of MON) { yield; placeMon(m).clear(); } });
semeDi(90, () => { const L = plaque ? [plaque.material] : []; L.push(marciM, ...caseVesti(), ...gigantiVesti()); carbShow().traverse(o => { if (o.material) L.push(o.material); }); return L; });
