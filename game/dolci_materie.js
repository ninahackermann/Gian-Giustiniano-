// The sweets course «Marzapane»: the sixteen pastry materials (art/dolci_materie.py) in two stacks of pictures, and what is made with them: the things
// (modelli/dolci.json, folded: sacco.js, art/blender/dolci.py), the road, the ground, the walls of the cake, the chocolate and the syrup. Every point of a thing says what it is made of.
import * as THREE from 'three';
import { RUMORE, rumoreU, DOLCI, isMobile } from './core.js';
import { sacco } from './sacco.js'; import { piastre, orliLoad } from './manto.js';

export const MAT = 'biscotto panpepato cialda spugna glassa cioccolato zucchero caramella panna zuccherini briciole prato corteccia fragola torrone bosco'.split(' ');
// uT: time; uSole, uVerso: colour and direction of the sun, for what lets the light through; uGu: which flavour the chocolate has today
export const DU = { uT: { value: 0 }, uSole: { value: new THREE.Color(3, 2.8, 2.4) }, uVerso: { value: new THREE.Vector3(0, 1, 0) }, uGu: { value: new THREE.Color(0.115, 0.036, 0.011) }, tCo: { value: null }, tRi: { value: null }, tNz: rumoreU };
const N = 512, R = 256, foto = n => fetch(new URL('./foto/' + n, import.meta.url).href).then(r => { if (!r.ok) throw new Error(n + ' ' + r.status); return r.blob(); }).then(b => createImageBitmap(b));
const respiro = () => new Promise(r => setTimeout(r)); // the sheets are cut a layer at a time: nothing stops while one looks at the menu
const pila = (d, n, srgb) => { const t = new THREE.DataArrayTexture(d, n, n, 16); t.format = THREE.RGBAFormat; t.type = THREE.UnsignedByteType; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = isMobile ? 4 : 8; if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.needsUpdate = true; return t; };
async function fogli() { const [c, r, t] = await Promise.all(['dolci_col.webp', 'dolci_ril.webp', 'dolci_tinta.webp'].map(foto)), taglia = (im, n) => { const k = document.createElement('canvas'); k.width = k.height = n; const g = k.getContext('2d', { willReadFrequently: true }), L = im.width / 4; return i => { g.drawImage(im, (i % 4) * L, (i >> 2) * L, L, L, 0, 0, n, n); return g.getImageData(0, 0, n, n).data; }; };
  const A = new Uint8Array(N * N * 64), B = new Uint8Array(R * R * 64), fc = taglia(c, N), ft = taglia(t, N), fr = taglia(r, R);
  for (let i = 0; i < 16; i++) { const o = i * N * N * 4, q = ft(i); A.set(fc(i), o); for (let k = 0; k < N * N; k++) A[o + k * 4 + 3] = q[k * 4]; await respiro(); B.set(fr(i), i * R * R * 4); await respiro(); } // colour, and in the fourth channel how much of it takes a tint
  DU.tCo.value = pila(A, N, true); DU.tRi.value = pila(B, R, false); }

// ---------- the shapes ----------
const G = {}; async function forme() { const b = await sacco('dolci'), n = new DataView(b).getUint32(0, true), T = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, n))), o = 4 + n, lin = Float32Array.from({ length: 256 }, (_, i) => { const x = i / 255; return x <= 0.04045 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); });
  for (const t of T) { const p = new Uint16Array(b, o + t.P, t.nv * 3), u = new Uint16Array(b, o + t.U, t.nv * 2), C = new Uint8Array(b, o + t.C, t.nv * 4), P = new Float32Array(t.nv * 3), W = new Float32Array(t.nv * 2), F = new Float32Array(t.nv * 3); for (let i = 0; i < t.nv; i++) { for (let k = 0; k < 3; k++) { P[i * 3 + k] = t.a[k] + (t.b[k] - t.a[k]) * p[i * 3 + k] / 65535; F[i * 3 + k] = lin[C[i * 4 + k]]; } for (let k = 0; k < 2; k++) W[i * 2 + k] = t.ua[k] + (t.ub[k] - t.ua[k]) * u[i * 2 + k] / 65535; }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.BufferAttribute(W, 2)); g.setAttribute('normal', new THREE.BufferAttribute(new Int8Array(b, o + t.N, t.nv * 4), 4, true)); g.setAttribute('color', new THREE.BufferAttribute(F, 3)); g.setAttribute('aM', new THREE.BufferAttribute(new Uint8Array(b, o + t.M, t.nv * 4), 4)); g.setIndex(new THREE.BufferAttribute(new Uint16Array(b, o + t.I, t.ni), 1)); g.computeBoundingSphere(); g.userData.piv = t.piv; (G[t.n] ||= {})[t.p] = g; }
  for (const n in G) { const l = G[n].l; if (l) { G[n][''].userData.magra = l; delete G[n].l; } } } // (l: the light copy, a fifth of the triangles: game.js puts it in the stretches far ahead)
