// The sweets course «Marzapane»: the sixteen pastry materials (art/dolci_materie.py) in two stacks of pictures, and what is made with them: the things
// (modelli/dolci.json, folded: sacco.js, art/blender/dolci.py), the road, the ground, the walls of the cake, the chocolate and the syrup. Every point of a thing says what it is made of.
import * as THREE from 'three';
import { RUMORE, rumoreU, DOLCI, isMobile } from './core.js';
import { sacco } from './sacco.js';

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
let chiesto = null, pronto = false; export const materieLoad = () => chiesto ||= Promise.all([fogli(), forme()]).then(() => { pronto = true; }).catch(e => { chiesto = null; throw e; });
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
// one drawing for each part of the course; between one and the next a rope of cream lies across the road. s: metres, u: sideways
const F1 = x => x.toFixed(1), D = DOLCI, P_ = { biscotto: 3.2, panpepato: 3.4, cialda: 2.6, spugna: 3.0, glassa: 5.0, cioccolato: 5.0, zucchero: 1.5, panna: 3.6, zuccherini: 2.4, briciole: 3.4, prato: 3.0, bosco: 5.0, fragola: 2.6, torrone: 3.2 }, L_ = n => `L=${MAT.indexOf(n)}.; K=${P_[n].toFixed(1)};`;
const SOGLIE = [D.bosco, D.fiume[0] - 8, D.fiume[1] + 8, D.torta[0], D.scivolo[0], D.scivolo[1], D.ciambelle[0], D.ciambelle[1], D.casa[0] - 1, D.forno[0], 4140];
const STRADA = `float emS=0.;
float rbox(vec2 p,vec2 b,float r){ vec2 q=abs(p)-b+r; return min(max(q.x,q.y),0.)+length(max(q,0.))-r; }
void strada(vec2 p,out float L,out float K,out vec3 ti,out vec2 pe,out float ru,out vec2 so){
  float s=p.x,u=p.y,a=abs(u); ti=vec3(1.); pe=vec2(0.); ru=1.; so=vec2(0.); float n=vn(p*.23)-.5,n2=vn(p*1.7)-.5;
  if(s<${F1(D.bosco)}||(s>${F1(D.ciambelle[1])}&&s<${F1(D.casa[0] - 1)})){ // paving stones of gingerbread in the leaf mould
    float w=${F1(3.3)}; float r=floor(s/w); vec2 q=vec2(s-(r+.5)*w,u+h21(vec2(r,3.))*4.); float c=floor(q.y/4.1); q.y-=(c+.5)*4.1; float h=h21(vec2(c,r)); float e=rbox(q,vec2(1.42,1.80)-.22*h,.75)+.26*n2+.35*n+smoothstep(10.2,14.2,a)*1.9*(.4+h);
    if(e<0.){ ${L_('panpepato')} ti=vec3(1.24,1.10,.92)*(.80+.42*h)*mix(1.,.55,smoothstep(-.42,0.,e)); pe=-normalize(q+1e-3)*smoothstep(-.34,0.,e)*.75; so=vec2(h*7.,h*3.); } else { ${L_('bosco')} ti=vec3(1.05,1.,.95)*(.55+.45*smoothstep(0.,.35,e)); }
  } else if(s>${F1(D.fiume[0] - 8)}&&s<${F1(D.fiume[1] + 8)}){ // sheets of wafer, a chocolate line where they meet
    float f=fract((s-1.)/5.2)*5.2,e=min(f,5.2-f); ${L_('cialda')} ti=vec3(1.05)*(.86+.28*h21(vec2(floor((s-1.)/5.2),2.))); if(e<.16){ ${L_('cioccolato')} ti=vec3(.55,.5,.46); pe.x=(f<2.6?1.:-1.)*.4; }
    float b=abs(a-14.3); if(b<.42){ ${L_('cioccolato')} ti=vec3(.62,.56,.5); pe.y=sign(u)*(a-14.3)/.42*.9; }
  } else if(s>${F1(D.torta[0])}&&s<${F1(D.scivolo[0])}){ // the icing of a millefeuille: chocolate lines pulled into points that show the way
    float c=fract(u/5.0+.5)-.5; float q=s-1.75*(1.-abs(c)*2.)*(.82+.18*sin(floor(u/5.0+.5)*2.1))+.25*n; float f=abs(fract(q/2.3)-.5)*2.3; ${L_('glassa')} ti=vec3(.86,.80,.70)*(1.+.10*n); float l=smoothstep(.20,.13,f*(1.+.5*abs(c))); ti=mix(ti,vec3(.115,.045,.02),l*step(a,13.4)); so=vec2(0.); { vec2 z=p*1.15,k=floor(z); vec2 e=(z-k-.5); float g=h21(k+3.),v=g*37.; e-=.22*vec2(sin(v),cos(v*1.7)); e=vec2(e.x*cos(v)+e.y*sin(v),e.y*cos(v)-e.x*sin(v)); float d=length(vec2(max(abs(e.x)-.15,0.),e.y)); float w=max(fwidth(z.x),.01); if(g>.42) ti=mix(ti,(.5+.5*cos(6.283*(g*7.+vec3(0.,.33,.67))))*vec3(.95,.75,.85)+.05,smoothstep(.062+w,.055,d)*(1.-l)); }
    float b=abs(a-14.1); if(b<.55){ ${L_('panna')} pe=vec2(cos((s*sign(u)+a)*5.2)*.5,sign(u)*(a-14.1)/.55*1.0); ti=vec3(1.05,1.,.98)*(1.-.25*b/.55); }
  } else if(s>${F1(D.scivolo[0])}&&s<${F1(D.scivolo[1])}){ // pink icing with sprinkles, combed by those who slid down
    ${L_('zuccherini')} ti=vec3(1.0,.50,.58)*(1.+.12*n); ru=.8; pe.y=.10*sin(u*2.4+n*3.);
  } else if(s>${F1(D.ciambelle[0])}&&s<${F1(D.ciambelle[1])}){ // sponge fingers in a row, powdered with sugar
    float w=1.9,r=floor(s/w); float y=u+h21(vec2(r,9.))*5.6; float c=floor(y/5.6); vec2 q=vec2(s-(r+.5)*w,y-(c+.5)*5.6); float h=h21(vec2(c,r)),e=rbox(q,vec2(.92,2.74),.90); if(e<0.){ ${L_('biscotto')} ti=mix(vec3(1.12,1.06,.98)*(.86+.24*h),vec3(1.7,1.9,2.6),.42*smoothstep(.0,.35,n2+.12)*smoothstep(-.1,-.5,e)); pe=vec2(q.x*.85,q.y*.30*smoothstep(1.9,2.7,abs(q.y)))+0.; so=vec2(h*5.,0.); ti*=mix(1.,.6,smoothstep(-.3,0.,e)); } else { ${L_('panna')} ti=vec3(.92,.86,.80)*.8; }
  } else if(s>${F1(D.casa[0] - 1)}&&s<${F1(D.forno[0])}){ // the witch's floor: tiles of gingerbread and nougat, icing between them
    float w=3.6; vec2 c=floor(vec2(s-3440.,u)/w),q=vec2(s-3440.,u)-(c+.5)*w; float h=h21(c+7.),e=rbox(q,vec2(1.68),.28); if(e<0.){ if(mod(c.x+c.y,2.)<.5){ ${L_('panpepato')} ti=vec3(1.25,1.18,1.08)*(.85+.3*h); } else { ${L_('torrone')} ti=vec3(.95,.90,.84)*(.88+.2*h); } pe=-sign(q)*step(vec2(1.42),abs(q))*.5; so=vec2(h*5.,h*9.); } else { ${L_('glassa')} ti=vec3(.92,.88,.84); }
  } else if(s>=${F1(D.forno[0])}&&s<${F1(D.forno[1])}){ // the oven is cold: bars of chocolate, and between them sheets of baking paper dusted with sugar
    float f=abs(fract(s/1.7)-.5)*1.7,k=abs(fract((u+3.4)/6.8)-.5)*6.8; if(f<.36||k<.5){ ${L_('cioccolato')} ti=vec3(.42,.36,.34); pe=vec2(f<.36?(fract(s/1.7)-.5)*4.:0.,0.); } else { ${L_('zucchero')} float b=vn(p*.9)*.6+vn(p*3.1+7.)*.4; ti=mix(vec3(.74,.50,.27),vec3(1.02,.92,.80),smoothstep(.35,.72,b)); emS=.12; }
  } else if(s>4010.&&s<4140.){ // whipped cream, soft under the wheels
    ${L_('panna')} ti=vec3(1.,.93,.88)*(1.+.14*n); pe=vec2(cos(s*1.15+sin(u*.5)*1.6)*.34,.12*sin(u*1.3+n*6.)); ru=1.1;
  } else { // great butter biscuits, one row shifted from the next, chocolate between them
    float w=4.9,r=floor(s/w); vec2 q=vec2(s-(r+.5)*w,u+mod(r,2.)*2.5); float c=floor(q.y/5.0+.5); q.y-=c*5.0; float h=h21(vec2(c,r)); vec2 k=abs(q)-vec2(2.32,2.37); float o=.075*(k.x>k.y?cos(q.y*6.628):cos(q.x*6.77)); float e=rbox(q,vec2(2.32,2.37),.5)-o;
    if(e<0.){ ${L_('biscotto')} ti=vec3(1.10,1.05,.96)*(.84+.30*h)*mix(vec3(1.),vec3(.70,.50,.34),smoothstep(-.42,-.02,e)*.85); vec2 g=fract(q/1.12+.5)-.5; float b=length(g)*1.12; float f=smoothstep(.13,.07,b)*step(max(abs(q.x),abs(q.y)),1.95); ti*=1.-.62*f; pe=-(k.x>k.y?vec2(sign(q.x),0.):vec2(0.,sign(q.y)))*smoothstep(-.22,0.,e)*-1.; so=vec2(h*7.,h*13.); }
    else { ${L_('cioccolato')} ti=vec3(.60,.54,.48); } }
  // the two side lines: piped icing, twisted like a rope; along the lanes, drops of sugar
  float b=abs(a-10.5); if(b<.26&&!(s>${F1(D.scivolo[0])}&&s<${F1(D.scivolo[1])})){ ${L_('panna')} ti=vec3(1.1,1.04,1.)*(1.-.22*b/.26); pe=vec2(cos(s*7.+a*4.)*.45,sign(u)*(a-10.5)/.26*1.1); so=vec2(0.); }
  vec2 g=vec2(fract(s/2.6)*2.6-1.3,abs(a-3.5)); float d=length(g); if(d<.17){ ${L_('panna')} ti=vec3(1.1,1.05,1.)*(1.-.5*d); pe=vec2(g.x,(a-3.5)*sign(u))/.17*1.1; }
  // where one part gives way to the next: a rope of cream across the road
  float z=1e3; ${SOGLIE.map(q => `z=min(z,abs(s-${F1(q)}));`).join(' ')} if(z<.62){ ${L_('panna')} ti=vec3(1.08,1.02,.98)*(1.-.24*z/.62); float t=0.; ${SOGLIE.map(q => `if(abs(s-${F1(q)})<.62) t=s-${F1(q)};`).join(' ')} pe=vec2(t/.62*1.1,cos(u*5.+t*3.)*.5); so=vec2(0.); }
}
`;
let sM = null; export const stradaDolci = () => sM ||= (() => { const m = base({ envMapIntensity: 0.8 });
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU); sh.vertexShader = 'varying vec2 vSU;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vSU=vec2(uv.y*16.,(.5-uv.x)*29.8);');
    sh.fragmentShader = 'varying vec2 vSU;\n' + LEGGI + STRADA + sh.fragmentShader.replace('#include <color_fragment>', 'float L=0.,K=3.,ru=1.; vec3 ti; vec2 pe,so; strada(vSU,L,K,ti,pe,ru,so); vec2 gx=dFdx(vSU)/K,gy=dFdy(vSU)/K; vec3 qD=vec3(vSU/K+so,L); vec4 cD=textureGrad(tCo,qD,gx,gy); if(L<.5){ float cs=vSU.x; cD.rgb=mix(vec3(.70,.455,.20),cD.rgb,cs>2900.0&&cs<3216.0?.72:.50)*vec3(1.06,1.08,1.12)*(1.-.40*smoothstep(44.,76.,cs)*smoothstep(196.,160.,cs)); } diffuseColor.rgb*=cD.rgb*mix(vec3(max(ti.r,max(ti.g,ti.b))),ti,cD.a);')
      .replace('#include <roughnessmap_fragment>', 'vec3 rD=textureGrad(tRi,qD,gx,gy).rgb; float roughnessFactor=clamp(rD.b*ru,.12,1.);').replace('#include <normal_fragment_maps>', '{ float vic=smoothstep(110.,16.,length(vViewPosition)); if(vic>0.) normal=piega(normal,-vViewPosition,vSU,((rD.rg*2.-1.)*.9+pe*.75)*vic); }')
      .replace('#include <emissivemap_fragment>', MOLLE('.10') + ' totalEmissiveRadiance+=diffuseColor.rgb*emS;'); };
  m.customProgramCacheKey = () => 'dolceStrada'; return m; })();

