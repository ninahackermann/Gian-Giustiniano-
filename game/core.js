import * as THREE from 'three';
import { FORME, LUNGO, tavole, leggi } from './forme.js';
import { LA, ORLO, ATTERRA } from './arena_via.js';
import { lesto } from './lesto.js';

export const $ = id => document.getElementById(id);
export const lerp = (a, b, t) => a + (b - a) * t;
export const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
export const sstep = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
export function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function hash2(x, y) { let h = Math.imul(x | 0, 374761393) + Math.imul(y | 0, 668265263); h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; }
export function vnoise(x, y) {
  const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi;
  const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
  const a = hash2(xi, yi), b = hash2(xi + 1, yi), c = hash2(xi, yi + 1), d = hash2(xi + 1, yi + 1);
  return lerp(lerp(a, b, u), lerp(c, d, u), v) * 2 - 1;
}
export const fbm = (x, y) => vnoise(x, y) * 0.5 + vnoise(x * 2.1, y * 2.1) * 0.27 + vnoise(x * 4.3, y * 4.3) * 0.15 + vnoise(x * 8.7, y * 8.7) * 0.08;
export const isMobile = matchMedia('(hover:none)').matches || navigator.maxTouchPoints > 1 && /Mac|iPad|iPhone/.test(navigator.platform || ''); // (a tablet with a keyboard says that it has a mouse: it is still a tablet)
// graphics level from Impostazioni: 'hd' (sharper, more detail, more battery), 'normale', 'risparmio' (lighter, saves battery)
export const GFX = ['hd', 'normale', 'risparmio'].includes(localStorage.getItem('pulli_gfx')) ? localStorage.getItem('pulli_gfx') : 'normale';
export const C = h => new THREE.Color(h);
// a scene made during the race, at metre s: its surfaces and pictures are prepared in the background, and it is seen when they are ready (game.js)
export const SCENE = { scopri: (s, g) => {}, spighe: {} }; // (spighe: a course that lays its ears by hand, and not by lot, puts here its own function)
// a scene made for one race gives back what it holds in the memory of the phone: its shapes, and the pictures marked userData.mia (whoever is still in use is simply sent again)
// what the stretches and the scenes left behind were made of: the start of a race gives it back (sgombera, in game.js)
export const RESTI = { M: new Set(), G: new Set() };
export const ricorda = (g, tutte) => g.traverse(o => { if (o.geometry && !o.isSprite && (tutte || o.userData.keep && !o.userData.mia)) RESTI.G.add(o.geometry.madre || o.geometry); for (const m of o.material ? [].concat(o.material) : []) RESTI.M.add(m); });
export const libera = (...G) => { for (const g of G) { if (!g) continue; g.removeFromParent(); ricorda(g); g.traverse(o => { if (o.isInstancedMesh) o.dispose(); if (o.geometry && !o.isSprite) o.geometry.dispose?.(); for (const m of o.material ? [].concat(o.material) : []) if (m.map?.userData.mia) m.map.dispose(); }); } };

export const renderer = new THREE.WebGLRenderer({ antialias: GFX !== 'risparmio', powerPreference: GFX === 'risparmio' ? 'low-power' : 'high-performance' });
renderer.setPixelRatio(Math.min(devicePixelRatio, GFX === 'hd' ? (isMobile ? 2.2 : 2.5) : GFX === 'risparmio' ? 1 : isMobile ? 1.5 : 2, isMobile ? Math.sqrt((GFX === 'hd' ? 2.5e6 : GFX === 'risparmio' ? 0.8e6 : 1.3e6) / Math.max(1, innerWidth * innerHeight)) : 9)); // (a tablet has three times the page of a phone and the same graphics card: the points drawn in all are limited too)
renderer.setSize(innerWidth, innerHeight);
renderer.debug.checkShaderErrors = /^(localhost|127\.)/.test(location.hostname); // on a phone every question to the graphics card stops the image: they are only asked while the game is being built
// warm, saturated "kart game" look: filmic curve, then extra colour and a sunny tint
THREE.ShaderChunk.tonemapping_pars_fragment = THREE.ShaderChunk.tonemapping_pars_fragment.replace('vec3 CustomToneMapping( vec3 color ) { return color; }',
  'vec3 CustomToneMapping( vec3 color ) { vec3 c = ACESFilmicToneMapping( color * 1.08 ); float l = dot( c, vec3( 0.2126, 0.7152, 0.0722 ) ); c = max( mix( vec3( l ), c, 1.42 ), 0.0 ); c *= vec3( 1.06, 1.0, 0.92 ); return c; }');
renderer.toneMapping = THREE.CustomToneMapping;
renderer.shadowMap.enabled = GFX !== 'risparmio';
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
// what is on this layer is not seen, but casts its shadow: a plainer shape in the place of one with thousands of leaves
export const SOLO_OMBRA = 27; { const M = renderer.shadowMap, disegna = M.render; M.render = (l, s, c) => { if (c !== camera) return disegna.call(M, l, s, c); c.layers.enable(SOLO_OMBRA); disegna.call(M, l, s, c); c.layers.disable(SOLO_OMBRA); }; }
// the canvas stands behind a window: during a race only a part of it is drawn, and the page enlarges that part (fluido.js)
export const vetro = document.createElement('div'); vetro.id = 'vetro'; vetro.append(renderer.domElement); document.body.prepend(vetro);
// a small picture of random values: the noise of the surfaces is read from here instead of being worked out again for every point of the screen
export const rumoreU = { value: (() => { const r = rng(4711), d = new Uint8Array(65536); for (let i = 0; i < 65536; i++) d[i] = r() * 256; const t = new THREE.DataTexture(d, 256, 256, THREE.RedFormat); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return t; })() };
export const RUMORE = 'uniform sampler2D tNz; float vn(vec2 p){ vec2 i=floor(p),f=p-i; f=f*f*(3.-2.*f); return textureLod(tNz,(i+f+.5)/256.,0.).r; }\n';
// four of them in one picture: a surface that needs several at the same size reads them all at once
export const rumore4U = { value: (() => { const r = rng(815), d = new Uint8Array(262144); for (let i = 0; i < 262144; i++) d[i] = r() * 256; const t = new THREE.DataTexture(d, 256, 256, THREE.RGBAFormat); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return t; })() };
export const RUMORE4 = 'uniform sampler2D tN4; vec4 vn4(vec2 p){ vec2 i=floor(p),f=p-i; f=f*f*(3.-2.*f); return textureLod(tN4,(i+f+.5)/256.,0.); } float vn(vec2 p){ return vn4(p).r; }\n';
for (const k of ['basic', 'lambert', 'phong', 'standard', 'physical']) THREE.ShaderLib[k].uniforms.tNz = rumoreU;
export const scene = new THREE.Scene(); lesto(renderer, scene);
scene.fog = new THREE.FogExp2(0xc4e6f4, 0.0008);
export const camera = new THREE.PerspectiveCamera(62, innerWidth / innerHeight, 0.15, 20000);

// ---------- infinite road path ----------
export const DS = 4;
export const PX = [0], PZ = [0], PH = [0];
// a course that is flown brings a path of its own, laid point by point (volo.js): where it goes, and the ground it flies over
let RO = null; export const rotta = () => RO;
export function setRotta(r) { RO = r; PX.length = PZ.length = PH.length = 1; PX[0] = r ? r.x[0] : 0; PZ[0] = r ? r.z[0] : 0; PH[0] = r ? r.h[0] : 0; }
// more, livelier bends (kart-track style) while the overall heading stays bounded, so the road never folds back on itself
// winding S-bends where the road climbs the hills (whole periods, so the general direction of the coast does not change)
function hillBends(s) { const c = s - Math.floor(s / 2400) * 2400;
  return 0.0075 * Math.sin((c - 140) / 160 * Math.PI * 2) * sstep(140, 175, c) * sstep(460, 425, c)
    + 0.0085 * Math.sin((c - 720) / 240 * Math.PI * 2) * sstep(720, 760, c) * sstep(1440, 1400, c); }
// livelier coast: an extra family of medium bends, calmed down around the chasm jumps and the Sfida in volo canyon
const calmK = s => { const c = s - Math.floor(s / 2400) * 2400; return sstep(70, 230, Math.min(Math.abs(c - 74), Math.abs(c - 2474))) * (1 - voloLift(s)); };
const coastK = s => 0.0030 * Math.sin(s * 0.0041 + 0.6) + 0.0046 * Math.sin(s * 0.0105 + 2.1) + 0.0048 * Math.sin(s * 0.023) + 0.0014 * Math.sin(s * 0.047 + 1.0)
  + (s > 120 ? 0.0042 * Math.sin(s * 0.0165 + 0.3) * calmK(s) : 0) + (s > 60 ? hillBends(s) : 0);
// Visita Roma is a CLOSED kart circuit through the city (one lap of ROMA_L metres, start = finish): each straight points
// right at a monument, then a bend turns around it. Bends: [start, signed angle (+ = left), radius]; ramps of RB_A metres
// in and out. The angles were solved so the loop closes exactly (position and heading); a few S-wiggles on the longer
// straights keep the wheel busy. Everything Roman repeats every ROMA_L metres (rw wraps s onto the lap).
// The lap was drawn 3360 m long and scaled by RQ to 2880 m (the 'plan'); then the straights were made longer, for a two-minute race:
// the bends, and so the views of the monuments, stayed as they were. rs() takes a place of the plan to the road, rsi() goes back.
export const ROMA_L = 4320, RL = 3360, PIANO = 2880, RQ = PIANO / RL, RB_A = 25 * RQ;
const RBN = [398.263, 1035.614, 1535.213, 2062.128, 3033.889, 3593.339, 4108.158]; // where each bend starts now (solved so that the loop still closes)
const BENDS0 = [[300, 1.248287, 95], [800, 1.747775, 95], [1200, -1.317834, 95], [1600, 2.150002, 80], [2330, 2.317707, 100], [2760, -1.489624, 95], [3170, 1.626872, 80]].map(([b, a, r]) => [b * RQ, a, r * RQ]);
export const ROMA_BENDS = BENDS0.map(([, a, r], i) => [RBN[i], a, r]);
const GM = [[0, 0], ...BENDS0.flatMap(([b, a, r], i) => { const L = Math.abs(a) * r + RB_A; return [[b, RBN[i]], [b + L, RBN[i] + L]]; }), [PIANO, ROMA_L]];
const mappa = (x, p, q) => { for (let i = 1; i < GM.length; i++) if (x <= GM[i][p] || i === GM.length - 1) return GM[i - 1][q] + (x - GM[i - 1][p]) / (GM[i][p] - GM[i - 1][p]) * (GM[i][q] - GM[i - 1][q]); };
export const rs = x => mappa(x, 0, 1), rsi = s => mappa(s, 1, 0);
export const bendLen = i => Math.abs(ROMA_BENDS[i][1]) * ROMA_BENDS[i][2] + RB_A;
const ROMA_WIG = [[559.4497749, 735.4860793, 0.0023582], [2423.8021841, 2785.3351281, 0.0018932], [3177.8890271, 3563.9539211, 0.0017585]];
export const rw = s => THEME === 'roma' ? s - Math.floor(s / ROMA_L) * ROMA_L : s;
function romaK(s) { s = rw(s); let k = 0;
  for (const [b, a, r] of ROMA_BENDS) { const len = Math.abs(a) * r + RB_A, x = s - b; if (x < 0 || x > len) continue; k += Math.sign(a) / r * Math.min(1, x / RB_A, (len - x) / RB_A); }
  for (const [w0, w1, A] of ROMA_WIG) if (s > w0 && s < w1) k += A * Math.sin(2 * Math.PI * (s - w0) / (w1 - w0));
  return k; }
// the highways (strade.js): long sweeping bends, an even road, no hills and no gaps
export const isStrada = () => ['citta', 'deserto', 'neve', 'vulcano', 'faro', 'isola', 'costa', 'jazz', 'vita', 'libro', 'villa', 'dolci', 'capovolta', 'arena', 'sala', 'artico'].includes(THEME);
// shape and climbs of each of them come from the tables of forme.js
let TB = null; export const forma = () => RO ? null : TB;
const stradaK = s => leggi(TB.K, s);
// the lagoon: here the road goes down into the sea and you drive through a palm of clear water, between banks of sand
export function wadeK(s) { if (!TB) return 0; for (const [a, b] of TB.guado) if (s > a && s < b) return sstep(a, a + 80, s) * sstep(b, b - 80, s); return 0; }
export const WADE_Y = -0.3;
// the deep of the lagoon of the coast (delfini.js, salvagente.js): between these two metres the bottom falls away, the karts float and the dolphins come close. The lane keeps its
// height for whoever drives (roadY); it is the ground one sees that goes down, there (fondale) and at its sides (wadeY)
export const PROFONDO = [1554, 1834], PROF_Y = -4.8; export const fondoK = (s, u = 0) => { if (THEME !== 'costa' || GIRO || s < PROFONDO[0] - 9 || s > PROFONDO[1] + 9) return 0; const q = s + 9 * (vnoise(u * 0.045 + 3, 5.5) - vnoise(3, 5.5)) * sstep(15.7, 42, Math.abs(u)) /* straight across the lane, ragged outside */; return sstep(PROFONDO[0], PROFONDO[0] + 30, q) * sstep(PROFONDO[1], PROFONDO[1] - 30, q); }; // a slope gentler than the glance of who drives: no step to be seen
// the pier of the island (isola.js): from its first metre to its last the road is a deck of planks over the lagoon. Here too roadY and heightAt keep their height for whoever drives: the ground one sees under the planks
// (sottoMolo) and at the sides (beachY) is the bed of the sea; the shore is not a straight line, it comes forward and goes back
export const MOLO = { a: 76, b: 316, giu: -1.9 }, inMolo = (s, m = 0) => THEME === 'isola' && !GIRO && s > MOLO.a - m && s < MOLO.b + m;
export const moloK = (s, u = 0) => { if (!inMolo(s, 30)) return 0; const a = Math.abs(u), q = s + (a < 15.6 ? 0 : 15 * vnoise(u * 0.031 + 3, 2.5) * sstep(16, 40, a)); return sstep(MOLO.a - 2, MOLO.a + 20, q) * sstep(MOLO.b + 2, MOLO.b - 20, q); };
export const sabbiaMolo = s => inMolo(s, 40) ? s < 196 ? sstep(MOLO.a - 36, MOLO.a - 4, s) : sstep(MOLO.b + 34, MOLO.b + 4, s) : 0; // the sand that the feet have carried onto the road, at its two ends
// the climb of the guardians (isola.js): an avenue of old slabs, from its first metre to its last
export const SALITA = { a: 2816, b: 3116 }, inSalita = (s, m = 0) => THEME === 'isola' && !GIRO && s > SALITA.a - m && s < SALITA.b + m;
// the hill of the geysers (geyser.js): a crust of pale mineral instead of the asphalt; GETTI: where the water comes out of the road [metre, side], the last one holds up the egg
export const FONTI = { a: 1388, b: 1526 }, inFonti = (s, m = 0) => THEME === 'isola' && !GIRO && s > FONTI.a - m && s < FONTI.b + m, GETTI = [[1424, -5.4], [1424, 4.8], [1454, 0.2], [1508, -5], [1508, 5], [1482, 0]];
const giunta = (s, Z) => s > Z.a - 30 && s < Z.b + 30 ? s < (Z.a + Z.b) / 2 ? sstep(Z.a - 26, Z.a - 2, s) : sstep(Z.b + 26, Z.b + 2, s) : 0;
export const sabbiaSalita = s => THEME === 'isola' && !GIRO ? Math.max(giunta(s, SALITA), giunta(s, FONTI)) : 0;
export const sottoMolo = (s, u, y) => { const k = Math.abs(u) < 15.6 ? moloK(s) : 0; return k ? lerp(y, MOLO.giu, k) : y; };
export const fondale = (s, u, y) => { const f = Math.abs(u) < 15.7 ? fondoK(s, u) : 0; return f ? lerp(y, PROF_Y, f) : y; };
const stradaY = s => { const y = stradaY0(s), k = wadeK(s); return k ? lerp(y, WADE_Y, k) : y; };
const stradaY0 = s => leggi(TB.Y, s);
let padS = -1e9; export function setPad(s) { padS = s; } // a level space beside the road for the nest
export const nestK = s => sstep(padS - 70, padS - 10, s) * sstep(padS + 200, padS + 140, s);
// the inside of the island (giungla.js): hills all around that hide the sea, a pool the road goes through, the basin under the waterfall
export const giunglaK = s => { const g = !RO && TB && TB.giungla; return g ? sstep(g.da, g.da + 130, s) * sstep(g.fine + 8, g.fine - 2, s) : 0; };
export const riva = (s, sd) => 35 + 7 * vnoise(s * 0.021, sd > 0 ? 41 : 47) + 4 * vnoise(s * 0.063, sd > 0 ? 3 : 8);
function giuY(s, u, ry, n) { const a = Math.abs(u); if (a < 15.6) return ry - 0.1; const g = TB.giungla, sd = u > 0 ? 1 : -1, H = 17 + 10 * vnoise(s * 0.012 + sd * 3, a * 0.02), w = sstep(0, 0.35, wadeK(s)), b = sstep(g.fronte - 88, g.fronte - 66, s), giu = u > 0 ? sstep(94, 112, a) : sstep(112, 140, a);
  let y = ry - 0.12 + 0.6 * sstep(16, 20, a) + n * 0.35 * sstep(17, 24, a) + H * sstep(24, 88, a); if (w > 0) { const r = riva(s, sd); y = lerp(y, lerp(-0.42 - 1.5 * sstep(17, r - 5, a), 0.75 + 0.4 * n, sstep(r - 5, r + 2.5, a)) + H * sstep(r + 2, 92, a), w); }
  if (b > 0) { const r = 63 + 6 * vnoise(s * 0.03, 7 + sd); y = lerp(y, lerp(lerp(ry - 0.12, -2.6, sstep(16.2, 22, a)), 1.4, sstep(r - 5, r + 4, a)) + H * sstep(r + 3, 100, a), b); if (s > g.fronte) y = Math.min(y, lerp(y, -1.5, sstep(16.4, 20, a))); }
  return lerp(y, -3.4, giu); }
