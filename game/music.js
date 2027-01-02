// Summer pop instrumentals, composed on the fly with Web Audio (no samples, no vocals).
// Each song: tempo, key, a 4-chord loop, drum groove, plucky offbeat chords, bass and a steel-pan / marimba lead.
// Melodies come from a seeded generator, so every song keeps its own hooks and repeats them like a real track (A A B A).

const SONGS = {
  intro: { bpm: 100, root: 55, prog: [[0, 4, 7, 11], [5, 9, 12, 16], [2, 5, 9, 12], [7, 11, 14, 17]], seed: 31, lead: 'marimba', groove: 'chill', swing: 0.14 },
  menu: { bpm: 98, root: 53, prog: [[0, 4, 7, 11], [9, 12, 16, 19], [2, 5, 9, 12], [7, 11, 14, 17]], seed: 7, lead: 'pan', groove: 'chill', swing: 0.12 },
  race1: { bpm: 116, root: 53, prog: [[0, 4, 7], [7, 11, 14], [9, 12, 16], [5, 9, 12]], seed: 21, lead: 'pan', groove: 'house', swing: 0.04 },
  race2: { bpm: 122, root: 57, prog: [[0, 3, 7], [-4, 0, 3], [3, 7, 10], [-2, 2, 5]], seed: 42, lead: 'marimba', groove: 'reggaeton', swing: 0 },
  race3: { bpm: 110, root: 50, prog: [[0, 4, 7], [5, 9, 12], [2, 5, 9], [7, 11, 14]], seed: 99, lead: 'whistle', groove: 'house', swing: 0.08 },
  joy: { bpm: 126, root: 55, prog: [[0, 4, 7], [5, 9, 12], [7, 11, 14], [0, 4, 7]], seed: 5, lead: 'pan', groove: 'house', swing: 0 },
  // themed race songs, chosen by the looks in the car (original melodies in the style of a genre)
  // spy jazz: swing ride, walking upright bass, muted brass stabs, vibraphone / trumpet on a minor blues scale
  spy1: { bpm: 152, root: 50, prog: [[0, 3, 7, 9], [5, 8, 12, 15], [8, 12, 15, 18], [7, 11, 14, 17]], seed: 13, lead: 'vibes', groove: 'swing', swing: 0, swing8: 0.62, scale: [0, 3, 5, 6, 7, 10] },
  spy2: { bpm: 132, root: 49, prog: [[0, 3, 7], [0, 3, 7], [5, 8, 12], [7, 11, 14]], seed: 83, lead: 'twang', groove: 'surf', swing: 0, scale: [0, 2, 3, 5, 7, 8, 11], passi: true },
  spy3: { bpm: 144, root: 48, prog: [[0, 3, 7, 10], [0, 3, 7, 10], [5, 8, 12, 15], [6, 10, 13, 16]], seed: 58, lead: 'trumpet', groove: 'swing', swing: 0, swing8: 0.6, scale: [0, 3, 5, 6, 7, 10] },
  pirate: { bpm: 132, root: 50, prog: [[0, 3, 7], [-2, 2, 5], [-4, 0, 3], [-5, -1, 2]], seed: 64, lead: 'accordion', groove: 'polka', swing: 0, scale: [0, 2, 3, 5, 7, 8, 10] },
  magic: { bpm: 108, root: 57, prog: [[0, 4, 7, 11], [-3, 0, 4, 7], [5, 9, 12, 16], [7, 11, 14, 17]], seed: 88, lead: 'celesta', groove: 'house', swing: 0.06 },
  kimono: { bpm: 112, root: 52, prog: [[0, 3, 7], [1, 5, 8], [-2, 2, 5], [0, 3, 7]], seed: 36, lead: 'koto', groove: 'house', swing: 0, scale: [0, 1, 5, 7, 8] },
  tango: { bpm: 118, root: 50, prog: [[0, 3, 7], [0, 3, 7], [-5, -1, 2], [-5, -1, 2]], seed: 19, lead: 'accordion', groove: 'tango', swing: 0, scale: [0, 2, 3, 5, 7, 8, 11] },
  space: { bpm: 120, root: 52, prog: [[0, 4, 7, 11], [-3, 0, 4, 7], [-7, -3, 0, 4], [-5, -1, 2, 5]], seed: 44, lead: 'synth', groove: 'house', swing: 0 },
  hero: { bpm: 128, root: 50, prog: [[0, 4, 7], [-2, 2, 5], [-4, 0, 3], [-2, 2, 5]], seed: 71, lead: 'brass', groove: 'march', swing: 0 },
  mystic: { bpm: 100, root: 52, prog: [[0, 3, 7], [-4, 0, 3], [-7, -3, 0], [-1, 2, 5]], seed: 23, lead: 'celesta', groove: 'chill', swing: 0.08, scale: [0, 2, 3, 5, 7, 8, 11] },
  celtic: { bpm: 134, root: 55, prog: [[0, 4, 7], [-2, 2, 5], [0, 4, 7], [5, 9, 12]], seed: 52, lead: 'whistle', groove: 'polka', swing: 0, scale: [0, 2, 4, 5, 7, 9, 10] },
  cute: { bpm: 126, root: 60, prog: [[0, 4, 7], [9, 12, 16], [5, 9, 12], [7, 11, 14]], seed: 11, lead: 'marimba', groove: 'house', swing: 0.1 },
  funky: { bpm: 112, root: 52, prog: [[0, 3, 7, 10], [0, 3, 7, 10], [5, 9, 12, 15], [3, 7, 10, 14]], seed: 66, lead: 'twang', groove: 'reggaeton', swing: 0.06 },
  fiesta: { bpm: 124, root: 55, prog: [[0, 4, 7, 9], [5, 9, 12], [2, 5, 9], [7, 11, 14]], seed: 91, lead: 'marimba', groove: 'reggaeton', swing: 0.04 },
  lounge: { bpm: 116, root: 53, prog: [[2, 5, 9, 12], [7, 11, 14, 17], [0, 4, 7, 11], [9, 12, 16, 19]], seed: 39, lead: 'vibes', groove: 'chill', swing: 0.1 },
  // the Jazz course: a big band in a major key, a hot trumpet, a small cellar combo (all original)
  jazz1: { bpm: 152, root: 53, prog: [[2, 5, 9, 12], [7, 11, 14, 17], [0, 4, 7, 11], [9, 12, 16, 19]], seed: 127, lead: 'trumpet', groove: 'swing', swing: 0, swing8: 0.62, scale: [0, 2, 3, 4, 7, 9] },
  jazz2: { bpm: 152, root: 58, prog: [[0, 4, 7, 10], [5, 9, 12, 15], [0, 4, 7, 10], [7, 11, 14, 17]], seed: 203, lead: 'vibes', groove: 'swing', swing: 0, swing8: 0.62, scale: [0, 3, 4, 5, 7, 9, 10] },
  // the course with the aeroplanes: the cheerful bands of the fifties and sixties, twanging guitars and a small swing combo (all original)
  cine1: { bpm: 146, root: 52, prog: [[0, 4, 7], [9, 12, 16], [5, 9, 12], [7, 11, 14]], seed: 508, lead: 'twang', groove: 'surf', swing: 0, scale: [0, 2, 4, 5, 7, 9] },
  cine2: { bpm: 158, root: 53, prog: [[0, 4, 7, 9], [9, 12, 16, 19], [2, 5, 9, 12], [7, 11, 14, 17]], seed: 617, lead: 'vibes', groove: 'swing', swing: 0, swing8: 0.62, scale: [0, 2, 4, 5, 7, 9] },
  // the Origini course: a curious, ticking tune for the history of life, and a brighter one for the second half (original)
  vita1: { bpm: 124, root: 50, prog: [[0, 7, 10, 14], [-2, 5, 9, 12], [-5, 2, 7, 10], [3, 7, 10, 14]], seed: 311, lead: 'marimba', groove: 'house', swing: 0, scale: [0, 2, 3, 5, 7, 9, 10] },
  vita2: { bpm: 124, root: 55, prog: [[0, 4, 7, 11], [9, 12, 16, 19], [5, 9, 12, 16], [7, 11, 14, 17]], seed: 409, lead: 'celesta', groove: 'house', swing: 0, scale: [0, 2, 4, 6, 7, 9, 11] },
  libro1: { bpm: 118, root: 60, prog: [[0, 4, 7, 11], [9, 12, 16, 19], [2, 5, 9, 12], [7, 11, 14, 17]], seed: 1212, lead: 'celesta', groove: 'house', swing: 0.10, scale: [0, 2, 4, 5, 7, 9, 11] },
  libro2: { bpm: 118, root: 65, prog: [[0, 4, 7, 11], [4, 7, 11, 14], [5, 9, 12, 16], [7, 11, 14, 17]], seed: 733, lead: 'marimba', groove: 'chill', swing: 0.10, scale: [0, 2, 4, 5, 7, 9, 11] },
  sad: { bpm: 72, root: 50, prog: [[0, 3, 7], [-4, 0, 3], [-7, -3, 0], [-5, -1, 2]], seed: 3, lead: 'marimba', groove: 'none', swing: 0 },
};
const RACE = ['race1', 'race2', 'race3'], THEMES = { spy: ['spy1', 'spy2', 'spy3'], pirate: ['pirate'], magic: ['magic'], kimono: ['kimono'], tango: ['tango'], space: ['space'], hero: ['hero'], mystic: ['mystic'], celtic: ['celtic'], cute: ['cute'], funky: ['funky'], lounge: ['lounge', 'spy1'], jazz: ['jazz1', 'jazz2'], cine: ['cine1', 'cine2'], vita: ['vita1', 'vita2'], libro: ['libro1', 'libro2'], dolci: ['libro2', 'libro1'] };
const PENTA_MAJ = [0, 2, 4, 7, 9], PENTA_MIN = [0, 3, 5, 7, 10];
const mtof = m => 440 * Math.pow(2, (m - 69) / 12);

