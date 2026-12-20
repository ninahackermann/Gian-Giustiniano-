// Visita Roma: palazzi along the road, umbrella pines and cypresses in the parks, staircases on the road
// and the great monuments, all built from simple shapes and merged per chunk so they stream fast.
import * as THREE from 'three';
import { makePerson, facingRoad } from './people.js';
import { rng, clamp, sstep, lerp, worldAt, pathAt, roadY, heightAt, ROAD_HW, STAIRS, STEP_H, isMobile, renderer, inStairs, ROMA_BENDS, RB_LEN, project, TIBER, tiberK, inTunnel, normalFrom } from './core.js';
function canvasTex(w, h, draw, rep = false) { // (own copy: world.js imports this module)
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = renderer.capabilities.getMaxAnisotropy(); if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; }

const V3 = (x, y, z) => new THREE.Vector3(x, y, z), C = h => new THREE.Color(h);
const q0 = new THREE.Quaternion(), e0 = new THREE.Euler();
const mtx = (x, y, z, ry = 0, sx = 1, sy = 1, sz = 1, rx = 0, rz = 0) => new THREE.Matrix4().compose(V3(x, y, z), q0.clone().setFromEuler(e0.set(rx, ry, rz, 'YXZ')), V3(sx, sy, sz));

// ---------- textures & materials ----------
const R0 = rng(777), rnd = (a = 0, b = 1) => a + (b - a) * R0();
const stoneTex = canvasTex(256, 256, (g, w, h) => {
  g.fillStyle = '#e6e2da'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 4000; i++) { const v = rnd(200, 245) | 0; g.fillStyle = `rgba(${v},${v - 4},${v - 12},${rnd(.2, .6)})`; g.fillRect(rnd(0, w), rnd(0, h), rnd(1, 4), rnd(1, 2)); }
  g.strokeStyle = 'rgba(150,140,125,.35)'; g.lineWidth = 1.2; for (let y = 0; y < h; y += 32) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); for (let x = (y / 32) % 2 * 32; x < w; x += 64) { g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 32); g.stroke(); } }
}, true);
const facadeTex = canvasTex(256, 256, (g, w, h) => {
  g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 1500; i++) { g.fillStyle = `rgba(0,0,0,${rnd(.02, .06)})`; g.fillRect(rnd(0, w), rnd(0, h), rnd(2, 6), rnd(2, 6)); }
  g.fillStyle = 'rgba(255,255,255,.9)'; g.fillRect(0, 0, w, 14); g.fillStyle = 'rgba(0,0,0,.12)'; g.fillRect(0, 14, w, 3);
  for (const x of [40, 152]) { // arched windows with green shutters, a sill and a box of geraniums
    const arch = (pad, y0, y1) => { g.beginPath(); g.moveTo(x - pad, y1); g.lineTo(x - pad, y0 + 32); g.arc(x + 32, y0 + 32, 32 + pad, Math.PI, 0); g.lineTo(x + 64 + pad, y1); g.closePath(); g.fill(); };
    g.fillStyle = '#3e6a44'; g.fillRect(x - 26, 86, 20, 116); g.fillRect(x + 70, 86, 20, 116);
    g.strokeStyle = '#2f5335'; g.lineWidth = 2; for (let y = 92; y < 200; y += 8) { g.beginPath(); g.moveTo(x - 25, y); g.lineTo(x - 7, y); g.moveTo(x + 71, y); g.lineTo(x + 89, y); g.stroke(); }
    g.fillStyle = '#f7f3ea'; arch(8, 60, 206); g.fillStyle = '#2b2d33'; arch(0, 70, 200);
    g.fillStyle = 'rgba(255,255,255,.16)'; g.fillRect(x + 6, 100, 18, 96); g.fillStyle = '#f7f3ea'; g.fillRect(x + 30, 70, 4, 130); g.fillRect(x, 140, 64, 4);
    g.fillStyle = '#efe6d4'; g.beginPath(); g.moveTo(x + 24, 54); g.lineTo(x + 40, 54); g.lineTo(x + 37, 72); g.lineTo(x + 27, 72); g.closePath(); g.fill(); // keystone
    g.fillStyle = '#f7f3ea'; g.fillRect(x - 12, 204, 88, 7); g.fillStyle = '#a9532f'; g.fillRect(x - 4, 211, 72, 12);
    for (let i = 0; i < 11; i++) { g.fillStyle = i % 3 ? '#e8433a' : '#3f7a32'; g.beginPath(); g.arc(x + rnd(-1, 65), 209 + rnd(-3, 2), rnd(3, 5), 0, 7); g.fill(); }
  }
}, true);
const columnTex = canvasTex(64, 256, (g, w, h) => { // fluted column / spiral relief helper
  g.fillStyle = '#efebe3'; g.fillRect(0, 0, w, h); for (let x = 0; x < w; x += 8) { g.fillStyle = 'rgba(120,110,95,.28)'; g.fillRect(x, 0, 3, h); }
}, true);
const trajanTex = canvasTex(256, 256, (g, w, h) => {
  g.fillStyle = '#ebe6dc'; g.fillRect(0, 0, w, h);
  for (let k = -2; k < 4; k++) { g.save(); g.translate(0, k * 64); g.transform(1, -0.25, 0, 1, 0, 0); g.fillStyle = 'rgba(110,100,85,.45)'; g.fillRect(0, 60, w, 4);
    for (let i = 0; i < 26; i++) { g.fillStyle = `rgba(90,80,70,${rnd(.15, .4)})`; g.fillRect(i * 10 + rnd(0, 4), 22 + rnd(0, 20), 4, 26); } g.restore(); }
}, true);
const stoneMat = new THREE.MeshStandardMaterial({ map: stoneTex, normalMap: normalFrom(stoneTex, 3), vertexColors: true, roughness: 0.82 });
const facadeMat = new THREE.MeshStandardMaterial({ map: facadeTex, normalMap: normalFrom(facadeTex, 4), vertexColors: true, roughness: 0.9 });
const columnMat = new THREE.MeshStandardMaterial({ map: columnTex, vertexColors: true, roughness: 0.7 });
const trajanMat = new THREE.MeshStandardMaterial({ map: trajanTex, roughness: 0.8 });
const bronzeMat = new THREE.MeshStandardMaterial({ color: 0x4f7d64, metalness: 0.65, roughness: 0.38 });
const goldMat = new THREE.MeshStandardMaterial({ color: 0xc9a24a, metalness: 0.8, roughness: 0.3 });
const darkMat = new THREE.MeshStandardMaterial({ color: 0x2a2520, roughness: 1 });
const leafMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.75 }); // soft, rounded canopies (kart-game look)
const poolMat = new THREE.MeshStandardMaterial({ color: 0x3fd3d6, emissive: 0x0b4f55, roughness: 0.08, metalness: 0.2, transparent: true, opacity: 0.92 });
// "Roma romantica": the evening falls during the race; windows light up, lamps glow, monuments are floodlit
const emitTex = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#000'; g.fillRect(0, 0, w, h);
  for (const x of [40, 152]) { const gr = g.createLinearGradient(0, 70, 0, 200); gr.addColorStop(0, '#ffe29a'); gr.addColorStop(1, '#ff9d3c'); g.fillStyle = gr;
    g.beginPath(); g.moveTo(x, 200); g.lineTo(x, 102); g.arc(x + 32, 102, 32, Math.PI, 0); g.lineTo(x + 64, 200); g.closePath(); g.fill(); g.fillStyle = 'rgba(0,0,0,.6)'; g.fillRect(x + 30, 70, 4, 130); g.fillRect(x, 140, 64, 4); } }, true);
facadeMat.emissive = C(0xffffff); facadeMat.emissiveMap = emitTex; facadeMat.emissiveIntensity = 0;
const poleMat = new THREE.MeshStandardMaterial({ color: 0x2f5a4a, metalness: 0.5, roughness: 0.45 });
const lampMat = new THREE.MeshStandardMaterial({ color: 0xfff0c0, emissive: 0xffc860, emissiveIntensity: 0.4 });
const glowTex = canvasTex(64, 64, (g) => { const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,236,170,1)'); gr.addColorStop(0.22, 'rgba(255,196,96,.55)'); gr.addColorStop(1, 'rgba(255,150,40,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); });
const glowMat = new THREE.PointsMaterial({ map: glowTex, size: 6, sizeAttenuation: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0, toneMapped: false });
const plateMat = new THREE.MeshStandardMaterial({ color: 0xfbfaf6, roughness: 0.22, metalness: 0.05 });
const pastaMat = new THREE.MeshStandardMaterial({ color: 0xf3cf72, roughness: 0.5 });
const yolkMat = new THREE.MeshStandardMaterial({ color: 0xffa51c, roughness: 0.12, emissive: 0x552200, emissiveIntensity: 0.3 });
const silverMat = new THREE.MeshStandardMaterial({ color: 0xdfe4ea, metalness: 0.95, roughness: 0.18 });
export function romaNight(n) {
  facadeMat.emissiveIntensity = n * 1.15; lampMat.emissiveIntensity = 0.4 + n * 2.4; glowMat.opacity = n; glowMat.visible = n > 0.02;
  darkMat.emissive.setHex(0xff8a30); darkMat.emissiveIntensity = n * 0.6; // lit arches of the Colosseum, doors and windows
  stoneMat.emissive.setHex(0xffb060); stoneMat.emissiveIntensity = n * 0.1; columnMat.emissive.setHex(0xffb060); columnMat.emissiveIntensity = n * 0.1; // floodlights
  poolMat.emissiveIntensity = 1 + n * 2;
}
const shared = [stoneMat, facadeMat, columnMat, trajanMat, bronzeMat, goldMat, darkMat, leafMat, poolMat, poleMat, lampMat, glowMat, plateMat, pastaMat, yolkMat, silverMat];

