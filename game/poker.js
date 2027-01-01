// «Il poker delle piume», a game of cards inside PULLI: five cards each against the croupier, a cockatiel. One looks at the five cards, puts down
// from one to five feathers, changes the cards one likes; then she changes hers, and the better hand wins. Thirty cards: six figures, five of each.
// (the rules are those of the poker with pictures that everybody knows; figures, table, croupier and sounds are ours)
import { FIG, PENNA, faccia, carta, conto, conta, dico, nome, arriva, parte, volano, vinte, teso, cuore, rullo, apri, dorme, ricordo, S, C, el, $$, P } from './tavolo.js';

export const PAGA = [0, 2, 3, 4, 6, 8, 16], NOMI = ['Niente', 'Coppia', 'Due coppie', 'Tris', 'Full', 'Quattro uguali', 'Cinque uguali'];

// ---------- the rules ----------
export function valuta(m) { const n = [0, 0, 0, 0, 0, 0]; for (const x of m) n[x]++; const g = [5, 4, 3, 2, 1, 0].filter(x => n[x]).sort((a, b) => n[b] - n[a] || b - a), a = n[g[0]], b = n[g[1]] || 0;
  return { p: a > 4 ? 6 : a > 3 ? 5 : a > 2 ? (b > 1 ? 4 : 3) : a > 1 ? (b > 1 ? 2 : 1) : 0, f: g.filter(x => n[x] > 1), usa: m.map(x => n[x] > 1) }; }
export const confronta = (a, b) => a.p - b.p || (a.f[0] ?? 9) - (b.f[0] ?? 9) || (a.f[1] ?? 9) - (b.f[1] ?? 9); // > 0: the first one wins
export const mazzo = (r = Math.random) => { const M = []; for (let f = 0; f < 6; f++) for (let i = 0; i < 5; i++) M.push(f); for (let i = M.length - 1; i; i--) { const j = r() * (i + 1) | 0; [M[i], M[j]] = [M[j], M[i]]; } return M; };
// which cards the croupier changes: all those that make nothing; with nothing in hand she keeps the best figure
export function cambiaLei(m) { const v = valuta(m); if (v.p) return m.map((x, i) => i).filter(i => !v.usa[i]); const su = Math.max(...m); return m.map((x, i) => i).filter(i => m[i] !== su); }
// does the last card still decide? four of hers are known: does one figure make her win and another one lose?
const incerta = (v, m) => { let su = 0, giu = 0; for (let f = 0; f < 6; f++) { const d = confronta(v, valuta([...m, f])); d > 0 ? su++ : giu++; } return su > 0 && giu > 0; };
// and of one's own: four cards are known, can the fifth make something great of them?
const promette = m => { const v = valuta(m); return m.length === 4 && v.p > 1; };
// the name of a hand, with its figure: «Coppia di Gabri»
const detta = v => NOMI[v.p] + (v.p === 1 || v.p === 3 ? ' ' + FIG[v.f[0]][2] : '');

// ---------- the evening at the table ----------
const legenda = p => { [...$$('.paga').children].forEach(l => l.classList.toggle('ora', +l.dataset.p === p)); }, posti = () => [...el.querySelectorAll('.punta button')];
function tasto() { const n = S.scelte.size, b = $$('.via'), gira = S.fase === 'gira'; if (!gira) b.textContent = S.fase === 'fine' ? 'Ancora' : !n ? 'Tengo tutto' : n === 1 ? 'Cambio 1 carta' : `Cambio ${n} carte`; b.disabled = gira; $$('.punta').classList.toggle('no', S.fase !== 'scegli'); }
// the feathers of the bet leave the counter one at a time and come to lie on the table, or go back
async function punta(n) { S.posta = n; if (S.gi) return; const gi = S.gi = {}; while (S && S.gi === gi && S.messe !== S.posta) { const su = S.messe < S.posta, i = su ? S.messe : S.messe - 1, q = posti()[i], posa = () => q.classList.toggle('su', S.messe > i); S.messe += su ? 1 : -1; C.buzz(6);
    if (su) { conta(-1); C.suona('spiga', 0.32, 0.84 + 0.08 * i) || C.ding(); volano(1, '.conto', q, { dura: 420, largo: 50, su: posa }); } else { posa(); C.soffio(0.06, 0.07, 1500, 2600); volano(1, q, '.conto', { dura: 400, largo: 50, su: () => { conta(1); C.suona('spiga', 0.22, 1.2); } }); } await dorme(170); } if (S && S.gi === gi) S.gi = null; }