// the hill of the island (geyser.js): from TERME[0] to TERME[1], on the outer side of the bend, a hill of white steps rises from the edge of the road
export const TERME = [1500, 1652], termeK = s => THEME === 'isola' && !GIRO ? sstep(TERME[0], TERME[0] + 24, s) * sstep(TERME[1] + 40, TERME[1], s) : 0;
const termeY = (s, u, ry, h) => { if (u > -15.5) return h; const a = -u; return lerp(h, ry - 0.5 + 15.5 * Math.pow(clamp((a - 16) / 46, 0, 1), 1.65) + 2.2 * (vnoise(s * 0.03, 9) - 0.5) * sstep(20, 40, a), sstep(15.5, 18, a) * sstep(124, 70, a)); };
export const hasSea = () => THEME === 'vulcano' || THEME === 'faro' || THEME === 'isola' || THEME === 'costa';
export const lavaK = s => GIRO ? sstep(2230, 2500, s) : sstep(900, 1250, s); // the volcano road starts between two beaches, then the lava takes the right side
export const lavaY = s => roadY(s) - 0.95 - 12 * (1 - lavaK(s)) - 7.6 * chasmK(s);
// the ravines crossed by bouncing (rimbalzi.js): the one at this metre, and how deep it is
export const balzoDi = (s, m = 0) => { if (RO || !TB) return null; for (const z of TB.balzi) if (s > z.a - m && s < z.b + m) return z; return null; };
export const balziFra = (a, b) => RO || !TB ? [] : TB.balzi.filter(z => z.b > a && z.a < b); // all those that touch this stretch: there can be two in the same one
// the lake on the headland of the coast (ninfee.js): how far its water lies under the road, and its two banks, the garden's and the lip over the sea
export const NIN = { giu: 1.55, dx: -38, sx: 25 }, ninLivello = z => roadY((z.a + z.b) / 2) - NIN.giu;
export const ninE = (s, u, z) => Math.pow(Math.pow(Math.abs(s - (z.a + z.b) / 2) / ((z.b - z.a) / 2 + 1.5), 5) + Math.pow(Math.abs(u - (NIN.sx + NIN.dx) / 2) / ((NIN.sx - NIN.dx) / 2), 5), 0.2); // under 1: in the water
function lagoNin(s, u, h, z) { const y = ninLivello(z), e = ninE(s, u, z), k = sstep(z.a - 2, z.a + 9, s) * sstep(z.b + 2, z.b - 9, s); if (u > NIN.sx - 3) h = Math.min(h, lerp(h, y - 0.5, k)); return lerp(h, y - 3.2, sstep(1.02, 0.93, e)); }
const GIU = { blocchi: 15, nuvole: 34, ghiaccio: 30, gelatina: 10 }, SULMARE = { nuvole: 1, balene: 1, fune: 1 }, PIENI = { bolla: 1, aquilone: 1, liane: 1, gravita: 1, levita: 1, nuoto: 1 }; // over the sea: no ravine, the land just ends
// the great cliff of the coast (forme.js: dirupo): from its first metre to the second there is no road, the kart flies down over another country, pale
// dunes blown by the wind and tongues of old lava between two seas (mongolfiere_costa.js). One height for all of it, in the coordinates of the world
// the Desert course (sabbia.js): where its creatures are; the quicksand [from, to], its old boards [metre, sideways, length] and its whirls [metres from its start, sideways, radius]
export const DUNE = { cammello: 164, gola: [612, 936], arco: 716, oasi: [1742, -45], monte: 3246, mano: 3862, giara: [1590, 5.6], scarabeo: [2556, 2978] }, SABBIE = { a: 1846, b: 1976, assi: [[1868, -5, 13], [1896, 3.4, 13], [1924, -2.4, 13], [1950, 5.8, 13]], gorghi: [[20, 6.5, 6], [46, -7, 6.5], [73, 8, 6], [99, -8, 7], [118, 0.5, 5]] };
export const sabbieK = s => THEME === 'deserto' && !GIRO ? sstep(SABBIE.a, SABBIE.a + 7, s) * sstep(SABBIE.b, SABBIE.b - 7, s) : 0;
const tra = (s, a, b, f) => sstep(a - f, a, s) * sstep(b + f, b, s);
// the bone yard: in the bend of the second climb a track of sand leaves the road on the left, goes into the mouth of a whale, passes under its ribs and comes back: shorter than the bend, but soft (ossa.js)
export const OSSA = { a: 2276, b: 2546, largo: 3.3, curva: [2331, 2491], R: 120 };
const OSR = 180.9, OSD = [-55, 9 + OSR - 120], ossaW = s => { s = clamp(s, OSSA.a, OSSA.b); const m = OSSA.a + OSSA.b - s, q = Math.min(s, m), x = q - OSSA.a; let w; if (x <= 55) w = 9 + OSR - Math.sqrt(OSR * OSR - x * x); else { const a = (x - 55) / 120, e = Math.sin(a) * OSD[0] - Math.cos(a) * OSD[1]; w = 120 - e - Math.sqrt(e * e - OSD[0] * OSD[0] - OSD[1] * OSD[1] + OSR * OSR); } return w - 3.5 * sstep(2496, 2546, s); }; // how far from the middle of the road, in metres of ground; at its end it comes onto the left lane
export const ossaU = s => { const w = ossaW(s), d = w - 16; return d <= 0 || s < OSSA.curva[0] || s > OSSA.curva[1] ? w : 16 + d / (1 - d / 93.6); }; // the same place as worldAt counts it (squashU)
export const ossaQui = (s, u, r = 4.4) => THEME === 'deserto' && !GIRO && s > OSSA.a && s < OSSA.b && Math.abs(u - ossaU(s)) < r;
export const sabbiaSu = s => THEME !== 'deserto' || GIRO ? 0 : Math.max(0.75 * tra(s, 160, 262, 26), tra(s, SABBIE.a, SABBIE.b, 48), 0.9 * tra(s, 3196, 3290, 50), 0.85 * tra(s, 3850, 3898, 34), 0.5 * tra(s, 2620, 2900, 60), 0.34 * tra(s, 590, 690, 20), 0.62 * tra(s, DUNE.giara[0] - 40, DUNE.giara[0] + 42, 26)); // the sand that the wind leaves on the asphalt
export const pienoSabbia = (s, u) => { if (THEME !== 'deserto') return false; if (GIRO) return inGola(s, u); const a = Math.abs(u); return s > 148 && s < 280 && a < 34 || s > 170 && s < 450 && u > 14 && u < 128 || s > DUNE.gola[0] - 6 && s < DUNE.gola[1] + 6 && a < 64 || Math.abs(s - DUNE.oasi[0]) < 62 && Math.abs(u - DUNE.oasi[1]) < 34 || s > SABBIE.a - 8 && s < SABBIE.b + 8 && a < 32 || s > 1984 && s < 2186 && a < 23 || s > 498 && s < 540 && u < -19 && u > -47 || s > 440 && s < 604 && u > 14 && u < 29 || s > 3664 && s < 3732 && a < 54 || s > 3612 && s < 3668 && u > 12 && u < 46 || s > DUNE.monte - 66 && s < DUNE.monte + 54 && a < 66 || s > DUNE.mano - 18 && s < DUNE.mano + 44 && a < 30 || s > DUNE.giara[0] - 64 && s < DUNE.giara[0] + 54 && a < 24 || u > 0 && s > OSSA.a + 14 && s < OSSA.b - 14 && u < ossaU(s) + 13; };
const gorgoY = (s, u) => { if (s < SABBIE.a || s > SABBIE.b || Math.abs(u) > 18) return 0; let k = 0; for (const [q, x, r] of SABBIE.gorghi) k = Math.max(k, Math.exp(-((s - SABBIE.a - q) ** 2 + (u - x) ** 2) / (Math.max(r, 7) ** 2 * 0.42))); return 1.6 * k; }; // (the ground makes room for the whirlpools of the quicksand)
// where the ground is level for them: [how much, how high]
function pianaD(s, u, a, ry) { if (u > 0 && s > OSSA.a - 24 && s < OSSA.b + 24) { const c = ossaU(s), k = tra(s, OSSA.a + 8, OSSA.b - 8, 28) * sstep(c + 22, c + 9, u); return [k, ry - 0.1]; } const t = u > 0 ? tra(s, 190, 430, 40) * sstep(15, 22, u) * sstep(150, 124, u) : 0; if (t > 0) return [t, lerp(ry - 0.15, 7.4, sstep(20, 46, u))]; return [Math.max(tra(s, 154, 272, 20) * sstep(50, 34, a), u < 0 ? tra(s, 1690, 1800, 26) * sstep(94, 76, a) : 0, tra(s, SABBIE.a - 6, SABBIE.b + 6, 14) * sstep(46, 32, a), tra(s, DUNE.monte - 52, DUNE.monte + 46, 26) * sstep(96, 66, a), tra(s, DUNE.mano - 10, DUNE.mano + 36, 14) * sstep(44, 30, a)), ry - 0.15 - gorgoY(s, u)]; }
export const dirupo = () => THEME === 'costa' && !GIRO && TB ? TB.dirupo : null;
export const colata = (x, z) => sstep(0.16, 0.34, vnoise(x * 0.0105 + 31, z * 0.0105 + 4) + 0.22 * vnoise(x * 0.05, z * 0.05 + 9));
export function dune(x, z) { const w = 14 * vnoise(x * 0.012 + 5, z * 0.012), a = (x * 0.55 + z * 0.84 + w) * 0.098, f = a / 6.2832 - Math.floor(a / 6.2832), g = vnoise(x * 0.009 + 60, z * 0.009 + 2), l = colata(x, z);
  const cresta = f < 0.72 ? sstep(0, 0.72, f) : 1 - sstep(0.72, 1, f), h = 3.0 + 4.0 * sstep(-0.5, 0.5, g) + (2.2 + 3.6 * sstep(-0.35, 0.45, g)) * cresta + 0.35 * vnoise(x * 0.06, z * 0.06); // a long side to the wind, a short steep one
  return l ? lerp(h, 4.2 + 2.6 * vnoise(x * 0.03 + 8, z * 0.03) + 1.5 * vnoise(x * 0.16, z * 0.16) + 0.8 * vnoise(x * 0.41, z * 0.41), l) : h; }
export const dunaK = s => { const D = dirupo(); return D && s > D[0] ? sstep(D[0] + 1, D[0] + 10, s) * sstep(D[1] + 255, D[1] + 165, s) : 0; };
const wD = new THREE.Vector3(), RIVA = 88;
function dunaY(s, u, ry) { const D = TB.dirupo, a = Math.abs(u); if (s >= D[1] - 1 && a < 15.6) return ry - 0.1; worldAt(s, u, wD); let y = dune(wD.x, wD.z);
  if (u > 0) y = lerp(y, -3.4, sstep(RIVA - 26, RIVA + 15, a)); else y = lerp(y, -2, sstep(108, 140, a));
  if (s >= D[1] - 1) return lerp(ry - 0.1 + 0.3 * sstep(16, 19, a), y, sstep(17, 46, a)); // here the road goes on, in the sand
  const k = sstep(D[1] - 60, D[1] - 4, s) * sstep(58, 17, a); return lerp(Math.min(y, Math.max(ry - 5, 2.5)), ry - 0.1, k); } // the last dune climbs up to it, only near the end: the balloons float clear of it
const alto = s => Math.max(0, roadY(s) - 9); // how much higher than a road by the beach: the slopes and the cliffs grow wider with it
export const shoreU = (s, sd) => { const T = THEME, dn = T === 'costa' ? dunaK(s) : 0; if (dn >= 1) return RIVA; const q = T === 'costa' ? 44 + 9 * vnoise(s * 0.008, 6) : T === 'isola' ? 37 + 13 * vnoise(s * 0.009, sd > 0 ? 5 : 17) : T === 'faro' ? 42 + 6 * vnoise(s * 0.012, 3) : 45 + 8 * vnoise(s * 0.01, 3);
  return Math.min(97, (sd > 0 ? lerp(q, T === 'vulcano' ? 97 : 64, nestK(s)) : q) + alto(s) * (T === 'costa' || T === 'faro' ? 0.34 : 0.72)) * (1 - dn) + RIVA * dn; }; // where the sand meets the water