let chiesto = null, pronto = false; export const materieLoad = () => chiesto ||= Promise.all([fogli(), forme(), orliLoad('latte', 'frolla', 'glassa')]).then(() => { pronto = true; }).catch(e => { chiesto = null; throw e; });
export const materiePronte = () => pronto, pezzo = (n, p = '') => G[n]?.[p], parti = n => G[n] || {};

// ---------- reading the stacks ----------
const LEGGI = `uniform highp sampler2DArray tCo,tRi; uniform float uT; uniform vec3 uSole,uVerso,uGu;\n${RUMORE}
float h21(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*7.31+p.y*3.17); }
// a relief given by its two slopes along the place on the surface (w), without tangents
vec3 piega(vec3 n,vec3 q,vec2 w,vec2 r){ vec3 a=dFdx(q),b=dFdy(q); vec2 c=dFdx(w),d=dFdy(w); vec3 e=cross(b,n),f=cross(n,a),T=e*c.x+f*d.x,B=e*c.y+f*d.y; float m=max(dot(T,T),dot(B,B)); return m<=0.?n:normalize(n+(T*r.x+B*r.y)*inversesqrt(m)); }
`;
// what lets the light through: the sun from behind and from the side
const MOLLE = k => `{ vec3 Ls=normalize((viewMatrix*vec4(uVerso,0.)).xyz),Vv=normalize(vViewPosition); float nl=dot(normal,Ls),w=clamp((nl+.75)/1.75,0.,1.)-.62*clamp(nl,0.,1.),b=pow(clamp(dot(Vv,-normalize(Ls+normal*.45)),0.,1.),2.5); totalEmissiveRadiance+=diffuseColor.rgb*uSole*(.27*w+.30*b)*(${k}); }`;
const base = o => new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.6, metalness: 0, envMapIntensity: 0.85, ...o });
// the material of the things. aM: which pastry, how soft, how much light of its own, how much the colour of each copy counts
const dM = {}; export function dolceM(doppia = false) { return dM[doppia] ||= (() => { const m = base({ vertexColors: true, side: doppia ? THREE.DoubleSide : THREE.FrontSide });
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU); sh.vertexShader = 'attribute vec4 aM; flat varying float vSt; varying vec3 vMx; varying vec2 vPu;\n' + sh.vertexShader.replace('#include <color_vertex>', `vColor=color; vSt=aM.x; vMx=aM.yzw/255.; vPu=uv;\n#ifdef USE_INSTANCING_COLOR\n vColor*=mix(vec3(1.),instanceColor.xyz,vMx.z);\n#endif`);
    sh.fragmentShader = 'flat varying float vSt; varying vec3 vMx; varying vec2 vPu;\n' + LEGGI + sh.fragmentShader.replace('#include <color_fragment>', 'vec4 cD=texture(tCo,vec3(vPu,vSt)); diffuseColor.rgb*=cD.rgb*mix(vec3(max(vColor.r,max(vColor.g,vColor.b))),vColor,cD.a);')
      .replace('#include <roughnessmap_fragment>', 'vec3 rD=texture(tRi,vec3(vPu,vSt)).rgb; float roughnessFactor=clamp(rD.b,.10,1.);').replace('#include <normal_fragment_maps>', '{ float vic=smoothstep(80.,14.,length(vViewPosition)); if(vic>0.) normal=piega(normal,-vViewPosition,vPu,(rD.rg*2.-1.)*vic); }')
      .replace('#include <emissivemap_fragment>', MOLLE('vMx.x') + '\n totalEmissiveRadiance+=diffuseColor.rgb*vMx.y*2.4; if(vMx.x>.9){ float bo=pow(1.-clamp(abs(dot(normal,normalize(vViewPosition))),0.,1.),2.); totalEmissiveRadiance+=diffuseColor.rgb*uSole*(.05+.16*bo); }'); };
  m.customProgramCacheKey = () => 'dolce'; return m; })(); }

// the inside of the witch's house and of her oven: the light is already in the points (colour and strength)
let caM = null; export const casaM = () => caM ||= (() => { const m = base({ vertexColors: true, envMapIntensity: 0.35 });
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU); sh.vertexShader = 'attribute vec4 aM; flat varying float vSt; varying vec3 vMx; varying vec2 vPu;\n' + sh.vertexShader.replace('#include <color_vertex>', '#include <color_vertex>\n vSt=aM.x; vMx=aM.yzw/255.; vPu=uv;');
    sh.fragmentShader = 'flat varying float vSt; varying vec3 vMx; varying vec2 vPu;\n' + LEGGI + sh.fragmentShader.replace('#include <color_fragment>', 'vec4 cD=texture(tCo,vec3(vPu,vSt)); diffuseColor.rgb*=cD.rgb*vColor;')
      .replace('#include <roughnessmap_fragment>', 'vec3 rD=texture(tRi,vec3(vPu,vSt)).rgb; float roughnessFactor=clamp(rD.b,.12,1.);').replace('#include <normal_fragment_maps>', '{ float vic=smoothstep(80.,14.,length(vViewPosition)); if(vic>0.) normal=piega(normal,-vViewPosition,vPu,(rD.rg*2.-1.)*vic); }')
      .replace('#include <emissivemap_fragment>', '{ float ra=.72+.28*dot(normal,normalize(vViewPosition)); totalEmissiveRadiance+=diffuseColor.rgb*vMx.y*1.9*ra; }'); };
  m.customProgramCacheKey = () => 'dolceCasa'; return m; })();

