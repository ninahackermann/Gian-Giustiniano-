// Water on the lens: after a waterfall or a dive the picture already drawn is taken back and seen again through real drops, each one a small
// lens that turns it upside down, with its bright spot and its dark rim. A sheet of water runs down first; then the drops dry up within two seconds.
import * as THREE from 'three';
import { isMobile } from './core.js';
import { usata } from './fluido.js';

const N = isMobile ? 52 : 90, U = { tF: { value: null }, uR: { value: new THREE.Vector2(1, 1) }, uT: { value: 9 }, uK: { value: 0 } }; let sc = null, cam, foglio, gocce, fb = null, t0 = -1, forza = 0, giro = 0; const S = new THREE.Vector2();
const LENTE = `uniform sampler2D tF; uniform vec2 uR; uniform float uT,uK;`;
function prepara() { sc = new THREE.Scene(); cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  const base = { uniforms: U, depthTest: false, depthWrite: false, transparent: true, toneMapped: false };
  // the sheet of water: long folds that slide down and bend everything
  foglio = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ ...base, vertexShader: 'varying vec2 vU; void main(){ vU=uv; gl_Position=vec4(position.xy,0.,1.); }', fragmentShader: LENTE + `varying vec2 vU;
    float h(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*7.31+p.y*3.17); } float n(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y); }
    float H(vec2 p){ p.x+=.05*n(vec2(p.x*5.,p.y*3.+uT*2.)); return n(vec2(p.x*9.,p.y*2.2+uT*5.5))*.6+n(vec2(p.x*23.,p.y*4.6+uT*8.))*.3+n(vec2(p.x*52.,p.y*9.+uT*12.))*.12; }
    void main(){ float a=uR.x/uR.y; vec2 p=vec2(vU.x*a,vU.y); float k=uK*smoothstep(.62,.05,uT), e=.004, c=H(p); vec2 g=vec2(H(p+vec2(e,0.))-c,H(p+vec2(0.,e))-c)/e; vec2 q=clamp(vU+g*vec2(1./a,.6)*.012*k,.002,.998); vec3 o=texture2D(tF,q).rgb*.5+texture2D(tF,clamp(q+vec2(.006,.010)*k,.002,.998)).rgb*.5; float b=clamp(.34+.55*c+.05*(-g.x+g.y),0.,1.); o=mix(o,vec3(.93,.97,1.),k*k*b); gl_FragColor=vec4(o,min(1.,k*4.)); }` })); foglio.frustumCulled = false; foglio.renderOrder = 0; sc.add(foglio);
  // the drops. a: middle (0..1), radius (in heights of the screen), when it dries; b: seed, how fast it slides, how squashed, when it lands
  const g = new THREE.PlaneGeometry(2, 2), q = new THREE.InstancedBufferGeometry(); q.index = g.index; q.attributes.position = g.attributes.position; q.instanceCount = N; q.setAttribute('a', new THREE.InstancedBufferAttribute(new Float32Array(N * 4), 4)); q.setAttribute('b', new THREE.InstancedBufferAttribute(new Float32Array(N * 4), 4));
  gocce = new THREE.Mesh(q, new THREE.ShaderMaterial({ ...base, vertexShader: `attribute vec4 a,b; uniform vec2 uR; uniform float uT; varying vec2 vP,vC; varying float vR,vV,vS,vL; void main(){ float t=uT-b.w, l=a.w; vV=step(0.,t)*(1.-smoothstep(l*.45,l,t)); float r=a.z*(.55+.45*vV)*smoothstep(-.001,.05,t); float s=b.y*max(0.,t)*max(0.,t)*(.7+.3*sin(t*9.+b.x*6.)); vL=min(s*1.0,.22)/max(r,.001); vC=vec2(a.x,a.y-s); vR=r; vS=b.x; vec2 p=position.xy; vP=vec2(p.x*1.15,p.y>0.?p.y*(1.15+vL):p.y*1.15); vec2 c=vC*2.-1.+vP*r*2.*vec2(uR.y/uR.x*b.z,1.); gl_Position=vec4(vV>0.?c:vec2(9.),0.,1.); }`,
    fragmentShader: LENTE + `varying vec2 vP,vC; varying float vR,vV,vS,vL;
    void main(){ vec2 p=vP; float coda=0.; if(p.y>0.&&vL>.05){ float y=p.y/(1.+vL); coda=smoothstep(1.,.2,y); p.x/=mix(1.,.40,smoothstep(0.,.5,y)); p.y=max(0.,p.y-vL*.92*smoothstep(0.,1.,y)); }
      float an=atan(p.y,p.x), R=1.+.10*sin(an*2.+vS*17.)+.055*sin(an*3.+vS*41.)+.03*sin(an*5.+vS*73.); float d=length(p)/R; if(d>1.) discard; float bo=smoothstep(1.,.93-.004/vR,d);
      float z=sqrt(max(0.,1.-d*d)); vec2 n=p/R*(.35+.65*d); float pi=vV*.9+.1; vec2 asp=vec2(uR.y/uR.x,1.);
      vec2 q=vC-n*asp*(vR*.6+.085)*pi+vP*vR*asp*(1.-pi); vec3 c=texture2D(tF,clamp(q,.002,.998)).rgb; c=c*(1.12-.80*pow(d,4.)*pi); c+=vec3(.10)*pi*(1.-d);
      float l=dot(normalize(vec3(n,z+.25)),normalize(vec3(-.45,.62,.62))); c+=vec3(1.)*smoothstep(.93,.985,l)*.85*pi; c+=vec3(.85,.93,1.)*smoothstep(.55,1.,d)*smoothstep(.25,-.9,p.y)*smoothstep(.98,.80,d)*.40*pi; // the light that gathers at the bottom
      gl_FragColor=vec4(c,bo*smoothstep(0.,.22,vV)*(1.-.35*coda)); }` })); gocce.frustumCulled = false; gocce.renderOrder = 1; sc.add(gocce); }
