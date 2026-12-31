// The green wave of the city: beyond the aquarium the motorway runs down under a flyover. Three rows of traffic lights hang over the three lanes, all red: when the kart comes out of the tube a path of green ones lights up, one
// row after the other, and whoever drives under the green goes faster each time. A little drone flies ahead and films the kart, and the great wall of lamps beyond the flyover shows it live: at the third row four flashes go
// off and the picture stays there, printed, with the speed of that moment and the lights that were taken. (The numbers of the place are in LUCI; the ground and the houses are those of strade.js.)
import * as THREE from 'three';
import { worldAt, pathAt, roadY, clamp, lerp, sstep, GFX, isMobile, scene } from './core.js';
import { NOISE, timeU, nightU, haloMat, tex } from './strade.js';
import { PI, V, mx, cubo, tubo, filo, palla, unisci, barra, traliccio } from './mattoni.js';
import { bisM } from './bisarca.js';
import { aggiungi } from './salti_pista.js';
import { folla } from './metropolitana.js';
import { calopsita } from './calopsite.js';
import { semplifica } from './leggero.js';

const LOW = GFX === 'risparmio', LARGA = 8.3; // LARGA: from the middle of a lane to the next one
export const LUCI = { via: 3640, righe: [3706, 3743, 3780], foto: 3781, muro: 3902 };
const RI = LUCI.righe, W = 30, H = W * 9 / 16, Y0 = 7.6, YR = 7.37, YG = 5.13, ROSSO = [1.0, 0.10, 0.05], GIALLO = [1.0, 0.62, 0.06], VERDE = [0.10, 1.0, 0.42], FERRO = 0x7c8792, NERO = 0x14171c, BRUNO = 0x2a2e36;
aggiungi('semafori', 92, function* () {}); // (only to keep the stretch clear of the rows of millet)

// ---------- the lamps ----------
// one disc, 27 times: aC is its colour, aL how much it shines. Near by one sees the single little lamps, far away an even light
const lampM = new THREE.ShaderMaterial({ vertexShader: 'attribute vec3 aC; attribute float aL; varying vec2 vP; varying vec3 vC; varying float vL; void main(){ vP=position.xy*2.; vC=aC; vL=aL; gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.); }',
  fragmentShader: `varying vec2 vP; varying vec3 vC; varying float vL; void main(){ float r=length(vP); vec2 g=vP*5.2; g.x+=step(1.,mod(floor(g.y),2.))*.5; float led=smoothstep(.50,.16,length(fract(g)-.5)), vic=smoothstep(.30,.10,fwidth(g.y));
    vec3 off=vC*.030+vec3(.012)+.05*smoothstep(.35,.0,length(vP-vec2(-.35,.45))), on=mix(vC,vec3(1.),.42*exp(-r*r*2.6))*mix(1.,.50+.95*led,vic)*(1.22-.30*r*r); gl_FragColor=vec4(mix(off,on,vL)*smoothstep(1.02,.94,r),1.); }` });
const alM = new THREE.PointsMaterial({ map: haloMat.map, size: 7.5, vertexColors: true, sizeAttenuation: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false });

// ---------- a row: two posts, a light arch of steel, three sets of lamps ----------
const arco = x => 8.95 + 0.85 * (1 - (x / 16.3) ** 2);
function semaforo(L, x) { const y = (YR + YG) / 2, lastra = (w, h, r) => { const s = new THREE.Shape(), a = w / 2, b = h / 2; s.moveTo(-a + r, -b); s.lineTo(a - r, -b); s.quadraticCurveTo(a, -b, a, -b + r); s.lineTo(a, b - r); s.quadraticCurveTo(a, b, a - r, b); s.lineTo(-a + r, b); s.quadraticCurveTo(-a, b, -a, b - r); s.lineTo(-a, -b + r); s.quadraticCurveTo(-a, -b, -a + r, -b); return new THREE.ExtrudeGeometry(s, { depth: 0.06, bevelEnabled: false, curveSegments: 5 }); };
  L.push([lastra(2.02, 4.12, 0.34), mx(x, y, 0.02), 0xdfe5e8, 0.10], [lastra(1.90, 4.00, 0.30), mx(x, y, -0.02), NERO], [lastra(1.24, 3.50, 0.26), mx(x, y, -0.30, 1, 1, 5.2), 0x1a1e24], [cubo, mx(x, y, 0.32, 1.1, 3.3, 0.36), 0x1a1e24]);
  for (const v of [YR, y, YG]) for (const [r, dentro] of [[0.60, 0], [0.565, 1]]) { const g = new THREE.CylinderGeometry(r, r * 0.985, 0.62, 18, 1, true, PI * 0.40 - PI / 2, PI * 1.20).rotateX(PI / 2); if (dentro) { const i = g.index.array; for (let k = 0; k < i.length; k += 3) { const t = i[k]; i[k] = i[k + 1]; i[k + 1] = t; } const n = g.attributes.normal.array; for (let k = 0; k < n.length; k++) n[k] = -n[k]; } L.push([g, mx(x, v, -0.62), dentro ? 0x0c0e11 : 0x1c2026]); }
  L.push([tubo, mx(x, (8.25 + arco(x)) / 2, 0.1, 0.075, arco(x) - 8.25, 0.075), FERRO], [cubo, mx(x, 8.28, 0.1, 0.5, 0.12, 0.34), FERRO]); }
