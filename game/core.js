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
export const C = h => new THREE.Color(h);

export const renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(Math.min(devicePixelRatio, isMobile ? 1.5 : 2));
renderer.setSize(innerWidth, innerHeight);
// warm, saturated "kart game" look: filmic curve, then extra colour and a sunny tint
THREE.ShaderChunk.tonemapping_pars_fragment = THREE.ShaderChunk.tonemapping_pars_fragment.replace('vec3 CustomToneMapping( vec3 color ) { return color; }',
  'vec3 CustomToneMapping( vec3 color ) { vec3 c = ACESFilmicToneMapping( color * 1.08 ); float l = dot( c, vec3( 0.2126, 0.7152, 0.0722 ) ); c = max( mix( vec3( l ), c, 1.42 ), 0.0 ); c *= vec3( 1.06, 1.0, 0.92 ); return c; }');
renderer.toneMapping = THREE.CustomToneMapping;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.prepend(renderer.domElement);
export const scene = new THREE.Scene();
scene.fog = new THREE.FogExp2(0xc4e6f4, 0.0008);
export const camera = new THREE.PerspectiveCamera(62, innerWidth / innerHeight, 0.15, 20000);

// ---------- infinite road path ----------
export const DS = 4;
export const PX = [0], PZ = [0], PH = [0];
const pathK = s => 0.0032 * Math.sin(s * 0.0041 + 0.6) + 0.0022 * Math.sin(s * 0.0117 + 2.1) + 0.0011 * Math.sin(s * 0.027);
// underwater stretches: every 2.4 km the road dives under the sea for a while
export let THEME = 'coast'; // 'coast' (the island coast) or 'roma' (Visita Roma)
export function setTheme(t) { THEME = t; }
export function seaDip(s) { if (THEME === 'roma') return 0; const k = Math.floor((s - 1500) / 2400); if (k < 0) return 0; const d = s - (1500 + k * 2400); return d < 560 ? sstep(0, 140, d) * sstep(560, 420, d) : 0; }
// chasms: a gap in the road to jump, every fifth 160 m chunk (never underwater); the road climbs onto a cliff first
export const CHASM = { off: 60, len: 28 };
export function chasmChunk(ci) { if (THEME === 'roma') return false; const c = ci * 160 + 74; return ci > 3 && ci % 15 === 0 && seaDip(c - 300) === 0 && seaDip(c) === 0 && seaDip(c + 300) === 0; }
// a long, gentle climb up to the cliff edge and an equally gentle way down after the gap
function cliffLift(s) { const ci = Math.round((s - 74) / 160); if (!chasmChunk(ci)) return 0; const c = ci * 160 + 74; return sstep(c - 290, c - 40, s) * sstep(c + 290, c + 50, s); }
// rolling coastal hills (long, soft waves the landscape follows), dives under the sea and cliff tops before the chasms
// the coast repeats every 2.4 km: chasm (from the 2nd lap) → glide ramp → a big soft hill → dive under the sea
// real hills: the road climbs a long soft hill and comes down the other side, never next to a jump
export function hillY(s) { const n = Math.floor(s / 2400), c = s - n * 2400;
  let x = (c - 1170) / 300; if (Math.abs(x) < 1) { const b = 1 - x * x; return (27 + 5 * ((n * 5) % 3)) * b * b; }
  x = (c - 300) / 175; if (Math.abs(x) < 1) { const b = 1 - x * x; return (n ? 15 : 12) * b * b; }
  x = (c - 2255) / 150; if (Math.abs(x) < 1) { const b = 1 - x * x; return 16 * b * b; } return 0; }
