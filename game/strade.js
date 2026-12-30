// The highways: 'citta' (an elevated road over a neon city, from the night to the dawn) and 'deserto' (red mesas at sunset).
// Everything is drawn in code: façades, streets and wet asphalt are small shaders, so a whole city costs a handful of draw calls.
import * as THREE from 'three';
import { pienoSabbia } from './core.js'; import { stradaM as cartaM } from './carta.js';
import { nellaVasca, TUBO } from './core.js';
import { inStazione } from './core.js';
const chiuso = (s, m = 0) => nellaVasca(s, m) || inStazione(s, m); // where a gallery takes the place of the motorway
import { rng, clamp, lerp, sstep, fbm, vnoise, worldAt, pathAt, squashU, roadY, heightAt, padK, GIRO, quota, forma, chasmK, balzoDi, ensure, PX, PZ, PH, DS, isMobile, GFX, normalFrom, renderer, RUMORE } from './core.js';

export const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), C = h => new THREE.Color(h);
const ANISO = Math.min(isMobile && GFX !== 'hd' ? 6 : 16, renderer.capabilities.getMaxAnisotropy()), LOW = GFX === 'risparmio';
export const NOISE = 'float h21(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*7.31+p.y*3.17); }\n' + RUMORE;
export function tex(w, h, draw, rep = false, srgb = true) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = ANISO; if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; }
export const RWS = 14.9, WALL = 15.0, LAMP = 40, ground = { citta: 0, deserto: 0 };
// shared by every night shader: how dark it is, the time, and where the player's car is (s, u, lights on)
export const nightU = { value: 1 }, timeU = { value: 0 }, carU = { value: V3() };