// ---------- the ground ----------
// world.js gives metre, sideways and height over the road in 'color', a soft noise in 'tw'
let tM = null; export const terraDolci = () => tM ||= (() => { const m = base({ envMapIntensity: 0.7 });
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU); sh.vertexShader = 'attribute vec3 color; varying vec3 vP; varying float vPen;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vP=color; vPen=normal.y;');
    sh.fragmentShader = 'varying vec3 vP; varying float vPen;\n' + LEGGI + sh.fragmentShader.replace('#include <color_fragment>', `
    float L=11.,K=3.; vec3 ti=vec3(1.); vec2 pe=vec2(0.); float s=vP.x,u=vP.y,a=abs(u),h=vP.z,vic=smoothstep(130.,20.,length(vViewPosition)); vec2 w=vP.xy; float n1=vn(w*.045)-.5,n2=vn(w*.21+7.)-.5,n3=vn(w*1.1+3.)-.5; float q=n1*1.0+n2*.7+n3*.45*vic;
    float bo=smoothstep(${F1(D.bosco + 34)},${F1(D.bosco - 60)},s+q*46.), ico=h-9.5-7.*n1-3.4*(vn(vec2(s*.19,u*.05))-.5)-1.2*n3;
    if(bo>.5){ L=15.; K=5.; ti=vec3(1.12,1.05,.95)*(1.+.5*n1); if(q>.34){ L=11.; K=3.; ti=vec3(.42,.46,.40); } }
    else { ti=mix(vec3(.98,1.,.92),vec3(1.28,.86,1.05),smoothstep(-.12,.34,n1)*.75)*(1.+.22*n2); if(a+q*9.<19.5||q>.40){ L=10.; K=3.4; ti=vec3(1.45,1.3,1.18); } else if(q<-.40){ L=6.; K=1.5; ti=vec3(.95,.86,.90); } }
    if(ico>0.&&bo<.5){ L=4.; K=5.; ti=mix(vec3(.93,.80,.83),vec3(.95,.92,.86),smoothstep(-.2,.2,n2)); pe=-vec2(dFdx(ico),dFdy(ico))*0.; }
    if(s>${F1(D.scivolo[0] - 12)}&&s<${F1(D.scivolo[1] + 30)}&&h<-.5-1.2*n2){ L=4.; K=5.; ti=vec3(.98,.62,.68); }
    if(vPen<.62&&ico<0.){ float f=mod(h+1.4*n1+.5*n2,5.2); w=vec2(s,h); if(f<3.0){ L=3.; K=3.; ti=vec3(1.05,1.,.92); } else if(f<4.0){ L=8.; K=3.6; ti=vec3(.95,.90,.86); } else { L=5.; K=5.; ti=vec3(.8,.72,.66); } }
    vec2 gx=dFdx(w)/K,gy=dFdy(w)/K; if(dot(gx,gx)+dot(gy,gy)>.5){ gx*=.5; gy*=.5; } vec3 qD=vec3(w/K,L); vec4 cD=textureGrad(tCo,qD,gx,gy); diffuseColor.rgb*=cD.rgb*mix(vec3(max(ti.r,max(ti.g,ti.b))),ti,cD.a);`)
      .replace('#include <roughnessmap_fragment>', 'vec3 rD=textureGrad(tRi,qD,gx,gy).rgb; float roughnessFactor=clamp(rD.b,.16,1.);').replace('#include <normal_fragment_maps>', '{ float v2=smoothstep(90.,14.,length(vViewPosition)); if(v2>0.) normal=piega(normal,-vViewPosition,w,(rD.rg*2.-1.)*v2); }'); };
  m.customProgramCacheKey = () => 'dolceTerra'; return m; })();