// a card is turned
const volta = (c, n, lento) => { c.classList.toggle('lento', !!lento); c.classList.remove('attesa'); c.classList.add('fuori'); setTimeout(() => { if (S) C.suona('tasto' + (1 + n % 3), lento ? 0.42 : 0.32, lento ? 1.05 : 1.2); }, lento ? 330 : 120); };

async function mano() { const io = ++S.volta, qui = () => S && S.volta === io; S.fase = 'gira'; S.gi = null; S.scelte.clear(); legenda(0); S.Q.fa = 'guarda'; conto(P().piume); S.messe = S.posta = 0; for (const q of posti()) q.classList.remove('su'); tasto(); dico('');
  const M = mazzo(window.__carte || Math.random), A = $$('.mie'), B = $$('.sue'); S.M = M; S.mie = M.splice(0, 5); S.sue = M.splice(0, 5); A.innerHTML = B.innerHTML = '';
  if (P().piume < 1) { dico('Le piume sono finite', 'te ne regalo dieci'); await dorme(900); if (!qui()) return; C.premio(10); await vinte(10); if (!qui()) return; await dorme(500); if (!qui()) return; dico(''); }
  for (let i = 0; i < 5; i++) { const a = carta(S.mie[i]), b = carta(S.sue[i]); a.onclick = () => scegli(i); A.append(a); B.append(b); a.style.visibility = b.style.visibility = 'hidden'; } S.A = [...A.children]; S.B = [...B.children]; for (const r of [A, B]) { const b = document.createElement('b'); b.className = 'nome'; r.append(b); }
  posti().forEach((q, i) => { q.disabled = i >= P().piume; }); punta(1);
  for (let i = 0; i < 5; i++) for (const [L, k] of [[S.B, 0], [S.A, 1]]) { L[i].style.visibility = ''; arriva(L[i], i); await dorme(k ? 105 : 80); if (!qui()) return; } S.Q.fa = 'carte'; await dorme(430); if (!qui()) return;
  for (let i = 0; i < 5; i++) { volta(S.A[i], i); await dorme(i === 3 ? 520 : i === 4 ? 560 : 330); if (!qui()) return; }
  const v = valuta(S.mie); legenda(v.p); if (v.p) { nome('.mie', detta(v), true); S.A.forEach((c, i) => c.classList.toggle('buona', v.usa[i])); } dico(v.p ? '' : 'Ancora niente', S.mani < 3 ? 'tocca le carte da cambiare' : ''); S.fase = 'scegli'; S.Q.fa = 'guarda'; tasto(); }
function scegli(i) { if (S.fase !== 'scegli') return; const s = S.scelte, su = !s.has(i); su ? s.add(i) : s.delete(i); S.A[i].classList.toggle('su', su); C.suona('tocco', 0.5, su ? 1.1 : 0.92) || C.beep(520, 620, 0.05, 0.05, 'triangle'); C.buzz(8); tasto(); }
// some cards go back to the croupier, face down, and as many come from the pile: they lie face down until somebody turns them
async function cambia(L, m, via, mie) { const io = S.volta, qui = () => S && S.volta === io; if (mie) { for (const i of via) L[i].classList.remove('fuori'); C.suona('tasto1', 0.25, 0.8); await dorme(430); if (!qui()) return; }
  await Promise.all(via.map((i, n) => dorme(n * 100).then(() => S && parte(L[i], n)))); if (!qui()) return; const nuove = []; for (const i of via) { m[i] = S.M.pop(); const c = carta(m[i]); if (mie) c.onclick = () => scegli(i); L[i].replaceWith(c); L[i] = c; nuove.push(c); c.style.visibility = 'hidden'; }
  await dorme(340); if (!qui()) return; for (let n = 0; n < nuove.length; n++) { nuove[n].style.visibility = ''; arriva(nuove[n], n); await dorme(160); if (!qui()) return; } await dorme(320); }

