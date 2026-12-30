// Kinhold 2 — el aspecto de cada persona (lógica pura): veinte números que viajan por la red y se guardan con su ficha.
// [peinado, color del pelo, lazo, camisa, su color, pantalón, su color, zapatos, su color, guantes, su color, y el cuerpo: sexo (0 él, 1 ella), altura (desde 155 cm), peso, músculo, definición, barriga, hombros, piernas y busto]
export const PEINADOS = [[null, 'Sin pelo'], ['rapado', 'Rapado'], ['corto', 'Corto'], ['revuelto', 'Revuelto'], ['media', 'Media melena'], ['larga', 'Melena larga'], ['coleta', 'Coleta con lazo'], ['trenza', 'Trenza marinera'], ['calva', 'Entradas y melena']];
export const COLOR_PELO = [['#2b2523', 'Negro'], ['#4b3022', 'Castaño oscuro'], ['#7a4d2e', 'Castaño'], ['#a8743f', 'Castaño claro'], ['#d3a659', 'Rubio'], ['#a4472a', 'Pelirrojo'], ['#8f8a84', 'Entrecano'], ['#d8d3c8', 'Blanco']], LAZOS = ['#26242b', '#8c2f2b', '#2f4a6d', '#d9cba6'];
// por hueco: en qué sitio de la lista van, las opciones (malla que se pone) y los colores (tela y segundo color)
export const PRENDAS = {
  camisa: { i: 3, nombre: 'Camisa', op: [[null, 'Sin camisa'], ['fuera', 'Camisa por fuera'], ['dentro', 'Camisa por dentro']], tintes: [['#3a4b75', '#c89e69'], ['#e9e0c9', '#8a3a34'], ['#8c3b35', '#e4d3ad'], ['#52684f', '#d8c793']] },
  pantalon: { i: 5, nombre: 'Pantalón', op: [[null, 'Sin pantalón'], ['largo', 'Pantalón de marinero'], ['calzon', 'Calzón a la rodilla']], tintes: [['#d8c8a0', '#5b6f8f'], ['#c9b891', '#6b5a48'], ['#48536b', '#c9b98d'], ['#8a4a3a', '#d9c69a']] },
  calzado: { i: 7, nombre: 'Calzado', op: [[null, 'Descalzo'], ['zapatos', 'Zapatos de hebilla']], tintes: [['#6e4530', '#ecc365'], ['#3c3a42', '#d3d8dc'], ['#a26c3e', '#efcb74'], ['#7d342c', '#ecc365']] },
  manos: { i: 9, nombre: 'Guantes', op: [[null, 'Sin guantes'], ['guantes', 'Guantes de faena']], tintes: [['#b98c56', '#6a452d'], ['#4a3a31', '#8a6a46'], ['#cdbb94', '#7c3a30'], ['#6b6f63', '#3c3f3a']] } };
// el cuerpo: qué sitio ocupa cada medida; las de -1 a 1 viajan de 0 a 200, y la barriga de 0 a 100
export const MEDIDAS = [['altura', 'Altura', 12], ['peso', 'Peso', 13], ['musculo', 'Músculo', 14], ['definicion', 'Definición', 15], ['barriga', 'Barriga', 16], ['hombros', 'Hombros', 17], ['piernas', 'Piernas', 18], ['busto', 'Busto', 19]], ROPA = 11, BAJO = 155;
const cu = (altura, peso, musculo, barriga, hombros, piernas, definicion = 0) => [altura - BAJO, ...[peso, musculo, definicion].map(v => Math.round(v * 100) + 100), Math.round(barriga * 100), ...[hombros, piernas, 0].map(v => Math.round(v * 100) + 100)];
export const TIPOS = [[['De serie', cu(190, 0, 0, 0, 0, 0)], ['Grumete', cu(161, -.7, -.5, 0, -.5, .2, -.6)], ['Gaviero', cu(170, -.45, .35, 0, .1, .1, .4)], ['Estibador', cu(181, .15, .85, .1, .7, -.1, .25)], ['Cocinero', cu(172, .85, -.45, .55, -.1, -.3, -.5)], ['Contramaestre', cu(177, .3, .3, .6, .3, -.2, -.3)], ['Gigante', cu(200, .7, .9, .25, .8, 0, .3)]],
  [['De serie', cu(178, 0, 0, 0, 0, 0)], ['Grumete', cu(157, -.7, -.5, 0, -.4, .1, -.7)], ['Gaviera', cu(165, -.45, .35, 0, .1, .1, .4)], ['Estibadora', cu(174, .2, .85, .05, .6, -.1, .2)], ['Cocinera', cu(162, .85, -.45, .45, -.1, -.3, -.6)], ['Contramaestre', cu(169, .4, .25, .3, .3, -.2, -.3)], ['Giganta', cu(190, .7, .9, .15, .7, 0, .3)]]];
export const conCuerpo = (a, sexo = 0, tipo = 0) => [...a.slice(0, ROPA), sexo, ...TIPOS[sexo][tipo][1]];
// lo que entiende cuerpo.js
export function cuerpoDe(a) { const m = i => (a[i] - 100) / 100; return { altura: BAJO + a[12], peso: m(13), musculo: m(14), definicion: m(15), barriga: a[16] / 100, hombros: m(17), piernas: m(18), busto: a[11] ? m(19) : 0 }; }
export const deSerie = a => !a[11] && TIPOS[0][0][1].every((v, i) => i === 7 || a[12 + i] === v);
export const CABE = [PEINADOS.length, COLOR_PELO.length, LAZOS.length, 3, 4, 3, 4, 2, 4, 2, 4, 2, 46, 201, 201, 201, 101, 201, 201, 201], ORDEN = ['fuera', 'dentro', 'largo', 'calzon', 'zapatos', 'guantes'];
// lo que llega de fuera: veinte enteros en su sitio, o nada; las fichas de antes de los cuerpos (once) se completan con el de serie. La camisa por dentro pide pantalón, y en el muelle se va con pantalón
export function limpiaAspecto(a) { if (Array.isArray(a) && a.length === ROPA) a = conCuerpo(a); if (!Array.isArray(a) || a.length !== CABE.length || !a.every((v, i) => Number.isInteger(v) && v >= 0 && v < CABE[i])) return null; const b = a.slice(); if (!b[5]) b[5] = 1; return b; }
// con qué se sale de casa la primera vez: distinto para cada uno
export const DE_CASA = [[6, 2, 1, 2, 0, 1, 0, 1, 0, 0, 0], [2, 0, 0, 1, 2, 2, 1, 1, 1, 0, 0], [3, 5, 0, 2, 3, 1, 2, 0, 0, 1, 0], [4, 4, 0, 1, 1, 1, 3, 1, 2, 0, 0], [7, 1, 2, 2, 2, 2, 0, 0, 0, 1, 1], [8, 6, 0, 1, 3, 1, 1, 1, 0, 0, 0], [5, 3, 0, 1, 0, 2, 2, 1, 3, 0, 0], [1, 2, 0, 2, 1, 1, 2, 1, 1, 1, 2]];
export const deCasa = n => conCuerpo(DE_CASA[((Math.floor(n) || 0) % DE_CASA.length + DE_CASA.length) % DE_CASA.length]);
// las mallas que lleva puestas y, en bits, lo que tapa la piel
export function puestas(a) { const l = []; for (const h in PRENDAS) { const m = PRENDAS[h].op[a[PRENDAS[h].i]][0]; if (m) l.push([m, PRENDAS[h].tintes[a[PRENDAS[h].i + 1]]]); } return { l, bits: l.reduce((b, [m]) => b | 1 << ORDEN.indexOf(m), 0) }; }