// k: 1 = right through a waterfall, less = a few splashes
export function bagnaSchermo(k = 1) { if (!sc) prepara(); const { a, b } = gocce.geometry.attributes, posti = []; let n = Math.round(N * Math.min(1, 0.12 + 0.88 * k)); gocce.geometry.instanceCount = n;
  for (let i = 0; i < n; i++) { let x, y, r, ok = 0; const big = i < n * 0.22; for (let t = 0; t < 14 && !ok; t++) { x = Math.random(); y = 0.02 + Math.random() * 0.98; r = big ? 0.015 + Math.pow(Math.random(), 1.6) * 0.026 : 0.0022 + Math.pow(Math.random(), 2.6) * 0.013; ok = posti.every(q => Math.hypot((q[0] - x) * 0.5, q[1] - y) > (q[2] + r) * 1.08); if (big && Math.abs(x - 0.5) < 0.2 && y < 0.55 && y > 0.18) ok = 0; } posti.push([x, y, r]);
    a.setXYZW(i, x, y, r, big ? 1.35 + Math.random() * 0.65 : 0.7 + Math.random() * 1.1); b.setXYZW(i, Math.random(), big && Math.random() < 0.6 ? 0.03 + Math.random() * 0.09 : 0, 0.86 + Math.random() * 0.2, k > 0.7 ? 0.10 + Math.random() * 0.30 : Math.random() * 0.10); }
  a.needsUpdate = b.needsUpdate = true; t0 = -2; forza = k; }
export const gocceScena = () => { if (!sc) prepara(); return sc; };
export const asciuga = () => { t0 = -1; giro = 0; };
// to be called right after the picture has been drawn
export function gocceDisegna(renderer, T) { if (t0 === -1) return; if (t0 === -2) t0 = T; const t = T - t0; if (t > 2.45 || t < 0) { t0 = -1; giro = 0; return; }
  S.set(...usata()); if (!fb || fb.image.width !== S.x || fb.image.height !== S.y) { fb?.dispose(); fb = new THREE.FramebufferTexture(S.x, S.y); fb.minFilter = fb.magFilter = THREE.LinearFilter; U.tF.value = fb; giro = 0; } foglio.visible = forza > 0.7 && t < 0.62; if (foglio.visible || giro++ % 4 === 0) renderer.copyFramebufferToTexture(fb); /* (what the small drops show may be a few pictures old: taking the picture back is what costs) */ U.uR.value.copy(S); U.uT.value = t; U.uK.value = forza; const ac = renderer.autoClear, sh = renderer.shadowMap.autoUpdate; renderer.autoClear = false; renderer.shadowMap.autoUpdate = false; renderer.render(sc, cam); renderer.autoClear = ac; renderer.shadowMap.autoUpdate = sh; }
