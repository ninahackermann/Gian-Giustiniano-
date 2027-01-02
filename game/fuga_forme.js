// «Fuga sul ghiaccio» (course 208), everything one sees: a bright polar day, the pack as far as the mountains, a channel full of slabs, and the ice-breaker that waits at the end of it. The rules are in fuga.js.
// Shapes: the slabs of lastre.js; the ship (art/blender/nave.py) and the icebergs (art/blender/iceberg.py) in modelli/pacco_artico_1.json; everything else is code.
//   KL, LU, LA, TOP          how much bigger than they were made the slabs are, how long and wide (small, middle, big), how high their top stands over the water
//   fugaLoad()               -> a promise: the shapes have arrived
//   PEZZI, CENTRI            the six floes a big slab comes apart into: their rims, seen from above, and where their middles are (in the numbers of the slab as it was made)
//   scena(r, G, LOW)         builds all into G (origin = the start, y 0 = the water, +z = where one goes, +x = the left) -> { luce, inizia, atterra, spacca, torna, pluf, soffia, ponte, tick, via }
// Nothing here is ever built while one plays: slabs, pieces, halos and banks go round and round.
import * as THREE from 'three';
import { rumoreU, RUMORE, clamp, lerp, sstep, rng } from './core.js';
import { lastra, pezzi, orlo, ghiaccioLastra, lastreLoad, MISURE } from './lastre.js';
import { loadModel, build } from './modelli.js';
import { baleneLoad, balena, sbuffo } from './balene.js';
import { calopsita } from './calopsite.js';
import { folla } from './metropolitana.js';
import { mx, unisci } from './mattoni.js';
import { bisM } from './bisarca.js';

export const KL = 1.3, LU = [18.2, 26, 36.4], LA = [13.5, 17.9, 23.4], TOP = 1.3, RIVA = 33 /* how far off the two banks are */;
export const CENTRI = [[-5.02, 4.26], [-4.13, -7.86], [-0.22, -1.03], [1.13, 9.28], [3.64, -7.81], [5.47, 2.78]];
export const PEZZI = [
  [-7.72, -2.07, -8.1, -2.87, -7.27, 2.09, -7.07, 4.17, -7.4, 8.06, -7.09, 8.77, -4.57, 11.65, -4.14, 10.86, -3.53, 10.19, -2.11, 7.92, -1.38, 6.28, -0.46, 4.75, -1.72, 3.56, -3.35, 1.52, -5.96, -0.79, -6.87, -2.32],
  [-7.89, -5.61, -8.26, -3.76, -8.1, -2.87, -7.72, -2.07, -6.87, -2.32, -6.15, -2.73, -5.55, -3.34, -3.06, -4.01, -2.37, -4.48, -1.84, -5.2, -0.44, -6.1, -0.06, -9.39, -0.08, -11.04, -0.32, -12.68, -1.39, -12.79, -3.33, -13.3, -5.01, -13.31, -5.51, -12.88, -7.52, -8.57, -7.59, -7.58, -7.87, -6.63],
  [-6.15, -2.73, -6.87, -2.32, -5.96, -0.79, -3.35, 1.52, -1.72, 3.56, -0.46, 4.75, 0.44, 4.51, 1.38, 4.6, 2.44, 3.33, 2.95, 1.74, 3.57, 1.16, 3.71, 0.29, 4.93, -0.87, 6.03, -3.07, 5.18, -3.36, 3.67, -4.34, 0.43, -5.85, -0.44, -6.1, -1.84, -5.2, -2.37, -4.48, -3.06, -4.01, -5.55, -3.34],
  [-4.14, 10.86, -4.57, 11.65, -3.91, 12.2, 0.79, 13.31, 1.61, 13.26, 5.77, 10.97, 6.66, 9.44, 7, 8.45, 6.26, 8.03, 5.4, 7.77, 4.72, 7.26, 4.19, 6.53, 3.49, 6.03, 2.66, 5.74, 1.38, 4.6, 0.44, 4.51, -0.46, 4.75, -1.38, 6.28, -2.11, 7.92, -3.53, 10.19],
  [-0.24, -11.86, -0.06, -9.39, -0.44, -6.1, 2.06, -5.13, 4.45, -3.91, 5.18, -3.36, 6.03, -3.07, 7.98, -2.94, 8.34, -5.77, 6.94, -9.37, 6.01, -10.87, 5.31, -11.25, 4.35, -11.41, 0.63, -12.63, -0.32, -12.68],
  [2.44, 3.33, 1.38, 4.6, 2.66, 5.74, 3.49, 6.03, 4.19, 6.53, 4.72, 7.26, 5.4, 7.77, 7, 8.45, 8.01, 6.77, 8.24, 6.06, 7.69, 3.2, 7.32, 1.19, 7.32, 0.02, 7.98, -2.94, 6.03, -3.07, 4.93, -0.87, 3.71, 0.29, 3.57, 1.16, 2.95, 1.74]];
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), C = h => new THREE.Color(h), PI2 = Math.PI * 2, gradi = THREE.MathUtils.degToRad, tieni = o => { o.userData.keep = o.userData.vivo = o.userData.subito = true; return o; } /* (subito: they never fade in, velo.js) */;
const DIR = V().setFromSphericalCoords(1, gradi(57), gradi(58)) /* where the light comes from: the left, a little ahead */, SOLE = V().setFromSphericalCoords(1, gradi(76), gradi(22)) /* where one sees the sun */;
const ICEBERG = ['arco', 'guglia', 'tavola', 'vela'], M_ = new THREE.Matrix4(), Q_ = new THREE.Quaternion(), E_ = new THREE.Euler(0, 0, 0, 'YXZ'), S_ = V(), T_ = V();
const PASSO = 160, GIRO = 640 /* the banks say the same thing again every 640 m */;
const FORME = {}; let chieste = null;
export const fugaLoad = () => chieste ||= Promise.all([lastreLoad(), baleneLoad(), ...['nave', ...ICEBERG.map(n => 'berg_' + n)].map(n => loadModel('artico_' + n).then(d => { FORME[n] = d; }))]).catch(e => { chieste = null; throw e; });

