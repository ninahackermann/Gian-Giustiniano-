// The bending of space (the upside-down city, course 104). The game goes on thinking on a flat road: only the picture is bent, point by point, while it is drawn. The bend is tied to a
// straight piece of the course (a point and a direction) and can do three things, one after the other: the two sides rise and close into a tube (k), the road ahead turns round its own
// length like a corkscrew (t), the road folds up or down (e). Then everything is brought back to the plane of the kart, so that under the wheels the world is always level: the kart, the view, the
// shadows and the bumps do not know anything about it. In the other courses the switch is off and nothing changes.
import * as THREE from 'three';
import { renderer, pathAt, worldAt, roadY, clamp, sstep } from './core.js';

// what can be changed, in metres and radians, measured from the anchor: e = curvature of the fold (+ = up) along L metres · t = radians per metre of the corkscrew between t0 and t1, round an axis c metres
// over the road · k = 1 / radius of the tube between r0 and r1, opening and closing within sm metres · specchio = [x, z, nx, nz] a plane: the picture drawn now is the one in the mirror
export const PG = { on: false, s: 0, x: 0, z: 0, dx: 0, dz: 1, y: 0, e: 0, L: 1, t: 0, t0: 0, t1: 1, c: 6, k: 0, r0: 0, r1: 1, sm: 60, specchio: null };
const D = new Float32Array(36), K = new THREE.Matrix4(), tp = {};

const SC = THREE.ShaderChunk;
SC.fog_pars_vertex += `
#define PIEGA
uniform vec4 uPg[9];
vec3 piega( vec3 p ) {
	if ( uPg[0].y > 0. ) { vec2 m = uPg[8].zw; p.xz -= 2. * dot( p.xz - uPg[8].xy, m ) * m; }
	vec2 q = p.xz - uPg[1].xy, D = uPg[1].zw; float d = dot( q, D ), u = q.x * D.y - q.y * D.x, h = p.y - uPg[2].x;
	float k = uPg[4].x; if ( k > 0. ) { k *= smoothstep( uPg[4].y, uPg[4].y + uPg[4].w, d ) * ( 1. - smoothstep( uPg[4].z - uPg[4].w, uPg[4].z, d ) ); if ( k > 1e-5 ) { float a = u * k, r = 1. / k - h; u = r * sin( a ); h = 1. / k - r * cos( a ); } }
	float t = uPg[3].x; if ( t != 0. ) { float a = t * clamp( d - uPg[3].y, 0., uPg[3].z - uPg[3].y ), c = cos( a ), s = sin( a ), y = h - uPg[3].w; h = u * s + y * c + uPg[3].w; u = u * c - y * s; }
	float e = uPg[2].y; if ( e != 0. ) { float l = clamp( d, 0., uPg[2].z ), a = e * l, c = cos( a ), s = sin( a ), z = s / e + ( d - l ) * c, y = ( 1. - c ) / e + ( d - l ) * s; d = z - h * s; h = y + h * c; }
	vec4 w = vec4( d * D.x + u * D.y, h, d * D.y - u * D.x, 1. );
	return vec3( dot( uPg[5], w ), dot( uPg[6], w ), dot( uPg[7], w ) );
}`;
SC.project_vertex = SC.project_vertex.replace('mvPosition = modelViewMatrix * mvPosition;', `
#ifdef PIEGA
if ( uPg[0].x > 0. ) mvPosition = viewMatrix * vec4( piega( ( modelMatrix * mvPosition ).xyz ), 1. ); else
#endif
mvPosition = modelViewMatrix * mvPosition;`);

// the numbers reach every program by themselves, when it is its turn to draw
const gl = renderer.getContext(), usa = gl.useProgram, dove = new WeakMap(); let giro = 0, qui = null;
function carica(p) { if (!p) return; let l = dove.get(p); if (!l) dove.set(p, l = { u: gl.getUniformLocation(p, 'uPg[0]'), n: 0 }); if (l.u && l.n !== giro) { gl.uniform4fv(l.u, D); l.n = giro; } }
gl.useProgram = p => { usa.call(gl, p); qui = p; if (giro) carica(p); };
const manda = () => { giro++; carica(qui); };