function rng(seed) { let s = seed * 9301 + 49297; return () => ((s = (s * 16807) % 2147483647) / 2147483647); }

function makeMelody(song) {
  const r = rng(song.seed), minor = song.prog[0][1] === 3, scale = song.scale || (minor ? PENTA_MIN : PENTA_MAJ), L = scale.length;
  const rhythms = [
    [1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0], [1, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0],
    [0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0], [1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0],
    [1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 0]];
  const phrase = () => {
    const bars = []; let deg = 4 + (r() * 3 | 0);
    for (let b = 0; b < 4; b++) {
      const rh = rhythms[r() * rhythms.length | 0], bar = new Array(16).fill(null), ch = song.prog[b];
      for (let i = 0; i < 16; i++) if (rh[i]) {
        deg += [-2, -1, -1, 1, 1, 2, 0][r() * 7 | 0]; deg = Math.max(2, Math.min(2 * L, deg));
        let n = scale[((deg % L) + L) % L] + 12 * Math.floor(deg / L);
        if (i % 4 === 0) { const ct = ch.map(c => ((c % 12) + 12) % 12); let best = n, bd = 99; for (let o = -1; o <= 1; o++) for (const c of ct) { const m = c + 12 * (Math.floor(n / 12) + o); if (Math.abs(m - n) < bd) { bd = Math.abs(m - n); best = m; } } n = best; }
        bar[i] = { n, len: rh[i + 1] || rh[i + 2] ? 1 : 3 };
      }
      if (b === 3) bar[14] = { n: song.prog[0][0] + 12, len: 2 };
      bars.push(bar);
    }
    return bars;
  };
  const A = phrase(), B = phrase();
  return [...A, ...A, ...B, ...A];
}

