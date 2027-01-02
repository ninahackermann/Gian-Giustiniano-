import * as THREE from 'three';
import { balzi } from './rimbalzi.js'; import { giunglaChunk } from './giungla.js';
import { termeK, dirupo, dunaK, colata, giunglaK, balzoDi, CUORE, golaK, vuoto, forma, monte, monteY, CM, renderer, scene, C, rng, vnoise, fbm, lerp, clamp, sstep, isMobile, DS, PX, PZ, PH, ensure, pathAt, worldAt, roadY, heightAt, beachW, ROAD_HW, ROMA_L, ROMA_BENDS, bendLen, rs as romaS, voidOn, wadeK, GIRO, tourMix, groundMix, useTheme, quota, CHASM, chasmChunk, chasmK, seaDip, hillY, THEME, inStairs, flatAt, duneK, tunnelsIn, inTunnel, normalFrom, squashU, GFX, isStrada, padK, lavaY, lavaK, shoreU, hasSea } from './core.js';
import { makePerson, facingRoad } from './people.js';
import { terrosa, affiora, bancoK, stradaQui } from './strade.js';
import { timeU, RWS, stradaRoad, cittaChunk, desertoChunk, horizon, horizonFor, nightLevel } from './strade.js';
import { costaChunk } from './orto.js'; import { strisceVolo } from './mongolfiere_costa.js'; import { jazzChunk } from './jazz.js'; import { vitaChunk } from './vita.js'; import { ERE_S, passaggio, nucleoK, albaK, burroneK, BURR, suChitarra, valleK } from './core.js'; import { fangoStrip, sotto } from './fango.js';
import { termeChunk } from './geyser.js';
import { fondale, fondoK, inMolo, sottoMolo, sabbiaMolo, inSalita, inFonti, sabbiaSalita } from './core.js';
import { sabbieK, sabbiaSu } from './core.js';
import { concaK, ericaK } from './core.js';
import { luceMix } from './core.js'; // (Gran Tour: the light at the doors, giro.js)
import { SMERALDO, smeraldoQ } from './core.js'; // (the green lake of the Volcano, terranera.js)
import { SCENE } from './core.js';
import { inStazione } from './core.js';
import { inPonte } from './core.js';
import { inLucc } from './core.js'; import { dipinta, granelli, prepara } from './core.js';
export const preparaStrade = temi => { for (const t of temi) { const m = stradaRoad(t); prepara(m.map); prepara(m.normalMap); } }; // the roads of the Gran Tour, before the start
import { vulcanoTutto } from './basalto.js';
import { neveTutto, saltoSci, sciY } from './ghiaccio.js'; import { SCI, balziFra, suPingui } from './core.js';
import { ospiti, faroChunk, isolaChunk, ahead, aheadFor, aheadLight } from './paesaggi.js';
import { grana } from './vero.js';
import { luceNuova } from './luce.js';
import { nubiU, NUBI, FASE, CIELO, CIELO_U } from './cielo.js';
import { libroChunk } from './libro_fogli.js'; import { paginaM } from './carta.js';
import { sottoD } from './core.js'; import { dolciChunk } from './dolci.js'; import { terraDolci } from './dolci_materie.js';
import { romaChunk, romaPark, romaNight } from './roma.js';
import { Isola, VERDE, isolaReady, isolaBoat } from './isola.js';
const RD = ROAD_HW - 4.75;

const ANISO = Math.min(isMobile && GFX !== 'hd' ? 4 : 16, renderer.capabilities.getMaxAnisotropy()); // on a phone more than this costs a lot and is not seen
export function canvasTex(w, h, draw, rep = false, srgb = true) {
  const seme = quadri += 97, t = dipinta(w, h, (g, w, h) => { const q = R0; R0 = rng(seme); draw(g, w, h); R0 = q; }); /* each picture has its own dice: it does not matter when it is painted */
  if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = ANISO;
  if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping;
  return t;
}
let R0 = rng(4242), quadri = 4242; const rnd = (a = 0, b = 1) => a + (b - a) * R0();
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
  granelli(g, w, h, 26000, o => { o[0] = rnd(0, w); o[1] = rnd(0, h); const l = rnd(55, 98) / 100, t = rnd(35, 48) / 60, s = rnd(15, 45) / 100 * (1 - Math.abs(2 * l - 1)); o[4] = 255 * (l + s / 2); o[5] = 255 * (l - s / 2 + s * t); o[6] = 255 * (l - s / 2); o[7] = rnd(0.3, 0.8); o[2] = rnd(0.8, 2); o[3] = rnd(0.8, 2); });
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
  g.fillStyle = '#625f5b'; g.fillRect(0, 0, w, h);
  granelli(g, w, h, 40000, o => { const v = rnd(55, 115) | 0; o[4] = v + 14; o[5] = v + 11; o[6] = v + 7; o[7] = rnd(.25, .6); o[0] = rnd(0, w); o[1] = rnd(0, h); o[2] = rnd(1, 2.6); o[3] = rnd(1, 2.6); });
  for (const x of [0.25, 0.75]) { const gr = g.createLinearGradient(w * (x - .1), 0, w * (x + .1), 0); gr.addColorStop(0, 'rgba(25,25,28,0)'); gr.addColorStop(.5, 'rgba(25,25,28,.32)'); gr.addColorStop(1, 'rgba(25,25,28,0)'); g.fillStyle = gr; g.fillRect(w * (x - .1), 0, w * .2, h); }
  g.strokeStyle = 'rgba(40,38,36,.32)'; for (let i = 0; i < 7; i++) { let x = rnd(60, w - 60), y = rnd(0, h); g.lineWidth = rnd(0.7, 1.3); g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 14; k++) { x += rnd(-7, 7); y += rnd(-4, 16); g.lineTo(x, y); } g.stroke(); }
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
const uPav = { value: 0 }; // 1 in Rome: the ground beside the road is paved with stone slabs
const uCau = { value: 0 }, uPra = { value: 0 }; // uPra: 1 on the moor of the Faro
export const terrainMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95 });
terrainMat.onBeforeCompile = sh => {
  Object.assign(sh.uniforms, { tG: { value: grassTex }, tS: { value: sandTex }, tR: { value: rockTex }, tJ: { value: jungleTex }, uPav, uGr: { value: grana }, uCau, uPra, uTw: timeU });
  sh.vertexShader = 'attribute vec4 tw; varying vec4 vTw; varying vec3 vWp;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vTw = tw; vWp = (modelMatrix*vec4(transformed,1.)).xyz;');
  sh.fragmentShader = 'uniform sampler2D tG,tS,tR,tJ,uGr; uniform float uPav,uCau,uPra,uTw; varying vec4 vTw; varying vec3 vWp;\n' + sh.fragmentShader.replace('#include <map_fragment>', `
    vec4 w0 = vTw; vec2 q = vWp.xz * 0.22, q2 = vWp.xz * 0.027 + vec2(.37,.11);
    vec4 w = vTw / max(0.001, vTw.x+vTw.y+vTw.z+vTw.w); bvec4 c_e = greaterThan(w, vec4(${isMobile ? '.02' : '.004'})); // a picture is read only where it can be seen
    vec3 cg = vec3(0.), cs = vec3(0.), cr = vec3(0.), cj = vec3(0.);
    bool prato = c_e.x && uPra < .5; // (the moor of the Faro has a colour of its own, below)
    if (prato) cg = texture2D(tG, q).rgb * (0.75 + 0.5*texture2D(tG, q2).g*1.6);
    if (c_e.y) cs = texture2D(tS, q * 0.8).rgb * (0.9 + 0.2*texture2D(tS, q2).r);
    if(uPav>.5){ vec2 k=vWp.xz*mat2(.8,.6,-.6,.8)/vec2(1.5,.9); k.x+=.5*mod(floor(k.y),2.); vec2 b=abs(fract(k)-.5); float id=fract(sin(dot(floor(k),vec2(12.99,78.2)))*437.5), nr=1.-smoothstep(18.,70.,length(vViewPosition)); float j=max(smoothstep(.480,.5,b.x),smoothstep(.468,.5,b.y))*nr; vec4 t1=texture2D(uGr,vWp.xz*.021),t2=texture2D(uGr,vWp.xz*.13); cs=vec3(.40,.365,.31)*(.62+.6*t1.r)*(.82+.36*mix(.5,id,nr))*(.72+.5*t2.g)*(1.-.5*j); }
    // slopes: the same pictures laid from the side, so that nothing is pulled long where the ground is steep
    vec3 wN = normalize((vec4(vNormal, 0.) * viewMatrix).xyz); float sideK = smoothstep(.35, .65, abs(wN.x) / (abs(wN.x) + abs(wN.z) + 1e-4)), stp = smoothstep(.80, .55, abs(wN.y));
    if (stp > 0.) { vec2 sA = vWp.xy * .22 + .3, sB = vWp.zy * .22; if (prato) cg = mix(cg, mix(texture2D(tG, sA).rgb, texture2D(tG, sB).rgb, sideK) * (0.75 + 0.8*texture2D(tG, q2).g), stp); if (c_e.y && uPav < .5) cs = mix(cs, mix(texture2D(tS, sA*.8).rgb, texture2D(tS, sB*.8).rgb, sideK) * (0.9 + 0.2*texture2D(tS, q2).r), stp); }
    if (c_e.x) { if (prato) { cg*=vec3(1.12,.78,.66); cg=mix(vec3(dot(cg,vec3(.3,.59,.11))),cg,.86); cg=mix(cg,cg*vec3(1.35,1.12,.72),smoothstep(.42,.68,texture2D(uGr,vWp.xz*.013).r)*.75); }
      else { // the moor: grass that the sheep keep short, straw, heather far off, and the wind that combs it in paler waves
        vec2 P = vWp.xz; float a = texture2D(uGr, P*.0047).r, b = texture2D(uGr, P*.019+.3).g, c1 = texture2D(uGr, P*.083+.6).r, e = texture2D(uGr, P*.37).g, on = texture2D(uGr, P*.0085-vec2(uTw*.0100,uTw*.0035)).g, fi = dot(texture2D(tG, q*1.35).rgb, vec3(1.1));
        vec3 g = mix(vec3(.112,.150,.034), vec3(.305,.340,.086), clamp(b*.55+c1*.40+e*.30-.12, 0., 1.)); g = mix(g, vec3(.41,.345,.140), smoothstep(.46,.66,a*.6+b*.4)*.62); g = mix(g, vec3(.225,.125,.165), smoothstep(.58,.70,texture2D(uGr, P*.0115+.77).r*.7+c1*.3)*.42*smoothstep(20.,70.,length(vViewPosition)));
        g *= (.80+.40*smoothstep(.42,.66,on))*(.62+.62*fi); cg = g*vec3(.80,.77,1.20); } }
    if (c_e.z) { vec3 cR2; cr = mix(texture2D(tR, vWp.xy*.12).rgb, texture2D(tR, vWp.zy*.12+.4).rgb, sideK), cR2 = mix(texture2D(tR, vWp.xy*vec2(.031,.037)+.2).rgb, texture2D(tR, vWp.zy*vec2(.031,.037)).rgb, sideK);
    cr = mix(cr, cR2, .35 + .35*smoothstep(30., 160., length(vViewPosition))) * (0.72 + 0.56*texture2D(uGr, vWp.xz*.017 + vWp.y*.021).r); } // two sizes mixed: no wallpaper from afar
    if (c_e.w) cj = vec3(1.18,.86,.80) * texture2D(tJ, q).rgb * (0.8 + 0.4*texture2D(tJ, q2).g*1.5);
    diffuseColor.rgb *= cg*w.x*1.6 + cs*w.y*1.2 + cr*w.z*1.7 + cj*w.w*1.25;
    if(uCau>0.&&vWp.y<.05){ float cn=smoothstep(90.,15.,length(vViewPosition)); if(cn>0.){ // the light dancing on the bed of the lagoon
      vec2 c=vWp.xz*.62; c+=.55*vec2(tn(c*.8+uTw*.35),tn(c*.8+vec2(7.3,uTw*.31))); float k1=1.-abs(2.*tn(c+vec2(uTw*.22,0.))-1.), k2=1.-abs(2.*tn(c*1.37-vec2(4.,uTw*.27))-1.); diffuseColor.rgb*=.93+cn*uCau*1.5*pow(k1*k2,5.)*smoothstep(.05,-.18,vWp.y)*smoothstep(-3.4,-.8,vWp.y); } }`)
    .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
