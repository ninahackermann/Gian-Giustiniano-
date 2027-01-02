// The score of the race, in sight from the start to the end: every action gives points (the values are in meta.js and here, in segna()),
// one after the other they make a combo, in a frenzy they count twice. On the left of the screen: the total, the combo with the time it
// still has, the last actions. Below: what you have on and for how long, and the egg that is about to reach you.
import { run, comboMult } from './meta.js';
import ICONE from './modelli/oggetti.js';

const NOMI = { lupa: 'Sotto la Lupa!', bocca: 'Bocca della Verità!', inbocca: 'Dritti in bocca!', arcobaleno: "Sotto l'arcobaleno!", apelo: "A pelo d'acqua!", verme: 'In groppa al verme!', lastra: 'Di lastra in lastra!', bomba: 'Sull\'onda!', asciutte: 'A ruote asciutte!', zattera: 'Sulla zattera!', rapida: 'Rapida!', corrente: 'Nella corrente!', surflava: 'Surfista di lava!', intera: 'Zattera intera!', approdo: 'Approdo!', ghirlanda: 'Ghirlanda!', fiorita: 'Macchina in fiore!', gol: 'Gol!', spazzaneve: 'Spazzaneve', drift1: 'Mini-turbo', drift2: 'Super turbo', drift3: 'Ultra turbo', rocket1: 'Partenza', rocket2: 'Super partenza', rocket3: 'Partenza perfetta', trick: 'Acrobazia', jump: 'Salto', glide: 'Planata', bounce: 'Rimbalzo', tamburo: 'Al centro!', lancio: 'Lancio!', notad: 'Nota d\'oro', volo5: 'Assolo in cielo!', spazzola: 'Spazzolata', lavaggio: 'Lavaggio', passo: 'Passo di danza', ballo: 'Otto passi!', hit: 'Colpita!', bump: 'Travolta!', fischio: 'Che fischio!', coco: 'Cocco in testa', overtake: 'Sorpasso', gold: "Piuma d'oro", dodge: 'Schivata', coin: 'Anello', vortex: 'Vortice', magic: 'Uovo magico', cerchio: 'Cerchio', assolo: 'Assolo perfetto', centro: 'Centro!', balena: 'Tutte le balene!', mongolfiera: 'Sulla mongolfiera!', telo: 'Sul bersaglio!', delfino: 'Con i delfini!', ninfea: 'Tutte le ninfee!', tartaruga: 'Sul guscio!', onda: 'Sulla cresta!', bisarca: 'Sulla bisarca!', pecora1: 'Una pecora…', pecora2: 'Due pecore…', pecora3: 'Tre pecore…', pecora4: 'Quattro pecore… buonanotte!', nera: 'La pecora nera!', slalom: 'Tra le pecore!', dondolo: 'Dondolo!', sfiorata: 'Per un pelo!', trafficopieno: 'Slalom nel traffico!', sapone: 'Bolla di sapone!', bollicina: 'Bollicine', bollapiena: 'Bolla piena di spighe!', teleferica: 'Teleferica!', luce: 'Nella luce!', aquilone: 'Preso il vento!', raffica: 'Raffica!', looping: 'Giro della morte!', colvento: 'In cima col vento!', spaccacocco: 'Cocco spaccato!', granchio: 'Sotto il granchio!', schivacocchi: 'Nemmeno un cocco!', luciola: 'Sotto i riflettori!', pulcinella: 'Tutti i pulcinella!', droni: 'Tutte le piattaforme!', geyser: 'Geyser!', surf: 'Dentro il tubo!', surfista: 'Surfista!', foglia: 'Fionda di foglie!', raviolo: 'Raviolo!', fettuccine: 'Tra le fettuccine', birilli: 'Penne!', strike: 'STRIKE!', farfalla: 'Farfalla!', fusillo: 'Con il fusillo!', pelo: 'Per un pelo!', cocco: 'Sul coccodrillo!', para: 'Parata', scia: 'In scia' }; // the others count without a word
Object.assign(NOMI, { fango: 'Bolla di fango!', cellula: 'Nella cellula!', titanoboa: 'Sul Titanoboa!' }); // Origini (each course on a line of its own)
Object.assign(NOMI, { tuffomare: 'Che tuffo!', saltomare: 'Fuori dall’acqua!', medusa: 'Boing!', meduse: 'Mai in acqua!', pancia: 'Sotto il gigante!', trilobite: 'Trilobite!', striketri: 'Strike!', sciame: 'Nello sciame!' }); // Origini: the sea
Object.assign(NOMI, { orma: 'Sulle orme!', ali: 'Farfalle', alioro: 'Farfalla dorata!', alivolo: 'Volo di farfalle', primovolo: 'Primo volo!' }); // Costa: the flamingos
Object.assign(NOMI, { soffione: 'Soffio!', soffioni: 'Tutti i soffioni!', soffiogrande: 'Un mare di semi!', coccinella: 'Coccinella portafortuna!' }); // Faro: the dandelions
Object.assign(NOMI, { specchio: 'Attraverso lo specchio!', ritrovo: 'Eccoci!', ritrovi: 'Sempre noi due!', fiume: 'Sotto il fiume!', lume: 'Luce', lumi: 'Tutte le luci!', bacio: 'Sotto il bacio!', medaglione: 'Medaglione', guardiani: 'I Guardiani ti salutano!', uovoballa: 'Uovo toccato!', francobollo: 'Francobollo!', timbrato: 'Timbrato!', fisarmonica: 'Fisarmonica!', notaperfetta: 'Nota perfetta!', fenice: 'Nella scia della fenice!', lucefaro: 'Nella luce del faro!', girocompleto: 'Giro completo!', stagione: 'Un’altra stagione!', stagioni: 'Quattro stagioni!' }); // Capovolta
Object.assign(NOMI, { gomitolo: 'Gomitolo!', birillo: 'Birillo', strikelana: 'Strike di lana!' }); // Faro: the wool festival
Object.assign(NOMI, { macina: 'Dal lato giusto!', macine: 'Tre macine su tre!', mucchio: 'Pioggia di miglio' }); // Faro: the windmill
Object.assign(NOMI, { sveglia: 'Sveglia!', stormo: 'Tutte sveglie!', lucciole: 'Fuori dalla grotta!' }); // Isola: the cave of the glow-worms
Object.assign(NOMI, { domino: 'Effetto domino!', menhir: 'Salto del gigante!' }); // Faro: the standing stones
Object.assign(NOMI, { biglietto: 'Biglietto valido!', scale: 'Scala mobile!' }); // Città: the underground
Object.assign(NOMI, { stappo: 'Stappato!' }); // Isola: the bottle
Object.assign(NOMI, { ponte: 'Salto del ponte!' }); // Città: the drawbridge
Object.assign(NOMI, { verde: 'Semaforo verde', verdi: 'Onda verde!' }); // Città: the traffic lights
Object.assign(NOMI, { biglia: 'Biglia!', biglie: 'Tutte le biglie!', paletta: 'Dalla paletta!' }); // Isola: the sandcastle
Object.assign(NOMI, { parete: 'Su per il vetro!', mezzotubo: 'Re del mezzo tubo!', doccia: 'Che doccia!', tonfo: 'Che tonfo!', dito: 'Salto sul ditone!', zampe: 'Fra le zampe!' }); // Città: the aquarium, the giant cockatiel
Object.assign(NOMI, { piega: 'Piega di carta!', sigillo: 'Sigillo d’oro!', claudy: 'Tutto CLAUDY!', cadente: 'Stella cadente!' }); // Claudy
Object.assign(NOMI, { puntino: 'Unisci i puntini', disegno: 'Disegno finito!', capolavoro: 'Disegno perfetto!' }); // Fiabe di Carta: the last page
Object.assign(NOMI, { lingua: 'Acchiappato!', fionda: 'Fionda del camaleonte!', piume: 'Tappeto di piume', pavone: 'Inchino del pavone!' }); // Costa: the chameleon, the peacock
Object.assign(NOMI, { liana: 'Presa al volo!', scimmiadoro: 'La scimmia d’oro!', capriola: 'Doppia perfetta!', doppia: 'Doppia capriola!', trapezio: 'Trapezista!', cinque: 'Batti cinque!', banda: 'Tutta la banda!' }); // Costa: the monkeys
Object.assign(NOMI, { gobba: 'Sulla gobba!', mostrino: 'Mostriciattolo!', pupazzo: 'Via la testa!', starnuto: 'Etciù!', mano: 'Lancio gigante!', vaso: 'Vaso rotto!', vasoro: 'Il vaso d’oro!', giara: 'Nella giara!', scia: 'In scia!', scarabeo: 'Amico dello scarabeo!', fossile: 'Nella balena!' }); // Deserto
Object.assign(NOMI, { tempo: 'A tempo!', cinema: 'Cinema all’aperto' }); // Jazz
Object.assign(NOMI, { basalto: 'Onda di basalto!', organo: 'Organo di basalto' }); // Vulcano
Object.assign(NOMI, { bolla: 'Bolla di lava!', colata: 'Tutte le bolle!', masso: 'Masso in frantumi!', ambra: 'Masso d’ambra!' }); // Vulcano: the lava and the boulders
Object.assign(NOMI, { duna: 'Volo dalla duna!' }); // Gran Tour
Object.assign(NOMI, { passata: 'Passata!', sugo: 'Sugo pronto!' }); // Roma: the market
Object.assign(NOMI, { raggiera: 'Tra le posate!', passatoia: 'Passatoia veloce', finto: 'Finto fantasma', botto: 'Che botto!', calice: 'Cristallo', cincin: 'Cin cin!', piccolo: 'La pozione!', budino: 'Che budino!', tostapane: 'Pane tostato!', fornello: 'Gomme calde!', lenzuolo: 'Fantasma!', gelatina: 'Tutte le gelatine', omino: 'Omini schivati', omino_oro: 'Omino d’oro', omini: 'Zero briciole!', salto_omini: 'Saltati!', buco: 'Nel buco!', buchi: 'Tutte le ciambelle!', alabarda: 'Alabarda schivata', armature: 'Tutte le alabarde!', lente: 'Ingrandito!', letto: 'Salto sul letto!', indizio: 'Un indizio!', indizi: 'Tutti gli indizi!', colpevole: 'Fantasma smascherato!', smascherato: 'Fantasma scoperto' }); // Cena con delitto
Object.assign(NOMI, { trottola: 'Trottola!', palla: 'Palla di neve!', lastre: 'Tutte le lastre!', gobbe: 'Sulle gobbe', trampolino: 'Salto dal trampolino', parabolica: 'Parabolica!', bob: 'Pista da bob', mammut: 'Il mammut è sveglio!', piroetta: 'Piroetta!', tripla: 'Tripla piroetta!' }); // Neve
Object.assign(NOMI, { briciole: 'Fino all’ultima briciola!', candeline: 'Tutte le candeline!', gabbia: 'Calopsite libere!', strega: 'Presi al volo!', dolcetto: 'Un dolcetto per te!', ballatoio: 'Su per il ballatoio!', tesoro: 'Il tesoro della strega!', segreto: 'Passaggio segreto!', salvati: 'Hansel e Gretel salvi!', spinta: 'Che spinta!' }); // Marzapane: the witch's house
const FINESTRA = 3.5, IT = new Intl.NumberFormat('it-IT'), num = n => IT.format(Math.round(n)); // (one for all: made anew for every number it held the picture still for some milliseconds)
const css = document.createElement('style'); css.textContent = `
#punti{display:none;position:absolute;left:14px;top:calc(96px + env(safe-area-inset-top));font:italic 900 22px/1 Nunito,sans-serif;color:#fff;pointer-events:none;-webkit-text-stroke:3.5px rgba(48,24,66,.82);paint-order:stroke fill;font-variant-numeric:tabular-nums}
#hud.racing #punti{display:block}
#punti .tot{display:inline-flex;align-items:center;gap:7px;transform-origin:0 50%}#punti .tot.su{animation:ptSu .28s ease-out}@keyframes ptSu{40%{transform:scale(1.18)}}
#punti .due{font-size:15px;padding:3px 7px 3px 6px;border-radius:9px;background:linear-gradient(90deg,#ff4d6d,#ffb13b,#5ee07a,#4db8ff);display:none}
#punti.fr .due{display:block}#punti.fr .tot b{animation:ptAr .9s linear infinite}@keyframes ptAr{0%,100%{color:#ff9db0}25%{color:#ffe27a}50%{color:#a8f5b8}75%{color:#a9dcff}}
#punti .cb{display:flex;align-items:center;gap:7px;margin-top:9px;height:38px;opacity:0;transform:translateX(-16px) scale(.8);transform-origin:0 50%;transition:opacity .16s,transform .22s cubic-bezier(.2,1.6,.4,1)}#punti .cb.on{opacity:1;transform:none}
#punti .cb i{display:grid;place-items:center;width:38px;height:38px;border-radius:50%;font-size:19px;background:conic-gradient(var(--c) calc(var(--k)*1turn),rgba(48,24,66,.45) 0);position:relative}#punti .cb i:before{content:'';position:absolute;inset:5px;border-radius:50%;background:rgba(48,24,66,.78)}#punti .cb i b{position:relative}#punti .cb i.su{animation:ptSu .24s ease-out}
#punti .cb span{font-size:14px}
#punti .az{margin-top:8px;display:flex;flex-direction:column;gap:3px;align-items:flex-start;transition:opacity .3s}#hud.racing.scena #punti .az{opacity:0}
#punti .az div{font-size:16px;white-space:nowrap;animation:ptIn .24s cubic-bezier(.2,1.5,.4,1)}#punti .az div em{color:#ffe04a;margin-left:6px;font-size:17px}#punti .az div.via{transition:opacity .25s,transform .25s;opacity:0;transform:translateY(-8px)}#punti .az div.gr{font-size:21px}#punti .az div.gr em{font-size:23px}
@keyframes ptIn{0%{opacity:0;transform:translateX(-26px)}}
#attivo,#arriva{display:none;position:absolute;width:50px;height:50px;border-radius:50%}
#attivo{left:14px;bottom:calc(64px + env(safe-area-inset-bottom));background:conic-gradient(#ffe04a calc(var(--k)*1turn),rgba(48,24,66,.4) 0)}#attivo:before{content:'';position:absolute;inset:4px;border-radius:50%;background:rgba(255,255,255,.86)}#attivo i,#arriva i{position:absolute;inset:8px;background-size:contain;background-position:center;background-repeat:no-repeat}
#arriva{left:50%;margin-left:-29px;bottom:calc(20px + env(safe-area-inset-bottom));width:58px;height:58px;background:rgba(255,255,255,.92);box-shadow:0 0 0 4px #ff3b30,0 0 18px rgba(255,59,48,.8)}#arriva i{inset:9px}
#hud.racing :is(#attivo,#arriva).on{display:block}
#hud.racing #drift{left:calc(50% + 42px);top:calc(114px + env(safe-area-inset-top));max-width:250px;font-size:23px}
@media (prefers-reduced-motion:reduce){#punti *,#punti{animation:none!important}}
.rRows .fr{color:#c2409a}`;
document.head.append(css);
const hud = document.getElementById('hud'), el = document.createElement('div'); el.id = 'punti';
el.innerHTML = '<div class="tot"><b>0</b></div><div class="cb"><i><b></b></i><span>combo</span><span class="due">×2</span></div><div class="az"></div>'; hud.append(el);
const att = document.createElement('div'); att.id = 'attivo'; att.innerHTML = '<i></i>'; const arr = document.createElement('div'); arr.id = 'arriva'; arr.innerHTML = '<i></i>'; hud.append(att, arr);
const [tot, cb, az] = el.children, nTot = tot.firstChild, cI = cb.firstChild, cN = cI.firstChild, sfondo = (e, id) => { if (e.dataset.id !== id) { e.dataset.id = id; e.firstChild.style.backgroundImage = `url(${ICONE[id]})`; } };
const rianima = (e, c) => { e.classList.remove(c); void e.offsetWidth; e.classList.add(c); };
let di = null, prima = {}, mostrati = 0, scritto = '', combo = -1, fr = false, frP = 0, righe = [];

