// Real surfaces for buildings: plaster that has weathered, travertine in blocks, roof tiles, stained and lit like stone and not
// like plastic. The colours still come from the models; one small noise picture does the rest, seen from three sides.
import * as THREE from 'three';
import { rng, renderer } from './core.js';

export const grana = (() => { const N = 256, r = rng(77), lay = (n, seed) => { const q = rng(seed), g = Array.from({ length: n * n }, () => q()); return (x, y) => { const X = x / N * n, Y = y / N * n, i = Math.floor(X), j = Math.floor(Y), f = X - i, h = Y - j, u = f * f * (3 - 2 * f), v = h * h * (3 - 2 * h), a = (p, k) => g[((k % n) + n) % n * n + ((p % n) + n) % n]; return (a(i, j) * (1 - u) + a(i + 1, j) * u) * (1 - v) + (a(i, j + 1) * (1 - u) + a(i + 1, j + 1) * u) * v; }; };
  const A = [4, 9, 19, 41, 83].map((n, i) => lay(n, i + 1)), B = [5, 12, 27, 60, 121].map((n, i) => lay(n, i + 21)), S = [lay(64, 41), lay(128, 42)], d = new Uint8Array(N * N * 4);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const o = (y * N + x) * 4; let a = 0, b = 0, w = 0.5; A.forEach((f, i) => { a += f(x, y) * w; b += B[i](x, y) * w; w *= 0.55; }); d[o] = Math.min(255, a / 1.05 * 255); d[o + 1] = Math.min(255, b / 1.05 * 255); d[o + 2] = (S[0](x, y / 12) * 0.6 + S[1](x, y / 9) * 0.4) * 255; d[o + 3] = 90 + r() * 165; }
  const t = new THREE.DataTexture(d, N, N); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = Math.min(4, renderer.capabilities.getMaxAnisotropy()); t.needsUpdate = true; return t; })();