${isMobile ? `    { float fd = smoothstep(46., 6., length(vViewPosition)); if (fd > 0.) { vec2 gd = (texture2D(uGr, vWp.xz*.31).rg-.5)*1.1 + (texture2D(uGr, vWp.zx*.87+.4).gr-.5)*.6 + w.y*.30*vec2(cos(vWp.x*7.+vWp.z*3.4),.5*cos(vWp.x*7.+vWp.z*3.4)); normal = normalize(normal - fd*.42*(viewMatrix*vec4(gd.x,0.,gd.y,0.)).xyz); } }` : `    { float fd = smoothstep(46., 6., length(vViewPosition)); if (fd > 0.) { // wind ripples in the sand and grain in the ground, near the camera
      vec2 e = vec2(.05, 0.); float rp = w.y; vec2 P = vWp.xz; float h0 = hgt(P,rp); vec2 gd = vec2(hgt(P+e.xy,rp)-h0, hgt(P+e.yx,rp)-h0)/.05; normal = normalize(normal - fd*.55*(viewMatrix*vec4(gd.x,0.,gd.y,0.)).xyz); } }`}`);
  sh.fragmentShader = 'float th(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*7.31+p.y*3.17); } float tn(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(th(i),th(i+vec2(1,0)),f.x),mix(th(i+vec2(0,1)),th(i+vec2(1,1)),f.x),f.y); }\nfloat hgt(vec2 p, float rp){ return tn(p*.9)*.34 + tn(p*3.7)*.12 + rp*.055*sin(p.x*7.+p.y*3.4+tn(p*.7)*7.) + tn(p*13.)*.028; }\n' + sh.fragmentShader;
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
    for (let q = 0; q < 3; q++) if ((ny > 0.25 && r() < 0.6) || (y > H * 0.82 && r() < 0.75)) {
      const nrm = V3(nA.getX(i), nA.getY(i), nA.getZ(i)), sz = 2.4 + r() * 3.2, ax = V3(r() - .5, 0, r() - .5).normalize();
      L.card(V3(x, y - sz * 0.25, z), ax.multiplyScalar(sz), V3(0, sz, 0), r() < 0.5 ? REG.leaf2 : REG.leaf, nrm.add(V3(0, 0.6, 0)).normalize(), C('#b9b08c').multiplyScalar(0.45 + r() * 0.35), 0, 0.15);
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
export const COLS = [112, 95, 82, 70, 60, 52, 45, 39, 34, 29.5, 25.5, 22, 18.5, 15.5, 13, 10.8, 8.8, 7, 5.0, -5.0, -6.5, -8.2, -10, -12, -14.5, -17.5, -21, -25, -30, -36, -43, -51, -60, -70, -81, -93, -106, -122, -140].map(u => Math.abs(u) <= 22 ? u + Math.sign(u) * RD : u);
const COLS_V = [140, 116, 96, 80, 67, 56, 47, 40, 34.5, 30, 26.5, 23.8, 21.6, 19.9, 18.4, 17.3, 15.8, 14.2, 12.6, 11, 5].flatMap(u => [u, -u]).sort((a, b) => b - a); // Origini: closer together at the banks
const millets = []; export const pads = [], S00 = ci => ci * 160;
// the ground of the first people's valley is never one flat lawn: darker undergrowth, bare earth, scree at the foot of the cliffs
const valleSuolo = (s, u, n) => { const a = Math.abs(u), j = sstep(-0.05, 0.42, vnoise(s * 0.047, u * 0.06) + 0.25 * sstep(24, 58, a)), g = sstep(54, 78, a + 9 * n) * 0.8, t = 0.75 * sstep(0.05, 0.5, vnoise(s * 0.085 + 7, u * 0.09 + 3)) * (1 - j), v = (1 - g) * (1 - t); return [v * (1 - 0.8 * j) * 0.85, v * (1 - 0.8 * j) * 0.15 + (1 - g) * t, g, v * 0.8 * j, ...[[0.86, 0.90, 0.54], [0.70, 0.86, 0.47], [0.80, 0.62, 0.42], [0.78, 0.68, 0.56]].reduce((c, k, i) => c.map((x, q) => x + k[q] * [v * (1 - j), v * j, (1 - g) * t, g][i]), [0, 0, 0])]; };
// chunks are built in small steps spread over several frames, so streaming the road never causes a hitch
export function buildChunk(ci, extras) { const it = buildChunkSteps(ci, extras); let r; while (!(r = it.next()).done); return r.value; }
import { TRATTI as PASTA } from './pasta.js'; // in Rome the jumps are made of pasta
import { alMercato } from './mercato.js';
import { anticipa } from './rete.js';
// A stretch under construction stands here, outside the scene, until its last step: whatever moves by itself in it (the blocks one bounces on, the boats, the whales) asks whether its stretch is still
// somewhere, and must not believe that it has been taken down. Whoever gives up half way says it.return()
const cantiere = new THREE.Group();
const CUBI_ROMA = { 6: 128, 23: 20, 24: 0 }; // (in Rome never a row of cubes under the she-wolf nor in front of the Mouth of Truth, roma_vivo.js)
export function* buildChunkSteps(ci, extras) { const grp = new THREE.Group(); cantiere.add(grp); try { return yield* costruisci(ci, extras, grp); } finally { cantiere.remove(grp); } }
function* costruisci(ci, extras, grp) {
  if (THEME === 'roma') { const n = ROMA_L / (CH * DS); ci = ((ci % n) + n) % n; } // the Rome circuit repeats: chunk 21 is chunk 0 again
  const r = rng(ci * 7919 + 13);
  const i0 = ci * CH, i1 = i0 + CH; ensure(i1 + 1);
  const strada = isStrada(), mix = GIRO && [S00(ci) + 1, S00(ci) + 159].some(q => tourMix(q).w > 0); let mixW = 0;
  // the colours of the ground at a point, for the landscape in use
  const tinta = (s, u, y, n, bw, tc, tw) => {
      let w = [0, 0, 0, 0], c = 1;
      if (THEME === 'roma') { const a = Math.abs(u), foro = sstep(romaS(426) - 90, romaS(426) - 80, s) * sstep(romaS(426) + 94, romaS(426) + 82, s) * (u > 0 ? sstep(16, 20, a) : 0) * (0.55 + 0.45 * sstep(-0.3, 0.3, n)), piazza = u < 0 ? sstep(ROMA_BENDS[3][0] - 53, ROMA_BENDS[3][0] - 43, s) * sstep(ROMA_BENDS[3][0] + bendLen(3) + 12, ROMA_BENDS[3][0] + bendLen(3), s) * sstep(96, 88, a) : 0, gr = romaPark(s) ? sstep(13, 16, a) * (1 - piazza) : Math.max(foro, sstep(70, 90, a)); w = [gr, 1 - gr, 0, 0]; c = (gr ? 0.95 : 0.82) + n * 0.06; }
      else if (THEME === 'jazz') { const a = Math.abs(u), v = Math.max(sstep(58, 74, a + n * 6), valleK(s)), q = lerp(0.40 + n * 0.05, 0.62 + n * 0.1, v); tw.push(v, 1 - v, 0, 0); tc.push(q, q * lerp(0.98, 0.95, v), q * lerp(1.12, 0.7, v)); return; } // pavements, then gardens
      else if (THEME === 'libro' || THEME === 'dolci') { tc.push(s, u, y - roadY(s)); tw.push(n, 0, 0, 0); return; } // the page works out its own colours (carta.js)
      else if (THEME === 'vita') { const [i, w] = passaggio(s, 0.8), G = [[0, 0.35, 0.65, 0, 0.135, 0.116, 0.126], [0.1, 0.9, 0, 0, 0.34, 0.66, 0.62], [0, 1, 0, 0, 0.92, 0.52, 0.66], [0, 0.85, 0.15, 0, 0.72, 0.86, 0.94], [0.75, 0.2, 0.05, 0, 0.80, 0.92, 0.52], [0.3, 0.7, 0, 0, 0.7, 0.74, 0.8], [0.25, 0, 0, 0.75, 0.74, 0.92, 0.48], [0.70, 0.30, 0, 0, 0.88, 0.88, 0.54]], A = G[Math.max(0, i - 1)], B = i === 7 ? valleSuolo(s, u, n) : G[i], q = 1 + 0.28 * n + (i === 1 || i === 2 ? 0.3 * vnoise(s * 0.09, u * 0.09) : 0), hot = 0.16 * sstep(ERE_S[1], ERE_S[1] - 60, s) * sstep(30, 42, Math.abs(u)) * sstep(1.4, 0.2, Math.abs(y - roadY(s) + 2.1)); // the ground of the eight ages; around the lakes of cold lava a little warmth is left
        const nu = i === 2 || i === 3 ? nucleoK(s) : 0; // in the nucleus the floor is violet
        const rk = Math.max(burroneK(s, u), burroneK(s - 3, u), burroneK(s + 3, u)), fd = rk * sstep(20, 24, roadY(s) - y); // the walls of the ravine are bare rock, its floor wet gravel
        tw.push(...[0, 1, 2, 3].map(k => lerp(lerp(A[k], B[k], w), [0, 0.55 * fd, 1 - 0.55 * fd, 0][k], rk))); tc.push(...[4, 5, 6].map((k, j) => lerp(lerp(A[k], B[k], w) * q * lerp(1, [0.40, 0.42, 1.0][j], nu) + hot * [0.55, 0.10, 0.02][j], [1.02, 0.80, 0.62][j] * (0.72 + 0.34 * Math.sin(y * 1.7 + 2 * n)) * lerp(1, 0.5, fd), rk))); return; }
      else if (THEME === 'neve') { const a = Math.abs(u), slope = Math.max(Math.abs(heightAt(s, u - 3) - heightAt(s, u + 3)) / 6, Math.abs(heightAt(s + 4, u) - heightAt(s - 4, u)) / 8), rk = sstep(0.85, 1.4, slope + n * 0.2) * sstep(24, 34, a) * (!GIRO && suPingui(s, u, 6) ? 0.12 : 1); tw.push(0, 1 - rk, rk, 0); tc.push(lerp(0.98, 0.62, rk), lerp(1.08, 0.66, rk), lerp(1.36, 0.78, rk)); return; }
      else if (THEME === 'isola' && termeK(s) > 0.5 + 0.4 * n && u < -15.2 && u > -84 - n * 18) { const q = 0.5 + 0.5 * Math.sin(y * 2.6 + n * 3), k = 1.12 + n * 0.10; tw.push(0, 0.75, 0.25, 0); tc.push(k * lerp(1.16, 1.24, q), k * lerp(0.98, 1.20, q), k * lerp(0.76, 1.12, q)); return; } // limestone of the springs
      else if (THEME === 'isola' && giunglaK(s) > 0.02 + 0.5 * Math.max(0, n)) { const a = Math.abs(u), sl = Math.max(Math.abs(heightAt(s, u - 2) - heightAt(s, u + 2)) / 4, Math.abs(heightAt(s + 3, u) - heightAt(s - 3, u)) / 6), rk = sstep(0.8, 1.4, sl + n * 0.3), md = sstep(1.5, 0.4, y + n * 0.5) * (1 - rk * 0.6), bd = sstep(0.05, -0.35, y), er = sstep(0.0, 0.5, vnoise(s * 0.13, u * 0.15)) * 0.5, F = [lerp(0.62, 0.74, er), lerp(0.76, 0.86, er), lerp(0.46, 0.5, er)], M = [lerp(0.60, 0.22, bd), lerp(0.50, 0.32, bd), lerp(0.36, 0.20, bd)], R = [0.62, 0.62, 0.55], v = (1 - rk) * (1 - md); // the floor of the jungle, mud by the water
        tw.push(v * er, (1 - rk) * md, rk, v * (1 - er)); tc.push(...[0, 1, 2].map(k => lerp(lerp(F[k], M[k], md), R[k], rk) * (1 + n * 0.12))); return; }
      else if (THEME === 'vulcano' || THEME === 'isola') { const a = Math.abs(u), K = THEME === 'vulcano' ? lavaK(s) : 0, sh = shoreU(s, Math.sign(u)), hot = u < 0 && K > 0.6 || THEME === 'vulcano' && !GIRO && golaK(s) > 0.9 ? 1 - sstep(0.1, 1.3, Math.abs(y - lavaY(s))) : 0, wet = (1 - sstep(-0.1, 0.45, y)) * (THEME === 'isola' ? 0.6 * sstep(-0.5, -0.1, y) : 1), verde = THEME === 'isola' ? sstep(2.6, 7, y + n * 1.5) : 0, slI = verde ? Math.max(Math.abs(heightAt(s, u - 2.5) - heightAt(s, u + 2.5)) / 5, Math.abs(heightAt(s + 4, u) - heightAt(s - 4, u)) / 8) : 0, roc = verde * sstep(1.0, 1.7, slI + n * 0.3), gr = THEME === 'isola' ? sstep(0.1, 0.45, n + 0.35 * vnoise(s * 0.11, u * 0.13)) * sstep(sh - 6, sh - 16, a) * sstep(16, 20, a) * 0.75 * (1 - wadeK(s)) * sstep(0.7, 1.1, y) : 0; c = (1.02 + n * 0.08) * (1 - 0.34 * wet);
        const alt = THEME === 'vulcano' ? sstep(5, 17, y) : 0, kd = Math.max(u < 0 ? K : K * 0.9, alt * 0.92), bl = [0.15 + n * 0.04, 0.125 + n * 0.035, 0.135 + n * 0.035], lap = THEME === 'vulcano' ? sstep(0.10, 0.55, vnoise(s * 0.045, u * 0.06) + 0.35 * n) : 0, sd = THEME === 'isola' ? [1.1, 1.08, 1.02] : [lerp(0.128, 0.235, lap), lerp(0.124, 0.145, lap), lerp(0.140, 0.112, lap)]; /* the beaches of a volcano are black, with patches of red cinders */ if (verde > 0) { const jg = sstep(20, 34, a + n * 8), g = verde * (1 - roc), c = 0.84 + n * 0.1; tw.push(Math.max(gr * (1 - verde), g * (1 - jg)), (1 - verde) * (1 - gr), roc, g * jg); const L = [lerp(0.86, 0.82, jg), lerp(0.95, 0.92, jg), 0.62], S = [c * 1.24, c * 1.2, c * 1.14], R = [0.72, 0.7, 0.66]; tc.push(...[0, 1, 2].map(q => lerp(lerp(S[q], c * L[q], verde), R[q], roc))); return; } // the hills of the island are green
        if (THEME === 'vulcano' && !GIRO && s > SMERALDO.da && s < SMERALDO.a && (u < 0 || s > 944) && a > 15) { const q = smeraldoQ(s, u), m = vnoise(s * 0.15 + 9, u * 0.21), z = vnoise(s * 0.43, u * 0.47 + 3), cr = sstep(-10 - 5 * m, -4.5, q) * sstep(1106, 1092, s), ba = sstep(-1.5, 0.1, q), ro = sstep(0.48, 0.74, m), vi = sstep(0.36, 0.66, z), k = 0.94 + 0.12 * n; // its shores: sulphur, white salts, rust; farther up red and black cinders
          tw.push(0, 1 - 0.72 * cr, 0.72 * cr, 0); tc.push(...[[0.30, 0.90, 1.02, 0.56, 0.62], [0.165, 0.73, 0.97, 0.25, 0.68], [0.135, 0.34, 0.78, 0.13, 0.44]].map(([a0, s0, b0, r0, w0]) => lerp(lerp(lerp(0.15, a0, lap), lerp(lerp(s0, b0, vi), r0, 0.7 * ro), cr), w0, ba) * k)); return; }
        if (THEME === 'vulcano' && !GIRO && a > 50 && u < 0 && K > 0.5) { const sl = Math.abs(heightAt(s, u - 4) - heightAt(s, u + 4)) / 8, q = sstep(0.55, 1.1, sl + 0.25 * n); if (q > 0) { const k = 0.30 + 0.16 * n + 0.10 * vnoise(s * 0.13, u * 0.02); tw.push(0, 1 - q, q, 0); tc.push(lerp(bl[0], k, q), lerp(bl[1], k * 0.86, q), lerp(bl[2], k * 0.84, q)); return; } } // steep: bare rock
        const oro = THEME === 'vulcano' && !GIRO && s > 360 && s < 856 ? 0.56 * sstep(-0.02, 0.56, vnoise(s * 0.19, u * 0.31)) * sstep(30, 18, a) * sstep(14.9, 16.2, a) * sstep(360, 384, s) * sstep(856, 842, s) : 0; /* under the broom of the climb the black sand is full of its petals */
        tw.push(gr, 1 - gr - 0.5 * kd * (1 - gr), 0.5 * kd * (1 - gr), 0); tc.push(lerp(lerp(c * sd[0], bl[0] * (1 - 0.3 * wet) + hot * 0.3, kd), 0.66, oro), lerp(lerp(c * sd[1], bl[1] * (1 - 0.3 * wet) + hot * 0.045, kd), 0.37, oro), lerp(lerp(c * sd[2], bl[2] * (1 - 0.3 * wet) + hot * 0.01, kd), 0.11, oro)); return; }
      else if (THEME === 'costa' && dunaK(s) > 0.02 + 0.5 * Math.max(0, n)) { const a = Math.abs(u), p = worldAt(s, u), sl = Math.max(Math.abs(heightAt(s, u - 2) - heightAt(s, u + 2)) / 4, Math.abs(heightAt(s + 3, u) - heightAt(s - 3, u)) / 6), l = Math.max(colata(p.x, p.z) * sstep(16, 22, a + (vuoto(s) ? 30 : 0)), sstep(0.95, 1.5, sl)), wt = 1 - 0.24 * sstep(0.5, -0.1, y) * sstep(-0.7, -0.1, y), q = 1 + n * 0.05, z = 0.5 + 0.5 * sstep(-0.1, 0.5, vnoise(p.x * 0.08, p.z * 0.08)); // sand the colour of honey, black rock
        tw.push(0, 1 - l, l, 0); tc.push(lerp(1.13 * q, 0.30 + 0.10 * z, l) * wt, lerp(1.02 * q, 0.235 + 0.06 * z, l) * wt, lerp(0.84 * q, 0.21 + 0.03 * z, l) * wt); return; }
      else if (THEME === 'costa') { const a = Math.abs(u), slope = Math.max(Math.abs(heightAt(s, u - 2) - heightAt(s, u + 2)) / 4, Math.abs(heightAt(s + 3, u) - heightAt(s - 3, u)) / 6), sd = Math.max(sstep(1.9, 0.9, y + n * 0.4), wadeK(s) * sstep(60, 48, a)) * (u > 0 || wadeK(s) > 0.3 ? 1 : 0), rk = sstep(0.55, 1.0, slope + n * 0.2) * (1 - sd * 0.8), jg = u < 0 ? sstep(38, 50, a + n * 8) : 0, wt = 1 - 0.3 * sstep(0.45, -0.1, y) * sstep(-0.6, -0.1, y), g = (1 - rk) * (1 - sd), st = 0.5 + 0.5 * sstep(-0.12, 0.12, Math.sin(a * 1.4)); // a mown lawn, then the jungle
        tw.push(g * (1 - jg), (1 - rk) * sd, rk, g * jg); c = 0.84 + n * 0.1; const L = [0.86 * (0.94 + 0.1 * st), 0.95 * (0.94 + 0.1 * st), 0.6]; tc.push(...[0, 1, 2].map(q => lerp(lerp(c * lerp(L[q], [0.82, 0.92, 0.64][q], jg), [1.08, 1.04, 0.95][q] * (1 + n * 0.06), sd), [0.8, 0.77, 0.72][q], rk) * wt)); return; }
      else if (THEME === 'faro') { const slope = Math.max(Math.abs(heightAt(s, u - 2) - heightAt(s, u + 2)) / 4, Math.abs(heightAt(s + 3, u) - heightAt(s - 3, u)) / 6), rk = Math.max(sstep(0.45, 0.9, slope + n * 0.2), sstep(2.6, 1.4, y) * (u > 0 ? 1 : 0)), dr = sstep(0, 0.5, n) * 0.35; tw.push((1 - rk) * (1 - dr), (1 - rk) * dr, rk, 0); c = 0.86 + n * 0.12; const wt = 1 - 0.45 * sstep(0.9, 0, y), er = GIRO ? 0.8 * ericaK(s, u) * (1 - rk) : 0; /* (the banks of heather of the Gran Tour) */ tc.push(lerp(lerp(c * 0.92, 0.66, er), 0.78, rk) * wt, lerp(lerp(c * 0.95, 0.47, er), 0.74, rk) * wt, lerp(lerp(c * 0.62, 0.56, er), 0.7, rk) * wt); return; }
      else if (THEME === 'deserto') { const a = Math.abs(u), slope = Math.max(Math.abs(heightAt(s, u - 3) - heightAt(s, u + 3)) / 6, Math.abs(heightAt(s + 4, u) - heightAt(s - 4, u)) / 8), rk = sstep(0.35, 0.8, slope + n * 0.15); w = [0, 1 - rk, rk, 0]; c = 0.8 + n * 0.1; const band = rk * (0.5 + 0.5 * Math.sin(y * 1.1 + n)), g = sstep(17, 15, a) * 0.2, R = GIRO ? [1.34 + 0.16 * band, 0.90 + 0.14 * band, 0.64 + 0.12 * band] : [1.15 + 0.2 * band, 0.56 + 0.16 * band, 0.36 + 0.1 * band]; tc.push(c * lerp(0.95, R[0], rk) * (1 - g), c * lerp(0.56, R[1], rk) * (1 - g), c * lerp(0.36, R[2], rk) * (1 - g)); tw.push(...w); return; }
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
      if (THEME === 'roma') tc.push(c * 1.07, c * 0.985, c * lerp(0.80, 1, w[0])); else tc.push(c, c, c); tw.push(...w);
  };
  // terrain
  const tp = [], tc = [], tw = [], idx = [], VT = THEME === 'vita' && !GIRO, CL = VT ? COLS_V : COLS;
  const cuore = !GIRO && THEME === 'vulcano' && forma().porta || 1e9; /* inside the mountain the ground is made by cuore.js */ const conTerra = (THEME !== 'citta' || mix) && THEME !== 'villa' && THEME !== 'arena' && THEME !== 'capovolta' && i0 * DS < cuore; // (the town, the villa and the arena have floors of their own)
  // eight rows at a time: all together they took as long as a whole picture, at every new stretch
  if (conTerra) for (let i = i0; i <= i1; i++) { if (i > i0 && (i - i0) % 8 === 0) yield;
    const s = i * DS, h = PH[i], cx = PX[i], cz = PZ[i], lx = Math.cos(h), lz = -Math.sin(h), bw = beachW(s);
    for (const u of CL) {
      const y = mix ? groundMix(s, u) : sottoMolo(s, u, fondale(s, u, heightAt(s, u))) - (VT ? sotto(u) : 0) - sottoD(s, u), uw = squashU(s, u); tp.push(cx + lx * uw, y, cz + lz * uw);
      const n = vnoise(s * 0.03, u * 0.05);
      const sm = Math.min(s, S00(ci) + 159.99); if (!mix || !(mixW = tourMix(sm).w)) { tinta(s, u, y, n, bw, tc, tw); continue; }
      const { a, b } = tourMix(sm), c1 = [], w1 = [], c2 = [], w2 = [], q = sstep(0.12, 0.88, mixW + 0.42 * vnoise(s * 0.045, u * 0.06) * (1 - Math.abs(2 * mixW - 1)) + 0.2 * vnoise(s * 0.16, u * 0.2) * (1 - Math.abs(2 * mixW - 1))), o = useTheme(a); if (a !== 'citta') tinta(s, u, y, n, bw, c1, w1); useTheme(b); tinta(s, u, y, n, bw, c2, w2); useTheme(o); if (a === 'citta') { c1.push(...c2); w1.push(...w2); } // patches of the next ground come up through the old one
      for (let k = 0; k < 3; k++) tc.push(lerp(c1[k], c2[k], q)); for (let k = 0; k < 4; k++) tw.push(lerp(w1[k], w2[k], q));
    }
  }
  const NC = CL.length; if (conTerra) yield;
  if (conTerra) for (let i = 0; i < CH; i++) for (let j = 0; j < NC - 1; j++) { const a = i * NC + j, b = a + 1, c = a + NC, d = c + 1; idx.push(a, c, b, b, c, d); }
  const tg = new THREE.BufferGeometry(); tg.setAttribute('position', new THREE.Float32BufferAttribute(tp, 3)); tg.setAttribute('color', new THREE.Float32BufferAttribute(tc, 3)); tg.setAttribute('tw', new THREE.Float32BufferAttribute(tw, 4)); tg.setIndex(idx);
  yield;
  // road
  const rp = [], ruv = [], ri = [], rsd = [], rhd = [], RW = strada ? RWS : ROAD_HW, NAT = terrosa(THEME), CO = NAT && !GIRO ? 8 : 2; // (NAT: a road of natural ground, with a low bank on each side; its sandK says how much rock comes out)
  for (let i = i0; i <= i1; i++) { const s = i * DS, h = PH[i], lx = Math.cos(h), lz = -Math.sin(h), y = fondale(s, 0, roadY(s)) + 0.02, sk = Math.max(sstep(0.12, 0.45, seaDip(s)), duneK(s) * 0.8, sstep(0.05, 0.6, wadeK(s)), sabbiaMolo(s), sabbiaSalita(s), !GIRO && THEME === 'vulcano' && forma().porta ? sstep(CUORE.asfalto - 34, CUORE.asfalto - 4, s) : 0, dirupo() ? sstep(dirupo()[1] + 40, dirupo()[1] + 4, s) + 0.10 * dunaK(s) : 0, sabbiaSu(s)), kn = NAT ? affiora(s) * (1 - Math.min(1, sk)) : sk;
    if (CO > 2) { for (const sd of [1, -1]) { const k = bancoK(s, sd), q = (0.30 + 0.13 * vnoise(s * 0.21, sd * 7.3)) * k, L = [[16.2, k && clamp(heightAt(s, sd * 16.2) - y - 0.10, -2.4, 0.1) * k], [15.45, q * 0.9], [14.75, q], [13.8, 0]]; for (const [u0, dy] of sd > 0 ? L : L.reverse()) { const u = sd * (u0 < 14 ? u0 : lerp(RW, u0, k)); rp.push(PX[i] + lx * u, y + dy, PZ[i] + lz * u); ruv.push(0.5 - u / (2 * RW), s / 16); rsd.push(kn); rhd.push(h); } } continue; }
    rp.push(PX[i] + lx * RW, y, PZ[i] + lz * RW, PX[i] - lx * RW, y, PZ[i] - lz * RW); ruv.push(0, s / 16, 1, s / 16); rsd.push(kn, kn); rhd.push(h, h); }
  const fondo = !GIRO && THEME === 'vulcano' && forma().porta ? CUORE.asfalto : 1e9; for (let i = 0; i < CH; i++) { if ((i0 + i) * DS >= fondo || vuoto((i0 + i) * DS + DS / 2) || inMolo((i0 + i) * DS + DS / 2) || inSalita((i0 + i) * DS + DS / 2) || inFonti((i0 + i) * DS + DS / 2) || suChitarra((i0 + i) * DS + DS / 2, -4) || sabbieK((i0 + i) * DS + DS / 2) >= 1 || concaK((i0 + i) * DS + DS / 2) > 0 || inStazione((i0 + i) * DS + DS / 2) || inPonte((i0 + i) * DS + DS / 2) || inLucc((i0 + i) * DS + DS / 2, -9) || chasmK((i0 + i) * DS + DS / 2) || inStairs((i0 + i) * DS + DS / 2, 2) || wadeK((i0 + i) * DS) >= 1 && wadeK((i0 + i + 1) * DS) >= 1 && (THEME !== 'costa' || GIRO || fondoK((i0 + i) * DS) > 0.97 && fondoK((i0 + i + 1) * DS) > 0.97)) continue; for (let j = 0; j < CO - 1; j++) { const a = i * CO + j, b = a + CO; ri.push(a, b, a + 1, a + 1, b, b + 1); } }
  const rg = new THREE.BufferGeometry(); rg.setAttribute('position', new THREE.Float32BufferAttribute(rp, 3)); rg.setAttribute('uv', new THREE.Float32BufferAttribute(ruv, 2)); rg.setAttribute('sandK', new THREE.Float32BufferAttribute(rsd, 1)); if (strada) rg.setAttribute('rh', new THREE.Float32BufferAttribute(rhd, 1)); rg.setIndex(ri);
  for (const g of conTerra ? [tg, rg] : [rg]) { g.computeVertexNormals(); const n = g.attributes.normal; let sum = 0; for (let i = 0; i < n.count; i++) sum += n.getY(i); if (sum < 0) { const ix = g.index.array; for (let i = 0; i < ix.length; i += 3) { const t = ix[i + 1]; ix[i + 1] = ix[i + 2]; ix[i + 2] = t; } g.computeVertexNormals(); } }
  const terr = new THREE.Mesh(tg, THEME === 'libro' ? paginaM : THEME === 'dolci' ? terraDolci() : terrainMat); terr.receiveShadow = true; if (THEME === 'dolci') terr.renderOrder = 4; /* (the chocolate and the meadow cost much for each dot: drawn after the houses, only where they are seen) */ if (conTerra) { grp.add(terr); grp.userData.terr = tg; } yield;
  const road = VT ? yield* fangoStrip(i0, i1) : new THREE.Mesh(rg, strada || THEME === 'roma' ? stradaRoad(THEME === 'arena' ? 'citta' : stradaQui(S00(ci) + 80)) : roadMat); road.receiveShadow = true; if (THEME !== 'villa' && THEME !== 'arena' && THEME !== 'capovolta') grp.add(road); /* (the villa has carpets, tables and floors of its own) */
  if (mix) { const tk = [], at = tourMix(S00(ci) + 80), A = at.a, B = at.b; for (let i = i0; i <= i1; i++) { const m = tourMix(Math.min(i * DS, S00(ci) + 159.99)), w = m.w || (THEME === B ? 1 : 0); tk.push(w, w); } rg.setAttribute('tk', new THREE.Float32BufferAttribute(tk, 1)); road.material = stradaRoad(A, 1); const r2 = new THREE.Mesh(rg, stradaRoad(B, 2)); r2.receiveShadow = true; grp.add(r2); } // the new asphalt shows through in patches, then takes over
  if (THEME !== 'vulcano' && !(THEME === 'roma' && !GIRO)) for (const [ta, tb] of tunnelsIn(i0 * DS, i1 * DS)) grp.add(tunnelMesh(ta, tb, Math.max(ta, i0 * DS), Math.min(tb, i1 * DS)));
  // track-side barrier: bamboo posts with red and white rails, like a kart circuit (not across chasms or under the sea)
  if (!strada) { const FB = new Builder(), m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), FU = THEME === 'roma' && !GIRO ? ROAD_HW + 1.6 : ROAD_HW + 4.6;
    const postC = C(THEME === 'roma' ? 0xeadfc8 : 0xc9a55a), railC = THEME === 'roma' ? [C(0x3f8a6a), C(0x3f8a6a)] : [C(0xe0352b), C(0xf6f4ee)]; // Rome: travertine posts and green iron rails
    for (let i = i0; i < i1; i += 2) { const s0 = i * DS, s1 = s0 + 2 * DS; if (chasmK(s0, 6) || chasmK(s1, 6) || seaDip(s0) > 0.05 || seaDip(s1) > 0.05 || inStairs(s0, 4) || inStairs(s1, 4) || inTunnel(s0, 2) || inTunnel(s1, 2)) continue;
      for (const sd of [-1, 1]) { const u = sd * FU, a0 = worldAt(s0, u), a1 = worldAt(s1, u), y0 = roadY(s0), y1 = roadY(s1);
        const g0 = heightAt(s0, u); if (g0 < y0 - 1.2 || g0 > y0 + 1.2) continue; if (THEME === 'roma' && !GIRO && (alMercato(s0, u, 1) || alMercato(s1, u, 1) || alMercato(s0 + DS, u, 1))) continue;
        const su = FU < ROAD_HW + 4 ? 0.13 : 0; m.compose(V3(a0.x, y0 + 0.45 + su, a0.z), q.identity(), V3(1, 1, 1)); FB.geo(fencePost, m, postC); // (su: Rome's stands on the pavement)
        const dx = a1.x - a0.x, dz = a1.z - a0.z, L = Math.hypot(dx, dz); e.set(-Math.atan2(y1 - y0, L), Math.atan2(dx, dz), 0, 'YXZ'); q.setFromEuler(e);
        m.compose(V3((a0.x + a1.x) / 2, (y0 + y1) / 2 + 0.55 + su, (a0.z + a1.z) / 2), q, V3(1, 1, L)); FB.geo(fenceRail, m, railC[(i >> 1) % 2]); } }
    if (FB.p.length) { const fm = new THREE.Mesh(FB.build(), fenceMat); fm.castShadow = true; fm.receiveShadow = true; grp.add(fm); } }
  const pick = a => a[(r() * a.length) | 0], S0 = i0 * DS, SL = CH * DS, rs = () => S0 + r() * SL;
  yield;
  if (THEME === 'roma') { yield* romaChunk(ci, grp, extras); }
  else if (strada) { const cityT = new Isola(), S = new Builder(), L = new Builder(), put = (tpl, s, u, sc) => { const p = worldAt(s, u), m = mat4(p.x, heightAt(s, u) - 0.06, p.z, r() * 6.28, sc); S.append(tpl.S, m); L.append(tpl.L, m); };
    if (THEME === 'citta') yield* cittaChunk(ci, grp, (s, u, sc) => cityT.add(pick(['v_quercia0', 'v_quercia1', 'v_quercia2']), worldAt(s, u).x, heightAt(s, u) - 0.06, worldAt(s, u).z, r() * 6.28, sc)); else yield* ({ deserto: desertoChunk, neve: neveTutto, vulcano: vulcanoTutto, faro: faroChunk, isola: isolaChunk, costa: costaChunk, jazz: jazzChunk, vita: vitaChunk, libro: libroChunk, dolci: dolciChunk, villa: function* () {}, arena: function* () {}, capovolta: function* () {} })[THEME](ci, grp, THEME === 'deserto' ? (s, u, sc) => put(pick(T.dry), s, u, sc) : foamMat, (s, u, sc) => put(pick(T.tree), s, u, sc));
    for (const [B, m] of [[S, solidMat], [L, leafMat]]) if (B.p.length) { const q = new THREE.Mesh(B.build(), m); q.castShadow = q.receiveShadow = THEME !== 'citta'; grp.add(q); } cityT.flush(grp); yield; if (mix) { const m = tourMix(S00(ci) + 80); ospiti(ci, grp, THEME === m.a ? m.b : m.a); yield; } }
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
  const S = new Builder(), L = new Builder(), isle = new Isola(), V = { ...T, ...VERDE }; if (isolaReady()) isle.places(ci, S0);
  const put = (tpl, s, u, sc, rot) => { if (Math.abs(u) < 80 && chasmK(s, 70) && !chasmChunk(Math.floor(s / 160))) return; const p = worldAt(s, u), y = heightAt(s, u) - 0.06; if (y < 0.15 && (seaDip(s) > 0 || chasmK(s, 8))) return; if (Math.abs(u) < 32 && inTunnel(s, 12)) return; const ry = rot ?? r() * 6.28; if (tpl.iso) { if (isle.free(p.x, p.z)) isle.add(tpl.iso, p.x, y, p.z, ry, sc * tpl.k); return; } const m = mat4(p.x, y, p.z, ry, sc); S.append(tpl.S, m); L.append(tpl.L, m); };
  for (let i = 0; i < 9; i++) { const s = rs(), u = 11 + RD + r() * 20; pathAt(s, extras.tmp); put(pick(V.palm), s, u, 0.85 + r() * 0.45, extras.tmp.h + Math.PI / 2 + (r() - 0.5) * 1.2); }
  for (let i = 0; i < 8; i++) { const s = rs(), u = -(10 + RD + r() * 7); pathAt(s, extras.tmp); put(pick(V.palm), s, u, 0.85 + r() * 0.4, extras.tmp.h - Math.PI / 2 + (r() - 0.5) * 1.2); }
  for (let i = 0; i < Math.round(105 * QV); i++) { const s = rs(), u = -(16 + RD + Math.pow(r(), 0.9) * 124); put(r() < 0.18 ? pick(V.palm) : pick(V.tree), s, u, 1.0 + r() * 1.0); }
  for (let i = 0; i < Math.round(40 * QV); i++) { const s = rs(), u = -(14 + RD + r() * 120); put(pick(V.bush), s, u, 2.2 + r() * 1.8); }
  yield;
  for (let i = 0; i < Math.round(12 * QB); i++) { const s = rs(), sd = r() < 0.65 ? -1 : 1, u = sd * (RD + (sd < 0 ? 9 + r() * 7 : 9.8 + r() * 2)); put(r() < 0.6 ? pick(V.flower) : pick(V.bush), s, u, 0.8 + r() * 0.6); }
  for (let i = 0; i < Math.round(7 * QB); i++) { const s = rs(), u = -(10 + RD + r() * 9); put(pick(V.banana), s, u, 0.9 + r() * 0.5); }
  for (let i = 0; i < Math.round(10 * QB); i++) { const s = rs(), u = -(8.8 + RD + r() * 12); put(pick(V.fern), s, u, 0.9 + r() * 0.6); }
  for (let i = 0; i < Math.round(110 * QV); i++) { const s = rs(), sd = r() < 0.6 ? -1 : 1, u = sd * (5.2 + RD + r() * (sd < 0 ? 12 : 6)); put(pick(V.tuft), s, u, 0.7 + r() * 0.8); }
  for (let i = 0; i < Math.round(30 * QV); i++) { const s = rs(), u = 11 + RD + r() * 16; put(pick(V.dry), s, u, 0.7 + r() * 0.7); }
  for (let i = 0; i < 5; i++) { const s = rs(), u = 26 + r() * 30, p = worldAt(s, u), y = heightAt(s, u), sc = 0.5 + r() * 1.5; const rg2 = new THREE.DodecahedronGeometry(1, 1); S.geo(rg2, new THREE.Matrix4().compose(V3(p.x, y, p.z), new THREE.Quaternion().setFromEuler(new THREE.Euler(r() * 3, r() * 3, 0)), V3(sc * 1.4, sc * 0.7, sc)), C(['#8d8475', '#6f6a60', '#a39882'][i % 3])); }
  // beach life on the sea side: umbrellas with loungers and towels, tiki bars, lifeguard towers, surfboards
  { const P = new Builder(), bw = beachW(S0 + 80), cols = [0xff5a5f, 0x2fb5ff, 0xffd23f, 0x3fd17a, 0xff8a3a, 0xc86bff];
    const at = (s, u, ry, sx = 1) => { const p = worldAt(s, u); pathAt(s, extras.tmp); return { y: heightAt(s, u), m: (dx, dy, dz, rot, sc) => { const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(rot ? rot[0] : 0, extras.tmp.h + ry, rot ? rot[2] : 0, 'YXZ')); const o = V3(dx, dy, dz).applyQuaternion(new THREE.Quaternion().setFromEuler(new THREE.Euler(0, extras.tmp.h + ry, 0))); return new THREE.Matrix4().compose(V3(p.x + o.x, heightAt(s, u) + dy - 0.05 + 0 * o.y, p.z + o.z), q, V3(...sc)); } }; };
    const ok = (s, u) => heightAt(s, u) > 0.3 && Math.abs(heightAt(s, u - 2.5) - heightAt(s, u + 2.5)) < 2.2 && !seaDip(s) && !chasmK(s, 20);
    if (THEME !== 'roma') {
      for (let i = 0; i < (isolaReady() ? 0 : Math.round(4 * QB)); i++) { const s = rs(), u = bw - 3 - r() * 12; if (!ok(s, u)) continue; const A = at(s, u, r() * 0.6), c = pick(cols);
        P.geo(BG.pole, A.m(0, 0, 0, null, [1, 1, 1]), C(0xf4f1ea)); P.geo(BG.canopy, A.m(0, 0, 0, null, [1, 1, 1]), C(c)); P.geo(BG.cap, A.m(0, 0, 0, null, [1, 1, 1]), C(0xffffff));
        for (const dx of [-0.9, 0.9]) { P.geo(BG.box, A.m(dx, 0.32, 0.4, null, [0.62, 0.1, 1.8]), C(r() < 0.5 ? 0xffffff : 0x4fb7e8)); P.geo(BG.box, A.m(dx, 0.4, -0.55, [-0.9, 0, 0], [0.62, 0.08, 0.7]), C(0xffffff)); for (const dz of [-0.4, 0.9]) P.geo(BG.box, A.m(dx, 0, dz, null, [0.5, 0.32, 0.06]), C(0xd9d9d9)); }
        P.geo(BG.box, A.m(0, 0.02, 1.9, null, [0.9, 0.02, 1.7]), C(pick(cols))); }
      if (r() < 0.5 && !isolaReady()) { const s = rs(), u = bw - 13; if (ok(s, u)) { const A = at(s, u, Math.PI / 2); // tiki bar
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
  if (r() < 0.6) for (let k = 0; k < 1 + (r() * 2 | 0); k++) { const s = rs(), u = 62 + r() * 45, p = worldAt(s, u); pathAt(s, extras.tmp); const b = isolaReady() ? isolaBoat(r) : boat(r); b.position.set(p.x, 0, p.z); b.rotation.y = extras.tmp.h + (r() - .5) * 2; grp.add(b); boats.push(b); }
  yield;
  }
  // gameplay items: millet lines and boost pads
  grp.userData.items = [];
  if (ci > 0) {
    // millet in neat figures, as coins on a kart track: a straight row, a lane-changing curve, or a spinning ring
    const mil = (sm, u, extra) => { if (sm > extras.fine - 6) return; /* none beyond the finish line: there they could not be counted any more */ const m = extras.makeMillet(); const p = worldAt(sm, u); m.position.set(p.x, roadY(sm) + 1.0, p.z); grp.add(m); grp.userData.items.push({ kind: 'millet', m, s: sm, u, ...extra }); };
    const isChasm = chasmChunk(ci) || chasmK(S0, 40) > 0 || chasmK(S0 + 160, 40) > 0 || chasmK(S0 + 80, 40) > 0;
    const gliding = c => THEME === 'roma' ? c === 14 : forma() ? forma().volo.includes(c) : c % 12 === 5, glideHere = gliding(ci), afterGlide = gliding(ci - 1);
    const inVoid = chasmK(S0, 40) > 0 || chasmK(S0 + 160, 40) > 0 || chasmK(S0 + 80, 40) > 0;
    // the stretches of jumps (salto.js), chosen one by one: on level ground, clear of stairs and tunnels
    const SALTI = forma() ? forma().salti : [], sito = SALTI.find(([s]) => s >= S0 && s < S0 + 160) || null;
    const cubi = forma() ? forma().cubi.find(s => s >= S0 && s < S0 + 160) : voidOn() ? [2, 6, 11, 14].includes(ci % 15) && S0 + 30 : THEME === 'roma' && CUBI_ROMA[ci] !== undefined ? CUBI_ROMA[ci] && S0 + CUBI_ROMA[ci] : (ci % 7 === 3 || ci % 7 === 6 && !glideHere && !afterGlide) && S0 + (sito ? 14 : 30);
    const Q = forma() && forma().quieto, GIU = dirupo(); const libero = (a, b) => THEME !== 'arena' /* (there one plays for the chicks: no millet) */ && !(GIU && b > GIU[1] - 4 && a < GIU[1] + 110) /* (whoever comes down there bounces on the great cloth and flies over them) */ && !(THEME === 'roma' && !GIRO && PASTA.some(([p, q]) => b > p && a < q)) && !balzoDi(a, 45) && !balzoDi(b, 45) && !(sito && b > sito[0] - 25 && a < sito[0] + extras.LUNGHI[sito[1]] + 20) && !SALTI.some(([s, k]) => b > s - 25 && a < s + extras.LUNGHI[k] + 20) && !(cubi && b > cubi - 12 && a < cubi + 12) && !(Q && b > Q[0] && a < Q[1]);
    // few and tidy: one figure every couple of stretches, so that the road stays clear
    if (SCENE.spighe[THEME] && !GIRO) SCENE.spighe[THEME](S0, mil); else { const s0 = S0 + 20 + r() * 70; if (ci % 5 % 2 === 0 && !isChasm && !glideHere && !vuoto(s0) && !vuoto(s0 + 32) && libero(s0 - 4, s0 + 32)) {
      const kind = pick(['line', 'curve', 'ring']);
      if (kind === 'line') { const u = pick([-5, 0, 5]); for (let j = 0; j < 5; j++) mil(s0 + j * 6, u); }
      else if (kind === 'curve') { const q = Math.min(18, (S0 + 156 - s0) / 4), largo = q > 13 && libero(s0 - 4, s0 + 4 * q + 4) && !vuoto(s0 + 2 * q) && !vuoto(s0 + 4 * q), u0 = pick([-1, 1]) * (largo ? 5.6 : 2.6); for (let j = 0; j < 5; j++) mil(s0 + j * (largo ? q : 8), u0 * Math.cos(j / 4 * Math.PI)); } // from one side of the road to the other, as gently as the kart can go over
      else { const cu = pick([-4.6, 0, 4.6]), cs = s0 + 10; for (let j = 0; j < 4; j++) mil(cs, cu, { ring: { cs, cu, a0: j / 4 * Math.PI * 2, R: 1.6 } }); }
    } }
    if (THEME === 'isola' && !GIRO && ci === 1) for (let j = -2; j <= 2; j++) mil(215 + j * 5.5, 0); // under the beaks of the two that kiss (isola.js, BACIO)
    if (THEME === 'isola') yield* giunglaChunk(ci, grp); if (THEME === 'isola' && !GIRO) yield* termeChunk(ci, grp); yield* balzi(grp, grp.userData.items, S0, extras.makeMillet); // a ravine to cross by bouncing
    if ((!isChasm || chasmChunk(ci) || forma() && cubi && !balzoDi(cubi, 12)) && cubi) { const s = cubi, g = extras.filaCubi(7), fila = { kind: 'fila', s, u: 0, g, box: [] }; for (let k = -3; k <= 3; k++) { const u = k * (THEME === 'arena' ? 3.5 : 2.8), p = worldAt(s, u).clone(); p.y = roadY(s) + 1.1; fila.box.push({ p, u, back: 0 }); g.userData.metti(k + 3, p.x, p.y, p.z, 1); } grp.add(g); grp.userData.items.push(fila); } // a full row, from edge to edge: whoever drives through gets one
    if (chasmChunk(ci)) {
      const gs = S0 + CHASM.off, L = extras.RAMP.L, H = extras.RAMP.H, s = gs - L - 2; pathAt(s, extras.tmp); const p = worldAt(s, 0);
      const m = extras.makeRamp(undefined, undefined, undefined, false, s, 0); m.position.set(p.x, roadY(s) - 0.02, p.z); m.rotation.y = extras.tmp.h; grp.add(m);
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
    // where the ground is level: a stretch of jumps, each time a different one (salto.js)
    if (sito) { const [s, tipo] = sito; yield* extras.salti(grp, grp.userData.items, tipo, s, ci & 1 ? 1 : -1);
      for (const it of grp.userData.items.filter(q => q.kind === 'ramp' && !q.vola && q.L && q.tipo !== 'batteria').slice(-1)) for (let j = 1; j <= 3; j++) { const t = j * 0.22, sj = it.s + it.L + 38 * t, h = it.H + 11.5 * (it.salto || 1) * t - 10 * t * t + 0.5; if (h < 1.5) break; const mm = extras.makeMillet(), pj = worldAt(sj, it.u); mm.position.set(pj.x, roadY(sj) + h, pj.z); grp.add(mm); grp.userData.items.push({ kind: 'millet', m: mm, s: sj, u: it.u, air: h }); } }
    if (!GIRO && THEME === 'vulcano' && forma().porta && CUORE.rampa >= S0 && CUORE.rampa < S0 + 160) { const s = CUORE.rampa, L = 11, H = 2; pathAt(s, extras.tmp); const p = worldAt(s, 0), m = extras.makeRamp(extras.RAMP.W, L, H, true, s, 0); m.position.set(p.x, roadY(s) - 0.02, p.z); m.rotation.y = extras.tmp.h; grp.add(m); grp.userData.items.push({ kind: 'ramp', m, s, u: 0, L, H, W: extras.RAMP.W, glide: true }); } // at the end of the gallery: off, over the lake of lava
    { const D = dirupo(), s = D ? D[0] - 13 : -1; if (D && s >= S0 && s < S0 + 160) { const L = 11, H = 2; pathAt(s, extras.tmp); const p = worldAt(s, 0), m = extras.makeRamp(extras.RAMP.W, L, H, true, s, 0); m.position.set(p.x, roadY(s) - 0.02, p.z); m.rotation.y = extras.tmp.h; grp.add(m); grp.userData.items.push({ kind: 'ramp', m, s, u: 0, L, H, W: extras.RAMP.W, glide: true }); }
      if (D) for (const [s, u, h] of strisceVolo()) if (s >= S0 && s < S0 + 160) { const m = extras.makeMillet(), q = worldAt(s, u); m.position.set(q.x, roadY(s) + h, q.z); grp.add(m); grp.userData.items.push({ kind: 'millet', m, s, u, air: h }); } } // off the cliff of the coast, among the balloons: the millet leads from one crown to the next
    if (!inVoid && glideHere && (strada || flatAt(S0 + 110))) {
      const glide = glideHere, sci = THEME === 'neve' && !GIRO, s = S0 + 100 + (sci ? 0 : r() * 30), L = sci ? SCI.L : glide ? 11 : extras.RAMP.L, H = sci ? SCI.H : glide ? 2.0 : extras.RAMP.H; pathAt(s, extras.tmp); const p = worldAt(s, 0);
      if (sci) { saltoSci(grp, s); grp.userData.items.push({ kind: 'ramp', tipo: 'trampolino', s, u: 0, L, H, W: 26.8, glide: true, viva: 1, prof: sciY }); } else if (THEME === 'deserto' && !GIRO) yield* extras.salti(grp, grp.userData.items, 'tappeto', s, 1); /* the flying rug (deserto_due.js) */ else { // the ski jump of the Snow course (ghiaccio.js)
      const m = extras.makeRamp(extras.RAMP.W, L, H, glide, s, 0); m.position.set(p.x, roadY(s) - 0.02, p.z); m.rotation.y = extras.tmp.h; grp.add(m);
      grp.userData.items.push({ kind: 'ramp', m, s, u: 0, L, H, W: extras.RAMP.W, glide }); }
      if (glide) {
        extras.inVolo(grp, grp.userData.items, s, L);
        // a weaving line of millet along the glide (same physics as the game: up at 20 m/s², then a slow 1.6 m/s sink)
        let h = H, vy = 13, sj = s + L, t = 0; const v = 40;
        for (let j = 0; t < 4.2; j++) { const dt = 0.05; t += dt; vy = vy > 0 ? vy - 20 * dt : Math.max(vy - 4 * dt, -1.6); h += vy * dt; sj += v * dt; if (h < 1.4) break;
          if (j % 14 === 13 && t > 0.6 && !(Q && sj > Q[0] && sj < Q[1])) { const u = 6 * Math.sin(t * 1.6); const mm = extras.makeMillet(); const pj = worldAt(sj, u); mm.position.set(pj.x, roadY(sj) + h + 0.4, pj.z); grp.add(mm); grp.userData.items.push({ kind: 'millet', m: mm, s: sj, u, air: h + 0.4 }); } }
      }
    }
    if (ci % 4 === 1 && !isChasm && !glideHere && !vuoto(S0 + 80)) { const s = S0 + 40 + r() * 40; if (!libero(s - 6, s + 6) || THEME === 'capovolta' && ci === 17) { /* (there the two mirrors are) */ scene.add(grp); return grp; } const u = (r() - 0.5) * 10; const m = extras.makePad(); const p = worldAt(s, u); pathAt(s, extras.tmp); m.position.set(p.x, roadY(s) + 0.045, p.z); m.rotation.y = extras.tmp.h; grp.add(m); grp.userData.items.push({ kind: 'pad', m, s, u }); }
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
  const rings = [0], segs = isMobile ? 104 : 160; let rr = 1.5; while (rr < 9000) { rings.push(rr); if (isMobile && rr < 22) rr += 1.2; else rr *= rr < 300 ? (isMobile ? 1.055 : 1.035) : isMobile ? 1.14 : 1.09; }
  const pos = [], idx = [];
  for (let i = 0; i < rings.length; i++) for (let j = 0; j < segs; j++) { const a = j / segs * Math.PI * 2; pos.push(Math.cos(a) * rings[i], 0, Math.sin(a) * rings[i]); }
  for (let i = 0; i < rings.length - 1; i++) for (let j = 0; j < segs; j++) { const a = i * segs + j, b = i * segs + (j + 1) % segs, c = a + segs, d = b + segs; idx.push(a, c, b, b, c, d); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); return g;
}
export const waterU = THREE.UniformsUtils.merge([THREE.UniformsLib.fog, { uTime: { value: 0 }, uSun: { value: V3() }, uHz: { value: V3() }, uZn: { value: V3() }, uSunCol: { value: new THREE.Color() }, uCam: { value: V3() }, uTeal: { value: C(0x18b0b4) }, uDeep: { value: C(0x0a4f86) }, uPk: { value: new THREE.Vector4(0, 0, 620, 0.2) }, uPkH: { value: 0 }, uAmp: { value: 1 }, uDm: { value: new THREE.Vector4(0, 0, 360, 0) }, uSh: { value: C(0x7fe9dc) }, uFo: { value: 1 }, uCb: { value: 0 }, uAl: { value: 1 } }]);
waterU.tD = { value: null }; waterU.uBu = { value: 0 }; /* how dark the water gets where it is really deep, near the eye too: the lagoon of the coast */ waterU.uCar = { value: Array.from({ length: 3 }, () => new THREE.Vector4(0, 0, 0, 1)) }; waterU.uCw = { value: [0, 0, 0] }; waterU.uOa = { value: [0, 1].map(() => new THREE.Vector4(0, 0, 0, 1)) }; waterU.uOb = { value: [0, 1].map(() => new THREE.Vector4(0, 0, 10, 60)) }; waterU.uOk = { value: 0 };
const ONDA = `uniform vec4 uOa[2], uOb[2]; uniform float uOk; float onda(vec2 p){ float y=0.; for(int i=0;i<2;i++){ if(i>=int(uOk)) break; vec2 d=p-uOa[i].xy; float a=dot(d,uOa[i].zw), b=d.x*uOa[i].w-d.y*uOa[i].z; if(a<-uOb[i].z||a>26.||abs(b)>70.) continue; float c=uOb[i].x*(.56+.44*exp(-pow((b-uOb[i].y)/6.,2.)))*smoothstep(70.,24.,abs(b)); y+=c*(a<0.?pow(clamp(1.+a/uOb[i].z,0.,1.),uOb[i].w<20.?1.35:1.7):exp(-a*a/uOb[i].w)); } return y; } // the waves one rides on the island (onde.js)\n`;
const waterMat = new THREE.ShaderMaterial({
  uniforms: waterU, fog: true, transparent: true, depthWrite: false, side: THREE.DoubleSide,
  vertexShader: ONDA + `uniform float uTime, uAmp; uniform vec3 uCam; varying vec3 vW;
  #include <fog_pars_vertex>
  float wave(vec2 p, vec2 d, float A, float L, float sp){ float k=6.2831/L; return A*sin(k*dot(d,p)-uTime*sp*k); }
  void main(){ vec4 wp = modelMatrix*vec4(position,1.); float dist = length(wp.xz-uCam.xz); float fade = 1.-smoothstep(120.,520.,dist);
    float h = wave(wp.xz,normalize(vec2(1.,.3)),.16,21.,3.2)+wave(wp.xz,normalize(vec2(.6,1.)),.10,11.,2.4)+wave(wp.xz,normalize(vec2(-.4,1.)),.06,6.,1.8);
    wp.y += h*fade*uAmp; if(uOk>.5) wp.y += onda(wp.xz); vW = wp.xyz; vec4 mvPosition = viewMatrix*wp; gl_Position = projectionMatrix*mvPosition;
    #include <fog_vertex>
  }`,
  fragmentShader: ONDA + `uniform float uTime, uPkH, uFo, uCb, uAl, uBu; uniform vec3 uSun, uHz, uZn, uSunCol, uTeal, uDeep, uSh; uniform vec4 uPk, uDm, uCar[3]; uniform float uCw[3]; uniform sampler2D tD; varying vec3 vW;
  #include <fog_pars_fragment>
  float hs(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*7.31+p.y*3.17); }
  vec3 nd(vec2 p){ vec2 i=floor(p),f=fract(p),u=f*f*(3.-2.*f),d=6.*f*(1.-f); float a=hs(i),b=hs(i+vec2(1,0)),c=hs(i+vec2(0,1)),e=hs(i+vec2(1,1)); return vec3(a+(b-a)*u.x+(c-a)*u.y+(a-b-c+e)*u.x*u.y, d*(vec2(b-a,c-a)+(a-b-c+e)*u.yx)); } // noise and its slope
  void main(){ vec2 p=vW.xz; float dist=length(cameraPosition.xz-p), df=1.-smoothstep(30.,420.,dist), t=uTime; mat2 M=mat2(.8,.6,-.6,.8);
    vec2 g=vec2(0.), q=p*.11+vec2(t*.16,t*.05); float a=.55; for(int i=0;i<4;i++){ vec3 e=nd(q); g+=a*e.yz; q=M*q*2.13+vec2(-t*.31,t*.22); a*=i==0?.62:.66; } g=g*(.20*df+.05)+.02*vec2(cos(p.x*.35+t),cos(p.y*.31+t*.8));
    float oh=0., of=0., oq=0., os_=0.; if(uOk>.5){ oh=onda(p); vec2 os=vec2(onda(p+vec2(.35,0.))-oh,onda(p+vec2(0.,.35))-oh)/.35; g=g*(1.+.35*oh)+os; // a great wave: its slope, white water on the crest that falls in fingers down its face
      for(int i=0;i<2;i++){ if(i>=int(uOk)) break; vec2 d=p-uOa[i].xy; float a=dot(d,uOa[i].zw), b=d.x*uOa[i].w-d.y*uOa[i].z, L=uOb[i].z, k=smoothstep(.4,2.,uOb[i].x)*smoothstep(62.,26.,abs(b)); if(a<-L-4.||a>26.) continue; float n1=nd(vec2(b*.55,t*.9)).x, n2=nd(vec2(b*2.1,a*.55-t*2.4)).x, n3=nd(p*5.3+t).x, q=clamp(1.+a/L,0.,1.); oq=max(oq,k*q*step(a,.6)); os_+=k*(nd(vec2(b*1.7,a*.22-t*1.3)).x-.5)*q;
        float giu=-.7-2.6*n1*n1; of=max(of,k*max(smoothstep(giu,giu+.9,a)*smoothstep(2.6,.2,a)*smoothstep(.10,.42,n2*.55+n3*.45+.30*smoothstep(-.8,.1,a)), .75*smoothstep(11.,1.,a)*step(0.,a)*smoothstep(.46,.70,n1*.35+n2*.3+n3*.35))); } }
    vec3 n=normalize(vec3(-g.x,1.,-g.y)); vec3 v=normalize(cameraPosition-vW); float fr=.02+.98*pow(1.-max(dot(n,v),0.),5.); fr=min(fr,.92);
    vec3 r=reflect(-v,n); r.y=abs(r.y); vec3 skyc=mix(uHz,uZn,clamp(pow(r.y,.5),0.,1.)); float cl=nd(r.xz/(r.y+.2)*1.6+t*.004).x; skyc=mix(skyc,mix(uHz,vec3(1.),.45),smoothstep(.5,.8,cl)*.4);
    if(uPkH>0.){ vec2 h=normalize(r.xz), k=uPk.xy-p; float D=dot(k,h), o=abs(k.x*h.y-k.y*h.x); float ht=uPkH*pow(max(0.,1.-o/uPk.z),2.15); skyc=mix(skyc,uPk.w*uHz,step(0.,D)*smoothstep(8.,-8.,r.y/max(length(r.xz),.01)*D-ht)*.8); } // the great volcano mirrored in the calm water
    // how deep the water is here: read from a small map of the ground, drawn from above around the player
    float dep=3.4; if(uDm.w>.5){ vec2 dq=vec2(p.x-uDm.x,uDm.y-p.y)/uDm.z+.5, e=abs(dq-.5)*2.; vec4 D=texture2D(tD,dq); float w=smoothstep(0.,.05,D.g)*smoothstep(1.,.95,D.g), yb=mix(D.r*6.-4.,D.g*1.6-1.,w); dep=mix(3.4,max(0.,vW.y-yb),smoothstep(.995,.9,max(e.x,e.y))*D.b); }
    float sh=smoothstep(-.35,.4,g.x*2.+g.y), dk=smoothstep(1.2,3.3,dep); vec3 body=mix(uTeal*(.82+.35*sh),uDeep,smoothstep(50.,900.,dist)*.92*mix(.35,1.,dk)); if(uBu>0.) body=mix(body,uDeep*vec3(.55,.92,1.06)*(.80+.55*sh),uBu*smoothstep(3.35,3.95,dep)); body=mix(uSh*(.9+.2*sh),body,smoothstep(.25,2.3,dep)); vec3 col=mix(body,skyc,clamp(fr,0.,.9));
    if(oq>.02){ vec3 ac=mix(vec3(.010,.20,.25),vec3(.045,.62,.66),smoothstep(.25,1.,oq))*(.50+.62*mix(uSunCol,vec3(dot(uSunCol,vec3(.333))),.7))*(1.+.55*os_); col=mix(col,ac+skyc*fr*.8,smoothstep(.04,.40,oq)*.92); } // the face of a great wave: dark at the foot, light comes through it near the top
    vec3 hv=normalize(v+uSun); col+=uSunCol*(pow(max(dot(n,hv),0.),420.)*7.+pow(max(dot(r,uSun),0.),70.)*.11);
    float cr=smoothstep(.72,.95,nd(p*.35+t*.3).x)*smoothstep(.18,.32,length(g))*df; col=mix(col,vec3(.95),cr*.35);
    float al=1.-exp(-dep*1.75), fo=0.; al=max(al*mix(.93,1.,smoothstep(20.,200.,dist)),clamp(fr*1.25,0.,1.)*smoothstep(0.,.14,dep));
    if(uFo>0.&&dep<1.5&&dist<420.){ // white water: a ragged edge on the sand and small waves that run up to it
      float nz=nd(p*.42+vec2(t*.10,-t*.07)).x, nf=nd(p*2.3-t*.13).x*.6+nd(p*5.1+t*.17).x*.4, sw=.085+.045*sin(t*.8+nd(p*.045).x*9.); float ed=smoothstep(sw+.10*nz,sw*.35,dep); float ph=dep*6.4+t*.75+nz*3.4, ln=smoothstep(.80,.99,sin(ph))*smoothstep(.36,.16,dep)*smoothstep(.02,.10,dep);
      fo=clamp(ed*smoothstep(.22,.62,nf+ed*.35)*1.1+ln*smoothstep(.38,.70,nf)*.8,0.,1.)*uFo*smoothstep(420.,150.,dist); }
    for(int i=0;i<3;i++){ float k=uCw[i]; if(k<=0.) continue; vec2 d=p-uCar[i].xy; float b=-dot(d,uCar[i].zw); if(b<-2.4||b>46.) continue; float l=abs(d.x*uCar[i].w-d.y*uCar[i].z-(i==0?uCb*b*b*.5:0.)); if(l>14.) continue; // the wake
      float n1=nd(p*2.4+t*.3).x, n2=nd(p*6.3-t*.6).x, n3=nd(p*14.).x, nf=n1*.32+n2*.38+n3*.30, bb=max(b,0.), v=1.0+bb*.16, w=.16+bb*.032, arm=exp(-pow((l-v)/w,2.))*smoothstep(-2.4,-.6,b)*exp(-bb*.055), churn=smoothstep(1.3+b*.03,.3,l)*smoothstep(-.4,1.2,b)*exp(-bb*(.13+.09*uBu)); // lace that breaks up as it gets older
      fo=max(fo,k*clamp(arm*smoothstep(.30+bb*.006,.62,nf)*1.2+churn*smoothstep(.42+bb*.012,.70+bb*.01,nf)*.85,0.,1.)); }
    col=mix(col,mix(vec3(1.42,1.46,1.48)*(.45+.55*uSunCol),vec3(1.95,2.02,2.08),uBu*.75),fo*.94); col=mix(col,vec3(1.36,1.50,1.56)*(.55+.45*dot(uSunCol,vec3(.33))),of*.96); fo=max(fo,of); al=max(al,fo*.95);
    gl_FragColor=vec4(col,al*uAl);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
    #include <fog_fragment>
  }`,
});
export const water = new THREE.Mesh(polarGrid(), waterMat); water.frustumCulled = false; water.renderOrder = 2; scene.add(water); water.onBeforeRender = () => { waterMat.depthWrite = waterU.uOk.value > 0; }; // a great wave hides what is behind it
// the map of the depths: the ground of the near stretches seen from above, one small picture, drawn again when the player has moved on
let DMW = 360, DMN = 256; const depthRT = new THREE.WebGLRenderTarget(DMN, DMN, { generateMipmaps: false }), depthScene = new THREE.Scene(), depthCam = new THREE.OrthographicCamera(-DMW / 2, DMW / 2, DMW / 2, -DMW / 2, 1, 400);
const depthMat = new THREE.ShaderMaterial({ side: THREE.DoubleSide, vertexShader: 'varying float vY; void main(){ vec4 p=modelMatrix*vec4(position,1.); vY=p.y; gl_Position=projectionMatrix*viewMatrix*p; }', fragmentShader: 'varying float vY; void main(){ gl_FragColor=vec4(clamp((vY+4.)/6.,0.,1.),clamp((vY+1.)/1.6,0.,1.),1.,1.); }' });
depthCam.rotation.set(-Math.PI / 2, 0, 0); waterU.tD.value = depthRT.texture; let depthK = '';
// from the air more sea is seen: the map of the depths takes in more of it (aerei.js)
export function mappaMare(w = 360, n = 256) { if (w === DMW) return; DMW = w; DMN = n; depthRT.setSize(n, n); depthCam.left = depthCam.bottom = -w / 2; depthCam.right = depthCam.top = w / 2; depthCam.updateProjectionMatrix(); depthK = ''; }
export function depthTick(x, z, fx, fz) { if (!water.visible) return; const st = DMW / DMN * 6, cx = Math.round((x + fx * 125) / st) * st, cz = Math.round((z + fz * 125) / st) * st; let k = cx + '|' + cz; for (const [c, g] of chunks) if (g.userData.terr) k += '|' + c; if (k === depthK) return; depthK = k;
  depthScene.clear(); for (const [, g] of chunks) if (g.userData.terr) { const m = g.userData.terrM ||= new THREE.Mesh(g.userData.terr, depthMat); m.userData.keep = true; m.frustumCulled = false; depthScene.add(m); }
  depthCam.position.set(cx, 200, cz); waterU.uDm.value.set(cx, cz, DMW, 1); const a = renderer.getClearAlpha(), c = renderer.getClearColor(new THREE.Color()); renderer.setClearColor(0x000000, 0); renderer.setRenderTarget(depthRT); renderer.clear(); renderer.render(depthScene, depthCam); renderer.setRenderTarget(null); renderer.setClearColor(c, a); }