const lagunaY = (s, u, a) => { const sd = u > 0 ? 5 : 11, b = vnoise(s * 0.0125 + sd * 13, a * 0.023 + sd * 3) + 0.25 * vnoise(s * 0.05 + sd, a * 0.07); return lerp(MOLO.giu - 1.3 * sstep(34, 96, a) + 0.25 * vnoise(s * 0.05, u * 0.07), 0.55 + 0.4 * vnoise(s * 0.03 + 5, a * 0.05), sstep(0.10, 0.40, b) * sstep(44, 60, a)); }; // turquoise near the planks, and some banks of white sand farther out
function beachY(s, u, ry, n) { const k = wadeK(s), a = Math.abs(u), m = a < 15.6 ? 0 : moloK(s, u); if (m) return lerp(beachY0(s, u, ry, n), lagunaY(s, u, a), m); if (!k) return beachY0(s, u, ry, n); if (a < 15.6) return ry - 0.1; const l = wadeY(s, u, a); return k >= 1 ? l : lerp(beachY0(s, u, ry, n), l, k); }
// the bed of the lagoon slopes gently away from the lane; long banks of white sand come up here and there
function wadeY(s, u, a) { const sd = u > 0 ? 1 : 7, b = vnoise(s * 0.0098 + sd * 31, a * 0.021 + sd * 9) + 0.3 * vnoise(s * 0.041 + sd, a * 0.06), bank = sstep(-0.04, 0.24, b) * sstep(17, 25, a) * sstep(118, 88, a);
  const y = lerp(-0.42 - 0.5 * sstep(16, 34, a) - 2.5 * sstep(34, 100, a) + 0.12 * vnoise(s * 0.06, u * 0.08), 0.42 + 0.3 * vnoise(s * 0.03 + 5, a * 0.05), bank), f = fondoK(s, u); return f ? lerp(y, PROF_Y, f * sstep(108, 84, a)) : y; }
function beachY0(s, u, ry, n) { const a = Math.abs(u); if (a < 15.6) return ry - 0.1; const sd = Math.sign(u), sh = shoreU(s, sd), a0 = lerp(16, 49, sd > 0 ? nestK(s) : 0);
  if (a < sh - 5) return lerp(ry - 0.12, 0.6, sstep(a0, sh - 5, a)) + n * 0.22 * sstep(17, 22, a); return a < sh ? 0.6 * (sh - a) / 5 + n * 0.22 * (sh - a) / 5 : -Math.min(3.4, (a - sh) * 0.07); }
// the botanical garden by the sea: what there is in each 160 m stretch, on the land side
export const SERRA = [1084, 1212]; // the great glass house of the butterflies, over the road (farfalle.js)
export const ORTO = { 1: 'pergola', 2: 'voliera', 3: 'serra', 4: 'voliera', 8: 'voliera', 12: 'pergola', 13: 'voliera', 14: 'serra', 15: 'stagno', 16: 'voliera', 22: 'pergola', 23: 'voliera', 24: 'serra', 25: 'cascata', 26: 'voliera' };
export const LAGO = { u: 37, rs: 24, ru: 12 }, lagoCi = ci => ORTO[ci] === 'stagno' || ORTO[ci] === 'cascata', lagoY = ci => roadY(ci * 160 + 80) - 0.45;
function costaY(s, u, ry, n) { const q = dunaK(s); return q <= 0 ? ortoY(s, u, ry, n) : q >= 1 ? dunaY(s, u, ry) : lerp(ortoY(s, u, ry, n), dunaY(s, u, ry), q); }
function ortoY(s, u, ry, n) { const a = Math.abs(u), k = wadeK(s); if (a < 15.6) return ry - 0.1; let y;
  if (u > 0) { const sh = shoreU(s, 1), nk = nestK(s), c0 = lerp(sh - 18 - 0.34 * alto(s), 50, nk) + 1.5 * vnoise(s * 0.05, 8), q = Math.max(sstep(0, 0.25, vnoise(s * 0.0052 + 11, 3)), sstep(0, 0.6, k)) * sstep(9, 3, alto(s)); y = lerp(ry - 0.12 + 0.3 * sstep(16, 20, a) * (1 - nk) + n * 0.2, 0.9 + 0.8 * vnoise(s * 0.11, a * 0.14), sstep(c0, c0 + 8 + 0.4 * alto(s), a)); if (a > sh - 4) y = lerp(y, -3.4, sstep(sh - 4, sh + 14, a)); // terraces over the rocks, then little beaches
    y = lerp(y, beachY0(s, u, ry, n), q); return k ? lerp(y, wadeY(s, u, a), k) : y; }
  const hill = sstep(44, 96, a) * (13 + 11 * vnoise(s * 0.009, a * 0.013 + 3) + 3 * n), ci = Math.floor(s / 160); y = ry - 0.1 + 0.4 * sstep(17, 22, a) + n * 0.35 * sstep(18, 28, a) + hill;
  if (lagoCi(ci)) { const x = s - ci * 160 - 80, d = Math.hypot(x / LAGO.rs, (a - LAGO.u) / LAGO.ru), l = lagoY(ci); y = lerp(y, l + 0.3, sstep(1.75, 1.2, d) * sstep(16.5, 20, a)) - 1.7 * sstep(1.06, 0.75, d); if (ORTO[ci] === 'cascata') y += 13 * sstep(50, 54, a) * sstep(36, 22, Math.abs(x)); }
  if (k) y = lerp(y, lerp(wadeY(s, u, a), 1 + hill, sstep(50, 74, a)), k); return lerp(y, -2, sstep(122, 140, a)); }
const padD = s => sstep(padS - 130, padS - 30, s) * sstep(padS + 262, padS + 162, s); // where the hills die down around it, gently
export const padK = (s, m = 0) => s > padS + 14 - m && s < padS + 122 + m;
export const pathK = s => RO ? RO.k(s) : THEME === 'roma' ? romaK(s) : isStrada() ? stradaK(s) : coastK(s);
// underwater stretches: every 2.4 km the road dives under the sea for a while
export let THEME = 'coast'; // 'coast' (the island coast) or 'roma' (Visita Roma)
// 'giro' (Gran Tour) crosses all the landscapes in one race: the road is one, the landscape depends on the stretch
export let GIRO = false; export const TOUR = [[0, 'citta', 14], [640, 'faro', 15], [1280, 'isola', 3.6], [2080, 'vulcano', 4.6], [2880, 'deserto', 8], [3520, 'neve', 9]];
// where a landscape ends stands a letter as big as a palace, and its stamp is the door of the next one (giro.js). Before it the new ground already comes out on the road, in patches; from the door on there is nothing else
const TM = { a: 'citta', b: 'faro', w: 0 }, TZ = 130;
export function tourMix(s) { const i = tourI(s), n = TOUR[i + 1]; TM.a = TM.b = TOUR[i][1]; TM.w = 0; if (n && s > n[0] - TZ) { TM.b = n[1]; TM.w = sstep(n[0] - TZ, n[0], s); } return TM; }
// the light, the sky and the sea change little by little in the last two seconds, while the picture of the stamp comes near (s: where the kart is)
export function luceMix(s) { const i = tourI(s), n = TOUR[i + 1]; TM.a = TM.b = TOUR[i][1]; TM.w = 0; if (n && s > n[0] - 88) { TM.b = n[1]; TM.w = sstep(n[0] - 88, n[0] - 10, s); } return TM; }
// how much of this landscape there is at s
export const quotaDi = (t, s) => { if (!GIRO) return 1; const m = tourMix(s); return t === m.a ? 1 - m.w : t === m.b ? m.w : 0; }, quota = s => quotaDi(THEME, s);
// the village in the snow (giro.js): [shape, metre, sideways, turned towards who arrives by, size]; nothing grows where a house stands
export const BORGO = [['casaporta', 3712, 0, 0, 1],
  ['baita_a', 3574, -27, 0.75, 1], ['abete', 3606, -33, 0, 1], ['baita_b', 3632, -25, 0.60, 1], ['chiesa', 3664, -45, 1.0, 1], ['baita_a', 3676, -27, 0.55, 0.96], ['baita_b', 3586, 25, 0.7, 1.04], ['baita_a', 3618, 27, 0.65, 1], ['baita_b', 3650, 25, 0.5, 1], ['baita_a', 3682, 27.5, 0.5, 0.94],
  ['baita_b', 3744, -25, 0.5, 1], ['baita_a', 3772, -28, 0.85, 1], ['baita_b', 3802, -26, 0.8, 1.05], ['baita_a', 3834, -28, 0.9, 1.02], ['baita_a', 3750, 28, 0.45, 1], ['baita_b', 3786, 26, 0.5, 1]], PIANTA = { casaporta: 30, baita_a: 14, baita_b: 12, chiesa: 17, abete: 11 };
// the avenue of the memories at the end of the snow (giro.js, lastre.js): [metre, sideways, which slab, scale, turned towards who arrives, leaning over the road, leaning backwards, upside down]; no tree stands in front of them
export const RICORDI = [[3948, 25.5, 2, 1.18, 0.48, 0.24, 0.02, 0], [3984, -25, 1, 1.68, 0.46, 0.20, -0.04, 1], [4020, 25.5, 0, 2.35, 0.50, 0.26, 0.05, 0], [4054, -25.5, 2, 1.16, 0.44, 0.22, 0, 1], [4092, 25, 1, 1.66, 0.36, 0.25, -0.03, 0], [4146, 25.5, 0, 2.40, 0.20, 0.22, 0.03, 1]], inRicordi = (s, u) => s > 3898 && s < 4176 && Math.abs(u) < 40;
// the gorge of sandstone in the desert (giro.js), the arch over the road, the towers that are seen first: written like the village
export const ARENARIA = [['arco', 3118, 0, 0, 1], ['pinna_a', 3009, 21.5, 0.14, 1], ['pinna_b', 3047, 20.5, -0.04, 1], ['pinna_c', 3084, 21, 0.04, 1], ['pinna_c', 2992, -23.5, 0.26, 1.05], ['pinna_a', 3031, -20.5, 0, 1], ['pinna_b', 3070, -20.5, 0.03, 1.06], ['guglie', 2964, 50, 0.95, 1], ['guglie', 3176, -46, 0.5, 0.9], ['mesa', 3060, 128, 0.3, 1], ['mesa', 3290, -150, 1.2, 1.15], ['mesa', 3134, 150, 1.9, 0.92], ['mesa', 2900, 210, 0.2, 1.3]];
export const inGola = (s, u) => s > 2930 && s < 3205 && ARENARIA.some(([n, a, b, , k]) => n === 'arco' ? Math.abs(s - a) < 15 && Math.abs(u) < 64 : n !== 'mesa' && u * b > 0 && Math.hypot((s - a) / 23, (Math.abs(u) - Math.abs(b) - 5) / (n === 'guglie' ? 19 : 12)) < k);
export const inBorgo = (s, u) => s > 3540 && s < 3870 && BORGO.some(([n, a, b, , k]) => n === 'casaporta' ? Math.abs(s - a) < 11 && Math.abs(u) < 31 : Math.hypot(s - a, u - b) < PIANTA[n] * k);
// the gorge of basalt in the volcano (giro.js): on the right it goes on along the whole bend, one piece built on the true road; the ground there is as high as the road
export const BASALTO = [['organo', 2300, 0, 0, 1], ['canne_a', 2174, 35, 0.95, 1], ['canne_b', 2174, -35, 0.95, 1], ['canne_b', 2205, 20, 0.04, 1], ['canne_a', 2237, 20.5, -0.04, 1.02], ['canne_a', 2196, -20, 0, 1]];
// the true volcano (terranera.js): where its own things stand nothing else grows: from metre, to metre, side (0 both), from how far to the side, to how far
export const PAESE = { da: 1600, a: 1760 }, NERA = [[2712, 3006, 1, 15, 62], [2712, 2952, -1, 15, 62], [1560, 1800, 1, 15, 84], [1560, 1786, -1, 15, 62], [3004, 3210, 1, 15, 70], [2954, 3210, -1, 15, 70], [866, 1114, -1, 16.4, 130], [950, 1114, 1, 16.4, 80], [360, 852, 1, 16.4, 44], [360, 852, -1, 16.4, 44], [1926, 2092, 1, 16.4, 68], [1926, 2092, -1, 16.4, 52], [3424, 3698, 1, 16.4, 33], [3424, 3698, -1, 16.4, 112]], CAMINI = [['camino_c', 2246, -21, .5, 1], ['arso_a', 2264, -17.8, .3, 1.2], ['camino_a', 2284, -26, .5, 1.15], ['camino_d', 2302, 20, .4, 1.15], ['camino_b', 2326, -24.5, .45, 1.1], ['arso_b', 2344, 18.5, .3, 1.3], ['camino_a', 2364, -28, .5, 1.35], ['camino_c', 2376, 24, .4, .95], ['camino_d', 2394, -20.5, .5, 1.2], ['arso_b', 2408, -17.8, .2, 1.2], ['camino_b', 2428, -26, .4, 1.25],
  ['arso_a', 2446, 18, .2, 1.3], ['camino_a', 2466, 26, .5, 1.2], ['camino_d', 2488, -20.5, .4, 1.1], ['camino_b', 2510, 25.5, .5, 1.15], ['arso_a', 2530, 17.8, .3, 1.25], ['camino_a', 2554, 28, .5, 1.4], ['camino_c', 2580, -24, .4, 1], ['camino_c', 2594, 22.5, .5, 1.05], ['arso_b', 2612, 17.8, .3, 1.3], ['camino_b', 2632, 26, .5, 1.2], ['arso_a', 2642, -18, .3, 1.3], ['camino_d', 2658, -20.5, .4, 1.2], ['camino_a', 2674, 27.5, .5, 1.25], ['arso_b', 2694, 17.8, .2, 1.2]], // the chimneys of lava and the burnt trees (terranera.js): name, metre, to the side, how much they turn towards who arrives, size
  PIEDE_ = { camino_a: 8.4, camino_b: 9.8, camino_c: 8.8, camino_d: 5.4, arso_a: 1.8, arso_b: 1.8 },
  inNera = (s, u) => NERA.some(([a, b, l, x, y]) => s > a && s < b && l * u >= 0 && Math.abs(u) > x && Math.abs(u) < y) || s > 2230 && s < 2704 && CAMINI.some(([n, a, b, , k]) => Math.hypot(a - s, b - u) < PIEDE_[n] * k);
