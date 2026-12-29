// The steps of the Jazz course (nothing is drawn here: sogno.js puts them on the dancers).
// A pose is: arms (forward, sideways), forearms, thighs (forward, sideways), knees; jump, step to the side, leaning (side, front), swing of the
// skirt, forward, up; gira = turn. Everything is counted in beats of the music.
//   numero()  the tap number, danced in the air: they come in from the sides, tap together, one shows off while the other claps, then hand in hand:
//             the rock step, she turns under his arm, they change places, the lift, the casqué, and they wave goodbye
//   cielo()   the three couples among the stars, all together: a slow merry-go-round, everybody lifts at the same moment, hand in hand in a V
//             across the sky, and high above the hang glider
import { clamp, lerp } from './core.js';

export const VOCI = ['bsx', 'bsz', 'bdx', 'bdz', 'as', 'ad', 'csx', 'csz', 'cdx', 'cdz', 'ks', 'kd', 'su', 'x', 'inc', 'av', 'go', 'z', 'y'], zero = () => { const q = { gira: 0 }; for (const v of VOCI) q[v] = 0; return q; };
export const TAU = Math.PI * 2, morbido = x => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); }, arco = x => Math.sin(Math.PI * clamp(x, 0, 1));
const F = o => Object.assign(zero(), o), da = (a, b, x) => morbido((x - a) / (b - a));
export const mista = (A, B, w, q) => { for (const v of VOCI) q[v] = lerp(A[v], B[v], w); return q; };
// left for right
function specchio(q) { [q.bsx, q.bdx] = [q.bdx, q.bsx]; [q.bsz, q.bdz] = [-q.bdz, -q.bsz]; [q.as, q.ad] = [q.ad, q.as]; [q.csx, q.cdx] = [q.cdx, q.csx]; [q.csz, q.cdz] = [-q.cdz, -q.csz]; [q.ks, q.kd] = [q.kd, q.ks]; q.x = -q.x; q.inc = -q.inc; q.gira = -q.gira; return q; }

// ---------- four figures of tap, eight beats each ----------
export function tipTap(b, q) {
  const i = Math.floor(b), f = b - i, t = b % 8, fig = Math.floor(b / 8) % 4, pari = i % 2 === 0; for (const v of VOCI) q[v] = 0; q.gira = 0; q.as = q.ad = -0.35; q.bsz = 0.30; q.bdz = -0.30; q.ks = q.kd = 0.10;
  const gamba = (sx, x, k, z = 0) => { if (sx) { q.csx = x; q.ks = k; q.csz = z; } else { q.cdx = x; q.kd = k; q.cdz = -z; } };
  if (fig === 0) { // shuffle: the free foot brushes the floor twice for each beat
    const e = arco(f * 1.05), br = Math.abs(Math.sin(TAU * f)), w = Math.sin(Math.PI * b); gamba(pari, -1.10 * e, 0.40 + 1.25 * e * (0.35 + 0.65 * br), 0.12 * e); gamba(!pari, 0.06, 0.16 + 0.12 * br); q.bsx = 0.75 * w; q.bdx = -0.75 * w; q.bsz = 0.80 + 0.35 * w; q.bdz = -0.80 + 0.35 * w; q.as = q.ad = -1.15; q.av = 0.10; q.inc = 0.12 * w; q.x = 0.45 * Math.sin(Math.PI * b / 4); q.gira = 0.35 * Math.sin(Math.PI * b / 4); q.su = 0.05 * Math.abs(w); q.go = 0.16; }
  else if (fig === 1) { // kicks across, one for each side
    const p = b % 2, sx = Math.floor(b / 2) % 2 === 0, e = arco(p), a = p < 1 ? e : 0; if (p < 1) { gamba(sx, -1.80 * e, 0.10 + 1.0 * (1 - e) * (p < 0.5 ? 1 : 0.4), -0.22 * e); gamba(!sx, 0.16 * e, 0.10); q.su = 0.34 * e; } else { const g = arco((p - 1) * 2); gamba(!sx, -0.42 * g, 0.85 * g); }
    q[sx ? 'bdx' : 'bsx'] = -2.35 * a; q[sx ? 'bsx' : 'bdx'] = 0.90 * a; q.bsz = 0.55 + 0.55 * a; q.bdz = -0.55 - 0.55 * a; q.as = q.ad = -0.35 - 0.5 * (1 - a); q.av = -0.17 * a; q.gira = (sx ? -0.32 : 0.32) * a; q.go = 0.10 + 0.34 * a; }
  else if (fig === 2) { // together sideways and back, one arm high and one low
    const va = t < 4 ? 1 : -1, e = arco(f); q.x = 1.05 * Math.sin(TAU * t / 8); gamba(pari === (va > 0), -0.85 * e, 1.30 * e, -0.30 * e); gamba(pari !== (va > 0), 0.10 * e, 0.12, 0.08 * e); q.bsz = va > 0 ? 2.55 : 1.15; q.bdz = va > 0 ? -1.15 : -2.55; q.as = q.ad = -0.28; q.gira = 0.50 * Math.cos(TAU * t / 8); q.inc = -0.14 * va; q.su = 0.12 * e; q.go = 0.20; }
  else if (t < 4) { const a = 0.55 + 0.75 * arco(t / 4); q.gira = TAU * 2 * morbido(t / 4); gamba(true, -0.55, 1.25); gamba(false, 0, 0.05); q.bsz = a; q.bdz = -a; q.as = q.ad = -0.9; q.go = 0.55 * arco(t / 4); } // two turns on one foot...
  else if (t < 4.9) { gamba(true, -0.75, 1.25); gamba(false, -0.75, 1.25); q.bsx = q.bdx = 0.75; q.av = 0.30; }
  else if (t < 6.3) { q.su = 0.95 * arco((t - 4.9) / 1.4); gamba(true, -1.15, 0.25); gamba(false, 0.85, 0.65); q.bsz = 2.45; q.bdz = -2.45; q.go = 0.55; } // ...the leap...
  else { gamba(true, 0, 0.08); gamba(false, 0.42, 1.35, 0.15); q.bsz = 2.80; q.bdz = -1.50; q.bdx = -0.2; q.inc = -0.16; q.go = 0.15; } // ...and the pose
  return q; }