export const floor = new THREE.Mesh(new THREE.CircleGeometry(9000, 48).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: 0x0b3352 })); floor.material.defines = { DRITTO: 1 }; floor.position.y = -5; scene.add(floor);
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
export const skyU = { uSun: { value: V3() }, uHz: { value: new THREE.Color() }, uZn: { value: new THREE.Color() }, uSunCol: { value: new THREE.Color() }, uCl: { value: 0 }, uClA: { value: new THREE.Color() }, uClB: { value: new THREE.Color() }, uT: swayU.uTime, uCv: { value: 0.42 }, uAu: { value: 0 }, uTr: { value: 0 }, uNo: { value: 0 }, uNa: { value: new THREE.Color(0.115, 0.075, 0.27) }, uNb: { value: new THREE.Color(0.010, 0.012, 0.055) }, uNc: { value: new THREE.Color(0.10, 0.09, 0.30) }, uNd: { value: new THREE.Color(0.62, 0.36, 0.60) }, uBa: { value: new THREE.Vector4() }, ...nubiU }; // uBa: the glow of a town along the horizon, and how strong it is
const skyMat = new THREE.ShaderMaterial({ uniforms: skyU, side: THREE.BackSide, depthWrite: false, fog: false, toneMapped: false,
  vertexShader: `varying vec3 vD; void main(){ vD = position; vec4 p = projectionMatrix*modelViewMatrix*vec4(position,1.); gl_Position = p.xyww; }`,
  fragmentShader: `uniform vec3 uSun, uHz, uZn, uSunCol, uClA, uClB, uNa, uNb, uNc, uNd; uniform vec4 uBa; uniform float uCl, uT, uCv, uAu, uTr, uNo; ${CIELO_U} varying vec3 vD;
  vec3 h3(vec3 p){ p=fract(p*vec3(.1031,.1030,.0973)); p+=dot(p,p.yxz+33.33); return fract((p.xxy+p.yxx)*p.zyx); }
  float stelle(vec3 d,float k,float r,float q){ vec3 p=d*k,g=floor(p),h=h3(g); if(h.x*7.31-floor(h.x*7.31)>q) return 0.; float l=length(p-g-.2-h*.6); return smoothstep(r,0.,l)*(.65+.35*sin(uT*(2.+3.*h.y)+h.z*40.)); }
  float hs(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*7.31+p.y*3.17); } float vs(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y); }
  void main(){ vec3 d = normalize(vD); float t = max(d.y, 0.); vec3 c = mix(uHz, uZn, pow(t, .45));
   if (uTr > 0.) { // the Roman sunset: a band of fire along the horizon, a veil of rose above it, and blue above all
     float az=.5+.5*dot(normalize(d.xz+1e-4),normalize(uSun.xz+1e-4)); c=mix(c,mix(vec3(1.,.66,.34),vec3(1.,.42,.19),uTr),exp(-pow(t/.17,2.))*.66*uTr*(.30+.70*az)); c=mix(c,mix(vec3(.30,.62,.74),vec3(.96,.74,.52),az*az),exp(-pow((t-.27)/.13,2.))*.30*uTr); c+=vec3(1.,.50,.16)*exp(-t*9.)*.30*uTr*az*az; float q=pow(max(dot(d,normalize(uSun)),0.),2.4)*uTr; c=mix(c,vec3(.98,.78,.50),q*.52*(1.-.94*smoothstep(.10,.50,t))); c=mix(c,vec3(1.,.60,.24),q*q*.55*exp(-t*2.2)); }
   if (uBa.w > 0.) { float az=.64+.36*dot(normalize(d.xz+1e-4),normalize(uSun.xz+1e-4)); c=mix(c,uBa.rgb,min(uBa.w*az*(.60*exp(-t*7.)+.40*exp(-t*20.)),1.)); } // warm at the bottom, night blue at the top
   if (d.y < 0. && uTr <= 0.) c = uBa.w > 0. ? mix(uHz, uBa.rgb, uBa.w*.7) : uHz; // (with the warm band the sky goes on below the horizon with the same colour: no line where the sea ends)
   float s = max(dot(d, normalize(uSun)), 0.);
   c += uSunCol * (pow(s, 6.)*.18 + pow(s, 64.)*.35); c = mix(c, vec3(1.,.98,.92), smoothstep(.9993,.9997,s));
   ${CIELO}
   if (uNo > 0. && d.y > -.03) { // the night of the dream: a deep sky, the river of the galaxy, stars of every size
     vec3 ax=vec3(.46,.62,-.636),e1=normalize(cross(ax,vec3(0.,1.,0.))),e2=cross(ax,e1); float q=dot(d,ax); vec2 w=vec2(atan(dot(d,e1),dot(d,e2))*3.2,q*5.); float n1=vs(w*1.3+2.)*.55+vs(w*3.1+7.)*.30+vs(w*7.7)*.15, n2=vs(w*2.2+19.)*.6+vs(w*5.7+3.)*.4, b=exp(-pow(q*2.9+(n1-.5)*.7,2.)*2.);
     vec3 v=mix(uNa,uNb,pow(t,.5)); v+=mix(uNc,uNd,n1)*b*(.35+.75*n1)*(1.-.8*smoothstep(.45,.72,n2)*b)*.85; float a=smoothstep(-.02,.10,d.y);
     v+=(stelle(d,58.,.13,.34)*vec3(1.,.96,.88)*1.25+stelle(d,104.,.15,.30+.3*b)*vec3(.82,.90,1.)*.85+stelle(d,190.,.21,.30+.45*b)*vec3(.86,.88,1.)*.55)*a; c=mix(c,v,uNo); }
   if (uAu > 0. && d.y > .02) { // northern lights
     vec2 q=d.xz/(d.y+.25); float acc=0.; vec3 au=vec3(0.); for(int i=0;i<3;i++){ float fi=float(i); float ln=q.x*1.1+sin(q.y*1.3+uT*.12+fi*2.1)*.55+(vs(q*1.6+uT*.05+fi*9.)-.5)*1.1+fi*.75-.9; float band=exp(-ln*ln*22.); float ray=.45+.75*vs(vec2(q.y*13.+fi*5.+uT*.25,ln*3.)); au+=band*ray*mix(vec3(.10,1.,.52),vec3(.55,.25,1.),clamp(d.y*1.3+fi*.16-.1,0.,1.)); }
     c+=au*uAu*smoothstep(.04,.22,d.y)*smoothstep(1.,.6,d.y)*.85; }
   gl_FragColor = vec4(c, 1.);
   #include <colorspace_fragment>
  }` });