const golaN = (s, u) => u > 0 ? sstep(2196, 2236, s) * sstep(3034, 3008, s) * sstep(52, 37, u) : sstep(2686, 2714, s) * sstep(2982, 2954, s) * sstep(64, 44, -u); // the level floor between the walls of the gorge, and before it the black terrace over the sea where the chimneys of lava stand
// the village of black stone (1600-1760 m): on the outer side of the bend it climbs a hill, three rows of houses one over the other, and then the sea; on the inner side a terrace and one step
const paeseN = (s, u) => sstep(1562, 1586, s) * (u > 0 ? sstep(1812, 1786, s) * sstep(88, 68, u) : sstep(1796, 1774, s) * sstep(72, 56, -u)), paeseY = (s, u, ry, n) => ry - 0.22 + 0.3 * n * sstep(22, 32, Math.abs(u)) + (u > 0 ? 5.8 * sstep(33, 39.5, u) + 6.4 * sstep(45, 52, u) * sstep(1606, 1640, s) : 4.4 * sstep(31.5, 40, -u)) * sstep(1598, 1622, s) * sstep(1794, 1764, s);
// the terraces of the prickly pears (1940-2088 m): three steps outside the bend, two inside; the walls that hold them are in terranera.js (terrazze)
export const ficoK = s => sstep(1940, 1962, s) * sstep(2090, 2068, s); const ficoN = (s, u) => sstep(1920, 1944, s) * sstep(2098, 2078, s) * (u > 0 ? sstep(82, 64, u) : sstep(62, 50, -u)), ficoY = (s, u, ry, n) => ry - 0.24 + 0.3 * n * sstep(22, 32, Math.abs(u)) + ficoK(s) * (u > 0 ? 2.4 * sstep(21.3, 24.2, u) + 2.6 * sstep(29.6, 33.9, u) + 2.8 * sstep(39.1, 44.9, u) : 1.9 * sstep(20.3, 23.2, -u) + 2.4 * sstep(30.1, 35.9, -u));
export const inBasalto = (s, u) => s > 2156 && s < 2404 && Math.abs(u) < 58 && (u < 21 || s < 2262), altoBas = (s, u) => sstep(2088, 2136, s) * sstep(2452, 2402, s) * sstep(74, 54, Math.abs(u));
// the giant fig tree of the island (giro.js): where it stands; where nothing else can grow (tutto: not even under the crown, where a palm would come out of its roof); the hill it stands on
export const ALBERO = 1960, inAlbero = (s, u, tutto) => s > 1920 && s < 2000 && (tutto ? Math.abs(u) < 54 : s > 1938 && s < 1984 && Math.abs(u) < (u > 0 ? 42 : 34));
// ...and the lighthouse of the Gran Tour (giro.js; art/blender/giro_faro.py, the rock in giro_rocce.py): s, u, how high the top of its rock is above the road, which way it looks (towards who arrives). Its headland comes out of the
// coast; before it, on the two sides of the climb, banks of heather, with a clearing for the boats that serve as sheds
export const FARO = { s: 1178, u: 29, su: 5.6, ry: -1.3683, barche: [[1006, -23.5, 0.85, 1.05, 'barca_a'], [1029, -25.5, 0.62, 1.12, 'barca_b'], [1017.5, -20.6, 0.9, 1.15, 'nasse']] }; const wF = new THREE.Vector3(); let oF = null;
export const nelFaro = (s, u) => { if (!oF) { const p = worldAt(FARO.s, FARO.u); oF = [p.x, p.z]; } const p = worldAt(s, u, wF), x = p.x - oF[0], z = p.z - oF[1], c = Math.cos(FARO.ry), q = Math.sin(FARO.ry); return [x * c - z * q, x * q + z * c]; }; // (to the right of who looks at it, towards him)
export const inFaro = (s, u) => { if (u > 15 && s > 1126 && s < 1222) { const [x, z] = nelFaro(s, u); return x > -46 && x < 14 && z > -18 && z < 24; } return u < -16 && s > 992 && s < 1044 && u > -34; }; // where nothing else grows
export const ericaK = (s, u) => { const a = Math.abs(u); if (a < 16.2 || s < 884 || s > 1084) return 0; const l = sstep(884, 916, s) * sstep(1084, 1052, s), n = 0.5 + 0.5 * vnoise(s * 0.045, u * 0.06 + 3); return l * (u < 0 ? sstep(16.2, 24, a) * (1 - 0.6 * sstep(40, 74, a)) * (0.62 + 0.5 * n) * (1 - 0.96 * sstep(990, 999, s) * sstep(1046, 1037, s) * sstep(36, 28, a)) : sstep(16.2, 19.5, a) * sstep(36, 28, a) * (0.7 + 0.4 * n)); };
const faroY = (s, u, h) => { if (s < 880 || s > 1240 || Math.abs(u) < 15.6) return h; if (u > 24 || u > 0 && s > 1100) { const [x, z] = nelFaro(s, u), q = Math.hypot((x + 13) / 33, (z + 1) / 21); if (q < 2) h = Math.max(h, roadY(s) - 0.6 - 9 * sstep(40, 62, u) - 70 * sstep(0.98, 1.85, q)); } const e = ericaK(s, u); return e ? h + e * (u < 0 ? 3.5 : 1.35) : h; };
const alberoY = (s, u, h) => s < 1886 || s > 2034 || Math.abs(u) < 15.6 ? h : lerp(h, roadY(s) - 0.4 - 0.06 * (Math.abs(u) - 15) + 0.5 * vnoise(s * 0.11, u * 0.12), sstep(1886, 1926, s) * sstep(2034, 1992, s) * sstep(66, 38, Math.abs(u)));
export const tourI = s => { let i = 0; while (i < TOUR.length - 1 && s >= TOUR[i + 1][0]) i++; return i; };
export function useTheme(t) { const o = THEME; THEME = t; return o; } // only for one stretch of the Gran Tour
export const trackNow = () => GIRO ? 'giro' : THEME;
export function setTheme(t) { if (trackNow() !== t || !!TB !== !!FORME[t]) { PX.length = PZ.length = PH.length = 1; MB = null; } GIRO = t === 'giro'; THEME = GIRO ? 'citta' : t; TB = FORME[t] ? tavole(t) : null; if (TB && !MB && (t === 'neve' || t === 'deserto')) fondi(); }
// The mountain the road climbs (snow, desert): one smooth height for the whole country, taken from the road itself, so that where two
// legs of the course run side by side the slope between them is one, and there is ground wherever the eye falls. A grid of CM metres.
export const CM = 40; let MB = null; export const monte = () => MB;
function fondi() { const n = LUNGO / DS - 20; ensure(n); const S = []; let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9; for (let i = 0; i < n; i += 8) { const x = PX[i], z = PZ[i]; S.push([x, z, roadY(i * DS)]); x0 = Math.min(x0, x); x1 = Math.max(x1, x); z0 = Math.min(z0, z); z1 = Math.max(z1, z); }
  x0 -= 680; z0 -= 680; const nx = Math.ceil((x1 + 680 - x0) / CM) + 1, nz = Math.ceil((z1 + 680 - z0) / CM) + 1, H = new Float32Array(nx * nz), D = new Float32Array(nx * nz);
  for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const x = x0 + i * CM, z = z0 + j * CM; let a = 0, b = 0, m = 1e12; for (const [px, pz, y] of S) { const d = (x - px) ** 2 + (z - pz) ** 2, w = 1 / ((d + 900) * (d + 900)); a += w * y; b += w; if (d < m) m = d; } m = Math.sqrt(m); H[j * nx + i] = lerp(a / b, 2, sstep(170, 640, m)); D[j * nx + i] = m; }
  MB = { x0, z0, nx, nz, H, D }; }
export function monteY(x, z) { const f = clamp((x - MB.x0) / CM, 0, MB.nx - 1.001), g = clamp((z - MB.z0) / CM, 0, MB.nz - 1.001), i = f | 0, j = g | 0, k = j * MB.nx + i, H = MB.H; const h = lerp(lerp(H[k], H[k + 1], f - i), lerp(H[k + MB.nx], H[k + MB.nx + 1], f - i), g - j); return THEME === 'deserto' ? gradoni(h) : h; }
// where the course crosses itself, on two levels: [metre, the other metre]
let XR = null, XK = ''; export function incroci() { if (!TB || THEME === 'arena' || THEME === 'sala' || THEME === 'artico') return []; if (XK === trackNow()) return XR; XK = trackNow(); XR = []; const n = LUNGO / DS - 100; ensure(n); for (let i = 0; i < n; i++) for (let j = i + 60; j < n; j++) { const d = Math.abs(PX[i] - PX[j]) + Math.abs(PZ[i] - PZ[j]); if (d > 40) j += (d - 40) / 6 | 0; else if (d < 5.6 && !XR.some(q => Math.abs(q[0] - i * DS) < 40)) XR.push([i * DS, j * DS]); } return XR; }
const gradoni = h => { const q = h / 13, f = Math.floor(q); return 13 * (f + sstep(0.38, 0.62, q - f)) + 1; }; // the desert falls away in steps of rock
const wM = new THREE.Vector3(); // the road is re-laid for the new course
// Sfida in volo: the road climbs onto a high plateau, then a deep canyon opens between the start and the landing
let VA = 0, VB = 0; export const VOID_TOP = 62;
export function setVoid(a, b) { VA = a; VB = b; } export const voidOn = () => VB > VA;
export const voidK = (s, pad = 0) => VB > VA && s > VA - pad && s < VB + pad ? 1 : 0;
export function voloLift(s) { return VB > VA ? sstep(VA - 420, VA - 140, s) * sstep(VB + 560, VB + 200, s) : 0; }
export function seaDip(s) { if (THEME !== 'coast' || RO || voloLift(s) > 0) return 0; const k = Math.floor((s - 1500) / 2400); if (k < 0) return 0; const d = s - (1500 + k * 2400); return d < 560 ? sstep(0, 140, d) * sstep(560, 420, d) : 0; }
// chasms: a gap in the road to jump, every fifth 160 m chunk (never underwater); the road climbs onto a cliff first
export const CHASM = { off: 60, len: 28 };
export function chasmChunk(ci) { if (THEME !== 'coast' || RO) return false; const c = ci * 160 + 74; if (voloLift(c - 400) > 0 || voloLift(c + 400) > 0) return false; return ci > 3 && ci % 15 === 0 && seaDip(c - 300) === 0 && seaDip(c) === 0 && seaDip(c + 300) === 0; }
// a long, gentle climb up to the cliff edge and an equally gentle way down after the gap
function cliffLift(s) { const ci = Math.round((s - 74) / 160); if (!chasmChunk(ci)) return 0; const c = ci * 160 + 74; return sstep(c - 290, c - 40, s) * sstep(c + 290, c + 50, s); }
// rolling coastal hills (long, soft waves the landscape follows), dives under the sea and cliff tops before the chasms
// the coast repeats every 2.4 km: chasm (from the 2nd lap) → glide ramp → a big soft hill → dive under the sea
// real hills: the road climbs a long soft hill and comes down the other side, never next to a jump
// Mario Kart-style relief, every 2.4 km: a short hill after the start, then the HEADLAND: a steep climb (~17°) up to
// ~45 m with a sharp crest (the kart takes off), a long fast descent towards the sea with two kicker bumps, the dive
// under the sea and, back on the beach, a row of sand DUNES to hop over
const bump = (x, c, r) => { const t = (x - c) / r; if (Math.abs(t) >= 1) return 0; const b = 1 - t * t; return b * b; };
export function duneK(s) { if (THEME !== 'coast' || RO) return 0; const c = s - Math.floor(s / 2400) * 2400; return sstep(2080, 2120, c) * sstep(2420, 2380, c); }
export function hillY(s) { if (THEME !== 'coast' || RO) return 0; const n = Math.floor(s / 2400), c = s - n * 2400;
  let y = (n ? 20 : 16) * bump(c, 300, 175);
  const H = 38 + 6 * ((n * 5) % 3);
  y += H * sstep(760, 960, c) * (1 - sstep(1090, 1440, c)) + 5 * bump(c, 1000, 34) + 4 * bump(c, 1185, 30) + 4 * bump(c, 1315, 30);
  for (const d of [2140, 2215, 2290, 2365]) y += 4.2 * bump(c, d, 30);
  return y; }
// the coast road now rolls between ~2 m and ~18 m above the sea, plus the hills; under the sea it dives to -10.6 m
const coastBase = s => 10 + 5 * Math.sin(s * 0.0017 + 0.4) + 2.5 * Math.sin(s * 0.0041) + 0.5 * Math.sin(s * 0.0131 + 1.0);
const coastY = s => { const d = seaDip(s); return (coastBase(s) + hillY(s)) * (1 - d) - 10.6 * d; };
// Visita Roma: valley of the Colosseum, the Campidoglio, the Spanish Steps up to the Pincio, down to Piazza del Popolo, the Gianicolo
const bell = (s, c, r) => { const x = (s - c) / r; if (Math.abs(x) >= 1) return 0; const b = 1 - x * x; return b * b; };
const ramp = (s, a, b) => clamp((s - a) / (b - a), 0, 1);
// the hills of the lap, in metres of road: down to the square of the Barcaccia and up again, down to the Pantheon, up the Quirinale, down to the Trevi fountain
const COLLI = [[1985, 2066, -5], [2236, 2330, 5], [3440, 3560, -7], [3742, 3886, 15], [3985, 4095, -8]], colliY = s => { let y = 0; for (const [a, b, h] of COLLI) y += h * sstep(a, b, s); return y; };
const romaY = s => colliY(rw(s)) + (s = rsi(rw(s)) / RQ, 20) + 10.5 * ramp(s, 600, 670) - 10.5 * sstep(1000, 1150, s) + 14 * ramp(s, 1450, 1530) - 14 * ramp(s, 2170, 2260)
  + 3 * bell(s, 2560, 30) + 3 * bell(s, 2655, 30);
// up the Cordonata to the Campidoglio, up the Spanish Steps, DOWN the Pincio ramps, up and DOWN the Gianicolo
export const STAIRS = [[600, 670], [1450, 1530], [2170, 2260]].map(t => t.map(x => rs(x * RQ)));
export const TIBER = [1e9, 1e9 + 76]; // no river on this lap
// tunnels: a rock gallery on the climb of every headland (coast), a gallery under the Campidoglio (Rome)
export function tunnelsIn(a, b) { if (THEME === 'roma') { const a2 = rw(a), b2 = a2 + (b - a); return [[rs(1005 * RQ), rs(1105 * RQ)]].filter(t => t[1] > a2 && t[0] < b2); }
  if (THEME === 'vulcano' && !GIRO && TB && TB.porta && b > TB.porta + 2 && a < TB.sala - 4) return [[TB.porta + 2, TB.sala - 4]]; // into the mountain (cuore.js)
  return []; } // coast: no galleries any more, the road climbs OVER the headland