// ---------- asphalt ----------
const asphalt = (base, spread, yellow) => tex(1024, 1024, (g, w, h) => { const r = rng(77), X = u => (0.5 - u / (2 * RWS)) * w; g.fillStyle = base; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 60; i++) { const x = r() * w, y = r() * h, q = 40 + r() * 120; for (const oy of [-h, 0, h]) { const gr = g.createRadialGradient(x, y + oy, 0, x, y + oy, q); gr.addColorStop(0, r() < 0.5 ? 'rgba(0,0,0,.10)' : 'rgba(255,255,255,.045)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x - q, y + oy - q, q * 2, q * 2); } }
  for (let i = 0; i < 90000; i++) { const v = (spread[0] + r() * (spread[1] - spread[0])) | 0; g.fillStyle = `rgba(${v},${v},${v + 3},${0.25 + r() * 0.55})`; const q = 0.7 + r() * 1.5; g.fillRect(r() * w, r() * h, q, q); }
  for (const lane of [-7, 0, 7]) for (const e of [-1.3, 1.3]) { const x = X(lane + e), q = 26, gr = g.createLinearGradient(x - q, 0, x + q, 0); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(0.5, 'rgba(0,0,0,.16)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x - q, 0, q * 2, h); }
  g.strokeStyle = 'rgba(8,8,10,.34)'; for (let i = 0; i < 4; i++) { let x = r() * w, y = 60 + r() * (h - 300); g.lineWidth = 0.8 + r() * 0.8; g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 26; k++) { x += (r() - 0.5) * 9; y += r() * 9; g.lineTo(x, y); } g.stroke(); }
  g.fillStyle = 'rgba(12,12,14,.3)'; g.fillRect(0, h * 0.5, w, 2); // expansion joint
  const line = (u, wd, c, y0 = 0, y1 = h) => { g.fillStyle = c; g.fillRect(X(u) - wd / 2, y0, wd, y1 - y0); };
  const W = '#e9e7df'; line(10.5, 7, W); line(-10.5, 7, W); for (const u of [-3.5, 3.5]) line(u, 5.5, W, 0, h * 0.42); if (yellow) { line(0.18, 4.5, yellow); line(-0.18, 4.5, yellow); }
  for (let i = 0; i < 9000; i++) { const u = [10.5, -10.5, 3.5, -3.5, 0][(r() * 5) | 0]; g.fillStyle = `rgba(40,40,44,${r() * 0.5})`; g.fillRect(X(u) + (r() - 0.5) * 14, r() * h, 1 + r() * 2, 1 + r() * 2); } // worn paint
}, true);
const cityTex = asphalt('#33343a', [26, 92]), sunTex = asphalt('#6b6460', [70, 150], '#e0a92e');
export const wetMat = new THREE.MeshStandardMaterial({ map: cityTex, normalMap: normalFrom(cityTex, 2.2), roughness: 0.62, metalness: 0 });
export const iceMat = new THREE.MeshStandardMaterial({ map: cityTex, normalMap: normalFrom(cityTex, 1.8), color: 0xd8e2f4, roughness: 0.5, metalness: 0 }), ashMat = new THREE.MeshStandardMaterial({ map: cityTex, normalMap: iceMat.normalMap, color: 0xffffff, roughness: 0.55, metalness: 0 });
iceMat.color.setRGB(1.75, 1.9, 2.2); ashMat.color.setRGB(2.1, 1.75, 1.65);
export const lavaR = { value: new THREE.Vector2(800, 1250) };
const CHIARA = { isola: 1 }; // pale roads of coral sand
const COVER = { deserto: [0xe2bb92, 0.62], neve: [0xe4ebf6, 0.75], vulcano: [0xc9a876, 1], isola: [0xf0e0bd, 0.8], costa: [0xdcc79c, 0.3], faro: [0x6f7048, 0.35] };
// asphalt with drifts of sand or snow on its ragged edges, and puddles that mirror the sky
// the mountain road: packed snow, with the grooves of those who went by, a little bluer and shiny where it has turned to ice
const NEVICATA = `float co=abs(abs(mod(vSU.y+3.5,7.)-3.5)-1.25), sol=smoothstep(.62,.22,co+(n2-.5)*.55+(n3-.5)*.25)*smoothstep(12.6,11.,e); cov=1.; pud=0.; sc=uCv*(.90+.14*n3+.06*n4)*mix(vec3(1.),vec3(.66,.76,.90),sol*(.55+.45*n2)); sc*=.93+.12*smoothstep(.30,.0,abs(co-.62)-.05)*n2;`;
const wildMat = (t, hex, mappa = cityTex) => { const m = new THREE.MeshStandardMaterial({ map: mappa, normalMap: iceMat.normalMap, color: hex, roughness: 0.62, metalness: 0 }), [cv, amt] = COVER[t]; m.onBeforeCompile = sh => { sh.uniforms.uCv = { value: C(cv) }; sh.uniforms.uLv = lavaR;
  sh.vertexShader = 'attribute float sandK; varying float vSk; varying vec2 vSU;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>\n vSk = sandK; vSU = vec2(uv.y*16., (0.5-uv.x)*${(2 * RWS).toFixed(2)});`);
  sh.fragmentShader = 'uniform vec3 uCv; uniform vec2 uLv; varying float vSk; varying vec2 vSU;\n' + NOISE + sh.fragmentShader.replace('#include <roughnessmap_fragment>', `float e=abs(vSU.y), n1=vn(vec2(vSU.x*.06,sign(vSU.y)*3.+vSU.y*.05)), n2=vn(vSU*vec2(.5,.9)), n3=vn(vSU*vec2(2.6,3.4)), n4=vn(vSU*11.);
    float cov=smoothstep(-.10,.16,(e-14.3+n1*5.6*${amt.toFixed(2)}-2.4)*.22+(n2-.5)*.5+(n3-.5)*.34+(n4-.5)*.2); float dst=smoothstep(.62,.95,n2*.5+n3*.3+n4*.35)*${t === 'neve' ? '.55' : '.22'}; cov=max(max(cov,dst*smoothstep(2.,9.,e)),smoothstep(.0,.4,vSk*1.5-.35+(n2-.5)*.5+(n3-.5)*.3));
    float pud=smoothstep(.50,.62,vn(vSU*vec2(.055,.13)+7.)*.7+vn(vSU*vec2(.24,.42))*.3)*(1.-cov); vec3 sc=uCv*(.78+.24*n3+.16*n4); ${CHIARA[t] ? 'diffuseColor.rgb=min(diffuseColor.rgb,vec3(.86,.83,.76)); pud*=.45;' : ''} ${t === 'costa' ? 'pud*=.3;' : t === 'deserto' ? 'pud=0.; sc*=.93+.10*sin(vSU.x*5.+n2*9.+n3*3.);' : ''} ${t === 'vulcano' ? 'sc=mix(sc,sc*vec3(.17,.15,.17),smoothstep(uLv.x,uLv.y,vSU.x));' : ''}
    ${t === 'neve' ? NEVICATA : ''} diffuseColor.rgb=mix(diffuseColor.rgb*mix(1.,.5,pud),sc,cov); float roughnessFactor=mix(mix(.72,.07,pud),.95,cov);${t === 'neve' ? ' roughnessFactor=mix(roughnessFactor,.34,sol*.8);' : ''}`)
    .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n normal=normalize(mix(normal,vNormal,max(pud,' + (t === 'deserto' ? 'cov*.9' : '0.') + ')*.93));'); }; m.customProgramCacheKey = () => 'wild' + t; return m; };
const WILD = { deserto: wildMat('deserto', new THREE.Color(0xffffff), sunTex), neve: wildMat('neve', new THREE.Color().setRGB(3.0, 2.7, 2.3)), vulcano: wildMat('vulcano', new THREE.Color().setRGB(3.0, 2.62, 2.1)), costa: wildMat('costa', new THREE.Color().setRGB(5.4, 4.9, 4.2)), isola: wildMat('isola', new THREE.Color().setRGB(9.4, 8.3, 6.7)), faro: wildMat('faro', new THREE.Color().setRGB(3.0, 2.7, 2.2)) };
// where two landscapes of the Gran Tour meet each road has a second version that leaves holes: part 1 goes away, part 2 comes in
// the jazz streets: the same wet asphalt, lighter and a little warm
const jazzMat = wetMat.clone(); jazzMat.map = wetMat.map; jazzMat.normalMap = wetMat.normalMap; jazzMat.color.setRGB(2.5, 2.35, 2.25);
const ROADS = {}; export const stradaRoad = (t, part = 0) => { if (t === 'libro') return cartaM; const m = { citta: wetMat, jazz: jazzMat, ...WILD }[t] || dryMat; if (!part) return m; const id = t + part; if (ROADS[id]) return ROADS[id]; const q = m.clone(); q.map = m.map; q.normalMap = m.normalMap;
  q.onBeforeCompile = sh => { m.onBeforeCompile(sh); sh.vertexShader = 'attribute float tk; varying float vTk; varying vec2 vRu;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>\n vTk = tk; vRu = vec2(uv.y*16., (0.5-uv.x)*${(2 * RWS).toFixed(2)});`);
    const nz = sh.fragmentShader.includes('float vn(') ? '' : NOISE; sh.fragmentShader = 'varying float vTk; varying vec2 vRu;\n' + nz + sh.fragmentShader.replace('#include <map_fragment>', `{ float q=vn(vRu*vec2(.05,.11)+3.)*.55+vn(vRu*vec2(.21,.34))*.3+vn(vRu*1.7)*.15; bool nw=q<vTk*1.24-.12; if(${part === 1 ? 'nw' : '!nw'}) discard; }\n#include <map_fragment>`); };
  q.customProgramCacheKey = () => 'giro' + id; return ROADS[id] = q; };
export const dryMat = new THREE.MeshStandardMaterial({ map: sunTex, normalMap: normalFrom(sunTex, 2.4), roughness: 0.88, metalness: 0 });
// Wet road at night. Instead of dozens of real lights, each pixel follows its own reflected ray up to the row of street lamps
// and across to the neon fronts: that gives the long bright streaks, and works at the cost of one light.
// (the grain that breaks the reflections up is taken from the strip of asphalt between the painted lines: with the lines in it, dotted ghosts of them
// ran along the road; and a neon front that would be squeezed into less than a pixel is left out, or it breaks up into thin arcs)
jazzMat.onBeforeCompile = sh => wetMat.onBeforeCompile(sh);
wetMat.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uN: nightU, uCarP: carU });
  sh.vertexShader = 'attribute float rh; varying float vH; varying vec2 vSU; varying vec3 vWp;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>\n vH = rh; vSU = vec2(uv.y*16., (0.5-uv.x)*${(2 * RWS).toFixed(2)}); vWp = (modelMatrix*vec4(position,1.)).xyz;`);
  sh.fragmentShader = 'uniform float uN; uniform vec3 uCarP; varying float vH; varying vec2 vSU; varying vec3 vWp;\n' + NOISE + sh.fragmentShader
    .replace('#include <roughnessmap_fragment>', `float pud = smoothstep(.46,.72, vn(vSU*vec2(.07,.16))*.65+vn(vSU*vec2(.31,.5))*.35); float roughnessFactor = roughness*mix(1.,.34,pud*uN); diffuseColor.rgb *= mix(1.,.72,pud*uN);`)
    .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
    { vec3 T=vec3(sin(vH),0.,cos(vH)), L=vec3(cos(vH),0.,-sin(vH)), V=normalize(cameraPosition-vWp);
      float near=smoothstep(70.,8.,length(cameraPosition-vWp)); vec2 gr=(texture2D(map,vec2(.41+.18*abs(fract(vMapUv.x*5.)*2.-1.),vMapUv.y*2.)).rg-.2)*near;
      vec3 n=normalize(vec3((gr.x-.05)*.10,1.,(gr.y-.05)*.10)+.03*vec3(vn(vWp.xz*1.7)-.5,0.,vn(vWp.zx*1.3+9.)-.5)); vec3 R=reflect(-V,n); R.y=max(R.y,.015);
      float fr=.05+.95*pow(1.-max(dot(n,V),0.),4.), pool=0., H=9.6; vec3 em=vec3(0.);
      float s=vSU.x, u=vSU.y, k=floor(s/${LAMP}.+.5);
      for(int i=-1;i<=1;i++){ float d=s-(k+float(i))*${LAMP}.; for(int j=0;j<2;j++){ float e=u-(j==0?11.4:-11.4); float q=d*d+e*e+H*H; pool+=H*H*H*H/(q*q); } }
      em += diffuseColor.rgb*vec3(1.,.62,.40)*pool*1.75;
      float t=H/R.y, sh2=s+dot(R,T)*t, uh=u+dot(R,L)*t, ds=abs(sh2-floor(sh2/${LAMP}.+.5)*${LAMP}.), rg=mix(.085,.03,pud), w=.55+t*rg, wu=.45+t*rg*.42;
      float sp=(exp(-pow((uh-11.4)/wu,2.))+exp(-pow((uh+11.4)/wu,2.)))*exp(-ds*ds/(w*w*2.2))*exp(-t*.006);
      em += vec3(1.,.66,.42)*sp*fr*mix(1.5,3.6,pud);
      float ru=dot(R,L), t2=(sign(ru)*33.-u)/(abs(ru)<.02?.02*sign(ru+.0001):ru), yh=t2*R.y, sq=s+dot(R,T)*t2, id=floor(sq/17.); float hh=h21(vec2(id,sign(ru)*3.+7.));
      vec3 nc=.5+.5*cos(6.2831*(hh+vec3(0.,.36,.62))); em += mix(nc,vec3(1.,.6,.5),.35)*step(.66,hh)*smoothstep(9.,2.,fwidth(sq))*smoothstep(1.,9.,yh)*smoothstep(26.,9.,yh)*smoothstep(0.,.5,fract(sq/17.))*smoothstep(1.,.5,fract(sq/17.))*fr*mix(.05,.42,pud)*step(0.,t2);
      vec2 c=vec2(s-uCarP.x,u-uCarP.y); float hd=c.x-2.; if(uCarP.z>0.&&hd>0.) em += diffuseColor.rgb*vec3(.9,.95,1.)*uCarP.z*1.5*exp(-hd*.07)*smoothstep(0.,5.,hd)*(exp(-pow((c.y-.65-0.02*hd)/(1.1+hd*.10),2.))+exp(-pow((c.y+.65+.02*hd)/(1.1+hd*.10),2.)));
      float bk=-c.x-1.8; if(bk>0.) em += vec3(1.,.05,.04)*uCarP.z*.16*smoothstep(0.,1.4,bk)*exp(-bk*.55)*exp(-c.y*c.y*.7);
      totalEmissiveRadiance += em*uN; }`); };

// ---------- the city: façades ----------
// one unit box, instanced; the colour of the instance carries (seed, kind, tint): 0 brick, 1 plaster, 2 glass tower, 3 plain detail, 4 lamp metal
const BOX = new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, 0);
export const townMat = new THREE.MeshStandardMaterial({ roughness: 0.8 });
townMat.onBeforeCompile = sh => { sh.uniforms.uN = nightU;
  sh.vertexShader = 'varying vec3 vB, vBn, vSc; varying vec3 vId;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>\n vSc=vec3(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz)); vB=position*vSc; vBn=normal; vId=instanceColor;`);
  sh.fragmentShader = 'uniform float uN; varying vec3 vB, vBn, vSc, vId;\n' + NOISE + sh.fragmentShader.replace('#include <color_fragment>', `
    float sd=vId.x*97.3, kd=vId.y, ro=.85; vec3 glow=vec3(0.), wall; float hs=h21(vec2(sd,3.)), hb=h21(vec2(sd,8.));
    vec3 brick=mix(vec3(.30,.13,.09),vec3(.42,.27,.19),hs), plas=mix(vec3(.42,.39,.40),vec3(.30,.27,.33),hs), gls=mix(vec3(.05,.07,.11),vec3(.10,.08,.15),hs);
    wall = kd<.5?brick:kd<1.5?plas:kd<2.5?gls:kd<3.5?vec3(.20,.20,.23)*(.6+vId.z):vec3(.13,.13,.15);
    if(kd<2.5){ if(abs(vBn.y)>.5){ vec2 e=vSc.xz*.5-abs(vB.xz); float ed=min(e.x,e.y); wall=mix(vec3(.11,.11,.13)*(.7+.6*vn(vB.xz*.5+sd)),wall*1.1,smoothstep(.75,.6,ed)); if(kd>1.5||hb>.72) glow += (.5+.5*cos(6.2831*(hb*3.+vec3(0.,.33,.6))))*smoothstep(.35,.1,ed)*1.3; }
      else { float fx=abs(vBn.x)>.5?vB.z+vSc.z*.5:vB.x+vSc.x*.5, wd=abs(vBn.x)>.5?vSc.z:vSc.x, side=vBn.x*2.+vBn.z*5.+11.; float y=vB.y;
        float n=max(1.,floor(wd/(kd>1.5?2.1:3.1))); vec2 cs=vec2(wd/n,kd>1.5?3.5:3.4), p=vec2(fx,y-4.4)/cs, id=floor(p), f=fract(p); vec2 fw=fwidth(p); float far=smoothstep(.35,1.1,max(fw.x,fw.y));
        vec2 m=kd>1.5?vec2(.07,.13):vec2(.24,.24); vec2 a=smoothstep(m-fw*.7,m+fw*.7,f)*smoothstep(1.-m+fw*.7,1.-m-fw*.7,f)-0.; float win=a.x*a.y, top=vSc.y-y;
        float on=mix(kd>1.5?.40:.34,.10,1.-uN), r1=h21(id+vec2(sd,side)), r2=h21(id*1.7+vec2(side,sd)); float fl=step(.86,h21(vec2(id.y,sd+side))); float lit=max(step(1.-on,r1),fl*step(.25,r2)*step(1.5,kd));
        vec3 lc=mix(vec3(1.,.66,.32),vec3(1.,.86,.62),r2); if(kd>1.5) lc=mix(lc,vec3(.62,.80,1.),step(.55,r2)); lc*=.45+.75*h21(id+side)+.25*sin(f.x*9.+r2*9.)*(1.-far);
        float inside=.65+.5*(1.-f.y); float body=step(4.4,y)*step(1.3,top);
        if(kd<.5){ float by=y/.24, bx=fx/.55+.5*mod(floor(by),2.); float jn=min(smoothstep(0.,.18,fract(by)),smoothstep(0.,.08,fract(bx))), nr=smoothstep(.6,.15,fwidth(by)); wall*=mix(.92,.72+.28*jn+.22*(h21(floor(vec2(bx,by)))-.5),nr); }
        else if(kd>1.5) wall*=.8+.5*smoothstep(.03,.0,abs(f.x-.02));
        wall*=.82+.3*vn(vec2(fx*.4+sd,y*.12)); wall=mix(wall,wall*1.35,smoothstep(1.3,1.1,top)*step(kd,1.5));
        vec3 dark=vec3(.035,.045,.075); wall=mix(wall,dark,win*body); ro=mix(ro,.12,win*body);
        vec3 wl=lc*lit*inside*win; vec3 avg=vec3(1.,.74,.48)*on*(kd>1.5?.52:.24); glow+=mix(wl,avg*(.4+1.2*vn(p*.35+sd)),far)*body*(kd>1.5?1.05:1.25);
        float sg=floor(fx/6.5), sh3=h21(vec2(sg,sd+side)); if(kd<1.5&&y<4.2){ float sx=fract(fx/6.5), gl=smoothstep(.06,.09,sx)*smoothstep(.94,.91,sx)*smoothstep(.5,.6,y)*smoothstep(3.2,3.1,y); vec3 sc=mix(vec3(1.,.62,.30),vec3(1.,.88,.70),h21(vec2(sg,side))); glow+=sc*gl*(.7+.6*vn(vec2(fx*2.,y*3.)))*step(.22,sh3)*1.5; glow+=(.5+.5*cos(6.2831*(sh3*2.+vec3(0.,.3,.6))))*smoothstep(.06,.09,sx)*smoothstep(.94,.91,sx)*smoothstep(3.35,3.4,y)*smoothstep(3.95,3.9,y)*step(.45,sh3)*1.6; }
        glow+=wall*vec3(1.,.55,.33)*1.7*exp(-y*.13)*step(kd,1.5);
        if(kd>1.5&&vSc.y>34.){ vec3 cr=hb<.4?vec3(1.,.74,.42):hb<.7?vec3(.55,.75,1.):vec3(1.,.42,.70); glow+=cr*(smoothstep(2.6,2.4,top)*smoothstep(.5,.7,top)*1.9+exp(-abs(top-2.)*.16)*.16); }
      } }
    else if(kd>4.5) glow=vec3(1.,.12,.08)*2.5;
    diffuseColor.rgb=wall;`).replace('#include <roughnessmap_fragment>', 'float roughnessFactor = ro;').replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance += glow*uN;'); };

// ---------- the streets below ----------
const streetMat = new THREE.MeshStandardMaterial({ roughness: 0.75 });
streetMat.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uN: nightU, uT: timeU });
  sh.vertexShader = 'varying vec2 vSU;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vSU = uv;');
  sh.fragmentShader = 'uniform float uN, uT; varying vec2 vSU;\n' + NOISE + `float bandS(float x,float a,float b,float w){ return smoothstep(a-w,a+w,x)*smoothstep(b+w,b-w,x); }\n` + sh.fragmentShader.replace('#include <color_fragment>', `
    float s=vSU.x, u=abs(vSU.y), sg=sign(vSU.y), w=max(fwidth(vSU.x),fwidth(vSU.y)), c=mod(s,80.)-40.; float ww=max(.08,w);
    float along=max(step(u,27.),bandS(u,73.,83.,ww)), cross=smoothstep(6.+ww,6.-ww,abs(c)), rd=max(along,cross); vec3 g=vec3(.17,.165,.18)*(.8+.35*vn(vSU*.6)); vec3 as=vec3(.055,.056,.066)*(.8+.4*vn(vSU*vec2(.4,1.3)));
    float cu=u<50.?u-22.:u-78.; vec3 ln=vec3(.75);
    float dash=step(.5,fract(s/6.))*smoothstep(.14+ww,.14,abs(cu))*step(7.,abs(c)), dc=step(.5,fract(u/6.))*smoothstep(.14+ww,.14,abs(c))*(1.-along); as=mix(as,ln,.8*max(dash,dc)/(1.+w*5.));
    float zb=bandS(abs(c),7.2,10.2,ww)*step(.5,fract(u/1.3))*along; as=mix(as,ln,zb*.75/(1.+w*3.));
    g=mix(g,as,rd); vec3 e=vec3(0.);
    float px=mod(s+13.,26.)-13., pu=min(abs(u-28.5),abs(u-71.5)); e+=g*vec3(1.,.60,.34)*4.2*exp(-(px*px+pu*pu)*.022);
    for(int i=0;i<2;i++){ float d=i==0?1.:-1., la=cu*sg*d-2.1; float q=s*d*sg-uT*(9.+3.*float(i))+(u>50.?31.:0.), id=floor(q/34.), f=(fract(q/34.)-.5)*34., on=step(.35,h21(vec2(id,sg*5.+u*0.+(u>50.?9.:2.))))*along;
      float lat=exp(-la*la*1.1); e+=on*lat*(vec3(1.,.93,.78)*(1.7*exp(-pow((f-2.)*1.4,2.))+.35*smoothstep(1.,3.,f)*exp(-max(f-2.,0.)*.16))+vec3(1.,.06,.04)*1.6*exp(-pow((f+2.2)*1.6,2.))); g=mix(g,vec3(.12,.12,.15),on*step(abs(la),.95)*step(abs(f),2.1)); }
    diffuseColor.rgb=g;`).replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance += e*uN;'); };

