// The rooms of the course "villa": they come ready made and already lit from art/blender/villa (modelli/villa_<room>.json, folded: sacco.js + two sheets of light and one picture of the room for whatever shines).
// The light of candles and lamps (warm) and the light of the storm behind the windows (cold) are kept apart: the game can blow out all the candles, or light up the night with a flash.
// Here: how a room is read, its surfaces, the light it gives to the karts, the glow round the flames, how it leaves the memory.
import * as THREE from 'three';
import { renderer, isMobile, GFX, libera, SCENE } from './core.js';
import { sacco } from './sacco.js'; import { inAlbum, daAlbum } from './album.js';
import { semeDi, segnaposto } from './lesto.js';
import { personeLoad, ritrattiT } from './persone.js';
const LOW = GFX === 'risparmio', PI = Math.PI, C3 = (r = 0, g = 0, b = 0) => new THREE.Color(r, g, b);
export const CU = { uAl: { value: 0 }, /* the dawn behind the panes, 0..1 */ uW: { value: 1 }, uM: { value: C3(0.27, 0.38, 0.56) }, uT: { value: 0 }, uHz: { value: C3(0.02, 0.016, 0.014) }, uHd: { value: 0.0009 }, uWb: { value: C3(1, 1.86, 3.9) }, uG: { value: new THREE.Vector2(1.55, 0.66) }, uS: { value: 0.58 }, uF: { value: C3(0.007, 0.012, 0.026) } }; // how much the candles give, colour and strength of the night, time, dust in the air; the eye that gets used to candle light: its white, how much it lifts the dark, how much colour of the light it still sees (light that has bounced on red carpets and orange wood), and the cold breath of the night in every shadow, so that the flames look warm
const OCCHIO = 'uniform vec3 uWb, uF; uniform vec2 uG; uniform float uS; vec3 occhio(vec3 W, vec3 M){ vec3 L=W*uWb+M; L=mix(vec3(dot(L,vec3(.3,.59,.11))),L,uS)+uF; float l=max(L.r,max(L.g,L.b))+1e-4; return L*uG.x*pow(l,uG.y-1.); }\n';
// ---------- pictures ----------
// a picture opened by the browser away from the race goes to the card in a few milliseconds; one of the page would be opened there and then. (Not every telephone turns it over when asked: tried once on two points)
let gira_ = null; const OP = { imageOrientation: 'flipY', premultiplyAlpha: 'none', colorSpaceConversion: 'none' }, girate = () => gira_ ||= (async () => { try { const c = document.createElement('canvas'); c.width = 1; c.height = 2; const g = c.getContext('2d', { willReadFrequently: true }); g.fillStyle = '#f00'; g.fillRect(0, 0, 1, 1); g.fillStyle = '#00f'; g.fillRect(0, 1, 1, 1); const m = await createImageBitmap(await new Promise(ok => c.toBlob(ok)), OP); g.drawImage(m, 0, 0); const d = g.getImageData(0, 0, 1, 1).data; return d[2] > 200 && d[0] < 60; } catch { return false; } })();
const apri = async n => { const u = 'foto/' + n + '.webp'; let b = null; if (inAlbum(n)) b = await daAlbum(n); if (await girate()) try { if (!b) { const r = await fetch(u); if (r.ok) b = await r.blob(); } if (b) return await createImageBitmap(b, OP); } catch { /* the old way */ } const im = new Image(), v = b ? URL.createObjectURL(b) : u; im.src = v; try { await im.decode(); } finally { if (b) URL.revokeObjectURL(v); } return im; };
// (a picture already turned over; once on the card its sheet is not needed here any more and is given back. So when another course frees the card (sgombera in game.js) it has nothing left to be sent again from: it is opened once more, at once if a room is using it, otherwise when a room asks for it)
const VIVE = new Set(), usata = t => { for (const X of VIVE) if (X.notte === t || X.foto?.includes(t) || Object.values(X.tr).includes(t) || Object.values(X.ri).includes(t)) return true; return false; };
const riempi = (t, im) => { t.image = im; t.flipY = !im.close; t.onUpdate = im.close ? () => { im.close(); t.onUpdate = null; } : null; t.userData.vuota = false; t.needsUpdate = true; return t; }, riapri = t => t.userData.torna ||= apri('villa_' + t.userData.src).then(im => riempi(t, im)).finally(() => { t.userData.torna = null; }), intera = t => t.userData.vuota ? riapri(t) : t;
const foto = async (src, srgb, ripete) => { const t = riempi(new THREE.Texture(), await apri('villa_' + src)); t.userData.src = src; t.addEventListener('dispose', () => { if (!t.image?.close || t.onUpdate) return; t.userData.vuota = true; if (usata(t)) riapri(t).catch(() => { }); }); if (srgb) t.colorSpace = THREE.SRGBColorSpace; if (ripete) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = LOW ? 2 : ripete ? 8 : 4; return t; };
const TRAME = 'legno legno_c parquet scacchi marmo tappeto damasco lino pietra lastre piastrelle maiolica tagliere assi intonaco velluto libri quadri bagnate tappeto_b'.split(' '), ALTRE = { bagnate: 'lastre', tappeto_b: 'tappeto' }, T = {}; /* ALTRE: the same picture with another shine */ const trama = n => (T[ALTRE[n] || n] ||= foto(ALTRE[n] || n, true, true).catch(e => { T[ALTRE[n] || n] = null; throw e; })).then(intera);
// the floors and the stone of the cellar (art/blender/pavimenti.py) are photographs of things as big as they are: the picture comes back so many times in the space the rooms gave it. Of those that shine there is the relief too (which way each
// block of the parquet looks, and where the varnish is gone): what is mirrored in them breaks from one to the next
const PASSI = { parquet: 3, assi: 3, lastre: 4, bagnate: 4, scacchi: 2, pietra: 2, tagliere: 2, marmo: 3 }, RILIEVI = { parquet: 0.5, scacchi: 0.45, lastre: 1.0, bagnate: 0.9 }, R_ = {}; const rilievo = n => (R_[ALTRE[n] || n] ||= foto((ALTRE[n] || n) + '_r', false, true).catch(e => { R_[ALTRE[n] || n] = null; throw e; })).then(intera);
// how much each surface shines: seen from above, how blurred. Metals take the colour of what is around them
const RIF = { legno: [0.045, 0.42], legno_c: [0.04, 0.5], parquet: [0.065, 0.13], scacchi: [0.065, 0.06], marmo: [0.05, 0.16], lastre: [0.035, 0.5], piastrelle: [0.05, 0.16], maiolica: [0.05, 0.2], tagliere: [0.03, 0.55], liscio: [0.05, 0.22], vetro: [0.06, 0.02], metallo: [1, 0.2], acciaio: [1, 0.46], bagnate: [0.30, 0.16], specchio: [1, 0.03] }, OMBRA = new Set(['tappeto', 'tappeto_b', 'lino', 'parquet', 'scacchi', 'marmo', 'lastre', 'maiolica', 'tagliere', 'assi', 'legno', 'legno_c', 'opaco', 'pietra', 'intonaco', 'bagnate']);
// the panes of the windows: the night all around the villa (foto/villa_notte.webp: above, the moon behind the clouds; below, the same clouds when lightning is in them), seen through the drops that run down
const NOTTE = `uniform sampler2D tN;
float ca(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
vec3 gocce(vec2 p, float T){ vec3 o=vec3(0.);
 for(int i=0;i<2;i++){ float f=float(i), w=1.9-.7*f; float x=p.x/w+f*.37, c=floor(x), r=ca(vec2(c,f+3.)), y=p.y+T*(1.6+4.*r)+.9*sin(T*(.7+r)+r*40.)+r*170., H=15.+9.*r, k=floor(y/H), e=ca(vec2(c+k*17.,f)); vec2 q=vec2((x-c-.5-(e-.5)*.5)*w-.10*sin(y*.9+e*9.),y-(k+.25+.4*e)*H); float R=.34+.20*e;
  float a=1.-smoothstep(R*.55,R,length(q*vec2(1.,.78))), s=(1.-smoothstep(.05,.17,abs(q.x)))*step(0.,q.y)*(1.-smoothstep(0.,H*.62,q.y)); o.xy-=q/R*a*.55+vec2(q.x*2.2,0.)*s*(1.-a); o.z+=a*.5+s*.16; }
 vec2 g=p*.85, c=floor(g); float r=ca(c); vec2 q=g-c-.5-(vec2(r,ca(c+9.))-.5)*.6; float a=(1.-smoothstep(.08,.10+.14*r,length(q)))*step(.35,r); o.xy-=q*3.*a; o.z+=a*.3; return o; }
`;
const CALMA = { parquet: 0.15, lastre: 0.12, bagnate: 0.12, assi: 0.12, tappeto: 0.45, tappeto_b: 0.55 }; // the pictures of the roads, quieter: how much they go back to their mean colour
const VS = `attribute vec2 uvM; attribute vec2 uvL; attribute vec4 tin; attribute vec4 lu;
#ifdef RIP
 attribute vec4 aL;
#endif
uniform float uT, uPi; varying vec2 vU, vL; varying vec3 vC, vN, vW; varying vec4 vE; varying float vF;
#include <common>
#include <shadowmap_pars_vertex>
void main(){
 vU=uvM/1024.*uPi; vL=uvL; vC=tin.rgb*tin.rgb; vF=tin.a; vE=lu*lu;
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
const FS = '#ifdef NOTTE\n' + NOTTE + '#endif\n' + OCCHIO + `uniform sampler2D tA, tB, tW, tM, tR; uniform float uFo, uW, uLW, uLM, uLF, uLG, uT, uHd, uCa, uAl; uniform vec3 uM, uHz, uBa, uBb, uPa; uniform vec2 uRif;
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
  #ifdef NOTTE
   { vec3 V=normalize(vW-cameraPosition), n=normalize(vN); if(dot(n,V)>0.) n=-n; vec3 a=normalize(vec3(n.z,0.,-n.x)), g=gocce(vec2(dot(vW,a),vW.y),uT)*(1.-smoothstep(70.,190.,distance(cameraPosition,vW))), D=normalize(V+a*g.x*.5+vec3(0.,g.y*.5,0.)); vec2 u=vec2(.5+atan(D.x,-D.z)*.1591549,clamp((asin(clamp(D.y,-1.,1.))+.2443)*.6366,.004,.996)*.5); float q=textureLod(tN,vec2(u.x,u.y+.5),0.).r, l=textureLod(tN,u,0.).r, f=max(0.,uM.b/.56-1.)*.182;
    c=(q*q*1.8*vec3(.27,.38,.56)*mix(1.5,.95,min(1.,uW))+l*l*1.8*f*vec3(.95,1.2,1.5))*(1.+g.z*.6);
    if(uAl>0.){ float ci=smoothstep(.16,.42,q), al=clamp(D.y*1.7,0.,1.); vec3 z=mix(vec3(1.25,.62,.30),mix(vec3(1.05,.72,.62),vec3(.42,.58,.92),smoothstep(.25,.9,al)),smoothstep(0.,.32,al)); c=mix(c,z*(.10+1.15*ci*(.55+.8*q))*(1.+g.z*.6),uAl); }
    #ifdef LUCIDO
     float F=.045+.8*pow(1.-abs(dot(n,V)),5.); c=mix(c,stanza(reflect(V,n),.12),F);
    #endif
   }
  #endif
  gl_FragColor=vec4(c,1.);
 #else
  vec3 a=vC; 
  #ifdef MAPPA
   #ifdef NODI
    // the runner: near the eye every dot of its picture is a knot of wool, a little lighter or darker than the next, dark where two of them meet
    vec2 Dn=vec2(1024.,512.), qn=vU*Dn; float zn=1.-smoothstep(.28,.80,max(length(dFdx(qn)),length(dFdy(qn)))), fila=.5*mod(floor(qn.y),2.); qn.x+=fila; vec2 cn=floor(qn), fn=qn-cn-.5; float hn=fract(sin(dot(mod(cn,Dn),vec2(12.9898,78.233)))*43758.5453);
    vec3 fi=texture2D(tA,vU).rgb; if(zn>0.) fi=textureLod(tA,mix(vU,(cn+.5-vec2(fila,0.))/Dn,zn),0.).rgb; fi*=(1.+zn*((hn-.5)*.40+.14-dot(fn,fn)*1.05+fn.y*.30));
   #else
    vec3 fi=texture2D(tA,vU).rgb;
   #endif
   #ifdef CALMO
    fi=mix(fi,textureLod(tA,vU,7.).rgb,uCa);
   #endif
   #ifdef BLU
    fi=fi.bgr;
   #endif
   a*=fi;
  #endif
  vec3 w=texture2D(tW,vL).rgb; float m=texture2D(tM,vL).r; w=mix(vE.rgb*uLW,w*w*uLF,vF); m=mix(vE.a*uLM,m*m*uLG,vF);
  float o=1.;
  #ifdef OMBRA
   { float su=normalize(vN).y; if(su>.25) o=mix(1.,mix(.42,1.,getShadowMask()),smoothstep(.25,.6,su)); } // the light of the lamps falls from above: a wall is along it, no shadow of the karts there
  #endif
  vec3 L=occhio(w*uW,m*uM)*o; vec3 c=a*L; float al=1.;
  #ifdef NODI
   { float g=1.-abs(dot(normalize(vN),normalize(cameraPosition-vW))); c+=a*L*(.75*g*g*g-.10); } // the pile: seen from low down it is lighter
  #endif
  #ifdef LUCIDO
   vec3 n=normalize(vN), V=normalize(cameraPosition-vW); if(dot(n,V)<0.) n=-n; float luc=1.;
   #ifdef RILIEVO
    { vec3 ri=texture2D(tB,vU).rgb, q1=dFdx(vW), q2=dFdy(vW); vec2 s1=dFdx(vU), s2=dFdy(vU); float de=s1.x*s2.y-s2.x*s1.y; if(de*de>0.){ vec3 tx=(q1*s2.y-q2*s1.y)*sign(de), ty=(q2*s1.x-q1*s2.x)*sign(de); n=normalize(n+(tx*inversesqrt(dot(tx,tx)+1e-20)*(ri.x-.5)+ty*inversesqrt(dot(ty,ty)+1e-20)*(ri.y-.5))*uFo*(1.-.85*smoothstep(.0008,.0032,max(length(s1),length(s2))))); } luc=ri.z; }
   #endif
   float f=pow(1.-max(0.,dot(n,V)),5.);
   #ifdef METALLO
    vec3 r=stanza(reflect(-V,n),uRif.y); c=a*(r*(.75+.6*f)+L*.16);
   #elif defined(PIGRO)
    float F=(uRif.x+(1.-uRif.x)*f*(1.-uRif.y*.8))*luc; if(F>.055) c=mix(c,stanza(reflect(-V,n),uRif.y)*mix(1.,o,.5),F*smoothstep(.055,.085,F));
   #else
    vec3 r=stanza(reflect(-V,n),uRif.y); float F=(uRif.x+(1.-uRif.x)*f*(1.-uRif.y*.8))*luc; c=mix(c,r*mix(1.,o,.5),F);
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
// Where two rooms share a wall, and where a board lies in the plane of the plaster, two surfaces are in the same place and the picture would jump from one to the other: here is who stays behind. The room the eye is in comes before all the others
const DIETRO = { bagnate: 3.5, intonaco: 3.5, damasco: 3.5, piastrelle: 3.2, maiolica: 3.2, scacchi: 3.5, parquet: 3.5, assi: 2.6, lastre: 2.2, pietra: 1.6, legno: 0.9, opaco: 0.5 };
export function davanti(X, qui) { if (X.qui === qui) return; X.qui = qui; for (const k in X.mats) { const m = X.mats[k], r = (DIETRO[k.replace('*', '')] || 0) + (qui ? 0 : 4); m.polygonOffset = r > 0; m.polygonOffsetFactor = r * 0.6; m.polygonOffsetUnits = r * 6; } }
function materia(X, m, rip) {
  const D = {}, luce = m === 'luce' || m === 'fiamma' || m === 'notte', t = X.tr[m], U = Object.assign(THREE.UniformsUtils.clone(THREE.UniformsLib.lights), CU, X.u, { uRif: { value: new THREE.Vector2(...(RIF[m] || [0, 1])) }, uCa: { value: CALMA[m] || 0 }, uPi: { value: PASSI[m] || 1 } }); if (rip) D.RIP = 1; if (luce) { D.LUCE = 1; if (m === 'fiamma') D.FIAMMA = 1; if (m === 'notte') { D.NOTTE = 1; if (!LOW) D.LUCIDO = 1; U.tN = { value: X.notte }; } } else { if (t) { D.MAPPA = 1; if (CALMA[m]) D.CALMO = 1; if (m === 'tappeto_b') D.BLU = 1; if (m === 'tappeto' || m === 'tappeto_b') D.NODI = 1; U.tA = { value: t }; } if (RIF[m] && (!LOW || m === 'metallo' || m === 'acciaio' || m === 'scacchi' || m === 'vetro' || m === 'specchio' || m === 'bagnate')) { D.LUCIDO = 1; if (m === 'metallo' || m === 'acciaio' || m === 'specchio') D.METALLO = 1; if (m === 'vetro') D.VETRO = 1; if (!D.METALLO && !D.VETRO && RIF[m][0] < 0.06) D.PIGRO = 1; if (X.ri[m] && !LOW) { D.RILIEVO = 1; U.tB = { value: X.ri[m] }; U.uFo = { value: RILIEVI[m] }; } } if (OMBRA.has(m) && !rip) D.OMBRA = 1; }
  const q = new THREE.ShaderMaterial({ defines: D, uniforms: U, vertexShader: VS, fragmentShader: FS, lights: true, dithering: true, side: THREE.DoubleSide, transparent: m === 'vetro', depthWrite: m !== 'vetro' }); q.name = 'villa_' + m; return q; }