// the pieces recorded by our own band. l = length of the loop in seconds, v = volume. The file is asked for again when the network fails; until it arrives a small combo plays (suona, below)
const aspetta = ms => new Promise(k => setTimeout(k, ms));
async function scarica(url, prove) { for (let i = 0; ; i++) { try { const r = await fetch(new URL(url, import.meta.url)); if (!r.ok) throw new Error(r.status); return await r.arrayBuffer(); } catch (e) { if (i >= prove) throw e; await aspetta(500 * (i + 1)); } } }
const DISCHI = { jazz: { l: 101.0526304, bpm: 152, v: 0.86, dati: () => scarica('./suoni/jazz.mp3', 2) },
  // «Il rinfresco del Conte» (art/suoni/villa_musica.py) and «Il forno che ride» (art/suoni/dolci_musica.py); al: what is played when the disc does not arrive
  villa: { l: 96, bpm: 120, v: 0.84, al: 'spy3', dati: () => scarica('./suoni/villa.mp3', 2) }, dolci: { l: 83.4782609, bpm: 138, v: 0.84, al: 'libro2', dati: () => scarica('./suoni/dolci.mp3', 2) },
  arena: { l: 87.2727273, bpm: 132, v: 0.84, al: 'space', dati: () => scarica('./suoni/arena.mp3', 2) } }; // «Neon e gusci» (art/suoni/arena_musica.py)
// every course its own piece, all written and recorded by us (art/suoni/<name>_musica.py): [file, beats, bpm, what is played when the disc does not arrive, volume]
for (const [k, [f, b, bpm, al, v = 0.84]] of Object.entries({ costa: ['costa', 192, 126, 'fiesta'], citta: ['citta_notte', 192, 120, 'space'], roma: ['roma', 192, 126, 'race1'], isola: ['isola', 160, 116, 'funky'], faro: ['faro', 160, 114, 'celtic'], neve: ['neve', 192, 130, 'magic'],
  vulcano: ['vulcano', 192, 138, 'hero'], deserto: ['deserto', 160, 116, 'mystic'], vita: ['vita', 192, 124, 'vita1'], libro: ['libro', 240, 178, 'libro1'], giro: ['giro', 192, 132, 'race3'], nidi: ['nidi', 128, 124, 'race3'], capovolta: ['capovolta', 160, 128, 'libro1'], spia: ['spia', 224, 148, 'spy1'], tema: ['tema', 96, 96, 'menu', 0.8] })) DISCHI[k] = { l: b * 60 / bpm, bpm, v, al, dati: () => scarica('./suoni/' + f + '.mp3', 2) };
