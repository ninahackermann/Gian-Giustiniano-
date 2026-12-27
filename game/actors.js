import * as THREE from 'three';
import { scene, C, rng, sstep, lerp, isMobile } from './core.js';
import { canvasTex, Builder, mat4 } from './world.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { wearModel, hairTones, tintHair, SHOULDER } from './personaggi.js';

const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const Z = V3(0, 0, 1);
function add(geo, m, x, y, z, rx = 0, ry = 0, rz = 0, sx = 1, sy = sx, sz = sx, parent) { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.rotation.set(rx, ry, rz); o.scale.set(sx, sy, sz); o.castShadow = true; o.receiveShadow = true; parent.add(o); return o; }
const SPH = new THREE.SphereGeometry(1, 28, 20);

// ======================= CAR =======================
// platinum race paint: bright liquid metal under a glossy clear coat
export const paint = new THREE.MeshPhysicalMaterial({ color: 0xe9e8ea, metalness: 0.8, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.02, envMapIntensity: 1.35 }); // metallic base + glassy clear coat
const black = new THREE.MeshStandardMaterial({ color: 0x121316, roughness: 0.55 });
const chrome = new THREE.MeshStandardMaterial({ color: 0xc4c8ce, metalness: 1, roughness: 0.16 });
const leather = new THREE.MeshStandardMaterial({ color: 0xc58a52, roughness: 0.55 });
const glass = new THREE.MeshPhysicalMaterial({ color: 0xcfe9ff, roughness: 0, transparent: true, opacity: 0.2, depthWrite: false });
const tire = new THREE.MeshStandardMaterial({ color: 0x1a1a1c, roughness: 0.9 });
export const car = new THREE.Group(); scene.add(car);
export const body = new THREE.Group(); car.add(body);
export let steeringWheel;
export const flames = [];
{
  const B = (g, m, x, y, z, rx, ry, rz, sx, sy, sz) => add(g, m, x, y, z, rx, ry, rz, sx, sy, sz, body);
  const sh = new THREE.Shape();
  const pts = [[2.3, 0.42], [2.22, 0.6], [1.9, 0.68], [1.2, 0.77], [0.88, 0.8], [0.82, 0.6], [-0.95, 0.6], [-1.0, 0.8], [-1.8, 0.86], [-2.18, 0.8], [-2.3, 0.62], [-2.27, 0.36], [-2.1, 0.26], [2.05, 0.26], [2.27, 0.32]];
  sh.moveTo(...pts[0]); for (const p of pts.slice(1)) sh.lineTo(...p);
  B(bodyShell(pts), paint, 0, 0, 0); // a smooth, rounded shell: the paint needs curved surfaces to show its reflections
  const ds = new THREE.Shape(); ds.moveTo(0.85, 0.55); ds.lineTo(0.85, 0.83); ds.quadraticCurveTo(0, 0.8, -0.98, 0.84); ds.lineTo(-0.98, 0.55);
  for (const x of [0.83, -0.95]) { const dg = new THREE.ExtrudeGeometry(ds, { depth: 0.12, bevelEnabled: true, bevelThickness: 0.03, bevelSize: 0.03, bevelSegments: 2 }); dg.rotateY(-Math.PI / 2); dg.translate(x + 0.12, 0, 0); B(dg, paint, 0, 0, 0); }
  for (const x of [-0.86, 0.86]) { B(SPH, paint, x * 0.97, 0.5, 1.38, 0, 0, 0, 0.16, 0.27, 0.74); B(SPH, paint, x * 0.98, 0.53, -1.36, 0, 0, 0, 0.18, 0.31, 0.86); B(new THREE.BoxGeometry(0.03, 0.12, 0.5), black, x * 1.075, 0.5, -0.4); }
  for (const x of [-0.42, 0.42]) B(SPH, paint, x, 0.84, -1.3, 0, 0, 0, 0.2, 0.12, 0.62);
  // racing livery: twin red stripes with black pinstripes, red side flashes, number roundel
  const stripe = new THREE.MeshPhysicalMaterial({ color: 0xd6001c, roughness: 0.25, clearcoat: 1 }), pin = new THREE.MeshStandardMaterial({ color: 0x111215, roughness: 0.4 });
  for (const x of [-0.14, 0.14]) for (const [z0, z1] of [[0.97, 2.2], [-2.16, -1.08]]) { B(topStrip(x, 0.15, z0, z1, 0.004), stripe, 0, 0, 0); for (const e of [-1, 1]) B(topStrip(x + e * 0.082, 0.014, z0, z1, 0.006), pin, 0, 0, 0); }
  for (const x of [-1, 1]) { const fl = B(new THREE.BoxGeometry(0.012, 0.07, 2.6), stripe, x * (shellX(0.48, 0.1) + 0.004), 0.48, 0.1); fl.rotation.x = -0.05; B(new THREE.BoxGeometry(0.012, 0.025, 2.6), pin, x * (shellX(0.43, 0.1) + 0.005), 0.43, 0.1, -0.05); }
  const numTex = canvasTex(128, 128, (g, w, h) => { g.fillStyle = '#fff'; g.beginPath(); g.arc(64, 64, 60, 0, 7); g.fill(); g.lineWidth = 8; g.strokeStyle = '#d6001c'; g.stroke(); g.fillStyle = '#111'; g.font = '900 74px Arial Black, Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('1', 64, 68); });
  const numM = new THREE.MeshStandardMaterial({ map: numTex, roughness: 0.4, transparent: true });
  for (const x of [-1, 1]) { const r = B(new THREE.CircleGeometry(0.19, 24), numM, x * (shellX(0.6, 0.2) + 0.012), 0.6, 0.2, 0, x * Math.PI / 2, 0); r.rotation.order = 'YXZ'; r.rotation.x = -0.28; r.renderOrder = 2; r.material.polygonOffset = true; r.material.polygonOffsetFactor = -2; }
  // aero kit: front splitter, side skirts, rear diffuser, hood vents, big rear wing on twin struts
  const carbon = new THREE.MeshPhysicalMaterial({ color: 0x1b1d22, roughness: 0.35, metalness: 0.4, clearcoat: 1, clearcoatRoughness: 0.1 });
  B(new THREE.BoxGeometry(1.9, 0.04, 0.32), carbon, 0, 0.24, 2.28);
  for (const x of [-1, 1]) { B(new THREE.BoxGeometry(0.1, 0.09, 2.2), carbon, x * 0.93, 0.27, 0.0); B(new THREE.BoxGeometry(0.04, 0.12, 0.3), carbon, x * 0.9, 0.3, 2.3); }
  B(new THREE.BoxGeometry(1.5, 0.12, 0.2), carbon, 0, 0.27, -2.3, 0.3);
  for (let k = 0; k < 4; k++) B(new THREE.BoxGeometry(0.02, 0.1, 0.24), carbon, -0.3 + k * 0.2, 0.25, -2.36, 0.3);
  for (const x of [-0.45, 0.45]) for (let k = 0; k < 3; k++) B(new THREE.BoxGeometry(0.22, 0.015, 0.04), carbon, x, 0.745 + k * 0.012, 1.25 + k * 0.1, -0.12);
  const wingP = new THREE.Shape(); wingP.moveTo(0.18, 0); wingP.quadraticCurveTo(0, 0.07, -0.22, 0.03); wingP.lineTo(-0.22, -0.01); wingP.quadraticCurveTo(0, 0.02, 0.18, 0);
  const wingG = new THREE.ExtrudeGeometry(wingP, { depth: 1.9, bevelEnabled: false }); wingG.rotateY(Math.PI / 2); wingG.translate(-0.95, 0, 0);
  B(wingG, carbon, 0, 1.22, -2.05, 0.1);
  for (const x of [-1, 1]) { B(new THREE.BoxGeometry(0.03, 0.24, 0.42), carbon, x * 0.96, 1.2, -2.05); B(new THREE.BoxGeometry(0.05, 0.36, 0.08), carbon, x * 0.5, 1.02, -2.02, -0.25); }
  B(new THREE.BoxGeometry(1.9, 0.012, 0.06), stripe, 0, 1.262, -1.93, 0.1);
  B(new THREE.BoxGeometry(1.62, 0.06, 1.8), black, 0, 0.58, -0.08);
  B(new THREE.BoxGeometry(1.6, 0.22, 0.32), black, 0, 0.76, 0.72);
  for (const x of [-0.42, 0.42]) { B(new THREE.BoxGeometry(0.5, 0.14, 0.55), leather, x, 0.66, -0.35); B(new THREE.BoxGeometry(0.46, 0.4, 0.12), leather, x, 0.85, -0.66, -0.22); }
  steeringWheel = new THREE.Group(); steeringWheel.position.set(0.42, 0.96, 0.24); steeringWheel.rotation.x = -0.5; body.add(steeringWheel);
  add(new THREE.TorusGeometry(0.17, 0.024, 8, 28), black, 0, 0, 0, 0, 0, 0, 1, 1, 1, steeringWheel);
  add(new THREE.BoxGeometry(0.32, 0.03, 0.02), chrome, 0, 0, 0, 0, 0, 0, 1, 1, 1, steeringWheel);
  B(new THREE.CylinderGeometry(0.022, 0.022, 0.36, 8), black, 0.42, 0.88, 0.4, 2.03, 0, 0);
  const wsG = new THREE.PlaneGeometry(1.62, 0.42, 8, 1); const wp = wsG.attributes.position; for (let i = 0; i < wp.count; i++) wp.setZ(i, -Math.pow(wp.getX(i) / 0.81, 2) * 0.12); wsG.computeVertexNormals();
  const ws = B(wsG, glass, 0, 1.0, 0.86, -0.55); ws.castShadow = false; ws.renderOrder = 5;
  B(new THREE.BoxGeometry(1.66, 0.035, 0.035), chrome, 0, 1.18, 0.73, -0.55);
  for (const x of [-0.82, 0.82]) B(new THREE.BoxGeometry(0.035, 0.46, 0.035), chrome, x, 0.99, 0.85, -0.55);
  const hl = new THREE.MeshStandardMaterial({ color: 0xffffff, emissive: 0xfff4d6, emissiveIntensity: 0.6, roughness: 0.1 });
  const tl = new THREE.MeshStandardMaterial({ color: 0xff2020, emissive: 0xff1010, emissiveIntensity: 0.8 });
  const flameMat = new THREE.MeshBasicMaterial({ color: 0xffa030, transparent: true, opacity: 0.85, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false });
  for (const x of [-0.62, 0.62]) {
    B(SPH, hl, x, 0.58, 2.12, 0, 0, 0, 0.16, 0.08, 0.14); B(SPH, chrome, x, 0.58, 2.1, 0, 0, 0, 0.18, 0.1, 0.12);
    B(new THREE.BoxGeometry(0.42, 0.08, 0.04), tl, x * 1.05, 0.66, -2.33);
    B(new THREE.CylinderGeometry(0.055, 0.055, 0.22, 12), chrome, x * 0.5, 0.33, -2.3, Math.PI / 2);
    const f = new THREE.Mesh(new THREE.ConeGeometry(0.09, 0.7, 12).rotateX(-Math.PI / 2).translate(0, 0, -0.35), flameMat); f.position.set(x * 0.5, 0.33, -2.42); f.scale.setScalar(0.001); body.add(f); flames.push(f);
  }
  B(new THREE.BoxGeometry(0.9, 0.14, 0.05), black, 0, 0.42, 2.33);
  for (const x of [-0.92, 0.92]) B(SPH, paint, x, 0.98, 0.65, 0, 0, 0, 0.09, 0.06, 0.06);
  const plateTex = canvasTex(520, 116, (g, w, h) => {
    g.fillStyle = '#fbfbf8'; g.fillRect(0, 0, w, h); g.strokeStyle = '#111'; g.lineWidth = 6; g.strokeRect(3, 3, w - 6, h - 6);
    g.fillStyle = '#003399'; g.fillRect(6, 6, 52, h - 12); g.fillRect(w - 58, 6, 52, h - 12);
    g.fillStyle = '#ffcc00'; for (let i = 0; i < 12; i++) { const a = i / 12 * 6.28; g.beginPath(); g.arc(32 + Math.cos(a) * 14, 38 + Math.sin(a) * 14, 2.6, 0, 7); g.fill(); }
    g.fillStyle = '#fff'; g.font = 'bold 30px Arial'; g.textAlign = 'center'; g.fillText('I', 32, 98);
    g.fillStyle = '#111'; g.font = '900 84px "Arial Black", Arial, sans-serif'; g.textBaseline = 'middle'; g.fillText('PULLI', w / 2, h / 2 + 4);
  });
  const plateMat = new THREE.MeshStandardMaterial({ map: plateTex, roughness: 0.35 });
  B(new THREE.PlaneGeometry(0.52, 0.116), plateMat, 0, 0.44, -2.38, 0, Math.PI, 0);
  B(new THREE.PlaneGeometry(0.52, 0.116), plateMat, 0, 0.36, 2.4);
}
export const wheels = [];
{
  const rim = new THREE.MeshStandardMaterial({ color: 0x24262b, metalness: 1, roughness: 0.25 }), hub = new THREE.MeshStandardMaterial({ color: 0x2a2d33, metalness: 0.6, roughness: 0.4 });
  const tg = new THREE.CylinderGeometry(0.36, 0.36, 0.3, 32); tg.rotateZ(Math.PI / 2);
  const side = new THREE.TorusGeometry(0.29, 0.075, 12, 40); side.rotateY(Math.PI / 2);
  const rg = new THREE.CylinderGeometry(0.24, 0.24, 0.31, 24); rg.rotateZ(Math.PI / 2);
  for (const [x, z] of [[0.86, 1.4], [-0.86, 1.4], [0.88, -1.38], [-0.88, -1.38]]) {
    const piv = new THREE.Group(); piv.position.set(x, 0.36, z); car.add(piv);
    const w = new THREE.Group(); piv.add(w); const base = new THREE.Group(); w.add(base); // the spider's wheel: other karts swap in their own style
    add(tg, tire, 0, 0, 0, 0, 0, 0, 1, 1, 1, base); add(side, tire, Math.sign(x) * 0.1, 0, 0, 0, 0, 0, 1, 1, 1, base); add(rg, hub, 0, 0, 0, 0, 0, 0, 1, 1, 1, base);
    for (let k = 0; k < 5; k++) add(new THREE.BoxGeometry(0.07, 0.06, 0.44), rim, Math.sign(x) * 0.1, 0, 0, k / 5 * Math.PI, 0, 0, 1, 1, 1, base);
    add(new THREE.CylinderGeometry(0.07, 0.07, 0.33, 12).rotateZ(Math.PI / 2), chrome, 0, 0, 0, 0, 0, 0, 1, 1, 1, base);
    const cal = add(new THREE.BoxGeometry(0.06, 0.16, 0.12), new THREE.MeshStandardMaterial({ color: 0xd6001c, roughness: 0.4 }), Math.sign(x) * 0.06, 0.12, 0.08, 0, 0, 0, 1, 1, 1, piv); // red brake caliper
    wheels.push({ piv, w, base, cal, styles: {}, front: z > 0, x, z });
  }
}

// ======================= CHARACTERS (kart-style caricatures) =======================
function tropicalTex(base, petals, leaves, accent, seed) {
  return canvasTex(512, 512, (g, w, h) => {
    const R = rng(seed); g.fillStyle = base; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 5000; i++) { g.fillStyle = `rgba(255,255,255,${R() * 0.05})`; g.fillRect(R() * w, R() * h, 2, 2); }
    const W = (x, y, fn) => { for (const dx of [-w, 0, w]) for (const dy of [-h, 0, h]) fn(x + dx, y + dy); };
    for (let i = 0; i < 12; i++) {
      const x = R() * w, y = R() * h, a = R() * 6.28, L = 70 + R() * 50, col = leaves[i % leaves.length];
      W(x, y, (X, Y) => {
        g.save(); g.translate(X, Y); g.rotate(a); g.fillStyle = col; g.beginPath(); g.moveTo(0, 0); g.quadraticCurveTo(L * 0.5, -L * 0.48, L, 0); g.quadraticCurveTo(L * 0.5, L * 0.48, 0, 0); g.fill();
        g.strokeStyle = base; g.lineWidth = 4; for (let k = 1; k < 6; k++) { const t = k / 6; g.beginPath(); g.moveTo(L * t, 0); g.lineTo(L * t + L * 0.08, (k % 2 ? -1 : 1) * L * 0.36 * Math.sin(Math.PI * t)); g.stroke(); }
        g.strokeStyle = 'rgba(255,255,255,.35)'; g.lineWidth = 2; g.beginPath(); g.moveTo(0, 0); g.lineTo(L * 0.95, 0); g.stroke(); g.restore();
      });
    }
    for (let i = 0; i < 9; i++) {
      const x = R() * w, y = R() * h, s = 24 + R() * 14, col = petals[i % petals.length], rot = R() * 6;
      W(x, y, (X, Y) => {
        g.save(); g.translate(X, Y); g.rotate(rot);
        for (let k = 0; k < 5; k++) { g.rotate(1.2566); const gr = g.createRadialGradient(0, 0, 0, s * 0.8, 0, s * 1.1); gr.addColorStop(0, accent); gr.addColorStop(0.3, col); gr.addColorStop(1, col); g.fillStyle = gr; g.beginPath(); g.ellipse(s * 0.72, 0, s * 0.82, s * 0.6, 0, 0, 7); g.fill(); g.strokeStyle = 'rgba(0,0,0,.12)'; g.lineWidth = 1.5; g.stroke(); }
        g.strokeStyle = '#ffe27a'; g.lineWidth = 3; g.beginPath(); g.moveTo(0, 0); g.lineTo(s * 0.9, -s * 0.3); g.stroke(); g.fillStyle = '#ffd23f'; g.beginPath(); g.arc(s * 0.9, -s * 0.3, 3.5, 0, 7); g.fill(); g.restore();
      });
    }
    for (let i = 0; i < 34; i++) { const x = R() * w, y = R() * h; g.fillStyle = petals[(i + 1) % petals.length]; for (let k = 0; k < 5; k++) { g.beginPath(); g.arc(x + Math.cos(k * 1.256) * 4.5, y + Math.sin(k * 1.256) * 4.5, 3.4, 0, 7); g.fill(); } g.fillStyle = '#ffe27a'; g.beginPath(); g.arc(x, y, 2.2, 0, 7); g.fill(); }
  }, true);
}
const std = (c, r = 0.6, extra = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: r, ...extra });
function surf(R, sc, ax, ay, off = 0) {
  const d = V3(Math.sin(ax) * Math.cos(ay), Math.sin(ay), Math.cos(ax) * Math.cos(ay));
  const p = V3(d.x * sc.x, d.y * sc.y, d.z * sc.z).multiplyScalar(R + off);
  const n = V3(d.x / sc.x, d.y / sc.y, d.z / sc.z).normalize();
  return { p, q: new THREE.Quaternion().setFromUnitVectors(Z, n) };
}
function feature(parent, geo, m, R, sc, ax, ay, off, s, rz = 0) {
  const { p, q } = surf(R, sc, ax, ay, off); const o = new THREE.Mesh(geo, m); o.position.copy(p); o.quaternion.copy(q); if (rz) o.quaternion.multiply(new THREE.Quaternion().setFromAxisAngle(Z, rz)); o.scale.set(...s); parent.add(o); return o;
}
const torsoGeo = pts => new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), 32, Math.PI); // u = 0.5 is the chest