// ---------- the road ----------
// calm and clean: three surfaces only (milk chocolate smoothed with a knife, pale shortbread, icing: art/blender/manto.py), each part of the course has one, poured over the one before with a soft lip; along the sides a band of
// something else; white piped lines. Nothing is drawn in the middle. s: metres, u: sideways
const F1 = x => x.toFixed(1), F2 = a => `vec3(${a.map(x => x.toFixed(3)).join(',')})`, D = DOLCI;
// from which metre: the surface (0 chocolate, 1 shortbread, 2 icing), its tint, how rough, how much light goes in; the band along the sides: surface and tint; the lines
const LATTE = [1, 1, 1], SCURO = [0.88, 0.90, 0.94], ORO = [0.66, 0.335, 0.105], VANIGLIA = [0.93, 0.90, 0.86], ROSA = [0.90, 0.56, 0.60], BIANCO = [0.98, 0.95, 0.92], BRUNO = [0.24, 0.105, 0.05], ZONE = [
  [-1e4, 0, SCURO, 0.62, 0.02, 2, [0.60, 0.50, 0.40], BIANCO], [D.bosco, 1, LATTE, 0.92, 0.10, 0, [0.95, 0.92, 0.90], BIANCO], [D.fiume[0] - 10, 2, [0.80, 0.545, 0.30], 0.56, 0.20, 0, [0.62, 0.55, 0.52], BIANCO], [D.fiume[1] + 10, 1, LATTE, 0.92, 0.10, 0, [0.95, 0.92, 0.90], BIANCO],
  [D.torta[0], 2, VANIGLIA, 0.60, 0.16, 2, ROSA, BRUNO], [D.scivolo[0], 2, ROSA, 0.56, 0.20, 2, VANIGLIA, BIANCO], [D.scivolo[1], 1, LATTE, 0.92, 0.10, 0, [0.95, 0.92, 0.90], BIANCO], [D.ciambelle[1] + 30, 0, SCURO, 0.62, 0.02, 2, [0.60, 0.50, 0.40], BIANCO],
  [D.casa[0] - 1, 0, [1.10, 1.30, 1.50], 0.40, 0.06, 2, ORO, BIANCO], [D.forno[0], 0, [0.62, 0.66, 0.72], 0.60, 0.0, 0, [0.30, 0.24, 0.24], [0.98, 0.74, 0.46]], [D.forno[1], 1, LATTE, 0.92, 0.10, 0, [0.95, 0.92, 0.90], BIANCO], [4010, 2, VANIGLIA, 0.66, 0.20, 2, ROSA, BRUNO], [4140, 1, LATTE, 0.92, 0.10, 0, [0.95, 0.92, 0.90], BIANCO]];
