import * as THREE from 'three';
import { renderer, scene, C, rng, vnoise, fbm, lerp, clamp, sstep, isMobile, DS, PX, PZ, PH, ensure, pathAt, worldAt, roadY, heightAt, beachW, ROAD_HW, ROMA_L, CHASM, chasmChunk, chasmK, seaDip, hillY, THEME, inStairs, flatAt, duneK, tunnelsIn, inTunnel, normalFrom, squashU, GFX, isStrada, padK, lavaU } from './core.js';
import { makePerson, facingRoad } from './people.js';
import { RWS, wetMat, stradaRoad, cittaChunk, desertoChunk, neveChunk, vulcanoChunk, horizon, horizonFor, nightLevel } from './strade.js';
import { romaChunk, romaPark, romaNight } from './roma.js';
import { Isola, VERDE, isolaReady, isolaBoat } from './isola.js';
const RD = ROAD_HW - 4.75;

const ANISO = renderer.capabilities.getMaxAnisotropy();
export function canvasTex(w, h, draw, rep = false, srgb = true) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = ANISO;
  if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping;
  return t;
}
const R0 = rng(4242), rnd = (a = 0, b = 1) => a + (b - a) * R0();
// draw with wrap-around so textures tile seamlessly
function wrap(g, w, h, x, y, m, fn) { for (const dx of [-w, 0, w]) for (const dy of [-h, 0, h]) { const X = x + dx, Y = y + dy; if (X > -m && X < w + m && Y > -m && Y < h + m) fn(X, Y); } }
const hsl = (h, s, l, a = 1) => `hsla(${h},${s}%,${l}%,${a})`;

// ---------- ground textures ----------
const grassTex = canvasTex(512, 512, (g, w, h) => {
  g.fillStyle = '#5b8a34'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 40; i++) { const x = rnd(0, w), y = rnd(0, h), r = rnd(30, 90); wrap(g, w, h, x, y, r, (X, Y) => { const gr = g.createRadialGradient(X, Y, 0, X, Y, r); gr.addColorStop(0, R0() < .5 ? 'rgba(40,70,20,.35)' : 'rgba(150,170,60,.25)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(X - r, Y - r, 2 * r, 2 * r); }); }
  for (let i = 0; i < 14000; i++) { const x = rnd(0, w), y = rnd(0, h), l = rnd(3, 9), a = rnd(-0.5, 0.5) - Math.PI / 2; g.strokeStyle = hsl(rnd(70, 110), rnd(35, 60), rnd(20, 48)); g.lineWidth = rnd(0.8, 1.8); wrap(g, w, h, x, y, 10, (X, Y) => { g.beginPath(); g.moveTo(X, Y); g.lineTo(X + Math.cos(a) * l, Y + Math.sin(a) * l); g.stroke(); }); }
}, true);
const sandTex = canvasTex(512, 512, (g, w, h) => {
  g.fillStyle = '#efe5cb'; g.fillRect(0, 0, w, h);
  for (let y = 0; y < h; y += 2) { const v = Math.sin(y / h * Math.PI * 2 * 9 + Math.sin(y / h * Math.PI * 2 * 2) * 2); g.fillStyle = `rgba(${v > 0 ? '255,255,255' : '150,130,90'},${Math.abs(v) * 0.06})`; g.fillRect(0, y, w, 2); }
  for (let i = 0; i < 26000; i++) { const x = rnd(0, w), y = rnd(0, h); const l = rnd(55, 98); g.fillStyle = hsl(rnd(35, 48), rnd(15, 45), l, rnd(0.3, 0.8)); g.fillRect(x, y, rnd(0.8, 2), rnd(0.8, 2)); }
  for (let i = 0; i < 60; i++) { const x = rnd(0, w), y = rnd(0, h); g.fillStyle = R0() < .5 ? '#fff9ee' : '#cdb894'; wrap(g, w, h, x, y, 4, (X, Y) => { g.beginPath(); g.ellipse(X, Y, rnd(1.5, 3.5), rnd(1, 2.4), rnd(0, 3), 0, 7); g.fill(); }); }
}, true);
const rockTex = canvasTex(512, 512, (g, w, h) => {
  g.fillStyle = '#8d8474'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 300; i++) { const x = rnd(0, w), y = rnd(0, h), r = rnd(8, 50); wrap(g, w, h, x, y, r, (X, Y) => { const gr = g.createRadialGradient(X, Y, 0, X, Y, r); gr.addColorStop(0, R0() < .5 ? 'rgba(60,55,48,.35)' : 'rgba(190,180,160,.3)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(X - r, Y - r, 2 * r, 2 * r); }); }
  g.strokeStyle = 'rgba(40,35,30,.5)'; for (let i = 0; i < 40; i++) { let x = rnd(0, w), y = rnd(0, h); g.lineWidth = rnd(0.6, 2); g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 8; k++) { x += rnd(-14, 14); y += rnd(4, 16); g.lineTo(x, y); } g.stroke(); }
}, true);
const jungleTex = canvasTex(512, 512, (g, w, h) => {
  g.fillStyle = '#34592a'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 2600; i++) { const x = rnd(0, w), y = rnd(0, h), r = rnd(3, 10), a = rnd(0, 3.14); g.fillStyle = R0() < 0.25 ? hsl(rnd(25, 40), 40, rnd(22, 35)) : hsl(rnd(85, 125), rnd(30, 55), rnd(14, 34)); wrap(g, w, h, x, y, r, (X, Y) => { g.beginPath(); g.ellipse(X, Y, r, r * 0.45, a, 0, 7); g.fill(); }); }
}, true);
export const roadTex = canvasTex(512, 1024, (g, w, h) => {
  g.fillStyle = '#505055'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 40000; i++) { const v = rnd(55, 115) | 0; g.fillStyle = `rgba(${v},${v},${v + 3},${rnd(.3, .8)})`; g.fillRect(rnd(0, w), rnd(0, h), rnd(1, 2.6), rnd(1, 2.6)); }
  for (const x of [0.25, 0.75]) { const gr = g.createLinearGradient(w * (x - .1), 0, w * (x + .1), 0); gr.addColorStop(0, 'rgba(25,25,28,0)'); gr.addColorStop(.5, 'rgba(25,25,28,.32)'); gr.addColorStop(1, 'rgba(25,25,28,0)'); g.fillStyle = gr; g.fillRect(w * (x - .1), 0, w * .2, h); }
  g.strokeStyle = 'rgba(25,25,25,.55)'; for (let i = 0; i < 12; i++) { let x = rnd(60, w - 60), y = rnd(0, h); g.lineWidth = rnd(1, 2.2); g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 6; k++) { x += rnd(-20, 20); y += rnd(-25, 25); g.lineTo(x, y); } g.stroke(); }
  g.fillStyle = '#f2f0e8'; g.fillRect(w * 0.03, 0, w * 0.022, h); g.fillRect(w * 0.948, 0, w * 0.022, h);
  for (let y = 0; y < h; y += 64) { g.fillStyle = (y / 64) % 2 ? '#f7f5ee' : '#e23b2e'; g.fillRect(0, y, w * 0.028, 64); g.fillRect(w * 0.972, y, w * 0.028, 64); } // kart-style kerbs
  g.fillStyle = '#f2d33c'; g.fillRect(w * 0.483, 0, w * 0.016, h * 0.5); g.fillRect(w * 0.501, 0, w * 0.016, h * 0.5);
}, true);

// ---------- foliage atlas ----------
const AW = 1024;
export const REG = {};
const reg = (name, x, y, w, h) => { REG[name] = { u0: x / AW, u1: (x + w) / AW, v0: 1 - (y + h) / AW, v1: 1 - y / AW }; };
reg('frond', 0, 0, 256, 1024); reg('leaf', 256, 0, 256, 256); reg('leaf2', 256, 256, 256, 256); reg('grass', 256, 512, 256, 256); reg('dry', 256, 768, 256, 256);
reg('hibiscus', 512, 0, 256, 256); reg('bougain', 512, 256, 256, 256); reg('fern', 512, 512, 256, 512); reg('banana', 768, 0, 256, 1024);
function leafShape(g, x, y, len, wid, ang, fill, rib) {
  g.save(); g.translate(x, y); g.rotate(ang); g.fillStyle = fill; g.beginPath(); g.moveTo(0, 0); g.quadraticCurveTo(len * 0.45, -wid, len, 0); g.quadraticCurveTo(len * 0.45, wid, 0, 0); g.fill();
  if (rib) { g.strokeStyle = rib; g.lineWidth = Math.max(0.6, wid * 0.12); g.beginPath(); g.moveTo(0, 0); g.lineTo(len * 0.9, 0); g.stroke(); } g.restore();
}
export const atlas = canvasTex(AW, AW, (g) => {
  // palm frond: base at bottom
  { const cx = 128; for (let y = 1000; y > 24; y -= 7) { const t = (1004 - y) / 980, L = 122 * Math.pow(Math.sin(Math.PI * Math.min(1, t * 0.92 + 0.06)), 0.55); for (const sd of [-1, 1]) { const ang = sd > 0 ? -0.55 - t * 0.25 : Math.PI + 0.55 + t * 0.25; const l = L * rnd(0.85, 1.05); leafShape(g, cx + sd * 2, y, l, rnd(3.5, 5.5), ang + rnd(-0.06, 0.06), hsl(rnd(78, 102), rnd(45, 62), rnd(24, 40)), hsl(80, 40, 55, .55)); } }
    g.strokeStyle = '#c9c27a'; g.lineCap = 'round'; for (let y = 1010; y > 20; y -= 10) { g.lineWidth = 2 + 6 * (y / 1024); g.beginPath(); g.moveTo(cx, y); g.lineTo(cx, y - 11); g.stroke(); } }
  const cluster = (x0, y0, base, n, sat, l0, l1) => { const cx = x0 + 128, cy = y0 + 128; for (let i = 0; i < n; i++) { const a = rnd(0, 6.28), d = Math.sqrt(R0()) * 96, x = cx + Math.cos(a) * d * 0.9, y = cy + Math.sin(a) * d * 0.85; const t = (y - y0) / 256; leafShape(g, x, y, rnd(28, 50), rnd(9, 16), rnd(0, 6.28), hsl(base + rnd(-12, 12), sat + rnd(-10, 10), lerp(l1, l0, t) + rnd(-5, 5)), 'rgba(220,240,180,.35)'); } };
  cluster(256, 0, 100, 280, 50, 40, 20); cluster(256, 256, 112, 280, 45, 30, 13);
  // grass tufts
  for (const [y0, hue, sat, l] of [[512, 95, 50, 34], [768, 52, 45, 58]]) { for (let i = 0; i < 90; i++) { const bx = 256 + 128 + rnd(-60, 60), by = y0 + 254, tx = bx + rnd(-70, 70), ty = y0 + rnd(10, 120); g.strokeStyle = hsl(hue + rnd(-15, 15), sat + rnd(-10, 10), l + rnd(-12, 14)); g.lineWidth = rnd(2, 4.5); g.lineCap = 'round'; g.beginPath(); g.moveTo(bx, by); g.quadraticCurveTo(bx + (tx - bx) * 0.2, (by + ty) / 2, tx, ty); g.stroke(); } }
  // hibiscus bush & bougainvillea
  cluster(512, 0, 105, 110, 50, 36, 20);
  for (let i = 0; i < 9; i++) { const x = 512 + rnd(45, 211), y = rnd(40, 200), r = rnd(14, 22), col = ['#e8173a', '#ff3d6e', '#ff7a1a', '#f4f0ea'][i % 4]; for (let k = 0; k < 5; k++) { g.fillStyle = col; g.beginPath(); g.ellipse(x + Math.cos(k * 1.256) * r * 0.55, y + Math.sin(k * 1.256) * r * 0.55, r * 0.62, r * 0.45, k * 1.256, 0, 7); g.fill(); } g.fillStyle = '#7a0820'; g.beginPath(); g.arc(x, y, r * 0.22, 0, 7); g.fill(); g.strokeStyle = '#ffd64a'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(x, y); g.lineTo(x + r * 0.7, y - r * 0.5); g.stroke(); }
  cluster(512, 256, 108, 90, 45, 32, 18);
  for (let i = 0; i < 160; i++) { const a = rnd(0, 6.28), d = rnd(0, 95); g.fillStyle = hsl(rnd(305, 330), rnd(65, 85), rnd(45, 65)); g.beginPath(); g.ellipse(640 + Math.cos(a) * d, 384 + Math.sin(a) * d * 0.85, rnd(5, 9), rnd(4, 7), rnd(0, 3), 0, 7); g.fill(); }
  // fern frond
  { const cx = 640; for (let y = 1010; y > 530; y -= 9) { const t = (1010 - y) / 480, L = 105 * Math.sin(Math.PI * Math.min(1, t * 0.95 + 0.05)); for (const sd of [-1, 1]) leafShape(g, cx, y, L, 5.5, sd > 0 ? -0.35 : Math.PI + 0.35, hsl(rnd(95, 115), 50, rnd(25, 38)), 'rgba(200,230,150,.4)'); } g.strokeStyle = '#3d6b25'; g.lineWidth = 4; g.beginPath(); g.moveTo(cx, 1015); g.lineTo(cx, 525); g.stroke(); }
  // banana leaf
  { const cx = 896; g.fillStyle = '#4f9a32'; g.beginPath(); g.moveTo(cx, 1015); g.bezierCurveTo(cx + 150, 800, cx + 130, 200, cx, 15); g.bezierCurveTo(cx - 130, 200, cx - 150, 800, cx, 1015); g.fill();
    const gr = g.createLinearGradient(768, 0, 1024, 0); gr.addColorStop(0, 'rgba(20,60,10,.35)'); gr.addColorStop(.5, 'rgba(255,255,200,.12)'); gr.addColorStop(1, 'rgba(20,60,10,.35)'); g.fillStyle = gr; g.fillRect(768, 0, 256, 1024);
    g.strokeStyle = 'rgba(210,235,160,.35)'; g.lineWidth = 1.5; for (let y = 990; y > 40; y -= 14) { g.beginPath(); g.moveTo(cx, y); g.lineTo(cx + 120, y - 50); g.moveTo(cx, y); g.lineTo(cx - 120, y - 50); g.stroke(); }
    g.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 7; i++) { const y = rnd(150, 900), sd = R0() < .5 ? -1 : 1; g.lineWidth = 2.5; g.beginPath(); g.moveTo(cx + sd * 8, y); g.lineTo(cx + sd * 140, y - 55); g.stroke(); } g.globalCompositeOperation = 'source-over';
    g.strokeStyle = '#c8d98a'; g.lineWidth = 6; g.beginPath(); g.moveTo(cx, 1015); g.lineTo(cx, 20); g.stroke(); }
}, false);
atlas.generateMipmaps = true;

// ---------- materials ----------
export const swayU = { uTime: { value: 0 } };
function addSway(sh) {
  sh.uniforms.uTime = swayU.uTime;
  sh.vertexShader = 'uniform float uTime; attribute float sway;\n' + sh.vertexShader.replace('#include <begin_vertex>',
    `#include <begin_vertex>
     float ph = position.x*0.07 + position.z*0.05;
     transformed.x += (sin(uTime*1.6+ph)*0.07 + sin(uTime*4.1+ph*3.)*0.015)*sway;
     transformed.z += (cos(uTime*1.25+ph)*0.06)*sway;
     transformed.y += sin(uTime*2.3+ph*2.0)*0.025*sway;`);
}
export const solidMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85 });
solidMat.onBeforeCompile = addSway;
export const leafMat = new THREE.MeshStandardMaterial({ map: atlas, vertexColors: true, alphaTest: 0.42, side: THREE.DoubleSide, roughness: 0.68, alphaToCoverage: true });
leafMat.onBeforeCompile = sh => {
  addSway(sh);
  sh.fragmentShader = sh.fragmentShader.replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n normal = normalize(vNormal);')
    .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance += diffuseColor.rgb * 0.09;');
};
const roadN = normalFrom(roadTex, 3);
export const roadMat = new THREE.MeshStandardMaterial({ map: roadTex, normalMap: roadN, roughness: 0.9, metalness: 0 });
// under the sea the asphalt gives way to rippled sand (blended per vertex)
roadMat.onBeforeCompile = sh => {
  sh.uniforms.tS = { value: sandTex };
  sh.vertexShader = 'attribute float sandK; varying float vSand; varying vec2 vRw; varying float vRy; varying float vRu;\n' + sh.vertexShader.replace('#include <uv_vertex>', '#include <uv_vertex>\n vSand = sandK; vRw = position.xz; vRy = position.y; vRu = uv.x;');
  // under the sea the path is a darker wet-sand track with pale edge lines, so it stands out from the light sea floor
  sh.fragmentShader = 'uniform sampler2D tS; varying float vSand; varying vec2 vRw; varying float vRy; varying float vRu;\n' + sh.fragmentShader.replace('#include <map_fragment>',
    '#include <map_fragment>\n vec3 sd = texture2D(tS, vRw * 0.09).rgb * (0.92 + 0.08 * sin(vRw.x * 1.7 + vRw.y * 1.3)); float deep = smoothstep(-0.2, -1.4, vRy); float eD = min(vRu, 1.0 - vRu), edge = smoothstep(0.12, 0.085, eD) * smoothstep(0.0, 0.02, eD) + smoothstep(0.03, 0.0, eD) * 0.6;\n vec3 wet = mix(sd * vec3(0.42, 0.37, 0.34), vec3(1.25, 1.2, 1.05), clamp(edge, 0.0, 1.0));\n diffuseColor.rgb = mix(diffuseColor.rgb, mix(sd * vec3(1.0, 0.96, 0.86), wet, deep), vSand);');
};
export const terrainMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95 });
terrainMat.onBeforeCompile = sh => {
  Object.assign(sh.uniforms, { tG: { value: grassTex }, tS: { value: sandTex }, tR: { value: rockTex }, tJ: { value: jungleTex } });
  sh.vertexShader = 'attribute vec4 tw; varying vec4 vTw; varying vec3 vWp;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vTw = tw; vWp = (modelMatrix*vec4(transformed,1.)).xyz;');
  sh.fragmentShader = 'uniform sampler2D tG,tS,tR,tJ; varying vec4 vTw; varying vec3 vWp;\n' + sh.fragmentShader.replace('#include <map_fragment>', `
    vec2 q = vWp.xz * 0.22, q2 = vWp.xz * 0.027 + vec2(.37,.11);
    vec3 cg = texture2D(tG, q).rgb * (0.75 + 0.5*texture2D(tG, q2).g*1.6);
    vec3 cs = texture2D(tS, q * 0.8).rgb * (0.9 + 0.2*texture2D(tS, q2).r);
    vec3 cr = texture2D(tR, vec2(vWp.x+vWp.z, vWp.y)*0.12).rgb * (0.85 + 0.3*texture2D(tR, q2).r);
    vec3 cj = texture2D(tJ, q).rgb * (0.8 + 0.4*texture2D(tJ, q2).g*1.5);
    vec4 w = vTw / max(0.001, vTw.x+vTw.y+vTw.z+vTw.w);
    diffuseColor.rgb *= cg*w.x*1.6 + cs*w.y*1.2 + cr*w.z*1.7 + cj*w.w*1.25;`);
};
const rockN = normalFrom(rockTex, 4);
export const rockMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9, map: rockTex, normalMap: rockN });

