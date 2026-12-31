// The cockatiels that travel with the kart. They fly WITH it, they are not tied to it: each has a place of its own along the road, ahead and to the sides, that wanders slowly, and goes there with
// the strength of two wings. So they are left a little behind when the kart darts away and catch up later, they do not jump when it jumps, do not swing when it swings, and cut the bends as birds do.
// Two by two, as cockatiels go: one leads, the other stays by its wing. They lean into their turns, beat harder to climb or to catch up, and every now and then stop beating and glide.
import * as THREE from 'three';
import { worldAt, pathAt, project, roadY, clamp, lerp, sstep } from './core.js';
// what they travel with: a point that goes along the road with the kart, calmly. s, v: its metre and its speed; u: a hint of the kart's side; alto: how high over the road they keep, when the kart flies
const R = { s: 0, v: 0, u: 0, alto: 0, kart: 0, ok: false }, W = new THREE.Vector3(), N = new THREE.Vector3(), Q = {};
const COPPIE = [[15, 7.5, 5.2, 0.13, 0.4], [7, -7.0, 4.4, 0.10, 2.1], [23, 5.5, 6.8, 0.09, 4.0], [11, -6.0, 6.0, 0.15, 5.3], [4, 8.0, 5.0, 0.11, 1.2], [19, -8.0, 5.6, 0.12, 3.1], [9, 6.5, 6.5, 0.14, 0.9]]; // where each pair flies: metres ahead, to the side, over the road; how slowly it changes side, and when
export function stormoVia() { R.ok = false; } // a new race: each one starts again from its place
const posto = (i, T, r, o) => { // where the i-th wants to be, along the road. r: 0 the kart stands still (they circle over it), 1 it races
  const [D, L, H, w, f] = COPPIE[(i >> 1) % COPPIE.length], a = T * w + f, lato = Math.sin(a + 1.3 * Math.sin(a * 0.7)), g = T * 0.42 + f * 3 + (i & 1) * 0.5;
  o.ds = lerp(4 + 9 * Math.cos(g), D + 4.5 * Math.sin(T * 0.31 + f * 2) + 2 * Math.sin(T * 0.73 + f), r);
  o.du = lerp(10 * Math.sin(g), Math.abs(L) * 1.25 * lato * Math.sign(L) + 1.1 * Math.sin(T * 0.9 + f * 5) + R.u, r);
  o.h = H + 0.9 * Math.sin(T * 0.57 + f * 4) + 1.6 * (1 - Math.abs(lato)) * r; // (higher when it crosses the road: the way ahead stays free)
  if (i & 1) { const b = T * 0.23 + f; o.ds -= 1.7 + 0.5 * Math.sin(b); o.du += 1.9 * Math.cos(b * 0.8); o.h += 0.5 * Math.sin(b * 1.7); } return o; };