// ---------- merged geometry builder ----------
const BOX = new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, 0).toNonIndexed();
const CYL = n => new THREE.CylinderGeometry(1, 1, 1, n, 1).translate(0, 0.5, 0).toNonIndexed();
const CYL8 = CYL(8), CYL12 = CYL(12), CYL24 = CYL(24), CYL40 = CYL(40);
const CONE4 = new THREE.ConeGeometry(1, 1, 4, 1).translate(0, 0.5, 0).rotateY(Math.PI / 4).toNonIndexed(), CONE10 = new THREE.ConeGeometry(1, 1, 10, 1).translate(0, 0.5, 0).toNonIndexed();
const TAPER = new THREE.CylinderGeometry(0.7, 1, 1, 4, 1).translate(0, 0.5, 0).rotateY(Math.PI / 4).toNonIndexed();
const DOME = new THREE.SphereGeometry(1, 28, 12, 0, Math.PI * 2, 0, Math.PI / 2).toNonIndexed(), BALL = new THREE.IcosahedronGeometry(1, 1).toNonIndexed(), ROCK = new THREE.DodecahedronGeometry(1, 0).toNonIndexed();
const PRISM = new THREE.CylinderGeometry(1, 1, 1, 3, 1).rotateZ(Math.PI / 2).rotateX(-Math.PI / 2).toNonIndexed(); // triangle, apex up, extruded along z: a pediment
// rounder shapes, as in kart games: a box with softly rounded vertical edges, the fill above an arch, a half disc
const RBOX = (() => { const r = 0.07, sh = new THREE.Shape(); sh.moveTo(-0.5 + r, -0.5); sh.lineTo(0.5 - r, -0.5); sh.absarc(0.5 - r, -0.5 + r, r, -Math.PI / 2, 0); sh.lineTo(0.5, 0.5 - r); sh.absarc(0.5 - r, 0.5 - r, r, 0, Math.PI / 2);
  sh.lineTo(-0.5 + r, 0.5); sh.absarc(-0.5 + r, 0.5 - r, r, Math.PI / 2, Math.PI); sh.lineTo(-0.5, -0.5 + r); sh.absarc(-0.5 + r, -0.5 + r, r, Math.PI, Math.PI * 1.5);
  const g = new THREE.ExtrudeGeometry(sh, { depth: 1, bevelEnabled: false, curveSegments: 3 }).rotateX(-Math.PI / 2).toNonIndexed(); const uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setY(i, 1 - uv.getY(i)); return g; })();
const ARCHFILL = (() => { const sh = new THREE.Shape(); sh.moveTo(-0.5, 0); sh.absarc(0, 0, 0.5, Math.PI, 0, true); sh.lineTo(0.5, 0.6); sh.lineTo(-0.5, 0.6); sh.lineTo(-0.5, 0);
  return new THREE.ExtrudeGeometry(sh, { depth: 1, bevelEnabled: false, curveSegments: 10 }).translate(0, 0, -0.5).toNonIndexed(); })();
const HALFDISC = new THREE.CircleGeometry(1, 14, 0, Math.PI).rotateY(Math.PI / 2).toNonIndexed();
class M {
  constructor() { this.p = []; this.n = []; this.c = []; this.uv = []; }
  add(geo, m, col, us = 1, vs = 1) {
    const P = geo.attributes.position, N = geo.attributes.normal, U = geo.attributes.uv, nm = new THREE.Matrix3().getNormalMatrix(m), v = V3(0, 0, 0), n = V3(0, 0, 0), c = typeof col === 'number' ? C(col) : col;
    for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i).applyMatrix4(m); n.fromBufferAttribute(N, i).applyMatrix3(nm).normalize(); this.p.push(v.x, v.y, v.z); this.n.push(n.x, n.y, n.z); this.c.push(c.r, c.g, c.b); this.uv.push(U ? U.getX(i) * us : 0, U ? U.getY(i) * vs : 0); }
  }
  mesh(mat, shadow = true) {
    if (!this.p.length) return null; const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(this.n, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(this.c, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(this.uv, 2));
    g.computeBoundingSphere(); const me = new THREE.Mesh(g, mat); me.castShadow = shadow; me.receiveShadow = true; return me;
  }
}
// a kit of merged builders for one monument, in its own local frame (x = away from the road, z = along the road, y = up)
class Kit {
  constructor() { this.st = new M(); this.col = new M(); this.dk = new M(); this.lf = new M(); this.extra = []; }
  box(w, h, d, x, y, z, col = 0xece6da, ry = 0, b = this.st) { b.add(BOX, mtx(x, y, z, ry, w, h, d), col, Math.max(1, (w + d) / 8), Math.max(1, h / 8)); }
  cyl(r, h, x, y, z, col = 0xece6da, g = CYL12, b = this.st, sx = 1, sz = 1) { b.add(g, mtx(x, y, z, 0, r * sx, h, r * sz), col, Math.max(1, r), Math.max(1, h / 8)); }
  column(r, h, x, y, z, col = 0xf1ece2) { this.box(r * 2.6, r * 0.8, r * 2.6, x, y, z, col); this.col.add(CYL12, mtx(x, y + r * 0.8, z, 0, r, h - r * 1.6, r), col, 1, Math.max(1, h / 10)); this.box(r * 2.6, r * 0.8, r * 2.6, x, y + h - r * 0.8, z, col); }
  pediment(w, h, d, x, y, z, col = 0xf1ece2) { this.st.add(PRISM, mtx(x, y + h / 3, z, 0, d, h / 1.5, w / 1.732), col); }
  statue(x, y, z, s = 1, mat = 'st', col = 0xf4f1ea) { const b = mat === 'br' ? (this.br ||= new M()) : this.st; b.add(CYL8, mtx(x, y, z, 0, 0.45 * s, 2.1 * s, 0.35 * s), col); b.add(BALL, mtx(x, y + 2.45 * s, z, 0, 0.36 * s, 0.4 * s, 0.36 * s), col); }
  group() {
    const g = new THREE.Group();
    for (const [b, m] of [[this.st, stoneMat], [this.col, columnMat], [this.dk, darkMat], [this.lf, leafMat], [this.br, bronzeMat], [this.gd, goldMat], [this.pool, poolMat], [this.pole, poleMat], [this.lamp, lampMat], [this.pl, plateMat], [this.pa, pastaMat], [this.yk, yolkMat], [this.fk, silverMat]]) if (b) { const me = b.mesh(m, m !== poolMat); if (me) g.add(me); }
    if (this.glow && this.glow.length) g.add(glowPoints(this.glow));
    for (const e of this.extra) g.add(e); return g;
  }
}

function glowPoints(arr) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(arr, 3)); const p = new THREE.Points(g, glowMat); p.frustumCulled = false; return p; }
// a street lamp in a Kit's local frame
function kitLamp(k, x, y, z, ry = 0) { (k.pole ||= new M()).add(CYL8, mtx(x, y, z, 0, 0.13, 5.6, 0.13), C(0xffffff)); (k.lamp ||= new M()).add(BALL, mtx(x, y + 5.9, z, 0, 0.42, 0.5, 0.42), C(0xffffff)); (k.glow ||= []).push(x, y + 5.9, z); }