// ---------- geometry builder ----------
const fencePost = new THREE.CylinderGeometry(0.09, 0.11, 0.9, 6, 1, true).toNonIndexed(), fenceRail = new THREE.BoxGeometry(0.12, 0.28, 1).toNonIndexed(); // pre-flattened: chunks build faster
const fenceMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6 });
const NI = g => g.toNonIndexed();
const BG = { pole: NI(new THREE.CylinderGeometry(0.05, 0.05, 2.5, 6).translate(0, 1.25, 0)), canopy: NI(new THREE.ConeGeometry(1.6, 0.6, 12, 1).translate(0, 2.5, 0)), cap: NI(new THREE.ConeGeometry(0.25, 0.25, 8).translate(0, 2.92, 0)),
  box: NI(new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, 0)), post: NI(new THREE.CylinderGeometry(0.12, 0.14, 2.7, 6).translate(0, 1.35, 0)), thatch: NI(new THREE.ConeGeometry(3.2, 1.6, 8, 1).translate(0, 0.8, 0)),
  stool: NI(new THREE.CylinderGeometry(0.22, 0.18, 0.8, 8).translate(0, 0.4, 0)), leg: NI(new THREE.CylinderGeometry(0.08, 0.1, 2.4, 6).translate(0, 1.2, 0)), board: NI(new THREE.SphereGeometry(1, 12, 8)) };
export class Builder {
  constructor() { this.p = []; this.n = []; this.c = []; this.s = []; this.uv = []; }
  v(x, y, z, nx, ny, nz, r, g, b, sw, u = 0.5, vv = 0.5) { this.p.push(x, y, z); this.n.push(nx, ny, nz); this.c.push(r, g, b); this.s.push(sw); this.uv.push(u, vv); }
  geo(geo, m, color, sway = 0) {
    const g = geo.index ? geo.toNonIndexed() : geo, pos = g.attributes.position, nor = g.attributes.normal;
    const nm = new THREE.Matrix3().getNormalMatrix(m), v = new THREE.Vector3(), n = new THREE.Vector3();
    for (let i = 0; i < pos.count; i++) {
      v.fromBufferAttribute(pos, i); const ly = v.y; v.applyMatrix4(m); n.fromBufferAttribute(nor, i).applyMatrix3(nm).normalize();
      const c = typeof color === 'function' ? color(ly) : color;
      this.v(v.x, v.y, v.z, n.x, n.y, n.z, c.r, c.g, c.b, typeof sway === 'function' ? sway(ly) : sway);
    }
  }
  // quad: base point b, right axis r (full width), up axis u (full height), region, normal, tint, sway at bottom/top
  card(b, r, u, R, n, tint, s0, s1) {
    const p = [b.clone().addScaledVector(r, -0.5), b.clone().addScaledVector(r, 0.5), b.clone().addScaledVector(r, 0.5).add(u), b.clone().addScaledVector(r, -0.5).add(u)];
    const uv = [[R.u0, R.v0], [R.u1, R.v0], [R.u1, R.v1], [R.u0, R.v1]], sw = [s0, s0, s1, s1];
    for (const i of [0, 1, 2, 0, 2, 3]) this.v(p[i].x, p[i].y, p[i].z, n.x, n.y, n.z, tint.r, tint.g, tint.b, sw[i], uv[i][0], uv[i][1]);
  }
  // curved strip along points with per-point half width, folded in V
  strip(pts, side, widths, R, nrm, tint, sw, fold = 0.25) {
    for (let k = 0; k < pts.length - 1; k++) {
      const t0 = k / (pts.length - 1), t1 = (k + 1) / (pts.length - 1);
      const row = (i, t) => { const c = pts[i], w = widths[i], drop = new THREE.Vector3(0, -w * fold, 0); return [c.clone().addScaledVector(side, -w).add(drop), c, c.clone().addScaledVector(side, w).add(drop), t]; };
      const A = row(k, t0), B = row(k + 1, t1), um = (R.u0 + R.u1) / 2;
      const V = t => lerp(R.v0, R.v1, t), us = [R.u0, um, R.u1];
      for (const h of [0, 1]) {
        const q = [[A[h], us[h], V(t0), sw[k]], [A[h + 1], us[h + 1], V(t0), sw[k]], [B[h + 1], us[h + 1], V(t1), sw[k + 1]], [B[h], us[h], V(t1), sw[k + 1]]];
        for (const i of [0, 1, 2, 0, 2, 3]) { const [p, u, v, s] = q[i]; this.v(p.x, p.y, p.z, nrm.x, nrm.y, nrm.z, tint.r, tint.g, tint.b, s, u, v); }
      }
    }
  }
  append(o, m) { // append another builder transformed
    const nm = new THREE.Matrix3().getNormalMatrix(m), v = new THREE.Vector3(), n = new THREE.Vector3();
    for (let i = 0; i < o.p.length / 3; i++) {
      v.set(o.p[i * 3], o.p[i * 3 + 1], o.p[i * 3 + 2]).applyMatrix4(m); n.set(o.n[i * 3], o.n[i * 3 + 1], o.n[i * 3 + 2]).applyMatrix3(nm).normalize();
      this.p.push(v.x, v.y, v.z); this.n.push(n.x, n.y, n.z); this.c.push(o.c[i * 3], o.c[i * 3 + 1], o.c[i * 3 + 2]); this.s.push(o.s[i]); this.uv.push(o.uv[i * 2], o.uv[i * 2 + 1]);
    }
  }
  build() {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(this.n, 3));
    g.setAttribute('color', new THREE.Float32BufferAttribute(this.c, 3)); g.setAttribute('sway', new THREE.Float32BufferAttribute(this.s, 1)); g.setAttribute('uv', new THREE.Float32BufferAttribute(this.uv, 2));
    g.computeBoundingSphere(); return g;
  }
}
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
export const mat4 = (x, y, z, ry = 0, s = 1, rx = 0, rz = 0) => new THREE.Matrix4().compose(V3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz, 'YXZ')), V3(s, s, s));

