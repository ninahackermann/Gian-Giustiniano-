// The road of the Origini course: no asphalt, but the ground of each age, dug into the land. Glowing basalt, the ooze of the microbes, the jelly of
// the cell, sea sand, red mud with the footprints of the dinosaurs, forest soil, dry ochre earth. The tile of mud (clods, pebbles, hollows) and the
// footprints are modelled in Blender: art/blender/fango.py. The puddles are the low parts of that same surface, filled with water.
import * as THREE from 'three';
import { DS, PH, ensure, worldAt, roadY, heightAt, sstep, passaggio, BURR, BORDO_T, renderer, rumore4U, RUMORE4 } from './core.js';
import { timeU } from './strade.js'; import { immagine } from './album.js';

const vuota = (r, g, b, a = 255) => { const t = new THREE.DataTexture(new Uint8Array([r, g, b, a]), 1, 1); t.needsUpdate = true; return t; };
// the road fills half of the screen: what it reads is put together once, by the graphics card itself, so that every point needs few readings.
// tA: slope of the ground (rg), its height (b), its grey (a). tI: the three footprints side by side, each with its depth and its two slopes. tO: the cracks
// the eight ages: ground, water in the puddles, how many puddles, how many cracks. Kept in a tiny picture, which blends one age into the next by itself
const TERRA = [[.085, .070, .066], [.150, .175, .075], [.46, .32, .262], [.50, .41, .27], [.215, .130, .080], [.21, .13, .08], [.150, .098, .052], [.355, .245, .140]], ACQUA = [[.05, .03, .03], [.05, .13, .07], [.29, .195, .195], [.16, .20, .17], [.090, .048, .026], [.09, .05, .03], [.045, .032, .018], [.150, .095, .045]], POZZE = [-.30, .09, .05, -.02, .05, 0, .03, -.05], CREPE = [1, 0, 0, 0, .10, 0, 0, .85];
const epoche = (() => { const d = new Uint16Array(64), h = THREE.DataUtils.toHalfFloat; for (let i = 0; i < 8; i++) { [...TERRA[i], POZZE[i]].forEach((v, j) => d[i * 4 + j] = h(v)); [...ACQUA[i], CREPE[i]].forEach((v, j) => d[32 + i * 4 + j] = h(v)); } const t = new THREE.DataTexture(d, 8, 2, THREE.RGBAFormat, THREE.HalfFloatType); t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return t; })();
const U = { tE: { value: epoche }, tA: { value: vuota(128, 128, 150, 128) }, tI: { value: vuota(0, 0, 0) }, tO: { value: vuota(255, 128, 128) }, tN4: rumore4U, uT: timeU }, disegna = renderer.render;
function insieme(w, h, tipo, giro, u, sh) { const t = new THREE.WebGLRenderTarget(w, h, { type: tipo, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter, wrapS: giro, wrapT: giro, anisotropy: giro === THREE.RepeatWrapping ? Math.min(8, renderer.capabilities.getMaxAnisotropy()) : 1, depthBuffer: false });
  const m = new THREE.ShaderMaterial({ uniforms: u, depthTest: false, depthWrite: false, toneMapped: false, vertexShader: 'varying vec2 vU; void main(){ vU=uv; gl_Position=vec4(position.xy,0.,1.); }', fragmentShader: 'varying vec2 vU;\n' + sh }), q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m), s = new THREE.Scene(), prima = renderer.getRenderTarget(); q.frustumCulled = false; s.add(q); renderer.setRenderTarget(t); disegna.call(renderer, s, new THREE.Camera()); renderer.setRenderTarget(prima); m.dispose(); q.geometry.dispose(); return t.texture; }
