// The breeds of the cockatiels in the nests: every course has its own. They are the real mutations that breeders know. The bird is always the same one modelled in Blender:
// while it loads, its plumage is dyed again feather by feather (the greys on one side, the yellow of the face on the other, the orange of the cheek on its own), so there is
// nothing more to download and nothing more to draw.
import * as THREE from 'three';

const H = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255), GRIGI = [0.30, 0.49, 0.62, 0.93]; // how bright, in the grey bird, are the flight feathers, the body, the belly, the white patch of the wing
const liscio = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
// g: what those four greys become · y: the yellow of face, crest and tail · o: the cheek · chi: how much of the relief of the feathers stays · m: patches without grey, and their colour
// be, za: how beak and feet are tinted · an, ir: the ring round the eye and the iris · p: the down of the five chicks and how grey the first feathers of their wings are
const ROSSI = { an: '#dcb9ae', ir: '#7a1d18', be: [1.75, 1.42, 1.28], za: [1.38, 1.06, 1.02] };
export const RAZZE = {
  grigia: { g: ['#494b53', '#7c7e85', '#a09d9a', '#f3f0e7'], y: '#f0e095', o: '#e6824f' }, // the wild one, the ancestor of them all: grey, with a pale lemon face
  lutino: { g: ['#e6d59c', '#f3e6bb', '#f8efd4', '#fdf9ec'], y: '#f4e191', o: '#ec8a55', ...ROSSI, p: [['#efd070', 0], ['#f3e0a0', 0], ['#eccb6c', 0], ['#f5e8b8', 0], ['#f0d684', 0]] },
  bianco: { g: ['#4c4f58', '#7e828a', '#a2a5aa', '#f7f7f6'], y: '#efefee', o: '#dcdcdc', an: '#a2a0a2', be: [0.80, 0.82, 0.86], za: [0.88, 0.92, 0.98], p: [['#f1efe9', .1], ['#e6e4df', .6], ['#f6f5f1', 0], ['#dddbd6', .4], ['#eae9e6', .7]] },
  cannella: { g: ['#7d6450', '#ac927a', '#c8b299', '#f7f0e2'], y: '#f1df95', o: '#e98a58', an: '#cdb0a2', ir: '#4a2417', be: [1.45, 1.20, 1.06], za: [1.22, 1.02, 0.96], p: [['#e6c58a', 0], ['#dab17a', .1], ['#efd6a4', 0], ['#d4a870', 0], ['#e9cd98', .1]] },
  pezzata: { g: ['#565961', '#8b8d93', '#a9a9aa', '#f7f3e6'], y: '#f3e297', o: '#ea8450', m: ['#f4ecce', 0.50], an: '#d3b4a8', be: [1.40, 1.20, 1.08], za: [1.24, 1.02, 0.98], p: [['#ebcf7c', 0], ['#efe2b8', .5], ['#e8c86c', 0], ['#cfcbc0', .6], ['#f2dfa2', 0]] },
  smeraldo: { g: ['#5e6148', '#92946c', '#b3b286', '#f3f1dc'], y: '#e9dd96', o: '#e48a5a', an: '#aca790', be: [1.02, 0.98, 0.88], za: [1.00, 0.96, 0.90], p: [['#dccf80', .1], ['#c9c37c', .4], ['#ece0a2', 0], ['#c2bd80', .5], ['#e2d68e', .1]] },
  argento: { g: ['#8d9098', '#bcbfc5', '#d2d4d7', '#fbfbf9'], y: '#f3ebba', o: '#eb9a72', an: '#c4b6b2', ir: '#5a1a1c', be: [1.35, 1.20, 1.14], za: [1.20, 1.06, 1.06], p: [['#ece3c4', .1], ['#dedcd2', .3], ['#f3eedc', 0], ['#e6d6a4', .2], ['#d8d8d4', .4]] },
  facciagialla: { g: ['#53555d', '#85888e', '#a3a3a4', '#f4f2ea'], y: '#f2e298', o: '#e9c466', p: [['#ecc96a', 0], ['#c9b888', .55], ['#f0dc9c', .15], ['#e4c070', .25], ['#cdc6b2', .6]] },
  colomba: { g: ['#4f525b', '#80848c', '#a4a7ac', '#f8f8f7'], y: '#f1f1ef', o: '#e4e4e4', m: ['#f4f4f3', 0.50], an: '#c9b6b2', be: [1.20, 1.10, 1.08], za: [1.22, 1.04, 1.04], p: [['#f2f0ea', .2], ['#d6d4cf', .7], ['#f6f5f1', 0], ['#e4e2dd', .5], ['#cbc8c2', .8]] },
  pastello: { g: ['#80838b', '#a9abb0', '#c3c3c4', '#f8f6ef'], y: '#f4e9bd', o: '#f0b48c', an: '#c2b2ae', be: [1.18, 1.08, 1.04], za: [1.12, 1.02, 1.00], p: [['#f3e6bc', 0], ['#eadfbe', .2], ['#f6efd8', 0], ['#eddcae', .1], ['#ebe6d6', .3]] },
  albina: { lu: [0.26, 0.45, 0.62, 0.93], g: ['#8f7f84', '#cfc0bd', '#efe5dc', '#fffdf8'], y: '#f6e09a', o: '#ee9468', ...ROSSI, p: [['#f3e2ae', 0], ['#f6ecd2', .25], ['#efd9a0', 0], ['#f4e6c4', .15], ['#eedcb4', .1]] }, // (white, but every feather has its edge: rosy grey in the shade, lemon on the face and the crest, a peach cheek)
  fulva: { g: ['#9c856d', '#c6b199', '#dac9b2', '#fbf6ea'], y: '#f3e3a0', o: '#ec915f', ...ROSSI, p: [['#ecc968', 0], ['#f4f2ec', 0], ['#d3a672', .1], ['#c2bfb8', .7], ['#f1e0a8', 0]] }, // (the Gran Tour: five chicks of five different breeds)
  scura: { perla: true, lu: [0.30, 0.56, 0.76, 0.90], g: ['#231d1a', '#51473f', '#7a6c5e', '#f4e7c4'], y: '#e6c95f', o: '#e2662a', an: '#8f827a', be: [0.92, 0.86, 0.82], za: [0.92, 0.80, 0.80] }, // the dark pearl: grey-brown almost black, with cream and yellow pearls
  caramella: { perla: true, g: ['#6e4a32', '#a67a55', '#cda981', '#fbf3e4'], y: '#f0d79a', o: '#ee7a34', an: '#d6b9a4', ir: '#54281a', be: [1.75, 1.36, 1.14], za: [1.40, 1.06, 0.96] }, // cinnamon and pearl together
};
const DI = { vulcano: 'perla', isola: 'lutino', neve: 'bianco', deserto: 'scura', roma: 'pezzata', costa: 'smeraldo', jazz: 'argento', faro: 'facciagialla', citta: 'colomba', libro: 'pastello', villa: 'albina', dolci: 'caramella', vita: 'grigia', capovolta: 'cannella' };
export const razzaDi = (tema, giro) => giro ? 'fulva' : DI[tema] || '';
export const perlata = r => r === 'perla' || !!RAZZE[r]?.perla; // the pearl family has shapes and pictures of its own