// what the rooms ahead are made of is worked out by the card before the start (which of these are needed is written in semi_tavola.js)
semeDi(102, () => { const X = { tr: Object.fromEntries(TRAME.map(m => [m, segnaposto])), ri: Object.fromEntries(Object.keys(RILIEVI).map(m => [m, segnaposto])), notte: segnaposto, u: { tW: { value: segnaposto }, tM: { value: segnaposto }, tR: { value: segnaposto }, uLW: { value: 1 }, uLM: { value: 1 }, uLF: { value: 1 }, uLG: { value: 1 }, uBa: { value: new THREE.Vector3() }, uBb: { value: new THREE.Vector3() }, uPa: { value: new THREE.Vector3() } } }; return [aloneM(), ...[...new Set([...TRAME, ...Object.keys(RIF), 'opaco', 'luce', 'fiamma', 'notte'])].flatMap(m => [materia(X, m, false), materia(X, m, true)])]; });
// ---------- what stands in rows (plates, chairs, candlesticks, columns) is drawn only where the eye can reach it: looked at again when the kart has gone on a few metres or has turned ----------
const FONDO = { intonaco: 1.2, damasco: 1.2, quadri: 1.2, assi: 1.2, parquet: 1.4, scacchi: 1.4, lastre: 1.4, bagnate: 1.4, tappeto: 1.3, tappeto_b: 1.3, piastrelle: 1.4, maiolica: 1.4, pietra: 1.4 }, FERMI = new Set(['lampadario', 'finestra']); /* (villa_vita.js moves the first ones and paints the train on the others) */
function schiera(r, obs, scala) { const im = obs[0].instanceMatrix, n = r.n, M0 = im.array.slice(), L0 = r.aL.array.slice(), c = new Float32Array(n * 4), S = new THREE.Sphere(), B = new THREE.Box3(), v = new THREE.Vector3(); let x0 = 1e9, y0 = 1e9, z0 = 1e9, x1 = -1e9, y1 = -1e9, z1 = -1e9; for (const o of obs) { const A = o.geometry.attributes.position.array, I = o.geometry.index.array; for (let i = 0; i < I.length; i++) { const k = I[i] * 4, x = A[k], y = A[k + 1], z = A[k + 2]; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; if (z < z0) z0 = z; if (z > z1) z1 = z; } if (o.instanceMatrix !== im) o.instanceMatrix = im; } B.min.set(x0, y0, z0).divideScalar(32767); B.max.set(x1, y1, z1).divideScalar(32767);
  B.getBoundingSphere(S); const m = new THREE.Matrix4(); for (let i = 0; i < n; i++) { m.fromArray(M0, i * 16); v.copy(S.center).applyMatrix4(m).toArray(c, i * 4); c[i * 4 + 3] = S.radius * m.getMaxScaleOnAxis(); } im.setUsage(THREE.DynamicDrawUsage); r.aL.setUsage(THREE.DynamicDrawUsage); return { obs, im, aL: r.aL, M0, L0, c, n }; }
