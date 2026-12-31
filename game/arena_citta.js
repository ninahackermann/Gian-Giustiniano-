// The town of the arena of the eggs, a birthday cake of neon with little white towers all round (art/blender/arena: arena.py builds and lights it, modelli/arena.bin). Here: how it is read, its surfaces, the wet road
// that mirrors the bars of light, the violet sky with its egg for a moon, the glow round the neon. The rules of the game are in arena.js.
import * as THREE from 'three';
import { camera, isMobile, GFX, rumoreU, RUMORE } from './core.js';
const LOW = GFX === 'risparmio', PI = Math.PI, C3 = (r, g, b) => new THREE.Color(r, g, b);
export const AU = { uT: { value: 0 }, uB: { value: 0 } /* the beat of the lights, 0..1 */, uP: { value: 0 } /* a wave of light that runs along the road */, uL: { value: new THREE.Vector3(-0.30, 0.17, 0.94).normalize() } /* where the moon is */, uK: { value: 1 } };
const COLORI = `const vec3 CEL=vec3(.10,.72,1.), MAG=vec3(1.,.07,.52), ORO=vec3(1.,.58,.13);
uniform float uT, uB, uP, uK; uniform vec3 uL;
float ha(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*1.7+p.y*.37); }
vec3 cieloB(float y){ y=max(y,0.); vec3 c=mix(vec3(.30,.085,.40),vec3(.115,.055,.33),smoothstep(0.,.24,y)); c=mix(c,vec3(.026,.022,.125),smoothstep(.16,.85,y)); return c+vec3(.42,.12,.26)*exp(-y*17.); }
`;
const VS = `attribute vec4 aN, aL, aC; attribute vec2 aU; varying vec2 vU; varying vec3 vC, vN, vW, vE; varying float vM, vS;
#include <common>
#include <shadowmap_pars_vertex>
void main(){ vU=aU/16.; vC=aC.rgb; vE=aL.rgb*aL.rgb*9.; vM=aN.w*127.; vS=aC.w; vec3 objectNormal=aN.xyz;
 #include <defaultnormal_vertex>
 vec3 transformed=position.xyz;
 #include <project_vertex>
 #include <worldpos_vertex>
 #ifdef STRADA
  #include <shadowmap_vertex>
 #endif
 vec4 w=modelMatrix*vec4(transformed,1.); vW=w.xyz; vN=aN.xyz; }`;