// ---------- plant templates (solid part + leaf part) ----------
function palm(seed) {
  const r = rng(seed), S = new Builder(), L = new Builder();
  const H = 7 + r() * 6, bend = 0.6 + r() * 2.6;
  const curve = t => V3(bend * t * t, H * t, 0);
  const SEG = 16, RAD = 8, bark1 = C('#8a7458'), bark2 = C('#5f4c37');
  const ring = i => { const t = i / SEG, c = curve(t), rr = lerp(0.3, 0.15, Math.pow(t, 0.6)) * (1 + 0.35 * Math.max(0, 1 - t * 8)); return { c, rr, t }; };
  for (let i = 0; i < SEG; i++) {
    const A = ring(i), B = ring(i + 1);
    for (let j = 0; j < RAD; j++) {
      const a0 = j / RAD * Math.PI * 2, a1 = (j + 1) / RAD * Math.PI * 2;
      const P = (R, a) => V3(R.c.x + Math.cos(a) * R.rr, R.c.y, Math.sin(a) * R.rr), N = a => V3(Math.cos(a), 0.15, Math.sin(a)).normalize();
      const q = [[P(A, a0), N(a0), A.t], [P(A, a1), N(a1), A.t], [P(B, a1), N(a1), B.t], [P(B, a0), N(a0), B.t]];
      for (const k of [0, 2, 1, 0, 3, 2]) { const [p, n, t] = q[k]; const col = (Math.floor(t * SEG * 2.2) % 2 ? bark1 : bark2).clone().multiplyScalar(0.9 + 0.2 * Math.sin(a0 * 3 + t * 40)); S.v(p.x, p.y, p.z, n.x, n.y, n.z, col.r, col.g, col.b, t * t * 1.4); }
    }
  }
  const top = curve(1);
  S.geo(new THREE.SphereGeometry(0.32, 8, 6), mat4(top.x, top.y - 0.1, 0), C('#6b5a3a'), 1.4);
  const coco = new THREE.SphereGeometry(0.17, 8, 6);
  for (let i = 0; i < 5; i++) { const a = i * 1.3; S.geo(coco, mat4(top.x + Math.cos(a) * 0.26, top.y - 0.32, Math.sin(a) * 0.26), C(i % 2 ? '#5c4a22' : '#7a7a2a'), 1.4); }
  const NF = 12 + (r() * 5 | 0);
  for (let f = 0; f < NF; f++) {
    const dead = f < 2, az = f / NF * Math.PI * 2 + r() * 0.35;
    const len = (dead ? 3.6 : 4.2 + r() * 1.8), lift = dead ? -0.5 : 0.3 + r() * 1.1, droop = dead ? 3.2 : 1.4 + r() * 1.6;
    const dir = V3(Math.cos(az), 0, Math.sin(az)), side = V3(-dir.z, 0, dir.x);
    const pts = [], w = [], sw = [];
    for (let k = 0; k <= 8; k++) { const t = k / 8; pts.push(top.clone().addScaledVector(dir, len * t).add(V3(0, lift * Math.sin(t * Math.PI * 0.6) - droop * t * t, 0))); w.push(1.25 * (0.25 + 0.75 * Math.sin(Math.PI * Math.min(1, t * 0.9 + 0.08)))); sw.push(1.4 + t * 2.2); }
    const tint = dead ? C('#a08a5a') : C('#ffffff').multiplyScalar(0.85 + r() * 0.3);
    L.strip(pts, side, w, REG.frond, V3(dir.x * 0.35, 0.9, dir.z * 0.35).normalize(), tint, sw, 0.3);
  }
  return { S, L, H };
}
function tree(seed) {
  const r = rng(seed), S = new Builder(), L = new Builder(), H = 5 + r() * 7;
  S.geo(new THREE.CylinderGeometry(0.18, 0.38, H, 7), mat4(0, H / 2, 0), C('#66543f'), y => Math.max(0, (y + H / 2) / H) * 0.4);
  const lobes = [], nL = 3 + (r() * 3 | 0);
  for (let i = 0; i < nL; i++) { const a = r() * 6.28, d = i ? 1 + r() * 1.6 : 0; lobes.push(V3(Math.cos(a) * d, H + r() * 2 - (i ? 0.6 : -0.6), Math.sin(a) * d)); }
  for (const l of lobes.slice(1)) { const len = l.length(); S.geo(new THREE.CylinderGeometry(0.06, 0.12, len, 5), new THREE.Matrix4().compose(l.clone().multiplyScalar(0.5).add(V3(0, H * 0.35, 0)), new THREE.Quaternion().setFromUnitVectors(V3(0, 1, 0), l.clone().sub(V3(0, H * 0.7, 0)).normalize()), V3(1, 1, 1)), C('#5a4836'), 0.4); }
  const center = V3(0, H + 0.6, 0), reg2 = r() < 0.5 ? REG.leaf : REG.leaf2, base = C('#ffffff').multiplyScalar(0.8 + r() * 0.35);
  for (const l of lobes) {
    const n = (isMobile ? 10 : 16) + (r() * 6 | 0), rad = 1.6 + r() * 1.2;
    for (let i = 0; i < n; i++) {
      const d = V3(r() * 2 - 1, r() * 2 - 1, r() * 2 - 1).normalize(), p = l.clone().addScaledVector(d, rad * (0.4 + 0.6 * r()));
      const ax = V3(r() * 2 - 1, r() * 0.6 - 0.3, r() * 2 - 1).normalize(), upv = V3().crossVectors(ax, V3(r() - .5, 1, r() - .5)).normalize();
      const sz = 2.6 + r() * 1.6, nrm = p.clone().sub(center).normalize().add(V3(0, 0.5, 0)).normalize();
      L.card(p.clone().addScaledVector(upv, -sz / 2), ax.multiplyScalar(sz), upv.multiplyScalar(sz), reg2, nrm, base.clone().multiplyScalar(0.85 + 0.3 * Math.max(0, d.y)), 0.5, 0.8);
    }
  }
  return { S, L, H };
}
function bush(seed, flowers) {
  const r = rng(seed), L = new Builder(), R = flowers ? (r() < 0.6 ? REG.hibiscus : REG.bougain) : REG.leaf;
  const n = 9 + (r() * 5 | 0), rad = 0.7 + r() * 0.5;
  for (let i = 0; i < n; i++) {
    const a = r() * 6.28, p = V3(Math.cos(a) * rad * r(), 0.2 + r() * 0.8, Math.sin(a) * rad * r()), ax = V3(Math.cos(a + 1.57 + r()), 0, Math.sin(a + 1.57 + r())).normalize();
    const sz = 1.2 + r() * 0.7, upv = V3(Math.cos(a) * 0.3, 1, Math.sin(a) * 0.3).normalize();
    L.card(p.clone().addScaledVector(upv, -sz * 0.45), ax.multiplyScalar(sz), upv.multiplyScalar(sz), R, V3(Math.cos(a) * 0.5, 1, Math.sin(a) * 0.5).normalize(), C('#ffffff').multiplyScalar(0.9 + r() * 0.2), 0.05, 0.35);
  }
  return { S: new Builder(), L };
}
function tuft(seed, dry) {
  const r = rng(seed), L = new Builder(), R = dry ? REG.dry : REG.grass, s = 0.5 + r() * 0.5;
  for (let k = 0; k < 3; k++) { const a = k / 3 * Math.PI + r() * 0.4; L.card(V3(0, -0.04, 0), V3(Math.cos(a) * s * 1.2, 0, Math.sin(a) * s * 1.2), V3(0, s * 0.9, 0), R, V3(0, 1, 0), C('#ffffff').multiplyScalar(0.85 + r() * 0.3), 0, 0.5); }
  return { S: new Builder(), L };
}
function banana(seed) {
  const r = rng(seed), S = new Builder(), L = new Builder();
  S.geo(new THREE.CylinderGeometry(0.13, 0.2, 2, 7), mat4(0, 1, 0), C('#6f8f3a'), y => (y + 1) * 0.2);
  for (let i = 0; i < 7; i++) {
    const az = i * 0.9 + r() * 0.4, dir = V3(Math.cos(az), 0, Math.sin(az)), side = V3(-dir.z, 0, dir.x), len = 2.4 + r() * 0.8, pts = [], w = [], sw = [];
    for (let k = 0; k <= 6; k++) { const t = k / 6; pts.push(V3(0, 1.8, 0).addScaledVector(dir, len * t * 0.9).add(V3(0, 1.1 * t - 1.3 * t * t, 0))); w.push(0.42 * Math.sin(Math.PI * Math.min(1, t * 0.92 + 0.06)) + 0.04); sw.push(0.4 + t * 1.6); }
    L.strip(pts, side, w, REG.banana, V3(0, 1, 0), C('#ffffff').multiplyScalar(0.9 + r() * 0.2), sw, 0.1);
  }
  return { S, L };
}
function fern(seed) {
  const r = rng(seed), L = new Builder();
  for (let i = 0; i < 8; i++) {
    const az = i / 8 * 6.28 + r() * 0.3, dir = V3(Math.cos(az), 0, Math.sin(az)), side = V3(-dir.z, 0, dir.x), len = 1.2 + r() * 0.5, pts = [], w = [], sw = [];
    for (let k = 0; k <= 5; k++) { const t = k / 5; pts.push(V3(0, 0.05, 0).addScaledVector(dir, len * t).add(V3(0, 0.9 * t - 0.75 * t * t, 0))); w.push(0.42 * Math.sin(Math.PI * Math.min(1, t * 0.95 + 0.05)) + 0.03); sw.push(t * 1.2); }
    L.strip(pts, side, w, REG.fern, V3(0, 1, 0), C('#ffffff').multiplyScalar(0.85 + r() * 0.3), sw, 0.05);
  }
  return { S: new Builder(), L };
}
const T = {
  palm: [1, 2, 3, 4, 5, 6].map(palm), tree: [11, 12, 13, 14, 15].map(tree),
  bush: [21, 22, 23].map(s => bush(s, false)), flower: [24, 25, 26, 27].map(s => bush(s, true)),
  tuft: [31, 32, 33].map(s => tuft(s, false)), dry: [34, 35].map(s => tuft(s, true)), banana: [41, 42].map(banana), fern: [51, 52].map(fern),
};

// ---------- karst islands ----------
function karst(seed, R, H) {
  const r = rng(seed);
  const g = new THREE.CylinderGeometry(R * 0.7, R, H, 36, 22, false);
  const p = g.attributes.position, v = V3();
  const o1 = r() * 100;
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i);
    const t = (v.y + H / 2) / H, a = Math.atan2(v.z, v.x);
    let k = 1 + 0.3 * vnoise(a * 2.2 + o1, t * 3) + 0.12 * vnoise(a * 7 + o1, t * 9) + 0.05 * vnoise(a * 19, t * 22);
    if (t < 0.06) k *= 0.8 + t * 3;
    if (t > 0.82) k *= 1 - Math.pow((t - 0.82) / 0.18, 2) * 0.8;
    v.x *= k; v.z *= k; if (t >= 0.999) { v.x *= 0.15; v.z *= 0.15; v.y += H * 0.04; }
    v.y += H / 2 - 2; p.setXYZ(i, v.x, v.y, v.z);
  }
  g.computeVertexNormals();
  const nA = g.attributes.normal, cols = [], lime = C('#c2b49a'), dark = C('#5b5349'), orange = C('#b07a4c'), moss = C('#4c6b3a');
  const L = new Builder();
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), y = p.getY(i), z = p.getZ(i), ny = nA.getY(i), a = Math.atan2(z, x);
    const streak = vnoise(a * 14 + o1, y * 0.03), n = vnoise(x * 0.06 + o1, y * 0.1);
    const c = lime.clone().lerp(dark, clamp(0.3 + streak * 0.7, 0, 1));
    if (n > 0.3) c.lerp(orange, 0.45);
    if (ny > 0.2) c.lerp(moss, 0.8);
    if (y < 0.4) c.lerp(C('#3d3a33'), 0.7);
    cols.push(c.r, c.g, c.b);
    if ((ny > 0.25 && r() < 0.55) || (y > H * 0.82 && r() < 0.7)) {
      const nrm = V3(nA.getX(i), nA.getY(i), nA.getZ(i)), sz = 5 + r() * 7, ax = V3(r() - .5, 0, r() - .5).normalize();
      L.card(V3(x, y - sz * 0.25, z), ax.multiplyScalar(sz), V3(0, sz, 0), r() < 0.5 ? REG.leaf2 : REG.leaf, nrm.add(V3(0, 0.6, 0)).normalize(), C('#ffffff').multiplyScalar(0.75 + r() * 0.3), 0, 0.15);
    }
  }
  g.setAttribute('color', new THREE.Float32BufferAttribute(cols, 3));
  const uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * R * 0.5, p.getY(i) * 0.08);
  const grp = new THREE.Group(), m = new THREE.Mesh(g, rockMat); grp.add(m);
  grp.add(new THREE.Mesh(L.build(), leafMat));
  return grp;
}

// ---------- boats ----------
export const boats = [];
function boat(r) {
  const b = new Builder(), hull = new THREE.BoxGeometry(1.5, 0.7, 9, 2, 2, 14), p = hull.attributes.position;
  for (let i = 0; i < p.count; i++) { const z = p.getZ(i) / 4.5, y = p.getY(i); let x = p.getX(i) * (1 - Math.pow(Math.abs(z), 2.2) * 0.85); if (y < 0) x *= 0.55; const yy = y + Math.pow(Math.max(0, z), 3) * 1.5 + Math.pow(Math.max(0, -z), 3) * 0.4; p.setXYZ(i, x, yy, p.getZ(i)); }
  hull.computeVertexNormals();
  b.geo(hull, mat4(0, 0.25, 0), C('#7b5232'));
  b.geo(new THREE.BoxGeometry(1.4, 0.05, 3.2), mat4(0, 1.55, -0.8), C(['#1f6fb2', '#d8352b', '#f0c419'][(r() * 3) | 0]));
  for (const x of [-0.6, 0.6]) for (const z of [-2.2, 0.6]) b.geo(new THREE.CylinderGeometry(0.03, 0.03, 1.2, 4), mat4(x, 0.95, z), C('#5a4430'));
  const rib = ['#ff3b6b', '#ffd23f', '#3bd16f', '#3b8bff', '#ff8a1f'];
  for (let i = 0; i < 5; i++) b.geo(new THREE.BoxGeometry(0.06, 0.5, 0.03), mat4((i - 2) * 0.07, 1.7, 4.35, 0, 1, 0.4), C(rib[i]));
  const m = new THREE.Mesh(b.build(), solidMat); m.castShadow = true; m.userData.ph = r() * 6; return m;
}

