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

// ======================= CHARACTERS (cartoon, big heads) =======================
function shirtTex(base, flowers, leaves, seed) {
  return canvasTex(512, 512, (g, w, h) => {
    g.fillStyle = base; g.fillRect(0, 0, w, h); const R = rng(seed);
    for (let i = 0; i < 24; i++) { const x = R() * w, y = R() * h, a = R() * 6.28; g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = leaves[i % leaves.length]; g.beginPath(); g.ellipse(0, 0, 62, 17, 0, 0, 7); g.fill(); g.strokeStyle = 'rgba(255,255,255,.3)'; g.lineWidth = 2; g.beginPath(); g.moveTo(-58, 0); g.lineTo(58, 0); g.stroke(); g.restore(); }
    for (let i = 0; i < 18; i++) { const x = R() * w, y = R() * h, s = 15 + R() * 14; g.save(); g.translate(x, y); g.rotate(R() * 6); g.fillStyle = flowers[i % flowers.length]; for (let k = 0; k < 5; k++) { g.rotate(1.2566); g.beginPath(); g.ellipse(s * 0.9, 0, s, s * 0.6, 0, 0, 7); g.fill(); } g.fillStyle = '#ffe27a'; g.beginPath(); g.arc(0, 0, s * 0.3, 0, 7); g.fill(); g.restore(); }
  }, true);
}
const std = (c, r = 0.6, extra = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: r, ...extra });
// place an item on the head surface (head local frame, +z = face)
function surf(R, sc, ax, ay, off = 0) {
  const d = V3(Math.sin(ax) * Math.cos(ay), Math.sin(ay), Math.cos(ax) * Math.cos(ay));
  const p = V3(d.x * sc.x, d.y * sc.y, d.z * sc.z).multiplyScalar(R + off);
  const n = V3(d.x / sc.x, d.y / sc.y, d.z / sc.z).normalize();
  return { p, q: new THREE.Quaternion().setFromUnitVectors(Z, n) };
}
function feature(parent, geo, m, R, sc, ax, ay, off, s, rz = 0) {
  const { p, q } = surf(R, sc, ax, ay, off); const o = new THREE.Mesh(geo, m); o.position.copy(p); o.quaternion.copy(q); if (rz) o.quaternion.multiply(new THREE.Quaternion().setFromAxisAngle(Z, rz)); o.scale.set(...s); parent.add(o); return o;
}
function person(o) {
  const P = new THREE.Group(); P.position.set(o.x, 0.68, -0.38); car.add(P);
  const skin = std(o.skin, 0.55), shirt = std(0xffffff, 0.8, { map: o.shirt }), shorts = std(o.shorts, 0.85);
  const torso = new THREE.Group(); P.add(torso);
  add(new THREE.CapsuleGeometry(0.15, 0.16, 8, 18), shirt, 0, 0.24, 0, -0.08, 0, 0, 1, 1, 0.8, torso);
  add(SPH, skin, 0, 0.42, 0.075, 0, 0, 0, 0.06, 0.07, 0.03, torso);
  add(new THREE.CylinderGeometry(0.05, 0.055, 0.1, 12), skin, 0, 0.47, 0, 0, 0, 0, 1, 1, 1, torso);
  { const g = new THREE.SphereGeometry(0.028, 8, 6); for (let i = 0; i < 20; i++) { const a = i / 20 * Math.PI * 2; add(g, std(o.lei[i % o.lei.length]), Math.cos(a) * 0.15, 0.42 - Math.max(0, Math.sin(a)) * 0.08, Math.sin(a) * 0.11, 0, 0, 0, 1, 1, 1, torso); } }
  // head
  const head = new THREE.Group(); head.position.set(0, 0.73, 0.02); torso.add(head);
  const R = 0.25, sc = V3(1, 0.97, 0.94);
  add(SPH, skin, 0, 0, 0, 0, 0, 0, R * sc.x, R * sc.y, R * sc.z, head);
  add(SPH, skin, 0, -R * 0.42, R * 0.38, 0, 0, 0, R * 0.55, R * 0.4, R * 0.5, head); // cheeks/chin volume
  const white = std(0xffffff, 0.25), irisM = std(o.iris, 0.2), pupilM = std(0x0a0a0c, 0.2), shine = std(0xffffff, 0.1, { emissive: 0xffffff, emissiveIntensity: 0.6 });
  const eyes = [];
  for (const sx of [-1, 1]) {
    const e = new THREE.Group(); const { p, q } = surf(R, sc, sx * 0.36, 0.07, -0.02); e.position.copy(p); e.quaternion.copy(q); head.add(e);
    add(SPH, white, 0, 0, 0, 0, 0, 0, 0.048, 0.062 * o.eyeH, 0.022, e);
    const look = new THREE.Group(); e.add(look);
    add(SPH, irisM, 0, -0.004, 0.017, 0, 0, 0, 0.034, 0.042 * o.eyeH, 0.012, look);
    add(SPH, pupilM, 0, -0.004, 0.025, 0, 0, 0, 0.017, 0.022 * o.eyeH, 0.008, look);
    add(SPH, shine, 0.011, 0.014, 0.03, 0, 0, 0, 0.009, 0.009, 0.005, look);
    if (o.liner) { // winged eyeliner + lashes
      add(new THREE.TorusGeometry(0.049, 0.008, 6, 16, Math.PI * 0.8), pupilM, 0, 0.006, 0.012, 0, 0, Math.PI * 0.1, 1, 1.2 * o.eyeH, 1, e);
      add(new THREE.BoxGeometry(0.04, 0.012, 0.01), pupilM, sx * 0.06, 0.03, 0.006, 0, 0, sx * 0.5, 1, 1, 1, e);
    } else add(new THREE.TorusGeometry(0.049, 0.005, 6, 16, Math.PI * 0.8), std(0x7a5a3a), 0, 0.006, 0.012, 0, 0, Math.PI * 0.1, 1, 1.15 * o.eyeH, 1, e);
    eyes.push(look);
  }
  const browM = std(o.brow, 0.7);
  for (const sx of [-1, 1]) feature(head, new THREE.TorusGeometry(0.058, o.browW, 6, 14, 1.5), browM, R, sc, sx * 0.36, 0.3, 0.004, [1, 0.55, 1], (Math.PI - 1.5) / 2 + sx * o.browTilt);
  feature(head, SPH, std(o.skinDark, 0.5), R, sc, 0, -0.1, -0.004, [0.03, 0.026, 0.03]);
  const blush = new THREE.MeshBasicMaterial({ color: 0xff7a8a, transparent: true, opacity: 0.32, depthWrite: false });
  for (const sx of [-1, 1]) feature(head, new THREE.CircleGeometry(0.042, 18), blush, R, sc, sx * 0.56, -0.15, 0.006, [1, 0.75, 1]);
  o.mouth(head, R, sc);
  const hair = std(o.hair, o.hairR, { metalness: o.hairMetal || 0 }), hair2 = std(o.hair2, o.hairR);
  o.hairFn(head, hair, hair2, R);
  // arms + legs
  const cyl = new THREE.CylinderGeometry(1, 1, 1, 12);
  const mk = m => { const s = new THREE.Mesh(cyl, m); s.castShadow = true; P.add(s); return s; };
  const arms = [0, 1].map(() => ({ up: mk(shirt), lo: mk(skin), hand: add(SPH, skin, 0, 0, 0, 0, 0, 0, 0.055, 0.055, 0.055, P), elb: add(SPH, skin, 0, 0, 0, 0, 0, 0, 0.042, 0.042, 0.042, P), sh: add(SPH, shirt, 0, 0, 0, 0, 0, 0, 0.065, 0.065, 0.065, P) }));
  for (const x of [-0.08, 0.08]) { add(new THREE.CylinderGeometry(0.075, 0.07, 0.44, 12), shorts, x, 0.06, 0.24, Math.PI / 2 - 0.12, 0, 0, 1, 1, 1, P); add(new THREE.CylinderGeometry(0.05, 0.045, 0.4, 10), skin, x, -0.1, 0.52, 0.35, 0, 0, 1, 1, 1, P); }
  return { P, torso, head, arms, eyes, o, yaw: 0, tw: 0, wave: 0, cheer: 0 };
}
export const driver = person({
  x: 0.42, skin: 0xf2c4a4, skinDark: 0xe6a98a, iris: 0x3f86d6, eyeH: 1, brow: 0x8f6a35, browW: 0.012, browTilt: 0.05,
  hair: 0xe3b86d, hair2: 0xc2924a, hairR: 0.55, shorts: 0xeee6d2, lei: [0xffffff, 0xffd23f, 0xff7b3a],
  shirt: shirtTex('#1c2c5a', ['#ffffff', '#e0352b', '#ffd23f'], ['#2a7f8f', '#1f5f6e', '#3aa38c'], 7),
  mouth(head, R, sc) { // the signature kiss pout
    const lip = std(0xdc8585, 0.35);
    feature(head, new THREE.TorusGeometry(0.026, 0.017, 10, 20), lip, R, sc, 0, -0.36, 0.012, [1.1, 0.85, 1.1]);
    feature(head, SPH, std(0xb85f62, 0.5), R, sc, 0, -0.36, 0.02, [0.012, 0.009, 0.006]);
  },
  hairFn(head, hair, hair2, R) { // voluminous blond pompadour
    add(new THREE.SphereGeometry(R * 1.06, 36, 18, 0, Math.PI * 2, 0, 1.72), hair, 0, 0.0, -0.005, -0.5, 0, 0, 1, 0.98, 0.95, head);
    // swept-back volume rising from the hairline, highest at the front
    add(SPH, hair, 0, R * 0.74, R * 0.02, 0.3, 0, 0.05, R * 0.98, R * 0.5, R * 1.02, head);
    add(SPH, hair, R * 0.06, R * 0.92, R * 0.46, -0.4, 0, -0.12, R * 0.9, R * 0.4, R * 0.6, head);
    add(SPH, hair, -R * 0.42, R * 0.86, R * 0.5, -0.5, 0, 0.45, R * 0.42, R * 0.24, R * 0.46, head);
    add(SPH, hair2, R * 0.3, R * 0.98, R * 0.3, -0.3, 0, -0.3, R * 0.5, R * 0.3, R * 0.62, head);
    for (const sx of [-1, 1]) add(SPH, std(0xf2c4a4, 0.55), sx * R * 1.0, -R * 0.08, 0, 0, 0, 0, 0.03, 0.055, 0.04, head);
  },
});
export const passenger = person({
  x: -0.42, skin: 0xf3cfb7, skinDark: 0xe8b49a, iris: 0x3a2216, eyeH: 1.08, brow: 0x16100e, browW: 0.012, browTilt: -0.08, liner: true,
  hair: 0x16111a, hair2: 0x241c2a, hairR: 0.3, hairMetal: 0.1, shorts: 0x2b3b66, lei: [0xff4f81, 0xffffff, 0xd9206b],
  shirt: shirtTex('#78dcc4', ['#ffffff', '#ff5d8f', '#ffd23f'], ['#2f9e7a', '#1e7a62', '#5cc2a0'], 11),
  mouth(head, R, sc) { // red-lipped smile
    const lip = std(0xc4202f, 0.3);
    feature(head, new THREE.TorusGeometry(0.05, 0.015, 10, 20, Math.PI), lip, R, sc, 0, -0.3, 0.004, [1, 0.55, 1], Math.PI);
    feature(head, SPH, lip, R, sc, 0, -0.29, 0.006, [0.045, 0.011, 0.012]);
  },
  hairFn(head, hair, hair2, R) { // long straight black hair
    add(new THREE.SphereGeometry(R * 1.06, 36, 18, 0, Math.PI * 2, 0, 1.75), hair, 0, 0, -0.005, -0.56, 0, 0, 1, 0.98, 0.95, head);
    for (const sx of [-1, 1]) { add(SPH, hair, sx * R * 0.86, -R * 0.05, R * 0.22, 0, 0, sx * 0.08, R * 0.2, R * 0.95, R * 0.4, head); }
    add(new THREE.BoxGeometry(0.006, 0.08, 0.02), std(0xe9c6ae), -R * 0.12, R * 0.97, R * 0.2, -0.6, 0, 0, 1, 1, 1, head);
    const back = new THREE.Group(); back.position.set(0, 0.02, -0.01); head.add(back); head.userData.back = back;
    const curtain = add(new THREE.CylinderGeometry(R * 1.03, R * 1.22, 0.78, 32, 8, true, 0.95, Math.PI * 2 - 1.9), hair, 0, -0.36, -0.01, 0, 0, 0, 1, 1, 0.97, back);
    curtain.material = hair.clone(); curtain.material.side = THREE.DoubleSide;
    for (const sx of [-1, 1]) add(new THREE.CapsuleGeometry(0.05, 0.42, 6, 10), hair2, sx * R * 0.9, -0.3, R * 0.3, 0.1, 0, sx * 0.05, 1, 1, 0.55, back);
    const gold = std(0xffcf4a, 0.2, { metalness: 1 });
    for (const sx of [-1, 1]) { add(new THREE.OctahedronGeometry(0.024), gold, sx * R * 1.02, -R * 0.5, 0.02, 0, 0, 0.4, 1, 1, 0.5, head); add(new THREE.CylinderGeometry(0.004, 0.004, 0.06, 4), gold, sx * R * 1.02, -R * 0.36, 0.02, 0, 0, 0, 1, 1, 1, head); }
    const pet = std(0xff2d55, 0.5);
    for (let k = 0; k < 5; k++) { const a = k / 5 * 6.28; add(SPH, pet, -R * 0.98, R * 0.42 + Math.cos(a) * 0.04, Math.sin(a) * 0.04, 0, 0, 0, 0.014, 0.034, 0.034, head); }
    add(SPH, std(0xffd23f), -R * 1.0, R * 0.42, 0, 0, 0, 0, 0.015, 0.015, 0.015, head);
  },
});
const UP = V3(0, 1, 0), tv = V3(), sP = V3(), eP = V3(), hP = V3();
function limb(mesh, a, b, r) { tv.subVectors(b, a); const L = tv.length(); mesh.position.addVectors(a, b).multiplyScalar(0.5); mesh.quaternion.setFromUnitVectors(UP, tv.normalize()); mesh.scale.set(r, L, r); }
export function poseArms(p, t, wheelA) {
  for (let k = 0; k < 2; k++) {
    const sx = k ? -1 : 1, a = p.arms[k], c = Math.cos(p.tw), s = Math.sin(p.tw);
    const lx = sx * 0.19; sP.set(lx * c, 0.38, -lx * s);
    if (p === driver) {
      const ang = wheelA + (sx > 0 ? 0 : Math.PI);
      hP.set(Math.cos(ang) * 0.16, 0.30 + Math.sin(ang) * 0.16 * 0.88, 0.8 - Math.sin(ang) * 0.16 * 0.48);
      if (k === 1 && p.wave > 0.01) hP.lerp(V3(-0.36, 0.95 + Math.sin(t * 10) * 0.05, 0.05 + Math.sin(t * 9) * 0.12), p.wave);
      if (k === 1 && p.cheer > 0.01) hP.lerp(V3(-0.2, 1.05, 0.2), p.cheer);
    } else {
      hP.set(sx * 0.16, 0.12, 0.38);
      if (k === 1) hP.set(-0.3, 0.26, 0.18);
      if (k === 0 && p.wave > 0.01) hP.lerp(V3(0.08 + Math.sin(t * 9) * 0.14, 1.0, 0.1), p.wave);
      if (p.cheer > 0.01) hP.lerp(V3(sx * 0.3, 1.05, 0.15), p.cheer);
    }
    eP.addVectors(sP, hP).multiplyScalar(0.5).add(tv.set(sx * 0.09, -0.1, -0.05));
    limb(a.up, sP, eP, 0.052); limb(a.lo, eP, hP, 0.04); a.hand.position.copy(hP); a.elb.position.copy(eP); a.sh.position.copy(sP);
  }
}