const STRADA = `uniform sampler2D tLa,tLr,tFa,tFr,tGa,tGr; float emS=0.,moS=0.; const vec3 MEDIA=vec3(.239,.161,.155);
void pia(float k,vec2 p,vec2 gx,vec2 gy,out vec3 c,out vec3 r){ p.y=-p.y; gx.y=-gx.y; gy.y=-gy.y; if(k<.5){ c=textureGrad(tLa,p*.2,gx*.2,gy*.2).rgb; r=textureGrad(tLr,p*.2,gx*.2,gy*.2).rgb; } else if(k<1.5){ c=textureGrad(tFa,p*.278,gx*.278,gy*.278).rgb; r=textureGrad(tFr,p*.278,gx*.278,gy*.278).rgb; } else { c=textureGrad(tGa,p*.1667,gx*.1667,gy*.1667).rgb; r=textureGrad(tGr,p*.1667,gx*.1667,gy*.1667).rgb; } }
void zona(float z,out vec4 a,out vec4 b,out vec4 d,out vec3 e){ ${ZONE.map((q, i) => `${i ? 'else ' : ''}${i < ZONE.length - 1 ? `if(z<${i}.5)` : ''}{ a=vec4(${F2(q[2])},${q[1]}.); b=vec4(${F2(q[6])},${q[5]}.); d=vec4(${q[3].toFixed(3)},${q[4].toFixed(3)},0.,0.); e=${F2(q[7])}; }`).join(' ')} }
void strada(vec2 p,vec2 gx,vec2 gy,out vec3 co,out vec2 pe,out float ru){ float s=p.x,u=p.y,a=abs(u),n=vn(p*.055)-.5,on=6.*(vn(vec2(u*.13,3.))-.5)+1.5*(vn(vec2(u*.52,9.))-.5),z=0.,d0=99.;
  ${ZONE.slice(1).map(([q], i) => `{ float d=s-${F1(q)}+on; if(d>-.7) z=${i + 1}.; if(abs(d)<abs(d0)) d0=d; }`).join(' ')}
  vec4 A,B,C; vec3 E,c,r; zona(z,A,B,C,E); float w=1.,lip=0.; vec2 q=p; pe=vec2(0.); // the lip of what has been poured last
  if(d0<0.&&d0>-.7){ vec4 A1,B1,C1; vec3 E1; zona(z-1.,A1,B1,C1,E1); float fw=fwidth(s)+.02; w=smoothstep(-.42-fw,-.42+fw,d0); if(w<.5){ A=A1; B=B1; C=C1; E=E1; lip=-smoothstep(-.70,-.42,d0)*.34; } else lip=.0; }
  float sp=w>.5&&d0<.35&&d0>-.5?1.-smoothstep(-.42,.35,d0):0.;
  float bo=a-13.15+.34*sin(s*1.05)+.9*(vn(vec2(s*.11,u>0.?4.:8.))-.5),fb=fwidth(a)+.02,wb=smoothstep(-fb,fb,bo); vec4 M=wb>.5?B:A; float lb=wb>.5?1.-smoothstep(0.,.42,bo):0.;
  pia(M.a,q,gx,gy,c,r); if(s>3520.&&s<${F1(D.forno[1])}&&M.a<.5){ float li=.82*smoothstep(3520.,3590.,s); c=mix(c,MEDIA*(.90+.28*vn(p*vec2(.11,.20)+3.)),li); r.rg=mix(r.rg,vec2(.5)+.10*vec2(vn(p*.55)-.5,vn(p*.55+7.)-.5),li); } co=c*M.rgb*(1.+.16*n)*(1.+lip)*(1.-.30*smoothstep(-.34,0.,bo)*(1.-wb)); pe=(r.xy*2.-1.)*(M.a>1.5?.42:M.a>.5?.55:1.1); pe.x-=sp*1.1; pe.y-=sign(u)*lb*1.0; ru=C.x+(wb>.5?-.08:0.); moS=C.y;
  // the lines: icing piped along both sides and in the middle, with its round back
  float l=abs(a-10.5),m=mod(s+5.,16.)-8.,t=length(vec2(max(abs(m)-2.7,0.),a-3.5)),la=.15+fb*.5; float f1=smoothstep(la+fb,la-fb,l),f2=smoothstep(la-.02+fb,la-.02-fb,t),f=max(f1,f2); co*=1.-.28*(1.-f)*smoothstep(la+.20,la,min(l,t)); if(f>0.){ co=mix(co,E*(.92+.08*n),f); vec2 v=f1>f2?vec2(0.,sign(u)*(a-10.5)):vec2(sign(m)*max(abs(m)-2.7,0.),sign(u)*(a-3.5)); pe=mix(pe,v/la*.95,f); ru=mix(ru,.5,f); }
  if(s>${F1(D.forno[0])}&&s<${F1(D.forno[1])}) emS=.10+.9*smoothstep(11.,15.,a)*(.6+.4*vn(vec2(s*.5,uT*.9))); }
`;
const dove = n => piastre(n), veste = { get tLa() { return dove('latte').c; }, get tLr() { return dove('latte').r; }, get tFa() { return dove('frolla').c; }, get tFr() { return dove('frolla').r; }, get tGa() { return dove('glassa').c; }, get tGr() { return dove('glassa').r; } };
let sM = null; export const stradaDolci = () => sM ||= (() => { const m = base({ envMapIntensity: 0.7 });
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU, veste); sh.vertexShader = 'varying vec2 vSU;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vSU=vec2(uv.y*16.,(.5-uv.x)*29.8);');
    sh.fragmentShader = 'varying vec2 vSU;\n' + LEGGI + STRADA + sh.fragmentShader.replace('#include <color_fragment>', 'vec3 coS; vec2 pe; float ruS; strada(vSU,dFdx(vSU),dFdy(vSU),coS,pe,ruS); diffuseColor.rgb*=coS;')
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=clamp(ruS,.12,1.);').replace('#include <normal_fragment_maps>', '{ float vic=smoothstep(110.,16.,length(vViewPosition)); if(vic>0.) normal=piega(normal,-vViewPosition,vSU,pe*.8*vic); }')
      .replace('#include <emissivemap_fragment>', MOLLE('moS') + ' totalEmissiveRadiance+=diffuseColor.rgb*emS*vec3(1.6,.62,.20);'); };
  m.customProgramCacheKey = () => 'dolceStrada4'; return m; })();