// ---------- terrain chunks ----------
export const QV = isMobile ? 0.35 : 1, QB = isMobile ? 0.6 : 1;
export const CH = 40; // samples per chunk -> 160 m
export const chunks = new Map();
const COLS = [112, 95, 82, 70, 60, 52, 45, 39, 34, 29.5, 25.5, 22, 18.5, 15.5, 13, 10.8, 8.8, 7, 5.0, -5.0, -6.5, -8.2, -10, -12, -14.5, -17.5, -21, -25, -30, -36, -43, -51, -60, -70, -81, -93, -106, -122, -140].map(u => Math.abs(u) <= 22 ? u + Math.sign(u) * RD : u);
const millets = []; export const pads = [];
// chunks are built in small steps spread over several frames, so streaming the road never causes a hitch
export function buildChunk(ci, extras) { const it = buildChunkSteps(ci, extras); let r; while (!(r = it.next()).done); return r.value; }
export function* buildChunkSteps(ci, extras) {
  if (THEME === 'roma') { const n = ROMA_L / (CH * DS); ci = ((ci % n) + n) % n; } // the Rome circuit repeats: chunk 21 is chunk 0 again
  const r = rng(ci * 7919 + 13), grp = new THREE.Group();
  const i0 = ci * CH, i1 = i0 + CH; ensure(i1 + 1);
  const strada = isStrada();
  // terrain
  const tp = [], tc = [], tw = [], idx = [];
  for (let i = i0; i <= i1; i++) {
    const s = i * DS, h = PH[i], cx = PX[i], cz = PZ[i], lx = Math.cos(h), lz = -Math.sin(h), bw = beachW(s);
    for (const u of COLS) {
      const y = heightAt(s, u), uw = squashU(s, u); tp.push(cx + lx * uw, y, cz + lz * uw);
      const n = vnoise(s * 0.03, u * 0.05);
      let w = [0, 0, 0, 0], c = 1;
      if (THEME === 'roma') { const a = Math.abs(u), gr = romaPark(s) ? sstep(13, 16, a) : sstep(70, 90, a); w = [gr, 1 - gr, 0, 0]; c = (gr ? 0.95 : 0.82) + n * 0.06; }
      else if (THEME === 'neve') { const a = Math.abs(u), slope = Math.max(Math.abs(heightAt(s, u - 3) - heightAt(s, u + 3)) / 6, Math.abs(heightAt(s + 4, u) - heightAt(s - 4, u)) / 8), rk = sstep(0.5, 0.95, slope + n * 0.2) * sstep(24, 34, a); tw.push(0, 1 - rk, rk, 0); tc.push(lerp(0.98, 0.62, rk), lerp(1.08, 0.66, rk), lerp(1.36, 0.78, rk)); continue; }
      else if (THEME === 'vulcano') { const a = Math.abs(u), hot = (1 - sstep(4, 15, Math.abs(a - lavaU(s, u)))) * (u > 0 && padK(s, 40) ? 0 : 1); c = 0.27 + n * 0.07; tw.push(0, 0.25, 0.75, 0); tc.push(c + hot * 0.42, c * 0.92 + hot * 0.07, c * 0.95 + hot * 0.01); continue; }
      else if (THEME === 'deserto') { const a = Math.abs(u), slope = Math.max(Math.abs(heightAt(s, u - 3) - heightAt(s, u + 3)) / 6, Math.abs(heightAt(s + 4, u) - heightAt(s - 4, u)) / 8), rk = sstep(0.35, 0.8, slope + n * 0.15); w = [0, 1 - rk, rk, 0]; c = 0.8 + n * 0.1; const band = rk * (0.5 + 0.5 * Math.sin(y * 1.1 + n)), g = sstep(17, 15, a) * 0.2; tc.push(c * lerp(0.95, 1.15 + 0.2 * band, rk) * (1 - g), c * lerp(0.56, 0.56 + 0.16 * band, rk) * (1 - g), c * lerp(0.36, 0.36 + 0.1 * band, rk) * (1 - g)); tw.push(...w); continue; }
      else if (u >= 0) {
        const sa = sstep(9 + RD, 13 + RD, u); w = [1 - sa, sa, 0, 0];
        c = 0.95 + n * 0.08;
        if (y < 0.55 && u > 12 + RD) c *= 0.82 + 0.18 * sstep(0.0, 0.55, y);
        if (y < 0) c *= 0.95;
        const slope = Math.abs(heightAt(s, u - 2) - heightAt(s, u + 2)) / 4, rk = clamp((slope - 0.45) * 2.2, 0, 1) * sstep(12 + RD, 16 + RD, u) * sstep(0.5, 2.5, y);
        if (rk > 0) w = [w[0] * (1 - rk), w[1] * (1 - rk), rk, 0]; // the higher road now sits on rocky sea cliffs
      } else {
        const a = -u, slope = Math.abs(heightAt(s, u - 2) - heightAt(s, u + 2)) / 4;
        const j = sstep(10 + RD, 14 + RD, a) * (0.85 + 0.15 * n), rk = clamp((slope - 0.55) * 2 + n * 0.5, 0, 1) * sstep(14 + RD, 30 + RD, a);
        w = [(1 - j) * (1 - rk), 0, rk, j * (1 - rk)]; c = 0.9 + n * 0.12;
        const dk = duneK(s) * (1 - sstep(55, 120, a)); if (dk > 0) { w = w.map((x, q) => x * (1 - dk) + (q === 1 ? dk : 0)); c = lerp(c, 1.0 + n * 0.06, dk); } // sand dunes
      }
      { const sk = sstep(-0.2, -1.6, y); if (sk > 0) { w = w.map((x, q) => x * (1 - sk) + (q === 1 ? sk : 0)); c *= 1 - 0.08 * sk; } } // the sea floor is sand
      tc.push(c, c, c); tw.push(...w);
    }
  }
  const NC = COLS.length;
  for (let i = 0; i < CH; i++) for (let j = 0; j < NC - 1; j++) { const a = i * NC + j, b = a + 1, c = a + NC, d = c + 1; idx.push(a, c, b, b, c, d); }
  const tg = new THREE.BufferGeometry(); tg.setAttribute('position', new THREE.Float32BufferAttribute(tp, 3)); tg.setAttribute('color', new THREE.Float32BufferAttribute(tc, 3)); tg.setAttribute('tw', new THREE.Float32BufferAttribute(tw, 4)); tg.setIndex(idx);
  yield;
  // road
  const rp = [], ruv = [], ri = [], rsd = [], rhd = [], RW = strada ? RWS : ROAD_HW;
  for (let i = i0; i <= i1; i++) { const s = i * DS, h = PH[i], lx = Math.cos(h), lz = -Math.sin(h), y = roadY(s) + 0.02, sk = Math.max(sstep(0.12, 0.45, seaDip(s)), duneK(s) * 0.8); rp.push(PX[i] + lx * RW, y, PZ[i] + lz * RW, PX[i] - lx * RW, y, PZ[i] - lz * RW); ruv.push(0, s / 16, 1, s / 16); rsd.push(sk, sk); rhd.push(h, h); }
  for (let i = 0; i < CH; i++) { if (chasmK((i0 + i) * DS + DS / 2) || inStairs((i0 + i) * DS + DS / 2, 2)) continue; const a = i * 2; ri.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); }
  const rg = new THREE.BufferGeometry(); rg.setAttribute('position', new THREE.Float32BufferAttribute(rp, 3)); rg.setAttribute('uv', new THREE.Float32BufferAttribute(ruv, 2)); rg.setAttribute('sandK', new THREE.Float32BufferAttribute(rsd, 1)); if (strada) rg.setAttribute('rh', new THREE.Float32BufferAttribute(rhd, 1)); rg.setIndex(ri);
  for (const g of [tg, rg]) { g.computeVertexNormals(); const n = g.attributes.normal; let sum = 0; for (let i = 0; i < n.count; i++) sum += n.getY(i); if (sum < 0) { const ix = g.index.array; for (let i = 0; i < ix.length; i += 3) { const t = ix[i + 1]; ix[i + 1] = ix[i + 2]; ix[i + 2] = t; } g.computeVertexNormals(); } }
  const terr = new THREE.Mesh(tg, terrainMat); terr.receiveShadow = true; if (THEME !== 'citta') grp.add(terr);
  const road = new THREE.Mesh(rg, strada ? stradaRoad(THEME) : roadMat); road.receiveShadow = true; grp.add(road);
  for (const [ta, tb] of tunnelsIn(i0 * DS, i1 * DS)) grp.add(tunnelMesh(ta, tb, Math.max(ta, i0 * DS), Math.min(tb, i1 * DS)));
  // track-side barrier: bamboo posts with red and white rails, like a kart circuit (not across chasms or under the sea)
  if (!strada) { const FB = new Builder(), m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), FU = ROAD_HW + 4.6;
    const postC = C(THEME === 'roma' ? 0xeadfc8 : 0xc9a55a), railC = THEME === 'roma' ? [C(0x3f8a6a), C(0x3f8a6a)] : [C(0xe0352b), C(0xf6f4ee)]; // Rome: travertine posts and green iron rails
    for (let i = i0; i < i1; i += 2) { const s0 = i * DS, s1 = s0 + 2 * DS; if (chasmK(s0, 6) || chasmK(s1, 6) || seaDip(s0) > 0.05 || seaDip(s1) > 0.05 || inStairs(s0, 4) || inStairs(s1, 4) || inTunnel(s0, 2) || inTunnel(s1, 2)) continue;
      for (const sd of [-1, 1]) { const u = sd * FU, a0 = worldAt(s0, u), a1 = worldAt(s1, u), y0 = roadY(s0), y1 = roadY(s1);
        const g0 = heightAt(s0, u); if (g0 < y0 - 1.2 || g0 > y0 + 1.2) continue;
        m.compose(V3(a0.x, y0 + 0.45, a0.z), q.identity(), V3(1, 1, 1)); FB.geo(fencePost, m, postC);
        const dx = a1.x - a0.x, dz = a1.z - a0.z, L = Math.hypot(dx, dz); e.set(-Math.atan2(y1 - y0, L), Math.atan2(dx, dz), 0, 'YXZ'); q.setFromEuler(e);
        m.compose(V3((a0.x + a1.x) / 2, (y0 + y1) / 2 + 0.55, (a0.z + a1.z) / 2), q, V3(1, 1, L)); FB.geo(fenceRail, m, railC[(i >> 1) % 2]); } }
    if (FB.p.length) { const fm = new THREE.Mesh(FB.build(), fenceMat); fm.castShadow = true; fm.receiveShadow = true; grp.add(fm); } }
  const pick = a => a[(r() * a.length) | 0], S0 = i0 * DS, SL = CH * DS, rs = () => S0 + r() * SL;
  yield;
  if (THEME === 'roma') { yield* romaChunk(ci, grp, extras); }
  else if (strada) { const S = new Builder(), L = new Builder(), put = (tpl, s, u, sc) => { const p = worldAt(s, u), m = mat4(p.x, heightAt(s, u) - 0.06, p.z, r() * 6.28, sc); S.append(tpl.S, m); L.append(tpl.L, m); };
    if (THEME === 'citta') yield* cittaChunk(ci, grp, (s, u, sc) => put(pick(T.tree), s, u, sc)); else yield* ({ deserto: desertoChunk, neve: neveChunk, vulcano: vulcanoChunk })[THEME](ci, grp, (s, u, sc) => put(pick(T.dry), s, u, sc));
    for (const [B, m] of [[S, solidMat], [L, leafMat]]) if (B.p.length) { const q = new THREE.Mesh(B.build(), m); q.castShadow = q.receiveShadow = THEME !== 'citta'; grp.add(q); } yield; }
  else {
  // foam line
  const fp = [], fuv = [], fi = [];
  for (let i = i0; i <= i1; i++) {
    const s = i * DS; let lo = 12 + RD, hi = 112; for (let k = 0; k < 16; k++) { const m = (lo + hi) / 2; if (heightAt(s, m) > 0.03) lo = m; else hi = m; }
    const h = PH[i], lx = Math.cos(h), lz = -Math.sin(h);
    for (const [du, ux] of [[-2.2, 0], [4.5, 1]]) { const u = squashU(s, lo + du); fp.push(PX[i] + lx * u, 0.06, PZ[i] + lz * u); fuv.push(ux, s / 8); }
  }
  for (let i = 0; i < CH; i++) { const a = i * 2; fi.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); }
  const fg = new THREE.BufferGeometry(); fg.setAttribute('position', new THREE.Float32BufferAttribute(fp, 3)); fg.setAttribute('uv', new THREE.Float32BufferAttribute(fuv, 2)); fg.setIndex(fi);
  grp.add(new THREE.Mesh(fg, extras.foamMat));
  yield;
  // vegetation
  const S = new Builder(), L = new Builder(), isle = isolaReady() ? new Isola() : null, V = isle ? { ...T, ...VERDE } : T; if (isle) isle.places(ci, S0);
  const put = (tpl, s, u, sc, rot) => { if (Math.abs(u) < 80 && chasmK(s, 70) && !chasmChunk(Math.floor(s / 160))) return; const p = worldAt(s, u), y = heightAt(s, u) - 0.06; if (y < 0.15 && (seaDip(s) > 0 || chasmK(s, 8))) return; if (Math.abs(u) < 32 && inTunnel(s, 12)) return; const ry = rot ?? r() * 6.28; if (tpl.iso) { if (isle.free(p.x, p.z)) isle.add(tpl.iso, p.x, y, p.z, ry, sc * tpl.k); return; } const m = mat4(p.x, y, p.z, ry, sc); S.append(tpl.S, m); L.append(tpl.L, m); };
  for (let i = 0; i < 9; i++) { const s = rs(), u = 11 + RD + r() * 20; pathAt(s, extras.tmp); put(pick(V.palm), s, u, 0.85 + r() * 0.45, extras.tmp.h + Math.PI / 2 + (r() - 0.5) * 1.2); }
  for (let i = 0; i < 8; i++) { const s = rs(), u = -(10 + RD + r() * 7); pathAt(s, extras.tmp); put(pick(V.palm), s, u, 0.85 + r() * 0.4, extras.tmp.h - Math.PI / 2 + (r() - 0.5) * 1.2); }
  for (let i = 0; i < Math.round(105 * QV); i++) { const s = rs(), u = -(16 + RD + Math.pow(r(), 0.9) * 124); put(r() < 0.18 ? pick(V.palm) : pick(V.tree), s, u, 1.0 + r() * 1.0); }
  for (let i = 0; i < Math.round(40 * QV); i++) { const s = rs(), u = -(14 + RD + r() * 120); put(pick(V.bush), s, u, 2.2 + r() * 1.8); }
  yield;
  for (let i = 0; i < Math.round(12 * QB); i++) { const s = rs(), sd = r() < 0.65 ? -1 : 1, u = sd * (RD + (sd < 0 ? 9 + r() * 7 : 9.8 + r() * 2)); put(r() < 0.6 ? pick(V.flower) : pick(V.bush), s, u, 0.8 + r() * 0.6); }
  for (let i = 0; i < Math.round(7 * QB); i++) { const s = rs(), u = -(10 + RD + r() * 9); put(pick(V.banana), s, u, 0.9 + r() * 0.5); }
  for (let i = 0; i < Math.round(10 * QB); i++) { const s = rs(), u = -(8.8 + RD + r() * 12); put(pick(V.fern), s, u, 0.9 + r() * 0.6); }
  for (let i = 0; i < Math.round(110 * QV); i++) { const s = rs(), sd = r() < 0.6 ? -1 : 1, u = sd * (5.2 + RD + r() * (sd < 0 ? 12 : 6)); put(pick(T.tuft), s, u, 0.7 + r() * 0.8); }
  for (let i = 0; i < Math.round(30 * QV); i++) { const s = rs(), u = 11 + RD + r() * 16; put(pick(T.dry), s, u, 0.7 + r() * 0.7); }
  for (let i = 0; i < 5; i++) { const s = rs(), u = 26 + r() * 30, p = worldAt(s, u), y = heightAt(s, u), sc = 0.5 + r() * 1.5; const rg2 = new THREE.DodecahedronGeometry(1, 1); S.geo(rg2, new THREE.Matrix4().compose(V3(p.x, y, p.z), new THREE.Quaternion().setFromEuler(new THREE.Euler(r() * 3, r() * 3, 0)), V3(sc * 1.4, sc * 0.7, sc)), C(['#8d8475', '#6f6a60', '#a39882'][i % 3])); }
  // beach life on the sea side: umbrellas with loungers and towels, tiki bars, lifeguard towers, surfboards
  { const P = new Builder(), bw = beachW(S0 + 80), cols = [0xff5a5f, 0x2fb5ff, 0xffd23f, 0x3fd17a, 0xff8a3a, 0xc86bff];
    const at = (s, u, ry, sx = 1) => { const p = worldAt(s, u); pathAt(s, extras.tmp); return { y: heightAt(s, u), m: (dx, dy, dz, rot, sc) => { const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(rot ? rot[0] : 0, extras.tmp.h + ry, rot ? rot[2] : 0, 'YXZ')); const o = V3(dx, dy, dz).applyQuaternion(new THREE.Quaternion().setFromEuler(new THREE.Euler(0, extras.tmp.h + ry, 0))); return new THREE.Matrix4().compose(V3(p.x + o.x, heightAt(s, u) + dy - 0.05 + 0 * o.y, p.z + o.z), q, V3(...sc)); } }; };
    const ok = (s, u) => heightAt(s, u) > 0.3 && Math.abs(heightAt(s, u - 2.5) - heightAt(s, u + 2.5)) < 2.2 && !seaDip(s) && !chasmK(s, 20);
    if (THEME !== 'roma') {
      for (let i = 0; i < (isle ? 0 : Math.round(4 * QB)); i++) { const s = rs(), u = bw - 3 - r() * 12; if (!ok(s, u)) continue; const A = at(s, u, r() * 0.6), c = pick(cols);
        P.geo(BG.pole, A.m(0, 0, 0, null, [1, 1, 1]), C(0xf4f1ea)); P.geo(BG.canopy, A.m(0, 0, 0, null, [1, 1, 1]), C(c)); P.geo(BG.cap, A.m(0, 0, 0, null, [1, 1, 1]), C(0xffffff));
        for (const dx of [-0.9, 0.9]) { P.geo(BG.box, A.m(dx, 0.32, 0.4, null, [0.62, 0.1, 1.8]), C(r() < 0.5 ? 0xffffff : 0x4fb7e8)); P.geo(BG.box, A.m(dx, 0.4, -0.55, [-0.9, 0, 0], [0.62, 0.08, 0.7]), C(0xffffff)); for (const dz of [-0.4, 0.9]) P.geo(BG.box, A.m(dx, 0, dz, null, [0.5, 0.32, 0.06]), C(0xd9d9d9)); }
        P.geo(BG.box, A.m(0, 0.02, 1.9, null, [0.9, 0.02, 1.7]), C(pick(cols))); }
      if (r() < 0.5 && !isle) { const s = rs(), u = bw - 13; if (ok(s, u)) { const A = at(s, u, Math.PI / 2); // tiki bar
        for (const [dx, dz] of [[-1.6, -1.6], [1.6, -1.6], [-1.6, 1.6], [1.6, 1.6]]) P.geo(BG.post, A.m(dx, 0, dz, null, [1, 1, 1]), C(0x8a5a32));
        P.geo(BG.thatch, A.m(0, 2.6, 0, null, [1, 1, 1]), C(0xd8b065)); P.geo(BG.box, A.m(0, 0, -1.2, null, [3.4, 1.1, 0.7]), C(0x9c6a3c)); P.geo(BG.box, A.m(0, 1.1, -1.2, null, [3.6, 0.1, 0.9]), C(0x6a4424));
        for (const dx of [-1, 0, 1]) P.geo(BG.stool, A.m(dx, 0, -2.0, null, [1, 1, 1]), C(0xc8372d)); } }
      if (r() < 0.4) { const s = rs(), u = bw - 4; if (ok(s, u)) { const A = at(s, u, 0); // lifeguard tower
        for (const [dx, dz] of [[-0.8, -0.8], [0.8, -0.8], [-0.8, 0.8], [0.8, 0.8]]) P.geo(BG.leg, A.m(dx, 0, dz, null, [1, 1, 1]), C(0xf4f1ea));
        P.geo(BG.box, A.m(0, 2.4, 0, null, [2, 0.15, 2]), C(0xf4f1ea)); P.geo(BG.box, A.m(0, 2.55, 0, null, [1.6, 1.4, 1.6]), C(0xe23b2e)); P.geo(BG.box, A.m(0, 3.95, 0, null, [2.1, 0.15, 2.1]), C(0xffffff)); P.geo(BG.box, A.m(0, 2.0, 1.4, [-0.6, 0, 0], [0.7, 0.05, 2.6]), C(0xf4f1ea)); } }
      for (let i = 0; i < 2; i++) { const s = rs(), u = bw - 2 - r() * 10; if (ok(s, u)) { const A = at(s, u, r() * 6); P.geo(BG.board, A.m(0, 0.9, 0, [0, 0, (r() - 0.5) * 0.3], [0.32, 1.15, 0.07]), C(pick(cols))); } }
      if (duneK(S0 + 80) > 0.5) for (let i = 0; i < Math.round(60 * QV); i++) { const s = rs(), u = -(12 + RD + r() * 45); put(pick(T.dry), s, u, 0.8 + r() * 0.9); } // beach grass on the dunes
    }
    // people: sunbathers on the beach and fans behind the barrier, who wave as you go by
    if (THEME !== 'roma') { grp.userData.people ||= [];
      const add = (s, u, beach) => { const pp = makePerson(r, beach), q = worldAt(s, u); pathAt(s, extras.tmp); pp.position.set(q.x, heightAt(s, u) - 0.05, q.z); pp.rotation.y = facingRoad(extras.tmp.h, Math.sign(u)) + (r() - 0.5) * 0.5; pp.userData.s = s; grp.add(pp); grp.userData.people.push(pp); };
      for (let i = 0; i < Math.round(3 * QB); i++) { const s = rs(), u = bw - 4 - r() * 10; if (ok(s, u)) add(s, u, true); }
      for (let i = 0; i < Math.round(3 * QB); i++) { const s = rs(), u = -(16.4 + r() * 2.5); if (Math.abs(heightAt(s, u) - roadY(s)) < 1.3 && !inTunnel(s, 16) && !seaDip(s) && !chasmK(s, 20)) add(s, u, false); } }
    if (P.p.length) { const pm = new THREE.Mesh(P.build(), fenceMat); pm.castShadow = true; pm.receiveShadow = true; grp.add(pm); } }
  const sm = new THREE.Mesh(S.build(), solidMat); sm.castShadow = true; sm.receiveShadow = true; grp.add(sm);
  const lm = new THREE.Mesh(L.build(), leafMat); lm.castShadow = true; lm.receiveShadow = true; grp.add(lm); if (isle) isle.flush(grp);
  yield;
  // karst islands
  const nk = r() < 0.7 ? 1 + (r() * 2 | 0) : 0;
  for (let k = 0; k < nk; k++) {
    const s = rs(), u = 170 + r() * 650, R = 18 + r() * 45, H = 40 + r() * 100, p = worldAt(s, u);
    const m = karst(ci * 31 + k, R, H); m.position.set(p.x, 0, p.z); m.rotation.y = r() * 6; grp.add(m);
    if (r() < 0.6) { const m2 = karst(ci * 37 + k, R * 0.35, H * 0.55); m2.position.set(p.x + (r() - .5) * R * 3, 0, p.z + (r() - .5) * R * 3); grp.add(m2); }
  }
  if (r() < 0.6) for (let k = 0; k < 1 + (r() * 2 | 0); k++) { const s = rs(), u = 62 + r() * 45, p = worldAt(s, u); pathAt(s, extras.tmp); const b = isle ? isolaBoat(r) : boat(r); b.position.set(p.x, 0, p.z); b.rotation.y = extras.tmp.h + (r() - .5) * 2; grp.add(b); boats.push(b); }
  yield;
  }
  // gameplay items: millet lines and boost pads
  grp.userData.items = [];
  if (ci > 0) {
    // millet in neat figures, as coins on a kart track: a straight row, a lane-changing curve, or a spinning ring
    const mil = (sm, u, extra) => { const m = extras.makeMillet(); const p = worldAt(sm, u); m.position.set(p.x, roadY(sm) + 1.0, p.z); grp.add(m); grp.userData.items.push({ kind: 'millet', m, s: sm, u, ...extra }); };
    const isChasm = chasmChunk(ci) || chasmK(S0, 40) > 0 || chasmK(S0 + 160, 40) > 0 || chasmK(S0 + 80, 40) > 0;
    if (r() < 0.9 && !isChasm) {
      const kind = pick(['line', 'curve', 'ring']), s0 = S0 + 20 + r() * 70;
      if (kind === 'line') { const u = pick([-5, 0, 5]); for (let j = 0; j < 6; j++) mil(s0 + j * 5, u); }
      else if (kind === 'curve') { const u0 = pick([-1, 1]) * 5.6; for (let j = 0; j < 7; j++) mil(s0 + j * 5, u0 * Math.cos(j / 6 * Math.PI)); }
      else { const cu = pick([-4.6, 0, 4.6]), cs = s0 + 10; for (let j = 0; j < 6; j++) mil(cs, cu, { ring: { cs, cu, a0: j / 6 * Math.PI * 2, R: 1.7 } }); }
    }
    if (!isChasm || chasmChunk(ci)) if (THEME === 'roma' ? [2, 6, 10, 14, 17, 20].includes(ci) : [2, 6, 11, 14].includes(ci % 15)) { const s = S0 + 30; pathAt(s, extras.tmp); for (const u of [-8.5, -5.1, -1.7, 1.7, 5.1, 8.5]) { const m = extras.makeBox(); const p = worldAt(s, u); m.position.set(p.x, roadY(s) + 1.1, p.z); grp.add(m); grp.userData.items.push({ kind: 'box', m, s, u }); } }
    if (chasmChunk(ci)) {
      const gs = S0 + CHASM.off, L = extras.RAMP.L, H = extras.RAMP.H, s = gs - L - 2; pathAt(s, extras.tmp); const p = worldAt(s, 0);
      const m = extras.makeRamp(); m.position.set(p.x, roadY(s) - 0.02, p.z); m.rotation.y = extras.tmp.h; grp.add(m);
      grp.userData.items.push({ kind: 'ramp', m, s, u: 0, L, H, W: extras.RAMP.W, clear: gs + CHASM.len + 6 });
      for (const [sw, k] of [[gs, 1], [gs + CHASM.len, -1]]) { pathAt(sw, extras.tmp); const pw = worldAt(sw, 0); const w = new THREE.Mesh(new THREE.BoxGeometry(ROAD_HW * 2 + 6, 26, 3), extras.rockMat); w.position.set(pw.x, roadY(sw) - 13.05, pw.z); w.rotation.y = extras.tmp.h; w.translateZ(-k * 1.5); w.receiveShadow = true; grp.add(w); }
      for (let j = 0; j < 7; j++) { const t = 0.15 + j * 0.13, sj = s + L + 38 * t, h = H + 11.5 * t - 10 * t * t + 0.6; if (h < 1.6) continue; const mm = extras.makeMillet(); const pj = worldAt(sj, 0); mm.position.set(pj.x, roadY(sj) + h, pj.z); grp.add(mm); grp.userData.items.push({ kind: 'millet', m: mm, s: sj, u: 0, air: h }); }
    }
    if (seaDip(S0 + 80) > 0.3) {
      const cols = [0xff6f91, 0xffa94d, 0xb197fc, 0x63e6be, 0xffd43b];
      for (let k = 0; k < 26; k++) { const s = rs(), u = (r() < 0.5 ? -1 : 1) * (ROAD_HW + 1.5 + r() * 14), p = worldAt(s, u), y = heightAt(s, u);
        if (y > -1) continue; const c = new THREE.Mesh(r() < 0.5 ? extras.coralGeoA : extras.coralGeoB, extras.coralMat(pick(cols))); c.userData.keep = true; c.position.set(p.x, y, p.z); c.scale.setScalar(0.8 + r() * 1.6); c.rotation.y = r() * 6; grp.add(c); }
      // shells and starfish lining the sandy road
      const scols = [0xfff1e6, 0xffc9d6, 0xffb38a, 0xe8d5ff, 0xff8a65];
      for (let k = 0; k < 34; k++) { const s = rs(), side = r() < 0.5 ? -1 : 1, u = side * (ROAD_HW + 0.4 + r() * 3.5), p = worldAt(s, u), y = heightAt(s, u); if (y > -1.2) continue;
        const star = r() < 0.35, m = new THREE.Mesh(star ? extras.starGeo : extras.shellGeo, extras.coralMat(star ? pick([0xff7043, 0xffa726, 0xec407a]) : pick(scols))); m.userData.keep = true;
        m.position.set(p.x, y + 0.04, p.z); m.rotation.set(star ? 0 : -0.2, r() * 6.28, 0); m.scale.setScalar(star ? 0.8 + r() * 0.7 : 0.6 + r() * 0.8); grp.add(m); }
    }
    // turbo jump ramp across the whole road, with a line of millet in the air that only a jump can reach
    // Visita Roma copies Rome Avanti: a glide at the gates of Villa Borghese and one over the Fontana di Trevi
    const glideHere = THEME === 'roma' ? (ci === 11 || ci === 18) : ci % 15 === 3, afterGlide = THEME === 'roma' ? (ci === 12 || ci === 19) : ci % 15 === 4;
    // turbo jumps only where the road is flat from the ramp to well past the landing: never on a hill or a slope
    const flatSpan = (a, b) => { for (let x = a; x <= b; x += 10) if (!flatAt(x) || Math.abs(roadY(x + 10) - roadY(x - 10)) > 1.1) return false; return true; };
    const inVoid = chasmK(S0, 40) > 0 || chasmK(S0 + 160, 40) > 0 || chasmK(S0 + 80, 40) > 0;
    if (inVoid) { } else if ((glideHere && flatAt(S0 + 110)) || (ci > 2 && ci % 3 === 1 && !afterGlide && flatSpan(S0 + 90, S0 + 210))) {
      const glide = glideHere, s = S0 + 100 + r() * 30, L = glide ? 11 : extras.RAMP.L, H = glide ? 2.0 : extras.RAMP.H; pathAt(s, extras.tmp); const p = worldAt(s, 0);
      const m = extras.makeRamp(extras.RAMP.W, L, H, glide); m.position.set(p.x, roadY(s) - 0.02, p.z); m.rotation.y = extras.tmp.h; grp.add(m);
      grp.userData.items.push({ kind: 'ramp', m, s, u: 0, L, H, W: extras.RAMP.W, glide });
      if (glide) {
        // a weaving line of millet along the glide (same physics as the game: up at 20 m/s², then a slow 1.6 m/s sink)
        let h = H, vy = 13, sj = s + L, t = 0; const v = 40;
        for (let j = 0; t < 4.2; j++) { const dt = 0.05; t += dt; vy = vy > 0 ? vy - 20 * dt : Math.max(vy - 4 * dt, -1.6); h += vy * dt; sj += v * dt; if (h < 1.4) break;
          if (j % 7 === 6 && t > 0.6) { const u = 6 * Math.sin(t * 1.6); const mm = extras.makeMillet(); const pj = worldAt(sj, u); mm.position.set(pj.x, roadY(sj) + h + 0.4, pj.z); grp.add(mm); grp.userData.items.push({ kind: 'millet', m: mm, s: sj, u, air: h + 0.4 }); } }
      } else {
        const vy = 7 + 38 * 0.12, v = 38; for (let j = 1; j <= 6; j++) { const t = j * 0.17, sj = s + L + v * t, h = H + vy * t - 10 * t * t + 0.4; if (h < 1.6) break; const mm = extras.makeMillet(); const pj = worldAt(sj, 0); mm.position.set(pj.x, roadY(sj) + h, pj.z); grp.add(mm); grp.userData.items.push({ kind: 'millet', m: mm, s: sj, u: 0, air: h }); }
      }
    }
    else if (ci > 2 && r() < 0.75 && !afterGlide && flatSpan(S0 + 95, S0 + 200)) {
      // a narrow side ramp on one lane
      const s = S0 + 105 + r() * 30, u = pick([-5.8, 5.8]), W = 5, L = extras.RAMP.L * 0.8, H = extras.RAMP.H * 0.9; pathAt(s, extras.tmp); const p = worldAt(s, u);
      const m = extras.makeRamp(W, L, H); m.position.set(p.x, roadY(s) - 0.02, p.z); m.rotation.y = extras.tmp.h; grp.add(m);
      grp.userData.items.push({ kind: 'ramp', m, s, u, L, H, W });
      for (let j = 1; j <= 3; j++) { const t = j * 0.2, sj = s + L + 38 * t, h = H + 10.5 * t - 10 * t * t + 0.4; const mm = extras.makeMillet(); const pj = worldAt(sj, u); mm.position.set(pj.x, roadY(sj) + h, pj.z); grp.add(mm); grp.userData.items.push({ kind: 'millet', m: mm, s: sj, u, air: h }); }
    }
    if (r() < 0.6 && !isChasm) { const s = S0 + 40 + r() * 40, u = (r() - 0.5) * 10; const m = extras.makePad(); const p = worldAt(s, u); pathAt(s, extras.tmp); m.position.set(p.x, roadY(s) + 0.045, p.z); m.rotation.y = extras.tmp.h; grp.add(m); grp.userData.items.push({ kind: 'pad', m, s, u }); }
  }
  scene.add(grp); return grp;
}