export const inTunnel = (s, pad = 0) => !RO && tunnelsIn(s - pad, s + pad).length > 0;
// Long jobs cut into steps (generators): a few milliseconds of them in every frame, and all of them before a start. The pictures painted in code and the leaves of the plants are made here.
const lavori = []; export const ATTESA = 'attesa', lavora = g => { lavori.push(g); }; // a job that yields ATTESA waits for something: the others go on meanwhile
export function lavoriTick(ms) { const t0 = performance.now(); let fermi = 0; while (lavori.length > fermi) { const g = lavori.shift(); let r; try { r = g.next(); } catch (e) { console.error('Lavoro', e); r = { done: true }; } if (!r.done) { if (r.value === ATTESA) { lavori.push(g); fermi++; } else lavori.unshift(g); } if (performance.now() - t0 > ms) break; } return lavori.length; }
// A picture painted in code is painted the first time somebody needs it, the graphics card or a line that reads it: the page opens at once and a course pays only for its own pictures. A painter that is a generator can also work a step at a time.
// Once the card has it, the sheet it was painted on is given back (an iPhone allows a page only a few hundred MB of them); if it is ever asked for again, it is painted again.
const misure = new WeakMap(), passi = new WeakMap(), FOGLI = new Set(), debole = window.WeakRef ? x => new WeakRef(x) : x => ({ deref: () => x }); export const daDipingere = new WeakSet(); // the pictures the card cannot have yet
export function dipinta(w, h, disegna) { const t = new THREE.CanvasTexture(null), q = foglio(debole(t), w, h, disegna); misure.set(t.source, [w, h]); passi.set(t.source, q.passo); daDipingere.add(t); FOGLI.add(q);
  Object.defineProperty(t.source, 'data', { configurable: true, get: q.dato, set: q.altro }); t.addEventListener('dispose', q.fine); return t; }
function foglio(rif, w, h, disegna) { let c = null, it = null, fatta = false, altra = null; // (nothing in here holds the picture itself: when nobody uses it any more it goes away)
  const passo = () => { if (fatta) return true; if (!it) { if (!c) { c = document.createElement('canvas'); c.width = w; c.height = h; } it = disegna(c.getContext('2d', { willReadFrequently: true }), w, h); if (it?.next) return false; } else if (!it.next().done) return false; it = null; fatta = true; daDipingere.delete(rif.deref()); return true; }; // true when the picture is finished
  const via = () => { if (c) c.width = c.height = 0; c = it = null; fatta = false; };
  return { rif, passo, via, dato: () => { if (altra) return altra; while (!passo()); return c; }, altro: v => { via(); altra = v; daDipingere.delete(rif.deref()); }, fine: () => { if (altra) return; via(); const t = rif.deref(); if (t) daDipingere.add(t); }, finito: () => fatta }; }
export function* pittura(t) { const p = passi.get(t.source); while (p && !p()) yield; } // for whoever wants to read it
function* perLaScheda(t) { const p = passi.get(t.source); while (daDipingere.has(t) && !p()) yield; }
export const prepara = t => { if (t && daDipingere.has(t)) lavora(perLaScheda(t)); };
export const rendi = t => t.dispose(); // this picture is not needed for now: the card and its sheet are free again
export function rendiFogli() { for (const q of FOGLI) { const t = q.rif.deref(); if (!t) { q.via(); FOGLI.delete(q); } else if (q.finito() && renderer.properties.get(t).__version === t.version) q.via(); } }
// thousands of specks laid straight into the pixels, far quicker than as many fillRect: f fills o with x, y, width, height, red, green, blue, opacity
export function granelli(g, w, h, n, f) { const I = g.getImageData(0, 0, w, h), d = I.data, o = new Float64Array(8);
  for (let i = 0; i < n; i++) { f(o, i); const x0 = Math.max(0, o[0]), y0 = Math.max(0, o[1]), x1 = Math.min(w, o[0] + o[2]), y1 = Math.min(h, o[1] + o[3]);
    for (let y = y0 | 0; y < y1; y++) { const cy = o[7] * (Math.min(y + 1, y1) - Math.max(y, y0)); for (let x = x0 | 0; x < x1; x++) { const k = cy * (Math.min(x + 1, x1) - Math.max(x, x0)), j = (y * w + x) * 4; d[j] += (o[4] - d[j]) * k; d[j + 1] += (o[5] - d[j + 1]) * k; d[j + 2] += (o[6] - d[j + 2]) * k; } } }
  g.putImageData(I, 0, 0); }
// turns a colour texture into a matching normal map (bright = high), so cobbles, bricks and rock catch the light
export function normalFrom(tex, k = 2.5) { const [w, h] = misure.get(tex.source) || [tex.image.width, tex.image.height];
  const t = dipinta(w, h, g => { const d = tex.image.getContext('2d').getImageData(0, 0, w, h).data, n = w * h, L = new Float32Array(n), I = g.createImageData(w, h), o = I.data; for (let i = 0, j = 0; i < n; i++, j += 4) L[i] = (d[j] + d[j + 1] + d[j + 2]) * k / 765;
    for (let y = 0; y < h; y++) { const a = y * w, su = (y + 1) % h * w, giu = (y + h - 1) % h * w; for (let x = 0; x < w; x++) { const dx = L[a + (x + 1 === w ? 0 : x + 1)] - L[a + (x ? x - 1 : w - 1)], dy = L[su + x] - L[giu + x], l = 127.5 / Math.sqrt(dx * dx + dy * dy + 1), i = (a + x) * 4; o[i] = 127.5 - dx * l; o[i + 1] = 127.5 + dy * l; o[i + 2] = 127.5 + l; o[i + 3] = 255; } }
    g.putImageData(I, 0, 0); });
  t.wrapS = tex.wrapS; t.wrapT = tex.wrapT; t.anisotropy = tex.anisotropy; return t;
}
export const tiberK = s => THEME === 'roma' ? (s = rw(s), sstep(TIBER[0] - 6, TIBER[0] + 8, s) * sstep(TIBER[1] + 6, TIBER[1] - 8, s)) : 0;
export const roadY = s => RO ? RO.y(s) : THEME === 'roma' ? romaY(s) : isStrada() ? stradaY(s) : VB > VA ? lerp(coastY(s), VOID_TOP, voloLift(s)) : coastY(s);
// the plain around Rome sinks where the road goes down below it (the little valley of the Pantheon)
export const pianuraRoma = (s, y) => { for (let k = -2; k <= 14; k++) y = Math.min(y, romaY(s + k * 60) - 1.2); return y; };
export function inStairs(s, pad = 0) { if (THEME !== 'roma') return false; s = rw(s); for (const [a, b] of STAIRS) if (s > a - pad && s < b + pad) return true; return false; }
// the sweets course «Marzapane» (dolci.js), in metres: where the witch's wood ends, the river of chocolate, the jellies, the gingerbread men, the giant cake the road climbs round
// (R: the radius of that bend; muro: of the wall of the cake, on the inner side), the slide of icing, the doughnuts, the witch's house, her oven and its chimney
export const DOLCI = { bosco: 384, fiume: [766, 1054], balzo: [1120, 1384], omini: [1550, 1850], torta: [1846, 2384], R: 164, muro: 147, piano: 11, scivolo: [2384, 2656], ciambelle: [2903, 3213], casa: [3440, 3698], forno: [3698, 3764], camino: 3780, cantina: [3490, 3654] }; // (cantina: where the floor on the right is open, or hides the cellar)
export const cioccoY = () => roadY(910) - 1.3, sciroppoY = () => roadY(1250) - 6.4;
const fiumeK = (s, u) => { const q = 9 * vnoise(u * 0.035 + 3, 1.5) * sstep(16, 30, Math.abs(u)), p = 9 * vnoise(u * 0.035 + 3, 8.5) * sstep(16, 30, Math.abs(u)); return sstep(DOLCI.fiume[0] - 7 + q, DOLCI.fiume[0] + 7 + q, s) * sstep(DOLCI.fiume[1] + 7 + p, DOLCI.fiume[1] - 7 + p, s); };
export const sottoD = (s, u) => THEME !== 'dolci' || GIRO ? 0 : u < -6 && u > -27.2 && s > DOLCI.cantina[0] && s < DOLCI.cantina[1] ? 14 : Math.abs(u) < 15.7 ? fiumeK(s, 0) * (roadY(s) - 0.1 - cioccoY() + 2.4) : 0; // under the wafer bridge one sees the chocolate go by; under the witch's house there is a cellar
function dolciY(s, u, ry, n) { const a = Math.abs(u), D = DOLCI; if (a < 15.6) return ry - 0.1; const sd = u > 0 ? 7 : 60, pk = u > 0 ? padD(s) : sstep(D.camino + 384, D.camino + 412, s) * sstep(D.camino + 530, D.camino + 496, s) * sstep(108, 58, a) /* (the garden of Hansel and Gretel) */, fuori = u > 0 ? sstep(94, 112, a) : sstep(112, 140, a);
  const col = (1 - pk) * sstep(26, 84, a + 7 * n) * (7 + 17 * vnoise(s * 0.0085 + sd, a * 0.014) + 3 * n); let y = lerp(ry - 0.12 + 0.4 * sstep(15.7, 18.5, a) + 0.35 * n * sstep(17, 24, a) + col, 2, fuori);
  if (s > D.casa[0] - 16 && s < D.forno[1] + 56) { const k = sstep(D.casa[0] - 16, D.casa[0] - 3, s) * sstep(D.forno[1] + 56, D.forno[1] + 42, s); y = lerp(y, a < 27 ? ry - 0.7 : lerp(ry - 0.7, y, sstep(34, 52, a)), k); } // the floor of the witch's house
  const tk = sstep(D.torta[0] - 14, D.torta[0] + 22, s) * sstep(D.torta[1] + 4, D.torta[1] - 14, s), sk = sstep(D.scivolo[0] - 10, D.scivolo[0] + 8, s) * sstep(D.scivolo[1] + 60, D.scivolo[1] + 6, s), fk = fiumeK(s, u);
  if (tk > 0) y = lerp(y, u > 0 ? (a > 21 ? D.piano : ry - 0.1) : lerp(ry - 0.1, D.piano + col * 0.35 * sstep(40, 90, a) - 9 * fuori, sstep(16, 18.4, a)), tk); // the ledge of the cake, then nothing down to the meadow
  if (sk > 0) y = lerp(y, Math.max(D.piano + col * 0.35 * sstep(50, 90, a) - 9 * fuori, ry - 0.1 - 1.05 * Math.max(0, a - 16) + 1.4 * n * sstep(17, 30, a)), sk); // the cone of icing
  if (fk > 0) { const c = cioccoY(), r = u > 0 ? sstep(60, 68, a + 6 * n) * 17 + sstep(74, 100, a) * 9 * (0.5 + n) : sstep(98, 124, a + 8 * n) * 12; /* (the wall of the falls: dolci_valle.js) */ y = lerp(y, lerp(c - 2.4 + r, 2, fuori * (u > 0 ? 1 : 0.6)), fk); }
  return y; }
export const STEP_H = 0.34;
// on a staircase the kart glides one step above the ramp, easing in and out: the wheels never sink into a step and the view
// never trembles (it used to follow every single step)
export function stairExtra(s) { if (THEME !== 'roma') return 0; s = rw(s); for (const [a, b] of STAIRS) if (s > a - 7 && s < b + 7) return STEP_H * sstep(a - 7, a, s) * sstep(b + 7, b, s); return 0; }
export function flatAt(s) { if (isStrada()) return Math.abs(roadY(s + 25) - roadY(s - 25)) < 1.1; return THEME === 'roma' ? Math.abs(roadY(s + 25) - roadY(s - 25)) < 0.9 && !inStairs(s, 50) : !hillY(s); }
export function chasmK(s, pad = 0) { if (voidK(s, pad)) return 1; const z = balzoDi(s, pad + 0.01); if (z && !PIENI[z.tipo]) return sstep(z.a - pad - 0.01, z.a, s) * sstep(z.b + pad + 0.01, z.b, s); const ci = Math.floor(s / 160); if (!chasmChunk(ci)) return 0; const d = s - ci * 160 - CHASM.off; return sstep(-pad - 0.01, 0, d) * sstep(CHASM.len + pad + 0.01, CHASM.len, d); }
// the town that folds (capovolta.js): at this metre the kart, in the air, leaves one avenue for the one that hangs over it, upside down: on the map the road goes on from there, dx and dz metres away
export const CAPO = { salto: 1692, dx: 0, dz: -249.31 }; const varcoI = () => THEME === 'capovolta' && !RO ? CAPO.salto / DS : -9;
export function ensure(i) { while (PX.length <= i + 2) { const n = PX.length, s = (n - 1) * DS; if (RO && n < RO.n) { PX.push(RO.x[n]); PZ.push(RO.z[n]); PH.push(RO.h[n]); continue; } const h = PH[n - 1] + pathK(s) * DS; PH.push(h); const q = THEME === 'roma' ? 1 : 0; PX.push(PX[n - 1] + Math.sin(h) * DS + q * 0.000493174796); PZ.push(PZ[n - 1] + Math.cos(h) * DS - q * 0.000353640923); /* (Rome: the lap is walked in steps of four metres and ended half a metre beside its start: a hair at each step, and it closes) */ if (n === varcoI() + 1) { PX[n] += CAPO.dx; PZ[n] += CAPO.dz; } } }
export function pathAt(s, out = {}) {
  let lap = 0; if (THEME === 'roma') { lap = Math.floor(s / ROMA_L); s -= lap * ROMA_L; } else s = Math.max(0, s); // Rome: the loop repeats exactly
  const f = s / DS, i = Math.floor(f), t = f - i; ensure(i + 1);
  out.x = lerp(PX[i], PX[i + 1], t); out.z = lerp(PZ[i], PZ[i + 1], t); out.h = lerp(PH[i], PH[i + 1], t); out.y = roadY(s); if (i === varcoI()) { const b = (1 - t) * DS; out.x = PX[i + 1] - Math.sin(PH[i + 1]) * b; out.z = PZ[i + 1] - Math.cos(PH[i + 1]) * b; }
  if (lap) { ensure(ROMA_L / DS); out.h += lap * PH[ROMA_L / DS]; }
  return out;
}
const tp = {};
// +u = left of travel direction = sea side
// on the inside of a bend, far-away ground is gently squeezed towards the curve so it never folds over itself
export function squashU(s, u) { const a = Math.abs(u); if (a <= 16) return u; const k = pathK(Math.max(0, s)); if (u * k <= 0) return u;
  const R = 1 / Math.abs(k) - 16; if (R > 900) return u; const d = a - 16; return Math.sign(u) * (16 + d / (1 + d / (0.9 * Math.max(R, 4)))); }
