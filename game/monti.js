// The mountains on the horizon of the two warm courses: for the island a green volcano worn into sharp ribs and deep gullies, with
// thin waterfalls and mist on its sides; for the coast bare domes of granite that come up out of the woods. Each is one height
// field, looked at from the sea side (-z), made the first time it is seen. At night the villages at their feet light up.
import * as THREE from 'three';
import { GFX, clamp, crinale, isMobile, lerp, rumoreU, sstep, vnoise } from './core.js';
import { M4, NOISE, merge, timeU } from './strade.js';
import { semeDi } from './lesto.js';
// ---------- boe.js ----------
// The buoys that mark the lane where the road goes through the sea.


// ---------- buoys along the lane ----------
export const { buoy, buoyMat } = (() => {
const paintB = [0xf4552f, 0xfff6e6];
const buoy = merge([[new THREE.SphereGeometry(0.42, 14, 10), M4(0, 0.12, 0, 0, 0, 0, 1, 0.82, 1), paintB[0]], [new THREE.CylinderGeometry(0.425, 0.425, 0.16, 14), M4(0, 0.13, 0), paintB[1]], [new THREE.CylinderGeometry(0.10, 0.16, 0.42, 8), M4(0, 0.58, 0), paintB[1]], [new THREE.SphereGeometry(0.11, 8, 6), M4(0, 0.82, 0), 0xffc93c]]);
const buoyMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.38 });
buoyMat.onBeforeCompile = sh => { sh.uniforms.uT = timeU; sh.vertexShader = 'uniform float uT;\n' + sh.vertexShader.replace('#include <begin_vertex>', `vec3 transformed=position; { float f=instanceMatrix[3].x*.7+instanceMatrix[3].z*.9, a=.14*sin(uT*1.5+f), b=.12*sin(uT*1.15+f*1.7); transformed.x+=transformed.y*a; transformed.z+=transformed.y*b; transformed.y+=.09*sin(uT*1.8+f)-.02; }`); };
return { buoy, buoyMat }; })();

const LOW = GFX === 'risparmio';
// a height field over [-X, X] x [-Z, Z]; om: how much sky each point sees (gullies are dark, crests light)
function campo(X, Z, quota) { const nx = LOW ? 120 : isMobile ? 176 : 260, nz = LOW ? 34 : isMobile ? 50 : 72, w = nx + 1, y = new Float32Array(w * (nz + 1)), p = [], om = [], ix = []; for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++) y[j * w + i] = quota((i / nx * 2 - 1) * X, (j / nz * 2 - 1) * Z);
  const q = (i, j) => y[clamp(j, 0, nz) * w + clamp(i, 0, nx)]; for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++) { const h = q(i, j); let m = 0; for (const [a, b] of [[2, 0], [-2, 0], [0, 2], [0, -2], [4, 1], [-4, -1], [2, 3], [-2, -3]]) m += q(i + a, j + b); p.push((i / nx * 2 - 1) * X, h, (j / nz * 2 - 1) * Z); om.push(clamp(0.80 + (h - m / 8) * 0.030, 0.30, 1.25)); }
  for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const a = j * w + i; if (Math.max(y[a], y[a + 1], y[a + w], y[a + w + 1]) > -2.5) ix.push(a, a + w, a + 1, a + 1, a + w, a + w + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('om', new THREE.Float32BufferAttribute(om, 1)); g.setIndex(ix); g.computeVertexNormals(); return g; }
const somma = (a, b, k = 5) => a <= 0 ? b : b <= 0 ? a : Math.pow(Math.pow(a, k) + Math.pow(b, k), 1 / k);

