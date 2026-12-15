import * as THREE from 'three';
import { scene, C, rng, sstep } from './core.js';
import { canvasTex, Builder, mat4 } from './world.js';

const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const Z = V3(0, 0, 1);
function add(geo, m, x, y, z, rx = 0, ry = 0, rz = 0, sx = 1, sy = sx, sz = sx, parent) { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.rotation.set(rx, ry, rz); o.scale.set(sx, sy, sz); o.castShadow = true; o.receiveShadow = true; parent.add(o); return o; }
const SPH = new THREE.SphereGeometry(1, 28, 20);

// ======================= CAR =======================
const paint = new THREE.MeshPhysicalMaterial({ color: 0x9e0008, metalness: 0.3, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.03, envMapIntensity: 0.6 });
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
  const W = 1.7, eg = new THREE.ExtrudeGeometry(sh, { depth: W, bevelEnabled: true, bevelThickness: 0.1, bevelSize: 0.08, bevelSegments: 5, curveSegments: 4 });
  eg.rotateY(-Math.PI / 2); eg.translate(W / 2, 0, 0); B(eg, paint, 0, 0, 0);
  const ds = new THREE.Shape(); ds.moveTo(0.85, 0.55); ds.lineTo(0.85, 0.83); ds.quadraticCurveTo(0, 0.8, -0.98, 0.84); ds.lineTo(-0.98, 0.55);
  for (const x of [0.83, -0.95]) { const dg = new THREE.ExtrudeGeometry(ds, { depth: 0.12, bevelEnabled: true, bevelThickness: 0.03, bevelSize: 0.03, bevelSegments: 2 }); dg.rotateY(-Math.PI / 2); dg.translate(x + 0.12, 0, 0); B(dg, paint, 0, 0, 0); }
  for (const x of [-0.86, 0.86]) { B(SPH, paint, x * 0.97, 0.5, 1.38, 0, 0, 0, 0.16, 0.27, 0.74); B(SPH, paint, x * 0.98, 0.53, -1.36, 0, 0, 0, 0.18, 0.31, 0.86); B(new THREE.BoxGeometry(0.03, 0.12, 0.5), black, x * 1.075, 0.5, -0.4); }
  for (const x of [-0.42, 0.42]) B(SPH, paint, x, 0.84, -1.3, 0, 0, 0, 0.2, 0.12, 0.62);
  const stripe = new THREE.MeshPhysicalMaterial({ color: 0xf6f4ee, roughness: 0.3, clearcoat: 1 });
  for (const x of [-0.13, 0.13]) { B(new THREE.BoxGeometry(0.12, 0.01, 1.4), stripe, x, 0.775, 1.55, -0.12); B(new THREE.BoxGeometry(0.12, 0.01, 1.2), stripe, x, 0.885, -1.55, 0.03); }
  B(new THREE.BoxGeometry(1.62, 0.06, 1.8), black, 0, 0.58, -0.08);
  B(new THREE.BoxGeometry(1.6, 0.22, 0.32), black, 0, 0.76, 0.72);
  for (const x of [-0.42, 0.42]) { B(new THREE.BoxGeometry(0.5, 0.14, 0.55), leather, x, 0.66, -0.35); B(new THREE.BoxGeometry(0.46, 0.4, 0.12), leather, x, 0.85, -0.66, -0.22); }
  steeringWheel = new THREE.Group(); steeringWheel.position.set(0.42, 0.98, 0.42); steeringWheel.rotation.x = -0.5; body.add(steeringWheel);
  add(new THREE.TorusGeometry(0.17, 0.024, 8, 28), black, 0, 0, 0, 0, 0, 0, 1, 1, 1, steeringWheel);
  add(new THREE.BoxGeometry(0.32, 0.03, 0.02), chrome, 0, 0, 0, 0, 0, 0, 1, 1, 1, steeringWheel);
  B(new THREE.CylinderGeometry(0.02, 0.02, 0.3, 6), black, 0.42, 0.92, 0.52, 1.1, 0, 0);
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
  B(new THREE.BoxGeometry(1.5, 0.04, 0.22), black, 0, 0.92, -2.1, 0.15);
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
  const tg = new THREE.CylinderGeometry(0.36, 0.36, 0.3, 32); tg.rotateZ(Math.PI / 2);
  const side = new THREE.TorusGeometry(0.3, 0.06, 10, 32); side.rotateY(Math.PI / 2);
  const rg = new THREE.CylinderGeometry(0.24, 0.24, 0.31, 24); rg.rotateZ(Math.PI / 2);
  for (const [x, z] of [[0.86, 1.4], [-0.86, 1.4], [0.88, -1.38], [-0.88, -1.38]]) {
    const piv = new THREE.Group(); piv.position.set(x, 0.36, z); car.add(piv);
    const w = new THREE.Group(); piv.add(w);
    add(tg, tire, 0, 0, 0, 0, 0, 0, 1, 1, 1, w); add(side, tire, Math.sign(x) * 0.1, 0, 0, 0, 0, 0, 1, 1, 1, w); add(rg, chrome, 0, 0, 0, 0, 0, 0, 1, 1, 1, w);
    for (let k = 0; k < 5; k++) add(new THREE.BoxGeometry(0.06, 0.05, 0.44), chrome, Math.sign(x) * 0.1, 0, 0, k / 5 * Math.PI, 0, 0, 1, 1, 1, w);
    add(new THREE.CylinderGeometry(0.07, 0.07, 0.33, 12).rotateZ(Math.PI / 2), paint, 0, 0, 0, 0, 0, 0, 1, 1, 1, w);
    wheels.push({ piv, w, front: z > 0, x, z });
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
function onFace(parent, R, sc, ax, ay, off) { const { p, q } = surf(R, sc, ax, ay, off); const g = new THREE.Group(); g.position.copy(p); g.quaternion.copy(q); parent.add(g); return g; }
const torsoGeo = (() => { const pts = [[0.001, 0], [0.13, 0], [0.15, 0.06], [0.142, 0.16], [0.158, 0.3], [0.178, 0.385], [0.15, 0.445], [0.075, 0.48], [0.001, 0.49]].map(([r, y]) => new THREE.Vector2(r, y)); const g = new THREE.LatheGeometry(pts, 28); return g; })();
function grin(head, R, sc, lipCol, ay) { // open happy mouth, shown when cheering/waving
  const g = onFace(head, R, sc, 0, ay, 0.004);
  add(new THREE.CircleGeometry(0.068, 24, Math.PI, Math.PI), std(0x5e1a20, 0.6), 0, 0.012, 0, 0, 0, 0, 1, 0.9, 1, g);
  add(new THREE.BoxGeometry(0.11, 0.02, 0.004), std(0xffffff, 0.3), 0, 0.004, 0.003, 0, 0, 0, 1, 1, 1, g);
  add(new THREE.CircleGeometry(0.03, 16), std(0xe0606a, 0.5), 0, -0.035, 0.002, 0, 0, 0, 1.2, 0.6, 1, g);
  add(new THREE.TorusGeometry(0.068, 0.009, 6, 20, Math.PI), std(lipCol, 0.35), 0, 0.012, 0.002, 0, 0, Math.PI, 1, 0.9, 1, g);
  g.visible = false; return g;
}
function person(o) {
  const P = new THREE.Group(); P.position.set(o.x, 0.66, -0.38); car.add(P);
  const skin = std(o.skin, 0.5), top = std(0xffffff, 0.75, { map: o.shirt }), solid = std(o.solid, 0.7), shorts = std(o.shorts, 0.85);
  o.shirt.repeat.set(2, 1.2);
  const torso = new THREE.Group(); P.add(torso);
  add(torsoGeo, top, 0, 0, 0, -0.06, 0, 0, 1, 1, 0.8, torso);
  add(new THREE.CylinderGeometry(0.05, 0.056, 0.1, 14), skin, 0, 0.5, 0, 0, 0, 0, 1, 1, 1, torso);
  o.outfit(torso, skin, top, solid);
  // head
  const head = new THREE.Group(); head.position.set(0, 0.79, 0.02); torso.add(head);
  const R = 0.275, sc = V3(1, 0.96, 0.93);
  add(SPH, skin, 0, 0, 0, 0, 0, 0, R * sc.x, R * sc.y, R * sc.z, head);
  add(SPH, skin, 0, -R * 0.45, R * 0.36, 0, 0, 0, R * 0.58, R * 0.42, R * 0.52, head);
  const white = std(0xffffff, 0.2), irisM = std(o.iris, 0.2), pupilM = std(0x0a0a0c, 0.2), shine = std(0xffffff, 0.1, { emissive: 0xffffff, emissiveIntensity: 0.7 });
  const eyes = [];
  for (const sx of [-1, 1]) {
    const e = onFace(head, R, sc, sx * 0.3, 0.06, -0.018);
    add(SPH, white, 0, 0, 0, 0, 0, 0, 0.046, 0.072 * o.eyeH, 0.02, e);
    const look = new THREE.Group(); e.add(look);
    add(SPH, irisM, 0, -0.008, 0.015, 0, 0, 0, 0.035, 0.052 * o.eyeH, 0.01, look);
    add(SPH, pupilM, 0, -0.01, 0.022, 0, 0, 0, 0.018, 0.028 * o.eyeH, 0.007, look);
    add(SPH, shine, 0.012, 0.012, 0.027, 0, 0, 0, 0.01, 0.012, 0.004, look);
    add(SPH, shine, -0.01, -0.024, 0.026, 0, 0, 0, 0.005, 0.005, 0.003, look);
    add(new THREE.TorusGeometry(0.047, o.liner ? 0.009 : 0.006, 6, 18, Math.PI * 0.85), o.liner ? pupilM : std(0x6a4c30), 0, 0.012 * o.eyeH, 0.008, 0, 0, Math.PI * 0.075, 1, 1.45 * o.eyeH, 1, e);
    if (o.liner) { add(new THREE.BoxGeometry(0.042, 0.013, 0.01), pupilM, sx * 0.055, 0.05, 0.004, 0, 0, sx * 0.55, 1, 1, 1, e); for (let k = 0; k < 3; k++) add(new THREE.BoxGeometry(0.004, 0.022, 0.004), pupilM, sx * (0.012 + k * 0.016), 0.078, 0.004, 0, 0, sx * (0.3 + k * 0.25), 1, 1, 1, e); }
    eyes.push(look);
  }
  const browM = std(o.brow, 0.7);
  for (const sx of [-1, 1]) feature(head, new THREE.TorusGeometry(0.06, o.browW, 6, 16, 1.5), browM, R, sc, sx * 0.31, 0.32, 0.004, [1, 0.5, 1], (Math.PI - 1.5) / 2 + sx * o.browTilt);
  feature(head, SPH, std(o.skinDark, 0.45), R, sc, 0, -0.1, -0.006, [0.042, 0.034, 0.04]);
  const blush = new THREE.MeshBasicMaterial({ color: 0xff7a8a, transparent: true, opacity: 0.35, depthWrite: false });
  for (const sx of [-1, 1]) feature(head, new THREE.CircleGeometry(0.045, 18), blush, R, sc, sx * 0.52, -0.17, 0.007, [1, 0.72, 1]);
  const mouth = o.mouth(head, R, sc), open = grin(head, R, sc, o.lip, -0.33);
  const hair = std(o.hair, o.hairR, { metalness: o.hairMetal || 0 }), hair2 = std(o.hair2, o.hairR);
  o.hairFn(head, hair, hair2, R);
  // arms + legs
  const cyl = new THREE.CylinderGeometry(1, 1, 1, 12);
  const mk = m => { const s = new THREE.Mesh(cyl, m); s.castShadow = true; P.add(s); return s; };
  const arms = [0, 1].map(() => ({ up: mk(top), lo: mk(skin), hand: add(SPH, skin, 0, 0, 0, 0, 0, 0, 0.058, 0.058, 0.058, P), elb: add(SPH, skin, 0, 0, 0, 0, 0, 0, 0.042, 0.042, 0.042, P), sh: add(SPH, top, 0, 0, 0, 0, 0, 0, o.sleeve, o.sleeve, o.sleeve, P) }));
  for (const x of [-0.08, 0.08]) { add(new THREE.CylinderGeometry(0.08, 0.075, 0.44, 12), shorts, x, 0.06, 0.24, Math.PI / 2 - 0.12, 0, 0, 1, 1, 1, P); add(new THREE.CylinderGeometry(0.05, 0.045, 0.4, 10), skin, x, -0.1, 0.52, 0.35, 0, 0, 1, 1, 1, P); }
  const p = { P, torso, head, arms, eyes, o, yaw: 0, tw: 0, wave: 0, cheer: 0 };
  p.setGrin = on => { mouth.visible = !on; open.visible = on; };
  return p;
}
export const driver = person({
  x: 0.42, skin: 0xf2c4a4, skinDark: 0xe8a888, iris: 0x2f7fe0, eyeH: 1, brow: 0x8f6a35, browW: 0.013, browTilt: 0.05, lip: 0xd77a7a, sleeve: 0.072,
  hair: 0xe5ba6e, hair2: 0xc89a50, hairR: 0.5, shorts: 0xd8c49a, solid: 0x16224a,
  shirt: tropicalTex('#17244d', ['#ff4b4b', '#ffffff', '#ffb03a'], ['#1f7d74', '#2a9a7c', '#145a63'], '#ffe6a8', 7),
  outfit(t, skin, top, solid) { // open Hawaiian shirt over a white tank, shell necklace, sunglasses hooked on the tank
    const tank = std(0xf7f7f2, 0.8);
    const v = new THREE.Shape(); v.moveTo(-0.085, 0.47); v.lineTo(0.085, 0.47); v.lineTo(0, 0.25); v.lineTo(-0.085, 0.47);
    add(new THREE.ShapeGeometry(v), tank, 0, 0, 0.128, -0.12, 0, 0, 1, 1, 1, t);
    for (const sx of [-1, 1]) { const l = new THREE.Shape(); l.moveTo(sx * 0.08, 0.475); l.lineTo(sx * 0.16, 0.44); l.lineTo(sx * 0.03, 0.27); l.lineTo(sx * 0.075, 0.42); const g = new THREE.ExtrudeGeometry(l, { depth: 0.012, bevelEnabled: false }); add(g, solid, 0, 0, 0.122, -0.14, 0, 0, 1, 1, 1, t); }
    for (let i = 0; i < 3; i++) add(SPH, std(0xf2efe6, 0.3), 0.075 - i * 0.012, 0.22 - i * 0.07 + 0.02, 0.135 - i * 0.004, 0, 0, 0, 0.011, 0.011, 0.006, t);
    for (let i = 0; i < 18; i++) { const a = Math.PI * (0.05 + i / 17 * 0.9); add(SPH, std(i % 3 ? 0xf5efe0 : 0xd9b48a, 0.4), Math.cos(a) * 0.085, 0.47 - Math.sin(a) * 0.07, 0.07 + Math.sin(a) * 0.06, 0, 0, 0, 0.014, 0.012, 0.012, t); }
    const lens = std(0x15171c, 0.08, { metalness: 0.6 });
    for (const sx of [-1, 1]) add(SPH, lens, sx * 0.026, 0.33, 0.14, 0.2, 0, 0, 0.024, 0.018, 0.006, t);
    add(new THREE.BoxGeometry(0.02, 0.004, 0.004), std(0xd4af37, 0.2, { metalness: 1 }), 0, 0.338, 0.142, 0, 0, 0, 1, 1, 1, t);
  },
  mouth(head, R, sc) { // the signature kiss pout
    const g = onFace(head, R, sc, 0, -0.36, 0.012);
    add(new THREE.TorusGeometry(0.028, 0.018, 10, 20), std(0xd77a7a, 0.32), 0, 0, 0, 0, 0, 0, 1.1, 0.85, 1.1, g);
    add(SPH, std(0xb05a5e, 0.5), 0, 0, 0.008, 0, 0, 0, 0.012, 0.009, 0.006, g);
    return g;
  },
  hairFn(head, hair, hair2, R) { // swept-back blond pompadour
    add(new THREE.SphereGeometry(R * 1.06, 36, 18, 0, Math.PI * 2, 0, 1.72), hair, 0, 0.0, -0.005, -0.5, 0, 0, 1, 0.98, 0.95, head);
    add(SPH, hair, 0, R * 0.74, R * 0.02, 0.3, 0, 0.05, R * 0.98, R * 0.5, R * 1.02, head);
    add(SPH, hair, R * 0.06, R * 0.92, R * 0.46, -0.4, 0, -0.12, R * 0.9, R * 0.4, R * 0.6, head);
    add(SPH, hair, -R * 0.42, R * 0.86, R * 0.5, -0.5, 0, 0.45, R * 0.42, R * 0.24, R * 0.46, head);
    add(SPH, hair2, R * 0.3, R * 0.98, R * 0.3, -0.3, 0, -0.3, R * 0.5, R * 0.3, R * 0.62, head);
    for (let i = 0; i < 4; i++) add(new THREE.TorusGeometry(R * (0.55 + i * 0.1), 0.006, 4, 20, 1.6), hair2, R * 0.05, R * (0.9 - i * 0.06), -R * (0.2 + i * 0.12), Math.PI / 2 - 0.4, 0, 0.75, 1, 1, 1, head);
    for (const sx of [-1, 1]) add(SPH, std(0xf2c4a4, 0.5), sx * R * 1.0, -R * 0.08, 0, 0, 0, 0, 0.032, 0.058, 0.042, head);
  },
});
export const passenger = person({
  x: -0.42, skin: 0xf3cfb7, skinDark: 0xeab49a, iris: 0x4a2a18, eyeH: 1.1, brow: 0x16100e, browW: 0.014, browTilt: -0.08, liner: true, lip: 0xc4202f, sleeve: 0.085,
  hair: 0x16111a, hair2: 0x2a2030, hairR: 0.28, hairMetal: 0.12, shorts: 0xf4f0e6, solid: 0x5cc9ad,
  shirt: tropicalTex('#7fe0c6', ['#ff4f7e', '#ffffff', '#ffb3c8'], ['#2a9a78', '#1f7a63', '#4cc29a'], '#fff1c2', 11),
  outfit(t, skin, top) { // floral top with a ruffled neckline, flower lei
    add(SPH, skin, 0, 0.44, 0.07, 0, 0, 0, 0.075, 0.05, 0.04, t);
    const ruf = std(0xffffff, 0.7);
    for (let i = 0; i < 22; i++) { const a = i / 22 * Math.PI * 2; add(SPH, ruf, Math.cos(a) * 0.135, 0.405 + (Math.sin(a) > 0 ? -0.02 : 0.015), Math.sin(a) * 0.108, 0, 0, 0, 0.026, 0.02, 0.026, t); }
    const pet = [0xff4f81, 0xffffff, 0xff9ab8, 0xffd23f];
    for (let i = 0; i < 16; i++) { const a = Math.PI * (0.08 + i / 15 * 0.84); add(SPH, std(pet[i % 4], 0.6), Math.cos(a) * 0.1, 0.4 - Math.sin(a) * 0.09, 0.08 + Math.sin(a) * 0.07, 0, 0, 0, 0.026, 0.022, 0.02, t); }
    add(new THREE.TorusGeometry(0.15, 0.012, 6, 28), std(0xff4f81, 0.5), 0, 0.1, 0, Math.PI / 2, 0, 0, 1, 1, 0.8, t);
  },
  mouth(head, R, sc) { // red-lipped smile
    const g = new THREE.Group(); head.add(g); const lip = std(0xc4202f, 0.28);
    feature(g, new THREE.TorusGeometry(0.055, 0.016, 10, 20, Math.PI), lip, R, sc, 0, -0.31, 0.004, [1, 0.55, 1], Math.PI);
    feature(g, SPH, lip, R, sc, 0, -0.295, 0.006, [0.048, 0.012, 0.012]);
    return g;
  },
  hairFn(head, hair, hair2, R) { // long straight black hair, cat-eye sunglasses on top, hibiscus
    add(new THREE.SphereGeometry(R * 1.06, 36, 18, 0, Math.PI * 2, 0, 1.75), hair, 0, 0, -0.005, -0.56, 0, 0, 1, 0.98, 0.95, head);
    for (const sx of [-1, 1]) add(SPH, hair, sx * R * 0.86, -R * 0.05, R * 0.22, 0, 0, sx * 0.08, R * 0.2, R * 0.95, R * 0.4, head);
    add(new THREE.BoxGeometry(0.006, 0.08, 0.02), std(0xe9c6ae), -R * 0.12, R * 0.97, R * 0.2, -0.6, 0, 0, 1, 1, 1, head);
    const back = new THREE.Group(); back.position.set(0, 0.02, -0.01); head.add(back); head.userData.back = back;
    const curtain = add(new THREE.CylinderGeometry(R * 1.03, R * 1.22, 0.82, 32, 8, true, 0.95, Math.PI * 2 - 1.9), hair, 0, -0.38, -0.01, 0, 0, 0, 1, 1, 0.97, back);
    curtain.material = hair.clone(); curtain.material.side = THREE.DoubleSide;
    for (const sx of [-1, 1]) add(new THREE.CapsuleGeometry(0.05, 0.44, 6, 10), hair2, sx * R * 0.9, -0.32, R * 0.3, 0.1, 0, sx * 0.05, 1, 1, 0.55, back);
    const gold = std(0xffcf4a, 0.2, { metalness: 1 });
    for (const sx of [-1, 1]) { add(new THREE.OctahedronGeometry(0.026), gold, sx * R * 1.02, -R * 0.5, 0.02, 0, 0, 0.4, 1, 1, 0.5, head); add(new THREE.CylinderGeometry(0.004, 0.004, 0.06, 4), gold, sx * R * 1.02, -R * 0.36, 0.02, 0, 0, 0, 1, 1, 1, head); }
    const frame = std(0xff5c93, 0.3), lens = std(0x2a1a2a, 0.05, { metalness: 0.5 });
    const gl = new THREE.Group(); gl.position.set(0, R * 0.98, R * 0.32); gl.rotation.x = -1.0; head.add(gl);
    for (const sx of [-1, 1]) { add(SPH, lens, sx * 0.055, 0, 0, 0, 0, sx * 0.25, 0.05, 0.032, 0.008, gl); add(new THREE.TorusGeometry(0.048, 0.008, 6, 20), frame, sx * 0.055, 0, 0.002, 0, 0, sx * 0.25, 1.05, 0.7, 1, gl); }
    add(new THREE.BoxGeometry(0.03, 0.008, 0.008), frame, 0, 0.006, 0, 0, 0, 0, 1, 1, 1, gl);
    const pet = std(0xff2d55, 0.5);
    for (let k = 0; k < 5; k++) { const a = k / 5 * 6.28; add(SPH, pet, -R * 0.98, R * 0.42 + Math.cos(a) * 0.045, Math.sin(a) * 0.045, 0, 0, 0, 0.014, 0.038, 0.038, head); }
    add(SPH, std(0xffd23f), -R * 1.0, R * 0.42, 0, 0, 0, 0, 0.016, 0.016, 0.016, head);
  },
});
const UP = V3(0, 1, 0), tv = V3(), sP = V3(), eP = V3(), hP = V3();
function limb(mesh, a, b, r) { tv.subVectors(b, a); const L = tv.length(); mesh.position.addVectors(a, b).multiplyScalar(0.5); mesh.quaternion.setFromUnitVectors(UP, tv.normalize()); mesh.scale.set(r, L, r); }
export function poseArms(p, t, wheelA) {
  for (let k = 0; k < 2; k++) {
    const sx = k ? -1 : 1, a = p.arms[k], c = Math.cos(p.tw), s = Math.sin(p.tw);
    const lx = sx * 0.19; sP.set(lx * c, 0.4, -lx * s);
    if (p === driver) {
      const ang = wheelA + (sx > 0 ? 0 : Math.PI);
      hP.set(Math.cos(ang) * 0.16, 0.32 + Math.sin(ang) * 0.16 * 0.88, 0.8 - Math.sin(ang) * 0.16 * 0.48);
      if (k === 1 && p.wave > 0.01) hP.lerp(V3(-0.36, 1.0 + Math.sin(t * 10) * 0.05, 0.05 + Math.sin(t * 9) * 0.12), p.wave);
      if (k === 1 && p.cheer > 0.01) hP.lerp(V3(-0.2, 1.1, 0.2), p.cheer);
    } else {
      hP.set(sx * 0.16, 0.14, 0.38);
      if (k === 1) hP.set(-0.3, 0.28, 0.18);
      if (k === 0 && p.wave > 0.01) hP.lerp(V3(0.08 + Math.sin(t * 9) * 0.14, 1.05, 0.1), p.wave);
      if (p.cheer > 0.01) hP.lerp(V3(sx * 0.3, 1.1, 0.15), p.cheer);
    }
    eP.addVectors(sP, hP).multiplyScalar(0.5).add(tv.set(sx * 0.09, -0.1, -0.05));
    limb(a.up, sP, eP, 0.055); limb(a.lo, eP, hP, 0.042); a.hand.position.copy(hP); a.elb.position.copy(eP); a.sh.position.copy(sP);
  }
  p.setGrin(p.wave > 0.3 || p.cheer > 0.3);
}

// ======================= COCKATIELS (more natural) =======================
const featherGeo = (() => { const s = new THREE.Shape(); s.moveTo(0, 0); s.quadraticCurveTo(0.5, 0.25, 0.42, 0.82); s.quadraticCurveTo(0.05, 1.08, -0.28, 0.85); s.quadraticCurveTo(-0.5, 0.3, 0, 0); const g = new THREE.ShapeGeometry(s, 6); g.rotateX(-Math.PI / 2); return g; })(); // unit feather along -z
function cockatiel(lutino) {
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
  g.scale.setScalar(2.0); g.userData.wings = wings; return g;
}
export const birds = [];
for (let i = 0; i < 7; i++) { const b = cockatiel(i % 2 === 0); scene.add(b); b.userData.p = { R: 3.5 + Math.random() * 5, w: 0.25 + Math.random() * 0.35, ph: Math.random() * 6.28, hy: 3 + Math.random() * 3.5, fz: -2 + Math.random() * 10, fl: 9 + Math.random() * 6, dir: Math.random() < 0.5 ? -1 : 1 }; birds.push(b); }

// ======================= DOLPHINS =======================
function dolphin() {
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
export function emit(pos, vel, color, size, life, additive = true, grav = 9.8) {
  let s = parts.find(p => !p.visible);
  if (!s) { if (parts.length > 260) return; s = new THREE.Sprite(new THREE.SpriteMaterial({ map: dotTex, transparent: true, depthWrite: false, toneMapped: false })); scene.add(s); parts.push(s); }
  s.visible = true; s.material.color.set(color); s.material.blending = additive ? THREE.AdditiveBlending : THREE.NormalBlending;
  s.position.copy(pos); s.userData = { v: vel.clone(), life, max: life, size, grav }; s.scale.setScalar(size);
}
export function updateParts(dt) {
  for (const s of parts) { if (!s.visible) continue; const u = s.userData; u.life -= dt; if (u.life <= 0) { s.visible = false; continue; } u.v.y -= u.grav * dt; s.position.addScaledVector(u.v, dt); const k = u.life / u.max; s.material.opacity = k; s.scale.setScalar(u.size * (0.6 + 0.8 * (1 - k))); }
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
export function makeMillet() { const g = new THREE.Group(); const m = new THREE.Mesh(milletGeo, milletMat); m.castShadow = true; m.userData.keep = true; m.scale.setScalar(1.5); g.add(m); const s = new THREE.Sprite(glowMat); s.scale.setScalar(1.6); g.add(s); return g; }
export const padTex = canvasTex(256, 320, (g, w, h) => {
  g.fillStyle = 'rgba(255,140,20,.35)'; g.fillRect(0, 0, w, h);
  g.strokeStyle = '#fff3b0'; g.lineWidth = 10; g.strokeRect(5, 5, w - 10, h - 10);
  for (let i = 0; i < 3; i++) { const y = 40 + i * 100; const gr = g.createLinearGradient(0, y, 0, y + 80); gr.addColorStop(0, '#ffd23f'); gr.addColorStop(1, '#ff6a00'); g.fillStyle = gr; g.beginPath(); g.moveTo(30, y); g.lineTo(128, y + 70); g.lineTo(226, y); g.lineTo(226, y + 30); g.lineTo(128, y + 100); g.lineTo(30, y + 30); g.fill(); }
}, true);
padTex.wrapS = THREE.ClampToEdgeWrapping;
const padMat = new THREE.MeshBasicMaterial({ map: padTex, transparent: true, depthWrite: false, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -4 });
const padGeo = new THREE.PlaneGeometry(3.0, 4.0).rotateX(-Math.PI / 2);
export function makePad() { const m = new THREE.Mesh(padGeo, padMat); m.userData.keep = true; return m; }