export function worldAt(s, u, out = new THREE.Vector3()) { pathAt(s, tp); const w = squashU(s, u); return out.set(tp.x + Math.cos(tp.h) * w, 0, tp.z - Math.sin(tp.h) * w); }
export function project(x, z, sGuess) {
  let s = sGuess;
  for (let k = 0; k < 5; k++) { pathAt(s, tp); const a = (x - tp.x) * Math.sin(tp.h) + (z - tp.z) * Math.cos(tp.h); s = THEME === 'roma' ? s + a : Math.max(0, s + a); if (Math.abs(a) < 0.01) break; }
  pathAt(s, tp); return { s, u: (x - tp.x) * Math.cos(tp.h) - (z - tp.z) * Math.sin(tp.h), h: tp.h };
}
export const ROAD_HW = 10.5; // half width of the road (wide, kart-track style)
const RD = ROAD_HW - 4.75;
let PLAN = null; export const setPlan = f => { PLAN = f; }; // Sfida in volo: the ground of the valley made in Blender (planata.js)
export const beachW = s => 40 + 12 * vnoise(s * 0.004, 7.3);
function desertoY(s, u, a, ry, n) { // terraces of red rock on both sides, over the slopes of the mountain the road climbs
  const flat = u > 0 ? 1 - sstep(60, 90, a) * 1 : 1, pk = u > 0 ? padD(s) : 0, m = vnoise(s * 0.0065 + (u > 0 ? 40 : 90), a * 0.011), edge = sstep(38, 60, a) * (u > 0 ? sstep(112, 104, a) : sstep(140, 126, a)) * (1 - pk), t1 = sstep(0.14, 0.24, m + 0.05 * n), t2 = sstep(0.36, 0.44, m + 0.05 * n);
  if (MB) { worldAt(s, u, wM); const b = monteY(wM.x, wM.z), giu = sstep(-14, 0, b - ry); return lerp(ry - 0.15 + n * 0.5 * sstep(16, 24, a) + 2.2 * Math.max(0, n) * sstep(28, 60, a) * (1 - pk), b, sstep(pk ? 72 : 25, pk ? 110 : 60, a)) + edge * giu * (t1 * (15 + 6 * n) + t2 * 13) * (0.4 + 0.6 * flat) - 11 * (u > 0 ? sstep(98, 112, a) : sstep(124, 140, a)); }
  return lerp(ry - 0.15 + n * 0.5 * sstep(16, 24, a) + 2.2 * Math.max(0, n) * sstep(28, 60, a) * (1 - pk), 2 + 5 * Math.max(0, n), sstep(70, 110, a)) + edge * (t1 * (15 + 6 * n) + t2 * 13) * (0.4 + 0.6 * flat); }
export function heightAt(s, u) {
  if (PLAN) return PLAN(s, u);
  if (voidK(s, 60)) { // a deep canyon between rock walls; the plateau keeps the sea far away on both sides
    const h0 = heightAt0(s, u), a = Math.abs(u), e = sstep(VA - 30, VA + 4, s) * sstep(VB + 30, VB - 4, s), w = sstep(VA - 60, VA - 10, s) * sstep(VB + 60, VB + 10, s), n = fbm(s * 0.02, u * 0.05);
    const top = VOID_TOP + 2 + 10 * n * sstep(60, 90, a), wall = lerp(4 + 6 * n, top, sstep(38, 58, a) + 0.08 * Math.sin(s * 0.05 + u));
    return lerp(lerp(h0, top, w * (1 - sstep(140, 210, a)) * sstep(14, 30, a)), wall, e * (1 - sstep(56, 60, a))); }
  const ck = chasmK(s, 4), h0 = heightAt0(s, u); const z = balzoDi(s, 13); if (z && z.tipo === 'ninfee') return lagoNin(s, u, h0, z); if (!ck && !(z && SULMARE[z.tipo])) return h0;
  if (z && SULMARE[z.tipo]) { const a = sstep(11, 24, Math.abs(u)), q = 7 * a * vnoise(u * 0.06, z.a), q2 = 7 * a * vnoise(u * 0.06, z.b); return lerp(h0, -3.4, sstep(z.a - 5 + Math.min(0, q), z.a - 1 + Math.min(0, q), s) * sstep(z.b + 5 + Math.max(0, q2), z.b + 1 + Math.max(0, q2), s)); } // among the clouds there is only the sea, far below
  return lerp(h0, roadY(s) - (z ? GIU[z.tipo] || 15 : 26), ck * sstep(46, 30, Math.abs(u)));
}
// Gran Tour: the ground is that of the landscape the stretch belongs to; where two of them meet, a bit of both
function heightAt0(s, u) { if (!GIRO) return heightAt1(s, u); const { a, b, w } = tourMix(s), o = THEME; THEME = a; let h = heightAt1(s, u); if (w > 0) { THEME = b; h = Math.abs(u) < 15.6 ? h : lerp(a === 'citta' ? -0.5 : h, heightAt1(s, u), w); } THEME = o; return s < 1300 ? faroY(s, u, h) : alberoY(s, u, h); }
export function groundMix(s, u) { if (!GIRO) return heightAt(s, u); const { a, b, w } = tourMix(s); if (a !== 'citta' || !w) return heightAt(s, u); const o = THEME; THEME = b; const h = heightAt1(s, u); THEME = o; return lerp(-0.5, h, w) - (Math.abs(u) < 15.6 ? 0.25 : 0); }
// the Origini course: the metre where each age begins (vita.js), and the age at a metre
export const ERE_S = [0, 620, 1500, 1880, 2540, 3170, 3610, 4130], LAB = [3170, 3610], MARE = [1900, 2525], eraDi = s => { let i = 0; while (i < 7 && s >= ERE_S[i + 1]) i++; return i; };
// from one age to the next light, ground and road change little by little: half the length of each passage, in metres (the two of the laboratory are short: a portal hides them; those of the cell are not long either: its skin stands between one light and the other). q: a part of that length. Answers [age, how far into it]
const PASSA = [0, 125, 60, 42, 120, 18, 18, 110]; export const passaggio = (s, q = 1) => { for (let i = 7; i; i--) if (s >= ERE_S[i] - PASSA[i] * q) return [i, sstep(ERE_S[i] - PASSA[i] * q, ERE_S[i] + PASSA[i] * q, s)]; return [0, 1]; };
// inside the cell (cellula.js): where its skin begins and ends, where the nucleus does; how much we are in the nucleus
export const CELLA = [1500, 1876], NUCLEO = [1642, 1846], nucleoK = s => sstep(NUCLEO[0] - 20, NUCLEO[0] + 14, s) * sstep(NUCLEO[1] + 14, NUCLEO[1] - 10, s);
export const calmaK = s => { let d = 1e9; for (let i = 1; i < 8; i++) d = Math.min(d, Math.abs(s - ERE_S[i])); return sstep(10, 85, d); }; // around each passage the land is almost empty: a breath between two scenes
export const albaK = s => sstep(4140, 4290, s) * sstep(4745, 4575, s); // the dawn behind Eve and Adam (eden.js); then the sun is up
export const lucePasso = s => { const [i, w] = passaggio(s); const n = nucleoK(s); return w > 0 && w < 1 || n > 0 && n < 1 || s > 4135 && s < 4750 ? Math.floor(s / 4) : -i - 1 - (n ? 0.5 : 0); }; // when this number changes the light has to be set again
export const CHITARRA = { s: 1236, l: 232, capo: 28.5, ponte: 193.5, buca: 160, rb: 12.5, alta: 10.6 }, suChitarra = (s, m = 0) => THEME === 'jazz' && !GIRO && s > CHITARRA.s - m && s < CHITARRA.s + CHITARRA.l + m; // the giant guitar that takes the place of the road on the Jazz course: where it begins, how long it is, then (from its own beginning) the nut, the bridge, the centre and the radius of the hole; how thick the body is
export const valleK = s => suChitarra(s, 10) ? sstep(CHITARRA.s - 2, CHITARRA.s + 10, s) * sstep(CHITARRA.s + CHITARRA.l - 2, CHITARRA.s + CHITARRA.l - 14, s) : 0; // it lies in a small valley
export const BALLO = { s: 3770, u: 30.2, k: 1.35 }; // the dance floor over the canyon, on the last climb of the Jazz course
// Origini: a track dug into the mud. On each side the road falls into a ditch (bottom at u = 14.2), then a steep bank climbs to the land, which lies
// about two metres higher; the sea, the laboratory and the finish have none. BURR: the ravine, crossed on the back of a dinosaur standing in it.
export const BURR = [2856, 2920], FONDO = 27, BORDO_T = 18.4;
export const fossoK = s => sstep(18, 60, s) * (1 - sstep(MARE[0] - 60, MARE[0] - 8, s) * sstep(MARE[1] + 52, MARE[1] + 4, s)) * (1 - sstep(LAB[0] - 62, LAB[0] - 22, s) * sstep(LAB[1] + 62, LAB[1] + 22, s)) * sstep(4775, 4735, s);
export const burroneK = (s, u = 0) => { if (THEME !== 'vita' || s < BURR[0] - 16 || s > BURR[1] + 16) return 0; const a = sstep(11, 20, Math.abs(u)), r0 = BURR[0] - a * (5 + 7 * vnoise(u * 0.07, 3)), r1 = BURR[1] + a * (5 + 7 * vnoise(u * 0.07, 8)); return sstep(r0, r0 + 3.9, s) * sstep(r1, r1 - 3.9, s); };
// the back of the dinosaur across the road: the same curve as in art/blender/dinosauri.py
const dorso = (s, u) => { const t = clamp((s - BURR[0]) / 64, 0, 1), b = Math.sin(Math.PI * t), w = 10.7 + 2.3 * Math.pow(b, 0.7), h = 7.4 + 6.2 * Math.pow(b, 0.8); return h / 2 * (Math.cbrt(Math.max(0, 1 - Math.pow(Math.abs(u) / w, 3))) - 1); };
export const sulPonte = s => THEME === 'vita' && s > BURR[0] - 1 && s < BURR[1] + 1;
function vitaY(s, u, ry) {
  const a = Math.abs(u); if (a < 10.9) return ry - 0.1 - FONDO * burroneK(s, u);
  const f = fossoK(s), lava = sstep(ERE_S[1] + 10, ERE_S[1] - 70, s), n1 = vnoise(s * 0.16, u > 0 ? 3 : 9), n2 = vnoise(s * 0.41, u * 0.5 + 20), alto = lerp(1.9 + 0.55 * n1 + 0.5 * vnoise(s * 0.021, u > 0 ? 31 : 47), 0.7 + 0.4 * n1, lava), giu = lerp(1.15 + 0.22 * n1, 0.34, lava);
  const riva = (-0.1 - giu * sstep(11.2, 13.7 + 0.3 * n1, a) + (giu + alto) * sstep(14.7 + 0.35 * n2, 17.6 + 0.5 * n1, a) + 0.13 * n2 * sstep(13, 15.5, a)) * f - 0.1 * (1 - f); // the ditch and its bank
  let y = lerp(ry + riva, lerp(6.5 + 4.5 * vnoise(s * 0.011 + 3, u * 0.011), ry + 27 + 9 * vnoise(s * 0.017 + 7, u * 0.02), sstep(4100, 4260, s)), sstep(50, 180, a)) + sstep(19, 36, a) * (1.5 * vnoise(s * 0.05 + 9, u * 0.05) + vnoise(s * 0.013, u * 0.02));
  const b = sstep(LAB[0] - 30, LAB[0] - 6, s) * sstep(LAB[1] + 30, LAB[1] + 6, s); if (b > 0) y = lerp(y, ry - 0.1, b * sstep(58, 27, a));
  if (lava > 0) y = lerp(y, ry - 4.6, lava * sstep(-0.25, 0.05, vnoise(s * 0.02 + 5, u * 0.03)) * sstep(29, 40, a) * sstep(98, 82, a)); // on the young Earth, far from the road, hollows where a lake of lava has gone cold; then gentle hills
  const k = burroneK(s, u); return k ? lerp(y, ry - FONDO + 1.6 * vnoise(s * 0.09, u * 0.05) + 5 * sstep(70, 130, a), k) : y;
}
// the giant bottle near the end of the Island (bottiglia.js): where it begins on the road, then metres from there to its shoulder, its neck, its mouth
export const BOTT = { da: 4086, spalla: 96, collo: 130, bocca: 164 }, inBottiglia = (s, m = 0) => THEME === 'isola' && !GIRO && s > BOTT.da - m && s < BOTT.da + BOTT.bocca + m;
// the sandcastle of the Island (castello.js), in metres from its start: the blade of the spade, where it throws, where it turns, the wall at the end; and how wide the way through it is
export const CAST = { da: 2594, lama: 92, lancio: 106, perno: 114, muro: 151, fine: 176 }, inCastello = (s, m = 0) => THEME === 'isola' && !GIRO && s > CAST.da - m && s < CAST.da + CAST.fine + m;
export const castB = z => lerp(lerp(lerp(15, 12.2, sstep(4, 20, z)), 7.8, sstep(62, 88, z) * sstep(126, 112, z)), 15, sstep(150, 162, z));
// the station of the underground (metropolitana.js): where the front is, where the hall ends, where the tube of the stairs ends
// the cave of the glow-worms (lucciole.js): the rock [a, b] the road goes through, how far from its middle the rock reaches
export const MUL = { campo: 2234, da: 2436, a: 2540 }, inMulino = (s, m = 0) => THEME === 'faro' && !GIRO && s > MUL.da - m && s < MUL.a + m, nelCampo = (s, u, m = 0) => THEME === 'faro' && !GIRO && s > MUL.campo - m && s < MUL.da + 16 + m && u > -75 - m && u < 28 + m && Math.abs(u) > 15.9; // Faro: the windmill the road goes through and its fields of millet (mulino.js)
export const LUCC = { a: 1692, b: 1850, largo: 40 }, inLucc = (s, m = 0) => THEME === 'isola' && !GIRO && s > LUCC.a - m && s < LUCC.b + m, nellaRoccia = (s, u, m = 0) => inLucc(s, 7 + m) && Math.abs(u) < LUCC.largo + m;
export const STAZ = { da: 392, sala: 500, fine: 608 }, inStazione = (s, m = 0) => THEME === 'citta' && !GIRO && s > STAZ.da - m && s < STAZ.fine + m;
// the river of the city and its drawbridge (ponte.js). a, b: the hinges of the two leaves; mezzo: half the width of the river, that crosses the road at right angles; on the left, after 'piega' metres,
// it turns with radius R and runs straight again for l3 metres; on the right it is straight for 'su' metres
export const PONTE = { a: 1944, b: 2024, mezzo: 40, piega: 30, R: 130, su: 330, l3: 215 }, inPonte = (s, m = 0) => THEME === 'citta' && !GIRO && s > PONTE.a - m && s < PONTE.b + m;
let FI = null; export const fiume = () => FI ||= (() => { const p = {}; pathAt((PONTE.a + PONTE.b) / 2, p); const n = [Math.sin(p.h), Math.cos(p.h)], d = [-n[1], n[0]]; return { x: p.x, z: p.z, h: p.h, n, d, q: [p.x - d[0] * PONTE.piega + n[0] * PONTE.R, p.z - d[1] * PONTE.piega + n[1] * PONTE.R] }; })();
// how far a point of the map is from the water (less than nothing: in it)
export function fiumeD(x, z) { if (GIRO || THEME !== 'citta') return 1e4; const F = fiume(), P = PONTE, X = x - F.q[0], Z = z - F.q[1], a = -(X * F.n[0] + Z * F.n[1]), b = -(X * F.d[0] + Z * F.d[1]); return b < 0 ? Math.max(Math.abs(P.R - a) - P.mezzo, -b - P.piega - P.su) : a > 0 ? Math.abs(P.R - Math.hypot(a, b)) - P.mezzo : Math.max(Math.abs(P.R - b) - P.mezzo, -a - P.l3); }
// the point of the map t metres along the river (0: under the bridge, more: to the right of the road) and c metres across it (more: beyond the bridge)
export function fiumeP(t, c, out = {}) { const F = fiume(), P = PONTE, k = (-P.piega - t) / P.R; let a, b; if (k <= 0) { a = P.R - c; b = -t - P.piega; } else if (k < Math.PI / 2) { a = Math.cos(k) * (P.R - c); b = Math.sin(k) * (P.R - c); } else { a = -(k - Math.PI / 2) * P.R; b = P.R - c; } out.x = F.q[0] - F.n[0] * a - F.d[0] * b; out.z = F.q[1] - F.n[1] * a - F.d[1] * b; return out; }
// how far from the middle a kart can go: up to the ditch, up to the stalls of the market of Rome, and between the plates on the back of the dinosaur
// the villa (villa.js): how wide the way is in each room, how high its floor lies: [from metre, half width, floor]
const VIE = [[-1e3, 11, 76], [176, 13.4, 80], [492, 9, 80], [716, 8.3, 80], [1012, 9, 80], [1064, 10, 80], [1572, 7.6, 40], [1776, 11, 8], [2034, 7.6, 8], [2600, 12, 80], [2794, 9.2, 80], [3240, 10.4, 186], [3700, 11, 80], [3990, 14.4, 80]], viaV = (s, k) => { let i = VIE.length - 1; while (i && s < VIE[i][0]) i--; const a = VIE[i], b = VIE[i + 1]; return b ? lerp(a[k], b[k], sstep(b[0] - 16, b[0], s)) : a[k]; };
export const bordo = s => THEME === 'villa' ? viaV(s, 1) : THEME === 'arena' || THEME === 'sala' || THEME === 'artico' ? 12.5 : inBottiglia(s) ? lerp(13.6, 5.2, sstep(BOTT.da + BOTT.spalla, BOTT.da + BOTT.collo, s)) : inCastello(s) ? castB(s - CAST.da) : inStazione(s) ? lerp(11, 8.9, sstep(STAZ.sala - 34, STAZ.sala - 4, s)) : inLucc(s, -8) ? 12.4 : inMulino(s, -1) ? 13.1 : inPonte(s, 14) ? lerp(13.2, 10.9, sstep(PONTE.a, PONTE.a + 24, s) * sstep(PONTE.b, PONTE.b - 24, s)) : THEME === 'jazz' && !GIRO ? 11.9 : THEME === 'roma' && !GIRO ? inStairs(s, 2) ? 10.2 : 10.75 : THEME === 'dolci' && !GIRO && s > DOLCI.casa[0] - 5 && s < DOLCI.forno[1] ? 13.2 : THEME !== 'vita' ? 99 : lerp(lerp(99, 13.4, fossoK(s)), 8.2, sstep(BURR[0] - 46, BURR[0] - 6, s) * sstep(BURR[1] + 26, BURR[1] + 2, s));
// ---- the volcano ----
// a sharp ridge made of noise, for the mountains (paesaggi.js) and for the side of the volcano
export const crinale = (x, y, o = 5) => { let v = 0, a = 0.5, w = 1; for (let i = 0; i < o; i++) { const n = 1 - Math.abs(vnoise(x + i * 13.7, y + i * 7.1)); const q = n * n * w; v += q * a; w = clamp(q * 1.6, 0, 1); x *= 2.07; y *= 2.07; a *= 0.5; } return v; };
export const largoCono = () => TB && TB.porta ? 1.4 : 1.2, GIRO_CONO = 2.6; // how much wider than its drawing the great cone stands on the map, and how it is turned
// the height of its side at a point of the map: the same shape paesaggi.js draws, read backwards
export function conoY(x, z) { const c = TB.cono, S = largoCono(), dx = x - c[0], dz = z - c[1], co = Math.cos(GIRO_CONO), si = Math.sin(GIRO_CONO), a = Math.atan2(co * dx - si * dz, -(si * dx + co * dz)), q = Math.hypot(dx, dz) / S / 620, ca = Math.cos(a), sa = Math.sin(a), gl = crinale(ca * 3.2 + 9, sa * 3.2, 4) - 0.5, A = 0.12 * vnoise(ca * 1.4, sa * 1.4); let r = q;
  for (let i = 0; i < 4; i++) r = (q / (1 + A * r + gl * 0.08) - 0.045) / 0.96; const rr = r * 0.96 + 0.045; return rr >= 1 ? -6 : 430 * (Math.pow(Math.max(0, 1 - rr), 2.15) * 1.09 + gl * 0.13 * sstep(0, 0.25, r) * (1 - r) * (1 - r)) - 6; }
