// "La piuma nera", the mystery film projected on the houses of the Jazz course: 72 pictures on one sheet, black and white (art/blender/film.py)
const U = n => new URL('../foto/' + n, import.meta.url).href; // the pictures are real files (art/foto_vere.py)
export default { w: 480, h: 204, col: 6, n: 72, src: U('film_giallo.webp') };