// ---------- neon signs (made-up names) ----------
const SIGNS = ['CALOPSITA', 'BAR LUNA', 'PIZZERIA', 'GELATO', 'CINEMA', 'AURORA', 'MUSICA', 'NIDO CLUB', 'LIBRERIA', 'CAFFÈ', 'TEATRO', 'PULLI', 'FIORI', 'PASTA', 'DISCO', 'OFFICINA'], NEON = ['#ff4f9a', '#4fd8ff', '#ff7a3a', '#8cff9a', '#ffd24a', '#b98cff', '#ff5a5a', '#5a9aff'];
const signTex = tex(1024, 1024, (g, w, h) => { g.fillStyle = '#000'; g.fillRect(0, 0, w, h); g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
  SIGNS.forEach((t, i) => { const x = (i % 2) * 512, y = (i >> 1) * 128, c = NEON[(i * 3) % 8], c2 = NEON[(i * 5 + 1) % 8]; g.save(); g.beginPath(); g.rect(x, y, 512, 128); g.clip(); g.fillStyle = '#0a0a10'; g.fillRect(x + 6, y + 6, 500, 116);
    let fs = 78; g.font = `700 ${fs}px "Trebuchet MS", Arial, sans-serif`; const tw = g.measureText(t).width; if (tw > 420) g.font = `700 ${fs * 420 / tw}px "Trebuchet MS", Arial, sans-serif`;
    g.shadowColor = c2; g.shadowBlur = 14; g.strokeStyle = c2; g.lineWidth = 4; g.beginPath(); g.roundRect(x + 18, y + 16, 476, 96, 20); g.stroke();
    g.shadowColor = c; for (const [b, lw, col] of [[26, 9, c], [12, 6, c], [4, 2.4, '#fff']]) { g.shadowBlur = b; g.strokeStyle = col; g.lineWidth = lw; g.strokeText(t, x + 256, y + 67); } g.restore(); }); });
const signMat = new THREE.MeshBasicMaterial({ map: signTex, toneMapped: false, side: THREE.DoubleSide });
// soft halo for lamps and beacons
const haloTex = tex(128, 128, (g) => { const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.06, 'rgba(255,240,225,.95)'); gr.addColorStop(0.16, 'rgba(255,200,170,.36)'); gr.addColorStop(0.45, 'rgba(255,150,140,.10)'); gr.addColorStop(1, 'rgba(255,120,140,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); });
export const haloMat = new THREE.PointsMaterial({ map: haloTex, size: 13, vertexColors: true, sizeAttenuation: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false });

// ---------- concrete, metal, rocks: one vertex-coloured material ----------
export const plainMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.82 }), metalMat = new THREE.MeshStandardMaterial({ color: 0x9aa0aa, metalness: 0.9, roughness: 0.32 });
// concrete is lit by the street lamps too: the uv carries (s, height)
const wallMat = new THREE.MeshStandardMaterial({ color: 0x8d8a8c, roughness: 0.86 });
wallMat.onBeforeCompile = sh => { sh.uniforms.uN = nightU; sh.vertexShader = 'varying vec2 vSH;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vSH = uv;');
  sh.fragmentShader = 'uniform float uN; varying vec2 vSH;\n' + NOISE + sh.fragmentShader.replace('#include <color_fragment>', `float st=vn(vec2(vSH.x*1.6,vSH.y*.5))*.5+vn(vSH*vec2(6.,2.))*.3+vn(vSH*21.)*.2; diffuseColor.rgb*=.62+.6*st; diffuseColor.rgb*=1.-.55*smoothstep(.05,.0,abs(fract(vSH.x/8.)-.5)*8.); float dl=(fract(vSH.x/${LAMP}.+.5)-.5)*${LAMP}.;`)
    .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance += diffuseColor.rgb*vec3(1.,.60,.38)*uN*(.16+.95*exp(-dl*dl*.012))*smoothstep(-3.,.6,vSH.y);'); };