// black ground with pools: the lava lies level at lavaY and shows wherever the ground dips under it
function neraY(s, a, ry, n) { const bed = ry - 0.7 + 1.5 * vnoise(s * 0.045, a * 0.06 + 4) + 0.7 * vnoise(s * 0.13, a * 0.16), hill = sstep(66, 96, a) * (9 + 9 * vnoise(s * 0.012 + 80, a * 0.02) + 7 * Math.pow(1 - Math.abs(vnoise(s * 0.03, a * 0.04)), 3)); const or = GIRO ? 122 : 108 + 17 * vnoise(s * 0.019, 3.3) + 7 * vnoise(s * 0.085, 8.1); /* its outer side, seen from the sea: gullies, not a smooth wall */ return lerp(lerp(ry - 0.12, bed, sstep(17, 23, a)) + hill, -2, sstep(or, 140, a)); }
// the crater that has gone to sleep: a lake of emerald water, and the road goes through it (terranera.js). Where the near shore runs and where the far one (metre, how far from the middle of the road): on the right, then on the left
export const SMERALDO = { da: 856, a: 1114, y: 57.6 }, RIVE = [[[894, 50], [903, 41], [914, 33], [928, 26], [942, 21.5], [956, 19], [970, 18.4], [1000, 18], [1040, 18.4], [1066, 18.8], [1084, 20.5], [1098, 26]], [[894, 50], [902, 60], [914, 69], [926, 75], [940, 84], [956, 91], [970, 96], [982, 101.5], [993, 103], [1008, 102], [1020, 98], [1032, 90], [1046, 82], [1060, 72.5], [1074, 60.5], [1087, 44], [1095, 32], [1098, 26]],
  [[960, 30], [969, 21], [984, 18.4], [1015, 18.2], [1050, 18.2], [1080, 19.4], [1096, 25]], [[960, 30], [969, 47], [992, 58], [1018, 60], [1040, 59], [1062, 54], [1081, 45], [1092, 33], [1096, 25]]];
const lungoRiva = (T, s) => { if (s <= T[0][0]) return T[0][1]; for (let i = 1; i < T.length; i++) if (s < T[i][0]) { const [a, x] = T[i - 1], [b, y] = T[i]; return lerp(x, y, (s - a) / (b - a)); } return T[T.length - 1][1]; };
export function smeraldoQ(s, u) { const d = u < 0 ? 0 : 2, a = Math.abs(u), V = RIVE[d], w = 2.0 * (vnoise(s * 0.085 + d * 20, a * 0.05) - 0.5); return Math.min(a - lungoRiva(V, s) + w, lungoRiva(RIVE[d + 1], s) - a - w, s - V[0][0], V[V.length - 1][0] - s); } // how far inside the water: metres, negative on land
function smeraldoY(s, u, y, ry) { const d = u < 0 ? 0 : 2, a = Math.abs(u), q = smeraldoQ(s, u), L = SMERALDO.y, n = lungoRiva(RIVE[d], s), f = lungoRiva(RIVE[d + 1], s), t = clamp((a - 15.6) / Math.max(1, Math.min(a - 15.6, n - 15.6) - Math.min(0, q)), 0, 1), giu = 0.8 * Math.max(0, 888 - s, a - f - 15); // (outside, its flank goes down as loose ash does)
  const h = q >= 0 ? L - Math.min(3, 0.3 * q) : a < n ? lerp(ry - 0.12, L, 1 - Math.pow(1 - t, 1 + 0.9 * sstep(975, 945, s))) + (0.55 * sstep(976, 956, s) + 0.35 * (vnoise(s * 0.21, a * 0.3) - 0.4)) * Math.sin(Math.PI * t) - giu * sstep(0, 0.4, t) : L + Math.min(1.6, -0.3 * q) - giu;
  return lerp(y, h, (d ? sstep(944, 960, s) : sstep(858, 874, s)) * sstep(1114, 1101, s) * sstep(139, 120, a)); }
function vulcanoY(s, u, ry, n) { const K = u < 0 ? lavaK(s) : 0; if (Math.abs(u) < 15.6) return ry - 0.1; const y = K <= 0 ? beachY(s, u, ry, n) : lerp(beachY(s, u, ry, n), neraY(s, -u, ry, n), K); const q = GIRO && s > 2088 && s < 2452 ? lerp(y, ry - 0.4 + 0.7 * n * sstep(20, 30, Math.abs(u)), altoBas(s, u)) : !GIRO && s > 2196 && s < 3034 ? lerp(y, ry - 0.4 + 0.7 * n * sstep(20, 30, Math.abs(u)), golaN(s, u)) : !GIRO && s > 1562 && s < 1806 ? lerp(y, paeseY(s, u, ry, n), paeseN(s, u)) : !GIRO && s > 1918 && s < 2100 ? lerp(y, ficoY(s, u, ry, n), ficoN(s, u)) : y; if (!GIRO && s > SMERALDO.da && s < SMERALDO.a && (u < 0 || s > 944)) return smeraldoY(s, u, q, ry); return !GIRO && u < 0 && s > 2952 && s < 3212 ? Math.min(q, lerp(ry - 0.5, q, sstep(54, 64, -u))) : q; } // (the old village: the ground keeps under the flow that has set there, terranera.js)
// the last stretch: the ridge runs into the mountain between two walls that grow, with a river of lava along each of them, up to the gate.
// Inside: the gallery, then a causeway over the lake of lava and the island of the nest
export const GOLA = 3560, CUORE = { is: 4398, iu: 7, ir: 52, giu: 13, asfalto: 4428, rampa: 4143, da: 4157, a: 4262 }, _cv = new THREE.Vector3();
export const golaK = s => sstep(3700, 3840, s), lagoLava = () => leggi(TB.Y, CUORE.is) - CUORE.giu;
function golaY(s, u, ry, n) { const a = Math.abs(u); if (s >= TB.porta && (a < 40 || s > TB.porta + 1)) return dentroY(s, u, a, ry); /* (the last row of the ground outside belongs to the side of the mountain) */ if (a < 15.6) return ry - 0.1;
  const k = golaK(s), nera = neraY(s, u < 0 ? a : a + 50, ry, n); let y = u < 0 ? nera : k >= 1 ? nera : lerp(beachY(s, u, ry, n), nera, k); y = lerp(y, ry - 2 + 0.7 * vnoise(s * 0.06, u * 0.1), sstep(3820, 3890, s) * sstep(16.4, 19.5, a));
  worldAt(s, u, _cv); const m = conoY(_cv.x, _cv.z), v = sstep(3790, 3975, s), g = lerp(56, 30, v) + 3.5 * vnoise(s * 0.045, u > 0 ? 3 : 9); return Math.max(y, lerp(Math.min(y, m), m, sstep(g, g + lerp(30, 9, v), a + 1.6 * vnoise(s * 0.2, u * 0.12)))); }
