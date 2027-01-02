// «Il vassoio» (course 203), everything one sees: a silver tray chased with feathers that balances on a cloud of whipped cream, in the middle of a cup of hot chocolate, on the table of a cafe' in the afternoon.
// One metre of the game is 0.8 true millimetres: a lump of sugar is as big as a house, and the cafe' behind is soft as in a photograph taken from very near. The chocolate, its waves and the rules are in vassoio.js.
// Shapes and pictures: art/blender/vassoio.py and caffe.py, art/vassoio_piume.py, packed by art/vassoio_pacco.py in modelli/vassoio.json.
//   CIOCC            how high the chocolate stands (77 m wide, half)
//   formeLoad()      -> a promise: the file has arrived
//   tavola(r, G, LOW) builds all into G (origin = the middle of the tray, y 0 = where the wheels run) -> { vassoio, cucchiaino, luce, sotto, tick, via }
//   zolletta() ciliegia() cialda() biscotto() caramella() marshmallow(pink) -> a new object each time, one shape and one surface for all
//   SOLE_TAZZA, uVN  for whoever draws inside the cup: float soleTazza(vec3 p, vec3 L), how much sun arrives at p (the rim and the tray are in the way; uVN = the up of the tray)
import * as THREE from 'three';
import { rumoreU, RUMORE } from './core.js'; import { testo } from './rete.js'; import { colonne, indici, figura } from './batteria_forme.js'; import { allaScheda } from './mattoni.js'; import { segnaposto } from './lesto.js';

export const CIOCC = -16;
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), C = h => new THREE.Color(h), vuota = () => ({ value: segnaposto }), DIR = V(-0.314, 0.545, 0.778).normalize(), PI2 = Math.PI * 2;
const ORLO = 83.2, RAGGIO = 42; // the rim of the cup, the floor of the tray
const U = { tDo: vuota(), tDd: vuota(), tPi: vuota(), tMe: vuota(), tGh: vuota(), tCa: vuota(), tGi: vuota() };
let D = null, chiesta = null; const G_ = {};
export const formeLoad = () => chiesta ||= fetch(new URL('./modelli/vassoio.json', import.meta.url)).then(async r => { if (!r.ok) throw new Error('vassoio'); const d = JSON.parse(await testo(r, 'modelli/vassoio.json')), k = ['tDo', 'tDd', 'tPi', 'tMe', 'tGh', 'tCa', 'tGi'], T = await Promise.all(d.foto.map((f, i) => figura(f, i === 0 || i > 3)));
  T.forEach((t, i) => { if (i === 2 || i === 4) t.wrapS = THREE.RepeatWrapping; if (i === 2) t.wrapT = THREE.RepeatWrapping; if (i > 4) { t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; t.wrapS = THREE.RepeatWrapping; } U[k[i]].value = t; allaScheda(t); }); d.foto = null; D = d; }).catch(e => { chiesta = null; throw e; });
export const formePronte = () => !!D;
const forma = n => G_[n] ||= pezzo(D.forme[n]);
function pezzo(q) { const g = new THREE.BufferGeometry(), p = colonne(q.p, q.n, 3, Uint16Array), P = new Float32Array(p.length), u = colonne(q.u, q.n, 2, Uint16Array), W = new Float32Array(u.length), c = colonne(q.c, q.n, 4, Int8Array), K = new Uint8Array(c.length); for (let i = 0; i < p.length; i++) P[i] = q.lo[i % 3] + p[i] * q.s; for (let i = 0; i < u.length; i++) W[i] = u[i] / 8192; for (let i = 0; i < c.length; i++) K[i] = c[i] + 128; g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(colonne(q.N, q.n, 3, Int8Array), 3, true)); g.setAttribute('aQ', new THREE.BufferAttribute(W, 2)); g.setAttribute('aC', new THREE.BufferAttribute(K, 4, true)); g.setIndex(new THREE.BufferAttribute(indici(q.i, q.t), 1)); g.attributes.position.version ||= 1; g.computeBoundingSphere(); return g; }