// ---------- the ground ----------
// world.js gives metre, sideways and height over the road in 'color', a soft noise in 'tw'. Meadows of green sugar, smooth and bright, lighter on the backs of the hills; icing only on the tops, with a round edge; where it is steep one sees the cake below
let tM = null; export const terraDolci = () => tM ||= (() => { const m = base({ envMapIntensity: 0.7 });
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU); sh.vertexShader = 'attribute vec3 color; varying vec3 vP; varying float vPen;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vP=color; vPen=normal.y;');
    sh.fragmentShader = 'varying vec3 vP; varying float vPen;\n' + LEGGI + sh.fragmentShader.replace('#include <color_fragment>', `
    float L=6.,K=1.5,ruT=.0; vec3 ti=vec3(1.); float s=vP.x,u=vP.y,a=abs(u),h=vP.z,vic=smoothstep(130.,20.,length(vViewPosition)); vec2 w=vP.xy; float n1=vn(w*.030)-.5,n2=vn(w*.13+7.)-.5,n3=vn(w*.9+3.)-.5;
    float bo=max(smoothstep(${F1(D.bosco + 40)},${F1(D.bosco - 50)},s+n1*40.),smoothstep(${F1(D.ciambelle[1] - 10)},${F1(D.ciambelle[1] + 50)},s+n1*40.)*smoothstep(${F1(D.casa[0] + 290)},${F1(D.casa[0] + 250)},s)), ico=h-16.5-7.*n1-1.6*sin(s*.21+u*.06)-1.0*sin(u*.19+s*.05);
    vec3 pra=mix(vec3(.150,.430,.075),vec3(.420,.640,.110),smoothstep(-.28,.34,n1+.55*n2+.012*h)); pra*=1.+.10*n3*vic; pra=mix(pra,vec3(.075,.150,.060),bo*.86); ti=pra;
    if(ico>0.&&bo<.5){ L=4.; K=5.; ti=mix(vec3(.95,.86,.84),vec3(.97,.94,.89),smoothstep(-.2,.2,n2))*mix(.80,1.,smoothstep(0.,1.1,ico)); } else if(bo<.5) ti*=1.-.22*smoothstep(-1.6,0.,ico);
    if(s>${F1(D.scivolo[0] - 12)}&&s<${F1(D.scivolo[1] + 30)}&&h<-.5-1.2*n2){ L=4.; K=5.; ti=vec3(.95,.62,.66); }
    if(vPen<.62&&ico<0.){ float f=mod(h+1.4*n1+.5*n2,5.2); w=vec2(s,h); if(f<3.4){ L=3.; K=3.; ti=vec3(1.05,1.,.92); } else if(f<4.2){ L=8.; K=3.6; ti=vec3(.95,.90,.86); } else { L=5.; K=5.; ti=vec3(.8,.72,.66); } }
    vec2 gx=dFdx(w)/K,gy=dFdy(w)/K; if(dot(gx,gx)+dot(gy,gy)>.5){ gx*=.5; gy*=.5; } vec3 qD=vec3(w/K,L); vec4 cD=textureGrad(tCo,qD,gx,gy); if(L>5.5&&L<6.5){ float l=dot(cD.rgb,vec3(.3,.6,.1)); diffuseColor.rgb*=ti*(.62+.62*l); } else diffuseColor.rgb*=cD.rgb*mix(vec3(max(ti.r,max(ti.g,ti.b))),ti,cD.a);`)
      .replace('#include <roughnessmap_fragment>', 'vec3 rD=textureGrad(tRi,qD,gx,gy).rgb; float roughnessFactor=clamp(rD.b+(L>5.5&&L<6.5?.30:0.),.16,1.);').replace('#include <normal_fragment_maps>', '{ float v2=smoothstep(70.,10.,length(vViewPosition)); if(v2>0.) normal=piega(normal,-vViewPosition,w,(rD.rg*2.-1.)*v2*(L>5.5&&L<6.5?.45:1.)); }').replace('#include <emissivemap_fragment>', MOLLE('L>5.5&&L<6.5?.22:.08')); };
  m.customProgramCacheKey = () => 'dolceTerra3'; return m; })();