// a profile [u, y] swept along the road; y is measured from the asphalt
export function sweep(prof, i0, i1, sd, mat, lod = 1) { const p = [], uv = [], ix = [], n = prof.length; for (let i = i0; i <= i1; i += lod) { const s = i * DS, h = PH[i], lx = Math.cos(h), lz = -Math.sin(h), y = roadY(s); for (const [u, dy] of prof) { p.push(PX[i] + lx * u * sd, y + dy, PZ[i] + lz * u * sd); uv.push(s, dy); } }
  const m = Math.floor((i1 - i0) / lod); for (let i = 0; i < m; i++) for (let j = 0; j < n - 1; j++) { const a = i * n + j, b = a + 1, c = a + n, d = c + 1; ix.push(...(sd > 0 ? [a, b, c, b, d, c] : [a, c, b, b, c, d])); }
  let g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); g = g.toNonIndexed(); g.computeVertexNormals(); return new THREE.Mesh(g, mat); }

const Q = new THREE.Quaternion(), E = new THREE.Euler(); export const TP = {};
class Boxes { constructor() { this.m = []; this.c = []; }
  add(s, u, y, w, h, d, seed, kind, tint = 0.5, ds = 0, du = 0, ry = 0) { pathAt(s, TP); const k = Math.max(0.35, Math.abs(squashU(s, u + 0.5) - squashU(s, u - 0.5))), p = worldAt(s, u); const H = TP.h, x = p.x + Math.sin(H) * ds + Math.cos(H) * du, z = p.z + Math.cos(H) * ds - Math.sin(H) * du; this.m.push(new THREE.Matrix4().compose(V3(x, y, z), Q.setFromEuler(E.set(0, H + ry, 0)).clone(), V3(kind > 2.5 ? w : w * k, h, d))); this.c.push(new THREE.Color().setRGB(seed, kind, tint, THREE.LinearSRGBColorSpace)); return V3(x, y, z); }
  mesh() { const me = new THREE.InstancedMesh(BOX, townMat, this.m.length); this.m.forEach((m, i) => { me.setMatrixAt(i, m); me.setColorAt(i, this.c[i]); }); me.userData.keep = true; me.computeBoundingSphere(); return me; } }
export function points(list, mat) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(list.flatMap(q => [q[0].x, q[0].y, q[0].z]), 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(list.flatMap(q => q[1]), 3)); const m = new THREE.Points(g, mat); m.renderOrder = 4; return m; }

// street lamp: a tapered pole on the wall with an arm over the lane
const lampGeo = (() => { const cu = new THREE.CatmullRomCurve3([V3(0, 0, 0), V3(0, 6, 0), V3(-0.15, 8.4, 0), V3(-1.2, 9.6, 0), V3(-3.3, 9.85, 0)]); return new THREE.TubeGeometry(cu, 14, 0.085, 6); })();
const headGeo = new THREE.BoxGeometry(1.0, 0.12, 0.36).translate(-3.6, 9.82, 0), bulbGeo = new THREE.BoxGeometry(0.8, 0.05, 0.28).translate(-3.6, 9.74, 0), bulbMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(3, 2.1, 1.4), toneMapped: false });
const postGeo = new THREE.BoxGeometry(0.1, 0.85, 0.1).translate(0, 0.42, 0);
export const inst = (geo, mat, ms) => { const m = new THREE.InstancedMesh(geo, mat, ms.length); ms.forEach((x, i) => m.setMatrixAt(i, x)); m.userData.keep = true; return m; };