const INCISI = { menu: 'tema', intro: 'tema', joy: 'tema' }; // the tune of the game («Pul-li!») is heard in the menus, while the course is presented and under the result
// opened at 32 kHz it takes a third less memory (26 MB instead of 39) and on a phone nothing is lost
const leggero = matchMedia?.('(pointer: coarse)').matches;
import { accordoDi } from './strumenti.js';
const SPECCHIO = '047 047 047 047 9047 9047 9047 9047 5904 5904 9047 9047 2590 2590 7b25 7b25 047 047 047 047 2590 2590 7b25 7b25 47b2 47b2 9047 9047 2590 7b25 047 b369 48b 48b 48b 48b 148b 148b 148b 148b 9148 9148 148b 148b 6914 6914 b369 b369 48b 48b 48b 48b 6914 6914 b369 b369 8b36 8b36 148b 148b 6914 b369 48b 37a1 803 803 803 803 5803 5803 5803 5803 1580 1580 5803 5803 a158 a158 37a1 37a1 803 803 803 803 a158 a158 37a1 37a1 037a 037a 5803 5803 a158 37a1 803 7b25 047 047 9047 9047 47b2 47b2 47b2 47b2 7b25 7b25 47b2 47b2 5904 5904 2590 2590 047 047 5904 5904 7b25 7b25 2590 2590 9047 9047 47b2 47b2 7b25 2590 047 7b25 047 047 047 047 9047 9047 47b2 47b2 5904 5904 9047 9047 2590 2590 702 702 047 047 5904 5904 2590 2590 702 702 47b2 47b2 9047 9047 2590 702 047 7b25'.split(' '); // the harmony of «Il viale allo specchio», half a bar at a time (art/suoni/capovolta_musica.py writes it): the bells of the course are in tune with it
export function createMusic(AC, out) {
  const bus = AC.createGain(); bus.gain.value = 0.0; bus.connect(out);
  const comp = AC.createDynamicsCompressor(); comp.threshold.value = -16; comp.ratio.value = 4; comp.connect(bus);
  // a little room so it sounds like music, not beeps
  const rev = AC.createConvolver(); const len = AC.sampleRate * 1.6, ir = AC.createBuffer(2, len, AC.sampleRate);
  for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 3); }
  rev.buffer = ir; const revG = AC.createGain(); revG.gain.value = 0.22; rev.connect(revG); revG.connect(comp);
  const dry = AC.createGain(); dry.connect(comp);
  const send = AC.createGain(); send.gain.value = 1; send.connect(rev);
  const noise = AC.createBuffer(1, AC.sampleRate, AC.sampleRate); { const d = noise.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; }

  const env = (g, t, a, peak, d) => { g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(peak, t + a); g.gain.exponentialRampToValueAtTime(0.0001, t + a + d); };
  const voice = (type, f, t, dur, vol, dest = dry, det = 0) => { const o = AC.createOscillator(), g = AC.createGain(); o.type = type; o.frequency.value = f; o.detune.value = det; env(g, t, 0.005, vol, dur); o.connect(g); g.connect(dest); o.start(t); o.stop(t + dur + 0.05); return o; };
  const kick = (t, v = 1) => { const o = AC.createOscillator(), g = AC.createGain(); o.frequency.setValueAtTime(150, t); o.frequency.exponentialRampToValueAtTime(42, t + 0.12); env(g, t, 0.002, 0.9 * v, 0.28); o.connect(g); g.connect(dry); o.start(t); o.stop(t + 0.35); };
  const nz = (t, dur, vol, type, f, q = 1, rv = false) => { const s = AC.createBufferSource(), fl = AC.createBiquadFilter(), g = AC.createGain(); s.buffer = noise; fl.type = type; fl.frequency.value = f; fl.Q.value = q; env(g, t, 0.002, vol, dur); s.connect(fl); fl.connect(g); g.connect(dry); if (rv) g.connect(send); s.start(t, Math.random() * 0.5); s.stop(t + dur + 0.05); };
  const clap = t => { nz(t, 0.16, 0.35, 'bandpass', 1400, 0.8, true); nz(t + 0.012, 0.12, 0.25, 'bandpass', 1100, 1, true); };
  const hat = (t, open) => nz(t, open ? 0.18 : 0.04, open ? 0.12 : 0.09, 'highpass', 8000);
  const shaker = t => nz(t, 0.05, 0.05, 'bandpass', 6000, 2);
  const bass = (f, t, dur) => { const o = AC.createOscillator(), o2 = AC.createOscillator(), fl = AC.createBiquadFilter(), g = AC.createGain(); o.type = 'sawtooth'; o2.type = 'sine'; o.frequency.value = f; o2.frequency.value = f; fl.type = 'lowpass'; fl.Q.value = 6; fl.frequency.setValueAtTime(900, t); fl.frequency.exponentialRampToValueAtTime(160, t + dur); env(g, t, 0.006, 0.32, dur); o.connect(fl); o2.connect(fl); fl.connect(g); g.connect(dry); o.start(t); o2.start(t); o.stop(t + dur + 0.05); o2.stop(t + dur + 0.05); };
  const pluck = (f, t, vol) => { const fl = AC.createBiquadFilter(), g = AC.createGain(); fl.type = 'lowpass'; fl.Q.value = 3; fl.frequency.setValueAtTime(3800, t); fl.frequency.exponentialRampToValueAtTime(500, t + 0.2); env(g, t, 0.004, vol, 0.22); fl.connect(g); g.connect(dry); g.connect(send); for (const d of [-9, 9]) { const o = AC.createOscillator(); o.type = 'sawtooth'; o.frequency.value = f; o.detune.value = d; o.connect(fl); o.start(t); o.stop(t + 0.3); } };
  const pad = (f, t, dur, vol) => { const fl = AC.createBiquadFilter(), g = AC.createGain(); fl.type = 'lowpass'; fl.frequency.value = 1200; g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(vol, t + 0.25); g.gain.linearRampToValueAtTime(0.0001, t + dur); fl.connect(g); g.connect(dry); g.connect(send); for (const d of [-7, 7]) { const o = AC.createOscillator(); o.type = 'triangle'; o.frequency.value = f; o.detune.value = d; o.connect(fl); o.start(t); o.stop(t + dur + 0.05); } };
  const ride = (t, v = 1) => { nz(t, 0.35, 0.05 * v, 'bandpass', 7200, 1.4, true); nz(t, 0.05, 0.03 * v, 'highpass', 9000); };
  const brush = (t, v = 1) => nz(t, 0.14, 0.09 * v, 'bandpass', 3200, 0.7, true);
  const upright = (f, t, dur) => { const o = AC.createOscillator(), o2 = AC.createOscillator(), fl = AC.createBiquadFilter(), g = AC.createGain(); o.type = 'triangle'; o2.type = 'sine'; o.frequency.value = f; o2.frequency.value = f * 2; fl.type = 'lowpass'; fl.frequency.setValueAtTime(1100, t); fl.frequency.exponentialRampToValueAtTime(260, t + 0.15);
    const g2 = AC.createGain(); g2.gain.value = 0.15; env(g, t, 0.004, 0.42, dur); o.connect(fl); o2.connect(g2); g2.connect(fl); fl.connect(g); g.connect(dry); o.start(t); o2.start(t); o.stop(t + dur + 0.05); o2.stop(t + dur + 0.05); };
  const stab = (fs, t, vol) => { const fl = AC.createBiquadFilter(), g = AC.createGain(); fl.type = 'lowpass'; fl.Q.value = 2; fl.frequency.setValueAtTime(600, t); fl.frequency.linearRampToValueAtTime(2400, t + 0.04); fl.frequency.exponentialRampToValueAtTime(700, t + 0.22); env(g, t, 0.012, vol, 0.24); fl.connect(g); g.connect(dry); g.connect(send);
    for (const f of fs) { const o = AC.createOscillator(); o.type = 'sawtooth'; o.frequency.value = f; o.connect(fl); o.start(t); o.stop(t + 0.32); } };
  const lead = (kind, f, t, dur) => {
    if (kind === 'pan') { voice('sine', f, t, 0.5 + dur * 0.2, 0.2, dry); voice('sine', f * 2.01, t, 0.25, 0.07, send); voice('sine', f * 3.98, t, 0.08, 0.035, dry); }
    else if (kind === 'marimba') { voice('sine', f, t, 0.35, 0.24, dry); voice('sine', f * 4, t, 0.05, 0.06, dry); voice('triangle', f, t, 0.2, 0.05, send); }
    else if (kind === 'vibes') { const g = AC.createGain(), tr = AC.createOscillator(), tg = AC.createGain(); tr.frequency.value = 5.5; tg.gain.value = 0.06; tr.connect(tg); tg.connect(g.gain); env(g, t, 0.003, 0.2, 0.9 + dur * 0.3); g.connect(dry); g.connect(send);
      for (const [m, v] of [[1, 1], [4, 0.18], [10, 0.05]]) { const o = AC.createOscillator(), og = AC.createGain(); o.type = 'sine'; o.frequency.value = f * m; og.gain.value = v; o.connect(og); og.connect(g); o.start(t); o.stop(t + 1.4 + dur); } tr.start(t); tr.stop(t + 1.4 + dur); }
    else if (kind === 'trumpet') { const o = AC.createOscillator(), fl = AC.createBiquadFilter(), g = AC.createGain(); o.type = 'sawtooth'; o.frequency.setValueAtTime(f * 0.985, t); o.frequency.linearRampToValueAtTime(f, t + 0.05); fl.type = 'bandpass'; fl.Q.value = 2.2; fl.frequency.setValueAtTime(700, t); fl.frequency.linearRampToValueAtTime(1500, t + 0.06); // muted trumpet
      g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(0.3, t + 0.03); g.gain.setValueAtTime(0.26, t + Math.max(0.04, dur - 0.04)); g.gain.exponentialRampToValueAtTime(0.0001, t + dur + 0.1); o.connect(fl); fl.connect(g); g.connect(dry); g.connect(send); o.start(t); o.stop(t + dur + 0.15); }
    else if (kind === 'twang') { const o = AC.createOscillator(), fl = AC.createBiquadFilter(), g = AC.createGain(), dl = AC.createDelay(), fb = AC.createGain(); o.type = 'square'; o.frequency.setValueAtTime(f * 0.97, t); o.frequency.linearRampToValueAtTime(f, t + 0.03); // twangy guitar with a slap echo
      fl.type = 'lowpass'; fl.Q.value = 4; fl.frequency.setValueAtTime(2600, t); fl.frequency.exponentialRampToValueAtTime(700, t + 0.4); env(g, t, 0.003, 0.11, 0.45 + dur * 0.4); dl.delayTime.value = 0.19; fb.gain.value = 0.3;
      o.connect(fl); fl.connect(g); g.connect(dry); g.connect(dl); dl.connect(fb); fb.connect(dl); fb.connect(send); o.start(t); o.stop(t + 0.9 + dur); }
    else if (kind === 'accordion') { const fl = AC.createBiquadFilter(), g = AC.createGain(); fl.type = 'lowpass'; fl.frequency.value = 2200; g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(0.07, t + 0.03); g.gain.setValueAtTime(0.06, t + Math.max(0.04, dur - 0.03)); g.gain.exponentialRampToValueAtTime(0.0001, t + dur + 0.06);
      fl.connect(g); g.connect(dry); g.connect(send); for (const d of [-12, 0, 12]) { const o = AC.createOscillator(); o.type = 'sawtooth'; o.frequency.value = f; o.detune.value = d; o.connect(fl); o.start(t); o.stop(t + dur + 0.1); } }
    else if (kind === 'synth') { const o = AC.createOscillator(), fl = AC.createBiquadFilter(), g = AC.createGain(), lf = AC.createOscillator(), lg = AC.createGain(); o.type = 'square'; o.frequency.value = f; lf.frequency.value = 5; lg.gain.value = f * 0.008; lf.connect(lg); lg.connect(o.frequency); fl.type = 'lowpass'; fl.frequency.value = 1800; env(g, t, 0.01, 0.07, 0.25 + dur); o.connect(fl); fl.connect(g); g.connect(dry); g.connect(send); o.start(t); lf.start(t); o.stop(t + dur + 0.4); lf.stop(t + dur + 0.4); }
    else if (kind === 'brass') { const fl = AC.createBiquadFilter(), g = AC.createGain(); fl.type = 'lowpass'; fl.Q.value = 1.5; fl.frequency.setValueAtTime(900, t); fl.frequency.linearRampToValueAtTime(3200, t + 0.06); g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(0.08, t + 0.04); g.gain.setValueAtTime(0.07, t + Math.max(0.05, dur - 0.04)); g.gain.exponentialRampToValueAtTime(0.0001, t + dur + 0.12);
      fl.connect(g); g.connect(dry); g.connect(send); for (const d of [-6, 6]) { const o = AC.createOscillator(); o.type = 'sawtooth'; o.frequency.value = f; o.detune.value = d; o.connect(fl); o.start(t); o.stop(t + dur + 0.15); } }
    else if (kind === 'celesta') { voice('sine', f * 2, t, 0.7, 0.13, dry); voice('sine', f * 4, t, 0.25, 0.04, send); voice('triangle', f * 2, t, 0.5, 0.04, send); }
    else if (kind === 'koto') { const o = AC.createOscillator(), fl = AC.createBiquadFilter(), g = AC.createGain(); o.type = 'sawtooth'; o.frequency.setValueAtTime(f * 1.02, t); o.frequency.exponentialRampToValueAtTime(f, t + 0.06); fl.type = 'lowpass'; fl.Q.value = 6; fl.frequency.setValueAtTime(3200, t); fl.frequency.exponentialRampToValueAtTime(400, t + 0.5); env(g, t, 0.002, 0.13, 0.6); o.connect(fl); fl.connect(g); g.connect(dry); g.connect(send); o.start(t); o.stop(t + 0.7); }
    else { const o = AC.createOscillator(), g = AC.createGain(), lf = AC.createOscillator(), lg = AC.createGain(); o.type = 'sine'; o.frequency.setValueAtTime(f * 0.97, t); o.frequency.linearRampToValueAtTime(f, t + 0.04); lf.frequency.value = 6; lg.gain.value = f * 0.012; lf.connect(lg); lg.connect(o.frequency); g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(0.14, t + 0.02); g.gain.setValueAtTime(0.14, t + Math.max(0.03, dur - 0.05)); g.gain.exponentialRampToValueAtTime(0.0001, t + dur + 0.08); o.connect(g); g.connect(dry); g.connect(send); o.start(t); lf.start(t); o.stop(t + dur + 0.1); lf.stop(t + dur + 0.1); }
  };

  let song = null, mel = null, step = 0, next = 0, timer = null, rate = 1, energy = 1, vol = 0.5, on = true;
  function scheduleStep(s, t, spb) {
    const bar = Math.floor(s / 16) % 16, i = s % 16, ch = song.prog[bar % 4], root = song.root, g = song.groove;
    const fill = bar % 8 === 7 && i >= 12;
    if (g === 'house') { if (i % 4 === 0) kick(t); if (i % 8 === 4) clap(t); if (i % 4 === 2) hat(t, true); else if (energy > 0.5) hat(t, false); }
    else if (g === 'reggaeton') { if (i === 0 || i === 8) kick(t); if (i === 3 || i === 6 || i === 11 || i === 14) clap(t); if (i % 2 === 0) hat(t, false); if (i % 4 === 2) shaker(t); }
    else if (g === 'chill') { if (i === 0 || i === 10) kick(t, 0.7); if (i === 4 || i === 12) nz(t, 0.1, 0.18, 'bandpass', 2000, 1, true); if (i % 2 === 0) shaker(t); }
    if (g === 'swing' || g === 'surf') { spyStep(s, t, spb, bar, i, ch, root, g); return; }
    if (g === 'march') { if (i % 8 === 0) kick(t); if (i === 4 || i === 12 || (bar % 2 && i >= 13)) brush(t, 1.3); if (i % 2 === 0) hat(t, false); }
    if (g === 'tango') { if (i === 0 || i === 6 || i === 8) { kick(t, 0.6); stab(ch.map(c => mtof(root + c)), t, 0.045); } if (i === 12) brush(t, 1.2); if (i === 15 && bar % 2) stab(ch.map(c => mtof(root + c + 12)), t, 0.035); }
    if (g === 'polka') { if (i % 8 === 0) kick(t); if (i % 8 === 4) { clap(t); for (const c of ch) pluck(mtof(root + c + 12), t, 0.05); } if (i % 4 === 2) hat(t, false); }
    if (fill && g !== 'none' && i % 2 === 1) clap(t);
    // bass: root on the beat, octave bounce
    if (g === 'tango') { if (i === 0 || i === 6 || i === 8 || i === 12) bass(mtof(root - 24 + ch[i === 12 ? 2 : 0]), t, spb * 2); }
    else if (g === 'march') { if (i % 4 === 0) bass(mtof(root - 24 + ch[(i >> 2) % 2 ? 2 : 0]), t, spb * 2.5); if (i % 8 === 4) for (const c of ch) pluck(mtof(root + c + 12), t, 0.04); }
    else if (g === 'polka') { if (i % 8 === 0) bass(mtof(root - 24 + ch[0]), t, spb * 2.5); else if (i % 8 === 4) bass(mtof(root - 24 + ch[2]), t, spb * 2); }
    else if (g !== 'none') { const pat = g === 'reggaeton' ? [0, 3, 6, 8, 11, 14] : [0, 3, 6, 10, 12]; if (pat.includes(i)) bass(mtof(root - 24 + ch[0] + (i === 6 || i === 14 ? 12 : 0)), t, spb * 1.6); }
    else if (i === 0) bass(mtof(root - 24 + ch[0]), t, spb * 14);
    // offbeat plucky chords, or a soft pad for slow songs
    if (g === 'none' || g === 'chill') { if (i === 0) for (const c of ch) pad(mtof(root + c), t, spb * 16, 0.05); if (g === 'chill' && (i === 6 || i === 14)) for (const c of ch) pluck(mtof(root + 12 + c), t, 0.035); }
    else if (g !== 'tango' && (i % 4 === 2 || (g === 'reggaeton' && i === 15))) for (const c of ch) pluck(mtof(root + c + 12), t, 0.045);
    // lead hook (rests on the first pass so the song builds up)
    const nb = mel[bar % 16][i]; if (nb && (bar >= 4 || song.groove === 'none' || song.groove === 'chill')) lead(song.lead, mtof(root + 12 + nb.n), t, spb * nb.len);
    // sparkle arpeggio when the energy is high (frenzy)
    if (energy > 1.2 && i % 2 === 1) lead('marimba', mtof(root + 24 + ch[(i >> 1) % ch.length]), t, spb);
  }
  // spy jazz (swing) and spy surf: their own drums, a walking or pedal bass, brass stabs and the chromatic "spy line"
  function spyStep(s, t, spb, bar, i, ch, root, g) {
    const nextCh = song.prog[(bar + 1) % 4];
    if (g === 'swing') {
      if (i % 4 === 0 || i === 6 || i === 14) ride(t, i % 8 === 4 ? 1.1 : 0.8); // ding, ding-a ding
      if (i === 4 || i === 12) { hat(t, false); brush(t, 0.8); }
      if (i === 0 && bar % 2 === 0) kick(t, 0.35);
      // walking bass: root, chord tone, fifth, then a half step into the next chord
      if (i % 4 === 0) { const beat = i / 4, n = beat === 0 ? ch[0] : beat === 1 ? ch[1] : beat === 2 ? ch[2] : nextCh[0] + (bar % 2 ? 1 : -1); upright(mtof(root - 24 + n), t, spb * 3.4); }
      // comping: short muted-brass chords on the swung "and"
      if ((i === 6 && bar % 2 === 0) || (i === 10 && bar % 4 === 1) || (i === 14 && bar % 4 === 3)) stab(ch.map(c => mtof(root + c)), t, 0.05);
      if (bar % 8 === 7 && i >= 8 && i % 2 === 0) brush(t, 0.6 + (i - 8) * 0.08);
    } else {
      if (i === 0 || i === 8 || (i === 10 && bar % 2)) kick(t, 0.8); if (i === 4 || i === 12) { clap(t); brush(t); } if (i % 2 === 0) hat(t, i % 4 === 2 && bar % 4 === 3);
      if (i % 2 === 0) bass(mtof(root - 24 + ch[0] + (i % 8 === 6 ? 7 : 0)), t, spb * 1.4);
      // our own secret steps under the minor chords: they come down one by one, stop half a step below home, and climb back through another door (four bars, never the rising and falling line of the famous spy films)
      if (song.passi && ch[1] - ch[0] === 3 && i % 8 === 0) { const k = [3, 2, 0, -1, -4, -1, 2, 5][(bar % 4) * 2 + (i >> 3)]; pad(mtof(root + ch[0] + k), t, spb * 8, 0.05); }
      if (i === 14 && bar % 4 === 3) stab(nextCh.map(c => mtof(root + c)), t, 0.06);
    }
    const nb = mel[bar % 16][i]; if (nb && bar >= 2) lead(song.lead, mtof(root + 12 + nb.n), t, spb * nb.len);
    if (energy > 1.2 && i % 2 === 1) lead('vibes', mtof(root + 24 + ch[(i >> 1) % ch.length]), t, spb);
  }
  function tick() {
    if (!song || !song.prog) return;
    const spb = 60 / (song.bpm * rate) / 4;
    while (next < AC.currentTime + 0.15) {
      const sw = song.swing8 ? (step % 4 === 2 ? song.swing8 * spb : step % 4 === 3 ? song.swing8 * spb * 0.5 : 0) : (step % 2) ? song.swing * spb : 0;
      scheduleStep(step, next + sw, spb); next += spb; step++;
    }
  }
  // pieces recorded by our own band: one file for the whole song, which goes round without a seam. Loaded only by the course that plays it
  const dischi = {}, crudi = {}; let nastro = null; // (crudi: the files as they arrived, less than one MB each: the last three are kept, so that «Gioca ancora» and the menus never wait for the network)
  // the end of the loop is sewn to its beginning: the last hundredths of a second slide into what comes before the first beat, so that the round closes without a step
  const cuci = (u, l) => { const n = 640, a = Math.round(0.25 * u.sampleRate), z = Math.round((0.25 + l) * u.sampleRate); for (let c = 0; c < u.numberOfChannels; c++) { const x = u.getChannelData(c); for (let i = 0; i < n; i++) { const k = (i + 1) / n; x[z - n + i] += (x[a - n + i] - x[z - n + i]) * k; } } return u; };
  const apri = k => { for (const x in dischi) if (x !== k) delete dischi[x]; return dischi[k] ||= (async () => { const D = DISCHI[k], b = await (crudi[k] ||= D.dati().catch(e => { delete crudi[k]; throw e; })); let buf = null; for (const x of Object.keys(crudi)) if (x !== k && x !== 'tema' && Object.keys(crudi).length > 3) delete crudi[x];
    if (leggero) try { const off = new (window.OfflineAudioContext || window.webkitOfflineAudioContext)(2, 128, 32000); buf = await new Promise((si, no) => { const p = off.decodeAudioData(b.slice(0), si, no); p?.catch?.(no); }); } catch (e) { buf = null; }
    return { ...D, buf: cuci(buf || await new Promise((si, no) => { const p = AC.decodeAudioData(b.slice(0), si, no); p?.catch?.(no); }), D.l) }; })().catch(e => { delete dischi[k]; throw e; }); }; // (one disc at a time is kept: each of them is some twenty MB)
  const togli = () => { if (!nastro) return; const n = nastro; nastro = null; n.g.gain.setTargetAtTime(0, AC.currentTime, 0.15); try { n.src.stop(AC.currentTime + 1); } catch (e) { } };
  // the disc is waited for in silence, up to four seconds; then a small combo keeps us company, and as soon as the disc is ready it takes over
  let disco = null, volta = 0;
  async function suona(k) { let n = ++volta; const mio = song = disco = DISCHI[k]; rate = 1; energy = 1; const ripiego = setTimeout(() => { if (n === volta && !nastro) { io.play(mio.al || 'jazz1', '', true); disco = mio; n = volta; } }, 4000);
    for (let i = 0; n === volta && i < 6; i++) { try { const d = await apri(k); clearTimeout(ripiego); if (n === volta && !nastro) { song = mio; metti(d); } return; } catch (e) { console.warn('Disco', e); await aspetta(1500 * (i + 1)); } } }
  function metti(d) { const src = AC.createBufferSource(), g = AC.createGain(); src.buffer = d.buf; src.loop = true; src.loopStart = 0.25; src.loopEnd = 0.25 + d.l; src.playbackRate.value = rate; g.gain.value = d.v; src.connect(g); g.connect(bus); src.start(0, 0.5); nastro = { src, g, t0: AC.currentTime, b0: 0, bpm: d.bpm };
      bus.gain.cancelScheduledValues(AC.currentTime); bus.gain.setValueAtTime(0, AC.currentTime); bus.gain.linearRampToValueAtTime(on ? vol : 0, AC.currentTime + 0.25); }
  const io = {
    prepara(theme) { return DISCHI[theme] ? apri(theme).catch(() => { }) : null; },
    // where the band is, in beats: the dancers follow it
    battito() { if (!nastro || AC.state !== 'running') return null; return nastro.b0 + (AC.currentTime - nastro.t0) * rate * nastro.bpm / 60; },
    // the notes of the chord that is being played now (0 = C ... 11 = B): whoever plays along is always in tune
    accordo() { const b = nastro && io.battito(); if (b != null && nastro && disco === DISCHI.jazz) return accordoDi(b + 0.2); if (b != null && nastro && disco === DISCHI.capovolta) return [...SPECCHIO[Math.floor(b + 0.2) % 160]].map(c => parseInt(c, 12)); return song && song.prog ? song.prog[Math.floor(Math.max(0, step - 1) / 16) % 4].map(c => (((song.root + c) % 12) + 12) % 12) : null; },
    play(name, theme, vivo) { // (vivo: the small combo, while the disc is on its way)
      const inciso = vivo ? null : name === 'race' ? DISCHI[theme] && theme : INCISI[name]; if (inciso) { if (disco !== DISCHI[inciso]) { togli(); suona(inciso); } return; }
      if (name === 'race') { const L = THEMES[theme] || RACE; name = L[Math.random() * L.length | 0]; }
      disco = null; volta++; if (song === SONGS[name]) return; togli(); song = SONGS[name]; mel = makeMelody(song); step = 0; next = AC.currentTime + 0.12; rate = 1; energy = 1;
      bus.gain.cancelScheduledValues(AC.currentTime); bus.gain.setValueAtTime(0, AC.currentTime); bus.gain.linearRampToValueAtTime(on ? vol : 0, AC.currentTime + 0.6);
      if (!timer) timer = setInterval(tick, 30); tick();
    },
    stop() { song = disco = null; volta++; togli(); bus.gain.setTargetAtTime(0, AC.currentTime, 0.2); },
    setRate(r) { if (disco === DISCHI.tema) return; if (nastro) { nastro.b0 = io.battito(); nastro.t0 = AC.currentTime; nastro.src.playbackRate.setValueAtTime(r, AC.currentTime); } rate = r; }, setEnergy(e) { energy = e; },
    duck(k) { if (song && on) bus.gain.setTargetAtTime(vol * k, AC.currentTime, 0.25); },
    setOn(v) { on = v; bus.gain.setTargetAtTime(v && song ? vol : 0, AC.currentTime, 0.1); },
    get name() { return song ? Object.keys(SONGS).find(k => SONGS[k] === song) || 'disco ' + Object.keys(DISCHI).find(k => DISCHI[k] === song) + (nastro ? '' : ' (in arrivo)') : null; },
  };
  return io;
}