const ricette = {}; const ricetta = r => ricette[r] ||= (() => { const q = RAZZE[r], LU = q.lu || GRIGI, G = q.g.map(H), T = new Float32Array(256 * 3); for (let i = 0; i < 256; i++) { const l = i / 255, k = l < LU[1] ? 0 : l < LU[2] ? 1 : 2, x = (l - LU[k]) / (LU[k + 1] - LU[k]), s = k === 0 ? Math.max(-1.35, x) : x; for (let j = 0; j < 3; j++) T[i * 3 + j] = Math.min(1, Math.max(0, G[k][j] + (G[k + 1][j] - G[k][j]) * (k === 0 && x < 0 ? s * 0.55 : s))); } return { T, y: H(q.y), o: H(q.o), m: q.m && [H(q.m[0]), q.m[1]] }; })();
const buttato = (i, j) => { const n = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return n - Math.floor(n); }, ondoso = (x, y) => { const i = Math.floor(x), j = Math.floor(y), a = liscio(0, 1, x - i), b = liscio(0, 1, y - j); return (buttato(i, j) * (1 - a) + buttato(i + 1, j) * a) * (1 - b) + (buttato(i, j + 1) * (1 - a) + buttato(i + 1, j + 1) * a) * b; };
const macchie = (x, y, z) => 0.62 * ondoso(x + z * 0.8, y + z * 0.6) + 0.24 * ondoso(x * 2.7 + 9, y * 2.7 - z * 2 + 4) + 0.14 * ondoso(x * 9.1 + 3, y * 5.3 + z * 4 + 7);
// one colour (0-1, as in the pictures) in the new breed; k: 0-1, how deep inside a patch
function muta(R, r, g, b, k, o) { const M = Math.max(r, g, b), sat = M > 0.02 ? (M - Math.min(r, g, b)) / M : 0, l = 0.30 * r + 0.59 * g + 0.11 * b, ar = liscio(0.18, 0.38, (r - g) / Math.max(r, 0.05)), gi = liscio(0.15, 0.36, sat) * (1 - ar), gr = 1 - ar - gi, i = Math.min(255, l * 255 | 0) * 3, fy = 0.42 + 0.58 * l / 0.80, fo = 0.40 + 0.60 * l / 0.52, fm = 0.62 + 0.38 * l / 0.49, m = R.m;
  for (let j = 0; j < 3; j++) { let c = R.T[i + j]; if (k > 0) c += (Math.min(1, m[0][j] * fm) - c) * k; o[j] = Math.min(1, gr * c + gi * R.y[j] * fy + ar * R.o[j] * fo); } }

