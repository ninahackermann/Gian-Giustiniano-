import * as THREE from 'three';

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
export const isMobile = matchMedia('(hover:none)').matches;
// graphics level from Impostazioni: 'hd' (sharper, more detail, more battery), 'normale', 'risparmio' (lighter, saves battery)
export const GFX = ['hd', 'normale', 'risparmio'].includes(localStorage.getItem('pulli_gfx')) ? localStorage.getItem('pulli_gfx') : 'normale';
export const C = h => new THREE.Color(h);

export const renderer = new THREE.WebGLRenderer({ antialias: GFX !== 'risparmio', powerPreference: GFX === 'risparmio' ? 'low-power' : 'high-performance' });
renderer.setPixelRatio(Math.min(devicePixelRatio, GFX === 'hd' ? (isMobile ? 2.2 : 2.5) : GFX === 'risparmio' ? 1 : isMobile ? 1.5 : 2));
renderer.setSize(innerWidth, innerHeight);
// warm, saturated "kart game" look: filmic curve, then extra colour and a sunny tint
THREE.ShaderChunk.tonemapping_pars_fragment = THREE.ShaderChunk.tonemapping_pars_fragment.replace('vec3 CustomToneMapping( vec3 color ) { return color; }',
  'vec3 CustomToneMapping( vec3 color ) { vec3 c = ACESFilmicToneMapping( color * 1.08 ); float l = dot( c, vec3( 0.2126, 0.7152, 0.0722 ) ); c = max( mix( vec3( l ), c, 1.42 ), 0.0 ); c *= vec3( 1.06, 1.0, 0.92 ); return c; }');
renderer.toneMapping = THREE.CustomToneMapping;
renderer.shadowMap.enabled = GFX !== 'risparmio';
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.prepend(renderer.domElement);
export const scene = new THREE.Scene();
scene.fog = new THREE.FogExp2(0xc4e6f4, 0.0008);
export const camera = new THREE.PerspectiveCamera(62, innerWidth / innerHeight, 0.15, 20000);

// ---------- infinite road path ----------
export const DS = 4;
export const PX = [0], PZ = [0], PH = [0];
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
export const ROMA_L = 3360, RB_A = 25;
export const ROMA_BENDS = [[300, 1.248287, 95], [800, 1.747775, 95], [1200, -1.317834, 95], [1600, 2.150002, 80], [2330, 2.317707, 100], [2760, -1.489624, 95], [3170, 1.626872, 80]];
export const bendLen = i => Math.abs(ROMA_BENDS[i][1]) * ROMA_BENDS[i][2] + RB_A;
const ROMA_WIG = [[470, 592, 0.004], [1925, 2165, 0.0035], [2498, 2745, 0.0035]];
export const rw = s => THEME === 'roma' ? s - Math.floor(s / ROMA_L) * ROMA_L : s;
function romaK(s) { s = rw(s); let k = 0;
  for (const [b, a, r] of ROMA_BENDS) { const len = Math.abs(a) * r + RB_A, x = s - b; if (x < 0 || x > len) continue; k += Math.sign(a) / r * Math.min(1, x / RB_A, (len - x) / RB_A); }
  for (const [w0, w1, A] of ROMA_WIG) if (s > w0 && s < w1) k += A * Math.sin(2 * Math.PI * (s - w0) / (w1 - w0));
  return k; }