// ---------- the monuments ----------
const TRAV = 0xeadfc8, MARBLE = 0xf4f1ea, BRICK = 0xc8956c, LEAD = 0xa9b7bd;
function arcoCostantino() { // spans the road: drive through the central arch
  const k = new Kit(), W = 23, D = 10;
  for (const sx of [-1, 1]) {
    k.box(7, 20, D, sx * 19.5, 0, 0, TRAV); // pier
    k.box(3.4, 9, 0.4, sx * 19.5, 0, D / 2 + 0.05, 0x3a332b, 0, k.dk); k.box(3.4, 9, 0.4, sx * 19.5, 0, -D / 2 - 0.05, 0x3a332b, 0, k.dk); // little side arches
    for (const z of [-1, 1]) {
      for (const x of [16.9, 22.1]) { k.box(2.2, 3.2, 2.2, sx * x, 0, z * (D / 2 + 1.1), TRAV); k.column(0.7, 13.5, sx * x, 3.2, z * (D / 2 + 1.1), 0xf0e6d2); k.box(2.2, 1.2, 2.2, sx * x, 16.7, z * (D / 2 + 1.1), TRAV); k.statue(sx * x, 17.9, z * (D / 2 + 1.1), 1.25); }
      k.cyl(1.6, 0.3, sx * 19.5, 12.5, z * (D / 2 + 0.05), 0xe2d6bf, CYL24, k.st);
    }
  }
  k.box(W + 0.2, 5, D, 0, 15, 0, TRAV); // over the opening
  k.box(46, 1.4, D + 1.2, 0, 19.6, 0, 0xf0e6d2); // cornice
  k.box(46, 7, D, 0, 21, 0, TRAV); // attic
  for (const z of [-1, 1]) k.box(15, 5, 0.3, 0, 22, z * (D / 2 + 0.1), 0xd9ccb2); // inscription panels
  k.box(47, 1, D + 1.4, 0, 28, 0, 0xf0e6d2);
  const arc = new THREE.Mesh(new THREE.TorusGeometry(11.6, 0.7, 8, 32, Math.PI), stoneMat); arc.position.set(0, 3.6, 0); arc.scale.z = 15; arc.castShadow = true; k.extra.push(arc);
  return k.group();
}
function colosseo() { // the amphitheatre: three arcaded rings, the attic, the broken outer ring on the far side
  const k = new Kit(), a = 50, b = 42, N = 72, LV = [[0, 10.5], [10.5, 11.5], [22, 11.5]];
  const pt = (t, sc = 1) => V3(Math.cos(t) * b * sc, 0, Math.sin(t) * a * sc);
  for (let i = 0; i < N; i++) {
    const t0 = i / N * Math.PI * 2, t1 = (i + 1) / N * Math.PI * 2, p0 = pt(t0), p1 = pt(t1), mid = p0.clone().add(p1).multiplyScalar(0.5), L = p0.distanceTo(p1), ry = Math.atan2(p1.x - p0.x, p1.z - p0.z) + Math.PI / 2;
    const out = V3(mid.x / b, 0, mid.z / a).normalize(), cosx = Math.cos(t0);
    const levels = cosx > 0.62 ? 2 : cosx > 0.4 ? 3 : 4; // the far side is broken, like the real one
    const at = (r, y) => [mid.x - out.x * r, y, mid.z - out.z * r];
    for (let l = 0; l < Math.min(3, levels); l++) {
      const [y, h] = LV[l];
      const pier = p0.clone().lerp(p1, 0.0); k.box(L * 0.34, h, 2.6, pier.x, y, pier.z, TRAV, ry);
      const [sx, sy, sz] = at(0, y + h - 2.6); k.box(L, 2.6, 2.6, sx, sy, sz, TRAV, ry); // spandrel + entablature
      k.box(L * 1.02, 0.6, 3.2, sx, y + h - 0.6, sz, 0xf2e8d4, ry);
      { const w = L * 0.66; k.st.add(ARCHFILL, mtx(sx, y + h - 2.6 - w / 2, sz, ry, w, w, 2.6), C(TRAV)); } // the round top of each arch
      const [dx, dy, dz] = at(2.2, y); k.box(L, h - 2.6, 0.4, dx, dy, dz, 0x3b342c, ry, k.dk); // shadowed ambulatory behind the arches
      k.col.add(CYL8, mtx(pier.x + out.x * 1.4, y, pier.z + out.z * 1.4, 0, 0.45, h - 2.6, 0.45), C(0xf1e7d3), 1, 1);
    }
    if (levels === 4) { const [sx, , sz] = at(0, 0); k.box(L * 1.01, 8.5, 2.6, sx, 33.5, sz, TRAV, ry); if (i % 2 === 0) { const [wx, , wz] = at(-1.35, 0); k.box(L * 0.3, 1.6, 0.2, wx, 37, wz, 0x3b342c, ry, k.dk); } }
    // the inner ring and the seating
    const q0 = pt(t0, 0.86), q1 = pt(t1, 0.86); k.box(q0.distanceTo(q1) * 1.02, 26, 2.2, (q0.x + q1.x) / 2, 0, (q0.z + q1.z) / 2, 0xd9cdb4, ry);
  }
  k.st.add(new THREE.CylinderGeometry(1, 0.62, 1, 48, 1, true).translate(0, 0.5, 0).toNonIndexed(), mtx(0, 8, 0, 0, b * 0.84, 18, a * 0.84), C(0xcbbd9f));
  k.st.add(CYL40, mtx(0, 0, 0, 0, b * 0.52, 8.2, a * 0.52), C(0xd8b98a)); // the arena floor
  return k.group();
}
function fori() { // Roman Forum: temple of Saturn, the three columns of Castor and Pollux, broken columns, Trajan's column
  const k = new Kit(), rr = rng(51);
  k.box(12, 6, 22, 14, 0, -30, 0xd8ccb3); for (let i = 0; i < 6; i++) k.column(0.75, 11, 9, 6, -30 - 8 + i * 3.2); for (const z of [-38, -22]) k.column(0.75, 11, 12, 6, z);
  k.box(5, 2.4, 20, 10.5, 17, -30, 0xefe7d6); k.box(5.6, 0.7, 20.6, 10.5, 19.4, -30, 0xf4ecdd);
  k.box(10, 7, 10, 30, 0, 18, 0xd8ccb3); for (let i = 0; i < 3; i++) k.column(0.85, 12.5, 27, 7, 14 + i * 4); k.box(3.6, 2.6, 12.5, 27, 19.5, 18, 0xefe7d6);
  for (let i = 0; i < 16; i++) { const x = 8 + rr() * 50, z = -60 + rr() * 120; if (rr() < 0.6) k.column(0.6, 1 + rr() * 4.5, x, 0, z, 0xe8e0cf); else k.col.add(CYL12, mtx(x, 0.6, z, rr() * 3, 0.6, 3 + rr() * 3, 0.6, Math.PI / 2), C(0xe8e0cf)); }
  for (let i = 0; i < 6; i++) k.box(6 + rr() * 6, 0.6 + rr() * 2, 4 + rr() * 6, 15 + rr() * 40, 0, -60 + rr() * 120, 0xcdbfa4, rr() * 2);
  k.box(5.6, 5.6, 5.6, 22, 0, 62, 0xe6dcc8); const tc = new THREE.Mesh(new THREE.CylinderGeometry(1.8, 1.95, 30, 24), trajanMat); tc.material.map.repeat.set(2, 5); tc.position.set(22, 20.6, 62); tc.castShadow = true; k.extra.push(tc);
  k.box(4.2, 1.2, 4.2, 22, 35.6, 62, 0xe6dcc8); k.statue(22, 36.8, 62, 1.1, 'br', 0x5a8a70);
  return k.group();
}
function vittoriano() { // the "Altare della Patria": stairs, terraces, the long colonnade, two bronze quadrigas
  const k = new Kit(), W = 50;
  for (let i = 0; i < 10; i++) k.box(1.4, (i + 1) * 1.0, 40, i * 1.4 + 0.7, 0, 0, MARBLE);
  k.box(31, 10, 2 * W, 29.5, 0, 0, MARBLE); k.box(31.4, 0.8, 2 * W + 0.4, 29.5, 10, 0, 0xffffff);
  k.box(8, 7, 6, 20, 10.8, 0, MARBLE); // pedestal of the equestrian statue
  { const br = (k.br ||= new M()); br.add(BOX, mtx(20, 19.4, 0, 0, 1.6, 2.4, 6), C(0x4f7d64)); for (const [dx, dz] of [[-0.5, -2.2], [0.5, -2.2], [-0.5, 2.2], [0.5, 2.2]]) br.add(CYL8, mtx(20 + dx, 17.8, dz, 0, 0.3, 2.2, 0.3), C(0x4f7d64)); br.add(BOX, mtx(20, 20.8, -3.3, -0.0, 1, 2.6, 1.4, -0.5), C(0x4f7d64)); k.statue(20, 21.6, 0.3, 1.2, 'br', 0x4f7d64); }
  for (let i = 0; i < 8; i++) k.box(1.2, 10.8 + (i + 1) * 1.15, 22, 18.5 + i * 1.2, 0, 0, MARBLE);
  k.box(21, 20, 2 * W, 34.5, 0, 0, MARBLE);
  for (let i = 0; i < 16; i++) { const z = -36 + i * 4.8; k.column(0.9, 15, 26.5, 20, z, 0xfbf8f2); }
  k.box(6, 15, 76, 31.5, 20, 0, 0xf0ece4); k.box(9.5, 3.4, 80, 29, 35, 0, 0xffffff);
  for (const sz of [-1, 1]) {
    k.box(16, 20, 12, 32, 20, sz * 44, MARBLE); for (const dz of [-3.6, 3.6]) k.column(0.9, 15, 23.6, 20, sz * 44 + dz, 0xfbf8f2);
    k.box(17, 2.6, 13, 32, 40, sz * 44, 0xffffff);
    const br = (k.br ||= new M()); br.add(BOX, mtx(30, 42.6, sz * 44, 0, 3, 2.6, 4), C(0x4f7d64));
    for (let h = 0; h < 4; h++) { br.add(BOX, mtx(26.5, 43.2, sz * 44 - 3 + h * 2, 0, 3.2, 1.6, 0.9), C(0x4f7d64)); br.add(BOX, mtx(25.2, 44.4, sz * 44 - 3 + h * 2, 0, 1.0, 1.6, 0.7, 0, 0.5), C(0x4f7d64)); }
    k.statue(31, 45.2, sz * 44, 1.3, 'br', 0x4f7d64);
  }
  return k.group();
}
function trinita() { // Trinità dei Monti at the top of the Spanish Steps
  const k = new Kit(), P = 0xf1ddc9;
  k.box(5, 22, 28, 2.5, 0, 0, P); k.box(5.6, 1.2, 28.6, 2.5, 22, 0, 0xfaf0e2);
  k.box(0.4, 7, 4, -0.1, 0, 0, 0x3b2f27, 0, k.dk);
  k.pediment(14, 4, 5, 2.5, 22, 0, P);
  for (const sz of [-1, 1]) { k.box(5, 12, 5, 2.5, 23, sz * 10.5, P); k.box(0.3, 4.5, 2, -0.05, 28, sz * 10.5, 0x3b2f27, 0, k.dk); k.st.add(CONE10, mtx(2.5, 35, sz * 10.5, 0, 3, 4, 3), C(0x8a8f92)); }
  for (const z of [-7, -3, 3, 7]) k.column(0.55, 10, -0.6, 0, z, 0xfaf0e2);
  k.box(18, 20, 24, 14, 0, 0, P);
  return k.group();
}
function obelisk(h = 16, base = 3) { const k = new Kit(); k.box(base * 1.6, base, base * 1.6, 0, 0, 0, 0xe8ddc6); k.box(base * 1.2, 0.8, base * 1.2, 0, base, 0, 0xf2ead8); k.st.add(TAPER, mtx(0, base + 0.8, 0, 0, base * 0.42, h, base * 0.42), C(0xe0cfae)); k.st.add(CONE4, mtx(0, base + 0.8 + h, 0, 0, base * 0.3, base * 0.6, base * 0.3), C(0xe0cfae)); k.statue(0, base + 1.2 + h + base * 0.5, 0, 0.35, 'br', 0x4f7d64); return k.group(); }
function barcaccia() { const k = new Kit(); k.cyl(7, 0.8, 0, 0, 0, 0xd9cdb4, CYL24); (k.pool = new M()).add(CYL24, mtx(0, 0.6, 0, 0, 6.4, 0.3, 6.4), C(0xffffff)); k.st.add(BALL, mtx(0, 0.8, 0, 0, 2.2, 1.0, 4.4), C(0xe4d8c0)); k.st.add(BOX, mtx(0, 1.2, 0, 0, 1.4, 1.2, 3), C(0xd2c5ab)); return k.group(); }
function twinChurch() { // Piazza del Popolo: one of the "twin" churches
  const k = new Kit(); k.box(16, 14, 16, 8, 0, 0, 0xeee4d2); for (const z of [-4.5, -1.5, 1.5, 4.5]) k.column(0.6, 10, -1.2, 0, z, 0xfaf5ea); k.box(2.6, 1.6, 12, -0.5, 10, 0, 0xfaf5ea); k.pediment(12, 3, 2.6, -0.5, 11.6, 0, 0xfaf5ea);
  k.cyl(6, 5, 8, 14, 0, 0xe9dcc4, CYL24); k.st.add(DOME, mtx(8, 19, 0, 0, 6.4, 7, 6.4), C(LEAD)); k.cyl(1, 2.4, 8, 25.6, 0, 0xf2ead8, CYL12); k.st.add(CONE10, mtx(8, 28, 0, 0, 1.2, 2.4, 1.2), C(LEAD));
  return k.group();
}
function pantheon() {
  const k = new Kit(), G = 0xe3d9c4;
  for (let i = 0; i < 3; i++) k.box(10 - i * 0.8, 0.7 * (i + 1), 36, 4 + i * 0.4, 0, 0, 0xddd2bb);
  for (let i = 0; i < 8; i++) k.column(0.8, 12.5, 2.2, 2.1, -15 + i * 4.3, 0xe9e1d0);
  for (const z of [-15, -10.7, 10.7, 15]) k.column(0.8, 12.5, 6.5, 2.1, z, 0xe9e1d0);
  k.box(9.6, 2.6, 34, 4.5, 14.6, 0, G); k.box(0.2, 1.2, 18, -0.4, 15.3, 0, 0x9d8f78, 0, k.dk);
  k.pediment(34, 7, 9.6, 4.5, 17.2, 0, G);
  k.box(7, 23, 30, 12.5, 0, 0, G); k.box(0.4, 9, 6, 9, 2.1, 0, 0x2f2a24, 0, k.dk);
  k.cyl(22, 22, 37, 0, 0, 0xd6c6a6, CYL40); for (const y of [7, 14, 21]) k.cyl(22.4, 0.7, 37, y, 0, 0xe6dcc6, CYL40);
  for (let i = 0; i < 3; i++) k.cyl(22.6 - i * 1.6, 1.2, 37, 22 + i * 1.2, 0, 0xc9bfae, CYL40);
  k.st.add(DOME, mtx(37, 23, 0, 0, 21.5, 16, 21.5), C(0xb5b8b4)); k.cyl(4.2, 0.25, 37, 38.9, 0, 0x2a2622, CYL24, k.dk);
  return k.group();
}
function trevi() {
  const k = new Kit(), cream = 0xf3e6cf;
  k.facade = new M(); k.facade.add(BOX, mtx(10, 0, 0, 0, 18, 26, 54), C(0xf1dcc0), 54 / 5, 26 / 3.6);
  k.box(3, 27, 18, -0.5, 0, 0, cream); k.box(3.6, 1.4, 54.6, -0.8, 26, 0, 0xfbf3e3);
  for (const z of [-7, -3, 3, 7]) k.column(0.95, 18, -2.6, 6, z, 0xfaf4e8);
  k.box(1, 14, 5, -2.2, 6, 0, 0x463d33, 0, k.dk); k.st.add(DOME, mtx(-2.4, 20, 0, 0, 2.6, 2.6, 2.6, -Math.PI / 2), C(0xece0ca));
  for (const z of [-7, -3, 3, 7]) k.statue(-2.6, 27.4, z, 0.9);
  k.statue(-5, 4.6, 0, 1.9, 'st', 0xffffff); // Oceanus
  for (const z of [-5, 5]) { k.st.add(BOX, mtx(-9, 2.2, z * 0.6, 0, 1.4, 1.8, 3.4), C(0xfbfbf8)); k.st.add(BOX, mtx(-10.4, 3.6, z * 0.6, 0, 0.9, 1.8, 0.9, 0, 0.6), C(0xfbfbf8)); }
  const rr = rng(9); for (let i = 0; i < 26; i++) k.st.add(ROCK, mtx(-3 - rr() * 7, rr() * 3, -16 + rr() * 32, rr() * 3, 1.4 + rr() * 2, 1 + rr() * 1.8, 1.4 + rr() * 2, rr()), C(0xece6d8));
  k.box(17, 1.2, 38, -12.5, 0, 0, 0xdcd0b8); (k.pool = new M()).add(BOX, mtx(-12.5, 0.4, 0, 0, 15.8, 1.0, 36.6), C(0xffffff));
  const g = k.group(); const f = k.facade.mesh(facadeMat); if (f) g.add(f); return g;
}
function castello() { // Castel Sant'Angelo
  const k = new Kit();
  k.box(56, 9, 56, 38, 0, 0, 0xcfa985); for (const [x, z] of [[11, -27], [65, -27], [11, 27], [65, 27]]) k.cyl(5, 12, x, 0, z, 0xc99f79, CYL24);
  k.cyl(26, 22, 38, 9, 0, BRICK, CYL40); k.cyl(26.6, 1.4, 38, 30, 0, 0xe8dcc4, CYL40);
  k.box(28, 9, 26, 40, 31, 0, 0xe0c39f); k.box(14, 7, 14, 40, 40, 0, 0xe7d4b8); for (let i = 0; i < 8; i++) k.box(0.3, 2.2, 1.6, 25.9, 33, -10 + i * 2.8, 0x3a3029, 0, k.dk);
  const br = (k.br ||= new M()); br.add(CYL8, mtx(40, 47, 0, 0, 0.9, 4.5, 0.9), C(0x5f8f76)); br.add(BALL, mtx(40, 52, 0, 0, 0.7, 0.7, 0.7), C(0x5f8f76));
  for (const sz of [-1, 1]) br.add(BOX, mtx(40.4, 49.5, sz * 1.6, 0, 0.3, 3.4, 2.4, 0, sz * 0.3), C(0x5f8f76));
  return k.group();
}
function sanPietro() { // St Peter's: Bernini's colonnade, the obelisk, the facade and the great dome
  const k = new Kit(), T2 = 0xf1e6d0;
  for (const sz of [-1, 1]) for (let i = 0; i <= 20; i++) { const t = (i / 20) * Math.PI * 0.62 + 0.25, x = 30 - Math.cos(t) * 32, z = sz * Math.sin(t) * 34; k.column(0.85, 12, x, 0, z, 0xf7f0e2); if (i % 2 === 0) k.statue(x, 13.2, z, 0.8); }
  for (const sz of [-1, 1]) for (let i = 0; i < 20; i++) { const t0 = (i / 20) * Math.PI * 0.62 + 0.25, t1 = ((i + 1) / 20) * Math.PI * 0.62 + 0.25, x0 = 30 - Math.cos(t0) * 32, z0 = sz * Math.sin(t0) * 34, x1 = 30 - Math.cos(t1) * 32, z1 = sz * Math.sin(t1) * 34; k.box(Math.hypot(x1 - x0, z1 - z0) * 1.05, 1.4, 3, (x0 + x1) / 2, 11.8, (z0 + z1) / 2, 0xf3ead8, Math.atan2(x1 - x0, z1 - z0) + Math.PI / 2); }
  const ob = obelisk(22, 3); ob.position.set(30, 0, 0); k.extra.push(ob);
  for (let i = 0; i < 5; i++) k.box(4, 0.6 * (i + 1), 60, 64 + i * 1.2, 0, 0, 0xe4dac6);
  k.box(8, 46, 70, 74, 0, 0, T2); for (let i = 0; i < 8; i++) k.column(1.4, 30, 69.4, 3, -26 + i * 7.4, 0xfaf4e8);
  k.box(9, 3, 72, 73.5, 33, 0, 0xfbf5ea); for (let i = 0; i < 13; i++) k.statue(70, 46.2, -30 + i * 5, 1.3);
  k.box(1, 8, 4, 69.8, 3, 0, 0x2f2924, 0, k.dk); for (const z of [-11, 11]) k.box(1, 6, 3, 69.8, 3, z, 0x2f2924, 0, k.dk);
  k.box(60, 42, 44, 108, 0, 0, 0xeadcc4);
  k.cyl(20, 15, 112, 42, 0, 0xf0e4cc, CYL40); for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; k.column(0.8, 13, 112 + Math.cos(a) * 20.6, 42, Math.sin(a) * 20.6, 0xfaf4e8); }
  k.st.add(DOME, mtx(112, 57, 0, 0, 20, 27, 20), C(0x9fb5bf));
  for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; k.st.add(new THREE.TorusGeometry(1, 0.016, 4, 24, Math.PI / 2).rotateY(Math.PI / 2).toNonIndexed(), mtx(112, 57, 0, a, 20, 27, 20), C(0xe8eef0)); }
  k.cyl(3.4, 7, 112, 83.5, 0, 0xf3ead8, CYL12); k.st.add(CONE10, mtx(112, 90.5, 0, 0, 3.6, 4, 3.6), C(0x9fb5bf)); (k.gd = new M()).add(BALL, mtx(112, 95, 0, 0, 0.9, 0.9, 0.9), C(0xffffff));
  for (const sz of [-1, 1]) { k.cyl(6, 6, 104, 42, sz * 26, 0xf0e4cc, CYL24); k.st.add(DOME, mtx(104, 48, sz * 26, 0, 6, 8, 6), C(0x9fb5bf)); }
  return k.group();
}
function navona() { // Piazza Navona: long oval square, Bernini's Four Rivers fountain with its obelisk, two more fountains, Sant'Agnese
  const k = new Kit(), X = 18;
  k.box(30, 0.25, 120, X, -0.05, 0, 0xd8cbb0); // the square's paving
  for (const z of [-44, 0, 44]) {
    const big = z === 0, R = big ? 9 : 6;
    k.cyl(R, 0.9, X, 0, z, 0xd9cdb4, CYL40, k.st, 1, 1.5); (k.pool ||= new M()).add(CYL40, mtx(X, 0.55, z, 0, R - 0.6, 0.4, (R - 0.6) * 1.5), C(0xffffff));
    if (big) {
      for (let i = 0; i < 7; i++) k.st.add(ROCK, mtx(X + (i % 3 - 1) * 2.2, 0.6 + (i > 3 ? 2.6 : 0), z + ((i * 1.7) % 3 - 1.5) * 2.2, i, 3.2 - (i > 3) * 1.1, 2.6, 3.4 - (i > 3) * 1.1), C(0xcfc3aa));
      for (const [dx, dz] of [[-3.8, -5], [3.8, -5], [-3.8, 5], [3.8, 5]]) k.statue(X + dx, 1.2, z + dz, 1.15, 'st', MARBLE);
      k.box(2.6, 1.4, 2.6, X, 5.2, z, 0xe8ddc6); k.st.add(TAPER, mtx(X, 6.6, z, 0, 1.05, 16, 1.05), C(0xe6d3b0)); k.st.add(CONE4, mtx(X, 22.6, z, 0, 0.8, 1.5, 0.8), C(0xe6d3b0)); k.statue(X, 24.1, z, 0.3, 'br', 0x4f7d64);
    } else { k.cyl(1, 2.4, X, 0.8, z, 0xe4d8c0); k.cyl(2.2, 0.5, X, 3.2, z, 0xe4d8c0, CYL24); k.statue(X, 3.7, z, 0.75, 'st', MARBLE); }
    for (const [dx, dz] of [[-R - 3, -R], [-R - 3, R], [R + 3, -R], [R + 3, R]]) kitLamp(k, X + dx, 0, z + dz * 1.2);
  }
  // Sant'Agnese in Agone: concave facade, dome, two bell towers
  const CX = X + 22;
  k.box(10, 20, 30, CX + 5, 0, 0, 0xf0e2c4); k.box(10.6, 1.4, 31, CX + 5, 20, 0, 0xfaf3e2);
  for (let i = 0; i < 6; i++) k.column(0.8, 15, CX - 0.6, 2, -9 + i * 3.6, 0xfbf6ea); k.pediment(13, 4.6, 3, CX - 0.6, 18, 0, 0xfaf3e2);
  for (let i = 0; i < 5; i++) k.box(1.2, 0.4 * (i + 1), 16, CX - 2.6 - i * 1.2, 0, 0, MARBLE);
  k.box(1, 6, 3.4, CX - 0.1, 2, 0, 0x3a2f26, 0, k.dk);
  k.cyl(8.5, 7, CX + 6, 21.4, 0, 0xf0e2c4, CYL24); k.st.add(DOME, mtx(CX + 6, 28.4, 0, 0, 8.6, 9, 8.6), C(LEAD)); k.cyl(1.5, 3, CX + 6, 37, 0, 0xfaf3e2);
  for (const sz of [-1, 1]) { k.box(7, 30, 7, CX + 4, 0, sz * 17, 0xf0e2c4); k.box(5, 6, 5, CX + 4, 30, sz * 17, 0xfaf3e2); k.box(2, 4, 0.3, CX + 0.4, 31, sz * 17, 0x3a2f26, 0, k.dk); k.st.add(CONE4, mtx(CX + 4, 36, sz * 17, 0, 2.6, 3, 2.6), C(LEAD)); }
  return k.group();
}
const boccaTex = canvasTex(256, 256, (g, w, h) => { // a stone face disc: hair and beard all around, open eyes and mouth
  g.fillStyle = '#b8ae9d'; g.beginPath(); g.arc(128, 128, 126, 0, 7); g.fill();
  g.strokeStyle = 'rgba(80,70,58,.55)'; g.lineWidth = 5; g.beginPath(); g.arc(128, 128, 112, 0, 7); g.stroke();
  for (let i = 0; i < 48; i++) { const a = i / 48 * 6.283; g.lineWidth = 3; g.beginPath(); g.moveTo(128 + Math.cos(a) * 80, 128 + Math.sin(a) * 80); g.lineTo(128 + Math.cos(a + 0.12) * 108, 128 + Math.sin(a + 0.12) * 108); g.stroke(); }
  g.fillStyle = '#c9c0b0'; g.beginPath(); g.ellipse(128, 132, 70, 78, 0, 0, 7); g.fill();
  g.fillStyle = '#2a241e'; for (const x of [98, 158]) { g.beginPath(); g.ellipse(x, 108, 14, 10, 0, 0, 7); g.fill(); }
  g.beginPath(); g.ellipse(128, 176, 24, 15, 0, 0, 7); g.fill();
  g.strokeStyle = 'rgba(70,60,50,.6)'; g.lineWidth = 4; g.beginPath(); g.moveTo(128, 112); g.lineTo(120, 148); g.lineTo(136, 148); g.stroke();
  g.beginPath(); g.moveTo(80, 92); g.quadraticCurveTo(98, 84, 116, 92); g.moveTo(140, 92); g.quadraticCurveTo(158, 84, 176, 92); g.stroke();
});
function bocca() { // Santa Maria in Cosmedin: brick portico, the Romanesque bell tower, and the Bocca della Verità on the portico wall
  const k = new Kit();
  k.box(14, 9, 30, 13, 0, 0, BRICK); k.box(14.6, 0.8, 30.6, 13, 9, 0, 0xe9dcc4);
  for (let i = 0; i < 6; i++) k.box(0.4, 5.5, 3, 5.9, 0, -12.5 + i * 5, 0x3a2f26, 0, k.dk); // portico arches
  k.box(10, 5, 28, 16, 9.8, 0, 0xe9dcc4); k.pediment(28, 4, 10, 16, 14.8, 0, BRICK);
  k.box(7, 34, 7, 12, 0, -19, BRICK); for (let f = 0; f < 6; f++) { k.box(7.4, 0.5, 7.4, 12, 11 + f * 4, -19, 0xe9dcc4); for (const z of [-1.4, 1.4]) k.box(0.3, 2.4, 1.2, 8.4, 11.8 + f * 4, -19 + z, 0x3a2f26, 0, k.dk); }
  k.st.add(CONE4, mtx(12, 34, -19, 0, 5.2, 3.2, 5.2), C(0xb4583a));
  const disc = new THREE.Mesh(new THREE.CircleGeometry(2.3, 40), new THREE.MeshStandardMaterial({ map: boccaTex, roughness: 0.9 })); disc.position.set(5.6, 3.4, 2.5); disc.rotation.y = -Math.PI / 2; k.extra.push(disc);
  kitLamp(k, 3, 0, -6); kitLamp(k, 3, 0, 9);
  return k.group();
}
const plaqueTex = canvasTex(512, 128, (g, w, h) => { g.fillStyle = '#efe4cc'; g.fillRect(0, 0, w, h); g.strokeStyle = '#a38b5e'; g.lineWidth = 8; g.strokeRect(8, 8, w - 16, h - 16);
  g.fillStyle = '#6b4c22'; g.font = 'bold 64px Georgia, serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('CARBONARA', w / 2, h / 2 + 4); });
function carbonara() { // a giant plate of spaghetti alla carbonara on a travertine pedestal, with the fork still twirling
  const k = new Kit(), X = 16, r = rng(4242), P = 7.1;
  k.cyl(10.5, 1.2, X, 0, 0, 0xe8dcc4, CYL40); k.cyl(8.6, 4.6, X, 1.2, 0, TRAV, CYL40); k.cyl(9.3, 0.6, X, 5.8, 0, 0xf2e8d4, CYL40);
  (k.pl = new M()).add(CYL40, mtx(X, 6.4, 0, 0, 10.5, 0.7, 10.5), C(0xffffff)); k.pl.add(new THREE.TorusGeometry(10.5, 0.55, 8, 48).rotateX(Math.PI / 2).toNonIndexed(), mtx(X, P, 0), C(0xf6f2ea));
  k.pa = new M(); k.pa.add(DOME, mtx(X, P, 0, 0, 7.4, 4.6, 7.4), C(0xffffff));
  const TOR = [2.2, 3.4, 4.6, 5.8].map(R => new THREE.TorusGeometry(R, 0.3, 5, 40).toNonIndexed());
  for (let i = 0; i < (isMobile ? 34 : 50); i++) { const lvl = r(), g = TOR[Math.min(3, Math.floor((1 - lvl) * 4 * (0.6 + r() * 0.5)))]; k.pa.add(g, mtx(X + (r() - 0.5) * 2.5, P + 0.6 + lvl * 4.6, (r() - 0.5) * 2.5, r() * 6.28, 1, 1, 1, Math.PI / 2 + (r() - 0.5) * 0.9, (r() - 0.5) * 0.9), C(0xffffff)); }
  const sp = (a, f) => [X + Math.cos(a) * 7.4 * Math.cos(f), P + 4.6 * Math.sin(f) + 0.3, Math.sin(a) * 7.4 * Math.cos(f)];
  for (let i = 0; i < 22; i++) { const [x, y, z] = sp(r() * 6.28, 0.25 + r() * 1.0); k.lf.add(BOX, mtx(x, y, z, r() * 6, 1.3, 0.55, 0.9, r() - 0.5), C(0xb4513a)); k.lf.add(BOX, mtx(x, y + 0.55, z, r() * 6, 1.1, 0.22, 0.8), C(0xf6dcc8)); } // guanciale
  for (let i = 0; i < 90; i++) { const [x, y, z] = sp(r() * 6.28, r() * 1.4); k.lf.add(BOX, mtx(x, y + 0.2, z, r() * 6, 0.22, 0.22, 0.22), C(0x1d1a17)); } // pepper
  for (let i = 0; i < 46; i++) { const [x, y, z] = sp(r() * 6.28, r() * 1.4); k.lf.add(BOX, mtx(x, y + 0.25, z, r() * 6, 0.5, 0.1, 0.4), C(0xfffbe8)); } // pecorino flakes
  (k.yk = new M()).add(BALL, mtx(X - 1.5, P + 5.1, 1.2, 0, 1.6, 1.1, 1.6), C(0xffffff)); // the yolk
  const fork = new THREE.Group();
  const fb = (w, h, d, x, y) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d).translate(0, h / 2, 0), silverMat); m.position.set(x, y, 0); m.castShadow = true; fork.add(m); };
  fb(0.9, 11, 0.4, 0, 4.4); fb(2.2, 1.2, 0.4, 0, 3.2); for (let t = 0; t < 4; t++) fb(0.28, 3.4, 0.28, -0.84 + t * 0.56, 0);
  for (let t = 0; t < 4; t++) { const tw = new THREE.Mesh(new THREE.TorusGeometry(1.5 + t * 0.1, 0.32, 5, 28), pastaMat); tw.rotation.x = Math.PI / 2; tw.rotation.y = (t - 1.5) * 0.25; tw.position.y = 0.7 + t * 0.6; fork.add(tw); }
  fork.position.set(X + 2.2, P + 4.2, -1.2); fork.rotation.set(0.25, 0.4, -0.38); k.extra.push(fork);
  const pq = new THREE.Mesh(new THREE.PlaneGeometry(9, 2.25), new THREE.MeshStandardMaterial({ map: plaqueTex, roughness: 0.8 })); pq.position.set(X - 8.75, 3.4, 0); pq.rotation.y = -Math.PI / 2; k.extra.push(pq);
  kitLamp(k, X - 11.5, 0, -8); kitLamp(k, X - 11.5, 0, 8);
  return k.group();
}
function fountain() { const k = new Kit(); k.cyl(6, 0.9, 0, 0, 0, 0xd9cdb4, CYL24); (k.pool = new M()).add(CYL24, mtx(0, 0.6, 0, 0, 5.4, 0.4, 5.4), C(0xffffff)); k.cyl(1.2, 2.6, 0, 0, 0, 0xe4d8c0, CYL12); k.cyl(2.6, 0.5, 0, 2.6, 0, 0xe4d8c0, CYL24); k.statue(0, 3.1, 0, 0.6); return k.group(); }

