// Course 104, «Capovolta»: the houses of the city that folds. capoLoad() fetches them, capoForma(name) gives { geo, mat } (mat = [wall, ironwork], the shape has its two groups: an
// InstancedMesh takes them as they are). The foot of the front is at the origin, the front looks at +z; geo.userData: largo, alto, fondo (metres). name + '_l' = the flat version for far.
// capoSera.value, from 0 to 1, lights the windows one after the other: the shops first.
import * as THREE from 'three';
import { rumoreU, RUMORE } from './core.js';
import { foglioLoad, casa, torre, arredo, isolato, giardino, alza } from './facciate.js';
import { anticipa } from './rete.js'; import { seraU as capoSera } from './manto.js';

const BLOCCO = [['casa2', 'casa5', 'casa4', 'casa5', 'casa2', 'casa4'], ['casa3', 'casa1'], ['casa6', 'casa1', 'casa4', 'casa3', 'casa1'], ['casa1', 'casa3']];
const FORME = { angolo: o => torre(F, 'casa1', o), portico: o => casa(F, 'casa6', { ...o, portico: 4.2 }), isolato: o => isolato(F, BLOCCO, { povera: o.lontana }), giardino: () => giardino(F) };
// the houses are taller than the ones that were photographed: which floor of each comes again (from, to, in metres), and how many more times. Seen from the kart their roofs are out of the picture
export const ALTE = { casa1: [11.2, 15.5, 2], casa2: [14.9, 18.6, 3], casa3: [11.75, 16.25, 2], casa4: [10.5, 14.7, 2], casa5: [9.15, 13.55, 3], casa6: [11.45, 15.5, 1] }; export const cresce = nome => { const q = ALTE[nome === 'portico' ? 'casa6' : nome === 'angolo' ? 'casa1' : nome]; return q ? (q[1] - q[0]) * q[2] : 0; };
export { capoSera }; let F = null, chiesta = null; const G = {};
// ---------- the seasons ----------
// Two mirrors stand side by side across the road, and in each of them the town is in another season; past them it stays in the one we have gone through (capovolta.js says when).
// uStM: 0 nothing, 1 only what is seen through the two openings, 2 the rest too, as much as uStF says (in the moment we go through: uStL 1 by the left one, 0 by the right one), 3 everything. uStP: where the mirrors stand (x, z) and which way one goes through them; uStO: the openings (how far from the
// middle, their radius, where the round top begins, the height of the road). The left mirror has the colours A, the right one B: the two tones of the leaves, and uStK how much the leaves take them
// (A, B) and how much snow there is (A, B)
export const STAG = { uStM: { value: 0 }, uStF: { value: 0 }, uStL: { value: 1 }, uStP: { value: new THREE.Vector4(0, 0, 0, 1) }, uStO: { value: new THREE.Vector4(7.7, 6.6, 8.69, 0) }, uStK: { value: new THREE.Vector4(0, 0, 0, 0) }, uSa1: { value: new THREE.Color(1, 1, 1) }, uSa2: { value: new THREE.Color(1, 1, 1) }, uSb1: { value: new THREE.Color(1, 1, 1) }, uSb2: { value: new THREE.Color(1, 1, 1) } };
export const STAG_V = `#include <begin_vertex>
#ifdef USE_INSTANCING
 vSt=(modelMatrix*instanceMatrix*vec4(position,1.)).xyz;
#else
 vSt=(modelMatrix*vec4(position,1.)).xyz;
#endif`;
// (x: how much leaf, y: how much snow, z: 1 the left mirror, 0 the right one)
export const STAG_F = `uniform float uStM, uStF, uStL; uniform vec4 uStP, uStO, uStK; uniform vec3 uSa1, uSa2, uSb1, uSb2; varying vec3 vSt;
vec3 stagione() { vec3 q = uStL > .5 ? vec3(uStK.x, uStK.z, 1.) : vec3(uStK.y, uStK.w, 0.); if (uStM > 2.5) return q; q.xy *= uStM > 1.5 ? uStF : 0.; vec3 r = vSt - cameraPosition; float D = dot(r.xz, uStP.zw), a = dot(uStP.xy - cameraPosition.xz, uStP.zw); if (a <= 0. || D <= a) return q; vec3 i = cameraPosition + r * (a / D); float u = dot(i.xz - uStP.xy, vec2(uStP.w, -uStP.z)); if (length(vec2(abs(u) - uStO.x, max(0., i.y - uStO.w - uStO.z))) > uStO.y) return q; return u > 0. ? vec3(uStK.x, uStK.z, 1.) : vec3(uStK.y, uStK.w, 0.); }
`;
// what lies on the ground in each season: petals or leaves, here and there, thicker where the wind has gathered them; snow, and on the road only along its edges. m: the surface of a pavement, or of the road (via)
export function calpesta(m, via = false) { const prima = m.onBeforeCompile, chiave = m.customProgramCacheKey.call(m); m.onBeforeCompile = (sh, r) => { prima?.call(m, sh, r); Object.assign(sh.uniforms, STAG, { tNz: rumoreU }); sh.vertexShader = 'varying vec3 vSt;\n' + sh.vertexShader.replace('#include <begin_vertex>', STAG_V);
    sh.fragmentShader = STAG_F + (sh.fragmentShader.includes('float vn(') ? '' : RUMORE) + sh.fragmentShader.replace('#include <metalnessmap_fragment>', `#include <metalnessmap_fragment>
 if (uStM > 0.) { vec3 q = stagione(); if (q.x + q.y > .001) { vec2 w = vSt.xz; float fw = length(fwidth(w)), n = vn(w * .085), m = vn(w * .55 + 7.), su = smoothstep(.55, .9, abs(normalize((vec4(vNormal, 0.) * viewMatrix).xyz).y));
  float de = ${via ? 'smoothstep(.30, .72, n * .8 + m * .25) * mix(.10, .62, smoothstep(5., 13., e))' : 'mix(.12, .60, smoothstep(.25, .75, n * .8 + m * .25))'} * q.x * (1. - q.y) * su; if (de > .01) { vec2 g = w / .46, i = floor(g); float h = fract(sin(dot(i, vec2(12.9898, 78.233))) * 43758.5453), h2 = fract(h * 91.7), h3 = fract(h * 517.3), a = h * 40.; vec2 f = fract(g) - .5 - (vec2(h2, h3) - .5) * .5; f = vec2(f.x * cos(a) - f.y * sin(a), f.x * sin(a) + f.y * cos(a)) * vec2(1., 1.7);
   float s = step(fract(h * 7.77), de) * smoothstep(.25 + fw, .25 - fw * .5, length(f)); s = mix(s, de * .13, smoothstep(.10, .26, fw)); diffuseColor.rgb = mix(diffuseColor.rgb, mix(mix(uSb1, uSa1, q.z), mix(uSb2, uSa2, q.z), h3) * (.62 + .25 * h2), s * .92); }
  float ne = q.y * su * ${via ? 'clamp(smoothstep(8.6, 14.2, e + (m - .5) * 3. + (n - .5) * 3.) + .16 * smoothstep(.35, .7, m), 0., .96)' : '(.72 + .24 * smoothstep(.2, .6, m))'}; diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.76, .83, .94), ne); roughnessFactor = mix(roughnessFactor, .92, ne); } }`); };
  m.customProgramCacheKey = () => chiave + 'stag2' + via; return m; }
