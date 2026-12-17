// little low-poly passers-by who wave as the car goes past (body in one mesh, the waving arm in another)
import * as THREE from 'three';
const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.72 });
const BOXG = new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, 0).toNonIndexed(), BALLG = new THREE.SphereGeometry(1, 10, 8).toNonIndexed();
const V = new THREE.Vector3(), NN = new THREE.Vector3(), Q = new THREE.Quaternion(), CC = new THREE.Color();
function merge(parts) {
  const p = [], n = [], c = [];
  for (const [g, m, col] of parts) { const nm = new THREE.Matrix3().getNormalMatrix(m), P = g.attributes.position, N = g.attributes.normal; CC.set(col);
    for (let i = 0; i < P.count; i++) { V.fromBufferAttribute(P, i).applyMatrix4(m); NN.fromBufferAttribute(N, i).applyMatrix3(nm).normalize(); p.push(V.x, V.y, V.z); n.push(NN.x, NN.y, NN.z); c.push(CC.r, CC.g, CC.b); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.computeBoundingSphere(); return g;
}
const M4 = (x, y, z, sx, sy, sz) => new THREE.Matrix4().compose(V.set(x, y, z).clone(), Q, new THREE.Vector3(sx, sy, sz));
const SKIN = [0xf2c9a5, 0xd9a07a, 0xa8704b, 0x6e4a32, 0xf7d9c0, 0xc68b62], HAIR = [0x2a1d14, 0x5a3a22, 0xe2c27a, 0x1a1a1a, 0x8a4a2a, 0xcfcfcf, 0xb5652e];
const SHIRT = [0xffffff, 0xe8433a, 0x3f7fd8, 0xffcf3a, 0x3fae6a, 0xff8ab5, 0x1f2a44, 0xf08a24, 0x8e5fc9, 0x7fd0e8], PANTS = [0x2e3a55, 0x3b3b3b, 0xd9cfb0, 0x5a4632, 0x1f2a3a, 0x6f7f9a];
export function makePerson(r, beach = false) {
  const pick = a => a[(r() * a.length) | 0], skin = pick(SKIN), hair = pick(HAIR), shirt = beach && r() < 0.4 ? skin : pick(SHIRT), pants = beach ? pick(SHIRT) : pick(PANTS), legs = beach ? skin : pants;
  const sc = 0.88 + r() * 0.22, long = r() < 0.45;
  const parts = [
    [BOXG, M4(-0.11, 0.06, 0, 0.16, 0.78, 0.19), legs], [BOXG, M4(0.11, 0.06, 0, 0.16, 0.78, 0.19), legs],
    [BOXG, M4(-0.11, 0, 0.03, 0.17, 0.08, 0.3), beach ? skin : 0x2a2420], [BOXG, M4(0.11, 0, 0.03, 0.17, 0.08, 0.3), beach ? skin : 0x2a2420],
    [BOXG, M4(0, 0.74, 0, 0.42, 0.24, 0.24), pants], [BOXG, M4(0, 0.95, 0, 0.46, 0.58, 0.26), shirt],
    [BOXG, M4(0, 1.5, 0, 0.12, 0.09, 0.12), skin], [BALLG, M4(0, 1.71, 0, 0.15, 0.17, 0.155), skin],
    [BALLG, M4(0, 1.77, -0.02, 0.162, 0.125, 0.165), hair], [BOXG, M4(0, long ? 1.38 : 1.6, -0.1, 0.3, long ? 0.4 : 0.16, 0.08), hair],
    [BOXG, M4(-0.3, 0.9, 0, 0.12, 0.6, 0.13), shirt], [BALLG, M4(-0.3, 0.88, 0, 0.07, 0.07, 0.07), skin],
    [BALLG, M4(-0.055, 1.73, 0.135, 0.022, 0.026, 0.01), 0x1a1410], [BALLG, M4(0.055, 1.73, 0.135, 0.022, 0.026, 0.01), 0x1a1410], // eyes
  ];
  const g = new THREE.Group(), bm = new THREE.Mesh(merge(parts), mat); bm.castShadow = true; g.add(bm);
  const arm = new THREE.Mesh(merge([[BOXG, M4(-0.06, -0.6, -0.065, 0.12, 0.6, 0.13), shirt], [BALLG, M4(0, -0.62, 0, 0.075, 0.075, 0.075), skin]]), mat); arm.position.set(0.3, 1.5, 0); arm.rotation.order = 'YXZ'; arm.castShadow = true; g.add(arm);
  g.scale.setScalar(sc); g.userData.arm = arm; g.userData.ph = r() * 6.28; return g;
}
// face the road from side sd (+1 = left of the road)
export function facingRoad(h, sd) { return Math.atan2(-sd * Math.cos(h), sd * Math.sin(h)); }
