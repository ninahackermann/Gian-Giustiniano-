// Animated home screen: the sun rises out of the sea, crosses the sky and sets back into it,
// behind karst islands and palms, while little cockatiels fly past.
const cv = document.getElementById('homeBg'), g = cv.getContext('2d'), start = document.getElementById('start');
let W = 0, H = 0;
function size() { const d = Math.min(devicePixelRatio || 1, 2); W = cv.clientWidth; H = cv.clientHeight; cv.width = W * d; cv.height = H * d; g.setTransform(d, 0, 0, d, 0, 0); }
addEventListener('resize', size); size();

let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const lerp = (a, b, t) => a + (b - a) * t, sst = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const hex = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
const mix = (a, b, t, al = 1) => { const A = hex(a), B = hex(b); return `rgba(${A.map((v, i) => Math.round(lerp(v, B[i], t))).join(',')},${al})`; };

const islands = [[0.08, 0.13, 0.17], [0.24, 0.06, 0.1], [0.66, 0.16, 0.2], [0.86, 0.07, 0.12], [0.95, 0.05, 0.07]].map(([x, w, h]) => {
  const pts = []; const n = 14; for (let i = 0; i <= n; i++) { const t = i / n; pts.push([t, Math.pow(Math.sin(Math.PI * t), 0.35) * (0.75 + 0.25 * rnd())]); } return { x, w, h, pts };
});
const clouds = Array.from({ length: 5 }, () => ({ x: rnd(), y: 0.08 + rnd() * 0.25, s: 0.6 + rnd() * 0.8, v: 0.004 + rnd() * 0.006 }));
const birds = Array.from({ length: 7 }, (_, i) => ({ x: rnd(), y: 0.12 + rnd() * 0.4, s: 0.7 + rnd() * 0.6, v: 0.035 + rnd() * 0.04, ph: rnd() * 6, lut: i % 3 === 0, dir: i % 4 === 0 ? -1 : 1 }));

function cockatiel(x, y, s, t, lut, dir) {
  g.save(); g.translate(x, y); g.scale(s * dir, s);
  const flap = Math.sin(t * 13) ;
  g.fillStyle = lut ? '#f4ecd2' : '#8f9095';
  g.beginPath(); g.moveTo(-2, -1); g.lineTo(-14, -2 - flap * 13); g.lineTo(-4, 3); g.fill(); // far wing
  g.beginPath(); g.ellipse(0, 0, 11, 5, -0.08, 0, 7); g.fill(); // body
  g.beginPath(); g.moveTo(-9, 0); g.lineTo(-24, 3); g.lineTo(-22, -1); g.fill(); // tail
  g.fillStyle = lut ? '#fff6dc' : '#a9aaaf'; g.beginPath(); g.moveTo(1, -1); g.lineTo(-8, -3 - flap * 16); g.lineTo(-2, 4); g.fill(); // near wing
  g.fillStyle = '#fff'; g.beginPath(); g.moveTo(-1, 0); g.lineTo(-6, -1 - flap * 9); g.lineTo(-3, 2); g.fill();
  g.fillStyle = '#f5d94e'; g.beginPath(); g.arc(10, -3, 4.4, 0, 7); g.fill(); // head
  g.strokeStyle = '#f5d94e'; g.lineWidth = 1.8; g.lineCap = 'round'; g.beginPath(); g.moveTo(10, -6); g.quadraticCurveTo(9, -13, 5, -14); g.stroke(); g.beginPath(); g.moveTo(11, -6); g.quadraticCurveTo(11, -12, 8, -14); g.stroke();
  g.fillStyle = '#f07a2a'; g.beginPath(); g.arc(11, -2, 1.7, 0, 7); g.fill();
  g.fillStyle = '#111'; g.beginPath(); g.arc(12, -4, 0.9, 0, 7); g.fill();
  g.fillStyle = '#c9b8a8'; g.beginPath(); g.moveTo(14, -3); g.lineTo(16.5, -1.5); g.lineTo(14, -0.5); g.fill();
  g.restore();
}
function palm(bx, by, h, lean, t, dark, flip) {
  g.save(); g.translate(bx, by); g.scale(flip, 1);
  const tx = lean * h, ty = -h;
  g.strokeStyle = dark ? '#3a2a20' : '#8a6a44'; g.lineCap = 'round';
  for (let i = 0; i < 12; i++) { const a = i / 12, b = (i + 1) / 12; g.lineWidth = lerp(h * 0.07, h * 0.04, a); g.beginPath(); g.moveTo(tx * a * a, ty * a); g.lineTo(tx * b * b, ty * b); g.stroke(); }
  const sway = Math.sin(t * 0.9) * 0.06;
  for (let k = 0; k < 9; k++) {
    const ang = -Math.PI / 2 + (k - 4) * 0.42 + sway + (k % 2) * 0.1, L = h * (0.42 + 0.12 * Math.sin(k * 2.3));
    const ex = tx + Math.cos(ang) * L, ey = ty + Math.sin(ang) * L * 0.55 + L * 0.35;
    g.strokeStyle = dark ? '#1f3a2a' : (k % 2 ? '#2f8a3e' : '#3fa14a'); g.lineWidth = h * 0.028;
    g.beginPath(); g.moveTo(tx, ty); g.quadraticCurveTo(tx + Math.cos(ang) * L * 0.6, ty + Math.sin(ang) * L * 0.6 - L * 0.12, ex, ey); g.stroke();
    g.lineWidth = h * 0.012;
    for (let j = 1; j < 9; j++) { const u = j / 9; const px = lerp(tx, ex, u), py = lerp(ty, ey, u) - Math.sin(Math.PI * u) * L * 0.14; g.beginPath(); g.moveTo(px, py); g.lineTo(px + Math.cos(ang + 1.2) * L * 0.18 * (1 - u * 0.5), py + L * 0.16); g.stroke(); g.beginPath(); g.moveTo(px, py); g.lineTo(px + Math.cos(ang - 1.2) * L * 0.18 * (1 - u * 0.5), py + L * 0.16); g.stroke(); }
  }
  g.fillStyle = dark ? '#2a1e16' : '#6b4a2a'; for (let c = 0; c < 3; c++) { g.beginPath(); g.arc(tx + (c - 1) * h * 0.03, ty + h * 0.03, h * 0.025, 0, 7); g.fill(); }
  g.restore();
}

