// The rooms of the course "villa": they come ready made and already lit from art/blender/villa (modelli/villa_<room>.bin + two sheets of light and one picture of the room for whatever shines).
// The light of candles and lamps (warm) and the light of the storm behind the windows (cold) are kept apart: the game can blow out all the candles, or light up the night with a flash.
// Here: how a room is read, its surfaces, the light it gives to the karts, the glow round the flames, how it leaves the memory.
import * as THREE from 'three';
import { renderer, isMobile, GFX, libera, SCENE } from './core.js';
const LOW = GFX === 'risparmio', PI = Math.PI, C3 = (r = 0, g = 0, b = 0) => new THREE.Color(r, g, b);
export const CU = { uW: { value: 1 }, uM: { value: C3(0.27, 0.38, 0.56) }, uT: { value: 0 }, uHz: { value: C3(0.02, 0.016, 0.014) }, uHd: { value: 0.0009 }, uWb: { value: C3(1, 1.86, 3.9) }, uG: { value: new THREE.Vector2(2.0, 0.74) } }; // how much the candles give, colour and strength of the night, time, dust in the air; the eye that gets used to candle light: its white, and how much it lifts the dark
const OCCHIO = 'uniform vec3 uWb; uniform vec2 uG; vec3 occhio(vec3 W, vec3 M){ vec3 L=W*uWb+M; float l=max(L.r,max(L.g,L.b))+1e-4; return L*uG.x*pow(l,uG.y-1.); }\n';
// ---------- pictures ----------
const foto = async (src, srgb, ripete) => { const im = new Image(); im.src = 'foto/villa_' + src + '.webp'; await im.decode(); const t = new THREE.Texture(im); if (srgb) t.colorSpace = THREE.SRGBColorSpace; if (ripete) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = LOW ? 2 : ripete ? 8 : 4; t.needsUpdate = true; return t; };
const TRAME = 'legno legno_c parquet scacchi marmo tappeto damasco lino pietra lastre piastrelle maiolica tagliere assi intonaco velluto libri quadri bagnate'.split(' '), ALTRE = { bagnate: 'lastre' }, T = {}; /* ALTRE: the same picture with another shine */ const trama = n => T[ALTRE[n] || n] ||= foto(ALTRE[n] || n, true, true).catch(e => { T[ALTRE[n] || n] = null; throw e; });
// how much each surface shines: seen from above, how blurred. Metals take the colour of what is around them
const RIF = { legno: [0.045, 0.42], legno_c: [0.04, 0.5], parquet: [0.05, 0.26], scacchi: [0.065, 0.06], marmo: [0.05, 0.16], lastre: [0.035, 0.5], piastrelle: [0.05, 0.16], maiolica: [0.05, 0.2], tagliere: [0.03, 0.55], liscio: [0.05, 0.22], vetro: [0.06, 0.02], metallo: [1, 0.2], bagnate: [0.30, 0.16], specchio: [1, 0.03] }, OMBRA = new Set(['tappeto', 'lino', 'parquet', 'scacchi', 'marmo', 'lastre', 'maiolica', 'tagliere', 'assi', 'legno', 'legno_c', 'opaco', 'pietra', 'intonaco', 'bagnate']);
const CALMA = { parquet: 0.5, lastre: 0.35, bagnate: 0.35, assi: 0.3, tappeto: 0.25 }; // the pictures of the roads, quieter: how much they go back to their mean colour
const VS = `attribute vec2 uvM; attribute vec2 uvL; attribute vec4 tin; attribute vec4 lu;
#ifdef RIP
 attribute vec4 aL;
#endif
uniform float uT; varying vec2 vU, vL; varying vec3 vC, vN, vW; varying vec4 vE; varying float vF;
#include <common>
#include <shadowmap_pars_vertex>
void main(){
 vU=uvM/1024.; vL=uvL; vC=tin.rgb*tin.rgb; vF=tin.a; vE=lu*lu;
 #ifdef RIP
  #ifndef LUCE
   vE=vec4(aL.rgb*vE.r,aL.a*vE.a)*4.;
  #endif
 #endif
 #include <beginnormal_vertex>
 #include <defaultnormal_vertex>
 #include <begin_vertex>
 #include <project_vertex>
 #include <worldpos_vertex>
 #include <shadowmap_vertex>
 vec4 w=vec4(transformed,1.);
 #ifdef USE_INSTANCING
  w=instanceMatrix*w;
 #endif
 w=modelMatrix*w; vW=w.xyz; vN=inverseTransformDirection(transformedNormal,viewMatrix);
 #ifdef FIAMMA
  { float f=fract(sin(dot(floor(w.xz*.5),vec2(12.9,78.2)))*43758.5)*6.28, k=vU.y*.8; gl_Position.xy+=vec2(sin(uT*7.+f)*.5+sin(uT*13.+f*3.)*.3,sin(uT*9.+f*2.)*.6)*projectionMatrix[1][1]*.10*k*k; }
 #endif
}`;
const FS = OCCHIO + `uniform sampler2D tA, tW, tM, tR; uniform float uW, uLW, uLM, uLF, uLG, uT, uHd, uCa; uniform vec3 uM, uHz, uBa, uBb, uPa; uniform vec2 uRif;
varying vec2 vU, vL; varying vec3 vC, vN, vW; varying vec4 vE; varying float vF;
#include <common>
#include <packing>
#include <lights_pars_begin>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
#include <dithering_pars_fragment>
#ifdef LUCIDO
vec3 stanza(vec3 R, float ro){ vec3 a=(uBb-vW)/R, b=(uBa-vW)/R, q=max(a,b); float t=max(0.,min(q.x,min(q.y,q.z))); vec3 D=normalize(vW+R*t-uPa); vec2 u=vec2(.5+atan(D.x,-D.z)*.1591549,asin(clamp(D.y,-1.,1.))*.3183099+.5); float l=ro*6.5, e=min(.24,exp2(l)/512.); u.y=clamp(u.y,e,1.-e)*.5; vec3 w=textureLod(tR,vec2(u.x,.5+u.y),l).rgb, m=textureLod(tR,u,l).rgb; return occhio(w*w*uLW*uW,m*m*uLM*uM); }
#endif
void main(){
 #ifdef LUCE
  vec3 c=vE.rgb*uLW*min(1.4,uW)+vE.a*uLM*uM;
  #ifdef FIAMMA
   c=mix(vec3(6.,2.6,.55),vec3(5.,4.,2.2),smoothstep(.2,1.2,vU.y))*uW*(.9+.1*sin(uT*11.+vW.x)); if(uW<.05) discard;
  #endif
  gl_FragColor=vec4(c,1.);
 #else
  vec3 a=vC; 
  #ifdef MAPPA
   a*=mix(texture2D(tA,vU).rgb,textureLod(tA,vU,7.).rgb,uCa);
  #endif
  vec3 w=texture2D(tW,vL).rgb; float m=texture2D(tM,vL).r; w=mix(vE.rgb*uLW,w*w*uLF,vF); m=mix(vE.a*uLM,m*m*uLG,vF);
  float o=1.;
  #ifdef OMBRA
   o=mix(.42,1.,getShadowMask());
  #endif
  vec3 L=occhio(w*uW,m*uM)*o; vec3 c=a*L; float al=1.;
  #ifdef LUCIDO
   vec3 n=normalize(vN), V=normalize(cameraPosition-vW); if(dot(n,V)<0.) n=-n; float f=pow(1.-max(0.,dot(n,V)),5.); vec3 r=stanza(reflect(-V,n),uRif.y);
   #ifdef METALLO
    c=a*(r*(.75+.6*f)+L*.16);
   #else
    float F=uRif.x+(1.-uRif.x)*f*(1.-uRif.y*.8); c=mix(c,r*mix(1.,o,.5),F);
    #ifdef VETRO
     al=clamp(.10+F*1.4+.35*f,0.,.9); c=r*(.35+F)+a*L*.12; c/=max(al,.12)*1.6;
    #endif
   #endif
  #endif
  gl_FragColor=vec4(c,al);
 #endif
 float d=distance(cameraPosition,vW); gl_FragColor.rgb=mix(gl_FragColor.rgb,uHz*(.25+.75*uW)+uHz.b*uM*.35,1.-exp(-d*uHd));
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 #include <dithering_fragment>
}`;
function materia(X, m, rip) {
  const D = {}, luce = m === 'luce' || m === 'fiamma', t = X.tr[m], U = Object.assign(THREE.UniformsUtils.clone(THREE.UniformsLib.lights), CU, X.u, { uRif: { value: new THREE.Vector2(...(RIF[m] || [0, 1])) }, uCa: { value: CALMA[m] || 0 } }); if (rip) D.RIP = 1; if (luce) { D.LUCE = 1; if (m === 'fiamma') D.FIAMMA = 1; } else { if (t) { D.MAPPA = 1; U.tA = { value: t }; } if (RIF[m] && (!LOW || m === 'metallo' || m === 'scacchi' || m === 'vetro' || m === 'specchio' || m === 'bagnate')) { D.LUCIDO = 1; if (m === 'metallo' || m === 'specchio') D.METALLO = 1; if (m === 'vetro') D.VETRO = 1; } if (OMBRA.has(m) && !rip) D.OMBRA = 1; }
  const q = new THREE.ShaderMaterial({ defines: D, uniforms: U, vertexShader: VS, fragmentShader: FS, lights: true, dithering: true, side: THREE.DoubleSide, transparent: m === 'vetro', depthWrite: m !== 'vetro' }); q.name = 'villa_' + m; return q; }