// ---------- together ----------
// claps on the beat while the other one shows off; the hips follow
function applaude(b, q) { for (const v of VOCI) q[v] = 0; q.gira = 0; const c = Math.pow(Math.abs(Math.cos(Math.PI * b)), 5), w = Math.sin(Math.PI * b); q.bsx = q.bdx = -1.30 - 0.25 * c; q.bsz = 0.62 - 0.92 * c; q.bdz = -q.bsz; q.as = q.ad = -0.62; q.ks = 0.16 + 0.34 * Math.max(0, w); q.kd = 0.16 + 0.34 * Math.max(0, -w); q.csx = -0.10 - 0.20 * Math.max(0, w); q.cdx = -0.10 - 0.20 * Math.max(0, -w); q.inc = 0.11 * w; q.x = 0.14 * w; q.go = 0.10; return q; }
// the rock step, face to face: a = 1 leaning back with straight arms, 0 close together
function dondola(b, a, q) { for (const v of VOCI) q[v] = 0; q.gira = 0; const sx = Math.floor(b / 2) % 2 === 0; q.bsx = q.bdx = lerp(-1.05, -1.42, a); q.bsz = 0.16; q.bdz = -0.16; q.as = q.ad = lerp(-0.85, -0.10, a); q.av = lerp(0.04, -0.30, a); const k = -1.05 * a; if (sx) { q.csx = k; q.ks = 0.2 + 0.3 * a; q.cdx = 0.30 * a; q.kd = 0.18; } else { q.cdx = k; q.kd = 0.2 + 0.3 * a; q.csx = 0.30 * a; q.ks = 0.18; } q.go = 0.14 + 0.2 * a; return q; }
// waltz, flying hand in hand, the lift, turning wide apart with one hand joined, the casqué: he, she (both stand in the same place, she is turned towards him)
export const DUE = [
  [F({ bsz: 1.30, as: -0.45, bdx: -1.05, bdz: -0.20, ad: -0.55, z: -0.33 }), F({ bdz: -1.30, ad: -0.45, bsx: -1.25, bsz: 0.25, as: -0.50, av: -0.13, z: 0.33, go: 0.12 })],
  [F({ bsx: -2.65, bsz: 0.12, bdx: -2.65, bdz: -0.12, av: 0.98, z: -1.52, csx: 0.10, cdx: 0.42, kd: 0.5, y: 0.5 }), F({ bsx: -2.65, bsz: 0.12, bdx: -2.65, bdz: -0.12, av: 0.98, z: 1.52, csx: 0.12, cdx: 0.30, kd: 0.6, y: 0.5, go: 0.35 })],
  [F({ bsx: -2.85, bsz: 0.18, bdx: -2.85, bdz: -0.18, z: 0, y: -0.35, av: -0.05 }), F({ bsz: 1.55, bdz: -1.55, as: -0.1, ad: -0.1, av: 1.30, z: 0.98, y: 1.62, cdx: 0.25, kd: 0.8, go: 0.30 })],
  [F({ bsx: -1.50, bsz: 0.05, as: -0.05, bdz: -1.75, ad: -0.15, av: -0.26, z: -0.72, csx: -0.35, ks: 0.15, cdx: 0.42, kd: 0.40 }), F({ bdx: -1.50, bdz: -0.05, ad: -0.05, bsz: 1.95, as: -0.15, av: -0.30, z: 0.72, cdx: -0.30, kd: 0.15, csx: 0.75, ks: 0.75, go: 0.42 })],
  [F({ bsx: -1.15, bsz: 0.10, as: -0.55, bdx: -1.05, bdz: -0.10, ad: -0.65, av: 0.50, z: -0.46, csx: -1.35, ks: 1.05, cdx: 0.10, kd: 0.45, y: -0.10 }), F({ bsx: -1.25, bsz: 0.10, as: -0.55, bdx: -2.95, bdz: -0.35, ad: -0.05, av: -0.86, z: 0.30, csx: 0.80, ks: 0.22, cdx: -0.50, kd: 0.85, y: 0.27, go: 0.40 })]];