// ---------- the walls of the giant cake: layers one over the other by height, with cream and jam between them ----------
// uv: metres along the wall, height; the attribute 'om': shade
let wM = null; export const tortaM = () => wM ||= (() => { const m = base({ envMapIntensity: 0.7, vertexColors: true, side: THREE.DoubleSide });
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU); sh.vertexShader = 'varying vec2 vPu;\n' + sh.vertexShader.replace('#include <color_vertex>', '#include <color_vertex>\n vPu=uv;');
    sh.fragmentShader = 'varying vec2 vPu;\n' + LEGGI + sh.fragmentShader.replace('#include <color_fragment>', `
    vec2 w=vPu; float n1=vn(w*vec2(.11,.23))-.5,n2=vn(w*.8+5.)-.5,L=3.,K=3.,cr=0.; vec3 ti=vec3(1.); vec2 pe=vec2(0.); float y=w.y+.9*n1+.22*n2,k=floor(y/9.6),f=y-k*9.6; vec3 sp=mod(k,3.)<.5?vec3(1.06,1.,.90):mod(k,3.)<1.5?vec3(.40,.24,.17):vec3(1.15,.66,.66);
    if(f<6.6){ L=3.; K=3.; ti=sp*(.92+.3*n1); ti*=mix(1.,.62,smoothstep(.7,0.,min(f,6.6-f))); } else if(f<8.6){ L=8.; K=3.6; cr=1.; float c=(f-7.6); ti=vec3(1.05,1.,.95)*(1.-.18*c*c); pe.y=c*.8; } else { L=13.; K=2.6; ti=vec3(1.05,.8,.8); pe.y=(f-9.1)*1.2; }
    float v0=vn(w*vec2(.05,.03)+vec2(3.,k*7.))+.10*n2+.035*(vn(w*vec2(1.1,2.6))-.5),ve=smoothstep(.668,.684,v0); ti*=1.-.22*smoothstep(.62,.668,v0); // thin cream left by the knife here and there
    vec2 gx=dFdx(w)/K,gy=dFdy(w)/K; vec3 qD=vec3(w/K,L); vec4 cD=textureGrad(tCo,qD,gx,gy); vec3 cT=cD.rgb*mix(vec3(max(ti.r,max(ti.g,ti.b))),ti,cD.a); cr=max(cr,ve*.94); { float c1=vn(w*vec2(.30,.55)+7.),c3=vn(w*vec2(.30,.55)+vec2(7.3,7.)),c4=vn(w*vec2(.30,.55)+vec2(7.,7.3)); cT=mix(cT,vec3(.97,.925,.86)*(.93+.13*c1),cr); pe=mix(pe,pe+vec2(c1-c3,c1-c4)*2.2,cr); } diffuseColor.rgb*=cT*vColor;`)
      .replace('#include <roughnessmap_fragment>', 'vec3 rD=mix(textureGrad(tRi,qD,gx,gy).rgb,vec3(.5,.5,.46),cr); float roughnessFactor=clamp(rD.b,.16,1.);').replace('#include <normal_fragment_maps>', '{ float v2=smoothstep(150.,20.,length(vViewPosition)); if(v2>0.) normal=piega(normal,-vViewPosition,w,((rD.rg*2.-1.)+pe)*v2); }').replace('#include <emissivemap_fragment>', MOLLE('.12+.14*cr')); };
  m.customProgramCacheKey = () => 'dolceTorta3'; return m; })();

// ---------- the sea of strawberry milk the country lies in ----------
let maM = null; export const mareM = () => maM ||= (() => { const m = base({ roughness: 0.22, envMapIntensity: 0.9 });
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU); sh.vertexShader = 'varying vec2 vPu;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vPu=(modelMatrix*vec4(position,1.)).xz;');
    sh.fragmentShader = 'varying vec2 vPu; float vaM;\n' + LEGGI + sh.fragmentShader.replace('#include <color_fragment>', '{ vec2 p=vPu*.0062; float a=vn(p+vec2(uT*.010,0.)),b=vn(p*2.3+a*1.7+vec2(0.,uT*.012)); float st=smoothstep(.30,.62,b)*.8; vaM=b; diffuseColor.rgb=mix(vec3(.93,.52,.55),vec3(.98,.86,.80),st); }')
      .replace('#include <normal_fragment_maps>', '{ float v2=smoothstep(500.,30.,length(vViewPosition)); vec2 q=vec2(vn(vPu*.11+uT*.10),vn(vPu*.13+9.-uT*.08))-.5; normal=normalize(normal+(viewMatrix*vec4(q.x*.16*v2,0.,q.y*.16*v2,0.)).xyz); }'); };
  m.customProgramCacheKey = () => 'dolceMare'; return m; })();

// ---------- chocolate and syrup ----------
// a thick liquid that flows slowly: uv in metres (x along the flow). uCo: its colour, uCh: the colour of the streaks, uVe: how fast
export function liquidoM({ colore, strie, corre = 1.2, molle = 0, latte = false }) { const m = base({ roughness: 0.24, envMapIntensity: 0.62 }); const U = { uCo: colore.isColor ? { value: colore } : colore, uCh: { value: strie }, uVe: { value: corre }, uMo: { value: molle } }; m.userData.U = U;
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU, U); sh.vertexShader = 'varying vec2 vPu;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vPu=uv;');
    sh.fragmentShader = 'varying vec2 vPu; uniform vec3 uCo,uCh; uniform float uVe,uMo; vec2 onda;\n' + LEGGI + sh.fragmentShader.replace('#include <color_fragment>', `
    { vec2 p=vPu*vec2(.055,.085); float t=uT*uVe; p.x-=t*.055; vec2 q=vec2(vn(p+vec2(0.,uT*.03)),vn(p+vec2(5.2,1.3)-uT*.02)); vec2 r=p*1.4+q*2.3; float e=.12,a=vn(r),b=vn(r+vec2(e,0.)),c=vn(r+vec2(0.,e)),d=vn(r*2.7+3.); onda=vec2(a-b,a-c)/e; float st=smoothstep(.35,.62,fract(a*2.1+q.x*1.1))*smoothstep(.96,.66,fract(a*2.1+q.x*1.1)); float vic=smoothstep(260.,30.,length(vViewPosition)); onda+=vic*.30*(vec2(vn(vPu*.9-uT*.5),vn(vPu*.9+9.+uT*.4))-.5);
      diffuseColor.rgb=mix(mix(vec3(dot(uCo,vec3(.3,.55,.15))),uCo,.74)*1.20*(.94+.16*d)+vec3(.018,.012,.008),uCh,st*.11*(.35+.65*q.y)); ${latte ? 'float W=1.6*vn(vPu*vec2(.05,.018)),lu=vn(vec2(vPu.x*.26+W,vPu.y*.026-uT*.16)),l2=vn(vec2(vPu.x*.70+W*2.,vPu.y*.050-uT*.34+9.)); vec3 cf=mix(vec3(.165,.075,.040),vec3(.290,.134,.068),smoothstep(.25,.75,a)); cf=mix(cf,vec3(.620,.300,.155),.62*smoothstep(.53,.73,lu)+.30*smoothstep(.60,.78,l2)); diffuseColor.rgb=cf*.20; totalEmissiveRadiance+=cf*.62;' : ''} }`)
      .replace('#include <normal_fragment_maps>', 'normal=normalize(normal+(viewMatrix*vec4(onda.x*.13,0.,onda.y*.13,0.)).xyz);').replace('#include <emissivemap_fragment>', MOLLE('uMo')).replace('#include <aomap_fragment>', '{ vec3 ri=pow(uCo/max(uCo.r,max(uCo.g,uCo.b)),vec3(.40)); reflectedLight.indirectSpecular*=mix(vec3(.5),ri,.72)*.66; }'); };
  m.customProgramCacheKey = () => 'dolceLiquido5' + latte; return m; }
