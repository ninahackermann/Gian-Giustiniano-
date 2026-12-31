// The race that goes on from where it was. While one drives, every second a small note of the race is left in the memory of the browser. If the page is loaded again in the middle of a race
// (a new version of the game, a phone short of memory, a message answered in the meantime) the note is found, and the race is there again, standing still, ready to be taken up
const K = 'pulli_ripresa', VALE = 20 * 60e3, VOLTE = 2; // how long a note is good for; how many times in a row a race is taken up again (if the page falls at that place every time, it is better to go home)
let scritta = 0, volte = 0, buone = 0;
const leggi = () => { try { return JSON.parse(localStorage.getItem(K) || 'null'); } catch (e) { return null; } }, scrivi = R => { try { localStorage.setItem(K, JSON.stringify(R)); } catch (e) { } }, buona = (R, c) => R && R.c === c && R.d <= Date.now() + 5000 && Date.now() - R.d < VALE && !(R.n >= VOLTE);
// the race is over, or left: nothing to take up any more
export function ripresaVia() { volte = buone = 0; try { localStorage.removeItem(K); } catch (e) { } }
// called at every picture of a race, when the kart stands safely on the road: fai() tells what there is to remember
export function ripresaSegna(fai) { const t = performance.now(); if (t - scritta < 1000) return; scritta = t; if (volte && ++buone > 25) volte = buone = 0; scrivi({ ...fai(), n: volte, d: Date.now() }); }
// is there a race of the course c to take up? (at once, to close the curtain before the menu is seen)
export function ripresaCe(c) { const R = leggi(); if (!R) return false; if (buona(R, c)) return true; if (R.c === c) ripresaVia(); return false; }
// the note itself. A very fresh one is looked at twice: if somebody is still writing it, the game is running in another window and the race belongs to that one
export async function ripresaLeggi(c) { const R = leggi(); if (!buona(R, c)) return null; if (Date.now() - R.d < 8000) { await new Promise(ok => setTimeout(ok, 1400)); const Q = leggi(); if (!Q || Q.d !== R.d) return null; }
  volte = (R.n || 0) + 1; buone = 0; scrivi({ ...R, n: volte }); return R; }
