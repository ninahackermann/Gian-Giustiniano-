// The jumps made of the things of the Origini course, each one in its own age: bubbles of boiling mud that swell on the road and burst under the kart (the young Earth),
// a vesicle, the first cell of all, that swallows the kart and carries it floating over the world of the microbes, and Titanoboa asleep across the road, to climb and bounce on.
import * as THREE from 'three';
import { worldAt, pathAt, roadY, isMobile, sstep, lerp, clamp, rng, rumoreU } from './core.js';
import { build } from './modelli.js';
import { V3, timeU, NOISE } from './strade.js';
import { vesti } from './tempo.js'; import { aggiungi } from './salti_pista.js';

export const BOLLE = [[158, -4.8], [176, 4.6], [196, -0.8], [216, 6.2], [222, -6.0], [246, 1.0], [268, -5.6], [274, 5.4], [300, -0.6]], BOA = [3640, 3660, 3680];
const RB = 3.3, HB = 2.3, HS = 1.12, ONDA = 2.0, PASSO = 0.13, FASE = [0, 11, -9], // how the body winds
  curvaBoa = (i, u) => BOA[i] - ONDA * Math.sin(PASSO * (u - FASE[i])), tp = {}, hAt = s => { pathAt(s, tp); return tp.h; }, sl = s => Math.atan((roadY(s + 3) - roadY(s - 3)) / 6);