async function gioca() { if (S.fase === 'fine') { mano(); return; } if (S.fase !== 'scegli') return; const io = S.volta, qui = () => S && S.volta === io; S.fase = 'gira'; const posta = S.posta; C.premio(-posta); C.suona('conferma', 0.5); tasto(); S.mani++; dico(''); for (const c of S.A) c.classList.remove('buona');
  // one's own new cards, one at a time; the last one makes one wait, if it can make something great
  const via = [...S.scelte].sort(); S.scelte.clear(); if (via.length) { nome('.mie', ''); legenda(0); await cambia(S.A, S.mie, via, true); if (!qui()) return;
    for (let n = 0; n < via.length; n++) { const c = S.A[via[n]], forte = n === via.length - 1 && promette(S.mie.filter((_, j) => j !== via[n])); c.classList.add('attesa'); if (forte) { teso(true); c.classList.add('lento'); S.Q.fa = 'guarda'; cuore(0.8); await dorme(620); if (!qui()) return; cuore(1); await dorme(620); } else await dorme(n ? 430 : 300); if (!qui()) return; volta(c, n, forte); await dorme(forte ? 1050 : 430); if (!qui()) return; teso(false); } }
  const v = valuta(S.mie); legenda(v.p); nome('.mie', v.p ? detta(v) : 'Niente', true); if (v.p > 2) { C.suona('gioia', 0.35) || C.chirp(); S.Q.fa = 'stupita'; await dorme(500); if (!qui()) return; } await dorme(500); if (!qui()) return;
  // now the croupier: she thinks, changes hers, looks one in the eyes
  S.Q.fa = 'pensa'; await dorme(750); if (!qui()) return; const suoi = cambiaLei(S.sue); S.Q.fa = 'carte'; if (suoi.length) { await cambia(S.B, S.sue, suoi); if (!qui()) return; } C.chirp(); S.Q.fa = 'guarda'; await dorme(620); if (!qui()) return;
  let forte = false; for (let i = 0; i < 5; i++) { forte = i === 4 && incerta(v, S.sue.slice(0, 4)); const c = S.B[i]; c.classList.add('attesa'); if (forte) { teso(true); c.classList.add('lento'); S.Q.fa = 'guarda'; cuore(0.9); await dorme(560); if (!qui()) return; cuore(1.1); rullo(1150); await dorme(1180); } else { S.Q.fa = 'carte'; await dorme([320, 380, 380, 460, 520][i]); } if (!qui()) return; volta(c, i, forte); await dorme(forte ? 1000 : 240); if (!qui()) return; } teso(false);
  const w = valuta(S.sue), d = confronta(v, w); await dorme(300); if (!qui()) return; nome('.sue', w.p ? detta(w) : 'Niente'); C.suona('tasto2', 0.3, 0.8); await dorme(420); if (!qui()) return; nome('.mie', v.p ? detta(v) : 'Niente', true); C.suona('tasto3', 0.3, 1); await dorme(850); if (!qui()) return;
  // and the feathers: won, lost or given back, always one by one
  const mostra = (L, q, vince) => L.forEach((c, i) => { c.classList.toggle('oro', vince && q.usa[i]); c.classList.toggle('giu', !vince || !q.usa[i]); }), via_ = (a, o) => { const Q = posti().slice(0, posta); return Promise.all(Q.map((q, i) => dorme(i * 110).then(() => { if (!qui()) return; q.classList.remove('su'); return volano(1, q, a, { dura: 460, largo: 60, su: o }); }))); };
  if (d > 0) { const n = posta * PAGA[v.p]; mostra(S.A, v, true); mostra(S.B, w, false); S.serie++; const rec = S.serie > 1 && ricordo('poker', S.serie); S.Q.fa = v.p > 4 ? 'stupita' : 'triste'; C.premio(n); if (v.p > 2) C.festa(); else C.suona('gioia', 0.5) || C.festa(); C.buzz(v.p > 3 ? [30, 40, 60] : 25);
    dico(`+${n}${PENNA()}`, `${posta} × ${PAGA[v.p]}` + (rec ? ` · record: ${S.serie} di fila!` : S.serie > 1 ? ` · ${S.serie} di fila` : ''), true); await via_('.detto'); if (!qui()) return; await vinte(n); }
  else if (d < 0) { mostra(S.A, v, false); mostra(S.B, w, true); S.serie = 0; S.Q.fa = 'felice'; dico(`−${posta}${PENNA()}`, 'vince lei', 0); C.suona('richiamo', 0.5) || C.chirp(); await via_('.sue', () => C.soffio(0.05, 0.06, 1400, 700)); }
  else { for (const c of [...S.A, ...S.B]) c.classList.remove('oro', 'giu'); S.Q.fa = 'guarda'; C.premio(posta); dico('Pari', 'le piume tornano a te'); C.ding(); await via_('.conto', () => { conta(1); C.suona('spiga', 0.25, 1.1); }); }
  if (!qui()) return; conto(P().piume); await dorme(350); if (!qui()) return; S.fase = 'fine'; if (d <= 0) S.Q.fa = d ? 'felice' : 'guarda'; tasto(); }

