// Kinhold 2 — el aspecto de cada persona (lógica pura): once números que viajan por la red y se guardan con su ficha.
// [peinado, color del pelo, lazo, camisa, su color, pantalón, su color, zapatos, su color, guantes, su color]
export const PEINADOS = [[null, 'Sin pelo'], ['rapado', 'Rapado'], ['corto', 'Corto'], ['revuelto', 'Revuelto'], ['media', 'Media melena'], ['larga', 'Melena larga'], ['coleta', 'Coleta con lazo'], ['trenza', 'Trenza marinera'], ['calva', 'Entradas y melena']];
export const COLOR_PELO = [['#2b2523', 'Negro'], ['#4b3022', 'Castaño oscuro'], ['#7a4d2e', 'Castaño'], ['#a8743f', 'Castaño claro'], ['#d3a659', 'Rubio'], ['#a4472a', 'Pelirrojo'], ['#8f8a84', 'Entrecano'], ['#d8d3c8', 'Blanco']], LAZOS = ['#26242b', '#8c2f2b', '#2f4a6d', '#d9cba6'];
// por hueco: en qué sitio de la lista van, las opciones (malla que se pone) y los colores (tela y segundo color)
export const PRENDAS = {
  camisa: { i: 3, nombre: 'Camisa', op: [[null, 'Sin camisa'], ['fuera', 'Camisa por fuera'], ['dentro', 'Camisa por dentro']], tintes: [['#3a4b75', '#c89e69'], ['#e9e0c9', '#8a3a34'], ['#8c3b35', '#e4d3ad'], ['#52684f', '#d8c793']] },
  pantalon: { i: 5, nombre: 'Pantalón', op: [[null, 'Sin pantalón'], ['largo', 'Pantalón de marinero'], ['calzon', 'Calzón a la rodilla']], tintes: [['#d8c8a0', '#5b6f8f'], ['#c9b891', '#6b5a48'], ['#48536b', '#c9b98d'], ['#8a4a3a', '#d9c69a']] },
  calzado: { i: 7, nombre: 'Calzado', op: [[null, 'Descalzo'], ['zapatos', 'Zapatos de hebilla']], tintes: [['#6e4530', '#ecc365'], ['#3c3a42', '#d3d8dc'], ['#a26c3e', '#efcb74'], ['#7d342c', '#ecc365']] },
  manos: { i: 9, nombre: 'Guantes', op: [[null, 'Sin guantes'], ['guantes', 'Guantes de faena']], tintes: [['#b98c56', '#6a452d'], ['#4a3a31', '#8a6a46'], ['#cdbb94', '#7c3a30'], ['#6b6f63', '#3c3f3a']] } };
export const CABE = [PEINADOS.length, COLOR_PELO.length, LAZOS.length, 3, 4, 3, 4, 2, 4, 2, 4], ORDEN = ['fuera', 'dentro', 'largo', 'calzon', 'zapatos', 'guantes'];
// lo que llega de fuera: once enteros en su sitio, o nada. La camisa por dentro pide pantalón, y en el muelle se va con pantalón
export function limpiaAspecto(a) { if (!Array.isArray(a) || a.length !== CABE.length || !a.every((v, i) => Number.isInteger(v) && v >= 0 && v < CABE[i])) return null; const b = a.slice(); if (!b[5]) b[5] = 1; return b; }
// con qué se sale de casa la primera vez: distinto para cada uno
export const DE_CASA = [[6, 2, 1, 2, 0, 1, 0, 1, 0, 0, 0], [2, 0, 0, 1, 2, 2, 1, 1, 1, 0, 0], [3, 5, 0, 2, 3, 1, 2, 0, 0, 1, 0], [4, 4, 0, 1, 1, 1, 3, 1, 2, 0, 0], [7, 1, 2, 2, 2, 2, 0, 0, 0, 1, 1], [8, 6, 0, 1, 3, 1, 1, 1, 0, 0, 0], [5, 3, 0, 1, 0, 2, 2, 1, 3, 0, 0], [1, 2, 0, 2, 1, 1, 2, 1, 1, 1, 2]];
export const deCasa = n => DE_CASA[((Math.floor(n) || 0) % DE_CASA.length + DE_CASA.length) % DE_CASA.length].slice();
// las mallas que lleva puestas y, en bits, lo que tapa la piel
export function puestas(a) { const l = []; for (const h in PRENDAS) { const m = PRENDAS[h].op[a[PRENDAS[h].i]][0]; if (m) l.push([m, PRENDAS[h].tintes[a[PRENDAS[h].i + 1]]]); } return { l, bits: l.reduce((b, [m]) => b | 1 << ORDEN.indexOf(m), 0) }; }
