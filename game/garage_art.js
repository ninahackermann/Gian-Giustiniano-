// Garage tiles: no emoji, just the name over a soft themed pattern (flowers for the kimono, a pirate flag, a cockatiel
// face, magic stars...). Each pattern is a small SVG tile repeated in the background, drawn in a colour of the theme.
// (single quotes escaped too: the result goes inside a style="..." attribute)
const svg = (w, h, body) => `url('data:image/svg+xml,${encodeURIComponent(`<svg xmlns='http://www.w3.org/2000/svg' width='${w}' height='${h}' viewBox='0 0 ${w} ${h}'>${body}</svg>`).replace(/'/g, '%27')}')`;
// motif shapes: (c = colour, c2 = accent)
const M = {
  spy: (c, c2) => `<path d='M12 17l2-9q3-2 6 0 3-2 6 0l2 9z' fill='${c}'/><path d='M12.4 15h15.2l.5 3H11.900z' fill='${c2}'/><ellipse cx='20' cy='18.500' rx='14' ry='2.600' fill='${c}'/><ellipse cx='14.500' cy='26' rx='4.600' ry='3.800' fill='${c}'/><ellipse cx='25.500' cy='26' rx='4.600' ry='3.800' fill='${c}'/><path d='M18 25h4' stroke='${c}' stroke-width='1.800'/>`,
  cup: (c, c2) => `<path d='M9 18h18v7q0 8-9 8t-9-8z' fill='${c}'/><path d='M27 20q7-1 6 4t-7 4' stroke='${c}' stroke-width='2.600' fill='none'/><path d='M14 14q-3-3 0-5t0-5M21 14q-3-3 0-5t0-5' stroke='${c2}' stroke-width='2.200' fill='none' stroke-linecap='round'/>`,
  flower: (c, c2) => [0, 72, 144, 216, 288].map(a => `<ellipse cx='20' cy='11' rx='5' ry='8' fill='${c}' transform='rotate(${a} 20 20)'/>`).join('') + `<circle cx='20' cy='20' r='4' fill='${c2}'/>`,
  rose: (c, c2) => `<circle cx='20' cy='19' r='9' fill='${c}'/><path d='M14 18q6-7 12 0q-6 6-12 0z' fill='${c2}' opacity='.6'/><path d='M20 28q-2 7-7 9M20 28q4 4 9 3' stroke='${c2}' stroke-width='2' fill='none'/>`,
  star: (c, c2) => `<path d='M20 5l4 9.5 10 .8-7.6 6.6 2.4 9.8L20 26.4l-8.8 5.3 2.4-9.8L6 15.3l10-.8z' fill='${c}'/><path d='M34 30l1.2 3 3 1.2-3 1.2L34 38.4l-1.2-3-3-1.2 3-1.2z' fill='${c2}'/>`,
  sparkle: (c, c2) => `<path d='M14 6l2 8 8 2-8 2-2 8-2-8-8-2 8-2z' fill='${c}'/><circle cx='31' cy='29' r='2.5' fill='${c2}'/><circle cx='30' cy='10' r='1.6' fill='${c2}'/>`,
  cockatiel: (c, c2) => `<path d='M18 12q-3-9 2-12M21 12q2-8 8-10M24 13q5-6 10-5' stroke='${c}' stroke-width='2.2' fill='none' stroke-linecap='round'/><circle cx='21' cy='22' r='10' fill='${c}'/><circle cx='17' cy='25' r='3.6' fill='${c2}'/><circle cx='23' cy='20' r='1.7' fill='#3b1f4f'/><path d='M27 22l5 2-5 2z' fill='#9a8a7a'/>`,
  pirate: (c, c2) => `<rect x='5' y='8' width='30' height='22' rx='2' fill='${c}'/><path d='M5 8v30' stroke='${c}' stroke-width='2'/><circle cx='20' cy='16' r='4.6' fill='${c2}'/><rect x='17.5' y='19' width='5' height='3' fill='${c2}'/><path d='M12 21l16 6M28 21l-16 6' stroke='${c2}' stroke-width='2.2' stroke-linecap='round'/>`,
  cat: (c, c2) => `<path d='M10 16l2-10 6 6h4l6-6 2 10v6a10 9 0 0 1-20 0z' fill='${c}'/><circle cx='16' cy='19' r='1.6' fill='${c2}'/><circle cx='24' cy='19' r='1.6' fill='${c2}'/><path d='M19 23h2l-1 1.4zM8 22h7M8 25l7-1.5M32 22h-7M32 25l-7-1.5' stroke='${c2}' stroke-width='1' fill='${c2}'/>`,
  nut: (c, c2) => `<g transform='rotate(-35 20 20)'><path d='M8 20q0-7 7-7 3 0 5 1.800 2-1.800 5-1.800 7 0 7 7t-7 7q-3 0-5-1.800-2 1.800-5 1.800-7 0-7-7z' fill='${c}'/><circle cx='13' cy='18' r='1' fill='${c2}'/><circle cx='15' cy='23' r='1' fill='${c2}'/><circle cx='25' cy='17.500' r='1' fill='${c2}'/><circle cx='27' cy='22' r='1' fill='${c2}'/><circle cx='20' cy='20' r='1' fill='${c2}'/></g>`,
  paw: (c) => `<ellipse cx='20' cy='24' rx='7' ry='6' fill='${c}'/><circle cx='12' cy='15' r='3' fill='${c}'/><circle cx='18' cy='11' r='3' fill='${c}'/><circle cx='24' cy='11' r='3' fill='${c}'/><circle cx='30' cy='15' r='3' fill='${c}'/>`,
  leaf: (c, c2) => `<path d='M8 32q2-22 26-26-2 24-26 26z' fill='${c}'/><path d='M9 31L31 9' stroke='${c2}' stroke-width='1.4'/>`,
  planet: (c, c2) => `<circle cx='20' cy='20' r='8' fill='${c}'/><ellipse cx='20' cy='21' rx='15' ry='4.5' fill='none' stroke='${c2}' stroke-width='2' transform='rotate(-18 20 20)'/><circle cx='35' cy='6' r='1.5' fill='${c2}'/><circle cx='5' cy='33' r='1.2' fill='${c2}'/>`,
  scarf: (c, c2) => `<path d='M0 30Q10 18 20 24T40 18v8Q30 30 20 30T0 38z' fill='${c}'/><path d='M8 6l10 10M18 6L8 16' stroke='${c2}' stroke-width='2'/>`,
  moon: (c, c2) => `<path d='M24 6a13 13 0 1 0 8 23A11 11 0 1 1 24 6z' fill='${c}'/><path d='M8 10l1 3 3 1-3 1-1 3-1-3-3-1 3-1z' fill='${c2}'/>`,
  heart: (c, c2) => `<path d='M20 31s-11-7-11-14a5.5 5.5 0 0 1 11-2 5.5 5.5 0 0 1 11 2c0 7-11 14-11 14z' fill='${c}'/><path d='M12 8l3 4-4-1zM28 8l-3 4 4-1z' fill='${c2}'/>`,
  lace: (c) => `<path d='M20 4l8 16-8 16-8-16z' fill='none' stroke='${c}' stroke-width='1.6'/><circle cx='20' cy='20' r='2.6' fill='${c}'/><circle cx='0' cy='0' r='3' fill='${c}'/><circle cx='40' cy='40' r='3' fill='${c}'/>`,
  stripes: (c) => `<path d='M-10 40L40-10M10 50L50 10M-30 30L30-30' stroke='${c}' stroke-width='6'/>`,
  chevron: (c, c2) => `<path d='M8 14l12 8 12-8M8 22l12 8 12-8' stroke='${c}' stroke-width='3' fill='none'/><path d='M20 4l2 4 4 .4-3 2.6 1 4-4-2.2-4 2.2 1-4-3-2.6 4-.4z' fill='${c2}'/>`,
  glasses: (c, c2) => `<circle cx='13' cy='15' r='5.5' fill='none' stroke='${c}' stroke-width='2'/><circle cx='27' cy='15' r='5.5' fill='none' stroke='${c}' stroke-width='2'/><path d='M18.5 15h3' stroke='${c}' stroke-width='2'/><path d='M20 24l3 3-3 11-3-11z' fill='${c2}'/>`,
  eye: (c, c2) => `<path d='M6 20q14-12 28 0-14 12-28 0z' fill='none' stroke='${c}' stroke-width='2'/><circle cx='20' cy='20' r='4' fill='${c2}'/>`,
  arrow: (c, c2) => `<path d='M6 34L32 8' stroke='${c}' stroke-width='2'/><path d='M32 8l-8 1 7 7z' fill='${c}'/><path d='M6 34l2-6M6 34l6-2M9 31l2-6M9 31l6-2' stroke='${c2}' stroke-width='1.6'/>`,
  hat: (c, c2) => `<path d='M8 30h24l-6-4-4-16-6 6-2 10z' fill='${c}'/><path d='M8 30h24' stroke='${c2}' stroke-width='2'/>`,
  check: (c) => `<rect width='10' height='10' fill='${c}'/><rect x='10' y='10' width='10' height='10' fill='${c}'/><rect x='20' width='10' height='10' fill='${c}'/><rect x='30' y='10' width='10' height='10' fill='${c}'/><rect y='20' width='10' height='10' fill='${c}'/><rect x='10' y='30' width='10' height='10' fill='${c}'/><rect x='20' y='20' width='10' height='10' fill='${c}'/><rect x='30' y='30' width='10' height='10' fill='${c}'/>`,
  speed: (c, c2) => `<path d='M2 12h22M8 20h28M2 28h18' stroke='${c}' stroke-width='3' stroke-linecap='round'/><path d='M30 6l6 6-6 6' stroke='${c2}' stroke-width='2' fill='none'/>`,
  coconut: (c, c2) => `<circle cx='20' cy='24' r='9' fill='${c}'/><circle cx='17' cy='21' r='1.3' fill='${c2}'/><circle cx='22' cy='20' r='1.3' fill='${c2}'/><path d='M20 15q-8-8-16-4M20 15q6-9 16-6M20 15q0-8 4-12' stroke='${c2}' stroke-width='2' fill='none'/>`,
  icecream: (c, c2) => `<path d='M13 20l7 16 7-16z' fill='${c2}'/><circle cx='15.5' cy='17' r='5.5' fill='${c}'/><circle cx='24.5' cy='17' r='5.5' fill='${c}'/><circle cx='20' cy='11' r='5.5' fill='${c}'/>`,
  banana: (c, c2) => `<path d='M8 12q4 22 26 18-16-2-22-20z' fill='${c}'/><path d='M7 10l3 1M33 29l2 2' stroke='${c2}' stroke-width='2.4' stroke-linecap='round'/>`,
  bubble: (c) => `<circle cx='14' cy='26' r='7' fill='none' stroke='${c}' stroke-width='2'/><circle cx='29' cy='12' r='4.5' fill='none' stroke='${c}' stroke-width='2'/><circle cx='12' cy='23' r='1.6' fill='${c}'/>`,
  feather: (c, c2) => `<path d='M10 34Q8 14 30 6q-2 20-20 28z' fill='${c}'/><path d='M10 34L28 9' stroke='${c2}' stroke-width='1.4'/>`,
  flame: (c, c2) => `<path d='M20 36c-8 0-11-6-9-12 2-5 6-7 5-14 6 4 12 10 12 17 0 5-3 9-8 9z' fill='${c}'/><path d='M20 34c-3 0-5-3-4-6 1-2 3-3 3-6 3 2 5 5 5 8s-2 4-4 4z' fill='${c2}'/>`,
  rainbow: () => ['#ff5a5a', '#ffa83a', '#ffe14a', '#5ad66a', '#4aa8ff', '#9a6aff'].map((c, i) => `<path d='M${4 + i * 2.5} 34a${16 - i * 2.5} ${16 - i * 2.5} 0 0 1 ${32 - i * 5} 0' stroke='${c}' stroke-width='2.5' fill='none'/>`).join(''),
  weave: (c) => `<path d='M0 10h40M0 30h40M10 0v40M30 0v40' stroke='${c}' stroke-width='5' stroke-dasharray='10 10'/>`,
  crown: (c, c2) => `<path d='M8 28l-2-14 8 6 6-10 6 10 8-6-2 14z' fill='${c}'/><circle cx='20' cy='23' r='2' fill='${c2}'/>`,
  lei: (c, c2) => [0, 60, 120, 180, 240, 300].map(a => `<circle cx='20' cy='9' r='4.6' fill='${a % 120 ? c : c2}' transform='rotate(${a} 20 20)'/>`).join(''),
  shirt: (c, c2) => `<path d='M12 8l-8 6 4 6 4-2v16h16V18l4 2 4-6-8-6q-4 4-8 0z' fill='${c}'/><path d='M16 22h8' stroke='${c2}' stroke-width='2'/>`,
  glider: (c, c2) => `<path d='M3 25Q9 9 20 8q11 1 17 17q-4-4-8.5 0q-4-4-8.5 0q-4-4-8.5 0q-4.5-4-8.5 0z' fill='${c}'/><path d='M20 8v17M20 8q-6 6-8.5 17M20 8q6 6 8.5 17' stroke='${c2}' stroke-width='1.5' fill='none'/><path d='M15 27l5 8 5-8' stroke='${c}' stroke-width='1.8' fill='none'/>`,
  cake: (c, c2) => `<rect x='7' y='22' width='26' height='11' rx='3' fill='${c}'/><path d='M7 24q0-6 6-6h14q6 0 6 6q-2 5-4.5 0q-2 6-4.5 0q-2 4-4 0q-2 6-4.5 0q-2 4-4 0q-2 5-4.5 0z' fill='${c2}'/><path d='M20 17v-6' stroke='${c}' stroke-width='2.4' stroke-linecap='round'/><path d='M20 4q3.5 4 0 6q-3.5-2 0-6z' fill='#ffb52e'/>`,
  orbit: (c, c2) => `<path d='M17 5a11 11 0 1 0 9 17A9.5 9.5 0 0 1 17 5z' fill='${c2}'/><circle cx='31' cy='31' r='4' fill='${c}'/><ellipse cx='31' cy='31' rx='7.5' ry='2.2' fill='none' stroke='${c}' stroke-width='1.4' transform='rotate(-18 31 31)'/><circle cx='32' cy='9' r='1.5' fill='${c2}'/><circle cx='6' cy='34' r='1.3' fill='${c2}'/>`,
  glitter: (c, c2) => `<path d='M12 3l2 7 7 2-7 2-2 7-2-7-7-2 7-2z' fill='${c}'/><path d='M30 18l1.5 5 5 1.5-5 1.5-1.5 5-1.5-5-5-1.5 5-1.5z' fill='${c2}'/><circle cx='29' cy='7' r='2' fill='${c2}'/><circle cx='10' cy='31' r='2.4' fill='${c}'/><circle cx='20' cy='35' r='1.3' fill='${c2}'/>`,
  none: () => '',
};
// theme of each item: [motif, background top, background bottom, motif colour, accent, text colour]
const T = {
  // her looks
  'cos:calopsita': ['cockatiel', '#fff7e0', '#ffe6a6', '#ffd23f', '#ff8a3a'],
  'cos:maga': ['star', '#efe6ff', '#cdb8ff', '#8a5cff', '#ffcf3a'],
  'cos:gattina': ['cat', '#fff1e0', '#ffd0a0', '#ff9a3a', '#7a3a12'],
  'cos:piratessa': ['pirate', '#e9f2ff', '#b8cdf0', '#2a2a3a', '#ffffff'],
  'cos:kimono': ['flower', '#fff0f5', '#ffc8dc', '#ff7aa8', '#ffd23f'],
  'cos:fata': ['leaf', '#eefff0', '#bdf0c4', '#4fbf6a', '#e8fff0'],
  'cos:astronauta': ['planet', '#e6f0ff', '#a9c4f5', '#5a7ad8', '#ffffff'],
  'cos:guerriera': ['scarf', '#fff0ec', '#ffcfc2', '#e0352b', '#7a5a4a'],
  'cos:monaca': ['moon', '#efeaff', '#c9c0e8', '#5a4a8a', '#ffd23f'],
  'cos:felina': ['paw', '#f0ecf5', '#cfc6dc', '#3b2f4a'],
  'cos:diavoletta': ['heart', '#fff0f0', '#ffc2c2', '#e0352b', '#7a0f14'],
  'cos:dama': ['rose', '#fbeef0', '#ecc2c8', '#b0203a', '#3a5a2a'],
  'cos:abito_nero': ['moon', '#f6eafa', '#d9b8e0', '#7a2a6c', '#ffffff'],
  'cos:mezzanotte': ['moon', '#f6eafa', '#d9b8e0', '#7a2a6c', '#ffffff'],
  // his looks
  'cosm:base': ['shirt', '#eaf6ff', '#bfe2ff', '#4aa8e8', '#ffffff'],
  'cosm:comandante': ['chevron', '#fff4e6', '#ffd9a8', '#c8443a', '#ffc93c'],
  'cosm:impiegato': ['glasses', '#eef1f6', '#ccd4e2', '#2f3a52', '#c8443a'],
  'cosm:stregone': ['eye', '#ecf0ff', '#c2cdf5', '#3a4ab8', '#7ad0ff'],
  'cosm:elfo': ['arrow', '#f0fbe8', '#cdeab8', '#4a7a2a', '#a8d66a'],
  'cosm:laguna': ['feather', '#e6f8f6', '#a8dcd8', '#127b82', '#ffd23f'],
  // karts
  'kart:spider': ['check', '#f6f6f8', '#d8dbe4', '#3b1f4f'],
  'kart:cometa': ['speed', '#e6f4ff', '#a8c4e0', '#3a4a78', '#ffffff'],
  'kart:acciaio': ['speed', '#eef1f5', '#c4cbd4', '#ff4f86', '#36c2dc'],
  'kart:delorean': ['speed', '#eef3f7', '#aebccb', '#3f4650', '#4fc8ff'],
  'kart:slitta': ['star', '#fff3ea', '#f3b9b4', '#b3121f', '#f0b83c'],
  'kart:panzer': ['chevron', '#f1f5e2', '#cddaa8', '#6f8448', '#f08a3a'],
  'kart:aereo': ['feather', '#e4f3fb', '#a6d2ec', '#2f7fb4', '#f4b32e'],
  'kart:notturna': ['speed', '#ffe3e6', '#f0a3ae', '#a50f24', '#ffffff'],
  'kart:aurora': ['speed', '#e4f6f5', '#a9d8d8', '#2f7f86', '#ffffff'],
  'kart:freccia': ['speed', '#e6fbff', '#a8ecf5', '#1fb0c8', '#ffffff'],
  'kart:cocco': ['coconut', '#f6efe6', '#dcc8ac', '#7a4a22', '#3f8a3a'],
  'kart:gelato': ['icecream', '#fff3f8', '#ffd0e4', '#ff8ab8', '#e8b46a'],
  'kart:banana': ['banana', '#fffbe0', '#fff0a0', '#ffd23f', '#5a3a12'],
  'kart:torta': ['cake', '#fff4f8', '#ffc4da', '#e0a45a', '#ff6fa3'],
  'kart:luna': ['orbit', '#e9ebff', '#a7aef0', '#5a4bd0', '#ffffff'],
  'kart:glitter': ['glitter', '#ffe6f8', '#c9b8ff', '#ff4fb8', '#ffffff'],
  'kart:ombra': ['spy', '#e6f8f6', '#a8dcd8', '#0f6a70', '#ffc93c'],
  'kart:ufficio': ['cup', '#fff4e2', '#f0cfa0', '#7a4524', '#2f5fc4'],
  'paint:originale': ['check', '#fff6e8', '#ffd9c0', '#ff8a5a'],
  // hang gliders
  'glider:classico': ['glider', '#e6faff', '#ffd9b8', '#ff7a5a', '#ffffff'],
  'glider:piuma': ['feather', '#fbfaf5', '#ffe49a', '#8f93a4', '#ffffff'],
  'glider:petali': ['flower', '#fff2f8', '#ffc0dc', '#ff6fa8', '#ffd23f'],
  'glider:stelle': ['star', '#ece8ff', '#b5a8f5', '#6a4bd8', '#ffd23f'],
  'glider:foglia': ['leaf', '#f0fce6', '#b8ecb0', '#37b355', '#f0ffd8'],
  // who rides in the wagon
  'buddy:mirtilla': ['nut', '#fff0f3', '#ffc2d0', '#e0a85a', '#a8702c'],
  'buddy:biscotto': ['paw', '#fffaf0', '#eadfca', '#2a2731'],
  'pilota:coppia': ['heart', '#fff6e8', '#ffd9c0', '#ff7a5a', '#ffffff'],
  'pilota:mirtilla': ['nut', '#fff0f3', '#ffb6c8', '#e0a85a', '#a8702c'],
  'cos:mirtilla': ['nut', '#fff0f3', '#ffb6c8', '#e0a85a', '#a8702c'],
  'kart:nocciolina': ['nut', '#fbeef2', '#d9b8c4', '#e0a85a', '#2a2731'],
  'buddy:nessuno': ['none', '#f7f3ea', '#e9e1cf'],
  // trails
  'trail:nessuna': ['none', '#f7f3ea', '#e9e1cf'],
  'trail:petali': ['flower', '#fff0f0', '#ffc4c4', '#ff5a5a', '#ffd23f'],
  'trail:stelle': ['sparkle', '#fffbe6', '#ffeaa0', '#ffc93c', '#ff9f43'],
  'trail:bolle': ['bubble', '#eafcff', '#b4eef8', '#2ec4d6'],
  'trail:piume': ['feather', '#f8f4ec', '#e4dccb', '#b0a490', '#ffffff'],
  'trail:fuoco': ['flame', '#fff1e6', '#ffc8a0', '#ff6a2a', '#ffd23f'],
  'trail:arcobaleno': ['rainbow', '#ffffff', '#ece6ff'],
  // hats
  'hat:nessuno': ['none', '#f7f3ea', '#e9e1cf'],
  'hat:fiori': ['flower', '#f6fff0', '#d4f5c4', '#ff7aa8', '#ffd23f'],
  'hat:lei': ['lei', '#fff4f0', '#ffd6c8', '#ff7a5a', '#ffd23f'],
  'hat:paglia': ['weave', '#fff8e6', '#f2dca8', '#d8b060'],
  'hat:elmetto': ['check', '#ffffff', '#e2e4ea', '#c8443a'],
  'hat:corona': ['crown', '#fffbe6', '#ffe8a0', '#e8b020', '#e0352b'],
};
const pick = (t, id) => T[t + ':' + id] || ['sparkle', '#fff7ea', '#f3e3c4', '#d8b88a', '#ffffff'];
// the little drawing on a character's name plate
export const plateIcon = (tab, id) => { const [m] = pick(tab, id), k = { 'cosm:laguna': 'spy', 'cosm:impiegato': 'cup' }[tab + ':' + id] || m; return `<svg viewBox='0 0 40 40' aria-hidden='true'>${M[k]('#fff4de', '#ffc93c')}</svg>`; };
// the CSS background of a tile (pattern over a soft gradient); `seed` staggers the pattern between tiles
export function tileBg(tab, id) {
  const [m, a, b, c = '#000', c2 = '#fff'] = pick(tab, id), body = M[m](c, c2);
  const off = (id.length * 13) % 40;
  return (body ? `${svg(40, 40, `<g opacity='.42'>${body}</g>`)} ${off}px ${off / 2}px / 40px 40px repeat, ` : '') + `linear-gradient(160deg, ${a}, ${b})`;
}
