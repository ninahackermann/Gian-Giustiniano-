// The bending of space (the city that folds, course 104). The game goes on thinking on a flat road: only the picture is bent, point by point, while it is drawn. The bend is tied to a
// point of the map and a direction, and can do four things, one after the other: the two sides rise and close into a tube (k), the ground ahead turns round its own length like a
// corkscrew (t), it runs in waves like a shaken carpet (o), it folds up or down (e). Then everything is brought back to the plane of the kart, so that under the wheels the world is
// always level: the kart, the view, the shadows and the bumps do not know anything about it. In the other courses the switch is off and nothing changes.
import * as THREE from 'three';
import { renderer, clamp, sstep } from './core.js';

// what can be changed, in metres and radians, measured from the anchor (x, z, direction dx dz, height y): e = curvature of the fold (+ = up) along L metres · t = radians per metre of the corkscrew
// between t0 and t1, round an axis c metres over the road · k = 1 / radius of the tube between r0 and r1, opening and closing within sm metres · o = height of the waves, lu their length, n how
// many, da where the first one begins · perno = how many metres ahead of the kart (less than nothing: behind it) lies the point that stays still and level
export const PG = { on: false, x: 0, z: 0, dx: 0, dz: 1, y: 0, e: 0, L: 1, t: 0, t0: 0, t1: 1, c: 6, k: 0, r0: 0, r1: 1, sm: 60, o: 0, lu: 60, n: 1, da: 0, perno: 0 };
const QUANTI = 9, D = new Float32Array(QUANTI * 4), K = new THREE.Matrix4();

const SC = THREE.ShaderChunk;
SC.fog_pars_vertex += `
#define PIEGA
uniform vec4 uPg[${QUANTI}]; vec4 pgA;
vec3 piega( vec3 p ) {
	vec2 q = p.xz - uPg[1].xy, D = uPg[1].zw; float d = dot( q, D ), u = q.x * D.y - q.y * D.x, h = p.y - uPg[2].x, b = 0., g = 0.;
	float k = uPg[4].x; if ( k > 0. ) { k *= smoothstep( uPg[4].y, uPg[4].y + uPg[4].w, d ) * ( 1. - smoothstep( uPg[4].z - uPg[4].w, uPg[4].z, d ) ); if ( k > 1e-5 ) { b = u * k; float r = 1. / k - h; u = r * sin( b ); h = 1. / k - r * cos( b ); } }
	float t = uPg[3].x; if ( t != 0. ) { float a = t * clamp( d - uPg[3].y, 0., uPg[3].z - uPg[3].y ), c = cos( a ), s = sin( a ), y = h - uPg[3].w; h = u * s + y * c + uPg[3].w; u = u * c - y * s; b += a; }
	float o = uPg[8].x, w = 0.; if ( o != 0. ) { float l = uPg[8].y, x = d - uPg[8].w; if ( x > 0. && x < l * uPg[8].z ) { x *= 6.2831853 / l; w = o * .5 * ( 1. - cos( x ) ); float a = atan( o * 3.1415927 / l * sin( x ) ); d -= h * sin( a ); h = h * cos( a ); g = a; } }
	float e = uPg[2].y; h += w; if ( e != 0. ) { float l = clamp( d, 0., uPg[2].z ), a = e * l, c = cos( a ), s = sin( a ), z = s / e + ( d - l ) * c, y = ( 1. - c ) / e + ( d - l ) * s; d = z - h * s; h = y + h * c; g += a; }
	pgA = vec4( cos( b ), sin( b ), cos( g ), sin( g ) ); vec4 v = vec4( d * D.x + u * D.y, h, d * D.y - u * D.x, 1. );
	return vec3( dot( uPg[5], v ), dot( uPg[6], v ), dot( uPg[7], v ) );
}
vec3 piegaN( vec3 n ) { vec2 D = uPg[1].zw; float d = dot( n.xz, D ), u = n.x * D.y - n.z * D.x, h = u * pgA.y + n.y * pgA.x; u = u * pgA.x - n.y * pgA.y;
	float e = d * pgA.z - h * pgA.w; h = d * pgA.w + h * pgA.z; vec3 v = vec3( e * D.x + u * D.y, h, e * D.y - u * D.x ); return vec3( dot( uPg[5].xyz, v ), dot( uPg[6].xyz, v ), dot( uPg[7].xyz, v ) ); }`;
SC.normal_vertex += `
#ifndef FLAT_SHADED
#define PG_N
#endif`;
SC.project_vertex = SC.project_vertex.replace('mvPosition = modelViewMatrix * mvPosition;', `
#if defined( PIEGA ) && ! defined( DRITTO )
if ( uPg[0].x > 0. ) { mvPosition = viewMatrix * vec4( piega( ( modelMatrix * mvPosition ).xyz ), 1. );
#ifdef PG_N
vNormal = normalize( ( viewMatrix * vec4( piegaN( ( vec4( vNormal, 0. ) * viewMatrix ).xyz ), 0. ) ).xyz );
#endif
} else
#endif
mvPosition = modelViewMatrix * mvPosition;`);

// the numbers reach every program by themselves, when it is its turn to draw
const gl = renderer.getContext(), usa = gl.useProgram, dove = new WeakMap(); let giro = 0, qui = null;
function carica(p) { if (!p) return; let l = dove.get(p); if (!l) dove.set(p, l = { u: gl.getUniformLocation(p, 'uPg[0]'), n: 0 }); if (l.u && l.n !== giro) { gl.uniform4fv(l.u, D); l.n = giro; } }
gl.useProgram = p => { usa.call(gl, p); qui = p; if (giro) carica(p); };
const manda = () => { giro++; carica(qui); };

