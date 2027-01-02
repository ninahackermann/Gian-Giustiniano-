// The camera of the menus: it frames what one is looking at (who is trying on a costume, the kart, the glider, the course)
// inside the part of the screen that the panels leave free, whatever the shape of the screen.
import * as THREE from 'three';
const c = new THREE.Vector3(), p = new THREE.Vector3(), S = { x: 0, y: 0, z: 0, d: 0, a: 0, e: 0, ox: 0, oy: 0, su: false, sc: '' };
const TAN = f => Math.tan(f * Math.PI / 360);
let L = [0, 0, 1, 1], quando = -1e9, chi = '';
// whoever gets a new look swells for a moment and settles
const figure = []; function balzo(K, sc) { for (const q of [K.driver, K.passenger]) { if (!figure.includes(q)) figure.push(q); const m = q.model; if (m !== q.visto) { if (q.visto && m && sc === 'garage') q.balzo = K.T; q.visto = m; } if (q.balzo === undefined) continue; const t = K.T - q.balzo; q.P.scale.setScalar(t < 0.7 && t >= 0 ? 1 - 0.13 * Math.exp(-8 * t) * Math.cos(13 * t) : 1); if (t >= 0.7 || t < 0) delete q.balzo; } }
// the free rectangle in pixels: [left, top, right, bottom]
function libero(sc) {
  const W = innerWidth, H = innerHeight, largo = W >= H, q = s => { const e = document.querySelector(s); return e ? e.getBoundingClientRect() : null; };
  const testa = q('#mTop'), top = testa ? testa.bottom : 50;
  if (sc === 'title') { const l = q('#logo'), b = q('#homeBtns'); if (!l || !b) return [0, top, W, H]; return largo ? [Math.max(l.right, b.right), 0, W, H] : [0, l.bottom, W, b.top]; } // the same turning point as the page (min-aspect-ratio: 1/1), or on an upright tablet the kart ends in a corner
  const P = [...document.querySelectorAll('#card .pan')].map(e => e.getBoundingClientRect()).find(r => r.width > 0); if (!P || !P.width) return [0, top, W, H];
  const n = sc === 'garage' ? q('#gNome b') : sc === 'modes' ? q('#routeInfo b') : null, su = n && n.height; // the name of the thing stays free, the caption of a course may lie on the road
  if (largo) return [0, top, P.left, su ? n.top - 4 : H];
  return [0, top, W, Math.max(top + 60, sc === 'modes' ? P.top - 66 : su ? n.top - 4 : P.top)];
}
const giro = (a, b) => { let d = (b - a) % (Math.PI * 2); if (d > Math.PI) d -= Math.PI * 2; if (d < -Math.PI) d += Math.PI * 2; return d; };
export function vetrina(camera, camPos, camLook, sc, tab, K) {
  const { T, dt, h } = K, now = performance.now(), nome = sc + tab + innerWidth + 'x' + innerHeight; if (nome !== chi || now - quando > 350) { chi = nome; quando = now; L = libero(sc); }
  balzo(K, sc); const W = innerWidth, H = innerHeight, fw = Math.max(80, L[2] - L[0]) / H, fh = Math.max(60, L[3] - L[1]) / H; // the free space, in heights of the screen
  let w, a, e = 0.12, k = 0.94, alto, fov = 36; const testa = q => q.head.getWorldPosition(c);
  if (sc === 'garage' && (tab === 'cos' || tab === 'hair')) { testa(K.passenger); c.y -= 0.34; w = 0.62; alto = 0.86; a = h - 0.42 + Math.sin(T * 0.4) * 0.45; e = 0.24; }
  else if (sc === 'garage' && (tab === 'cosm' || tab === 'hairm')) { testa(K.driver); c.y -= 0.36; w = 0.62; alto = 0.86; a = h + 0.52 + Math.sin(T * 0.4) * 0.18; e = 0.38; } // from the side and a little higher: the steering wheel does not cover the drawing on his T-shirt
  else if (sc === 'garage' && tab === 'hat') { testa(K.driver); p.copy(c); testa(K.passenger); c.lerp(p, 0.5); c.y -= 0.12; w = 1.0; alto = 0.72; a = h + Math.sin(T * 0.4) * 0.35; e = 0.1; }
  else if (sc === 'garage' && tab === 'buddy' && K.sidecar.visible) { K.sidecar.getWorldPosition(c); c.y += 0.72; w = 1.15; alto = 1.0; a = h - 0.55 + Math.sin(T * 0.4) * 0.5; e = 0.26; }
  else if (sc === 'garage' && tab === 'glider') { c.copy(K.carW); c.y += 1.75; w = 3.7; alto = 2.5; a = h + 0.6 + T * 0.22; e = 0.2; }
  else if (sc === 'modes') { c.set(K.carW.x + Math.sin(h) * 2, K.carW.y + 1.35, K.carW.z + Math.cos(h) * 2); w = 3; alto = 1.75; a = h + Math.PI + Math.sin(T * 0.12) * 0.16; e = 0.19; k = 1; fov = 64; }
  else if (sc === 'garage') { c.copy(K.carW); c.y += 0.62; w = 2.6; alto = 1.25; a = h + 0.7 + T * 0.28; e = 0.27; }
  else { c.copy(K.carW); c.y += 0.72; if (K.sidecar.visible) { p.setFromMatrixPosition(K.sidecar.matrixWorld); c.x += (p.x - c.x) * 0.3; c.z += (p.z - c.z) * 0.3; } w = 2.75; alto = 1.35; a = h - 0.3 + Math.sin(T * 0.16) * 0.38; e = 0.16; k = 1; }
  const d = Math.max(alto / (fh * TAN(fov) * k), w / (fw * TAN(fov) * k), sc === 'modes' ? 9.5 : 0), ox = W / 2 - (L[0] + L[2]) / 2, oy = H / 2 - (L[1] + L[3]) / 2;
  if (!S.su || S.sc !== sc) { S.su = true; S.sc = sc; S.x = c.x; S.y = c.y; S.z = c.z; S.d = d; S.a = a; S.e = e; S.ox = ox; S.oy = oy; }
  else { const f = 1 - Math.exp(-dt * 5.5); S.x += (c.x - S.x) * f; S.y += (c.y - S.y) * f; S.z += (c.z - S.z) * f; S.d += (d - S.d) * f; S.a += giro(S.a, a) * f; S.e += (e - S.e) * f; S.ox += (ox - S.ox) * f; S.oy += (oy - S.oy) * f; }
  camLook.set(S.x, S.y, S.z); camPos.set(S.x + Math.sin(S.a) * Math.cos(S.e) * S.d, S.y + Math.sin(S.e) * S.d, S.z + Math.cos(S.a) * Math.cos(S.e) * S.d);
  camera.fov = fov; camera.setViewOffset(W, H, Math.round(S.ox), Math.round(S.oy), W, H);
}
// out of the menus: back to the camera of the race
export function vetrinaVia(camera) { if (!S.su) return; S.su = false; for (const q of figure) { q.P.scale.setScalar(1); delete q.balzo; } chi = ''; camera.clearViewOffset(); camera.fov = 60; }
