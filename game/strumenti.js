// The instruments that one plays while driving on the Jazz course: a piano, a guitar and a double bass with real strings (suoni/strumenti.js, computed by
// art/blender/strumenti_jazz.py, no samples). The notes always belong to the chord that the band is playing in that moment: at any speed, on any line,
// what comes out is music.
const FA = [[4, 5, 'maj'], [4, 2, 'm'], [4, 7, 'm'], [4, 0, '7'], [4, 9, 'm'], [4, 2, '7'], [4, 7, 'm'], [4, 0, '7']], FA2 = [...FA.slice(0, 6), [2, 7, 'm'], [2, 0, '7'], [4, 5, 'maj']], FB = [[4, 0, 'm'], [4, 5, '7'], [8, 10, 'maj'], [4, 10, 'm6'], [4, 3, '7'], [2, 9, 'm'], [2, 2, '7'], [2, 7, 'm'], [2, 0, '7']];
const VOCI = { maj: [0, 4, 7, 9], m: [0, 3, 7, 10], m6: [0, 3, 7, 9], 7: [0, 4, 7, 10] }, BRANO = []; { let b = 0; for (const [d, r, k] of [...FA, ...FA2, ...FB, ...FA2]) { BRANO.push([b, VOCI[k].map(x => (r + x) % 12)]); b += d; } } // the chords of "Ciuffo in blu" (art/blender/musica_jazz.py), as [beat, notes]: 128 beats, then again
export function accordoDi(b) { b = ((b % 128) + 128) % 128; let a = BRANO[0][1]; for (const [z, c] of BRANO) { if (z > b) break; a = c; } return a; }
// the note of the chord nearest to m, and the n-th note of the chord going up from m
export function vicina(m, ac) { for (let d = 0; d < 7; d++) for (const q of [m - d, m + d]) if (ac.includes(((q % 12) + 12) % 12)) return q; return m; }
export function gradino(n, m, ac) { const L = ac.map(c => (((c - m) % 12) + 12) % 12).sort((a, b) => a - b); return m + L[n % L.length] + 12 * Math.floor(n / L.length); }

export function createStrumenti(AC, out) {
  const B = [], dove = {}; let chiesto = null; const g = AC.createGain(), c = AC.createDynamicsCompressor(), z = AC.createGain(); z.gain.value = 0.66; /* measured: a little above the band, never over it */ c.threshold.value = -15; c.ratio.value = 3.5; c.attack.value = 0.004; c.release.value = 0.12; g.connect(c); c.connect(z); z.connect(out);
  return { pronti: () => B.length > 0,
    // two banks: the strings, and the winds with the voices (`fiati` in the same file, computed by art/blender/fiati_jazz.py)
    prepara() { return chiesto ||= import('./suoni/strumenti.js').then(({ corde, fiati }) => Promise.all([corde, fiati].map(async d => { const s = atob(d.b), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return new Promise((si, no) => AC.decodeAudioData(u.buffer, si, no)).then(b => {
      const x = b.getChannelData(0), r = b.sampleRate, n = Math.floor(b.duration / d.passo + 0.5), da = []; for (let i = 0; i < n; i++) { let k = Math.floor((i * d.passo + 0.03) * r); const z = Math.min(x.length, k + 0.35 * r | 0); while (k < z && Math.abs(x[k]) < 0.012) k++; da.push(k / r - 0.002); }
      const q = { buf: b, da, passo: d.passo, prima: d.prima }; for (const k in d) if (Array.isArray(d[k])) dove[k] = { q, L: d[k] }; B.push(q); }); }))).catch(e => console.warn('Strumenti', e)); }, // the encoder shifts everything a little: here is where each note really begins
    // which instrument, which note (midi), how loud; tra: in how many seconds; dura: after how long the hand stops it (0 = it dies away by itself)
    nota(id, m, v = 0.8, tra = 0, dura = 0) { const D = dove[id]; if (!D) return false; let q = D.L[0]; for (const k of D.L) if (Math.abs(k[0] - m) < Math.abs(q[0] - m)) q = k; const s = AC.createBufferSource(), e = AC.createGain(), t = AC.currentTime + tra; s.buffer = D.q.buf; s.playbackRate.value = 2 ** ((m - q[0]) / 12); e.gain.value = v; if (dura) e.gain.setTargetAtTime(0, t + dura, 0.07); s.connect(e); e.connect(g); s.start(t, D.q.da[q[1]], D.q.passo - D.q.prima - 0.05); return true; } };
}