const r5 = (a, b = 0) => [0, 1, 2, 3, 4].map(i => `<i${i < a ? '' : i < a + b ? ' class="b"' : ' class="z"'}></i>`).join(''), TAB = [[6, 5], [5, 4], [4, 3, 2], [3, 3], [2, 2, 2], [1, 2]];
const css = `#pk .ordine{display:flex;align-items:center;gap:3px;margin-top:2px}#pk .ordine .mini{--w:min(7.200vw,3.800vh,32px)}#pk .ordine svg{width:8px;height:12px;fill:none;stroke:#ffdf8a;stroke-width:3;stroke-linecap:round;stroke-linejoin:round;opacity:.85}
@media (min-aspect-ratio:1/1){#pk .ordine{position:absolute;left:14px;top:-4px;flex-direction:column;gap:1px}#pk .ordine svg{transform:rotate(90deg);width:7px;height:8px}#pk .ordine .mini{--w:min(3.600vw,5.400vh)}}
@media (min-aspect-ratio:1/1) and (max-height:480px){#pk .paga~.detto{position:absolute;right:12px;top:42%;width:27%;font-size:30px}#pk .paga~.detto small{font-size:15px}#pk .mie .nome{bottom:calc(100% - 11px)}}`;
const TAVOLA = { css, html: `<div class="sue"></div><ul class="paga">${TAB.map(([p, a, b]) => `<li data-p="${p}" aria-label="${NOMI[p]}"><span>${r5(a, b)}</span>×${PAGA[p]}</li>`).join('')}</ul><div class="ordine" aria-label="Le figure, dalla più alta alla più bassa">${[5, 4, 3, 2, 1, 0].map(f => `<div class="mini">${faccia(f)}</div>`).join('<svg viewBox="0 0 9 13"><path d="M2 1.500 7 6.500 2 11.500"/></svg>')}</div><div class="detto" aria-live="polite"></div><div class="mie"></div><div class="punta"><b>Punta</b>${[1, 2, 3, 4, 5].map(i => `<button aria-label="Punta ${i}">${PENNA()}</button>`).join('')}</div><button class="via">Tengo tutto</button>`,
  razze: ['pullo'], get stato() { return { scelte: new Set(), posta: 0, messe: 0, mani: 0, serie: 0 }; }, inizia: () => mano(),
  pronto() { $$('.via').onclick = gioca; posti().forEach((b, i) => { b.onclick = () => { if (S.fase === 'scegli') punta(i + 1); }; }); tasto(); } };
export const pokerParti = c => apri(c, TAVOLA);
export const pokerStato = () => S && { fase: S.fase, mie: S.mie, sue: S.sue, posta: S.posta, messe: S.messe, mostra: S.mostra, piume: P().piume, serie: S.serie };
