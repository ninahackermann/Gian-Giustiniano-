import { tavole, PASSO } from './_fx.mjs';
const t = tavole('capovolta'); let x = 0, z = 0, h = 0, D = 4; const P = [];
for (let i = 0; i < 1345; i++) { const s = i * D; P.push([s, x, z, h, t.K[i]]); h += t.K[i] * D; x += -Math.sin(h) * D; z += Math.cos(h) * D; if (s === 1692) z -= 285; } // x a destra
console.log('fine disegno', t.fine.toFixed(1)); let pr = null;
for (const p of P) { const st = Math.abs(p[4]) < 1e-5 ? 'dritto' : p[4] > 0 ? 'sin' : 'des'; if (st !== pr) { console.log(st, 's', p[0], 'x', p[1].toFixed(1), 'z', p[2].toFixed(1), 'h', (p[3] * 57.3).toFixed(1)); pr = st; } }
console.log('Kmax', Math.max(...t.K.map(Math.abs)).toFixed(5)); for (const s of [1692, 1948, 4352, 4414]) console.log(s, P.find(p => p[0] === s).map(v => +v.toFixed(1)).join(' '));