// L: the birds. o: { s, u, alto: how high the kart is over the road, vola: the kart is on the wing (0..1: they open in a V), scena: 0..1 somebody is on stage ahead (they keep beside and behind), casa: the nest (Vector3) or null, quanto: 0..1 how much they have gone to the nest }
const D = { ds: 0, du: 0, h: 0 };
export function stormoVola(dt, T, L, o) { if (!(dt > 0)) return;
  if (!R.ok || Math.abs(o.s - R.s) > 45) { Object.assign(R, { s: o.s, v: 0, u: 0, alto: o.alto, kart: o.s, ok: true }); for (const b of L) b.userData.volo = null; }
  const vk = clamp((o.s - R.kart) / dt, 0, 90); R.kart = o.s; { const k = 1.5, a = k * k * (o.s - R.s) + 2 * k * (vk - R.v); R.v += a * dt; R.s += R.v * dt; } R.u += (0.35 * o.u - R.u) * (1 - Math.exp(-dt / 1.6)); R.alto += (0.8 * o.alto - R.alto) * (1 - Math.exp(-dt / 1.3));
  const r = sstep(6, 20, R.v); let i = 0;
  for (const b of L) { if (b.userData.caccia) { b.userData.volo = null; continue; } if (!b.visible) continue; const n = i++, p = b.userData.p; posto(n, T, r, D);
    if (o.vola > 0.01) { const e = n & 1 ? 1 : -1, g = (n + 1) >> 1; D.ds = lerp(D.ds, 13 - g * 2.1 + 0.5 * Math.sin(T * 0.7 + n * 2) + o.s - R.s, o.vola); D.du = lerp(D.du, o.u + e * (g ? 1.8 + g * 2.3 : 0) + 0.35 * Math.sin(T * 0.9 + n), o.vola); D.h = lerp(D.h, o.alto - R.alto + 4.2 + g * 0.35 + 0.4 * Math.sin(T * 1.6 + n), o.vola); }
    if (o.scena > 0.01) { const e = n & 1 ? 1 : -1, g = n >> 1; D.ds = lerp(D.ds, -3.6 - g * 1.3 + 0.8 * Math.sin(T * 0.6 + n), o.scena); D.du = lerp(D.du, o.u + e * (5.4 + g * 0.9) + 0.5 * Math.sin(T * 0.8 + n * 2), o.scena); D.h = lerp(D.h, 3.0 + 0.5 * Math.sin(T * 1.1 + n), o.scena); }
    let V = b.userData.volo; if (!V) { V = b.userData.volo = { ds: D.ds, du: D.du, h: D.h, a: 0, b: 0, c: 0, x: 0, y: 0, z: 0, dir: 0, giro: 0, forza: 0.7, fa: p.ph, plana: 1 + 3 * Math.random() + n * 0.7, primo: true };
      if (b.userData.arriva) { b.userData.arriva = false; const q = project(b.position.x, b.position.z, o.s); V.ds = clamp(q.s - R.s, -40, 60); V.du = clamp(q.u, -40, 40); V.h = b.position.y - roadY(q.s) - R.alto; } } // (one that comes from somewhere else flies in from there)
    // it goes there by itself: never faster than its wings
    const k = 1.55 + 0.9 * Math.max(o.vola, o.scena), F = (e, v, m) => clamp(k * k * e - 1.8 * k * v, -m, m); V.a += F(D.ds - V.ds, V.a, 13) * dt; V.b += F(D.du - V.du, V.b, 9) * dt; const su = F(D.h - V.h, V.c, 8); V.c += su * dt; V.ds += V.a * dt; V.du += V.b * dt; V.h += V.c * dt;
    const s = R.s + V.ds; worldAt(s, V.du, W); W.y = roadY(s) + R.alto + V.h; if (o.casa && o.quanto > 0) { const a = T * 0.5 * (0.7 + 0.4 * (p.fl % 1)) + p.ph; W.lerp(N.set(o.casa.x + Math.cos(a) * (9 + p.R * 0.5), o.casa.y + 6 + p.hy * 0.6 + Math.sin(T * 1.6 + p.ph), o.casa.z + Math.sin(a) * (9 + p.R * 0.5)), o.quanto); }
    // the way it goes: the nose there, and it leans into the turn
    if (V.primo) { V.primo = false; pathAt(s, Q); V.dir = Q.h; V.x = W.x; V.y = W.y; V.z = W.z; } const vx = (W.x - V.x) / dt, vy = (W.y - V.y) / dt, vz = (W.z - V.z) / dt, vo = Math.hypot(vx, vz); V.x = W.x; V.y = W.y; V.z = W.z; b.position.copy(W);
    if (vo > 1) { let g = Math.atan2(vx, vz) - V.dir; g = Math.atan2(Math.sin(g), Math.cos(g)); const d = g * (1 - Math.exp(-dt * 7)); V.dir += d; V.giro += (Math.atan(clamp(d / dt * vo / 9.8, -2.2, 2.2)) - V.giro) * (1 - Math.exp(-dt * 4)); }
    b.rotation.set(-clamp(Math.atan2(vy, Math.max(6, vo)), -0.5, 0.5) * 0.8, V.dir, -0.75 * V.giro, 'YXZ');
    // the wings: harder to climb, to catch up, to turn; then a rest, on the glide
    V.plana -= dt; if (V.plana < -0.9) V.plana = 2.2 + 3.5 * Math.random(); const serve = clamp(0.5 + 0.16 * su + 0.05 * F(D.ds - V.ds, V.a, 13) + 0.05 * vy + 0.3 * Math.abs(V.giro), 0.25, 1), ora = V.plana < 0 && serve < 0.75 ? 0 : serve; V.forza += (ora - V.forza) * (1 - Math.exp(-dt * 9)); V.fa += dt * (p.fl * 0.75 + 9 * V.forza);
    const z = Math.sin(V.fa) * 0.98 * sstep(0, 0.5, V.forza) + lerp(0.26, 0.16, V.forza); for (const w of b.userData.wings) w.piv.rotation.z = w.sx * z; } }
export const stormo_ = () => R; // (for the tests)
