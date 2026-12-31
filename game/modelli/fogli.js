// The pictures that are real files (art/foto_vere.py leaves each of them a small module with its address): the smallest modules are kept together here, because the page of the
// game may hold 512 files at most. One line each, with the note of who makes the picture.
const U = n => new URL('../foto/' + n, import.meta.url).href;
// made in Blender (art/blender/cielo_origini.py)
export const bigbang_foto = {"nebulosa": U('bigbang_foto_nebulosa.webp'), "spirale": U('bigbang_foto_spirale.webp'), "barrata": U('bigbang_foto_barrata.webp'), "terra": U('bigbang_foto_terra.webp')};
// made by blend/script/penne.py e impacca.py
export const calopsite_penne = {"atlante": U('calopsite_penne_atlante.webp'), "petto": U('calopsite_penne_petto.webp'), "petto_n": U('calopsite_penne_petto_n.webp'), "capo": U('calopsite_penne_capo.webp'), "capo_n": U('calopsite_penne_capo_n.webp')};
// falling water: made by art/blender/isola/acqua_che_cade.py
export const cascata = U('cascata.webp');
// the crystal boxes with the cockatiel inside: nx by ny pictures in one sheet, made in Blender (art/blender/cubo_calopsita.py); lato: how many metres one picture covers
export const cubo_vetro = {"nx": 8, "ny": 5, "lato": 1.95, "img": U('cubo_calopsita.webp')};
// made in Blender (art/blender/parigi_jazz.py, insegne da insegne_jazz.py)
export const facciate_jazz = {"giorno": U('facciate_jazz_giorno.webp'), "notte": U('facciate_jazz_notte.webp'), "insegne": U('facciate_jazz_insegne.webp'), "locandine": U('facciate_jazz_locandine.webp'), "ringhiere": U('facciate_jazz_ringhiere.webp')};
// "La piuma nera", the mystery film projected on the houses of the Jazz course: 72 pictures on one sheet, black and white (art/blender/film.py)
export const film_giallo = { w: 480, h: 204, col: 6, n: 72, src: U('film_giallo.webp') };
// made in Blender (art/blender/insegne_volanti.py)
export const jazz_insegne_volanti = U('jazz_insegne_volanti.webp');
// clouds: made by art/blender/isola/nuvole.py
export const nuvole = U('nuvole.webp');
// made by blend/script/sampietrini.py
export const sampietrini = {"c": U('sampietrini_c.webp'), "n": U('sampietrini_n.webp')};
// made in Blender (blend/script/planata)
export const valle_mappe = {"normali":U('valle_mappe_normali.webp'),"materiali":U('valle_mappe_materiali.webp')};
// made in Blender (blend/script/planata)
export const valle_suoli = {"roccia":U('valle_suoli_roccia.webp'),"roccia_n":U('valle_suoli_roccia_n.webp'),"prato":U('valle_suoli_prato.webp'),"prato_n":U('valle_suoli_prato_n.webp'),"terra":U('valle_suoli_terra.webp'),"terra_n":U('valle_suoli_terra_n.webp')};