function rigaG() { const L = [], N = 18, P = (i, su) => { const x = lerp(-16.3, 16.3, i / N); return V(x, arco(x) + su, su ? 0.32 : 0); };
  for (const e of [-1, 1]) L.push([new THREE.CylinderGeometry(0.16, 0.27, 12.4, 14), mx(e * 16.3, 3.0, 0.1), FERRO], [cubo, mx(e * 15.95, -0.35, 0.1, 1.1, 0.5, 0.9), 0x565f69], [cubo, mx(e * 15.95, -2.2, 0.1, 1.1, 0.35, 0.7), 0x565f69], [tubo, mx(e * 16.3, 9.25, 0.1, 0.20, 0.22, 0.20), 0x565f69]);
  for (let i = 0; i < N; i++) { L.push(barra(P(i, 0), P(i + 1, 0), 0.085, FERRO, 0, filo), barra(P(i, 0.72), P(i + 1, 0.72), 0.085, FERRO, 0, filo), barra(P(i, i % 2 ? 0 : 0.72), P(i + 1, i % 2 ? 0.72 : 0), 0.045, FERRO, 0, filo)); }
  for (const x of [-LARGA, 0, LARGA]) semaforo(L, x); return unisci(L); }

// ---------- the wall ----------
// ten figures, "km/h" and "LIVE", in one strip of sixteen cells
const cifreT = tex(1024, 96, (g, w, h) => { g.clearRect(0, 0, w, h); g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; const f = p => { g.font = `italic 900 ${p}px Nunito, system-ui, "Arial Black", Arial, sans-serif`; }; f(86); for (let i = 0; i < 10; i++) g.fillText(String(i), i * 64 + 30, 53); f(46); g.fillText('km/h', 10 * 64 + 62, 62); f(56); g.fillText('LIVE', 12 * 64 + 74, 52); });
const vuota = new THREE.DataTexture(new Uint8Array([18, 14, 30, 255]), 1, 1); vuota.needsUpdate = true;
const tvU = { value: vuota }, muU = { value: 0 }, verdeU = { value: new THREE.Vector3(9, 9, 9) }, muroU = { tV: tvU, tN: { value: cifreT }, uT: timeU, uMu: muU, uF: { value: 0 }, uB: { value: 0 }, uZ: { value: 0 }, uOro: { value: 0 }, uD: { value: new THREE.Vector3(-1, -1, 0) }, uP: { value: new THREE.Vector3() } };
// uF: 0 live, 1 the printed picture; uB: the white of the flash; uZ: how long the print has been there; uOro: all three green; uD: the figures of the speed; uP: the lights taken (1), missed (-1), still to come (0)
const muroM = new THREE.ShaderMaterial({ uniforms: muroU, vertexShader: 'varying vec2 vU; void main(){ vU=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform sampler2D tV,tN; uniform float uT,uMu,uF,uB,uZ,uOro; uniform vec3 uD,uP; varying vec2 vU; const float A=16./9.;
  float segno(vec2 p,float k,float w){ vec2 c=vec2((k+clamp(p.x,0.,1.)*w)/16.,clamp(p.y,0.,1.)), d=vec2(w/16.,1.); float m=step(0.,p.x)*step(p.x,1.)*step(0.,p.y)*step(p.y,1.)*step(0.,k); return m*textureGrad(tN,c,dFdx(p)*d,dFdy(p)*d).a; }
  float numero(vec2 p,float h){ float w=h*(2./3.); return segno(p/vec2(w,h),uD.x,1.)+segno((p-vec2(w*.86,0.))/vec2(w,h),uD.y,1.)+segno((p-vec2(w*1.72,0.))/vec2(w,h),uD.z,1.)+segno((p-vec2(w*2.72,0.))/vec2(h*.92,h*.69),10.,2.); }
  float tondo(vec2 p,vec2 c,float r){ float d=length(p-c); return smoothstep(r,r-max(fwidth(d)*1.5,.002),d); }
  vec3 luce(float v,vec3 no){ return v>.5?vec3(.10,.92,.40):v<-.5?vec3(.95,.18,.12):no; }
  void main(){ vec2 h=vec2(vU.x*A,vU.y); vec3 vivo=texture2D(tV,vU).rgb;
    // live: the figures at the bottom on the right, the three lights on the left, the red dot at the top
    vec3 c=vivo*mix(.45,1.,smoothstep(-.02,.30,vU.y)); { float n=numero(h-vec2(A-.62,.035),.20); c=mix(c,vec3(1.),n); for(int i=0;i<3;i++){ float v=i==0?uP.x:i==1?uP.y:uP.z; vec2 o=vec2(.10+float(i)*.105,.115); c=mix(c,vec3(1.),tondo(h,o,.046)*.85); c=mix(c,luce(v,vec3(.10,.09,.16)),tondo(h,o,.037)); }
      c=mix(c,vec3(1.,.12,.10),tondo(h,vec2(.085,.90),.028)*step(.35,fract(uT*.9))); c=mix(c,vec3(1.),segno((h-vec2(.125,.845))/vec2(.20,.11),12.,2.)); }
    // the picture taken: a print with a white border, a little askew
    { vec2 q=h-vec2(A*.5,.5); float z=1.+.22*exp(-uZ*7.), an=-.045+.10*exp(-uZ*6.), ca=cos(an), sa=sin(an); vec2 p=mat2(ca,sa,-sa,ca)*q/z+vec2(0.,-.043); vec2 e=p/vec2(.73*A,.73)+.5; float a=atan(q.y,q.x);
      vec3 f=mix(mix(vec3(.05,.24,.30),vec3(.07,.33,.38),.5+.5*sin(a*12.+uT*.7)),mix(vec3(.95,.62,.10),vec3(1.,.80,.28),.5+.5*sin(a*12.+uT*.7)),uOro);
      vec2 b=abs(p+vec2(0.,.043))-vec2(.365*A+.028,.365+.071); float bd=max(b.x,b.y), aa=max(fwidth(bd),.0015); f*=mix(.45,1.,smoothstep(0.,.07,bd)); f=mix(f,vec3(.97,.96,.93),smoothstep(aa,-aa,bd));
      vec2 fo=abs(e-.5); float dm=max(fo.x-.5,fo.y-.5), da=max(fwidth(dm),.0015); f=mix(f,textureGrad(tV,clamp(e,0.,1.),dFdx(e),dFdy(e)).rgb,smoothstep(da,-da,dm)); float n=numero(p-vec2(A*.365-.445,-.478),.112); f=mix(f,vec3(.13,.10,.22),n);
      for(int i=0;i<3;i++){ float v=i==0?uP.x:i==1?uP.y:uP.z; f=mix(f,luce(v,vec3(.7)),tondo(p,vec2(-A*.365+.040+float(i)*.084,-.421),.031)); } c=mix(c,f,uF); }
    c=mix(c,vec3(1.),uB)*mix(.25,1.,uMu); vec2 px=vU*vec2(640.,360.); float g=fwidth(px.y); c*=mix(1.,.30+1.15*smoothstep(.62,.26,length(fract(px)-.5)),smoothstep(.42,.16,g)); gl_FragColor=vec4(c*1.08,1.); }` });
// the light the wall throws around: the mean colour of what it shows
const bagliM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: muroU, vertexShader: 'varying vec2 vU; void main(){ vU=uv*2.-1.; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform sampler2D tV; uniform float uMu,uB,uF,uOro; varying vec2 vU; void main(){ vec2 d=max(abs(vU)*vec2(1.42,1.62)-1.,0.); float k=pow(max(0.,1.-length(d/vec2(.42,.62))),2.4)*step(.0001,d.x+d.y); vec3 c=textureLod(tV,vec2(.5),8.).rgb; c=mix(c,vec3(.9,.62,.2),uF*uOro*.6); gl_FragColor=vec4((c*.55+uB*.5)*k*uMu,1.); }` });

