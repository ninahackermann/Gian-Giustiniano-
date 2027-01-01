// Course 104, «Capovolta»: the houses of the city that folds. capoLoad() fetches them, capoForma(name) gives { geo, mat } (mat = [wall, ironwork], the shape has its two groups: an
// InstancedMesh takes them as they are). The foot of the front is at the origin, the front looks at +z; geo.userData: largo, alto, fondo (metres). name + '_l' = the flat version for far.
// capoSera.value, from 0 to 1, lights the windows one after the other: the shops first.
import { foglioLoad, casa, torre, arredo, isolato } from './facciate.js';
import { anticipa } from './rete.js'; import { seraU as capoSera } from './manto.js';

const BLOCCO = [['casa2', 'casa5', 'casa4', 'casa5', 'casa2', 'casa4'], ['casa3', 'casa1'], ['casa6', 'casa1', 'casa4', 'casa3', 'casa1'], ['casa1', 'casa3']];
const FORME = { angolo: o => torre(F, 'casa1', o), portico: o => casa(F, 'casa6', { ...o, portico: 4.2 }), isolato: o => isolato(F, BLOCCO, { povera: o.lontana }) };
export { capoSera }; let F = null, chiesta = null; const G = {};
export const capoLoad = () => chiesta ||= foglioLoad('capovolta', capoSera).then(f => { F = f; return f; }).catch(e => { chiesta = null; throw e; });
export const capoPronta = () => !!F;
export const capoForma = nome => { const l = nome.endsWith('_l'), k = l ? nome.slice(0, -2) : nome; return { geo: G[nome] ||= F.forme[nome] ? arredo(F, nome) : (FORME[k] || (o => casa(F, k, o)))({ lontana: l }), mat: F.mat, foglio: F }; };
export const capoVia = () => { for (const k in G) { G[k].dispose(); delete G[k]; } };
anticipa(104, capoLoad);
