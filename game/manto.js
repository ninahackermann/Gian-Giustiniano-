// What the roads are made of. Near the kart one sees true things: stones pressed in bitumen, the heads of basalt columns, slabs of coral stone with grass in the joints, cobbles laid in
// fans (art/blender/manto.py). They repeat every few metres and are at their true size, so from afar they become one calm tone by themselves. The painted lines are not a picture:
// they are drawn by the surface, sharp at every distance, and worn where the stones stick out. Along the sides gravel, sand or ash come in stone by stone.
import * as THREE from 'three';
import { isMobile, GFX, renderer, RUMORE, ROAD_HW } from './core.js'; import { allaScheda } from './mattoni.js'; import { anticipa } from './rete.js';
export const RWS = 14.9, lavaR = { value: new THREE.Vector2(800, 1250) }, caldoT = { value: 0 }, autoU = { value: new THREE.Vector3() }; // half the width of the road; where the lava comes near; the time; where the player's kart is
const POCO = GFX === 'risparmio', f = x => x.toFixed(4), ANISO = Math.min(POCO ? 3 : isMobile && GFX !== 'hd' ? 6 : 16, renderer.capabilities.getMaxAnisotropy()), tinta = (a, b, c, srgb) => { const t = new THREE.DataTexture(new Uint8Array([a, b, c, 255]), 1, 1); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.needsUpdate = true; return t; }, GRIGIO = tinta(138, 136, 134, true), PIANO = tinta(128, 128, 0), MEZZO = tinta(128, 128, 128);
// ---------- the plates ----------
const LATO = { asfalto: 16 / 9, basalto: 4, lastre: 16 / 3, selciato: 3.2, ghiaia: 16 / 7, sabbia: 3.2, neve: 3.2 }, MEDIA = { asfalto: 0.26, basalto: 0.20, lastre: 0.52, selciato: 0.30 }, ORLI = new Set(['ghiaia', 'sabbia', 'neve', 'segni']), P = {}, chieste = {}; // metres; each goes a whole number of times into 16 m
const piastra = n => P[n] ||= { c: { value: GRIGIO }, r: { value: ORLI.has(n) ? MEZZO : PIANO } };
const stoffa = (b, srgb) => { const t = new THREE.Texture(b); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = ANISO; if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.needsUpdate = true; allaScheda(t); return t; };
const chiedi = n => chieste[n] ||= fetch(new URL('./foto/manto_' + n + '.webp', import.meta.url).href).then(r => { if (!r.ok) throw new Error(n + ' ' + r.status); return r.blob(); }).then(async b => { const o = { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }, u = piastra(n); if (ORLI.has(n)) { u.r.value = stoffa(await createImageBitmap(b, o)); return; } const i = await createImageBitmap(b, o), h = i.height; i.close(); u.r.value = stoffa(await createImageBitmap(b, h, 0, h, h, o)); u.c.value = stoffa(await createImageBitmap(b, 0, 0, h, h, o), true); }).catch(e => { chieste[n] = null; throw e; });
// ---------- each course its own road ----------
// (POCO: the lighter version reads one picture for each point, either the road or what lies along its sides, and no relief)
// p the plate, o what lies along the sides, veli where else it lies (GLSL), c the tint, b the tint of the sides, riva where the sides begin, onda how far they wander, vernice the paint, dentro what else happens to the stone (GLSL), luce what shines (GLSL)
const TOPPE = `{ vec2 g=vec2(vSU.x*.0625+n1*.12,(vSU.y+14.9)*.2); vec2 k=floor(g), z=g-k; float h=fract(sin(dot(k,vec2(12.9,78.2)))*437.5); vec2 m=vec2(.10+.22*h,.10), w=vec2(.30+.4*fract(h*7.),.5+.4*fract(h*13.)), d=min(z-m,m+w-z); d*=vec2(16.,5.); float b=min(d.x,d.y)+(n3-.5)*.10, i=smoothstep(-.02,.03,b)*step(.76,h); col*=mix(vec3(1.),vec3(.84,.85,.88),i); col*=1.-.26*step(.76,h)*smoothstep(.06,.02,abs(b)); }`;
const CREPE = `{ float z=abs(vn(vSU*vec2(.31,.23)+n3*.16+5.)-.5), w=.0035+fwidth(z)*.6; col*=1.-.34*smoothstep(w*2.,w*.4,z)*smoothstep(.42,.62,n2)*min(1.,.007/w); }`;
// what is painted on the asphalt of the town, and its iron (art/blender/segni.py): every 40 m, under the lamps, either an arrow for each lane, or their numbers, or the cockatiel, or nothing; covers and drains between one lamp and the
// next; crossings where the green lights hang (semafori.js). The sheet is read once, and only inside the few rectangles where there is something
const SEGNI = `float zg=0., fer=0.; { float c=floor(vSU.x*.025+.5), x=vSU.x-c*40., h=fract(sin(c*12.9898+4.1)*43758.5), L=floor((vSU.y+10.5)/7.), p=0.; vec2 d=vec2(vSU.y-L*7.+7.,x), m=vec2(0.), o=vec2(0.);
  if(vSU.x>4233.88&&vSU.x<4238.12&&e<3.){ d=vec2(vSU.y,vSU.x-4236.); m=vec2(3.,2.12); o=vec2(0.,600.); p=100.; }
  else if(c==106.&&!(e>13.4)) p=0.; else if(abs(x)<3.&&e<10.4){ p=100.; if(h<.34){ m=vec2(1.,3.); o=vec2(400.-L*200.,0.); } else if(h<.46){ m=vec2(.7,2.); o=vec2(880.-L*140.,0.); } else if(h<.62&&L==1.){ m=vec2(1.3,2.); o=vec2(600.,400.); } }
  else if(e>13.4){ d=vec2(vSU.y-sign(vSU.y)*13.95,x-sign(x)*10.); m=vec2(.4,.846); o=vec2(860.,564.); p=130.; }
  else if(fract(h*7.13)<.65){ d=vec2(vSU.y-(floor(3.*fract(h*17.3))-1.)*7.-(fract(h*53.1)<.5?1.7:-1.7),x-10.-5.*fract(h*31.7)); m=vec2(.7); o=vec2(860.,400.); p=117.1; }
  if(p>0.&&abs(d.x)<m.x&&abs(d.y)<m.y){ vec2 gx=dFdx(vP)*vec2(1.,-1.)*p/1024., gy=dFdy(vP)*vec2(1.,-1.)*p/1024.; vec3 z=textureGrad(tZ,(o+(m-d)*p)/1024.,gx,gy).rgb; zg=z.r; fer=z.g; col=mix(col*min(z.b*2.,1.),vec3(.105,.108,.118)*z.b*2.2,fer); ruv=mix(ruv,.46,fer); pen*=1.-.8*fer; }
  if(vSU.x>3703.&&vSU.x<3790.&&e<14.2){ float t=mod(vSU.x-3703.,37.); zg=max(riga(t-1.6,.22,as),riga(t-6.4,2.,as)*riga(mod(vSU.y+.6,1.2)-.6,.31,ax)); } }`;