export const sky = new THREE.Mesh(new THREE.SphereGeometry(8000, 32, 16), skyMat); sky.frustumCulled = false; sky.renderOrder = 5; scene.add(sky); // last of all: only where nothing covers it
export const sunDir = V3();
export const sun = new THREE.DirectionalLight(0xfff1dc, 3.2);
sun.castShadow = true;
{ const ms = GFX === 'hd' ? (isMobile ? 2048 : 4096) : isMobile ? 1536 : 4096; sun.shadow.mapSize.set(ms, ms); }
{ const c = sun.shadow.camera; const E = isMobile ? 30 : 45; c.left = -E; c.right = E; c.top = E; c.bottom = -E; c.near = 1; c.far = 300; }
sun.shadow.bias = -0.0003; sun.shadow.normalBias = 0.05; sun.shadow.radius = 3;
scene.add(sun, sun.target);
export const hemi = new THREE.HemisphereLight(0xcfeeff, 0x9c8a5a, 0.5); scene.add(hemi);
const pmrem = new THREE.PMREMGenerator(renderer);
const skyScene = new THREE.Scene(); skyScene.add(new THREE.Mesh(new THREE.SphereGeometry(100, 32, 16), skyMat));
// what the car paint reflects: the sky, a darker sea/ground below the horizon (the classic horizon line on a car body),
// a few bright soft clouds and the sun
const envGround = new THREE.Mesh(new THREE.SphereGeometry(98, 32, 12, 0, Math.PI * 2, Math.PI / 2 + 0.02, Math.PI / 2 - 0.02), new THREE.MeshBasicMaterial({ color: 0x2d7d86, side: THREE.BackSide })); skyScene.add(envGround);
const envSun = new THREE.Mesh(new THREE.SphereGeometry(4, 12, 8), new THREE.MeshBasicMaterial({ color: new THREE.Color(9, 8, 7) })); skyScene.add(envSun);
// (round and soft: with straight edges they showed as pale rectangles on a wet road)
const nuvolaT = (() => { const w = 64, h = 32, d = new Uint8Array(w * h * 4); for (let i = 0; i < w * h; i++) d.set([255, 255, 255, 255 * (1 - sstep(0.25, 1, Math.hypot((i % w + 0.5) / w * 2 - 1, ((i / w | 0) + 0.5) / h * 2 - 1)))], i * 4); const t = new THREE.DataTexture(d, w, h); t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return t; })();
for (let i = 0; i < 7; i++) { const a = i / 7 * Math.PI * 2 + 0.4, e = 0.12 + 0.2 * ((i * 37) % 10) / 10, m = new THREE.Mesh(new THREE.PlaneGeometry(50, 14), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.7, 1.7, 1.75), side: THREE.DoubleSide, map: nuvolaT, transparent: true, depthWrite: false }));
  m.position.set(Math.cos(a) * Math.cos(e) * 92, Math.sin(e) * 92, Math.sin(a) * Math.cos(e) * 92); m.lookAt(0, 0, 0); skyScene.add(m); }
