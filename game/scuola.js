// The first race, guided. One short sentence at a time, only when it is needed, with a finger that shows the gesture.
// Each one goes away as soon as it has been done and never comes back; after the third race nobody says anything any more.
import { isMobile, pathAt } from './core.js';
const KEY = 'pulli_scuola', $ = (t, c) => { const e = document.createElement(t); if (c) e.className = c; return e; };
const css = `#scuola{position:fixed;left:50%;bottom:calc(9% + env(safe-area-inset-bottom));transform:translate(-50%,8px);width:min(330px,88vw);display:flex;flex-direction:column;align-items:center;gap:12px;pointer-events:none;z-index:4;opacity:0;transition:opacity .28s,transform .28s}
#scuola.su{opacity:1;transform:translate(-50%,0)}
#scuola p{margin:0;padding:9px 18px 10px;border-radius:20px;background:rgba(16,22,36,.56);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.26);color:#fff;font:900 18px/1.25 Nunito,sans-serif;text-align:center;white-space:nowrap}
#scuola p b{color:#ffd76a}
#scuola .gesto{position:relative;width:148px;height:58px;display:flex;align-items:center;justify-content:center;gap:8px;transition:opacity .2s}
#scuola .via{position:absolute;left:8px;right:8px;top:50%;height:3px;margin-top:-1.5px;border-radius:2px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.62) 18%,rgba(255,255,255,.62) 82%,transparent)}
#scuola .dito{position:absolute;left:50%;top:50%;width:42px;height:42px;margin:-21px;border-radius:50%;background:radial-gradient(circle at 50% 40%,#fff,rgba(255,255,255,.72) 58%,rgba(255,255,255,.34));box-shadow:0 0 0 7px rgba(255,255,255,.2),0 4px 14px rgba(0,0,0,.4)}
#scuola .gesto kbd{min-width:38px;height:36px;padding:0 10px;box-sizing:border-box;display:grid;place-items:center;border-radius:10px;background:rgba(255,255,255,.92);color:#1b2233;font:900 16px Nunito,sans-serif;box-shadow:0 3px 0 rgba(0,0,0,.35)}
#scuola.fatto .gesto{opacity:0}#scuola.fatto p{box-shadow:inset 0 0 0 1.5px #ffd76a;color:#ffd76a}
#scuola[data-g=alza] .via,#scuola[data-g=tocca] .via{display:none}#scuola[data-g=giu] .via{left:50%;right:auto;top:0;bottom:0;width:3px;height:auto;margin:0 0 0 -1.5px;background:linear-gradient(transparent,rgba(255,255,255,.62) 18%,rgba(255,255,255,.62) 82%,transparent)}
#scuola[data-g=lato] .dito{animation:scLato 1.7s ease-in-out infinite alternate}#scuola[data-g=sinistra] .dito{animation:scSin 1.9s ease-out infinite}#scuola[data-g=destra] .dito{animation:scDes 1.9s ease-out infinite}
#scuola[data-g=strofina] .dito{animation:scLato .30s ease-in-out infinite alternate;--w:20px}#scuola[data-g=alza] .dito{animation:scAlza 1.15s ease-in infinite}#scuola[data-g=tocca] .dito{animation:scTocca .85s ease-out infinite}#scuola[data-g=giu] .dito{animation:scGiu 1.5s ease-in-out infinite alternate}
@keyframes scLato{from{transform:translateX(calc(0px - var(--w,44px)))}to{transform:translateX(var(--w,44px))}}
@keyframes scSin{0%{transform:none;opacity:0}12%{opacity:1}42%,86%{transform:translateX(-46px);opacity:1}100%{transform:translateX(-46px);opacity:0}}
@keyframes scDes{0%{transform:none;opacity:0}12%{opacity:1}42%,86%{transform:translateX(46px);opacity:1}100%{transform:translateX(46px);opacity:0}}
@keyframes scAlza{0%,38%{transform:none;opacity:1}100%{transform:translateY(-26px) scale(1.35);opacity:0}}
@keyframes scTocca{0%{transform:scale(1.35);opacity:.25}35%{transform:scale(.86);opacity:1;box-shadow:0 0 0 3px rgba(255,255,255,.4),0 4px 14px rgba(0,0,0,.4)}100%{transform:scale(1);opacity:.6;box-shadow:0 0 0 20px rgba(255,255,255,0),0 4px 14px rgba(0,0,0,.2)}}
@keyframes scGiu{from{transform:translateY(-20px)}to{transform:translateY(20px)}}
@media (max-height:560px){#scuola{bottom:calc(4% + env(safe-area-inset-bottom));gap:6px}#scuola p{font-size:16px;padding:6px 14px 7px}#scuola .gesto{height:44px;transform:scale(.82)}}`;