function ponte() { // Ponte Sant'Angelo: travertine arches over the Tiber, the angels on the parapets, embankment walls
  const k = new Kit(), L = TIBER[1] - TIBER[0] + 14, W = ROAD_HW + 1.6;
  k.box(2 * W + 1, 1.6, L, 0, -1.7, 0, TRAV); // deck
  for (const sx of [-1, 1]) { k.box(0.9, 1.3, L, sx * (W + 0.1), -0.1, 0, 0xf0e6d2); for (let z = -L / 2 + 6; z < L / 2 - 3; z += 9) { k.box(1.3, 1.6, 1.3, sx * (W + 0.1), 1.2, z, 0xf0e6d2); k.statue(sx * (W + 0.1), 2.8, z, 0.85, 'st', MARBLE); } }
  for (const z of [-L / 2 + 16, 0, L / 2 - 16]) { k.box(2 * W - 2, 12, 5, 0, -13, z, TRAV); k.box(2 * W - 1, 1, 7, 0, -12.5, z, 0xe2d5bc); }
  for (let i = 0; i < 2; i++) { const arc = new THREE.Mesh(new THREE.TorusGeometry(9, 1.3, 6, 20, Math.PI), stoneMat); arc.position.set(0, -11.6, (i - 0.5) * (L - 32)); arc.rotation.y = Math.PI / 2; arc.scale.z = W * 1.7; k.extra.push(arc); }
  for (const sz of [-1, 1]) k.box(520, 11, 3, 0, -11, sz * (L / 2 + 1), 0xd9ccb0); // the "muraglioni" along the river
  (k.pool = new M()).add(BOX, mtx(0, -8.6, 0, 0, 520, 0.4, L + 2), C(0x6fb8b0));
  for (const sz of [-1, 1]) for (const sx of [-1, 1]) for (let x = 20; x < 240; x += 24) kitLamp(k, sx * x, 0.1, sz * (L / 2 + 3));
  return k.group();
}