// the same sums for one point: where it goes (d, u, h) and how it is turned (b round the road, g up and down)
const o = {}, TAU = Math.PI * 2;
function B(d, u, h, o) { let b = 0, g = 0, w = 0; if (PG.k > 0) { const k = PG.k * sstep(PG.r0, PG.r0 + PG.sm, d) * (1 - sstep(PG.r1 - PG.sm, PG.r1, d)); if (k > 1e-5) { b = u * k; const r = 1 / k - h; u = r * Math.sin(b); h = 1 / k - r * Math.cos(b); } }
  if (PG.t) { const a = PG.t * clamp(d - PG.t0, 0, PG.t1 - PG.t0), c = Math.cos(a), s = Math.sin(a), y = h - PG.c; h = u * s + y * c + PG.c; u = u * c - y * s; b += a; }
  if (PG.o) { let x = d - PG.da; if (x > 0 && x < PG.lu * PG.n) { x *= TAU / PG.lu; w = PG.o * 0.5 * (1 - Math.cos(x)); const a = Math.atan(PG.o * Math.PI / PG.lu * Math.sin(x)); d -= h * Math.sin(a); h *= Math.cos(a); g = a; } } h += w;
  if (PG.e) { const l = clamp(d, 0, PG.L), a = PG.e * l, c = Math.cos(a), s = Math.sin(a), z = s / PG.e + (d - l) * c, y = (1 - c) / PG.e + (d - l) * s; d = z - h * s; h = y + h * c; g += a; }
  o.d = d; o.u = u; o.h = h; o.b = b; o.g = g; return o; }
export function piegaPunto(v) { if (!D[0]) return v; const x = v.x - PG.x, z = v.z - PG.z; B(x * PG.dx + z * PG.dz, x * PG.dz - z * PG.dx, v.y - PG.y, o); return v.set(o.d * PG.dx + o.u * PG.dz, o.h, o.d * PG.dz - o.u * PG.dx).applyMatrix4(K); }
// how much the world has turned under the kart up to here (for the sky, which does not turn with the road)
export const piegaGiro = { su: 0, lato: 0 };

// what is out of the picture is judged where the bend has taken it; the shadows are worked out on the level world (piatto: their frustum)
const FP = THREE.Frustum.prototype, vede = FP.intersectsSphere, W = new THREE.Sphere();
FP.intersectsSphere = function (s) { if (!D[0] || this.piatto) return vede.call(this, s); W.center.copy(s.center); piegaPunto(W.center); W.radius = s.radius + Math.abs(PG.o); return vede.call(this, W); };
export const piegaAncora = (x, z, h, y) => Object.assign(PG, { x, z, dx: Math.sin(h), dz: Math.cos(h), y });
export function piegaVia() { Object.assign(PG, { on: false, e: 0, t: 0, k: 0, o: 0, perno: 0 }); if (D[0]) { D.fill(0); manda(); } }
// once per picture, when the kart is in its place: C = the point of the road under the kart, h its heading
const Q = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], F = [[0, 0, 0], [0, 0, 0], [0, 1, 0]];
export function piegaTick(C, h = 0) { if (!PG.on || !PG.e && !PG.t && !PG.k && !PG.o) { if (D[0]) { D.fill(0); manda(); } piegaGiro.su = piegaGiro.lato = 0; return; }
  const { dx, dz } = PG, cx = C.x + Math.sin(h) * PG.perno, cz = C.z + Math.cos(h) * PG.perno, x = cx - PG.x, z = cz - PG.z; B(x * dx + z * dz, x * dz - z * dx, C.y - PG.y, o);
  const ca = Math.cos(o.g), sa = Math.sin(o.g), cb = Math.cos(o.b), sb = Math.sin(o.b); piegaGiro.su = o.g; piegaGiro.lato = o.b;
  // the three axes of the ground under the kart (ahead, left, up of the anchor), as the bend has turned them, in the axes of the world
  const A = [ca, 0, sa, -sb * sa, cb, sb * ca, -cb * sa, -sb, cb * ca]; for (let i = 0; i < 3; i++) { const d = A[i * 3], u = A[i * 3 + 1]; Q[i][0] = d * dx + u * dz; Q[i][1] = A[i * 3 + 2]; Q[i][2] = d * dz - u * dx; }
  F[0][0] = dx; F[0][2] = dz; F[1][0] = dz; F[1][2] = -dx; const px = o.d * dx + o.u * dz, py = o.h, pz = o.d * dz - o.u * dx, q = [cx, C.y, cz];
  D[0] = 1; D[4] = PG.x; D[5] = PG.z; D[6] = dx; D[7] = dz; D[8] = PG.y; D[9] = PG.e; D[10] = PG.L; D[12] = PG.t; D[13] = PG.t0; D[14] = PG.t1; D[15] = PG.c; D[16] = PG.k; D[17] = PG.r0; D[18] = PG.r1; D[19] = PG.sm; D[32] = PG.o; D[33] = PG.lu; D[34] = PG.n; D[35] = PG.da;
  const M = K.elements; for (let i = 0; i < 3; i++) { const a = F[0][i] * Q[0][0] + F[1][i] * Q[1][0] + F[2][i] * Q[2][0], b = F[0][i] * Q[0][1] + F[1][i] * Q[1][1] + F[2][i] * Q[2][1], c = F[0][i] * Q[0][2] + F[1][i] * Q[1][2] + F[2][i] * Q[2][2], t = q[i] - a * px - b * py - c * pz; D[20 + i * 4] = M[i] = a; D[21 + i * 4] = M[4 + i] = b; D[22 + i * 4] = M[8 + i] = c; D[23 + i * 4] = M[12 + i] = t; }
  M[3] = M[7] = M[11] = 0; M[15] = 1; manda(); }