// ---------- a room ----------
const LATO = 128; let aloneT = null; const alone = () => { if (aloneT) return aloneT; const c = document.createElement('canvas'); c.width = c.height = LATO; const g = c.getContext('2d'), q = g.createRadialGradient(64, 64, 0, 64, 64, 64); for (const [a, b] of [[0, 1], [0.06, 0.62], [0.16, 0.30], [0.34, 0.11], [0.62, 0.03], [1, 0]]) q.addColorStop(a, `rgba(255,255,255,${b})`); g.fillStyle = q; g.fillRect(0, 0, LATO, LATO); aloneT = new THREE.CanvasTexture(c); return aloneT; };
const aloneM = () => new THREE.ShaderMaterial({ uniforms: { tH: { value: alone() }, uW: CU.uW, uT: CU.uT, uH: { value: 800 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, vertexShader: `attribute float aS; uniform float uT, uH; varying float vK; void main(){ vec4 p=modelViewMatrix*vec4(position,1.); float d=-p.z, f=fract(sin(dot(position.xz,vec2(12.9,78.2)))*43758.5)*6.28; vK=(.86+.10*sin(uT*8.+f)+.05*sin(uT*17.+f*2.))*smoothstep(1.,7.,d)*smoothstep(420.,200.,d); gl_Position=projectionMatrix*p; gl_Position.z-=.0006*gl_Position.w; gl_PointSize=min(uH*.16,uH*aS*projectionMatrix[1][1]*.5/d); }`,
  fragmentShader: `uniform sampler2D tH; uniform float uW; varying float vK; void main(){ float a=texture2D(tH,gl_PointCoord).a*vK*min(1.2,uW); gl_FragColor=vec4(vec3(1.,.56,.22)*a*.62,1.);\n#include <colorspace_fragment>\n }` });
const M4 = new THREE.Matrix4(), V = new THREE.Vector3();
export async function stanza(id, s) {
  const b = await (await fetch('modelli/villa_' + id + '.bin')).arrayBuffer(), L = new DataView(b).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, L))), n = h.n; let o = 4 + L; const pezzo = (A, k, byte) => { const q = new A(b, o, n * k); o += n * k * byte; return q; };
  const A = { position: new THREE.BufferAttribute(pezzo(Int16Array, 4, 2), 4, true), normal: new THREE.BufferAttribute(pezzo(Int8Array, 4, 1), 4, true), uvM: new THREE.BufferAttribute(pezzo(Int16Array, 2, 2), 2), uvL: new THREE.BufferAttribute(pezzo(Uint16Array, 2, 2), 2, true), tin: new THREE.BufferAttribute(pezzo(Uint8Array, 4, 1), 4, true), lu: new THREE.BufferAttribute(pezzo(Uint8Array, 4, 1), 4, true) }, I = new Uint32Array(b, o, h.i);
  const nomi = [...new Set(h.gruppi.map(g => g.m))], X = { id, h, s, tr: {}, u: { tW: { value: null }, tM: { value: null }, tR: { value: null }, uLW: { value: h.lw }, uLM: { value: h.lm }, uLF: { value: h.lf || h.lw }, uLG: { value: h.lg || h.lm } }, nodi: {}, rip: {}, G: new THREE.Group(), mat: [] };
  const [tw, tm, tr] = await Promise.all([foto(id + '_l'), foto(id + '_m'), foto(id + '_r'), ...nomi.filter(m => TRAME.includes(m)).map(async m => { try { X.tr[m] = await trama(m); } catch { X.tr[m] = null; } })]); for (const t of [tw, tm, tr]) t.userData.mia = true; tr.wrapS = THREE.RepeatWrapping; X.u.tW.value = tw; X.u.tM.value = tm; X.u.tR.value = tr; X.foto = [tw, tm, tr];
  const B = h.box; X.u.uBa = { value: new THREE.Vector3(B[0], B[1], B[2]) }; X.u.uBb = { value: new THREE.Vector3(B[3], B[4], B[5]) }; X.u.uPa = { value: new THREE.Vector3(...h.pano[0]) };
  const base = new THREE.Group(); base.position.set(...h.cen); base.scale.setScalar(h.scala); X.G.add(base); for (const k in h.nodi) { const g = new THREE.Group(); g.matrixAutoUpdate = false; g.matrix.fromArray(h.nodi[k]); const p = new THREE.Group(); p.add(g); /* p: what the game turns, in the frame of the hinge */ const q = new THREE.Group(); q.matrixAutoUpdate = false; q.matrix.fromArray(h.nodi[k]); const e = new THREE.Group(); q.add(e); X.G.add(q); X.nodi[k] = e; }
  const RI = {}; for (const r of h.rip) RI[r.nome] = { ...r, n: r.m.length }; const mats = {};
  for (const g of h.gruppi) { const q = new THREE.BufferGeometry(); for (const k in A) q.setAttribute(k, A[k]); q.setIndex(new THREE.BufferAttribute(I.subarray(g.da, g.da + g.n), 1)); const mk = g.m + (g.rip ? '*' : ''), m = mats[mk] ||= materia(X, g.m, !!g.rip); let ob;
    if (g.rip) { const r = RI[g.rip]; if (!r.aL) { r.aL = new THREE.InstancedBufferAttribute(new Float32Array(r.l.flat()), 4); r.M = r.m.map(a => M4.clone().set(a[0], a[3], a[6], a[9], a[1], a[4], a[7], a[10], a[2], a[5], a[8], a[11], 0, 0, 0, 1)); } q.setAttribute('aL', r.aL); ob = new THREE.InstancedMesh(q, m, r.n); r.M.forEach((a, i) => ob.setMatrixAt(i, M4.copy(a).scale(V.setScalar(h.scala)))); (X.rip[g.rip] ||= []).push(ob); X.G.add(ob); }
    else { ob = new THREE.Mesh(q, m); if (g.nodo) { ob.scale.setScalar(h.scala); X.nodi[g.nodo].add(ob); } else base.add(ob); }
    ob.frustumCulled = !!g.nodo && false; ob.receiveShadow = !!m.defines.OMBRA; ob.userData.vivo = ob.userData.keep = ob.userData.mia = true; if (g.m === 'vetro') ob.renderOrder = 3; }
  if (h.fuochi?.length) { const g = new THREE.BufferGeometry(), F = h.fuochi; g.setAttribute('position', new THREE.Float32BufferAttribute(F.flatMap(f => f.slice(0, 3)), 3)); g.setAttribute('aS', new THREE.Float32BufferAttribute(F.map(f => f[3] || 7), 1)); X.al = new THREE.Points(g, aloneM()); X.al.frustumCulled = false; X.al.renderOrder = 4; X.al.userData.mia = X.al.userData.keep = true; X.G.add(X.al); }
  X.G.name = 'villa_' + id; return X; }