function envUpdate(roma) { envSun.position.copy(sunDir).multiplyScalar(90); envGround.material.color.set(roma ? 0xb08a62 : 0x2a7680); }
let envRT = null;
// the reflections of the sky follow the light of the course. They are redone one side of the cube for each frame and then blurred into a picture of their own: all at once they stopped the race for a moment every ten seconds.
// The new picture then comes in over the old one a little for each frame: the paint of the kart, a wet stone, must not change colour in one go
let cuboRT = null, cuboC = null, lato = -1, latoZn = null, envB = null, velata = null; const VELI = 30;
function velo(k) { if (!velata) { const m = new THREE.MeshBasicMaterial({ transparent: true, depthTest: false, depthWrite: false, toneMapped: false, fog: false }), q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m), s = new THREE.Scene(); q.frustumCulled = false; s.add(q); velata = { m, s, c: new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1) }; }
  velata.m.map = envB.texture; velata.m.opacity = k; const ac = renderer.autoClear; renderer.autoClear = false; renderer.setRenderTarget(envRT); renderer.render(velata.s, velata.c); renderer.autoClear = ac; }
let ultimoZn = null; function rifletti(zn = null, nuovo = false) { ultimoZn = zn; if (envRT && !nuovo) { lato = 0; latoZn = zn; return; } lato = -1; const z0 = skyU.uZn.value.clone(); if (zn) skyU.uZn.value.lerp(zn, 0.8); if (envRT) envRT.dispose(); envRT = pmrem.fromScene(skyScene); skyU.uZn.value.copy(z0); scene.environment = envRT.texture; luceNuova(nuovo); }
// the first time costs a little more: done before the start
export const rispecchia = () => rifletti(); /* (the sky has changed all at once: the reflections follow, a side at a time) */
export function riflessiPronti() { if (!envRT || cuboRT) return; lato = 0; latoZn = ultimoZn; while (lato >= 0) riflessiTick(); }
export function riflessiTick() { if (lato < 0) return; const T0 = renderer.getRenderTarget();
  if (!cuboRT) { cuboRT = new THREE.WebGLCubeRenderTarget(256, { type: THREE.HalfFloatType, generateMipmaps: false, minFilter: THREE.LinearFilter }); cuboC = new THREE.CubeCamera(0.1, 200, cuboRT); cuboC.coordinateSystem = renderer.coordinateSystem; cuboC.updateCoordinateSystem(); cuboC.updateMatrixWorld(true); }
  if (lato < 6) { const z0 = skyU.uZn.value.clone(); if (latoZn) skyU.uZn.value.lerp(latoZn, 0.8); renderer.setRenderTarget(cuboRT, lato); renderer.render(skyScene, cuboC.children[lato]); skyU.uZn.value.copy(z0); lato++; } else if (lato === 6) { envB = pmrem.fromCubemap(cuboRT.texture, envB); lato++; } else { velo(1 / (VELI + 7 - lato)); if (++lato > VELI + 6) { lato = -1; luceNuova(); } }
  renderer.setRenderTarget(T0); }
