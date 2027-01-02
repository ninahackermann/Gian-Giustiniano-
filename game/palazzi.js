// The houses of the Jazz course: the old centre of a European town, Paris above all. Eleven palazzi modelled in Blender (the fronts are photographs
// from art/blender/parigi_jazz.py, the volumes come from art/blender/palazzi_jazz.py) stand side by side along the pavement as in a real street:
// never two equal ones close together, each with its own colour and height, an alley now and then. Farther on their light version takes over.
// The colours are those of the old musicals in Technicolor: royal blue, yellow and red, with pink, sky blue, green and orange. In the photograph the plaster is
// neutral, and the transparency of the picture says where it is (art/foglio_jazz.py): the colour is given here, and shops, doors and white cornices keep theirs.
import * as THREE from 'three';
import { rng, worldAt, roadY, isMobile } from './core.js';
import { nightU, tettiU } from './strade.js'; import { segnaposto } from './lesto.js'; import { cambioDi } from './velo.js'; import { figuraDi } from './album.js';

const vuota = new THREE.DataTexture(new Uint8Array([200, 196, 190, 255]), 1, 1); vuota.needsUpdate = true;
const U = { g: { value: vuota }, n: { value: vuota } }, CASE = {}; let PASSO = 400;
async function foto(src, max) { // the sheet of the fronts is very sharp: phones get it a little smaller
  const im = await figuraDi(src); let q = im; if (max && im.width > max) { q = document.createElement('canvas'); q.width = max; q.height = Math.round(im.height * max / im.width); const g = q.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(im, 0, 0, max, q.height); }
  const t = new THREE.Texture(q); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.needsUpdate = true; return t; }
const apri = a => { if (!a) return null; const [nv, ni, b] = a, raw = atob(b), u8 = new Uint8Array(raw.length); for (let i = 0; i < raw.length; i++) u8[i] = raw.charCodeAt(i); let o = nv * 6; const P = new Int16Array(u8.buffer, 0, nv * 3), Q = new Uint16Array(u8.buffer, o, nv * 2); o += nv * 4; const I = new Uint16Array(u8.buffer, o, ni); return { nv, ni, P, Q, I, N: new Int8Array(u8.buffer, o + ni * 2, nv * 3) }; };
export async function palazziLoad(d) { // d: the sheets, read by jazz.js together with the signs and the posters
  const [m, g, n, f, [tg, tn]] = await Promise.all([import('./modelli/jazz_palazzi.js'), foto(d.giorno, isMobile ? 2048 : 0), foto(d.notte), foto(d.ringhiere), import('./modelli/fogli.js').then(q => Promise.all([foto(q.jazz_tetti.giorno, isMobile ? 6144 : 0), foto(q.jazz_tetti.notte)]))]);
  PASSO = m.default.passo; for (const [k, c] of Object.entries(m.default.case)) CASE[k] = { w: c.w, h: c.h, m: apri(c.m), f: apri(c.f), l: apri(c.l) };
  U.g.value = g; U.n.value = n; tg.wrapS = tn.wrapS = THREE.RepeatWrapping; tettiU.g.value = tg; tettiU.n.value = tn; f.wrapS = THREE.RepeatWrapping; ferroM.map = f; ferroM.needsUpdate = true;
}