// x, z, height, radius, how sharp, how deep the gullies
const CIME = [[70, 60, 330, 400, 1.75, 0.46], [-235, 40, 236, 330, 1.95, 0.50], [375, 60, 190, 340, 1.8, 0.46], [-525, 40, 136, 330, 1.6, 0.42], [655, 50, 100, 310, 1.6, 0.40], [-790, 40, 66, 250, 1.5, 0.36], [215, -90, 150, 230, 1.6, 0.44], [-75, -120, 124, 220, 1.5, 0.44], [-370, -100, 92, 190, 1.5, 0.40]];
const isolaAlta = (X, Z) => { let y = 0; CIME.forEach(([cx, cz, H, R, e, f], k) => { const dx = X - cx + 24 * vnoise(Z * 0.011 + k * 3, X * 0.004), dz = (Z - cz) * 1.12, d = Math.hypot(dx, dz) / R; if (d >= 1) return; const a = Math.atan2(dz, dx), t = 1 - d, co = crinale(Math.cos(a) * 2.5 + k * 3.1 + 5, Math.sin(a) * 2.5 + k * 1.7 + 2 + d * 0.5, 4);
    let h = 0.24 * t + 0.76 * Math.pow(t, e); if (k === 0) h = h * 0.86 + 0.14 * sstep(0.170, 0.060, d + 0.035 * vnoise(a * 1.7, 4)); h *= 1 - f * clamp(1.25 - co * 1.5, 0, 1) * Math.sin(Math.PI * clamp(0.02 + d * 1.05, 0, 1)); y = somma(y, H * h); });
  return y <= 0.01 ? -4 : y + 24 * (crinale(X * 0.013 + 7, Z * 0.013, 4) - 0.42) * sstep(4, 70, y) - 1.5; };
// x, z, height, half width, half depth, how square the shoulders are
const CUPOLE = [[95, 20, 318, 158, 150, 2.5], [-138, -20, 176, 196, 150, 2.2], [-410, 70, 246, 236, 170, 1.45], [452, 50, 168, 214, 160, 2.3], [735, 60, 124, 240, 170, 1.8], [-745, 60, 138, 270, 170, 1.8], [282, -40, 92, 130, 120, 2.0]];
const cupole = (X, Z) => { const riva = sstep(-300, -170, Z + 34 * vnoise(X * 0.006, 8)) * sstep(960, 760, Math.abs(X)); let y = riva * (30 + 62 * crinale(X * 0.0045 + 3, Z * 0.006 + 1, 4)) * sstep(-300, 20, Z); CUPOLE.forEach(([cx, cz, H, rx, rz, e], k) => { const dx = (X - cx) / rx, dz = (Z - cz) / rz, d = Math.hypot(dx, dz) * (1 + 0.07 * vnoise(Math.atan2(dz, dx) * 1.3 + k * 4, k)); if (d < 1) y = somma(y, H * Math.pow(1 - Math.pow(d, e), 0.66) * (1 + 0.030 * vnoise(X * 0.03 + k, Z * 0.03)), 6); });
  return y < 0.5 ? -4 : y + 9 * (crinale(X * 0.02 + 2, Z * 0.02, 3) - 0.45) * sstep(4, 40, y) - 1.5; };