export const TIMES = [
  { name: 'Giorno', elev: 46, az: 205, skyH: 0xc9ecf8, skyZ: 0x2b86d9, fog: 0xc4e6f4, exp: 0.66, sun: 0xfff1dc, si: 3.4, hz: [0.78, 0.92, 0.97], zn: [0.17, 0.52, 0.85] },
  { name: 'Tramonto', elev: 7, az: 235, skyH: 0xffb27a, skyZ: 0x4a5fa8, fog: 0xf2b98c, exp: 0.58, sun: 0xffb070, si: 2.8, hz: [1.0, 0.68, 0.48], zn: [0.30, 0.38, 0.62] },
  { name: 'Sera', elev: 3, az: 250, skyH: 0xf0905e, skyZ: 0x141c4e, fog: 0x6a5a86, exp: 0.68, sun: 0xff8a5c, si: 1.1, hz: [0.6, 0.45, 0.5], zn: [0.1, 0.12, 0.3] },
  { name: 'Mattina', elev: 20, az: 120, skyH: 0xf4e6d4, skyZ: 0x4f95d6, fog: 0xd8e6ee, exp: 0.62, sun: 0xffe2b8, si: 3.0, hz: [0.80, 0.87, 0.93], zn: [0.20, 0.45, 0.82] },
  { name: 'Pomeriggio romano', elev: 24, az: 225, skyH: 0xffd694, skyZ: 0xe6a884, fog: 0xfadcab, exp: 0.70, sun: 0xffe0b4, si: 3.3, hz: [1.0, 0.80, 0.55], zn: [0.55, 0.60, 0.78] },
  { name: 'Sera romana', elev: 9, az: 238, skyH: 0xff9d52, skyZ: 0xc9707a, fog: 0xf6b077, exp: 0.80, sun: 0xffb078, si: 2.9, hz: [1.0, 0.6, 0.35], zn: [0.42, 0.34, 0.55] },
];
export function applyTime(i) {
  const t = TIMES[i];
  sunDir.setFromSphericalCoords(1, THREE.MathUtils.degToRad(90 - t.elev), THREE.MathUtils.degToRad(t.az));
  skyU.uSun.value.copy(sunDir); skyU.uHz.value.set(t.skyH); skyU.uZn.value.set(t.skyZ); skyU.uSunCol.value.set(t.sun);
  scene.fog.color.set(t.fog); renderer.toneMappingExposure = t.exp; sun.color.set(t.sun); sun.intensity = t.si;
  envUpdate(i >= 4); if (envRT) envRT.dispose(); envRT = pmrem.fromScene(skyScene); scene.environment = envRT.texture; luceNuova(true);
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
const VITA = [ // the eight lights of the Origini course, one for each age
  { sH: 0x9a3014, sZ: 0x0c0612, fog: 0x5a2014, sg: 0xff7030, cA: 0x2a1010, cB: 0x8a3818, cv: 0.5, exp: 0.86, sun: 0xffb080, si: 2.2, el: 34, az: 40, h: 0xa06050, g: 0xb04420, hi: 0.95, n: 0.8, d: 0.0021, env: 0.85, st: 0.9 },
  { sH: 0x4fd0b0, sZ: 0x143a70, fog: 0x2a8088, sg: 0xa8ffe0, cA: 0x2f8f98, cB: 0x88f0d8, cv: 0.5, exp: 0.8, sun: 0xe0fff0, si: 2.4, el: 52, az: 30, h: 0x98f4e4, g: 0x8a5aa8, hi: 1.0, n: 0.3, d: 0.0019, env: 0.9, st: 0 },
  { sH: 0xf090b0, sZ: 0x5a2a86, fog: 0xa85a90, sg: 0xffd0c0, cA: 0xa04a90, cB: 0xffb0c8, cv: 0.55, exp: 0.78, sun: 0xffeede, si: 2.3, el: 56, az: 24, h: 0xffc0dc, g: 0xa05a70, hi: 1.0, n: 0.3, d: 0.0026, env: 0.9, st: 0 },
  { sH: 0x3fb0dc, sZ: 0x0c4690, fog: 0x2478ae, sg: 0xc8f4ff, cA: 0x2a80b8, cB: 0x90e0ff, cv: 0.45, exp: 0.78, sun: 0xd4f6ff, si: 2.6, el: 62, az: 20, h: 0xa4e4ff, g: 0x5a9cb0, hi: 1.0, n: 0.1, d: 0.0052, env: 0.95, st: 0 },
  { sH: 0xd8eeea, sZ: 0x2c84cc, tr: 0.25, fog: 0xc8d2b0, sg: 0xfff0c8, cA: 0xc4c4b0, cB: 0xffffff, cv: 0.42, exp: 0.62, sun: 0xfff0cc, si: 3.3, el: 38, az: 40, h: 0xd4e8f4, g: 0x8a8a50, hi: 0.68, n: 0, d: 0.0015, env: 0.95, st: 0 },
  { sH: 0x2c4c8c, sZ: 0x0a0f26, fog: 0x1c2c4a, sg: 0x9fd8ff, cA: 0x1a2646, cB: 0x4a70b0, cv: 0.4, exp: 0.84, sun: 0xeef6ff, si: 1.7, el: 72, az: 20, h: 0xd4e6ff, g: 0x7088b4, hi: 1.3, n: 0.2, d: 0.0014, env: 1.0, st: 0 },
  { sH: 0xdcf0c4, sZ: 0x3a90c4, fog: 0xa8c89a, sg: 0xfff6cc, cA: 0xb0c4b0, cB: 0xffffff, cv: 0.42, exp: 0.64, sun: 0xfff4cc, si: 3.1, el: 46, az: 34, h: 0xcfeacc, g: 0x6a8a48, hi: 0.72, n: 0, d: 0.0022, env: 0.95, st: 0 },
  { sH: 0xb0d6e2, sZ: 0x2458b4, tr: 0.75, fog: 0xe4c0a0, sg: 0xffb860, cA: 0xa88aa4, cB: 0xffd4aa, cv: 0.42, exp: 0.74, sun: 0xffcf98, si: 3.4, el: 27, az: 148, h: 0xd4c4dc, g: 0xa88a5a, hi: 1.1, n: 0.2, d: 0.0009, env: 0.95, st: 0.1 }];
// the dawn of people: a low sun at the end of the road, right behind Eve and Adam, and a sky that is still night above
const ALBA = { sH: 0x96c8da, sZ: 0x143c98, tr: 1, fog: 0xd4a27c, sg: 0xffcf70, cA: 0x846896, cB: 0xffc68e, cv: 0.50, exp: 0.80, sun: 0xffc886, si: 3.1, el: 24, elS: 10, az: 3.3, h: 0xc0b8ea, g: 0x9a7448, hi: 1.15, n: 0.2, d: 0.0011, env: 1.0, st: 0.3 };
const PRATO = new THREE.Color(0.40, 0.52, 0.30), SABBIA = new THREE.Color().setRGB(0.78, 0.60, 0.56); // the plain around the town of the Jazz: meadows in the haze
const CARTA_ = { sH: 0xf8edd6, sZ: 0xbfdbe4, fog: 0xf1e6d2, sg: 0xfff0d0, cA: 0xe6dccb, cB: 0xffffff, cv: 0.28, exp: 0.63, sun: 0xfff2de, si: 3.1, el: 46, az: 36, h: 0xecf1fa, g: 0xdccdb2, hi: 0.92, n: 0, d: 0.0010, env: 1.0 }; // the light of a writing desk by a window
const NOTTE_ = { sH: 0x141a2c, sZ: 0x05070f, fog: 0x0a0d16, sg: 0x000000, cA: 0x0a0c14, cB: 0x1c2436, cv: 0.7, exp: 0.9, sun: 0xffd0a0, si: 1, el: 60, az: 30, h: 0x806050, g: 0x403028, hi: 1, n: 0, d: 0.0008, env: 1 }; // the stormy night round the villa: indoors the light comes from its rooms (villa.js)
// the sweets course: a golden afternoon with clouds of candy floss, which ends pink
const DOLCE_ = [{ sH: 0xd2eef4, sZ: 0x3496e0, tr: 0.25, fog: 0xf2dcd0, sg: 0xfff2d4, cA: 0xe8a4b8, cB: 0xfff2ee, cv: 0.46, exp: 0.64, sun: 0xffe6bc, si: 3.3, el: 34, az: 40, h: 0xdce6f8, g: 0xc89a78, hi: 0.72, n: 0, d: 0.0011, env: 0.95 },
  { sH: 0xc0e2ee, sZ: 0x3a80dc, tr: 0.62, fog: 0xf0ccc0, sg: 0xffd098, cA: 0xe090b0, cB: 0xffe6dc, cv: 0.48, exp: 0.68, sun: 0xffcf98, si: 3.0, el: 20, az: 34, h: 0xd4c8ec, g: 0xc08a70, hi: 0.80, n: 0.1, d: 0.0012, env: 0.95 }];
// the neon town of the arena of the eggs (arena_citta.js has a sky of its own: these are the colours the karts mirror)
const NEON_ = { sH: 0xb0569e, sZ: 0x2c2288, fog: 0x3a2060, sg: 0x000000, cA: 0x4a2a80, cB: 0xa060b8, cv: 0.4, exp: 0.86, sun: 0xd8d0ff, si: 1.6, el: 52, az: 30, h: 0x8a7cf0, g: 0x7a3a80, hi: 1, n: 0, d: 0.001, env: 1 };
// Rome: a golden afternoon, then the sunset, then the blue hour, when every window of the town lights up (roma.js, romaNight)
const ROMA_ = [{ sH: 0xd6ecf8, sZ: 0x1668c8, fog: 0xf0e2cc, exp: 0.66, sun: 0xffe6c0, si: 3.7, el: 40, az: 225, h: 0xdcdfea, g: 0xd2b49a, hi: 1.02, cA: 0xc6c4d6, cB: 0xfffaf0, sg: 0xffdca4, tr: 0.25, cv: 0.42, n: 0, env: 0.85, d: 0.00050, pr: 0xa3b186 },
  { sH: 0xd0e2ee, sZ: 0x1560b4, fog: 0xe6c0a6, exp: 0.73, sun: 0xffbc80, si: 3.3, el: 17, az: 234, h: 0xbcc4e2, g: 0xc49a80, hi: 0.98, cA: 0xa9a6c8, cB: 0xffe4c4, sg: 0xffb468, tr: 0.75, cv: 0.42, n: 0.25, env: 0.85, d: 0.00060, pr: 0xa89a72 },
  { sH: 0x5f93c4, sZ: 0x0a2c66, fog: 0x70829e, exp: 0.86, sun: 0xffb08c, si: 0.55, el: 12, az: 240, h: 0x7ca0e4, g: 0x8c7264, hi: 0.90, cA: 0x3f63a0, cB: 0xe6b0a4, sg: 0xff9a5c, tr: 0.55, cv: 0.42, n: 1, env: 0.9, d: 0.00080, pr: 0x505862 }];
const MONTI_ = new THREE.Color(), AZZURRO_ = new THREE.Color(0x8fb0dc);
function romaTime(k) { const i = k < 0.38 ? 0 : 1, A = ROMA_[i], B = ROMA_[i + 1]; let t = i ? Math.min(1, (k - 0.38) / 0.40) : k / 0.38; t = t * t * (3 - 2 * t); const L = c => A[c] + (B[c] - A[c]) * t, H = (c, out) => lc(A[c], B[c], t, out), sera = sstep(0.20, 0.66, k);
  skyU.uCl.value = 1; skyU.uCv.value = L('cv'); { const [a, b] = NUBI.roma; skyU.uNu.value.set(...a.map((v, j) => lerp(v, b[j], k))); skyU.uNf.value = FASE.roma; } skyU.uAu.value = 0; skyU.uBa.value.w = 0; skyU.uNo.value = 0; skyU.uTr.value = L('tr'); H('cA', skyU.uClA.value); H('cB', skyU.uClB.value);
  sunDir.setFromSphericalCoords(1, THREE.MathUtils.degToRad(90 - L('el')), THREE.MathUtils.degToRad(L('az'))); skyU.uSun.value.copy(sunDir); H('sH', skyU.uHz.value); H('sZ', skyU.uZn.value); H('sg', skyU.uSunCol.value);
  H('fog', scene.fog.color); scene.fog.density = L('d'); renderer.toneMappingExposure = L('exp'); H('sun', sun.color); sun.intensity = L('si'); H('h', hemi.color); H('g', hemi.groundColor); hemi.intensity = L('hi'); scene.environmentIntensity = L('env'); romaNight(sera); H('pr', floor.material.color); terrainMat.emissive.setRGB(0.036 * sera, 0.027 * sera, 0); /* (the squares, in the blue hour: the lamps warm them) */ MONTI_.copy(scene.fog.color).lerp(AZZURRO_, 0.72 * (1 - sera)); starMat.opacity = L('n') * 0.6; stars.visible = L('n') > 0.1;
  { const h = skyU.uHz.value, z = skyU.uZn.value; waterU.uSun.value.copy(sunDir); waterU.uHz.value.set(h.r, h.g, h.b); waterU.uZn.value.set(z.r, z.g, z.b); waterU.uSunCol.value.copy(sun.color); }
  for (const m of farMats) { m.uniforms.uHaze.value.copy(MONTI_); m.uniforms.uLit.value.copy(sun.color).multiplyScalar(Math.min(1.5, 0.35 + sun.intensity * 0.34)); } // (the hills behind the town are blue with distance)
  if (Math.abs(k - envK) > 0.06 || envK < 0 || envRoma !== true) { const nuovo = envK < 0 || envRoma !== true; envK = k; envRoma = true; envUpdate(true); rifletti(null, nuovo); } }
const ST = { dolci: DOLCE_, arena: [NEON_, NEON_], villa: [NOTTE_, NOTTE_], vita: VITA, libro: [CARTA_, CARTA_], jazz: [{ sH: 0xbce0f2, sZ: 0x1a56be, fog: 0xbcdef0, sg: 0xffe2ac, cA: 0xe0a8b4, cB: 0xfffaee, cv: 0.44, exp: 0.66, sun: 0xffecc8, si: 3.2, el: 32, az: 34, h: 0xc8dcf6, g: 0xa89078, hi: 0.90, n: 0.10, d: 0.0011, env: 1 },
  { sH: 0x8cb4e4, sZ: 0x12389c, fog: 0x5a74b4, sg: 0xffa088, cA: 0x4460b0, cB: 0xf8a8b0, tr: 0.22, cv: 0.42, exp: 0.94, sun: 0xc0ccff, si: 1.30, el: 46, az: 24, h: 0x8c9cd8, g: 0x7a5a58, hi: 1.05, n: 1, d: 0.0015, env: 1 }],
  citta: [{ sH: 0x2c4c90, sZ: 0x04123e, fog: 0x28386a, sg: 0x5070b8, cA: 0x182a5c, cB: 0x7088c8, ba: 0xf4924e, bw: 0.58, exp: 0.86, sun: 0xffcfa8, si: 0.95, el: 64, az: 20, h: 0x5f78bc, g: 0x6a4838, hi: 0.62, n: 1, d: 0.0021, env: 0.75 },
  { sH: 0xa0d2f0, sZ: 0x0e4cb4, fog: 0xb8b2b8, sg: 0xffb070, cA: 0x7a8cc0, cB: 0xffe4ca, ba: 0xffc488, bw: 0.50, tr: 0.18, exp: 0.74, sun: 0xffc896, si: 2.5, el: 16, az: 24, h: 0xacbce2, g: 0x907468, hi: 0.75, n: 0.42, d: 0.0017, env: 0.95 }],
  deserto: [{ sH: 0xd2ecf4, sZ: 0x0e66cc, tr: 0.12, fog: 0xecceb0, sg: 0xfff4e4, cA: 0xf4d8c4, cB: 0xffffff, exp: 0.62, sun: 0xffdca8, si: 3.3, el: 30, az: -58, h: 0xcfdcf0, g: 0xc07a4c, hi: 0.55, n: 0, d: 0.0011, env: 0.9 },
  { sH: 0xa4ccd6, sZ: 0x1a4a98, fog: 0xdcb296, sg: 0xffa85c, cA: 0x9a6c8a, cB: 0xffbc92, tr: 0.85, exp: 0.7, sun: 0xffb070, si: 3.5, el: 15, elS: 9, az: -38, h: 0xb4b4d4, g: 0xc08460, hi: 0.74, n: 0.35, d: 0.0013, env: 0.95 }],
  neve: [{ sH: 0xf4d6da, sZ: 0x6f8fe0, fog: 0xd3d2ea, sg: 0xffe6d0, cA: 0xb8b4d4, cB: 0xfff4f2, cv: 0.5, exp: 0.6, sun: 0xffe2cc, si: 2.8, el: 22, az: -52, h: 0xc4d0ff, g: 0xb0b8dc, hi: 0.65, n: 0, d: 0.0015, env: 0.9 },
  { sH: 0x3a62a2, sZ: 0x071a48, fog: 0x42609e, sg: 0x5a6aa0, cA: 0x22407e, cB: 0x86a0d8, cv: 0.56, exp: 0.95, sun: 0xbccaff, si: 1.30, el: 38, az: -30, h: 0x7f98dc, g: 0x5a70ac, hi: 0.75, n: 1, d: 0.0017, env: 1, au: 1 },
  { sH: 0xd6e9fa, sZ: 0x2470dc, fog: 0xcfe0f4, sg: 0xfff2dc, cA: 0xb2c4e0, cB: 0xffffff, cv: 0.42, exp: 0.6, sun: 0xfff0d6, si: 3.2, el: 28, az: -52, h: 0xc4daff, g: 0xb0c2e6, hi: 0.60, n: 0, d: 0.0012, env: 0.92 }],
  vulcano: [{ sH: 0xcfe2f0, sZ: 0x2f72cf, fog: 0xc9d8e4, sg: 0xfff0d8, cA: 0xaab4c4, cB: 0xffffff, cv: 0.38, exp: 0.6, sun: 0xfff0d8, si: 3.3, el: 32, az: 38, h: 0xcfe2f6, g: 0x8c7c70, hi: 0.6, n: 0, d: 0.0011, env: 0.95 },
  { sH: 0xa8c8d8, sZ: 0x1f4690, fog: 0xcabab6, sg: 0xffa468, cA: 0x6e6a96, cB: 0xffbc9e, tr: 0.80, cv: 0.42, exp: 0.74, sun: 0xffb488, si: 2.4, el: 12, az: 44, h: 0xa6aadc, g: 0x8a5a4c, hi: 0.8, n: 0.8, d: 0.0014, env: 0.9 }],
  faro: [{ sH: 0xd4e8f0, sZ: 0x2872c8, tr: 0.35, fog: 0xd4d6d8, sg: 0xffe4b8, cA: 0xa8b0c0, cB: 0xfffaf0, cv: 0.38, exp: 0.6, sun: 0xffe4bc, si: 3.2, el: 26, az: 48, h: 0xc8dcf0, g: 0x7a8050, hi: 0.6, n: 0, d: 0.0013, env: 0.9 },
  { sH: 0x98c2d4, sZ: 0x1a448c, fog: 0xc4b8b6, sg: 0xffa05c, cA: 0x626c9c, cB: 0xffb28c, tr: 0.80, cv: 0.4, exp: 0.78, sun: 0xffb082, si: 2.1, el: 9, az: 40, h: 0x98a8e0, g: 0x646050, hi: 0.8, n: 0.9, d: 0.0015, env: 0.95 }],
  // the city that folds: a golden morning that becomes an evening, when its windows light up (capo_forme.js, capoSera)
  capovolta: [{ sH: 0xd6ecf6, sZ: 0x1a72d0, fog: 0xf4e4ce, sg: 0xffe0ac, cA: 0xc4c6d8, cB: 0xfffaf2, tr: 0.16, cv: 0.42, exp: 0.66, sun: 0xffeac8, si: 4.7, el: 28, elS: 15, az: 36, h: 0xd4e0f6, g: 0xc6ae98, hi: 0.90, n: 0, d: 0.0008, env: 0.95 },
  { sH: 0x7fb0d4, sZ: 0x0a2f78, fog: 0x6e8ab8, sg: 0xffa868, cA: 0x446aa8, cB: 0xffcbab, tr: 0.5, cv: 0.36, exp: 0.84, sun: 0xffb478, si: 1.35, el: 16, elS: 3, az: 24, h: 0x86a2ea, g: 0x6c6a86, hi: 0.95, n: 0.7, d: 0.0011, env: 0.95 }],
  costa: [{ sH: 0xcfe6f0, sZ: 0x1f74d0, fog: 0xc8dfe4, sg: 0xfff0d0, cA: 0xb0bccc, cB: 0xffffff, cv: 0.42, exp: 0.6, sun: 0xffeccc, si: 3.6, el: 38, az: 44, h: 0xd0e8f8, g: 0x8a9a58, hi: 0.62, n: 0, d: 0.0011, env: 0.95 },
  { sH: 0xffd6bc, sZ: 0x86a4dc, fog: 0xfbdcc8, sg: 0xffdcae, cA: 0xe8aeb0, cB: 0xfff4ea, tr: 0.45, cv: 0.42, exp: 0.72, sun: 0xffddb6, si: 3.5, el: 30, az: 42, h: 0xeadfe8, g: 0xa89a70, hi: 0.74, n: 0, d: 0.0010, env: 0.95 }], // not a sunset: the same bright day, the colour of peaches (asked for by the person: pink and peach, and bright)
  isola: [{ sH: 0xc4e8f6, sZ: 0x1466d2, fog: 0xc6e2ee, sg: 0xfff4dc, cA: 0xb4c4d4, cB: 0xffffff, cv: 0.44, exp: 0.58, sun: 0xfff2dc, si: 3.5, el: 44, az: 36, h: 0xd4ecff, g: 0xc8b088, hi: 0.6, n: 0, d: 0.001, env: 0.95 },
  { sH: 0xb6dce6, sZ: 0x1a5cc0, fog: 0xdcd2c8, sg: 0xffc078, cA: 0x9a9ec4, cB: 0xffdeba, tr: 0.72, cv: 0.42, exp: 0.66, sun: 0xffc890, si: 3.2, el: 15, az: 30, h: 0xb4c2ea, g: 0xb4927a, hi: 0.78, n: 0.4, d: 0.0011, env: 0.95 }] };
ST.sala = ST.artico = [ST.faro[0], ST.faro[0]]; // (only until the light of the cafe' comes: vassoio_forme.js)
const SHAL = { coast: 0x66dccb, costa: 0x46d6c6, isola: 0x35dccb, vulcano: 0x6fc4b8, faro: 0x5fa39c }; // over the shallows
const SEA = { coast: [0x18b0b4, 0x0a4f86], costa: [0x1fb8bc, 0x0b5894], isola: [0x22c4c0, 0x0c639c], vulcano: [0x2fa9b4, 0x174c78], faro: [0x2a7f8c, 0x123f62] };
const _sd = V3(), _hz = new THREE.Color();
// everything the light of a landscape is made of, at a moment of its day (k: 0 start, 1 end)
const PC = ['sH', 'sZ', 'fog', 'sg', 'cA', 'cB', 'sun', 'h', 'g'], PN = ['exp', 'si', 'el', 'az', 'hi', 'n', 'd', 'env', 'cv'], EG = { citta: 0x241a30, neve: 0xa4b0d0, vulcano: 0x6a5a50, isola: 0x4a9a98, costa: 0x5a7a48, faro: 0x4a5a48, libro: 0xb8a68a, villa: 0x2a2018, dolci: 0x9a7a5c, arena: 0x342a66, capovolta: 0x9c8a78, sala: 0x6a4a34, artico: 0xb4c8d4 };
const SEAS = ['vulcano', 'faro', 'isola', 'costa'];
function pal(th, k) { if (th === 'isola') k = Math.max(0, (k - 0.42) / 0.58); else if (th === 'costa') k = Math.min(1, Math.max(0, (k - 0.60) / 0.25)); /* the lagoon stays in full daylight for a good while; on the coast only the last part turns to peach, and stays bright */ let [A, B] = ST[th], t = k * k * (3 - 2 * k); const O = {}, alpi = th === 'neve' && !GIRO; if (alpi) { const q = k < 0.46 ? (A = ST.neve[2], B = ST.neve[0], k / 0.46) : Math.min(1, (k - 0.46) / 0.19); t = q * q * (3 - 2 * q); } /* the Snow course has three: the morning, the pink of the sunset on the peaks, the night */ if (th === 'vita') { [B, t] = passaggio(tS); A = VITA[Math.max(0, B - 1)]; B = VITA[B]; const q = albaK(tS); if (q > 0) { const X = {}; for (const c of PC) X[c] = _ca.set(A[c]).lerp(_cb.set(B[c]), t).getHex(); for (const c of [...PN, 'st']) X[c] = lerp(A[c] ?? 0.4, B[c] ?? 0.4, t); X.tr = lerp(A.tr || 0, B.tr || 0, t); A = X; B = ALBA; t = q; } } const ci = th === 'citta', sea = SEAS.includes(th);
  for (const c of PC) O[c] = new THREE.Color(A[c]).lerp(_cb.set(B[c]), t); for (const c of PN) O[c] = lerp(A[c] ?? 0.4, B[c] ?? 0.4, t); O.ba = new THREE.Color(A.ba ?? 0xf08a56).lerp(_cb.set(B.ba ?? 0xf08a56), t); O.bw = lerp(A.bw || 0, B.bw || 0, t); O.tr = lerp(A.tr || 0, B.tr || 0, t); (NUBI[th] || NUBI.isola)[0].forEach((v, i) => { O['n' + i] = lerp(v, (NUBI[th] || NUBI.isola)[1][i], t); }); // (n0..n3: what clouds there are, cielo.js)
  O.ds = ci ? 1 : 0; O.nc = ci || th === 'jazz' || th === 'vita' ? O.n : 0; O.t = t; O.elS = ci ? lerp(-5, 4, t) : lerp(A.elS ?? A.el, B.elS ?? B.el, t); O.st = ci ? 0.5 * (1 - t) : B.au ? 0.8 * sstep(0.5, 0.9, t) : th === 'costa' ? 0 : 0.4 * sstep(0.6, 1, t); O.au = (B.au || 0) * sstep(0.45, 0.9, t); if (th === 'vita') O.st = lerp(A.st, B.st, t); if (alpi) { O.st = 0.8 * sstep(0.55, 0.68, k); O.au = sstep(0.56, 0.70, k); }
  const dim = lerp(1, th === 'costa' ? 0.90 : 0.62, t), S = SEA[th] || SEA.faro; O.sea = sea ? 1 : 0; O.te = new THREE.Color(S[0]).multiplyScalar(dim); O.de = new THREE.Color(S[1]).multiplyScalar(dim); O.sl = new THREE.Color(SHAL[th] || SHAL.faro); O.amp = th === 'isola' ? 0.34 : th === 'costa' ? 0.6 : 1; O.cau = th === 'isola' || th === 'costa' ? 1 : 0; O.pk = th === 'vulcano' ? 430 : 0;
  O.fl = sea ? new THREE.Color(S[1]).multiplyScalar(0.5) : th === 'jazz' ? O.fog.clone().multiply(PRATO) : th === 'deserto' ? O.fog.clone().multiply(SABBIA) : O.fog.clone().multiplyScalar(ci ? 0.35 : 0.8); O.eg = new THREE.Color(EG[th] || 0x9a5a38); O.fy = sea ? -5 : ci ? -3 : 1.2; return O; }
const mixP = (X, Y, w) => { if (!X.sea && Y.sea) for (const c of ['te', 'de', 'sl', 'amp', 'cau']) X[c] = Y[c]; else if (X.sea && !Y.sea) for (const c of ['te', 'de', 'sl', 'amp', 'cau']) Y[c] = X[c];
  const O = {}; for (const c in X) O[c] = X[c].isColor ? X[c].clone().lerp(Y[c], w) : lerp(X[c], Y[c], w); if (X.sea !== Y.sea) O.fy = lerp(X.sea ? Y.fy : X.fy, -0.4, sstep(0, 0.55, O.sea)); return O; };
// Gran Tour: which hours of its own day each landscape shows, so that one race goes from the night to the dawn, the noon, the sunset and the night again
const KR = { citta: [0, 1], faro: [0.05, 0.3], isola: [0, 0.55], vulcano: [0.42, 0.8], deserto: [0.5, 1], neve: [0.64, 1] }; let tS = 0, envS = -1e9, envChi = ''; export const setTourS = s => { tS = s; };
// the starry night of the Jazz course (sogno.js) laid over the evening
let NOTTE = 0; const NTC = { sH: 0x24479a, sZ: 0x050b2c, fog: 0x1c3272, sg: 0x3c5cb0, cA: 0x0c1844, cB: 0x2c4a98, sun: 0xa8c4ff, h: 0x6a88d4, g: 0x3c3a5c }, NTN = { exp: 1.02, si: 0.85, hi: 0.95, env: 0.55, d: 0.0017, st: 0.8, nc: 1, cv: 0.62 }; for (const c in NTC) NTC[c] = new THREE.Color(NTC[c]); export const setNotte = n => { NOTTE = n; }; export const NOTTI = { capovolta: [[0.050, 0.120, 0.36], [0.006, 0.016, 0.075], [0.03, 0.09, 0.27], [0.28, 0.37, 0.66]], jazz: [[0.050, 0.125, 0.40], [0.007, 0.018, 0.085], [0.05, 0.13, 0.40], [0.66, 0.40, 0.56]], altre: [[0.115, 0.075, 0.27], [0.010, 0.012, 0.055], [0.10, 0.09, 0.30], [0.62, 0.36, 0.60]] };
// the volcano course: under the mountain the evening turns the colour of embers and ash; inside it (cuore.js) the only light comes from the lava and from the crater
let VICINO = 0, DENTRO = 0, specchioD = null; export function setCuore(v, d, env) { VICINO = v; DENTRO = d; specchioD = env; }
const VIC = { sH: 0xc4523a, sZ: 0x33193a, fog: 0x6e3433, sg: 0xff7c42, cA: 0x35202c, cB: 0xc0503a, sun: 0xff9468, h: 0x8a6a86, g: 0x8a3a20 }, VIN = { exp: 0.76, si: 1.9, hi: 0.85, env: 0.75, d: 0.0015, cv: 0.55 }, DEC = { sH: 0x4a160c, sZ: 0x160707, fog: 0x2c0d09, sg: 0x000000, cA: 0x140a0a, cB: 0x2a1410, sun: 0xffe6cc, h: 0x8c7470, g: 0xd47a4c }, DEN = { exp: 0.95, si: 2.1, el: 62, az: 31, hi: 0.95, env: 0.7, d: 0.0027, st: 0, n: 1 }; for (const o of [VIC, DEC]) for (const c in o) o[c] = new THREE.Color(o[c]);
// the sandstorm of the Desert course (sabbia.js): the air fills with ochre dust and the far things go
let BUFERA = 0; export const setBufera = k => { BUFERA = k; };
// the golden dusk inside the windmill of the Faro (mulino.js)
let DORATA = 0; export const setCaldo = k => { DORATA = k; }; const CADC = { fog: 0x6e4a2c, sun: 0xffc284, h: 0xc49a70, g: 0x86603c }, CADN = { si: 1.0, hi: 0.95, el: 36, env: 0.34 }; for (const c in CADC) CADC[c] = new THREE.Color(CADC[c]);
// the night of the cave of the glow-worms (lucciole.js): a little blue from above, the light of the water from below
let BUIO = 0; export const setBuio = k => { BUIO = k; }; const BUIC = { fog: 0x0b2038, sun: 0xa9d6ff, h: 0x3f74b8, g: 0x1f8fe0 }, BUIN = { si: 0.62, hi: 0.70, el: 78, env: 0.16 }; for (const c in BUIC) BUIC[c] = new THREE.Color(BUIC[c]);
// inside the cave of basalt of the volcano (canne.js): the sky comes in from the two mouths, and the pools of lava shine from below
let GROTTA = 0; export const setGrotta = k => { GROTTA = k; }; const GRC = { h: new THREE.Color(0xa9b4c6), g: new THREE.Color(0xc08a6a) }, GRN = { hi: 1.0, env: 0.30 };
// inside the great tank of the City course (acquario.js): the light comes down through a hundred metres of water
let VASCA = 0; export const setVasca = k => { VASCA = k; }; const VAC = { fog: 0x07506f, sun: 0xb4f0ff, h: 0x7fd8ea, g: 0x1c5a78 }, VAN = { si: 1.75, hi: 1.25, d: 0.0085, exp: 0.95, el: 74, env: 0.55 }; for (const c in VAC) VAC[c] = new THREE.Color(VAC[c]);
// inside the bottle of the Island (bottiglia.js) the light comes through green glass
// in the nucleus of the cell (cellula.js): a deep violet dusk, the warm light comes in from the windows
const NUC = { fog: 0x2a1c6c, sun: 0xffdcae, h: 0x9a86ff, g: 0x6a48b8 }, NUN = { si: 1.15, hi: 0.86, d: 0.0036, env: 0.42, el: 64 }; for (const c in NUC) NUC[c] = new THREE.Color(NUC[c]);
let VETRO = 0, TUBO_ = 0; export const setVerde = (k, onda = 0) => { VETRO = k; TUBO_ = onda; }; const ONC = { sun: new THREE.Color(0xc4f4e4), h: new THREE.Color(0x86d4d6), g: new THREE.Color(0x4fa6a4) }, ONN = { si: 1.9, hi: 1.25 }; // (onda: inside the hollow wave of the island)
 const VEC = { sun: new THREE.Color(0xf0f8c2), h: new THREE.Color(0xb4d4c2), g: new THREE.Color(0xa2b492) }, VEN = { hi: 0.95 };
const BUF = { sH: 0xd29a5c, sZ: 0xa8743f, fog: 0xc98f52, sg: 0xffd9a4, cA: 0xa8743f, cB: 0xdba868, sun: 0xffd2a0, h: 0xe2b88c, g: 0xc08a54 }, BUN = { si: 1.25, hi: 1.05, d: 0.0128, cv: 0.80, st: 0 }; for (const c in BUF) BUF[c] = new THREE.Color(BUF[c]);
// the moods of the course "Claudy" (libro.js): a list of [colours, numbers, how much], one over the other; notte: how starry the sky is
let FIABA = null, FNOTTE = 0; export const setFiaba = (l, notte = 0) => { FIABA = l; FNOTTE = notte; };
// the rooms of the villa (villa.js): { h, g, sun, dir, si, hi, env, envI, chiusa }, the light where the kart is now
let STANZA = null; export const setStanza = q => { STANZA = q; };
const verso = (O, c, n, k) => { for (const q in c) O[q].lerp(c[q], k); for (const q in n) O[q] = lerp(O[q], n[q], k); };
function stradaTime(k) { let O, m = null; if (!GIRO) O = pal(THEME, THEME === 'deserto' ? 0.95 * sstep(0.42, 0.94, k) : k); else { const q = luceMix(tS); m = { a: q.a, b: q.b, w: q.w }; const kk = x => lerp(KR[x][0], KR[x][1], x === THEME ? k : x === m.a ? 1 : 0); O = pal(m.a, kk(m.a)); if (m.w > 0) O = mixP(O, pal(m.b, kk(m.b)), m.w); O.az = lerp(44, -44, clamp(tS / 4320, 0, 1));
    aheadFor(m.a, m.b, m.w); horizonFor(m.a, m.b, m.w); }
  if (NOTTE > 0 && !GIRO) { for (const c in NTC) O[c].lerp(NTC[c], NOTTE); for (const c in NTN) O[c] = lerp(O[c], NTN[c], NOTTE); O.bw *= 1 - NOTTE; } skyU.uNo.value = GIRO ? 0 : Math.max(NOTTE, FNOTTE); if (skyU.uNo.value > 0) (NOTTI[THEME] || NOTTI.altre).forEach((c, i) => skyU['uN' + 'abcd'[i]].value.setRGB(...c)); if (FIABA && !GIRO && (THEME === 'libro' || THEME === 'dolci' || THEME === 'capovolta' || THEME === 'vita')) for (const [c, q, w] of FIABA) if (w > 0.002) verso(O, c, q, w); const den = !GIRO && THEME === 'vulcano' ? DENTRO : 0; if (!GIRO && THEME === 'vulcano') { if (VICINO > 0) verso(O, VIC, VIN, VICINO); if (den > 0) verso(O, DEC, DEN, den); if (GROTTA > 0) verso(O, GRC, GRN, GROTTA); } if (THEME === 'vita' && !GIRO) { const n = nucleoK(tS); if (n > 0) verso(O, NUC, NUN, n); } if (BUFERA > 0 && !GIRO) verso(O, BUF, BUN, BUFERA); if (VASCA > 0 && !GIRO) verso(O, VAC, VAN, VASCA); if (BUIO > 0 && !GIRO) verso(O, BUIC, BUIN, BUIO); if (DORATA > 0 && !GIRO) verso(O, CADC, CADN, DORATA); if (VETRO > 0 && !GIRO && THEME === 'isola') verso(O, TUBO_ ? ONC : VEC, TUBO_ ? ONN : VEN, VETRO);
  const Vi = !GIRO && (THEME === 'villa' || THEME === 'arena' || THEME === 'sala' || THEME === 'artico') ? STANZA : null; if (Vi) { O.h.copy(Vi.h); O.g.copy(Vi.g); O.sun.copy(Vi.sun); O.hi = Vi.hi; O.si = Vi.si; O.exp = Vi.exp; O.env = Vi.envI; O.fog.copy(Vi.fog); O.d = Vi.d; }
  const dg = THREE.MathUtils.degToRad; sunDir.setFromSphericalCoords(1, dg(90 - O.el), dg(O.az)); if (Vi) sunDir.copy(Vi.dir); _sd.setFromSphericalCoords(1, dg(90 - O.elS), dg(O.az)); skyU.uSun.value.copy(_sd); skyU.uHz.value.copy(O.sH); skyU.uZn.value.copy(O.sZ); skyU.uSunCol.value.copy(O.sg); skyU.uCl.value = 1; skyU.uClA.value.copy(O.cA); skyU.uClB.value.copy(O.cB);
  scene.fog.color.copy(O.fog); scene.fog.density = O.d; renderer.toneMappingExposure = O.exp; sun.color.copy(O.sun); sun.intensity = O.si; sun.shadow.intensity = THEME === 'capovolta' && !GIRO ? 0.76 : 1; /* (between tall houses of pale stone the shade is never black: the stone gives the light back) */ hemi.color.copy(O.h); hemi.groundColor.copy(O.g); hemi.intensity = O.hi; scene.environmentIntensity = O.env;
  nightLevel(O.nc, O.t); starMat.opacity = O.st; stars.visible = O.st > 0.05; floor.material.color.copy(O.fl); skyU.uCv.value = O.cv; { const q = 1 - sstep(0.5, 0.8, O.cv); skyU.uNu.value.set(O.n0 * q, O.n1 * q, O.n2 * q, O.n3 * q); skyU.uNf.value = GIRO ? 0 : FASE[THEME] || 0; } skyU.uAu.value = O.au; skyU.uTr.value = O.tr; skyU.uBa.value.set(O.ba.r, O.ba.g, O.ba.b, O.bw);
  _ca.copy(hemi.color).multiplyScalar(hemi.intensity * 0.75); _cb.copy(sun.color).multiplyScalar(sun.intensity * 0.33); aheadLight(sunDir, _cb, _ca, _hz.copy(skyU.uHz.value).lerp(scene.fog.color, 0.5), O.n);
  if (O.sea > 0) { waterU.uSun.value.copy(sunDir); const h = skyU.uHz.value, z = skyU.uZn.value; waterU.uHz.value.set(h.r, h.g, h.b); waterU.uZn.value.set(z.r, z.g, z.b); waterU.uSunCol.value.copy(sun.color); waterU.uTeal.value.copy(O.te); waterU.uDeep.value.copy(O.de); waterU.uSh.value.copy(O.sl); waterU.uAmp.value = O.amp; uCau.value = O.cau; waterU.uPkH.value = O.pk; }
  waterU.uAl.value = O.sea >= 1 ? 1 : sstep(0.3, 0.95, O.sea); water.visible = O.sea > 0.3 && den < 0.9; sky.visible = floor.visible = den < 0.9; floor.position.y = floorY = O.fy; if (specchioD && envRT) scene.environment = den > 0.5 ? specchioD : envRT.texture;
  const chi = m && (m.w > 0.5 ? m.b : m.a); if (GIRO ? chi !== envChi || Math.abs(tS - envS) > 240 || envK < 0 : NOTTE === 0 && den === 0 && Math.abs(k - envK) > 0.08 || envK < 0 || envRoma !== THEME) { const nuovo = envK < 0 || !GIRO && envRoma !== THEME; envK = k; envS = tS; envChi = chi; envRoma = THEME; envSun.position.copy(sunDir).multiplyScalar(90); envGround.material.color.copy(O.eg); rifletti(null, nuovo); } if (Vi) { if (Vi.env) scene.environment = Vi.env; if (Vi.chiusa) sky.visible = floor.visible = horizon.visible = stars.visible = false; } }
export function applyTimeK(k) {
  k = Math.min(1, Math.max(0, k)); if (isStrada()) return stradaTime(k); if (THEME === 'roma') return romaTime(k); skyU.uCl.value = 1; skyU.uCv.value = 0.43; { const [a, b] = NUBI.coast; skyU.uNu.value.set(...a.map((v, i) => lerp(v, b[i], k))); skyU.uNf.value = 0; } skyU.uAu.value = 0; skyU.uBa.value.w = 0; skyU.uNo.value = 0; skyU.uTr.value = 0; { const e = sstep(0.55, 1, k); lc(0xaebccc, 0x9a7088, e, skyU.uClA.value); lc(0xffffff, 0xffcfa8, e, skyU.uClB.value); }
  // the coast goes morning -> midday -> sunset
  const A = k < 0.5 ? TIMES[3] : TIMES[0], B = k < 0.5 ? TIMES[0] : TIMES[1]; let t = k < 0.5 ? k * 2 : (k - 0.5) * 2; t = t * t * (3 - 2 * t);
  const L = (x, y) => x + (y - x) * t;
  sunDir.setFromSphericalCoords(1, THREE.MathUtils.degToRad(90 - L(A.elev, B.elev)), THREE.MathUtils.degToRad(L(A.az, B.az)));
  skyU.uSun.value.copy(sunDir); lc(A.skyH, B.skyH, t, skyU.uHz.value); lc(A.skyZ, B.skyZ, t, skyU.uZn.value); lc(A.sun, B.sun, t, skyU.uSunCol.value);
  lc(A.fog, B.fog, t, scene.fog.color); renderer.toneMappingExposure = L(A.exp, B.exp); lc(A.sun, B.sun, t, sun.color); sun.intensity = L(A.si, B.si);
  waterU.uSun.value.copy(sunDir); waterU.uHz.value.set(...A.hz.map((v, i) => L(v, B.hz[i]))); waterU.uZn.value.set(...A.zn.map((v, i) => L(v, B.zn[i]))); waterU.uSunCol.value.copy(sun.color);
  scene.fog.density = 0.0008; romaNight(0); hemi.intensity = 0.5; scene.environmentIntensity = 1; hemi.color.copy(HEMI0); hemi.groundColor.copy(HEMI1); starMat.opacity = 0; stars.visible = false; for (const m of farMats) { m.uniforms.uHaze.value.copy(scene.fog.color); m.uniforms.uLit.value.copy(sun.color).multiplyScalar(Math.min(1.5, 0.35 + sun.intensity * 0.34)); }
  if (Math.abs(k - envK) > 0.06 || envK < 0 || envRoma !== false) { const nuovo = envK < 0 || envRoma !== false; envK = k; envRoma = false; envUpdate(false); rifletti(null, nuovo); }
}
const HEMI0 = hemi.color.clone(), HEMI1 = hemi.groundColor.clone();
export const clouds = []; // the old painted clouds: replaced by the ones in the sky shader
for (let i = 0; i < 0; i++) { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: cloudTex, fog: false, depthWrite: false, opacity: 0.92, toneMapped: false })); const a = rnd(0, 6.28), d = rnd(900, 3600), s = rnd(300, 900); m.userData = { x: Math.cos(a) * d, z: Math.sin(a) * d, y: rnd(260, 700) }; m.scale.set(s * 2, s, 1); scene.add(m); clouds.push(m); }