// ---------- the walls of the giant cake: layers one over the other by height, with cream and jam between them ----------
// uv: metres along the wall, height; the attribute 'om': shade
let wM = null; export const tortaM = () => wM ||= (() => { const m = base({ envMapIntensity: 0.7, vertexColors: true, side: THREE.DoubleSide });
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU); sh.vertexShader = 'varying vec2 vPu;\n' + sh.vertexShader.replace('#include <color_vertex>', '#include <color_vertex>\n vPu=uv;');
    sh.fragmentShader = 'varying vec2 vPu;\n' + LEGGI + sh.fragmentShader.replace('#include <color_fragment>', `
    vec2 w=vPu; float n1=vn(w*vec2(.11,.23))-.5,n2=vn(w*.8+5.)-.5,L=3.,K=3.; vec3 ti=vec3(1.); vec2 pe=vec2(0.); float y=w.y+.9*n1+.22*n2,k=floor(y/9.6),f=y-k*9.6; vec3 sp=mod(k,3.)<.5?vec3(1.06,1.,.90):mod(k,3.)<1.5?vec3(.40,.24,.17):vec3(1.15,.66,.66);
    if(f<6.6){ L=3.; K=3.; ti=sp*(.92+.3*n1); ti*=mix(1.,.62,smoothstep(.7,0.,min(f,6.6-f))); } else if(f<8.6){ L=8.; K=3.6; float c=(f-7.6); ti=vec3(1.05,1.,.95)*(1.-.18*c*c); pe.y=c*.8; } else { L=13.; K=2.6; ti=vec3(1.05,.8,.8); pe.y=(f-9.1)*1.2; }
    float ve=smoothstep(.50,.70,vn(w*vec2(.05,.03)+vec2(3.,k*7.))+.16*n2); // thin cream left by the knife here and there
    vec2 gx=dFdx(w)/K,gy=dFdy(w)/K; vec3 qD=vec3(w/K,L); vec4 cD=textureGrad(tCo,qD,gx,gy); vec3 cT=cD.rgb*mix(vec3(max(ti.r,max(ti.g,ti.b))),ti,cD.a); if(ve>.004) cT=mix(cT,textureGrad(tCo,vec3(w/3.6,8.),dFdx(w)/3.6,dFdy(w)/3.6).rgb*vec3(1.0,.96,.90),ve*.93); diffuseColor.rgb*=cT*vColor;`)
      .replace('#include <roughnessmap_fragment>', 'vec3 rD=textureGrad(tRi,qD,gx,gy).rgb; float roughnessFactor=clamp(rD.b,.16,1.);').replace('#include <normal_fragment_maps>', '{ float v2=smoothstep(150.,20.,length(vViewPosition)); if(v2>0.) normal=piega(normal,-vViewPosition,w,((rD.rg*2.-1.)+pe)*v2); }').replace('#include <emissivemap_fragment>', MOLLE('.12')); };
  m.customProgramCacheKey = () => 'dolceTorta'; return m; })();