const NEBBIA = ` float di=distance(cameraPosition,vW); gl_FragColor.rgb=mix(gl_FragColor.rgb,cieloB(max(.05*smoothstep(40.,110.,cameraPosition.y),(vW.y-cameraPosition.y)/max(di,1.)))*.92,1.-exp(-max(0.,di-60.)*mix(.0021,.0009,smoothstep(40.,110.,cameraPosition.y)))); /* (thinner when one looks at the town from above) */
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 #include <dithering_fragment>
}`;
// ---------- the town ----------
const FS = COLORI + `varying vec2 vU; varying vec3 vC, vN, vW, vE; varying float vM, vS;
#include <common>
#include <dithering_pars_fragment>
float capo(vec2 p, vec2 a, vec2 b, float r){ vec2 q=p-a, d=b-a; return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.))-r; }
void main(){ int m=int(vM+.5); vec3 n=normalize(vN), V=normalize(cameraPosition-vW), c=vC*vE; float lon=distance(cameraPosition,vW); vec3 R=reflect(-V,n); float fr=pow(1.-max(0.,dot(n,V)),4.);
 if(m==4){ float f=.5+.5*sin(vU.x*.13-uP); c=vC*vC*(1.02+1.1*pow(f,10.)+.45*uB)+vec3(.10)*vC; }
 else if(m==1){ vec2 u=vU/16., g=floor(u), q=u-g-.5; float px=max(fwidth(u.x),fwidth(u.y)), s=floor(vS*255.+.5), r=ha(g+s*7.3), r2=ha(g.yx*1.7+s*3.1); vec3 lu=r<.40?vec3(.20,.72,1.):r<.80?vec3(1.,.60,.22):r<.88?vec3(1.,.24,.60):vec3(.05,.05,.12); lu*=.75+.85*r2; if(r2>.93) lu*=.35+.65*step(.0,sin(uT*(.4+r)+r*40.));
  float hx=.215, y=q.y+.05, d=max(abs(q.x)-hx,y>.16?length(vec2(q.x,(y-.16)*1.25))-hx:-.33-y), e=max(px*.9,.012), a=1.-smoothstep(-e,e,d), v=1.-smoothstep(.0,.016+e,min(abs(q.x),abs(y-.02))-.004), bo=(1.-smoothstep(.028-e,.036+e,abs(d-.03)));
  float far=smoothstep(.30,.75,px); vec3 w=lu*(1.05+.65*smoothstep(.3,-.3,y))*(1.-.65*v*(1.-smoothstep(.02,.1,px))); c*=1.-.10*step(.86,fract(u.y))-.05*ha(floor(u*vec2(3.,8.))); vec3 mu=c*(1.+.35*bo)+lu*.13*exp(-max(d,0.)*9.); c=mix(mix(mu,w,a),c*.8+vec3(.26,.22,.24),far); }
 else if(m==2){ float ri=fract(vU.y*1.35), px=fwidth(vU.y*1.35), k=smoothstep(.0,.16+px,ri)*(1.-smoothstep(.93-px,1.,ri)); float co=fract(vU.x*1.6+.5*step(.5,fract(vU.y*.675))); c*=mix(.86,.55+.6*k,1.-smoothstep(.25,.7,px))*(.92+.12*co); c+=cieloB(max(R.y,0.))*(.10+.55*fr)*vec3(.7,.8,1.); }
 else if(m==3||m==9){ if(m==9){ vec2 u=vU/vec2(32.,8.); float q=fract(u.x*3.-u.y*.34), px=fwidth(u.x*3.-u.y*.34); q=abs(q-.5)*2.; if(px>.4) q=.5; float k=smoothstep(.5-px,.5+px,q); c=mix(vec3(1.,.93,.86),vC,k)*(vE*.75+.20)+vC*.12*uK; }
  else { vec2 u=vU*vec2(.62,1.); vec2 g=floor(vec2(vU.x*1.5,vU.y*2.)), q=fract(vec2(vU.x*1.5,vU.y*2.))-.5; float r=ha(g+3.), an=r*6.28; vec2 dv=vec2(cos(an),sin(an))*.17; float d=capo(q,-dv,dv,.075), px=fwidth(vU.x*1.5); if(r<.42&&px<.35){ vec3 z=r<.1?CEL:r<.2?ORO:r<.3?vec3(.45,1.,.55):vec3(1.); c=mix(c,z*(vE*.8+.16),(1.-smoothstep(-.02,.02+px*.5,d))*(1.-smoothstep(.15,.35,px))); } }
  float s1=pow(max(0.,dot(R,normalize(vec3(.35,.75,-.35)))),46.), s2=pow(max(0.,dot(R,normalize(vec3(-.6,.35,.5)))),20.); c+=vec3(1.,.9,1.)*s1*.9+MAG*s2*.22+cieloB(max(R.y,0.))*(.12+.7*fr); }
 else if(m==5){ vec2 u=vU, g=abs(fract(u/6.)-.5)*6.; float px=max(fwidth(u.x),fwidth(u.y)), l=min(g.x,g.y), k=(1.-smoothstep(.03,.05+px,l))*(1.-smoothstep(.35,1.2,px)); vec2 h=floor(u/6.); c*=.86+.22*ha(h); c=mix(c,c*.55,k); vec2 g2=abs(fract(u/24.)-.5)*24.; float k2=1.-smoothstep(.05,.09+px,min(g2.x,g2.y)); c+=mix(vec3(.30,.10,.62),vec3(.08,.34,.62),ha(floor(u/24.)))*k2*.55*(.7+.6*uB); c+=cieloB(max(R.y,0.))*(.03+.30*fr); }
 else if(m==6){ float y=vW.y; float w1=.18*sin(vU.x*.35)+.10*sin(vU.x*1.1+1.); float po=ha(floor(vec2(vU.x*3.2,y*3.6)))*.5+ha(floor(vec2(vU.x*7.1+3.,y*8.3)))*.5; vec3 t=mix(vec3(.95,.62,.28),vec3(.62,.34,.13),po*.75); float a=mod(y+w1,4.4); vec3 cr=vec3(1.,.93,.86), ma=vec3(1.,.10,.22); t=mix(t,cr,smoothstep(3.0,3.08,a)*(1.-smoothstep(4.32,4.4,a))); t=mix(t,ma,smoothstep(2.55,2.63,a)*(1.-smoothstep(3.0,3.08,a))); c=t*(vE*.85+vec3(.10,.07,.09)); }
 else if(m==7){ vec2 u=vU/vec2(16.,64.), g=floor(vec2(u.x,0.)), q=vec2(u.x-g.x-.5,u.y); float r=ha(g+11.), px=max(fwidth(u.x),fwidth(u.y)*.6); vec3 lu=r<.45?vec3(1.,.52,.18):r<.72?vec3(.16,.62,.95):vec3(1.,.20,.52); float hx=.30, ay=.40, d=max(abs(q.x)-hx,q.y>ay?length(vec2(q.x,(q.y-ay)*1.9))-hx:-1.); float e=max(px,.006), a=1.-smoothstep(-e,e,d);
  float ri=smoothstep(.0,.02,fract(q.y*9.)-.86), sc=step(.35,ha(floor(vec2(q.x*26.+g.x*7.,q.y*9.)))); vec3 int_=lu*(.30+1.05*smoothstep(.0,.52,q.y))*(1.-.5*ri)*(.72+.45*sc*step(q.y,.36)); vec3 mu=c+lu*.20*exp(-max(d,0.)*13.);
  float te=step(.30,q.y)*(1.-smoothstep(.405,.415,q.y+.012*abs(sin(q.x*42.))))*step(abs(q.x),.36); vec3 st=mix(vec3(.96,.93,1.),vec3(.10,.20,.62),step(.5,fract(q.x*7.+.5)))*(vE*.8+.30);
  vec2 o=vec2(q.x*3.1,(q.y-.665)*7.); float ov=length(vec2(o.x,o.y*(o.y>0.?.62:.82)))-.30; float oa=1.-smoothstep(-.02-e*3.,.02+e*3.,ov); vec3 ol=r<.5?vec3(.35,.85,1.):vec3(1.,.72,.32); mu=mix(mu+ol*.16*exp(-max(ov,0.)*6.),ol*1.25,oa); c=mix(mix(mu,int_,a),st,te); }
 else { c+=cieloB(max(R.y,0.))*(.05+.50*fr); }
 gl_FragColor=vec4(c,1.);
` + NEBBIA;
// ---------- the road: dark, wet, it mirrors the line of light of its rims, the bars that stand along it and the sky ----------
const FSS = COLORI + RUMORE + `varying vec2 vU; varying vec3 vC, vN, vW, vE;
#include <common>
#include <packing>
#include <lights_pars_begin>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
#include <dithering_pars_fragment>
vec3 riflesso(vec2 p, vec3 r, float ro){ // p: metre, metres from the middle; r: along, to the left, up
 vec3 o=vec3(0.); for(int i=0;i<2;i++){ float e=i==0?1.:-1., t=(e*13.45-p.y)/r.y; if(t<=0.) continue; float y=r.z*t, l=length(r.xy)*t, w=.10+ro*l*.42; vec3 k=e>0.?CEL:MAG; float a=(y-.74)/w; o+=k*exp(-a*a)*.42/w*.30;
   float s=p.x+r.x*t, q=mod(s,20.)-10., ce=floor(s/20.), mi=q*abs(r.y)/length(r.xy), wb=.16+ro*l*.30, b=mi/wb; float su=smoothstep(.9-w,1.2+w,y)*(1.-smoothstep(5.6-w*2.,6.6+w*2.,y)); vec3 kb=mod(ce+(e>0.?1.:0.),2.)>.5?CEL:MAG; o+=kb*exp(-b*b)*su*.30/wb*.62*exp(-l*.012); }
 return o; }
void main(){ vec2 u=vec2(vU.x,vU.y); float a=abs(u.y), px=fwidth(u.y)+.004; vec3 V=normalize(cameraPosition-vW), n=normalize(vN);
 float g1=vn(vW.xz*.21), g2=vn(vW.xz*1.7+4.), po=smoothstep(.42,.72,vn(vW.xz*.055+9.)*.7+g1*.35); /* where the road is wetter */ float lon=length(cameraPosition-vW);
 vec3 al=vec3(.128,.114,.160)*(.80+.35*g2)*(1.-.30*po);
 float li=(1.-smoothstep(.10,.10+px,abs(a-11.55)))*.85; float tr=step(.5,fract(u.x/14.))*(1.-smoothstep(.07,.07+px,abs(a-3.9)))*.34; al=mix(al,vec3(.62,.60,.72),(li+tr)*(.75+.25*g2));
 vec3 c=al*vE*1.15; float om=getShadowMask(); c*=mix(.40,1.,om);
 vec2 tg=normalize(vC.xy*2.-1.); vec2 pe=(vec2(vn(vW.xz*vec2(1.1,1.1)),vn(vW.zx*vec2(1.3,1.3)+7.))-.5)*mix(.060,.018,po)*(1.-smoothstep(20.,90.,lon)*.8); vec3 nn=normalize(n+vec3(pe.x,0.,pe.y)), R=reflect(-V,nn); R.y=abs(R.y)+.004;
 vec3 r=vec3(dot(R.xz,tg),R.x*tg.y-R.z*tg.x,R.y); if(abs(r.y)<1e-3) r.y=1e-3; float F=.045+.80*pow(1.-max(0.,dot(nn,V)),3.6), ro=mix(.20,.07,po);
 vec3 R0=reflect(-V,n); vec3 rf=cieloB(abs(R0.y))*.62+riflesso(u,r,ro)*1.9; c+=rf*F*mix(.62,1.,po)*mix(.55,1.,om);
 { float f=pow(.5+.5*sin(u.x*.13-uP),10.); c+=(u.y>0.?CEL:MAG)*(exp(-(12.9-a)*.85)*(.10+.22*f+.10*uB)+exp(-(12.9-a)*.20)*(.030+.035*uB)*(.7+.6*g1)); } // the light the rims lay on the road
 gl_FragColor=vec4(c,1.);
` + NEBBIA;
export function materiali() {
  const base = { ...AU, tNz: rumoreU }, citta = new THREE.ShaderMaterial({ uniforms: base, vertexShader: VS, fragmentShader: FS, dithering: true, side: THREE.DoubleSide }), strada = new THREE.ShaderMaterial({ defines: { STRADA: 1 }, uniforms: Object.assign(THREE.UniformsUtils.clone(THREE.UniformsLib.lights), base), vertexShader: VS, fragmentShader: FSS, lights: true, dithering: true });
  const alone = new THREE.ShaderMaterial({ uniforms: AU, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, vertexShader: 'attribute vec4 aC; attribute vec2 aU; varying vec3 vC; varying float vV; void main(){ vC=aC.rgb*aC.rgb; vV=aU.y/16.; vec4 p=modelViewMatrix*vec4(position.xyz,1.); gl_Position=projectionMatrix*p; }',
    fragmentShader: 'uniform float uB; varying vec3 vC; varying float vV; void main(){ float a=max(0.,1.-abs(vV)); a=a*a*(.55+.45*a); gl_FragColor=vec4(vC*a*(.40+.14*uB),1.);\n#include <colorspace_fragment>\n }' });
  const cielo = new THREE.ShaderMaterial({ uniforms: base, side: THREE.BackSide, depthWrite: false, vertexShader: 'varying vec3 vD; void main(){ vD=position; vec4 p=projectionMatrix*modelViewMatrix*vec4(position,1.); gl_Position=p.xyww; gl_Position.z*=.99999; }', fragmentShader: COLORI + RUMORE + `varying vec3 vD;
#include <common>
#include <dithering_pars_fragment>
void main(){ vec3 d=normalize(vD); vec3 c=cieloB(d.y); vec2 q=d.xz/(max(d.y,0.)+.32); float n1=vn(q*3.1+vec2(uT*.006,0.)), n2=vn(q*7.3-vec2(uT*.010,2.)), nu=smoothstep(.46,.86,n1*.68+n2*.36); c+=mix(vec3(.34,.07,.40),vec3(.10,.16,.52),smoothstep(.1,.6,d.y))*nu*.62*smoothstep(-.02,.10,d.y);
 vec2 g=d.xz/(1.+max(d.y,0.))*46., ce=floor(g); for(int k=0;k<2;k++){ float r=ha(ce+float(k)*37.), r2=ha(ce.yx+float(k)*11.+5.); vec2 o=fract(g)-.5-(vec2(r,r2)-.5)*.7; float s=exp(-dot(o,o)*(260.+500.*r2))*step(.55,r); c+=mix(vec3(.7,.8,1.),vec3(1.,.75,.9),r2)*s*(1.4+.7*sin(uT*(1.+2.*r)+r2*30.))*smoothstep(.03,.25,d.y)*(1.-.8*nu); g=g*1.7+3.; ce=floor(g); }
 vec3 x=normalize(cross(vec3(0.,1.,0.),uL)), y=cross(uL,x); vec2 l=vec2(dot(d,x),dot(d,y)); l=mat2(.966,-.259,.259,.966)*l/.088; float av=dot(d,uL); if(av>0.){ float e=length(vec2(l.x*(1.+.16*l.y),l.y*(l.y>0.?.74:.92))); float di=1.-smoothstep(.985,1.015,e); float cr=vn(l*2.3+3.)*.6+vn(l*5.1)*.4; float mc=smoothstep(.60,.72,vn(l*3.7+8.)*.75+vn(l*9.)*.25); vec3 lu=mix(vec3(1.9,1.62,1.42),vec3(1.05,.70,.80),mc*.75)*(1.02-.55*smoothstep(-.3,1.2,l.x*.55-l.y*.5))*(.92+.12*cr); c=mix(c+vec3(.62,.34,.56)*(exp(-max(e-1.,0.)*2.6)*.36+exp(-max(e-1.,0.)*.6)*.12),lu*1.08,di); }
 gl_FragColor=vec4(c,1.);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 #include <dithering_fragment>
}` });
  citta.name = 'arena_citta'; strada.name = 'arena_strada'; alone.name = 'arena_alone'; cielo.name = 'arena_cielo'; return { citta, strada, alone, cielo }; }