// the tap number. b: beats since they took off (less than 0: they are still waiting, and warm up). L, U = she, he: { q: pose, x, z: where they stand, r: which way they look }
export const DURATA = 28;
export function numero(b, L, U) {
  const l = L.q, u = U.q; L.x = -1; U.x = 1; L.z = U.z = L.r = U.r = 0; // x: 1 = their usual place, on the two sides of the lamp
  if (b < 0) { const t = ((b % 16) + 16) % 16; tipTap(t, l); tipTap(t, u); return; }
  if (b < 4) { tipTap(16 + b, l); specchio(tipTap(16 + b, u)); const k = 1 - da(0, 2.6, b); L.x -= 0.5 * k; U.x += 0.5 * k; } // side steps, like in front of a mirror
  else if (b < 8) { const t = b - 4; tipTap(8 + t, l); applaude(b, u); L.x += 0.45 * arco(t / 4); L.z = 0.35 * arco(t / 4); U.r = -0.75 * Math.min(1, arco(t / 4) * 2); } // she kicks and he claps...
  else if (b < 12) { const t = b - 8; tipTap(25.6 + t * 1.6, u); applaude(b, l); U.x -= 0.45 * arco(t / 4); U.z = 0.35 * arco(t / 4); L.r = 0.75 * Math.min(1, arco(t / 4) * 2); } // ...he spins and leaps, and she claps
  else if (b < 16) { const t = b - 12, a = 0.5 - 0.5 * Math.cos(Math.PI * t), k = da(0, 0.8, t), d = lerp(1, 0.46 + 0.17 * a, k); dondola(t, a, l); dondola(t, a, u); L.x = -d; U.x = d; L.r = 1.22 * k; U.r = -1.22 * k; } // face to face: the rock step
  else if (b < 20) { const t = b - 16, s = da(0.2, 3.3, t), k = da(0.6, 3.4, t); tipTap(t, u); u.x = 0; u.gira = 0; u.bdx = -2.75; u.bdz = -0.15; u.ad = -0.35; u.bsz = 0.9; U.x = lerp(0.46, -0.52, k); U.z = -0.5 * arco(k); U.r = -1.05 * (1 - k) + 1.05 * k * (1 - da(3.2, 4, t)); // she turns twice under his arm, and they change places
    for (const v of VOCI) l[v] = 0; l.gira = TAU * 2 * s; l.bsx = -2.85; l.bsz = 0.10; l.bdz = -1.15; l.ad = -0.7; l.csx = -0.35; l.ks = 0.95; l.cdx = 0.05; l.kd = 0.05; l.go = 0.75 * arco(s); L.x = lerp(-0.46, 0.52, k); L.z = 0.4 * arco(k); L.r = 1.22 * (1 - da(0, 0.5, t)); }
  else if (b < 25) { const t = b - 20, k = da(0, 0.9, t), w = da(0.6, 1.5, t) * (1 - da(4.1, 5, t)), A = TAU * 1.25 * da(0.5, 4.7, t); // close together, and up she goes
    mista(DUE[0][0], DUE[2][0], w, u); mista(DUE[0][1], DUE[2][1], w, l); u.gira = 0; l.gira = Math.PI; const c = 1 - w, P = Math.sin(Math.PI * t); u.csx += 0.3 * P * c; u.cdx -= 0.3 * P * c; u.ks += 0.25; u.kd += 0.25; l.go += 0.25 * w; L.x = lerp(0.52, 0, k); U.x = lerp(-0.52, 0, k); L.r = U.r = A; }
  else if (b < DURATA) { const t = b - 25, w = da(0, 0.8, t); mista(DUE[0][0], DUE[4][0], w, u); mista(DUE[0][1], DUE[4][1], w, l); u.gira = 0; l.gira = Math.PI; l.kd += 0.05 * Math.sin(b * 6); L.x = U.x = 0; L.r = U.r = TAU * 0.25; } // the casqué, seen from the side
  else { const t = b - DURATA, k = da(0, 1, t), w = Math.sin(TAU * b); for (const v of VOCI) l[v] = u[v] = 0; l.gira = u.gira = 0; l.bsz = u.bsz = 0.45; l.bdz = u.bdz = -0.45; l.as = l.ad = u.as = u.ad = -0.4; l.bdz = -2.45 - 0.28 * w; l.ad = -0.15; u.bsz = 2.45 - 0.28 * w; u.as = -0.15; for (const q of [l, u]) { q.ks = 0.14 + 0.16 * Math.max(0, w); q.kd = 0.14 + 0.16 * Math.max(0, -w); q.inc = 0.05 * w; q.go = 0.12; } L.x = -0.52 * k; U.x = 0.52 * k; } } // goodbye!