const MANTI = {
  faro: { p: 'asfalto', o: 'ghiaia', c: [1.62, 1.52, 1.36], b: 0x8f8a7e, riva: 12.7, onda: 3.4, dentro: TOPPE + CREPE },
  vulcano: { p: 'basalto', o: 'ghiaia', c: [.66, .61, .58], b: 0xb79a74, riva: 12.6, onda: 4.6, liscio: .62, vernice: [.62, .57, .52], fuoco: true, dentro: 'sc=mix(sc,sc*vec3(.20,.18,.20),smoothstep(uLv.x,uLv.y,vSU.x)); cen=mix(vec3(1.),vec3(.72,.70,.74),smoothstep(uLv.x,uLv.y,vSU.x)); col*=cen;' },
  costa: { p: 'lastre', o: 'sabbia', c: [1.0, .98, .94], b: 0xe2cfa6, riva: 13.6, onda: 2.4, liscio: .80, vernice: [.10, .22, .28] },
  isola: { p: 'asfalto', o: 'sabbia', c: [2.05, 1.93, 1.72], b: 0xf0e0bd, riva: 11.9, onda: 5.6, dentro: CREPE },
  jazz: { p: 'selciato', c: [.98, .92, .90], liscio: .74, vernice: [.86, .80, .70], notte: 'jazz' },
  citta: { p: 'asfalto', c: [.60, .61, .64], liscio: .84, vernice: [.62, .62, .60], notte: 'citta', grigio: .24, segni: 1, dentro: TOPPE.replace('.84,.85,.88', '.90,.90,.91').replace('.26*', '.13*') + SEGNI },
  tubo: { p: 'asfalto', c: [.34, .38, .41], liscio: .62, vernice: [.34, .42, .46] }, // (under the water of the great tank: no lamps)
  roma: { p: 'selciato', c: [1.20, 1.25, 1.34], liscio: .78, mezza: ROAD_HW, dentro: `li0=0.; { float k=smoothstep(uMe-.62-ax,uMe-.62+ax,e); vec3 tr=vec3(.60,.55,.47)*(.86+.28*n3); tr*=1.-.45*clamp(riga(mod(vSU.x,1.6)-.8,.012,as)*1.,0.,1.); col=mix(col,tr,k); pen*=1.-k; }` },
  deserto: { p: 'asfalto', o: 'sabbia', c: [1.34, 1.18, 1.02], b: 0xe2bb92, riva: 12.4, onda: 5.2, gialla: true, veli: 'cov0=max(cov0,(smoothstep(.56,.80,vn(vec2(vSU.x*.035+vSU.y*.05,vSU.x*.018-vSU.y*.03)))-.5)*1.1);', dentro: CREPE },
};
// the lamps along the road (every 40 m, on both sides) and the headlights: they touch the stones, so each one has its lit side
const NOTTE = { jazz: [1.05, .34, 26, 1.5, ''], citta: [3.4, .55, 34, 3.1, 'w*=smoothstep(15.,5.5,sqrt(max(q2-H*H,0.)));'] }, lampioni = (k, liscio, punta, fari, bordo) => `{ vec3 nR=normalize(vec3(pen*1.2,1.)), vR=normalize(normalize(vViewPosition)*tel), em=vec3(0.); float ds=floor(vSU.x*.025+.5)*40.-vSU.x; const float H=9.6;
  for(int j=0;j<2;j++){ vec3 l=vec3(vSU.y-(j==0?11.4:-11.4),ds,H); float q2=dot(l,l), w=H*H*H*H/(q2*q2); ${bordo} l*=inversesqrt(q2); em+=w*(diffuseColor.rgb*${f(k)}*min(max(dot(nR,l),0.)/l.z,1.8)+${f(liscio)}*pow(max(dot(nR,normalize(l+vR)),0.),${f(punta)})); }
  em*=vec3(1.,.62,.40); vec2 c=vec2(vSU.x-uAu.x,vSU.y-uAu.y); float hd=c.x-2.; if(uAu.z>0.&&hd>0.) em+=diffuseColor.rgb*vec3(.9,.95,1.)*uAu.z*${f(fari)}*clamp(.9-pen.y*1.6,.2,2.)*exp(-hd*.07)*smoothstep(0.,5.,hd)*(exp(-pow((c.y-.65-.02*hd)/(1.1+hd*.10),2.))+exp(-pow((c.y+.65+.02*hd)/(1.1+hd*.10),2.)));
  float bk=-c.x-1.8; if(bk>0.) em+=vec3(1.,.05,.04)*uAu.z*.10*smoothstep(0.,1.4,bk)*exp(-bk*.55)*exp(-c.y*c.y*.7); totalEmissiveRadiance+=em*uNo; }`;