const ORME = `uniform sampler2D tO,tP; float v(vec2 t,int q){ vec2 d=abs(t*2.-1.); return ((q==0?textureLod(tO,t,0.).g:q==1?textureLod(tO,t,0.).b:textureLod(tP,t,0.).g)-.5)*smoothstep(.97,.80,max(d.x,d.y)); }
void main(){ int q=int(min(vU.x*3.,2.999)); vec2 t=vec2(fract(vU.x*3.),vU.y); float e=q==0?.0205:q==1?.0129:.0442; vec2 o=vec2(e*.5,0.); gl_FragColor=vec4(v(t,q),(v(t+o.xy,q)-v(t-o.xy,q))/e,(v(t+o.yx,q)-v(t-o.yx,q))/e,1.); }`;
let chiesto = null;
export const fangoLoad = () => chiesto ||= import('./modelli/fango.js').then(async m => { const T = {}; for (const k of 'cnop') { let im; if (k === 'p') { im = new Image(); im.src = m.default[k]; await im.decode(); } else im = await immagine('fango_' + k); const t = T[k] = new THREE.Texture(im); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = Math.min(8, renderer.capabilities.getMaxAnisotropy()); t.needsUpdate = true; }
  U.tA.value = insieme(1024, 1024, THREE.UnsignedByteType, THREE.RepeatWrapping, { tC: { value: T.c }, tN: { value: T.n } }, 'uniform sampler2D tC,tN; void main(){ gl_FragColor=vec4(textureLod(tN,vU,0.).rgb,textureLod(tC,vU,0.).g); }'); U.tI.value = insieme(1536, 512, THREE.HalfFloatType, THREE.ClampToEdgeWrapping, { tO: { value: T.o }, tP: { value: T.p } }, ORME); U.tO.value = T.o; for (const k of 'cnp') T[k].dispose(); }).catch(e => { chiesto = null; console.warn('Fango', e); });