// where each monument goes. VISTA monuments stand dead ahead at the end of a straight (bend = index in ROMA_BENDS,
// L = metres beyond the start of the bend, z = sideways shift), so you see them coming while you drive, then the road
// turns around them. The others stand beside the road (s, u: + = left).
const MON = [
  { s: 170, u: 0, make: arcoCostantino, span: true, name: 'Arco di Costantino', fact: 'Del 315 d.C.: ci passi sotto!', h: 30 },
  { bend: 0, L: 168, make: colosseo, name: 'Colosseo', fact: "L'Anfiteatro Flavio, dell'80 d.C.", h: 52 },
  { s: 520, u: -21, make: fori, name: 'Foro Romano', fact: 'Templi, colonne e la Colonna Traiana', h: 26, clear: [440, 600, -1] },
  { bend: 1, L: 121, make: vittoriano, name: 'Altare della Patria', fact: 'Il Vittoriano, in cima al colle', h: 50 },
  { bend: 2, L: 120, sc: 1.45, make: carbonara, name: 'Carbonara Gigante', fact: 'Guanciale, uovo, pecorino e pepe!', h: 32 },
  { s: 1410, u: 17, make: barcaccia },
  { bend: 3, L: 122, make: trinita, name: 'Trinità dei Monti', fact: 'In cima alla Scalinata di piazza di Spagna', h: 40 },
  { s: 1990, u: 24, make: fountain, name: 'Villa Borghese', fact: 'Il parco dei pini: plana!', h: 14 },
  { bend: 4, L: 126, make: () => obelisk(24, 3.2), name: 'Piazza del Popolo', fact: "L'obelisco e le chiese gemelle", h: 36 },
  { bend: 4, L: 160, z: -24, make: twinChurch }, { bend: 4, L: 160, z: 24, make: twinChurch },
  { s: 2600, u: -22, make: navona, name: 'Piazza Navona', fact: 'La Fontana dei Quattro Fiumi', h: 28, clear: [2510, 2700, -1] },
  { bend: 5, L: 122, make: pantheon, name: 'Pantheon', fact: "La cupola con l'oculo, di 2000 anni fa", h: 44 },
  { bend: 6, L: 142, make: trevi, name: 'Fontana di Trevi', fact: 'Plana sopra e lancia una moneta!', h: 32 },
  { s: (TIBER[0] + TIBER[1]) / 2, u: 0, make: ponte, span: true, name: "Ponte Sant'Angelo", fact: 'Gli angeli sul Tevere', h: 8, clear: [TIBER[0] - 40, TIBER[1] + 40, 0] },
  { bend: 7, L: 118, make: castello, name: "Castel Sant'Angelo", fact: 'Il mausoleo di Adriano', h: 56 },
  { s: 4080, u: 17, make: bocca, name: 'Bocca della Verità', fact: 'Niente bugie!', h: 14, clear: [4040, 4122, 1] },
  { bend: 8, L: 123, make: sanPietro, name: 'San Pietro', fact: 'Il colonnato e la cupola', h: 100 },
];
const CLEAR = [[130, 210, 0], [1400, 2170, 0], [3760, 4000, 0], [4300, 4700, 0]];
const PARKS = [[1530, 2170], [3830, 3930], [4380, 4800]];
export const romaPark = s => PARKS.some(([a, b]) => s > a && s < b);
const cleared = (s, side) => CLEAR.some(([a, b, sd]) => s > a && s < b && (sd === 0 || sd === side));
// place everything once the Roman road exists (it is laid when the course is chosen)
let laid = false; export const TOUR = [];
function layout() {
  if (laid) return; laid = true; const t = {};
  for (const m of MON) {
    if (m.bend !== undefined) {
      const [b, d] = ROMA_BENDS[m.bend]; pathAt(b, t); const f = V3(Math.sin(t.h), 0, Math.cos(t.h)), l = V3(Math.cos(t.h), 0, -Math.sin(t.h));
      m.pos = V3(t.x, 0, t.z).addScaledVector(f, m.L).addScaledVector(l, m.z || 0); m.rot = t.h - Math.PI / 2;
      const pr = project(m.pos.x, m.pos.z, b + RB_LEN * 0.6); m.s = pr.s; m.u = pr.u; m.pos.y = heightAt(pr.s, pr.u) - 0.1;
      CLEAR.push([b - 40, b + RB_LEN + 70, -d]); m.show = b - 190;
    } else {
      pathAt(m.s, t); const right = m.u < 0; m.pos = worldAt(m.s, m.u); m.pos.y = m.span ? roadY(m.s) : heightAt(m.s, m.u + (right ? -6 : 6)) - 0.1;
      m.rot = t.h + (!m.span && right ? Math.PI : 0); if (m.clear) CLEAR.push(m.clear); m.show = m.s - 110;
    }
    if (m.name) TOUR.push({ name: m.name, fact: m.fact, s: m.show, anchor: m.pos.clone().add(V3(0, m.h, 0)).addScaledVector(V3(Math.cos(m.rot), 0, -Math.sin(m.rot)), m.bend !== undefined ? 25 : 12) });
  }
  TOUR.sort((a, b) => a.s - b.s);
}
export function romaLayout() { layout(); return TOUR; }