const STAG_X = { nome: 'stag2', veste(sh) { Object.assign(sh.uniforms, STAG); sh.vertexShader = 'varying vec3 vSt;\n' + sh.vertexShader.replace('#include <begin_vertex>', STAG_V);
  sh.fragmentShader = STAG_F + sh.fragmentShader.replace('#include <alphatest_fragment>', `if (uStM > 0.) { vec3 q = stagione(); if (q.x + q.y > .001) { vec3 o = diffuseColor.rgb; float fo = smoothstep(.012, .05, o.g - max(o.r, o.b * 1.25)), l = dot(o, vec3(.3, .59, .11)) * 3.3, h = fract(vLo.y * 7.31 + .37 * floor(vTe.x * .11)); vec3 c = mix(mix(uSb1, uSa1, q.z), mix(uSb2, uSa2, q.z), h); diffuseColor.rgb = mix(o, c * (.22 + .78 * l), fo * q.x);
  float su = dot(normalize(vNormal), normalize((viewMatrix * vec4(0., 1., 0., 0.)).xyz)); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.78, .85, .95), q.y * max(smoothstep(.12, .36, su), fo * .45)); } }
 #include <alphatest_fragment>`); } };
export const capoLoad = () => chiesta ||= foglioLoad('capovolta', capoSera, STAG_X).then(f => { F = f; for (const n in ALTE) alza(f, n, ...ALTE[n]); return f; }).catch(e => { chiesta = null; throw e; });
export const capoPronta = () => !!F;
export const capoForma = nome => { const l = nome.endsWith('_l'), k = l ? nome.slice(0, -2) : nome; return { geo: G[nome] ||= F.forme[nome] ? arredo(F, nome) : (FORME[k] || (o => casa(F, k, o)))({ lontana: l }), mat: F.mat, foglio: F }; };
export const capoLieve = nome => F?.forme[nome + '_s'] ? nome + '_s' : null; // the version for very far away, for the things that have one (trees, street lamps)
export const capoVia = () => { for (const k in G) { G[k].dispose(); delete G[k]; } };
anticipa(104, capoLoad);