export const fangoMat = new THREE.MeshStandardMaterial({ roughness: 0.9, metalness: 0 });
fangoMat.onBeforeCompile = sh => { Object.assign(sh.uniforms, U);
  sh.vertexShader = 'attribute vec4 fg; varying vec4 vFg; varying vec2 vSU; varying vec3 vWp;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vFg=fg; vSU=uv; vWp=(modelMatrix*vec4(position,1.)).xyz;');
  sh.fragmentShader = `uniform sampler2D tA,tI,tO,tE; uniform float uT; varying vec4 vFg; varying vec2 vSU; varying vec3 vWp;\n` + RUMORE4 + `
  // one footprint: c = its centre (metres), k = half its size; x = depth in metres, yz = how it slopes
  vec3 orma(vec2 p, vec2 c, float k, float q, float lod){ vec2 d=(p-c)/k*vec2(-1.,1.); if(max(abs(d.x),abs(d.y))>.97) return vec3(0.); vec3 o=textureLod(tI,vec2((d.x*.5+.5+q)/3.,d.y*.5+.5),lod).rgb; return vec3(o.x,o.yz*vec2(-.5,.5)/k); }
  vec3 orme(vec2 p, float e, float lod){ vec3 h=vec3(0.); // p = (u, metres along the road)
    if(e<5.){ float a=p.y/3.3, i=floor(a), m=mod(i,2.)*2.-1.; h+=.34*orma(p,vec2(-3.4+2.2*sin(i*3.3*.021)+m*.62,(i+.5)*3.3),1.15,0.,lod);
      a=p.y/3.9+.37; i=floor(a); m=mod(i,2.)*2.-1.; h+=.30*orma(p,vec2(5.2+1.6*sin(i*3.9*.017+2.)+m*.58,(i+.5-.37)*3.9),1.05,0.,lod);
      a=p.y/5.4; i=floor(a); m=mod(i,2.)*2.-1.; h+=.42*orma(p,vec2(1.2+3.2*sin(i*5.4*.011+4.)+m*1.35,(i+.5)*5.4),1.75,1.,lod); }
    else { float a=p.y/1.25, i=floor(a), m=mod(i,2.)*2.-1.; h+=.16*vec3(1.,m,1.)*orma(p*vec2(m,1.),vec2((-4.6+1.2*sin(i*.05)+m*.30)*m,(i+.5)*1.25),.52,2.,lod);
      a=p.y/1.32+.4; i=floor(a); m=mod(i,2.)*2.-1.; h+=.16*vec3(1.,m,1.)*orma(p*vec2(m,1.),vec2((4.0+1.4*sin(i*.043+1.)+m*.30)*m,(i+.5-.4)*1.32),.50,2.,lod); }
    return h; }
  vec3 fN; float fR, fG; vec3 fE;\n` + sh.fragmentShader.replace('#include <map_fragment>', `
  { vec2 p=vec2(vSU.y,vSU.x); float e=vFg.x, dh=vFg.y, su=vFg.z, a=abs(p.x), D=length(cameraPosition-vWp), near=smoothstep(75.,18.,D); vec4 r1=vn4(p*vec2(.55,.23)+1.7), r2=vn4(p*vec2(.21,.055)+7.); /* all the noises of the road, at two sizes */ float f=smoothstep(.0,1.,fract(e)+ (r1.g-.5)*.5*step(.001,fract(e)));
    float et=(floor(e)+f+.5)/8.; vec4 e1=textureLod(tE,vec2(et,.25),0.), e2=textureLod(tE,vec2(et,.75),0.); vec3 terra=e1.rgb, acqua=e2.rgb; float pz=e1.a, cp=e2.a;
    { float nu=smoothstep(1630.,1654.,p.y)*smoothstep(1858.,1836.,p.y); terra=mix(terra,vec3(.300,.268,.330),nu); acqua=mix(acqua,vec3(.165,.148,.235),nu); } /* the floor of the nucleus */
    vec2 q1=p/10.24, q2=mat2(.8,.6,-.6,.8)*p/6.7+vec2(.31,.77); float mx=smoothstep(.35,.65,r2.b); // the same tile twice, turned and of another size: it never repeats
    vec4 n1=texture2D(tA,q1), n2=texture2D(tA,q2); float gr=mix(n1.a,n2.a,mx); vec3 cc=gr*mix(vec3(1.),vec3(1.10,1.,.88),smoothstep(.62,.74,gr)); /* the pebbles are warmer */ vec2 g1=n1.rg*2.-1., g2=(n2.rg*2.-1.)*mat2(.8,.6,-.6,.8); vec2 t=mix(g1,g2,mx)*1.25; float H=mix(n1.b,n2.b,mx);
    float L=r2.r*.62+r1.r*.38; // the large hollows, long as the road
    vec3 xs=(abs(p.x-vec3(-5.8,0.,5.8)-.7*sin(p.y*.019+vec3(0.,2.,4.))-.35*(vn4(vec2(p.y*.12,9.)).rgb-.5))-.92)*2.6; xs=exp(-xs*xs); float solco=max(xs.x,max(xs.y,xs.z))*smoothstep(10.6,9.,a);
    float imp=0.; vec2 dimp=vec2(0.); if((e>3.5&&e<5.)||e>6.4){ if(near>0.&&a<10.4){ float w=max(fwidth(p.x),fwidth(p.y)), lod=clamp(log2(w*230.),0.,6.); vec3 o=orme(p,e,lod)*(e<5.?smoothstep(3.5,4.,e):smoothstep(6.4,6.9,e)); imp=o.x; dimp=o.yz*near; } }
    float alt=(H-.5)*.55+(L-.5)*1.25-solco*.13+imp*2.4; float W=-.36+pz*1.35; float fa=min(.25,fwidth(alt)*1.2); float pud=smoothstep(W+.05+fa,W-.04-fa,alt)*(1.-smoothstep(10.2,11.3,a));
    float bagna=smoothstep(W+.42,W,alt); // the mud around the water is darker and shines
    // cracks: of the dry earth, or of the crust over the lava
    float cr=0.; if(cp>.02){ float k1=texture2D(tO,p/5.6).r, k2=texture2D(tO,p.yx/2.3+.3).r; cr=(1.-smoothstep(.06,.42,k1))*.95+(1.-smoothstep(.05,.45,k2))*.35*near; cr=clamp(cr,0.,1.)*cp*mix(1.,smoothstep(.75,.35,bagna),step(3.,e)); }
    vec3 c=terra*(.42+1.20*cc)*(.80+.42*r2.g)*mix(1.,.52,bagna*smoothstep(.3,.9,e)); c=mix(c,c*vec3(1.28,1.17,1.02),smoothstep(.55,.9,H)*.6*(1.-bagna)); c*=1.-.28*solco; c*=1.+clamp(imp*3.2,-.55,.4); c*=1.-.72*cr;
    fE=vec3(0.); if(e<1.){ float br=.55+.45*sin(uT*1.3+vn(p*.22)*9.); fE=vec3(1.5,.27,.030)*pow(cr,1.9)*br*(1.-f)*(.16+.84*smoothstep(.42,.74,r2.g)); } /* embers only in some patches of the road */
    if(e>.5&&e<2.){ float b=smoothstep(.80,.96,vn(p*2.1+vec2(0.,uT*.05))); c=mix(c,c*vec3(1.1,1.9,1.4),b*.5*smoothstep(.5,1.,e)*smoothstep(2.,1.4,e)); }
    if(e>1.&&e<3.){ float v=abs(vn(p*.55+vn(p*.3)*2.)-.5); c=mix(c,c*vec3(1.24,1.04,1.06),smoothstep(.06,.0,v)*(1.-abs(e-2.))); }
    // the ditch and the bank: bare earth in layers where it is steep, grass on the edge, muddy water at the bottom
    float riva=smoothstep(10.9,12.2,a); if(riva>0.){ vec4 r3=vn4(p*.9); float ny=clamp(vFg.w,0.,1.), rip=smoothstep(.93,.62,ny)*riva, st=vn(vec2(dh*4.6+r1.a*1.8,p.y*.045)), st2=vn(vec2(dh*13.+r3.r*1.3,p.y*.16));
      vec3 lato=mix(terra*.85,terra*vec3(1.75,1.60,1.45)+.02,smoothstep(.35,.75,st))*(.62+.55*st2)*(.55+.9*cc); lato*=.50+.50*smoothstep(-1.2,.9,dh); float sas=smoothstep(.80,.88,vn(p.yx*vec2(1.3,1.)+vec2(0.,dh*2.6))); lato=mix(lato,vec3(.30,.27,.23)*(.6+.8*cc),sas*.75*smoothstep(3.2,3.9,e)); c=mix(c,lato,rip);
      float er=smoothstep(.75,1.55,dh+(r3.g-.5)*1.3)*smoothstep(.45,.8,ny+(cc.g-.5)*.4); vec3 verde=e<4.9?vec3(.115,.150,.042):e<5.1?terra:mix(vec3(.070,.125,.030),vec3(.30,.215,.085),smoothstep(6.1,6.95,e)); if(e>3.05) c=mix(c,verde*(.45+1.1*cc),er*.9*smoothstep(3.05,3.95,e));
      float fondo=smoothstep(.12,-.12,dh+.74+(r3.b-.5)*.34+(H-.5)*.12*near)*smoothstep(.5,1.,e); pud=max(pud,fondo*riva); c*=mix(1.,.62,riva*smoothstep(.45,-.7,dh)*(1.-er)); }
    if(e<1.) c*=mix(1.,.60,smoothstep(13.,18.,a)*(1.-f)); /* the edge of the strip takes the dark of the land of the first age */
    pud*=smoothstep(.55,1.,e)*(1.-smoothstep(2006.,2014.,p.y)*smoothstep(2497.,2490.,p.y)); /* (no puddles at the bottom of the sea) */ c=mix(c,acqua*(.8+.4*r1.b),pud*.93);
    vec2 on=vec2(0.); if(pud>.004) on=vec2(vn(p*1.3+uT*.35)-.5,vn(p.yx*1.3-uT*.3)-.5)*.05; vec2 inc=t*mix(1.,.55,smoothstep(20.,90.,D))-dimp*2.2; vec2 fin=mix(inc,on,pud); fN=vec3(fin,pud);
    fR=mix(mix(.93,.42,bagna*smoothstep(.3,.9,e)*(1.-.5*smoothstep(2.4,2.9,e)*smoothstep(3.7,3.2,e))),.045,pud); diffuseColor.rgb=c*mix(1.,.55,su); }`)
    .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=fR;')
    .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
  { float h=vFgH; vec3 lu=vec3(cos(h),0.,-sin(h)), ls=vec3(sin(h),0.,cos(h)); vec3 wn=normalize((vec4(normal,0.)*viewMatrix).xyz); wn=mix(wn,vec3(0.,1.,0.),fN.z*.92); wn=normalize(wn+lu*fN.x+ls*fN.y); normal=normalize((viewMatrix*vec4(wn,0.)).xyz); }`)
    .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
 totalEmissiveRadiance+=fE;`)
    .replace('#include <opaque_fragment>', `#ifdef USE_FOG
 if(fN.z>.004){ vec3 vv=normalize(cameraPosition-vWp); float fr=.05+.80*pow(1.-clamp(vv.y+(fN.x+fN.y)*.5,0.,1.),3.6), nu=.72+.42*vn(vWp.xz*.045+vv.xz*3.); float om=mix(.34,.60,smoothstep(.02,.25,dot(reflectedLight.directDiffuse,vec3(1.))*20.)); outgoingLight+=fogColor*nu*fr*fN.z*om*mix(1.,.55,smoothstep(11.,13.,abs(vSU.y))); } // the water gives back the sky
#endif
#include <opaque_fragment>`);
  sh.vertexShader = 'attribute float rh; varying float vFgH;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vFgH=rh;'); sh.fragmentShader = 'varying float vFgH;\n' + sh.fragmentShader; };