function frame(ms) {
  requestAnimationFrame(frame);
  if (start.classList.contains('hide') || !W) return;
  const t = ms / 1000, p = (t / 40 + 0.08) % 1;
  const el = Math.sin(Math.PI * p) * 1.12 - 0.12; // sun elevation: below 0 it has sunk into the sea
  const day = sst(-0.05, 0.55, el), dusk = 1 - sst(0, 0.35, Math.abs(el));
  const hz = H * 0.56, beach = H * 0.84;
  // sky
  let gr = g.createLinearGradient(0, 0, 0, hz);
  gr.addColorStop(0, mix('#26235e', '#1689cf', day)); gr.addColorStop(0.6, mix('#b2507a', '#66c3ec', day)); gr.addColorStop(1, mix('#ff9a4a', '#c9eef8', day));
  g.fillStyle = gr; g.fillRect(0, 0, W, hz + 1);
  if (day < 0.5) { g.fillStyle = `rgba(255,255,255,${(0.5 - day) * 1.4})`; for (let i = 0; i < 60; i++) { const sx = (i * 97.3) % W, sy = (i * 53.7) % (hz * 0.7); g.fillRect(sx, sy, 1.5, 1.5); } }
  const sx = W * (0.12 + 0.76 * p), sy = hz - el * hz * 0.78, sr = Math.max(26, Math.min(W, H) * 0.06);
  const sunCol = mix('#ff5a24', '#fff4c8', sst(0, 0.6, el));
  g.save(); g.beginPath(); g.rect(0, 0, W, hz); g.clip();
  gr = g.createRadialGradient(sx, sy, 0, sx, sy, sr * 6); gr.addColorStop(0, mix('#ffb060', '#fff8e0', day, 0.55)); gr.addColorStop(1, 'rgba(255,170,90,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, hz);
  g.fillStyle = sunCol; g.beginPath(); g.arc(sx, sy, sr, 0, 7); g.fill();
  g.restore();
  // clouds
  for (const c of clouds) {
    c.x = (c.x + c.v / 60) % 1.3; const cx = c.x * W * 1.1 - W * 0.15, cy = c.y * H, s = c.s * Math.min(W, 700) * 0.09;
    g.fillStyle = mix('#ffb58a', '#ffffff', day, 0.85);
    for (const [ox, oy, r] of [[0, 0, 1], [0.9, 0.15, 0.75], [-0.9, 0.2, 0.7], [0.4, -0.35, 0.7], [-0.4, -0.25, 0.6]]) { g.beginPath(); g.arc(cx + ox * s, cy + oy * s, r * s, 0, 7); g.fill(); }
  }
  // sea
  gr = g.createLinearGradient(0, hz, 0, beach);
  gr.addColorStop(0, mix('#b86a7a', '#2bb8d4', day)); gr.addColorStop(0.5, mix('#7a4a6a', '#1fa6c0', day)); gr.addColorStop(1, mix('#3f7f8f', '#47d6cf', day));
  g.fillStyle = gr; g.fillRect(0, hz, W, beach - hz);
  // islands sitting on the horizon, with a faint reflection
  for (const is of islands) {
    const x0 = is.x * W - is.w * W / 2, ww = is.w * W, hh = is.h * H;
    for (const refl of [1, -0.35]) {
      g.fillStyle = refl > 0 ? mix('#2a2440', '#2f6a4a', day) : mix('#2a2440', '#2f6a4a', day, 0.25);
      g.beginPath(); g.moveTo(x0, hz); for (const [u, v] of is.pts) g.lineTo(x0 + u * ww, hz - v * hh * refl); g.closePath(); g.fill();
    }
    if (day > 0.3) { g.fillStyle = `rgba(80,150,70,${(day - 0.3) * 0.8})`; for (let k = 0; k < 6; k++) { const u = 0.2 + k * 0.12; g.beginPath(); g.arc(x0 + u * ww, hz - is.pts[Math.round(u * 14)][1] * hh + 4, ww * 0.06, 0, 7); g.fill(); } }
  }
  // glittering water and the sun's path on it
  for (let i = 0; i < 46; i++) {
    const k = i / 46, y = hz + Math.pow(k, 1.6) * (beach - hz), wv = 2 + k * 26;
    const off = (t * (8 + k * 20) + i * 37) % (W + 60) - 30;
    g.fillStyle = `rgba(255,255,255,${0.12 + 0.18 * day})`; g.fillRect((off * 1.7 + i * 91) % W, y, wv, 1 + k * 1.5); g.fillRect((W - off + i * 53) % W, y, wv * 0.7, 1 + k);
    if (el > -0.08) { const w = (sr * 0.9 + k * sr * 2.6) * (0.6 + 0.4 * Math.sin(t * 3 + i * 1.7)); g.fillStyle = mix('#ff7a3a', '#fff6d0', day, 0.55 * (1 - k * 0.6)); g.fillRect(sx - w / 2 + Math.sin(t * 2 + i) * 4, y, w, 1.5 + k * 3); }
  }
  // beach with foam
  gr = g.createLinearGradient(0, beach, 0, H); gr.addColorStop(0, mix('#d9b48e', '#f6e8c8', day)); gr.addColorStop(1, mix('#b08868', '#ecd6a8', day)); g.fillStyle = gr;
  g.beginPath(); g.moveTo(0, H); for (let x = 0; x <= W; x += 8) g.lineTo(x, beach + Math.sin(x * 0.02 + t * 1.3) * 4); g.lineTo(W, H); g.fill();
  g.strokeStyle = `rgba(255,255,255,${0.55 + 0.25 * Math.sin(t * 1.6)})`; g.lineWidth = 3; g.beginPath(); for (let x = 0; x <= W; x += 8) { const y = beach - 2 + Math.sin(x * 0.02 + t * 1.3) * 4 - Math.max(0, Math.sin(t * 0.8)) * 4; x ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke();
  // palms framing the scene
  const ph = Math.min(H * 0.55, W * 0.6), dark = day < 0.35;
  palm(W * 0.04, H + 10, ph, 0.18, t, dark, 1); palm(W * 0.13, H + 30, ph * 0.72, 0.08, t + 2, dark, 1);
  palm(W * 0.97, H + 10, ph * 0.9, 0.2, t + 1, dark, -1);
  // dusk tint
  if (dusk > 0) { g.fillStyle = `rgba(255,120,60,${dusk * 0.12})`; g.fillRect(0, 0, W, H); }
  // cockatiels
  for (const b of birds) {
    b.x += b.v / 60 * b.dir; if (b.x > 1.15) b.x = -0.15; if (b.x < -0.15) b.x = 1.15;
    cockatiel(b.x * W, b.y * H + Math.sin(t * 1.4 + b.ph) * 14, b.s * Math.min(1.3, Math.max(0.8, W / 700)), t + b.ph, b.lut, b.dir);
  }
}
requestAnimationFrame(frame);

// two-step menu: title → game modes
const show = s => { start.dataset.screen = s; };
document.getElementById('toModes').onclick = () => show('drive');
document.getElementById('back2').onclick = () => show('title');
document.getElementById('back').onclick = () => show('drive');
for (const b of document.querySelectorAll('#drive button')) b.onclick = () => { localStorage.setItem('pulli_drive', b.dataset.drive); document.getElementById('driveLbl').textContent = (b.dataset.drive === 'manual' ? 'Guida manuale' : 'Guida automatica') + ' · quanto è lontano il nido?'; show('modes'); };