// ---------- the file ----------
let H = null, B = null, corsa = null; export const cittaPronta = () => !!H;
export const cittaLoad = () => corsa ||= fetch('modelli/arena.bin').then(r => { if (!r.ok) throw new Error('arena ' + r.status); return r.arrayBuffer(); }).then(b => { const L = new DataView(b).getUint32(0, true); H = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, L))); B = b; H.o = 4 + L; }).catch(e => { corsa = null; throw e; });
export const testata = () => H;
const leggiP = p => { let o = H.o + p.da; const q = (A, n, k) => { const r = new A(B, o, n); o += n * k; return r; }; return { p: q(Int16Array, p.n * 4, 2), n: q(Int8Array, p.n * 4, 1), u: q(Int16Array, p.n * 2, 2), l: q(Uint8Array, p.n * 4, 1), c: q(Uint8Array, p.n * 4, 1), i: q(Uint16Array, p.i, 2) }; };
const geo = (d, c, k, i = d.i) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(d.p, 4, true)); g.setAttribute('aN', new THREE.BufferAttribute(d.n, 4, true)); g.setAttribute('aU', new THREE.BufferAttribute(d.u, 2)); g.setAttribute('aL', new THREE.BufferAttribute(d.l, 4, true)); g.setAttribute('aC', new THREE.BufferAttribute(d.c, 4, true)); g.setIndex(new THREE.BufferAttribute(i, 1)); g.attributes.position.version = 1; let r = 0; for (let j = 0; j < d.p.length; j += 4) r = Math.max(r, d.p[j] ** 2 + d.p[j + 1] ** 2 + d.p[j + 2] ** 2); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), Math.sqrt(r) / 32767); return g; };
const posa = (g, m, c, k) => { const o = new THREE.Mesh(g, m); o.position.set(...c); o.scale.setScalar(k); o.updateMatrix(); o.matrixAutoUpdate = false; o.userData.keep = true; return o; };
// the towers of one slice of the town in one piece: every kind set down many times, turned, a little larger or smaller, with a number of its own for its windows
function* torri(G, M) { const C = [239.25, -13.32], F = Array.from({ length: 10 }, () => []); for (const t of H.ist) F[Math.floor((Math.atan2(t[2] - C[1], t[1] - C[0]) + PI) / (2 * PI) * 10) % 10].push(t); const T = H.torri.map(p => ({ ...p, d: leggiP(p) }));
  for (const L of F) { if (!L.length) continue; let n = 0, m = 0, a = 1e9, b = -1e9, e = 1e9, f = -1e9; for (const [k, x, z] of L) { n += T[k].n; m += T[k].i; a = Math.min(a, x - 19); b = Math.max(b, x + 19); e = Math.min(e, z - 19); f = Math.max(f, z + 19); } const c = [(a + b) / 2, 48, (e + f) / 2], S = Math.max((b - a) / 2, (f - e) / 2, 80), d = { p: new Int16Array(n * 4), n: new Int8Array(n * 4), u: new Int16Array(n * 2), l: new Uint8Array(n * 4), c: new Uint8Array(n * 4), i: n > 65535 ? new Uint32Array(m) : new Uint16Array(m) }; let o = 0, q = 0;
    for (const [k, x, z, g, s] of L) { const t = T[k], D = t.d, co = Math.cos(g), si = Math.sin(g), K = t.k / 32767 * s, sm = Math.floor(((x * 12.9898 + z * 78.233) % 1 + 1) % 1 * 256); for (let j = 0; j < t.n; j++) { const h = j * 4, w = (o + j) * 4, px = D.p[h] * K + t.c[0] * s, py = D.p[h + 1] * K + t.c[1] * s, pz = D.p[h + 2] * K + t.c[2] * s; d.p[w] = (px * co + pz * si + x - c[0]) / S * 32767; d.p[w + 1] = (py - c[1]) / S * 32767; d.p[w + 2] = (-px * si + pz * co + z - c[2]) / S * 32767; const nx = D.n[h], nz = D.n[h + 2]; d.n[w] = nx * co + nz * si; d.n[w + 1] = D.n[h + 1]; d.n[w + 2] = -nx * si + nz * co; d.n[w + 3] = D.n[h + 3]; }
      d.u.set(D.u, o * 2); d.l.set(D.l, o * 4); d.c.set(D.c, o * 4); for (let j = 0; j < t.n; j++) d.c[(o + j) * 4 + 3] = sm; for (let j = 0; j < t.i; j++) d.i[q + j] = D.i[j] + o; o += t.n; q += t.i; } G.add(posa(geo(d, c, S), M.citta, c, S)); yield; } }
// the whole town, a piece at a time
export function* costruisci(G) { const M = materiali(); G.userData.M = M; for (const p of H.pezzi) { const s = p.nome[0] === 's', o = posa(geo(leggiP(p), p.c, p.k), s ? M.strada : M.citta, p.c, p.k); o.receiveShadow = s; G.add(o); } yield; yield* torri(G, M); for (const p of H.aloni) { const o = posa(geo(leggiP(p), p.c, p.k), M.alone, p.c, p.k); o.renderOrder = 4; G.add(o); }
  const c = new THREE.Mesh(new THREE.SphereGeometry(1, 40, 24), M.cielo); c.frustumCulled = false; c.renderOrder = 1; c.userData.keep = true; c.scale.setScalar(900); c.onBeforeRender = () => {}; G.userData.cielo = c; G.add(c); yield; }
export function cittaTick(G, dt, T) { AU.uT.value = T; AU.uP.value = (AU.uP.value + dt * 7.5) % (PI * 2); AU.uB.value = Math.max(0, AU.uB.value - dt * 1.8); const c = G.userData.cielo; if (c) { c.position.copy(camera.position); c.updateMatrixWorld(); } }