// the lakes of lava that have gone cold on the young Earth: big dark slabs, a little tilted, thin cracks; in some of them the fire still breathes, slowly. (The cracks are those of the road's own picture, much larger)
export const crostaM = new THREE.MeshStandardMaterial({ roughness: 0.78, metalness: 0 });
crostaM.customProgramCacheKey = () => 'crosta della prima era';
crostaM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { tO: U.tO, tN4: U.tN4, uT: U.uT });
  sh.vertexShader = 'varying vec3 vWp;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vWp=(modelMatrix*vec4(position,1.)).xyz;');
  sh.fragmentShader = `uniform sampler2D tO; uniform float uT; varying vec3 vWp;\n` + RUMORE4 + `float gC, gA;\n` + sh.fragmentShader.replace('#include <map_fragment>', `
  { vec2 p=vWp.xz; vec4 r=vn4(p*.045+3.), r1=vn4(p*.31+9.); vec2 q=p+(r1.rg-.5)*1.6; float D=length(cameraPosition-vWp);
    float k1=texture2D(tO,q/31.).r, k2=texture2D(tO,q.yx/11.3+.37).r; /* the same cracks at two sizes: the great slabs, and the splits inside them */
    float c1=1.-smoothstep(.10,.46,k1), c2=(1.-smoothstep(.06,.34,k2))*smoothstep(170.,40.,D); gC=max(c1,c2*.55);
    float liscia=smoothstep(.30,.72,r.g), grana=.72+.56*vn(p*1.9)*smoothstep(120.,30.,D);
    vec3 c=mix(vec3(.050,.043,.045),vec3(.112,.088,.082),liscia)*grana; c*=.84+.34*smoothstep(.45,.95,k1); /* the slabs are paler in the middle, where the ash lies */
    diffuseColor.rgb=c*(1.-.80*gC);
    float viva=smoothstep(.40,.66,r.b)*smoothstep(.15,.55,r1.b*.5+r.a*.7); gA=pow(c1,1.5)*viva*(.66+.34*sin(uT*.55+r.a*17.)); }`)
   .replace('#include <aomap_fragment>', 'reflectedLight.directSpecular*=.12; reflectedLight.indirectSpecular*=.4; /* old crust, dull: no glare of the low sun on it */')
   .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
  { float alto=-.55*gC; vec3 X=dFdx(-vViewPosition), Y=dFdy(-vViewPosition), a=cross(Y,normal), b=cross(normal,X); float e=dot(X,a); if (abs(e)>1e-8) normal=normalize(abs(e)*normal-sign(e)*(dFdx(alto)*a+dFdy(alto)*b)*.8); }`)
   .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
 totalEmissiveRadiance+=mix(vec3(.42,.026,.004),vec3(1.10,.22,.022),smoothstep(.25,.8,gA))*gA*1.5;`); };