// ---------- layered far mountains: three rings of ridges that fade into the haze (aerial perspective, follows the time of day) ----------
// woods, meadows and bare rock painted on the ridges by noise, then more and more air in front of them
const farMats = []; const farMat = li => { const m = new THREE.ShaderMaterial({ side: THREE.DoubleSide, fog: false, uniforms: { uHaze: { value: C(0xc4dcec) }, uLit: { value: C(0xffffff) }, uK: { value: [0.42, 0.66, 0.82][li] }, uGr: { value: grana } }, vertexShader: 'varying vec3 vP; void main(){ vP=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform sampler2D uGr; uniform vec3 uHaze,uLit; uniform float uK; varying vec3 vP; void main(){ float a=atan(vP.z,vP.x)*${(l => l.toFixed(1))([760, 1150, 1650][li])}; vec2 p=vec2(a,vP.y); float sl=texture2D(uGr,vec2(a*.0021+vP.y*.0016,vP.y*.0009)).r, s2=texture2D(uGr,vec2(a*.0068-vP.y*.004,vP.y*.0035)).g, f=texture2D(uGr,p*.021).r, t=texture2D(uGr,p*.06).a;
    float wood=smoothstep(.42,.56,s2*.6+f*.4), lit=.45+1.15*smoothstep(.3,.72,sl*.65+s2*.35); vec3 c=mix(vec3(.23,.25,.10),vec3(.055,.095,.045)*(.6+.9*t),wood); c=mix(c,vec3(.30,.27,.23)*(.7+.6*f),smoothstep(${[95, 150, 210][li]}.,${[170, 250, 330][li]}.,vP.y+90.*(s2-.5))); c*=lit*uLit; float h=uK+(1.-uK)*.75*smoothstep(${[70, 110, 150][li]}.,-10.,vP.y); gl_FragColor=vec4(mix(c,uHaze,clamp(h,0.,1.)),1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}` }); farMats.push(m); return m; };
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
    const m = new THREE.Mesh(g, farMat(li)); m.frustumCulled = false; m.renderOrder = -1 - li; farHills.add(m);
  });
  scene.add(farHills);
}
// stars for the Roman evening (they ride along with the far hills, i.e. with the camera)
const starMat = new THREE.PointsMaterial({ color: 0xfff6e0, size: 2.2, sizeAttenuation: false, transparent: true, opacity: 0, fog: false, depthWrite: false, toneMapped: false });
const stars = (() => { const p = []; for (let i = 0; i < 900; i++) { const a = rnd(0, 6.283), e = Math.asin(rnd(0.12, 1)), R = 1500; p.push(Math.cos(a) * Math.cos(e) * R, Math.sin(e) * R, Math.sin(a) * Math.cos(e) * R); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); const m = new THREE.Points(g, starMat); m.frustumCulled = false; m.visible = false; m.renderOrder = -3; /* behind everything, the far mountains too */ farHills.add(m); return m; })();

// ---------- switching between the island coast and Rome ----------
export let floorY = -5; horizon.visible = false; farHills.add(horizon); scene.add(ahead);
// the mountain between the legs of the course (snow, desert): one mesh under the detailed ground of the chunks, always there
let monteM = null, monteDi = null;
function montagna() { const M = monte(); if (M === monteDi) return; monteDi = M; if (monteM) { scene.remove(monteM); monteM.geometry.dispose(); monteM = null; } if (!M) return;
  const cell = THEME === 'deserto' ? 26 : 40, nx = Math.floor((M.nx - 1) * CM / cell), nz = Math.floor((M.nz - 1) * CM / cell), p = [], c = [], w = [], ix = [], D = (x, z) => M.D[Math.round((z - M.z0) / CM) * M.nx + Math.round((x - M.x0) / CM)] ?? 1e3, K = balziFra(0, 5400).filter(z => z.tipo === 'ghiaccio').flatMap(z => Array.from({ length: Math.ceil((z.b - z.a) / 16) + 1 }, (_, i) => { const p = worldAt(Math.min(z.b, z.a + i * 16), 0); return [p.x, p.z]; })), buca = (x, z) => { let m = 1e9; for (const [a, b] of K) m = Math.min(m, (a - x) ** 2 + (b - z) ** 2); return 30 * sstep(105, 55, Math.sqrt(m)); }, Y = (x, z) => monteY(x, z) - 9 * sstep(190, 110, D(x, z)) - 0.6 - buca(x, z); // it stays below the floor of the crevasse
  for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++) { const x = M.x0 + i * cell, z = M.z0 + j * cell, y = Y(x, z), n = vnoise(x * 0.02, z * 0.02), e = cell * 0.5, sl = Math.hypot(Y(x + e, z) - Y(x - e, z), Y(x, z + e) - Y(x, z - e)) / (2 * e); p.push(x, y, z);
    if (THEME === 'neve') { const k = sstep(0.42, 0.8, sl + n * 0.25); w.push(0, 1 - k, k, 0); c.push(lerp(0.98, 0.62, k), lerp(1.08, 0.66, k), lerp(1.36, 0.78, k)); }
    else { const k = sstep(0.22, 0.5, sl + n * 0.1), b = k * (0.5 + 0.5 * Math.sin(y * 1.1 + n)), q = 0.8 + n * 0.1; w.push(0, 1 - k, k, 0); c.push(q * lerp(0.95, 1.15 + 0.2 * b, k), q * lerp(0.56, 0.56 + 0.16 * b, k), q * lerp(0.36, 0.36 + 0.1 * b, k)); } }
  const W = nx + 1; for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const a = j * W + i; if (D(M.x0 + (i + 0.5) * cell, M.z0 + (j + 0.5) * cell) < 660) ix.push(a, a + W, a + 1, a + 1, a + W, a + W + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.setAttribute('tw', new THREE.Float32BufferAttribute(w, 4)); g.setIndex(ix); g.computeVertexNormals(); monteM = new THREE.Mesh(g, terrainMat); monteM.receiveShadow = false; scene.add(monteM); }
export function applyTheme(t, strada = false) { // strada: the Gran Tour goes from one landscape into the next while one drives: the light goes on from where it is
  montagna(); sky.visible = floor.visible = stars.visible = true; // whoever comes out of the villa (or of the volcano) finds the sky again: Rome and the coast do not switch it on by themselves
  const roma = t === 'roma', st = t !== 'roma' && t !== 'coast'; waterU.uAl.value = 1; water.visible = !roma && (!st || hasSea()); aheadFor(t); waterU.uPkH.value = t === 'vulcano' ? 430 : 0; uCau.value = t === 'isola' || t === 'costa' ? 1 : 0; waterU.uBu.value = t === 'costa' && !GIRO ? 1 : 0; waterU.uAmp.value = t === 'isola' ? 0.34 : t === 'costa' ? 0.6 : 1; waterU.uSh.value.set(SHAL[t] || SHAL.coast); if (!st) { waterU.uTeal.value.set(SEA.coast[0]); waterU.uDeep.value.set(SEA.coast[1]); } if (!strada) envK = -1; uPav.value = roma ? 1 : 0; uPra.value = t === 'faro' && !GIRO ? 1 : 0; horizonFor(t); horizon.visible = st;
  terrainMat.emissive.setRGB(0, 0, 0); floor.material.color.set(roma ? 0xb9c07c : 0x0b3352); floor.position.y = floorY = roma ? 19.4 : t === 'citta' ? -3 : st && !hasSea() ? 1.2 : -5;
  for (const m of farHills.children) if (m !== horizon && m !== stars) m.visible = !st;
}