// ---------- the surfaces ----------
// how much sun arrives inside the cup: over the rim, and past the tray
export const uVN = { value: V(0, 1, 0) };
export const SOLE_TAZZA = `uniform vec3 uVN;
float soleTazza(vec3 p, vec3 L){ float a=(6.5-p.y)/L.y, s=1.; if(a>0.) s=1.-smoothstep(${(ORLO - 2.2).toFixed(1)}-a*.02,${(ORLO - 1.2).toFixed(1)}+a*.02,length(p.xz+L.xz*a)); float k=-dot(uVN,p)/dot(uVN,L); if(k>0.) s*=smoothstep(42.6-k*.03,43.6+k*.03,length(p+L*k)); return s; }
`;
const PENDE = 'vec3 pende(vec3 n,vec3 vP,vec2 uv,vec2 sl,float k){ vec3 q0=dFdx(vP),q1=dFdy(vP); vec2 a=dFdx(uv),b=dFdy(uv); vec3 r1=cross(q1,n),r2=cross(n,q0),T=r1*a.x+r2*b.x,B=r1*a.y+r2*b.y; float de=max(dot(T,T),dot(B,B)),q=de>0.?inversesqrt(de):0.; return normalize(n+(T*sl.x+B*sl.y)*q*k); }\n';
// sweets, silver and gold: the fourth number of a point says which
export const dolceM = new THREE.MeshStandardMaterial({ roughness: 0.8 }); dolceM.customProgramCacheKey = () => 'vassoio dolci';
dolceM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { tDo: U.tDo, tDd: U.tDd });
  sh.vertexShader = 'attribute vec2 aQ; attribute vec4 aC; varying vec2 vQ; varying vec4 vC;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vQ=aQ; vC=aC;');
  sh.fragmentShader = 'uniform sampler2D tDo, tDd; varying vec2 vQ; varying vec4 vC; vec4 tip;\n' + PENDE + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
 { float k=vC.a*255.; tip=vec4(step(30.,k)*step(k,90.),step(90.,k)*step(k,150.),step(150.,k)*step(k,205.),step(205.,k)); } diffuseColor.rgb=texture2D(tDo,vQ).rgb*vC.rgb*vC.rgb; float opa=1.-tip.x-tip.y-tip.z-tip.w; diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(dot(diffuseColor.rgb,vec3(.3,.59,.11))),diffuseColor.rgb,.80)*1.08,opa); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.97,.955,.93),.42*tip.w);`)
    .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=.82-.66*tip.x-.54*tip.y-.56*tip.z-.40*tip.w;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=.94*(tip.y+tip.z);')
    .replace('#include <normal_fragment_maps>', 'normal=pende(normal,-vViewPosition,vQ,(texture2D(tDd,vQ).rg-.5)*2.,1.-.15*tip.w);')
    .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n { vec3 vv=normalize(vViewPosition); float f=1.-abs(dot(normal,vv)); if(tip.w>.5){ vec2 gq=vQ*vec2(520.,195.); float gh=fract(sin(dot(floor(gq),vec2(12.9898,78.233)))*43758.5453); totalEmissiveRadiance+=vec3(1.5,1.4,1.2)*step(.955,gh)*smoothstep(.90,1.,sin(gh*977.+dot(vv,vec3(37.,53.,41.))*1.6))*smoothstep(1.3,.5,fwidth(gq.x)+fwidth(gq.y)); } totalEmissiveRadiance+=diffuseColor.rgb*(tip.w*vec3(.34,.31,.28)+tip.x*(.10+.55*f*f)*vec3(1.,.35,.30)); }'); };
// the floor of the tray: five rings of feathers that grow from the middle outwards, a crown of small golden ones that says where it ends, the medal
const pianoM = new THREE.MeshStandardMaterial({ roughness: 0.25, metalness: 0.74 }); pianoM.customProgramCacheKey = () => 'vassoio piano';
pianoM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { tPi: U.tPi, tMe: U.tMe, tNz: rumoreU });
  sh.vertexShader = 'attribute float aA; varying vec3 vPo; varying vec3 vTa, vRa;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vPo=vec3(position.xz,aA); vTa=normalMatrix*vec3(cos(aA),0.,-sin(aA)); vRa=normalMatrix*vec3(sin(aA),0.,cos(aA));');
  sh.fragmentShader = 'uniform sampler2D tPi, tMe; varying vec3 vPo; varying vec3 vTa, vRa; vec3 pla; float erre, oroK; uniform mat3 normalMatrix;\n' + RUMORE + '\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
 erre=length(vPo.xy); bool cen=erre<6.4; float an=vPo.z*5.0929582; if(cen) pla=texture2D(tMe,vec2(vPo.x,-vPo.y)*.078125+.5).rgb; else pla=texture2D(tPi,erre>37.6?vec2(an*4.,(erre-37.6)*.147059):vec2(an,log(erre*.15625)*1.4116318)).rgb;
 float meO=0.; if(cen){ meO=smoothstep(.45,.55,pla.b); pla.b=clamp((pla.b-.55*meO)*2.2,0.,1.); } float pe=fwidth(erre), so=smoothstep(.10+pe,.02,abs(erre-37.6))+smoothstep(.10+pe,.02,abs(erre-41.))+smoothstep(.10+pe,.02,abs(erre-6.45)); so=min(so,1.); pla=mix(pla,vec3(.5,.5,1.),so*.8);
 oroK=max(smoothstep(37.6-pe,37.6+pe,erre),max(meO,smoothstep(5.48-pe,5.48+pe,erre)*step(erre,6.4))); float nu=vn(vPo.xy*.09)*.6+vn(vPo.xy*.31)*.4;
 diffuseColor.rgb=mix(vec3(.765,.815,.885),vec3(1.,.70,.41),oroK)*(.93+.14*nu)*(1.-.80*pla.b);`)
    .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=roughness+.30*pla.b+.07*(nu-.5);')
    .replace('#include <normal_fragment_maps>', 'vec2 inc=(pla.rg-.5)*2.; normal=normalize(normal+(erre<6.4?normalMatrix*vec3(inc.x,0.,-inc.y):vTa*inc.x+vRa*inc.y)*1.15);')
    .replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n reflectedLight.directSpecular=min(reflectedLight.directSpecular,vec3(1.5,1.35,1.1));'); };
