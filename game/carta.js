// Paper: the pages, the road that is drawn on them, and the cut-outs that stand up as in a pop-up book. Used by the course "Claudy" (libro.js).
// Everything is one drawing: the ground and the road are two small shaders that know how far the ink and the colours have got; the cut-outs of a
// stretch are one mesh, and each of them opens by itself when the kart comes near (the hinge is worked out by the graphics card).
import * as THREE from 'three';
import { RUMORE, GFX, worldAt, pathAt, roadY, heightAt } from './core.js';
import { orlo, orliLoad, autoU, TELAIO } from './manto.js'; import { anticipa } from './rete.js';

const NZ = 'float h21(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*7.31+p.y*3.17); }\n' + RUMORE;
// the chapters of the story, in metres: the village, the first choice, the first world, the page that turns, the second choice, the second world, the rubber, the happy end
export const LIBRO = { villaggio: [92, 806], bivio1: 752, mondo1: [806, 1800], pagina: [1904, 2232], bivio2: 2300, mondo2: [2346, 3594], gomma: [3616, 3976], finale: [3984, 5400] };
// uVia: how far the pen has got. uF: how far the colours of each painted stretch have run. uSc: which worlds were chosen (0 sea, 1 wood; 0 dragon, 1 stars)
export const CU = { uT: { value: 0 }, uVia: { value: 0 }, uF: { value: new THREE.Vector4(-99, -99, -99, -99) }, uSc: { value: new THREE.Vector2(0, 0) }, uGo: { value: new THREE.Vector3(-99, 0, 0) }, uSo: { value: new THREE.Vector3(0, 1, 0) } }; // uSo: where the light comes from
const lin = h => { const c = new THREE.Color(h); return `vec3(${c.r.toFixed(4)},${c.g.toFixed(4)},${c.b.toFixed(4)})`; }, F1 = x => x.toFixed(1);
const ZONE = [LIBRO.villaggio, LIBRO.mondo1, LIBRO.mondo2, LIBRO.finale];
// the colours of the six painted worlds: ground low, middle, high; the road; its lines
export const TINTE = { villaggio: ['#d3e6a0', '#97cc78', '#54a070', '#a9bcd4', '#26335c'], mare: ['#86dce4', '#3aa9d8', '#2467b4', '#f6dfae', '#1f3f7a'], bosco: ['#a3cf70', '#4c9f66', '#25706a', '#d8a870', '#38291d'], drago: ['#f6b943', '#e2672f', '#a9242b', '#53264e', '#ffd77a'], stelle: ['#1d2b6c', '#2b3f98', '#54409f', '#141c4c', '#ffe9b0'], finale: ['#f8ccd2', '#f7b25a', '#6fc998', '#8fb0e6', '#2b2f63'] };
const T = Object.values(TINTE).map(t => t.map(lin));
const COMUNE = `uniform float uT,uVia; uniform vec4 uF; uniform vec2 uSc; uniform vec3 uGo;\n${NZ}
float zona(float s,float a,float b,float f){ return smoothstep(a-4.,a+6.,s)*smoothstep(b+6.,b-4.,s)*smoothstep(f+1.,f-9.,s); }
vec4 zone(float s){ return vec4(${ZONE.map(([a, b], i) => `zona(s,${F1(a)},${F1(b)},uF.${'xyzw'[i]})`).join(',')}); }
vec3 tinta(vec4 z,vec3 v,vec3 m,vec3 b,vec3 d,vec3 k,vec3 f){ return (v*z.x+mix(m,b,uSc.x)*z.y+mix(d,k,uSc.y)*z.z+f*z.w)/max(z.x+z.y+z.z+z.w,.001); }
const vec3 CARTA=vec3(.80,.785,.745);
// water colour on rough paper: the pigment sinks in the hollows of the grain and leaves the tops nearly white; where a wet patch has dried its border is darker. g: how high the grain is here
vec3 acqua(vec3 w,float g){ w*=1.-.25*smoothstep(.46,.0,g); return mix(w,CARTA,.18*smoothstep(.56,.97,g)); }
float marea(vec2 p,float n){ float z=vn(p*vec2(.085,.13)+17.)*.72+vn(p*.47+4.)*.20+n*.10-.52, w=max(fwidth(z),.004); return smoothstep(-w,w,z)*smoothstep(.085,.0,z); }
${TELAIO}
`, CARTA_ = { tCa: orlo('carta'), tSt: orlo('strappo'), uAu: autoU }, RILIEVO = GFX !== 'risparmio'; // the sheet itself and its torn edge, photographed in Blender (art/blender/manto.py)
anticipa(101, () => orliLoad('carta', 'strappo'));
// the ground next to the road, where it is flat: the same for the page and for what is seen of it beyond the torn edge of the road
const riga = i => `tinta(z,${T.map(t => t[i]).join(',')})`;
const PIANA = `vec3 piana(vec4 z,vec2 p,float n3,float med){ return ${riga(0)}*.92*(.88+.24*vn(p*.12+2.)+.16*n3*med); }\n`;