const FR = new THREE.Frustum(), PV = new THREE.Matrix4(), GU = new THREE.Vector3();
export function sguardo(X, cam, T) { const q = X.visto ||= { p: new THREE.Vector3(1e9, 0, 0), d: new THREE.Vector3(), t: -9 }; cam.getWorldDirection(GU); if (Math.abs(T - q.t) < 0.4 && q.p.distanceToSquared(cam.position) < 16 && GU.dot(q.d) > 0.9985) return; q.t = T; q.p.copy(cam.position); q.d.copy(GU); FR.setFromProjectionMatrix(PV.multiplyMatrices(cam.projectionMatrix, PV.copy(cam.matrixWorld).invert())); const P = FR.planes;
  for (const f of X.file) { let k = 0; const { c, M0, L0 } = f, A = f.im.array, B = f.aL.array; for (let i = 0; i < f.n; i++) { const x = c[i * 4], y = c[i * 4 + 1], z = c[i * 4 + 2], g = c[i * 4 + 3] + 5 + 0.06 * Math.hypot(x - q.p.x, y - q.p.y, z - q.p.z); let via = false; for (let j = 0; j < 6 && !via; j++) { const n = P[j].normal; via = n.x * x + n.y * y + n.z * z + P[j].constant < -g; } if (via) continue; if (k !== i || f.sporca) { A.set(M0.subarray(i * 16, i * 16 + 16), k * 16); B.set(L0.subarray(i * 4, i * 4 + 4), k * 4); } k++; }
    f.sporca = true; for (const o of f.obs) o.count = k; for (const a of [f.im, f.aL]) if (k) { a.clearUpdateRanges(); a.addUpdateRange(0, k * a.itemSize); a.needsUpdate = true; } } }