// ---------- skins: the photograph by day, the lit windows at night; the colour only touches the plaster, never doors, shops, cornices and windows ----------
// the film that a van throws on the houses (film.js): the light really falls on the fronts, on windows and cornices
export const PROIETTA = { uPm: { value: new THREE.Matrix4() }, uPp: { value: new THREE.Vector3() }, uPt: { value: vuota }, uPf: { value: new THREE.Vector4(0, 0, 1, 1) }, uPk: { value: 0 }, uPi: { value: 0 } };
const casaM = new THREE.MeshStandardMaterial({ roughness: 0.84 });
casaM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uG: U.g, uNt: U.n, uN: nightU }, PROIETTA);
  sh.vertexShader = 'uniform mat4 uPm; uniform vec3 uPp; varying vec4 vPj; varying float vPn; attribute vec2 foto; attribute vec4 tinta; varying vec2 vF; varying vec4 vT;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vF=foto; vT=tinta; { vec4 wq=modelMatrix*vec4(transformed,1.); vPj=uPm*wq; vPn=dot(normalize(mat3(modelMatrix)*objectNormal),normalize(uPp-wq.xyz)); }');
  sh.fragmentShader = `uniform sampler2D uG,uNt,uPt; uniform float uN,uPk,uPi; uniform vec4 uPf; varying vec4 vPj; varying float vPn; varying vec2 vF; varying vec4 vT; vec3 lucC;
    float caso(vec2 p){ return fract(sin(dot(p,vec2(41.3,289.1)))*45758.5453); }
    float filmino(vec2 t){ t.y+=(caso(vec2(uPi,1.))-.5)*.010; float f=texture2D(uPt,uPf.xy+clamp(t,.004,.996)*uPf.zw).r; f=pow(f,1.85); f+=step(.9965,caso(vec2(floor(t.x*230.),uPi)))*.35+step(.9992,caso(floor(t*vec2(150.,64.))+uPi))*.7; return f*(.88+.12*caso(vec2(uPi,3.))); }\n` + sh.fragmentShader.replace('#include <color_fragment>', `
    vec4 fq=texture2D(uG,vF); vec3 fo=mix(vec3(dot(fq.rgb,vec3(.30,.59,.11))),fq.rgb,.82); diffuseColor.rgb=fo*mix(vec3(1.),vT.rgb*1.7,clamp(fq.a*2.-1.,0.,1.)); lucC=texture2D(uNt,vF).rgb;`)
    .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n float qz=vT.a*32.; totalEmissiveRadiance += lucC*(.08+1.35*uN)+diffuseColor.rgb*vec3(1.,.82,.60)*uN*(.07+.34*exp(-qz*.22));\n if(uPk>.001&&vPj.w>0.){ vec2 q=vPj.xy/vPj.w, e=smoothstep(vec2(1.),vec2(.975,.945),abs(q)); float k=e.x*e.y*uPk*smoothstep(.02,.20,vPn); if(k>.001){ float f=filmino(q*.5+.5); vec3 al=mix(vec3(.62),diffuseColor.rgb*1.5,.36); totalEmissiveRadiance=mix(totalEmissiveRadiance,al*vec3(1.,.97,.90)*(f*1.22+.010),k*.97); diffuseColor.rgb*=1.-.90*k; } }'); };
const ferroM = new THREE.MeshStandardMaterial({ map: segnaposto, roughness: 0.55, metalness: 0.25, alphaTest: 0.36, side: THREE.DoubleSide });

// ---------- many houses gathered in one mesh ----------
class Fila { constructor() { this.L = []; this.nv = this.ni = 0; } metti(g, p, t) { if (g) { this.L.push([g, p, t]); this.nv += g.nv; this.ni += g.ni; } }
  *fondi(mat, ferro) {
    const n = this.nv, P = new Float32Array(n * 3), N = new Int8Array(n * 4), Q = new Uint16Array(n * 2), T = ferro ? null : new Uint8Array(n * 4), I = n > 65535 ? new Uint32Array(this.ni) : new Uint16Array(this.ni); let v = 0, j = 0, k = 0;
    for (const [g, p, t] of this.L) { const c = Math.cos(p.a), s = Math.sin(p.a), e = p.k / PASSO, z = p.kz / PASSO, G = g.P, M = g.N;
      for (let i = 0; i < g.nv; i++) { const x = G[i * 3] * e, y = G[i * 3 + 1] * e, w = G[i * 3 + 2] * z, o = v + i; P[o * 3] = p.x + c * x + s * w; P[o * 3 + 1] = p.y + y; P[o * 3 + 2] = p.z - s * x + c * w; const nx = M[i * 3], nz = M[i * 3 + 2]; N[o * 4] = c * nx + s * nz; N[o * 4 + 1] = M[i * 3 + 1]; N[o * 4 + 2] = -s * nx + c * nz; if (T) { T[o * 4] = t[0]; T[o * 4 + 1] = t[1]; T[o * 4 + 2] = t[2]; T[o * 4 + 3] = Math.max(0, Math.min(255, y * 7.97)); } }
      Q.set(g.Q, v * 2); for (let i = 0; i < g.ni; i++) I[j++] = g.I[i] + v; v += g.nv; if (++k % 4 === 0) yield; }
    const b = new THREE.BufferGeometry(); b.setAttribute('position', new THREE.BufferAttribute(P, 3)); b.setAttribute('normal', new THREE.BufferAttribute(N, 4, true)); b.setAttribute(ferro ? 'uv' : 'foto', new THREE.BufferAttribute(Q, 2, true)); if (T) b.setAttribute('tinta', new THREE.BufferAttribute(T, 4, true)); b.setIndex(new THREE.BufferAttribute(I, 1)); b.computeBoundingSphere(); return new THREE.Mesh(b, mat); } }