// ---------- the page with its story ----------
const STORIA = ["C'era una volta un piccolo kart di carta,", 'e nel piccolo kart viaggiavano due amici', 'che volevano vedere il mondo. Ma il mondo', 'non era ancora stato scritto! Allora una', 'penna molto gentile si mise a correre davanti', 'a loro, e disegnava la strada mentre loro la', 'percorrevano: qui una casa, là un campanile,', 'più in là un mare con le balene, un bosco', 'pieno di occhi, un drago che soffiava fuoco,', 'una luna con il berretto da notte. A ogni', 'bivio erano loro a scegliere, e ogni volta', 'la storia cambiava. «E come va a finire?»', 'chiese la calopsita. «Dipende da te», disse', 'la penna, e voltò pagina.'];
let testo = null; export const testoT = () => testo ||= (() => { const c = document.createElement('canvas'); c.width = c.height = 1024; const g = c.getContext('2d'); g.fillStyle = '#000'; g.fillRect(0, 0, 1024, 1024); g.fillStyle = '#fff'; g.textBaseline = 'middle'; STORIA.forEach((t, i) => { g.font = '46px Georgia, "Times New Roman", serif'; const w = g.measureText(t).width; g.save(); g.translate(i === 0 ? 60 : 12, 1024 - (i + 0.5) * 73.1); g.scale((i === STORIA.length - 1 ? 1 : (i ? 1000 : 952) / w), 1); g.fillText(t, 0, 0); g.restore(); });
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t; })();

// the ground: the attribute 'color' carries metre, sideways and height over the road (world.js). Hills are sheets one on top of the other, each with its white cut edge and its shadow
export const paginaM = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.94, metalness: 0, envMapIntensity: 0.55 });
paginaM.onBeforeCompile = sh => { Object.assign(sh.uniforms, CU, CARTA_, { tTx: { value: testoT() } });
  sh.vertexShader = 'attribute vec3 color; uniform vec3 uAu; varying vec3 vP; varying vec2 vQ;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vP=color; vQ=vec2(-color.y,color.x-floor(uAu.x/16.)*16.);');
  sh.fragmentShader = 'varying vec3 vP; varying vec2 vQ; uniform sampler2D tTx,tCa; float piatto; vec2 pen;\n' + COMUNE + sh.fragmentShader.replace('#include <color_fragment>', `
  { vec2 p=vP.xy; float a=abs(p.y), d=length(vViewPosition), vic=smoothstep(70.,8.,d), med=smoothstep(260.,60.,d);
    float n1=vn(p*.041)-.5, n2=vn(p*.19+7.)-.5, n3=vn(p*.83+3.)-.5; vec3 g3=texture2D(tCa,vec2(vQ.x,-vQ.y)/3.2).rgb; pen=g3.xy*2.-1.; float gr=g3.b-.5;
    vec4 z=zone(p.x-a*.30+n1*26.+n2*10.+n3*4.); float tz=clamp(z.x+z.y+z.z+z.w,0.,1.);
    float q=(vP.z+.62+.50*n1+.20*n2)/1.55, L=max(floor(q),-1.), f=q-floor(q), fw=max(fwidth(q),1e-4), k=smoothstep(.75,.2,fw), t=clamp(L/10.,0.,1.); piatto=step(0.,q);
    vec3 c=CARTA*(1.+.13*gr+.03*n2);
    vec3 col=t<.45?mix(${riga(0)},${riga(1)},t/.45):mix(${riga(1)},${riga(2)},(t-.45)/.55);
    col*=1.+.16*(mod(L,2.)-.5); col*=.88+.24*vn(p*.12+2.)+.16*n3*med;
    float m=mod(L,3.); if(m==1.){ vec2 g=fract(p/2.1)-.5; col=mix(col,col*1.22+.03,(1.-smoothstep(.17,.23,length(g)))*.55*med); } else if(m==2.){ float r=abs(fract((p.x+p.y)/2.6)-.5); col=mix(col,col*.86,smoothstep(.27,.24,r)*.5*med); }
    float mare=z.y*(1.-uSc.x)/max(tz,.001), cielo=z.z*uSc.y/max(tz,.001), fuoco=z.z*(1.-uSc.y)/max(tz,.001);
    if(mare>.01&&L<1.){ float o=sin(p.x*1.05+2.6*vn(vec2(p.y*.10,p.x*.05+uT*.10))+.9*sin(p.y*.33+uT*.7)); col=mix(col,vec3(.86,.93,.93),smoothstep(.80,.93,o)*mare*.55*med*step(.35,vn(p*.12+uT*.03))); }
    if(cielo>.01){ vec2 g=floor(p/3.4), h=vec2(h21(g),h21(g+7.7)), w=fract(p/3.4)-.2-h*.6; float s=(1.-smoothstep(.03+.05*h.x,.05+.07*h.x,abs(w.x)+abs(w.y)))*step(.55,h.y); col+=vec3(1.,.80,.36)*s*cielo*(.5+.35*sin(uT*2.+h.x*30.))*med; }
    if(fuoco>.01&&L<1.){ float r=abs(fract(length(fract(p/vec2(9.,18.)+vec2(0.,step(1.,mod(p.x/9.,2.))*.5))*vec2(9.,18.)-vec2(4.5,9.))/1.5)-.5); col=mix(col,col*1.18+.02,smoothstep(.32,.26,r)*.30*fuoco*med); }
    col=acqua(col,g3.b)*(1.-.13*marea(p,n3)*med); float umido=tz*(1.-tz)*4.; c=mix(c,col,tz*(L<1.?.90+.10*n3:1.)); c*=1.-.16*umido;
    if(a>16.5&&a<47.&&L<1.){ float x=p.y>0.?(46.5-p.y)/29.:(-17.5-p.y)/29.; if(x>0.&&x<1.) c*=1.-.74*texture2D(tTx,vec2(x,p.x/29.)).r*(1.-.45*cielo)*smoothstep(190.,80.,d)*smoothstep(.02,.40,g3.b); }
    float rim=(1.-smoothstep(.11-fw,.11+fw,f))*step(1.,L); c=mix(c,vec3(.84,.83,.80)*(cielo>.5?.72:1.),rim*k*.92); c*=1.-.46*smoothstep(.62,1.,f)*k*step(0.,L)*step(.02,abs(dFdx(q))+abs(dFdy(q)));
    if(vP.z<-1.3){ float g=sin(vP.z*7.+n2*3.), gg=sin(vP.z*23.+n3*5.); c=CARTA*(.74+.13*g*med+.08*gg*vic)*(1.-.25*smoothstep(-2.,-9.,vP.z)); piatto=0.; pen*=.3; }
    diffuseColor.rgb=c; }`)
    .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n normal=normalize(mix(normal,normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz),.82*piatto));' + (RILIEVO ? '\n pen*=.9; normal=normalize(telaio(-vViewPosition,normal,vQ)*vec3(pen,sqrt(max(.05,1.-dot(pen,pen)))));' : '')); };