// ======================= COCKATIELS =======================
function cockatiel(lutino) {
  const g = new THREE.Group(), bodyC = lutino ? 0xf3ecd2 : 0x8e8f93, wingC = lutino ? 0xf6f0da : 0x7c7d81;
  const bodyM = std(bodyC, 0.8), head = std(lutino ? 0xf7e26a : 0xf2d84f, 0.8), cheek = std(0xf07a2a), beak = std(0xd8c6b8), eye = std(0x111111, 0.2);
  const o = (geo, mm, x, y, z, rx, ry, rz, sx, sy, sz) => add(geo, mm, x, y, z, rx, ry, rz, sx, sy, sz, g);
  o(SPH, bodyM, 0, 0, 0, 0.1, 0, 0, 0.07, 0.075, 0.15);
  o(SPH, head, 0, 0.05, 0.13, 0, 0, 0, 0.058, 0.06, 0.06);
  for (const x of [-1, 1]) { o(SPH, cheek, x * 0.045, 0.035, 0.155, 0, 0, 0, 0.012, 0.018, 0.018); o(SPH, eye, x * 0.04, 0.065, 0.165, 0, 0, 0, 0.01, 0.01, 0.01); }
  o(new THREE.ConeGeometry(0.018, 0.04, 8), beak, 0, 0.035, 0.195, Math.PI / 2 + 0.4, 0, 0, 1, 1, 1);
  const cone = new THREE.ConeGeometry(0.012, 0.11, 6);
  for (let i = 0; i < 3; i++) o(cone, head, (i - 1) * 0.012, 0.135, 0.11 - i * 0.012, -0.6 - i * 0.12, 0, 0, 1, 1, 1);
  o(new THREE.ConeGeometry(0.035, 0.26, 6), std(lutino ? 0xf0e8c8 : 0x5d5e62), 0, -0.01, -0.25, -Math.PI / 2 + 0.15, 0, 0, 1, 1, 0.4);
  const ws = new THREE.Shape(); ws.moveTo(0, 0.05); ws.quadraticCurveTo(0.18, 0.06, 0.3, -0.08); ws.quadraticCurveTo(0.15, -0.1, 0, -0.08); ws.lineTo(0, 0.05);
  const wg = new THREE.ShapeGeometry(ws), wm = std(wingC, 0.8, { side: THREE.DoubleSide }), bar = std(0xffffff, 0.8, { side: THREE.DoubleSide });
  const wings = [-1, 1].map(sx => { const piv = new THREE.Group(); piv.position.set(sx * 0.05, 0.03, 0.02); g.add(piv); const w = new THREE.Mesh(wg, wm); w.rotation.x = -Math.PI / 2; w.scale.x = sx; w.castShadow = true; piv.add(w); const b = new THREE.Mesh(new THREE.PlaneGeometry(0.09, 0.03), bar); b.rotation.x = -Math.PI / 2; b.position.set(sx * 0.1, 0.002, 0); piv.add(b); return { piv, sx }; });
  g.scale.setScalar(2.4); g.userData.wings = wings; return g;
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