// a big trampoline with a neon rim and a soft column of light, so that it can be seen from the air
const trMat = new THREE.ShaderMaterial({ uniforms: { uT: timeU }, side: THREE.DoubleSide, vertexShader: 'varying vec2 vU; void main(){ vU=position.xz; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: 'uniform float uT; varying vec2 vU; void main(){ vec2 q=vU/vec2(5.4,9.); float d=length(q), w=abs(fract(d*3.-uT*.8)-.5); vec2 g=abs(fract(vU*1.4)-.5); float net=smoothstep(.40,.47,max(g.x,g.y)); vec3 c=mix(vec3(.03,.05,.10),vec3(.12,.20,.34),net); c+=vec3(.15,.95,1.)*smoothstep(.12,.0,w)*.9; gl_FragColor=vec4(c,1.);\n#include <colorspace_fragment>\n}' });
const trRim = new THREE.MeshBasicMaterial({ color: C(0xff3f9c).multiplyScalar(1.9), toneMapped: false }), trBeam = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, vertexShader: 'varying float vK; void main(){ vK=position.y/16.; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: 'varying float vK; void main(){ gl_FragColor=vec4(.25,.85,1.,pow(max(0.,1.-vK),2.)*.26); }' });
const trNet = new THREE.CircleGeometry(1, 36).rotateX(-Math.PI / 2).scale(5.4, 1, 9), trTor = new THREE.TorusGeometry(1, 0.045, 8, 48).rotateX(Math.PI / 2).scale(5.5, 5, 9.1), trCol = new THREE.CylinderGeometry(1, 1, 16, 32, 1, true).translate(0, 8, 0).scale(5.4, 1, 9), trLeg = new THREE.CylinderGeometry(0.12, 0.12, 0.9, 6);
function trampoline() { const g = new THREE.Group(), net = new THREE.Mesh(trNet, trMat); net.position.y = 0.9; const rim = new THREE.Mesh(trTor, trRim); rim.position.y = 0.95; const col = new THREE.Mesh(trCol, trBeam); col.position.y = 1; g.add(net, rim, col, inst(trLeg, metalMat, [0, 1, 2, 3, 4, 5].map(i => new THREE.Matrix4().makeTranslation(Math.cos(i * 1.047) * 5.3, 0.45, Math.sin(i * 1.047) * 8.9)))); g.userData.net = net; for (const c of g.children) c.userData.keep = true; return g; }

export function* cittaChunk(ci, grp, trees0) {
  // the motorway climbs over itself: every stretch builds only on the ground that is nearer to it than to any other stretch
  const mio = (s, u, w = 0, h = 1e3) => { if (GIRO) return true; if (nellaVasca(s, 16 + w / 2) && Math.abs(u) < TUBO.largo + 12 + w / 2) return false; const q = altrove(worldAt(s, u), s); return q.d > Math.abs(u) - 4 && (q.d > 30 + w / 2 || h < q.y - 7 && Math.abs(u) > 26); }, trees = (s, u, k) => { if (mio(s, u, 10)) trees0(s, u, k); }, incrocio = s => !GIRO && altrove(worldAt(s, 0), s).d < 30;
  const r = rng(ci * 5281 + 99), i0 = ci * 40, i1 = i0 + 40, S0 = ci * 160, B = new Boxes(), halos = [], sg = { p: [], uv: [], ix: [] };
  // deck, side walls, metal rails
  const wall = [[WALL - 0.1, -0.05], [WALL + 0.02, 0.32], [WALL + 0.2, 0.95], [WALL + 0.5, 0.95], [WALL + 0.62, -1.5], [WALL - 2.4, -2.3], [WALL - 5, -2.6], [0, -2.6]];
  const tratti = []; for (let i = i0, a = -1; i <= i1; i++) { const c = i < i1 && !chasmK(i * DS + DS / 2) && !chiuso(i * DS + DS / 2); if (c && a < 0) a = i; if (!c && a >= 0) { tratti.push([a, i]); a = -1; } } // where the viaduct is broken (droni.js) there is no wall either
  for (const [ia, ib] of tratti) for (const sd of [1, -1]) { const a = sweep(wall, ia, ib, sd, wallMat); a.receiveShadow = true; grp.add(a); for (const y of [1.28, 1.66]) grp.add(sweep([[WALL + 0.29, y], [WALL + 0.35, y + 0.09], [WALL + 0.41, y], [WALL + 0.35, y - 0.05], [WALL + 0.29, y]], ia, ib, sd, metalMat)); }
  const posts = [], lamps = []; for (let s = S0; s < S0 + 160; s += 4) if (!chasmK(s + 0.1) && !chiuso(s, 1)) for (const sd of [1, -1]) { const p = worldAt(s, sd * (WALL + 0.35)); posts.push(new THREE.Matrix4().compose(V3(p.x, roadY(s) + 0.9, p.z), new THREE.Quaternion(), V3(1, 1, 1))); }
  for (let s = S0; s < S0 + 160; s += LAMP) if (!incrocio(s) && !chasmK(s, 3) && !chiuso(s, 6)) for (const sd of [1, -1]) { pathAt(s, TP); const p = worldAt(s, sd * (WALL + 0.35)); lamps.push(new THREE.Matrix4().compose(V3(p.x, roadY(s) + 0.4, p.z), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, TP.h + (sd > 0 ? 0 : Math.PI), 0)), V3(1, 1, 1))); const q = worldAt(s, sd * 11.7); halos.push([V3(q.x, roadY(s) + 10.0, q.z), sd > 0 ? [1, 0.72, 0.52] : [1, 0.62, 0.58]]); }
  grp.add(inst(postGeo, metalMat, posts), inst(lampGeo, metalMat, lamps), inst(headGeo, metalMat, lamps), inst(bulbGeo, bulbMat, lamps));
  for (let s = S0 + 20; s < S0 + 160; s += 40) { if (!GIRO && altrove(worldAt(s, 0), s).d < 26 || chasmK(s, 4) || chiuso(s, 2)) continue; const y = roadY(s) - 2.5; for (const u of [-8, 8]) B.add(s, u, 0, 2, y, 2.6, 0.3, 3, 0.9); B.add(s, 0, y - 1.4, 22, 1.5, 2.8, 0.3, 3, 1.0); }
  yield;
  // streets
  { const U = [-190, -140, -105, -83, -73, -50, -30, -15, 0, 15, 30, 50, 73, 83, 105, 140, 190], p = [], uv = [], ix = [], n = U.length; for (let i = i0; i <= i1; i += 2) { const s = i * DS; for (const u of U) { const q = worldAt(s, u); p.push(q.x, 0, q.z); uv.push(s, u); } }
    const via = (a, b) => { if (GIRO) return false; const s = (i0 + a * 2 + 1) * DS, u = (U[b] + U[b + 1]) / 2; return altrove(worldAt(s, u), s).d < Math.abs(u) - 30; };
    for (let i = 0; i < 20; i++) for (let j = 0; j < n - 1; j++) { if (via(i, j)) continue; const a = i * n + j, b = a + 1, c = a + n, d = c + 1; ix.push(a, c, b, b, c, d); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); g.computeVertexNormals(); if (g.attributes.normal.getY(5) < 0) { for (let i = 0; i < ix.length; i += 3) { const t = ix[i]; ix[i] = ix[i + 1]; ix[i + 1] = t; } g.setIndex(ix); g.computeVertexNormals(); } const strada = new THREE.Mesh(g, streetMat); if (!GIRO) strada.position.y = -0.25 * (Math.floor(ci / 5) % 3); grp.add(strada); }
  const sign = (s, u, y, w, h, id, ry, ds = 0, du = 0) => { pathAt(s, TP); const p = worldAt(s, u), H = TP.h, c = V3(p.x + Math.sin(H) * ds + Math.cos(H) * du, y, p.z + Math.cos(H) * ds - Math.sin(H) * du), a = H + ry, rx = V3(Math.cos(a), 0, -Math.sin(a)), o = sg.p.length / 3, u0 = (id % 2) / 2, v1 = 1 - (id >> 1) / 8; for (const [i, j] of [[-1, 0], [1, 0], [1, 1], [-1, 1]]) { sg.p.push(c.x + rx.x * w / 2 * i, y + h * j, c.z + rx.z * w / 2 * i); sg.uv.push(u0 + (i + 1) / 4, v1 - (1 - j) / 8); } sg.ix.push(o, o + 1, o + 2, o, o + 2, o + 3); };
  const roofs = (s, u, y, w, d, big) => { const n = 1 + (r() * 3 | 0); for (let i = 0; i < n; i++) B.add(s, u, y, 1.4 + r() * 2.6, 1 + r() * 1.8, 1.4 + r() * 2.6, r(), 3, r(), (r() - 0.5) * d * 0.6, (r() - 0.5) * w * 0.6); if (big || r() < 0.3) { const h = big ? 9 + r() * 16 : 5, q = B.add(s, u, y, 0.28, h, 0.28, r(), 3, 0.2); if (big) halos.push([V3(q.x, y + h, q.z), [0.55, 0.05, 0.04]]); } };
  const solid = (s, u, w, h, d) => (grp.userData.blocks ||= []).push({ s0: s - d / 2, s1: s + d / 2, u0: Math.abs(u) - w / 2, sd: Math.sign(u), top: h });
  // two blocks for each side; the cross streets run under the highway in the middle of every 80 m
  for (const b0 of [S0 + 47, S0 + 127]) for (const sd of [1, -1]) { const b = b0 - 47 + 40 + 40; yield; // block centre: between two cross streets
    const mid = b, pad = padK(mid, 60) && sd > 0, park = !pad && r() < 0.16;
    // first row, close to the highway: brick and plaster houses, the tallest ones carry the neon signs
    if (park) { for (let i = 0; i < 9; i++) trees(mid + (r() - 0.5) * 60, sd * (32 + r() * 34), 0.9 + r() * 0.7); }
    else if (!pad && ((b0 - 47) / 80 + (sd > 0 ? 0 : 1)) % 2 === 0) { // a low roof with a trampoline: the flying car bounces back up from here
      const s = mid - 2, u = sd * 39, h = roadY(s) + 1 + r() * 9; if (!mio(s, u, 40)) continue; B.add(s, u, 0, 17, h, 46, r(), 1); solid(s, u, 17, h, 46); const q = worldAt(s, u); pathAt(s, TP); const T = trampoline(); T.position.set(q.x, h, q.z); T.rotation.y = TP.h; grp.add(T); (grp.userData.tramps ||= []).push({ s, u, y: h + 0.9, m: T }); for (const e of [-1, 1]) B.add(s, u, h, 2.2, 1.6, 2.2, r(), 3, r(), e * 17, e * 5); }
    else { let x = -33; while (x < 26) { const d = 13 + r() * 12, dd = Math.min(d, 33 - x); if (GIRO && r() > quota(mid + x) + 0.1) { x += dd; continue; } const tall = r() < 0.42, h = pad ? 7 + r() * 5 : tall ? 24 + r() * 26 : 8 + r() * 13, w = 13 + r() * 5, u = sd * (31 + w / 2), s = mid + x + dd / 2, k = r() < 0.55 ? 0 : 1; if (!mio(s, u, Math.max(w, dd), h)) { x += dd; continue; } B.add(s, u, 0, w, h, dd - 0.6, r(), k); solid(s, u, w, h, dd); roofs(s, u, h, w, dd, false);
        if (tall) { const id = (r() * 16) | 0; if (r() < 0.75) sign(s, u, Math.min(h - 4, 17 + r() * 6), Math.min(w - 1, 12), Math.min(w - 1, 12) / 4, id, Math.PI, -(dd - 0.6) / 2 - 0.2); else sign(s, sd * 30.6, Math.min(h - 5, 18 + r() * 5), Math.min(dd - 2, 14), 3.4, id, sd > 0 ? -Math.PI / 2 : Math.PI / 2, 0, -sd * 0.1); }
        else if (!pad && r() < 0.35) { const id = (r() * 16) | 0; sign(s, u, h + 1, 13, 3.3, id, Math.PI); for (const e of [-4, 4]) B.add(s, u, h, 0.2, 1.4, 0.2, 0, 3, 0.3, 0.2, e); }
        x += dd; }
      x = -33; while (x < 24) { const dd = Math.min(15 + r() * 14, 33 - x); if (GIRO && r() > quota(mid + x)) { x += dd; continue; } const h = pad ? 8 : 10 + r() * 26, w = 14 + r() * 4, u = sd * (52 + w / 2), s = mid + x + dd / 2; if (!mio(s, u, Math.max(w, dd), h)) { x += dd; continue; } B.add(s, u, 0, w, h, dd - 0.8, r(), r() < 0.5 ? 0 : 1); roofs(s, u, h, w, dd, false); x += dd; } }
    // towers, stepped towards the top
    for (let k = 0; k < 2; k++) { if (GIRO && r() > quota(mid)) continue; const s = mid - 17 + k * 34 + (r() - 0.5) * 6, w = 18 + r() * 7, d = 20 + r() * 9, h = 38 + Math.pow(r(), 1.6) * 95, u = sd * (88 + w / 2), sdv = r(), kd = h > 50 || r() < 0.6 ? 2 : 1; if (!mio(s, u, 30, h)) continue; if (h > 80 && r() < 0.6) { B.add(s, u, 0, w, h * 0.68, d, sdv, kd); B.add(s, u, h * 0.68, w * 0.72, h * 0.32, d * 0.72, sdv, kd); roofs(s, u, h, w * 0.6, d * 0.6, true); } else { B.add(s, u, 0, w, h, d, sdv, kd); roofs(s, u, h, w, d, h > 75); } }
    if (r() < 0.85 * (GIRO ? quota(mid) : 1)) { const s = mid + (r() - 0.5) * 30, w = 24 + r() * 10, h = 70 + r() * 110, u = sd * (126 + w / 2), sdv = r(); if (!mio(s, u, 40, h)) continue; B.add(s, u, 0, w, h * 0.8, w, sdv, 2); B.add(s, u, h * 0.8, w * 0.66, h * 0.2, w * 0.66, sdv, 2); roofs(s, u, h, w * 0.5, w * 0.5, true); } }
  yield;
  // a sign bridge over the road every now and then
  if (ci % 4 === 2 && !chiuso(S0 + 60, 90) && !chasmK(S0 + 60, 60) && !balzoDi(S0 + 60, 10)) { const s = S0 + 60, y = roadY(s); for (const u of [-WALL - 0.35, WALL + 0.35]) B.add(s, u, y + 0.8, 0.35, 9.2, 0.35, 0, 3, 0.9); for (const q of [8.8, 9.8]) B.add(s, 0, y + q, 31, 0.2, 0.25, 0, 3, 0.9); for (const u of [-6.6, 6.6]) boards.push([s, u, y + 6.9]); const bm = boardMesh(boards.splice(0)); grp.add(bm); }
  // the terrace of the nest, level with the road
  if (padK(S0 + 80, 160)) { const g = new THREE.BufferGeometry(), p = [], uv = [], ix = []; let n = 0; for (let i = i0; i <= i1; i++) { const s = i * DS; if (!padK(s)) continue; const y = roadY(s); for (const u of [WALL + 0.3, 27, 38, 48]) { const q = worldAt(s, u); p.push(q.x, y - 0.04, q.z); uv.push(s, 0.3); } const e = worldAt(s, 48); p.push(e.x, y - 2.4, e.z); uv.push(s, -1); n++; }
    for (let i = 0; i < n - 1; i++) for (let j = 0; j < 4; j++) { const a = i * 5 + j, b = a + 1, c = a + 5, d = c + 1; ix.push(a, c, b, b, c, d); } if (n > 1) { g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); g.computeVertexNormals(); if (g.attributes.normal.getY(0) < 0) { for (let i = 0; i < ix.length; i += 3) { const t = ix[i]; ix[i] = ix[i + 1]; ix[i + 1] = t; } g.setIndex(ix); g.computeVertexNormals(); } const m = new THREE.Mesh(g, wallMat); m.receiveShadow = true; grp.add(m); } }
  grp.add(B.mesh(), points(halos, haloMat));
  if (sg.p.length) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(sg.p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(sg.uv, 2)); g.setIndex(sg.ix); grp.add(new THREE.Mesh(g, signMat)); }
}
const boards = [], boardTex = tex(512, 256, (g, w, h) => { g.fillStyle = '#0d5a3a'; g.fillRect(0, 0, w, h); g.strokeStyle = '#f2f4ee'; g.lineWidth = 7; g.beginPath(); g.roundRect(12, 12, w - 24, h - 24, 22); g.stroke(); g.fillStyle = '#f2f4ee'; g.font = '700 104px "Trebuchet MS", Arial, sans-serif'; g.textBaseline = 'middle'; g.fillText('NIDO', 48, h / 2 + 4); g.beginPath(); const x = 410, y = 128; g.moveTo(x, y - 74); g.lineTo(x + 48, y - 14); g.lineTo(x + 17, y - 14); g.lineTo(x + 17, y + 70); g.lineTo(x - 17, y + 70); g.lineTo(x - 17, y - 14); g.lineTo(x - 48, y - 14); g.fill(); });
const boardMat = new THREE.MeshStandardMaterial({ map: boardTex, emissive: 0xffffff, emissiveMap: boardTex, emissiveIntensity: 0.55, roughness: 0.5, side: THREE.FrontSide });
function boardMesh(L) { const grp = new THREE.Group(); for (const [s, u, y] of L) { const m = new THREE.Mesh(new THREE.PlaneGeometry(6.4, 3.2), boardMat), p = worldAt(s, u); pathAt(s, TP); m.position.set(p.x - Math.sin(TP.h) * 0.3, y + 1.6, p.z - Math.cos(TP.h) * 0.3); m.rotation.y = TP.h + Math.PI; grp.add(m); } return grp; }

