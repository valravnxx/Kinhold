// Kinhold 2 — la ropa que se vende (lógica pura): cuánto vale cada prenda, qué vende cada puerto y dónde está quien la vende. La usan el servidor y el navegador.
// La ropa es para siempre: se paga una vez y queda en el armario (`j.ropa`, «prenda:modelo»). Por eso solo lo sencillo sale barato. PRECIOS Y REPARTO: PROPUESTA DE CLAUDE, sin aprobar.
import { PRENDAS } from './aspecto.js'; import { PUERTOS } from './puertos.js';
const casaDe = id => id.replace(/_(dentro|fuera)$/, '');
// prenda: [nombre, reales, lo que sube cada color]. El azul bueno (añil) y el rojo (cochinilla) son los caros; el crudo y el pardo, el precio pelado. Las que aún no están en el juego ya llevan su precio: se ponen a la venta solas en cuanto entren en PRENDAS
const LISO = [1, 1, 1, 1, 1, 1];
export const ROPA = {
  // sencilla: con dos o tres viajes cortos se compra algo
  raida: ['Camisa usada', 170, LISO], raido_largo: ['Pantalón usado', 170, LISO], panuelo_boca: ['Embozo', 180, [1.2, 1, 1.2, 1, 1, 1]], parche_ojo: ['Parche', 190, LISO], panuelo_cabeza: ['Pañuelo de cabeza', 190, [1.35, 1.35, 1, 1, 1.15, 1]], gorro_lana: ['Gorro de lana', 210, [1.35, 1.35, 1, 1, 1.15, 1]], panuelo_lunares: ['Pañuelo al cuello', 220, [1, 1.35, 1.35, 1, 1.15, 1.1]], medias_punto: ['Medias de punto', 280, LISO],
  camisa_lino: ['Camisa de lino', 340, [1, 1.1, 1.1, 1.1, 1.35, 1.15]], zapato_basto: ['Zapatos de faena', 380, LISO], largo: ['Pantalón de marinero', 390, [1, 1, 1.35, 1.2]], calzon_ancho: ['Calzón ancho', 420, [1, 1.1, 1, 1.35, 1.1, 1]],
  // de oficio: un par de tardes de trabajo
  calzon: ['Calzón a la rodilla', 700, [1, 1, 1.35, 1.2]], falda: ['Falda con delantal', 800, LISO], chaleco_marinero: ['Chaleco de marinero', 900, [1.35, 1.35, 1, 1.1, 1.15, 1]], corpino: ['Corpiño', 950, LISO], zapatos: ['Zapatos de hebilla', 980, [1, 1.1, 1, 1.25]], anteojos: ['Anteojos', 1100, LISO], calzon_fino: ['Calzón fino', 1300, LISO], sable: ['Sable de abordaje', 1500, [1, 1, 1.25, 1.35, 1.3, 1.5]], chaqueta_pano: ['Chaqueta de paño', 1900, [1, 1.35, 1, 1.15, 1.35, 1]],
  // de lujo: hay que ahorrar
  corbata_encaje: ['Corbata de encaje', 2100, LISO], bota_alta: ['Botas altas', 2500, LISO], sombrero_ancho: ['Chambergo con pluma', 2700, [1, 1.35, 1.35, 1.1, 1.1, 1]], tricornio: ['Tricornio', 1800, [1.9, 1.6, 1.15, 1, 1.4, 1.1]], chupa_larga: ['Chupa bordada', 4300, LISO], casaca_capitan: ['Casaca de capitán', 7200, LISO] };
