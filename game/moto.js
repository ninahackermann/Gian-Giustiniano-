// How things move for the eye. Nothing in the world starts, stops or turns all at once: what follows something does it on a spring that never swings back (critically damped), so its speed never jumps;
// what receives a blow gives way and comes back. Only what is SEEN is decided here (the eye, the way the kart sits on its springs, the rivals' side steps): how the kart drives is not touched.
import { clamp } from './core.js';

// x follows `meta` with no jump of speed, w = how quick (it is there in about 4.7 / w seconds). Exact for any length of frame. o: { x, v }
export function molla(o, meta, w, dt) { if (!(dt > 0)) return o.x; const e = Math.exp(-w * dt), y = o.x - meta, b = o.v + w * y; o.x = meta + (y + b * dt) * e; o.v = (o.v - w * b * dt) * e; return o.x; }
// the same with a limit to its speed and to how quickly the speed changes (somebody who moves by himself: he cannot dart off sideways)
export function passetto(o, meta, w, vMax, aMax, dt) { const n = Math.max(1, Math.ceil(dt / 0.02)), h = dt / n; for (let i = 0; i < n; i++) { const a = clamp(w * w * (meta - o.x) - 2 * w * o.v, -aMax, aMax); o.v = clamp(o.v + a * h, -vMax, vMax); o.x += o.v * h; } return o.x; }
// a point that follows a place which moves evenly during the frame (da: where the place was, a: where it is): once at full speed it stays 2v/w behind it, and that distance does not tremble when the frames last differently
export function segue(p, v, da, a, w, dt) { if (!(dt > 0)) return; const e = Math.exp(-w * dt); for (const k of ['x', 'y', 'z']) { const V = (a[k] - da[k]) / dt, q = v[k] - V, y = p[k] - da[k] + 2 * V / w, b = q + w * y; p[k] = a[k] - 2 * V / w + (y + b * dt) * e; v[k] = V + (q - w * b * dt) * e; } }
// x stays behind an even mover with one lag (1/k seconds), exactly
export const indietro = (x, da, a, k, dt) => { if (!(dt > 0)) return x; const V = (a - da) / dt; return a - V / k + (x - da + V / k) * Math.exp(-k * dt); };
// a step in the height (the edge of a shell under the wheels, a flight that ends a palm above the road) is no step for the eye: what is too much for one picture is given back in a moment. y: the height, vy: its speed if it is known. Gives what is still to be given back
export function scalino(o, y, vy, dt) { if (!o.ok) { o.ok = true; o.y = y; o.x = o.v = o.p = 0; } if (!(dt > 0)) return o.x; const d = y - o.y; let f = d; for (const q of [o.p * dt, vy * dt]) if (Math.abs(d - q) < Math.abs(f)) f = d - q; const q = Math.max(1, dt * 60), lim = 0.27 * q; /* (16 m/s up or down: a steep ramp; beyond that it climbs a moment later) */ if (Math.abs(f) > 0.24 * q) { if (Math.abs(f) < 3) o.x -= f; } else if (!vy && Math.abs(d) > lim) o.x -= d - Math.sign(d) * lim; o.p = d / dt; o.y = y; return molla(o, 0, 24, dt); }
// a turn that starts gently, soon at full speed, and dies away: f 0…1 → 0…1
export const giravolta = f => f <= 0 ? 0 : f >= 1 ? 1 : 1 - (1 - f) ** 3 * (1 + 3 * f);

// ---------- a blow: the eye dips and comes back, once, smoothly (the world far away stays still: the eye is moved, not turned) ----------
// q: how strong it still is (seconds of st.shake); a new blow adds its push to the spring
const colpo = { x: 0, v: 0, prima: 0 };
export function sobbalzo(q, dt) { if (q > colpo.prima + 0.02) colpo.v -= Math.min(0.30, q - colpo.prima) * 9; colpo.prima = q > 0 ? q : 0; if (!(dt > 0)) return colpo.x; const n = Math.max(1, Math.ceil(dt / 0.01)), h = dt / n; for (let i = 0; i < n; i++) { colpo.v += (-260 * colpo.x - 17 * colpo.v) * h; colpo.x += colpo.v * h; } return colpo.x = clamp(colpo.x, -0.22, 0.12); }

// ---------- how the kart sits on the road ----------
// nose up and down, sideways, and its springs: at the end of a flight the body sinks and comes back up, at the start of one it stretches
const A = { x: { x: 0, v: 0 }, z: { x: 0, v: 0 }, m: { x: 0, v: 0 }, aria: false, vy: 0 };
export function assettoVia() { for (const k of ['x', 'z', 'm']) A[k].x = A[k].v = 0; A.aria = false; A.vy = 0; }
// tx, tz: how it should lean; aria: is it in the air; vy: its speed up or down there. Gives { x, z, giu: how far the body is down on its springs (m) }
const esce = { x: 0, z: 0, giu: 0 };
export function assetto(tx, tz, aria, vy, dt) {
  if (aria !== A.aria) { if (!aria) A.m.v -= Math.min(1, Math.max(0, -A.vy) / 13) * 2.9 + 0.25; else A.m.v += 0.9; A.aria = aria; } if (aria) A.vy = vy;
  esce.x = molla(A.x, tx, aria ? 11 : 26, dt); esce.z = molla(A.z, tz, aria ? 10 : 18, dt);
  if (dt > 0) { const n = Math.max(1, Math.ceil(dt / 0.01)), h = dt / n; for (let i = 0; i < n; i++) { A.m.v += (-330 * A.m.x - 15 * A.m.v) * h; A.m.x += A.m.v * h; } A.m.x = clamp(A.m.x, -0.065, 0.045); }
  esce.giu = -A.m.x; return esce; }

// ---------- the time of a picture ----------
// The screen beats evenly, the clock that tells it does not (on an iPhone it only says whole milliseconds): a picture that stays up a sixtieth of a second must show a sixtieth of a second of road.
// ms: what the clock says, batte: one beat of this screen. What is left over is given back a crumb at a time, so that the time never drifts
let resto = 0; export function regolare(ms, batte) { const n = Math.round(ms / batte); if (n < 1 || n > 4 || Math.abs(ms - n * batte) > Math.min(3.2, batte * 0.3)) { resto = 0; return ms; } resto = clamp(resto + ms - n * batte, -6, 6); const c = clamp(resto, -0.12, 0.12); resto -= c; return n * batte + c; }