const U = { value: grana };
// kind: 'muro' plaster · 'pietra' stone · 'casa' the island houses (plaster, tiles and wood in one mesh) · 'verde' leaves · 'liscio' glass, enamel · 'marmo' carved stone without joints · 'mattone' old Roman brick
export function vero(m, kind, scale = 1) {
  const K = { muro: 0, pietra: 1, casa: 2, verde: 3, liscio: 4, marmo: 5, mattone: 6 }[kind];
  m.onBeforeCompile = sh => { sh.uniforms.uGr = U;
    sh.vertexShader = 'varying vec3 vLo, vLn;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
      { vec3 sc=vec3(length(modelMatrix[0].xyz),length(modelMatrix[1].xyz),length(modelMatrix[2].xyz));
      #ifdef USE_INSTANCING
        sc*=vec3(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz));
        vLo=position*sc+vec3(0.,0.,mod(instanceMatrix[3].x*.37+instanceMatrix[3].z*.73,40.)); vLn=normal;
      #else
        vLo=position*sc; vLn=normal;
      #endif
      }`);
    sh.fragmentShader = 'uniform sampler2D uGr; varying vec3 vLo, vLn; float vHt;\n' + sh.fragmentShader
      .replace('#include <color_fragment>', `#include <color_fragment>
      { vec3 n=normalize(vLn), w=pow(abs(n),vec3(4.)); w/=w.x+w.y+w.z; vec3 p=vLo*${(1 / scale).toFixed(3)};
        float up=smoothstep(.55,.9,n.y), side=1.-smoothstep(.3,.75,abs(n.y)); vec2 q=mix(p.xy,p.zy,step(abs(n.z),abs(n.x)));
        vec4 g1=texture2D(uGr,p.zy*.11)*w.x+texture2D(uGr,p.xz*.11)*w.y+texture2D(uGr,p.xy*.11)*w.z, g2=texture2D(uGr,p.zy*.47+.3)*w.x+texture2D(uGr,p.xz*.47+.3)*w.y+texture2D(uGr,p.xy*.47+.3)*w.z;
        float st=texture2D(uGr,vec2(q.x*.09,q.y*.028)).b*side, big=g1.r, fine=g2.g, gr=g2.a; vec3 c=diffuseColor.rgb; float lum=dot(c,vec3(.3,.59,.11)); vHt=fine*.5+gr*.12;
        float sat=max(c.r,max(c.g,c.b))-min(c.r,min(c.g,c.b));
        ${K === 0 ? `c=mix(vec3(lum),c,.80)*.82; c*=.74+.46*big; c=mix(c,c*vec3(.66,.60,.55),smoothstep(.52,.84,st)*.40); float pe=smoothstep(.60,.68,g1.g+.18*(1.-smoothstep(0.,7.,p.y))); c=mix(c,mix(vec3(.52,.47,.40),vec3(.46,.27,.19),smoothstep(.45,.6,g2.r)),pe*.62*side); c*=mix(.62,1.,smoothstep(0.,2.6,p.y+big*1.2)); vHt+=pe*-.5;` : ''}
        ${K === 1 ? `c=mix(vec3(lum),c,.66)*vec3(.84,.81,.765); float row=floor(q.y/.62), bx=q.x/1.35+.5*mod(row,2.); vec2 bl=vec2(abs(fract(bx)-.5),abs(fract(q.y/.62)-.5)); float nr=smoothstep(150.,50.,length(vViewPosition)), jn=max(smoothstep(.478,.5,bl.x),smoothstep(.455,.5,bl.y))*side*nr; float id=fract(sin(dot(vec2(floor(bx),row),vec2(12.99,78.2)))*437.5); c*=mix(1.,.90+.18*id,side*.8*nr); c*=.82+.32*big; c=mix(c,c*vec3(1.07,.98,.84),smoothstep(.4,.7,g1.g)*.5); c*=1.-jn*.30; c=mix(c,c*vec3(.66,.61,.55),smoothstep(.60,.92,st)*.34); c*=1.-.16*smoothstep(.56,.72,fine)*smoothstep(.4,.75,gr); c*=mix(.76,1.,smoothstep(0.,2.2,p.y+big)); vHt+=-jn*.8;` : ''}
        ${K === 5 ? `c=mix(vec3(lum),c,.82)*vec3(.87,.85,.805); c*=.86+.22*big; c=mix(c,c*vec3(1.05,.97,.84),smoothstep(.42,.72,g1.g)*.40); float po=smoothstep(.60,.74,texture2D(uGr,vec2(q.x*.42,q.y*1.9)).g)*smoothstep(.35,.7,gr); c*=1.-.10*po*side; c=mix(c,c*vec3(.72,.66,.58),smoothstep(.64,.94,st)*.24);
          float nr=smoothstep(170.,60.,length(vViewPosition)), fl=side*nr*smoothstep(.97,.995,max(abs(n.x),abs(n.z))), row=floor(q.y/.90), bx=q.x/2.2+.5*mod(row,2.), id=fract(sin(dot(vec2(floor(bx),row),vec2(12.99,78.2)))*437.5); vec2 bl=vec2(abs(fract(bx)-.5),abs(fract(q.y/.90)-.5)); float jn=max(smoothstep(.486,.5,bl.x),smoothstep(.468,.5,bl.y))*fl; /* (flat walls: great slabs, one on the other; what is round and carved has none) */
          c*=mix(1.,.94+.10*id,fl); c*=1.-.24*jn; c*=.95+.09*fine; c*=mix(.80,1.,smoothstep(0.,1.6,p.y+big)); vHt+=-po*.25*side-jn*.7;` : ''}
        ${K === 6 ? `c=mix(vec3(lum),c,.80)*vec3(.92,.90,.87); float row=floor(q.y/.30), bx=q.x/.78+.5*mod(row,2.)+.13*row; vec2 bl=vec2(abs(fract(bx)-.5),abs(fract(q.y/.30)-.5)); float nr=smoothstep(95.,30.,length(vViewPosition)), jn=max(smoothstep(.45,.5,bl.x),smoothstep(.36,.47,bl.y))*side*nr, id=fract(sin(dot(vec2(floor(bx),row),vec2(12.99,78.2)))*437.5); c*=mix(1.,.76+.44*id,side*nr*.85); c*=.66+.60*big; c=mix(c,vec3(lum)*vec3(1.02,.93,.80),smoothstep(.45,.75,g1.g)*.55); c=mix(c,c*1.35+.04,jn*.38); c=mix(c,vec3(.15,.125,.10),smoothstep(.62,.92,st)*.32); c*=1.-.30*smoothstep(.55,.75,fine)*smoothstep(.4,.75,gr); c*=mix(.66,1.,smoothstep(0.,3.,p.y+big*2.)); vHt+=-jn*.9;` : ''}
        ${K === 2 ? `float tile=step(1.35*c.b,c.r)*step(1.12*c.g,c.r)*smoothstep(.18,.4,n.y)*(1.-smoothstep(.97,.995,n.y)); vec2 td=normalize(vec2(-n.z,n.x)+1e-4); float tu=dot(p.xz,td)*3.4, tv=p.y*4.2/max(.35,sqrt(1.-n.y*n.y)); float rg=abs(fract(tu)-.5)*2., cs=fract(tv+.5*floor(mod(tu,2.))); vec3 pl=mix(vec3(lum),c,.74)*.86; pl*=.76+.42*big; pl=mix(pl,pl*vec3(.62,.57,.52),smoothstep(.50,.80,st)*.55*step(.25,lum)); pl*=mix(.68,1.,smoothstep(0.,1.4,p.y+big*.6));
          float tid=fract(sin(dot(floor(vec2(tu,tv)),vec2(12.99,78.2)))*437.5); vec3 tl=mix(vec3(.50,.24,.14),vec3(.63,.36,.22),tid)*(.62+.55*big)*(1.-.55*smoothstep(.45,1.,rg))*(1.-.4*smoothstep(.16,0.,cs)); c=mix(pl,tl,tile); vHt+=tile*((1.-rg*rg)*1.4);` : ''}
        ${K === 3 ? `c=mix(vec3(lum),c,.72)*vec3(.70,.72,.62); c*=.35+1.1*fine; c*=.6+.7*gr; vHt=fine*1.6+gr*.5; if (abs(dot(normalize(vNormal),normalize(vViewPosition)))<.62*texture2D(uGr,q*1.3).a*(.4+fine)) discard;` : ''}
        ${K === 4 ? `c=mix(vec3(lum),c,.85)*(.82+.24*big); vHt=0.;` : ''}
        diffuseColor.rgb=c; }`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n roughnessFactor=clamp(roughnessFactor+(vHt-.3)*.22,.05,1.);')
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
      { vec3 P=-vViewPosition, sx=dFdx(P), sy=dFdy(P); vec3 R1=cross(sy,normal), R2=cross(normal,sx); float de=dot(sx,R1); vec2 dh=vec2(dFdx(vHt),dFdy(vHt))*${K === 3 ? '.12' : '.045'}*smoothstep(70.,14.,length(P)); vec3 gg=sign(de)*(dh.x*R1+dh.y*R2); normal=normalize(abs(de)*normal-gg); }`)
      .replace('#include <opaque_fragment>', 'outgoingLight+=diffuseColor.rgb*.035;\n#include <opaque_fragment>'); };
  m.customProgramCacheKey = () => 'vero2_' + K + '_' + scale; return m;
}