// the same liquid that falls: uv.x along the rim in metres, uv.y how far it has come down (metres); aG: how high over the river. MILK chocolate, painted whole by hand (the wall stands against the light: the sun never reaches it):
// wide round folds, each with its line of gloss; broad strips of light that run down, seen from two hundred metres; a rim that overflows in big pale drops; foam where it lands. The numbers are linear light that gives #7a4424 … #b5713f on the screen
export function cadutaM() { const m = base({ roughness: 0.28, envMapIntensity: 0.22, side: THREE.DoubleSide });
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU); sh.vertexShader = 'attribute float aG; varying vec3 vPu;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vPu=vec3(uv,aG);');
    sh.fragmentShader = 'varying vec3 vPu; float pen,foT;\n' + LEGGI + sh.fragmentShader.replace('#include <color_fragment>', `
    { float x=vPu.x,q=sqrt(max(vPu.y,0.)+1.5),t=uT,e=.06,w=.9*vn(vec2(x*.045,q*.35-t*.25)),X=x*.150+w,Y=x*.40+w*2.1;
      float a=vn(vec2(X,q*.10-t*.09)),a2=vn(vec2(X+e,q*.10-t*.09)),b=vn(vec2(Y,q*.22-t*.25+7.)),b2=vn(vec2(Y+e,q*.22-t*.25+7.)); pen=((a2-a)*1.25+(b2-b)*.42)/e;
      float cav=smoothstep(.22,.74,a*.72+b*.28),s1=vn(vec2(x*.27+w*1.2,q*.62-t*.70)),s2=vn(vec2(x*.62+w*2.+5.,q*.95-t*1.08)),g=(pen-.62)/.27,h=(pen+.95)/.30;
      vec3 c=mix(vec3(.145,.064,.033),vec3(.350,.163,.082),clamp((.5+.36*pen)*.68+cav*.42,0.,1.)); c=mix(c,vec3(.640,.305,.155),.60*smoothstep(.54,.72,s1)+.25*smoothstep(.56,.76,s2));
      c+=vec3(1.18,.66,.36)*(exp(-g*g)*(.12+.85*smoothstep(.40,.68,s2*.55+s1*.45))+.22*exp(-h*h)*smoothstep(.45,.7,s1));
      float lu=vn(vec2(x*.13,6.)),D=2.3+(1.2+10.*lu*lu)*pow(abs(sin(x*.33+2.4*vn(vec2(x*.07,2.)))),1.5)+.35*sin(t*.8+x*.5),o=vPu.y-D,fo=fwidth(o)+.05,orl=smoothstep(fo,-fo,o),k=(o+1.15)/.50; c*=1.-.34*smoothstep(1.9,0.,o)*(1.-orl);
      c=mix(c,vec3(.66,.320,.165)*(1.-.24*smoothstep(-.55,0.,o))*(.90+.22*b)+vec3(.95,.60,.39)*exp(-k*k)*.8,orl);
      float z=vPu.z+9.*(vn(vec2(x*.30,q*1.1-t*1.5))-.5)+5.*(vn(vec2(x*1.0+5.,q*2.-t*2.8))-.5); foT=smoothstep(17.,1.5,z); foT*=foT; c=mix(c,vec3(1.75,1.17,.77)*(.70+.5*s2),foT*.94); diffuseColor.rgb=c*.17; totalEmissiveRadiance+=c*.66; }`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(.24,.8,foT);').replace('#include <normal_fragment_maps>', 'normal=normalize(normal-normalize(cross(normal,vec3(0.,1.,0.)))*pen*.42*(1.-.7*foT));'); };
  m.customProgramCacheKey = () => 'dolceCade8'; return m; }