// the coast road now rolls between ~2 m and ~18 m above the sea, plus the hills; under the sea it dives to -10.6 m
const coastBase = s => 10 + 5 * Math.sin(s * 0.0017 + 0.4) + 2.5 * Math.sin(s * 0.0041) + 0.5 * Math.sin(s * 0.0131 + 1.0);
const coastY = s => { const d = seaDip(s); return (coastBase(s) + hillY(s)) * (1 - d) - 10.6 * d; };
// Visita Roma: valley of the Colosseum, the Campidoglio, the Spanish Steps up to the Pincio, down to Piazza del Popolo, the Gianicolo
const bell = (s, c, r) => { const x = (s - c) / r; if (Math.abs(x) >= 1) return 0; const b = 1 - x * x; return b * b; };
const romaY = s => 20 + 1.2 * Math.sin(s * 0.0031 + 0.7) + 12 * bell(s, 1000, 260) + 16 * clamp((s - 1830) / 80, 0, 1) - 16 * sstep(2560, 2760, s) + 14 * bell(s, 3800, 200);
export const STAIRS = [[830, 905], [1830, 1910], [2615, 2705], [3650, 3725], [3880, 3950]]; // up the Cordonata, up Trinità dei Monti, DOWN the Pincio ramps, up and DOWN the Gianicolo
export const roadY = s => THEME === 'roma' ? romaY(s) : coastY(s);
export function inStairs(s, pad = 0) { if (THEME !== 'roma') return false; for (const [a, b] of STAIRS) if (s > a - pad && s < b + pad) return true; return false; }
export const STEP_H = 0.34;
// on a staircase the wheels ride on the steps: the smooth ramp plus what is left to the next step
export function stairExtra(s) { if (THEME !== 'roma') return 0; for (const [a, b] of STAIRS) if (s > a && s < b) { const x = roadY(s) - roadY(a); return Math.max(0, Math.ceil(x / STEP_H - 1e-4) * STEP_H - x); } return 0; }
export function flatAt(s) { return THEME === 'roma' ? Math.abs(roadY(s + 25) - roadY(s - 25)) < 0.9 && !inStairs(s, 50) : !hillY(s); }
export function chasmK(s, pad = 0) { const ci = Math.floor(s / 160); if (!chasmChunk(ci)) return 0; const d = s - ci * 160 - CHASM.off; return sstep(-pad - 0.01, 0, d) * sstep(CHASM.len + pad + 0.01, CHASM.len, d); }
export function ensure(i) { while (PX.length <= i + 2) { const n = PX.length, s = (n - 1) * DS; const h = PH[n - 1] + pathK(s) * DS; PH.push(h); PX.push(PX[n - 1] + Math.sin(h) * DS); PZ.push(PZ[n - 1] + Math.cos(h) * DS); } }
export function pathAt(s, out = {}) {
  s = Math.max(0, s); const f = s / DS, i = Math.floor(f), t = f - i; ensure(i + 1);
  out.x = lerp(PX[i], PX[i + 1], t); out.z = lerp(PZ[i], PZ[i + 1], t); out.h = lerp(PH[i], PH[i + 1], t); out.y = roadY(s);
  return out;
}
const tp = {};
// +u = left of travel direction = sea side
export function worldAt(s, u, out = new THREE.Vector3()) { pathAt(s, tp); return out.set(tp.x + Math.cos(tp.h) * u, 0, tp.z - Math.sin(tp.h) * u); }
export function project(x, z, sGuess) {
  let s = sGuess;
  for (let k = 0; k < 5; k++) { pathAt(s, tp); const a = (x - tp.x) * Math.sin(tp.h) + (z - tp.z) * Math.cos(tp.h); s = Math.max(0, s + a); if (Math.abs(a) < 0.01) break; }
  pathAt(s, tp); return { s, u: (x - tp.x) * Math.cos(tp.h) - (z - tp.z) * Math.sin(tp.h), h: tp.h };
}
export const ROAD_HW = 10.5; // half width of the road (wide, kart-track style)
const RD = ROAD_HW - 4.75;
export const beachW = s => 40 + 12 * vnoise(s * 0.004, 7.3);
export function heightAt(s, u) {
  const ck = chasmK(s, 4); const h0 = heightAt0(s, u); if (!ck) return h0;
  return lerp(h0, roadY(s) - 26, ck * sstep(46, 30, Math.abs(u)));
}
function heightAt0(s, u) {
  const ry = roadY(s), n = fbm(s * 0.012, u * 0.03);
  if (THEME === 'roma') { const a = Math.abs(u); if (a <= ROAD_HW + 0.5) return ry - 0.1; const k = sstep(60, 130, a);
    return lerp(ry - 0.12 + n * 0.12, 19.6 + 5 * Math.max(0, fbm(s * 0.004, u * 0.006 + 5)) * sstep(100, 140, a), k); }
  if (u >= 0) {
    if (u <= 5.0 + RD) return ry - 0.1;
    if (u < 10 + RD) return ry - 0.12 - (u - 5 - RD) * 0.035 + n * 0.08;
    const bw = beachW(s);
    if (u < bw) return lerp(ry - 0.35, 0.4, sstep(10 + RD, bw, u)) + n * 0.22 + 0.06 * Math.sin(u * 0.9 + s * 0.05);
    return 0.4 - (u - bw) / (112 - bw) * 4.6 + n * 0.3;
  }
  const a = -u;
  if (a <= 5.0 + RD) return ry - 0.1;
  if (a < 12 + RD) return ry - 0.08 + (a - 5 - RD) * 0.05 + n * 0.2;
  const H = 24 + 46 * (0.5 + 0.5 * Math.sin(s * 0.0029 + 0.8)) + 16 * fbm(s * 0.006, 3.1);
  const k = (a - 12 - RD) / 128;
  const ridge = 1 - Math.abs(vnoise(s * 0.02, a * 0.025));
  return ry + 0.3 + Math.pow(k, 1.3) * H + n * (0.8 + 9 * k) + ridge * ridge * 7 * k;
}
export function groundAt(s, u) { return Math.abs(u) < ROAD_HW && !chasmK(s) ? roadY(s) + 0.02 + stairExtra(s) : heightAt(s, u); }