const materia = (luci, H, granito) => new THREE.ShaderMaterial({ uniforms: { tNz: rumoreU, ...luci, uT: timeU, uH: { value: H }, uFa: { value: 1 }, uVi: { value: 0 } }, fog: false, transparent: true, vertexShader: 'attribute float om; varying vec3 vN,vL; varying float vO; void main(){ vL=position; vO=om; vN=mat3(modelMatrix)*normal; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: 'uniform vec3 uSd,uSc,uAm,uHz2; uniform float uNt,uH,uFa,uVi,uT; varying vec3 vN,vL; varying float vO;\n' + NOISE + `void main(){ vec3 n0=normalize(vN), n=n0; float h=clamp(vL.y/uH,0.,1.), x=vL.x, y=vL.y, z=vL.z;
    float a=vn(vec2(x*.030+z*.012,y*.012+3.)), b=vn(vec2(x*.085-z*.03,y*.030)), c=vn(vec2(x*.24+z*.17,y*.19)), d=vn(vec2(x*.62-z*.3,y*.55+5.)), st=1.-clamp(n0.y,0.,1.);
    n=normalize(n+vec3((b-.5)*.8+(c-.5)*.5,(c-.5)*.35,(vn(vec2(z*.07+9.,y*.03+x*.02))-.5)*.7+(d-.5)*.35));
    float cr=c*.55+d*.45; vec3 bosco=mix(vec3(.018,.050,.016),vec3(.095,.170,.038),cr*(.55+.75*a))${granito ? '' : '*1.55'}; bosco=mix(bosco,vec3(.150,.185,.055)*(.7+.5*c)${granito ? '' : '*1.35'},smoothstep(.52,.80,a*.6+n0.y*.45)*.7);
    ${granito ? `float vena=vn(vec2(x*.11+z*.09,y*.006)), riga=vn(vec2(x*.34+z*.2,y*.010+2.)); vec3 roccia=mix(vec3(.150,.135,.125),vec3(.400,.365,.330),vena*.7+c*.35)*(.62+.55*riga); float nuda=smoothstep(.40,.60,st+(b-.5)*.30+(a-.5)*.22)*smoothstep(.03,.12,h);`
      : `float strato=vn(vec2(x*.05+z*.05,y*.16+a*2.)), riga=vn(vec2(x*.30+z*.2,y*.020)); vec3 roccia=mix(vec3(.060,.055,.055),vec3(.215,.190,.165),strato*.6+c*.4)*(.70+.5*riga); float nuda=smoothstep(.60,.80,st+(b-.5)*.42+(a-.5)*.25+.10*h)*smoothstep(.10,.30,h)*.88;`}
    vec3 col=mix(bosco,roccia,nuda); col=mix(col,vec3(.60,.53,.40),smoothstep(4.6,2.8,y+(c-.5)*1.5));
    float so=max(dot(n,uSd),0.), om=clamp(vO,0.,1.3); col*=uAm*(.35+.65*om)+uSc*so*smoothstep(.25,.95,om)*1.15; col+=vec3(1.,.93,.70)*uSc*pow(max(0.,dot(n0,uSd)),2.)*.010*om;
    ${granito ? '' : `for(int i=0;i<3;i++){ float fi=float(i), xc=vec3(-52.,158.,-262.)[i]+1.6*sin(y*.06+fi*2.), top=vec3(.52,.36,.44)[i]*uH, giu=top-vec3(78.,60.,66.)[i], w=smoothstep(1.7+(top-y)*.012,.4,abs(x-xc))*smoothstep(top,top-5.,y)*smoothstep(giu,giu+8.,y), sp=smoothstep(15.,3.,length(vec2(x-xc,(y-giu)*1.5))); col=mix(col,(uAm+uSc*.42)*vec3(.92,.97,1.),max(w*(.50+.4*vn(vec2(x*.5,y*.10+uT*.9))),sp*.35)); }`}
    float cel=h21(floor(vec2(x*.10,y*.16+z*.05))), lu=step(${granito ? '.80' : '.90'},cel)*smoothstep(.24,.06,length((fract(vec2(x*.10,y*.16+z*.05))-.5)*vec2(1.,.7)))*smoothstep(${granito ? '64.,10.' : '30.,8.'},y)*smoothstep(3.,6.,y)*uNt; 
    float neb=smoothstep(.50,.78,vn(vec2(x*.0065+uT*.006,y*.016-uT*.002))*.75+vn(vec2(x*.022-uT*.010,y*.045))*.25)*smoothstep(${granito ? '.10,.26,h)*smoothstep(.62,.40,h' : '.30,.46,h)*smoothstep(.86,.62,h'}); col=mix(col,mix(uHz2,uAm*1.1+uSc*.55,.5),neb*.58);
    float hz=mix(${granito ? '.84,.26' : '.74,.15'},smoothstep(0.,.60,h)); hz*=1.-.62*uVi; float sera=clamp((uHz2.r-uHz2.b)*4.,0.,1.); vec3 aria=mix(uHz2,vec3(dot(uHz2,vec3(.34)))*vec3(1.03,.98,1.05),.45*sera)*(1.+.16*sera); col=mix(col,aria,hz)+vec3(1.,.70,.34)*lu*1.5; gl_FragColor=vec4(col,uFa);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}` });
const mesh = (g, m) => { const o = new THREE.Mesh(g, m); o.frustumCulled = false; o.renderOrder = -2; return o; };
export const monteIsola = luci => mesh(campo(960, 330, isolaAlta), materia(luci, 330, false));
export const monteCosta = luci => mesh(campo(1000, 330, cupole), materia(luci, 320, true));

// ---------- the stacks of rock in the warm sea: straight up out of the water, hollowed by the waves at the foot, streaked by the rain, with the jungle on top and hanging from the ledges. One unit wide and high ----------
const FIANCO = [[0.90, -0.12], [0.85, -0.02], [0.83, 0.035], [0.97, 0.075], [1.0, 0.16], [0.97, 0.30], [0.93, 0.44], [0.88, 0.58], [0.80, 0.70], [0.68, 0.80], [0.52, 0.89], [0.30, 0.965], [0.001, 1.0]];
const isolotto = k => { const NA = LOW ? 24 : isMobile ? 34 : 48, NV = LOW ? 12 : isMobile ? 18 : 26, p = [], ix = []; for (let j = 0; j <= NV; j++) { const t = j / NV * (FIANCO.length - 1), i0 = Math.min(FIANCO.length - 2, Math.floor(t)), f = t - i0, R = lerp(FIANCO[i0][0], FIANCO[i0 + 1][0], f), Y = lerp(FIANCO[i0][1], FIANCO[i0 + 1][1], f);
    for (let i = 0; i <= NA; i++) { const a = (i % NA) / NA * 2 * Math.PI, c = Math.cos(a), s = Math.sin(a), su = sstep(1, 0.55, Y), q = R * (0.82 + 0.24 * vnoise(c * 1.2 + k * 7, s * 1.2) + 0.12 * vnoise(c * 2.9 + k * 3, s * 2.9 + Y * 1.4) + 0.10 * (crinale(c * 4.2 + k * 5, s * 4.2 + Y * 0.5, 3) - 0.45) * su), x = c * q, z = s * q; p.push(x, Y <= 0.05 ? Y : Y * (0.74 + 0.42 * vnoise(x * 1.5 + k * 11, z * 1.5) + 0.12 * vnoise(x * 5 + k, z * 5)), z); if (i && j) { const w = NA + 1, o = (j - 1) * w + i - 1; ix.push(o, o + w, o + 1, o + 1, o + w, o + w + 1); } } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.computeVertexNormals(); const n = g.attributes.normal; for (let j = 0; j <= NV; j++) { const o = j * (NA + 1), q = o + NA, m = [0, 1, 2].map(e => n.array[o * 3 + e] + n.array[q * 3 + e]), l = Math.hypot(...m) || 1; for (const e of [o, q]) n.setXYZ(e, m[0] / l, m[1] / l, m[2] / l); } return g; };
export const isolotti = [1, 2, 3].map(isolotto);
export const isolottoM = new THREE.MeshStandardMaterial({ roughness: 0.92 }); isolottoM.onBeforeCompile = sh => { sh.uniforms.tNz = rumoreU; sh.uniforms.uT = timeU; sh.vertexShader = 'varying vec3 vMw,vMn;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n mat4 mim=modelMatrix;\n#ifdef USE_INSTANCING\n mim=modelMatrix*instanceMatrix;\n#endif\n vMw=(mim*vec4(position,1.)).xyz; vMn=mat3(mim)*(normal/vec3(dot(mim[0].xyz,mim[0].xyz),dot(mim[1].xyz,mim[1].xyz),dot(mim[2].xyz,mim[2].xyz)));');
  sh.fragmentShader = 'uniform float uT; varying vec3 vMw,vMn;\n' + NOISE + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
    vec3 mn=normalize(vMn), P=vMw; float st=1.-clamp(mn.y,0.,1.), a=vn(P.xz*.045+P.y*.02), b=vn(vec2((P.x+P.z)*.11,P.y*.055)), c=vn(vec2((P.x-P.z)*.33,P.y*.27)), d=vn(P.xz*.85+P.y*.75), riga=vn(vec2((P.x+P.z*.7)*.50,P.y*.016)), ver=smoothstep(.64,.50,st+(b-.5)*.62+(c-.5)*.30-.10*smoothstep(.5,.8,a))*smoothstep(3.,8.,P.y+(c-.5)*5.);
    vec3 pie=mix(vec3(.23,.205,.185),vec3(.60,.545,.475),b*.5+c*.5)*(.60+.62*riga); pie=mix(pie,vec3(.47,.29,.16)*(.7+.5*c),smoothstep(.58,.80,vn(vec2((P.x-P.z)*.17+4.,P.y*.030)))*.55); pie*=mix(.30,1.,smoothstep(.5,3.4,P.y+(c-.5)*1.4));
    vec3 bos=mix(vec3(.022,.060,.016),vec3(.120,.205,.045),d*.62+c*.38)*(.75+.6*a); diffuseColor.rgb=mix(pie,bos,ver); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.92,.94),smoothstep(.62,.18,P.y+.22*sin(uT*.9+P.x*.12+P.z*.09)+(d-.5)*.35)*.85);
    mn=normalize(mn+(vec3(vn(P.zy*.62+3.),d,vn(P.xy*.62+8.))-.5)*mix(.75,1.5,ver));`).replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n normal=normalize((viewMatrix*vec4(mn,0.)).xyz);'); }; isolottoM.customProgramCacheKey = () => 'isolotto';
semeDi(92, () => materia({}, 330, false));