// between the gallery and the landing the road is missing: the kart flies over the lake
export const vuoto = s => THEME === 'arena' ? s % LA > ORLO && s % LA < ATTERRA /* down from the top of the cake: arena_via.js */ : THEME === 'villa' ? !GIRO && !!TB && !!TB.dirupo && s > TB.dirupo[0] && s < TB.dirupo[1] /* from the attic down into the ball room, under a sheet */ : THEME === 'vulcano' ? !GIRO && !!TB && !!TB.porta && s > CUORE.da && s < CUORE.a : THEME === 'costa' && !GIRO && !!TB && !!TB.dirupo && s > TB.dirupo[0] && s < TB.dirupo[1]; // and off the cliff of the coast
function dentroY(s, u, a, ry) { if (s > CUORE.da && s < CUORE.a) return lagoLava(); if (s < TB.sala) return ry - 0.1 + 1.6 * Math.max(0, a - 15.6); const d = Math.hypot(s - CUORE.is, u - CUORE.iu); if (a < 15.6 && s < CUORE.is || d < CUORE.ir - 3) return ry - 0.1; return lerp(ry - 0.1, lagoLava(), sstep(CUORE.ir - 3, CUORE.ir + 1, d)); }
function heightAt1(s, u) {
  const ry = roadY(s), n = fbm(s * 0.012, u * 0.03);
  if (THEME === 'vita') return vitaY(s, u, ry);
  if (THEME === 'arena') return ry + 0.02; // the town has its own ground
  if (THEME === 'sala' || THEME === 'artico') return ry - 200; // (inside a cup of chocolate there is no ground: vassoio.js)
  if (THEME === 'capovolta') return ry - 0.1; // (a level town: capovolta.js)
  if (THEME === 'villa') return Math.abs(u) < viaV(s, 1) + 1.4 || s > 4000 ? ry - 0.1 : Math.min(ry - 0.1, viaV(s, 2)); // over the edge of the table there is the floor
  if (THEME === 'dolci') return dolciY(s, u, ry, n);
  if (THEME === 'libro') { const a = Math.abs(u); if (a < 15.6) return ry - 0.1; const pk = u > 0 ? padD(s) : 0, k = sstep(44, 78, a + 5 * n), h = (1 - pk) * k * (7 + 17 * vnoise(s * 0.009 + (u > 0 ? 7 : 60), a * 0.013) + 2.5 * n); return lerp(ry - 0.1 + h, 1.7, u > 0 ? sstep(92, 111, a) : sstep(106, 138, a)); } // a flat page, hills of cut paper, then the edge of the sheets down to the desk
  if (THEME === 'jazz') { const a = Math.abs(u), vl = valleK(s), P = TB && TB.parata, k = P ? sstep(P[0] - 75, P[0] - 45, s) * sstep(P[1] + 65, P[1] + 35, s) : 0; if (a < 15.6) return ry - 0.1 - vl * (CHITARRA.alta - 0.25); const y = lerp(lerp(ry + 0.05, 2, sstep(62, 170, a)), Math.max(1, ry - 19), k * sstep(16, 25, a)) - vl * ((CHITARRA.alta - 0.25) * sstep(190, 104, a) - 2.4 * vnoise(s * 0.03, u * 0.03) * sstep(46, 74, a)), q = u > 0 ? sstep(BALLO.s - 80, BALLO.s - 38, s) * sstep(BALLO.s + 72, BALLO.s + 34, s) * sstep(17, 23, a) : 0; return q ? lerp(y, Math.max(1, ry - 39 + 5 * vnoise(s * 0.05, a * 0.06)), q) : y; } // streets that climb with the road; under the bridge of the parade the ground falls away
  if (THEME === 'citta') return Math.abs(u) < 15.6 || (u > 0 && u < 48 && padK(s)) ? ry - 0.1 : 0;
  if (THEME === 'neve') { const a = Math.abs(u); if (a < 15.6) return ry - 0.1; const pk = u > 0 ? padD(s) : 0, far = u > 0 ? sstep(112, 96, a) : sstep(140, 122, a), bank = ry - 0.05 + 0.75 * sstep(15.6, 18.5, a) + n * 0.7 * sstep(17, 26, a), hill = (1 - pk) * far * sstep(26, 84, a) * (11 + 17 * vnoise(s * 0.008 + (u > 0 ? 7 : 60), a * 0.014) + 4 * n); // soft snow banks, then hills
    const conca = concaK(s), su = conca * 7.0 * sstep(30, 17.5, a) + (GIRO ? 0 : tra(s, GROTTA.a + 4, GROTTA.b - 4, 10)) * (19 + 3 * n) * sstep(18.5, 25, a) * sstep(78, 46, a), lg = GIRO ? 0 : sstep(1.07, 0.96, lagoE(s, u)), giu = y => lg ? lerp(y, ry - 0.55, lg) : y;
    if (!MB) return giu(lerp(bank, 2, sstep(80, 112, a)) + hill + su);
    worldAt(s, u, wM); const b = monteY(wM.x, wM.z), r = giu(lerp(bank, b, sstep(pk ? 74 : 22, pk ? 112 : 96, a)) + hill * sstep(-15, 1, b - ry) - 11 * (1 - far) + su); return u < -17 && s > PINGUI.da && s < PINGUI.a && !GIRO ? pinguY(s, u, r) : r; } // downhill the view opens onto the valley and the road below
  if (THEME === 'vulcano') return !GIRO && s > GOLA && TB && TB.porta ? golaY(s, u, ry, n) : vulcanoY(s, u, ry, n);
  if (THEME === 'costa') return costaY(s, u, ry, n);
  if (nellaRoccia(s, u, -5)) return Math.min(ry - 0.1 - (1.2 + 2.2 * sstep(12, 17, Math.abs(u))) * sstep(LUCC.a + 3, LUCC.a + 9, s) * sstep(LUCC.b - 1, LUCC.b - 7, s), beachY(s, u, ry, n));
  if (THEME === 'isola') { const k = giunglaK(s), tk = termeK(s); if (tk) return lerp(beachY(s, u, ry, n), termeY(s, u, ry, beachY(s, u, ry, n)), tk); return k <= 0 ? beachY(s, u, ry, n) : k >= 1 ? giuY(s, u, ry, n) : lerp(beachY(s, u, ry, n), giuY(s, u, ry, n), k); }
  if (THEME === 'faro') { const a = Math.abs(u); if (a < 15.6 || a < 23 && inMulino(s, 3)) return ry - 0.1 - (a < 15.6 ? 0 : 0.5);
    if (u > 0) { const sh = shoreU(s, 1), c0 = lerp(sh - 17 - 0.34 * alto(s), 50, nestK(s)) + 1.5 * vnoise(s * 0.05, 8), k = sstep(c0, c0 + 8 + 0.4 * alto(s), a), y = lerp(ry - 0.12 + 0.5 * sstep(16, 20, a) * (1 - nestK(s)) + n * 0.25, 0.9 + 0.8 * vnoise(s * 0.11, a * 0.14), k); return a > sh - 4 ? lerp(y, -3.4, sstep(sh - 4, sh + 14, a)) : y; } // a green edge, then the cliff and the rocks
    return lerp(ry - 0.1 + sstep(17, 62, a) * (4.5 + 6.5 * vnoise(s * 0.009, a * 0.013 + 3)) + sstep(60, 105, a) * (7 + 6 * vnoise(s * 0.007 + 9, 2)) + n * 0.5 * sstep(17, 24, a), -2, sstep(120, 140, a)); }
  if (THEME === 'deserto') { const a = Math.abs(u); if (a < 15.6) return ry - 0.1 - (GIRO ? 0 : gorgoY(s, u)); if (GIRO) return desertoY(s, u, a, ry, n); const [k, y] = pianaD(s, u, a, ry); return k >= 1 ? y : k > 0 ? lerp(desertoY(s, u, a, ry, n), y, k) : desertoY(s, u, a, ry, n); }
  if (THEME === 'roma') { s = rw(s); const a = Math.abs(u), tk = tiberK(s); if (a <= ROAD_HW + 0.5 && !tk) return ry - 0.1; const k = sstep(110, 210, a);
    const sb = sstep(ROMA_L - 200, ROMA_L, s), s2 = s - ROMA_L; // the noise blends into the start of the lap, so the loop has no seam
    const nr = lerp(fbm(s * 0.012, u * 0.03), fbm(s2 * 0.012, u * 0.03), sb), far = lerp(fbm(s * 0.004, u * 0.006 + 5), fbm(s2 * 0.004, u * 0.006 + 5), sb);
    return lerp(ry - 0.12 + nr * 0.12, 19.6 + 5 * Math.max(0, far) * sstep(180, 240, a), k) - 11 * tk; }
  if (u >= 0) {
    if (u <= 5.0 + RD) return ry - 0.1;
    if (u < 10 + RD) return ry - 0.12 - (u - 5 - RD) * 0.035 + n * 0.08;
    const bw = beachW(s);
    if (u < bw) return lerp(ry - 0.35, 0.4 + 0.5 * sstep(bw, 10 + RD, u), sstep(10 + RD, 10 + RD + (bw - 10 - RD) * 0.55, u)) + n * 0.22 + 0.06 * Math.sin(u * 0.9 + s * 0.05); // cliff (when the road is high), then a flat sandy beach
    return 0.4 - (u - bw) / (112 - bw) * 4.6 + n * 0.3;
  }
  const a = -u;
  if (a <= 5.0 + RD) return ry - 0.1;
  const dk = duneK(s); if (dk > 0) { const dune = ry - 0.2 + (a - 5 - RD) * 0.04 + 3.2 * Math.pow(Math.abs(Math.sin(s * 0.045 + a * 0.06 + n)), 1.6) * sstep(12, 26, a) + n * 0.4;
    const rest = heightAt0Land(s, a, ry, n); return lerp(rest, lerp(dune, rest, sstep(55, 125, a)), dk); }
  return heightAt0Land(s, a, ry, n); }
function heightAt0Land(s, a, ry, n) {
  if (a < 12 + RD) return ry - 0.08 + (a - 5 - RD) * 0.05 + n * 0.2;
  const H = 24 + 46 * (0.5 + 0.5 * Math.sin(s * 0.0029 + 0.8)) + 16 * fbm(s * 0.006, 3.1);
  const k = (a - 12 - RD) / 128;
  const ridge = 1 - Math.abs(vnoise(s * 0.02, a * 0.025));
  return ry + 0.3 + Math.pow(k, 1.3) * H + n * (0.8 + 9 * k) + ridge * ridge * 7 * k;
}
// the half-pipe of the city (acquario.js): from a to b the edges of the road curl up; between da and al it runs through a glass tank full of water, a hundred metres tall.
// piano: how far from the middle it is level; R: how round the walls are; max: how high up a kart can go
export const TUBO = { a: 3320, b: 3692, da: 3404, al: 3652, piano: 5.2, R: 9.6, max: 13.3, largo: 62 };
// the Snow course (ghiaccio.js): the frozen lake, the run of ice (a half-pipe like the glass one of the City), the cave in the glacier, the ski jump
export const GELATO = { a: 354, b: 486, s: 420, L: 74, U: 58 }, BOB = { a: 2984, b: 3492 }, GROTTA = { a: 3796, b: 3916 }, SCI = { L: 26, H: 3.5 };
export const SCIV = { a: 1577, b: 1784, piano: 4, k: 0.115 }; // the slide from the kitchen down to the cellar (villa): its boards curve up at the sides, and so does the road
export const concaK = s => GIRO ? 0 : THEME === 'villa' ? s > SCIV.a && s < SCIV.b ? sstep(SCIV.a, SCIV.a + 8, s) * sstep(SCIV.b, SCIV.b - 8, s) : 0 : THEME === 'citta' ? s > TUBO.a && s < TUBO.b ? sstep(TUBO.a, TUBO.a + 48, s) * sstep(TUBO.b, TUBO.b - 38, s) : 0 : THEME === 'neve' && s > BOB.a && s < BOB.b ? sstep(BOB.a, BOB.a + 46, s) * sstep(BOB.b, BOB.b - 46, s) : 0;
export const lagoE = (s, u) => { const x = (s - GELATO.s) / GELATO.L, y = u / GELATO.U; return Math.pow(x * x * x * x + y * y * y * y, 0.25) * (1 + 0.05 * Math.sin(u * 0.11 + 1) + 0.04 * Math.sin(s * 0.13 + u * 0.05)); }; // under 1: on the ice
export const geloK = s => THEME !== 'neve' || GIRO ? 0 : Math.max(tra(s, GELATO.a, GELATO.b, 6), 0.85 * sstep(BOB.a, BOB.a + 30, s) * sstep(BOB.b, BOB.b - 30, s), 0.75 * tra(s, GROTTA.a, GROTTA.b, 8)); // how slippery the road is
// The glacier of the penguins: straight ahead of the climb with the snowballs, where the road bends away to the left. It has axes of its own: x metres to the right of the straight, z metres beyond its end.
export const PINGUI = { s: 1602, giu: 0.1, alto: 16, da: 1604, a: 1740 }; let _pg = null; const _pw = new THREE.Vector3();
export const pinguAssi = () => { if (_pg && _pg.TB === TB) return _pg; const o = worldAt(PINGUI.s, 0), h = pathAt(PINGUI.s - 6, {}).h; return _pg = { TB, x: o.x, z: o.z, h, s: Math.sin(h), c: Math.cos(h), y: roadY(PINGUI.s) - PINGUI.giu }; };
export const pinguXZ = p => { const g = pinguAssi(), dx = p.x - g.x, dz = p.z - g.z; return [-dx * g.c + dz * g.s, dx * g.s + dz * g.c]; }, pinguMondo = (x, z, y = 0, o = new THREE.Vector3()) => { const g = pinguAssi(); return o.set(g.x - x * g.c + z * g.s, g.y + y, g.z + x * g.s + z * g.c); };
export const fronteZ = x => 84 - 0.0277 * Math.max(0, x - 24) ** 2 + 1.6 * Math.sin(x * 0.21) + 0.9 * Math.sin(x * 0.53 + 1), fronteQ = (x, z) => (z - fronteZ(x)) / Math.hypot(1, fronteZ(x + 0.5) - fronteZ(x - 0.5)), fronteH = x => PINGUI.alto * sstep(86, 62, x) * lerp(0.50, 1, sstep(-15, -1, x)); // where its wall of ice stands, how far one is behind it, how high it is
function pinguY(s, u, y) { const a = -u; worldAt(s, u, _pw); const [x, z] = pinguXZ(_pw), q = fronteQ(x, z), L = _pg.y, k = sstep(16.6, 21, a), qa = lerp(2.5, 12, sstep(-13, 6, x)), su = sstep(qa, qa + 4, q) * sstep(70, 34, q) * k; return lerp(lerp(y, Math.max(y, L + fronteH(x) - 0.35), su), L - 1.8, k * sstep(3, 11, z) * sstep(76, 66, x) * sstep(qa + 4, qa, q)); }
export const suPingui = (s, u, m = 0) => { if (s < PINGUI.da - m || s > PINGUI.a + m || u > -15) return false; worldAt(s, u, _pw); const [x, z] = pinguXZ(_pw); return z > 1 && x < 84 && fronteQ(x, z) < 24; }; // over the water or on the glacier: no trees here
export const MAMMUT = [3964, 20]; // frozen straight ahead of the mouth of the cave
export const pienoNeve = (s, u) => { if (THEME !== 'neve' || GIRO) return false; const a = Math.abs(u); return lagoE(s, u) < 1.08 || suPingui(s, u) || s > BOB.a - 8 && s < BOB.b + 8 && a < 25 || s > GROTTA.a - 16 && s < GROTTA.b + 12 && a < 27 || s > 4046 && s < 4293 && a < 28 || s > 2150 && s < 2240 && a < 24 || s > 2528 && s < 2560 && a < 26 || s > 160 && s < 226 && u > 0 && u < 34 || Math.hypot(s - MAMMUT[0], u - MAMMUT[1]) < 17 || s > 1965 && s < 2125 && a < 34 || a < 60 && BAITE.some(([q, v]) => Math.abs(q - s) < 11 && Math.abs(v - u) < 11); };
export const BAITE = [[26, 26], [58, -27], [92, 28], [122, -29], [212, 45], [231, 38], [224, 68], [243, 58], [204, 66], [238, 84], [180, 48], [268, -30], [306, 30], [560, -30], [640, 31], [1160, 32], [1236, -31], [1330, 31], [2052, 44], [2700, 30], [2770, -31], [3560, -31], [3640, 32], [4040, -32], [4130, 31], [4190, -30], [4270, -33]];
export const concaY = (s, u) => { const k = concaK(s); if (!k) return 0; if (THEME === 'villa') { const x = Math.min(5, Math.max(0, Math.abs(u) - SCIV.piano)); return k * (SCIV.k * x * x + 0.10 * Math.min(1, x / 2)); } const x = Math.min(9.3, Math.max(0, Math.abs(u) - TUBO.piano)); return k * (TUBO.R - Math.sqrt(TUBO.R * TUBO.R - x * x)); };
export const nellaVasca = (s, m = 0) => THEME === 'citta' && !GIRO && s > TUBO.da - m && s < TUBO.al + m;
// what lies on the road and is driven over, in the villa: [metre, side, radius, height] (the iron rings of the burners: villa_salti.js)
export const DOSSI = []; const dosso = (s, u) => { let y = 0; for (const [a, b, r, h] of DOSSI) { const d = Math.hypot(s - a, u - b); if (d < r + 1.3) y = Math.max(y, h * sstep(r + 1.3, r - 0.1, d)); } return y; };
export function groundAt(s, u) { if (THEME === 'villa' && DOSSI.length && Math.abs(u) < ROAD_HW && Math.abs(s - DOSSI[0][0]) < 160) return roadY(s) + 0.02 + dosso(s, u); if (concaK(s) > 0 && Math.abs(u) < 14.6) return roadY(s) + 0.02 + concaY(s, u); if (sulPonte(s)) return roadY(s) + 0.03 + (s > BURR[0] && s < BURR[1] ? dorso(s, Math.min(9.4, Math.abs(u))) : 0); return Math.abs(u) < ROAD_HW && !chasmK(s) ? roadY(s) + 0.02 + stairExtra(s) : u > ROAD_HW && ossaQui(s, u) ? roadY(s) + 0.11 : heightAt(s, u); }
