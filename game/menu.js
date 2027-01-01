// The menus: the courses to choose, the pages of little tiles, automatic or manual driving. The look (one dark glass, one gold) is in index.html
import { fotoPista } from './tessere.js';
const $ = id => document.getElementById(id);
export const PIUMA = '<svg class="piu" viewBox="0 0 24 24" aria-hidden="true"><path d="M19.500 4.500c-7.500 0-12.700 3.800-12.700 10.400 0 .8.100 1.600.3 2.300 7.100.700 12.200-4.200 12.400-12.700z"/><path d="M4 20 14.500 9.500"/></svg>';
export const MEDAGLIA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8.300 13.700 7 21.200l5-2.700 5 2.700-1.300-7.500"/><circle cx="12" cy="8.800" r="5.700"/></svg>';

// pages of tiles: arrows, dots and a swipe instead of a long list. per() = how many tiles in a page, tocco(id) = what a tap does
export function sfoglia(box, pag, per, tocco) {
  let L = [], i = 0, x0 = null, mosso = false; const [prima, punti, dopo] = pag.children;
  const disegna = () => { const q = per(), n = Math.max(1, Math.ceil(L.length / q)); i = Math.min(Math.max(i, 0), n - 1); box.innerHTML = L.slice(i * q, i * q + q).join(''); pag.classList.toggle('una', n < 2); punti.innerHTML = Array.from({ length: n }, (_, k) => `<u class="${k === i ? 'sel' : ''}"></u>`).join(''); prima.disabled = !i; dopo.disabled = i === n - 1; };
  prima.onclick = () => { i--; disegna(); }; dopo.onclick = () => { i++; disegna(); };
  box.addEventListener('pointerdown', e => { x0 = e.clientX; mosso = false; });
  box.addEventListener('pointerup', e => { if (x0 === null) return; const d = e.clientX - x0; x0 = null; if (Math.abs(d) < 36) return; mosso = true; i += d < 0 ? 1 : -1; disegna(); });
  box.addEventListener('pointercancel', () => { x0 = null; });
  box.addEventListener('click', e => { if (mosso) { mosso = false; return; } const b = e.target.closest('button[data-id]'); if (b && tocco) tocco(b.dataset.id); });
  return { mostra(lista, quale = -1) { L = lista; if (quale >= 0) i = Math.floor(quale / per()); disegna(); }, ridisegna: disegna };
}

// courses on one side, games and flights on the other
const dist = $('dist'), gen = $('mGen');
for (const b of dist.querySelectorAll('button')) { b.classList.add('fp'); b.style.cssText = fotoPista(b.dataset.sec); }
export const gruppoDi = sec => dist.querySelector(`button[data-sec="${sec}"]`)?.dataset.mode ? 'giochi' : 'piste';
export function gruppo(g) { dist.dataset.g = g; for (const b of gen.children) b.classList.toggle('sel', b.dataset.g === g); }
for (const b of gen.children) b.onclick = () => gruppo(b.dataset.g);

// automatic or manual driving: remembered, read again at every start
const guida = $('drive'), segna = () => { const g = localStorage.getItem('pulli_drive') === 'manual' ? 'manual' : 'auto'; for (const b of guida.children) b.classList.toggle('sel', b.dataset.drive === g); };
for (const b of guida.children) b.onclick = () => { localStorage.setItem('pulli_drive', b.dataset.drive); segna(); }; segna();