// ---- painted faces: the head sphere is UV-mapped, so the face is drawn on a canvas (front of the head = canvas x 256, y 256; 163 px per radian) ----
const FX = 256, FY = 256;
function paintFace(o, mode) {
  return canvasTex(1024, 512, (g, w, h) => {
    g.fillStyle = o.skinCss; g.fillRect(0, 0, w, h);
    // soft warm shading around the face
    let gr = g.createRadialGradient(FX, FY + 10, 40, FX, FY + 10, 260); gr.addColorStop(0, 'rgba(255,255,255,0.10)'); gr.addColorStop(1, 'rgba(160,80,60,0.10)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    // blush
    for (const sx of [-1, 1]) { gr = g.createRadialGradient(FX + sx * 84, FY + 42, 0, FX + sx * 84, FY + 42, 34); gr.addColorStop(0, `rgba(255,110,130,${mode === 'happy' ? 0.55 : 0.4})`); gr.addColorStop(1, 'rgba(255,110,130,0)'); g.fillStyle = gr; g.beginPath(); g.ellipse(FX + sx * 84, FY + 42, 36, 26, 0, 0, 7); g.fill(); }
    if (o.cheekPatch) for (const sx of [-1, 1]) { gr = g.createRadialGradient(FX + sx * 86, FY + 40, 0, FX + sx * 86, FY + 40, 24); gr.addColorStop(0, 'rgba(255,120,40,0.95)'); gr.addColorStop(0.75, 'rgba(255,120,40,0.85)'); gr.addColorStop(1, 'rgba(255,120,40,0)'); g.fillStyle = gr; g.beginPath(); g.arc(FX + sx * 86, FY + 40, 24, 0, 7); g.fill(); }
    // nose shadow
    g.fillStyle = 'rgba(170,90,70,0.28)'; g.beginPath(); g.ellipse(FX + 3, FY + 30, 9, 5, 0, 0, 7); g.fill();
    // brows
    g.lineCap = 'round'; g.strokeStyle = o.browCss; g.lineWidth = o.browW;
    for (const sx of [-1, 1]) { const by = FY - 52 - (mode === 'happy' ? 7 : 0), st = mode === 'sad' ? -1.4 : o.browTilt; g.beginPath(); g.moveTo(FX + sx * 30, by + 4 - st * 6 - (mode === 'sad' ? 10 : 0)); g.quadraticCurveTo(FX + sx * 56, by - 9, FX + sx * 82, by + 3 + st * 6); g.stroke(); }
    // eyes
    for (const sx of [-1, 1]) {
      const ex = FX + sx * 60, ey = FY + 4, rx = 29, ry = 37 * o.eyeH;
      g.save(); g.translate(ex, ey); g.scale(1.17, 1.24); g.translate(-ex, -ey); // big tall cartoon eyes
      if (mode === 'normal') {
        g.save(); g.beginPath(); g.ellipse(ex, ey, rx, ry, 0, 0, 7); g.clip();
        gr = g.createLinearGradient(0, ey - ry, 0, ey + ry); gr.addColorStop(0, '#d9dde6'); gr.addColorStop(0.35, '#ffffff'); gr.addColorStop(1, '#f4f4f8'); g.fillStyle = gr; g.fillRect(ex - rx, ey - ry, rx * 2, ry * 2);
        const ix = ex + sx * 1.5, iy = ey + 6, ir = 23 * Math.min(1.08, o.eyeH);
        gr = g.createRadialGradient(ix, iy + 4, 2, ix, iy, ir); gr.addColorStop(0, o.iris2); gr.addColorStop(0.65, o.iris); gr.addColorStop(1, o.irisDark); g.fillStyle = gr; g.beginPath(); g.arc(ix, iy, ir, 0, 7); g.fill();
        g.strokeStyle = o.irisDark; g.lineWidth = 2.5; g.stroke();
        g.fillStyle = '#0c0a10'; g.beginPath(); g.ellipse(ix, iy, 10.5, 12.5, 0, 0, 7); g.fill();
        g.fillStyle = 'rgba(0,0,0,0.18)'; g.fillRect(ex - rx, ey - ry, rx * 2, 9); // lid shadow
        g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(ix - 8, iy - 9, 8, 9.5, -0.4, 0, 7); g.fill(); g.beginPath(); g.arc(ix + 8, iy + 10, 4, 0, 7); g.fill();
        g.restore();
        g.strokeStyle = o.lashCss; g.lineWidth = o.liner ? 6 : 4.5;
        g.beginPath(); g.ellipse(ex, ey, rx + 1, ry + 1, 0, Math.PI * 1.08, Math.PI * 1.92); g.stroke();
        g.lineWidth = 1.6; g.strokeStyle = 'rgba(90,50,40,0.45)'; g.beginPath(); g.ellipse(ex, ey, rx, ry, 0, Math.PI * 0.2, Math.PI * 0.8); g.stroke();
        if (o.liner) { g.lineWidth = 5; g.strokeStyle = o.lashCss; g.beginPath(); g.moveTo(ex + sx * (rx - 2), ey - ry * 0.55); g.quadraticCurveTo(ex + sx * (rx + 8), ey - ry * 0.75, ex + sx * (rx + 13), ey - ry * 0.98); g.stroke(); g.lineWidth = 3; for (let k = 0; k < 3; k++) { const a = Math.PI * (1.62 + sx * (0.1 + k * 0.09)) + (sx < 0 ? 0 : 0); const px = ex + Math.cos(a) * (rx + 1), py = ey + Math.sin(a) * (ry + 1); g.beginPath(); g.moveTo(px, py); g.lineTo(px + sx * 5, py - 7); g.stroke(); } }
      } else {
        g.strokeStyle = o.lashCss; g.lineWidth = o.liner ? 6 : 5;
        g.beginPath();
        if (mode === 'blink') { g.moveTo(ex - rx, ey + 4); g.quadraticCurveTo(ex, ey + 16, ex + rx, ey + 4); }
        else if (mode === 'sad') { g.moveTo(ex - rx, ey + 2); g.quadraticCurveTo(ex, ey + 14, ex + rx, ey + 2); g.stroke(); g.beginPath();
          g.fillStyle = 'rgba(120,200,255,0.9)'; g.beginPath(); g.moveTo(ex - 10, ey + 10); g.quadraticCurveTo(ex - 18, ey + 60, ex - 6, ey + 92); g.quadraticCurveTo(ex + 4, ey + 60, ex + 2, ey + 10); g.fill(); g.fillStyle = 'rgba(255,255,255,.7)'; g.fillRect(ex - 8, ey + 20, 3, 40); g.beginPath(); }
        else { g.moveTo(ex - rx, ey + 6); g.quadraticCurveTo(ex, ey - 18, ex + rx, ey + 6); }
        g.stroke();
        if (o.liner) { g.lineWidth = 3.5; g.beginPath(); g.moveTo(ex + sx * rx, ey + 5); g.lineTo(ex + sx * (rx + 9), ey - 3); g.stroke(); }
      }
      g.restore();
    }
    // mouth
    const my = FY + 58;
    g.lineCap = 'round'; g.lineJoin = 'round';
    if (mode === 'sad') {
      g.fillStyle = '#6b1f2a'; g.beginPath(); g.moveTo(FX - 22, my + 18); g.quadraticCurveTo(FX, my - 8, FX + 22, my + 18); g.quadraticCurveTo(FX, my + 10, FX - 22, my + 18); g.fill();
      g.strokeStyle = o.lipCss; g.lineWidth = 3.5; g.stroke();
    } else if (mode === 'talk') {
      g.fillStyle = '#6b1f2a'; g.beginPath(); g.ellipse(FX, my + 6, 13, 10, 0, 0, 7); g.fill();
      g.fillStyle = '#f07a88'; g.beginPath(); g.ellipse(FX, my + 12, 8, 4, 0, 0, 7); g.fill();
      g.strokeStyle = o.lipCss; g.lineWidth = o.lipstick ? 5 : 3; g.beginPath(); g.ellipse(FX, my + 6, 14, 11, 0, 0, 7); g.stroke();
    } else if (mode === 'happy') {
      g.fillStyle = '#6b1f2a'; g.beginPath(); g.moveTo(FX - 30, my - 6); g.quadraticCurveTo(FX, my - 2, FX + 30, my - 6); g.quadraticCurveTo(FX + 26, my + 30, FX, my + 32); g.quadraticCurveTo(FX - 26, my + 30, FX - 30, my - 6); g.fill();
      g.save(); g.clip(); g.fillStyle = '#ffffff'; g.fillRect(FX - 32, my - 8, 64, 11); g.fillStyle = '#f07a88'; g.beginPath(); g.ellipse(FX, my + 30, 18, 11, 0, 0, 7); g.fill(); g.restore();
      g.strokeStyle = o.lipCss; g.lineWidth = 3.5; g.beginPath(); g.moveTo(FX - 30, my - 6); g.quadraticCurveTo(FX, my - 2, FX + 30, my - 6); g.quadraticCurveTo(FX + 26, my + 30, FX, my + 32); g.quadraticCurveTo(FX - 26, my + 30, FX - 30, my - 6); g.stroke();
    } else if (o.lipstick) {
      g.fillStyle = o.lipCss;
      g.beginPath(); g.moveTo(FX - 24, my); g.quadraticCurveTo(FX - 12, my - 9, FX - 3, my - 5); g.quadraticCurveTo(FX, my - 7, FX + 3, my - 5); g.quadraticCurveTo(FX + 12, my - 9, FX + 24, my); g.quadraticCurveTo(FX, my + 4, FX - 24, my); g.fill();
      g.beginPath(); g.moveTo(FX - 24, my); g.quadraticCurveTo(FX, my + 5, FX + 24, my); g.quadraticCurveTo(FX + 12, my + 15, FX, my + 15); g.quadraticCurveTo(FX - 12, my + 15, FX - 24, my); g.fill();
      g.strokeStyle = 'rgba(80,0,10,0.6)'; g.lineWidth = 2; g.beginPath(); g.moveTo(FX - 24, my); g.quadraticCurveTo(FX, my + 5, FX + 24, my); g.stroke();
      g.fillStyle = 'rgba(255,255,255,0.45)'; g.beginPath(); g.ellipse(FX + 6, my + 9, 5, 2, 0, 0, 7); g.fill();
    } else {
      g.fillStyle = o.lipCss; g.beginPath(); g.ellipse(FX + 2, my + 6, 13, 6, 0, 0, 7); g.fill();
      g.strokeStyle = '#7a3a36'; g.lineWidth = 3.2; g.beginPath(); g.moveTo(FX - 20, my - 2); g.quadraticCurveTo(FX, my + 7, FX + 22, my - 5); g.stroke();
      g.fillStyle = 'rgba(255,255,255,0.35)'; g.beginPath(); g.ellipse(FX + 4, my + 8, 4, 1.6, 0, 0, 7); g.fill();
    }
  });
}

// ---- sculpted hair: a sphere whose radius grows where there is hair and sinks under the skin elsewhere ----
function table(t, a) { for (let i = 1; i < t.length; i++) if (a <= t[i][0]) { const [a0, v0] = t[i - 1], [a1, v1] = t[i]; return v0 + (v1 - v0) * sstep(0, 1, (a - a0) / (a1 - a0)); } return t[t.length - 1][1]; }
function hairGeo(R, sc, line, thick, base, hi, sheenLat) {
  const g = new THREE.SphereGeometry(1, 80, 60), p = g.attributes.position, col = [], d = V3(), cB = C(base), cH = C(hi), c = new THREE.Color();
  for (let i = 0; i < p.count; i++) {
    d.fromBufferAttribute(p, i).normalize();
    const lat = Math.asin(clampN(d.y)), lon = Math.atan2(d.x, d.z), hl = table(line, Math.abs(lon));
    const m = sstep(hl, hl + 0.07, lat), r = 0.955 + m * (0.085 + thick(lat, lon));
    p.setXYZ(i, d.x * r * R * sc.x, d.y * r * R * sc.y, d.z * r * R * sc.z);
    const str = 0.86 + 0.14 * Math.sin(lon * 34 + lat * 5) * Math.sin(lon * 13 - lat * 2);
    c.copy(cB).lerp(cH, 0.55 * Math.exp(-Math.pow((lat - sheenLat) / 0.13, 2)) * (0.6 + 0.4 * Math.sin(lon * 21))).multiplyScalar(str);
    col.push(c.r, c.g, c.b);
  }
  g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals(); return g;
}
const clampN = v => Math.max(-1, Math.min(1, v));
function headGeo() { // a little fuller at the cheeks and narrower at the top, like a kart racer's head
  const g = new THREE.SphereGeometry(1, 64, 48), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i); const k = 1 + 0.07 * Math.exp(-Math.pow((y + 0.3) / 0.35, 2)) - 0.04 * Math.max(0, y); p.setXYZ(i, x * k, y, z * (1 + 0.04 * Math.exp(-Math.pow((y + 0.3) / 0.35, 2)))); }
  g.computeVertexNormals(); return g;
}
const HEAD = headGeo();
const css = h => '#' + C(h).getHexString();