// ---------- who lives where: the old quarter, the great boulevards, the street of the clubs, the hill ----------
const QUARTIERI = [['haussmann', 'graticcio', 'liberty', 'portici', 'montmartre', 'bovindi', 'bistrot', 'cupola', 'palazzina'], ['teatro', 'haussmann', 'cupola', 'bistrot', 'bovindi', 'frontone', 'liberty', 'portici'], ['cupola', 'liberty', 'haussmann', 'bistrot', 'frontone', 'graticcio', 'bovindi', 'teatro', 'portici', 'montmartre'], ['montmartre', 'bistrot', 'graticcio', 'palazzina', 'liberty', 'portici']], ALTI = ['haussmann', 'bovindi', 'cupola', 'frontone', 'portici', 'liberty'];
const COLORI = { latte: [246, 241, 230], panna: [246, 228, 192], rosa: [240, 172, 180], cielo: [152, 192, 216], sole: [242, 206, 92], acqua: [112, 186, 162], pesca: [232, 166, 122], reale: [84, 118, 184], rosso: [166, 56, 58] };
// which colours each palazzo may wear (its shops and shutters have a colour of their own already), and which ones each quarter likes
const ABITI = { haussmann: 'latte panna rosa cielo sole acqua', cupola: 'latte cielo rosa panna reale', frontone: 'latte cielo panna rosa', teatro: 'latte panna cielo rosa', bovindi: 'sole reale rosso rosa acqua cielo', liberty: 'latte rosa sole panna cielo', graticcio: 'latte panna sole rosa', portici: 'latte panna', montmartre: 'latte rosa pesca acqua panna rosso', palazzina: 'rosa latte pesca panna rosso', bistrot: 'latte cielo sole panna acqua', colonna: 'latte' }; for (const k in ABITI) ABITI[k] = ABITI[k].split(' ');
const AMA = [{ rosa: 3, cielo: 3, sole: 3, latte: 2, acqua: 2, reale: 2, rosso: 1, panna: 1, pesca: 1 }, { latte: 4, panna: 2, cielo: 3, rosa: 2, reale: 3, sole: 2, rosso: 1, acqua: 1 }, { reale: 4, rosso: 4, sole: 4, rosa: 2, cielo: 2, acqua: 2, latte: 1.5, pesca: 2, panna: 0.5 }, { latte: 3, rosa: 3, sole: 3, cielo: 2, acqua: 2, pesca: 2, panna: 1, rosso: 1 }];
const lineare = q => q < 11 ? q / 3294 : Math.pow((q / 255 + 0.055) / 1.055, 2.4), PIENA = 0.56; // (how light the neutral plaster is in the photograph)
const tinta = (id, r, q, vicini) => { const A = ABITI[id].filter(c => !vicini.includes(c)), L = A.length ? A : ABITI[id], w = L.map(c => AMA[q]?.[c] || 0.6); let x = r() * w.reduce((a, b) => a + b, 0), i = 0; while (i < L.length - 1 && (x -= w[i]) > 0) i++; const l = 0.95 + r() * 0.08, t = COLORI[L[i]].map(c => Math.min(255, lineare(c) * l / PIENA / 1.7 * 255)); t.nome = L[i]; return t; };
const ordine = (seme, L) => { const r = rng(seme), a = [...L]; for (let i = a.length - 1; i > 0; i--) { const k = r() * (i + 1) | 0; [a[i], a[k]] = [a[k], a[i]]; } return a; };
const V = new THREE.Vector3(), VISTI = new Map(); // stretch -> [which palazzo, where, side] of the first row
const UNICI = { teatro: 260, cupola: 110, frontone: 130, bovindi: 80 }; // the most striking ones stay farther apart