// precio redondo, de diez en diez
export const precio = (id, modelo) => { const r = Object.hasOwn(ROPA, id) ? ROPA[id] : null, k = r?.[2][modelo]; return k ? Math.round(r[1] * k / 10) * 10 : null; };
// en qué huecos y opciones está una prenda; -1 si todavía no está en el juego
export const huecoDe = id => { for (const h in PRENDAS) { const op = PRENDAS[h].op.findIndex(([q]) => q && casaDe(q) === id); if (op > 0) return { h, op, i: PRENDAS[h].i }; } return null; };
// qué vende cada puerto del mapa aprobado: principales, 1 a 10; pequeños, a a o. La misma prenda sale en otros colores en otros puertos: para el tuyo, hay que ir. Sin lista de modelos, todos
const T = [0, 1, 2, 3, 4, 5];
export const PLAN = {
  1: { puerto: 'Puerto Aldaba', que: 'Ropa de marinero', genero: { camisa_lino: [0, 1, 2, 3], largo: [0, 1, 2, 3], chaleco_marinero: [0, 1, 2], chaqueta_pano: [0, 2], panuelo_lunares: [0, 1, 2], zapatos: [0, 1], gorro_lana: [0, 1] } },
  2: { puerto: 'Cala Garza', que: 'Ropa de faena', genero: { panuelo_cabeza: [0, 1, 2, 3, 4, 5], calzon_ancho: [0, 1, 2, 4, 5], raida: [1, 2, 3, 5], raido_largo: [2, 3, 4], gorro_lana: [2, 3], chaleco_marinero: [3], zapato_basto: T, panuelo_boca: [0, 1, 2] } },
  3: { puerto: 'San Telmo del Abrigo', que: 'Ropa de capitán', genero: { casaca_capitan: T, chupa_larga: T, tricornio: [0, 1, 2], corbata_encaje: T, calzon_fino: T, medias_punto: T, zapatos: [2, 3], chaqueta_pano: [4], camisa_lino: [4] } },
  4: { puerto: 'Puerto de levante', que: 'Sombreros y telas teñidas', genero: { sombrero_ancho: T, tricornio: [3, 5], panuelo_lunares: [3, 4, 5], calzon: [0, 1, 2, 3], camisa_lino: [4, 5], falda: T, corpino: T } },
  5: { puerto: 'Puerto del sur', que: 'Cuero: botas, zapatos y chalecos', genero: { bota_alta: T, zapato_basto: T, zapatos: [0, 2], chaleco_marinero: [2, 3, 5], calzon_ancho: [4, 5] } },
  6: { puerto: 'Puerto franco', que: 'Género de todas partes', genero: { corbata_encaje: T, anteojos: T, sombrero_ancho: [1, 3], chupa_larga: T, panuelo_lunares: [1, 4], chaleco_marinero: [4, 5], falda: T } },
  7: { puerto: 'Avanzada', que: 'Paño inglés de abrigo', genero: { chaqueta_pano: [0, 1, 3], gorro_lana: [1, 3, 4], calzon: [2], medias_punto: T, zapato_basto: T } },
  8: { puerto: 'Puerto inglés', que: 'Ropa de oficial inglés', genero: { casaca_capitan: T, tricornio: [1, 4], chaqueta_pano: [1, 4], calzon_fino: T, zapatos: [1, 3], camisa_lino: [0, 2], chaleco_marinero: [0, 1] } },
  9: { puerto: 'Puerto del este', que: 'Ropa de viaje', genero: { chaqueta_pano: [3, 5], bota_alta: T, anteojos: T, sombrero_ancho: [2, 4], calzon: [1, 3], chaleco_marinero: [4] } },
  10: { puerto: 'La guarida', que: 'Ropa de pirata', genero: { parche_ojo: T, panuelo_cabeza: [0, 2, 4], panuelo_boca: T, sombrero_ancho: [0, 1, 5], tricornio: [5], camisa_lino: [5], chaqueta_pano: [4], raida: [3, 4], casaca_capitan: T } },
  armas: { puerto: 'Puerto Aldaba', que: 'Sables', genero: { sable: T } },   // la herrería, aparte de la ropa
  a: { puerto: 'El Carenero', que: 'Ropa de taller', genero: { calzon_ancho: [2, 5], chaleco_marinero: [3], zapato_basto: T, camisa_lino: [0] } },
  b: { que: 'Gorros y punto', genero: { gorro_lana: T, medias_punto: T } },
  c: { que: 'Lino sin teñir', genero: { camisa_lino: [0, 1], largo: [0, 1], falda: T } },
  d: { que: 'Pañuelos', genero: { panuelo_lunares: T, panuelo_cabeza: [1, 3] } },
  e: { que: 'Abrigo de mar fría', genero: { chaqueta_pano: [5], gorro_lana: [2, 3, 5] } },
  f: { que: 'Ropa de marinero inglés', genero: { calzon_ancho: [1, 3], camisa_lino: [2], gorro_lana: [1, 3] } },
  g: { puerto: 'Los Hornos', que: 'Ropa para la cal', genero: { panuelo_boca: T, panuelo_cabeza: [3, 5], calzon_ancho: [0, 4], raida: [1, 2] } },
  h: { puerto: 'Los Corrales', que: 'Ropa usada', genero: { raida: [1, 2, 3, 4, 5], raido_largo: [1, 2, 3, 4, 5] } },
  i: { que: 'Ropa de pescador', genero: { largo: [0, 1], calzon_ancho: [0, 1], panuelo_cabeza: [3, 5] } },
  j: { que: 'Azul de añil', genero: { camisa_lino: [4], largo: [2], calzon_ancho: [3], panuelo_lunares: [2], gorro_lana: [1] } },
  k: { puerto: 'El Tejar', que: 'Chalecos', genero: { chaleco_marinero: T, corpino: T } },
  l: { que: 'Zapatos y medias', genero: { zapato_basto: T, zapatos: [0, 1, 2, 3], medias_punto: T } },
  m: { que: 'Ropa de contrabando', genero: { corbata_encaje: T, tricornio: [2, 3], parche_ojo: T } },
  n: { que: 'Ropa de náufrago', genero: { raida: [2, 4], raido_largo: [1, 5], panuelo_cabeza: [2] } },
  o: { que: 'Paño y calzones', genero: { calzon: [0, 1, 2, 3], chaqueta_pano: [2] } } };