// the strip of one chunk, bank included: a row every two metres, narrow columns where the ground bends
const COL = [18.4, 17.9, 17.4, 16.9, 16.4, 15.9, 15.4, 14.9, 14.4, 13.8, 13.2, 12.6, 12, 11.4, 10.8, 7.5, 3.8, 0], COLU = [...COL, ...COL.slice(0, -1).reverse().map(u => -u)];
export const eta = s => { const [i, w] = passaggio(s, 0.6); return i ? i - 1 + w : 0; }; // 3.4 = between the sea and the dinosaurs
export function* fangoStrip(i0, i1) { // (a few rows for every picture)
  ensure(i1 + 1); const p = [], uv = [], fg = [], rh = [], ix = [], n = COLU.length, S = []; for (let i = i0 * 2; i <= i1 * 2; i++) { const s = i * DS / 2; if (s === BURR[1]) S.push([s, 3]); S.push([s, 0]); if (s === BURR[0]) S.push([s, 3]); }
  for (let m = 0; m < S.length; m++) { if (m && m % 16 === 0) yield; const [s, orlo] = S[m], i = Math.min(PH.length - 2, s / DS | 0), h = PH[i] + (PH[i + 1] - PH[i]) * (s / DS - i), y = roadY(s), e = eta(s);
    for (const u of COLU) { const a = Math.abs(u), q = worldAt(s, u), d = a <= 10.8 ? 0.02 : heightAt(s, u) - y + 0.02, k = Math.max(sstep(9, 1, BURR[0] - s) * (s <= BURR[0] ? 1 : 0), sstep(9, 1, s - BURR[1]) * (s >= BURR[1] ? 1 : 0)) * 0.6; p.push(q.x, y + d - orlo, q.z); uv.push(s, u); fg.push(e, d, k, 1); rh.push(h); }
    if (!m || (s > BURR[0] + 0.1 && S[m - 1][0] < BURR[1] - 0.1)) continue; for (let j = 0; j < n - 1; j++) { const a = (m - 1) * n + j, b = a + 1, c = a + n, d = c + 1; ix.push(a, c, b, b, c, d); } } yield;
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setAttribute('rh', new THREE.Float32BufferAttribute(rh, 1)); g.setIndex(ix); g.computeVertexNormals();
  const N = g.attributes.normal; let su = 0; for (let i = 0; i < N.count; i++) su += N.getY(i); if (su < 0) { const x = g.index.array; for (let i = 0; i < x.length; i += 3) { const t = x[i + 1]; x[i + 1] = x[i + 2]; x[i + 2] = t; } g.computeVertexNormals(); } for (let i = 0; i < N.count; i++) fg[i * 4 + 3] = Math.abs(g.attributes.normal.getY(i));
  g.setAttribute('fg', new THREE.Float32BufferAttribute(fg, 4)); const m = new THREE.Mesh(g, fangoMat); m.receiveShadow = true; return m;
}
// how much the coarse ground is lowered under the strip, so that it never shows through
export const sotto = u => { const a = Math.abs(u); return a < BORDO_T - 0.7 ? 0.7 : a < BORDO_T + 0.5 ? 0.12 : 0; };