// the same sums for one point: v (x, y, z of the flat world) -> where it is seen
const B = (d, u, h, o) => { let k = PG.k; if (k > 0) { k *= sstep(PG.r0, PG.r0 + PG.sm, d) * (1 - sstep(PG.r1 - PG.sm, PG.r1, d)); if (k > 1e-5) { const a = u * k, r = 1 / k - h; o.a = a; u = r * Math.sin(a); h = 1 / k - r * Math.cos(a); } else o.a = 0; } else o.a = 0;
  o.f = 0; if (PG.t) { const a = PG.t * clamp(d - PG.t0, 0, PG.t1 - PG.t0), c = Math.cos(a), s = Math.sin(a), y = h - PG.c; h = u * s + y * c + PG.c; u = u * c - y * s; o.f = a; }
  o.g = 0; if (PG.e) { const l = clamp(d, 0, PG.L), a = PG.e * l, c = Math.cos(a), s = Math.sin(a), z = s / PG.e + (d - l) * c, y = (1 - c) / PG.e + (d - l) * s; d = z - h * s; h = y + h * c; o.g = a; }
  o.d = d; o.u = u; o.h = h; return o; };
const o = {};
export function piegaPunto(v) { if (!PG.on) return v; const x = v.x - PG.x, z = v.z - PG.z; B(x * PG.dx + z * PG.dz, x * PG.dz - z * PG.dx, v.y - PG.y, o); return v.set(o.d * PG.dx + o.u * PG.dz, o.h, o.d * PG.dz - o.u * PG.dx).applyMatrix4(K); }
// how much the world has turned under the kart up to here: fold and corkscrew (for the sky, which does not turn with the road)
export const piegaGiro = () => ({ su: o.g0 || 0, lato: o.f0 || 0 });

export function piegaAncora(s) { const P = worldAt(s, 0); pathAt(s, tp); Object.assign(PG, { s, x: P.x, z: P.z, dx: Math.sin(tp.h), dz: Math.cos(tp.h), y: roadY(s) }); }
export function piegaVia() { Object.assign(PG, { on: false, e: 0, t: 0, k: 0, specchio: null }); if (D[0]) { D.fill(0); manda(); } }
const spenta = () => !PG.e && !PG.t && !PG.k;
// once per picture, when the kart is in its place: C = the point of the road under the kart
export function piegaTick(C) { if (!PG.on || spenta() && !PG.specchio) { if (D[0]) { D.fill(0); manda(); } return; }
  const { dx, dz } = PG, x = C.x - PG.x, z = C.z - PG.z; B(x * dx + z * dz, x * dz - z * dx, C.y - PG.y, o); const a = o.g, b = o.a + o.f, ca = Math.cos(a), sa = Math.sin(a), cb = Math.cos(b), sb = Math.sin(b); o.g0 = a; o.f0 = b;
  // the three axes of the road under the kart, as the bend has turned them (ahead, left, up), each as (ahead, left, up) of the anchor
  const A = [[ca, 0, sa], [-sb * sa, cb, sb * ca], [-cb * sa, -sb, cb * ca]], W = ([d, u, h]) => [d * dx + u * dz, h, d * dz - u * dx], Q = A.map(W), F = [[dx, 0, dz], [dz, 0, -dx], [0, 1, 0]], P = W([o.d, o.u, o.h]), q = [C.x, C.y, C.z], R = [];
  for (let i = 0; i < 3; i++) { const r = [0, 1, 2].map(j => F[0][i] * Q[0][j] + F[1][i] * Q[1][j] + F[2][i] * Q[2][j]); R.push([...r, q[i] - r[0] * P[0] - r[1] * P[1] - r[2] * P[2]]); }
  K.set(...R[0], ...R[1], ...R[2], 0, 0, 0, 1); const m = PG.specchio; D[0] = 1; D[1] = m ? 1 : 0; D.set([PG.x, PG.z, dx, dz, PG.y, PG.e, PG.L, 0, PG.t, PG.t0, PG.t1, PG.c, PG.k, PG.r0, PG.r1, PG.sm, ...R[0], ...R[1], ...R[2]], 4); if (m) D.set(m, 32); manda(); }
// the picture in the mirror: the same things once more, turned over (the caller draws only what must be seen there)
export function riflesso(m, disegna) { const era = [D[0], D[1]], ff = gl.frontFace; if (!D[0]) { D.fill(0); D[0] = 1; D[6] = 1; D[6] = PG.L; D[16 + 4] = 1; D[24 + 1] = 1; D[28 + 2] = 1; D[1 * 4 + 2] = 0; D[1 * 4 + 3] = 1; } D[1] = 1; D.set(m, 32); manda(); renderer.state.setFlipSided(false); ff.call(gl, gl.CW); gl.frontFace = f => ff.call(gl, f === gl.CW ? gl.CCW : gl.CW);
  try { disegna(); } finally { renderer.state.setFlipSided(false); gl.frontFace = ff; ff.call(gl, gl.CCW); D[1] = 0; if (!era[0]) D.fill(0); manda(); } }