function placeMon(m) {
  const g = m.make(); g.position.copy(m.pos); g.rotation.y = m.rot; if (m.sc) g.scale.setScalar(m.sc);
  g.traverse(o => { if (o.geometry) o.userData.keep = false; });
  return g;
}

// ---------- palazzi, pines and cypresses ----------
const WALLS = [0xe9b56c, 0xdc8a5e, 0xf1d9a8, 0xf0c06a, 0xe6a08a, 0xd7b089, 0xf3e3c4, 0xc97a52];
function pine(T, x, y, z, s, r) {
  const H = (10 + r() * 6) * s, lean = (r() - 0.5) * 0.25;
  T.st.add(CYL8, mtx(x, y, z, 0, 0.32 * s, H, 0.32 * s, lean, lean * 0.5), C(0x6b4a33));
  const tx = x + Math.sin(lean * 0.5) * H * 0.3, tz = z - Math.sin(lean) * H * 0.6;
  for (let i = 0; i < 4; i++) { const a = i * 1.7 + r(), d = i ? 2.4 * s : 0; T.lf.add(BALL, mtx(tx + Math.cos(a) * d, y + H + (i ? -0.4 : 0.3) * s, tz + Math.sin(a) * d, r() * 3, (5 + r() * 1.5) * s, (1.5 + r() * 0.5) * s, (5 + r() * 1.5) * s), C([0x2f5a2c, 0x3b6a33, 0x355f2e][i % 3])); }
}
function cypress(T, x, y, z, s) { T.st.add(CYL8, mtx(x, y, z, 0, 0.25 * s, 1.5 * s, 0.25 * s), C(0x5a3e2a)); T.lf.add(CONE10, mtx(x, y + 1 * s, z, 0, 1.3 * s, 11 * s, 1.3 * s), C(0x23472b)); }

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
          B.st.add(BOX, mtx(p.x, bot, p.z, B.tmp.h, ROAD_HW * 2 + 1.2, Math.max(0.2, top - bot), s - sPrev + 0.02), C(col), 4, 1);
          for (const sd of [-1, 1]) { const w = worldAt(mid, sd * (ROAD_HW + 0.9)); B.st.add(BOX, mtx(w.x, bot, w.z, B.tmp.h, 0.9, top - bot + 1.1, s - sPrev + 0.02), C(0xf2ebdc)); if (kPrev % 6 === 0) B.lf.add(BALL, mtx(w.x, top + 1.3, w.z, 0, 0.7, 0.5, 0.7), C(0xff6fae)); }
        }
        sPrev = s; kPrev = k;
      }
    }
  }
}

