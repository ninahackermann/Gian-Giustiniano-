// The clouds of every sky, painted in art/nuvole.py: great cumulus lit from five sides (the game mixes the five with where its sun is) and, very high above them, combed cirrus, little
// sheep and a soft veil. Three pictures read once for every point of the sky, in place of ten layers of noise: more beautiful, and a fraction of the work for the card of a phone.
import * as THREE from 'three';
import { segui } from './rete.js';
const vuota = (...c) => { const t = new THREE.DataTexture(new Uint8Array([...c, 255]), 1, 1); t.needsUpdate = true; return t; };
// uNu: how tall the cumulus stand (1 = up to 45 degrees), cirrus, sheep, veil; uNf: which of them are ahead on this course; uNp: they have arrived
export const nubiU = { tCa: { value: vuota(128, 128, 128) }, tCb: { value: vuota(128, 0, 128) }, tVe: { value: vuota(0, 0, 0) }, uNu: { value: new THREE.Vector4(1, 0, 0, 0) }, uNf: { value: 0 }, uNp: { value: 0 } };
// the sky of each landscape at the start and at the end of its day
export const NUBI = { capovolta: [[0.8, 0.4, 0.1, 0.1], [0.7, 0.35, 0.5, 0.1]], jazz: [[1, 0.35, 0, 0.1], [0.92, 0.15, 0.6, 0.1]], citta: [[0.8, 0, 0.4, 0.2], [0.86, 0.2, 0.5, 0.2]], deserto: [[0.36, 0.85, 0, 0.2], [0.34, 0.6, 0.6, 0.2]], neve: [[0.75, 0.6, 0.1, 0.2], [0.6, 0.3, 0.3, 0.2]], vulcano: [[0.95, 0.35, 0, 0.2], [0.95, 0.1, 0.55, 0.3]],
  faro: [[1, 0.55, 0.1, 0.25], [0.85, 0.4, 0.7, 0.2]], costa: [[1.05, 0.35, 0, 0.1], [1, 0.2, 0.5, 0.1]], isola: [[1.12, 0.35, 0, 0.1], [1, 0.3, 0.5, 0.1]], vita: [[0.55, 0.4, 0.3, 0.3], [0.7, 0.4, 0.3, 0.2]], libro: [[0, 0, 0, 0.45], [0, 0, 0, 0.45]], villa: [[0.4, 0, 0.6, 0.5], [0.4, 0, 0.6, 0.5]],
  dolci: [[1.15, 0.25, 0, 0.2], [1.1, 0.25, 0.2, 0.2]], arena: [[0.6, 0, 0.6, 0.2], [0.6, 0, 0.6, 0.2]], roma: [[0.8, 0.35, 0.6, 0.1], [0.8, 0.25, 0.95, 0.1]], coast: [[1, 0.4, 0, 0.1], [0.9, 0.3, 0.5, 0.1]] };
export const FASE = { capovolta: 0.22, jazz: 0.06, citta: 0.4, neve: 0.3, vulcano: 0.62, faro: 0.1, costa: 0.5, isola: 0.02, dolci: 0.34, roma: 0.7 };
export const CIELO_U = 'uniform sampler2D tCa, tCb, tVe; uniform vec4 uNu; uniform float uNf, uNp;';
// (d: where one looks, t: how high, s: how near to the sun, c: the colour of the sky there)
export const CIELO = `if (uCl > 0. && d.y > 0.) { vec3 S = normalize(uSun); vec2 dh = normalize(d.xz+1e-5);
     vec3 ve = texture2D(tVe, d.xz/(d.y+.20)*.30+vec2(uT*.0016,0.)).rgb; float al = dot(ve,uNu.yzw)*smoothstep(.05,.34,d.y)*uNp; // ice and little sheep: thin, the light comes through
     c = mix(c, mix(uClB,uClA,.42*smoothstep(.35,1.1,al)*(1.-pow(s,4.)))+uSunCol*pow(s,7.)*.45, min(al*.86,.9)*uCl);
     float hi = asin(min(d.y,1.))/(.7853982*max(uNu.x,.02)); if (hi < 1.) { vec2 uv = vec2(atan(d.x,-d.z)*.4774648+uNf+uT*.0004, hi); vec3 A = texture2D(tCa,uv).rgb, B = texture2D(tCb,uv).rgb;
       float r = dot(S.xz,vec2(-dh.y,dh.x)), f = dot(S.xz,dh), a = B.g*smoothstep(1.,.93,hi)*uNp*(1.-.55*smoothstep(.40,.95,B.r)*(1.-pow(s,6.))), av = A.b*.6+B.b*.4, di = (r>0.?A.r:A.g)*r*r+A.b*S.y*S.y+(f>0.?B.r*(.30+.70*pow(s,3.)):B.b)*f*f;
       vec3 m = mix(uClA,uClB,clamp(.95*av+1.25*di-.30,-.25,1.12))+uSunCol*B.r*(pow(s,9.)*.75+.05); if (uBa.w > 0.) m += uBa.rgb*uBa.w*B.b*(1.05-A.b)*exp(-t*3.2)*.9; // over a town they are lit from below
       c = mix(c, mix(m,uHz,exp(-t*9.)*.55), a*uCl); } }`;
const foto = (n, v, mip) => segui(new Promise((ok, no) => { const im = new Image(); im.onload = () => { const t = new THREE.Texture(im); t.wrapS = THREE.RepeatWrapping; t.wrapT = mip ? THREE.RepeatWrapping : THREE.ClampToEdgeWrapping; t.generateMipmaps = mip; t.minFilter = mip ? THREE.LinearMipmapLinearFilter : THREE.LinearFilter; if (mip) t.anisotropy = 4; t.needsUpdate = true; v.value = t; ok(); }; im.onerror = no; im.src = new URL(`./foto/${n}.webp`, import.meta.url).href; }));
Promise.all([foto('cielo_cumuli_a', nubiU.tCa, false), foto('cielo_cumuli_b', nubiU.tCb, false), foto('cielo_veli', nubiU.tVe, true)]).then(() => { const t0 = performance.now(), su = () => { const k = Math.min(1, (performance.now() - t0) / 900); nubiU.uNp.value = k * k * (3 - 2 * k); if (k < 1) setTimeout(su, 16); }; su(); }, e => console.warn('cielo', e));
