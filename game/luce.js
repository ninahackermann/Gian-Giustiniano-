// The light that comes from the whole sky. It used to be read from a blurred picture of the sky at every point of the screen, three times: on a phone that was a fifth of all the work.
// Here nine numbers per colour tell how much light reaches a surface from each side (that is all a dull surface can tell apart). They are read from the same blurred picture whenever it changes, and what is glossy still mirrors the picture itself
import * as THREE from 'three';
import { renderer, scene } from './core.js';

const SC = THREE.ShaderChunk, cambia = (nome, a, b) => { if (!SC[nome].includes(a)) { console.warn('luce: ' + nome); return false; } SC[nome] = SC[nome].replace(a, b); return true; };
export const luceOk = cambia('lights_fragment_begin', 'irradiance += getLightProbeIrradiance( lightProbe, geometryNormal );', '')
  && cambia('lights_fragment_maps', 'iblIrradiance += getIBLIrradiance( geometryNormal );', '#ifdef USE_LIGHT_PROBES\n iblIrradiance += getLightProbeIrradiance( lightProbe, geometryNormal );\n#else\n iblIrradiance += getIBLIrradiance( geometryNormal );\n#endif')
  && cambia('lights_fragment_maps', 'radiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );', `#ifdef USE_LIGHT_PROBES
 if ( material.roughness > .6 ) radiance += RECIPROCAL_PI * getLightProbeIrradiance( lightProbe, normalize( mix( reflect( - geometryViewDir, geometryNormal ), geometryNormal, material.roughness * material.roughness ) ) ); else
#endif
 radiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );`);

// leaves: a dull thing with nothing to mirror, drawn many times one over the other. Only the light that spreads is worked out for them
cambia('lights_physical_pars_fragment', 'reflectedLight.directSpecular += irradiance * BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );', '#ifndef FOGLIA\n reflectedLight.directSpecular += irradiance * BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );\n#endif');
cambia('lights_physical_pars_fragment', 'vec3 singleScattering = vec3( 0.0 );', '#ifdef FOGLIA\n reflectedLight.indirectDiffuse += irradiance * RECIPROCAL_PI * ( material.diffuseColor + .03 ); return;\n#endif\n vec3 singleScattering = vec3( 0.0 );');
cambia('lights_fragment_maps', '#ifdef USE_LIGHT_PROBES\n if ( material.roughness', '#ifndef FOGLIA\n#ifdef USE_LIGHT_PROBES\n if ( material.roughness'); cambia('lights_fragment_maps', ' radiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );', ' radiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );\n#endif');

// how the light is told by the nine numbers, for one direction (the same sums as in the shader)
const N = 64, base = (x, y, z) => [0.886227, 1.023328 * y, 1.023328 * z, 1.023328 * x, 0.858086 * x * y, 0.858086 * y * z, 0.743125 * z * z - 0.247708, 0.858086 * x * z, 0.429043 * (x * x - y * y)];
// the nine numbers that best agree with the light measured in 64 directions: a table worked out once
const TAV = (() => { const B = []; for (let i = 0; i < N; i++) { const y = 1 - (2 * i + 1) / N, r = Math.sqrt(1 - y * y), a = i * 2.39996323; B.push(base(Math.cos(a) * r, y, Math.sin(a) * r)); }
  const A = [...Array(9)].map((_, i) => [...Array(9)].map((_, j) => B.reduce((s, b) => s + b[i] * b[j], 0)).concat([...Array(9)].map((_, j) => +(i === j)))); for (let c = 0; c < 9; c++) { const p = A[c][c]; for (let j = 0; j < 18; j++) A[c][j] /= p; for (let r = 0; r < 9; r++) if (r !== c) { const k = A[r][c]; for (let j = 0; j < 18; j++) A[r][j] -= k * A[c][j]; } }
  return [...Array(9)].map((_, i) => B.map(b => b.reduce((s, v, j) => s + A[i][9 + j] * v, 0))); })();