// ---------- tunnels ----------
const tunStoneTex = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#d8c6a4'; g.fillRect(0, 0, w, h);
  for (let y = 0; y < h; y += 32) for (let x = ((y / 32) % 2) * 32 - 32; x < w; x += 64) { const v = rnd(-14, 14) | 0; g.fillStyle = `rgb(${216 + v},${198 + v},${164 + v})`; g.fillRect(x + 2, y + 2, 60, 28); }
  for (let i = 0; i < 3000; i++) { g.fillStyle = `rgba(90,70,50,${rnd(0.04, 0.14)})`; g.fillRect(rnd(0, w), rnd(0, h), rnd(1, 3), rnd(1, 3)); } }, true);
const tunRockMat = new THREE.MeshStandardMaterial({ map: rockTex, normalMap: rockN, color: 0xa39a8e, roughness: 0.95, side: THREE.DoubleSide });
const tunRomaMat = new THREE.MeshStandardMaterial({ map: tunStoneTex, normalMap: normalFrom(tunStoneTex, 4), color: 0xfff0d8, roughness: 0.85, side: THREE.DoubleSide });
const tunLampMat = new THREE.MeshStandardMaterial({ color: 0xfff0c8, emissive: 0xffb04a, emissiveIntensity: 2.4 });
const tpT = {};
function tunnelMesh(A, B, a, b) {
  const roma = THEME === 'roma', Rw = 14.4, Hh = roma ? 8.6 : 9.6, NT = 16, g = new THREE.Group();
  const rows = []; for (let s = a; s < b; s += DS) rows.push(s); rows.push(b);
  const shell = (outer) => {
    const pos = [], uv = [], idx = [], K0 = outer && !roma ? -3 : 0, K1 = outer && !roma ? NT + 3 : NT, nk = K1 - K0 + 1;
    rows.forEach(s => { pathAt(s, tpT); const lx = Math.cos(tpT.h), lz = -Math.sin(tpT.h), ry = roadY(s);
      for (let k = K0; k <= K1; k++) { const th = k / NT * Math.PI, cu = Math.cos(th), su = Math.sin(th), e = outer && roma ? 0.12 : 0.55;
        let u = Math.sign(cu) * Math.pow(Math.abs(cu), e), y = Math.sign(su) * Math.pow(Math.abs(su), 0.6);
        if (outer) { const n = roma ? 0 : fbm(s * 0.05, k * 0.4) * 0.5 + 0.5; u *= Rw + (roma ? 2.6 : 3.5 + 6 * n); y = ry - 0.4 + y * (Hh + (roma ? 2.6 : 5 + 9 * n)); }
        else { u *= Rw; y = ry - 0.4 + y * (Hh + 0.4); }
        const uw = squashU(s, u); pos.push(tpT.x + lx * uw, y, tpT.z + lz * uw); uv.push(k / NT * 6, s / 8); } });
    for (let j = 0; j < rows.length - 1; j++) for (let k = 0; k < nk - 1; k++) { const p0 = j * nk + k, p1 = p0 + 1, p2 = p0 + nk, p3 = p2 + 1; idx.push(p0, p2, p1, p1, p2, p3); }
    return { pos, uv, idx, nk, K0 };
  };
  const inner = shell(false), outer = shell(true), mat = roma ? tunRomaMat : tunRockMat;
  for (const sh of [inner, outer]) { const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(sh.pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(sh.uv, 2)); geo.setIndex(sh.idx); geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, mat); m.castShadow = true; m.receiveShadow = true; g.add(m); }
  // portals: close the gap between the vault and the outer shell at each mouth
  for (const [s, j] of [[A, 0], [B, rows.length - 1]]) { if ((j === 0 && a !== A) || (j && b !== B)) continue;
    const pos = [], uv = [], idx = []; for (let k = 0; k <= NT; k++) { const io = (j * inner.nk + k) * 3, oo = (j * outer.nk + k - outer.K0) * 3; pos.push(...inner.pos.slice(io, io + 3), ...outer.pos.slice(oo, oo + 3)); uv.push(k / NT * 6, 0, k / NT * 6, 1.2); if (k < NT) { const q = k * 2; idx.push(q, q + 1, q + 2, q + 1, q + 3, q + 2); } }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.setIndex(idx); geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, mat); m.castShadow = true; g.add(m); }
  // warm lamps along both sides of the vault
  const LB = new Builder(), lg = new THREE.BoxGeometry(0.45, 0.28, 1.8);
  for (let s = Math.ceil(a / 9) * 9; s < b; s += 9) { pathAt(s, tpT); const ry = roadY(s); for (const sd of [-1, 1]) { const u = sd * (Rw - 0.7), p = worldAt(s, u); LB.geo(lg, new THREE.Matrix4().compose(V3(p.x, ry + Hh * 0.62, p.z), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, tpT.h, sd * 0.5)), V3(1, 1, 1)), C(0xffffff)); } }
  if (LB.p.length) g.add(new THREE.Mesh(LB.build(), tunLampMat));
  return g;
}