// ---------- what they all read ----------
const uT = { value: 0 }, uP = { value: V() } /* where the start is in the world */, uN = { value: 350 } /* where the ramp of the ship begins */, uO = { value: Array.from({ length: 6 }, () => new THREE.Vector4(0, 0, 99, 0)) } /* rings on the water: x, z, age, how high */, uS = { value: SOLE };
const ALT = `uniform float uT; uniform vec4 uO[6];
float alt(vec2 p){ float h=.060*sin(p.x*.23+uT*.80)+.050*sin(p.y*.29-uT*.93)+.032*sin((p.x+p.y)*.41+uT*1.25)+.020*sin((p.x-p.y)*.77-uT*1.6); for(int i=0;i<6;i++){ float a=uO[i].z; if(a<4.){ float d=distance(p,uO[i].xy)-a*8.; h+=uO[i].w*exp(-a*1.15)*cos(d*.95)*exp(-abs(d)*.20); } } return h; }
`;
const PENDIO = `vec2 pendio(vec2 p){ float a_=.0131*cos((p.x+p.y)*.41+uT*1.25), b_=.0154*cos((p.x-p.y)*.77-uT*1.6); vec2 g=vec2(.0138*cos(p.x*.23+uT*.80)+a_+b_,.0145*cos(p.y*.29-uT*.93)+a_-b_); for(int i=0;i<6;i++){ float a=uO[i].z; if(a<4.){ vec2 v=p-uO[i].xy; float L=max(length(v),.05), d=L-a*8.; g+=v/L*uO[i].w*exp(-a*1.15-abs(d)*.20)*(-.95*sin(d*.95)-.20*sign(d)*cos(d*.95)); } } return g; }
`;
// snow and ice turn the light with the slopes of a little height (q: how high, in metres)
const RILIEVO = 'vec3 rilievo(vec3 n,vec3 vP,float h){ vec3 q0=dFdx(vP),q1=dFdy(vP),r1=cross(q1,n),r2=cross(n,q0); float de=dot(q0,r1); return normalize(abs(de)*n-sign(de)*(dFdx(h)*r1+dFdy(h)*r2)); }\n';

// ---------- the sky: cold blue above, milk along the horizon, thin clouds of ice, the sun low on the left, white mountains far away ----------
const cieloM = (env = 0) => new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, toneMapped: false, uniforms: { uT, uS, tNz: rumoreU, uE: { value: env } },
  vertexShader: 'varying vec3 vD; void main(){ vD=position; vec4 p=projectionMatrix*modelViewMatrix*vec4(position,1.); gl_Position=p.xyww; }',
  fragmentShader: `varying vec3 vD; uniform float uT,uE; uniform vec3 uS;
${RUMORE}
float cresta(float x,float k){ float r=1.-abs(vn(vec2(x,k))*2.-1.), q=1.-abs(vn(vec2(x*2.3+5.,k+3.))*2.-1.), w=1.-abs(vn(vec2(x*5.7,k+9.))*2.-1.); return r*.52+q*.30+w*.18; }
vec3 monti(vec3 c,float a,float y,float alto,float k,float f,float velo){ float h=alto*(.30+.80*smoothstep(.25,.75,vn(vec2(a*f*.29+k,k+20.))))*cresta(a*f,k), pe=fwidth(y)+.0004, m=smoothstep(h+pe,h-pe,y); if(m<=0.) return c; float t=clamp(y/max(h,.001),0.,1.), e=.006, pend=(cresta((a+e)*f,k)-cresta((a-e)*f,k))/(2.*e*f);
 float s=vn(vec2(a*f*6.+2.4*vn(vec2(a*f*2.6,y*70.)),y*62.+k)), ru=vn(vec2(a*f*19.,y*210.+k)); float l=smoothstep(.34,.66,s*.62+ru*.30+.10-pend*.10); vec3 r=mix(vec3(.50,.66,.82),vec3(.965,.955,.935),l); r=mix(r,vec3(.855,.915,.935),clamp(velo*(1.15-.75*t),0.,1.)); return mix(c,r,m); }
void main(){ vec3 d=normalize(vD); float y=d.y, h=max(y,0.); vec3 c=mix(vec3(.875,.926,.938),vec3(.690,.852,.925),smoothstep(0.,.15,h)); c=mix(c,vec3(.385,.655,.860),smoothstep(.08,.44,h)); c=mix(c,vec3(.175,.415,.690),smoothstep(.36,.95,h));
 float an=acos(clamp(dot(d,uS),-1.,1.)); c=mix(c,vec3(1.,.955,.86),.62*exp(-an*4.6)); c+=vec3(.09,.075,.04)*exp(-an*2.0);
 { vec2 p=d.xz/(h+.16); float q=vn(vec2(dot(p,vec2(.86,.50))*.62+uT*.004,dot(p,vec2(-.50,.86))*2.1)), w=vn(vec2(dot(p,vec2(.80,.60))*1.9,dot(p,vec2(-.60,.80))*7.5+uT*.006)+3.*q); float n=smoothstep(.46,.92,q*.66+w*.42); c=mix(c,vec3(.965,.975,.975),n*.56*smoothstep(.03,.22,h)*(1.-.35*smoothstep(.5,.9,h))); }
 if(y<.13&&y>-.02){ float a=atan(d.x,d.z); c=monti(c,a,y,.125,3.,7.3,.72); c=monti(c,a,y,.078,11.,11.,.46); }
 c=mix(c,vec3(1.,.99,.955),smoothstep(.034,.024,an)); c=mix(vec3(.875,.926,.938),c,smoothstep(-.004,.006,y));
 if(uE>.5){ vec3 g=mix(vec3(.60,.70,.76),vec3(.70,.80,.86),vn(d.xz*6.)); c=mix(g,c,smoothstep(-.06,.02,y)); c=pow(max(c,0.),vec3(2.2))*1.32; c+=vec3(2.5,2.35,2.1)*smoothstep(.30,.0,an)*smoothstep(-.02,.05,y); gl_FragColor=vec4(c,1.); return; }
 float n=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))); gl_FragColor=vec4(c+(n-.5)/255.,1.); }` });

// ---------- the sea: black blue, as cold seas are; near the ice it turns to turquoise, because one sees the ice go on under the water ----------
const acquaM = new THREE.MeshStandardMaterial({ roughness: 0.1, metalness: 0, envMapIntensity: 1 }); acquaM.customProgramCacheKey = () => 'artico acqua';
acquaM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uT, uO, uP, uS, uN, tNz: rumoreU });
  sh.vertexShader = 'uniform vec3 uP; varying vec3 vQ;\n' + ALT + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n { vQ=(modelMatrix*vec4(position,1.)).xyz-uP; transformed.y+=alt(vQ.xz); }');
  sh.fragmentShader = 'uniform vec3 uP,uS; uniform float uN; varying vec3 vQ; float gRu; vec3 nA;\n' + ALT + PENDIO + RUMORE + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
 { vec2 q=vQ.xz; float lo=length(vViewPosition), vi=smoothstep(150.,18.,lo), n1=vn(q*.045+uT*.012), n2=vn(q*.37-uT*.10); diffuseColor.rgb=mix(vec3(.0030,.0215,.0330),vec3(.0070,.0560,.0720),n1*.7+n2*.3);
 float ri=abs(q.x)+2.6*(vn(vec2(sign(q.x)*9.,q.y*.085))-.5)+1.4*(n2-.5), la=smoothstep(${(RIVA - 8.5).toFixed(1)},${(RIVA - 0.5).toFixed(1)},ri); la*=la; diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.045,.300,.360),la*.92);
 vec2 g=pendio(q), k=(vec2(vn(q*1.05+vec2(uT*.62,0.)),vn(q*1.05+vec2(7.,uT*.55)))-.5)*.120+(vec2(vn(q*2.9+vec2(uT*1.1,3.)),vn(q*2.9+vec2(11.,-uT*.9)))-.5)*.075*vi; k*=mix(.35,1.,vi); nA=normalize(vec3(-g.x-k.x,1.,-g.y-k.y)); gRu=mix(.24,.085,vi); }`)
    .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=gRu;').replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n normal=normalize((viewMatrix*vec4(nA,0.)).xyz);').replace('#include <lights_fragment_maps>', '#include <lights_fragment_maps>\n radiance=mix(radiance,vec3(.50,.86,1.18)*dot(radiance,vec3(.30,.50,.20)),.88); /* (what shines on it stays cold) */')
    .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
 { reflectedLight.directSpecular=min(reflectedLight.directSpecular,vec3(1.1,1.,.85)); vec3 vv=normalize(cameraPosition-uP-vQ), hh=normalize(vv+uS); float s=max(dot(normalize(nA+vec3(0.,.02,0.)),hh),0.); totalEmissiveRadiance+=vec3(1.,.95,.84)*min(pow(s,700.)*4.2,2.2)+vec3(.50,.80,.95)*pow(s,120.)*.045; }`); };