// ---------- the town cut with a knife: what one sees under the pieces that fly ----------
// attribute taglio = (metres along the cut, metres under the street). From the top: the edge of the slabs, the gravel, the cellars of the houses - brick, and one vault every six metres, with its lamp,
// its barrels or its old door - their footing of stone, the earth with its stones and its roots, the rock in layers. Everything is drawn here: one surface, no picture to download.
export function tagliataM() { const m = new THREE.MeshStandardMaterial({ roughness: 0.94, side: THREE.DoubleSide }); m.onBeforeCompile = sh => { sh.uniforms.uSera = capoSera; sh.uniforms.tNz = rumoreU;
    sh.vertexShader = 'attribute vec2 taglio; varying vec2 vTa; varying vec3 vTo;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vTa=taglio; vTo=position;');
    sh.fragmentShader = 'uniform float uSera; varying vec2 vTa; varying vec3 vTo; float altoT; vec3 luceT;\nfloat casT(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }\n' + RUMORE + sh.fragmentShader.replace('#include <color_fragment>', `{ vec2 g=vTa; float d=g.y, fw=clamp(max(length(dFdx(g)),length(dFdy(g))),.002,2.), n2=vn(g*2.1+7.), n3=vn(g*6.3); vec3 k; altoT=0.; luceT=vec3(0.);
 if (d<.66) { float j=.665-abs(fract(g.x/1.33)-.5)*1.33, f=smoothstep(.015,.04+fw,j); k=vec3(.70,.62,.50)*(.84+.24*n2)*mix(.55,1.,f); altoT=f*.04; }
 else if (d<1.05) { float s=smoothstep(.35,.7,n3); k=mix(vec3(.20,.18,.17),vec3(.44,.40,.36),s)*mix(.40,1.,smoothstep(.66,.88,d)); altoT=s*.05; }
 else if (d<4.53) { float c=floor(g.x/6.), x=(fract(g.x/6.)-.5)*6., id=casT(vec2(c,3.7)), y=d-2.75, a=(y>0.?abs(x):length(vec2(x,y*1.22)))-1.80; /* a < 0: in the vault */
  vec2 b=vec2(g.x/.52,(d-1.05)/.175); b.x+=.5*mod(floor(b.y),2.); vec2 q=abs(fract(b)-.5); float r=casT(floor(b)), via=smoothstep(.17,.05,fw), j=max(smoothstep(.45,.485,q.x),smoothstep(.38,.45,q.y));
  k=mix(vec3(.42,.235,.165),mix(mix(vec3(.34,.165,.110),vec3(.50,.285,.195),r)*(.82+.3*n2),vec3(.52,.47,.41),j),via)*(.80+.34*vn(g*.35)); altoT=-j*.02;
  if (a<.36) { float an=y>0.?y/.42+40.5:atan(x,-y*1.22)/.262, f=abs(fract(an)-.5); k=vec3(.64,.57,.47)*(.84+.24*casT(vec2(floor(an),c)))*mix(1.,.55,smoothstep(.43,.48,f)*smoothstep(.2,.06,fw)); altoT=.05; }
  if (a<0.) { vec2 p=vec2(x,4.53-d); altoT=0.; vec3 o=vec3(.30,.20,.14)*(.70+.45*vn(vec2(g.x*1.3,d*5.))); float l=1.5/(1.+.55*dot(p-vec2(0.,2.75),p-vec2(0.,2.75)));
   if (id<.66) { vec2 e1=p-vec2(sign(p.x)*.84,.74), e2=p-vec2(0.,2.06); float r1=length(e1), r2=length(e2); vec2 e=r2<.74?e2:e1; float ra=min(r1,r2); if (ra<.74) { o=mix(vec3(.34,.19,.095),vec3(.52,.33,.18),casT(vec2(floor(e.x/.185),c+3.)))*mix(.55,1.,smoothstep(.74,.64,ra)); o=mix(o,vec3(.13,.13,.14),smoothstep(.585,.60,ra)*smoothstep(.69,.675,ra)); o=mix(o,vec3(.10,.06,.04),smoothstep(.075,.06,length(e-vec2(0.,-.34)))); } else o*=.45; }
   else { float pa=abs(fract(p.x/.30)-.5); vec2 w=vec2(p.x,(p.y-1.92)*1.22); float rl=length(w), ba=min(min(abs(fract(atan(w.x,w.y)/.5236+.5)-.5)*.5236*rl,abs(rl-.44)),min(abs(rl-1.48),w.y)), ve=smoothstep(.022,.05+.7*fw,ba); /* a door with a half-round window over it, its bars like rays */ o=mix(vec3(.060,.150,.135),vec3(.075,.095,.170),step(.84,id))*mix(1.,.5,smoothstep(.43,.48,pa))*mix(1.,.45,smoothstep(.05,.02,abs(p.x))); l=.55; if (p.y>1.74) { o=vec3(.30,.27,.23); if (rl<1.48&&w.y>0.) { o=mix(vec3(.085,.085,.08),vec3(.95,.62,.27)*mix(.72,1.08,smoothstep(1.45,.25,rl)),ve); l=mix(.25,1.45,ve); } } }
   float bordo=smoothstep(0.,-.28,a); k=o*.30*bordo; luceT=o*vec3(1.,.66,.34)*l*bordo*(.18+1.25*uSera); } }
 else if (d<5.12) { vec2 b=vec2(g.x/1.5,(d-4.53)/.59); float j=min(.5-abs(fract(b.x)-.5),1.); j=smoothstep(.01,.03+fw*.6,j*1.5); k=vec3(.46,.43,.41)*(.76+.34*casT(vec2(floor(b.x),9.)))*(.84+.24*n2)*mix(.5,1.,j); altoT=j*.05; }
 else { vec2 o=vTo.xz*.83+vec2(vTo.y*.61,-vTo.y*.52); float q=d+(vn(o*.11)*.6+vn(o*.31+9.)*.4-.5)*3.6, te=smoothstep(8.3,9.1,q), sa=smoothstep(.60,.665,vn(o*1.05+31.)), no=vn(o*2.7);
  vec3 terra=mix(vec3(.165,.105,.068),vec3(.33,.225,.145),vn(o*.9)*.6+vn(o*3.1)*.4); terra=mix(terra,vec3(.46,.42,.37)*(.75+.35*n2),sa*.9); terra=mix(terra,vec3(.50,.40,.28),smoothstep(.022+fw*.04,.006,abs(vn(vec2(g.x*.55,d*.17)+3.)-.5))*smoothstep(8.5,5.4,d)*.75); terra*=mix(.55,1.,smoothstep(5.12,5.9,d));
  float st=q*.92+vn(o*.5)*.55, fs=fract(st), cs=casT(vec2(floor(st),5.)); vec3 ro=mix(mix(vec3(.45,.36,.285),vec3(.34,.295,.295),cs),vec3(.56,.48,.39),step(.74,cs))*(.66+.50*no)*mix(.58,1.,smoothstep(0.,.13,fs)); k=mix(terra,ro,te); altoT=mix(sa*.10+no*.05,smoothstep(0.,.22,fs)*.17+no*.12,te); }
 diffuseColor.rgb=k; altoT*=smoothstep(.30,.06,fw); }`)
      .replace('#include <normal_fragment_maps>', '{ vec3 X=dFdx(-vViewPosition), Y=dFdy(-vViewPosition), a=cross(Y,normal), b=cross(normal,X); float e=dot(X,a); if (abs(e)>1e-8) normal=normalize(abs(e)*normal-sign(e)*(dFdx(altoT)*a+dFdy(altoT)*b)); }')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=luceT+diffuseColor.rgb*vec3(.11,.095,.085);'); }; m.customProgramCacheKey = () => 'capo taglio2'; return m; }