// ---------- water ----------
function polarGrid() {
  const rings = [0], segs = 160; let rr = 1.5; while (rr < 9000) { rings.push(rr); rr *= rr < 300 ? 1.035 : 1.09; }
  const pos = [], idx = [];
  for (let i = 0; i < rings.length; i++) for (let j = 0; j < segs; j++) { const a = j / segs * Math.PI * 2; pos.push(Math.cos(a) * rings[i], 0, Math.sin(a) * rings[i]); }
  for (let i = 0; i < rings.length - 1; i++) for (let j = 0; j < segs; j++) { const a = i * segs + j, b = i * segs + (j + 1) % segs, c = a + segs, d = b + segs; idx.push(a, c, b, b, c, d); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); return g;
}
export const waterU = THREE.UniformsUtils.merge([THREE.UniformsLib.fog, { uTime: { value: 0 }, uSun: { value: V3() }, uHz: { value: V3() }, uZn: { value: V3() }, uSunCol: { value: new THREE.Color() }, uCam: { value: V3() } }]);
const waterMat = new THREE.ShaderMaterial({
  uniforms: waterU, fog: true, transparent: true, depthWrite: false, side: THREE.DoubleSide,
  vertexShader: `uniform float uTime; uniform vec3 uCam; varying vec3 vW;
  #include <fog_pars_vertex>
  float wave(vec2 p, vec2 d, float A, float L, float sp){ float k=6.2831/L; return A*sin(k*dot(d,p)-uTime*sp*k); }
  void main(){ vec4 wp = modelMatrix*vec4(position,1.); float dist = length(wp.xz-uCam.xz); float fade = 1.-smoothstep(120.,520.,dist);
    float h = wave(wp.xz,normalize(vec2(1.,.3)),.16,21.,3.2)+wave(wp.xz,normalize(vec2(.6,1.)),.10,11.,2.4)+wave(wp.xz,normalize(vec2(-.4,1.)),.06,6.,1.8);
    wp.y += h*fade; vW = wp.xyz; vec4 mvPosition = viewMatrix*wp; gl_Position = projectionMatrix*mvPosition;
    #include <fog_vertex>
  }`,
  fragmentShader: `uniform float uTime; uniform vec3 uSun, uHz, uZn, uSunCol; varying vec3 vW;
  #include <fog_pars_fragment>
  vec2 rip(vec2 p, vec2 d, float k, float s){ return d*cos(dot(d,p)*k+uTime*s); }
  void main(){ vec2 p=vW.xz; float dist=length(cameraPosition.xz-p); float df=1.-smoothstep(40.,500.,dist);
    vec2 g = rip(p,normalize(vec2(1.,.2)),1.3,2.1)*.10 + rip(p,normalize(vec2(-.3,1.)),2.1,2.9)*.07 + rip(p,normalize(vec2(.8,.9)),3.7,3.7)*.05 + rip(p,normalize(vec2(-1.,.4)),6.1,4.4)*.035 + rip(p,normalize(vec2(.2,-1.)),0.45,1.1)*.12 + rip(p,normalize(vec2(.5,-.8)),0.21,0.7)*.1;
    vec3 n = normalize(vec3(-g.x*mix(.3,1.,df),1.,-g.y*mix(.3,1.,df)));
    vec3 v = normalize(cameraPosition-vW); float fr=.02+.98*pow(1.-max(dot(n,v),0.),5.);
    vec3 r = reflect(-v,n); r.y=abs(r.y); vec3 skyc = mix(uHz,uZn,clamp(pow(r.y,.5),0.,1.));
    vec3 deep=vec3(.0,.26,.50), teal=vec3(.0,.70,.68); vec3 body=mix(teal,deep,smoothstep(60.,1400.,dist)*.9);
    vec3 col = mix(body,skyc,clamp(fr*.65,0.,.5));
    float sp = pow(max(dot(r,uSun),0.),500.)*9. + pow(max(dot(r,uSun),0.),60.)*.3; col += uSunCol*sp;
    float a = mix(.58,.97,clamp(fr+smoothstep(30.,260.,dist),0.,1.));
    gl_FragColor = vec4(col,a);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
    #include <fog_fragment>
  }`,
});
export const water = new THREE.Mesh(polarGrid(), waterMat); water.frustumCulled = false; water.renderOrder = 2; scene.add(water);
export const floor = new THREE.Mesh(new THREE.CircleGeometry(9000, 48).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: 0x0b3352 })); floor.position.y = -5; scene.add(floor);
export const foamMat = new THREE.ShaderMaterial({
  uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, { uTime: { value: 0 } }]), transparent: true, depthWrite: false, fog: true,
  vertexShader: `varying vec2 vUv;
  #include <fog_pars_vertex>
  void main(){ vUv=uv; vec4 mvPosition=modelViewMatrix*vec4(position,1.); gl_Position=projectionMatrix*mvPosition;
  #include <fog_vertex>
  }`,
  fragmentShader: `uniform float uTime; varying vec2 vUv;
  #include <fog_pars_fragment>
  void main(){ float w=sin(uTime*.9+vUv.y*.7)*.18; float x=vUv.x-.32-w; float line=smoothstep(.25,0.,abs(x))*(.55+.45*sin(vUv.y*9.+uTime*1.3)*sin(vUv.y*3.1));
   float back=smoothstep(.0,.5,-x+.2)*.25; float a=clamp(line+back*smoothstep(1.,.3,vUv.x),0.,1.)*.85; gl_FragColor=vec4(vec3(1.),a);
  #include <fog_fragment>
  }`,
});
foamMat.uniforms.uTime = waterU.uTime;