// white tee with a printed Bernese mountain dog and a cockatiel perched on its head
function teeTex() {
  return canvasTex(1024, 1024, (g, w, h) => {
    g.fillStyle = '#f8f8f5'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(0,0,0,${Math.random() * 0.025})`; g.fillRect(Math.random() * w, Math.random() * h, 2, 2); }
    const cx = 512, cy = 540, L = '#1b1b1f';
    g.save(); g.translate(512, 330); g.scale(1.45, 1.25); g.translate(-530, -530);
    g.lineJoin = 'round'; g.lineCap = 'round';
    // dog: ears, head, white blaze and muzzle, rust markings
    g.fillStyle = '#17171b';
    for (const sx of [-1, 1]) { g.beginPath(); g.ellipse(cx + sx * 52, cy - 4, 20, 34, sx * 0.35, 0, 7); g.fill(); }
    g.beginPath(); g.ellipse(cx, cy - 6, 50, 46, 0, 0, 7); g.fill();
    g.fillStyle = '#f6f2ea'; g.beginPath(); g.ellipse(cx, cy + 64, 40, 22, 0, 0, 7); g.fill();
    g.fillStyle = '#b8642a'; for (const sx of [-1, 1]) { g.beginPath(); g.ellipse(cx + sx * 30, cy + 16, 15, 12, 0, 0, 7); g.fill(); g.beginPath(); g.arc(cx + sx * 20, cy - 24, 6.5, 0, 7); g.fill(); }
    g.fillStyle = '#f6f2ea'; g.beginPath(); g.moveTo(cx - 6, cy - 50); g.quadraticCurveTo(cx, cy - 54, cx + 6, cy - 50); g.lineTo(cx + 12, cy); g.quadraticCurveTo(cx + 34, cy + 18, cx + 26, cy + 38); g.quadraticCurveTo(cx, cy + 52, cx - 26, cy + 38); g.quadraticCurveTo(cx - 34, cy + 18, cx - 12, cy); g.closePath(); g.fill();
    for (const sx of [-1, 1]) { g.fillStyle = '#2a1a10'; g.beginPath(); g.arc(cx + sx * 21, cy - 8, 7.5, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(cx + sx * 21 - 2.5, cy - 10.5, 2.6, 0, 7); g.fill(); }
    g.fillStyle = L; g.beginPath(); g.ellipse(cx, cy + 14, 12, 8, 0, 0, 7); g.fill(); g.fillStyle = 'rgba(255,255,255,.6)'; g.beginPath(); g.ellipse(cx - 4, cy + 11, 4, 2, 0, 0, 7); g.fill();
    g.strokeStyle = L; g.lineWidth = 3; g.beginPath(); g.moveTo(cx, cy + 22); g.lineTo(cx, cy + 28); g.moveTo(cx - 12, cy + 28); g.quadraticCurveTo(cx, cy + 36, cx + 12, cy + 28); g.stroke();
    g.fillStyle = '#f2788a'; g.beginPath(); g.ellipse(cx + 3, cy + 37, 6, 8, 0, 0, 7); g.fill();
    // cockatiel perched on the dog's head
    const bx = cx + 92, by = cy - 26;
    g.fillStyle = '#8e9096'; g.beginPath(); g.ellipse(bx - 6, by, 24, 15, -0.5, 0, 7); g.fill();
    g.beginPath(); g.moveTo(bx - 22, by + 10); g.lineTo(bx - 52, by + 30); g.lineTo(bx - 46, by + 20); g.closePath(); g.fill();
    g.fillStyle = '#f2f1ec'; g.beginPath(); g.ellipse(bx - 10, by + 2, 10, 5, -0.5, 0, 7); g.fill();
    g.fillStyle = '#f4d94a'; g.beginPath(); g.arc(bx + 14, by - 16, 13, 0, 7); g.fill();
    g.strokeStyle = '#f4d94a'; g.lineWidth = 4; for (const k of [0, 1, 2]) { g.beginPath(); g.moveTo(bx + 14 + k * 2, by - 27); g.quadraticCurveTo(bx + 10 + k * 3, by - 46, bx - 2 + k * 4, by - 50 + k * 2); g.stroke(); }
    g.fillStyle = '#f0782a'; g.beginPath(); g.arc(bx + 18, by - 12, 5, 0, 7); g.fill();
    g.fillStyle = L; g.beginPath(); g.arc(bx + 19, by - 19, 2.6, 0, 7); g.fill();
    g.fillStyle = '#cdbba8'; g.beginPath(); g.moveTo(bx + 26, by - 17); g.lineTo(bx + 33, by - 12); g.lineTo(bx + 25, by - 10); g.fill();
    g.strokeStyle = '#d08f8f'; g.lineWidth = 3; g.beginPath(); g.moveTo(bx - 2, by + 14); g.lineTo(bx - 2, by + 26); g.moveTo(bx + 6, by + 13); g.lineTo(bx + 6, by + 26); g.stroke();
    // little hearts
    g.fillStyle = '#ff5a6e'; for (const [hx, hy, s] of [[cx + 70, cy - 70, 1], [cx - 76, cy - 52, 0.7]]) { g.beginPath(); g.moveTo(hx, hy + 8 * s); g.bezierCurveTo(hx - 14 * s, hy - 4 * s, hx - 6 * s, hy - 14 * s, hx, hy - 6 * s); g.bezierCurveTo(hx + 6 * s, hy - 14 * s, hx + 14 * s, hy - 4 * s, hx, hy + 8 * s); g.fill(); }
    g.restore();
  });
}
// cockatiel cosplay dress: soft grey with a feather pattern, a pale belly panel and yellow trim
function cosplayTex() {
  return canvasTex(1024, 1024, (g, w, h) => {
    g.fillStyle = '#7f838d'; g.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 34) for (let x = -40; x < w + 40; x += 48) { const ox = (y / 34) % 2 ? 24 : 0; g.strokeStyle = 'rgba(255,255,255,.3)'; g.lineWidth = 5; g.beginPath(); g.arc(x + ox, y, 22, 0.15 * Math.PI, 0.85 * Math.PI); g.stroke(); }
    const gr = g.createRadialGradient(512, 560, 20, 512, 560, 220); gr.addColorStop(0, 'rgba(250,247,238,1)'); gr.addColorStop(0.7, 'rgba(240,236,226,0.95)'); gr.addColorStop(1, 'rgba(240,236,226,0)'); g.fillStyle = gr; g.beginPath(); g.ellipse(512, 580, 95, 190, 0, 0, 7); g.fill();
    g.fillStyle = '#f5d33f'; g.fillRect(0, 210, w, 26); g.fillStyle = '#ffffff'; g.fillRect(0, 236, w, 6);
    g.fillStyle = '#f5d33f'; for (let x = 0; x < w; x += 40) { g.beginPath(); g.arc(x + 20, 1000, 20, Math.PI, 0); g.fill(); }
    g.fillStyle = 'rgba(255,255,255,.9)'; for (const y of [470, 560, 650]) { g.beginPath(); g.arc(512, y, 9, 0, 7); g.fill(); }
    // idol-stage details: gold piping, tiny stars, a waist sash
    g.fillStyle = '#ffcf4a'; g.fillRect(0, 720, w, 14); g.fillStyle = '#ff7a2a'; g.fillRect(0, 734, w, 30); g.fillStyle = '#ffcf4a'; g.fillRect(0, 764, w, 8);
    g.strokeStyle = '#ffcf4a'; g.lineWidth = 6; for (const x of [400, 624]) { g.beginPath(); g.moveTo(x, 242); g.lineTo(x + (x < 512 ? 30 : -30), 720); g.stroke(); }
    const star = (x, y, r) => { g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.45 : r; g.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } g.closePath(); g.fill(); };
    g.fillStyle = 'rgba(255,236,150,.95)'; for (let i = 0; i < 26; i++) star((i * 197) % w, 300 + ((i * 131) % 400), 9 + (i % 3) * 3);
  });
}
// kart-racer proportions
export const BODY_K = 0.84, HEAD_K = 1.04, HEAD_Y = 0.665, LEG_A = 0.3, LEG_B = 0.28, LEG_H = 0.6; // body squash, head scale, head height, thigh, shin, standing hip height
// a soft cartoon rim light on the travellers (the bright outline kart racers have against the scenery)
const toonDone = new WeakSet();
function toon(m) {
  if (!m || !m.isMeshStandardMaterial || toonDone.has(m)) return; toonDone.add(m);
  m.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>', 'float rimK = pow(1.0 - clamp(dot(normal, normalize(vViewPosition)), 0.0, 1.0), 3.0); outgoingLight += vec3(1.0, 0.93, 0.82) * rimK * 0.32 * (0.35 + 0.65 * diffuseColor.rgb);\n#include <opaque_fragment>'); };
  m.customProgramCacheKey = () => 'toon'; m.needsUpdate = true;
}
export function toonAll(root) { root.traverse(o => { if (o.isMesh) [].concat(o.material).forEach(toon); }); }
function person(o) {
  const P = new THREE.Group(); P.position.set(o.x, 0.66, -0.38); car.add(P);
  const skin = std(o.skin, 0.55), top = std(0xffffff, 0.75, { map: o.shirt }), solid = std(o.solid, 0.7), shorts = std(o.shorts, 0.85);
  if (o.shirtRep) o.shirt.repeat.set(...o.shirtRep);
  const sleeveM = o.sleeveMat || top;
  const torso = new THREE.Group(); P.add(torso);
  // kart-racer proportions: a short round body (its parts are built at full height, then squashed) and a big head
  const body = new THREE.Group(); body.scale.y = BODY_K; torso.add(body);
  const torsoMesh = add(torsoGeo(o.torsoPts), top, 0, 0, 0, -0.06, 0, 0, 1, 1, 0.8, body);
  add(new THREE.CylinderGeometry(0.056, 0.062, 0.1, 16), skin, 0, 0.5, 0, 0, 0, 0, 1, 1, 1, body);
  const outfitG = new THREE.Group(); body.add(outfitG); o.outfit(outfitG, skin, top, solid, sleeveM); // own group, so a costume can replace it
  // head with a painted face
  const head = new THREE.Group(); head.position.set(0, HEAD_Y, 0.03); head.scale.setScalar(HEAD_K); torso.add(head);
  const R = 0.275, sc = V3(1, 0.97, 0.94);
  Object.assign(o, { skinCss: css(o.skin), browCss: css(o.brow), lashCss: css(o.lash), lipCss: css(o.lip) });
  const faces = { normal: paintFace(o, 'normal'), blink: paintFace(o, 'blink'), happy: paintFace(o, 'happy'), talk: paintFace(o, 'talk'), sad: paintFace(o, 'sad') };
  const faceMat = new THREE.MeshStandardMaterial({ map: faces.normal, roughness: 0.5 });
  const hm = add(HEAD, faceMat, 0, 0, 0, 0, 0, 0, R * sc.x, R * sc.y, R * sc.z, head);
  // a second skin of the head fades the next expression in over the current one, so faces change smoothly
  const ovMat = new THREE.MeshStandardMaterial({ map: faces.normal, roughness: 0.5, transparent: true, opacity: 0, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1 });
  const ov = add(HEAD, ovMat, 0, 0, 0, 0, 0, 0, R * sc.x * 1.002, R * sc.y * 1.002, R * sc.z * 1.002, head); ov.castShadow = false; ov.visible = false; ov.renderOrder = 1;
  feature(head, SPH, skin, R, sc, 0, -0.17, -0.012, [0.03, 0.026, 0.03]); // nose
  if (o.ears) for (const sx of [-1, 1]) { const e = add(SPH, skin, sx * R * 0.98, -R * 0.08, -0.01, 0, 0, 0, 0.03, 0.055, 0.04, head); }
  const hairM = std(0xffffff, o.hairR, { vertexColors: true, metalness: o.hairMetal || 0 });
  const hairMesh = add(hairGeo(R, sc, o.hairLine, o.hairThick, o.hair, o.hairHi, o.sheen), hairM, 0, 0, 0, 0, 0, 0, 1, 1, 1, head);
  o.hairFn(head, hairM, R, sc);
  // arms + legs
  const cyl = new THREE.CylinderGeometry(1, 1, 1, 14);
  const mk = m => { const s = new THREE.Mesh(cyl, m); s.castShadow = true; P.add(s); return s; };
  const arms = [0, 1].map(() => ({ up: mk(skin), sl: mk(sleeveM), lo: mk(skin), hand: add(SPH, skin, 0, 0, 0, 0, 0, 0, 0.066, 0.06, 0.074, P), th: add(SPH, skin, 0, 0, 0, 0, 0, 0, 0.022, 0.022, 0.03, P), elb: add(SPH, skin, 0, 0, 0, 0, 0, 0, 0.052, 0.052, 0.052, P), sh: add(SPH, sleeveM, 0, 0, 0, 0, 0, 0, o.sleeve * 1.15, o.sleeve * 1.15, o.sleeve * 1.15, P) }));
  const legs = []; for (const x of [-0.08, 0.08]) { const th = add(new THREE.CylinderGeometry(0.095, 0.09, LEG_A, 16), shorts, x, 0.06, 0.17, Math.PI / 2 - 0.12, 0, 0, 1, 1, 1, P), sh = add(new THREE.CylinderGeometry(0.062, 0.056, LEG_B, 14), skin, x, -0.05, 0.37, 0.35, 0, 0, 1, 1, 1, P), foot = add(SPH, std(0xf4f4f4, 0.6), x, -0.2, 0.42, 0, 0, 0, 0.075, 0.055, 0.12, P); foot.visible = false; legs.push({ th, sh, foot, x }); }
  const p = { P, torso, body, torsoMesh, headMesh: hm, headOv: ov, head, arms, legs, eyes: [], o, outfitG, topMat: top, sleeveM, skinM: skin, shortsM: shorts, shorts0: shorts.color.clone(), shirt0: o.shirt, sleeve0: sleeveM.color.clone(), crestG: o.crestG || null, cos: null, hairMesh, walk: 0, yaw: 0, tw: 0, wave: 0, cheer: 0, talk: 0, laugh: 0, point: 0, relax: 0, hug: 0 };
  let cur = faces.normal, nxt = null, fk = 0, lt = 0;
  p.setFace = (t, mode) => {
    const dt = Math.min(0.1, Math.max(0, t - lt)); lt = t;
    if (p.model) { p.model.face(t, mode, mode !== 'happy' && mode !== 'sad' && ((t + 20 + o.x * 3.1) % o.blinkP) < 0.15); return; } // the Blender models have eyes and mouth of their own
    const blink = mode !== 'happy' && mode !== 'sad' && ((t + 20 + o.x * 3.1) % o.blinkP) < 0.16; const f = blink ? faces.blink : faces[mode] || faces.normal;
    if (!nxt && f !== cur) { nxt = f; fk = 0; ovMat.map = f; }
    if (nxt) { const quick = nxt === faces.blink || cur === faces.blink, dur = quick ? 0.06 : nxt === faces.talk || cur === faces.talk ? 0.08 : 0.3; fk += dt / dur;
      if (fk >= 1) { cur = nxt; faceMat.map = cur; nxt = null; fk = 0; } }
    ovMat.opacity = nxt ? fk * fk * (3 - 2 * fk) : 0; ov.visible = !!nxt; };
  toonAll(P);
  return p;
}
export const driver = person({
  x: 0.42, skin: 0xefb38c, iris: '#2f7fe0', iris2: '#8fd0ff', irisDark: '#123a78', eyeH: 1, brow: 0xa77d3e, browW: 7, browTilt: 0.2, lash: 0x4a3222, lip: 0xe08a86, sleeve: 0.074, ears: true, blinkP: 3.7,
  hair: 0xd9a955, hairHi: 0xfff1b8, sheen: 0.75, hairR: 0.55, shorts: 0x3d5a80, solid: 0xf8f8f5,
  shirt: teeTex(), sleeveMat: std(0xf8f8f5, 0.85),
  torsoPts: [[0.001, 0], [0.13, 0], [0.15, 0.06], [0.146, 0.16], [0.166, 0.3], [0.192, 0.385], [0.162, 0.445], [0.075, 0.48], [0.001, 0.49]],
  // short sides, voluminous swept-up blond quiff
  hairLine: [[0, 0.5], [0.6, 0.44], [1.1, 0.14], [1.32, -0.04], [1.42, -0.2], [1.52, -0.2], [1.6, 0.14], [1.95, 0.06], [2.4, -0.5], [3.15, -0.62]],
  hairThick: (lat, lon) => 0.01 + 0.12 * sstep(0.1, 0.9, lat) + 0.42 * Math.exp(-Math.pow((lon - 0.22) / 0.6, 2)) * sstep(0.46, 0.7, lat) * (1 - sstep(0.9, 1.5, lat)) + 0.04 * Math.max(0, Math.sin(lon * 11 + lat * 3)) * sstep(0.5, 0.9, lat) - 0.05 * sstep(0.0, -0.5, lat),
  outfit(t, skin, top, solid) { // white tee (Bernese dog + cockatiel print), ribbed collar, shell necklace, sunglasses hooked on the collar
    add(new THREE.TorusGeometry(0.066, 0.012, 8, 28), solid, 0, 0.47, 0.012, Math.PI / 2 - 0.15, 0, 0, 1, 1, 0.9, t);
    for (let i = 0; i < 18; i++) { const a = Math.PI * (0.05 + i / 17 * 0.9); add(SPH, std(i % 3 ? 0xf5efe0 : 0xd9b48a, 0.4), Math.cos(a) * 0.078, 0.475 - Math.sin(a) * 0.055, 0.04 + Math.sin(a) * 0.05, 0, 0, 0, 0.012, 0.011, 0.011, t); }
    const lens = std(0x15171c, 0.08, { metalness: 0.6 }), fr = std(0xd4af37, 0.2, { metalness: 1 });
    for (const sx of [-1, 1]) add(SPH, lens, sx * 0.03, 0.43, 0.105, 0.5, 0, 0, 0.026, 0.019, 0.006, t);
    add(new THREE.BoxGeometry(0.022, 0.004, 0.004), fr, 0, 0.44, 0.108, 0, 0, 0, 1, 1, 1, t);
  },
  hairFn() { },
});
export const passenger = person({
  x: -0.42, skin: 0xf6c3a0, iris: '#6a3a1e', iris2: '#c08a5a', irisDark: '#2a140a', eyeH: 1.1, brow: 0x1a1214, browW: 6.5, browTilt: -0.1, lash: 0x0e0a0c, liner: true, lipstick: true, lip: 0xd0283a, sleeve: 0.095, blinkP: 4.3, cheekPatch: true,
  hair: 0x1a141e, hairHi: 0x8a86b0, sheen: 0.95, hairR: 0.32, hairMetal: 0.1, shorts: 0xf4f0e6, solid: 0xf5d33f,
  shirt: cosplayTex(), sleeveMat: std(0x8a8e98, 0.8),
  torsoPts: [[0.001, 0], [0.135, 0], [0.148, 0.06], [0.128, 0.17], [0.152, 0.29], [0.17, 0.37], [0.146, 0.44], [0.07, 0.475], [0.001, 0.485]],
  // long straight black hair with a centre part, covering the ears
  hairLine: [[0, 0.5], [0.3, 0.46], [0.65, 0.34], [0.95, 0.08], [1.18, -0.38], [1.45, -0.95], [3.15, -1.2]],
  hairThick: (lat, lon) => 0.03 + 0.05 * sstep(0.2, 1.0, lat) - 0.04 * Math.exp(-Math.pow(lon / 0.05, 2)) * sstep(0.5, 0.75, lat) + 0.05 * sstep(0.25, -0.6, lat),
  outfit(t, skin, top, solid, sleeveM) { // cockatiel cosplay: feather-print dress, yellow ruffled collar, orange bow, little wings on the back
    add(SPH, skin, 0, 0.44, 0.07, 0, 0, 0, 0.075, 0.05, 0.04, t);
    for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; add(SPH, solid, Math.cos(a) * 0.128, 0.41 + (Math.sin(a) > 0 ? -0.012 : 0.012), Math.sin(a) * 0.1, 0, 0, 0, 0.03, 0.022, 0.03, t); }
    const bow = std(0xff7a2a, 0.5);
    for (const sx of [-1, 1]) add(SPH, bow, sx * 0.035, 0.39, 0.13, 0, 0, sx * 0.5, 0.04, 0.026, 0.018, t);
    add(SPH, bow, 0, 0.39, 0.138, 0, 0, 0, 0.016, 0.016, 0.014, t);
    for (let i = 0; i < 28; i++) { const a = i / 28 * Math.PI * 2; add(SPH, std(0xffffff, 0.7), Math.cos(a) * 0.14, 0.015, Math.sin(a) * 0.115, 0, 0, 0, 0.03, 0.02, 0.03, t); }
    const wing = new THREE.Shape(); wing.moveTo(0, 0); wing.quadraticCurveTo(0.2, 0.05, 0.26, -0.18); wing.quadraticCurveTo(0.14, -0.12, 0.05, -0.2); wing.quadraticCurveTo(0.02, -0.1, 0, 0);
    const wg = new THREE.ShapeGeometry(wing, 8), wm = std(0x9fa1a9, 0.8, { side: THREE.DoubleSide }), wp = std(0xf7f6f0, 0.8, { side: THREE.DoubleSide });
    for (const sx of [-1, 1]) { const w = add(wg, wm, sx * 0.04, 0.38, -0.1, 0, sx * -0.5, 0, sx, 1, 1, t); w.userData.wing = sx; add(wg, wp, sx * 0.07, 0.34, -0.105, 0, sx * -0.5, 0, sx * 0.5, 0.45, 1, t); }
    // stage-costume extras: star brooch on the bow, puffed shoulders with gold cuffs, gold belt, layered tulle skirt, feather capelet
    const gold = std(0xffcf4a, 0.25, { metalness: 1 }), tulle = std(0xfff4fb, 0.6, { transparent: true, opacity: 0.75, side: THREE.DoubleSide }), puff = std(0xf4f2ee, 0.7);
    const st5 = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 0.011 : 0.025; i ? st5.lineTo(Math.cos(a) * r, Math.sin(a) * r) : st5.moveTo(Math.cos(a) * r, Math.sin(a) * r); }
    add(new THREE.ExtrudeGeometry(st5, { depth: 0.006, bevelEnabled: false }), gold, 0, 0.39, 0.15, 0, 0, 0, 1, 1, 1, t);
    for (const sx of [-1, 1]) { add(SPH, puff, sx * 0.158, 0.405, 0, 0, 0, sx * 0.4, 0.07, 0.06, 0.07, t); add(new THREE.TorusGeometry(0.052, 0.008, 6, 18), gold, sx * 0.178, 0.36, 0, Math.PI / 2, 0, sx * 0.4, 1, 1, 1, t); }
    add(new THREE.TorusGeometry(0.13, 0.01, 6, 32), gold, 0, 0.17, 0, Math.PI / 2, 0, 0, 1, 0.82, 1, t);
    for (let k = 0; k < 3; k++) add(new THREE.CylinderGeometry(0.14 + k * 0.012, 0.2 + k * 0.02, 0.09, 28, 1, true), tulle, 0, 0.05 - k * 0.03, 0, 0, 0, 0, 1, 1, 0.82, t);
    const cape = new THREE.Shape(); cape.moveTo(-0.13, 0); cape.lineTo(0.13, 0); for (let i = 6; i >= 0; i--) { const x = -0.15 + i * 0.05; cape.quadraticCurveTo(x + 0.025, -0.2, x, -0.16); }
    add(new THREE.ShapeGeometry(cape, 6), std(0xf5d33f, 0.75, { side: THREE.DoubleSide }), 0, 0.45, -0.125, 0.25, Math.PI, 0, 1, 1, 1, t);
  },
  hairFn(head, hairM, R) { // the long fall of hair, a yellow cockatiel crest headband, gold earrings
    const back = new THREE.Group(); back.position.set(0, 0.0, 0); head.add(back); head.userData.back = back;
    const NA = 40, NY = 14, pos = [], col = [], idx = [], c0 = C(0x1a141e), c1 = C(0x4a4462), c = new THREE.Color();
    for (let j = 0; j <= NY; j++) for (let i = 0; i <= NA; i++) {
      const v = j / NY, lon = 0.98 + (Math.PI * 2 - 1.96) * i / NA, front = sstep(1.5, 1.0, Math.min(lon, Math.PI * 2 - lon));
      const yEnd = -0.86 + 0.04 * Math.sin(i * 1.7) + front * 0.18, y = -0.02 + v * (yEnd + 0.02);
      const r = R * (1.06 + 0.24 * sstep(0, 0.5, v) - 0.06 * sstep(0.6, 1, v)) + front * 0.02 * v;
      pos.push(Math.sin(lon) * r, y, Math.cos(lon) * r * 0.95);
      c.copy(c0).lerp(c1, 0.35 * Math.max(0, Math.sin(i * 2.3)) * (1 - v)).multiplyScalar(0.85 + 0.15 * Math.sin(i * 3.1)); col.push(c.r, c.g, c.b);
    }
    for (let j = 0; j < NY; j++) for (let i = 0; i < NA; i++) { const a = j * (NA + 1) + i, b = a + 1, d = a + NA + 1, e = d + 1; idx.push(a, d, b, b, d, e); }
    const cg = new THREE.BufferGeometry(); cg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); cg.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); cg.setIndex(idx); cg.computeVertexNormals();
    const cm = hairM.clone(); cm.side = THREE.DoubleSide; add(cg, cm, 0, 0, 0, 0, 0, 0, 1, 1, 1, back);
    const gold = std(0xffcf4a, 0.2, { metalness: 1 }), crest = std(0xf5d33f, 0.6), hd = head; head = new THREE.Group(); hd.add(head); this.crestG = head; // crest headband + earrings: hidden by costumes
    const band = add(new THREE.TorusGeometry(R * 1.13, 0.012, 6, 32, Math.PI), crest, 0, 0, 0, 0, 0, 0, 1, 1.0, 1, head); band.rotation.set(0, 0, 0); band.rotation.x = -0.25;
    for (let i = 0; i < 6; i++) {
      const dx = (i - 2.5) * 0.018, f = Math.abs(i - 2.5) / 2.5;
      const cur = new THREE.CatmullRomCurve3([V3(dx, R * 1.08, R * 0.22), V3(dx, R * (1.65 - f * 0.2), R * 0.3), V3(dx * 1.4, R * (2.1 - f * 0.3), R * 0.0), V3(dx * 1.8, R * (2.05 - f * 0.35), -R * 0.5)]);
      add(new THREE.TubeGeometry(cur, 18, 0.02 - f * 0.005, 6), crest, 0, 0, 0, 0, 0, 0, 1, 1, 1, head);
    }
    for (const sx of [-1, 1]) add(new THREE.TorusGeometry(0.03, 0.006, 6, 16), gold, sx * R * 1.0, -R * 0.62, 0.05, 0, sx * 1.2, 0, 1, 1, 1, head);
  },
});
const UP = V3(0, 1, 0), tv = V3(), tv2 = V3(), sP = V3(), eP = V3(), hP = V3();
function limb(mesh, a, b, r) { tv.subVectors(b, a); const L = tv.length(); mesh.position.addVectors(a, b).multiplyScalar(0.5); mesh.quaternion.setFromUnitVectors(UP, tv.normalize()); mesh.scale.set(r, L, r); }
// legs: from sitting in the car (k = 0) to standing and walking (k = 1); ph is the walking phase
export function poseLegs(p, k, ph, stride = 1) {
  if (p.model) p.model.legs(k, i => { const a = Math.sin(ph + i * Math.PI) * 0.5 * stride, b = Math.max(0, Math.sin(ph + i * Math.PI + 1.3)) * 0.7 * stride, x = i ? 0.088 : -0.088, h = V3(x, 0, 0.02), n = h.clone().add(V3(0, -Math.cos(a) * 0.27, Math.sin(a) * 0.27)); return [h, n, n.clone().add(V3(0, -Math.cos(a - b) * 0.21, Math.sin(a - b) * 0.21))]; });
  for (let i = 0; i < 2; i++) { const L = p.legs[i], a = Math.sin(ph + i * Math.PI) * 0.5 * stride, b = Math.max(0, Math.sin(ph + i * Math.PI + 1.3)) * 0.7 * stride;
    const hip = V3(L.x, 0.06, 0.02), d = V3(0, -Math.cos(a), Math.sin(a)), knee = hip.clone().addScaledVector(d, LEG_A), e = V3(0, -Math.cos(a - b), Math.sin(a - b)), ankle = knee.clone().addScaledVector(e, LEG_B);
    L.th.position.set(L.x, lerp(0.06, hip.y + d.y * LEG_A / 2, k), lerp(0.17, hip.z + d.z * LEG_A / 2, k)); L.th.rotation.x = lerp(Math.PI / 2 - 0.12, -a + Math.PI, k) ;
    L.sh.position.set(L.x, lerp(-0.05, knee.y + e.y * LEG_B / 2, k), lerp(0.37, knee.z + e.z * LEG_B / 2, k)); L.sh.rotation.x = lerp(0.35, -(a - b) + Math.PI, k);
    L.foot.visible = k > 0.5; L.foot.position.set(L.x, ankle.y - 0.015, ankle.z + 0.06); }
}
export function poseArms(p, t, wheelA) {
  for (let k = 0; k < 2; k++) {
    const sx = k ? -1 : 1, a = p.arms[k], c = Math.cos(p.tw), s = Math.sin(p.tw);
    const lx = sx * 0.18; sP.set(lx * c, 0.345, -lx * s);
    if (p === driver) {
      const ang = wheelA + (sx > 0 ? 0 : Math.PI);
      hP.set(Math.cos(ang) * 0.165, 0.3 + Math.sin(ang) * 0.165 * 0.88, 0.62 - Math.sin(ang) * 0.165 * 0.48);
      if (k === 1 && p.wave > 0.01) hP.lerp(V3(-0.36, 1.0 + Math.sin(t * 10) * 0.05, 0.05 + Math.sin(t * 9) * 0.12), p.wave);
      if (k === 0 && p.relax > 0.01) hP.lerp(V3(0.3, 0.42 + Math.sin(t * 5) * 0.01, 0.2), p.relax); // one hand resting on the door
      if (p.walk > 0.01) hP.lerp(V3(sx * 0.27, 0.1, Math.sin(t * 9 + k * Math.PI) * 0.18), p.walk);
      if (k === 1 && p.cheer > 0.01) hP.lerp(V3(-0.2, 1.1, 0.2), p.cheer);
    } else {
      hP.set(sx * 0.16, 0.14, 0.38);
      if (k === 1) hP.set(-0.3, 0.28, 0.18);
      if (p.walk > 0.01) hP.lerp(V3(sx * 0.27, 0.1, Math.sin(t * 9 + k * Math.PI) * 0.18), p.walk);
      if (k === 0 && p.wave > 0.01) hP.lerp(V3(0.08 + Math.sin(t * 9) * 0.14, 1.05, 0.1), p.wave);
      if (k === 0 && p.point > 0.01) hP.lerp(V3(0.55, 0.74 + Math.sin(t * 3) * 0.02, 0.42), p.point); // pointing out to sea
      if (k === 1 && p.talk > 0.5) hP.lerp(V3(-0.12 + Math.sin(t * 4) * 0.06, 0.42 + Math.abs(Math.sin(t * 5)) * 0.08, 0.32), 0.7); // talking with her hands
      if (p.cheer > 0.01) hP.lerp(V3(sx * 0.3, 1.1, 0.15), p.cheer);
    }
    if (p.hug > 0.01) { const inner = p === driver ? k === 1 : k === 0, d = p === driver ? -1 : 1; hP.lerp(inner ? V3(d * 0.62, 0.5, -0.06) : V3(d * 0.3, 0.42, 0.24), p.hug); }
    if (p.model) { // the model's own shoulders; the arm never gets longer than it can look good
      sP.set(sx * SHOULDER[0] * c, SHOULDER[1], -sx * SHOULDER[0] * s); if (hP.y > 0.6 && p.hug < 0.1) hP.x += sx * 0.34 * Math.min(1, (hP.y - 0.6) / 0.4); /* raised hands stay clear of the big head */ tv.subVectors(hP, sP); const L = tv.length(); if (L > 0.62) hP.copy(sP).addScaledVector(tv, 0.62 / L);
      const bend = Math.max(0.25, 1 - Math.max(0, L - 0.3) / 0.36); eP.addVectors(sP, hP).multiplyScalar(0.5).add(tv.set(sx * 0.1 * bend, -0.1 * bend, -0.05 * bend)); p.model.arm(k, sP, eP, hP); continue; }
    eP.addVectors(sP, hP).multiplyScalar(0.5).add(tv.set(sx * 0.08, -0.08, -0.04));
    limb(a.up, sP, eP, 0.058); limb(a.sl, sP, tv2.lerpVectors(sP, eP, 0.62), 0.078); limb(a.lo, eP, hP, 0.05); a.hand.position.copy(hP);
    if (p.model3d) { tv.subVectors(hP, eP).normalize(); a.hand.quaternion.setFromUnitVectors(UP, tv); a.hand.position.addScaledVector(tv, 0.03); } // the modelled hand follows the forearm
    a.th.position.copy(hP).add(tv.set(-sx * 0.03, 0.03, 0.02)); a.elb.position.copy(eP); a.sh.position.copy(sP);
  }
  p.setFace(t, p.hug > 0.5 ? 'sad' : p.wave > 0.3 || p.cheer > 0.3 || p.laugh > 0.5 ? 'happy' : p.talk > 0.5 && Math.sin(t * 17 + p.o.x * 5) + 0.6 * Math.sin(t * 6.3) > -0.2 ? 'talk' : 'normal');
}

// the car body as a smooth lofted shell: the side profile above (z along the car, y up) swept with a rounded cross-section
// whose sides bulge (tumblehome), with a rounded nose and tail, so the clear coat catches long rolling highlights
var shellTop, shellX; // set by bodyShell (the car is built at load, before this line runs)
// a thin strip lying on top of the shell (racing stripes): follows the curve of the bonnet and the boot
function topStrip(x, w, z0, z1, lift) { const pos = [], idx = [], N = Math.ceil((z1 - z0) / 0.04); for (let i = 0; i <= N; i++) { const z = z0 + (z1 - z0) * i / N, y = shellTop(z) + lift; pos.push(x - w / 2, y, z, x + w / 2, y, z); if (i) { const a = (i - 1) * 2; idx.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g; }
function bodyShell(pts) {
  const top = pts.slice(0, 11).map(([z, y]) => [z, y]).reverse(), bot = [[-2.3, 0.62], [-2.27, 0.36], [-2.1, 0.26], [2.05, 0.26], [2.27, 0.32], [2.3, 0.42]];
  const at = (L, z) => { for (let i = 1; i < L.length; i++) if (z <= L[i][0]) { const [z0, y0] = L[i - 1], [z1, y1] = L[i]; const t = (z - z0) / Math.max(1e-6, z1 - z0); return y0 + (y1 - y0) * t; } return L[L.length - 1][1]; };
  const zs = []; const NZ = 96; for (let i = 0; i <= NZ; i++) { const u = i / NZ; zs.push(-2.38 + 4.76 * (0.5 - 0.5 * Math.cos(u * Math.PI)) * 0.3 + 4.76 * u * 0.7); }
  for (const z of [0.79, 0.83, 0.87, 0.91, -0.92, -0.96, -1.0, -1.04]) zs.push(z); zs.sort((a, b) => a - b);
  const NC = 56, pos = [], idx = [];
  // smooth the cockpit step a little so the shell has no razor edge
  const topY = z => { let a = 0, w = 0; for (let k = -2; k <= 2; k++) { const q = Math.exp(-k * k / 2); a += at(top, Math.max(-2.3, Math.min(2.3, z + k * 0.012))) * q; w += q; } return a / w; };
  const section = z => { const zc = Math.max(-2.3, Math.min(2.3, z)), e = Math.max(0, Math.abs(z) - 2.12) / 0.26, end = Math.sqrt(Math.max(0.0004, 1 - e * e));
    const yt = topY(zc) + 0.06, yb = at(bot, zc) - 0.06; return { zc, yt, yc: (yt + yb) / 2, hh: (yt - yb) / 2 * (0.55 + 0.45 * end), hw: 0.945 * (1 - 0.045 * Math.pow(zc / 2.3, 2)) * end }; };
  shellTop = z => { const q = section(z); return q.yc + q.hh; };
  shellX = (y, z) => { const q = section(z), v = Math.max(-1, Math.min(1, (y - q.yc) / q.hh)), n = v > 0 ? 2.6 : 3.6, sn = Math.sign(v) * Math.pow(Math.abs(v), n / 2), c = Math.sqrt(Math.max(0, 1 - sn * sn)); return q.hw * Math.pow(c, 2 / n) * (1 - 0.07 * Math.max(0, sn)); };
  for (const z of zs) {
    const { zc, yc, hh, hw } = section(z);
    for (let j = 0; j < NC; j++) { const a = j / NC * Math.PI * 2, c = Math.cos(a), sn = Math.sin(a), n = sn > 0 ? 2.6 : 3.6;
      const x = hw * Math.sign(c) * Math.pow(Math.abs(c), 2 / n) * (1 - 0.07 * Math.max(0, sn)), y = yc + hh * Math.sign(sn) * Math.pow(Math.abs(sn), 2 / n);
      pos.push(x, y + (sn > 0 ? 0 : 0), zc + (z - zc) * 0.3); }
  }
  for (let i = 0; i < zs.length - 1; i++) for (let j = 0; j < NC; j++) { const a = i * NC + j, b = i * NC + (j + 1) % NC, c = a + NC, d = b + NC; idx.push(a, b, c, b, d, c); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g;
}

// ======================= COCKATIELS (more natural) =======================
const featherGeo = (() => { const s = new THREE.Shape(); s.moveTo(0, 0); s.quadraticCurveTo(0.5, 0.25, 0.42, 0.82); s.quadraticCurveTo(0.05, 1.08, -0.28, 0.85); s.quadraticCurveTo(-0.5, 0.3, 0, 0); const g = new THREE.ShapeGeometry(s, 6); g.rotateX(-Math.PI / 2); return g; })(); // unit feather along -z
export function cockatiel(lutino) {
  const g = new THREE.Group();
  const prof = [[0.001, -0.17], [0.028, -0.145], [0.052, -0.09], [0.066, -0.02], [0.066, 0.045], [0.054, 0.095], [0.046, 0.12], [0.053, 0.15], [0.051, 0.188], [0.036, 0.212], [0.001, 0.226]].map(([r, y]) => new THREE.Vector2(r, y));
  const bg = new THREE.LatheGeometry(prof, 22); bg.rotateX(Math.PI / 2);
  const p = bg.attributes.position, col = [];
  const body = C(lutino ? '#f5eed8' : '#8b8c90'), belly = C(lutino ? '#fbf6e6' : '#a3a4a8'), face = C(lutino ? '#f8e36a' : '#f1d651'), crown = C(lutino ? '#f3e08a' : '#9a9a8a');
  for (let i = 0; i < p.count; i++) {
    const y = p.getY(i), z = p.getZ(i);
    const c = body.clone().lerp(belly, sstep(0.0, -0.05, y));
    if (z > 0.115) c.copy(face).lerp(crown, sstep(0.0, 0.05, y) * sstep(0.2, 0.13, z) * 0.8);
    else if (z > 0.09) c.lerp(face, (z - 0.09) / 0.025);
    col.push(c.r, c.g, c.b);
  }
  bg.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  add(bg, std(0xffffff, 0.85, { vertexColors: true }), 0, 0, 0, 0, 0, 0, 1, 1, 1, g);
  const cheek = std(0xf0742a, 0.7), eye = std(0x0d0d0d, 0.1), beak = std(0xd8c4b0, 0.5);
  for (const x of [-1, 1]) { add(SPH, cheek, x * 0.042, -0.005, 0.175, 0, 0, 0, 0.01, 0.018, 0.022, g); add(SPH, eye, x * 0.037, 0.015, 0.192, 0, 0, 0, 0.009, 0.009, 0.009, g); add(SPH, std(0xffffff, 0.1), x * 0.043, 0.019, 0.196, 0, 0, 0, 0.003, 0.003, 0.003, g); }
  add(new THREE.ConeGeometry(0.017, 0.04, 10), beak, 0, -0.012, 0.226, Math.PI / 2 + 0.75, 0, 0, 1, 1, 1, g);
  add(SPH, beak, 0, -0.022, 0.215, 0, 0, 0, 0.012, 0.01, 0.012, g);
  const crestM = std(lutino ? 0xf8e36a : 0xe9d35a, 0.7);
  for (let i = 0; i < 6; i++) {
    const dx = (i % 3 - 1) * 0.008, f = i / 5;
    const curve = new THREE.CatmullRomCurve3([V3(dx, 0.035, 0.19 - f * 0.02), V3(dx, 0.09 + f * 0.015, 0.19 - f * 0.02), V3(dx * 1.5, 0.14 + f * 0.02, 0.15 - f * 0.03), V3(dx * 2, 0.155 + f * 0.015, 0.09 - f * 0.03)]);
    add(new THREE.TubeGeometry(curve, 10, 0.006 - f * 0.002, 5), crestM, 0, 0, 0, 0, 0, 0, 1, 1, 1, g);
  }
  const prim = std(lutino ? 0xf3ead0 : 0x6c6d72, 0.85, { side: THREE.DoubleSide }), cov = std(lutino ? 0xfaf5e6 : 0x85868a, 0.85, { side: THREE.DoubleSide }), patch = std(0xf6f5f0, 0.8, { side: THREE.DoubleSide });
  const wings = [-1, 1].map(sx => {
    const piv = new THREE.Group(); piv.position.set(sx * 0.05, 0.03, 0.05); g.add(piv);
    for (let k = 0; k < 8; k++) { const a = 0.35 + k * 0.17, L = 0.24 - k * 0.012; const f = add(featherGeo, prim, sx * (0.05 + k * 0.016), 0, -0.01, 0, -sx * a, 0, 0.055, 1, L, piv); f.castShadow = true; }
    add(featherGeo, cov, sx * 0.07, 0.004, 0.02, 0, -sx * 1.0, 0, 0.13, 1, 0.16, piv);
    add(featherGeo, patch, sx * 0.09, 0.007, 0.0, 0, -sx * 1.15, 0, 0.06, 1, 0.11, piv);
    return { piv, sx };
  });
  const tailM = std(lutino ? 0xefe4c2 : 0x5a5b60, 0.85, { side: THREE.DoubleSide });
  for (let k = 0; k < 5; k++) add(featherGeo, tailM, (k - 2) * 0.008, 0.005, -0.14, 0.08, (k - 2) * 0.09, 0, 0.045, 1, 0.3 - Math.abs(k - 2) * 0.03, g);
  for (const x of [-1, 1]) add(SPH, std(0xd9a0a0, 0.6), x * 0.022, -0.06, 0.0, 0, 0, 0, 0.012, 0.01, 0.02, g);
  g.scale.setScalar(2.0); g.userData.wings = wings; bake(g); return g;
}
// ======================= RIVAL: THE ANCESTRAL COCKATIEL =======================
// An ancient, earthy-feathered cockatiel with a dino-spiked back and a bone necklace, driving a stone-age log kart.
export function makeRival() {
  const g = new THREE.Group(), k = new THREE.Group(); g.add(k);
  const bark = std(0x7a4a24, 0.95), ring = std(0xd2a46a, 0.8), stone = std(0x8d8a82, 1), boneM = std(0xf1ead8, 0.6), leaf = std(0x3fa34d, 0.7, { side: THREE.DoubleSide });
  const log = add(new THREE.CylinderGeometry(0.72, 0.78, 3.4, 14), bark, 0, 0.85, 0, Math.PI / 2, 0, 0, 1, 1, 1, k); log.castShadow = true;
  for (const z of [-1.71, 1.71]) add(new THREE.CylinderGeometry(0.7, 0.7, 0.04, 14), ring, 0, 0.85, z, Math.PI / 2, 0, 0, 1, 1, 1, k);
  add(SPH, std(0x3b2412, 1), 0, 1.5, -0.2, 0, 0, 0, 0.5, 0.12, 0.8, k);
  const wheels = [];
  for (const x of [-1.05, 1.05]) for (const z of [-1.15, 1.15]) { const w = add(new THREE.CylinderGeometry(0.55, 0.55, 0.42, 9), stone, x, 0.55, z, 0, 0, Math.PI / 2, 1, 1, 1, k); w.castShadow = true; wheels.push(w); }
  for (const z of [-1.15, 1.15]) add(new THREE.CylinderGeometry(0.06, 0.06, 2.3, 6), bark, 0, 0.55, z, 0, 0, Math.PI / 2, 1, 1, 1, k);
  // bone spoiler and a leaf flag
  const bone = (x, y, z, rz) => { const b = new THREE.Group(); b.position.set(x, y, z); b.rotation.z = rz; k.add(b); add(new THREE.CylinderGeometry(0.06, 0.06, 1.1, 6), boneM, 0, 0, 0, 0, 0, Math.PI / 2, 1, 1, 1, b); for (const sx of [-0.55, 0.55]) for (const dy of [-0.06, 0.06]) add(SPH, boneM, sx, dy, 0, 0, 0, 0, 0.1, 0.1, 0.1, b); };
  bone(0, 1.75, -1.6, 0); add(new THREE.CylinderGeometry(0.04, 0.04, 0.5, 5), boneM, -0.4, 1.5, -1.6, 0, 0, 0, 1, 1, 1, k); add(new THREE.CylinderGeometry(0.04, 0.04, 0.5, 5), boneM, 0.4, 1.5, -1.6, 0, 0, 0, 1, 1, 1, k);
  add(new THREE.CylinderGeometry(0.03, 0.03, 1.6, 5), bark, 0.6, 2.0, -1.3, 0, 0, 0, 1, 1, 1, k);
  const lf = new THREE.Shape(); lf.moveTo(0, 0); lf.quadraticCurveTo(0.35, 0.25, 0.8, 0); lf.quadraticCurveTo(0.35, -0.25, 0, 0);
  const flag = new THREE.Mesh(new THREE.ShapeGeometry(lf), leaf); flag.position.set(0.6, 2.65, -1.3); flag.rotation.y = Math.PI / 2; k.add(flag);
  // the bird, perched upright in the log
  const bird = cockatiel(false); bird.scale.setScalar(6.4); bird.position.set(0, 1.75, 0.2); bird.rotation.x = -0.75; g.add(bird);
  const crestMats = [];
  bird.traverse(o => { if (!o.isMesh) return; const m = o.material, h = m.color.getHex();
    if (m.vertexColors) m.color.setHex(0xc4a27a);
    else if (h === 0xe9d35a) { m.color.setHex(0xff6a2a); m.emissive = new THREE.Color(0); crestMats.push(m); }
    else if (h === 0x6c6d72 || h === 0x5a5b60) m.color.setHex(0x5b4630);
    else if (h === 0x85868a) m.color.setHex(0x8a6a44);
    else if (h === 0xf6f5f0) m.color.setHex(0xe8c27a); });
  // dino spikes along the back, angry-able brows, bone-bead necklace
  const spike = std(0x9b5a2a, 0.7);
  for (let i = 0; i < 5; i++) add(new THREE.ConeGeometry(0.014, 0.04, 6), spike, 0, 0.062 - i * 0.004, 0.06 - i * 0.045, -0.4, 0, 0, 1, 1, 1, bird);
  const brows = [-1, 1].map(x => add(new THREE.BoxGeometry(0.034, 0.007, 0.008), std(0x2a1a0e, 0.8), x * 0.037, 0.034, 0.195, 0, 0, 0, 1, 1, 1, bird));
  for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2; add(SPH, boneM, Math.cos(a) * 0.055, -0.04 + Math.sin(a) * 0.02, 0.12 + Math.sin(a) * 0.04, 0, 0, 0, 0.008, 0.008, 0.012, bird); }
  for (const w of bird.userData.wings) w.piv.rotation.z = w.sx * 0.05;
  g.userData = { bird, wings: bird.userData.wings, brows, crestMats, wheels };
  g.traverse(o => { if (o.isMesh) o.castShadow = true; });
  return g;
}
export const birds = [];
for (let i = 0; i < 7; i++) { const b = cockatiel(i % 2 === 0); scene.add(b); b.userData.p = { R: 3.5 + Math.random() * 5, w: 0.25 + Math.random() * 0.35, ph: Math.random() * 6.28, hy: 3 + Math.random() * 3.5, fz: -2 + Math.random() * 10, fl: 9 + Math.random() * 6, dir: Math.random() < 0.5 ? -1 : 1 }; birds.push(b); }

// ======================= DOLPHINS =======================
export function dolphin() {
  const g = new THREE.Group(), prof = [];
  for (let i = 0; i <= 18; i++) { const t = i / 18; prof.push(new THREE.Vector2(Math.max(0.001, Math.sin(Math.pow(t, 0.75) * Math.PI) * 0.32 * (1 - t * 0.35)), t * 2.4 - 1.2)); }
  const lg = new THREE.LatheGeometry(prof, 20); lg.rotateX(Math.PI / 2);
  const p = lg.attributes.position, col = [], top = C('#4f6475'), bel = C('#d9e2e8');
  for (let i = 0; i < p.count; i++) { const c = top.clone().lerp(bel, sstep(0.05, -0.2, p.getY(i))); col.push(c.r, c.g, c.b); }
  lg.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  const m = std(0xffffff, 0.3, { vertexColors: true, metalness: 0.1 }), fm = std(0x4a5f70, 0.4, { side: THREE.DoubleSide });
  g.add(new THREE.Mesh(lg, m));
  const fin = new THREE.Shape(); fin.moveTo(0, 0); fin.quadraticCurveTo(-0.1, 0.35, -0.38, 0.42); fin.quadraticCurveTo(-0.3, 0.15, -0.45, 0); fin.lineTo(0, 0);
  const dm = new THREE.Mesh(new THREE.ShapeGeometry(fin), fm); dm.rotation.y = Math.PI / 2; dm.position.set(0, 0.27, 0.1); g.add(dm);
  const fl = new THREE.Shape(); fl.moveTo(0, 0); fl.quadraticCurveTo(0.35, 0.1, 0.5, -0.2); fl.quadraticCurveTo(0.2, -0.05, 0, -0.08);
  const tail = new THREE.Group(); tail.position.set(0, 0, -1.18); g.add(tail);
  for (const sx of [-1, 1]) { const t = new THREE.Mesh(new THREE.ShapeGeometry(fl), fm); t.rotation.x = -Math.PI / 2; t.scale.x = sx; tail.add(t); const f2 = new THREE.Mesh(new THREE.ShapeGeometry(fl), fm); f2.rotation.set(-Math.PI / 2, 0, sx * 0.5); f2.scale.set(sx * 0.5, 0.5, 0.5); f2.position.set(sx * 0.2, -0.12, 1.63); tail.add(f2); }
  const beakM = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.07, 0.25, 10).rotateX(Math.PI / 2), m); beakM.position.z = 1.3; g.add(beakM);
  g.userData.tail = tail; return g;
}
export const dolphins = [];
for (let i = 0; i < 6; i++) { const d = dolphin(); d.visible = false; scene.add(d); d.userData.st = { s: 0, u: 0, t: 0, period: 3, inAir: false, pod: Math.floor(i / 3), k: i % 3, spd: 10 }; dolphins.push(d); }

// ======================= PARTICLES =======================
const dotTex = canvasTex(64, 64, g => { const gr = g.createRadialGradient(32, 32, 0, 32, 32, 30); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.4, 'rgba(255,255,255,.6)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); });
const parts = [];
export const starTex = canvasTex(128, 128, g => {
  const gr = g.createRadialGradient(64, 64, 0, 64, 64, 40); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.25, 'rgba(255,255,255,.5)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
  g.fillStyle = '#fff'; for (const [w, L] of [[7, 62], [4, 34]]) for (let k = 0; k < (L > 40 ? 4 : 4); k++) { g.save(); g.translate(64, 64); g.rotate(k * Math.PI / 2 + (L > 40 ? 0 : Math.PI / 4)); g.beginPath(); g.moveTo(0, -L); g.quadraticCurveTo(w * 0.4, -w, w, 0); g.lineTo(-w, 0); g.quadraticCurveTo(-w * 0.4, -w, 0, -L); g.fill(); g.restore(); }
});
export const petalTex = canvasTex(64, 64, g => { g.fillStyle = '#fff'; g.beginPath(); g.moveTo(32, 4); g.bezierCurveTo(60, 18, 54, 50, 32, 60); g.bezierCurveTo(10, 50, 4, 18, 32, 4); g.fill(); g.fillStyle = 'rgba(255,200,220,.8)'; g.beginPath(); g.ellipse(32, 44, 5, 12, 0, 0, 6.3); g.fill(); });
// particle density: every burst and trail is thinned evenly (an accumulator, so small bursts keep their shape) and the
// pool is capped, so the screen never fills with confetti; each kept particle is a touch bigger to keep the effect readable
// (halved for a calmer picture; the previous values were PART_K 0.38 / 0.5 and PART_MAX 90 / 140)
const PART_K = isMobile ? 0.2 : 0.26, PART_MAX = isMobile ? 45 : 70; let partAcc = 0;
export function emit(pos, vel, color, size, life, additive = true, grav = 9.8, star = false) {
  partAcc += PART_K; if (partAcc < 1) return; partAcc -= 1;
  size *= 1.12; life *= 0.85;
  let s = parts.find(p => !p.visible);
  if (!s) { if (parts.length >= PART_MAX) return; s = new THREE.Sprite(new THREE.SpriteMaterial({ map: dotTex, transparent: true, depthWrite: false, toneMapped: false })); scene.add(s); parts.push(s); }
  s.visible = true; s.material.color.set(color); s.material.blending = additive ? THREE.AdditiveBlending : THREE.NormalBlending;
  s.material.map = star === 'petal' ? petalTex : star ? starTex : dotTex; s.material.rotation = Math.random() * 6;
  s.position.copy(pos); s.userData = { v: vel.clone(), life, max: life, size, grav, spin: star ? (Math.random() - 0.5) * 8 : 0 }; s.scale.setScalar(size);
}
export function updateParts(dt) {
  for (const s of parts) { if (!s.visible) continue; const u = s.userData; u.life -= dt; if (u.life <= 0) { s.visible = false; continue; } u.v.y -= u.grav * dt; s.position.addScaledVector(u.v, dt); const k = u.life / u.max; s.material.opacity = k; s.material.rotation += u.spin * dt; s.scale.setScalar(u.size * (u.spin ? Math.sin(Math.PI * k) * 1.2 + 0.2 : 0.6 + 0.8 * (1 - k))); }
}

// ======================= ITEMS =======================
const milletGeo = (() => {
  const b = new Builder(), r = rng(99), seed = new THREE.SphereGeometry(1, 6, 5);
  b.geo(new THREE.CylinderGeometry(0.012, 0.02, 0.9, 5), mat4(0, -0.05, 0), C('#b89a5a'));
  for (let i = 0; i < 70; i++) { const t = i / 70, y = -0.25 + t * 0.75, rad = 0.07 * Math.sin(Math.PI * (0.15 + t * 0.85)) + 0.02, a = i * 2.4; b.geo(seed, mat4(Math.cos(a) * rad + Math.sin(t * 3) * 0.03, y, Math.sin(a) * rad, 0, 0.035 + r() * 0.012), C(r() < 0.5 ? '#e8c35a' : '#d4a840')); }
  return b.build();
})();
const milletMat = std(0xffffff, 0.5, { vertexColors: true, emissive: 0x6a4a00, emissiveIntensity: 0.35 });
const glowMat = new THREE.SpriteMaterial({ map: dotTex, color: 0xffe07a, transparent: true, opacity: 0.55, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false });
const twMat = new THREE.SpriteMaterial({ map: starTex, color: 0xfff4c0, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false });
export function makeMillet(noShadow) {
  const g = new THREE.Group(); const m = new THREE.Mesh(milletGeo, milletMat); m.castShadow = !noShadow; m.userData.keep = true; m.scale.setScalar(1.5); g.add(m);
  const s = new THREE.Sprite(glowMat); s.scale.setScalar(1.6); g.add(s);
  g.userData.tw = [0, 1, 2].map(k => { const t = new THREE.Sprite(twMat); t.position.set(Math.cos(k * 2.1) * 0.35, 0.1 + k * 0.25 - 0.25, Math.sin(k * 2.1) * 0.35); t.userData.ph = Math.random() * 6; g.add(t); return t; });
  return g;
}
export const padTex = canvasTex(256, 320, (g, w, h) => {
  g.fillStyle = 'rgba(255,140,20,.35)'; g.fillRect(0, 0, w, h);
  g.strokeStyle = '#fff3b0'; g.lineWidth = 10; g.strokeRect(5, 5, w - 10, h - 10);
  for (let i = 0; i < 3; i++) { const y = 40 + i * 100; const gr = g.createLinearGradient(0, y, 0, y + 80); gr.addColorStop(0, '#ffd23f'); gr.addColorStop(1, '#ff6a00'); g.fillStyle = gr; g.beginPath(); g.moveTo(30, y); g.lineTo(128, y + 70); g.lineTo(226, y); g.lineTo(226, y + 30); g.lineTo(128, y + 100); g.lineTo(30, y + 30); g.fill(); }
}, true);
padTex.wrapS = THREE.ClampToEdgeWrapping;
const padMat = new THREE.MeshBasicMaterial({ map: padTex, transparent: true, depthWrite: false, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -4 });
const padGeo = new THREE.PlaneGeometry(3.0, 4.0).rotateX(-Math.PI / 2);
export function makePad() { const m = new THREE.Mesh(padGeo, padMat); m.userData.keep = true; return m; }

// ======================= GLIDER (cockatiel-wing hang glider) =======================
const wingTex = canvasTex(512, 256, (g, w, h) => {
  const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#a9abb2'); gr.addColorStop(1, '#6f7178'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  g.fillStyle = '#ffd23f'; g.fillRect(0, 0, w, 26);
  g.fillStyle = '#f6f5ee'; for (const cx of [130, 382]) { g.beginPath(); g.ellipse(cx, 120, 70, 34, 0, 0, 6.3); g.fill(); }
  g.strokeStyle = 'rgba(40,40,48,.45)'; g.lineWidth = 3; for (let x = 8; x < w; x += 26) { g.beginPath(); g.moveTo(x, 30); g.lineTo(x + (x - w / 2) * 0.08, h); g.stroke(); }
  g.fillStyle = '#ff7a2a'; g.beginPath(); g.arc(w / 2, 70, 22, 0, 6.3); g.fill();
});
export function makeGlider() {
  const g = new THREE.Group(), wing = new THREE.Group(); g.add(wing);
  const sh = new THREE.Shape(), SPAN = 3.8; sh.moveTo(-SPAN, -0.6);
  sh.quadraticCurveTo(-SPAN * 0.6, 1.3, 0, 1.5); sh.quadraticCurveTo(SPAN * 0.6, 1.3, SPAN, -0.6);
  for (let i = 0; i < 10; i++) { const x = SPAN - i * SPAN * 0.2; sh.quadraticCurveTo(x - SPAN * 0.1, -1.25 + Math.abs(x) * 0.08, x - SPAN * 0.2, -0.6 - (i % 2 ? 0 : 0.0)); }
  const geo = new THREE.ShapeGeometry(sh, 16); const p = geo.attributes.position, uv = geo.attributes.uv;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i); uv.setXY(i, (x + SPAN) / (2 * SPAN), (y + 1.3) / 2.8); p.setZ(i, -0.06 * x * x); }
  geo.rotateX(Math.PI / 2); geo.computeVertexNormals();
  const wm = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: wingTex, side: THREE.DoubleSide, roughness: 0.7 })); wm.castShadow = true; wing.add(wm);
  const bar = std(0xffd23f, 0.4, { metalness: 0.4 });
  add(new THREE.CylinderGeometry(0.05, 0.05, 2.9, 6), bar, 0, -0.05, -0.1, Math.PI / 2, 0, 0, 1, 1, 1, wing);
  for (const [x, z] of [[-1, 1], [1, 1], [-1, -1], [1, -1]]) add(new THREE.CylinderGeometry(0.035, 0.035, 1.7, 5), bar, x * 0.6, -0.8, z * 0.5, z * 0.25, 0, -x * 0.35, 1, 1, 1, g);
  wing.scale.setScalar(1.25); wing.rotation.x = -0.1;
  g.position.set(0, 3.0, -0.2); g.scale.setScalar(0.001); g.visible = false; g.userData.wing = wing;
  return g;
}

// ======================= TURBO JUMP RAMP =======================
export const rampTex = canvasTex(256, 256, (g, w, h) => {
  const gr = g.createLinearGradient(0, 0, w, 0); gr.addColorStop(0, '#1d5cff'); gr.addColorStop(0.5, '#3fa9ff'); gr.addColorStop(1, '#1d5cff');
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
  g.fillStyle = '#ffe14d'; g.strokeStyle = '#ff8a00'; g.lineWidth = 6;
  for (const y0 of [24, 152]) { g.beginPath(); g.moveTo(40, y0 + 80); g.lineTo(128, y0); g.lineTo(216, y0 + 80); g.lineTo(216, y0 + 112); g.lineTo(128, y0 + 40); g.lineTo(40, y0 + 112); g.closePath(); g.fill(); g.stroke(); }
  g.fillStyle = '#fff'; g.fillRect(0, 0, 14, h); g.fillRect(w - 14, 0, 14, h);
});
rampTex.wrapT = THREE.RepeatWrapping; rampTex.repeat.set(1, 2);
const rampMat = new THREE.MeshStandardMaterial({ map: rampTex, emissiveMap: rampTex, emissive: 0xffffff, emissiveIntensity: 0.35, roughness: 0.35, metalness: 0.1 });
const rampSideM = new THREE.MeshStandardMaterial({ color: 0xff3b5c, roughness: 0.4, metalness: 0.2, side: THREE.DoubleSide });
export const RAMP = { L: 8, H: 1.35, W: 20.6 };
const rampGeos = {};
const rampGeoFor = (W, L, H) => rampGeos[W + ',' + L + ',' + H] ||= (() => {
  const x0 = -W / 2, x1 = W / 2;
  const g = new THREE.BufferGeometry();
  // top slope (textured), back wall, two sides
  const P = [x0, 0, 0, x1, 0, 0, x1, H, L, x0, H, L, /* back */ x0, H, L, x1, H, L, x1, 0, L, x0, 0, L, /* sides */ x0, 0, 0, x0, H, L, x0, 0, L, x1, 0, 0, x1, 0, L, x1, H, L];
  const U = [0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 0.05, 0, 0.05, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
  g.setIndex([0, 2, 1, 0, 3, 2, 4, 5, 6, 4, 6, 7, 8, 9, 10, 11, 12, 13]); g.addGroup(0, 6, 0); g.addGroup(6, 12, 1); g.computeVertexNormals(); return g;
})();
// glide ramp: sky-blue with white wing chevrons
export const glideTex = canvasTex(256, 256, (g, w, h) => {
  const gr = g.createLinearGradient(0, 0, w, 0); gr.addColorStop(0, '#00a2ff'); gr.addColorStop(0.5, '#5fe1ff'); gr.addColorStop(1, '#00a2ff'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  g.fillStyle = '#ffffff'; g.strokeStyle = '#0060c0'; g.lineWidth = 5;
  for (const y0 of [30, 158]) { g.beginPath(); g.moveTo(128, y0); g.quadraticCurveTo(190, y0 + 20, 236, y0 + 70); g.lineTo(200, y0 + 78); g.quadraticCurveTo(165, y0 + 50, 128, y0 + 44); g.quadraticCurveTo(91, y0 + 50, 56, y0 + 78); g.lineTo(20, y0 + 70); g.quadraticCurveTo(66, y0 + 20, 128, y0); g.fill(); g.stroke(); }
  g.fillStyle = '#ffe14d'; g.fillRect(0, 0, 14, h); g.fillRect(w - 14, 0, 14, h);
});
glideTex.wrapT = THREE.RepeatWrapping; glideTex.repeat.set(1, 2);
const glideMat = new THREE.MeshStandardMaterial({ map: glideTex, emissiveMap: glideTex, emissive: 0xffffff, emissiveIntensity: 0.4, roughness: 0.3 });
const glideSide = new THREE.MeshStandardMaterial({ color: 0xffd23f, roughness: 0.4, side: THREE.DoubleSide });
const glidePostGeo = new THREE.CylinderGeometry(0.28, 0.34, 8.4, 10), glidePostMat = new THREE.MeshStandardMaterial({ color: 0x2fb8ff, roughness: 0.4 });
const glideBanTex = canvasTex(1024, 128, (g, w, h) => {
  const gr = g.createLinearGradient(0, 0, w, 0); gr.addColorStop(0, '#1fa2ff'); gr.addColorStop(0.5, '#5fe1ff'); gr.addColorStop(1, '#1fa2ff'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  g.font = '900 92px Nunito, Arial Black, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineWidth = 10; g.strokeStyle = '#0b4a7a'; g.strokeText('🪂 PLANATA 🪂', w / 2, h / 2 + 4); g.fillStyle = '#fff'; g.fillText('🪂 PLANATA 🪂', w / 2, h / 2 + 4);
});
const glideBanMat = new THREE.MeshBasicMaterial({ map: glideBanTex, side: THREE.DoubleSide, toneMapped: false });
export function makeRamp(W = RAMP.W, L = RAMP.L, H = RAMP.H, glide = false) {
  const rampSide = glide ? glideSide : rampSideM;
  const g = new THREE.Group(), m = new THREE.Mesh(rampGeoFor(W, L, H), [glide ? glideMat : rampMat, rampSide]); m.userData.keep = true; m.castShadow = true; m.receiveShadow = true; g.add(m);
  // red and white side rails and two flags at the lip
  const rail = new THREE.Mesh(new THREE.BoxGeometry(0.25, 0.25, L * 1.03), rampSide); rail.userData.keep = false;
  for (const sx of [-1, 1]) { const r = rail.clone(); r.position.set(sx * W / 2, H / 2 + 0.12, L / 2); r.rotation.x = -Math.atan2(H, L); g.add(r);
    const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 2.2, 6), std(0xffffff, 0.4)); pole.position.set(sx * (W / 2 + 0.2), H + 1.1, L); g.add(pole);
    const flag = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.55), new THREE.MeshStandardMaterial({ color: 0xffe14d, side: THREE.DoubleSide, emissive: 0x553300 })); flag.position.set(sx * (W / 2 + 0.2) - sx * 0.45, H + 1.95, L); g.add(flag); }
  if (glide) { // a big arch with a "PLANATA" banner, visible from far away
    for (const sx of [-1, 1]) { const post = new THREE.Mesh(glidePostGeo, glidePostMat); post.position.set(sx * (W / 2 + 0.6), 4.2, -6); post.castShadow = true; g.add(post); }
    const ban = new THREE.Mesh(new THREE.PlaneGeometry(W + 1.2, 2.4), glideBanMat); ban.position.set(0, 8.2, -6); ban.rotation.y = Math.PI; g.add(ban);
  }
  return g;
}

// ======================= ITEM BOX =======================
const boxTex = canvasTex(256, 256, (g, w, h) => {
  const gr = g.createLinearGradient(0, 0, w, h); ['#ff4d6d', '#ffb13b', '#ffe14d', '#5ee07a', '#4db8ff', '#b46bff'].forEach((c, i, a) => gr.addColorStop(i / (a.length - 1), c));
  g.fillStyle = 'rgba(255,255,255,0.28)'; g.fillRect(0, 0, w, h);
  g.lineWidth = 26; g.strokeStyle = gr; g.beginPath(); g.roundRect(14, 14, w - 28, h - 28, 34); g.stroke();
  g.lineWidth = 6; g.strokeStyle = 'rgba(255,255,255,.9)'; g.beginPath(); g.roundRect(30, 30, w - 60, h - 60, 22); g.stroke();
  g.font = '900 170px Nunito, Arial Black, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.lineWidth = 14; g.strokeStyle = 'rgba(40,20,90,.55)'; g.strokeText('?', w / 2, h / 2 + 10); g.fillStyle = '#fff'; g.fillText('?', w / 2, h / 2 + 10);
});
export const boxMat = new THREE.MeshStandardMaterial({ map: boxTex, emissiveMap: boxTex, emissive: 0xffffff, emissiveIntensity: 0.55, transparent: true, opacity: 0.9, roughness: 0.15, metalness: 0.1, side: THREE.DoubleSide, depthWrite: false });
const boxGeo = new THREE.BoxGeometry(1.15, 1.15, 1.15);
const boxGlow = new THREE.SpriteMaterial({ map: dotTex, color: 0xfff0ff, transparent: true, opacity: 0.6, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false });
export function makeBox() { const g = new THREE.Group(); const m = new THREE.Mesh(boxGeo, boxMat); m.userData.keep = true; m.renderOrder = 3; g.add(m); const s = new THREE.Sprite(boxGlow); s.scale.setScalar(1.5); g.add(s); g.userData.cube = m; return g; }

// ======================= GOAL: cockatiel nest + finish arch =======================
export function makeGoal() {
  const g = new THREE.Group();
  const wood = std(0x8a5a32, 0.85), bamboo = std(0xc9a55a, 0.6);
  for (const x of [-12.3, 12.3]) {
    add(new THREE.CylinderGeometry(0.28, 0.34, 9, 14), bamboo, x, 2.5, 0, 0, 0, 0, 1, 1, 1, g);
    for (let k = 0; k < 6; k++) add(new THREE.TorusGeometry(0.31, 0.05, 6, 16), wood, x, -1 + k * 1.4, 0, Math.PI / 2, 0, 0, 1, 1, 1, g);
    for (let k = 0; k < 5; k++) { const a = k / 5 * 6.28; add(new THREE.ConeGeometry(0.5, 2.2, 4), std(0x3f9a3a, 0.7, { side: THREE.DoubleSide }), x + Math.cos(a) * 0.9, 7.2, Math.sin(a) * 0.9, Math.sin(a) * 1.2, 0, -Math.cos(a) * 1.2, 0.5, 1, 0.12, g); }
  }
  const banTex = canvasTex(1024, 192, (c, w, h) => {
    for (let x = 0; x < w; x += 32) for (let y = 0; y < h; y += 32) { c.fillStyle = ((x + y) / 32) % 2 ? '#111' : '#fff'; c.fillRect(x, y, 32, 32); }
    c.fillStyle = 'rgba(255,255,255,.92)'; c.beginPath(); c.roundRect(70, 26, w - 140, h - 52, 30); c.fill();
    c.font = '900 64px Nunito, Arial Black, sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#e0352b'; c.fillText('NIDO DELLE CALOPSITE', w / 2, h / 2 + 4, w - 180);
  });
  const ban = std(0xffffff, 0.6, { map: banTex, side: THREE.DoubleSide });
  const b1 = add(new THREE.PlaneGeometry(24.2, 2.3), ban, 0, 6.2, 0, 0, 0, 0, 1, 1, 1, g);
  const b2 = add(new THREE.PlaneGeometry(24.2, 2.3), ban, 0, 6.2, -0.02, 0, Math.PI, 0, 1, 1, 1, g);
  for (const b of [b1, b2]) b.castShadow = false;
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  return g;
}
// ---- the giant nest at the finish, with an enormous mother cockatiel brooding her eggs ----
// ---- cockatiels sculpted as one smooth, compact shape (kart-game style): a body and head blended into a single surface,
// coloured with soft gradients instead of being assembled from separate balls ----
const smin = (a, b, k) => { const h = Math.max(k - Math.abs(a - b), 0) / k; return Math.min(a, b) - h * h * k * 0.25; };
function sdE(px, py, pz, cx, cy, cz, rx, ry, rz) { const x = (px - cx) / rx, y = (py - cy) / ry, z = (pz - cz) / rz, k0 = Math.hypot(x, y, z), k1 = Math.hypot(x / rx, y / ry, z / rz); return k1 > 1e-9 ? k0 * (k0 - 1) / k1 : -Math.min(rx, ry, rz); }
// project a dense sphere onto the surface sdf = 0 along rays from a centre; normals from the sdf gradient
function blobGeo(sdf, cx, cy, cz, rmax, ws = 72, hs = 54) {
  const geo = new THREE.SphereGeometry(1, ws, hs), p = geo.attributes.position, nrm = geo.attributes.normal, e = 0.0015 * rmax;
  for (let i = 0; i < p.count; i++) {
    const dx = p.getX(i), dy = p.getY(i), dz = p.getZ(i); let lo = 0, hi = rmax;
    for (let k = 0; k < 22; k++) { const m = (lo + hi) / 2; if (sdf(cx + dx * m, cy + dy * m, cz + dz * m) < 0) lo = m; else hi = m; }
    const x = cx + dx * lo, y = cy + dy * lo, z = cz + dz * lo; p.setXYZ(i, x, y, z);
    const gx = sdf(x + e, y, z) - sdf(x - e, y, z), gy = sdf(x, y + e, z) - sdf(x, y - e, z), gz = sdf(x, y, z + e) - sdf(x, y, z - e), l = Math.hypot(gx, gy, gz) || 1; nrm.setXYZ(i, gx / l, gy / l, gz / l);
  }
  return geo;
}
function surfAt(sdf, c, d, rmax) { let lo = 0, hi = rmax; for (let k = 0; k < 24; k++) { const m = (lo + hi) / 2; if (sdf(c.x + d.x * m, c.y + d.y * m, c.z + d.z * m) < 0) lo = m; else hi = m; } return c.clone().addScaledVector(d, lo); }
function paintGeo(geo, fn) { const p = geo.attributes.position, cols = new Float32Array(p.count * 3), c = new THREE.Color(); for (let i = 0; i < p.count; i++) { fn(p.getX(i), p.getY(i), p.getZ(i), c); cols[i * 3] = c.r; cols[i * 3 + 1] = c.g; cols[i * 3 + 2] = c.b; } geo.setAttribute('color', new THREE.BufferAttribute(cols, 3)); return geo; }
const softMat = (r = 0.62) => new THREE.MeshPhysicalMaterial({ color: 0xffffff, vertexColors: true, roughness: r, sheen: 0.25, sheenRoughness: 0.6, sheenColor: new THREE.Color(0xffffff) });
// a smooth tapered leaf shape (wings, tail feathers): a squashed sphere pulled to a point along -y
function leafGeo(w, l, t, tip = 0.8, seg = 32) { const g = new THREE.SphereGeometry(1, seg, seg * 0.75 | 0), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i), k = 1 - tip * Math.pow(Math.max(0, -y), 1.6) - 0.15 * Math.max(0, y); p.setXYZ(i, p.getX(i) * w * k, y * l, p.getZ(i) * t * k); } g.computeVertexNormals(); return g; }
// smooth tapered strand for crest feathers and chick tufts
function strandGeo(pts, r0) { const cur = new THREE.CatmullRomCurve3(pts), tg = new THREE.TubeGeometry(cur, 20, r0, 7), pa = tg.attributes.position; for (let j = 0; j < pa.count; j++) { const seg = Math.floor(j / 8) / 20, c = cur.getPointAt(Math.min(1, seg)), sc = 1 - 0.85 * seg; pa.setXYZ(j, c.x + (pa.getX(j) - c.x) * sc, c.y + (pa.getY(j) - c.y) * sc, c.z + (pa.getZ(j) - c.z) * sc); } tg.computeVertexNormals(); return tg; }
const COCK_HEAD = new THREE.Vector3(0, 0.168, 0.052);
function cockSdf(x, y, z) {
  // lean the torso forward a little, like a perched bird
  const c = Math.cos(0.3), s = Math.sin(0.3), ty = y * c - z * s, tz = y * s + z * c;
  let d = sdE(x, ty, tz, 0, -0.012, -0.004, 0.1, 0.132, 0.1);
  d = smin(d, sdE(x, y, z, 0, -0.02, 0.03, 0.088, 0.1, 0.082), 0.05);                     // round chest
  d = smin(d, sdE(x, y, z, 0, 0.12, 0.028, 0.058, 0.06, 0.06), 0.06);                       // neck
  d = smin(d, sdE(x, y, z, COCK_HEAD.x, COCK_HEAD.y, COCK_HEAD.z, 0.064, 0.066, 0.068), 0.045); // head
  for (const sx of [-1, 1]) d = smin(d, sdE(x, y, z, sx * 0.034, 0.152, 0.083, 0.027, 0.026, 0.022), 0.02); // chubby cheeks
  return d;
}
let cockGeoBase = null; const cockGeoCache = new Map();
function cockGeo(o) {
  const key = JSON.stringify([o.feath, o.belly, o.crown, o.face, o.cheek]); if (cockGeoCache.has(key)) return cockGeoCache.get(key);
  if (!cockGeoBase) cockGeoBase = blobGeo(cockSdf, 0, 0.06, 0.03, 0.32, 96, 72);
  const g = cockGeoBase.clone(), F = new THREE.Color((o.feath || ['#909297'])[0]), B = new THREE.Color((o.belly || ['#a8a9ae'])[0]), CR = new THREE.Color(o.crown || '#9d9ea3'), FY = new THREE.Color(o.face || '#f6d84e'), CH = new THREE.Color('#f07a30'), tmp = new THREE.Color();
  paintGeo(g, (x, y, z, c) => {
    c.copy(F).lerp(B, sstep(0.0, 0.06, z) * sstep(0.1, 0.02, y) * 0.9);                       // lighter chest and belly
    c.multiplyScalar(0.82 + 0.18 * sstep(-0.14, 0.02, y));                                     // soft darkening underneath
    const hx = x - COCK_HEAD.x, hy = y - COCK_HEAD.y, hz = z - COCK_HEAD.z, inHead = sstep(0.09, 0.115, y);
    c.lerp(CR, inHead);
    const fk = sstep(-0.005, 0.035, hz - 0.25 * hy) * sstep(0.09, 0.115, y); c.lerp(FY, fk);     // yellow mask on face and forehead
    if (o.cheek !== false) for (const sx of [-1, 1]) { const dd = Math.hypot(x - sx * 0.05, y - 0.15, z - 0.08); c.lerp(CH, sstep(0.03, 0.017, dd)); }
  });
  cockGeoCache.set(key, g); return g;
}
const EYE_M = new THREE.MeshPhysicalMaterial({ color: 0x0b0706, roughness: 0.08, clearcoat: 1, clearcoatRoughness: 0.05 }), SHINE_M = new THREE.MeshBasicMaterial({ color: 0xffffff });
function eyeOn(parent, pos, nrm, r) {
  const e = new THREE.Mesh(SPH, EYE_M); e.position.copy(pos).addScaledVector(nrm, -r * 0.35); e.scale.set(r, r * 1.1, r * 0.75); e.lookAt(e.position.clone().add(nrm)); parent.add(e);
  const s = new THREE.Mesh(SPH, SHINE_M); s.position.set(-0.32, 0.38, 0.7); s.scale.setScalar(0.26); e.add(s); return e;
}
export function plumpCockatiel(o = {}) {
  const g = new THREE.Group();
  const body = new THREE.Mesh(cockGeo(o), softMat()); body.castShadow = body.receiveShadow = true; g.add(body);
  const head = new THREE.Group(); head.position.copy(COCK_HEAD); g.add(head);
  // the head group holds the face details; the head shape itself is part of the body so there are no seams
  const eyes = [];
  for (const sx of [-1, 1]) { const d = new THREE.Vector3(sx * Math.sin(0.95), 0.18, Math.cos(0.95)).normalize(), p = surfAt(cockSdf, COCK_HEAD, d, 0.2), n = p.clone().sub(COCK_HEAD).normalize(); eyes.push(eyeOn(head, p.sub(COCK_HEAD), n, 0.0125)); }
  // small rounded beak, curving down to a soft hook
  const bp = surfAt(cockSdf, COCK_HEAD, new THREE.Vector3(0, -0.2, 1).normalize(), 0.2).sub(COCK_HEAD), beakM = new THREE.MeshPhysicalMaterial({ color: o.beak ?? 0xb4a6a2, roughness: 0.35, clearcoat: 0.6 });
  const upper = new THREE.Mesh(strandGeo([V3(0, 0.004, -0.004), V3(0, 0.002, 0.012), V3(0, -0.01, 0.022), V3(0, -0.024, 0.02)], 0.0175), beakM); upper.position.copy(bp).add(V3(0, 0.002, -0.006)); upper.scale.set(1.0, 0.82, 0.82); head.add(upper);
  const lower = new THREE.Mesh(SPH, beakM); lower.position.copy(bp).add(V3(0, -0.012, -0.004)); lower.scale.set(0.009, 0.006, 0.008); head.add(lower);
  // the crest: a few long, clean, curving feathers, yellow fading to grey at the tips
  const crA = new THREE.Color(o.crestA ?? 0xf3d54e), crB = new THREE.Color(o.crestB ?? 0xbdb68e);
  const crest = new THREE.Group(); crest.position.set(0, 0.045, 0.045); head.add(crest);
  const crestM = new THREE.MeshStandardMaterial({ color: 0xffffff, vertexColors: true, roughness: 0.55 });
  for (let i = 0; i < 7; i++) {
    const t = i / 6 - 0.5, dx = t * 0.03, L = 1 - Math.abs(t) * 0.5, bk = i % 2 ? 0.012 : 0;
    const geo = strandGeo([V3(dx * 0.4, 0.015, 0.02 - bk), V3(dx * 0.8, 0.09 * L, 0.03 - bk), V3(dx, 0.16 * L, 0.0 - bk), V3(dx * 1.1, 0.19 * L, -0.045 * L - bk), V3(dx * 1.1, 0.18 * L, -0.07 * L - bk)], 0.0075);
    paintGeo(geo, (x, y, z, c) => c.copy(crA).lerp(crB, sstep(0.09, 0.18, y))); geo.translate(0, -0.045, -0.045);
    const m = new THREE.Mesh(geo, crestM); m.castShadow = true; crest.add(m);
  }
  // smooth folded wings with the white shoulder patch and darker flight-feather tips
  const W0 = new THREE.Color((o.wing || ['#7c7e86'])[0]), PR = new THREE.Color(o.prim ?? 0x55575f), WH = new THREE.Color(0xf4f2ec);
  const wingGeo = paintGeo(leafGeo(0.03, 0.125, 0.07, 0.85), (x, y, z, c) => { c.copy(W0).lerp(PR, sstep(-0.02, -0.1, y)); const pk = sstep(0.0, 0.025, y) * sstep(0.085, 0.055, y) * sstep(-0.035, 0.0, z) * sstep(0.008, 0.016, Math.abs(x)); c.lerp(WH, pk * 0.95); });
  const wings = [];
  for (const sx of [-1, 1]) {
    const piv = new THREE.Group(); piv.position.set(sx * 0.08, 0.085, 0.012); g.add(piv);
    const w = new THREE.Mesh(wingGeo, softMat(0.55)); w.position.set(sx * 0.006, -0.075, -0.045); w.rotation.set(0.6, sx * 0.08, sx * -0.04); w.castShadow = true; piv.add(w);
    wings.push({ piv, sx });
  }
  // long, smooth, tapered tail
  const tailGeo = paintGeo(leafGeo(0.028, 0.15, 0.007, 0.85), (x, y, z, c) => c.copy(new THREE.Color(o.tail ?? 0x5d5f67)).multiplyScalar(0.85 + 0.15 * sstep(-0.1, 0.1, y)));
  for (let k = -1; k <= 1; k++) { const t = new THREE.Mesh(tailGeo, softMat(0.55)); t.position.set(k * 0.014, -0.13, -0.11 + Math.abs(k) * 0.01); t.rotation.set(1.0, k * 0.15, 0); t.scale.y = 1 - Math.abs(k) * 0.15; t.castShadow = true; g.add(t); }
  g.userData = { wings, head, crest, eyes };
  return g;
}
const CHICK_HEAD = new THREE.Vector3(0, 0.7, 0.06);
function chickSdf(x, y, z) {
  let d = sdE(x, y, z, 0, 0.32, 0, 0.33, 0.31, 0.35);
  d = smin(d, sdE(x, y, z, 0, CHICK_HEAD.y, CHICK_HEAD.z, 0.255, 0.245, 0.255), 0.14);
  for (const sx of [-1, 1]) d = smin(d, sdE(x, y, z, sx * 0.12, 0.66, 0.2, 0.09, 0.08, 0.07), 0.06);
  return d;
}
let chickGeoC = null;
export function chick() {
  // a fluffy cockatiel chick: one round, soft shape, pale yellow down with a warm pinkish tummy, big glossy eyes
  const g = new THREE.Group();
  if (!chickGeoC) { chickGeoC = blobGeo(chickSdf, 0, 0.45, 0.03, 0.8, 72, 54); const Y = new THREE.Color('#f9e48c'), Yd = new THREE.Color('#efcf6a'), P = new THREE.Color('#f6c9b0');
    paintGeo(chickGeoC, (x, y, z, c) => { c.copy(Yd).lerp(Y, sstep(0.05, 0.5, y)); c.lerp(P, sstep(0.05, 0.25, z) * sstep(0.55, 0.3, y) * 0.8); }); }
  const body = new THREE.Mesh(chickGeoC, softMat(0.75)); body.castShadow = true; body.receiveShadow = true; g.add(body);
  const pinkM = std(0xf0a894, 0.55), wingGeo = paintGeo(leafGeo(0.06, 0.15, 0.11, 0.5, 20), (x, y, z, c) => c.set('#f3d878'));
  for (const sx of [-1, 1]) { const w = new THREE.Mesh(wingGeo, softMat(0.75)); w.position.set(sx * 0.31, 0.37, -0.03); w.rotation.set(0.3, 0, sx * 0.5); w.userData.wing = sx; w.castShadow = true; g.add(w);
    for (let t = 0; t < 3; t++) add(new THREE.CylinderGeometry(0.02, 0.013, 0.11, 8), pinkM, sx * 0.12 + (t - 1) * 0.035 * sx, 0.03, 0.08 + (t === 1 ? 0.04 : 0), 1.3, (t - 1) * 0.5, 0, 1, 1, 1, g);
    add(new THREE.CylinderGeometry(0.032, 0.032, 0.1, 8), pinkM, sx * 0.12, 0.08, 0.02, 0, 0, 0, 1, 1, 1, g); }
  const head = new THREE.Group(); head.position.copy(CHICK_HEAD); g.add(head);
  for (const sx of [-1, 1]) { const d = new THREE.Vector3(sx * 0.62, 0.22, 0.75).normalize(), p = surfAt(chickSdf, CHICK_HEAD, d, 0.6), n = p.clone().sub(CHICK_HEAD).normalize(); eyeOn(head, p.sub(CHICK_HEAD), n, 0.055); }
  const beakM = new THREE.MeshPhysicalMaterial({ color: 0xe9c6b4, roughness: 0.35, clearcoat: 0.5 }), bp = surfAt(chickSdf, CHICK_HEAD, new THREE.Vector3(0, -0.25, 1).normalize(), 0.6).sub(CHICK_HEAD);
  const up = new THREE.Mesh(strandGeo([V3(0, 0.01, -0.02), V3(0, 0.005, 0.04), V3(0, -0.03, 0.075), V3(0, -0.07, 0.07)], 0.05), beakM); up.position.copy(bp); up.scale.set(1.2, 1, 1); head.add(up);
  // soft tuft of down on top: the first hint of a crest
  const tuftM = new THREE.MeshStandardMaterial({ color: 0xfbe794, roughness: 0.8 });
  for (let k = 0; k < 5; k++) { const t = k / 4 - 0.5, m = new THREE.Mesh(strandGeo([V3(t * 0.06, 0, 0), V3(t * 0.08, 0.07, 0.01), V3(t * 0.12, 0.13, -0.03), V3(t * 0.14, 0.15, -0.08)], 0.025), tuftM); m.position.set(0, 0.2, 0.0); head.add(m); }
  g.userData.head = head; g.userData.wings = g.children.filter(o => o.userData.wing); return g;
}
// ---- rival karts: a rounded racing kart with a plump cockatiel driver of a given colour variety ----
const BIRD_VARIETIES = {
  lutino: { feath: ['#f6efd8', '#fffaf0', '#e2d8bc'], belly: ['#fbf5e4', '#fffdf6', '#e9e0c8'], wing: ['#f1e8cc', '#fff8e6', '#dbcfae'], crown: '#f3eccf', face: '#ffe14a', crestA: 0xf7dc4a, crestB: 0xf3e6a0, prim: 0xe9dcb4, tail: 0xeee3c2 },
  pearl: { feath: ['#9c8670', '#efe0bf', '#76624c'], belly: ['#c9b48f', '#f3e6c8', '#a8916c'], wing: ['#8e7862', '#f0deb8', '#6a5844'], crown: '#a08a72', face: '#ffe066', crestA: 0xf0cf52, crestB: 0xb8a67a, prim: 0x6e5c48, tail: 0x8a745e },
  white: { crown: '#9a9ca2', face: '#f7f7f4', cheek: false, crestA: 0xe8e8e6, crestB: 0xbfc0c4 },
};
// rare cockatiel colours hatched from the magic egg in the flying challenge (a collection to complete)
export const RARE_BIRDS = [
  { id: 'lutino', name: 'Lutino', o: BIRD_VARIETIES.lutino },
  { id: 'perla', name: 'Perla', o: BIRD_VARIETIES.pearl },
  { id: 'faccia', name: 'Faccia Bianca', o: BIRD_VARIETIES.white },
  { id: 'cannella', name: 'Cannella', o: { feath: ['#9a7b5e', '#b8977a', '#7d6049'], belly: ['#ad8f74', '#c8ab90', '#917258'], wing: ['#8a6c52', '#a88a6e', '#6e533e'], crown: '#a6876a', crestA: 0xf2cf4a, crestB: 0xa8906e, prim: 0x6e543f, tail: 0x86684f } },
  { id: 'arlecchino', name: 'Arlecchino', o: { feath: ['#f4efe2', '#8b8c90', '#fbf8ef'], belly: ['#fbf7ea', '#a3a4a8', '#efe8d6'], wing: ['#7f8189', '#f5f0e2', '#62646b'], crestA: 0xf7dc4a, crestB: 0xe6e2d2, prim: 0xece6d4, tail: 0x8b8c90 } },
  { id: 'pastello', name: 'Faccia Pastello', o: { face: '#ffd9a0', crown: '#b4b2a6', crestA: 0xf6d9a8, crestB: 0xbab7aa, cheek: '#ffb48a' } },
];
export function makeBot(kartCol, variety) {
  const g = new THREE.Group(), k = new THREE.Group(); g.add(k);
  const paintB = new THREE.MeshPhysicalMaterial({ color: kartCol, metalness: 0.35, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.05 });
  const dark = std(0x1d1f24, 0.5), tyre = std(0x16161a, 0.9), rimM = std(0xd8dce2, 0.3, { metalness: 1 });
  const sh = new THREE.Shape(); sh.moveTo(1.9, 0.3); sh.quadraticCurveTo(2.05, 0.62, 1.4, 0.72); sh.lineTo(0.5, 0.78); sh.quadraticCurveTo(0, 1.1, -0.7, 0.82); sh.lineTo(-1.7, 0.9); sh.quadraticCurveTo(-1.95, 0.6, -1.85, 0.3); sh.lineTo(1.9, 0.3);
  const bg = new THREE.ExtrudeGeometry(sh, { depth: 1.3, bevelEnabled: true, bevelThickness: 0.18, bevelSize: 0.16, bevelSegments: 4, curveSegments: 10 }); bg.rotateY(-Math.PI / 2); bg.translate(0.65, 0, 0);
  add(bg, paintB, 0, 0, 0, 0, 0, 0, 1, 1, 1, k);
  add(new THREE.BoxGeometry(1.0, 0.1, 1.1), dark, 0, 0.84, -0.35, 0, 0, 0, 1, 1, 1, k); // seat well
  add(new THREE.BoxGeometry(1.9, 0.08, 0.42), dark, 0, 1.28, -1.75, 0.1, 0, 0, 1, 1, 1, k); // wing
  for (const x of [-0.7, 0.7]) add(new THREE.BoxGeometry(0.06, 0.42, 0.12), dark, x, 1.05, -1.7, 0, 0, 0, 1, 1, 1, k);
  add(new THREE.BoxGeometry(1.95, 0.06, 0.4), dark, 0, 0.28, 2.05, 0, 0, 0, 1, 1, 1, k); // front bumper
  const wheels = [];
  for (const x of [-0.98, 0.98]) for (const z of [-1.2, 1.25]) { const w = new THREE.Group(); w.position.set(x, 0.42, z); k.add(w); add(new THREE.CylinderGeometry(0.42, 0.42, 0.36, 18), tyre, 0, 0, 0, 0, 0, Math.PI / 2, 1, 1, 1, w); add(new THREE.CylinderGeometry(0.22, 0.22, 0.38, 12), rimM, 0, 0, 0, 0, 0, Math.PI / 2, 1, 1, 1, w); wheels.push(w); }
  const bird = plumpCockatiel(BIRD_VARIETIES[variety] || {}); bird.scale.setScalar(5.2); bird.position.set(0, 1.55, -0.3); g.add(bird);
  // only the big shapes cast shadows: keeps the frame rate up with several racers on screen
  g.traverse(o => { if (o.isMesh) { o.castShadow = false; o.receiveShadow = false; } }); k.children[0].castShadow = true; bird.children[0].castShadow = true;
  g.userData = { bird, wings: bird.userData.wings, wheels, head: bird.userData.head, crest: bird.userData.crest, eyes: bird.userData.eyes };
  return g;
}
export function makeNest() {
  const g = new THREE.Group(), B = new Builder(), r = rng(9), tg = new THREE.CylinderGeometry(0.09, 0.09, 1, 5), m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler();
  const cols = ['#a47a46', '#7d5630', '#bb9258', '#6a4a2a'].map(C);
  for (let i = 0; i < 520; i++) {
    const a = r() * Math.PI * 2, h = r(), rad = 2.6 + 1.4 * Math.sin(Math.PI * h) + r() * 0.3, y = 0.2 + h * 2.4;
    e.set((r() - 0.5) * 0.7, -a + (r() - 0.5) * 0.6, Math.PI / 2 + (r() - 0.5) * 0.6); q.setFromEuler(e);
    m.compose(V3(Math.cos(a) * rad, y, Math.sin(a) * rad), q, V3(1, 1.6 + r() * 1.6, 1)); B.geo(tg, m, cols[i % 4]);
  }
  for (let i = 0; i < 60; i++) { const a = r() * 6.28, rr = r() * 2.6; e.set(Math.PI / 2, r() * 6, 0); q.setFromEuler(e); m.compose(V3(Math.cos(a) * rr, 1.9 + r() * 0.2, Math.sin(a) * rr), q, V3(1, 1.5, 1)); B.geo(tg, m, cols[(i + 1) % 4]); }
  const nm = new THREE.Mesh(B.build(), std(0xffffff, 0.95, { vertexColors: true })); nm.castShadow = nm.receiveShadow = true; g.add(nm);
  add(new THREE.CylinderGeometry(2.9, 2.2, 0.6, 24), std(0x9a7444, 1), 0, 1.9, 0, 0, 0, 0, 1, 1, 1, g);
  // eggs (each with two shell halves and a chick waiting inside)
  const shell = std(0xfbf5e6, 0.45), eggs = [];
  for (let k = 0; k < 4; k++) {
    const a = k, eg = new THREE.Group(); eg.position.set(-0.75 - (k % 2) * 0.25, 1.95, (k - 1.5) * 0.85); eg.rotation.y = (k - 1.5) * 0.3; g.add(eg);
    const bot = add(new THREE.SphereGeometry(0.5, 20, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), shell, 0, 0.5, 0, 0, 0, 0, 1, 1.3, 1, eg);
    const top = add(new THREE.SphereGeometry(0.5, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), shell, 0, 0.5, 0, 0, 0, 0, 1, 1.3, 1, eg);
    bot.material = shell.clone(); bot.material.side = THREE.DoubleSide; top.material = bot.material; bot.scale.multiplyScalar(0.82); top.scale.multiplyScalar(0.82); bot.position.y = top.position.y = 0.41;
    // a jagged crack line that appears just before hatching
    const crack = add(new THREE.TorusGeometry(0.41, 0.012, 4, 24), std(0x9a8a70, 0.9), 0, 0.41, 0, Math.PI / 2, 0, 0, 1.03, 1.03, 1.03, eg); crack.visible = false;
    const pa = crack.geometry.attributes.position; for (let i = 0; i < pa.count; i++) pa.setZ(i, pa.getZ(i) + 0.04 * Math.sin(Math.atan2(pa.getY(i), pa.getX(i)) * 9)); crack.userData.k = 1;
    const c = chick(); c.scale.setScalar(0.001); c.rotation.y = -Math.PI / 2; eg.add(c);
    eggs.push({ eg, top, bot, chick: c, a, crack });
  }
  // the mother: a cockatiel nine times the size of the little ones
  const pivot = new THREE.Group(); pivot.position.set(0, 2.0, 0); g.add(pivot);
  const mom = plumpCockatiel(); mom.scale.setScalar(10); mom.position.set(0, 1.25, 0); mom.rotation.y = -Math.PI / 2; pivot.add(mom);
  for (const w of mom.userData.wings) w.piv.rotation.z = w.sx * 0.08;
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  g.userData = { pivot, mom, eggs };
  return g;
}
export const extraBirds = [];
for (let i = 0; i < 6; i++) { const b = cockatiel(i % 2 === 1); b.visible = false; scene.add(b); b.userData.p = { R: 2 + Math.random() * 2, w: 0.6 + Math.random() * 0.5, ph: Math.random() * 6.28, hy: 2 + Math.random() * 1.5, fz: -1 + Math.random() * 3, fl: 12 + Math.random() * 5, dir: Math.random() < 0.5 ? -1 : 1 }; b.userData.extra = true; extraBirds.push(b); }

// ======================= DRAW-CALL BAKING =======================
// Characters, karts and costumes are modelled from many small parts; on a phone every part is a separate draw call
// (twice, with shadows). bake() merges, inside each group, the plain still parts that share a material into one mesh.
// Anything animated or referenced (it has userData, children, or is listed in refs/userData) stays as it is.
function refsOf(root, extra) {
  const keep = new Set();
  const scan = (v, d) => { if (!v || d > 4) return; if (v.isObject3D) { keep.add(v); return; } if (Array.isArray(v)) { for (const x of v) scan(x, d + 1); return; } if (typeof v === 'object') for (const k in v) scan(v[k], d + 1); };
  root.traverse(o => { if (!plainUD(o)) scan(o.userData, 0); });
  if (extra) for (const v of [].concat(extra)) { if (v && v.isObject3D) keep.add(v); else scan(v, 0); }
  return keep;
}
function flatGeo(m) {
  let g = m.geometry.index ? m.geometry.toNonIndexed() : m.geometry.clone();
  for (const k of Object.keys(g.attributes)) if (!['position', 'normal', 'uv', 'color'].includes(k)) g.deleteAttribute(k);
  m.updateMatrix(); g.applyMatrix4(m.matrix);
  if (m.matrix.determinant() < 0) { // mirrored parts: flip the triangle winding back
    for (const a of Object.values(g.attributes)) { const n = a.itemSize, arr = a.array; for (let i = 0; i < a.count; i += 3) for (let j = 0; j < n; j++) { const t = arr[(i + 1) * n + j]; arr[(i + 1) * n + j] = arr[(i + 2) * n + j]; arr[(i + 2) * n + j] = t; } }
  }
  return g;
}
function mergeList(geos) {
  const keys = ['position', 'normal', 'uv', 'color'].filter(k => geos.every(g => g.attributes[k]));
  if (!keys.includes('position') || !keys.includes('normal')) return null;
  const out = new THREE.BufferGeometry();
  for (const k of keys) { const n = geos[0].attributes[k].itemSize; let len = 0; for (const g of geos) len += g.attributes[k].count * n;
    const arr = new Float32Array(len); let o = 0; for (const g of geos) { arr.set(g.attributes[k].array, o); o += g.attributes[k].count * n; } out.setAttribute(k, new THREE.BufferAttribute(arr, n)); }
  out.computeBoundingSphere(); return out;
}
function plainUD(o) { if (!o.userData) return true; for (const k in o.userData) if (k !== 'keep') return false; return true; }
export function bake(root, extra, dispose = false) {
  const keep = refsOf(root, extra); let saved = 0;
  const groups = []; root.traverse(o => { if (o.children.length) groups.push(o); });
  for (const par of groups) {
    const by = new Map();
    for (const c of par.children) {
      if (!c.isMesh || c.isSkinnedMesh || c.isInstancedMesh || keep.has(c) || c.children.length || !c.visible || Array.isArray(c.material) || !plainUD(c) || c.morphTargetInfluences || c.renderOrder) continue;
      const k = c.material.uuid + (c.castShadow ? 's' : '') + (c.receiveShadow ? 'r' : '') + (c.geometry.attributes.uv ? 'u' : '') + (c.geometry.attributes.color ? 'c' : '');
      if (!by.has(k)) by.set(k, []); by.get(k).push(c);
    }
    for (const list of by.values()) {
      if (list.length < 2) continue;
      const geo = mergeList(list.map(flatGeo)); if (!geo) continue;
      const m = new THREE.Mesh(geo, list[0].material); m.castShadow = list[0].castShadow; m.receiveShadow = list[0].receiveShadow;
      for (const c of list) { par.remove(c); if (dispose && !c.userData.keep) c.geometry.dispose(); } par.add(m); saved += list.length - 1;
    }
  }
  return saved;
}

// ======================= COSPLAY COSTUMES (for her, chosen in the garage) =======================
// Original, playful costumes (no existing characters), always fully covered: a printed dress texture, a sleeve colour,
// a few sculpted body pieces and a head piece. 'calopsita' is her own cockatiel costume (the default).
const star5 = (r) => { const s = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * 0.42 : r; i ? s.lineTo(Math.cos(a) * q, Math.sin(a) * q) : s.moveTo(Math.cos(a) * q, Math.sin(a) * q); } return s; };
const gStar = (g, x, y, r) => { g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * 0.45 : r; g.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } g.fill(); };
const flower = (g, x, y, r, c, mid) => { g.fillStyle = c; for (let i = 0; i < 5; i++) { const a = i / 5 * 6.283; g.beginPath(); g.arc(x + Math.cos(a) * r * 0.6, y + Math.sin(a) * r * 0.6, r * 0.5, 0, 7); g.fill(); } g.fillStyle = mid; g.beginPath(); g.arc(x, y, r * 0.3, 0, 7); g.fill(); };
export const COSTUMES = {
  calopsita: null,
  maga: { sleeve: 0x3a2a86,
    paint(g, w, h) { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#4a33a8'); gr.addColorStop(1, '#221a5e'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
      g.fillStyle = '#ffd95a'; for (let i = 0; i < 40; i++) gStar(g, (i * 211) % w, 260 + (i * 137) % 700, 8 + (i % 3) * 5);
      g.fillStyle = '#fff3c0'; for (let i = 0; i < 6; i++) { const x = 90 + i * 170, y = 520 + (i % 2) * 180; g.beginPath(); g.arc(x, y, 22, 0, 7); g.fill(); g.fillStyle = '#3a2a90'; g.beginPath(); g.arc(x + 9, y - 5, 19, 0, 7); g.fill(); g.fillStyle = '#fff3c0'; }
      g.fillStyle = '#ffd95a'; g.fillRect(0, 210, w, 22); g.fillRect(0, 724, w, 30); g.fillStyle = '#c9b6ff'; g.fillRect(0, 960, w, 64); },
    build(B, H, R) { const v = std(0x3b2a92, 0.7), gold = std(0xffd24a, 0.25, { metalness: 1 }), lil = std(0xc9b6ff, 0.6, { side: THREE.DoubleSide });
      for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; add(SPH, lil, Math.cos(a) * 0.13, 0.43, Math.sin(a) * 0.105, 0, 0, 0, 0.034, 0.03, 0.034, B); }
      add(new THREE.ExtrudeGeometry(star5(0.03), { depth: 0.008, bevelEnabled: false }), gold, 0, 0.36, 0.15, 0, 0, 0, 1, 1, 1, B);
      add(new THREE.CylinderGeometry(0.16, 0.24, 0.12, 28, 1, true), std(0x2a1f70, 0.7, { side: THREE.DoubleSide }), 0, 0.03, 0, 0, 0, 0, 1, 1, 0.84, B);
      add(new THREE.CylinderGeometry(R * 1.7, R * 1.75, 0.02, 32), v, 0, R * 0.72, 0, -0.12, 0, 0, 1, 1, 1, H); // hat brim
      const cone = new THREE.ConeGeometry(R * 0.95, R * 2.3, 24, 6); cone.translate(0, R * 1.15, 0);
      const c = add(cone, v, 0, R * 0.72, -0.02, -0.12, 0, 0, 1, 1, 1, H); c.rotation.z = 0.0;
      add(new THREE.TorusGeometry(R * 0.93, 0.02, 6, 28), gold, 0, R * 0.8, -0.02, Math.PI / 2 - 0.12, 0, 0, 1, 1, 1, H);
      add(new THREE.ExtrudeGeometry(star5(0.06), { depth: 0.012, bevelEnabled: false }), gold, 0, R * 1.25, R * 0.72, -0.12, 0, 0, 1, 1, 1, H); } },
  piratessa: { sleeve: 0xf6f3ea,
    paint(g, w, h) { for (let y = 0; y < h; y += 56) { g.fillStyle = (y / 56) % 2 ? '#f6f3ea' : '#d8262e'; g.fillRect(0, y, w, 56); }
      g.fillStyle = '#6b3b1e'; g.fillRect(0, 240, 300, 520); g.fillRect(w - 300, 240, 300, 520); g.fillStyle = '#e2b13c'; for (const y of [330, 440, 550, 660]) { g.beginPath(); g.arc(320, y, 12, 0, 7); g.fill(); g.beginPath(); g.arc(w - 320, y, 12, 0, 7); g.fill(); }
      g.fillStyle = '#1d1d22'; g.fillRect(0, 720, w, 50); g.fillStyle = '#e2b13c'; g.fillRect(470, 716, 84, 58); g.fillStyle = '#1d1d22'; g.fillRect(490, 732, 44, 26); },
    build(B, H, R) { const red = std(0xd8262e, 0.75), gold = std(0xe2b13c, 0.25, { metalness: 1 });
      const cap = new THREE.SphereGeometry(R * 1.1, 24, 12, 0, Math.PI * 2, 0, Math.PI * 0.42); add(cap, red, 0, R * 0.05, -0.01, -0.25, 0, 0, 1, 0.95, 1.02, H);
      for (const sx of [-1, 1]) add(new THREE.ConeGeometry(0.035, 0.18, 8), red, sx * 0.04, R * 0.2, -R * 1.05, 2.4, 0, sx * 0.4, 1, 1, 0.6, H);
      add(SPH, red, 0, R * 0.32, -R * 1.0, 0, 0, 0, 0.05, 0.045, 0.04, H);
      for (const sx of [-1, 1]) add(new THREE.TorusGeometry(0.045, 0.008, 6, 18), gold, sx * R * 1.0, -R * 0.66, 0.04, 0, sx * 1.2, 0, 1, 1, 1, H);
      add(new THREE.TorusGeometry(0.15, 0.03, 8, 30), red, 0, 0.17, 0, Math.PI / 2, 0, 0, 1, 0.8, 1, B);
      for (const sx of [-1, 1]) add(SPH, std(0xf6f3ea, 0.7), sx * 0.158, 0.405, 0, 0, 0, sx * 0.4, 0.07, 0.06, 0.07, B); } },
  astronauta: { sleeve: 0xf2f4f7,
    paint(g, w, h) { g.fillStyle = '#eef1f5'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(120,130,150,.35)'; g.lineWidth = 4; for (let y = 300; y < 1000; y += 90) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
      g.fillStyle = '#ff7a1a'; g.fillRect(0, 210, w, 24); g.fillRect(0, 720, w, 36); g.fillStyle = '#2f6fe0'; g.fillRect(400, 320, 224, 150); g.fillStyle = '#e8eefc'; for (let i = 0; i < 3; i++) { g.beginPath(); g.arc(450 + i * 62, 395, 16, 0, 7); g.fill(); }
      g.fillStyle = '#ff3b4a'; g.fillRect(430, 500, 30, 30); g.fillStyle = '#3cd27a'; g.fillRect(480, 500, 30, 30); g.fillStyle = '#ffd23f'; g.fillRect(530, 500, 30, 30);
      g.fillStyle = '#2f6fe0'; g.beginPath(); g.arc(160, 420, 50, 0, 7); g.fill(); g.fillStyle = '#fff'; gStar(g, 160, 420, 26); },
    build(B, H, R) { const wht = std(0xf2f4f7, 0.5), grey = std(0x9aa3b2, 0.35, { metalness: 0.6 }), org = std(0xff7a1a, 0.5);
      add(new THREE.TorusGeometry(0.1, 0.028, 10, 30), grey, 0, 0.47, 0.01, Math.PI / 2 - 0.1, 0, 0, 1, 1, 1, B);
      add(new THREE.BoxGeometry(0.24, 0.26, 0.1), wht, 0, 0.3, -0.17, 0, 0, 0, 1, 1, 1, B); add(new THREE.BoxGeometry(0.2, 0.04, 0.02), org, 0, 0.36, -0.225, 0, 0, 0, 1, 1, 1, B);
      for (const sx of [-1, 1]) add(SPH, wht, sx * 0.16, 0.4, 0, 0, 0, 0, 0.07, 0.065, 0.07, B);
      add(new THREE.TorusGeometry(R * 1.12, 0.016, 6, 32, Math.PI), grey, 0, 0, 0, -0.2, 0, 0, 1, 1, 1, H);
      for (const sx of [-1, 1]) { add(new THREE.CylinderGeometry(0.008, 0.008, 0.16, 6), grey, sx * R * 0.6, R * 1.05, -0.02, 0, 0, sx * -0.35, 1, 1, 1, H); add(SPH, org, sx * R * 0.8, R * 1.33, -0.02, 0, 0, 0, 0.03, 0.03, 0.03, H); } } },
  kimono: { sleeve: 0xd8263a,
    paint(g, w, h) { g.fillStyle = '#d8263a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 46; i++) flower(g, (i * 173) % w, 250 + (i * 97) % 760, 16 + (i % 3) * 6, i % 2 ? '#ffd1dc' : '#fff4f7', '#ffcc33');
      g.fillStyle = '#fff4e8'; g.beginPath(); g.moveTo(380, 210); g.lineTo(512, 520); g.lineTo(644, 210); g.lineTo(600, 210); g.lineTo(512, 430); g.lineTo(424, 210); g.fill();
      g.fillStyle = '#ffcf4a'; g.fillRect(0, 640, w, 150); g.fillStyle = '#e8893a'; for (let x = 0; x < w; x += 60) g.fillRect(x, 700, 30, 30); g.fillStyle = '#7a1424'; g.fillRect(0, 706, w, 8); },
    build(B, H, R) { const obi = std(0xffcf4a, 0.5), pink = std(0xffb6c8, 0.6), red = std(0xd8263a, 0.7, { side: THREE.DoubleSide }), wood = std(0x5a2e1a, 0.4);
      add(new THREE.BoxGeometry(0.2, 0.1, 0.06), obi, 0, 0.18, -0.16, 0, 0, 0, 1, 1, 1, B); for (const sx of [-1, 1]) add(SPH, obi, sx * 0.09, 0.19, -0.18, 0, 0, sx * 0.5, 0.07, 0.04, 0.03, B);
      for (const sx of [-1, 1]) add(new THREE.CylinderGeometry(0.075, 0.12, 0.2, 16, 1, true), red, sx * 0.2, 0.3, 0.02, 0, 0, sx * 0.5, 1, 1, 0.7, B);
      for (let i = 0; i < 3; i++) { const a = 0.7 + i * 0.35; add(SPH, pink, R * 0.95 * Math.cos(a), R * 0.55 * Math.sin(a) + 0.05, -0.02 + i * 0.03, 0, 0, 0, 0.045, 0.04, 0.03, H); add(SPH, std(0xffcc33, 0.5), R * 0.95 * Math.cos(a), R * 0.55 * Math.sin(a) + 0.05, 0.01 + i * 0.03, 0, 0, 0, 0.015, 0.015, 0.015, H); }
      for (const sx of [-1, 1]) add(new THREE.CylinderGeometry(0.006, 0.006, 0.26, 6), wood, -R * 0.3 + sx * 0.03, R * 0.7, -R * 0.7, 0.9, 0, 0.6 + sx * 0.15, 1, 1, 1, H); } },
  fata: { sleeve: 0x7fd36a,
    paint(g, w, h) { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#8fe07a'); gr.addColorStop(1, '#2f9a5a'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
      g.fillStyle = 'rgba(30,110,60,.55)'; for (let i = 0; i < 60; i++) { const x = (i * 151) % w, y = 240 + (i * 89) % 760; g.beginPath(); g.ellipse(x, y, 12, 26, (i % 5) - 2, 0, 7); g.fill(); }
      for (let i = 0; i < 14; i++) flower(g, (i * 263) % w, 300 + (i * 151) % 600, 14, '#ffffff', '#ffd23f');
      g.fillStyle = '#fff7b0'; for (let i = 0; i < 50; i++) { g.beginPath(); g.arc((i * 97) % w, 240 + (i * 61) % 780, 3, 0, 7); g.fill(); }
      g.fillStyle = '#ffd23f'; g.fillRect(0, 724, w, 20); g.fillStyle = '#2f9a5a'; for (let x = 0; x < w; x += 60) { g.beginPath(); g.moveTo(x, 960); g.lineTo(x + 30, 1024); g.lineTo(x + 60, 960); g.fill(); } },
    build(B, H, R) { const wing = new THREE.Shape(); wing.moveTo(0, 0); wing.bezierCurveTo(0.12, 0.2, 0.34, 0.2, 0.3, 0.04); wing.bezierCurveTo(0.26, -0.06, 0.1, -0.04, 0, 0);
      const wg = new THREE.ShapeGeometry(wing, 10), wm = new THREE.MeshPhysicalMaterial({ color: 0xc8f4ff, roughness: 0.1, transmission: 0, transparent: true, opacity: 0.55, side: THREE.DoubleSide, sheen: 1, sheenColor: new THREE.Color(0xffb6f0), depthWrite: false });
      for (const sx of [-1, 1]) { const a = add(wg, wm, sx * 0.03, 0.36, -0.13, 0, sx * -0.6, 0, sx, 1, 1, B); a.castShadow = false; const b = add(wg, wm, sx * 0.03, 0.3, -0.13, 0, sx * -0.6, -0.6 * sx, sx * 0.7, 0.7, 1, B); b.castShadow = false; }
      add(new THREE.CylinderGeometry(0.15, 0.24, 0.12, 28, 1, true), std(0x8fe07a, 0.7, { side: THREE.DoubleSide }), 0, 0.03, 0, 0, 0, 0, 1, 1, 0.84, B);
      const leaf = std(0x3fae5a, 0.6); add(new THREE.TorusGeometry(R * 1.05, 0.018, 6, 32), leaf, 0, R * 0.55, -0.02, Math.PI / 2 - 0.25, 0, 0, 1, 1, 1, H);
      for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2; add(SPH, std([0xff8ab8, 0xffffff, 0xffd23f][i % 3], 0.6), Math.cos(a) * R * 1.05, R * 0.55 + Math.sin(a) * R * 0.25 * Math.sin(0.25) , Math.sin(a) * R * 1.05 * Math.cos(0.25) - 0.02, 0, 0, 0, 0.035, 0.03, 0.035, H); } } },
  gattina: { sleeve: 0xff9a3a,
    paint(g, w, h) { g.fillStyle = '#ff9a3a'; g.fillRect(0, 0, w, h); g.fillStyle = '#ffb866'; for (let y = 280; y < 1000; y += 120) for (let x = -60; x < w; x += 200) { g.beginPath(); g.ellipse(x + (y / 120 % 2) * 100, y, 50, 12, 0.2, 0, 7); g.fill(); }
      g.fillStyle = '#fff4e6'; g.beginPath(); g.ellipse(512, 560, 150, 230, 0, 0, 7); g.fill();
      g.fillStyle = '#ff7aa2'; g.beginPath(); g.arc(512, 580, 40, 0, 7); g.fill(); for (let i = 0; i < 4; i++) { g.beginPath(); g.arc(452 + i * 40, 520 - (i % 3 ? 14 : 0), 16, 0, 7); g.fill(); }
      g.fillStyle = '#e0353f'; g.fillRect(0, 206, w, 30); },
    build(B, H, R) { const org = std(0xff9a3a, 0.7), pink = std(0xff9ab8, 0.6), gold = std(0xffd24a, 0.25, { metalness: 1 });
      for (const sx of [-1, 1]) { add(new THREE.ConeGeometry(0.075, 0.15, 4), org, sx * R * 0.62, R * 0.92, -0.01, 0, Math.PI / 4, sx * -0.35, 1, 1, 0.55, H); add(new THREE.ConeGeometry(0.045, 0.09, 4), pink, sx * R * 0.62, R * 0.9, 0.012, 0, Math.PI / 4, sx * -0.35, 1, 1, 0.4, H); }
      add(new THREE.TorusGeometry(0.075, 0.014, 8, 24), std(0xe0353f, 0.5), 0, 0.47, 0.01, Math.PI / 2 - 0.1, 0, 0, 1, 1, 1, B); add(SPH, gold, 0, 0.43, 0.085, 0, 0, 0, 0.03, 0.03, 0.03, B);
      const tail = new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V3(0, 0.08, -0.14), V3(0, 0.02, -0.3), V3(0.08, 0.16, -0.42), V3(0.05, 0.32, -0.44)]), 20, 0.03, 8); add(tail, org, 0, 0, 0, 0, 0, 0, 1, 1, 1, B); } },
};
// more looks inspired by anime archetypes (generic designs, no names or emblems), for him and for her
const strap = (g, w) => { g.fillStyle = '#5a3a22'; for (const x of [330, w - 360]) { g.fillRect(x, 230, 30, 500); } g.fillRect(0, 600, w, 26); g.fillStyle = '#c9c9c9'; for (const x of [345, w - 345]) { g.beginPath(); g.arc(x, 612, 12, 0, 7); g.fill(); } };
// 3D harness straps over the jacket (chest X, belt, thigh loops) for the soldier looks
function harness(B, col = 0x4a2e1a) { const m = std(col, 0.55), bk = std(0xbfc3c9, 0.3, { metalness: 0.8 });
  for (const sx of [-1, 1]) { add(new THREE.BoxGeometry(0.026, 0.34, 0.012), m, sx * 0.07, 0.29, 0.152, 0.12, 0, sx * 0.32, 1, 1, 1, B); add(new THREE.BoxGeometry(0.026, 0.3, 0.012), m, sx * 0.08, 0.29, -0.15, -0.1, 0, -sx * 0.3, 1, 1, 1, B); }
  add(new THREE.TorusGeometry(0.152, 0.014, 6, 32), m, 0, 0.17, 0, Math.PI / 2, 0, 0, 1, 0.84, 1, B); add(new THREE.BoxGeometry(0.05, 0.04, 0.02), bk, 0, 0.17, 0.135, 0, 0, 0, 1, 1, 1, B);
  for (const sx of [-1, 1]) { add(new THREE.TorusGeometry(0.085, 0.012, 6, 24), m, sx * 0.08, 0.06, 0.26, 0, 0, 0, 1, 1, 0.6, B); add(new THREE.BoxGeometry(0.05, 0.07, 0.14), std(0x8f959e, 0.3, { metalness: 0.7 }), sx * 0.17, 0.08, 0.08, 0, 0, 0, 1, 1, 1, B); } }
// a hooded cloak on the back, big and readable from the chase camera
function cloak(B, col) { const g = std(col, 0.8, { side: THREE.DoubleSide }); const sh = new THREE.Shape(); sh.moveTo(-0.19, 0); sh.lineTo(0.19, 0); sh.quadraticCurveTo(0.3, -0.35, 0.24, -0.62); sh.quadraticCurveTo(0, -0.66, -0.24, -0.62); sh.quadraticCurveTo(-0.3, -0.35, -0.19, 0);
  add(new THREE.ShapeGeometry(sh, 10), g, 0, 0.5, -0.16, 0.14, Math.PI, 0, 1, 1, 1, B);
  const hood = new THREE.SphereGeometry(0.15, 18, 10, 0, Math.PI * 2, 0, Math.PI * 0.55); add(hood, g, 0, 0.5, -0.17, -2.0, 0, 0, 1, 0.7, 1, B);
  add(new THREE.TorusGeometry(0.115, 0.032, 8, 28), g, 0, 0.475, -0.005, Math.PI / 2 - 0.1, 0, 0, 1, 1, 1, B); }
// a cap of spiky hair over her/his own hair (for looks with a different hair style or colour)
function spikyHair(H, R, col) { const m = std(col, 0.45); add(new THREE.SphereGeometry(R * 1.08, 24, 14, 0, Math.PI * 2, 0, Math.PI * 0.62), m, 0, 0.03, -0.01, -0.35, 0, 0, 1, 1, 1.02, H);
  for (let i = 0; i < 26; i++) { const a = i * 2.4, el = 0.5 + (i % 4) * 0.25, d = V3(Math.cos(a) * Math.cos(el), Math.sin(el), Math.sin(a) * Math.cos(el) * 0.95 - 0.12).normalize(); if (d.z > 0.75) continue;
    const c = add(new THREE.ConeGeometry(0.075, 0.3, 7), m, d.x * R * 0.95, d.y * R * 0.95 + 0.04, d.z * R * 0.95, 0, 0, 0, 1, 1, 1, H); c.quaternion.setFromUnitVectors(V3(0, 1, 0), d.lerp(V3(0, 1, 0), 0.45).normalize()); } // swept up
  for (let i = 0; i < 5; i++) { const x = (i - 2) * 0.05; const c = add(new THREE.ConeGeometry(0.045, 0.16, 6), m, x, R * 0.62, R * 0.72, 0, 0, 0, 1, 1, 1, H); c.quaternion.setFromUnitVectors(V3(0, 1, 0), V3(x * 2, 0.55, 0.8).normalize()); } }
Object.assign(COSTUMES, {
  comandante: { sleeve: 0x9b7a4e, pants: 0xf2efe6,
    paint(g, w, h) { g.fillStyle = '#9b7a4e'; g.fillRect(0, 0, w, h); g.fillStyle = '#f4f2ec'; g.beginPath(); g.moveTo(400, 210); g.lineTo(512, 560); g.lineTo(624, 210); g.fill();
      g.strokeStyle = '#7a5c36'; g.lineWidth = 8; for (const x of [400, 624]) { g.beginPath(); g.moveTo(x, 210); g.lineTo(512 + (x - 512) * 0.4, 600); g.stroke(); } g.fillStyle = '#6e5232'; g.fillRect(0, 640, w, 120); },
    build(B, H, R) { cloak(B, 0x2f6b4c); harness(B);
      const gem = std(0x2fae6a, 0.15, { metalness: 0.3 }); add(new THREE.BoxGeometry(0.012, 0.12, 0.008), std(0x222222, 0.5), 0, 0.37, 0.15, 0.1, 0, 0, 1, 1, 1, B); add(SPH, gem, 0, 0.43, 0.15, 0, 0, 0, 0.022, 0.026, 0.012, B); } },
  impiegato: { sleeve: 0xcbb489, pants: 0xbfa87c, hair: 'none',
    paint(g, w, h) { // khaki suit, muted blue shirt, yellow tie with dark spots
      g.fillStyle = '#cbb489'; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(120,100,60,.08)'; for (let i = 0; i < 400; i++) g.fillRect((i * 97) % w, (i * 61) % h, 3, 3);
      g.fillStyle = '#5f7ba6'; g.beginPath(); g.moveTo(400, 205); g.lineTo(512, 610); g.lineTo(624, 205); g.fill();
      g.fillStyle = '#e9edf4'; for (const sx of [-1, 1]) { g.beginPath(); g.moveTo(512, 250); g.lineTo(512 + sx * 110, 205); g.lineTo(512 + sx * 70, 300); g.fill(); } // white collar points
      g.fillStyle = '#e8b93a'; g.beginPath(); g.moveTo(486, 250); g.lineTo(538, 250); g.lineTo(550, 570); g.lineTo(512, 620); g.lineTo(474, 570); g.fill();
      g.fillStyle = '#d29a24'; g.beginPath(); g.moveTo(490, 232); g.lineTo(534, 232); g.lineTo(530, 262); g.lineTo(494, 262); g.fill(); // knot
      g.fillStyle = '#3a2610'; for (let i = 0; i < 46; i++) { const x = 484 + (i * 29) % 56, y = 272 + i * 7.2; g.beginPath(); g.ellipse(x, y, 6, 4.5, i, 0, 7); g.fill(); g.fillStyle = '#8a5a1c'; g.beginPath(); g.arc(x, y, 2, 0, 7); g.fill(); g.fillStyle = '#3a2610'; }
      g.strokeStyle = '#a8916a'; g.lineWidth = 10; for (const x of [396, 628]) { g.beginPath(); g.moveTo(x, 205); g.lineTo(512 + (x - 512) * 0.18, 610); g.stroke(); } // lapels
      g.fillStyle = '#efe6d2'; for (const y of [660, 740]) { g.beginPath(); g.arc(512, y, 13, 0, 7); g.fill(); }
      g.fillStyle = '#b39c72'; g.fillRect(160, 640, 160, 10); g.fillRect(w - 320, 640, 160, 10); }, // pocket flaps
    build(B, H, R) {
      // hair: short, tidy blond, parted on one side, combed across with a lock falling over the forehead
      const hm = std(0xe9c565, 0.38, { metalness: 0.05 }), hd = std(0xc79a3c, 0.45);
      add(new THREE.SphereGeometry(R * 1.06, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.58), hm, 0, 0.015, -0.015, -0.5, 0, 0, 1, 1, 1.02, H);
      add(new THREE.SphereGeometry(R * 1.075, 32, 10, 0, Math.PI * 2, 0, Math.PI * 0.3), hm, 0, 0.02, -0.01, -0.2, 0, 0.12, 1.02, 1.12, 1.03, H); // volume on top
      for (let i = 0; i < 9; i++) { // combed strands sweeping from the parting across the top
        const t = i / 8, x0 = R * 0.24, z0 = R * (0.75 - t * 1.4);
        const c = new THREE.CatmullRomCurve3([V3(x0, R * 1.0, z0), V3(x0 - R * 0.45, R * 1.08, z0 + R * 0.05), V3(-R * 0.75, R * 0.82, z0 * 0.9), V3(-R * 0.98, R * 0.4, z0 * 0.8)]);
        add(new THREE.TubeGeometry(c, 14, 0.022, 6), i % 3 ? hm : hd, 0, 0, 0, 0, 0, 0, 1, 1, 1, H); }
      for (let i = 0; i < 4; i++) { // the short side of the parting
        const z0 = R * (0.6 - i * 0.4), c = new THREE.CatmullRomCurve3([V3(R * 0.3, R * 1.0, z0), V3(R * 0.72, R * 0.86, z0), V3(R * 0.98, R * 0.42, z0 * 0.85)]);
        add(new THREE.TubeGeometry(c, 10, 0.02, 6), hm, 0, 0, 0, 0, 0, 0, 1, 1, 1, H); }
      const lock = new THREE.CatmullRomCurve3([V3(R * 0.1, R * 0.98, R * 0.62), V3(-R * 0.15, R * 0.8, R * 0.95), V3(-R * 0.34, R * 0.52, R * 1.02), V3(-R * 0.46, R * 0.3, R * 0.95)]);
      add(new THREE.TubeGeometry(lock, 16, 0.026, 8), hm, 0, 0, 0, 0, 0, 0, 1, 1, 1, H); // the loose lock
      add(new THREE.BoxGeometry(0.007, 0.006, R * 1.3), hd, R * 0.24, R * 1.0, R * 0.0, -0.15, 0, -0.25, 1, 1, 1, H); // parting line
      // glasses: two rounded, slightly tinted goggle lenses with a thick dark frame, a bridge and side arms
      const rr = (w, h, r) => { const s = new THREE.Shape(); s.moveTo(-w / 2 + r, -h / 2); s.lineTo(w / 2 - r, -h / 2); s.quadraticCurveTo(w / 2, -h / 2, w / 2, -h / 2 + r); s.lineTo(w / 2, h / 2 - r); s.quadraticCurveTo(w / 2, h / 2, w / 2 - r, h / 2); s.lineTo(-w / 2 + r, h / 2); s.quadraticCurveTo(-w / 2, h / 2, -w / 2, h / 2 - r); s.lineTo(-w / 2, -h / 2 + r); s.quadraticCurveTo(-w / 2, -h / 2, -w / 2 + r, -h / 2); return s; };
      const LW = 0.1, LH = 0.062, fr = std(0x1e1a16, 0.3, { metalness: 0.4 }), lens = new THREE.MeshPhysicalMaterial({ color: 0xfff0b0, roughness: 0.05, metalness: 0.1, transparent: true, opacity: 0.42, clearcoat: 1, depthWrite: false });
      const ring = rr(LW + 0.022, LH + 0.022, 0.026); ring.holes.push(rr(LW, LH, 0.02));
      const ringG = new THREE.ExtrudeGeometry(ring, { depth: 0.014, bevelEnabled: true, bevelSize: 0.003, bevelThickness: 0.003, bevelSegments: 2, curveSegments: 8 }), lensG = new THREE.ShapeGeometry(rr(LW, LH, 0.02), 8);
      for (const sx of [-1, 1]) { const x = sx * 0.064, z = R * 0.93, ry = sx * 0.3;
        add(ringG, fr, x, -0.005, z, 0, ry, 0, 1, 1, 1, H); const l = add(lensG, lens, x, -0.005, z + 0.008, 0, ry, 0, 1, 1, 1, H); l.castShadow = false;
        add(new THREE.BoxGeometry(0.008, 0.012, R * 0.8), fr, sx * R * 0.93, 0.01, R * 0.42, 0, sx * 0.12, 0, 1, 1, 1, H); } // arms to the ears
      add(new THREE.BoxGeometry(0.034, 0.012, 0.012), fr, 0, 0.012, R * 0.99, 0, 0, 0, 1, 1, 1, H); // bridge
      add(new THREE.BoxGeometry(0.06, 0.13, 0.012), std(0xe8b93a, 0.5), 0, 0.36, 0.152, 0.08, 0, 0, 1, 1, 1, B); // tie
      add(new THREE.BoxGeometry(0.035, 0.03, 0.03), std(0xd29a24, 0.5), 0, 0.44, 0.13, 0.08, 0, 0, 1, 1, 1, B); // knot
      for (const sx of [-1, 1]) add(new THREE.BoxGeometry(0.05, 0.16, 0.016), std(0xb8a17a, 0.7), sx * 0.075, 0.37, 0.145, 0.12, sx * -0.2, sx * 0.35, 1, 1, 1, B); // jacket lapels
      add(new THREE.TorusGeometry(0.152, 0.012, 6, 32), std(0x3a2a1a, 0.5), 0, 0.17, 0, Math.PI / 2, 0, 0, 1, 0.84, 1, B); } }, // belt
  elfo: { sleeve: 0x3f6b3a, pants: 0x5a4632, hair: 'none', // elven archer: long straight platinum hair, pointed ears, forest tunic, bow and quiver
    paint(g, w, h) { g.fillStyle = '#3f6b3a'; g.fillRect(0, 0, w, h); g.fillStyle = '#4f8048'; for (let i = 0; i < 9; i++) g.fillRect(i * 120 + 20, 0, 40, h); g.fillStyle = '#6b4a2e'; g.fillRect(0, 620, w, 110); g.fillStyle = '#c9a24a'; g.fillRect(490, 630, 70, 90);
      g.strokeStyle = '#d9c08a'; g.lineWidth = 7; g.beginPath(); g.moveTo(440, 200); g.lineTo(512, 420); g.lineTo(584, 200); g.stroke(); for (const y of [260, 320, 380]) { g.beginPath(); g.moveTo(512 - (420 - y) * 0.3, y); g.lineTo(512 + (420 - y) * 0.3, y); g.stroke(); } },
    build(B, H, R) { const hm = std(0xf3e6b8, 0.4), skin = std(0xefb38c, 0.55), leather = std(0x6b4a2e, 0.7), wood = std(0x8a5a30, 0.6), side = { side: THREE.DoubleSide };
      add(new THREE.SphereGeometry(R * 1.07, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.56), hm, 0, 0.02, -0.01, -0.32, 0, 0, 1, 1, 1, H); // long straight hair: smooth cap with a centre part
      add(new THREE.CylinderGeometry(R * 1.04, R * 1.14, R * 1.7, 32, 1, true, Math.PI * 0.64, Math.PI * 0.72), std(0xf3e6b8, 0.4, side), 0, -R * 0.62, -0.01, 0, 0, 0, 1, 1, 1, H); // falling to the shoulders, behind the ears
      for (const sx of [-1, 1]) { add(new THREE.CylinderGeometry(0.03, 0.018, R * 1.35, 10), hm, sx * R * 0.97, -R * 0.5, R * 0.2, 0, 0, sx * 0.05, 1, 1, 1, H); // locks in front of the ears
        for (let k = 0; k < 4; k++) add(SPH, std(0xe6d49c, 0.45), sx * R * 0.9, R * (0.25 - k * 0.17), -R * 0.25, 0, 0, 0, 0.022, 0.026, 0.022, H); // little braids at the temples
        add(new THREE.CylinderGeometry(0.03, 0.02, R * 1.3, 10), hm, sx * R * 0.9, -R * 0.55, -R * 0.45, 0, 0, sx * 0.05, 1, 1, 1, H); // locks behind the ears
        const ear = new THREE.Group(); ear.position.set(sx * R * 1.02, R * 0.06, -0.01); ear.rotation.set(-0.35, 0, -sx * 1.0); H.add(ear); // long pointed elf ears, well clear of the hair
        add(new THREE.ConeGeometry(0.05, 0.22, 16), skin, 0, 0.09, 0, 0, 0, 0, 1, 1, 0.45, ear);
        add(new THREE.ConeGeometry(0.03, 0.15, 12), std(0xe0927a, 0.6), 0, 0.075, 0.012, 0, 0, 0, 1, 1, 0.3, ear);
        add(SPH, skin, 0, 0, 0, 0, 0, 0, 0.05, 0.06, 0.025, ear); }
      add(new THREE.TorusGeometry(0.13, 0.014, 6, 32), leather, 0, 0.13, 0, Math.PI / 2, 0, 0, 1, 0.82, 1, B); // belt
      add(new THREE.CylinderGeometry(0.035, 0.035, 0.012, 16), std(0x7fb26a, 0.4), 0.06, 0.44, 0.115, Math.PI / 2 - 0.2, 0, 0, 1, 1, 1, B); // a round green clasp
      add(new THREE.BoxGeometry(0.02, 0.5, 0.012), leather, 0, 0.3, 0.116, 0, 0, 0.6, 1, 1, 1, B); add(new THREE.BoxGeometry(0.02, 0.5, 0.012), leather, 0, 0.3, -0.116, 0, 0, -0.6, 1, 1, 1, B); // quiver strap
      const q = new THREE.Group(); q.position.set(0.07, 0.34, -0.15); q.rotation.z = -0.45; B.add(q); // quiver with arrows
      add(new THREE.CylinderGeometry(0.045, 0.04, 0.34, 16), leather, 0, 0, 0, 0, 0, 0, 1, 1, 1, q);
      for (let k = 0; k < 5; k++) { const ax = (k % 3 - 1) * 0.02, az = (k > 2 ? 0.012 : -0.012); add(new THREE.CylinderGeometry(0.004, 0.004, 0.12, 6), wood, ax, 0.2, az, 0, 0, 0, 1, 1, 1, q); add(new THREE.ConeGeometry(0.014, 0.05, 4), std(k % 2 ? 0xf4f1ea : 0x5f9a52, 0.6, side), ax, 0.27, az, 0, 0, 0, 1, 1, 0.3, q); }
      const bow = new THREE.Group(); bow.position.set(-0.02, 0.3, -0.17); bow.rotation.z = 0.55; B.add(bow); // the bow across the back
      add(new THREE.TorusGeometry(0.26, 0.011, 6, 28, Math.PI * 0.8), wood, 0, 0, 0, 0, 0, Math.PI * 0.1 - Math.PI / 2 + Math.PI, 1, 0.55, 1, bow);
      add(new THREE.CylinderGeometry(0.002, 0.002, 0.5, 4), std(0xf4f1ea, 0.6), 0, 0, -0.005, 0, 0, Math.PI / 2, 1, 1, 1, bow); } },
  stregone: { sleeve: 0x161a2e, pants: 0x161a2e, hair: 'none',
    paint(g, w, h) { g.fillStyle = '#161a2e'; g.fillRect(0, 0, w, h); g.fillStyle = '#20264a'; g.fillRect(0, 130, w, 130); g.strokeStyle = '#2e3566'; g.lineWidth = 6; g.beginPath(); g.moveTo(512, 260); g.lineTo(512, 1000); g.stroke();
      g.fillStyle = '#d8dce6'; for (const y of [300, 400, 500]) { g.beginPath(); g.arc(548, y, 12, 0, 7); g.fill(); } },
    build(B, H, R) { add(new THREE.CylinderGeometry(0.105, 0.125, 0.15, 24, 1, true), std(0x20264a, 0.7, { side: THREE.DoubleSide }), 0, 0.51, 0, 0, 0, 0, 1, 1, 1, B); // tall collar
      if (MODELS.hair_spiky) add(MODELS.hair_spiky, std(0xffffff, 0.5, { vertexColors: true }), 0, 0, 0, 0, 0, 0, 1, 1, 1, H); else spikyHair(H, R, 0xf4f6fb); // white spiky hair (sculpted in Blender)
      add(new THREE.CylinderGeometry(R * 1.05, R * 1.05, 0.085, 32, 1, true), std(0x0c0c0e, 0.7), 0, 0.0, 0.0, 0, 0, 0, 1.02, 1, 0.99, H); } }, // black blindfold
  guerriera: { sleeve: 0x8e5e34, pants: 0xf2efe6, hair: 'bob',
    paint(g, w, h) { g.fillStyle = '#8e5e34'; g.fillRect(0, 0, w, h); g.fillStyle = '#f4f2ec'; g.beginPath(); g.moveTo(420, 210); g.lineTo(512, 500); g.lineTo(604, 210); g.fill(); g.fillStyle = '#6e4626'; g.fillRect(0, 640, w, 120); },
    build(B, H, R) { harness(B); const red = std(0xc4202c, 0.85, { side: THREE.DoubleSide });
      add(new THREE.TorusGeometry(0.105, 0.055, 12, 30), red, 0, 0.47, 0.005, Math.PI / 2 - 0.1, 0, 0, 1, 1, 1, B); // big red scarf
      const tail = new THREE.Shape(); tail.moveTo(-0.04, 0); tail.lineTo(0.04, 0); tail.lineTo(0.05, -0.2); tail.lineTo(-0.03, -0.22); add(new THREE.ShapeGeometry(tail, 2), red, 0.05, 0.44, 0.15, 0.25, 0, 0.25, 1, 1, 1, B);
      add(new THREE.ShapeGeometry(tail, 2), red, -0.03, 0.45, -0.16, -0.3, Math.PI, -0.3, 1.2, 1.4, 1, B); } },
  monaca: { sleeve: 0x1f1f24, pants: 0x1f1f24,
    paint(g, w, h) { g.fillStyle = '#1f1f24'; g.fillRect(0, 0, w, h); g.fillStyle = '#e8e2d4'; g.beginPath(); g.moveTo(440, 210); g.lineTo(512, 400); g.lineTo(584, 210); g.fill(); },
    build(B, H, R) { const gold = std(0xd9b35a, 0.3, { metalness: 0.9 });
      // patchwork kesa sash draped over one shoulder (orange and grey squares)
      const kc = canvasTex(256, 256, (g, w, h) => { for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { g.fillStyle = (x + y) % 2 ? '#c9752e' : '#7d828c'; g.fillRect(x * 64, y * 64, 64, 64); } g.strokeStyle = '#e8c070'; g.lineWidth = 5; for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(i * 64, 0); g.lineTo(i * 64, 256); g.stroke(); g.beginPath(); g.moveTo(0, i * 64); g.lineTo(256, i * 64); g.stroke(); } });
      const km = std(0xffffff, 0.75, { map: kc, side: THREE.DoubleSide });
      add(new THREE.CylinderGeometry(0.165, 0.175, 0.13, 30, 1, true), km, 0.0, 0.3, 0, 0, 0, 0.62, 1, 1, 0.82, B);
      add(new THREE.CylinderGeometry(0.17, 0.2, 0.12, 30, 1, true), km, 0, 0.06, 0, 0, 0, 0, 1, 1, 0.82, B);
      for (const sx of [-1, 1]) add(new THREE.CylinderGeometry(0.034, 0.034, 0.014, 18), gold, sx * R * 1.0, -R * 0.62, 0.02, 0, 0, Math.PI / 2, 1, 1, 1, H); // big ear plugs
      const hb = std(0x1a141e, 0.35);
      add(SPH, hb, 0, R * 1.05, -R * 0.42, 0, 0, 0, 0.14, 0.12, 0.13, H); add(new THREE.TorusGeometry(0.075, 0.02, 8, 20), hb, 0, R * 0.95, -R * 0.36, -0.7, 0, 0, 1, 1, 1, H); // big half-up top knot
      add(new THREE.CylinderGeometry(0.03, 0.05, 0.08, 10), hb, 0, R * 0.92, -R * 0.38, -0.6, 0, 0, 1, 1, 1, H);
      // the single long bang falling over the forehead to the cheek
      const bang = new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V3(-R * 0.1, R * 1.0, R * 0.55), V3(R * 0.18, R * 0.75, R * 1.0), V3(R * 0.3, R * 0.3, R * 1.08), V3(R * 0.36, -R * 0.15, R * 1.02), V3(R * 0.42, -R * 0.45, R * 0.9)]), 24, 0.024, 8);
      add(bang, hb, 0, 0, 0, 0, 0, 0, 1, 1, 1, H); } }, // (it frames one side of the face, eyes stay visible)
  diavoletta: { sleeve: 0x111114, pants: 0x111114, // glossy black "patent" stage suit (long sleeves, long trousers), pointed shoulders, little horns, heart-tipped tail
    paint(g, w, h) { g.fillStyle = '#111114'; g.fillRect(0, 0, w, h); const gr = g.createLinearGradient(0, 0, w, 0); gr.addColorStop(0.35, 'rgba(255,255,255,0)'); gr.addColorStop(0.5, 'rgba(255,255,255,0.18)'); gr.addColorStop(0.65, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
      g.fillStyle = '#d61f3c'; g.fillRect(0, 196, w, 30); g.fillRect(0, 640, w, 36); },
    build(B, H, R) { const lac = new THREE.MeshPhysicalMaterial({ color: 0x111114, roughness: 0.18, clearcoat: 1, clearcoatRoughness: 0.05 }), red = new THREE.MeshPhysicalMaterial({ color: 0xd61f3c, roughness: 0.3, clearcoat: 1 });
      for (const sx of [-1, 1]) { add(new THREE.ConeGeometry(0.06, 0.2, 16), lac, sx * 0.2, 0.47, 0.09, 0.5, 0, -sx * 0.75, 1, 1, 0.7, B); // pointed shoulder pieces, in front of the hair
        add(new THREE.ConeGeometry(0.045, 0.17, 14), red, sx * R * 0.5, R * 1.32, 0.04, 0.2, 0, -sx * 0.4, 1, 1, 1, H); } // little red horns, above the hair
      add(new THREE.CylinderGeometry(0.1, 0.112, 0.12, 24, 1, true), lac, 0, 0.5, 0, 0, 0, 0, 1, 1, 1, B); // high collar
      add(new THREE.TorusGeometry(0.152, 0.016, 6, 32), red, 0, 0.17, 0, Math.PI / 2, 0, 0, 1, 0.84, 1, B); // belt
      const heart = new THREE.Shape(); heart.moveTo(0, -0.05); heart.bezierCurveTo(-0.06, -0.01, -0.05, 0.04, 0, 0.02); heart.bezierCurveTo(0.05, 0.04, 0.06, -0.01, 0, -0.05);
      add(new THREE.ExtrudeGeometry(heart, { depth: 0.01, bevelEnabled: true, bevelThickness: 0.004, bevelSize: 0.004, bevelSegments: 2 }), red, 0, 0.38, 0.115, 0, 0, 0, 0.7, 0.7, 1, B); // heart brooch
      add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V3(0, 0.08, -0.13), V3(0.02, 0.0, -0.3), V3(0.12, 0.1, -0.44), V3(0.1, 0.28, -0.5)]), 24, 0.016, 8), lac, 0, 0, 0, 0, 0, 0, 1, 1, 1, B); // devil tail
      add(new THREE.ExtrudeGeometry(heart, { depth: 0.012, bevelEnabled: true, bevelThickness: 0.005, bevelSize: 0.005, bevelSegments: 2 }), red, 0.1, 0.33, -0.5, 0, Math.PI / 2, Math.PI, 1, 1, 1, B); } }, // ...with a heart tip
  agente: { sleeve: 0x1c2740, pants: 0x1c2740, // undercover agent: navy suit, white shirt, dark tie, pocket square
    paint(g, w, h) { g.fillStyle = '#1c2740'; g.fillRect(0, 0, w, h); g.fillStyle = '#f6f6f2'; g.beginPath(); g.moveTo(430, 200); g.lineTo(512, 560); g.lineTo(594, 200); g.fill();
      g.fillStyle = '#26324f'; g.beginPath(); g.moveTo(400, 200); g.lineTo(480, 470); g.lineTo(430, 200); g.fill(); g.beginPath(); g.moveTo(624, 200); g.lineTo(544, 470); g.lineTo(594, 200); g.fill();
      g.fillStyle = '#121a2e'; g.beginPath(); g.moveTo(498, 230); g.lineTo(526, 230); g.lineTo(534, 500); g.lineTo(512, 540); g.lineTo(490, 500); g.fill();
      g.fillStyle = '#f6f6f2'; g.fillRect(610, 330, 50, 22); g.fillStyle = '#d9d4c4'; for (const y of [600, 720]) { g.beginPath(); g.arc(560, y, 11, 0, 7); g.fill(); } },
    build(B, H, R) { add(new THREE.CylinderGeometry(0.075, 0.085, 0.05, 20, 1, true), std(0xf6f6f2, 0.6, { side: THREE.DoubleSide }), 0, 0.485, 0.005, 0, 0, 0, 1, 1, 1, B); } }, // shirt collar
  dama: { sleeve: 0x141216, pants: 0x141216, // lady in black: long black dress with dark-red trim, gold hairband with two red roses
    paint(g, w, h) { g.fillStyle = '#141216'; g.fillRect(0, 0, w, h); g.fillStyle = '#7a1424'; g.fillRect(0, 196, w, 26); g.fillRect(0, 900, w, 40);
      g.strokeStyle = 'rgba(160,30,50,.55)'; g.lineWidth = 4; for (let i = 0; i < 6; i++) { g.beginPath(); g.arc(200 + i * 130, 560 + (i % 2) * 120, 26, 0, 7); g.stroke(); } },
    build(B, H, R) { const gold = std(0xd9b35a, 0.3, { metalness: 0.9 }), rose = std(0xb3122b, 0.5), leaf = std(0x2f6b3a, 0.6);
      add(new THREE.TorusGeometry(R * 1.12, 0.012, 6, 36, Math.PI), gold, 0, R * 0.1, -0.02, -0.35, 0, 0, 1, 1.0, 1, H); // gold hairband
      for (const [x, y, z, sc] of [[R * 0.78, R * 0.78, R * 0.25, 1], [R * 0.95, R * 0.5, R * 0.1, 0.8]]) { const r = new THREE.Group(); r.position.set(x, y, z); r.scale.setScalar(sc); H.add(r); // two roses
        for (let k = 0; k < 6; k++) { const a = k / 6 * Math.PI * 2; add(SPH, rose, Math.cos(a) * 0.028, Math.sin(a) * 0.028, 0, 0, 0, a, 0.03, 0.022, 0.02, r); }
        add(SPH, std(0x8a0d20, 0.5), 0, 0, 0.012, 0, 0, 0, 0.022, 0.022, 0.02, r); add(SPH, leaf, -0.035, -0.035, -0.01, 0, 0, 0.7, 0.035, 0.014, 0.01, r); }
      add(new THREE.CylinderGeometry(0.15, 0.22, 0.2, 28, 1, true), std(0x141216, 0.55, { side: THREE.DoubleSide }), 0, -0.02, 0, 0, 0, 0, 1, 1, 0.84, B); // skirt
      add(new THREE.TorusGeometry(0.135, 0.01, 6, 30), std(0x7a1424, 0.5), 0, 0.16, 0, Math.PI / 2, 0, 0, 1, 0.84, 1, B); } }, // red sash
  felina: { sleeve: 0x141418, pants: 0x141418,
    paint(g, w, h) { g.fillStyle = '#141418'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(140,140,170,.4)'; g.lineWidth = 5; for (let x = 0; x < w; x += 96) { g.beginPath(); g.moveTo(x, 210); g.quadraticCurveTo(x + 30, 600, x, 1024); g.stroke(); }
      g.fillStyle = '#2e2e38'; g.fillRect(0, 196, w, 44); },
    build(B, H, R) { const blk = std(0x141418, 0.3), gold = std(0xd9b35a, 0.3, { metalness: 0.9 }), lens = std(0x8a3cff, 0.05, { metalness: 0.4, emissive: 0x2a0a55 });
      for (const sx of [-1, 1]) { add(new THREE.ConeGeometry(0.085, 0.19, 4), blk, sx * R * 0.6, R * 0.95, -0.01, 0, Math.PI / 4, sx * -0.35, 1, 1, 0.55, H); add(SPH, lens, sx * 0.075, R * 0.72, R * 0.62, 0, 0, 0, 0.05, 0.045, 0.03, H); }
      add(new THREE.TorusGeometry(R * 1.08, 0.014, 6, 32), blk, 0, R * 0.7, -0.02, Math.PI / 2 - 0.5, 0, 0, 1, 1, 1, H); // goggles strap on the forehead
      add(new THREE.TorusGeometry(0.152, 0.018, 6, 32), gold, 0, 0.17, 0, Math.PI / 2, 0, 0, 1, 0.84, 1, B); // belt
      const tail = new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V3(0, 0.08, -0.14), V3(0, 0.0, -0.32), V3(0.1, 0.14, -0.46), V3(0.06, 0.34, -0.48)]), 20, 0.026, 8); add(tail, blk, 0, 0, 0, 0, 0, 0, 1, 1, 1, B); } },
});
export const COSTUME_LIST = Object.keys(COSTUMES);
const cosTex = {};
const MODELS = {}; // Blender meshes the costumes can use once loaded
// every look is a full Blender model (personaggi.js); if its file cannot be loaded the built-in shapes below take over
const HEAD_MODEL = 0.725;
function showBuiltIn(p, on) { if (!p.builtIn) { p.builtIn = []; p.P.traverse(o => { if (o.isMesh) p.builtIn.push(o); }); } for (const o of p.builtIn) o.layers.mask = on ? 1 : 0; p.head.position.y = on ? HEAD_Y : HEAD_MODEL; }
export function wearCostume(p, id) {
  p.cosId = id; if (p.noModel) { wearBuiltIn(p, id); return; } if (!p.model) showBuiltIn(p, false);
  wearModel(p, id, p === driver).catch(e => { console.warn('modello', id, e); p.noModel = true; if (p.model) { p.model.remove(); p.model = null; } showBuiltIn(p, true); loadBuiltInModels(); wearBuiltIn(p, id); });
}
// hair colour: an id of the list in personaggi.js, any '#rrggbb', or 'originale'
export function setHair(p, v) { p.hairTones = hairTones(v); if (p.model) p.model.hair(p.hairTones); builtInHair(p); }
function builtInHair(p) { tintHair(p.hairMesh.geometry, p.hairTones); const b = p.head.userData.back, m = b && b.children.find(o => o.isMesh && !o.isSkinnedMesh); if (m) tintHair(m.geometry, p.hairTones); }
function wearBuiltIn(p, id) {
  if (p.cos) { for (const g of p.cos) g.parent && g.parent.remove(g); p.cos = null; }
  const c = COSTUMES[id];
  p.outfitG.visible = !c; if (p.crestG) p.crestG.visible = !c; if (p.head.userData.back) { p.head.userData.back.visible = !(c && c.hair === 'bob'); } if (p.hairMesh) p.hairMesh.visible = !(c && c.hair === 'none');
  if (!c) { p.topMat.map = p.shirt0; p.sleeveM.color.copy(p.sleeve0); p.shortsM.color.copy(p.shorts0); p.topMat.needsUpdate = true; return; }
  p.shortsM.color.copy(c.pants !== undefined ? new THREE.Color(c.pants) : p.shorts0);
  p.topMat.map = cosTex[id] ||= canvasTex(1024, 1024, (g, w, h) => c.paint(g, w, h)); p.topMat.needsUpdate = true;
  p.sleeveM.color.setHex(c.sleeve);
  const B = new THREE.Group(), H = new THREE.Group(); c.build(B, H, 0.275); p.body.add(B); p.head.add(H); bake(B); bake(H); toonAll(B); toonAll(H); p.cos = [B, H];
}

// merge the still parts of the two travellers and of the car body (see bake)
bake(driver.P, driver); bake(passenger.P, passenger); bake(body, [wheels, steeringWheel, flames]);

// ======================= 3D MODELS (made in Blender: art/characters.py -> characters.json) =======================
// The sculpted parts replace the simple spheres and cylinders of the two travellers; posing, faces and costumes keep working.
// If the file cannot be loaded the game simply keeps the built-in shapes.
// the Blender models come as JS modules holding glTF JSON with a base64 buffer; they are packed into a GLB in memory and
// parsed from there, so nothing has to be fetched from a data: URI (the artifact page does not allow that)
async function gltfModule(path) {
  const gl = (await import(path)).default, uri = gl.buffers[0].uri, b64 = uri.slice(uri.indexOf(',') + 1), raw = atob(b64), bin = new Uint8Array(raw.length);
  for (let i = 0; i < raw.length; i++) bin[i] = raw.charCodeAt(i);
  const js = new TextEncoder().encode(JSON.stringify({ ...gl, buffers: [{ byteLength: bin.length }] })), jl = (js.length + 3) & ~3, bl = (bin.length + 3) & ~3;
  const buf = new ArrayBuffer(28 + jl + bl), dv = new DataView(buf), u8 = new Uint8Array(buf);
  dv.setUint32(0, 0x46546C67, true); dv.setUint32(4, 2, true); dv.setUint32(8, buf.byteLength, true);
  dv.setUint32(12, jl, true); dv.setUint32(16, 0x4E4F534A, true); u8.set(js, 20); u8.fill(0x20, 20 + js.length, 20 + jl);
  dv.setUint32(20 + jl, bl, true); dv.setUint32(24 + jl, 0x004E4942, true); u8.set(bin, 28 + jl);
  return new Promise((res, rej) => new GLTFLoader().parse(buf, '', res, rej));
}
export function loadCharacterModels() { } // the full models are loaded by wearCostume
let builtInAsked = false;
function loadBuiltInModels(done) {
  if (builtInAsked) return; builtInAsked = true;
  gltfModule('./characters.js').then(g => {
    const M = {}; g.scene.traverse(o => { if (o.isMesh) M[o.name] = o.geometry; });
    const shoeMat = std(0xffffff, 0.55, { vertexColors: true });
    for (const p of [driver, passenger]) {
      const me = p === driver;
      if (p.hairMesh && M[me ? 'hair_gabri' : 'hair_lei_top']) p.hairMesh.geometry = M[me ? 'hair_gabri' : 'hair_lei_top'];
      const back = p.head.userData.back; if (!me && back && back.children[0] && M.hair_lei_back) back.children[0].geometry = M.hair_lei_back;
      if (M.head) { if (!M.head.userData.flipped) { const uv = M.head.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setY(i, 1 - uv.getY(i)); M.head.userData.flipped = true; } p.headMesh.geometry = M.head; p.headOv.geometry = M.head; } // the sculpted head keeps the painted-face UVs
      const tg = M[me ? 'torso_gabri' : 'torso_lei']; if (tg && p.torsoMesh) { if (!tg.userData.flipped) { const uv = tg.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setY(i, 1 - uv.getY(i)); tg.userData.flipped = true; } p.torsoMesh.geometry = tg; p.torsoMesh.scale.set(1, 1, 1); } // glTF UVs run top-down
      p.arms.forEach((a, k) => { if (M.hand) { a.hand.geometry = M.hand; a.hand.scale.set(k ? -1.05 : 1.05, 1.05, 1.05); a.th.visible = false; } if (M.sleeve) a.sl.geometry = M.sleeve; });
      for (const L of p.legs) { if (M.shorts_leg) L.th.geometry = M.shorts_leg; const sh = M[me ? 'shoe_gabri' : 'shoe_lei']; if (sh) { L.foot.geometry = sh; L.foot.material = shoeMat; L.foot.scale.set(1, 1, 1); } }
      p.model3d = !!M.hand; toonAll(p.P);
      if (M.hair_spiky) MODELS.hair_spiky = M.hair_spiky; if (p.noModel && p.cosId) wearBuiltIn(p, p.cosId); builtInHair(p); // rebuild the costume with the sculpted parts
    }
    done && done(true);
  }).catch(e => { console.warn('models', e); done && done(false); });
}


// ======================= KARTS (made in Blender: art/karts.py -> karts.json) =======================
// Original designs chosen in the garage. The spider is the built-in car; the others are loaded on demand and replace its
// body (seats, dash and livery included). Wheels, steering wheel, flames and the travellers stay where they are.
export const KARTS = ['spider', 'freccia', 'cocco', 'gelato', 'banana'];
const FLAMES_AT = { spider: [[-0.31, 0.33, -2.42], [0.31, 0.33, -2.42]], freccia: [[-0.12, 0.55, -2.38], [0.12, 0.55, -2.38]], cocco: [[-0.3, 0.4, -2.1], [0.3, 0.4, -2.1]], gelato: [[-0.45, 0.3, -2.44], [0.45, 0.3, -2.44]], banana: [[-0.28, 0.5, -2.3], [0.28, 0.5, -2.3]] };
const kartTrim = new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: 0.38, clearcoat: 0.6, clearcoatRoughness: 0.15 });
const kartGroups = {}; let kartGeo = null, kartLoading = null, kartWant = 'spider';
function wheelStyle(id) { // a wheel for each kart, built once per wheel
  const tyreM = tire, mk = (geo, m, x = 0) => { const o = new THREE.Mesh(geo, m); o.position.x = x; o.castShadow = true; return o; };
  return wheels.map(W => { if (W.styles[id]) return W.styles[id]; const g = new THREE.Group(), sx = Math.sign(W.x);
    if (id === 'freccia') { // wide racing slicks, orange rims, a lagoon stripe
      g.add(mk(new THREE.CylinderGeometry(0.37, 0.37, 0.4, 32).rotateZ(Math.PI / 2), tyreM));
      g.add(mk(new THREE.TorusGeometry(0.3, 0.09, 12, 36).rotateY(Math.PI / 2), tyreM, sx * 0.13));
      g.add(mk(new THREE.CylinderGeometry(0.23, 0.23, 0.41, 24).rotateZ(Math.PI / 2), std(0xff8a3d, 0.3, { metalness: 0.5 })));
      g.add(mk(new THREE.TorusGeometry(0.33, 0.012, 6, 40).rotateY(Math.PI / 2), std(0x2ec4b6, 0.4), sx * 0.205));
      for (let k = 0; k < 6; k++) { const b = mk(new THREE.BoxGeometry(0.03, 0.05, 0.4), std(0x22252b, 0.4), sx * 0.2); b.rotation.x = k / 6 * Math.PI; g.add(b); }
    } else if (id === 'cocco') { // fat balloon tyres on wooden hubs bound with rope
      g.add(mk(new THREE.TorusGeometry(0.25, 0.13, 16, 36).rotateY(Math.PI / 2), tyreM));
      g.add(mk(new THREE.CylinderGeometry(0.26, 0.26, 0.3, 24).rotateZ(Math.PI / 2), tyreM));
      g.add(mk(new THREE.CylinderGeometry(0.17, 0.17, 0.34, 20).rotateZ(Math.PI / 2), std(0x9a6a3a, 0.7)));
      g.add(mk(new THREE.TorusGeometry(0.17, 0.02, 6, 28).rotateY(Math.PI / 2), std(0xd9c27a, 0.8), sx * 0.17));
      g.add(mk(new THREE.CylinderGeometry(0.05, 0.05, 0.36, 10).rotateZ(Math.PI / 2), std(0x6b4426, 0.7)));
    } else if (id === 'banana') { // chunky tyres with cream rims dotted like banana seeds
      g.add(mk(new THREE.CylinderGeometry(0.36, 0.36, 0.32, 32).rotateZ(Math.PI / 2), tyreM));
      g.add(mk(new THREE.TorusGeometry(0.29, 0.075, 10, 36).rotateY(Math.PI / 2), tyreM, sx * 0.11));
      g.add(mk(new THREE.CylinderGeometry(0.22, 0.22, 0.33, 24).rotateZ(Math.PI / 2), std(0xfff1c8, 0.45)));
      for (let k = 0; k < 7; k++) { const a = k / 7 * Math.PI * 2, d = mk(new THREE.SphereGeometry(0.022, 8, 6), std(0x6b4a1e, 0.6), sx * 0.165); d.position.y = Math.sin(a) * 0.12; d.position.z = Math.cos(a) * 0.12; g.add(d); }
      g.add(mk(new THREE.CylinderGeometry(0.06, 0.06, 0.34, 12).rotateZ(Math.PI / 2), std(0xffd84a, 0.4)));
    } else { // whitewalls and a chrome dome hubcap
      g.add(mk(new THREE.CylinderGeometry(0.35, 0.35, 0.28, 32).rotateZ(Math.PI / 2), tyreM));
      g.add(mk(new THREE.TorusGeometry(0.29, 0.065, 10, 36).rotateY(Math.PI / 2), tyreM, sx * 0.1));
      g.add(mk(new THREE.TorusGeometry(0.255, 0.035, 8, 36).rotateY(Math.PI / 2), std(0xfbfaf4, 0.5), sx * 0.13));
      g.add(mk(new THREE.CylinderGeometry(0.2, 0.2, 0.29, 24).rotateZ(Math.PI / 2), std(0xfff1d8, 0.4)));
      const cap = mk(new THREE.SphereGeometry(0.13, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), chrome, sx * 0.14); cap.rotation.z = -sx * Math.PI / 2; g.add(cap);
    }
    g.visible = false; W.w.add(g); W.styles[id] = g; return g; });
}
function buildKart(id) {
  const g = new THREE.Group(); g.visible = false; car.add(g);
  const M = { paint, trim: kartTrim, chrome, glass };
  for (const part of ['paint', 'trim', 'chrome', 'glass']) { const geo = kartGeo[id + '_' + part]; if (!geo) continue; const m = new THREE.Mesh(geo, M[part]); m.castShadow = part !== 'glass'; m.receiveShadow = true; if (part === 'glass') m.renderOrder = 5; g.add(m); }
  toonAll(g); kartGroups[id] = g; return g;
}
function showKart(id) {
  const spider = id === 'spider' || !kartGeo;
  for (const c of body.children) if (c !== steeringWheel && !flames.includes(c)) c.visible = spider;
  for (const k in kartGroups) kartGroups[k].visible = false;
  if (!spider) (kartGroups[id] || buildKart(id)).visible = true;
  const styles = spider ? null : wheelStyle(id);
  wheels.forEach((W, i) => { W.base.visible = spider; W.cal.visible = spider; for (const k in W.styles) W.styles[k].visible = !!styles && W.styles[k] === styles[i]; });
  const fa = FLAMES_AT[spider ? 'spider' : id]; flames.forEach((f, i) => f.position.set(...fa[i]));
}
export function setKart(id, done) {
  kartWant = KARTS.includes(id) ? id : 'spider';
  if (kartWant === 'spider' || kartGeo) { showKart(kartWant); done && done(true); return; }
  if (!kartLoading) kartLoading = gltfModule('./karts.js').then(gl => { kartGeo = {}; gl.scene.traverse(o => { if (o.isMesh) kartGeo[o.name] = o.geometry; }); return true; }).catch(e => { console.warn('karts', e); kartLoading = null; return false; });
  kartLoading.then(ok => { showKart(ok ? kartWant : 'spider'); done && done(ok); });
}
