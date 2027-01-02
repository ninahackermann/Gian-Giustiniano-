// The menus: the courses and the games to choose, automatic or manual driving. The look (one dark glass, one gold) is in index.html
import { fotoPista } from './tessere.js';
const $ = id => document.getElementById(id);
export const PIUMA = '<svg class="piu" viewBox="0 0 24 24" aria-hidden="true"><path d="M19.500 4.500c-7.500 0-12.700 3.800-12.700 10.400 0 .8.100 1.600.3 2.300 7.100.700 12.200-4.200 12.400-12.700z"/><path d="M4 20 14.500 9.500"/></svg>';
export const MEDAGLIA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8.300 13.700 7 21.200l5-2.700 5 2.700-1.300-7.500"/><circle cx="12" cy="8.800" r="5.700"/></svg>';

// courses on one side, games on the other, and the games one kind at a time: action, table games, flight. What is chosen is always among what one sees, so the button below never starts something hidden
const dist = $('dist'), gen = $('mGen'), cat = $('mCat'), carte = [...dist.querySelectorAll('button')], ultima = {}, tipo = b => b.dataset.c || 'piste'; let giochi = 'azione';
for (const b of carte) { b.classList.add('fp'); b.style.cssText = fotoPista(b.dataset.sec); }
export function gruppo(sec) { // shows the kind this course or game belongs to
  const b = carte.find(q => +q.dataset.sec === +sec) || carte[0], c = tipo(b), g = c === 'piste' ? c : 'giochi'; ultima[c] = b; if (g !== c) giochi = c; if (dist.dataset.pronto === c) return;
  dist.dataset.pronto = dist.dataset.c = c; dist.dataset.g = g; for (const q of carte) q.hidden = tipo(q) !== c; cat.classList.toggle('via', g === c); $('start').classList.toggle('giochi', g !== c);
  for (const q of gen.children) q.classList.toggle('sel', q.dataset.g === g); for (const q of cat.children) q.classList.toggle('sel', q.dataset.c === c);
}
const vai = c => { if (c !== dist.dataset.c) (ultima[c] || carte.find(q => tipo(q) === c)).onclick(); }; // (back to the last one chosen there; what a card does is written in game.js)
for (const b of gen.children) b.onclick = () => { if (b.dataset.g !== dist.dataset.g) vai(b.dataset.g === 'piste' ? 'piste' : giochi); };
for (const b of cat.children) b.onclick = () => vai(b.dataset.c);

// automatic or manual driving: remembered, read again at every start
const guida = $('drive'), segna = () => { const g = localStorage.getItem('pulli_drive') === 'manual' ? 'manual' : 'auto'; for (const b of guida.children) b.classList.toggle('sel', b.dataset.drive === g); };
for (const b of guida.children) b.onclick = () => { localStorage.setItem('pulli_drive', b.dataset.drive); segna(); }; segna();
