// The course arrives whole before the start. On a weak line a race that began while its pieces were still travelling stuttered from the beginning to the
// end: every model that arrives has to be opened, built and sent to the graphics card while one drives. So the start waits, and its button says how much is here.
//   segui(promise, who, later)   something is travelling, and who waits for it: a course (its code) or 'qui', everybody. later: a start in a hurry may go without it (the nest)
//   anticipa(95, load)           a model that only a stretch far from the start would ask for: it is asked for as soon as course 95 is chosen
import { RETE } from './rete_tavola.js'; // the files of every course and what they weigh, in KB (art/rete.py)
const attesi = new Map(), fatte = new WeakSet(), presto = {}, parte = {}, BASE = new URL('./', import.meta.url).href; let mossa = 0, visti = 0;
const viva = () => { mossa = performance.now(); };
export function segui(p, chi = 'qui', poi = false) { if (fatte.has(p)) return p; /* (it arrived long ago: nothing to wait for, not even one instant) */ let q = attesi.get(p); if (!q) { attesi.set(p, q = new Map()); const via = () => { attesi.delete(p); fatte.add(p); viva(); }; p.then(via, via); } q.set(chi, poi); return p; }
export const seguiFoto = (im, chi, poi) => segui(new Promise(ok => { im.addEventListener('load', ok); im.addEventListener('error', ok); }), chi, poi);
export function inViaggio(chi, tutto = true) { for (const q of attesi.values()) for (const [c, poi] of q) if ((c === 'qui' || c === chi) && (tutto || !poi)) return true; return false; }
export const anticipa = (k, f) => { (presto[k] ||= []).push(f); };
export const chiamate = k => (presto[k] || []).map(f => { let p; try { p = Promise.resolve(f()); } catch (e) { p = Promise.reject(e); } return segui(p, k); });
// a pack of models is read piece by piece, so that the button can count while it arrives
export async function testo(r, nome) { if (!r.body?.getReader) return r.text(); const q = r.body.getReader(), D = new TextDecoder(), P = []; let n = 0; for (;;) { const { done, value } = await q.read(); if (done) break; parte[nome] = n += value.length; viva(); P.push(D.decode(value, { stream: true })); } P.push(D.decode()); return P.join(''); }
// how much of a course is here, from 0 to 1 (0 as well when nobody knows what it needs)
function quanto(k) { const T = RETE[k], L = performance.getEntriesByType('resource'); if (L.length !== visti) { visti = L.length; viva(); } if (!T) return 0; const qui = new Set(); for (const e of L) if (e.name.startsWith(BASE)) qui.add(e.name.slice(BASE.length).split('?')[0]); let a = 0, b = 0; for (const n in T) { b += T[n]; a += qui.has(n) ? T[n] : Math.min(T[n], (parte[n] || 0) / 1024); } return b ? a / b : 0; }
// how many KB the line has brought for every millisecond in which it was busy, since the page opened
function velo() { const I = performance.getEntriesByType('resource').filter(e => e.responseEnd > 0 && e.decodedBodySize > 0).sort((a, b) => a.startTime - b.startTime); let t = 0, fine = 0, kb = 0; for (const e of I) { kb += e.decodedBodySize / 1024; if (e.responseEnd > fine) { t += e.responseEnd - Math.max(e.startTime, fine); fine = e.responseEnd; } } return t > 200 ? kb / t : 0; }
// the number on the button, from 0 to 99: what is here and, while a big file is on its way (it counts only when it is all here), how far it must have got at that speed
export function conta(k) { const T = RETE[k] || {}; let tot = 0; for (const n in T) tot += T[n]; const v = tot ? velo() / tot : 0; let q = quanto(k), t = performance.now(), p = 0; return () => { const ora = performance.now(), n = quanto(k); if (n > q) { q = n; t = ora; } return p = Math.max(p, Math.min(99, Math.floor((q + Math.min((1 - q) * 0.8, v * (ora - t))) * 100))); }; }
// for how long nothing has moved, in milliseconds
export const ferma = () => performance.now() - mossa;