// the ice under the water round every slab: a ring that follows its rim
const aloneM = new THREE.ShaderMaterial({ side: THREE.DoubleSide, transparent: true, depthWrite: false, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, uniforms: { uT, uO, uP, tNz: rumoreU },
  vertexShader: 'attribute float aO; attribute float aF; uniform vec3 uP; varying vec3 vQ; varying float vO,vF;\n' + ALT + 'void main(){ vec4 w=modelMatrix*instanceMatrix*vec4(position,1.); vec3 q=w.xyz-uP; w.y+=alt(q.xz)+.035; vQ=w.xyz; w.xyz+=normalize(cameraPosition-w.xyz)*(.10+.0068*distance(cameraPosition,w.xyz)); /* (nearer to the eye, in the same place of the picture: the waves must not cut it, nor may it cover the rim of a slab that leans) */ vO=aO; vF=aF; gl_Position=projectionMatrix*viewMatrix*w; }',
  fragmentShader: 'uniform vec3 uP; uniform float uT; varying vec3 vQ; varying float vO,vF;\n' + RUMORE + `void main(){ vec2 q=vQ.xz-uP.xz; vec3 v=cameraPosition-vQ; float lo=length(v), n=vn(q*.42+vec2(uT*.06,-uT*.04))*.62+vn(q*1.55-uT*.11)*.38, a=smoothstep(1.02,.10,vO+(n-.5)*.62); float su=clamp(v.y/lo*2.1,.18,1.); vec3 c=mix(vec3(.055,.345,.430),vec3(.300,.740,.790),a*a); c=mix(c,vec3(.62,.90,.92),smoothstep(.10,.0,vO+(n-.5)*.10)*.55); gl_FragColor=vec4(c,a*.90*vF*su*smoothstep(420.,160.,lo)); }` });
function aloneG(Q) { const n = Q.length / 2, D = [-0.7, 0, 0.55, 1.5, 2.9], P = [], O = [], ix = []; let ar = 0; for (let a = 0; a < n; a++) { const b = (a + 1) % n; ar += Q[a * 2] * Q[b * 2 + 1] - Q[b * 2] * Q[a * 2 + 1]; } const v = ar > 0 ? 1 : -1;
  for (const d of D) for (let a = 0; a < n; a++) { const p = (a + n - 1) % n, b = (a + 1) % n, ex = Q[b * 2] - Q[p * 2], ez = Q[b * 2 + 1] - Q[p * 2 + 1], l = Math.hypot(ex, ez) || 1; P.push(Q[a * 2] + ez / l * v * d, 0, Q[a * 2 + 1] - ex / l * v * d); O.push(Math.max(0, d) / 2.9); }
  for (let j = 1; j < D.length; j++) for (let a = 0; a < n; a++) { const b = (a + 1) % n, k = (j - 1) * n; ix.push(k + a, k + n + a, k + b, k + b, k + n + a, k + n + b); } if (v > 0) ix.reverse(); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('aO', new THREE.Float32BufferAttribute(O, 1)); g.setIndex(ix); return g; }

// ---------- the pack: snow combed by the wind, blue cracks that run through it, and the wall of ice where it ends ----------
// aB.x: 1 on the wall of ice. vW: metres from the start
const SNEVE = `#include <color_fragment>
 { vec2 q=vW.xz; float lo=length(vViewPosition), vi=smoothstep(140.,26.,lo), n1=vn(q*.060), n2=vn(q*.31+3.), n3=vn(q*1.75), ve=vn(vec2(dot(q,vec2(.84,.54))*.17,dot(q,vec2(-.54,.84))*1.05)); alB=ve*.34+n2*.22+n3*.09*vi;
 vec3 c=mix(vec3(.64,.775,.885),vec3(.935,.955,.975),clamp(.42+.55*(ve-.35)+.42*(n2-.5)+.30*(n3-.5)*vi+.30*(n1-.5),0.,1.)); float fe=abs(vn(q*.040+17.+.5*vn(q*.011))-.5)+(n2-.5)*.010, cr=smoothstep(.0135,.0035,fe)*(1.-vB); c=mix(c,vec3(.070,.400,.500),cr*.86); c=mix(c,vec3(.52,.78,.86),smoothstep(.034,.012,fe)*(1.-cr)*.45*(1.-vB));
 float st=vn(vec2((q.x+q.y)*.16,vW.y*2.6)), al=clamp((vW.y+.5)/1.9,0.,1.); vec3 gh=mix(vec3(.030,.255,.335),vec3(.330,.700,.790),al*.8+.35*(st-.5)); gh=mix(gh,vec3(.80,.90,.95),smoothstep(.74,1.,al+(n3-.5)*.35)); c=mix(c,gh,vB); diffuseColor.rgb=c; gRu=mix(.90,.34,max(vB*(1.-al*.6),cr)); gLu=vec3(.020,.155,.190)*vB*(1.-.55*al); }`;
const nevata = (chiave, testa, corpo, normale) => { const m = new THREE.MeshStandardMaterial({ roughness: 0.9, metalness: 0, envMapIntensity: 0.8 }); m.customProgramCacheKey = () => 'artico ' + chiave; m.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uP, uN, uT, tNz: rumoreU });
  sh.vertexShader = 'uniform vec3 uP; uniform float uN; attribute float aB; varying float vB; varying vec3 vW;\n' + testa + sh.vertexShader.replace('#include <begin_vertex>', corpo + '\n vB=aB; vW=(modelMatrix*vec4(transformed,1.)).xyz-uP;'); if (normale) sh.vertexShader = sh.vertexShader.replace('#include <beginnormal_vertex>', normale);
  sh.fragmentShader = 'varying float vB; varying vec3 vW; float gRu,alB; vec3 gLu;\n' + RUMORE + RILIEVO + sh.fragmentShader.replace('#include <color_fragment>', SNEVE).replace('#include <roughnessmap_fragment>', 'float roughnessFactor=gRu;').replace('#include <normal_fragment_maps>', 'normal=rilievo(normal,-vViewPosition,alB*smoothstep(190.,60.,length(vViewPosition)));').replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=gLu;')
    .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
#if NUM_DIR_LIGHTS > 0
 { float nl=dot(normal,directionalLights[0].direction); reflectedLight.directDiffuse+=diffuseColor.rgb*directionalLights[0].color*vec3(.020,.036,.060)*smoothstep(-.5,.1,nl)*(1.-smoothstep(.1,.65,nl)); }