// porcelain: the cup inside and out, its handle, the saucer
const porcM = new THREE.MeshStandardMaterial({ roughness: 0.2, metalness: 0 }); porcM.customProgramCacheKey = () => 'vassoio porcellana';
porcM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { tGh: U.tGh, tNz: rumoreU, uVN, uSoT: { value: DIR } });
  sh.vertexShader = 'attribute vec3 aT; varying vec3 vT, vPo;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vT=aT; vPo=position;');
  sh.fragmentShader = 'uniform sampler2D tGh; uniform vec3 uSoT; varying vec3 vT, vPo; float oroP;\n' + SOLE_TAZZA + RUMORE + '\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
 { vec3 b=vec3(.90,.875,.83); oroP=0.; float y=vT.y, zo=vT.z, pe=fwidth(y); if(zo<.5){ vec3 gh=texture2D(tGh,vec2(vT.x,clamp((y+5.2)/8.2,0.,1.))).rgb; float q=step(-5.2,y)*step(y,3.); vec3 blu=mix(vec3(.018,.100,.27),vec3(.085,.25,.45),gh.b); b=mix(b,blu,gh.r*q); oroP=max(gh.g*q,smoothstep(4.9-pe,4.9+pe,y)); }
 else if(zo<1.5){ float d=abs(y+10.); b=mix(b,vec3(.035,.115,.20),smoothstep(3.1+pe,3.1-pe,d)); oroP=max(smoothstep(.45+pe,.45-pe,abs(d-4.)),max(smoothstep(4.9-pe,4.9+pe,y),smoothstep(-55.-pe,-55.+pe,-abs(y+56.)-54.5))); }
 else if(zo<2.5){ b=mix(b,vec3(.035,.115,.20),smoothstep(2.2+pe,2.2-pe,abs(y-88.))); oroP=max(smoothstep(.4+pe,.4-pe,abs(y-84.6)),smoothstep(98.2-pe,98.2+pe,y)); } else oroP=smoothstep(.16,.10,abs(y));
 b=mix(b,vec3(1.,.70,.41),oroP); diffuseColor.rgb=b; }`)
    .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(roughness,.28,oroP);').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=.9*oroP;')
    .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
 { float so=soleTazza(vPo,uSoT); if(vT.z>.5) so*=smoothstep(-.25,.25,dot(normalize(vPo.xz),uSoT.xz)); reflectedLight.directDiffuse*=so; reflectedLight.directSpecular*=so; float g=vT.z<.5?smoothstep(5.,-17.,vPo.y):.25; reflectedLight.indirectDiffuse*=mix(vec3(1.),vec3(.78,.60,.46),g); reflectedLight.indirectSpecular*=mix(vec3(1.),vec3(.45,.30,.20),g);
 float f=vn(vec2(vT.x*9.,3.))*1.1+vn(vec2(vT.x*31.,7.))*.5, cio=vT.z<.5?smoothstep(-14.9+f,-15.5+f,vPo.y):0.; reflectedLight.directDiffuse*=mix(vec3(1.),vec3(.235,.135,.082),cio); reflectedLight.indirectDiffuse*=mix(vec3(1.),vec3(.27,.165,.105),cio); }`); };