// what the shiny things of the karts see: the picture of the room, made into a light all around
let pm = null; const cieloM = new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: { tR: { value: null }, uLW: { value: 1 }, uLM: { value: 1 }, uWb: CU.uWb, uG: CU.uG }, vertexShader: 'varying vec3 vD; void main(){ vD=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: OCCHIO + 'uniform sampler2D tR; uniform float uLW, uLM; varying vec3 vD; void main(){ vec3 D=normalize(vD); vec2 u=vec2(.5+atan(D.x,-D.z)*.1591549,clamp(asin(clamp(D.y,-1.,1.))*.3183099+.5,.01,.99)*.5); vec3 w=textureLod(tR,vec2(u.x,.5+u.y),2.).rgb, m=textureLod(tR,u,2.).rgb; gl_FragColor=vec4(occhio(w*w*uLW,m*m*uLM*vec3(.5,.7,1.)),1.); }' });
export function riflessi(X) { if (X.env) return X.env.texture; pm ||= new THREE.PMREMGenerator(renderer); cieloM.uniforms.tR.value = X.u.tR.value; cieloM.uniforms.uLW.value = X.h.lw; cieloM.uniforms.uLM.value = X.h.lm; const sc = new THREE.Scene(), o = new THREE.Mesh(new THREE.SphereGeometry(10, 32, 20), cieloM); sc.add(o); X.env = pm.fromScene(sc, 0, 0.1, 40); o.geometry.dispose(); return X.env.texture; }
export function via(X) { libera(X.G); for (const t of X.foto) t.dispose(); X.env?.dispose(); X.env = null; }
// ---------- the light for the karts: six faces every few metres of road ----------
const Q = Array.from({ length: 6 }, () => [0, 0, 0, 0]);
export function luceQui(X, s, O) { const S = X.h.sonde, n = S.length; if (!n) return; const f = Math.max(0, Math.min(n - 1.001, (s - X.h.sa) / X.h.sp)), i = Math.floor(f), k = f - i, a = S[i], b = S[Math.min(n - 1, i + 1)], w = CU.uW.value, m = CU.uM.value; for (let q = 0; q < 6; q++) { const e = (a[q * 4 + 3] * (1 - k) + b[q * 4 + 3] * k); for (let c = 0; c < 3; c++) Q[q][c] = (a[q * 4 + c] * (1 - k) + b[q * 4 + c] * k) * w * (c ? c > 1 ? CU.uWb.value.b : CU.uWb.value.g : CU.uWb.value.r) + e * (c ? c > 1 ? m.b : m.g : m.r); Q[q][3] = Q[q][0] * 0.3 + Q[q][1] * 0.59 + Q[q][2] * 0.11; }
  { const g = CU.uG.value; let l = 0; for (let q = 0; q < 6; q++) l += Math.max(Q[q][0], Q[q][1], Q[q][2]) / 6; const e = g.x * Math.pow(l + 1e-4, g.y - 1); for (let q = 0; q < 6; q++) for (let c = 0; c < 4; c++) Q[q][c] *= e; }
  const l = c => (Q[0][c] + Q[1][c] + Q[4][c] + Q[5][c]) / 4, su = Q[2], giu = Q[3]; O.h.setRGB(su[0] * 0.5 + l(0) * 0.5, su[1] * 0.5 + l(1) * 0.5, su[2] * 0.5 + l(2) * 0.5); O.g.setRGB(giu[0] * 0.55 + l(0) * 0.35, giu[1] * 0.55 + l(1) * 0.35, giu[2] * 0.55 + l(2) * 0.35); O.sun.setRGB(su[0] * 0.5 + l(0) * 0.25, su[1] * 0.5 + l(1) * 0.25, su[2] * 0.5 + l(2) * 0.25);
  O.dir.set(Q[0][3] - Q[1][3], 0, Q[4][3] - Q[5][3]); const e = Math.max(1e-4, su[3] + l(3)); O.dir.multiplyScalar(1 / e); O.dir.y = 1.25; O.dir.normalize(); return O; }