// ---------- a room ----------
const LATO = 128; let aloneT = null; const alone = () => { if (aloneT) return aloneT; const c = document.createElement('canvas'); c.width = c.height = LATO; const g = c.getContext('2d'), q = g.createRadialGradient(64, 64, 0, 64, 64, 64); for (const [a, b] of [[0, 1], [0.06, 0.62], [0.16, 0.30], [0.34, 0.11], [0.62, 0.03], [1, 0]]) q.addColorStop(a, `rgba(255,255,255,${b})`); g.fillStyle = q; g.fillRect(0, 0, LATO, LATO); aloneT = new THREE.CanvasTexture(c); return aloneT; };
const aloneM = () => new THREE.ShaderMaterial({ uniforms: { tH: { value: alone() }, uW: CU.uW, uT: CU.uT, uH: { value: 800 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, vertexShader: `attribute float aS; uniform float uT, uH; varying float vK; void main(){ vec4 p=modelViewMatrix*vec4(position,1.); float d=-p.z, f=fract(sin(dot(position.xz,vec2(12.9,78.2)))*43758.5)*6.28; vK=(.86+.10*sin(uT*8.+f)+.05*sin(uT*17.+f*2.))*smoothstep(1.,7.,d)*smoothstep(420.,200.,d); gl_Position=projectionMatrix*p; gl_Position.z-=.0006*gl_Position.w; gl_PointSize=min(uH*.16,uH*aS*projectionMatrix[1][1]*.5/d); }`,
  fragmentShader: `uniform sampler2D tH; uniform float uW; varying float vK; void main(){ float a=texture2D(tH,gl_PointCoord).a*vK*min(1.2,uW); gl_FragColor=vec4(vec3(1.,.56,.22)*a*.62,1.);\n#include <colorspace_fragment>\n }` });
const M4 = new THREE.Matrix4(), V = new THREE.Vector3(); let nt = null; const fuori = () => (nt ||= foto('notte').then(t => { t.format = THREE.RedFormat; t.wrapS = THREE.RepeatWrapping; t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; t.anisotropy = 1; return t; }).catch(e => { nt = null; throw e; })).then(intera); // one night for the whole house
// (a room is put together a few milliseconds at a time: it is six hundred metres ahead)
let t0_ = 0; const fiato = async (ms = 3) => { if (performance.now() - t0_ > ms) { await new Promise(ok => setTimeout(ok, 0)); t0_ = performance.now(); } }, TUTTA = new THREE.Sphere(new THREE.Vector3(), 1.75); /* (the pieces share the points of the whole room: asked for its own sphere, each would go through all of them) */
export async function stanza(id, s) {
  const b = await sacco('villa_' + id), L = new DataView(b).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, L))), n = h.n; let o = 4 + L; const pezzo = (A, k, byte) => { const q = new A(b, o, n * k); o += n * k * byte; return q; };
  const A = { position: new THREE.BufferAttribute(pezzo(Int16Array, 4, 2), 4, true), normal: new THREE.BufferAttribute(pezzo(Int8Array, 4, 1), 4, true), uvM: new THREE.BufferAttribute(pezzo(Int16Array, 2, 2), 2), uvL: new THREE.BufferAttribute(pezzo(Uint16Array, 2, 2), 2, true), tin: new THREE.BufferAttribute(pezzo(Uint8Array, 4, 1), 4, true), lu: new THREE.BufferAttribute(pezzo(Uint8Array, 4, 1), 4, true) }, I = new Uint32Array(b, o, h.i);
  const nomi = [...new Set(h.gruppi.map(g => g.m))], X = { id, h, s, tr: {}, ri: {}, u: { tW: { value: null }, tM: { value: null }, tR: { value: null }, uLW: { value: h.lw }, uLM: { value: h.lm }, uLF: { value: h.lf || h.lw }, uLG: { value: h.lg || h.lm } }, nodi: {}, rip: {}, G: new THREE.Group(), mat: [] }; VIVE.add(X);
  const [tw, tm, tr, tn] = await Promise.all([foto(id + '_l'), foto(id + '_m'), foto(id + '_r'), nomi.includes('notte') ? fuori() : null, ...nomi.filter(m => TRAME.includes(m)).map(async m => { try { X.tr[m] = await (m === 'quadri' && id === 'biblioteca' ? personeLoad().then(ritrattiT) /* on the detective's easel the six guests, no more the birds of the house */ : trama(m)); } catch { X.tr[m] = null; } }), ...(LOW ? [] : nomi.filter(m => RILIEVI[m])).map(async m => { try { X.ri[m] = await rilievo(m); } catch { X.ri[m] = null; } })]); for (const t of [tw, tm, tr]) t.userData.mia = true; tr.wrapS = THREE.RepeatWrapping; X.u.tW.value = tw; X.u.tM.value = tm; X.u.tR.value = tr; X.notte = tn; X.foto = [tw, tm, tr]; for (const t of [...X.foto, tn, ...Object.values(X.tr), ...Object.values(X.ri)]) if (t?.userData.vuota) riapri(t).catch(() => { }); /* (freed while the others were on their way) */
  const B = h.box; X.u.uBa = { value: new THREE.Vector3(B[0], B[1], B[2]) }; X.u.uBb = { value: new THREE.Vector3(B[3], B[4], B[5]) }; X.u.uPa = { value: new THREE.Vector3(...h.pano[0]) };
  const base = new THREE.Group(); base.position.set(...h.cen); base.scale.setScalar(h.scala); X.G.add(base); for (const k in h.nodi) { const g = new THREE.Group(); g.matrixAutoUpdate = false; g.matrix.fromArray(h.nodi[k]); const p = new THREE.Group(); p.add(g); /* p: what the game turns, in the frame of the hinge */ const q = new THREE.Group(); q.matrixAutoUpdate = false; q.matrix.fromArray(h.nodi[k]); const e = new THREE.Group(); q.add(e); X.G.add(q); X.nodi[k] = e; }
  const RI = {}; for (const r of h.rip) RI[r.nome] = { ...r, n: r.m.length }; const mats = {};
  for (const g of h.gruppi) { await fiato(); const q = new THREE.BufferGeometry(); q.boundingSphere = TUTTA; for (const k in A) q.setAttribute(k, A[k]); q.setIndex(new THREE.BufferAttribute(I.subarray(g.da, g.da + g.n), 1)); const mk = g.m + (g.rip ? '*' : ''), m = mats[mk] ||= materia(X, g.m, !!g.rip); let ob;
    if (g.rip) { const r = RI[g.rip]; if (!r.aL) { r.aL = new THREE.InstancedBufferAttribute(new Float32Array(r.l.flat()), 4); r.M = r.m.map(a => M4.clone().set(a[0], a[3], a[6], a[9], a[1], a[4], a[7], a[10], a[2], a[5], a[8], a[11], 0, 0, 0, 1)); } q.setAttribute('aL', r.aL); ob = new THREE.InstancedMesh(q, m, r.n); r.M.forEach((a, i) => ob.setMatrixAt(i, M4.copy(a).scale(V.setScalar(h.scala)))); (X.rip[g.rip] ||= []).push(ob); X.G.add(ob); }
    else { ob = new THREE.Mesh(q, m); if (g.nodo) { ob.scale.setScalar(h.scala); X.nodi[g.nodo].add(ob); } else base.add(ob); }
    ob.frustumCulled = !!g.nodo && false; ob.receiveShadow = !!m.defines.OMBRA; ob.userData.vivo = ob.userData.keep = ob.userData.mia = true; ob.renderOrder = g.m === 'vetro' ? 3 : g.m === 'notte' ? 2 : g.rip || g.nodo ? 0 : FONDO[g.m] || 1; }
  X.file = []; for (const r of h.rip) if (X.rip[r.nome] && !FERMI.has(r.nome)) { await fiato(); X.file.push(schiera(RI[r.nome], X.rip[r.nome], h.scala)); } await fiato(0);
  if (h.fuochi?.length) { const g = new THREE.BufferGeometry(), F = h.fuochi; g.setAttribute('position', new THREE.Float32BufferAttribute(F.flatMap(f => f.slice(0, 3)), 3)); g.setAttribute('aS', new THREE.Float32BufferAttribute(F.map(f => f[3] || 7), 1)); X.al = new THREE.Points(g, aloneM()); X.al.frustumCulled = false; X.al.renderOrder = 4; X.al.userData.mia = X.al.userData.keep = true; X.G.add(X.al); }
  X.G.name = 'villa_' + id; X.mats = mats; davanti(X, false); return X; }
