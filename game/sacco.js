// The heavy shapes travel folded: modelli/<name>.json, made by art/sacchi.py out of the <name>.bin that the exporters write (a page seen through its public link does not hand out .bin files,
// and folded like this they weigh a sixth). In the file: "n" how long the .bin was, "b" its bytes, squeezed, and "f" how they were tidied up before the squeezing: rows
// [where, how many, numbers in each, bytes of a number, bytes kept, way]; way 0 = as they are, 1 = all the first bytes, then all the second ones, 2 = the same with the steps from one number to the next, 3 = the steps, without sign.
//   await sacco('villa_sala') → the ArrayBuffer of the .bin, unfolded a little at a time (never more than four thousandths of a second in a row)
const lascia = (() => { const c = new MessageChannel(), F = []; c.port1.onmessage = () => F.shift()?.(); return () => new Promise(r => { F.push(r); c.port2.postMessage(0); }); })();
const daTesto = s => { const a = atob(s), u = new Uint8Array(a.length); for (let i = 0; i < u.length; i++) u[i] = a.charCodeAt(i); return u; };
// for the few old phones that cannot unsqueeze by themselves
function aMano(z) {
  let p = 2, bit = 0, nb = 0, o = 0, B = new Uint8Array(z.length * 4 + 1024); const posto = n => { if (o + n > B.length) { const q = new Uint8Array(Math.max(B.length * 2, o + n)); q.set(B); B = q; } };
  const bits = n => { while (nb < n) { bit |= z[p++] << nb; nb += 8; } const v = bit & (1 << n) - 1; bit >>>= n; nb -= n; return v; };
  const albero = L => { const C = new Uint16Array(16), S = new Uint16Array(L.length), O = new Uint16Array(16); for (const l of L) C[l]++; C[0] = 0; for (let i = 1; i < 16; i++) O[i] = O[i - 1] + C[i - 1]; for (let i = 0; i < L.length; i++) if (L[i]) S[O[L[i]]++] = i; return { C, S }; };
  const leggi = ({ C, S }) => { let c = 0, a = 0, k = 0; for (let l = 1; l < 16; l++) { c |= bits(1); const n = C[l]; if (c - n < a) return S[k + c - a]; k += n; a = a + n << 1; c <<= 1; } throw new Error('sacco'); };
  const LB = [3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15, 17, 19, 23, 27, 31, 35, 43, 51, 59, 67, 83, 99, 115, 131, 163, 195, 227, 258], LE = [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 0];
  const DB = [1, 2, 3, 4, 5, 7, 9, 13, 17, 25, 33, 49, 65, 97, 129, 193, 257, 385, 513, 769, 1025, 1537, 2049, 3073, 4097, 6145, 8193, 12289, 16385, 24577], DE = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13];
  for (let fine = 0; !fine;) { fine = bits(1); const t = bits(2); if (!t) { bit = nb = 0; const n = z[p] | z[p + 1] << 8; p += 4; posto(n); B.set(z.subarray(p, p + n), o); p += n; o += n; continue; }
    let H, D; if (t === 1) { const L = new Uint8Array(288).fill(8, 0, 144).fill(9, 144, 256).fill(7, 256, 280).fill(8, 280); H = albero(L); D = albero(new Uint8Array(30).fill(5)); }
    else { const nl = bits(5) + 257, nd = bits(5) + 1, nc = bits(4) + 4, L = new Uint8Array(320), Q = new Uint8Array(19); for (let i = 0; i < nc; i++) Q[[16, 17, 18, 0, 8, 7, 9, 6, 10, 5, 11, 4, 12, 3, 13, 2, 14, 1, 15][i]] = bits(3); const q = albero(Q);
      for (let i = 0; i < nl + nd;) { const s = leggi(q); if (s < 16) L[i++] = s; else { const v = s === 16 ? L[i - 1] : 0; for (let n = s === 16 ? 3 + bits(2) : s === 17 ? 3 + bits(3) : 11 + bits(7); n--;) L[i++] = v; } } H = albero(L.subarray(0, nl)); D = albero(L.subarray(nl, nl + nd)); }
    for (;;) { const s = leggi(H); if (s === 256) break; if (s < 256) { posto(1); B[o++] = s; continue; } const n = LB[s - 257] + bits(LE[s - 257]), k = leggi(D), d = DB[k] + bits(DE[k]); posto(n); for (let i = 0; i < n; i++, o++) B[o] = B[o - d]; } }
  return B.subarray(0, o); }
async function gonfia(z) { if (self.DecompressionStream) try { return new Uint8Array(await new Response(new Blob([z]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer()); } catch (e) { console.warn('Sacco', e); } return aMano(z); }
export async function sacco(nome, mano = false) {
  const r = await fetch(new URL('./modelli/' + nome + '.json', import.meta.url).href); if (!r.ok) throw new Error(nome + ' ' + r.status); const d = await r.json(), z = mano ? aMano(daTesto(d.b)) : await gonfia(daTesto(d.b)), B = new ArrayBuffer(d.n), U = new Uint8Array(B); let p = 0, q = 0, T = performance.now();
  for (const [o, c, k, by, pl, via] of d.f) { if (o > q) { U.set(z.subarray(p, p + o - q), q); p += o - q; } q = o + c * k * by; if (!via) { U.set(z.subarray(p, p + q - o), o); p += q - o; continue; }
    const A = by === 1 ? U.subarray(o, q) : by === 2 ? new Uint16Array(B, o, c * k) : new Uint32Array(B, o, c * k), M = pl === 1 ? 255 : pl === 2 ? 65535 : -1;
    for (let j = 0; j < k; j++, p += c * pl) { const p1 = p + c, p2 = p1 + c, p3 = p2 + c; let a = 0; for (let i = 0, t = j; i < c; i++, t += k) { let v = z[p + i]; if (pl > 1) { v |= z[p1 + i] << 8; if (pl > 2) v |= z[p2 + i] << 16 | z[p3 + i] << 24; } if (via > 1) { a = a + (via === 3 ? v >>> 1 ^ -(v & 1) : v) & M; v = a; } A[t] = v; } if (performance.now() - T > 4) { await lascia(); T = performance.now(); } } }
  if (q < d.n) U.set(z.subarray(p, p + d.n - q), q); return B; }
