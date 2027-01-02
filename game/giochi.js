// The volleyball under the hang gliders, with eggs, on the sea off the Costa (pallavolo.js). Here are the place, the models, the board with the eggs that are left, the count, the end.
// (The battle of the eggs has its own town now: arena.js)
import * as THREE from 'three';
import { worldAt, clamp } from './core.js';
import { loadModel } from './modelli.js';
import { Pallavolo } from './pallavolo.js';
import { Vassoio } from './vassoio.js';
import { formeLoad } from './vassoio_forme.js';
import { Fuga, fugaPronta } from './fuga.js';

const D = {}, MODELLI = { 201: ['fritto_a', 'fritto_b', 'fritto_c', 'rete', 'tappeto', 'isola', 'sedia', 'arbitro'] }, ALTRI = { 201: ['deltaplano_petali'] };
export const giocoLoad = n => n === 203 ? formeLoad() : n === 208 ? fugaPronta() : Promise.all([...(MODELLI[n] || []).map(id => D[id] || loadModel('gio_' + id).then(d => { D[id] = d; })), ...(ALTRI[n] || []).map(id => D[id] || loadModel(id).then(d => { D[id] = d; }))]);
export const DOVE = { s: 2100, u: 215, verso: 2160 }; // off the beach, with the hill of the balloons in front

const css = `body.gio #hud,body.gio #speedFx,body.gio #manTip{display:none!important}#gio{position:fixed;inset:0;z-index:30;pointer-events:none;font-family:Nunito,system-ui,sans-serif;color:#fffaf1;display:none;user-select:none;-webkit-user-select:none}#gio.on{display:block}
#gio .alto{position:absolute;top:calc(10px + env(safe-area-inset-top));left:10px;right:10px;display:flex;justify-content:space-between;align-items:flex-start;gap:8px}
#gio .riq{background:rgba(24,16,40,.46);border-radius:14px;padding:7px 11px 9px;min-width:104px;backdrop-filter:blur(3px)}#gio .riq b{display:block;font-size:14px;font-weight:800;line-height:1.2;margin-bottom:5px}
#gio .uu{display:grid;grid-template-columns:repeat(5,14px);gap:4px 5px}#gio .uu i{width:13px;height:17px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:radial-gradient(circle at 36% 30%,#fff 0,#fff3dc 38%,#dcbf93 100%);transition:transform .25s}
#gio .uu i.r{height:13px;margin-top:4px;border-radius:52% 48% 56% 44%/50% 58% 42% 50%;background:radial-gradient(circle at 50% 46%,#ffb21a 0 30%,rgba(255,250,236,.92) 34% 100%);transform:scale(1.12)}
#gio .tempo{font-size:26px;font-weight:900;text-align:center;min-width:66px}#gio .punti{font-size:30px;font-weight:900;line-height:1;margin:0}
#gio .esci{pointer-events:auto;border:0;background:rgba(24,16,40,.46);color:#fffaf1;width:40px;height:40px;border-radius:50%;font:800 17px Nunito,sans-serif;cursor:pointer}
#gio .dico{position:absolute;left:0;right:0;top:25%;text-align:center;font-size:34px;font-weight:900;text-shadow:0 2px 10px rgba(20,10,30,.55);opacity:0;transition:opacity .15s}#gio .conta{position:absolute;left:0;right:0;top:32%;text-align:center;font-size:120px;font-weight:900;text-shadow:0 5px 22px rgba(20,10,30,.5)}
#gio .aiuto{position:absolute;left:24px;right:24px;bottom:calc(78px + env(safe-area-inset-bottom));text-align:center;font-size:17px;font-weight:700;text-shadow:0 1px 8px rgba(20,10,30,.7);transition:opacity .5s}
#gio canvas{position:absolute;top:calc(112px + env(safe-area-inset-top));right:10px;width:112px;height:112px}#gio .lancia{pointer-events:auto;position:absolute;right:18px;bottom:calc(26px + env(safe-area-inset-bottom));width:92px;height:92px;border-radius:50%;border:3px solid rgba(255,250,241,.85);background:rgba(24,16,40,.42);color:#fffaf1;font:800 14px Nunito,sans-serif;touch-action:none}#gio .lancia i{display:block;margin:0 auto 4px;width:26px;height:34px;border-radius:50%/60% 60% 40% 40%;background:radial-gradient(circle at 36% 30%,#fff 0,#fff3dc 40%,#dcbf93 100%)}#gio .lancia.no{opacity:.45}
#gio .fine{pointer-events:auto;position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:min(330px,86vw);background:rgba(24,16,40,.74);border-radius:22px;padding:24px 20px 20px;text-align:center;backdrop-filter:blur(6px)}#gio .fine h2{margin:0 0 6px;font-size:30px;font-weight:900;color:#ffc23d}#gio .fine p{margin:0 0 16px;font-size:16px;font-weight:700;line-height:1.35}#gio .fine button{display:block;width:100%;height:52px;margin-top:10px;border:0;border-radius:14px;font:800 18px Nunito,sans-serif;background:#ffc23d;color:#2b1a3d;cursor:pointer}#gio .fine button+button{background:rgba(255,250,241,.16);color:#fffaf1}`;
let el = null; export const testo = (q, t) => { const e = el.querySelector(q); if (e && e.textContent !== t) e.textContent = t; };
export const quadro = html => { if (!el) { const s = document.createElement('style'); s.textContent = css; document.head.append(s); el = document.createElement('div'); el.id = 'gio'; document.body.append(el); } el.innerHTML = html + '<div class="dico"></div><div class="conta"></div>'; el.classList.add('on'); document.body.classList.add('gio'); return el; };
let dicoT = 0; export const dico = (t, c = '#fffaf1', ms = 900) => { const e = el.querySelector('.dico'); e.textContent = t; e.style.color = c; e.style.opacity = 1; clearTimeout(dicoT); dicoT = setTimeout(() => { e.style.opacity = 0; }, ms); };
export const chiudi = () => { document.body.classList.remove('gio'); if (el) { el.classList.remove('on'); el.innerHTML = ''; } };