// drops that jump where the chocolate lands: position = where, aV = how they fly, aF = when
let spM = null; export const spruzziM = () => spM ||= (() => { const m = new THREE.PointsMaterial({ color: 0xffffff, size: 1.05, sizeAttenuation: true });
  m.onBeforeCompile = sh => { sh.uniforms.uT = DU.uT; sh.vertexShader = 'attribute vec3 aV; attribute vec2 aF; uniform float uT; varying float vF;\n' + sh.vertexShader.replace('#include <begin_vertex>', 'float gi=fract(uT*aF.y+aF.x),ta=gi*2.3; vF=fract(aF.x*7.3); vec3 transformed=position+vec3(aV.x*ta,aV.y*ta-5.6*ta*ta,aV.z*ta);').replace('gl_PointSize = size;', 'gl_PointSize = size*(.45+1.1*vF)*smoothstep(0.,.08,gi)*smoothstep(1.,.75,gi);');
    sh.fragmentShader = 'varying float vF;\n' + sh.fragmentShader.replace('#include <color_fragment>', 'vec2 pc=gl_PointCoord-.5; float d2=dot(pc,pc); if(d2>.23) discard; diffuseColor.rgb=mix(vec3(1.5,.98,.64),vec3(.52,.27,.165),step(.55,vF))*(1.12-1.5*d2)+vec3(.9,.7,.5)*smoothstep(.03,.0,dot(pc+vec2(.13,.15),pc+vec2(.13,.15)));'); };
  m.customProgramCacheKey = () => 'dolceSpruzzi'; return m; })();
// the breath of cocoa that rises where the chocolate lands: uv.x metres along, uv.y from 0 (the river) to 1
let fuM = null; export const fumoM = () => fuM ||= (() => { const m = new THREE.MeshBasicMaterial({ color: 0xfff0dc, transparent: true, depthWrite: false, side: THREE.DoubleSide });
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU); sh.vertexShader = 'attribute float aG; varying vec3 vPu;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vPu=vec3(uv,aG);'); sh.fragmentShader = 'varying vec3 vPu;\n' + LEGGI + sh.fragmentShader.replace('#include <color_fragment>', '{ vec2 p=vec2(vPu.x*.085,vPu.y*1.5-uT*.16); float a=vn(p+vn(p*1.7+uT*.05)*.8),b=vn(p*2.6+4.-uT*.07); diffuseColor.a=.78*vPu.z*pow(1.-vPu.y,1.35)*smoothstep(.0,.08,vPu.y)*smoothstep(.12,.72,a*.7+b*.3+.24*(1.-vPu.y)); }'); };
  m.customProgramCacheKey = () => 'dolceFumo3'; return m; })();
// chocolate that goes up inside a pipe, in gulps: uv.x metres along the pipe, uv.y round it
let saM = null; export const saleM = U => saM ||= (() => { const m = base({ roughness: 0.2, envMapIntensity: 1.1 });
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU, U); sh.vertexShader = 'uniform float uT; varying vec2 vPu;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vPu=uv; { float f=uv.x*.42-uT*3.4; transformed+=normal*(.10*sin(f)+.16*pow(.5+.5*sin(f*.5+1.),4.)); }');
    sh.fragmentShader = 'varying vec2 vPu; uniform vec3 uCo,uCh; float onda;\n' + LEGGI + sh.fragmentShader.replace('#include <color_fragment>', `
    { vec2 p=vec2(vPu.x*.16-uT*1.3,vPu.y*.42+.9*vn(vec2(vPu.x*.08,3.))); float a=vn(p*vec2(.7,1.)),c=vn(p*vec2(1.3,1.6)+4.),bo=smoothstep(.76,.82,vn(vec2(vPu.x*.9-uT*7.,vPu.y*1.1))); diffuseColor.rgb=mix(uCo*(1.15+.5*a),uCh,.40*smoothstep(.45,.80,c)+.5*bo); }`).replace('#include <emissivemap_fragment>', MOLLE('.16')); };
  m.customProgramCacheKey = () => 'dolceSale'; return m; })();
// the glass of the pipes: almost nothing in the middle, bright at the edges, with two long reflections
let veM = null; export const vetroM = () => veM ||= (() => { const m = base({ color: 0xf4fbff, roughness: 0.05, envMapIntensity: 1.7, transparent: true, depthWrite: false });
  m.onBeforeCompile = sh => { sh.vertexShader = 'varying vec2 vPu;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vPu=uv;'); sh.fragmentShader = 'varying vec2 vPu;\n' + sh.fragmentShader.replace('#include <opaque_fragment>', '{ float nv=abs(dot(normal,normalize(vViewPosition))),e=pow(1.-nv,2.2); diffuseColor.a=clamp(.10+.80*e+.62*smoothstep(.07,.01,abs(nv-.82))*step(0.,normal.x)+.34*smoothstep(.05,.0,abs(nv-.64))*step(normal.x,0.),0.,.95); outgoingLight+=vec3(.62,.70,.76)*(e*.75+.8*smoothstep(.07,.01,abs(nv-.82))*step(0.,normal.x)+.4*smoothstep(.05,.0,abs(nv-.64))*step(normal.x,0.)); }\n#include <opaque_fragment>'); };
  m.customProgramCacheKey = () => 'dolceVetro'; return m; })();