// the mountain road is all snow: combed by the snow-cat, pressed and a little bluer where the wheels go, shiny where it has turned to ice
MANTI.neve = { o: 'neve', c: [1, 1, 1], b: 0xe4ebf6, riva: 0, onda: 0, vernice: [.10, .22, .46], dentro: `float co=abs(abs(mod(vSU.y+3.5,7.)-3.5)-1.25), sol=smoothstep(.62,.22,co+(n2-.5)*.55+(n3-.5)*.25)*smoothstep(12.6,11.,e); sc=uBo*(.80+.40*po.b)*(.92+.16*n1)*mix(vec3(1.),vec3(.70,.80,.93),sol*(.55+.45*n2)); col=sc; pen=(po.xy*2.-1.)*(1.-sol*.72); ruv=mix(.92,.40,sol*(.35+.65*n2)); li0=.72;` };
const U3 = (a, b, c) => ({ value: new THREE.Vector3(a, b, c) });
export const nightU = { value: 1 }; // how dark it is
export function vesti(sh, t, d) { // the pieces common to all; d = the row of the table
  if (d.notte) sh.uniforms.uNo = nightU; const mezza = (d.mezza || RWS).toFixed(2);
  const a = d.p && piastra(d.p); if (a) Object.assign(sh.uniforms, { tP: a.c, tR: a.r }); Object.assign(sh.uniforms, { uAu: autoU, uPa: U3(...(d.vernice || [.80, .78, .72])) }); if (d.o) Object.assign(sh.uniforms, { tO: piastra(d.o).r, uBo: { value: new THREE.Color(d.b) } }); if (d.segni) sh.uniforms.tZ = piastra('segni').r; if (d.fuoco || /uLv/.test(d.dentro || '')) Object.assign(sh.uniforms, { uLv: lavaR, uTi: caldoT });
  const V = `attribute float sandK; uniform vec3 uAu; varying float vSk; varying vec2 vSU, vP;\n`, T = f(LATO[d.p] || 1);
  sh.vertexShader = V + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>\n vSk=sandK; vSU=vec2(uv.y*16.,(.5-uv.x)*2.*${mezza}); vP=vec2(-vSU.y,(uv.y-floor(uAu.x/16.))*16.);`);
  sh.fragmentShader = `${a ? 'uniform sampler2D tP, tR; ' : ''}uniform vec3 uPa; varying float vSk; varying vec2 vSU, vP;\n#define uMe ${mezza}\n${d.notte ? ' uniform float uNo; uniform vec3 uAu;' : ''}${d.segni ? ' uniform sampler2D tZ;' : ''}${d.o ? ' uniform sampler2D tO; uniform vec3 uBo;' : ''}${sh.uniforms.uLv ? ' uniform vec2 uLv; uniform float uTi;' : ''}\n` + (sh.fragmentShader.includes('float vn(') ? '' : RUMORE) + `float riga(float d,float w,float a){ return clamp((d+w)/a+.5,0.,1.)-clamp((d-w)/a+.5,0.,1.); }
    mat3 telaio(vec3 p,vec3 N,vec2 w){ vec3 a=dFdx(p), b=dFdy(p); vec2 c=dFdx(w), d=dFdy(w); vec3 q=cross(b,N), r=cross(N,a), T=q*c.x+r*d.x, B=q*c.y+r*d.y; float k=max(dot(T,T),dot(B,B)); k=k==0.?0.:inversesqrt(k); return mat3(T*k,B*k,N); }\n` + sh.fragmentShader
    .replace('#include <roughnessmap_fragment>', `float e=abs(vSU.y), ax=fwidth(vP.x)+1e-4, as=fwidth(vP.y)+1e-4, n1=vn(vSU*vec2(.055,.11)+vec2(3.,9.)), n2=vn(vSU*vec2(.42,.8)), n3=vn(vSU*vec2(2.6,3.4)), cov=0., cov0=0., li0=1., ruv=${f(d.liscio || .86)}; vec3 sc=vec3(0.), cen=vec3(1.);
      vec2 qv=vec2(vP.x,-vP.y); ${d.o ? `cov0=(e-${f(d.riva)}+(n1-.5)*${f(d.onda)})*.42+(n2-.5)*.55; ${d.veli || ''}` : ''}
      ${!a ? `vec3 pc=vec3(.25), pr=vec3(.5,.5,0.)${d.o ? `, po=texture2D(tO,qv/${f(LATO[d.o])}).rgb` : ''};` : !POCO ? `vec3 pc=texture2D(tP,qv/${T}).rgb, pr=texture2D(tR,qv/${T}).rgb${d.o ? `, po=texture2D(tO,qv/${f(LATO[d.o])}).rgb` : ''};`
        : d.o ? `vec2 gx=dFdx(qv), gy=dFdy(qv); vec3 pc=vec3(${f(MEDIA[d.p])}), pr=vec3(.5,.5,0.), po=vec3(.5); if(max(cov0,vSk*1.5-.35)<.13) pc=textureGrad(tP,qv/${T},gx/${T},gy/${T}).rgb; else po=textureGrad(tO,qv/${f(LATO[d.o])},gx/${f(LATO[d.o])},gy/${f(LATO[d.o])}).rgb; po.xy=vec2(.5);` : `vec3 pc=texture2D(tP,qv/${T}).rgb, pr=vec3(.5,.5,0.);`}
      ${a && POCO ? `pr.b=smoothstep(${f(MEDIA[d.p] * 0.55)},${f(MEDIA[d.p] * 0.12)},pc.g);` : ''} vec3 col=pc*diffuseColor.rgb*(.90+.20*n1); vec2 pen=pr.xy*2.-1.; ${d.o ? 'sc=uBo*po.b*2.*(.90+.20*n2);' : ''}
      ${d.dentro || ''}
      float li=riga(e-10.5,.15,ax)+riga(e-3.5,.12,ax)*riga(mod(vSU.x+5.,16.)-8.,3.3,as); ${d.segni ? 'li=max(li,zg);' : ''} li*=li0*(.56+.44*smoothstep(.22,.55,n3*.6+n2*.4))*(1.-.5*pr.b); col=mix(col,uPa*(.72+.28*clamp(pc.g*4.,.4,1.8)),clamp(li,0.,1.));
      ${d.gialla ? 'col=mix(col,vec3(.72,.42,.07)*(.7+.3*clamp(pc.g*4.,.4,1.8)),clamp(riga(e-.17,.06,ax),0.,1.)*(.55+.45*smoothstep(.3,.6,n3))*(1.-.5*pr.b));' : ''}
      ${a && d.o ? `cov=smoothstep(0.,.26,cov0+(po.b-.5)*${d.o === 'ghiaia' ? '1.10' : '.25'}+pr.b*${d.o === 'ghiaia' ? '.10' : '.34'}+(n3-.5)*.30); cov=max(cov,smoothstep(0.,.4,vSk*1.5-.35+(n2-.5)*.5+(n3-.5)*.3)); col=mix(col,sc,cov); pen=mix(pen,po.xy*2.-1.,cov);` : ''}
      diffuseColor.rgb=col; float roughnessFactor=mix(ruv,.95,cov);`)
    .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>\n mat3 tel=telaio(-vViewPosition,normal,vP); normal=normalize(tel*vec3(pen,sqrt(max(.05,1.-dot(pen,pen)))));`)
    .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>\n ${d.fuoco ? '{ float k=smoothstep(uLv.x+60.,uLv.y,vSU.x)*smoothstep(6.,-11.,vSU.y); if(k>0.) totalEmissiveRadiance+=vec3(1.,.20,.025)*pr.b*pr.b*k*smoothstep(.42,.80,vn(vec2(vSU.x*.06-uTi*.10,vSU.y*.12+uTi*.05)))*(1.-cov)*2.6; }' : ''} ${d.notte ? lampioni(...NOTTE[d.notte]) : ''} ${d.luce || ''}`)
    .replace('#include <opaque_fragment>', d.grigio ? `{ vec3 q=outgoingLight-totalEmissiveRadiance; outgoingLight=mix(vec3(dot(q,vec3(.30,.59,.11))),q,${f(d.grigio)})+totalEmissiveRadiance; }\n#include <opaque_fragment>` : '#include <opaque_fragment>'); // (grigio: the road stays grey under a coloured sky; the lamps keep their colour)
}
export function mantoDi(t) { const d = MANTI[t], m = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0 }); m.color.setRGB(...d.c); m.onBeforeCompile = sh => vesti(sh, t, d); m.customProgramCacheKey = () => 'manto ' + t; return m; }
const DI = t => { const d = MANTI[t]; return d ? [d.p, d.o, d.segni && 'segni'].filter(Boolean) : []; };
export const mantoLoad = (...L) => Promise.all([...new Set(L.flatMap(DI))].map(chiedi));
for (const [k, ...t] of [[93, 'faro'], [98, 'vulcano'], [100, 'costa'], [201, 'costa'], [94, 'isola'], [89, 'isola'], [96, 'deserto'], [91, 'jazz'], [90, 'roma'], [95, 'citta'], [97, 'neve'], [92, 'neve', 'citta', 'faro', 'isola', 'vulcano', 'deserto']]) anticipa(k, () => mantoLoad(...t));