const probe = new THREE.LightProbe(), META = [...Array(9)].map(() => new THREE.Vector3()), pronte = new WeakMap(); let rt = null, m = null, cam = null, q = null, attesa = 0, nota = null;
function misura(env) { // the light of the picture in the 64 directions, one point of a tiny image for each
  if (!rt) { rt = new THREE.WebGLRenderTarget(N, 1, { type: THREE.UnsignedByteType, depthBuffer: false, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter }); cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); q = new THREE.Scene(); }
  const h = env.image.height, mip = Math.log2(h) - 2; if (!m || m.userData.h !== h) { m?.dispose(); m = new THREE.ShaderMaterial({ uniforms: { envMap: { value: null } }, depthTest: false, depthWrite: false, toneMapped: false, defines: { ENVMAP_TYPE_CUBE_UV: '', CUBEUV_TEXEL_WIDTH: 1 / (3 * Math.max(2 ** mip, 112)), CUBEUV_TEXEL_HEIGHT: 1 / h, CUBEUV_MAX_MIP: mip.toFixed(1) }, vertexShader: 'void main(){ gl_Position=vec4(position.xy,0.,1.); }',
    fragmentShader: `uniform sampler2D envMap;\n#include <common>\n#include <cube_uv_reflection_fragment>\nvoid main(){ float i=floor(gl_FragCoord.x),y=1.-(2.*i+1.)/${N}.,r=sqrt(1.-y*y),a=i*2.39996323; gl_FragColor=vec4(sqrt(clamp(textureCubeUV(envMap,vec3(cos(a)*r,y,sin(a)*r),1.).rgb/4.,0.,1.)),1.); }` }); m.userData.h = h; q.clear(); const o = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m); o.frustumCulled = false; q.add(o); }
  m.uniforms.envMap.value = env; const T0 = renderer.getRenderTarget(), ac = renderer.autoClear; renderer.autoClear = false; renderer.setRenderTarget(rt); renderer.render(q, cam); renderer.setRenderTarget(T0); renderer.autoClear = ac; m.uniforms.envMap.value = null; }
const numeri = d => TAV.map(t => { let x = 0, y = 0, z = 0; for (let i = 0; i < N; i++) { const k = t[i] * 4 * Math.PI / 65025; x += k * d[i * 4] ** 2; y += k * d[i * 4 + 1] ** 2; z += k * d[i * 4 + 2] ** 2; } return new THREE.Vector3(x, y, z); });
// the picture of the sky has changed (or it is another one): subito = its numbers are needed now, before a start; otherwise they come a few frames later, and the light slides from the old ones to the new ones
export function luceNuova(subito = false) { const env = scene.environment; if (!luceOk || !env?.image?.height) return; if (!probe.parent) { scene.add(probe); subito = true; } misura(env); const mio = ++attesa, d = new Uint8Array(N * 4), ecco = () => { const L = numeri(d); pronte.set(env, L); if (scene.environment === env) { L.forEach((v, i) => META[i].copy(v)); nota = env; if (subito) probe.sh.coefficients.forEach((c, i) => c.copy(META[i])); } };
  if (subito || !renderer.readRenderTargetPixelsAsync) { renderer.readRenderTargetPixels(rt, 0, 0, N, 1, d); ecco(); } else renderer.readRenderTargetPixelsAsync(rt, 0, 0, N, 1, d).then(() => { if (mio === attesa || !pronte.has(env)) ecco(); }, () => {}); }
export function luceTick(dt) { if (!probe.parent) return; const env = scene.environment; if (env !== nota && env) { const L = pronte.get(env); if (L) { L.forEach((v, i) => META[i].copy(v)); nota = env; } else { nota = env; luceNuova(); } } const k = 1 - Math.exp(-dt * 5); probe.sh.coefficients.forEach((c, i) => c.lerp(META[i], k)); probe.intensity = scene.environmentIntensity; }