// ---------- the desert ----------
const strata = [0xa8502c, 0xc06a3c, 0x8f3f26, 0xd08a58, 0xb35a34, 0xdba070].map(C);
const buttes = [1, 2, 3].map(k => { const g = new THREE.CylinderGeometry(0.8, 1, 1, 40, 26), p = g.attributes.position, col = [], c = new THREE.Color(); for (let i = 0; i < p.count; i++) { let x = p.getX(i), y = p.getY(i) + 0.5, z = p.getZ(i); const a = Math.atan2(z, x), R = Math.hypot(x, z); let q = 1 + 0.2 * vnoise(Math.cos(a) * 2 + k * 9, Math.sin(a) * 2) + 0.09 * vnoise(Math.cos(a) * 9 + k, Math.sin(a) * 9) + 0.03 * Math.sin(y * 60 + k); q *= y < 0.42 ? 1.45 - y * 1.05 : 1.0 - (y > 0.72 ? 0.1 : 0); if (R > 0.05 && y < 0.999) { x *= q; z *= q; } else { x *= q * 0.98; z *= q * 0.98; y += 0.012 * vnoise(x * 8, z * 8); } p.setXYZ(i, x, y, z); const b = (y + 0.02 * vnoise(a * 3, k)) * 13, n = Math.floor(b); c.copy(strata[((n * 5 + k) % 6 + 6) % 6]).lerp(strata[(((n + 1) * 5 + k) % 6 + 6) % 6], sstep(0.6, 1, b - n)); if (y < 0.4) c.lerp(C(0xb8683e), 0.55); c.multiplyScalar(0.85 + 0.2 * vnoise(x * 14, y * 30)); col.push(c.r, c.g, c.b); }
  g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals(); return g; });
export const merge = L => { const p = [], n = [], c = []; for (const [g0, m, col] of L) { const g = (g0.index ? g0.toNonIndexed() : g0.clone()).applyMatrix4(m); p.push(...g.attributes.position.array); n.push(...g.attributes.normal.array); const k = C(col); for (let i = 0; i < g.attributes.position.count; i++) c.push(k.r, k.g, k.b); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); return g; };
export const M4 = (x, y, z, rx = 0, ry = 0, rz = 0, sx = 1, sy = 1, sz = 1) => new THREE.Matrix4().compose(V3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), V3(sx, sy, sz));
const ribbed = (R, L, n = 5) => { const g = new THREE.CapsuleGeometry(R, L, n > 5 ? 3 : 2, n * 2), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const a = Math.atan2(p.getZ(i), p.getX(i)), k = 1 + 0.09 * Math.cos(a * n); p.setX(i, p.getX(i) * k); p.setZ(i, p.getZ(i) * k); } g.computeVertexNormals(); return g; };
export const cacti = [0, 1, 2].map(k => { const G = 0x4f6f3a, L = [[ribbed(0.36, 4.6, 7), M4(0, 2.3, 0), G]]; if (k !== 2) { L.push([ribbed(0.24, 0.7), M4(0.65, 2.3, 0, 0, 0, Math.PI / 2), G], [ribbed(0.24, 1.6), M4(1.1, 3.2, 0), G]); } if (k !== 1) L.push([ribbed(0.22, 0.6), M4(-0.6, 3.0, 0, 0, 0, Math.PI / 2), G], [ribbed(0.22, 1.1), M4(-0.98, 3.6, 0), G]); return merge(L); });
export const stone = [1, 2].map(k => { const g = new THREE.IcosahedronGeometry(1, 2), p = g.attributes.position, c = []; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), q = 1 + 0.35 * vnoise(x * 1.7 + k * 5, y * 1.7 + z * 1.3); p.setXYZ(i, x * q, y * q * 0.7, z * q); const w = C(0xb5663f).multiplyScalar(0.8 + 0.25 * vnoise(y * 7, k)); c.push(w.r, w.g, w.b); } g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.computeVertexNormals(); return g; });
const poleGeo = merge([[new THREE.CylinderGeometry(0.13, 0.17, 9, 7), M4(0, 4.5, 0), 0x5a4030], [new THREE.BoxGeometry(2.6, 0.16, 0.16), M4(0, 8.2, 0), 0x5a4030], ...[-1.1, 0, 1.1].map(x => [new THREE.CylinderGeometry(0.06, 0.06, 0.24, 6), M4(x, 8.4, 0), 0xcfd8d8])]);
const wireMat = new THREE.LineBasicMaterial({ color: 0x2a2020, transparent: true, opacity: 0.55 });
// is p at least d metres from the road, all along the course?
export const farFrom = (p, s, d) => { if (forma()) { ensure(1180); const n = Math.min(PX.length, 1180), d2 = d * d; for (let i = 0; i < n; i += 5) { const x = p.x - PX[i], z = p.z - PZ[i]; if (x * x + z * z < d2) return false; } return true; } for (let q = s - 700; q < s + 700; q += 20) { if (q < 0) continue; pathAt(q, TP); if (Math.hypot(p.x - TP.x, p.z - TP.z) < d) return false; } return true; };
// where the course passes by again: distance of p from any other stretch of it, and how high that stretch is
export const altrove = (p, s) => { let m = 1e12, k = 0; ensure(1180); const n = Math.min(PX.length, 1180); for (let i = 0; i < n; i += 3) { if (Math.abs(i * DS - s) < 230) continue; const x = p.x - PX[i], z = p.z - PZ[i], d = x * x + z * z; if (d < m) { m = d; k = i; } } return { d: Math.sqrt(m), y: roadY(k * DS), s: k * DS }; };
function flush(grp, by, noCast) { for (const [k, { geo, m }] of Object.entries(by)) { const q = inst(geo, k === 'post' ? railMat : plainMat, m); q.castShadow = !noCast(k); q.receiveShadow = true; grp.add(q); } }
export function guard(grp, i0, i1, S0, add) { for (const sd of [1, -1]) { const m = sweep([[WALL + 0.12, 0.42], [WALL + 0.02, 0.5], [WALL + 0.12, 0.58], [WALL + 0.02, 0.68], [WALL + 0.12, 0.76]], i0, i1, sd, railMat); m.castShadow = m.receiveShadow = true; grp.add(m); } for (let s = S0; s < S0 + 160; s += 4) for (const sd of [1, -1]) { const p = worldAt(s, sd * (WALL + 0.2)); add('post', postGeo, M4(p.x, roadY(s) - 0.15, p.z)); } }
const ringhiera = s => GIRO || !(s < 300 || s > 1716 && s < 1996 || s > 3196 && s < 3304 || s > 3752);
const blocco = (() => { const g = new THREE.BoxGeometry(0.72, 0.95, 2.3, 2, 2, 4), p = g.attributes.position, c = []; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), t = 1 - 0.16 * sstep(0.2, 0.5, Math.abs(y)) - 0.10 * sstep(0.7, 1.2, Math.abs(z)), n = 0.07 * vnoise(x * 4 + z * 2.3, y * 4 + z); p.setXYZ(i, x * t + n, y + 0.45 + n * 0.6, z * (1 - 0.04 * sstep(0.2, 0.5, Math.abs(y)))); const k = strata[(Math.floor((y + 0.5) * 3.2) + 3) % 6]; c.push(k.r * 0.95 + 0.06, k.g * 0.95 + 0.05, k.b * 0.95 + 0.04); } g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.computeVertexNormals(); return g; })();
export function* desertoChunk(ci, grp, dry) {
  const r = rng(ci * 3571 + 5), i0 = ci * 40, i1 = i0 + 40, S0 = ci * 160, by = {}, add = (key, geo, m) => { (by[key] ||= { geo, m: [] }).m.push(m); };
  // a steel guard rail on both sides where the road climbs, rough blocks of sandstone where it is level; nothing where the sand is alive (sabbia.js)
  const R = []; for (let i = i0; i < i1; i++) if (ringhiera(i * DS + DS / 2)) { const l = R[R.length - 1]; if (l && l[1] === i) l[1] = i + 1; else R.push([i, i + 1]); }
  for (const sd of [1, -1]) for (const [a, b] of R) { const m = sweep([[WALL + 0.12, 0.42], [WALL + 0.02, 0.5], [WALL + 0.12, 0.58], [WALL + 0.02, 0.68], [WALL + 0.12, 0.76]], a, b, sd, railMat); m.castShadow = true; m.receiveShadow = true; grp.add(m); }
  for (let s = S0; s < S0 + 160; s += 8) for (const sd of [1, -1]) { const p = worldAt(s, sd * (WALL + 0.2)); if (ringhiera(s)) add('post', postGeo, M4(p.x, roadY(s) - 0.15, p.z)); else if (!pienoSabbia(s, 16) && !pienoSabbia(s + 2, 16)) { const q = worldAt(s + r() * 1.5, sd * (WALL + 0.75)); pathAt(s, TP); add('blo', blocco, M4(q.x, roadY(s) - 0.2, q.z, (r() - 0.5) * 0.1, TP.h + (r() - 0.5) * 0.24 + (sd > 0 ? Math.PI : 0), (r() - 0.5) * 0.08, 0.9 + r() * 0.3, 0.85 + r() * 0.4, 0.9 + r() * 0.5)); } }
  yield;
  const put = (key, geo, s, u, sc, sy = sc, dy = 0) => { if (GIRO && r() > quota(s)) return; const p = worldAt(s, u); add(key, geo, M4(p.x, heightAt(s, u) + dy, p.z, 0, r() * 6.28, 0, sc, sy, sc)); }, clear = (s, u) => !(u > 0 && u < 48 && padK(s, 30)) && !pienoSabbia(s, u);
  const N = LOW ? 0.5 : isMobile ? 0.75 : 1;
  for (let i = 0; i < 16 * N; i++) { const s = S0 + r() * 160, u = (r() < 0.5 ? -1 : 1) * (19 + r() * 70); if (clear(s, u)) { const k = (r() * 3) | 0, sc = 0.7 + r() * 0.75; put('cac' + k, cacti[k], s, u, sc, sc, -0.2); } }
  for (let i = 0; i < 26 * N; i++) { const s = S0 + r() * 160, u = (r() < 0.5 ? -1 : 1) * (17.5 + Math.pow(r(), 1.4) * 80), k = (r() * 2) | 0; if (clear(s, u)) put('st' + k, stone[k], s, u, 0.35 + Math.pow(r(), 3) * 3.4); }
  for (let i = 0; i < 70 * N; i++) { const s = S0 + r() * 160, u = (r() < 0.5 ? -1 : 1) * (16.5 + r() * 40); if (clear(s, u) && (!GIRO || r() < quota(s))) dry(s, u, 0.9 + r() * 1.3); }
  yield;
  for (let i = 0; i < 3; i++) { const sd = r() < 0.5 ? 1 : -1, s = S0 + r() * 160, u = sd * (190 + r() * 420), R = 34 + r() * 70, p = worldAt(s, u); if (!farFrom(p, s, R * 1.7 + 40)) continue; add('but' + i, buttes[i], M4(p.x, 2, p.z, 0, r() * 6.28, 0, R, 45 + r() * 95, R * (0.7 + r() * 0.6))); }
  // telegraph line
  const w = []; for (let s = S0; s < S0 + 160; s += 40) { const u = -24; if (pienoSabbia(s, u)) continue; const tip = q => { pathAt(q, TP); const p = worldAt(q, u), h = TP.h; return [-1.1, 0, 1.1].map(x => V3(p.x + Math.cos(h) * x, heightAt(q, u) + 8.4, p.z - Math.sin(h) * x)); }; pathAt(s, TP); const p = worldAt(s, u); add('pole', poleGeo, M4(p.x, heightAt(s, u) - 0.1, p.z, 0, TP.h, 0)); if (pienoSabbia(s + 40, u) || pienoSabbia(s + 20, u)) continue; const A = tip(s), Z = tip(s + 40); for (let k = 0; k < 3; k++) for (let j = 0; j < 8; j++) for (const t of [j / 8, (j + 1) / 8]) { const q = A[k].clone().lerp(Z[k], t); q.y -= 4 * t * (1 - t) * 1.1; w.push(q.x, q.y, q.z); } }
  const lg = new THREE.BufferGeometry(); lg.setAttribute('position', new THREE.Float32BufferAttribute(w, 3)); grp.add(new THREE.LineSegments(lg, wireMat));
  for (const [k, { geo, m }] of Object.entries(by)) { const q = inst(geo, k === 'post' ? railMat : plainMat, m); q.castShadow = !k.startsWith('but') && k !== 'post'; q.receiveShadow = true; grp.add(q); }
}
const railMat = new THREE.MeshStandardMaterial({ color: 0xb4b2b0, metalness: 0.75, roughness: 0.42, side: THREE.DoubleSide });