// ---------- the sea of strawberry milk the country lies in ----------
let maM = null; export const mareM = () => maM ||= (() => { const m = base({ roughness: 0.22, envMapIntensity: 0.9 });
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU); sh.vertexShader = 'varying vec2 vPu;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vPu=(modelMatrix*vec4(position,1.)).xz;');
    sh.fragmentShader = 'varying vec2 vPu; float vaM;\n' + LEGGI + sh.fragmentShader.replace('#include <color_fragment>', '{ vec2 p=vPu*.0062; float a=vn(p+vec2(uT*.010,0.)),b=vn(p*2.3+a*1.7+vec2(0.,uT*.012)); float st=smoothstep(.30,.62,b)*.8; vaM=b; diffuseColor.rgb=mix(vec3(.93,.52,.55),vec3(.98,.86,.80),st); }')
      .replace('#include <normal_fragment_maps>', '{ float v2=smoothstep(500.,30.,length(vViewPosition)); vec2 q=vec2(vn(vPu*.11+uT*.10),vn(vPu*.13+9.-uT*.08))-.5; normal=normalize(normal+(viewMatrix*vec4(q.x*.16*v2,0.,q.y*.16*v2,0.)).xyz); }'); };
  m.customProgramCacheKey = () => 'dolceMare'; return m; })();

