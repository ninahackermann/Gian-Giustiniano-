// the crystal boxes with the cockatiel inside: nx by ny pictures in one sheet, made in Blender (art/blender/cubo_calopsita.py); lato: how many metres one picture covers
const U = n => new URL('../foto/' + n, import.meta.url).href; // the pictures are real files (art/foto_vere.py)
export default {"nx": 8, "ny": 5, "lato": 1.95, "img": U('cubo_calopsita.webp')};