// ---------- the snow ----------
const peak = [1, 2, 3].map(k => { const N = 64, M = 34, p = [], c = [], ix = [], rk = C(0x5a6276), sn = C(0xf2f6ff), q = new THREE.Color(); for (let j = 0; j <= M; j++) for (let i = 0; i <= N; i++) { const a = i / N * Math.PI * 2, t = j / M, ca = Math.cos(a), sa = Math.sin(a), rg = 1 - Math.abs(vnoise(ca * 2.2 + k * 7, sa * 2.2 + k)), r1 = 1 - t, y = Math.pow(1 - r1, 1.35) * (0.78 + 0.22 * rg) + (j < M ? 0.07 * vnoise(ca * 6 * r1 + k * 3, sa * 6 * r1) * (1 - t * 0.5) + 0.035 * vnoise(ca * 17 * r1, sa * 17 * r1 + k) : 0.0); p.push(ca * r1 * (0.8 + 0.3 * rg), y, sa * r1 * (0.8 + 0.3 * rg)); const w = sstep(-0.15, 0.25, vnoise(ca * 9 + k, t * 9) + (t - 0.35) * 0.9); q.copy(rk).multiplyScalar(0.8 + 0.3 * vnoise(ca * 20, t * 20)).lerp(sn, w); c.push(q.r, q.g, q.b); }
  for (let j = 0; j < M; j++) for (let i = 0; i < N; i++) { const a = j * (N + 1) + i, b = a + 1, d = a + N + 1, e = d + 1; ix.push(a, d, b, b, d, e); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.setIndex(ix); g.computeVertexNormals(); return g; });
export const snowStone = stone.map(g => { const q = g.clone(), n = q.attributes.normal, c = q.attributes.color.clone(); for (let i = 0; i < c.count; i++) { const w = sstep(0.2, 0.6, n.getY(i)); c.setXYZ(i, lerp(0.22, 0.9, w), lerp(0.24, 0.94, w), lerp(0.3, 1, w)); } q.setAttribute('color', c); return q; });
// ---------- the volcano ----------
export const basalt = [1, 2].map(k => { const L = [], r = rng(k * 77); for (let i = 0; i < 11; i++) { const a = r() * 6.28, d = Math.sqrt(r()) * 1.5, h = 1 + r() * 3.4 * (1.2 - d / 2); L.push([new THREE.CylinderGeometry(0.42, 0.45, h, 6), M4(Math.cos(a) * d, h / 2 - 0.3, Math.sin(a) * d, (r() - 0.5) * 0.16, r(), (r() - 0.5) * 0.16), [0x2e2a2e, 0x3a3436, 0x252227][i % 3]]); } return merge(L); });
export const ashStone = stone.map(g => { const q = g.clone(), c = q.attributes.color.clone(); for (let i = 0; i < c.count; i++) c.setXYZ(i, c.getX(i) * 0.12 + 0.01, c.getY(i) * 0.14 + 0.01, c.getZ(i) * 0.2 + 0.012); q.setAttribute('color', c); return q; });
export const deadTree = merge([[new THREE.CylinderGeometry(0.08, 0.24, 4.4, 6), M4(0, 2.2, 0, 0.05, 0, 0.04), 0x1e1819], ...[[0.6, 3.0, 0.7], [-0.7, 3.4, -0.8], [0.3, 4.3, 0.35], [-0.35, 2.4, -0.95]].map(([x, y, z], i) => [new THREE.CylinderGeometry(0.03, 0.09, 1.9, 5), M4(x, y, i % 2 ? 0.3 : -0.3, i % 2 ? 0.4 : -0.4, 0, -z), 0x1e1819])]);
// snow or embers in the air, all moved by the graphics card
const airU = { uT: timeU, uC: { value: V3() }, uMode: { value: 0 }, uPx: { value: 1 }, uQ: { value: 1 } };
export const air = (() => { const n = LOW ? 90 : isMobile ? 130 : 380, p = [], r = rng(5); for (let i = 0; i < n * 3; i++) p.push(r()); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); const m = new THREE.Points(g, new THREE.ShaderMaterial({ uniforms: airU, transparent: true, depthWrite: false,
  vertexShader: 'uniform float uT,uMode,uPx; uniform vec3 uC; varying float vA; void main(){ vec3 B=vec3(46.,24.,46.); vec3 q=position*B; float up=uMode>.5?1.6:-3.1; q.y+=uT*up*(.6+.8*position.x); q.x+=sin(uT*.9+position.z*40.)*1.3; q.z+=cos(uT*.7+position.x*40.)*1.1; q=mod(q-uC,B)-B*.5+uC; vec4 mv=viewMatrix*vec4(q,1.); gl_Position=projectionMatrix*mv; float d=-mv.z; gl_PointSize=uPx*(uMode>.5?.08:.13)*(.6+.8*position.y)/max(d,.6); vA=smoothstep(23.,14.,d)*smoothstep(1.2,3.,d)*(uMode>.5?.5+.5*sin(uT*7.+position.x*90.):.9); }',
  fragmentShader: 'uniform float uMode,uQ; varying float vA; void main(){ float d=length(gl_PointCoord-.5); float a=smoothstep(.5,.1,d)*vA*uQ; gl_FragColor=uMode>.5?vec4(1.,.45,.12,a):vec4(1.,1.,1.,a*.85);\n#include <colorspace_fragment>\n}' })); m.frustumCulled = false; m.visible = false; m.renderOrder = 6; return m; })();