// the highways (strade.js): long sweeping bends, an even road, no hills and no gaps
export const isStrada = () => ['citta', 'deserto', 'neve', 'vulcano'].includes(THEME);
const stradaK = s => { const p = { citta: 0, deserto: 2.4, neve: 4.1, vulcano: 1.3 }[THEME]; return sstep(20, 160, s) * (0.0034 * Math.sin(s * 0.0043 + p) + 0.0046 * Math.sin(s * 0.0117 + 1.1 + p) + 0.0032 * Math.sin(s * 0.0205 + p)); };
const stradaY = s => THEME === 'citta' ? 14 + 1.6 * Math.sin(s * 0.0031) + 0.7 * Math.sin(s * 0.0083 + 1) : 8 + 2.4 * Math.sin(s * 0.0032) + 1.1 * Math.sin(s * 0.0077 + 2);
let padS = -1e9; export function setPad(s) { padS = s; } // a level space beside the road for the nest
export const lavaU = (s, u) => 33 + 5 * vnoise(s * 0.007, u > 0 ? 3 : 9); // how far from the road the lava runs
export const padK = (s, m = 0) => s > padS + 14 - m && s < padS + 122 + m;
export const pathK = s => THEME === 'roma' ? romaK(s) : isStrada() ? stradaK(s) : coastK(s);
// underwater stretches: every 2.4 km the road dives under the sea for a while
export let THEME = 'coast'; // 'coast' (the island coast) or 'roma' (Visita Roma)
export function setTheme(t) { if (THEME !== t) { PX.length = PZ.length = PH.length = 1; } THEME = t; } // the road is re-laid for the new course
// Sfida in volo: the road climbs onto a high plateau, then a deep canyon opens between the start and the landing
let VA = 0, VB = 0; export const VOID_TOP = 62;
export function setVoid(a, b) { VA = a; VB = b; }
export const voidK = (s, pad = 0) => VB > VA && s > VA - pad && s < VB + pad ? 1 : 0;
export function voloLift(s) { return VB > VA ? sstep(VA - 420, VA - 140, s) * sstep(VB + 560, VB + 200, s) : 0; }
export function seaDip(s) { if (THEME !== 'coast' || voloLift(s) > 0) return 0; const k = Math.floor((s - 1500) / 2400); if (k < 0) return 0; const d = s - (1500 + k * 2400); return d < 560 ? sstep(0, 140, d) * sstep(560, 420, d) : 0; }
// chasms: a gap in the road to jump, every fifth 160 m chunk (never underwater); the road climbs onto a cliff first
export const CHASM = { off: 60, len: 28 };
export function chasmChunk(ci) { if (THEME !== 'coast') return false; const c = ci * 160 + 74; if (voloLift(c - 400) > 0 || voloLift(c + 400) > 0) return false; return ci > 3 && ci % 15 === 0 && seaDip(c - 300) === 0 && seaDip(c) === 0 && seaDip(c + 300) === 0; }
// a long, gentle climb up to the cliff edge and an equally gentle way down after the gap
function cliffLift(s) { const ci = Math.round((s - 74) / 160); if (!chasmChunk(ci)) return 0; const c = ci * 160 + 74; return sstep(c - 290, c - 40, s) * sstep(c + 290, c + 50, s); }
// rolling coastal hills (long, soft waves the landscape follows), dives under the sea and cliff tops before the chasms
// the coast repeats every 2.4 km: chasm (from the 2nd lap) → glide ramp → a big soft hill → dive under the sea
// real hills: the road climbs a long soft hill and comes down the other side, never next to a jump
// Mario Kart-style relief, every 2.4 km: a short hill after the start, then the HEADLAND: a steep climb (~17°) up to
// ~45 m with a sharp crest (the kart takes off), a long fast descent towards the sea with two kicker bumps, the dive
// under the sea and, back on the beach, a row of sand DUNES to hop over
const bump = (x, c, r) => { const t = (x - c) / r; if (Math.abs(t) >= 1) return 0; const b = 1 - t * t; return b * b; };
export function duneK(s) { if (THEME !== 'coast') return 0; const c = s - Math.floor(s / 2400) * 2400; return sstep(2080, 2120, c) * sstep(2420, 2380, c); }
export function hillY(s) { if (THEME !== 'coast') return 0; const n = Math.floor(s / 2400), c = s - n * 2400;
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
const romaY = s => (s = rw(s), 20) + 12 * ramp(s, 600, 670) - 12 * sstep(1000, 1150, s) + 16 * ramp(s, 1450, 1530) - 16 * ramp(s, 2170, 2260)
  + 3 * bell(s, 2560, 30) + 3 * bell(s, 2655, 30) + 14 * ramp(s, 3760, 3830) - 14 * ramp(s, 3930, 4000);
// up the Cordonata to the Campidoglio, up the Spanish Steps, DOWN the Pincio ramps, up and DOWN the Gianicolo
export const STAIRS = [[600, 670], [1450, 1530], [2170, 2260], [3760, 3830], [3930, 4000]];
export const TIBER = [3412, 3488]; // the river under Ponte Sant'Angelo
// tunnels: a rock gallery on the climb of every headland (coast), a gallery under the Campidoglio (Rome)
export function tunnelsIn(a, b) { if (THEME === 'roma') { const a2 = rw(a), b2 = a2 + (b - a); return [[1005, 1105]].filter(t => t[1] > a2 && t[0] < b2); }
  return []; } // coast: no galleries any more, the road climbs OVER the headland
export const inTunnel = (s, pad = 0) => tunnelsIn(s - pad, s + pad).length > 0;
// turns a colour texture into a matching normal map (bright = high), so cobbles, bricks and rock catch the light
export function normalFrom(tex, k = 2.5) {
  const src = tex.image, w = src.width, h = src.height, d = src.getContext('2d').getImageData(0, 0, w, h).data;
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'), o = g.createImageData(w, h);
  const L = (x, y) => { x = (x + w) % w; y = (y + h) % h; const i = (y * w + x) * 4; return (d[i] + d[i + 1] + d[i + 2]) / 765; };
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const dx = (L(x + 1, y) - L(x - 1, y)) * k, dy = (L(x, y + 1) - L(x, y - 1)) * k, l = Math.hypot(dx, dy, 1), i = (y * w + x) * 4;
    o.data[i] = (-dx / l * 0.5 + 0.5) * 255; o.data[i + 1] = (dy / l * 0.5 + 0.5) * 255; o.data[i + 2] = (1 / l * 0.5 + 0.5) * 255; o.data[i + 3] = 255; }
  g.putImageData(o, 0, 0); const t = new THREE.CanvasTexture(c); t.wrapS = tex.wrapS; t.wrapT = tex.wrapT; t.anisotropy = tex.anisotropy; return t;
}
export const tiberK = s => THEME === 'roma' ? (s = rw(s), sstep(TIBER[0] - 6, TIBER[0] + 8, s) * sstep(TIBER[1] + 6, TIBER[1] - 8, s)) : 0;
export const roadY = s => THEME === 'roma' ? romaY(s) : isStrada() ? stradaY(s) : VB > VA ? lerp(coastY(s), VOID_TOP, voloLift(s)) : coastY(s);
export function inStairs(s, pad = 0) { if (THEME !== 'roma') return false; s = rw(s); for (const [a, b] of STAIRS) if (s > a - pad && s < b + pad) return true; return false; }
export const STEP_H = 0.34;
// on a staircase the wheels ride on the steps: the smooth ramp plus what is left to the next step
export function stairExtra(s) { if (THEME !== 'roma') return 0; const o = s - rw(s); s -= o; for (const [a, b] of STAIRS) if (s > a && s < b) { const x = roadY(s) - roadY(a); return Math.max(0, Math.ceil(x / STEP_H - 1e-4) * STEP_H - x); } return 0; }
export function flatAt(s) { if (isStrada()) return true; return THEME === 'roma' ? Math.abs(roadY(s + 25) - roadY(s - 25)) < 0.9 && !inStairs(s, 50) : !hillY(s); }
export function chasmK(s, pad = 0) { if (voidK(s, pad)) return 1; const ci = Math.floor(s / 160); if (!chasmChunk(ci)) return 0; const d = s - ci * 160 - CHASM.off; return sstep(-pad - 0.01, 0, d) * sstep(CHASM.len + pad + 0.01, CHASM.len, d); }
export function ensure(i) { while (PX.length <= i + 2) { const n = PX.length, s = (n - 1) * DS; const h = PH[n - 1] + pathK(s) * DS; PH.push(h); PX.push(PX[n - 1] + Math.sin(h) * DS); PZ.push(PZ[n - 1] + Math.cos(h) * DS); } }
export function pathAt(s, out = {}) {
  let lap = 0; if (THEME === 'roma') { lap = Math.floor(s / ROMA_L); s -= lap * ROMA_L; } else s = Math.max(0, s); // Rome: the loop repeats exactly
  const f = s / DS, i = Math.floor(f), t = f - i; ensure(i + 1);
  out.x = lerp(PX[i], PX[i + 1], t); out.z = lerp(PZ[i], PZ[i + 1], t); out.h = lerp(PH[i], PH[i + 1], t); out.y = roadY(s);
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
export const beachW = s => 40 + 12 * vnoise(s * 0.004, 7.3);
export function heightAt(s, u) {
  if (voidK(s, 60)) { // a deep canyon between rock walls; the plateau keeps the sea far away on both sides
    const h0 = heightAt0(s, u), a = Math.abs(u), e = sstep(VA - 30, VA + 4, s) * sstep(VB + 30, VB - 4, s), w = sstep(VA - 60, VA - 10, s) * sstep(VB + 60, VB + 10, s), n = fbm(s * 0.02, u * 0.05);
    const top = VOID_TOP + 2 + 10 * n * sstep(60, 90, a), wall = lerp(4 + 6 * n, top, sstep(38, 58, a) + 0.08 * Math.sin(s * 0.05 + u));
    return lerp(lerp(h0, top, w * (1 - sstep(140, 210, a)) * sstep(14, 30, a)), wall, e * (1 - sstep(56, 60, a))); }
  const ck = chasmK(s, 4); const h0 = heightAt0(s, u); if (!ck) return h0;
  return lerp(h0, roadY(s) - 26, ck * sstep(46, 30, Math.abs(u)));
}
function heightAt0(s, u) {
  const ry = roadY(s), n = fbm(s * 0.012, u * 0.03);
  if (THEME === 'citta') return Math.abs(u) < 15.6 || (u > 0 && u < 48 && padK(s)) ? ry - 0.1 : 0;
  if (THEME === 'neve') { const a = Math.abs(u); if (a < 15.6) return ry - 0.1; const pk = u > 0 && padK(s, 40) ? 1 : 0, far = u > 0 ? sstep(112, 96, a) : sstep(140, 122, a); // soft snow banks, then hills
    return lerp(ry - 0.05 + 0.75 * sstep(15.6, 18.5, a) + n * 0.7 * sstep(17, 26, a), 2, sstep(80, 112, a)) + (1 - pk) * far * sstep(26, 84, a) * (11 + 17 * vnoise(s * 0.008 + (u > 0 ? 7 : 60), a * 0.014) + 4 * n); }
  if (THEME === 'vulcano') { const a = Math.abs(u); if (a < 15.6) return ry - 0.1; const pk = u > 0 && padK(s, 40) ? 1 : 0, far = u > 0 ? sstep(112, 98, a) : sstep(140, 124, a), bed = lavaU(s, u), rv = 1 - sstep(5, 11, Math.abs(a - bed)); // a lava river runs along the road in its own bed
    return lerp(ry - 0.12 + n * 0.9 * sstep(16, 24, a), 1, sstep(84, 112, a)) - (1 - pk) * rv * 3.4 + (1 - pk) * far * sstep(bed + 8, 88, a) * (13 + 13 * vnoise(s * 0.012 + (u > 0 ? 3 : 80), a * 0.02) + 9 * Math.pow(1 - Math.abs(vnoise(s * 0.03, a * 0.04)), 3)); }
  if (THEME === 'deserto') { const a = Math.abs(u); if (a < 15.6) return ry - 0.1; const flat = u > 0 ? 1 - sstep(60, 90, a) * 1 : 1, pk = u > 0 && padK(s, 40) ? 1 : 0;
    const m = vnoise(s * 0.0065 + (u > 0 ? 40 : 90), a * 0.011), edge = sstep(38, 60, a) * (u > 0 ? sstep(112, 104, a) : sstep(140, 126, a)) * (1 - pk), t1 = sstep(0.14, 0.24, m + 0.05 * n), t2 = sstep(0.36, 0.44, m + 0.05 * n);
    return lerp(ry - 0.15 + n * 0.5 * sstep(16, 24, a) + 2.2 * Math.max(0, n) * sstep(28, 60, a) * (1 - pk), 2 + 5 * Math.max(0, n), sstep(70, 110, a)) + edge * (t1 * (15 + 6 * n) + t2 * 13) * (0.4 + 0.6 * flat); }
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
export function groundAt(s, u) { return Math.abs(u) < ROAD_HW && !chasmK(s) ? roadY(s) + 0.02 + stairExtra(s) : heightAt(s, u); }