// ---------- the boiling mud ----------
const S_ = 'attribute vec3 aS; uniform float uT; varying vec3 vO, vS;\n';
const fango = (corpo, testa, dopo) => { const m = new THREE.MeshStandardMaterial({ roughness: corpo ? 0.26 : 0.6, side: THREE.DoubleSide, envMapIntensity: corpo ? 1 : 0.35 }); m.onBeforeCompile = sh => { sh.uniforms.uT = timeU; sh.uniforms.tNz = rumoreU; sh.vertexShader = S_ + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vO=position; vS=aS;\n' + corpo); sh.fragmentShader = 'uniform float uT; varying vec3 vO, vS;\n' + NOISE + sh.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\n' + testa).replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n' + dopo); }; m.customProgramCacheKey = () => 'fango' + corpo.length; return m; };
// the bubble: a skin of mud, thinner and thinner towards the top, with the fire of the Earth showing through; it opens from the top when it bursts
const bollaM = fango(`{ float e=aS.x, b=aS.y, w=.045*sin(position.x*5.+uT*5.+aS.z)+.04*sin(position.z*6.-uT*4.+aS.z*2.); float R=${RB.toFixed(2)}*(.42+.58*sqrt(e))*(1.+w*(1.-position.y)+.30*b), H=${HB.toFixed(2)}*e*(1.+.05*sin(uT*7.+aS.z))*(1.-.62*b); transformed=vec3(position.x*R, position.y*H, position.z*R); }`,
  `float th=acos(clamp(vO.y,-1.,1.)), n1=vn(vec2(atan(vO.z,vO.x)*2.2,th*2.+vS.z)), n2=vn(vO.xz*7.+vec2(vS.z,uT*.35)); if(vS.y>.001 && th<vS.y*1.75+.45*(n1-.5)) discard; float fi=smoothstep(.25,1.,vO.y)*smoothstep(.15,.9,vS.x); vec3 mu=mix(vec3(.060,.034,.022),vec3(.150,.090,.056),n2); mu=mix(mu,vec3(.40,.17,.055),fi*.75); if(!gl_FrontFacing) mu*=vec3(1.6,.8,.5); diffuseColor.rgb=mu;`,
  `{ float ve=smoothstep(.52,.80,vn(vO.xz*4.+vS.z+vec2(uT*.18,0.))); totalEmissiveRadiance+=vec3(1.,.24,.03)*(fi*fi*(.16+.75*ve)+(gl_FrontFacing?0.:.65)); }`);
// the pool around it: wet mud with rings that run outwards
const pozzaM = fango('', `float r=length(vO.xz), n=vn(vO.xz*5.+vS.z)*.6+vn(vO.xz*13.)*.4, bo=r+.16*(n-.5); if(bo>1.) discard; float on=sin(r*21.-uT*5.-vS.z)*exp(-r*1.2)*(.35+vS.x+2.*vS.y); diffuseColor.rgb=mix(vec3(.052,.030,.020),vec3(.125,.076,.048),n+.22*on); diffuseColor.rgb*=.75+.25*smoothstep(1.,.8,bo);`,
  'totalEmissiveRadiance+=vec3(1.,.22,.025)*(exp(-r*r*7.)*(.10+.30*vS.x)+.05*smoothstep(.72,.95,sin(r*21.-uT*5.-vS.z))*(1.-r));'); pozzaM.polygonOffset = true; pozzaM.polygonOffsetFactor = -3; pozzaM.polygonOffsetUnits = -3; pozzaM.side = THREE.FrontSide;

// ---------- the skin of the great snake ----------
// diamond scales along the body, each of one colour; dark saddles with a pale rim on the back, eyes on the sides, a pale belly. Where a point lies on the body is worked out from the line of the body
const squame = (P, lato, su, testa = 1e9) => { const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.5, envMapIntensity: 0.55 }), n = P.length, v = q => 'vec3(' + q.map(x => x.toFixed(3)).join(',') + ')'; m.onBeforeCompile = sh => { sh.uniforms.tNz = rumoreU; sh.vertexShader = 'varying vec3 vO;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vO=position;');
  sh.fragmentShader = `varying vec3 vO; float altS; const vec3 PC[${n}]=vec3[${n}](${P.map(v).join(',')});\n` + NOISE + `vec2 sulCorpo(vec3 p){ float b=1e9, s=0., S=0., A=0.; for(int i=0;i<${n - 1};i++){ vec3 a=PC[i], d=PC[i+1]-a; float l=length(d); vec3 t=d/l; float k=clamp(dot(p-a,t),0.,l); vec3 q=p-a-t*k; float e=dot(q,q); if(e<b){ b=e; S=s+k; vec3 L=normalize(${v(lato)}-t*dot(${v(lato)},t)), N=cross(t,L)*${su.toFixed(1)}; A=atan(dot(q,L),dot(q,N)); } s+=l; } return vec2(S,A); }\n` + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  { vec2 sa=sulCorpo(vO); float capo=smoothstep(${testa.toFixed(2)}-.8,${testa.toFixed(2)}+.4,sa.x); vec2 g=mix(vec2(sa.x/.46,sa.y*5.0930),vO.xz*3.2,step(.5,capo)), ab=vec2(g.x+g.y,g.x-g.y), id=floor(ab), f=fract(ab)-.5; vec2 fa=abs(f)*2.; float ee=pow(fa.x*fa.x*fa.x+fa.y*fa.y*fa.y,.3333), fz=smoothstep(.55,.12,length(fwidth(ab))), h=smoothstep(1.10,.35,ee)*(.72+.42*(f.x+f.y+.3))+.16*smoothstep(.10,.0,abs(f.x-f.y))*smoothstep(.9,.4,ee);
    vec2 ce=vec2((id.x+id.y+1.)*.23,(id.x-id.y)*.09817); float ca=h21(id+7.3), A=abs(ce.y), n=vn(ce*vec2(1.3,2.1)+3.); float q=ce.x/5.4, dx=(fract(q)-.5)*5.4, dz=(fract(q+.5)-.5)*5.4; float d1=length(vec2(dx/1.75,A/1.25))+(n-.5)*.55, d2=length(vec2(dz/.80,(A-1.62)/.42))+(n-.5)*.35;
    vec3 c=mix(vec3(.235,.150,.050),vec3(.400,.265,.090),clamp(n*1.3-.1,0.,1.)); c=mix(c,vec3(.62,.47,.20),smoothstep(1.34,1.14,d1)); c=mix(c,vec3(.030,.018,.010),smoothstep(1.10,1.00,d1)); c=mix(c,vec3(.17,.095,.035),smoothstep(.62,.35,d1)); c=mix(c,vec3(.030,.018,.010),smoothstep(1.05,.95,d2)); c=mix(c,vec3(.66,.36,.08),smoothstep(.58,.48,d2)); c=mix(c,vec3(.66,.55,.30),smoothstep(2.05,2.45,A)*.92);
    c=mix(c,diffuseColor.rgb*1.05,capo); c*=(.78+.40*ca)*mix(1.,.34+.80*h,.35+.65*fz); diffuseColor.rgb=c; altS=h*.055*fz; }`).replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n { vec3 dx=dFdx(-vViewPosition), dy=dFdy(-vViewPosition); vec3 r1=cross(dy,normal), r2=cross(normal,dx); float de=dot(dx,r1); vec3 gr=sign(de)*(dFdx(altS)*r1+dFdy(altS)*r2)*smoothstep(60.,14.,length(vViewPosition)); normal=normalize(abs(de)*normal-gr); }'); }; m.customProgramCacheKey = () => 'boa' + n + lato + testa; return m; };
const pelleBoa = (g, m) => { g.traverse(o => { if (o.isMesh && o.geometry.attributes.color && Math.abs(o.userData.g.r - 0.38) < 0.06) o.material = m; }); return g; };
const CORPO = Array.from({ length: 15 }, (_, i) => { const x = -27 + 54 * i / 14; return [x, -0.62 - 0.016 * Math.max(0, Math.abs(x) - 14) ** 2, -2.0 * Math.sin(x * 0.13)]; }), CODA = [[-16, -2.2, -4], [-9, -0.55, -2], [-1.5, -0.45, -0.6], [2.5, -0.25, -0.75], [6, 0.1, -0.8], [9, 0.7, -0.1], [11.5, 1.6, 0.6], [13.2, 3.0, 1.5], [14.2, 4.6, 2.2], [13.4, 7.2, 2.8]], COLLO = [[0, -2.4, -9], [0, 0.4, -5.4], [0, 2.4, -4.1], [0, 4.4, -2.8], [0, 6.2, -1.9], [0, 7.6, -1.0], [0, 8.5, 0.2], [0, 8.8, 1.6], [0, 8.6, 3.0]];

// ---------- the vesicle ----------
// a film of fats, two layers thin: the light runs along its edge, little heads all over it
const vescicaM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, fog: false, uniforms: { uT: timeU, uP: { value: 0 }, tNz: rumoreU }, vertexShader: 'uniform float uT,uP; varying vec3 vN,vP; varying float vF; void main(){ float w=.030*sin(position.y*4.+uT*2.6)+.026*sin(position.x*5.-uT*2.1)+.018*sin(position.z*7.+uT*3.3); vec3 p=position*(1.+w*(1.+uP)+uP*.55); vec4 q=modelMatrix*vec4(p,1.); vN=normalize(mat3(modelMatrix)*position); vP=position; vec3 v=normalize(cameraPosition-q.xyz); vF=pow(1.-abs(dot(vN,v)),2.3); gl_Position=projectionMatrix*viewMatrix*q; }',
  fragmentShader: 'uniform float uT,uP; varying vec3 vN,vP; varying float vF;\n' + NOISE + `void main(){ float th=acos(clamp(vP.y,-1.,1.)), ph=atan(vP.z,vP.x), n=max(1.,floor(46.*sin(th))); vec2 g=vec2(ph/6.2832*n,th*14.6); g.x+=.5*mod(floor(g.y),2.); vec2 c=fract(g)-.5; float te=smoothstep(.42,.22,length(c)); if(uP>.001 && vn(vP.xz*3.+vP.y*2.)<uP*1.15) discard;
  vec3 ir=.60+.40*cos(6.2832*(vF*1.3+vP.y*.4+uT*.08+vec3(0.,.36,.66))), k=mix(vec3(.55,.95,.80),ir,.55); float a=.05+.72*vF+te*(.05+.30*vF); gl_FragColor=vec4(k*(.75+.55*te),a*(1.-uP*.6));\n#include <colorspace_fragment>\n}` });
const RV = 4.7, sferaG = new THREE.SphereGeometry(1, 40, 28);
export const VESCICA = 752;
aggiungi('vescicola', 26, function* (grp, items, s0, v, extras) { const L = 6, a = new THREE.Object3D(); items.push({ kind: 'ramp', m: a, s: s0 + 2, u: 0, L, H: 0.24, W: 23, glide: true, tipo: 'vescicola' }); yield;
  // millet scattered in the air along the way, where the vesicle floats
  if (extras?.makeMillet) for (let j = 0; j < 9; j++) { const t = 0.75 + j * 0.42, s = s0 + 8 + 38 * t, u = 5.2 * Math.sin(j * 0.95 + 0.6), h = 4.9 - 0.42 * j + 0.5 * Math.sin(j * 1.7); if (h < 1.5) break; const m = extras.makeMillet(), p = worldAt(s, u); m.position.set(p.x, roadY(s) + h, p.z); grp.add(m); items.push({ kind: 'millet', m, s, u, air: h }); } });

let G = null, X = null, T = 0; const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), P1 = V3(), SC = V3();
export function saltiPosa(radice, D) {
  G = new THREE.Group(); radice.add(G); X = { n: 0, ult: -9, pop: 0, dentro: false };
  { const r = rng(17), n = BOLLE.length, seme = new Float32Array(n * 3), dome = new THREE.SphereGeometry(1, isMobile ? 26 : 36, isMobile ? 9 : 13, 0, Math.PI * 2, 0, Math.PI / 2), disco = new THREE.CircleGeometry(1, 40).rotateX(-Math.PI / 2); X.aS = new THREE.InstancedBufferAttribute(seme, 3).setUsage(THREE.DynamicDrawUsage); for (const g of [dome, disco]) g.setAttribute('aS', X.aS);
    X.domi = new THREE.InstancedMesh(dome, bollaM, n); X.pozze = new THREE.InstancedMesh(disco, pozzaM, n); X.bolle = BOLLE.map(([s, u], i) => { const p = worldAt(s, u), y = roadY(s) + 0.05; Q.setFromEuler(E.set(-sl(s), hAt(s), 0, 'YXZ')); X.domi.setMatrixAt(i, M.compose(P1.set(p.x, y - 0.05, p.z), Q, SC.set(1, 1, 1))); X.pozze.setMatrixAt(i, M.compose(P1, Q, SC.set(RB * 1.55, 1, RB * 1.45))); X.pozze.position.y = 0.05; seme[i * 3 + 2] = r() * 6.28; return { s, u, x: p.x, y, z: p.z, e: 0.2, b: 0, t: -1, f: r() * 6.28, da: 5 + r() * 20 }; });
    for (const m of [X.domi, X.pozze]) { m.frustumCulled = false; m.receiveShadow = true; m.userData.keep = true; G.add(m); } X.domi.castShadow = !isMobile; }
  X.vesc = new THREE.Mesh(sferaG, vescicaM); X.vesc.renderOrder = 7; X.vesc.frustumCulled = false; G.add(X.vesc);
  // Titanoboa: three turns of her body across the road, the tail in the grass, the head at the edge that watches
  const sta = (o, s, u, y, ry) => { const p = worldAt(s, u); o.position.set(p.x, y, p.z); o.rotation.set(-sl(s) * 0, hAt(s) + ry, 0); G.add(o); return o; };
  const pelle = squame(CORPO, [0, 0, 1], -1); X.boa = BOA.map((s, i) => ({ s, k: 9, g: sta(pelleBoa(build(D.boa), pelle), s, FASE[i], roadY(s), 0) })); X.testa = sta(pelleBoa(build(D.boa_testa), squame(COLLO, [1, 0, 0], 1, 15.5)), BOA[2] + 9, 13.6, roadY(BOA[2] + 9), Math.PI + 0.35); X.coda = sta(pelleBoa(build(D.boa_coda), squame(CODA, [0, 0, 1], -1)), BOA[0] + 11, -27, roadY(BOA[0] + 11) + 0.9, 0); X.coda.scale.setScalar(0.92);
  G.traverse(o => { if (o.isMesh) o.userData.keep = true; }); }