// everything Roman in one chunk (yields between the heavy parts so streaming stays smooth)
export function* romaChunk(ci, grp, extras) {
  layout(); const r = rng(ci * 131 + 7), S0 = ci * 160, S1 = S0 + 160;
  const B = { st: new M(), lf: new M(), fa: new M(), pole: new M(), lamp: new M(), tmp: {} }, glow = [];
  stairsInChunk(B, S0, S1);
  // palazzi: a continuous street front, with a second, taller row behind
  for (const side of [-1, 1]) {
    let s = S0 + r() * 6;
    while (s < S1) {
      const w = 13 + r() * 13, sm = s + w / 2; s += w + 0.6 + (r() < 0.15 ? 8 + r() * 10 : 0);
      if (sm > S1) break; if (cleared(sm, side) || cleared(sm - w / 2, side) || cleared(sm + w / 2, side)) continue;
      for (const row of [0, 1]) {
        if (row && r() < 0.35) continue;
        const u0 = row ? 44 + r() * 6 : 19.5 + r() * 2.5, dep = 14 + r() * 9, H = row ? 18 + r() * 12 : 13 + r() * 11;
        const uc = side * (u0 + dep / 2), p = worldAt(sm, uc); pathAt(sm, B.tmp);
        const yb = Math.min(heightAt(sm, side * u0), heightAt(sm, uc), heightAt(sm, side * (u0 + dep))) - 3, top = heightAt(sm, side * u0) + H;
        const col = C(WALLS[(r() * WALLS.length) | 0]);
        B.fa.add(RBOX, mtx(p.x, yb, p.z, B.tmp.h, dep, top - yb, w), col, w / 4.2, (top - yb) / 3.6);
        B.st.add(RBOX, mtx(p.x, top, p.z, B.tmp.h, dep + 0.9, 0.7, w + 0.9), C(0xf3eadb), 2, 1); // cornice
        B.st.add(RBOX, mtx(p.x, top + 0.7, p.z, B.tmp.h, dep - 0.6, 1.2, w - 0.6), C(0xb4583a), 2, 1); // terracotta roof
        if (r() < 0.25) { const q = worldAt(sm, side * (u0 + 3)); B.lf.add(BOX, mtx(q.x, top + 1.9, q.z, B.tmp.h, 2.4, 0.8, w * 0.5), C(0x4f8a3c)); } // roof garden
        if (!row) { // street level: a darker stone base with shop doors and striped awnings, balconies with flower boxes above
          const gb = heightAt(sm, side * u0), q = worldAt(sm, side * (u0 - 0.3)), awn = [0xc8372d, 0x2f6fb8, 0x2f8a52, 0xe0752d, 0x7a3f8f][(r() * 5) | 0];
          B.st.add(RBOX, mtx(q.x, yb, q.z, B.tmp.h, 0.8, gb + 4.4 - yb, w - 0.1), col.clone().multiplyScalar(0.72), w / 4, 1);
          for (let z = -w / 2 + 2.4; z < w / 2 - 1.6; z += 4.6) {
            const d = worldAt(sm + z, side * (u0 - 0.75)), aw = worldAt(sm + z, side * (u0 - 1.4));
            const dc = C(r() < 0.5 ? 0x3b2c22 : 0x2f4a3a), dd = worldAt(sm + z, side * (u0 - 0.87)); B.st.add(BOX, mtx(d.x, gb, d.z, B.tmp.h, 0.2, 3.1, 2.1), dc);
            B.st.add(HALFDISC, mtx(dd.x, gb + 3.1, dd.z, B.tmp.h + (side > 0 ? Math.PI : 0), 1, 1.05, 1.05), dc); // arched doorway
            if (r() < 0.6) for (let j = 0; j < 4; j++) { const a2 = worldAt(sm + z - 1.2 + j * 0.8, side * (u0 - 1.4)); B.lf.add(BOX, mtx(a2.x, gb + 3.35, a2.z, B.tmp.h, 1.9, 0.08, 0.8, 0, -side * 0.38), C(j % 2 ? 0xfaf6ee : awn)); }
            if (r() < 0.45 && gb + 8 < top) { B.st.add(BOX, mtx(aw.x, gb + 7.2, aw.z, B.tmp.h, 1.3, 0.25, 2.6), C(0xf3eadb)); B.pole.add(BOX, mtx(worldAt(sm + z, side * (u0 - 2)).x, gb + 7.45, worldAt(sm + z, side * (u0 - 2)).z, B.tmp.h, 0.06, 0.9, 2.6), C(0x333333)); B.lf.add(BOX, mtx(aw.x, gb + 7.45, aw.z, B.tmp.h, 0.6, 0.45, 2.2), C(r() < 0.5 ? 0xff5f8a : 0xe8433a)); }
          }
        }
      }
    }
  }
  // street lamps on both sides: green poles with an arm over the road, a warm glow after sunset
  for (const side of [-1, 1]) for (let s = S0 + (side > 0 ? 6 : 24); s < S1; s += 36) {
    if (inStairs(s, 3) || (s > 140 && s < 200) || tiberK(s - 4) > 0 || tiberK(s + 4) > 0 || inTunnel(s, 6)) continue;
    const u = side * (ROAD_HW + 3.3), ue = side * (ROAD_HW + 1.2), p = worldAt(s, u), pe = worldAt(s, ue), pm = worldAt(s, (u + ue) / 2), y = heightAt(s, u) - 0.05; pathAt(s, B.tmp);
    B.pole.add(CYL8, mtx(p.x, y, p.z, 0, 0.16, 6.6, 0.16), C(0xffffff)); B.pole.add(BOX, mtx(pm.x, y + 6.45, pm.z, B.tmp.h, 2.3, 0.14, 0.14), C(0xffffff));
    B.lamp.add(CYL8, mtx(pe.x, y + 5.85, pe.z, 0, 0.38, 0.6, 0.38), C(0xffffff)); glow.push(pe.x, y + 6.0, pe.z);
  }
  // market stalls with striped awnings on the pavement, between the railing and the houses
  for (let i = 0; i < 2; i++) {
    const s = S0 + 15 + r() * 130, side = r() < 0.5 ? -1 : 1, awn = [0xd8362f, 0x2f7fd8, 0x2fa05a, 0xe0752d][(r() * 4) | 0];
    if (r() < 0.4 || cleared(s, side) || inStairs(s, 10) || romaPark(s) || inTunnel(s, 10)) continue;
    pathAt(s, B.tmp); const u = side * 17.6, p = worldAt(s, u), y = heightAt(s, u) - 0.05;
    B.st.add(BOX, mtx(p.x, y, p.z, B.tmp.h, 2.2, 1.1, 3.6), C(0x9a6a3e));
    for (const [dx, dz] of [[-1, -1.7], [-1, 1.7], [1, -1.7], [1, 1.7]]) { const q = worldAt(s + dz, u + dx); B.pole.add(CYL8, mtx(q.x, y, q.z, 0, 0.06, 2.7, 0.06), C(0xffffff)); }
    for (let j = 0; j < 6; j++) { const q = worldAt(s - 1.75 + j * 0.7, u); B.lf.add(BOX, mtx(q.x, y + 2.65, q.z, B.tmp.h, 2.9, 0.1, 0.7, 0, side * 0.22), C(j % 2 ? 0xfdfaf2 : awn)); }
    for (let j = 0; j < 10; j++) { const q = worldAt(s - 1.4 + (j % 5) * 0.7, u + (j < 5 ? -0.4 : 0.4)); B.lf.add(BALL, mtx(q.x, y + 1.25, q.z, 0, 0.24, 0.22, 0.24), C([0xff7a1a, 0xe23a2a, 0x7ac74f, 0xffd23f][(j + i) % 4])); }
  }
  // street life on the pavement: parked scooters, café tables under umbrellas, terracotta pots with flowers and lemon trees
  for (let i = 0; i < 7; i++) {
    const s = S0 + 6 + r() * 148, side = r() < 0.5 ? -1 : 1, kind = r();
    if (cleared(s, side) || inStairs(s, 8) || romaPark(s) || tiberK(s) > 0 || inTunnel(s, 10)) continue;
    pathAt(s, B.tmp); const h = B.tmp.h, P = (ds, du, dy = 0) => { const q = worldAt(s + ds, side * du); return [q.x, heightAt(s, side * 17) - 0.05 + dy, q.z]; };
    if (kind < 0.4) { // a row of scooters
      for (let j = 0; j < 2 + ((r() * 3) | 0); j++) { const c = C([0x9fe0c9, 0xd8362f, 0xf3e3c0, 0x7ec8e3, 0xffd23f][(r() * 5) | 0]), ds = j * 1.3, ry = h + side * 1.2;
        const [x, y, z] = P(ds, 17.2); B.lf.add(BALL, mtx(x, y + 0.62, z, ry, 0.32, 0.3, 0.75), c); B.lf.add(BOX, mtx(...P(ds - 0.0, 17.2, 0.85), ry, 0.5, 0.12, 0.7), C(0x3a2f26));
        const [fx, fy, fz] = P(ds, 17.2 - side * 0.0); B.lf.add(BOX, mtx(fx, fy + 0.3, fz, ry, 0.5, 0.95, 0.12, 0.15), c);
        for (const dz of [-0.62, 0.62]) { const q = new THREE.Vector3(Math.sin(ry) * dz, 0, Math.cos(ry) * dz); B.lf.add(CYL8, mtx(x + q.x, y + 0.24, z + q.z, ry, 0.24, 0.12, 0.24, 0, Math.PI / 2), C(0x1d1a17)); } }
    } else if (kind < 0.7) { // café tables
      for (let j = 0; j < 2; j++) { const [x, y, z] = P(j * 3.2, 17.6); B.st.add(CYL12, mtx(x, y + 0.72, z, 0, 0.45, 0.05, 0.45), C(0xf4f1ea)); B.pole.add(CYL8, mtx(x, y, z, 0, 0.04, 2.5, 0.04), C(0xffffff));
        B.lf.add(CONE10, mtx(x, y + 2.2, z, 0, 1.5, 0.55, 1.5), C(j % 2 ? 0xf6efe2 : 0xb5352c)); for (const dz of [-0.7, 0.7]) { const [cx, cy, cz] = P(j * 3.2 + dz, 17.6); B.lf.add(BOX, mtx(cx, cy + 0.42, cz, h, 0.4, 0.06, 0.4), C(0x3d5a48)); B.lf.add(BOX, mtx(cx, cy, cz, h, 0.36, 0.42, 0.36), C(0x2c3a33)); } }
    } else { // pots
      for (let j = 0; j < 3; j++) { const [x, y, z] = P(j * 2.2, 18.4); B.st.add(CYL8, mtx(x, y, z, 0, 0.42, 0.7, 0.42), C(0xc0603a));
        if (j % 2) { B.st.add(CYL8, mtx(x, y + 0.7, z, 0, 0.06, 0.8, 0.06), C(0x6b4a33)); B.lf.add(BALL, mtx(x, y + 1.7, z, 0, 0.7, 0.65, 0.7), C(0x3f7a32)); for (let f = 0; f < 5; f++) B.lf.add(BALL, mtx(x + (r() - 0.5) * 1, y + 1.4 + r() * 0.7, z + (r() - 0.5) * 1, 0, 0.11, 0.11, 0.11), C(0xffd84a)); }
        else B.lf.add(BALL, mtx(x, y + 0.85, z, 0, 0.55, 0.4, 0.55), C(r() < 0.5 ? 0xff5f8a : 0xe8433a)); }
    }
  }
  // Romans and tourists on the pavement, waving at the car
  grp.userData.people ||= [];
  for (let i = 0; i < Math.round(4 * (isMobile ? 0.7 : 1)); i++) { const s = S0 + r() * 160, side = r() < 0.5 ? -1 : 1, u = side * (16.2 + r() * 1.6);
    if (inStairs(s, 4) || tiberK(s) > 0 || inTunnel(s, 12) || romaPark(s) && r() < 0.5) continue;
    const pp = makePerson(r), q = worldAt(s, u); pathAt(s, B.tmp); pp.position.set(q.x, heightAt(s, u) - 0.05, q.z); pp.rotation.y = facingRoad(B.tmp.h, side) + (r() - 0.5) * 0.6; pp.userData.s = s; grp.add(pp); grp.userData.people.push(pp); }
  // Trastevere: washing lines strung across the street
  for (let s = Math.max(S0, 4000) + 4; s < Math.min(S1, 4250); s += 15) {
    if (cleared(s, 1) || cleared(s, -1)) continue;
    pathAt(s, B.tmp); const y = roadY(s) + 9.5 + r() * 2.5, pm = worldAt(s, 0);
    B.pole.add(BOX, mtx(pm.x, y, pm.z, B.tmp.h, 40, 0.05, 0.05), C(0x444444));
    for (let u = -17; u < 16; u += 1.9 + r() * 2.4) { const w = 1.1 + r() * 1.0, hh = 1.2 + r() * 1.3, q = worldAt(s, u + w / 2); B.lf.add(BOX, mtx(q.x, y - hh, q.z, B.tmp.h + (r() - 0.5) * 0.2, w, hh, 0.07), C([0xffffff, 0xe0443a, 0x3f6fd8, 0xffcf3a, 0x8e4fc9, 0xff8a3a, 0x6fc3a0][(r() * 7) | 0])); }
  }
  yield;
  // trees: parks get umbrella pines and cypresses; streets get a few pines at the gaps
  const park = romaPark(S0 + 80) || romaPark(S0 + 20) || romaPark(S0 + 140);
  const n = Math.round((park ? 46 : 10) * (isMobile ? 0.6 : 1));
  for (let i = 0; i < n; i++) {
    const s = S0 + r() * 160, side = r() < 0.5 ? -1 : 1, u = side * (ROAD_HW + 5 + r() * (park ? 90 : 7));
    if (!park && !cleared(s, side) && Math.abs(u) > 18) continue;
    if (Math.abs(u) < ROAD_HW + 4 || (s > 4290 && s < 4500 && side > 0) || tiberK(s) > 0 || (Math.abs(u) < 24 && inTunnel(s, 8))) continue;
    const p = worldAt(s, u), y = heightAt(s, u) - 0.1;
    if (MON.some(m => !m.span && m.make !== fountain && m.make !== barcaccia && Math.hypot(p.x - m.pos.x, p.z - m.pos.z) < (m.make === sanPietro || m.make === colosseo ? 120 : 70))) continue;
    if (r() < 0.72) pine(B, p.x, y, p.z, 0.8 + r() * 0.5, r); else cypress(B, p.x, y, p.z, 0.8 + r() * 0.5);
  }
  for (const [b, m] of [[B.st, stoneMat], [B.lf, leafMat], [B.fa, facadeMat], [B.pole, poleMat], [B.lamp, lampMat]]) { const me = b.mesh(m, m !== lampMat); if (me) grp.add(me); }
  if (glow.length) grp.add(glowPoints(glow));
  yield;
  for (const m of MON) if (m.s >= S0 && m.s < S1) { grp.add(placeMon(m)); yield; }
}
export function disposeRoma(o) { if (o.material && !shared.includes(o.material) && o.material.dispose) o.material.dispose(); }
