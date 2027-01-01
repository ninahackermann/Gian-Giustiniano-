// The little photos of the menus, taken in the game itself: one sheet for the workshop (8 x 7, transparent), one for the courses and the games (4 x 6)
import { anticipa, seguiFoto } from './rete.js';
const U = n => new URL('./foto/' + n, import.meta.url).href; // the pictures are real files (art/foto_vere.py)
const OFFICINA = 'cos:calopsita cos:maga cos:gattina cos:piratessa cos:kimono cos:fata cos:astronauta cos:guerriera cos:monaca cos:felina cos:diavoletta cos:dama cos:abito_nero cos:mirtilla cosm:base cosm:comandante cosm:impiegato cosm:stregone cosm:elfo cosm:laguna hat:fiori hat:lei hat:paglia hat:elmetto hat:corona buddy:mirtilla buddy:biscotto kart:spider kart:cometa kart:acciaio kart:panzer kart:aereo kart:notturna kart:aurora kart:freccia kart:cocco kart:gelato kart:banana kart:torta kart:luna kart:glitter kart:ombra kart:ufficio kart:nocciolina kart:delorean kart:slitta glider:classico glider:piuma glider:petali glider:stelle glider:foglia'.split(' ');
const PISTE = [92, 100, 90, 95, 91, 99, 96, 101, 97, 98, 93, 94, 202, 201, 30, 89, 102, 103, 104, 204, 205, 206, 203];
const stile = document.createElement('style'); stile.textContent = '#start .tes .fo{background:url(' + U('tessere_1.webp') + ') 0 0/800% 700% no-repeat}#start #dist .fp{background:url(' + U('tessere_2.webp') + ') 0 0/400% 600% no-repeat}'; document.head.appendChild(stile);
for (const [k, n] of [['menu', 'tessere_2.webp'], ['dopo', 'tessere_1.webp']]) { let p; anticipa(k, () => { if (!p) { const i = new Image(); p = seguiFoto(i, k); i.src = U(n); } return p; }); } // on their way before anybody opens those pages: first the courses, and when everything else has arrived the workshop
const dove = (i, c, r) => `background-position:${(i % c) / (c - 1) * 100}% ${Math.floor(i / c) / (r - 1) * 100}%`;
export const fotoDi = (tab, id) => { const i = OFFICINA.indexOf(tab + ':' + id); return i < 0 ? '' : dove(i, 8, 7); };
export const fotoPista = sec => dove(Math.max(0, PISTE.indexOf(+sec)), 4, 6);