// when the shoes hit the floor, in each stretch of four beats: the ear must hear what the eye sees
const COLPI = [[0, 0.5], [0, 0.5], [0, 0.66], [0], [0, 0.33, 0.66], [0], [0], [0]];
export const colpi = b => b < 0 ? [0, 0.33, 0.5, 0.83] : COLPI[Math.min(7, Math.floor(b / 4))];

// ---------- the sky ----------
// where couple i (of three) is at beat b: a, e = degrees across and up in the view, d = metres; which pose, how much, and how it turns
export const GIRI = { giostra: 7.5, insieme: 17, vu: 26 }; const L = Math.PI / 2, TERZO = TAU / 3;
// g: beats for a whole turn (0 = no turning: seen at the angle v from where we look). They stay high and far from each other: the road and the middle of the sky are free
export function cielo(b, i, volo, o) {
  const G = GIRI, c = i - 1, r = Math.abs(c); o.v = c > 0 ? -L : L; // seen from the side, like in front of a mirror
  if (volo) { const f = b * 0.11 + i * TERZO, t = (((b + i * 2.7) % 8) + 8) % 8; o.a = c * 10 + 3 * Math.sin(b * 0.3 + i * 2); o.e = 21 + 2.5 * Math.sin(b * 0.25 + i * 2.1); o.d = 58 + 8 * Math.cos(f); o.p0 = 3; o.p1 = 2; o.w = da(3.2, 4.2, t) * (1 - da(7, 8, t)); o.g = 7; } // above the hang glider: wide turns, and one lift after the other
  else if (b < G.giostra) { const f = i * TERZO + TAU * b / 24; o.a = 11.5 * Math.sin(f); o.e = 19 + 3.4 * Math.cos(f); o.d = 60 + 11 * Math.cos(f); o.p0 = 0; o.p1 = 3; o.w = da(G.giostra - 1.4, G.giostra, b); o.g = 9; } // the merry-go-round: near ones below, far ones above
  else if (b < G.insieme) { const t = b - G.giostra; o.a = c * 10.5; o.e = 18.6 - 2.2 * r + 0.7 * Math.sin(Math.PI * b / 2 - r * 0.7); o.d = 58; o.p0 = t < 5.4 ? 3 : 4; o.p1 = 2; o.w = t < 5.4 ? da(0.9, 1.9, t) : 1 - da(5.4, 6.5, t); o.g = t > 1 && t < 5.4 ? 4.4 : 0; } // side by side: everybody up at the same moment, a whole turn, and the casqué
  else if (b < G.vu) { const t = b - G.insieme; o.a = c * 8.5 + 4 * Math.sin(t * 0.42); o.e = 14.5 + r * 5 + 0.6 * Math.sin(b - r); o.d = 54 + r * 9; o.p0 = 4; o.p1 = 1; o.w = da(0, 1.3, t); o.g = 0; o.v = 0.62; } // a V, hand in hand, that sweeps across like swallows
  else { const t = b - G.vu, f = i * TERZO - TAU * b / 24, z = t % 8; o.a = 11.5 * Math.sin(f); o.e = 19 + 3.4 * Math.cos(f); o.d = 60 + 11 * Math.cos(f); o.p0 = 0; o.p1 = t < 2 ? 1 : 2; o.w = t < 2 ? 1 - da(0, 1.3, t) : da(4, 5, z) * (1 - da(7, 8, z)); o.g = 9; }
  return o; }