// the down of the chicks: their picture is yellow (GIALLO on average): by how much its light must be multiplied to get the colour asked for
const GIALLO = [0.915, 0.80, 0.45]; export const pulli = r => RAZZE[r]?.p?.map(([h, k]) => [...H(h).map((c, j) => giu(c) / giu(GIALLO[j])), k]);
const respiro = () => new Promise(ok => setTimeout(ok, 0));
const immagine = src => new Promise((ok, no) => { const im = new Image(); im.onload = () => ok(im); im.onerror = () => no(new Error(src)); im.src = src; });
// a picture of the plumage dyed again: a strip at a time, so that nothing stops
export async function tingi(r, src) { const im = await immagine(src), R = ricetta(r), W = im.width, A = im.height, k = document.createElement('canvas'); k.width = W; k.height = A; const x = k.getContext('2d', { willReadFrequently: true }), o = [0, 0, 0]; x.drawImage(im, 0, 0); const F = 64;
  for (let y0 = 0; y0 < A; y0 += F) { const d = x.getImageData(0, y0, W, Math.min(F, A - y0)), p = d.data; for (let i = 0, n = 0; i < p.length; i += 4, n++) { if (p[i] + p[i + 1] + p[i + 2] < 12) continue; let q = 0; if (R.m) { const u = n % W, v = y0 + (n / W | 0); q = liscio(R.m[1] - 0.035, R.m[1] + 0.035, 1 - macchie(u / W * 13, v / A * 5.5, 0)); } muta(R, p[i] / 255, p[i + 1] / 255, p[i + 2] / 255, q, o); p[i] = o[0] * 255; p[i + 1] = o[1] * 255; p[i + 2] = o[2] * 255; } x.putImageData(d, 0, y0); await respiro(); }
  const t = new THREE.Texture(k); t.colorSpace = THREE.SRGBColorSpace; t.needsUpdate = true; return t; }
// the same for the pieces whose colour is written point by point (wings, tail, crest)
const su = c => c <= 0.0031308 ? c * 12.92 : 1.055 * c ** (1 / 2.4) - 0.055, giu = c => c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
export function tingiForma(r, g, passo = 30) { const R = ricetta(r), C = g.attributes.color, P = g.attributes.position, n = C.count, A = new Float32Array(n * 3), o = [0, 0, 0], N = g.clone(); for (let i = 0; i < n; i++) { const q = R.m ? liscio(R.m[1] - 0.05, R.m[1] + 0.05, 1 - macchie(P.getX(i) * passo, P.getY(i) * passo, P.getZ(i) * passo)) : 0; muta(R, su(C.getX(i)), su(C.getY(i)), su(C.getZ(i)), q, o); for (let j = 0; j < 3; j++) A[i * 3 + j] = giu(o[j]); }
  for (const k in g.attributes) if (k !== 'color') N.setAttribute(k, g.attributes[k]); N.setIndex(g.index); N.setAttribute('color', new THREE.BufferAttribute(A, 3)); N.userData = g.userData; return N; }