paginaM.customProgramCacheKey = () => 'pagina di carta';

// ---------- the road: a pencil sketch, then ink and watercolour ----------
export const stradaM = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.92, metalness: 0, envMapIntensity: 0.6 });
stradaM.onBeforeCompile = sh => { Object.assign(sh.uniforms, CU, CARTA_);
  sh.vertexShader = 'uniform vec3 uAu; varying vec2 vSU,vQ;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vSU=vec2(uv.y*16.,(.5-uv.x)*29.8); vQ=vec2(-vSU.y,(uv.y-floor(uAu.x/16.))*16.);');
  sh.fragmentShader = 'varying vec2 vSU,vQ; uniform sampler2D tCa,tSt; vec2 pen;\n' + COMUNE + PIANA + sh.fragmentShader.replace('#include <roughnessmap_fragment>', `float roughnessFactor=.92;
  { vec2 p=vSU; float a=abs(p.y), d=length(vViewPosition), vic=smoothstep(60.,8.,d), med=smoothstep(240.,60.,d);
    float n1=vn(p*vec2(.05,.09)+3.)-.5, n2=vn(p*.31+5.)-.5, n3=vn(p*1.6)-.5; vec3 g3=texture2D(tCa,vec2(vQ.x,-vQ.y)/3.2).rgb; pen=g3.xy*2.-1.; float n4=g3.b-.5;
    vec4 z=zone(p.x-a*.2+n1*16.+n2*7.); float tz=clamp(z.x+z.y+z.z+z.w,0.,1.), cielo=z.z*uSc.y/max(tz,.001);
    vec3 c=CARTA*(1.+.15*n4);
    float fr=uVia-p.x+n2*5.+n3*2.4, ink=smoothstep(0.,1.4,fr), col=smoothstep(3.,13.,fr-a*.35);
    // the rubber: what it has passed over goes away, with grey smears
    float go=smoothstep(uGo.x-2.,uGo.x+3.,p.x)*smoothstep(uGo.y+1.,uGo.y-4.,p.x), via=go*smoothstep(.30,.52,vn(p*vec2(.07,.13)+11.)*.6+vn(p*.42)*.4);
    vec3 w=tz>.001?${riga(3)}:vec3(.60,.59,.57), l=tz>.001?${riga(4)}:vec3(.05,.07,.16); w=mix(vec3(.60,.59,.57),w,tz); l=mix(vec3(.05,.07,.16),l,tz);
    w*=.84+.20*vn(p*.15+1.)+.16*vn(vec2(p.x*.045,p.y*.62)+8.)+.10*n3*med; w*=1.-.20*smoothstep(11.6,13.1,a+n2*1.1); w=acqua(w,g3.b)*(1.-.15*marea(p,n3)*med);
    float bordo=1.-smoothstep(13.0,13.5,a+n2*1.2+n3*.5); c=mix(c,w,bordo*col*(1.-.88*via)*.97);
    float wb=.10*sin(p.x*.8)+.26*n2+.07*n3, sp=.13+.05*n3, aa=max(fwidth(p.y),.02);
    float l1=1.-smoothstep(sp-aa,sp+aa,abs(a-10.5+wb)), l2=1.-smoothstep(.045-aa*.5,.045+aa,abs(a-11.15+wb*.6)), q=fract(p.x/12.), tr=smoothstep(.0,.02,q-.04-.02*n4)*smoothstep(.52,.49,q+.03*n4), l3=(1.-smoothstep(.13-aa,.13+aa,abs(a-3.5+wb*.5)))*tr;
    float se=mix(1.,.55+.9*vn(p*vec2(1.1,9.)),.5*vic)*mix(1.,smoothstep(.04,.40,g3.b),.45*vic); float linee=max(l1,l2*.8)*ink*se;
    c=mix(c,l,linee*(1.-.80*via)); vec3 tr3=mix(l,cielo>.5?l:vec3(.86,.85,.82),step(.3,tz)); c=mix(c,tr3,l3*ink*.94*(1.-.85*via));
    if(cielo>.01){ vec2 g=floor(p/2.3), h=vec2(h21(g),h21(g+3.3)), v=fract(p/2.3)-.2-h*.6; c+=vec3(1.,.85,.5)*(1.-smoothstep(.03,.07,abs(v.x)+abs(v.y)))*step(.72,h.y)*cielo*col*med*.55; }
    // ahead of the pen there is only the draft, in pencil
    float gr=.45+1.1*vn(p*vec2(3.,11.)); float mt=max(max(1.-smoothstep(.05,.05+aa,abs(a-10.5+wb*.5)),(1.-smoothstep(.05,.05+aa,abs(a-3.5)))*tr),(1.-smoothstep(.03,.03+aa,abs(p.y-6.*sin(p.x*.021))))*.6); c=mix(c,vec3(.26,.27,.30),mt*(1.-ink)*.62*gr);
    c*=1.-.13*via*(1.-smoothstep(.5,.9,vn(p*vec2(.5,2.6)+4.)));
    float um=smoothstep(26.,2.,fr)*ink; c*=1.-.24*um*bordo; roughnessFactor=mix(.92,.42,um*bordo*.8);
    // the sheet has been folded, every 32 m, and opened again: along the fold the colour is worn away, and the two halves look a little different ways
    float pf=mod(p.x-20.+n3*.07+n2*.12,32.)-16., ap=abs(pf); c*=1.+.055*sign(pf)*exp(-ap*.75); c*=1.-.16*exp(-pow((pf+.09)/.06,2.)); c=mix(c,CARTA*1.08,smoothstep(.11,.0,ap-.14*(g3.b-.38))*smoothstep(.34,.66,vn(vec2(p.y*.75,floor(p.x*.03125)*5.3+p.x*.4)))*.9); pen.y+=sign(pf)*.24*exp(-ap*1.7);
    // and it was torn by hand: its white heart full of threads, and beyond it, in its shadow, the page on which it is glued
    float te=a-13.95-n1*1.1-n2*.5; if(te>-.64){ vec2 u0=vec2(vQ.y*.125,a*.6667); vec3 st=textureGrad(tSt,vec2(u0.x+step(0.,p.y)*.37,clamp(.4267+te*.6667,.02,.98)),dFdx(u0),dFdy(u0)).rgb;
      float sopra=smoothstep(.60,.92,st.b), sotto=smoothstep(.40,.08,st.b), k=smoothstep(-.64,-.45,te); vec4 zp=zone(p.x-a*.30+(vn(p*.041)-.5)*26.+(vn(p*.19+7.)-.5)*10.+(vn(p*.83+3.)-.5)*4.); float tp=clamp(zp.x+zp.y+zp.z+zp.w,0.,1.);
      c=mix(c,CARTA*1.14,(1.-sopra)*k); if(sotto>0.){ float m3=vn(p*.83+3.)-.5; vec3 pg=CARTA*(1.+.13*n4); if(tp>.001) pg=mix(pg,acqua(piana(zp,p,m3,med),g3.b),tp*(.90+.10*m3)); c=mix(c,pg,sotto*k); } float lu=st.g*1.16; c*=mix(1.,lu*mix(1.,min(lu,1.),sotto),k); pen=mix(pen,vec2(sign(p.y)*(st.r*2.-1.),pen.y*.5),k); roughnessFactor=mix(roughnessFactor,.95,k*(1.-sopra)); }
    diffuseColor.rgb=c; }`)
    .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>' + (RILIEVO ? '\n normal=normalize(telaio(-vViewPosition,normal,vQ)*vec3(pen,sqrt(max(.05,1.-dot(pen,pen)))));' : '')); };