// ---------- sky, sun, clouds ----------
export const skyU = { uSun: { value: V3() }, uHz: { value: new THREE.Color() }, uZn: { value: new THREE.Color() }, uSunCol: { value: new THREE.Color() }, uCl: { value: 0 }, uClA: { value: new THREE.Color() }, uClB: { value: new THREE.Color() }, uT: swayU.uTime };
const skyMat = new THREE.ShaderMaterial({ uniforms: skyU, side: THREE.BackSide, depthWrite: false, fog: false, toneMapped: false,
  vertexShader: `varying vec3 vD; void main(){ vD = position; vec4 p = projectionMatrix*modelViewMatrix*vec4(position,1.); gl_Position = p.xyww; }`,
  fragmentShader: `uniform vec3 uSun, uHz, uZn, uSunCol, uClA, uClB; uniform float uCl, uT; varying vec3 vD;
  float hs(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*7.31+p.y*3.17); } float vs(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y); }
  void main(){ vec3 d = normalize(vD); float t = max(d.y, 0.); vec3 c = mix(uHz, uZn, pow(t, .45));
   if (d.y < 0.) c = uHz;
   float s = max(dot(d, normalize(uSun)), 0.);
   c += uSunCol * (pow(s, 6.)*.18 + pow(s, 64.)*.35); c = mix(c, vec3(1.,.98,.92), smoothstep(.9993,.9997,s));
   if (uCl > 0. && d.y > 0.) { // long wind-drawn streaks of cloud, thicker towards the horizon
     vec2 q = d.xz/(d.y+.16); q = vec2(q.x*.42+q.y*.16, q.y*1.25-q.x*.4)+uT*.004; float w = vs(q*1.1+4.)*2.; q += w*.35;
     float f = vs(q*1.3)*.5+vs(q*2.9+7.)*.26+vs(q*6.1)*.15+vs(q*13.)*.09; float k = smoothstep(.44,.78,f)*smoothstep(0.,.09,d.y)*uCl; c = mix(c, mix(uClA,uClB,smoothstep(.5,.85,f)*(.35+.65*(1.-t))+pow(s,5.)*.5), k*.85); }
   gl_FragColor = vec4(c, 1.);
   #include <colorspace_fragment>
  }` });
export const sky = new THREE.Mesh(new THREE.SphereGeometry(8000, 32, 16), skyMat); sky.frustumCulled = false; scene.add(sky);
export const sunDir = V3();
export const sun = new THREE.DirectionalLight(0xfff1dc, 3.2);
sun.castShadow = true;
{ const ms = GFX === 'hd' ? (isMobile ? 2048 : 4096) : isMobile ? 1536 : 4096; sun.shadow.mapSize.set(ms, ms); }
{ const c = sun.shadow.camera; const E = isMobile ? 30 : 45; c.left = -E; c.right = E; c.top = E; c.bottom = -E; c.near = 1; c.far = 300; }
sun.shadow.bias = -0.0003; sun.shadow.normalBias = 0.05; sun.shadow.radius = 3;
scene.add(sun, sun.target);
const hemi = new THREE.HemisphereLight(0xcfeeff, 0x9c8a5a, 0.5); scene.add(hemi);
const pmrem = new THREE.PMREMGenerator(renderer);
const skyScene = new THREE.Scene(); skyScene.add(new THREE.Mesh(new THREE.SphereGeometry(100, 32, 16), skyMat));
// what the car paint reflects: the sky, a darker sea/ground below the horizon (the classic horizon line on a car body),
// a few bright soft clouds and the sun
const envGround = new THREE.Mesh(new THREE.SphereGeometry(98, 32, 12, 0, Math.PI * 2, Math.PI / 2 + 0.02, Math.PI / 2 - 0.02), new THREE.MeshBasicMaterial({ color: 0x2d7d86, side: THREE.BackSide })); skyScene.add(envGround);
const envSun = new THREE.Mesh(new THREE.SphereGeometry(4, 12, 8), new THREE.MeshBasicMaterial({ color: new THREE.Color(9, 8, 7) })); skyScene.add(envSun);
for (let i = 0; i < 7; i++) { const a = i / 7 * Math.PI * 2 + 0.4, e = 0.12 + 0.2 * ((i * 37) % 10) / 10, m = new THREE.Mesh(new THREE.PlaneGeometry(38, 9), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.7, 1.7, 1.75), side: THREE.DoubleSide }));
  m.position.set(Math.cos(a) * Math.cos(e) * 92, Math.sin(e) * 92, Math.sin(a) * Math.cos(e) * 92); m.lookAt(0, 0, 0); skyScene.add(m); }
function envUpdate(roma) { envSun.position.copy(sunDir).multiplyScalar(90); envGround.material.color.set(roma ? 0xb08a62 : 0x2a7680); }
let envRT = null;
export const TIMES = [
  { name: 'Giorno', elev: 46, az: 205, skyH: 0xc9ecf8, skyZ: 0x2b86d9, fog: 0xc4e6f4, exp: 0.66, sun: 0xfff1dc, si: 3.4, hz: [0.78, 0.92, 0.97], zn: [0.17, 0.52, 0.85] },
  { name: 'Tramonto', elev: 7, az: 235, skyH: 0xffb27a, skyZ: 0x4a5fa8, fog: 0xf2b98c, exp: 0.58, sun: 0xffb070, si: 2.8, hz: [1.0, 0.68, 0.48], zn: [0.30, 0.38, 0.62] },
  { name: 'Sera', elev: 3, az: 250, skyH: 0xf0905e, skyZ: 0x141c4e, fog: 0x6a5a86, exp: 0.68, sun: 0xff8a5c, si: 1.1, hz: [0.6, 0.45, 0.5], zn: [0.1, 0.12, 0.3] },
  { name: 'Mattina', elev: 20, az: 120, skyH: 0xf4e6d4, skyZ: 0x4f95d6, fog: 0xd8e6ee, exp: 0.62, sun: 0xffe2b8, si: 3.0, hz: [0.86, 0.86, 0.88], zn: [0.30, 0.52, 0.80] },
  { name: 'Pomeriggio romano', elev: 38, az: 225, skyH: 0xfff0cf, skyZ: 0x2f8fec, fog: 0xf8e9cf, exp: 0.68, sun: 0xffe9c4, si: 3.3, hz: [1.0, 0.85, 0.7], zn: [0.3, 0.55, 0.85] },
  { name: 'Sera romana', elev: 11, az: 238, skyH: 0xffc08e, skyZ: 0x5b78d2, fog: 0xf7cba6, exp: 0.76, sun: 0xffbd84, si: 2.7, hz: [1.0, 0.7, 0.5], zn: [0.3, 0.4, 0.62] },
];
export function applyTime(i) {
  const t = TIMES[i];
  sunDir.setFromSphericalCoords(1, THREE.MathUtils.degToRad(90 - t.elev), THREE.MathUtils.degToRad(t.az));
  skyU.uSun.value.copy(sunDir); skyU.uHz.value.set(t.skyH); skyU.uZn.value.set(t.skyZ); skyU.uSunCol.value.set(t.sun);
  scene.fog.color.set(t.fog); renderer.toneMappingExposure = t.exp; sun.color.set(t.sun); sun.intensity = t.si;
  envUpdate(i >= 4); if (envRT) envRT.dispose(); envRT = pmrem.fromScene(skyScene); scene.environment = envRT.texture;
  waterU.uSun.value.copy(sunDir); waterU.uHz.value.set(...t.hz); waterU.uZn.value.set(...t.zn); waterU.uSunCol.value.set(t.sun);
  for (const c of clouds) c.material.color.set(i === 1 ? 0xffd2b0 : 0xffffff);
  return t.name;
}
const cloudTex = canvasTex(512, 256, (g, w, h) => {
  for (let i = 0; i < 60; i++) { const x = w * (0.15 + rnd(0, 0.7)), y = h * (0.38 + rnd(0, 0.28)) - Math.sin((x / w) * Math.PI) * 40, rr = rnd(22, 60); const gr = g.createRadialGradient(x, y - rr * 0.3, 0, x, y, rr); gr.addColorStop(0, 'rgba(255,255,255,.95)'); gr.addColorStop(0.6, 'rgba(236,242,250,.6)'); gr.addColorStop(1, 'rgba(210,222,238,0)'); g.fillStyle = gr; g.beginPath(); g.arc(x, y, rr, 0, 7); g.fill(); }
});
// smooth time of day: k = 0 morning, 0.5 midday, 1 sunset over the sea
const _ca = new THREE.Color(), _cb = new THREE.Color(); let envK = -1, envRoma = false;
const lc = (a, b, t, out) => out.set(_ca.set(a).lerp(_cb.set(b), t));
// the two highways: city from deep violet night to dawn, desert from golden afternoon to dusk
const ST = { citta: [{ sH: 0x6a4a92, sZ: 0x1a1648, fog: 0x3a2c5c, sg: 0xb05a88, cA: 0x4a3880, cB: 0xb078b4, exp: 0.86, sun: 0xffc9a4, si: 0.95, el: 64, az: 20, h: 0x7466a8, g: 0x6a4038, hi: 0.62, n: 1, d: 0.0021, env: 0.75 },
  { sH: 0xffb08a, sZ: 0x4a5698, fog: 0xb98a9e, sg: 0xffb070, cA: 0x9a6a90, cB: 0xffc4a0, exp: 0.74, sun: 0xffc090, si: 2.3, el: 16, az: 24, h: 0xb9a4d0, g: 0x8a6a60, hi: 0.75, n: 0.42, d: 0.0017, env: 0.95 }],
  deserto: [{ sH: 0xffd2a0, sZ: 0x3f7cc4, fog: 0xeab98c, sg: 0xffd9a0, cA: 0xf4d8c4, cB: 0xffffff, exp: 0.62, sun: 0xffdca8, si: 3.3, el: 30, az: -58, h: 0xcfdcf0, g: 0xc07a4c, hi: 0.55, n: 0, d: 0.0011, env: 0.9 },
  { sH: 0xff8450, sZ: 0x3a3272, fog: 0xc07a72, sg: 0xffa050, cA: 0x8a4a78, cB: 0xff9a78, exp: 0.7, sun: 0xff9a5c, si: 2.7, el: 8, az: -38, h: 0xa890c8, g: 0xa8583c, hi: 0.6, n: 0.35, d: 0.0013, env: 0.95 }],
  neve: [{ sH: 0xffd8c8, sZ: 0x4f86cc, fog: 0xdfe4f0, sg: 0xffe0c0, cA: 0xe8e4f0, cB: 0xffffff, exp: 0.56, sun: 0xffe6cc, si: 3.0, el: 24, az: -50, h: 0xcfe0ff, g: 0xb8c4dc, hi: 0.6, n: 0, d: 0.0016, env: 0.9 },
  { sH: 0xf0a0a8, sZ: 0x3a4690, fog: 0xa8a0c4, sg: 0xffb090, cA: 0x8a80b0, cB: 0xffc0b8, exp: 0.62, sun: 0xffb090, si: 2.3, el: 9, az: -36, h: 0xb0b0e4, g: 0x8890c0, hi: 0.7, n: 0, d: 0.0018, env: 0.95 }],
  vulcano: [{ sH: 0xd0683e, sZ: 0x33263e, fog: 0x6a3a34, sg: 0xff8a50, cA: 0x2c2028, cB: 0xd0705a, exp: 0.95, sun: 0xffd0b0, si: 3.0, el: 26, az: 60, h: 0xc09aa0, g: 0xb04a28, hi: 1.1, n: 0.6, d: 0.0017, env: 0.8 },
  { sH: 0xd8502a, sZ: 0x160f1e, fog: 0x522428, sg: 0xff6a30, cA: 0x1c141c, cB: 0xe0643c, exp: 1.0, sun: 0xffb088, si: 2.4, el: 34, az: 40, h: 0xa07a90, g: 0xc04c24, hi: 1.15, n: 1, d: 0.0021, env: 0.75 }] };