// ---------- chocolate and syrup ----------
// a thick liquid that flows slowly: uv in metres (x along the flow). uCo: its colour, uCh: the colour of the streaks, uVe: how fast
export function liquidoM({ colore, strie, corre = 1.2, molle = 0 }) { const m = base({ roughness: 0.14, envMapIntensity: 1.15 }); const U = { uCo: colore.isColor ? { value: colore } : colore, uCh: { value: strie }, uVe: { value: corre }, uMo: { value: molle } }; m.userData.U = U;
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU, U); sh.vertexShader = 'varying vec2 vPu;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vPu=uv;');
    sh.fragmentShader = 'varying vec2 vPu; uniform vec3 uCo,uCh; uniform float uVe,uMo; vec2 onda;\n' + LEGGI + sh.fragmentShader.replace('#include <color_fragment>', `
    { vec2 p=vPu*vec2(.055,.085); float t=uT*uVe; p.x-=t*.055; vec2 q=vec2(vn(p+vec2(0.,uT*.03)),vn(p+vec2(5.2,1.3)-uT*.02)); vec2 r=p*1.4+q*2.3; float e=.12,a=vn(r),b=vn(r+vec2(e,0.)),c=vn(r+vec2(0.,e)),d=vn(r*2.7+3.); onda=vec2(a-b,a-c)/e; float st=smoothstep(.50,.62,fract(a*3.1+q.x*1.3))*smoothstep(.86,.70,fract(a*3.1+q.x*1.3)); float vic=smoothstep(260.,30.,length(vViewPosition)); onda+=vic*.30*(vec2(vn(vPu*.9-uT*.5),vn(vPu*.9+9.+uT*.4))-.5);
      diffuseColor.rgb=mix(uCo*(.80+.45*d),uCh,st*.42*(.35+.65*q.y)); }`)
      .replace('#include <normal_fragment_maps>', 'normal=normalize(normal+(viewMatrix*vec4(onda.x*.30,0.,onda.y*.30,0.)).xyz);').replace('#include <emissivemap_fragment>', MOLLE('uMo')); };
  m.customProgramCacheKey = () => 'dolceLiquido'; return m; }
// the same liquid that falls: uv.x along the edge in metres, uv.y how far down (metres)
export function cadutaM(U) { const m = base({ roughness: 0.16, envMapIntensity: 1.1, side: THREE.DoubleSide });
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, DU, U); sh.vertexShader = 'varying vec2 vPu;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vPu=uv;');
    sh.fragmentShader = 'varying vec2 vPu; uniform vec3 uCo,uCh; vec2 onda;\n' + LEGGI + sh.fragmentShader.replace('#include <color_fragment>', `
    { vec2 p=vec2(vPu.x*.42,sqrt(vPu.y+1.)*1.15-uT*1.05); float a=vn(p*vec2(1.6,.55)),b=vn((p+vec2(.10,0.))*vec2(1.6,.55)),c=vn(p*vec2(5.,1.1)+4.),st=smoothstep(.52,.70,c)*.5; onda=vec2((a-b)/.10+.6*(c-.5),0.); diffuseColor.rgb=mix(uCo*(.62+.8*a),uCh,st*.6); }`)
      .replace('#include <normal_fragment_maps>', 'normal=normalize(normal+normalize(cross(normal,vec3(0.,1.,0.)))*onda.x*.55);'); };
  m.customProgramCacheKey = () => 'dolceCade'; return m; }