stradaM.customProgramCacheKey = () => 'strada di carta';

// ---------- the cut-outs ----------
// aP: where the sheet is hinged. aR: which way it faces, the metre at which it opens, how it moves, its own number
// 0 stands up from the page, 1 hangs from a thread, 2 slides to and fro like the waves of a theatre, 3 leaps on its stick, 4 turns like a pinwheel, 5 bobs
// 6 and 7 are the pop-up books (libro_popup.js): 6 a page or a cover that turns on the spine, 7 a sheet folded in two over the spine, which rises by itself when the pages open:
// the crease stays at a right angle with both feet of the sheet (aR.w: how much the feet lean away from who is coming). The fraction of the mode says on which side the closed book lies
// 8 is a tree that opens like a fan: half silhouettes around the trunk. 9 is half of a cover that opens like a door, towards who is coming (aR.w: how far the hinge is from the middle)
const MOTO = `attribute vec3 aP; attribute vec4 aR; uniform float uS,uT; varying vec3 vL; varying float vN;
vec3 gira(vec3 v,vec3 F,float a){ float f=dot(v,F),y=v.y,c=cos(a),s=sin(a); return v-F*f-vec3(0.,y,0.)+vec3(0.,y*c-f*s,0.)+F*(f*c+y*s); }
float molla(float k){ return k<=0.?0.:1.-exp(-.105*k)*cos(.17*k); }
vec3 aperto(vec3 F,vec3 X0,vec3 q,float k,float md,float le,float be,inout vec3 N){ float x=dot(q,X0),y=q.y,z=-dot(q,F),g=x<0.?-1.:1.,a=dot(N,X0),b=N.y,c=-dot(N,F); vec3 V=-F,U0=vec3(0.,1.,0.);
 if(md>8.5){ float w=clamp(k/112.,0.,1.); w=w*w*(3.-2.*w)*1.95; g=sign(le); vec3 G=X0*g; float co=cos(w), si=sin(w); vec3 eG=G*co-V*si, eV=V*co+G*si; N=normalize(eG*a*g+U0*b+eV*c); return G*be+eG*(x*g-be)+U0*y+eV*z; }
 if(md>7.5){ float o=clamp((k-8.)/24.,0.,1.); o=1.-pow(1.-o,3.)*cos(o*5.); float z0=atan(z,x), t=(z0-(x>=0.?0.:z<0.?-3.14159:3.14159))*(o-1.), co=cos(t), si=sin(t), an=1.5708*(1.-clamp(molla(k),0.,1.1)); N=gira(X0*(a*co-c*si)+U0*b+V*(a*si+c*co),F,an); return gira(X0*(x*co-z*si)+U0*y+V*(x*si+z*co),F,an); }
 float t=clamp(k/42.,0.,1.); t=t*t*(3.-2.*t); float h=1.5708*t, r=abs(le)>.1?sign(le)*(1.5708-h):0., ch=cos(h), sh=sin(h); vec3 U=U0*cos(r)+X0*sin(r), X=X0*cos(r)-U0*sin(r), P=U*ch+X*g*sh, M=U*sh-X*g*ch;
 if(md<6.5){ N=normalize(P*a*g+M*b+V*c); return P*abs(x)+M*y+V*z; }
 float ct=abs(tan(be)), l=sqrt(ct*ct+ch*ch)+1e-4; vec3 E=F*sin(be)+P*cos(be), C=U*(ct/l)-F*sign(be)*(ch/l), n=normalize(cross(E,C))*g; N=normalize(E*a*g+C*b+n*c); return E*abs(x)+C*y*smoothstep(.04,.5,t)*(1.+.05*sin(t*3.1416)*step(.5,t))+n*z; }\n`;