// the whipped cream: its top follows the tray, and it swells where the tray goes down
const uVQ = { value: new THREE.Quaternion() }, pannaM = new THREE.MeshStandardMaterial({ roughness: 0.62 }); pannaM.customProgramCacheKey = () => 'vassoio panna';
pannaM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uVQ, uVN, uSoT: { value: DIR } });
  sh.vertexShader = 'uniform vec4 uVQ; attribute vec4 aC; varying vec3 vC, vPo;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
 { float w=smoothstep(-15.,-3.2,position.y); vec3 q=position+2.*cross(uVQ.xyz,cross(uVQ.xyz,position)+uVQ.w*position); float giu=position.y-q.y; transformed=mix(position,q,w); transformed.xz*=1.+.016*max(giu,0.)*(1.-w)*smoothstep(-19.,-15.,position.y); } vC=aC.rgb*aC.rgb; vPo=transformed;`);
  sh.fragmentShader = 'uniform vec3 uSoT; varying vec3 vC, vPo;\n' + SOLE_TAZZA + sh.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\n diffuseColor.rgb=vC;').replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n reflectedLight.directDiffuse*=soleTazza(vPo*1.02,uSoT); reflectedLight.indirectDiffuse*=mix(vec3(1.02,.95,.86),vec3(.86,.68,.52),smoothstep(-8.,-18.,vPo.y)); reflectedLight.indirectDiffuse+=vC*vec3(.10,.075,.05);'); };
// the cafe', as a lens in the middle of the cup sees it
const caffeM = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, toneMapped: false, uniforms: { tCa: U.tCa }, vertexShader: 'varying vec3 vD; void main(){ vD=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: 'uniform sampler2D tCa; varying vec3 vD; vec3 morbido(vec2 e){ vec2 s=vec2(2048.,512.), p=e*s-.5, f=fract(p), i=p-f, f2=f*f, f3=f2*f, w0=(1.-f)*(1.-f)*(1.-f)/6., w1=(4.-6.*f2+3.*f3)/6., w3=f3/6., w2=1.-w0-w1-w3, a=w0+w1, b=w2+w3, h=(i-.5+w1/a)/s, k=(i+1.5+w3/b)/s; return a.y*(a.x*textureLod(tCa,h,0.).rgb+b.x*textureLod(tCa,vec2(k.x,h.y),0.).rgb)+b.y*(a.x*textureLod(tCa,vec2(h.x,k.y),0.).rgb+b.x*textureLod(tCa,k,0.).rgb); } void main(){ vec3 d=normalize(vD); vec2 u=vec2(.5+atan(d.x,-d.z)*.15915494,clamp((asin(clamp(d.y,-1.,1.))*57.29578+12.)/90.,.003,.997)); float n=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))); vec3 c=morbido(u); gl_FragColor=vec4(c,1.);\n#include <colorspace_fragment>\n gl_FragColor.rgb+=(n-.5)/255.; }' });
const giroM = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, toneMapped: false, uniforms: { tGi: U.tGi }, vertexShader: 'varying vec3 vD; void main(){ vD=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: 'uniform sampler2D tGi; varying vec3 vD; void main(){ vec3 d=normalize(vD); vec3 c=textureLod(tGi,vec2(.5+atan(d.x,-d.z)*.15915494,asin(clamp(d.y,-1.,1.))*.31830989+.5),0.).rgb; float l=dot(c,vec3(.2126,.7152,.0722)); gl_FragColor=vec4(c*(1.+3.2*smoothstep(.62,1.,l)),1.); }' });

// ---------- shapes made here: what is only turned on a lathe ----------
class Cocci { constructor() { this.p = []; this.t = []; this.i = []; }
  pelle(R, W, f) { const k = this.p.length / 3; for (let j = 0; j < R; j++) for (let i = 0; i < W; i++) { const q = f(i / (W - 1), j / (R - 1), i, j); this.p.push(q[0], q[1], q[2]); this.t.push(q[3], q[4], q[5]); if (i && j) { const a = k + (j - 1) * W + i - 1; this.i.push(a, a + W, a + 1, a + 1, a + W, a + W + 1); } } }
  // a profile [[r, y]...] turned round; zona and what the surface wants to know of every point of the profile
  tornio(pr, n, zona, che = (r, y) => y) { this.pelle(pr.length, n + 1, (u, v, i, j) => { const a = i / n * PI2, [r, y] = pr[j]; return [r * Math.sin(a), y, r * Math.cos(a), i / n * 16, che(r, y), zona]; }); }
  fatta() { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('aT', new THREE.Float32BufferAttribute(this.t, 3)); g.setIndex(this.i); g.computeVertexNormals(); g.attributes.position.version ||= 1; g.computeBoundingSphere(); return g; } }
const sul = (P, t) => { const x = t * (P.length - 1), i = Math.min(P.length - 2, Math.floor(x)), f = x - i, a = P[Math.max(0, i - 1)], b = P[i], c = P[i + 1], d = P[Math.min(P.length - 1, i + 2)]; return b.map((_, k) => 0.5 * (2 * b[k] + (c[k] - a[k]) * f + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * f * f + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * f * f * f)); };
function cuciGiro(g, n) { const N = g.attributes.normal, P = g.attributes.position, M = new Map(); for (let i = 0; i < P.count; i++) { const k = Math.round(P.getX(i) * 50) + '/' + Math.round(P.getY(i) * 50) + '/' + Math.round(P.getZ(i) * 50), q = M.get(k); if (q) q.push(i); else M.set(k, [i]); } for (const l of M.values()) if (l.length > 1) { let x = 0, y = 0, z = 0; for (const i of l) { x += N.getX(i); y += N.getY(i); z += N.getZ(i); } const d = Math.hypot(x, y, z) || 1; for (const i of l) N.setXYZ(i, x / d, y / d, z / d); } return g; }
function tazzaG(LOW) { const c = new Cocci(), n = LOW ? 64 : 128, arco = (x, y, r, a, b, k) => Array.from({ length: k + 1 }, (_, i) => { const t = a + (b - a) * i / k; return [x + r * Math.cos(t), y + r * Math.sin(t)]; });
  c.tornio([[75.6, -19.5], [77.0, -16], [78.2, -11.5], [79.3, -6.5], [80.2, -1.5], [80.9, 2.2], ...arco(ORLO, 5.6, 1.75, Math.PI, Math.PI * 0.5, 5)], n, 0);
  c.tornio([...arco(ORLO, 5.6, 1.75, Math.PI * 0.5, 0, 5), [84.7, 1.5], [83.9, -5], [82.1, -14], [78.6, -24], [72.0, -35], [62.0, -44.5], [50, -51], [42, -54], [40.2, -55.6], [40.6, -57.6]], n, 1);
  c.tornio([[38, -57.0], [60, -56.9], [72, -55.2], [86, -51.2], [97.5, -47.2], [100, -46.4], [100.6, -46.9], [97, -49], [80, -55], [60, -58]], n, 2, r => r);
  const H = [[81.5, -3.5], [92, 6.5], [104, 15.2], [116, 13.5], [122, 2], [118, -12], [106, -24], [90, -30.5], [74, -33.5]], m = LOW ? 16 : 34, k = LOW ? 8 : 14, A = -Math.PI / 2; // the handle
  c.pelle(m, k + 1, (u, v) => { const q = sul(H, v), d = sul(H, Math.min(1, v + 0.01)), e = sul(H, Math.max(0, v - 0.01)), dx = d[0] - e[0], dy = d[1] - e[1], l = Math.hypot(dx, dy) || 1, t = -u * PI2, w = 4.4 + 2.2 * Math.pow(Math.abs(2 * v - 1), 3), h = 2.9 + 1.3 * Math.pow(Math.abs(2 * v - 1), 4), r = q[0] + -dy / l * h * Math.sin(t), y = q[1] + dx / l * h * Math.sin(t), z = w * Math.cos(t); return [Math.sin(A) * r + Math.cos(A) * z, y, Math.cos(A) * r - Math.sin(A) * z, 0, u < 0.5 ? 9 : (u - 0.75) * 2, 3]; });
  return cuciGiro(c.fatta()); }
function pianoG(LOW) { const n = LOW ? 64 : 128, R = [0.02]; for (let r = 6.4; r < 40.5; r *= LOW ? 1.16 : 1.085) R.push(r); R.push(41.02); const p = [], a = [], ix = [], no = []; R.forEach((r, j) => { for (let i = 0; i <= n; i++) { const t = i / n * PI2; p.push(r * Math.sin(t), 0, r * Math.cos(t)); no.push(0, 1, 0); a.push(t); if (i && j) { const k = (j - 1) * (n + 1) + i - 1; ix.push(k, k + n + 1, k + 1, k + 1, k + n + 1, k + n + 2); } } }); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(no, 3)); g.setAttribute('aA', new THREE.Float32BufferAttribute(a, 1)); g.setIndex(ix); g.attributes.position.version ||= 1; g.computeBoundingSphere(); return g; }
const marsG = {}; function marsh(rosa) { const q = D.forme.caramella, s = pezzo(q), u = s.attributes.aQ.getX(0), w = s.attributes.aQ.getY(0); s.dispose(); const pr = [[0.01, -2.7], [3.0, -2.75], [3.9, -2.35], [4.35, -1.5], [4.45, 0], [4.35, 1.5], [3.9, 2.35], [3.0, 2.75], [0.01, 2.7]], n = 24, p = [], Q = [], c = [], ix = []; const col = rosa ? [244, 196, 200] : [253, 248, 240]; pr.forEach(([r, y], j) => { for (let i = 0; i <= n; i++) { const t = i / n * PI2, k = 1 + 0.025 * Math.sin(t * 3 + y) + 0.02 * Math.sin(t * 5 - y * 2); p.push(r * k * Math.sin(t), y, r * k * Math.cos(t)); Q.push(u, w); c.push(...col, 0); if (i && j) { const a = (j - 1) * (n + 1) + i - 1; ix.push(a, a + 1, a + n + 1, a + 1, a + n + 2, a + n + 1); } } }); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('aQ', new THREE.Float32BufferAttribute(Q, 2)); g.setAttribute('aC', new THREE.BufferAttribute(new Uint8Array(c), 4, true)); g.setIndex(ix); g.computeVertexNormals(); g.attributes.position.version ||= 1; return cuciGiro(g); }

// ---------- the sweets that fall, roll and float ----------
const dolce = (g, ombra = true) => { const m = new THREE.Mesh(g, dolceM); m.castShadow = ombra; m.receiveShadow = true; m.userData.keep = true; return m; };
export const zolletta = () => dolce(forma('zolletta')), ciliegia = () => dolce(forma('ciliegia')), cialda = () => dolce(forma('cialda')), biscotto = () => dolce(forma('biscotto')), caramella = () => dolce(forma('caramella')), marshmallow = rosa => dolce(marsG[+!!rosa] ||= marsh(rosa));

// ---------- the whole ----------
export const materie = () => [dolceM, pianoM, porcM, pannaM, caffeM]; // (to prepare them before the start)
const LUCE = { h: C(0xfff1dc), g: C(0xd9b391), sun: C(0xffdca8), dir: DIR, fog: C(0xd9c5a6), si: 2.6, hi: 1.25, exp: 0.66, env: null, envI: 0.95, d: 0.00002, chiusa: true };
export function tavola(renderer, G, LOW = false) {
  const vassoio = new THREE.Group(), cucchiaino = new THREE.Group(), mio = [], mette = (g, m, dove, ombra, riceve = true) => { const o = new THREE.Mesh(g, m); o.castShadow = ombra && !LOW; o.receiveShadow = riceve; o.userData.keep = o.userData.vivo = true; dove.add(o); return o; }; vassoio.userData.vivo = cucchiaino.userData.vivo = true;
  const pg = pianoG(LOW), tg = tazzaG(LOW), sg = new THREE.SphereGeometry(430, 48, 28); mio.push(pg, tg, sg); const L = LOW ? '_l' : '';
  mette(pg, pianoM, vassoio, false); mette(forma('bordo' + L), dolceM, vassoio, false); for (const s of [0, Math.PI]) mette(forma('manico' + L), dolceM, vassoio, true).rotation.y = s;
  const c = mette(tg, porcM, G, false, false), p = mette(forma('panna' + L), pannaM, G, false, false), k = mette(forma('cucchiaino' + L), dolceM, cucchiaino, false, false); k.rotation.y = -0.73; // (towards 318 degrees: between the window and the biscuits)
  const s = mette(sg, caffeM, G, false, false); s.position.y = 11; s.renderOrder = -5; s.frustumCulled = false; G.add(vassoio, cucchiaino);
  const pm = new THREE.PMREMGenerator(renderer), sc = new THREE.Scene(), o = new THREE.Mesh(new THREE.SphereGeometry(10, 32, 20), giroM); sc.add(o); const env = pm.fromScene(sc, 0.01, 0.1, 40); o.geometry.dispose(); pm.dispose(); const luce = { ...LUCE, env: env.texture };
  const sotto = Q => { uVQ.value.copy(Q); uVN.value.set(0, 1, 0).applyQuaternion(Q); };
  return { vassoio, cucchiaino, luce, sotto, tick() { sotto(vassoio.quaternion); }, via() { for (const g of mio) g.dispose(); for (const n in G_) { G_[n].dispose(); delete G_[n]; } for (const n in marsG) { marsG[n].dispose(); delete marsG[n]; } env.dispose(); uVQ.value.identity(); uVN.value.set(0, 1, 0); G.remove(vassoio, cucchiaino, c, p, s); } };
}