// ---------- the wet road ----------
// what the lamps and the wall draw on the wet asphalt, worked out ray by ray: the same puddles as the road under it (strade.js)
const lungo = RI.concat(LUCI.muro), bagnatoM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { tV: tvU, uMu: muU, uF: muroU.uF, uB: muroU.uB, uOro: muroU.uOro, uN: nightU, uG: verdeU, uR: { value: new THREE.Vector4(...lungo) } },
  vertexShader: 'attribute vec2 aS,aH; varying vec2 vS,vH; varying vec3 vW; void main(){ vS=aS; vH=aH; vW=position; gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform sampler2D tV; uniform float uMu,uN,uF,uB,uOro; uniform vec3 uG; uniform vec4 uR; varying vec2 vS,vH; varying vec3 vW;\n${NOISE}
  void main(){ vec3 T=normalize(vec3(sin(vH.x),vH.y,cos(vH.x))), L=vec3(cos(vH.x),0.,-sin(vH.x)), N=normalize(cross(T,L)), d=cameraPosition-vW; float D=length(d); vec3 v=vec3(dot(d,T),dot(d,L),dot(d,N))/D;
    float vic=smoothstep(90.,6.,D); vec2 gr=(vec2(vn(vS*vec2(2.3,4.1)),vn(vS.yx*vec2(3.7,1.9)+7.))-.5)*.045*vic+(vec2(vn(vS*.47+3.),vn(vS.yx*.39))-.5)*.030; vec3 n=normalize(vec3(gr,1.)), R=reflect(-v,n); R.z=max(R.z,.010); if(R.x<.05) discard;
    float fr=.05+.95*pow(1.-max(dot(v,n),0.),4.), pud=0.; /* (it has not rained: no puddles, only the faint gleam of dry asphalt seen from very low) */ vec3 em=vec3(0.); float cs=clamp(floor(vS.y/${LARGA}+.5),-1.,1.);
    for(int i=0;i<3;i++){ float sr=i==0?uR.x:i==1?uR.y:uR.z, vg=i==0?uG.x:i==1?uG.y:uG.z, t=(sr-vS.x)/R.x; if(t<0.) continue; float uh=vS.y+R.y*t, yh=R.z*t, co=clamp(floor(uh/${LARGA}+.5),-1.,1.), g=1.-step(.1,abs(co-vg)), w=.62+t*mix(.085,.034,pud), wu=.46+t*mix(.036,.013,pud);
      vec3 cl=g>.5?vec3(.08,1.,.42):vec3(1.,.09,.05); float a=(uh-co*${LARGA})/wu, b=(yh-(g>.5?${YG}:${YR}))/(w*1.7); em+=cl*exp(-a*a-b*b)*exp(-t*.005)*fr*.75;
      float gp=1.-step(.1,abs(cs-vg)), dp=(vS.x-sr+(gp>.5?13.:6.))/(gp>.5?12.:5.), ep=(vS.y-cs*${LARGA})/2.7; em+=(gp>.5?vec3(.05,.62,.26):vec3(.42,.035,.02))*exp(-dp*dp-ep*ep*ep*ep)*(gp>.5?.34:.22)*(.75+.5*vn(vS*vec2(1.1,2.3))); }
    { float t=(uR.w-vS.x)/R.x; vec2 q=vec2(.5-(vS.y+R.y*t)/${W.toFixed(1)},(R.z*t-${Y0})/${H.toFixed(3)}); float bl=mix(.020,.007,pud)*t/${H.toFixed(1)}*3., m=smoothstep(-bl,bl,q.x)*smoothstep(-bl,bl,1.-q.x)*smoothstep(-bl*2.,bl*2.,q.y)*smoothstep(-bl*2.,bl*2.,1.-q.y); vec2 e=abs(q-.5); float sf=.05+bl, bo=smoothstep(.41+sf,.41-sf,max(e.x,e.y)), fo=smoothstep(.365+sf,.365-sf,max(e.x,e.y)); vec3 tv=textureLod(tV,clamp((q-.5)/mix(1.,.73,uF)+.5,0.,1.),clamp(log2(bl*640.),0.,7.)).rgb; tv=mix(tv,mix(mix(mix(vec3(.06,.30,.36),vec3(1.,.72,.20),uOro),vec3(.97,.96,.93),bo),tv,fo),uF)+uB; em+=tv*m*fr*.38*uMu*step(0.,t); }
    gl_FragColor=vec4(em*mix(.35,1.,uN),1.); }` });
function stradaG() { const p = [], s = [], h = [], ix = [], P = {}; let n = 0; for (let q = RI[0] - 70; q <= LUCI.muro; q += 4, n++) { pathAt(q, P); const pe = (roadY(q + 2) - roadY(q - 2)) / 4; for (const u of [14.4, 0, -14.4]) { const w = worldAt(q, u); p.push(w.x, roadY(q) + 0.045, w.z); s.push(q, u); h.push(P.h, pe); } if (n) for (const j of [0, 1]) { const a = (n - 1) * 3 + j, b = a + 1, c = a + 3, d = c + 1; ix.push(a, c, b, b, c, d); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('aS', new THREE.Float32BufferAttribute(s, 2)); g.setAttribute('aH', new THREE.Float32BufferAttribute(h, 2)); g.setIndex(ix.flatMap((_, i) => i % 3 ? [] : [ix[i], ix[i + 2], ix[i + 1]])); return g; }

// ---------- the drone with the camera ----------
function droneG() { const L = [[palla, mx(0, 0, 0, 0.34, 0.15, 0.46), 0xeef1f4], [palla, mx(0, 0.05, -0.02, 0.26, 0.15, 0.34), 0x23272e], [cubo, mx(0, 0.02, 0.44, 0.10, 0.05, 0.05), 0x1c2026], [palla, mx(0, -0.24, -0.20, 0.13, 0.13, 0.13), 0x15181d], [tubo, mx(0, -0.24, -0.33, 0.075, 0.07, 0.075, PI / 2), 0x2a3038], [tubo, mx(0, -0.24, -0.37, 0.055, 0.02, 0.055, PI / 2), 0x6fb7ff, 0.35], [cubo, mx(0, -0.13, -0.18, 0.06, 0.12, 0.06), 0x3a4048]];
  for (const x of [-1, 1]) for (const z of [-1, 1]) L.push(barra(V(x * 0.2, 0.02, z * 0.2), V(x * 0.72, 0.10, z * 0.70), 0.035, 0xdfe4e8, 0, filo), [tubo, mx(x * 0.72, 0.13, z * 0.70, 0.065, 0.12, 0.065), 0x2a2e36], [palla, mx(x * 0.72, 0.04, z * 0.70, 0.04, 0.04, 0.04), z < 0 ? 0xff3020 : 0x30ff70, 1.2]);
  for (const x of [-1, 1]) L.push(barra(V(x * 0.22, -0.08, 0.05), V(x * 0.34, -0.36, 0.05), 0.02, 0x2a2e36, 0, filo), barra(V(x * 0.34, -0.36, -0.26), V(x * 0.34, -0.36, 0.34), 0.022, 0x2a2e36, 0, filo)); return unisci(L); }
const eliM = new THREE.MeshBasicMaterial({ color: 0xcfd8e4, transparent: true, opacity: 0.20, side: THREE.DoubleSide, depthWrite: false });

// ---------- the building of it, a piece at each frame ----------
let G = null, X = null, passi = null, riU = null;
const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(0, 0, 0, 'YXZ'), S = V(1, 1, 1), P = V(0, 0, 0), tp = {}, mesh = (g, m, dove = G) => { const o = new THREE.Mesh(g, m); dove.add(o); return o; };
const tela = (w, h) => { const t = new THREE.WebGLRenderTarget(w, h, { generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter }); t.isXRRenderTarget = true; t.texture.internalFormat = 'RGBA8'; t.texture.colorSpace = THREE.SRGBColorSpace; return t; }; // filled with the very programs of the screen (same colours, same tone): nothing to compile again
const dove = (s, u, y) => { const w = worldAt(s, u); return V(w.x, roadY(s) + y, w.z); };
function* crea() { G = new THREE.Group(); G.visible = false; scene.add(G); const x = { G, q: 0, n: 0, preso: [0, 0, 0], lampo: 0, acc: [0, 0, 0], via: null, t0: 0, tF: -1, bi: [], cal: null, vis: [], punti: null, tp: 0, dr: 0 };
  { const g = rigaG(); yield; const im = x.righe = new THREE.InstancedMesh(g, bisM, 3); RI.forEach((s, i) => { const w = worldAt(s, 0); pathAt(s, tp); im.setMatrixAt(i, M.makeRotationY(tp.h).setPosition(w.x, roadY(s), w.z)); }); im.castShadow = !LOW; im.receiveShadow = true; im.computeBoundingSphere(); G.add(im); } yield;
  { const g = new THREE.CircleGeometry(0.5, 26).rotateY(PI), n = 27, c = new Float32Array(n * 3), im = x.lampade = new THREE.InstancedMesh(g, lampM, n); g.setAttribute('aC', new THREE.InstancedBufferAttribute(c, 3)); g.setAttribute('aL', new THREE.InstancedBufferAttribute(new Float32Array(n), 1)); const p = new Float32Array(27); let k = 0;
    RI.forEach((s, i) => { const w = worldAt(s, 0); pathAt(s, tp); const R = new THREE.Matrix4().makeRotationY(tp.h).setPosition(w.x, roadY(s), w.z); for (let l = -1; l <= 1; l++) for (const [v, col] of [[YR, ROSSO], [(YR + YG) / 2, GIALLO], [YG, VERDE]]) { im.setMatrixAt(k, M.multiplyMatrices(R, mx(l * LARGA, v, -0.40))); c.set(col, k * 3); k++; } x.bi.push(R); }); im.computeBoundingSphere(); G.add(im);
    const h = new THREE.BufferGeometry(); h.setAttribute('position', new THREE.BufferAttribute(new Float32Array(9 * 3), 3)); h.setAttribute('color', new THREE.BufferAttribute(new Float32Array(9 * 3), 3)); x.aloni = new THREE.Points(h, alM); x.aloni.frustumCulled = false; x.aloni.renderOrder = 5; G.add(x.aloni); } yield;
  { const s = LUCI.muro, w = worldAt(s, 0), y = roadY(s); pathAt(s, tp); const F = x.muro = new THREE.Group(); F.position.set(w.x, y, w.z); F.rotation.y = tp.h; F.updateMatrix(); G.add(F); const L = [], T = Y0 + H;
    for (const e of [-1, 1]) L.push(...traliccio(V(e * 17.6, -y - 0.5, 1.2), V(e * 17.6, T + 0.7, 1.2), 1.7, 2.4, 0.13, 0x59636e), [cubo, mx(e * 17.6, T + 0.8, 1.2, 2.2, 0.18, 2.2), BRUNO], [cubo, mx(e * (W / 2 + 0.42), Y0 + H / 2, 0.25, 0.84, H + 1.6, 1.0), NERO], [cubo, mx(e * (W / 2 + 0.05), Y0 + H / 2, -0.30, 0.10, H + 0.2, 0.12), 0x3c4550]); yield;
    L.push(...traliccio(V(-17.6, Y0 - 1.35, 1.0), V(17.6, Y0 - 1.35, 1.0), 1.0, 1.6, 0.075, 0x59636e), ...traliccio(V(-17.6, T + 0.3, 1.6), V(17.6, T + 0.3, 1.6), 1.0, 1.6, 0.075, 0x59636e), [cubo, mx(0, T + 0.42, 0.25, W + 1.7, 0.84, 1.0), NERO], [cubo, mx(0, Y0 - 0.42, 0.25, W + 1.7, 0.84, 1.0), NERO], [cubo, mx(0, T + 0.05, -0.30, W + 0.2, 0.10, 0.12), 0x3c4550], [cubo, mx(0, Y0 - 0.05, -0.30, W + 0.2, 0.10, 0.12), 0x3c4550], [cubo, mx(0, Y0 + H / 2, 0.55, W, H, 0.4), NERO], [cubo, mx(0, Y0 - 0.95, -0.55, W + 1.2, 0.08, 1.1), 0x3a424c]);
    for (let i = 0; i <= 10; i++) { const a = -15 + i * 3; L.push([filo, mx(a, Y0 - 0.45, -1.06, 0.035, 1.0, 0.035), FERRO], [cubo, mx(a, Y0 - 1.06, -0.55, 0.9, 0.06, 0.16), 0xffd9a0, 1.1]); } L.push([filo, mx(0, Y0 + 0.04, -1.06, 0.035, W + 1.2, 0.035, 0, 0, PI / 2), FERRO], [filo, mx(0, Y0 - 0.44, -1.06, 0.028, W + 1.2, 0.028, 0, 0, PI / 2), FERRO]); yield;
    const st = mesh(unisci(L), bisM, F); st.castShadow = false; st.receiveShadow = false; x.telo = mesh(new THREE.PlaneGeometry(W, H).rotateY(PI), muroM, F); x.telo.position.set(0, Y0 + H / 2, -0.32); x.bagli = mesh(new THREE.PlaneGeometry(W * 1.42, H * 1.62).rotateY(PI), bagliM, F); x.bagli.position.set(0, Y0 + H / 2, -0.6); x.bagli.renderOrder = 4; } yield;
  x.strada = mesh(stradaG(), bagnatoM); x.strada.frustumCulled = false; x.strada.renderOrder = 2; yield;
  { const g = x.drone = new THREE.Group(); const c = mesh(droneG(), bisM, g); c.castShadow = false; const e = new THREE.InstancedMesh(new THREE.CircleGeometry(0.40, 20).rotateX(-PI / 2), eliM, 4); [[1, 1], [-1, 1], [1, -1], [-1, -1]].forEach(([a, b], i) => e.setMatrixAt(i, mx(a * 0.72, 0.20, b * 0.70))); g.add(e); g.visible = false; g.traverse(o => { o.frustumCulled = false; }); g.scale.setScalar(1.25); G.add(g); } yield;
  // the cockatiels: a line of them on the top of the wall, some on the arches
  { const L = x.vis; let r = 7; const rn = () => (r = r * 16807 % 2147483647) / 2147483647; const n = LOW ? 7 : 12; for (let i = 0; i < n; i++) L.push({ m: 1, x: -13.6 + 27.2 * (i + 0.25 + 0.5 * rn()) / n, k: 4.6 + rn() * 0.8, f: rn() * 9, v: rn() }); for (let i = 0; i < 3; i++) for (const a of LOW ? [4.2] : [-12.2, -4.0, 4.3, 11.6].filter((_, j) => (i + j) % 2 === 0 || j === 2)) L.push({ i, x: a + rn() * 1.2 - 0.6, k: 3.0 + rn() * 0.5, f: rn() * 9, v: rn() }); const mod = calopsita({ v: '' }); mod.traverse(o => { if (o.isMesh) o.geometry = semplifica(o.geometry, LOW ? 0.040 : 0.026, false, 1); }); yield; x.cal = folla(mod, L.length, [], G); yield; for (const p of x.cal.parti) p.im.castShadow = false; }
  const hd = GFX === 'hd'; x.viva = LOW ? tela(384, 216) : hd ? tela(960, 540) : tela(640, 360); x.ferma = LOW ? tela(768, 432) : tela(1280, 720); x.cam = new THREE.PerspectiveCamera(30, 16 / 9, 0.3, 9000); yield;
  tvU.value = vuota; muU.value = 0; muroU.uF.value = muroU.uB.value = muroU.uOro.value = 0; muroU.uP.value.set(0, 0, 0); verdeU.value.set(9, 9, 9); X = x; luci(); uccelli(0, 0, 1e3); G.visible = true; }
export function semaforiVia() { if (!G) return; const x = X; scene.remove(G); G.traverse(o => { if (o.isInstancedMesh) o.dispose(); }); x?.cal?.parti.forEach(p => p.g.dispose()); for (const o of [x?.righe, x?.lampade, x?.aloni, x?.strada, x?.telo, x?.bagli, ...(x?.muro?.children || []), ...(x?.drone?.children || [])]) o?.geometry?.dispose(); x?.viva?.dispose(); x?.ferma?.dispose(); tvU.value = vuota; muU.value = 0; G = X = passi = null; }

// ---------- every frame ----------
// which lamp shines in each set, and the haloes in front of them
function luci() { const x = X, a = x.lampade.geometry.attributes.aL, p = x.aloni.geometry.attributes.position, c = x.aloni.geometry.attributes.color, w = V(0, 0, 0); for (let i = 0; i < 3; i++) for (let l = -1; l <= 1; l++) { const j = i * 3 + l + 1, g = x.acc[i] && x.via[i] === l, k = x.lampo > 0 && x.ulti === i && g ? 1.6 : 1; a.array[j * 3] = g ? 0 : 1; a.array[j * 3 + 1] = 0; a.array[j * 3 + 2] = g ? 1 : 0; w.set(l * LARGA, g ? YG : YR, -0.75).applyMatrix4(x.bi[i]); p.setXYZ(j, w.x, w.y, w.z); g ? c.setXYZ(j, 0.10 * k, 0.72 * k, 0.32 * k) : c.setXYZ(j, 0.62, 0.05, 0.03); }
  a.needsUpdate = p.needsUpdate = c.needsUpdate = true; verdeU.value.set(...x.acc.map((k, i) => k ? x.via[i] : 9)); }
function uccelli(T, s, D) { const x = X, tf = x.tF < 0 ? -1 : T - x.tF, sv = sstep(34, 6, D); // D: how far the wall is
  x.vis.forEach((b, i) => { const e = Math.sin(T * 8.5 + b.f * 3), fe = tf >= 0 && tf < 1.5 ? sstep(0, 0.12, tf - b.v * 0.25) * sstep(1.5, 1.1, tf) : 0; let ala = fe * (0.75 + 0.6 * e), su = 0.25 * fe * Math.abs(e), av = 0, giu = 0; if (b.m && sv > 0) { const k = sstep(b.v * 0.45, b.v * 0.45 + 0.55, sv); ala = Math.max(ala, k * (0.8 + 0.75 * Math.sin(T * 17 + b.f))); su += k * k * 7; av = -k * 3; giu = k * 0.85; }
    const y = b.m ? Y0 + H + 0.80 : arco(b.x) + 0.78; E.set(giu, PI + 0.35 * Math.sin(b.f * 5) + (b.m ? 0 : 0.25 * Math.sin(T * 0.4 + b.f)), 0.05 * Math.sin(T * 1.7 + b.f)); M.compose(P.set(b.x, y + su, (b.m ? 0.2 : 0.3) + av), Q.setFromEuler(E), S.setScalar(b.k)); x.cal.metti(i, M.premultiply(b.m ? x.muro.matrix : x.bi[b.i]), [0.10 * Math.sin(T * 1.3 + b.f), 0.45 * Math.sin(T * 0.6 + b.f * 2)], ala); }); }
const cifre = n => { n = clamp(Math.round(n), 0, 999); muroU.uD.value.set(n > 99 ? Math.floor(n / 100) : -1, n > 9 ? Math.floor(n / 10) % 10 : -1, n % 10); };

// dt, seconds, the kart; is it this course; is the race on; f: the noises and the prizes (game.js)
export function semaforiTick(dt, T, st, attivo, corre, f) { const s = st.s; if (!attivo || s < 3120 || s > LUCI.muro + 190) { if (G) semaforiVia(); return; }
  if (!G) { X = null; passi = crea(); } if (passi) { const tutto = s > RI[0] - 150; do { if (passi.next().done) { passi = null; f.pronta(G, RI[2]); } } while (passi && tutto); if (passi) return; }
  const x = X, q0 = x.q; x.q = s; const passo = s >= q0 && s - q0 < 40; x.T = T; x.dt = dt; x.st = st; if (!passo) { x.preso = [0, 0, 0]; x.acc = [0, 0, 0]; x.via = null; x.tF = -1; x.scatta = 0; muroU.uP.value.set(0, 0, 0); muroU.uF.value = muroU.uOro.value = 0; luci(); }
  // the path of green lights: from the lane one is in to the one beside it, and back
  if (corre && !x.via && s > LUCI.via && s < RI[0]) { const c = clamp(Math.round(st.u / LARGA), -1, 1), lato = () => Math.random() < 0.5 ? -1 : 1; x.via = c ? [0, lato(), 0] : [lato(), 0, lato()]; x.t0 = T; f.saluta(); }
  if (x.via) for (let i = 0; i < 3; i++) if (!x.acc[i] && T - x.t0 > 0.10 + i * 0.27) { x.acc[i] = 1; luci(); f.onda(i); }
  if (x.lampo > 0) { x.lampo -= dt; if (x.lampo <= 0) luci(); }
  if (corre && x.via && passo) RI.forEach((r, i) => { if (q0 < r && s >= r) { const si = Math.abs(st.u - x.via[i] * LARGA) < 4.5; x.preso[i] = si ? 1 : -1; x.ulti = i; x.lampo = 0.4; luci(); muroU.uP.value.set(...x.preso); si ? f.verde(x.preso.filter(k => k > 0).length) : f.rosso(); } });
  if (corre && x.via && x.tF < 0 && passo && q0 < LUCI.foto && s >= LUCI.foto) { x.tF = T; x.scatta = 1; const n = x.preso.filter(k => k > 0).length; x.vel = f.kmh(st.v); cifre(x.vel); muroU.uOro.value = n === 3 ? 1 : 0; f.foto(n); }
  if (corre && x.tF < 0 && q0 < RI[2] - 15 && s >= RI[2] - 15 && passo) f.posa();
  if (x.tF < 0) cifre(f.kmh(st.v)); else { muroU.uZ.value = T - x.tF; muroU.uB.value = Math.max(0, 1 - (T - x.tF) / 0.38) ** 2; }
  // the drone: it waits for the kart at the end of the tube, flies ahead of it looking at it, and goes away upwards once the picture is taken
  { const d = x.drone, k = sstep(LUCI.via + 6, RI[0] - 12, s), via = x.tF < 0 ? 0 : clamp((T - x.tF - 0.15) / 1.5, 0, 1); d.visible = s > LUCI.via && s < LUCI.muro && via < 1; if (d.visible) { const av = lerp(34, 8.6, k), u = st.u * lerp(0.4, 0.8, k) + 2.7 * Math.sin((s - RI[0]) * 0.032 + 0.9), w = worldAt(s + av + 22 * via * via, u + 16 * via * via), y = roadY(s + av) + lerp(9, 3.5, k) + 0.14 * Math.sin(T * 2.3) + 17 * via * via; pathAt(s + av, tp); d.position.set(w.x, y, w.z); d.rotation.set(0.10 * Math.sin(T * 1.9) + 0.22 * (1 - via), tp.h, 0.16 * Math.cos((s - RI[0]) * 0.032 + 0.9) - 0.5 * via, 'YXZ'); } }
  uccelli(T, s, LUCI.muro - s); }

// the picture itself: the race seen from the front, drawn again in small after the screen is done (camera: the one of the player; hemi: the light of the sky, a little stronger, as television does)
let quando = 0; export function direttaDopo(renderer, camera, car, hemi) { const x = X; if (!x || !x.st || G.visible === false) return; const st = x.st, s = st.s; if (s < 3626 || x.tF >= 0 && !x.scatta || s > LUCI.foto + 12) return; const foto = x.scatta; if (!foto && (x.n = (x.n + 1) % (isMobile && !LOW ? 3 : 2))) return;
  const c = x.cam, p = car.position, t = foto ? x.ferma : x.viva; if (s < RI[0] - 14 && !foto) { const w = worldAt(RI[0] + 16, -4.3); c.position.set(w.x, roadY(RI[0] + 16) + 2.3, w.z); const d = c.position.distanceTo(p); c.fov = clamp(2 * Math.atan(3.4 / d) * 180 / PI, 3.2, 40); c.up.set(0, 1, 0); c.lookAt(p.x, p.y + 1.35, p.z); }
  else { const a = (s - RI[0]) * 0.026 + 0.4, av = foto ? 6.4 : 7.0, w = worldAt(s + av, st.u + (foto ? 1.5 : 2.6 * Math.sin(a))); c.position.set(w.x, p.y + (foto ? 1.75 : 1.9 + 0.5 * Math.sin(a * 1.3)), w.z); c.fov = foto ? 32 : 33; c.up.set(0, 1, 0); c.lookAt(p.x, p.y + 1.12, p.z); }
  c.layers.mask = camera.layers.mask; c.updateProjectionMatrix(); c.updateMatrixWorld();
  // the round haloes are measured in points of the screen: here they must be as much smaller as the picture is
  if (!x.punti || x.T - x.tp > 0.6 || x.T < x.tp) { x.tp = x.T; x.punti = new Set(); x.nasc = []; scene.traverseVisible(o => { if (!o.isPoints) return; o.material.isPointsMaterial ? x.punti.add(o.material) : x.nasc.push(o); }); }
  const k = t.height / (innerHeight * renderer.getPixelRatio()) * Math.tan(camera.fov * PI / 360) / Math.tan(c.fov * PI / 360), T0 = renderer.getRenderTarget(), au = renderer.shadowMap.autoUpdate, ma = scene.matrixWorldAutoUpdate, hi = hemi.intensity, fuori = [x.strada, x.telo, x.bagli, ...x.nasc].filter(o => o.visible);
  for (const m of x.punti) m.size *= k; for (const o of fuori) o.visible = false; renderer.shadowMap.autoUpdate = false; scene.matrixWorldAutoUpdate = false; hemi.intensity = hi * (foto ? 3.2 : 2.0) + (foto ? 0.5 : 0.25); renderer.setRenderTarget(t); renderer.render(scene, c); renderer.setRenderTarget(T0);
  hemi.intensity = hi; scene.matrixWorldAutoUpdate = ma; renderer.shadowMap.autoUpdate = au; for (const o of fuori) o.visible = true; for (const m of x.punti) m.size /= k; tvU.value = t.texture; muU.value = 1; if (foto) { x.scatta = 0; muroU.uF.value = 1; muroU.uZ.value = 0; } }
// the rivals: more than half of them follow the green lights too
export function semaforiVerso(s, k, tu) { const x = X; if (!x || !x.via || k % 5 === 1 || k % 5 === 3 || s < LUCI.via || s > RI[2] + 6) return null; const i = RI.findIndex(r => s < r + 6); return i < 0 || !x.acc[i] ? null : x.via[i] * LARGA + clamp(tu * 0.25, -2.2, 2.2); }
// whoever flies goes under the lamps and under the wall
export function semaforiVolo(st) { const s = st.s; if (!X || s < LUCI.via || s > LUCI.muro + 6) return; const h = s < RI[0] ? lerp(11.5, 2.6, sstep(LUCI.via, RI[0] - 10, s)) : s < RI[2] + 4 ? 2.6 : 5.0, l = lerp(11, 12.6, sstep(LUCI.via, RI[0], s)); st.u = clamp(st.u, -l, l); if (st.hopY > h) { st.hopY = h; st.hopV = Math.min(st.hopV, 0); } }