#endif`); }; return m; };
const bancoM = nevata('banco', '', '#include <begin_vertex>');
// the whole sheet in front of the ship: its rim is a wedge that goes along with her, and comes away in pieces (every column of points jumps ahead by nine metres at a time, and dips before it goes)
const foglioM = nevata('foglio', RUMORE + 'float caso_(float x){ return fract(sin(x*12.9898)*43758.5453); }\n', `float a_=uN+72.-abs(position.x)*1.409, ph_=caso_(position.x)*9., e_=(a_+ph_)/9., fr_=fract(e_), bo_=(floor(e_)+1.)*9.-ph_; vec3 transformed=vec3(position.x+1.6*(caso_(position.x+7.)-.5),position.y,bo_+position.z);
 if(position.y>0.) transformed.y+=.30+.9*(textureLod(tNz,transformed.xz*.0012,0.).r-.5)*smoothstep(4.,40.,position.z); transformed.y-=1.9*smoothstep(.78,1.,fr_)*smoothstep(11.,2.,position.z);`);

// what repeats every 640 metres, without showing it: noise on a lattice that closes
const RET = rng(8123), CASI = Array.from({ length: 4096 }, () => RET()), cas = (i, j, n) => CASI[(((i % 61) + 61) % 61) * 67 + (((j % n) + n) % n) * 131 + n * 7 & 4095];
const ret = (x, z, p) => { const n = Math.round(GIRO / p), a = x / p, b = z / p, i = Math.floor(a), j = Math.floor(b), u = (a - i) * (a - i) * (3 - 2 * (a - i)), v = (b - j) * (b - j) * (3 - 2 * (b - j)); return lerp(lerp(cas(i, j, n), cas(i + 1, j, n), u), lerp(cas(i, j + 1, n), cas(i + 1, j + 1, n), u), v); };
export const sponda = (z, v) => RIVA + 2.6 * ret(v * 30, z, 16) + 1.5 * ret(v * 70, z, 5); // where the pack ends, on the side v
const cresta = (d, z, v) => { const c = 25 + 20 * ret(v * 11 + 3, z, 40), w = (d - c) / 3.4, c2 = 78 + 30 * ret(v * 17 + 5, z, 80), w2 = (d - c2) / 7; return 3.6 * Math.exp(-w * w) * (0.25 + 1.1 * ret(v * 5 + d * 0.9, z, 8)) + 5.5 * Math.exp(-w2 * w2) * ret(v * 9 + d * 0.5, z, 20); }; // ridges, where two sheets have pushed one another up
const altoB = (d, z, v) => TOP + 0.25 + sstep(0, 1.6, d) * (0.55 + 1.3 * (ret(v * 40 + d, z, 20) - 0.4) * sstep(2, 20, d) + cresta(d, z, v)) * sstep(165, 120, d);
function bancoG(k, LOW) { const D = LOW ? [0, 1.6, 6, 14, 20, 26, 32, 38, 46, 62, 80, 100, 125, 165] : [0, 0.6, 1.6, 3.5, 6, 9, 12.5, 16, 19.5, 23, 26.5, 30, 33.5, 37, 41, 46, 54, 64, 76, 88, 102, 120, 142, 165], dz = LOW ? 8 : 4, R = PASSO / dz, P = [], N = [], B = [], ix = [];
  for (const v of [1, -1]) { const X = (d, z) => v * (sponda(z, v) + d), b0 = P.length / 3; // first the wall (two rows of its own), then the snow
    for (let j = 0; j <= R; j++) { const z = k * PASSO + j * dz, e = sponda(z + 1, v) - sponda(z - 1, v), l = Math.hypot(1, e / 2), y = altoB(0, z, v); for (const h of [-1, y]) { P.push(X(h < 0 ? -0.5 : 0, z), h, j * dz); N.push(-v / l, h < 0 ? 0 : 0.35, e / 2 / l); B.push(1); } }
    for (let j = 0; j < R; j++) { const a = b0 + j * 2; v > 0 ? ix.push(a, a + 2, a + 1, a + 1, a + 2, a + 3) : ix.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
    const b1 = P.length / 3, W = D.length; for (let j = 0; j <= R; j++) { const z = k * PASSO + j * dz; for (const d of D) { const h = altoB(d, z, v), hx = (altoB(d + 0.8, z, v) - altoB(Math.max(0, d - 0.8), z, v)) / (d < 0.8 ? 0.8 + d : 1.6), hz = (altoB(d, z + 0.8, v) - altoB(d, z - 0.8, v)) / 1.6, l = Math.hypot(hx, 1, hz); P.push(X(d, z), h, j * dz); N.push(-v * hx / l, 1 / l, -hz / l); B.push(0); } }
    for (let j = 0; j < R; j++) for (let i = 0; i < W - 1; i++) { const a = b1 + j * W + i; v > 0 ? ix.push(a, a + W, a + 1, a + 1, a + W, a + W + 1) : ix.push(a, a + 1, a + W, a + 1, a + W + 1, a + W); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('aB', new THREE.Float32BufferAttribute(B, 1)); g.setIndex(ix); g.attributes.position.version ||= 1; g.computeBoundingSphere(); return g; }
// a net of points from lists of x and z, flat
function rete(X, Z, y = 0, b = 0) { const P = [], N = [], B = [], ix = [], w = X.length; for (const z of Z) for (const x of X) { P.push(x, y, z); N.push(0, 1, 0); B.push(b); } for (let j = 0; j < Z.length - 1; j++) for (let i = 0; i < w - 1; i++) { const a = j * w + i; ix.push(a, a + w, a + 1, a + 1, a + w, a + w + 1); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('aB', new THREE.Float32BufferAttribute(B, 1)); g.setIndex(ix); g.attributes.position.version ||= 1; return g; }
const serie = (a, b, p) => { const r = []; for (let x = a; x < b + p / 2; x += p) r.push(x); return r; };
// a rim with its wall, along x at z 0, and the snow behind it (verso: 1 = the snow is towards +z)
function orloG(X, Z, verso, f = () => 0) { const P = [], N = [], B = [], ix = [], w = X.length; for (const y of [-1, TOP]) for (const x of X) { P.push(x, y, f(x)); N.push(0, y < 0 ? 0 : 0.3, -verso); B.push(1); } for (let i = 0; i < w - 1; i++) verso > 0 ? ix.push(i, i + w, i + 1, i + 1, i + w, i + w + 1) : ix.push(i, i + 1, i + w, i + 1, i + w + 1, i + w);
  const b = P.length / 3; for (const z of Z) for (const x of X) { P.push(x, TOP, z * verso + f(x) * sstep(9, 0, z)); N.push(0, 1, 0); B.push(f(0) ? 0.5 * sstep(2, 0, z) : 0); } for (let j = 0; j < Z.length - 1; j++) for (let i = 0; i < w - 1; i++) { const a = b + j * w + i; verso > 0 ? ix.push(a, a + w, a + 1, a + 1, a + w, a + w + 1) : ix.push(a, a + 1, a + w, a + 1, a + w + 1, a + w); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('aB', new THREE.Float32BufferAttribute(B, 1)); g.setIndex(ix); g.attributes.position.version ||= 1; return g; }

// ---------- icebergs: their colours come from Blender; here the grain, the layers, and the light that comes through ----------
const bergM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.5, metalness: 0, envMapIntensity: 0.85 }); bergM.customProgramCacheKey = () => 'artico iceberg';
bergM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uP, tNz: rumoreU }); sh.vertexShader = 'uniform vec3 uP; varying vec3 vW,vNo;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vW=(modelMatrix*vec4(transformed,1.)).xyz-uP; vNo=mat3(modelMatrix)*normal;');
  sh.fragmentShader = 'varying vec3 vW,vNo; float gNe,gH;\n' + RUMORE + RILIEVO + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
 { vec3 no=normalize(vNo); float la=vW.x*.7+vW.z*.7, n1=vn(vec2(la*.11,vW.y*.16)), n2=vn(vec2(la*.42,vW.y*1.5+.20*la)), n3=vn(vec2(la*1.7,vW.y*3.1)); gNe=smoothstep(.34,.66,no.y+(n1-.5)*.35+(n3-.5)*.12); gH=n2*.30+n3*.12;
 vec3 c=diffuseColor.rgb; c=mix(c*mix(vec3(.60,.82,.90),vec3(1.06,1.04,1.02),smoothstep(.2,.8,n2*.65+n1*.35)),vec3(.93,.955,.98),gNe*.9); c=mix(c,vec3(.10,.46,.58),smoothstep(.60,.72,n2)*smoothstep(.45,.62,n1)*(1.-gNe)*.45); c*=mix(.72,1.,smoothstep(-.5,5.,vW.y)); diffuseColor.rgb=c; }`)
    .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(.38,.9,gNe);').replace('#include <normal_fragment_maps>', 'normal=rilievo(normal,-vViewPosition,gH*smoothstep(260.,70.,length(vViewPosition)));')
    .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=vec3(.012,.085,.110)*(1.-gNe)*(.5+.5*smoothstep(14.,0.,vW.y));'); };

// ---------- the foam she leaves, and her steam ----------
const sciaM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3, uniforms: { uT, uO, uP, uN, tNz: rumoreU, uK: { value: 1 } },
  vertexShader: 'uniform vec3 uP; uniform float uN; varying vec3 vQ;\n' + ALT + 'void main(){ vec3 q=vec3(position.x,0.,position.z+uN); vec4 w=vec4(q+uP,1.); w.y+=alt(q.xz)+.05; vQ=w.xyz; w.xyz+=normalize(cameraPosition-w.xyz)*(1.1+.004*distance(cameraPosition,w.xyz)); gl_Position=projectionMatrix*viewMatrix*w; }',
  fragmentShader: 'uniform vec3 uP; uniform float uT,uN,uK; varying vec3 vQ;\n' + RUMORE + `void main(){ vec2 q=vQ.xz-uP.xz; float d=uN+8.-q.y, x=abs(q.x), lo=length(cameraPosition-vQ), n=vn(vec2(q.x*.55,q.y*.30)), k=0.;
 if(d>0.){ float w=10.5+d*.06; k=smoothstep(w,w*.35,x+(n-.5)*5.)*exp(-d/38.)*1.15; k=max(k,smoothstep(2.4,.2,abs(x-w*.82+(n-.5)*3.))*exp(-d/55.)*.8); } float b=q.y-uN-8., hw=10.2*smoothstep(68.,40.,b); if(b>-4.&&b<66.) k=max(k,smoothstep(3.4,.3,x-hw+(n-.5)*2.4)*step(hw-1.,x)*(.55+.45*smoothstep(20.,60.,b)));
 k*=uK; if(k<.01) discard; vec2 w_=q+vec2(vn(q*.8)*1.1,uT*.35); float r1=1.-abs(vn(w_*.62)*2.-1.), r2=1.-abs(vn(w_*1.75+3.+uT*.12)*2.-1.), g=vn(q*4.6-uT*.5), vi=smoothstep(70.,14.,lo), lace=r1*.56+r2*.44+(g-.5)*.34*vi; float d_=smoothstep(1.03-k*.60,1.16-k*.34,lace); vec3 c=mix(mix(vec3(.16,.52,.60),vec3(.46,.79,.83),k),vec3(.945,.975,.985),d_); float a=max(d_*min(1.,k*1.7)*.95,k*.62)*smoothstep(480.,240.,lo); gl_FragColor=vec4(c,a); }` });
const fumoM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, toneMapped: false, uniforms: { uT, tNz: rumoreU, uB: { value: V() } /* the mouth of the funnel */, uV: { value: 10 } },
  vertexShader: 'uniform float uT,uV; uniform vec3 uB; attribute vec3 aF; varying vec2 vU; varying float vE,vS; void main(){ float e=fract(uT*.085+aF.x), t=e/.085; vE=e; vS=aF.y; vU=uv*2.-1.; vec3 c=uB+vec3(-1.6*t+.9*sin(t*.5+aF.y*6.),3.4*t-.09*t*t+1.2*sqrt(t),-uV*t*.82); float r=1.3+1.25*t; float g=aF.z*6.28+t*.12; vec2 p=mat2(cos(g),-sin(g),sin(g),cos(g))*position.xy*2.*r; vec4 m=viewMatrix*vec4(c,1.); m.xy+=p; gl_Position=projectionMatrix*m; }',
  fragmentShader: 'varying vec2 vU; varying float vE,vS;\n' + RUMORE + 'void main(){ float r=length(vU), n=vn(vU*1.6+vS*31.)*.6+vn(vU*4.1+vS*17.)*.4, a=smoothstep(1.,.15,r+(n-.5)*.9); a*=smoothstep(0.,.05,vE)*pow(1.-vE,1.3)*.62; if(a<.008) discard; vec3 c=mix(vec3(.62,.70,.78),vec3(.985,.975,.955),clamp(.45+.5*vU.x+.25*vU.y+.5*(n-.5),0.,1.)); gl_FragColor=vec4(c,a); }' });
function fumoG(n) { const q = new THREE.PlaneGeometry(1, 1), g = new THREE.InstancedBufferGeometry(); g.index = q.index; g.attributes.position = q.attributes.position; g.attributes.uv = q.attributes.uv; const r = rng(5), A = new Float32Array(n * 3); for (let i = 0; i < n; i++) { A[i * 3] = i / n; A[i * 3 + 1] = r(); A[i * 3 + 2] = r(); } g.setAttribute('aF', new THREE.InstancedBufferAttribute(A, 3)); g.instanceCount = n; return g; }

// how high the ramp and the deck of the ship stand, z metres from where the ramp begins
export const ponte = z => z < 9.2 ? 0.95 + 2.45 * clamp(z / 9.2, 0, 1) : 3.4;
const LUCE = { h: C(0xcfe4f6), g: C(0xa9c6d2), sun: C(0xffe2ba), dir: DIR, fog: C().setRGB(0.875, 0.926, 0.938, THREE.SRGBColorSpace), si: 3.3, hi: 0.72, exp: 0.66, env: null, envI: 0.9, d: 0.00088, chiusa: true };

// the crew, perched on the rails of the two balconies: sailors with a beret and a red pompon, and the captain, who has a cap of his own
function equipaggio(dove) { const cil = (a, b, h, n = 14) => new THREE.CylinderGeometry(a, b, h, n), su = mx(0, 0.066, -0.014, 0.30, 0.30, 0.30, -0.16), basco = unisci([[cil(0.20, 0.165, 0.09), mx(0, 0.065, 0), 0xf7f3e8], [cil(0.17, 0.17, 0.05), mx(0, 0.005, 0), 0x1f3f6b], [new THREE.SphereGeometry(0.055, 10, 8), mx(0, 0.135, 0), 0xd8342c]]), cappello = unisci([[cil(0.265, 0.185, 0.10, 20), mx(0, 0.115, 0.01), 0xfbf8ef], [cil(0.185, 0.18, 0.08, 20), mx(0, 0.03, 0), 0x16263f], [cil(0.20, 0.20, 0.018, 20), mx(0, -0.004, 0.075, 0.92, 1, 0.9, 0.22), 0x10131b], [new THREE.SphereGeometry(0.036, 10, 8), mx(0, 0.045, 0.178, 1, 1, 0.5), 0xe6b52a]]);
  const X = [[-7.1, 44.7, 8.74], [4.5, 44.7, 8.74], [-5.3, 47.2, 12.22], [2.9, 47.2, 12.22], [-4.5, 44.7, 8.74], [7.1, 44.7, 8.74], [-2.9, 47.2, 12.22], [5.3, 47.2, 12.22], [0, 47.2, 12.22]], F = [folla(calopsita({}), 4, [[basco, bisM, 1, su]], dove), folla(calopsita({ v: 'lutino' }), 4, [[basco, bisM, 1, su]], dove), folla(calopsita({ v: 'bianco' }), 1, [[cappello, bisM, 1, su]], dove)], tutte = F.flatMap(f => f.parti.map(p => p.im)); for (const o of tutte) { tieni(o); o.castShadow = o.receiveShadow = false; o.visible = false; }
  return { tick(T, vede, gioia, x) { for (const o of tutte) o.visible = vede; if (!vede) return; X.forEach(([a, f, h], i) => { const q = i * 1.7, su_ = Math.max(0, Math.sin(T * 7.5 + q)) * (0.10 + 0.42 * gioia), cap = i === 8, ala = cap ? 0.25 + 0.95 * gioia * (0.5 + 0.5 * Math.sin(T * 9)) : 0.12 + (0.25 + 0.95 * gioia) * (0.5 + 0.5 * Math.sin(T * 13 + q)); M_.compose(T_.set(a, h + su_, f), Q_.setFromEuler(E_.set(0, Math.PI + clamp((a - x) * 0.05, -0.5, 0.5), 0)), S_.setScalar(cap ? 5 : 4.2)); F[i >> 2].metti(i & 3, M_, [0.10 + 0.12 * Math.sin(T * 7.5 + q), 0.35 * Math.sin(T * 1.3 + q), 0], ala); }); }, via() { for (const o of tutte) { o.removeFromParent(); o.dispose(); } basco.dispose(); cappello.dispose(); } }; }

export function scena(renderer, G, LOW = false) {
  const mio = [], metti = (g, m, { ombra = false, riceve = false, dove = G, ordine = 0 } = {}) => { const o = tieni(new THREE.Mesh(g, m)); o.castShadow = ombra && !LOW; o.receiveShadow = riceve; o.frustumCulled = false; o.renderOrder = ordine; dove.add(o); return o; }, mia = g => { mio.push(g); return g; };
  G.updateMatrixWorld(true); uP.value.setFromMatrixPosition(G.matrixWorld); for (const o of uO.value) o.set(0, 0, 99, 0);
  // the sky, and what shines back of it
  const cupola = metti(mia(new THREE.SphereGeometry(900, 40, 24)), cieloM(0), { ordine: 5 }); { const pm = new THREE.PMREMGenerator(renderer), sc = new THREE.Scene(), m = cieloM(1), o = new THREE.Mesh(new THREE.SphereGeometry(10, 32, 20), m); sc.add(o); var env = pm.fromScene(sc, 0.008, 0.1, 40); o.geometry.dispose(); m.dispose(); pm.dispose(); }
  const luce = { ...LUCE, env: env.texture };
  // the sea goes along with who plays
  const zs = []; { let z = -42, p = LOW ? 4.2 : 2.6; while (z < 900) { zs.push(z); if (z > 110) p *= 1.13; z += p; } } const mare = metti(mia(rete(serie(-54, 54, LOW ? 4.5 : 2.7), zs)), acquaM, { riceve: !LOW });
  // the pack: four pieces of 160 m that go round, each with its blocks and its icebergs
  const pz = pezzi(0).map(g => ({ g: g.children[0].geometry, x: g.position.x, z: g.position.z })), blocchiM = ghiaccioLastra({ luce: 0.45, neve: 0.85, seme: 0.37 }), banchi = [];
  const BERG = [[['vela', 1, 76, 60, 1.25, 0.6], ['guglia', -1, 98, 122, 1.35, 2.2], ['tavola', 1, 250, 110, 3.2, 0.4]], [['tavola', -1, 84, 46, 1.25, 0.3], ['guglia', 1, 118, 112, 1.6, 4.0], ['vela', -1, 232, 130, 2.9, 1.1]], [['tavola', 1, 96, 88, 1.5, 3.4], ['vela', -1, 72, 30, 1.15, 5.2], ['guglia', 1, 300, 20, 3.1, 0.9]], [['vela', 1, 70, 132, 1.05, 2.7], ['guglia', -1, 88, 84, 1.75, 0.2], ['tavola', -1, 280, 40, 3.4, 2.0]]], r = rng(77);
  const unico = (n, x, z, k, ry, dove, y = -0.6) => { const g = build(FORME['berg_' + n], { mats: { berg: bergM }, shadow: false }); g.traverse(o => { if (o.isMesh) { tieni(o); o.castShadow = o.receiveShadow = false; } }); g.position.set(x, y * k, z); g.scale.setScalar(k); g.rotation.y = ry; tieni(g); dove.add(g); return g; };
  for (let k = 0; k < 4; k++) { const g = mia(bancoG(k, LOW)), n = LOW ? 14 : 30, L = []; for (let i = 0; i < n; i++) { const v = i & 1 ? 1 : -1, z = (i + r()) / n * PASSO, c = i % 5 === 0 ? 0.8 + 2 * r() : 25 + 20 * ret(v * 11 + 3, k * PASSO + z, 40) + (r() - 0.5) * 9, q = 0.45 + 0.75 * r() * r(), e = pz[i % 6], y = altoB(c, k * PASSO + z, v), m = new THREE.Matrix4().makeTranslation(-e.x, 0.95, -e.z); E_.set((r() - 0.5) * 1.5, r() * PI2, (r() - 0.5) * 1.3); m.premultiply(M_.compose(T_.set(v * (sponda(k * PASSO + z, v) + c), y + 0.2 * q, z), Q_.setFromEuler(E_), S_.set(q, q, q))); L.push([i % 6, m]); }
    banchi.push({ k, g, blocchi: L, berg: BERG[k] }); }
  // (as many copies as one can see at once: one tile behind, five ahead)
  const VISTI = LOW ? 5 : 6, tessere = []; for (let i = 0; i < VISTI; i++) { const T = tieni(new THREE.Group()); G.add(T); tessere.push({ T, n: null, banco: metti(banchi[i % 4].g, bancoM, { dove: T, riceve: false }) }); } const perK = banchi.map(b => { const P = [0, 1].map(() => { const T = tieni(new THREE.Group()); T.visible = false; const per = [[], [], [], [], [], []]; for (const [f, m] of b.blocchi) per[f].push(m); per.forEach((M, f) => { if (!M.length) return; const o = tieni(new THREE.InstancedMesh(pz[f].g, blocchiM, M.length)); M.forEach((m, i) => o.setMatrixAt(i, m)); o.castShadow = o.receiveShadow = false; o.computeBoundingSphere(); T.add(o); }); for (const [n, v, x, z, s, ry] of b.berg) unico(n, v * (x - 9), z, s, ry, T); G.add(T); return T; }); return P; });
  const arco = unico('arco', 0, 520, 2.6, 0.06, G, -0.5), piana = [1, -1].map(v => { const o = metti(mia(rete(v > 0 ? [RIVA + 120, 420, 1700] : [-1700, -420, -RIVA - 120], [-300, 0, 300, 900, 2600], TOP + 0.2)), bancoM); return o; });
  // the start: a shelf of snow between the two banks
  const X0 = serie(-48, 48, 4), via_ = metti(mia(orloG(serie(-48, 48, 1.2), [0, 1.3, 5, 9, 18, 30, 50, 90, 170], -1, x => 0.25 + 2.3 * ret(x + 320, 7, 8) + 0.9 * ret(x + 320, 31, 2.5))), bancoM, { riceve: !LOW });
  // the sheet that is still whole, in front of the ship
  const foglio = metti(mia(orloG(X0, [0, 3, 8, 16, 30, 50, 80, 130, 200, 320, 500, 800], 1)), foglioM);
  // the ship
  const nave = tieni(build(FORME.nave, { shadow: !LOW })); nave.traverse(o => { if (o.isMesh) { tieni(o); o.frustumCulled = false; o.receiveShadow = !LOW; } }); G.add(nave); const ciurma = equipaggio(nave), scia = metti(mia(rete(serie(-22, 22, 2), serie(-110, 76, 3))), sciaM, { ordine: 3 }), fumo = metti(mia(fumoG(LOW ? 14 : 24)), fumoM, { ordine: 6 });
  // the ice under the water round the slabs, as many as one sees
  const MAX = 16, SETTI = 3, aloni = [orlo(0), orlo(1), orlo(2), ...PEZZI.map((Q, k) => Q.map((v, j) => v - CENTRI[k][j & 1]))].map((Q, i) => { const n = i < 3 ? MAX : SETTI, g = mia(aloneG(Q)), m = tieni(new THREE.InstancedMesh(g, aloneM, n)); m.frustumCulled = false; m.renderOrder = 2; m.count = 0; g.setAttribute('aF', new THREE.InstancedBufferAttribute(new Float32Array(n), 1).setUsage(THREE.DynamicDrawUsage)); m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); G.add(m); return m; });
  // crumbs of ice between the slabs
  const NB = LOW ? 50 : 110, briciole = tieni(new THREE.InstancedMesh(pz[2].g, ghiaccioLastra({ luce: 0.6, neve: 0.9, seme: 0.71 }), NB)); briciole.frustumCulled = false; briciole.castShadow = briciole.receiveShadow = false; briciole.instanceMatrix.setUsage(THREE.DynamicDrawUsage); G.add(briciole); let BR = [];
  // the slabs: a pool for each size
  const libere = [[], [], []], vive = new Map(), rotti = []; const nuova = i => { const m = ghiaccioLastra({ luce: 0.4 }), o = tieni(lastra(i, m)); o.castShadow = false; o.receiveShadow = !LOW; o.scale.setScalar(KL); o.rotation.order = 'YXZ'; o.visible = false; G.add(o); return { o, m, u: m.userData.u, i }; }; [12, 7, 7].forEach((n, i) => { for (let k = 0; k < n; k++) libere[i].push(nuova(i)); });
  for (let k = 0; k < SETTI; k++) rotti.push({ di: null, P: pezzi(2, blocchiM).map(g => { tieni(g); const o = tieni(g.children[0]); o.castShadow = false; o.receiveShadow = !LOW; g.rotation.order = 'YXZ'; g.visible = false; G.add(g); return g; }) });
  // the whales that throw back who falls in
  const bale = [0, 1].map(() => { const g = tieni(balena()); g.visible = false; g.scale.setScalar(1.35); g.castShadow = false; G.add(g); return { g, t: 9, x: 0, z: 0, h: 0, k: null }; });

  const S = { luce, ponte, nave, onda: 0, gioia: 0,
    inizia(F) { for (const [L, e] of vive) { e.o.visible = false; libere[L.i].push(e); } vive.clear(); for (const R of rotti) { R.di = null; for (const g of R.P) g.visible = false; } for (const b of bale) { b.t = 9; b.k = null; b.g.visible = false; } for (const o of uO.value) o.set(0, 0, 99, 0); arco.position.z = F.N.z + 122; arco.updateMatrix(); arco.updateMatrixWorld(true); /* (the gate of ice, just beyond the ship) */
      const c = rng(31 + F.giro); BR = []; for (let z = 6; z < F.N.z + 60; z += 1.5) { const v = c() < 0.5 ? 1 : -1, x = v * (c() < 0.55 ? RIVA - 9 + 7 * c() : 3 + 19 * c()), q = 0.10 + 0.24 * c() * c(); if (F.L.some(L => Math.abs(L.z - z) < L.hu + 2 && Math.abs(L.x - x) < L.ha + 2)) continue; BR.push({ x, z, q, a: c() * PI2, f: c() * 6, p: (c() - 0.5) * 0.3 }); } },
    onda_(x, z, k) { uO.value[S.onda++ % 6].set(x, z, 0, k); },
    atterra(k, L, v) { S.onda_(k.x, k.z, 0.018 * v); }, spacca(L) { const R = rotti.find(q => !q.di) || rotti[0]; for (const g of R.P) g.visible = false; R.di = L; for (const [x, z] of [[0, 0], [-7, 9], [7, -9]]) S.onda_(L.x + x, L.z + z, 0.30); }, torna(L) { S.onda_(L.x, L.z, 0.22); },
    pluf(k) { S.onda_(k.x, k.z, 0.55); sbuffo(uP.value.x + k.x, uP.value.y, uP.value.z + k.z, 5.2, 1.0, 1.5); },
    soffia(k) { S.onda_(k.x, k.z, 0.5); sbuffo(uP.value.x + k.x, uP.value.y + 0.4, uP.value.z + k.z + 1.5, 13, 2.2, 0.35); const b = bale.find(q => q.t > 3.2) || bale[k.io ? 0 : 1]; if (!(b.k && b.k.io && !k.io && b.t < 3.2)) Object.assign(b, { t: 0, x: k.x, z: k.z - 2.6, h: (k.x > 0 ? -1 : 1) * 0.5, k }); },
    tick(dt, F, occhio) { const io = F.io, nz = F.N.z; uT.value += dt; uN.value = nz; for (const o of uO.value) o.z += dt; cupola.position.copy(occhio).sub(uP.value); mare.position.z = io.z; for (const p of piana) p.position.z = io.z;
      // the banks go round
      const n0 = Math.floor((io.z - 70) / PASSO); for (const P of perK) for (const T of P) T.visible = false; const usati = [0, 0, 0, 0]; for (let i = 0; i < VISTI; i++) { const n = n0 + i, k = ((n % 4) + 4) % 4, T = tessere[i]; if (T.n !== n) { T.n = n; T.banco.geometry = banchi[k].g; T.T.position.z = n * PASSO; } const Q = perK[k][usati[k]++]; if (Q) { Q.visible = true; Q.position.z = n * PASSO; } } arco.visible = Math.abs(arco.position.z - io.z) < 900; via_.visible = io.z < 190;
      // the ship
      const t = F.T; nave.position.set(0, 0.10 * Math.sin(t * 0.55), nz); nave.rotation.set(0.0035 * Math.sin(t * 0.47), 0, 0.006 * Math.sin(t * 0.62 + 1)); scia.material.uniforms.uK.value = clamp(F.N.v / 8, 0.12, 1); fumoM.uniforms.uV.value += (F.N.v - fumoM.uniforms.uV.value) * (1 - Math.exp(-dt * 0.5)); fumoM.uniforms.uB.value.set(0, 21.6, nz + 58.4).add(uP.value);
      S.gioia += ((F.bordo > 0 ? 1 : sstep(90, 40, nz - io.z) * 0.7) - S.gioia) * (1 - Math.exp(-dt * 3)); ciurma.tick(t, nz - io.z < 150, S.gioia, io.x);
      // the slabs
      const A = aloni.map(() => 0), posa = (i, L, K, q) => { const k = A[i]; if (k < aloni[i].instanceMatrix.count) { A[i]++; aloni[i].setMatrixAt(k, M_.compose(T_.set(L.x, 0, L.z), Q_.setFromEuler(E_.set(0, L.a, 0)), S_.set(K, 1, K))); aloni[i].geometry.attributes.aF.setX(k, q * sstep(-1.4, -0.2, L.y)); } };
      for (const L of F.L) { if (L.pz !== undefined) continue; const d = L.z - io.z, vede = L.st !== 2 && d > -60 && d < (LOW ? 260 : 400); let e = vive.get(L); if (!vede) { if (e) { e.o.visible = false; vive.delete(L); libere[L.i].push(e); } continue; }
        if (!e) { e = libere[L.i].pop() || nuova(L.i); vive.set(L, e); e.u.uNe.value = 1; e.u.uLu.value = 0.34; e.o.scale.setScalar(KL * L.sc); e.m.emissive.setRGB(0.62, 0.86, 1); e.u.uSe.value = L.f; e.u.uCr.value.w = MISURE[L.i] / 2; }
        const o = e.o, c = e.u.uCr.value; c.x = L.cr > 0.001 ? clamp(L.cr, 0.05, 1) : 0; if (L.ci) { c.y = L.ci[0]; c.z = L.ci[1]; } o.visible = L.st !== 1; o.position.set(L.x, TOP + L.y, L.z); o.rotation.set(L.p, L.a, L.r);
        e.m.emissiveIntensity = L.lampo || 0; posa(L.i, L, KL * L.sc, L.st === 1 ? sstep(0.35, 0, L.t) : L.st === 3 ? sstep(0, 0.7, L.t) : 1); }
      // the ones that have come apart: each floe goes its own way (fuga.js says where)
      for (const R of rotti) { const L = R.di; if (!L) continue; const e = vive.get(L); if (L.st !== 1 || !e) { R.di = null; for (const g of R.P) g.visible = false; continue; } for (const q of F.L) { if (q.di !== L) continue; const g = R.P[q.pz]; g.visible = q.st !== 2; if (!g.visible) continue; g.children[0].material = e.m; g.position.set(q.x, TOP + q.y, q.z); g.rotation.set(q.p, q.a, q.r); g.scale.setScalar(KL * q.sc); posa(3 + q.pz, q, KL * q.sc, sstep(0, 0.35, L.t)); } }
      aloni.forEach((m, i) => { m.count = A[i]; m.visible = A[i] > 0; m.instanceMatrix.needsUpdate = m.geometry.attributes.aF.needsUpdate = true; });
      // the crumbs
      let n = 0; for (const b of BR) { const d = b.z - io.z; if (d < -40 || d > 210 || n >= NB || b.z > nz + 60 - Math.abs(b.x) * 1.4 || Math.abs(b.x) < 12 && b.z > nz - 4) continue; E_.set(b.p + 0.06 * Math.sin(uT.value * 0.9 + b.f), b.a + 0.05 * Math.sin(uT.value * 0.2 + b.f), 0.07 * Math.sin(uT.value * 1.1 + b.f * 2)); M_.compose(T_.set(b.x, 0.50 * b.q * 1.5 + 0.06 * Math.sin(uT.value * 0.8 + b.f), b.z), Q_.setFromEuler(E_), S_.set(b.q, b.q, b.q)); M_.multiply(MC); briciole.setMatrixAt(n++, M_); } briciole.count = n; briciole.instanceMatrix.needsUpdate = true;
      // the whales
      for (const b of bale) { if (b.t > 3.4) { b.g.visible = false; continue; } b.t += dt; const u = b.t, y = lerp(-6.5, -1.5, sstep(-0.25, 0.28, u)) - 6.5 * sstep(0.9, 3.2, u); b.g.visible = true; b.g.position.set(b.x, y, b.z + 1.2 * u); b.g.rotation.set(-0.16 + 0.34 * sstep(0.5, 2.6, u), b.h, 0.06 * Math.sin(u * 2)); } },
    via() { ciurma.via(); for (const g of mio) g.dispose(); env.dispose(); cupola.material.dispose(); blocchiM.dispose(); briciole.material.dispose(); briciole.dispose(); for (const m of aloni) m.dispose(); for (const L of libere) for (const e of L) { e.m.dispose(); e.o.removeFromParent(); } for (const e of vive.values()) { e.m.dispose(); e.o.removeFromParent(); } for (const P of perK) for (const T of P) T.traverse(o => { if (o.isInstancedMesh) o.dispose(); }); for (const o of [...G.children]) G.remove(o); } };
  const MC = new THREE.Matrix4().makeTranslation(-pz[2].x, 0, -pz[2].z); return S;
}
export const materie = () => [acquaM, bancoM, foglioM, bergM, aloneM, sciaM, fumoM]; // (to prepare them before the start)