// las tiendas abiertas (puede haber más de una en un puerto): su sitio en el plan, la casa, quién atiende y dónde se pone uno para comprar (medidas de la casa). Un puerto nuevo solo tiene que añadirse aquí
export const TIENDAS = [{ id: 'A', plan: 1, casa: 'sastreria', nombre: 'Sastrería', ante: [-1.4, -3.05] }, { id: 'A', plan: 'armas', casa: 'herreria', nombre: 'Herrería', rotulo: 'Comprar un sable', ante: [2.3, -3.75] }, { id: 'D', plan: 2, casa: 'g_abaceria', nombre: 'Abacería', ante: [-1.2, -1.65] }, { id: 'G', plan: 'g', casa: 'h_pulperia', nombre: 'Pulpería', ante: [2.45, -2.75] }, { id: 'C', plan: 'a', casa: 'c_pertrechos', nombre: 'Casa de pertrechos', ante: [-1.0, -2.25] }, { id: 'K', plan: 'h', casa: 'k_pulperia', nombre: 'Pulpería', ante: [-2.9, -2.55] }, { id: 'S', plan: 3, casa: 's_sastreria', nombre: 'Sastrería', ante: [-1.5, -3.05] }, { id: 'S', plan: 'armas', casa: 's_armeria', nombre: 'Armería', rotulo: 'Comprar un sable', ante: [0, -4.4] }, { id: 'T', plan: 'k', casa: 't_almacen', nombre: 'Almacén de loza', ante: [2.6, -1.3] }].map(t => {
  const puerto = PUERTOS.findIndex(p => p.id === t.id), c = PUERTOS[puerto].pueblo.CASAS.find(c => c.c === t.casa), [a, b] = t.ante; return { ...t, puerto, x: c.x + a * c.co + b * c.si, z: c.z - a * c.si + b * c.co, y: c.y, giro: c.ry }; });
// dónde se puede uno cambiar de ropa: por ahora, donde la venden (valravnx, 1 ene 2027). Tu casa y la taberna, cuando estén, se añaden aquí. En la herrería, solo lo del cinto
export const vestidorEn = (p, q) => { const t = p < 0 ? null : tiendaDe(p, q); return t && Math.hypot(t.x - q.x, t.z - q.z) < LEJOS + .4 ? t.plan === 'armas' ? 'cinto' : 'todo' : null; };
export const LEJOS = 2.1, tiendasDe = p => TIENDAS.filter(t => t.puerto === p),
  // la de ese puerto; con varias, la que quede más cerca de donde se está
  tiendaDe = (p, q = null) => { const l = tiendasDe(p); return q && l.length > 1 ? l.reduce((a, b) => Math.hypot(b.x - q.x, b.z - q.z) < Math.hypot(a.x - q.x, a.z - q.z) ? b : a) : l[0] || null; };
// lo de más de un puerto que todavía no existe lo trae mientras tanto la sastrería de Puerto Aldaba: así ninguna prenda del juego se queda sin vendedor
const abiertos = () => TIENDAS.map(t => PLAN[t.plan].genero), DE_FUERA = 1;
export function genero(p, t = tiendaDe(p)) { if (!t) return []; const l = [], q = PLAN[t.plan].genero, pon = (id, ms, fuera) => { const o = huecoDe(id); if (!o) return; const n = ms.filter(m => m < modelosDe(o.h, o.op)); if (n.length) l.push({ id, ...o, nombre: ROPA[id][0], modelos: n, fuera }); };
  for (const id in q) pon(id, q[id], false); if (t.plan === DE_FUERA) for (const id in ROPA) if (!q[id]) { const ya = new Set(abiertos().flatMap(g => g[id] || [])), de = PUERTOS.some(p => p.id === 'S') && PLAN[3].genero[id]; if (!ya.size || de) pon(id, [...new Set(Object.values(PLAN).flatMap(g => g.genero[id] || []))].filter(m => !ya.has(m)).sort(), true); } return l; }
const modelosDe = (h, op) => PRENDAS[h].op[op][0] in KIT ? KIT[PRENDAS[h].op[op][0]] : 6, KIT = { largo: 4, calzon: 4, zapatos: 4 };
// si se puede comprar: el precio, o por qué no
export function compra(p, { ropa, reales }, id, modelo, t = tiendaDe(p)) { const g = genero(p, t).find(q => q.id === id); if (!g || !Number.isInteger(modelo) || !g.modelos.includes(modelo)) return { no: 'Eso aquí no se vende.' }; if (ropa.includes(id + ':' + modelo)) return { no: 'Eso ya lo tienes.' }; const c = precio(id, modelo); return reales < c ? { no: 'No te llega el dinero.' } : { c }; }