export const corpoM = (uS, opz = {}) => { const m = new THREE.MeshStandardMaterial({ vertexColors: true, side: THREE.DoubleSide, roughness: 0.93, metalness: 0, envMapIntensity: 0.6, ...opz }); m.onBeforeCompile = sh => { sh.uniforms.uS = uS; sh.uniforms.uT = CU.uT; sh.uniforms.uSo = CU.uSo;
  sh.vertexShader = MOTO + sh.vertexShader.replace('#include <beginnormal_vertex>', `#include <beginnormal_vertex>
   float kk=uS-aR.y, mm=molla(kk), sn=sin(aR.x), cs=cos(aR.x), md=floor(aR.z+.5), fa=aR.w; vec3 Fz=vec3(-sn,0.,-cs), Xx=vec3(cs,0.,-sn); vec3 qq=position-aP; vL=vec3(dot(qq,Xx),qq.y,fa); vN=fa;
   float an=md==1.?0.:1.5708*(1.-mm)+.016*sin(uT*1.4+fa*9.)*step(20.,kk); vec3 pp=qq; if(md>5.5) pp=aperto(Fz,Xx,qq,kk,md,aR.z-md,fa,objectNormal); else objectNormal=gira(objectNormal,Fz,an);`)
   .replace('#include <begin_vertex>', `vec3 transformed=vec3(0.);
   { vec3 v=qq; float ap=md==6.||md==9.?1.:step(0.001,kk);
     if(md>5.5) v=pp; else
     if(md==4.){ float x=dot(v,Xx), z=dot(v,Fz), r=uT*(.35+.5*fract(fa*3.1))*(fract(fa*7.7)>.5?1.:-1.), c=cos(r), s=sin(r); v=(Xx*(x*c-v.y*s)+vec3(0.,x*s+v.y*c,0.))*clamp(mm,0.,1.3)+Fz*z; }
     else if(md==1.){ v.y+=(1.-mm)*46.; v+=Xx*(sin(uT*.8+fa*11.)*.45+sin(uT*2.1+fa*5.)*.12); }
     else { v=gira(v,Fz,an); if(md==2.) v+=Xx*2.6*(1.-2.*abs(aR.z-md))*sin(uT*(.7+.3*fract(fa*5.3))+fa*13.); if(md==3.) v.y+=max(0.,sin(uT*1.7+fa*17.))*5.2-1.2; if(md==5.) v.y+=.35*sin(uT*1.3+fa*7.); }
     transformed=aP+v*ap-vec3(0.,4.*(1.-ap),0.); }`);
  sh.fragmentShader = 'uniform vec3 uSo; uniform float uT; varying vec3 vL; varying float vN;\n' + NZ + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
 diffuseColor.rgb=max(vec3(0.),mix(vec3(dot(diffuseColor.rgb,vec3(.3,.59,.11))),diffuseColor.rgb,1.22))*.80;
  { float d=length(vViewPosition), vic=smoothstep(60.,8.,d); vec2 p=vL.xy; diffuseColor.rgb*=(.88+.24*vn(p*.42+vN*31.))*(1.+.12*(vn(p*3.1+vN*7.)-.5)*vic+.12*(vn(p*vec2(19.,31.))-.5)*vic); }`)
  .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=diffuseColor.rgb*.09;')
  .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n normal=normalize(mix(normal,(viewMatrix*vec4(uSo,0.)).xyz,.60));'); }; m.customProgramCacheKey = () => 'ritagli'; return m; };
export const US = { value: 0 }, USV = { value: 0 }; // how far the kart is, for the sheets that are always there and for those of the world that was chosen
export const ritaglioM = corpoM(US), ritaglioV = corpoM(USV);
const cA = new THREE.Color(), cB = new THREE.Color(), cC = new THREE.Color(), tp = {}, wp = new THREE.Vector3(), V2 = (x, y) => new THREE.Vector2(x, y), BIANCO = '#f4f1e8';
const area = P => { let s = 0; for (let i = 0, j = P.length - 1; i < P.length; j = i++) s += P[j][0] * P[i][1] - P[i][0] * P[j][1]; return s; };
export class Fogli {
  constructor() { this.p = []; this.n = []; this.c = []; this.b = []; this.r = []; this.i = []; }
  // where the next sheets go: metre s, sideways u (left is positive); ry turns them, k makes them larger, y is their height (on the ground if missing)
  a(s, u, { y = null, su = 0, ry = 0, k = 1, trig = s - 118, modo = 0, fase = null } = {}) { pathAt(s, tp); const a = tp.h + Math.PI + ry; worldAt(s, u, wp); this.o = [wp.x, (y === null ? heightAt(s, u) - 0.12 : roadY(s) + y) + su, wp.z]; this.x = [Math.cos(a), -Math.sin(a)]; this.z = [Math.sin(a), Math.cos(a)]; this.k = k; this.rr = [a, trig, modo, fase ?? ((s * 0.137 + u * 0.071) % 1 + 1) % 1]; return this; }
  // a sheet: its outline (x to the right, y up), the colour at the foot and at the top, how far in front of the others it is, how thick
  forma(C, col, { col2 = col, z = 0, t = 0.16, fori = [], dx = 0, dy = 0, kx = 1, ky = 1, gira = 0, taglio = BIANCO } = {}) {
    const co = Math.cos(gira), si = Math.sin(gira), tr = P => P.map(([x, y]) => [(x * co - y * si) * kx + dx, (x * si + y * co) * ky + dy]); let A = tr(C); const H = fori.map(tr); if (area(A) < 0) A = A.reverse(); for (const h of H) if (area(h) > 0) h.reverse();
    const tri = THREE.ShapeUtils.triangulateShape(A.map(q => V2(...q)), H.map(h => h.map(q => V2(...q)))), all = A.concat(...H); let y0 = 1e9, y1 = -1e9; for (const [, y] of A) { if (y < y0) y0 = y; if (y > y1) y1 = y; } cA.set(col); cB.set(col2);
    const v0 = this.p.length / 3; for (const [x, y] of all) { this.punto(x, y, z, 0, 0, 1); cC.copy(cA).lerp(cB, (y - y0) / (y1 - y0 || 1)); this.c.push(cC.r, cC.g, cC.b); }
    for (const [a, b, c] of tri) { const [ax, ay] = all[a], [bx, by] = all[b], [cx, cy] = all[c]; if ((bx - ax) * (cy - ay) - (by - ay) * (cx - ax) > 0) this.i.push(v0 + a, v0 + b, v0 + c); else this.i.push(v0 + a, v0 + c, v0 + b); }
    if (t > 0) { cC.set(taglio); for (const P of [A, ...H]) { const n = P.length, w0 = this.p.length / 3; for (let i = 0; i < n; i++) { const [px, py] = P[(i + n - 1) % n], [x, y] = P[i], [qx, qy] = P[(i + 1) % n]; let nx = (y - py) + (qy - y), ny = -(x - px) - (qx - x); const l = Math.hypot(nx, ny) || 1; for (const q of [z, z - t]) { this.punto(x, y, q, nx / l, ny / l, 0); this.c.push(cC.r, cC.g, cC.b); } } for (let i = 0; i < n; i++) { const a = w0 + i * 2, b = w0 + ((i + 1) % n) * 2; this.i.push(a, a + 1, b, b, a + 1, b + 1); } } }
    return this; }
  punto(x, y, z, nx, ny, nz) { const { o, k, x: X, z: Z } = this; this.p.push(o[0] + (X[0] * x + Z[0] * z) * k, o[1] + y * k, o[2] + (X[1] * x + Z[1] * z) * k); this.n.push(X[0] * nx + Z[0] * nz, ny, X[1] * nx + Z[1] * nz); this.b.push(...o); this.r.push(...this.rr); }
  // half a shape (x from 0 outwards) and its mirror image: a sheet folded in two over the spine of a book
  meta(C, col, o = {}) { this.forma(C, col, { ...o, kx: (o.kx ?? 1) }); return this.forma(C, col, { ...o, kx: -(o.kx ?? 1), dx: -(o.dx || 0), gira: -(o.gira || 0) }); }
  // a flat board on the ground, from x0 to x1 (outwards) and from z0 to z1 (towards who is coming), as thick as t, its upper face at y
  tavola(x0, x1, z0, z1, y, t, col, taglio = BIANCO) { cC.set(col); const f = (P, n, c) => { const v = this.p.length / 3; for (const q of P) { this.punto(...q, ...n); this.c.push(c.r, c.g, c.b); } this.i.push(v, v + 1, v + 2, v, v + 2, v + 3); }, su = cC.clone(), lato = cA.set(taglio).clone(), g = x1 > x0 ? 1 : -1, q = y - t;
    f([[x0, y, z1], [x1, y, z1], [x1, y, z0], [x0, y, z0]], [0, 1, 0], su); f([[x0, q, z0], [x1, q, z0], [x1, q, z1], [x0, q, z1]], [0, -1, 0], su); f([[x0, q, z1], [x1, q, z1], [x1, y, z1], [x0, y, z1]], [0, 0, 1], lato); f([[x1, q, z1], [x1, q, z0], [x1, y, z0], [x1, y, z1]], [g, 0, 0], lato); f([[x0, q, z0], [x1, q, z0], [x1, y, z0], [x0, y, z0]], [0, 0, -1], lato); return this; }
  // a tree of n half silhouettes around the trunk; P = [[height, how wide], ...] from the foot to the top; the inside is darker, every sheet has its white cut edge
  ventaglio(P, n, c1, c2, { scuro = 0.55, y0 = P[0][0], y1 = P[P.length - 1][0] } = {}) { cA.set(c1); cB.set(c2); const bi = new THREE.Color(BIANCO); for (let i = 0; i < n; i++) { const a = (i + 0.5) / n * Math.PI * 2, X = Math.cos(a), Z = Math.sin(a), k = i % 2 ? 1 : 0.86, v0 = this.p.length / 3, m = P.length; for (const [y, w] of P) { cC.copy(cA).lerp(cB, (y - y0) / (y1 - y0 || 1)); for (const [q, l] of [[0.02, scuro], [w * 0.6, 0.86], [w, 1.08]]) { this.punto(X * q, y, Z * q, -Z, 0, X); this.c.push(Math.min(1, cC.r * l * k), Math.min(1, cC.g * l * k), Math.min(1, cC.b * l * k)); } for (const q of [w, w + 0.09]) { this.punto(X * q, y, Z * q, -Z, 0, X); this.c.push(bi.r, bi.g, bi.b); } }
      for (let j = 0; j + 1 < m; j++) for (const q of [0, 1, 3]) { const A = v0 + j * 5 + q, B = A + 5; this.i.push(A, A + 1, B, B, A + 1, B + 1); } } return this; }
  // a rosette of folded paper, as on a present: pleats one light and one dark
  rosetta(R, c1, c2, { n = 24, dx = 0, dy = 0, z = 0, r0 = 0.12, onda = 0.04 } = {}) { cA.set(c1); cB.set(c2); for (let i = 0; i < n * 2; i++) { const a = i / (n * 2) * Math.PI * 2, b = (i + 1) / (n * 2) * Math.PI * 2, q = i % 2 ? cB : cA, v = this.p.length / 3, s = i % 2 ? 0.55 : -0.55, m = (a + b) / 2; for (const [t, r] of [[a, r0 * R], [b, r0 * R], [b, R * (1 - (i % 2 ? onda : 0))], [a, R * (1 - (i % 2 ? 0 : onda))]]) { this.punto(dx + Math.cos(t) * r, dy + Math.sin(t) * r, z, -Math.sin(m) * s, Math.cos(m) * s, 0.8); const l = r > r0 * R + 0.01 ? 1 : 0.72; this.c.push(q.r * l, q.g * l, q.b * l); } this.i.push(v, v + 2, v + 1, v, v + 3, v + 2); } return this; }
  mesh(mat = ritaglioM) { if (!this.i.length) return null; const g = new THREE.BufferGeometry(); for (const [n, v, d] of [['position', this.p, 3], ['normal', this.n, 3], ['color', this.c, 3], ['aP', this.b, 3], ['aR', this.r, 4]]) g.setAttribute(n, new THREE.Float32BufferAttribute(v, d)); g.setIndex(this.i); g.computeBoundingSphere(); g.boundingSphere.radius += 14; const m = new THREE.Mesh(g, mat); m.castShadow = true; m.userData.vivo = 1; return m; }
}

// ---------- outlines ----------
export const arco = (cx, cy, r, a0, a1, n, ry = r) => Array.from({ length: n + 1 }, (_, i) => { const a = a0 + (a1 - a0) * i / n; return [cx + Math.cos(a) * r, cy + Math.sin(a) * ry]; });
export const tondo = (r, n = 16, ry = r, cx = 0, cy = 0) => Array.from({ length: n }, (_, i) => { const a = i / n * Math.PI * 2; return [cx + Math.cos(a) * r, cy + Math.sin(a) * ry]; });
export const rett = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
export const stella = (n, r, q = 0.45, a = Math.PI / 2) => Array.from({ length: n * 2 }, (_, i) => { const t = a + i * Math.PI / n, k = i % 2 ? r * q : r; return [Math.cos(t) * k, Math.sin(t) * k]; });
// a cloud, a crown of leaves, a bush: an outline of round lobes
export const lobi = (r, ry, n, f = 0, d = 0.17, m = 5) => { const o = []; for (let i = 0; i < n * m; i++) { const a = i / (n * m) * Math.PI * 2 + f, k = 1 - d + d * Math.abs(Math.sin((i / m) * Math.PI)) * (0.75 + 0.5 * Math.abs(Math.sin(Math.floor(i / m) * 2.4 + f))); o.push([Math.cos(a) * r * k, Math.sin(a) * ry * k]); } return o; };
// a strip as wide as w whose upper edge follows y(x), from -1 to 1
export const striscia = (w, y, n = 16, y0 = -1) => { const o = [[-w / 2, y0], [w / 2, y0]]; for (let i = n; i >= 0; i--) o.push([-w / 2 + w * i / n, y(i / n * 2 - 1)]); return o; };
// a band along a curve [[x, y, half width], ...]
export const nastro = P => { const a = [], b = []; P.forEach(([x, y, w], i) => { const p = P[Math.max(0, i - 1)], q = P[Math.min(P.length - 1, i + 1)], dx = q[0] - p[0], dy = q[1] - p[1], l = Math.hypot(dx, dy) || 1; a.push([x - dy / l * w, y + dx / l * w]); b.push([x + dy / l * w, y - dx / l * w]); }); return a.concat(b.reverse()); };