// what the shiny things of the karts see: the picture of the room, made into a light all around
let pm = null; const cieloM = new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: { tR: { value: null }, uLW: { value: 1 }, uLM: { value: 1 }, uWb: CU.uWb, uG: CU.uG, uS: CU.uS, uF: CU.uF }, vertexShader: 'varying vec3 vD; void main(){ vD=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: OCCHIO + 'uniform sampler2D tR; uniform float uLW, uLM; varying vec3 vD; void main(){ vec3 D=normalize(vD); vec2 u=vec2(.5+atan(D.x,-D.z)*.1591549,clamp(asin(clamp(D.y,-1.,1.))*.3183099+.5,.01,.99)*.5); vec3 w=textureLod(tR,vec2(u.x,.5+u.y),2.).rgb, m=textureLod(tR,u,2.).rgb; gl_FragColor=vec4(occhio(w*w*uLW,m*m*uLM*vec3(.5,.7,1.)),1.); }' });
export function riflessi(X) { if (X.env) return X.env.texture; pm ||= new THREE.PMREMGenerator(renderer); cieloM.uniforms.tR.value = X.u.tR.value; cieloM.uniforms.uLW.value = X.h.lw; cieloM.uniforms.uLM.value = X.h.lm; const sc = new THREE.Scene(), o = new THREE.Mesh(new THREE.SphereGeometry(10, 32, 20), cieloM); sc.add(o); X.env = pm.fromScene(sc, 0, 0.1, 40); o.geometry.dispose(); return X.env.texture; }
export function via(X) { VIVE.delete(X); libera(X.G); for (const t of X.foto) t.dispose(); X.env?.dispose(); X.env = null; }
// ---------- the light for the karts: six faces every few metres of road ----------
const Q = Array.from({ length: 6 }, () => [0, 0, 0, 0]);
export function luceQui(X, s, O) { const S = X.h.sonde, n = S.length; if (!n) return; const f = Math.max(0, Math.min(n - 1.001, (s - X.h.sa) / X.h.sp)), i = Math.floor(f), k = f - i, a = S[i], b = S[Math.min(n - 1, i + 1)], w = CU.uW.value, m = CU.uM.value; for (let q = 0; q < 6; q++) { const e = (a[q * 4 + 3] * (1 - k) + b[q * 4 + 3] * k); for (let c = 0; c < 3; c++) Q[q][c] = (a[q * 4 + c] * (1 - k) + b[q * 4 + c] * k) * w * (c ? c > 1 ? CU.uWb.value.b : CU.uWb.value.g : CU.uWb.value.r) + e * (c ? c > 1 ? m.b : m.g : m.r); Q[q][3] = Q[q][0] * 0.3 + Q[q][1] * 0.59 + Q[q][2] * 0.11; for (let c = 0; c < 3; c++) Q[q][c] = Q[q][3] + (Q[q][c] - Q[q][3]) * CU.uS.value + (c ? c > 1 ? CU.uF.value.b : CU.uF.value.g : CU.uF.value.r); }
  { const g = CU.uG.value; let l = 0; for (let q = 0; q < 6; q++) l += Math.max(Q[q][0], Q[q][1], Q[q][2]) / 6; const e = g.x * Math.pow(l + 1e-4, g.y - 1); for (let q = 0; q < 6; q++) for (let c = 0; c < 4; c++) Q[q][c] *= e; }
  const l = c => (Q[0][c] + Q[1][c] + Q[4][c] + Q[5][c]) / 4, su = Q[2], giu = Q[3]; O.h.setRGB(su[0] * 0.5 + l(0) * 0.5, su[1] * 0.5 + l(1) * 0.5, su[2] * 0.5 + l(2) * 0.5); O.g.setRGB(giu[0] * 0.55 + l(0) * 0.35, giu[1] * 0.55 + l(1) * 0.35, giu[2] * 0.55 + l(2) * 0.35); O.sun.setRGB(su[0] * 0.5 + l(0) * 0.25, su[1] * 0.5 + l(1) * 0.25, su[2] * 0.5 + l(2) * 0.25);
  O.dir.set(Q[0][3] - Q[1][3], 0, Q[4][3] - Q[5][3]); const e = Math.max(1e-4, su[3] + l(3)); O.dir.multiplyScalar(1 / e); O.dir.y = 1.25; O.dir.normalize(); return O; }