// puo(s, side, behind): can a house stand here?   casa(s, side, half length, base, height, first corner): told about every house of the first row
export function* palazzi(ci, grp, quartiere, puo, casa) {
  const S0 = ci * 160, vista = [], prima = [...(VISTI.get(ci - 1) || []), ...(VISTI.get(ci - 2) || []), ...(VISTI.get(ci + 1) || [])], vicino = new Fila(), lontano = new Fila(), ferri = new Fila(), r = rng(ci * 4177 + 29);
  for (const sd of [1, -1]) for (const dietro of [0, 1]) {
    const u0 = dietro ? 43 : 22.75, C = [0], X = [], Z = [], OK = []; for (let i = 0; i <= 160; i++) { worldAt(S0 + i, sd * u0, V); X.push(V.x); Z.push(V.z); if (i) C.push(C[i - 1] + Math.hypot(X[i] - X[i - 1], Z[i] - Z[i - 1])); OK.push(puo(S0 + i, sd, dietro)); }
    const a = d => { let i = 0, z = 160; while (z - i > 1) { const m = i + z >> 1; if (C[m] <= d) i = m; else z = m; } const t = Math.max(0, Math.min(1, (d - C[i]) / (C[z] - C[i] || 1))); return [X[i] + (X[z] - X[i]) * t, Z[i] + (Z[z] - Z[i]) * t, S0 + i + t]; };
    yield;
    let mazzo = [], giro = 0; const ultimi = [], accanto = s => dietro ? [] : prima.filter(([, z, l]) => l === sd && Math.abs(z - s) < 24).map(o => o[3]), ultime = [], solo = (id, s) => dietro || ![...prima, ...vista].some(([q, z, l]) => q === id && Math.abs(z - s) < (UNICI[id] || (l === sd ? 50 : 26))), prossima = (L, resto, k, s) => { for (let v = 0; v < 3; v++) { if (mazzo.length < 4) mazzo.push(...ordine(ci * 131 + giro++ * 17 + (sd > 0 ? 7 : 3) + dietro * 57, L)); const i = mazzo.findIndex(id => L.includes(id) && (v > 1 || !ultime.includes(id) && solo(id, s)) && CASE[id].w * k <= resto); if (i >= 0) { const id = mazzo.splice(i, 1)[0]; ultime.push(id); if (ultime.length > 3) ultime.shift(); return id; } if (v < 2) mazzo.push(...ordine(ci * 97 + giro++ * 31 + 5, L)); } return null; };
    for (let i = 0; i < 160; i++) { if (!OK[i]) continue; let j = i; while (j < 160 && OK[j + 1]) j++; const d0 = C[i], d1 = C[j], q = quartiere(S0 + (i + j) / 2), L = dietro ? ALTI : QUARTIERI[q], riga = []; let d = d0; i = j;
      while (d1 - d > 6) { const k = dietro ? 1.22 + r() * 0.2 : 0.99 + r() * 0.13, id = prossima(L, d1 - d + 0.7, k, a(d)[2] + 7); if (!id) break; const w = CASE[id].w * k; const col = tinta(id, r, dietro ? 1 : q, [...ultimi, ...accanto(a(d)[2] + 7)]); ultimi.push(col.nome); if (ultimi.length > 2) ultimi.shift(); if (!dietro) vista.push([id, a(d)[2] + 7, sd, col.nome]); riga.push([id, d, w, k, col]); d += w + (r() < (q === 3 ? 0.4 : dietro ? 0.25 : 0.10) ? 2.6 + (q === 3 ? r() * 6 : 0) : 0.02); }
      if (!riga.length) continue; const fine = riga.at(-1)[1] + riga.at(-1)[2], f = Math.max(0.95, Math.min(1.07, (d1 - d0) / (fine - d0))); // the row is stretched a little so that it fills its stretch
      for (const [id, p, w, k, t] of riga) { const A = a(d0 + (p - d0) * f), B = a(d0 + (p + w - d0) * f), l = Math.hypot(B[0] - A[0], B[1] - A[1]) || 1, an = Math.atan2(B[0] - A[0], B[1] - A[1]) + (sd > 0 ? Math.PI : 0), ya = roadY(A[2]), yb = roadY(B[2]), y = Math.min(ya, yb) + Math.abs(ya - yb) * 0.42 + 0.14, ar = dietro ? 0 : -r() * 0.35, c = CASE[id];
        const P = { x: (A[0] + B[0]) / 2 + Math.cos(an) * ar, z: (A[1] + B[1]) / 2 - Math.sin(an) * ar, y, a: an, k: k * (0.98 + r() * 0.05), kz: l / c.w }; lontano.metti(c.l, P, t); if (dietro) vicino.metti(c.l, P, t); else { vicino.metti(c.m, P, t); ferri.metti(c.f, P); casa((A[2] + B[2]) / 2, sd, (B[2] - A[2]) / 2, y, c.h * P.k, sd > 0 ? A : A, r); } }
      yield; }
    if (!dietro) { const s = S0 + 30 + r() * 100; if (r() < 0.55 && OK[Math.round(s - S0)]) { worldAt(s, sd * 18.6, V); const P = { x: V.x, y: roadY(s) + 0.12, z: V.z, a: r() * 6.28, k: 1, kz: 1 }, t = tinta('colonna', r, 0, []); vicino.metti(CASE.colonna.m, P, t); lontano.metti(CASE.colonna.l, P, t); } } }
  VISTI.set(ci, vista); if (!lontano.L.length) return;
  const M = [yield* vicino.fondi(casaM), yield* lontano.fondi(casaM)]; M[0].castShadow = M[0].receiveShadow = M[1].receiveShadow = true; if (ferri.L.length) M.push(yield* ferri.fondi(ferroM, true)); grp.add(...M); let visto = -1;
  const pieni = M[2] ? [M[0], M[2]] : [M[0]]; grp.userData.lod = d => { const v = d >= -1 && d <= 1; if (v === visto) return; visto = v; if (v) cambioDi(pieni, [M[1]]); else cambioDi([M[1]], pieni); }; grp.userData.lod(9);
}