// what is taught, the most urgent first. q: what is happening now; vai: when to say it; fatto: when it has been learnt (for "per" seconds); via: when it makes no sense any more
const LEZIONI = [
  { id: 'acro', testo: '<b>Tocca</b> mentre voli:<br>acrobazia!', tasti: 'In volo premi Spazio:<br>acrobazia!', g: 'tocca', k: ['Spazio'], subito: 1, vai: q => q.salto && !q.acro, fatto: q => q.acro, via: q => !q.salto, max: 2.2 },
  { id: 'plana', testo: 'Dito in giù per <b>salire</b>,<br>in su per <b>scendere</b>', tasti: 'In volo: giù per salire,<br>su per scendere', g: 'giu', k: ['↓', '↑'], subito: 1, vai: q => q.plana, fatto: q => q.naso, per: 0.4, via: q => !q.plana, max: 5 },
  { id: 'alza', testo: 'Scintille!<br><b>Alza il dito</b>: turbo', tasti: 'Scintille!<br>Lascia Spazio: turbo', g: 'alza', k: ['Spazio'], subito: 1, vai: q => q.deriva && q.livello > 0, fatto: q => !q.deriva, max: 9 },
  { id: 'strofina', testo: '<b>Strofina il dito</b>:<br>arrivano le scintille', tasti: 'Tieni ancora:<br>arrivano le scintille', g: 'strofina', k: ['Spazio'], subito: 1, dopo: 'deriva', vai: q => q.deriva && !q.livello && q.derivaT > 0.7, fatto: q => q.livello > 0, via: q => !q.deriva, max: 7 },
  { id: 'guida', testo: 'Il kart corre da solo:<br><b>sposta il dito</b> per curvare', tasti: 'Il kart corre da solo:<br>curva con le frecce', g: 'lato', k: ['←', '→'], vai: q => q.t > 1, fatto: q => q.sterza, per: 0.3, max: 8 },
  { id: 'oggetto', testo: '<b>Tocca</b> lo schermo<br>per usarlo', tasti: 'Premi E per usarlo', g: 'tocca', k: ['E'], vai: q => q.oggetto && !q.deriva, fatto: q => !q.oggetto, max: 6 },
  { id: 'deriva', testo: 'Curva! <b>Spingi il dito di lato</b>:<br>il kart derapa', tasti: 'Curva! Tieni premuto Spazio:<br>il kart derapa', g: q => q.curva > 0 ? 'sinistra' : 'destra', k: ['Spazio'], dopo: 'guida', vai: q => Math.abs(q.curva) > 0.0058 && !q.deriva, fatto: q => q.deriva, per: 0.3, max: 6 },
  { id: 'miglio', testo: 'Raccogli il <b>miglio</b>:<br>al nido farà nascere i pulcini', tasti: 'Raccogli il miglio:<br>al nido farà nascere i pulcini', dopo: 'guida', vai: q => q.miglio, max: 3.4 }];
const BRAVO = ['Così!', 'Perfetto!', 'Ottimo!'];