export function airTick(cam, h) { if (air.visible) { airU.uC.value.copy(cam); airU.uPx.value = h; } }

// ---------- horizons: a skyline and a line of mesas that ride along with the camera ----------
const skylineTex = tex(2048, 512, (g, w, h) => { const r = rng(8); g.clearRect(0, 0, w, h); for (let L = 0; L < 3; L++) { const base = ['#3a2c52', '#2a2040', '#1b1630'][L]; for (let x = -20; x < w; ) { const bw = 14 + r() * 34, bh = h * (0.16 + Math.pow(r(), 2.2) * (0.72 - L * 0.16)), X = x, step = r() < 0.4; for (const o of [-w, 0, w]) { g.fillStyle = base; g.fillRect(X + o, h - bh, bw, bh); if (step) g.fillRect(X + o + bw * 0.25, h - bh - 16, bw * 0.5, 18); if (bh > h * 0.45) { g.fillRect(X + o + bw / 2 - 1, h - bh - 44, 2, 44); g.fillStyle = '#ff4030'; g.fillRect(X + o + bw / 2 - 1.5, h - bh - 46, 3, 3); g.fillStyle = r() < 0.5 ? '#ffc88a' : '#9ac4ff'; g.globalAlpha = 0.8; g.fillRect(X + o + 1, h - bh + 2, bw - 2, 3); g.globalAlpha = 1; } }
      for (let yy = h - bh + 9; yy < h; yy += 6) for (let xx = X + 3; xx < X + bw - 3; xx += 4.5) if (r() < 0.3) { g.fillStyle = r() < 0.75 ? `rgba(255,${190 + r() * 40 | 0},${110 + r() * 60 | 0},${0.35 + r() * 0.6})` : `rgba(160,200,255,${0.3 + r() * 0.5})`; g.fillRect(xx, yy, 2, 2.6); } x += bw * (0.75 + r() * 0.5); } }
  const gr = g.createLinearGradient(0, h * 0.55, 0, h); gr.addColorStop(0, 'rgba(120,80,130,0)'); gr.addColorStop(1, 'rgba(120,78,122,.75)'); g.globalCompositeOperation = 'source-atop'; g.fillStyle = gr; g.fillRect(0, 0, w, h); });
skylineTex.wrapS = THREE.RepeatWrapping; skylineTex.repeat.set(3, 1);
const skylineMat = new THREE.MeshBasicMaterial({ map: skylineTex, transparent: true, side: THREE.BackSide, fog: false, depthWrite: false, toneMapped: false });
export const horizon = new THREE.Group();
const skyline = new THREE.Mesh(new THREE.CylinderGeometry(1100, 1100, 330, 64, 1, true).translate(0, 150, 0), skylineMat); skyline.renderOrder = -2;
// the Jazz course has the roofs of Paris instead, all around: a photograph at 360 degrees made in Blender (art/blender/panorama_jazz.py; palazzi.js
// loads it). Far things let the sky through, at night the windows light up and the iron tower sparkles. 19 degrees high, the horizon at 1.
const niente = new THREE.DataTexture(new Uint8Array(4), 1, 1); niente.needsUpdate = true; export const tettiU = { g: { value: niente }, n: { value: niente } }; const tettiM = new THREE.MeshBasicMaterial({ transparent: true, side: THREE.BackSide, fog: false, depthWrite: false, toneMapped: false });
tettiM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uTg: tettiU.g, uTn: tettiU.n, uN: nightU, uT: timeU }); sh.vertexShader = 'varying vec2 vP;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vP=uv;');
  sh.fragmentShader = 'uniform sampler2D uTg,uTn; uniform float uN,uT; varying vec2 vP;\n' + sh.fragmentShader.replace('#include <color_fragment>', `
    vec4 q=texture2D(uTg,vP); vec3 l=texture2D(uTn,vP).rgb; vec2 k=floor(vP*vec2(3000.,150.)); float b=fract(sin(dot(k,vec2(12.9898,78.233))+floor(uT*6.)*3.17)*43758.5453), tor=smoothstep(.015,.010,abs(fract(vP.x)-.5222));
    diffuseColor.rgb=q.rgb*mix(vec3(1.,.93,.90),vec3(.17,.155,.27),uN)+l*uN*(1.15+2.4*tor*step(.93,b)); diffuseColor.a*=q.a;`); };
const tetti = (() => { const g = new THREE.CylinderGeometry(1100, 1100, 1, 96, 8, true), p = g.attributes.position, u = g.attributes.uv, D = Math.PI / 180; for (let i = 0; i < p.count; i++) { const e = (-1 + 19 * (p.getY(i) + 0.5)) * D; u.setXY(i, 0.5 - u.getX(i), p.getY(i) + 0.5); p.setY(i, Math.tan(e) * 1100); } return new THREE.Mesh(g, tettiM); })(); tetti.renderOrder = -2; tetti.frustumCulled = false; tetti.visible = false;
const mesaRing = (R, h0, h1, col, seed) => { const N = 420, p = [], ix = []; for (let i = 0; i <= N; i++) { const a = i / N * Math.PI * 2, x = Math.cos(a), z = Math.sin(a), n = fbm(x * 3 + seed, z * 3 + seed), h = h0 + (h1 - h0) * (sstep(0.02, 0.09, n) * 0.62 + sstep(0.16, 0.2, n) * 0.38) + 7 * vnoise(x * 30, z * 30); p.push(x * R, -30, z * R, x * R, h, z * R); if (i < N) { const k = i * 2; ix.push(k, k + 2, k + 1, k + 1, k + 2, k + 3); } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: col, side: THREE.DoubleSide })); m.frustumCulled = false; m.renderOrder = -2; return m; };
const mesas = new THREE.Group(); mesas.add(mesaRing(900, 14, 120, 0xa5553a, 4), mesaRing(1500, 30, 230, 0xb0705c, 11)); 
const ridge = (R, h0, h1, lo, hi, seed) => { const N = 700, p = [], c = [], ix = [], A = C(lo), B = C(hi); for (let i = 0; i <= N; i++) { const a = i / N * Math.PI * 2, x = Math.cos(a), z = Math.sin(a), n = 1 - Math.abs(vnoise(x * 5 + seed, z * 5 + seed)), h = h0 + (h1 - h0) * Math.pow(n, 1.6) * (0.65 + 0.5 * vnoise(x * 2 + seed, z * 2)) + 14 * vnoise(x * 34, z * 34) + 6 * vnoise(x * 90, z * 90), sn = h * (0.55 + 0.12 * vnoise(x * 60, z * 60)); p.push(x * R, -30, z * R, x * R, sn, z * R, x * R, h, z * R); c.push(A.r, A.g, A.b, A.r, A.g, A.b, B.r, B.g, B.b); if (i < N) { const k = i * 3; ix.push(k, k + 3, k + 1, k + 1, k + 3, k + 4, k + 1, k + 4, k + 2, k + 2, k + 4, k + 5); } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.setIndex(ix); const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.DoubleSide })); m.frustumCulled = false; m.renderOrder = -2; return m; };
const alps = new THREE.Group(); alps.add(ridge(950, 30, 230, 0x7d8bb0, 0xf4f7ff, 3), ridge(1500, 80, 420, 0x93a0c4, 0xffffff, 9));
horizon.add(skyline, tetti, mesas, alps);
for (const m of mesas.children) m.material.transparent = true;
// b and w: the landscape that is coming in and how far it has come
export function horizonFor(t, b = t, w = 0) { const q = x => (t === x ? 1 - w : 0) + (b === x ? w : 0), c = q('citta'), jz = q('jazz'), d = q('deserto'), nv = q('neve'), vu = q('vulcano'); skyline.visible = c > 0.01; skylineMat.opacity = c; tetti.visible = jz > 0.01; tettiM.opacity = jz; mesas.visible = d > 0.01; for (const m of mesas.children) m.material.opacity = d; alps.visible = false;
  air.visible = nv > 0.05 || vu > 0.05; airU.uMode.value = vu > nv ? 1 : 0; airU.uQ.value = Math.max(nv, vu); }
// k: 0 = full night, 1 = dawn
export function nightLevel(n, dawn) { nightU.value = n; haloMat.opacity = n; haloMat.visible = n > 0.03; signMat.color.setScalar(0.35 + 0.9 * n); bulbMat.color.setRGB(0.6 + 2.4 * n, 0.55 + 1.55 * n, 0.5 + 0.9 * n); skylineMat.color.setRGB(lerp(0.95, 1.15, dawn), lerp(0.95, 0.9, dawn), lerp(1, 0.95, dawn)); }