const _sd = V3();
function stradaTime(k) { const [A, B] = ST[THEME], t = k * k * (3 - 2 * k), L = (x, y) => x + (y - x) * t, el = L(A.el, B.el), az = L(A.az, B.az), dg = THREE.MathUtils.degToRad;
  sunDir.setFromSphericalCoords(1, dg(90 - el), dg(az)); _sd.setFromSphericalCoords(1, dg(90 - (THEME === 'citta' ? L(-5, 4) : el)), dg(az)); skyU.uSun.value.copy(_sd); lc(A.sH, B.sH, t, skyU.uHz.value); lc(A.sZ, B.sZ, t, skyU.uZn.value); lc(A.sg, B.sg, t, skyU.uSunCol.value); skyU.uCl.value = 1; lc(A.cA, B.cA, t, skyU.uClA.value); lc(A.cB, B.cB, t, skyU.uClB.value);
  lc(A.fog, B.fog, t, scene.fog.color); scene.fog.density = L(A.d, B.d); renderer.toneMappingExposure = L(A.exp, B.exp); lc(A.sun, B.sun, t, sun.color); sun.intensity = L(A.si, B.si); lc(A.h, B.h, t, hemi.color); lc(A.g, B.g, t, hemi.groundColor); hemi.intensity = L(A.hi, B.hi); scene.environmentIntensity = L(A.env, B.env);
  const n = L(A.n, B.n); nightLevel(THEME === 'citta' ? n : 0, t); starMat.opacity = THEME === 'citta' ? 0.5 * (1 - t) : 0.4 * sstep(0.6, 1, t); stars.visible = starMat.opacity > 0.05; floor.material.color.copy(scene.fog.color).multiplyScalar(THEME === 'citta' ? 0.35 : 0.8);
  if (Math.abs(k - envK) > 0.08 || envK < 0 || envRoma !== THEME) { envK = k; envRoma = THEME; envSun.position.copy(sunDir).multiplyScalar(90); envGround.material.color.set({ citta: 0x241a30, neve: 0xc4d0e4, vulcano: 0x3a1a14 }[THEME] || 0x9a5a38); if (envRT) envRT.dispose(); envRT = pmrem.fromScene(skyScene); scene.environment = envRT.texture; } }
export function applyTimeK(k) {
  k = Math.min(1, Math.max(0, k)); if (isStrada()) return stradaTime(k); skyU.uCl.value = 0; const roma = THEME === 'roma';
  // the coast goes morning -> midday -> sunset; Rome ("Roma romantica") goes from a bright golden afternoon to a rosy evening with the lamps on
  const A = roma ? TIMES[4] : k < 0.5 ? TIMES[3] : TIMES[0], B = roma ? TIMES[5] : k < 0.5 ? TIMES[0] : TIMES[1]; let t = roma ? k : k < 0.5 ? k * 2 : (k - 0.5) * 2; t = t * t * (3 - 2 * t);
  const L = (x, y) => x + (y - x) * t;
  sunDir.setFromSphericalCoords(1, THREE.MathUtils.degToRad(90 - L(A.elev, B.elev)), THREE.MathUtils.degToRad(L(A.az, B.az)));
  skyU.uSun.value.copy(sunDir); lc(A.skyH, B.skyH, t, skyU.uHz.value); lc(A.skyZ, B.skyZ, t, skyU.uZn.value); lc(A.sun, B.sun, t, skyU.uSunCol.value);
  lc(A.fog, B.fog, t, scene.fog.color); renderer.toneMappingExposure = L(A.exp, B.exp); lc(A.sun, B.sun, t, sun.color); sun.intensity = L(A.si, B.si);
  waterU.uSun.value.copy(sunDir); waterU.uHz.value.set(...A.hz.map((v, i) => L(v, B.hz[i]))); waterU.uZn.value.set(...A.zn.map((v, i) => L(v, B.zn[i]))); waterU.uSunCol.value.copy(sun.color);
  if (roma) for (const c of clouds) lc(0xffffff, 0xffc9b8, t, c.material.color); else { const cc = k > 0.5 ? (k - 0.5) * 2 : 0; for (const c of clouds) lc(0xffffff, 0xffd2b0, cc, c.material.color); }
  scene.fog.density = roma ? 0.00034 : 0.0008; const night = roma ? sstep(0.35, 1, t) * 0.75 : 0; romaNight(night); hemi.intensity = (roma ? 0.6 : 0.5) - 0.2 * night; scene.environmentIntensity = roma ? 0.7 : 1; if (roma) { hemi.color.set(0xffeeda); hemi.groundColor.set(0xd9a878); } else { hemi.color.copy(HEMI0); hemi.groundColor.copy(HEMI1); } starMat.opacity = night * 0.5; stars.visible = night > 0.1;
  if (Math.abs(k - envK) > 0.06 || envK < 0 || envRoma !== roma) { envK = k; envRoma = roma; envUpdate(roma); if (envRT) envRT.dispose();
    const zn = skyU.uZn.value.clone(); if (roma) skyU.uZn.value.lerp(_ca.set(0xf4e8e6), 0.6); // Rome: the light that fills the shadows is warm, not sky blue
    envRT = pmrem.fromScene(skyScene); skyU.uZn.value.copy(zn); scene.environment = envRT.texture; }
}
const HEMI0 = hemi.color.clone(), HEMI1 = hemi.groundColor.clone();
export const clouds = [];
for (let i = 0; i < 30; i++) { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: cloudTex, fog: false, depthWrite: false, opacity: 0.92, toneMapped: false })); const a = rnd(0, 6.28), d = rnd(900, 3600), s = rnd(300, 900); m.userData = { x: Math.cos(a) * d, z: Math.sin(a) * d, y: rnd(260, 700) }; m.scale.set(s * 2, s, 1); scene.add(m); clouds.push(m); }

// ---------- layered far mountains: three rings of ridges that fade into the haze (aerial perspective, follows the time of day) ----------
export const farHills = new THREE.Group(); farHills.renderOrder = -1;
{
  const L = [{ r: 760, h0: 40, h1: 150, col: 0x3d7448, f: 3.0 }, { r: 1150, h0: 70, h1: 230, col: 0x4e7c78, f: 2.2 }, { r: 1650, h0: 110, h1: 330, col: 0x6f8fa6, f: 1.6 }];
  L.forEach((l, li) => {
    const N = 480, pos = [], idx = [];
    for (let i = 0; i <= N; i++) {
      const a = i / N * Math.PI * 2, ca = Math.cos(a), sa = Math.sin(a);
      // ridge profile: big shapes + sharp karst peaks; seamless around the circle
      const n = fbm(ca * l.f + li * 7.1 + 10, sa * l.f + li * 3.3 + 10), p = Math.pow(Math.abs(Math.sin(a * (5 + li * 3) + li)), 3) * (0.5 + n);
      const h = l.h0 + (l.h1 - l.h0) * Math.max(0, n * 1.25 - 0.1) + p * 30 * (li + 1);
      pos.push(ca * l.r, -30, sa * l.r, ca * l.r, h, sa * l.r);
      if (i < N) { const k = i * 2; idx.push(k, k + 2, k + 1, k + 1, k + 2, k + 3); }
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx);
    const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: l.col, side: THREE.DoubleSide, fog: true })); m.frustumCulled = false; m.renderOrder = -1 - li; farHills.add(m);
  });
  scene.add(farHills);
}
// stars for the Roman evening (they ride along with the far hills, i.e. with the camera)
const starMat = new THREE.PointsMaterial({ color: 0xfff6e0, size: 2.2, sizeAttenuation: false, transparent: true, opacity: 0, fog: false, depthWrite: false, toneMapped: false });
const stars = (() => { const p = []; for (let i = 0; i < 900; i++) { const a = rnd(0, 6.283), e = Math.asin(rnd(0.12, 1)), R = 1500; p.push(Math.cos(a) * Math.cos(e) * R, Math.sin(e) * R, Math.sin(a) * Math.cos(e) * R); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); const m = new THREE.Points(g, starMat); m.frustumCulled = false; m.visible = false; farHills.add(m); return m; })();

// ---------- switching between the island coast and Rome ----------
const cobbleTex = canvasTex(512, 1024, (g, w, h) => { // sampietrini: rounded warm stones laid in fans
  g.fillStyle = '#a39488'; g.fillRect(0, 0, w, h); const st = 18;
  for (let y = -40; y < h + 40; y += st) for (let x = 0; x < w; x += 16) { const px = x + (Math.round(y / st) & 1) * 8, a = (px % 128) / 128 - 0.5, py = y + 34 * (4 * a * a), v = rnd(188, 222) | 0; // each row bows into arcs
    for (const oy of [0, h, -h]) if (py + oy > -20 && py + oy < h + 20) { g.fillStyle = `rgb(${v},${v - 7},${v - 16})`; g.beginPath(); g.roundRect(px + 1, py + oy, 14, 15, 5); g.fill(); g.fillStyle = 'rgba(255,250,240,.16)'; g.beginPath(); g.roundRect(px + 3, py + oy + 2, 9, 5, 2.5); g.fill(); } }
  for (let y = 0; y < h; y += 64) { g.fillStyle = (y / 64) % 2 ? '#fff6e6' : '#ff8a3a'; g.fillRect(0, y, w * 0.035, 64); g.fillRect(w * 0.965, y, w * 0.035, 64); } // orange and white kerbs
}, true);
const cobbleN = normalFrom(cobbleTex, 5);
export let floorY = -5; horizon.visible = false; farHills.add(horizon);
export function applyTheme(t) {
  const roma = t === 'roma', st = t !== 'roma' && t !== 'coast'; water.visible = !roma && !st; envK = -1; for (const c of clouds) c.visible = !st; horizonFor(t); horizon.visible = st;
  floor.material.color.set(roma ? 0xb9c07c : 0x0b3352); floor.position.y = floorY = roma ? 19.4 : t === 'citta' ? -3 : st ? 1.2 : -5;
  roadMat.map = roma ? cobbleTex : roadTex; roadMat.normalMap = roma ? cobbleN : roadN; roadMat.normalScale.setScalar(roma ? 0.6 : 0.8); roadMat.needsUpdate = true;
  for (const m of farHills.children) if (m !== horizon && m !== stars) m.visible = !st;
}
