// The curtain between one race and the next of the same course: the picture closes in the shape of an egg, the egg rocks while the course is laid again, then it opens on the starting line.
// No words, no menu. It is only a sheet of canvas above everything, thrown away as soon as it is open again.
const FONDO = '#1d1130', PANNA = '#fff4dc', ORO = '#ffc23d', CX = 0.5, CY = 0.56, R0 = 34; // R0: half the width of the small egg, in points of the screen
let tela = null, uovo = null, n = 0, aperto = 1;
const CSS = `#sipario{position:fixed;inset:0;z-index:40;width:100%;height:100%;touch-action:none}
#sipUovo{position:fixed;z-index:41;left:${CX * 100}%;top:${CY * 100}%;width:${R0 * 2}px;height:${(R0 * 2.62).toFixed(1)}px;margin:${(-R0 * 1.4).toFixed(1)}px 0 0 ${-R0}px;transform-origin:50% 88%;animation:sipDondola .9s ease-in-out infinite;pointer-events:none}
#sipUovo svg{display:block;width:100%;height:100%;overflow:visible}
@keyframes sipDondola{0%,100%{transform:rotate(-9deg)}50%{transform:rotate(9deg)}}
#sipDice{position:fixed;z-index:41;left:0;right:0;top:calc(${CY * 100}% + ${R0 * 1.9}px);text-align:center;font:800 17px Nunito,sans-serif;color:${PANNA};pointer-events:none}
@media (prefers-reduced-motion:reduce){#sipUovo{animation-duration:2.4s}}
body.sipario #start,body.sipario #result{visibility:hidden}`;
// half the width of the egg at each height: a is the angle from the tip
const profilo = (c, x, y, r) => { c.beginPath(); for (let i = 0; i <= 72; i++) { const a = i / 72 * Math.PI * 2, px = x + Math.sin(a) * r * (1 - 0.13 * Math.cos(a)), py = y - Math.cos(a) * r * 1.3; i ? c.lineTo(px, py) : c.moveTo(px, py); } c.closePath(); };
const guscio = () => { let d = ''; for (let i = 0; i <= 48; i++) { const a = i / 48 * Math.PI * 2; d += (i ? 'L' : 'M') + (50 + Math.sin(a) * 50 * (1 - 0.13 * Math.cos(a))).toFixed(1) + ' ' + (65 - Math.cos(a) * 65).toFixed(1); } let p = ''; for (const [x, y, r, o] of [[32, 40, 3.2, .5], [61, 27, 2.3, .42], [70, 58, 3.8, .5], [42, 74, 2.6, .4], [57, 96, 3.3, .45], [27, 88, 2.4, .4], [76, 84, 2.1, .4], [47, 18, 1.9, .35], [22, 62, 1.8, .35], [58, 45, 1.7, .3], [40, 112, 2.2, .35]]) p += `<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${r * 1.25}" fill="#c9862f" opacity="${o}"/>`;
  return `<svg viewBox="0 0 100 131" aria-hidden="true"><defs><radialGradient id="sipG" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#fffdf5"/><stop offset=".55" stop-color="${PANNA}"/><stop offset="1" stop-color="#e3b983"/></radialGradient></defs><path d="${d}Z" fill="url(#sipG)" stroke="${ORO}" stroke-width="3"/>${p}</svg>`; };
function disegna(k) { // k 0: closed on the small egg, 1: wide open
  const W = tela.width, H = tela.height, c = tela.getContext('2d'), p = W / innerWidth, M = Math.hypot(Math.max(CX, 1 - CX) * W, Math.max(CY, 1 - CY) * H) * 1.12, r = R0 * p + (M - R0 * p) * k * k * (1.6 - 0.6 * k);
  c.globalCompositeOperation = 'source-over'; c.clearRect(0, 0, W, H); c.fillStyle = FONDO; c.fillRect(0, 0, W, H); c.globalCompositeOperation = 'destination-out'; profilo(c, W * CX, H * CY, r); c.fill();
  c.globalCompositeOperation = 'source-over'; c.lineWidth = 5 * p; c.strokeStyle = ORO; profilo(c, W * CX, H * CY, r + 2 * p); c.stroke(); }
const corri = (da, a, ms) => new Promise(ok => { const mio = ++n, t0 = performance.now(); const passo = t => { if (mio !== n || !tela) { ok(); return; } const q = Math.min(1, Math.max(0, (t - t0) / ms)), e = a < da ? 1 - (1 - q) ** 2 : q * q * (3 - 2 * q); aperto = da + (a - da) * e; disegna(aperto); if (q < 1) requestAnimationFrame(passo); else ok(); }; requestAnimationFrame(passo); });
// closes the picture (the promise is kept once the whole of it is covered)
export async function sipChiudi() {
  if (!document.getElementById('sipCss')) { const s = document.createElement('style'); s.id = 'sipCss'; s.textContent = CSS; document.head.appendChild(s); }
  if (!tela) { const p = Math.min(2, devicePixelRatio || 1); tela = document.createElement('canvas'); tela.id = 'sipario'; tela.width = Math.round(innerWidth * p); tela.height = Math.round(innerHeight * p); aperto = 1; disegna(1); for (const e of ['pointerdown', 'touchstart']) tela.addEventListener(e, q => q.stopPropagation(), { passive: true }); /* (a finger on the curtain is nobody's: the game must not believe that it is still down) */ document.body.appendChild(tela); } tela.style.pointerEvents = 'auto';
  await corri(aperto, 0, 300); if (!tela) return; const c = tela.getContext('2d'); c.fillStyle = FONDO; c.fillRect(0, 0, tela.width, tela.height); document.body.classList.add('sipario');
  uovo = document.createElement('div'); uovo.id = 'sipUovo'; uovo.innerHTML = guscio(); document.body.appendChild(uovo);
  await new Promise(ok => requestAnimationFrame(() => requestAnimationFrame(ok))); } // (the egg must be on the screen before the hard work begins)
// a few words under the egg, for when the wait may be long
let dice = null; export function sipDice(t) { if (!uovo) return; if (!dice) { dice = document.createElement('div'); dice.id = 'sipDice'; document.body.appendChild(dice); } if (dice.textContent !== t) dice.textContent = t; }
// opens it again on whatever is behind
export async function sipApri() { if (!tela) return; tela.style.pointerEvents = 'none'; uovo?.remove(); uovo = null; dice?.remove(); dice = null; await corri(0, 1, 460); if (tela) { tela.remove(); tela.width = tela.height = 0; tela = null; } setTimeout(() => { if (!tela) document.body.classList.remove('sipario'); }, 700); }
export const sipChiuso = () => !!uovo;