let S = null, on = false, prima = false, el = null, p = null, g = null, cur = null, t = 0, ok = 0, pausa = 0, lode = 0, nB = 0, tA = null, tB = null;
const leggi = () => { try { return JSON.parse(localStorage.getItem(KEY)); } catch { return null; } }, salva = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch { /* it will be told again */ } };
function scena() { if (el) return; const s = $('style'); s.textContent = css; document.head.append(s); el = $('div'); el.id = 'scuola'; p = $('p'); g = $('div', 'gesto'); el.append(p, g); document.body.append(el); }
const via = (att = 1.1) => { cur = null; lode = 0; pausa = att; el?.classList.remove('su', 'fatto'); };
function mostra(L, q) { scena(); cur = L; t = ok = 0; lode = 0; S[L.id] = (S[L.id] || 0) + 1; salva(); el.classList.remove('fatto'); p.innerHTML = isMobile ? L.testo : L.tasti; el.dataset.g = typeof L.g === 'function' ? L.g(q) : L.g || '';
  g.replaceChildren(); g.style.display = L.g ? '' : 'none'; if (L.g) { if (isMobile) g.append($('i', 'via'), $('i', 'dito')); else for (const k of L.k) { const e = $('kbd'); e.textContent = k; g.append(e); } } el.classList.add('su'); }

// at every start: races = how many races have been finished so far
export function scuolaVia(races) { S = leggi() || (races ? { fine: 1 } : {}); prima = !races && !S.fine; on = !S.fine; if (on) { S.gare = (S.gare || 0) + 1; if (S.gare > 3) { S.fine = 1; on = prima = false; } salva(); } via(0.2); }
export const scuolaPrima = () => prima; // the very first race: the others are gentler
export { on as scuolaAccesa };
// f = { t, st, tp, livello, oggetto, naso } or null when nobody has to speak (pause, frenzy, menu)
export function scuolaTick(dt, f, suona) {
  if (!on) return; if (!f) { if (cur) via(0.8); return; } if (!dt) return;
  const st = f.st; tA = pathAt(st.s + 24, tA || undefined); tB = pathAt(st.s + 44, tB || undefined);
  const q = { t: f.t, sterza: Math.abs(st.steer) > 0.14, deriva: !!st.drift, derivaT: st.driftT || 0, livello: f.livello, oggetto: f.oggetto, salto: st.air && !st.glide && !st.fly && st.hopY > 0.5, acro: st.tricked, plana: st.glide, naso: Math.abs(f.tp.pitch) > 0.25 || f.naso, miglio: st.seeds > 0, curva: (tB.h - tA.h) / 20 };
  if (lode > 0) { lode -= dt; if (lode <= 0) via(1.4); return; }
  if (cur) { t += dt; ok = cur.fatto && cur.fatto(q) ? ok + dt : 0;
    if (cur.fatto && cur.fatto(q) && ok >= (cur.per || 0)) { S[cur.id] = 9; salva(); suona?.(); if (cur.subito) { via(0.9); return; } p.textContent = BRAVO[nB++ % BRAVO.length]; el.classList.add('fatto'); lode = 0.75; return; }
    if (cur.via && cur.via(q) || t > cur.max) { if (!cur.fatto) { S[cur.id] = 9; salva(); } via(cur.via ? 0.5 : 2.2); return; } }
  else pausa -= dt;
  const N = LEZIONI.find(L => (S[L.id] || 0) < 3 && (!L.dopo || S[L.dopo]) && L !== cur && (L.subito || !cur && pausa <= 0) && L.vai(q)); // an urgent one takes the place of a quiet one
  if (N && (!cur || N.subito && !cur.subito)) mostra(N, q); }
document.getElementById('bScuola')?.addEventListener('click', () => { S = {}; salva(); document.getElementById('toModes')?.click(); }); // "Rifai la gara guidata", in the help page
