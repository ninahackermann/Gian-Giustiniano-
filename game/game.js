import * as THREE from 'three';
import { pappagalliTick } from './pappagalli.js'; import { saliciTick } from './scimmie.js';
import { luceNubi, sfiocca } from './nubi.js'; import { giunglaTick } from './giungla.js'; import { baleneTick } from './balene.js'; import { mongolfiereTick, voloBot } from './mongolfiere_costa.js'; import { delfiniTick } from './pavone.js'; import { ninfeeTick, ninfeeTuffo } from './farfalle.js'; import { gocceDisegna, bagnaSchermo, asciuga } from './balene.js'; import { balza, balziTick, balzoAlto, balzoVerso, balzoPasso } from './rimbalzi.js';
import { dirupo, balzoDi, CUORE, vuoto, forma, incroci, ROAD_HW, isMobile, $, lerp, clamp, sstep, renderer, scene, camera, DS, pathAt, worldAt, project, roadY, heightAt, groundAt, chasmK, chasmChunk, CHASM, seaDip, pianuraRoma, THEME, setTheme, bordo, fossoK, sulPonte, MARE, inTunnel, inStairs, rotta, setRotta, ROMA_L, GFX, isStrada, setPad, GIRO, TOUR, tourI as tourSeg, useTheme, trackNow, lucePasso, LAB, CHITARRA } from './core.js';
import { SCENE, libera, ricorda, rendi, rendiFogli, RESTI } from './core.js';
import { gocceScena } from './balene.js';
import { soffioM, sbuffo } from './balene.js';
import { riflessiPronti, rispecchia } from './world.js';
import { luceTick } from './luce.js';
import { vistaTick, vistaPronta, vistaVia, vistaScorda, vistaConta } from './vista.js';
import { battito, battuta, cura, misura, misuraCambia, misuraConti, misuraVia, passoOra, passoSalva, reteConti, riprendi as rimetti } from './fluido.js';
import { segui, inViaggio, chiamate, conta, ferma as reteFerma } from './rete.js';
import { gemella, sciogli } from './lesto.js';
import { daVedere, daVedereUno, giaVisti, occhiata, occhiate, occhiateVia, occhiateQuante, nuova } from './occhiata.js';
import { aheadPronti, aheadSolo } from './paesaggi.js';
import { horizonSolo } from './strade.js';
import { peakAt, ahead, aheadTick } from './paesaggi.js'; import { uovoG, uovoM, luceNido } from './calopsite.js';
import { famigliaCarica, famigliaPronta, famiglia, suoniNido } from './famiglia.js';
import { colateTick, colateVia, colateVerso } from './colate.js';
import { fiumeTick, fiumePosa, fiumePiega, fiumeCorre, fiumeVerso, fiumeBot, fiumeQuota, fiumeSu, fiumeStato } from './fiume.js';
import { VIA as VERDE, verdePiuma, verdeDentro, verdeVolo, verdeRivale, verdeBot, verdeTick, verdePiega, verdeStato } from './fiume.js';
import { disgeloTick, disgeloPosa, disgeloPiega, disgeloVerso, disgeloQuota, disgeloSalto, disgeloVista, disgeloStato } from './disgelo.js';
import { cambLoad, cambPronto, cambPosa, cambVia, cambTick, cambVista, cambCerchio, cambGiu, cambStato, cambSpruzzi, cambBot, cambBotPiega, cambVerso, cambOcchio, cambUovo, cambPluf, cambPosto, inMare, MAR } from './cambriano.js';
import { vermeLoad, vermePronto, vermePosa, vermeVia, vermeTick, vermePiega, vermeVerso, vermeQuota, vermeVista, vermeVolo, vermeSguardo, vermeStato } from './verme.js';
import { temaDi, temaCarica, tema } from './nidi.js';
import { lavaR } from './strade.js'; import { lavaTick, fiammata } from './lava.js'; import { basaltoTick } from './basalto.js'; import { cuoreQui, cuoreLoad, cuorePosa, cuoreVia, cuoreTick, cuoreAmbiente, cuoreSfondo } from './cuore.js'; import { jazzLoad, jazzPronto } from './jazz.js'; import { vulcaniScoppio } from './vulcani.js'; import { bangLoad, bangPronto, bangPrepara, bangParte, bangTick, bangFine, bangDisegna, bangSalta } from './bigbang.js';
import { pastaLoad, pastaPronta, pastaPosa, pastaVia, pastaTick, pastaVarco, SFOGLIA, MAT, GNO } from './pasta.js';
import { rallenta, campoTempo, sottoScena } from './rianima.js'; // Origini: the time field of the laboratory
import { edenVarco } from './eden.js'; // Origini: round the mammoths that cross the road
import { giocoLoad, giocoVia, giocoTick, giocoFine, regole, regoleAperte, regoleLoad } from './giochi.js';
import { tavoloTick } from './tavolo.js'; // the card table
import { pokerParti } from './tavolo.js'; // 204: the poker with the feathers
import { coppieParti, ricordiParti } from './tavolo.js'; // 205: the pairs that fly away, 206: the game of memory
import { scuolaVia, scuolaTick, scuolaPrima, scuolaAccesa } from './scuola.js'; // the first race, guided
import { cinemaLoad, cinemaPronto, cinemaPosa, cinemaVia, cinemaTick, cinemaBuio } from './film.js';
import { aggira } from './ritmo.js'; import { striscione } from './valle.js'; import { mongoLoad, mongoPronta, mongoPosa, mongoVia, mongoTick } from './mongolfiere.js'; import { cade, dona, stellineTick, stellineVia, stellineSpegni, stellineProva, VALE } from './scintille.js'; import { bandaLoad, bandaPronta, bandaPosa, bandaVia, bandaTick } from './banda.js'; import { sognoLoad, sognoPronto, sognoPosa, sognoVia, sognoTick } from './sogno.js'; import { parataLoad, parataPronta, parataPosa, parataVia, parataTick, varco } from './parata.js'; import { vitaLoad, vitaPronto, vitaPosa, vitaVia, vitaTick, largo } from './vita.js'; import { balloLoad, balloPronto, balloPosa, balloVia, balloTick } from './ballo.js';
import { isolaLoad, isolaReady, isolaGoal, moloTick, guardiTick } from './isola.js';
import { acquaTick } from './acqua.js';
import { riflessiTick, setTourS, depthTick, chunks, CH, buildChunk, buildChunkSteps, boats, foamMat, water, floor, sky, clouds, sun, hemi, sunDir, waterU, swayU, applyTime, applyTimeK, setNotte, setCuore, TIMES, farHills, applyTheme, floorY } from './world.js';
import { createMusic } from './music.js'; import { createStrumenti, gradino } from './strumenti.js';
import { trampolino, inVolo, LUNGHI } from './salto.js';
import { salti } from './salti_pista.js';
import { tamburiVista, tamburiLancio } from './tamburi.js';
import { passiTick, passiStato } from './tamburi.js';
import { lavaggioTick, lavaggioStato } from './semafori.js'; // the City: the giant car wash
import { sipChiudi, sipApri, sipDice } from './sipario.js';
import { ripresaVia, ripresaSegna, ripresaCe, ripresaLeggi } from './sipario.js';
import './farfalle.js';
import { ondeTick, ondaPiega, ondaTira } from './onde.js';
import { geyserTick } from './geyser.js';
import { greggeTick } from './fune.js';
import { lanaTick, lanaVerso, lanaStato } from './mulino.js';
import { soffioniTick, soffioniVerso, soffioniStato } from './mulino.js';
import { fenicotteriTick, fenicotteriVerso, fenicotteriStato } from './pavone.js';
import { postaTick, postaVia, postaStato, postaPresi, POSTE } from './postina.js';
import { luceMix } from './core.js';
import { CELLA as CEL_M, NUCLEO as NUC_M } from './core.js';
import { cellulaPasso, cellulaLato, cellulaPoro, CELLA_MITI, CELLA_FILO, CELLA_SCALA } from './cellula.js';
import { giroTick, giroVia, BUSTE, luceFaro } from './giro.js';
import { neraTick } from './terranera.js';
import { farfalleTick, farfalleVola, farfalleVista, farfalleVerso, farfalleStato } from './farfalle.js';
import { funeTick } from './fune.js';
import { trenoTick } from './mulino.js';
import { fascioTick, spinta } from './mulino.js';
import { granchioTick, granchioVerso } from './granchio.js';
import { bottigliaTick, bottigliaVerso } from './bottiglia.js';
import { castelloTick, castelloVerso } from './castello.js';
import { stazioneTick, stazioneVerso } from './metropolitana.js';
import { dipingi } from './alberi.js';
import { lavora, lavoriTick, daDipingere, prepara as inCoda } from './core.js'; import { preparaStrade } from './world.js'; // long jobs, a few milliseconds a frame
import { dominoTick, dominoVerso } from './mulino.js';
import { ponteTick, ponteVerso, ponteVolo, ponteQ } from './ponte.js';
import { semaforiTick, semaforiVerso, semaforiVolo, direttaDopo } from './semafori.js';
import { luccioleTick } from './castello.js';
import { mulinoTick, mulinoVerso } from './mulino.js';
import { setCaldo } from './world.js';
import { setBuio, setGrotta } from './world.js';
import { inLucc, inMulino } from './core.js';
import { inCastello, inStazione } from './core.js';
import { aquiloniTick } from './mulino.js';
import { lianeTick, lianeVista, lianeCade, lianeStato } from './scimmie.js';
import { pergolaTick } from './scimmie.js';
import { vetrina, vetrinaVia } from './vetrina.js';
import { gruppo } from './menu.js';
import { acquarioTick, acquarioVerso, concaLargo, concaPiega, concaTira, vascaVolo } from './acquario.js'; import { concaK, concaY } from './core.js'; import { setVasca } from './world.js';
import { camaleonteTick, camaleonteVerso } from './camaleonte.js';
import { pavoneTick, pavoneVerso } from './pavone.js';
import { calonaTick, calonaVerso } from './calopsitona.js';
import { semiTick, semiOra, semiResto, semiVivi, semiStato } from './semi.js';
import { ruotaTick } from './semafori.js';
import { trafficoTick, trafficoVerso } from './traffico.js';
import { bisarcaTick } from './bisarca.js';
import { droniTick, reteColpo } from './semafori.js';
import { spettacoloTick, fuochiTick } from './spettacolo.js';
import { planataLoad, planataPronta, planataEntra, planataEsce, planataOn, planataTick, correntiVia, quota } from './planata.js'; import { valle, posaValle, deltaplano } from './volo.js'; import { nellaNube, aereiLoad, aereiPronti, arcipelago, aereiEntra, aereiEsce, aereiTick, posaIsole, aeroplano, urto, corsia } from './aerei.js';
import { romaLayout, romaLoad, romaReady, romaIntorno } from './roma.js';
import * as meta from './meta.js';
import { STEER_MAX, LEAN_MAX } from './ruote.js';
import { carU, timeU, air, airTick } from './strade.js';
import { rumoriVia, rumoriAccesi, rumoriPer, rumoriFermi, rumoriCura, rumoriStato, rumore, anello, durata, alPosto, pronto as sonoro } from './rumori.js';
import { villaLoad, villaPronta, villaPosa, villaVia, villaTick, villaLuce , villaLato } from './villa.js'; import { setStanza } from './world.js';
import './dolci_omini.js'; // the gingerbread men (they hook themselves into dolci.js)
import './dolci_omini.js'; // the giant doughnuts
import './dolci_valle.js'; // the valley of chocolate: the falls and the arch
import { hanselFilm, hanselCam, hanselSole } from './hansel.js'; // Hansel and Gretel along the sweets course: the film before its start, the ride on our kart
import { dolciLoad, dolciPronta, dolciPosa, dolciVia, dolciTick, dolciLuce, dolciVarco } from './dolci.js';
import { saltiTick as villaSalti, voloLenzuolo, urtiVerso, vistaPiccola } from './villa_salti.js';
import { indagineTick, armaVerso } from './villa_indagine.js';
import { storiaTick, storiaVerso, rimbalza } from './villa_storia.js';
import { cittaLoad, cittaPronta } from './arena_citta.js';
import { arena, PESI as PESI_ARENA } from './arena.js'; // the battle of the eggs
import { libroLoad, libroPronto, libroPosa, libroVia, libroTick, libroLuce, libroVarco } from './libro.js'; import { setFiaba } from './world.js';
import { sabbiaLoad, sabbiaPronta, sabbiaPosa, sabbiaVia, sabbiaTick, frenaSabbia, sabbiaUovo, sabbiaVarco, tempestaK, raffica } from './sabbia.js'; import { sabbieK, SABBIE, DUNE } from './core.js'; import { setBufera } from './world.js';
import { neveLoad, nevePronta, nevePosa, neveVia, neveTick, neveVarco, neveUovo } from './ghiaccio.js'; import { geloK } from './core.js';
import './pinguini.js';
import { golVerso, golVista, golStato, lontaniDi, ghirlandeTick, ghirlandePara, ghirlandeVia, ghirlandeStato, stormoVola, stormoVia, doniPronti, doniVia, doniTick, doniUsa, portato, doniStato } from './gol.js'; // (the snowball and its goal; the flock that lifts the kart and the gifts on the road; the garlands of the Costa)
import { dueLoad, duePronta, duePosa, dueVia, dueTick, dueVarco, muroGiara, voloTappeto } from './deserto_due.js'; // the Desert: rugs, jar, vases, scarab
import { ossaLoad, ossaPronte, ossaPosa, ossaVia, ossaTick, taglio, frenaOssa, ossaRivale } from './ossa.js'; // the Desert: the whale
import { vieDentro, vieRivale, casaVolo } from './dolci_vie.js'; // the witch's house: up, down, or through the shelf
import { mano, appoggia, posa, stacca, leggi, deriva, linea, chiede, muso, prua } from './derapata.js';
import { scintilleTick, scintilleVia, cerchio } from './scintille.js';
import { capoLuce, capoRiflette, capoVerso, capoLoad, capoPronta, capoPosa, capoVia, capoTick, capoVista, capoVarca, capoOra, capoSu, capoGira, capoTempo } from './capovolta.js';
import { sagoma, semplifica, fantasmaM, ombraM, soloOmbra, lontanoM, snella, fondi } from './leggero.js';
import { razzaDi } from './razze.js';
import { sfuma, svanisce, resta, scambia, veloMare, veloTick, veloStato } from './velo.js';
import { compagnieTick, compagnieVia, compagnieConta, compagnieAccese } from './compagnie.js';
import { ossature, ossa, ossatureVia } from './ossatura.js';
import { molla, passetto, segue, indietro, scalino, giravolta, sobbalzo, assetto, assettoVia, regolare } from './moto.js';
import { rivaliVia, rivaliEsito, rivalePasso, rivaleScatta, rivaleCubo, rivaleCorsia, rivalePiastra, rivalePosa, rivaleVeste, rivaliPrima, rivaliDopo, rivaliNiente, rivaleTurbo, rivaliStato } from './rivali.js';
import { ITEMS, oggetto, pesca, icone, mostra, rulli, filaCubi, cubiTick, apriCubo, apertoTick, pezzo, mira, miraG, giostra, speedfly, fischioG, fischioVia, fischioCorre } from './oggetti.js'; import { abilita } from './abilita.js'; import { scattiVia, scattiDopo, posaVista, nuovaGara, cartolina } from './scatti.js'; import { puntiTick, segna, attivo, arriva, dettaglio } from './punti.js';
import { setKart, vagoneSu, kartMove, kartDritte, dogHead, kartTick, buddyTick, sidecar, LEG_H, loadCharacterModels, bake, bakePassi, poseLegs, chick, plumpCockatiel, cockatiel, RARE_BIRDS, car, body, wheels, steeringWheel, flames, driver, passenger, poseArms, birds, dolphins, emit, updateParts, makeMillet, makePad, padTex, paint, makeGoal, makeNest, extraBirds, RAMP, makeRival, makeGlider, dolphin, makeBot, luccicaT } from './actors.js';

const showErr = m => { const e = $('err'); e.style.display = 'block'; e.textContent = 'Errore: ' + m; };
addEventListener('error', e => showErr(e.message));

// ---------- audio ----------
let AC = null, eng = null, soundOn = localStorage.getItem('pulli_snd') !== '0', music = null, strum = null, musV = 1, silentEl = null;
// Impostazioni: music and sound effects can be switched off on their own
let musicOn = localStorage.getItem('pulli_mus') !== '0', sfxOn = localStorage.getItem('pulli_sfx') !== '0';
// iPhone: Web Audio is muted by the silent switch unless the page also plays a media element,
// and the audio session is "playback". Both happen on the first touch.
function silentWav() { const n = 4410, b = new ArrayBuffer(44 + n * 2), v = new DataView(b), w = (o, s) => [...s].forEach((c, i) => v.setUint8(o + i, c.charCodeAt(0)));
  w(0, 'RIFF'); v.setUint32(4, 36 + n * 2, true); w(8, 'WAVE'); w(12, 'fmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, 44100, true); v.setUint32(28, 88200, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); w(36, 'data'); v.setUint32(40, n * 2, true);
  return URL.createObjectURL(new Blob([b], { type: 'audio/wav' })); }
// the song follows who is in the car; with nobody special, it follows the landscape
/* every course has its own recorded piece; with a themed look in the car the piece of the character and the piece of the course take turns, one race each (the character begins) */
const BRANI = { spy: 'spia', magic: 'libro', hero: 'vulcano', mystic: 'deserto', celtic: 'faro', pirate: 'faro', space: 'citta', funky: 'isola', cute: 'giro', lounge: 'costa' }, SUOI = ['jazz', 'libro', 'villa', 'dolci', 'capovolta', 'arena', 'sala', 'artico']; let gareM = 0;
const songOf = () => { if (AEREI()) return 'cine'; if (THEME === 'sala') return 'dolci'; if (THEME === 'artico') return goalSec === 209 ? 'nidi' : 'neve'; const mia = GIRO ? 'giro' : THEME === 'coast' ? 'costa' : THEME, t = SUOI.includes(mia) || !(gareM % 2) ? '' : meta.musicTheme(); return t ? BRANI[t] || t : mia; };
function unlockAudio() {
  try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; } catch (e) {}
  if (!silentEl) { try { silentEl = new Audio(silentWav()); silentEl.loop = true; silentEl.setAttribute('playsinline', ''); silentEl.volume = 0.01; } catch (e) {} }
  if (silentEl && silentEl.paused) silentEl.play().catch(() => {});
  initAudio(); if (AC && AC.state !== 'running') AC.resume().catch(() => {});
  if (music && !music.name && ['menu', 'count', 'race', 'gioco'].includes(phase)) music.play(phase === 'menu' ? 'menu' : 'race', songOf()); // (at the nest it stays silent: there the mother whistles)
}
for (const ev of ['pointerdown', 'touchend', 'keydown', 'click']) addEventListener(ev, unlockAudio, { capture: true });
// the buttons of the menus answer with a small knock
document.addEventListener('click', e => { if (phase === 'race' || phase === 'count') return; const b = e.target.closest?.('button, [role="switch"], [data-id]'); if (b && !b.disabled) suona(b.matches('#go, #toModes') ? 'conferma' : /back|indietro|chiudi|close/i.test(b.id + ' ' + b.className) ? 'indietro' : 'tocco', 0.5); }, true);
document.addEventListener('visibilitychange', () => { if (!AC) return; if (document.hidden) AC.suspend(); else AC.resume(); });
function initAudio() {
  if (AC) return;
  try {
    AC = new (window.AudioContext || window.webkitAudioContext)();
    const master = AC.createGain(); master.gain.value = 0.5; const uwLP = AC.createBiquadFilter(); uwLP.type = 'lowpass'; uwLP.frequency.value = 20000; master.connect(uwLP); uwLP.connect(AC.destination);
    const fx = AC.createGain(); fx.gain.value = sfxOn ? 1 : 0; fx.connect(master); const mus = AC.createGain(); mus.gain.value = musicOn ? 1 : 0; mus.connect(master);
    const lp = AC.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 500; lp.connect(fx);
    const eg = AC.createGain(); eg.gain.value = 0.045; eg.connect(lp);
    const o1 = AC.createOscillator(); o1.type = 'sawtooth'; const o2 = AC.createOscillator(); o2.type = 'square'; o1.connect(eg); o2.connect(eg); o1.start(); o2.start();
    const nb = AC.createBuffer(1, AC.sampleRate * 3, AC.sampleRate), d = nb.getChannelData(0); let l = 0; for (let i = 0; i < d.length; i++) { l = (l + 0.02 * (Math.random() * 2 - 1)) / 1.02; d[i] = l * 3.5; }
    const ns = AC.createBufferSource(); ns.buffer = nb; ns.loop = true; const ng = AC.createGain(); ng.gain.value = 0.22; ns.connect(ng); ng.connect(fx); ns.start();
    const lfo = AC.createOscillator(); lfo.frequency.value = 0.12; const lg = AC.createGain(); lg.gain.value = 0.14; lfo.connect(lg); lg.connect(ng.gain); lfo.start();
    const wb = AC.createBuffer(1, AC.sampleRate, AC.sampleRate), wd = wb.getChannelData(0); for (let i = 0; i < wd.length; i++) wd[i] = Math.random() * 2 - 1;
    const ws = AC.createBufferSource(); ws.buffer = wb; ws.loop = true; const bp = AC.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = 2400; bp.Q.value = 8; const sg = AC.createGain(); sg.gain.value = 0; ws.connect(bp); bp.connect(sg); sg.connect(fx); ws.start();
    const cf = AC.createBiquadFilter(), cg = AC.createGain(); cf.type = 'lowpass'; cf.frequency.value = 900; cg.gain.value = 0; ws.connect(cf); cf.connect(cg); cg.connect(fx); // the roar of the waterfall
    const eco = AC.createDelay(0.6), ecoF = AC.createGain(), ecoL = AC.createBiquadFilter(), ecoW = AC.createGain(); eco.delayTime.value = 0.21; ecoF.gain.value = 0.42; ecoL.type = 'lowpass'; ecoL.frequency.value = 2600; ecoW.gain.value = 0; uwLP.connect(eco); eco.connect(ecoL); ecoL.connect(ecoF); ecoF.connect(eco); ecoL.connect(ecoW); ecoW.connect(AC.destination); // the echo of a cave
    eng = { bp, o1, o2, lp, master, sg, uwLP, fx, mus, wb, cg, ecoW }; master.gain.value = soundOn ? 0.5 : 0;
    const sfx = AC.createGain(); sfx.gain.value = 1; sfx.connect(master); eng.sfx = sfx; eng.canto = AC.createGain(); eng.canto.connect(fx);
    Object.assign(eng, { ng, lg, eg }); rumoriVia(AC, fx, soundOn && sfxOn);
    music = createMusic(AC, mus); strum = createStrumenti(AC, fx);
  } catch (e) { AC = null; }
}
const suona = (n, v, r, p, f) => !!(AC && soundOn && sfxOn) && rumore(n, v, r, p, f); // our own sounds (rumori.js); false until they have arrived
function beep(f0, f1, dur, vol = 0.06, type = 'sine') {
  if (!AC || !soundOn || !sfxOn || alPosto(f0, f1, dur, vol, type)) return; const t = AC.currentTime, o = AC.createOscillator(), g = AC.createGain(); o.type = type;
  o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + dur);
  g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + 0.015); g.gain.linearRampToValueAtTime(0, t + dur); o.connect(g); g.connect(eng.fx); o.start(t); o.stop(t + dur + 0.02);
}
// a breath of air or of fire: noise through a filter that closes
function soffio(vol, dur, f0, f1 = f0 * 0.4) { if (!AC || !soundOn || !sfxOn || !eng?.wb) return; const t = AC.currentTime, n = AC.createBufferSource(), f = AC.createBiquadFilter(), g = AC.createGain(); n.buffer = eng.wb; n.loop = true; f.type = 'lowpass'; f.frequency.setValueAtTime(f0, t); f.frequency.exponentialRampToValueAtTime(f1, t + dur); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + Math.min(0.12, dur * 0.3)); g.gain.linearRampToValueAtTime(0, t + dur); n.connect(f); f.connect(g); g.connect(eng.fx); n.start(t); n.stop(t + dur + 0.03); }
const chirp = () => { if (suona(['cip1', 'cip2', 'cip3'], 0.36, 0.92 + 0.2 * Math.random())) return; const f = 2200 + Math.random() * 1400; beep(f, f * 1.35, 0.1); setTimeout(() => beep(f * 1.2, f * 0.9, 0.12), 120); };

// ---------- input ----------
const keys = {}, pad = {};
let timeIdx = 0, camMode = 0, started = false;
const CAMS = ['Dietro', 'Frontale', 'Laterale', 'Calopsita'];
const cycleCam = () => { camMode = (camMode + 1) % CAMS.length; flash('Visuale: ' + CAMS[camMode], '#ffffff'); };
const cycleTime = () => {}; let dayK = 0, dayKShown = -1; // the day goes by on its own: morning at the start, sunset over the sea at the nest
const toggleSound = () => { soundOn = !soundOn; localStorage.setItem('pulli_snd', soundOn ? '1' : '0'); $('bSnd').classList.toggle('mute', !soundOn); $('sndHome').classList.toggle('off', !soundOn); unlockAudio(); if (eng) eng.master.gain.value = soundOn ? 0.5 : 0; rumoriAccesi(soundOn && sfxOn); flash(soundOn ? 'Audio acceso' : 'Audio spento', '#ffffff'); };
$('bSnd').classList.toggle('mute', !soundOn); $('sndHome').classList.toggle('off', !soundOn);
$('sndHome').onclick = e => { e.stopPropagation(); toggleSound(); };
// ---- Impostazioni ----
// how far the finger has to travel for the same turn: 'dolce' (long), 'normale', 'pronta' (short)
let SENS = ['dolce', 'pronta'].includes(localStorage.getItem('pulli_sens')) ? localStorage.getItem('pulli_sens') : 'normale';
const sensK = () => ({ dolce: 1.4, normale: 1, pronta: 0.7 })[SENS];
const segnaSens = () => { for (const b of document.querySelectorAll('.setSens button')) b.classList.toggle('sel', b.dataset.v === SENS); }; segnaSens();
for (const b of document.querySelectorAll('.setSens button')) b.onclick = () => { SENS = b.dataset.v; localStorage.setItem('pulli_sens', SENS); segnaSens(); };
function renderSettings() {
  for (const b of document.querySelectorAll('#setGfx button')) b.classList.toggle('sel', b.dataset.v === GFX);
  for (const [id, k] of [['setMus', musicOn], ['setSfx', sfxOn], ['setFan', fantasmaOn], ['setMis', misura.on]]) { $(id).classList.toggle('sel', k); $(id).setAttribute('aria-checked', k); } }
for (const b of document.querySelectorAll('#setGfx button')) b.onclick = () => { if (b.dataset.v === GFX) return; localStorage.setItem('pulli_gfx', b.dataset.v); localStorage.setItem('pulli_back', 'settings'); location.reload(); }; // the new graphics need a restart
$('setMus').onclick = () => { musicOn = !musicOn; localStorage.setItem('pulli_mus', musicOn ? '1' : '0'); if (eng) { eng.mus.gain.cancelScheduledValues(AC.currentTime); eng.mus.gain.value = musicOn ? musV : 0; } renderSettings(); };
$('setSfx').onclick = () => { sfxOn = !sfxOn; localStorage.setItem('pulli_sfx', sfxOn ? '1' : '0'); if (eng) eng.fx.gain.value = sfxOn ? 1 : 0; rumoriAccesi(soundOn && sfxOn); renderSettings(); };
addEventListener('keydown', e => {
  if (['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Space'].includes(e.code)) e.preventDefault();
  if (!keys[e.code]) { if (e.code === 'KeyC') cycleCam(); if (e.code === 'KeyT') cycleTime(); if (e.code === 'KeyM') toggleSound(); if (phase === 'menu' && e.code === 'Enter') { const sc = $('start').dataset.screen; if (sc === 'title') $('toModes').click(); else if (sc === 'modes') $('go').click(); } if (phase === 'race' && (e.code === 'KeyE' || e.code === 'KeyX')) useItem(0); if (phase === 'race' && e.code === 'KeyQ') useItem(2); if (st.air && ['Space', 'ArrowUp', 'KeyW'].includes(e.code)) doTrick(); }
  keys[e.code] = true;
});
addEventListener('keyup', e => { keys[e.code] = false; });
addEventListener('blur', () => { for (const k in keys) keys[k] = false; for (const k in pad) pad[k] = false; });
$('slots').addEventListener('pointerdown', e => { e.stopPropagation(); useItem(0); });
$('bTime').style.display = 'none'; $('bSnd').onclick = toggleSound;
// ---- kart-style start: 3, 2, 1, VIA! — hold during "2" for a rocket start ----
let phase = 'menu', countT = 0, holdFrom = -1, stall = 0, lastNum = -1;
const touches = new Set();
addEventListener('pointerdown', e => { if (phase === 'count') touches.add(e.pointerId); });
addEventListener('pointerup', e => touches.delete(e.pointerId));
addEventListener('pointercancel', e => touches.delete(e.pointerId));
const holdingStart = () => touches.size > 0 || keys.ArrowUp || keys.KeyW || keys.Space;
function showCount(t, col) { if (AEREI()) col = '#1d1a16'; const c = $('count'); c.textContent = t; c.style.color = col; c.classList.remove('pop'); void c.offsetWidth; c.classList.add('pop'); }
// on a weak line the race waits for the whole course, and the button says how much of it is here. When nothing is travelling any more it begins by itself (rete.js)
let attende = null, prontaRete = false; const lasciaPista = () => { const A = attende; if (!A) return; attende = null; clearTimeout(A.id); if (A.luce) A.luce.release().catch(() => {}); const b = $('go'); b.disabled = false; b.textContent = A.t; b.classList.remove('arriva'); };
function aspettaPista() { const b = $('go'), A = attende = { t: b.textContent, n: 0, t0: performance.now(), id: 0, luce: null, conta: conta(goalSec) }; b.disabled = true; b.classList.add('arriva'); unlockAudio(); sayAloud(' ', 'f', 0); if (navigator.wakeLock) navigator.wakeLock.request('screen').then(l => { if (attende === A) A.luce = l; else l.release(); }).catch(() => {}); // the phone must not fall asleep while it waits
  const guarda = () => { if (attende !== A) return; const da = performance.now() - A.t0, muta = navigator.onLine === false ? 5000 : 45000, morta = da > muta && reteFerma() > muta;
    A.n = inViaggio(goalSec, da < 25000) ? 0 : A.n + 1; if (A.n > 1 || morta) { lasciaPista(); if (morta) meta.toast('Internet non risponde: si parte con quello che è già qui'); prontaRete = true; $('go').onclick(); return; } /* (after half a minute the nest can come by itself: it is needed at the end) */
    const p = A.conta(); b.textContent = 'Scarico la pista…' + (p ? ' ' + p + '%' : ''); b.style.setProperty('--p', p + '%'); A.id = setTimeout(guarda, 120); }; guarda(); }
// everything the chosen course needs, asked for together
function chiediPista() { const k = goalSec, S = (p, n) => { segui(p, k); p.catch(e => console.warn(n, e)); }; if (VOLO()) S(AEREI() ? aereiLoad() : planataLoad(), 'Volo'); if (meta.GIOCHI[k] && !UOVA()) S(giocoLoad(k), 'Gioco'); if (VOLO() || meta.GIOCHI[k]) S(regoleLoad(), 'Regole'); chiamate('sempre'); chiamate(k); if (!STANZE[k]) fetchRoma(); if (THEME === 'jazz' && !GIRO && music) for (const p of [music.prepara('jazz'), strum && strum.prepara()]) if (p) segui(p, k, true); }
$('go').onclick = () => {
  if (phase !== 'menu') return;
  if (cambio) cambiaPista(); if (CARTE[goalSec]) { lasciaPista(); unlockAudio(); CARTE[goalSec](TAVOLO); return; } /* (nothing of a course is needed there) */
  if (!ancora && !prontaRete && !window.__ts) { chiediPista(); if (!VOLO() && !meta.GIOCHI[goalSec]) chiamaFamiglia(); if (inViaggio(goalSec)) { aspettaPista(); return; } } prontaRete = false;
  if (meta.GIOCHI[goalSec] && !UOVA()) { giocoParti(); return; }
  if (UOVA()) { if (!cittaPronta()) { const b = $('go'); if (b.disabled) return; const t = b.textContent; b.disabled = true; b.textContent = 'Accendo la città…'; unlockAudio(); cittaLoad().then(() => { b.disabled = false; b.textContent = t; if (UOVA() && phase === 'menu') $('go').onclick(); }).catch(e => { console.error('Arena', e); b.disabled = false; b.textContent = t; meta.toast('La città non si è caricata: riprova', 'rgba(224,53,43,.92)'); }); return; } arenaCura(0.001); arena.finisci(); arena.inizia(ARENA); posNow = 1; $('posN').textContent = '1°'; }
  if (VOLO() && !(AEREI() ? aereiPronti() : planataPronta())) { const b = $('go'); if (b.disabled) return; const t = b.textContent; b.disabled = true; b.textContent = AEREI() ? 'Scaldo i motori…' : 'Preparo la valle…'; unlockAudio(); (AEREI() ? aereiLoad() : planataLoad()).then(() => { b.disabled = false; b.textContent = t; if (VOLO() && phase === 'menu') $('go').onclick(); }).catch(e => { console.error('Planata', e); b.disabled = false; b.textContent = t; meta.toast((AEREI() ? 'La pista' : 'La valle') + ' non si è caricata: riprova', 'rgba(224,53,43,.92)'); }); return; }
  bangOra = THEME === 'vita' && !GIRO && !VOLO() && !ancora; dopoBang = false;
  if (bangOra && !bangPronto() && !bangAtteso) { const b = $('go'); if (b.disabled) return; const t = b.textContent, va = () => { if (bangAtteso) return; bangAtteso = true; b.disabled = false; b.textContent = t; if (phase === 'menu') $('go').onclick(); }; b.disabled = true; b.textContent = 'Accendo il Big Bang…'; unlockAudio(); bangLoad().then(va, va); setTimeout(va, 7000); return; } bangAtteso = false; if (bangOra) bangPrepara(renderer);
  st.volRoll = false; if (VOLO()) { setRotta(AEREI() ? arcipelago() : valle()); if (AEREI()) { aereiEntra(); tuttiInAereo(true); } else planataEntra([water, floor, farHills]); for (const [, g] of chunks) dropChunk(g); chunks.clear(); boats.length = 0; pathAt(st.s, tmp); const w = worldAt(st.s, st.u); st.h = tmp.h; st.x = w.x; st.z = w.z; st.y = roadY(st.s); camYaw = st.h; }
  placeGoal(); $('result').classList.add('hide');
  // cinematic intro first: a crane shot from above, the two turn round and introduce themselves, a little pre-race tune
  phase = 'intro'; introT = ancora ? 7.5 : UOVA() ? 3.4 /* no small talk: the town from above, and three pictures that say what one plays for */ : 0; greet = null; firstCam = true; turnTimer = 99; pTurn = null; pTurnTimer = 99; chat = null; chatT = 20;
  introVia = false; if (!ancora && (VOLO() || UOVA())) regole(goalSec, suona).then(si => { if (phase !== 'intro') return; if (si) introVia = true; else resetRace(true); });
  compagnieVia();
  vistaVia(); sgombera(); scalda(); rumoriPer();
  gareM++; unlockAudio(); if (music) { music.prepara(songOf()); if (bangOra && bangPronto()) music.stop(); else if (ancora) music.stop(); else music.play('intro'); } rivalStart(); sayAloud(' ', 'f', 0); // wakes the speech voice up inside the tap (iPhone)
  if (!VOLO() && !UOVA() && !RIP) scuolaVia(meta.profile.stats.races);
  if (UOVA()) { if (meta.run) meta.run.over = true; } /* (a game, not a race: no missions, no records) */ else meta.startRun({ sec: goalSec, track: trackNow(), daily: dailyRun }); preparaLeggero(); sagomaLontana(); stormoLeggero(); stormoConta(); startGhost(); placeGold(); doniPronti(); if (VOLO()) placeSky(); nidiPronti(); if (!UOVA()) meta.showObjectives(!ancora && !VOLO());
  manual = localStorage.getItem('pulli_drive') === 'manual'; st.stalled = false; st.rehold = 0; $('manTip').style.display = 'none';
};
// the two games with the eggs (giochi.js): out at sea, off the Costa. The race stands still, everything else goes on living
let gioco = null; const SALA = () => !!(gioco && gioco.libero), GUIDO = () => SALA() && gioco.guida; /* a game in which one drives the kart, but on no road (vassoio.js): the hand, the drift, the sparks and the turbo are those of the courses; where the kart goes is up to the game */
const GIO = { renderer, get st() { return st; }, get manuale() { return manual; }, suona: (...a) => suona(...a), festa_: (t = 1.2) => { cheerT = Math.max(cheerT, t); }, botta: k => { st.shake = Math.max(st.shake || 0, k); }, stanza: q => { setStanza(q); if (q) { applyTimeK(0); dayK = dayKShown = 0; } }, turbi: (...t) => { DRIFT_T.splice(0, 3, ...t); }, molla: () => { st.drift = st.dDir = st.charge = st.center = st.presa = st.holdT = st.freddo = 0; st.dSave = null; }, riparti: v => { st.v = v; st.slip = st.slipV = 0; }, ferma: () => { GIO.molla(); tp.id = null; tp.steer = 0; tp.linea = false; st.uv = st.boost = 0; }, musica: k => { if (music) music.duck(k); }, prima: () => { firstCam = true; },
  get car() { return car; }, get glider() { return glider; }, get bots() { return bots; }, get classe() { return classe; }, get scene() { return scene; }, get camera() { return camera; }, get auto() { return window.__auto; }, get dito() { return tp.id !== null; }, get tasto() { return keys.Space || keys.ShiftLeft || keys.ShiftRight || keys.KeyZ; }, derapa: d => { if (!st.drift) startDrift(d); }, get keys() { return keys; }, beep, soffio, emit, buzz: ms => buzz(ms), chirp: () => chirp(), ding: () => ding(), premio: n => meta.premio(n),
  luce(g, x, z) { const p = g.localToWorld(new THREE.Vector3(x, 0, z)); sun.position.copy(p).addScaledVector(sunDir, 150); sun.target.position.copy(p); sun.target.updateMatrixWorld(); }, motore(v) { st.v = v; }, festa() { cheerT = 3; if (!suona('traguardo', 0.62)) [523, 659, 784, 1047].forEach((f, i) => setTimeout(() => beep(f, f, 0.22, 0.09, 'triangle'), i * 120)); }, triste() { [392, 349, 311, 262].forEach((f, i) => setTimeout(() => beep(f, f, 0.26, 0.08, 'triangle'), i * 170)); },
  esci(ancora) { if (ancora && gioco?.inizia) { gioco.inizia(); return; } const n = goalSec; st.v = 0; resetRace(false); if (ancora && meta.GIOCHI[n]) setTimeout(() => giocoParti(true), 30); } };
// the table of the cards (poker.js) opens over the menu: no course is laid, and while one plays only the croupier is drawn
const CARTE = { 204: pokerParti, 205: coppieParti, 206: ricordiParti }, TAVOLO = { renderer, scene, get profile() { return meta.profile; }, premio: n => meta.premio(n), regole: () => regole(goalSec, suona), suona: (...a) => suona(...a), soffio: (...a) => soffio(...a), beep: (...a) => beep(...a), chirp: () => chirp(), ding: () => ding(), buzz: m => buzz(m), festa: () => { if (!suona('festa', 0.6)) GIO.festa(); }, musica(su) { if (!music) return; if (su) { music.prepara('villa'); music.play('race', 'villa'); } else music.play('menu'); }, fine() { firstCam = true; renderDist(); meta.renderProfile(); } };
const STANZE = { 203: 'sala', 207: 'artico', 208: 'artico', 209: 'artico' }; // the games that are played in a world of their own
function giocoParti(dritto) { const b = $('go'); if (b.disabled || phase !== 'menu') return; const t = b.textContent, n = goalSec, stanza = STANZE[n], su = () => { b.disabled = false; b.textContent = t; }; b.disabled = true; b.textContent = n === 203 ? 'Scaldo la cioccolata…' : n === 208 ? 'Rompo il ghiaccio…' : n === 207 ? 'Liscio il ghiaccio…' : n === 209 ? 'Preparo i nidi…' : 'Preparo le uova…'; unlockAudio();
  giocoLoad(n).then(() => { su(); if (phase !== 'menu' || goalSec !== n) return; for (const [, g] of chunks) dropChunk(g); chunks.clear(); boats.length = 0; $('result').classList.add('hide'); if (stanza) { setTheme(stanza); applyTheme(stanza); manual = localStorage.getItem('pulli_drive') === 'manual'; raceT = 0; preparaLeggero(); stormoConta(); }
    st.s = 2100; st.u = 0; pathAt(st.s, tmp); const w = worldAt(st.s, 0); st.h = tmp.h; st.x = w.x; st.z = w.z; st.y = roadY(st.s); phase = 'gioco'; updateChunks(true); gioco = giocoVia(n, GIO); firstCam = true; if (!dritto) regole(n, suona).then(si => { if (!si && gioco) GIO.esci(false); }); giocoTick(gioco, 0.001, GIO); sgombera(); scalda(); rumoriPer(); if (music) music.play('race', songOf()); }).catch(e => { console.error('Gioco', e); su(); meta.toast('Il gioco non si è caricato: riprova', 'rgba(224,53,43,.92)'); }); }
// the same course once more, at once: the picture closes, the course is laid again behind it, and it opens a moment before the countdown. No menu and no small talk
let ancora = false; async function daCapo() { if (gioco?.inizia) { setPause(false); gioco.inizia(); return; } if (ancora || phase === 'menu' || phase === 'gioco' && !UOVA()) return; ancora = true; const d = dailyRun; unlockAudio(); if (music) music.duck(0.15);
  try { await sipChiudi(); $('rMore').classList.add('hide'); setPause(false); resetRace(false); dailyRun = d; $('go').onclick(); await new Promise(ok => { const t0 = performance.now(), guarda = () => { if (!scaldando || performance.now() - t0 > 6000) ok(); else setTimeout(guarda, 30); }; setTimeout(guarda, 60); }); } catch (e) { console.error('Ancora', e); }
  if (phase === 'menu') { document.body.classList.remove('sipario'); ancora = false; } if (music) music.duck(1); sipApri(); }
// a race broken off by a new loading of the page (ripresa.js). What is worth remembering, and how the race is laid again: behind the curtain, at that metre, standing still under the pause. Whoever plays takes it up with a touch, and the countdown goes 3, 2, 1
let RIP = null; const appunto = () => { const r = meta.run || {}, n = {}; for (const k in r) if (typeof r[k] === 'number') n[k] = r[k];
  return { c: goalSec, g: dailyRun ? 1 : 0, s: +st.s.toFixed(1), u: +st.u.toFixed(2), t: +raceT.toFixed(2), k: st.seeds, x: st.stelle, o: frenzyT > 0 ? [] : slots.map(q => q ? q.id : 0), b: bots.map(b => [+(b.s - st.s).toFixed(1), +b.u.toFixed(1)]), r: n, l: r.log, m: (r.missions || []).map(q => [q.id, q.done ? 1 : 0]) }; };
const inStrada = () => !(st.air || st.glide || st.fly || st.crest || st.tg || st.hopY > 0.15 || st.rampY > 0.05 || st.spin > 0) && raceT > 4 && st.s > 120 && st.s < sGoal - 80 && !vuoto(st.s) && !balzoDi(st.s, 25);
async function ripiglia() { if (window.__ts || VOLO() || meta.GIOCHI[goalSec] || UOVA() || !ripresaCe(goalSec)) return; ancora = true; const dorme = ms => new Promise(ok => setTimeout(ok, ms));
  try { await sipChiudi(); const R = await ripresaLeggi(goalSec); if (R && phase === 'menu') {
      chiediPista(); chiamaFamiglia(); const quanta = conta(goalSec); for (const t0 = performance.now(); ;) { const q = performance.now() - t0; if (!inViaggio(goalSec, q < 25000) || q > 20000 && reteFerma() > 20000) break; if (q > 900) { const p = quanta(); sipDice('Riprendo la gara…' + (p ? ' ' + p + '%' : '')); } await dorme(120); }
      const HB = Math.max(1, bordo(R.s) - 2); Object.assign(st, { s: R.s, u: clamp(R.u, -HB, HB), v: 0, seeds: R.k, stelle: R.x || 0, air: false, glide: false, hopY: 0, hopV: 0 }); st.vrPrev = undefined; { const w = worldAt(st.s, st.u); pathAt(st.s, tmp); st.h = tmp.h; st.x = w.x; st.z = w.z; st.y = roadY(st.s); camYaw = st.h; } firstCam = true; for (const [, g] of chunks) dropChunk(g); chunks.clear(); updateChunks(true);
      RIP = R; dailyRun = !!R.g; $('go').onclick();
      bots.forEach((b, i) => { const q = R.b[i]; if (q) { b.s = clamp(st.s + q[0], 30, sGoal - 20); b.u = clamp(q[1], -HB, HB); } }); posNow = 1 + bots.filter(b => b.s > st.s).length; $('posN').textContent = posNow + '°';
      if (meta.run) { Object.assign(meta.run, R.r, { log: R.l || {} }); for (const q of meta.run.missions) if ((R.m || []).some(z => z[0] === q.id && z[1])) q.done = true; } slots = [0, 1, 2].map(i => R.o[i] ? oggetto(R.o[i]) || null : null); renderSlots(); $('seedN').textContent = st.seeds; renderStars();
      for (const t0 = performance.now(); performance.now() - t0 < 30000 && (scaldando || phase === 'intro');) await dorme(40); await dorme(600); if (phase === 'count') { RIP.pronta = true; setPause(true); } } } catch (e) { console.error('Ripresa', e); }
  if (phase === 'menu') { document.body.classList.remove('sipario'); ancora = false; RIP = null; } else if (RIP) RIP.pronta = true; sipApri(); }
let introT = 0, introVia = false /* the rules have been read */; const filmDolci = () => dolciOn && phase === 'intro' && hanselFilm(introT); // the sweets course has a little film of its own before the start
function updateIntro(dt) {
  if (regoleAperte()) { introT = Math.min(introT + dt, UOVA() ? 4.6 : 1.3); return; } introT += dt * (introVia ? 3.6 : 1); if (dopoBang && introT > 1.9) introT = Math.max(introT, 7); // after the Big Bang there is no small talk: down from the sky and ready to go
  if (introT >= 1.9 && introT < 3 && !greet && !introVia && !UOVA() && !filmDolci()) { greet = { t: 0 }; turnState = { t: 0, dur: 2.9 }; const [d, p] = meta.greetings(); $('sayD').textContent = d; $('sayP').textContent = p; } // written greetings only, no voice
  if (introT >= 8.2) { greet = null; $('sayD').style.opacity = $('sayP').style.opacity = 0; startCount(); }
}
function startCount() {
  meta.showObjectives(false);
  $('hud').classList.add('racing');
  phase = 'count'; countT = 0; lastNum = -1; holdFrom = -1; Object.assign(rk, { prev: holdingStart(), start: -1, rel: -1, pending: false });
  $('countWrap').classList.add('show');
  $('countTip').textContent = ancora ? '' : isMobile ? 'Tieni premuto dal 2 e lascia sull\'1 per la partenza a razzo!' : 'Tieni premuto Spazio (o ↑) dal 2 e lascia sull\'1!';
  if (music) music.play('race', songOf()); turnTimer = 12; pTurnTimer = 16; ancora = false;
}
let manual = false;
// Rocket start (the rules asked for):
//  - press and hold during the "2", let go during the "1" (up to GO!) = perfect rocket start;
//  - pressing already during the "3" is fine too: the start is just weaker; pressing on the "1" = a good start;
//  - letting go too early (still on the "2" or "3") = a normal start;
//  - only if the finger is still down past GO! does the engine flood: smoke, a spin and a slow start.
const rk = { prev: false, start: -1, rel: -1, pending: false };
const GRACE = 0.15;
function rocketGo(lvl) {
  st.boost = Math.max(st.boost, [0, 1.1, 1.7, 2.4][lvl]); st.v = Math.max(st.v, [0, 18, 23, 28][lvl]);
  meta.ev('rocket' + lvl);
  flash(['', 'Partenza a razzo!', 'Super partenza!', 'Partenza perfetta!'][lvl], ['', '#7cc8ff', '#ffb347', '#e08bff'][lvl]);
  beep(300, 1000 + lvl * 150, 0.5, 0.1, 'sawtooth'); cheerT = 1.6;
  for (let k = 0; k < 10 + lvl * 6; k++) emit(carW.clone().add(new THREE.Vector3(0, 0.4, 0)), new THREE.Vector3((Math.random() - .5) * 6, 1 + Math.random() * 3, (Math.random() - .5) * 6).addScaledVector(fwd, -4), DRIFT_COLS[lvl], 0.6, 0.5, true, 4, true);
}
function rocketJudge() { // called once the finger is up (rel = when)
  if (rk.start < 0) return;
  if (rk.rel < 2) { flash('Lasciato troppo presto!', '#ffffff'); return; }
  rocketGo(rk.start >= 1 && rk.start < 2 ? 3 : rk.start >= 2 ? 2 : 1);
}
function rocketFlood() {
  stall = 1.3; st.spin = 1.3; st.v = 0; flash('Motore ingolfato!', '#ff6b5a'); beep(200, 80, 0.6, 0.08, 'sawtooth');
  for (let k = 0; k < 26; k++) emit(carW.clone().add(new THREE.Vector3(0, 0.6, 0)), new THREE.Vector3((Math.random() - .5) * 3, 1 + Math.random() * 2.5, (Math.random() - .5) * 3), 0x4a4a4a, 1.4, 1.2, false, -0.5);
}
function updateCount(dt) {
  if (RIP && !RIP.pronta) return; /* (behind the curtain the world is settling down) */ countT += dt;
  const h = holdingStart();
  if (h && !rk.prev) { rk.start = countT; rk.rel = -1; }
  if (!h && rk.prev && rk.start >= 0) rk.rel = countT;
  rk.prev = h;
  const n = Math.floor(countT);
  if (n !== lastNum && n < 3) { lastNum = n; showCount(String(3 - n), ['#ff5a4a', '#ffc93a', '#7be36b'][n]); suona('conto', 0.62) || beep(440, 440, 0.18, 0.12, 'square'); }
  // engine revs and puffs of smoke while you hold
  if (h && Math.random() < 0.3) for (const f of flames) emit(f.getWorldPosition(new THREE.Vector3()), new THREE.Vector3((Math.random() - .5) * 0.6, 0.8, 0).addScaledVector(fwd, -1.5), 0xdddddd, 0.6, 0.6, false, -0.3);
  if (countT >= 3) {
    lastNum = 3; showCount('VIA!', '#ffffff'); suona('via', 0.68) || beep(880, 880, 0.45, 0.14, 'square');
    setTimeout(() => $('countWrap').classList.remove('show'), 700);
    phase = 'race'; started = true; raceT = RIP ? RIP.t : 0; gMezzo = !!RIP; RIP = null; aColori(); misuraVia();
    if (h) rk.pending = true; else rocketJudge();
  }
}
// still holding at GO!: a short grace, then the engine floods
function updateRocket(dt) {
  if (!rk.pending) return;
  countT += dt; const h = holdingStart();
  if (!h) { rk.pending = false; rk.rel = countT; if (countT <= 3 + GRACE) { rk.rel = Math.min(rk.rel, 3); rocketJudge(); } else rocketFlood(); return; }
  if (countT > 3 + GRACE) { rk.pending = false; rocketFlood(); }
}


// ---------- car state ----------
const P0 = pathAt(30, {});
const tmpA = {}, tmpB = {};
const st = { x: P0.x - Math.cos(P0.h) * 4.5, z: P0.z + Math.sin(P0.h) * 4.5, y: P0.y, h: P0.h, v: 0, s: 30, u: -4.5, steer: 0, slip: 0, drift: 0, dDir: 0, charge: 0, boost: 0, hopY: 0, hopV: 0, seeds: 0, dist: 0, wheelA: 0 };
const tmp = {}, soleV = new THREE.Vector3(0, 1, 0), fwd = new THREE.Vector3(), left = new THREE.Vector3(), carW = new THREE.Vector3(), tv = new THREE.Vector3();
const coralMats = {};
const extras = { get fine() { return sGoal || 1e9; }, foamMat, makeMillet, makePad, filaCubi, makeRamp: (W = RAMP.W, L = RAMP.L, H = RAMP.H, glide = false, s = 0, u = 0) => trampolino(W, L, H, glide, s, u), inVolo, salti, LUNGHI, RAMP, tmp: {},
  rockMat: new THREE.MeshStandardMaterial({ color: 0x8a6a4a, roughness: 1 }),
  coralGeoA: (() => { const g = new THREE.ConeGeometry(0.5, 1.8, 7, 3); const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setX(i, p.getX(i) + Math.sin(p.getY(i) * 3) * 0.15); g.translate(0, 0.9, 0); g.computeVertexNormals(); return g; })(),
  coralGeoB: new THREE.IcosahedronGeometry(0.7, 1).translate(0, 0.4, 0),
  // scallop shell (ribbed fan) and starfish for the sea floor
  shellGeo: (() => { const g = new THREE.SphereGeometry(0.5, 14, 6, Math.PI * 0.15, Math.PI * 0.7, 0, Math.PI / 2); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const a = Math.atan2(p.getZ(i), p.getX(i)); p.setY(i, p.getY(i) * 0.45 * (1 + 0.12 * Math.cos(a * 14))); } g.computeVertexNormals(); return g; })(),
  starGeo: (() => { const sh = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5, r = i % 2 ? 0.16 : 0.45; i ? sh.lineTo(Math.cos(a) * r, Math.sin(a) * r) : sh.moveTo(r, 0); } const g = new THREE.ExtrudeGeometry(sh, { depth: 0.08, bevelEnabled: true, bevelThickness: 0.05, bevelSize: 0.04, bevelSegments: 2 }); g.rotateX(-Math.PI / 2); return g; })(),
  coralMat: c => coralMats[c] ||= new THREE.MeshStandardMaterial({ color: c, roughness: 0.6, emissive: c, emissiveIntensity: 0.15 }) };
st.uv = 0; st.presa = 0; st.holdT = 0; st.holdDir = 0; st.slipV = 0; st.freddo = 9; st.driftT = 0; st.center = 0; st.air = false; st.trick = 0; st.tricked = false; st.rampY = 0; st.spin = 0; st.glide = false; st.bolla = 0;
st.porta = st.tirato = false; st.stelle = 0; st.detto = 0; st.wigK = 0; st.tastoT = 9; st.tastoP = 0; const ST0 = { ...st };
let versoN = +localStorage.getItem('pulli_verso') || 0, versoT = 0; // how many times it has been told how to drift the other way
const DRIFT_COLS = [null, 0x4fb2ff, 0xff9a1f, 0xd45bff], RUOTE_D = wheels.filter(w => !w.front);
const DRIFT_T = [3, 6, 9]; // seconds of drifting for blue, orange and purple sparks (3 s each; moving the finger while drifting fills them faster)
const driftLevel = c => c > DRIFT_T[2] ? 3 : c > DRIFT_T[1] ? 2 : c > DRIFT_T[0] ? 1 : 0;
// what a slope does to the top speed: on the steepest climbs the kart loses about a quarter of it, on the way down it gets some back.
// A turbo kept for the climb pays off. The same rule holds for the rivals.
const peso = (p, c = 0) => p > 0 ? 2.6 * sstep(0.03, 0.20, p) * (1 + 0.5 * sstep(0.004, 0.013, Math.abs(c))) : 7 * sstep(0.015, 0.17, -p) * -1; /* uphill it is only felt, a little more in a bend, and it never becomes slow; downhill it runs */
const svolta = (a, b) => { pathAt(st.s + b, tmpA); pathAt(st.s + a, tmpB); return tmpA.h - tmpB.h; }; /* how much the road turns between a and b metres ahead, rad (+ = left) */
const pendenza = s => (roadY(s + 7) - roadY(s - 5)) / 12;
const alzaM = { x: 0, v: 0 }; let alzaVista = 0, prevS = 0, boostKick = 0, speedO = '', glideCam = 0, sale = 0, salita = 0; // salita: slope of the road under the kart, smoothed
const glider = makeGlider(); car.add(glider); meta.applyGlider(); meta.applyBuddy();
const gliderShow = () => phase === 'menu' && $('start').dataset.screen === 'garage' && meta.garageTab() === 'glider'; // tried on in the garage
const buzz = ms => { try { navigator.vibrate && navigator.vibrate(ms); } catch (e) {} };
function startDrift(dir) {
  st.drift = 1; tp.wasDrift = true; st.dDir = dir; st.charge = 0; st.driftT = 0; st.center = 0; st.presa = 0; st.holdT = 0; st.giro = 0; st.dSave = null; mano.scelto = tp.id === null ? 0 : dir; if (!tp.linea) { posa(tp.id === null ? null : tp.x0); tp.linea = true; } st.attesa = 0; // a drift never throws the kart aside by itself: the finger does
  if (!st.air) { st.hopV = 1.8; st.hopY = 0.001; } buzz(14); // (in the middle of a jump it only turns its nose)
  beep(200, 380, 0.09, 0.03, 'triangle');
}
// In a jump the drift goes on, as on the road: same side, same pose, same charge, and the sparks too (the player: "the drift must be kept in the jumps as well").
// Only where something carries the kart (wings, a kite, a liana, a cable, a bubble, a tongue) it is put aside with its charge; the nose stays a little to its side, the light at the wheels waits, and on the ground it goes on if the finger never left the glass
function sospendi() { st.dSave = { dir: st.dDir, charge: st.charge, id: tp.id }; st.drift = 0; st.dDir = 0; st.charge = 0; st.presa = 0; st.holdT = 0; st.freddo = 0; st.porta = true; }
function riprendi() { const d = st.dSave; st.dSave = null; if (!d || phase !== 'race') return; st.drift = 1; st.dDir = d.dir; st.charge = d.charge; st.driftT = 0.6; st.presa = 0.6; st.giro = 0; tp.wasDrift = true; if (tp.id === null || tp.id !== d.id) endDrift(); }
function endDrift() {
  const lvl = driftLevel(st.charge);
  if (lvl && (phase === 'race' || GUIDO())) {
    st.boost = Math.max(st.boost, [0, 1.0, 1.5, 2.1][lvl]); boostKick = 1; if (!SALA()) meta.ev('drift' + lvl);
    flash(['', 'Mini-turbo!', 'Super turbo!', 'Ultra turbo!'][lvl], ['', '#7cc8ff', '#ffb347', '#e08bff'][lvl]); beep(300, 900 + lvl * 150, 0.35, 0.08, 'sawtooth'); cheerT = 1.4; scintilleVia(lvl, st, RUOTE_D);
  }
  st.drift = 0; st.dDir = 0; st.charge = 0; st.center = 0; st.presa = 0; st.holdT = 0; st.freddo = 0;
}
// ---- turbo jumps: fly off the ramp, tap (or swipe) in the air for a trick, land for a boost ----
let volaV = 0, scenaV = 0, scenaH = false; const tv2V = new THREE.Vector3(), TUTTE = [...birds, ...extraBirds], VOLO_ = {}, nidoV = new THREE.Vector3();
let anelli = 0; function prendiAnello(it) {
  it.preso = 0.01; anelli = rotta() ? anelli % 3 + 1 : it.i === 0 ? 1 : anelli + 1; if (rotta()) meta.ev('coin'); st.boost = Math.max(st.boost, 0.55 + 0.25 * anelli); st.v = Math.max(st.v, 40 + anelli * 2); st.hopV = Math.max(st.hopV, 1.5); boostKick = 0.7; cheerT = 1.2; buzz(25);
  const f0 = [660, 830, 1050][Math.min(2, anelli - 1)]; if (barra(anelli, 0.42)) { barra(anelli + 2, 0.34, 0.08); barra(anelli + 4, 0.26, 0.16); } else { beep(f0, f0 * 1.5, 0.22, 0.07, 'triangle'); setTimeout(() => beep(f0 * 1.5, f0 * 2, 0.2, 0.05, 'sine'), 90); } if (anelli === 3) { flash('Volo perfetto!', '#ffe14d'); for (let k = 0; k < 3; k++) setTimeout(() => collectMillet(carW.clone().add(new THREE.Vector3(0, 1, 0))), 120 * k); } else collectMillet(it.m.position);
  for (let k = 0; k < 26; k++) { const a = k / 26 * 6.28; emit(it.m.position.clone().addScaledVector(left, Math.cos(a) * 3.4).add(new THREE.Vector3(0, Math.sin(a) * 3.4, 0)), new THREE.Vector3(0, 0, 0).addScaledVector(fwd, 14).addScaledVector(left, Math.cos(a) * 3).add(new THREE.Vector3(0, Math.sin(a) * 3, 0)), k & 1 ? 0xffe28a : 0x9df2ff, 0.7, 0.6, true, 2, true); }
}
// the waves of the island (onde.js)
let tuboK = false, tuboT = 0; // (inside the hollow wave; how long on its wall)
const ONDA = {
  arriva: v => { if (v < 1) { soffio(0.10 * v, 2.6, 380, 1500); return; } tuboT = 0; if (!suona('tubo_sale', 0.8)) soffio(0.10, 2.6, 380, 1500); },
  surf: () => { segna('surf', 200); st.boost = Math.max(st.boost, 1.2); boostKick = 1; cheerT = 2; buzz(25); [0, 2, 3, 5].forEach((k, i) => nota(intona(k), 0.4, 0.042, i * 85)); },
  luce: v => { applyTimeK(dayK); dayKShown = dayK; const d = v > (tuboK ? 0.2 : 0.45); if (d === tuboK) return; tuboK = d; if (eng?.uwLP) { eng.uwLP.frequency.setTargetAtTime(d ? 5200 : 20000, AC.currentTime, 0.22); eng.ecoW?.gain.setTargetAtTime(d ? 0.20 : 0, AC.currentTime, 0.2); } if (!d && phase === 'race') suona('tubo_esce', 0.8); }, // (in there everything sounds a little muffled, and comes back)
  corre: dt => { const p = tuboT; if (phase === 'race') tuboT += dt; for (const [k, q] of [0.25, 0.6, 0.95, 1.3].entries()) if (p < q && tuboT >= q) { nota(intona(k + 1), 0.34, 0.04); if (k === 3) { segna('surfista', 200); meta.ev('surfista'); spighe(2); cheerT = 2.4; buzz(30); } } st.boost = Math.max(st.boost, 0.35); st.v = Math.max(st.v, 41); if (Math.random() < dt * 4) soffio(0.05, 0.5, 2600, 900); for (const e of [-1, 1]) if (Math.random() < dt * 26) emit(carW.clone().addScaledVector(left, e * 1.5).add(tv.set(0, 0.35, 0)), new THREE.Vector3(0, 1.6 + Math.random() * 1.6, 0).addScaledVector(left, e * (3 + Math.random() * 2)).addScaledVector(fwd, st.v * 0.62), 0xffffff, 0.75, 0.6, false, 9); } };
// the flying fish over the pier of the island (isola.js)
// the kiss of the two rocks of the Island: whoever passes under the beaks takes it along
let bacioS = 0; function bacioTick() { if (THEME === 'isola' && !GIRO && !VOLO() && phase === 'race' && bacioS < 215 && st.s >= 215 && st.s < 226) { segna('bacio', 80); suona('trillo', 0.5); suona('chiacchiera', 0.35, 1.12, 0, 0.22); [0, 1, 2].forEach(k => nota(intona(k, 81), 0.35, 0.035, 90 * k)); buzz(12); } bacioS = st.s; }
const MOLO_S = { sbuffo, tuffo: k => { if (phase === 'race') suona(k ? 'tuffo' : 'spruzzo', 0.3, 1.1 + 0.3 * Math.random()); },
  cigni() { const vola = () => phase === 'race' && THEME === 'isola'; suona('cigno_coppia', 0.55); for (const [t, k] of [[250, 1], [2050, 0.8], [3850, 0.5]]) setTimeout(() => { if (vola()) suona('cigno_ali', 0.5 * k); }, t); setTimeout(() => { if (vola()) suona('cigno_coppia', 0.3, 1.04); }, 3600); } };
// the climb of the guardians: the stone that wakes, the five notes of the medallions, the wings that open
const GUARDIA_S = { sveglia: i => { if (phase === 'race') suona('guardia_testa', 0.40, 0.92 + 0.05 * i); }, nota: (i, n) => { suona('guardia_nota', 0.62, intona(n - 1, 74) / 660); segna('medaglione', 30); buzz(14); }, tutte: () => { st.boost = Math.max(st.boost, 1.2); st.v = Math.max(st.v, 46); boostKick = 1; cheerT = 1.8; spighe(2); segna('guardiani', 250); meta.ev('guardiani'); [2, 3, 4, 5].forEach((k, j) => suona('guardia_nota', 0.42, intona(k, 74) / 660, 0, 0.16 + 0.1 * j)); }, ali: () => { if (phase === 'race') suona('guardia_ali', 0.8); } };
// the geysers on the hill of the island (geyser.js)
const GEYSER = {
  sole: sunDir, bolle: () => { const f = 90 + Math.random() * 120; beep(f, f * 1.9, 0.07, 0.035, 'sine'); },
  salta: () => suona('geyser_colpo', 0.6), ricade: () => suona('geyser_ricade', 0.42), // the egg goes up, and comes down again on its water
  uovo: () => { if (phase !== 'race') return; suona('uovo_campana', 0.72, intona(0, 62) / 330); segna('uovoballa', 150); meta.ev('uovoballa'); buzz(40); st.boost = Math.max(st.boost, 1); boostKick = 1; cheerT = 2; spighe(3); }, // whoever flies up touches it: it rings like a bell
  scoppio: d => { suona('attraverso', 0.75 * clamp(1 - d / 90, 0.15, 1), 0.72); soffio(0.26 * clamp(1 - d / 90, 0.2, 1), 1.9, 700, 5200); beep(60, 130, 0.5, 0.09, 'sine'); },
  lancia: alto => { if (phase !== 'race') return; st.hopV = alto ? 17 : 14.5; st.air = true; st.tricked = false; st.gs = st.s; st.v = Math.max(st.v, 36); st.boost = Math.max(st.boost, 0.7); boostKick = 0.8; cheerT = 1.6; buzz(35); beep(160, 760, 0.55, 0.09, 'triangle'); segna('geyser', 200); bagnaSchermo(0.45); for (let k = 0; k < 16; k++) emit(carW.clone().add(tv.set((Math.random() - .5) * 3, 0.4, (Math.random() - .5) * 3)), new THREE.Vector3((Math.random() - .5) * 6, 7 + Math.random() * 6, (Math.random() - .5) * 6).addScaledVector(fwd, st.v * 0.5), 0xffffff, 0.9, 0.8, false, 14); } };
// the pasta of Rome (pasta.js)
let pastaOn = false; const SCALA = [0, 4, 7, 12, 16];
const barra = (i, vol = 0.3, fra = 0, da = 72) => { const f = intona(i, da), n = f < 450 ? 0 : f < 1300 ? 1 : 2; return suona('tasto' + (n + 1), vol, f / [261.63, 783.99, 2093][n], 0, fra); };
const mando = (i, vol = 0.3, fra = 0) => suona('mandolino', vol, intona(i, 67) / 392, 0, fra), destra = (p, k = 30) => clamp(-((p.x - carW.x) * fwd.z - (p.z - carW.z) * fwd.x) / k, -0.8, 0.8); // (a note of the mandolin, on the chord of the music; where a thing is, left or right)
const PASTA = {
  raviolo: (h, v, n, ultimo) => { st.rampY = h; st.gs = st.s; st.air = true; st.flare = 0; st.tricked = false; st.hopY = h; st.rampY = 0; st.hopV = v; st.crest = true; st.v = Math.max(st.v, 34); buzz(16); if (!suona('raviolo', 0.66, 0.88 + 0.08 * Math.min(n, 4))) { beep(120 + n * 14, 60, 0.20, 0.15, 'sine'); beep(230 + n * 40, 420 + n * 60, 0.18, 0.06, 'triangle'); } mando(Math.min(n, 4) - 1, 0.20, 0.10); segna('raviolo', 60 + 40 * n); if (ultimo) { st.crest = false; st.boost = Math.max(st.boost, 0.6); cheerT = 1.2; spighe(3); } },
  tenda: i => { if (!suona('fettuccine', 0.62, 0.92 + 0.08 * i)) { soffio(0.20, 0.55, 3400, 900); beep(1500 + i * 180, 900, 0.10, 0.02, 'triangle'); } mando(i, 0.22, 0.05); segna('fettuccine', 50); spighe(1); if (i === 2) cheerT = 1; },
  gnocco: e => { if (invincibile()) { if (!suona('gnocco', 0.5, 1.3)) beep(200, 90, 0.2, 0.12, 'sine'); return; } if (st.drift) endDrift(); st.v *= 0.66; st.boost = 0; st.uv = e * 6; st.hopV = 3.5; st.hopY = Math.max(st.hopY, 0.05); st.air = true; st.crest = true; st.shake = 0.22; buzz(30); if (!suona('gnocco', 0.72, 1, 0.2 * e)) { beep(170, 70, 0.26, 0.17, 'sine'); beep(320, 150, 0.10, 0.06, 'triangle'); } flash('Al dente!', '#ffe9b8'); },
  matterello: () => { if (invincibile()) return; if (st.drift) endDrift(); st.piatto = 1.6; st.v *= 0.42; st.boost = 0; st.shake = 0.3; meta.ev('hurt'); buzz(60); if (!suona('sfoglia', 0.78)) { beep(240, 60, 0.55, 0.14, 'sawtooth'); soffio(0.16, 0.5, 900, 300); } flash('Sfoglia!', '#ffe9b8'); },
  piatta: (x, y, z) => car.scale.set(x, y, z), gonfia: () => { if (phase !== 'race') return; if (!suona('gonfia', 0.66)) { beep(180, 900, 0.16, 0.12, 'sine'); beep(500, 1500, 0.10, 0.04, 'triangle'); } st.hopV = 4.5; st.hopY = 0.05; st.air = true; st.crest = true; st.boost = Math.max(st.boost, 0.5); },
  spiana: b => { const d = Math.abs(b.s - st.s); if (d < 60) { if (!suona('sfoglia', 0.42 * (1 - d / 75), 1.28, clamp((st.u - b.u) / 12, -0.7, 0.7))) beep(300, 90, 0.35, 0.08, 'sawtooth'); squawk(true); } b.mad = 2; },
  farfalla: () => { if (st.farT === undefined || T - st.farT > 3) st.farN = 0; st.farT = T; const f = 660 * 2 ** (SCALA[Math.min(4, st.farN)] / 12); if (!mando(2 + Math.min(5, st.farN), 0.42)) { beep(f, f * 1.01, 0.22, 0.06, 'triangle'); beep(f * 2, f * 2, 0.12, 0.02, 'sine'); } st.farN++; segna('farfalla', 80); spighe(2); buzz(10); },
  birilli: (n, tutti) => { if (!suona(tutti && !st.strike ? 'penne_tutte' : ['penne1', 'penne2'], tutti && !st.strike ? 0.74 : 0.40 + 0.07 * Math.min(n, 4), 0.94 + 0.14 * Math.random())) for (let i = 0; i < Math.min(4, n + 1); i++) setTimeout(() => { beep(700 + 260 * Math.random(), 380, 0.07, 0.10, 'triangle'); beep(240, 130, 0.06, 0.08, 'square'); }, i * 45); buzz(20); segna('birilli', 30 * n); st.shake = Math.max(st.shake || 0, 0.14); if (tutti && !st.strike) { st.strike = true; segna('strike', 300); spighe(5); flash('STRIKE!', '#ffd45a', 1400); cheerT = 2; if (!mando(0, 0.4)) [523, 659, 784, 1047].forEach((f, i) => setTimeout(() => beep(f, f, 0.16, 0.07, 'triangle'), 90 * i)); else { for (let i = 1; i < 6; i++) mando(i, 0.4, 0.09 * i); suona('gioia', 0.36, 1, 0, 0.5); } } },
  fusillo: k => { if (k) { st.boost = Math.max(st.boost, 0.55); if (!suona('fusillo', 0.62, 0.95 + 0.1 * Math.random())) { beep(260, 620, 0.35, 0.05, 'triangle'); soffio(0.07, 0.5, 1600, 2600); } segna('fusillo', 60); } else { st.shake = Math.max(st.shake || 0, 0.12); if (!suona('penne1', 0.42, 0.66)) beep(210, 140, 0.12, 0.09, 'triangle'); buzz(12); } },
  nonna: dona => { if (!dona) { if (suona('nonna', 0.56)) return; [[1250, 1500], [1500, 1180], [1180, 1420]].forEach(([a, b], i) => setTimeout(() => beep(a, b, 0.13, 0.05, 'triangle'), i * 150)); return; } if (slots.some(x => !x) && roll <= 0 && frenzyT <= 0) { flash('Tieni, per il viaggio!', '#ffe9b8', 1500); startRoll(); } else { flash('Buon appetito!', '#ffe9b8', 1300); spighe(3); } if (suona('mestolo', 0.64)) { mando(1, 0.3, 0.22); mando(3, 0.3, 0.34); } else beep(520, 1040, 0.16, 0.05, 'triangle'); cheerT = 1.4; },
  pappamobile: e => { if (st.drift) endDrift(); st.v *= 0.8; st.uv = e * 7; st.hopV = 3; st.hopY = Math.max(st.hopY, 0.05); st.air = true; st.crest = true; buzz(18); suona('tonfo', 0.5, 1.15); PASTA.clacson(); }, campane: () => { if (suona('campana', 0.34, 1)) { [0.749, 0.841, 0.631].forEach((r, i) => suona('campana', 0.34 - 0.03 * i, r, 0, 0.42 * (i + 1))); return; } [0, 420, 840, 1260].forEach((t, i) => setTimeout(() => { const f = [523, 392, 440, 330][i]; beep(f, f * 0.997, 1.1, 0.045, 'sine'); beep(f * 2.76, f * 2.75, 0.5, 0.012, 'sine'); }, t)); },
  // the market (mercato.js)
  voce: i => suona('venditore' + (1 + i % 3), 0.42, 0.94 + 0.04 * (i % 4)) || [[[620, 900], [900, 640], [640, 760]], [[830, 1180], [1180, 990]], [[540, 720], [720, 1010], [1010, 700]]][i % 3].forEach(([a, b], j) => setTimeout(() => beep(a, b, 0.15, 0.035, 'triangle'), j * 165)),
  clacson: () => suona('trombetta', 0.50) || [0, 210].forEach(t => setTimeout(() => { beep(392, 386, 0.15, 0.05, 'square'); beep(494, 488, 0.15, 0.04, 'square'); }, t)), motore: k => { apeK = k; apeT = T; if (!sonoro('ape')) beep(104, 66, 0.055, 0.05 * k, 'sawtooth'); }, tonfo: k => suona('tonfo', 0.20 * k, 1.5) || beep(170, 74, 0.10, 0.06 * k, 'sine'),
  schizzo: (p, io) => { const d = Math.hypot(p.x - carW.x, p.z - carW.z), k = clamp(1 - d / 70, 0, 1); if (!k) return; if (!suona(['pomodoro1', 'pomodoro2'], (io ? 0.66 : 0.42) * k, 0.88 + 0.26 * Math.random(), io ? 0 : destra(p))) { soffio(0.20 * k, 0.17, 2100, 320); beep(210, 58, 0.13, 0.11 * k, 'sine'); } for (let i = 0, n = io ? 9 : 5; i < n; i++) emit(tv.copy(p).setY(p.y + 0.4), new THREE.Vector3((Math.random() - .5) * 7, 2.6 + Math.random() * 4, (Math.random() - .5) * 7).addScaledVector(fwd, io ? st.v * 0.72 : 14), i % 3 ? 0xd0200c : 0xff6a3a, 0.34 + Math.random() * 0.3, 0.75, false, 17); },
  passata: n => { buzz(14); st.shake = Math.max(st.shake || 0, 0.07); const f = 392 * 2 ** (SCALA[(n - 1) % 5] / 12); if (!mando((n - 1) % 6, 0.34, 0.05)) setTimeout(() => beep(f, f * 1.01, 0.2, 0.055, 'triangle'), 60); segna('passata', 40); },
  sugo: () => { st.boost = Math.max(st.boost, 1.3); st.v = Math.max(st.v, 40); boostKick = 1; cheerT = 1.8; segna('sugo', 250); spighe(4); flash('Sugo pronto!', '#ff9a62', 1500); if (suona('sugo', 0.62)) { for (let i = 0; i < 5; i++) mando(i + 1, 0.38, 0.12 + 0.09 * i); suona('gioia', 0.3, 1, 0, 0.6); } else [523, 659, 784, 1047].forEach((f, i) => setTimeout(() => beep(f, f, 0.16, 0.06, 'triangle'), 120 + 90 * i)); } };
// and what one hears beside the road: two rigatoni as long as galleries, the rolling pins on the dough, the potatoes that come down the steps, the three-wheeled van
let apeK = 0, apeT = -9; const gnoH = [0, 0, 0, 0, 0, 0], matD = [9, 9];
// the town of black stone: its two bells, and the voice that comes back from under the two gates and the bridge of basalt
let neraE = 0, neraS = 0; function neraCura() { const s = st.s, corre = !GIRO && phase === 'race', ora = THEME === 'vulcano' && corre, e = THEME === 'roma' && corre ? s > 1000 && s < 1022 ? 0.22 : s > 3846 && s < 3884 ? 0.36 : 0 : !ora ? 0 : s > 1590 && s < 1612 ? 0.34 : s > 3027 && s < 3046 ? 0.30 : s > 2862 && s < 2882 ? 0.24 : 0; if (e !== neraE) { const su = e > neraE; neraE = e; eng?.ecoW?.gain.setTargetAtTime(e, AC.currentTime, su ? 0.05 : 0.30); } if (ora && s > neraS && s - neraS < 20) for (const [m, v, r, p] of [[1618, 0.62, 1, -0.45], [3104, 0.50, 0.82, -0.4]]) if (neraS <= m && s > m) { suona('campana_nera', v, r, p); suona('campana_nera', v * 0.72, r, p * 0.4, r < 1 ? 1.5 : 1.15); } if (ora && s > neraS && s - neraS < 20) { if (neraS <= 590 && s > 590) suona('tuono_lontano', 0.30, 0.84, 0.45); const k = Math.floor((s + 97 - 3440) / 27); if (k >= 0 && k < 10 && Math.floor((neraS + 97 - 3440) / 27) < k) suona('vampa', 0.30 + 0.022 * k, 1.12 - 0.026 * k, k & 1 ? -0.28 : 0.28); } neraS = s; }
let funeT = -9, funeK = 1, proT = -9; function giriCura() { if (T - funeT < 0.25) anello('fune', 0.62, { rate: clamp(0.62 + 0.42 * funeK, 0.6, 1.3) }); if (T - proT < 0.3) anello('proiettore', 0.55); } // the pulley on its rope, the projector of the open-air cinema
// the two giants: the she-wolf turns her head, the golden chicks ask for food from the left and from the right, the mouth opens, breathes, shuts [metre, sound, how loud, how high, side]
const GIG = [[846, 'lupa_gira', 0.36, 1, -0.3], [900, 'pulli_oro', 0.20, 1.07, -0.5], [924, 'pulli_oro', 0.30, 0.92, 0.5], [950, 'pulli_oro', 0.40, 1.10, -0.55], [974, 'pulli_oro', 0.48, 0.94, 0.55], [3775, 'bocca_apre', 0.62, 1, 0], [3838, 'bocca_fiato', 0.62, 1, 0], [3880, 'bocca_chiude', 0.60, 1, 0]]; let gigS = 0;
function romaCura() { if (THEME !== 'roma' || GIRO || !pastaOn || phase === 'menu') return; const s = st.s, v = Math.abs(st.v), corre = phase === 'race', alto = st.hopY + st.rampY;
  if (s > 1190 && s < 1410) anello('rigatone', 0.62 * sstep(1220, 1240, s) * sstep(1388, 1372, s) * Math.min(1, v / 14) * (alto > 0.4 ? 0.3 : 1), { rate: 0.55 + v / 84 });
  if (s > SFOGLIA[0] - 90 && s < SFOGLIA[1] + 50) { let k = 0, p = 0; MAT.forEach(([m, u, f], i) => { const d = m + 17 * Math.sin(T * 0.95 + f) - s, w = clamp(1 - Math.abs(d) / 85, 0, 1) ** 1.5 * (0.2 + 0.8 * Math.abs(Math.cos(T * 0.95 + f))), largo = Math.abs(u - st.u) - 4.19; if (w > k) { k = w; p = clamp((st.u - u) / 12, -0.6, 0.6); } if (corre && d <= 0 && matD[i] > 0 && matD[i] < 6 && largo > 0 && largo < 1.9 && alto < 2 && !(st.piatto > 0)) { segna('pelo', 90); mando(3, 0.34); mando(4, 0.34, 0.08); soffio(0.08, 0.3, 1500, 500); cheerT = Math.max(cheerT, 0.8); } matD[i] = d; }); anello('matterello', 0.74 * k, { rate: 0.86 + 0.24 * k, pan: p }); }
  if (s > GNO[0] - 110 && s < GNO[1] + 10) for (let i = 0; i < 6; i++) { const L = GNO[1] - GNO[0], a = (T * 8.2 + i * L / 6) % L, h = Math.floor(a / 5.4), d = Math.abs(GNO[1] - a - s); if (h !== gnoH[i]) { gnoH[i] = h; if (d < 42) suona('gnocco', 0.20 * (1 - d / 42) ** 1.4, 1.22 + 0.05 * i); } }
  if (T - apeT < 0.25) anello('ape', 0.50 * apeK, { rate: 0.95 + 0.3 * clamp(v / 50, 0, 1) });
  if (corre && s > gigS && s - gigS < 20) { for (const [m, n, q, r, p] of GIG) if (gigS <= m && s > m) suona(n, q, r, p); if (gigS <= 1010 && s > 1010) segna('lupa', 100); if (gigS <= 3862 && s > 3862) segna(Math.abs(st.u) < 2.6 ? 'inbocca' : 'bocca', Math.abs(st.u) < 2.6 ? 150 : 80); } gigS = s; }
// the car transporters of the city (bisarca.js): the engine starts, the deck goes up
const BISARCA = { parte: () => { if (durata('ingranaggi', 1.5, 0.6, { da: 0.6, a: 1.15, chiave: 'bisarca' })) return; beep(46, 78, 1.1, 0.10, 'sawtooth'); beep(92, 150, 1.0, 0.04, 'triangle'); }, sale: () => { soffio(0.16, 0.55, 3800, 900); suona('ferro', 0.34, 0.7) || beep(120, 240, 0.4, 0.05, 'triangle'); } };
// the drones that draw in the sky of the city (spettacolo.js)
const FUOCHI = { su: lat => suona('fuoco_su', 0.10, 0.92 + 0.16 * Math.random(), clamp(-lat / 90, -0.6, 0.6)), scoppia: t => { suona(Math.random() < 0.5 ? 'fuoco_1' : 'fuoco_2', t === 'anno' ? 0.34 : 0.24, 0.9 + 0.2 * Math.random()); if (t !== 'palla') suona('crepitio', 0.09, 1, 0, 1.2); } }; // the fireworks of New Year's Eve
const SPETTACOLO = { pronta: () => { [440, 554, 659, 880, 1109].forEach((f, i) => setTimeout(() => beep(f, f, 0.5, 0.035, 'sine'), i * 110)); cheerT = 2; }, cuore: () => { [880, 1109, 1319].forEach((f, i) => setTimeout(() => beep(f, f * 1.01, 0.6, 0.03, 'sine'), i * 130)); } };
// the drawbridge of the city (ponte.js): the bell of the signals, the motors of the two halves, the horn of the ship, the landing on the other side
const PONTILE = { pronta: (g, s) => scopri(Math.floor((s ?? 1984) / 160), g),
  campana: k => { if (suona('campana', 0.42 * k, 1.75)) return; beep(1180, 1172, 0.34, 0.030 * k, 'sine'); beep(2790, 2770, 0.16, 0.012 * k, 'sine'); },
  motore: () => { if (durata('ingranaggi', 2.6, 0.8, { da: 0.75, a: 1.15 })) return; beep(44, 70, 1.9, 0.10, 'sawtooth'); beep(88, 128, 1.9, 0.035, 'triangle'); soffio(0.12, 1.8, 240, 620); for (let i = 0; i < 7; i++) setTimeout(() => beep(150, 90, 0.07, 0.05, 'square'), i * 230); },
  sirena: () => { if (suona('nave', 0.8)) return; for (const [f, k] of [[116, 0.10], [174, 0.06], [233, 0.03]]) beep(f, f * 0.99, 1.5, k, 'sawtooth'); setTimeout(() => { for (const [f, k] of [[116, 0.08], [174, 0.05]]) beep(f, f * 0.98, 0.7, k, 'sawtooth'); }, 1750); },
  atterra: () => { beep(120, 46, 0.32, 0.18, 'sine'); soffio(0.16, 0.4, 900, 240); buzz([25, 20, 25]); cheerT = 1.8; } };
// the green wave of the city (semafori.js): each green light pushes a little more, three of them are worth the whole wave
const lampoD = document.createElement('div'); lampoD.style.cssText = 'position:fixed;inset:0;pointer-events:none;opacity:0;z-index:4;background:radial-gradient(circle at 50% 38%,#fff 0,rgba(255,255,255,.55) 45%,rgba(255,255,255,.25) 100%)'; document.body.append(lampoD);
const SEMAFORO = { pronta: (g, s) => scopri(Math.floor(s / 160), g), kmh: v => kmh(v),
  saluta: () => { if (!pTurn && !turnState && passenger.P.visible) pTurn = { t: 0, dur: 2.8, avanti: 1 }; },
  onda: i => { const f = [523, 659, 784][i]; beep(f, f, 0.12, 0.05, 'triangle'); beep(f * 2, f * 2, 0.08, 0.02, 'sine'); },
  verde: n => { const f = [659, 784, 1047][n - 1]; st.boost = Math.max(st.boost, [0.45, 0.65, 0.8][n - 1]); st.v = Math.max(st.v, [40, 42.5, 45][n - 1]); boostKick = Math.max(boostKick, 0.4 + 0.15 * n); beep(f, f, 0.26, 0.055, 'triangle'); beep(f * 1.5, f * 1.5, 0.34, 0.028, 'sine'); soffio(0.12, 0.5, 900, 3200); buzz(14); segna('verde', 50); },
  rosso: () => { suona('legno', 0.32, 0.7) || beep(208, 196, 0.14, 0.045, 'triangle'); },
  posa: () => { cheerT = Math.max(cheerT, 1.5); },
  foto: n => { soffio(0.30, 0.05, 6400, 2600); setTimeout(() => soffio(0.24, 0.06, 4200, 1700), 75); beep(2600, 5400, 0.24, 0.010, 'sine'); lampoD.animate([{ opacity: 0.5 }, { opacity: 0 }], { duration: 260, easing: 'ease-out' });
    if (n === 3) { st.boost = Math.max(st.boost, 1.6); st.v = Math.max(st.v, 47); boostKick = 1; cheerT = 2.4; flash('Onda verde!', '#6dffab', 1500); segna('verdi', 250); buzz([20, 20, 40]); [784, 988, 1175, 1568].forEach((f, i) => setTimeout(() => beep(f, f, 0.22, 0.05, 'triangle'), 60 + i * 70)); } } };
// what each kind of jump sounds like, and its points
const LANCI = {
  rivaneve: () => { st.v = Math.max(st.v, 30); st.hopV = disgeloSalto(st.v); soffio(0.2, 0.8, 800, 3400); buzz(22); cheerT = 1.4; },
  riva: () => { st.hopV = 7.8; st.v = Math.max(st.v, 41); cheerT = 1.6; FIU.c = false; soffio(0.18, 0.9, 500, 2400); buzz(20); },
  approdo: () => { st.hopV = 9.5; st.v = Math.max(st.v, 42); st.boost = Math.max(st.boost, 1.0); boostKick = 1; cheerT = 2; soffio(0.2, 0.8, 600, 3000); acroAiuto(); },
  mantice: () => { const c = Math.abs(st.u) < 3; st.hopV = c ? 11 : 9.4; st.v = Math.max(st.v, 41); st.boost = Math.max(st.boost, c ? 0.9 : 0.6); boostKick = 0.9; cheerT = 2.6; [2, 3, 4, 5].forEach((i, k) => suona('fisa_lunga', 0.42, intona(i, 55) / 440, (k - 1.5) * 0.3, 0.02 * k)); if (c) BANDA.fanfara(0.5); soffio(0.16, 0.9, 500, 3200); buzz([30, 20, 45]); segna(c ? 'notaperfetta' : 'fisarmonica', c ? 220 : 120); if (c) meta.ev('notaperfetta'); },
  budino: () => { st.hopV = 15; st.v = Math.max(st.v, 40); st.boost = Math.max(st.boost, 0.6); boostKick = 0.8; cheerT = 2.6; beep(110, 330, 0.30, 0.13, 'sine'); beep(180, 90, 0.22, 0.09, 'triangle'); setTimeout(() => beep(240, 520, 0.24, 0.06, 'sine'), 110); buzz([25, 20, 40]); segna('budino', 150); },
  letto: () => { st.hopV = 10.5; st.v = Math.max(st.v, 39); st.boost = Math.max(st.boost, 0.5); boostKick = 0.8; cheerT = 2.6; rimbalza(); suona('molle', 0.9) || beep(98, 392, 0.34, 0.10, 'triangle'); soffio(0.18, 0.9, 400, 2800); buzz([30, 20, 45]); segna('letto', 250); meta.ev('letto'); },
  tostapane: () => { st.hopV = 13.5; st.v = Math.max(st.v, 41); st.boost = Math.max(st.boost, 0.8); boostKick = 1; cheerT = 2.4; beep(1900, 1900, 0.05, 0.05, 'triangle'); beep(150, 760, 0.30, 0.09, 'triangle'); soffio(0.18, 0.7, 600, 3400); buzz([20, 20, 35]); segna('tostapane', 150); },
  ponte: () => { st.hopV = 10; st.v = Math.max(st.v, 41); st.boost = Math.max(st.boost, 0.9); boostKick = 1; cheerT = 2.6; beep(170, 880, 0.42, 0.09, 'triangle'); soffio(0.26, 1.4, 600, 4200); buzz([30, 20, 45]); segna('ponte', 200); },
  lucciole: () => { st.hopV = 12.5; st.v = Math.max(st.v, 41); st.boost = Math.max(st.boost, 1.0); boostKick = 1; cheerT = 2.6; beep(330, 1320, 0.42, 0.07, 'triangle'); soffio(0.22, 1.0, 600, 4200); buzz([25, 20, 35]); segna('lucciole', 200); },
  domino: () => { st.hopV = 11; st.v = Math.max(st.v, 41); st.boost = Math.max(st.boost, 0.9); boostKick = 1; cheerT = 2.4; beep(150, 760, 0.34, 0.09, 'triangle'); soffio(0.22, 1.0, 500, 3400); buzz([30, 20, 40]); segna('menhir', 200); },
  metro: () => { st.hopV = 12.5; st.v = Math.max(st.v, 41); st.boost = Math.max(st.boost, 0.9); boostKick = 1; cheerT = 2.4; beep(170, 900, 0.36, 0.09, 'triangle'); soffio(0.24, 1.2, 600, 3800); buzz([30, 20, 40]); segna('scale', 150); },
  castello: () => { st.hopV = 17; st.v = Math.max(st.v, 42); st.boost = Math.max(st.boost, 0.8); boostKick = 1; cheerT = 2.6; beep(130, 760, 0.42, 0.10, 'triangle'); soffio(0.26, 1.3, 700, 4200); buzz([35, 20, 45]); segna('paletta', 200); },
  bottiglia: () => { st.hopV = 12; st.v = Math.max(st.v, 46); st.boost = Math.max(st.boost, 1); boostKick = 1; cheerT = 2.4; soffio(0.30, 1.2, 800, 5000); beep(260, 900, 0.35, 0.07, 'triangle'); buzz([25, 20, 40]); segna('stappo', 200); bagnaSchermo(0.4); },
  onda: it => { const c = Math.abs(st.u - it.o.pk) < 2.6; soffio(0.24, 0.8, 1200, 4200); beep(180, 520, 0.32, 0.07, 'sine'); buzz(22); segna('onda', c ? 200 : 100); if (c) { segna('centro', 100); st.boost = Math.max(st.boost, 0.6); boostKick = 0.6; } bagnaSchermo(0.25); for (let k = 0; k < 14; k++) emit(carW.clone().addScaledVector(left, (Math.random() - .5) * 4), new THREE.Vector3((Math.random() - .5) * 5, 3 + Math.random() * 4, (Math.random() - .5) * 5).addScaledVector(fwd, st.v * 0.6), 0xffffff, 0.8, 0.7, false, 12); },
  surf: () => { soffio(0.30, 1.3, 1000, 4600); beep(200, 700, 0.4, 0.07, 'sine'); buzz(30); segna('onda', 150); bagnaSchermo(0.35); },
  bisarca: () => { if (suona('clacson', 0.40, 0.80)) suona('clacson', 0.40, 0.80, 0, 0.30); else for (const f of [311, 392]) { beep(f, f, 0.16, 0.05, 'sawtooth'); setTimeout(() => beep(f, f * 0.985, 0.42, 0.05, 'sawtooth'), 210); } soffio(0.14, 0.7, 700, 2600); buzz(26); boostKick = 0.8; st.boost = Math.max(st.boost, 0.5); segna('bisarca', 150); },
  cammello: it => { beep(it.i ? 118 : 96, 60, 0.35, 0.12, 'sine'); soffio(0.10, 0.4, 900, 2200); buzz(18); segna('gobba', 100); st.boost = Math.max(st.boost, 0.35); polvere(carW.x, carW.y + 0.3, carW.z, 6, 3, 2); },
  giara: () => { beep(150, 96, 0.3, 0.10, 'sine'); soffio(0.14, 0.5, 700, 2400); buzz(16); polvere(carW.x, carW.y + 0.3, carW.z, 7, 3.2, 2.2); },
  duna: () => { beep(110, 62, 0.35, 0.11, 'sine'); soffio(0.16, 0.6, 700, 2600); buzz(18); segna('duna', 100); st.boost = Math.max(st.boost, 0.4); polvere(carW.x, carW.y + 0.3, carW.z, 8, 3.4, 2.4); },
  basalto: () => { if (suona('slancio', 0.5, 0.82)) { suona('pietra', 0.6, 0.7); for (let i = 0; i < 4; i++) suona('litofono', 0.42, intona(i, 50) / 440, 0, 0.05 * i); } else [98, 147, 196].forEach((f, i) => setTimeout(() => beep(f, f * 1.5, 0.34, 0.08, 'sawtooth'), i * 45)); beep(60, 40, 0.4, 0.12, 'sine'); buzz(24); segna('basalto', 100); boostKick = Math.max(boostKick, 0.5); st.boost = Math.max(st.boost, 0.5); },
  piega: it => { const f = [330, 415, 523][it.i || 0]; if (suona('pagina', 0.66, 1.15)) { suona('slancio', 0.3, 1.1); barra(it.i || 0, 0.34, 0.03); } else beep(f, f * 1.5, 0.24, 0.07, 'triangle'); soffio(0.16, 0.22, 5200, 1500); setTimeout(() => soffio(0.10, 0.2, 2600, 5200), 90); buzz(14); segna('piega', 60); boostKick = Math.max(boostKick, 0.3); },
  cunette: () => { beep(150, 330, 0.26, 0.10, 'sine'); soffio(0.16, 0.5, 900, 2600); buzz(16); segna('gobbe', 80); st.boost = Math.max(st.boost, 0.35); NEVE.neve(carW.x, carW.y + 0.3, carW.z, 6, 3, 2.4); },
  mano: () => { st.boost = Math.max(st.boost, 0.8); boostKick = 0.8; cheerT = 2; segna('mano', 200); polvere(carW.x, carW.y, carW.z, 10, 4, 3); },
  tartaruga: () => { if (suona('legno', 0.70, 0.62)) { suona('tonfo', 0.5, 0.95); suona('boing', 0.20, 1.1, 0, 0.05); } else { beep(210, 130, 0.13, 0.13, 'sine'); beep(620, 380, 0.05, 0.05, 'triangle'); beep(95, 60, 0.20, 0.12, 'sine'); setTimeout(() => beep(330, 520, 0.22, 0.05, 'triangle'), 90); } buzz(18); segna('tartaruga', 100); },
  pavone: () => { st.hopV = 12.5; st.v = Math.max(st.v, 46); st.boost = Math.max(st.boost, 0.8); boostKick = 1; cheerT = 2.2; if (suona('slancio', 0.5, 1)) for (let i = 0; i < 7; i++) barra(i, 0.30, 0.05 * i); else [392, 523, 659, 784, 1047, 1319].forEach((f, i) => setTimeout(() => beep(f, f * 1.5, 0.22, 0.045, 'triangle'), i * 45)); soffio(0.26, 0.9, 500, 3000); buzz([25, 30, 45]); segna('pavone', 150); },
  batteria: () => {},
  foglia: () => { [0, 70, 150].forEach((d, i) => setTimeout(() => beep(170 + i * 40, 420 - i * 60, 0.12, 0.09 - i * 0.02, 'triangle'), d)); soffio(0.08, 0.4, 2400, 500); buzz(15); segna('foglia', 100); } };
function acroAiuto() { const n = +localStorage.getItem('pulli_acro') || 0; if (n < 3 && !scuolaAccesa) { localStorage.setItem('pulli_acro', n + 1); flash('Tocca per l\'acrobazia!', '#7cf0ff'); } } // the first three times
let ariaT = 0, ariaV = 1, capT = 0, toccoT = 9; const CAP = 0.46, ali = { x: 0, v: 0 }; // how long it has been off the ground, and the side it was thrown up from; the leap into a glide: once over backwards, then the wings spring open; how long since the wheels touched
const capriola = it => rotta() || THEME === 'villa' || it.tipo && it.tipo !== 'trampolino' && it.tipo !== 'spettacolo' ? 0 : CAP;
function aliAperte() { st.boost = Math.max(st.boost, 0.7); boostKick = Math.max(boostKick, 0.6); cheerT = 2; cerchio(2.6, 1.2); suona('vela', 0.55, 1.2) || soffio(0.16, 0.5, 500, 1800); buzz(14); }
// the figure of a leap, never the same one twice in a row: 0 once round with the nose down, 1 over backwards, 2 over its outer side. It always ends before the wheels touch; then the two of them stand up with their arms in the air
const FIG = { q: 0, T: 0.6, v: 1, su: 0, on: false }, restaAria = () => { const g = st.crest ? 14 : 20; return (st.hopV + Math.sqrt(Math.max(0, st.hopV * st.hopV + 2 * g * st.hopY))) / g; };
function figura() { const t = restaAria(); FIG.q = t < 0.4 ? 3 : t < 0.52 ? 0 : (FIG.q + 1 + (Math.random() < 0.5 ? 1 : 0)) % 3; /* 3: on a little hop there is no time to go round, only the arms up */ FIG.T = clamp(t - 0.16, 0.34, 0.46); FIG.v = ariaV; FIG.on = true; }
function launch(it) {
  if (st.drift && it && it.glide) sospendi(); // a turbo jump keeps the drift going (same side, same charge); under the hang glider it waits, and goes on at the landing
  st.gs = st.s; st.air = true; st.flare = 0; st.tricked = false; st.hopY = st.rampY; st.rampY = 0;
  if (it.glide && rotta()?.aereo) { st.glide = st.glideUp = true; tp.y0 = tp.y; tp.pitch = st.glidePitch = 0; st._py = undefined; st.boost = Math.max(st.boost, 0.8); beep(140, 420, 0.9, 0.05, 'triangle'); cheerT = 2; flash('Decollo!', '#fff4de'); return; }
  if (it.tipo === 'vescicola') { st.glide = true; st.glideUp = false; st.bolla = 1; st.hopV = 12; tp.y0 = tp.y; st.v = Math.max(st.v, 34); VITA.ingoia(); return; } // Origini: no wings here, the first cell of all carries the kart
  if (it.glide) { st.glide = true; st.glideUp = false; st.hopV = 13; tp.y0 = tp.y; st.v = Math.max(st.v, 36); capT = capriola(it); if (!suona('slancio', 0.50, 0.9)) { beep(300, 700, 0.6, 0.06, 'triangle'); if (!capT) setTimeout(() => beep(700, 1100, 0.4, 0.05, 'sine'), 300); } cheerT = 2; flash(it.tipo === 'tappeto' ? 'Tappeto volante!' : it.tipo === 'trampolino' ? 'Dal trampolino!' : it.tipo === 'camino' ? 'Su per il camino!' : it.tipo === 'smeraldo' ? 'Sul lago di smeraldo!' : 'Planata!', '#5fe1ff'); return; }
  st.hopV = (7 + Math.max(st.v, 20) * 0.12) * (it.salto || 1);
  if (it.clear) { st.hopV = Math.max(st.hopV, 10 * (it.clear - st.s) / Math.max(st.v, 20)); st.v = Math.max(st.v, 34); }
  if (LANCI[it.tipo]) LANCI[it.tipo](it); else beep(400, 900, 0.25, 0.06, 'triangle'); cheerT = 1.2; if (it.tipo !== 'batteria') acroAiuto();
}
function doTrick() {
  if (!st.air || st.tricked || st.glide || phase !== 'race') return;
  st.tricked = true; figura(); st.trick = FIG.T; meta.ev('trick'); suona('stellina', 0.55) || beep(900, 1800, 0.18, 0.06, 'square'); flash('Acrobazia!', '#ffe14d'); cheerT = 1.5;
  cerchio(); for (let k = 0; k < 8; k++) emit(carW.clone().add(new THREE.Vector3(0, 1, 0)), new THREE.Vector3((Math.random() - .5) * 6, 1 + Math.random() * 3, (Math.random() - .5) * 6), [0xffe14d, 0x7cf0ff, 0xff7ad9][k % 3], 0.6, 0.6, true, 3, true);
}
function land() {
  if (st.fly) { st.fly = st.glide = st.air = st.flyDown = false; st.trick = 0; if (st.dSave) riprendi(); st.boost = Math.max(st.boost, 0.8); boostKick = 1; meta.ev('glide'); beep(250, 800, 0.3, 0.07, 'sawtooth'); for (let k = 0; k < 14; k++) { const a = k / 14 * 6.28; emit(carW.clone().add(new THREE.Vector3(0, 0.2, 0)), new THREE.Vector3(Math.cos(a) * 5, 0.8, Math.sin(a) * 5), 0x9fe9ff, 0.8, 0.5, true, 2); } return; }
  if (VOLO() && phase === 'race' && st.glide) { st.glide = st.air = false; st.dSave = null; volLand(); return; }
  st.air = false; st.trick = 0; toccoT = 0; if (st.dSave) riprendi();
  if (st.crest) { st.crest = false; const tk = st.tricked; st.tricked = false; if (!tk) { st.shake = Math.max(st.shake || 0, 0.12); return; } // a plain hop over a crest: no reward
    st.boost = Math.max(st.boost, 0.9); boostKick = 1; flash('Acrobazia turbo!', '#ffb347'); beep(250, 1000, 0.3, 0.07, 'sawtooth'); cheerT = 1.2; return; }
  if (st.glide && st.bolla) { st.glide = false; st.bolla = 0; st.boost = Math.max(st.boost, 0.8); boostKick = 0.8; VITA.pop(); return; }
  if (st.glide) { st.glide = false; meta.ev('glide'); st.boost = Math.max(st.boost, 0.9); boostKick = 1; flash('Atterraggio!', '#5fe1ff'); beep(250, 800, 0.3, 0.07, 'sawtooth'); for (let k = 0; k < 16; k++) { const a = k / 16 * 6.28; emit(carW.clone().add(new THREE.Vector3(0, 0.2, 0)), new THREE.Vector3(Math.cos(a) * 5, 0.8 + Math.random(), Math.sin(a) * 5), 0xfff2d0, 0.9, 0.5, false, 2); } return; }
  meta.ev('jump'); const b = st.tricked ? 1.6 : 0.9; st.boost = Math.max(st.boost, b); st.v = Math.max(st.v, st.tricked ? 46 : 41);
  flash(st.tricked ? 'Super salto turbo!' : 'Salto turbo!', st.tricked ? '#ff9a1f' : '#7cc8ff'); beep(250, 1000, 0.35, 0.08, 'sawtooth'); cheerT = 1.4;
  for (let k = 0; k < 16; k++) { const a = k / 16 * 6.28; emit(carW.clone().add(new THREE.Vector3(0, 0.2, 0)), new THREE.Vector3(Math.cos(a) * 5, 0.8 + Math.random(), Math.sin(a) * 5), 0xfff2d0, 0.9, 0.5, false, 2); }
}
// ---------- the flying car over the city ----------
// VOLA: take off, then the finger steers and points the nose as in every glide. Climbing uses up the charge (the line in the button);
// on the ground it fills again, and a trampoline on a roof throws the car back up with a full charge.
const flyLeft = () => sGoal - st.s; // room left before it has to land
const canFly = () => !VOLO() && THEME !== 'coast' && ['cometa', 'acciaio', 'aereo', 'delorean', 'slitta'].includes(meta.kartId());
const flyEl = $('bFly'), flyBar = flyEl.querySelector('i'), flyTx = flyEl.querySelector('span'); let flyC = 1, flyUp = 0, flyOver = null; st.fly = false;
function toggleFly() { if (phase !== 'race' || !canFly()) return;
  if (st.fly) { st.flyDown = true; flyUp = 0; return; } if (st.air || flyLeft() < 420) return;
  if (st.drift) sospendi(); st.fly = st.air = st.glide = st.glideUp = true; st.flyDown = false; st.crest = false; st.flare = 9; st.glidePitch = 0; tp.pitch = 0; tp.y0 = tp.y; st.hopY = Math.max(0.05, st.rampY); st.rampY = 0; st.hopV = 9; flyUp = 1.5; st.v = Math.max(st.v, 36); beep(260, 900, 0.7, 0.07, 'triangle'); cheerT = 1.6; buzz(30); }
flyEl.addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); toggleFly(); });
addEventListener('keydown', e => { if (e.code === 'KeyF' && !e.repeat) toggleFly(); });
function flyStep(dt, pin) { // vertical speed, walls and roofs
  if (flyLeft() < 380 || phase !== 'race') st.flyDown = true;
  const y = st.y + st.hopY, a = Math.abs(st.u), sd = Math.sign(st.u); let tv; flyUp -= dt;
  if (st.flyDown) tv = st.hopY > 6 ? -13 : -6; else if (flyUp > 0) tv = 12; else if (pin > 0.05 && flyC > 0) { tv = pin * 11; flyC = Math.max(0, flyC - dt * 0.17 * pin); } else tv = pin < 0 ? pin * 13 - 1.2 : flyC > 0 ? -1.2 : -2.8;
  if (st.hopY > 46) tv = Math.min(tv, 0); let lim = st.flyDown ? 8 : 46, floorH = a > ROAD_HW - 0.5 ? st.y + 3.4 : -1e9; flyOver = null; if (THEME !== 'citta') { const q = y - st.y; if (!st.flyDown) lim = THEME === 'roma' ? (q > 24 ? 26 : 10) : q > 16 ? 44 : q > 9 ? 24 : 13; if (a > ROAD_HW - 0.5) floorH = Math.max(floorH, heightAt(st.s, st.u) + 4); }
  for (const [, g] of chunks) { for (const b of g.userData.blocks || []) if (b.sd === sd && st.s > b.s0 - 55 && st.s < b.s1 + 3) { if (b.top + 1.4 > y) lim = Math.min(lim, b.u0 - 2.6); else if (a > b.u0 - 1 && st.s > b.s0 - 2) { floorH = Math.max(floorH, b.top + 1); } }
    for (const t of g.userData.tramps || []) { const ds = t.s - st.s, du = t.u - st.u, h = y - t.y; if (ds > -9 && ds < 48 && Math.abs(du) < 11 && h > -1.5 && !st.flyDown) { st.u += clamp(du, -9, 9) * Math.min(1, dt * 1.6); lim = 46; if (h < 14 && flyUp <= 0 && pin <= 0.05 && ds < 30) tv = Math.min(tv, -h / Math.max(0.25, ds / Math.max(st.v, 10))); } // a little help to hit it
      if (Math.abs(ds) < 9 && Math.abs(du) < 5.6 && h < 1.6 && h > -2.5 && st.hopV <= 0.5) { flyUp = 1.45; st.hopV = 17; tv = 13; flyC = 1; t.hit = 1; st.v = Math.max(st.v, 42); meta.ev('bounce'); flash('Rimbalzo!', '#5fe1ff'); beep(180, 760, 0.35, 0.09, 'sine'); buzz(35); cheerT = 1.4; for (let k = 0; k < 18; k++) { const q = k / 18 * 6.28; emit(carW.clone(), new THREE.Vector3(Math.cos(q) * 7, 1 + Math.random() * 2, Math.sin(q) * 7), k % 2 ? 0x5fe1ff : 0xff5fae, 0.6, 0.7, true, 3, true); } } } }
  if (a > lim) st.u = sd * Math.max(lim, a - 26 * dt); st.hopV = lerp(st.hopV, tv, 1 - Math.exp(-dt * (flyUp > 0 ? 3 : 4.5)));
  if (y < floorH && flyUp <= 0) { st.hopV = Math.max(st.hopV, Math.min(9, (floorH - y) * 6)); st.u -= sd * 9 * dt; } } // off the road it never touches the ground: it skims and drifts back over the asphalt
const pods = [[-1, 1.4], [1, 1.4], [-1, -1.4], [1, -1.4]].map(([x, z]) => { const m = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.05, 8, 28).rotateX(Math.PI / 2), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.5, 1.9, 2.4), toneMapped: false })); m.position.set(x * 0.86, -0.12, z); m.visible = false; car.add(m); return m; });
function flyFx(dt) { if (st.fly && !st.air) { st.fly = st.flyDown = false; } const c = canFly() && phase === 'race', on = st.fly; flyEl.classList.toggle('show', c && (on || flyLeft() > 420)); if (flyEl.classList.contains('on') !== on) { flyEl.classList.toggle('on', on); flyTx.textContent = on ? 'ATTERRA' : 'VOLA'; } if (c) flyBar.style.transform = 'scaleX(' + flyC.toFixed(2) + ')';
  if (!on) flyC = Math.min(1, flyC + dt * 0.22); pods.forEach((m, i) => { const sl = meta.kartId() === 'slitta'; m.visible = on && meta.kartId() !== 'aereo' && !sl; if (on && sl && Math.random() < 0.4) emit(m.localToWorld(new THREE.Vector3(0, 0.1, -0.6)), new THREE.Vector3((Math.random() - .5) * 2, -1.2, (Math.random() - .5) * 2).addScaledVector(fwd, st.v * 0.6), Math.random() < 0.5 ? 0xffd76a : 0xffffff, 0.22, 0.7, true, 1); // the sleigh leaves golden sparkles
    if (m.visible) { m.scale.setScalar(1 + 0.12 * Math.sin(T * 14 + i)); if (Math.random() < 0.35) emit(m.localToWorld(new THREE.Vector3(0, -0.1, 0)), new THREE.Vector3((Math.random() - .5), -4, (Math.random() - .5)).addScaledVector(fwd, st.v * 0.75), 0x7fe9ff, 0.3, 0.3, true, 0); } });
  for (const [, g] of chunks) for (const t of g.userData.tramps || []) if (t.hit > 0) { t.hit = Math.max(0, t.hit - dt * 1.4); t.m.userData.net.position.y = 0.9 - 0.8 * Math.sin(t.hit * 14) * t.hit; } }
// ---------- what the wheels leave behind: furrows where the ground is soft (sand, snow, earth), almost nothing on the asphalt ----------
// (a rolling tyre does not mark a road: there is a hint of shine, and a faint shade of rubber only while it slides or brakes)
const TN = isMobile ? 90 : 150, trP = new Float32Array(TN * 4 * 3), trA = new Float32Array(TN * 4), trC = new Float32Array(TN * 4 * 3), trG = new THREE.BufferGeometry(), trL = []; trG.setAttribute('position', new THREE.BufferAttribute(trP, 3)); trG.setAttribute('al', new THREE.BufferAttribute(trA, 1)); trG.setAttribute('col', new THREE.BufferAttribute(trC, 3));
{ const ix = []; for (let i = 0; i < TN - 1; i++) for (const o of [0, 2]) { const a = i * 4 + o; ix.push(a, a + 4, a + 1, a + 1, a + 4, a + 5); } trG.setIndex(ix); }
const trM = new THREE.Mesh(trG, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2, vertexShader: 'attribute float al; attribute vec3 col; varying float vA; varying vec3 vC; void main(){ vA=al; vC=col; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: 'varying float vA; varying vec3 vC; void main(){ gl_FragColor=vec4(vC,vA); }' })); trM.frustumCulled = false; trM.renderOrder = 1; scene.add(trM);
const TRC = Object.fromEntries(Object.entries({ costa: 0x5a5046, neve: 0x59647e, isola: 0x8a7350, vulcano: 0x7c6748, deserto: 0x7a4a32, faro: 0x4a4a2c, coast: 0x7d6a48, vita: 0x3a2618 }).map(([k, v]) => [k, new THREE.Color(v)])), GOMMA = new THREE.Color(0x17171a), LUCE = new THREE.Color(0xdfe6ee), GRAFFIO = new THREE.Color(0xeef8ff), trK = new THREE.Color(); let trS = -1e9;
// how soft the ground is under a wheel, from 0 (clean asphalt) to 1
const morbido = (s, u) => { if (!TRC[THEME]) return 0; const e = Math.abs(u), bordo = sstep(9.4, 11.4, e); return Math.max(bordo, THEME === 'neve' ? 0.15 : THEME === 'vita' && fossoK(s) > 0.5 && !sulPonte(s) && s > 620 ? 0.22 : 0); };
function trailTick() { trM.visible = phase !== 'menu' && !rotta(); if (!trM.visible) { trL.length = 0; trS = -1e9; return; } if (st.s < trS || st.s - trS > 8) { trL.length = 0; } else if (st.s - trS < 0.7) return; trS = st.s;
  const w = [], a = [], c = [], via = st.air || st.hopY > 0.25 || nuoto || !!(st.tg && st.tg.Y), stride = st.drift ? 0.02 + 0.02 * st.presa : st.spin > 0 ? 0.08 : 0;
  for (const x of [-0.98, -0.7, 0.7, 0.98]) { const p = new THREE.Vector3(x, 0, -1.4).applyMatrix4(car.matrixWorld), q = project(p.x, p.z, st.s), gh = THEME === 'neve' && geloK(q.s) > 0.3, k = gh ? 0 : morbido(q.s, q.u); w.push(p.x, groundAt(q.s, q.u) + 0.035, p.z); const duro = Math.max(0.025, stride);
    trK.copy(gh ? GRAFFIO : stride ? GOMMA : LUCE); if (k > 0) trK.lerp(TRC[THEME], THEME === 'vita' ? 1 : sstep(0, 0.35, k)); c.push(trK.r, trK.g, trK.b); a.push(via ? 0 : gh ? (stride ? 0.5 : 0.14) : lerp(duro, (st.tg ? 0.24 : 0.55) * (Math.abs(x) > 0.9 ? 0.3 : 1), k)); } /* on the ice the wheels leave white scratches */ trL.push({ w, a, c }); if (trL.length > TN) trL.shift();
  for (let i = 0; i < TN; i++) { const e = trL[Math.min(i, trL.length - 1)], f = i >= trL.length ? 0 : Math.min(1, i / 25); trP.set(e.w, i * 12); trC.set(e.c, i * 12); for (let q = 0; q < 4; q++) trA[i * 4 + q] = e.a[q] * f; } trG.attributes.position.needsUpdate = trG.attributes.al.needsUpdate = trG.attributes.col.needsUpdate = true; }
// only the messages that matter; everything else is told by the picture and the sound
const ZITTO = /^(Decollo|Volo perfetto|Planata|Acrobazia|Atterraggio|Salto turbo|Super salto|Rimbalzo|Sott|Combo|Vortice|Turbo!|Sportellata|Travolta|Colpita|Bum|Cocco in testa|Tempesta|Salta il)/;
function flash(text, color, ms = 900) { if ((phase === 'race' || phase === 'gioco' && (UOVA() || SALA())) && ZITTO.test(text)) return; const d = $('drift'); d.textContent = text.replace(/[\u{1F000}-\u{1FAFF}\u2600-\u27BF\uFE0F]/gu, '').replace(/ {2,}/g, ' ').trim(); d.style.color = color; d.style.opacity = 1; clearTimeout(flash.t); flash.t = setTimeout(() => d.style.opacity = 0, ms); }

// (each crowd has a shape of its own: lesto.js)
const folle = g => g.traverse(o => { if (o.isInstancedMesh) o.geometry = gemella(o.geometry, o); });
function dropChunk(g) { scene.remove(g); ricorda(g); rendiFogli(); for (const [o, a, b] of g.userData.grosse || []) { sciogli(a, o); sciogli(b, o); } g.traverse(o => { if (o.isInstancedMesh) { o.dispose(); sciogli(o.geometry, o); } if (o.geometry && (!o.userData.keep || o.userData.mia) && !o.isSprite) o.geometry.dispose(); }); } // mia: a shape that nobody else uses
let pend = null; // the chunk being built a step per frame
// a stretch that is ready does not appear all at once: its surfaces are prepared in the background, then its pieces reach the graphics card a few at a time (it is eight hundred metres away)
// every picture of the course goes to the graphics card before the start, a few at a time: during the race each one would stop the image for a moment
const figure = (m, S) => { for (const k in m) if (m[k]?.isTexture) S.add(m[k]); for (const U of [m.uniforms, renderer.properties.get(m).uniforms]) for (const k in U || {}) { if (U !== m.uniforms && k in m) continue; /* (there it may still have the picture of the time before) */ const v = U[k]?.value; if (v?.isTexture) S.add(v); else if (Array.isArray(v)) for (const t of v) if (t?.isTexture) S.add(t); } }; // the pictures of a surface (its program may use some that only it knows)
const immagini = radice => { const S = new Set(), M = new Set(); radice.traverse(o => { for (const m of [].concat(o.material || [])) M.add(m); }); for (const m of M) figure(m, S); return [...S]; };
const manda = t => { if (t.isRenderTargetTexture || t.isVideoTexture || !t.version || renderer.properties.get(t).__version === t.version || !(t.image?.width || t.image?.length || t.image?.data)) return 0; /* (in this order: to ask for the picture is to have it drawn) */ try { renderer.initTexture(t); } catch { /* it will be sent when it is seen */ } return 1; };
async function mandaImmagini(radice) { let t0 = performance.now(); for (const t of immagini(radice)) { if (manda(t) && performance.now() - t0 > 12) { await new Promise(ok => setTimeout(ok, 0)); t0 = performance.now(); } } }
// (its surfaces are worked out a few milliseconds per frame: all together they would stop the image for a moment)
const notati = new WeakSet(), fatteM = new WeakMap() /* which shapes of program each surface has been through: alone, in a crowd, in a coloured crowd */, svela = []; function scopri(c, g, nascondi = true) { notati.add(g); const q = { c, g, L: [], K: [], O: [], F: null, att: 0, ok: !renderer.compileAsync }, visti = new Set(), foglie = new Set(); g.traverse(o => { if (o.isMesh || o.isPoints || o.isSprite || o.isLine) { if (nascondi && o.layers.mask !== 1 << 30 && (nascondi === true || nascondi(o))) { q.L.push([o, o.layers.mask]); o.layers.set(30); } if (o.castShadow && o.customDepthMaterial && !ombreFatte.has(o.customDepthMaterial)) { ombreFatte.add(o.customDepthMaterial); q.O.push(o); } let nuovo = false; for (const m of [].concat(o.material)) { const v = (o.isInstancedMesh ? o.instanceColor ? 2 : 1 : 0) + ' ' + o.receiveShadow + !!o.geometry.attributes.color, no = fatteM.get(m) || fatteM.set(m, new Set()).get(m); if (nascondi !== true && no.has(v) && renderer.properties.get(m).currentProgram) continue; no.add(v); RESTI.M.add(m); const k = m.id + '|' + v; if (!visti.has(k)) { visti.add(k); nuovo = true; if (m.userData.foglie) foglie.add(m); } } if (nuovo) q.K.push(o); } }); if (q.L.length > 1) { const R = new Map(q.L.map(e => [e, mole(e[0])])); q.L.sort((a, b) => R.get(a) - R.get(b)); } /* (they are taken from the end: the ground first, then what stands on it) */ if (foglie.size) q.F = dipingi(foglie); q.T = immagini(g); q.T.forEach(inCoda); if (!q.K.length && !q.O.length) q.ok = true; if (q.K.length || q.O.length || q.L.length || q.T.length) svela.push(q); }
// a shadow drawn with a material of its own (feathers that bend, leaves that sway) is worked out before the first time as well
const ombreFatte = new WeakSet(); function ombraPronta(o) { if (!renderer.shadowMap.enabled || !sun.shadow.map) return; const p = o.isInstancedMesh ? new THREE.InstancedMesh(o.geometry, o.customDepthMaterial, 1) : new THREE.Mesh(o.geometry, o.customDepthMaterial), T0 = renderer.getRenderTarget(), nebbia = scene.fog; if (o.instanceColor) p.instanceColor = o.instanceColor; scene.fog = null; renderer.setRenderTarget(sun.shadow.map); renderer.compile(p, camera, scene); renderer.setRenderTarget(T0); scene.fog = nebbia; }
function prepara(q) { if (phase === 'menu' && q.att > 2) return; /* (while somebody is choosing, a few at a time) */ if (!q.K.length) { ombraPronta(q.O.pop()); if (!q.O.length && !q.att) q.ok = true; return; } const t0 = performance.now(), fine = () => { if (!--q.att && !q.K.length && !q.O.length) q.ok = true; }; q.att++; renderer.compileAsync({ traverse: f => { do f(q.K.pop()); while (q.K.length && performance.now() - t0 < 3); }, traverseVisible() {} }, camera, scene).then(fine, fine); if (!q.K.length) setTimeout(() => { q.ok = true; }, 2500); }
// whatever enters the world by itself (a scene of its own, a model that arrives late) is prepared too, before it is seen
let conosciuti = false; const tuttoNoto = () => { conosciuti = true; for (const o of scene.children) notati.add(o); }, contati = new WeakMap(); function novita(c0) { if (!conosciuti) tuttoNoto(); const N = []; for (const [c, g] of chunks) if (!notati.has(g)) scopri(c, g, false); /* the stretches built all at once, at the start, are never hidden */ for (const o of scene.children) if (!notati.has(o) && !(pend && o === pend.g)) { notati.add(o); if (!o.isLight && !o.isCamera) N.push(o); } for (const [c, g] of chunks) { const n = g.children.length, k = contati.get(g); if (k !== undefined && n > k) for (const o of g.children.slice(k)) if (!notati.has(o)) scopri(c, o, Math.abs(c - c0) > 1); contati.set(g, n); } for (const o of nuovi.splice(0)) if (o.parent && !o.isLight && !notati.has(o)) N.push(o); if (N.length) arrivi(N); }
SCENE.scopri = (s, g) => scopri(Math.floor(s / 160), g);
SCENE.dici = (t, c, ms) => flash(t, c, ms); // one short line on the screen, for the modules that this file loads later (the nests)
function mole(o) { const g = o.geometry; if (!g?.attributes?.position || [].concat(o.material).every(m => m?.transparent)) return -1; if (!g.boundingSphere) g.computeBoundingSphere(); return g.boundingSphere.radius * Math.abs(o.scale.x) || 0; }
// a model that lands inside a group already standing is noticed too, however deep: it stays hidden only while something of it still has to be worked out
const nuovi = []; { const metti = THREE.Object3D.prototype.add; THREE.Object3D.prototype.add = function (...L) { metti.apply(this, L); if (conosciuti && phase !== 'menu') { let q = this; while (q.parent) q = q.parent; if (q === scene && this !== scene) for (const o of L) if (o?.isObject3D && !notati.has(o)) nuovi.push(o); } return this; }; }
const freddo = o => { let f = false; o.traverse(q => { if (!f && (q.isMesh || q.isPoints || q.isSprite || q.isLine)) f = [].concat(q.material).some(m => m && !renderer.properties.get(m).currentProgram); }); return f; };
// (what has all its surfaces ready is not hidden, but its shapes still have to be sent to the card: whoever is far away comes in a few at a time)
const lontanoN = new THREE.Vector3(), daLontano = o => { const g = o.geometry; if (!g || o.isSkinnedMesh || !nuova(g)) return false; const q = o.isInstancedMesh ? o : g; if (!q.boundingSphere) q.computeBoundingSphere(); const b = q.boundingSphere; if (!b || !(b.radius < 1e5)) return false; o.updateWorldMatrix(true, false); lontanoN.copy(b.center).applyMatrix4(o.matrixWorld); return lontanoN.distanceTo(camera.position) - b.radius * o.matrixWorld.getMaxScaleOnAxis() > 80; };
function arrivi(L) { const F = [], C = []; for (const o of L) { notati.add(o); (freddo(o) ? F : C).push(o); } for (const [Q, su] of [[F, true], [C, phase === 'race' && daLontano]]) if (Q.length) scopri(1e6, { traverse: f => { for (const o of Q) o.traverse(f); }, get parent() { return Q.some(o => o.parent); } }, su); }
function svelaTick(c0) { novita(c0); { let q = null; /* the nearest first: a scene that was just made must not wait behind stretches a kilometre away */ for (const e of svela) if ((e.K.length || e.O.length) && Math.abs(e.c - c0) > 1 && (!q || Math.abs(e.c - c0) < Math.abs(q.c - c0))) q = e; if (q && !q.g.parent) q.K.length = q.O.length = 0; else if (q && q.F) { if (q.F.next().done) q.F = null; } else if (q && renderer.compileAsync) prepara(q); } for (let i = svela.length - 1; i >= 0; i--) { const q = svela[i]; if (Math.abs(q.c - c0) > 1 && !window.__ts && q.g.parent) continue; for (const [o, m] of q.L) { o.layers.mask = m; daVedereUno(o); if (m === 1) sfuma(o, phase === 'intro' ? 0.25 : 0.45); } if (q.g.userData) q.g.userData.dir = null; /* (dirada decides again what is too small to be seen) */ svela.splice(i, 1); } /* what is near, first of all and all at once */
  for (let i = svela.length - 1, n = 3; i >= 0 && n > 0; i--) { const q = svela[i]; if (!q.ok) continue; if (!q.dopo) { q.dopo = true; q.T = immagini(q.g); q.T.forEach(inCoda); } /* (once its programs are ready, also the pictures only they know) */ if (q.T.some(t => daDipingere.has(t))) continue; let m = 0; while (q.T.length && !m) m = manda(q.T.pop()); if (m) return; for (; n > 0 && q.L.length; n--) { const [o, m] = q.L.pop(); o.layers.mask = m; daVedereUno(o); if (m === 1) sfuma(o, phase === 'intro' ? 0.25 : 1.3); /* (velo.js: it comes in softly) */ if (q.g.userData) q.g.userData.dir = null; } if (!q.L.length) svela.splice(i, 1); } }
// at a start nothing stays hidden: all of it is prepared there, behind the words
function svelaTutto() { for (const q of svela.splice(0)) { if (q.g.ripasso) { svela.unshift(q); continue; } for (const [o, m] of q.L) o.layers.mask = m; if (q.g.userData) q.g.userData.dir = null; } for (const o of nuovi.splice(0)) notati.add(o); }
// before the start every surface of the course is prepared, so that nothing has to be worked out while you drive
// (and what is seen only later: the eggs, and the shadow of each kind of thing, one invisible speck for each)
let scorta = null; function faiScorta() { if (scorta) { scene.add(scorta); return; } scorta = new THREE.Group(); const q = new THREE.PlaneGeometry(1e-3, 1e-3), t = new THREE.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1); t.needsUpdate = true; const metti = o => { o.castShadow = true; o.frustumCulled = false; scorta.add(o); };
  if (renderer.shadowMap.enabled) for (const [map, alphaTest] of [[null, 0], [t, 0], [t, 0.5]]) for (const side of [THREE.FrontSide, THREE.DoubleSide]) { const m = new THREE.MeshBasicMaterial({ side, map, alphaTest }); for (const k of [0, 1, 2]) { const o = k ? new THREE.InstancedMesh(q, m, 1) : new THREE.Mesh(q, m); if (k === 2) o.setColorAt(0, new THREE.Color(1, 1, 1)); metti(o); } }
  if (renderer.shadowMap.enabled) for (const side of [THREE.FrontSide, THREE.DoubleSide]) { const g = new THREE.PlaneGeometry(1e-3, 1e-3), n = g.attributes.position.count, w = new Float32Array(n * 4), osso = new THREE.Bone(); for (let i = 0; i < n; i++) w[i * 4] = 1; g.setAttribute('skinIndex', new THREE.Uint16BufferAttribute(new Uint16Array(n * 4), 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(w, 4)); const o = new THREE.SkinnedMesh(g, new THREE.MeshBasicMaterial({ side })); o.add(osso); o.bind(new THREE.Skeleton([osso])); metti(o); } // (whoever dances or walks has a shadow of another kind)
  metti(new THREE.Mesh(q, soffioM)); metti(new THREE.Mesh(q, fischioG.material)); for (const k of ['uovo', 'rosso', 'seme']) { const o = pezzo(k); o.scale.setScalar(1e-3); metti(o); } scene.add(scorta); }
// (one picture of everything, also of what is behind the camera, while the words are still there: so everything has been in the hands of the phone once)
function provaTutto() { const L = []; scene.traverse(o => { if (o.frustumCulled && (o.isMesh || o.isPoints || o.isSprite || o.isLine)) { o.frustumCulled = false; L.push(o); } }); try { for (const k of [0, 1]) renderer.render(scene, camera); const ac = renderer.autoClear; renderer.autoClear = false; renderer.render(gocceScena(), camera); renderer.autoClear = ac; /* (the drops on the lens too: nothing of them shows, but their programs are ready) */ } finally { for (const o of L) o.frustumCulled = true; scene.remove(scorta); } giaVisti(scene); occhiateVia(); daVedere(scene); }
// another course: what the one before has left in the hands of the phone, and is not in this scene, gives its place back. Twelve courses one after the other would be a gigabyte, and the phone would close the page. (Whatever is needed again is drawn and sent again by itself.)
veloMare(water);
const vistaSalta = g => g.userData.intera || g.name === 'semi' || g.name === 'veli' || g.name === 'compagnie' || g === car || g === ghost || g === nest || g === volNest || bots.some(b => b.mesh === g) || [...chunks.values()].includes(g);
// the seeds of the course that is being looked at: all the surfaces it will need are made ready while somebody is choosing (semi.js)
function buttaSemi(G) { const M = new Set(), T = new Set(); scene.traverse(o => { for (const m of [].concat(o.material || [], o.customDepthMaterial || [])) M.add(m); }); for (const m of M) figure(m, T); G.traverse(o => { if (!o.geometry) return; o.geometry.dispose(); if (o.isInstancedMesh) o.dispose(); const m = o.customDepthMaterial || o.material; if (M.has(m)) return; M.add(m); const S = new Set(); figure(m, S); for (const t of S) if (!T.has(t) && !t.isRenderTargetTexture && !t.isVideoTexture) rendi(t); m.dispose(); }); }
const semiPronti = () => acceso && !pend && !inViaggio(goalSec, false) && !(THEME === 'vita' && !GIRO && !vitaOn) && !(THEME === 'jazz' && !GIRO && !parataOn), semiCura = () => { if (phase === 'menu') semiTick(goalSec, semiPronti(), (g, G) => { notati.add(G); scopri(1e6, g); }, buttaSemi); };
let corsa = null; function sgombera() { const k = trackNow() + goalSec, altra = corsa !== null && corsa !== k, M = new Set(), G = new Set(), T = new Set(); corsa = k; if (altra) { vistaScorda(); const L = GIRO ? TOUR.map(q => q[1]) : [THEME]; aheadSolo(L); horizonSolo(L); if (intorno && !intorno.visible && intorno.parent) { libera(intorno); intorno = null; } } scene.traverse(o => { if (o.geometry) G.add(o.geometry.madre || o.geometry); for (const m of [].concat(o.material || [])) M.add(m); }); for (const q of [ripasso?.k === k && ripasso.M, ripassate.get(k)]) for (const m of q || []) M.add(m); if (altra) for (const q of ripassate.keys()) if (q !== k) ripassate.delete(q); /* (ripasso: they are of this course too) */
  for (const g of RESTI.G) if (!G.has(g)) g.dispose(); RESTI.G.clear(); if (altra) { for (const m of M) figure(m, T);
  for (const m of RESTI.M) if (!M.has(m)) { const S = new Set(); figure(m, S); for (const t of S) if (!T.has(t) && !t.isRenderTargetTexture && !t.isVideoTexture) rendi(t); m.dispose(); } RESTI.M.clear(); } for (const m of M) RESTI.M.add(m); }
async function rivaliPronti() { for (const b of bots) { if (!b.on || b.mesh.userData.lod) continue; lodFatti = 0; vistaBot(b); await new Promise(ok => setTimeout(ok, 0)); } if (nest?.userData.si && !VOLO()) { const dopo = ms => new Promise(ok => setTimeout(ok, ms)); await Promise.race([Promise.all([chiamaFamiglia(), nest.userData.pronto]), dopo(1600)]); nidoPresto(); } }
const temaNido = () => GIRO || VOLO() ? '' : temaDi(THEME), chiamaFamiglia = () => { const n = temaNido(), p = Promise.all([famigliaCarica(razzaDi(THEME, GIRO), !GIRO && THEME === 'vita' ? 'omino' : ''), n && temaCarica(n).catch(() => {})]); if (!famigliaPronta() || n && !tema(n)) segui(p, 'qui', true); return p; }; /* (nidi.js: the nest of this course) */ let famT = 0; const famigliaPresto = () => { const via = () => { if (phase !== 'menu') return; if (!acceso || inViaggio(goalSec, false)) { famT = setTimeout(via, 500); return; } const p = VOLO() || meta.GIOCHI[goalSec] ? Promise.resolve() : chiamaFamiglia(); p.then(() => { if (phase === 'menu' && AC) rumoriPer(); chiamate('dopo'); }); }; clearTimeout(famT); famT = setTimeout(via, 2500); }; // it comes while the course is being chosen, after the course itself: by the start it is there. Then the sounds, and the pictures of the workshop
const segno = n => performance.mark('via ' + n); let scaldando = false; function scalda() { for (const g of chunks.values()) { lontaniDi(g); g.userData.dir = null; } const via = () => { if (!scaldando) return; scaldando = false; $('go').textContent = $('go').dataset.t || $('go').textContent; $('start').classList.add('hide'); last = performance.now(); }; if (!renderer.compileAsync || window.__ts) { $('start').classList.add('hide'); return; } scaldando = true; segno('tocco'); semiOra(goalSec, buttaSemi); lavora(semiResto()); faiScorta(); setTimeout(() => scene.remove(scorta), 9000); $('go').dataset.t = $('go').textContent; $('go').textContent = 'Si parte…'; setTimeout(() => { const finiti = async () => { segno('programmi'); while (lavoriTick(14)) await new Promise(ok => setTimeout(ok, 0)); segno('disegni'); }, pronti = () => ripassato.then(finiti).then(() => vistaPronta(scene, vistaSalta, camera)).then(() => segno('lontane')).then(rivaliPronti).then(() => segno('rivali')).then(() => mandaImmagini(scene)).then(() => { segno('immagini'); if (scaldando) provaTutto(); else daVedere(scene); segno('prova'); return occhiate(camera, 1200); }).then(() => segno('occhiate')).then(via, via); if (GIRO) preparaStrade(TOUR.map(q => q[1])); aheadPronti(GIRO ? TOUR.map(q => q[1]) : [THEME], g => renderer.compileAsync(g, camera, scene).catch(() => {})); tuttoNoto(); svelaTutto(); const t0 = performance.now(), ripassato = (async () => { while (scaldando && ripassoTick(12) && performance.now() - t0 < 1700) await new Promise(ok => setTimeout(ok, 0)); segno('ripasso'); })(); riflessiPronti(); renderer.compileAsync(gocceScena(), camera).catch(() => {}); renderer.compileAsync(scene, camera).then(pronti, pronti); setTimeout(via, 4500); }, 30); }
// each stretch of the Gran Tour is built with its own landscape
const inTheme = (c, f) => { if (!GIRO) return f(); const o = useTheme(TOUR[tourSeg(c * 160 + 1)][1]); try { return f(); } finally { useTheme(o); } };
let tourSh = -1e9;
function tourTick() { // the landscapes melt into each other: ground, road, plants, sky and light change little by little along the way
  if (!GIRO) return; setTourS(st.s); const t = TOUR[tourSeg(st.s)][1]; if (THEME !== t) { useTheme(t); applyTheme(t, phase === 'race'); dayK = 0; dayKShown = 0; applyTimeK(0); tourSh = st.s; } else if (Math.abs(st.s - tourSh) > (luceMix(st.s).w > 0 ? 0.2 : 2)) { applyTimeK(dayK); dayKShown = dayK; tourSh = st.s; } }
// a road that bends back on itself brings near, as the crow flies, stretches that are still far along the way: a hill three hundred metres off must not arrive while one is looking at it
const vicino = { k: '', L: [] }; function vicini(c0, da) { const k = goalSec + '|' + c0 + '|' + da; if (vicino.k === k) return vicino.L; vicino.k = k; const L = vicino.L = []; if (THEME === 'villa' || THEME === 'arena') return L; const e = worldAt(c0 * 160 + 80, 0), h = pathAt(c0 * 160 + 80, {}).h; for (let c = c0 + da + 1; c <= c0 + da + 3 && c < 29; c++) for (let s = c * 160; s <= c * 160 + 160; s += 32) { const q = worldAt(s, 0), x = q.x - e.x, z = q.z - e.z; if (Math.hypot(x, z) < 560 && Math.cos(Math.atan2(x, z) - h) > 0.3) { L.push(c); break; } } return L; }
// what is done to a stretch once all its things stand in it, a bite at a time
function* rifinita(g, c) { yield* bakePassi(g, null, true); yield; folle(g); lontaniDi(g); yield; yield* soppesa(g, c); }
// ---------- the dress rehearsal ----------
// Before the start the whole course is put up and taken down once, where nobody sees it: a bite in every picture while one is choosing, the rest behind the words «Si parte…». What is worked out only the first time (the coarse shapes
// of what is far away, the leaves painted in code, the parts that a scene puts together by itself) is there before the kart arrives. It is what a race before this one would have left behind, and nothing else.
let ripasso = null; const ripassate = new Map(); // the courses already gone through: the surfaces found on them
function* ripassa(R) { const M = R.M; for (let c = 0; c < 30; c++) { if (chunks.has(c)) continue; const it = buildChunkSteps(c, extras); let r; try { for (;;) { r = inTheme(c, () => it.next()); if (r.done) break; yield; } } finally { it.return(); }
    const g = r.value; scene.remove(g); notati.add(g); try { yield; const f = rifinita(g, c); for (;;) { r = inTheme(c, () => f.next()); if (r.done) break; yield; }
      const L = [], foglie = new Set(); g.traverse(o => { if (o.isMesh || o.isPoints || o.isSprite || o.isLine) { L.push(o); for (const m of [].concat(o.material)) { M.add(m); if (m.userData.foglie) foglie.add(m); } } }); yield; yield* dipingi(foglie); yield;
      scopri(1e6, { ripasso: true, traverse: f => L.forEach(f), get parent() { return ripasso === R; } }, false); yield; } /* (its surfaces and pictures: the guard has them made ready, one in every picture) */
    finally { dropChunk(g); for (let i = boats.length - 1; i >= 0; i--) if (!boats[i].parent || !boats[i].parent.parent) boats.splice(i, 1); } } }
// true: there is still something to do
function ripassoTick(ms) { const k = trackNow() + goalSec; if (ripasso && ripasso.k !== k) ripassoVia(); if (ripassate.has(k) || pend || VOLO() || meta.GIOCHI[goalSec] || inViaggio(goalSec, false)) return false; if (!ripasso) { ripasso = { k, M: new Set(), it: null }; ripasso.it = ripassa(ripasso); }
  const t0 = performance.now(); do { let r; try { r = ripasso.it.next(); } catch (e) { console.warn('Ripasso', e); r = { done: true }; } if (r.done) { ripassate.set(k, ripasso.M); return false; } } while (performance.now() - t0 < ms); return true; }
function ripassoVia() { const R = ripasso; ripasso = null; if (R) R.it.return(); }
// a little in every picture of the menu, once the seeds are done, and the rest behind the words. What was not in time is left alone: the presentation must run smooth, and then there is a real course to build
const ripassoCura = () => { if (phase === 'menu') { if (semiPronti() && semiStato().fatto) ripassoTick(3); } else if (ripasso) ripassoVia(); };
const smetti = () => { if (!pend) return; if (pend.g) dropChunk(pend.g); else pend.it.return(); pend = null; }; // a stretch half built that nobody needs any more
function updateChunks(buildAll) {
  if (rotta() || THEME === 'sala' || THEME === 'artico') { svelaTick(-9); return; } // the courses that are flown are one piece: no road, no chunks (but whatever the guard has hidden must come back there too)
  const c0 = Math.floor(st.s / DS / CH);
  const AHEAD = (isMobile ? 5 : 7) + (GFX === 'hd' ? 2 : GFX === 'risparmio' ? -1 : 0) - (cura.lontano > 1 ? 1 : 0);
  if (buildAll) smetti();
  const via = []; for (const [a, b] of incroci()) for (const [x, y] of [[a, b], [b, a]]) if (st.s > x - 480 && st.s < x + 40) for (const c of new Set([Math.floor((y - 50) / 160), Math.floor((y + 50) / 160)])) if (c >= 0) via.push(c); // the other level of a crossing ahead
  const tieni = cura.lontano > 1 ? via : via.concat(vicini(c0, AHEAD));
  if (pend) { if ((pend.c < c0 - 1 || pend.c > c0 + AHEAD) && !tieni.includes(pend.c)) smetti(); else { const urgent = Math.abs(pend.c - c0) <= 1, t0 = performance.now(); let r; do { r = inTheme(pend.c, () => pend.it.next()); if (r.done && !pend.g) { pend.g = r.value; pend.g.visible = false; pend.it = rifinita(pend.g, pend.c); r = { done: false }; if (!urgent) break; } } while (!r.done && (urgent || pend.g && performance.now() - t0 < 2.2)); if (r.done) { pend.g.visible = true; chunks.set(pend.c, pend.g); scopri(pend.c, pend.g); pend = null; } } }
  svelaTick(c0);
  const vuoi = []; for (let c = c0 - 1; c <= c0 + AHEAD; c++) vuoi.push(c); for (const c of vuoi.concat(tieni)) if ((c >= 0 || THEME === 'roma') && !chunks.has(c) && !(pend && pend.c === c)) {
    if (buildAll || Math.abs(c - c0) <= 1) { const g = inTheme(c, () => buildChunk(c, extras)); bake(g, null, true); folle(g); lontaniDi(g); chunks.set(c, g); } else if (!pend) pend = { c, it: buildChunkSteps(c, extras) };
  }
  for (const [c, g] of chunks) if ((c < c0 - 2 || c > c0 + AHEAD + 1) && !tieni.includes(c)) {
    dropChunk(g); chunks.delete(c);
    for (let i = boats.length - 1; i >= 0; i--) if (!boats[i].parent || !boats[i].parent.parent) boats.splice(i, 1);
  }
  for (const [c, g] of chunks) { if (g.userData.lod) g.userData.lod(c - c0); dirada(g, via.includes(c) ? 0 : c - c0, c); ombreDi(g, via.includes(c) ? 0 : Math.max(c * CH * DS - st.s, st.s - (c + 1) * CH * DS)); }
  radeTick();
}
// the shadows are drawn on a square of ground around the kart. What stands farther than its own shadow can reach has none to cast there: with a high sun a palm sixty metres away, with a low one a palace much farther. d = how many metres to the stretch
const OMBRA = isMobile ? 58 : 80;
function ombreDi(g, d) { const U = g.userData; if (!U.ombre) { U.ombre = []; g.traverse(o => { const q = o.geometry; if (!o.isMesh || !o.castShadow || !q?.attributes.position) return; if (!q.boundingBox) q.computeBoundingBox(); let k = 1; if (o.isInstancedMesh) { k = 0; const e = o.instanceMatrix.array; for (let i = 4; i < o.count * 16; i += 16) k = Math.max(k, Math.hypot(e[i], e[i + 1], e[i + 2])); } U.ombre.push([o, Math.min(120, (q.boundingBox.max.y - q.boundingBox.min.y) * k * Math.abs(o.scale.y)), true]); }); }
  const l = Math.hypot(sunDir.x, sunDir.z) / Math.max(0.2, sunDir.y); for (const q of U.ombre) { const si = d < OMBRA + q[1] * l; if (q[2] !== si) q[0].castShadow = q[2] = si; } }
// from far away what is small cannot be seen: every small piece of the landscape (a flower, a bird, a crab) is drawn only from a certain distance on (VISTO), measured from the piece itself, and comes in softly (velo.js).
// it works on the layers, so whoever shows and hides the same piece for other reasons is not disturbed
// what stays (rocks, statues, arches) takes a coarser shape from the second stretch on, where a hand's width is one point of the screen
const PICCOLO = isMobile ? [0.75, 1.5, 2.6] : [0.25, 0.5, 1], forme2 = new Map(), GRANA = isMobile ? 0.24 : 0.11;
function lontana(o, k) { const g = o.geometry, m = o.material; if (Array.isArray(m) || m.alphaTest > 0 || m.transparent || (g.index || g.attributes.position).count < 2100) return null; const id = g.uuid + '|' + Math.round(Math.log2(k) * 2); if (!forme2.has(id)) { const q = semplifica(g, GRANA / Math.pow(2, Math.round(Math.log2(k) * 2) / 2), !!m.map, 0.8); forme2.set(id, q === g ? null : q); } return forme2.get(id); }
const via0 = new WeakSet() /* on their way out */, strato = (o, si) => { if (o.layers.mask === 1 << 30) return; if (si) { if (!(o.layers.mask & 1) || via0.has(o)) { via0.delete(o); o.layers.enable(0); sfuma(o, 0.8); } } else if (o.layers.mask & 1 && !via0.has(o)) { via0.add(o); svanisce(o, 0.6, () => { if (via0.delete(o) && o.layers.mask !== 1 << 30) o.layers.disable(0); }); } }; /* (what is still being made ready stays hidden: whoever shows it asks again, with dir = null) */
const VISTO = [90, 200, 350, 510], radeV = new THREE.Vector3(); let rada = null; // metres: how far from the kart a piece of each size is still seen
function rade(U) { const e = worldAt(st.s, 0, radeV), l = Math.min(1, cura.lontano); e.y = roadY(st.s); for (const q of U.piccoli) { const n = q[1] - l, si = q[2].distanceTo(e) - q[3] < (n < 4 ? VISTO[n] : n * 160 + 30) + (q[4] ? 15 : 0); if (si !== q[4]) { q[4] = si; strato(q[0], si); } } }
function radeTick() { rada ||= chunks.values(); const r = rada.next(); if (r.done) rada = null; else { const U = r.value.userData; if (U.piccoli && U.dir != null) rade(U); } } // one stretch per frame
// (a stretch just built: what is small in it and what has a coarser shape, a bite at a time)
function* soppesa(g, c) { const U = g.userData; if (U.piccoli) return; const P = [], F = [], v = new THREE.Vector3(), B = new THREE.Box3(), L = []; let t0 = performance.now(); g.updateWorldMatrix(true, true); g.traverse(o => { L.push(o); }); { for (const o of L) { if (performance.now() - t0 > 1.5) { yield; t0 = performance.now(); } const q = o.geometry; if (!o.isMesh || !q?.attributes.position || o.userData.carta) continue; if (!q.boundingSphere) q.computeBoundingSphere(); let k = 1, lungo = 1; if (o.isInstancedMesh) { k = lungo = 0; const e = o.instanceMatrix.array; for (let i = 0; i < o.count * 16; i += 16) { const a = Math.hypot(e[i], e[i + 1], e[i + 2]); k = Math.max(k, a); lungo = Math.max(lungo, a, Math.hypot(e[i + 4], e[i + 5], e[i + 6]), Math.hypot(e[i + 8], e[i + 9], e[i + 10])); } } const w = o.getWorldScale(v).x, s = (k || 1) * w, r = q.boundingSphere.radius * (lungo || 1) * w /* (a pole is as big as it is tall) */, n = Math.min(PICCOLO.findIndex(x => r < x) + 1 || 9, isMobile && o.userData.fino || 9); if (n < 9) { B.makeEmpty(); if (o.isInstancedMesh) { const e = o.instanceMatrix.array; for (let i = 12; i < o.count * 16; i += 16) B.expandByPoint(v.set(e[i], e[i + 1], e[i + 2])); } else B.expandByPoint(q.boundingSphere.center); const S = B.getBoundingSphere(new THREE.Sphere()).applyMatrix4(o.matrixWorld), M = worldAt(c * 160 + 80, 0, new THREE.Vector3()); M.y = roadY(c * 160 + 80); if (!(S.radius >= 0) || S.center.distanceTo(M) > 420 || o.isInstancedMesh && o.instanceMatrix.usage !== THREE.StaticDrawUsage) { S.center.copy(M); S.radius = 100; } /* (what is moved about by somebody counts as being anywhere in its stretch) */ P.push([o, n, S.center, S.radius + r, null]); } /* (fino: whoever made it knows from where on nobody can tell what it is) */ if (o.isInstancedMesh && (q.userData.magra || GFX !== 'hd')) { const z = q.userData.magra || lontana(o, s); if (z) F.push([o, q, gemella(z, o)]); } /* (magra: the coarser shape comes from whoever made it) */ } } U.piccoli = P; U.grosse = F; U.dir = null; }
function dirada(g, d, c) { const U = g.userData; if (!U.piccoli) for (const _ of soppesa(g, c));
  const q = d + cura.lontano * 1e4; if (U.dir === q) return; U.dir = q; if (U.piccoli.n !== U.carte) { U.piccoli = U.piccoli.filter(([o]) => !o.userData.carta); U.piccoli.n = U.carte; } for (const e of U.piccoli) e[4] = null; rade(U); for (const [o, piena, poca] of U.grosse) scambia(o, d >= 2 || d < -1 ? poca : piena);
  for (const [q, da, pezzi] of U.carte || []) { const via = d >= da - (cura.lontano ? 1 : 0) && q.layers.mask !== 1 << 30; q.userData.si = via; if (!via && q.layers.mask & 1 && d >= 0) resta(q, 0.8, () => { if (!q.userData.si) strato(q, false); }); else strato(q, via); for (const o of pezzi) strato(o, !via); } } // the plants far ahead are pictures (lontani.js)

// ---------- dolphins ----------
function respawnPod(pod, s0) {
  const base = s0 + 120 + Math.random() * 260, u = rotta()?.aereo ? corsia(base, (pod ? 1 : -1) * (4 + Math.random() * 8), 1) : 55 + Math.random() * 70;
  for (const d of dolphins) if (d.userData.st.pod === pod) { const q = d.userData.st; q.s = base + q.k * 3 + Math.random() * 2; q.u = u + (q.k - 1) * 3.5; q.t = -q.k * 0.35 - Math.random() * 0.3; q.period = 2.6 + Math.random() * 0.6; q.spd = 9 + Math.random() * 2; }
}
respawnPod(0, 0); respawnPod(1, 200);
function splash(p) { for (let i = 0; i < 12; i++) emit(tv.set(p.x + (Math.random() - .5), 0.2, p.z + (Math.random() - .5)), new THREE.Vector3((Math.random() - .5) * 2.5, 2 + Math.random() * 3.5, (Math.random() - .5) * 2.5), 0xffffff, 0.7, 1, false, 9.8); }

// ---------- touch driving, as in Mario Kart Tour (standard mode, with smart steering) ----------
// The car always goes forward and smart steering keeps it on the road. Slide a finger left/right to steer;
// push it further and hold (or rub it left and right): the tyres resist for a moment, then let go and the car slides into a drift on its own.
// The drift lasts while the finger stays down; rubbing the finger left and right charges the sparks (blue → orange → purple) much faster;
// lift the finger to fire the mini-turbo. A quick swipe up uses the item.
const tp = { id: null, x0: 0, y0: 0, x: 0, y: 0, t0: 0, steer: 0, pitch: 0, drift: false, swiped: false, pr: 1, pq: 1, r0: 0, f0: 0 };
// a second finger (while the first one steers or drifts) uses the item: tap = straight ahead, slide = aim left/right, slide down = throw backwards
const tp2 = { id: null, x0: 0, y0: 0 };
const tpRange = () => clamp(innerWidth * 0.25, 92, 210) * sensK(); // about a thumb's sweep for full lock
const tpVolante = () => Math.min(tpRange(), 125 * sensK()); // on the road, where the thumb works like a steering wheel: a big screen does not make the thumb longer
// On the road the finger is the steering wheel (derapata.js): the kart goes to the side where the finger is, for as long as it is there. In the air, under the wings or on a rope
// it is a stick, with the same middle
const cloche = () => st.air || st.glide || st.fly || st.bz;
function tpSteer(dt) { // once per frame, with the real time: the hand does not know about the speed class
  const volo = st.air || st.glide || st.fly, range = tpRange() * (volo ? 1 : 1.3), dz = volo ? 7 : 4, slack = 14, x = SALA() && gioco.dito ? gioco.dito(dt, tp.x, tp.y, tpVolante()) : leggi(dt, tp.x, tpVolante(), innerWidth); if (!cloche()) { tp.x0 = mano.a; tp.steer = linea.tira; return; } let dx = x - tp.x0;
  if (!st.drift) { if (dx > range + slack) tp.x0 = x - range - slack; else if (dx < -range - slack) tp.x0 = x + range + slack; } // well past the end the start point follows
  dx = clamp(x - tp.x0, -range, range);
  const m = Math.max(0, Math.abs(dx) - dz) / (range - dz); tp.steer = -Math.sign(dx) * Math.pow(m, volo ? 1.2 : 1.05); // the further the finger slides, the harder the turn
}
const PARTE = 0.21, PESO = 13; // PARTE: how far out the finger must be in the air for the drift to be there at the touch-down; PESO: how quickly the kart can start or stop moving sideways, m/s2
// how much finger is on the glass: contact size (every recent phone) or force (where it exists); 1 = as at the first touch
const premi = e => { if (tp.id === null || tp.id < 0) return; let b = null, bd = 60; for (const t of e.touches) { const d = Math.hypot(t.clientX - tp.x, t.clientY - tp.y); if (d < bd) { bd = d; b = t; } } if (!b) return;
  const rad = ((b.radiusX || 0) + (b.radiusY || 0)) / 2, fo = b.force > 0.02 && b.force < 1 ? b.force : 0; if (rad > 1 && (!tp.r0 || performance.now() - tp.t0 < 120)) tp.r0 = Math.max(rad, 6); if (fo && !tp.f0) tp.f0 = Math.max(fo, 0.08);
  tp.pq = clamp(tp.f0 && fo ? 1 + (fo - tp.f0) * 1.6 : tp.r0 && rad > 1 ? rad / tp.r0 : 1, 0.6, 1.8); };
addEventListener('touchstart', premi, { passive: true }); addEventListener('touchmove', premi, { passive: true });
renderer.domElement.addEventListener('pointerdown', e => { if (st.air) doTrick(); if (SALA()) gioco.tocco?.(e.clientX, e.clientY); if (phase === 'race' && tp.id !== null && tp2.id === null && e.pointerId !== tp.id) { Object.assign(tp2, { id: e.pointerId, x0: e.clientX, y0: e.clientY }); return; } if (phase !== 'race' && phase !== 'count' && !SALA() || tp.id !== null) return; appoggia(e.clientX); Object.assign(tp, { id: e.pointerId, x0: e.clientX, y0: e.clientY, x: e.clientX, y: e.clientY, x0s: e.clientX, t0: performance.now(), steer: 0, pitch: 0, drift: false, swiped: false, pr: 1, pq: 1, r0: 0, f0: 0 }); });
addEventListener('pointermove', e => {
  if (e.pointerId !== tp.id) return;
  if (SALA()) gioco.muove?.(e.clientX, e.clientY);
  tp.x = e.clientX; tp.y = e.clientY;
  const range = tpRange(); // the steering itself is read once per frame: tpSteer()
  if (st.air && Math.abs(e.movementY || 0) + Math.abs(e.movementX || 0) > 22) doTrick();
  let dy = e.clientY - tp.y0;
  // gliding: the finger works like a joystick for the nose (down = climb, up = dive)
  if (st.glide || st.nuota) { const rg = range * (rotta() ? rotta().aereo ? 0.9 : 1.2 : 1.6); if (dy > rg) { tp.y0 = e.clientY - rg; dy = rg; } else if (dy < -rg) { tp.y0 = e.clientY + rg; dy = -rg; } const m = Math.max(0, Math.abs(dy) - 5) / (rg - 5); tp.pitch = Math.sign(dy) * Math.pow(m, 1.25); return; } // gentle, progressive glide control: a dead zone, then more pitch the further the finger slides
  // a quick, clearly vertical flick uses the item; it never cancels a drift and is ignored with no item to use
  if (!tp.swiped && !st.drift && pronto() >= 0 && Math.abs(dy) > 70 && Math.abs(dy) > Math.abs(e.clientX - tp.x0s) * 1.6 && performance.now() - tp.t0 < 350) { tp.swiped = true; tp.steer = 0; useItem(dy < 0 ? 1 : -1); }
});
const tpEnd = e => { if (e.pointerId === tp2.id) { tp2.id = null; if (e.type === 'pointerup') { const dx = e.clientX - tp2.x0, dy = e.clientY - tp2.y0; useItem(Math.abs(dy) < 45 || Math.abs(dy) < Math.abs(dx) ? 0 : dy > 0 ? -1 : 1); } return; } if (e.pointerId !== tp.id) return; if (e.type === 'pointerup' && phase === 'race' && !tp.swiped && !tp.wasDrift && (!st.air && !st.glide || rotta()) && performance.now() - tp.t0 < 260 && Math.hypot(e.clientX - tp.x0s, e.clientY - tp.y0) < 22) useItem(0); if (!tp.swiped && tp.linea) stacca(); else mano.coda = 0; tp.id = null; if (st.dSave) st.dSave.id = -1; tp.steer = 0; tp.pitch = 0; tp.drift = false; tp.wasDrift = false; };
addEventListener('pointerup', tpEnd); addEventListener('pointercancel', tpEnd);

// ---------- coin-like millet sparkle ----------
let dingT = -1;
function ding() { if (T - dingT < 0.06) return; dingT = T; if (suona('spiga', 0.55, 0.96 + 0.09 * Math.random())) return; beep(988, 988, 0.07, 0.05, 'square'); setTimeout(() => beep(1319, 1319, 0.2, 0.045, 'square'), 65); }
function collectMillet(pos) {
  st.seeds++; meta.ev('millet'); const n = $('seedN'); n.textContent = st.seeds; renderStars(); n.parentNode.classList.remove('bump'); void n.offsetWidth; n.parentNode.classList.add('bump');
  ding(); if (Math.random() < 0.25) chirp();
  for (let i = 0; i < 9; i++) { const a = i / 9 * 6.28; emit(pos, new THREE.Vector3(Math.cos(a) * 3.2, 1.5 + Math.random() * 2.5, Math.sin(a) * 3.2), i % 3 ? 0xffe680 : 0xffffff, 0.75, 0.55, true, 2, true); }
  for (let i = 0; i < 6; i++) emit(pos, new THREE.Vector3((Math.random() - .5) * 4, 2 + Math.random() * 3, (Math.random() - .5) * 4), 0xffd75a, 0.3, 0.6, true, 8);
}

// ---------- item boxes, three slots, frenzy (the pictures, the reels and who gets what are in oggetti.js) ----------
let slots = [null, null, null], roll = 0, rollRes = null, rollEmpty = [], quasi = false, frenzyT = 0, frenzyIt = null, frenzyCd = 0, magnetT = 0, ibiscoT = 0, oroT = 0, speedT = 0, arpT = 0, arpI = 0;
const slotEls = [...document.querySelectorAll('#slots .sl')], slotIc = slotEls.map(e => { e.innerHTML = '<i class="ic"></i><b class="x10">10</b>'; return e.firstChild; }), RU = rulli(slotIc);
icone($('slots')).catch(() => { }); const SF = speedfly(); car.add(SF.g); for (const m of SF.scie) scene.add(m); scene.add(miraG); scene.add(fischioG); const GI = giostra(); scene.add(GI.g); SF.g.position.set(0, 1.42, -0.95); SF.g.scale.setScalar(1.22);
const invincibile = () => frenzyT > 0 || oroT > 0;
const pronto = () => { for (let i = 0; i < 3; i++) if (slots[i] && !(roll > 0 && (quasi || rollEmpty.includes(i)))) return i; return -1; }; // while the reels turn you can still use what you already had (not when the third of a kind may be coming)
// what an object is for, told the first times you hold it
const visti = (() => { try { return JSON.parse(localStorage.getItem('pulli_ogg') || '{}'); } catch (e) { return {}; } })(); let aiutoT = 0, aiutoIt = null;
function renderHint() { const h = $('useHint'); if (!h) return; const i = phase === 'race' && frenzyT <= 0 ? pronto() : -1, it = i < 0 ? null : slots[i];
  if (it !== aiutoIt) { aiutoIt = it; aiutoT = 0; if (it && (visti[it.id] || 0) < 2) { visti[it.id] = (visti[it.id] || 0) + 1; try { localStorage.setItem('pulli_ogg', JSON.stringify(visti)); } catch (e) { } aiutoT = T + 4.5; h.textContent = THEME === 'arena' && it.arena || it.aiuto; } }
  const on = T < aiutoT, altro = on && THEME !== 'arena' && +$('drift').style.opacity > 0; /* one line of words at a time: this one waits for the other */ if (altro) aiutoT = Math.max(aiutoT, T + 1.2); h.classList.toggle('prima', on); h.style.opacity = on && !altro ? 1 : 0; }
function renderSlots() { slots.forEach((it, i) => { const e = slotEls[i], giro = roll > 0 && rollEmpty.includes(i); if (giro) return; if (it) mostra(slotIc[i], it); e.classList.toggle('full', !!it); e.classList.toggle('dieci', !!it && it.id === 'dieci'); e.classList.toggle('primo', !portato() && i === pronto()); }); $('slots').classList.toggle('empty', slots.every(x => !x) && roll <= 0 && frenzyT <= 0); } // the item slots only show while you hold something
// the reels turn together and stop one at a time, like a slot machine: a second between one and the next. When the ones already still are
// equal the last trembles, but it takes no longer than the others: three of a kind and the frenzy is on at once
let digiuno = 0; // boxes taken since the last frenzy: the longer it has been, the likelier three of a kind
function startRoll() {
  if (roll > 0 || frenzyT > 0) return;
  const empty = [0, 1, 2].filter(i => !slots[i]); if (!empty.length) return;
  const held = slots.filter(Boolean), res = [...slots]; const ab = abilita(meta.profile.glider), fame = Math.min(4, digiuno++); let prev = held.length === 1 || held.length === 2 && held[0] === held[1] ? held[0] : null;
  empty.forEach((i, n) => { const gia = held.length + n; const same = prev && Math.random() < ((gia === 2 ? 0.3 + 0.1 * fame : 0.24 + 0.04 * fame) + (ab && ab.oggetto === prev.id ? 0.08 : 0)) * (THEME === 'arena' ? 0.45 : 1); res[i] = same ? prev : pesca(posNow, 1 + bots.length, ab, THEME === 'arena' ? PESI_ARENA : null); prev = gia === 0 || res[i] === prev ? res[i] : null; });
  const ult = empty[empty.length - 1], altri = [0, 1, 2].filter(i => i !== ult).map(i => res[i]), lento = altri[0] === altri[1], tempi = { 3: [2.1, 3, 3.9], 2: [2.3, 3.3], 1: [3] }[empty.length].map(t => THEME === 'arena' ? t * 0.6 : t);
  rollRes = res; rollEmpty = [...empty]; quasi = false; RU.avvia(empty.map((i, n) => ({ i, it: res[i], T: tempi[n], lento: i === ult && lento }))); roll = tempi[empty.length - 1]; rollRes.lento = lento; rollRes.ult = ult;
  if (empty.length === 1 && lento) attesa(); for (const i of empty) { slotEls[i].classList.remove('full', 'dieci', 'primo', 'ferma'); slotEls[i].classList.add('gira'); } $('slots').classList.remove('empty'); $('slots').classList.add('rolling');
  if (!sonoro('cubo')) beep(520, 1040, 0.16, 0.05, 'triangle');
}
function attesa() { quasi = true; $('slots').classList.add('quasi'); } // two of a kind: will the third come?
let tamT = 0;
const rolling = () => roll > 0; // (the main loop has a "roll" of its own, the tilt of the road)
function updateRoll(dt) {
  if (roll <= 0) return;
  roll -= dt; if (phase !== 'race') { roll = 0; RU.via(); fineRoll(false); return; }
  for (const ev of RU.passo(dt)) {
    if (ev === 'tic') { if (rollEmpty.length) suona('rulletta', 0.30, quasi ? 0.8 : 1) || beep(quasi ? 980 : 1350, quasi ? 900 : 1250, 0.022, 0.016, 'square'); continue; }
    const i = ev.ferma, n = 3 - rollEmpty.length; rollEmpty = rollEmpty.filter(k => k !== i); slots[i] = rollRes[i]; const e = slotEls[i]; e.classList.remove('gira', 'ferma'); void e.offsetWidth; e.classList.add('full', 'ferma'); e.classList.toggle('dieci', slots[i].id === 'dieci');
    if (!suona('oggetto', 0.50, [1, 1.122, 1.26][Math.min(2, n)])) { beep(150, 90, 0.07, 0.08, 'square'); beep([523, 659, 784][Math.min(2, n)], [523, 659, 784][Math.min(2, n)] * 1.01, 0.22, 0.06, 'triangle'); }
    if (rollEmpty.length === 1 && rollEmpty[0] === rollRes.ult && rollRes.lento) attesa();
  }
  if (quasi && rollEmpty.length) { tamT -= dt; if (tamT < 0) { tamT = 0.075; suona('tonfo', 0.13, 1.65 + 0.35 * Math.random()) || beep(120 + Math.random() * 30, 70, 0.05, 0.05, 'triangle'); } } // a roll of drums
  if (roll <= 0) fineRoll(true);
}
function fineRoll(ok) {
  roll = 0; rollEmpty = []; quasi = false; $('slots').classList.remove('quasi'); for (const e of slotEls) e.classList.remove('gira', 'ferma');
  if (ok && slots[0] && slots[0] === slots[1] && slots[1] === slots[2]) return startFrenzy();
  slots = slots.filter(Boolean); while (slots.length < 3) slots.push(null); renderSlots();
}
// dir: 1 = thrown ahead, -1 = behind, 0 = the usual way for that object (eggs ahead, seeds behind), 2 = the other way
function useItem(dir = 0) {
  if (phase !== 'race') return;
  if (frenzyT > 0) { if (frenzyCd <= 0) { frenzyCd = 0.3; effetto(frenzyIt, dir, true); segna('usa', 40); } return; } // frenzy: as many as you like
  { const d = doniUsa(); if (d) { renderSlots(); flash(d.name, '#ffe680'); effetto(d, dir, false); segna('usa', 60); return; } } // the one on the tail of the kart goes first
  const i = pronto(); if (i < 0) return; const it = slots[i];
  if (roll > 0) slots[i] = null; else { slots.splice(i, 1); slots.push(null); } renderSlots(); flash(it.name, '#ffe680'); effetto(it, dir, false); segna('usa', 60);
}
const scoppio = (p, n, cols, v = 7, size = 0.6, life = 0.8, star = false) => { for (let k = 0; k < n; k++) emit(p, new THREE.Vector3((Math.random() - .5) * v, 1 + Math.random() * v * 0.6, (Math.random() - .5) * v), cols[k % cols.length], size, life, star === true, 5, star); };
function effetto(it, dir, fr) {
  const usual = it.id === 'semi' ? -1 : 1, d = dir === 0 ? usual : dir === 2 ? -usual : dir;
  if (it.id === 'cocco') { st.boost = Math.max(st.boost, fr ? 0.8 : 1.9); boostKick = 1; beep(300, 1000, 0.35, 0.08, 'sawtooth'); cheerT = 1.2; bots.forEach((b, i) => { if (b.on && Math.abs(b.gap) < 170 && !(b.stun > 0)) setTimeout(() => spawnCoco(b), 250 + i * 220); }); }
  if (it.id === 'calamita') { magnetT = 9; beep(400, 800, 0.4, 0.05, 'sine'); const v = bots.filter(b => b.on && Math.abs(b.gap) < 70).sort((a, c) => Math.abs(a.gap) - Math.abs(c.gap))[0]; // the only object that draws the millet, also out of the pockets of whoever is near
    if (v) { v.slow = Math.max(v.slow || 0, 1.6); v.mad = 2; squawk(true); if (THEME === 'arena') arena.ruba(v); else for (let k = 0; k < (fr ? 2 : 5); k++) setTimeout(() => ruba(v), k * 130); } }
  if (it.id === 'ibisco') { ibiscoT = 9; beep(600, 1200, 0.5, 0.05, 'triangle'); cheerT = 1.2; for (let k = 0; k < (fr ? 4 : 12); k++) emit(carW.clone().add(new THREE.Vector3(0, 1, 0)), new THREE.Vector3((Math.random() - .5) * 10, 2 + Math.random() * 5, (Math.random() - .5) * 10), [0xff5fa2, 0xff9ac4, 0xffd1e3, 0xff3b7a][k % 4], 0.8, 1.6, false, 2, 'petal');
    for (const b of bots) if (b.on && Math.abs(b.gap) < 11 && !(b.hit > 0)) { b.push = (b.u >= st.u ? 1 : -1) * 9; b.stun = 0.8; b.slow = 2; b.mad = 2; squawk(true); } } // the petals open and push away whoever is beside you
  if (it.id === 'spiga') { cheerT = 1.2; oroT = Math.max(oroT, fr ? 3 : 6); boostKick = Math.max(boostKick, 0.4); beep(784, 1568, 0.5, 0.06, 'triangle'); beep(1175, 2349, 0.4, 0.03, 'sine'); }
  if (it.id === 'fischio') fischia();
  if (it.id === 'uovo') throwEgg(dir, false, fr);
  if (it.id === 'rosso') throwEgg(dir, true, fr);
  if (it.id === 'semi') spargiSemi(null, d);
  if (it.id === 'stormo') stormo(fr ? 1 : THEME === 'arena' ? 2 : 3);
  if (it.id === 'speedfly') { speedT = 4; boostKick = Math.max(boostKick, 0.5); cheerT = 1.5; beep(240, 1500, 0.55, 0.07, 'sawtooth'); if (!sonoro('turbo')) beep(900, 2100, 0.4, 0.03, 'sine'); chirp(); for (let k = 0; k < 16; k++) emit(carW.clone().add(new THREE.Vector3(0, 1.3, 0)), new THREE.Vector3((Math.random() - .5) * 7, 1 + Math.random() * 3, (Math.random() - .5) * 7).addScaledVector(fwd, st.v * 0.4), [0xffffff, 0xaeb4c0, 0xffd23f][k % 3], 0.55, 1.3, false, 1.5, 'petal'); }
  if (it.id === 'dieci') { for (let k = 0; k < (fr ? 3 : 10); k++) setTimeout(() => collectMillet(carW.clone().add(new THREE.Vector3((Math.random() - .5) * 2, 1.5, (Math.random() - .5) * 2))), k * 90); cheerT = 1.5; }
}
// something of a rival's has reached you: does anything stop it?
function parato() {
  if (speedT > 0 || invincibile() || ibiscoT > 0) segna('para', 150);
  if (speedT > 0) { flash('Schivato!', '#9fe8ff'); beep(700, 1900, 0.18, 0.05, 'sine'); return true; }
  if (invincibile()) { flash('Invincibili!', '#ffe14d'); beep(900, 1600, 0.2, 0.06, 'triangle'); return true; }
  if (cera > 0) { segna('para', 150); flash('Scivolato via!', '#bff4ff'); beep(1200, 2300, 0.22, 0.05, 'sine'); return true; }
  if (ibiscoT <= 0 && ghirlandePara(car, st.v)) { segna('para', 150); flash('Salvi per un fiore!', '#ff9ad0'); suona('petali_via', 0.8) || beep(900, 1600, 0.2, 0.06, 'triangle'); scoppio(carW, 10, FIORI_, 7, 0.6, 0.9, 'petal'); return true; } // (a garland goes, the kart stays)
  if (ibiscoT > 0) { flash('Protetti dai petali!', '#ff7ad9'); beep(900, 1600, 0.2, 0.06, 'triangle'); scoppio(carW, 14, [0xff5fa2, 0xff9ac4, 0xffd1e3], 7, 0.6, 0.8, 'petal'); return true; }
  return false; }
// an egg that meets the petals goes back to whoever threw it, and does not miss
function rimanda(e) { const b = e.da; if (ibiscoT <= 0 || speedT > 0 || invincibile() || !b?.on || b.hit > 0) return false; segna('para', 150); flash('Rispedito a ' + b.def.name + '!', '#ff7ad9'); beep(500, 1700, 0.22, 0.07, 'triangle'); scoppio(e.m.position, 14, [0xff5fa2, 0xff9ac4, 0xffd1e3], 7, 0.6, 0.8, 'petal');
  Object.assign(e, { da: null, atMe: false, target: b, wild: false, corsia: false, passa: false, dir: b.s >= st.s ? 1 : -1, v: b.s >= st.s ? VUOVO() : -8, uV: 0, vy: 5, life: 9, t: 1 }); return true; }
// ---- the whistle: a call that runs away from the kart in a ring. Whoever it reaches is blown aside, the eggs on their way burst, the seeds on the road jump away ----
let fischioDa = null; const uditi = new Set();
function fischia() { uditi.clear(); fischioDa = { s: st.s, u: st.u }; car.updateWorldMatrix(true, false); fischioVia(carW, car.quaternion); cheerT = 1.4; st.shake = Math.max(st.shake || 0, 0.12); suona('richiamo', 0.85, 1.12) || (beep(1300, 2500, 0.22, 0.07, 'sine'), setTimeout(() => beep(2500, 1500, 0.30, 0.07, 'sine'), 230)); soffio(0.22, 0.6, 2600, 700); setTimeout(chirp, 620); setTimeout(() => squawk(false), 900); /* (somebody always answers) */ }
function fischioTick(dt) { const r = fischioCorre(dt); if (r <= 0 || !fischioDa || phase !== 'race') return; fischioDa.s = lerp(fischioDa.s, st.s, 1 - Math.exp(-dt * 6)); /* (it leaves with the speed of the kart) */ fischioG.position.lerp(tv.copy(carW).setY(carW.y + 0.55), 1 - Math.exp(-dt * 6)); const { s, u } = fischioDa;
  for (const b of bots) if (b.on && !uditi.has(b) && !(b.hit > 0) && Math.hypot(b.s - s, b.u - u) < r) { uditi.add(b); b.push = (b.u >= u ? 1 : -1) * 10; b.stun = Math.max(b.stun || 0, 1.3); b.slow = 2.6; b.mad = 2.5; hitPop(b); meta.ev('hit'); squawk(true); perde(b, 2); segna('fischio', 100); }
  for (let i = eggs.length - 1; i >= 0; i--) { const e = eggs[i]; if (!e.atMe || Math.hypot(e.s - s, e.u - u) > r) continue; segna('para', 150); scoppio(e.m.position, 16, [0xffd21f, 0xffffff], 7, 0.5, 0.7); beep(320, 140, 0.12, 0.07, 'square'); scene.remove(e.m); eggs.splice(i, 1); }
  for (let i = semi.length - 1; i >= 0; i--) { const q = semi[i]; if (!q.bot || Math.hypot(q.s - s, q.u - u) > r) continue; scoppio(q.m.position, 10, [0x2a2628, 0xe8dcc4], 6, 0.35, 0.6); scene.remove(q.m); semi.splice(i, 1); } }
function colpito(testo, giro, resta, da) { if (phase !== 'race' || THEME === 'arena' && arena.nudo() || parato()) return; if (THEME === 'arena') { if (!arena.colpo(0, da ? da.k + 1 : null, carW)) return; testo = arena.uova(0) ? 'Uovo rotto!' : 'Senza uova!'; giro = 0.8; resta = 0.62; } if (st.drift) endDrift(); meta.ev('hurt'); st.spin = giro; st.v *= resta; st.boost = 0; st.shake = 0.4; flash(testo, '#ff6b5a'); suona('colpito', 0.72) || beep(400, 120, 0.3, 0.1, 'sawtooth'); }
// a rival is knocked over by something of yours
function stendi(b, dove, da) { if (THEME === 'arena') { if (!arena.colpo(b.k + 1, da ? da.k + 1 : 0, dove)) return; b.hit = 1.2; b.stun = 0.9; b.slow = 0.8; b.mad = 2; if (!da) { squawk(true); cheerT = 2; hitPop(b); st.shake = 0.15; } return; } /* (da: another rival threw it) */ if (da) { b.hit = 1.3; b.stun = 1.6; b.slow = 2; b.mad = 2; if (Math.abs(b.gap) < 70) { squawk(true); hitPop(b); } return; } meta.ev('hit'); b.hit = 1.3; b.stun = 1.35; b.slow = 1.3; b.mad = 3; squawk(true); flash('Colpita! ' + b.def.name, '#ffd23f'); cheerT = 2; hitPop(b); st.shake = 0.2; perde(b, 3);
  for (let k = 0; k < 18; k++) emit(dove, new THREE.Vector3((Math.random() - .5) * 6, 2 + Math.random() * 5, (Math.random() - .5) * 6), k % 2 ? 0xffb300 : 0xfff3c4, 0.9, 1.0, false, 14); }
// whoever is knocked over loses some ears of millet: they fall a little further on, and they are of whoever drives over them
function perde(b, n) { if (THEME === 'arena') return; /* (there one loses eggs) */ const p = b.mesh.position, L = rotta() ? 12 : ROAD_HW - 2; for (let k = 0; k < n; k++) { let m = loose.find(x => !x.m.visible); if (!m) { if (loose.length > 17) return; m = { m: makeMillet(true) }; scene.add(m.m); loose.push(m); } m.s = b.s + 5 + k * 5 + Math.random() * 2; m.u = clamp(b.u + (k - (n - 1) / 2) * 2.6 + (Math.random() - .5), -L, L); const w = worldAt(m.s, m.u); m.a = (m.a || new THREE.Vector3()).set(w.x, rotta() ? quotaTiro(m.s) + 1.1 : inMare(m.s) ? cambPosto(m.s, m.u, p.y + 0.6) : roadY(m.s) + 1.1 + concaY(m.s, m.u), w.z); m.da = (m.da || new THREE.Vector3()).copy(p); m.da.y += 1.5; m.t = 0; m.via = false; m.m.visible = true; m.m.scale.setScalar(0.001); m.m.position.copy(m.da); } }
// an ear of millet that flies from a rival to you
const rubate = [];
function ruba(b) { if (phase !== 'race') return; let f = rubate.find(x => !x.visible); if (!f) { if (rubate.length > 11) { collectMillet(carW.clone().setY(carW.y + 1.4)); return; } f = makeMillet(true); f.scale.setScalar(0.8); scene.add(f); rubate.push(f); } f.visible = true; f.position.copy(b.mesh.position).y += 1.4; f.userData.t = 0; f.userData.da = f.position.clone(); }
function updateRubate(dt) { for (const f of rubate) { if (!f.visible) continue; const u = f.userData; u.t += dt / 0.55; const k = Math.min(1, u.t); f.position.lerpVectors(u.da, tv.copy(carW).setY(carW.y + 1.2), k * k); f.position.y += 3 * Math.sin(Math.PI * k); f.rotation.y += dt * 9; if (k >= 1) { f.visible = false; if (phase === 'race') collectMillet(f.position); } } }
// ---- sunflower seeds: three on the road, whoever runs over them slips; they also stop the eggs ----
const semi = [];
function spargiSemi(bot, dir) { const s = bot ? bot.s : st.s, u = bot ? bot.u : st.u; for (const k of [-1, 0, 1]) { const m = pezzo('seme'); scene.add(m); m.rotation.y = Math.random() * 6; semi.push({ m, bot, s0: s + dir * 2, s1: s + (dir > 0 ? 34 + Math.random() * 6 : -4 - Math.random() * 2), u0: u, u1: clamp(u + k * 2.3, 1 - ROAD_HW, ROAD_HW - 1), t: 0, d: dir > 0 ? 0.75 : 0.3, h: dir > 0 ? 5 : 1.5, vita: 24, giro: m.rotation.y, y: rotta() ? (bot ? bot.mesh.position.y : carW.y) + 0.6 : inMare(s) && cambPosto(s, u, (bot ? bot.mesh.position.y : carW.y) + 0.6) }); }
  while (semi.length > 24) { scene.remove(semi[0].m); semi.shift(); } if (bot) { if (THEME !== 'arena') { squawk(false); flash(bot.def.name + ' lascia dei semi!', '#ff6b5a'); } } else suona('sparge', 0.55) || beep(700, 350, 0.16, 0.06, 'triangle'); }
function updateSemi(dt) { for (let i = semi.length - 1; i >= 0; i--) { const q = semi[i]; q.t += dt; q.vita -= dt; const k = Math.min(1, q.t / q.d); q.s = lerp(q.s0, q.s1, k); q.u = lerp(q.u0, q.u1, k); const p = worldAt(q.s, q.u), z = Math.min(1, q.vita * 2); q.m.position.set(p.x, q.y ? q.y + 0.25 * Math.sin(T * 1.7 + i * 2) : groundAt(q.s, q.u) + q.h * 4 * k * (1 - k), p.z); q.m.rotation.set(k < 1 ? q.t * 9 : 0, q.giro + T * 0.8, 0); q.m.scale.setScalar(z * (1 + 0.05 * Math.sin(T * 5 + i)));
    let via = q.vita <= 0 || q.s < st.s - 220; const terra = k >= 1;
    if (!via && terra) for (const b of bots) if (b !== q.bot && b.on && !(b.hit > 0) && !(b.hy > 1) && (!q.y || Math.abs(b.mesh.position.y - q.y) < 3) && Math.abs(b.s - q.s) < 1.7 + b.v * dt * 0.6 && Math.abs(b.u - q.u) < 1.6) { if (q.bot && THEME !== 'arena') { b.stun = 1; b.slow = 2; b.mad = 2; } else stendi(b, q.m.position, q.bot); via = true; break; }
    if (!via && terra && q.bot && phase === 'race' && (q.y ? Math.abs(carW.y - q.y) < 2.2 : !st.glide && st.hopY + st.rampY < 1) && Math.abs(st.s - q.s) < 1.4 + st.v * dt * 0.6 && Math.abs(st.u - q.u) < 1.5) { colpito('Che scivolata!', 0.9, 0.55, q.bot); via = true; }
    if (via) { if (q.vita > 0 && q.s > st.s - 60) scoppio(q.m.position, 12, [0x2a2628, 0xe8dcc4], 6, 0.35, 0.6); scene.remove(q.m); semi.splice(i, 1); } } }
// ---- the flock: up to three cockatiels leave you and dive on whoever is ahead (or, if you lead, on whoever is closest) ----
function stormo(n) { const v = bots.filter(b => b.on && !(b.hit > 0)).sort((a, c) => (a.gap < 0) - (c.gap < 0) || Math.abs(a.gap) - Math.abs(c.gap)).slice(0, n); chirp(); squawk(false); beep(1200, 2000, 0.3, 0.05, 'triangle'); cheerT = 1.5;
  v.forEach((bot, i) => { const b = extraBirds.find(x => !x.userData.caccia); if (!b) return; b.visible = true; b.position.copy(carW).add(tv.set(0, 1.8, 0)); b.userData.caccia = { bot, t: -i * 0.18, d: 1.25 + Math.min(1.2, Math.abs(bot.gap) / 130), s: st.s, u: st.u }; }); }
function caccia(b, dt) { const c = b.userData.caccia, o = c.bot; c.t += dt; const k = clamp(c.t / c.d, 0, 1), e = k * k * (3 - 2 * k), s = lerp(st.s + 1, o.s, e), u = lerp(st.u, o.u, e), p = worldAt(s, u), y = (rotta() || inMare(st.s) || inMare(o.s) ? lerp(carW.y, o.mesh.position.y, e) : groundAt(s, u)) + lerp(1.8, 1.6, k) + 6.5 * Math.sin(Math.PI * Math.min(1, k * 1.05)) ** 0.8; tv2V.set(p.x, y, p.z).sub(b.position); if (tv2V.lengthSq() > 1e-4) b.lookAt(tv.copy(b.position).add(tv2V)); b.position.set(p.x, y, p.z); b.scale.setScalar(1.35);
  for (const w of b.userData.wings) w.piv.rotation.z = w.sx * (k < 0.6 ? Math.sin(T * 26) * 0.9 : 0.55); if (Math.random() < 0.4) emit(b.position, new THREE.Vector3(0, -0.5, 0), 0xffffff, 0.35, 0.5, true, 0, true);
  if (k >= 1 || !o.on) { if (o.on && k >= 1) { stendi(o, o.mesh.position); scoppio(b.position, 14, [0xffffff, 0xaeb4c0, 0xffd23f], 6, 0.5, 1.1, 'petal'); } b.userData.caccia = null; b.scale.setScalar(1); b.visible = false; } }
// every frame: the aim, the Speedfly, the golden feather, the ears stolen on their way
const VUOVO = () => Math.max(st.v, 30) + 30, FREN = 10, OGNI = { uovo: 0.8, rosso: 1.2, semi: 1.5, cocco: 2.4, calamita: 3, ibisco: 3, spiga: 2.5, stormo: 2.4, speedfly: 3, fischio: 2, dieci: 1.4 }; let sciaP = 0; // OGNI: in a frenzy, how often it goes off by itself
const DONI = { preso: p => { suona('oggetto', 0.5, 1.12) || beep(659, 988, 0.16, 0.06, 'triangle'); buzz(15); scoppio(p, 6, [0xfff4d0, 0xffd23f], 4, 0.4, 0.5); renderSlots(); } }; // something found on the road (doni.js)
function updateOggetti(dt) {
  updateSemi(dt); updateRubate(dt); fischioTick(dt); frenzyCd -= dt; if (frenzyT > 0 && frenzyCd < 0.3 - OGNI[frenzyIt.id]) useItem(0); // in a frenzy they go off by themselves, so that the thumb can keep driving; every tap adds one
  if (speedT > 0) { speedT = Math.max(0, speedT - dt / ritmo); if (phase !== 'race') speedT = 0; } SF.tick(dt, speedT, camera.position);
  if (oroT > 0) { oroT -= dt; if (phase !== 'race') oroT = 0; if (frenzyT <= 0) { const q = 0.5 + 0.5 * Math.sin(T * 14); paint.emissive.setRGB(0.55 * q + 0.2, 0.34 * q + 0.1, 0.02); if (oroT <= 0) paint.emissive.setHex(0); } if (Math.random() < 0.5) emit(tv.copy(carW).add(new THREE.Vector3((Math.random() - .5) * 2.4, 0.4 + Math.random() * 1.4, (Math.random() - .5) * 2.4)), new THREE.Vector3(0, 1, 0).addScaledVector(fwd, st.v * 0.6), 0xffd23f, 0.45, 0.6, true, 0, true); }
  { const e = eggs.find(e => e.red && e.target && !e.atMe && !e.da && e.t < 0.8); mira(e ? e.target : null, e ? e.t : 0); }
  GI.tick(dt, T, carW, frenzyT); puntiTick(dt, frenzyT);
  if (phase !== 'race') { attivo(null); arriva(null); sciaP = 0; return; }
  if (speedT > 0) attivo('speedfly', speedT / 4); else if (oroT > 0) attivo('spiga', Math.min(1, oroT / 6)); else if (ibiscoT > 0) attivo('ibisco', Math.min(1, ibiscoT / 9)); else if (magnetT > 0) attivo('calamita', Math.min(1, magnetT / 9)); else attivo(null);
  { let d = null, r = false; for (const e of eggs) if (e.atMe && e.s < st.s && !e.passa && (d === null || st.s - e.s < d)) { d = st.s - e.s; r = e.red; } arriva(d, r, T); if (d !== null) { allT -= dt; if (allT <= 0) { allT = 0.12 + Math.min(0.45, d * 0.011); suona('allarme', r ? 0.44 : 0.32, r ? 1.26 : 1) || beep(r ? 1480 : 1100, r ? 1480 : 1100, 0.05, 0.045, 'square'); } } else allT = 0; }
  // the slipstream: a second close behind somebody, and you shoot past
  { const b = sciaP >= 0 && !st.air && st.boost <= 0 && speedT <= 0 && st.spin <= 0 && bots.find(b => b.on && b.gap > 2.5 && b.gap < 16 && Math.abs(b.u - st.u) < 1.8 && b.v > 22); sciaP = b ? sciaP + dt : sciaP < 0 ? Math.min(0, sciaP + dt) : Math.max(0, sciaP - 2 * dt);
    if (b && Math.random() < 0.35) { const sx = Math.random() < 0.5 ? -1 : 1; emit(tv.copy(carW).addScaledVector(fwd, 4).addScaledVector(left, sx * (1.3 + Math.random() * 0.5)).add(tv2V.set(0, 0.5 + Math.random() * 1.2, 0)), new THREE.Vector3().addScaledVector(fwd, st.v - 26), 0xffffff, 0.22, 0.35, true, 0, true); }
    if (sciaP > 1.1) { sciaP = -4; st.boost = Math.max(st.boost, 0.95); boostKick = 0.8; segna('scia', 100); beep(260, 820, 0.35, 0.05, 'sawtooth'); } }
}
let allT = 0;
const altrove = (e, b) => e.tg && e.tg.Y || b.tg ? (b.tg || 0) !== (e.tg || 0) : false; // one up in the gallery and one down on the road (dolci_vie.js)
const davanti = () => bots.filter(b => b.on && b.gap > 0).sort((a, c) => a.gap + (altrove(st, a) ? 70 : 0) - c.gap - (altrove(st, c) ? 70 : 0))[0] || null; // who the red egg goes for
function showPostcard(m) { const el = $('postcard'); el.innerHTML = '<b>' + m.name + '</b>'; el.classList.remove('show'); void el.offsetWidth; el.classList.add('show'); clearTimeout(showPostcard.t); showPostcard.t = setTimeout(() => el.classList.remove('show'), 4200); }
// speech: a comic bubble that follows the head, plus a spoken line where the device has an Italian voice
const _hp = new THREE.Vector3();
function bubble(el, pp, on) { el.style.opacity = on ? 1 : 0; if (!on) return; pp.head.getWorldPosition(_hp); _hp.y += 0.55; _hp.project(camera); const hw = el.offsetWidth / 2 + 8; el.style.left = clamp((_hp.x * 0.5 + 0.5) * innerWidth, hw, innerWidth - hw) + 'px'; el.style.top = ((-_hp.y * 0.5 + 0.5) * innerHeight) + 'px'; }
// pick a real Italian man's voice for Gabri and a woman's voice for McNugget (best quality first); no voice → bubble only
const MALE = /luca|diego|cosimo|giorgio|lorenzo|marco|riccardo|giuseppe|male|uomo/i, FEMALE = /alice|federica|elsa|paola|emma|chiara|bianca|isabella|female|donna/i;
function pickVoice(male) { const vs = speechSynthesis.getVoices().filter(v => /^it/i.test(v.lang)); const want = vs.filter(v => (male ? MALE : FEMALE).test(v.name));
  const q = v => (/premium|enhanced|neural|natural|siri/i.test(v.name) ? 2 : 0) + (v.localService ? 0 : 1); const best = want.sort((a, b) => q(b) - q(a))[0];
  if (best) return { v: best, fake: false };
  // no named voice of the right kind: use any Italian voice that is NOT of the other kind, shifting the pitch (Gabri always speaks)
  const other = vs.filter(v => !(male ? FEMALE : MALE).test(v.name)), any = (other.length ? other : vs).sort((a, b) => q(b) - q(a))[0];
  return { v: any || null, fake: true }; }
function sayAloud(text, who, vol = 1, tono = null) { try { if (!('speechSynthesis' in window) || !soundOn || !sfxOn) return; const u = new SpeechSynthesisUtterance(text); u.lang = 'it-IT';
  let fake = true; if (vol > 0) { const p = pickVoice(who === 'm'); if (p.v) u.voice = p.v; fake = p.fake; } // warm, unhurried delivery
  u.pitch = who === 'm' ? (fake ? 0.55 : 0.9) : (fake ? 1.2 : 1.0); u.rate = 0.92; if (tono !== null) { u.pitch = tono; u.rate = 0.78; } u.volume = vol; speechSynthesis.speak(u); } catch (e) {} }
if ('speechSynthesis' in window) speechSynthesis.getVoices();
function startFrenzy() {
  meta.ev('frenzy');
  digiuno = 0; frenzyIt = slots[0]; frenzyT = THEME === 'arena' ? 6.5 : FREN; frenzyCd = 0; GI.via(frenzyIt.id); slots = [null, null, null]; if (music) { music.setEnergy(1.5); music.setRate(1.08); }
  slotEls.forEach((e, i) => { mostra(slotIc[i], frenzyIt); e.classList.add('full'); e.classList.remove('dieci'); }); if (suona('frenesia', 0.72)) for (let i = 0; i < 7; i++) barra(i, 0.32, 0.08 + 0.09 * i); else { beep(523, 1047, 0.3, 0.08, 'square'); setTimeout(() => beep(784, 1568, 0.5, 0.08, 'square'), 180); } scoppio(carW.clone().setY(carW.y + 1.6), 8, [0xff4d6d, 0xffb13b, 0xffe14d, 0x5ee07a, 0x4db8ff, 0xb46bff], 9, 0.55, 0.7, true);
  $('slots').classList.add('frenzy'); flash('FRENESIA!', '#ff7ad9'); cheerT = 2; useItem(0); // the first one goes off right away. Nothing else flies around: the kart in all its colours and the object that turns say it all
}
function endFrenzy() {
  frenzyT = 0; if (music) { music.setEnergy(1); music.setRate(arena.ritmo()); } meta.applyPaint(); paint.emissive.setHex(0); renderSlots();
  $('slots').classList.remove('frenzy'); frenzyIt = null; GI.spegni(); for (const b of extraBirds) if (!b.userData.caccia) b.visible = false;
}
const flies = [];
function updateFlies(dt) {
  const home = tv.copy(carW).add(new THREE.Vector3(0, 1.1, 0));
  for (const f of flies) {
    if (!f.visible) continue; const u = f.userData; u.t += dt; f.rotation.y += dt * 8;
    if (u.t < 0.55) { u.v.y -= 14 * dt; f.position.addScaledVector(u.v, dt); }
    else { f.position.lerp(home, 1 - Math.exp(-dt * 9)); if (f.position.distanceTo(home) < 0.9 || u.t > 1.5) { f.visible = false; collectMillet(f.position); } }
  }
}

// ---------- item effects ----------
// coconuts: one for the head of every rival who is not too far. The ears on the road are the ones that whoever has been hit has lost
let goldRain = 0, goldT = 0;
const cocoGeo = new THREE.SphereGeometry(0.45, 12, 9), cocoMat = new THREE.MeshStandardMaterial({ color: 0x6b4423, roughness: 0.95 });
const cocos = [], loose = []; let botAtkT = 0;
function spawnCoco(bot) {
  let c = cocos.find(x => !x.visible); if (!c) { c = new THREE.Mesh(cocoGeo, cocoMat); c.castShadow = true; scene.add(c); cocos.push(c); }
  const p = bot.mesh.position; c.position.set(p.x, p.y + 22, p.z); c.scale.setScalar(1.5); c.visible = true; c.userData = { bot, vy: -4, spin: new THREE.Vector3(Math.random(), Math.random(), Math.random()) };
}
function updateEffects(dt) {
  for (const c of cocos) { if (!c.visible) continue; const u = c.userData, y0 = c.position.y; u.vy -= 24 * dt; c.position.y += u.vy * dt; if (inMare(u.bot.s) && (y0 - 50.2) * (c.position.y - 50.2) < 0) cambPluf(c.position.x, c.position.z, 0.35); c.rotation.x += u.spin.x * dt * 8; c.rotation.z += u.spin.z * dt * 8;
    { /* it follows her and bonks her on the head */ const b = u.bot, bp = b.mesh.position; c.position.x = bp.x; c.position.z = bp.z; const top = bp.y + 1.9;
      if (c.position.y <= top) { c.visible = false; if (THEME === 'arena') { if (b.on) stendi(b, c.position); } else if (b.on && !(b.stun > 0)) { b.stun = 1.4; hitPop(b); perde(b, 2); meta.ev('coco'); b.mad = 3; squawk(true); beep(260, 120, 0.18, 0.1, 'square'); if (Math.abs(b.gap) < 60) flash('Cocco in testa! ' + b.def.name, '#ffe680'); cheerT = 1.5; }
        for (let k = 0; k < 14; k++) emit(c.position, new THREE.Vector3((Math.random() - .5) * 6, 2 + Math.random() * 3, (Math.random() - .5) * 6), k % 2 ? 0xffffff : 0x8a5a2b, 0.5, 0.7, false, 12); }
    } }
  for (const m of loose) { if (!m.m.visible) continue; m.t += dt; const k = Math.min(1, m.t / 0.6), P = m.m.position; m.m.scale.setScalar(Math.min(1, m.t * 4)); m.m.rotation.y += dt * 3; const d = P.distanceTo(carW);
    if (magnetT > 0 && d < 17) m.via = true; if (m.via) P.lerp(tv.copy(carW).setY(carW.y + 1), 1 - Math.exp(-dt * 7)); else { P.lerpVectors(m.da, m.a, k); P.y += 3.2 * Math.sin(Math.PI * k) + (k >= 1 ? 0.12 * Math.sin(T * 3 + m.s) : 0); }
    if (phase === 'race' && (m.via ? d < 1.8 : k > 0.7 && Math.abs(m.s - st.s) < 2.4 && Math.abs(m.u - st.u) < 1.7 && Math.abs(P.y - carW.y) < 3)) { m.m.visible = false; m.via = false; collectMillet(P); }
    else if (st.s - m.s > 40 || phase !== 'race') { m.m.visible = false; m.via = false; } }
  // hibiscus: a whirl of petals around the car
  if (ibiscoT > 0) for (let k = 0; k < (isMobile ? 2 : 4); k++) { const a = T * 6 + k * Math.PI / 2, r = 2.4 + Math.random() * 0.8; emit(carW.clone().add(new THREE.Vector3(Math.cos(a) * r, 0.6 + Math.random() * 1.6, Math.sin(a) * r)), new THREE.Vector3(-Math.sin(a) * 4, 0.6, Math.cos(a) * 4).addScaledVector(fwd, st.v * 0.9), [0xff5fa2, 0xff9ac4, 0xffd1e3, 0xff3b7a][k % 4], 0.7, 0.8, false, -0.5, 'petal'); }
  // magnet: spinning red/blue sparks
  if (magnetT > 0 && Math.random() < 0.8) { const a = T * 9, r = 2.2; for (const [o, c] of [[0, 0xff4d4d], [Math.PI, 0x4d8bff]]) emit(carW.clone().add(new THREE.Vector3(Math.cos(a + o) * r, 1.1, Math.sin(a + o) * r)), fwd.clone().multiplyScalar(st.v * 0.95), c, 0.35, 0.25, true, 0, true); }
  // a gift from the sky (the balloons): golden millet rains into the car
  if (goldRain > 0) { goldRain -= dt; goldT -= dt; if (goldT < 0) { goldT = 0.2; collectMillet(carW.clone().add(new THREE.Vector3(0, 1.4, 0))); }
    for (let k = 0; k < 2; k++) emit(carW.clone().add(new THREE.Vector3((Math.random() - .5) * 6, 6 + Math.random() * 3, (Math.random() - .5) * 6)).addScaledVector(fwd, st.v * 0.3), new THREE.Vector3(0, -8, 0).addScaledVector(fwd, st.v * 0.9), 0xffd23f, 0.5, 0.8, true, 0, true); }
}

// ---------- rivals: the Ancestral Cockatiel and three cockatiel racers. They never touch you, but they race hard:
// each one keeps a preferred spot around you (slowly shuffling), so the positions change all race long ----------
const BOT_DEFS = [
  { name: 'Calopsita Ancestrale', anc: true, pref: 10, lane: 5 },
  { name: 'Lutina', kart: 0xffc21f, bird: 'lutino', pref: 20, lane: -6 },
  { name: 'Perla', kart: 0x2f8cff, bird: 'pearl', pref: -16, lane: 2 },
  { name: 'Faccia Bianca', kart: 0x2fbf62, bird: 'white', pref: -34, lane: -2 },
];
loadCharacterModels(); // sculpted hair, hands, sleeves, shorts and shoes from Blender (falls back to the built-in shapes)
const bots = BOT_DEFS.map((d, k) => { const mesh = d.anc ? makeRival() : makeBot(d.kart, d.bird); mesh.scale.setScalar(0.7); /* smaller than the player's car */ mesh.visible = false; scene.add(mesh); return { def: d, k, mesh, on: false, s: 0, u: d.lane, v: 0, mad: 0, taunt: 0, hit: 0, wasAhead: true, tmp: {}, gap: 0 }; });
const rival = bots[0].mesh, rv = bots[0];
// In the air the rivals keep to the line of the course, each at a height of its own: the wings open at the end of the ramp and close when they come down around the nest
const quotaTiro = s => { const R = rotta(); return carW.y + (R.q(s) - R.q(st.s)) * (st.s > R.pedana ? 1 : sstep(R.pedana, R.pedana + 60, s)); }; // how high something thrown ahead flies
// what the rivals can do to the others (rivali.js): c = null is the player
const RIV = { T: 0, s: 0, u: 0, goal: 4350, volo: false, libero: true, bots, spinta: b => { if (Math.abs(b.gap) < 26) suona('turbo', 0.16 * (1 - Math.abs(b.gap) / 30), 1.12); }, semi: b => spargiSemi(b, -1),
  uovo(b, c, rosso) { if (!c) return throwEggAt(b, rosso); const m = pezzo(rosso ? 'rosso' : 'uovo'); scene.add(m); eggs.push({ m, da: b, s: b.s + 3, u: b.u, tg: b.tg === VERDE ? VERDE : 0, uV: rosso ? 0 : clamp((c.u - b.u) * 0.8, -6, 6), v: b.v + 22, y: 1.4, vy: 3, h: b.mesh.position.y + 0.7, life: 4.5, dir: 1, target: rosso ? c : null, atMe: false, wild: false, red: rosso }); } };
// where the wheels stand: on the ground, or on a way that runs above or under it (w: the way, dolci_vie.js)
const suolo = (s, u, w) => w && w.Y ? roadY(s) + 0.02 + w.Y(s) : groundAt(s, u);
const accanto = b => rotta() || st.tg || b.tg ? Math.abs(b.mesh.position.y - carW.y) < 2.4 : st.hopY < 1.5;
function quotaBot(b, R, dt) { const q = R.q(b.s), t = roadY(b.s) + 0.02; if (b.s < R.pedana) { b.dy = t - q; return t; } const g = 1 - sstep(R.nido - 230, R.nido - 90, b.s); b.dy = lerp(b.dy || 0, ([2.6, -3.4, 5, -1.6][b.k % 4] + 2 * Math.sin(b.s * 0.013 + b.k * 2)) * g, 1 - Math.exp(-dt * 1.2)); return Math.max(t, q + b.dy); }
function alaBot(b, R, dt) { if (R.aereo) { const su = b.s > R.pedana && b.mesh.position.y > roadY(b.s) + 0.4 ? 1 : 0; b.ap = lerp(b.ap || 0, su, 1 - Math.exp(-dt * 6)); const e = b.aereo.userData.elica; e.rotation.z -= dt * (14 + b.v * 0.8); return; } const A = b.ala ||= (() => { const m = deltaplano(b.def.kart || 0x8a5cff); m.visible = false; scene.add(m); return m; })(), M = b.mesh, su = b.s > R.pedana && M.position.y > roadY(b.s) + 0.4 ? 1 : 0; b.ap = lerp(b.ap || 0, su, 1 - Math.exp(-dt * (su ? 7 : 5))); A.visible = M.visible && b.ap > 0.03; if (!A.visible) return;
  A.position.set(0, 3.55, -0.1).applyMatrix4(M.matrixWorld); A.quaternion.copy(M.quaternion); A.scale.set(0.86 * b.ap, 0.86, 0.86 * (0.4 + 0.6 * b.ap)); }
function rivalStart() { const qui = THEME === 'arena'; for (const b of bots) { Object.assign(b, { on: true, s: st.s + (qui ? [17, 32, -13, -24][b.k] : 10 + b.k * 7), u: b.def.lane * 0.8, v: 0, mad: 0, taunt: 0, hit: 0, stun: 0, slow: 0, push: 0, atk: undefined, wasAhead: !qui || b.k < 2, arr: false, urlo: 0 }); botAtkT = 0; b.mesh.visible = true; } rivaliNiente(bots); if (!qui) rivaliVia(bots, { classe, scuola: scuolaPrima(), stats: meta.profile.stats }); }
function squawk(angry) { if (!AC || suona(angry ? 'strido' : ['gioia', 'trillo'], angry ? 0.42 : 0.34, 0.92 + 0.18 * Math.random())) return; const t = AC.currentTime; for (let k = 0; k < (angry ? 3 : 2); k++) { const o = AC.createOscillator(), g = AC.createGain(); o.type = angry ? 'sawtooth' : 'square'; const f = angry ? 900 : 1500; o.frequency.setValueAtTime(f, t + k * 0.16); o.frequency.exponentialRampToValueAtTime(angry ? f * 0.45 : f * 1.4, t + k * 0.16 + 0.13); g.gain.setValueAtTime(0.0001, t + k * 0.16); g.gain.linearRampToValueAtTime(0.06, t + k * 0.16 + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, t + k * 0.16 + 0.14); o.connect(g); g.connect(eng.fx); o.start(t + k * 0.16); o.stop(t + k * 0.16 + 0.16); } }
function botHop(s) { const z = balzoAlto(s); if (z !== null) return z; if (cuoreQui()) { const d = (s - CUORE.da + 6) / (CUORE.a - CUORE.da + 14); return d > 0 && d < 1 ? 26 * d * (1 - d) : 0; } const ci = Math.floor(s / 160); if (!chasmChunk(ci)) return 0; const d = (s - ci * 160 - CHASM.off + 10) / (CHASM.len + 20); return d > 0 && d < 1 ? 28 * d * (1 - d) : 0; }
// ramps and bridges carry the rivals too: up along the deck, then a jump; and whoever of them is near enough to be seen does a figure in the air, two times out of three: once round with the nose down, or over backwards
function figuraBot(b) { const v = b.hv || 0, t = (v + Math.sqrt(Math.max(0, v * v + 40 * b.hy))) / 20; b.fg = v > 4 && t > 0.6 && Math.abs(b.gap || 0) < 80 && !(b.hit > 0) && Math.random() < 0.66 ? { q: Math.random() < 0.5, t: -0.05, T: Math.min(0.46, t - 0.14), v: Math.random() < 0.5 ? 1 : -1 } : null; }
function giraBot(b, m, dt) { const f = b.fg; f.t += dt; if (!(b.hy > 0) || f.t >= f.T || b.hit > 0) { b.fg = null; return; } if (f.t <= 0) return; const a = 6.2832 * (1 - Math.pow(1 - f.t / f.T, 1.7)); if (!f.q) { m.rotation.y += a * f.v; m.rotation.x += 0.5 * Math.sin(a / 2); return; } const x = b.face ? a : -a; m.rotation.x += x; m.position.addScaledVector(tv.set(Math.sin(m.rotation.y), 0, Math.cos(m.rotation.y)), -0.56 * Math.sin(x)).y += 0.56 * (1 - Math.cos(x)); }
function botSalto(b, dt) { if (b.ry) { /* over a ramp: she climbs onto it, or falls onto it from the air, always as a thing with a weight */ const y = b.hy || 0, p = b.ryP; if (p === undefined) b.vs = y > 0 ? b.hv || 0 : 0; if (y > b.ry + 0.02) { b.vs -= 20 * dt; b.hy = Math.max(b.ry, y + b.vs * dt); } else { b.hy = Math.min(b.ry, y + 17 * dt); b.vs = p !== undefined && dt > 0 ? clamp((b.ry - p) / dt, -20, 17) : 0; } b.hv = b.hy > b.ry + 0.02 ? b.vs : b.rv; b.ryP = b.ry; b.ry = 0; return b.hy; } if (b.ryP !== undefined && b.hy > 0.5) figuraBot(b); b.ryP = undefined; if (b.hy) { b.hv = (b.hv || 0) - 20 * dt; b.hy = Math.max(0, b.hy + b.hv * dt); } return b.hy || 0; }
// on the clouds everything is soft: a low breath, two notes far away, the tufts that come open round the wheels. In the very middle one is sent higher
const NUBE = { ciuffi: (n, k) => sfiocca(carW.x, carW.y, carW.z, fwd.x * st.v, fwd.z * st.v, n, k),
  sopra: (p, q, centro) => { const f = [392, 494, 587, 740, 880][Math.min(4, q.bene - 1)]; soffio(0.10, 0.9, 1500, 260); beep(f, f, 0.55, 0.045, 'sine'); setTimeout(() => beep(f * 1.5, f * 1.5, 0.8, 0.03, 'sine'), 130); buzz(8); NUBE.ciuffi(18, 1); setTimeout(() => phase === 'race' && NUBE.ciuffi(10, 0.8), 190); if (st.tricked) { st.boost = Math.max(st.boost, 0.4); boostKick = 0.4; }
    if (centro) { segna('centro', 100); setTimeout(() => { beep(f * 2, f * 2, 0.5, 0.03, 'sine'); beep(f * 2.5, f * 2.5, 0.6, 0.022, 'sine'); }, 260); if (p.oro) spighe(3); } },
  sotto: () => { soffio(0.10, 1.0, 900, 200); NUBE.ciuffi(16, 1.3); } };
// the whales of the lighthouse course (balene.js): a deep thump, their voice, and the sea on the lens for whoever falls in
const versoBalena = (v, f = 0) => { if (suona(['balena1', 'balena2'], 0.85 * v, 1 + f)) return; const t = [0, 0.5, 1.15]; [[170, 300, 0.75], [330, 190, 0.8], [210, 120, 1.1]].forEach(([a, b, d], i) => setTimeout(() => { beep(a * (1 + f), b * (1 + f), d, 0.055 * v, 'sine'); beep(a * 1.98 * (1 + f), b * 2.02 * (1 + f), d, 0.018 * v, 'sine'); }, t[i] * 1000)); };
// the dolphins of the lagoon (delfini.js): whistles and clicks, the plunge, and the push of whoever swims along with them
const fischio = (a, b, d, v) => beep(a, b, d, v, 'sine'), DELFINI = {
  fischia: v => { if (suona(['delfino1', 'delfino2'], 0.55 * v, 0.92 + 0.2 * Math.random())) { if (Math.random() < 0.5) suona('delfino_clic', 0.6 * v, 1, 0, 0.45); return; } const f = 1500 + Math.random() * 500; fischio(f, f * 1.9, 0.16, 0.026 * v); setTimeout(() => fischio(f * 1.9, f * 1.25, 0.20, 0.022 * v), 150); if (Math.random() < 0.5) for (let i = 0; i < 7; i++) setTimeout(() => beep(2600, 1900, 0.018, 0.016 * v, 'square'), 420 + i * 42); },
  tuffo: k => suona('tuffo', 0.40 * k, 1.25) || soffio(0.075 * k, 0.45, 1500, 380),
  insieme: () => { segna('delfino', 150); st.boost = Math.max(st.boost, 1.0); boostKick = 0.8; buzz(20); for (let i = 0; i < 3; i++) suona(i & 1 ? 'delfino2' : 'delfino1', 0.5, 0.94 + 0.14 * i, 0, 0.13 * i) || setTimeout(() => fischio(1700 + 620 * i, 2300 + 850 * i, 0.15, 0.03), i * 110); beep(300, 800, 0.35, 0.05, 'triangle'); } };
// the balloons of the coast course: the cloth gives with a deep soft note, then the burner blows
const PALLONI = { rimbalzo: centro => { if (!suona('boing', 0.46, 0.74)) { beep(150, 330, 0.34, 0.12, 'sine'); beep(300, 640, 0.26, 0.045, 'triangle'); } soffio(0.16, 0.9, 900, 380); buzz(18); segna('mongolfiera', centro ? 250 : 150); if (centro) { segna('centro', 100); setTimeout(() => { beep(784, 784, 0.4, 0.035, 'sine'); beep(1175, 1175, 0.5, 0.025, 'sine'); }, 160); spighe(2); } },
  telo: centro => { suona('atterra', 0.7, 0.9); soffio(0.20, 0.5, 700, 240); buzz(centro ? [18, 40, 30] : 16); segna('telo', centro ? 300 : 120); cheerT = Math.max(cheerT, 1.4); st.boost = Math.max(st.boost, centro ? 1.3 : 0.7); boostKick = Math.max(boostKick, centro ? 1 : 0.5); if (centro) { [659, 880, 1175].forEach((f, i) => setTimeout(() => beep(f, f, 0.3, 0.05, 'triangle'), i * 80)); spighe(3); } } }; // the cloth where one lands
// the flock of the lighthouse course (gregge.js). "Beee": a rough tone with a strong tremble, through the two resonances of an open "e"
function belato(vol, f) { if (!AC || !soundOn || !sfxOn || !eng || suona(['pecora1', 'pecora2', 'pecora3'], vol * 2.6, clamp(f / 330, 0.68, 1.4) * (0.95 + 0.1 * Math.random()), Math.random() * 0.8 - 0.4)) return; const t = AC.currentTime, d = 0.5 + Math.random() * 0.4, o = AC.createOscillator(), g = AC.createGain(), tr = AC.createGain(), lf = AC.createOscillator(), lg = AC.createGain(); o.type = 'sawtooth'; o.frequency.setValueAtTime(f * 0.84, t); o.frequency.linearRampToValueAtTime(f * 1.06, t + 0.1); o.frequency.linearRampToValueAtTime(f * 0.86, t + d); lf.frequency.value = 8 + Math.random() * 2.5; lg.gain.value = 0.42; tr.gain.value = 0.58; lf.connect(lg); lg.connect(tr.gain);
  for (const [fr, q, k] of [[620, 5, 1], [1750, 7, 0.75], [2600, 6, 0.3]]) { const b = AC.createBiquadFilter(), bg = AC.createGain(); b.type = 'bandpass'; b.frequency.value = fr * (0.9 + f / 3600); b.Q.value = q; bg.gain.value = k; o.connect(b); b.connect(bg); bg.connect(tr); } g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + 0.05); g.gain.setValueAtTime(vol, t + d * 0.7); g.gain.linearRampToValueAtTime(0, t + d); tr.connect(g); g.connect(eng.fx); o.start(t); lf.start(t); o.stop(t + d + 0.02); lf.stop(t + d + 0.02); }
const GREGGE = { belato: (k, f) => belato(0.20 * k, f), campanaccio: k => { const q = Math.random() * 4 | 0, f = [523, 587, 659, 494][q]; if (suona('campanaccio', 0.62 * k, [1, 1.12, 1.26, 0.94][q])) return; beep(f, f * 0.99, 0.16, 0.022 * k, 'square'); beep(f * 1.51, f * 1.5, 0.09, 0.016 * k, 'square'); }, bau: k => { if (suona('cane', 0.6 * k)) return; for (let i = 0; i < 2; i++) setTimeout(() => { beep(520, 210, 0.10, 0.10 * k, 'sawtooth'); soffio(0.07 * k, 0.12, 2400, 500); }, i * 190); },
  rimbalzo: (h, v, n, ultimo, nera) => { st.gs = st.s; st.air = true; st.flare = 0; st.tricked = false; st.hopY = h; st.rampY = 0; st.hopV = v; st.crest = true; st.v = Math.max(st.v, 33); buzz(14); beep(110 + n * 16, 62, 0.2, 0.14, 'sine'); soffio(0.10, 0.25, 900, 260); belato(0.24, nera ? 210 : 300 + n * 34); segna('pecora' + Math.min(4, n), 50 + 40 * n); if (nera) { segna('nera', 200); spighe(3); }
    for (let k = 0; k < 7; k++) { const a = k / 7 * 6.28; emit(carW.clone().add(tv.set(0, 0.2, 0)), new THREE.Vector3(Math.cos(a) * 2.6, 1.6 + Math.random() * 1.6, Math.sin(a) * 2.6).addScaledVector(fwd, st.v * 0.6), nera ? 0x3a322e : 0xfff3df, 0.5, 0.75, false, 5); } if (ultimo) { st.crest = false; st.boost = Math.max(st.boost, 0.6); boostKick = 0.4; cheerT = 1.1; } },
  slalom: () => { segna('slalom', 200); spighe(2); cheerT = 1; } };
// the wool festival at the start of the lighthouse course (lana.js)
// the dandelions at the top of the cliff (soffioni.js)
// the butterflies of the glass house (farfalle.js): each that settles on the kart is a note, one after the other they climb; at the door they take it up
const FARFA = { sagoma: () => leg.ombra?.geometry, sveglia: () => suona('farfalle', 0.55) || soffio(0.10, 1.4, 2600, 900),
  presa: (n, oro) => { const f = 523.25 * 2 ** ([0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 26, 28][Math.min(12, (n - 1) >> 1)] / 12); beep(f, f * 1.003, 0.16, 0.036, 'triangle'); beep(f * 2, f * 2, 0.09, 0.012, 'sine'); buzz(5); if (oro) { segna('alioro', 120); spighe(3); cheerT = 1.6; [1319, 1568, 2093].forEach((q, i) => setTimeout(() => beep(q, q, 0.2, 0.04, 'triangle'), 70 + i * 70)); } },
  volo: n => { if (st.drift) sospendi(); st.gs = st.s; st.air = true; st.tricked = false; st.flare = 0; suona('farfalle', 0.9, 0.92) || soffio(0.2, 1.6, 2200, 700); cheerT = 2.6; buzz([10, 20, 10, 20, 14]); flash(n + ' farfalle!', '#58b2ff', 1100); meta.ev('farfalle'); [523, 659, 784, 988, 1175].slice(0, 2 + (n >> 2)).forEach((q, i) => setTimeout(() => beep(q, q * 1.003, 0.5, 0.032, 'triangle'), 60 + i * 110)); },
  gruppo: (n, tutte) => segna('ali', 7 * n + (tutte ? 10 : 0)), posa: n => segna('alivolo', 10 * n) };
// the flamingos of the coast course (fenicotteri.js): every step on the water is a drop, higher and higher; then the flock calls
const FIORI_ = [0xe0559c, 0xfbeef4, 0xf59a4e]; // the flowers of the three garlands
const GHIRL = { sagoma: () => leg.ombra?.geometry, invito: () => { const k = +localStorage.getItem('pulli_ghirlande') || 0; if (k < 3) { localStorage.setItem('pulli_ghirlande', k + 1); flash('Prendi le ghirlande!', '#ff9ad0', 1500); } },
  presa: (n, bene) => { suona('ghirlanda' + n, 0.75) || [0, 4, 7].forEach((h, i) => setTimeout(() => beep(587 * 2 ** ((h + 2 * n - 2) / 12), 587 * 2 ** ((h + 2 * n - 2) / 12), 0.22, 0.06, 'triangle'), i * 80)); segna('ghirlanda', bene ? 100 : 60); cheerT = 1.2; buzz(14); scoppio(carW, 8, [FIORI_[n - 1], 0xffffff], 6, 0.5, 0.8, 'petal'); if (n === 3) { segna('fiorita', 200); st.boost = Math.max(st.boost, 1.3); boostKick = 1; } meta.ev('ghirlanda'); } }; // (the words are already in the list of the points)
const FENI = { parte: () => { suona('stormo', 0.8) || soffio(0.26, 2.2, 1500, 420); buzz(14); }, richiamo: v => suona(['fenicottero1', 'fenicottero2'], 0.5 * v, 0.88 + 0.26 * Math.random()),
  passo: n => { const f = 440 * 2 ** ([0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 26, 28, 31, 33, 36][Math.min(15, n - 1)] / 12); if (suona('blop', 0.36, 0.86 + 0.06 * Math.min(n, 15))) barra(Math.min(n - 1, 13), 0.26, 0.045); else { beep(f * 0.62, f * 1.02, 0.075, 0.075, 'sine'); setTimeout(() => beep(f, f, 0.17, 0.034, 'triangle'), 45); } segna('orma', 10); st.boost = Math.max(st.boost, 0.22); boostKick = Math.max(boostKick, 0.22); buzz(7); },
  volo: () => { segna('primovolo', 250); spighe(3); st.boost = Math.max(st.boost, 1.6); boostKick = 1; cheerT = 2.4; buzz([14, 30, 14, 30, 24]); meta.ev('primovolo'); suona('fenicottero2', 0.55, 1.5); setTimeout(() => suona('stormo', 0.55, 1.12), 350); [1319, 1568, 1976, 2637].forEach((f, i) => setTimeout(() => beep(f, f, 0.24, 0.045, 'triangle'), 80 + i * 90)); } };
const SOFFI = { uno: (n, d) => { soffio(0.24, 0.55, 3600, 700); const f = [523, 587, 659, 784, 880, 1047, 1175][Math.min(6, n - 1)]; beep(f, f, 0.24, 0.05, 'triangle'); beep(f * 2, f * 2, 0.16, 0.018, 'sine'); segna('soffione', 30); st.boost = Math.max(st.boost, 0.5); boostKick = Math.max(boostKick, 0.35); buzz(12); cheerT = Math.max(cheerT, 0.7); },
  tutti: () => { segna('soffioni', 250); spighe(3); st.boost = Math.max(st.boost, 1.6); boostKick = 1; cheerT = 2; meta.ev('soffioni'); [1047, 1319, 1568, 2093].forEach((f, i) => setTimeout(() => beep(f, f, 0.2, 0.05, 'triangle'), 90 + i * 80)); },
  alto: () => soffio(0.09, 0.5, 2600, 600), gigante: () => { soffio(0.34, 1.9, 3000, 240); segna('soffiogrande', 60); buzz([15, 30, 15]); cheerT = 2.2; [659, 784, 988, 1175, 1319, 1568, 1976].forEach((f, i) => setTimeout(() => beep(f, f * 1.004, 0.5, 0.026, 'sine'), i * 95)); },
  coccinella: n => { spighe(1); beep(1568, 1568, 0.07, 0.04, 'triangle'); setTimeout(() => beep(2093, 2093, 0.12, 0.04, 'triangle'), 70); if (!n) { segna('coccinella', 100); cheerT = 1.6; } } };
const LANA = { via: () => { suona('vela', 0.5, 0.8) || soffio(0.16, 0.6, 900, 300); suona('legno', 0.45, 0.6); beep(140, 80, 0.25, 0.08, 'sine'); }, tic: (k, n) => { if (k > 0.05) beep(n % 2 ? 1900 : 1650, 900, 0.035, 0.030 * k, 'triangle'); },
  calcio: (k, r, altri) => { suona('tonfo', (altri ? 0.25 : 0.55) * (0.6 + 0.4 * k), 1.7 - 0.25 * r) || beep(180 - 30 * r, 70, 0.16, 0.12 * k, 'sine'); soffio(0.05 + 0.08 * k, 0.22, 1100, 380); if (altri) return; buzz(16); segna('gomitolo', 30); cheerT = Math.max(cheerT, 0.6); st.boost = Math.max(st.boost, 0.25); },
  tocco: () => { st.v *= 0.965; buzz(10); }, birillo: (k, mio, n) => { if (k > 0.02) { suona('legno', 0.5 * k, 1.25 + 0.05 * n) || beep(420 + 30 * n, 260, 0.07, 0.08 * k, 'triangle'); barra(n, 0.24 * k) || beep(520 + 60 * n, 480 + 60 * n, 0.10, 0.030 * k, 'sine'); } if (mio) segna('birillo', 20); },
  strike: () => { segna('strikelana', 300); meta.ev('strike'); cheerT = 2.6; buzz([18, 50, 30]); st.boost = Math.max(st.boost, 1.1); boostKick = 1; suona('gioia', 0.8); [659, 784, 988, 1319, 1568].forEach((f, i) => setTimeout(() => beep(f, f, 0.22, 0.05, 'triangle'), i * 75)); spighe(3); } };
// the millet train over the road (treno.js)
const TRENO = { fischia: () => { if (suona('fischio', 0.62)) return; for (const [q, v] of [[523, 0.05], [659, 0.045], [784, 0.04], [988, 0.02]]) { beep(q * 0.96, q, 0.16, v, 'triangle'); setTimeout(() => beep(q, q * 0.985, 0.75, v, 'triangle'), 130); } soffio(0.10, 0.9, 5200, 2600); }, ciuf: k => { if (k > 0.05 && !suona('sbuffo', 0.8 * k, 0.94 + 0.1 * Math.random())) { soffio(0.12 * k, 0.16, 1500, 420); beep(92, 60, 0.06, 0.05 * k, 'sine'); } } };
// the light of the lighthouse to follow (fascio.js)
const LANTERNA = { chiama: () => { flash('Segui la luce!', '#ffe9a8'); if (barra(0, 0.34, 0, 60)) { barra(2, 0.30, 0.16, 60); barra(4, 0.30, 0.32, 60); } else { beep(262, 392, 0.9, 0.05, 'sine'); beep(392, 587, 1.1, 0.03, 'triangle'); } }, nota: n => { const k = Math.min(n, 9), f = 330 * 2 ** ([0, 2, 4, 7, 9, 12, 14, 16, 19, 21][k] / 12); beep(f, f * 1.003, 0.26, 0.038, 'triangle'); beep(f * 2, f * 2, 0.14, 0.012, 'sine'); if (n % 2 === 1) segna('luce', 25); }, fine: q => { if (q > 0.6) { segna('luciola', q > 0.85 ? 400 : 200); cheerT = 2.5; st.boost = Math.max(st.boost, 1.1); boostKick = 1; [659, 784, 988, 1319].forEach((f, i) => setTimeout(() => beep(f, f, 0.20, 0.05, 'triangle'), i * 80)); } soffio(0.12, 0.9, 700, 3400); } };
// the kites that drag the karts up the headland (aquiloni.js)
const VELE = { prendi: () => { if (st.drift) sospendi(); beep(300, 880, 0.24, 0.08, 'triangle'); beep(1600, 1500, 0.05, 0.05, 'square'); soffio(0.16, 0.9, 500, 2400); buzz(25); boostKick = Math.max(boostKick, 0.6); cheerT = 1.8; segna('aquilone', 150); },
  raffica: i => { soffio(0.20 + 0.04 * i, 1.3 + 0.25 * i, 300, 2100 + 300 * i); beep(230 + 50 * i, 520 + 130 * i, 0.55, 0.05, 'sine'); buzz(14); cheerT = Math.max(cheerT, 1 + 0.3 * i); segna('raffica', 60 + 40 * i); },
  posa: tr => { beep(130, 62, 0.13, 0.11, 'sine'); soffio(0.06, 0.18, 900, 300); buzz(10); st.shake = Math.max(st.shake || 0, 0.07); st.boost = Math.max(st.boost, tr ? 1.0 : 0.35); if (tr) { boostKick = 0.7; beep(300, 1000, 0.3, 0.06, 'sawtooth'); } },
  giro: () => { soffio(0.17, 0.9, 700, 2800); segna('looping', 120); }, lascia: () => { soffio(0.16, 1.3, 1900, 320); beep(620, 1400, 0.45, 0.05, 'sine'); segna('colvento', 100); } };
// the high fives under the pergola, and the monkeys on board (pergola.js)
const CINQUE = { pronti: () => { cheerT = Math.max(cheerT, 0.5); }, batti: (n, oro, spiga) => { suona('cinque', 0.95, 0.94 + 0.05 * n) || beep(1100, 260, 0.05, 0.12, 'square'); suona('scimmia' + (1 + n % 3), 0.55, 0.96 + 0.04 * n); [523, 659, 784, 880, 1047, 1319].slice(0, n).slice(-1).forEach(q => beep(q, q, 0.14, 0.05, 'triangle')); buzz(24); cheerT = Math.max(cheerT, 1.5); st.boost = Math.max(st.boost, oro ? 1.5 : 0.45); boostKick = Math.max(boostKick, oro ? 1 : 0.45); segna('cinque', oro ? 300 : 40 + 20 * n); meta.ev('cinque'); if (spiga || oro) for (let i = 0; i < (oro ? 5 : 1); i++) setTimeout(() => { if (phase === 'race') collectMillet(carW); }, 260 + 110 * i); },
  tutte: () => { segna('banda', 300); cheerT = 2.6; }, seduta: () => { beep(190, 120, 0.09, 0.07, 'sine'); }, ciao: i => { suona('scimmia' + (1 + i), 0.5, 1.08); suona('fruscio', 0.4, 1.2); st.boost = Math.max(st.boost, 0.5); collectMillet(carW); } };
// the monkeys that throw the karts from one liana to the next (liane.js)
const LIANE = { prendi: (i, q) => { if (!i) acroAiuto(); if (st.drift) sospendi(); suona('cinque', 0.8, 0.92 + 0.08 * i) || beep(900, 300, 0.05, 0.10, 'square'); suona('liana', 0.55, 1 + 0.06 * i) || soffio(0.12, 0.7, 500, 1500); suona('scimmia' + (1 + i % 3), 0.5, 1 + 0.05 * i); buzz(22); cheerT = Math.max(cheerT, 1.4); boostKick = Math.max(boostKick, q ? 0.7 : 0.35); segna('liana', 60 + 40 * i); },
  salto: (i, oro) => { suona('fruscio', 0.6, 1 + 0.08 * i) || soffio(0.16, 0.7, 700, 2800); if (i > 2) suona('scimmia2', 0.5, 1.1); if (oro) { boostKick = 1; [659, 831, 988, 1319, 1661].forEach((f, k) => setTimeout(() => beep(f, f, 0.14, 0.05, 'triangle'), k * 70)); } buzz(oro ? 30 : 12); },
  oro: () => { suona('stellina', 0.9) || beep(1568, 2093, 0.2, 0.06, 'triangle'); segna('scimmiadoro', 200); spighe(3); cheerT = 2.6; }, /* the golden monkey */
  scia: dt => { if (Math.random() < dt * 40) emit(car.position.clone().add(new THREE.Vector3((Math.random() - 0.5) * 1.8, 0.3 + Math.random(), (Math.random() - 0.5) * 1.8)), new THREE.Vector3(0, 0.6, 0), 0xffc84a, 0.55, 0.7, true, 0, true); }, pronto: () => beep(1320, 1320, 0.05, 0.035, 'triangle'),
  giro: (p, i) => { segna(p ? 'capriola' : 'doppia', p ? 160 : 90); (p ? [880, 1175, 1568] : [784, 1047]).forEach((f, k) => setTimeout(() => beep(f * (1 + 0.06 * i), f * (1 + 0.06 * i), 0.10, 0.045, 'triangle'), k * 55)); cheerT = 2; }, lascia: n => { meta.ev('liana'); if (n > 2) { segna('trapezio', n > 3 ? 400 : 250); cheerT = 2.4; } st.boost = Math.max(st.boost, 0.7 + 0.35 * n); boostKick = 1; } };
// the aquarium one drives through, and its walls of glass (acquario.js)
const ACQUA = { luce: k => { setVasca(k); applyTimeK(dayK); dayKShown = dayK; }, sotto: k => { if (eng && eng.uwLP) eng.uwLP.frequency.setTargetAtTime(k ? 1500 : 20000, AC.currentTime, 0.12); },
  porta: k => { soffio(0.20 * k, 1.0, 3800, 700); beep(70, 128, 0.8, 0.07 * k, 'sine'); for (let i = 0; i < 5; i++) setTimeout(() => beep(1300 + 120 * i, 700, 0.03, 0.035 * k, 'square'), 60 + i * 85); },
  soglia: dentro => { soffio(0.15, 0.6, dentro ? 2600 : 500, dentro ? 300 : 2800); suona('varco', 0.34, dentro ? 0.9 : 1.15) || beep(dentro ? 420 : 160, dentro ? 130 : 480, 0.4, 0.06, 'sine'); if (dentro) cheerT = 1.6; },
  salta: (v, pd, verso, n) => { st.gs = st.s; st.air = true; st.flare = 0; st.tricked = false; st.hopY = Math.max(0.01, st.rampY); st.rampY = 0; st.hopV = v; st.lancioU = verso * (pd ? 6 : 4.5); st.v = Math.max(st.v, 34); beep(pd ? 330 : 260, pd ? 990 : 640, 0.26, 0.07, 'triangle'); soffio(0.12, 0.4, 700, 2600); buzz(20); cheerT = Math.max(cheerT, 1.2); boostKick = Math.max(boostKick, 0.4); segna('parete', pd ? 80 : 40); if (n === 4) { segna('mezzotubo', 250); cheerT = 2.2; }
    for (let k = 0; k < 8; k++) emit(carW.clone().addScaledVector(left, (Math.random() - .5) * 1.6), new THREE.Vector3((Math.random() - .5) * 3, 2 + Math.random() * 3, (Math.random() - .5) * 3).addScaledVector(fwd, st.v * 0.5), [0xffc23a, 0x7ff0ff][k % 2], 0.5, 0.5, true, 5); },
  bussa: k => { beep(94, 46, 0.24, 0.24 * k, 'sine'); beep(210, 90, 0.09, 0.09 * k, 'triangle'); setTimeout(() => { beep(2900, 1500, 0.05, 0.030 * k, 'square'); beep(3700, 2300, 0.04, 0.020 * k, 'square'); }, 40); setTimeout(() => beep(2300, 1700, 0.05, 0.018 * k, 'square'), 170); st.shake = Math.max(st.shake || 0, 0.10 * k); buzz(18); },
  getto: k => soffio(0.17 * k, 1.35, 2400, 900),
  doccia: () => { bagnaSchermo(0.5); soffio(0.22, 0.5, 1700, 500); beep(300, 120, 0.2, 0.06, 'sine'); buzz(30); segna('doccia', 30); for (let k = 0; k < 10; k++) emit(carW.clone().add(new THREE.Vector3((Math.random() - .5) * 2, 0.6 + Math.random(), (Math.random() - .5) * 2)), new THREE.Vector3((Math.random() - .5) * 7, 2 + Math.random() * 3, (Math.random() - .5) * 7).addScaledVector(fwd, st.v * 0.7), 0xd8fbff, 0.6, 0.6, false, 9); } };
// the chameleon on the climb of the coast (camaleonte.js): its tongue takes a kart and flings it up the hill
const LINGUA = { appare: () => { [392, 494, 587, 784, 988].forEach((f, i) => setTimeout(() => beep(f, f * 1.02, 0.26, 0.030, 'triangle'), i * 95)); soffio(0.07, 1.1, 500, 1900); },
  schiocca: k => { if (suona('schiocco', 0.66 * k)) return; beep(1500, 260, 0.11, 0.10 * k, 'sawtooth'); soffio(0.22 * k, 0.16, 4200, 900); },
  attacca: () => { if (st.drift) sospendi(); st.tirato = true; st.gs = st.s; st.air = true; st.crest = false; st.flare = 0; st.tricked = true; st.hopY = Math.max(0.01, st.rampY); st.rampY = 0; st.hopV = 3; beep(520, 95, 0.13, 0.17, 'sine'); beep(150, 1150, 0.62, 0.06, 'triangle'); soffio(0.18, 0.7, 600, 2600); buzz(35); boostKick = 1; cheerT = 2; st.shake = 0.16; segna('lingua', 120); },
  preso: b => { if (Math.abs(b.gap || 0) < 70) { beep(480, 110, 0.10, 0.05, 'sine'); squawk(true); } },
  lascia: ok => { st.tricked = st.tirato = false; if (!ok) return; st.gs = st.s; st.hopV = 9.6; st.boost = Math.max(st.boost, 0.9); boostKick = 1; cheerT = 2; beep(240, 1300, 0.34, 0.09, 'sawtooth'); soffio(0.22, 0.8, 900, 3400); buzz([20, 30, 40]); segna('fionda', 80);
    for (let k = 0; k < (isMobile ? 8 : 14); k++) emit(carW.clone().add(new THREE.Vector3((Math.random() - .5) * 1.6, 0.8 + Math.random(), (Math.random() - .5) * 1.6)), new THREE.Vector3((Math.random() - .5) * 6, 2 + Math.random() * 4, (Math.random() - .5) * 6).addScaledVector(fwd, st.v * 0.75), [0xff8fa0, 0xffd6dc][k % 2], 0.4, 0.6, false, 9); },
  gnam: k => { if (k <= 0.02) return; if (suona('gnam', 0.62 * k, 0.9, 0, 0.08)) return; for (let i = 0; i < 3; i++) setTimeout(() => { beep(260 - i * 25, 120, 0.09, 0.09 * k, 'square'); soffio(0.05 * k, 0.08, 1500, 600); }, 90 + i * 330); setTimeout(() => beep(130, 70, 0.30, 0.10 * k, 'sine'), 1150); } };
// the peacock before the nest of the coast (pavone.js): its call, the rustle of the fan, one note for every row of eyes the wheels pass on
const PAVONE = { verso: () => { if (suona('pavone', 0.58)) { suona('pavone', 0.34, 1.06, 0, 0.86); PAVONE.gira(0.6); return; } const paon = (d, k) => setTimeout(() => { beep(560, 1080, 0.20, 0.085 * k, 'sawtooth'); beep(563, 1090, 0.20, 0.05 * k, 'triangle'); setTimeout(() => { beep(1080, 470, 0.46, 0.075 * k, 'sawtooth'); beep(1090, 476, 0.46, 0.05 * k, 'triangle'); }, 190); }, d); paon(0, 0.55); paon(820, 0.35); PAVONE.gira(0.6); },
  gira: (k = 1) => { for (let i = 0; i < 7; i++) setTimeout(() => soffio(0.055 * k, 0.16, 5200 - i * 300, 2400), i * 85); },
  nota: n => { const f = [523, 587, 659, 784, 880, 1047, 1175, 1319][Math.min(7, n)]; beep(f, f, 0.30, 0.055, 'triangle'); beep(f * 2, f * 2, 0.18, 0.018, 'sine'); soffio(0.05, 0.12, 3200, 1500); if (!n) segna('piume', 60); st.boost = Math.max(st.boost, 0.25); } };
// the giant cockatiel of the city (calopsitona.js): the wings that arrive, the thud that makes everybody hop, its whistles, the toes, the way between its feet
const CALONA = { ali: (n, k, passo = 0.34) => { for (let i = 0; i < n; i++) setTimeout(() => { if (suona('ala_grande', 0.70 * k, 0.9 + 0.16 * Math.random())) return; soffio(0.17 * k, 0.30, 620, 150); beep(74, 44, 0.22, 0.07 * k, 'sine'); }, i * passo * 1000); },
  fischio: (L, k = 1) => { if (!AC || !sfxOn) return; let t = AC.currentTime + 0.02; for (const [f0, f1, d, v = 1] of L) { wNote(f0, f1, t, d * 1.12, 0.078 * k * v); wNote(f0 * 2.01, f1 * 2.01, t, d, 0.012 * k * v); wNote(f0, f1, t + 0.21, d * 1.2, 0.020 * k * v); t += d + 0.07; } },
  arriva: () => { CALONA.ali(9, 0.75, 0.38); CALONA.fischio([[1240, 1660, 0.20], [1660, 1480, 0.16], [1480, 1980, 0.34]], 0.45); cheerT = 1.6; },
  tonfo: k => { beep(66, 32, 0.55, 0.26 * k, 'sine'); beep(140, 50, 0.20, 0.10 * k, 'triangle'); soffio(0.30 * k, 0.6, 420, 90); buzz([30, 20, 45]); st.shake = Math.max(st.shake || 0, 0.30 * k); if (!st.air && !st.glide && st.hopY === 0) { st.gs = st.s; st.air = true; st.flare = 0; st.tricked = false; st.crest = false; st.hopY = 0.02; st.hopV = 5.5 + 2.5 * k; } segna('tonfo', 80); },
  richiamo: () => CALONA.fischio([[1560, 1720, 0.16], [1720, 1300, 0.40], [1180, 1240, 0.14], [1240, 920, 0.55, 0.8]]),
  dito: () => { st.gs = st.s; st.air = true; st.flare = 0; st.tricked = false; st.crest = false; st.hopY = 0.05; st.hopV = 7; beep(230, 95, 0.16, 0.13, 'sine'); beep(320, 620, 0.16, 0.05, 'triangle'); buzz(18); segna('dito', 60); },
  sotto: () => { segna('zampe', 150); cheerT = 1.6; CALONA.fischio([[1980, 2380, 0.10], [2380, 2090, 0.14]], 0.8); },
  decolla: () => { CALONA.ali(10, 1, 0.36); soffio(0.24, 0.9, 900, 180); st.shake = Math.max(st.shake || 0, 0.14); },
  felice: () => { CALONA.fischio([[1320, 1760, 0.12], [1760, 2090, 0.12], [1980, 2640, 0.22], [2350, 2090, 0.12], [2090, 2790, 0.34]], 0.8); cheerT = 2; } };
// the giant crab that bowls coconuts (granchio.js)
const STAPPO = { // the bottle of the Island: the ribbon comes undone, the letter rustles, the chicks peep, the cork creaks and flies away
  luce: () => { applyTimeK(dayK); dayKShown = dayK; }, pronta: g => scopri(Math.floor(4086 / 160), g), nastro: () => { soffio(0.12, 0.4, 2600, 6500); if (!sonoro('scatto')) beep(700, 1500, 0.18, 0.03, 'sine'); }, carta: k => soffio(0.05 + 0.05 * k, 0.15, 1500 + Math.random() * 900, 3600),
  pigola: (i, k = 1) => { const f = [2500, 2900, 2200][i % 3]; if (suona('cip3', 0.28 * k, [1.16, 1.32, 1.02][i % 3])) return; beep(f, f * 1.2, 0.06, 0.026 * k, 'sine'); setTimeout(() => beep(f * 1.1, f * 0.9, 0.08, 0.022 * k, 'sine'), 75); }, scricchia: k => suona('sughero', 0.18 + 0.24 * k, 0.8 + 0.4 * k + 0.1 * Math.random()) || beep(210 + 120 * Math.random(), 300 + 240 * k, 0.07, 0.025 + 0.03 * k, 'sawtooth'),
  botto: vicino => { const k = vicino ? 1 : 0.5; beep(120, 820, 0.07, 0.24 * k, 'sine'); beep(76, 34, 0.55, 0.24 * k, 'sine'); setTimeout(() => soffio(0.34 * k, 1.5, 700, 5200), 40); if (vicino) buzz([40, 20, 60]); }, spinta: () => { st.boost = Math.max(st.boost, 1.3); st.v = Math.max(st.v, 42); boostKick = 1; cheerT = 2; },
  tuffo: () => { if (suona('tuffo', 0.7, 0.9)) return; soffio(0.20, 1.1, 400, 2200); beep(90, 40, 0.5, 0.12, 'sine'); } };
const MULINO = { // the windmill of the Faro: its warm light, the wood that knocks, the sails that go by
  luce: k => { setCaldo(k); applyTimeK(dayK); dayKShown = dayK; if (eng && eng.ecoW) eng.ecoW.gain.setTargetAtTime(0.16 * k, AC.currentTime, 0.25); }, pronta: g => scopri(Math.floor(2436 / 160), g),
  pala: k => soffio(0.05 + 0.13 * k, 0.75, 240, 900), toc: su => { if (suona('legno', 0.36, su ? 0.84 : 0.66)) return; beep(su ? 210 : 165, 95, 0.05, 0.05, 'triangle'); beep(620, 300, 0.02, 0.012, 'square'); }, grano: () => { soffio(0.12, 0.35, 3200, 6800); spighe(3); segna('mucchio', 30); buzz(12); },
  macina: (n, tutte) => { boostKick = Math.max(boostKick, 0.45); const q = [0, 4, 7][n - 1] || 0; beep(392 * 2 ** (q / 12), 588 * 2 ** (q / 12), 0.18, 0.07, 'triangle'); soffio(0.12, 0.5, 500, 1700); buzz([14, 14, 20]); segna(tutte ? 'macine' : 'macina', tutte ? 250 : 80); if (tutte) { cheerT = 2.2; st.boost = Math.max(st.boost, 0.9); } } };
const GROTTA_BLU = { // the cave of the glow-worms: its night, its echo, the drops, the cockatiels that wake up one after the other
  luce: k => { setBuio(k); applyTimeK(dayK); dayKShown = dayK; }, eco: k => { if (eng && eng.ecoW) eng.ecoW.gain.setTargetAtTime(0.42 * k, AC.currentTime, 0.25); }, pronta: g => scopri(Math.floor(1692 / 160), g),
  goccia: k => { if (suona(['goccia1', 'goccia2', 'goccia3'], 0.8 * k, 0.85 + 0.35 * Math.random(), Math.random() - 0.5)) return; const q = 900 + 900 * Math.random(); beep(q, q * 1.7, 0.07, 0.045 * k, 'sine'); },
  sveglia: (j, tutte) => { const q = [0, 2, 4, 7, 9, 12, 14, 16, 19][j % 9]; CALONA.fischio([[1150 * 2 ** (q / 24), 1500 * 2 ** (q / 24), 0.10], [1500 * 2 ** (q / 24), 1320 * 2 ** (q / 24), 0.12]], 0.55); soffio(0.10, 0.22, 900, 300); buzz(8); segna(tutte ? 'stormo' : 'sveglia', tutte ? 300 : 40); spighe(1); if (tutte) cheerT = 2.4; } };
const MEGALITI = { // the standing stones of the Faro: dry knocks that get lower as they grow, then a melody of large stones, the creak and the thud of the greatest
  pronta: g => scopri(Math.floor(1850 / 160), g), sole: () => sunDir, domino: () => { segna('domino', 150); cheerT = Math.max(cheerT, 1.6); },
  tocco: (a, k) => { if (suona('pietra', (0.28 + 0.45 * a) * k, 1.75 - 0.95 * a)) return; const f = 1650 * Math.pow(0.115, a); beep(f, f * 0.72, 0.05 + 0.09 * a, (0.05 + 0.08 * a) * k, 'triangle'); if (a > 0.35) { beep(110, 55, 0.16, 0.10 * a * k, 'sine'); soffio(0.07 * a * k, 0.14, 900, 200); } },
  batte: (j, k) => { if (suona('litofono', 0.72 * k, intona([0, 1, 2, 3, 2, 3, 4, 5, 4, 3, 5, 6, 5, 6, 7, 8][j % 16], 55) / 440)) { suona('pietra', 0.55 * k, 0.72 + 0.02 * (j % 8)); suona('tonfo', 0.42 * k, 0.85); soffio(0.11 * k, 0.20, 700, 140); buzz(6); return; } const f = 196 * Math.pow(2, [0, 4, 7, 12, 7, 9, 12, 16, 14, 12, 16, 19, 16, 19, 21, 24][j % 16] / 12); beep(f, f * 0.995, 0.34, 0.10 * k, 'sine'); beep(f * 3.93, f * 3.9, 0.07, 0.035 * k, 'sine'); beep(96, 42, 0.26, 0.15 * k, 'sine'); soffio(0.11 * k, 0.20, 700, 140); buzz(6); },
  trema: k => { for (let i = 0; i < 5; i++) setTimeout(() => { beep(70 + 9 * i, 52, 0.10, 0.10 * k, 'sawtooth'); soffio(0.05 * k, 0.10, 420, 200); }, i * 95); [0, 210, 420].forEach((t, i) => setTimeout(() => CALONA.fischio([[1500 + 160 * i, 1980 + 160 * i, 0.13]], 0.42), t)); }, cade: k => soffio(0.24 * k, 0.75, 260, 1300),
  tonfo: k => { beep(78, 30, 0.75, 0.26 * k, 'sine'); beep(140, 44, 0.30, 0.16 * k, 'triangle'); soffio(0.34 * k, 0.55, 900, 90); setTimeout(() => { beep(62, 34, 0.35, 0.13 * k, 'sine'); soffio(0.12 * k, 0.9, 500, 120); }, 170); buzz([45, 30, 20]); cheerT = Math.max(cheerT, 1.8); setTimeout(() => CALONA.fischio([[1240, 1660, 0.16], [1660, 2080, 0.28]], 0.5), 480); } };
const STAZIONE = { // the underground of the City: its three notes, the gates, the steps, the train that leaves and then flies
  pronta: g => scopri(Math.floor(392 / 160), g), scelta: k => { if (k > 0.05) [880, 1175].forEach((f, i) => setTimeout(() => beep(f, f, 0.07, 0.05 * k, 'square'), i * 90)); },
  varco: ok => { if (ok) { [1319, 1760].forEach((f, i) => setTimeout(() => beep(f, f, 0.09, 0.09, 'sine'), i * 85)); segna('biglietto', 100); st.boost = Math.max(st.boost, 0.55); boostKick = 0.6; cheerT = Math.max(cheerT, 0.9); buzz(14); } else { [0, 170].forEach(t => setTimeout(() => beep(165, 150, 0.13, 0.13, 'sawtooth'), t)); beep(300, 90, 0.16, 0.16, 'triangle'); st.v *= 0.74; st.shake = Math.max(st.shake || 0, 0.12); buzz([25, 30, 25]); setTimeout(() => CALONA.fischio([[2100, 2300, 0.12], [2300, 2050, 0.26]], 0.5), 260); } },
  corsia: su => { if (!su) suona('tonfo', 0.3, 1.2) || beep(240, 170, 0.18, 0.07, 'sawtooth'); else barra(2, 0.28) || beep(420, 640, 0.14, 0.05, 'triangle'); }, gradino: su => beep(su ? 1500 : 900, su ? 1100 : 600, 0.018, 0.022, 'square'),
  annuncio: k => { [784, 988, 1175].forEach((f, i) => setTimeout(() => { beep(f, f, 0.42, 0.085 * k, 'sine'); beep(f * 2, f * 2, 0.30, 0.022 * k, 'sine'); }, i * 260)); }, parte: k => { soffio(0.24 * k, 0.5, 3200, 900); if (durata('metro', 6, 0.85 * k, { da: 0.5, a: 1.2 })) return; setTimeout(() => { beep(120, 210, 1.0, 0.05 * k, 'sawtooth'); beep(240, 420, 1.0, 0.03 * k, 'triangle'); }, 380); setTimeout(() => { beep(210, 520, 1.9, 0.05 * k, 'sawtooth'); beep(420, 1040, 1.9, 0.028 * k, 'triangle'); soffio(0.20 * k, 2.6, 300, 1500); }, 1380); },
  decolla: () => { soffio(0.30, 1.1, 260, 1600); [523, 659, 784, 1047, 1319].forEach((f, i) => setTimeout(() => { beep(f, f, 0.20, 0.055, 'triangle'); beep(f * 2, f * 2, 0.16, 0.02, 'sine'); }, 120 + i * 95)); setTimeout(() => CALONA.fischio([[1240, 1660, 0.20], [1660, 1980, 0.30]], 0.5), 620); cheerT = Math.max(cheerT, 1.6); }, ala: k => { if (suona('ala_grande', 0.55 * k, 1.12 + 0.12 * Math.random())) return; soffio(0.13 * k, 0.26, 560, 140); beep(82, 50, 0.18, 0.05 * k, 'sine'); },
  vola: (k, i) => { if (k < 0.05) return; soffio(0.07 * k, 0.22, 1500, 3200); if (suona(i % 2 ? 'cip3' : 'cip1', 0.24 * k, 1.04 + 0.06 * (i % 5))) return; const f = 2300 + (i % 5) * 180; beep(f, f * 1.25, 0.07, 0.035 * k, 'sine'); setTimeout(() => beep(f * 1.15, f * 0.92, 0.09, 0.03 * k, 'sine'), 95); }, lancia: () => { st.air = st.crest = false; launch({ tipo: 'metro', salto: 1 }); } };
const CASTELLO = { // the sandcastle of the Island: sticks that knock, marbles that click, the bucket that comes off, the spade that springs
  pronta: g => scopri(Math.floor(2594 / 160), g), stecco: k => { const f = [196, 220, 247, 262, 294, 330][k]; if (!suona('legno', 0.62, f / 212)) { beep(f, f * 0.82, 0.07, 0.10, 'square'); beep(f * 3.1, f * 2.2, 0.04, 0.04, 'triangle'); } buzz(8); },
  biglia: (k, mia) => { const f = 2300 + 500 * Math.random(); if (!suona('biglia', 0.62 * k, 0.88 + 0.24 * Math.random())) { beep(f, f * 0.96, 0.05, 0.075 * k, 'sine'); beep(f * 2.35, f * 2.2, 0.035, 0.045 * k, 'sine'); setTimeout(() => beep(f * 0.8, f * 0.78, 0.04, 0.03 * k, 'sine'), 55); } if (mia) { segna('biglia', 80); st.boost = Math.max(st.boost, 0.3); buzz(14); cheerT = Math.max(cheerT, 0.8); } },
  tutte: () => { segna('biglie', 300); spighe(3); cheerT = 2.2; [1047, 1319, 1568, 2093].forEach((f, i) => setTimeout(() => beep(f, f, 0.12, 0.05, 'triangle'), 120 + i * 80)); },
  secchio: k => { if (k < 0.05) return; beep(210, 70, 0.22, 0.12 * k, 'sine'); setTimeout(() => { beep(70, 300, 0.16, 0.16 * k, 'sine'); soffio(0.18 * k, 0.5, 500, 2600); }, 330); },
  boing: (mio, k) => { k = mio ? 1 : 0.35 * k; if (k < 0.04) return; if (!suona('boing', 0.62 * k, 0.92 + 0.14 * Math.random())) { beep(95, 48, 0.16, 0.18 * k, 'sine'); for (let i = 0; i < 5; i++) setTimeout(() => beep(300 + (i & 1 ? 130 : 0), 420 - i * 30, 0.07, 0.075 * k * (1 - i * 0.16), 'triangle'), 30 + i * 62); } if (mio) st.shake = Math.max(st.shake || 0, 0.12); },
  pigola: (i, k = 1) => STAPPO.pigola(i, k * 1.3), lancia: () => { st.air = st.crest = false; launch({ tipo: 'castello', salto: 1 }); } };
const COCCHI = { rompi: (p, k) => { if (!suona('schianto', 0.62 * k, 1.12)) { beep(210, 70, 0.14, 0.13 * k, 'square'); beep(900, 380, 0.09, 0.05 * k, 'triangle'); } soffio(0.16 * k, 0.32, 2600, 900); scoppio(p, isMobile ? 12 : 20, [0xffffff, 0xf4f8ff, 0xfffaf0, 0x7a4a24], 11, 0.6, 0.7); },
  spacca: p => { COCCHI.rompi(p, 1); segna('spaccacocco', 100); spighe(2); buzz(25); st.shake = Math.max(st.shake || 0, 0.14); cheerT = 1; },
  botta: p => { colpito('Che coccata!', 0.6, 0.5); COCCHI.rompi(p, 1); bagnaSchermo(0.4); buzz(50); },
  rivale: (b, p) => { b.hit = 1.2; b.stun = 1.2; b.slow = 2; scoppio(p, 12, [0xffffff, 0xf4f8ff, 0x7a4a24], 9, 0.55, 0.7); beep(210, 70, 0.12, 0.05, 'square'); },
  sfiora: () => { segna('sfiorata', 60); soffio(0.14, 0.25, 900, 2400); }, tonfo: k => { if (k > 0.1) { if (suona('cocco', 0.56 * k, 0.9 + 0.22 * Math.random())) return; beep(120, 58, 0.10, 0.11 * k, 'sine'); soffio(0.05 * k, 0.10, 500, 200); } },
  sotto: tutti => { segna('granchio', 100); for (let i = 0; i < 5; i++) setTimeout(() => beep(1500 + 300 * (i % 2), 900, 0.035, 0.05, 'square'), i * 70); if (tutti) { segna('schivacocchi', 250); cheerT = 2; } } };
// the cars on the avenue (traffico.js)
const TRAFFICO = { sfiora: (n, taxi, e) => { segna('sfiorata', 40 + 10 * Math.min(6, n)); soffio(0.13, 0.28, 2600, 500); if ((taxi || n % 3 === 0) && !suona('clacson', 0.5)) { beep(415, 415, 0.10, 0.045, 'square'); beep(523, 523, 0.10, 0.045, 'square'); setTimeout(() => { beep(415, 415, 0.20, 0.045, 'square'); beep(523, 523, 0.20, 0.045, 'square'); }, 140); } st.boost = Math.max(st.boost, 0.22); if (n === 6) { segna('trafficopieno', 250); spighe(3); cheerT = 1.4; } },
  urta: (dietro, taxi) => { if (suona('paraurti', 0.7, 0.72)) { suona('ferro', 0.3, 0.9); suona('clacson', 0.38, taxi ? 1.06 : 0.94, 0, 0.16); } else beep(150, 60, 0.18, 0.13, 'square'); if (!sonoro('clacson')) setTimeout(() => { beep(349, 349, 0.42, 0.05, 'square'); beep(440, 440, 0.42, 0.05, 'square'); }, 90); st.shake = Math.max(st.shake || 0, dietro ? 0.35 : 0.18); if (dietro) { st.boost = 0; squawk(true); } buzz(dietro ? 45 : 20); }, lancia: () => { segna('bump', 80); beep(220, 90, 0.25, 0.12, 'square'); st.shake = 0.3; cheerT = 1.4; } };
// the wheel of the city and its bubbles (ruota.js)
const BOLLA = { entra: () => { if (st.drift) sospendi(); beep(170, 720, 0.34, 0.10, 'sine'); setTimeout(() => beep(720, 1080, 0.16, 0.05, 'sine'), 200); soffio(0.10, 0.5, 900, 3200); buzz(20); cheerT = 1.8; segna('sapone', 150); }, rimbalza: k => { suona('blop', 0.24 + 0.3 * k, 0.72) || beep(260, 118, 0.20, 0.05 + 0.06 * k, 'sine'); buzz(10); }, plop: () => { beep(620, 1350, 0.07, 0.035, 'sine'); segna('bollicina', 15); },
  scoppia: n => { soffio(0.22, 0.09, 6500, 1200); suona('blop', 0.6, 1.7) || beep(1500, 420, 0.07, 0.07, 'triangle'); buzz(25); if (n >= 7) { segna('bollapiena', 300); spighe(3); } st.boost = Math.max(st.boost, 0.8); boostKick = 1; cheerT = 1.4; } };
// the cableway of the lighthouse (fune.js)
const TELE = { aggancia: () => { if (st.drift) sospendi(); if (suona('ferro', 0.45, 1.2)) suona('catena', 0.5, 1, 0, 0.12); else { beep(150, 70, 0.16, 0.16, 'square'); beep(1300, 620, 0.09, 0.05, 'square'); setTimeout(() => beep(900, 480, 0.08, 0.04, 'square'), 90); } buzz(30); cheerT = 1.6; }, scorre: k => { funeT = T; funeK = k; if (!sonoro('fune')) beep(330 * k, 250 * k, 0.03, 0.012, 'square'); }, vento: () => soffio(0.05, 0.9, 700, 1500), pecora: () => belato(0.28, 330),
  dondolo: n => { segna('dondolo', 50 + 15 * Math.min(4, n)); beep(380 + 50 * Math.min(6, n), 700 + 70 * Math.min(6, n), 0.24, 0.035, 'sine'); }, presa: (P, n) => { for (const p of P) collectMillet(p); barra(n + 2, 0.34) || beep(640 + 70 * n, 980 + 90 * n, 0.12, 0.05, 'triangle'); buzz(12); },
  sgancia: n => { suona('ferro', 0.42, 1.35) || beep(420, 160, 0.14, 0.12, 'square'); segna('teleferica', 250); if (n >= 6) { segna('pulcinella', 300); spighe(5); } st.boost = Math.max(st.boost, 0.9); boostKick = 1; cheerT = 1.6; } };
const BALENA = {
  sopra: (p, q, centro) => { beep(120, 48, 0.32, 0.15, 'sine'); soffio(0.10, 0.5, 1200, 240); buzz(16); st.shake = Math.max(st.shake || 0, 0.08); if (q.bene === 1 || q.bene === 4) versoBalena(0.8, q.bene * 0.05); if (st.tricked) { st.boost = Math.max(st.boost, 0.6); boostKick = 0.5; }
    for (let k = 0; k < 10; k++) { const a = k / 10 * 6.28; emit(carW.clone().add(tv.set(0, 0.1, 0)), new THREE.Vector3(Math.cos(a) * 4, 1.6 + Math.random() * 1.5, Math.sin(a) * 4).addScaledVector(fwd, st.v * 0.5), 0xffffff, 0.7, 0.6, false, 9); }
    if (centro) segna('centro', 100); if (q.bene === q.z.file.length) { segna('balena', 300); spighe(5); } },
  sotto: () => { soffio(0.34, 0.9, 3600, 300); buzz(45); st.v *= 0.82; st.boost = 0; st.shake = Math.max(st.shake || 0, 0.2); bagnaSchermo(0.7); for (let k = 0; k < 24; k++) emit(carW.clone().setY(0.2), new THREE.Vector3((Math.random() - .5) * 9, 5 + Math.random() * 7, (Math.random() - .5) * 9).addScaledVector(fwd, st.v * 0.5), 0xffffff, 1.0, 0.9, false, 12); },
  soffia: p => { const d = Math.hypot(p.x - carW.x, p.z - carW.z); if (d < 90 && !suona('sbuffo', 0.85 * (1 - d / 100), 0.5)) soffio(0.13 * (1 - d / 100), 0.9, 5200, 900); }, tonfo: k => { suona('tuffo', 0.95 * k, 0.62) || soffio(0.26 * k, 1.3, 2600, 160); beep(70, 34, 0.6, 0.14 * k, 'sine'); buzz(25 * k); }, canto: () => versoBalena(1.1, 0.15) };
// the water lilies of the coast: a round note as on a wooden xylophone, the leaf that slaps the water, a few drops
const NINFEA = {
  sopra: (p, q, centro) => { const f = [523, 659, 784, 988, 1175][Math.min(4, q.bene - 1)]; beep(f, f, 0.22, 0.075, 'sine'); beep(f * 3.93, f * 3.9, 0.07, 0.02, 'sine'); beep(140, 70, 0.16, 0.10, 'sine'); soffio(0.09, 0.35, 2600, 700); buzz(12); if (st.tricked) { st.boost = Math.max(st.boost, 0.5); boostKick = 0.5; }
    for (let k = 0; k < 10; k++) { const a = k / 10 * 6.28, c = Math.cos(a), s = Math.sin(a); emit(carW.clone().add(tv.set(c * 4.4, -0.2, s * 4.4)), new THREE.Vector3(c * 3.2, 2.2 + Math.random() * 1.8, s * 3.2), 0xe8fbff, 0.45, 0.6, false, 11); }
    if (centro) { segna('centro', 100); setTimeout(() => beep(f * 1.5, f * 1.5, 0.3, 0.04, 'sine'), 90); if (p.oro) spighe(3); } if (q.bene === q.z.file.length) { segna('ninfea', 300); spighe(5); } },
  sotto: () => { ninfeeTuffo(carW.x, carW.z); suona('tuffo', 0.8) || soffio(0.30, 0.8, 3400, 300); buzz(40); st.v *= 0.84; st.boost = 0; st.shake = Math.max(st.shake || 0, 0.15); bagnaSchermo(0.6); for (let k = 0; k < 20; k++) emit(carW.clone().add(tv.set(0, 0.8, 0)), new THREE.Vector3((Math.random() - .5) * 8, 4 + Math.random() * 6, (Math.random() - .5) * 8).addScaledVector(fwd, st.v * 0.5), 0xf0fcff, 0.8, 0.8, false, 12); } };
// the platforms of light over the broken viaduct of the city (droni.js): every landing is a note of the same chord, the net throws back whoever falls
const DRONI = {
  sopra: (p, q, centro) => { const f = intona(Math.min(6, q.bene - 1), 57); for (const [k, v, d] of [[1, 0.05, 0], [2, 0.035, 0], [3, 0.018, 70], [4, 0.014, 140]]) setTimeout(() => beep(f * k, f * k, 0.20, v, k > 1 ? 'triangle' : 'sawtooth'), d); beep(110, 55, 0.15, 0.10, 'sine'); buzz(12); st.v = Math.max(st.v, 35); if (st.tricked) { st.boost = Math.max(st.boost, 0.7); boostKick = 0.6; }
    if (centro) { segna('centro', 100); if (p.oro) spighe(3); } if (q.bene === q.z.file.length) { segna('droni', 300); spighe(5); } },
  sotto: () => { reteColpo(st.s, st.u); beep(130, 60, 0.35, 0.12, 'sine'); beep(420, 190, 0.28, 0.05, 'triangle'); buzz(40); st.v *= 0.84; st.boost = 0; st.shake = Math.max(st.shake || 0, 0.18); } };
// the jellies of the country of sweets: they wobble with a note of the song, whoever misses them lands in the strawberry syrup
const GELO = {
  sopra: (p, q, centro) => { const f = [523, 587, 659, 784, 880, 1047][Math.min(5, q.bene - 1)]; beep(f, f, 0.24, 0.06, 'triangle'); suona('gelatina', 0.95, 0.86 + 0.06 * q.bene) || beep(140, 70, 0.16, 0.10, 'sine'); buzz(12); st.v = Math.max(st.v, 33); if (st.tricked) { st.boost = Math.max(st.boost, 0.6); boostKick = 0.5; }
    for (let k = 0; k < 9; k++) { const a = k / 9 * 6.28, c = Math.cos(a), s = Math.sin(a); emit(carW.clone().add(tv.set(c * 3, 0, s * 3)), new THREE.Vector3(c * 3.4, 2.4 + Math.random() * 1.6, s * 3.4), [0xff8fa6, 0xffd98a, 0xb8f0c8][k % 3], 0.42, 0.6, false, 11); }
    if (centro) { segna('centro', 100); if (p.oro) spighe(3); } if (q.bene === q.z.file.length) { segna('gelatina', 300); spighe(5); } },
  sotto: () => { suona('tuffo', 0.75, 0.78) || soffio(0.30, 0.8, 2400, 260); buzz(40); st.v *= 0.84; st.boost = 0; st.shake = Math.max(st.shake || 0, 0.15); for (let k = 0; k < 18; k++) emit(carW.clone().add(tv.set(0, 0.8, 0)), new THREE.Vector3((Math.random() - .5) * 7, 4 + Math.random() * 5, (Math.random() - .5) * 7).addScaledVector(fwd, st.v * 0.5), 0xe8394e, 0.8, 0.8, false, 14); } };
// bouncing over a ravine
const BALZO = {
  via: () => { beep(300, 700, 0.22, 0.06, 'triangle'); cheerT = 1.2; },
  sopra: (p, q, centro) => { if (q.z.tipo === 'ghiaccio') return NEVE.lastra(p, q, centro); if (q.z.tipo === 'nuvole') return NUBE.sopra(p, q, centro); if (q.z.tipo === 'balene') return BALENA.sopra(p, q, centro); if (q.z.tipo === 'ninfee') return NINFEA.sopra(p, q, centro); if (q.z.tipo === 'droni') return DRONI.sopra(p, q, centro); if (q.z.tipo === 'gelatina') return GELO.sopra(p, q, centro); const f = [262, 330, 392, 440, 523, 587, 659, 784][Math.min(7, q.bene - 1)]; suona('litofono', 0.66, intona(Math.min(8, q.bene - 1), 57) / 440) || beep(f, f * 1.5, 0.16, 0.07, 'triangle'); beep(95, 45, 0.16, 0.09, 'sine'); suona('schianto', 0.75, 0.85 + 0.05 * q.bene, 0, 0.07); buzz(12); st.v = Math.max(st.v, 35); if (st.tricked) { st.boost = Math.max(st.boost, 0.7); boostKick = 0.6; } st.shake = Math.max(st.shake || 0, 0.10); for (let k = 0; k < 9; k++) { const a = k / 9 * 6.28; emit(carW.clone().add(tv.set(0, 0.2, 0)), new THREE.Vector3(Math.cos(a) * 5, 1.2, Math.sin(a) * 5), [0xff7a1f, 0xffc04a, 0x4a3a3c][k % 3], 0.6, 0.55, true, 7); } },
  sotto: z => { if (z.tipo === 'ghiaccio') return NEVE.crepaccio(); if (z.tipo === 'balene') return BALENA.sotto(); if (z.tipo === 'ninfee') return NINFEA.sotto(); if (z.tipo === 'droni') return DRONI.sotto(); if (z.tipo === 'gelatina') return GELO.sotto(); if (z.tipo === 'nuvole') NUBE.sotto(); const nu = z.tipo === 'nuvole'; buzz(nu ? 20 : 60); st.v *= nu ? 0.85 : 0.72; st.boost = 0; st.shake = Math.max(st.shake || 0, nu ? 0.15 : 0.4); if (nu) beep(420, 180, 0.3, 0.07, 'sine'); else { beep(160, 50, 0.45, 0.14, 'sawtooth'); flash('Scotta!', '#ff7a2a'); LAVA.fuoco(); } if (!nu) for (let k = 0; k < 14; k++) emit(carW.clone(), new THREE.Vector3((Math.random() - .5) * 9, 5 + Math.random() * 7, (Math.random() - .5) * 9), [0xff5a14, 0xffa62e, 0xffe08a][k % 3], 0.7, 0.9, true, 12); },
  fine: q => { const pulito = q.male === 0; st.tricked = pulito; land(); } };
// the crocodiles and the waterfall of the island (giungla.js)
const GIUNGLA = {
  // on the back of a crocodile: a big bounce, points, three ears of millet
  salta: () => { if (phase !== 'race') return; st.hopV = 13.5; st.air = true; st.tricked = false; st.boost = Math.max(st.boost, 0.6); boostKick = Math.max(boostKick, 0.5); st.v = Math.max(st.v, 36); buzz(18); beep(150, 420, 0.30, 0.12, 'sine'); beep(300, 900, 0.22, 0.05, 'triangle'); segna('cocco', 200); spighe(3); cheerT = 1; },
  // the dart: 0 out of the water, 1 the jaws, 2 back in
  scatto: (k, v = 1) => { if (phase !== 'race' && phase !== 'finish') return; if (k === 1) { if (!suona('legno', 0.75 * v, 1.5)) { beep(780, 240, 0.045, 0.13 * v, 'square'); beep(140, 70, 0.10, 0.12 * v, 'triangle'); } buzz(10); } else suona(k ? 'tuffo' : 'spruzzo', k ? 0.55 : 0.6, 0.85) || soffio(k ? 0.24 : 0.16, k ? 0.7 : 0.45, 3800, 420); },
  schizzo: (x, y, z, k) => { for (let i = 0; i < 12 * k; i++) { const a = Math.random() * 6.28, q = 1 + Math.random() * 3; emit(new THREE.Vector3(x + Math.cos(a) * q * 0.5, y, z + Math.sin(a) * q * 0.5), new THREE.Vector3(Math.cos(a) * q, (4 + Math.random() * 5) * Math.sqrt(k), Math.sin(a) * q), 0xffffff, 0.8 + Math.random() * 0.5, 0.75, false, 12); } if (Math.hypot(x - carW.x, z - carW.z) < 24) bagnaSchermo(0.10); },
  suono: k => { if (anello('cascata', 0.95 * k) || sonoro('cascata')) { if (eng?.cg) eng.cg.gain.value = 0; return; } if (eng?.cg) eng.cg.gain.value += (k * 0.34 - eng.cg.gain.value) * 0.08; },
  tocca: () => { if (phase !== 'race') return; bagnaSchermo(0.35); st.hopV = 8.5; st.air = true; st.tricked = false; st.v *= 0.84; st.shake = 0.25; buzz(50); beep(190, 70, 0.35, 0.13, 'sawtooth'); setTimeout(() => { beep(900, 300, 0.05, 0.12, 'square'); buzz(15); }, 160); setTimeout(() => beep(820, 260, 0.05, 0.10, 'square'), 330); for (let k = 0; k < 14; k++) emit(carW.clone().setY(0.3), new THREE.Vector3((Math.random() - .5) * 7, 4 + Math.random() * 5, (Math.random() - .5) * 7), 0xffffff, 0.8, 0.7, false, 11); },
  tuffo: () => { if (AEREI()) return; suona('attraverso', 0.9) || soffio(0.5, 1.1, 5200, 500); buzz(35); st.shake = Math.max(st.shake || 0, 0.12); for (let k = 0; k < 22; k++) emit(carW.clone().add(tv.set((Math.random() - .5) * 3, 1.5 + Math.random(), (Math.random() - .5) * 3)), new THREE.Vector3((Math.random() - .5) * 9, 2 + Math.random() * 4, (Math.random() - .5) * 9).addScaledVector(fwd, st.v * 0.8), 0xffffff, 0.7, 0.8, false, 12); } };
// the bubbles of lava one bounces on, and the boulders one breaks (colate.js)
const COLATE = {
  parte: prima => { if (prima) flash('Rimbalza sulle bolle!', '#ffb24a', 1500); suona('tuono_lontano', 0.5, 1.15) || beep(60, 38, 1.0, 0.10, 'sawtooth'); suona('sbuffo', 0.6, 0.65) || soffio(0.18, 1.2, 300, 1800); },
  cade: (o, d) => { const k = clamp(1 - d / 150, 0, 1); beep(165 - o.i * 9, 58, 0.24, 0.11 * k, 'sine'); soffio(0.10 * k, 0.4, 900, 240); },
  // a low note that goes up, one step higher at every bubble: like jelly
  bolla: (h, v, n, ultimo, tutte) => { st.gs = st.s; st.air = true; st.flare = 0; st.rampY = 0; st.hopY = Math.max(h, Math.min(st.hopY, 1.6)); st.hopV = v; st.crest = !ultimo; st.v = Math.max(st.v, 36); if (st.tricked) { st.boost = Math.max(st.boost, 0.7); boostKick = 0.6; } st.tricked = false; buzz(18); st.shake = Math.max(st.shake || 0, 0.06);
    if (suona('blop', 0.72, 0.56 + 0.05 * n)) { suona('slancio', 0.34, 0.92); suona('litofono', 0.44, intona(n, 57) / 440, 0, 0.05); } else { beep(84 + n * 9, 210 + n * 26, 0.17, 0.17, 'sine'); beep(250 + n * 55, 500 + n * 95, 0.20, 0.055, 'triangle'); } soffio(0.12, 0.35, 2600, 500);
    for (let k = 0; k < 12; k++) { const a = k / 12 * 6.28; emit(carW.clone().add(tv.set(Math.cos(a) * 1.6, 0.2, Math.sin(a) * 1.6)), new THREE.Vector3(Math.cos(a) * 5.5, 4 + Math.random() * 4, Math.sin(a) * 5.5).addScaledVector(fwd, st.v * 0.55), [0xff5a14, 0xffa62e, 0xffe08a][k % 3], 0.55, 0.7, true, 13); }
    segna('bolla', 60 + 40 * n); if (ultimo) { st.boost = Math.max(st.boost, 0.7); boostKick = 0.7; cheerT = 1.4; } if (tutte) { segna('colata', 300); meta.ev('colata'); [523, 659, 784, 1047].forEach((f, i) => setTimeout(() => beep(f, f, 0.16, 0.04, 'triangle'), 60 + i * 80)); } },
  fischia: () => { if (!AC || !sfxOn) return; const t = AC.currentTime + 0.02; wNote(1500, 230, t, 1.8, 0.030); soffio(0.05, 1.7, 3600, 420); },
  schianta: (p, q, d) => { const k = clamp(1 - d / 170, 0, 1); suona('schianto', 0.8 * k, 0.68); beep(88, 34, 0.55, 0.17 * k, 'sine'); if (d < 90) { st.shake = Math.max(st.shake || 0, 0.18 * k); buzz(20); } for (let i = 0; i < 11; i++) { const a = i / 11 * 6.28; emit(tv.set(q.x + Math.cos(a) * 1.8, q.y - 0.6, q.z + Math.sin(a) * 1.8).clone(), new THREE.Vector3(Math.cos(a) * 7, 1.6 + Math.random() * 1.8, Math.sin(a) * 7), i % 4 ? 0x8d7c70 : 0xff8a2a, i % 4 ? 1.5 : 0.6, 0.9, i % 4 === 0, 2.5); } },
  masso: (p, n, oro, q) => { suona('schianto', 1, 1.1) || beep(210, 60, 0.25, 0.14, 'square'); suona('pietra', 0.8, 0.8); beep(130, 44, 0.32, 0.18, 'sine'); (oro ? [1047, 1319, 1568, 2093, 2637] : [1319, 1760]).forEach((f, i) => setTimeout(() => beep(f, f, 0.22, 0.032, 'triangle'), 40 + i * 70)); st.boost = Math.max(st.boost, oro ? 1.5 : 0.85); boostKick = 1; st.v = Math.max(st.v, 41); st.shake = Math.max(st.shake || 0, 0.2); buzz(35); cheerT = 1.1; segna(oro ? 'ambra' : 'masso', oro ? 400 : 120); meta.ev('masso');
    for (let i = 0; i < 12; i++) emit(q.clone(), new THREE.Vector3((Math.random() - .5) * 11, 3 + Math.random() * 7, (Math.random() - .5) * 11).addScaledVector(fwd, st.v * 0.7), i % 3 ? 0xffb347 : 0xfff0c0, 0.55, 0.8, true, 10, i % 3 === 0); },
  altri: (p, b, d) => { if (Math.abs(d) < 130) suona('schianto', 0.5 * (1 - Math.abs(d) / 130), 1.2); b.v = Math.max(b.v, 43); } };
// the river of lava: the raft that comes up under the wheels, the falls, the stacks, the vein that runs faster (fiume.js)
const FIU = { g: 1, // (how much the wheels still turn: on the raft they stand still)
  nasce: () => { suona('zattera_su', 0.9, 0.95 + 0.1 * Math.random()) || beep(70, 150, 0.5, 0.14, 'sine'); buzz(25); },
  posa: k => { suona('zattera_tuffo', 0.8 * k, 1.12) || beep(120, 44, 0.35, 0.16 * k, 'sine'); buzz(25); if (!FIU.c) { FIU.c = true; segna('zattera', 100); cheerT = 1.2; const n = +localStorage.getItem('pulli_fiume') || 0; if (n < 2) { localStorage.setItem('pulli_fiume', n + 1); flash('Lava chiara = più veloce!', '#ffc25a', 2000); } } },
  tuffo: k => { suona('zattera_tuffo', 0.9 * k, 0.92) || beep(100, 38, 0.4, 0.15 * k, 'sine'); buzz(18); },
  cade: (i, v) => { st.gs = st.s; st.air = true; st.flare = 0; st.tricked = false; st.hopY = st.rampY; st.rampY = 0; st.hopV = v; st.crest = false; st.v = Math.max(st.v, 42); cheerT = 1.4; soffio(0.22, 1.0, 500, 2600); buzz(25); segna('rapida', 80 + 40 * i); acroAiuto(); },
  vena: n => { const f = intona(Math.min(n, 12) + 2, 60); suona('litofono', 0.55, f / 440) || beep(f, f, 0.5, 0.05, 'sine'); segna('corrente', 20 + 10 * Math.min(n, 8)); if (n === 1) buzz(12); },
  urto: (v, n) => { suona('zattera_urto', 1, 0.94 + 0.12 * Math.random()) || beep(160, 50, 0.3, 0.18, 'sine'); st.uv += v * 6; if (!invincibile()) st.v *= 0.84; st.shake = Math.max(st.shake || 0, 0.12); buzz(45); },
  sfiora: () => { soffio(0.18, 0.35, 900, 3200); segna('sfiorata', 60); },
  striscia: dt => { if (Math.random() < dt * 9) { suona('zattera_urto', 0.18, 1.5 + 0.4 * Math.random()); emit(carW.clone().add(tv.set(Math.sign(st.u) * 2.6 * Math.cos(st.h), 0.1, -Math.sign(st.u) * 2.6 * Math.sin(st.h))), new THREE.Vector3((Math.random() - .5) * 3, 3, (Math.random() - .5) * 3).addScaledVector(fwd, st.v * 0.6), 0xffb347, 0.3, 0.5, true, 9); } },
  sfascia: (i, K, d) => { const k = clamp(1 - d / 130, 0, 1); suona('zattera_rompe', (i ? 0.4 : 1) * k, i ? 1.15 : 1) || beep(95, 34, 0.6, 0.2 * k, 'sine'); if (!i) buzz(50); },
  fine: (q, intera) => { segna('approdo', 120); if (q > 0.68) segna('surflava', 300); if (intera) { segna('intera', 150); meta.ev('zattera'); } } };
// the flight from the crest over the emerald lake (smeraldo.js)
const verdeOn = () => THEME === 'vulcano' && !GIRO, SMER = {
  vola: () => { const n = +localStorage.getItem('pulli_smeraldo') || 0; if (n < 2) { localStorage.setItem('pulli_smeraldo', n + 1); setTimeout(() => phase === 'race' && st.glide && flash("Dito in su: a pelo d'acqua!", '#8ff5dc', 1900), 1000); } },
  arco: () => { segna('arcobaleno', 200); meta.ev('arcobaleno'); suona('arcobaleno', 0.8) || [0, 2, 4, 6, 8, 10].forEach((i, k) => barra(i, 0.3, k * 0.06)); bagnaSchermo(0.30); cheerT = 1.6; buzz(18); },
  pelo: k => { if (k > 0.02) anello('pelo_acqua', 0.75 * k, { rate: 0.85 + 0.3 * clamp(st.v / 50, 0, 1) }) || Math.random() < 0.12 * k && soffio(0.05 * k, 0.2, 2200, 1400); },
  tocca: () => { suona('spruzzo', 0.62, 0.92 + 0.14 * Math.random()) || soffio(0.16, 0.5, 2600, 700); buzz(16); cheerT = Math.max(cheerT, 1); },
  conta: n => { segna('apelo', 20 + 10 * Math.min(n, 8)); barra(Math.min(n, 12) + 1, 0.34); if (n === 4) bagnaSchermo(0.16); } };
const LAVA = { // what burns, and the notes of the basalt (lava.js, basalto.js)
  grotta: k => { setGrotta(k); applyTimeK(dayK); dayKShown = dayK; if (eng && eng.ecoW) eng.ecoW.gain.setTargetAtTime(0.34 * k, AC.currentTime, 0.25); }, // in and out of the cave of basalt
  // one second of flames, then a puff of smoke
  fuoco: () => { fiammata(car, 1, 1.1); soffio(0.25, 0.9, 5200, 1400); beep(700, 240, 0.3, 0.07, 'sawtooth'); buzz(30); setTimeout(() => { if (THEME === 'vulcano') fumo(4, [0x9a948c], 2, 1.6); }, 1000); },
  // a pipe of the great organ of basalt, one higher than the other; the crust that cracks under the wheels
  canna: i => { if (suona('canna', 0.66, intona(i, 50) / 440)) { if (i === 7) segna('organo', 100); return; } const f = [146.8, 185, 220, 293.7, 370, 440, 587.3, 740][i]; for (const [k, v] of [[1, 0.075], [2, 0.040], [3, 0.018], [4, 0.014], [0.5, 0.05]]) beep(f * k, f * k, 1.5, v, 'sine'); beep(f * 1.004, f * 0.998, 1.3, 0.02, 'triangle'); if (i === 7) segna('organo', 100); },
  crepa: () => { if (suona(['crepa1', 'crepa2'], 0.38, 0.84 + 0.4 * Math.random())) return; beep(1900 + 900 * Math.random(), 500, 0.05, 0.022, 'square'); beep(240, 120, 0.07, 0.035, 'triangle'); } };
// the parade stuck in the traffic on the Jazz course (parata.js)
let parataOn = false, balloOn = false, sognoOn = false, bandaOn = false, notteV = 0; const NOTE = [523, 587, 659, 784, 880, 1047]; let notaI = 0;
const PARATA = {
  battito: () => music && music.battito(),
  striscio() { beep(330, 300, 0.10, 0.05, 'square'); if (!invincibile()) st.v *= 0.95; st.shake = Math.max(st.shake || 0, 0.10); }, // the car leans away on its springs
  nota(i) { BANDA.piano(gradino(i % 8, 72, BANDA.accordo()), 0.5, 0, 0.16); },
  auto() { beep(392, 392, 0.22, 0.05, 'square'); beep(494, 494, 0.22, 0.05, 'square'); suona('strido', 0.5) || soffio(0.10, 0.3, 1800, 600); st.shake = Math.max(st.shake || 0, 0.18); if (navigator.vibrate) navigator.vibrate(18); if (!invincibile()) st.v *= 0.88; }, // it blows its horn and slides out of the way
  gente(n) { st.v *= 0.985; for (let i = 0; i < Math.min(n, 2); i++) { const f = NOTE[notaI++ % NOTE.length]; beep(f, f * 1.01, 0.16, 0.06, 'triangle'); } },
  fila(n) { flash('Domino x' + n + '!', '#ffcf5a'); if (barra(1, 0.42)) for (let i = 2; i < 6; i++) barra(i, 0.42, 0.08 * (i - 1)); else beep(784, 1568, 0.35, 0.07, 'triangle'); },
  polvere(o) { if (Math.abs(o.s - st.s) > 45 || Math.random() > 0.45) return; const e = o.m.elements; emit(new THREE.Vector3(e[12], e[13] + 1.2, e[14]), new THREE.Vector3((Math.random() - .5) * 3, 3 + Math.random() * 2, (Math.random() - .5) * 3), o.c.getHex(), 0.45, 0.7, true, 5); } };
// the terrace of the tap dance and the couples among the stars (sogno.js)
const SOGNO = { battito: PARATA.battito, px: () => innerHeight * renderer.getPixelRatio() / (2 * Math.tan(camera.fov * Math.PI / 360)), scritta: flash,
  tac(n, k) { const f = [0, 2300, 3100, 2600, 3600][n]; if (suona(n % 2 ? 'tacco1' : 'tacco2', 0.70 * k, [0, 1, 1.1, 0.92, 1.2][n])) return; beep(f, f * 0.45, 0.022, 0.085 * k, 'square'); beep(190, 90, 0.045, 0.10 * k, 'sine'); }, luccica(i, n) { const f = NOTE[(i * 5) % NOTE.length] * (i % 4 < 2 ? 2 : 4); beep(f, f, 0.55, 0.018 * n, 'sine'); }, vola: () => st.glide,
  // a little star leaves the hand of a dancer and lands on the road, a second before we get there; for who is flying it stops in the air. False: there is no room for it down there
  stella(da) { const q = st.s + Math.max(20, st.v) * 2.25, h = st.glide ? st.hopY - 0.7 : 0; for (const [, g] of chunks) for (const it of g.userData.items || []) if (it.kind === 'ramp' && q > it.s - 5 && q < it.s + it.L + 30 || it.kind === 'fila' && Math.abs(q - it.s) < 9) return false; cade(scene, da, q, 5.2 * Math.sin(q / 46), 0, 0.95, h > 2 ? h : 0); return true; } };
// a star is worth three ears of millet; one after the other they play a scale
let scia = 0, sciaT = -9;
function spighe(k) { st.seeds += k; for (let i = 0; i < k; i++) meta.ev('millet'); const n = $('seedN'), d = n.parentNode; n.textContent = st.seeds; renderStars(); d.classList.remove('bump'); void d.offsetWidth; d.classList.add('bump'); const e = document.createElement('b'); e.className = 'piu'; e.textContent = '+' + k; d.append(e); setTimeout(() => e.remove(), 800); } // many at once, with the little number next to the counter
function prendiStella(p) { st.stelle++; spighe(VALE);
  scia = T - sciaT < 6 ? scia + 1 : 0; sciaT = T; const ac = BANDA.accordo(); [0, 1, 2].forEach(k => BANDA.piano(gradino(scia % 5 + k, 77, ac), 0.42 - 0.07 * k, 0.075 * k)); if (navigator.vibrate) navigator.vibrate(12);
  for (let i = 0; i < 3; i++) { const a = i / 3 * 6.28; emit(p, new THREE.Vector3(Math.cos(a) * 2.2, 1.6, Math.sin(a) * 2.2).addScaledVector(fwd, st.v * 0.6), 0xffe9ad, 0.35, 0.45, true, 3, true); } }
// the steps of light on the road under the two who dance (passi.js): n = how many in a row, tra = in how many seconds the next third of a beat comes, so that every note falls in time
// the City, the car wash (lavaggio.js): foam, brushes, water, blowers. Who has met the three brushes comes out waxed: for eight seconds what the others throw slides off
let cera = 0, ceraL = 0;
const LAVATA = {
  entra: () => { suona('bancone', 0.7) || beep(1319, 1319, 0.4, 0.05, 'sine'); },
  schiuma: () => { suona('schiuma', 0.8) || soffio(0.2, 0.9, 5200, 1800); flash('Autolavaggio!', '#bff4ff', 1100); buzz(14); cheerT = Math.max(cheerT, 1); },
  invito: () => { const n = +(localStorage.getItem('pulli_lavaggio') || 0); if (n < 3) { try { localStorage.setItem('pulli_lavaggio', n + 1); } catch (e) { /* private window */ } flash('Strofinati alle spazzole!', '#ffd9c8', 1300); } },
  spazzola: (n, e) => { suona('spazzola', 0.85, 0.94 + 0.07 * n, -0.5 * e) || soffio(0.2, 0.5, 2400, 900); segna('spazzola', 40 + 30 * n); buzz([12, 18, 12]); if (n === 1) cheerT = Math.max(cheerT, 1); },
  ciuffo: (k, q) => { if (k % 2) return; const p = car.localToWorld(tmpC.set(q[0], q[1], q[2])); emit(p, new THREE.Vector3((Math.random() - .5) * 4, 2 + Math.random() * 2, (Math.random() - .5) * 4), 0xf2f7ff, 0.55, 0.7, false, 7, 'fumo'); },
  acqua: () => { suona('risciacquo', 0.8) || soffio(0.24, 0.6, 1700, 500); bagnaSchermo(0.38); buzz(20); },
  aria: n => { suona('soffiante', 0.8) || soffio(0.3, 0.9, 500, 3600); st.boost = Math.max(st.boost, 0.5 + 0.4 * n); boostKick = 1; cheerT = 1.4; segna('lavaggio', 60 + 60 * n); if (n === 3) { cera = 8; ceraL = 0; meta.ev?.('lavaggio'); flash('Tirato a cera!', '#bff4ff', 1300); } else if (n) flash('Pulito!', '#bff4ff'); buzz([20, 20, 30]); } }, tmpC = new THREE.Vector3();
// the shine of the wax: a twinkle now here, now there on the bodywork
function ceraTick(dt) { if (cera <= 0) return; cera -= dt; if (phase !== 'race') { cera = 0; return; } ceraL -= dt; if (ceraL < 0) { ceraL = cera > 1.5 ? 0.16 : 0.4; const p = car.localToWorld(tmpC.set((Math.random() - .5) * 2.4, 0.7 + Math.random() * 1.1, -2.3 + Math.random() * 3.6)); emit(p, new THREE.Vector3(Math.sin(st.h) * st.v, 0.4, Math.cos(st.h) * st.v), 0xe6fbff, 0.42, 0.34, true, 0, true); } }
const PASSI = { battito: PARATA.battito, passo: () => ritmo, scritta: flash,
  preso(n, tra, notte) { const ac = BANDA.accordo(), k = (n - 1) % 8; if (notte) SOGNO.luccica(n, 1); else SOGNO.tac(1 + n % 3, 0.8); BANDA.piano(gradino(k, 60, ac), 0.62, tra, 0.3); if (k % 2) BANDA.piano(gradino(k + 2, 60, ac), 0.4, tra, 0.3); segna('passo', 20); if (navigator.vibrate) navigator.vibrate(8); },
  frase(k) { st.boost = Math.max(st.boost, 0.8); boostKick = 1; cheerT = Math.max(cheerT, 1.6); segna('ballo', 150); flash(['Che passo!', 'Che coppia!', 'Ballerini nati!', 'Applausi!'][Math.min(3, k - 1)], '#ffcf5a'); BANDA.fanfara(0.5); } };
// the winged sign, the trumpets with their hoops, the piano road (banda.js) and its soloists (orchestra.js)
const BANDA = { battito: PARATA.battito,
  // through a hoop: points, three ears of millet and a note of a fanfare that climbs; whoever takes them all has played the whole solo
  cerchio(p, n, tutti) { spighe(3); meta.ev('cerchio'); BANDA.suona('tromba', gradino(Math.min(7, n - 1), 60, BANDA.accordo()), 0.62, 0, 0.24); if (navigator.vibrate) navigator.vibrate(12);
    for (let i = 0; i < 6; i++) { const a = i / 6 * 6.28, r = Math.cos(a); emit(new THREE.Vector3(p.x + r * 3 * Math.cos(car.rotation.y), p.y + Math.sin(a) * 3, p.z - r * 3 * Math.sin(car.rotation.y)), new THREE.Vector3(r * 3, Math.sin(a) * 3 + 1, r * 3).addScaledVector(fwd, st.v * 0.7), i % 3 ? 0xffd84a : 0xffffff, 0.55, 0.55, true, 3, true); }
    if (tutti) { setTimeout(() => { spighe(10); meta.ev('assolo'); flash('Assolo perfetto! +10', '#ffd45a'); BANDA.fanfara(); }, 160); } },
  // the whole band says yes: two chords, the short one and the long one, always in the harmony of the moment
  fanfara(v = 0.55) { const ac = BANDA.accordo(); for (const [t, d] of [[0, 0.09], [0.13, 0.62]]) { [2, 3, 4].forEach(k => BANDA.suona('tromba', gradino(k, 62, ac), v * 0.8, t, d)); BANDA.suona('sax', gradino(1, 55, ac), v, t, d); } },
  tic(k, v) { beep(k ? 1900 : 2500, k ? 1500 : 2100, 0.03, 0.05 * v, 'square'); beep(k ? 700 : 900, 500, 0.05, 0.04 * v, 'sine'); },
  piatti() { for (const [t, f] of [[0, 210], [70, 170], [140, 130]]) setTimeout(() => beep(f, f * 0.6, 0.12, 0.09, 'triangle'), t); setTimeout(() => { soffio(0.16, 1.1, 9000, 3200); suona('piatto_grande', 0.30, 1.25) || beep(5200, 3900, 0.6, 0.012, 'square'); }, 210); },
  dum() { const ac = BANDA.accordo(); [0, 0.13, 0.26, 0.40].forEach((t, k) => BANDA.basso(gradino(k, 31, ac), 1, t)); },
  // the real instruments (strumenti.js): note, how loud, in how many seconds, for how long. Until they are ready a plain beep takes their place
  accordo: () => music && music.accordo() || [5, 9, 0, 2],
  suona(id, m, v = 0.8, tra = 0, dura = 0) { if (!soundOn || !sfxOn || strum && strum.nota(id, m, v, tra, dura)) return; const f = 440 * 2 ** ((m - 69) / 12); beep(f, f, 0.35, 0.05 * v, 'triangle'); },
  piano: (...a) => BANDA.suona('piano', ...a), chitarra: (...a) => BANDA.suona('chitarra', ...a), basso: (...a) => BANDA.suona('basso', ...a),
  abbassa(k) { if (cineSuona) k = 0; /* during the film its own music plays */ if (k === musV || !eng) return; musV = k; eng.mus.gain.cancelScheduledValues(AC.currentTime); eng.mus.gain.setTargetAtTime(musicOn ? k : 0, AC.currentTime, k < 1 ? 0.10 : 0.5); },
  squillo(k) { if (k) { st.boost = Math.max(st.boost, 1.3); st.v = Math.max(st.v, 44); boostKick = 1; flash('Fiato alle trombe!', '#ffd45a'); if (navigator.vibrate) navigator.vibrate(20); return; } BANDA.fanfara(0.5); },
  // the giant accordion (fisarmonica.js): it fills its lungs when somebody comes, it empties them when everybody has gone; every second fold under the wheels is a note of the chord, up to the crest and down again
  respiro(k) { suona('fisa_apre', 0.85 * k); [0, 1, 2].forEach(i => suona('fisa_lunga', 0.30 * k, intona(i, 55) / 440, (i - 1) * 0.3, 0.05 * i)); }, sospiro(k) { suona('fisa_sospiro', 0.6 * k); },
  piega(i) { const n = i < 15 ? i : 30 - i; if (n & 1 || n < 0) return; suona('fisa_nota', 0.62, intona(n >> 1, 57) / 440, n & 2 ? 0.25 : -0.25); buzz(5); },
  // the two who tap in the middle of the road have seen us; their shoes
  ops() { const ac = BANDA.accordo(); [0, 1, 2].forEach(k => BANDA.suona('tromba', gradino(4 + k, 60, ac), 0.42, 0.055 * k, k < 2 ? 0.05 : 0.16)); }, tac: (n, k) => SOGNO.tac(n, k),
  // the golden spring: each hoop that falls on the others is a note that climbs; then up we go, and the choir says it for us. chi: 0 a hoop has landed, 1 it is us, 2 a rival
  molla(chi, i) { const ac = BANDA.accordo(); if (!chi) { BANDA.suona('tromba', gradino(i, 58, ac), 0.42, 0, 0.13); if (!sonoro('scatto')) beep(1900 + i * 160, 1500 + i * 150, 0.09, 0.012, 'triangle'); return; } if (chi === 2) { suona('boing', 0.26, 1.1) || beep(120, 330, 0.24, 0.05, 'sine'); return; }
    if (!suona('boing', 0.66, 0.86)) { beep(95, 430, 0.38, 0.13, 'sine'); beep(190, 640, 0.30, 0.045, 'triangle'); } [0, 1, 2].forEach(k => BANDA.suona('ua', gradino(k + 1, 62, ac), 0.52, 0.03)); for (let k = 0; k < 7; k++) BANDA.suona('sax', gradino(k, 53, ac), 0.6, 0.05 + 0.065 * k, k < 6 ? 0.06 : 0.5); st.shake = Math.max(st.shake || 0, 0.12); if (navigator.vibrate) navigator.vibrate([25, 30, 45]); spighe(5); meta.ev('bounce'); flash('Che rimbalzo!', '#ffd45a'); BANDA.rimbalza(0.4, 15.5); },
  // the giant drum kit (tamburi.js): a stroke, the push of a skin, the middle of the light; passo: seconds of the game in a second of the clock
  batti(n, v, r = 1, p = 0) { suona(n, v, r, p); if (navigator.vibrate) navigator.vibrate(n[0] === 'r' ? 6 : 18); }, passo: () => ritmo, salta(h, v) { st.rampY = h; launch({ tipo: 'batteria', salto: v / (7 + Math.max(st.v, 20) * 0.12) }); },
  centro(n, tutti) { spighe(3); segna('tamburo', 100); BANDA.suona('ua', gradino(n + 1, 62, BANDA.accordo()), 0.45, 0.02); if (tutti) setTimeout(() => { spighe(10); meta.ev('assolo'); flash('Assolo perfetto! +10', '#ffd45a'); }, 700); },
  // the kettle drum that throws one over the roofs: 0 the wheels sink into the skin, 1 the mallet falls, 2 off one goes, 3 down again, 4 a rival has gone up; then the golden notes caught on the way, which climb the chord
  lancio(n, p = 0) { if (!n) { suona('tom_c', 0.85, 0.86, p); st.tricked = false; buzz(14); return; } if (n === 4) { suona('timpano', 0.30, 1.06, p) || beep(110, 330, 0.4, 0.05, 'sine'); return; }
    if (n === 1) { const ac = BANDA.accordo(); let r = 1, m = 9; for (let k = 0; k < 9; k++) { const f = 440 * 2 ** ((gradino(k, 45, ac) - 69) / 12) / 226, q = Math.abs(Math.log2(f)); if (q < m) { m = q; r = f; } } /* (the note it climbs to belongs to the chord of that moment) */ suona('timpano', 1, r, p) || (beep(98, 392, 0.75, 0.16, 'sine'), beep(196, 784, 0.6, 0.05, 'triangle')); if (navigator.vibrate) navigator.vibrate([30, 30, 60]); return; }
    if (n === 2) { boostKick = 1; st.boost = Math.max(st.boost, 1.0); cheerT = 2.6; segna('lancio', 300); soffio(0.26, 1.2, 500, 3400); BANDA.fanfara(0.6); acroAiuto(); return; }
    st.shake = Math.max(st.shake || 0, 0.16); soffio(0.2, 0.4, 900, 260); suona('cassa_grande', 0.8, 0.95); suona('piatto_grande', 0.62) || beep(2600, 900, 0.3, 0.04, 'square'); buzz([20, 30, 40]); }, /* (down one comes, and the giant answers with all he has) */
  oro(i, n, tutte) { const ac = BANDA.accordo(); BANDA.suona('tromba', gradino(2 + n, 60, ac), 0.55, 0, 0.22); BANDA.suona('piano', gradino(4 + n, 60, ac), 0.5, 0.02); spighe(1); segna('notad', 50); buzz(8); if (tutte) setTimeout(() => { if (phase !== 'race') return; [0, 1, 2, 3].forEach(k => BANDA.suona('sax', gradino(k + 3, 60, BANDA.accordo()), 0.55, 0.06 * k, k < 3 ? 0.07 : 0.6)); spighe(5); segna('volo5', 300); flash('Tutte le note!', '#ffd45a'); }, 260); },
  // the push of the golden spring, the record, the island with the bandstand (ritmo.js)
  rimbalza(h, v) { st.rampY = h; launch({ salto: v / (7 + Math.max(st.v, 20) * 0.12) }); },
  giradischi() { soffio(0.12, 0.35, 900, 5200); if (!suona('slancio', 0.5, 1.1)) { beep(520, 1500, 0.16, 0.04, 'sawtooth'); beep(1500, 640, 0.12, 0.03, 'sawtooth'); } st.boost = Math.max(st.boost, 0.9); boostKick = Math.max(boostKick, 0.6); flash('Il disco ti lancia!', '#ffd45a'); },
  cordolo() { beep(330, 300, 0.10, 0.05, 'square'); beep(495, 440, 0.12, 0.04, 'triangle'); if (!invincibile()) st.v *= 0.93; st.shake = Math.max(st.shake || 0, 0.12); if (navigator.vibrate) navigator.vibrate(14); },
  insegna() { beep(300, 900, 0.35, 0.035, 'sine'); beep(700, 1500, 0.25, 0.025, 'triangle'); },
  // the bandstand that jumps (0 it crouches, 1 up it goes, 2 it is down again), the stage that opens (1) and closes (0), the singer who leaps over us
  chiosco(n) { if (!n) { suona('rullata', 0.55) || beep(150, 95, 0.16, 0.07, 'sine'); return; } if (n === 1) { suona('cassa_grande', 0.8) || beep(95, 400, 0.3, 0.12, 'sine'); const ac = BANDA.accordo(); [0, 1, 2, 3].forEach(k => BANDA.suona('sax', gradino(k * 2, 53, ac), 0.5, 0.05 * k, k < 3 ? 0.06 : 0.4)); return; } suona('piatto_grande', 0.75) || beep(2600, 900, 0.3, 0.04, 'square'); suona('cassa_grande', 0.7, 0.85); st.shake = Math.max(st.shake || 0, 0.10); },
  palco(n) { suona('legno', n ? 0.55 : 0.35, 0.7); const ac = BANDA.accordo(); [0, 1, 2].forEach(k => BANDA.suona('tromba', gradino(n ? k + 2 : 4 - k, 58, ac), 0.38, 0.07 * k, k < 2 ? 0.06 : 0.24)); },
  salto() { const ac = BANDA.accordo(); suona('salto', 0.5); [2, 3, 4].forEach((k, i) => BANDA.suona('ua', gradino(k, 65, ac), 0.7 - 0.1 * i, 0.02 + 0.05 * i, 0.9)); if (navigator.vibrate) navigator.vibrate([12, 40, 18]); } };
const nottePosa = n => { if (n === notteV || n > 0 && Math.abs(n - notteV) < 0.012) return; notteV = n; setNotte(n); applyTimeK(dayK); dayKShown = dayK; };
// the history of life (vita.js): the bacteria that split, the roar, the great asteroid
let vitaOn = false, luceV = 0, campoR = 1; const VITA = {
  portale(dentro) { if (!suona('specchio_varco', 0.62, dentro ? 0.84 : 1.12)) { beep(dentro ? 180 : 900, dentro ? 900 : 180, 0.9, 0.05, 'triangle'); beep(dentro ? 90 : 450, dentro ? 450 : 90, 1.1, 0.08, 'sine'); } mmC.style.transition = 'opacity .8s'; mmC.style.opacity = dentro ? 0.12 : ''; },
  velo(k) { let d = VITA.veloD; if (!d) { if (k <= 0) return; d = VITA.veloD = document.createElement('div'); d.style.cssText = 'position:fixed;inset:0;background:radial-gradient(circle at 50% 42%,#f4fbff 0%,#cfe9f6 48%,#a9c6e6 100%);pointer-events:none;opacity:0;z-index:3'; document.body.append(d); VITA.veloK = 0; } if (k === VITA.veloK) return; VITA.veloK = k; d.style.display = k > 0.004 ? '' : 'none'; d.style.opacity = (0.86 * k).toFixed(3); },
  uovo() { if (suona('scintilla', 0.5, 1.1)) suona('slancio', 0.6, 0.8); else beep(120, 2600, 0.9, 0.13, 'sawtooth'); beep(60, 34, 1.2, 0.16, 'sine'); st.shake = 0.2; },
  scossa() { if (suona('scintilla', 0.72)) suona('tonfo', 0.45, 0.8); else for (let i = 0; i < 9; i++) setTimeout(() => { beep(70 + 50 * Math.random(), 60, 0.10, 0.10, 'sawtooth'); beep(2200 + 1800 * Math.random(), 400, 0.05, 0.05, 'square'); }, i * 110); st.shake = Math.max(st.shake || 0, 0.25); },
  passa() { st.boost = Math.max(st.boost, 1.1); st.v = Math.max(st.v, 44); boostKick = 1; beep(180, 2400, 0.28, 0.07, 'sawtooth'); if (navigator.vibrate) navigator.vibrate([15, 30, 15]); },
  vivo(m) { if (m) { if (!suona('ruggito', 0.85, 1.32)) { beep(160, 620, 0.35, 0.14, 'sawtooth'); setTimeout(() => beep(620, 900, 0.5, 0.12, 'square'), 260); } st.shake = Math.max(st.shake || 0, 0.3); } else { chirp(); setTimeout(() => squawk(false), 200); beep(520, 1040, 0.3, 0.08, 'triangle'); } },
  arrivo() { if (suona('specchio_varco', 0.55, 1.3)) { barra(2, 0.3, 0.1); barra(4, 0.3, 0.2); } else { beep(2400, 220, 0.6, 0.09, 'sine'); beep(500, 900, 0.3, 0.06, 'triangle'); } },
  // the mud that bursts under the kart, the vesicle, the back of Titanoboa, the gifts of the garden, the mammoths
  sbalza(h, v) { st.gs = st.s; st.air = true; st.flare = 0; st.tricked = false; st.hopY = h; st.rampY = 0; st.hopV = v; st.crest = true; st.v = Math.max(st.v, 33); },
  blop(d) { const k = clamp(1 - d / 40, 0.1, 1); if (suona('blop', 0.55 * k, 0.58 + 0.2 * Math.random())) return; beep(150, 62, 0.16, 0.07 * k, 'sine'); beep(90, 260, 0.12, 0.05 * k, 'triangle'); },
  bolla(h, v, n) { VITA.sbalza(h, v); if (!suona('blop', 0.85, 0.52 + 0.06 * n)) { beep(170, 48, 0.24, 0.17, 'sine'); beep(110 + n * 20, 420 + n * 60, 0.20, 0.07, 'triangle'); } suona('spruzzo', 0.3, 0.8); soffio(0.10, 0.35, 900, 200); buzz(20); st.shake = Math.max(st.shake || 0, 0.12); segna('fango', 60 + 40 * n); },
  ingoia() { if (!suona('glop', 0.86)) { beep(240, 70, 0.30, 0.13, 'sine'); setTimeout(() => beep(130, 620, 0.55, 0.07, 'sine'), 130); beep(900, 1500, 0.5, 0.025, 'triangle'); } buzz(30); cheerT = 2; segna('cellula', 150); },
  pop() { if (!suona('blop', 0.85, 1.35)) { beep(700, 160, 0.10, 0.11, 'sine'); beep(1500, 2600, 0.08, 0.05, 'triangle'); } soffio(0.14, 0.25, 4200, 900); buzz(18); },
  serpente(h, v, n, fine) { VITA.sbalza(h, v); beep(130 + n * 12, 58, 0.22, 0.16, 'sine'); soffio(0.10, 0.6, 5200, 2600); beep(230 + n * 40, 400 + n * 60, 0.16, 0.05, 'triangle'); buzz(18); segna('titanoboa', 60 + 40 * n); if (fine) { st.crest = false; soffio(0.26, 0.9, 6200, 3000); cheerT = 1.2; if (n > 2) spighe(5); } },
  dono(i) { if (i) { [523, 659, 784, 1047].forEach((f, k) => setTimeout(() => beep(f, f, 0.16, 0.05, 'triangle'), k * 70)); spighe(6); flash('Cromosoma Y', '#8fc8ff', 1500); } else { beep(180, 1900, 0.40, 0.09, 'sawtooth'); beep(660, 1320, 0.30, 0.05, 'triangle'); st.boost = Math.max(st.boost, 1.5); boostKick = 1; flash('Mitocondrio', '#ffb45a', 1500); } buzz(20); cheerT = 1.4; },
  mammut(u) { beep(110, 60, 0.35, 0.14, 'sine'); VITA.barrito(); st.shake = Math.max(st.shake || 0, 0.25); st.u = clamp(u, -ROAD_HW + 1, ROAD_HW - 1); if (st.drift) endDrift(); if (invincibile()) return; st.v *= 0.5; st.boost = 0; buzz(60); },
  campo(k) { const r = 1 - 0.36 * k; if (r === campoR || Math.abs(r - campoR) < 0.04 && k > 0 && k < 1) return; campoR = r; if (music) music.setRate((frenzyT > 0 ? 1.08 : 1) * r); }, // the music too slows down
  film(i) { if (i) { beep(90, 1500, 0.45, 0.10, 'sine'); beep(180, 2600, 0.35, 0.04, 'triangle'); return; } if (!suona('specchio_varco', 0.8, 0.58)) { beep(1300, 62, 1.0, 0.13, 'sine'); beep(660, 40, 1.2, 0.08, 'triangle'); } soffio(0.16, 1.1, 3600, 160); if (st.drift) endDrift(); st.boost = 0; flash('Il tempo rallenta!', '#9fe8ff'); if (navigator.vibrate) navigator.vibrate([30, 40, 60]); },
  barrito() { if (suona('mammut_voce', 0.8, 0.94 + 0.12 * Math.random())) return; beep(330, 760, 0.28, 0.12, 'sawtooth'); setTimeout(() => beep(760, 420, 0.75, 0.12, 'sawtooth'), 230); setTimeout(() => beep(390, 820, 0.5, 0.08, 'square'), 260); },
  mandria() { for (let i = 0; i < 16; i++) setTimeout(() => { beep(64 + 10 * Math.random(), 34, 0.16, 0.10, 'sine'); }, i * 170 + 40 * Math.random()); st.shake = Math.max(st.shake || 0, 0.16); },
  granchi() { beep(900, 1300, 0.05, 0.06, 'square'); beep(1300, 900, 0.05, 0.06, 'square'); },
  divide(n) { beep(260, 620, 0.16, 0.05, 'sine'); setTimeout(() => beep(520, 980, 0.09, 0.06, 'sine'), 430); if (n > 1) setTimeout(() => beep(640, 1180, 0.08, 0.05, 'sine'), 500); },
  batterio(n) { st.v *= 0.965; beep(300 + 40 * (n % 8), 900 + 60 * (n % 8), 0.14, 0.08, 'sine'); beep(620, 180, 0.12, 0.05, 'triangle'); if (n === 1) flash('Uno diventa due!', '#8dffcf'); },
  tonfo(d, p) { const k = clamp(1 - Math.abs(d) / 150, 0, 1); if (!suona('passo_gigante', 0.85 * k ** 1.3, 0.9 + 0.2 * Math.random())) { beep(58, 30, 0.34, 0.16 * k, 'sine'); beep(95, 40, 0.16, 0.06 * k, 'square'); } st.shake = Math.max(st.shake || 0, 0.22 * k * k); if (d < 110) for (let i = 0; i < 9; i++) { const a = i / 9 * 6.28; emit(p.clone().add(new THREE.Vector3(Math.cos(a) * 1.7, 0.3, Math.sin(a) * 1.7)), new THREE.Vector3(Math.cos(a) * 4, 1.4 + Math.random() * 2, Math.sin(a) * 4), [0x6b4a30, 0x8a6a48][i & 1], 0.9, 0.8, false, 6); } },
  eruzione(k) { suona('tuono_vicino', 0.8 * k, 0.6); soffio(0.55 * k, 3.0, 2600, 55); beep(72, 25, 1.9, 0.24 * k, 'sine'); beep(140, 40, 0.8, 0.07 * k, 'sawtooth'); if (phase === 'race') st.shake = Math.max(st.shake || 0, 0.28 * k * k); },
  colpo(p, k) { beep(96, 30, 0.45, 0.17 * k, 'sine'); soffio(0.26 * k, 0.6, 2200, 90); st.shake = Math.max(st.shake || 0, 0.26 * k * k); if (k > 0.2) for (let i = 0; i < 8; i++) { const a = i / 8 * 6.28; emit(p.clone(), new THREE.Vector3(Math.cos(a) * 5, 4 + Math.random() * 5, Math.sin(a) * 5), [0xffb04a, 0xff5a14][i & 1], 0.55, 0.8, true, 13); } },
  lapillo(b, lato) { beep(240, 60, 0.45, 0.13, 'sawtooth'); soffio(0.3, 0.5, 3000, 200); st.shake = Math.max(st.shake || 0, 0.3); for (let i = 0; i < 5; i++) emit(car.position, new THREE.Vector3((Math.random() - .5) * 7, 3 + Math.random() * 4, (Math.random() - .5) * 7), [0xffb04a, 0xff5a14][i & 1], 0.5, 0.7, true, 12); if (invincibile()) return; flash('Scotta!', '#ff9a3c'); if (st.drift) endDrift(); st.v *= 0.55; st.boost = 0; st.u = clamp(b.u + lato * 3.2, -ROAD_HW + 1, ROAD_HW - 1); if (navigator.vibrate) navigator.vibrate([40, 40, 80]); },
  zolle(p, n) { for (let i = 0; i < n; i++) emit(p.clone(), new THREE.Vector3((Math.random() - .5) * 5, 2 + Math.random() * 3, (Math.random() - .5) * 5), 0x5a3a22, 0.45, 0.6, false, 11); },
  ponte() { if (!suona('ruggito', 0.5, 0.62)) { beep(74, 52, 1.5, 0.10, 'sawtooth'); beep(111, 80, 1.3, 0.06, 'triangle'); } flash('Sulla schiena del titanosauro!', '#b8dc6a'); },
  piccolo(n) { for (let i = 0; i < Math.min(n, 2); i++) suona('cip3', 0.5, 0.8 + 0.1 * i, 0, 0.08 * i) || setTimeout(() => beep(1500, 2500, 0.09, 0.07, 'triangle'), i * 80); st.v *= 0.99; },
  urto(o, lato) { suona('ruggito', 0.55, o.tipo === 'trice' ? 1.3 : 1.05); beep(o.tipo === 'trice' ? 190 : 120, 60, 0.45, 0.13, 'sawtooth'); beep(80, 45, 0.3, 0.12, 'sine'); for (let k = 0; k < 6; k++) emit(car.position, new THREE.Vector3((Math.random() - .5) * 7, 2 + Math.random() * 3, (Math.random() - .5) * 7), [0x6b4a30, 0x9a7a52][k & 1], 0.5, 0.6, false, 9); st.shake = Math.max(st.shake || 0, 0.3); if (invincibile()) return; if (st.drift) endDrift(); st.v *= 0.5; st.boost = 0; st.u = clamp(o.u + lato * (o.r + 1.0), -ROAD_HW + 1, ROAD_HW - 1); },
  ruggito() { if (!suona('ruggito', 0.95)) { beep(150, 55, 0.95, 0.13, 'sawtooth'); beep(92, 48, 1.1, 0.11, 'square'); } st.shake = Math.max(st.shake || 0, 0.35); },
  impatto() { suona('tuono_vicino', 0.9, 0.5); beep(70, 26, 1.8, 0.2, 'sine'); beep(120, 30, 1.2, 0.1, 'sawtooth'); st.shake = 0.7; const d = document.createElement('div'); d.style.cssText = 'position:fixed;inset:0;background:#ffe9c4;opacity:.85;pointer-events:none;transition:opacity 1.1s;z-index:3'; document.body.append(d); requestAnimationFrame(() => requestAnimationFrame(() => { d.style.opacity = 0; })); setTimeout(() => d.remove(), 1300); } };
function vitaCura(dt) { if (THEME !== 'vita' || GIRO) { if (vitaOn) { vitaVia(scene); vitaOn = false; mmC.style.opacity = ''; VITA.campo(0); } return; } if (!vitaOn && vitaPronto()) vitaOn = vitaPosa(scene); if (vitaOn) vitaTick(dt, st, bots, phase === 'race', camera, VITA); if (phase === 'menu' && mmC.style.opacity) mmC.style.opacity = ''; }
// Origini starts with the Big Bang (bigbang.js): its own scene, while the world waits; then down from the sky among the volcanoes
let bangOra = false, bangOn = false, dopoBang = false, bangAtteso = false; const BANG = {
  ronzio() { beep(36, 170, 1.1, 0.12, 'sine'); beep(72, 510, 1.1, 0.05, 'triangle'); soffio(0.12, 1.1, 160, 2400); },
  bang() { suona('tuono_vicino', 0.9, 0.42); soffio(0.95, 3.4, 6500, 70); beep(110, 22, 2.6, 0.34, 'sine'); beep(220, 30, 1.1, 0.12, 'triangle'); if (navigator.vibrate) navigator.vibrate([90, 40, 160]); },
  stelle() { [523, 784, 1047, 1319, 988, 1568, 1175, 2093, 1397, 1760].forEach((f, i) => setTimeout(() => bangOn && beep(f, f, 0.9, 0.028, 'sine'), i * 130)); beep(131, 131, 2.4, 0.05, 'triangle'); beep(196, 196, 2.4, 0.04, 'triangle'); },
  tonfo(k) { beep(84, 28, 0.5, 0.09 * k, 'sine'); soffio(0.10 * k, 0.6, 700, 80); },
  tuffo() { soffio(0.6, 1.6, 260, 4200); beep(48, 150, 1.5, 0.10, 'sawtooth'); if (navigator.vibrate) navigator.vibrate(260); } };
const bagliore = (sfondo, s) => { const d = document.createElement('div'); d.style.cssText = `position:fixed;inset:0;background:${sfondo};opacity:1;pointer-events:none;transition:opacity ${s}s ease-out;z-index:3`; document.body.append(d); requestAnimationFrame(() => requestAnimationFrame(() => { d.style.opacity = 0; })); setTimeout(() => d.remove(), s * 1000 + 400); };
addEventListener('pointerdown', () => { if (bangOn) bangSalta(); }); addEventListener('keydown', e => { if (bangOn && !e.repeat) bangSalta(); });
let mongoOn = false; const MONGO = { brucia(k) { soffio(0.16 * k, 1.5, 900, 260); }, dono() { goldRain = Math.max(goldRain, 1.1); flash('Un regalo dal cielo!', '#ffd45a'); chirp(); if (navigator.vibrate) navigator.vibrate(15); } };
// the living sand of the Desert course (sabbia.js)
let sabbiaOn = false, bufV = 0, sabbiaT = 0; const SAB = [0xd9a866, 0xb98548, 0xe8c088], polvere = (x, y, z, n, v = 4, su = 2.5, k = 1) => { for (let i = 0; i < n; i++) emit(new THREE.Vector3(x + (Math.random() - .5) * 2, y, z + (Math.random() - .5) * 2), new THREE.Vector3((Math.random() - .5) * v * 2, su * (0.4 + Math.random()), (Math.random() - .5) * v * 2), SAB[i % 3], (0.9 + Math.random() * 0.9) * k, 0.8, false, 9); };
const rombo = (d, k = 1) => { suona('tuono_lontano', 0.85 * k, 0.8); soffio(0.42 * k, d, 210, 70); beep(47, 31, d, 0.18 * k, 'sine'); beep(63, 40, d * 0.8, 0.07 * k, 'triangle'); };
const SABBIA = {
  polvere, zolla: (x, y, z) => polvere(x, y, z, 1, 3, 4, 2.2), tuona: d => { rombo(d); st.shake = Math.max(st.shake || 0, d > 1.5 ? 0.55 : 0.25); buzz(d > 1.5 ? 120 : 40); },
  cammello: () => { if (suona('cammello', 0.72, 0.94 + 0.12 * Math.random())) return; beep(128, 84, 0.6, 0.09, 'sawtooth'); beep(64, 46, 0.6, 0.08, 'triangle'); setTimeout(() => { beep(96, 150, 0.45, 0.08, 'sawtooth'); beep(150, 88, 0.5, 0.05, 'sawtooth'); }, 520); },
  occhio: i => { const f = 147 * 2 ** ([0, 1, 5, 7][i - 1] / 12); if (suona('gong', 0.62, f / 196)) return; beep(f, f * 1.005, 1.1, 0.06, 'triangle'); beep(f * 2, f * 2.01, 0.8, 0.025, 'sine'); },
  mostrino: (x, y, z) => { polvere(x, y, z, 10, 4, 3); const strilla = suona(['mostrino1', 'mostrino2'], 0.62, 0.92 + 0.24 * Math.random()); if (st.boost > 0 || invincibile() || speedT > 0) { beep(300, 900, 0.10, 0.06, 'triangle'); beep(150, 70, 0.14, 0.09, 'sine'); segna('mostrino', 80); spighe(1); buzz(10); return; } st.v *= 0.74; st.shake = Math.max(st.shake || 0, 0.18); st.hopV = 2.6; st.hopY = Math.max(st.hopY, 0.02); st.air = true; st.crest = true; beep(190, 80, 0.18, 0.12, 'sine'); if (!strilla) { beep(900, 1500, 0.09, 0.03, 'triangle'); setTimeout(() => beep(1300, 1000, 0.08, 0.03, 'triangle'), 110); } buzz(18); },
  esce: d => { soffio(0.20 * clamp(1 - d / 150, 0.2, 1), 0.9, 420, 1500); beep(70, 120, 0.35, 0.07, 'sine'); },
  pupazzo: (x, y, z) => { polvere(x, y, z, 12, 5, 4, 1.5); beep(110, 50, 0.4, 0.15, 'sine'); soffio(0.2, 0.5, 900, 260); if (invincibile() || speedT > 0 || st.boost > 0) { segna('pupazzo', 150); spighe(1); beep(300, 900, 0.10, 0.06, 'triangle'); buzz(15); return; } colpito('Insabbiato!', 1.1, 0.45); },
  testa: (x, y, z, mia) => { polvere(x, y, z, 10, 5, 4, 1.4); beep(240, 620, 0.12, 0.09, 'square'); beep(120, 55, 0.3, 0.12, 'sine'); if (mia) { segna('pupazzo', 150); spighe(3); flash('Via la testa!', '#ffe0a8'); cheerT = 1.4; } },
  scoppia: (x, y, z, mia) => { polvere(x, y, z, 8, 4, 3); beep(300, 900, 0.10, 0.06, 'triangle'); if (mia) { segna('mostrino', 80); spighe(1); } },
  rotolo: () => { st.v *= 0.94; soffio(0.12, 0.3, 5200, 2400); buzz(8); },
  parla: () => { if (music) { music.duck(0.3); setTimeout(() => music.duck(1), 3400); } if (!suona('voce_sabbia', 1)) [0, 0.17, 0.32, 0.52, 0.68, 0.82, 0.95, 1.12, 1.30, 1.52, 1.68, 1.92].forEach((t, i) => setTimeout(() => { const f = [88, 82, 74, 84, 78, 92, 80, 70, 76, 72, 66, 54][i]; beep(f, f * 0.86, i === 11 ? 0.5 : 0.17, 0.13, 'sawtooth'); beep(f * 1.51, f * 1.3, 0.13, 0.05, 'square'); soffio(0.10, 0.18, 700, 260); }, t * 1250 + 60)); sayAloud('Chi osa disturbare il mio riposo?', 'm', 1, 0.05); st.shake = Math.max(st.shake || 0, 0.2); },
  starnuto: () => { soffio(0.55, 1.1, 5200, 260); suona('etciu', 0.95, 0.60) || beep(520, 70, 0.55, 0.14, 'sawtooth'); beep(130, 40, 0.8, 0.16, 'sine'); st.boost = Math.max(st.boost, 1.5); boostKick = 1; st.v = Math.max(st.v, 50); st.shake = 0.6; buzz(90); flash('ETCIÙ!', '#ffe0a8', 1300); segna('starnuto', 150); cheerT = 2; for (const b of bots) if (b.on && Math.abs(b.s - st.s) < 40) b.v = Math.max(b.v, 46); for (let i = 0; i < 14; i++) emit(carW.clone().addScaledVector(left, (Math.random() - .5) * 14).add(tv.set(0, Math.random() * 6, 0)), new THREE.Vector3(0, (Math.random() - .3) * 5, 0).addScaledVector(fwd, 50 + Math.random() * 25), SAB[i % 3], 1.8, 0.8, false, 2); },
  tonfo: d => { const k = clamp(1 - d / 110, 0.25, 1); beep(58, 30, 0.7, 0.2 * k, 'sine'); soffio(0.4 * k, 0.8, 500, 90); st.shake = Math.max(st.shake || 0, 0.45 * k); buzz(50); for (const u of [-11, -4, 4, 11]) { const w = worldAt(DUNE.mano + 20, u); polvere(w.x, roadY(DUNE.mano) + 0.6, w.z, 3, 7, 4, 2); } },
  scatto: () => { if (suona('slancio', 0.6, 0.8)) suona('tonfo', 0.6, 0.75); else beep(70, 260, 0.24, 0.16, 'triangle'); soffio(0.3, 0.6, 700, 3600); st.shake = Math.max(st.shake || 0, 0.3); buzz(45); } };
// what the sand gives back (deserto_due.js): the flying rugs, the giant jar, the vases, the scarab with its ball
let dueOn = false, strisciaT = 0; const DUE = {
  get sole() { return sunDir; }, polvere,
  tappeto: () => { suona('tappeto', 0.6) || suona('vela', 0.5, 0.85) || soffio(0.22, 0.9, 500, 2600); [392, 466, 494, 587].forEach((f, i) => setTimeout(() => beep(f, f * 1.01, 0.22, 0.035, 'triangle'), 80 + i * 90)); },
  vaso: (x, y, z, oro, r = 0.8) => { suona('coccio' + (r > 0.95 ? 1 : r > 0.7 ? 2 : 3), 0.62, 0.92 + 0.16 * Math.random()) || suona('pietra', 0.5, 1.4 + 0.4 * Math.random()) || beep(420, 160, 0.09, 0.08, 'triangle'); if (oro) suona('vetro', 0.4, 1.3); buzz(oro ? 40 : 14); meta.ev('vaso'); polvere(x, y, z, 3, 3, 3);
    if (oro) { segna('vasoro', 300); spighe(5); st.boost = Math.max(st.boost, 1.1); boostKick = 0.8; cheerT = 2; [784, 988, 1175, 1568].forEach((f, i) => setTimeout(() => beep(f, f * 1.01, 0.2, 0.05, 'triangle'), i * 70)); for (let i = 0; i < 12; i++) emit(new THREE.Vector3(x, y, z), new THREE.Vector3((Math.random() - .5) * 7, 4 + Math.random() * 5, (Math.random() - .5) * 7).addScaledVector(fwd, st.v * 0.75), 0xffd24a, 0.6, 1.1, true, 9, true); return; }
    segna('vaso', 60); const q = Math.random(); if (q < 0.42) { spighe(q < 0.10 ? 3 : 1); suona('stellina', 0.35, 1.1); for (let i = 0; i < (q < 0.10 ? 5 : 2); i++) emit(new THREE.Vector3(x, y, z), new THREE.Vector3((Math.random() - .5) * 4, 4 + Math.random() * 3, (Math.random() - .5) * 4).addScaledVector(fwd, st.v * 0.8), 0xffe27a, 0.6, 0.8, true, 9, true); } else if (q < 0.52) { st.boost = Math.max(st.boost, 0.6); boostKick = 0.5; } },
  luccica: (x, y, z) => emit(new THREE.Vector3(x, y, z), new THREE.Vector3(0, 0.5, 0), 0xffdf7a, 0.62, 0.45, true, 0, true),
  lontano: (k, x, y, z) => { suona('coccio2', 0.22 * k, 0.9 + 0.2 * Math.random()); polvere(x, y, z, 2, 3, 3); },
  entra: () => { segna('giara', 120); chirp(); setTimeout(() => suona('cip2', 0.16, 0.96), 190); setTimeout(() => suona('cip2', 0.07, 0.94), 380); soffio(0.16, 1.1, 240, 520); cheerT = Math.max(cheerT, 1.2); },
  striscia: () => { if (T < strisciaT) return; strisciaT = T + 0.28; suona('pietra', 0.22, 0.75 + 0.1 * Math.random()) || beep(180, 120, 0.08, 0.06, 'triangle'); buzz(8); polvere(carW.x, carW.y + 0.4, carW.z, 2, 2, 2); },
  parte: () => { if (suona('sbuffo', 0.35, 1.2)) suona('slancio', 0.3, 0.9, 0, 0.1); else { beep(150, 260, 0.18, 0.07, 'square'); setTimeout(() => beep(190, 330, 0.16, 0.06, 'square'), 170); } const n = +localStorage.getItem('pulli_scia') || 0; if (n < 4) { localStorage.setItem('pulli_scia', n + 1); flash('Stai in scia allo scarabeo!', '#ffe0a8', 1700); } },
  rotola: k => { if (k > 0.02) anello('rotola', 0.34 * k); },
  scia: n => { segna('scia', 30 + 15 * Math.min(n, 5)); const f = 392 * 2 ** (Math.min(n, 7) * 2 / 12); beep(f, f * 1.01, 0.16, 0.05, 'triangle'); st.boost = Math.max(st.boost, 0.42); boostKick = Math.max(boostKick, 0.25); buzz(8); },
  scoppia: (x, y, z, k) => { suona('schianto', 0.5, 0.7); suona('sbuffo', 0.5, 0.6); soffio(0.36, 0.9, 600, 120); st.shake = Math.max(st.shake || 0, 0.35); buzz(60); polvere(x, y, z, 16, 6, 6, 1.8); if (k > 0.2) { const bene = k > 0.62; spighe(bene ? 6 : 3); segna('scarabeo', bene ? 250 : 120); if (bene) meta.ev('scarabeo'); cheerT = 2; st.boost = Math.max(st.boost, bene ? 1.2 : 0.6); boostKick = 0.8; } },
};
// the skeleton of the whale (ossa.js): the way through it
let ossaOn = false; const OSSE = {
  apre: (x, y, z) => { suona('legno', 0.42, 0.42) || beep(90, 60, 0.4, 0.08, 'triangle'); suona('pietra', 0.30, 0.45); soffio(0.16, 1.1, 260, 90); polvere(x, y + 6, z, 5, 3, -1, 1.4); },
  chiude: (x, y, z, d) => { const k = clamp(1.25 - d / 60, 0.3, 1); suona('tonfo', 0.6 * k, 0.6) || beep(70, 36, 0.4, 0.14, 'sine'); suona('legno', 0.5 * k, 0.5); if (d < 40) st.shake = Math.max(st.shake || 0, 0.18); },
  entra: () => { segna('fossile', 150); meta.ev('balena'); soffio(0.14, 1.3, 200, 420); chirp(); cheerT = Math.max(cheerT, 1.4); buzz(16); },
  nota: (f, k) => { if (suona('ossa', 0.55 * k, f / 392)) { if (k === 1) buzz(5); return; } beep(f, f * 0.998, 0.26, 0.085 * k, 'sine'); beep(f * 3.93, f * 3.9, 0.06, 0.030 * k, 'sine'); if (k === 1) buzz(5); },
};
// the living Snow course (ghiaccio.js)
let neveOn = false, geloN = 0, geloT = 0; const FIOC = [0xffffff, 0xe4f1ff, 0xc8e2ff];
const NEVE = {
  // the giant snowball that we push, and the goal with the penguin (gol.js)
  gol: {
    tocca: (k, r, prima) => { suona('neve_tump', 0.30 + 0.45 * k, 1.35 - 0.24 * r + Math.random() * 0.06) || beep(150 - 26 * r, 62, 0.13, 0.05 + 0.08 * k, 'sine'); buzz(8 + 16 * k); if (!prima) return; cheerT = 1.2; const n = +(localStorage.getItem('pulli_palla') || 0); if (n < 3) { try { localStorage.setItem('pulli_palla', n + 1); } catch (e) { /* private window */ } flash('Spingila fino in porta!', '#dff0ff', 1700); } },
    rotola: k => { if (k > 0.03) anello('valanga', 0.46 * k, { rate: 1.12, chiave: 'palla' }); },
    briciole: (x, y, z, r, h) => { const e = Math.random() < 0.5 ? -1 : 1; emit(new THREE.Vector3(x + Math.cos(h) * e * r * 0.7, y + 0.15, z - Math.sin(h) * e * r * 0.7), new THREE.Vector3(Math.cos(h) * e * 2.6, 1.6 + Math.random() * 2, -Math.sin(h) * e * 2.6).addScaledVector(fwd, st.v * 0.45), FIOC[0], 0.8 + 0.4 * Math.random(), 0.7, false, 9); },
    tira: () => { soffio(0.16, 0.7, 700, 2400); cheerT = 1.6; },
    travolge: (b, mia) => { b.stun = Math.max(b.stun || 0, 0.8); b.slow = 1.6; b.mad = 2; const p = b.mesh.position; NEVE.neve(p.x, p.y + 1, p.z, 10, 5, 4, 1.3); suona('neve_tump', 0.7, 0.8); if (mia) { segna('spazzaneve', 120); squawk(true); cheerT = 1.4; buzz(20); } },
    segna: (chi, r, quanti) => { const k = chi === 0 ? 1 : 0.5; suona('boato_pinguini', 0.8 * k) || (soffio(0.26 * k, 1.8, 900, 2600), chirp()); if (chi) return; flash(['GOL!', 'Doppietta!', 'Tripletta!'][Math.min(quanti, 3) - 1], '#fff3c4', 1900); segna('gol', r > 2.3 ? 400 : 250); spighe(3); st.boost = Math.max(st.boost, 1.4); boostKick = 1; cheerT = 2.6; buzz([30, 40, 60]); meta.ev('gol'); [523, 659, 784, 1047, 1319].forEach((f, i) => setTimeout(() => beep(f, f, 0.13, 0.05, 'triangle'), i * 70)); },
    para: mia => { suona('oh_pinguini', 0.7) || beep(520, 260, 0.7, 0.06, 'triangle'); suona('neve_tump', 0.8, 0.9); if (mia) flash('Parata!', '#bfe8ff', 1300); },
    atterra: (x, y, z, r, d) => { const k = clamp(1.25 - d / 130, 0.15, 1); suona('neve_tump', 0.95 * k, 0.55); soffio(0.34 * k, 0.9, 1700, 260); NEVE.neve(x, y + 1, z, 15, 8, 9, 2.2); } },
  frana: () => { suona('tuono_lontano', 0.75, 0.72); suona('tuono_lontano', 0.45, 0.55, 0, 1.6); soffio(0.16, 5.5, 240, 70); beep(44, 30, 4.5, 0.10, 'sine'); st.shake = Math.max(st.shake || 0, 0.16); }, // far ahead the mountain lets go
  tuffo: (x, y, z, d) => { const k = clamp(1 - d / 150, 0, 1); if (!k) return; suona('tuffo', 0.32 * k, 1.35 + Math.random() * 0.3); for (let i = 0; i < (isMobile ? 5 : 8); i++) emit(new THREE.Vector3(x + (Math.random() - .5) * 1.4, y, z + (Math.random() - .5) * 1.4), new THREE.Vector3((Math.random() - .5) * 4, 4 + Math.random() * 4.5, (Math.random() - .5) * 4), 0xeaf8ff, 0.75, 0.9, false, 11); },
  neve: (x, y, z, n, v = 5, su = 3, k = 1) => { for (let i = 0; i < n; i++) emit(new THREE.Vector3(x + (Math.random() - .5) * 2, y, z + (Math.random() - .5) * 2), new THREE.Vector3((Math.random() - .5) * v * 2, su * (0.4 + Math.random()), (Math.random() - .5) * v * 2).addScaledVector(fwd, st.v * 0.4), FIOC[i % 3], (0.8 + Math.random() * 0.8) * k, 0.8, false, 8); },
  pattina: (x, y, z) => { segna('trottola', 80); [1047, 1319, 1568, 2093].forEach((f, i) => setTimeout(() => beep(f, f * 1.02, 0.12, 0.045, 'sine'), i * 75)); soffio(0.14, 0.5, 5200, 2400); chirp(); cheerT = 1; buzz(12); NEVE.neve(x, y - 1, z, 5, 4, 2.4, 0.7); },
  valanga: () => { flash('Valanga di palle!', '#dff0ff', 1500); if (suona('valanga_parte', 0.85)) return; beep(66, 40, 1.4, 0.13, 'sine'); soffio(0.22, 1.5, 260, 120); },
  palla: (x, y, z, k) => { NEVE.neve(x, y, z, 14, 6, 4, 1.5); beep(130, 58, 0.26, 0.15, 'sine'); soffio(0.32, 0.4, 1900, 380); if (st.boost > 0 || invincibile() || speedT > 0 || ibiscoT > 0) { segna('palla', 100); spighe(1); buzz(12); return; } if (parato()) return; if (st.drift) { st.charge = 0; endDrift(); } st.v *= 0.60; st.boost = 0; st.shake = 0.3; flash('Innevato!', '#dff0ff', 900); buzz(35); },
  sbuffa: (x, y, z, k, d) => { if (d < 90) { NEVE.neve(x, y, z, 8, 5, 3, 1.3); soffio(0.2 * clamp(1 - d / 90, 0.1, 1), 0.3, 1800, 500); } },
  scoppia: (x, y, z, k, mia) => { NEVE.neve(x, y, z, 12, 6, 4, 1.4); beep(260, 110, 0.14, 0.09, 'sine'); soffio(0.2, 0.3, 1900, 500); if (mia) { segna('palla', 100); spighe(1); } },
  // a slab of the crevasse: it rings like glass, and the kart goes on sliding on it
  lastra: (p, q, centro) => { q.su = p; suona('ghiaccio', 0.42, 1 + 0.07 * q.bene); const f = [523, 659, 784, 1047, 1319][Math.min(4, q.bene - 1)]; beep(f, f * 1.003, 0.5, 0.07, 'sine'); beep(f * 2.76, f * 2.75, 0.3, 0.025, 'sine'); beep(110, 52, 0.16, 0.10, 'sine'); soffio(0.16, 0.7, 4200, 1800); buzz(16); st.shake = Math.max(st.shake || 0, 0.10); NEVE.neve(carW.x, carW.y + 0.2, carW.z, 6, 4, 2, 0.6); if (st.tricked) { st.boost = Math.max(st.boost, 0.7); boostKick = 0.6; } if (centro) segna('centro', 100); if (q.bene === q.z.file.length) { segna('lastre', 250); spighe(3); cheerT = 1.6; } },
  crepaccio: () => { soffio(0.4, 0.9, 300, 2400); beep(210, 420, 0.5, 0.06, 'sine'); buzz(40); st.v *= 0.80; st.boost = 0; st.shake = Math.max(st.shake || 0, 0.25); flash('Brrr!', '#bfe8ff', 900); NEVE.neve(carW.x, carW.y - 0.5, carW.z, 14, 5, 9, 1.4); },
  voti: (m, tot) => { flash(m + ' metri!', '#fff3c4', 1600); segna('trampolino', Math.round(tot) * 5); if (tot >= 42) { spighe(5); cheerT = 2.5; } [392, 523, 659, 784, 1047].forEach((f, i) => setTimeout(() => { beep(f, f, 0.13, 0.05, 'triangle'); }, 250 + i * 160)); setTimeout(() => soffio(0.22, 1.6, 2600, 3400), 900); },
  entra: () => { flash('Sali sulle pareti!', '#bfeaff', 1700); soffio(0.32, 1.4, 500, 3200); beep(262, 784, 0.5, 0.06, 'triangle'); buzz([20, 30, 40]); cheerT = 1.6; },
  turbo: () => { st.boost = Math.max(st.boost, 1.1); st.v = Math.max(st.v, 44); boostKick = 1; segna('parabolica', 120); beep(400, 1300, 0.3, 0.07, 'sawtooth'); buzz(22); cheerT = 1.2; },
  // off the wall of ice: up into the air, two turns on itself, and time holds its breath
  lancia: (verso, n) => { if (st.drift) sospendi(); st.gs = st.s; st.air = true; st.crest = false; st.flare = 0; st.tricked = true; st.hopY = Math.max(0.01, st.rampY); st.rampY = 0; st.hopV = 14.5; st.lancioU = verso; st.v = Math.max(st.v, 36); st.piro = { t: 0, T: 1.45, verso, giri: n % 3 ? 2 : 3 }; ACQUA.sotto(1); suona('salto', 0.7, 0.8); beep(300, 1250, 0.55, 0.06, 'triangle'); soffio(0.26, 0.9, 900, 4200); buzz(25); cheerT = 2; boostKick = Math.max(boostKick, 0.4); const w = carW; NEVE.neve(w.x, w.y + 0.2, w.z, 12, 4, 7, 1.1); },
  atterra: () => { const n = st.piro.giri; st.piro = null; ACQUA.sotto(0); st.boost = Math.max(st.boost, 1.0); boostKick = 1; st.v = Math.max(st.v, 42); suona('atterra', 0.6); soffio(0.24, 0.4, 2600, 700); buzz(30); st.shake = Math.max(st.shake || 0, 0.12); segna(n > 2 ? 'tripla' : 'piroetta', n > 2 ? 200 : 120); spighe(n > 2 ? 3 : 1); [784, 1047, 1319, 1568].slice(0, n + 1).forEach((f, i) => setTimeout(() => beep(f, f, 0.14, 0.05, 'triangle'), i * 70)); NEVE.neve(carW.x, carW.y + 0.2, carW.z, 10, 6, 3, 1.2); },
  esce: t => { flash('Discesa: ' + t.toFixed(1).replace('.', ',') + ' s', '#bfeaff', 1800); segna('bob', t < 10.4 ? 300 : t < 12 ? 200 : 100); [523, 659, 784].forEach((f, i) => setTimeout(() => beep(f, f, 0.15, 0.05, 'triangle'), i * 100)); },
  scricchiola: () => { suona('ghiaccio', 0.6, 0.72); for (const [t, f] of [[0, 1900], [140, 1400], [420, 2300], [520, 1100]]) setTimeout(() => { beep(f, f * 0.35, 0.05, 0.07, 'square'); soffio(0.10, 0.09, 5200, 1600); }, t); beep(58, 44, 0.9, 0.08, 'sine'); },
  rompe: () => { suona('ghiaccio', 0.85, 0.6); for (let i = 0; i < 6; i++) setTimeout(() => beep(1400 + Math.random() * 2200, 500, 0.08, 0.05, 'triangle'), i * 45); soffio(0.4, 0.8, 5200, 900); beep(82, 36, 0.5, 0.18, 'sine'); st.shake = Math.max(st.shake || 0, 0.4); buzz(70); flash('Si è svegliato!', '#d8f4ff', 1300); segna('mammut', 150); setTimeout(() => { if (!GIRO) return; /* (on its own course it trumpets as it rears up: DIS.parte) */ beep(196, 420, 0.35, 0.13, 'sawtooth'); beep(294, 640, 0.35, 0.05, 'square'); setTimeout(() => { beep(430, 250, 0.7, 0.12, 'sawtooth'); beep(650, 370, 0.65, 0.045, 'square'); }, 330); }, 260); cheerT = 1.6; } };
// the lake that breaks at the end of it: the mammoth that runs ahead, the slabs under the wheels, the cannonball and its wave (disgelo.js)
const DIS = {
  parte: () => { suona('mammut_voce', 0.85) || VITA.barrito(); },
  passo: (k, x, y, z) => { if (k <= 0) return; suona('mammut_passo', 0.8 * k, 0.92 + 0.16 * Math.random()) || suona('neve_tump', 0.6 * k, 0.6); if (k > 0.3) NEVE.neve(x, y, z, isMobile ? 2 : 4, 4, 4, 1.6); },
  stella: d => { suona('ghiaccio', 0.9, 0.55); suona('mammut_passo', 1, 0.7); buzz(30); },
  crepa: d => { suona('lago_crepa', 1) || (suona('ghiaccio', 1, 0.45), beep(70, 30, 0.9, 0.2, 'sine')); flash('Il lago si rompe!', '#bfe8ff', 1700); buzz([40, 30, 80]); cheerT = 1.2; },
  tonfo: (d, j) => { const k = clamp(1.2 - d / 120, 0.2, 1); suona('lago_tonfo', 0.85 * k, 0.86) || beep(90, 34, 0.4, 0.16 * k, 'sine'); },
  spezza: d => { suona('ghiaccio', 0.75 * clamp(1.2 - d / 110, 0.1, 1), 0.72 + 0.14 * Math.random()); },
  salta: (v, vmin) => { st.gs = st.s; st.air = true; st.flare = 0; st.tricked = false; st.hopY = Math.max(0.01, st.rampY); st.rampY = 0; st.hopV = v; st.crest = false; st.v = Math.max(st.v, vmin); soffio(0.10, 0.35, 900, 2600); },
  lastra: (n, fila) => { const f = intona(Math.min(n, 9) + 1, 60); suona('lago_canto', 0.62, f / 440) || beep(f, f * 0.6, 0.5, 0.05, 'sine'); suona('lago_tonfo', 0.55, 1.18) || beep(150, 60, 0.22, 0.12, 'sine'); buzz(18); segna('lastra', 10 + 10 * Math.min(n, 8)); if (st.tricked) { st.boost = Math.max(st.boost, 0.6); boostKick = 0.5; } if (n === 1) cheerT = 1.2; },
  bagna: () => { suona('tuffo', 0.9, 0.9) || soffio(0.34, 0.8, 3400, 300); suona('lago_tonfo', 0.5, 1.3); buzz(45); st.boost = 0; if (!invincibile()) st.v *= 0.82; flash('Brrr!', '#bfe8ff', 900); bagnaSchermo(0.45); },
  bomba: d => { suona('mammut_bomba', 1) || (suona('tuffo', 1, 0.5), beep(80, 30, 0.8, 0.22, 'sine')); flash('Bomba!', '#d8f4ff', 1300); buzz([60, 40, 60]); },
  lancia: (v, onda) => { DIS.salta(v, 40); soffio(0.28, 1.1, 500, 3800); st.boost = Math.max(st.boost, 0.9); boostKick = 1; cheerT = 2; buzz(35); if (onda) { segna('bomba', 200); bagnaSchermo(0.4); } acroAiuto(); },
  getto: d => { const k = clamp(1.3 - d / 90, 0, 1); suona('mammut_getto', 0.8 * k); suona('mammut_voce', 0.55 * k, 1.16); },
  arriva: (asciutto, n) => { if (!asciutto) return; segna('asciutte', 300); spighe(3); cheerT = 2.4; meta.ev('disgelo'); } };
// what lives under the Desert: the back one drives on, the head that throws one over the sandmen, the mouthful (verme.js)
let vermeOn = false; const VER = {
  sveglia: () => { suona('verme_sorge', 1) || rombo(2.4, 1); buzz([40, 30, 90]); flash('Si muove!', '#ffe0a8', 1300); cheerT = 1.4; },
  anello: n => { const f = intona(n, 55); suona('verme_scaglia', 0.5, f / 220) || beep(f, f * 0.97, 0.22, 0.05, 'triangle'); buzz(8); },
  sabbia: (s, u) => { const p = worldAt(s, u); polvere(p.x, roadY(s) + st.rampY + 0.2, p.z, 1, 2.4, 1.6, 0.8); },
  zolla: (s, u, h) => { const p = worldAt(s, u); polvere(p.x, roadY(s) + h, p.z, 1, 2.5, 1.5, 2.2); },
  lancia: bene => { DIS.salta(12.5, 42); suona('verme_lancio', 0.9) || soffio(0.28, 1.1, 420, 3200); st.boost = Math.max(st.boost, 2.3); boostKick = 1; cheerT = 2.2; buzz(35); if (bene) { segna('verme', 250); spighe(3); meta.ev('verme'); } acroAiuto(); },
  macchina: k => { if (k > 0.01) anello('mietitrice', 0.55 * k); }, ali: k => { if (k > 0.01) anello('libellula', 0.42 * k); }, rombo: k => { if (k > 0.01) anello('verme_sotto', 0.75 * k); },
  scia: () => { suona('verme_scia', 0.9) || rombo(1.6, 0.7); flash('Chi c\'è là sotto?', '#ffe0a8', 1600); buzz(40); },
  allarme: () => { suona('mietitrice_corno', 0.8) || [0, 260].forEach(t => setTimeout(() => { beep(311, 305, 0.2, 0.07, 'square'); beep(392, 386, 0.2, 0.05, 'square'); }, t)); },
  esce: d => { suona('verme_esce', 1) || rombo(2.2, 1); buzz([50, 30, 120]); },
  gnam: d => { suona('verme_gnam', 1) || (beep(90, 34, 0.5, 0.2, 'sine'), soffio(0.3, 0.6, 1200, 120)); flash('Gnam!', '#ffd45a', 1000); buzz(60); cheerT = 1.6; },
  rutto: d => { suona('verme_rutto', 1) || beep(120, 62, 0.55, 0.14, 'sawtooth'); flash('Burp!', '#ffe0a8', 900); },
  miglio: () => { collectMillet(car.position.clone().add(tv.set(0, 1, 0))); } };
// the sea of the Cambrian (cambriano.js): the plunge, the leaps out of the water
let cambOn = false; const TUFFO = {
  tuffo: vero => { cambSpruzzi('bolle', carW.x, carW.y + 0.5, carW.z, 40, 7, st.v * 0.7, st.h); if (!vero) return; suona('mare_tuffo', 0.9) || suona('tuffo', 0.7); buzz(30); segna('tuffomare', 60); cheerT = 1.4; const n = +localStorage.getItem('pulli_nuoto') || 0; if (n < 2) { localStorage.setItem('pulli_nuoto', n + 1); setTimeout(() => phase === 'race' && st.nuota && flash('Dito in giù: sali!', '#c9f4ff', 2000), 600); } },
  esce: (v, n) => { cambCerchio(carW.x, carW.z, 1); cambSpruzzi('gocce', carW.x, MAR.su, carW.z, 34, 5 + v * 0.35, st.v * 0.55, st.h); suona('mare_esce', clamp(0.40 + v * 0.018, 0.4, 0.8), 1.08 - v * 0.007) || suona('spruzzo', 0.6); buzz(16); },
  entra: (v, top, trick) => { cambCerchio(carW.x, carW.z, 1.15); cambSpruzzi('gocce', carW.x, MAR.su, carW.z, 40, 5 + v * 0.45, st.v * 0.4, st.h); cambSpruzzi('bolle', carW.x, MAR.su - 1, carW.z, 34, 6, st.v * 0.6, st.h); suona('mare_entra', clamp(0.34 + v * 0.022, 0.35, 0.8), clamp(1.20 - v * 0.014, 0.86, 1.15)) || suona('tuffo', 0.6); buzz(24); if (top > 5) segna('saltomare', 20 + Math.round(top) * 5); if (trick) { st.boost = Math.max(st.boost, 1.3); boostKick = 1; } },
  fondo: () => { suona('tonfo', 0.5, 0.8); }, riva: (h, n) => { if (n > 2) { segna('meduse', 250); cheerT = 2.4; } },
  boing: (n, centro, q, fig) => { suona('medusa', 0.66, intona(n, 64) / 261.63) || suona('boing', 0.6, 0.8 + 0.12 * n); if (centro) barra(n + 3, 0.26, 0.06); buzz(18); cheerT = 1.2; segna('medusa', 20 + 20 * n + (centro ? 20 : 0)); if (n === 3) meta.ev('meduse'); if (fig) { st.boost = Math.max(st.boost, 0.9); boostKick = 1; } },
  palla: n => { suona('trilo_chiude', 0.55, 0.95 + 0.1 * Math.random()); suona('trilo_botta', 0.60, 1.05, 0, 0.16); buzz(14); segna('trilobite', 30); }, strike: b => { suona('trilo_botta', 0.95, 0.88); segna('striketri', 120); stendi(b, b.mesh.position); }, sponda: () => { suona('trilo_botta', 0.20, 1.3); },
  gigante: k => { if (!k) { suona('gigante_passa', 0.85); return; } suona(k === 1 ? 'gigante_salta' : 'gigante_cade', k === 1 ? 0.75 : 0.95); buzz(k === 1 ? 20 : 45); if (k === 2 && !cambGiu()) bagnaSchermo(0.7); }, pancia: () => { segna('pancia', 100); cheerT = 1.6; }, sciame: () => { for (let i = 0; i < 5; i++) barra(i + 3, 0.20, i * 0.055); segna('sciame', 60); },
  pesce: q => { suona('pesce_verso', 0.55, q.k > 0.6 ? 0.9 : 1.35); },
  sotto: (k, mare) => { ACQUA.sotto(k); if (k) asciuga(); else if (mare && phase === 'race') bagnaSchermo(0.75); } };
function cambCura(dt) { const q = THEME === 'vita' && !GIRO; if (q && !cambOn && cambPronto()) cambOn = cambPosa(scene); else if (!q && cambOn) { cambVia(scene); cambOn = false; st.nuota = null; } if (!cambOn) return; cambTick(dt, T, st, bots, phase === 'race', TUFFO, () => { applyTimeK(dayK); dayKShown = dayK; }); const s = st.s; if (phase === 'race' && s > 1780 && s < 2560) { if (cambGiu()) anello('sotto_mare', 0.75); else if (s < 2030) anello('muro_mare', 0.85 * sstep(1790, 1915, s)); } }
// inside the cell of Evoluzione (cellula.js): a skin of water to go through, then everything is a little muffled; in the nucleus it echoes like in a cathedral. The staircase of glass plays the chords of the music, a note for each step that opens
let cellZ = 0, cellS = 0, cellP = -1; const cellV = [1, 1], ARPA = [0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 4, 5, 6, 7, 8, 9, 10];
function cellaCura() { const s = st.s, qui = THEME === 'vita' && !GIRO && phase === 'race' && s > 1380 && s < 1960, z = !qui || s < CEL_M[0] || s > CEL_M[1] ? 0 : s > NUC_M[0] && s < NUC_M[1] ? 2 : 1;
  if (z !== cellZ) { if (qui && Math.abs(s - cellS) < 20 && (!z || !cellZ)) { suona('cella_pelle', z ? 0.72 : 0.60, z ? 1 : 1.14); bagnaSchermo(z ? 0.35 : 0.2); buzz(18); } cellZ = z; if (eng?.uwLP) { eng.uwLP.frequency.setTargetAtTime([20000, 4200, 7000][z], AC.currentTime, 0.14); eng.ecoW?.gain.setTargetAtTime([0, 0.10, 0.30][z], AC.currentTime, 0.2); } }
  if (!qui) { cellS = s; cellP = -1; return; }
  let k = 0, l = 0; for (const [m, u, , g] of CELLA_MITI) { const d = Math.hypot(s + 6 - m, u), q = g * Math.max(0, 1 - d / 120) ** 2; k += q; l -= q * Math.sign(u); } if (k > 0.004) anello('mito_batte', Math.min(0.85, k * 1.1), { pan: clamp(l / k * 0.55, -0.6, 0.6) });
  const p = cellulaPasso(); if (p !== cellP) { if (p >= 0 && p === cellP + 1) { const d = Math.abs(s - CELLA_FILO) / 150; if (d < 1) suona('filo_passo', 0.62 * (1 - d) ** 1.5, p & 1 ? 1 : 1.122, -cellulaLato(p)); } cellP = p; }
  for (const i of [0, 1]) { const v = cellulaPoro(i); if (v < 0.94 && cellV[i] >= 0.94 && s < NUC_M[i] + 4) suona('fiore_apre', 0.62, i ? 1.06 : 1); cellV[i] = v; }
  const a = CELLA_SCALA, n = Math.floor((s - a[0]) / a[1]); if (n >= 0 && n < a[2] && s - cellS > 0 && s - cellS < 20 && Math.floor((cellS - a[0]) / a[1]) < n) suona('arpa_vetro', 0.40 - 0.006 * ARPA[n], intona(ARPA[n], 60) / 523.25, n & 1 ? 0.3 : -0.3); cellS = s; }
function vermeCura() { const q = THEME === 'deserto' && !GIRO; if (q && !vermeOn && vermePronto()) vermeOn = vermePosa(scene); else if (!q && vermeOn) { vermeVia(scene); vermeOn = false; } }
// the pirouette of the snow course: how far it has turned, how slowly time runs meanwhile
const piroGiro = p => { const q = clamp(p.t / p.T, 0, 1); return p.verso * p.giri * Math.PI * 2 * q * q * (3 - 2 * q); }, piroLento = () => { if (!st.piro) return 1; const q = st.piro.t / st.piro.T; return 1 - 0.56 * sstep(0.04, 0.24, q) * sstep(1.0, 0.74, q); }; let piroCam = 0, golCam = 0;
function neveCura(dt) {
  if (st.piro) { const p = st.piro; p.t += dt; if (phase !== 'race' || st.fly || st.glide) { st.piro = null; ACQUA.sotto(0); } else if (!st.air && p.t > 0.1) NEVE.atterra(); else { st.lancioU = p.verso * lerp(0.6, 9.5, sstep(0.22, 0.72, p.t / p.T)); if (Math.random() < dt * 26) emit(carW.clone().add(new THREE.Vector3((Math.random() - .5) * 2.4, 0.2 + Math.random(), (Math.random() - .5) * 2.4)), new THREE.Vector3((Math.random() - .5) * 2, 0.4 - Math.random(), (Math.random() - .5) * 2).addScaledVector(fwd, st.v * 0.55), 0xf4fbff, 0.34, 1.0, true, 3, true); } }
  if (THEME !== 'neve' || GIRO) { if (neveOn) { neveVia(scene); neveOn = false; } geloN = 0; return; } if (!neveOn && nevePronta()) neveOn = nevePosa(scene);
  const corre = phase === 'race', lastra = st.bz && st.bz.posa && st.bz.su, su = !corre || st.fly || st.glide ? 0 : lastra ? 1 : st.air ? 0 : geloK(st.s); geloN = lerp(geloN, su, 1 - Math.exp(-dt * (su > geloN ? 14 : 8))); if (geloN < 0.01) geloN = 0;
  if (lastra) { const p = st.bz.su, l = p.w / 2 - 0.9; if (Math.abs(st.u - p.u) > l) { st.u = p.u + Math.sign(st.u - p.u) * l; st.uv *= 0.3; } } // it never slides off the slab by itself
  if (geloN > 0.4 && (!st.air || lastra)) { geloT -= dt; if (geloT <= 0) { geloT = 0.26; soffio(0.05 + 0.012 * Math.min(8, Math.abs(st.uv)), 0.34, 4600 - 160 * Math.abs(st.uv), 2600); } if (Math.random() < dt * (2 + 3.2 * Math.min(8, Math.abs(st.uv)))) emit(carW.clone().addScaledVector(left, -Math.sign(st.uv || 1) * 1.0).addScaledVector(fwd, -1).add(tv.set(0, 0.15, 0)), new THREE.Vector3(0, 1.6 + Math.random() * 1.6, 0).addScaledVector(left, st.uv * 0.5).addScaledVector(fwd, st.v * 0.6), 0xe8f7ff, 0.45, 0.5, false, 9); }
  if (neveOn) neveTick(dt, st, bots, corre, car, camera.position, innerHeight * renderer.getPixelRatio() / (2 * Math.tan(camera.fov * Math.PI / 360)), sstep(0.48, 0.64, dayK), NEVE); }
// the book that writes itself: the course "Claudy" (libro.js)
let libroOn = false, scottaT = 0, scrT = 0; const nota = (f, d = 0.2, v = 0.05, t = 0) => setTimeout(() => { beep(f, f, d, v, 'triangle'); beep(f * 2, f * 2, d * 0.7, v * 0.35, 'sine'); }, t), fumo = (n, c, su = 2, k = 1) => { for (let i = 0; i < n; i++) emit(carW.clone().add(new THREE.Vector3((Math.random() - .5) * 1.6, 0.6 + Math.random(), (Math.random() - .5) * 1.6)), new THREE.Vector3((Math.random() - .5) * 2, su * (0.5 + Math.random()), (Math.random() - .5) * 2).addScaledVector(fwd, st.v * 0.7), c[i % c.length], (0.5 + Math.random() * 0.4) * k, 0.7, false, -1); };
const LIB = { sole: () => sunDir, voce: t => sayAloud(t, 'f', 0.9), sposta: d => { st.u += d; },
  scrive: () => { for (let i = 0; i < 4; i++) setTimeout(() => soffio(0.035, 0.11, 3200 + 900 * (i % 2), 5600), i * 120); },
  bivio: i => { flash(i ? '← Drago    Stelle →' : '← Mare    Bosco →', '#fff3d6', 2600); LIB.voce(i ? 'Il drago, oppure le stelle?' : 'Il mare, oppure il bosco?'); nota(523, 0.18, 0.05); nota(659, 0.18, 0.05, 160); buzz(15); },
  scelto: (i, v) => { soffio(0.26, 0.7, 1400, 5200); [[523, 659, 784, 1047], [440, 554, 659, 880], [294, 370, 440, 587], [587, 740, 880, 1175]][i * 2 + v].forEach((f, k) => nota(f, 0.24, 0.045, k * 80)); buzz(20); cheerT = 1.4; },
  lettera: (p, t, tutte) => { const n = t.replace(/[^A-Z]/g, '').length; nota([523, 587, 659, 784, 880, 1047][Math.max(0, n - 1)], 0.4, 0.07); for (let i = 0; i < 6; i++) emit(p.clone(), new THREE.Vector3((Math.random() - .5) * 6, 2 + Math.random() * 3, (Math.random() - .5) * 6).addScaledVector(fwd, st.v * 0.6), 0xffd45a, 0.45, 0.6, true, 5, true); flash(t, '#ffd45a', 1500); segna('sigillo', 100); buzz(18); if (tutte) setTimeout(() => { segna('claudy', 1000); meta.ev('claudy'); spighe(12); cheerT = 2.5; [523, 659, 784, 1047, 1319].forEach((f, k) => nota(f, 0.3, 0.06, k * 90)); }, 500); },
  barca: () => { st.v *= 0.8; st.shake = Math.max(st.shake || 0, 0.15); soffio(0.2, 0.3, 4200, 1200); beep(260, 120, 0.2, 0.08, 'triangle'); buzz(16); flash('Barchetta travolta!', '#d8f4ff', 900); },
  balena: () => { if (suona('balena1', 0.62, 1.12)) suona('balena2', 0.46, 1.1, 0, 1.3); else [[196, 262, 0], [175, 311, 700], [233, 147, 1500]].forEach(([a, b, t]) => setTimeout(() => { beep(a, b, 1.0, 0.07, 'sine'); beep(a * 1.5, b * 1.5, 0.9, 0.025, 'triangle'); }, t)); soffio(0.2, 1.2, 700, 2600); LIB.voce('Una balena di carta!'); },
  tonfo: d => { const k = clamp(1 - d / 130, 0.2, 1); beep(82, 38, 0.36, 0.2 * k, 'sine'); soffio(0.32 * k, 0.4, 1500, 260); st.shake = Math.max(st.shake || 0, 0.32 * k); buzz(30); },
  pagina: () => { suona('pagina', 0.9, 0.42); soffio(0.42, 1.9, 700, 3600); setTimeout(() => soffio(0.3, 1.5, 3600, 900), 900); setTimeout(() => LIB.voce('Capitolo secondo.'), 700); },
  soffia: () => { soffio(0.4, 1.1, 420, 2600); beep(110, 60, 0.9, 0.12, 'sawtooth'); },
  scotta: () => { if (scottaT > 0 || invincibile() || speedT > 0 || parato()) return; scottaT = 1.6; if (st.drift) sospendi(); st.v *= 0.74; st.boost = 0; st.shake = Math.max(st.shake || 0, 0.2); flash('Scottato!', '#ff9a3c', 1000); soffio(0.25, 0.8, 5200, 1400); beep(700, 240, 0.3, 0.07, 'sawtooth'); buzz(30); for (const t of [0, 180, 360, 540, 720]) setTimeout(() => phase === 'race' && fumo(2, [0xff8a2a, 0xffc24a], 3), t); setTimeout(() => fumo(4, [0x9a948c], 2, 1.6), 950); },
  luna: () => { [659, 587, 523, 440].forEach((f, k) => nota(f, 0.4, 0.045, k * 190)); LIB.voce('Buonanotte, luna.'); },
  razzo: () => { soffio(0.32, 1.8, 500, 1900); beep(90, 220, 1.2, 0.06, 'sawtooth'); }, cade: d => { const k = clamp(1 - d / 130, 0.25, 1); nota(1047, 0.3, 0.06 * k); nota(1568, 0.3, 0.05 * k, 90); },
  stella: () => { st.boost = Math.max(st.boost, 1.4); st.v = Math.max(st.v, 42); boostKick = 1; cheerT = 1.5; segna('cadente', 150); spighe(2); beep(400, 1400, 0.32, 0.07, 'triangle'); buzz(22); },
  briciole: (p, w) => { scrT -= 1; if (scrT <= 0) { scrT = 9; soffio(0.10 * clamp(1 - Math.abs(st.s + 30 - lastG(p)) / 160, 0.2, 1), 0.16, 900 + 500 * Math.abs(w), 1500); emit(p.clone().add(new THREE.Vector3((Math.random() - .5) * 5, 0.2, 0)), new THREE.Vector3(-w * 6, 2 + Math.random() * 2, (Math.random() - .5) * 4), 0xe9a7a7, 0.5, 0.7, false, 9); } },
  puntino: (k, n) => { nota([523, 587, 659, 698, 784, 880, 988][n - 1], 0.32, 0.075); suona('pagina', 0.28, 1.8); segna('puntino', 20 * n); buzz(12); }, // join the dots (libro_puntini.js)
  disegno: tutti => { [523, 659, 784, 1047, 1319].forEach((f, k) => nota(f, 0.42, 0.065, k * 85)); suona('pagina', 0.7, 1.1); segna(tutti ? 'capolavoro' : 'disegno', tutti ? 500 : 200); spighe(tutti ? 5 : 2); st.boost = Math.max(st.boost, 1.2); boostKick = 1; cheerT = 2.6; buzz([15, 20, 30]); if (tutti) meta.ev('disegno'); },
  cancella: () => { soffio(0.4, 0.5, 800, 2200); colpito('Cancellato!', 1.1, 0.5); } }, lastG = () => st.s + 30;
// the dinner with a mystery: the course "villa" (villa.js)
const CASA = { // Cena con delitto: the burners of the stove, the sheet from the attic (villa_salti.js)
  vampa: k => { soffio(0.10 * k, 0.5, 260, 1500); [0, 70, 140].forEach(t => setTimeout(() => beep(2600, 1500, 0.02, 0.022 * k, 'square'), t)); },
  scotta() { if (invincibile()) return; if (st.drift) endDrift(); st.v *= 0.70; st.boost = 0; st.hopV = 6; st.hopY = Math.max(st.hopY, 0.05); st.air = true; st.crest = true; st.shake = 0.2; meta.ev('hurt'); buzz(35); beep(520, 1500, 0.16, 0.09, 'sawtooth'); soffio(0.26, 0.5, 3200, 500); squawk(true); flash('Scotta!', '#ff9a4a'); for (let k = 0; k < 6; k++) emit(carW.clone(), new THREE.Vector3((Math.random() - .5) * 3, 3 + Math.random() * 2, (Math.random() - .5) * 3), 0xffa040, 0.8, 0.6, true, 2); },
  caldo() { st.boost = Math.max(st.boost, 0.7); boostKick = 0.7; beep(200, 560, 0.26, 0.07, 'triangle'); soffio(0.14, 0.5, 400, 1900); buzz(14); segna('fornello', 60); },
  cala: k => { suona('catena', 0.45 * k, 1.5) || beep(700, 300, 0.10, 0.03 * k, 'square'); },
  clang: k => { suona('ferro', 0.8 * k, 0.9 + Math.random() * 0.15) || beep(1400, 500, 0.12, 0.05 * k, 'square'); buzz(k > 0.6 ? 12 : 0); },
  alabarda() { if (invincibile()) return false; if (st.drift) sospendi(); st.v *= 0.76; st.boost = 0; st.shake = 0.22; meta.ev('hurt'); buzz([40, 20, 20]); suona('ferro', 0.9, 1.25) || beep(1800, 700, 0.12, 0.08, 'square'); beep(300, 120, 0.16, 0.08, 'triangle'); squawk(true); flash('Clang!', '#e8eef6'); for (let k = 0; k < 6; k++) emit(carW.clone(), new THREE.Vector3((Math.random() - .5) * 6, 3 + Math.random() * 3, (Math.random() - .5) * 6), 0xfff0c0, 0.5, 0.4, true, 9); return true; },
  schivata(n, tutte) { segna(tutte ? 'armature' : 'alabarda', tutte ? 300 : 40); beep(900 + n * 90, 1300 + n * 90, 0.07, 0.035, 'triangle'); if (tutte) { cheerT = 2.6; st.boost = Math.max(st.boost, 1); boostKick = 1; } },
  lente() { suona('lente', 0.8) || beep(400, 1200, 0.4, 0.07, 'sine'); beep(320, 960, 0.35, 0.06, 'triangle'); cheerT = 2.8; st.boost = Math.max(st.boost, 1.2); boostKick = 1; buzz([15, 20, 30]); segna('lente', 120); },
  lenzuolo() { cheerT = 2.6; soffio(0.24, 0.9, 500, 2600); beep(300, 700, 0.6, 0.05, 'triangle'); buzz([20, 30, 20]); segna('lenzuolo', 100); },
  // the story (villa_storia.js): the Count snores in his bed, a sneeze wakes him, he hides under the quilt, everybody claps; who is in the wardrobe of the attic
  russa: k => { suona('russo', 0.7 * k, 0.96 + Math.random() * 0.08) || soffio(0.10 * k, 0.9, 300, 700); },
  sveglia() { suona('etciu', 0.95) || squawk(false); buzz([20, 30, 30]); setTimeout(() => suona('sussulto', 0.6), 420); },
  nasconde() { suona('lenzuolo', 0.55, 1.5) || soffio(0.16, 0.3, 2200, 700); suona('strillo', 0.45, 1.25); buzz(16); },
  applauso() { durata('folla', 2.6, 0.5); suona(['brindisi1', 'brindisi2', 'brindisi3'], 0.6); flash('Il Conte è sveglio!', '#ffe08a', 1300); },
  // what one drives into (villa_salti.js): the ring of silver that shuts and opens, the tins, the glasses that ring in tune, the violet draught that makes one tiny
  posate(chiude, k) { suona('posate', 0.8 * k, chiude ? 0.9 : 1.15) || [0, 40, 80, 125].forEach((t, i) => setTimeout(() => beep(chiude ? 5200 - i * 700 : 3000 + i * 800, chiude ? 2400 : 5600, 0.09, 0.035 * k, 'triangle'), t)); if (chiude) { setTimeout(() => suona('ferro', 0.35 * k, 1.35), 300); setTimeout(() => suona('risatina', 0.6 * k), 520); } },
  raggiera() { segna('raggiera', 80); for (let i = 0; i < 6; i++) nota(intona(i, 76), 0.55, 0.04, i * 55); st.boost = Math.max(st.boost, 0.7); boostKick = Math.max(boostKick, 0.7); cheerT = 1.4; buzz(18); },
  latta: k => { if (k > 0.03) suona('latta', 0.75 * k, 0.85 + Math.random() * 0.4) || beep(900 + Math.random() * 900, 420, 0.09, 0.05 * k, 'square'); },
  botto() { suona('schianto', 0.5, 1.5); for (const [t, k] of [[0, 1], [60, 0.8], [130, 0.9], [210, 0.6]]) setTimeout(() => CASA.latta(k), t); segna('botto', 150); st.boost = Math.max(st.boost, 0.9); boostKick = 1; cheerT = 2; buzz([30, 20, 20, 20, 15]); spighe(3); },
  cristallo(i) { const f = intona(i, 79); nota(f, 1.1, 0.085); nota(f * 2.76, 0.5, 0.018); nota(f * 5.4, 0.2, 0.008); segna('calice', 20); buzz(8); }, cincin() { suona(['brindisi1', 'brindisi2', 'brindisi3'], 0.6); segna('cincin', 120); cheerT = 2; spighe(1); },
  piccolo() { suona('rimpicciolisce', 0.8) || [0, 90, 180, 270, 360].forEach((t, i) => setTimeout(() => beep(980 - i * 150, 700 - i * 130, 0.10, 0.07, 'triangle'), t)); suona('spruzzo', 0.5, 1.3); flash('Rimpicciolito!', '#d3b0ff', 1200); segna('piccolo', 60); buzz([12, 20, 12, 20, 12]); for (let k = 0; k < 6; k++) emit(carW.clone(), new THREE.Vector3((Math.random() - .5) * 5, 2.5 + Math.random() * 2.5, (Math.random() - .5) * 5), 0xb070ff, 0.5, 0.6, true, 8); },
  passatoia() { soffio(0.16, 0.9, 500, 1500); segna('passatoia', 60); buzz(14); }, legno: k => { suona('legno', 0.55 * k, 0.8 + Math.random() * 0.3) || beep(260, 120, 0.08, 0.05 * k, 'triangle'); },
  finto(n) { suona('smascherato', 0.75, 1.1) || soffio(0.2, 0.4, 2200, 700); suona('tonfo', 0.5, 1.2); setTimeout(() => suona('risatina', 0.55, 0.94 + Math.random() * 0.14), 560); flash(n === 'manichino' ? 'Un manichino!' : 'Un attaccapanni!', '#ffe08a', 1200); segna('finto', 50); cheerT = 1.6; buzz([16, 20, 16]); },
  grande() { setTimeout(() => flash('Di nuovo grande!', '#ffe08a', 1200), 250); },
  armadio() { suona('cigolio', 0.6, 1.25) || suona('porta', 0.7); setTimeout(() => suona('sussulto', 0.7, 1.12) || squawk(false), 480); buzz([20, 30, 30]); },
  // the photographs of the guests; the clues (one low note of a piano for each, a little higher every time) with the red strokes on the photograph; the ghost that runs away; and who was under the sheet
  scatto: i => { suona('scatto', 0.6, 0.98 + 0.03 * i) || beep(2400, 1200, 0.03, 0.05, 'square'); }, croce: i => { soffio(0.16, 0.10, i ? 3600 : 2600, i ? 1500 : 1000); suona('pagina', 0.35, 1.7 + 0.2 * i); },
  indizio(n, tutti) { const f = intona(n - 1, 48); nota(f, 1.1, 0.10); nota(f * 2, 0.7, 0.03, 20); suona('indizio', 0.5); buzz([12, 30, 12]); segna(tutti ? 'indizi' : 'indizio', tutti ? 300 : 80); st.boost = Math.max(st.boost, 0.5); boostKick = Math.max(boostKick, 0.5); if (tutti) { meta.ev('indizi'); cheerT = 2.6; spighe(3); } }, perso() { beep(260, 150, 0.22, 0.05, 'triangle'); },
  fugge() { suona('strillo', 0.55, 1.35) || squawk(false); suona('lenzuolo', 0.5, 1.25); }, chi: t => flash(t, '#ffe9b8', 2000),
  smaschera(ok, t) { suona('smascherato', 0.9, 0.9) || suona('lenzuolo', 0.8, 0.9); flash(t, ok ? '#ffd65c' : '#ffffff', 2200); if (ok) { [0, 1, 2, 3].forEach(i => nota(intona(i + 2), 0.5, 0.06, i * 80)); durata('folla', 2.2, 0.55); segna('colpevole', 400); meta.ev('colpevole'); spighe(4); st.boost = Math.max(st.boost, 1.3); boostKick = 1; cheerT = 2.8; buzz([20, 30, 40]); } else { suona('sussulto', 0.7); segna('smascherato', 100); buzz(18); } } };
// the battle of the eggs in the neon town (arena.js): what the game lends it
const UOVA = () => goalSec === 202; let arenaOn = false; const ARENA = { get st() { return st; }, get car() { return car; }, get carW() { return carW; }, get bots() { return bots; }, suona: (n, v, r) => suona(n, v, r) || beep(1100, 320, 0.05, 0.07 * v, 'square'),
  scintille: (p, c) => { for (let k = 0; k < 10; k++) emit(p, new THREE.Vector3((Math.random() - .5) * 7, 1 + Math.random() * 4, (Math.random() - .5) * 7), k % 2 ? c : 0xffffff, 0.5, 0.6, false, 9); },
  preso: n => { cheerT = Math.max(cheerT, 1.6); buzz(16); beep(660 + 40 * Math.min(n, 10), 990 + 60 * Math.min(n, 10), 0.14, 0.06, 'triangle'); }, arrivato: () => { chirp(); }, uovo: () => { suona('nascita', 0.5, 1.2) || beep(500, 900, 0.18, 0.06, 'triangle'); beep(784, 1175, 0.2, 0.05, 'triangle'); buzz(12); },
  spinta: () => { st.boost = Math.max(st.boost, 0.8); boostKick = 0.8; suona('turbo', 0.6, 1.1) || beep(400, 1200, 0.3, 0.06, 'triangle'); buzz(12); }, senza: () => { suona('strido', 0.6); buzz([30, 30, 60]); }, dorato: () => { flash("L'uovo d'oro: due pulcini!", '#ffd23f', 1300); cheerT = 2.4; suona('oro_preso', 0.9) || [784, 988, 1319, 1568].forEach((f, i) => setTimeout(() => beep(f, f, 0.18, 0.06, 'triangle'), i * 80)); buzz([20, 30, 40]); },
  oro: () => { flash("L'uovo d'oro è in cima!", '#ffd23f', 1700); if (!suona('oro_su', 0.8)) { beep(523, 1047, 0.5, 0.05, 'triangle'); setTimeout(() => beep(784, 1568, 0.6, 0.04, 'sine'), 160); } }, capo: mio => { flash(mio ? 'Sei in testa!' : 'Ti hanno superato!', mio ? '#ffd23f' : '#ff9a8a', 1200); if (mio) { suona('in_testa', 0.8) || beep(660, 1320, 0.3, 0.05, 'triangle'); durata('folla', 1.6, 0.4); } else suona('superato', 0.7); },
  ultimi: () => { flash('Ultimi 20 secondi!', '#ffb347', 1500); if (music) music.setRate(1.1); beep(880, 880, 0.12, 0.06, 'square'); setTimeout(() => beep(880, 880, 0.12, 0.06, 'square'), 180); }, tic: n => beep(n > 3 ? 740 : 988, n > 3 ? 740 : 988, 0.10, 0.07, 'square'),
  tiraMe: b => throwEggAt(b), semina: b => spargiSemi(b, -1), tira: (b, q, rosso, dir = 1) => { const m = pezzo(rosso ? 'rosso' : 'uovo'); scene.add(m); eggs.push({ m, da: b, s: b.s + dir * 3, u: b.u, uV: 0, t: 0, corsia: !rosso, v: dir > 0 ? b.v + 30 : -24, y: 1.4, vy: 3, h: b.mesh.position.y + 0.7, life: rosso ? 6 : 3.5, dir, target: rosso ? q : null, red: rosso, trail: 0 }); },
  fine: posto => { phase = 'gioco'; if (st.drift) endDrift(); if (frenzyT > 0) endFrenzy(); st.boost = speedT = magnetT = ibiscoT = 0; $('hud').classList.remove('racing'); suona('sirena', 0.9) || beep(988, 494, 0.7, 0.10, 'square'); durata('folla', 5, 0.7); if (music) { music.setRate(1); music.duck(0.6); } cheerT = posto < 3 ? 4 : 1; if (!suona(posto === 1 ? 'traguardo' : 'arrivati', 0.6, 1, 0, 0.3) && posto === 1) [523, 659, 784, 1047].forEach((f, i) => setTimeout(() => beep(f, f, 0.24, 0.09, 'triangle'), 400 + i * 130)); },
  premio: n => meta.premio(n), ancora: () => { if (music) music.duck(1); daCapo(); }, menu: () => { if (music) music.duck(1); resetRace(false); } };
function arenaCura(dt) { const qui = THEME === 'arena' && !GIRO; if (!qui && !arenaOn) return; const su = arena.cura(dt, T, qui); if (qui && su) { arena.tick(dt, phase, introT - 3.4, raceT); if (!arenaOn) { setStanza(arena.luce()); applyTimeK(dayK); dayKShown = dayK; } } if (arenaOn && !su) setStanza(null); arenaOn = su; }
let villaOn = false; function villaCura(dt) { if (THEME !== 'villa' || GIRO) { if (villaOn) { villaVia(); villaOn = false; setStanza(null); } return; } if (!villaOn && villaPronta()) villaOn = villaPosa(scene); if (villaOn) { villaTick(dt, T, st, bots, phase === 'race' && !st.fly); setStanza(villaLuce()); applyTimeK(dayK); dayKShown = dayK; } }
// the sweets course «Marzapane» (dolci.js)
const DOLCE = { nota, suona, anello, soffio, beep, emit, segna, spighe, flash, buzz, fumo, voce: t => sayAloud(t, 'f', 0.9), sposta: d => { st.u += d; }, evento: n => meta.ev?.(n), scotta: () => LIB.scotta(), protetta: () => invincibile() || speedT > 0, dono: () => { const gia = rolling(); startRoll(); return rolling() && !gia; }, kart: () => meta.kartId(),
  turbo: (k = 1.2, v = 42) => { st.boost = Math.max(st.boost, k); st.v = Math.max(st.v, v); boostKick = 1; cheerT = 1.4; beep(400, 1400, 0.32, 0.07, 'triangle'); buzz(22); }, rallenta: (k = 0.75) => { if (st.drift) sospendi(); st.v *= k; st.boost = 0; }, scossa: k => { st.shake = Math.max(st.shake || 0, k); buzz(20); },
  salta: (v, h = 0.3, vel = 33) => { st.gs = st.s; st.air = true; st.flare = 0; st.tricked = false; st.hopY = h; st.rampY = 0; st.hopV = v; st.crest = true; st.v = Math.max(st.v, vel); } };
let dolciOn = false; function dolciCura(dt) { if (THEME !== 'dolci' || GIRO) { if (dolciOn) { dolciVia(scene); dolciOn = false; setFiaba(null); } return; } if (!dolciOn && dolciPronta()) dolciOn = dolciPosa(scene); if (dolciOn && dolciTick(dt, T, st, bots, phase, car, camera, DOLCE)) { setFiaba(...dolciLuce()); applyTimeK(dayK); dayKShown = dayK; } }
// the city that folds (capovolta.js)
let capoOn = false; function capoCura(dt) { if (THEME !== 'capovolta' || GIRO) { if (capoOn) { capoVia(scene); capoOn = false; setFiaba(null); } return; } if (!capoOn && capoPronta()) capoOn = capoPosa(scene); if (capoOn && capoTick(dt, T, st, bots, phase, car, camera, CAPOV, { introT, raceT, sGoal })) { setFiaba(...capoLuce()); applyTimeK(dayK); dayKShown = dayK; if (capoRiflette()) rispecchia(); } }
const intona = (i, da = 72) => { const L = (music && music.accordo && music.accordo() || [0, 4, 7]).map(c => da + ((c - da) % 12 + 12) % 12).sort((a, b) => a - b), n = L.length; return 440 * Math.pow(2, (L[((i % n) + n) % n] + 12 * Math.floor(i / n) - 69) / 12); }; // the i-th note of the chord that is being played now, from that height up
// the postwoman of the Gran Tour (postina.js)
const LETTERA = { arriva: () => { suona('richiamo', 0.5, 0.72); suona('richiamo', 0.4, 0.66, 0, 0.5); }, srotola: () => suona('vela', 0.75, 0.72), tocca: () => { suona('tonfo', 0.5, 0.75); buzz(16); }, passa: (i, b) => suona('varco', 0.3, 0.9, clamp((st.u - b.u) * 0.06, -0.6, 0.6)), tuffo: (i, u) => { suona('tuffo', 0.55, 0.9); suona('vela', 0.5, 1.25); buzz(22); if (Math.abs(u) < 2.5) { suona('post_timbro', 1, 0.64); segna('timbrato', 120); for (let k = 0; k < 3; k++) nota(intona(i % 3 + k), 0.4, 0.04, 90 + 85 * k); DOLCE.turbo(0.9, 44); cheerT = 1.4; } },
  fenice: k => { // (Gran Tour, the volcano: the phoenix of giro.js. It comes out of the lava, it opens its wings with a call in tune with the music, it goes away along the road and pulls along whoever is behind its tail, the crater answers: first the light, then the sound)
    if (k === 1) { suona('fenice_esce', 0.85, 1, 0.45); buzz(26); return; } if (k === 2) { const f = [0, 1, 2, 3].map(i => intona(i, 78)).reduce((a, b) => Math.abs(Math.log(b / 925)) < Math.abs(Math.log(a / 925)) ? b : a); suona('fenice_grido', 0.72, f / 925, 0.30); return; }
    if (k === 4) { suona('fenice_botto', 0.9, 1, 0, 0.28); buzz(40); return; } suona('vela', 0.6, 0.62); suona('varco', 0.6, 0.66); if (Math.abs(st.u - 1.5) < 4.6 && !(st.spin > 0)) { segna('fenice', 150); meta.ev('fenice'); DOLCE.turbo(1.1, 46); cheerT = 1.6; for (let i = 0; i < 4; i++) nota(intona(i), 0.34, 0.04, 70 * i); } },
  faro: k => { if (k === 1) suona('gabbiano1', 0.34, 1, -0.3); else { suona('nave', 0.36, 0.84, 0.45); for (let i = 0; i < 3; i++) nota(intona(i, 76), 0.5, 0.028, 420 + 150 * i); } }, // (Gran Tour, the coast: its lamp is seen turning; then its light stops and opens on the road, and far away the fog horn answers)
  ricordo: i => { suona('stellina', 0.32, 0.74 + 0.07 * i, i % 2 ? 0.45 : -0.45); for (let k = 0; k < 3; k++) nota(intona(i + k, 74), 0.8, 0.03, 75 * k); }, // (the avenue of the memories: each slab of ice that lights up is one step higher of the chord that is being played, from its own side)
  albero: k => suona(k === 1 ? 'albero_volo' : 'albero_passa', k === 1 ? 0.8 : 0.9) }; // (the cockatiels of the great fig tree: they leave it all together, they go by under its arches) (Gran Tour: the giant letters, giro.js; whoever goes through the very middle of the stamp cancels it)
// (Gran Tour, the village in the snow: the bell of the little church while one arrives, and everything that echoes for a moment under the arch of the post office)
let borgoS = 0, borgoE = 0; function borgoCura() { const s = st.s, p = borgoS; borgoS = s; if (!GIRO || phase !== 'race' || Math.abs(s - p) > 30) return; if (s > 1000 && s < 1290) { const k = sstep(1030, 1110, s) * sstep(1280, 1215, s); if (k > 0) anello('mare', 0.5 * k, { rate: 0.88, pan: -0.3, chiave: 'scogliera' }); for (const [m, n, v, q] of [[1016, 'gabbiano2', 0.26, 0.5], [1128, 'gabbiano1', 0.36, -0.4], [1188, 'gabbiano2', 0.30, 0.2]]) if (m > p && m <= s) suona(n, v, 1, q); if (luceFaro.k > 0.5 && luceFaro.s > p && luceFaro.s <= s && Math.abs(st.u - luceFaro.u) < 5.2 && st.hopY < 11) { segna('lucefaro', 120); meta.ev('lucefaro'); cheerT = 1.4; for (let i = 0; i < 4; i++) nota(intona(i), 0.34, 0.04, 70 * i); } } /* (under the lighthouse: the waves against the cliff, the gulls; who goes through the circle of its light) */ for (const [m, v] of [[3556, 0.26], [3592, 0.36], [3628, 0.46], [3664, 0.34]]) if (m > p && m <= s) suona('campana', v, 0.78, 0.5); if (1926 > p && 1926 <= s) suona('albero_foglie', 0.8); if (s > 2120 && s < 2460) { let k = 0, q = 0; for (const [m, f] of [[2262, 0.62], [2306, 1], [2366, 0.62]]) { const l = st.u + 19, d = Math.hypot(m - s, l), v = f / (1 + (d / 26) ** 2); k += v; q += v * l / d; } anello('lava', 0.95 * Math.min(1, k), { rate: 0.92, pan: 0.8 * q / k, chiave: 'colata' }); } /* (between the pipes of basalt: the three falls of lava, on the right) */
  const e = s > 3699 && s < 3726 ? 0.36 : s > 3106 && s < 3130 ? 0.34 : s > 2982 && s < 3106 ? 0.20 : s > 2174 && s < 2404 ? 0.24 : s > 1940 && s < 1982 ? 0.15 : 0, da = borgoE; if (e === da) return; borgoE = e; if (eng?.ecoW) eng.ecoW.gain.setTargetAtTime(e, AC.currentTime, e > da ? 0.06 : 0.22); /* (and in the desert the gorge, with its arch) */ if (e === 0.20 && !da) soffio(0.10, 2.6, 260, 760); else if (e === 0.24) soffio(0.13, 2.4, 150, 430); else if (e > 0.3) suona('varco', 0.6, 0.74); else if (da > 0.3) suona('varco', 0.34, 0.92); }
const POSTA = { ...DOLCE, arriva: e => { suona('post_drin', 0.62, 1, e * 0.55); const k = +localStorage.getItem('pulli_posta') || 0; if (k < 3) { localStorage.setItem('pulli_posta', k + 1); flash('Arriva la posta: raggiungila!', '#ffd76a', 1700); } }, persa: () => suona('post_drin', 0.26, 0.92),
  presa: () => { segna('francobollo', 120); meta.ev('francobollo'); suona('spiga', 0.5); cheerT = 1.4; buzz(24); DOLCE.turbo(0.7, 42); },
  timbro: (n, tutti) => { suona('post_timbro', 0.8); buzz(18); for (let k = 0; k < 3; k++) nota(intona(n - 1 + k), 0.34, 0.036, 40 + 80 * k); if (tutti && phase === 'race') { flash('Giro completo!', '#ffd76a', 2200); segna('girocompleto', 500); meta.ev('girocompleto'); [0, 2, 4, 5, 7].forEach((k, j) => nota(intona(k), 0.5, 0.045, 260 + 95 * j)); spighe(5); DOLCE.turbo(1.5, 46); cheerT = 3; } } };
const CAPOV = { ...DOLCE, stagione: (i, n, nuova, tutte) => { flash(tutte ? 'Tutte e quattro le stagioni!' : n, ['#ff8fb4', '#8fb4ff', '#ffb03a', '#bfe2ff'][i], tutte ? 2400 : 1600); segna('stagione', 150); if (tutte) segna('stagioni', 400); suona('specchio_varco', 0.5); suona(['st_primavera', 'st_notte', 'st_autunno', 'st_inverno'][i], 0.95); [[0, 1, 2, 3, 4], [3, 2, 1, 0], [4, 3, 1, 2, 0], [3, 4, 3, 5]][i].forEach((k, j) => nota(intona(k), 0.5, 0.04 - 0.004 * j, 50 + 85 * j)); buzz(22); DOLCE.turbo(0.9, 44); }, sagoma: () => leg.lontana, pietra: (v, r) => { suona('piega_pietra', v, r); buzz(30); }, acqua: () => suona('acqua_anello', 0.85), cric: () => suona('case_cric', 0.6), gira: () => suona('gravita', 0.75, 0.83), aggancio: j => { suona('aggancio', 0.85, 0.96 + 0.02 * (j % 5)); if (j) nota(intona(j, 64), 0.5, 0.05, 60); buzz(16); }, fiume: k => { if (!k) { nota(intona(4), 0.6, 0.035); return; } segna('fiume', 80); bagnaSchermo(0.4); },
  parte: () => { if (st.drift) sospendi(); suona('gravita', 0.95) || soffio(0.16, 0.9, 400, 2600); cheerT = 1.6; }, lieve: () => { if (st.drift) sospendi(); st.gs = st.s; suona('lieve_su', 0.9) || soffio(0.14, 1.4, 300, 1500); cheerT = 1.4; }, posa: () => { const t = st.tricked; st.tricked = false; if (st.dSave) riprendi(); st.boost = Math.max(st.boost, t ? 1.3 : 0.8); boostKick = 1; segna(t ? 'trick' : 'jump', t ? 120 : 60); suona('lieve_giu', 0.95, 1, 0, 0) || beep(190, 90, 0.3, 0.10, 'sine'); buzz(26); },
  lume: (i, n, tutte) => { nota(intona(Math.min(i % 14, 14 - i % 14), 72), 0.6, 0.055); segna('lume', 25); meta.ev('lume'); spighe(1); for (let k = 0; k < 7; k++) emit(carW.clone().add(new THREE.Vector3((Math.random() - .5) * 1.4, 1 + Math.random(), (Math.random() - .5) * 1.4)), new THREE.Vector3((Math.random() - .5) * 5, 1 + Math.random() * 3, (Math.random() - .5) * 5).addScaledVector(fwd, st.v * 0.8), k % 2 ? 0xffd48a : 0xfff3cf, 0.45, 0.7, true, 2, true); if (n === tutte) { segna('lumi', 300); DOLCE.turbo(1.4, 44); [0, 1, 2, 3, 4].forEach(j => nota(intona(j + 1), 0.4, 0.05, 90 + j * 75)); } }, atterra: () => { const t = st.tricked; st.tricked = false; if (st.dSave) riprendi(); st.boost = Math.max(st.boost, t ? 1.5 : 0.9); boostKick = 1; segna(t ? 'trick' : 'jump', t ? 120 : 60); beep(250, 1000, 0.32, 0.07, 'sawtooth'); buzz(24); }, specchio: () => { segna('specchio', 80); suona('specchio_varco', 1) || soffio(0.22, 1.1, 5200, 900); buzz(18); },
  saluta: () => { cheerT = Math.max(cheerT, 1.7); if (music) { music.duck(0.55); setTimeout(() => music.duck(1), 1900); } suona('varco', 0.5, 0.7) || soffio(0.10, 1.2, 300, 900); [0, 2, 4, 5].forEach((k, j) => nota(intona(k, 76), 0.7, 0.03, 260 * j)); }, cercate: () => flash('Passa dove ti vedi!', '#bfe6ff', 2200), lembo: d => { const k = clamp(1.15 - d / 260, 0.25, 1); suona('piega_pietra', 0.5 * k, 1.3) || soffio(0.10 * k, 0.5, 700, 200); },
  trovati: (ok, n, i) => { if (!ok) { suona('specchio_varco', 0.55, 0.72) || soffio(0.16, 0.5, 900, 300); flash('Qui non c\'eri!', '#a9b9da', 1100); beep(330, 220, 0.22, 0.05, 'sine'); buzz(14); return; } suona('specchio_varco', 0.9, 1.06 + 0.07 * n); segna('ritrovo', 100 * n); [0, 2, 4].forEach((k, j) => nota(intona(k + n - 1, 74), 0.42, 0.05, 60 * j)); cheerT = 1.5; buzz(22); DOLCE.turbo(n > 2 ? 1.7 : 1.0, 46); spighe(n); if (n > 2) { segna('ritrovi', 300); flash('Tre su tre!', '#ffe08a', 1700); } CAPOV.scintille(); },
  scintille: () => { for (let i = 0; i < 12; i++) emit(carW.clone().add(new THREE.Vector3((Math.random() - .5) * 2.4, 0.6 + Math.random() * 1.2, (Math.random() - .5) * 2.4)), new THREE.Vector3((Math.random() - .5) * 7, 2 + Math.random() * 4, (Math.random() - .5) * 7).addScaledVector(fwd, st.v * 0.8), i % 2 ? 0xffe9a8 : 0xbfe6ff, 0.5, 0.8, true, 5, true); } }; // the leap and the mirrors of the town that folds
function libroCura(dt) { scottaT = Math.max(0, scottaT - dt);
  if (THEME !== 'libro' || GIRO) { if (libroOn) { libroVia(scene); libroOn = false; setFiaba(null); } return; } if (!libroOn && libroPronto()) libroOn = libroPosa(scene);
  if (libroOn && libroTick(dt, T, st, bots, phase, car, camera, LIB)) { setFiaba(...libroLuce()); applyTimeK(dayK); dayKShown = dayK; } }
// in the quicksand the wheels go down, the nose comes up, no drift holds; on the old boards, in the air or with the wings of the Speedfly nobody sinks
const sprofonda = (s, u) => { const k = sabbieK(s); return k > 0.3 && !SABBIE.assi.some(([a, q, l]) => s > a - 1.5 && s < a + l + 1.5 && Math.abs(u - q) < 2.7) ? k : 0; };
function sabbiaCura(dt) {
  if (THEME !== 'deserto' || GIRO) { if (ossaOn) { ossaVia(scene); ossaOn = false; } if (dueOn) { dueVia(scene); dueOn = false; } if (sabbiaOn) { sabbiaVia(scene); sabbiaOn = false; } if (bufV) { bufV = 0; setBufera(0); } st.giu = 0; st.sabbia = false; return; }
  if (!dueOn && duePronta()) dueOn = duePosa(scene);
  if (!ossaOn && ossaPronte()) ossaOn = ossaPosa(scene);
  if (!sabbiaOn && sabbiaPronta()) sabbiaOn = sabbiaPosa(scene); if (!sabbiaOn) return; const corre = phase === 'race', giu = corre && !st.air && !st.fly && speedT <= 0 ? sprofonda(st.s, st.u) : 0;
  if (giu > 0.5 && !st.sabbia) { beep(120, 58, 0.5, 0.10, 'sine'); soffio(0.16, 0.7, 600, 240); buzz(30); if (st.drift) { st.charge = 0; endDrift(); } st.boost = Math.min(st.boost, 0.25); if (!st.sabDetto) { st.sabDetto = 1; flash('Sabbie mobili!', '#ffe0a8', 1300); } } if (st.s < SABBIE.a - 200) st.sabDetto = 0;
  st.sabbia = giu > 0.5; st.giu = lerp(st.giu || 0, Math.max(0.44 * giu, st.molle ? 0.13 : 0), 1 - Math.exp(-dt * (giu ? 3.0 : 10))); if (st.giu < 0.004) st.giu = 0;
  if (st.sabbia) { sabbiaT -= dt; if (sabbiaT <= 0) { sabbiaT = 0.36; beep(74 + Math.random() * 20, 52, 0.30, 0.055, 'sawtooth'); soffio(0.07, 0.34, 900, 300); } for (const e of [-1, 1]) if (Math.random() < dt * 24) emit(carW.clone().addScaledVector(left, e * 0.95).addScaledVector(fwd, -1.3).add(tv.set(0, 0.45, 0)), new THREE.Vector3(0, 2.6 + Math.random() * 2.6, 0).addScaledVector(fwd, -3 - Math.random() * 4 + st.v * 0.5).addScaledVector(left, e * (0.6 + Math.random() * 1.6)), SAB[Math.random() * 3 | 0], 1.15, 0.7, false, 11); }
  if (dueOn) dueTick(dt, st, bots, corre, car, glider, DUE);
  if (ossaOn) ossaTick(dt, st, bots, corre, OSSE);
  if (dueOn && corre) { const d = Math.abs(st.s - DUNE.giara[0]); if (d < 40 && Math.abs(st.u - DUNE.giara[1]) < 7) anello('giara', 0.42 * sstep(40, 16, d)); } // the jar hums around whoever is in it
  sabbiaTick(dt, st, bots, corre, car, SABBIA); const k = tempestaK(); if (Math.abs(k - bufV) > 0.015 || k === 0 && bufV) { bufV = k; setBufera(k); applyTimeK(dayK); dayKShown = dayK; } if (corre && k > 0.3 && Math.random() < dt * 1.3) soffio(0.10 * k, 1.5, 700, 1900); }
function mongoCura(dt) { if (THEME !== 'deserto' || GIRO) { if (mongoOn) { mongoVia(scene); mongoOn = false; } return; } if (!mongoOn && mongoPronta()) mongoOn = mongoPosa(scene); if (mongoOn) mongoTick(dt, st, phase === 'race', MONGO); }
// the end of the volcano course is inside the mountain (cuore.js): the light follows, first the glow of the last climb, then the cavern
let cuoreOn = false, cuV = 0, cuD = 0; const cuCambia = (a, b) => a !== b && (Math.abs(a - b) > 0.012 || a === 0 || a === 1);
function cuoreCura(dt) { if (!cuoreQui()) { if (cuoreOn) { cuoreVia(scene); cuoreOn = false; } if (cuV || cuD) { cuV = cuD = 0; setCuore(0, 0, null); } return; } if (!cuoreOn) cuoreOn = cuorePosa(scene);
  const q = cuoreTick(dt, st.s, camera.position, innerHeight * renderer.getPixelRatio()); if (q && (cuCambia(q.vicino, cuV) || cuCambia(q.dentro, cuD))) { cuV = q.vicino; cuD = q.dentro; setCuore(cuV, cuD, cuoreAmbiente()); applyTimeK(dayK); dayKShown = dayK; } }
function parataCura(dt) { const F = THEME === 'jazz' && !GIRO && forma() && forma().parata; if (!F) { if (parataOn) { parataVia(scene); parataOn = false; } if (balloOn) { balloVia(scene); balloOn = false; } if (sognoOn) { sognoVia(scene); sognoOn = false; } if (bandaOn) { bandaVia(scene); bandaOn = false; BANDA.abbassa(1); } if (notteV) { notteV = 0; setNotte(0); } return; } if (!balloOn && balloPronto()) balloOn = balloPosa(scene); if (balloOn) balloTick(dt, st, phase === 'race', (f0, f1, d, v, q) => { if (q === 'sine') return; if (bandaOn) BANDA.suona('ua', Math.round(69 + 12 * Math.log2(f1 / 440)), 7.5 * v, 0, d * 1.3); else beep(f0, f1, d, v, q); }); if (!parataOn && parataPronta()) parataOn = parataPosa(scene, F[0], F[1]); if (parataOn) parataTick(dt, st, bots, phase === 'race', PARATA); if (!sognoOn && sognoPronto()) sognoOn = sognoPosa(scene); if (!bandaOn && bandaPronta()) bandaOn = bandaPosa(scene); if (bandaOn) { if (strum) strum.prepara(); bandaTick(dt, st, bots, camera, phase === 'race', BANDA); } if (sognoOn) nottePosa(Math.max(sognoTick(dt, st, camera, phase === 'race', SOGNO), cinemaBuio())); }
// the mystery film on the houses, the metronome in the road (film.js)
let cineOn = false, cineSuona = false; const CINE = {
  // an original tune for a detective with feathers: plucked bass, a piano on tiptoe, a fright, a question that nobody answers. Sixteen beats, then the band comes back in time
  via() { cineSuona = true; const q = 0.3947, P = (b, m, v, d = 0.13) => { BANDA.piano(m, v, b * q, d); BANDA.piano(m + 12, v * 0.45, b * q, d); }, B = (b, m, v = 0.95) => BANDA.basso(m, v, b * q, 0.30);
    [[0, 36], [1, 43], [2, 36], [3, 42], [4, 41], [5, 36], [6, 44], [7, 43], [8, 38], [9, 44], [10, 43]].forEach(([b, m]) => B(b, m)); [1, 3, 5, 7, 9].forEach(b => [[1, [63, 67]], [3, [63, 66]], [5, [65, 68]], [7, [65, 67]], [9, [65, 68]]].find(x => x[0] === b)[1].forEach(m => BANDA.chitarra(m - 12, 0.42, b * q, 0.09)));
    [[1.5, 67, 0.55], [1.83, 68, 0.6], [2, 67, 0.7], [2.67, 66, 0.55], [3, 67, 0.7], [4, 72, 0.8], [4.67, 71, 0.55], [5, 72, 0.7], [5.67, 75, 0.6], [6, 74, 0.8], [6.67, 71, 0.55], [7, 67, 0.7], [8, 68, 0.75], [8.33, 69, 0.6], [8.67, 70, 0.65], [9, 71, 0.75], [9.67, 72, 0.6], [10, 73, 0.8]].forEach(([b, m, v]) => P(b, m, v));
    const s = 4.27; [59, 62, 65, 68, 71].forEach((m, i) => { BANDA.suona('tromba', m, 0.5, s, 0.62); BANDA.piano(m, 0.9, s + i * 0.012, 0.9); }); BANDA.basso(35, 1, s, 0.9); setTimeout(() => { soffio(0.26, 1.5, 150, 50); beep(70, 38, 0.8, 0.16, 'sine'); }, s * 1000); // the fright, with its thunder
    [48, 55, 60, 63].forEach((m, i) => BANDA.piano(m, 0.7, 5.25 + i * 0.03, 0.35)); BANDA.basso(36, 1, 5.25, 0.3); BANDA.piano(79, 0.6, 5.52, 0.12); BANDA.piano(83, 0.75, 5.72, 0.5); BANDA.piano(71, 0.4, 5.72, 0.5); },
  fine() { cineSuona = false; segna('cinema', 150); cheerT = 1; }, tic() { proT = T; if (!sonoro('proiettore')) beep(2300, 900, 0.010, 0.010, 'square'); },
  tac(e, n) { if (suona(e > 0 ? 'metro_tic' : 'metro_toc', 0.10 + 0.62 * n)) return; beep(e > 0 ? 1150 : 860, e > 0 ? 700 : 520, 0.05, 0.02 + 0.09 * n, 'square'); beep(180, 90, 0.05, 0.10 * n, 'sine'); }, tempo() { spighe(3); segna('tempo', 150); BANDA.fanfara(0.45); st.boost = Math.max(st.boost, 0.7); cheerT = 1; buzz(14); }, urto() { beep(210, 90, 0.16, 0.12, 'triangle'); st.v *= 0.9; st.shake = 0.2; buzz(20); },
  toc(n) { if (n > 0.02) { suona('legno', 0.8 * n, 0.72) || beep(150, 80, 0.12, 0.12 * n, 'sine'); beep(980, 620, 0.05, 0.05 * n, 'square'); } } }; // the metronome lands on its four feet
function cinemaCura(dt) { if (THEME !== 'jazz' || GIRO) { if (cineOn) { cinemaVia(scene); cineOn = cineSuona = false; } return; } if (!cineOn && cinemaPronto()) cineOn = cinemaPosa(scene); if (phase !== 'race') cineSuona = false; if (cineOn) cinemaTick(dt, dt / ritmo, st.v * ritmo, st, phase === 'race', PARATA.battito() || T * 152 / 60, CINE, bots); }
function stelleCura(dt) { stellineTick(dt, phase === 'race' ? { s: st.s, u: st.u, p: carW, tira: magnetT > 0 ? 17 : 0, presa: prendiStella } : null); }
function updateBot(b, dt) {
  if (!b.on) return;
  const racing = phase === 'race', gap = b.s - st.s, R = rotta();
  let target = 0;
  if (racing) {
    if (THEME !== 'arena') { RIV.T = T; RIV.s = st.s; RIV.u = st.u; RIV.goal = sGoal || 4350; RIV.volo = !!R; RIV.libero = speedT <= 0 && raceT > (scuolaPrima() ? 70 : 9) && scenaV < 0.5; target = rivalePasso(b, dt, gap, RIV); } // (rivali.js)
    else target = clamp(37 + (arena.voglia(b, T) - gap) * 0.3, 25, gap < -30 ? 64 : 56); // in the battle they come and go round you all the time
    if (!R) target -= peso(pendenza(b.s)); // the climbs tire them too
    if (THEME === 'vulcano') target += fiumeBot(b.s);
    if (b.slow > 0) { b.slow -= dt; target = Math.min(target, 31); } // still shaken after a hit
    if (b.mad > 0) target += 3; if (speedT > 0) target = Math.min(target, 36); // nobody keeps up with the Speedfly
    if (gap < -210) { b.s = st.s - 130 - b.k * 12; b.v = Math.max(b.v, st.v); }
    if (gap > 420) { b.s = st.s + 330 + b.k * 14; } // (too far to be seen)
    if (THEME === 'arena' && arena.guscio(b.k + 1)) target = Math.min(target, 23);
  } else if (phase === 'finish') target = 33; else if (phase === 'gioco' && THEME === 'arena' && vuoto(b.s)) target = 36;
  if (b.hit > 0) { b.hit -= dt; target = 0; }
  if (b.stun > 0) { b.stun -= dt; target = 0; }
  b.v = b.stun > 0 || b.hit > 0 ? lerp(b.v, THEME === 'arena' && racing ? 22 : 0, 1 - Math.exp(-dt * 7)) : lerp(b.v, target, 1 - Math.exp(-dt * (THEME === 'arena' || !racing && b.v < 20 ? 1.6 : racing ? raceT < 3 ? 1.3 : b.v < 30 ? 2.4 : rivaleScatta(b) : 0.8)));
  if (THEME === 'vita' && racing) b.v = rallenta(b.s, b.v, dt, 4.6);
  if (sabbiaOn) { const k = b.ry || b.hy ? 0 : sprofonda(b.s, b.u), d = DUNE.monte - b.s; b.giu = lerp(b.giu || 0, 0.42 * k, 1 - Math.exp(-dt * (k ? 3 : 10))); if (b.giu > 0.08) b.v = lerp(b.v, Math.min(b.v, 21.5), 1 - Math.exp(-dt * 4)); if (d > 14 && d < 122) b.v = lerp(b.v, Math.min(b.v, 25), 1 - Math.exp(-dt * 3)); } else b.giu = 0; // they sink too, and the mountain blows on them as well
  if (THEME === 'arena' && racing) arena.bot(b, dt);
  if (cuoreQui() && b.s > sGoal - 40) b.v = Math.min(b.v, Math.sqrt(24 * Math.max(0, sGoal + [68, 74, 80, 86, 91][b.k % 5] - b.s))); // they stop on the island too
  if (R && b.s > R.nido - 60) b.v = Math.min(b.v, Math.sqrt(26 * Math.max(0, R.nido + [15, 21, 27, 18][b.k % 4] - b.s))); // they land beside the nest
  b.s += b.v * dt;
  let tu = b.def.lane * (R && b.s > R.pedana ? 1.5 : 1) + 2.5 * Math.sin(b.s * 0.011 + b.k * 1.3) + (b.push || 0); b.push = (b.push || 0) * Math.exp(-dt * 1.5); if (racing && THEME !== 'arena' && !R) tu = rivaleCorsia(b, tu);
  if (racing && Math.abs(gap) < 6 && Math.abs(b.u - st.u) < 3.1 && accanto(b) && !(b.hit > 0)) b.push = clamp((b.push || 0) + (b.u >= st.u ? 1 : -1) * 17 * dt, -7, 7); // whoever has you close beside makes room: the way is yours
  if (racing && Math.abs(gap) < 2.8 && Math.abs(b.u - st.u) < 2.1 && accanto(b) && !(b.hit > 0)) bumpBot(b, gap, dt);
  let via = 1.2; if (THEME === 'vulcano' || GIRO) { const v = (GIRO ? null : fiumeVerso(b.s, b.k, tu)) ?? colateVerso(b.s, b.k, tu); if (v != null) { tu = v; via = 2.6; } } // they too go for the bubbles of lava and for the boulders
  if (THEME === 'vita') { const m = edenVarco(b.s, tu), v = m ?? (b.k % 3 ? largo(b.s, tu) : null); if (v != null) { tu = v; via = m != null ? 3.2 : 2.2; } } // one rival in three cannot be bothered to steer round the bacteria
  if (THEME === 'jazz') { const v = varco(b.s) ?? null, c = aggira(b.s, tu, b.k); if (v != null) { tu = v + (b.k % 3 - 1) * 0.8; via = 3; } else if (c != null) { tu = c; via = 2.6; } } // in the traffic they follow the way through, and knock the dancers over too
  if (THEME === 'citta') { const v = ponteVerso(b.s, tu) ?? stazioneVerso(b.s, b.k, tu) ?? trafficoVerso(b.s, tu) ?? acquarioVerso(b.s, b.k) ?? calonaVerso(b.s, b.k, tu) ?? semaforiVerso(b.s, b.k, tu); if (v != null) { tu = v; via = 2.8; } }
  if (THEME === 'faro') { const v = dominoVerso(b.s, b.k, tu); if (v != null) { tu = v; via = 3; } }
  if (THEME === 'faro' && !GIRO) { const v = mulinoVerso(b.s, b.k, tu) ?? lanaVerso(b.s, b.k, tu) ?? soffioniVerso(b.s, b.k, tu); if (v != null) { tu = v; via = 3; } }
  if (THEME === 'isola') { const v = granchioVerso(b.s, tu) ?? bottigliaVerso(b.s, b.k, tu) ?? castelloVerso(b.s, b.k, tu); if (v != null) { tu = v; via = 3; } }
  if (THEME === 'costa') { const v = camaleonteVerso(b.s, tu, b.k) ?? pavoneVerso(b.s, b.k, tu) ?? fenicotteriVerso(b.s, b.k, tu) ?? farfalleVerso(b.s, b.k, tu); if (v != null) { tu = v; via = 2.4; } }
  if (sabbiaOn) { const v = sabbiaVarco(b.s, tu, b.k); if (v != null) { tu = v; via = 2.6; } }
  if (vermeOn) { const v = vermeVerso(b.s, b.k, tu); if (v != null) { tu = v; via = 2.6; } }
  if (dueOn) { const v = dueVarco(b.s, tu, b.k); if (v != null) { tu = v; via = 3; } }
  if (neveOn) { const v = (GIRO ? null : golVerso(b, tu) ?? disgeloVerso(b.s, b.k, tu)) ?? neveVarco(b.s, tu, b.k); if (v != null) { tu = v; via = concaK(b.s) > 0.4 ? 2.2 : 3; } via *= 1 - 0.45 * geloK(b.s); } // on the ice they too take longer to change side
  if (libroOn) { const v = libroVarco(b.s, tu, b.k); if (v != null) { tu = v; via = 3.6; } }
  if (THEME === 'capovolta') { const v = capoVerso(b.s, b.k, tu); if (v != null) { tu = v; via = 3; } }
  if (THEME === 'villa') { const v = urtiVerso(b.s, b.k) ?? storiaVerso(b.s, b.k) ?? armaVerso(b.s, b.k, tu); if (v != null) { tu = v; via = 3.4; } tu = villaLato(b.s + 5, tu); }
  if (THEME === 'arena') { tu *= 1.4; const v = arena.verso(b, tu); if (v != null) { tu = v; via = 2.6; } }
  if (dolciOn) { const v = dolciVarco(b.s, tu, b.k); if (v != null) { tu = v; via = 3.6; } }
  if (pastaOn) { const v = pastaVarco(b.s, tu, b.k); if (v != null) { tu = v; via = 2.8; } } // round the fusilli and the rolling pins
  { const L = R ? R.largo(b.s + 10) - 1 : concaK(b.s) > 0 ? concaLargo(b.s) - 1 : THEME === 'arena' ? 10.6 : Math.min(ROAD_HW - 1.6, bordo(b.s + 12)); tu = clamp(tu, -L, L); if (R && racing && gap < 1 && gap > -18 && Math.abs(b.u - st.u) < 7.5 && b.s > R.pedana + 30 && b.s < R.nido - 150) { const l = st.u > L - 6 ? -1 : st.u < 6 - L ? 1 : Math.sign(b.u - st.u) || 1; tu = st.u + l * 9; via = 2.6; } // never with its wings between you and your own view
    if (R && R.aereo && b.s > R.pedana && b.s < R.nido - 180) { const v = corsia(b.s, clamp(tu, -13, 13), R.q(b.s) + (b.dy || 0)); if (v !== tu) { tu = v; via = 3; } } if (R && b.s > R.nido - 150) tu = [-17, 18, -21, 22][b.k % 4]; if (!R && sGoal && b.s > sGoal - 50 && b.s < sGoal + 140 && THEME !== 'arena') { tu = cuoreQui() ? [-10.8, -16, -12, -14, -10.8][b.k % 5] : [-10.6, -11.4][b.k % 2]; via = 3.4; } /* past the line they keep to the right: there the eye looks the other way, and nobody drives through it */ if (sulPonte(b.s)) b.u = clamp(b.u, -8.2, 8.2); }
  if (cambOn && racing) { const v = cambVerso(b.s, b.k, tu); if (v !== null) { tu = v; via = 2.8; } }
  { const v = balzoVerso(b.s, tu); if (v !== null) { tu = v; via = 3.4; } b.v = balzoPasso(b.s, b.v); }
  if (ossaOn && racing) { const v = ossaRivale(b, gap); if (v != null) { tu = v; via = 9; } } // one of them takes the short cut through the whale
  { const v = !racing ? null : dolciOn ? vieRivale(b, st, dt) : verdeOn() ? verdeRivale(b) : null; if (v != null) { tu = v; via = dolciOn || b.tg ? 9 : 2.6; } else b.tg = 0; } // and two of them go up or down in the witch's house
  const u0 = b.u, lat = b.lat ||= { x: 0, v: 0 }; lat.x = b.u; if (dt > 0) b.u = passetto(lat, tu, via * 1.7, 5 + via * 2.4, 14 + via * 13, dt); // they move across the road as somebody who drives: no darting off sideways
  if (dueOn && racing) muroGiara(b, dt);
  pathAt(b.s, b.tmp); const p = worldAt(b.s, b.u), hop = dirupo() && voloBot(b.s, b.k) || THEME === 'villa' && voloLenzuolo(b.s, b.k) || dueOn && voloTappeto(b.s, b.k) || THEME === 'arena' && arena.volo(b.s) || cambOn && cambBot(b) || b.tg === VERDE && verdeBot(b) || botHop(b.s), m3 = b.mesh;
  if (R) m3.position.set(p.x, quotaBot(b, R, dt), p.z); else { if (b.tg === VERDE) { b.hy = b.ry = 0; b.ryP = undefined; } const su = hop + botSalto(b, dt); m3.position.set(p.x, (hop ? roadY(b.s) + 0.02 : suolo(b.s, b.u, b.tg)) + su + scalino(b.gr ||= {}, su, b.hy ? (b.ryP === undefined ? b.hv : b.vs) || 0 : 0, dt) - (b.giu || 0), p.z); }
  m3.rotation.order = 'YXZ'; m3.rotation.y = b.tmp.h + Math.atan2(lat.v, Math.max(b.v, 4)) * 0.8;
  if (THEME !== 'arena') m3.rotation.y += rivalePosa(b, dt, gap, T); if (b.face) m3.rotation.y += Math.PI;
  if (b.hit > 0) { if (b.hit > (b.hitP || 0)) b.hitM = b.hit + dt; m3.rotation.y += giravolta(1 - b.hit / b.hitM) * Math.PI * 4; } b.hitP = b.hit;
  if (neveOn && racing) { if (!b.piro && !b.hy && concaK(b.s) > 0.85 && Math.abs(b.u) > 11.6) { b.hy = 0.05; b.hv = 13.5; b.piro = { t: 0, T: 1.35, giri: 2, verso: -Math.sign(b.u) }; } if (b.piro) { b.piro.t += dt; b.u += b.piro.verso * 7 * dt * sstep(0.2, 0.7, b.piro.t); if (b.piro.t > 0.1 && !b.hy) b.piro = null; else m3.rotation.y += piroGiro(b.piro); } } // the rivals too fly off the walls of ice, turning
  if (b.stun > 0) { m3.rotation.z = Math.sin(T * 14) * 0.08 * Math.min(1, b.stun * 3); if (Math.random() < 0.5) { const a = T * 8 + Math.random(); emit(m3.position.clone().add(new THREE.Vector3(Math.cos(a) * 1.1, 3.1, Math.sin(a) * 1.1)), new THREE.Vector3(0, 0.3, 0), [0xffe14d, 0xffffff][Math.random() * 2 | 0], 0.45, 0.35, true, 0, true); } } else m3.rotation.z = 0; if (concaK(b.s) > 0) m3.rotation.z += concaPiega(b.s, b.u) * (b.face ? -1 : 1) * Math.exp(-(b.hy || 0) * 0.22); else if (THEME === 'isola') m3.rotation.z += ondaPiega(b.s, b.u) * (b.face ? -1 : 1); else if (THEME === 'vulcano') m3.rotation.z += fiumePiega(bots.indexOf(b) + 1) * (b.face ? -1 : 1); else if (neveOn && !GIRO && !b.hy) m3.rotation.z += disgeloPiega(b.s, b.u) * (b.face ? -1 : 1); else if (vermeOn && !b.hy) m3.rotation.z += vermePiega(b.s, b.u) * (b.face ? -1 : 1);
  if (R) { m3.rotation.order = 'YXZ'; const su = b.ap || 0, sl = (R.q(b.s + 6) - R.q(b.s - 2)) / 8; m3.rotation.x = -Math.atan(sl) * 0.6 * su - 0.05 * su; m3.rotation.z += -clamp((b.u - u0) / Math.max(dt, 1e-3) * 0.05, -0.4, 0.4) * su; m3.updateMatrixWorld(); alaBot(b, R, dt); } else { /* the slope of the road, and in the air the way it flies */ const o = b.bec ||= { x: 0, v: 0 }, su = (b.hy || 0) + hop; o.x = Math.abs(gap) < 130 ? molla(o, su > 0.06 ? -clamp((su - (b.suP ?? su)) / Math.max(dt, 1e-3) * 0.022, -0.28, 0.28) : -Math.atan((suolo(b.s + 1.4, b.u, b.tg) - suolo(b.s - 1.4, b.u, b.tg)) / 2.8), su > 0.06 ? 10 : 22, dt) : 0; b.suP = su; if (cambOn) { const c = cambBotPiega(b); b.nuo = lerp(b.nuo || 0, c, 1 - Math.exp(-dt * 8)); if (c) o.x = b.nuo; } m3.rotation.x = b.face ? -o.x : o.x; } { const D = THEME === 'arena' ? [0] : dirupo(); if (D && (b.ap > 0.01 || vuoto(b.s))) { m3.updateMatrixWorld(); alaBot(b, { pedana: D[0] }, dt); } else if (b.tg === VERDE || b.ap > 0.01 && verdeOn()) { m3.rotation.z += b.tg ? VERDE.piega(b.s) * 0.9 : 0; m3.rotation.y += b.tg ? VERDE.A(b.s) : 0; m3.updateMatrixWorld(); alaBot(b, { pedana: b.tg ? VERDE.a : 1e9 }, dt); } } // off the cliff they open their wings too
  if (b.giu > 0.04) { m3.rotation.x = -b.giu * (0.28 + 0.13 * Math.sin(T * 8 + b.k)); m3.rotation.z += b.giu * 0.18 * Math.sin(T * 6.3 + b.k * 2); }
  if (b.fg) giraBot(b, m3, dt);
  for (const w of m3.userData.wheels) w.rotation.x += b.v * dt / 0.35;
  if (THEME !== 'arena') rivaleVeste(b, dt, gap, T);
  if (phase === 'finish' && Math.abs(gap) > 90) { m3.visible = false; b.on = false; }
  // overtaking: they get cross when you pass them and smug when they pass you
  const ahead = gap > 0;
  if (racing && b.wasAhead && !ahead && THEME !== 'arena') { b.mad = 3; squawk(true); if (b.def.anc && scenaV < 0.3 && !inCastello(st.s, 50) && !inStazione(st.s, 50) && !inLucc(st.s, 60) && !inMulino(st.s, 230) && raceT > (b.urlo || 0)) { b.urlo = raceT + 50; flash('Calopsita Ancestrale furiosa!', '#ff6b5a'); } }
  if (racing && !b.wasAhead && ahead && THEME !== 'arena') { b.taunt = 1.6; squawk(false); }
  b.wasAhead = ahead; b.gap = gap; if (R && b.s > R.nido && st.s < R.nido) b.arr = true; // already down: it stays ahead even if you land further on
  b.mad = Math.max(0, b.mad - dt); b.taunt = Math.max(0, b.taunt - dt);
  const ud = m3.userData, bd = ud.bird, m = Math.min(1, b.mad), tz = Math.min(1, b.taunt);
  b.hitK = lerp(b.hitK || 0, b.hit > 0 ? 1 : 0, 1 - Math.exp(-dt * 8)); // wings open and close smoothly when hit
  for (const w of ud.wings) w.piv.rotation.z = w.sx * (0.05 + m * (0.5 + 0.5 * Math.sin(T * 30)) + tz * 0.3 * Math.abs(Math.sin(T * 10)) + b.hitK * 0.9);
  if (b.def.anc) {
    bd.rotation.z = Math.sin(T * 28) * 0.12 * m + Math.sin(T * 8) * 0.1 * tz; bd.position.y = 2.15 + Math.abs(Math.sin(T * 5)) * 0.06 + m * 0.15 * Math.abs(Math.sin(T * 14));
    bd.rotation.x = 0.12 * m; if (ud.bird.userData.head) ud.bird.userData.head.rotation.y = 0.35 * Math.sin(T * 0.9) * (1 - m);
    ud.brows.forEach((br, i) => { br.rotation.z = (i ? -1 : 1) * 0.55 * m; br.position.y = 0.034 - 0.006 * m; });
    for (const c of ud.crestMats) c.emissive.setRGB(0.6 * m * (0.5 + 0.5 * Math.sin(T * 20)), 0, 0);
  } else {
    bd.position.y = 1.55 + Math.abs(Math.sin(T * 5 + b.k)) * 0.05 + m * 0.1 * Math.abs(Math.sin(T * 14)); bd.rotation.z = Math.sin(T * 26) * 0.1 * m + Math.sin(T * 8) * 0.08 * tz;
    botLife(b, ud, dt, m, tz, (b.u - u0) / Math.max(dt, 1e-3), gap);
  }
  if (m > 0 && Math.random() < 0.3) emit(bd.localToWorld(new THREE.Vector3(0, 0.2, 0.15)), new THREE.Vector3((Math.random() - .5) * 2, 2, (Math.random() - .5) * 2).addScaledVector(fwd, b.v), 0xff2a2a, 0.5, 0.5, true, 0, true);
}
// little bird behaviours so the rivals never look like statues: quick head turns, looking at you when you are close,
// curious head tilts, blinking, crest up when happy and flat when cross, leaning into the curves, a flutter now and then
function botLife(b, ud, dt, m, tz, uv, gap) {
  const L = b.life || (b.life = { t: 0, yaw: 0, tilt: 0, ty: 0, tt: 0, blink: 2 + Math.random() * 3, bk: 0, flap: 0, fT: 3 + Math.random() * 5, lean: 0 });
  L.t -= dt; if (L.t <= 0) { L.t = 0.5 + Math.random() * 1.8; L.ty = (Math.random() - 0.5) * 1.6; L.tt = Math.random() < 0.35 ? (Math.random() - 0.5) * 0.9 : 0; }
  // the player is close: look at them (rivals ride facing forward; positive gap = they are ahead)
  if (Math.abs(gap) < 14 && phase === 'race') { const side = clamp((st.u - b.u) * 0.25, -1, 1); L.ty = gap > 0 ? side * 1.3 + Math.sign(side || 1) * 0.6 : side * 0.7; }
  L.yaw += (L.ty - L.yaw) * (1 - Math.exp(-dt * 14)); L.tilt += (L.tt - L.tilt) * (1 - Math.exp(-dt * 6));
  L.blink -= dt; if (L.blink <= 0) { L.bk = 0.14; L.blink = 1.5 + Math.random() * 4; } L.bk = Math.max(0, L.bk - dt);
  L.fT -= dt; if (L.fT <= 0) { L.flap = 0.7; L.fT = 4 + Math.random() * 7; } L.flap = Math.max(0, L.flap - dt);
  L.lean += (clamp(-uv * 0.06, -0.3, 0.3) - L.lean) * (1 - Math.exp(-dt * 4));
  const bd = ud.bird;
  if (ud.head) { ud.head.rotation.y = L.yaw; ud.head.rotation.z = L.tilt + Math.sin(T * 10) * 0.15 * tz; ud.head.rotation.x = -0.1 * tz + 0.12 * m; }
  // smooth blink: the eyelid closes and opens over 0.14 s; squeezed shut while spinning after a hit
  const eyeT = b.hit > 0 ? 0.15 : L.bk > 0 ? 0.15 + 0.85 * Math.abs(L.bk / 0.07 - 1) : 1;
  if (ud.eyes) for (const e of ud.eyes) { const s0 = e.userData.sy ??= e.scale.y; e.scale.y += (s0 * eyeT - e.scale.y) * (1 - Math.exp(-dt * 30)); }
  if (ud.crest) ud.crest.rotation.x = lerp(ud.crest.rotation.x, b.hit > 0 || b.stun > 0 ? -0.9 : m > 0 ? -0.75 : tz > 0 || L.flap > 0 ? 0.4 : 0.03 + 0.06 * Math.sin(T * 2 + b.k), 1 - Math.exp(-dt * 10));
  bd.rotation.z += L.lean;
  if (L.flap > 0) for (const w of ud.wings) w.piv.rotation.z += w.sx * 0.8 * Math.abs(Math.sin(T * 26)) * (L.flap / 0.7);
  if (tz > 0) bd.position.y += 0.18 * Math.abs(Math.sin(T * 12));
}
let posNow = 1;
function updateRival(dt) {
  lodFatti = 0; rivaliPrima(); for (const b of bots) { updateBot(b, dt); if (b.on) vistaBot(b); } rivaliDopo();
  if (phase !== 'race' || st.volRoll) return;
  const ahead = bots.filter(b => b.on && (b.gap > 0 || b.arr)).sort((a, c) => a.gap - c.gap);
  const pos = THEME === 'arena' ? arena.posto() : 1 + ahead.length; if (pos < posNow && phase === 'race' && raceT > 3) meta.ev('overtake', posNow - pos); if (pos !== posNow) { posNow = pos; $('posN').classList.remove('pop'); void $('posN').offsetWidth; $('posN').classList.add('pop'); }
  $('posN').textContent = pos + '°'; $('posTip').textContent = ahead.length ? ahead[0].def.name + ' davanti' : 'In testa!';
}

// ---------- cockatiel eggs, kart-shell rules ----------
// white egg: runs along the road in its lane and bounces off the barriers. It leans a little towards a racer it finds on its way, so a decent
// throw hits; it is not sure, whoever is on the other side of the road is safe.
// red egg: locks on the racer just in front of you and never misses. If nobody is ahead it goes back, for whoever is following you.
// dir: 1 ahead, -1 behind, 0 where there is somebody to hit
const eggs = [];
const dietro = () => bots.filter(b => b.on && b.gap < 0 && b.gap > -110).sort((a, c) => c.gap - a.gap)[0] || null;
function throwEgg(dir, red = false, fr = false) {
  const av = davanti(), di = dietro(); if (!dir) dir = av && (red || av.gap < 130) || !di ? 1 : -1; else dir = dir > 0 ? 1 : -1;
  const m = pezzo(red ? 'rosso' : 'uovo'); scene.add(m); let target = !red ? null : dir > 0 ? av : di;
  if (target && fr) target = bots.filter(b => b.on && !(b.hit > 0) && b.gap * dir > 0 && !eggs.some(e => e.target === b)).sort((a, c) => Math.abs(a.gap) - Math.abs(c.gap))[0] || target; // in a frenzy each one has its own
  const lato = fr && !red ? [-2.6, 0, 2.6][(ventaglio++) % 3] : 0;
  eggs.push({ m, s: st.s + dir * 2.5, tg: st.tg, u: st.tg ? st.u + lato * 0.4 : clamp(st.u + lato * 0.4, 1 - ROAD_HW, ROAD_HW - 1), uV: lato * 1.2 + clamp(st.uv * 0.5, -2.5, 2.5), t: 0, corsia: !target, v: dir > 0 ? VUOVO() : -24, y: 1.4, vy: 3, h: carW.y + 0.7, life: target ? 9 : 6, dir, target, red, trail: 0 });
  suona('lancio', 0.6) || beep(500, 1300, 0.18, 0.06, 'triangle'); cheerT = 1;
}
let ventaglio = 0; const lungi = (e, q) => e.tg && q.tg === e.tg ? q.u - q.tg.U(q.s) - e.u + e.tg.U(e.s) : q.u - e.u, lontanoSu = (e, b) => (e.tg === VERDE || b.tg === VERDE) && Math.abs(e.m.position.y - 0.7 - b.mesh.position.y) > 3; /* (how far to the side, for two who go along the same way through the air) */
const PENDE = 5.5, VEDE = 4.6; // how fast an egg can lean sideways (m/s), and how far from its lane it notices a racer (m)
function pende(e, dt) { let b = null, m = 85; for (const q of bots) { const d = (q.s - e.s) * e.dir; if (q.on && !(q.hit > 0) && d > 0 && d < m && Math.abs(lungi(e, q)) < VEDE) { m = d; b = q; } } const w = b ? clamp(lungi(e, b) / Math.max(0.12, m / Math.max(12, Math.abs(e.v - b.v))), -PENDE, PENDE) : 0; e.uV = lerp(e.uV, w, 1 - Math.exp(-dt * (b ? 7 : 2.5))); }
// a big "COLPITA!" bubble over a racer that was hit
const popTex = (() => { const c = document.createElement('canvas'); c.width = 512; c.height = 192; const g = c.getContext('2d');
  g.fillStyle = '#ffd23f'; g.strokeStyle = '#7a2b00'; g.lineWidth = 12; g.beginPath(); for (let i = 0; i < 28; i++) { const a = i / 28 * Math.PI * 2, r = i % 2 ? 0.78 : 1; g.lineTo(256 + Math.cos(a) * 246 * r, 96 + Math.sin(a) * 90 * r); } g.closePath(); g.fill(); g.stroke();
  g.font = '900 78px Nunito, Arial Black, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#d6001c'; g.fillText('COLPITA!', 256, 100);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const pops = [];
function hitPop(b) { let p = pops.find(x => !x.s.visible); if (!p) { p = { s: new THREE.Sprite(new THREE.SpriteMaterial({ map: popTex, depthTest: false, transparent: true, toneMapped: false })) }; p.s.renderOrder = 10; scene.add(p.s); pops.push(p); } p.b = b; p.t = 0; p.s.visible = true; }
function updatePops(dt) { for (const p of pops) { if (!p.s.visible) continue; p.t += dt; const k = Math.min(1, p.t * 6), sc = (p.t < 0.15 ? k * 1.25 : 1) * 1.8; p.s.scale.set(sc * 2.67, sc, 1); p.s.position.copy(p.b.mesh.position).add(new THREE.Vector3(0, 3.6 + p.t * 1.0, 0)); p.s.material.opacity = Math.min(1, (1.6 - p.t) * 3); if (p.t > 1.6) p.s.visible = false; } }
function bumpBot(b, gap, dt) {
  const side = b.u >= st.u ? 1 : -1, scosta = (v, a) => { const l = b.lat ||= { x: 0, v: 0 }; if (side * l.v < v) l.v = side * Math.min(v, side * l.v + a * dt); }; // (a push, over a few hundredths of a second: nobody is moved in one picture)
  if (THEME === 'arena' && (invincibile() || speedT > 0 || st.boost > 0.6 && st.v > b.v + 8 && !(b.slow > 0))) { b.push = side * 6; if (arena.colpo(b.k + 1, 0)) { b.hit = 1.2; b.stun = 0.9; b.slow = 0.8; b.mad = 2; squawk(true); suona('tonfo', 0.6, 1.2) || beep(220, 90, 0.25, 0.12, 'square'); st.shake = 0.2; cheerT = 1.5; hitPop(b); } return; } // with a good push behind you, a bump breaks an egg too
  if (invincibile()) { // Frenzy: you run them over like a shell would
    meta.ev('bump'); b.hit = 1.3; b.stun = 1.35; b.slow = 1.5; b.mad = 3; b.push = side * 5; squawk(true); suona('tonfo', 0.6, 1.2) || beep(220, 90, 0.25, 0.12, 'square'); st.shake = 0.25; cheerT = 1.5;
    flash('Travolta! ' + b.def.name, '#ffd23f'); hitPop(b);
    for (let k = 0; k < 22; k++) emit(b.mesh.position.clone().add(new THREE.Vector3(0, 1.2, 0)), new THREE.Vector3((Math.random() - .5) * 8, 1 + Math.random() * 4, (Math.random() - .5) * 8), k % 3 ? 0xffd21f : 0xffffff, 0.55, 0.8, false, 8, k % 4 === 0);
  } else if (st.boost > 0.6 && st.v > b.v + 8 && !(b.hy > 1)) { // a strong turbo: a good shove, out of the way. She staggers and loses some ground, but she does not stop: it is a race
    b.push = side * 7; scosta(12, 190); b.v = Math.max(b.v - 55 * dt, Math.min(b.v, st.v - 16)); if (T - (b.bumpT || 0) > 0.9) { meta.ev('bump'); squawk(true); suona('tonfo', 0.5, 1.25) || beep(220, 90, 0.2, 0.1, 'square'); st.shake = Math.max(st.shake || 0, 0.12); flash('Sportellata! ' + b.def.name, '#ffd23f'); for (let k = 0; k < 6; k++) emit(b.mesh.position.clone().add(new THREE.Vector3(-side, 0.9, 0)), new THREE.Vector3((Math.random() - .5) * 6, 1 + Math.random() * 3, (Math.random() - .5) * 6).addScaledVector(fwd, b.v * 0.8), k % 2 ? 0xffe27a : 0xffffff, 0.4, 0.5, true, 8, true); } b.bumpT = T;
  } else { // a normal touch: nobody passes through anybody, and it is the other one that bounces away. You feel the knock, but you keep your line and your speed: nobody takes the way out of your hands
    const spazio = 2.15 - Math.abs(b.u - st.u), muro = Math.abs(b.u + side * spazio) > Math.min(ROAD_HW - 1.2, bordo(b.s)); b.push = side * 5; if (!muro) { b.u += side * Math.min(0.05, spazio * 0.3); scosta(8, 150); }
    { const v = st.v + (gap > 0 ? 1 : -1) * (muro ? 6 : 2); if (gap > 0 ? b.v < v : b.v > v) b.v += clamp(v - b.v, -110 * dt, 110 * dt); } if (T - (b.bumpT || 0) > 0.4) { b.bumpT = T; st.slipV -= side * 1.5; suona('paraurti', 0.46, 0.9 + 0.2 * Math.random()) || beep(160, 110, 0.08, 0.08, 'square'); st.shake = Math.max(st.shake || 0, 0.08); }
  }
}
function throwEggAt(b, rosso) {
  const wild = rosso === undefined ? Math.random() < 0.45 : !rosso, m = pezzo(wild ? 'uovo' : 'rosso'); scene.add(m); // not every throw is on target
  eggs.push({ m, da: b, s: b.s + 3, u: b.u, tg: b.tg === VERDE ? VERDE : 0, uV: wild ? clamp((st.u - b.u) * 0.9 + (Math.random() - 0.5) * 8, -9, 9) : 0, v: b.v + 20, y: 1.4, vy: 3, h: b.mesh.position.y + 0.7, life: 4.5, dir: 1, target: null, atMe: true, wild, red: !wild });
  squawk(false); }
// in the air an egg follows the line of the course and, near the end, closes in on the height of whoever it is going to meet
const versoChi = e => { if (e.atMe) return e.wild ? null : carW.y; const b = e.target && e.target.on ? e.target : bots.filter(q => q.on && q !== e.da && Math.abs(q.s - e.s) < 45 && Math.abs(q.u - e.u) < 5).sort((a, c) => Math.abs(a.s - e.s) - Math.abs(c.s - e.s))[0]; return b ? b.mesh.position.y : null; };
function quotaUovo(e, dt) { const R = rotta() || { q: VERDE.quota }, v = e.s - (e.sp ?? e.s); e.sp = e.s; e.h += R.q(e.s) - R.q(e.s - v); const y = versoChi(e); if (y !== null) e.h = lerp(e.h, y + 0.7, 1 - Math.exp(-dt * 4)); e.h = Math.max(e.h, (e.tg === VERDE ? roadY(e.s) + VERDE.Y(e.s) : roadY(e.s)) + 0.5); }
function updateEggs(dt) {
  for (let i = eggs.length - 1; i >= 0; i--) {
    const e = eggs[i]; e.life -= dt; e.t = (e.t || 0) + dt;
    if (e.atMe) { // chasing the player
      if (speedT > 0 && !e.wild) { e.wild = true; flash('Seminato!', '#9fe8ff'); } // the Speedfly shakes it off
      if (!e.wild) { e.v = lerp(e.v, st.v + 9, 1 - Math.exp(-dt * 1.5)); e.uV = clamp(lungi(e, st) * 1.8, -6, 6); } else if (speedT > 0) { e.v = lerp(e.v, 22, 1 - Math.exp(-dt * 2)); e.uV *= 0.98; }
      if (Math.abs(e.s - st.s) < 2.6 && Math.abs(e.u - st.u) < 2 && (rotta() ? Math.abs(e.h - carW.y - 0.7) < 2.6 : inMare(e.s) || e.tg === VERDE || st.tg === VERDE ? Math.abs(e.m.position.y - carW.y - 0.7) < 2.6 : st.hopY < 1.5) && !e.passa) { if (speedT > 0) e.passa = true; else if (!rimanda(e)) { colpito('Colpiti!', 1.3, 0.4, e.da); scoppio(e.m.position, 20, [0xffd21f, 0xffffff], 7, 0.55, 0.8); e.life = 0; } }
    }
    if (e.target && e.target.on) { // red egg: speed up to catch its target and steer onto its lane
      const t = e.target; if (e.dir < 0) e.v = lerp(e.v, e.s > t.s - 1 ? t.v - 34 : t.v + 18, 1 - Math.exp(-dt * 5)); else e.v = t.hit > 0 && t.s - e.s < 14 ? Math.min(e.v, Math.max(t.v, 2)) : lerp(e.v, Math.max(t.v + 26, 55), 1 - Math.exp(-dt * 2.5)); if (e.dir > 0 && t.s - e.s < 18 && altrove(e, t)) e.v = Math.min(e.v, Math.max(t.v, 2)); /* (it waits for the two ways to meet) */ e.uV = clamp(lungi(e, t) * 6, -20, 20); e.life = Math.max(e.life, 1); // it never gives up until it hits
    }
    if (e.corsia) pende(e, dt); if (e.tg) e.u -= e.tg.U(e.s); e.s += e.v * dt; e.u += e.uV * dt; if (e.tg) { const l = e.tg.largo + 0.7; e.u = clamp(e.u, -l, l) + e.tg.U(e.s); if (e.s < e.tg.a || e.s > e.tg.b) e.tg = 0; } // (thrown inside the whale: along its track)
    const lim = THEME === 'arena' ? 12 : ROAD_HW - 0.6; if (!e.tg && Math.abs(e.u) > lim) { e.u = Math.sign(e.u) * lim; e.uV = -e.uV * 0.9; beep(700, 500, 0.05, 0.03, 'square'); } // bounce off the barriers
    e.vy -= 24 * dt; e.y += e.vy * dt; if (e.y < 0.5) { e.y = 0.5; e.vy = Math.abs(e.vy) * 0.5 + 1.8; }
    const p = worldAt(e.s, e.u), alta = rotta() || e.tg === VERDE; if (alta) quotaUovo(e, dt); let eY = alta ? e.h : (chasmK(e.s) ? roadY(e.s) : suolo(e.s, e.u, e.tg) + ponteQ(e.s) + (GIRO ? 0 : THEME === 'vulcano' ? fiumeQuota(e.s, e.u) : THEME === 'neve' ? disgeloQuota(e.s, e.u) : THEME === 'deserto' ? vermeQuota(e.s, e.u) : 0)) + e.y; if (THEME === 'vita' && !GIRO) { const m = cambUovo(e, dt, eY, versoChi(e)); if (m !== null) { e.y = Math.max(0.5, e.y + m - eY); e.vy = 0; eY = m; } } e.m.position.set(p.x, eY, p.z); if (e.red) { pathAt(e.s, e.tmp ||= {}); e.m.rotation.set(Math.sin(T * 22) * 0.12, e.tmp.h + Math.atan2(e.uV, e.v), Math.sin(T * 17) * 0.16, 'YXZ'); } else e.m.rotation.x += dt * 14;
    e.m.visible = e.m.position.distanceToSquared(camera.position) > 30; // one thrown back does not fill the whole screen
    for (let k = semi.length - 1; k >= 0; k--) { const q = semi[k]; if (q.t >= q.d && Math.abs(q.s - e.s) < 1.6 + Math.abs(e.v) * dt * 0.6 && Math.abs(q.u - e.u) < 1.6) { scoppio(q.m.position, 14, [0x2a2628, 0xffffff, 0xffd21f], 6, 0.45, 0.7); beep(320, 140, 0.12, 0.07, 'square'); scene.remove(q.m); semi.splice(k, 1); e.life = 0; break; } } // a seed stops an egg
    if (sabbiaOn && e.life > 0 && sabbiaUovo(e, dt, SABBIA)) e.life = 0;
    if (neveOn && e.life > 0 && neveUovo(e, dt, NEVE)) e.life = 0;
    if (Math.random() < (e.red ? 0.6 : 0.35)) emit(e.m.position, new THREE.Vector3((Math.random() - .5), 0.6, (Math.random() - .5)), e.red ? 0xff6a5a : 0xfff0c0, 0.35, 0.4, true, 0, true);
    for (const b of bots) {
      if (e.atMe || e.life <= 0) break;
      const sure = e.target === b && Math.abs(b.s - e.s) < 4 && !altrove(e, b); // the red egg always gets the one it chases
      if (!b.on || b === e.da || b.hit > 0 || !sure && (Math.abs(b.s - e.s) > 2.6 + Math.abs(e.v - b.v) * dt * 0.6 || Math.abs(b.u - e.u) > 2.7 || lontanoSu(e, b))) continue;
      stendi(b, e.m.position, e.da); scoppio(e.m.position, 26, [0xffd21f, 0xffd21f, 0xffffff], 7, 0.55, 0.8);
      e.life = 0; break;
    }
    if (e.life <= 0 || Math.abs(e.s - st.s) > 320) { scene.remove(e.m); eggs.splice(i, 1); }
  }
}

// ---------- under the sea: blue fog, bubbles, fish schools, dolphins swimming with the car ----------
const fishGeo = new THREE.ConeGeometry(0.22, 0.8, 6).rotateX(Math.PI / 2), finGeo = new THREE.ConeGeometry(0.2, 0.35, 4).rotateX(-Math.PI / 2).translate(0, 0, -0.5);
const FISH_COLS = [0xff8a1f, 0xffd21f, 0x29b6ff, 0xff4f9a, 0x7dff6a];
const schools = [];
for (let k = 0; k < 4; k++) {
  const grp = new THREE.Group(), mat = new THREE.MeshStandardMaterial({ color: FISH_COLS[k % 5], roughness: 0.4, emissive: FISH_COLS[k % 5], emissiveIntensity: 0.15 });
  for (let i = 0; i < 14; i++) { const f = new THREE.Mesh(fishGeo, mat); f.add(new THREE.Mesh(finGeo, mat)); f.userData.o = new THREE.Vector3((Math.random() - .5) * 5, (Math.random() - .5) * 2.5, (Math.random() - .5) * 5); f.userData.ph = Math.random() * 6; grp.add(f); }
  grp.visible = false; scene.add(grp); schools.push({ grp, ds: 20 + k * 22, u: [12, -14, 18, -10][k], y: [-4, -6, -3, -7][k] });
}
const seaDolphins = [0, 1].map(i => { const d = dolphin(); d.visible = false; scene.add(d); return d; });
const dome = new THREE.Mesh(new THREE.SphereGeometry(2.9, 24, 16, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshPhysicalMaterial({ color: 0xbff4ff, transparent: true, opacity: 0.16, roughness: 0.05, metalness: 0.1, clearcoat: 1, side: THREE.DoubleSide, depthWrite: false }));
const helmetMat = new THREE.MeshPhysicalMaterial({ color: 0xffffff, transparent: true, opacity: 0.22, roughness: 0.02, metalness: 0.1, clearcoat: 1, envMapIntensity: 2, depthWrite: false });
const collarMat = new THREE.MeshStandardMaterial({ color: 0xffb627, metalness: 0.8, roughness: 0.3 });
const helmets = [driver, passenger].map(pp => { const g = new THREE.Group(); const glass = new THREE.Mesh(new THREE.SphereGeometry(0.44, 28, 20), helmetMat); glass.renderOrder = 5; g.add(glass);
  const shine = new THREE.Mesh(new THREE.SphereGeometry(0.06, 10, 8), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.8 })); shine.scale.set(1, 1.8, 0.3); shine.position.set(0.22, 0.22, 0.3); g.add(shine);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.3, 0.045, 10, 28), collarMat); ring.rotation.x = Math.PI / 2; ring.position.y = -0.34; g.add(ring);
  g.position.set(0, 0.04, 0); g.visible = false; pp.head.add(g); return g; });
dome.scale.set(1, 0.62, 1.25); dome.position.y = 0.55; dome.visible = false; car.add(dome);
const shield = new THREE.Mesh(new THREE.SphereGeometry(1.75, 24, 16), new THREE.MeshBasicMaterial({ color: 0xff7ab8, transparent: true, opacity: 0.14, blending: THREE.AdditiveBlending, depthWrite: false })); shield.scale.set(1.05, 0.75, 1.4); shield.position.y = 1.15; shield.visible = false; car.add(shield);
const UW_COL = new THREE.Color(0x0a6a8c), fogKeep = { col: new THREE.Color(), d: 0 };
let underwater = false, carWet = false, uwK = 0;
function updateSea(dt) {
  shield.visible = ibiscoT > 0; if (shield.visible) { shield.material.opacity = 0.1 + 0.06 * Math.sin(T * 6) + (ibiscoT < 1.5 ? 0.06 * Math.sin(T * 30) : 0); shield.rotation.y = T * 2; }
  const dip = seaDip(st.s);
  uwK = lerp(uwK, dip > 0.5 && !st.glide && !(VOLO() && phase !== 'menu') ? 1 : 0, 1 - Math.exp(-dt * 2));
  dome.visible = false; for (const h of helmets) { h.visible = uwK > 0.02; h.scale.setScalar(Math.max(0.01, uwK)); } dome.material.opacity = 0.16 * uwK; dome.scale.setScalar(Math.max(0.01, uwK)); dome.scale.y *= 0.62; dome.scale.z *= 1.25;
  const wet = carW.y + 0.8 < 0;
  if (wet !== carWet) { carWet = wet; for (let k = 0; k < 30; k++) emit(tv.copy(carW).setY(0.2), new THREE.Vector3((Math.random() - .5) * 6, 3 + Math.random() * 5, (Math.random() - .5) * 6).addScaledVector(fwd, st.v * 0.2), 0xffffff, 0.9, 1, false, 9); suona(wet ? 'tuffo' : 'spruzzo', 0.7) || beep(wet ? 600 : 200, wet ? 150 : 900, 0.4, 0.07, 'sine'); if (wet) { flash('Sott\'acqua!', '#5fe1ff'); cheerT = 1.5; } }
  if (wet && Math.random() < 0.6) emit(tv.copy(carW).add(new THREE.Vector3((Math.random() - .5) * 3, 0.5 + Math.random() * 1.5, (Math.random() - .5) * 3)), new THREE.Vector3((Math.random() - .5) * 0.6, 2 + Math.random() * 2, (Math.random() - .5) * 0.6), 0xdff8ff, 0.22, 1.6, true, -1.5);
  const showFish = dip > 0.15;
  for (const sc of schools) {
    sc.grp.visible = showFish; if (!showFish) continue;
    const s = st.s + sc.ds + Math.sin(T * 0.3 + sc.ds) * 6, u = sc.u + Math.sin(T * 0.5 + sc.ds) * 3, p = worldAt(s, u); pathAt(s, tmp);
    sc.grp.position.set(p.x, Math.min(roadY(s) + 3 - sc.y * 0.3, -1.5), p.z); sc.grp.rotation.y = tmp.h + Math.sin(T * 0.7 + sc.ds) * 0.5;
    for (const f of sc.grp.children) { const o = f.userData.o; f.position.set(o.x + Math.sin(T * 1.3 + f.userData.ph) * 0.6, o.y + Math.sin(T * 2 + f.userData.ph) * 0.3, o.z); f.rotation.y = Math.sin(T * 9 + f.userData.ph) * 0.25; }
  }
  seaDolphins.forEach((d, i) => {
    d.visible = dip > 0.3; if (!d.visible) return;
    const s = st.s + 9 + i * 5 + Math.sin(T * 0.6 + i) * 4, u = (i ? -1 : 1) * (11 + Math.sin(T * 0.4 + i * 2) * 2), p = worldAt(s, u); pathAt(s, tmp);
    const y = Math.min(roadY(s) + 3.5 + Math.sin(T * 1.6 + i * 1.7) * 1.2, -1.6);
    d.position.set(p.x, y, p.z); d.rotation.set(-Math.cos(T * 1.6 + i * 1.7) * 0.25, tmp.h, 0, 'YXZ'); d.userData.tail.rotation.x = Math.sin(T * 7 + i) * 0.35;
  });
}
function seaCamera() {
  const uw = camera.position.y < -0.25;
  if (uw !== underwater) {
    underwater = uw;
    if (uw) { fogKeep.col.copy(scene.fog.color); fogKeep.d = scene.fog.density; scene.fog.color.copy(UW_COL); scene.fog.density = 0.028; scene.background = UW_COL; }
    else { scene.fog.color.copy(fogKeep.col); scene.fog.density = fogKeep.d; scene.background = null; }
    sky.visible = !uw; 
    if (eng && eng.uwLP) eng.uwLP.frequency.setTargetAtTime(uw ? 650 : 20000, AC.currentTime, 0.15);
  }
}

// ---------- goal: the cockatiel nest at a chosen distance ----------
const RACE_SEC = 120; // about two minutes, to enjoy the landscape
const AVG = 36; // m/s of a good run, so the chosen minutes match a clean race // a saved 120 (old Rome 2:00) becomes 90
let goalLen = 3600, goalSec = (v => v === 120 ? 90 : [30, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104].includes(v) ? v : 100)(+localStorage.getItem('pulli_sec')), sGoal = 0, goal = null, nest = null, raceT = 0, finishT = 0, birdsHome = false, expMillet = 100, fin = null;
const fmt = t => { const m = Math.floor(t / 60), s = t - m * 60; return m + ':' + (s < 10 ? '0' : '') + s.toFixed(1); };
// the speed class, chosen before the race: 100, 150 or 200. It is the pace of the whole race (kart, rivals, jumps, eggs), so every
// jump and every bend stays the same shape: 100 leaves more time to steer and pick the millet, 200 is for experts. 150 is the
// game as it always was, and keeps its old records; the other two have records and ghosts of their own.
const CLASSI = { 100: 0.75, 150: 0.9, 200: 1.2 };
// the 150 has been made a little calmer: the times of before are carried over to the new pace, once
try { if (!localStorage.getItem('pulli_passo')) { for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i), v = /^pulli_best_\w+?(_c200)?$/.test(k) && !/_c100$/.test(k) ? +localStorage.getItem(k) : 0; if (v) localStorage.setItem(k, (v / (/_c200$/.test(k) ? 0.96 : 0.9)).toFixed(2)); } localStorage.setItem('pulli_passo', '0.9'); } } catch { /* no memory here */ }
let classe = CLASSI[localStorage.getItem('pulli_cc')] ? +localStorage.getItem('pulli_cc') : 150, ritmo = 1; // ritmo: how fast time runs now
const ccKey = () => classe === 150 ? '' : '_c' + classe;
const kmh = v => Math.round(Math.abs(v) * classe / 38); // at cruising speed on level ground the dial shows the class
function renderClasse() { for (const b of document.querySelectorAll('#cc button')) { const on = +b.dataset.cc === classe; b.classList.toggle('sel', on); b.setAttribute('aria-pressed', on); } }
const recKey = sec => 'pulli_best_' + (sec === 30 ? 'valle' : sec) + ccKey(); // (the flight of today is another course: its old times are left aside)
function bestOf(sec) { return +localStorage.getItem(recKey(sec)) || 0; }
// stars come from the millet brought to the mother cockatiel. STELLE5: how much of it five stars are worth, course by course: about three quarters of what a very good race can bring home there (on some courses
// there is far more of it than on others), so five stars are for the races that went really well
const STELLE5 = { costa: 68, jazz: 74, vita: 130, faro: 84, neve: 75, roma: 74, libro: 84, isola: 70, citta: 70, deserto: 96, vulcano: 73, villa: 78, dolci: 78, capovolta: 82 }, cinqueQui = () => GIRO ? 80 : STELLE5[THEME] || 54;
// ... and the fifth is only for whoever gets to the nest first; from the fourth place on there are three at most
const starsFor = (n, pos = 1) => { const r = n / expMillet; return Math.min(pos === 1 ? 5 : pos < 4 ? 4 : 3, r >= 1 ? 5 : r >= 0.75 ? 4 : r >= 0.5 ? 3 : r >= 0.25 ? 2 : 1); };
const starStr = k => '★'.repeat(k) + '☆'.repeat(5 - k);
function renderStars() { $('seedStars').textContent = starStr(starsFor(st.seeds)); }
const trackOf = sec => ({ 89: 'isola', 90: 'roma', 91: 'jazz', 99: 'vita', 95: 'citta', 96: 'deserto', 97: 'neve', 98: 'vulcano', 93: 'faro', 94: 'isola', 92: 'giro', 100: 'costa', 101: 'libro', 102: 'villa', 103: 'dolci', 104: 'capovolta', 201: 'costa', 202: 'arena', 203: 'costa', 207: 'costa', 208: 'costa', 209: 'costa', 204: 'costa', 205: 'costa', 206: 'costa' })[sec] || 'coast'; // every route has its own landscape
function renderDist() { renderClasse(); gruppo(goalSec); $('go').parentNode.classList.toggle('solo', !!meta.GIOCHI[goalSec]); $('go').parentNode.classList.toggle('carte', !!CARTE[goalSec]); meta.renderRouteInfo(goalSec, trackOf(goalSec)); for (const b of document.querySelectorAll('#dist button')) { const sec = +b.dataset.sec, best = bestOf(sec); b.classList.toggle('sel', sec === goalSec); const bs = +localStorage.getItem('pulli_stars_' + sec) || 0; b.querySelector('small').textContent = best ? '★'.repeat(bs) + '☆'.repeat(5 - bs) : ''; } }
for (const b of document.querySelectorAll('#cc button')) b.onclick = () => { classe = +b.dataset.cc; localStorage.setItem('pulli_cc', classe); renderDist(); };
for (const b of document.querySelectorAll('#dist button')) b.onclick = () => { lasciaPista(); goalSec = +b.dataset.sec; localStorage.setItem('pulli_sec', goalSec); renderDist(); clearTimeout(cambio); cambio = setTimeout(cambiaPista, 50); };
let cambio = 0; function cambiaPista() { if (!cambio) return; clearTimeout(cambio); cambio = 0; if (!STANZE[goalSec] && !CARTE[goalSec]) switchTrack(trackOf(goalSec)); if (!CARTE[goalSec]) chiediPista(); } /* the frame around the card first, the landscape behind it in the next picture; the games that have a world of their own, and the card table, leave the landscape as it is */
// the island coast or Visita Roma: swap the world and rebuild the road around the car
function switchTrack(t) {
  localStorage.setItem('pulli_track', t); if (trackNow() === t) return;
  setTheme(t); applyTheme(THEME); lavaR.value.set(...(GIRO ? [2200, 2500] : [800, 1250]));
  rebuildRoad(); firstCam = true; applyTimeK(0); dayKShown = 0;
}
scene.add(air);
let intorno = null; // the skyline and the balloons of Rome
function rebuildRoad() { if (THEME === 'roma' && !GIRO && !intorno && romaReady()) try { intorno = romaIntorno(); scene.add(intorno); } catch (e) { console.error('Intorno', e); } if (intorno) { intorno.visible = THEME === 'roma' && !GIRO; if (intorno.visible) scene.add(intorno); } for (const [, g] of chunks) dropChunk(g); chunks.clear(); boats.length = 0; updateChunks(true); }
// Rome's models are downloaded when the course is chosen; the road is rebuilt with them as soon as they arrive
function fetchRoma() { const S = (p, n) => { segui(p, goalSec); p.catch(e => console.warn(n, e)); }; if (THEME === 'arena') { if (!cittaPronta()) S(cittaLoad(), 'Arena'); return; } famigliaPresto(); if (THEME === 'villa' && !villaPronta()) S(villaLoad(), 'Villa'); if (THEME === 'jazz' && !GIRO && !cinemaPronto()) S(cinemaLoad(), 'Cinema'); if (THEME === 'neve' && !GIRO && !nevePronta()) S(neveLoad(), 'Neve'); if (THEME === 'libro' && !libroPronto()) S(libroLoad(), 'Claudy'); if (THEME === 'capovolta' && !capoPronta()) S(capoLoad(), 'Capovolta'); if (THEME === 'dolci' && !dolciPronta()) S(dolciLoad().then(() => { if (THEME === 'dolci') rebuildRoad(); }), 'Marzapane'); if (THEME === 'roma' && !GIRO && !pastaPronta()) S(pastaLoad(), 'Pasta'); if (cuoreQui()) S(cuoreLoad(), 'Vulcano'); if (THEME === 'vita' && !GIRO && !bangPronto()) S(bangLoad(), 'Big Bang'); if (THEME === 'deserto' && !GIRO && !vermePronto()) S(vermeLoad(), 'Verme'); if (THEME === 'vita' && !GIRO && !cambPronto()) S(cambLoad(), 'Cambriano'); if (THEME === 'deserto' && !GIRO && !mongoPronta()) S(mongoLoad(), 'Mongolfiere'); if (THEME === 'deserto' && !GIRO && !sabbiaPronta()) S(sabbiaLoad(), 'Sabbia'); if (THEME === 'deserto' && !GIRO && !duePronta()) S(dueLoad(), 'Deserto'); if (THEME === 'deserto' && !GIRO && !ossaPronte()) S(ossaLoad(), 'Balena'); if (THEME === 'vita' && !GIRO && !vitaPronto()) S(vitaLoad().then(() => { if (THEME === 'vita') rebuildRoad(); }), 'Origini'); if (THEME === 'jazz' && !GIRO) { if (!jazzPronto()) S(jazzLoad().then(() => { if (THEME === 'jazz') rebuildRoad(); }), 'Jazz'); if (!parataPronta()) S(parataLoad(), 'Parata'); if (!balloPronto()) S(balloLoad(), 'Ballo'); if (!bandaPronta()) S(bandaLoad(), 'Banda'); if (!sognoPronto()) S(sognoLoad(), 'Sogno'); } if (trackNow() === 'coast' && !isolaReady()) S(isolaLoad().then(() => { if (trackNow() === 'coast' && ['menu', 'intro', 'count'].includes(phase)) rebuildRoad(); }), 'Isola'); if (THEME === 'roma' && !romaReady()) S(romaLoad().then(() => { if (THEME === 'roma') rebuildRoad(); }), 'Roma'); }
renderDist();
// ---- minimap (Mario Kart Tour style: the whole course outline at the middle of the right edge) ----
const mmC = $('mmap'), mmX = mmC.getContext('2d'), mmBg = document.createElement('canvas'), mm = { s0: 0, s1: 1, ca: 1, sa: 0, cx: 0, cz: 0, k: 1, t: 0 };
const MMW = 112, MMH = 150, MMR = 2;
function mmP(x, z) { const dx = x - mm.cx, dz = z - mm.cz; return [MMW / 2 + (dx * mm.ca - dz * mm.sa) * mm.k, MMH / 2 - (dx * mm.sa + dz * mm.ca) * mm.k]; }
function buildMap() {
  mm.s0 = Math.max(0, (RIP ? 30 : st.s) - 20); /* (the whole course also when a race goes on from the middle) */ mm.s1 = rotta() ? rotta().nido + 12 : sGoal + 40; if (THEME === 'arena') { mm.s0 = 0; mm.s1 = 1600; } const n = 120, P = [];
  for (let i = 0; i <= n; i++) { const p = pathAt(mm.s0 + (mm.s1 - mm.s0) * i / n, {}); P.push([p.x, p.z]); }
  // rotate so the start→finish direction points up the screen, then fit the box; the courses with a shape of their own turn the way that shows them largest
  let a = Math.atan2(P[n][0] - P[0][0], P[n][1] - P[0][1]); if (isStrada() || rotta()) { let best = 0; for (let i = 0; i < 24; i++) { const q = i / 24 * Math.PI * 2, c = Math.cos(q), d = Math.sin(q); let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; for (const [x, z] of P) { const rx = x * c - z * d, ry = x * d + z * c; x0 = Math.min(x0, rx); x1 = Math.max(x1, rx); y0 = Math.min(y0, ry); y1 = Math.max(y1, ry); } const k = Math.min((MMW - 22) / (x1 - x0), (MMH - 22) / (y1 - y0)) * (1 + 0.06 * Math.cos(q)); if (k > best) { best = k; a = q; } } }
   mm.ca = Math.cos(a); mm.sa = Math.sin(a);
  let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
  for (const [x, z] of P) { const rx = x * mm.ca - z * mm.sa, ry = x * mm.sa + z * mm.ca; x0 = Math.min(x0, rx); x1 = Math.max(x1, rx); y0 = Math.min(y0, ry); y1 = Math.max(y1, ry); }
  mm.k = Math.min((MMW - 22) / Math.max(1, x1 - x0), (MMH - 22) / Math.max(1, y1 - y0));
  const mx = (x0 + x1) / 2, my = (y0 + y1) / 2; mm.cx = mx * mm.ca + my * mm.sa; mm.cz = -mx * mm.sa + my * mm.ca;
  mmBg.width = MMW * MMR; mmBg.height = MMH * MMR; const g = mmBg.getContext('2d'); g.setTransform(MMR, 0, 0, MMR, 0, 0); g.lineCap = g.lineJoin = 'round';
  const line = (w, c) => { g.beginPath(); P.forEach(([x, z], i) => { const [u, v] = mmP(x, z); i ? g.lineTo(u, v) : g.moveTo(u, v); }); g.lineWidth = w; g.strokeStyle = c; g.stroke(); };
  line(11, 'rgba(59,31,79,.35)'); line(8, '#fff4de'); line(4.5, THEME === 'roma' ? '#c9a57a' : THEME === 'deserto' ? '#c9764a' : THEME === 'citta' ? '#6a4fa8' : THEME === 'jazz' ? '#d08a2c' : THEME === 'vita' ? '#3fae8c' : THEME === 'libro' ? '#cf7a4a' : THEME === 'dolci' ? '#c8793e' : THEME === 'capovolta' ? '#c79a5a' : THEME === 'arena' ? '#7a4dff' : THEME === 'neve' ? '#8fb4dc' : THEME === 'vulcano' ? '#8a3324' : THEME === 'faro' ? '#5f8a94' : THEME === 'costa' ? '#58a860' : THEME === 'isola' ? '#4fb8b4' : rotta() ? '#6d9a4a' : '#5a6f7a');
  const giro = THEME === 'arena', [gx, gy] = giro ? [0, 0] : mmP(...(p => [p.x, p.z])(pathAt(rotta() ? rotta().nido : sGoal, {})));
  if (!giro) { g.fillStyle = '#fff'; g.beginPath(); g.arc(gx, gy, 6.5, 0, 7); g.fill(); }
  if (!giro) for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { g.fillStyle = (i + j) % 2 ? '#fff' : '#111'; g.fillRect(gx - 4 + i * 2, gy - 4 + j * 2, 2, 2); }
  mmC.width = MMW * MMR; mmC.height = MMH * MMR; mm.t = 9;
}
function drawMap(dt) {
  if ((mm.t += dt) < 1 / 15 || mmC.classList.contains('off')) return; mm.t = 0; // 15 updates a second is plenty
  mmX.setTransform(1, 0, 0, 1, 0, 0); mmX.clearRect(0, 0, mmC.width, mmC.height); mmX.drawImage(mmBg, 0, 0); mmX.setTransform(MMR, 0, 0, MMR, 0, 0);
  const dot = (s, u, r, c) => { const w = worldAt(THEME === 'arena' ? s % 1600 : clamp(s, mm.s0, mm.s1), u), [x, y] = mmP(w.x, w.z); mmX.beginPath(); mmX.arc(x, y, r, 0, 7); mmX.fillStyle = c; mmX.fill(); mmX.lineWidth = 1.6; mmX.strokeStyle = '#fff'; mmX.stroke(); };
  for (const b of bots) if (b.on) dot(b.s, b.u, 3.6, b.def.anc ? '#8a5cff' : '#' + b.def.kart.toString(16).padStart(6, '0'));
  if (THEME === 'arena') arena.mappa(dot);
  dot(st.s, st.u, 5, '#e8553f');
}
function placeGoal() { if (THEME === 'arena') { libera(goal, nest); goal = nest = null; setPad(-1e9); sGoal = goalLen = 1e9; buildMap(); return; } /* (round and round: there is no finish) */ if (!GIRO) return placeGoal0(); const o = useTheme(TOUR[TOUR.length - 1][1]); placeGoal0(); useTheme(o); }
function placeGoal0() {
  libera(goal, nest);
  const da = RIP ? 30 : st.s; /* (a race that goes on from the middle has the same finish as the one that began at the start) */ sGoal = da + RACE_SEC * AVG; setPad(-1e9); if (isStrada()) setPad(sGoal); if (THEME === 'vita' && !GIRO) { sGoal = 4790; setPad(sGoal); } if (THEME === 'roma') { sGoal = da + ROMA_L; /* one lap: the finish is back at the start line */ } else if (VOLO()) sGoal = rotta().nido + 60; else if (!isStrada()) {
    // the nest must be visible from the road: no sea, chasm or tunnel around, and no cliff between the road and the beach
    const okG = g => ![-160, -80, 0, 60, 120].some(d => seaDip(g + d) > 0 || chasmK(g + d, 30)) && !inTunnel(g, 120) && (THEME === 'roma' || roadY(g + 62) - heightAt(g + 62, 26) < 7 && roadY(g) - heightAt(g + 40, 26) < 9);
    const g0 = sGoal; for (let k = 0; k < 150; k++) { const g = g0 + (k % 2 ? 1 : -1) * Math.ceil(k / 2) * 20; if (g > st.s + 600 && okG(g)) { sGoal = g; break; } } } goalLen = Math.max(1, sGoal - da); expMillet = Math.max(10, Math.round(cinqueQui() * goalLen / ((THEME === 'vita' ? 4790 : 4350) - 30))); renderStars();
  buildMap();
  goal = makeGoal(THEME === 'vita' ? striscione() : null); if (VOLO()) goal.visible = false; const p = worldAt(sGoal, 0); pathAt(sGoal, tmp);
  fondi(goal); goal.position.set(p.x, roadY(sGoal), p.z); goal.rotation.y = tmp.h; scene.add(goal); goal.userData.si = goal.visible;
  const sN = sGoal + 62, uN = 26, pn = worldAt(sN, uN), pq = worldAt(sN - 6, 19); isolaGoal(pq.x, pq.z, 25); pathAt(sN, tmp);
  nest = makeNest(); nest.position.set(pn.x, Math.max(0.2, heightAt(sN, uN)) - 0.5, pn.z); nest.rotation.y = tmp.h; { const co = !GIRO && THEME === 'vulcano' && (forma().porta ? cuoreSfondo() : forma().cono); if (co) nest.rotation.y = Math.atan2(co[0] - pn.x, co[1] - pn.z) + Math.PI + 0.04 - Math.atan2(-8, 6.5); } /* the last picture looks at the nest with the volcano right behind it */ if (THEME === 'villa' && !GIRO) nest.position.y = roadY(sN) + 4.35; /* on the velvet cushion of the ballroom (s_ballo.py) */ nest.scale.setScalar(2); scene.add(nest);
  nest.userData.base = nest.position.clone(); if (VOLO()) nest.visible = false; else chiamaFamiglia(); nest.userData.si = nest.visible;
}
// ---------- the finish: deliver the millet to the giant mother cockatiel ----------
// the card of the result covers a part of the screen: the picture of the nest moves into the part that stays free and shrinks to fit there
const CORN = { x: 0, y: 0, k: 1, t: 0, dx: 0, dy: 0, dk: 1, su: false };
function incornicia(dt) { const W = innerWidth, H = innerHeight; if (phase !== 'finish') { if (CORN.su) { CORN.su = false; CORN.x = CORN.y = CORN.dx = CORN.dy = 0; CORN.k = CORN.dk = 1; camera.zoom = 1; if (phase !== 'menu') camera.clearViewOffset(); } return; }
  CORN.t -= dt; if (CORN.t < 0) { CORN.t = 0.3; if ($('result').classList.contains('hide')) { CORN.dx = CORN.dy = 0; CORN.dk = 1; } else { const r = $('rCard').getBoundingClientRect(); if (W >= H) { CORN.dx = Math.max(0, W - r.left) / 2; CORN.dy = 0; CORN.dk = 1; } else { const F = clamp(H - $('rCard').offsetHeight, H * 0.3, H); CORN.dx = 0; CORN.dk = clamp(F / H / 0.66, 0.6, 1); CORN.dy = (H - F) / 2 - (VOLO() ? 0 : 0.12 * H * CORN.dk) * (F < H ? 1 : 0); } } }
  const k = 1 - Math.exp(-dt * 3); CORN.x = lerp(CORN.x, CORN.dx, k); CORN.y = lerp(CORN.y, CORN.dy, k); CORN.k = lerp(CORN.k, CORN.dk, k); if (!CORN.su && CORN.dk === 1 && !CORN.dx && !CORN.dy) return; CORN.su = true; camera.zoom = CORN.k; camera.setViewOffset(W, H, Math.round(CORN.x), Math.round(CORN.y), W, H); }
const gifts = [];
// cockatiel whistle: a pure tone with vibrato that slides between notes, like a real tiel singing a tune
function wNote(f0, f1, t, dur, vol = 0.11) {
  if (!AC || !soundOn) return; const o = AC.createOscillator(), g = AC.createGain(), lf = AC.createOscillator(), lg = AC.createGain();
  o.type = 'sine'; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + dur * 0.8);
  lf.frequency.value = 7; lg.gain.value = f0 * 0.018; lf.connect(lg); lg.connect(o.frequency);
  g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(vol, t + 0.025); g.gain.setValueAtTime(vol, t + dur * 0.7); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  o.connect(g); g.connect(eng.canto); o.start(t); lf.start(t); o.stop(t + dur + 0.05); lf.stop(t + dur + 0.05);
}
let wIdx = 0; const GRANDI = { deserto: [[2010, 2150, 1], [3040, 3262], [3480, 3700, 1]], neve: [[3870, 4292]], vita: [[1886, 2262, 1]], vulcano: [[862, 1046, 1]], capovolta: [[1860, 1962], [2392, 2792, 1]] }; let senzaM = false; // (where the boxes with the items and the little map would cover something that has to be seen whole; 1: only the map goes)
// famous tunes that pet cockatiels are known to whistle (all public domain), sung in the cockatiel's high whistle range.
// Each note: [semitones from C6 (null = rest), length in beats]
const SONGS = {
  // "Tanti auguri a te": the chicks were just born, so it is their birthday!
  auguri: { beat: 0.3, n: [[-5, .75], [-5, .25], [-3, 1], [-5, 1], [0, 1], [-1, 2], [-5, .75], [-5, .25], [-3, 1], [-5, 1], [2, 1], [0, 2], [-5, .75], [-5, .25], [7, 1], [4, 1], [0, 1], [-1, 1], [-3, 2], [5, .75], [5, .25], [4, 1], [0, 1], [2, 1], [0, 2.5]] },
  // "La Cucaracha", a cockatiel favourite
  cucaracha: { beat: 0.19, n: [[-5, 1], [-5, 1], [-5, 1], [0, 2], [4, 3], [null, 1], [-5, 1], [-5, 1], [-5, 1], [0, 2], [4, 3], [null, 1], [0, 1.5], [0, .5], [-1, 1], [-1, 1], [-3, 1], [-3, 1], [-5, 4]] },
  // "Pop Goes the Weasel"
  weasel: { beat: 0.17, n: [[0, 2], [0, 1], [2, 2], [2, 1], [4, 1], [7, 1], [4, 1], [0, 3], [-5, 1], [0, 2], [0, 1], [2, 2], [2, 1], [4, 3], [0, 3], [0, 2], [0, 1], [2, 2], [2, 1], [4, 1], [7, 1], [4, 1], [0, 3], [9, 3], [2, 2], [5, 1], [4, 3], [0, 3]] },
  // the first bars of Chopin's funeral march: in the villa, for whoever comes with a single star
  funebre: { beat: 0.42, n: [[-2, 1], [-2, .75], [-2, .25], [-2, 1], [1, .75], [0, .25], [0, .75], [-2, .25], [-2, .75], [-3, .25], [-2, 1.5]] },
  // Cena con delitto, for whoever comes among the first: the king of the mountain goes on tiptoe, then faster and faster (Grieg, 1875); a click of the beak on the long notes
  antro: { beat: 0.25, va: 0.42, n: [[-1, 1], [1, 1], [2, 1], [4, 1], [6, 1], [2, 1], [6, 2, 1], [5, 1], [1, 1], [5, 2, 1], [4, 1], [0, 1], [4, 2, 1], [-1, 1], [1, 1], [2, 1], [4, 1], [6, 1], [2, 1], [6, 1], [11, 1], [9, 1], [6, 1], [2, 1], [6, 1], [9, 2, 1], [null, 1.5], [11, 1, 1], [null, 1], [11, 3]] },
  // and for whoever comes later the great organ of Bach, as far as a cockatiel can manage it: the last note is a little flat
  toccata: { beat: 0.30, n: [[9, .25], [7, .25], [9, 3], [null, .6], [7, .25], [5, .25], [4, .25], [2, .25], [1, 1.2], [2, 2.4], [null, .5], [-3, .25], [-5, .25], [-3, 2], [null, .4], [-8, .75], [-7, .75], [-11, .9], [-10.4, 2.4]] },
  // a soft call to the chicks
  richiamo: { beat: 0.3, n: [[7, 1], [4, 1.6], [null, .6], [7, 1], [4, 1.8]] },
  // "Shave and a haircut... two bits!"
  barba: { beat: 0.22, n: [[0, 1], [-5, .5], [-5, .5], [-3, 1], [-5, 1], [null, 1], [-1, 1], [0, 1.5]] },
};
// what is sung at the nest has a voice of its own: whoever sets off again while the mother is still whistling takes it away (two tunes are never heard together)
const canto = k => { const g = eng?.canto?.gain; if (g) { g.cancelScheduledValues(AC.currentTime); g.setTargetAtTime(k, AC.currentTime, 0.05); } };
const becco = t => { const o = AC.createOscillator(), g = AC.createGain(); o.type = 'square'; o.frequency.setValueAtTime(2300, t); o.frequency.exponentialRampToValueAtTime(820, t + 0.016); g.gain.setValueAtTime(0.055, t); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.030); o.connect(g); g.connect(eng.canto); o.start(t); o.stop(t + 0.04); };
const quanto = (name, beat = SONGS[name].beat) => SONGS[name].n.reduce((a, x, i, L) => a + x[1] * beat * (1 - (SONGS[name].va || 0) * i / L.length), 0); // how long a tune lasts
function sing(name, beat = SONGS[name].beat) {
  if (!AC || !soundOn) return 2; const song = SONGS[name]; let tt = AC.currentTime + 0.05;
  song.n.forEach(([sm, len, toc], i) => { const d = len * beat * (1 - (song.va || 0) * i / song.n.length); if (sm !== null) { const f = 1047 * Math.pow(2, sm / 12); wNote(f * 0.96, f, tt, d * 0.9, 0.1); } if (toc) becco(tt + d * 0.5); tt += d; });
  return tt - AC.currentTime;
}
// and every time, when the tune is over, the whistle that every cockatiel learns first: fiu... fiuuu! One clean voice: it runs up, stops for a breath, leaps up again and slides slowly down. da: in how many seconds; it says when all is over
function fiuFiu(da, vol = 0.11) { if (!AC || !soundOn || !eng?.canto) return da; const t = AC.currentTime + da, N = 48, soffia = (t0, dur, f) => { const F = new Float32Array(N), V = new Float32Array(N); for (let i = 0; i < N; i++) { const x = i / (N - 1); F[i] = f(x) * (1 + 0.006 * Math.sin(x * dur * 2 * Math.PI * 26)); V[i] = Math.max(0.0001, vol * Math.min(1, x * dur / 0.03) * Math.min(1, (1 - x) * dur / 0.07) * (0.82 + 0.18 * Math.sin(Math.PI * x))); }
    for (const [m, v] of [[1, 1], [2, 0.10], [3, 0.025]]) { const o = AC.createOscillator(), g = AC.createGain(); o.type = 'sine'; o.frequency.setValueCurveAtTime(F.map(q => q * m), t0, dur); g.gain.setValueCurveAtTime(V.map(q => q * v), t0, dur); o.connect(g); g.connect(eng.canto); o.start(t0); o.stop(t0 + dur + 0.02); } };
  soffia(t, 0.40, x => 1180 * (2950 / 1180) ** (x * x * (3 - 2 * x))); soffia(t + 0.56, 0.86, x => x < 0.30 ? 1350 * (2650 / 1350) ** Math.sin(x / 0.30 * Math.PI / 2) : 2650 * (1020 / 2650) ** (((x - 0.30) / 0.70) ** 1.25)); return da + 1.46; }
function whistle(kind) {
  if (!AC) return 2; const t = AC.currentTime + 0.02;
  if (kind === 'sad') { wNote(1400, 900, t, 0.6, 0.09); wNote(1100, 650, t + 0.7, 0.9, 0.08); return 1.4; }
  const list = kind === 'joy' ? ['auguri', 'cucaracha', 'weasel'] : ['cucaracha', 'barba', 'weasel'];
  const dur = sing(list[wIdx++ % list.length]);
  if (kind === 'joy') for (let k = 0; k < 5; k++) beep(3200 + Math.random() * 700, 3800, 0.06, 0.035, 'sine');
  return dur;
}
// "Misura fluidità" (Impostazioni): the numbers of the race that has just ended, on the end card
function paginaFluida() { const e = $('rFlu'), m = misura.on ? misuraConti() : null; e.hidden = !m; if (!m) return; const dove = m.posti.length ? 'Più lento al metro ' + m.posti.map(q => `${q.s} (${q.f})`).join(', ') : 'Uguale dall\'inizio alla fine', ferma = m.quanti ? `${m.quanti} ${m.quanti === 1 ? 'fermata' : 'fermate'}: ` + m.blocchi.map(q => `metro ${q.s}, ${q.ms} ms`).join('; ') : 'Nessuna fermata', r = reteConti(), v = x => x.toFixed(1).replace('.', ',');
  e.innerHTML = `<b>${m.media}</b> immagini al secondo, mai meno di <b>${m.minimo}</b><small>${dove}. ${ferma}.</small><small>Ritmo ${Math.round(1000 / m.tempo)}, schermo ${m.schermo}, nitidezza ${String(m.pr).replace('.', ',')} su ${m.punti}, calcolo ${String(m.cpu).replace('.', ',')} ms</small><small>Rete: ${v(r.mb)} MB, ${r.ora < 0.1 ? 'già tutti in memoria' : `${v(r.ora)} scaricati ora a ${v(r.mbit)} Mbit/s`}. Menu in ${v(r.menu)} s, ${r.gara} file arrivati in gara</small>`; }
function finish() { ripresaVia();
  canto(1); phase = 'finish'; finishT = 0; passoSalva(); paginaFluida(); st.stalled = false; $('manTip').style.display = 'none'; birdsHome = true; cheerT = 3; suona('festa', 0.50, 1, 0, 0.9); if (frenzyT > 0) endFrenzy(); if (music) music.stop();
  flash('Al nido!', '#ffe680'); for (let k = 0; k < 4; k++) setTimeout(chirp, k * 250);
  if (!suona(posNow === 1 ? 'traguardo' : 'arrivati', 0.62)) [523, 659, 784, 1047].forEach((f, i) => setTimeout(() => beep(f, f, i < 3 ? 0.15 : 0.5, 0.07, 'triangle'), i * 160));
  for (const b of extraBirds) { b.visible = true; b.userData.arriva = true; b.userData.volo = null; b.position.copy(carW).add(new THREE.Vector3((Math.random() - .5) * 40, 15, (Math.random() - .5) * 40)); }
  const t = raceT, best = bestOf(goalSec), rec = !best || t < best; if (rec) localStorage.setItem(recKey(goalSec), t.toFixed(2));
  const stars = VOLO() ? (volRes ? volRes.stars : 4) : starsFor(st.seeds, posNow); { const D = bots.filter(b => b.on).map(b => b.arr ? 60 : b.s - st.s); rivaliEsito(posNow, D.length ? -Math.max(...D) : 0, meta.profile.stats); } localStorage.setItem('pulli_stars_' + goalSec, Math.max(stars, +localStorage.getItem('pulli_stars_' + goalSec) || 0));
  stellineSpegni(); fin = { stars, kind: stars >= 5 ? 'joy' : stars >= 3 ? 'happy' : 'sad', seeds: st.seeds, stelle: st.stelle, dst: 0, dsT: 0, sent: 0, sendT: 0, whT: 0, verdict: false };
  if (VOLO()) Object.assign(fin, { kind: volRes && volRes.inNest ? 'joy' : 'happy', seeds: 0, verdict: true, vT: -20 });
  $('rTime').textContent = fmt(t); $('rBest').textContent = rec ? 'Nuovo record di tempo!' : 'Record: ' + fmt(best); $('rPos').textContent = posNow + '°'; $('rPos').className = 'p' + posNow;
  $('rStars').textContent = starStr(stars); $('rSeeds').textContent = st.seeds;
  $('rTarget').textContent = stars > 4 ? 'Il massimo!' : posNow < 2 ? 'Per 5 stelle servono ' + expMillet + ' spighe' : st.seeds >= expMillet ? 'Per 5 stelle serve il primo posto' : 'Per 5 stelle: primo posto e ' + expMillet + ' spighe';
  meta.renderResults(meta.finishRun({ pos: posNow, stars, seeds: st.seeds, time: t, nested: VOLO() && volRes && volRes.inNest, classe })); dettaglio(); if (rec) saveGhost(t);
  if (VOLO()) $('rTarget').textContent = volRes && volRes.lungo ? 'Per 5 stelle scendi un po\' prima' : volRes && volRes.inNest ? 'Il massimo!' : 'Per 5 stelle atterra dentro il nido';
  if (VOLO()) $('rTitle').textContent = volRes && volRes.lungo ? 'Tuffo nel nido!' : volRes && volRes.inNest ? 'Dritti nel nido!' : 'Atterraggio riuscito!'; else $('rTitle').textContent = temaNido() === 'libro' ? ['', 'Un pulcino', 'Due pulcini', 'Tre pulcini', 'Quattro pulcini', 'Cinque pulcini'][stars] + ' e un draghetto' + (stars === 1 ? '... volati via!' : '!') : ['', 'Un pulcino solo... la mamma è volata via', 'Due pulcini, e tre uova ancora chiuse', 'Tre pulcini felici!', temaNido() === 'costa' ? 'Quattro pulcini, e un uovo misterioso!' : 'Quattro pulcini felici!', THEME === 'vita' && !GIRO ? 'Quattro pulcini e una sorpresa!' : temaNido() === 'costa' ? 'Quattro pulcini e un pavoncino!' : 'Sono nati tutti e cinque!'][stars];
}
// The nest: the light copy leaves its place to the family made in Blender when you arrive (famiglia.js)
const LUCE_NIDO = { vulcano: 0.72, jazz: 0.36, isola: 0.72, deserto: 0.80 }; // how much light the family needs, against the sunset
let carillon = null; const BATT = 0.34, soloFam = U => { U.pivot.visible = false; for (const e of U.eggs) e.eg.visible = false; }, nidoVivo = () => { const U = nest.userData; if (!U.fam && famigliaPronta()) U.fam = famiglia(nest, tema(temaNido())); if (U.fam) soloFam(U); return U.fam; };
// the family is made before the start too, and waits hidden: made on arrival it stopped the picture for a moment
const nidoPresto = () => { const U = nest.userData; if (U.fam || U.pronto || !famigliaPronta()) return; nidoMagro(nest); /* (the light shapes are taken from the nest as it is before the living family comes) */ const F = nidoVivo(); if (F && U.lontano) F.g.visible = false; };
// however many the stars, the mother whistles: "Tanti auguri" for five, "La Cucaracha" for four, "barba e capelli" for three, a soft call before the lullaby for two, a sad one for one.
// It starts when the chicks are born, or at once if somebody touches the screen to go on (the card used to arrive before her). Only when she has finished does the music come back
const canzone = n => (THEME === 'villa' ? ['', 'funebre', 'toccata', 'toccata', 'antro', 'antro'] : ['', '', 'richiamo', 'barba', 'cucaracha', 'auguri'])[n]; // the villa has tunes of its own
function mammaFischia() { if (!fin || fin.fischio || phase !== 'finish' || VOLO()) return; fin.fischio = true; const n = fin.stars, F = nest.userData.fam, su = soundOn && sfxOn && AC && eng?.wb && carillon, poi = (tra, f) => setTimeout(() => { if (phase === 'finish') f(); }, tra * 1000), brano = (id, r, tra) => music && poi(tra, () => { music.play(id); music.setRate(r); });
  const c = canzone(n), d0 = c ? sing(c, c === 'auguri' ? BATT : undefined) : whistle('sad'), d = fiuFiu(d0 + 0.28, n === 1 ? 0.07 : 0.11); if (c === 'auguri' && su) carillon.accompagna(BATT); if (F && n === 5) poi(d0 + 0.2, () => { F.M.canta = Math.max(F.M.canta, 1.6); });
  if (F && n < 5) { F.M.canta = d - 0.3; F.dura = Math.max(F.dura, finishT - fin.vT + d + 0.9); }
  if (n === 5) brano('joy', 1, d + 1.2); else if (n > 2) brano('joy', n === 4 ? 0.85 : 0.75, d + 0.4); else if (n === 1) brano('sad', 1, d + 0.3); else if (su) poi(d + 0.3, () => carillon.ninna()); }
function nidoVia() { const F = nidoVivo(), n = fin.stars, su = soundOn && sfxOn && AC && eng?.wb; if (su) carillon ||= suoniNido(AC, eng.canto, eng.wb); const stella = i => { const q = $('verdict').children[i]; if (q) q.className = 'si'; }; if (!F) { for (let i = 0; i < n; i++) setTimeout(() => stella(i), 300 * i); return; }
  F.via(n, { beat: BATT, stella, rumore: (...a) => phase === 'finish' && suona(...a), suono: (id, i) => { if (su && phase === 'finish') carillon.suona(id, i); }, canta: () => { mammaFischia(); const c = canzone(5); return quanto(c, c === 'auguri' ? BATT : undefined); } }); }
addEventListener('pointerdown', () => { if (phase === 'finish' && fin && fin.verdict && !fin.shown && !VOLO() && finishT - fin.vT > 2.5) fin.salta = true; }); // whoever has already seen it goes on with a touch
function updateFinish(dt) {
  const t = finishT, ud = nest.userData, mom = ud.pivot, nTop = nest.position.clone().add(new THREE.Vector3(0, 8.4, 0));
  // millet flies from the car into the nest, one spike after another
  const ns = Math.min(fin.stelle || 0, 14), grani = fin.seeds - VALE * (fin.stelle || 0), vis = Math.min(grani, 40), resto = () => { $('seedN').textContent = Math.round((ns ? VALE * fin.stelle * (1 - fin.dst / ns) : 0) + (vis ? grani * (1 - fin.sent / vis) : 0)); };
  if (t > 2.6 && fin.dst < ns) { fin.dsT -= dt; if (fin.dsT <= 0) { fin.dsT = 0.13; dona(scene, carW.clone().add(new THREE.Vector3(0, 1.6, 0)), nTop.clone().add(new THREE.Vector3(0, 5.2, 0)), fin.dst, ns); fin.dst++; resto(); const f = 784 * 2 ** ([0, 2, 4, 7, 9][fin.dst % 5] / 12 + Math.floor(fin.dst / 5) / 2); beep(f, f * 1.02, 0.25, 0.05, 'triangle'); } }
  if (t > 3 && fin.dst >= ns && fin.sent < vis) { fin.sendT -= dt; while (fin.sendT <= 0 && fin.sent < vis) { fin.sendT += 2.2 / vis; fin.sent++;
    let g = gifts.find(x => !x.visible); if (!g) { g = makeMillet(true); g.scale.setScalar(0.9); scene.add(g); gifts.push(g); }
    g.visible = true; g.userData.a = carW.clone().add(new THREE.Vector3(0, 1.4, 0)); g.userData.t = 0; g.position.copy(g.userData.a); ding(); resto(); } }
  for (const g of gifts) { if (!g.visible) continue; const u = g.userData; u.t += dt / 0.9; const k = Math.min(1, u.t);
    g.position.lerpVectors(u.a, nTop, k); g.position.y += Math.sin(Math.PI * k) * 5; g.rotation.y += dt * 9;
    if (k >= 1) { g.visible = false; for (let i = 0; i < 5; i++) emit(nTop, new THREE.Vector3((Math.random() - .5) * 4, 2 + Math.random() * 2, (Math.random() - .5) * 4), 0xffe680, 0.7, 0.5, true, 4, true); } }
  if (t > 3 && fin.dst >= ns && fin.sent >= vis && !fin.verdict && t > 6 && (famigliaPronta() || t > 14)) { fin.verdict = true; fin.vT = t; const v = $('verdict'); v.innerHTML = '<i>★</i>'.repeat(5); v.classList.add('show'); nidoVia(); }
  const since = fin.verdict ? t - fin.vT : -1;
  // the family (famiglia.js) plays its story: one chick for every star
  const F = ud.fam; if (F) { F.camP.copy(nest.worldToLocal(tv.copy(camera.position))); if (!fin.verdict) { const g = gifts.find(x => x.visible); F.M.mira.copy(g ? nest.worldToLocal(tv.copy(g.position)) : F.camP); } F.tick(dt, T); if (since > F.parte) { const k = since - F.parte; // one star only: the nest goes away over the land, with the two of them on it
      nest.position.copy(ud.base).add(tv.set(0, k * k * 1.4 + k * 1.2, 0)).addScaledVector(tv.set(Math.cos(nest.rotation.y), 0, -Math.sin(nest.rotation.y)), k * k * 2.6); nest.rotation.z = Math.sin(T * 2) * 0.07 * Math.min(1, k); } }
  else mom.position.y = 2.25 + 0.04 * Math.sin(T * 1.5);
  if (F && fin.stars < 5 && since > F.nati + 0.1) mammaFischia();
  if (fin.verdict && (since > (F ? F.dura : 5) || fin.salta) && !fin.shown) { fin.shown = true; mammaFischia(); $('verdict').classList.remove('show'); $('result').classList.remove('hide'); $('hud').classList.remove('racing'); }
  if (fin.shown && !fin.cart && fin.stars > 1 && F && !VOLO() && since > F.nati + 0.6) { fin.cart = true; cartolina({ sec: goalSec, tempo: $('rTime').textContent, stelle: fin.stars, vista: cartolinaDa, bolli: GIRO ? postaPresi() : null }); } // (it is made while the card comes up: nobody notices the picture that is drawn twice)
}
// the postcard (scatti.js) is taken from the other side of the road, a little in front of the kart and from above: the two friends, and behind them the nest with the mother and the chicks.
// It looks where everything fits, whatever the nest. q: how wide the picture is, against the height of the screen
function cartolinaDa(C, q) {
  const da = (o, f, l, y) => o.clone().addScaledVector(fwd, f).addScaledVector(left, l).add(tv.set(0, y, 0)), N = nest.position, P = [da(carW, -3.6, -2.8, -0.9), da(carW, 3.4, 0, 0), da(N, 0, 0, 15.5), da(N, 8.5, 0, 5), da(N, -9, 0, 6)], v = new THREE.Vector3(), D = new THREE.Vector3(); let t = 0.5;
  C.position.copy(da(carW, 6.5, -12, 7.2 + 0.6 * Math.max(0, N.y - carW.y))); for (const p of P) D.add(v.copy(p).sub(C.position).normalize()); C.up.set(0, 1, 0);
  for (let i = 0; i < 4; i++) { C.lookAt(v.copy(C.position).add(D)); C.updateMatrixWorld(); let a = 9, b = -9, c = 9, d = -9; for (const p of P) { v.copy(p).applyMatrix4(C.matrixWorldInverse); const x = v.x / -v.z, y = v.y / -v.z; a = Math.min(a, x); b = Math.max(b, x); c = Math.min(c, y); d = Math.max(d, y); } t = Math.max(b - a, d - c) / 2; D.set((a + b) / 2, (c + d) / 2, -1).transformDirection(C.matrixWorld); }
  C.fov = 2 * Math.atan(Math.min(t * 1.03, 0.62) / q) * 57.2958; C.updateProjectionMatrix(); }
function resetRace(toHome) { RIP = null; ripresaVia(); arena.via(); ghirlandeVia(); postaVia(); giroVia(); canto(0); if (eng && eng.ecoW) eng.ecoW.gain.setTargetAtTime(0, AC.currentTime, 0.1); if (tuboK) { tuboK = false; eng?.uwLP?.frequency.setTargetAtTime(20000, AC.currentTime, 0.1); } /* whoever leaves from inside a cave does not carry its echo along */ compagnieVia(); vistaVia(); ricorda(scene, true); if (gioco) { giocoFine(gioco, GIO); gioco = null; if (THEME === 'sala' || THEME === 'artico') { setTheme(trackOf(goalSec)); applyTheme(THEME); dayKShown = -1; } } nuovaGara(); colateVia(); stellineVia(scene);
  volPeopleBack();
  planataEsce(); aereiEsce(); tuttiInAereo(false); setRotta(null); st.volRoll = false;
  for (const [, g] of chunks) dropChunk(g);
  chunks.clear(); boats.length = 0; if (frenzyT > 0) endFrenzy();
  Object.assign(st, ST0); st.uv = 0; cera = 0; stormoVia(); doniVia(); assettoVia(); GR.ok = false; GR.x = 0; for (const b of bots) b.lat = b.bec = b.gr = undefined; slots = [null, null, null]; digiuno = 0; GI.spegni(); roll = 0; RU.via(); fineRoll(false); magnetT = ibiscoT = oroT = speedT = 0; paint.emissive.setHex(0); for (const q of semi) scene.remove(q.m); semi.length = 0; for (const f of rubate) f.visible = false; for (const b of extraBirds) if (b.userData.caccia) { b.userData.caccia = null; b.scale.setScalar(1); } $('seedN').textContent = 0;
  for (const f of [...flies, ...gifts, ...cocos]) f.visible = false; for (const m of loose) m.m.visible = false; for (const b of bots) { b.mesh.visible = false; b.on = false; b.ap = 0; if (b.ala) b.ala.visible = false; } for (const e of eggs) scene.remove(e.m); eggs.length = 0; goldRain = 0; fin = null; driver.hug = passenger.hug = 0; $('verdict').classList.remove('show'); for (const b of extraBirds) b.visible = false; renderStars();
  phase = 'menu'; started = false; raceT = 0; birdsHome = false; camYaw = st.h; firstCam = true; camMode = 0;
  clearSky(); updateChunks(true); renderDist(); meta.renderProfile(); dailyRun = false; clearGold(); if (ghost) ghost.visible = false; $('result').classList.add('hide'); $('start').dataset.screen = toHome ? 'title' : 'modes'; $('start').classList.remove('hide');
  if (music && !ancora) music.play('menu');
}
$('again').onclick = daCapo; $('home').onclick = () => { $('rMore').classList.add('hide'); resetRace(false); }; // (to the courses: from there the arrow goes home)
$('rGarage').onclick = () => { resetRace(true); showScreen('garage'); };
$('rMoreB').onclick = () => { $('rMore').classList.remove('hide'); meta.fillXp(); }; $('rMoreX').onclick = () => $('rMore').classList.add('hide');
// ---------- ghost of the best time: a see-through copy of the car replays the record run ----------
// only for who asks for it (Impostazioni): who does not know it takes it for a mistake
let gMezzo = false, ghost = null, gRec = [], gPlay = null, gT = 0, gJ = 0, gShown = 0, fantasmaOn = localStorage.getItem('pulli_fantasma') === '1';
$('setMis').onclick = () => { misuraCambia(); renderSettings(); };
$('setFan').onclick = () => { fantasmaOn = !fantasmaOn; localStorage.setItem('pulli_fantasma', fantasmaOn ? '1' : '0'); renderSettings(); };
const ghostKey = () => 'pulli_ghost3_' + (goalSec === 30 ? 'valle' : meta.routeKey(goalSec, trackNow())) + ccKey();
function makeGhost() { const g = new THREE.Group(), m = new THREE.Mesh(sagoma(car, isMobile ? 0.11 : 0.07, { colori: false, salta: o => o === glider }), fantasmaM); m.renderOrder = 2; g.add(m); g.userData.firma = leg.firma; scene.add(g); return g; }
// ---------- the light car: while it runs it is seen from behind, so the details smaller than a pixel leave and one simple shape casts the shadow (leggero.js);
// in the garage, in the intro and at the finish everything is there ----------
const CELLA = GFX === 'hd' ? 0 : isMobile ? 0.015 : 0.008, leg = { firma: '', ombra: null, scambi: [], buie: [], ossa: [], on: false }, ridotte = new Map();
function preparaLeggero() {
  alleggerisci(false); let n = 0, t = 0; car.traverse(o => { if (o.isMesh && o !== leg.ombra && !o.userData.ossa) { n++; t += (o.geometry.index || o.geometry.attributes.position).count * (o.visible ? 1 : 2); } }); const f = n + '/' + t; if (f === leg.firma) return; leg.firma = f;
  if (leg.ombra) { car.remove(leg.ombra); leg.ombra.geometry.dispose(); } for (const g of ridotte.values()) if (g) g.dispose(); ridotte.clear(); leg.scambi = []; ossatureVia(leg.ossa); car.updateWorldMatrix(true, true);
  leg.ombra = soloOmbra(new THREE.Mesh(sagoma(car, isMobile ? 0.1 : 0.075, { colori: false, salta: o => o === glider }), ombraM)); leg.ombra.visible = false;
  const troppi = isMobile ? 4000 : 15000, quanti = g => (g.index || g.attributes.position).count / 3; // the heaviest pieces (hands, hair, paint) take a coarser grid
  if (CELLA) car.traverseVisible(o => { if (!o.isMesh || o.isInstancedMesh || !o.geometry.attributes.normal) return; const e = o.matrixWorld.elements, k = Math.hypot(e[0], e[1], e[2]) || 1, id = o.geometry.uuid + k.toFixed(2); if (!ridotte.has(id)) { const targhe = o.isSkinnedMesh ? 0 : 0.17 / k; let g = semplifica(o.geometry, CELLA / k, !!o.material.map, 0.8, targhe); const lim = troppi * (o.material.isMeshPhysicalMaterial && !o.isSkinnedMesh ? isMobile ? 4.2 : 2.2 : 1), ecc = quanti(g) / lim; if (ecc > 1.15) { const q = semplifica(o.geometry, CELLA / k * Math.min(2.4, Math.sqrt(ecc) * 1.08), !!o.material.map, 0.8, targhe); if (q !== o.geometry && quanti(q) < quanti(g)) { if (g !== o.geometry) g.dispose(); g = q; } } ridotte.set(id, g === o.geometry ? null : g); } const g = ridotte.get(id); if (g) leg.scambi.push([o, o.geometry, g]); });
  car.add(leg.ombra); leg.lontana?.dispose(); leg.lontana = null;
  // wheels, steering wheel, wagon, dog: what has the same surface is one thing, whose pieces go on moving by themselves (ossatura.js)
  const poca = new Map(leg.scambi.map(([o, , g]) => [o, g])), pezzi = []; car.traverseVisible(o => { if (o.isMesh && o.layers.mask & 1 && o !== leg.ombra) pezzi.push(o); }); leg.ossa = ossature(car, pezzi, { forma: o => poca.get(o) || o.geometry, sempre: true });
}
// (in the folding town there is another us, and most of the time she is far away: one light shape is enough there. Made before the start, when every piece of the kart is in sight)
function sagomaLontana() { if (THEME === 'capovolta' && !GIRO && !leg.lontana) leg.lontana = sagoma(car, 0.09, { salta: o => o === glider || o === leg.ombra || o.isMesh && !o.children.length && !(o.layers.mask & 1) }); }
function alleggerisci(on) {
  if (on === leg.on || !leg.ombra) return; leg.on = on; for (const [o, piena, poca] of leg.scambi) o.geometry = on ? poca : piena; leg.ombra.visible = on; ossa(leg.ossa, on);
  if (on) { const vai = o => { if (o === glider || o === leg.ombra || !o.visible) return; if (o.isMesh && o.castShadow) { leg.buie.push(o); o.castShadow = false; } for (const f of o.children) vai(f); }; vai(car); } else { for (const o of leg.buie) o.castShadow = true; leg.buie = []; }
}
// a rival: everything when it is beside you, one mesh for each moving part a little further, one single small mesh far away
const VEDI = isMobile ? [5.5, 34] : GFX === 'hd' ? [60, 140] : [24, 60]; let lodFatti = 0;
function vistaBot(b) { const U = b.mesh.userData, d = Math.abs(b.s - st.s), z = U.vista || 0, v = d > VEDI[1] + (z > 1 ? -3 : 3) ? 2 : d > VEDI[0] + (z > 0 ? -1.5 : 1.5) ? 1 : 0;
  if (!U.lod) { if (lodFatti) return; lodFatti = 1; U.tutto = b.mesh.children.filter(o => o.visible); if (isMobile && GFX !== 'hd') { U.vicino = snella(b.mesh, [...U.wings.map(w => w.piv), U.head || U.bird?.userData.head, ...(U.wheels || [])], 0.014, true, null, true); U.vicino(true); } /* on a phone a rival beside you is five or six meshes instead of two hundred; the farther shapes start from that one */ const q = new THREE.Mesh(sagoma(b.mesh, 0.1), lontanoM); q.visible = false; q.userData.keep = true; U.snello = snella(b.mesh, [...U.wings.map(w => w.piv), U.head || U.bird?.userData.head], isMobile ? 0.028 : 0.024, true); U.tutto.push(...b.mesh.children.filter(o => !U.tutto.includes(o))); U.lod = q; b.mesh.add(q); renderer.compileAsync?.(b.mesh, camera, scene).catch(() => {}); }
  if (v === z && U.messo) return; U.messo = true; U.vista = v; U.snello(false); U.vicino?.(v < 2); U.snello(v === 1); if (v === 2 || z === 2) for (const o of U.tutto) if (!o.isMesh) o.visible = v < 2; U.lod.visible = v === 2; }
// the flock that flies with you is small on the screen: on a phone each cockatiel is a body and two wings
function stormoConta() { birds.forEach((b, i) => { b.visible = !(THEME === 'vita' && !GIRO && i > 2) && THEME !== 'villa' && THEME !== 'arena' && THEME !== 'sala' && THEME !== 'artico'; }); } // on the Origini course there is a lot to look at: three of them are enough
let stormoSnello = false; function stormoLeggero() { if (stormoSnello || !isMobile) return; stormoSnello = true; const L = []; for (const b of [...birds, ...extraBirds]) { const v = b.visible, suo = birds.includes(b); b.visible = true; const f = snella(b, b.userData.wings.map(w => w.piv), 0.022, false, null, false, suo); f(true); if (suo) L.push(...f.pezzi); b.visible = v; } const G = new THREE.Group(); G.name = 'stormo'; scene.add(G); ossa(ossature(G, L, { sempre: true }), true); } /* (the seven that always travel with you are drawn all together) */
function startGhost() { gRec = []; gT = 0; gJ = 0; try { gPlay = fantasmaOn ? JSON.parse(localStorage.getItem(ghostKey()) || 'null') : null; } catch (e) { gPlay = null; } if (ghost && ghost.userData.firma !== leg.firma) { scene.remove(ghost); ghost.children[0].geometry.dispose(); ghost = null; } if (gPlay && !ghost) ghost = makeGhost(); if (ghost) ghost.visible = false; $('ghostD').textContent = ''; }
function saveGhost(t) { if (gMezzo) return; /* (a race taken up half way has no beginning to show) */ try { localStorage.setItem(ghostKey(), JSON.stringify({ t, d: gRec })); } catch (e) { } }
const G5 = 5;
function updateGhost(dt) {
  if (phase !== 'race') { if (ghost && phase !== 'finish') ghost.visible = false; return; }
  gT += dt; while (gRec.length / G5 < gT * 10) gRec.push(+st.x.toFixed(2), +carW.y.toFixed(2), +st.z.toFixed(2), +car.rotation.y.toFixed(3), Math.round(st.s * 10) / 10);
  if (!gPlay || !ghost) return; const d = gPlay.d, n = d.length / G5, f = gT * 10, i = Math.floor(f);
  if (i >= n - 1) { ghost.visible = false; } else { const k = f - i, a = i * G5, b = a + G5; let da = d[b + 3] - d[a + 3]; da = ((da + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI;
    ghost.visible = true; ghost.position.set(lerp(d[a], d[b], k), lerp(d[a + 1], d[b + 1], k), lerp(d[a + 2], d[b + 2], k)); ghost.rotation.set(0, d[a + 3] + da * k, 0, 'YXZ'); if (ghost.position.distanceToSquared(car.position) < 30) ghost.visible = false; } // on top of us it would only be a glass box around the kart
  // time gap: when did the record run pass the point where the car is now?
  while (gJ < n - 1 && d[gJ * G5 + 4] < st.s) gJ++; gShown -= dt;
  if (gShown <= 0 && raceT > 2) { gShown = 0.5; const diff = (gT - gJ / 10) / CLASSI[classe], el = $('ghostD'); el.textContent = 'Record ' + (diff > 0 ? '+' : '−') + Math.abs(diff).toFixed(1).replace('.', ',') + ' s'; el.style.color = diff > 0 ? '#ffb0a0' : '#a8ffb8'; }
}
// ---------- golden feathers: three hidden on each route, at the very edge of the road ----------
const featherGeo = (() => { const P = [], V = (x, y, z) => new THREE.Vector3(x, y, z), tri = (a, b, c) => P.push(a.x, a.y, a.z, b.x, b.y, b.z, c.x, c.y, c.z), asse = t => V(0.46 * t * t - 0.14, 2.5 * t - 1.25, 0.26 * Math.sin(Math.PI * t) - 0.13); // a goldsmith's feather: a bent quill, two vanes with their barbs chased one by one (each a low roof that takes the light for itself) and a few of them parted, as on every feather that has really flown
  const punto = (t, e, x, y, z = 0) => { const A = asse(t), B = asse(t + 0.01).sub(A).normalize(); return V(A.x + e * x * B.y + y * B.x, A.y - e * x * B.x + y * B.y, A.z + z - 0.42 * x * x); }, n = 26, T0 = 0.17, T1 = 0.985, tt = x => T0 + (T1 - T0) * x, L = (e, x) => (e > 0 ? 0.40 : 0.58) * Math.pow(Math.sin(Math.PI * Math.min(1, 0.07 + 0.93 * x)), 0.55) * (1.06 - 0.34 * x), su = (e, x) => L(e, x) * (0.42 + 0.62 * x) * (1 - x * x * 0.55);
  for (const e of [1, -1]) for (let i = 0; i < n; i++) { const x0 = i / n, x1 = (i + 1) / n, rotta = e > 0 ? [14] : [7, 17], a = rotta.includes(i) ? 0.34 : 1, b = rotta.includes(i - 1) ? 0.45 : 0, l = (x, k) => punto(tt(x), e, L(e, x) * k, su(e, x) * k), r0 = l(x0, 0.07), r1 = l(x1, 0.07), m0 = l(x0, 0.62), m1 = l(x1, 0.62), o0 = l(x0 + (x1 - x0) * b, b ? 0.97 : 1), o1 = l(x0 + (x1 - x0) * a, a < 1 ? 0.97 : 1), c = (p, q, h, f = 1) => p.clone().lerp(q, 0.5).add(V(0, 0, h)), pt = l((x0 + x1) / 2 + (a - 1 + b) * 0.25 / n, 1.035);
    for (const h of [0.030, -0.030]) { const R = c(r0, r1, h * 0.8), M = c(m0, m1, h), q = (A, B, D) => h * e > 0 ? tri(A, B, D) : tri(A, D, B); q(r0, m0, M); q(r0, M, R); q(R, M, m1); q(R, m1, r1); q(m0, o0, M); q(o0, pt, M); q(pt, o1, M); q(o1, m1, M); } }
  for (const e of [1, -1]) for (let i = 0; i < 5; i++) { const t = 0.115 + 0.014 * i, w = 0.15 + 0.045 * i, A = punto(t, e, 0.01, -0.02), B = punto(t, e, 0.01, 0.035), C = punto(t, e, w * 0.6, 0.07 * (i % 2) - 0.02), D = punto(t, e, w, 0.15 * (i % 2) + 0.03, 0.05 * (i % 3 - 1)); tri(A, C, B); tri(A, B, C); tri(C, D, B); tri(C, B, D); } // (the down at its foot)
  for (let i = 0; i < 9; i++) for (let j = 0; j < 5; j++) { const o = (t, a) => { const c = asse(t), r = 0.074 * (1 - 0.84 * t) * (t < 0.01 ? 0.3 : 1); return V(c.x + Math.cos(a) * r, c.y, c.z + Math.sin(a) * r * 1.5); }, t0 = i / 9 * 0.97, t1 = (i + 1) / 9 * 0.97, a0 = j * Math.PI * 0.4, a1 = a0 + Math.PI * 0.4; tri(o(t0, a0), o(t1, a1), o(t1, a0)); tri(o(t0, a0), o(t0, a1), o(t1, a1)); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.computeVertexNormals(); return g; })();
const goldMat = new THREE.MeshStandardMaterial({ color: 0xffd257, metalness: 0.9, roughness: 0.28, emissive: 0xffc040, emissiveIntensity: 0.34 });
const goldGhostMat = new THREE.MeshStandardMaterial({ color: 0xffe9a0, transparent: true, opacity: 0.45, emissive: 0xffc040, emissiveIntensity: 0.4 });
let golds = [];
function clearGold() { for (const g of golds) scene.remove(g.m); golds = []; }
function placeGold() {
  clearGold(); if (VOLO() || UOVA()) return; const key = meta.routeKey(goalSec, trackNow()), mask = meta.goldMask(key);
  for (let i = 0; i < 3; i++) { let s = sGoal * (0.2 + 0.28 * i) + 37 * i; while (chasmK(s) > 0 || inTunnel(s, 20) || chasmK(s + 15) > 0 || chasmK(s - 15) > 0) s += 25; const lago = !i && verdeOn() ? verdePiuma() : null; if (lago) s = lago.s; // (the first one of the Volcano hangs over the emerald lake, for whoever climbs there)
    const u = lago ? lago.u : (i % 2 ? 1 : -1) * (ROAD_HW - 1.6), m = new THREE.Mesh(featherGeo, mask >> i & 1 ? goldGhostMat : goldMat); m.scale.setScalar(1.25); m.castShadow = true;
    const w = worldAt(s, u); m.position.set(w.x, lago ? lago.y : groundAt(s, u) + 1.9, w.z); m.rotation.z = 0.35; scene.add(m); golds.push({ m, s, u, i, y0: m.position.y, aria: !!lago, had: mask >> i & 1 }); }
}
// millet and feathers on the road, when the kart passes close by: in the last ten metres they slide over to it, by half a metre or a little more
function viene(q, dt) { const ds = q.s - st.s, du = st.u - q.u, a = Math.abs(du), z = q.viene || 0; if (phase !== 'race' || ds < -2.4 || ds > 11 || a < 1.2 || a > 2.75 || z > 0.65 || st.hopY > 1.5) return; const k = Math.min(3.4 * dt, 0.65 - z + 0.001) * Math.sign(du), p = worldAt(q.s, q.u), x = p.x, y = p.z, w = worldAt(q.s, q.u + k); q.m.position.x += w.x - x; q.m.position.z += w.z - y; q.u += k; q.viene = z + Math.abs(k); }
function updateGold(dt) {
  for (const g of golds) { if (!g.m.visible) continue; viene(g, dt); g.m.rotation.y += dt * 2.4; g.m.position.y = g.y0 + Math.sin(T * 2.2 + g.i) * 0.25;
    if (!g.had && Math.random() < dt * 6) emit(g.m.position.clone().add(new THREE.Vector3((Math.random() - .5) * 1.5, (Math.random() - .5) * 2, (Math.random() - .5) * 1.5)), new THREE.Vector3(0, 0.6, 0), 0xfff0a0, 0.35, 0.7, true, -0.5, true);
    if (phase === 'race' && Math.abs(g.s - st.s) < 2.6 && Math.abs(g.u - st.u) < 2.5 && !((st.nuota || g.aria || st.tg === VERDE) && Math.abs(g.y0 - carW.y - 0.8) > 3.4)) { g.m.visible = false; meta.ev('gold'); const first = meta.goldGot(meta.routeKey(goalSec, trackNow()), g.i);
      meta.toast(first ? "Piuma d'oro trovata! +30 (" + [0, 1, 2].filter(k => meta.goldMask(meta.routeKey(goalSec, trackNow())) >> k & 1).length + '/3)' : "Piuma d'oro (già trovata)", '#c98a00');
      beep(1200, 2400, 0.25, 0.07, 'triangle'); setTimeout(() => beep(1800, 3000, 0.3, 0.06, 'sine'), 150); cheerT = 1.5;
      for (let k = 0; k < 24; k++) emit(g.m.position, new THREE.Vector3((Math.random() - .5) * 7, 1 + Math.random() * 4, (Math.random() - .5) * 7), k % 2 ? 0xffd54a : 0xffffff, 0.6, 0.8, true, 4, true); } }
}
// ---------- trails bought in the garage, rainbow paint ----------
function updateTrail(dt) {
  if (paint.userData.rainbow) paint.color.setHSL((T * 0.08) % 1, 0.85, 0.55);
  const tr = meta.trailOf(); if (!tr || phase !== 'race' || st.v < 15) return;
  if (Math.random() > dt * 30) return; const back = carW.clone().addScaledVector(fwd, -2.1); back.y += 0.5;
  const c = tr.cols[Math.floor(Math.random() * tr.cols.length)], gr = tr.id === 'bolle' ? -2 : tr.id === 'fuoco' ? -1.5 : tr.id === 'petali' || tr.id === 'piume' ? 1.5 : 0.5;
  emit(back.addScaledVector(left, (Math.random() - .5) * 1.6), new THREE.Vector3((Math.random() - .5) * 1.5, 0.6 + Math.random(), (Math.random() - .5) * 1.5).addScaledVector(fwd, -2), c, tr.id === 'bolle' ? 0.45 : 0.55, 0.9, tr.id !== 'petali' && tr.id !== 'piume', gr, !!tr.star);
}
// the nest with the mother and the nine chicks: during the race it is one light shape, everybody is there when you arrive
const nidoP = new THREE.Vector3(), sempreAcceso = o => o.userData.sempre, nidoMagro = n => { const U = n.userData; if (U.pronto) return U; if (!U.minimo) { U.minimo = snella(n, [], 0.24, false, sempreAcceso); U.lontano = 0; } if (!U.magro && GFX !== 'hd') U.magro = snella(n, [], (isMobile ? 0.055 : 0.03) * (n === nest ? 2 : 1), false, sempreAcceso); return U; }; /* (neon and bulbs of a nest stay lit from far) */ // made before the start, or the race would stop for a blink when the nest comes into sight (the nest at the finish is never nearer than sixty metres in the race)
const nidiPronti = () => { for (const n of [nest, volNest]) if (n && (n === volNest || n.userData.si)) { nidoMagro(n); n.userData.pronto?.then(() => setTimeout(() => nidoMagro(n), 0)); } };
function nidoTick() { if (phase === 'menu') return; for (const n of [nest, volNest]) { if (!n || !n.visible) continue; const U = nidoMagro(n); if (U.pronto) continue; const d = phase === 'race' ? camera.position.distanceToSquared(n.getWorldPosition(nidoP)) : 0, v = d > 14400 ? 2 : U.magro && GFX !== 'hd' && d > (isMobile ? 700 : 1600) ? 1 : 0, w = U.lontano; if (v === w) continue; U.lontano = v; if (w) (w > 1 ? U.minimo : U.magro)(false); if (v) (v > 1 ? U.minimo : U.magro)(true); else if (n === nest) nidoVivo(); if (U.fam) U.fam.g.visible = !v; } } // 0 whole, 1 light, 2 a few triangles beyond a hundred and twenty metres
function metaFrame(dt) { updateSky(dt); nidoTick(); if (phase === 'race') { meta.tick(dt); if (!finalCall && !VOLO() && sGoal - st.s < 450 && raceT > 5) { finalCall = true; if (!cuoreQui()) meta.toast('Rettilineo finale: dai tutto!', 'rgba(224,53,43,.92)'); } } else if (phase === 'menu') finalCall = false; updateGhost(dt); updateGold(dt); updateTrail(dt); $('hud').classList.toggle('fade', raceT > 12); $('scoreBox').style.visibility = phase === 'finish' ? 'hidden' : ''; $('slots').style.visibility = $('mmap').style.visibility = phase === 'finish' ? 'hidden' : ''; }
// ---------- Sfida in volo: the hang gliders in the valley (volo.js, planata.js) ----------
// Off a wooden ramp, down over the river, up along the cliff, a wide turn and down into the giant nest. The air carries everybody along the line
// of the course: the finger rises above it or dives below it. Nobody falls: a gust lifts whoever comes too low.
// In the nest five stars (and the chicks hatch around the car), on the target four, anywhere else three.
const VOLO = () => goalSec === 30 || goalSec === 89, AEREI = () => goalSec === 89;
let vortices = [], volNest = null, volRes = null, volExtras = [], magic = null, buddy = null, flock = [], aim = null, aria = null, raffT = 0;
const VNR = 9.5, VIN = 7.5, VTR = 15; // nest radius, landing zone inside the nest, target circle
// the landing target: red and white rings around a giant nest of twigs
const targetTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 512; const g = c.getContext('2d'); const R = 256;
  for (let i = 0; i < 6; i++) { g.fillStyle = i % 2 ? '#d9b765' : '#7d8f45'; g.beginPath(); g.arc(R, R, R * (1 - i * 0.065), 0, 7); g.fill(); }
  g.fillStyle = '#d9b46a'; g.beginPath(); g.arc(R, R, R * VNR / VTR, 0, 7); g.fill(); return new THREE.CanvasTexture(c); })();
const strawTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); g.fillStyle = '#d6b066'; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 900; i++) { const x = Math.random() * 256, y = Math.random() * 256, a = Math.random() * 6.28, L = 6 + Math.random() * 16; g.strokeStyle = ['#f1d58e', '#b98d45', '#e8c878', '#9c7438'][i % 4]; g.lineWidth = 1.5; g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * L, y + Math.sin(a) * L); g.stroke(); }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(3, 3); return t; })();
function buildVolNest(s0) {
  const g = new THREE.Group(), p = worldAt(s0, 0); pathAt(s0, tmp); g.position.set(p.x, roadY(s0), p.z); g.rotation.y = tmp.h;
  const disc = new THREE.Mesh(new THREE.CircleGeometry(VTR, 72).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: targetTex, roughness: 0.8, polygonOffset: true, polygonOffsetFactor: -2 })); disc.position.y = 0.06; disc.receiveShadow = true; g.add(disc);
  const straw = new THREE.Mesh(new THREE.CircleGeometry(VNR, 48).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: strawTex, roughness: 1, polygonOffset: true, polygonOffsetFactor: -4 })); straw.position.y = 0.1; straw.receiveShadow = true; g.add(straw);
  const twig = new THREE.MeshStandardMaterial({ color: 0x7a5732, roughness: 1 });
  const rim = new THREE.Mesh(new THREE.TorusGeometry(VNR + 0.3, 1.05, 10, 56).rotateX(Math.PI / 2), twig); rim.scale.y = 0.6; rim.position.y = 0.55; rim.castShadow = rim.receiveShadow = true; g.add(rim);
  // hundreds of twigs woven along the rim, each lying on its curve and a little crooked
  const NT = isMobile ? 420 : 700, sticks = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.045, 0.075, 1, 5), new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.95 }), NT), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), dir = new THREE.Vector3(), upY = new THREE.Vector3(0, 1, 0), cols = [0xa8804e, 0x7d5630, 0xc49c64, 0x60432a, 0x8f6a40, 0xd8b67c].map(c => new THREE.Color(c));
  for (let i = 0; i < NT; i++) { const a = Math.random() * 6.28, b = Math.random() * 3.6 - 0.25, k = 0.95 + Math.random() * 0.22, r = VNR + 0.3 + Math.cos(b) * 1.08 * k, loose = i % 9 === 0 ? 1.1 : 0.34; dir.set(-Math.sin(a), 0, Math.cos(a)).multiplyScalar(Math.random() < 0.5 ? 1 : -1).add(new THREE.Vector3((Math.random() - .5) * loose, (Math.random() - .42) * loose, (Math.random() - .5) * loose)).normalize(); q.setFromUnitVectors(upY, dir);
    const w = 0.7 + Math.random() * 0.9; m4.compose(new THREE.Vector3(Math.cos(a) * r, 0.55 + Math.sin(b) * 0.70 * k, Math.sin(a) * r), q, new THREE.Vector3(w, 1.8 + Math.random() * 1.9, w)); sticks.setMatrixAt(i, m4); sticks.setColorAt(i, cols[i % 6]); }
  sticks.castShadow = true; g.add(sticks);
  // eggs all around the inside of the rim, each with a chick waiting
  const eggs = [];
  for (let i = 0; i < 9; i++) { const a = 0.8 + i / 8 * (Math.PI * 2 - 1.6), r = VNR - 1.9, eg = new THREE.Group(); eg.position.set(Math.sin(a) * r, 0.1, Math.cos(a) * r); g.add(eg);
    const bot = new THREE.Mesh(uovoG.bot, uovoM), top = new THREE.Mesh(uovoG.top, uovoM);
    for (const h of [bot, top]) { h.userData.keep = true; h.scale.setScalar(2.07); h.position.y = 0.97; h.castShadow = true; eg.add(h); }
    const c = chick(); c.scale.setScalar(0.001); c.rotation.y = a + Math.PI; eg.add(c); eggs.push({ eg, top, chick: c, a, r, done: false }); }
  // the mother watches from the far side of the nest
  const mom = plumpCockatiel({ lod: 'alta' }); mom.scale.setScalar(14); mom.position.set(0, 2.1, VNR - 3.4); mom.rotation.y = Math.PI; g.add(mom); // the mother sits inside the nest, looking at the eggs
  for (const w of mom.userData.wings) w.piv.rotation.z = w.sx * 0.08;
  // a column of golden light to aim at from far away
  const beam = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.6, 80, 18, 1, true), new THREE.MeshBasicMaterial({ color: 0xffd23f, transparent: true, opacity: 0.22, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide })); beam.position.y = 40; g.add(beam);
  scene.add(g); g.userData = { eggs, mom, beam }; return g;
}
function clearSky() { correntiVia(); if (volNest) { scene.remove(volNest); volNest = null; } if (aria) { scene.remove(aria); aria.traverse(o => { if (o.isInstancedMesh) o.dispose(); }); chunks.delete('aria'); aria = null; } vortices = []; volRes = null; for (const o of volExtras) scene.remove(o); volExtras = []; magic = null; buddy = null; flock = []; if (aim) aim.visible = false; }
const magicTex = (() => { const c = document.createElement('canvas'); c.width = 256; c.height = 128; const g = c.getContext('2d'); g.fillStyle = '#fff8ec'; g.fillRect(0, 0, 256, 128);
  const cols = ['#ff5a7a', '#ffb31f', '#4fd16a', '#3fb6ff', '#a66bff']; for (let i = 0; i < 5; i++) { g.fillStyle = cols[i]; g.beginPath(); for (let x = 0; x <= 256; x += 8) g.lineTo(x, 22 + i * 21 + 6 * Math.sin(x / 20 + i)); for (let x = 256; x >= 0; x -= 8) g.lineTo(x, 32 + i * 21 + 6 * Math.sin(x / 20 + i)); g.fill(); }
  for (let i = 0; i < 40; i++) { g.fillStyle = '#ffffff'; g.beginPath(); g.arc(Math.random() * 256, Math.random() * 128, 2 + Math.random() * 3, 0, 7); g.fill(); } return new THREE.CanvasTexture(c); })();
const magicGeo = new THREE.SphereGeometry(1.15, 28, 18), magicMat = new THREE.MeshStandardMaterial({ map: magicTex, roughness: 0.3, metalness: 0.2, emissive: 0xffffff, emissiveMap: magicTex, emissiveIntensity: 0.35 });
const haloMat = new THREE.SpriteMaterial({ map: (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'), gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, 'rgba(255,240,180,0.9)'); gr.addColorStop(0.4, 'rgba(255,170,240,0.35)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })(), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending });
function placeSky() {
  st.nube = -1; clearSky(); const R = rotta(), { grp, vortici } = (R.aereo ? posaIsole : posaValle)(extras); aria = grp; scene.add(grp); chunks.set('aria', grp); vortices = vortici; volNest = buildVolNest(R.nido); raffT = 0; anelli = 0;
  // one magic egg per flight, in a different hidden place each time
  { const [s, u, d] = (R.uova || [[655, -10, -9], [1088, 10, 12], [1590, -11, 10], [1885, 10, -8]])[Math.random() * 4 | 0], w = worldAt(s, u), y = Math.max(R.q(s) + d, roadY(s) + 4), e = new THREE.Group();
    const egg = new THREE.Mesh(magicGeo, magicMat); egg.scale.set(1, 1.3, 1); e.add(egg); const halo = new THREE.Sprite(haloMat); halo.scale.setScalar(5.5); e.add(halo);
    e.position.set(w.x, y, w.z); scene.add(e); volExtras.push(e); magic = { m: e, s, u, y, egg }; }
  for (let i = 0; i < 4; i++) { const b = cockatiel(i % 2 === 0); b.scale.setScalar(5); scene.add(b); volExtras.push(b); flock.push({ m: b, ds: 20 + i * 11, du: (i % 2 ? 1 : -1) * (10 + i * 2), dh: 6 + i * 1.6, ph: i * 1.3 }); } // a flock that flies with you
  aim = aim || (() => { const m = new THREE.Mesh(new THREE.RingGeometry(1.7, 2.4, 32).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.85, depthWrite: false })); m.renderOrder = 12; scene.add(m); return m; })(); aim.visible = false;
}
// the vertical speed that the air and the finger (p: 1 = climb, -1 = dive) give at height y. With the finger still you go along with the
// course; climbing costs speed, diving gives it back. Before the nest the air draws everybody down to the line, so that a light hand lands in it
const scende = (R, s) => sstep(R.nido - 250, R.nido - 110, s);
// nobody flies past the nest: whoever is too high in the last metres comes down along a steeper line, touches the meadow just before it and rolls in
const tira = (R, s, h, v, tv) => { const d = R.nido - 30 - s; return d > 100 ? tv : Math.min(tv, -h / Math.max(0.14, d / Math.max(14, v))); };
const alNido = (R, tv, dt) => { const k = tira(R, st.s, st.hopY, st.v, tv); st.lungo = Math.max(0, (st.lungo || 0) + (tv - k > 4.5 ? dt : -0.5 * dt)); return k; };
function salita0(R, s, y, v, p) { if (R.aereo) return salitaA(R, s, y, v, p); if (s > R.nido + 10) return -15; const q = R.q(s + 2), sl = (R.q(s + 10) - R.q(s - 4)) / 14, g = scende(R, s);
  let tv = sl * v + clamp((q - y) * lerp(0.13, 0.95, g), -12, 12) * (1 - 0.75 * Math.abs(p) * (1 - g)) + (p > 0 ? p * lerp(7, 12.5, sstep(28, 40, v)) : p * 15) * (1 - 0.55 * g);
  if (y > q + 24) tv = Math.min(tv, sl * v - (y - q - 24)); return tv; }
// the aeroplane: the finger decides, up and down, at once. Left alone it flies level, or climbs and dives gently with the course
function salitaA(R, s, y, v, p) { if (s > R.nido + 10) return -15; const q = R.q(s + 3), sl = (R.q(s + 12) - R.q(s - 4)) / 16, g = scende(R, s), n = 1 - 0.85 * Math.abs(p) * (1 - g), te = R.tetto(s + 30) - y;
  let tv = sl * v * lerp(0.35 + 0.65 * n, 1, g) + clamp((q - y) * lerp(0.16, 0.95, g), lerp(-7, -12, g), 9) * n + p * lerp(19, 13, sstep(0, 1, g)) * (1 - 0.4 * g) * clamp(v / 26, 0.35, 1);
  if (te < 8) tv = Math.min(tv, te * 2 - 6); return tv; }
function aereoVola(dt, R) { const y = st.y + st.hopY; let tv = salitaA(R, st.s, y, st.v, st.glidePitch || 0);
  if (st.s < R.atterra) { const b = st.hopY - 0.75; if (b < 3) tv = Math.max(tv, -b * 3); } // close to the water a cushion of air: it skims, and never falls in
  const o = urto(st.s, st.u, y); st.urtoT = Math.max(0, (st.urtoT || 0) - dt);
  if (o) { if (o.u !== undefined) { const d = o.u - st.u; st.u += Math.sign(d) * Math.min(Math.abs(d), 30 * dt); } else { const d = (o.giu ?? o.su) - y; tv = clamp(d * 9, -22, 22); st.hopV = o.giu ? Math.min(st.hopV, 0) : Math.max(st.hopV, 0); }
    if (!st.urtoT) { st.v *= 0.74; st.shake = 0.3; beep(120, 60, 0.3, 0.1, 'sawtooth'); buzz(30); scoppio(carW, 12, [0x9a907e, 0xd0c6b0], 6, 0.5, 0.7); } st.urtoT = 0.7; }
  const nb = nellaNube(st.s, st.u, y); if (nb >= 0 && nb !== st.nube) { NUBE.ciuffi(24, 1.25); setTimeout(() => phase === 'race' && NUBE.ciuffi(12, 0.9), 170); soffio(0.12, 1.0, 1700, 240); beep(587, 880, 0.5, 0.035, 'sine'); buzz(10); bagnaSchermo(0.2); st.boost = Math.max(st.boost, 0.5); boostKick = 0.45; } st.nube = nb >= 0 ? nb : st.nube; // through a cloud: it comes away in tufts, and the wind inside gives a push
  tv = alNido(R, tv, dt); st.hopV += (tv - st.hopV) * (1 - Math.exp(-dt * (st.gs !== undefined && st.s - st.gs < 40 ? 2.6 : 7.5)));
  if (st.hopY < 2.2 && roadY(st.s) < 1 && st.v > 15 && Math.random() < dt * 40) for (const sx of [-1, 1]) emit(carW.clone().addScaledVector(left, sx * (0.7 + Math.random() * 0.8)).setY(0.25), new THREE.Vector3(0, 2.2 + Math.random() * 2, 0).addScaledVector(left, sx * 3).addScaledVector(fwd, st.v * 0.45), 0xffffff, 0.55, 0.5, false, 9); }
// on this course everybody drives an aeroplane: the kart of each one waits, and comes back at the end
// the countdown is an old film; at the start the picture takes its colours
function aColori() { const c = document.body.classList; if (!c.contains('film')) return; c.add('filmVia'); c.remove('film'); setTimeout(() => c.remove('filmVia'), 1500); }
let voloOn = false; function tuttiInAereo(si) { if (si === voloOn) return; voloOn = si; document.body.classList.toggle('film', si); if (si && !$('filmG').style.backgroundImage) { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'), o = g.createImageData(128, 128); for (let i = 0; i < 65536; i += 4) { const v = Math.random(); o.data[i] = o.data[i + 1] = o.data[i + 2] = v > 0.5 ? 255 : 0; o.data[i + 3] = Math.abs(v - 0.5) * 190; } g.putImageData(o, 0, 0); $('filmG').style.backgroundImage = 'url(' + c.toDataURL() + ')'; } /* the grain */ if (si) setKart('postale', ok => { if (ok && voloOn) { vagoneSu(0.36); preparaLeggero(); } }); else { vagoneSu(0); meta.applyKart(); }
  for (const b of bots) { const U = b.mesh.userData; if (U.lod) { U.snello(false); U.vicino?.(false); for (const o of U.tutto) if (!o.isMesh) o.visible = true; U.lod.visible = false; } const via = { lod: U.lod, snello: U.snello, vicino: U.vicino, tutto: U.tutto }; Object.assign(U, U.altro || { lod: null, snello: null, vicino: null, tutto: null }); U.altro = via; U.vista = 0; U.messo = false;
    b.mesh.children[0].visible = !si; if (si && !b.aereo) { b.aereo = aeroplano(b.def.kart || 0x8a5a3c); b.mesh.add(b.aereo); } if (b.aereo) b.aereo.visible = si; } }
function volGlide(dt, R) {
  if (R.aereo) { aereoVola(dt, R); return; }
  let tv = salita0(R, st.s, st.y + st.hopY, st.v, st.glidePitch || 0);
  if (vortice(dt)) st.termica = 0.5; if (st.termica > 0) { st.termica -= dt; tv = Math.max(tv, 0) + 13; }
  raffT -= dt; if (st.hopY < 2.4 && st.s < R.atterra) { // too low: a gust from the ground, that costs some speed
    tv = Math.max(tv, (roadY(st.s + 10) - roadY(st.s)) / 10 * st.v + 10); if (raffT < 0) { raffT = 1.4; st.v = Math.max(28, st.v * 0.9); beep(260, 700, 0.35, 0.05, 'sine'); buzz(15); for (let k = 0; k < 12; k++) emit(carW.clone().add(new THREE.Vector3((Math.random() - .5) * 5, -1.5, (Math.random() - .5) * 5)), new THREE.Vector3(0, 9 + Math.random() * 5, 0).addScaledVector(fwd, st.v * 0.7), 0xffffff, 0.5, 0.6, true, 0); } }
  tv = alNido(R, tv, dt); st.hopV += (tv - st.hopV) * (1 - Math.exp(-dt * 4.5));
}
// the updrafts: they throw you up and forward. Those over the river come out of a spire of rock: whoever flies lower than its top is pushed aside
function vortice(dt) {
  let su = false; const HW = rotta().largo(st.s);
  for (const v of vortices) { const ds = st.s - v.s, du = st.u - v.u; if (Math.abs(ds) > 14) continue;
    if (v.guglia && carW.y < v.top + 1 && Math.abs(ds) < 13) { const r = 8.5 + Math.min(8, (v.top - carW.y) * 0.3), k = r * Math.sqrt(Math.max(0, 1 - (ds / 13) ** 2)); if (Math.abs(du) < k) { const lato = v.u + Math.sign(du || 1) * k > HW || v.u + Math.sign(du || 1) * k < -HW ? -Math.sign(v.u) : Math.sign(du || 1); st.u += lato * Math.min(Math.abs(v.u + lato * k - st.u), 30 * dt); if (!v.urto) { v.urto = true; st.v *= 0.72; st.shake = 0.3; beep(120, 60, 0.3, 0.1, 'sawtooth'); buzz(30); scoppio(carW, 12, [0x8a7a66, 0xb7a68c], 6, 0.5, 0.7); } } }
    if (Math.abs(ds) < 9 && Math.abs(du) < 5.8 && carW.y > v.top - 8) { su = true; if (!v.used) { v.used = true; st.boost = Math.max(st.boost, 0.6); boostKick = 0.5; meta.ev('vortex'); beep(500, 1200, 0.4, 0.05, 'sine'); buzz(20); }
      if (Math.random() < 0.5) emit(carW.clone().add(new THREE.Vector3((Math.random() - .5) * 3, -1, (Math.random() - .5) * 3)), new THREE.Vector3(0, 10, 0).addScaledVector(fwd, st.v * 0.8), 0xffffff, 0.5, 0.6, true, -2); } }
  return su;
}
// where you come down if the finger stays as it is
function dovePosa(R) { let s = st.s, y = st.y + st.hopY, h = st.hopV; for (let i = 0; i < 90 && y > roadY(s); i++) { h += (tira(R, s, y - roadY(s), st.v, salita0(R, s, y, st.v, st.glidePitch || 0)) - h) * 0.36; y += h * 0.1; s += st.v * 0.1; } return s; }
const nelNido = (R, s, u) => s < R.nido + VIN && (Math.hypot(s - R.nido, u) < VTR + 10 || s > R.nido - 62 && Math.abs(u) < 10); // from here the car rolls into the nest by itself
function updateSky(dt) {
  const R = rotta(); if (!R || !volNest) return; const racing = phase === 'race';
  for (const v of vortices) { const d = v.s - st.s; if (d > -20 && d < 130 && Math.random() < 0.2) { const a = Math.random() * 6.28, r = Math.random() * 3.2, p = v.fan.position; emit(new THREE.Vector3(p.x + Math.cos(a) * r, v.top + 2, p.z + Math.sin(a) * r), new THREE.Vector3(0, 16 + Math.random() * 8, 0), 0xeefcff, 0.35, 2.2, true, -1); } }
  for (const it of aria.userData.items) if (it.kind === 'anello' && !it.preso) it.m.visible = it.s > st.s - 40 && it.s < st.s + 460; // the rings behind you are not drawn
  if (magic && magic.m.visible) { magic.egg.rotation.y += dt * 1.5; magic.m.position.y = magic.y + Math.sin(T * 1.6) * 0.5; magicMat.emissive.setHSL((T * 0.3) % 1, 1, 0.6);
    if (Math.abs(magic.s - st.s) < 200 && Math.random() < 0.3) emit(magic.m.position.clone().add(new THREE.Vector3((Math.random() - .5) * 3, (Math.random() - .5) * 3, (Math.random() - .5) * 3)), new THREE.Vector3(0, 1, 0), [0xff8ad8, 0xffe14d, 0x8ae8ff][Math.random() * 3 | 0], 0.5, 0.8, true, 0, true);
    if (racing && Math.abs(magic.s - st.s) < 3.6 && Math.abs(magic.u - st.u) < 3.8 && Math.abs(magic.m.position.y - carW.y - 0.8) < 4) gotMagic(); }
  if (buddy) { const t = buddy.userData; t.k = Math.min(1, t.k + dt * 0.8); const tgt = carW.clone().addScaledVector(left, 3.4).add(new THREE.Vector3(0, 3 + Math.sin(T * 3) * 0.4, 0)).addScaledVector(fwd, 1.5); buddy.position.lerp(tgt, t.k); buddy.rotation.y = st.h; for (const w of buddy.userData.wings) w.piv.rotation.z = w.sx * (0.4 + 0.9 * Math.abs(Math.sin(T * 14))); }
  const alto = Math.max(4, carW.y - roadY(st.s)); for (const f of flock) { const s = st.s + f.ds + Math.sin(T * 0.5 + f.ph) * 4, w = worldAt(s, st.u + f.du + Math.sin(T * 0.7 + f.ph) * 3); f.m.position.set(w.x, Math.max(roadY(s) + 4, roadY(st.s) + alto + R.q(s) - R.q(st.s)) + f.dh + Math.sin(T * 1.3 + f.ph) * 1.5, w.z); f.m.rotation.y = pathAt(s, tmp).h; for (const wg of f.m.userData.wings) wg.piv.rotation.z = wg.sx * (0.2 + 0.7 * Math.abs(Math.sin(T * 9 + f.ph))); f.m.visible = phase !== 'finish'; }
  // where you are going to land: a ring on the ground, gold when it falls in the nest
  if (aim) { const show = racing && st.glide && st.s > R.nido - 330 && st.s < R.nido + 20; aim.visible = show; if (show) { const sl = dovePosa(R), w = worldAt(sl, st.u); aim.position.set(w.x, roadY(sl) + 0.35, w.z); aim.material.color.set(nelNido(R, sl, st.u) && !(st.lungo > 0.25) ? 0xffd23f : 0xffffff); aim.scale.setScalar(1 + 0.12 * Math.sin(T * 8)); } }
  { const ud = volNest.userData; ud.beam.material.opacity = (0.16 + 0.08 * Math.sin(T * 3)) * clamp((R.nido - 25 - st.s) / 60, 0, 1); if (racing) { const hd = ud.mom.userData.head; if (hd) hd.rotation.y = 0.3 * Math.sin(T * 0.8); } }
}
function gotMagic() {
  magic.m.visible = false; meta.ev('magic'); const have = meta.rareHave(), miss = RARE_BIRDS.filter(b => !have.includes(b.id)), pool = miss.length && Math.random() < 0.75 ? miss : RARE_BIRDS, bird = pool[Math.floor(Math.random() * pool.length)], isNew = meta.rareGot(bird.id);
  beep(660, 1320, 0.5, 0.06, 'triangle'); setTimeout(() => beep(990, 1980, 0.5, 0.05, 'triangle'), 160); cheerT = 2.5;
  for (let k = 0; k < 30; k++) emit(magic.m.position.clone(), new THREE.Vector3((Math.random() - .5) * 10, Math.random() * 8, (Math.random() - .5) * 10), [0xff8ad8, 0xffe14d, 0x8ae8ff, 0xffffff][k % 4], 0.6, 0.9, true, 4, true);
  flash('Uovo magico!', '#ff8ad8'); meta.toast((isNew ? 'Nuova calopsita rara: ' : 'Calopsita ') + bird.name + ' · ' + meta.rareHave().length + ' su 6' + (isNew ? ' · +50 piume' : ''), '#b04fc0');
  buddy = plumpCockatiel(bird.o); buddy.scale.setScalar(4.2); buddy.position.copy(magic.m.position); buddy.userData.k = 0; scene.add(buddy); volExtras.push(buddy);
}
// the landing: where the car touches down decides the stars
// touch down, then a short braking roll (you can still steer into the nest): the stars are decided where the car stops
function volLand() { st.volRoll = true; st.volAssist = undefined; st.lungoT = st.lungo > 0.45; st.lungo = 0; if (aim) aim.visible = false; volRes = {}; beep(250, 600, 0.2, 0.06, 'sawtooth'); buzz(30); for (let k = 0; k < 14; k++) { const a = k / 14 * 6.28; emit(carW.clone().add(new THREE.Vector3(0, 0.2, 0)), new THREE.Vector3(Math.cos(a) * 4, 0.6, Math.sin(a) * 4), 0xfff2d0, 0.8, 0.5, false, 2); } }
function updateVolRoll(dt) {
  if (!st.volRoll || phase !== 'race') return; const R = rotta(), volRS = R.nido;
  // landed on the target (or just short of it): the car rolls into the nest and stops in the middle
  if (st.volAssist === undefined) st.volAssist = nelNido(R, st.s, st.u);
  if (st.volAssist) { const d = Math.max(0.05, volRS - st.s); st.v = Math.max(0, st.v - Math.max(5, Math.min(70, st.v * st.v / (2 * d))) * dt); st.v = Math.min(st.v, 5 * d + 0.3); st.u += -st.u * (1 - Math.exp(-dt * 3.5)); if (d < 0.12) st.v = 0; }
  else { // landed far from the nest: roll on and park a few metres before the target, so the walk to the nest is short
    const stopAt = volRS - VTR - 4; st.u += -st.u * (1 - Math.exp(-dt * 1.4 * sstep(stopAt - 90, stopAt - 30, st.s)));
    if (st.s < stopAt - 2) st.v = Math.min(Math.max(st.v - 10 * dt, 10), Math.sqrt(2 * 12 * Math.max(0, stopAt - st.s)) + 0.5); else st.v = Math.max(0, st.v - 45 * dt); }
  if (st.v > 0.5 && st.s < volRS + 120) return; st.v = 0; st.volRoll = false; st.volAssist = undefined;
  const r = Math.hypot(st.s - volRS, st.u), inNest = r < VIN; const lungo = inNest && st.lungoT; volRes = { inNest, lungo, onTarget: r < VTR, stars: inNest ? lungo ? 4 : 5 : r < VTR ? 4 : 3 };
  beep(250, 800, 0.3, 0.07, 'sawtooth'); flash(lungo ? 'Tuffo nel nido!' : inNest ? 'Dritti nel nido!' : r < VTR ? 'Sul bersaglio!' : 'Atterraggio!', inNest ? '#ffd23f' : '#5fe1ff'); cheerT = 4;
  for (let k = 0; k < 20; k++) { const a = k / 20 * 6.28; emit(carW.clone().add(new THREE.Vector3(0, 0.2, 0)), new THREE.Vector3(Math.cos(a) * 5, 0.8 + Math.random(), Math.sin(a) * 5), 0xfff2d0, 0.9, 0.5, false, 2); }
  finish();
}
// after the landing: in the nest the eggs hatch one by one all around the car, the chicks hop towards it and the mother sings
function updateVolFinish(dt) {
  const t = finishT, R = volRes || { inNest: false };
  if (volNest && !R.inNest) volWalk(dt, t);
  const h0 = R.inNest ? 1.2 : vf && vf.hatch0 !== undefined ? vf.hatch0 : Infinity;
  if (volNest && h0 < 1e8) { const ud = volNest.userData;
    ud.eggs.forEach((e, i) => { const k = t - h0 - i * 0.45; if (k < -0.6) return;
      if (k < 0) { e.eg.rotation.z = Math.sin(T * 40) * 0.1; return; }
      if (!e.done) { e.done = true; e.eg.rotation.z = 0; beep(2400 + i * 120, 3200, 0.08, 0.04, 'sine'); for (let j = 0; j < 8; j++) emit(e.eg.getWorldPosition(new THREE.Vector3()).add(new THREE.Vector3(0, 2, 0)), new THREE.Vector3((Math.random() - .5) * 3, 2 + Math.random() * 2, (Math.random() - .5) * 3), 0xfff6e0, 0.4, 0.6, false, 9); }
      const tk = Math.min(k, 0.6); e.top.position.set(Math.sin(e.a) * tk * 2.2, 1.1 + Math.max(-1, 4 * tk - 8 * tk * tk), Math.cos(e.a) * tk * 2.2); e.top.rotation.x = Math.min(2.6, k * 5);
      const em = sstep(0, 0.45, k), walk = sstep(0.6, R.inNest ? 2.2 : 2.8, k), ch = e.chick, rr = lerp(0, -1.6, walk), via = R.inNest ? 1.6 : 4.1; /* the two are in the middle: everybody comes close to them */
      ch.scale.setScalar(Math.max(0.001, 2.1 * em)); ch.position.set(Math.sin(e.a + Math.PI) * -rr * 0 + 0, 0.5 + 0.6 * em * (1 - walk) + (walk > 0 && walk < 1 ? Math.abs(Math.sin(k * 9)) * 0.5 : 0.08 * Math.abs(Math.sin(T * 6 + i))), 0);
      ch.position.x = -Math.sin(e.a) * via * walk; ch.position.z = -Math.cos(e.a) * via * walk;
      if (ch.userData.head) ch.userData.head.rotation.x = -0.3 + 0.18 * Math.sin(T * 8 + i);
      if (ch.userData.wings) for (const w of ch.userData.wings) w.rotation.z = w.userData.wing * (0.4 + 0.4 * Math.abs(Math.sin(T * 14 + i)));
      if (walk >= 1 && Math.random() < dt * 0.8) beep(3000 + Math.random() * 600, 3800, 0.05, 0.025, 'sine'); });
    const mom = ud.mom, b = Math.max(0, Math.sin(T * Math.PI * 3)), mk = sstep(h0, h0 + 1, t); mom.position.y = 2.1 + 0.3 * b * mk; ud.beam.visible = false; for (const w of mom.userData.wings) w.piv.rotation.z = w.sx * (0.3 + 0.5 * Math.abs(Math.sin(T * 6))) * mk; if (mom.userData.crest) mom.userData.crest.rotation.x = 0.35 * mk;
    if (!fin.sang && t > h0 + 1.3) { fin.sang = true; fin.whT = fiuFiu(whistle('joy') + 0.28); }
    cheerT = Math.max(cheerT, 0.6); }
  // give the ending its time: the nest, the mother and all the chicks are the stars of it
  const showAt = h0 + (R.inNest ? 8 : 5.5);
  if (t > showAt && !fin.shown) { fin.shown = true; $('result').classList.remove('hide'); $('hud').classList.remove('racing'); if (music) setTimeout(() => { if (phase === 'finish') { music.play('joy'); music.setRate(R.inNest ? 1 : 0.85); } }, Math.max(0, h0 + 1.3 + (fin.whT || 0) + 0.5 - t) * 1000); }
}
// landed outside the nest: Gabri and McNugget climb out of the car, walk to the nest, hop over the rim and the eggs hatch around them
let vf = null;
function volWalk(dt, t) {
  const np = volNest.position, base = np.y;
  if (!vf) {
    const toCar = new THREE.Vector3(carW.x - np.x, 0, carW.z - np.z); if (toCar.length() < 1) toCar.set(Math.sin(st.h + Math.PI), 0, Math.cos(st.h + Math.PI)); toCar.normalize();
    const perp = new THREE.Vector3(toCar.z, 0, -toCar.x); if (perp.dot(left) < 0) perp.negate(); // each one goes straight on, on his own side
    vf = { people: [driver, passenger].map((p, i) => { const side = i ? -1 : 1; scene.attach(p.P); p.out = true;
      const start = p.P.position.clone(), out = carW.clone().addScaledVector(left, side * 2.0); out.y = carW.y;
      const rim = np.clone().addScaledVector(toCar, VNR + 1.8).addScaledVector(perp, side * 1.6), inside = np.clone().addScaledVector(toCar, VNR - 4.4).addScaledVector(perp, side * 1.6), centro = np.clone().addScaledVector(toCar, 0.3).addScaledVector(perp, side * 0.8);
      const walkT = clamp(out.distanceTo(rim) / 3.4, 1.2, 3.2);
      return { p, side, start, out, rim, inside, centro, walkT, ph: i * 1.7, rot: p.P.rotation.y }; }) };
  }
  let allIn = true;
  for (const q of vf.people) {
    const p = q.p, P = p.P, t1 = 0.9 + (q.side < 0 ? 0.25 : 0), t2 = t1 + 0.8, t3 = t2 + q.walkT, t4 = t3 + 0.8, t5 = t4 + 1.6; if (q.side > 0) vf.t4 = t4;
    let k = sstep(0.1, t1, t), pos = q.start.clone(), face = null, walking = 0;
    if (t < t1) { pos.y = q.start.y + 0.25 * k; }
    else if (t < t2) { const a = (t - t1) / 0.8; pos.lerpVectors(q.start, q.out, a); pos.y = lerp(q.start.y + 0.25, q.out.y + LEG_H, a) + Math.sin(a * Math.PI) * 1.2; face = q.out.clone().sub(q.start); }
    else if (t < t3) { const a = (t - t2) / q.walkT; pos.lerpVectors(q.out, q.rim, a); q.ph += dt * 9; walking = 1; const pr = project(pos.x, pos.z, st.s); pos.y = groundAt(pr.s, pr.u) + LEG_H + Math.abs(Math.sin(q.ph)) * 0.06; face = q.rim.clone().sub(q.out); }
    else if (t < t4) { const a = (t - t3) / 0.8; pos.lerpVectors(q.rim, q.inside, a); pos.y = lerp(groundAt(project(q.rim.x, q.rim.z, st.s).s, 0) + LEG_H, base + LEG_H + 0.15, a) + Math.sin(a * Math.PI) * 1.6; face = q.inside.clone().sub(q.rim); allIn = false; }
    else if (t < t5) { pos.lerpVectors(q.inside, q.centro, (t - t4) / (t5 - t4)); q.ph += dt * 9; walking = 1; pos.y = base + LEG_H + 0.15 + Math.abs(Math.sin(q.ph)) * 0.06; face = q.centro.clone().sub(q.inside); }
    else { pos.copy(q.centro); pos.y = base + LEG_H + 0.15 + Math.abs(Math.sin(T * 6 + q.side)) * 0.2 * sstep(t5, t5 + 0.8, t); face = (t < t5 + 1.5 ? volNest.userData.mom.getWorldPosition(new THREE.Vector3()) : camera.position.clone()).sub(pos); face.y = 0; } // first they look at the mother, then they turn round to us
    if (t < t4) allIn = false;
    P.position.copy(pos);
    if (face && face.lengthSq() > 1e-4) { const want = Math.atan2(face.x, face.z); let d = want - q.rot; d = Math.atan2(Math.sin(d), Math.cos(d)); q.rot += d * (1 - Math.exp(-dt * 8)); }
    P.rotation.set(0, q.rot, 0);
    p.walk = lerp(p.walk, walking || (t > t2 ? 0.75 : 0), 1 - Math.exp(-dt * 8)); poseLegs(p, k, q.ph, walking ? 1 : 0.05);
    if (t > t4) { p.wave = Math.min(1, p.wave + dt * 2); }
  }
  if (allIn && vf.hatch0 === undefined) { vf.hatch0 = t + 0.1; cheerT = 2; }
}
function volPeopleBack() { if (!vf) return; for (const q of vf.people) { const p = q.p; car.attach(p.P); p.P.position.set(p.o.x, 0.68, -0.38); p.P.rotation.set(0, 0, 0); p.out = false; p.walk = 0; p.wave = 0; poseLegs(p, 0, 0, 0); } vf = null; }
// ---------- pause ----------
let paused = false, finalCall = false;
function setPause(on) { if (on && regoleAperte()) return; if (on && phase !== 'race' && phase !== 'count' && !SALA()) return; paused = on; rumoriFermi(on); $('pauseO').classList.toggle('show', on); if (music) music.duck(on ? 0.15 : 1); if (on) { touches.clear && touches.clear(); for (const k in keys) keys[k] = false; tp.id = null; tp.steer = 0; } }
$('bPause').addEventListener('pointerdown', e => { e.stopPropagation(); setPause(true); });
$('pResume').onclick = () => setPause(false); $('pCam').onclick = () => { cycleCam(); setPause(false); }; $('pSnd').onclick = () => { toggleSound(); $('pSnd').textContent = 'Audio · ' + (soundOn ? 'sì' : 'no'); }; $('pSnd').textContent = 'Audio · ' + (soundOn ? 'sì' : 'no');
scattiVia({ renderer, camera, visuale: cycleCam, pausa: setPause, clic: () => { beep(2600, 1500, 0.035, 0.07, 'square'); setTimeout(() => beep(1500, 900, 0.05, 0.06, 'square'), 70); buzz(8); } });
$('pRestart').onclick = daCapo;
$('pHome').onclick = () => { setPause(false); resetRace(true); };
document.addEventListener('visibilitychange', () => { if (document.hidden) setPause(true); });
addEventListener('keydown', e => { if ((e.code === 'Escape' || e.code === 'KeyP') && (phase === 'race' || phase === 'count' || SALA() && !gioco.finito)) setPause(!paused); });
meta.onCombo(c => { barra(Math.min(c - 1, 13), 0.17) || beep(520 + Math.min(c, 40) * 18, 780 + Math.min(c, 40) * 22, 0.12, 0.045, 'triangle'); if (c % 10 === 0) { flash('Combo ' + c + '!', c >= 20 ? '#e08bff' : '#ffb347'); cheerT = Math.max(cheerT, 1); } });
// ---------- menus of the meta game ----------
let dailyRun = false;
function showScreen(sc) { if (sc !== 'garage') meta.garageVia(); $('start').dataset.screen = sc; if (sc !== 'modes') lasciaPista(); if (sc === 'modes') { renderDist(); famigliaPresto(); } if (sc === 'settings') renderSettings(); if (sc === 'garage') meta.renderGarage(); if (sc === 'ach') meta.renderAch(); if (sc === 'title') meta.renderProfile(); }
$('toModes').onclick = () => showScreen('modes'); $('bAiuto').onclick = () => showScreen('help'); $('bGarage').onclick = () => showScreen('garage'); $('bSet').onclick = () => showScreen('settings'); if (localStorage.getItem('pulli_back') === 'settings') { localStorage.removeItem('pulli_back'); setTimeout(() => showScreen('settings'), 0); } $('bAch').onclick = () => showScreen('ach');
for (const b of document.querySelectorAll('.toTitle')) b.onclick = () => showScreen('title');

meta.renderProfile();

// ---------- loop ----------
let greet = null; let chat = null, chatT = 6, last = performance.now(), T = 0, turnTimer = 6, turnState = null, pTurnTimer = 11, pTurn = null, chirpT = 2, cheerT = 0;
const GR = {}, fovM = { x: 60, v: 0 }, camV = new THREE.Vector3(), lookV = new THREE.Vector3(), camDa = new THREE.Vector3(), lookDa = new THREE.Vector3(), lookB = new THREE.Vector3(), molleV = k => 120 * (Math.exp(k / 60) - 1); let yawDa = 0; // (molleV: the spring that stays as far behind the kart as the old follower did)
const camPos = new THREE.Vector3(), camLook = new THREE.Vector3(), camTarget = new THREE.Vector3(), lookTarget = new THREE.Vector3();
// it brakes so as to stop right there: with one even pull of the brakes, the stronger the faster it arrives (a: what it brakes when there is room to spare)
const frena = (v, m, a, dt) => { m = Math.max(0, m); const g = Math.sqrt(2 * a * m); return v <= g ? v : m > 0.2 ? Math.max(g, v - v * v / (2 * m) * dt) : Math.min(v, g); };
// The finish. The eye does not stay behind: while the kart slows down it goes round it, always at the same calm pace, and stops with it where the kart stands right in front of its nest, one above the other as an upright phone likes.
// ARR.o, ARR.l: where the eye was and where it looked in the race, seen from the kart; from there everything starts, so nothing jumps
const ARR = { su: false, o: new THREE.Vector3(), l: new THREE.Vector3(), r0: 8, r1: 16, f0: 0, f1: 0, y: 4 }, dolce5 = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * t * (t * (6 * t - 15) + 10); };
function arrivoDa(dt) { if (ARR.su) return; ARR.su = true; const v = st.v * dt; /* (they are one picture old) */ ARR.o.copy(camDa).sub(carW); ARR.l.copy(lookDa).sub(carW); for (const q of [ARR.o, ARR.l]) { q.x += Math.sin(st.h) * v; q.z += Math.cos(st.h) * v; } const a = worldAt(sGoal + 55, -8.6), b = worldAt(sGoal + 58, 8); ARR.r0 = Math.hypot(ARR.o.x, ARR.o.z); ARR.r1 = Math.hypot(a.x - b.x, a.z - b.z); ARR.f0 = Math.atan2(ARR.o.x, ARR.o.z); const d = Math.atan2(a.x - b.x, a.z - b.z) - ARR.f0; ARR.f1 = ARR.f0 + Math.atan2(Math.sin(d), Math.cos(d)); ARR.y = roadY(sGoal + 55) - roadY(sGoal + 58) + 4.6; }
function arrivoVista(t, dt) { arrivoDa(dt); const k = dolce5(0.1, 4.8, t), f = lerp(ARR.f0, ARR.f1, k), r = lerp(ARR.r0, ARR.r1, k); camTarget.set(carW.x + Math.sin(f) * r, carW.y + lerp(ARR.o.y, ARR.y, k), carW.z + Math.cos(f) * r);
  lookTarget.set(carW.x + ARR.l.x * (1 - k), carW.y + lerp(ARR.l.y, 1.5, k), carW.z + ARR.l.z * (1 - k)); if (nest) { const nb = nest.userData.base; lookTarget.lerp(tv.set(nb.x, nb.y + 7, nb.z), 0.5 * dolce5(0.8, 4.9, t)); } }
let camYaw = st.h, camPiega = 0, camDer = 0, camAlta = 0, camSu = 0, camLato = 0, firstCam = true, tourI = 0, tag = null;
applyTimeK(0); dayKShown = 0;
{ const t = trackOf(goalSec); if (t !== 'coast') { setTheme(t); applyTheme(THEME); lavaR.value.set(...(GIRO ? [2200, 2500] : [800, 1250])); applyTimeK(0); } }
updateChunks(true);

// HUD writes only when the value really changes (saves style/layout work on phones)
let slotsEmpty = null;
const hudT = (o, k, v) => { v = String(v); if (o[k] !== v) o[k] = v; };
function frame(now) {
  requestAnimationFrame(frame);
  if (tavoloTick(now)) { last = now; return; }
  if (scaldando) { last = now; return; }
  if (!window.__ts && !battuta(now, (phase === 'race' || SALA()) && !paused, st.s, phase === 'menu')) return; // the steady step of the pictures (fluido.js)
  lavoriTick(phase === 'race' ? 3 : 8);
  ritmo = phase === 'race' ? CLASSI[classe] * piroLento() * capoTempo() : phase === 'finish' ? lerp(CLASSI[classe], 1, sstep(0.1, 2.2, finishT)) /* past the line time does not change its pace in one picture */ : 1; const dt = paused ? 0 : clamp(regolare(now - last, battito()) / 1000, 0, 0.05) * (window.__ts || 1) * ritmo; last = now; T += dt;
  if (bangOra) { // the Big Bang has the screen all for itself
    if (bangOn ||= bangParte(BANG)) { if (!bangTick(dt)) { bangDisegna(renderer); return; } bangOn = false; bangFine(); dopoBang = true; introT = 0; firstCam = true; bagliore('#fff3dc', 1.1); vulcaniScoppio(st, VITA); }
    bangOra = false; if (music) music.play('intro'); }
  // ---- input ----
  alleggerisci(phase === 'race' || SALA() || phase === 'count' || phase === 'intro' && (introT < 1.3 || introT > 7.8));
  if (phase === 'intro') updateIntro(dt); else if (phase === 'count') updateCount(dt); else updateRocket(dt);
  const racing = phase === 'race' || GUIDO();
  if (racing) raceT += dt / CLASSI[classe]; // the clock is the real one (but it holds its breath with everybody else in a pirouette)
  if (phase === 'race' && inStrada()) ripresaSegna(appunto);
  if (stall > 0) stall -= dt;
  const gas = racing && stall <= 0 && !st.stalled; // in automatic mode the car never stops
  if (phase === 'finish') finishT += dt;
  const lf = keys.ArrowLeft || keys.KeyA, rt = keys.ArrowRight || keys.KeyD;
  const held = tp.id !== null && !tp.swiped, keyDrift = keys.Space || keys.ShiftLeft || keys.ShiftRight || keys.KeyZ;
  if (held) tpSteer(dt / ritmo); else mano.colpo = 0;
  const tasti = (lf ? 1 : 0) - (rt ? 1 : 0), steerIn = racing ? clamp(tasti + tp.steer, -1, 1) : 0;
  tp.pr = lerp(tp.pr, tp.id === null ? 1 : tp.pq, 1 - Math.exp(-dt * 8));
  st.steer = lerp(st.steer, st.drift ? st.dDir * st.giro : tp.linea ? clamp(linea.vuole * 0.8 + linea.tira * 0.45, -1, 1) : steerIn, 1 - Math.exp(-dt * (st.drift ? 14 : steerIn * st.steer < 0 || !steerIn ? 16 : 13))); // even faster when re-centring or switching side
  // manual mode: off the asphalt the car slows down (grass a little, deep sand and rocks a lot)
  const offD = manual && !st.air && !st.fly && !st.tg ? Math.abs(st.u) - (THEME === 'arena' ? 12.5 : ROAD_HW) - 4 * concaK(st.s) : -1, offroad = offD > 0.1;
  // ---- drift ----
  // The first push of the finger starts it, to that side, whatever the road does; a touch of a few millimetres only changes lane. The side is that of the push for as long as the finger is on the glass: the finger takes
  // the kart across, but the way it faces stays. Lifting the finger gives the mini-turbo, and the next push may go the other way.
  st.freddo += dt;
  if (st.drift) {
    st.driftT += dt; if (held && racing && !st.detto && st.driftT > 0.5) { st.detto = 1; const n = +localStorage.getItem('pulli_strofina') || 0; if (n < 4) { localStorage.setItem('pulli_strofina', n + 1); flash('Strofina il dito: scintille più veloci!', '#7cc8ff', 2600); } }
    if (st.glide && racing) sospendi(); else if (!racing || (!held && !keyDrift)) endDrift();
    else if (held && !SALA() && versoN < 3 && svolta(0, 24) * st.dDir < -0.14 && linea.vuole * st.dDir < -0.3) { if ((versoT += dt) > 0.35) { versoT = -30; localStorage.setItem('pulli_verso', ++versoN); flash('Alza il dito per cambiare verso', '#7cc8ff', 1900); } } // the finger asks for the other side: how it is done, said three times in all
  }
  if (st.dSave && racing && st.air && !st.glide && !st.fly && !st.porta && !st.piro && !rotta() && !vuoto(st.s)) riprendi(); // let go of in the middle of the air: it goes on from there
  if (!st.drift) {
    const push = Math.abs(steerIn), dir = Math.sign(steerIn), corre = racing && st.v > 8 && !st.sabbia && !(st.spin > 0.25), puo = corre && !st.air, salto = corre && st.air && !st.glide && !st.fly && !st.porta && !st.dSave && !st.piro && !rotta(); // salto: in the air by itself, nothing carries it
    // finger already out to one side while still in the air: the drift is there at the touch-down, and as strong as the finger asks
    if (racing && held && st.air && !st.glide && !st.bz) st.attesa = mano.scelto || (push > PARTE ? dir : 0); else if (!held || st.glide || st.bz) st.attesa = 0;
    if (puo && st.attesa) startDrift(st.attesa); else if (puo && keyDrift && push > 0.2) startDrift(dir);
    else if (held && (puo && !cloche() || salto)) { const dy = Math.abs(tp.y - tp.y0), q = chiede(tpVolante(), st.freddo, mano.quanto < 0.35 && pronto() >= 0 && dy > 12 && dy > 1.2 * Math.abs(tp.x - tp.x0s)); if (q) startDrift(q); } /* (a finger that flies up or down the glass is throwing an egg) */
  }
  // whoever leads the kart with a finger has its steering wheel all the time, also between one touch and the next; on the keyboard only while drifting
  { const su = racing && (st.drift ? true : !cloche() && !st.stalled && (held || tp.linea && !tasti)); if (su && !tp.linea) posa(held ? tp.x0 : null); tp.linea = su; if (!su) linea.vuole = linea.tira = 0; }
  // ---- speed ----
  let maxV = 38 * Math.min(1.12, 1 + st.seeds * 0.002);
  if (ibiscoT > 0) ibiscoT -= dt;
  if (invincibile()) maxV = Math.max(maxV, frenzyT > 0 ? 50 : 46);
  if (magnetT > 0) magnetT -= dt;
  if (THEME === 'arena' && arena.nudo()) maxV = Math.min(maxV, 24); // rolling about in the giant egg
  if (speedT > 0) maxV = Math.max(maxV, 38) + 30 * 38 / classe; // Speedfly: 30 km/h more than it would do
  if (st.boost > 0) { maxV = Math.max(maxV, 54); st.boost -= dt; }
  const pende = pendenza(st.s) + (st.tg && st.tg.P ? st.tg.P(st.s) : 0); if (isStrada()) salita = lerp(salita, pende, 1 - Math.exp(-dt * 6)); else salita = 0;
  sale = rotta() ? 0 : lerp(sale, peso(pende, svolta(-4, 14) / 18), 1 - Math.exp(-dt * 3)); if (!st.air) maxV -= sale; maxV += spinta();
  if (offroad && phase === 'race') maxV = st.boost > 0 ? Math.min(maxV, 40) : offD > 2.5 ? 8 : 17;
  if (sabbiaOn && phase === 'race') maxV = frenaSabbia(st, maxV);
  if (ossaOn && phase === 'race') maxV = frenaOssa(st, maxV, st.boost > 0 || speedT > 0 || invincibile()); else st.molle = false; // the soft sand under the ribs
  if (neveOn && phase === 'race') maxV += Math.max(7 * concaK(st.s), 4.5 * geloN); // the run of ice is the fastest place of the course; the lake and the cave are faster than the snow too
  if (THEME === 'vulcano' && !GIRO && phase === 'race') maxV += fiumeCorre(); // on the vein of open lava
  if (SALA()) maxV = gioco.vmax(st);
  if (gas) st.v += (st.boost > 0 || speedT > 0 ? 34 + 20 * boostKick : racing && raceT > 4 ? 15 + 16 * sstep(0.94, 0.6, st.v / maxV) : 15) * dt * clamp(1 - st.v / maxV, -1.5, 1);
  if (gas && speedT > 0 && st.v < maxV) st.v = Math.min(maxV, st.v + 17 * dt); // the push comes at once, not little by little
  boostKick = Math.max(0, boostKick - dt * 1.5);
  if (st.v > maxV) st.v = lerp(st.v, maxV, dt * (offroad || st.giu > 0.06 || st.molle ? 2.6 : 1.5));
  if (st.stalled) st.v = Math.max(0, st.v - 25 * dt);
  if (phase === 'finish') st.v = VOLO() ? (volRes && volRes.inNest && st.s < rotta().nido ? frena(st.v, rotta().nido - st.s, 14, dt) : Math.max(0, st.v - 30 * dt)) : frena(st.v, sGoal + 58 - st.s, 11, dt);
  if (phase === 'gioco' && THEME === 'arena') st.v = vuoto(st.s) ? Math.max(st.v, 32) : Math.max(0, st.v - 15 * dt); // time is up
  st.v = clamp(st.v, 0, 60);
  if (THEME === 'vita' && !GIRO && racing) st.v = rallenta(st.s, st.v, dt); // in the laboratory of Origini time almost stops
  // ---- smart steering: the car follows the road by itself; the finger only moves it across the lanes ----
  const tg = ossaOn ? taglio(st, phase === 'race', dt) : dolciOn ? vieDentro(st, phase === 'race', dt) : verdeOn() ? verdeDentro(st, phase === 'race', dt) : st.tg = 0, tgU = tg ? tg.U(st.s) : 0; st.u -= tgU; // on the track of the whale "across" is counted from the middle of the track, until the end of this step
  const RT = rotta(), HW = tg ? tg.largo : RT ? RT.largo(st.s) : concaLargo(st.s) || (THEME === 'arena' ? 10.5 : Math.min(ROAD_HW - 1.2, bordo(st.s)));
  let uVel, slipTo = 0;
  if (st.drift) {
    st.presa = sstep(0, 0.6, st.driftT * (0.8 + 0.5 * Math.max(0, st.giro))); // how much the tyres have given
    uVel = 0; slipTo = muso(st, Math.atan2(Math.sin(camYaw - st.h), Math.cos(camYaw - st.h))); // the nose well turned to its side, as one sees it on the screen, and a bit more or less as the finger asks
    const lv0 = driftLevel(st.charge);
    { const k = (lf ? 1 : 0) - (rt ? 1 : 0); st.tastoT = (st.tastoT ?? 9) + dt; if (k && k !== st.tastoP) { if (st.tastoP && st.tastoT < 0.45) mano.colpo = 60; st.tastoP = k; st.tastoT = 0; } } // on a keyboard: the two arrows in turn
    const colpo = mano.colpo ? 0.34 * clamp(mano.colpo / 60, 0.55, 1.3) : 0; // every stroke of a rubbing finger heats the tyres: at three strokes a second each way the sparks come nearly three times sooner
    st.wigK = lerp(st.wigK || 0, held ? mano.k : 0, 1 - Math.exp(-dt * 5)); if (colpo) { buzz(8); beep(420 + 90 * st.charge, 560 + 120 * st.charge, 0.06, 0.018, 'triangle'); }
    st.charge += (dt + colpo) * (meta.mod('drift') ? 2 : 1);
    const lv1 = driftLevel(st.charge);
    if (lv1 > lv0) { buzz(30); suona('carica', 0.44, [1, 1, 1.122, 1.26][lv1]) || beep([0, 1200, 1500, 1800][lv1], [0, 1500, 1900, 2300][lv1], 0.12, 0.05, 'triangle'); }
  } else { uVel = tp.linea ? 0 : st.steer * (RT && st.air ? RT.aereo ? 16 : 14 : st.air || st.glide || st.fly ? 11.5 : 11) * clamp(st.v / 15, 0, 1); st.presa = 0; if (racing && !st.air && !st.glide && !st.fly) slipTo = (tp.linea ? linea.vuole * 0.15 : st.steer * 0.17) * clamp(st.v / 12, 0, 1); else if (racing && held && !st.fly && !RT) slipTo = st.dSave ? st.dSave.dir * (st.glide ? 0.24 : 0.40) : (st.attesa || 0) * 0.36; /* the drift that waits for the ground is seen: the nose stays to its side */ } // the nose turns first, the path follows with its weight: the kart steers, it never slides across sideways
  { const w = st.drift ? 13.5 : st.freddo > 0.45 ? 13 : 11, n = Math.max(1, Math.ceil(dt / 0.012)), h = dt / n; for (let i = 0; i < n; i++) { st.slipV += ((slipTo - st.slip) * w * w - 2 * 0.95 * w * st.slipV) * h; st.slip += st.slipV * h; } } // the tail swings out and back like a weight, without jerks
  if (racing && !st.air) {
    // curves push the car outwards (gently in auto mode, fully in manual); drifting into the curve cancels most of it
    pathAt(st.s + 4, tmpA); pathAt(st.s - 4, tmpB); const curv = (tmpA.h - tmpB.h) / 8;
    uVel += -curv * st.v * st.v * (neveOn && concaK(st.s) > 0 ? lerp(manual ? 0.42 : 0.012, 0.27, concaK(st.s)) : manual ? 0.42 : 0.012) * (st.drift ? manual ? lerp(2.2, 0.45, st.presa) : lerp(1.4, 0.15, st.presa) : 1); // the tyres hold the road: by itself the bend moves the kart very little, a bit more until the drift has settled
    if (manual && st.stalled) uVel = st.steer * 4;
  }
  if (sabbiaOn && racing && !st.air) uVel += raffica();
  if (geloN > 0.02 && racing && !st.drift) { slipTo += geloN * (st.steer * 0.24 + clamp(st.uv, -9, 9) * 0.014); if (st.bz && st.bz.posa && st.bz.su) uVel -= (st.bz.su.tilt || 0) * 62; } // the nose turns, the kart follows when it can; a slab that leans pulls it down its slope
  if (st.lancioU && !st.air) st.lancioU = 0; if (racing && !st.air && !st.drift && THEME === 'isola') uVel += ondaTira(st.s, st.u); if (racing && (!st.drift || st.air) && !st.fly && !st.glide && concaK(st.s) > 0) uVel += st.air ? st.lancioU || 0 : concaTira(st.s, st.u); // on the curved glass the weight brings the kart back down; off the wall it flies towards the other one
  if (phase === 'finish') { const F = st.fly ? 1.45 : 1; if (VOLO() && !(volRes && volRes.inNest)) uVel = st.uv *= Math.exp(-dt * 4); else { const o = { x: st.u, v: st.uv * F }; passetto(o, VOLO() ? 0 : 8, 2.4, 11, 15, dt); uVel = st.uv = o.v / F; } } // over to the side of the nest, gently
  const arco = phase === 'race' && !st.fly && (st.drift || st.freddo < 0.6);
  if (tp.linea) { // where the finger takes it, with its weight; on the ice the tyres hold much less
    deriva(dt, st, { dito: held, tasto: held || !st.drift ? 0 : tasti, HW: manual ? HW + 3.2 : HW, curva: uVel, manual, presa: st.drift ? 1 : 1 - 0.62 * geloN });
  } else if (racing && !st.air && !st.glide && !st.fly) { // the kart has a weight: it leans on the tyres, moves across and settles
    const A = PESO * (manual ? 1.6 : 1) * (1 - 0.55 * geloN); st.uv += clamp((uVel - st.uv) * (6.5 - 4.7 * geloN), -A, A) * dt; // on the ice it answers late and goes on sliding
    if (!manual && st.uv * st.u > 0) { const m = Math.sqrt(30 * Math.max(0, HW - Math.abs(st.u))); st.uv = clamp(st.uv, -m, m); } // smart steering: it straightens up in time along the edge
  } else if (arco) { // a real turn: the direction of travel changes gradually (that is the arc), slowly while the tyres hold, quickly once they slide
    st.uv += clamp(uVel - st.uv, -5.6, 5.6) * (1 - Math.exp(-dt * (9 - 5.5 * geloN)));
    if (!manual && st.uv * st.u > 0) { const m = Math.sqrt(30 * Math.max(0, HW - Math.abs(st.u))); st.uv = clamp(st.uv, -m, m); } // smart steering: it straightens up in time along the edge
  } else st.uv = lerp(st.uv, uVel, 1 - Math.exp(-dt * (10 - 8.2 * geloN)));
  if (st.fly) { const L = tg ? HW : 46; st.u = clamp(st.u + st.uv * 1.45 * dt, -L, L); vascaVolo(st); ponteVolo(st); semaforiVolo(st); if (dolciOn && !tg) casaVolo(st, dt); } else if (!manual || phase !== 'race') {
    if (st.uv * st.u > 0) st.uv *= 1 - sstep(HW - 0.9, HW, Math.abs(st.u)); // ease off before the edge, never hit it
    st.u = clamp(st.u + st.uv * dt, -HW, HW);
  } else {
    // manual: rocks and palms line the road a few metres out; hitting them stops the car
    const WALL = tg ? tg.largo + 0.2 : Math.min(ROAD_HW + 3.9, bordo(st.s)); st.u += st.uv * dt; { const c = concaLargo(st.s); if (c && concaK(st.s) > 0.5) st.u = clamp(st.u, -c, c); }
    if (WALL < 14 && Math.abs(st.u) > WALL) { const sg = Math.sign(st.u); if (Math.abs(st.uv) > 3) { beep(110, 70, 0.14, 0.07, 'sine'); if (THEME === 'vita') VITA.zolle(car.position, 5); } st.u = sg * Math.max(WALL, Math.abs(st.u) - 14 * dt); st.uv = -sg * 2.2; } // Origini: the bank of the ditch pushes back gently
    if (WALL > 14 && Math.abs(st.u) > WALL) { const sg = Math.sign(st.u); st.u = sg * WALL; st.uv = -sg * 3;
      if (st.v > 6 && !st.stalled) { if (st.drift) endDrift(); st.v *= 0.15; st.shake = 0.5; beep(120, 60, 0.3, 0.12, 'sawtooth'); flash('Bum!', '#ff6b5a'); for (let k = 0; k < 14; k++) emit(carW.clone().add(new THREE.Vector3(0, 0.6, 0)), new THREE.Vector3((Math.random() - .5) * 6, 1 + Math.random() * 3, (Math.random() - .5) * 6), 0xd9c9a0, 0.8, 0.6, false, 4); } }
    if (!st.stalled && st.v < 6 && (offroad || Math.abs(st.u) >= WALL - 0.01) && raceT > 3) { st.stalled = true; st.rehold = 0; if (st.drift) endDrift(); $('manTip').style.display = 'block'; }
    if (st.stalled) {
      if (tp.id !== null || keys.Space || keys.ArrowUp || keys.KeyW) st.rehold += dt; else st.rehold = 0;
      $('manTip').textContent = st.rehold > 0 ? 'Ancora un attimo...' : 'Tieni premuto per ripartire!';
      if (st.rehold > 0.55) { st.stalled = false; st.boost = Math.max(st.boost, 1.3); boostKick = 1; st.v = 16; $('manTip').style.display = 'none'; flash('Ripartenza a razzo!', '#ffb347'); beep(300, 1100, 0.4, 0.08, 'sawtooth'); cheerT = 1; }
    }
  }
  st.s += st.v * dt * (tg ? tg.K(st.s) : 1); st.dist += st.v * dt; if (tg) st.u += tg.U(st.s);
  if (dueOn && phase === 'race') muroGiara(st, dt, DUE); // the wall of the giant jar
  pathAt(st.s, tmp); const roadH = tmp.h, wp0 = worldAt(st.s, st.u); st.x = wp0.x; st.z = wp0.z;
  st.yawOff = lerp(st.yawOff || 0, prua(st) * (arco ? 1 : 0.8), 1 - Math.exp(-dt * (arco ? 8 : 6))); // the kart points where it is going
  st.h = roadH + st.yawOff + (ossaOn || dolciOn || verdeOn() ? st.tgA || 0 : 0);
  fwd.set(Math.sin(st.h), 0, Math.cos(st.h)); if (SALA()) { gioco.passo(dt, st); fwd.set(Math.sin(st.h), 0, Math.cos(st.h)); }
  // ---- height, hop, attitude ----
  const overGap = chasmK(st.s) > 0, gy = (overGap || st.fly || RT) && !(tg && tg.Y) ? roadY(st.s) + 0.02 : suolo(st.s, st.u, tg);
  if (RT && phase === 'race' && !st.air && !st.volRoll && (RT.aereo ? st.v > 9 && st.s < RT.nido - 200 : st.s > RT.pedana - 1.5)) { launch({ glide: true }); st.hopV = RT.aereo ? 1.2 : 5; } // off the ramp: the wings open by themselves
  if (overGap && !st.air && phase !== 'menu' && !balzoDi(st.s, 1)) launch({ clear: Math.floor(st.s / 160) * 160 + CHASM.off + CHASM.len + 6 }); // never fall in
  // over the lake of lava the hot air carries whoever has no wings open, or comes too low; past the landing every flight ends before the finish
  if (vuoto(st.s) && phase === 'race' && !st.fly) { if (!st.glide) { if (st.drift) sospendi(); st.glide = st.air = true; st.glideUp = false; st.gs = st.s; st.rampY = 0; } if (st.hopY < 1.6) { st.hopY = 1.6; st.hopV = Math.max(st.hopV, 6); st.glideUp = false; } }
  // no turbo jumps on the hills (asked by the player): the kart stays on the road over every crest
  const CREST_JUMPS = false;
  // kart-style crest jumps: when the road drops away faster than gravity can follow, the kart takes off (tap = trick + turbo)
  { const vr = (roadY(st.s + 1.5) - roadY(st.s - 1.5)) / 3 * st.v, dvr = st.vrPrev === undefined ? 0 : vr - st.vrPrev; st.vrPrev = vr;
    if (CREST_JUMPS && phase === 'race' && !st.air && !st.glide && st.hopY === 0 && !overGap && dt > 0 && dvr / dt < -16) { st.air = true; st.crest = true; st.tricked = false; st.hopV = 0; st.hopY = 0.001; }
    if (st.crest && st.air) st.hopV = Math.min(9, st.hopV - dvr); }
  // tunnels: a glide dives before the mouth and nothing flies through the vault
  if (st.glide && inTunnel(st.s + 45)) { st.glideUp = true; st.glidePitch = -1; st.hopV = Math.min(st.hopV, -7); }
  if (inTunnel(st.s, 2) && st.hopY > 5.2) { st.hopY = 5.2; st.hopV = Math.min(st.hopV, 0); }
  if (tg && tg.alto && st.hopY > tg.alto) { st.hopY = Math.max(tg.alto, st.hopY - 16 * dt); st.hopV = Math.min(st.hopV, 0); } // under the gallery, in the cellar
  // where the course passes under itself, whoever flies goes under the bridge too
  for (const [a, b] of RT ? [] : incroci()) for (const [x, y] of [[a, b], [b, a]]) { const d = Math.abs(st.s - x), gap = roadY(y) - roadY(x); if (d < 120 && gap > 4 && st.s < x + 30) { const top = gap - 6.5 + 22 * sstep(26, 120, d); if (st.hopY > top) { st.hopV = Math.min(st.hopV, 0); st.hopY = Math.max(top, st.hopY - 16 * dt); } } }
  if (st.glide && !st.glideUp && st.hopV <= 0) st.glideUp = true;
  { const c = concaY(st.s, st.u), c0 = st._conca || 0; if (st.air && !st.fly && c !== c0) { st.hopY = Math.max(0.001, st.hopY + c0 - c); st.y += c - c0; } st._conca = c; } // in the air the height does not follow the curve of the wall below
  if (st.bz && (st.fly || st.glide || phase !== 'race')) st.bz = null;
  if (cambOn) st.sali = clamp(tp.pitch + (keys.ArrowDown || keys.KeyS ? 1 : 0) - (keys.ArrowUp || keys.KeyW ? 1 : 0), -1, 1); // in the sea too the finger is a stick, as under the wings
  const portato = phase === 'race' && !st.fly && !st.glide && (farfalleVola(dt, st) || balza(dt, st, BALZO)); st.porta = (portato && !st.bz || st.tirato) && st.air; // (bouncing is jumping; on a liana, under a kite, along a cable one is carried)
  if (portato) { if (st.bz && st.bz.posa && st.bz.su) st.hopY += (st.u - st.bz.su.u) * (st.bz.su.tilt || 0); /* bouncing over a ravine (rimbalzi.js); a slab of ice leans under the wheels */ } else {
  if (st.glide && st.glideUp) {
    // glide control: finger down (or arrow down) = nose up and climb, finger up = dive and gain speed
    const pin = clamp(tp.pitch + (keys.ArrowDown || keys.KeyS ? 1 : 0) - (keys.ArrowUp || keys.KeyW ? 1 : 0), -1, 1); // like a glider's control bar: finger (or arrow) down = nose up and climb, up = dive
    st.glidePitch = lerp(st.glidePitch || 0, pin, 1 - Math.exp(-dt * (RT ? RT.aereo ? 15 : 9 : 6)));
    let tv0 = st.glidePitch > 0 ? -1.4 + st.glidePitch * 7 * sstep(14, 9, st.hopY) : -1.4 + st.glidePitch * 8;
    const ch = THEME === 'jazz' && !GIRO && !RT ? st.s - CHITARRA.s : -999; // on the way to the giant guitar the air lifts the kart, so that the whole of it is seen from above; then the flight ends on its neck
    if ((st.termica > 0 || ch > -140 && ch < -52) && !RT) tv0 += 9 * sstep(15, 10, st.hopY); // rising air
    if (ch > -40 && ch < CHITARRA.l) tv0 = Math.min(tv0, -7.6 * sstep(-40, -20, ch));
    if (forma() && !st.fly && !RT) tv0 = lerp(tv0, -6.5, st.bolla ? sstep(165, 215, st.s - (st.gs ?? st.s)) : sstep(310, 370, st.s - (st.gs ?? st.s))); // on the long descents too a flight ends in good time: what comes next (jumps, boxes) is not flown over
    if (cuoreQui() && !st.fly && st.s > CUORE.a) tv0 = -7.5;
    // flare: close to the ground, finger up keeps the glider floating about one second more
    if (!RT && tg !== VERDE && !(cuoreQui() && st.s > CUORE.a) && st.glidePitch > 0.25 && st.hopY < 4 && (st.flare || 0) < 1.2) { st.flare = (st.flare || 0) + dt; tv0 = Math.max(tv0, -0.25); st.v = Math.max(22, st.v - 6 * dt); }
    if (st.fly) flyStep(dt, pin); else if (RT) volGlide(dt, RT); else if (tg === VERDE) verdeVolo(dt, st); else st.hopV = lerp(st.hopV, tv0, 1 - Math.exp(-dt * 4));
    if (tg === VERDE) { /* (smeraldo.js) */ } else if (st.glidePitch > 0) st.v = Math.max(RT && RT.aereo ? Math.min(st.v, 30) : 28, st.v - st.glidePitch * (RT ? RT.aereo ? 3 : 4 : 5) * dt); else st.v = Math.min(RT ? 58 : 52, st.v - st.glidePitch * (RT ? 15 : 9) * dt);
  } else st.hopV -= (st.glide ? 20 : st.crest ? 14 : st.air ? 20 : 22) * dt; st.hopY = Math.max(RT && st.glide && st.s < RT.atterra ? 0.6 : tg === VERDE && st.glide ? VERDE.fondo(st.s) : 0, st.hopY + st.hopV * dt); if (st.hopY === 0) { if (st.air) land(); st.hopV = 0; } }
  const fondo = RT && st.glide && st.s < RT.atterra ? 0.6 : tg === VERDE ? VERDE.fondo(st.s) : 0;
  if (st.trick > 0) st.trick -= dt;
  if (isStrada() && st.s - prevS > 0 && st.s - prevS < 6) st.y += roadY(st.s) - roadY(prevS) + (tg && tg.Y ? tg.Y(st.s) - tg.Y(prevS) : 0); prevS = st.s; // the kart keeps to the slope: it never floats on a descent
  st.y = Math.max(lerp(st.y, gy, 1 - Math.exp(-dt * 18)), gy - 0.03);
  if ((RT || tg === VERDE) && st.glide) { if (st._py !== undefined) st.hopY = Math.max(fondo || 0.001, st.hopY + st._py - st.y); st._py = st.y; } else st._py = undefined; // in the courses that are flown the height is kept above the sea, not above the ground
  if (SALA()) st.y = gioco.y0;
  carW.set(st.x, st.y + st.hopY + st.rampY - (st.giu || 0) + (GR.x || 0), st.z); car.position.copy(carW);
  const gF = suolo(st.s + 2, st.u, tg), gB = suolo(st.s - 2, st.u, tg), gL = suolo(st.s, st.u + 0.9, tg), gR = suolo(st.s, st.u - 0.9, tg);
  const pitch = -Math.atan2(gF - gB, 4) * Math.cos(st.h - roadH), conca = concaPiega(st.s, st.u) + ondaPiega(st.s, st.u) + (THEME === 'vulcano' ? fiumePiega(0) : THEME === 'neve' && !GIRO && !st.air ? disgeloPiega(st.s, st.u) : vermeOn && !st.air ? vermePiega(st.s, st.u) : 0), roll = conca || concaK(st.s) > 0 ? 0 : Math.atan2(gL - gR, 1.8) * 0.6 + (st.bz && st.bz.posa && st.bz.su ? st.bz.su.tilt || 0 : 0);
  if (st.spin > 0) { st.spin -= dt; if (Math.random() < 0.5) emit(carW.clone().add(new THREE.Vector3(0, 0.4, 0)), new THREE.Vector3((Math.random() - .5) * 2, 1, (Math.random() - .5) * 2), 0x666666, 1, 0.8, false, -0.3); }
  const giroA = st.trick > 0 ? 6.2832 * (1 - Math.pow(st.trick / FIG.T, 1.7)) : 0, botteA = giroA && FIG.q === 2 ? giroA * FIG.v : 0, spin = st.piro ? piroGiro(st.piro) : giroA ? FIG.q ? 0 : giroA * FIG.v : st.spin > 0 ? giravolta(1 - st.spin / 1.3) * Math.PI * 2 : 0, rampP = st.assiA ? -st.assiA : 0;
  ariaT = st.air || st.glide ? ariaT + dt : 0; if (ariaT && ariaT <= dt * 1.5) ariaV = Math.abs(st.slip) > 0.05 ? Math.sign(st.slip) : st.u > 0 ? 1 : -1;
  toccoT += dt; if (capT > 0) { capT = st.glide ? capT - dt : 0; if (st.glide && capT <= 0) { ariaT = 0.01; aliAperte(); } }
  const capA = capT > 0 ? -6.2832 * (1 - Math.pow(capT / CAP, 1.7)) : giroA && FIG.q === 1 ? -giroA : 0; if (botteA) car.position.addScaledVector(tv.set(Math.cos(st.h + st.slip), 0, -Math.sin(st.h + st.slip)), 0.8 * Math.sin(botteA)).y += 0.8 * (1 - Math.cos(botteA)); if (capA) car.position.addScaledVector(tv.set(Math.sin(st.h + st.slip), 0, Math.cos(st.h + st.slip)), -0.8 * Math.sin(capA)).y += 0.8 * (1 - Math.cos(capA)); // (it turns about its middle, not about its wheels)
  const sta = assetto(st.nuota ? clamp(-Math.atan2(st.nuota.vy, Math.max(st.v, 20)) * 0.92, -0.72, 0.72) : st.glide ? -0.06 - (st.glidePitch || 0) * 0.22 + Math.sin(T * 1.7) * 0.03 - (RT ? Math.atan2(st.hopV, Math.max(st.v, 20)) * 0.45 : 0) : st.air ? clamp(-st.hopV * 0.025, -0.3, 0.3) : pitch + rampP - (st.giu || 0) * (0.27 + 0.13 * Math.sin(T * 8.3)), st.glide ? -st.steer * (RT ? RT.aereo ? 0.62 : 0.42 : 0.28) + Math.sin(T * 1.3) * 0.04 + (tg === VERDE ? verdePiega(st) : 0) + (RT || st.fly ? 0 : ariaV * 0.52 * Math.exp(-ariaT * 2.6) * Math.cos(ariaT * 9) * sstep(0, 0.12, ariaT)) /* (the wings open: it swings under them a moment) */ : st.air && !st.piro ? clamp(st.slip * 0.55, -0.36, 0.36) * sstep(0.25, 1.1, st.hopY) /* (thrown up in the middle of a drift, it hangs with its tail out and its outer side down) */ : (st.giu || 0) * 0.17 * Math.sin(T * 6.1), st.glide || st.hopY > 0.03, st.hopV, dt);
  car.rotation.set(sta.x + capA + (giroA && !FIG.q ? 0.5 * Math.sin(giroA / 2) : 0), st.h + st.slip + spin, sta.z + botteA + (st.glide ? 0 : conca * Math.exp(-st.hopY * 0.22) + (st.piro ? 0.34 * Math.sin(Math.PI * clamp(st.piro.t / st.piro.T, 0, 1)) * Math.sin(piroGiro(st.piro)) : 0)), 'YXZ'); body.position.y = -sta.giu; // (moto.js: no jumps, and at the end of a flight the kart sinks on its springs)
  { const su = (st.glide && !(capT > 0) && !st.fly && !st.bolla && !(RT && RT.aereo)) || gliderShow() ? 1 : 0, w = su ? 15 : 10; for (let n = Math.ceil(dt / 0.012), h = dt / n; n-- > 0;) { ali.v += ((su - ali.x) * w * w - ali.v * (su ? 1.15 : 2) * w) * h; ali.x = Math.max(0, ali.x + ali.v * h); } const gk = glider.userData.k = ali.x; glider.visible = gk > 0.02; glider.scale.set(gk, gk, gk); glider.userData.wing.rotation.z = Math.sin(T * 2.1) * 0.04; if (st.glide && !st.fly && !st.bolla && gk > 0.6 && Math.random() < 0.3) for (const sx of [-1, 1]) emit(glider.localToWorld(new THREE.Vector3(sx * 3.7, 0, -0.4)), fwd.clone().multiplyScalar(st.v * 0.9), 0xffffff, 0.35, 0.5, true, 0); }
  body.rotation.z = lerp(body.rotation.z, clamp(roll - (st.drift ? 0 : st.steer * 0.03 * Math.min(1, st.v / 20)) - st.slip * 0.12, -LEAN_MAX, LEAN_MAX), Math.min(1, dt * 4)); // never enough to touch the wheels
    FIU.g = lerp(FIU.g, THEME === 'vulcano' && !GIRO && fiumeSu() ? 0.05 : 1, 1 - Math.exp(-dt * 7));
    for (const w of wheels) { w.w.rotation.x += (st.v + (st.giu || 0) * 80) * FIU.g * dt / 0.36; if (w.front) w.piv.rotation.y = kartDritte() ? 0 : clamp(st.drift ? -st.slip * 0.28 + linea.tira * 0.26 : st.steer * 0.4 - st.slip * 0.6, -STEER_MAX, STEER_MAX); }
  st.wheelA = lerp(st.wheelA, st.drift ? st.slip * 1.6 + linea.tira * 0.8 : st.steer * 1.4 + st.slip * 1.2, dt * 8); // a rubbing finger is seen on the front wheels and in the hands of the driver, not in the way the kart goes
  steeringWheel.rotation.set(-0.5, 0, st.wheelA, 'XYZ'); kartTick(dt, T, frenzyT > 0); kartMove(dt, st.v || 0, st.fly || voloOn && st.glide && st.s < RT?.nido - 240 ? 1 : 0); sidecar.position.y -= sta.giu * 0.8; buddyTick(dt, T, st.v, st.steer, phase !== 'menu' && (st.air || st.glide || cheerT > 0));
  left.set(Math.cos(st.h), 0, -Math.sin(st.h)); if (SALA()) gioco.inclina(car);
  car.updateMatrixWorld();
  // ---- sparks, dust, flames ----
  const lvl = st.drift ? driftLevel(st.charge) : 0;
  for (const w of wheels) if (!w.front) {
    const wp = new THREE.Vector3(w.x, 0.05, w.z).applyMatrix4(car.matrixWorld);
    if (offroad && st.v > 8 && Math.random() < 0.5) emit(wp, new THREE.Vector3(Math.random() - .5, 0.6 + Math.random(), Math.random() - .5).addScaledVector(fwd, -1), 0xd9c9a0, 0.9, 0.9, false, -0.5);
  }
  for (const f of flames) { const s = st.boost > 0 && toccoT > 0.12 || speedT > 0 || frenzyT > 0 ? 1 + Math.random() * 0.4 : 0.001; f.visible = s > 0.5 || phase !== 'race'; f.scale.set(s, s, s * (1.2 + Math.random() * 0.6)); }
  scintilleTick(dt, T, { st, car, ruote: RUOTE_D, liv: lvl, attesa: st.dSave && held ? driftLevel(st.dSave.charge) : 0, colpo: st.drift && mano.colpo > 0, fuma: !offroad && !underwater && !nuoto, su: phase !== 'menu' && phase !== 'intro' });
  if (THEME === 'vulcano' && !GIRO) fiumeTick(dt, T, st, bots, phase === 'race', FIU);
  if (verdeOn()) verdeTick(dt, T, st, bots, phase === 'race', SMER);
  if (THEME === 'neve' && !GIRO) disgeloTick(dt, T, st, bots, phase === 'race', DIS);
  if (vermeOn) vermeTick(dt, T, st, bots, phase === 'race', VER);
  // ---- items ----
  let onRamp = false, assiY = 0, assiA = 0; // assiY, assiA: how high and how tilted the kart is with its two axles on a ramp (the front one gets there first, and leaves first)
  let inAria = false;
  for (const [, g] of chunks) for (const it of g.userData.items || []) {
    if (it.vola && Math.abs(it.s - st.s) < 420) it.vola(T);
    if (it.taken) continue;
    if (Math.abs(it.s - st.s) > (it.oltre || 90) /* oltre: a hill so big that the rivals are seen climbing it from far away */ && !(it.L > 90 && st.s > it.s && st.s < it.s + it.L + 14)) continue; // (the floor of the bottle is longer than that)
    if (it.kind === 'ramp') {
      const d = st.s - it.s, H = (z, x = st.u - it.u) => it.prof ? it.prof(z, T, x) : Math.max(0, it.H * z / it.L + (it.m ? roadY(it.s) - 0.02 - roadY(it.s + z) : 0)), su = d >= 0 && d < it.L; // x: how far from its middle (a shell is lower at the sides). A ramp laid down flat stands higher and higher over a road that goes down
      const inW = Math.abs(st.u - it.u) < it.W / 2 + 0.9, assi = () => { const Q = z => z <= 0 ? 0 : z <= it.L ? H(z) : H(it.L) + (H(it.L) - H(it.L - 0.6)) / 0.6 * (z - it.L), a = Q(d + 1.4), b = Q(d - 1.4); if (a + b > assiY * 2) { assiY = (a + b) / 2; assiA = Math.atan2(a - b, 2.8); } };
      for (const b of bots) if (b.on) { const e = b.s - it.s; if (e >= 0 && e < it.L && Math.abs(b.u - it.u) < it.W / 2 + 0.3) { b.ry = Math.max(b.ry || 0, H(e, b.u - it.u)); b.rv = 6.5 * (it.salto || 1); it.sopra?.(); } }
      if (su && inW) { const h = H(d);
        // coming down onto the ramp from a hop or a jump: land ON its surface, never inside it
        if (st.air && !st.fly && st.hopY <= h + 0.05 && st.hopY > h - 0.8 && st.hopV <= 0) { st.air = false; st.glide = false; st.crest = false; st.hopY = 0; st.hopV = 0; st.rampY = h; if (st.dSave) riprendi(); }
        if (!st.air && !it.viva && h > st.rampY + 0.75 && d > 1.5 && H(Math.max(0, d - st.v * dt - 0.5)) > st.rampY + 0.75) { const e = Math.sign(st.u - it.u) || 1; st.u = it.u + e * (it.W / 2 + 0.95); st.uv = e * Math.max(1.5, Math.abs(st.uv) * 0.4); continue; } // against the side of a bridge: along it, not up the wall
        if (!st.air) { st.rampY = h; st.rampA = it.prof || it.m ? Math.atan(H(Math.min(it.L, d + 0.6)) - H(Math.max(0, d - 0.6))) / 1.2 : Math.atan2(it.H, it.L); onRamp = true; assi(); it.sopra?.(); if (it.W < 14 && it.tipo !== 'tartaruga') { const x = st.u - it.u, l = it.W / 2 - 1.1; if (Math.abs(x) > l) st.u += (Math.sign(x) * l - x) * (1 - Math.exp(-dt * 7)); } /* (who climbs onto a narrow one by its edge is led inside by its side: never with two wheels in the void) */ } } else if (inW && !st.air && d > -1.4 && d < 0) assi();
      else if (d >= it.L && d < it.L + 12 && !it.used && !st.air && inW && st.rampY > 0.4 * it.H) { it.used = true; launch(it); }
      else if (it.muro && inW && !st.air && d >= it.L && d < it.L + it.muro) { const e = Math.sign(st.u - it.u) || 1; st.u = it.u + e * (it.W / 2 + 0.95); st.uv = e * Math.max(1.5, Math.abs(st.uv) * 0.4); } // the part of it past the ramp
      continue;
    }
    // the flight: rings to thread one after the other, and warm air that carries the glider up
    if (it.kind === 'anello') { if (!it.preso && st.glide && phase === 'race' && Math.abs(it.s - st.s) < 2.6 && Math.hypot(it.u - st.u, roadY(it.s) + it.h - carW.y - 0.9) < (RT ? 4 : 3.5)) prendiAnello(it); continue; }
    if (it.kind === 'corrente') { if (st.glide && phase === 'race' && Math.abs(it.s - st.s) < 7 && Math.abs(it.u - st.u) < 5) { inAria = true; if (!it.usato) { it.usato = true; beep(420, 1100, 0.5, 0.05, 'sine'); buzz(20); cheerT = 1; } } continue; }
    if (it.kind === 'millet') {
      it.m.rotation.y = T * 2.6 + it.s;
      if (!it.air && !it.botNo && phase === 'race') for (const b of bots) { if (!b.on || Math.abs(b.s - it.s) > 2 || Math.abs(b.u - it.u) > 1.6) continue; if (Math.random() < 0.3) { it.taken = true; it.m.visible = false; b.seeds = (b.seeds || 0) + 1; for (let k = 0; k < 6; k++) emit(it.m.position, new THREE.Vector3((Math.random() - .5) * 3, 1.5 + Math.random() * 2, (Math.random() - .5) * 3), 0xffe680, 0.5, 0.5, true, 2, true); } else it.botNo = true; break; }
      if (it.taken) continue;
      if (it.ring && !it.pulled) { const a = it.ring.a0 + T * 2.4; it.u = it.ring.cu + Math.cos(a) * it.ring.R; it.s = it.ring.cs + Math.sin(a) * it.ring.R; const wp = worldAt(it.s, it.u); it.m.position.x = wp.x; it.m.position.z = wp.z; }
      if (!it.air && !it.ring && !it.pulled) viene(it, dt); // what is almost within reach comes to meet the kart
      if (!it.pulled) it.m.position.y = roadY(it.s) + (it.air || 1.0 + concaY(it.s, it.u)) + Math.sin(T * 3 + it.s) * 0.12;
      if (magnetT > 0) { const d = it.m.position.distanceTo(carW); if (d < 17) { it.pulled = true; it.m.position.lerp(tv.copy(carW).add(new THREE.Vector3(0, 1, 0)), 1 - Math.exp(-dt * 7)); if (d < 1.8) { it.taken = true; it.m.visible = false; collectMillet(it.m.position); continue; } } }
    }
    if (it.kind === 'fila') { // a row of boxes right across the road: everybody who crosses the line gets one, even if somebody has just emptied that place
      if (it.aria) { const d = it.s - st.s, y = Math.max(quotaTiro(it.s) + 0.9, roadY(it.s) + 1.4); it.y = it.y === undefined || d > 260 ? y : lerp(it.y, y, 1 - Math.exp(-dt * (d < 60 ? 9 : 2.5))); if (d > 0) for (const b of it.box) b.p.y = it.y; } // in the air the row waits at the height you come at
      if (Math.abs(it.s - st.s) < 460) { it.box.forEach((b, i) => { b.pop = T < b.back ? 0 : Math.min(1, (b.pop ?? 1) + dt * 4); it.g.userData.metti(i, b.p.x, b.p.y + Math.sin(T * 2.2 + b.u) * 0.15, b.p.z, sstep(0, 1, b.pop)); }); it.g.instanceMatrix.needsUpdate = true; }
      if (phase !== 'race') { it.ps = null; continue; }
      const passa = (u, mio) => { const b = it.box.reduce((a, q) => Math.abs(q.u - u) < Math.abs(a.u - u) ? q : a); if (T >= b.back) { const cols = [0xffd56a, 0xfff2c4, 0x9fe8e0]; for (let i = 0; i < (mio ? 14 : 5); i++) emit(b.p, new THREE.Vector3((Math.random() - .5) * 8, 1 + Math.random() * 5, (Math.random() - .5) * 8).addScaledVector(fwd, mio ? st.v * 0.62 : 0), cols[i % 3], 0.5, 0.7, true, 7, i % 2 === 0); if (mio) for (let i = 0; i < 4; i++) emit(b.p, new THREE.Vector3((Math.random() - .5) * 5, 2.5 + Math.random() * 3, (Math.random() - .5) * 5).addScaledVector(fwd, st.v * 0.8), 0xffe27a, 0.42, 1.2, false, 3, 'petal'); } b.back = T + 0.9; return b; };
      if (it.ps != null && it.ps < it.s && st.s >= it.s && st.s - it.ps < 8 && (it.aria || st.hopY + st.rampY < 2.6)) { const b = passa(st.u, true), gia = rolling(); meta.ev('box'); startRoll(); if (rolling() && !gia) apriCubo(b.p, () => $('slots').firstElementChild.animate([{ transform: 'scale(1)' }, { transform: 'scale(1.13)' }, { transform: 'scale(1)' }], 260)); if (!suona('cubo', 0.6)) { beep(2350, 2320, 0.16, 0.035, 'sine'); beep(3480, 3440, 0.10, 0.018, 'sine'); beep(1750, 2650, 0.07, 0.035, 'sine'); setTimeout(() => beep(2150, 3150, 0.09, 0.035, 'sine'), 90); } } it.ps = st.s;
      for (const b of bots) if (b.on) { if (b.fs != null && b.fs < it.s && b.s >= it.s && b.s - b.fs < 8) { passa(b.u); if (THEME === 'arena') { if (Math.random() < 0.3) b.atk = Math.min(b.atk ?? 9, 1.5 + Math.random() * 3); else b.v += 5; } else rivaleCubo(b, 1 + bots.filter(q => q !== b && q.on && q.s > b.s).length + (st.s > b.s ? 1 : 0)); } }
      continue;
    }
    if (it.kind === 'pad' && phase === 'race' && THEME !== 'arena') for (const b of bots) if (b.on) rivalePiastra(b, it); // they go for the pads too
    if (Math.abs(it.s - st.s) < 2.4 && Math.abs(it.u - st.u) < (it.largo || (it.air ? 2.8 : it.kind === 'pad' ? 2.2 : 2.15)) && (it.air ? Math.abs(it.m.position.y - carW.y - 0.8) < (RT ? 3 : 2.2) : st.hopY < 1.5) && phase !== 'menu') {
      if (it.kind === 'millet') { it.taken = true; it.m.visible = false; collectMillet(it.m.position); }
      else if (st.boost < 0.6) { st.boost = 1.3; st.v = Math.max(st.v, 40); flash('Turbo!', '#ffd23f'); beep(400, 1200, 0.3, 0.07, 'sawtooth'); cheerT = 1; }
    }
  }
  for (const b of bots) b.fs = b.s;
  if (inAria) { st.termica = 0.35; if (Math.random() < 0.6) emit(carW.clone().add(new THREE.Vector3((Math.random() - .5) * 4, -1, (Math.random() - .5) * 4)), new THREE.Vector3(0, 9, 0), 0xffffff, 0.5, 0.6, true, -2); } else st.termica = Math.max(0, (st.termica || 0) - dt);
  if (!onRamp) { if (st.rampY > 0.45 && !st.air && phase === 'race') { st.hopY = st.rampY; st.hopV = 0; st.air = true; st.crest = true; st.tricked = false; } st.rampY = 0; } // off the side of a ramp or of a bridge: it drops, it does not jump down in one frame
  { const su = st.hopY + (assiY || st.rampY); st.assiA = assiA; scalino(GR, su, st.hopY > 0 ? st.hopV : 0, dt); if (assiY || onRamp || GR.x) { carW.y = st.y + su - (st.giu || 0) + GR.x; car.position.y = carW.y; } } // the ramp height of this frame, not the previous one
  padTex.offset.y = (T * 1.6) % 1;
  cubiTick(T);
  updateRoll(dt / ritmo); updateFlies(dt); updateEffects(dt); updateRival(dt); updateOggetti(dt); doniTick(dt, T, st, phase === 'race', car, DONI); updateEggs(dt); updateSea(dt); updatePops(dt); if ((T * 4 | 0) !== renderHint.k) { renderHint.k = T * 4 | 0; renderHint(); }
  if (frenzyT > 0) {
    frenzyT -= dt; cheerT = Math.max(cheerT, 0.5);
    paint.color.setHSL((T * 0.7) % 1, 0.9, 0.42); paint.emissive.setHSL((T * 0.7 + 0.5) % 1, 1, 0.1);
    arpT -= dt; if (arpT < 0 && !music) { arpT = 0.11; const n = [523, 659, 784, 1047, 784, 659][arpI++ % 6]; beep(n, n, 0.1, 0.03, 'triangle'); }
    $('frz').style.width = (frenzyT / FREN * 100) + '%';
    if (frenzyT <= 0) endFrenzy();
  }
  if (ibiscoT > 0 && frenzyT <= 0 && Math.random() < 0.12) emit(tv.copy(carW).add(new THREE.Vector3(0, 0.5, 0)), new THREE.Vector3((Math.random() - .5), 1, (Math.random() - .5)).addScaledVector(fwd, -2), 0xff7ab8, 0.45, 0.7, true, 0, true);
  if (magnetT > 0 && frenzyT <= 0 && Math.random() < 0.10) emit(tv.copy(carW).add(new THREE.Vector3(0, 1.2, 0)), new THREE.Vector3((Math.random() - .5) * 3, (Math.random() - .5) * 2, (Math.random() - .5) * 3), 0x9ad8ff, 0.35, 0.5, true, 0, true);
  if (VOLO()) updateVolRoll(dt); if (phase === 'race' && sGoal && st.s >= sGoal && !st.volRoll) finish();
  if (phase === 'finish' && fin) { if (VOLO()) updateVolFinish(dt); else updateFinish(dt); }
  if (phase === 'finish' && finishT < 2.2 && Math.random() < 0.7) emit(tv.copy(carW).add(new THREE.Vector3((Math.random() - .5) * 8, 4 + Math.random() * 3, (Math.random() - .5) * 8)), new THREE.Vector3((Math.random() - .5) * 2, 1, (Math.random() - .5) * 2), new THREE.Color().setHSL(Math.random(), 1, 0.6), 0.6, 1.4, true, 2, true);
  // ---- characters ----
  turnTimer -= dt;
  if (!turnState && turnTimer < 0 && !st.drift) turnState = { t: 0, dur: 2.6 + Math.random() * 1.2 };
  if (turnState) { turnState.t += dt; const k = turnState.t / turnState.dur, e = Math.sin(Math.min(1, k) * Math.PI); driver.yaw = -2.3 * sstep(0, 0.25, k) * sstep(1, 0.75, k); driver.tw = -0.55 * e; driver.wave = sstep(0.1, 0.3, k) * sstep(0.95, 0.7, k); if (k >= 1) { turnState = null; turnTimer = 9 + Math.random() * 8; } }
  else { driver.yaw = 0.12 * Math.sin(T * 0.4) + st.steer * 0.25; driver.tw = 0; driver.wave = 0; }
  if (!passenger.P.visible) { pTurn = null; pTurnTimer = 5; chat = null; chatT = 5; } // Mirtilla drives alone
  pTurnTimer -= dt;
  if (!pTurn && pTurnTimer < 0 && !turnState) pTurn = { t: 0, dur: 3 + Math.random() };
  if (pTurn) { pTurn.t += dt; const k = pTurn.t / pTurn.dur; passenger.yaw = (pTurn.avanti ? 0.12 : 2.2) * sstep(0, 0.25, k) * sstep(1, 0.75, k); passenger.tw = (pTurn.avanti ? 0 : 0.5) * Math.sin(Math.min(1, k) * Math.PI); passenger.wave = sstep(0.15, 0.35, k) * sstep(0.95, 0.7, k); if (k >= 1) { pTurn = null; pTurnTimer = 9 + Math.random() * 8; } }
  else { passenger.yaw = 0.45 * Math.sin(T * 0.23) * (0.5 + 0.5 * Math.sin(T * 0.11)) + st.steer * 0.2; passenger.tw = 0; passenger.wave = 0; }
  if (greet) { greet.t += dt;
    bubble($('sayD'), driver, greet.t > 0.35 && greet.t < 2.8);
    if (greet.t >= 2.8 && !greet.p) { greet.p = true; pTurn = { t: 0, dur: 3.2 }; }
    const other = passenger.P.visible ? passenger : dogHead(); bubble($('sayP'), other || driver, !!other && greet.t > 3.1 && greet.t < 5.9);
    if (greet.t > 6.3 || phase === 'menu' || phase === 'race') { greet = null; $('sayD').style.opacity = $('sayP').style.opacity = 0; pTurnTimer = 10; } }
  // ---- little scenes so they are never still: chatting, pointing at dolphins, one-handed driving ----
  chatT -= dt;
  if (!chat && chatT < 0 && !turnState && !pTurn && phase !== 'menu') chat = { t: 0, dur: 5 + Math.random() * 2, first: Math.random() < 0.5 ? driver : passenger };
  driver.talk = passenger.talk = 0; driver.laugh = lerp(driver.laugh, 0, dt * 3); passenger.laugh = lerp(passenger.laugh, 0, dt * 3);
  if (chat) {
    chat.t += dt; const k = chat.t / chat.dur, look = sstep(0, 0.12, k) * sstep(1, 0.85, k);
    driver.yaw = lerp(driver.yaw, -0.7 + Math.sin(T * 0.8) * 0.1, look * (st.drift ? 0.3 : 0.7)); passenger.yaw = lerp(passenger.yaw, 0.8, look);
    const second = chat.first === driver ? passenger : driver;
    if (k > 0.08 && k < 0.45) chat.first.talk = 1; else if (k > 0.45 && k < 0.8) second.talk = 1; else if (k >= 0.8) { driver.laugh = passenger.laugh = 1; }
    if (k >= 1) { chat = null; chatT = 7 + Math.random() * 8; }
  }
  let seaShow = 0; for (const d of dolphins) if (d.visible && d.position.distanceTo(carW) < 140) seaShow = 1;
  passenger.point = lerp(passenger.point, seaShow && !chat && !pTurn ? 1 : 0, dt * 3);
  if (passenger.point > 0.05) passenger.yaw = lerp(passenger.yaw, 1.15, passenger.point);
  driver.relax = lerp(driver.relax, !st.drift && Math.abs(st.steer) < 0.3 && !turnState && Math.sin(T * 0.13) > 0.2 ? 1 : 0, dt * 2.5);
  const sadNow = fin && fin.stars === 1 && fin.verdict && nest?.userData.fam && finishT - fin.vT > nest.userData.fam.nati;
  for (const p of [driver, passenger]) p.hug = lerp(p.hug, sadNow ? 1 : 0, dt * 3);
  if (driver.hug > 0.05) { driver.yaw = lerp(driver.yaw, -0.9, driver.hug); passenger.yaw = lerp(passenger.yaw, 0.9, passenger.hug); driver.wave = passenger.wave = 0; driver.relax = 0; passenger.point = 0; cheerT = 0;
    if (Math.random() < dt * 8) for (const p of [driver, passenger]) if (p.P.visible) emit(p.head.getWorldPosition(tv).add(new THREE.Vector3(0, -0.05, 0)), new THREE.Vector3((Math.random() - .5) * 0.6, 0.6, (Math.random() - .5) * 0.6), 0x8fd3ff, 0.09, 0.7, false, 6); }
  cheerT = Math.max(0, cheerT - dt); if (!st.air) FIG.on = false; { const su = FIG.on && (st.trick <= 0 || FIG.q === 3) && !st.glide && restaAria() > 0.2 ? 1 : 0; FIG.su += (su - FIG.su) * (1 - Math.exp(-dt * 15)); }
  const cheer = sstep(0, 0.25, cheerT);
  for (const p of [driver, passenger]) {
    p.cheer = lerp(p.cheer, cheer, dt * 8);
    p.torso.rotation.y = p.tw; p.head.rotation.y = p.yaw - p.tw * 0.2;
    p.head.rotation.x = -0.05 + (p === driver ? 0.035 * Math.sin(T * 7.4) : 0.025 * Math.sin(T * 2.1)) - p.cheer * 0.15 - p.laugh * 0.12 * Math.abs(Math.sin(T * 9)) + p.talk * 0.03 * Math.sin(T * 11);
    p.head.rotation.z = (p === passenger ? 0.06 * Math.sin(T * 0.7) : 0.03 * Math.sin(T * 3.7)) - st.steer * 0.08 * Math.min(1, st.v / 15);
    if (!p.out) p.P.rotation.x = lerp(p.P.rotation.x, st.boost > 0 ? -0.12 : 0, dt * 5);
    if (!p.out) p.P.rotation.z = lerp(p.P.rotation.z, st.steer * 0.12 * Math.min(1, st.v / 15) + st.slip * 0.28 + p.hug * (p === driver ? 0.22 : -0.22) + p.hug * 0.04 * Math.sin(T * 7), dt * 6);
    if (!p.out) p.P.position.y = 0.68 + Math.sin(T * 11 + p.o.x) * 0.004 * st.v / 20 + (offroad ? 0.008 * Math.sin(T * 47 + p.o.x * 5) : 0) + body.position.y * 1.25 + 0.24 * FIG.su;
    for (const e of p.eyes) e.rotation.y = lerp(e.rotation.y, st.steer * 0.25, dt * 5);
    poseArms(p, T, p === driver ? st.wheelA : 0);
  }
  for (const hb of [passenger.head.userData.back, driver.head.userData.back]) if (hb) { hb.rotation.x = 0.15 + Math.min(0.55, Math.abs(st.v) * 0.013) + Math.sin(T * 9) * 0.05 * Math.min(1, st.v / 20); hb.rotation.z = Math.sin(T * 6.3) * 0.04 - st.slip * 0.2; }
  // ---- cockatiels ----
  const nestW = nest && birdsHome ? nidoV.copy(nest.position).add(tv.set(0, 4, 0)) : null;
  volaV = lerp(volaV, st.glide && !nestW ? 1 : 0, 1 - Math.exp(-dt * 1.8)); // on a glide the flock opens in a V and flies along
  // while somebody is on stage in front of the kart, the flock keeps beside and behind, so nobody covers the show
  scenaV = lerp(scenaV, phase === 'race' && !nestW && (THEME === 'vita' && !GIRO && st.s > LAB[0] - 60 && st.s < LAB[0] + 292 || sognoOn && st.s > 2090 && st.s < 3150 || cuoreOn && st.s > forma().porta - 170) ? 1 : 0, 1 - Math.exp(-dt * 2.2));
  { const g = phase === 'race' && !GIRO && GRANDI[THEME]?.find(([a, b]) => st.s > a && st.s < b), h = scenaV > 0.4 && THEME === 'jazz' || !!g && !g[2], m = h || !!g; if (m !== senzaM) { senzaM = m; $('hud').classList.toggle('largo', m); } if (h !== scenaH) { scenaH = h; $('hud').classList.toggle('scena', h); } } // while the dancers are up there, or the mountain opens its eyes, the items go down into the corner
  for (const b of extraBirds) if (b.userData.caccia) caccia(b, dt);
  VOLO_.s = st.s; VOLO_.u = st.u; VOLO_.alto = carW.y - roadY(st.s); VOLO_.vola = volaV; VOLO_.scena = scenaV; VOLO_.casa = nestW; VOLO_.sopra = cambOn && phase === 'race' && st.s > 1940 && st.s < MAR.riva ? MAR.su : 0; VOLO_.quanto = nestW ? sstep(0, 3, finishT) : 0; stormoVola(dt, T, TUTTE, VOLO_); // (stormo.js: they fly with the kart, they are not tied to it)
  chirpT -= dt; if (chirpT < 0) { if (started) chirp(); chirpT = frenzyT > 0 ? 0.8 + Math.random() : 2 + Math.random() * 5; }
  // ---- dolphins (only where they can be seen: under the seaplane; the other courses have theirs, or no sea) ----
  const delfini = !!rotta()?.aereo; if (!delfini) for (const d of dolphins) d.visible = false;
  if (delfini) for (const pod of [0, 1]) if (dolphins.filter(d => d.userData.st.pod === pod).every(d => d.userData.st.s < st.s - 60 || d.userData.st.s > st.s + 900)) respawnPod(pod, st.s);
  if (delfini) for (const d of dolphins) {
    const q = d.userData.st; q.s += q.spd * dt; q.t += dt;
    const ph = ((q.t % q.period) + q.period) % q.period, jt = 1.25, p = worldAt(q.s, q.u); pathAt(q.s, tmp);
    let y, pit;
    if (q.t >= 0 && ph < jt) { const k = ph / jt; y = 9.2 * k * (1 - k) - 0.4; pit = Math.atan2((1 - 2 * k) * 9.2 / jt, q.spd); if (!q.inAir) { q.inAir = true; splash(p); } }
    else { if (q.inAir) { q.inAir = false; splash(p); } y = -1.4; pit = 0; }
    d.visible = y > -1.2 && q.t >= 0; d.position.set(p.x, y, p.z); d.rotation.set(-pit, tmp.h, 0, 'YXZ'); d.userData.tail.rotation.x = Math.sin(T * 8 + q.k) * 0.3;
  }
  updateParts(dt);
  for (const b of boats) { b.position.y = Math.sin(T * 1.2 + b.userData.ph) * 0.12; b.rotation.z = Math.sin(T * 0.9 + b.userData.ph) * 0.05; }
  updateChunks(false); tourTick();
  // ---- camera ----
  const loc = (x, y, z, out) => out.copy(carW).addScaledVector(left, x * car.scale.x).addScaledVector(fwd, z * car.scale.z).add(tv.set(0, y * car.scale.y, 0));
  let stiff = 6; if (phase !== 'finish') ARR.su = false;
  // the view turns with the kart, calmly, and looks into the bend before the kart gets there: what comes next is always on the screen
  { let piega = 0; if (phase === 'race' && !rotta() && !st.fly) { pathAt(st.s + 8 + st.v * 0.5, tmpA); pathAt(st.s, tmpB); piega = clamp(tmpA.h - tmpB.h + (st.tg ? st.tg.A(st.s + 8 + st.v * 0.5) - st.tg.A(st.s) : 0), -0.5, 0.5); } camPiega = lerp(camPiega, piega, 1 - Math.exp(-dt * 5)); }
  camDer = lerp(camDer, st.drift ? 1 : 0, 1 - Math.exp(-dt * (st.drift ? 4 : 2.6))); /* in a drift the eye goes with the road and lets the kart turn: one must see which way it faces */
  { const y = st.h - (rotta() || st.fly ? 0 : 0.45 * (st.yawOff || 0)) + st.slip * lerp(0.24, 0.10, camDer) + camPiega * lerp(0.8, 0.55, camDer) + (THEME === 'capovolta' && !GIRO ? capoGira(st.s) : 0); if (firstCam || Math.abs(y - yawDa) > 0.5) yawDa = y; camYaw = indietro(camYaw, yawDa, y, 3.2, dt); yawDa = y; }
  if (THEME === 'capovolta' && !GIRO) { const d = capoVarca(st.s); if (d) for (const v of [camPos, camLook, camDa, lookDa]) v.z += d; } // the leap between the two avenues is a step on the map, that the eye must not see
  if (phase === 'finish' && VOLO() && volNest) { const c = volNest.position; const R0 = 19; let fx = c.x, fz = c.z; const a0 = Math.hypot(carW.x - c.x, carW.z - c.z) > 3 ? Math.atan2(carW.x - c.x, carW.z - c.z) : st.h + Math.PI; if (vf) { const [m, n] = vf.people.map(q => q.p.P.position), k = dolce5(vf.t4 - 1.2, vf.t4 + 2.6, finishT), a = a0 + lerp(0.3, 0.2 + 0.16 * Math.sin(finishT * 0.3), k), Q = lerp(9.5, 13.5, k); fx = (m.x + n.x) / 2; fz = (m.z + n.z) / 2; camTarget.set(fx + Math.sin(a) * Q, c.y + lerp(4.4, 7.8, k), fz + Math.cos(a) * Q); lookTarget.set(fx, c.y + lerp(1.3, 1.9, k), fz); } else { const a = a0 + 0.55 + 0.35 * Math.sin(finishT * 0.3); camTarget.set(fx + Math.sin(a) * R0, c.y + 7 + R0 * 0.2, fz + Math.cos(a) * R0); lookTarget.set(fx, c.y + 2.8, fz); } arrivoDa(dt); const q = 1 - dolce5(0, 2.4, finishT); if (q > 0) { camTarget.lerp(tv.copy(carW).add(ARR.o), q); lookTarget.lerp(tv.copy(carW).add(ARR.l), q); } stiff = lerp(9, 1.6, sstep(0.4, 3, finishT)); }
  else if (phase === 'finish') { arrivoVista(finishT, dt); const andata = fin && fin.stars === 1 && fin.verdict && nest?.userData.fam ? finishT - fin.vT - nest.userData.fam.parte - 3 : -1; /* one star: the mother has flown away, back to the two of them */
    if (fin && fin.verdict && nest.userData.fam && andata < 3) { const cw = new THREE.Vector3(), lk = new THREE.Vector3(), kk = nest.userData.fam.cam(cw, lk); nest.localToWorld(cw); nest.localToWorld(lk); const cp2 = project(cw.x, cw.z, sGoal); cw.y = Math.max(cw.y, heightAt(cp2.s, cp2.u) + 2, roadY(cp2.s) + 2.5); camTarget.lerp(cw, kk); lookTarget.lerp(lk, kk); } // diagonally from the road side: the eggs face this way
    if (andata > 0) { const c2 = worldAt(st.s + 5, st.u - 4); camTarget.lerp(tv.set(c2.x, st.y + 2.6, c2.z), dolce5(0.3, 3, andata)); lookTarget.lerp(tv.set(carW.x, carW.y + 1.5, carW.z), dolce5(0, 1.5, andata)); }
    stiff = lerp(9, 1.8, sstep(2.5, 5.5, finishT)); }
  else if (THEME === 'arena' && phase === 'intro') stiff = arena.cam(introT - 3.4, carW, fwd, left, camTarget, lookTarget);
  else if (THEME === 'arena' && phase === 'gioco') stiff = arena.camFine(carW, st.h, camTarget, lookTarget);
  else if (SALA()) { stiff = gioco.vista(carW, st, dt, camTarget, lookTarget); camYaw = gioco.cy; }
  else if (filmDolci()) stiff = hanselCam(introT, carW, camYaw, st.u, camTarget, lookTarget);
  else if (phase === 'intro') {
    const k = introT;
    // 0–2 s: from high above the coast down onto the car; then a close 3/4 shot from behind on Gabri, then on McNugget; then ease into the race camera
    const a = sstep(0, 2.2, k), side = k < 4.6 ? -1.6 : 1.6, sideK = sstep(1.8, 3, k) * (1 - sstep(4.3, 5.1, k)) + sstep(4.3, 5.1, k);
    loc(lerp(9, side * sideK, a), lerp(dopoBang ? 64 : 26, 2.9, a), lerp(dopoBang ? -46 : -16, -4.6, a), camTarget);
    if (k > 7.2) { const cf = new THREE.Vector3(Math.sin(camYaw), 0, Math.cos(camYaw)); tv.copy(carW).addScaledVector(cf, -6.4).add(new THREE.Vector3(0, 2.35, 0)); camTarget.lerp(tv, sstep(7.2, 8.2, k)); }
    if (dopoBang) { const b = sstep(0.5, 2.3, k > 6.9 ? 9 : k); loc(lerp(6, 0, b), lerp(26, 1.35, b), lerp(170, 0.3, b), lookTarget); } else loc(0, lerp(0.4, 1.35, a), lerp(0, 0.3, a), lookTarget); // from space: first the volcanoes, then the car
    stiff = k < 0.1 ? 60 : 3.2;
  }
  else if (camMode === 0) {
    const look = clamp(-driver.yaw / 2.3, 0, 1) - clamp(passenger.yaw / 2.2, 0, 1);
    const cf = new THREE.Vector3(Math.sin(camYaw), 0, Math.cos(camYaw)), cl = new THREE.Vector3(Math.cos(camYaw), 0, -Math.sin(camYaw));
    glideCam = lerp(glideCam, st.glide ? 1 : 0, 1 - Math.exp(-dt * 2));
    const dist = 6.4 + Math.min(Math.abs(st.v), 50) * 0.03 + (st.boost > 0 ? 0.8 : 0) + glideCam * (voloOn ? 3.1 : 2.5);
    const sale = salita * (1 - glideCam); // on a climb the view leans back with the road, on the way down it leans forward and the valley opens below
    camTarget.copy(carW).addScaledVector(cf, -dist).addScaledVector(cl, -look * 1.4).add(tv.set(0, 2.35 + glideCam * ((voloOn ? 1.5 : 3.2) - 2.5 * notteV) - sale * dist * 0.62, 0));
    lookTarget.copy(carW).addScaledVector(cf, 3).add(tv.set(0, 1.15 + sale * 2.7 + (voloOn ? glideCam * 1.15 : 0), 0)); stiff = 9;
    // on the road the eye is higher: between the kart and the horizon there is the road with everything that is coming. And it does not run after the kart sideways: one sees it cross the lanes
    camAlta = lerp(camAlta, rotta() || st.fly || st.glide ? 0 : innerWidth < innerHeight * 0.8 ? 1 : 0.55, 1 - Math.exp(-dt * 2.2)); camTarget.addScaledVector(cf, -0.3 * camAlta - 1.0 * camDer * camAlta).add(tv.set(0, 1.05 * camAlta + 0.2 * camDer * camAlta, 0)); lookTarget.add(tv.set(0, -0.12 * camAlta, 0)); /* (a kart that is turned takes up more of an upright phone: the eye draws back a little) */
    let suo = 0; /* how much the place frames the kart in its own way: there the eye does not rise */ piroCam = lerp(piroCam, st.piro ? 1 : 0, 1 - Math.exp(-dt * (st.piro ? 9 : 4))); suo = piroCam; if (piroCam > 0.01) { camTarget.addScaledVector(cf, -2.2 * piroCam).add(tv.set(0, -1.7 * piroCam, 0)); lookTarget.add(tv.set(0, 0.5 * piroCam, 0)); } // while the kart turns in the air the eye stays lower, and sees it against the sky
    if (neveOn && phase === 'race' && !st.fly && !st.glide) { const k = golVista(); golCam += (k - golCam) * (1 - Math.exp(-dt * 2.2)); if (golCam > 0.01) { suo = Math.max(suo, golCam * 0.5); camTarget.addScaledVector(cf, -1.5 * golCam).add(tv.set(0, 2.1 * golCam, 0)); lookTarget.addScaledVector(cf, 7 * golCam).add(tv.set(0, 0.5 * golCam, 0)); } } else golCam = 0; /* over the snowball one still has to see the road */
    camLato = lerp(camLato, phase === 'race' && !rotta() && !st.fly ? -(st.tg ? st.u - st.tg.U(st.s) : st.u) * (st.u < 0 && sidecar.visible ? 0.045 : 0.09) : 0, 1 - Math.exp(-dt * 5)); camTarget.addScaledVector(cl, camLato); lookTarget.addScaledVector(cl, camLato); if (THEME === 'neve' && !GIRO) { const k = sstep(1530, 1585, st.s) * sstep(1676, 1630, st.s); if (k > 0) { suo = Math.max(suo, k); camTarget.y += 2.4 * k; lookTarget.y -= 0.35 * k; lookTarget.addScaledVector(cl, -1.5 * k); } const q = disgeloVista(); if (q > 0.005) { suo = Math.max(suo, 0.7 * q); camTarget.addScaledVector(cf, -1.6 * q).add(tv.set(0, 2.9 * q, 0)); lookTarget.addScaledVector(cf, 8 * q).add(tv.set(0, 0.1 * q, 0)); } } /* over the lake of the penguins one sees from higher up; on the one that breaks too, to see which slab to go for */
    if (cambOn && phase === 'race') suo = Math.max(suo, cambVista(st, cf, camTarget, lookTarget, dt)); /* in the sea the eye goes up and down with the kart */
    if (vermeOn && phase === 'race') { const q = vermeVista(), w = vermeSguardo(), v = vermeVolo(); if (v > 0.005) { suo = Math.max(suo, v); camTarget.addScaledVector(cf, -2.2 * v).add(tv.set(0, -2.0 * v, 0)); lookTarget.add(tv.set(0, 0.9 * v, 0)); } if (q > 0.005) { suo = Math.max(suo, 0.6 * q); camTarget.addScaledVector(cf, -2.4 * q).add(tv.set(0, 1.5 * q, 0)); lookTarget.addScaledVector(cf, 9 * q).add(tv.set(0, 0.6 * q, 0)); stiff = lerp(stiff, 6.5, q); } if (w > 0.005) lookTarget.addScaledVector(cl, 1.35 * w).add(tv.set(0, 0.35 * w, 0)); } /* on the back of the worm one sees from higher up as far as its head; before its leap the eye turns to where it will come out */
    { const z = !GIRO && balzoDi(st.s, 30); nubeCam = lerp(nubeCam, z && phase === 'race' ? z.tipo === 'nuvole' ? 1 : z.tipo === 'balene' ? 0.7 : z.tipo === 'ninfee' ? 0.6 : z.tipo === 'fune' && st.s > z.a - 6 ? 1.15 : z.tipo === 'bolla' && st.s > z.a && st.s < z.b ? 1.0 : z.tipo === 'aquilone' && st.s > z.a && st.s < z.b ? 0.45 : 0 : 0, 1 - Math.exp(-dt * 1.6)); if (nubeCam > 0.01) { suo = Math.max(suo, Math.min(1, nubeCam)); camTarget.addScaledVector(cf, -2.4 * nubeCam).add(tv.set(0, 1.4 * nubeCam, 0)); lookTarget.addScaledVector(cf, 5 * nubeCam).add(tv.set(0, -0.5 * nubeCam, 0)); stiff = lerp(9, 4.5, nubeCam); } } // among the clouds the view draws back and follows calmly, to let one look round
    if (THEME === 'arena') { const q = project(camTarget.x, camTarget.z, st.s - 7); if (Math.abs(q.u) > 10.4) { const w = worldAt(q.s, Math.sign(q.u) * 10.4); camTarget.x = w.x; camTarget.z = w.z; } } // the eye never goes beyond the lines of light
    if (THEME === 'jazz' && !GIRO && !voloOn) { const c = st.s - CHITARRA.s, k = glideCam * sstep(-105, -62, c) * sstep(52, 12, c); if (k > 0) { camTarget.addScaledVector(cf, -3 * k).add(tv.set(0, 5.6 * k, 0)); lookTarget.addScaledVector(cf, 13 * k).add(tv.set(0, -3.4 * k, 0)); } } // gliding towards the giant guitar the view rises and looks down, to show the whole of it
    if (THEME === 'jazz' && !GIRO && phase === 'race') { const k = tamburiVista(st.s); if (k > 0) { suo = Math.max(suo, k); camTarget.addScaledVector(cf, -2.2 * k).add(tv.set(0, 1.3 * k, 0)); lookTarget.addScaledVector(cf, 7 * k).add(tv.set(0, 0.2 * k, 0)); stiff = lerp(stiff, 5.5, k); const q = tamburiLancio(); if (q > 0) { camTarget.addScaledVector(cf, -2.2 * q).add(tv.set(0, -1.1 * q, 0)); lookTarget.addScaledVector(cf, 8 * q).add(tv.set(0, 0.6 * q, 0)); } } } // on the giant drums it follows calmly, and shows the next one; over the roofs it stays farther back
    if (THEME === 'costa' && !GIRO && phase === 'race' && !st.fly) { const k = lianeVista(st.s); if (k > 0) { suo = Math.max(suo, k); const giu = lianeCade(); camTarget.addScaledVector(cf, 1.5 * k).add(tv.set(0, (-2.0 - 0.10 * giu) * k, 0)); lookTarget.addScaledVector(cf, 5 * k).add(tv.set(0, (2.1 - 0.15 * giu) * k, 0)); stiff = lerp(stiff, 6.5, k); }
      const q = farfalleVista(dt); if (q > 0.01) { suo = Math.max(suo, q); camTarget.addScaledVector(cf, -2.8 * q).add(tv.set(0, -2.5 * q, 0)); lookTarget.addScaledVector(cf, 4 * q).add(tv.set(0, -0.2 * q, 0)); stiff = lerp(stiff, 6, q); } } // from liana to liana the eye is low, and looks up at the next monkey; carried by the butterflies it stays under the kart
    if (THEME === 'capovolta' && !GIRO) { const k = capoVista(); if (k > 0.002) { suo = Math.max(suo, k); camTarget.addScaledVector(cf, -1.6 * k).add(tv.set(0, 1.9 * k, 0)); lookTarget.add(tv.set(0, 2.9 * k, 0)); } camTarget.y += capoSu(st.s); } // where the town folds the eye stays high over the road, so that one sees what is coming, and looks up as far as the horizon stands in the middle of the picture
    camSu = camAlta * (1 - suo); camTarget.addScaledVector(cf, -0.6 * camSu).add(tv.set(0, 1.55 * camSu, 0)); if (villaOn) { const k = vistaPiccola(); if (k < 0.999) for (const v of [camTarget, lookTarget]) v.sub(carW).multiplyScalar(k).add(carW); } /* (a tiny kart is seen from nearer: the house becomes enormous) */ // everywhere else it is higher still: over the heads of the two one sees the lanes, the ears and the boxes that are coming
  } else if (camMode === 1) { loc(-0.3 + Math.sin(T * 0.3) * 0.6, 1.65, 4.4, camTarget); loc(0, 1.35, -0.4, lookTarget); }
  else if (camMode === 2) { loc(-4.2, 1.5, 2 + Math.sin(T * 0.25) * 2, camTarget); loc(2, 1.1, -0.5, lookTarget); stiff = 5; }
  else { loc(6 * Math.cos(T * 0.4), 4.6 + 0.6 * Math.sin(T * 0.9), 2.5 + 5 * Math.sin(T * 0.4), camTarget); loc(0, 1.0, 0, lookTarget); stiff = 3; } // (as one of the cockatiels sees it)
  if (firstCam) { camPos.copy(camTarget); camLook.copy(lookTarget); camV.set(0, 0, 0); lookV.set(0, 0, 0); camDa.copy(camTarget); lookDa.copy(lookTarget); firstCam = false; }
  segue(camPos, camV, camDa, camTarget, molleV(stiff), dt); segue(camLook, lookV, lookDa, lookTarget, molleV(10), dt); camDa.copy(camTarget); lookDa.copy(lookTarget);
  if (phase === 'menu') { vetrina(camera, camPos, camLook, $('start').dataset.screen, meta.garageTab(), { carW, h: st.h, driver, passenger, sidecar, T, dt }); firstCam = true; } else vetrinaVia(camera); // the camera of the menus frames what one is choosing
  const cp = project(camPos.x, camPos.z, st.s); camPos.y = Math.max(camPos.y, (st.tg && st.tg.Y ? roadY(cp.s) + st.tg.Y(cp.s) : heightAt(cp.s, cp.u)) + 0.9, seaDip(cp.s) > 0.02 || seaDip(st.s) > 0.02 ? -99 : 0.8); if (cambOn) cambOcchio(camPos);
  if (Math.abs(camPos.y) < 0.35) camPos.y = camPos.y < 0 ? -0.35 : 0.35; // never cut the camera through the water surface
  if (inTunnel(cp.s, 3)) camPos.y = Math.min(camPos.y, roadY(cp.s) + 7); // stay under the vault
  if (vitaOn) { const k = sottoScena(cp.s); if (k > 0) camPos.y = Math.min(camPos.y, roadY(cp.s) + lerp(7, 3.3, k)); }
  camera.position.copy(camPos); if (st.shake > 0) st.shake -= dt; { const b = sobbalzo(inStairs(st.s, 14) ? 0 : Math.max(0, st.shake || 0), dt); /* on the Roman stairs the view stays still */ camera.position.y += b; camera.lookAt(lookB.copy(camLook).setY(camLook.y + b)); } // a blow: the eye dips once and comes back, it never trembles
  concaCam = lerp(concaCam, phase === 'race' && !st.fly && camMode === 0 ? concaPiega(st.s, st.u) * (st.air ? 0.5 : 1) : 0, 1 - Math.exp(-dt * 4)); if (Math.abs(concaCam) > 0.002) camera.rotateZ(-0.36 * concaCam); // on the curved walls the view leans with the kart
  { const m = phase !== 'menu' && phase !== 'finish' && !(SALA() && gioco.fov) && innerWidth < innerHeight * 0.8 ? st.glide || st.fly || rotta() ? 0.03 : 0.10 + (phase === 'race' || phase === 'count' ? 0.10 * camSu : 0) + (vitaOn ? 0.09 * campoTempo(st.s) : 0) : 0; alzaVista = molla(alzaM, m, phase === 'finish' ? 2.2 : 4, dt); if (alzaVista > 0.001) camera.rotateX(alzaVista); } // on an upright phone the kart sits lower: less asphalt under it, more of the world above
  if (phase !== 'menu') { if (Math.abs(camera.fov - fovM.x) > 0.01) { fovM.x = camera.fov; fovM.v = 0; } camera.fov = molla(fovM, 60 + Math.abs(st.v) * 0.2 + (st.boost > 0 ? 8 + 6 * boostKick : speedT > 0 ? 7 + 5 * boostKick : 0) + 4 * geloN + (THEME === 'capovolta' && !GIRO ? 8 * capoVista() : 0), 6, dt); } incornicia(dt); if (SALA() && gioco.fov) camera.fov = gioco.fov; camera.updateProjectionMatrix();
  posaVista(camera, carW, st.h, (x, z) => { const q = project(x, z, st.s); return Math.max(groundAt(q.s, q.u), roadY(q.s) - 60); }); // the photographer walks round the kart
  { const o = (st.boost > 0 && phase === 'race' ? Math.min(1, st.boost * 1.5) * 0.75 : 0).toFixed(2); if (o !== speedO) { speedO = o; $('speedFx').style.opacity = o; } }
  // ---- world followers ----
  for (const q of [goal, nest]) if (q && q.userData.si) q.visible = phase === 'finish' || Math.hypot(q.position.x - carW.x, q.position.z - carW.z) < 820; // the finish is drawn only when it can be seen
  sky.position.copy(camera.position);
  water.position.set(Math.round(camera.position.x / 50) * 50, 0, Math.round(camera.position.z / 50) * 50);
  floor.position.x = camera.position.x; floor.position.z = camera.position.z;
  { let dp = 0; for (let k = -3; k <= 8; k++) dp = Math.max(dp, seaDip(st.s + k * 60)); floor.position.y = dp > 0 ? -60 : THEME === 'roma' && !GIRO ? pianuraRoma(st.s, floorY) : floorY; }
  // passers-by wave when the car comes close
  for (const [, g] of chunks) { const pl = g.userData.people; if (!pl) continue; for (const pp of pl) { const d = pp.userData.s - st.s, near = d > -25 && d < 70, a = pp.userData.arm;
    a.rotation.z = lerp(a.rotation.z, near ? 2.55 + 0.42 * Math.sin(T * 9 + pp.userData.ph) : 0.06, 1 - Math.exp(-dt * (near ? 10 : 3))); } }
  // Visita Roma: a small name tag floats above each monument as it comes into view, for about a second and a half
  metaFrame(dt);
  if (THEME === 'roma' && phase === 'race') { const T0 = romaLayout(); while (tourI < T0.length && st.s >= T0[tourI].s) { const m = T0[tourI++]; if (st.s - m.s < 60) { tag = { m, t: 0 }; meta.ev('monument'); } } } else if (phase !== 'race') { tourI = 0; tag = null; }
  { const el = $('postcard'); if (tag) { tag.t += dt; _hp.copy(tag.m.anchor).project(camera);
      const vis = _hp.z < 1 && tag.t < 1.9; if (tag.t === dt || !el.dataset.n || el.dataset.n !== tag.m.name) { el.dataset.n = tag.m.name; el.innerHTML = '<b>' + tag.m.name + '</b>'; }
      const hw = el.offsetWidth / 2 + 6; el.style.left = clamp((_hp.x * 0.5 + 0.5) * innerWidth, hw, innerWidth - hw) + 'px'; el.style.top = clamp((-_hp.y * 0.5 + 0.5) * innerHeight, 182, innerHeight * 0.36) + 'px';
      el.style.opacity = vis ? Math.min(1, tag.t / 0.2, (1.9 - tag.t) / 0.3) : 0; if (tag.t > 2) tag = null; } else el.style.opacity = 0; }
  seaCamera(); farHills.position.set(camera.position.x, 0, camera.position.z); farHills.visible = !underwater; planataTick(T, camera.position, [water, floor, farHills]); aereiTick(T, camera.position);
  { const want = phase === 'race' ? (GIRO ? (i => clamp((st.s - TOUR[i][0]) / ((TOUR[i + 1] || [sGoal])[0] - TOUR[i][0]), 0, 1))(tourSeg(st.s)) : clamp(1 - (sGoal - st.s) / goalLen, 0, 1) * (rotta() ? AEREI() ? 0.3 : 0.6 : 0.94)) : phase === 'finish' ? (rotta() ? AEREI() ? 0.32 : 0.64 : 1) : phase === 'menu' ? 0 : dayK;
    dayK = phase === 'menu' ? want : lerp(dayK, want, 1 - Math.exp(-dt * (phase === 'finish' ? 0.5 : 2)));
    if (THEME === 'vita' && !GIRO) { dayK = want; setTourS(phase === 'menu' ? 0 : st.s); const q = lucePasso(st.s); if (q !== luceV) { luceV = q; dayKShown = -1; } } // every age has its light
    if (THEME === 'capovolta' && !GIRO) dayK = phase === 'menu' ? 0 : capoOra(st.s); // morning on this side of the mirror, evening on the other
    if (!underwater && Math.abs(dayK - dayKShown) > 0.003) { applyTimeK(dayK); dayKShown = dayK; } }
  for (const c of clouds) c.position.set(camera.position.x + c.userData.x, c.userData.y, camera.position.z + c.userData.z);
  /* the light comes from where the sun is, whichever way the kart is turned (the place it looks at is a little ahead of the kart, and the light moves along with it), and follows the sun across the sky without steps: the shadows must not slide about while one steers */
  if (phase !== 'race' || soleV.dot(sunDir) < 0.99) soleV.copy(sunDir); else soleV.lerp(sunDir, 1 - Math.exp(-dt * 2.5)).normalize();
  sun.target.position.copy(carW).addScaledVector(fwd, 15); if (THEME === 'capovolta' && !GIRO) sun.target.position.y -= st.hopY; /* (in the leap the light stays on the avenue) */ sun.position.copy(sun.target.position).addScaledVector(soleV, 150); sun.target.updateMatrixWorld();
  if (dolciOn && phase === 'intro' && hanselSole(tv)) { sun.position.copy(tv).addScaledVector(sunDir, 150); sun.target.position.copy(tv); sun.target.updateMatrixWorld(); }
  if (intorno && intorno.visible) intorno.userData.tick(T); waterU.uTime.value = T; waterU.uCam.value.copy(camera.position); swayU.uTime.value = T; timeU.value = T; luccicaT.value = T; luceNido.value = lerp(luceNido.value, phase === 'finish' ? LUCE_NIDO[THEME] || 0.5 : inStazione(st.s, 40) ? 0.42 : inLucc(st.s, -10) ? 0.52 : inMulino(st.s, -4) ? 0.22 : inCastello(st.s, 90) ? 0.24 : 0.03, 1 - Math.exp(-dt * 1.5)); aheadTick(camera.position, st.s, dayK, innerHeight * renderer.getPixelRatio()); waterU.uPk.value.x = peakAt.x; waterU.uPk.value.y = peakAt.z; /* the volcano mirrored in the sea */ flyFx(dt); trailTick(); airTick(camera.position, innerHeight * renderer.getPixelRatio()); carU.value.set(st.s, st.u, st.air ? 0 : 1);
  if (eng && soundOn) { const f = 40 + Math.abs(st.v) * 2.6 + (st.boost > 0 ? 25 : 0) + (phase === 'count' && holdingStart() ? 55 + 15 * Math.sin(T * 30) : 0); eng.o1.frequency.value = f; eng.o2.frequency.value = f * 0.5; eng.lp.frequency.value = 300 + Math.abs(st.v) * 20; // the tyres are heard: a thin whine while they still hold, then a lower hiss that follows the angle
    const terra = !st.air && !st.glide && st.hopY < 0.3; eng.sg.gain.value = lerp(eng.sg.gain.value, terra && st.drift && !nuoto ? 0.035 + 0.02 * st.presa + 0.02 * Math.min(1, st.wigK || 0) : nuoto ? 0.05 * clamp(st.v / 30, 0, 1) : 0, 1 - Math.exp(-dt * 10));
    eng.bp.frequency.value = lerp(eng.bp.frequency.value, nuoto ? 700 + 500 * Math.abs(st.slip) + st.v * 12 : 1500 + 900 * Math.abs(st.slip) + 1000 * (1 - st.presa), 1 - Math.exp(-dt * 10)); }
  rumoriCura(dt, { st, vola: SALA() && gioco.vola, suolo: SALA() && gioco.suolo, zattera: THEME === 'vulcano' && !GIRO && fiumeSu() > 0, fase: SALA() ? 'race' : phase, nuoto: nuoto > 0.5, sotto: underwater, bots, cam: camera, arrivoT: finishT, folle: phase === 'count' && holdingStart() ? 1 + 0.25 * Math.sin(T * 24) : 0 });
  if (eng?.eg && soundOn) { if (sonoro('motore_basso')) eng.eg.gain.value = 0; if (sonoro('corsa')) eng.ng.gain.value = eng.lg.gain.value = 0; if (sonoro('gomme')) eng.sg.gain.value = 0; } // the old tones only fill in until our sounds have arrived
  hudT($('spd').firstChild, 'nodeValue', kmh(st.v));
  if (sGoal) {
    const left = Math.max(0, (rotta() ? rotta().nido : sGoal) - st.s), k = clamp(1 - left / goalLen, 0, 1);
    hudT($('km'), 'textContent', left > 3 ? (left / 1000).toFixed(1).replace('.', ',') + ' km al nido' : 'Arrivato!');
    const kp = (k * 100).toFixed(1) + '%'; hudT($('fill').style, 'width', kp); hudT($('pcar').style, 'left', kp);
    if (THEME === 'arena') { hudT($('time'), 'textContent', arena.orologio()); $('time').classList.toggle('poco', arena.poco()); } else hudT($('time'), 'textContent', fmt(raceT)); drawMap(dt); if (rotta()) hudT($('mmap').style, 'opacity', phase === 'finish' ? '0' : '1');
    { const gira = rolling(), emp = slots.every(x => !x) && !gira && frenzyT <= 0; if (emp !== slotsEmpty) { slotsEmpty = emp; $('slots').classList.toggle('empty', emp); } $('slots').classList.toggle('rolling', gira || frenzyT > 0); }
  }
  pappagalliTick(dt, st.s, st.v || 0, THEME === 'costa' && phase !== 'menu'); saliciTick(dt, st.s, THEME === 'costa' && phase !== 'menu');
  { const q = THEME === 'roma' && !GIRO; if (q && !pastaOn && pastaPronta()) pastaOn = pastaPosa(scene); else if (!q && pastaOn) { pastaVia(scene); pastaOn = false; car.scale.setScalar(1); } pastaTick(dt, T, st, bots, q && phase !== 'menu', phase === 'race', sunDir, sun, PASTA); }
  romaCura();
  giriCura();
  neraCura();
  sabbiaCura(dt);
  vermeCura();
  cambCura(dt);
  cellaCura();
  if (THEME === 'vulcano' && !GIRO) fiumePosa(dt, T, st, bots);
  if (THEME === 'neve' && !GIRO) disgeloPosa(dt, T, st);
  colateTick(dt, T, st, bots, THEME === 'vulcano' || GIRO, phase !== 'menu', phase === 'race', COLATE);
  basaltoTick(dt, st, (THEME === 'vulcano' || GIRO) && phase !== 'menu', phase === 'race', LAVA);
  neraTick(dt, st, THEME === 'vulcano' && !GIRO && phase !== 'menu' && !gioco);
  cinemaCura(dt);
  libroCura(dt);
  dolciCura(dt);
  capoCura(dt);
  villaCura(dt);
  arenaCura(dt);
  villaSalti(dt, T, st, bots, car, glider, villaOn && phase !== 'menu', phase === 'race', CASA);
  indagineTick(dt, T, st, car, villaOn && phase !== 'menu', phase === 'race', CASA);
  storiaTick(dt, T, st, bots, villaOn && phase !== 'menu', phase === 'race', CASA);
  if (scuolaAccesa) scuolaTick(dt / ritmo, phase === 'race' && frenzyT <= 0 && !rotta() ? { t: raceT, st, tp, livello: st.drift ? driftLevel(st.charge) : 0, oggetto: roll <= 0 && pronto() >= 0, naso: keys.ArrowUp || keys.ArrowDown } : null, () => { beep(660, 662, 0.12, 0.045, 'triangle'); setTimeout(() => beep(990, 992, 0.2, 0.045, 'triangle'), 110); });
  neveCura(dt);
  calonaTick(dt, T, st, bots, THEME === 'citta' && !GIRO && phase !== 'menu', phase === 'race', CALONA);
  mulinoTick(dt, T, st, bots, camera, THEME === 'faro' && !GIRO && !VOLO() && phase !== 'menu', phase === 'race', MULINO);
  luccioleTick(dt, T, st, bots, camera, THEME === 'isola' && !GIRO && !VOLO() && phase !== 'menu', phase === 'race', GROTTA_BLU, innerHeight * renderer.getPixelRatio());
  dominoTick(dt, T, st, THEME === 'faro' && !GIRO && !VOLO() && phase !== 'menu', phase === 'race', MEGALITI);
  stazioneTick(dt, T, st, bots, THEME === 'citta' && !GIRO && !VOLO() && phase !== 'menu', phase === 'race', STAZIONE);
  castelloTick(dt, T, st, bots, THEME === 'isola' && !GIRO && !VOLO() && phase !== 'menu', phase === 'race', CASTELLO);
  bottigliaTick(dt, T, st, bots, THEME === 'isola' && !GIRO && !VOLO() && phase !== 'menu', phase === 'race', STAPPO, innerHeight * renderer.getPixelRatio());
  ponteTick(dt, T, st, bots, THEME === 'citta' && !GIRO && !VOLO() && phase !== 'menu', phase === 'race', PONTILE);
  semaforiTick(dt, T, st, THEME === 'citta' && !GIRO && !VOLO() && phase !== 'menu', phase === 'race', SEMAFORO);
  bisarcaTick(st, (THEME === 'citta' || GIRO) && phase !== 'menu', BISARCA); droniTick(dt); spettacoloTick(dt, T, st, THEME === 'citta' && !GIRO && phase !== 'menu', SPETTACOLO, innerHeight * renderer.getPixelRatio()); fuochiTick(dt, st, THEME === 'citta' && !GIRO ? phase : '', 3 - countT, innerHeight * renderer.getPixelRatio(), FUOCHI); balziTick(dt, T); granchioTick(dt, T, st, bots, eggs, THEME === 'isola' && !GIRO && phase !== 'menu', phase === 'race', st.boost > 0 || speedT > 0 || ibiscoT > 0 || invincibile(), COCCHI); fascioTick(dt, T, scene, st, car, THEME === 'faro' && !GIRO && phase !== 'menu', phase === 'race', LANTERNA); aquiloniTick(dt, T, st, car, bots, THEME === 'faro' && !GIRO && phase !== 'menu', phase === 'race', VELE, sunDir, innerHeight * renderer.getPixelRatio());
  lianeTick(dt, T, st, car, bots, THEME === 'costa' && !GIRO && phase !== 'menu', phase === 'race', LIANE, camera.position);
  pergolaTick(dt, T, st, { car, body, sidecar, bots }, THEME === 'costa' && !GIRO && phase !== 'menu', phase === 'race', CINQUE, camera.position);
  trenoTick(dt, T, st, THEME === 'faro' && !GIRO && phase !== 'menu', phase === 'race', TRENO); acquarioTick(dt, T, st, bots, camera, THEME === 'citta' && !GIRO && phase !== 'menu', phase === 'race', ACQUA, innerHeight * renderer.getPixelRatio()); trafficoTick(dt, T, st, THEME === 'citta' && !GIRO && phase !== 'menu', phase === 'race', oroT > 0, TRAFFICO); ruotaTick(dt, T, st, car, bots, THEME === 'citta' && !GIRO && phase !== 'menu', phase === 'race', BOLLA); funeTick(dt, T, st, car, bots, THEME === 'faro' && !GIRO && phase !== 'menu', phase === 'race', TELE, innerHeight * renderer.getPixelRatio()); greggeTick(dt, T, st, bots, THEME === 'faro' || GIRO ? phase !== 'menu' : null, phase === 'race', GREGGE);
  lanaTick(dt, T, st, bots, THEME === 'faro' && !GIRO, phase === 'race', LANA);
  soffioniTick(dt, T, st, car, THEME === 'faro' && !GIRO && !VOLO() && phase !== 'menu', phase === 'race', SOFFI);
  postaTick(dt, T, st, GIRO && !VOLO() && phase !== 'menu' && !gioco, phase === 'race', POSTA);
  giroTick(dt, T, st, bots, GIRO && !VOLO() && phase !== 'menu' && !gioco, phase === 'race', LETTERA);
  borgoCura();
  ghirlandeTick(dt, T, st, bots, car, THEME === 'costa' && !GIRO && !VOLO() && phase !== 'menu' && !gioco, phase === 'race', GHIRL);
  fenicotteriTick(dt, T, st, THEME === 'costa' && !GIRO && !VOLO() && phase !== 'menu' && !gioco, phase === 'race', FENI);
  farfalleTick(dt, T, st, car, bots, THEME === 'costa' && !GIRO && !VOLO() && phase !== 'menu' && !gioco, phase === 'race', FARFA);
  moloTick(dt, T, st, THEME === 'isola' && !GIRO && !VOLO(), MOLO_S, bots, waterU); bacioTick();
  guardiTick(dt, T, st, car, bots, THEME === 'isola' && !GIRO && !VOLO(), phase === 'race', GUARDIA_S);
  baleneTick(dt, T, st, THEME === 'faro' && !GIRO && phase !== 'menu', BALENA); camaleonteTick(dt, T, st, car, bots, THEME === 'costa' && !GIRO && phase !== 'menu', phase === 'race', LINGUA); pavoneTick(dt, T, st, bots, THEME === 'costa' && !GIRO && phase !== 'menu', phase === 'race', luceNubi.uS.value, PAVONE); mongolfiereTick(dt, T, st, THEME === 'costa' && phase !== 'menu', sunDir, PALLONI); delfiniTick(dt, T, st, THEME === 'costa' && !GIRO && phase !== 'menu', DELFINI); ninfeeTick(THEME === 'costa' && phase !== 'menu', sunDir, waterU.uZn.value, waterU.uHz.value); giunglaTick(dt, T, st, THEME === 'isola' && phase !== 'menu', waterU, GIUNGLA); ondeTick(dt, T, st, (THEME === 'isola' || GIRO) && phase !== 'menu', waterU, ONDA); geyserTick(dt, T, st, THEME === 'isola' && !GIRO && phase !== 'menu', bots, GEYSER); if (THEME === 'isola' || THEME === 'faro' || THEME === 'costa') { luceNubi.uS.value.copy(sun.color).multiplyScalar(1 / Math.max(sun.color.r, sun.color.g, sun.color.b)); luceNubi.uO.value.copy(hemi.color).lerp(luceNubi.uS.value, 0.25).multiplyScalar(0.62); } cuoreCura(dt); lavaTick(dt); parataCura(dt); stelleCura(dt); mongoCura(dt); vitaCura(dt); nuoto = acquaTick(dt, carW, st, bots, innerHeight * renderer.getPixelRatio()); { const e = camera.matrixWorld.elements, n = Math.hypot(e[8], e[10]) || 1; depthTick(camera.position.x, camera.position.z, -e[8] / n, -e[10] / n); }
  lavaggioTick(dt, T, st, bots, car, phase === 'race', THEME === 'citta' && !GIRO && phase !== 'menu', LAVATA); ceraTick(dt);
  passiTick(dt, T, st, phase === 'race' && THEME === 'jazz' && !GIRO, PASSI); // the steps of light under the dancers of the Jazz course
  if (gioco) giocoTick(gioco, dt, GIO);
  if (conosciuti) novita(Math.floor(st.s / 160)); // what was born in this very frame waits too
  luceTick(dt); if (phase === 'race' || phase === 'count' || phase === 'intro' || phase === 'gioco') vistaTick(scene, camera, vistaSalta, phase === 'race' ? 1.2 : 3);
  semiCura();
  ripassoCura();
  riflessiTick(); apertoTick(dt, T, phase === 'race'); if (phase !== 'menu' || semiVivi()) occhiata(camera, phase === 'race' || phase === 'menu' ? 0 : 2, 6, 16000);
  veloTick(phase !== 'menu' && !window.__ts);
  compagnieTick(chunks, Math.floor(st.s / 160)); // (compagnie.js: the same things of different stretches are drawn together)
  const disegna = () => { renderer.render(scene, camera); gocceDisegna(renderer, T); }; disegna(); scattiDopo(disegna); direttaDopo(renderer, camera, car, hemi); if (!acceso && (performance.now() > 14000 || driver.model && passenger.model)) { acceso = true; misura.menu = performance.now() / 1000; $('start').classList.add('pronto'); $('toModes').disabled = false; $('toModes').textContent = 'Gioca'; $('toModes').classList.remove('arriva'); Promise.race([Promise.all(chiamate('menu')), new Promise(ok => setTimeout(ok, 3000))]).then(chiediPista, chiediPista); }
}
let acceso = false; let concaCam = 0; let nubeCam = 0; let nuoto = 0; // the player is driving through the water
addEventListener('resize', () => { camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); renderer.setSize(innerWidth, innerHeight); rimetti(); });
requestAnimationFrame(frame); ripiglia();
window.__game = { smeraldo: verdeStato, mare: cambStato, fiume: fiumeStato, disgelo: disgeloStato, verme: vermeStato, ghirlande: ghirlandeStato, posta: postaStato, POSTE, colpisci: () => colpito('Colpiti!', 1.3, 0.4, null), gol: golStato, lavaggio: () => ({ ...lavaggioStato(), cera }), passi: passiStato, velo: veloStato, compagnie: compagnieConta, compagnieAccese, extras, rivali: rivaliStato, pos: () => posNow, trucco: doTrick, doni: doniStato, semi: semiStato, ripasso: () => ({ ora: ripasso?.k, fatte: [...ripassate.keys()], coda: svela.length, mappa: ripassate }), ripassoTick,  golds: () => golds, mano, linea, vista: vistaConta, rumori: rumoriStato, suoni: () => ({ AC, eng }), scorta: async () => { faiScorta(); tuttoNoto(); riflessiPronti(); renderer.compileAsync(gocceScena(), camera).catch(() => {}); await rivaliPronti(); provaTutto(); await occhiate(camera, 9000); return occhiateQuante(); }, gioco: () => gioco, arena: () => arena.stato(), lana: lanaStato, soffioni: soffioniStato, fenicotteri: fenicotteriStato, farfalle: farfalleStato, liane: lianeStato, stelle: stellineProva, dai: (...ids) => { slots = [0, 1, 2].map(i => ids[i] ? oggetto(ids[i]) : null); renderSlots(); }, usa: useItem, gira: startRoll, frenesia: id => { slots = [oggetto(id), oggetto(id), oggetto(id)]; startFrenzy(); }, stato: () => ({ slots: slots.map(x => x && x.id), roll, quasi, frenzyT, speedT, oroT, eggs, semi, bots, posNow }), renderer, camera, tp, info: () => ({ calls: renderer.info.render.calls, tris: renderer.info.render.triangles, geo: renderer.info.memory.geometries, tex: renderer.info.memory.textures, prog: renderer.info.programs.length }), scene, THREE, groundAt, worldAt, roadY, car, chunksMap: chunks, updateChunks: () => updateChunks(true), sky: () => vortices.map(v => [v.s, v.u, v.top]), rotta, terra: quota, volRes: () => volRes, tour: () => romaLayout(), rv, bots, throwEggAt: b => throwEggAt(b), setIbisco: x => { ibiscoT = x; }, bench: () => { const t0 = performance.now(); for (let c = 40; c < 48; c++) buildChunk(c, extras); return ((performance.now() - t0) / 8).toFixed(1); }, give: id => { slots = [ITEMS.find(x => x.id === id), null, null]; renderSlots(); }, step: d => { if (phase === 'count') updateCount(d); else updateRocket(d); }, countT: () => countT, chunks, audio: () => ({ ac: AC && AC.state, song: music && music.name }), bump: d => { if (phase === 'finish') finishT += d; }, finT: () => finishT, st, keys, tp, useItem, startRoll, startFrenzy: () => { rollRes = [ITEMS[0], ITEMS[0], ITEMS[0]]; startFrenzy(); }, finishNow: () => finish(), arrivo: n => { st.s = sGoal - 2; st.seeds = Math.ceil(expMillet * [0.02, 0.27, 0.52, 0.77, 1.02][n - 1]); }, fin: () => fin, nido: () => nest, tele: s => { st.dSave = null; st.s = s; st.glide = false; st.air = false; st.crest = false; st.hopY = 0; st.hopV = 0; st.vrPrev = undefined; firstCam = true; updateChunks(true); }, rvSet: o => Object.assign(rv, o), setTs: x => { window.__ts = x; }, frenzy: () => frenzyT, slots: () => slots, sGoal: () => sGoal, setGoal: s => { goalSec = s; }, setCam: m => { camMode = m; }, start: () => $('go').click(), phase: () => phase, track: t => switchTrack(t), introT: () => introT, skip: () => { introT = Math.max(introT, 8.1); }, touches, turn: () => { turnTimer = 0; }, driver, passenger };