// C: what the game lends us (scene, camera, car, glider, bots, sounds…)
export function giocoVia(n, C) { if (n === 203 || n === 208) { const G = new THREE.Group(), p = worldAt(DOVE.s, 0); G.position.set(p.x, 40, p.z); C.scene.add(G); G.updateMatrixWorld(true); const g = n === 208 ? new Fuga(G, D, C) : new Vassoio(G, D, C); g.n = n; g.G = G; return g; } /* (the silver tray and the sea of ice: worlds of their own, courses «sala» and «artico») */ const p = worldAt(DOVE.s, DOVE.u), q = worldAt(DOVE.verso, 0), G = new THREE.Group(); G.position.set(p.x, 0, p.z); G.rotation.y = Math.atan2(p.x - q.x, p.z - q.z); C.scene.add(G); G.updateMatrixWorld(true); // in here -z looks at the coast
  const g = new Pallavolo(G, D, C); g.n = n; g.G = G; g.conta = 3.99; g.detto = 4; return g; }
// the count, the frame, the light that follows
export function giocoTick(g, dt, C) { if (g.conta > 0) { g.conta -= dt; const k = Math.ceil(g.conta - 0.99); if (k !== g.detto) { g.detto = k; testo('.conta', k > 0 ? String(k) : k === 0 ? 'Via!' : ''); C.beep(k > 0 ? 520 : 1040, k > 0 ? 520 : 1040, k > 0 ? 0.14 : 0.4, 0.09, 'triangle'); } if (g.conta <= 0) testo('.conta', ''); }
  g.via = g.conta < 1 && !g.finito; g.tick(dt); }
export function fine(g, C, titolo, riga, piume) { g.finito = true; C.premio(piume); const d = document.createElement('div'); d.className = 'fine'; d.innerHTML = `<h2>${titolo}</h2><p>${riga}<br>+${piume} piume</p><button>Rivincita</button><button>Menu</button>`; const [a, b] = d.querySelectorAll('button'); a.onclick = () => C.esci(true); b.onclick = () => C.esci(false); setTimeout(() => { if (el.classList.contains('on') && g.finito) el.append(d); }, 1300); }
export const giocoFine = (g, C) => { g.chiudi(); C.scene.remove(g.G); chiudi(); };