export function saltiVia() { if (G) for (const m of [X.domi, X.pozze]) { m.geometry.dispose(); m.dispose(); } G = X = null; }

export function saltiTick(dt, st, bots, corre, fai) {
  if (!X) return; T += dt; const s = st.s, aTerra = !st.glide && !st.fly, vista = (a, b, prima = 330, dopo = 30) => s > a - prima && s < b + dopo;
  // --- the mud: it swells as we come near; what is not under the kart bursts just before
  const mud = X.domi.visible = X.pozze.visible = vista(BOLLE[0][0], BOLLE.at(-1)[0], 300, 20); if (mud) { const A = X.aS.array; X.bolle.forEach((o, i) => { const d = o.s - s, vuole = d < 82 && d > -4 ? 1 : 0.24 + 0.12 * Math.sin(T * 1.3 + o.f);
      if (o.t >= 0) { o.t += dt; o.b = Math.min(1, o.t / 0.42); if (o.t > 0.75) { o.e = 0; o.b = 0; } if (o.t > 1.5) o.t = -1; } else o.e += (vuole - o.e) * (1 - Math.exp(-dt * 2.6));
      const scoppia = () => { o.t = 0; o.b = 0.001; fai.zolle(P1.set(o.x, o.y + HB * o.e * 0.7, o.z), 6); };
      if (o.t < 0 && o.e > 0.45) { if (corre && aTerra && Math.abs(d) < RB * 0.8 && Math.abs(st.u - o.u) < RB + 0.5 && (st.air ? st.hopV <= 0 && st.hopY <= HB * o.e + 0.2 : s > o.s - RB * 0.75)) { const n = X.n = T - X.ult < 2.2 ? X.n + 1 : 1; X.ult = T; const h = HB * o.e * 0.8; scoppia(); fai.bolla(h, 7.6, n); }
        else { for (const b of bots) if (b.on && !(b.hy > HB) && Math.abs(b.s - o.s) < RB * 0.6 && Math.abs(b.u - o.u) < RB) { b.ry = HB * 0.7; b.rv = 8.4; scoppia(); break; } if (o.t < 0 && corre && d < o.da && d > 0 && Math.abs(st.u - o.u) > RB + 1.4) { scoppia(); fai.blop(d); } } }
      A[i * 3] = o.e; A[i * 3 + 1] = o.b; }); X.aS.needsUpdate = true; }
  // --- the vesicle: it waits on the road, slides over to the kart, swallows it; then it is around the kart until it touches the ground
  { const v = X.vesc, U = vescicaM.uniforms, d = VESCICA + 7 - s; if (st.bolla) { X.dentro = true; X.pop = 0; const p = worldAt(s, st.u); v.position.set(p.x, st.y + (st.hopY || 0) + 1.55, p.z); v.scale.setScalar(RV); U.uP.value = 0; v.visible = true; }
    else if (X.dentro) { X.pop += dt / 0.34; U.uP.value = Math.min(1, X.pop); v.visible = X.pop < 1; if (X.pop >= 1) X.dentro = false; const p = worldAt(s, st.u); v.position.set(p.x, st.y + 1.55, p.z); }
    else { v.visible = d > -1 && d < 300; if (v.visible) { U.uP.value = 0; const k = sstep(70, 8, d), u = st.u * k + (1 - k) * 2.5 * Math.sin(T * 0.7), p = worldAt(VESCICA + 7, u); v.position.set(p.x, roadY(VESCICA + 7) + RV * 0.86 + 0.25 * Math.sin(T * 1.9), p.z); v.scale.setScalar(RV * (1 + 0.04 * Math.sin(T * 2.3))); } } }
  // --- Titanoboa
  const boa = vista(BOA[0], BOA[2], 260, 46); for (const o of [...X.boa.map(b => b.g), X.testa, X.coda]) o.visible = boa; if (!boa) return;
  X.boa.forEach((o, i) => { o.k += dt; const q = Math.exp(-4.4 * o.k), c = Math.cos(18 * o.k), g = o.g, p = worldAt(o.s, FASE[i] + 0.5 * Math.sin(T * 0.45 + i * 1.4)); g.position.set(p.x, roadY(o.s) - 0.42 * q * c + 0.10 * Math.sin(T * 1.5 + i * 1.9), p.z); g.scale.set(1, 1 - 0.16 * q * c, 1 + 0.10 * q * c);
    const spinta = (a, gr) => i < 2 ? clamp(gr / 2 * (curvaBoa(i + 1, a.u) - a.s) / Math.max(a.v, 20), gr * 0.22, gr * 0.60) : gr * 0.70;
    const qs = curvaBoa(i, st.u); if (corre && aTerra && o.k > 0.3 && Math.abs(s - qs) < 2.1 && Math.abs(st.u) < 15 && (st.air ? st.hopV <= 0 && st.hopY <= HS + 0.25 : s > qs - 1.9)) { const n = X.n = T - X.ult < 2 ? X.n + 1 : 1; X.ult = T; o.k = 0; fai.serpente(HS, spinta(st, 14), n, i === 2); }
    for (const b of bots) if (b.on && !(b.hy > HS + 0.1) && Math.abs(b.s - curvaBoa(i, b.u)) < 1.7 && o.k > 0.12) { b.ry = HS; b.rv = spinta(b, 20); o.k = Math.min(o.k, 0.05); } });
  { const g = X.testa, d = g.userData, P = d.parts, da = BOA[2] + 9 - s, scossa = Math.exp(-3 * Math.min(...X.boa.map(o => o.k))), w = worldAt(BOA[2] + 9, 13.6 + 0.9 * Math.sin(T * 0.8)), aperta = sstep(46, 22, da) * (0.35 + 0.12 * Math.sin(T * 5)) + 0.45 * scossa; g.position.set(w.x, roadY(BOA[2] + 9) + 0.35 * Math.sin(T * 0.9) + 0.9 * scossa, w.z); g.rotation.set(0.05 * Math.sin(T * 1.1) - 0.16 * scossa, hAt(BOA[2] + 9) + Math.PI + 0.35 + clamp(Math.atan2(13.6 - st.u, Math.max(da, 7)), -0.2, 0.75) * 0.6, 0.05 * Math.sin(T * 0.7)); P.mandibola.rotation.x = 0.75 * aperta; const l = Math.sin(T * 2.3) > 0.1 ? 0.8 + 0.3 * Math.sin(T * 34) : 0.05; P.lingua.scale.z = l; }
  X.coda.rotation.set(0.07 * Math.sin(T * 1.7), hAt(BOA[0] + 11) + 0.12 * Math.sin(T * 1.2), 0.05 * Math.sin(T * 2.1));
}