// an action that meta.js does not know: 'usa' an object used, 'para' something stopped, 'scia' in somebody's slipstream
export function segna(tipo, base) { if (!run || run.over) return; run.combo++; run.comboT = FINESTRA; run.maxCombo = Math.max(run.maxCombo, run.combo); const p = Math.round(base * comboMult()); run.score += p; run.log[tipo] = (run.log[tipo] || 0) + p; }
function riga(testo, p, grande) {
  const q = !grande && righe.find(r => r.testo === testo && r.t > 0.35); if (q) { q.n++; q.p += p; q.t = 1.5; q.e.innerHTML = `${testo} ×${q.n}<em>+${num(q.p)}</em>`; return; }
  const vivi = righe.filter(r => r.t > 0.25); if (vivi.length > 2) vivi.reduce((a, b) => a.t < b.t ? a : b).t = 0.25;
  const e = document.createElement('div'); e.innerHTML = `${testo}<em>+${num(p)}</em>`; if (grande) e.className = 'gr'; az.append(e); righe.push({ testo, e, t: grande ? 2.8 : 1.5, n: 1, p }); }
// every frame. frenesia: seconds left (0 = off)
export function puntiTick(dt, frenesia) {
  if (!run) return; if (run !== di) { di = run; prima = {}; mostrati = run.score; nTot.textContent = scritto = num(mostrati); combo = -1; fr = false; for (const r of righe) r.e.remove(); righe = []; el.classList.remove('fr'); att.classList.remove('on'); arr.classList.remove('on'); }
  const ora = frenesia > 0 && !run.over; if (ora && !fr) { frP = run.score; } if (ora !== fr) el.classList.toggle('fr', ora);
  for (const k in run.log) { if (k === 'frenesia') continue; const d = run.log[k] - (prima[k] || 0); if (d <= 0) continue; prima[k] = run.log[k]; let p = d; if (ora || fr) { run.score += d; run.log.frenesia = (run.log.frenesia || 0) + d; p = 2 * d; } if (NOMI[k] && !run.over) riga(NOMI[k], p); }
  if (fr && !ora) riga('Frenesia', run.score - frP, true); fr = ora;
  if (run.score !== mostrati) { const d = run.score - mostrati; if (d > 90 && !tot.classList.contains('su')) { rianima(tot, 'su'); setTimeout(() => tot.classList.remove('su'), 300); } mostrati = d < 3 ? run.score : mostrati + d * (1 - Math.exp(-dt * 9)); const s = num(mostrati); if (s !== scritto) nTot.textContent = scritto = s; }
  const c = run.combo; if (c !== combo) { cb.classList.toggle('on', c > 2); if (c > 2) { cN.textContent = c; if (c > combo) rianima(cI, 'su'); cI.style.setProperty('--c', c < 10 ? '#ffc93c' : c < 20 ? '#ff8a3c' : c < 40 ? '#ff5fa2' : '#8fd6ff'); } combo = c; } if (c > 2) cI.style.setProperty('--k', Math.max(0, Math.min(1, run.comboT / FINESTRA)).toFixed(3));
  righe = righe.filter(r => { r.t -= dt; if (r.t <= 0.25) r.e.classList.add('via'); if (r.t <= 0) r.e.remove(); return r.t > 0; });
}
// what protects or helps you now: id of the object, share of the time that is left (null: nothing)
export function attivo(id, k) { att.classList.toggle('on', !!id); if (id) { sfondo(att, id); att.style.setProperty('--k', k.toFixed(3)); } }
// an egg on its way to you: how many metres away (null: none)
export function arriva(d, rosso, t) { arr.classList.toggle('on', d !== null); if (d !== null) { sfondo(arr, rosso ? 'rosso' : 'uovo'); const k = Math.max(0, Math.min(1, 1 - d / 50)); arr.style.transform = `scale(${(0.72 + 0.4 * k + 0.07 * Math.sin(t * (8 + 14 * k))).toFixed(3)})`; } }
// at the end, in the list of the points
export function dettaglio() { const r = document.querySelector('#rDetail .rRows'); if (!r || !run) return; const fine = r.children[r.children.length - 2]; for (const [n, v, c] of [['Oggetti e parate', (run.log.usa || 0) + (run.log.para || 0) + (run.log.scia || 0), ''], ['Frenesia ×2', run.log.frenesia || 0, 'fr']]) if (v) { const a = document.createElement('span'), b = document.createElement('b'); a.textContent = n; b.textContent = num(v); a.className = b.className = c; r.insertBefore(a, fine); r.insertBefore(b, fine); } }
